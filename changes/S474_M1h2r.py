"""S474 - Stage M1h-2r: register re-pass of the event notes E00001-E03043, the 289 event-polity notes and the Governance
"through" rows (S473 plan, Xuhui). Proposal D1-D6 approved.

  Event notes: a rule draft of possessive 之 -> 的 and the bare verbs (取, 败, 胜, 袭, 陷) written in full, every rule-marked
  spot read as a diff and corrected by hand (names, quotations, set phrases kept), classical clauses (徙, 遁, 复其, 尽有, 既 ...)
  rewritten in modern Chinese. Event-polity notes read in full. Governance: "through" rendered 借 -> 通过 (28 rows).
  No grade, fact or name changes; English unchanged.
Each change is logged with the old text.
Run from the repo root:  python changes/S474_M1h2r.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S474_M1h2r_fixes as H

SES = 'S474'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'EV': 'event note read: possessive 之 or bare classical verb or classical clause in modern form (N1; S474 D1, D4)',
       'EP': 'event-polity note read: register (N1; S474 D2, D4)',
       'SF': 'close-sample fault fixed, or the same pattern across the range (借…之助/之力 -> 借助…的援助/力量; sample faults in Governance, Military, Social welfare, Culture; N1; S474 D5)',
       'GV': 'Governance justification: "through" rendered 通过 in place of classical 借 (N1; S474 D3)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2r: {why}', '')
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
