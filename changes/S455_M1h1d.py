"""S455 - Stage M1h-1d: names of excluded candidates and of territories under outside rule (data/exclusions.csv, data/administrations.csv:
name_zh, name_en; exclusion reasons where a member list or a Cliopatria layer moves out of a name), and the ruler-name consistency pass
(data/rulers.csv name_zh, alt_name_zh; data/polities.csv founder_zh; the phase, event and polity names that name the same person).

Decisions (this session's report, notes/sessions/2026-12-06-S455-M1h1d.md, D1-D12 all a):
  D1 rules for exclusion and administration names (standards v1.75 §8 rule 2c), D2 a repeated year range dropped in both languages,
  D3 names over 40 characters shortened, the member list into the reason, D4 codes and source names out of names, D5 one person one
  Chinese form, D6 the glossary applied to persons, D7 ruler form faults and V52 on all name columns, D8 P00754 kept, D9 the close
  sample, D10 standards v1.75, D11 one session, D12 English: plain errors and the D2-D4 changes only.
No fact, date or note other than the exclusion reasons named in REASONS changes. Each change is logged with the old text.
Run from the repo root:  python changes/S455_M1h1d.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S455_M1h1d_fixes as H

SES = 'S455'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'Y': 'repeated year range dropped: the site prints the years beside the name (S455 D2 a)',
       'Z': 'name in modern Chinese; 之 only in fixed forms (standards §8 rule 2c)',
       'L': 'name over 40 characters shortened; the member list moved into the reason (standards §8 rule 6, S455 D3 a)',
       'K': 'rule code or source name taken out of the name (S455 D4 a)',
       'J': '"-ids" written X王朝 or X家族 (standards §8 rule 2)',
       'M': 'every emirate 酋长国 (standards §8 label rule 4)',
       'F': 'form (standards §8 rule 3)', 'S': 'name in concise modern Chinese (standards §8 rule 2c)',
       'X': 'plain error corrected: the name did not match the English or the territory',
       'C': 'one person, one Chinese form in every table (standards §8 rule 4, S455 D5 a)',
       'G': 'glossary of recurring elements applied to a person name (standards §8 rule 7, S455 D6 a)'}
KEYCOL = {'data/exclusions.csv': 'exclusion_id', 'data/administrations.csv': 'admin_id', 'data/rulers.csv': 'ruler_id',
          'data/polities.csv': 'polity_id', 'data/phases.csv': 'phase_id', 'data/events.csv': 'event_id'}

d = Data('.', session=SES)
stats = collections.Counter(); diff = []
def rowkey(path, r):
    if path == 'data/polity_names.csv':
        return f"{r['polity_id']}|{r['name_type']}|{r['name_en']}|{r['start']}"
    return r[KEYCOL[path]]
index = {}
for path in sorted({c[0] for c in H.CELLS}):
    name = path[5:-4]
    index[path] = {rowkey(path, r): r for r in d.t[name]}

for path, key, col, old, new, cls in H.CELLS:
    r = index[path].get(key)
    if r is None:
        raise SystemExit(f'{path} {key}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {key} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch(path[5:-4])
    d._note(f'set_{col}', key, f'{path} {col} was: {old or "∅"}. M1h-1d: {WHY[cls]}', '')
    stats[(path, cls)] += 1
    diff.append({'class': cls, 'table': path, 'id': key, 'column': col, 'old': old, 'new': new})

for xid, old_en, new_en, old_zh, new_zh, cls in H.REASONS:
    r = index['data/exclusions.csv'][xid]
    if r['reason_en'] != old_en or r['reason_zh'] != old_zh:
        raise SystemExit(f'{xid}: reason changed since the fixes were drawn')
    d.set_text('data/exclusions.csv', (xid,), 'reason', en=new_en, zh=new_zh, reason=f'M1h-1d: {WHY[cls]}')
    stats[('data/exclusions.csv reason', cls)] += 1
    diff.append({'class': cls, 'table': 'data/exclusions.csv', 'id': xid, 'column': 'reason', 'old': old_en + ' | ' + old_zh,
                 'new': new_en + ' | ' + new_zh})

# names stay unique where the standards ask for it (events, polity labels); exclusion and administration names checked too
for name, idc in (('events', 'event_id'), ('exclusions', 'exclusion_id'), ('administrations', 'admin_id')):
    for col in ('name_zh', 'name_en'):
        seen = {}
        for r in d.t[name]:
            if r[col] in seen and not (name == 'events' and col == 'name_en'):
                raise SystemExit(f'{name} {r[idc]}: duplicate {col} {r[col]} (also {seen[r[col]]})')
            seen[r[col]] = r[idc]

print(f'{SES}: {len(diff)} changes')
for (p, k), v in sorted(stats.items()):
    print(f'  {p:<32} {k:<3} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
