"""Deterministic extraction from archived publisher files, never from retrieval."""
import re
from collections import Counter
from .locations import parse_location, TRACTATES


def whitespace(text):
    return ' '.join(text.split())


def chidon_items(path, tractate):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(path.read_bytes().decode('cp1255'), 'html.parser')
    rows = []
    for node in soup.select('.qaline'):
        number, reference = node.select_one('.nm'), node.select_one('.dafref')
        if number is None:
            raise ValueError('Chidon row without number/reference')
        locator = number.get_text().strip().rstrip('.')
        ref = whitespace(reference.get_text()) if reference else ''
        number.extract()
        if reference: reference.extract()
        rows.append({'locator':locator, 'question':whitespace(node.get_text(' ')),
                     'publisher_reference':ref, 'tractate':tractate})
    return rows


def zichru_items(path):
    import fitz
    with fitz.open(path) as doc:
        # Header/footer exclusion is geometric; questions and answers remain in
        # PDF content-stream reading order, including multi-column answer keys.
        text='\n'.join(b[4] for page in doc
                       for b in page.get_text('blocks', flags=fitz.TEXT_INHIBIT_SPACES)
                       if b[1]>48 and b[3]<page.rect.height-35)
    parts=re.split(r'(?m)^\s*(\d{1,3})\s*\.\s*',text)
    records=list(zip(parts[1::2],parts[2::2]))
    counts=Counter(n for n,_ in records)
    expected=set(map(str,range(1,len(counts)+1)))
    if set(counts)!=expected or set(counts.values())!={2}:
        raise ValueError('PDF numbering is not two complete question/answer sequences')
    split=len(records)//2
    prompts, answers = records[:split],records[split:]
    if [n for n,_ in prompts]!=list(map(str,range(1,split+1))) or [n for n,_ in answers]!=[n for n,_ in prompts]:
        raise ValueError('PDF reading order ambiguous')
    rows=[]
    for (n,prompt),(_,answer) in zip(prompts,answers):
        raw=whitespace(answer)
        reference=re.sub(r'\s+(?:פיסק!א טבא|מועדים לשמחה!|חג שמח!)$', '',raw)
        row={'locator':n,'question':whitespace(prompt),'publisher_reference':reference}
        if reference!=raw:
            row.update(extraction_note='Detached trailing holiday greeting from final answer-key cell',raw_answer_extraction=raw)
        rows.append(row)
    return rows


COMMENTARY = re.compile(r'רש["״\u05f4]י|תוס[\'׳’]|תוספות|רמב["״]ם|רמב["״]ן|רשב["״]א|ריטב["״]א|מהרש["״]א')


def classify_zichru(row):
    ref = row['publisher_reference']
    found = [(tractate, hebrew) for tractate,(hebrew,_) in TRACTATES.items() if hebrew in ref]
    if not found:
        return [], 'out_of_corpus'
    if COMMENTARY.search(row['question']):
        return [], 'commentary_dependency'
    locations=[]
    for part in ref.split(','):
        match=re.fullmatch(r'(קידושין|יבמות)\s+([א-ת"\'׳״]+[.:]?(?:-[א-ת"\'׳״]*[.:]?)?)',part.strip())
        if not match:
            return [], 'mixed_out_of_corpus_references' if ',' in ref else 'ambiguous_reference'
        tractate=next(t for t,(h,_) in TRACTATES.items() if h==match[1])
        try: locations.append(parse_location(tractate,match[2]))
        except ValueError: return [],'ambiguous_reference'
    return locations,None
