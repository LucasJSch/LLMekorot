import copy

import pytest


def test_passages_cover_original_spans_without_crossing_parents():
    from mekorot_search.preparation import chunk_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'אבג דהו זחט יכל מנס'},
                                    {'ref': 'b', 'text': 'עפצ קרש ת'}]}
    fits = lambda text: len(text) <= 12
    chunks = chunk_unit('s', unit, fits, lambda text: len(text) <= 3)
    assert len(chunks) >= 3
    covered = set()
    for chunk in chunks:
        assert fits(chunk['text'])
        assert chunk['unit_id'] == 'u'
        for span in chunk['spans']:
            seg = unit['segments'][span['ordinal']]
            assert span['text'] == seg['text'][span['start']:span['end']]
            covered.update((span['ordinal'], i) for i in range(span['start'], span['end']))
    assert covered == {(i, j) for i, s in enumerate(unit['segments']) for j in range(len(s['text']))}
    assert chunks == chunk_unit('s', unit, fits, lambda text: len(text) <= 3)


def test_chunking_handles_combining_marks_and_no_whitespace():
    from mekorot_search.preparation import chunk_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'אָב'*20}]}
    chunks = chunk_unit('s', unit, lambda t: len(t) <= 7, lambda t: False)
    assert ''.join(c['text'] for c in chunks) == unit['segments'][0]['text']


def test_annotations_reject_fabricated_evidence():
    from mekorot_search.preparation import validate_annotation
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'האשה נקנית בשלש דרכים'}]}
    annotation = {'summary': 'דרכי קניין', 'topics': [{'label': 'קידושין', 'keywords': ['קניין'],
                   'evidence': [{'ordinal': 0, 'start': 0, 'end': 10, 'quote': 'האשה נקנית'}]}]}
    validate_annotation(annotation, unit)
    bad = copy.deepcopy(annotation)
    bad['topics'][0]['evidence'][0]['quote'] = 'invented'
    with pytest.raises(ValueError, match='evidence'):
        validate_annotation(bad, unit)


def test_rrf_deduplicates_within_routes_and_ties_stably():
    from mekorot_search.retrieval import fuse
    assert fuse([['a', 'a', 'b'], ['b', 'a']]) == [('a', 1/61+1/62), ('b', 1/62+1/61)]


def test_model_formatting_is_specific_to_query_and_document():
    from mekorot_search.models import format_input
    assert format_input('e5-large', 'שלום', True) == 'query: שלום'
    assert format_input('e5-large', 'שלום', False) == 'passage: שלום'
    assert format_input('bge-m3', 'שלום', True) == 'שלום'
    assert format_input('qwen3-embedding-0.6B', 'שלום', True).endswith('\nQuery: שלום')
    assert format_input('qwen3-embedding-0.6B', 'שלום', False) == 'שלום'


def test_generator_repairs_invalid_evidence_and_reuses_cache(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'האשה נקנית'}]}
    calls = []
    def generate(prompt, schema):
        calls.append(prompt)
        return {'summary': 'קידושין', 'topics': [{'label': 'קניין', 'keywords': ['קידושין'],
                'evidence': [{'ordinal': 0, 'start': 0, 'end': 10,
                              'quote': 'bad' if len(calls) == 1 else 'האשה נקנית'}]}]}
    result = describe_unit(unit, 'digest', tmp_path, generate)
    assert result['review_status'] == 'unreviewed'
    assert len(calls) == 2
    assert describe_unit(unit, 'digest', tmp_path, generate) == result
    assert len(calls) == 2


def test_generator_failure_does_not_publish_annotation(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'האשה נקנית'}]}
    with pytest.raises(RuntimeError, match='description failed'):
        describe_unit(unit, 'digest', tmp_path, lambda *args: {})
    assert not list(tmp_path.glob('*.json'))


