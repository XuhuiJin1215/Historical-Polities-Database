"""S67 — 2.14 close, C6: Stage 2 closing check.

The comparison with Stage 1 (scripts/compare_stage1.py) found 127 spans without a `source`, all in G01–G03
(S14–S27). Their review-sheet rows show them checked against English Wikipedia with no date change ("ok", "keep",
"rulers", "names"…), but those early passes recorded confirmations only in the sheets, before `verify_span` was used.
This script records the confirmation in the data (source = enwiki, logged as verify_span); T'aebong (901–918), whose
sheet row was blank, was checked in S67 (enwiki: Taebong, Kung Ye).

Run from the repo root:  python changes/S67_C6_close.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S67')
todo = [(s['polity_id'], s['span_no']) for s in d.t['spans'] if not s['source']]
for pid, n in todo:
    d.set_span(pid, int(n), source='enwiki')
d.save()
print('S67 done:', len(todo), 'spans confirmed; spans without source now', sum(1 for s in d.t['spans'] if not s['source']))
