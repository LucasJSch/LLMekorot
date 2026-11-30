import hashlib
import json
import os
import re
import unicodedata
from pathlib import Path

from psycopg.rows import dict_row
from psycopg_pool import ConnectionPool

NORMALIZATION_VERSION = 1
_pool = None


def normalize(text):
    chars = []
    for char in text:
        if unicodedata.category(char) in {'Mn', 'Cf'}:
            continue
        chars.append(char.lower() if char.isalnum() else ' ')
    return re.sub(r'\s+', ' ', ''.join(chars)).strip()


def connect():
    global _pool
    if _pool is None:
        _pool = ConnectionPool(os.getenv('DATABASE_URL', 'postgresql://mekorot:mekorot@localhost:5432/mekorot'),
                               kwargs={'row_factory': dict_row, 'connect_timeout': 3}, min_size=1, max_size=5,
                               open=True)
    return _pool.connection()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def import_package(package_path):
    package_path = Path(package_path).resolve()
    manifest = json.loads(package_path.read_text(encoding='utf-8'))
    if not manifest.get('complete') or manifest.get('excluded_works'):
        raise ValueError('package must be complete')
    name = manifest['snapshot']
    files = []
    ids = set()
    total = 0
    for work in manifest['works']:
        path = package_path.parent / work['file']
        if digest(path) != work['sha256']:
            raise ValueError(f'checksum mismatch: {path}')
        rows = []
        for lineno, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            try:
                row = json.loads(line)
                if row['schema_version'] != 1 or row['id'] in ids or not row['segments']:
                    raise ValueError('invalid or duplicate record')
                if row['corpus'] not in {'bavli', 'mishnah', 'tosefta', 'yerushalmi'}:
                    raise ValueError('invalid corpus')
                joined = '\n'.join(s['text'] for s in row['segments'])
                if not joined.strip() or hashlib.sha256(joined.encode()).hexdigest() != row['content_sha256']:
                    raise ValueError('content checksum mismatch')
                if row['corpus'] != work['corpus'] or row['edition'] != work['edition']:
                    raise ValueError('work metadata mismatch')
                ids.add(row['id'])
                rows.append(row)
            except (KeyError, ValueError, TypeError) as exc:
                raise ValueError(f'{path}:{lineno}: {exc}') from exc
        if len(rows) != work['record_count']:
            raise ValueError(f'{path}: record count mismatch')
        files.extend(rows)
        total += len(rows)
    if total != manifest['total_records']:
        raise ValueError('package record count mismatch')
    manifest_hash = digest(package_path)
    with connect() as db:
        with db.transaction():
            db.execute('SELECT pg_advisory_xact_lock(721931)')
            existing = db.execute('SELECT manifest_sha256 FROM snapshots WHERE name=%s', (name,)).fetchone()
            if existing:
                if existing['manifest_sha256'] != manifest_hash:
                    raise ValueError('snapshot name already has different content')
            else:
                db.execute('INSERT INTO snapshots(name,manifest,manifest_sha256,normalization_version) VALUES (%s,%s,%s,%s)', (name, json.dumps(manifest), manifest_hash, NORMALIZATION_VERSION))
                for row in files:
                    db.execute('INSERT INTO units VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)',
                               (name, row['id'], row['corpus'], row['work'], row['edition'], row['unit_type'], row['ref'], row['source_ref'], row['order'], row['content_sha256'], json.dumps(row, ensure_ascii=False)))
                    for ordinal, segment in enumerate(row['segments']):
                        db.execute('INSERT INTO segments(snapshot,unit_id,ordinal,ref,text_original,text_search) VALUES (%s,%s,%s,%s,%s,%s)',
                                   (name, row['id'], ordinal, segment['ref'], segment['text'], normalize(segment['text'])))
            db.execute('UPDATE snapshots SET active=false WHERE active')
            db.execute('UPDATE snapshots SET active=true WHERE name=%s', (name,))
    return {'snapshot': name, 'records': total, 'already_present': bool(existing)}


