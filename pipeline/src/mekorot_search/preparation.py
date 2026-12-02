"""Reproducible derived records. Offsets always address the original source."""
import hashlib
import json
import re
from pathlib import Path

CHUNKER_VERSION = 1
ANNOTATION_VERSION = 1


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + '.tmp')
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    temporary.replace(path)


def load_package(path):
    path = Path(path).resolve()
    manifest = json.loads(path.read_text())
    if not manifest.get('complete') or manifest.get('excluded_works'):
        raise ValueError('package must be complete')
    units = []
    for work in manifest['works']:
        raw = (path.parent / work['file']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != work['sha256']:
            raise ValueError('package checksum mismatch')
        units.extend(json.loads(line) for line in raw.decode().splitlines() if line)
    if len(units) != manifest['total_records'] or len({u['id'] for u in units}) != len(units):
        raise ValueError('invalid package records')
    return manifest, units, hashlib.sha256(path.read_bytes()).hexdigest()


def split_text(text, fits):
    """Yield non-overlapping character spans; never discard whitespace."""
    start = 0
    while start < len(text):
        if fits(text[start:]):
            yield start, len(text)
            break
        # Token counts are not strictly monotonic, so verify each chosen slice.
        lo, hi = start + 1, len(text)
        end = start
        while lo <= hi:
            mid = (lo + hi) // 2
            if fits(text[start:mid]):
                end, lo = mid, mid + 1
            else:
                hi = mid - 1
        if end == start:
            raise ValueError('token budget cannot fit one character')
        boundaries = [m.end() + start for m in re.finditer(r'\s+', text[start:end])]
        if boundaries and fits(text[start:boundaries[-1]]):
            end = boundaries[-1]
        yield start, end
        start = end


def chunk_unit(snapshot, unit, fits, overlap_fits):
    atoms = []
    for ordinal, segment in enumerate(unit['segments']):
        for start, end in split_text(segment['text'], fits):
            atoms.append({'ordinal': ordinal, 'ref': segment['ref'], 'start': start,
                          'end': end, 'text': segment['text'][start:end]})
    chunks, current = [], []

    def emit(spans):
        key = {'snapshot': snapshot, 'unit_id': unit['id'], 'spans': spans,
               'chunker_version': CHUNKER_VERSION}
        chunks.append({**key, 'id': fingerprint(key), 'text': '\n'.join(s['text'] for s in spans)})

    for atom in atoms:
        if current and not fits('\n'.join(s['text'] for s in current + [atom])):
            emit(current)
            last = current[-1]
            whole = last['start'] == 0 and last['end'] == len(unit['segments'][last['ordinal']]['text'])
            current = ([last] if whole and overlap_fits(last['text'])
                       and fits(last['text'] + '\n' + atom['text']) else [])
        current.append(atom)
    if current:
        emit(current)
    return chunks


def validate_annotation(annotation, unit):
    if not isinstance(annotation, dict):
        raise ValueError('annotation must be an object')
    if not isinstance(annotation.get('summary'), str) or not annotation['summary'].strip():
        raise ValueError('annotation requires summary')
    if not isinstance(annotation.get('topics'), list) or not annotation['topics']:
        raise ValueError('annotation requires topics')
    for topic in annotation['topics']:
        if not isinstance(topic, dict):
            raise ValueError('topic must be an object')
        if not isinstance(topic.get('label'), str) or not topic['label'].strip():
            raise ValueError('topic requires label')
        if not isinstance(topic.get('keywords'), list) or not all(isinstance(k, str) and k.strip() for k in topic['keywords']):
            raise ValueError('invalid keywords')
        if not isinstance(topic.get('evidence'), list) or not topic['evidence']:
            raise ValueError('topic requires evidence')
        for e in topic['evidence']:
            try:
                if not isinstance(e, dict):
                    raise ValueError()
                if any(type(e[k]) is not int for k in ('ordinal', 'start', 'end')):
                    raise ValueError()
                if not 0 <= e['ordinal'] < len(unit['segments']):
                    raise ValueError()
                original = unit['segments'][e['ordinal']]['text']
                if not 0 <= e['start'] < e['end'] <= len(original) or original[e['start']:e['end']] != e['quote']:
                    raise ValueError()
            except (KeyError, TypeError, IndexError, ValueError) as exc:
                raise ValueError('invalid source evidence') from exc


def description_cards(unit_id, annotation, fits):
    cards = []
    texts = [annotation['summary']] + [t['label'] + '\n' + ', '.join(t['keywords']) for t in annotation['topics']]
    for index, text in enumerate(texts):
        for start, end in split_text(text, fits):
            card = {'unit_id': unit_id, 'text': text[start:end], 'topic_index': index - 1,
                    'evidence': annotation['topics'][index-1]['evidence'] if index else []}
            cards.append({**card, 'id': fingerprint(card)})
    return cards


def review_markdown(annotations, units=None):
    lines = ['# Provisional sugya descriptions', '', 'Generated annotations, not authoritative source text.', '']
    for identifier, annotation in sorted(annotations.items()):
        unit = (units or {}).get(identifier, {})
        label = unit.get('source_ref', identifier)
        lines += [f'## {label}', '', f"{unit.get('ref', '')} — `{identifier}`", '',
                  f"Review status: {annotation.get('review_status', 'unreviewed')}", '', annotation['summary'], '']
        for topic in annotation['topics']:
            lines += [f"- {topic['label']}: {', '.join(topic['keywords'])}"]
            for e in topic['evidence']:
                reference = unit['segments'][e['ordinal']]['ref'] if unit else f"Segment {e['ordinal']}"
                lines += [f"  - {reference}, characters [{e['start']}, {e['end']}): {e['quote']}"]
        lines.append('')
    return '\n'.join(lines)
