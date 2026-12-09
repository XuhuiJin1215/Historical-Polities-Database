"""S465 - Stage M1h-2i: the full read of the phase notes of P00451-P00852 (1,753 notes), Chinese, with the English
only where a plain error is found (a code left in the text, method wording left from the cut). Four notes outside
the range: a doubled 与 or the old Long-phase wording (P00235-09, P00297-15, P00361-04), and the Treaty of Karlowitz
named as its event (P00367-17).

Decisions (proposal of this session, D1-D8 all approved; report notes/sessions/2026-12-06-S465-M1h2i.md):
  range P00451-P00852 (D1); register as S464: 的 for a possessive 之, the 自X起：…，至Y止 frame closed with 止 where
  the English has "until", 攻取/夺取/收复 for a bare 取, 在X获胜/战败 for 胜X/败X, 在 for a locative 于, X的战争 for an
  X之战 that means a war, an unclear 其 replaced by the name, no 把, no 为…所, no pronoun 之 (D2); X之治 -> X在位时期
  (D3); fixed 之 forms kept (D4); names as in the ruler rows and polity labels, doubtful rows to M1h-4 and labels to
  the h1 re-check (D5); P00297-15 in the plain Long-phase template, doubled 与 fixed (D6); English plain errors only (D7).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S465_M1h2i.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S465_M1h2i_fixes as H

SES = 'S465'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'PH': 'phase note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S465 D2-D6)',
       'EN': 'English plain error corrected: code or method wording left in the note (S465 D6-D7)'}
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2i: {why}', '')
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
