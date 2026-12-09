"""S463 - Stage M1h-2g: the full read of the last event notes, E07551-E08493 (data/events.csv), with the notes of those
events' polities (data/event_polities.csv; none in this range carry a note): Chinese, with the English only where a
method note is removed, a source code is written out ("enwiki" -> "English Wikipedia"), a duplicated citation is
dropped or a missing full stop is added.

Decisions (proposal of this session, D1-D7 all approved; report notes/sessions/2026-12-06-S463-M1h2g.md):
  events E07551-E08493 read in full EN beside ZH, with their event-polity notes (D1); no automatic verb rule: each
  flagged or classical-sounding sentence rewritten whole (D2); register as S460: concise written Chinese as in a
  reference work, 的 for a possessive 之, 将X交给Y for 以X予Y, 与 and 于/在 kept, no colloquial 把/了/和 (D3); source
  attributions kept, enwiki written out in English (D4); method notes removed in both languages (D5); names as in the
  ruler rows and polity labels, doubtful rows to M1h-4 (D6).
No fact, date or grade changes. Each change is logged with the old text.
Run from the repo root:  python changes/S463_M1h2g.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S463_M1h2g_fixes as H

SES = 'S463'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'EV': 'event note read in full EN beside ZH: register, names, meaning or form corrected (N1-N4; S463 D1-D6)',
       'EP': 'event-polity note read with its event: register, names or form corrected (N1-N4; S463 D1)'}
KEYCOL = {'data/events.csv': 'event_id'}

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
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-2g: {why}', '')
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
