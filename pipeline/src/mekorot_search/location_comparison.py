"""Separate, location-only publisher benchmarks against fixed active builds."""
import gzip
import html
import json
import math
import statistics
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from . import core
from .evaluation import checksum, load_dataset
from .locations import location_score
from .models import MODELS
from .preparation import write_json
from .retrieval import retrieve


def reserve_output(output):
    output=Path(output)
    output.mkdir(parents=True,exist_ok=True)
    # Exclusive creation also prevents concurrent processes sharing a destination.
    with (output/'run.lock').open('x') as lock:
        lock.write(datetime.now(timezone.utc).isoformat())
    if (output/'results.json').exists():
        raise FileExistsError(f'run output already exists: {output}')


def identity(path,dataset):
    return {'benchmark_id':dataset['benchmark_id'],'benchmark_version':dataset['benchmark_version'],
            'task_type':dataset['task_type'],'snapshot':dataset['snapshot'],
            'dataset_sha256':checksum(path),'package_sha256':dataset['package_sha256'],
            'implementation_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
            'created_at':datetime.now(timezone.utc).isoformat(),
            'query_options':{'filters':None,'parent_limit':10,'query_rewrite':False},
            'label_basis':dataset['label_basis'],
            'exact_answer_metrics':'N/A: publisher locations are not exact answer labels',
            'precision_counts':dict(Counter(l['precision'] for q in dataset['questions'] for l in q['locations']))}


def check_snapshot(dataset):
    with core.connect() as db:
        active=db.execute('SELECT name,manifest_sha256 FROM snapshots WHERE active').fetchone()
    if not active or active['name']!=dataset['snapshot'] or active['manifest_sha256']!=dataset['package_sha256']:
        raise ValueError('active snapshot differs from pinned benchmark package')


def aggregate(rows):
    valid=[r for r in rows if r.get('metrics') is not None]
    return {k:statistics.mean(r['metrics'][k] for r in valid) if valid else None
            for k in location_score([],[])}


def lexical_evaluate(path,output):
    dataset,_=load_dataset(path)
    output=Path(output);reserve_output(output)
    rows=[]; error=None
    try:
        check_snapshot(dataset)
        for q in dataset['questions']:
            response=core.search(q['question'],limit=10)
            if response['snapshot']!=dataset['snapshot']: raise ValueError('snapshot changed during lexical run')
            rows.append({'id':q['id'],'tractate':q['tractate'],'question':q['question'],
                         'publisher_reference':q['publisher_reference'],'locations':q['locations'],
                         'metrics':location_score(q['locations'],response['results']), 'retrieval':response})
    except Exception as exc:
        error=f'{type(exc).__name__}: {exc}'
    report={**identity(path,dataset),'status':'failed' if error else 'complete', 'error':error,'query_options':{'mode':'all_terms','limit':10,'filters':None},
            'question_count':len(rows),'expected_question_count':len(dataset['questions']),
            'metrics':None if error else aggregate(rows),'questions':rows}
    write_json(output/'results.json',report)
    lines=['# Publisher-location lexical baseline','',
           'Unchanged full question, all-terms search, no filters. Only matched segments count.','',
           json.dumps(report['metrics'],ensure_ascii=False),str(error or ''),'']
    for row in rows:
        lines += [f'## {row["id"]}','',row['question'],'',f'Publisher: {row["publisher_reference"]}','']
        for hit in row['retrieval']['results']:
            lines += [f'**{hit["ref"]}**','']+[f'> {s["ref"]}: {s["text"]}' for s in hit['matches']]+['']
    (output/'report.md').write_text('\n'.join(lines)+'\n')
    return {k:v for k,v in report.items() if k!='questions'}


def save_run(output,run):
    target=output/run['model']/run['strategy'];target.mkdir(parents=True,exist_ok=True)
    with gzip.open(target/'results.json.gz','wt',encoding='utf-8') as f:
        json.dump(run,f,ensure_ascii=False,separators=(',',':'))


