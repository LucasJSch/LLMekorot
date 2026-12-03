"""Controlled nine-run development benchmark; no generated questions or gold labels."""
import math
import html
import os
import statistics
import subprocess
from datetime import datetime, timezone
from pathlib import Path
import psycopg

from . import core
from .evaluation import load_dataset, score, checksum, evaluate
from .models import MODELS
from .preparation import write_json
from .retrieval import retrieve


def render_hit(hit):
    """Render the highest-ranked exact child passage for a parent hit."""
    passage = hit['matches'][0]
    quotation = '\n'.join(span['text'] for span in passage['spans'])
    references = ', '.join(dict.fromkeys(span['ref'] for span in passage['spans']))
    return f"**{html.escape(hit['ref'])}** ({html.escape(references)})\n\n<div dir=\"rtl\">{html.escape(quotation).replace(chr(10), '<br>')}</div>"


def compact_response(response):
    results = []
    for hit in response['results']:
        results.append({**{k: v for k, v in hit.items() if k not in {'description', 'matches'}},
                        'matches': [{k: v for k, v in p.items() if k != 'text'} for p in hit['matches']]})
    return {**response, 'results': results}


def excerpt_recall(groups, results, units, expanded=False):
    coverage = {}
    for result in results[:8]:
        covered = coverage.setdefault(result['id'], set())
        for passage in result['matches']:
            for span in passage['spans']:
                covered.update((span['ordinal'], n) for n in range(span['start'], span['end']))
        if expanded:
            for segment in result['context']:
                covered.update((segment['ordinal'], n) for n in range(len(segment['text'])))

    def supported(evidence):
        covered = coverage.get(evidence['unit_id'], set())
        for gold in evidence['segments']:
            found = False
            for ordinal, segment in enumerate(units[evidence['unit_id']]['segments']):
                if segment['ref'] != gold['ref']:
                    continue
                start = segment['text'].find(gold['excerpt'])
                while start >= 0:
                    if all((ordinal, n) in covered for n in range(start, start + len(gold['excerpt']))):
                        found = True
                        break
                    start = segment['text'].find(gold['excerpt'], start+1)
            if not found:
                return False
        return True
    return sum(any(supported(e) for e in group) for group in groups) / len(groups) if groups else 0


