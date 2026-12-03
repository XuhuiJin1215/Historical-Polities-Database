"""S105 — S3-G01-G2a: East Asia gap-filling 220–617 (first part): the Xianbei and Dingling regimes of the Sixteen Kingdoms
period (Duan of Liaoxi, Duan Qi, Yuwen, Zhai Wei), Qiao Zong's Shu, the Qiang kingdoms of Dangchang and Dengzhi, the Gaoche
kingdom of Afuzhiluo, and Tamna.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S105-G01-G2a.md. Template: changes/S104_G01_G1b.py.

G2 split by size (as G1 in S103): G2a now; G2b next = the Tarim city-states (Khotan, Kucha, Shanshan; tests of Shule, Yanqi
and Jushi; the Western Regions protectorate record).

New polities (default switches): Liaoxi (Duan), Qi (Duan), Yuwen, Wei (Zhai), Shu (Qiao), Dangchang, Dengzhi, Gaoche,
Tamna = 9 (P01463 onwards). Exclusions: Zhao (Duan Qin, i3), Kan, Zhang and Ma Gaochang (i5_v1), Usan (i4).

Switches (recommendation first; see the report for the tests):
  D1 End of Tamna: 'a' 1105 (made a Goryeo commandery, 耽罗郡) | 'b' 938 (its crown prince accepts the Seongju and Wangja
     titles from Goryeo; Tamna has no external action of its own afterwards: I5 V3).
  D2 Yuwen: 'a' added 302–344 (a chanyu's state with a capital and a chancellor, called a 国 by its neighbours)
          | 'b' non_polity (a tribal chiefdom; its chiefs were "eastern chiefs" of the Xianbei).
  D3 Dangchang and Dengzhi: 'a' both added (Qiang kings who proclaimed themselves and kept their own succession, armies and
     wars; titles from the courts were investiture) | 'b' both i1 (tributary chiefdoms, treated as the Chouchi successors X0043).
  D4 Gaoche: 'a' two spans 487–516 and c. 520–541 (a gap while its people were held by the Hephthalites)
           | 'b' one span 487–541 (the exile is not counted as a gap).
  D5 Usan: 'a' i4 (no ruler, institution or contemporary record; known only at its submission in 512)
         | 'b' i1 (as screened in S86: a tributary island after 512).

Run from the repo root:  python changes/S105_G01_G2a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S105_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S105')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
(WJIN, EJIN, HANZHAO, LZHAO, FYAN, FQIN, LYAN, WYAN, LQIN, NWEI, WWEI, NZHOU, TUYUHUN, ROURAN, HEPH, GAOCHANG,
 BAEKJE, SILLA, GORYEO, CHOUCHI2, LIUSONG) = ('P00161', 'P00171', 'P00167', 'P00172', 'P00177', 'P00180', 'P00186', 'P00185',
 'P00187', 'P00190', 'P00239', 'P00253', 'P00164', 'P00201', 'P00211', 'P00219', 'P00143', 'P00139', 'P00392', 'P01362', 'P00208')
ZZ, WS103, WS101, ZS49 = 'zztj_s105_ws', 'weishu103_ws', 'weishu101_ws', 'zhoushu49_ws'
SG, GRS, THY, XTS = 'samguksagi_s105_ws', 'goryeosa_s105_ws', 'tanghuiyao100_ws', 'xintangshu220_ws'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for args in [
        (ZZ, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 84, 85, 96–100, 107, 108, 114, 116, 136, 137, 141, 147–149, read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/資治通鑑', '2026-11-10', WS_NOTE + '; the dated entries on the Duan, Yuwen, Duan Kan, Duan Qin, Zhai Liao, Qiao Zong and the Gaoche kings'),
        (WS103, 'Wei Shou, Wei shu (魏书), ch. 103, Rouran and Gaoche (高车), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/魏書/卷103', '2026-11-10',
         WS_NOTE + '; this chapter was lost and restored from Bei shi ch. 98'),
        (ZS49, 'Linghu Defen, Zhou shu (周书), ch. 49, Dangchang Qiang and Dengzhi Qiang (宕昌羌、邓至羌), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/周書/卷49', '2026-11-10', WS_NOTE),
        (SG, 'Kim Busik, Samguk sagi (三国史记), ch. 4, 6, 7 (Silla annals) and 26 (Baekje annals), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/三國史記', '2026-11-10', WS_NOTE + '; Tamna 498, 662, 679; Usan 512'),
        (GRS, 'Goryeosa (高丽史), ch. 2, 4–11 (annals) and 57 (geography: 耽罗县), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/高麗史/卷五十七', '2026-11-10', WS_NOTE + '; Tamna 476, 938, 1011, the Seongju of 1024–1101 and 1105'),
        (THY, 'Wang Pu, Tang huiyao (唐会要), ch. 100, Tamna (耽罗国), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/唐會要/卷100', '2026-11-10',
         WS_NOTE + '; the king Yuri Dora, 8,000 households, envoys of the eighth month of 661'),
        (XTS, 'Ouyang Xiu et al., Xin Tangshu (新唐书), ch. 220, Tamna (儋罗), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/新唐書/卷220', '2026-11-10', WS_NOTE)]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary
for t in [dict(id='eth.dingling', en='Dingling', zh='丁零', note_en='A steppe people of the north, later counted among the Tiele; settled in Hebei and Henan in the 4th century',
               note_zh='北方草原民族，后归入铁勒；四世纪散居河北、河南', level='people', req='Dingling'),
          dict(id='eth.tiele', en='Tiele (Gaoche)', zh='铁勒（高车）', parent='eth.turkic', note_en='Turkic-speaking tribes of the steppe, called Gaoche ("high carts") by the Northern Wei',
               note_zh='草原突厥语诸部，北魏称为高车', level='people', req='Tiele people'),
          dict(id='eth.tamna', en='Tamna people', zh='耽罗人', note_en='The people of Jeju Island; their early language is unattested (perhaps Japonic, later replaced by Koreanic)',
               note_zh='济州岛居民；其早期语言无文献存世（或属日本语系，后为朝鲜语所替代）', level='people', req='~Tamna')]:
    req = t.pop('req')
    d.add_term('ethnic_groups', source='enwiki', **t)
    if not req.startswith('~'):
        d.request_wikidata('ethnic_groups', t['id'], req)
d.add_term('languages', source='enwiki', id='lang.tamna', en='Tamna', zh='耽罗语', level='language',
           note_en='The pre-Korean language of Jeju known from a few place names and glosses (Vovin 2013: Japonic); no ISO 639-3 or Glottolog code',
           note_zh='济州岛朝鲜语以前之语言，仅存若干地名与词语（Vovin 2013认为属日本语系）；无ISO 639-3或Glottolog代码')
d.add_term('titles', source='enwiki', id='title.seongju', en='Seongju', zh='星主', gender='m',
           note_en='"Star Lord": the title of the rulers of Tamna, by tradition granted by Silla and confirmed by Goryeo (938)',
           note_zh='耽罗统治者称号，相传为新罗所赐，938年高丽确认')
PLACES = [dict(id='place.lingzhi', en='Lingzhi', zh='令支', modern_en="Qian'an", modern_zh='迁安', country='CHN',
               note_en='The Duan capital in the Liaoxi commandery; the point is that of modern Qian\'an (approximate).', note_zh='段部都城，在辽西郡；坐标取今迁安（近似）。', req="~Qian'an"),
          dict(id='place.zimengchuan', en='Zimengchuan', zh='紫蒙川', modern_en='Chifeng', modern_zh='赤峰', country='CHN',
               note_en='The Yuwen capital; its site is uncertain (Chifeng or western Liaoning); the point is that of Chifeng (approximate).', note_zh='宇文部都城；地望不确定（赤峰或辽西）；坐标取今赤峰（近似）。', req='~Chifeng'),
          dict(id='place.dangchang', en='Dangchang', zh='宕昌城', modern_en='Tanchang County', modern_zh='宕昌县', country='CHN',
               note_en='The Dangchang capital, west of modern Tanchang; the point is that of Tanchang County (approximate).', note_zh='宕昌国都，在今宕昌县西；坐标取今宕昌县（近似）。', req='~Tanchang County'),
          dict(id='place.dengzhi', en='Dengzhi', zh='邓至城', modern_en='Jiuzhaigou County', modern_zh='九寨沟县', country='CHN',
               note_en='The Dengzhi capital, west of modern Jiuzhaigou; the point is that of Jiuzhaigou County (approximate).', note_zh='邓至国都，在今九寨沟县西；坐标取今九寨沟县（近似）。', req='~Jiuzhaigou County'),
          dict(id='place.jeju', en='Jeju', zh='济州', modern_en='Jeju City', modern_zh='济州市', country='KOR',
               note_en='The seat of the Seongju of Tamna on the north coast of the island (the Samseonghyeol is in the city).', note_zh='耽罗星主治所，在岛北岸（三姓穴在今市内）。', req='Jeju City')]
for pl in PLACES:
    req = pl.pop('req')
    d.add_term('places', source='enwiki', **pl)
    d.request_wikidata('places', pl['id'], req)

# ------------------------------------------------------------------ helpers
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason):
    pid = d.add_polity(fields={'region_id': EA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting='false')
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def han_attrs(pid, s, e, src):
    for att, val, role in [('ethnic_group', 'eth.han', 'ruling'), ('language', 'lang.middle_chinese', 'official'),
                           ('religion', 'rel.chinese_folk_religion', 'official'), ('ideology', 'ideo.confucianism', 'official')]:
        attr(pid, att, val, role, s, e, src=src)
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
def xian(pid, s, e, src, lang_cert=''):
    attr(pid, 'ethnic_group', 'eth.xianbei', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.xianbei', 'official', s, e, cert=lang_cert, src=src)
    attr(pid, 'religion', 'rel.xianbei_shamanism', 'official', s, e, src=src)

# ================================================================== 1. Liaoxi (the Duan)
DU = newp('duan', fields={'name_en': 'Liaoxi', 'name_zh': '辽西', 'qualifier_en': 'Duan', 'qualifier_zh': '段部', 'present_day_codes': 'CHN',
                          'founder_en': 'Duan Wuwuchen', 'founder_zh': '段务勿尘', 'evidence_tier': 'A', 'enwiki': 'Duan tribe'},
    spans=[{'start': '303', 'end': '338', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + ZZ,
            'note_en': 'From Duan Wuwuchen\'s enfeoffment as Duke of Liaoxi (303): Wang Jun, the Jin commander of You province, married a daughter to him '
                       'and memorialised the court to grant him the Liaoxi commandery (Zizhi tongjian ch. 85), as Tuoba Yilu became Duke of Dai (P00169, '
                       '310). The Duan then held Liaoxi "and were subjects of Jin", with over 30,000 households and 40,000–50,000 horsemen, their capital '
                       'at Lingzhi. Nominal submission to Western Jin and, from 313, to Shi Le left their own succession and army (I1). After Duan Jilujuan\'s '
                       'death (318) the house split: Duan Pidi held Ji for Jin until Later Zhao took him (321), while Duan Mobo ruled at Lingzhi; at its '
                       'height the state reached from Yuyang to the Liao river. Ends 338, when Later Zhao and Former Yan attacked together and Duan Liao '
                       'abandoned Lingzhi for the Miyun mountains; he went over to Former Yan in the twelfth month and was killed in 339. Traditional '
                       '(nominal) start: the chiefs Rilujuan and Qizhen in the 3rd century (genealogy without dates). Later Zhao set Duan Liao\'s brother '
                       'Duan Lan at Lingzhi with 5,000 Xianbei (343) as its garrison: not counted (I2). Duan Kan\'s Qi (350–356) is a separate polity '
                       '(another title and territory, §3.3). Evidence tier A (I4 v1.24): first contemporary record 303 (Jin records used by the Jin shu '
                       'and the Zizhi tongjian).',
            'note_zh': '自段务勿尘受封辽西公起（303年）：晋幽州都督王浚以女妻之，表以辽西郡封务勿尘为辽西公（《资治通鉴》卷八十五），与拓跋猗卢受封代公'
                       '（P00169，310年）同例。段部遂“据有辽西之地，而臣于晋”，统三万余家，控弦四五万骑，都令支。名义上臣属西晋、313年后臣属石勒，'
                       '其继承与军队自主（I1）。318年段疾陆眷死后部众分裂：段匹磾据蓟为晋守，至321年为后赵所擒；段末波据令支；极盛时疆域东起渔阳、西至辽水。'
                       '338年后赵、前燕夹攻，段辽弃令支奔密云山，同年十二月降前燕，339年被杀而止。传统（名义）起始：三世纪首领日陆眷、乞珍（仅有世系而无年代）。'
                       '343年后赵命段辽弟段兰率鲜卑五千人屯令支，为其戍守：不计（I2）。段龛之齐（350—356年）为另一政权（称号与领土不同，§3.3）。'
                       '证据等级A（I4 v1.24）：最早同时代记载为303年（《晋书》《资治通鉴》所据晋代记录）。'}],
    phases=[P(303, 338, 'Dukes of Liaoxi', '辽西公时期',
              'From Duan Wuwuchen\'s enfeoffment (303): the Duan dukes at Lingzhi, Wang Jun\'s allies against Han-Zhao, then rivals of the Murong, until Later Zhao and Former Yan destroyed them (338).',
              '自段务勿尘受封（303年）起：令支之段氏诸公，先为王浚之盟友以抗汉赵，后与慕容氏相争，至后赵、前燕灭之（338年）。')],
    src='enwiki;' + ZZ, reason='S86 C069')
d.add_name(DU, 'historiographic', 'Duan', '段部', source='enwiki', note_en='After the ruling house (Duan tribe)', note_zh='以统治家族称之（段部鲜卑）')
d.add_name(DU, 'alternative', 'Liaoxi State', '辽西国', source='zhwiki')
attr(DU, 'capital', 'place.lingzhi', 'seat', 303, 338, src='enwiki;' + ZZ)
attr(DU, 'government_type', 'gov.confed.tribal', '', 303, 338, src='enwiki;' + ZZ,
     nen='Duan chiefs over Xianbei tribes, dukes by Jin investiture', nzh='段氏首领统领鲜卑诸部，受晋封为公')
xian(DU, 303, 338, 'enwiki', lang_cert='probable')
for en, zh, s, e, sp, ep, title, role, nen, nzh in [
        ('Duan Wuwuchen', '段务勿尘', 303, 310, '', 'circa', 'title.duke', 'monarch', 'Chief of the Duan before 303; made Duke of Liaoxi at Wang Jun\'s request (303); died about 310 or 311', '303年前已为段部首领；应王浚之请受封辽西公；约310或311年卒'),
        ('Duan Jilujuan', '段疾陆眷', 310, 318, 'circa', '', 'title.duke', 'monarch', 'Son of Wuwuchen; made peace with Shi Le (313)', '务勿尘之子；313年与石勒和'),
        ('Duan Shefuchen', '段涉复辰', 318, 318, '', '', 'title.duke', 'monarch', 'Uncle of Jilujuan; killed by Duan Mobo the same year', '疾陆眷之叔；同年为段末波所杀'),
        ('Duan Mobo', '段末波', 318, 325, '', '', 'title.duke', 'monarch', 'Cousin of Jilujuan; ruled at Lingzhi', '疾陆眷之从弟；据令支'),
        ('Duan Pidi', '段匹磾', 318, 321, '', '', 'title.chieftain', 'rival_claimant', 'Brother of Jilujuan; held Ji and Yanci for Jin until captured by Later Zhao (321)', '疾陆眷之弟；据蓟及厌次为晋守，321年为后赵所擒'),
        ('Duan Ya', '段牙', 325, 325, '', '', 'title.duke', 'monarch', 'Brother of Mobo; overthrown when he tried to move the capital', '末波之弟；欲迁都而被废'),
        ('Duan Liao', '段辽', 325, 338, '', '', 'title.duke', 'monarch', 'Cousin of Duan Ya; surrendered to Former Yan (338) and was killed (339)', '段牙之从兄；338年降前燕，339年被杀')]:
    add(DU, en, zh, s=s, e=e, sp=sp, ep=ep, title=title, role=role, alt_en='Duke of Liaoxi' if title == 'title.duke' else '', alt_zh='辽西公' if title == 'title.duke' else '',
        nen=nen, nzh=nzh, src='enwiki;' + ZZ)
d.add_relation(DU, WJIN, 'vassal_of', start=303, end=316, certainty='probable', source='zhwiki;' + ZZ, note_en='Nominal: "held Liaoxi and were subjects of Jin"', note_zh='名义上：“据有辽西之地，而臣于晋”')

# ================================================================== 2. Qi (Duan Kan)
DQ = newp('duan_qi', fields={'name_en': 'Qi', 'name_zh': '齐', 'qualifier_en': 'Duan', 'qualifier_zh': '段', 'present_day_codes': 'CHN',
                             'founder_en': 'Duan Kan', 'founder_zh': '段龛', 'evidence_tier': 'A'},
    spans=[{'start': '350', 'end': '356', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + ZZ,
            'note_en': 'From Duan Kan\'s proclamation as King of Qi at Guanggu (seventh month of 350; Zizhi tongjian ch. 98): the son of Duan Lan, he led '
                       'the Duan Xianbei south from Lingzhi in the collapse of Later Zhao, refused Ran Min, held Chenliu, then took Qing province. In the '
                       'second month of 351 he submitted to Eastern Jin, which made him General Who Guards the North and Duke of Qi; Jin had no control '
                       'of his territory (I1, nominal). Ends 356: Murong Ke of Former Yan crossed the Yellow River, beat him on the Zi river (first month) '
                       'and besieged Guanggu; Duan Kan surrendered on the bingzi day of the eleventh month (22 December 356; Zizhi tongjian ch. 100) and '
                       'was killed in 357. A separate polity from the Duan dukes of Liaoxi (P01463: another state title and territory after a 12-year '
                       'break, §3.3). Evidence tier A (I4 v1.24): first contemporary record 350.',
            'note_zh': '自段龛于广固自称齐王起（350年七月；《资治通鉴》卷九十八）：段兰之子，后赵崩溃之际率段部鲜卑自令支南徙，不附冉闵，据陈留，继而东据青州。'
                       '351年二月请以青州内附东晋，晋以为镇北将军，封齐公；晋不能制其地（I1，名义）。356年前燕慕容恪渡河，正月大破龛于淄水，进围广固；'
                       '十一月丙子（356年12月22日；《资治通鉴》卷一百）龛面缚出降，357年被杀而止。与辽西段氏诸公（P01463）为不同政权：中断十二年后称号与领土皆异（§3.3）。'
                       '证据等级A（I4 v1.24）：最早同时代记载为350年。'}],
    phases=[P(350, 356, 'Duan Kan at Guanggu', '段龛据广固时期',
              'Short phase: the whole polity. From Duan Kan\'s proclamation as King of Qi (350): Qing province held as a nominal Jin duchy, until the siege and surrender of Guanggu (356).',
              '短阶段：政权全期。自段龛称齐王（350年）起：以晋之名义公国据有青州，至广固被围而降（356年）。')],
    src='enwiki;' + ZZ, reason='Sweep of enwiki\'s and zhwiki\'s lists of the other states of the Sixteen Kingdoms (not in the S86 screen)')
d.add_name(DQ, 'historiographic', 'Duan Qi', '段齐', source='enwiki')
attr(DQ, 'capital', 'place.guanggu', 'seat', 350, 356, src='enwiki;' + ZZ)
attr(DQ, 'government_type', 'gov.mon.absolute', '', 350, 356, src='enwiki;' + ZZ, nen='A king, then a duke under Jin titles, with his own officials and governors', nzh='先称王，后受晋公爵，自署官属与刺史')
attr(DQ, 'ethnic_group', 'eth.xianbei', 'ruling', 350, 356, src='enwiki')
attr(DQ, 'language', 'lang.literary_chinese', 'official', 350, 356, src='enwiki', nen='Written administration in Chinese (letters to Murong Jun, Jin titles)', nzh='以汉文施政（致慕容儁书、晋之官号）')
add(DQ, 'Duan Kan', '段龛', s=350, e=351, alt_en='King of Qi', alt_zh='齐王', src='enwiki;' + ZZ, nen='Proclaimed himself King of Qi at Guanggu (350)', nzh='350年于广固自称齐王')
add(DQ, 'Duan Kan', '段龛', s=351, e=356, title='title.duke', alt_en='Duke of Qi', alt_zh='齐公', src='enwiki;' + ZZ,
    nen='Accepted the title Duke of Qi from Eastern Jin (351); surrendered to Former Yan (356), killed in 357', nzh='351年受东晋齐公之封；356年降前燕，357年被杀')
d.add_relation(DQ, EJIN, 'vassal_of', start=351, end=356, certainty='probable', source='enwiki;' + ZZ, note_en='Nominal: Duke of Qi and General Who Guards the North', note_zh='名义上：齐公、镇北将军')

# ================================================================== 3. Yuwen (D2)
YW = None
if SW['D2'] == 'a':
    YW = newp('yuwen', fields={'name_en': 'Yuwen', 'name_zh': '宇文部', 'present_day_codes': 'CHN', 'founder_en': 'Yuwen Mogui', 'founder_zh': '宇文莫圭',
                               'evidence_tier': 'A'},
        spans=[{'start': '302', 'end': '344', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + ZZ,
                'note_en': 'From Yuwen Mogui\'s state under the title of chanyu: in 302 the Zizhi tongjian (ch. 84) records "the Xianbei Yuwen Chanyu Mogui, '
                           'his tribes strong", who sent his brother Quyun against Murong Hui and besieged Jicheng (I3: a ruler with a state title, a capital at '
                           'Zimengchuan and, later, a chancellor; Murong Han called it a state, 其国). The Yuwen ruled the Kumo Xi and Khitan and kept '
                           'their own succession and wars; their submission to Later Zhao (Yidougui "served Zhao very carefully") was nominal (I1). Ends '
                           '344 (Zizhi tongjian; 345 in the Wei shu), when Murong Huang of Former Yan took their capital; Yidougui fled and died north of the '
                           'desert, and "the Yuwen were scattered". Traditional (nominal) start: the chiefs Puhui and Mona and Yuwen Mohuai, "eastern chief" '
                           'of the Xianbei in the 3rd century (dates uncertain). Evidence tier A (I4 v1.24): first contemporary record 302 (D2 a).',
                'note_zh': '自宇文莫圭称单于立国起：《资治通鉴》卷八十四于302年记“鲜卑宇文单于莫圭部众强盛”，遣弟屈云攻慕容廆，围棘城（I3：有国号之君，'
                           '都紫蒙川，后置相；慕容翰称之为“其国”）。宇文部统库莫奚、契丹，继承与征伐自主；臣附后赵（逸豆归“事赵甚谨”）为名义上（I1）。'
                           '344年（《资治通鉴》；《魏书》作345年）前燕慕容皝克其都城，逸豆归走死漠北，“宇文氏由是散亡”而止。传统（名义）起始：三世纪之普回、'
                           '莫那及鲜卑东部大人宇文莫槐（年代不确）。证据等级A（I4 v1.24）：最早同时代记载为302年（D2 a）。'}],
        phases=[P(302, 344, 'Yuwen chanyus at Zimengchuan', '紫蒙川宇文单于时期',
                  'The whole polity. From Mogui\'s attack on the Murong as chanyu (302): wars with the Murong and the Duan, the defeat before Jicheng (319), Yidougui\'s usurpation (333), until the Former Yan conquest (344).',
                  '政权全期。自莫圭以单于之名攻慕容部（302年）起：与慕容、段部交战，棘城之败（319年），逸豆归篡位（333年），至前燕灭之（344年）。')],
        src='enwiki;' + ZZ, reason='S86 C070 (tested with the Duan; S105 D2 a)')
    attr(YW, 'capital', 'place.zimengchuan', 'seat', 302, 344, cert='probable', src='enwiki')
    attr(YW, 'government_type', 'gov.confed.tribal', '', 302, 344, src='enwiki;' + ZZ, nen='Chanyus of the Yuwen house over Xianbei, Kumo Xi and Khitan tribes', nzh='宇文氏单于统领鲜卑、库莫奚、契丹诸部')
    xian(YW, 302, 344, 'enwiki;zhwiki', lang_cert='disputed')
    add(YW, 'Yuwen Mogui', '宇文莫圭', s=302, sp='floruit', ep='unknown', title='title.chanyu', alt_en='Yuwen Chanyu Mogui', alt_zh='宇文单于莫圭', src='enwiki;' + ZZ,
        nen='Attacked Murong Hui and besieged Jicheng (302)', nzh='302年攻慕容廆，围棘城')
    add(YW, 'Yuwen Xiduguan', '宇文悉独官', s=319, sp='floruit', ep='unknown', title='title.chanyu', src='enwiki', nen='Son of Mogui; routed before Jicheng (319)', nzh='莫圭之子；319年败于棘城')
    add(YW, 'Yuwen Qidegui', '宇文乞得归', e=333, sp='unknown', title='title.chanyu', src='enwiki', nen='Defeated by the Murong (325); overthrown by his cousin (333)', nzh='325年为慕容部所败；333年为从兄所废')
    add(YW, 'Yuwen Yidougui', '宇文逸豆归', s=333, e=344, title='title.chanyu', src='enwiki;' + ZZ, nen='Usurped the throne (333); fled and died north of the desert (344)', nzh='333年篡位；344年走死漠北')
    d.add_relation(YW, LZHAO, 'vassal_of', start=333, end=344, certainty='probable', source=ZZ, note_en='Nominal: Yidougui "served Zhao very carefully" and sent tribute', note_zh='名义上：逸豆归“事赵甚谨，贡献属路”')

# ================================================================== 4. Wei (Zhai Liao)
ZW = newp('zhai_wei', fields={'name_en': 'Wei', 'name_zh': '魏', 'qualifier_en': 'Zhai', 'qualifier_zh': '翟', 'present_day_codes': 'CHN',
                              'founder_en': 'Zhai Liao', 'founder_zh': '翟辽', 'evidence_tier': 'A', 'enwiki': 'Zhai Wei'},
    spans=[{'start': '388', 'end': '392', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + ZZ,
            'note_en': 'From Zhai Liao\'s proclamation as Heavenly King of Wei with the era name Jianguang and a court of officials (second month of 388; '
                       'Zizhi tongjian ch. 107), after Murong Chui of Later Yan beheaded his envoy and refused his submission. The Dingling Zhai had '
                       'rebelled at Liyang (386) and changed sides between Eastern Jin and Later Yan; Liao moved to Huatai (fifth month of 388). Ends 392: '
                       'Murong Chui crossed the Yellow River at Liyang, routed Zhai Zhao (sixth month) and took Huatai; Zhai Zhao fled to Western Yan. '
                       'Nominal start: 386 (the revolt at Liyang). Evidence tier A (I4 v1.24): first contemporary record 386.',
            'note_zh': '自翟辽自称魏天王、改元建光、置百官起（388年二月；《资治通鉴》卷一百七）：后燕慕容垂斩其使者，拒其请降。丁零翟氏386年据黎阳起兵，'
                       '反复于东晋、后燕之间；388年五月翟辽徙屯滑台。392年慕容垂自黎阳渡河，六月大破翟钊，取滑台，翟钊奔西燕而止。名义起始：386年（黎阳起兵）。'
                       '证据等级A（I4 v1.24）：最早同时代记载为386年。'}],
    phases=[P(388, 392, 'Zhai Liao and Zhai Zhao', '翟辽、翟钊时期',
              'Short phase: the whole polity. From Zhai Liao\'s proclamation (388): raids on Eastern Jin and Later Yan from Huatai, until Murong Chui\'s conquest (392).',
              '短阶段：政权全期。自翟辽称天王（388年）起：自滑台侵掠东晋与后燕，至慕容垂灭之（392年）。')],
    src='enwiki;' + ZZ, reason='S86 C073')
attr(ZW, 'capital', 'place.huatai', 'seat', 388, 392, src='enwiki;' + ZZ)
attr(ZW, 'government_type', 'gov.mon.absolute', '', 388, 392, src='enwiki;' + ZZ, nen='A Heavenly King with era names and imperial offices', nzh='天王，立年号，置百官')
attr(ZW, 'ethnic_group', 'eth.dingling', 'ruling', 388, 392, src='enwiki')
attr(ZW, 'language', 'lang.literary_chinese', 'official', 388, 392, src='enwiki', nen='Written administration of a Chinese-style court', nzh='中原式朝廷之文书')
add(ZW, 'Zhai Liao', '翟辽', s=388, e=391, title='title.heavenly_king', alt_en='Heavenly King of Wei', alt_zh='魏天王', src='enwiki;' + ZZ, nen='Era name Jianguang (388–391)', nzh='年号建光（388—391年）')
add(ZW, 'Zhai Zhao', '翟钊', s=391, e=392, title='title.heavenly_king', alt_en='Heavenly King of Wei', alt_zh='魏天王', src='enwiki;' + ZZ, nen='Era name Dingding; fled to Western Yan (392)', nzh='年号定鼎；392年奔西燕')

# ================================================================== 5. Shu (Qiao Zong)
QS = newp('qiao_shu', fields={'name_en': 'Shu', 'name_zh': '蜀', 'qualifier_en': 'Qiao', 'qualifier_zh': '谯', 'present_day_codes': 'CHN',
                              'founder_en': 'Qiao Zong', 'founder_zh': '谯纵', 'evidence_tier': 'A'},
    spans=[{'start': '405', 'end': '413', 'certainty': 'certain', 'source': 'enwiki;zhwiki;' + ZZ,
            'note_en': 'From the mutiny at Wuchengshuikou (early 405; Zizhi tongjian ch. 114): the Yi province soldiers forced their officer Qiao Zong to lead '
                       'them, killed the governor Mao Qu and his brothers, and made Qiao Prince of Chengdu with his capital at Chengdu. He beat back the '
                       'Jin expeditions of 406 and 408, declared himself a vassal of Later Qin (ninth month of 407), and was created Prince of Shu by Yao '
                       'Xing (409): nominal (I1). Ends 413, when Liu Yu\'s general Zhu Lingshi came up the Min river, took Chengdu (seventh month) and '
                       'Qiao Zong hanged himself (Zizhi tongjian ch. 116). Evidence tier A (I4 v1.24): first contemporary record 405.',
            'note_zh': '自五城水口兵变起（405年初；《资治通鉴》卷一百十四）：益州兵逼参军谯纵为主，杀刺史毛璩及其兄弟，推纵为成都王，都成都。'
                       '406年、408年两败晋师，407年九月称藩于后秦，409年姚兴封为蜀王：名义上（I1）。413年刘裕遣朱龄石自外水取成都，七月城破，谯纵自缢而止'
                       '（《资治通鉴》卷一百十六）。证据等级A（I4 v1.24）：最早同时代记载为405年。'}],
    phases=[P(405, 413, 'Qiao Zong at Chengdu', '谯纵据成都时期',
              'Short phase: the whole polity. From the mutiny of 405: Sichuan held against Jin with Later Qin\'s support, until Zhu Lingshi\'s conquest (413).',
              '短阶段：政权全期。自405年兵变起：以后秦为援据蜀抗晋，至朱龄石平蜀（413年）。')],
    src='enwiki;' + ZZ, reason='S86 C074')
d.add_name(QS, 'historiographic', 'Western Shu', '西蜀', source='enwiki')
d.add_name(QS, 'historiographic', 'Qiao Shu', '谯蜀', source='enwiki')
attr(QS, 'capital', 'place.chengdu', 'seat', 405, 413, src='enwiki;' + ZZ)
attr(QS, 'government_type', 'gov.mon.absolute', '', 405, 413, src='enwiki;' + ZZ, nen='A prince (王) whose kinsmen held the court and the army', nzh='称王，族人掌朝政与军事')
han_attrs(QS, 405, 413, 'enwiki')
add(QS, 'Qiao Zong', '谯纵', s=405, e=413, alt_en='Prince of Chengdu; Prince of Shu', alt_zh='成都王、蜀王', src='enwiki;' + ZZ,
    nen='Made Prince of Chengdu by the mutineers (405); Prince of Shu under Later Qin (409); hanged himself (413)', nzh='405年为乱兵推为成都王；409年受后秦封为蜀王；413年自缢')
d.add_relation(QS, LQIN, 'vassal_of', start=407, end=413, certainty='probable', source='enwiki;' + ZZ, note_en='Nominal: declared himself a vassal (407); Prince of Shu by Yao Xing (409)', note_zh='名义上：407年称藩；409年姚兴封为蜀王')

# ================================================================== 6. Dangchang and Dengzhi (D3)
DC = DZ = None
if SW['D3'] == 'a':
    DC = newp('dangchang', fields={'name_en': 'Dangchang', 'name_zh': '宕昌', 'present_day_codes': 'CHN', 'founder_en': 'Liang Qin', 'founder_zh': '梁勤',
                                   'evidence_tier': 'A', 'enwiki': 'Dangchang Kingdom'},
        spans=[{'start': '424', 'end': '564', 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;' + WS101 + ';' + ZS49,
                'note_en': 'From the first record of the Dangchang kingdom: at the beginning of Emperor Taiwu\'s reign (c. 424) Liang Mihu, grandson of Liang '
                           'Qin, who "won the hearts of the Qiang chiefs and called himself king", sent his son to the Northern Wei court and was confirmed as '
                           'King of Dangchang (Wei shu ch. 101; Zhou shu ch. 49: "Taiwu granted him the title he already used"). About 20,000 households of '
                           'Qiang in the mountains of the upper Bailong river (southern Gansu), with their own succession, army and wars: they relieved Wudu '
                           '(Liang Miji), fought the Tuyuhun and, from 534, raided Western Wei with them. Titles from Northern Wei, the Southern dynasties, Western '
                           'Wei and Northern Zhou were investiture (I1, I5 V1–V3); Western Wei put Liang Miding on the throne after his brother\'s murder '
                           '(541) and restored him against his kinsman Liaogan (550), both members of the house. Ends 564, when Liang Miding raided Taozhou '
                           'with the Tuyuhun and Emperor Wu of Northern Zhou had Tian Hong destroy the kingdom and make it Dangzhou (Zhou shu ch. 49) '
                           '(D3 a). Traditional (nominal) start: Liang Qin\'s royal title (date unknown). Evidence tier A (I4 v1.24): first contemporary record c. 424.',
                'note_zh': '自宕昌国首见记载起：北魏太武帝初（约424年），“世为酋帅，得羌豪心，乃自称王”之梁勤之孙梁弥忽遣子入魏，受拜宕昌王（《魏书》卷一百一；'
                           '《周书》卷四十九：“太武因其所称而授之”）。白龙江上游山地（陇南）羌人二万余落，继承、军队、征伐自主：弥机救武都，与吐谷浑相争，534年后与吐谷浑'
                           '共寇西魏。北魏、南朝、西魏、北周所授官爵为册封（I1；I5 V1—V3）；541年仚定被杀后西魏立其弟弥定，550年又为之讨族人獠甘复位，皆为王族之内。'
                           '564年梁弥定引吐谷浑寇洮州，北周武帝遣田弘讨灭之，以其地为宕州（《周书》卷四十九）而止（D3 a）。传统（名义）起始：梁勤称王（年代不详）。'
                           '证据等级A（I4 v1.24）：最早同时代记载约为424年。'}],
        phases=[P(424, 534, 'Kings of Dangchang under Northern Wei', '北魏时期之宕昌王',
                  'From Liang Mihu\'s submission (c. 424): kings invested by Northern Wei and the Southern dynasties, in rivalry with the Tuyuhun, until the partition of Northern Wei (534).',
                  '自梁弥忽内附（约424年）起：受北魏及南朝册封之宕昌王，与吐谷浑相争，至北魏分裂（534年）。'),
                P(534, 564, 'Between Western Wei and the Tuyuhun', '西魏与吐谷浑之间',
                  'From the partition of Northern Wei (534): raids on Western Wei with the Tuyuhun, kings set up by Western Wei within the house (541, 550), until the Northern Zhou conquest (564).',
                  '自北魏分裂（534年）起：与吐谷浑共寇西魏，西魏于王族中立王（541年、550年），至北周灭之（564年）。')],
        src='enwiki;' + WS101, reason='Sweep of zhwiki\'s list of the other states of the period (not in the S86 screen; S105 D3 a)')
    d.add_name(DC, 'alternative', 'Dangchang Qiang', '宕昌羌', source='enwiki')
    attr(DC, 'capital', 'place.dangchang', 'seat', 424, 564, sp='circa', src='enwiki')
    attr(DC, 'government_type', 'gov.confed.tribal', '', 424, 564, sp='circa', src='enwiki;' + WS101, nen='Kings of the Liang house over Qiang tribes; "no laws and no corvée" (Wei shu)', nzh='梁氏王统领羌部；“国无法令，又无徭赋”（《魏书》）')
    attr(DC, 'ethnic_group', 'eth.qiang', 'ruling', 424, 564, sp='circa', src='enwiki')
    attr(DC, 'language', 'lang.qiang', 'official', 424, 564, sp='circa', cert='probable', src='enwiki', nen='Spoken Qiangic speech; no writing ("they have no script", Wei shu)', nzh='羌语口语；无文字（《魏书》“俗无文字”）')
    for en, zh, s, e, sp, ep, nen, nzh in [
            ('Liang Mihu', '梁弥忽', 424, '', 'floruit', 'unknown', 'Grandson of Liang Qin; confirmed as King of Dangchang by Emperor Taiwu', '梁勤之孙；太武帝拜为宕昌王'),
            ('Liang Mizhi', '梁弥治', '', 478, 'unknown', '', 'Northern Wei saved him from his uncle Yangzi, backed by the Tuyuhun', '其叔羊子借吐谷浑兵夺位，北魏救之'),
            ('Liang Miji', '梁弥机', 478, 485, '', '', 'Relieved Wudu against Yang Wendu; made Duke of Henan by Emperor Xiaowen', '救武都破杨文度；孝文帝封河南公'),
            ('Liang Mibo', '梁弥博', 485, 485, '', '', '', ''),
            ('Liang Mixie', '梁弥颉', 485, 488, '', '', '', ''),
            ('Liang Micheng', '梁弥承', 488, '', '', 'unknown', '', ''),
            ('Liang Mihe', '梁弥颔', '', 502, 'unknown', '', '', ''),
            ('Liang Miyong', '梁弥邕', 502, '', '', 'unknown', '', ''),
            ('Liang Xianding', '梁仚定', '', 541, 'unknown', '', 'Raided Jincheng with the Tuyuhun (534); killed by his own men (541)', '534年引吐谷浑寇金城；541年为其下所杀'),
            ('Liang Miding', '梁弥定', 541, 550, '', '', 'Set up by Western Wei after his brother\'s death; driven out by his kinsman Liaogan (550)', '兄死后西魏立之；550年为族人獠甘所逐'),
            ('Liang Liaogan', '梁獠甘', 550, 550, '', '', 'Usurper from the royal house; killed by the Western Wei army', '王族篡位者；为西魏军所斩'),
            ('Liang Miding', '梁弥定', 550, 564, '', '', 'Restored by Western Wei; his raids led to the Northern Zhou conquest (564)', '西魏为之复位；其寇掠招致北周灭国（564年）')]:
        add(DC, en, zh, s=s, e=e, sp=sp, ep=ep, alt_en='King of Dangchang', alt_zh='宕昌王', nen=nen, nzh=nzh, src='enwiki;' + WS101 + ';' + ZS49)
    d.add_relation(DC, NWEI, 'vassal_of', start=424, end=534, certainty='probable', source=WS101, note_en='Nominal: kings invested by Northern Wei, with tribute', note_zh='名义上：受北魏册封并朝贡')
    d.add_relation(DC, WWEI, 'vassal_of', start=535, end=557, certainty='disputed', source=ZS49, note_en='Nominal, with repeated revolts', note_zh='名义上，屡叛')
    DZ = newp('dengzhi', fields={'name_en': 'Dengzhi', 'name_zh': '邓至', 'present_day_codes': 'CHN', 'founder_en': 'Xiang Shuzhi', 'founder_zh': '像舒治',
                                 'evidence_tier': 'A', 'enwiki': 'Dengzhi'},
        spans=[{'start': '430', 'end': '554', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;' + WS101 + ';' + ZS49,
                'note_en': 'From the first record of the Dengzhi kingdom of the Baishui Qiang: Xiang Qudan sent horses to Emperor Wen of Liu Song (424–453; '
                           'zhwiki dates the kingdom from c. 430). Its kings, of the Xiang house, "called themselves king" (Zhou shu ch. 49), had eleven '
                           'generations from Xiang Shuzhi to Xiang Yanheng, and were invested by Liu Song, Southern Qi, Northern Wei and Liang (I1, I5 V1–V3, '
                           'as Dangchang to its north) (D3 a). Ends 554 (first year of Emperor Gong of Western Wei): the Tuyuhun drove Xiang Yanheng out, '
                           'and Yuwen Tai had him escorted back by Western Wei troops; nothing more is recorded, and Northern Zhou had made the land Dengzhou '
                           'by 557 (nominally continued under Western Wei protection until then). Traditional (nominal) start: Xiang Shuzhi\'s royal title '
                           '(date unknown). Evidence tier A (I4 v1.24): first contemporary record c. 430 (Song records).',
                'note_zh': '自白水羌邓至国首见记载起：像屈耽于宋文帝时（424—453年）献马（中文维基作约430年立国）。像氏诸王“自称王焉”（《周书》卷四十九），'
                           '自像舒治至像檐桁凡十一世，受刘宋、南齐、北魏、梁册封（I1；I5 V1—V3，与其北之宕昌同）（D3 a）。554年（西魏恭帝元年）为吐谷浑所攻，'
                           '像檐桁失国来奔，宇文泰遣兵送还；此后无载，至557年北周已以其地为邓州（其间在西魏保护下名义延续）而止。传统（名义）起始：像舒治称王（年代不详）。'
                           '证据等级A（I4 v1.24）：最早同时代记载约为430年（刘宋记录）。'}],
        phases=[P(430, 554, 'Kings of the Baishui Qiang', '白水羌诸王时期',
                  'The whole polity. From Xiang Qudan\'s tribute to Liu Song (c. 430): kings of the Xiang house invested by the Southern and Northern courts, until the Tuyuhun attack of 554.',
                  '政权全期。自像屈耽贡于刘宋（约430年）起：受南北朝册封之像氏诸王，至554年吐谷浑来攻。')],
        src='enwiki;' + ZS49, reason='Sweep of zhwiki\'s list of the other states of the period (not in the S86 screen; S105 D3 a)')
    d.add_name(DZ, 'alternative', 'Baishui Qiang', '白水羌', source='enwiki')
    attr(DZ, 'capital', 'place.dengzhi', 'seat', 430, 554, sp='circa', src='enwiki')
    attr(DZ, 'government_type', 'gov.confed.tribal', '', 430, 554, sp='circa', src='enwiki;' + ZS49, nen='Kings of the Xiang house over the Baishui Qiang; customs as in Dangchang', nzh='像氏王统领白水羌；风俗与宕昌同')
    attr(DZ, 'ethnic_group', 'eth.qiang', 'ruling', 430, 554, sp='circa', src='enwiki')
    attr(DZ, 'language', 'lang.qiang', 'official', 430, 554, sp='circa', cert='probable', src='enwiki', nen='Spoken Qiangic speech; no writing recorded', nzh='羌语口语；无文字记载')
    for en, zh, s, e, sp, ep, nen, nzh in [
            ('Xiang Qudan', '像屈耽', 430, '', 'floruit', 'unknown', 'Sent horses to Emperor Wen of Song (424–453)', '宋文帝时献马'),
            ('Xiang Shupeng', '像舒彭', 479, 509, 'floruit', '', 'Envoys to Southern Qi, Northern Wei and Liang; titled King of Dengzhi', '遣使南齐、北魏、梁；受封邓至王'),
            ('Xiang Lanti', '像览蹄', 509, '', '', 'unknown', '', ''),
            ('Xiang Yanheng', '像檐桁', '', 554, 'unknown', '', 'Driven out by the Tuyuhun (554) and escorted back by Western Wei', '554年为吐谷浑所逐，西魏遣兵送还')]:
        add(DZ, en, zh, s=s, e=e, sp=sp, ep=ep, alt_en='King of Dengzhi', alt_zh='邓至王', nen=nen, nzh=nzh, src='enwiki;' + ZS49)
    d.add_relation(DZ, NWEI, 'vassal_of', start=480, end=534, certainty='probable', source=WS101, note_en='Nominal: Xiang Shuzhi made King of Dengzhi by Emperor Xiaowen', note_zh='名义上：孝文帝拜像舒治为邓至王')

# ================================================================== 7. Gaoche (D4)
G2SP = SW['D4'] == 'a'
GC_SP = ([{'start': '487', 'end': '516', 'certainty': 'certain', 'source': 'enwiki;' + WS103 + ';' + ZZ}] +
         ([{'start': '520', 'end': '541', 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;' + WS103 + ';' + ZZ}] if G2SP else []))
if not G2SP:
    GC_SP[0].update({'end': '541', 'end_precision': 'circa', 'certainty': 'probable'})
GC_SP[0]['note_en'] = ('From Afuzhiluo\'s secession (487; Zizhi tongjian ch. 136, Wei shu ch. 103): the Fufuluo chief of the Gaoche, subject to the Rouran, '
                       'led over 100,000 tents west to the north-west of Jushi when Doulun attacked Wei, made himself king ("Houloufule", great son of heaven) '
                       'with his cousin Qiongqi as heir in the south, and beat off Doulun\'s pursuit (I3). He sent envoys to Wei (490), killed the Kan king of '
                       'Gaochang and set up Zhang Mengming (c. 488–496). Qiongqi was killed by the Hephthalites; Afuzhiluo was killed by his people, his kinsman '
                       'Baliyan reigned a year, and the people then took Qiongqi\'s son Mi\'etu from the Hephthalites as king. Mi\'etu killed the Rouran khagan '
                       'Futu (508), but in 516 the khagan Chounu captured and killed him and "his people all went over to the Hephthalites". ' +
                       ('Ends the first span there (D4 a: a gap of about four years). ' if G2SP else
                        'The Hephthalites later let his brother Yifu return (c. 520), who was confirmed as King of Gaoche by Wei (522) and drove the khagan '
                        'Poluomen to Liangzhou; his brother Yueju killed him, and Yifu\'s son Bishi killed Yueju (534–537). Ends c. 541, when the Rouran broke '
                        'Bishi and the Gaoche dispersed (D4 b: the exile of 516–520 is not counted as a gap). ') +
                       'Nominal submission to Northern Wei and to the Hephthalites left their own succession (I1). Evidence tier A (I4 v1.24): first contemporary '
                       'record 487.')
GC_SP[0]['note_zh'] = ('自阿伏至罗西走自立起（487年；《资治通鉴》卷一百三十六、《魏书》卷一百三）：高车副伏罗部首领，役属柔然，豆仑犯魏之际率十余万落西走至前部西北，'
                       '自立为王（“候娄匐勒”，犹言大天子），以从弟穷奇为“候倍”居南，屡败豆仑追兵（I3）。490年遣使于魏，杀高昌阚氏王，立张孟明（约488—496年）。'
                       '穷奇为嚈哒所杀；阿伏至罗为国人所杀，宗人跋利延立岁余，国人复迎穷奇之子弥俄突于嚈哒而立之。弥俄突杀柔然可汗伏图（508年），516年为柔然丑奴所擒杀，'
                       '“其部众悉入嚈哒”。' +
                       ('第一段至此而止（D4 a：中断约四年）。' if G2SP else
                        '其后嚈哒放还其弟伊匐（约520年），522年魏拜为高车王，破柔然婆罗门使奔凉州；其弟越居杀伊匐自立，伊匐子比适又杀越居（534—537年）。约541年柔然破比适，'
                        '高车离散而止（D4 b：516—520年流亡不计为中断）。') +
                       '名义上臣属北魏及嚈哒，继承自主（I1）。证据等级A（I4 v1.24）：最早同时代记载为487年。')
if G2SP:
    GC_SP[1]['note_en'] = ('After a gap (516–520: Mi\'etu\'s death at the hands of the Rouran khagan Chounu; the Gaoche people held by the Hephthalites), '
                           'the Hephthalites let Mi\'etu\'s brother Yifu return "after several years" (c. 520). Same house and title restored within 25 years '
                           '(§3.3). He drove the Rouran khagan Poluomen to Liangzhou (520–521) and was confirmed as Zhenxi General, Duke of Xihai and King of '
                           'Gaoche by Wei (fourth month of 522). His brother Yueju killed him after a defeat; Yifu\'s son Bishi killed Yueju (534–537). Ends '
                           'c. 541 (Xinghe era, 539–542), when the Rouran broke Bishi; Yueju\'s son Qubin fled to Eastern Wei, which named him King of Gaoche '
                           '(nominal end).')
    GC_SP[1]['note_zh'] = ('经中断（516—520年：弥俄突为柔然丑奴所杀，部众入嚈哒）后，嚈哒“经数年”放还弥俄突之弟伊匐（约520年）。同一王族与称号于25年内恢复（§3.3）。'
                           '伊匐破柔然婆罗门，使奔凉州（520—521年），522年四月魏拜为镇西将军、西海郡公、高车王。其弟越居于败后杀之自立；伊匐子比适又杀越居（534—537年）。'
                           '约541年（兴和中，539—542年）柔然破比适而止；越居子去宾奔东魏，受封高车王（名义上之终结）。')
GC_PH = [P(487, 516, 'Afuzhiluo to Mi\'etu', '自阿伏至罗至弥俄突',
           'From Afuzhiluo\'s secession (487): the Gaoche kingdom north-west of Gaochang, its wars with the Rouran and its kings set up and dethroned, until Mi\'etu\'s death (516).',
           '自阿伏至罗西走自立（487年）起：高昌西北之高车王国，与柔然交战，诸王废立，至弥俄突死（516年）。')]
GC_PH.append(P(520 if G2SP else 516, 541, 'Restoration under Yifu', '伊匐复国时期',
               ('After the gap: from Yifu\'s return (c. 520)' if G2SP else 'From Mi\'etu\'s death and the exile under the Hephthalites (516)') +
               ': a victory over the Rouran, kings murdered by their brothers, until the dispersal (c. 541).',
               ('经中断后：自伊匐复国（约520年）起' if G2SP else '自弥俄突死及部众流亡嚈哒（516年）起') + '：一度大破柔然，兄弟相弑，至离散（约541年）。'))
GC = newp('gaoche', fields={'name_en': 'Gaoche', 'name_zh': '高车', 'present_day_codes': 'CHN;MNG', 'founder_en': 'Afuzhiluo', 'founder_zh': '阿伏至罗', 'evidence_tier': 'A'},
          spans=GC_SP, phases=GC_PH, src='enwiki;' + WS103, reason='S86 C078 (S105 D4 ' + SW['D4'] + ')')
d.add_name(GC, 'alternative', 'Fufuluo', '副伏罗', source='enwiki', note_en='After the ruling tribe', note_zh='以统治部落称之')
d.add_name(GC, 'historiographic', 'Kingdom of Afuzhiluo', '阿伏至罗国', source='enwiki')
GC_R = [(487, 516), (520, 541)] if G2SP else [(487, 541)]
for gs, ge in GC_R:
    pr = 'true' if gs == 487 else 'false'
    attr(GC, 'capital', 'place.itinerant', 'seat', gs, ge, src='enwiki;' + WS103, nen='Two hordes, Afuzhiluo in the north and Qiongqi in the south, in Dzungaria', nzh='两部分立，阿伏至罗居北、穷奇居南，在准噶尔一带', primary=pr)
    attr(GC, 'government_type', 'gov.confed.tribal', '', gs, ge, src='enwiki;' + WS103, nen='A king of the Fufuluo over twelve Gaoche clans', nzh='副伏罗氏之王统领高车十二姓', primary=pr)
    attr(GC, 'ethnic_group', 'eth.tiele', 'ruling', gs, ge, src='enwiki', primary=pr)
    attr(GC, 'language', 'lang.old_turkic', 'official', gs, ge, cert='disputed', src='enwiki', nen='An early Turkic language ("like that of the Xiongnu", Wei shu); Old Turkic is the nearest coded stage', nzh='早期突厥语（《魏书》称与匈奴语同）；古突厥语为最接近之有代码阶段', primary=pr)
    attr(GC, 'religion', 'rel.tengrism', 'official', gs, ge, cert='probable', src='enwiki', primary=pr)
add(GC, 'Afuzhiluo', '阿伏至罗', s=487, ep='unknown', alt_en='Houloufule', alt_zh='候娄匐勒', src='enwiki;' + WS103 + ';' + ZZ,
    nen='Took the title Houloufule, "great son of heaven"; led the Gaoche west and made himself king (487); killed by his people. His kinsman Baliyan (跋利延) then reigned about a year', nzh='487年率高车西走自立为王；为国人所杀。其后宗人跋利延立岁余')
add(GC, 'Mi\'etu', '弥俄突', e=516, sp='unknown', src='enwiki;' + WS103 + ';' + ZZ, nen='Son of Qiongqi, brought back from the Hephthalites; killed the khagan Futu (508); killed by Chounu (516)', nzh='穷奇之子，自嚈哒迎立；508年杀可汗伏图；516年为丑奴所杀')
add(GC, 'Yifu', '伊匐', s=520, sp='circa', ep='unknown', src='enwiki;' + WS103 + ';' + ZZ, nen='Brother of Mi\'etu; restored by leave of the Hephthalites; King of Gaoche by Wei investiture (522)', nzh='弥俄突之弟；嚈哒放还复国；522年受魏封为高车王')
add(GC, 'Yueju', '越居', e=535, sp='unknown', ep='circa', src='enwiki;' + WS103, nen='Killed his brother Yifu; killed by Bishi after a defeat by the Rouran (534–537)', nzh='杀兄伊匐自立；为柔然所破后为比适所杀（534—537年）')
add(GC, 'Bishi', '比适', s=535, e=541, sp='circa', ep='circa', src='enwiki;' + WS103, nen='Son of Yifu; broken by the Rouran in the Xinghe era (539–542)', nzh='伊匐之子；兴和中为柔然所破')
d.add_relation(GC, ROURAN, 'split_from', start=487, source=WS103, note_en='The Fufuluo Gaoche broke away from the Rouran', note_zh='副伏罗高车叛离柔然')
d.add_relation(GC, NWEI, 'vassal_of', start=490, end=534, certainty='disputed', source=WS103, note_en='Nominal: tribute from 490; Yifu titled King of Gaoche (522)', note_zh='名义上：490年起朝贡；522年伊匐受封高车王')
d.add_relation(GAOCHANG, GC, 'vassal_of', start=508, end=516, certainty='probable', source=WS101 + ';' + WS103, note_en='Nominal: Qu Jia "submitted to the Gaoche" after the khagan Futu was killed', note_zh='名义上：伏图被杀后麴嘉“又臣高车”')

# ================================================================== 8. Tamna (D1)
TA = SW['D1'] == 'a'
TE = 1105 if TA else 938
TM_PH = [P(476, 662, 'Tributary of Baekje', '附百济时期',
           'Long phase: the records give no datable turning point for Tamna itself before 662. From the first record (476): envoys honoured with Baekje court ranks, King Dongseong\'s expedition (498) and its rulers styled jwapyeong, until the submission to Silla (662).',
           '长阶段：662年以前史无耽罗本身可确定年代之转折点。自首见记载（476年）起：使者受百济官阶，东城王亲征（498年），其主称佐平，至降附新罗（662年）。'),
         P(662, 938, 'Envoys to Tang and Japan; Silla\'s dependent', '遣使唐日及附新罗时期',
           'Long phase: no datable turning point in the records between 693 and 938. From the submission to Silla (662): envoys to Tang and to Japan (661–693), then tribute to Silla, until the crown prince\'s visit to Goryeo (938).',
           '长阶段：693至938年间史无可确定年代之转折点。自降附新罗（662年）起：遣使唐朝与日本（661—693年），继而朝贡新罗，至太子朝高丽（938年）。')]
if TA:
    TM_PH.append(P(938, 1011, 'Seongju under Goryeo', '高丽时期之星主',
                   'From the crown prince\'s visit to Goryeo (938): the Seongju and Wangja with Goryeo titles and tribute, until the request for a prefectural seal (1011).',
                   '自太子朝高丽（938年）起：星主、王子受高丽爵号并朝贡，至乞州郡朱记（1011年）。'))
    TM_PH.append(P(1011, 1105, 'From the prefectural seal', '自赐朱记起',
                   'From the request for a seal "as a prefecture" (1011): rulers with Goryeo military ranks, succession reported through a Goryeo commissioner (1079, 1090), until the creation of the Tamna commandery (1105).',
                   '自乞依州郡例赐朱记（1011年）起：其主受高丽武职，继承经高丽勾当使申报（1079年、1090年），至置耽罗郡（1105年）。'))
TM = newp('tamna', fields={'name_en': 'Tamna', 'name_zh': '耽罗', 'present_day_codes': 'KOR', 'evidence_tier': 'A', 'enwiki': 'Tamna'},
    spans=[{'start': '476', 'end': str(TE), 'certainty': 'disputed', 'source': 'enwiki;' + GRS + ';' + SG + ';' + THY,
            'note_en': 'From the first record of the kingdom: Baekje gave its envoys the rank of eunsol (second year of King Munju, 476; Goryeosa ch. 57). '
                       'An island kingdom on Jeju (about 1,850 km²) with its own rulers, which paid tribute to its mainland neighbours: King Dongseong of '
                       'Baekje marched to Mujin when it failed to pay (498) and it apologised; its rulers took the Baekje rank jwapyeong; in 661 its king '
                       'Yuri Dora sent envoys to Tang (Tang huiyao ch. 100: five tribes, 8,000 households, "no writing") and from 661 to 693 to Japan; in '
                       '662 its ruler, the jwapyeong Todongeumryul, submitted to Silla and Tamna "became a dependent state" (Samguk sagi ch. 6). Tribute and '
                       'titles were nominal suzerainty (I1); the envoys of the 7th century show its own external action (I5 V3). ' +
                       ('In 938 its crown prince Go Malro visited Wang Geon and received the titles Seongju and Wangja; Tamna asked for an official seal "as '
                        'a prefecture" (1011), its rulers held Goryeo military ranks, and a Goryeo commissioner (gudangsa) is recorded from 1079. Ends 1105, '
                        'when Goryeo made it the Tamna commandery (耽罗郡; county from the 1150s; Goryeosa ch. 57) (D1 a). Nominally continued until 1404: '
                        'the Seongju and Wangja titles survived under Goryeo, the Mongol administration (1273–1294) and Joseon until Go Bongnye gave them up. '
                        if TA else
                        'Ends 938, when its crown prince Go Malro visited Wang Geon and accepted the titles Seongju and Wangja: afterwards Tamna had no external '
                        'action of its own (I5 V3), its rulers took Goryeo ranks and asked for a prefectural seal (1011) (D1 b). Nominally continued until 1105 '
                        '(the Tamna commandery) and, in the Seongju title, until 1404. ') +
                       'Traditional (nominal) start: the three founders Go, Yang and Bu (legend; the Go genealogy\'s kings before the 5th century are not '
                       'entered). Cliopatria dates Tamna 263–1278 (from the Sanguozhi\'s Juho, whose identity with Tamna is disputed). Evidence tier A '
                       '(I4 v1.24): first contemporary record 476 (Baekje records used by the Samguk sagi and the Goryeosa; Tang and Japanese records from 661).',
            'note_zh': '自首见记载起：百济文周王二年（476年）拜耽罗国使者恩率（《高丽史》卷五十七）。济州岛上之岛国（约1,850平方公里），自有君长，朝贡于半岛诸国：'
                       '498年因其不修贡赋，百济东城王亲征至武珍州，耽罗遣使乞罪；其主受百济佐平官号；661年其王儒李都罗遣使入唐（《唐会要》卷一百：分作五部落，'
                       '户八千，“无文记”），661至693年屡遣使日本；662年其主佐平徒冬音律降新罗，“降为属国”（《三国史记》卷六）。朝贡与官号为名义宗主（I1）；'
                       '七世纪之遣使显示其自主对外行动（I5 V3）。' +
                       ('938年太子末老朝王建，受星主、王子爵；1011年乞依州郡例赐朱记，其主受高丽武职，1079年起见高丽勾当使。1105年高丽改为耽罗郡'
                        '（毅宗时为县；《高丽史》卷五十七）而止（D1 a）。名义上延续至1404年：星主、王子之号历高丽、元之统治（1273—1294年）及朝鲜，至高凤礼辞去。'
                        if TA else
                        '938年太子末老朝王建，受星主、王子爵而止：此后耽罗再无自主对外行动（I5 V3），其主受高丽武职，1011年乞州郡朱记（D1 b）。名义上延续至1105年'
                        '（置耽罗郡），星主之号延续至1404年。') +
                       '传统（名义）起始：高、良（梁）、夫三神人（传说；高氏世系中五世纪以前之王不录）。Cliopatria定耽罗为263—1278年（据《三国志》之州胡，'
                       '其与耽罗是否为一有争议）。证据等级A（I4 v1.24）：最早同时代记载为476年（《三国史记》《高丽史》所据百济记录；661年起有唐、日记录）。'}],
    phases=TM_PH, src='enwiki;' + GRS, reason='S86 C106 (S105 D1 ' + SW['D1'] + ')')
d.add_name(TM, 'alternative', 'Tammora', '耽牟罗', source='enwiki', note_en='The name in the Samguk sagi\'s note and the Sui shu', note_zh='《三国史记》注及《隋书》所称')
d.add_name(TM, 'alternative', 'Tangna', '儋罗', source=XTS, note_en='The name in the Xin Tangshu', note_zh='《新唐书》所称')
d.add_name(TM, 'alternative', 'Tangna', '乇罗', source=GRS, note_en='The name in the Goryeosa (乇罗, also read Takna)', note_zh='《高丽史》所称')
attr(TM, 'capital', 'place.jeju', 'seat', 476, TE, cert='probable', src='enwiki')
attr(TM, 'government_type', 'gov.mon', '', 476, TE, src='enwiki;' + THY, nen='A king (later the Seongju of the Go house) with the Wangja and Dosang of two other clans; five tribal districts in 661',
     nzh='君长（后为高氏星主），另有梁（文）氏王子与夫氏徒上；661年分作五部落')
attr(TM, 'ethnic_group', 'eth.tamna', 'ruling', 476, TE, src='enwiki')
attr(TM, 'language', 'lang.tamna', 'official', 476, TE, cert='disputed', src='enwiki', nen='Spoken language of the island, unwritten in 661 ("no writing", Tang huiyao); Korean replaced it later', nzh='岛上口语，661年尚无文字（《唐会要》“无文记”）；后为朝鲜语所替代')
attr(TM, 'religion', 'rel.korean_shamanism', 'official', 476, TE, cert='probable', src='enwiki;' + THY, nen='"They serve only spirits" (Tang huiyao); the shamanism of Jeju', nzh='“唯事鬼神”（《唐会要》）；济州巫俗')
for en, zh, s, e, sp, ep, title, nen, nzh, src in [
        ('Yuri Dora', '儒李都罗', 661, '', 'floruit', 'unknown', 'title.king_wang', 'Sent envoys to Tang in the eighth month of 661', '661年八月遣使入唐', 'enwiki;' + THY + ';' + XTS),
        ('Todongeumryul', '徒冬音律', 662, '', 'floruit', 'unknown', 'title.lord_zhu', 'Ruler of Tamna with the Baekje rank jwapyeong; submitted to Silla (662); perhaps the same person as Yuri Dora', '耽罗国主，带百济佐平官号；662年降新罗；或与儒李都罗为同一人', SG + ';' + GRS)]:
    add(TM, en, zh, s=s, e=e, sp=sp, ep=ep, title=title, nen=nen, nzh=nzh, src=src)
if TA:
    for en, zh, s, nen, nzh in [
            ('Go Malro', '高末老', 938, 'Crown prince who visited Goryeo (938) and received the titles Seongju and Wangja for his house', '938年以太子朝高丽，受星主、王子爵'),
            ('Jumul', '周物', 1024, 'Chief of Tamna, made Unhwi General with his son Go Mol (1024)', '1024年与其子高没并为云麾大将军'),
            ('Gari', '加利', 1043, 'Seongju and Yugyeok General; asked Goryeo to name a new Wangja (1043)', '星主、游击将军；1043年奏请立新王子'),
            ('Go Il', '高逸', 1062, 'Seongju; brought tribute (1062)', '星主；1062年来献方物'),
            ('Duryang', '豆良', 1063, 'New Seongju, made Myeongwi General (1063)', '1063年新星主，授明威将军'),
            ('Gayaing', '加也仍', 1068, 'Seongju and Yugyeok General (1068)', '星主、游击将军（1068年）'),
            ('Go Bongnyeong', '高福令', 1090, 'Succeeded his brother Garyang-ing as Seongju (1090), reported by the Goryeo commissioner', '1090年继其兄加良仍为星主，由勾当使申报'),
            ('Uiin', '懿仁', 1092, 'Seongju, made Jeongwon General (1092)', '星主，加定远将军（1092年）'),
            ('Gudae', '具代', 1101, 'New Seongju, made Yugyeok General (1101)', '新星主，授游击将军（1101年）')]:
        add(TM, en, zh, s=s, sp='floruit', ep='unknown', title='title.seongju', nen=nen, nzh=nzh, src=GRS)
d.add_relation(TM, BAEKJE, 'vassal_of', start=476, end=660, certainty='probable', source=GRS + ';' + SG, note_en='Nominal: tribute; envoys and rulers with Baekje ranks', note_zh='名义上：朝贡；使者与君长受百济官阶')
d.add_relation(TM, SILLA, 'vassal_of', start=662, end=935, certainty='probable', source=SG, note_en='Nominal: "became a dependent state" (662); tribute (801)', note_zh='名义上：“降为属国”（662年）；朝贡（801年）')
if TA:
    d.add_relation(TM, GORYEO, 'vassal_of', start=938, end=1105, source=GRS, note_en='Seongju and Wangja titles, Goryeo ranks and tribute; a Goryeo commissioner from 1079', note_zh='星主、王子爵，高丽武职与朝贡；1079年起见高丽勾当使')
d.set_crosswalk(TM, 'Tamna', relation='same', wikidata='Q28057', note_en='Cliopatria 263–1278; ours 476–' + str(TE) + ' (first record; Goryeo commandery or titles)',
                note_zh='Cliopatria为263—1278年；本库为476—' + str(TE) + '年（首见记载；高丽置郡或受爵）', source='cliopatria')

# ================================================================== 9. exclusions (standards §2a)
if SW['D2'] == 'b':
    X(name_en='Yuwen', name_zh='宇文部', start=302, end=344, outcome='non_polity', related_polity_id=FYAN, source='enwiki;' + ZZ,
      reason_en='A Xianbei tribal chiefdom whose chiefs were "eastern chiefs" of the Xianbei; destroyed by Former Yan (344) (S105 D2 b)',
      reason_zh='鲜卑部落酋邦，其首领世为鲜卑东部大人；344年为前燕所灭（S105 D2 b）')
if SW['D3'] == 'b':
    X(name_en='Dangchang', name_zh='宕昌', start=424, end=564, start_precision='circa', outcome='i1', related_polity_id=NWEI, source='enwiki;' + WS101 + ';' + ZS49,
      reason_en='Qiang chiefs titled kings by the Northern and Southern courts, as the Chouchi successors (X0043); "no laws and no corvée" (S105 D3 b)',
      reason_zh='受南北朝封王之羌族酋长，同仇池余部（X0043）；“国无法令，又无徭赋”（S105 D3 b）')
    X(name_en='Dengzhi', name_zh='邓至', start=430, end=554, start_precision='circa', outcome='i1', related_polity_id=NWEI, source='enwiki;' + ZS49,
      reason_en='Baishui Qiang chiefs titled kings by the courts; restored by Western Wei troops (554) (S105 D3 b)',
      reason_zh='受诸朝封王之白水羌酋长；554年西魏遣兵送还（S105 D3 b）')
X(name_en='Zhao (Duan Qin)', name_zh='赵（段勤）', start=352, end=352, outcome='i3', related_polity_id=FYAN, source='enwiki;zhwiki;' + ZZ,
  reason_en='Duan Qin, son of Duan Mobo, gathered some 10,000 Hu and Jie at Yimu and called himself Emperor of Zhao after Later Zhao fell (early 352); '
            'Murong Ba\'s army reached Yimu and he surrendered the city in the fourth month of 352 (Zizhi tongjian ch. 99): a few months, under the year '
            'that I3 requires (zhwiki\'s 359 is not supported by the annals)',
  reason_zh='段末波之子段勤聚胡、羯万余人保据绎幕，后赵亡后自称赵帝（352年初）；352年四月慕容霸军至绎幕，勤举城降（《资治通鉴》卷九十九）：仅数月，不足I3所需之一年'
            '（中文维基之359年不合史文）')
X(name_en='Gaochang under the Kan, Zhang and Ma', name_zh='阚氏、张氏、马氏高昌', start=460, end=501, outcome='i5_v1', related_polity_id=GAOCHANG,
  source='enwiki;' + WS101 + ';' + ZZ,
  reason_en='The Rouran made Kan Bozhou King of Gaochang (460) and the Gaoche king Afuzhiluo replaced the Kan with Zhang Mengming (c. 488): kings installed '
            'by the overlord (V1). Ma Ru, raised by the people after they killed Zhang (c. 496), held the throne by asking Wei to move the kingdom into '
            'its territory (497) and was killed for it (501); Gaochang is counted from Qu Jia (501, S15). Screening C077',
  reason_zh='柔然以阚伯周为高昌王（460年），高车王阿伏至罗杀阚氏而立张孟明（约488年）：宗主所立之王（V1）。国人杀张孟明而立马儒（约496年），儒求举国内徙于魏'
            '（497年），为国人所杀（501年）；高昌自麴嘉计（501年，S15）。筛选C077')
X(name_en='Usan', name_zh='于山国', start=512, end=512, outcome='i4' if SW['D5'] == 'a' else 'i1', related_polity_id=SILLA, source='enwiki;' + SG,
  reason_en=('No ruler, institution or contemporary record is known: the Samguk sagi (1145) mentions Usan (Ulleungdo) only at its submission to Silla\'s '
             'general Isabu (sixth month of 512), and the Goryeosa only for its envoys (930) and its abandonment (1022), so no evidence tier can be '
             'assigned (S105 D5 a; screened as i1 in S86, but tribute alone does not fail I1)' if SW['D5'] == 'a' else
             'Known only from its conquest by Silla in 512, after which it was a tributary island (S86 C105; S105 D5 b)'),
  reason_zh=('无君长、制度或同时代记载可考：《三国史记》（1145年）仅于其降新罗将异斯夫（512年六月）时及之，《高丽史》仅记其遣使（930年）与弃岛（1022年），'
             '无从定证据等级（S105 D5 a；S86筛选作i1，然朝贡本身不违I1）' if SW['D5'] == 'a' else
             '仅知其512年为新罗所服，此后为朝贡岛国（S86 C105；S105 D5 b）'))

# ================================================================== 10. events (§4a)
ev('Enfeoffment of Duan Wuwuchen', '段务勿尘受封辽西公', 'evt.independence', 303, 303, [(DU, 'party', 'start'), (WJIN, 'party')],
   'Wang Jun married a daughter to the Duan chief and had the Jin court grant him Liaoxi as Duke of Liaoxi.', '王浚以女妻段部首领务勿尘，表以辽西郡封之为辽西公。', src='enwiki;' + ZZ)
ev('Conquest of the Duan', '段部之亡', 'evt.invasion', 338, 338, [(DU, 'affected', 'end'), (LZHAO, 'party'), (FYAN, 'party')],
   'Later Zhao and Former Yan attacked the Duan together; Duan Liao abandoned Lingzhi and fled to the Miyun mountains, then went over to Former Yan.',
   '后赵、前燕夹攻段部；段辽弃令支奔密云山，旋降前燕。', src='enwiki;' + ZZ)
ev('Duan Kan\'s proclamation at Guanggu', '段龛据广固称齐王', 'evt.independence', 350, 350, [(DQ, 'party', 'start'), (LZHAO, 'affected')],
   'In the collapse of Later Zhao, Duan Kan led the Duan Xianbei south and took Guanggu, calling himself King of Qi.', '后赵崩溃之际，段龛率段部鲜卑南下，东据广固，自称齐王。', src='enwiki;' + ZZ)
ev('Siege of Guanggu', '广固之围', 'evt.siege', 356, 356, [(DQ, 'affected', 'end'), (FYAN, 'party')],
   'Murong Ke defeated Duan Kan on the Zi river and starved Guanggu into surrender (22 December 356).', '慕容恪破段龛于淄水，围广固，城中人相食，龛面缚出降（356年12月22日）。', src='enwiki;' + ZZ)
if YW:
    ev('Yuwen siege of Jicheng', '宇文部围棘城', 'evt.siege', 302, 302, [(YW, 'party', 'start')],
       'The Yuwen chanyu Mogui sent his brother against Murong Hui and besieged Jicheng with a great army; Murong Hui routed them.',
       '宇文单于莫圭遣弟屈云攻慕容廆，以大军围棘城；廆出击大破之。', src=ZZ)
    d.link_event('E00222', YW, 'affected', 'end', source='enwiki;' + ZZ)
ev('Zhai Liao\'s proclamation', '翟辽称魏天王', 'evt.independence', 388, 388, [(ZW, 'party', 'start'), (LYAN, 'affected')],
   'After Murong Chui beheaded his envoy, Zhai Liao called himself Heavenly King of Wei, proclaimed the era Jianguang and set up officials.',
   '慕容垂斩其使者，翟辽乃自称魏天王，改元建光，置百官。', src='enwiki;' + ZZ)
d.link_event('E00265', ZW, 'affected', 'end', source='enwiki;' + ZZ)
ev('Mutiny at Wuchengshuikou', '五城水口兵变', 'evt.coup', 405, 405, [(QS, 'party', 'start'), (EJIN, 'affected')],
   'Soldiers of Yi province marching against Huan Zhen forced Qiao Zong to lead them, killed the governor Mao Qu and made Qiao Prince of Chengdu.',
   '讨桓振之益州兵逼谯纵为主，杀刺史毛璩，推纵为成都王。', src='enwiki;' + ZZ)
ev('Zhu Lingshi\'s conquest of Shu', '朱龄石平蜀', 'evt.invasion', 413, 413, [(QS, 'affected', 'end'), (EJIN, 'party')],
   'Zhu Lingshi came up the Min river, beat the Shu army at Pingmo and took Chengdu; Qiao Zong hanged himself.', '朱龄石自外水进军，破蜀军于平模，取成都，谯纵自缢。', src='enwiki;' + ZZ)
if DC:
    d.link_event('E00309', DC, 'affected', 'phase', note_en='Dangchang turned on the Wei successor states', note_zh='宕昌转而侵扰西魏', source=ZS49)
    ev('Northern Zhou conquest of Dangchang', '北周灭宕昌', 'evt.annexation', 564, 564, [(DC, 'affected', 'end'), (NZHOU, 'party')],
       'After Liang Miding raided Taozhou with the Tuyuhun, Emperor Wu sent Tian Hong to destroy Dangchang and made it Dangzhou.', '梁弥定引吐谷浑寇洮州，北周武帝遣田弘讨灭宕昌，以其地为宕州。', src='enwiki;' + ZS49)
    ev('Tuyuhun attack on Dengzhi', '吐谷浑攻邓至', 'evt.invasion', 554, 554, [(DZ, 'affected', 'end'), (TUYUHUN, 'party'), (WWEI, 'party')],
       'The Tuyuhun drove out Xiang Yanheng, who fled to Western Wei; Yuwen Tai sent troops to escort him back, and the kingdom then disappears from the records.',
       '吐谷浑攻邓至，像檐桁失国奔西魏，宇文泰遣兵送还；此后邓至不复见于史。', src='enwiki;' + ZS49)
d.link_event('E00304', GC, 'party', 'start', source='enwiki;' + WS103)
ev('Death of Mi\'etu', '弥俄突之死', 'evt.battle', 516, 516, [(GC, 'affected', 'end' if G2SP else 'phase'), (ROURAN, 'party')],
   'The Rouran khagan Chounu routed the Gaoche, captured King Mi\'etu and dragged him to death; his people went over to the Hephthalites.',
   '柔然丑奴大破高车，擒弥俄突，系足于驽马顿曳杀之；其部众悉入嚈哒。', src='enwiki;' + WS103 + ';' + ZZ)
if G2SP:
    ev('Restoration of Yifu', '伊匐复国', 'evt.restoration', 520, 520, [(GC, 'party', 'start'), (HEPH, 'party')],
       'The Hephthalites let Mi\'etu\'s brother Yifu lead the Gaoche home; he defeated the Rouran khagan Poluomen.', '嚈哒放还弥俄突之弟伊匐率余众还国；伊匐大破柔然婆罗门。',
       src='enwiki;' + WS103 + ';' + ZZ, start_precision='circa')
ev('Rouran destruction of the Gaoche', '柔然破高车', 'evt.invasion', 541, 541, [(GC, 'affected', 'end'), (ROURAN, 'party')],
   'The Rouran broke King Bishi in the Xinghe era; the Gaoche dispersed and Qubin fled to Eastern Wei.', '兴和中柔然破高车王比适，高车离散，去宾奔东魏。',
   src='enwiki;' + WS103, start_precision='circa')
ev('Baekje ranks for the Tamna envoys', '百济授耽罗使者恩率', 'evt.treaty', 476, 476, [(TM, 'party', 'start'), (BAEKJE, 'party')],
   'In the second year of King Munju, Tamna sent tribute and Baekje gave its envoys the rank of eunsol.', '百济文周王二年，耽罗献方物，拜其使者为恩率。', src='enwiki;' + GRS)
ev('Dongseong\'s expedition against Tamna', '东城王亲征耽罗', 'evt.war', 498, 498, [(TM, 'affected'), (BAEKJE, 'party')],
   'King Dongseong marched to Mujin because Tamna had not paid its tribute; Tamna sent envoys to apologise and he turned back.', '东城王以耽罗不修贡赋，亲征至武珍州；耽罗遣使乞罪，乃止。', src=SG)
ev('Tamna\'s submission to Silla', '耽罗降附新罗', 'evt.treaty', 662, 662, [(TM, 'party', 'phase'), (SILLA, 'party')],
   'After the fall of Baekje, the Tamna ruler Todongeumryul submitted to King Munmu, and Tamna became a dependent state of Silla.', '百济既灭，耽罗国主佐平徒冬音律降于文武王，耽罗降为新罗属国。', src='enwiki;' + SG)
if TA:
    ev('Tamna\'s request for a prefectural seal', '耽罗乞赐朱记', 'evt.treaty', 1011, 1011, [(TM, 'party', 'phase'), (GORYEO, 'party')],
       'Tamna asked King Hyeonjong to grant it an official seal "as for a prefecture", and he agreed.', '耽罗乞依州郡例赐朱记，显宗许之。', src=GRS)
ev('Go Malro\'s visit to Goryeo', '高末老朝高丽', 'evt.treaty', 938, 938, [(TM, 'party', 'phase' if TA else 'end'), (GORYEO, 'party')],
   'The Tamna crown prince Go Malro came to Wang Geon\'s court and received the titles Seongju and Wangja.', '耽罗国太子末老来朝，太祖赐以星主、王子爵。', src='enwiki;' + GRS)
if TA:
    ev('Creation of the Tamna commandery', '置耽罗郡', 'evt.annexation', 1105, 1105, [(TM, 'affected', 'end'), (GORYEO, 'party')],
       'King Sukjong of Goryeo turned Tamna into a commandery under appointed officials; the Seongju title remained as an honour.', '高丽肃宗改乇罗为耽罗郡，置官治之；星主之号存为荣衔。', src='enwiki;' + GRS)

# ================================================================== 11. measures (§7b): one row per phase
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'
M(ids(DU)[0], 60, 325, 'estimate', 'enwiki', 'disputed', 0.35, 325, 'estimate', 'enwiki', 'disputed',
  'Estimate: Liaoxi and Yuyang to the Liao river at its height (about 60 thousand km²). Population estimate: over 30,000 households of Duan and their Chinese subjects in Liaoxi, Beiping and Yuyang. ' + DENS_N,
  '估计：极盛时辽西、渔阳至辽水（约6万平方公里）。人口估计：段部三万余家及辽西、北平、渔阳之汉人。' + DENS_Z)
M(ids(DQ)[0], 50, 353, 'estimate', 'enwiki', 'disputed', 0.5, 353, 'estimate', 'enwiki', 'disputed',
  'Estimate: Qing province, central and eastern Shandong (about 50 thousand km²). Population estimate: the Jin census of 280 registered about 53,000 households in Qing province, with Xianbei and Jie settlers after the wars. ' + DENS_N,
  '估计：青州，山东中部与东部（约5万平方公里）。人口估计：280年晋青州著籍约五万三千户，战后加鲜卑、羯人。' + DENS_Z)
if YW:
    M(ids(YW)[0], 130, 330, 'estimate', 'enwiki', 'disputed', 0.15, 330, 'estimate', 'enwiki', 'disputed',
      'Estimate: the steppe west of the Liao from the Zimeng river towards the Gobi (about 130 thousand km²; Murong Huang "opened over a thousand li" by its conquest). Population estimate: over 5,000 tents were moved to Changli in 344, with the subject Kumo Xi and Khitan. ' + DENS_N,
      '估计：辽水以西自紫蒙川至漠南之草原（约13万平方公里；慕容皝灭之“辟地千余里”）。人口估计：344年徙其部众五千余落于昌黎，另有所统库莫奚、契丹。' + DENS_Z)
M(ids(ZW)[0], 40, 390, 'estimate', 'enwiki', 'disputed', 0.5, 390, 'estimate', 'enwiki', 'disputed',
  'Estimate: north-eastern Henan and south-western Shandong around Huatai and Yingyang (about 40 thousand km²). ' + DENS_N,
  '估计：滑台、荥阳一带之豫东北与鲁西南（约4万平方公里）。' + DENS_Z)
M(ids(QS)[0], 200, 410, 'estimate', 'enwiki', 'disputed', 1, 410, 'estimate', 'enwiki', 'disputed',
  'Estimate: the Sichuan basin and Ba (Yi province and Badong, about 200 thousand km²). Population estimate: the Jin census of 280 registered about 150,000 households in Yi province, reduced by the wars of the 4th century; any credible value is under 3 M (D).',
  '估计：四川盆地与巴地（益州及巴东，约20万平方公里）。人口估计：280年晋益州著籍约十五万户，四世纪战乱后减少；一切可信数值均低于300万（D）。')
if DC:
    for sid, y in zip(ids(DC), (480, 540)):
        M(sid, 55, y, 'estimate', 'enwiki', 'disputed', 0.1, y, 'estimate', 'enwiki', 'disputed',
          'Estimate: the upper Bailong valley and the mountains around Dangchang (about 55 thousand km²; the Wei shu\'s 1,000 by 800 li, about 440 by 350 km, would give up to 150, so the grade is uncertain). Population estimate: "over 20,000 tents" (Wei shu). ' + DENS_N,
          '估计：白龙江上游及宕昌周围山地（约5.5万平方公里；《魏书》“东西千里，南北八百里”约合440×350公里，可达15万，故等级不确定）。人口估计：“人二万余落”（《魏书》）。' + DENS_Z)
    M(ids(DZ)[0], 20, 500, 'estimate', 'enwiki', 'disputed', 0.05, 500, 'estimate', 'enwiki', 'disputed',
      'Estimate: the upper Baishui valley in northern Sichuan (about 20 thousand km²). ' + DENS_N, '估计：川北白水上游（约2万平方公里）。' + DENS_Z)
for sid, (a, y, p) in zip(ids(GC), [(400, 495, 0.5), (280, 522, 0.3)]):
    M(sid, a, y, 'estimate', 'enwiki', 'disputed', p, y, 'estimate', 'enwiki', 'disputed',
      f'Estimate: the Dzungarian steppe north-west of Gaochang (about {a} thousand km²; no boundaries recorded). Population estimate: "over 100,000 tents" led west in 487 (Wei shu), fewer after 516. ' + DENS_N,
      f'估计：高昌西北之准噶尔草原（约{a}千平方公里；疆界无载）。人口估计：487年率“十余万落”西走（《魏书》），516年后减少。' + DENS_Z)
for sid, (y, p) in zip(ids(TM), [(600, 0.04), (700, 0.04), (1000, 0.05), (1050, 0.05)]):
    M(sid, 1.85, y, 'gis', 'enwiki', 'certain', p, y, 'estimate', THY, 'disputed',
      'Area: Jeju Island (1,849 km²) with its islets. Population estimate: 8,000 households in 661 (Tang huiyao), about 40,000 people. ' + DENS_N,
      '面积：济州岛（1,849平方公里）及附属小岛。人口估计：661年户八千（《唐会要》），约四万人。' + DENS_Z)

# ================================================================== 12. ratings (rubric v2.1, prompt rating-v1)
LE, LZ_ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda en='ordinary for its region.', zh='本地区一般水平。': G('C', LE + en, LZ_ + zh)
TECH_T = G('C', LE + 'the standard technology of the time.', LZ_ + '当时通行之技术。')
STEPPE_E = C_LE('herding of the eastern steppe.', '东部草原畜牧。')
NOSCRIPT = G('D', 'No script of its own; nothing written or built is recorded.', '无自身文字；无著述或营建见于记载。')
RAT = {}
RAT[DU] = [dict(econ=STEPPE_E, mil=G('B', 'The strongest eastern Xianbei; its 40,000–50,000 horsemen beat Shi Le for Wang Jun.', '东部鲜卑最强；四五万骑为王浚屡败石勒。'),
                cult=C_LE(), tech=TECH_T, gov=G('C', 'Jin dukes over tribes, split by succession wars.', '受晋封公之部落首领，继承之争致分裂。'), soc=C_LE())]
RAT[DQ] = [dict(econ=C_LE('the farms and salt of Qing province.', '青州之农田与鱼盐。'), mil=G('C', 'Held Shandong six years; routed on the Zi river.', '据山东六年；淄水大败。'),
                cult=C_LE(), tech=TECH_T, gov=G('C', 'A king, then a Jin duke, with his own governors.', '先王后公，自署刺史。'), soc=G('D', 'Starvation and cannibalism in besieged Guanggu.', '广固被围，城中人相食。'))]
if YW:
    RAT[YW] = [dict(econ=STEPPE_E, mil=G('C', 'Long wars with the Murong; routed before Jicheng (319).', '与慕容部长期交战；319年败于棘城。'), cult=C_LE(), tech=TECH_T,
                    gov=G('C', 'Chanyus with a chancellor ruling Kumo Xi and Khitan.', '单于置相，统库莫奚、契丹。'), soc=C_LE())]
RAT[ZW] = [dict(econ=C_LE(), mil=G('C', 'Took Yingyang; repelled from Luoyang and beaten by Liu Laozhi.', '取荥阳；攻洛阳不克，为刘牢之所败。'), cult=C_LE(), tech=TECH_T,
                gov=G('C', 'A Heavenly King with era names and offices.', '天王，立年号，置百官。'), soc=C_LE())]
RAT[QS] = [dict(econ=C_LE('the farms of the Sichuan basin.', '四川盆地之农业。'), mil=G('C', 'Stopped Liu Jingxuan at Huanghu (408); took Badong.', '黄虎拒刘敬宣（408年）；取巴东。'), cult=C_LE(), tech=TECH_T,
                gov=G('C', 'A reluctant prince; his kinsmen ran state and army.', '被迫为王；族人掌国政与军事。'), soc=C_LE())]
if DC:
    RAT[DC] = [dict(econ=C_LE('yak, sheep and pig herding in the hills.', '山地牧牦牛、羊、猪。'), mil=G('C', 'Relieved Wudu against Yang Wendu; held off the Tuyuhun.', '救武都破杨文度；抵御吐谷浑。'),
                    cult=NOSCRIPT, tech=TECH_T, gov=G('D', '"No laws and no corvée"; tribes met only for war (Wei shu).', '“国无法令，又无徭赋”；唯征伐乃相屯聚（《魏书》）。'), soc=C_LE()),
               dict(econ=C_LE('yak, sheep and pig herding in the hills.', '山地牧牦牛、羊、猪。'), mil=G('C', 'Raided Western Wei and Zhou with the Tuyuhun until destroyed.', '与吐谷浑共寇西魏、北周，终至覆灭。'),
                    cult=NOSCRIPT, tech=TECH_T, gov=G('D', 'Kings murdered and set up by Western Wei.', '诸王被弑，由西魏所立。'), soc=C_LE())]
    RAT[DZ] = [dict(econ=C_LE('herding as in Dangchang.', '畜牧与宕昌同。'), mil=G('D', 'Lost the state to a Tuyuhun attack (554).', '554年为吐谷浑所攻而失国。'), cult=NOSCRIPT, tech=TECH_T,
                    gov=C_LE('eleven generations of kings of one house.', '一家十一世为王。'), soc=C_LE())]
RAT[GC] = [dict(econ=STEPPE_E, mil=G('B', 'Beat the Rouran repeatedly and killed the khagan Futu (508).', '屡败柔然，杀可汗伏图（508年）。'), cult=C_LE(), tech=TECH_T,
                gov=G('C', 'Kings of the Fufuluo; two hordes, frequent depositions.', '副伏罗氏为王；分两部，屡有废立。'), soc=C_LE()),
           dict(econ=STEPPE_E, mil=G('C', 'Routed the khagan Poluomen, then beaten until dispersed.', '败柔然婆罗门，后屡败至离散。'), cult=C_LE(), tech=TECH_T,
                gov=G('D', 'Kings killed by their brothers in turn.', '诸王兄弟相弑。'), soc=C_LE())]
TMR = [dict(econ=C_LE('island farming, fishing and trade with Baekje and Japan.', '海岛农渔，与百济、日本贸易。'), mil=G('D', 'Submitted at once when Baekje marched (498).', '百济亲征即遣使乞罪（498年）。'),
            cult=G('D', 'No writing of its own (Tang huiyao: "no written records").', '无自身文字（《唐会要》“无文记”）。'), tech=TECH_T,
            gov=G('C', 'A king and clan chiefs over five districts, ranked by Baekje.', '君长与诸氏首领统五部落，受百济官阶。'), soc=C_LE()),
       dict(econ=C_LE('island farming, fishing and tribute.', '海岛农渔与朝贡。'), mil=G('D', 'No recorded wars; submitted to Silla.', '无战事记载；降附新罗。'),
            cult=G('D', 'No writing of its own (Tang huiyao: "no written records").', '无自身文字（《唐会要》“无文记”）。'), tech=TECH_T,
            gov=G('C', 'Its own envoys to Tang and Japan (661–693).', '自遣使唐朝与日本（661—693年）。'), soc=C_LE())]
if TA:
    TMR.append(dict(econ=C_LE('tribute and trade with Goryeo.', '向高丽朝贡与贸易。'), mil=G('D', 'No army of note.', '无可称之军队。'), cult=C_LE(), tech=TECH_T,
                    gov=G('C', 'Seongju and Wangja ruling by inheritance under Goryeo titles.', '星主、王子世袭，受高丽爵号。'), soc=C_LE()))
    TMR.append(dict(econ=C_LE('tribute of oranges, pearls and horses to Goryeo.', '向高丽贡柑橘、珍珠、马匹。'), mil=G('D', 'No army of note.', '无可称之军队。'), cult=C_LE(), tech=TECH_T,
                    gov=G('C', 'Hereditary Seongju under Goryeo ranks and a Goryeo commissioner.', '世袭星主受高丽武职，并有高丽勾当使。'), soc=C_LE()))
RAT[TM] = TMR
for pid, rows in RAT.items():
    phs = ids(pid)
    assert len(phs) == len(rows), (pid, len(phs), len(rows))
    for sid, g in zip(phs, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-10', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')

d.save()
print('S105: switches', SW, 'new polities', NEW)
