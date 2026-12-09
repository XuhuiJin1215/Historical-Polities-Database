"""S477 - Stage M1h-3a: blind read of the S476 close samples, then the h3 rule pass on the short tables
(proposal D1-D12 approved, Xuhui "Approved.").

  SA  faults of the S476 close samples (seed 476) fixed: event notes 4 (stricter), Military 20 (8 clear, 12 stricter);
      zh_fixed in notes/review/S476-close-samples.csv, each checked against the English (D1).
  VA  Vatican City (P01098-01/-03/-04/-05): area_kkm2 0.44/0.49 -> 0.00044/0.00049 (44 ha / 0.49 km^2), notes EN+ZH;
      the area grade (D) is unchanged under the whole-thousand-km^2 grading, so no rating line changes (S475 D14, S477 D4).
  ND  en dash between digits in h3 Chinese notes -> em dash (N4; S475 D15, S477 D5).
  CK  Chokwe: 乔克韦 -> 乔奎 (zhwiki 乔奎人, 喬奎語; the majority form in the data; S477 D6).
  LG  the 'legacy'/旧数据 notes of h3 rewritten EN+ZH: 'earlier figure/start/end ...' / 此前数据、此前的起始年/终年;
      a clause that only recorded a deletion dropped (X1284) (S450 D2, S475 D6, S477 D10).
  RP  h3 rule pass on flags, administrations and relations (D7, D8): possessive 之 -> 的 with the S473 protections and an h3
      fixed-form list; S457 forms (为X所V, 卒, 然, 遂, 奔); bare 取 written in full (夺取/收复/取得); pronoun 之 named;
      every draft read as a one-line diff, rule artifacts hand-written (D8).
  BV  bare 杀/围/攻/废/逐X出 and 胜于 in the event notes outside E01391-E03043, read as diffs (S476 D11 a, S477 D11).
Names, grades and facts unchanged except the Vatican area figure. Each change is logged with the old text.
Run from the repo root:  python changes/S477_M1h3a.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S477_M1h3a_fixes as H

SES = 'S477'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'SA': 'fault of the S476 close sample fixed (S476-close-samples.csv; N1-N3; S477 D1)',
       'VA': 'Vatican City area 1,000 times too large corrected: 44 ha / 0.49 km² (S475 D14, S477 D4)',
       'ND': 'en dash between digits written as an em dash in Chinese (N4; S475 D15, S477 D5)',
       'CK': 'Chokwe written 乔奎 as on zhwiki (S477 D6)',
       'LG': '"legacy" note rewritten EN+ZH as an earlier figure or date (S450 D2, S475 D6, S477 D10)',
       'RP': 'h3 rule pass, draft read as a diff: possessive 之, S457 forms, bare verbs, pronoun 之 (N1; S477 D7, D8)',
       'BV': 'bare classical verb in an event note written in full (N1; S476 D11, S477 D11)'}
NAT = {'flags': ('polity_id', 'start'), 'administrations': ('admin_id',), 'relations': ('from_id', 'to_id', 'type', 'start'),
       'polity_attributes': ('polity_id', 'attribute', 'value_id', 'role', 'start'), 'measures': ('scope_id',),
       'exclusions': ('exclusion_id',), 'spans': ('polity_id', 'span_no'), 'events': ('event_id',), 'ratings': ('scope_id',)}
d = Data('.', session=SES)
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    name = path[5:-4]
    index[path] = {'|'.join(r[c] for c in NAT[name]): r for r in d.t[name]}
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
    d._note(f'set_{col}', k, f'{path} {col} was: {old or "∅"}. M1h-3a: {why}', '')
    for c in cls.split('+'):
        stats[(path, col, c)] += 1
    diff.append({'class': cls, 'table': path, 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes')
for (p, l, k), v in sorted(stats.items()):
    print(f'  {p:<30} {l:<14} {k:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
