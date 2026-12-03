"""S94a — after Xuhui's fetch_wikidata.py run for S94 (32 stored, 8 to check). APPLIED 2026-11-09.

All 14 polity QIDs were stored. To check: eight places had no usable item (six not found, two disambiguation pages), so their points
are entered by hand from the modern place named in the place row (the S87c/S93a practice), with coordinates from that place's enwiki
infobox. Ledu's modern place is corrected from Haidong to Ledu District. The places whose point came from a modern place (`approx`, or
an item without coordinates) get bilingual notes saying so, as in S87b/S89a/S93a. The eight requests are closed as `manual`.

Run from the repo root:  python changes/S94a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S94')
MANUAL = 'fetch run: no usable item; point entered by hand (enwiki infobox of the modern place)'
for pid_, lat, lon, en, zh, extra in [
        ('place.huangzhong', '36.5', '101.517', 'The Huang valley west of the Yellow River; location approximate; the point is that of Huangzhong District, Xining (approximate).', '湟水流域；地望大致；坐标取今西宁湟中区（近似）。', {}),
        ('place.dujian', '36.567', '104.683', 'Location approximate; the point is that of Jingyuan County (approximate).', '地望大致；坐标取今靖远县（近似）。', {}),
        ('place.tanjiao', '35.605', '103.242', 'Location approximate, in the Linxia area; the point is that of Linxia City (approximate).', '地望大致，在今临夏一带；坐标取今临夏市（近似）。', {}),
        ('place.fuhan', '35.605', '103.242', 'Western Qin\'s main capital (412–429), at modern Linxia City; the point is that of Linxia City (approximate).', '西秦主要都城（412—429年），在今临夏市；坐标取今临夏市（近似）。', {}),
        ('place.dinglian', '35.605', '103.242', 'Location approximate, in the Linxia area; the point is that of Linxia City (approximate).', '地望大致，在今临夏一带；坐标取今临夏市（近似）。', {}),
        ('place.lianchuan', '36.32', '102.831', 'Location approximate; the point is that of Minhe County (approximate).', '地望大致；坐标取今民和县（近似）。', {}),
        ('place.huatai', '35.564', '114.506', 'Not Anyang: Huatai lies in Hua County, Henan; the point is that of Hua County (approximate).', '滑台在今河南滑县；坐标取今滑县（近似）。', {}),
        ('place.ledu', '36.517', '102.417', 'Southern Liang seat, at modern Ledu District, Haidong; the point is that of Ledu District (approximate).', '南凉所都，在今海东乐都区；坐标取今乐都区（近似）。', {'modern_en': 'Ledu District', 'modern_zh': '乐都区'})]:
    d.set_term('places', pid_, lat=lat, lon=lon, note_en=en, note_zh=zh, source='enwiki', reason=MANUAL, **extra)

APPROX = 'point of a modern place (fetch status approx, or an item without coordinates)'
for pid_, en, zh in [
        ('place.nanan_longxi', 'Seat of Nan\'an commandery in eastern Gansu; location approximate; the point is that of Longxi County (approximate).', '南安郡治，在陇东；地望大致；坐标取今陇西县（近似）。'),
        ('place.hukong', 'Location approximate; the point is that of Xunyi County (approximate).', '地望大致；坐标取今旬邑县（近似）。'),
        ('place.yongshi', 'Location approximate; the point is that of Yuzhong County (approximate).', '地望大致；坐标取今榆中县（近似）。'),
        ('place.jincheng_lanzhou', 'Seat of Jincheng commandery (at or near modern Lanzhou); the point is that of Lanzhou (approximate).', '金城郡治（今兰州一带）；坐标取今兰州（近似）。'),
        ('place.xicheng_baiyin', 'Location approximate; the point is that of Baiyin (approximate).', '地望大致；坐标取今白银（近似）。'),
        ('place.licheng_chouchi', 'Yang Ding\'s seat, 120 li from Chouchi (Song shu ch. 98); location approximate; the point is that of Xihe County (approximate).', '杨定所治，去仇池百二十里（《宋书》卷九十八）；地望大致；坐标取今西和县（近似）。'),
        ('place.pingcheng', 'Northern Wei capital 398–494, under modern Datong; the point is that of Datong (approximate).', '北魏都城（398—494年），在今大同城下；坐标取今大同（近似）。'),
        ('place.xiping_xining', 'Seat of Xiping commandery (modern Xining); the point is that of Xining (approximate).', '西平郡治（今西宁）；坐标取今西宁（近似）。'),
        ('place.dunhuang', 'Seat of Dunhuang commandery; the point is that of modern Dunhuang (approximate).', '敦煌郡治；坐标取今敦煌（近似）。'),
        ('place.jiankang_hexi', 'Jiankang commandery in the Hexi corridor, not Jiankang (Nanjing); the point is that of Gaotai County (approximate).', '河西之建康郡，非建康（南京）；坐标取今高台县（近似）。'),
        ('place.zhangye', 'Seat of Zhangye commandery; the point is that of modern Zhangye (approximate).', '张掖郡治；坐标取今张掖（近似）。'),
        ('place.pingliang', 'The point is that of modern Pingliang (approximate).', '坐标取今平凉（近似）。'),
        ('place.zhangzi', 'Western Yan capital; the point is that of Zhangzi County (approximate).', '西燕都城；坐标取今长子县（近似）。'),
        ('place.zhongshan', 'Later Yan capital, at modern Dingzhou; the point is that of Dingzhou (approximate).', '后燕都城，在今定州；坐标取今定州（近似）。'),
        ('place.guanggu', 'Southern Yan capital, near modern Qingzhou; the point is that of Qingzhou (approximate).', '南燕都城，在今青州附近；坐标取今青州（近似）。'),
        ('place.jiuquan', 'The point is that of modern Jiuquan (approximate).', '坐标取今酒泉（近似）。'),
        ('place.mumongcheng', 'The Rouran court; location uncertain, in central Mongolia; the point is that of Kharkhorin (approximate).', '柔然王庭；地望未确定，在今蒙古国中部；坐标取今哈拉和林（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
MAN = {'place.huangzhong', 'place.dujian', 'place.tanjiao', 'place.fuhan', 'place.dinglian', 'place.lianchuan', 'place.huatai', 'place.ledu'}
for r in rows:
    if r['table'] == 'places' and r['session'] == 'S94' and r['id'] in MAN and r['status'] in ('not_found', 'disambiguation'):
        r['status'], r['note'] = 'manual', 'S94a: no usable item; point entered by hand (see the place note)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
