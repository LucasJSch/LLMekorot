"""Rebuild publisher-location datasets from committed sources (offline).

Install the `benchmarks` extra. Run from any working directory.
"""
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path
import fitz
from bs4 import BeautifulSoup
from mekorot_search.publisher_sources import chidon_items, zichru_items, classify_zichru, COMMENTARY
from mekorot_search.locations import parse_location

ROOT=Path(__file__).resolve().parents[1]/'evaluation'
BASE=ROOT/'benchmarks'
OLD=json.loads((ROOT/'questions.json').read_text())
ACCESSED='2026-12-03'

def write(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def normalized(text):
    return ' '.join(re.sub('[\u0591-\u05bd\u05bf-\u05c7]', '', text).split())

def build(name):
    directory=BASE/(name+'-v1'); source_dir=directory/'sources'
    sources=[]; audit=[]; candidates=[]
    index=BeautifulSoup((BASE/'zichru-v1/sources/index.html').read_text(),'html.parser')
    files=sorted(source_dir.glob('*.html' if name=='chidon' else '*.pdf'))
    for path in files:
        source_id=path.stem
        if name=='chidon':
            tractate=source_id.capitalize()
            short,book=('kd','kidushin') if tractate=='Kiddushin' else ('ye','yevamos')
            url=f'https://www.dafyomi.co.il/{book}/chidon/{short}-cd-alla.htm'
            rows=chidon_items(path,tractate)
            metadata={}
        else:
            url='https://files.zichru.com/files/'+path.name
            rows=zichru_items(path)
            with fitz.open(path) as pdf: header=pdf[0].get_text().split('Please send')[0].strip()
            link=index.find('a',href=url)
            heading=link.find_previous('strong').get_text(' ',strip=True) if link else None
            # Walk back to the nearest dated weekly heading, avoiding the quiz label.
            if link:
                heading=next((n.get_text(' ',strip=True) for n in link.find_all_previous('strong')
                              if 'Weekly Mega' in n.get_text()),heading)
            metadata={'filename_year':re.search('578[67]',path.name)[0], 'printed_header':header,
                      'index_week_heading':heading,
                      'date_basis':'publisher index and filename; printed headers may be reused templates'}
        source={'id':source_id,'url':url,'file':'sources/'+path.name,'sha256':digest(path),'accessed':ACCESSED,
                'item_count':len(rows),**metadata}
        sources.append(source)
        for row in rows:
            ref=row['publisher_reference']; reason=None; locations=[]
            if name=='chidon':
                try: locations=[parse_location(row['tractate'],ref)]
                except ValueError: reason='missing_reference' if not ref else 'ambiguous_or_out_of_corpus_reference'
                if COMMENTARY.search(row['question']): reason='commentary_dependency'
                if re.search(r'כנ["״]ל|בשאלה הקודמת|הנ["״]ל',row['question']): reason='context_dependency_requires_review'
            else: locations,reason=classify_zichru(row)
            if not reason and len(row['question'])>500: reason='exceeds_existing_500_character_query_limit'
            entry={**row,'source_id':source_id,'status':'excluded' if reason else 'included','reason':reason}
            audit.append(entry)
            if reason: continue
            tractate=locations[0]['tractate']
            q={'id':f'{name.upper()}-{source_id}-{row["locator"]}', 'question':row['question'],
               'tractate':tractate,'primary_corpus':'bavli','locations':locations,
               'publisher_reference':ref,'review_status':'awaiting_user_review',
               'provenance':{'url':url,'source_id':source_id,'locator':row['locator'], 'accessed':ACCESSED,
                             'publisher':'Kollel Iyun Hadaf / Rabbi Yechezkel Farbstein' if name=='chidon' else 'Zichru',
                             'adaptation':'whitespace-only HTML extraction' if name=='chidon' else 'PDF extraction with inferred spaces inhibited; whitespace collapsed'},
               'occurrences':[{'source_id':source_id,'locator':row['locator'],'url':url}]}
            candidates.append((q,entry))
    by_prompt=defaultdict(set)
    def loc_key(q): return tuple(sorted((l['tractate'],l['start'],l['end']) for l in q['locations']))
    for q,_ in candidates: by_prompt[normalized(q['question'])].add(loc_key(q))
    questions=[]; seen={}
    for q,entry in candidates:
        prompt=normalized(q['question']); key=(prompt,loc_key(q))
        if len(by_prompt[prompt])>1:
            entry.update(status='excluded',reason='conflicting_duplicate_labels');continue
        if key in seen:
            seen[key]['occurrences']+=q['occurrences']
            entry.update(status='duplicate',reason='identical_prompt_and_locations',canonical_id=seen[key]['id']);continue
        seen[key]=q;questions.append(q);entry['question_id']=q['id']
    dataset={k:OLD[k] for k in ('snapshot','package_sha256','language')}
    package=(ROOT/OLD['package_path']).resolve()
    dataset.update(schema_version=3,benchmark_id=name,benchmark_version=1,
                   task_type='study_question_location' if name=='chidon' else 'quotation_location',
                   package_path=os.path.relpath(package,directory),questions=questions,
                   label_basis='publisher location only; no generated gold answers or supporting excerpts',
                   scope='All Part A questions for Kiddushin and Yevamot' if name=='chidon' else 'Publicly indexed 5786–5787 quiz files observed by 2026-12-03; not a claim of complete publisher archive')
    counts=Counter(q['tractate'] for q in questions)
    overlap=[{'id':q['id'],'legacy_id':old['id']} for q in questions for old in OLD['questions'] if normalized(q['question'])==normalized(old['question'])]
    manifest={'benchmark_id':name,'version':1,'accessed':ACCESSED,'sources':sources,
              'question_counts':dict(counts),
              'tractate_count_basis':'first publisher-cited tractate; each question counted once',
              'multi_tractate_questions':[q['id'] for q in questions if len({l['tractate'] for l in q['locations']})>1],
              'tractate_membership_counts':dict(Counter(t for q in questions for t in {l['tractate'] for l in q['locations']})),
              'audited_items':len(audit),'retained_questions':len(questions),
              'audit_status_counts':dict(Counter(r['status'] for r in audit)),
              'exclusion_reasons':dict(Counter(r['reason'] for r in audit if r['status']=='excluded')),
              'precision_counts':dict(Counter(l['precision'] for q in questions for l in q['locations'])),
              'exact_normalized_overlap_with_legacy':overlap,
              'source_counts':{s['id']:dict(Counter(r['status'] for r in audit if r['source_id']==s['id'])) for s in sources},
              'inaccessible_files':[],
              'parser_versions':{'pymupdf':fitz.VersionBind,'normalization':'Whitespace collapse; dedupe also removes Hebrew marks; original extracted wording retained'},
              'limitations':['Location overlap is not answer completeness or correctness.',
                            'Labels have not been individually reviewed by the user.',
                            'Mixed out-of-corpus citations excluded unless independently usable alternatives are explicit; none inferred.',
                            'PDF visual spacing and parentheses may differ in extracted text.']}
    if name=='zichru':
        manifest['discovery']={'index_url':'https://www.zichru.com/blog/chumash-simanim/mega-files-page',
                               'index_sha256':digest(source_dir/'index.html'),
                               'search_queries':['site:files.zichru.com/files/ "review-quiz" "5786"','site:files.zichru.com/files/ "review-quiz" "5787"'],
                               'search_note':'Targeted searches returned no additional URLs; all 55 selected files were accessible.'}
    write(directory/'questions.json',dataset);write(directory/'manifest.json',manifest);write(directory/'audit.json',audit)
    lines=[f'# {name.title()} v1 — location benchmark review','',dataset['scope'],'',
           f'{len(questions)} retained questions; {len(audit)} publisher items audited.','',
           'Publisher references are location labels, not verified exact answers. No answer-key location is appended to the retrieval query.','']
    for q in questions:
        lines += [f'## {q["id"]}','',q['question'],'',f'Publisher reference: **{q["publisher_reference"]}**',
                  f'[{q["provenance"]["publisher"]}]({q["provenance"]["url"]}) — item {q["provenance"]["locator"]}',
                  '',f'Occurrences: {len(q["occurrences"])}','']
    (directory/'review.md').write_text('\n'.join(lines)+'\n')
    print(name,len(audit),len(questions),dict(counts),manifest['exclusion_reasons'])

if __name__=='__main__':
    build('chidon');build('zichru')
