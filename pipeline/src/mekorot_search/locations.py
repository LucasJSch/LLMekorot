"""Publisher-location labels: page overlap is not answer correctness."""
import re

TRACTATES = {'Kiddushin': ('קידושין', 82), 'Yevamot': ('יבמות', 122)}
LETTERS = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400]))


def hebrew_number(text):
    text = re.sub('["\'׳״]', '', text)
    if not text or any(c not in LETTERS for c in text):
        raise ValueError(f'invalid Hebrew number: {text}')
    return sum(LETTERS[c] for c in text)


def parse_location(tractate, raw):
    if tractate not in TRACTATES:
        raise ValueError('out-of-corpus tractate')
    text = raw.strip().strip('()').replace('–','-').replace('־','-').replace(' ', '')
    parts = text.split('-')
    if len(parts) > 2:
        raise ValueError(f'invalid location: {raw}')
    def endpoint(part, end=False, inherited=None):
        match = re.fullmatch(r'([א-ת"\'׳״]*)([.:]?)', part)
        if not match or not part:
            raise ValueError(f'invalid location: {raw}')
        number, side = match.groups()
        daf = hebrew_number(number) if number else inherited
        if daf is None or not 2 <= daf <= TRACTATES[tractate][1]:
            raise ValueError(f'out-of-corpus daf: {raw}')
        return daf, daf * 2 + (1 if side == ':' or (not side and end) else 0), bool(side)
    daf, start, precise = endpoint(parts[0])
    _, end, end_precise = endpoint(parts[-1], True, daf)
    if end < start:
        raise ValueError(f'reversed range: {raw}')
    return {'tractate': tractate, 'start': start, 'end': end,
            'precision': 'amud' if precise and end_precise else 'daf', 'publisher_ref': raw}


def segment_location(ref):
    for tractate, (hebrew, _) in TRACTATES.items():
        match = re.fullmatch(rf'(?:{hebrew}|{tractate}) (\d+)([ab]):\d+', ref)
        if match:
            return tractate, int(match[1])*2 + (match[2]=='b')
    return None


def location_score(locations, results):
    """Rank parents; inspect only their matched children (or lexical segments)."""
    locations = list({(x['tractate'], x['start'], x['end']) for x in locations})
    ranks = []
    for tractate, start, end in locations:
        rank = 11
        for i, hit in enumerate(results[:10], 1):
            if hit.get('corpus') != 'bavli':
                continue
            refs = [span['ref'] for match in hit.get('matches', [])
                    for span in match.get('spans', [match])]
            if any(loc is not None and loc[0] == tractate and start <= loc[1] <= end
                   for loc in map(segment_location, refs)):
                rank = i
                break
        ranks.append(rank)
    first = min(ranks, default=11)
    return {**{f'location_hit@{k}': int(first <= k) for k in (5,8,10)},
            'location_mrr@10': 1/first if first <= 10 else 0,
            'cited_location_coverage@8': sum(r<=8 for r in ranks)/len(ranks) if ranks else 0}


def validate_locations(dataset, units):
    if dataset.get('language') != 'he' or not dataset.get('benchmark_id') or not dataset.get('benchmark_version'):
        raise ValueError('missing benchmark identity/language')
    if dataset.get('task_type') not in {'study_question_location', 'quotation_location'}:
        raise ValueError('unsupported location task')
    questions = dataset['questions']
    if not questions:
        raise ValueError('empty evaluation dataset')
    ids, seen = set(), set()
    available = {segment_location(s['ref']) for u in units.values() if u['corpus']=='bavli' for s in u['segments']}
    for q in questions:
        identity = (q['question'], tuple(sorted((l['tractate'],l['start'],l['end']) for l in q['locations'])))
        if q['id'] in ids or identity in seen or not q['question'].strip() or not q['locations']:
            raise ValueError('duplicate/empty question or locations')
        ids.add(q['id']); seen.add(identity)
        if q['tractate'] not in TRACTATES or not q.get('provenance'):
            raise ValueError('invalid question provenance/tractate')
        for loc in q['locations']:
            if parse_location(loc['tractate'],loc['publisher_ref']) != loc:
                raise ValueError('publisher reference and normalized location differ')
            if not all((loc['tractate'], n) in available for n in range(loc['start'],loc['end']+1)):
                raise ValueError('location missing from corpus')
