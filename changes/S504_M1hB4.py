"""S504 - Stage M1h-B4, first apply: the S503 fix list for spans (S503 D2 a), from the spans blind sample
(notes/review/S503-blind-sample-read.csv) and the whole-table scans for each fault family.
  CF  clear faults in the sample: P02418|1 place structure (#7), P00428|1 鲁克纳·道莱 database form (#36)
  DN  doubled names X（X） (writer copied the Chinese carried in the English)
  ST  final stops missing in both languages; P01571|1 stop inside the bracketed sentence, template 止于
  EN  English: ". counted from the proclamation" fragments (S445-S447 code pass), stray ",:", Ziębice
Each change is logged with the old text. Cell values in S504_M1hB4_fixes.py (built from s503_files/fixes.tsv,
each find string asserted to occur once in its cell).
Run from the repo root:  python changes/S504_M1hB4.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S504_M1hB4_fixes as H

SES = 'S504'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'CF': 'clear fault in the S503 blind sample', 'DN': 'doubled name removed',
       'ST': 'final stop / sentence form', 'EN': 'English fragment or spelling'}
def why(cls):
    return 'M1h-B4: S503 fix list: ' + ' + '.join(WHY[c] for c in cls.split('+')) + ' (S503 D2 a; S504)'
d = Data('.', session=SES)
index = {f"{r['polity_id']}|{r['span_no']}": r for r in d.t['spans']}
stats = collections.Counter(); diff = []
for k, col, old, new, cls in H.CELLS:
    r = index.get(k)
    if r is None:
        raise SystemExit(f'spans {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'spans {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch('spans')
    d._note('set_text', k, f'data/spans.csv {col} was: {old or "∅"}. {why(cls)}', '')
    stats[(col, cls)] += 1
    diff.append({'class': cls, 'table': 'data/spans.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes in {len({x["id"] for x in diff})} rows')
for (l, c), v in sorted(stats.items()):
    print(f'  spans {l:<8} {c:<10} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
