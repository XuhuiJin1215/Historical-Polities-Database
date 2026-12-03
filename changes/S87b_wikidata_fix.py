"""S87b — after Xuhui's second fetch_wikidata.py run (6 stored, 8 to check). APPLIED 2026-11-08.

Eight early capitals have no Wikidata item under any title tried, and two items (Xiquanqiu, the Qian–Wei confluence) have no
coordinates. Most of these sites are not precisely located, so the map point is taken from the modern place that stands in
for them, with a note saying the point is approximate. fetch_wikidata.py gains '~' fallbacks (S87b): coordinates only, the
modern place's item is not stored. A few more Chinese Wikipedia titles are tried first.

Run from the repo root:  python changes/S87b_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S87')

# id: (request value, note_en, note_zh)
PLACES = {
    'place.yingqiu': ('zh:营丘城 || ~Linzi District',
                      'Usually placed at Linzi (Changle in Weifang is also proposed); the point is that of modern Linzi District (approximate).',
                      '多定于临淄（亦有潍坊昌乐之说）；坐标取今临淄区（近似）。'),
    'place.jiang_jin': ('~Yicheng County, Shanxi',
                        'Site not securely located (Yicheng–Quwo area); the point is that of modern Yicheng County (approximate).',
                        '遗址未能确定（翼城—曲沃一带）；坐标取今翼城县（近似）。'),
    'place.tang': ('zh:天马—曲村遗址 || zh:曲村-天马遗址 || zh:天马-曲村遗址 || ~Yicheng County, Shanxi',
                   'Usually identified with the Tianma–Qucun site (Yicheng and Quwo); the identification is debated. Without a point for '
                   'the site, that of modern Yicheng County is used (approximate).',
                   '多比定为天马—曲村遗址（翼城、曲沃）；比定尚有争议。遗址无坐标时取今翼城县（近似）。'),
    'place.chen_huaiyang': ('~Huaiyang District',
                            'The city of Chen lies under modern Huaiyang; the point is that of Huaiyang District (approximate).',
                            '陈城在今淮阳城下；坐标取今淮阳区（近似）。'),
    'place.pingyang_qin': ('~Chencang District',
                           'Near Taigongmiao (Yangping, Chencang District, Baoji); the point is that of Chencang District (approximate).',
                           '在今宝鸡陈仓区阳平镇太公庙一带；坐标取陈仓区（近似）。'),
    'place.qianwei': ('~Chencang District',
                      'At the confluence of the Qian and Wei rivers near Baoji; the point is that of Chencang District (approximate).',
                      '在宝鸡附近汧水、渭水交汇处；坐标取陈仓区（近似）。'),
    'place.qinyi': ('zh:秦亭遗址 || ~Zhangjiachuan Hui Autonomous County',
                    'Placed in Zhangjiachuan (Qingshui is also proposed); the point is that of modern Zhangjiachuan County (approximate).',
                    '定于张家川（亦有清水之说）；坐标取今张家川县（近似）。'),
    'place.xiquanqiu': ('~Li County, Gansu',
                        'In Li County (Dabuzishan–Xishan area); the point is that of modern Li County (approximate).',
                        '在今礼县（大堡子山—西山一带）；坐标取今礼县（近似）。'),
    'place.luoyi': ('zh:东周王城 || zh:成周城 || ~Luoyang',
                    'Under modern Luoyang (Wangcheng and Chengzhou); the point is that of Luoyang (approximate).',
                    '在今洛阳（王城与成周）；坐标取洛阳（近似）。'),
    'place.xianyang': ('zh:秦咸阳城遗址 || zh:咸阳城 || ~Xianyang',
                       'The Qin city lies east of modern Xianyang (Yaodian); without a point for the site, that of Xianyang is used (approximate).',
                       '秦咸阳城在今咸阳市东（窑店一带）；遗址无坐标时取咸阳市（近似）。'),
}
for pid, (_, en, zh) in PLACES.items():
    d.set_term('places', pid, note_en=en, note_zh=zh, source='zhwiki', reason='site not located on Wikidata; approximate point to come from the modern place')
d.set_term('places', 'place.pengcheng', note_en='Pengcheng is the old name of Xuzhou; the item and point are those of the city.',
           note_zh='彭城为徐州旧称；条目与坐标取徐州市。', source='zhwiki', reason='matched to Xuzhou (Q57719)')
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
seen = set()
for r in rows:
    if r['table'] == 'places' and r['id'] in PLACES and r['session'] == 'S87' and r['status'] == 'not_found':
        r['enwiki'], r['status'], r['note'] = PLACES[r['id']][0], '', 'S87b: more zhwiki titles, then the modern place (coordinates only)'
        seen.add(r['id'])
for pid in PLACES:          # Xiquanqiu and Qianwei have an item but no point: a second, coordinates-only request
    if pid not in seen:
        rows.append({'table': 'places', 'id': pid, 'enwiki': PLACES[pid][0], 'session': 'S87b', 'status': '',
                     'note': 'S87b: item stored, coordinates from the modern place'})
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
