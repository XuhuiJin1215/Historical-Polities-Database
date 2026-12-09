"""S473 - Stage M1h-2q: cross-dimension templates and the hit lists of Military, Social welfare, Culture and Technology
(S472 plan B, Xuhui). Proposal D1-D12 approved (D11 b: no API pipeline for now).

  Template forms across the six justification columns, all rows: "ordinary for the period/its time/its era" -> 属当时一般水平
  (D1); "nothing places it above or below the ordinary" -> 无从判断其高于或低于一般水平, "top tenth" -> 最高十分之一 (D2);
  Technology "no technique of its own recorded" -> 未见自有技术的记载 (D3). Repeated hit sentences (251, used 2+ times) read
  once and carried to every row (D4). The 5,525 single hit sentences (a 之 outside fixed forms or a bare one-character
  classical verb) read under standards v1.77 §8 rule 9 N1: a rule draft of possessive 之 -> 的 (verbs in Military), every
  draft read as a diff and corrected by hand (D5, D6). No grade, fact or name changes; English unchanged (D7).
Each change is logged with the old text.
Run from the repo root:  python changes/S473_M1h2q.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S473_M1h2q_fixes as H

SES = 'S473'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TP': 'justification template phrase in one Chinese form across the six dimensions, all rows (N1, N5; S473 D1-D3)',
       'RP': 'repeated hit sentence read once and carried to every row: register (N1; S473 D4)',
       'HL': 'hit-list sentence read: possessive 之 or one-character classical verb in modern form (N1; S473 D5-D6)'}
def key(path, r):
    if path == 'data/event_polities.csv':
        return f"{r['event_id']}|{r['polity_id']}|{r['role']}"
    return r[{'data/ratings.csv': 'scope_id', 'data/phases.csv': 'phase_id', 'data/events.csv': 'event_id'}[path]]

d = Data('.', session=SES)
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    index[path] = {key(path, r): r for r in d.t[path[5:-4]]}

stats = collections.Counter(); diff = []
for path, k, col, old, new, cls in H.CELLS:
    r = index[path].get(k)
    if r is None:
        raise SystemExit(f'{path} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(path[5:-4])
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2q: {why}', '')
    for c in cls.split('+'):
        stats[(path, col, c)] += 1
    diff.append({'class': cls, 'table': path, 'id': k, 'column': col, 'old': old, 'new': new})

print(f'{SES}: {len(diff)} changes')
for (p, l, k), v in sorted(stats.items()):
    print(f'  {p:<26} {l:<14} {k:<5} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
