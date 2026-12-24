"""S559 - F: Sigismund III in Chinese, one form (Xuhui, S559 U6 a; standards section 8, Chinese names, rule 4).

  The king of Poland and Sweden is 齐格蒙特三世·瓦萨 in his ruler row (R015534). The union Sweden and Poland (U0032) and
  two ruler notes still had 西吉斯蒙德三世; they take the ruler-row form. Three cells; no year or fact changes.
Each change is logged with the old text.
Run from the repo root:  python changes/S559_u6_sigismund.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S559'
DRY = '--dry' in sys.argv
OLD, NEW = '西吉斯蒙德三世', '齐格蒙特三世·瓦萨'
WHY = 'S559 (Xuhui, U6 a): Sigismund III written as in his ruler row (one person, one name)'
# (table, key column, key, column)
CELLS = [('unions', 'union_id', 'U0032', 'name_zh'), ('rulers', 'ruler_id', 'R029672', 'note_zh'), ('rulers', 'ruler_id', 'R030208', 'note_zh')]

d = Data('.', session=SES)
for table, kc, key, col in CELLS:
    rows = [r for r in d.t[table] if r[kc] == key]
    if len(rows) != 1 or rows[0][col].count(OLD) != 1:
        raise SystemExit(f'{table} {key} {col}: expected one row holding {OLD} once')
    r = rows[0]; old = r[col]; r[col] = old.replace(OLD, NEW)
    d._touch(table); d._note(f'set_{col}', key, f'data/{table}.csv {col} was: {old}. {WHY}', '')
    print(f'  {table} {key} {col}: {old[-60:]}\n    -> {r[col][-64:]}')
left = [(t, next(iter(r.values()))) for t, rs in d.t.items() for r in rs if any(OLD in (v or '') for v in r.values())]
if left: raise SystemExit(f'{OLD} is still in {left}')
print(f'{SES}: {len(CELLS)} cells')
if not DRY:
    d.save()
