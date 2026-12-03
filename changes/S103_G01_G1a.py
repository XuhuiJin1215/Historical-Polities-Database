"""S103 — S3-G01-G1a: East Asia gap-filling before 220 (first part): tier C centres, the south-western and Yue kingdoms,
Ba and Shu, Gojoseon before Wiman, Buyeo, Yamatai, Donghu, and the late-Han regimes of Yuan Shu and Gongsun Yuan.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S103-G01-G1a.md. Template: changes/S102_G01_B13.py, S91_G01_B3a.py (Gengshi).

G1 is split (S88 batch size): G1a = this script; G1b = the Huai state of Xu and the Xin–Han regimes of 23–36 CE (Liu Yong,
Peng Chong, Li Xian, Qin Feng, Zhang Bu, Dong Xian, Pang Meng, the Chimei court, Wei Xiao, Lu Fang, Dou Rong, Wang Lang ...).

New polities (default switches): Liangzhu, Taosi, Ba, Shu, Gojoseon, Dian, Yelang, Dong'ou, Buyeo, Yamatai, Zhong (Yuan Shu),
Yan (Gongsun), Donghu = 13 (P01442 onwards). Exclusions: Zhang Chu (i3), Na and Kunu (filter), Korean Jin (i4), Zhang Lu's
Hanzhong (i3), and under D1 a Shimao and Sanxingdui (i4).

Switches (recommendation first; see the report for the tests):
  D1 Shimao and Sanxingdui (tier C test): 'a' both fail T-C (central administration not shown): i4 exclusions
                                          | 'b' both added as tier C | 'c' Shimao added, Sanxingdui i4.
  D2 Starts of Ba and Shu: 'a' first records (Ba c. 703 BCE, Zuozhuan; Shu 475 BCE, Shiji), traditions as nominal starts
                         | 'b' traditional starts (both c. 1046 BCE, the Zhou conquest).
  D3 Gongsun Liaodong: 'a' Yan 237–238 only (the proclaimed kingdom) | 'b' the Gongsun regime 190–238 as one polity.
  D4 Donghu: 'a' added c. 300–206 BCE (tier B, tribal confederation) | 'b' non_polity exclusion.
  D5 End of Buyeo: 'a' 494, with the remnant 346–494 as a phase (vassal of Goguryeo, disputed) | 'b' 346.

Run from the repo root:  python changes/S103_G01_G1a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S103_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S103')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
QIN, CHU, YANS, WHAN, EHAN, WEI, MINYUE, WIMAN, GOGURYEO, YAMATO, XIONGNU, FYAN = (
    'P00060', 'P00044', 'P00048', 'P00124', 'P00147', 'P00154', 'P00107', 'P00127', 'P00141', 'P00160', 'P00120', 'P00177')

for args in [
        ('renfrew_liu2018', 'Colin Renfrew and Bin Liu, "The emergence of complex society in China: the case of Liangzhu", Antiquity 92 (364), 2018, 975–990',
         'https://doi.org/10.15184/aqy.2018.60', '2026-11-10', 'Read through the abstract, the PDF extract and the editorial of the issue'),
        ('pankenier2008', 'David W. Pankenier, Ciyuan Y. Liu and Salvo De Meis, "The Xiangfen, Taosi site: a Chinese Neolithic \'observatory\'?", Archaeologia Baltica 10, 2008',
         'https://e-journals.ku.lt/journal/AB/article/1329/file/pdf', '2026-11-10', 'Read through the PDF extract (the walled town of 280 ha, storage sites, the chiefs\' tombs)'),
        ('jaang2018', 'Li Jaang, Zhouyong Sun, Jing Shao and Min Li, "When peripheries were centres: a preliminary study of the Shimao-centred polity in the loess highland, China", Antiquity 92 (364), 2018',
         'https://doi.org/10.15184/aqy.2018.31', '2026-11-10', 'Read through the PDF extract (four-level hierarchy, the stepped palace centre, craft production)'),
        ('sinoplatonic188', 'Sino-Platonic Papers 188 (2009), on Yelang and the Han: the negotiations of Tang Meng with Duotong and the Jianwei commandery',
         'https://www.sino-platonic.org/complete/spp188_yelang_china.pdf', '2026-11-10', 'Read through the search extract only')]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary
for t in [dict(id='eth.ba', en='Ba', zh='巴人', note_en='The people of the Ba state in eastern Sichuan; language unknown (the Ba–Shu script is undeciphered)', note_zh='巴国之民；语言不详（巴蜀文字未释读）', level='people'),
          dict(id='eth.shu', en='Shu', zh='蜀人', note_en='The people of the Shu kingdom on the Chengdu plain; language unknown', note_zh='成都平原蜀国之民；语言不详', level='people'),
          dict(id='eth.dian', en='Dian', zh='滇人', note_en='The people of the Dian kingdom around Lake Dian; probably Tibeto-Burman speakers (not classified by Glottolog)', note_zh='滇池周围滇国之民；或操藏缅语（Glottolog未归类）', level='people'),
          dict(id='eth.wa', en='Wa', zh='倭人', parent='eth.japonic_peoples', note_en='The people of the Japanese archipelago in Chinese records of the Han to Tang periods', note_zh='汉至唐中国史籍所称日本列岛之民', level='people'),
          dict(id='eth.donghu', en='Donghu', zh='东胡', note_en='Language affiliation debated (often taken as early Mongolic; no Glottolog classification)', note_zh='语言归属有争议（常视为早期蒙古语族；Glottolog未归类）', level='people')]:
    d.add_term('ethnic_groups', source='enwiki', **t)
for tid, en in [('eth.ba', 'Ba (state)'), ('eth.shu', 'Shu (kingdom)'), ('eth.dian', 'Dian kingdom'), ('eth.wa', 'Wa (Japan)'), ('eth.donghu', 'Donghu people')]:
    d.request_wikidata('ethnic_groups', tid, en)
for pl in [dict(id='place.liangzhu', en='Liangzhu', zh='良渚', modern_en='Yuhang, Hangzhou', modern_zh='杭州余杭', country='CHN',
                note_en='The walled city with the Mojiaoshan palace platform (Archaeological Ruins of Liangzhu City)', note_zh='莫角山宫殿台基所在之城址（良渚古城遗址）', req='Archaeological Ruins of Liangzhu City'),
           dict(id='place.taosi', en='Taosi', zh='陶寺', modern_en='Xiangfen County', modern_zh='襄汾县', country='CHN', note_en='', note_zh='', req='Taosi'),
           dict(id='place.dian', en='Dian', zh='滇', modern_en='Jinning, Kunming', modern_zh='昆明晋宁', country='CHN',
                note_en='The Dian royal centre by Lake Dian; the royal cemetery is at Shizhaishan', note_zh='滇池畔滇王都邑；王族墓地在石寨山', req='~Jinning District'),
           dict(id='place.dongou', en="Dong'ou", zh='东瓯', modern_en='Wenzhou', modern_zh='温州', country='CHN', note_en="The capital that gave the kingdom its common name", note_zh='国以都名', req='~Wenzhou'),
           dict(id='place.buyeo', en='Buyeo', zh='夫余', modern_en='Jilin City', modern_zh='吉林市', country='CHN',
                note_en='The early royal seat near Jilin City (Dongtuanshan and Longtanshan); location disputed', note_zh='早期王城，在今吉林市附近（东团山、龙潭山）；地望有争议', req='~Jilin City')]:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)
for pid_, req in [('place.xiangping', '~Liaoyang'), ('place.shouchun', 'Shouchun')]:
    d.request_wikidata('places', pid_, req)

# ------------------------------------------------------------------ helpers
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, span, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, **fields}, spans=[span], phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='enwiki')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]

T_C = ('Evidence tier C (I4 v1.24): no readable contemporary record; ', '证据等级C（I4 v1.24）：无可释读的同时代记载；')

# ================================================================== 1. tier C centres (S81 list; D1)
LZ = newp('liangzhu', fields={'name_en': 'Liangzhu', 'name_zh': '良渚', 'present_day_codes': 'CHN', 'evidence_tier': 'C', 'enwiki': 'Liangzhu culture'},
    span={'start': '-3300', 'end': '-2300', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;renfrew_liu2018',
          'note_en': 'The state centred on the walled city of Liangzhu (Yuhang, Hangzhou), dated 3300–2300 BCE by Renfrew and Liu (2018), who make the case '
                     'that it was a state society; named after its centre (T-C2), the culture\'s name is an alternative. ' + T_C[0] +
                     'hierarchy: the principal settlement of a three- or four-level hierarchy in the Lake Tai region; monuments: a walled city of about 290 ha '
                     'around the Mojiaoshan palace platform, with a system of eleven earthen dams for flood control and irrigation; administration: a pit at '
                     'eastern Mojiaoshan held about 13,000 kg of charred rice, probably from a palace granary, and the jade cong and bi of the elite burials '
                     'show a ranked ritual order.',
          'note_zh': '以良渚古城（杭州余杭）为中心之国家；Renfrew与刘斌（2018年）定其年代为前3300—前2300年，并论证其已为国家社会；以中心命名（T-C2），文化名为别名。'
                     + T_C[1] + '聚落层级：太湖地区三至四级聚落体系之首；纪念性建筑：围绕莫角山宫殿台基之约290公顷城址，外围十一条土坝构成防洪灌溉系统；'
                     '中央管理：莫角山东坡一灰坑出炭化稻米约1.3万公斤，或出自宫殿粮仓，贵族墓中之玉琮、玉璧显示有等级之礼制。'},
    phases=[P(-3300, -2300, 'Liangzhu state', '良渚国家', 'The whole polity: the walled city, the dams and the jade-using elite of the Lake Tai region, until the city was abandoned (c. 2300 BCE).',
              '政权全期：太湖地区之城址、水坝与用玉贵族，至古城废弃（约前2300年）。')],
    src='enwiki;renfrew_liu2018', reason='tier C, S86 C001 (T-C1–T-C7 pass)')
d.add_name(LZ, 'alternative', 'Liangzhu culture', '良渚文化', source='enwiki', note_en='The archaeological culture (T-C2)', note_zh='考古学文化名（T-C2）')
attr(LZ, 'capital', 'place.liangzhu', 'seat', -3300, -2300, sp='circa', ep='circa', cert='probable', src='enwiki;renfrew_liu2018')

TS = newp('taosi', fields={'name_en': 'Taosi', 'name_zh': '陶寺', 'present_day_codes': 'CHN', 'evidence_tier': 'C', 'enwiki': 'Taosi'},
    span={'start': '-2300', 'end': '-1900', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;pankenier2008',
          'note_en': 'The polity centred on the walled town of Taosi (Xiangfen, Shanxi) in the Taosi phase of the Longshan culture (c. 2300–1900 BCE); '
                     'named after its centre (T-C2). Some archaeologists identify it with Yao\'s Tang and treat it as an early state; enwiki calls it an '
                     'advanced chiefdom. ' + T_C[0] + 'hierarchy: the largest of a four-level hierarchy of Longshan sites in the Linfen basin; monuments: '
                     'an inner area of 280 ha within rammed-earth walls (the largest walled town of prehistoric China), a palace precinct, the semicircular '
                     '"observatory" platform; administration: a walled storage zone of pits, and wealth concentrated in a few large tombs of a cemetery of '
                     'over 1,500 burials. The town was violently destroyed at the end of its middle phase.',
          'note_zh': '以陶寺城址（山西襄汾）为中心之政权，属龙山文化陶寺期（约前2300—前1900年）；以中心命名（T-C2）。部分考古学者以之为尧都、早期国家；'
                     '英文维基称其为高级酋邦。' + T_C[1] + '聚落层级：临汾盆地龙山聚落四级体系之首；纪念性建筑：夯土城垣内280公顷（史前中国最大之城），'
                     '宫殿区，半圆形“观象台”；中央管理：有墙垣之窖穴仓储区，财富集中于逾1500座墓葬中之少数大墓。中期之末城遭暴力毁弃。'},
    phases=[P(-2300, -1900, 'Taosi state', '陶寺国家', 'The whole polity: the walled town in the Linfen basin from its foundation (c. 2300 BCE) to its destruction and abandonment (c. 1900 BCE).',
              '政权全期：临汾盆地城址，自始建（约前2300年）至毁弃（约前1900年）。')],
    src='enwiki;pankenier2008', reason='tier C, S86 C002 (T-C1–T-C7 pass)')
attr(TS, 'capital', 'place.taosi', 'seat', -2300, -1900, sp='circa', ep='circa', cert='probable', src='enwiki;pankenier2008')

SM = SX = None
SM_NOTE = ('The polity centred on the stone-walled city of Shimao (Shenmu, Shaanxi), c. 2300–1800 BCE. ' + T_C[0] + 'hierarchy: the top of a '
           'four-level settlement hierarchy in the loess highland (Jaang et al. 2018); monuments: a walled area of about 400 ha with the stepped '
           'palace centre of Huangchengtai; administration: bronze casting and bone working inside the palace centre, under the rulers\' control.',
           '以石峁石城（陕西神木）为中心之政权，约前2300—前1800年。' + T_C[1] + '聚落层级：黄土高原四级聚落体系之首（Jaang等2018年）；'
           '纪念性建筑：约400公顷之城址与皇城台阶梯式宫殿中心；中央管理：宫殿中心内有铸铜与制骨作坊，受统治者控制。')
SX_NOTE = ('The polity centred on the walled city of Sanxingdui (Guanghan, Sichuan), c. 1700–1150 BCE, often identified with an early Shu. ' + T_C[0] +
           'hierarchy: the primary centre of the Chengdu plain; monuments: walls enclosing 3.6 km² and the sacrificial pits; administration: a large '
           'building interpreted as a storehouse (2020s excavations), not yet published as such.',
           '以三星堆城址（四川广汉）为中心之政权，约前1700—前1150年，常与早期蜀国相联系。' + T_C[1] + '聚落层级：成都平原之首要中心；'
           '纪念性建筑：城垣内3.6平方公里与祭祀坑；中央管理：近年发掘之大型建筑被解释为仓储，尚未正式发表。')
if SW['D1'] in ('b', 'c'):
    SM = newp('shimao', fields={'name_en': 'Shimao', 'name_zh': '石峁', 'present_day_codes': 'CHN', 'evidence_tier': 'C', 'enwiki': 'Shimao'},
        span={'start': '-2300', 'end': '-1800', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;jaang2018',
              'note_en': SM_NOTE[0], 'note_zh': SM_NOTE[1]},
        phases=[P(-2300, -1800, 'Shimao state', '石峁国家', 'The whole polity: the stone city and its palace centre from c. 2300 to c. 1800 BCE.', '政权全期：约前2300至约前1800年之石城及其宫殿中心。')],
        src='enwiki;jaang2018', reason='tier C, S86 C003 (D1 b/c)')
if SW['D1'] == 'b':
    SX = newp('sanxingdui', fields={'name_en': 'Sanxingdui', 'name_zh': '三星堆', 'present_day_codes': 'CHN', 'evidence_tier': 'C', 'enwiki': 'Sanxingdui'},
        span={'start': '-1700', 'end': '-1150', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki',
              'note_en': SX_NOTE[0], 'note_zh': SX_NOTE[1]},
        phases=[P(-1700, -1150, 'Sanxingdui state', '三星堆国家', 'The whole polity: the walled city on the Yazi river from c. 1700 to c. 1150 BCE.', '政权全期：鸭子河畔城址，约前1700至约前1150年。')],
        src='enwiki', reason='tier C, S86 C004 (D1 b)')

# ================================================================== 2. Ba and Shu (D2)
TRAD = SW['D2'] == 'b'
BA0, SHU0 = (-1046, -1046) if TRAD else (-703, -475)
BA = newp('ba', fields={'name_en': 'Ba', 'name_zh': '巴国', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Ba (state)'},
    span={'start': str(BA0), 'end': '-316', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;britannica',
          'note_en': ('From the Zhou conquest (c. 1046 BCE), when, by the Huayang guozhi, the Ba joined King Wu and were enfeoffed as viscounts (D2 b). '
                      'The Zuozhuan first records the Ba state in 703 BCE. ' if TRAD else
                      'From the first record of the state: in 703 BCE the Viscount of Ba (巴子) sent an envoy to Chu to ask for an alliance with Deng '
                      '(Zuozhuan, Duke Huan 9). Traditional (nominal) start: c. 1046 BCE (the Ba among the allies of King Wu of Zhou and enfeoffed as '
                      'viscounts, Huayang guozhi; a later tradition). ')
                     + 'Not a Zhou member state (standards I5 table): assessed under I1–I4. A kingdom of several clans that recognised a king, with '
                     'successive seats from Yicheng (Enshi) to Pingdu, Zhi, Jiangzhou (Chongqing), Dianjiang and Langzhong as Chu pressed it westwards; '
                     'it fought and allied with Chu and Shu (Britannica: relations with Chu in the 5th century BCE). Ends 316 BCE, when Qin, having '
                     'conquered Shu with Ba\'s help, captured the Ba king and made Ba a commandery. Evidence tier A (I4 v1.24): first contemporary '
                     'record 703 BCE (the Zuozhuan, from the Lu and Chu annals).',
          'note_zh': ('自周灭商（约前1046年）起：据《华阳国志》，巴人从武王伐纣，封为子国（D2 b）。《左传》首载巴国于前703年。' if TRAD else
                      '自巴国首见记载起：前703年巴子使韩服告于楚，请与邓为好（《左传》桓公九年）。传统（名义）起始：约前1046年（巴人从周武王伐纣，封为子国，'
                      '见《华阳国志》，属后起传说）。')
                     + '非周之诸侯国（标准I5表）：依I1—I4评估。数部族共尊一王之国；为楚所迫而西移，先后都夷城（恩施）、平都、枳、江州（重庆）、垫江、阆中；'
                     '与楚、蜀时战时和（大英百科：前5世纪与楚交往）。前316年秦借巴之助灭蜀，旋执巴王，以巴为郡而止。证据等级A（I4 v1.24）：'
                     '最早同时代记载为前703年（《左传》，据鲁、楚史官记录）。'},
    phases=[P(BA0, -316, 'Kingdom of Ba', '巴国', 'Long phase: no datable turning point is recorded. From the first record of the state' + (' (the Zhou conquest, by tradition)' if TRAD else ' (703 BCE)') +
              ': the Ba between Chu and Shu, pushed west from the Qing river to the Jialing, until Qin\'s conquest (316 BCE).',
              '长阶段：无可确定年代之转折点。自巴国' + ('传说中之周初' if TRAD else '首见记载（前703年）') + '起：巴国介于楚、蜀之间，自清江西移至嘉陵江流域，至秦灭巴（前316年）。')],
    src='enwiki;britannica', reason='S86 C006 (not a Zhou member; I1–I4)')
attr(BA, 'capital', 'place.chongqing', 'seat', BA0, -316, sp='circa', cert='probable', src='enwiki',
     nen='Jiangzhou (Chongqing), the main seat in the Warring States period; Ba\'s seats moved from Yicheng (Enshi) west to Langzhong', nzh='江州（重庆），战国时之主要都邑；巴之都邑自夷城（恩施）西迁至阆中')
attr(BA, 'government_type', 'gov.mon.feudal', '', BA0, -316, nen='A king recognised by several clans (the five clans of the Ba in the Hou Hanshu tradition)', nzh='数部族共尊之王（《后汉书》所载巴氏五姓之传说）')
attr(BA, 'ethnic_group', 'eth.ba', 'ruling', BA0, -316, cert='probable')

SHU = newp('shu', fields={'name_en': 'Shu', 'name_zh': '古蜀', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Shu (kingdom)'},
    span={'start': str(SHU0), 'end': '-316', 'start_precision': 'circa' if TRAD else '', 'certainty': 'disputed', 'source': 'enwiki;chiculture',
          'note_en': ('From the Zhou conquest (c. 1046 BCE): the men of Shu are named among King Wu\'s allies at Muye (Shangshu, "Mushi") (D2 b). '
                      'The Shiji first records the state in 475 BCE. ' if TRAD else
                      'From the first record of the state in the annals: in 475 BCE men of Shu brought gifts to Qin (Shiji, Basic Annals of Qin). '
                      'Traditional (nominal) start: c. 1046 BCE (the men of Shu among King Wu\'s allies at Muye, Shangshu "Mushi"); the Kaiming '
                      'dynasty is dated from 666 BCE by later tradition (founder Bieling, whose story is a legend). ')
                     + 'Not a Zhou member state (standards I5 table): assessed under I1–I4. The Kaiming kings ruled the Chengdu plain, fought Qin near '
                     'Nanzheng (387 BCE) and Chu (377 BCE) and sent envoys to King Huiwen of Qin (337 BCE). Ends 316 BCE, when Qin\'s generals Sima Cuo '
                     'and Zhang Yi killed the twelfth Kaiming king and made Shu a commandery; Kaiming marquises under a Qin governor (314–285 BCE) are '
                     'Qin appointees (I5 V1). The walled cities of Sanxingdui and Jinsha are linked to an earlier Shu by archaeologists, without a '
                     'demonstrated continuity of the state. Evidence tier A (I4 v1.24): first contemporary record 475 BCE (the Qin annals in the Shiji).',
          'note_zh': ('自周灭商（约前1046年）起：《尚书·牧誓》列蜀人于武王之盟（D2 b）。《史记》首载蜀国于前475年。' if TRAD else
                      '自蜀国首见于史表起：前475年蜀人来赂秦（《史记·秦本纪》）。传统（名义）起始：约前1046年（《尚书·牧誓》列蜀人于武王之盟）；'
                      '开明王朝后世相传始于前666年（始祖鳖灵，事属传说）。')
                     + '非周之诸侯国（标准I5表）：依I1—I4评估。开明诸王据成都平原，与秦战于南郑附近（前387年）、伐楚（前377年），遣使贺秦惠文王（前337年）。'
                     '前316年秦将司马错、张仪杀开明十二世而以蜀为郡而止；其后秦以开明子孙为蜀侯，与秦守并治（前314—前285年），属秦所置（I5 V1）。'
                     '考古学者将三星堆、金沙城址与早期蜀国相联系，然国家之连续性未得证明。证据等级A（I4 v1.24）：最早同时代记载为前475年（《史记》所载秦国记录）。'},
    phases=[P(SHU0, -316, 'Kaiming kingdom of Shu', '开明氏蜀国', 'Long phase: few datable events. From the first record of the state' + (' (the Zhou conquest, by tradition)' if TRAD else ' (475 BCE)') +
              ': the Kaiming kings on the Chengdu plain, their wars with Qin and Chu, until Qin\'s conquest (316 BCE).',
              '长阶段：可确定年代之事件甚少。自蜀国' + ('传说中之周初' if TRAD else '首见记载（前475年）') + '起：开明诸王据成都平原，与秦、楚交战，至秦灭蜀（前316年）。')],
    src='enwiki;chiculture', reason='S86 C007 (not a Zhou member; I1–I4)')
d.add_name(SHU, 'historiographic', 'Kaiming dynasty', '开明王朝', source='enwiki', note_en='The ruling house of the Shu kingdom', note_zh='蜀国之王族')
d.add_name(SHU, 'alternative', 'Ancient Shu', '古蜀国', source='zhwiki')
attr(SHU, 'capital', 'place.chengdu', 'seat', SHU0, -316, cert='probable', src='enwiki', nen='Chengdu, the Kaiming capital (by tradition moved there from Pi under the fifth Kaiming king)', nzh='成都，开明氏都城（相传开明五世自郫迁此）')
attr(SHU, 'government_type', 'gov.mon', '', SHU0, -316, nen='Hereditary Kaiming kings; nothing more specific is attested', nzh='开明氏世袭为王；未见更具体之记载')
attr(SHU, 'ethnic_group', 'eth.shu', 'ruling', SHU0, -316, cert='disputed', nen='The Kaiming founder is said to have come from Chu (Huayang guozhi)', nzh='相传开明氏始祖来自楚（《华阳国志》）')
add(SHU, 'Kaiming XII', '开明十二世', e=-316, sp='unknown', cert='probable', src='enwiki;chiculture',
    nen='The twelfth Kaiming king (numbering after the Huayang guozhi); the Shiji names him only as the King of Shu; killed by Qin\'s army at Wuyang (316 BCE)',
    nzh='开明第十二世（据《华阳国志》计）；《史记》仅称蜀王；前316年为秦军杀于武阳')

# ================================================================== 3. Gojoseon before Wiman
GJ = newp('gojoseon', fields={'name_en': 'Gojoseon', 'name_zh': '古朝鲜', 'present_day_codes': 'PRK;CHN', 'evidence_tier': 'B', 'enwiki': 'Gojoseon'},
    span={'start': '-323', 'end': '-194', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki',
          'note_en': 'From the Marquis of Joseon\'s assumption of the royal title, when the ruler of Yan took it (c. 323 BCE; Weilüe, quoted in the Sanguozhi '
                     'commentary), to Wiman\'s seizure of the throne of King Jun (194 BCE). Traditional (nominal) start: 2333 BCE (Dangun, Samguk yusa), '
                     'with Gija (1122 BCE) as a later tradition; neither is entered (I4 case note 2). Yan\'s general Qin Kai took about 2,000 li of its '
                     'western lands (c. 300–280 BCE); Kings Bu and Jun held the north-west of the peninsula as Qin\'s and Han\'s neighbour. Jun fled south '
                     'and called himself King of Han among the Mahan. Wiman Joseon (P00127) is a separate polity (R2: an outsider\'s usurpation). Codes: '
                     'PRK first (the capital, generally placed at Pyongyang); CHN for the lands in Liaodong before Qin Kai. Evidence tier B (I4 v1.24): '
                     'the kings are known from the Weilüe (3rd century CE) and a short notice in the Shiji (ch. 115); the name Chaoxian appears in '
                     'Warring States texts of doubtful date. Only Wikipedia was read for this record.',
          'note_zh': '自朝鲜侯随燕称王而亦称王（约前323年；《魏略》，见《三国志》裴注）起，至卫满夺准王之位（前194年）止。传统（名义）起始：前2333年'
                     '（檀君，《三国遗事》），箕子（前1122年）为后起之说；二者均不录（I4案例说明2）。燕将秦开取其西方二千余里（约前300—前280年）；'
                     '否王、准王据半岛西北，与秦、汉为邻。准王南奔，于马韩自号韩王。卫满朝鲜（P00127）另为一政权（R2：外人篡位）。代码：PRK在前（都城一般定于平壤）；'
                     'CHN为秦开以前之辽东地。证据等级B（I4 v1.24）：诸王见于《魏略》（3世纪）及《史记》卷一百一十五之简述；“朝鲜”之名见于年代存疑之战国文献。'
                     '此记载仅据维基百科。'},
    phases=[P(-323, -194, 'Kings Bu and Jun', '否王、准王时期', 'The whole polity. From the royal title (c. 323 BCE): the loss of the western lands to Yan, the neighbourhood of Qin and Han, and Wiman\'s usurpation (194 BCE).',
              '政权全期。自称王（约前323年）起：西方之地失于燕，与秦、汉为邻，至卫满篡位（前194年）。')],
    src='enwiki', reason='S86 C022 (first attested royal title; tier B)')
d.add_name(GJ, 'alternative', 'Old Chosŏn', '古朝鲜', source='enwiki', note_en='McCune–Reischauer form', note_zh='马科恩－赖肖尔式拼写')
d.add_name(GJ, 'historiographic', 'Gija Joseon', '箕子朝鲜', source='enwiki', note_en='The traditional name for the dynasty before Wiman (legend of Gija)', note_zh='卫满以前王统之传统称呼（箕子传说）')
attr(GJ, 'capital', 'place.wanggeom_seong', 'seat', -323, -194, sp='circa', cert='disputed', nen='The capital before Wiman is not named; generally placed at Pyongyang, by some historians in Liaodong', nzh='卫满以前之都城未见记载；一般定于平壤，亦有学者定于辽东')
attr(GJ, 'government_type', 'gov.mon', '', -323, -194, sp='circa', nen='Kings with a minister (大夫礼); nothing more specific is attested', nzh='国王，有大夫；未见更具体之记载')
attr(GJ, 'ethnic_group', 'eth.yemaek', 'ruling', -323, -194, sp='circa', cert='disputed', nen='The Weilüe and later Chinese tradition make the kings descendants of Gija', nzh='《魏略》及后世中国传统以诸王为箕子之后')
add(GJ, 'Bu', '否', e=-220, sp='unknown', ep='circa', alt_en='King Bu', alt_zh='否王', cert='probable', src='enwiki',
    nen='Submitted nominally to Qin for fear of attack; died c. 220 BCE (Weilüe)', nzh='畏秦袭之，略服属于秦；约前220年卒（《魏略》）')
add(GJ, 'Jun', '准', s=-220, e=-194, sp='circa', alt_en='King Jun', alt_zh='准王', src='enwiki',
    nen='Son of Bu; took Wiman in as a border commander and was driven out by him (194 BCE); fled south and called himself King of Han', nzh='否王之子；纳卫满为守边将，前194年为其所逐；南奔，自号韩王')
d.add_relation(GJ, WIMAN, 'succeeded_by', start=-194, source='enwiki;hanshu28')
d.set_span(WIMAN, 1, source='enwiki;hanshu28',
           note_en=d.spans(WIMAN)[0]['note_en'].replace('Gojoseon before Wiman (Kings Bu and Jun) is a G1 candidate.', f'Gojoseon before Wiman (Kings Bu and Jun) is {GJ} (S103).'),
           note_zh=d.spans(WIMAN)[0]['note_zh'].replace('卫满以前之古朝鲜（否王、准王）为G1候选。', f'卫满以前之古朝鲜（否王、准王）见{GJ}（S103）。'))

# ================================================================== 4. the south-western kingdoms and Dong'ou
DN = newp('dian', fields={'name_en': 'Dian', 'name_zh': '滇国', 'present_day_codes': 'CHN', 'evidence_tier': 'B', 'enwiki': 'Dian kingdom'},
    span={'start': '-279', 'end': '-109', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;ctext',
          'note_en': 'Traditional start c. 279 BCE: by the Shiji (ch. 116), the Chu general Zhuang Qiao reached Lake Dian, "three hundred li around", subdued '
                     'it and, cut off by Qin\'s conquests, stayed as king, adopting local customs (I4 case note 1: a narrative tradition, kept with '
                     'certainty disputed; the Dian culture is older, from about the 8th century BCE). The most powerful of the Mimo peoples, with about '
                     '30,000 troops; its king asked Han\'s envoys (122 BCE) whether Han or Dian was greater. Ends 109 BCE, when Han armies destroyed the '
                     'Laojin and Mimo and the king surrendered: Han made the land the Yizhou commandery and gave the king a gold seal "King of Dian" '
                     '(found at Shizhaishan, 1956). Nominal end: the Dian kings kept their title inside the commandery; revolts in 86 and 83 BCE. Evidence '
                     'tier B (I4 v1.24): first contemporary record 122 BCE (Han envoys, in the Shiji), after the midpoint; the royal tombs at Shizhaishan '
                     'support the later narrative.',
          'note_zh': '传统起始约前279年：据《史记·西南夷列传》，楚将庄蹻至滇池，“方三百里”，以兵威定之；因秦夺楚地，道塞不还，乃变服从其俗而王滇'
                     '（I4案例说明1：叙事传统，保留而确定性标为有争议；滇文化更早，约始于前8世纪）。靡莫之属以滇最大，有兵数万；前122年其王问汉使“汉孰与我大”。'
                     '前109年汉兵灭劳浸、靡莫，滇王举国降：汉以其地为益州郡，赐滇王金印（1956年出土于石寨山）而止。名义终结：滇王在郡内仍保留王号；前86、前83年起兵反汉。'
                     '证据等级B（I4 v1.24）：最早同时代记载为前122年（汉使，见《史记》），晚于中点；石寨山王墓佐证后起之叙事。'},
    phases=[P(-279, -109, 'Kingdom of Dian', '滇国', 'From Zhuang Qiao\'s settlement by Lake Dian (c. 279 BCE, by tradition): the bronze-casting kingdom of the Mimo peoples until its surrender to Han (109 BCE).',
              '自庄蹻王滇（约前279年，据传统）起：靡莫诸部中铸铜之王国，至前109年降汉。')],
    src='enwiki;ctext', reason='S86 C048')
attr(DN, 'capital', 'place.dian', 'seat', -279, -109, sp='circa', cert='probable', src='enwiki')
attr(DN, 'government_type', 'gov.mon', '', -279, -109, sp='circa', nen='Kings over the Mimo peoples, with chiefs of allied tribes (Laojin, Mimo); nothing more specific is attested', nzh='王统靡莫诸部，劳浸、靡莫等部为同盟；未见更具体之记载')
attr(DN, 'ethnic_group', 'eth.dian', 'majority', -279, -109, sp='circa', cert='probable', nen='No share is recorded; the ruling house claimed descent from Zhuang Qiao of Chu', nzh='无比例记载；王族自称楚将庄蹻之后')
add(DN, 'Zhuang Qiao', '庄蹻', s=-279, sp='circa', ep='unknown', cert='disputed', src='enwiki;ctext',
    nen='Chu general who became king of Dian (Shiji ch. 116); his historicity is debated', nzh='楚将，王滇（《史记·西南夷列传》）；其事是否属实有争议')
add(DN, 'Changqiang', '尝羌', s=-122, e=-109, sp='floruit', cert='probable', src='enwiki;ctext',
    nen='King of Dian who kept Han\'s envoys (122 BCE) and surrendered to Han (109 BCE) (Shiji ch. 116)', nzh='前122年留汉使、前109年降汉之滇王（《史记·西南夷列传》）')

YL = newp('yelang', fields={'name_en': 'Yelang', 'name_zh': '夜郎', 'present_day_codes': 'CHN', 'evidence_tier': 'B', 'enwiki': 'Yelang'},
    span={'start': '-300', 'end': '-111', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;ctext;sinoplatonic188',
          'note_en': 'First described in the 3rd century BCE (c. 300 BCE: the Chu expedition of Zhuang Qiao passed through it, by the Hou Hanshu), in western '
                     'Guizhou on the Zangke river; "the largest of the south-western Yi" with, it was said, 100,000 crack troops (Shiji ch. 116). In 135 BCE '
                     'its ruler Duotong received the Han envoy Tang Meng and accepted the Jianwei commandery on its borders, keeping his own rule (a nominal '
                     'tie); it also deferred to Nanyue. Ends 111 BCE, when, after Han\'s conquest of Nanyue, Yelang submitted, its land became the Zangke '
                     'commandery and its ruler received a royal seal. Nominal end: 27 BCE, when the Zangke governor Chen Li killed King Xing. Evidence tier B '
                     '(I4 v1.24): first contemporary record 135 BCE (Tang Meng\'s mission, in the Shiji), after the midpoint.',
          'note_zh': '首见于前3世纪（约前300年：据《后汉书》，楚将庄蹻之军经其地），在今贵州西部牂柯江畔；《史记》称“西南夷君长以什数，夜郎最大”，有精兵十余万。'
                     '前135年其君多同接见汉使唐蒙，许汉于其旁置犍为郡，自领其国（名义关系）；亦服属南越。前111年汉灭南越后，夜郎入朝，以其地为牂柯郡，'
                     '受王印而止。名义终结：前27年牂柯太守陈立斩夜郎王兴。证据等级B（I4 v1.24）：最早同时代记载为前135年（唐蒙出使，见《史记》），晚于中点。'},
    phases=[P(-300, -111, 'Kingdom of Yelang', '夜郎国', 'From its first mention (3rd century BCE): the largest of the south-western kingdoms on the Zangke river, between Nanyue and Han, until its submission to Han (111 BCE).',
              '自首见记载（前3世纪）起：牂柯江畔西南夷中最大之国，介于南越与汉之间，至前111年降汉。')],
    src='enwiki;ctext;sinoplatonic188', reason='S86 C049')
attr(YL, 'government_type', 'gov.mon', '', -300, -111, sp='circa', nen='A ruler styled marquis (侯) by Han, king from 111 BCE; nothing more specific is attested', nzh='汉称其君为侯，前111年后为王；未见更具体之记载')
add(YL, 'Duotong', '多同', s=-135, e=-135, sp='floruit', ep='floruit', title='title.marquis', alt_en='Marquis of Yelang', alt_zh='夜郎侯', src='enwiki;ctext;sinoplatonic188',
    nen='Received Tang Meng (135 BCE); the Shiji calls him Marquis of Yelang', nzh='前135年接见唐蒙；《史记》称夜郎侯')

DO = newp('dongou', fields={'name_en': "Dong'ou", 'name_zh': '东瓯', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': "Dong'ou"},
    span={'start': '-192', 'end': '-138', 'source': 'enwiki',
          'note_en': 'From the enfeoffment of Zou Yao, a descendant of Goujian of Yue, as King of Donghai by Emperor Hui of Han (192 BCE; enwiki\'s infobox '
                     'gives 191), popularly called Dong\'ou after its capital (Wenzhou). Tested as Minyue was (P00107): its own house, army and wars, '
                     'with nominal submission to Han (I1 not breached). It sided with Wu in the Rebellion of the Seven States, then killed Liu Pi to '
                     'appease Han (154 BCE). Ends 138 BCE: besieged by Minyue and relieved by a Han fleet, the king asked to move his people into '
                     'Han territory between the Yangtze and the Huai and was made Marquis of Guangwu; Minyue took over the land. Evidence tier A (I4 '
                     'v1.24): first contemporary record 192 BCE (the enfeoffment, in the Han records used by the Shiji). Only Wikipedia was read for this record.',
          'note_zh': '自汉惠帝封越王勾践之后驺摇为东海王（前192年；英文维基信息框作前191年）起，以都城（温州）俗称东瓯。与闽越（P00107）同样检验：'
                     '自有王族、军队与征战，名义上臣服于汉（未违I1）。七国之乱附吴，旋杀刘濞以谢汉（前154年）。前138年为闽越所围，汉以舟师救之，'
                     '东瓯王请举国徙江淮之间，封广武侯而止；其地为闽越所据。证据等级A（I4 v1.24）：最早同时代记载为前192年（受封，见《史记》所据汉代记录）。此记载仅据维基百科。'},
    phases=[P(-192, -138, "Kingdom of Dong'ou", '东瓯国', "The whole polity: from Zou Yao's enfeoffment (192 BCE) to the move of the kingdom into Han after the siege of Dong'ou (138 BCE).",
              '政权全期：自驺摇受封（前192年）至东瓯被围后举国内徙（前138年）。')],
    src='enwiki', reason="S86 C050 (as Minyue)")
attr(DO, 'capital', 'place.dongou', 'seat', -192, -138, cert='probable')
attr(DO, 'government_type', 'gov.mon.feudal', '', -192, -138, nen='Kings of the Zou house ruling with Yue lords, enfeoffed by Han', nzh='驺氏王与越人诸君长共治，受汉册封')
attr(DO, 'ethnic_group', 'eth.baiyue', 'ruling', -192, -138)
attr(DO, 'language', 'lang.old_chinese', 'official', -192, -138, cert='probable', nen='Chinese writing for dealings with Han; the Ou language is unrecorded', nzh='与汉往来用汉字；瓯越语无记载')
add(DO, 'Zou Yao', '驺摇', s=-192, ep='unknown', alt_en="King of Donghai", alt_zh='东海王', src='enwiki',
    nen="Made King of Donghai by Han (192 BCE) for his help against Xiang Yu; enwiki gives his reign as 191–185 BCE", nzh='因佐汉击项羽，前192年受封东海王；英文维基作前191—前185年在位')
add(DO, 'Zou Wang', '驺望', e=-138, sp='unknown', alt_en="King of Dong'ou", alt_zh='东瓯王', cert='probable', src='enwiki',
    nen="The king who led his people into Han after the siege (138 BCE) and was made Marquis of Guangwu; a king Zhenfu (185–138 BCE in enwiki's infobox) is not confirmed", nzh='被围后率众内徙、封广武侯之王（前138年）；英文维基信息框所列贞复（前185—前138年）未得证实')
d.add_relation(DO, WHAN, 'vassal_of', start=-192, end=-138, source='enwiki', note_en='Nominal submission; own kings, army and wars (I1 not breached)', note_zh='名义上臣服；自有君主、军队与征战（未违I1）')

# ================================================================== 5. Buyeo (D5)
B494 = SW['D5'] == 'a'
BY_END = 494 if B494 else 346
BY = newp('buyeo', fields={'name_en': 'Buyeo', 'name_zh': '夫余', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Buyeo'},
    span={'start': '-200', 'end': str(BY_END), 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;gardiner2012',
          'note_en': 'A kingdom of the Songnen plain (Jilin and southern Heilongjiang), first named in the Shiji (ch. 129) and dated from about the 2nd '
                     'century BCE; the founding legend of Dongmyeong and the kings of the Samguk sagi (Hae Buru, Geumwa, Daeso) are traditions and not '
                     'entered (I4 case note 2). It sent envoys to Han from 49 CE and raided Lelang (111) and Xuantu (167). The Sanguozhi (ch. 30) gives '
                     'a king with four ga (加) officials named after domestic animals, who ruled the provinces, some 80,000 households and a land about '
                     '2,000 li square; the kings allied with the Gongsun of Liaodong by marriage. The Xianbei under Murong Hui sacked it (285; King Uiryeo '
                     'killed himself); King Uira restored it with Jin help (286, a break of under a year, §3.3a). Former Yan carried off King Hyeon and '
                     '50,000 people (346, or early 347). '
                     + ('The remnant near Nong\'an lived under Goguryeo\'s influence (vassal_of, disputed) until its king surrendered to Goguryeo under '
                        'pressure from the Wuji (494). ' if B494 else
                        'Ends 346 (D5 b): the remnant under Goguryeo\'s influence, whose king surrendered to Goguryeo in 494, is not counted. ')
                     + 'Evidence tier A (I4 v1.24): first contemporary record c. 91 BCE (the Shiji).',
          'note_zh': '松嫩平原（吉林及黑龙江南部）之王国，首见于《史记·货殖列传》，约始于前2世纪；东明建国传说与《三国史记》所载解夫娄、金蛙、带素诸王属传说，不录（I4案例说明2）。'
                     '公元49年起遣使于汉，寇乐浪（111年）、玄菟（167年）。《三国志》卷三十载其王下有马加、牛加、猪加、狗加分主诸道，户八万，方可二千里；其王与辽东公孙氏联姻。'
                     '285年慕容廆攻破之，王依虑自杀；286年王依罗借晋之助复国（中断不足一年，§3.3a）。前燕掳其王玄及部众五万余口（346年，或347年初）。'
                     + ('其后余众居农安一带，受高句丽影响（vassal_of，有争议），至494年为勿吉所迫，其王举国降高句丽。' if B494 else
                        '止于346年（D5 b）：其后受高句丽影响之余众、494年降高句丽之王不计。')
                     + '证据等级A（I4 v1.24）：最早同时代记载约为前91年（《史记》）。'},
    phases=[P(-200, 285, 'Kingdom of Buyeo', '夫余国', 'Long phase: few datable turning points before 285. From its first mention (2nd century BCE): the kingdom of the four ga officials on the Songnen plain, its envoys to Han and its alliance with the Gongsun of Liaodong, until the Xianbei invasion (285).',
              '长阶段：285年以前可确定年代之转折点甚少。自首见记载（前2世纪）起：松嫩平原诸加分治之王国，遣使于汉，与辽东公孙氏联姻，至鲜卑入侵（285年）。'),
            P(285, 346, 'From the Murong invasions', '慕容入侵以后', 'From Murong Hui\'s sack of Buyeo (285): restored by King Uira with Jin help (286), pressed by the Murong and Goguryeo, until Former Yan carried off King Hyeon (346).',
              '自慕容廆攻破夫余（285年）起：王依罗借晋之助复国（286年），受慕容氏与高句丽挤压，至前燕掳王玄（346年）。')]
           + ([P(346, 494, 'Remnant under Goguryeo', '高句丽影响下之余部', 'From Former Yan\'s capture of King Hyeon (346): a small remnant near Nong\'an under Goguryeo\'s influence, until its king surrendered to Goguryeo (494).',
                 '自前燕掳王玄（346年）起：农安一带之余部，受高句丽影响，至494年其王降高句丽。')] if B494 else []),
    src='enwiki;gardiner2012', reason='S86 C054')
d.add_name(BY, 'alternative', 'Puyŏ', '夫余', source='enwiki', note_en='McCune–Reischauer form; Chinese Fuyu', note_zh='马科恩－赖肖尔式拼写；汉语拼音Fuyu')
attr(BY, 'capital', 'place.buyeo', 'seat', -200, 346, sp='circa', cert='disputed', nen='The early royal seat near Jilin City; moved west towards Nong\'an in the 4th century', nzh='早期王城在今吉林市附近；4世纪西迁农安一带')
attr(BY, 'government_type', 'gov.mon.feudal', '', -200, BY_END, sp='circa', nen='A king with the four ga (加) lords ruling the provinces (Sanguozhi ch. 30)', nzh='王下诸加分主诸道（《三国志》卷三十）')
attr(BY, 'ethnic_group', 'eth.yemaek', 'ruling', -200, BY_END, sp='circa', cert='probable')
attr(BY, 'ethnic_group', 'eth.yemaek', 'predominant', -200, BY_END, primary='false', sp='circa', cert='probable', src='enwiki;gardiner2012', nen='No share is recorded; the Sanguozhi describes one people', nzh='无比例记载；《三国志》所述为一族')
for en, zh, s, e, sp_, ep_, nen, nzh, src in [
        ('Butae', '夫台', 167, 167, 'floruit', 'floruit', 'Attacked Xuantu commandery and was defeated (167; Hou Hanshu)', '寇玄菟，败（167年；《后汉书》）', 'enwiki'),
        ('Wigutae', '尉仇台', 190, '', 'circa', 'unknown', 'Married a kinswoman of Gongsun Du of Liaodong (Sanguozhi ch. 30); a crown prince of this name visited Luoyang in 120', '娶辽东公孙度宗女（《三国志》卷三十）；120年有嗣子同名诣阙', 'enwiki;gardiner2012'),
        ('Maryeo', '麻余', 245, 245, 'floruit', 'floruit', 'Illegitimate son of King Ganwigeo (who is otherwise unrecorded), raised by the ga lords; under him the official Wigeo directed the state and received the Wei army in the Zhengshi era (c. 245; Sanguozhi ch. 30)', '简位居王之孽子（简位居别无事迹），诸加共立；大使位居主国事，正始中迎魏军（约245年；《三国志》卷三十）', 'enwiki;gardiner2012'),
        ('Uiryeo', '依虑', '', 285, 'unknown', '', 'Came to the throne aged six; killed himself when Murong Hui sacked Buyeo (285)', '六岁即位；285年慕容廆破夫余，自杀', 'enwiki'),
        ('Uira', '依罗', 286, '', '', 'unknown', 'Restored the kingdom with the help of Emperor Wu of Jin (286)', '借晋武帝之助复国（286年）', 'enwiki'),
        ('Hyeon', '玄', '', 346, 'unknown', '', 'Carried off with 50,000 people by Former Yan (346, or early 347) and made a general and son-in-law of Murong Huang', '与部众五万余口为前燕所掳（346年或347年初），慕容皝以为镇军将军，妻以女', 'enwiki;zztj_ws')]:
    add(BY, en, zh, s=s, e=e, sp=sp_ if s != '' else ('unknown' if sp_ == 'unknown' else ''), ep=ep_, alt_en=f'King {en}', alt_zh=f'{zh}王', src=src, nen=nen, nzh=nzh)
if B494:
    d.add_relation(BY, GOGURYEO, 'vassal_of', start=346, end=494, certainty='disputed', source='enwiki',
                   note_en='The remnant lived under Goguryeo\'s influence; the terms are not recorded', note_zh='余部受高句丽影响；具体关系无记载')
    d.add_relation(BY, GOGURYEO, 'succeeded_by', start=494, source='enwiki;samguksagi_ws')

# ================================================================== 6. Yamatai (I6 F3 in the Wa system, D5 of S86)
YM = newp('yamatai', fields={'name_en': 'Yamatai', 'name_zh': '邪马台国', 'present_day_codes': 'JPN', 'evidence_tier': 'A', 'enwiki': 'Yamatai'},
    span={'start': '180', 'end': '266', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;britannica',
          'note_en': 'The Wa state of Queen Himiko, set up after the Wa wars of the later 2nd century (in the reigns of Emperors Huan and Ling of Han, '
                     '146–189, by the Hou Hanshu); about thirty Wa states maintained relations with Wei through it (Wei zhi). It passes the I6 F3 '
                     'hegemony route in the Wa system of over a hundred statelets (S86 D5): Himiko held them for more than 25 years. Envoys to Wei from '
                     '238 or 239, which gave her the title "Queen of Wa, Friend of Wei" and a gold seal (a nominal tie, I1 not breached); war with Kunu '
                     '(c. 247); after her death (c. 248) a king was rejected and the girl Iyo (Toyo) restored order; her envoys went to Jin in 266, '
                     'after which the records cease (the stored end is the last record). Britannica: Himiko ruled a confederation of more than 30 states; '
                     'the Wei zhi reports ranks, taxes and markets. Its location (northern Kyushu or Kinai) is disputed, so no capital row is stored; '
                     'its relation to the Yamato Kingship (P00160) is unresolved and not recorded. Evidence tier A (I4 v1.24): first contemporary record '
                     '238/239 (the Wei court records used by the Wei zhi), borderline (within 25 years after the midpoint) and decided by the Wei envoys\' '
                     'own report of Himiko\'s reign (I4 rule 3).',
          'note_zh': '卑弥呼女王之倭国，立于2世纪后半倭国大乱之后（据《后汉书》，在汉桓、灵之间，146—189年）；倭三十国经由其与魏通使（《魏志》）。'
                     '依I6 F3霸权途径，于百余倭国之体系中入选（S86 D5）：卑弥呼统率诸国逾25年。238或239年遣使于魏，受“亲魏倭王”号与金印（名义关系，未违I1）；'
                     '约247年与狗奴国交战；卑弥呼死（约248年）后立男王而国人不服，复立宗女壹与（台与），国中遂定；266年遣使于晋，此后史载中断（所录止年为最后记载）。'
                     '大英百科：卑弥呼统率三十余国之联盟；《魏志》载其有尊卑、租赋与市。其地望（九州北部或畿内）有争议，故不录都城；与大和王权（P00160）之关系未定，不录。'
                     '证据等级A（I4 v1.24）：最早同时代记载为238/239年（《魏志》所据魏廷记录），属临界（中点后25年内），据魏使对卑弥呼统治之亲见报告判定（I4规则3）。'},
    phases=[P(180, 266, 'Queens Himiko and Iyo', '卑弥呼与壹与时期', 'The whole polity. From Himiko\'s enthronement after the Wa wars (c. 180): the confederation of some thirty Wa states, its envoys to Wei (from 238) and Jin (266), the war with Kunu and the succession of Iyo.',
              '政权全期。自倭国大乱后卑弥呼即位（约180年）起：倭三十余国之联盟，遣使于魏（238年起）、晋（266年），与狗奴国之战，壹与继位。')],
    src='enwiki;britannica', reason='S86 C051 (I6 F3, S86 D5)')
attr(YM, 'government_type', 'gov.mon', '', 180, 266, sp='circa', ep='circa', nen='A queen who "occupied herself with magic and sorcery", with her brother assisting in government, and an inspector over the northern states at Ito (Wei zhi)', nzh='女王“事鬼道，能惑众”，有男弟佐治国，于伊都国置一大率检察诸国（《魏志》）')
attr(YM, 'ethnic_group', 'eth.wa', 'ruling', 180, 266, sp='circa', ep='circa')
add(YM, 'Himiko', '卑弥呼', s=180, e=248, sp='circa', ep='circa', title='title.queen', alt_en='Queen of Wa, Friend of Wei', alt_zh='亲魏倭王', src='enwiki;britannica',
    nen='Made queen after the Wa wars; titled by Wei (239); died c. 248, when a king briefly succeeded and was rejected (he is not named)', nzh='倭国大乱后共立为王；239年受魏封号；约248年卒，继立之男王国人不服（史失其名）')
add(YM, 'Iyo', '壹与', s=248, ep='unknown', sp='circa', title='title.queen', alt_en='Toyo', alt_zh='台与', src='enwiki',
    nen='A relative of Himiko made queen at thirteen; her envoys went to Wei and, probably, to Jin (266)', nzh='卑弥呼宗女，十三岁立为王；遣使于魏，或于266年遣使于晋')
d.add_relation(YM, WEI, 'vassal_of', start=239, end=265, source='enwiki;britannica', note_en='The title "Queen of Wa, Friend of Wei" and tribute (a nominal tie)', note_zh='受“亲魏倭王”号并朝贡（名义关系）')
y = d.spans(YAMATO)[0]
d.set_span(YAMATO, 1, source=y['source'],
           note_en=y['note_en'].replace("Himiko's Yamatai (envoys to Wei 239–266) is a G1 candidate (S86 C051): if it lay in Kinai it may be the same polity, to be settled there.",
                                        f"Himiko's Yamatai (envoys to Wei 239–266) is {YM} (S103), a separate polity: its location is disputed, and no relation is recorded."),
           note_zh=y['note_zh'].replace('卑弥呼之邪马台国（239—266年遣使魏晋）为G1候选（S86 C051）：若在畿内，或即同一政权，届时再定。',
                                        f'卑弥呼之邪马台国（239—266年遣使魏晋）见{YM}（S103），另为一政权：其地望有争议，不录关系。'))

# ================================================================== 7. late-Han regimes: Zhong (Yuan Shu), Yan (Gongsun) (D3)
ZH = newp('zhong', fields={'name_en': 'Zhong', 'name_zh': '仲', 'present_day_codes': 'CHN', 'founder_en': 'Yuan Shu', 'founder_zh': '袁术', 'evidence_tier': 'A'},
    span={'start': '197', 'end': '199', 'source': 'enwiki',
          'note_en': 'From Yuan Shu\'s proclamation of himself as emperor of a new dynasty, Zhong (仲, "Zhongjia"), at Shouchun (early 197), citing omens and '
                     'his possession of the imperial seal; he held Huainan (the Jiujiang and Lujiang commanderies) with ministers of his own (I3: a '
                     'proclaimed state holding territory for about two years, S86 D1 a). Defeated by Lü Bu and Cao Cao and abandoned by Sun Ce, he died '
                     'at Shouchun in the 6th month of Jian\'an 4 (July or August 199), and his followers dispersed. His earlier rule as a Han warlord '
                     '(from 189) is not counted: late-Han governors are not polities unless they proclaim a state. Evidence tier A (I4 v1.24): first '
                     'contemporary record 197 (the Han and Wei records used by the Sanguozhi and Hou Hanshu). Only Wikipedia was read for this record.',
          'note_zh': '自袁术据寿春称帝、建号“仲家”（197年初）起，其以谶纬及得传国玺为据；据有淮南（九江、庐江等郡），自置公卿（I3：称国并据有领土约两年，S86 D1 a）。'
                     '为吕布、曹操所败，孙策亦与之绝，建安四年六月（199年7或8月）卒于寿春，部众离散。此前其为汉末军阀（189年起）不计：汉末州郡长吏除非称国，不作政权。'
                     '证据等级A（I4 v1.24）：最早同时代记载为197年（《三国志》《后汉书》所据汉魏记录）。此记载仅据维基百科。'},
    phases=[P(197, 199, 'Reign of Yuan Shu', '袁术称帝时期', 'Short phase: the whole polity. From Yuan Shu\'s proclamation at Shouchun (197): defeats by Lü Bu and Cao Cao and famine in Huainan, until his death (199).',
              '短阶段：政权全期。自袁术寿春称帝（197年）起：为吕布、曹操所败，淮南饥荒，至其卒（199年）。')],
    src='enwiki', reason='S86 C065 (D1 a: I3)')
d.add_name(ZH, 'official', 'Zhongjia', '仲家', start=197, end=199, source='enwiki', note_en='The dynastic name taken by Yuan Shu', note_zh='袁术所建国号')
attr(ZH, 'capital', 'place.shouchun', 'seat', 197, 199)
attr(ZH, 'government_type', 'gov.mon.absolute', '', 197, 199, nen='An emperor with Han-style ministers', nzh='皇帝仿汉制设公卿')
for att, val, role in [('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.old_chinese', 'official'), ('religion', 'rel.chinese_folk_religion', 'official'), ('ideology', 'ideo.confucianism', 'official')]:
    attr(ZH, att, val, role, 197, 199)
add(ZH, 'Yuan Shu', '袁术', s=197, e=199, title='title.emperor', alt_en='Emperor of Zhong', alt_zh='仲家皇帝', src='enwiki',
    nen='Courtesy name Gonglu; proclaimed himself emperor at Shouchun (197); died there in the 6th month of Jian\'an 4 (199)', nzh='字公路；197年于寿春称帝；建安四年六月卒于寿春')

GSB = SW['D3'] == 'b'
GS0 = 190 if GSB else 237
GS = newp('gongsun', fields={'name_en': 'Yan', 'name_zh': '燕', 'qualifier_en': 'Gongsun', 'qualifier_zh': '公孙氏', 'present_day_codes': 'CHN;PRK',
                             'founder_en': 'Gongsun Du' if GSB else 'Gongsun Yuan', 'founder_zh': '公孙度' if GSB else '公孙渊', 'evidence_tier': 'A', 'enwiki': 'Yan (Three Kingdoms)'},
    span={'start': str(GS0), 'end': '238', 'source': 'enwiki',
          'note_en': ('From Gongsun Du\'s seizure of Liaodong (190): he styled himself Marquis of Liaodong and Governor of Ping province, set up altars to '
                      'Heaven and Earth and ruled the commanderies of Liaodong, Xuantu and Lelang (later with Daifang) in his own right under nominal Han '
                      'and Wei titles (D3 b). His grandson Gongsun Yuan proclaimed himself King of Yan (237). ' if GSB else
                      'From Gongsun Yuan\'s proclamation of himself as King of Yan (237), with an era name (Shaohan) and officials of his own, in alliance '
                      'with Wu (I3: a proclaimed state holding territory for about a year, S86 D1 a). Nominal start: 190 (Gongsun Du\'s seizure of '
                      'Liaodong; the Gongsun ruled Liaodong, Xuantu, Lelang and Daifang autonomously under Han and Wei titles, but proclaimed no state '
                      'before 237, D3 a). ')
                     + 'Ends 238, when Sima Yi took Xiangping (siege from the 8th month of Jingchu 2) and killed Gongsun Yuan and his son. Codes: CHN first '
                     '(Xiangping, Liaodong); PRK for Lelang and Daifang. Evidence tier A (I4 v1.24): first contemporary record ' + str(GS0) +
                     ' (the Wei records used by the Sanguozhi). Only Wikipedia was read for this record.',
          'note_zh': ('自公孙度据辽东（190年）起：自立为辽东侯、平州牧，设坛祭天地，以汉、魏名义官号实自主辽东、玄菟、乐浪（后增带方）诸郡（D3 b）。其孙公孙渊于237年自立为燕王。' if GSB else
                      '自公孙渊自立为燕王（237年）起，改元绍汉，自置百官，与吴结盟（I3：称国并据有领土约一年，S86 D1 a）。名义起始：190年（公孙度据辽东；公孙氏以汉、魏官号'
                      '自主辽东、玄菟、乐浪、带方，然237年前未尝称国，D3 a）。')
                     + '238年司马懿攻拔襄平（景初二年八月围城），斩公孙渊父子而止。代码：CHN在前（襄平，辽东）；PRK为乐浪、带方。证据等级A（I4 v1.24）：最早同时代记载为'
                     + str(GS0) + '年（《三国志》所据魏国记录）。此记载仅据维基百科。'},
    phases=([P(190, 237, 'Gongsun rule in Liaodong', '公孙氏据辽东时期', 'From Gongsun Du\'s seizure of Liaodong (190): three generations of autonomous rule under nominal Han and Wei titles, with Daifang created and wars with Goguryeo, until Gongsun Yuan\'s proclamation (237).',
                '自公孙度据辽东（190年）起：祖孙三代以汉、魏名义官号自主统治，置带方郡，与高句丽交战，至公孙渊称王（237年）。')] if GSB else [])
           + [P(237, 238, 'Kingdom of Yan', '燕国', 'Short phase: ' + ('a mandatory length exception, the proclaimed kingdom' if GSB else 'the whole polity') + '. From Gongsun Yuan\'s proclamation as King of Yan (237) to Sima Yi\'s capture of Xiangping (238).',
                 '短阶段：' + ('称王之国' if GSB else '政权全期') + '。自公孙渊称燕王（237年）至司马懿攻拔襄平（238年）。')],
    src='enwiki', reason='S86 C066 (D3 ' + SW['D3'] + ')')
d.add_name(GS, 'historiographic', 'Gongsun regime of Liaodong', '辽东公孙氏政权', source='zhwiki', note_en='Chinese historiographic name for the Gongsun family\'s rule (190–238)', note_zh='中国史学对公孙氏统治（190—238年）之称')
attr(GS, 'capital', 'place.xiangping', 'seat', GS0, 238)
attr(GS, 'government_type', 'gov.mon.absolute', '', GS0, 238, nen='A king with officials and an era name of his own' if not GSB else 'Hereditary governors ruling as marquises, then a king', nzh='自置百官、自建年号之王' if not GSB else '世袭长吏以侯自居，后称王')
for att, val, role in [('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.old_chinese', 'official'), ('religion', 'rel.chinese_folk_religion', 'official'), ('ideology', 'ideo.confucianism', 'official')]:
    attr(GS, att, val, role, GS0, 238)
if GSB:
    add(GS, 'Gongsun Du', '公孙度', s=190, e=204, title='title.marquis', alt_en='Marquis of Liaodong', alt_zh='辽东侯', src='enwiki', nen='Styled himself Marquis of Liaodong and Governor of Ping province (190)', nzh='190年自立为辽东侯、平州牧')
    add(GS, 'Gongsun Kang', '公孙康', s=204, e=221, ep='circa', title='title.marquis', alt_en='Marquis of Xiangping', alt_zh='襄平侯', src='enwiki', nen='Son of Du; created the Daifang commandery; sent Yuan Shang\'s head to Cao Cao (207)', nzh='公孙度之子；置带方郡；207年斩送袁尚首级于曹操')
    add(GS, 'Gongsun Gong', '公孙恭', s=221, e=228, sp='circa', title='title.marquis', alt_en='Marquis of Pingguo', alt_zh='平郭侯', src='enwiki', nen='Brother of Kang; deposed by his nephew Yuan (228)', nzh='公孙康之弟；228年为侄公孙渊所废')
    add(GS, 'Gongsun Yuan', '公孙渊', s=228, e=237, title='title.marquis', alt_en='Duke of Lelang', alt_zh='乐浪公', src='enwiki', nen='Administrator of Liaodong under Wei (228); made Duke of Lelang by Wei (233)', nzh='228年为魏辽东太守；233年受魏封乐浪公')
add(GS, 'Gongsun Yuan', '公孙渊', s=237, e=238, title='title.king_wang', alt_en='King of Yan', alt_zh='燕王', src='enwiki',
    nen='Courtesy name Wenyi; proclaimed himself King of Yan (237); killed after the fall of Xiangping (c. September 238)', nzh='字文懿；237年自立为燕王；襄平陷落后被杀（约238年9月）')

# ================================================================== 8. Donghu (D4)
DH = None
if SW['D4'] == 'a':
    DH = newp('donghu', fields={'name_en': 'Donghu', 'name_zh': '东胡', 'present_day_codes': 'CHN', 'evidence_tier': 'B', 'enwiki': 'Donghu people'},
        span={'start': '-300', 'end': '-206', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki',
              'note_en': 'A confederation of nomadic peoples north of Yan and Zhao (eastern Inner Mongolia and western Liaoning), counted from its first record '
                         'as a power: the Yan general Qin Kai, once a hostage among the Donghu, defeated them and drove them back "over a thousand li" (c. 300 '
                         'BCE; Shiji ch. 110). The Shiji mentions Donghu peoples in the 7th century BCE and Zhao\'s wars with them (273 and 265 BCE); before '
                         'Modu the Donghu were "strong" and their king demanded a horse, a consort and the border wasteland from the Xiongnu. Ends 206 BCE, '
                         'when Modu Chanyu destroyed the Donghu king and took his people and herds (the Wuhuan and Xianbei descend from them). A tribal '
                         'confederation under a king (gov.confed.tribal), as Tanshihuai\'s Xianbei (P01398). Evidence tier B (I4 v1.24): no contemporary '
                         'written record; the Shiji (c. 100 BCE) is the source, with the Upper Xiajiadian and related cultures as archaeological context. '
                         'Only Wikipedia was read for this record.',
              'note_zh': '燕、赵以北（内蒙古东部与辽宁西部）游牧诸部之联盟，自其以强部首见于记载时起算：燕将秦开曾质于东胡，归而袭破之，东胡却千余里（约前300年；《史记·匈奴列传》）。'
                         '《史记》载前7世纪已有东胡，赵于前273、前265年与之交战；冒顿以前“东胡强”，其王向匈奴索千里马、阏氏与瓯脱弃地。前206年冒顿单于灭东胡王，'
                         '虏其民众畜产而止（乌桓、鲜卑为其后裔）。为一王统率之部落联盟（gov.confed.tribal），同檀石槐之鲜卑（P01398）。'
                         '证据等级B（I4 v1.24）：无同时代文字记载；据《史记》（约前100年），以夏家店上层等文化为考古背景。此记载仅据维基百科。'},
        phases=[P(-300, -206, 'Donghu confederation', '东胡联盟', 'The whole polity. From Qin Kai\'s defeat of the Donghu (c. 300 BCE): wars with Yan and Zhao and dominance over the early Xiongnu, until Modu destroyed them (206 BCE).',
                  '政权全期。自秦开破东胡（约前300年）起：与燕、赵交战，凌驾早期匈奴，至前206年为冒顿所灭。')],
        src='enwiki', reason='S86 C021 (D4 a)')
    d.add_name(DH, 'alternative', 'Eastern Hu', '东胡', source='enwiki')
    attr(DH, 'government_type', 'gov.confed.tribal', '', -300, -206, sp='circa', nen='A king over a confederation of nomadic peoples', nzh='一王统率之游牧部落联盟')
    attr(DH, 'ethnic_group', 'eth.donghu', 'ruling', -300, -206, sp='circa')
    d.add_relation(DH, XIONGNU, 'succeeded_by', start=-206, source='enwiki', note_en='Conquered by Modu Chanyu', note_zh='为冒顿单于所灭')

# ================================================================== 9. exclusions (standards §2a; S86 screen)
X(name_en='Zhang Chu', name_zh='张楚', start=-209, end=-208, outcome='i3', related_polity_id=CHU, source='enwiki;ctext',
  reason_en='Chen Sheng\'s kingdom, proclaimed at Chen in the 7th month of the 1st year of the Second Emperor (209 BCE); he died in the 12th month '
            '(Shiji ch. 16, month table): about six months, under the I3 year',
  reason_zh='陈胜于秦二世元年七月起兵，据陈称王；十二月死（《史记·秦楚之际月表》）：约六个月，不足I3所需约一年')
X(name_en='Na (Wa)', name_zh='奴国', start=57, end=107, outcome='filter', related_polity_id=YAMATO, source='enwiki;britannica',
  reason_en='One of the more than 100 Wa statelets (Han gold seal of 57; Britannica: the "state of Nu" on Hakata Bay); no dependants shown (I6 F3, S86 D5)',
  reason_zh='百余倭国之一（57年汉赐金印；大英百科：博多湾之“奴国”）；未见统率他国（I6 F3，S86 D5）')
X(name_en='Kunu (Wa)', name_zh='狗奴国', start=247, end=248, start_precision='circa', end_precision='circa', outcome='filter', related_polity_id=YM, source='enwiki',
  reason_en='A Wa statelet at war with Himiko\'s Yamatai (c. 247, Wei zhi); no dependants shown (I6 F3, S86 D5)',
  reason_zh='与卑弥呼之邪马台国交战之倭国（约247年，《魏志》）；未见统率他国（I6 F3，S86 D5）')
X(name_en='Korean Jin', name_zh='辰国', start=-197, end=-92, start_precision='circa', end_precision='circa', outcome='i4', related_polity_id=WIMAN, source='enwiki',
  reason_en='Known only as a name: the Shiji (ch. 115) says Wiman Joseon blocked the envoys of Jin (or "the many states") to Han, and the Sanguozhi '
            'calls Jinhan the old state of Jin; no ruler, centre or institutions are recorded, so neither tier A/B nor tier C can be shown. '
            'Cliopatria draws it (197–92 BCE)',
  reason_zh='仅存其名：《史记》卷一百一十五载卫满朝鲜阻辰国（或作“众国”）使者通汉，《三国志》称辰韩为古之辰国；无君主、中心或制度之记载，'
            '既不能证为A/B级，亦不能证为C级。Cliopatria绘有其范围（前197—前92年）')
X(name_en='Hanzhong (Zhang Lu)', name_zh='汉中（张鲁）', start=191, end=215, outcome='i3', related_polity_id=EHAN, source='enwiki',
  reason_en='Zhang Lu\'s Celestial Masters ruled Hanzhong de facto from the 190s, but he proclaimed no state: he declined the title King of Hanning and '
            'held Han offices (Commandant Who Pacifies the People, Administrator of Hanning) until he surrendered to Cao Cao (215). I3 needs a '
            'proclaimed or recognised state',
  reason_zh='张鲁五斗米道自190年代实际统治汉中，然未尝称国：辞汉宁王之议，受汉官号（镇民中郎将、领汉宁太守），至215年降曹操。I3须有称国或被承认为国')
if SW['D1'] in ('a', 'c'):
    X(name_en='Sanxingdui', name_zh='三星堆', start=-1700, end=-1150, start_precision='circa', end_precision='circa', outcome='i4', related_polity_id=SHU, source='enwiki',
      reason_en='Tier C test (T-C1–T-C7) not met: the walled city of 3.6 km² and the primacy on the Chengdu plain are shown, but central administration '
                '(seals, standard weights, storage) is not yet published; its link with the later Shu state is not demonstrated (S103 D1)',
      reason_zh='未达C级标准（T-C1—T-C7）：3.6平方公里城址及其成都平原首位地位已证，然中央管理（印章、标准衡器、仓储）尚未发表；与后来蜀国之联系未得证明（S103 D1）')
if SW['D1'] == 'a':
    X(name_en='Shimao', name_zh='石峁', start=-2300, end=-1800, start_precision='circa', end_precision='circa', outcome='i4', source='enwiki;jaang2018',
      reason_en='Tier C test (T-C1–T-C7) not met: a four-level hierarchy and the stone city of about 400 ha with the Huangchengtai palace centre are shown '
                '(Jaang et al. 2018), but the evidence of central administration is craft production in the palace centre, not seals, standard weights '
                'or storage (S103 D1; to reopen if storage or records are published)',
      reason_zh='未达C级标准（T-C1—T-C7）：四级聚落层级与约400公顷石城及皇城台宫殿中心已证（Jaang等2018年），然中央管理之证据为宫殿中心之手工业，'
                '而非印章、标准衡器或仓储（S103 D1；若发表仓储或文书证据可重议）')
if SW['D4'] == 'b':
    X(name_en='Donghu', name_zh='东胡', start=-300, end=-206, start_precision='circa', outcome='non_polity', related_polity_id=XIONGNU, source='enwiki',
      reason_en='A people known from the Shiji; a king is named only at their destruction by Modu (206 BCE), and no centre, ruler list or institutions '
                'show a continuing state (S103 D4 b)',
      reason_zh='见于《史记》之族群；仅于冒顿灭之（前206年）时称其王，无中心、王统或制度显示其为延续之国家（S103 D4 b）')

# ================================================================== 10. events (§4a)
for eid, pid, role, mk, nen, nzh in [
        ('E00038', BA, 'party', 'end', 'Qin turned on its ally after conquering Shu and captured the Ba king', '秦灭蜀后转攻其盟友，执巴王'),
        ('E00038', SHU, 'party', 'end', 'The twelfth Kaiming king was defeated and killed at Wuyang', '开明十二世兵败，死于武阳'),
        ('E00162', GJ, 'party', 'end', 'King Jun was driven out by Wiman and fled south', '准王为卫满所逐，南奔'),
        ('E00156', DO, 'party', 'end', 'After the siege the king moved his people into Han territory', '被围之后，东瓯王举国内徙'),
        ('E00153', YL, 'affected', 'end', 'After the fall of Nanyue, Yelang submitted and became the Zangke commandery', '南越亡后夜郎入朝，以其地为牂柯郡'),
        ('E00200', GS, 'party', 'end', 'Sima Yi took Xiangping and killed Gongsun Yuan', '司马懿攻拔襄平，斩公孙渊')] + (
        [('E00160', DH, 'party', 'end', 'Modu destroyed the Donghu king and took his people and herds', '冒顿灭东胡王，虏其民众畜产')] if DH else []):
    d.link_event(eid, pid, role, mk, nen, nzh, source='enwiki')
ev('Han conquest of Dian', '汉灭滇', 'evt.invasion', -109, -109, [(DN, 'party', 'end'), (WHAN, 'party')],
   'Han troops from Ba and Shu destroyed the Laojin and Mimo; the king of Dian surrendered, received a gold seal and his land became the Yizhou commandery.',
   '汉发巴蜀兵击灭劳浸、靡莫，滇王举国降，受金印，以其地为益州郡。', src='enwiki;ctext')
ev('Gojoseon–Yan War', '燕伐古朝鲜', 'evt.war', -300, -282, [(GJ, 'party'), (YANS, 'party')],
   'The Yan general Qin Kai attacked Gojoseon and took about 2,000 li of its western lands, where Yan set up the Liaodong commanderies.',
   '燕将秦开攻古朝鲜，取其西方二千余里，燕于其地置辽东诸郡。', src='enwiki', start_precision='circa', end_precision='circa', certainty='disputed')
ev('Xianbei invasion of Buyeo', '慕容廆攻夫余', 'evt.invasion', 285, 285, [(BY, 'party', 'phase')],
   'Murong Hui\'s Xianbei sacked the Buyeo capital and carried off about 10,000 people; King Uiryeo killed himself, and Uira restored the kingdom with Jin help (286).',
   '慕容廆率鲜卑攻破夫余王城，掳万余口；王依虑自杀，依罗借晋之助复国（286年）。', src='enwiki')
ev('Former Yan conquest of Buyeo', '前燕袭夫余', 'evt.invasion', 346, 346, [(BY, 'party', 'phase' if B494 else 'end'), (FYAN, 'party')],
   'Murong Huang sent Murong Jun and Murong Ke with 17,000 cavalry; they took Buyeo and carried off King Hyeon and 50,000 people (346, or early 347).',
   '慕容皝遣慕容儁、慕容恪率骑一万七千袭夫余，拔之，掳其王玄及部众五万余口（346年或347年初）。', src='enwiki;zztj_ws')
if B494:
    ev('Surrender of Buyeo to Goguryeo', '夫余降高句丽', 'evt.annexation', 494, 494, [(BY, 'affected', 'end'), (GOGURYEO, 'party')],
       'Pressed by the Wuji (Mohe), the king of Buyeo surrendered his state to Goguryeo with his family (Samguk sagi).',
       '夫余为勿吉所逐，其王携妻孥举国降高句丽（《三国史记》）。', src='enwiki;samguksagi_ws')
ev('Civil War of Wa', '倭国大乱', 'evt.civil_war', 146, 189, [(YM, 'party', 'start')],
   'Wars among the Wa states in the reigns of Emperors Huan and Ling of Han; they ended when the states made Himiko their queen.',
   '汉桓、灵之间倭国相攻伐，历年无主；诸国共立卑弥呼为王而止。', src='enwiki;britannica', start_precision='circa', end_precision='circa', certainty='disputed')
ev('Gongsun Yuan\'s proclamation of Yan', '公孙渊称燕王', 'evt.independence', 237, 237, [(GS, 'party', 'phase' if GSB else 'start'), (WEI, 'affected')],
   'Gongsun Yuan rejected Wei\'s summons, proclaimed himself King of Yan with the era name Shaohan and sought help from Wu and the Xianbei.',
   '公孙渊拒魏征召，自立为燕王，改元绍汉，求援于吴与鲜卑。', src='enwiki')

# ================================================================== 11. measures (§7b): one row per phase
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'
M(ids(LZ)[0], 10, -2600, 'estimate', 'renfrew_liu2018', 'disputed', 0.05, -2600, 'estimate', 'renfrew_liu2018', 'disputed',
  'Estimate: the Liangzhu centre and its hinterland on the Hangjiahu plain (about 10 thousand km²), not the whole culture area of the Lake Tai region (about 36 thousand km²). ' + DENS_N,
  '估计：良渚中心及其杭嘉湖平原腹地（约1万平方公里），不含太湖地区之整个文化区（约3.6万平方公里）。' + DENS_Z)
M(ids(TS)[0], 3, -2100, 'estimate', 'pankenier2008', 'disputed', 0.03, -2100, 'estimate', 'pankenier2008', 'disputed',
  'Estimate: the southern Linfen basin under the Taosi centre (about 3 thousand km²). ' + DENS_N, '估计：陶寺中心所辖临汾盆地南部（约3000平方公里）。' + DENS_Z)
if SM:
    M(ids(SM)[0], 5, -2000, 'estimate', 'jaang2018', 'disputed', 0.03, -2000, 'estimate', 'jaang2018', 'disputed',
      'Estimate: the Shimao centre and its satellite settlements in the Tuwei valley (about 5 thousand km²). ' + DENS_N, '估计：石峁中心及秃尾河流域之卫星聚落（约5000平方公里）。' + DENS_Z)
if SX:
    M(ids(SX)[0], 10, -1300, 'estimate', 'enwiki', 'disputed', 0.05, -1300, 'estimate', 'enwiki', 'disputed',
      'Estimate: the Chengdu plain (about 10 thousand km²). ' + DENS_N, '估计：成都平原（约1万平方公里）。' + DENS_Z)
M(ids(BA)[0], 130, -400, 'estimate', 'enwiki', 'disputed', 0.5, -400, 'estimate', 'ctext', 'disputed',
  'Estimate: eastern Sichuan and Chongqing, the later Ba commandery (about modern Chongqing with Dazhou, Nanchong, Bazhong and Guang\'an, some 130 thousand km²); Ba\'s eastern lands were lost to Chu over time. Population estimate: the later Ba commandery registered 1,086,049 people in 140 CE (Hou Hanshu, treatise on commanderies); Ba itself had fewer; any credible value gives D.',
  '估计：川东与重庆，即后来之巴郡（约当今重庆及达州、南充、巴中、广安，约13万平方公里）；巴之东境渐为楚所夺。人口估计：后来之巴郡于140年著籍1,086,049口（《后汉书·郡国志》）；巴国时更少；一切可信数值均为D。')
M(ids(SHU)[0], 86, -350, 'estimate', 'enwiki', 'disputed', 1, -350, 'estimate', 'ctext', 'disputed',
  'Estimate: the Chengdu plain and the western Sichuan basin (about modern Chengdu, Deyang, Mianyang, Meishan, Leshan, Ya\'an, Ziyang and Suining, some 86 thousand km²). Population estimate: the later Shu commandery registered 1,350,476 people in 140 CE (Hou Hanshu, treatise on commanderies), after four centuries of settlement; any credible value is under 3 million (D).',
  '估计：成都平原与四川盆地西部（约当今成都、德阳、绵阳、眉山、乐山、雅安、资阳、遂宁，约8.6万平方公里）。人口估计：后来之蜀郡于140年著籍1,350,476口（《后汉书·郡国志》），已历四百年开发；一切可信数值均低于300万（D）。')
M(ids(GJ)[0], 60, -300, 'estimate', 'enwiki', 'disputed', 0.25, -300, 'estimate', 'enwiki', 'disputed',
  'Estimate: north-western Korea with an uncertain share of Liaodong before Qin Kai\'s campaign (about 60 thousand km²; the share in Liaodong could raise it towards 100). ' + DENS_N,
  '估计：朝鲜半岛西北部及秦开以前不确定之辽东部分（约6万平方公里；若辽东部分较大，或近10万）。' + DENS_Z)
M(ids(DN)[0], 36, -150, 'estimate', 'enwiki', 'probable', 0.3, -150, 'estimate', 'enwiki;ctext', 'disputed',
  'Estimate: the Lake Dian basin of central Yunnan (about modern Kunming and Yuxi, some 36 thousand km²). Population estimate: the king had "tens of thousands" of troops (Shiji ch. 116). ' + DENS_N,
  '估计：滇中滇池盆地（约当今昆明、玉溪，约3.6万平方公里）。人口估计：滇王有兵数万（《史记·西南夷列传》）。' + DENS_Z)
M(ids(YL)[0], 63, -150, 'estimate', 'enwiki', 'disputed', 0.5, -150, 'estimate', 'enwiki;ctext', 'disputed',
  'Estimate: western Guizhou on the Beipan (Zangke) river (about modern Anshun, Liupanshui, Qianxinan and Bijie, some 63 thousand km²); its exact extent is disputed. Population estimate: "over 100,000 crack troops" were claimed for it (Shiji ch. 116). ' + DENS_N,
  '估计：贵州西部北盘江（牂柯江）流域（约当今安顺、六盘水、黔西南、毕节，约6.3万平方公里）；其确切范围有争议。人口估计：称有“精兵十余万”（《史记·西南夷列传》）。' + DENS_Z)
M(ids(DO)[0], 39, -150, 'estimate', 'enwiki', 'probable', 0.05, -150, 'estimate', 'enwiki', 'disputed',
  'Estimate: southern Zhejiang (about modern Wenzhou, Taizhou and Lishui, some 39 thousand km²), the lands Minyue took after 138 BCE (P00107). ' + DENS_N,
  '估计：浙江南部（约当今温州、台州、丽水，约3.9万平方公里），即前138年后为闽越所据之地（P00107）。' + DENS_Z)
BYP = ids(BY)
M(BYP[0], 187, 200, 'estimate', 'enwiki;gardiner2012', 'disputed', 0.4, 240, 'derived', 'gardiner2012', 'probable',
  'Estimate: the Songnen plain, about modern Jilin province (187 thousand km²), against the Sanguozhi\'s "about 2,000 li square". Population derived: 80,000 households (Sanguozhi ch. 30) × 5 persons = 0.4 M.',
  '估计：松嫩平原，约当今吉林省（18.7万平方公里），参照《三国志》“方可二千里”。人口推算：户八万（《三国志》卷三十）×每户5人＝40万。')
M(BYP[1], 120, 300, 'estimate', 'enwiki', 'disputed', 0.35, 300, 'estimate', 'enwiki;gardiner2012', 'disputed',
  'Estimate: the kingdom after the Murong sack, reduced and moving west towards Nong\'an (about 120 thousand km²). Population estimate: below the 3rd-century 0.4 M after the losses of 285.',
  '估计：慕容攻破后国土缩小、西移农安一带（约12万平方公里）。人口估计：285年损失后低于3世纪之40万。')
if B494:
    M(BYP[2], 20, 400, 'estimate', 'enwiki', 'disputed', 0.1, 400, 'estimate', 'enwiki', 'disputed',
      'Estimate: the remnant around Nong\'an (about 20 thousand km²). ' + DENS_N, '估计：农安一带之余部（约2万平方公里）。' + DENS_Z)
M(ids(YM)[0], 20, 240, 'estimate', 'enwiki;britannica', 'disputed', 0.75, 240, 'derived', 'enwiki', 'disputed',
  'Estimate: about 20 thousand km² for the thirty states, in northern Kyushu or Kinai (location disputed). Population derived: the Wei zhi\'s household counts for the states on the route (Yamatai 70,000, Toma 50,000, Na 20,000 and five small states, about 150,000) × 5 persons = 0.75 M.',
  '估计：三十国约2万平方公里，在九州北部或畿内（地望有争议）。人口推算：《魏志》所载沿途诸国户数（邪马台七万、投马五万、奴国二万及五小国，约15万户）×每户5人＝75万。')
M(ids(ZH)[0], 50, 197, 'estimate', 'enwiki', 'disputed', 0.8, 197, 'estimate', 'enwiki', 'disputed',
  'Estimate: Huainan, about the Jiujiang and Lujiang commanderies (some 50 thousand km²). ' + DENS_N + ' Huainan suffered famine and war under Yuan Shu.',
  '估计：淮南，约当九江、庐江二郡（约5万平方公里）。' + DENS_Z + '袁术时淮南饥荒战乱。')
for sid in ids(GS):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    yr = int(ph['start'])
    M(sid, 120, yr, 'estimate', 'enwiki', 'disputed', 0.3, yr, 'estimate', 'enwiki', 'disputed',
      'Estimate: the Liaodong, Xuantu, Lelang and Daifang commanderies (about 120 thousand km²). ' + DENS_N,
      '估计：辽东、玄菟、乐浪、带方诸郡（约12万平方公里）。' + DENS_Z)
    if GSB and yr == 190:
        d.set_measure(sid, area_kkm2='115', note_en='Estimate: the Liaodong, Xuantu and Lelang commanderies, with Daifang from c. 204 (about 115 thousand km²). ' + DENS_N,
                      note_zh='估计：辽东、玄菟、乐浪诸郡，约204年后加带方（约11.5万平方公里）。' + DENS_Z, source='enwiki')
if DH:
    M(ids(DH)[0], 300, -250, 'estimate', 'enwiki', 'disputed', 0.3, -250, 'estimate', 'enwiki', 'disputed',
      'Estimate: eastern Inner Mongolia and western Liaoning (about 300 thousand km²), against Seshat\'s 0.7–1.4 M km² for the early Xiongnu (P00120). ' + DENS_N,
      '估计：内蒙古东部与辽宁西部（约30万平方公里），参照Seshat早期匈奴之70—140万平方公里（P00120）。' + DENS_Z)

# ================================================================== 12. names of the rating helpers, ratings (rubric v2.1, prompt rating-v1)
LE, LZ_ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda en='ordinary for its region.', zh='本地区一般水平。': G('C', LE + en, LZ_ + zh)
TECH_LE = G('C', LE + 'the standard technology of the region.', LZ_ + '本地区通行之技术。')
RAT, CAL = {}, {}
RAT[LZ] = [dict(econ=C_LE('rice farming and a palace granary.', '稻作与宫殿粮仓。'), mil=C_LE(),
                cult=G('B', 'Jade cong and bi of a ritual order later taken up across ancient China.', '玉琮、玉璧之礼制，后为古代中国广泛承袭。'),
                tech=G('B', 'The earliest large dam system in China; fine jade working.', '中国最早之大型水坝系统；精湛治玉。'),
                gov=G('B', 'Mobilised labour for a walled city of 290 ha and eleven dams.', '动员劳力筑290公顷城址与十一条水坝。'), soc=C_LE())]
CAL[LZ] = ('Calibration flag (Stage 3C): Culture B, possible A (Liangzhu jades shaped the ritual vocabulary of later Chinese states).', '校准标记（第3C阶段）：文化B，可议A（良渚玉器塑造后世中国礼器体系）。')
RAT[TS] = [dict(econ=C_LE(), mil=C_LE(), cult=G('C', 'Painted pottery, drums and chimes; a possible early written sign.', '彩绘陶器、鼍鼓与石磬；或有早期文字符号。'),
                tech=G('B', 'The earliest known gnomon and a horizon observatory in East Asia.', '东亚已知最早之圭表与观象台。'),
                gov=G('C', 'A ranked society with a walled elite precinct, overthrown by violence.', '有围墙贵族区之等级社会，终遭暴力推翻。'), soc=C_LE())]
if SM:
    RAT[SM] = [dict(econ=C_LE(), mil=G('B', 'Stone walls of over 10 km with bastions and barbicans.', '十余公里石墙，有马面与瓮城。'), cult=C_LE(),
                    tech=G('C', 'Stone architecture and early bronze casting.', '石砌建筑与早期铸铜。'), gov=C_LE(), soc=C_LE())]
if SX:
    RAT[SX] = [dict(econ=C_LE(), mil=C_LE(), cult=G('B', 'Unique bronze heads, masks and trees of a ritual culture of its own.', '独特之青铜人头像、面具与神树，自成礼仪文化。'),
                    tech=G('B', 'Large bronze castings and gold working.', '大型青铜铸件与金器加工。'), gov=C_LE(), soc=C_LE())]
    CAL[SX] = ('Calibration flag (Stage 3C): Culture B, possible A (the Sanxingdui bronzes).', '校准标记（第3C阶段）：文化B，可议A（三星堆青铜器）。')
RAT[BA] = [dict(econ=C_LE('salt springs and river trade.', '盐泉与河运贸易。'), mil=G('C', 'Fought Chu repeatedly; Ba warriors served Chu as mercenaries.', '屡与楚战；巴人勇士为楚佣兵。'),
                cult=G('C', 'Bronzes of its own and an undeciphered script.', '自有青铜器与未释读之文字。'), tech=TECH_LE,
                gov=G('C', 'A king over allied clans; seats moved west under Chu pressure.', '诸部共尊一王；受楚所迫屡次西迁都邑。'), soc=C_LE())]
RAT[SHU] = [dict(econ=G('B', 'The fertile Chengdu plain, whose wealth drew Qin\'s conquest.', '成都平原富庶，其财富引来秦之征服。'),
                 mil=G('C', 'Fought Qin and Chu; fell to Qin in one campaign (316 BCE).', '与秦、楚交战；一役亡于秦（前316年）。'),
                 cult=G('C', 'Bronzes of its own and the Ba–Shu script; little recorded.', '自有青铜器与巴蜀文字；记载甚少。'), tech=TECH_LE, gov=C_LE(), soc=C_LE())]
RAT[GJ] = [dict(econ=C_LE(), mil=G('D', 'Lost about 2,000 li of its west to Yan; fell to a refugee general.', '西方二千余里失于燕；终为流亡将领所夺。'),
                cult=C_LE(), tech=G('C', 'Liaoning-type bronze daggers and early iron.', '辽宁式青铜短剑与早期铁器。'),
                gov=G('C', 'Kings with ministers; nominal submission to Qin.', '国王设大夫；名义上服属于秦。'), soc=C_LE())]
RAT[DN] = [dict(econ=G('C', 'Rice farming, cowrie wealth and long-distance trade.', '稻作、贝币财富与远程贸易。'),
                mil=G('C', 'Tens of thousands of troops; surrendered to Han without a battle.', '有兵数万；不战而降汉。'),
                cult=G('B', 'A distinctive bronze art: cowrie containers with lively scenes.', '独特青铜艺术：饰有生动场景之贮贝器。'),
                tech=G('B', 'Skilled lost-wax and piece-mould bronze casting.', '精湛之失蜡法与合范法铸铜。'), gov=C_LE(), soc=C_LE())]
RAT[YL] = [dict(econ=C_LE(), mil=G('C', 'Claimed 100,000 crack troops; submitted to Han.', '号称精兵十余万；降汉。'), cult=C_LE(), tech=TECH_LE, gov=C_LE(), soc=C_LE())]
RAT[DO] = [dict(econ=C_LE(), mil=G('D', 'Could not withstand Minyue without Han\'s fleet (138 BCE).', '无汉之舟师则不能抵御闽越（前138年）。'),
                cult=C_LE(), tech=TECH_LE, gov=G('C', 'Kings of the Zou house enfeoffed by Han.', '受汉册封之驺氏王。'), soc=C_LE())]
BYR = [dict(econ=G('C', 'Farming and horse-breeding on the Songnen plain.', '松嫩平原之农耕与养马。'), mil=G('C', 'Raided Lelang (111) and Xuantu (167).', '寇乐浪（111年）、玄菟（167年）。'),
            cult=G('C', 'A heaven festival (Yeonggo); Goguryeo and Baekje later claimed its legacy.', '迎鼓祭天；高句丽、百济后皆自承其统。'), tech=TECH_LE,
            gov=G('C', 'A king with four ga lords over the provinces.', '王下四加分主诸道。'), soc=C_LE()),
       dict(econ=C_LE(), mil=G('D', 'Sacked by the Murong (285); restored only with Jin help.', '为慕容氏攻破（285年）；赖晋之助方得复国。'), cult=C_LE(), tech=TECH_LE,
            gov=G('C', 'The monarchy restored under King Uira.', '王依罗时复国。'), soc=G('D', 'About 10,000 carried off (285); the court fled to Okjeo.', '万余口被掳（285年）；朝廷奔沃沮。'))]
if B494:
    BYR.append(dict(econ=C_LE(), mil=G('D', 'A remnant that could not resist the Wuji.', '余部不能抵御勿吉。'), cult=C_LE(), tech=TECH_LE,
                    gov=G('D', 'A small court in Goguryeo\'s shadow.', '高句丽阴影下之小朝廷。'), soc=C_LE()))
RAT[BY] = BYR
RAT[YM] = [dict(econ=G('C', 'Markets, taxes and granaries noted by the Wei envoys.', '魏使记有市、租赋与邸阁。'), mil=G('C', 'Held about thirty states together; war with Kunu.', '统合三十余国；与狗奴国交战。'),
                cult=G('C', 'A shamanic queenship; bronze mirrors received from Wei.', '巫女王权；得魏所赐铜镜。'), tech=G('C', 'Late Yayoi rice farming and iron.', '弥生晚期稻作与铁器。'),
                gov=G('B', 'A queen over about thirty states, with an inspector at Ito and envoys to Wei.', '女王统三十余国，于伊都置大率，遣使于魏。'), soc=C_LE())]
RAT[ZH] = [dict(econ=G('D', 'Famine and exhaustion in Huainan.', '淮南饥荒凋敝。'), mil=G('D', 'Defeated by Lü Bu and Cao Cao.', '为吕布、曹操所败。'), cult=C_LE(),
                tech=G('C', LE + 'the standard technology of the time.', LZ_ + '当时通行之技术。'), gov=G('D', 'An extravagant court deserted by allies and officers.', '朝廷奢靡，盟友与部将离叛。'),
                soc=G('D', 'Famine and flight in Huainan.', '淮南饥荒流离。'))]
GSR = [dict(econ=C_LE(), mil=G('D', 'Destroyed by Sima Yi within a year.', '一年内为司马懿所灭。'), cult=C_LE(), tech=TECH_LE,
            gov=G('C', 'A king with officials and an era name of his own.', '自置百官、自建年号之王。'), soc=C_LE())]
if GSB:
    GSR.insert(0, dict(econ=C_LE(), mil=G('C', 'Held four commanderies and fought Goguryeo.', '据有四郡，与高句丽交战。'), cult=C_LE(), tech=TECH_LE,
                       gov=G('C', 'Hereditary governors ruling in their own right.', '世袭长吏自主统治。'), soc=C_LE()))
RAT[GS] = GSR
if DH:
    RAT[DH] = [dict(econ=C_LE('a pastoral economy.', '游牧经济。'), mil=G('C', 'Pressed the Xiongnu for tribute; defeated by Yan and by Modu.', '向匈奴索取财物；为燕及冒顿所败。'),
                    cult=G('D', 'No writing of its own; little cultural output beyond steppe art.', '无自有文字；除草原艺术外文化成就甚少。'),
                    tech=G('C', LE + 'horse archery and bronze.', LZ_ + '骑射与青铜器。'), gov=G('C', 'A king over a confederation of peoples.', '一王统率诸部之联盟。'), soc=C_LE())]
for pid, rows in RAT.items():
    phs = ids(pid)
    assert len(phs) == len(rows), (pid, len(phs), len(rows))
    for i, (sid, g) in enumerate(zip(phs, rows)):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        if pid in CAL and i == 0:
            f['note_en'], f['note_zh'] = CAL[pid]
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')

d.save()
print('S103: switches', SW, 'new polities', NEW)
