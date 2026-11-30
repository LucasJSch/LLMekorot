import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from mekorot_search import core
from mekorot_search.api import app

PACKAGE = Path(__file__).resolve().parents[2] / 'source-to-ingestion/data/corpus/ingestion/personal-reviewed-v2-2026-11-27/package.json'


def test_normalization():
    assert core.normalize('הָאִשָּׁה—נִקְנֵית') == 'האשה נקנית'


def test_import_search_and_roundtrip():
    imported = core.import_package(PACKAGE)
    assert imported['records'] == 917
    assert core.import_package(PACKAGE)['already_present']
    client = TestClient(app)
    assert client.get('/api/status').json()['units'] == 917
    assert len(client.get('/api/works').json()['works']) == 6
    response = client.get('/api/search', params={'q': 'הָאִשָּׁה נקנית', 'corpus': 'bavli'})
    assert response.status_code == 200
    result = response.json()['results'][0]
    assert result['corpus'] == 'bavli'
    assert result['matches'][0]['text']
    assert client.get(result['unit_url']).json()['id'] == result['id']
    assert client.get('/api/search', params={'q': '  !!!  '}).status_code == 422
    assert client.get('/api/units/absent').status_code == 404
    assert client.get('/api/search', params={'q': 'האשה נקנית', 'mode': 'phrase'}).status_code == 200


def test_rejects_modified_package_without_changing_active_snapshot(tmp_path):
    core.import_package(PACKAGE)
    manifest = json.loads(PACKAGE.read_text(encoding='utf-8'))
    manifest['works'][0]['sha256'] = '0' * 64
    (tmp_path / manifest['works'][0]['file']).write_bytes(
        (PACKAGE.parent / manifest['works'][0]['file']).read_bytes())
    modified = tmp_path / 'package.json'
    modified.write_text(json.dumps(manifest), encoding='utf-8')
    with pytest.raises(ValueError, match='checksum mismatch'):
        core.import_package(modified)
    assert core.status()['snapshot'] == manifest['snapshot']
    assert core.status()['units'] == 917


def test_single_hebrew_word_finds_inflected_form_in_kiddushin():
    core.import_package(PACKAGE)
    results = core.search('אתרוג', limit=50)['results']
    target = next((r for r in results if r['source_ref'] == 'Kiddushin sugya-0165'), None)
    assert target is not None
    assert any('באתרוגייהו' in match['text'] for match in target['matches'])
    assert results[0]['score'] > target['score']
