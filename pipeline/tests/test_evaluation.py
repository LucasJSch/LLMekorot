import pytest
import copy
import json
from pathlib import Path

from mekorot_search.evaluation import score, validate, load_dataset, review_markdown, evaluate, question_metrics

DATASET = Path(__file__).resolve().parents[1] / 'evaluation/questions.json'


def test_external_questions_are_retained_but_not_scored():
    assert question_metrics({'support_status': 'external', 'evidence_groups': []}, []) is None
    assert question_metrics({'support_status': 'partial', 'evidence_groups': [[{'unit_id': 'a'}]]}, ['a']) is None
    assert question_metrics({'support_status': 'supported', 'evidence_groups': [[{'unit_id': 'a'}]]}, ['a'])['hit@5'] == 1


def test_metrics_with_alternatives_and_multiple_groups():
    groups = [[{'unit_id': 'a'}, {'unit_id': 'b'}], [{'unit_id': 'c'}]]
    assert score(groups, ['x', 'b', 'y', 'c']) == {
        'hit@5': 1, 'hit@8': 1, 'hit@10': 1, 'mrr@10': .5, 'evidence_recall@8': 1.0}
    assert score(groups, ['b'])['evidence_recall@8'] == .5
    assert score(groups, []) == dict.fromkeys(score(groups, []), 0)


def test_validation_rejects_missing_source():
    with pytest.raises(ValueError):
        validate({'questions': [{'id': 'EVAL-001'}]}, {})


def test_pinned_dataset_and_generated_review():
    dataset, units = load_dataset(DATASET)
    assert len(dataset['questions']) == 72
    assert {p['id']: len(p['expected_locators']) for p in dataset['source_pages']} == {'KID-002': 34, 'YEV-121': 48}
    assert {p['id']: len(p['excluded_locators']) for p in dataset['source_pages']} == {'KID-002': 5, 'YEV-121': 5}
    assert all(q['support_status'] == 'supported' for q in dataset['questions'])
    assert (DATASET.parent / 'review.md').read_text(encoding='utf-8') == review_markdown(dataset)
    for mutation in ('unit_id', 'ref', 'excerpt'):
        bad = copy.deepcopy(dataset)
        evidence = bad['questions'][0]['evidence_groups'][0][0]
        if mutation == 'unit_id':
            evidence['unit_id'] = 'absent'
        else:
            evidence['segments'][0][mutation] = 'absent'
        with pytest.raises(ValueError):
            validate(bad, units)


def test_complete_source_coverage_and_v1_compatibility():
    dataset, units = load_dataset(DATASET)
    incomplete = copy.deepcopy(dataset)
    incomplete['questions'].pop()
    with pytest.raises(ValueError, match='coverage'):
        validate(incomplete, units)
    duplicate = copy.deepcopy(dataset)
    duplicate['questions'][1]['source_locator'] = duplicate['questions'][0]['source_locator']
    with pytest.raises(ValueError, match='coverage'):
        validate(duplicate, units)
    old, _ = load_dataset(DATASET.with_name('questions-v1.json'))
    assert len(old['questions']) == 40


def test_cutoffs_and_duplicate_results():
    groups = [[{'unit_id': 'a'}], [{'unit_id': 'b'}]]
    result = score(groups, ['a', 'a'] + ['x'] * 6 + ['b'])
    assert result['mrr@10'] == 1
    assert result['evidence_recall@8'] == .5
    result = score([[{'unit_id': 'b'}]], ['x'] * 9 + ['b'])
    assert result['hit@8'] == 0
    assert result['hit@10'] == 1
    assert result['mrr@10'] == .1


def test_rejects_package_mismatch_and_duplicate_questions(tmp_path):
    dataset, units = load_dataset(DATASET)
    bad = copy.deepcopy(dataset)
    bad['questions'][1]['question'] = bad['questions'][0]['question']
    with pytest.raises(ValueError, match='duplicate'):
        validate(bad, units)
    dataset['package_path'] = str((DATASET.parent / dataset['package_path']).resolve())
    dataset['package_sha256'] = '0' * 64
    path = tmp_path / 'bad.json'
    path.write_text(json.dumps(dataset))
    with pytest.raises(ValueError, match='checksum'):
        load_dataset(path)


def test_evaluation_report_and_snapshot_guard(tmp_path, monkeypatch):
    from mekorot_search import core
    dataset, _ = load_dataset(DATASET)
    core.import_package(DATASET.parent / dataset['package_path'])
    monkeypatch.setenv('MEKOROT_COMMIT', 'test-implementation')
    metrics = evaluate(DATASET, tmp_path / 'run')
    report = json.loads((tmp_path / 'run/results.json').read_text())
    assert len(report['questions']) == 72
    assert report['question_counts'] == {'total': 72, 'scored': 72, 'excluded': 0}
    assert all(q['metrics'] is not None for q in report['questions'])
    assert report['metrics'] == metrics
    assert set(report['breakdowns']['primary_corpus']) == {'bavli'}
    assert (tmp_path / 'run/report.md').is_file()
    monkeypatch.setattr(core, 'search', lambda *args, **kwargs: {'snapshot': 'other', 'results': []})
    with pytest.raises(ValueError, match='snapshot changed'):
        evaluate(DATASET, tmp_path / 'bad-run')
    assert not (tmp_path / 'bad-run').exists()
