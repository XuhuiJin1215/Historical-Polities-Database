"""S469 - Stage M1h-2m: the Governance justifications (ratings.gov_why_zh), first half read in full: rows 1-3,974
(P00001-01 to P00989-07), Chinese read beside the English, the English corrected only where a plain error was found.
Across all 7,948 rows: one Chinese form per verdict (X为弱 / X为强, two tests joined with 与, three or more with 、...与),
the opening/closing-of-the-phase and territory templates in one form, and the 170 repeated EN/ZH pairs read once.

Decisions (proposal of this session, D1-D10 all approved; report notes/sessions/2026-12-07-S469-M1h2m.md):
  two sessions split at P00989-07, Economy moves to S471 (D1); verdicts X为弱 / X为强, 皆弱/皆强 dropped (D2);
  test names capitalised in English verdicts (D3); register as the phase reads: 的 for a possessive 之, 在 for a
  locative 于, an unclear 其 replaced by the name, 攻取/夺取, X的战争, 家族/王朝, no 把, no 为...所 (D4);
  project terms kept: the five tests, 领土控制X%（V-Dem）, 财政能力第N百分位, 余项一般 (D5); omitted or garbled
  facts restored (D6); no grade or fact changes (D7); names by ruler rows and polity labels, the phase-name or an
  established form kept where a row differs and the pair listed for M1h-4 (D8); English plain errors only (D9).
Each change is logged with the old text.
Run from the repo root:  python changes/S469_M1h2m.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S469_M1h2m_fixes as H

SES = 'S469'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'TP': 'Governance verdict or template written in one Chinese form across all rows (N5; S469 D2, D5)',
       'RP': 'repeated Governance justification pair read once and corrected in every row that carries it (N1-N4; S469 D4-D6)',
       'GV': 'Governance justification read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S469 D4-D8)',
       'EN': 'English plain error corrected: test names capitalised in a verdict, a list joined with "and", method wording or a missing full stop (S469 D3, D9)'}
KEYCOL = {'data/ratings.csv': 'scope_id'}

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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2m: {why}', '')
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