def test_description_cards_keep_topic_evidence_when_split():
    from mekorot_search.preparation import description_cards
    a = {'summary': 'a'*20, 'topics': [{'label': 'b'*20, 'keywords': ['c'], 'evidence': [{'ordinal': 0}]}]}
    cards = description_cards('u', a, lambda t: len(t) <= 10)
    assert all(len(c['text']) <= 10 for c in cards)
    assert all(c['evidence'] == [{'ordinal': 0}] for c in cards if c['topic_index'] == 0)


def test_excerpt_coverage_requires_actual_match_not_just_parent():
    from mekorot_search.comparison import excerpt_recall
    units = {'u': {'segments': [{'ref': 'a', 'text': 'אבגדה'}, {'ref': 'b', 'text': 'וזח'}]}}
    groups = [[{'unit_id': 'u', 'segments': [{'ref': 'a', 'excerpt': 'בגד'}]}]]
    hit = {'id': 'u', 'matches': [{'spans': [{'ordinal': 0, 'start': 1, 'end': 3}]}],
           'context': [{'ordinal': 1, 'text': 'וזח'}]}
    assert excerpt_recall(groups, [hit], units) == 0
    hit['matches'].append({'spans': [{'ordinal': 0, 'start': 3, 'end': 4}]})
    assert excerpt_recall(groups, [hit], units) == 1
    hit['matches'] = []
    hit['context'] = [{'ordinal': 0, 'text': 'אבגדה'}]
    assert excerpt_recall(groups, [hit], units) == 0
    assert excerpt_recall(groups, [hit], units, expanded=True) == 1


def test_vector_rejects_invalid_dimensions_nan_and_unnormalized():
    from mekorot_search.indexing import vector_literal
    for vector in ([1], [float('nan')]*1024, [1.]*1024):
        with pytest.raises(ValueError):
            vector_literal(vector)


def test_generated_offsets_are_derived_from_exact_quotes(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'אבג האשה נקנית'}]}
    def generate(*args):
        return {'summary': 'קידושין', 'topics': [{'label': 'קניין', 'keywords': [],
                'evidence': [{'ordinal': 0, 'quote': 'האשה נקנית'}]}]}
    result = describe_unit(unit, 'digest', tmp_path, generate)
    assert result['topics'][0]['evidence'][0] == {'ordinal': 0, 'quote': 'האשה נקנית', 'start': 4, 'end': 14}


def test_pooling_handles_left_and_right_padding():
    torch = pytest.importorskip('torch')
    from mekorot_search.models import pool_hidden
    hidden = torch.tensor([[[10., 0.], [0., 2.], [9., 9.]], [[9., 9.], [10., 0.], [0., 2.]]])
    mask = torch.tensor([[1, 1, 0], [0, 1, 1]])
    assert torch.allclose(pool_hidden(torch, 'qwen3-embedding-0.6B', hidden, mask), torch.tensor([[0., 1.], [0., 1.]]))
    expected = torch.nn.functional.normalize(torch.tensor([[5., 1.], [5., 1.]]), dim=1)
    assert torch.allclose(pool_hidden(torch, 'e5-large', hidden, mask), expected)
    assert torch.allclose(pool_hidden(torch, 'bge-m3', hidden[:1], mask[:1]), torch.tensor([[1., 0.]]))


@pytest.mark.parametrize('invalid', [None, [], {'summary': 'x', 'topics': [None]}])
def test_annotation_bad_shapes_raise_validation_error(invalid):
    from mekorot_search.preparation import validate_annotation
    with pytest.raises(ValueError):
        validate_annotation(invalid, {'segments': []})


def test_provision_uses_immutable_revision_directories(tmp_path, monkeypatch):
    hub = pytest.importorskip('huggingface_hub')
    from types import SimpleNamespace
    from mekorot_search.models import provision
    monkeypatch.setenv('MEKOROT_MODEL_DIR', str(tmp_path))
    monkeypatch.setattr(hub, 'HfApi', lambda: SimpleNamespace(model_info=lambda repo: SimpleNamespace(sha='fixed-revision', siblings=[SimpleNamespace(rfilename='pytorch_model.bin')])) )
    paths = []
    def download(*args, **kwargs):
        path = kwargs['local_dir']
        paths.append(path)
        assert 'pytorch_model*.bin' in kwargs['allow_patterns']
        path.mkdir(parents=True)
        (path / 'pytorch_model.bin').write_bytes(b'test weights')
    monkeypatch.setattr(hub, 'snapshot_download', download)
    result = provision()
    assert all(p.name == 'fixed-revision' for p in paths)
    assert all(info['path'].endswith('/fixed-revision') for info in result.values())


