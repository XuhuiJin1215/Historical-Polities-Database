"""S476 - Stage M1h-2s: full read of event notes E01391-E03043 EN beside ZH, the h2 hit lists, the Military
free-之 hit list and the S475 re-read faults (S475 D12; proposal D1-D8 approved, Xuhui "Approved.").

  FR  event notes E01391-E03043 read note by note, English beside Chinese (no diff-reading; S475 D4, S476 D6):
      possessive 之, bare classical verbs (攻, 围, 杀, 废, 逐X出, 据, 俘, 擒 ...), rule-draft artifacts and classical
      clauses written in modern Chinese; names, quotations and set phrases (借X之助, 之手, 之首, 应X之请) kept.
  HJ  的军 left by the S473 rule for 之军 -> 的军队 (events; 的军中/军工/军镇/军法 kept).
  HH  以X的号登位 and 的号 -> 登位，称X / 称号 / 尊号.
  HD  classical 遁 -> 逃/撤 (支遁, a name, kept).
  HL  bare 劫 -> 洗劫 / 劫掠 / 劫持; 劫奴 -> 掳掠奴隶; 劫牛 -> 劫掠牛群 (titles 罗马之劫 etc. kept; S476 D3 a).
  ML  Military justifications with a free 之 read in full EN beside ZH (S476 D4).
  RR  the 20 faults of the S475 independent re-read (S475-reread.csv, zh_fixed checked against EN; S476 D5).
  F1  meaning faults against the English (E01482 攻取 for "took" a site by agreement; E02347 "outlasted";
      P00701-07 "beaten at Wayna Daga" written as a victory).
  English unchanged; no grade, fact or name change.
Each change is logged with the old text.
Run from the repo root:  python changes/S476_M1h2s.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S476_M1h2s_fixes as H

SES = 'S476'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'FR': 'event note read in full EN beside ZH: possessive 之, bare classical verb, rule artifact or classical clause in modern form (N1; S476 D6)',
       'HJ': 'h2 hit list: rule artifact 的军 for 之军 written 的军队 (N1; S476 D2)',
       'HH': 'h2 hit list: rule artifact 以X的号 written 称X / 称号 (N1; S476 D2)',
       'HD': 'h2 hit list: classical 遁 in modern form (N1; S476 D2)',
       'HL': 'h2 hit list: bare 劫 written in full (洗劫/劫掠/劫持/掳掠奴隶; N1; S476 D2, D3)',
       'ML': 'Military justification with a free 之 read in full EN beside ZH (N1; S476 D4)',
       'RR': 'fault of the S475 independent re-read fixed (S475-reread.csv; S476 D5)',
       'F1': 'meaning fault against the English corrected (N3; S476 D4, D6)'}
KEYS = {'data/ratings.csv': 'scope_id', 'data/phases.csv': 'phase_id', 'data/events.csv': 'event_id'}

d = Data('.', session=SES)
index = {p: {r[KEYS[p]]: r for r in d.t[p[5:-4]]} for p in sorted({c[0] for c in H.CELLS})}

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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-2s: {why}', '')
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
