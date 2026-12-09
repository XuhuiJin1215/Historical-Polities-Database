"""S468 - Stage M1h-2l: the full read of the phase notes of P01955-P02478 (1,317 notes), Chinese, with the English
only where a plain error is found (method wording left in three notes, a missing "until" in three frames).
This read closes the phase notes.

Decisions (proposal of this session, D1-D12 all approved; report notes/sessions/2026-12-07-S468-M1h2l.md):
  range P01955-P02478 in one session (D1); register as S467: 的 for a possessive 之, the 自X起：…，至Y止 frame
  closed with 止 where the English has "until", 攻取/夺取/收复 for a bare 取, 战胜/击败 and 在X获胜/战败, 在 for a
  locative 于, X的战争 for an X之战 that means a war (a named battle keeps 之战), an unclear 其 replaced by the name,
  no 把, no 为…所, no pronoun 之 (D2); X之治 -> X在位时期 / X执政时期 / X的统治 (D3); named battles keep X之役, a
  campaign is rewritten (D4); treaties 与X的条约, dated contracts X年条约 (D5); 之征/之叛 in modern form (D6); a bare
  家 -> 家族/王朝 (D7); fixed 之 forms kept (D8); names as in the ruler rows and polity labels, the phase-name form
  kept where a row differs and the pair listed for M1h-4, Hungarian names in the conventional order, bin 本 /
  ibn 伊本 (D9); the 强制分界 and 依附中断 templates kept, P02432-01 in the S467 form (D10); English plain errors
  only (D11).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S468_M1h2l.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S468_M1h2l_fixes as H

SES = 'S468'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'PH': 'phase note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S468 D2-D10)',
       'EN': 'English plain error corrected: method wording left in the note or a missing "until" in the frame (S468 D11)'}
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2l: {why}', '')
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
