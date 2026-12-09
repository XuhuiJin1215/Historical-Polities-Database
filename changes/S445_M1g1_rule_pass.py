"""S445 - Stage M1g-1: the rule pass of the text clean-up (working codes out of the displayed texts).

Scope (roadmap Stage M1, M1g; S444 report, D1-D12 all a): every text column the website shows (validate.DISPLAY_TEXT:
17 data tables, the nine rating lines and the vocabulary notes), EN and ZH together. Not touched: ratings.note (the S379
trace), crosswalk_cliopatria.note, the session columns, changes/log.csv.
Rule: scripts/m1g_clean.py (run `python scripts/m1g_clean.py --test`). A cell is written only if no working code is left
(validator V48); the rest is read by hand in M1g-2 (S446) and M1g-3 (S447). A required text or a rating line is never emptied.
Decisions (S445 report notes/sessions/2026-12-05-S445-M1g1-rules.md; a outcomes carried here, W11):
  D1  Standards v1.69 (displayed texts carry no working codes; the trace goes to the log, the reports and ratings.note),
      schema v1.18 (rulers.source_note_en/zh, empty until M1g-4; V48; the qen/qzh fields of index.json): documents and
      scripts saved beside this script (notes/scripts/s445_install_docs.py lists them).
  D2  V48 a transitional warning (reported, not counted by --strict) until the M1g close (S450), then an error.
  D3  edit_ops: set_text (a displayed text and nothing else; the log keeps the old text) and the save-time guard.
  D4  V29 acknowledgements: each reviewed pair becomes a docs/accepted-warnings.csv row (reason from the note's bracket),
      the "V29: checked …" sentence leaves the note; V29 no longer reads notes.
  D5  The rule pass: the cells the rule clears completely are written (both languages each on its own).
  D6  IDs: dropped beside the name, replaced by a short label, else left for reading.
  D7  Bookkeeping-only notes emptied where the column is optional (D8 of S444).
  D8  The R1-R3 brackets of lineages and relations in plain words.
Run from the repo root:  python changes/S445_M1g1_rule_pass.py [--dry]
"""
import collections, csv, os, re, sys
sys.path.insert(0, 'scripts')
from edit_ops import Data
from validate import SPEC, DISPLAY_TEXT, code_hits, row_key
import m1g_clean

SES = 'S445'
DRY = '--dry' in sys.argv
REASON = 'M1g rule pass: working codes out of a displayed text (S444 D1-D5, D8 a; S445 D5; scripts/m1g_clean.py)'

d = Data('.', session=SES)
clean = m1g_clean.Cleaner('.')

# ---------------------------------------------------------------- D1: rulers gain source_note_en/zh (schema v1.18)
d._touch('rulers')                      # rewritten with the two new, empty columns
d._note('schema', 'data/rulers.csv', 'columns source_note_en, source_note_zh added (schema v1.18; filled in M1g-4)', '')

# ---------------------------------------------------------------- D4: V29 pairs reviewed before (from the notes)
V29_EN = re.compile(r"V29: checked(?: against ([^\s.()]+))?(?: \(((?:[^()]|\([^()]*\))*)\))?")
v29_note = {}                            # scope -> reason text from the note's bracket
for r in d.t['measures']:
    m = V29_EN.search(r['note_en'])
    if m:
        v29_note[r['scope_id']] = (m.group(1) or '', (m.group(2) or 'the same estimate, checked').strip())

# ---------------------------------------------------------------- D5-D8: the rule pass
REQ = {(p, c) for p, cols in SPEC.items() for c, req in cols if req}
stats = collections.Counter(); left = collections.Counter()
for path, bases in DISPLAY_TEXT.items():
    name = path[5:-4] if path.startswith('data/') else path[:-4]
    for r in list(d.t[name]):
        for b in bases:
            new = {}
            for lang in ('en', 'zh'):
                col = f'{b}_{lang}'
                v = r.get(col, '')
                if not v or not code_hits(v):
                    continue
                stats[(path, lang, 'with')] += 1
                o = clean(v, lang, path)
                if code_hits(o):
                    left[(path, lang)] += 1
                    continue
                if not o and ((path, col) in REQ or b.endswith('_why') or (path == 'data/events.csv' and b == 'note')):
                    left[(path, lang)] += 1
                    continue
                if o != v:
                    new[lang] = o
                    stats[(path, lang, 'written')] += 1
                    if not o:
                        stats[(path, lang, 'emptied')] += 1
            if new:
                d.set_text(path, row_key(path, r), b, en=new.get('en', r[f'{b}_en']), zh=new.get('zh', r[f'{b}_zh']),
                           reason=REASON)

# ---------------------------------------------------------------- D4: V29 rows for docs/accepted-warnings.csv
# The validator's V29 loop, on the cleaned data: identical non-legacy area and population on two polities.
seen, pairs = {}, []
for r in d.t['measures']:
    sid = r['scope_id']
    if not (r['area_kkm2'] and r['population_m']) or 'legacy' in (r['area_method'], r['population_method']):
        continue
    k = (r['area_kkm2'], r['population_m'])
    if k in seen and seen[k].split('-')[0] != sid.split('-')[0]:
        pairs.append((sid, seen[k]))
    seen.setdefault(k, sid)
acc_rows, unreviewed = [], []
for sid, other in pairs:
    src = v29_note.get(sid) or v29_note.get(other)
    if not src:
        unreviewed.append((sid, other)); continue
    acc_rows.append({'check': 'V29', 'id': sid, 'match': f'same area and population as {other}',
                     'reason': src[1][:1].upper() + src[1][1:] + (f' (checked against {src[0]})' if src[0] and src[0] not in (sid, other) else ''),
                     'session': SES})

AP = 'docs/accepted-warnings.csv'
with open(AP, encoding='utf-8', newline='') as f:
    acc = list(csv.DictReader(f))
have = {(a['check'], a['id'], a['match']) for a in acc}
add = [a for a in acc_rows if (a['check'], a['id'], a['match']) not in have]

print(f'{SES}: rule pass over {len(DISPLAY_TEXT)} displayed tables')
tw = te = 0
for path in DISPLAY_TEXT:
    for lang in ('en', 'zh'):
        w, x = stats[(path, lang, 'with')], stats[(path, lang, 'written')]
        if w:
            print(f'  {path:32} {lang}  with a code {w:6,}  written {x:6,}  left {left[(path, lang)]:6,}'
                  + (f'  (emptied {stats[(path, lang, "emptied")]})' if stats[(path, lang, 'emptied')] else ''))
            tw += w; te += x
print(f'  all: {tw:,} cells with a code, {te:,} written, {tw - te:,} left for reading')
print(f'  V29: {len(v29_note)} notes acknowledged a pair; {len(pairs)} pairs raised on the cleaned data; '
      f'{len(add)} accepted-warnings rows added; unreviewed pairs: {len(unreviewed)} {unreviewed[:5]}')
if unreviewed:
    sys.exit('V29 pairs without a reviewed note: stop and read them')

if not DRY:
    d.save()
    with open(AP, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['check', 'id', 'match', 'reason', 'session'], lineterminator='\n')
        w.writeheader(); w.writerows(acc + add)
    print(f'  wrote {AP} ({len(acc) + len(add)} rows, {len(add)} from {SES})')
