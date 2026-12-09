"""S495 - Stage M1h-B1.5: measures notes written by the Message Batches API (b1-run, Opus 5.5 effort low; S494 D1-D4 a),
checked in this session and applied with the session's fixes.

  RD  rule draft only (之 -> 的 with the protected forms, years, Cliopatria/enwiki templates, brackets); the writer returned '='
  BW  the writer's text (modern Chinese, meaning as the English; D3 templates: layer names and enwiki titles in English)
  HF  hand fix in S495 (writer name changes put back to the database form, unit and number forms, P01874-03, P00807-01)
  DL  ZH-only check note deleted (S493 D6 a: P00297-15, P02476-01, P02476-02)
  EN  English fault fixed (P01503-02, P01874-03; P00807-01 working trace)
A cell can carry several classes (one per sentence). Each change is logged with the old text.
Run from the repo root:  python changes/S495_M1hB1.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S495_M1hB1_fixes as H

SES = 'S495'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'RD': 'rule draft (之 -> 的, templates; S493 D2)',
       'BW': 'batch writer Opus 5.5 low, read in S495 (S494 D1)',
       'HF': 'S495 hand fix',
       'DL': 'ZH-only check note deleted (S493 D6)',
       'EN': 'English fault fixed (S493 §6)'}
d = Data('.', session=SES)
index = {r['scope_id']: r for r in d.t['measures']}
stats = collections.Counter(); diff = []
for k, col, old, new, cls in H.CELLS:
    r = index.get(k)
    if r is None:
        raise SystemExit(f'measures {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'measures {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch('measures')
    why = '; '.join(WHY[c] for c in cls.split('+'))
    d._note(f'set_{col}', k, f'data/measures.csv {col} was: {old or "∅"}. M1h-B1: {why}', '')
    for c in cls.split('+'):
        stats[(col, c)] += 1
    diff.append({'class': cls, 'table': 'data/measures.csv', 'id': k, 'column': col, 'old': old, 'new': new})
print(f'{SES}: {len(diff)} changes')
for (l, c), v in sorted(stats.items()):
    print(f'  {l:<8} {c:<4} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
