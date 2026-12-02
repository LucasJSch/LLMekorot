"""Exact, source-addressable parent–child retrieval."""
import time
from urllib.parse import quote

from . import core
from .models import MODELS
from .indexing import vector_literal
from .worker import request_embeddings


def fuse(routes):
    scores = {}
    for route in routes:
        for rank, identifier in enumerate(dict.fromkeys(route), 1):
            scores[identifier] = scores.get(identifier, 0) + 1 / (60 + rank)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))


def candidates(db, build_id, vector, query, kind, lexical, filters, parents=None):
    corpus, work, unit_type = filters
    # All query terms are normalized alphanumerics; OR is intentional here.
    tsquery = ' | '.join(dict.fromkeys(core.normalize(query).split()))
    score = "ts_rank_cd(r.search_vector,to_tsquery('simple',%s))" if lexical else '-(r.embedding <=> %s::vector)'
    value = tsquery if lexical else vector
    rows = db.execute(f'''
        WITH scored AS (
          SELECT r.id,r.unit_id,{score} AS score,
                 row_number() OVER(PARTITION BY r.unit_id ORDER BY {score} DESC,r.id) AS parent_rank
          FROM retrieval_records r
          JOIN retrieval_builds b ON b.id=r.build_id
          JOIN units u ON u.snapshot=b.snapshot AND u.id=r.unit_id
          WHERE r.build_id=%s AND r.kind=%s
            AND (%s::boolean=false OR r.search_vector @@ to_tsquery('simple',%s))
            AND (%s::text IS NULL OR u.corpus=%s)
            AND (%s::text IS NULL OR u.work=%s)
            AND (%s::text IS NULL OR u.unit_type=%s)
            AND (%s::text[] IS NULL OR r.unit_id=ANY(%s::text[]))
        ) SELECT id,unit_id,score FROM scored
          WHERE %s=false OR parent_rank=1 ORDER BY score DESC,id LIMIT %s
        ''', (value, value, build_id, kind, lexical, tsquery, corpus, corpus, work, work,
              unit_type, unit_type, parents, parents, kind == 'description', 20 if kind == 'description' else 40)).fetchall()
    return [r['unit_id'] if kind == 'description' else r['id'] for r in rows]


