"""S470 - Stage M1h-2n: the Governance justifications (ratings.gov_why_zh), second half read in full: rows 3,975-7,948
(P00989-08 to P02478-02), Chinese read beside the English, the English corrected only where a plain error was found.
Repeated EN/ZH pairs read once in place and carried to every row with the same pair. Stacked verdicts ("A strong;
B weak: x; y") written with each test's evidence beside its verdict in both languages (47 rows, 4 of them before the range).

Decisions (proposal of this session, D1-D10 all approved; report notes/sessions/2026-12-07-S470-M1h2n.md):
  all 3,974 rows in one session (D1); register as S469: 的 for a possessive 之, 在 for a locative 于, an unclear 其
  replaced by the name, 至其 rewritten, 攻取/夺取, X的战争, 家族/王朝, no 把, no 为...所 (D2); the five 皆 verdicts in the
  X为强 / 余项为弱 form, the quotation "两昆弥皆弱" kept (D3); repeated pairs read in place and carried to every row (D4);
  project terms kept: the five tests, 领土控制X%（V-Dem）, 财政能力第N百分位, V-Dem windows, 无V-Dem数据 (D5); omitted or
  garbled facts restored, original-language terms in brackets (D6); no grade or fact changes (D7); names by ruler rows
  and polity labels, phase-name or established forms kept and the pair listed for M1h-4 (D8); English plain errors only (D9).
Each change is logged with the old text.
Run from the repo root:  python changes/S470_M1h2n.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S470_M1h2n_fixes as H

SES = 'S470'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'RP': 'repeated Governance justification pair read once and corrected in every row that carries it (N1-N4; S470 D4)',
       'GV': 'Governance justification read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S470 D2, D3, D5-D8)',
       'EN': 'English plain error corrected: a stacked verdict given its evidence, method wording removed or an omitted clause restored (S470 D6, D9)'}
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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2n: {why}', '')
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
