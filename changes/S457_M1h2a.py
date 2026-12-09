"""S457 - Stage M1h-2a: the h2 rule pass over the Chinese of phase notes, event notes, event-polity notes and the six grade
justifications (data/phases.csv, data/events.csv, data/event_polities.csv: note_zh; data/ratings.csv: econ/mil/cult/tech/gov/soc
_why_zh), with the English only where a method leftover or a plain error is removed.

Decisions (plan notes/sessions/2026-12-06-S456-M1h2-plan.md D1-D14 a; this session's proposal D1-D11 a, report
notes/sessions/2026-12-06-S457-M1h2a.md):
  standards v1.76 §8 rule 9 (N1-N5), V53; register by rule (R1 卒, R2 为X所V, R3 然, R4 遂, R5 奔); names as in h1 (R8);
  one English template one Chinese form (R11, the repeated-pair read); form (R9); "Named by its content." dropped (R10);
  the V-Dem window restored (R12); 通行之式 -> 通行的形式 (R13); dropped years, figures and sources restored by hand (H, D7);
  English plain errors only (E1: "smithingin common use").
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S457_M1h2a.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S457_M1h2a_fixes as H

SES = 'S457'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'R1': '卒 written 去世/死于 (standards §8 rule 9 N1)',
       'R2': '为X所V written 被X+verb (N1)',
       'R3': '然 written 但 (N1)', 'R4': '遂 written 随后/随之 (N1)', 'R5': '奔X written 逃往X (N1)',
       'R8n': 'person or place name as in its ruler row or label (N2, standards §8 rules 4, 7)',
       'R8u': 'Umar (Arabic) 欧麦尔 as in the ruler rows (N2)', 'R8j': '"-ids" X王朝/X家族, not a bare 家 (N2)',
       'R9': 'form: traditional characters, English ordinals, Latin (N4)',
       'R10': '"Named by its content." dropped in both languages: a method note (S456 D8 a)',
       'R11': 'one English template, one Chinese form (N5)', 'R11p': 'repeated-pair read: wording corrected (N1, N5)',
       'R12': 'V-Dem data window restored (N3)', 'R13': '通行之式 written 通行的形式 (N1)',
       'H': 'dropped year, figure or source restored, or a plain fault corrected (N3, S456 D7 a)',
       'E1': 'English plain error: missing space before "in common use"'}
KEYCOL = {'data/phases.csv': 'phase_id', 'data/events.csv': 'event_id', 'data/ratings.csv': 'scope_id'}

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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2a: {why}', '')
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