def run_summary(run):
    return {**{k:v for k,v in run.items() if k!='questions'},'question_count':len(run['questions']),
            'results_file':f'{run["model"]}/{run["strategy"]}/results.json.gz'}


def active_builds():
    with core.connect() as db:
        snapshot=core.active(db)
        rows=db.execute('SELECT model,id FROM retrieval_builds WHERE snapshot=%s AND active AND complete', (snapshot,)).fetchall()
    result={r['model']:r['id'] for r in rows}
    if set(result)!=set(MODELS): raise ValueError('all three active complete builds are required')
    return result


def compare_locations(path,output,expected_builds=None):
    dataset,_=load_dataset(path)
    output=Path(output);reserve_output(output);check_snapshot(dataset)
    expected_builds=active_builds() if expected_builds is None else dict(expected_builds)
    if set(expected_builds)!=set(MODELS): raise ValueError('expected build map does not cover models')
    report={**identity(path,dataset),'status':'running','runs':[],'expected_builds':expected_builds}
    write_json(output/'results.json',report)
    try:
        report['lexical_baseline']=lexical_evaluate(path,output/'lexical')
    except Exception as exc:
        report['lexical_baseline']={'status':'failed','error':f'{type(exc).__name__}: {exc}','metrics':None}
        write_json(output/'lexical'/'results.json',report['lexical_baseline'])
    shared=None
    for model in MODELS:
        for strategy in ('direct','hierarchy','combined'):
            run={'model':model,'strategy':strategy,'questions':[],'status':'running','metrics':None}
            report['runs'].append(run)
            try:
                warmup=retrieve(dataset['questions'][0]['question'],model=model,strategy=strategy)
                if warmup['build_id']!=expected_builds[model]: raise ValueError('active build changed from pinned comparison build')
                run.update(build_id=warmup['build_id'],provenance=warmup['provenance'],warmup=warmup['timing'])
                current=(warmup['provenance']['prepared_hash'],warmup['provenance']['annotation_hash'])
                if shared is not None and shared!=current: raise ValueError('models do not share passages/descriptions')
                shared=current
                for n,q in enumerate(dataset['questions'],1):
                    response=retrieve(q['question'],model=model,strategy=strategy)
                    if response['snapshot']!=dataset['snapshot'] or response['build_id']!=run['build_id']:
                        raise ValueError('snapshot/build changed during run')
                    from .comparison import compact_response
                    run['questions'].append({'id':q['id'],'tractate':q['tractate'],
                                             'metrics':location_score(q['locations'],response['results']),
                                             'retrieval':compact_response(response)})
                    if n%25==0:
                        write_json(output/'progress.json',{'model':model,'strategy':strategy,'completed':n,'total':len(dataset['questions']),
                                                         'updated_at':datetime.now(timezone.utc).isoformat()})
                    if n%100==0: save_run(output,run)
                run['status']='complete';run['metrics']=aggregate(run['questions'])
                run['tractates']={t:aggregate([r for r in run['questions'] if r['tractate']==t]) for t in sorted({r['tractate'] for r in run['questions']})}
                times=sorted(r['retrieval']['timing']['total_seconds'] for r in run['questions'])
                run['latency']={'warm_median_seconds':statistics.median(times),'warm_p95_seconds':times[math.ceil(.95*len(times))-1]}
            except Exception as exc:
                run.update(status='failed',error=f'{type(exc).__name__}: {exc}',metrics=None)
            save_run(output,run)
            write_json(output/'results.json',{**report,'runs':[run_summary(r) for r in report['runs']]})
            print(f'{dataset["benchmark_id"]}: {model}/{strategy} {run["status"]} ({len(run["questions"])} questions)',flush=True)
    report['status']='complete' if all(r['status']=='complete' for r in report['runs']) and report['lexical_baseline']['status']=='complete' else 'failed'
    write_json(output/'results.json',{**report,'runs':[run_summary(r) for r in report['runs']]})
    render_location_report(report,dataset,output)
    return {'status':report['status'],'runs':[run_summary(r) for r in report['runs']]}


