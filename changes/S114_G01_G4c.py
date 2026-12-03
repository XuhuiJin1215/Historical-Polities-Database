"""S114 — S3-G01-G4c: East Asia gap-filling 907–1500, part 3: the Yuan era-name sweep (1280–1368) and the five Red Turban states.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S114-G01-G4c.md. Template: changes/S113_G01_G4b.py.

G4c as planned in S113 was split by the rule question it carries (S88 size; the S108 D5 pattern): G4c (this) = the sweep of the 起事政權 group of
the zhwiki navbox 元朝年号 (1280–1337) and the five Red Turban states; the rule for untitled late-Yuan holders of territory (Fang Guozhen, Chen
Youding, He Zhen and others) is decided as D4 without data; G4d builds them under that rule; G4e = the Tibetan, steppe and south-western states
(was G4d).

This script (each regime tested singly under I1–I4; S86 D1: a proclaimed state holding defined territory for about a year or more; I1 as control,
not titles: S97 D1, S99 D1 (Ming from 1356), S108 D5):
  1. Tianwan (Xu Shouhui) 1351–1360 — add; D1 decides whether Chen Han is its own polity.
  2. Chen Han 1360–1364 — add (D1 a) or a second phase of Tianwan (D1 b).
  3. Song (Han Lin'er) 1355–1363 (D2 a) or 1355–1366 (D2 b) — add; Ming P00664 gains a nominal vassal_of row.
  4. Wu (Zhang Shicheng) 1353–1367 — add (Great Zhou 1353/1354–1357, Yuan Grand Commandant 1357–1363, King of Wu 1363–1367).
  5. Ming Xia 1360–1371 (D3 a) or 1362–1371 (D3 b) — add.
  6. Nine exclusion records (no switch): the short risings of 1280–1338 (i3).

Switches (recommendation first):
  D1 'a' Tianwan and Chen Han are two polities (R2 internal takeover, but historiography gives each its own state article: zhwiki 宋 (徐壽輝) and
     陳漢, enwiki Chen Han; new dynastic name, era and capital) | 'b' one polity 1351–1364, Chen Han a phase (the same army, territory and
     officials: "Zou Pusheng and the rest all kept their old offices", Ming shi ch. 123).
  D2 'a' Song ends 1363 (Lü Zhen took Anfeng and killed Liu Futong; Han Lin'er lived at Chuzhou under Zhu Yuanzhang's protection: I1 fails; 1366 the
     nominal end) | 'b' Song ends 1366 (Han Lin'er's death at Guabu; the court at Chuzhou counted as continuing).
  D3 'a' Ming Xia from 1360 (Ming Yuzhen broke with Chen Youliang, closed the Qutang gorge and made himself King of Longshu: Ming shi ch. 123, enwiki;
     I1 as for Ming 1356) | 'b' from 1362 (emperor of Great Xia; 1360 the nominal start).
  D4 (no switch, no data) the rule for untitled late-Yuan holders of territory, decided for G4d.

Run from the repo root:  python changes/S114_G01_G4c.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S114_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S114')
W = 'enwiki;zhwiki'
Z = 'zhwiki'
EA = 'reg.east_asia'
YUAN, MING = 'P00603', 'P00664'
MS122, MS123 = 'mingshi122_ws', 'mingshi123_ws'
ERA = 'zhwiki'   # the navbox 元朝年号 (group 起事政權) and the articles it links, read 2026-11-10

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
for sid, cit, url in (
        (MS122, 'Zhang Tingyu et al., Ming shi (明史), ch. 122, Biographies 10: Guo Zixing, Han Lin\'er (郭子兴、韩林儿传), read on Chinese Wikisource', '明史/卷122'),
        (MS123, 'Zhang Tingyu et al., Ming shi (明史), ch. 123, Biographies 11: Chen Youliang, Zhang Shicheng, Fang Guozhen, Ming Yuzhen (陈友谅、张士诚、方国珍、明玉珍传), '
                'read on Chinese Wikisource', '明史/卷123')):
    d.add_source(sid, cit, 'https://zh.wikisource.org/wiki/' + url, '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ vocabulary: places
def place(pid, en, zh, men, mzh, lat, lon, nen, nzh, req, src='enwiki;zhwiki'):
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='CHN', lat=lat, lon=lon, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)
place('place.qishui', 'Qishui', '蕲水', 'Xishui County', '浠水县', 30.4517, 115.2650,
      'Qishui (now Xishui County, Hubei), where Xu Shouhui was proclaimed emperor (1351); the point is that of the county seat.',
      '蕲水（今湖北浠水县），徐寿辉称帝之地（1351年）；坐标取县治。', 'Xishui County')
place('place.hanyang', 'Hanyang', '汉阳', 'Hanyang District', '汉阳区', 30.5540, 114.2180,
      'Hanyang (now a district of Wuhan), capital of Tianwan 1356–1359; the point is that of the district.',
      '汉阳（今武汉市汉阳区），1356—1359年天完之都；坐标取该区。', 'Hanyang District')
place('place.jiangzhou_jiujiang', 'Jiangzhou', '江州', 'Jiujiang', '九江', 29.7050, 116.0019,
      'Jiangzhou (Jiujiang, Jiangxi), Chen Youliang\'s seat and the capital of Tianwan (1359–1360) and Chen Han (1360–1361).',
      '江州（江西九江），陈友谅治所，天完（1359—1360年）及陈汉（1360—1361年）之都。', 'Jiujiang')
place('place.bozhou', 'Bozhou', '亳州', 'Bozhou', '亳州', 33.8446, 115.7785,
      'Bozhou (Anhui), where Han Lin\'er was proclaimed emperor of Song (1355); the point is that of the modern city.',
      '亳州（安徽），韩林儿称宋帝之地（1355年）；坐标取今市。', 'Bozhou')
place('place.gaoyou', 'Gaoyou', '高邮', 'Gaoyou', '高邮', 32.7810, 119.4590,
      'Gaoyou (Jiangsu), Zhang Shicheng\'s first seat (1353–1356), besieged by Toghto (1354).', '高邮（江苏），张士诚初据之地（1353—1356年），1354年脱脱围之。', 'Gaoyou')
place('place.pingjiang', 'Pingjiang (Longping)', '平江（隆平府）', 'Suzhou', '苏州', 31.2990, 120.5853,
      'Pingjiang (Suzhou), renamed Longping by Zhang Shicheng, his capital 1356–1367; the point is that of the old city.',
      '平江（苏州），张士诚改称隆平府，1356—1367年为其都；坐标取古城。', 'Suzhou')
if SW['D2'] == 'b':
    place('place.chuzhou_anhui', 'Chuzhou', '滁州', 'Chuzhou', '滁州', 32.3016, 118.3162,
          'Chuzhou (Anhui), where Zhu Yuanzhang lodged Han Lin\'er (1363–1366).', '滁州（安徽），朱元璋安置韩林儿之地（1363—1366年）。', 'Chuzhou')

# ------------------------------------------------------------------ helpers (as S113)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': 'CHN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.emperor', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, acert='disputed', pcert='disputed'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method='estimate', area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method='estimate', population_source='enwiki', population_certainty=pcert,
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
def chinese(pid, s, e, src, gov_en, gov_zh, rel='rel.mahayana_buddhism', rel_cert='probable', rel_en='', rel_zh='', ideo=False, ideo_en='', ideo_zh=''):
    """Attributes of a late-Yuan Chinese regime, after the Ming pattern (P00664 1356–): spoken Chinese beside Literary Chinese."""
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki', nen='Written administration in Literary Chinese', nzh='以文言文书面行政')
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', src='enwiki', nen='Spoken court language', nzh='朝廷口语')
    attr(pid, 'religion', rel, 'official', s, e, cert=rel_cert, src=src, nen=rel_en, nzh=rel_zh)
    if ideo:
        attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src=src, nen=ideo_en, nzh=ideo_zh)
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src, nen=gov_en, nzh=gov_zh)
def TIER(y, src_en, src_zh, extra_en='', extra_zh=''):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src_en}).{extra_en}',
            f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（{src_zh}）。{extra_zh}')
I3_EN = 'I3: it proclaimed a state and held defined territory for about a year or more (S86 D1 a). '
I3_ZH = 'I3：称国并据有确定领土约一年以上（S86 D1 a）。'
DENS_N = 'Population estimate: no count survives for the regime; an order of magnitude from the Yuan registers of 1290 for its circuits, less the losses of the wars (D11).'
DENS_Z = '人口估计：本政权无户口可考；据其所据诸路1290年之元代户籍，扣除战乱损耗，估其数量级（D11）。'
TECH_C = C_('The standard technology of its region and time.', '其时其地通行之技术。')
RT = 'E00584'   # Red Turban Rebellion (1351–1368), linked to each state as a party
POYANG = 'E00585'

# ================================================================== 1. Tianwan (Xu Shouhui), 1351–1360 (with Chen Han under D1 b)
SRC_T = W + ';' + MS123
END_T = '1360' if SW['D1'] == 'a' else '1364'
TT = TIER(1351, 'the Yuan court records used by the Yuan shi; Song Lian\'s epitaph of Yu Guang and the Xuangong stele of Ming Yuzhen (1366) give its own name, Song',
          '《元史》所据元廷记录；宋濂《于君墓志铭》及明玉珍《玄宫之碑》（1366年）载其本名“宋”')
t_note_end_en = ('Ends 1360: Chen Youliang, who had held the real power since he killed Ni Wenjun (1357) and called himself King of Han at Jiangzhou (1359), had Xu '
                 'Shouhui\'s head smashed with an iron mace at the Wutong temple near Caishi (intercalary fifth month of 1360) and proclaimed the Great Han there; '
                 'in Sichuan Ming Yuzhen broke away (Ming Xia). ') if SW['D1'] == 'a' else (
                 'Continues as Chen Han (D1 b): Chen Youliang, who had held the real power since he killed Ni Wenjun (1357) and called himself King of Han at '
                 'Jiangzhou (1359), killed Xu Shouhui at Caishi (intercalary fifth month of 1360) and took the throne as emperor of the Great Han, era Dayi, '
                 '"the Grand Preceptor Zou Pusheng and the rest all keeping their old offices" (Ming shi ch. 123): one state under a new house (R2 internal). '
                 'Chen Youliang was killed at Lake Poyang (1363); his son Chen Li, enthroned at Wuchang (era Deshou), surrendered to Zhu Yuanzhang (second month of 1364). ')
t_note_end_zh = ('1360年而止：陈友谅自1357年杀倪文俊后掌实权，1359年于江州自称汉王，1360年闰五月于采石五通庙以铁挝击碎徐寿辉之首，即于其地称大汉皇帝；'
                 '明玉珍据蜀自立（明夏）。') if SW['D1'] == 'a' else (
                 '续为陈汉（D1 b）：陈友谅自1357年杀倪文俊后掌实权，1359年于江州自称汉王，1360年闰五月于采石杀徐寿辉，即皇帝位，国号汉，改元大义，'
                 '“太师邹普胜以下皆仍故官”（《明史》卷一百二十三）：一国而易其姓（R2内部）。1363年陈友谅死于鄱阳湖，其子陈理于武昌嗣位（改元德寿），1364年二月降于朱元璋。')
phases_t = [P(1351, 1360, 'Reign of Xu Shouhui', '徐寿辉时期',
              ('Short phase: a change of house follows (Ph2 b). ' if SW['D1'] == 'b' else '') +
              'From the proclamation at Qishui (1351): the Red Turban empire of the middle Yangzi, driven from Qishui (1353) and re-founded at Hanyang (1356), with '
              'Ni Wenjun (1356–1357) and then Chen Youliang (1357–1360) holding the real power, until Chen killed Xu Shouhui (1360).',
              ('短期：其后易姓（Ph2 b）。' if SW['D1'] == 'b' else '') +
              '自蕲水称帝（1351年）起：长江中游之红巾政权，1353年失蕲水，1356年迁都汉阳，倪文俊（1356—1357年）、陈友谅（1357—1360年）相继专权，至1360年陈友谅弑徐寿辉。')]
if SW['D1'] == 'b':
    phases_t.append(P(1360, 1364, 'Chen Han', '陈汉时期',
                      'Short phase: a change of house (Ph2 b). From Chen Youliang\'s enthronement at Caishi (1360): the Great Han of Jiangxi and Huguang, beaten at '
                      'Longwan (1360) and Lake Poyang (1363), until Chen Li surrendered at Wuchang (1364).',
                      '短期：易姓（Ph2 b）。自陈友谅于采石即位（1360年）起：据江西、湖广之大汉，1360年败于龙湾，1363年败于鄱阳湖，至1364年陈理于武昌出降。'))
TIAN = newp('tianwan', fields={'name_en': 'Tianwan', 'name_zh': '天完', 'founder_en': 'Xu Shouhui', 'founder_zh': '徐寿辉'},
    spans=[{'start': '1351', 'end': END_T, 'certainty': 'certain', 'source': SRC_T,
            'note_en': 'From the proclamation at Qishui (ninth or tenth month of 1351): the cloth trader Xu Shouhui, raised by the monk Peng Yingyu and Zou '
                       'Pusheng with the Red Turbans and the promise that "Maitreya will be born", took Qishui and Huangzhou, "made Qishui his capital, called '
                       'himself emperor, named the state Tianwan and the era Zhiping" (Ming shi ch. 123), with a secretariat, a military council and six '
                       'ministries. Its own name was Song: Song Lian\'s epitaph of Yu Guang and the Xuangong stele of Ming Yuzhen (1366, excavated 1982) say so, '
                       'and Tianwan, the name of the received histories, may have been coined against "Great Yuan" or put there to hide an earlier Red Turban '
                       'Song (zhwiki). Its armies overran Hubei, Jiangxi and parts of Hunan, Anhui, Fujian and Zhejiang, taking Hangzhou (1352), but "what it took '
                       'it could not keep". Not a gap 1353–1355: when the Yuan retook Qishui (end of 1353; the Ming shi says the year after the proclamation) and '
                       'Peng Yingyu fell, Xu hid in the Huangmei hills while his commanders held the Mianyang lakes, and Ni Wenjun retook Mianyang and then '
                       'Hanyang, the new capital (first month of 1356; §3.3a, losing the capital while holding territory). Ni Wenjun, the chancellor, held the '
                       'real power, failed to murder Xu (ninth month of 1357) and was killed by his officer Chen Youliang, who took Jiangxi and Anqing '
                       '(1357–1358) and moved the court to his seat at Jiangzhou (end of 1359). ' + t_note_end_en +
                       'I1: its own emperor, army, offices and war with the Yuan. ' + I3_EN + TT[0],
            'note_zh': '自蕲水称帝（1351年九月或十月）起：布贩徐寿辉为僧彭莹玉、邹普胜所推，以红巾为号，倡“弥勒佛下生”，陷蕲水及黄州路，“即蕲水为都，称皇帝，'
                       '国号天完，建元治平”（《明史》卷一百二十三），置中书省、枢密院、六部。其本国号为宋：宋濂《于君墓志铭》及明玉珍《玄宫之碑》（1366年，1982年出土）'
                       '皆载之；传世史书之“天完”或取压“大元”之意，或为掩盖早于韩宋之红巾“宋”号而改（中文维基）。其军略湖北、江西及湖南、安徽、福建、浙江之一部，'
                       '1352年陷杭州，然“所得不能守”。1353—1355年非中断：1353年底元军复蕲水（《明史》作次年），彭莹玉战死，徐寿辉匿黄梅山，诸将据沔阳湖中，'
                       '倪文俊复沔阳，1356年正月迁都汉阳（§3.3a：失都而犹有其地）。丞相倪文俊专权，1357年九月谋弑寿辉不克，为部将陈友谅所杀；陈友谅取江西、安庆'
                       '（1357—1358年），1359年底挟寿辉迁都其治所江州。' + t_note_end_zh +
                       'I1：自有皇帝、军队、官署，与元交战。' + I3_ZH + TT[1]}],
    phases=phases_t, src=SRC_T, reason='Tianwan (Xu Shouhui) 1351–' + END_T + ', a Red Turban state (S86 C142; S114' + (' D1 b' if SW['D1'] == 'b' else '') + ')')
d.add_name(TIAN, 'official', 'Song', '宋', start='1351', end='1360', source=W + ';' + MS123,
           note_en='The state\'s own name, in Song Lian\'s epitaph of Yu Guang and the Xuangong stele (1366)', note_zh='本国国号，见宋濂《于君墓志铭》及《玄宫之碑》（1366年）')
d.add_name(TIAN, 'historiographic', 'Xu Song', '徐宋', start='1351', end='1360', source=Z, note_en='Modern name distinguishing it from Han Lin\'er\'s Song', note_zh='今人用以别于韩宋')
add(TIAN, 'Xu Shouhui', '徐寿辉', 1351, 1360, alt_en='Xu Zhenyi', alt_zh='徐真一', src=SRC_T,
    nen='Emperor from the proclamation at Qishui (eras Zhiping, Taiping, Tianqi, Tianding); a figurehead under Ni Wenjun and Chen Youliang; killed at Caishi (1360)',
    nzh='自蕲水称帝（年号治平、太平、天启、天定）；倪文俊、陈友谅相继专权，徒拥虚名；1360年被杀于采石')
add(TIAN, 'Ni Wenjun', '倪文俊', 1356, 1357, title='title.chengxiang', role='effective_ruler', src=SRC_T,
    nen='Chancellor who controlled the court at Hanyang; killed by Chen Youliang after a failed attempt on the emperor (ninth month of 1357)', nzh='丞相，控制汉阳朝廷；1357年九月谋弑寿辉不克，为陈友谅所杀')
add(TIAN, 'Chen Youliang', '陈友谅', 1357, 1360, title='title.leader', role='effective_ruler', src=SRC_T,
    nen='Pacification commissioner, then Manager of Governmental Affairs (1357) and King of Han at Jiangzhou (1359), holding the emperor', nzh='先称宣慰使，旋称平章政事（1357年），1359年于江州自称汉王，挟持寿辉')
chinese(TIAN, 1351, int(END_T), SRC_T, 'An emperor raised by a millenarian rising, with a secretariat, military council and six ministries; power with the chancellors',
        '因宗教起事所立之皇帝，置中书省、枢密院、六部；实权在丞相', rel_en='The Red Turbans\' White Lotus faith in the coming of Maitreya; no state rites recorded',
        rel_zh='红巾军之白莲教弥勒下生信仰；无祀典可考')
attr(TIAN, 'capital', 'place.qishui', 'seat', 1351, 1353, primary='false', src=MS123, nen='Qishui, until the Yuan retook it (end of 1353)', nzh='蕲水，至1353年底为元军所复')
attr(TIAN, 'capital', 'place.hanyang', 'seat', 1356, 1359, src=SRC_T, nen='Hanyang, from the first month of 1356', nzh='汉阳，自1356年正月')
attr(TIAN, 'capital', 'place.jiangzhou_jiujiang', 'seat', 1359, int(END_T) if SW['D1'] == 'a' else 1361, primary='false', src=MS123,
     nen='Jiangzhou, Chen Youliang\'s seat, from the end of 1359' + ('' if SW['D1'] == 'a' else '; the Han capital until Zhu Yuanzhang took it (1361)'),
     nzh='江州，陈友谅治所，自1359年底' + ('' if SW['D1'] == 'a' else '；汉之都城，至1361年为朱元璋所取'))
d.add_relation(TIAN, YUAN, 'split_from', start=1351, certainty='certain', source=MS123, note_en='The Red Turban rising in Qizhou and Huangzhou', note_zh='蕲、黄红巾起事')
d.link_event(RT, TIAN, 'party', source=W)
ev('Yuan recapture of Qishui', '元军复蕲水', 'evt.siege', 1353, 1353, [(TIAN, 'affected'), (YUAN, 'party')],
   'The Yuan armies took the Tianwan capital; Peng Yingyu fell and Xu Shouhui hid in the Huangmei hills while his commanders held the Mianyang lakes (Ming shi dates it 1352).',
   '元军攻陷天完都城蕲水；彭莹玉战死，徐寿辉匿黄梅山，诸将据沔阳湖中（《明史》系于1352年）。', src=SRC_T)
ev('Chen Youliang\'s killing of Ni Wenjun', '陈友谅杀倪文俊', 'evt.coup', 1357, 1357, [(TIAN, 'affected')],
   'After the chancellor Ni Wenjun failed to murder Xu Shouhui and fled to Huangzhou, his officer Chen Youliang killed him and took over his army.',
   '丞相倪文俊谋弑徐寿辉不克，奔黄州，部将陈友谅乘机杀之，并其兵。', src=SRC_T)

# ================================================================== 2. Chen Han, 1360–1364 (D1)
SRC_H = W + ';' + MS123
HAN = TIAN
if SW['D1'] == 'a':
    TH = TIER(1360, 'the records of Zhu Yuanzhang\'s court used by the Ming shilu and the Ming shi', '《明实录》《明史》所据朱元璋政权之记录')
    HAN = newp('chen_han', fields={'name_en': 'Chen Han', 'name_zh': '陈汉', 'founder_en': 'Chen Youliang', 'founder_zh': '陈友谅', 'enwiki': 'Chen Han'},
        spans=[{'start': '1360', 'end': '1364', 'certainty': 'certain', 'source': SRC_H,
                'note_en': 'From Chen Youliang\'s enthronement at Caishi (intercalary fifth month of 1360): having killed Xu Shouhui, he "made the Wutong temple at '
                           'Caishi his travelling palace, took the throne as emperor, named the state Han and changed the era to Dayi; the Grand Preceptor Zou '
                           'Pusheng and the rest all kept their old offices" (Ming shi ch. 123). A new polity under R2 although an internal takeover: '
                           'historiography gives Chen Han a state of its own (enwiki Chen Han, zhwiki 陳漢), with a new dynastic name, era and house (S114 D1 a). '
                           'It "held all the land of Jiangxi and Huguang"; Liu Ji said it "spanned Jing and Xiang, almost half the realm". Beaten at Longwan '
                           'before Nanjing (1360), it lost Jiangzhou and Longxing (1361–1362) and moved to Wuchang; Chen Youliang besieged Hongdu for three '
                           'months with a fleet of tower ships and was killed by an arrow at Lake Poyang (eighth month of 1363). Ends 1364: Zhang Dingbian took '
                           'his son Chen Li back to Wuchang and enthroned him (era Deshou); after Zhu Yuanzhang\'s second campaign Chen Li surrendered '
                           '(second month of 1364) and was made Marquis of Guide. I1: its own emperor, army and offices. ' + I3_EN + TH[0],
                'note_zh': '自陈友谅于采石即位（1360年闰五月）起：既杀徐寿辉，“以采石五通庙为行殿，即皇帝位，国号汉，改元大义，太师邹普胜以下皆仍故官”'
                           '（《明史》卷一百二十三）。虽为内部篡夺，依R2为新政权：史学以陈汉为独立之国（英文维基Chen Han、中文维基陳漢），有新国号、年号与新姓（S114 D1 a）。'
                           '“盡有江西、湖廣之地”；刘基谓其“跨荆、襄，几天下半”。1360年败于应天城外之龙湾，1361—1362年失江州、龙兴，退都武昌；1363年以楼船围洪都三月，'
                           '八月于鄱阳湖中流矢死。1364年而止：张定边载其子陈理还武昌即位（改元德寿）；朱元璋再征，1364年二月陈理出降，封归德侯。'
                           'I1：自有皇帝、军队、官署。' + I3_ZH + TH[1]}],
        phases=[P(1360, 1364, 'Reigns of Chen Youliang and Chen Li', '陈友谅、陈理时期',
                  'From the enthronement at Caishi (1360): the Great Han of Jiangxi and Huguang, beaten at Longwan (1360) and Lake Poyang (1363), until Chen Li surrendered at Wuchang (1364).',
                  '自采石即位（1360年）起：据江西、湖广之大汉，1360年败于龙湾，1363年败于鄱阳湖，至1364年陈理于武昌出降。')],
        src=SRC_H, reason='Chen Han 1360–1364, a Red Turban state (S86 C144; S114 D1 a)')
    chinese(HAN, 1360, 1364, SRC_H, 'An emperor with a central government; regional commanders often went their own way', '皇帝统中央政府；地方将领时或自专',
            rel='rel.chinese_folk_religion', rel_en='No state cult recorded beyond the Red Turban faith of its Tianwan origins', rel_zh='除源自天完之红巾信仰外，无祀典可考')
    attr(HAN, 'capital', 'place.jiangzhou_jiujiang', 'seat', 1360, 1361, primary='false', src=MS123, nen='Jiangzhou, until Zhu Yuanzhang took it (1361)', nzh='江州，至1361年为朱元璋所取')
    d.add_name(HAN, 'official', 'Great Han', '大汉', start='1360', end='1364', source=MS123, note_en='The dynastic name proclaimed at Caishi', note_zh='采石所建国号')
    d.add_relation(TIAN, HAN, 'succeeded_by', start=1360, certainty='certain', source=MS123, note_en='Chen Youliang killed Xu Shouhui and took over his court and lands', note_zh='陈友谅弑徐寿辉，尽有其朝廷与疆土')
    d.link_event(RT, HAN, 'party', source=W)
else:
    d.add_name(TIAN, 'official', 'Great Han', '大汉', start='1360', end='1364', source=MS123, note_en='The dynastic name proclaimed by Chen Youliang at Caishi (D1 b)', note_zh='陈友谅于采石所建国号（D1 b）')
    d.add_name(TIAN, 'historiographic', 'Chen Han', '陈汉', start='1360', end='1364', source=W, note_en='The period under the Chen house (D1 b)', note_zh='陈氏统治时期（D1 b）')
add(HAN, 'Chen Youliang', '陈友谅', 1360, 1363, src=SRC_H, nen='Emperor of Han from the intercalary fifth month of 1360 (era Dayi); killed at Lake Poyang (eighth month of 1363)',
    nzh='1360年闰五月称汉帝（年号大义）；1363年八月死于鄱阳湖')
add(HAN, 'Chen Li', '陈理', 1363, 1364, src=SRC_H, nen='Second son, enthroned at Wuchang by Zhang Dingbian (era Deshou); surrendered (second month of 1364), Marquis of Guide',
    nzh='次子，张定边奉之于武昌即位（年号德寿）；1364年二月出降，封归德侯')
attr(HAN, 'capital', 'place.wuchang', 'seat', 1361, 1364, primary='true' if SW['D1'] == 'a' else 'false', src=MS123,
     nen='Wuchang, after the loss of Jiangzhou (1361)', nzh='武昌，失江州后（1361年）')
d.add_relation(HAN, MING, 'merged_into', start=1364, source=MS123, note_en='Chen Li surrendered at Wuchang; Huguang and Jiangxi taken by Zhu Yuanzhang', note_zh='陈理于武昌出降，湖广、江西归朱元璋')
ev('Assassination of Xu Shouhui', '徐寿辉之死', 'evt.assassination', 1360, 1360,
   [(TIAN, 'affected', 'end' if SW['D1'] == 'a' else 'phase')] + ([(HAN, 'party', 'start')] if SW['D1'] == 'a' else []),
   'At the Wutong temple near Caishi, Chen Youliang\'s men smashed Xu Shouhui\'s head with an iron mace; Chen took the throne there as emperor of Han.',
   '陈友谅于采石五通庙遣壮士以铁挝击碎徐寿辉之首，即于其地称汉帝。', src=SRC_T)
ev('Battle of Longwan', '龙湾之战', 'evt.battle', 1360, 1360, [(HAN, 'affected'), (MING, 'party')],
   'Lured by Kang Maocai\'s false letter, Chen Youliang\'s fleet attacked Nanjing; at Longwan the tide fell, hundreds of ships ran aground and Taiping was lost.',
   '陈友谅为康茂才诈书所诱，以舟师攻应天；战于龙湾，潮落舟胶，亡战舰数百，遂弃太平。', src=SRC_H)
ev('Siege of Hongdu', '洪都之战', 'evt.siege', 1363, 1363, [(HAN, 'party'), (MING, 'affected')],
   'Chen Youliang\'s tower-ship fleet besieged Nanchang for three months; Zhu Wenzheng and Deng Yu held it until Zhu Yuanzhang\'s relief army came.',
   '陈友谅以楼船围南昌三月，朱文正、邓愈坚守，至朱元璋援军至。', src=SRC_H)
d.link_event(POYANG, HAN, 'party', source=W + ';' + MS123)
ev('Siege of Wuchang', '武昌之役', 'evt.siege', 1363, 1364, [(HAN, 'affected', 'end'), (MING, 'party')],
   'Zhu Yuanzhang besieged Wuchang twice; after Chang Yuchun captured the chancellor Zhang Bixian, Chen Li surrendered (second month of 1364).',
   '朱元璋两度亲征武昌；常遇春擒丞相张必先，陈理遂降（1364年二月）。', src=SRC_H)

# measures and ratings of Tianwan (and of the Chen Han phase under D1 b)
M(ids(TIAN)[0], 400, 1358, 'enwiki;zhwiki;' + MS123, 9, 1358,
  'Estimate at 1358, after Chen Youliang\'s conquests in Jiangxi: most of Hubei and Jiangxi with parts of Hunan, Anhui and Fujian (about 400 thousand km²; the '
  'gains of 1352 in Zhejiang were not held; no Cliopatria polygon). ' + DENS_N,
  '1358年陈友谅取江西后之估计：湖北、江西之大半及湖南、安徽、福建之一部（约40万平方公里；1352年浙江之所得未能据守；Cliopatria无多边形）。' + DENS_Z)
G_T = dict(econ=D_('Lived by plunder; "what it took it could not keep" (Ming shi).', '以掠夺为生；“所得不能守”（《明史》）。'),
           mil=C_('Overran Hubei and Jiangxi and took Hangzhou within a year (1352).', '一年之内略湖北、江西，陷杭州（1352年）。'),
           cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
           tech=TECH_C,
           gov=D_('An emperor in name; Ni Wenjun and then Chen Youliang held power.', '徒拥帝号；倪文俊、陈友谅相继专权。'),
           soc=D_('Officials and garrisons killed; the emperor murdered by his own general.', '官吏守军多被杀；皇帝为部将所弑。'))
G_H = dict(econ=C_('Held the granaries of Jiangxi and Huguang; a lavish court.', '据江西、湖广之粮仓；宫廷奢侈。'),
           mil=C_('Huge fleets, but beaten at Longwan (1360) and Lake Poyang (1363).', '舟师庞大，然败于龙湾（1360年）、鄱阳湖（1363年）。'),
           cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
           tech=C_('Iron-plated tower ships of three decks, with stables on board.', '三层楼船，裹铁，上置走马棚。'),
           gov=C_('A working central government; regional commanders often defected.', '中央政府尚能运作；地方将领屡叛。'),
           soc=D_('Founded by murder; cities and generals went over to Zhu.', '以弑逆立国；城邑将领多归朱元璋。'))
if SW['D1'] == 'a':
    M(ids(HAN)[0], 550, 1360, 'enwiki;zhwiki;' + MS123, 13, 1360,
      'Estimate at 1360: "all the land of Jiangxi and Huguang" (Ming shi ch. 123) — Hubei, Jiangxi, most of Hunan and Anqing (about 550 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '1360年之估计：“盡有江西、湖廣之地”（《明史》卷一百二十三）——湖北、江西、湖南大半及安庆（约55万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(TIAN, [G_T]); rate(HAN, [G_H])
else:
    M(ids(TIAN)[1], 550, 1360, 'enwiki;zhwiki;' + MS123, 13, 1360,
      'Estimate at 1360: "all the land of Jiangxi and Huguang" (Ming shi ch. 123) — Hubei, Jiangxi, most of Hunan and Anqing (about 550 thousand km²; no Cliopatria polygon). ' + DENS_N,
      '1360年之估计：“盡有江西、湖廣之地”（《明史》卷一百二十三）——湖北、江西、湖南大半及安庆（约55万平方公里；Cliopatria无多边形）。' + DENS_Z)
    rate(TIAN, [G_T, G_H])

# ================================================================== 3. Song (Han Lin'er), 1355–1363 (D2 a) or 1355–1366 (D2 b)
SRC_S = W + ';' + MS122
END_S = '1363' if SW['D2'] == 'a' else '1366'
TS = TIER(1355, 'the Yuan court records used by the Yuan shi; Zhu Yuanzhang\'s own use of the Longfeng era', '《元史》所据元廷记录；朱元璋奉龙凤年号')
s_end_en = ('Ends 1363 (S114 D2 a): Zhang Shicheng\'s general Lü Zhen took Anfeng and killed Liu Futong (second month of 1363); Zhu Yuanzhang drove him off '
            '"and took Han Lin\'er back, lodging him at Chuzhou". From then on the court had no territory, army or revenue of its own and lived under its '
            'nominal vassal\'s protection (I1, I3; §3.3a: a court without its own government does not continue a span). Nominal end: 1366 (Han Lin\'er '
            'drowned crossing the Yangtze at Guabu, twelfth month of 1366, when Liao Yongzhong was bringing him to Nanjing; Zhu dropped the Longfeng era '
            'and counted the next year as "Wu 1"). ') if SW['D2'] == 'a' else (
            'Ends 1366 (S114 D2 b): after Lü Zhen took Anfeng and killed Liu Futong (1363), Zhu Yuanzhang lodged Han Lin\'er at Chuzhou, still honoured as '
            'emperor and still dating by Longfeng, until he drowned crossing the Yangtze at Guabu (twelfth month of 1366). ')
s_end_zh = ('1363年而止（S114 D2 a）：1363年二月张士诚部将吕珍陷安丰，杀刘福通；朱元璋击走吕珍，“以林兒歸，居之滁州”。此后朝廷无自有之领土、军队与财赋，'
            '寄身于其名义藩属之下（I1、I3；§3.3a：无本国政府之朝廷不续存续期）。名义终止：1366年（十二月廖永忠迎林儿赴应天，至瓜步覆舟沉江；朱元璋遂废龙凤年号，'
            '以次年为吴元年）。') if SW['D2'] == 'a' else (
            '1366年而止（S114 D2 b）：1363年吕珍陷安丰、杀刘福通后，朱元璋居林儿于滁州，仍奉为帝，仍用龙凤年号，至1366年十二月于瓜步渡江覆舟而死。')
SONG = newp('song_han', fields={'name_en': 'Song', 'name_zh': '宋', 'qualifier_en': 'Han Lin\'er', 'qualifier_zh': '韩林儿', 'founder_en': 'Liu Futong', 'founder_zh': '刘福通'},
    spans=[{'start': '1355', 'end': END_S, 'certainty': 'certain' if SW['D2'] == 'b' else 'probable', 'source': SRC_S,
            'note_en': 'From the enthronement at Bozhou (second month of 1355): Liu Futong, who had led the Red Turbans of Yingzhou since Han Shantong\'s death '
                       '(1351), found Han Shantong\'s son Han Lin\'er at Dangshan, "brought him to Bozhou, where he usurped the title of emperor, also called the '
                       'Lesser King of Light, named the state Song and the era Longfeng", building a palace with timber from the Taiqing temple (Ming shi ch. 122). '
                       'Liu Futong, chancellor after killing Du Zundao, held the real power. Driven from Bozhou (end of 1356), the court held Anfeng; in 1357 '
                       'three armies marched north — Mao Gui through Shandong to the approaches of Dadu (1358), Guan Xiansheng across Shanxi to burn Shangdu '
                       '(1358) and on to Liaoyang and Goryeo, Bai Buxin into Shaanxi — and Liu Futong took Bianliang (Kaifeng) and made it the capital (fifth '
                       'month of 1358). But "the commanders in the field did not obey", "towns taken were lost again" and only Mao Gui governed Shandong for '
                       'three years. Chaghan Temür besieged Bianliang for over a hundred days and the court fled back to Anfeng (eighth month of 1359). Zhu '
                       'Yuanzhang held Jiangnan in its name (its Jiangnan province from 1356, Duke of Wu 1361) but under his own control: a nominal vassal '
                       '(Ming P00664, from 1356; S99 D1). ' + s_end_en + 'I1: its own emperor, chancellor, army and war with the Yuan. ' + I3_EN + TS[0],
            'note_zh': '自亳州即位（1355年二月）起：韩山童死后（1351年）统领颍州红巾之刘福通，访得山童之子韩林儿于砀山，“迎至亳，僭稱皇帝，又號小明王，建國曰宋，'
                       '建元龍鳳”，拆鹿邑太清宫材治宫阙（《明史》卷一百二十二）。刘福通杀杜遵道，自为丞相，事权一归福通。1356年底失亳州，奉林儿守安丰；1357年三路北伐——'
                       '毛贵经山东逼大都（1358年），关先生越山西焚上都（1358年），转掠辽阳、高丽，白不信入关中——刘福通1358年五月取汴梁，迎林儿都之。然“諸將在外者率不遵約束”，'
                       '“數攻下城邑，元兵亦數從其後復之”，唯毛贵据山东三年。察罕帖木儿围汴梁百余日，1359年八月福通挟林儿奔还安丰。朱元璋以其名义据江南（1356年为其江南行省，'
                       '1361年封吴国公），而实自主：名义藩属（明P00664，自1356年；S99 D1）。' + s_end_zh + 'I1：自有皇帝、丞相、军队，与元交战。' + I3_ZH + TS[1]}],
    phases=[P(1355, int(END_S), 'Reign of Han Lin\'er', '韩林儿时期',
              'From the enthronement at Bozhou (1355): the Red Turban Song under Liu Futong, its northern expeditions (1357–1359) and capital at Bianliang (1358–1359), '
              'then Anfeng, until ' + ('Lü Zhen took Anfeng (1363).' if SW['D2'] == 'a' else 'Han Lin\'er drowned at Guabu (1366), from 1363 under Zhu Yuanzhang\'s protection.'),
              '自亳州即位（1355年）起：刘福通主政之红巾宋，1357—1359年北伐，1358—1359年都汴梁，后居安丰，至' +
              ('1363年吕珍陷安丰。' if SW['D2'] == 'a' else '1366年林儿于瓜步溺死（1363年起受朱元璋保护）。'))],
    src=SRC_S, reason='Song (Han Lin\'er) 1355–' + END_S + ', a Red Turban state (S86 C143; S114 D2 ' + SW['D2'] + ')')
d.add_name(SONG, 'official', 'Great Song', '大宋', start='1355', end=END_S, source=MS122, note_en='"The heavens of the Great Song open again"', note_zh='“日月重开大宋天”')
d.add_name(SONG, 'historiographic', 'Han Song', '韩宋', start='1355', end=END_S, source=Z, note_en='Modern name distinguishing it from Xu Shouhui\'s Song', note_zh='今人用以别于徐宋')
add(SONG, 'Han Lin\'er', '韩林儿', 1355, int(END_S), alt_en='Lesser King of Light', alt_zh='小明王', src=SRC_S,
    nen='Emperor from the second month of 1355 (era Longfeng), in name only' + (' (to 1363; he lived under Zhu Yuanzhang\'s protection at Chuzhou until he drowned in 1366)' if SW['D2'] == 'a' else '; drowned at Guabu (twelfth month of 1366)'),
    nzh='1355年二月即位（年号龙凤），徒拥虚名' + ('（至1363年；其后寄居滁州，受朱元璋保护，1366年溺死）' if SW['D2'] == 'a' else '；1366年十二月瓜步溺死'))
add(SONG, 'Du Zundao', '杜遵道', 1355, 1355, title='title.chengxiang', role='effective_ruler', src=MS122,
    nen='Chancellor and favourite at the founding; beaten to death on Liu Futong\'s orders', nzh='开国丞相，宠用事；为刘福通遣甲士挝杀')
add(SONG, 'Liu Futong', '刘福通', 1355, 1363, title='title.chengxiang', role='effective_ruler', src=SRC_S,
    nen='Chancellor and Grand Guardian, "all power returned to Futong"; killed when Lü Zhen took Anfeng (1363; some sources have him survive to 1366)',
    nzh='丞相、太保，“事權一歸福通”；1363年吕珍陷安丰被杀（一说至1366年）')
chinese(SONG, 1355, int(END_S), SRC_S, 'An emperor of the White Lotus house with a secretariat and military council; power with the chancellor Liu Futong',
        '白莲教主之家为帝，置中书省、枢密院；实权在丞相刘福通', rel_en='The White Lotus faith in Maitreya and the King of Light, the creed of Han Shantong\'s house',
        rel_zh='韩氏世传之白莲教弥勒、明王信仰')
attr(SONG, 'capital', 'place.bozhou', 'seat', 1355, 1356, primary='false', src=MS122, nen='Bozhou, with a palace built from the Taiqing temple\'s timber', nzh='亳州，拆太清宫材治宫阙')
attr(SONG, 'capital', 'place.shouchun', 'seat', 1356, 1358, src=MS122, nen='Anfeng (Shouchun), after the loss of Bozhou; again from 1359', nzh='安丰（寿春），失亳州后；1359年起再居之')
attr(SONG, 'capital', 'place.kaifeng', 'seat', 1358, 1359, primary='false', src=MS122, nen='Bianliang, the old Northern Song capital (fifth month of 1358 to the eighth month of 1359)', nzh='汴梁，北宋故都（1358年五月至1359年八月）')
attr(SONG, 'capital', 'place.shouchun', 'seat', 1359, 1363, primary='false', src=MS122, nen='Anfeng again, until Lü Zhen took it (1363)', nzh='复居安丰，至1363年吕珍陷之')
if SW['D2'] == 'b':
    attr(SONG, 'capital', 'place.chuzhou_anhui', 'seat', 1363, 1366, primary='false', src=MS122, nen='Chuzhou, under Zhu Yuanzhang\'s protection', nzh='滁州，受朱元璋保护')
d.add_relation(SONG, YUAN, 'split_from', start=1355, certainty='certain', source=MS122, note_en='The Red Turban rising of Yingzhou (1351) under Liu Futong', note_zh='刘福通颍州红巾起事（1351年）')
d.add_relation(MING, SONG, 'vassal_of', start=1356, end=int(END_S), certainty='certain', source=W + ';' + MS122,
               note_en='Nominal: Zhu Yuanzhang held Jiangnan as the Song\'s Jiangnan province (1356; Duke of Wu 1361) and dated by Longfeng, under his own control (S99 D1)',
               note_zh='名义上：朱元璋以宋之江南行省（1356年；1361年封吴国公）据江南，奉龙凤年号，而实自主（S99 D1）')
d.add_relation(SONG, MING, 'merged_into', start=int(END_S), source=MS122,
               note_en='Han Lin\'er passed into Zhu Yuanzhang\'s protection at Chuzhou (1363)' if SW['D2'] == 'a' else 'Han Lin\'er drowned at Guabu; Zhu Yuanzhang dropped the Longfeng era',
               note_zh='林儿入朱元璋保护，居滁州（1363年）' if SW['D2'] == 'a' else '林儿瓜步溺死；朱元璋废龙凤年号')
d.link_event(RT, SONG, 'party', source=W)
ev('Red Turban northern expeditions', '红巾军北伐', 'evt.war', 1357, 1359, [(SONG, 'party'), (YUAN, 'party')],
   'Song armies marched north in three columns: Mao Gui to the approaches of Dadu, Guan Xiansheng through Shanxi to burn Shangdu and on to Liaoyang and Goryeo, Bai Buxin into Shaanxi.',
   '宋军分三路北伐：毛贵逼大都，关先生越太行焚上都、转掠辽阳及高丽，白不信入关中。', src=SRC_S)
ev('Siege of Bianliang', '汴梁之围', 'evt.siege', 1359, 1359, [(SONG, 'affected'), (YUAN, 'party')],
   'Chaghan Temür ringed the Song capital with the armies of Qin and Jin; after more than a hundred days Liu Futong fled with Han Lin\'er to Anfeng, losing the palace women and seals.',
   '察罕帖木儿发秦、晋之师环城而垒；婴城百余日，刘福通挟林儿奔安丰，后宫官属符玺尽没。', src=SRC_S)
ev('Siege of Anfeng', '安丰之战', 'evt.siege', 1363, 1363, [(SONG, 'affected', 'end' if SW['D2'] == 'a' else ''), (MING, 'party')],
   'Zhang Shicheng\'s general Lü Zhen took Anfeng and killed Liu Futong; Zhu Yuanzhang drove him off and took Han Lin\'er to Chuzhou.',
   '张士诚部将吕珍陷安丰，杀刘福通；朱元璋击走吕珍，迎林儿居滁州。', src=SRC_S)
M(ids(SONG)[0], 350, 1358, 'enwiki;zhwiki;' + MS122, 6, 1358,
  'Estimate at 1358, with the capital at Bianliang: eastern Henan, northern Anhui and Mao Gui\'s Shandong (about 350 thousand km²; the columns in Shanxi, Shaanxi '
  'and beyond held no territory; Zhu Yuanzhang\'s Jiangnan counts to Ming (I1); no Cliopatria polygon). ' + DENS_N,
  '1358年都汴梁时之估计：河南东部、安徽北部及毛贵之山东（约35万平方公里；山西、陕西诸路军未据其地；朱元璋之江南计入明（I1）；Cliopatria无多边形）。' + DENS_Z)
rate(SONG, [dict(
    econ=D_('Armies lived by plunder; towns taken were soon lost again.', '诸军以掠为食；所下城邑旋复失之。'),
    mil=C_('Columns reached Shangdu, Liaoyang and Goryeo (1358–1359).', '诸路军远至上都、辽阳及高丽（1358—1359年）。'),
    cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
    tech=TECH_C,
    gov=D_('"Its commands were not obeyed" (Ming shi); the generals were Liu Futong\'s equals.', '“威令不行”（《明史》）；诸将皆福通故等夷。'),
    soc=D_('Burning and plunder; some armies "ate the old and weak" (Ming shi).', '所过焚劫，“至啖老弱为粮”（《明史》）。'))])

# ================================================================== 4. Wu (Zhang Shicheng), 1353–1367
SRC_Z = W + ';' + MS123
TZ = TIER(1353, 'the Yuan court records used by the Yuan shi and Zhu Yuanzhang\'s letter of 1356 in the Ming shi', '《元史》所据元廷记录及《明史》所载朱元璋1356年致书')
WU = newp('wu_zhang', fields={'name_en': 'Wu', 'name_zh': '吴', 'qualifier_en': 'Zhang Shicheng', 'qualifier_zh': '张士诚', 'founder_en': 'Zhang Shicheng',
                              'founder_zh': '张士诚', 'enwiki': 'Zhang Shicheng\'s state'},
    spans=[{'start': '1353', 'end': '1367', 'certainty': 'certain', 'source': SRC_Z,
            'note_en': 'From the salt workers\' rising at Taizhou (1353): the salt boatman Zhang Shicheng killed the bowman Qiu Yi and the rich salt merchants, took '
                       'Taizhou and Xinghua, refused a Yuan commission, took Gaoyou "and called himself King Cheng, usurping the name Great Zhou, with the era '
                       'Tianyou. This was the year 1353" (Ming shi ch. 123; zhwiki and enwiki date the proclamation to the first month of 1354). He held '
                       'Gaoyou against Toghto\'s grand army (1354), crossed the Yangtze and took Pingjiang (Suzhou), which he renamed Longping and made his '
                       'capital (second month of 1356), with Huzhou, Songjiang and Changzhou. Pressed by Zhu Yuanzhang and Yang Wanzhe, he submitted to the '
                       'Yuan as Grand Commandant (1357) and shipped about 110,000 shi of grain a year to Dadu, but "although he gave up the false title, he held '
                       'his armies and lands as before" (Ming shi): nominal submission, not a gap (I1; §3.3a). He took Hangzhou (1358) and in the ninth month '
                       'of 1363 made himself King of Wu again, stopped the grain and confined the Yuan minister Dashi Temür; his realm then ran "south to '
                       'Shaoxing, north beyond Xuzhou … over two thousand li, with several hundred thousand armoured men". Ends 1367: Zhu Yuanzhang took the '
                       'lands north of the Yangtze (1365–1366), then Huzhou and Hangzhou, and besieged Suzhou for ten months; the city fell in the ninth month '
                       'of 1367, and Zhang hanged himself in captivity at Nanjing. "From his rising to his fall, fourteen years in all" (Ming shi). Label: Wu, '
                       'the latest name, since no name covers two-thirds of the span (§8 v1.25); historiographic Eastern Wu, beside Zhu Yuanzhang\'s Western Wu '
                       '(P00664, S99). I1: its own king, army, revenue and wars. ' + I3_EN + TZ[0],
            'note_zh': '自泰州盐丁起事（1353年）起：操舟运盐之张士诚杀弓手丘义及诸富家，陷泰州、兴化，拒元万户告身，袭据高邮，“自稱誠王，僭號大周，建元天祐。是歲至正十三年也”'
                       '（《明史》卷一百二十三；中英文维基系称王于1354年正月）。1354年守高邮拒脱脱大军；渡江，1356年二月陷平江，改为隆平府而都之，并有湖州、松江、常州诸路。'
                       '为朱元璋、杨完者所逼，1357年降元，授太尉，岁自海道输粮十一万石于大都，然“雖去偽號，擅甲兵土地如故”（《明史》）：名义归附，非中断（I1；§3.3a）。'
                       '1358年取杭州；1363年九月复自立为吴王，元征粮不复与，幽达识帖睦迩；其时所据“南抵紹興，北逾徐州……二千餘里，帶甲數十萬”。1367年而止：'
                       '朱元璋取江北（1365—1366年），继取湖州、杭州，围苏州十月，1367年九月城破，张士诚被俘，至金陵自缢。“士誠自起至亡，凡十四年”（《明史》）。'
                       '称“吴”：无一名号占存续期三分之二，取最后之名（§8 v1.25）；史称东吴，以别于朱元璋之西吴（P00664，S99）。I1：自有王号、军队、财赋与战争。' + I3_ZH + TZ[1]}],
    phases=[P(1353, 1367, 'Reign of Zhang Shicheng', '张士诚时期',
              'From the rising at Taizhou (1353): King Cheng of Great Zhou at Gaoyou, from 1356 at Suzhou, a nominal Yuan Grand Commandant (1357–1363) and King of Wu '
              '(1363), until Suzhou fell to Zhu Yuanzhang (1367).',
              '自泰州起事（1353年）起：高邮之大周诚王，1356年移都苏州，1357—1363年名义上为元太尉，1363年称吴王，至1367年苏州为朱元璋所破。')],
    src=SRC_Z, reason='Wu (Zhang Shicheng) 1353–1367, a Red Turban–era state (S86 C145; S114)')
d.add_name(WU, 'official', 'Great Zhou', '大周', start='1353', end='1357', source=MS123, note_en='Proclaimed at Gaoyou (1353, or the first month of 1354) with the era Tianyou', note_zh='于高邮所建（1353年，或1354年正月），年号天祐')
d.add_name(WU, 'official', 'Wu', '吴', start='1363', end='1367', source=MS123, note_en='Zhang Shicheng King of Wu from the ninth month of 1363', note_zh='1363年九月张士诚自立为吴王')
d.add_name(WU, 'historiographic', 'Eastern Wu', '东吴', start='1363', end='1367', source=Z, note_en='Distinguishing it from Zhu Yuanzhang\'s Western Wu (Ming P00664)', note_zh='以别于朱元璋之西吴（明P00664）')
add(WU, 'Zhang Shicheng', '张士诚', 1353, 1357, title='title.king_wang', alt_en='King Cheng; Zhang Jiusi', alt_zh='诚王；张九四', src=SRC_Z,
    nen='King Cheng of Great Zhou (era Tianyou) from the seizure of Gaoyou (1353; zhwiki first month of 1354)', nzh='大周诚王（年号天祐），自据高邮（1353年；中文维基作1354年正月）')
add(WU, 'Zhang Shicheng', '张士诚', 1357, 1363, title='title.leader', src=SRC_Z,
    nen='Ruled as Yuan Grand Commandant (taiwei) after giving up the royal title, "holding his armies and lands as before"', nzh='去王号，受元太尉，“擅甲兵土地如故”')
add(WU, 'Zhang Shicheng', '张士诚', 1363, 1367, title='title.king_wang', alt_en='King of Wu', alt_zh='吴王', src=SRC_Z,
    nen='King of Wu from the ninth month of 1363; captured when Suzhou fell (ninth month of 1367) and hanged himself at Nanjing', nzh='1363年九月自立为吴王；1367年九月苏州破被俘，至金陵自缢')
chinese(WU, 1353, 1367, SRC_Z, 'A king (and from 1357 a nominal Yuan Grand Commandant) ruling through his brothers on the Yuan model',
        '诚王（1357年起名义上为元太尉），以诸弟为辅，官制仿元', rel='rel.chinese_folk_religion', rel_en='The state rites of a Chinese-style court; Zhang was hailed as Ksitigarbha reborn',
        rel_zh='汉式朝廷之祭祀；张士诚自称地藏王转世', ideo=True, ideo_en='Jiangnan literati served in its offices and court letters', ideo_zh='江南文士任其官署、典其文章')
attr(WU, 'capital', 'place.gaoyou', 'seat', 1353, 1356, primary='false', src=MS123, nen='Gaoyou, until the move to Pingjiang (1356)', nzh='高邮，至1356年迁平江')
attr(WU, 'capital', 'place.pingjiang', 'seat', 1356, 1367, src=MS123, nen='Pingjiang, renamed Longping; the palace in the Chengtian temple', nzh='平江，改隆平府；以承天寺为府第')
d.add_relation(WU, YUAN, 'split_from', start=1353, certainty='certain', source=MS123, note_en='The salt workers\' rising at Taizhou', note_zh='泰州盐丁起事')
d.add_relation(WU, YUAN, 'vassal_of', start=1357, end=1363, certainty='certain', source=MS123,
               note_en='Nominal: Yuan Grand Commandant, grain shipped to Dadu by sea; armies and lands his own', note_zh='名义上：受元太尉，海运输粮于大都；甲兵土地自主')
d.add_relation(WU, MING, 'merged_into', start=1367, source=MS123, note_en='Suzhou taken after a ten-month siege', note_zh='围苏州十月而破')
d.link_event(RT, WU, 'party', source=W)
ev('Siege of Gaoyou', '高邮之战', 'evt.siege', 1354, 1354, [(WU, 'affected'), (YUAN, 'party')],
   'Toghto\'s grand army beat Zhang Shicheng and took the outer city of Gaoyou, but the emperor dismissed Toghto and the besiegers broke up.',
   '脱脱总大军围高邮，隳其外城；城将下，顺帝解脱脱兵柄，元兵溃去。', src=SRC_Z)
ev('Siege of Pingjiang', '平江之战', 'evt.siege', 1366, 1367, [(WU, 'affected', 'end'), (MING, 'party')],
   'Xu Da and Chang Yuchun ringed Suzhou with a long wall; after ten months the city fell (ninth month of 1367) and Zhang Shicheng was taken.',
   '徐达、常遇春筑长围困平江；十月而城破（1367年九月），张士诚被俘。', src=SRC_Z)
M(ids(WU)[0], 190, 1363, 'enwiki;zhwiki;' + MS123, 11.5, 1363,
  'Estimate at 1363: "south to Shaoxing, north beyond Xuzhou … over two thousand li" (Ming shi ch. 123) — Jiangsu, northern Zhejiang and eastern Anhui (about '
  '190 thousand km²; no Cliopatria polygon). The Lower Yangzi circuits counted about 2.3 million households in 1290. ' + DENS_N,
  '1363年之估计：“南抵紹興，北逾徐州……二千餘里”（《明史》卷一百二十三）——江苏、浙北及皖东（约19万平方公里；Cliopatria无多边形）。长江下游诸路1290年约230万户。' + DENS_Z)
rate(WU, [dict(
    econ=B_('The richest rebel state: Jiangnan granaries and over half of China\'s salt.', '群雄最富：据江南粮仓，产盐过天下之半。'),
    mil=C_('Held Gaoyou against Toghto (1354) and Suzhou for ten months.', '1354年守高邮拒脱脱，守苏州十月。'),
    cult=C_('Patron of the Jiangnan literati, who staffed its offices.', '礼遇江南文士，任以官职。'),
    tech=TECH_C,
    gov=D_('A lax court; commanders bargained for posts before they would fight.', '怠于政事；将帅邀官爵田宅然后出战。'),
    soc=C_('Light levies; remembered in Suzhou ("in death, no grudge against Zhang").', '轻徭薄赋；吴人谓“死不怨泰州张”。'))])

# ================================================================== 5. Ming Xia, 1360–1371 (D3 a) or 1362–1371 (D3 b)
SRC_X = W + ';' + MS123
ST_X = '1360' if SW['D3'] == 'a' else '1362'
TX = TIER(1360, 'the records of Zhu Yuanzhang\'s court used by the Ming shi; the Xuangong stele in Ming Yuzhen\'s tomb (1366)', '《明史》所据朱元璋政权之记录；明玉珍墓《玄宫之碑》（1366年）')
x_start_en = ('From Ming Yuzhen\'s break with Chen Han (1360; S114 D3 a): Xu Shouhui\'s commander had taken Chongqing (1357) and, as Tianwan\'s governor of '
              'Longshu, the rest of Sichuan; when Chen Youliang killed Xu, he said "we were both Xu\'s subjects, and he has rebelled like this", "closed the '
              'Qutang gorge with troops and had no dealings with him", built a temple to Xu and "made himself King of Longshu" (Ming shi ch. 123 and enwiki '
              'under 1360; zhwiki the tenth month of 1361); he still dated by Xu\'s era Tianqi until 1362. I1 as for Ming 1356 (S99 D1): control of Sichuan '
              'with his own army, not his title, decides the start. In the spring of 1362 (the Xuangong stele: the first month of 1363) he took the throne '
              'at Chongqing as emperor of Great Xia, era Tiantong (an elevation of title, v1.19). ') if SW['D3'] == 'a' else (
              'From Ming Yuzhen\'s proclamation as emperor of Great Xia at Chongqing (spring of 1362, era Tiantong; the Xuangong stele: the first month of 1363; '
              'S114 D3 b). Nominal start: 1360 (Xu Shouhui\'s governor of Sichuan since 1357 broke with Chen Youliang, closed the Qutang gorge and made himself '
              'King of Longshu, still dating by Xu\'s era Tianqi). ')
x_start_zh = ('自明玉珍与陈汉决裂（1360年；S114 D3 a）起：徐寿辉部将明玉珍1357年袭取重庆，以天完陇蜀行省右丞尽定川蜀；陈友谅弑寿辉，玉珍曰“與友諒俱臣徐氏，顧悖逆如此”，'
              '“命以兵塞瞿塘，絕不與通”，立寿辉庙，“自立為隴蜀王”（《明史》卷一百二十三及英文维基系于1360年；中文维基作1361年十月）；至1362年仍用寿辉之天启年号。'
              'I1依明1356年之例（S99 D1）：以自有军队控制川蜀为准，不以名号定始年。1362年春（《玄宫之碑》作1363年正月）于重庆即皇帝位，国号夏，建元天统（升格，v1.19）。') if SW['D3'] == 'a' else (
              '自明玉珍于重庆称大夏皇帝（1362年春，年号天统；《玄宫之碑》作1363年正月；S114 D3 b）起。名义起始：1360年（1357年起为徐寿辉治蜀之明玉珍与陈友谅决裂，'
              '塞瞿塘，自立为陇蜀王，仍用寿辉之天启年号）。')
XIA = newp('ming_xia', fields={'name_en': 'Ming Xia', 'name_zh': '明夏', 'founder_en': 'Ming Yuzhen', 'founder_zh': '明玉珍', 'enwiki': 'Ming Xia'},
    spans=[{'start': ST_X, 'end': '1371', 'certainty': 'probable' if SW['D3'] == 'a' else 'certain', 'source': SRC_X,
            'note_en': x_start_en + 'On the Zhou model he set up six ministers (later a secretariat and military council), divided Sichuan into eight circuits, issued '
                       'a calendar and coins, opened an imperial academy and examinations and taxed a tenth, "and the people of Shu found it convenient and '
                       'peaceful"; Maitreya worship was the state religion (zhwiki). His armies drove the Prince of Liang from Kunming (1363) but withdrew; '
                       '"its picked troops numbered under ten thousand". His son Ming Sheng succeeded aged ten (1366, era Kaixi) under the Empress Dowager '
                       'Peng, while the ministers fought among themselves. Ends 1371: Tang He and Liao Yongzhong broke the iron chains across the Qutang '
                       'gorge and Fu Youde took Chengdu; Ming Sheng surrendered at Chongqing (sixth month of 1371) and was made Marquis of Guiyi. I1: its own '
                       'ruler, army, revenue and diplomacy (envoys to Zhu Yuanzhang, war in Yunnan). ' + I3_EN + TX[0],
            'note_zh': x_start_zh + '仿周制设六卿（后改中书省、枢密院），分蜀地为八道，颁历铸钱，设国子监、开进士科，赋税十取其一，“蜀人悉便安之”；奉弥勒教为国教（中文维基）。'
                       '1363年遣兵攻云南，梁王走金马山，旋引还；“勝兵不滿萬人”。1366年子明昇十岁嗣位（改元开熙），彭太后同听政，诸大臣不相下。1371年而止：汤和、廖永忠'
                       '破瞿塘铁索飞桥，傅友德下成都；六月明昇于重庆出降，封归义侯。I1：自有君主、军队、财赋与外交（遣使朱元璋，用兵云南）。' + I3_ZH + TX[1]}],
    phases=[P(int(ST_X), 1371, 'Ming Yuzhen and Ming Sheng', '明玉珍、明昇时期',
              ('From the break with Chen Han (1360): Ming Yuzhen as King of Longshu, from 1362 emperor of Great Xia at Chongqing' if SW['D3'] == 'a' else
               'From the proclamation of Great Xia at Chongqing (1362): Ming Yuzhen as emperor') +
              ', then the boy Ming Sheng under the Empress Dowager Peng (1366), until the Ming conquest of Sichuan (1371).',
              ('自与陈汉决裂（1360年）起：明玉珍为陇蜀王，1362年于重庆称大夏皇帝' if SW['D3'] == 'a' else '自于重庆称大夏（1362年）起：明玉珍为皇帝') +
              '，1366年幼子明昇嗣位、彭太后听政，至1371年明军平蜀。')],
    src=SRC_X, reason='Ming Xia ' + ST_X + '–1371, a Red Turban state (S86 C146; S114 D3 ' + SW['D3'] + ')')
if SW['D3'] == 'a':
    d.add_name(XIA, 'official', 'Longshu', '陇蜀', start='1360', end='1362', source=MS123, note_en='The realm of Ming Yuzhen as King of Longshu', note_zh='明玉珍为陇蜀王时之国')
    add(XIA, 'Ming Yuzhen', '明玉珍', 1360, 1362, title='title.king_wang', alt_en='King of Longshu', alt_zh='陇蜀王', cert='probable', src=SRC_X,
        nen='King of Longshu from the break with Chen Youliang (Ming shi 1360; zhwiki tenth month of 1361), still dating by Xu Shouhui\'s era Tianqi', nzh='与陈友谅决裂后为陇蜀王（《明史》1360年；中文维基1361年十月），仍用徐寿辉天启年号')
d.add_name(XIA, 'official', 'Great Xia', '大夏', start='1362', end='1371', source=MS123, note_en='Proclaimed at Chongqing with the era Tiantong', note_zh='于重庆所建，年号天统')
add(XIA, 'Ming Yuzhen', '明玉珍', 1362, 1366, src=SRC_X, nen='Emperor of Great Xia (era Tiantong) from the spring of 1362 (the Xuangong stele: first month of 1363); died spring 1366, temple name Taizu',
    nzh='1362年春称大夏皇帝（年号天统；《玄宫之碑》作1363年正月）；1366年春卒，庙号太祖')
add(XIA, 'Ming Sheng', '明昇', 1366, 1371, src=SRC_X, nen='Succeeded aged ten (era Kaixi); surrendered at Chongqing (sixth month of 1371), Marquis of Guiyi; exiled to Goryeo (1372)',
    nzh='十岁嗣位（年号开熙）；1371年六月于重庆出降，封归义侯；1372年徙高丽')
add(XIA, 'Empress Dowager Peng', '彭太后', 1366, 1371, title='title.empress_regent_shezhenghuangtaihou', role='regent', src=MS123,
    nen='"Heard the government together" with her son Ming Sheng; urged the surrender of 1371', nzh='与明昇“同聽政”；1371年劝降')
chinese(XIA, int(ST_X), 1371, SRC_X, 'An emperor with six ministers on the Zhou model, later a secretariat and military council; eight circuits',
        '皇帝仿周制设六卿，后改中书省、枢密院；分蜀地为八道', rel_cert='', rel_en='Maitreya worship as the state religion (zhwiki)', rel_zh='奉弥勒教为国教（中文维基）',
        ideo=True, ideo_en='An imperial academy, examinations and the ancestral and earth altars', ideo_zh='设国子监，开进士科，建社稷宗庙')
attr(XIA, 'capital', 'place.chongqing', 'seat', int(ST_X), 1371, src=MS123, nen='Chongqing', nzh='重庆')
d.add_relation(TIAN, XIA, 'succeeded_by', start=1360 if SW['D3'] == 'a' else '', certainty='probable', source=MS123,
               note_en='Tianwan\'s governor of Sichuan broke with Chen Youliang and kept Xu Shouhui\'s cult and era', note_zh='天完治蜀之臣与陈友谅决裂，奉寿辉之庙及年号')
d.add_relation(XIA, MING, 'merged_into', start=1371, source=MS123, note_en='Ming Sheng surrendered at Chongqing', note_zh='明昇于重庆出降')
d.link_event(RT, XIA, 'party', source=W)
ev('Xia expedition to Yunnan', '夏攻云南', 'evt.war', 1363, 1364, [(XIA, 'party'), (YUAN, 'party')],
   'Three Xia columns marched on Yunnan; Wan Sheng drove the Yuan Prince of Liang from Kunming, but withdrew when the prince returned with Dali troops.',
   '夏遣兵三道攻云南；万胜深入，元梁王走营金马山；梁王挟大理兵来击，万胜孤军引还。', src=SRC_X)
ev('Ming conquest of Sichuan', '明平蜀之役', 'evt.invasion', 1371, 1371, [(XIA, 'affected', 'end'), (MING, 'party')],
   'Tang He and Liao Yongzhong forced the iron-chained Qutang gorge while Fu Youde came down from Shaanxi; Ming Sheng surrendered at Chongqing.',
   '汤和、廖永忠破瞿塘铁索飞桥，傅友德自秦陇南下；明昇于重庆出降。', src=SRC_X)
M(ids(XIA)[0], 320, 1365, 'enwiki;zhwiki;' + MS123, 1.6, 1365,
  'Estimate at 1365: the Sichuan basin and its rim, "south not beyond Bozhou, north not beyond Hanzhong" (Ming shi ch. 123) (about 320 thousand km²; no Cliopatria '
  'polygon). Sichuan had not recovered from the Mongol conquest; the first Ming register (1393) counted about 1.5 million people. ' + DENS_N,
  '1365年之估计：四川盆地及其周缘，“南不過播州，北不過漢中”（《明史》卷一百二十三）（约32万平方公里；Cliopatria无多边形）。蒙古征服后川蜀未复，明初（1393年）户籍约150万口。' + DENS_Z)
rate(XIA, [dict(
    econ=C_('A tax of one tenth and its own coinage.', '赋税十取其一，自铸钱币。'),
    mil=D_('"Picked troops under ten thousand"; the Yunnan campaign failed.', '“勝兵不滿萬人”；攻云南无功。'),
    cult=C_('An imperial academy, examinations and ancestral temples on the Zhou model.', '设国子监、开进士科，建宗庙，仿周制。'),
    tech=TECH_C,
    gov=C_('Six ministers and eight circuits; factional killings under the boy emperor.', '设六卿、分八道；幼主时大臣相攻杀。'),
    soc=C_('"The people of Shu found it convenient and peaceful" (Ming shi).', '“蜀人悉便安之”（《明史》）。'))])

# ================================================================== 6. Exclusion records (no switch)
I3_TAIL_EN = ' Under about a year (I3).'
I3_TAIL_ZH = '不足约一年（I3）。'
SWEEP_EN = 'S114 era-name sweep (zhwiki navbox 元朝年号, group 起事政權; only Wikipedia was read for this record): '
SWEEP_ZH = 'S114年号普查（中文维基元朝年号导航之“起事政權”；此条只读维基百科）：'
RECS = [
    # name_en, name_zh, start, end, outcome, related, reason_en, reason_zh, source
    ('Du Keyong\'s rising (Wancheng)', '杜可用（万乘）', 1280, 1280, 'i3', YUAN,
     SWEEP_EN + 'The White Lotus leader of Duchang called himself "Heavenly King" with the era Wancheng (fourth month of 1280) and was taken and killed by Shi Bi\'s army: about a month.',
     SWEEP_ZH + '都昌白莲教首领杜可用称天王，年号万乘（1280年四月），为史弼之军所擒杀：约一月。', ERA),
    ('Chen Diaoyan\'s rising (Changtai)', '陈吊眼（昌泰）', 1281, 1282, 'i3', YUAN,
     SWEEP_EN + 'The She leader Chen Diaoyan, who had held some fifty stockades round Zhangzhou since 1278 without a state of his own, called himself "Great King '
     'who founded the state and guards Min" (1281; Qiu Xichun of Nanjian took a like title) with the era Changtai (eighth month); Gao Xing broke fifteen '
     'stockades in the intercalary eighth month and Chen, in flight, was taken and beheaded (third month of 1282): the proclaimed state held its forts for weeks.',
     SWEEP_ZH + '畲族首领陈吊眼1278年起据漳州五十余寨而未称国，1281年称“镇闽开国大王”（南剑州邱细春亦称“镇国开国大王”），八月建元昌泰；闰八月高兴破其十五寨，'
     '陈吊眼逃至千壁岭，1282年三月被擒斩：称国后据寨仅数周。', ERA),
    ('Lin Guifang and Zhao Liangqian\'s rising (Yankang)', '林桂方、赵良钤（延康）', 1283, 1283, 'i3', YUAN,
     SWEEP_EN + 'The Fujian rebels Lin Guifang and Zhao Liangqian proclaimed the era Yankang (also given as Jiankang) in the third month of 1283: about a month.',
     SWEEP_ZH + '福建起事者林桂方、赵良钤建元延康（一作建康），1283年三月：约一月。', ERA),
    ('Huang Hua\'s restored Song (Xiangxing)', '黄华之复宋（祥兴）', 1283, 1284, 'i3', YUAN,
     SWEEP_EN + 'Huang Hua, a Zhenghe salt worker who had served the Yuan, rose again with the "Toutuo army" (tenth month of 1283), dating by the last Song '
     'emperor\'s era as "Xiangxing 5"; he took Pucheng, Jianning and Chong\'an but burned himself to death when Liu Guojie stormed the Chiyan stockade (spring of 1284): about five months.',
     SWEEP_ZH + '政和盐夫黄华降元后，1283年十月复起，号“头陀军”，用宋末帝年号称“祥兴五年”，陷浦城、建宁、崇安，1284年春刘国杰破赤岩寨，黄华自焚死：约五个月。', ERA),
    ('Yang Zhenlong\'s Great Xing (Anding)', '杨镇龙之大兴国（安定）', 1289, 1289, 'i3', YUAN,
     SWEEP_EN + 'The White Lotus leader of Ninghai called himself emperor of Great Xing with the era Anding (second month of 1289) and attacked Dongyang and '
     'neighbouring counties; he was beaten and captured within the year (the era ran to the tenth month): about nine months.',
     SWEEP_ZH + '宁海白莲教首领杨镇龙自号大兴国皇帝，年号安定（1289年二月），分兵攻东阳诸县，未几败被俘（年号至十月）：约九个月。', ERA),
    ('Chen Kongya\'s rising (Zhengzhi)', '陈空崖（正治）', 1297, 1297, 'i3', YUAN,
     SWEEP_EN + 'The rebel Chen Kongya proclaimed the era Zhengzhi in the tenth month of 1297: about a month.',
     SWEEP_ZH + '起事者陈空崖建元正治，1297年十月：约一月。', ERA),
    ('Cai Wujiu\'s kingdom (Ninghua)', '蔡五九之称王（宁化）', 1315, 1315, 'i3', YUAN,
     'Not in the navbox; found with it. Rising against the land survey in Ganzhou (sixth month of 1315), Cai Wujiu besieged Ningdu, took Ninghua in Fujian and '
     'made himself king; he was captured and killed on 17th day of the ninth month (zhwiki, after the Yuan shi annals): about three months. Only Wikipedia was read for this record.',
     '不在导航内，随之查得。蔡五九因经理田土于赣州起事（1315年六月），围宁都，转陷福建宁化，自立为王；九月十七日被俘杀（中文维基，据《元史·仁宗纪》）：约三个月。此条只读维基百科。', Z),
    ('Zhu Guangqing\'s Great Jin (Chifu)', '朱光卿之大金（赤符）', 1337, 1337, 'i3', YUAN,
     SWEEP_EN + 'Zhu Guangqing of Zengcheng in Guangdong named his state Great Jin with the era Chifu (first to seventh month of 1337): seven months.',
     SWEEP_ZH + '广东增城朱光卿国号大金，年号赤符（1337年正月至七月）：七个月。', ERA),
    ('Zhou Ziwang\'s rising (Prince of Zhou)', '周子旺（周王）', 1338, 1338, 'i3', YUAN,
     'Not in the navbox; found with it. Peng Yingyu\'s disciple Zhou Ziwang rose with about five thousand men at Yuanzhou as Prince of Zhou and "changed the '
     'calendar" (the Yuan shi annals give no era name) and was soon captured and killed: weeks. Only Wikipedia was read for this record.',
     '不在导航内，随之查得。彭莹玉弟子周子旺于袁州率众五千余起事，号周王，“改元”（《元史·顺帝纪》未载年号），旋被俘杀：数周。此条只读维基百科。', Z),
]
for en, zh, s, e, out, rel, ren, rzh, src in RECS:
    tail_en = I3_TAIL_EN if out == 'i3' else ''
    tail_zh = I3_TAIL_ZH if out == 'i3' else ''
    X(name_en=en, name_zh=zh, start=s, end=e, outcome=out, related_polity_id=rel, reason_en=ren + tail_en, reason_zh=rzh + tail_zh, source=src)

d.save()
print('S114 new polities:', NEW, 'switches:', SW)
