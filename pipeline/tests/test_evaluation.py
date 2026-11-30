import pytest
import copy
import json
from pathlib import Path

from mekorot_search.evaluation import score, validate, load_dataset, review_markdown, evaluate

DATASET = Path(__file__).resolve().parents[1] / 'evaluation/questions.json'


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
    assert len(dataset['questions']) == 40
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
    assert len(report['questions']) == 40
    assert report['metrics'] == metrics
    assert set(report['breakdowns']['primary_corpus']) == {'bavli', 'mishnah', 'tosefta'}
    assert (tmp_path / 'run/report.md').is_file()
    monkeypatch.setattr(core, 'search', lambda *args, **kwargs: {'snapshot': 'other', 'results': []})
    with pytest.raises(ValueError, match='snapshot changed'):
        evaluate(DATASET, tmp_path / 'bad-run')
    assert not (tmp_path / 'bad-run').exists()
