"""S66a — present-day codes: coverage, core first (standards v1.26; Xuhui, 2026-11-07).

Xuhui: the codes are a legacy field not used on the old site; in v2 a polity may carry several codes, which is more
useful. So `present_day_codes` lists every present-day state the polity covered, with the core state(s) first
(v1.25 §8.4's core rule now decides only the order). This script restores the 38 lists cut by S66 N8, reordered
core-first: the S66 core codes, then the other codes in their previous order. A full assignment for all polities is
a Stage 3 item.

Run from the repo root:  python changes/S66a_codes_coverage.py   then  python scripts/validate.py
"""
import os, sys, csv, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S66a')
W = 'enwiki'
pat = re.compile(r'^(\S+) -> (\S+) \(N8 core rule')
n = 0
for row in csv.reader(open(os.path.join('changes', 'log.csv'), encoding='utf-8')):
    if len(row) >= 5 and row[0] == 'S66' and row[2] == 'codes':
        m = pat.match(row[4])
        old, core = m.group(1).split(';'), m.group(2).split(';')
        new = core + [c for c in old if c not in core]
        pid = row[3]
        assert d.polity(pid)['present_day_codes'] == ';'.join(core), pid
        d.set_polity(pid, present_day_codes=';'.join(new), source=W)
        d._note('codes', pid, f'{";".join(core)} -> {";".join(new)} (v1.26: coverage, core first; restores the pre-S66 list)', W)
        n += 1
d.save()
print('S66a done:', n, 'code lists restored, core first')