def test_generator_repairs_merge_and_retains_all_topics(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': str(i), 'text': 'א'*1100} for i in range(4)]}
    calls = []
    def generate(prompt, schema):
        index = len(calls)
        calls.append(prompt)
        if index < 4:
            return {'summary': 'א'*400, 'topics': [{'label': str(index), 'keywords': [],
                    'evidence': [{'ordinal': index, 'quote': 'א'}]}]}
        return [] if index == 4 else {'summary': 'סיכום'}
    result = describe_unit(unit, 'digest', tmp_path, generate)
    assert result['summary'] == 'סיכום'
    assert len(result['topics']) == 4
    assert len(calls) == 6


def test_busy_worker_rejects_embed_but_can_unload(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from concurrent.futures import ThreadPoolExecutor
    from fastapi.testclient import TestClient
    from mekorot_search import worker
    from mekorot_search.generation import gpu_lock
    monkeypatch.setenv('MEKOROT_GPU_LOCK', str(tmp_path / 'gpu.lock'))
    monkeypatch.setattr(worker, 'Encoder', lambda device: SimpleNamespace(unload=lambda: None))
    client = TestClient(worker.create_worker())
    with gpu_lock():
        with ThreadPoolExecutor(max_workers=45) as pool:
            futures = [pool.submit(client.post, '/embed', json={'model': 'bge-m3', 'texts': ['x']}) for _ in range(45)]
            assert client.post('/unload').status_code == 200
            assert all(f.result(timeout=5).status_code == 503 for f in futures)


def test_heading_only_source_does_not_invent_a_topic(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'מתני׳'}]}
    def should_not_generate(*args):
        raise AssertionError('A heading has no subject matter to summarize')
    result = describe_unit(unit, 'digest', tmp_path, should_not_generate)
    assert result['method'] == 'source_heading'
    assert result['topics'][0]['label'] == 'פתיחת משנה'


def test_generator_selects_source_ids_and_server_resolves_quotes(tmp_path):
    from mekorot_search.generation import describe_unit
    unit = {'id': 'u', 'segments': [{'ref': 'a', 'text': 'האשה נקנית'}]}
    calls = []
    def generate(*args):
        calls.append(1)
        return {'summary': 'קניין', 'topics': [{'label': 'קידושין', 'keywords': [],
                'evidence': [{'span_id': 'invented' if len(calls) == 1 else 's0'}]}]}
    result = describe_unit(unit, 'digest', tmp_path, generate)
    assert len(calls) == 2
    assert result['topics'][0]['evidence'] == [{'ordinal': 0, 'start': 0, 'end': 10, 'quote': 'האשה נקנית'}]


def test_generation_checkpoints_progress_before_next_unit(tmp_path, monkeypatch):
    import json
    from mekorot_search.generation import generate_package
    from mekorot_search import worker
    monkeypatch.setattr(worker, 'unload_worker', lambda: None)
    monkeypatch.setenv('MEKOROT_GPU_LOCK', str(tmp_path / 'gpu.lock'))
    output = tmp_path / 'descriptions.json'
    units = [{'id': str(i), 'unit_type': 'sugya', 'segments': [{'ref': 'a', 'text': 'האשה נקנית'}]} for i in range(2)]
    class Generator:
        digest = 'test'
        calls = 0
        def __call__(self, prompt, schema):
            if self.calls:
                progress = json.loads(output.read_text())
                assert len(progress['annotations']) == 1
                assert progress['complete'] is False
            self.calls += 1
            return {'summary': 'קניין', 'topics': [{'label': 'קידושין', 'keywords': [], 'evidence': [{'span_id': 's0'}]}]}
        def unload(self):
            pass
    generate_package({'snapshot': 's', 'units': units}, output, tmp_path / 'cache', Generator())
    assert json.loads(output.read_text())['complete'] is True


