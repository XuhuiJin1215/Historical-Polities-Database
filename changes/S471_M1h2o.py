"""S471 - Stage M1h-2o: the Economy justifications (ratings.econ_why_zh), all 7,948 rows read in full, Chinese read
beside the English, the English corrected only where a plain error was found. Repeated EN/ZH pairs read once in place
and carried to every row with the same pair. One Chinese form per template phrase on all rows.

Decisions (proposal of this session, D1-D10 all approved; report notes/sessions/2026-12-07-S471-M1h2o.md):
  all 7,948 rows in one session (D1); register as S469/S470: 的 for a possessive 之, 在 for a locative 于, an unclear
  其 replaced by the name, 乃 -> 是/为, 为X所V -> 被X..., 然 -> 但, no 把/了, short note-style lines kept short, unquoted
  classical wording written in modern form, quotations kept (D2); templates in one Chinese form: 崩坏 -> 崩溃, "no
  breakdown recorded" 未见崩溃记载, "no breakdown" 未至崩溃, "one X, B at most" 单一X，至多B, 高于一般, 在当时属一般水平,
  最低/最高五分之一, 当时最富裕的国家 (D3); repeated pairs read in place and carried (D4); project terms and figures kept
  (D5); omitted or garbled facts restored, facts not in the English removed (D6); no grade or fact changes (D7); names
  by ruler rows, polity labels and the place vocabulary, phase-name or established forms kept (D8); English plain
  errors only (D9).
Each change is logged with the old text.
Run from the repo root:  python changes/S471_M1h2o.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S471_M1h2o_fixes as H

SES = 'S471'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TP': 'Economy template phrase in one Chinese form on all rows (N5; S471 D3)',
       'RP': 'repeated Economy justification pair read once and corrected in every row that carries it (N1-N4; S471 D4)',
       'GV': 'Economy justification read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S471 D2, D5-D8)',
       'EN': 'English plain error corrected: method wording removed, a figure restored or a missing full stop added (S471 D9)'}
KEYCOL = {'data/ratings.csv': 'scope_id'}

d = Data('.', session=SES)
def rowkey(path, r):
    return r[KEYCOL[path]]
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    index[path] = {rowkey(path, r): r for r in d.t[path[5:-4]]}

stats = collections.Counter(); diff = []
for path, key, col, old, new, cls in H.CELLS:
    r = index[path].get(key)
    if r is None:
        raise SystemExit(f'{path} {key}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {key} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(path[5:-4])
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2o: {why}', '')
    for c in cls.split('+'):
        stats[(path, col.rsplit('_', 1)[-1], c)] += 1
    diff.append({'class': cls, 'table': path, 'id': key, 'column': col, 'old': old, 'new': new})

print(f'{SES}: {len(diff)} changes')
for (p, l, k), v in sorted(stats.items()):
    print(f'  {p:<26} {l:<3} {k:<5} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
