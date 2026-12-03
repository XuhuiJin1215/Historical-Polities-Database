"""S115 — S3-G01-G4d: East Asia gap-filling 907–1500, part 4: the late-Yuan holders of territory without titles (S114 D4 a rule).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S115-G01-G4d.md. Template: changes/S114_G01_G4c.py.

The rule (S114 D4 a, decided by Xuhui): I1 as for the Tang circuits (S108 D5). A holder of a region (circuits, not a county with a militia) counts
from the year he kept his own army, administration and revenue there and the court could no longer appoint, remove or overrule him, whatever
titles he took and whether or not he shipped grain to Dadu. Tested singly (the count is far under the I6 threshold).

This script:
  1. Zhedong (Fang Guozhen) 1354/1356–1367 — add (D1 decides the start).
  2. Guangdong (He Zhen) 1363–1368 — add (D2 a) or record i1 (D2 b).
  3. Chen Youding's Fujian — record i1 (D3 a) or add 1364–1368 (D3 b).
  4. The Ispah garrison of Quanzhou — record i1 for 1357–1366 (D4 a) or add Quanzhou (Nawuna) 1362–1366 and record the garrison 1357–1362 (D4 b).
  5. Records without switch: Zhima Li's Xuzhou (i3), the Haozhou commanders (i1), Peng Da and Zhao Junyong's kingships (defer).
  6. Northern Yuan (P00663) span note: Naghachu's Liaodong treated as part of the Northern Yuan, as Basalawarmi's Yunnan (no new row).
  7. Events: the Ispah rebellion and the Ming conquest of Fujian (with Yuan), and the events of the polities added.

Switches (recommendation first):
  D1 'a' Zhedong from 1354 (Fang took Taizhou in the ninth month of 1354 and held it for good: the first circuit under his own army; offices he took
     afterwards do not move the start under the D4 rule) | 'b' from 1356 (all three circuits held and "ever stronger and beyond control" once he had
     accepted office again; enwiki "by 1356 permanently controlled").
  D2 'a' He Zhen's Guangdong 1363–1368 (Lingnan "cut off" from the court; his own registers of households, troops and grain; court officials fought him;
     tribute only of local products by sea) | 'b' i1 (a loyal Yuan official promoted by the court, who sent tribute and surrendered its seals).
  D3 'a' Chen Youding i1 (his grain reached Dadu every year, tens of thousands of shi; the Yuan provincial government kept working beside him at Fuzhou;
     "he never failed in his duty as a subject of the Yuan", Ming shi ch. 124) | 'b' Fujian (Chen Youding) 1364–1368 (all eight circuits under his army;
     "treated the prefectures as his household and the granaries as his own store"; killed officials who would not obey).
  D4 'a' the Ispah garrison i1, 1357–1366 (Yuan myriarchs drawn into the provincial factions and paid by a governor; Nawuna allied with the governor Yan
     Zhibuhua and was removed by the provincial army; Maejima 1974 doubts they sought political power) | 'b' Quanzhou (Nawuna) 1362–1366 a polity
     (he held the Quanzhou circuit with his own army and customs revenue and drove out the court's commissioners), 1357–1362 recorded i1.

Run from the repo root:  python changes/S115_G01_G4d.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S115_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S115')
W = 'enwiki;zhwiki'
Z = 'zhwiki'
EA = 'reg.east_asia'
YUAN, MING, NYUAN = 'P00603', 'P00664', 'P00663'
CHEN_HAN, WU = 'P01525', 'P01527'
MS122, MS123, MS124, MS130 = 'mingshi122_ws', 'mingshi123_ws', 'mingshi124_ws', 'mingshi130_ws'
MAEJIMA = 'maejima1974'

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
for sid, cit, url in (
        (MS124, 'Zhang Tingyu et al., Ming shi (明史), ch. 124, Biographies 12: Kökö Temür, Chen Youding, Basalawarmi (扩廓帖木儿、陈友定、把匝剌瓦尔密传), '
                'read on Chinese Wikisource', '明史/卷124'),
        (MS130, 'Zhang Tingyu et al., Ming shi (明史), ch. 130, Biographies 18: Kang Maocai, He Zhen and others (康茂才、何真等传), read on Chinese Wikisource',
                '明史/卷130')):
    d.add_source(sid, cit, 'https://zh.wikisource.org/wiki/' + url, '2026-11-10', WS_NOTE)
d.add_source(MAEJIMA, 'Maejima Shinji, "The Muslims in Ch\'üan-chou at the End of the Yüan Dynasty, Part 2", Memoirs of the Research Department of the '
             'Toyo Bunko 32 (1974), pp. 47–71', 'https://toyo-bunko.repo.nii.ac.jp/record/3349/files/memoirs32_02.pdf', '2026-11-10',
             'Open-access PDF read with the web fetch tool on 2026-11-10 (summary of chapter III, the Ispah rising 1357–1366)')

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source='zhwiki', id='title.xingsheng', en='Branch Secretariat Official', zh='行省长官', gender='n',
           note_en='Senior office (chancellor, manager of governmental affairs or assistant administrator) of a Yuan branch secretariat (xingsheng); '
                   'late-Yuan holders of regions held it as their nominal rank',
           note_zh='元代行中书省之高级官职（丞相、平章政事或左右丞）；元末据地者多以之为名义官衔')
def place(pid, en, zh, men, mzh, lat, lon, nen, nzh, req, src='enwiki;zhwiki'):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='CHN', lat=lat, lon=lon, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.qingyuan_ningbo', 'Qingyuan', '庆元', 'Ningbo', '宁波', 29.8603, 121.6245,
      'Qingyuan (Ningbo, Zhejiang), seat of Fang Guozhen\'s branch secretariat from 1356; the point is that of the modern city.',
      '庆元（浙江宁波），1356年起方国珍分省治所；坐标取今市。', 'Ningbo')
if SW['D1'] == 'a':
    place('place.taizhou_linhai', 'Taizhou (Linhai)', '台州（临海）', 'Linhai', '临海', 28.8500, 121.1167,
          'Taizhou (seat at Linhai, Zhejiang), the first circuit Fang Guozhen held (1354); the point is that of Linhai.',
          '台州（路治临海，浙江），方国珍最先据有之路（1354年）；坐标取临海。', 'Linhai')
if SW['D2'] == 'a':
    place('place.guangzhou', 'Guangzhou', '广州', 'Guangzhou', '广州', 23.1300, 113.2600,
          'Guangzhou, seat of the Yuan Guangdong circuit and of He Zhen (1363–1365, 1366–1368); the point is that of the modern city.',
          '广州，元广东道治所，何真驻地（1363—1365、1366—1368年）；坐标取今市。', 'Guangzhou')
    place('place.huizhou_guangdong', 'Huizhou', '惠州', 'Huizhou', '惠州', 23.1120, 114.4160,
          'Huizhou (Guangdong), He Zhen\'s base from about 1354 and his seat while Guangzhou was lost (1365–1366); the point is that of the modern city.',
          '惠州（广东），约1354年起为何真根据地，1365—1366年失广州时之驻地；坐标取今市。', 'Huizhou')
if SW['D3'] == 'b':
    place('place.yanping', 'Yanping', '延平', 'Nanping', '南平', 26.6418, 118.1774,
          'Yanping (Nanping, Fujian), seat of Chen Youding\'s branch secretariat (1364–1368); the point is that of the modern city.',
          '延平（福建南平），陈友定分省治所（1364—1368年）；坐标取今市。', 'Nanping')

# ------------------------------------------------------------------ helpers (as S114)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': 'CHN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.xingsheng', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, psrc='enwiki', acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method='estimate', area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=asrc)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def G(g, en, zh):
    return (g, en, zh)
B_ = lambda en, zh: G('B', en, zh)
C_ = lambda en, zh: G('C', en, zh)
D_ = lambda en, zh: G('D', en, zh)
def rate(pid, grades):
    phs = ids(pid)
    assert len(phs) == len(grades), (phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
def regional(pid, s, e, src, gov_en, gov_zh, ideo_en, ideo_zh, rel_en='State rites of the Yuan order; no cult of its own recorded',
             rel_zh='沿元之祀典；无自有祀典可考'):
    """Attributes of a late-Yuan regional regime, after the Tang circuit pattern (S109, S112: absolute rule by an army-backed holder)."""
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki', nen='Written administration in Literary Chinese', nzh='以文言文书面行政')
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', src='enwiki', nen='Spoken language of the administration', nzh='官府口语')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, cert='probable', src=src, nen=rel_en, nzh=rel_zh)
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src=src, nen=ideo_en, nzh=ideo_zh)
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src, nen=gov_en, nzh=gov_zh)
def TIER(y, src_en, src_zh):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src_en}).', f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（{src_zh}）。')
D4_EN = ('I1 under the S114 D4 rule (as the Tang circuits, S108 D5): a holder of a region counts from the year he kept his own army, administration and '
         'revenue there and the court could no longer appoint, remove or overrule him, whatever titles he took. ')
D4_ZH = 'I1依S114 D4规则（同唐藩镇，S108 D5）：据有一地区者，自其于该地自有军队、行政与财赋、朝廷不能再任免或节制之年起计，不论其所受官号。'
DENS_N = 'Population estimate: no count survives for the regime; an order of magnitude from the Yuan registers of 1290 for its circuits, less the losses of the wars (D11).'
DENS_Z = '人口估计：本政权无户口可考；据其所据诸路1290年之元代户籍，扣除战乱损耗，估其数量级（D11）。'
TECH_C = C_('The standard technology of its region and time.', '其时其地通行之技术。')
NOCULT = D_('No cultural work of its own in the record.', '史无本朝之文化建树。')
RT = 'E00584'   # Red Turban Rebellion (1351–1368)

# ================================================================== 1. Zhedong (Fang Guozhen), 1354/1356–1367
SRC_F = W + ';' + MS123
START_F = '1354' if SW['D1'] == 'a' else '1356'
TF = TIER(1348, 'the Yuan court records used by the Yuan shi; Liu Ji\'s memorials against pardoning him', '《元史》所据元廷记录；刘基反对招抚之议')
f_start_en = ('From the capture of Taizhou (ninth month of 1354; S115 D1 a): having risen at sea in 1348, raided the grain fleets and taken Huangyan (1352), '
              'he took the Taizhou circuit and held it for good, then Wenzhou and Qingyuan (1355–1356). ') if SW['D1'] == 'a' else (
              'From 1356 (S115 D1 b), when he held all three circuits — Qingyuan, Taizhou and Wenzhou — after accepting office again as myriarch of the '
              'sea transport; enwiki: "by 1356, Fang permanently controlled three coastal prefectures". Nominal start: 1354 (Taizhou taken and held). ')
f_start_zh = ('自取台州（1354年九月；S115 D1 a）起：1348年入海起事，劫漕船，1352年取黄岩；1354年陷台州路并长据之，1355—1356年复取温州、庆元。') if SW['D1'] == 'a' else (
              '自1356年起（S115 D1 b）：复受海道漕运万户之职后，尽有庆元、台州、温州三路；英文维基：“至1356年，方氏长据浙东沿海三府”。名义起始：1354年（取台州并据之）。')
FANG = newp('zhedong', fields={'name_en': 'Zhedong', 'name_zh': '浙东', 'qualifier_en': 'Fang Guozhen', 'qualifier_zh': '方国珍',
                               'founder_en': 'Fang Guozhen', 'founder_zh': '方国珍'},
    spans=[{'start': START_F, 'end': '1367', 'start_precision': 'exact', 'certainty': 'probable', 'source': SRC_F,
            'note_en': f_start_en +
                       'The Ming shi (ch. 123) files him with the rebel states: "having received office, he held the lands of Qingyuan, Wenzhou and Taizhou, '
                       'ever stronger and beyond control"; the Yuan, having lost the Huai and the Yangtze, "used his ships for the sea transport and bound him '
                       'with offices and titles, but could do nothing against him". The Yuan made him Manager of Governmental Affairs of Jiangzhe, then its Left '
                       'Chancellor and Duke of Qu "with a branch secretariat at Qingyuan" (1359 onwards), and from 1357 his fleet carried Zhang Shicheng\'s grain '
                       'to Dadu, some 110,000 shi a year until 1363; Zhu Yuanzhang\'s offer of office (1359) he took in name only ("he nominally offered the three '
                       'commanderies but secretly held to both sides"). His brothers and nephews governed the circuits (enwiki, after Mote); he founded schools '
                       'and waterworks (zhwiki). Ends 1367: Zhu Liangzu took Taizhou and Wenzhou, Tang He took Qingyuan (ninth to eleventh month), and Fang, '
                       'who had fled to the islands, surrendered in the twelfth month (early 1368 by the Western calendar). ' + D4_EN + TF[0],
            'note_zh': f_start_zh +
                       '《明史》（卷一百二十三）列之于群雄：“國珍既授官，據有慶元、溫、台之地，益強不可制”；元既失江、淮，“資國珍舟以通海運，重以官爵羈縻之，而無以難也”。'
                       '元授以江浙行省平章政事，进左丞相、衢国公，“分省慶元”（1359年以后）；1357年起其舟师为元漕张士诚粟至大都，岁十余万石，至1363年止；'
                       '1359年朱元璋授以官，亦但受其名（“名獻三郡，實陰持兩端”）。其兄弟子侄分守诸路（英文维基，据牟复礼）；兴儒学、修水利（中文维基）。'
                       '1367年而止：朱亮祖取台州、温州，汤和取庆元（九月至十一月），方国珍遁入海岛，十二月出降（公历已入1368年初）。' + D4_ZH + TF[1]}],
    phases=[P(START_F, 1367, 'Rule of Fang Guozhen', '方国珍时期',
              'From the holding of ' + ('Taizhou (1354)' if SW['D1'] == 'a' else 'the three circuits (1356)') + ': the coast of eastern Zhejiang under Fang '
              'Guozhen and his kin, nominally a Yuan branch secretariat and carrier of its grain, until the Ming conquest (1367).',
              '自据' + ('台州（1354年）' if SW['D1'] == 'a' else '三路（1356年）') + '起：方国珍及其宗族据浙东沿海，名为元之分省、为元海运漕粮，至明军平浙东（1367年）。')],
    src=SRC_F, reason='Zhedong (Fang Guozhen) ' + START_F + '–1367, a late-Yuan holder of territory passing I1 (S114 D4 a; S115 D1 ' + SW['D1'] + ')')
add(FANG, 'Fang Guozhen', '方国珍', int(START_F), 1367, alt_en='Fang Guzhen', alt_zh='方谷珍', src=SRC_F,
    nen='Rose at sea in 1348; Yuan offices: myriarch of the sea transport (1356), assistant administrator, Manager of Governmental Affairs and Left '
        'Chancellor of Jiangzhe, Duke of Qu; surrendered to Zhu Yuanzhang (twelfth month of 1367); died at Nanjing 1374',
    nzh='1348年入海起事；元授海道漕运万户（1356年）、参知政事、江浙行省平章政事、左丞相、衢国公；1367年十二月降朱元璋；1374年卒于南京')
regional(FANG, int(START_F), 1367, SRC_F, 'A coastal regime held by Fang Guozhen\'s army and fleet, its circuits governed by his kin under Yuan titles',
         '方国珍以其军队、舟师据守之沿海政权，诸路由其宗族以元官号分守',
         'Literati in his service (Liu Renben, Qiu Nan, Zhan Ding); schools founded (zhwiki)', '幕中多文士（刘仁本、丘楠、詹鼎）；兴建儒学（中文维基）')
if SW['D1'] == 'a':
    attr(FANG, 'capital', 'place.taizhou_linhai', 'seat', 1354, 1356, primary='false', cert='probable', src=Z,
         nen='Taizhou, his first circuit, before the move to Qingyuan', nzh='台州，其最先据有之路，迁庆元前')
attr(FANG, 'capital', 'place.qingyuan_ningbo', 'seat', 1356, 1367, src=SRC_F, nen='Qingyuan, seat of his branch secretariat from 1356', nzh='庆元，1356年起为其分省治所')
d.add_relation(FANG, YUAN, 'split_from', start=int(START_F), certainty='probable', source=MS123, note_en='Fang Guozhen\'s rising on the Zhejiang coast',
               note_zh='方国珍浙东海上起事')
d.add_relation(FANG, YUAN, 'vassal_of', start=int(START_F), end=1367, certainty='certain', source=MS123,
               note_en='Nominal: Yuan offices and the sea transport of grain, without the court\'s control ("bound him with offices but could do nothing")',
               note_zh='名义：受元官号、为元海运，朝廷不能制（“重以官爵羈縻之，而無以難也”）')
d.add_relation(FANG, MING, 'vassal_of', start=1359, end=1367, certainty='certain', source=MS123,
               note_en='Nominal: he offered Zhu Yuanzhang the three commanderies and took his seal of office, but "secretly held to both sides"',
               note_zh='名义：献三郡、受朱元璋平章印诰，然“實陰持兩端”')
d.add_relation(FANG, MING, 'merged_into', start=1367, certainty='certain', source=MS123, note_en='Surrendered to Tang He; his officials moved to Chuzhou',
               note_zh='降于汤和；其官属徙滁州')
ev('Fang Guozhen\'s capture of Taizhou', '方国珍陷台州', 'evt.siege', 1354, 1354,
   ([(FANG, 'party', 'start')] if SW['D1'] == 'a' else []) + [(YUAN, 'affected')],
   'Fang Guozhen took the Taizhou circuit (ninth month of 1354) and held it to the end; the Ming shi puts it before his acceptance of the sea-transport office.',
   '方国珍陷台州路（1354年九月），终其世据之；《明史》系于其受海道漕运万户之前。', src=SRC_F)
ev('Battle of Kunshan', '昆山之战', 'evt.battle', 1356, 1356, [(FANG, 'party'), (WU, 'affected')],
   'Sent by the Yuan against Zhang Shicheng, Fang Guozhen\'s fleet won seven battles in seven at Kunshan, until Zhang too submitted to the Yuan (1357).',
   '方国珍奉元命击张士诚，战于昆山，七战七捷，至张士诚亦降元（1357年）乃罢兵。', src=SRC_F)
ev('Ming conquest of Zhedong', '明平浙东', 'evt.invasion', 1367, 1367, [(FANG, 'affected', 'end'), (MING, 'party')],
   'Zhu Liangzu took Taizhou and Wenzhou and Tang He Qingyuan; Fang Guozhen fled to sea, was beaten off Panyu islet and surrendered (twelfth month of 1367).',
   '朱亮祖取台州、温州，汤和取庆元；方国珍遁入海，败于盘屿，十二月出降。', src=SRC_F)
M(ids(FANG)[0], 32, 1360, 'enwiki;zhwiki;' + MS123, 2.5, 1360,
  'Estimate at 1360: the three circuits of Qingyuan, Taizhou and Wenzhou with the Zhoushan islands (about 32 thousand km² from the modern prefectures of '
  'Ningbo, Taizhou and Wenzhou; no Cliopatria polygon). Population: the 1393 Ming register of the three prefectures, about 2.5 million (enwiki, after '
  'Mote), taken for the 1360s as the area suffered little war. No existing measure changes: Ming\'s 1356–1368 phase is measured at 1367 as an estimate '
  'of the Yangtze provinces, and the three circuits (about 3%) would not move its grade.',
  '1360年之估计：庆元、台州、温州三路及舟山诸岛（据今宁波、台州、温州三市，约3.2万平方公里；Cliopatria无多边形）。人口：明1393年三府户籍约250万（英文维基，据牟复礼），'
  '其地少经兵燹，用于1360年代。既有测量不变：明1356—1368年阶段以1367年长江诸省估计，三路（约3%）不改其等级。')
rate(FANG, [dict(
    econ=C_('Salt, sea trade and a fleet of over a thousand ships; carried 100,000 shi a year to Dadu.', '盐利、海贸，舟师逾千艘；岁为元漕粟十余万石。'),
    mil=C_('Won seven battles in seven at Kunshan; held the sea against all comers.', '昆山七战七捷；海上无敌手。'),
    cult=C_('Schools founded; literati such as Liu Renben in his service.', '兴建儒学；幕中有刘仁本等文士。'),
    tech=TECH_C,
    gov=C_('Circuits governed by his kin; waterworks and strict laws (zhwiki).', '诸路由宗族分守；修水利、严执法（中文维基）。'),
    soc=C_('Kept his coast out of the wars until 1367.', '保境安民，至1367年境内少兵祸。'))])

# ================================================================== 2. Guangdong (He Zhen), 1363–1368 (D2)
SRC_Z = W + ';' + MS130
HE_EN = ('He Zhen, a Dongguan man who left a minor Yuan post to raise a militia, drove Huang Chang from Huizhou and killed Wang Zhonggang (about 1354), '
         'was made vice-prefect of Huiyang and Marshal of Guangdong, and took Guangzhou back from the sea raider Shao Zongyu (1363), who had killed the '
         'Yuan censor; the Yuan made him Assistant Administrator of the Guangdong branch secretariat and then Left Assistant Administrator of Jiangxi '
         'and Fujian. ')
HE_ZH = ('何真，东莞人，弃元小吏归里聚兵保乡，约1354年逐黄常于惠州、杀王仲刚，授惠阳路同知、广东都元帅；1363年自杀元行台侍御史之海寇邵宗愚手中复广州，'
         '元擢广东分省参政，旋进右丞，累进江西、福建行省左丞。')
if SW['D2'] == 'a':
    TZ = TIER(1363, 'the Yuan court records of his offices; the Ming shilu of his surrender (1368)', '元廷授官之记录；《明实录》所载其归附（1368年）')
    HE = newp('guangdong_he', fields={'name_en': 'Guangdong', 'name_zh': '广东', 'qualifier_en': 'He Zhen', 'qualifier_zh': '何真',
                                      'founder_en': 'He Zhen', 'founder_zh': '何真'},
        spans=[{'start': '1363', 'end': '1368', 'start_precision': 'exact', 'certainty': 'probable', 'source': SRC_Z,
                'note_en': 'From the recovery of Guangzhou (1363; enwiki, "in 1363 ... his troops released Guangzhou"; zhwiki dates Shao Zongyu\'s rising '
                           '1362): ' + HE_EN + '"With the Central Plain in chaos, Lingnan was cut off" (Ming shi ch. 130): he sent the court only tribute of '
                           'local products by sea, beat off Chen Han\'s Xiong Tianrui at the Xu river, put down the coastal rebels and drew literati such as Sun Fen, '
                           'Wang Zuo and Liu Sanwu into his service; some urged him to "follow the example of Zhao Tuo" and he refused. Not a gap 1365–1366: when Shao '
                           'Zongyu, with the Yuan surveillance commissioner Guangning, took Guangzhou through his officer Ma Chouhan\'s treachery, he kept his army in '
                           'the east and retook the city the next year (§3.3a). Ends 1368: he submitted to Liao Yongzhong\'s fleet, sending "the registers of the '
                           'households, troops and grain of his commanderies and counties" with his seals; the Hongwu emperor likened him to Dou Rong and Li Ji, who '
                           '"held troops and strongholds among the contending heroes". ' + D4_EN + TZ[0],
                'note_zh': '自复广州（1363年；英文维基：“1363年……其军收复广州”；中文维基系邵宗愚之乱于1362年）起：' + HE_ZH +
                           '“時中原大亂，嶺表隔絕”（《明史》卷一百三十），但由海道贡方物于朝；败陈汉熊天瑞于胥江，平缘海诸叛，延孙蕡、王佐、刘三吾等文士；或劝其效尉佗故事，'
                           '不听。1365—1366年非中断：邵宗愚与元廉访副使广宁因其部将马丑寒之内应陷广州，何真全师东退，次年复夺广州（§3.3a）。1368年而止：廖永忠舟师至，'
                           '何真上印章，“籍所部郡縣戶口兵糧，奉表以降”；洪武帝比之窦融、李勣，“擁兵據險，角立群雄間”。' + D4_ZH + TZ[1]}],
        phases=[P(1363, 1368, 'Rule of He Zhen', '何真时期',
                  'From the recovery of Guangzhou (1363): central and eastern Guangdong under He Zhen, cut off from the Yuan court, until his submission to the Ming (1368).',
                  '自复广州（1363年）起：何真据广东中、东部，与元廷隔绝，至归附明朝（1368年）。')],
        src=SRC_Z, reason='Guangdong (He Zhen) 1363–1368, a late-Yuan holder of territory passing I1 (S114 D4 a; S115 D2 a)')
    add(HE, 'He Zhen', '何真', 1363, 1368, src=SRC_Z,
        nen='Marshal of Guangdong, then Assistant and Left Assistant Administrator; submitted to Liao Yongzhong (1368); Ming official, Count of Dongguan (1387); died 1388',
        nzh='广东都元帅，进分省参政、右丞、行省左丞；1368年降廖永忠；入明为官，1387年封东莞伯；1388年卒')
    regional(HE, 1363, 1368, SRC_Z, 'A regional regime held by He Zhen\'s militia army under Yuan titles, with its own registers of households, troops and grain',
             '何真以乡兵据守、受元官号之地方政权，自有户口兵粮之籍', 'Literati in his service (Sun Fen, Wang Zuo, Liu Sanwu)', '幕中有孙蕡、王佐、刘三吾等文士')
    attr(HE, 'capital', 'place.guangzhou', 'seat', 1363, 1368, src=SRC_Z, nen='Guangzhou, except in 1365–1366', nzh='广州，1365—1366年除外')
    attr(HE, 'capital', 'place.huizhou_guangdong', 'seat', 1365, 1366, primary='false', cert='probable', src=Z,
         nen='Huizhou, his base, while Guangzhou was lost (probable)', nzh='惠州，其根据地，失广州时（可能）')
    d.add_relation(HE, YUAN, 'split_from', start=1363, certainty='probable', source=MS130, note_en='Lingnan cut off from the court', note_zh='岭表与元廷隔绝')
    d.add_relation(HE, YUAN, 'vassal_of', start=1363, end=1368, certainty='certain', source=MS130, note_en='Nominal: Yuan offices and tribute of local products by sea',
                   note_zh='名义：受元官号，由海道贡方物')
    d.add_relation(HE, MING, 'merged_into', start=1368, certainty='certain', source=MS130, note_en='Submitted to Liao Yongzhong with his registers and seals',
                   note_zh='籍户口兵粮、上印章降于廖永忠')
    ev('Battle of the Xu River', '胥江之战', 'evt.battle', 1363, 1363, [(HE, 'party'), (CHEN_HAN, 'party')],
       'Xiong Tianrui of Ganzhou, then Chen Han\'s commander, came down with tens of thousands in boats; a thunderstorm broke his masts and He Zhen drove him off.',
       '赣州熊天瑞（时属陈汉）以舟师数万来攻，天大雷雨，折其舟樯，何真击走之。', src=SRC_Z, start_precision='circa')
    ev('Shao Zongyu\'s capture of Guangzhou', '邵宗愚陷广州', 'evt.siege', 1365, 1365, [(HE, 'affected')],
       'Shao Zongyu and the Yuan surveillance commissioner Guangning took Guangzhou when He Zhen\'s officer Ma Chouhan cut his supply line; He Zhen retook it in 1366.',
       '邵宗愚与元廉访副使广宁乘何真部将马丑寒断其粮道陷广州；1366年何真复夺之。', src=W)
    ev('Ming conquest of Guangdong', '明平广东', 'evt.invasion', 1368, 1368, [(HE, 'affected', 'end'), (MING, 'party')],
       'Liao Yongzhong\'s fleet sailed from Fuzhou to Chaozhou; He Zhen submitted with his registers and seals, and the Ming then destroyed Shao Zongyu.',
       '廖永忠舟师自福州航海至潮州；何真籍户口兵粮、上印章以降，明军遂灭邵宗愚。', src=SRC_Z)
    M(ids(HE)[0], 80, 1366, 'enwiki;zhwiki;' + MS130, 1.5, 1366,
      'Estimate at 1366: Guangzhou, Huizhou and the neighbouring circuits of central and eastern Guangdong, after Li Zhi of Duanzhou submitted (about 80 thousand '
      'km²; Chaozhou in the east was held for Chen Youding, Hainan and the west by others; no Cliopatria polygon). ' + DENS_N,
      '1366年之估计：广州、惠州及广东中、东部邻近诸路，端州李质归附后（约8万平方公里；东部潮州为陈友定所据，海南及西部属他人；Cliopatria无多边形）。' + DENS_Z)
    rate(HE, [dict(
        econ=C_('Kept registers of households, troops and grain; Guangzhou\'s sea trade.', '自有户口兵粮之籍；广州海贸。'),
        mil=C_('Beat Xiong Tianrui and Shao Zongyu; lost Guangzhou for a year (1365).', '败熊天瑞、邵宗愚；1365年失广州一年。'),
        cult=C_('Drew literati such as Sun Fen and Liu Sanwu.', '延孙蕡、刘三吾等文士。'),
        tech=TECH_C,
        gov=C_('Ruled under Yuan titles; refused to proclaim himself a new Zhao Tuo.', '以元官号治事；不肯效尉佗自立。'),
        soc=C_('"The people of Guang relied on him to stay whole" (Ming shi).', '“廣人賴以完”（《明史》）。'))])
else:
    X(name_en='Guangdong under He Zhen', name_zh='何真据广东', start=1363, end=1368, outcome='i1', related_polity_id=YUAN, source=SRC_Z,
      reason_en='S115 D2 b. ' + HE_EN + 'Though Lingnan was cut off, he sent tribute by sea, accepted every promotion and handed his seals to the Ming as a Yuan '
                'official: a loyal Yuan commander, not a polity (S114 D4).',
      reason_zh='S115 D2 b。' + HE_ZH + '岭表虽隔绝，仍由海道入贡，受元历次升迁，终以元官上印章于明：为元之忠臣，非政权（S114 D4）。')

# ================================================================== 3. Chen Youding's Fujian (D3)
SRC_C = W + ';' + MS124
CH_EN = ('Chen Youding, a Qingliu militia officer, rose by fighting the rebels and Chen Han\'s Deng Keming to prefect of Tingzhou and assistant administrator; '
         'about 1364 the Yuan set up a branch secretariat at Yanping with him as Manager of Governmental Affairs, "and so he held all the land of the eight '
         'commanderies of Fujian" (Ming shi ch. 124); his son crushed the Ispah garrison of Quanzhou (1366). He ruled harshly, executing officials who would '
         'not obey "on the emperor\'s authority" (Luo Liang of Zhangzhou wrote that he "treated the prefectures as his household and the granaries as his own '
         'store"), ')
CH_ZH = ('陈友定，清流民兵出身，以讨贼及击陈汉邓克明之功累迁汀州路总管、参知政事；约1364年元置分省于延平，以为平章，“於是友定盡有福建八郡之地”（《明史》卷一百二十四）；'
         '1366年其子平泉州亦思巴奚军。所属违令者辄“承制誅竄”（漳州守将罗良责其“視郡縣如室家……擅廥廩如私藏”），')
if SW['D3'] == 'a':
    X(name_en='Fujian under Chen Youding', name_zh='陈友定据福建', start=1364, end=1368, outcome='i1', related_polity_id=YUAN, source=SRC_C,
      reason_en='S115 D3 a. ' + CH_EN + 'but "he never failed in his duty as a subject of the Yuan": while Zhang Shicheng and Fang Guozhen sent grain that never '
                'arrived, he shipped tens of thousands of shi to Dadu every year, three or four tenths of it arriving, and the Yuan provincial government '
                'kept working beside him at Fuzhou (the Managers Yan Zhibuhua and Quchu, the Commissioner Duoerma). Revenue still went to the court, so he '
                'fails the S114 D4 control test; the Ming shi and the Yuan shi list him among the loyalists. Ends with the Ming conquest of Fujian (1367–1368).',
      reason_zh='S115 D3 a。' + CH_ZH + '然“事元未嘗失臣節”：张士诚、方国珍之粟“歲漕大都輒不至”，友定则“歲輸粟數十萬石……至者嘗十三四”，'
                '元福建行省仍并存于福州（平章燕只不花、曲出，宣政院使朵耳麻）。财赋仍输朝廷，不合S114 D4之控制标准；《明史》《元史》皆列之于忠义。1367—1368年明平福建而止。')
else:
    TC = TIER(1364, 'the Yuan court records of his offices; the Ming shilu of the conquest of Fujian', '元廷授官之记录；《明实录》所载平闽')
    CHEN = newp('fujian_chen', fields={'name_en': 'Fujian', 'name_zh': '福建', 'qualifier_en': 'Chen Youding', 'qualifier_zh': '陈友定',
                                       'founder_en': 'Chen Youding', 'founder_zh': '陈友定'},
        spans=[{'start': '1364', 'end': '1368', 'start_precision': 'circa', 'certainty': 'disputed', 'source': SRC_C,
                'note_en': 'From the branch secretariat at Yanping (about 1364; S115 D3 b): ' + CH_EN + 'and killed the Fuqing pacification commissioner and '
                           'the magistrate of Chong\'an. Counted under the S114 D4 rule although "he never failed in his duty as a subject of the Yuan" and shipped '
                           'grain to Dadu every year. Ends 1368: Tang He took Fuzhou (twelfth month of 1367) and Yanping fell (first month of 1368); Chen, who had '
                           'taken poison, was revived and executed at Nanjing. ' + D4_EN + TC[0],
                'note_zh': '自延平置分省（约1364年；S115 D3 b）起：' + CH_ZH + '并杀福清宣慰使陈瑞孙、崇安令孔楷。虽“事元未嘗失臣節”、岁输粟大都，仍依S114 D4规则计入。'
                           '1368年而止：汤和1367年十二月取福州，1368年正月延平陷；友定仰药未绝，械送南京被杀。' + D4_ZH + TC[1]}],
        phases=[P(1364, 1368, 'Rule of Chen Youding', '陈友定时期',
                  'From the branch secretariat at Yanping (about 1364): Fujian under Chen Youding\'s army, loyal to the Yuan, until the Ming conquest (1368).',
                  '自延平置分省（约1364年）起：陈友定以其军据福建，忠于元朝，至明军平闽（1368年）。')],
        src=SRC_C, reason='Fujian (Chen Youding) 1364–1368 (S114 D4 a; S115 D3 b)')
    add(CHEN, 'Chen Youding', '陈友定', 1364, 1368, sp='circa', src=SRC_C, nen='Manager of Governmental Affairs of the Fujian branch secretariat at Yanping; executed at Nanjing (1368)',
        nzh='福建分省平章，治延平；1368年于南京被杀')
    regional(CHEN, 1364, 1368, SRC_C, 'A regional regime held by Chen Youding\'s army as a Yuan branch secretariat', '陈友定以其军据守、名为元分省之地方政权',
             'Literati in his service (Zheng Ding, Wang Han, Bayan Zizhong)', '幕中有郑定、王翰、伯颜子中等文士')
    attr(CHEN, 'capital', 'place.yanping', 'seat', 1364, 1368, src=SRC_C, nen='Yanping, seat of his branch secretariat', nzh='延平，其分省治所')
    d.add_relation(CHEN, YUAN, 'split_from', start=1364, certainty='disputed', source=MS124, note_en='A Yuan commander who held Fujian with his own army', note_zh='以己军据福建之元将')
    d.add_relation(CHEN, YUAN, 'vassal_of', start=1364, end=1368, certainty='certain', source=MS124, note_en='Loyal: grain shipped to Dadu every year', note_zh='忠于元：岁输粟大都')
    d.add_relation(CHEN, MING, 'merged_into', start=1368, certainty='certain', source=MS124, note_en='Conquered by Tang He, Hu Mei and Li Wenzhong', note_zh='为汤和、胡美、李文忠所平')
    M(ids(CHEN)[0], 130, 1366, 'enwiki;zhwiki;' + MS124, 3, 1366,
      'Estimate at 1366: the eight circuits of Fujian with Chaozhou (about 130 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '1366年之估计：福建八路及潮州（约13万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(CHEN, [dict(
        econ=C_('Held the granaries of Fujian; grain shipped to Dadu every year.', '据福建仓廪；岁输粟大都。'),
        mil=C_('Beat Chen Han and the Ispah garrison; killed Hu Shen (1365).', '败陈汉及亦思巴奚军；杀胡深（1365年）。'),
        cult=C_('Drew literati such as Zheng Ding and Wang Han.', '延郑定、王翰等文士。'),
        tech=TECH_C,
        gov=C_('Harsh: officials who disobeyed were executed.', '严酷：违令官吏辄诛。'),
        soc=D_('His son\'s troops massacred the foreigners of Quanzhou (1366).', '其子之军屠泉州番客（1366年）。'))])

# ================================================================== 4. The Ispah garrison of Quanzhou (D4)
SRC_Q = W + ';' + MAEJIMA
IS_EN = ('In the third month of 1357 the Persian commanders Sayf ad-Din and Amir ad-Din, myriarchs of the Yuan loyal troops ("both myriarchs of the loyal '
         'army", Yuan shi, quoted by Maejima 1974), took the walled city of Quanzhou with the Ispah troops; the Fujian governor Puhua Temür paid them to fight '
         'his rival, and Sayf ad-Din held Fuzhou for him (1359–1362), while Amir ad-Din\'s men intervened in the clan wars of Xinghua. In 1362 Nawuna, a '
         'Sunni and the grandson-in-law of Pu Shougeng, killed Amir ad-Din and took Quanzhou; the governor Yan Zhibuhua drove Sayf ad-Din out of Fuzhou. ')
IS_ZH = ('1357年三月，波斯人赛甫丁、阿迷里丁（《元史》称“皆義兵萬戶”，见前岛信次1974）率亦思巴奚军据泉州城；福建平章普化帖木儿以银钱募之攻其政敌，'
         '赛甫丁遂据福州（1359—1362年），阿迷里丁则插手兴化宗族内战。1362年，逊尼派、蒲寿庚孙婿那兀纳杀阿迷里丁，夺泉州；平章燕只不花逐赛甫丁出福州。')
NA_EN = ('Nawuna held the Quanzhou circuit with the Ispah troops and the customs revenue, drove out the non-Mongol officials and forced the court\'s commissioner '
         'Guansun to withdraw (1365) — Guansun had been sent by the crown prince to set up branch secretariats at Xinghua and Quanzhou, which the governor Yan '
         'Zhibuhua also resisted — and his officers raided Xinghua (1363–1366). Chen Youding\'s son Chen Zonghai routed the Ispah army at Putian and took '
         'Quanzhou (fourth and fifth months of 1366); Nawuna was sent in chains to Fuzhou (Maejima) or Dadu (zhwiki). ')
NA_ZH = ('那兀纳以亦思巴奚军及市舶之利据泉州路，尽逐非蒙古人之官员，迫朝廷所遣左丞观孙离去（1365年）——观孙奉皇太子命来设兴化、泉州分省，平章燕只不花亦阻之——'
         '其部将屡掠兴化（1363—1366年）。1366年四、五月，陈友定之子陈宗海大破亦思巴奚军于莆田，遂取泉州；那兀纳被械送福州（前岛）或大都（中文维基）。')
if SW['D4'] == 'a':
    X(name_en='The Ispah garrison of Quanzhou', name_zh='泉州亦思巴奚军', start=1357, end=1366, outcome='i1', related_polity_id=YUAN, source=SRC_Q,
      reason_en='S115 D4 a. ' + IS_EN + NA_EN + 'Yuan garrison commanders drawn into the power struggles of the Fujian branch secretariat, paid and allied by its '
                'governors (Puhua Temür, then Yan Zhibuhua) and removed by the provincial army: their defiance was of a rival faction\'s appointees, not a '
                'separate government (S114 D4). Maejima doubts they sought political power. Only Wikipedia and Maejima were read.',
      reason_zh='S115 D4 a。' + IS_ZH + NA_ZH + '为卷入福建行省权争之元朝戍将，为平章（普化帖木儿、燕只不花）所募所结，终为行省之军所灭；其所抗者为敌对派系所遣之官，'
                '非另立政府（S114 D4）。前岛信次疑其未尝图谋政权。此条只读维基百科与前岛之文。')
else:
    X(name_en='The Ispah garrison of Quanzhou under Sayf ad-Din and Amir ad-Din', name_zh='赛甫丁、阿迷里丁之亦思巴奚军', start=1357, end=1362, outcome='i1',
      related_polity_id=YUAN, source=SRC_Q,
      reason_en='S115 D4 b. ' + IS_EN + 'Garrison commanders hired by the provincial governor in his feud, not a separate government (S114 D4). Nawuna\'s Quanzhou '
                '(1362–1366) is a polity under D4 b. Only Wikipedia and Maejima were read.',
      reason_zh='S115 D4 b。' + IS_ZH + '为平章所募以助其私斗之戍将，非另立政府（S114 D4）。那兀纳之泉州（1362—1366年）依D4 b为政权。此条只读维基百科与前岛之文。')
    TQ = TIER(1362, 'the Yuan local records (Fujian tongzhi, Quanzhou fuzhi) read by Maejima', '前岛信次所据元代方志（《福建通志》《泉州府志》）')
    QZ = newp('quanzhou_nawuna', fields={'name_en': 'Quanzhou', 'name_zh': '泉州', 'qualifier_en': 'Nawuna', 'qualifier_zh': '那兀纳',
                                         'founder_en': 'Nawuna', 'founder_zh': '那兀纳'},
        spans=[{'start': '1362', 'end': '1366', 'certainty': 'disputed', 'source': SRC_Q,
                'note_en': 'From Nawuna\'s coup (second month of 1362; S115 D4 b): ' + NA_EN + 'Counted under the S114 D4 rule; Maejima doubts the Ispah leaders '
                           'sought political power, and Nawuna worked with the provincial governor. Only Wikipedia and Maejima (1974) were read. ' + D4_EN + TQ[0],
                'note_zh': '自那兀纳兵变（1362年二月；S115 D4 b）起：' + NA_ZH + '依S114 D4规则计入；前岛信次疑亦思巴奚诸首领未尝图谋政权，且那兀纳与平章相结。'
                           '只读维基百科与前岛（1974）之文。' + D4_ZH + TQ[1]}],
        phases=[P(1362, 1366, 'Rule of Nawuna', '那兀纳时期', 'From Nawuna\'s coup (1362): Quanzhou under Nawuna and the Ispah troops, until Chen Zonghai took it (1366).',
                  '自那兀纳兵变（1362年）起：那兀纳以亦思巴奚军据泉州，至陈宗海取之（1366年）。')],
        src=SRC_Q, reason='Quanzhou (Nawuna) 1362–1366 (S114 D4 a; S115 D4 b)')
    add(QZ, 'Nawuna', '那兀纳', 1362, 1366, title='title.leader', alt_en='Awuna', alt_zh='阿巫那', src=SRC_Q,
        nen='Former superintendent of maritime trade; killed Amir ad-Din (1362); captured when Quanzhou fell (1366)', nzh='原泉州市舶司提举；1362年杀阿迷里丁；1366年泉州陷被擒')
    attr(QZ, 'ethnic_group', 'eth.persian', 'ruling', 1362, 1366, cert='probable', src=W, nen='The Ispah troops; Nawuna himself was called an Arab or Persian Muslim',
         nzh='亦思巴奚军；那兀纳或称阿拉伯人或波斯人穆斯林')
    attr(QZ, 'language', 'lang.literary_chinese', 'official', 1362, 1366, src='enwiki', nen='Written administration in Literary Chinese', nzh='以文言文书面行政')
    attr(QZ, 'religion', 'rel.sunni_islam', 'ruling', 1362, 1366, cert='probable', src=W, nen='Nawuna was a Sunni; he built a lavish mosque', nzh='那兀纳为逊尼派，建华丽清真寺')
    attr(QZ, 'government_type', 'gov.military', '', 1362, 1366, src=W, nen='A garrison regime held by the Ispah troops', nzh='亦思巴奚军据守之戍兵政权')
    attr(QZ, 'capital', 'place.quanzhou', 'seat', 1362, 1366, src=W)
    d.add_relation(QZ, YUAN, 'split_from', start=1362, certainty='disputed', source=W + ';' + MAEJIMA, note_en='Nawuna\'s coup in the Ispah garrison', note_zh='那兀纳于亦思巴奚军中兵变')
    M(ids(QZ)[0], 11, 1364, 'enwiki;zhwiki;' + MAEJIMA, 0.45, 1364,
      'Estimate at 1364: the Quanzhou circuit (about 11 thousand km² from the modern prefecture; no Cliopatria polygon). ' + DENS_N,
      '1364年之估计：泉州路（据今泉州市约1.1万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(QZ, [dict(
        econ=C_('Held the customs of the greatest port of the age, though trade declined.', '据当时最大港口之市舶，然海贸渐衰。'),
        mil=D_('Raided Xinghua; destroyed by Chen Zonghai at Putian (1366).', '屡掠兴化；1366年为陈宗海大破于莆田。'),
        cult=NOCULT,
        tech=TECH_C,
        gov=D_('Extortion and expulsion of officials (zhwiki).', '聚敛财货，尽逐官员（中文维基）。'),
        soc=D_('Sectarian killings and plunder.', '教派仇杀，劫掠四出。'))])

d.add_event(name_en='Ispah rebellion', name_zh='亦思巴奚兵乱', type='evt.revolt', start='1357', end='1366', source=SRC_Q,
            note_en='The Persian and then Sunni commanders of the Ispah garrison held Quanzhou, fought for the Fujian governors at Fuzhou and in Xinghua, and were '
                    'crushed by Chen Youding\'s son (1366); the port\'s foreign communities were massacred.',
            note_zh='亦思巴奚军之波斯及逊尼派首领据泉州，为福建平章争福州、兴化，1366年为陈友定之子所平；泉州番客遭屠戮。',
            links=[(YUAN, 'affected')] + ([(NEW['quanzhou_nawuna'], 'party', 'end')] if SW['D4'] == 'b' else []))
d.add_event(name_en='Ming conquest of Fujian', name_zh='明平福建', type='evt.invasion', start='1367', end='1368', source=SRC_C,
            note_en='Hu Mei and He Wenhui came through the Shan pass, Tang He and Liao Yongzhong by sea to Fuzhou, Li Wenzhong from Pucheng; Yanping fell and Chen '
                    'Youding was taken (first month of 1368).',
            note_zh='胡美、何文辉自杉关入，汤和、廖永忠由海道取福州，李文忠由浦城取建宁；1368年正月延平陷，陈友定被擒。',
            links=[(MING, 'party'), (YUAN, 'affected')] + ([(NEW['fujian_chen'], 'affected', 'end')] if SW['D3'] == 'b' else []))

# ================================================================== 5. Records without switch
X(name_en='Zhima Li\'s Xuzhou', name_zh='芝麻李据徐州', start=1351, end=1352, outcome='i3', related_polity_id=YUAN, source=Z + ';' + MS122,
  reason_en='Li Er ("Sesame Li") and Zhao Junyong took Xuzhou by night with eight sworn men (eighth month of 1351), raised over a hundred thousand and held the '
            'counties of Xuzhou with Suzhou, Wuhe, Hongxian, Fengxian, Peixian and Lingbi, until Toghto stormed Xuzhou (ninth month of 1352) and Li was '
            'caught and killed: about thirteen months, with no state, title or government recorded (zhwiki, after the Zhongguo lishi da cidian; the Ming '
            'shi ch. 122 names him only among the "red armies"). I3: not proclaimed; under the S114 D4 rule an untitled rebel army is not a regional '
            'administration. Only Wikipedia was read for the dates.',
  reason_zh='李二（芝麻李）与赵君用等八人夜入徐州（1351年八月），募众十余万，据徐州属县及宿州、五河、虹县、丰县、沛县、灵璧，至1352年九月脱脱破徐州，李二被擒杀：约十三个月，'
            '无国号、名号或官署可考（中文维基，据《中国历史大辞典》；《明史》卷一百二十二仅列之于“紅軍”）。I3：未称国；依S114 D4规则，无名号之起事军非地区政权。日期只读维基百科。')
X(name_en='The Haozhou commanders (Guo Zixing and others)', name_zh='濠州诸帅（郭子兴等）', start=1352, end=1355, outcome='i1', related_polity_id=YUAN,
  source=MS122 + ';' + Z,
  reason_en='Guo Zixing and four others took Haozhou (spring of 1352), "each calling himself marshal and none yielding to the others" (Ming shi ch. 122); '
            'Peng Da and Zhao Junyong, fleeing Xuzhou, were set above them. They held one prefecture through a five-month siege, then split: Guo moved to '
            'Chuzhou (1354) with Zhu Yuanzhang, who took Hezhou, and died in 1355; Han Lin\'er\'s Song then named Guo\'s son marshal. Under the S114 D4 rule '
            'a single prefecture shared by rival commanders is not a region under one holder (i1). Zhu Yuanzhang\'s state is counted from 1356 (P00664); '
            'its years under Guo are not a nominal start, as Guo, not Zhu, held Haozhou.',
  reason_zh='郭子兴等五人1352年春袭据濠州，“各稱元帥不相下”（《明史》卷一百二十二）；彭大、赵均用自徐州来奔，众推居其上。共守一州，历五月之围，旋即分裂：'
            '1354年郭子兴随朱元璋移滁州，朱元璋取和州，1355年郭子兴卒；韩宋遂以其子为都元帅。依S114 D4规则，诸帅共据一州，非一人所据之地区（i1）。'
            '朱元璋之政权自1356年计（P00664）；郭氏时期不作名义起始，因据濠州者为郭子兴而非朱元璋。')
X(name_en='Peng Da and Zhao Junyong\'s kingships', name_zh='彭大、赵均用称王', start=1353, end=1359, outcome='defer', related_polity_id=YUAN,
  source=MS122 + ';' + Z,
  reason_en='After the siege of Haozhou was lifted (1353), "Peng Da and Zhao Junyong both called themselves king" (Ming shi ch. 122; Lu Huai and Yongyi), '
            'while Guo Zixing and the others stayed marshals; Peng died in 1354; Zhao Junyong took Xuyi and Sizhou, took Huai\'an (1356; zhwiki dates his '
            'title Yongyi to 1357), lost it, joined Mao Gui in Shandong, killed him and was killed by Xu Jizu (1359). Whether Zhao held the Huai\'an circuit '
            'as his own for about a year, or as a commander of Han Lin\'er\'s Song, cannot be settled from the sources read (zhwiki has a stub, enwiki '
            'nothing): deferred to the Stage 3 close.',
  reason_zh='濠州围解（1353年）后，“大、均用皆自稱王”（《明史》卷一百二十二；鲁淮王、永义王），郭子兴等仍为元帅；1354年彭大卒；赵均用取盱眙、泗州，1356年克淮安'
            '（中文维基系其称永义王于1357年），旋失之，投益都毛贵，杀毛贵，1359年为续继祖所杀。赵均用是否以己名据淮安路约一年，抑或为韩宋之将，所读资料不能断'
            '（中文维基仅存短文，英文维基无条目）：暂缓至第三阶段收尾。')

# ================================================================== 6. Northern Yuan note: Naghachu's Liaodong
ny = next(s for s in d.spans(NYUAN) if s['span_no'] == '1')
OLD_EN = 'his Yunnan is treated as part of the Northern Yuan, not as a polity of its own (screening C148). '
OLD_ZH = '其云南视为北元之一部，不另立政权（筛选C148）。'
assert OLD_EN in ny['note_en'] and OLD_ZH in ny['note_zh']
d.set_span(NYUAN, 1, source=ny['source'] + ';' + MS124,
           note_en=ny['note_en'].replace(OLD_EN, OLD_EN + 'So is Naghachu\'s Liaodong: the Grand Commandant Naghachu, a Jalayir descendant of Muqali, held '
                   'the Jinshan and Kaiyuan country north of Liaodong for the Northern Yuan with some 200,000 men, acting with Tögüs Temür, until he '
                   'surrendered to Feng Sheng (1387); the Ming shi (ch. 124) contrasts Basalawarmi with "Naghachu\'s betrayal of the state" (S115). '),
           note_zh=ny['note_zh'].replace(OLD_ZH, OLD_ZH + '纳哈出之辽东亦然：太尉纳哈出（札剌亦儿氏，木华黎之后）拥众约二十万，驻开元金山，与脱古思帖木儿相呼应，'
                   '为北元据辽东以北，至1387年降于冯胜；《明史》（卷一百二十四）以梁王与“納哈出之背國”相对照（S115）。'))

d.save()
print('S115 new polities:', NEW, 'switches:', SW)
