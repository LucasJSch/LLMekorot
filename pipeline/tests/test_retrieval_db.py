import json
import hashlib

import pytest
from fastapi.testclient import TestClient

from mekorot_search import core
from mekorot_search.api import app
from mekorot_search.preparation import chunk_unit, fingerprint


@pytest.fixture
def bundle(tmp_path):
    units = []
    for identifier, corpus, text in [('sugya', 'bavli', 'האשה נקנית בשלש דרכים'), ('mishnah', 'mishnah', 'אתרוג ירוק')]:
        units.append({'schema_version': 1, 'id': identifier, 'corpus': corpus, 'work': 'בדיקה', 'edition': 'test',
                      'unit_type': 'sugya' if corpus == 'bavli' else 'mishnah', 'ref': identifier, 'source_ref': identifier,
                      'order': 1, 'content_sha256': hashlib.sha256(text.encode()).hexdigest(),
                      'segments': [{'ref': identifier + ':1', 'text': text}]})
    works = []
    for unit in units:
        path = tmp_path / (unit['id'] + '.jsonl')
        path.write_text(json.dumps(unit) + '\n')
        works.append({'file': path.name, 'sha256': core.digest(path), 'record_count': 1, 'corpus': unit['corpus'], 'edition': 'test'})
    package = tmp_path / 'package.json'
    package.write_text(json.dumps({'snapshot': 'retrieval-test', 'complete': True, 'excluded_works': [], 'total_records': 2, 'works': works}))
    core.import_package(package)
    prepared = {'snapshot': 'retrieval-test', 'package_sha256': core.digest(package), 'units': units,
                'models': {'e5-large': {'revision': 'test-revision'}},
                'passages': [p for u in units for p in chunk_unit('retrieval-test', u, lambda t: True, lambda t: False)]}
    annotation = {'summary': 'קידושין', 'topics': [{'label': 'קניין', 'keywords': ['האשה'],
                  'evidence': [{'ordinal': 0, 'start': 0, 'end': 4, 'quote': 'האשה'}]}], 'review_status': 'unreviewed'}
    annotations = {'complete': True, 'prepared_hash': fingerprint(prepared), 'annotations': {'sugya': annotation}}
    yield prepared, annotations
    with core.connect() as db:
        db.execute('DELETE FROM retrieval_records WHERE build_id IN (SELECT id FROM retrieval_builds WHERE snapshot=%s)', ('retrieval-test',))
        db.execute('DELETE FROM retrieval_annotations WHERE build_id IN (SELECT id FROM retrieval_builds WHERE snapshot=%s)', ('retrieval-test',))
        db.execute('DELETE FROM retrieval_builds WHERE snapshot=%s', ('retrieval-test',))
        db.execute('DELETE FROM segments WHERE snapshot=%s', ('retrieval-test',))
        db.execute('DELETE FROM units WHERE snapshot=%s', ('retrieval-test',))
        db.execute('DELETE FROM snapshots WHERE name=%s', ('retrieval-test',))
        db.execute("UPDATE snapshots SET active=true WHERE name='personal-reviewed-v2-2026-11-27'")


def embed(model, texts, query=False):
    return {'model': model, 'revision': 'test-revision', 'vectors': [[1.] + [0.]*1023 for _ in texts], 'device': 'test'}


def test_build_activate_retrieve_and_expand(bundle, monkeypatch):
    from mekorot_search import indexing, retrieval
    prepared, annotations = bundle
    result = indexing.build(prepared, annotations, 'e5-large', lambda t: True, embed)
    indexing.activate(result['build_id'])
    with core.connect() as db:
        initial_metrics = db.execute('SELECT manifest FROM retrieval_builds WHERE id=%s', (result['build_id'],)).fetchone()['manifest']['last_build_run']
    assert indexing.build(prepared, annotations, 'e5-large', lambda t: True, embed)['new_embeddings'] == 0
    with core.connect() as db:
        assert db.execute('SELECT manifest FROM retrieval_builds WHERE id=%s', (result['build_id'],)).fetchone()['manifest']['last_build_run'] == initial_metrics
    monkeypatch.setattr(retrieval, 'request_embeddings', embed)
    response = retrieval.retrieve('האשה', model='e5-large')
    assert response['snapshot'] == prepared['snapshot']
    assert response['results'][0]['id'] == 'sugya'
    assert response['results'][0]['matches'][0]['spans'][0]['text'] == prepared['units'][0]['segments'][0]['text']
    client = TestClient(app)
    assert client.get(response['results'][0]['unit_url']).status_code == 200
    assert client.get(response['results'][0]['description_url']).json()['review_status'] == 'unreviewed'
    assert client.get(response['results'][0]['matches'][0]['passage_url']).status_code == 200
    api = client.post('/api/retrieve', json={'question': 'האשה', 'model': 'e5-large', 'strategy': 'combined'})
    assert api.status_code == 200
    assert client.post('/api/retrieve', json={'question': 'האשה', 'model': 'e5-large', 'strategy': 'hierarchy', 'corpus': 'mishnah'}).status_code == 422
    filtered = retrieval.retrieve('אתרוג', model='e5-large', corpus='mishnah')
    assert [r['id'] for r in filtered['results']] == ['mishnah']


