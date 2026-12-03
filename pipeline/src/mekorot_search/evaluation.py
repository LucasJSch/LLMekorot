"""Snapshot-pinned retrieval evaluation; labels never depend on search results."""
import hashlib
import json
import os
import subprocess
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def checksum(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def score(groups, retrieved):
    ranks = {identifier: i for i, identifier in reversed(list(enumerate(retrieved[:10], 1)))}
    group_ranks = [min((ranks.get(x['unit_id'], 11) for x in group), default=11) for group in groups]
    first = min(group_ranks, default=11)
    return {**{f'hit@{k}': int(first <= k) for k in (5, 8, 10)},
            'mrr@10': 1 / first if first <= 10 else 0,
            'evidence_recall@8': sum(r <= 8 for r in group_ranks) / len(groups) if groups else 0}


def question_metrics(question, retrieved):
    if question.get('support_status', 'supported') != 'supported':
        return None
    return score(question['evidence_groups'], retrieved)


def validate(dataset, units):
    try:
        version = dataset['schema_version']
        if version == 3:
            from .locations import validate_locations
            return validate_locations(dataset, units)
        if version not in (1, 2) or dataset['language'] != 'he':
            raise ValueError('unsupported evaluation schema or language')
        questions = dataset['questions']
        if not questions:
            raise ValueError('empty evaluation dataset')
        ids, texts = set(), set()
        counts = Counter()
        coverage = Counter()
        pages = {}
        if version == 2:
            for page in dataset['source_pages']:
                if page['id'] in pages or not page['expected_locators'] or len(set(page['expected_locators'])) != len(page['expected_locators']):
                    raise ValueError('invalid source page manifest')
                exclusions = page.get('excluded_locators', {})
                if not set(exclusions) <= set(page['expected_locators']) or not all(exclusions.values()):
                    raise ValueError('invalid source exclusions')
                pages[page['id']] = page
        for q in questions:
            if q['id'] in ids or q['question'] in texts or not q['question'].strip():
                raise ValueError('duplicate or empty question')
            ids.add(q['id']); texts.add(q['question'])
            counts[q['tractate'], q['primary_corpus']] += 1
            if q['review_status'] not in {'awaiting_user_review', 'approved', 'needs_revision'} or not q['category']:
                raise ValueError('invalid review status or category')
            for field in ('url', 'publisher', 'locator', 'accessed', 'adaptation'):
                if not q['provenance'][field]:
                    raise ValueError(f'missing provenance {field}')
            support = q.get('support_status', 'supported')
            if support not in {'supported', 'partial', 'external'}:
                raise ValueError('invalid support status')
            if version == 2:
                page = pages[q['source_page_id']]
                coverage[q['source_page_id'], q['source_locator']] += 1
                if q['provenance']['url'] != page['url']:
                    raise ValueError('question source URL differs from source manifest')
                if support != 'supported' and not q.get('support_note'):
                    raise ValueError('unscored question requires an explanation')
            if (support == 'supported' and not q['evidence_groups']) or not q['rationale']:
                raise ValueError('missing evidence or rationale')
            primary_present = False
            for group in q['evidence_groups']:
                if not group:
                    raise ValueError('empty evidence group')
                for evidence in group:
                    unit = units[evidence['unit_id']]
                    primary_present |= unit['corpus'] == q['primary_corpus'] and (version == 2 or q['tractate'] in unit['source_ref'])
                    if not evidence['segments']:
                        raise ValueError('empty supporting segments')
                    for segment in evidence['segments']:
                        if not segment['excerpt'] or not any(
                            s['ref'] == segment['ref'] and segment['excerpt'] in s['text']
                            for s in unit['segments']
                        ):
                            raise ValueError(f"invalid excerpt for {q['id']}")
            if support == 'supported' and not primary_present:
                raise ValueError(f"missing primary corpus evidence for {q['id']}")
        expected = Counter({(t, c): n for t in ('Kiddushin', 'Yevamot')
                            for c, n in [('bavli', 14), ('mishnah', 3), ('tosefta', 3)]})
        if version == 1 and (counts != expected or ids != {f'EVAL-{i:03}' for i in range(1, 41)}):
            raise ValueError('expected 40 questions with the agreed distribution')
        if version == 2:
            expected_coverage = Counter({(page['id'], locator): 1 for page in pages.values() for locator in page['expected_locators']
                                         if locator not in page.get('excluded_locators', {})})
            if coverage != expected_coverage:
                raise ValueError('source coverage mismatch: missing, duplicate, or unexpected subquestions')
    except (KeyError, TypeError) as exc:
        raise ValueError(f'invalid evaluation data: {exc}') from exc


def load_dataset(path):
    path = Path(path).resolve()
    dataset = json.loads(path.read_text(encoding='utf-8'))
    package = (path.parent / dataset['package_path']).resolve()
    if checksum(package) != dataset['package_sha256']:
        raise ValueError('package checksum mismatch')
    manifest = json.loads(package.read_text(encoding='utf-8'))
    if manifest['snapshot'] != dataset['snapshot']:
        raise ValueError('package snapshot mismatch')
    units = {}
    for work in manifest['works']:
        file = package.parent / work['file']
        if checksum(file) != work['sha256']:
            raise ValueError(f'corpus checksum mismatch: {file}')
        for line in file.read_text(encoding='utf-8').splitlines():
            unit = json.loads(line)
            units[unit['id']] = unit
    validate(dataset, units)
    return dataset, units


def review_markdown(dataset):
    counts = Counter(q['review_status'] for q in dataset['questions'])
    lines = ['# Hebrew retrieval evaluation review', '',
             'Development benchmark. Corpus QA approval does not approve these labels.', '',
             'Label review status: ' + ', '.join(f'{k}: {v}' for k, v in sorted(counts.items())), '',
             f"Snapshot: `{dataset['snapshot']}`", '',
             'Review whether each question is clear and each evidence group supports it. Alternatives within a group are interchangeable; all groups are required for complete evidence.', '']
    if dataset.get('source_pages'):
        lines += ['Questions with partial support or external-source dependencies have been removed. The source manifest records their locators and reasons; they are not evaluation cases.', '']
        for page in dataset['source_pages']:
            removed = len(page.get('excluded_locators', {}))
            lines += [f"- [{page['id']}]({page['url']}): {len(page['expected_locators']) - removed} retained, {removed} removed", '']
    for q in dataset['questions']:
        p = q['provenance']
        lines += [f"## {q['id']}", '', q['question'], '',
                  f"{q['tractate']} · {q['primary_corpus']} · {q['category']} · {q['review_status']}", '',
                  f"Origin: [{p['publisher']}]({p['url']}) — {p['locator']} ({p['adaptation']}; accessed {p['accessed']}).", '',
                  p.get('note', ''), '',
                  f"[Published answers]({p['answer_url']})" if p.get('answer_url') else '', '',
                  q['rationale'], '']
        if 'support_status' in q:
            note = q.get('support_note', '')
            lines += [(f"Corpus support: **{q['support_status']}**. " + (note if note != q['rationale'] else '')).rstrip(), '']
        for i, group in enumerate(q['evidence_groups'], 1):
            lines += [f'### Evidence group {i}', '']
            for e in group:
                lines += [f"Unit: `{e['unit_id']}`", '']
                for s in e['segments']:
                    lines += [f"**{s['ref']}**", '', '> ' + s['excerpt'].replace('\n', '\n> '), '']
    return '\n'.join(lines)


def evaluate(path, output):
    from . import core
    dataset, _ = load_dataset(path)
    if dataset['schema_version'] == 3:
        from .location_comparison import lexical_evaluate
        return lexical_evaluate(path, output)
    with core.connect() as db:
        active = db.execute('SELECT name,manifest_sha256 FROM snapshots WHERE active').fetchone()
    if not active or active['name'] != dataset['snapshot'] or active['manifest_sha256'] != dataset['package_sha256']:
        raise ValueError('active snapshot does not match evaluation package')
    commit = os.getenv('MEKOROT_COMMIT')
    if not commit:
        commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()
    rows = []
    for q in dataset['questions']:
        response = core.search(q['question'], limit=10)
        if response['snapshot'] != dataset['snapshot']:
            raise ValueError('snapshot changed during evaluation')
        retrieved = response['results']
        rows.append({**q, 'retrieved': [{'id': r['id'], 'ref': r['ref']} for r in retrieved],
                     'metrics': question_metrics(q, [r['id'] for r in retrieved])})
    def average(items):
        scored = [r for r in items if r['metrics'] is not None]
        return {k: sum(r['metrics'][k] for r in scored) / len(scored) if scored else None
                for k in score([], [])}
    report = {'snapshot': dataset['snapshot'], 'package_sha256': dataset['package_sha256'],
              'dataset_sha256': checksum(path), 'implementation_commit': commit,
              'created_at': datetime.now(timezone.utc).isoformat(),
              'search_options': {'mode': 'all_terms', 'limit': 10, 'filters': None},
              'label_review_counts': dict(Counter(r['review_status'] for r in rows)), 'metrics': average(rows),
              'question_counts': {'total': len(rows), 'scored': sum(r['metrics'] is not None for r in rows),
                                  'excluded': sum(r['metrics'] is None for r in rows)},
              'support_counts': dict(Counter(r.get('support_status', 'supported') for r in rows)),
              'breakdowns': {field: {v: average([r for r in rows if r[field] == v])
                                    for v in sorted({r[field] for r in rows})}
                             for field in ('tractate', 'primary_corpus')}, 'questions': rows}
    output = Path(output); output.mkdir(parents=True, exist_ok=True)
    (output / 'results.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    lines = ['# Retrieval baseline', '', f"Snapshot: `{report['snapshot']}`", '',
             f"Implementation: `{commit}`", '', f"Dataset SHA-256: `{report['dataset_sha256']}`", '',
             'Label review status: ' + json.dumps(report['label_review_counts']), '',
             'Questions are submitted unchanged, without filters.', '',
             'Metric denominators: ' + json.dumps(report['question_counts']) + '. Partial/external cases are queried but not scored.', '',
             '| Group | Hit@5 | Hit@8 | Hit@10 | MRR@10 | Evidence recall@8 |',
             '|---|---:|---:|---:|---:|---:|']
    for label, metrics in [('All', report['metrics'])] + [(k, v) for group in report['breakdowns'].values() for k, v in group.items()]:
        lines.append('| ' + label + ' | ' + ' | '.join(f'{v:.3f}' if v is not None else 'N/A' for v in metrics.values()) + ' |')
    for row in rows:
        ids = [r['id'] for r in row['retrieved']]
        lines += ['', f"## {row['id']}", '', row['question'], '']
        if row['metrics'] is None:
            lines += [f"**Not scored ({row['support_status']})**: {row['support_note']}", '', 'Any listed passages below are partial/context evidence, not a complete expected answer.', '']
        for i, group in enumerate(row['evidence_groups'], 1):
            lines += [f"Expected group {i}: " + '; '.join(
                f"`{e['unit_id']}` ({', '.join(s['ref'] for s in e['segments'])}), rank {ids.index(e['unit_id']) + 1 if e['unit_id'] in ids else 'MISS'}" for e in group), '']
        lines += ['Retrieved: ' + ('; '.join(f"{i}. {r['ref']} (`{r['id']}`)" for i, r in enumerate(row['retrieved'], 1)) or 'none'), '']
    (output / 'report.md').write_text('\n'.join(lines), encoding='utf-8')
    return report['metrics']