def retrieve(question, model='bge-m3', strategy='combined', limit=10,
             corpus=None, work=None, unit_type=None):
    started = time.monotonic()
    if model not in MODELS or strategy not in {'direct', 'hierarchy', 'combined'}:
        raise ValueError('unknown model or retrieval strategy')
    if not isinstance(question, str) or not core.normalize(question) or len(question) > 500 or not 1 <= limit <= 50:
        raise ValueError('invalid question or result limit')
    if strategy == 'hierarchy' and ((corpus and corpus != 'bavli') or (unit_type and unit_type != 'sugya')):
        raise ValueError('hierarchy strategy supports Bavli sugyot only; use direct or combined')
    with core.connect() as db:
        snapshot = core.active(db)
        build = db.execute('SELECT * FROM retrieval_builds WHERE snapshot=%s AND model=%s AND active AND complete', (snapshot, model)).fetchone()
    if not build:
        raise RuntimeError('no complete active retrieval build for requested snapshot/model')
    encoded = request_embeddings(model, [question], query=True)
    if encoded['model'] != model or encoded['revision'] != build['revision'] or len(encoded['vectors']) != 1:
        raise RuntimeError('query encoder does not match indexed model revision')
    vector = vector_literal(encoded['vectors'][0])
    filters, routes, parents = (corpus, work, unit_type), {}, []
    with core.connect() as db:
        if strategy != 'direct':
            parent_routes = [candidates(db, build['id'], vector, question, 'description', lexical, filters) for lexical in (False, True)]
            parents = [identifier for identifier, _ in fuse(parent_routes)[:20]]
            for lexical in (False, True):
                routes['hierarchy_lexical' if lexical else 'hierarchy_dense'] = candidates(db, build['id'], vector, question, 'passage', lexical, filters, parents)
        if strategy != 'hierarchy':
            for lexical in (False, True):
                routes['direct_lexical' if lexical else 'direct_dense'] = candidates(db, build['id'], vector, question, 'passage', lexical, filters)
        ranked = fuse(list(routes.values()))
        rows = db.execute('''SELECT r.id,r.payload,u.payload AS unit,a.payload AS annotation
            FROM retrieval_records r JOIN retrieval_builds b ON b.id=r.build_id
            JOIN units u ON u.snapshot=b.snapshot AND u.id=r.unit_id
            LEFT JOIN retrieval_annotations a ON a.build_id=r.build_id AND a.unit_id=r.unit_id
            WHERE r.build_id=%s AND r.id=ANY(%s::text[])''', (build['id'], [i for i, _ in ranked])).fetchall()
    by_id = {r['id']: r for r in rows}
    grouped = {}
    for identifier, score in ranked:
        row = by_id[identifier]
        passage, unit = row['payload'], row['unit']
        if unit['id'] not in grouped:
            grouped[unit['id']] = {'id': unit['id'], 'ref': unit['ref'], 'source_ref': unit['source_ref'],
                'corpus': unit['corpus'], 'work': unit['work'], 'unit_type': unit['unit_type'],
                'score': score, 'matches': [], 'context': [], 'description': row['annotation'],
                'unit_url': f'/api/units/{quote(unit["id"], safe="")}?snapshot={quote(snapshot)}',
                'description_url': f'/api/descriptions/{quote(unit["id"], safe="")}?build_id={build["id"]}' if row['annotation'] else None}
        group = grouped[unit['id']]
        if len(group['matches']) < 3:
            group['matches'].append({**passage, 'score': score,
                'routes': [name for name, ids in routes.items() if identifier in ids],
                'passage_url': f'/api/passages/{identifier}?build_id={build["id"]}'})
    results = sorted(grouped.values(), key=lambda r: (-r['score'], r['id']))[:limit]
    for result in results:
        unit = by_id[result['matches'][0]['id']]['unit']
        ordinals = {s['ordinal'] for match in result['matches'] for s in match['spans']}
        neighbors = {n for i in ordinals for n in (i-1, i+1) if n not in ordinals and 0 <= n < len(unit['segments'])}
        result['context'] = [{'ordinal': n, **unit['segments'][n]} for n in sorted(neighbors)]
    return {'snapshot': snapshot, 'build_id': build['id'], 'model': model, 'revision': build['revision'],
            'strategy': strategy, 'scope': 'bavli_sugyot' if strategy == 'hierarchy' else 'all_filtered_units',
            'ranking': 'rrf_60_exact_cosine_and_or_lexical', 'candidate_sugyot': parents,
            'provenance': build['manifest'], 'results': results,
            'timing': {'total_seconds': time.monotonic()-started, 'embedding': {k: v for k, v in encoded.items() if k != 'vectors'}}}


def artifact(identifier, build_id, kind):
    with core.connect() as db:
        if kind == 'description':
            row = db.execute('SELECT payload FROM retrieval_annotations WHERE build_id=%s AND unit_id=%s', (build_id, identifier)).fetchone()
            return row['payload'] if row else None
        row = db.execute("SELECT payload FROM retrieval_records WHERE build_id=%s AND id=%s AND kind='passage'", (build_id, identifier)).fetchone()
        if not row:
            return None
        passage = row['payload']
        unit = db.execute('SELECT u.payload FROM units u JOIN retrieval_builds b ON b.snapshot=u.snapshot WHERE b.id=%s AND u.id=%s', (build_id, passage['unit_id'])).fetchone()['payload']
        ordinals = {s['ordinal'] for s in passage['spans']}
        neighbors = sorted({n for i in ordinals for n in (i-1, i+1) if n not in ordinals and 0 <= n < len(unit['segments'])})
        return {**passage, 'context': [{'ordinal': n, **unit['segments'][n]} for n in neighbors]}


def status():
    with core.connect() as db:
        snapshot = core.active(db)
        builds = db.execute('SELECT id,model,revision,complete,active FROM retrieval_builds WHERE snapshot=%s ORDER BY model,created_at', (snapshot,)).fetchall()
    import httpx
    from .worker import worker_url
    try:
        response = httpx.get(worker_url() + '/health', timeout=2)
        response.raise_for_status()
        worker = response.json()
    except httpx.HTTPError as exc:
        worker = {'ready': False, 'error': str(exc)}
    return {'builds': builds, 'worker': worker}