def test_generation_can_batch_two_independent_units(tmp_path, monkeypatch):
    import threading
    from mekorot_search.generation import generate_package
    from mekorot_search import worker
    monkeypatch.setattr(worker, 'unload_worker', lambda: None)
    monkeypatch.setenv('MEKOROT_GPU_LOCK', str(tmp_path / 'gpu.lock'))
    barrier = threading.Barrier(2)
    class Generator:
        digest = 'test'
        def __call__(self, prompt, schema):
            barrier.wait(timeout=5)
            return {'summary': 'קניין', 'topics': [{'label': 'קידושין', 'keywords': [], 'evidence': [{'span_id': 's0'}]}]}
        def unload(self):
            pass
    units = [{'id': str(i), 'unit_type': 'sugya', 'segments': [{'ref': 'a', 'text': 'האשה נקנית'}]} for i in range(2)]
    result = generate_package({'snapshot': 's', 'units': units}, tmp_path / 'out.json', tmp_path / 'cache', Generator(), workers=2)
    assert result['completed'] == 2
    assert not result['failures']


def test_evaluation_keeps_evidence_without_duplicating_annotations():
    from mekorot_search.comparison import compact_response
    source = {'snapshot': 's', 'results': [{'id': 'u', 'ref': 'a', 'score': 1,
              'description': {'summary': 'large annotation'}, 'context': [],
              'matches': [{'id': 'p', 'text': 'duplicate', 'score': 1, 'routes': ['direct'],
                           'spans': [{'ordinal': 0, 'start': 0, 'end': 3, 'text': 'אבג'}]}]}]}
    saved = compact_response(source)
    assert 'description' not in saved['results'][0]
    assert 'text' not in saved['results'][0]['matches'][0]
    assert saved['results'][0]['matches'][0]['spans'][0]['text'] == 'אבג'
    assert 'description' in source['results'][0]


def test_description_review_shows_human_source_references():
    from mekorot_search.preparation import review_markdown
    annotations = {'opaque-id': {'summary': 'קניין', 'topics': [{'label': 'קידושין', 'keywords': [],
                   'evidence': [{'ordinal': 0, 'start': 0, 'end': 4, 'quote': 'האשה'}]}]}}
    units = {'opaque-id': {'source_ref': 'Kiddushin sugya-0001', 'ref': 'קידושין ב', 'segments': [{'ref': 'Kiddushin 2a:1'}]}}
    rendered = review_markdown(annotations, units)
    assert 'Kiddushin sugya-0001' in rendered
    assert 'Kiddushin 2a:1' in rendered
    assert 'opaque-id' in rendered


def test_doctor_rejects_database_collation_mismatch(monkeypatch):
    from contextlib import contextmanager
    from types import SimpleNamespace
    from mekorot_search import operations, core
    import httpx
    class Database:
        def execute(self, sql):
            value = ({'extversion': '0.8.7'} if 'pg_extension' in sql else
                     {'version_num': '0002'} if 'alembic' in sql else
                     {'stored': '2.41', 'actual': '2.36'})
            return SimpleNamespace(fetchone=lambda: value)
    @contextmanager
    def connect():
        yield Database()
    monkeypatch.setattr(core, 'connect', connect)
    monkeypatch.setattr(operations.subprocess, 'run', lambda *a, **k: SimpleNamespace(returncode=0, stdout='test GPU', stderr=''))
    monkeypatch.setattr(operations, 'manifest', lambda: {})
    def offline(*args, **kwargs):
        raise httpx.ConnectError('test offline')
    monkeypatch.setattr(operations.httpx, 'get', offline)
    assert operations.doctor()['checks']['database']['ready'] is False
