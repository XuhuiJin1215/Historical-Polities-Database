"""S500 - Stage M1h-B3.1, the first apply of the spans step:

(1) exclusions: the S499 blind-sample fixes (S499 D2 a; D3 b, the i3 outcome label kept)
  HF  the two clear Chinese faults: X1361 (the full stop lost with the S498 deletion of （注）), X1459 (one form for
      each name: 琼贝, 姆蓬达, 姚人)
  EN  English: 7 x "administrations.administrations" (a table.table code) -> "recorded separately as
      administration(s)"; X0884 "appanages appanage" (glossary doubling); X1511 en dash
(2) spans notes: damage left by the S445/S446/S447 code passes, repaired before the B3 batch (S498 D7 a; S500 D1)
  ST  working codes left in the text (G06-B1/B2/B3/B6, "S2 reading"), record ids replaced by a name that doubles the
      name before it ("Moghulistan Moghulistan", 明明, 布隆迪王国王国, "X is X"), cut fragments ("(and)", "与）",
      "（ (c)）", "（ (2)；"), ZH-only 领土检验注 (no English), a missing article
Each change is logged with the old text.
Run from the repo root:  python changes/S500_M1hB3.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S500_M1hB3_fixes as H

SES = 'S500'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'HF': 'M1h-B2: S499 blind-sample clear fault fixed (S499 D2 a)',
       'EN': 'M1h-B2: English wording fixed (S499 D2 a)',
       'ST': 'M1h-B3: S445-S447 code-pass damage repaired before the batch (S498 D7 a, S500 D1)'}
d = Data('.', session=SES)
index = {'exclusions': {r['exclusion_id']: r for r in d.t['exclusions']},
         'spans': {f"{r['polity_id']}|{r['span_no']}": r for r in d.t['spans']}}
stats = collections.Counter(); diff = []
for table, k, col, old, new, cls in H.CELLS:
    r = index[table].get(k)
    if r is None:
        raise SystemExit(f'{table} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{table} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(table)
    d._note('set_text', k, f'data/{table}.csv {col} was: {old or "∅"}. {WHY[cls]}', '')
    stats[(table, col, cls)] += 1
    diff.append({'class': cls, 'table': f'data/{table}.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes')
for (t, l, c), v in sorted(stats.items()):
    print(f'  {t:<11} {l:<9} {c:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
