"""S87a — fixes after Xuhui's first fetch_wikidata.py run for S87 (18 stored, 12 to check). APPLIED 2026-11-08.

1. vocab/places.csv: three matches were the wrong item, and one item has no coordinates.
   - place.yong: Q1199067 is Yongcheng in Henan, not Qin's Yong at Fengxiang (Shaanxi): QID and coordinates cleared, re-requested.
   - place.chen_huaiyang: Q1069690 is the state of Chen, not its capital: QID cleared, re-requested.
   - place.danyang_chu: Q5221425 is Danyang in Jiangsu. Chu's early capital Danyang is disputed (Xichuan in Henan is the usual
     candidate, with Zigui and Dangtu also proposed), so no item and no point are recorded; the dispute goes in the note.
   - place.zhenxun: Q6415370 has no coordinates; the Erlitou site (Yanshi, Luoyang) is entered by hand, the usual identification.
2. ../notes/fetch/wikidata-requests.csv: the 12 open requests (and Yong, Chen) are reset with Chinese Wikipedia titles
   ('zh:…', fallbacks after ' || '), which fetch_wikidata.py accepts from S87a.

Run from the repo root:  python changes/S87a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S87')

d.set_term('places', 'place.yong', lat='', lon='', wikidata='', source='zhwiki',
           reason='Q1199067 is Yongcheng in Henan, not the Qin capital at Fengxiang')
d.set_term('places', 'place.chen_huaiyang', wikidata='', source='zhwiki',
           reason='Q1069690 is the state of Chen, not the city')
d.set_term('places', 'place.danyang_chu', lat='', lon='', wikidata='', source='zhwiki',
           note_en='Location disputed: usually placed near Xichuan (Henan); Zigui (Hubei) and Dangtu (Anhui) are also proposed. '
                   'Not the modern Danyang in Jiangsu.',
           note_zh='地望有争议：多数学者定于河南淅川一带，亦有湖北秭归、安徽当涂等说；非今江苏丹阳。',
           reason='Q5221425 is Danyang in Jiangsu; the Chu site is disputed, so no item or point')
d.set_term('places', 'place.zhenxun', lat='34.69', lon='112.69', source='enwiki',
           note_en='Coordinates of the Erlitou site (Yanshi), the usual identification; the identification is debated.',
           note_zh='坐标取二里头遗址（偃师），为通常之比定；比定尚有争议。',
           reason='no coordinates on Wikidata; Erlitou site entered by hand')
d.save()

TITLES = {
    'place.yingqiu': 'zh:营丘',
    'place.jiang_jin': 'zh:故绛 || zh:绛 (晋国)',
    'place.xintian': 'zh:侯马晋国遗址 || zh:新田 (晋国)',
    'place.shouchun': 'zh:寿春 || zh:寿春城遗址 || Shou County',
    'place.xiquanqiu': 'zh:西犬丘 || zh:犬丘',
    'place.qianwei': 'zh:汧渭之会 || zh:魏家崖遗址',
    'place.pingyang_qin': 'zh:平阳 (秦国) || zh:平阳 (秦)',
    'place.qinyi': 'zh:秦亭 || zh:秦邑',
    'place.luoyi': 'zh:洛邑 || zh:成周',
    'place.tang': 'zh:曲村—天马遗址',
    'place.xianyang': 'zh:咸阳城遗址 || zh:秦咸阳城',
    'place.pengcheng': 'zh:彭城 || Xuzhou',
    'place.yong': 'zh:秦雍城遗址 || zh:雍城',
    'place.chen_huaiyang': 'zh:陈国故城 || zh:宛丘',
}
path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['table'] == 'places' and r['id'] in TITLES and r['session'] == 'S87':
        r['enwiki'], r['status'], r['note'] = TITLES[r['id']], '', 'S87a: re-requested with Chinese Wikipedia titles'
    elif r['table'] == 'places' and r['id'] == 'place.danyang_chu' and r['session'] == 'S87':
        r['status'], r['note'] = 'manual', 'S87a: wrong item (Danyang, Jiangsu); Chu site disputed, left without item or point'
    elif r['table'] == 'places' and r['id'] == 'place.zhenxun' and r['session'] == 'S87':
        r['note'] = 'S87a: coordinates entered by hand (Erlitou site)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
