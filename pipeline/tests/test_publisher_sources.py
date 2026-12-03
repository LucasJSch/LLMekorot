from pathlib import Path
import pytest
from mekorot_search.publisher_sources import chidon_items, zichru_items, classify_zichru

BASE=Path(__file__).parents[1]/'evaluation/benchmarks'

@pytest.fixture
def source_parsers():
    pytest.importorskip('fitz', reason='install the benchmarks extra to test PDF extraction')
    pytest.importorskip('bs4', reason='install the benchmarks extra to test HTML extraction')

def test_chidon_complete_numbered_rows(source_parsers):
    rows=chidon_items(BASE/'chidon-v1/sources/yevamot.html','Yevamot')
    assert len(rows)==621
    assert rows[0]['locator']=='א' and rows[-1]['locator']=='תרכא'
    assert all(r['question'] and r['publisher_reference'] for r in rows)

def test_pdf_questions_and_answer_key_are_separate(source_parsers):
    rows=zichru_items(BASE/'zichru-v1/sources/review-quiz-vayeira-5787.pdf')
    assert len(rows)==50
    q=rows[30]
    assert q['locator']=='31'
    assert q['publisher_reference']=='קידושין פא'
    assert 'קידושין פא' not in q['question']
    assert 'וַתָבֹא הַבְּכִירָה' in q['question']
    assert classify_zichru(q)[0][0]['start']==162

def test_mixed_source_not_inferred_as_alternative():
    locations,reason=classify_zichru({'question':'טקסט', 'publisher_reference':'ברכות ח, יבמות סג'})
    assert not locations and reason=='mixed_out_of_corpus_references'


def test_all_archived_items_accounted_for_and_no_answer_key_leakage():
    import json
    for name in ('chidon','zichru'):
        directory=BASE/(name+'-v1')
        manifest=json.loads((directory/'manifest.json').read_text())
        audit=json.loads((directory/'audit.json').read_text())
        dataset=json.loads((directory/'questions.json').read_text())
        assert len(audit)==sum(s['item_count'] for s in manifest['sources'])
        assert len({(r['source_id'],r['locator']) for r in audit})==len(audit)
        assert sum(r['status']=='included' for r in audit)==len(dataset['questions'])
        for q in dataset['questions']:
            source=next(r for r in audit if r.get('question_id')==q['id'])
            assert q['question']==source['question']
            assert len(q['question'])<=500
            if name=='zichru': assert q['publisher_reference'] not in q['question']


def test_missing_chidon_reference_is_preserved_for_audit(source_parsers):
    rows=chidon_items(BASE/'chidon-v1/sources/kiddushin.html','Kiddushin')
    assert len(rows)==164 and rows[-1]['publisher_reference']==''


def test_multiple_in_corpus_locations_are_retained():
    locations,reason=classify_zichru({'question':'טקסט','publisher_reference':'יבמות כג, קידושין סח'})
    assert reason is None and {l['tractate'] for l in locations}=={'Kiddushin','Yevamot'}


def test_greeting_is_not_part_of_last_answer_cell(source_parsers):
    row=zichru_items(BASE/'zichru-v1/sources/review-quiz-haazinu-5786.pdf')[-1]
    assert row['publisher_reference']=='יבמות כג'
    assert row['extraction_note']
