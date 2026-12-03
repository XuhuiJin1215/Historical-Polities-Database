"""S235a — flag fetch fixes after S235 and standards v1.55 (§7c D5: the Commons {{Attribution}} licence counts as CC BY; Xuhui, 2026-11-19).
Points the Saxon flag of 1815 at its new Commons name and drops the media row of the old name (fetch_media.py re-reads the new file and,
with the amended licence classes, the four Prussian state flags). Run from the repo root:  python changes/S235a_flag_fixes.py"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S235a')
OLD, NEW = 'Flagge Königreich Sachsen (1815-1918).svg', 'Flagge Königreich Sachsen.svg'
d.set_flag('P00659', 1815, commons_file=NEW, source='enwiki', reason='renamed on Commons (fetch_media.py, 2026-11-19)')
p = 'data/media.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
cols = list(rows[0].keys())
keep = [r for r in rows if r['commons_file'] != OLD]
assert len(keep) == len(rows) - 1, 'old media row not found (already applied?)'
with open(p, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(keep)
d._note('delete_row', OLD, 'media: metadata row of the old file name dropped (renamed on Commons; the new name is fetched by fetch_media.py)', 'enwiki')
d.save()
