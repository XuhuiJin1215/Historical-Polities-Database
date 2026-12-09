"""S459 - Stage M1h-2c: the 400 fresh samples (seed 458) read, the families they showed fixed across the four strata
(Military, Social welfare, Culture, Technology) and the full read of event notes E01541-E03043
(data/events.csv, data/ratings.csv, data/phases.csv: Chinese, with the English only where a method note is removed or a
ladder word rewritten).

Decisions (proposal of this session, D1-D10 all a; report notes/sessions/2026-12-06-S459-M1h2c.md):
  one Chinese form per template (R11: "Ordinary output" 文化产出一般, "customary obligations" 习惯义务, the 1800 bondage lines);
  the rubric ticks "(patron named)", "(invader named)", "the guarantor named", ": a breakdown named" and the like dropped in
  both languages, and "(a descriptive name; ...)", "(tested)", "(a phase of the khanate)" in event notes (R10); "the C row" as
  "grade C" in the English (R12); 之 + a positional word + 之 counted as two 之, passives 为X+V, 惟, the pronoun 之 read by hand
  (D8); names as in the ruler rows and polity labels (N2: 制蓬峨, 齐里王朝, 酋长国, 普腊蒂哈腊, 迦罗朱利, 加兹尼 ...); event notes
  read in full EN beside ZH (EV).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S459_M1h2c.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S459_M1h2c_fixes as H

SES = 'S459'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'R12': 'ladder word: "the C row" written as "grade C" in the English (the Chinese X档 kept) (S459 D4)',
       'D8': 'register: 为X+V passive, 之 + positional word + 之, 惟, pronoun 之 or a classical form rewritten; sample faults (N1, N3)',
       'N2': 'names as in the ruler rows, polity labels and the glossary (standards §8 rule 9 N2)',
'R9': 'form: full-width quotation marks, 年 after a bracketed year, Arianism 阿里乌派 (standards §8 rule 9 N4, N2)',
       'R10': 'method note dropped in both languages (a rubric tick such as "(patron named)", "(a descriptive name; ...)", "(tested)") (S456 D8 a, S459 D3)',
       'R11': 'one English template phrase, one Chinese form (N5)',
       'R14': 'V-Dem named in the Chinese as in the English (N3)',
       'M1': 'method leftover: "stored" (the figure kept in this database) rewritten for readers, EN and ZH',
       'D3': 'register: two 之 in a clause, the pronoun 之, 为X所V or a classical form rewritten in modern Chinese (N1)',
       'EV': 'event note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4)'}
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2c: {why}', '')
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
