"""S458 - Stage M1h-2b: the sample read (800 cells, seed 457), pattern fixes over the h2 notes and grade lines, the hit lists of
the four strata between 2 and 5 % (Military, Social welfare, Culture, Technology) and the full read of event notes E00001-E01540
(data/events.csv, data/ratings.csv: Chinese, with the English only where a method leftover is removed).

Decisions (proposal of this session, D1-D9 all a; report notes/sessions/2026-12-06-S458-M1h2b.md):
  V-Dem restored in the Chinese where the English names it (R14, N3); one Chinese form per template phrase (R11, N5);
  ASCII quotes, bare bracketed years and Arianism as 阿里乌派 (R9, N4/N2); the "stored" method leftover rewritten in both
  languages (M1); 之之, the pronoun 之 and 为X所V read hit by hit in the four strata (D3); event notes read in full EN beside ZH
  (EV: register, names, meaning, form; dropped enwiki titles restored); "The enwiki name." / 英文维基名称 and the other
  method notes dropped in both languages (R10).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S458_M1h2b.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S458_M1h2b_fixes as H

SES = 'S458'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'R9': 'form: full-width quotation marks, 年 after a bracketed year, Arianism 阿里乌派 (standards §8 rule 9 N4, N2)',
       'R10': 'method note dropped in both languages ("The enwiki name.", "Named by its content", a reading note) (S456 D8 a)',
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2b: {why}', '')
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