def active(db):
    row = db.execute('SELECT name FROM snapshots WHERE active').fetchone()
    if not row:
        raise RuntimeError('no active corpus snapshot')
    return row['name']


def get_unit(identifier, snapshot=None):
    with connect() as db:
        name = snapshot or active(db)
        row = db.execute('SELECT payload FROM units WHERE snapshot=%s AND id=%s', (name, identifier)).fetchone()
        return row['payload'] if row else None


def search(query, mode='all_terms', limit=10, offset=0, corpus=None, work=None, unit_type=None):
    normalized = normalize(query)
    if not normalized:
        raise ValueError('query is empty after normalization')
    if mode not in {'all_terms', 'phrase'} or not 1 <= limit <= 50 or offset < 0:
        raise ValueError('invalid search options')
    query_function = 'phraseto_tsquery' if mode == 'phrase' else 'plainto_tsquery'
    hebrew_fragment = mode == 'all_terms' and all('\u05d0' <= char <= '\u05ea' for char in normalized)
    with connect() as db:
        snapshot = active(db)
        rows = db.execute(f'''
            WITH query AS (SELECT {query_function}('simple', %s) AS q),
            matched AS (
                SELECT u.id, u.payload, s.ordinal,
                       CASE WHEN s.search_vector @@ query.q THEN ts_rank_cd(s.search_vector, query.q)
                            ELSE 0.01 END AS score
                FROM segments s JOIN units u ON u.snapshot=s.snapshot AND u.id=s.unit_id
                CROSS JOIN query
                WHERE u.snapshot=%s AND (s.search_vector @@ query.q OR (%s AND s.text_search LIKE %s))
                  AND (%s::text IS NULL OR u.corpus=%s)
                  AND (%s::text IS NULL OR u.work=%s)
                  AND (%s::text IS NULL OR u.unit_type=%s)
            ), ranked AS (
                SELECT id, payload, ordinal, score,
                       row_number() OVER (PARTITION BY id ORDER BY score DESC, ordinal) AS within_unit
                FROM matched
            )
            SELECT id, payload, max(score) AS score,
                   array_agg(ordinal ORDER BY score DESC, ordinal) FILTER (WHERE within_unit<=3) AS matched_ordinals
            FROM ranked GROUP BY id,payload ORDER BY score DESC,id LIMIT %s OFFSET %s
        ''', (normalized, snapshot, hebrew_fragment, f'%{normalized}%', corpus, corpus,
              work, work, unit_type, unit_type, limit, offset)).fetchall()
        results = []
        for row in rows:
            unit = row['payload']
            ordinals = row['matched_ordinals']
            segments = unit['segments']
            best = ordinals[0]
            results.append({'id': row['id'], 'corpus': unit['corpus'], 'work': unit['work'],
                            'edition': unit['edition'], 'unit_type': unit['unit_type'],
                            'ref': unit['ref'], 'source_ref': unit['source_ref'],
                            'score': float(row['score']), 'boundary': unit.get('boundary'),
                            'matches': [{'ordinal': i, **segments[i]} for i in ordinals],
                            'context': [{'ordinal': i, **segments[i]} for i in (best-1, best+1) if 0 <= i < len(segments)],
                            'unit_url': f'/api/units/{row["id"]}?snapshot={snapshot}'})
        return {'snapshot': snapshot, 'ranking': 'postgresql_ts_rank_cd', 'results': results}


def works():
    with connect() as db:
        name = active(db)
        rows = db.execute('SELECT corpus,work,edition,unit_type,count(*) AS count FROM units WHERE snapshot=%s GROUP BY corpus,work,edition,unit_type ORDER BY corpus,work', (name,)).fetchall()
        return {'snapshot': name, 'works': rows}


def status():
    with connect() as db:
        name = active(db)
        count = db.execute('SELECT count(*) AS n FROM units WHERE snapshot=%s', (name,)).fetchone()['n']
        return {'ready': True, 'snapshot': name, 'units': count}
