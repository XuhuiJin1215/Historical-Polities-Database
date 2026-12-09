"""S449a: fix reported by fetch_media.py after S449 (S449 report D5 a).

"Flag of Oman.svg" is under the Omani government licence OGL-om 1.0, which is not one of the free licences of
standards §7c (V38). The 1995– row takes "Flag of Oman (2-1).svg" (public domain; the same design in the 1:2
ratio of the 1995 directive). The unused media.csv row of the old file is removed (media.csv is written by
fetch_media.py and not logged; schema §2.19). Run from repo/, then python scripts/fetch_media.py again.
"""
import csv, sys
sys.path.insert(0, 'scripts')
import edit_ops

d = edit_ops.Data('.', session='S449a')
d.set_flag('P01015', 1995, source='fotw_oman;enwiki_flag_oman', reason='Flag of Oman.svg is not under a free licence (OGL-om 1.0)',
           commons_file='Flag of Oman (2-1).svg')
d.save()

with open('data/media.csv', encoding='utf-8', newline='') as fh:
    rd = csv.DictReader(fh); cols = rd.fieldnames; rows = [r for r in rd if r['commons_file'] != 'Flag of Oman.svg']
with open('data/media.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(f'  wrote data/media.csv ({len(rows)} rows; the row of Flag of Oman.svg removed)')
