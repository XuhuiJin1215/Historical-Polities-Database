"""S509 - Stage M1h-B5.5, the rulers apply: every ruler remark (note_zh) and source note (source_note_zh) from the B5 batch
(b5-run1 + b5-run2, Opus 5.5 effort low, brief-rulers.md v1/v2), with the S508 stage-1 fixes (b5-run1/fixes.tsv, S508 D1 a)
and this session's fixes (b5-run2/fixes.tsv; b5-run2/rem104.tsv: the 120 sentences of request rem-104, which came back empty,
read by hand).
  RD  the rule draft only (writer answered '=' or queried: 之 -> 的 with guards, template forms)
  BW  the writer's modern Chinese
  HF  hand fixes: queries with form faults, clear writer faults, rem-104 and R01664 read by hand
A cell's class joins the classes of its sentences. Each change is logged with the old text.
Cell values in S509_M1hB5_fixes.py (built by notes/scripts/s509_files/build.py).
Run from the repo root:  python changes/S509_M1hB5.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S509_M1hB5_fixes as H

SES = 'S509'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'RD': 'rule draft', 'BW': 'batch writer (Opus 5.5 low)', 'HF': 'hand fix'}
def why(cls):
    return 'M1h-B5 rulers batch: ' + ' + '.join(WHY[c] for c in cls.split('+')) + ' (S508 D1-D4 a; S509)'
d = Data('.', session=SES)
index = {r['ruler_id']: r for r in d.t['rulers']}
assert len(index) == len(d.t['rulers'])
stats = collections.Counter(); diff = []
for t, k, col, old, new, cls in H.CELLS:
    r = index.get(k)
    if r is None:
        raise SystemExit(f'{t} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{t} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(t)
    d._note('set_text', k, f'data/{t}.csv {col} was: {old or "∅"}. {why(cls)}', '')
    stats[(col, cls)] += 1
    diff.append({'class': cls, 'table': f'data/{t}.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes in {len({x["id"] for x in diff})} rows')
for (c, k), v in sorted(stats.items()):
    print(f'  rulers {c:<15} {k:<6} {v:>6}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
