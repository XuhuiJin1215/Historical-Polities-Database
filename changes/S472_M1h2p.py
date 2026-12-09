"""S472 - Stage M1h-2p: the h2 close sample (S471 D16; S456 D9, S460 D16). Nine strata, 1,100 cells drawn by cell with
seed 472 (notes/scripts/s472_close_sample.py), cells of the S457-S459 samples and the S463 pilot left out: event notes,
event-polity notes, phase notes, Governance, Economy, Culture and Technology 100 each, Military and Social welfare 200
each; every cell read EN beside ZH against standards v1.76 §8 rule 9 (F1 meaning, F2 names, F3 form, F4 register).

Decisions (proposal of this session, D1-D8 all approved; report notes/sessions/2026-12-07-S472-M1h2p.md):
  sample design as above (D1); F4 marked as the full reads S464-S471 marked it: a possessive 之 where a reference work
  writes 的, bare classical verbs (取, 败, 胜, 袭, 陷), an unclear 其; fixed forms, quotations, established names and
  set phrases stay; a lone locative 于 is not a fault (D2); a cell counts once, F1-F4, threshold 5 % (D3); template
  forms across the six justification columns on all rows before the draw: grade 档 -> 级, 末五分之一 -> 最低五分之一,
  五分之一之线/之上 -> 线/以上, 十分之一之死亡 -> 十分之一人口死亡 (饥荒 forms likewise), 崩坏 -> 崩溃 (D4);
  every fault found in the sample fixed (D6). One family fix beside a sampled fault: "regalian rights" 王权 ->
  王室特权 (P00338-04, Governance). No grade or fact changes; English plain errors only.
Each change is logged with the old text.
Run from the repo root:  python changes/S472_M1h2p.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S472_M1h2p_fixes as H

SES = 'S472'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TP': 'justification template phrase in one Chinese form across the six dimensions, all rows (N5; S472 D4)',
       'FA': 'same mistranslation as a sampled fault, fixed beside it (N3; S472 D6)',
       'CS': 'h2 close-sample cell read EN beside ZH: fault fixed (register, meaning or form; N1-N4; S472 D2, D6)',
       'EN': 'English plain error corrected: missing full stop (S472 D6)'}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2p: {why}', '')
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