def compare(dataset_path, output):
    dataset, units = load_dataset(dataset_path)
    if dataset.get('schema_version') == 3:
        from .location_comparison import compare_locations
        return compare_locations(dataset_path, output)
    output = Path(output)
    commit = os.getenv('MEKOROT_COMMIT') or subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    report = {'snapshot': dataset['snapshot'], 'dataset_sha256': checksum(dataset_path),
              'package_sha256': dataset['package_sha256'], 'implementation_commit': commit,
              'created_at': datetime.now(timezone.utc).isoformat(),
              'label_status': 'development labels awaiting user review', 'runs': []}
    # Re-run the unchanged full-question lexical baseline, preserving old report files.
    report['lexical_baseline'] = evaluate(dataset_path, output / 'lexical')
    shared = None
    for model in MODELS:
        for strategy in ('direct', 'hierarchy', 'combined'):
            run = {'model': model, 'strategy': strategy, 'questions': [], 'status': 'complete'}
            try:
                warmup = retrieve(dataset['questions'][0]['question'], model=model, strategy=strategy)
                expected_build = warmup['build_id']
                identity = (warmup['provenance']['prepared_hash'], warmup['provenance']['annotation_hash'])
                if shared is not None and identity != shared:
                    raise ValueError('comparison requires identical passages and descriptions across models')
                shared = identity
                run['provenance'] = warmup['provenance']
                run['build_id'] = expected_build
                run['warmup'] = warmup['timing']
                for question in dataset['questions']:
                    response = retrieve(question['question'], model=model, strategy=strategy)
                    if response['snapshot'] != dataset['snapshot'] or response['build_id'] != expected_build:
                        raise ValueError('snapshot/build changed during comparison')
                    result = response['results']
                    metrics = score(question['evidence_groups'], [r['id'] for r in result])
                    metrics['matched_excerpt_recall@8'] = excerpt_recall(question['evidence_groups'], result, units)
                    metrics['expanded_excerpt_recall@8'] = excerpt_recall(question['evidence_groups'], result, units, True)
                    if strategy != 'direct':
                        groups = question['evidence_groups']
                        parents = set(response['candidate_sugyot'])
                        metrics['candidate_sugya_recall@20'] = sum(any(e['unit_id'] in parents for e in g) for g in groups)/len(groups)
                    run['questions'].append({'id': question['id'], 'question': question['question'],
                                             'tractate': question['tractate'], 'metrics': metrics,
                                             'retrieval': compact_response(response)})
                rows = run['questions']
                run['metrics'] = {k: statistics.mean(r['metrics'][k] for r in rows) for k in rows[0]['metrics']}
                run['tractates'] = {t: {k: statistics.mean(r['metrics'][k] for r in rows if r['tractate'] == t)
                                          for k in rows[0]['metrics']} for t in {r['tractate'] for r in rows}}
                times = sorted(r['retrieval']['timing']['total_seconds'] for r in rows)
                run['latency'] = {'warm_median_seconds': statistics.median(times),
                                  'warm_p95_seconds': times[math.ceil(.95*len(times))-1]}
            except (RuntimeError, ValueError, psycopg.Error) as exc:
                run.update(status='failed', error=str(exc), metrics=None)
            report['runs'].append(run)
            write_json(output / model / strategy / 'results.json', run)
            write_json(output / 'results.json', {**report, 'runs': [
                {**{k: v for k, v in item.items() if k != 'questions'},
                 'question_count': len(item['questions']),
                 'results_file': f"{item['model']}/{item['strategy']}/results.json"}
                for item in report['runs']]})
    render_report(report, dataset, output)
    return {'runs': [{'model': r['model'], 'strategy': r['strategy'], 'status': r['status'], 'metrics': r['metrics']} for r in report['runs']]}


def render_report(report, dataset, output):
    """Render stored run data without repeating a benchmark."""
    lines = ['# Three-model parent–child retrieval comparison', '',
             'Development set; unreviewed labels from two source pages. Operational failures are not zero retrieval scores.', '',
             '| Model | Strategy | Status | Hit@8 | MRR@10 | Matched excerpt recall@8 |',
             '|---|---|---|---:|---:|---:|']
    for run in report['runs']:
        values = [f"{run['metrics'][k]:.3f}" if run['metrics'] else 'N/A' for k in ('hit@8', 'mrr@10', 'matched_excerpt_recall@8')]
        lines.append('| ' + ' | '.join([run['model'], run['strategy'], run['status'], *values]) + ' |')
        if run.get('error'):
            lines += ['', f"{run['model']} / {run['strategy']}: {run['error']}", '']
    lines += ['', '## Per-question model disagreements', '']
    for question in dataset['questions']:
        choices = []
        for run in report['runs']:
            if run['status'] == 'complete' and run['strategy'] == 'combined':
                row = next(r for r in run['questions'] if r['id'] == question['id'])
                choices.append((run['model'], [r['id'] for r in row['retrieval']['results'][:8]]))
        if len({tuple(ids) for _, ids in choices}) > 1:
            lines += [f"### {question['id']}", '', question['question'], '']
            for model, _ in choices:
                run = next(r for r in report['runs'] if r['model'] == model and r['strategy'] == 'combined')
                row = next(r for r in run['questions'] if r['id'] == question['id'])
                lines += [f'#### {model}', '']
                for rank, hit in enumerate(row['retrieval']['results'][:8], 1):
                    lines += [f'{rank}. {render_hit(hit)}', '']
    (Path(output) / 'report.md').write_text('\n'.join(lines) + '\n')
