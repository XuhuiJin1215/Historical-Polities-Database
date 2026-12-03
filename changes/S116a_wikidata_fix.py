"""S116a — after Xuhui's fetch of the S116 requests (2026-11-10): the four '~' place requests (coordinates only) came back 'conflict'
because S116 had already entered the same modern points by hand (Xining, Ping'an in Haidong, Wuwei, Luxi in Yunnan). The points stand;
the rows are marked 'manual' (as place.ledu in S94a), so the list shows no open conflict. No data in repo/ changes.
Run from the repo root:  python changes/S116a_wikidata_fix.py"""
import csv, os
P = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
IDS = {'place.qingtang', 'place.zongge', 'place.xiliang', 'place.miluolong'}
with open(P, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f)); cols = list(rows[0].keys())
n = 0
for r in rows:
    if r['session'] == 'S116' and r['id'] in IDS and r['status'] == 'conflict':
        r['status'] = 'manual'
        r['note'] = 'S116a: point of the modern place entered by hand in S116 (approximate); item not stored'
        n += 1
assert n == 4, n
with open(P, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
    w.writeheader(); w.writerows(rows)
print('S116a:', n, 'rows marked manual')
