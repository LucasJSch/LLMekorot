"""Resumable embedding builds and atomic activation."""
import json
import math
import time

from . import core
from .models import MODELS
from .preparation import fingerprint, validate_annotation, description_cards
from .worker import request_embeddings


def vector_literal(vector):
    if len(vector) != 1024 or not all(isinstance(x, (int, float)) and math.isfinite(x) for x in vector):
        raise ValueError('invalid 1024-dimensional vector')
    norm = math.sqrt(sum(x*x for x in vector))
    if not .99 <= norm <= 1.01:
        raise ValueError('embedding must be normalized')
    return '[' + ','.join(str(float(x)) for x in vector) + ']'


def validate_prepared(prepared):
    unit_map = {u['id']: u for u in prepared['units']}
    seen, covered = set(), set()
    for passage in prepared['passages']:
        if passage['id'] in seen:
            raise ValueError('duplicate passage')
        seen.add(passage['id'])
        unit = unit_map[passage['unit_id']]
        if passage['snapshot'] != prepared['snapshot']:
            raise ValueError('passage snapshot mismatch')
        for span in passage['spans']:
            ordinal, start, end = span['ordinal'], span['start'], span['end']
            source = unit['segments'][ordinal]
            if not 0 <= start < end <= len(source['text']) or source['text'][start:end] != span['text'] or span['ref'] != source['ref']:
                raise ValueError('invalid passage source span')
            covered.update((unit['id'], ordinal, i) for i in range(start, end))
        if passage['text'] != '\n'.join(s['text'] for s in passage['spans']):
            raise ValueError('passage text mismatch')
    expected = {(u['id'], i, j) for u in prepared['units'] for i, s in enumerate(u['segments']) for j in range(len(s['text']))}
    if covered != expected:
        raise ValueError('incomplete source coverage')


def build(prepared, annotations, model, fits, embed=request_embeddings):
    if model not in MODELS:
        raise ValueError('unknown embedding model')
    validate_prepared(prepared)
    if not annotations.get('complete') or annotations['prepared_hash'] != fingerprint(prepared):
        raise ValueError('complete matching descriptions required')
    units = {u['id']: u for u in prepared['units']}
    expected_annotations = {u['id'] for u in units.values() if u['unit_type'] == 'sugya'}
    if set(annotations['annotations']) != expected_annotations:
        raise ValueError('description coverage mismatch')
    records = [('passage', p) for p in prepared['passages']]
    for identifier, annotation in annotations['annotations'].items():
        validate_annotation(annotation, units[identifier])
        records.extend(('description', c) for c in description_cards(identifier, annotation, fits))
    if any(not fits(record['text']) for _, record in records):
        raise ValueError('record exceeds shared tokenizer budget')
    revision = prepared['models'][model]['revision']
    manifest = {'snapshot': prepared['snapshot'], 'package_sha256': prepared['package_sha256'],
                'prepared_hash': fingerprint(prepared), 'annotation_hash': fingerprint(annotations),
                'model': model, 'revision': revision, 'dimensions': 1024, 'normalization': 'l2',
                'record_count': len(records), 'adapter_version': 1, 'annotation_count': len(expected_annotations)}
    build_id = fingerprint(manifest)
    with core.connect() as db, db.transaction():
        snap = db.execute('SELECT manifest_sha256 FROM snapshots WHERE name=%s', (prepared['snapshot'],)).fetchone()
        if not snap or snap['manifest_sha256'] != prepared['package_sha256']:
            raise ValueError('database snapshot does not match prepared corpus')
        stored = db.execute('SELECT id,payload FROM units WHERE snapshot=%s', (prepared['snapshot'],)).fetchall()
        if {u['id']: u['payload'] for u in stored} != units:
            raise ValueError('prepared units differ from canonical database')
        db.execute('INSERT INTO retrieval_builds(id,snapshot,model,revision,manifest) VALUES(%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING',
                   (build_id, prepared['snapshot'], model, revision, json.dumps(manifest)))
        for kind, record in records:
            db.execute('INSERT INTO retrieval_records(build_id,id,unit_id,kind,payload,text_search) VALUES(%s,%s,%s,%s,%s,%s) ON CONFLICT DO NOTHING',
                       (build_id, record['id'], record['unit_id'], kind, json.dumps(record), core.normalize(record['text'])))
        for identifier, annotation in annotations['annotations'].items():
            db.execute('INSERT INTO retrieval_annotations VALUES(%s,%s,%s) ON CONFLICT DO NOTHING',
                       (build_id, identifier, json.dumps(annotation)))
    started, count, peak, load_seconds, device = time.monotonic(), 0, 0, 0, None
    while True:
        with core.connect() as db:
            pending = db.execute('SELECT id,payload FROM retrieval_records WHERE build_id=%s AND embedding IS NULL ORDER BY id LIMIT 32', (build_id,)).fetchall()
        if not pending:
            break
        response = embed(model, [p['payload']['text'] for p in pending])
        if response['revision'] != revision or response['model'] != model or len(response['vectors']) != len(pending):
            raise RuntimeError('embedding worker model/revision/count mismatch')
        peak = max(peak, response.get('peak_memory_bytes') or 0)
        load_seconds += response.get('load_seconds', 0)
        device = response.get('device')
        vectors = [vector_literal(v) for v in response['vectors']]
        with core.connect() as db, db.transaction():
            for row, vector in zip(pending, vectors):
                db.execute('UPDATE retrieval_records SET embedding=%s::vector WHERE build_id=%s AND id=%s', (vector, build_id, row['id']))
        count += len(pending)
    duration = time.monotonic() - started
    metrics = {'new_embeddings': count, 'seconds': duration, 'embeddings_per_second': count/duration,
               'peak_memory_bytes': peak or None, 'load_seconds': load_seconds, 'device': device}
    with core.connect() as db, db.transaction():
        if count:
            db.execute("UPDATE retrieval_builds SET complete=true, manifest=jsonb_set(manifest,'{last_build_run}',%s::jsonb) WHERE id=%s", (json.dumps(metrics), build_id))
        else:
            db.execute('UPDATE retrieval_builds SET complete=true WHERE id=%s', (build_id,))
    return {'build_id': build_id, **metrics}


def activate(build_id):
    with core.connect() as db, db.transaction():
        db.execute('SELECT pg_advisory_xact_lock(721932)')
        row = db.execute('SELECT * FROM retrieval_builds WHERE id=%s FOR UPDATE', (build_id,)).fetchone()
        if not row or not row['complete']:
            raise ValueError('cannot activate an incomplete build')
        counts = db.execute('SELECT count(*) AS total,count(embedding) AS vectors FROM retrieval_records WHERE build_id=%s', (build_id,)).fetchone()
        if counts['total'] != row['manifest']['record_count'] or counts['vectors'] != counts['total']:
            raise ValueError('incomplete embedding coverage')
        db.execute('UPDATE retrieval_builds SET active=false WHERE snapshot=%s AND model=%s AND active', (row['snapshot'], row['model']))
        db.execute('UPDATE retrieval_builds SET active=true WHERE id=%s', (build_id,))
    return {'activated': build_id}
