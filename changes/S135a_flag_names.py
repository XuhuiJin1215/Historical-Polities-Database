"""S135a — Commons renamed two Siamese flag files (reported by fetch_media.py after S135, 2026-11-12):
  Flag of Thailand 1855.svg   -> Flag of Siam (1855).svg
  Flag of Thailand (1916).svg -> Flag of Siam (1916).svg
The flag rows take the new names (set_flag, logged). The two media.csv rows that fetch_media.py wrote under the old names
describe the same files (it followed the redirects), so their `commons_file` is renamed in place and the file re-sorted as
fetch_media.py writes it (a metadata correction: media.csv is not handled by edit_ops).
Run from the repo root:  python changes/S135a_flag_names.py   then  python scripts/fetch_media.py  (downloads the two images
under their new names) and  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

RENAMES = {'Flag of Thailand 1855.svg': 'Flag of Siam (1855).svg', 'Flag of Thailand (1916).svg': 'Flag of Siam (1916).svg'}
d = Data('.', session='S135a')
RAT = 'P00899'
for start, new in ((1855, 'Flag of Siam (1855).svg'), (1916, 'Flag of Siam (1916).svg')):
    d.set_flag(RAT, start, commons_file=new, source='enwiki',
               reason='renamed on Commons (fetch_media.py redirect report, 2026-11-12); the old name redirects to this file')
d.save()

path = 'data/media.csv'
with open(path, encoding='utf-8', newline='') as fh:
    rd = csv.DictReader(fh); cols = rd.fieldnames; rows = list(rd)
n = 0
for r in rows:
    if r['commons_file'] in RENAMES and not any(x['commons_file'] == RENAMES[r['commons_file']] for x in rows):
        r['commons_file'] = RENAMES[r['commons_file']]; n += 1
rows.sort(key=lambda r: r['commons_file'])
with open(path, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(f'S135a: 2 flag file names updated; {n} media.csv rows renamed')
