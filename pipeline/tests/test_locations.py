import pytest
from mekorot_search.locations import parse_location, location_score

@pytest.mark.parametrize('raw,start,end', [('(ב)',4,5),('(ב:-ג.)',5,6),('(ח.-:)',16,17),('(טז-יז:)',32,35),('(קכא:)',243,243)])
def test_hebrew_references(raw,start,end):
    loc=parse_location('Yevamot',raw)
    assert (loc['start'],loc['end']) == (start,end)

@pytest.mark.parametrize('raw', ['(?)','(קכג.)','(ג:-ב.)','(abc)',''])
def test_bad_reference(raw):
    with pytest.raises(ValueError): parse_location('Yevamot',raw)

def test_only_matched_child_counts_and_cutoffs():
    gold=[parse_location('Kiddushin','(ב.)'),parse_location('Kiddushin','(ג:)')]
    miss={'ref':'קידושין 2a–10b', 'corpus':'bavli', 'matches':[{'spans':[{'ref':'קידושין 9a:1'}]}], 'context':[{'ref':'קידושין 2a:1'}]}
    hit={'corpus':'bavli','matches':[{'spans':[{'ref':'קידושין 2a:9'}]}]}
    metrics=location_score(gold,[miss]*7+[hit])
    assert metrics == {'location_hit@5':0,'location_hit@8':1,'location_hit@10':1,'location_mrr@10':1/8,'cited_location_coverage@8':.5}
    assert location_score(gold,[miss]*10+[hit])['location_mrr@10']==0

def test_lexical_segment_and_other_corpus():
    gold=[parse_location('Yevamot','(ב)')]
    hit={'corpus':'bavli','matches':[{'ref':'יבמות 2b:1'}]}
    assert location_score(gold,[hit])['location_hit@5']==1
    assert location_score(gold,[{**hit,'corpus':'mishnah'}])['location_hit@5']==0


def test_schema_v3_loads_pinned_corpus():
    from pathlib import Path
    from mekorot_search.evaluation import load_dataset
    base=Path(__file__).parents[1]/'evaluation/benchmarks'
    for name in ('chidon','zichru'):
        dataset,_=load_dataset(base/(name+'-v1')/'questions.json')
        assert dataset['schema_version']==3
        assert {q['tractate'] for q in dataset['questions']}=={'Kiddushin','Yevamot'}


def test_completed_run_is_not_overwritten(tmp_path):
    from mekorot_search.location_comparison import reserve_output
    reserve_output(tmp_path)
    (tmp_path/'results.json').write_text('{"status":"complete"}')
    with pytest.raises(FileExistsError): reserve_output(tmp_path)


def test_location_runner_preserves_scope_and_marks_operational_failures(tmp_path, monkeypatch):
    import json
    import mekorot_search.location_comparison as module
    gold=parse_location('Kiddushin','(ב.)')
    dataset={'benchmark_id':'fixture','benchmark_version':1,'task_type':'study_question_location','snapshot':'fixed',
             'package_sha256':'hash','label_basis':'publisher', 'questions':[{'id':'q1','question':'שאלה','tractate':'Kiddushin',
              'locations':[gold], 'publisher_reference':'(ב.)', 'provenance':{'url':'https://example.org','locator':'1'}}]}
    monkeypatch.setattr(module,'MODELS',{'test-model':{}})
    monkeypatch.setattr(module,'load_dataset',lambda _: (dataset,{}))
    monkeypatch.setattr(module,'check_snapshot',lambda _:None)
    monkeypatch.setattr(module,'checksum',lambda _:'dataset-hash')
    monkeypatch.setattr(module,'lexical_evaluate',lambda *a:{'status':'complete','metrics':module.location_score([],[])})
    calls=[]
    def retrieve(question,**kwargs):
        calls.append((question,kwargs))
        if kwargs['strategy']=='hierarchy': raise RuntimeError('worker unavailable')
        return {'snapshot':'fixed','build_id':'build','provenance':{'prepared_hash':'p','annotation_hash':'a'},
                'timing':{'total_seconds':.1}, 'results':[{'id':'unit','ref':'parent','corpus':'bavli',
                'matches':[{'spans':[{'ref':'קידושין 2a:1','text':'טקסט'}]}]}]}
    monkeypatch.setattr(module,'retrieve',retrieve)
    result=module.compare_locations('unused',tmp_path,expected_builds={'test-model':'build'})
    assert [r['status'] for r in result['runs']]==['complete','failed','complete']
    assert result['runs'][1]['metrics'] is None
    assert result['runs'][0]['metrics']['location_hit@8']==1
    assert all(q=='שאלה' and set(kw)=={'model','strategy'} for q,kw in calls)
    assert json.loads((tmp_path/'results.json').read_text())['status']=='failed'


def test_build_change_between_strategies_is_rejected(tmp_path,monkeypatch):
    import mekorot_search.location_comparison as m
    from pathlib import Path
    path=Path(__file__).parents[1]/'evaluation/benchmarks/chidon-v1/questions.json'
    dataset,units=m.load_dataset(path);dataset['questions']=dataset['questions'][:1]
    monkeypatch.setattr(m,'load_dataset',lambda _: (dataset,units))
    monkeypatch.setattr(m,'MODELS',{'model':{}})
    monkeypatch.setattr(m,'check_snapshot',lambda _:None)
    monkeypatch.setattr(m,'lexical_evaluate',lambda *a:{'status':'complete','metrics':{}})
    def retrieve(q,**kw):
        return {'snapshot':dataset['snapshot'],'build_id':'original' if kw['strategy']=='direct' else 'changed',
                'provenance':{'prepared_hash':'same','annotation_hash':'same'},'timing':{'total_seconds':.1},'results':[]}
    monkeypatch.setattr(m,'retrieve',retrieve)
    report=m.compare_locations(path,tmp_path,expected_builds={'model':'original'})
    assert [r['status'] for r in report['runs']]==['complete','failed','failed']


def test_baseline_outage_is_reported_and_model_runs_continue(tmp_path,monkeypatch):
    import mekorot_search.location_comparison as m
    from pathlib import Path
    import json
    path=Path(__file__).parents[1]/'evaluation/benchmarks/chidon-v1/questions.json'
    dataset,units=m.load_dataset(path);dataset['questions']=dataset['questions'][:1]
    monkeypatch.setattr(m,'load_dataset',lambda _: (dataset,units))
    monkeypatch.setattr(m,'MODELS',{'model':{}})
    monkeypatch.setattr(m,'check_snapshot',lambda _:None)
    def outage(*a): raise RuntimeError('lexical outage')
    monkeypatch.setattr(m,'lexical_evaluate',outage)
    monkeypatch.setattr(m,'retrieve',lambda *a,**k:{'snapshot':dataset['snapshot'],'build_id':'build',
        'provenance':{'prepared_hash':'p','annotation_hash':'a'},'timing':{'total_seconds':.1},'results':[]})
    result=m.compare_locations(path,tmp_path,expected_builds={'model':'build'})
    report=json.loads((tmp_path/'results.json').read_text())
    assert all(r['status']=='complete' for r in result['runs'])
    assert report['status']=='failed' and report['lexical_baseline']['status']=='failed'
    assert 'lexical outage' in report['lexical_baseline']['error']
