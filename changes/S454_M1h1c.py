"""S454 - Stage M1h-1c: Chinese event names (data/events.csv name_zh), after a full read EN beside ZH (S451 D8 a), with the rules
of standards v1.74 §8 rule 2b (event names).

Decisions (this session's report, notes/sessions/2026-12-06-S454-M1h1c.md, D1-D9 all a):
  D1 rules R1-R8 (established names stay; modern headline order, 之 only in fixed forms; treaties without a name A—B条约 between
  polities, A与B条约 between persons; years: a leading year of a usual name stays, a bracketed year only where needed to keep names
  unique; polity and place names stay; "-ids" X王朝/X家族; classical words modernised; 之死 stays, never two 之),
  D2 bracketed years kept only where needed (or where the bare name is better known for another event), D3 leading years kept,
  D4 polity and place names kept, D5 之死 kept as a fixed form, D6 allow lists (篠 摺 綝; Z世代 M23 第2A条), D7 standards v1.74 and
  V52 on events, D8 the whole read in this session, D9 English names: plain errors only (none found; Chinese contradictions fixed).
Only Chinese event names change; no English text, note, fact or date. Each change is logged (op set_name_zh) with the old text.
Run from the repo root:  python changes/S454_M1h1c.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S454_M1h1c_fixes as H

SES = 'S454'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'O': 'event name in modern word order; 之 only in fixed forms (standards §8 rule 2b)',
       'B': 'bracketed year dropped: the site prints the year beside the name, and the name stays unique (S454 D2 a)',
       'K': 'classical word modernised (取, 并, 于-forms, 卒) (S454 D1 a)',
       'T': 'treaty without a name of its own written A—B条约 (polities) or A与B条约 (persons) (S454 D1 a)',
       'J': '"-ids" written X王朝 or X家族, not a bare 家 or 朝 (standards §8 rule 2)',
       'F': 'form: 《》 dropped from names, hyphen for compound names, dash for pairings (standards §8 rule 3)',
       'S': 'name in concise modern Chinese (standards §8 rule 2)',
       'C': 'one referent, one Chinese name across the tables (S451 D5 a)',
       'A': 'established Chinese name (S451 D2 a)',
       'X': 'plain error corrected: the Chinese did not match the English or the event'}

d = Data('.', session=SES)
stats = collections.Counter(); diff = []
rows = {r['event_id']: r for r in d.t['events']}

for eid, old, new, cls in H.EVENTS:
    r = rows.get(eid)
    if r is None:
        raise SystemExit(f'{eid}: no such event')
    if r['name_zh'] != old:
        raise SystemExit(f'{eid}: name_zh is {r["name_zh"]!r}, expected {old!r}')
    r['name_zh'] = new
    d._touch('events')
    d._note('set_name_zh', eid, f'data/events.csv name_zh was: {old}. M1h-1c: {WHY[cls]}', '')
    stats[cls] += 1
    diff.append({'class': cls, 'table': 'data/events.csv', 'id': eid, 'column': 'name_zh', 'old': old, 'new': new})

# Chinese event names stay unique (standards §8 name uniqueness, V47)
seen = {}
for r in d.t['events']:
    if r['name_zh'] in seen:
        raise SystemExit(f'{r["event_id"]}: duplicate Chinese name {r["name_zh"]} (also {seen[r["name_zh"]]})')
    seen[r['name_zh']] = r['event_id']

print(f'{SES}: {sum(stats.values())} cells changed')
for k, v in sorted(stats.items()):
    print(f'  events {k:<6} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