def render_location_report(report,dataset,output):
    lines=[f'# {dataset["benchmark_id"].title()} — three-model location benchmark','',
           f'Questions: {len(dataset["questions"])}. Task: {dataset["task_type"]}. Status: {report["status"]}.','',
           'Hit@K ranks parents, but only an actual matched child overlapping a cited location counts. Neighboring context and the parent range do not count. MRR@10 uses the first matching parent. Coverage@8 is the fraction of distinct cited locations reached, not answer completeness. Daf-only references accept both amudim.','',
           '**Exact answer / supporting excerpt metrics: N/A.** Publisher locations have not been individually reviewed by the user.','',
           f'Dataset SHA-256: `{report["dataset_sha256"]}`. Implementation: `{report["implementation_commit"]}`.','',
           'Location precision: '+json.dumps(report['precision_counts'])+'.','',
           '| Model | Strategy | Status | Location Hit@5 | Location Hit@8 | Location Hit@10 | Location MRR@10 | Coverage@8 | Median / p95 seconds |',
           '|---|---|---|---:|---:|---:|---:|---:|---:|']
    for run in report['runs']:
        metrics=run.get('metrics') or dict.fromkeys(location_score([],[]))
        latency=run.get('latency',{})
        timing=f'{latency["warm_median_seconds"]:.3f} / {latency["warm_p95_seconds"]:.3f}' if latency else 'N/A'
        lines.append('| '+' | '.join([run['model'],run['strategy'],run['status'],*[f'{v:.3f}' if v is not None else 'N/A' for v in metrics.values()],timing])+' |')
        if run.get('error'): lines+=['',run['error'],'']
    lines+=['','Lexical baseline (same questions, all terms): '+json.dumps({k:report['lexical_baseline'].get(k) for k in ('status','metrics','error')}), '',
            '## Expanded per-question review','',
            'Each question links to the publisher label and shows the top eight combined-strategy results with exact returned text. Full direct/hierarchy results are in compressed JSON.','']
    combined={r['model']:{q['id']:q for q in r['questions']} for r in report['runs'] if r['strategy']=='combined'}
    detail_dir=Path(output)/'questions'
    detail_dir.mkdir(exist_ok=True)
    overview=lines
    for q in dataset['questions']:
        lines=[]
        lines += [f'### {q["id"]}','',q['question'],'',
                  f'Publisher reference: **{q["publisher_reference"]}** ([source]({q["provenance"]["url"]}), item {q["provenance"]["locator"]}).','']
        hits={m:rows[q['id']]['metrics']['location_hit@8'] for m,rows in combined.items() if q['id'] in rows}
        lines+=['Location Hit@8: '+json.dumps(hits)+('. **Models disagree.**' if len(set(hits.values()))>1 else ''),'']
        for model,rows in combined.items():
            if q['id'] not in rows: continue
            lines += [f'#### {model}','']
            for rank,hit in enumerate(rows[q['id']]['retrieval']['results'][:8],1):
                # Render every matched child: a lower child can be the location hit.
                lines += [f'{rank}. **{html.escape(hit["ref"])}**','']
                for match in hit['matches']:
                    refs=', '.join(dict.fromkeys(s['ref'] for s in match['spans']))
                    text='\n'.join(s['text'] for s in match['spans'])
                    lines += [f'{html.escape(refs)}','',f'<div dir="rtl">{html.escape(text).replace(chr(10),"<br>")}</div>','']
        (detail_dir/(q['id']+'.md')).write_text('\n'.join(lines)+'\n')
        overview += [f'- [{q["id"]}](questions/{q["id"]}.md) — {q["publisher_reference"]}; Location Hit@8: '+json.dumps(hits)]
    (Path(output)/'report.md').write_text('\n'.join(overview)+'\n')
