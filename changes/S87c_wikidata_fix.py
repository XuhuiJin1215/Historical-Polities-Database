"""S87c — after Xuhui's third fetch_wikidata.py run (7 stored, 3 to check). APPLIED 2026-11-08.

The three places still without a point get one by hand, taken from points already in the data where possible, and the notes
of places now matched to their own site item are brought up to date. The three requests are closed as `manual`.

Run from the repo root:  python changes/S87c_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S87')
R = 'third fetch run: no item; point entered by hand'
d.set_term('places', 'place.yingqiu', lat='36.8898', lon='118.3379', source='zhwiki', reason=R,
           note_en='Usually placed at Linzi (Changle in Weifang is also proposed); the point is that of Linzi (approximate).',
           note_zh='多定于临淄（亦有潍坊昌乐之说）；坐标取临淄（近似）。')
d.set_term('places', 'place.jiang_jin', lat='35.7357', lon='111.5628', source='zhwiki', reason=R,
           note_en='Site not securely located (Yicheng–Quwo area); the point is that of the Tianma–Qucun site (approximate).',
           note_zh='遗址未能确定（翼城—曲沃一带）；坐标取天马—曲村遗址（近似）。')
d.set_term('places', 'place.chen_huaiyang', lat='33.73', lon='114.88', source='zhwiki', reason=R,
           note_en='The city of Chen lies under modern Huaiyang; the point is that of Huaiyang town (approximate).',
           note_zh='陈城在今淮阳城下；坐标取今淮阳城区（近似）。')
d.set_term('places', 'place.tang', source='zhwiki', reason='matched to the Tianma–Qucun site item',
           note_en='Usually identified with the Tianma–Qucun site (Yicheng and Quwo), whose item and point are used; the identification is debated.',
           note_zh='多比定为天马—曲村遗址（翼城、曲沃），条目与坐标取该遗址；比定尚有争议。')
d.set_term('places', 'place.luoyi', source='zhwiki', reason='matched to the Eastern Zhou royal city item',
           note_en='Under modern Luoyang (Wangcheng and Chengzhou); the item and point are those of the Eastern Zhou royal city (Wangcheng).',
           note_zh='在今洛阳（王城与成周）；条目与坐标取东周王城。')
d.set_term('places', 'place.xianyang', source='zhwiki', reason='matched to the Qin Xianyang city site item',
           note_en='The Qin city lies east of modern Xianyang (Yaodian); the item and point are those of the site.',
           note_zh='秦咸阳城在今咸阳市东（窑店一带）；条目与坐标取该遗址。')
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['table'] == 'places' and r['id'] in ('place.yingqiu', 'place.jiang_jin', 'place.chen_huaiyang') and r['status'] == 'not_found':
        r['status'], r['note'] = 'manual', 'S87c: no item; point entered by hand (see the place note)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
