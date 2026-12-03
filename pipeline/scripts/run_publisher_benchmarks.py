"""Run the two publisher benchmarks with one frozen three-model build map."""
import argparse
import importlib.metadata
import json
import platform
import subprocess
from pathlib import Path
import httpx
from mekorot_search.location_comparison import active_builds, compare_locations, reserve_output
from mekorot_search.preparation import write_json
from mekorot_search.worker import worker_url

ROOT=Path(__file__).resolve().parents[1]/'evaluation'


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    output=args.output.resolve();reserve_output(output)
    builds=active_builds()
    write_json(output/'builds.json',builds)
    environment={'python':platform.python_version(),'platform':platform.platform(),
                 'packages':{name:importlib.metadata.version(name) for name in ('torch','transformers','psycopg','pymupdf')},
                 'worker':httpx.get(worker_url()+'/health',timeout=10).json(),
                 'gpu':subprocess.check_output(['nvidia-smi','--query-gpu=name,driver_version,memory.total','--format=csv,noheader'],text=True).strip()}
    write_json(output/'environment.json',environment)
    reports={}
    for name in ('chidon','zichru'):
        result=compare_locations(ROOT/'benchmarks'/(name+'-v1')/'questions.json',output/(name+'-v1'),expected_builds=builds)
        reports[name]=json.loads((output/(name+'-v1')/'results.json').read_text())
        write_json(output/'results.json',{'status':'running','benchmarks':{k:{'status':v['status'],'results_file':f'{k}-v1/results.json'} for k,v in reports.items()}})
    status='complete' if all(r['status']=='complete' for r in reports.values()) else 'failed'
    write_json(output/'results.json',{'status':status,'benchmarks':{k:{'status':v['status'],'results_file':f'{k}-v1/results.json'} for k,v in reports.items()}})
    lines=['# Separate retrieval benchmarks','',
           'These are different tasks and gold-label types. Scores are not pooled or directly interchangeable. The legacy benchmark remains unchanged.','',
           '## Legacy 72-question development benchmark','',
           '[Expanded historical report](../parent-child-local/report.md). Gold: assistant-authored expected source IDs and exact excerpts, awaiting user review.','',
           '| Model | Direct Hit@8 | Hierarchy Hit@8 | Combined Hit@8 |','|---|---:|---:|---:|']
    legacy=json.loads((ROOT/'runs/parent-child-local/results.json').read_text())
    for model in builds:
        runs={r['strategy']:r for r in legacy['runs'] if r['model']==model}
        lines.append('| '+model+' | '+' | '.join(f"{runs[s]['metrics']['hit@8']:.3f}" for s in ('direct','hierarchy','combined'))+' |')
    for name,report in reports.items():
        lines += ['',f'## {name.title()} v1 — publisher-location task','',f'[Expanded passages and publisher references]({name}-v1/report.md). Status: {report["status"]}.','',
                  '| Model | Direct Location Hit@8 | Hierarchy Location Hit@8 | Combined Location Hit@8 |','|---|---:|---:|---:|']
        for model in builds:
            runs={r['strategy']:r for r in report['runs'] if r['model']==model}
            values=[f"{runs[s]['metrics']['location_hit@8']:.3f}" if runs[s]['metrics'] else 'FAILED' for s in ('direct','hierarchy','combined')]
            lines.append('| '+model+' | '+' | '.join(values)+' |')
        baseline=report['lexical_baseline']
        lines+=['',f'Lexical baseline: {baseline["status"]}; '+json.dumps(baseline['metrics'])+'.','']
    lines+=['','Location matches only establish that a returned matched child reaches a cited page/amud. They do not establish answer correctness. Exact-answer metrics are N/A for Chidon and Zichru.','']
    (output/'report.md').write_text('\n'.join(lines))
    return 0 if status=='complete' else 1

if __name__=='__main__': raise SystemExit(main())
