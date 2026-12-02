"""Create a deterministic corpus QA dataset or render an existing review JSON.

Run from source-to-ingestion: python3 scripts/qa_packet.py
Re-render after reviewing: python3 scripts/qa_packet.py --render
Existing review JSON is never overwritten by generation.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).resolve().parents[1]
SNAPSHOT = 'personal-reviewed-v2-2026-11-27'
OUT = BASE / 'data/corpus/qa' / SNAPSHOT
PACKAGE = BASE / 'data/corpus/ingestion' / SNAPSHOT


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def source_link(ref):
    return 'https://www.sefaria.org/' + quote(ref.replace(' ', '_'), safe=':')


def generate():
    manifest = read(PACKAGE / 'package.json')
    cases = []
    risks = {
        'Kiddushin': {'sugya-0009': 'Previously colliding Rava divisions'},
        'Yevamot': {
            'sugya-0106': 'Repeated phrase: verify the selected occurrence against PDF',
            'sugya-0138': 'Two-word opening crossing a daf boundary',
            'sugya-0234': 'Short Rav introduction crossing a daf boundary',
            'sugya-0307': 'Heading daf differs from the opening source segment',
        },
    }
    for work in manifest['works']:
        path = PACKAGE / work['file']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == work['sha256']
        rows = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines()]
        assert len(rows) == work['record_count']
        chosen = {}
        for numerator, label in enumerate(['opening', 'quarter', 'middle', 'three-quarter', 'closing']):
            chosen[(len(rows) - 1) * numerator // 4] = [label]
        for i, row in enumerate(rows):
            reason = risks.get(work['title'], {}).get(row.get('boundary', {}).get('id'))
            if reason:
                chosen.setdefault(i, []).append(reason)
        for i, reasons in sorted(chosen.items()):
            row = rows[i]
            boundary = row.get('boundary')
            ref = boundary['start']['ref'] if boundary else row['source_ref']
            neighbors = {}
            for key, j in [('previous', i - 1), ('next', i + 1)]:
                if 0 <= j < len(rows):
                    other = rows[j]
                    neighbors[key] = {
                        'id': other['id'], 'ref': other['ref'],
                        'boundary': other.get('boundary'),
                        'edge_segment': other['segments'][-1 if key == 'previous' else 0],
                    }
            cases.append({
                'case_id': f'QA-{len(cases)+1:03d}', 'work': work['title'],
                'selection_reasons': reasons,
                'source_file': str(path.relative_to(BASE)), 'source_file_sha256': work['sha256'],
                'source_line': i + 1, 'source_url': source_link(ref),
                'record': row, 'neighbors': neighbors,
                'review': {key: 'pending' for key in ['text', 'references', 'completeness']}
                | {'boundaries': 'pending' if boundary else 'not_applicable',
                   'overall': 'pending', 'reviewer': '', 'reviewed_at': '', 'notes': '',
                   'suggested_correction': ''},
            })
    return {'schema_version': 1, 'snapshot': SNAPSHOT,
            'selection': 'Five evenly spaced units per work, plus five targeted Bavli cases',
            'cases': cases}


def render(data):
    lines = ['# Corpus QA review packet', '',
             f"Snapshot: `{data['snapshot']}`. Cases: {len(data['cases'])}.", '',
             'Edit `samples.json` review fields, then run `python3 scripts/qa_packet.py --render`.', '',
             'Use pending / pass / fail / uncertain; boundaries can also be not_applicable. '
             'Record your name, date, notes, and suggested correction. All cases start pending. '
             'The corpus status reviewed is a prior pipeline label, not your QA approval.', '',
             'Compare text and references with the exact named edition. Sefaria links are navigation aids; '
             'select the edition shown below, since the default website edition may differ. '
             'For Bavli, check the numbered PDF heading and the next heading. End positions are exclusive. '
             'Full text is included below; adjacent edge segments help detect shifted divisions. '
             'This sample is not a certification of all corpus boundaries.', '']
    for case in data['cases']:
        row = case['record']
        lines += [f"## {case['case_id']} — {case['work']} — unit {row['order']}", '',
                  f"Selection: {'; '.join(case['selection_reasons'])}", '',
                  f"Edition: {row['edition']}", '', f"Record: `{row['id']}`", '',
                  f"Reference: {row['ref']} — [Open source]({case['source_url']})", '',
                  f"JSONL line: {case['source_line']} in `{case['source_file']}`", '']
        if row.get('boundary'):
            b = row['boundary']
            lines += [f"Sugya: {b['title']} (`{b['id']}`)", '',
                      f"[Menachmiyot PDF]({b['source_url']})", '',
                      f"Start: `{b['start']}`; exclusive end: `{b['end']}`", '']
        lines += ['Review: `' + json.dumps(case['review'], ensure_ascii=False) + '`', '',
                  '<details><summary>Complete sampled text</summary>', '']
        for segment in row['segments']:
            lines += [f"**{segment['ref']}**", '',
                      '<div dir="rtl">' + html.escape(segment['text']).replace('\n', '<br>') + '</div>', '']
        lines += ['</details>', '']
        for key, neighbor in case['neighbors'].items():
            s = neighbor['edge_segment']
            lines += [f"{key.title()} unit edge ({s['ref']}):", '',
                      '<div dir="rtl">' + html.escape(s['text']) + '</div>', '']
    return '\n'.join(lines)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / 'samples.json'
    if not args.render:
        with target.open('x', encoding='utf-8') as handle:
            json.dump(generate(), handle, ensure_ascii=False, indent=2)
            handle.write('\n')
    data = read(target)
    (OUT / 'review.md').write_text(render(data), encoding='utf-8')
    print(f"{len(data['cases'])} cases: {OUT}")
