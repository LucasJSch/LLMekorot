import gzip,json,statistics,hashlib
from pathlib import Path
from mekorot_search.evaluation import load_dataset
from mekorot_search.locations import location_score
root=Path('pipeline/evaluation/runs/publisher-local-2026-12-03')
checks=[]
assert json.loads((root/'results.json').read_text())['status']=='complete'
for name in ('chidon','zichru'):
    path=Path(f'pipeline/evaluation/benchmarks/{name}-v1/questions.json')
    dataset,units=load_dataset(path)
    questions={q['id']:q for q in dataset['questions']}
    directory=root/(name+'-v1');report=json.loads((directory/'results.json').read_text())
    assert report['status']=='complete' and len(report['runs'])==9
    assert report['dataset_sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
    for summary in report['runs']:
        assert summary['status']=='complete'
        with gzip.open(directory/summary['results_file'],'rt') as f:run=json.load(f)
        assert {r['id'] for r in run['questions']}==set(questions)
        assert len(run['questions'])==len(questions)
        assert run['build_id']==report['expected_builds'][run['model']]
        for row in run['questions']:
            response=row['retrieval'];assert response['build_id']==run['build_id']
            assert response['snapshot']==dataset['snapshot']
            assert row['metrics']==location_score(questions[row['id']]['locations'],response['results'])
            for hit in response['results']:
                unit=units[hit['id']]
                for match in hit['matches']:
                    for span in match['spans']:
                        segment=unit['segments'][span['ordinal']]
                        assert span['ref']==segment['ref']
                        assert span['text']==segment['text'][span['start']:span['end']]
        for key,value in run['metrics'].items():
            assert abs(value-statistics.mean(r['metrics'][key] for r in run['questions']))<1e-12
        checks.append({'benchmark':name,'model':run['model'],'strategy':run['strategy'],'questions':len(run['questions']),'status':'verified'})
        print(name,run['model'],run['strategy'],'verified',flush=True)
    lexical=json.loads((directory/'lexical/results.json').read_text())
    assert lexical['status']=='complete' and len(lexical['questions'])==len(questions)
    for row in lexical['questions']:
        assert row['metrics']==location_score(questions[row['id']]['locations'],row['retrieval']['results'])
    assert all((directory/'questions'/(qid+'.md')).is_file() for qid in questions)
    checks.append({'benchmark':name,'strategy':'lexical','questions':len(questions),'status':'verified'})
(root/'verification.json').write_text(json.dumps({'status':'verified','checks':checks,'verified_properties':['Dataset hashes','Fixed build IDs','Question completeness','Recomputed location scores','Exact matched text against pinned corpus offsets','Aggregated metrics','Expanded report coverage']},indent=2)+'\n')
