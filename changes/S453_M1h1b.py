"""S453 - Stage M1h-1b: Chinese labels of the phases (data/phases.csv name_zh), after a full read EN beside ZH (S451 D8 a), with the
rules of standards v1.73 §8 (Chinese names and labels).

Decisions (this session's report, notes/sessions/2026-12-05-S453-M1h1b.md, D1-D8 all a):
  D1 rules R1-R8 as proposed (reign, term and government labels as X时期; 自A至B as A至B, 自A起 as A后; 之 only in fixed forms),
  D2 years drop except where part of an established document or event name (1997年宪法),
  D3 a label that is only a person's name becomes X时期, D4 whole-polity phases that repeat the polity name get a label for what
  marks them, D5 traditional characters of personal and place names added to TRAD_ALLOW, D6 standards v1.73 (之治 only in
  established names), D7 the whole read in this session, D8 English names: plain errors only (none found).
Only Chinese phase labels change; no English text, note, fact or date. Each change is logged (op set_name_zh) with the old text.
Run from the repo root:  python changes/S453_M1h1b.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
import S453_M1h1b_fixes as H

SES = 'S453'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
WHY = {'S': 'label in concise modern Chinese, distinguishing word first; 之 only in fixed forms (standards §8)',
       'D': 'reign, term or government written X时期; 自A至B as A至B, 自A起 as A后 (S453 D1 a)',
       'R': "a label that is only a person's name written X时期 (S453 D3 a)",
       'W': 'whole-polity phase labelled by what marks it, not by the polity name (S453 D4 a)',
       'P': 'polity name dropped from the phase label (standards §8)',
       'Y': 'years dropped; kept only in established document or event names (S453 D2 a)',
       'J': '"-ids" written 家族, not a bare 家 (S451 D3 a)',
       'F': 'form: · separator, full-width brackets, no Latin (S451 D4 a)',
       'T': '自-form rephrased (S453 D1 a)',
       'X': 'plain error corrected: the Chinese did not match the English or had the wrong meaning',
       'A': 'established Chinese name (S451 D2 a)',
       'C': 'one referent, one Chinese name across the tables (S451 D5 a)',
       'M': 'emirate written 酋长国, as in Chinese reference works (S452 D3 a)'}

d = Data('.', session=SES)
stats = collections.Counter(); diff = []
rows = {r['phase_id']: r for r in d.t['phases']}

for pid, old, new, cls in H.PHASES:
    r = rows.get(pid)
    if r is None:
        raise SystemExit(f'{pid}: no such phase')
    if r['name_zh'] != old:
        raise SystemExit(f'{pid}: name_zh is {r["name_zh"]!r}, expected {old!r}')
    r['name_zh'] = new
    d._touch('phases')
    d._note('set_name_zh', pid, f'data/phases.csv name_zh was: {old}. M1h-1b: {WHY[cls]}', '')
    stats[cls] += 1
    diff.append({'class': cls, 'table': 'data/phases.csv', 'id': pid, 'column': 'name_zh', 'old': old, 'new': new})

# one label per phase within a polity
seen = collections.defaultdict(set)
for r in d.t['phases']:
    if r['name_zh'] in seen[r['polity_id']]:
        raise SystemExit(f'{r["phase_id"]}: duplicate label {r["name_zh"]} in {r["polity_id"]}')
    seen[r['polity_id']].add(r['name_zh'])

print(f'{SES}: {sum(stats.values())} cells changed')
for k, v in sorted(stats.items()):
    print(f'  phases {k:<6} {v:>5}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
