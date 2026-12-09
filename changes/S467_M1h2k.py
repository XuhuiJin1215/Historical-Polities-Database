"""S467 - Stage M1h-2k: the full read of the phase notes of P01319-P01954 (1,382 notes), Chinese, with the English
only where a plain error is found (the method wording "(the phase-length rule rare short phase)" left in P01356-01).

Decisions (proposal of this session, D1-D10 all approved; report notes/sessions/2026-12-07-S467-M1h2k.md):
  range P01319-P01954 (D1); register as S466: 的 for a possessive 之, the 自X起：…，至Y止 frame closed with 止 where
  the English has "until", 攻取/夺取/收复 for a bare 取, 战胜/击败 and 在X获胜/战败, 在 for a locative 于, X的战争 for an
  X之战 that means a war (a named battle keeps 之战), an unclear 其 replaced by the name, no 把, no 为…所, no pronoun
  之 (D2); X之治 -> X在位时期 for monarchs, X执政时期 or X的统治 for republican heads, juntas and dictators (D3); fixed
  之 forms kept (D4); names as in the ruler rows and polity labels, the phase-name form kept where a row differs, the
  pair listed for M1h-4, ibn as 伊本 (D5); one form per political term (D6); the 强制分界 template kept (D7);
  English plain errors only (D8); polity labels followed in notes, doubtful labels to the h1 re-check list (D9).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S467_M1h2k.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S467_M1h2k_fixes as H

SES = 'S467'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'PH': 'phase note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S467 D2-D6, D9)',
       'EN': 'English plain error corrected: method wording left in the note (S467 D8)'}
KEYCOL = {'data/phases.csv': 'phase_id'}

d = Data('.', session=SES)
def rowkey(path, r):
    if path == 'data/event_polities.csv':
        return f"{r['event_id']}|{r['polity_id']}|{r['role']}"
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2k: {why}', '')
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
