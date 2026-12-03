"""S93a — after Xuhui's fetch_wikidata.py run for S93 (35 stored, 2 to check). APPLIED 2026-11-09.

All 12 polity QIDs were stored. Those of Wei, Shu Han, Eastern Wu, Han-Zhao, Cheng-Han, Later Zhao, Former Yan, Former Liang and Tuyuhun
are the same items as the Cliopatria crosswalk's. To check: Liting had no item, so its point is entered by hand (Lucheng District, the S87c
practice); Chengdu already had a point, which is kept (the request is closed). The places whose point came from a modern town (`approx`) get
bilingual notes saying so, as in S87b/S89a. Both requests are closed as `manual`.

Run from the repo root:  python changes/S93a_wikidata_fix.py   then  python scripts/validate.py
"""
import csv, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S93')
d.set_term('places', 'place.liting', lat='36.334', lon='113.229', source='enwiki', reason='fetch run: no item; point entered by hand',
           note_en='Liu Yuan\'s seat 305–308; the site is not securely located; the point is that of Lucheng District, Changzhi (approximate).',
           note_zh='刘渊305—308年所居；地望未确定；坐标取今长治潞城区（近似）。')
APPROX = 'point of a modern place (fetch status approx)'
for pid_, en, zh in [
        ('place.wuchang_ezhou', 'Sun Quan\'s Wuchang, at modern Ezhou (not the Wuchang district of Wuhan); the point is that of Ezhou (approximate).', '孙权之武昌，在今鄂州（非武汉之武昌区）；坐标取今鄂州（近似）。'),
        ('place.zuoguo', 'Liu Yuan\'s first seat (304), near modern Lishi; the point is that of Lishi District (approximate).', '刘渊初起之所（304年），在今离石附近；坐标取今离石区（近似）。'),
        ('place.puzi', 'Han-Zhao seat 308–309, near modern Xi County; the point is that of Xi County (approximate).', '汉赵308—309年所都，在今隰县附近；坐标取今隰县（近似）。'),
        ('place.shanggui', 'Last stand of Han-Zhao (329), near modern Tianshui; the point is that of Tianshui (approximate).', '汉赵最后据点（329年），在今天水附近；坐标取今天水（近似）。'),
        ('place.jicheng_yan', 'Dajicheng, the Murong seat before Longcheng (not Ji, Beijing), near modern Yi County; the point is that of Yi County (approximate).', '大棘城，龙城以前慕容氏之所（非蓟城），在今义县附近；坐标取今义县（近似）。'),
        ('place.dongmugen', 'Dai seat 324–327; location approximate; the point is that of Xinghe County (approximate).', '代国324—327年所居；地望大致；坐标取今兴和县（近似）。'),
        ('place.daning_dai', 'Dai seat 327–337; location approximate; the point is that of Zhangjiakou (approximate).', '代国327—337年所居；地望大致；坐标取今张家口（近似）。'),
        ('place.fanji', 'Dai seat 338–340; location approximate; the point is that of Hunyuan County (approximate).', '代国338—340年所居；地望大致；坐标取今浑源县（近似）。'),
        ('place.otsu', 'Tenji\'s Ōmi Ōtsu Palace (667–672); the point is that of Ōtsu city (approximate).', '天智天皇近江大津宫（667—672年）；坐标取今大津市（近似）。'),
        ('place.jianye', 'Wu\'s capital, under modern Nanjing (later Jiankang); the point is that of Nanjing (approximate).', '吴都，在今南京城下（后称建康）；坐标取今南京（近似）。'),
        ('place.guzang', 'The Former Liang capital, under modern Wuwei; the point is that of Wuwei (approximate).', '前凉都城，在今武威城下；坐标取今武威（近似）。'),
        ('place.shengle', 'The Tuoba capital near modern Horinger (Shengle old city); the point is that of Horinger County (approximate).', '拓跋都城，在今和林格尔（盛乐古城）；坐标取今和林格尔县（近似）。'),
        ('place.chouchi', 'The Chouchi mountain stronghold in Xihe County; the point is that of Xihe County (approximate).', '仇池山据点，在今西和县；坐标取今西和县（近似）。'),
        ('place.longcheng', 'The Former Yan capital under modern Chaoyang; the point is that of Chaoyang, Liaoning (approximate).', '前燕都城，在今朝阳城下；坐标取今辽宁朝阳（近似）。'),
        ('place.asuka', 'The Asuka palaces in the Asuka valley; the point is that of Asuka village (approximate).', '飞鸟诸宫在飞鸟川谷地；坐标取今明日香村（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)
d.save()

path = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
with open(path, encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f))
for r in rows:
    if r['table'] == 'places' and r['session'] == 'S93' and r['id'] == 'place.liting' and r['status'] == 'not_found':
        r['status'], r['note'] = 'manual', 'S93a: no item; point entered by hand (see the place note)'
    if r['table'] == 'places' and r['session'] == 'S93' and r['id'] == 'place.chengdu' and r['status'] == 'conflict':
        r['status'], r['note'] = 'manual', 'S93a: existing point kept (central Chengdu; the Han–Shu city lies under it)'
with open(path, 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=['table', 'id', 'enwiki', 'session', 'status', 'note'], lineterminator='\n')
    w.writeheader(); w.writerows(rows)
