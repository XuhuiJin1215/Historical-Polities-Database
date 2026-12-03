"""S89a — after Xuhui's fetch_wikidata.py run for S89 (14 stored, 2 to check). APPLIED 2026-11-08.

The two places without a point get one by hand (the S87c practice): Taoqiu from Dingtao District (enwiki *Dingtao, Heze*),
Wanqiu from the point already used for Chen (Huaiyang, S87c). The places whose point came from a modern town (`approx`)
get bilingual notes saying so, as in S87b. The two requests are closed as `manual`.

Run from the repo root:  python changes/S89a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S89')
R = 'fetch run: no item; point entered by hand'
d.set_term('places', 'place.taoqiu', lat='35.1425', lon='115.5911', source='enwiki', reason=R,
           note_en='The Cao capital lies under or near modern Dingtao; the point is that of Dingtao District (approximate).',
           note_zh='曹都陶丘在今定陶一带；坐标取今定陶区（近似）。')
d.set_term('places', 'place.wanqiu', lat='33.73', lon='114.88', modern_en='Huaiyang', modern_zh='淮阳', source='zhwiki', reason=R,
           note_en='The Chen capital lies under modern Huaiyang (the same city as place.chen_huaiyang); the point is that of Huaiyang town (approximate).',
           note_zh='陈都宛丘在今淮阳城下（与“陈”同城）；坐标取今淮阳城区（近似）。')
APPROX = 'point of a modern place (fetch status approx)'
for pid_, en, zh in [
        ('place.qufu', 'The Lu capital (Lu state old city) lies at modern Qufu; the point is that of Qufu (approximate).', '鲁国故城在今曲阜；坐标取今曲阜（近似）。'),
        ('place.diqiu', 'The Wey capital lay near modern Puyang; the point is that of Puyang (approximate).', '卫都帝丘在今濮阳附近；坐标取今濮阳（近似）。'),
        ('place.xincai', 'The Cai capital of 529–493 BCE lies at modern Xincai; the point is that of Xincai County (approximate).', '前529—前493年之蔡都在今新蔡；坐标取今新蔡县（近似）。'),
        ('place.xiacai', 'Zhoulai (Xiacai) lay near modern Fengtai; its Wikidata item has no point, so that of Fengtai County is used (approximate).', '州来（下蔡）在今凤台附近；其维基数据条目无坐标，取今凤台县（近似）。'),
        ('place.chuqiu_wey', 'Location disputed (Hua County or near Puyang); the point is that of Hua County (approximate).', '地望有争议（滑县或濮阳附近）；坐标取今滑县（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['table'] == 'places' and r['id'] in ('place.taoqiu', 'place.wanqiu') and r['status'] == 'not_found':
        r['status'], r['note'] = 'manual', 'S89a: no item; point entered by hand (see the place note)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
