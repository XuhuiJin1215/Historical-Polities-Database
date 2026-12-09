"""S498 - Stage M1h-B2.3: exclusion reasons written by the Message Batches API (b2-run, Opus 5.5 effort low; S497 D1-D5 a),
checked in this session and applied with the session's fixes.

  RD  rule draft only (之 -> 的 with the S489-S497 guards; named readings “X”之例 -> “X”解读); the writer returned '='
  BW  the writer's text (modern Chinese, meaning as the English; S497 brief: register list, test names, sentence ends kept)
  HF  hand fix in S498 (writer name changes put back to the database form; queried and lost sentences written by hand)
  DL  sentence deleted: ZH-only fragments left by the S445/S447 code passes, and option stubs (S498 D2, D3)
  ST  structural repair in both languages: "Includes:" lists split wrongly by S455, code fragments and option notes
      cut by S447 (S498 D1, D3, D4; texts rebuilt from the values logged in S445, S447 and S455)
  EN  English wording fixed (X1052, X1252)
A cell can carry several classes (one per sentence). Each change is logged with the old text.
Run from the repo root:  python changes/S498_M1hB2.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S498_M1hB2_fixes as H

SES = 'S498'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'RD': 'rule draft (之 -> 的, named readings; S497 D2, D4)',
       'BW': 'batch writer Opus 5.5 low, read in S498 (S497 D1)',
       'HF': 'S498 hand fix',
       'DL': 'sentence deleted (S498 D2-D3)',
       'ST': 'structural repair of an S445/S447/S455 fault (S498 D1, D3, D4)',
       'EN': 'English wording fixed (S498)'}
d = Data('.', session=SES)
index = {r['exclusion_id']: r for r in d.t['exclusions']}
stats = collections.Counter(); diff = []
for k, col, old, new, cls in H.CELLS:
    r = index.get(k)
    if r is None:
        raise SystemExit(f'exclusions {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'exclusions {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch('exclusions')
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note('set_text', k, f'data/exclusions.csv {col} was: {old or "∅"}. M1h-B2: {why}', '')
    for c in cls.split('+'):
        stats[(col, c)] += 1
    diff.append({'class': cls, 'table': 'data/exclusions.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes')
for (l, c), v in sorted(stats.items()):
    print(f'  {l:<9} {c:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
