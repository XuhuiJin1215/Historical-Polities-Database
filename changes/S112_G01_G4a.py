"""S112 — S3-G01-G4a: East Asia gap-filling 907–1500, part 1: the regional regimes after 907, tested singly (standards v1.39: no filter after 907).
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S112-G01-G4a.md. Template: changes/S110_G01_G3d.py (new polities) and S111.

G4 was split by size (S88 rule): G4a = the regimes that carried over from the late-Tang circuits, Wuping, the Western Xi and Huilibao's Xi;
G4b = the proclaimed states of 907–1368 (sweep), Jeongan and the Red Turban states; G4c = the Tibetan and steppe states.

This script (each regime tested singly under I1–I4; a regime cut by the 875–907 filter enters from 907 with a nominal start, v1.18):
  1. Yiwu (the Wang at Dingzhou) 907–929 — add.            2. Shuofang (the Han at Lingzhou) 907–929 (D3) — add.
  3. Qianzhou (Lu Guangchou to Tan Quanbo) 907–918 — add.  4. Wuping (Liu Yan, Wang Kui, the Zhou) 951–963 — add.
  5. D2: the short post-907 remainders of four filtered regimes — Wuzhen (Lei Yangong) 907–908, Fuzhou (Wei Quanfeng) 907–909,
     Ningyuan (Pang Juzhao) 907–910, Gaozhou (Liu Changlu) 907–910 — add (a) or record as `filter` (b).
  6. D1: Fuyan (the Gao at Yanzhou) 910–930 — exclusion i1 (a) or add (b).
  7. D4: the Western Xi (Quzhu's branch at Guizhou) c. 904–936 — exclusion i1 (a) or defer (b).
  8. Huilibao's Xi (1123): exclusion i3 (eight months). Jingnan before 912: no change (span note records the test).

Switches (recommendation first):
  D1 Fuyan: 'a' exclusion i1 (Later Liang's armies took the four prefectures with the Gao brothers and Liang first named its own general Niu
     Cunjie to Baoda; Gao Wanxing came to court in person (923); his son was moved to Xingzhou at the court's order (930)) | 'b' add 910–930.
  D2 short remainders: 'a' add the four regimes from 907 (v1.39 as written: each regime after 907 is tested singly) | 'b' record them as `filter`
     exclusions running to their ends (their post-907 years are one to three years; this would need a standards line).
  D3 Shuofang start: 'a' 907 (Han Xun "seized his own circuit at the end of the Tang", year unrecorded: Xin Wudai shi ch. 40 "the history lost it")
     | 'b' c. 901 (zhwiki's first mention; no primary text read).
  D4 Western Xi: 'a' exclusion i1 | 'b' exclusion defer.

Run from the repo root:  python changes/S112_G01_G4a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S112_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S112')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
TANG, LLIANG, LTANG, WU, CHU, LZHOU, NSONG, STANG, LIAO, JIN_L = 'P00266', 'P00379', 'P00395', 'P00378', 'P00381', 'P00422', 'P00426', 'P00410', 'P00390', 'P00396'
JW132 = 'jiuwudaishi132_ws'
XW39, XW40, XW74 = 'xinwudaishi39_ws', 'xinwudaishi40_ws', 'xinwudaishi74_ws'
Z266, Z267, Z276, Z290, Z291, Z293 = 'zztj266_ws', 'zztj267_ws', 'zztj276_ws', 'zztj290_ws', 'zztj291_ws', 'zztj293_ws'
SS483, LS114 = 'songshi483_ws', 'liaoshi114_ws'

WS_NOTE = 'Read in the built-in browser on 2026-11-10 through the Wikisource API (the web fetch tool cannot reach zh.wikisource)'
for sid, cit, url in (
        (XW39, 'Ouyang Xiu, Xin Wudai shi (新五代史), ch. 39, Miscellaneous Biographies of Rulers 1 (杂传 王镕, 王处直, 刘守光), read on Chinese Wikisource', '新五代史/卷39'),
        (XW40, 'Ouyang Xiu, Xin Wudai shi (新五代史), ch. 40, Miscellaneous Biographies of Rulers 2 (杂传 李茂贞, 韩逊, 杨崇本, 高万兴 …), read on Chinese Wikisource', '新五代史/卷40'),
        (XW74, 'Ouyang Xiu, Xin Wudai shi (新五代史), ch. 74, Records of the Four Barbarians 3 (四夷附录三: 奚, 吐浑, 达靼, 党项 …), read on Chinese Wikisource', '新五代史/卷74'),
        (Z267, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 267 (Hou Liang ji 2, 908–911), read on Chinese Wikisource', '資治通鑑/卷267'),
        (Z276, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 276 (Hou Tang ji 5, 927–929), read on Chinese Wikisource', '資治通鑑/卷276'),
        (Z290, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 290 (Hou Zhou ji 1, 950–951), read on Chinese Wikisource', '資治通鑑/卷290'),
        (Z291, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 291 (Hou Zhou ji 2, 952–953), read on Chinese Wikisource', '資治通鑑/卷291'),
        (Z293, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 293 (Hou Zhou ji 4, 956), read on Chinese Wikisource', '資治通鑑/卷293'),
        (SS483, 'Toqto\'a et al., Song shi (宋史), ch. 483, Hereditary Houses 6 (世家六: 湖南周氏, 荆南高氏 …), read on Chinese Wikisource', '宋史/卷483'),
        (LS114, 'Toqto\'a et al., Liao shi (辽史), ch. 114, Rebellious Subjects (逆臣下: 奚回离保 …), read on Chinese Wikisource', '遼史/卷114')):
    d.add_source(sid, cit, 'https://zh.wikisource.org/wiki/' + url, '2026-11-10', WS_NOTE)

# ------------------------------------------------------------------ vocabulary
d.add_term('titles', source='enwiki;' + Z267, id='title.fangyushi', en='Defence Commissioner', zh='防御使', gender='m',
           note_en='Tang and Five Dynasties prefectural military office below a jiedushi', note_zh='唐五代州一级军职，位在节度使之下')
d.add_term('titles', source='enwiki;' + Z267, id='title.cishi', en='Prefect', zh='刺史', gender='m',
           note_en='Governor of a prefecture (zhou) in Tang and Five Dynasties China', note_zh='唐五代一州之长官')
for pid_, en, zh, men, mzh, lat, lon, req, nen, nzh in (
        ('place.langzhou', 'Langzhou', '朗州', 'Changde', '常德', 29.0316, 111.6985, 'Changde',
         'Langzhou (Wuling), seat of the Wuzhen and later Wuping circuits; the point is that of Changde (approximate).', '朗州（武陵），武贞军及后之武平军治所；坐标取常德（近似）。'),
        ('place.fuzhou_jiangxi', 'Fuzhou (Jiangxi)', '抚州', 'Fuzhou, Jiangxi', '抚州', 27.9493, 116.3581, 'Fuzhou, Jiangxi',
         'Fuzhou (Linchuan) in Jiangxi; the point is that of modern Fuzhou (approximate).', '江西抚州（临川）；坐标取今抚州（近似）。'),
        ('place.rongzhou', 'Rongzhou', '容州', 'Rong County', '容县', 22.8577, 110.5577, 'Rong County',
         'Rongzhou, seat of the Rong commissioner and the Ningyuan army; the point is that of Rong County, Guangxi (approximate).', '容州，容管经略使及宁远军治所；坐标取广西容县（近似）。'),
        ('place.gaozhou', 'Gaozhou', '高州', 'Gaozhou', '高州', 21.9180, 110.8530, 'Gaozhou',
         'Gaozhou in western Guangdong; the point is that of the modern city (approximate).', '粤西高州；坐标取今高州市（近似）。')):
    d.add_term('places', source='enwiki', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country='CHN', lat=lat, lon=lon, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)

# ------------------------------------------------------------------ helpers (as S110)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': 'CHN', **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.jiedushi', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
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
def han_circuit(pid, s, e, src, place, pnen, pnzh):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src='enwiki')
    attr(pid, 'language', 'lang.middle_chinese', 'official', s, e, primary='false', src='enwiki')
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, src='enwiki')
    attr(pid, 'ideology', 'ideo.confucianism', 'official', s, e, cert='probable', src='enwiki')
    attr(pid, 'government_type', 'gov.mon.absolute', '', s, e, src=src, nen=GOV_EN, nzh=GOV_ZH)
    attr(pid, 'capital', place, 'seat', s, e, src=src, nen=pnen, nzh=pnzh)
GOV_EN = ('A circuit or prefecture ruled by a governor whom its own army chose or whose heir it accepted (S108 D5); the Five Dynasties courts and '
          'neighbouring kings only confirmed him')
GOV_ZH = '藩镇或州，其帅由本军拥立或世袭（S108 D5）；五代朝廷及邻国但加授官爵'
DENS_N = 'Population estimate: no count survives for the regime; an order of magnitude from the Tang household registers of its prefectures (D11).'
DENS_Z = '人口估计：本政权无户口可考；据其诸州唐代户籍所估之数量级（D11）。'
AFTER_EN = ('Tested singly after 907 (standards v1.39: about 20–22 regimes at once around 908–910, under the I6 threshold, S111 §6). ')
AFTER_ZH = '907年后单独检验（标准v1.39：908—910年前后同时并存约20—22个政权，未达I6门槛，S111 §6）。'
def NOM(y, en, zh, x):
    return (f'Nominal start {y}: {en}; the years to 907 are cut by the I6 filter of the Tang circuits ({x}, S111) and the regime enters from 907 (v1.18). ',
            f'名义起始：{y}年（{zh}）；至907年之年份为唐末藩镇之I6筛选所截（{x}，S111），自907年计入（v1.18）。')
def TIER(y, src_en='the Five Dynasties court records used by the Jiu and Xin Wudai shi', src_zh='新旧《五代史》所据五代朝廷记录'):
    return (f'Evidence tier A (I4 v1.24): first contemporary record {y} ({src_en}).',
            f'证据等级A（I4 v1.24）：最早同时代记载为{y}年（{src_zh}）。')
I1_EN = ('I1: it kept its own army, officials and revenue, chose its own rulers or passed the post within the house, and conducted its own '
         'alliances and wars; the titles of the Five Dynasties courts were a nominal tie. ')
I1_ZH = 'I1：自有军队、官吏、赋税，自立其帅或父子相袭，自行结盟与征战；五代朝廷之官爵为名义关系。'

# ================================================================== 1. Yiwu (the Wang at Dingzhou), 907–929
NY = NOM(879, 'Wang Chucun made governor of Yiwu (879); his son Wang Gao (895) and brother Wang Chuzhi (900, after a mutiny drove out Wang Gao)',
         '王处存授义武军节度使（879年），子王郜（895年）、弟王处直（900年兵变逐郜而立）', 'X0117')
SRC_Y = W + ';' + XW39 + ';' + Z276
TY = TIER(907)
YIWU = newp('yiwu', fields={'name_en': 'Yiwu', 'name_zh': '义武', 'founder_en': 'Wang Chucun', 'founder_zh': '王处存'},
    spans=[{'start': '907', 'end': '929', 'certainty': 'certain', 'source': SRC_Y,
            'note_en': 'From the end of the Tang (907): Wang Chuzhi held Yi, Ding and Qi with the Yiwu army, which had driven out his nephew and chosen him '
                       '(900); Zhu Quanzhong besieged Dingzhou and settled for an oath, a hundred thousand bolts of silk and the governorship (Xin Wudai shi '
                       'ch. 39). Later Liang made him Prince of Beiping (909). When Liang attacked Zhao (910) he broke with Liang and joined Jin, fought at '
                       'Baixiang with five thousand men and "never failed to send troops" in Jin\'s wars for ten years, keeping his own court and army. In 921 '
                       'he tried to bring in the Khitan against Jin; his adopted son Wang Du seized him, killed the Wang clan and took the circuit, which Jin '
                       'confirmed. When Later Tang\'s Mingzong distrusted him, Wang Du rose with Khitan help (928) and held Dingzhou "for over a year" against '
                       'Wang Yanqiu until the city fell and he burnt himself with his family (second month of 929): "the Wang ended in Zhongshan" (Xin Wudai '
                       'shi ch. 39); the edict of 933 names him among those who "refused to be moved and resisted" (Jiu Wudai shi ch. 132). ' + AFTER_EN + I1_EN
                       + NY[0] + TY[0],
            'note_zh': '自唐亡（907年）起：王处直以义武军据易、定、祁三州，900年军中逐其侄王郜而推之；朱全忠围定州，处直请盟，出绢十万匹，乃表授节钺（《新五代史》'
                       '卷三十九）。后梁封北平王（909年）。910年梁攻赵，处直绝梁附晋，以兵五千从破梁军于柏乡，其后晋与梁战河上十余年，“处直未尝不以兵从”，自有其军府。'
                       '921年谋召契丹以牵晋，养子王都囚之，尽杀王氏子孙，自为留后，晋授以节度。明宗立，王都不自安，928年结契丹而反，王晏球讨之，“坚守经年”，'
                       '929年二月城破，王都举族自焚，“王氏遂绝于中山”（《新五代史》卷三十九）；933年诏书以之为“不禀除移，惟谋旅拒”之例（《旧五代史》卷一百三十二）。'
                       + AFTER_ZH + I1_ZH + NY[1] + TY[1]}],
    phases=[P(907, 921, 'Wang Chuzhi', '王处直时期',
              'From the end of the Tang (907): Wang Chuzhi, Prince of Beiping, between Later Liang and Jin, with Jin from 910 (Baixiang 911), until his deposition (921).',
              '自唐亡（907年）起：北平王王处直周旋于后梁与晋之间，910年起附晋（911年柏乡之战），至921年被废。'),
            P(921, 929, 'Wang Du', '王都时期',
              'Short phase: a coup that killed the Wang clan and put an adopted outsider in power. From Wang Du\'s coup (921): the adopted son under Jin and Later Tang, until his revolt with Khitan help and the fall of Dingzhou (928–929).',
              '短阶段：政变尽杀王氏而立外姓养子。自王都之变（921年）起：养子王都历晋及后唐，至928年结契丹而反、929年定州城破。')],
    src=SRC_Y, reason='Yiwu 907–929, a regime tested singly after 907 (S112)')
add(YIWU, 'Wang Chuzhi', '王处直', 907, 921, src=W + ';' + XW39,
    nen='Governor from 900 (chosen by the army); Prince of Beiping 909; deposed 921 and killed on the first day of 922', nzh='900年起为节度使（军中所推）；909年封北平王；921年被废，922年正月朔被杀')
add(YIWU, 'Wang Du', '王都', 921, 929, alt_en='Liu Yunlang', alt_zh='刘云郎', src=W + ';' + XW39 + ';' + Z276,
    nen='Adopted son of Wang Chuzhi; died in the fall of Dingzhou (second month of 929)', nzh='王处直养子；929年二月定州城破自焚')
han_circuit(YIWU, 907, 929, XW39, 'place.zhongshan', 'Dingzhou (Zhongshan), seat of the Yiwu army', '定州（中山），义武军治所')
d.add_relation(YIWU, LLIANG, 'vassal_of', start=907, end=910, certainty='certain', source=XW39, note_en='Nominal: Later Liang titles (Prince of Beiping 909)', note_zh='名义上：受后梁官爵（909年封北平王）')
d.add_relation(YIWU, LTANG, 'vassal_of', start=910, end=928, certainty='certain', source=XW39, note_en='Ally and nominal subject of Jin and Later Tang, with its own army and court', note_zh='晋及后唐之盟友与名义藩属，自有军府')
d.add_relation(YIWU, LTANG, 'merged_into', start=929, source=XW39, note_en='Dingzhou taken by Wang Yanqiu; the court appointed its governors', note_zh='王晏球破定州，此后由朝廷除授')
d.link_event('E00441', YIWU, 'party', note_en='Wang Chuzhi sent five thousand men with Jin', note_zh='王处直以兵五千从晋', source=XW39)
ev('Wang Du\'s coup at Dingzhou', '王都囚王处直', 'evt.coup', 921, 921, [(YIWU, 'affected', 'phase')],
   'As Wang Chuzhi called in the Khitan against Jin, his adopted son Wang Du seized him, killed the Wang clan and his officers, and made himself acting governor.',
   '王处直阴召契丹以牵晋，养子王都执而囚之西宅，尽杀王氏子孙及将校，自为留后。', src=W + ';' + XW39)
ev('Siege of Dingzhou (928–929)', '定州之役（928—929年）', 'evt.siege', 928, 929, [(YIWU, 'affected', 'end'), (LTANG, 'party'), (LIAO, 'party')],
   'Wang Yanqiu defeated Wang Du and his Khitan allies at Quyang and besieged Dingzhou for over a year; the city fell and Wang Du burnt himself with his family.',
   '王晏球败王都及契丹援军于曲阳，围定州经年；城破，王都举族自焚。', src=W + ';' + XW39 + ';' + Z276)
M(ids(YIWU)[0], 15, 915, 'enwiki;' + XW39, 0.7, 915,
  'Estimate: the three prefectures Yi, Ding and Qi (about 15 thousand km²; no Cliopatria polygon). ' + DENS_N,
  '估计：易、定、祁三州（约1.5万平方公里；Cliopatria无多边形）。' + DENS_Z)
M(ids(YIWU)[1], 15, 925, 'enwiki;' + XW39, 0.7, 925, 'Estimate: the same three prefectures. ' + DENS_N, '估计：同上三州。' + DENS_Z)
rate(YIWU, [
    dict(econ=D_('A small circuit that bought peace with silk; no fiscal reform recorded.', '小镇，以绢十万匹求和；无财政建树可考。'),
         mil=C_('Held Dingzhou against Liang (900); five thousand men at Baixiang.', '900年守定州拒梁；柏乡之战出兵五千。'),
         cult=C_('Wang Chuzhi\'s tomb murals and reliefs at Quyang are of high quality.', '曲阳王处直墓壁画、浮雕水平甚高。'),
         tech=C_('The standard technology of Five Dynasties north China.', '五代华北通行之技术。'),
         gov=D_('Military affairs left to the sorcerer Li Yingzhi; officers purged for twenty years.', '军政取决于妖人李应之；诛将校二十年。'),
         soc=C_('No massacre or famine recorded until the coup of 921.', '921年之变以前无屠戮饥荒之载。')),
    dict(econ=D_('Failed to supply passing Later Tang armies.', '唐兵往来，供馈多阙。'),
         mil=C_('Held Dingzhou over a year with two thousand Khitan.', '恃契丹兵二千守定州经年。'),
         cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
         tech=C_('The standard technology of Five Dynasties north China.', '五代华北通行之技术。'),
         gov=D_('Rule by purges: "killings every day" during the siege.', '以杀戮为治，围城中“杀戮无虚日”。'),
         soc=D_('The Wang clan and officers massacred (921); the siege of a year.', '尽杀王氏子孙及将校（921年）；围城经年。'))])

# ================================================================== 2. Shuofang (the Han at Lingzhou), 907/c. 901–929 (D3)
SS = 907 if SW['D3'] == 'a' else 901
SRC_S = W + ';' + JW132 + ';' + XW40 + ';' + Z267 + ';' + Z276
TS = TIER(909, 'Zizhi tongjian ch. 267: "Han Xun was a Lingzhou officer who seized his own circuit at the end of the Tang"',
          '《资治通鉴》卷二百六十七：“逊本灵州牙校，唐末据本镇”')
START_S_EN = {907: ('From the end of the Tang (907): the Lingzhou officer Han Xun had "seized his own circuit at the end of the Tang, and the court '
                    'gave him the insignia" (Zizhi tongjian ch. 267); "the history lost the date" (Xin Wudai shi ch. 40), so the span opens at the end of '
                    'the Tang (S112 D3 a; his house passes the 875–907 filter as one of the hereditary houses of the Jiu Wudai shi, ch. 132). '),
              901: ('From about 901 (S112 D3 b): the Lingzhou officer Han Xun had seized his own circuit at the end of the Tang and the court gave him the '
                    'insignia (Zizhi tongjian ch. 267); zhwiki has him as governor of Shuofang in 901, a year the primary texts read here do not give '
                    '("the history lost it", Xin Wudai shi ch. 40). His house passes the 875–907 filter as a hereditary house of the Jiu Wudai shi (ch. 132). ')}[SS]
START_S_ZH = {907: '自唐亡（907年）起：灵州牙校韩逊“唐末据本镇，前廷因而授以节钺”（《资治通鉴》卷二百六十七）；“而史失不录”（《新五代史》卷四十），故自唐亡起计（S112 D3 a；其家为《旧五代史》世袭列传之一，卷一百三十二，通过875—907年之筛选）。',
              901: '自约901年起（S112 D3 b）：灵州牙校韩逊唐末据本镇，朝廷因授节钺（《资治通鉴》卷二百六十七）；中文维基以901年已为朔方节度使，所读原典未载其年（“史失不录”，《新五代史》卷四十）。其家为《旧五代史》世袭列传之一（卷一百三十二），通过875—907年之筛选。'}[SS]
SHUO = newp('shuofang', fields={'name_en': 'Shuofang', 'name_zh': '朔方', 'founder_en': 'Han Xun', 'founder_zh': '韩逊'},
    spans=[{'start': str(SS), 'end': '929', 'start_precision': 'circa' if SS == 901 else '', 'certainty': 'probable', 'source': SRC_S,
            'note_en': START_S_EN + 'Han Xun held Ling and Yan beyond the Ordos, cut off from Later Liang by Qi; he alone with Dingnan "submitted to Liang and never '
                       'fought it" (Xin Wudai shi ch. 40), took Yanzhou from Qi\'s prefect (909) and held Lingzhou against Liu Zhijun\'s army of four circuits '
                       '(909). On his death (c. 915) "the three armies made his son Han Zhu acting governor", and Liang and then Later Tang confirmed him. '
                       'Ends 929: after Han Zhu\'s death the officer Li Kuangbin rose at Baojing, and Han Cheng sent a memorial "asking the court for a '
                       'governor"; Mingzong sent Kang Fu with ten thousand men, "and from then on officials were appointed and replaced" (Jiu Wudai shi ch. 132; '
                       'Zizhi tongjian ch. 276). ' + AFTER_EN + I1_EN + TS[0],
            'note_zh': START_S_ZH + '韩逊据灵、盐二州，僻在河外，与后梁隔以岐境；时“独逊与夏州李思谏臣属于梁，未尝以兵争”（《新五代史》卷四十），909年取盐州，斩岐所署刺史，'
                       '同年拒刘知俊所帅邠、岐、秦、泾四镇之师于灵州。约915年卒，“三军推为留后”立其子韩洙，梁及后唐相继授节。929年而止：洙卒，定远军使李匡宾聚众据保静镇作乱，'
                       '韩澄“遣使上表请帅于朝廷”，明宗以康福领兵万人赴镇，“由是命吏而相代矣”（《旧五代史》卷一百三十二；《资治通鉴》卷二百七十六）。' + AFTER_ZH + I1_ZH + TS[1]}],
    phases=[P(SS, 929, 'The Han house', '韩氏时期',
              f'From {"the end of the Tang" if SS == 907 else "about 901"}: Han Xun at Lingzhou under nominal Liang titles (Prince of Yingchuan 909), holding off Qi\'s armies; his son Han Zhu, chosen by the army (c. 915), under Liang and Later Tang; then Han Cheng, until he asked the court for a governor (929).',
              f'自{"唐亡" if SS == 907 else "约901年"}起：韩逊据灵州，名义上受后梁官爵（909年封颍川王），拒岐兵；约915年军中推其子韩洙，历后梁、后唐；继以韩澄，至929年请帅于朝廷。')],
    src=SRC_S, reason='Shuofang to 929, a hereditary house of the Jiu Wudai shi tested singly after 907 (S112)')
add(SHUO, 'Han Xun', '韩逊', SS, 915, sp='circa' if SS == 901 else '', ep='circa', src=W + ';' + JW132 + ';' + XW40,
    nen='Held Lingzhou from the end of the Tang (year unrecorded); Prince of Yingchuan 909; died early in the Zhenming era (c. 915)', nzh='唐末据灵州（年份失载）；909年封颍川王；贞明初卒（约915年）')
add(SHUO, 'Han Zhu', '韩洙', 915, 929, sp='circa', src=W + ';' + JW132, nen='Chosen by the three armies on his father\'s death', nzh='父卒，三军推为留后')
add(SHUO, 'Han Cheng', '韩澄', 929, 929, src=W + ';' + JW132 + ';' + Z276, nen='Brother of Han Zhu (Jiu Wudai shi; Xin Wudai shi has "son"); asked for a court governor', nzh='韩洙之弟（《新五代史》作“洙子”）；请帅于朝')
han_circuit(SHUO, SS, 929, JW132, 'place.lingzhou', 'Lingzhou, seat of the Shuofang army', '灵州，朔方军治所')
d.add_relation(SHUO, LLIANG, 'vassal_of', start=907, end=923, certainty='certain', source=XW40, note_en='Nominal: Liang titles; Lingzhou was cut off from Liang by Qi', note_zh='名义上：受梁官爵；灵州与梁隔以岐境')
d.add_relation(SHUO, LTANG, 'vassal_of', start=923, end=929, certainty='certain', source=JW132, note_en='Nominal: Later Tang titles (Han Zhu also governor of Hexi)', note_zh='名义上：受后唐官爵（韩洙兼河西节度）')
d.add_relation(SHUO, LTANG, 'merged_into', start=929, source=JW132 + ';' + Z276, note_en='Han Cheng asked for a court governor; Kang Fu took over Lingzhou', note_zh='韩澄请帅于朝，康福赴镇')
ev('Liu Zhijun\'s siege of Lingzhou', '刘知俊攻灵州', 'evt.siege', 909, 909, [(SHUO, 'affected'), (P_QI := 'P00376', 'party'), (LLIANG, 'party')],
   'Li Maozhen sent Liu Zhijun with the armies of Bin, Qi, Qin and Jing to take Lingzhou as pasture; Han Xun held out and Liang relieved him by attacking Binning.',
   '李茂贞欲取灵州为牧地，使刘知俊帅邠、岐、秦、泾之师攻之；韩逊竭力拒守，梁攻邠宁以救之，知俊解围而去。', src=W + ';' + JW132 + ';' + Z267)
ev('Kang Fu takes over Lingzhou', '康福镇灵州', 'evt.annexation', 929, 929, [(SHUO, 'affected', 'end'), (LTANG, 'party')],
   'After Li Kuangbin\'s rising at Baojing, Han Cheng asked the court for a governor; Kang Fu went to Lingzhou with ten thousand men and the Han rule ended.',
   '李匡宾据保静镇作乱，韩澄上表请帅；明宗以康福为朔方、河西节度使，领兵万人赴镇，韩氏遂绝。', src=W + ';' + JW132 + ';' + Z276)
for sid, y in zip(ids(SHUO), (915,)):
    M(sid, 55, y, 'enwiki;' + JW132, 0.12, y,
      'Estimate: Ling and Yan prefectures on the Yellow River loop and the salt lakes (about 55 thousand km², much of it steppe and desert; no Cliopatria polygon). ' + DENS_N,
      '估计：灵、盐二州，河套及盐池之地（约5.5万平方公里，多为草原荒漠；Cliopatria无多边形）。' + DENS_Z)
G_S = dict(econ=D_('Salt and frontier trade; no fiscal work recorded.', '盐池与边市；财政无可考。'),
           mil=C_('Held Lingzhou against four circuits (909); took Yanzhou.', '909年拒四镇之师于灵州；取盐州。'),
           cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
           tech=C_('The standard technology of Five Dynasties north China.', '五代华北通行之技术。'),
           gov=C_('Han Xun "governed well" (a shrine to him); heirs chosen by the army.', '韩逊“善于为理”，部民为立生祠；嗣帅由军中推立。'),
           soc=C_('No massacre or famine recorded.', '无屠戮饥荒之载。'))
rate(SHUO, [G_S])

# ================================================================== 3. Qianzhou, 907–918
NQ = NOM(885, 'Lu Guangchou took Qianzhou from Wang Chao\'s roving army and made himself prefect (885)', '卢光稠破王潮之众，取虔州，自称刺史（885年）', 'X0114')
SRC_Q = W + ';' + Z267
TQ = TIER(909, 'Zizhi tongjian ch. 267', '《资治通鉴》卷二百六十七')
QIAN = newp('qianzhou', fields={'name_en': 'Qianzhou', 'name_zh': '虔州', 'founder_en': 'Lu Guangchou', 'founder_zh': '卢光稠'},
    spans=[{'start': '907', 'end': '918', 'certainty': 'probable', 'source': SRC_Q,
            'note_en': 'From the end of the Tang (907): Lu Guangchou held Qian and Shao (taken from Southern Han\'s founders in 903) with an army of tens of '
                       'thousands; Later Liang made the two prefectures the Baisheng army with Lu as defence commissioner. In 909 he "submitted the prefecture '
                       'to Huainan and also sent envoys to Liang" (Zizhi tongjian ch. 267), keeping both ties. On his death (910) his strategist Tan Quanbo had '
                       'his son Lu Yanchang succeed; the officer Li Qiu killed Yanchang (911), Li Yantu followed, and on his death (912) the people of Qian made '
                       'Tan Quanbo their leader; Shaozhou was lost to Southern Han (c. 911). In 918 Wu sent the armies of four prefectures; Tan Quanbo called '
                       'in Wuyue, Min and Chu and held the city through a summer\'s siege, but it fell in the eleventh month and Wu annexed it. ' + AFTER_EN
                       + I1_EN + NQ[0] + 'Only zhwiki and enwiki were read for the years after 909. ' + TQ[0],
            'note_zh': '自唐亡（907年）起：卢光稠拥兵数万据虔、韶二州（903年取韶州于刘隐），后梁以二州为百胜军，以卢为防御使。909年“以州附于淮南”，“亦遣使附于梁”'
                       '（《资治通鉴》卷二百六十七），两属。910年卒，谋主谭全播推其子卢延昌继之；911年指挥使黎球杀延昌，李彦图继之；912年彦图卒，虔人推谭全播为帅；'
                       '韶州约911年为南汉所取。918年吴发四州之兵来攻，谭全播乞援于吴越、闽、楚，坚守经夏，十一月城陷，吴并其地。' + AFTER_ZH + I1_ZH + NQ[1]
                       + '909年以后之事只读中英文维基。' + TQ[1]}],
    phases=[P(907, 918, 'Lu Guangchou to Tan Quanbo', '卢光稠至谭全播时期',
              'From the end of the Tang (907): Lu Guangchou and his son at Qianzhou and Shaozhou, nominally under both Later Liang and Wu; after Lu Yanchang\'s murder (911) officers chosen by the army, then Tan Quanbo (912), at Qianzhou alone, until the Wu conquest (918).',
              '自唐亡（907年）起：卢光稠父子据虔、韶，名义上两属后梁与吴；911年卢延昌被杀，军中相继推立，912年谭全播为帅，仅据虔州，至918年为吴所并。')],
    src=SRC_Q, reason='Qianzhou 907–918, a regime tested singly after 907 (S112)')
add(QIAN, 'Lu Guangchou', '卢光稠', 907, 910, title='title.fangyushi', src=W + ';' + Z267, nen='Held Qianzhou from 885; Defence Commissioner of Baisheng under Later Liang', nzh='885年起据虔州；后梁百胜军防御使')
add(QIAN, 'Lu Yanchang', '卢延昌', 910, 911, title='title.fangyushi', nen='Son of Lu Guangchou; killed by Li Qiu (twelfth month of 911)', nzh='卢光稠子；911年十二月为黎球所杀')
add(QIAN, 'Li Qiu', '黎球', 911, 912, title='title.fangyushi', ep='circa', cert='probable', nen='Died soon after taking power', nzh='据州未久而卒')
add(QIAN, 'Li Yantu', '李彦图', 912, 912, title='title.fangyushi', sp='circa', cert='probable', nen='Died in the twelfth month of 912', nzh='912年十二月卒')
add(QIAN, 'Tan Quanbo', '谭全播', 912, 918, title='title.fangyushi', nen='Chosen by the people of Qian; captured when Wu took the city (918)', nzh='虔人所推；918年城陷被俘')
han_circuit(QIAN, 907, 918, 'enwiki;' + Z267, 'place.qianzhou', 'Qianzhou (Ganzhou), seat of the Baisheng army', '虔州（今赣州），百胜军治所')
d.add_relation(QIAN, LLIANG, 'vassal_of', start=907, end=918, certainty='certain', source=Z267, note_en='Nominal: Baisheng army titles', note_zh='名义上：受百胜军官号')
d.add_relation(QIAN, WU, 'vassal_of', start=909, end=918, certainty='probable', source=Z267, note_en='Nominal: "submitted the prefecture to Huainan" (909) while keeping the Liang tie', note_zh='名义上：909年“以州附于淮南”，仍附梁')
d.add_relation(QIAN, WU, 'merged_into', start=918, source=W, note_en='Taken by Liu Xin after a siege of most of a year', note_zh='刘信围攻近一年而克')
ev('Wu conquest of Qianzhou', '吴取虔州', 'evt.siege', 918, 918, [(QIAN, 'affected', 'end'), (WU, 'party')],
   'Wu besieged Qianzhou from the first month; Tan Quanbo\'s allies Wuyue, Min and Chu were beaten off, and Liu Xin took the city in the eleventh month.',
   '吴自正月攻虔州，谭全播之援吴越、闽、楚皆为所却，十一月刘信克之。', src=W)
M(ids(QIAN)[0], 57, 909, 'enwiki;' + Z267, 0.45, 909,
  'Estimate at 909: Qian and Shao prefectures (about 39 + 18 thousand km²; no Cliopatria polygon); Qianzhou alone after the loss of Shaozhou (c. 911). ' + DENS_N,
  '909年之估计：虔、韶二州（约3.9万＋1.8万平方公里；Cliopatria无多边形）；约911年失韶州后仅余虔州。' + DENS_Z)
G_Q = dict(econ=D_('A mountain prefecture; no fiscal work recorded.', '山州；财政无可考。'),
           mil=C_('Beat Southern Han\'s army at Shaozhou; held Qianzhou most of a year (918).', '败南汉兵于韶州；918年守虔州近一年。'),
           cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
           tech=C_('The standard technology of Five Dynasties south China.', '五代华南通行之技术。'),
           gov=C_('Tan Quanbo is credited with good government.', '谭全播施行善政。'),
           soc=C_('No massacre or famine recorded.', '无屠戮饥荒之载。'))
rate(QIAN, [G_Q])

# ================================================================== 4. Wuping (Liu Yan, Wang Kui, the Zhou), 951–963
SRC_W = W + ';' + SS483 + ';' + Z290 + ';' + Z291 + ';' + Z293
TW = TIER(951, 'Zizhi tongjian ch. 290', '《资治通鉴》卷二百九十')
WUP = newp('wuping', fields={'name_en': 'Wuping', 'name_zh': '武平', 'founder_en': 'Liu Yan', 'founder_zh': '刘言'},
    spans=[{'start': '951', 'end': '963', 'certainty': 'certain', 'source': SRC_W,
            'note_en': 'From Liu Yan\'s election at Langzhou (951): the officers Wang Kui and Zhou Xingfeng, who had fled Ma Xi\'e\'s labour gangs to Langzhou, '
                       'set aside his nephew Ma Guanghui and made Liu Yan, prefect of Chenzhou, acting governor of Wuping; refused by Southern Tang, he "also '
                       'called himself a vassal of Zhou" (Zizhi tongjian ch. 290). When Southern Tang took Changsha and ended Ma Chu (951) and summoned him, '
                       'he refused, and his officers drove Bian Hao out of Hunan (952). Wang Kui killed Liu Yan (953); Pan Shusi killed Wang Kui (956), and '
                       'Zhou Xingfeng, who killed Pan, "held all the land of Hunan" as governor of Wuping under Later Zhou and Song (Song shi ch. 483), '
                       'appointing his own officials. Ends 963: after Zhang Wenbiao\'s revolt Zhou Baoquan, aged eleven, asked Song for help; the Song army '
                       'took Jingnan on its way and then Langzhou, and Hunan was annexed (Song shi ch. 483). ' + AFTER_EN + I1_EN
                       + 'Nominal start 950 (Wang Kui and Zhou Xingfeng\'s mutiny at Langzhou under Ma Guanghui, still inside Ma Chu). ' + TW[0],
            'note_zh': '自刘言于朗州被推起（951年）：王逵、周行逢不堪马希萼役使，逃归朗州，废马光惠，推辰州刺史刘言权武平留后；求节于南唐不许，“亦称藩于周”'
                       '（《资治通鉴》卷二百九十）。951年南唐取长沙灭马楚，召言入朝，言不行，952年诸将逐边镐出湖南。953年王逵杀刘言；956年潘叔嗣杀王逵，周行逢诛叔嗣，'
                       '为武平军节度使，“尽有湖南之地”，历后周及宋（《宋史》卷四百八十三），自署官属。963年而止：张文表反，十一岁之周保权乞师于宋，宋师道取荆南，'
                       '遂下朗州，并湖南（《宋史》卷四百八十三）。' + AFTER_ZH + I1_ZH + '名义起始：950年（王逵、周行逢据朗州立马光惠，尚在马楚之内）。' + TW[1]}],
    phases=[P(951, 963, 'Liu Yan to Zhou Baoquan', '刘言至周保权时期',
              'From Liu Yan\'s election (951): the Langzhou officers drove Southern Tang out of Hunan (952); Wang Kui killed Liu Yan (953) and was killed by Pan Shusi (956); Zhou Xingfeng ruled all Hunan strictly, then his son Zhou Baoquan, until the Song conquest (963).',
              '自刘言被推（951年）起：朗州诸将逐南唐出湖南（952年）；王逵杀刘言（953年），956年为潘叔嗣所杀；周行逢严法治湖南全境，继以其子周保权，至963年宋师取之。')],
    src=SRC_W, reason='Wuping 951–963, the regime that held Hunan after Ma Chu (S86 C119; S112)')
add(WUP, 'Liu Yan', '刘言', 951, 953, src=W + ';' + Z290 + ';' + Z291, nen='Acting governor 951; Later Zhou governor of Wuping 953; killed by Wang Kui', nzh='951年权武平留后；953年后周授武平军节度使；为王逵所杀')
add(WUP, 'Wang Kui', '王逵', 953, 956, alt_en='Wang Jinkui', alt_zh='王进逵', src=W + ';' + SS483, nen='Killed by Pan Shusi (956)', nzh='956年为潘叔嗣所杀')
add(WUP, 'Zhou Xingfeng', '周行逢', 956, 962, src=W + ';' + SS483 + ';' + Z293, nen='Governor of Wuping 956; died in the tenth month of 962', nzh='956年为武平军节度使；962年十月卒')
add(WUP, 'Zhou Baoquan', '周保权', 962, 963, src=W + ';' + SS483, nen='Aged eleven; captured by the Song army (963)', nzh='年十一；963年为宋师所获')
han_circuit(WUP, 951, 963, SS483, 'place.langzhou', 'Langzhou (Wuling); Liu Yan asked to move the seat there from Changsha (952)', '朗州（武陵）；952年刘言请移治朗州')
d.add_relation(WUP, LZHOU, 'vassal_of', start=951, end=960, certainty='certain', source=Z290 + ';' + SS483, note_en='Nominal: Later Zhou titles', note_zh='名义上：受后周官爵')
d.add_relation(WUP, NSONG, 'vassal_of', start=960, end=963, certainty='certain', source=SS483, note_en='Nominal: Song titles', note_zh='名义上：受宋官爵')
d.add_relation(WUP, NSONG, 'merged_into', start=963, source=SS483, note_en='Langzhou taken; Hunan annexed', note_zh='宋师下朗州，湖南悉平')
d.add_relation(CHU, WUP, 'succeeded_by', start=951, certainty='probable', source=SS483, note_en='The Langzhou officers held Ma Chu\'s lands north of the Nanling after Southern Tang withdrew (952)', note_zh='南唐退出后朗州诸将据马楚岭北故地（952年）')
d.link_event('E00483', WUP, 'affected', marks='start', note_en='Liu Yan refused Southern Tang\'s summons after the fall of Changsha', note_zh='长沙既下，刘言拒南唐之召', source=Z291)
ev('Expulsion of Southern Tang from Hunan', '逐南唐出湖南', 'evt.war', 952, 952, [(WUP, 'party'), (STANG, 'party')],
   'Wang Kui, Zhou Xingfeng and the Langzhou officers took Yiyang and Changsha; Bian Hao fled and Southern Tang lost Hunan.',
   '王逵、周行逢等朗州诸将克益阳、长沙，边镐遁去，南唐失湖南。', src=W + ';' + Z291 + ';' + SS483)
ev('Pan Shusi\'s revolt', '潘叔嗣之变', 'evt.coup', 956, 956, [(WUP, 'affected')],
   'Sent against Southern Tang, Pan Shusi turned back and killed Wang Kui; he called in Zhou Xingfeng, who executed him and took the governorship.',
   '潘叔嗣奉命出兵，回戈袭杀王逵，迎周行逢；行逢至，斩叔嗣以徇，为武平节度。', src=W + ';' + SS483)
ev('Song conquest of Hunan', '宋平湖南', 'evt.annexation', 963, 963, [(WUP, 'affected', 'end'), (NSONG, 'party')],
   'Sent to put down Zhang Wenbiao, Murong Yanzhao and Li Chuyun took Jingnan on the way and, when Zhou Baoquan\'s officers resisted, Langzhou.',
   '宋以讨张文表为名，慕容延钊、李处耘道取荆南；周保权牙校拒命，宋师下朗州，湖湘悉平。', src=W + ';' + SS483)
M(ids(WUP)[0], 190, 960, 'enwiki;' + SS483, 1.8, 960,
  'Estimate: Ma Chu\'s lands north of the Nanling, held from 952 ("all the land of Hunan", Song shi ch. 483; about 190 thousand km²; no Cliopatria polygon). ' + DENS_N,
  '估计：马楚岭北故地，952年起据之（“尽有湖南之地”，《宋史》卷四百八十三；约19万平方公里；Cliopatria无多边形）。' + DENS_Z)
rate(WUP, [
    dict(econ=C_('Zhou Xingfeng abolished the Ma surtaxes; granaries opened in the famine of 954.', '周行逢悉除马氏横赋；954年饥，开仓赈济。'),
         mil=C_('Drove Southern Tang out of Hunan (952); broke within weeks before Song (963).', '952年逐南唐出湖南；963年宋师至，旬月而溃。'),
         cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
         tech=C_('The standard technology of Five Dynasties south China.', '五代华南通行之技术。'),
         gov=D_('Governors killed twice in five years; then harsh law and spies.', '五年之间两度弑帅；其后法严，遣人密察。'),
         soc=C_('No massacre recorded; simple rules welcomed by the people.', '无屠戮之载；条教简约，民皆便之。'))])

# ================================================================== 5. Short remainders after 907 (D2)
REM = [
    dict(key='wuzhen', en='Wuzhen', zh='武贞', q_en='Lei house', q_zh='雷氏', f_en='Lei Man', f_zh='雷满', s=907, e=908, place='place.langzhou',
         pn=('Langzhou (Wuling), ringed by the Yuan River', '朗州（武陵），引沅江环城'),
         nom=(881, 'Lei Man, a local militia leader, took Langzhou (881) and was made governor of the Wuzhen army (898); his sons Lei Yanwei (901) and Lei Yangong (903)',
              '土团首领雷满据朗州（881年），898年授武贞军节度使；子雷彦威（901年）、雷彦恭（903年）'),
         body=('From the end of the Tang (907): Lei Yangong held Lang and Li, allied with Wu, raided Jingnan and Chu and cut the Yangzi trade; Later Liang '
               'stripped him of his offices (ninth month of 907) and sent Gao Jichang and Chu against him; Wu\'s relief was beaten. Ends 908: a Chu officer '
               'slipped into Langzhou by the water gate (fifth month of 908); Lei Yangong fled to Guangling and Chu took Lang and Li (Zizhi tongjian ch. 266). ',
               '自唐亡（907年）起：雷彦恭据朗、澧二州，附于淮南，焚掠荆南、楚境，断江岭商路；907年九月后梁削其官爵，命高季昌与楚讨之，淮南援军败。908年而止：'
               '楚将曹德昌夜自水窦入城，彦恭轻舟奔广陵，楚始得澧、朗二州（《资治通鉴》卷二百六十六）。'),
         src=W + ';' + Z266, rulers=[('Lei Yangong', '雷彦恭', 907, 908, 'title.jiedushi', 'Governor of Wuzhen from 903; fled to Wu (908)', '903年起为武贞军节度使；908年奔吴')],
         ph=('Lei Yangong', '雷彦恭时期'), meas=(30, 0.2, 'Lang and Li prefectures (about 30 thousand km²)', '朗、澧二州（约3万平方公里）'),
         end_ev=('Fall of Langzhou (908)', '朗州之陷（908年）', 'evt.siege', 908, CHU, 'Chu besieged Langzhou for a month; Cao Dechang\'s men entered by the water gate and Lei Yangong fled to Guangling.',
                 '楚秦彦晖围朗州月余，裨将曹德昌夜自水窦入城，雷彦恭轻舟奔广陵。'), merged=CHU, vassal=(WU, 907, 908, 'Asked Huainan for help and submitted', '乞降于淮南并告急')),
    dict(key='fuzhou', en='Fuzhou', zh='抚州', q_en='Wei Quanfeng', q_zh='危全讽', f_en='Wei Quanfeng', f_zh='危全讽', s=907, e=909, place='place.fuzhou_jiangxi',
         pn=('Fuzhou (Linchuan), rebuilt by Wei Quanfeng after 885', '抚州（临川），885年后危全讽修复'),
         nom=(885, 'Wei Quanfeng took Fuzhou in Jiangxi after a raid by Huang Chao\'s remnants (885), with his brother Wei Zichang at Xinzhou',
              '危全讽乘黄巢余党破临川而据抚州（885年），弟危仔倡据信州'),
         body=('From the end of the Tang (907): after Wu took Hongzhou (906) Wei Quanfeng held Fu and his allies Xin, Yuan and Ji; in the sixth month of 909 '
               'he called himself governor of Zhennan and marched on Hongzhou with "a hundred thousand" men of the four prefectures, with Chu\'s help. Ends '
               '909: Zhou Bin of Wu broke his army at Xiangyatan, took him and five thousand men, and "the land of Jiangxi passed entirely to the Yang" '
               '(Zizhi tongjian ch. 267). ',
               '自唐亡（907年）起：吴取洪州（906年）后，危全讽据抚州，与信、袁、吉诸州相结；909年六月自称镇南节度使，帅抚、信、袁、吉之兵号十万攻洪州，楚出兵为援。'
               '909年而止：吴周本破之于象牙潭，擒全讽及将士五千人，“江西之地尽入于杨氏”（《资治通鉴》卷二百六十七）。'),
         src=W + ';' + Z267, rulers=[('Wei Quanfeng', '危全讽', 907, 909, 'title.cishi', 'Prefect of Fuzhou from 885; called himself governor of Zhennan (909); captured', '885年起为抚州刺史；909年自称镇南节度使；被擒')],
         ph=('Wei Quanfeng', '危全讽时期'), meas=(60, 0.8, 'Fu with the allied Xin, Yuan and Ji prefectures (about 60 thousand km²)', '抚州及相结之信、袁、吉三州（约6万平方公里）'),
         end_ev=('Battle of Xiangyatan', '象牙潭之战', 'evt.battle', 909, WU, 'Zhou Bin let Wei Quanfeng\'s army cross the stream, struck it mid-crossing and captured him with five thousand men.',
                 '周本隔溪布阵，乘危全讽兵半济击之，大溃，擒全讽及将士五千人。'), merged=WU, vassal=None),
    dict(key='ningyuan', en='Ningyuan', zh='宁远', q_en='Pang Juzhao', q_zh='庞巨昭', f_en='Pang Juzhao', f_zh='庞巨昭', s=907, e=910, place='place.rongzhou',
         pn=('Rongzhou, seat of the Ningyuan army', '容州，宁远军治所'),
         nom=(880, 'Pang Juzhao, Rong commissioner, held the mountain passes against Huang Chao with the hill peoples (c. 880), and the Tang made Rongzhou the Ningyuan army for him',
              '黄巢寇岭南时容管观察使庞巨昭帅群蛮据险拒之（约880年），唐置宁远军于容州以授之'),
         body=('From the end of the Tang (907): when Liu Yin held Lingnan, Rongzhou "would not follow him", and it beat off his brother Liu Yan\'s attack. '
               'Ends 910: with Gaozhou, Pang Juzhao submitted to Chu and received its general Yao Yanzhang with oxen and wine rather than fight ("the Ma are '
               'rising"); Southern Han later took the prefectures (Zizhi tongjian ch. 267). ',
               '自唐亡（907年）起：刘隐据岭南，容州“不从”，击退刘岩之攻。910年而止：庞巨昭与高州共附于楚，以“马氏方兴”，具牛酒迎楚将姚彦章而不战；其后南汉取之'
               '（《资治通鉴》卷二百六十七）。'),
         src=W + ';' + Z267, rulers=[('Pang Juzhao', '庞巨昭', 907, 910, 'title.jiedushi', 'Governor of Ningyuan; went over to Chu (910)', '宁远军节度使；910年附楚')],
         ph=('Pang Juzhao', '庞巨昭时期'), meas=(40, 0.15, 'the Rong commission in south-east Guangxi (about 40 thousand km²)', '桂东南之容管（约4万平方公里）'),
         end_ev=None, merged=CHU, vassal=None),
    dict(key='gaozhou', en='Gaozhou', zh='高州', q_en='Liu Changlu', q_zh='刘昌鲁', f_en='Liu Changlu', f_zh='刘昌鲁', s=907, e=910, place='place.gaozhou',
         pn=('Gaozhou in western Guangdong', '粤西高州'),
         nom=(880, 'Liu Changlu, prefect of Gaozhou, held off Huang Chao\'s army with the hill peoples (c. 880) and was made defence commissioner',
              '高州刺史刘昌鲁帅群蛮据险拒黄巢（约880年），授高州防御使'),
         body=('From the end of the Tang (907): Gaozhou refused Liu Yin and "routed" his brother Liu Yan\'s attack. Ends 910: judging that he could not '
               'outlast Liu Yin, Liu Changlu wrote to Chu offering to submit, and Chu sent Yao Yanzhang to receive Gaozhou and Rongzhou (Zizhi tongjian ch. 267). ',
               '自唐亡（907年）起：高州不从刘隐，刘岩来攻，昌鲁“大破之”。910年而止：昌鲁自度终非刘隐之敌，致书请归于楚，楚遣姚彦章迎之（《资治通鉴》卷二百六十七）。'),
         src=W + ';' + Z267, rulers=[('Liu Changlu', '刘昌鲁', 907, 910, 'title.fangyushi', 'Defence Commissioner of Gaozhou; went over to Chu (910)', '高州防御使；910年附楚')],
         ph=('Liu Changlu', '刘昌鲁时期'), meas=(9, 0.05, 'Gaozhou (about 9 thousand km²)', '高州（约0.9万平方公里）'),
         end_ev=None, merged=CHU, vassal=None)]
REM_X = {'wuzhen': None, 'fuzhou': None, 'ningyuan': None, 'gaozhou': None}
if SW['D2'] == 'a':
    for r in REM:
        T_ = TIER(907, 'Zizhi tongjian ch. 266–267', '《资治通鉴》卷二百六十六至二百六十七')
        nom = (f'Nominal start {r["nom"][0]}: {r["nom"][1]}; the years to 907 are cut by the I6 filter of the Tang circuits (S111 §5, not recorded there) and the regime '
               'enters from 907 (v1.18, S112 D2 a). ',
               f'名义起始：{r["nom"][0]}年（{r["nom"][2]}）；至907年之年份为唐末藩镇之I6筛选所截（S111 §5未录），自907年计入（v1.18，S112 D2 a）。')
        pid = newp(r['key'], fields={'name_en': r['en'], 'name_zh': r['zh'], 'qualifier_en': r['q_en'], 'qualifier_zh': r['q_zh'],
                                     'founder_en': r['f_en'], 'founder_zh': r['f_zh']},
                   spans=[{'start': str(r['s']), 'end': str(r['e']), 'certainty': 'probable', 'source': r['src'],
                           'note_en': r['body'][0] + AFTER_EN + I1_EN + nom[0] + T_[0], 'note_zh': r['body'][1] + AFTER_ZH + I1_ZH + nom[1] + T_[1]}],
                   phases=[P(r['s'], r['e'], r['ph'][0], r['ph'][1], f'Short phase: the whole polity ({r["s"]}–{r["e"]}).', f'短阶段：即整个政权（{r["s"]}—{r["e"]}年）。')],
                   src=r['src'], reason=f'{r["en"]} {r["s"]}–{r["e"]}, the post-907 remainder of a filtered regime (S112 D2 a)')
        for en, zh, s, e, title, nen, nzh in r['rulers']:
            add(pid, en, zh, s, e, title=title, nen=nen, nzh=nzh, src=r['src'])
        han_circuit(pid, r['s'], r['e'], r['src'], r['place'], *r['pn'])
        if r['vassal']:
            v = r['vassal']; d.add_relation(pid, v[0], 'vassal_of', start=v[1], end=v[2], certainty='probable', source=r['src'], note_en=v[3], note_zh=v[4])
        d.add_relation(pid, r['merged'], 'merged_into', start=r['e'], source=r['src'], note_en='Taken over at the end of the regime', note_zh='政权终结时并入')
        if r['end_ev']:
            n_en, n_zh, typ, y, other, ne, nz = r['end_ev']
            ev(n_en, n_zh, typ, y, y, [(pid, 'affected', 'end'), (other, 'party')], ne, nz, src=r['src'])
        a, p, men, mzh = r['meas']
        M(ids(pid)[0], a, r['s'], r['src'], p, r['s'], f'Estimate: {men}; no Cliopatria polygon. ' + DENS_N, f'估计：{mzh}；Cliopatria无多边形。' + DENS_Z)
        rate(pid, [dict(econ=D_('No fiscal work recorded.', '财政无可考。'),
                        mil=D_('Beaten within a few years by a larger neighbour.', '数年之间为强邻所并。') if r['key'] in ('wuzhen', 'fuzhou') else C_('Beat off Southern Han\'s attacks.', '击退刘岩之攻。'),
                        cult=D_('No cultural work of its own in the record.', '史无本朝之文化建树。'),
                        tech=C_('The standard technology of Five Dynasties south China.', '五代华南通行之技术。'),
                        gov=D_('Rule of a single strongman.', '强人独治。'),
                        soc=D_('Lived by burning and plunder (Zizhi tongjian).', '“专以焚掠为事”（《资治通鉴》）。') if r['key'] == 'wuzhen' else C_('No massacre or famine recorded.', '无屠戮饥荒之载。'))])
    # one event for the submission of Rongzhou and Gaozhou
    ev('Submission of Rongzhou and Gaozhou to Chu', '容、高二州附楚', 'evt.annexation', 910, 910,
       [(NEW['ningyuan'], 'affected', 'end'), (NEW['gaozhou'], 'affected', 'end'), (CHU, 'party')],
       'Unable to outlast Liu Yin, Liu Changlu offered Gaozhou to Chu; Pang Juzhao received Chu\'s general Yao Yanzhang at Rongzhou with oxen and wine.',
       '刘昌鲁自度终非刘隐之敌，请以高州归楚；庞巨昭具牛酒迎楚将姚彦章于容州。', src=W + ';' + Z267)
else:
    for r in REM:
        X(name_en=f'{r["en"]} ({r["q_en"]}), after 907', name_zh=f'{r["q_zh"]}之{r["zh"]}（907年以后）', start=r['nom'][0], end=r['e'], outcome='filter',
          related_polity_id=TANG, source=r['src'],
          reason_en=(f'Cut by the I6 filter of the Tang circuits 875–907 (standards v1.39); its post-907 remainder ({r["s"]}–{r["e"]}) is recorded with the '
                     f'filtered years rather than added (S112 D2 b). ' + r['body'][0]).strip(),
          reason_zh=(f'为唐末藩镇（875—907年）之I6筛选所截（标准v1.39）；其907年后之余年（{r["s"]}—{r["e"]}年）随所截之年记录，不另立政权（S112 D2 b）。' + r['body'][1]))

# ================================================================== 6. Fuyan (D1)
FY_EN = ('The Gao brothers Wanxing and Wanjin, cavalry officers of Qi\'s governor at Yanzhou, killed his successor Liu Wanzi at the funeral (908/909) and '
         'went over to Liang with their garrison troops; Liang\'s armies under Liu Zhijun took Fu, Fang, Dan and Yan with them, and Liang divided the four '
         'prefectures into two circuits, first naming its own general Niu Cunjie to Baoda (Xin Wudai shi ch. 40; Zizhi tongjian ch. 267). Gao Wanxing came '
         'to court in person when Later Tang took Luoyang (923); his son Gao Yuntao succeeded as acting governor (925) and was moved to Xingzhou at the '
         'court\'s order (930), cited in 933 as one who "knew the times and came to court with his clan" (Jiu Wudai shi ch. 132). ')
FY_ZH = ('高万兴、高万金兄弟为岐延州胡敬璋骑将，908/909年乘葬敬璋杀刘万子，以戍兵降梁；梁遣刘知俊与之合兵取鄜、坊、丹、延，分四州为二镇，初以梁将牛存节为保大军节度使'
         '（《新五代史》卷四十；《资治通鉴》卷二百六十七）。923年后唐入洛，万兴入朝；925年子允韬权留后，930年奉命移镇邢州，933年诏书称其“识时知变，举族归朝”'
         '（《旧五代史》卷一百三十二）。')
if SW['D1'] == 'a':
    X(name_en='Fuyan under the Gao (Gao Wanxing)', name_zh='高氏之鄜延（高万兴）', start=909, end=930, outcome='i1', related_polity_id=LLIANG,
      source=W + ';' + JW132 + ';' + XW40 + ';' + Z267,
      reason_en='I1 fails: the circuits were Later Liang\'s creation and its armies\' conquest, the court named and moved their governors, and their holder '
                'attended court. ' + FY_EN + 'A hereditary house of the Jiu Wudai shi (ch. 132), so it passes the filter, but not I1 (S112 D1 a)',
      reason_zh='I1不通过：二镇为后梁所置、梁军所取，朝廷除授、移镇如意，镇帅亲身入朝。' + FY_ZH + '为《旧五代史》世袭列传之一（卷一百三十二），通过筛选而不合I1（S112 D1 a）')
else:
    TF = TIER(909, 'Zizhi tongjian ch. 267', '《资治通鉴》卷二百六十七')
    FUY = newp('fuyan', fields={'name_en': 'Fuyan', 'name_zh': '鄜延', 'qualifier_en': 'Gao house', 'qualifier_zh': '高氏', 'founder_en': 'Gao Wanxing', 'founder_zh': '高万兴'},
        spans=[{'start': '909', 'end': '930', 'certainty': 'probable', 'source': W + ';' + JW132 + ';' + XW40 + ';' + Z267,
                'note_en': FY_EN + 'Counted under S112 D1 b as a hereditary house of the Jiu Wudai shi (ch. 132) whose army defended the frontier and whose '
                           'heir the court confirmed. ' + AFTER_EN + TF[0],
                'note_zh': FY_ZH + '依S112 D1 b，作为《旧五代史》世袭列传之一计入：本军守边，嗣子由朝廷承认。' + AFTER_ZH + TF[1]}],
        phases=[P(909, 930, 'Gao Wanxing and Gao Yuntao', '高万兴、高允韬时期', 'From the Gao brothers\' submission to Liang (909) to Gao Yuntao\'s transfer (930).', '自高氏兄弟降梁（909年）至高允韬移镇（930年）。')],
        src=W + ';' + JW132, reason='Fuyan 909–930 (S112 D1 b)')
    add(FUY, 'Gao Wanxing', '高万兴', 909, 925, src=W + ';' + JW132, nen='Prince of Beiping; died in the twelfth month of 925', nzh='封北平王；925年十二月卒')
    add(FUY, 'Gao Yuntao', '高允韬', 925, 930, src=W + ';' + JW132, nen='Moved to Xingzhou (930)', nzh='930年移镇邢州')
    d.add_term('places', source='enwiki', id='place.yanzhou_yan', en='Yanzhou (Yan\'an)', zh='延州', modern_en='Yan\'an', modern_zh='延安', country='CHN',
               lat=36.5853, lon=109.4897, note_en='Yanzhou, seat of the Zhangwu army; the point is that of Yan\'an (approximate).', note_zh='延州，彰武军治所；坐标取延安（近似）。')
    d.request_wikidata('places', 'place.yanzhou_yan', "Yan'an")
    han_circuit(FUY, 909, 930, JW132, 'place.yanzhou_yan', 'Yanzhou, seat of the Zhongyi (later Zhangwu) army', '延州，忠义（后为彰武）军治所')
    d.add_relation(FUY, LLIANG, 'vassal_of', start=909, end=923, certainty='certain', source=XW40)
    d.add_relation(FUY, LTANG, 'merged_into', start=930, source=JW132)
    M(ids(FUY)[0], 50, 920, 'enwiki;' + XW40, 0.3, 920, 'Estimate: Fu, Fang, Dan and Yan. ' + DENS_N, '估计：鄜、坊、丹、延四州。' + DENS_Z)
    rate(FUY, [dict(econ=D_('Salt sold at Xizhou; no other fiscal work.', '于禧州开场卖颗盐；余无可考。'), mil=D_('"Never won a battle of note."', '“未尝立战功”。'),
                    cult=D_('No cultural work of its own.', '史无本朝之文化建树。'), tech=C_('Standard technology.', '通行之技术。'),
                    gov=D_('A Liang frontier command.', '梁之边镇。'), soc=C_('No massacre recorded.', '无屠戮之载。'))])

# ================================================================== 7. The Western Xi (D4) and Huilibao's Xi
WX_EN = ('The Xi king Quzhu, resenting Khitan rule, led a branch west to Guizhou early in the Tianyou era (c. 904), "hunted along the northern hills and '
         'bribed Liu Shouguang with musk and ginseng to put themselves under him"; his people grew to several thousand tents and tilled borrowed frontier '
         'land. His son Saola took the surname Li from Later Tang\'s Zhuangzong and "sent envoys with tribute" with his son Yela; after the cession of the '
         'northern prefectures (936) Yela served in Yelü Deguang\'s armies, "and then they are no more seen in China" (Xin Wudai shi ch. 74). No war, '
         'treaty or embassy of its own is recorded: a protected branch of the Xi under Yan, Jin and then Liao')
WX_ZH = ('奚王去诸怨契丹苛虐，天祐初（约904年）以别部西徙妫州，“依北山射猎，常采北山麝香、仁参赂刘守光以自托”，族至数千帐，借边民荒地种穄。子扫剌，后唐庄宗赐姓李，'
         '与子拽剌“数遣使朝贡”；936年割燕云入契丹后，拽剌常以兵从耶律德光，“其后不复见于中国”（《新五代史》卷七十四）。无自主之战事、盟约或遣使之载：受燕、晋及契丹庇护之奚别部')
X(name_en='Western Xi (Quzhu\'s branch)', name_zh='西奚（去诸部）', start=904, end=936, start_precision='circa', outcome='i1' if SW['D4'] == 'a' else 'defer',
  related_polity_id=LIAO, source=W + ';' + XW74,
  reason_en=(WX_EN + ('; I1 fails (S112 D4 a)' if SW['D4'] == 'a' else '; deferred to the Stage 3 close for a reading of the Liao shi (S112 D4 b)')),
  reason_zh=(WX_ZH + ('；I1不通过（S112 D4 a）' if SW['D4'] == 'a' else '；待第三阶段收尾时读《辽史》再定（S112 D4 b）')))
X(name_en='Xi state of Huilibao (Xiao Gan)', name_zh='奚国（回离保、萧干）', start=1123, end=1123, outcome='i3', related_polity_id=LIAO, source=W + ';' + LS114,
  reason_en='The Liao Xi king Huilibao proclaimed himself Emperor of the Xi at Jiangan hill in the first month of 1123 with the era Tianfu and three '
            'bureaux of military affairs (Xi, Han, Bohai), but was beaten by Guo Yaoshi and killed by his own men in the fifth month: "a false reign of '
            'eight months" at most (Liao shi ch. 114). Under about a year (I3)',
  reason_zh='辽奚王回离保1123年正月于箭笴山自立为奚国皇帝，改元天复，设奚、汉、渤海三枢密院；为郭药师所败，五月为其党所杀，“伪立凡八月”（《辽史》卷一百一十四），'
            '实不足八月。不足约一年（I3）')

# ================================================================== 8. Jingnan before 912: a sentence in the span note (no change of span)
sp = d.spans(JIN_L)[0]
if 'S112' not in sp['note_en']:
    d.set_span(JIN_L, 1, source=sp['source'] + ';' + Z266,
               note_en=sp['note_en'].replace(' Nominal start 924', ' G4 tested 907–912 (S112): Gao Jichang was Zhu Quanzhong\'s appointee, defended Jiangling with '
                                             'Ni Kefu\'s five thousand Liang troops and fought Lei Yangong at Liang\'s order (907; Zizhi tongjian ch. 266), so the start stays 912. Nominal start 924'),
               note_zh=sp['note_zh'].replace('名义起始', 'G4检验907—912年（S112）：高季昌为朱全忠所授，倚倪可福所领梁兵五千守江陵，奉梁命讨雷彦恭（907年；《资治通鉴》卷二百六十六），故起始仍为912年。名义起始', 1))

d.save()
print('S112 new polities:', NEW)
