"""S464 - Stage M1h-2h: the phase notes (data/phases.csv). The phase templates written in one Chinese form across all
7,948 notes, then the full read of the notes of P00001-P00450 (1,736 notes), Chinese, with the English only where a
source code is written out ("ruwiki" -> "Russian Wikipedia"), a repeated template label is dropped, or a capital
after a template label is lowered.

Decisions (proposal of this session, D1-D8 all approved; report notes/sessions/2026-12-06-S464-M1h2h.md):
  one Chinese form per template on all notes, stacked labels in brackets (D1); "polity" is always 政权, never 政体
  (D2); English source codes written out, repeated "The whole polity:" dropped (D3); register as S463: 的 for a
  possessive 之, the 自X起：…，至Y止 frame closed with 止 where the English has "until", 与/及 for 和, no 把, no
  为…所, no pronoun 之 (D4); names as in the ruler rows and polity labels, doubtful rows to M1h-4 (D5); range
  P00001-P00450 (D6); notes on events after June 2026 changed in wording only (D7).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S464_M1h2h.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S464_M1h2h_fixes as H

SES = 'S464'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TP': 'phase template written in its one Chinese form (S464 D1-D3)',
       'PH': 'phase note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S464 D4-D5)',
       'EN': 'English source code written out, repeated template label dropped or capital lowered (S464 D3)'}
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2h: {why}', '')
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
