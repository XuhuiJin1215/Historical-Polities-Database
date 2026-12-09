"""S446 - Stage M1g-2: span notes and the small tables, read (working codes out of the displayed texts).

Scope (S445 D11 a as changed by S446 D1 c): the cells V48 lists after S445 in data/spans.csv and the small tables
(phases, events, event links, polity names, attributes, polities, lineages, flags, unions): 2,433 cells, EN and ZH.
Not in scope (S447): exclusions, administrations, measures, rulers, relations, retired IDs, rating lines.
Method (S446 D1 c, D2 a as changed): scripts/m1g_glossary.py (the glossary rule, after the S445 rule) writes the common
patterns; the sentences it cannot place were read and rewritten by hand (changes/S446_M1g2_edits.py, fragment
replacements applied in order); a sample of 300 rule-only cells was read (S446 report §3).
Decisions (S446 report notes/sessions/2026-12-05-S446-M1g2-plan.md; D1 c, D2-D12 a; W11):
  D3  test names in plain words (glossary §4); D4 session items by their content; D5 rejected options as "another
      reading / another dating" / 另说; D6 project history dropped; D7 earlier-label notes reworded; D8 outcome codes in
      plain words, the exclusion_outcome labels rewritten and V48 extended to the vocab/enums.csv labels; D9 long IDs by
      the record's name (exclusion-record IDs dropped or "recorded separately"); D10 versions dropped; D11 false hits as
      accepted-warnings rows; D12 EN and ZH together, the rest of the Chinese for M1h.
Run from the repo root:  python changes/S446_M1g2_spans_small.py [--dry]
"""
import collections, csv, os, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
from validate import DISPLAY_TEXT, code_hits, row_key, display_key
import m1g_glossary
import S446_M1g2_edits as HAND

SES = 'S446'
DRY = '--dry' in sys.argv
S447 = {'data/exclusions.csv', 'data/administrations.csv', 'data/measures.csv', 'data/rulers.csv', 'data/relations.csv',
        'data/retired_ids.csv', 'data/ratings.csv'}
REASON = 'M1g-2 reading: working codes out of a displayed text (S446 D1 c, D2-D12 a; scripts/m1g_glossary.py and hand edits)'

d = Data('.', session=SES)
g = m1g_glossary.Glossary('.')

def tidy(v, lang, orig):
    if lang == 'zh' and not re.search(r'[一-鿿）] +[一-鿿（]', orig):
        v = re.sub(r'([一-鿿）]) +(?=[一-鿿（])', r'\1', v)
    v = v.replace('；）', '）').replace(';)', ')').replace('（；', '（').replace('（，', '（').replace('(; ', '(').replace('(;', '(')
    v = v.replace('(, ', '(').replace('( ', '(')
    v = v.replace('（）', '').replace('()', '')
    v = re.sub(r'\s{2,}', ' ', v); v = re.sub(r'\s+([.,;)])', r'\1', v)
    return v.replace('；）', '）').replace(';)', ')').replace('，）', '）').replace(',)', ')').strip()

def hand(v):
    for e in HAND.E:
        if e[0] == 're':
            v = re.sub(e[1], e[2], v)
        elif e[0] in v:
            v = v.replace(e[0], e[1])
    return v

stats = collections.Counter()
for path, bases in DISPLAY_TEXT.items():
    if path in S447 or not path.startswith('data/'):
        continue
    name = path[5:-4]
    for r in list(d.t[name]):
        for b in bases:
            new = {}
            for lang in ('en', 'zh'):
                v = r.get(f'{b}_{lang}', '')
                if not v or not code_hits(v):
                    continue
                stats[(path, 'with')] += 1
                o = tidy(hand(g(v, lang, path)), lang, v)
                hits = code_hits(o)
                if hits and not any(display_key(path, r) == i and all(h == c for h in hits) for i, c, _ in HAND.FALSE):
                    stats[(path, 'left')] += 1
                    print('  left:', path, display_key(path, r), lang, hits)
                    continue
                if o != v:
                    new[lang] = o; stats[(path, 'written')] += 1
            if new:
                d.set_text(path, row_key(path, r), b, en=new.get('en', r[f'{b}_en']), zh=new.get('zh', r[f'{b}_zh']),
                           reason=REASON)

# ---------------------------------------------------------------- D8: the exclusion_outcome labels in plain words
LABELS = {
 'i1': ('Not independent', '未事实独立'),
 'i2_t1': ('Foreign relations held by another state', '对外关系受制于他国'),
 'i2_t2': ('Government under a foreign authority', '政府受制于外国'),
 'i2_t3': ('A state made by a patron', '扶植国家'),
 'i3': ('No territory held for about a year', '未据领土约一年'),
 'i4': ('Evidence too thin', '证据不足'),
 'i5_v1': ('Ruler installed by an overlord', '君主由宗主所立'),
 'i5_v2': ('No army or revenue of its own', '无自有军队与财政'),
 'i5_v3': ('No wars or treaties of its own', '无自主战和'),
 'filter': ('Below the significance filter', '未达显著性门槛'),
}
for r in d.t['vocab/enums']:
    if r['field'] == 'exclusion_outcome' and r['value'] in LABELS:
        en, zh = LABELS[r['value']]
        if (r['en'], r['zh']) != (en, zh):
            d._note('set_term', f"exclusion_outcome.{r['value']}", f"vocab/enums: en {r['en']} -> {en}; zh {r['zh']} -> {zh} "
                    f'(S446 D8 a: labels without working codes)', '')
            r['en'], r['zh'] = en, zh
            d._touch('vocab/enums'); stats['enums'] += 1

# ---------------------------------------------------------------- D11: reviewed false hits
AP = 'docs/accepted-warnings.csv'
with open(AP, encoding='utf-8', newline='') as f:
    acc = list(csv.DictReader(f))
have = {(a['check'], a['id'], a['match']) for a in acc}
add = [{'check': 'V48', 'id': i, 'match': c, 'reason': why, 'session': SES} for i, c, why in HAND.FALSE
       if ('V48', i, c) not in have]

print(f'{SES}: M1g-2 reading of span notes and the small tables')
tw = tx = 0
for path in DISPLAY_TEXT:
    w = stats[(path, 'with')]
    if w:
        print(f'  {path:32} cells with a code {w:5,}  written {stats[(path, "written")]:5,}  left {stats[(path, "left")]:3,}')
        tw += w; tx += stats[(path, 'written')]
print(f'  all: {tw:,} cells, {tx:,} written; exclusion_outcome labels rewritten: {stats["enums"]}; '
      f'V48 accepted rows added: {len(add)}')
if not DRY:
    with open(AP, 'w', encoding='utf-8', newline='') as f:      # first: the save-time guard reads the accepted rows
        w = csv.DictWriter(f, fieldnames=['check', 'id', 'match', 'reason', 'session'], lineterminator='\n')
        w.writeheader(); w.writerows(acc + add)
    print(f'  wrote {AP} ({len(acc) + len(add)} rows, {len(add)} from {SES})')
    d.save()
