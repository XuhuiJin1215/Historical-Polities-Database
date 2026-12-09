"""S502 - Stage M1h-B3.5, the spans apply: every span note's Chinese text from the B3 batch (b3-run1 + b3-run2, Opus 5.5
effort low, brief-spans.md v1/v2), with the S501 stage-1 fixes (b3-run1/fixes.tsv, S501 D1 a) and this session's fixes.
  RD  the rule draft only (writer answered '=': 之 -> 的 with guards, half-width brackets, template forms)
  BW  the writer's modern Chinese
  HF  hand fixes: writer queries answered, clear writer faults, names put back to the database form (S495 D2)
  DL  a ZH-only fragment deleted (之排除检验注, P02099)
  EN  English fragments left by the S445-S447 code passes (4 notes)
A cell's class joins the classes of its sentences. Each change is logged with the old text.
Run from the repo root:  python changes/S502_M1hB3.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S502_M1hB3_fixes as H

SES = 'S502'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'RD': 'rule draft', 'BW': 'batch writer (Opus 5.5 low)', 'HF': 'hand fix', 'DL': 'ZH-only fragment deleted'}
def why(cls):
    if cls == 'EN':
        return 'M1h-B3: English fragment left by the S445-S447 code passes repaired (S502)'
    return 'M1h-B3 spans batch: ' + ' + '.join(WHY[c] for c in cls.split('+')) + ' (S501 D1 a; S502)'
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
