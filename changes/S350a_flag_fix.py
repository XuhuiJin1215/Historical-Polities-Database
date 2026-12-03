"""S350a — flag fix after S350 (validate.py V38, 2026-12-01). "Flag of Bolivia (1825-1826).svg" is now a Commons redirect to "Civil flag of
Bolivia (1825-1826).svg", a CC BY 3.0 file whose page names no author, so attribution cannot be recorded. The P00989 flag row of 1825 points
instead at "State flag of Bolivia (1825-1826).svg" (author Huhsunqu, own work, CC BY-SA 2.5; "Flag of the Bolivian Republic between 1825 and
1826"), the state flag with the five ovals that the row's note describes, and the media row of the old name is dropped (fetch_media.py reads the
new file). As S235a. Run from the repo root:  python changes/S350a_flag_fix.py"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S350a')
OLD, NEW = 'Flag of Bolivia (1825-1826).svg', 'State flag of Bolivia (1825-1826).svg'
SRC = 'enwiki;enwiki_bolivia_g17b5;worldstatesmen_bolivia_g17b5'
d.set_flag('P00989', 1825, commons_file=NEW, source=SRC,
           note_en='The state flag of the Republic of Bolívar, green, red and green with five ovals, adopted 17 August 1825 (WorldStatesmen "17 Aug 1825 - 25 Jul '
                   '1826 State Flag"; enwiki "Flag of Bolivia"); Commons file by Huhsunqu (S350a: the civil-flag file has no recorded author)',
           note_zh='玻利瓦尔共和国国家旗，绿红绿饰五椭圆，1825年8月17日采用（WorldStatesmen“1825年8月17日—1826年7月25日国家旗”；英文维基“Flag of Bolivia”）；'
                   '维基共享资源文件作者Huhsunqu（S350a：民用旗文件未载作者）',
           reason='the old file is a Commons redirect to a CC BY 3.0 file without an author (V38); the state flag of 1825–1826 has full attribution')
p = 'data/media.csv'
rows = list(csv.DictReader(open(p, encoding='utf-8', newline='')))
cols = list(rows[0].keys())
keep = [r for r in rows if r['commons_file'] != OLD]
assert len(keep) == len(rows) - 1, 'old media row not found (already applied?)'
assert not any(f['commons_file'] == OLD for f in d.t['flags']), 'old file still used'
with open(p, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(keep)
d._note('delete_row', OLD, 'media: metadata row of the old file name dropped (a Commons redirect without an author; the new file is fetched by '
        'fetch_media.py)', 'enwiki')
d.save()