def test_interrupted_build_not_activated_then_resumes(bundle):
    from mekorot_search import indexing
    prepared, annotations = bundle
    def fail(*args, **kwargs):
        raise RuntimeError('worker down')
    with pytest.raises(RuntimeError, match='worker down'):
        indexing.build(prepared, annotations, 'e5-large', lambda t: True, fail)
    with core.connect() as db:
        row = db.execute("SELECT id,active FROM retrieval_builds WHERE snapshot='retrieval-test'").fetchone()
    assert not row['active']
    with pytest.raises(ValueError, match='incomplete'):
        indexing.activate(row['id'])
    result = indexing.build(prepared, annotations, 'e5-large', lambda t: True, embed)
    assert result['build_id'] == row['id']
    indexing.activate(row['id'])


def test_comparison_preserves_failures_and_all_nine_runs(bundle, monkeypatch, tmp_path):
    from mekorot_search import comparison, indexing, retrieval
    prepared, annotations = bundle
    result = indexing.build(prepared, annotations, 'e5-large', lambda t: True, embed)
    indexing.activate(result['build_id'])
    monkeypatch.setattr(retrieval, 'request_embeddings', embed)
    question = {'id': 'q', 'question': 'האשה', 'tractate': 'test', 'evidence_groups': [[{
        'unit_id': 'sugya', 'segments': [{'ref': 'sugya:1', 'excerpt': 'האשה'}]}]]}
    dataset = {'snapshot': prepared['snapshot'], 'package_sha256': prepared['package_sha256'], 'questions': [question]}
    monkeypatch.setattr(comparison, 'load_dataset', lambda p: (dataset, {u['id']: u for u in prepared['units']}))
    monkeypatch.setattr(comparison, 'checksum', lambda p: 'test-dataset')
    monkeypatch.setattr(comparison, 'evaluate', lambda *args: {})
    monkeypatch.setenv('MEKOROT_COMMIT', 'test')
    report = comparison.compare('unused', tmp_path / 'results')
    assert len(report['runs']) == 9
    assert sum(r['status'] == 'failed' for r in report['runs']) == 6
    assert all(r['metrics'] is None for r in report['runs'] if r['status'] == 'failed')
    assert all(r['metrics']['matched_excerpt_recall@8'] == 1 for r in report['runs'] if r['status'] == 'complete')
    index = json.loads((tmp_path / 'results/results.json').read_text())
    assert all('questions' not in run and 'results_file' in run for run in index['runs'])


def test_benchmark_records_database_outage_as_failed_run(bundle, monkeypatch, tmp_path):
    import psycopg
    from mekorot_search import comparison
    prepared, _ = bundle
    dataset = {'snapshot': prepared['snapshot'], 'package_sha256': prepared['package_sha256'],
               'questions': [{'id': 'q', 'question': 'האשה'}]}
    monkeypatch.setattr(comparison, 'load_dataset', lambda p: (dataset, {}))
    monkeypatch.setattr(comparison, 'checksum', lambda p: 'test')
    monkeypatch.setattr(comparison, 'evaluate', lambda *args: {})
    monkeypatch.setenv('MEKOROT_COMMIT', 'test')
    def outage(*args, **kwargs):
        raise psycopg.OperationalError('disconnected')
    monkeypatch.setattr(comparison, 'retrieve', outage)
    result = comparison.compare('unused', tmp_path / 'outage')
    assert len(result['runs']) == 9
    assert all(r['status'] == 'failed' and r['metrics'] is None for r in result['runs'])
