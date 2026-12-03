"""S122 — S3-G01-G5e: East Asia gap-filling after 1500, part 5 and last: the Qing-period holders of territory without era names (1826–1873),
with the last G5 leftover (Tsogtu Khong Tayiji in Kokonor, X0182). PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S122-G01-G5e.md.
Template: changes/S121_G01_G5d.py.

Xuhui (2026-11-11): G5e finishes G5 in one go, with research kept proportionate (era annals and the standard English accounts where readable).
Rules applied (no new rule): the S114 D4 a I1 control rule (an untitled holder of a region counts from the year he kept his own army,
administration and revenue there and the court could no longer appoint, remove or overrule him, whatever titles he took), the S107 rule for
proclaimed states, I3 (about a year of held territory), I5 v1.12 (an alliance without a head is not a polity).

This script:
  1. Miaojiang (Zhang Xiumei) 1855–1872 — add (D1).
  2. Jinjipu (Ma Hualong) 1863–1871 — add (D2: nominal submissions under arms).
  3. Hezhou (Ma Zhan'ao) 1864–1872 — add (D2).
  4. Suzhou (Ma Wenlu) 1865–1873 — add (D2).
  5. Xining (Ma Wenyi, Ma Guiyuan) — recorded i1 or added (D3).
  6. Taiwan (Dai Chaochun) 1862–1864 — add.
  7. Xingyi (Zhang Lingxiang) 1862–1872 — add (D4).
  8. Kokonor (Tsogtu Khong Tayiji) 1634–1637 — add (D5; X0182 retired).
  9. Records: the khoja risings of 1826–1857, the Nian league, the Eighteen Battalions, Li Wenxue, Jiang Yingfang, Pan Mingjie, Yang Yuanbao.

Switches (recommendation first):
  D1 'a' Miaojiang added 1855–1872 (Zhang Xiumei, elected generalissimo, held the Qingshui river country) | 'b' recorded non_polity (a congeries
     of separate revolts, Jenks 1994).
  D2 'a' nominal submissions under arms do not break a span (Ma Hualong 1866–1869, Hezhou 1868–1871, Ma Wenlu 1869–1872: each kept his army and
     town and the court could not station its own officials; S114 D4 a) | 'b' each submission is a gap (two spans each).
  D3 'a' Xining recorded i1 (the court's amban, intendant and garrison stayed in the prefectural city; the Ma chiefs held its commissions) |
     'b' Xining (Ma Wenyi) added 1862–1872.
  D4 'a' Xingyi (Zhang Lingxiang) added 1862–1872 (a council government at Xincheng ruling eight county seats, then Jin Wanzhao to 1872) |
     'b' recorded i3 (towns taken and lost, no stable territory).
  D5 'a' Kokonor (Tsogtu Khong Tayiji) added 1634–1637 (X0182 retired) | 'b' X0182 stays deferred to the Stage 3 close.

Run from the repo root:  python changes/S122_G01_G5e.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S122_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(SW[k] in 'ab' for k in SW), SW
d = Data('.', session='S122')
W = 'enwiki;zhwiki'
ZW = 'zhwiki'
EA = 'reg.east_asia'
QING, NYUAN, KHOSHUT, PINGNAN = 'P00831', 'P00663', 'P00835', 'P01540'
E_DUNGAN, E_BLOODY_HILLS = 'E00704', 'E00651'
DATE = '2026-11-11'
QSG = {n: f'qingshigao{n}_ws' for n in (17, 20, 21, 22, 412, 420, 432)}

# ------------------------------------------------------------------ sources (ch. 20, 21, 420 exist from S121)
WS_NOTE = 'Read in the built-in browser on 2026-11-11 through the Wikisource API, sliced around keywords'
NEW_QSG = {17: ('Basic Annals 17 (Xuanzong 1)', 'Jahangir enters by the Uluk karun (tenth month of Daoguang 5, 1825); "Jahangir took Khotan" '
                '(seventh month of Daoguang 6, 1826); "Jahangir took the city of Kashgar; the councillor Qingxiang died", then Yengisar and '
                'Yarkand (eighth month of 1826); Changling "took Kashgar; Jahangir fled", Yengisar and Khotan retaken (fourth and fifth months of '
                'Daoguang 7, 1827); Jahangir captured (first month of Daoguang 8, 1828) and put to death (fifth month); "the Andijani bandits '
                'again entered Kashgar" (ninth month of Daoguang 10, 1830) and "the bandits of Kashgar and Yengisar are pacified" (twelfth month)'),
           22: ('Basic Annals 22 (Muzong 2)', 'Ma Zhan\'ao against Xining (1867); "the Hui of Hezhou, Didao and Xining submitted" (ninth month '
                'of Tongzhi 6, 1867); "Mutushan took Hezhou" (tenth month of Tongzhi 7, 1868); "Chenglu took Suzhou" (first month of Tongzhi 8, '
                '1869); "Ma Hualong rebelled again and took Lingzhou by surprise" (ninth month of Tongzhi 8, 1869); "Liu Jintang took Jinjipu; the '
                'rebel chief Ma Hualong was put to death" (second month of Tongzhi 10, 1871); the Gansu army took Hezhou (eleventh month of '
                'Tongzhi 10); the defeat at Taizisi and "the Xining Hui chief Ma Zhan\'ao ... begged to surrender" (first to fourth months of '
                'Tongzhi 11, 1872); "the Guizhou Miao bandits are pacified; Xi Baotian rewarded" (fifth month of 1872); "all Guizhou is settled" '
                '(eleventh month of 1872); "the Xining bandit chief Ma Guiyuan and others put to death" (third month of Tongzhi 12, 1873); "the '
                'army took Suzhou; the rebel Ma Wenlu put to death" (tenth month of Tongzhi 12, November 1873)'),
           412: ('Biographies 199 (Zuo Zongtang)', '"Of the Gansu Hui the most notable were, in the west, Ma Duosan, who held Xining; in the south, '
                 'Ma Zhan\'ao, who held the river country [of Hezhou]; in the north, Ma Hualong, who held Ningxia and Lingzhou. Hualong made Jinjipu '
                 'his old lair ... with more than five hundred forts around it ... and feigned loyalty to deceive Mutushan"; Ma Hualong\'s surrender '
                 'and execution (1871); "Duosan was already dead; Zhan\'ao ... accepted pacification; Hezhou was settled" (1872); "the Hui chief Ma '
                 'Wenlu had earlier accepted pacification, but ... again held the city in revolt" (1872); the Xining Hui made Ma Benyuan marshal '
                 '(1872); Suzhou besieged and Ma Wenlu, "at the end of his means, came out to surrender and was put to death" (1873)'),
           432: ('Biographies 219 (Chen Shi)', 'the siege of Taizisi and the death of Fu Xianzong; "Ma Zhan\'ao, at the end of his means, begged to '
                 'surrender and bound the chief Gouchiyazi to hand over; Hezhou was settled" (1872); "the rebel chiefs Ma Guiyuan and Ma Benyuan '
                 'held Bayan Rong"; they surrendered through Ma Zhan\'ao and were put to death (1873)')}
for n, (title, what) in NEW_QSG.items():
    d.add_source(QSG[n], f'Zhao Erxun et al., Qing shi gao (清史稿), ch. {n}, {title}, read on Chinese Wikisource',
                 f'https://zh.wikisource.org/wiki/清史稿/卷{n}', DATE, WS_NOTE + ': ' + what)

# ------------------------------------------------------------------ vocabulary
def place(pid, en, zh, men, mzh, nen, nzh, req, country='CHN', src=W):
    # coordinates left empty so that fetch_wikidata.py fills them (S116a lesson); '~' = coordinates only; titles checked for redirects (S120a)
    d.add_term('places', source=src, id=pid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=country, note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid, req)

# ------------------------------------------------------------------ helpers (as S120)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='CHN'):
    pid = d.add_polity(fields={'region_id': EA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W,
        acting='false'):
    if s == '' and not sp:
        sp = 'unknown'
    if e == '' and not ep:
        ep = 'unknown'
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src, is_acting=acting)
def attr(pid, att, val, role, s, e, primary='true', cert='', nen='', nzh='', src='enwiki', sp='', ep=''):
    d.add_attribute(pid, att, val, role, start=s, end=e, start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src)
def M(sid, a, ay, asrc, p, py, nen, nzh, psrc=None, acert='disputed', pcert='disputed', amethod='estimate', pmethod='estimate'):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=amethod, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pmethod, population_source=psrc or asrc,
                  population_certainty=pcert, note_en=nen.strip(), note_zh=nzh.strip(), source=asrc)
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
    assert len(phs) == len(grades), (pid, phs, len(grades))
    for sid, g in zip(phs, grades):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on=DATE, **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='new polity graded per phase under rubric v2.1 (standards v1.35 §9, V45)', source='enwiki')
TECH_QING = C_('The ordinary technology of Qing China in its time.', '其时清朝通行之技术。')
def qing_attrs(pid, s, e, src, rel_en, rel_zh, cert_rel='disputed', lang_extra=None):
    attr(pid, 'ethnic_group', 'eth.han', 'ruling', s, e, src=src)
    attr(pid, 'language', 'lang.chinese', 'official', s, e, primary='false', src=W, nen='Spoken language of the administration', nzh='官府口语')
    attr(pid, 'language', 'lang.literary_chinese', 'official', s, e, src=W, nen='Proclamations and titles in Literary Chinese', nzh='文告名号用文言文')
    if lang_extra:
        attr(pid, 'language', lang_extra[0], 'majority', s, e, primary='false', src=W, nen=lang_extra[1], nzh=lang_extra[2])
    attr(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, cert=cert_rel, src=src, nen=rel_en, nzh=rel_zh)
NO_CLIO = ' No count survives and Cliopatria has no shape for it (D11).'
NO_CLIOZ = '无户口可考，Cliopatria无其图形（D11）。'
NONE_READ = ' No independent source could be read.'
NONE_READ_ZH = '未读到独立来源。'
SUBM = 'S122 D2 ' + SW['D2']


def hui_attrs(pid, spans, src, rel_en, rel_zh):
    """Attributes of a Hui regime of Gansu, repeated over each span (D2 b gaps)."""
    for i, (s, e) in enumerate(spans):
        pr = 'true' if i == 0 else 'false'   # V8: one primary row per polity and attribute (S121 lesson)
        attr(pid, 'ethnic_group', 'eth.hui', 'ruling', s, e, primary=pr, src=src)
        attr(pid, 'language', 'lang.chinese', 'official', s, e, primary=pr, src=W, nen='The Hui spoke the Chinese of the north-west', nzh='回民操西北汉语')
        attr(pid, 'religion', 'rel.sunni_islam', 'official', s, e, primary=pr, cert='probable', src=src, nen=rel_en, nzh=rel_zh)


# ================================================================== 1. Miaojiang (Zhang Xiumei), 1855–1872 (D1)
SRC_M = W + ';' + QSG[20] + ';' + QSG[22] + ';' + QSG[420]
MIAO = None
if SW['D1'] == 'a':
    d.add_term('languages', source=W, id='lang.hmu', en='Hmu (Qiandong Miao)', zh='黔东苗语', parent='', note_en='The Miao speech of south-east '
               'Guizhou; ISO 639-3 code of Northern Qiandong, the Kaili standard', note_zh='黔东南苗族之语言；ISO 639-3取北部黔东（凯里标准）之代码',
               level='language', iso639_3='hea', glottocode='', wikidata='')
    d.request_wikidata('languages', 'lang.hmu', 'Hmu language')
    d.add_term('religions', source=W, id='rel.miao_traditional', en='Miao traditional religion', zh='苗族传统信仰', parent='rel.east_asian_religions',
               note_en='Ancestor and spirit worship of the Miao, with the drum festival and shamans', note_zh='苗族之祖先与鬼神崇拜，有鼓社祭与巫师',
               level='tradition', wikidata='')
    place('place.taigong', 'Taigong', '台拱', 'Taijiang County', '台江县', 'Taigong subprefecture, Zhang Xiumei\'s home and the rebels\' seat (taken '
          'late 1856, lost 1870); the point is that of Taijiang County.', '台拱厅，张秀眉故里及起事者之根据地（1856年末陷，1870年失）；坐标取今台江县。',
          '~Taijiang County', src=W + ';' + QSG[20])
    MIAO = newp('miao', fields={'name_en': 'Miaojiang', 'name_zh': '苗疆', 'qualifier_en': 'Zhang Xiumei', 'qualifier_zh': '张秀眉',
                                'founder_en': 'Zhang Xiumei', 'founder_zh': '张秀眉', 'enwiki': ''},
        spans=[{'start': 1855, 'end': 1872, 'certainty': 'probable', 'source': SRC_M,
                'note_en': 'From 1855 (S122 D1 a): when the officials of Taigong raised the grain levy, Zhang Xiumei, a hired labourer of Taigong, '
                           'with Bao Dadu, Zhang Kaige and Li Hongji, swore the rising at Zhangmeili (30 April 1855) and was chosen generalissimo '
                           '(大元帅) (zhwiki "张秀眉"); the Miao of the Qingshui river rose with him, took Danjiang (ninth month of 1855) and in 1856 '
                           'Duyun, Shibing and Guzhou ("the Guizhou bandits took Duyun and Shibing and then Guzhou", Qing shi gao ch. 20, eighth month of '
                           'Xianfeng 6) and Taigong and Huangping (tenth month, ibid.). For fifteen years the rebels held the Miao country of south-east '
                           'Guizhou (the "new Miao frontier" of six subprefectures), took back the military colonies\' land, appointed officers, farmed and '
                           'fought, in alliance with the Dong rising of Tianzhu and the sect armies of the north-east ("Xiumei took the realm, eighteen '
                           'years of peace", Miao song). Ends 1872: after the Hunan army\'s offensive of 1869–1870 took Taigong, Danjiang and Kaili, '
                           'Zhang withdrew to the Leigong mountains; at Wuyapo "in the fourth month [of Tongzhi 11] Zhang Xiumei was captured" (Qing shi '
                           'gao ch. 420; ch. 22: "the Guizhou Miao bandits are pacified", fifth month of 1872); he was put to death at Changsha. Nominal '
                           'end: 1873 (Li Hongji\'s last band). Jenks (1994) shows the Guizhou rising as a congeries of separate revolts; this entry is the '
                           'core around Zhang Xiumei, the others are recorded singly (I5 v1.12: an alliance without a head is not counted). Labelled '
                           '"Miaojiang (Zhang Xiumei)" after the Qing name of the region (苗疆); enwiki "Miao Rebellion (1854–1873)" is the war (its '
                           'Wikidata Q2908906 is stored on the event). Evidence tier A (I4 v1.24): first contemporary record 1855 (the Guizhou memorials).',
                'note_zh': '1855年起（S122 D1 a）：台拱官吏擅增粮折，雇农张秀眉与包大度、张开格、李洪基等于掌梅里誓师起事（1855年4月30日），被推为大元帅（中文维基“张秀眉”）；'
                           '清水江苗民群起响应，九月陷丹江，1856年陷都匀、施秉，进陷古州（《清史稿》卷二十：咸丰六年八月“贵州贼陷都匀、施秉，进陷古州”）及台拱、黄平（同卷，十月）。'
                           '起事者据黔东南苗疆（新疆六厅）十五年，收回屯田，设官，且耕且战，与天柱侗民、黔东北号军相为声援（苗歌“秀眉打江山，太平十八年”）。1872年而止：湘军'
                           '1869—1870年攻势陷台拱、丹江、凯里，张秀眉退守雷公山；乌鸦坡之役，“四月，擒张秀眉”（《清史稿》卷四百二十；卷二十二：“贵州苗匪平”，同治十一年五月），'
                           '解长沙处死。名义终止：1873年（李洪基余部）。Jenks（1994）论贵州之乱乃诸起事之聚合；本条为张秀眉为首之核心，余者分别记录（I5 v1.12：无首之同盟不计）。'
                           '标作“苗疆（张秀眉）”，取清代地名；英文维基“Miao Rebellion (1854–1873)”为战事（其Wikidata Q2908906存于事件）。证据等级A（I4 v1.24）：最早同时代'
                           '记载为1855年（贵州奏报）。'}],
        phases=[P(1855, 1869, 'Zhang Xiumei\'s Miao country', '张秀眉据苗疆时期',
                  'From the rising at Taigong (1855) and the taking of the Qingshui river towns (1856) through the years of alliance with the Taiping and '
                  'sect armies, to the Qing offensive of 1869.', '自台拱起事（1855年）、陷清水江诸城（1856年），经与太平军、号军联合之年，至清军1869年之攻势。'),
                P(1869, 1872, 'The Hunan offensive', '湘军进剿时期',
                  'Short phase: from the victory at Huangpiao (1869) and the converging Hunan, Sichuan and Guizhou offensive, the loss of Taigong and '
                  'Kaili (1870), to the fall of Wuyapo and the capture of Zhang Xiumei (1872).',
                  '短阶段：自黄飘大捷（1869年）与湘、川、黔三路会剿，台拱、凯里失守（1870年），至乌鸦坡陷落、张秀眉被擒（1872年）。')],
        src=SRC_M, reason='Miaojiang (Zhang Xiumei) 1855–1872, Qing holders of territory without era names (G5e; S122 D1 a)')
    add(MIAO, 'Zhang Xiumei', '张秀眉', 1855, 1872, title='title.dayuanshuai', src=SRC_M, alt_en='Generalissimo', alt_zh='大元帅',
        nen='A Miao hired labourer of Taigong (1822–1872), chosen generalissimo at the rising (1855); captured at Wuyapo (1872) and put to death at '
        'Changsha', nzh='台拱苗族雇农（1822—1872年），起事时被推为大元帅（1855年）；1872年于乌鸦坡被擒，解长沙处死')
    attr(MIAO, 'ethnic_group', 'eth.miao', 'ruling', 1855, 1872, src=SRC_M)
    attr(MIAO, 'language', 'lang.hmu', 'majority', 1855, 1872, src=W, nen='The Miao of the Qingshui river; Chinese and Dong also spoken',
         nzh='清水江苗民；亦通汉语、侗语')
    attr(MIAO, 'religion', 'rel.miao_traditional', 'majority', 1855, 1872, cert='probable', src=W, nen='The risings were sworn at drum and reed-pipe '
         'gatherings', nzh='以跳芦笙聚众盟誓')
    attr(MIAO, 'government_type', 'gov.confed.tribal', '', 1855, 1872, cert='probable', src=SRC_M, nen='An elected generalissimo over the village '
         'chiefs and commanders of the Miao (Bao Dadu, Yang Daliu, Li Hongji)', nzh='公推之大元帅统苗寨首领与诸将（包大度、杨大六、李洪基）')
    attr(MIAO, 'capital', 'place.taigong', 'seat', 1856, 1870, src=W + ';' + QSG[20], nen='Taigong (before 1856 Zhangmeili and the hill villages; '
         'after 1870 the Leigong mountains)', nzh='台拱（1856年前为掌梅里诸寨；1870年后为雷公山）')
    d.add_relation(MIAO, QING, 'split_from', start=1855, certainty='certain', source=SRC_M, note_en='The rising at Taigong', note_zh='台拱起事')
    d.add_relation(MIAO, QING, 'merged_into', start=1872, certainty='certain', source=SRC_M, note_en='Wuyapo stormed by Xi Baotian (1872)',
                   note_zh='乌鸦坡为席宝田所破（1872年）')
    ev('Miao Rebellion (1854–1873)', '咸同贵州各族起义', 'evt.revolt', 1854, 1873, [(MIAO, 'party', 'start'), (QING, 'party')],
       'A congeries of risings by Miao, Dong, Buyei, Hui and Han sectarians across Guizhou; by one estimate it cost some four million lives.',
       '苗、侗、布依、回民及汉族教门遍及贵州之诸起事；据一说死者逾四百万。', src=W + ';' + QSG[22], wikidata='Q2908906')
    ev('Battle of Huangpiao', '黄飘之战', 'evt.battle', 1869, 1869, [(MIAO, 'party', 'phase'), (QING, 'party')],
       'The Miao ambushed the Hunan army at Huangpiao and destroyed some twenty thousand men; the Qing answered with a three-province offensive.',
       '苗军于黄飘伏击湘军，歼清军二万余；清廷遂以三省兵力会剿。', src=W + ';' + QSG[22])
    ev('Battle of Wuyapo', '乌鸦坡之役', 'evt.siege', 1872, 1872, [(MIAO, 'party', 'end'), (QING, 'party')],
       'Xi Baotian\'s generals encircled the last Miao stronghold at Wuyapo; Bao Dadu fell and Zhang Xiumei was captured.', '席宝田部将围苗军最后据点乌鸦坡；包大度战死，张秀眉被擒。',
       src=W + ';' + QSG[420])
    phm = ids(MIAO)
    M(phm[0], 24, 1862, W + ';' + QSG[20], 1.1, 1862,
      'Estimate at 1862: the Qingshui river country of Taigong, Qingjiang, Danjiang, Bazhai, Guzhou, Huangping and Shibing, about the area of modern '
      'Qiandongnan less its Dong south-east (about 24 thousand km²). Population: estimate, the Miao of the region before the war losses.' + NO_CLIO,
      '1862年之估计：台拱、清江、丹江、八寨、古州、黄平、施秉之清水江流域，约今黔东南州除东南侗区（约2.4万平方公里）。人口：估计，战损前之当地苗民。' + NO_CLIOZ)
    M(phm[1], 12, 1870, W + ';' + QSG[22], 0.4, 1870,
      'Estimate at 1870: the Leigong mountains and the upper Qingshui after the loss of Taigong and Kaili (about 12 thousand km²). Population: '
      'estimate.' + NO_CLIO, '1870年之估计：台拱、凯里失守后之雷公山及清水江上游（约1.2万平方公里）。人口：估计。' + NO_CLIOZ)
    rate(MIAO, [dict(
        econ=D_('Upland rice and the colonies\' land taken back; the province laid waste.', '山地稻作，收回屯田；全省残破。'),
        mil=C_('Held the Miao country fifteen years; routed the Hunan army at Huangpiao.', '据苗疆十五年；黄飘大败湘军。'),
        cult=C_('Oral songs of the rising; no written works.', '起事之口传歌诗；无文字著作。'),
        tech=C_('Village forts and muskets of the Guizhou hills.', '贵州山地之寨堡与鸟枪。'),
        gov=C_('An elected generalissimo over village chiefs; officers appointed.', '公推大元帅统寨首；设官。'),
        soc=D_('War, famine and massacre on all sides; millions dead.', '兵燹、饥荒与屠戮交加；死者以百万计。')), dict(
        econ=D_('A mountain refuge without trade.', '无贸易之山中避地。'),
        mil=C_('Fought three converging armies to the last stronghold.', '抗三路会剿至最后据点。'),
        cult=C_('No lasting works.', '无传世之作。'),
        tech=C_('Village forts and muskets of the Guizhou hills.', '贵州山地之寨堡与鸟枪。'),
        gov=C_('The generalissimo and a few commanders in the hills.', '大元帅与数将据山。'),
        soc=D_('Tens of thousands surrendered or were killed (Qing shi gao ch. 420).', '降、杀以数万计（《清史稿》卷四百二十）。'))])
else:
    X(name_en='Miaojiang under Zhang Xiumei', name_zh='张秀眉据苗疆', start=1855, end=1872, outcome='non_polity', related_polity_id=QING, source=SRC_M,
      reason_en='S122 D1 b. Zhang Xiumei was chosen generalissimo of the Taigong rising (1855) and the Miao held the Qingshui river country until Wuyapo '
                '(1872; Qing shi gao ch. 20, 420, 22), but Jenks (1994) shows the rising as a congeries of separate revolts of Miao, Dong, Buyei, '
                'Hui and Han sectarians without one head: an alliance, not a polity (I5 v1.12).',
      reason_zh='S122 D1 b。张秀眉被推为台拱起事之大元帅（1855年），苗民据清水江流域至乌鸦坡之役（1872年；《清史稿》卷二十、四百二十、二十二），然Jenks（1994）'
                '论其为苗、侗、布依、回、汉教门诸起事之聚合，无统一首领：为同盟而非政权（I5 v1.12）。')

# ================================================================== 2. Jinjipu (Ma Hualong), 1863–1871 (D2)
SRC_J = W + ';' + QSG[21] + ';' + QSG[22] + ';' + QSG[412]
place('place.jinjipu', 'Jinjipu', '金积堡', 'Litong District', '利通区', 'Jinjipu, the Jahriyya headquarters south of Wuzhong, Ma Hualong\'s seat '
      '(1862–1871), with some five hundred forts around it; the point is that of Litong District.', '金积堡，吴忠之南哲赫忍耶总部，马化龙之巢（1862—1871年），'
      '环堡五百余寨；坐标取今利通区。', '~Litong, Wuzhong', src=SRC_J)
SP_J = [(1863, 1871)] if SW['D2'] == 'a' else [(1863, 1866), (1869, 1871)]
J_START_EN = ('From 1863: the Hui of Ningxia rose with Ma Hualong, fifth master (jiaozhu) of the Jahriyya Sufi order, at Jinjipu (1862), besieged '
              'Lingzhou and briefly offered submission at Guyuan (second month of 1863, Qing shi gao ch. 21); in the eleventh month of 1863 "Ma '
              'Hualong took Ningxia and Lingzhou" and laid siege to the Manchu city of Ningxia (ibid.). Ma held the southern Ningxia plain between '
              'the Qin and Han canals, "master of the great profits of salt, horses and tea", with more than five hundred forts round Jinjipu (Qing '
              'shi gao ch. 412). Nominal start: 1862 (the rising). ')
J_START_ZH = ('1863年起：宁夏回民随哲赫忍耶第五代教主马化龙于金积堡起事（1862年），围灵州，旋赴固原投诚（《清史稿》卷二十一：同治二年二月）；同年十一月“马化龙陷宁夏、灵州”，'
              '围宁夏满城（同卷）。马化龙据秦、汉两渠间之宁夏平原南部，“擅盐、马、茶大利”，环金积堡五百余寨（《清史稿》卷四百一十二）。名义起始：1862年（起事）。')
J_MID_EN = ('In 1866 he submitted to Mutushan, gave up the Han city of Ningxia (first month of Tongzhi 5) and Lingzhou (fifth month: "Ma Chaoqing '
            'submitted; Lingzhou recovered", ch. 21), took the name Ma Chaoqing ("attendant of the Qing") and a provincial commander\'s rank, but kept '
            'his militia and forts and bought arms, "feigning loyalty to deceive Mutushan" (ch. 412). ')
J_MID_ZH = ('1866年向穆图善投诚，献宁夏汉城（同治五年正月）、灵州（五月：“马朝清降，灵州复”，卷二十一），改名马朝清，加提督衔，然仍保留团练堡寨，购置军械，“阳输诚绐穆图善”'
            '（卷四百一十二）。')
J_GAP_EN = ('S122 D2 a: the submission of 1866–1869 does not break the span, because Ma kept his army, forts and revenue and the court could station '
            'no official at Jinjipu (I1 control rule, S114 D4 a). ') if SW['D2'] == 'a' else (
           'S122 D2 b: the submission of 1866–1869 is a gap (spans 1863–1866 and 1869–1871), because Ma held Qing rank and gave up Ningxia and '
           'Lingzhou. ')
J_GAP_ZH = ('S122 D2 a：1866—1869年之投诚不断开时段，因马化龙仍保有军队、堡寨与财赋，朝廷不能派官至金积堡（I1控制规则，S114 D4 a）。') if SW['D2'] == 'a' else (
           'S122 D2 b：1866—1869年之投诚作为中断（时段1863—1866、1869—1871年），因其受清官衔并献出宁夏、灵州。')
J_END_EN = ('In the ninth month of 1869 "Ma Hualong rebelled again and took Lingzhou by surprise" (ch. 22) as Liu Songshan advanced; Liu fell before '
            'the forts (1870), and Liu Jintang closed the siege of Jinjipu. Ends 1871: starving, Ma surrendered (January 1871); "Liu Jintang took '
            'Jinjipu; the rebel chief Ma Hualong was put to death" (ch. 22: second month of Tongzhi 10, March 1871). Labelled "Jinjipu (Ma Hualong)" '
            'after his seat; no enwiki article of the regime. Evidence tier A (I4 v1.24): first contemporary record 1862 (the Gansu memorials).')
J_END_ZH = ('同治八年九月刘松山进逼，“马化龙复叛，袭陷灵州”（卷二十二）；刘松山1870年死于堡下，刘锦棠合围金积堡。1871年而止：粮尽，马化龙乞降（1871年1月）；“刘锦棠等军克金积堡，'
            '匪首马化龙等伏诛”（卷二十二：同治十年二月，1871年3月）。标作“金积堡（马化龙）”，取其巢；英文维基无政权条目。证据等级A（I4 v1.24）：最早同时代记载为1862年（甘肃奏报）。')
J_SPANS = [{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_J,
            'note_en': (J_START_EN + J_MID_EN + J_GAP_EN + J_END_EN) if i == 0 else 'After a gap (1866–1869: Ma Hualong\'s submission as Ma Chaoqing), second span (S122 D2 b): the renewed war from his seizure of '
                       'Lingzhou (ninth month of 1869) to the fall of Jinjipu (1871); see the first span\'s note.',
            'note_zh': (J_START_ZH + J_MID_ZH + J_GAP_ZH + J_END_ZH) if i == 0 else '经中断（1866—1869年：马化龙投诚为马朝清）后，第二时段（S122 D2 b）：自马化龙袭陷灵州（1869年九月）至金积堡陷落（1871年）之再战；见第一时段注。'}
           for i, (s, e) in enumerate(SP_J)]
PH_J = [P(1863, 1866, 'Rising in Ningxia', '据宁夏时期',
          'Short phase: the submission of 1866 is a mandatory boundary (change of status). From the taking of Ningxia and Lingzhou (1863) to Ma Hualong\'s submission as Ma Chaoqing (1866).', '短阶段：1866年投诚为必设边界（地位变更）。自陷宁夏、灵州（1863年）至马化龙改名马朝清投诚（1866年）。')]
if SW['D2'] == 'a':
    PH_J.append(P(1866, 1869, 'Ma Chaoqing at Jinjipu', '马朝清据金积堡时期',
                  'Short phase: a change of status, from the submission under arms (1866) to the renewed revolt (1869).', '短阶段：地位变更，自拥兵投诚（1866年）至复叛（1869年）。'))
PH_J.append(P(1869, 1871, 'War with Zuo Zongtang', '与左宗棠之战',
              'Short phase: from the seizure of Lingzhou (1869) through Liu Songshan\'s death and the siege, to the fall of Jinjipu (1871).',
              '短阶段：自袭陷灵州（1869年），经刘松山战死与围困，至金积堡陷落（1871年）。'))
JIN = newp('jinjipu', fields={'name_en': 'Jinjipu', 'name_zh': '金积堡', 'qualifier_en': 'Ma Hualong', 'qualifier_zh': '马化龙',
                              'founder_en': 'Ma Hualong', 'founder_zh': '马化龙', 'enwiki': ''},
           spans=J_SPANS, phases=PH_J, src=SRC_J, reason=f'Jinjipu (Ma Hualong) 1863–1871, Qing holders of territory without era names (G5e; {SUBM})')
for s, e in SP_J:
    add(JIN, 'Ma Hualong', '马化龙', s, e, title='title.sheikh', src=SRC_J, alt_en='Jiaozhu of the Jahriyya; Ma Chaoqing',
        alt_zh='哲赫忍耶教主；马朝清', nen='Fifth master of the Jahriyya order (from about 1849), named Ma Chaoqing on his submission (1866); surrendered '
        'at Jinjipu (January 1871) and put to death by slicing with his son Ma Yaobang (March 1871)',
        nzh='哲赫忍耶第五代教主（约1849年起），1866年投诚改名马朝清；1871年1月于金积堡乞降，3月与其子马耀邦被凌迟处死')
hui_attrs(JIN, SP_J, SRC_J, 'The Jahriyya Sufi order (the "New Teaching"), whose master Ma Hualong was', '哲赫忍耶苏菲门宦（新教），马化龙为其教主')
for i, (s, e) in enumerate(SP_J):
    attr(JIN, 'government_type', 'gov.theocracy', '', s, e, primary='true' if i == 0 else 'false', cert='probable', src=SRC_J, nen='The Sufi master ruling the forts of his order with its '
         'khalifas and militia', nzh='教主以其门宦之热依斯与团练统辖诸堡寨')
    attr(JIN, 'capital', 'place.jinjipu', 'seat', s, e, primary='true' if i == 0 else 'false', src=SRC_J, nen='Jinjipu', nzh='金积堡')
d.add_relation(JIN, QING, 'split_from', start=1863, certainty='certain', source=SRC_J, note_en='Ningxia and Lingzhou taken (1863)', note_zh='陷宁夏、灵州（1863年）')
d.add_relation(JIN, QING, 'merged_into', start=1871, certainty='certain', source=SRC_J, note_en='Jinjipu taken by Liu Jintang (1871)',
               note_zh='金积堡为刘锦棠所克（1871年）')
d.link_event(E_DUNGAN, JIN, 'party', source=SRC_J)
ev('Fall of Ningxia and Lingzhou (1863)', '宁夏、灵州之陷（1863年）', 'evt.siege', 1863, 1863, [(JIN, 'party', 'start'), (QING, 'party')],
   'Ma Hualong\'s Hui took the prefectural city of Ningxia and Lingzhou and besieged the Manchu garrison city; the Qing sources count the Han dead '
   'in the tens of thousands.', '马化龙回军陷宁夏府城、灵州，围满城；清方记载汉民死者以数万计。', src=SRC_J)
ev('Submission of Ma Hualong (1866)', '马化龙投诚（1866年）', 'evt.treaty', 1866, 1866,
   [(JIN, 'party', 'phase' if SW['D2'] == 'a' else 'end'), (QING, 'party')],
   'Ma Hualong gave up Ningxia and Lingzhou to Mutushan and took the name Ma Chaoqing with a provincial commander\'s rank, keeping his forts and men.',
   '马化龙向穆图善献宁夏、灵州，改名马朝清，加提督衔，仍保有堡寨与部众。', src=SRC_J)
ev('Renewed revolt of Ma Hualong (1869)', '马化龙复叛（1869年）', 'evt.revolt', 1869, 1869,
   [(JIN, 'party', 'phase' if SW['D2'] == 'a' else 'start'), (QING, 'party')],
   'As Liu Songshan\'s army advanced from northern Shaanxi, Ma Hualong took Lingzhou by surprise and the war resumed.', '刘松山自陕北进逼，马化龙袭陷灵州，战事复起。',
   src=SRC_J)
ev('Siege of Jinjipu', '金积堡之役', 'evt.siege', 1869, 1871, [(JIN, 'party', 'end'), (QING, 'party')],
   'Liu Songshan, killed before the forts in 1870, and Liu Jintang reduced the forts round Jinjipu one by one with Krupp guns; Ma Hualong '
   'surrendered after a siege of sixteen months.', '刘松山1870年战死堡下，刘锦棠以克虏伯炮逐一攻破金积堡外围诸寨；围困十六个月，马化龙乞降。', src=SRC_J)
phj = ids(JIN)
M(phj[0], 12, 1864, W + ';' + QSG[412], 0.8, 1864,
  'Estimate at 1864: the southern Ningxia plain with Lingzhou and Ningxia city, the Jinjipu forts and the Jahriyya villages to Guyuan (about 12 '
  'thousand km²). Population: estimate, Hui and Han of the plain after the massacres of 1863.' + NO_CLIO,
  '1864年之估计：宁夏平原南部并灵州、宁夏城，金积堡诸寨及至固原之哲赫忍耶村庄（约1.2万平方公里）。人口：估计，1863年屠戮后平原之回、汉民。' + NO_CLIOZ)
if SW['D2'] == 'a':
    M(phj[1], 6, 1867, W + ';' + QSG[412], 0.5, 1867,
      'Estimate at 1867: Jinjipu and its five hundred forts between the Qin and Han canals, without Ningxia city and Lingzhou (about 6 thousand km²). '
      'Population: estimate.' + NO_CLIO, '1867年之估计：秦、汉两渠间之金积堡及五百余寨，不含宁夏城、灵州（约6000平方公里）。人口：估计。' + NO_CLIOZ)
M(phj[-1], 4, 1870, W + ';' + QSG[412], 0.3, 1870,
  'Estimate at 1870: Lingzhou and the Jinjipu forts under siege (about 4 thousand km²). Population: estimate.' + NO_CLIO,
  '1870年之估计：被围之灵州及金积堡诸寨（约4000平方公里）。人口：估计。' + NO_CLIOZ)
G_J1 = dict(
    econ=C_('Salt, horses and tea of the Ningxia plain; caravan trade of the order.', '宁夏平原之盐、马、茶；门宦之驼运贸易。'),
    mil=C_('Took Ningxia and Lingzhou; held forts against the Qing.', '陷宁夏、灵州；据寨抗清。'),
    cult=C_('A Sufi order\'s centre of teaching; no lasting works.', '苏菲门宦之传教中心；无传世之作。'),
    tech=C_('Forts, muskets and foreign arms bought through Mongolia.', '堡寨、鸟枪及经蒙古所购洋枪。'),
    gov=C_('A Sufi master ruling through his order\'s khalifas.', '教主借门宦热依斯治理。'),
    soc=D_('Massacres of Han and Hui; the plain depopulated.', '汉、回相屠；平原人口凋零。'))
G_J2 = dict(
    econ=C_('The order\'s trade and forts kept under a Qing name.', '以清名义保有门宦贸易与堡寨。'),
    mil=C_('Kept its militia and bought arms while submitting.', '投诚中仍保团练、购军械。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=C_('Forts, muskets and foreign arms bought through Mongolia.', '堡寨、鸟枪及经蒙古所购洋枪。'),
    gov=C_('The master as a Qing commander in name, ruling his forts.', '教主名为清提督，实治其堡寨。'),
    soc=C_('Shaanxi Hui refugees sheltered in the forts.', '陕回难民避入堡寨。'))
G_J3 = dict(
    econ=D_('A besieged fort country; famine and cannibalism at the end.', '被围之堡区；终至饥馑相食。'),
    mil=C_('Killed Liu Songshan; held sixteen months against Krupp guns.', '击毙刘松山；抗克虏伯炮十六个月。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=C_('Forts, muskets and a hidden store of 1,200 foreign rifles.', '堡寨、鸟枪及所藏洋枪千二百支。'),
    gov=C_('The Sufi master and his khalifas under siege.', '教主与热依斯被围。'),
    soc=D_('Thousands killed at the fall; the survivors deported.', '城破杀数千；余众迁徙。'))
rate(JIN, [G_J1, G_J2, G_J3] if SW['D2'] == 'a' else [G_J1, G_J3])

# ================================================================== 3. Hezhou (Ma Zhan'ao), 1864–1872 (D2)
SRC_H = W + ';' + QSG[21] + ';' + QSG[22] + ';' + QSG[412] + ';' + QSG[432]
place('place.hezhou', 'Hezhou', '河州', 'Linxia City', '临夏市', 'Hezhou, the main Hui centre west of Lanzhou on the road to Tibet, held by Ma Zhan\'ao '
      '(1864–1872).', '河州，兰州以西回民之重镇，通藏之孔道，马占鳌所据（1864—1872年）。', 'Linxia City', src=SRC_H)
SP_H = [(1864, 1872)] if SW['D2'] == 'a' else [(1864, 1868), (1871, 1872)]
H_EN = ('From 1864: the Hui of Hezhou and Didao under Ma Wuzhen, Min Dianchen, Ma Yongrui and Ma Yonglin took Didao and, failing before Hezhou, '
        'called in the Huasi akhund Ma Zhan\'ao as their commander, who styled himself Dou zhaotao (都招讨) (zhwiki "马占鳌"); "the Hui bandits took '
        'Hezhou" (Qing shi gao ch. 21: eleventh month of Tongzhi 3, December 1864). Ma Zhan\'ao, of the Khafiyya ("Old Teaching"), held the river '
        'country of Hezhou ("in the south, Ma Zhan\'ao, who held the river country", ch. 412), escorted the Han of Hezhou to safety and did not seek '
        'more territory (enwiki). The Hui of Hezhou "submitted" (ninth month of 1867) and "Mutushan took Hezhou" (tenth month of 1868, ch. 22), '
        'but the Hezhou Hui kept their arms and forts; ')
H_ZH = ('1864年起：河州、狄道回民马悟真、闵殿臣、马永瑞、马永琳等陷狄道，围河州不下，乃请花寺门宦阿訇马占鳌出山为主帅，自称都招讨（中文维基“马占鳌”）；“回匪陷河州”'
        '（《清史稿》卷二十一：同治三年十一月）。马占鳌属虎夫耶（老教），据河州川地（“南曰马占鳌，踞河川”，卷四百一十二），护送河州汉民出境，不图扩地（英文维基）。'
        '同治六年九月河州回众“投诚”，同治七年十月“穆图善克河州”（卷二十二），然河州回民仍保有军械堡寨；')
H_GAP_EN = ('S122 D2 a: this nominal submission does not break the span (I1 control rule, S114 D4 a). ') if SW['D2'] == 'a' else (
           'S122 D2 b: the submission is a gap (spans 1864–1868 and 1871–1872). ')
H_GAP_ZH = 'S122 D2 a：名义投诚不断开时段（I1控制规则，S114 D4 a）。' if SW['D2'] == 'a' else 'S122 D2 b：投诚作为中断（时段1864—1868、1871—1872年）。'
H_END_EN = ('When Zuo Zongtang advanced (1871) "the bandits gathered at Hezhou" and held Taizisi; Ma Zhan\'ao routed Zuo\'s army there and killed Fu '
            'Xianzong and Xu Wenxiu (first month of 1872), then "at the end of his means begged to surrender" (ch. 432). Ends 1872: Hezhou was '
            'settled (fourth month of 1872, ch. 22) and Ma Zhan\'ao\'s men became three Qing cavalry battalions, the root of the Ma warlord '
            'families. Labelled "Hezhou (Ma Zhan\'ao)" after his seat; no enwiki article of the regime. Evidence tier A (I4 v1.24): first '
            'contemporary record 1864 (the Gansu memorials).')
H_END_ZH = ('左宗棠进兵（1871年），“寇聚河州”，据太子寺；马占鳌于此大败左军，击毙傅先宗、徐文秀（1872年正月），旋“穷蹙乞降”（卷四百三十二）。1872年而止：河州平（同治十一年四月，'
            '卷二十二），马占鳌部编为马队三旗，为日后马家军之始。标作“河州（马占鳌）”，取其据地；英文维基无政权条目。证据等级A（I4 v1.24）：最早同时代记载为1864年（甘肃奏报）。')
H_SPANS = [{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_H,
            'note_en': (H_EN + H_GAP_EN + H_END_EN) if i == 0 else 'After a gap (1868–1871: the submission of the Hezhou Hui), second span (S122 D2 b): the war with Zuo Zongtang from his advance on Hezhou (1871) to '
                       'Ma Zhan\'ao\'s surrender (1872); see the first span\'s note.',
            'note_zh': (H_ZH + H_GAP_ZH + H_END_ZH) if i == 0 else '经中断（1868—1871年：河州回民投诚）后，第二时段（S122 D2 b）：自左宗棠进兵河州（1871年）至马占鳌乞降（1872年）之战；见第一时段注。'}
           for i, (s, e) in enumerate(SP_H)]
if SW['D2'] == 'a':
    PH_H = [P(1864, 1868, 'Hui of Hezhou', '河州回民据地时期', 'Short phase: the submission of 1868 is a mandatory boundary (change of status). From the taking of Hezhou (1864) to the nominal submission and Mutushan\'s entry (1868).',
              '短阶段：1868年投诚为必设边界（地位变更）。自陷河州（1864年）至名义投诚、穆图善入城（1868年）。'),
            P(1868, 1872, 'Ma Zhan\'ao and the Taizisi war', '马占鳌与太子寺之役时期',
              'Short phase: a change of status, from the submission under arms (1868) to the victory at Taizisi and Ma Zhan\'ao\'s surrender (1872).',
              '短阶段：地位变更，自拥兵投诚（1868年）至太子寺之捷与马占鳌乞降（1872年）。')]
else:
    PH_H = [P(1864, 1868, 'Hui of Hezhou', '河州回民据地时期', 'Short phase: the submission of 1868 ends the first span. From the taking of Hezhou (1864) to its submission (1868).', '短阶段：1868年投诚为第一时段之终。自陷河州（1864年）至投诚（1868年）。'),
            P(1871, 1872, 'The Taizisi war', '太子寺之役时期', 'Short phase: the second span, from Zuo Zongtang\'s advance (1871) to the surrender (1872).',
              '短阶段：第二时段，自左宗棠进兵（1871年）至乞降（1872年）。')]
HEZ = newp('hezhou', fields={'name_en': 'Hezhou', 'name_zh': '河州', 'qualifier_en': 'Ma Zhan\'ao', 'qualifier_zh': '马占鳌',
                             'founder_en': 'Ma Zhan\'ao', 'founder_zh': '马占鳌', 'enwiki': ''},
           spans=H_SPANS, phases=PH_H, src=SRC_H, reason=f'Hezhou (Ma Zhan\'ao) 1864–1872, Qing holders of territory without era names (G5e; {SUBM})')
for s, e in SP_H:
    add(HEZ, 'Ma Zhan\'ao', '马占鳌', s, e, title='title.chieftain', src=SRC_H, sp='circa' if s == 1864 else '', alt_en='Dou zhaotao, supreme commander',
        alt_zh='都招讨', nen='Akhund of the Huasi order (1830–1886), chosen commander of the Hezhou Hui; surrendered to Zuo Zongtang (1872) and served '
        'the Qing; father of Ma Anliang', nzh='花寺门宦阿訇（1830—1886年），被推为河州回民主帅；1872年降左宗棠，转为清军将领；马安良之父')
hui_attrs(HEZ, SP_H, SRC_H, 'The Khafiyya orders ("Old Teaching"), Ma Zhan\'ao\'s Huasi among them', '虎夫耶诸门宦（老教），马占鳌所属花寺门宦在其中')
for i, (s, e) in enumerate(SP_H):
    attr(HEZ, 'government_type', 'gov.military', '', s, e, primary='true' if i == 0 else 'false', cert='probable', src=SRC_H, nen='A commander chosen by the Hui akhunds and chiefs of Hezhou',
         nzh='河州回民阿訇、头目所推之主帅')
    attr(HEZ, 'capital', 'place.hezhou', 'seat', s, e, primary='true' if i == 0 else 'false', src=SRC_H, nen='Hezhou', nzh='河州')
d.add_relation(HEZ, QING, 'split_from', start=1864, certainty='certain', source=SRC_H, note_en='Hezhou taken (1864)', note_zh='陷河州（1864年）')
d.add_relation(HEZ, QING, 'merged_into', start=1872, certainty='certain', source=SRC_H, note_en='Ma Zhan\'ao surrendered to Zuo Zongtang (1872)',
               note_zh='马占鳌降左宗棠（1872年）')
d.link_event(E_DUNGAN, HEZ, 'party', 'start', source=SRC_H)
ev('Submission of the Hezhou Hui (1868)', '河州回民投诚（1868年）', 'evt.treaty', 1867, 1868,
   [(HEZ, 'party', 'phase' if SW['D2'] == 'a' else 'end'), (QING, 'party')],
   'The Hui of Hezhou, Didao and Xining offered submission (1867) and Mutushan entered Hezhou (1868), but the Hezhou chiefs kept their men and forts.',
   '河州、狄道、西宁回众投诚（1867年），穆图善入河州（1868年），然河州诸首领仍保有部众与堡寨。', src=SRC_H)
if SW['D2'] == 'b':
    ev('Zuo Zongtang\'s Hezhou campaign', '左宗棠河州之役', 'evt.war', 1871, 1872, [(HEZ, 'party', 'start'), (QING, 'party')],
       'Zuo Zongtang moved on Hezhou, where the Hui had gathered again, by the Tao river crossings and Sanjiaji.', '左宗棠由洮河、三甲集进兵回众复聚之河州。',
       src=SRC_H)
ev('Battle of Taizisi', '太子寺之役', 'evt.battle', 1872, 1872, [(HEZ, 'party', 'end'), (QING, 'party')],
   'Ma Zhan\'ao routed Zuo Zongtang\'s Hunan army at Taizisi, killing two provincial commanders, and then negotiated his surrender, sending his son '
   'Ma Anliang as a hostage.', '马占鳌于太子寺大败左宗棠湘军，击毙提督二人，旋议降，遣子马安良为质。', src=SRC_H)
phh = ids(HEZ)
M(phh[0], 7, 1866, W + ';' + QSG[412], 0.5, 1866,
  'Estimate at 1866: Hezhou with the Daxia and Guang river valleys and the eastern Didao country (about 7 thousand km², a little less than modern '
  'Linxia). Population: estimate.' + NO_CLIO, '1866年之估计：河州及大夏河、广通河流域，并狄道东乡（约7000平方公里，略小于今临夏州）。人口：估计。' + NO_CLIOZ)
M(phh[1], 6, 1871, W + ';' + QSG[412], 0.4, 1871,
  'Estimate at 1871: Hezhou and Taizisi (about 6 thousand km²). Population: estimate, swollen by Shaanxi Hui refugees.' + NO_CLIO,
  '1871年之估计：河州及太子寺（约6000平方公里）。人口：估计，陕回难民涌入。' + NO_CLIOZ)
rate(HEZ, [dict(
    econ=C_('Trade on the Gansu–Tibet road; farming of the river valleys.', '甘藏商道之贸易；川地农耕。'),
    mil=C_('Took Hezhou and held it against the Gansu armies.', '陷河州，抗甘肃官军。'),
    cult=C_('Mosques and Sufi orders of Hezhou; no lasting works.', '河州清真寺与门宦；无传世之作。'),
    tech=C_('Forts and muskets of the Gansu Hui.', '甘肃回民之堡寨与鸟枪。'),
    gov=C_('A commander chosen by the akhunds and chiefs.', '阿訇、头目所推之主帅。'),
    soc=C_('Hui with the Han escorted out; Shaanxi refugees.', '回民据地，护送汉民出境；陕回难民。')), dict(
    econ=C_('Trade on the Gansu–Tibet road; farming of the river valleys.', '甘藏商道之贸易；川地农耕。'),
    mil=C_('Routed Zuo Zongtang at Taizisi before surrendering.', '太子寺大败左宗棠后乞降。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=C_('Forts and muskets of the Gansu Hui.', '甘肃回民之堡寨与鸟枪。'),
    gov=C_('The commander negotiating with both sides.', '主帅于两造间斡旋。'),
    soc=C_('The Hui community preserved by a negotiated surrender.', '以议降保全回民。'))])

# ================================================================== 4. Suzhou (Ma Wenlu), 1865–1873 (D2)
SRC_S = W + ';' + QSG[21] + ';' + QSG[22] + ';' + QSG[412]
SP_S = [(1865, 1873)] if SW['D2'] == 'a' else [(1865, 1869), (1872, 1873)]
S_EN = ('From 1865: the Hui of the Hexi corridor rose (fourth month of Tongzhi 4: "the Suzhou Hui bandits held Jiayu Pass and besieged the city"; '
        'fifth month: "the Hui bandits took Suzhou", Qing shi gao ch. 21) under Ma Wenlu (Ma Si), a Qing captain from Hezhou or Xining serving at '
        'Chijin beyond the pass, who styled himself Generalissimo of the Army (兵马大元帅) (zhwiki "马文禄"). "Chenglu took Suzhou" (first month of '
        '1869, ch. 22) was a negotiated submission: "the Hui chief Ma Wenlu had earlier accepted pacification, but on hearing that matters beyond the '
        'pass were pressing again held the city in revolt" (ch. 412, 1872); Chenglu was later impeached for false reports. ')
S_ZH = ('1865年起：河西回民起事（同治四年四月“肃州回匪踞嘉峪关，围州城”；五月“回匪陷肃州”，《清史稿》卷二十一），首领马文禄（马四），原为清军都司，河州或西宁人，驻关外赤金，'
        '自称兵马大元帅（中文维基“马文禄”）。同治八年正月“成禄克肃州”（卷二十二）实为议抚：“回酋马文禄先已就抚，闻关外兵事急，复据城叛”（卷四百一十二，1872年）；成禄后以'
        '谎报被劾。')
S_GAP_EN = 'S122 D2 a: the submission of 1869–1872 does not break the span (I1 control rule, S114 D4 a). ' if SW['D2'] == 'a' else (
           'S122 D2 b: the submission of 1869–1872 is a gap (spans 1865–1869 and 1872–1873). ')
S_GAP_ZH = 'S122 D2 a：1869—1872年之投诚不断开时段（I1控制规则，S114 D4 a）。' if SW['D2'] == 'a' else 'S122 D2 b：1869—1872年之投诚作为中断（时段1865—1869、1872—1873年）。'
S_END_EN = ('Suzhou became the last base of the Gansu Hui, with the remnants of Jinjipu, Hezhou and Xining. Ends 1873: Xu Zhanbiao besieged it '
            'from 1872; Zuo Zongtang came in person (eighth month of 1873), and Ma Wenlu, "at the end of his means, came out to surrender and was '
            'put to death" ("the army took Suzhou; the rebel Ma Wenlu put to death", ch. 22: tenth month of Tongzhi 12, 24 October – 12 November '
            '1873). Labelled "Suzhou (Ma Wenlu)" (Suzhou of Gansu, modern Jiuquan); no enwiki article of the regime. Evidence tier A (I4 v1.24): '
            'first contemporary record 1865 (the Gansu memorials).')
S_END_ZH = ('肃州遂为甘肃回民之最后根据地，金积堡、河州、西宁余众相继聚此。1873年而止：徐占彪1872年起围城；左宗棠1873年八月亲至，马文禄“穷蹙出降，磔之”（“官军克肃州，匪逆马文禄'
            '伏诛”，卷二十二：同治十二年十月）。标作“肃州（马文禄）”（甘肃肃州，今酒泉）；英文维基无政权条目。证据等级A（I4 v1.24）：最早同时代记载为1865年（甘肃奏报）。')
S_SPANS = [{'start': s, 'end': e, 'certainty': 'probable', 'source': SRC_S,
            'note_en': (S_EN + S_GAP_EN + S_END_EN) if i == 0 else 'After a gap (1869–1872: Ma Wenlu\'s submission to Chenglu), second span (S122 D2 b): from his renewed revolt (1872) to the fall of Suzhou '
                       '(1873); see the first span\'s note.',
            'note_zh': (S_ZH + S_GAP_ZH + S_END_ZH) if i == 0 else '经中断（1869—1872年：马文禄向成禄就抚）后，第二时段（S122 D2 b）：自马文禄复叛（1872年）至肃州陷落（1873年）；见第一时段注。'}
           for i, (s, e) in enumerate(SP_S)]
PH_S = [P(1865, 1869, 'Ma Wenlu at Suzhou', '马文禄据肃州时期', 'Short phase: the submission of 1869 is a mandatory boundary (change of status). From the taking of Suzhou (1865) to the submission to Chenglu (1869).',
          '短阶段：1869年就抚为必设边界（地位变更）。自陷肃州（1865年）至向成禄就抚（1869年）。')]
if SW['D2'] == 'a':
    PH_S.append(P(1869, 1872, 'Submission under arms', '拥兵就抚时期', 'Short phase: a change of status, from the submission (1869) to the renewed revolt '
                  '(1872).', '短阶段：地位变更，自就抚（1869年）至复叛（1872年）。'))
PH_S.append(P(1872, 1873, 'Siege of Suzhou', '肃州之围时期', 'Short phase: from the renewed revolt and Xu Zhanbiao\'s siege (1872) to the fall of the city '
              '(1873).', '短阶段：自复叛与徐占彪围城（1872年）至城陷（1873年）。'))
SUZ = newp('suzhou', fields={'name_en': 'Suzhou', 'name_zh': '肃州', 'qualifier_en': 'Ma Wenlu', 'qualifier_zh': '马文禄',
                             'founder_en': 'Ma Wenlu', 'founder_zh': '马文禄', 'enwiki': ''},
           spans=S_SPANS, phases=PH_S, src=SRC_S, reason=f'Suzhou (Ma Wenlu) 1865–1873, Qing holders of territory without era names (G5e; {SUBM})')
for s, e in SP_S:
    add(SUZ, 'Ma Wenlu', '马文禄', s, e, title='title.dayuanshuai', src=SRC_S, alt_en='Generalissimo of the Army; Ma Si', alt_zh='兵马大元帅；马四',
        nen='A Qing captain at Chijin beyond Jiayu Pass who joined the Xining Hui and took Suzhou (1865); surrendered and was put to death at the fall '
        'of Suzhou (1873)', nzh='嘉峪关外赤金之清军都司，参加西宁回民起事，1865年陷肃州；1873年城陷出降被杀')
hui_attrs(SUZ, SP_S, SRC_S, 'Islam of the Gansu and Shaanxi Hui', '甘、陕回民之伊斯兰教')
for i, (s, e) in enumerate(SP_S):
    attr(SUZ, 'government_type', 'gov.military', '', s, e, primary='true' if i == 0 else 'false', cert='probable', src=SRC_S, nen='A former Qing officer ruling the city as generalissimo',
         nzh='前清军官以大元帅据城')
    attr(SUZ, 'capital', 'place.jiuquan', 'seat', s, e, primary='true' if i == 0 else 'false', src=SRC_S, nen='The walled city of Suzhou', nzh='肃州城')
d.add_relation(SUZ, QING, 'split_from', start=1865, certainty='certain', source=SRC_S, note_en='Suzhou taken (1865)', note_zh='陷肃州（1865年）')
d.add_relation(SUZ, QING, 'merged_into', start=1873, certainty='certain', source=SRC_S, note_en='Suzhou taken by Zuo Zongtang (1873)',
               note_zh='肃州为左宗棠所克（1873年）')
d.link_event(E_DUNGAN, SUZ, 'party', source=SRC_S)
ev('Fall of Suzhou (1865)', '肃州之陷（1865年）', 'evt.siege', 1865, 1865, [(SUZ, 'party', 'start'), (QING, 'party')],
   'The Hui of Suzhou seized Jiayu Pass and took the city, cutting the road to Xinjiang.', '肃州回民据嘉峪关，陷州城，断通新疆之路。', src=SRC_S)
ev('Submission of Ma Wenlu (1869)', '马文禄就抚（1869年）', 'evt.treaty', 1869, 1869,
   [(SUZ, 'party', 'phase' if SW['D2'] == 'a' else 'end'), (QING, 'party')],
   'Ma Wenlu accepted pacification from Chenglu, who reported the city taken; Ma kept the walls and his men.', '马文禄向成禄就抚，成禄奏报克城；马仍据城拥众。',
   src=SRC_S)
ev('Siege of Suzhou (1872–1873)', '肃州之役（1872—1873年）', 'evt.siege', 1872, 1873,
   [(SUZ, 'party', 'phase' if SW['D2'] == 'a' else 'start'), (QING, 'party')],
   'Ma Wenlu held Suzhou again as Xu Zhanbiao arrived, drawing in the remnants of Xining and the Shaanxi Hui; Zuo Zongtang\'s siege guns forced him '
   'out after more than a year.', '徐占彪军至，马文禄复据肃州，西宁余众与陕回来援；左宗棠以炮攻之，逾年而出降。', src=SRC_S)
ev('Fall of Suzhou (1873)', '肃州克复（1873年）', 'evt.siege', 1873, 1873, [(SUZ, 'party', 'end'), (QING, 'party')],
   'Ma Wenlu surrendered and was put to death with some seven thousand Hui; the rest were moved to southern Gansu.', '马文禄出降被杀，回民被杀约七千，余众迁甘南。',
   src=SRC_S)
phs = ids(SUZ)
M(phs[0], 6, 1866, W + ';' + QSG[21], 0.1, 1866,
  'Estimate at 1866: the Suzhou oasis from Jiayu Pass to Gaotai (about 6 thousand km²). Population: estimate (Zuo found little more than a thousand '
  'old and weak in the city in 1873).' + NO_CLIO, '1866年之估计：嘉峪关至高台之肃州绿洲（约6000平方公里）。人口：估计（1873年左宗棠入城时仅余老弱千余）。' + NO_CLIOZ)
if SW['D2'] == 'a':
    M(phs[1], 5, 1870, W + ';' + QSG[412], 0.07, 1870, 'Estimate at 1870: the city and oasis of Suzhou under a nominal submission (about 5 thousand '
      'km²). Population: estimate.' + NO_CLIO, '1870年之估计：名义就抚下之肃州城及绿洲（约5000平方公里）。人口：估计。' + NO_CLIOZ)
M(phs[-1], 2, 1873, W + ';' + QSG[412], 0.05, 1873, 'Estimate at 1873: the besieged city and its suburbs (about 2 thousand km²). Population: estimate, '
  'with the refugees of Xining and Shaanxi.' + NO_CLIO, '1873年之估计：被围之城及关厢（约2000平方公里）。人口：估计，含西宁、陕西难民。' + NO_CLIOZ)
G_S1 = dict(
    econ=D_('An oasis cut off from the Xinjiang trade by war.', '因战断绝新疆贸易之绿洲。'),
    mil=C_('Held Jiayu Pass and the walled city for years.', '据嘉峪关与州城多年。'),
    cult=C_('No lasting works.', '无传世之作。'),
    tech=C_('City walls and muskets.', '城垣与鸟枪。'),
    gov=C_('A former Qing officer as generalissimo.', '前清军官为大元帅。'),
    soc=D_('Hui against Han in a dwindling oasis.', '凋零绿洲中回汉相争。'))
G_S2 = dict(G_S1, gov=C_('A generalissimo submitting in name, holding the walls.', '名为就抚之大元帅，仍据城垣。'))
G_S3 = dict(G_S1, mil=C_('Held the last Hui fortress a year against siege guns.', '据回民最后之城，抗炮攻一年。'),
            soc=D_('Only about a thousand old and weak left at the fall.', '城陷时仅余老弱千余。'))
rate(SUZ, [G_S1, G_S2, G_S3] if SW['D2'] == 'a' else [G_S1, G_S3])

# ================================================================== 5. Xining (D3)
SRC_X = W + ';' + QSG[21] + ';' + QSG[22] + ';' + QSG[412] + ';' + QSG[432]
X_EN = ('The Hui and Salar of Xining rose under Ma Wenyi ("Ma Duosan", "Ma Gasan"; zhwiki "马文义") (1862), held the road between Nianbo and '
        'Xiangtang and the countryside of Xining (Qing shi gao ch. 412: "in the west, Ma Duosan, who held Xining"), submitted (1864, 1867) and '
        'revolted again (1865, 1872); after Ma Wenyi\'s death (1869) Ma Guiyuan, appointed acting prefect of Xining, and his brother Ma Benyuan, '
        'Xining regional commander, led them until Liu Jintang took the Xining country (1872) and they were put to death (1873; ch. 22, 432). But the '
        'court\'s amban and intendant (Guo Xiangzhi) and part of the garrison stayed in the prefectural city, which the Hui never took; when Ma '
        'Guiyuan led the Hui out in 1872 "the Han civilians ... closed the city" against him (Zuo Zongtang\'s memorial).')
X_ZH = ('西宁回、撒拉民于1862年随马文义（马朵三、马尕三；中文维基“马文义”）起事，控碾伯至享堂间大道及西宁乡野（《清史稿》卷四百一十二：“西曰马朵三，踞西宁”），1864、1867年投诚，'
        '1865、1872年复叛；马文义1869年死后，署西宁知府马桂源与其兄西宁镇总兵马本源率之，至1872年刘锦棠克西宁一带，1873年二人伏诛（卷二十二、四百三十二）。然朝廷之西宁办事大臣、'
        '西宁道（郭襄之）及部分兵丁始终驻府城，回军未尝攻破；1872年马桂源率回众出城，“城内避难汉民……乘机闭城拒守”（左宗棠奏）。')
if SW['D3'] == 'a':
    X(name_en='Xining under Ma Wenyi and Ma Guiyuan', name_zh='马文义、马桂源据西宁', start=1862, end=1872, outcome='i1', related_polity_id=QING,
      source=SRC_X, reason_en='S122 D3 a. ' + X_EN + ' A dual administration in which the Hui chiefs held the court\'s own commissions and the court '
      'kept its officials in the prefectural city: control never passed from the Qing (I1; as Chen Youding, X0153).',
      reason_zh='S122 D3 a。' + X_ZH + '回民首领受朝廷官职、朝廷官员仍驻府城之双重治理：控制权未尝脱离清廷（I1；同陈友定X0153）。')
else:
    XIN = newp('xining', fields={'name_en': 'Xining', 'name_zh': '西宁', 'qualifier_en': 'Ma Wenyi', 'qualifier_zh': '马文义',
                                 'founder_en': 'Ma Wenyi', 'founder_zh': '马文义', 'enwiki': ''},
        spans=[{'start': 1862, 'end': 1872, 'certainty': 'disputed', 'source': SRC_X,
                'note_en': 'From 1862 (S122 D3 b): ' + X_EN + ' Counted under the I1 control rule (S114 D4 a), because the court could not appoint '
                           'or remove the Hui chiefs and its officials in the city governed nothing beyond the walls. Ends 1872. Labelled "Xining (Ma '
                           'Wenyi)". Evidence tier A (I4 v1.24).',
                'note_zh': '1862年起（S122 D3 b）：' + X_ZH + '依I1控制规则（S114 D4 a）计入，因朝廷不能任免回民首领，城中官员政令不出城垣。1872年而止。标作“西宁（马文义）”。'
                           '证据等级A（I4 v1.24）。'}],
        phases=[P(1862, 1872, 'Hui of Xining', '西宁回民据地时期', 'The whole polity (1862–1872).', '即整个政权（1862—1872年）。')],
        src=SRC_X, reason='Xining (Ma Wenyi) 1862–1872 (G5e; S122 D3 b)')
    add(XIN, 'Ma Wenyi', '马文义', 1862, 1869, title='title.chieftain', src=W + ';' + QSG[412], alt_en='Ma Duosan; Ma Gasan', alt_zh='马朵三；马尕三',
        nen='An akhund of Bayan Rong from Hezhou; led the Xining Hui from 1862; died of illness (1869)', nzh='巴燕戎格阿訇，祖籍河州；1862年起率西宁回民；1869年病故')
    add(XIN, 'Ma Guiyuan', '马桂源', 1869, 1872, title='title.chieftain', src=SRC_X, alt_en='Acting prefect of Xining', alt_zh='署西宁知府',
        nen='Acting prefect of Xining with his brother Ma Benyuan as regional commander; put to death after surrendering through Ma Zhan\'ao (1873)',
        nzh='署西宁知府，其兄马本源为西宁镇总兵；经马占鳌投降后伏诛（1873年）')
    hui_attrs(XIN, [(1862, 1872)], SRC_X, 'Islam of the Hui and Salar of Xining', '西宁回、撒拉民之伊斯兰教')
    attr(XIN, 'government_type', 'gov.military', '', 1862, 1872, cert='disputed', src=SRC_X)
    attr(XIN, 'capital', 'place.xiping_xining', 'seat', 1862, 1872, src=SRC_X, nen='The Xining country; the prefectural city itself stayed in Qing hands',
         nzh='西宁一带；府城本身仍在清廷之手')
    d.add_relation(XIN, QING, 'split_from', start=1862, certainty='certain', source=SRC_X)
    d.add_relation(XIN, QING, 'merged_into', start=1872, certainty='certain', source=SRC_X, note_en='Taken by Liu Jintang (1872)', note_zh='为刘锦棠所克（1872年）')
    d.link_event(E_DUNGAN, XIN, 'party', 'start', source=SRC_X)
    ev('Liu Jintang\'s Xining campaign', '刘锦棠西宁之役', 'evt.war', 1872, 1872, [(XIN, 'party', 'end'), (QING, 'party')],
       'Liu Jintang fought through the Huangshui gorges to relieve the city and drove the Hui to Bayan Rong.', '刘锦棠转战湟水峡谷解西宁之围，逐回众至巴燕戎格。', src=SRC_X)
    M(ids(XIN)[0], 11, 1866, W + ';' + QSG[412], 0.4, 1866, 'Estimate at 1866: the Xining valley from Nianbo to Datong and Bayan Rong, without the '
      'prefectural city (about 11 thousand km²). Population: estimate.' + NO_CLIO, '1866年之估计：碾伯至大通、巴燕戎格之西宁河谷，不含府城（约1.1万平方公里）。人口：估计。'
      + NO_CLIOZ)
    rate(XIN, [dict(
        econ=C_('Farming of the Huangshui valley and the Tibet trade.', '湟水河谷农耕与藏地贸易。'),
        mil=C_('Held the valley ten years; besieged the city.', '据河谷十年；围府城。'),
        cult=C_('No lasting works.', '无传世之作。'),
        tech=C_('Forts and muskets.', '堡寨与鸟枪。'),
        gov=C_('Hui chiefs holding the court\'s own offices.', '回民首领兼受朝廷官职。'),
        soc=C_('Hui and Salar beside a Han city.', '回、撒拉民与汉城相邻。'))])

# ================================================================== 6. Taiwan (Dai Chaochun), 1862–1864
SRC_D = ZW + ';' + QSG[21]
place('place.changhua', 'Changhua', '彰化', 'Changhua', '彰化', 'The county city of Changhua, taken by the Heaven and Earth Society (1862) and retaken '
      '(1863).', '彰化县城，天地会所陷（1862年），1863年收复。', 'Changhua', country='TWN', src=SRC_D)
DAI = newp('daichaochun', fields={'name_en': 'Taiwan', 'name_zh': '台湾', 'qualifier_en': 'Dai Chaochun', 'qualifier_zh': '戴潮春',
                                  'founder_en': 'Dai Chaochun', 'founder_zh': '戴潮春', 'enwiki': ''}, codes='TWN',
    spans=[{'start': 1862, 'end': 1864, 'certainty': 'certain', 'source': SRC_D,
            'note_en': 'From 1862: Dai Chaochun (Dai Wansheng) of Sizhangli, a former clerk of the Northern Taiwan brigade, had turned his family\'s '
                       'militia into a Heaven and Earth Society lodge of over ten thousand members; when the intendant Kong Zhaoci came to Changhua to '
                       'suppress the societies, the society rose and "the Taiwan society bandits took Changhua" (Qing shi gao ch. 21: Tongzhi 1, '
                       'April 1862). Dai styled himself the Eastern King and made Lin Richeng, Chen Nong and Hong Cong the Southern, Western and '
                       'Northern Kings, with generals and offices, "as a state of its own", holding almost all central Taiwan from Dajia to Jiayi '
                       '(zhwiki "戴潮春事件"); the rebels took Douliu (November 1862, ch. 21) and the Qing commander Lin Xiangrong killed himself. '
                       'Ends 1864: Lin Wencha and Ding Yuejian landed with the Fujian army; Changhua was retaken (1 December 1863; ch. 21: "Changhua '
                       'recovered, both roads of Taiwan pacified", twelfth month of Tongzhi 2), Douliu fell (15 January 1864) and Dai, giving himself '
                       'up, was beheaded ("the Changhua rebel chief Dai Wansheng put to death", ch. 21: first month of Tongzhi 3). Nominal end: 1865 '
                       '(Lin Richeng\'s and Hong Cong\'s bands; "Taiwan cleared", fourth month of Tongzhi 4). Twenty months with royal titles and '
                       'offices over central Taiwan (I3; S107 rule; no era name). Labelled "Taiwan (Dai Chaochun)" as Lin Shuangwen\'s regime; no '
                       'enwiki article. Evidence tier A (I4 v1.24): first contemporary record 1862 (the Qing memorials; Lin Hao\'s Dong\'an jilüe).',
            'note_zh': '1862年起：四张犁戴潮春（戴万生），原北路协稿识，以家族团练改组天地会，会众逾万；台湾道孔昭慈至彰化查办会党，会众遂起，“台湾会匪陷彰化”（《清史稿》卷二十一：'
                       '同治元年，1862年4月）。戴潮春自封东王，封林日成、陈弄、洪欉为南王、西王、北王，设大将军等官，“俨然自成一国”，据北至大甲、南至嘉义之台湾中部几全境（中文维基'
                       '“戴潮春事件”）；1862年11月陷斗六门（卷二十一），台湾镇总兵林向荣自尽。1864年而止：林文察、丁曰健率闽军渡台，1863年12月1日复彰化（卷二十一：“复彰化，台湾两路'
                       '贼平”，同治二年十二月），1864年1月15日克斗六，戴潮春出降被斩（“彰化匪首戴万生伏诛”，卷二十一：同治三年正月）。名义终止：1865年（林日成、洪欉余部；同治四年四月'
                       '“台湾肃清”）。以王号、官属据台湾中部二十个月（I3；S107规则；无年号）。标作“台湾（戴潮春）”，同林爽文；无英文维基条目。证据等级A（I4 v1.24）：最早同时代'
                       '记载为1862年（清廷奏报；林豪《东瀛纪事》）。'}],
    phases=[P(1862, 1864, 'Dai Chaochun\'s kingdoms', '戴潮春称王时期',
              'Short phase: the whole polity, from the taking of Changhua (1862) to Dai Chaochun\'s death (1864).', '短阶段：即整个政权，自陷彰化（1862年）至戴潮春死（1864年）。')],
    src=SRC_D, reason='Taiwan (Dai Chaochun) 1862–1864, Qing holders of territory without era names (G5e)')
add(DAI, 'Dai Chaochun', '戴潮春', 1862, 1864, title='title.king_wang', src=SRC_D, alt_en='Eastern King; Dai Wansheng', alt_zh='东王；戴万生',
    nen='A landlord of Sizhangli of Zhangzhou descent and head of the Heaven and Earth Society of Changhua; gave himself up and was beheaded (January '
    '1864)', nzh='四张犁地主，漳州籍，彰化天地会首领；1864年1月出降被斩')
qing_attrs(DAI, 1862, 1864, SRC_D, 'The Heaven and Earth Society\'s oaths', '天地会盟誓',
           lang_extra=('lang.min_chinese', 'Hokkien, spoken by the Zhangzhou settlers who made up most of the rebels', '漳州籍移民所操闽南语，为起事者之大宗'))
attr(DAI, 'government_type', 'gov.military', '', 1862, 1864, cert='probable', src=SRC_D, nen='Four kings of a society league over the militia chiefs of '
     'central Taiwan', nzh='会党四王统台湾中部诸股首')
attr(DAI, 'capital', 'place.changhua', 'seat', 1862, 1863, src=SRC_D, nen='Changhua (Dai\'s home base Sizhangli near Taichung)', nzh='彰化（戴之根据地四张犁在今台中）')
d.add_relation(DAI, QING, 'split_from', start=1862, certainty='certain', source=SRC_D, note_en='The Changhua rising (1862)', note_zh='彰化起事（1862年）')
d.add_relation(DAI, QING, 'merged_into', start=1864, certainty='certain', source=SRC_D, note_en='Suppressed by Lin Wencha and Ding Yuejian (1864)',
               note_zh='为林文察、丁曰健所平（1864年）')
ev('Dai Chaochun incident', '戴潮春事件', 'evt.revolt', 1862, 1865, [(DAI, 'party', 'start'), (QING, 'party')],
   'The longest of the great Taiwan risings of the Qing: the Heaven and Earth Society and some three hundred militia chiefs of central Taiwan against '
   'the Qing, the Lin of Wufeng and the Quanzhou and Hakka villages.', '清代台湾历时最久之民变：天地会与台湾中部三百余股首，对抗清军、雾峰林家及泉籍、客家庄。',
   src=SRC_D)
ev('Capture of Dai Chaochun', '戴潮春伏诛', 'evt.war', 1864, 1864, [(DAI, 'party', 'end'), (QING, 'party')],
   'After the loss of Changhua and Douliu, Dai Chaochun gave himself up to Ding Yuejian and was beheaded.', '彰化、斗六失守后，戴潮春向丁曰健出降，被斩。', src=SRC_D)
M(ids(DAI)[0], 5, 1863, W + ';' + QSG[21], 0.5, 1863,
  'Estimate at 1863: the Changhua plain and the Taichung basin from Dajia to Douliu (about 5 thousand km²). Population: estimate.' + NO_CLIO,
  '1863年之估计：大甲至斗六之彰化平原与台中盆地（约5000平方公里）。人口：估计。' + NO_CLIOZ)
rate(DAI, [dict(
    econ=D_('Rice exports to Fujian cut; prices soared on both sides of the strait.', '米谷输闽断绝；两岸米价腾贵。'),
    mil=C_('Took Changhua and Douliu; held central Taiwan twenty months.', '陷彰化、斗六；据台湾中部二十个月。'),
    cult=C_('Society oaths; no lasting works.', '会党盟誓；无传世之作。'),
    tech=TECH_QING,
    gov=C_('Four kings over a league of militia chiefs.', '四王统股首之联合。'),
    soc=D_('Feuds of Zhangzhou settlers against Quanzhou and Hakka villages.', '漳籍与泉籍、客家庄互斗。'))])

# ================================================================== 7. Xingyi (Zhang Lingxiang), 1862–1872 (D4)
SRC_G = ZW + ';' + QSG[21] + ';' + QSG[22]
G_EN = ('Zhang Lingxiang, a boxing master of Panxian, and Ma Hetu raised the Hui of Dapopu (eleventh month of 1858) and took Yizikong; the Hui, Han, '
        'Miao, Buyei and Yi of Anlong, Xingren, Zhenfeng and Qinglong joined them, and by 1862 they had taken eight county seats of Xingyi '
        '(Panxian, Pu\'an, Qinglong, Xingren, Zhenfeng, Anlong, Ceheng, Xingyi). Jin Wanzhao, a Jahriyya akhund of Yunnan sent by Cen Yuying to '
        'pacify them, joined them at Xincheng (Xingren) (1861–1862); they set up a joint government under Jin as chief akhund and "grand '
        'administrator" (经略大臣) with Zhang and Ma as marshals, a Lixian bureau, ordinances on equality of peoples and protection of merchants, and '
        'the remission of levies (zhwiki "张凌翔", "马河图", "金万照"); the annals record "the Guizhou Hui bandits took Annan and Xingyi" (second month '
        'of Tongzhi 2, 1863, Qing shi gao ch. 21) and Xingyi taken and lost again (1866, 1868; ch. 21, 22). Zhang and Ma were killed breaking out of '
        'Xingyi (twenty-eighth day of the eleventh month of Tongzhi 3, January 1865); Jin held Xincheng with the White Banner Hui until it fell '
        '(ninth month of Tongzhi 11, 1872) and was put to death at Guiyang.')
G_ZH = ('盘县拳师张凌翔与马河图于1858年十一月率大坡铺回民起事，陷亦资孔；安龙、兴仁、贞丰、晴隆回、汉、苗、布依、彝各族响应，至1862年先后陷兴义府属盘县、普安、晴隆、兴仁、贞丰、安龙、'
        '册亨、兴义八城。云南哲赫忍耶阿訇金万照奉岑毓英之命往抚，至新城（兴仁）与之合（1861—1862年），共建临时政权：金为首席掌教、称经略大臣，张、马为元帅，设黎贤局，颁民族平等、'
        '保护行商之条例，免苛捐（中文维基“张凌翔”“马河图”“金万照”）；《清史稿》卷二十一载“贵州回匪陷安南、兴义”（同治二年二月），兴义1866、1868年复陷复失（卷二十一、二十二）。'
        '张、马于同治三年十一月二十八日（1865年1月）突围兴义阵亡；金万照率白旗回军据新城，至同治十一年九月（1872年）城陷，解贵阳处死。')
if SW['D4'] == 'a':
    place('place.xincheng_gz', 'Xincheng', '新城', 'Xingren', '兴仁', 'Xincheng (Xingren), seat of the Hui government of south-west Guizhou (1862–1872).',
          '新城（兴仁），黔西南回民政权之驻地（1862—1872年）。', 'Xingren', src=SRC_G)
    GZ = newp('xingyi', fields={'name_en': 'Xingyi', 'name_zh': '兴义', 'qualifier_en': 'Zhang Lingxiang', 'qualifier_zh': '张凌翔',
                                'founder_en': 'Zhang Lingxiang', 'founder_zh': '张凌翔', 'enwiki': ''},
        spans=[{'start': 1862, 'end': 1872, 'certainty': 'disputed', 'source': SRC_G,
                'note_en': 'From 1862 (S122 D4 a): ' + G_EN + ' Counted from the joint government of 1862 under the I1 control rule (S114 D4 a): a '
                           'council with its own offices and ordinances ruling the county seats of a prefecture for ten years. Nominal start: 1858 '
                           '(the Dapopu rising). Ends 1872. Labelled "Xingyi (Zhang Lingxiang)" after the prefecture and the founder; no enwiki '
                           'article. Evidence tier A (I4 v1.24): first contemporary record 1858 (the Guizhou memorials).',
                'note_zh': '1862年起（S122 D4 a）：' + G_ZH + '依I1控制规则（S114 D4 a），自1862年联合政权起计：有官署条例，治一府诸城十年。名义起始：1858年（大坡铺起事）。'
                           '1872年而止。标作“兴义（张凌翔）”，取府名与首倡者；无英文维基条目。证据等级A（I4 v1.24）：最早同时代记载为1858年（贵州奏报）。'}],
        phases=[P(1862, 1865, 'Joint government of the three leaders', '三首领联合政权时期',
                  'Short phase: from the joint government at Xincheng (1862) to the deaths of Zhang Lingxiang and Ma Hetu at Xingyi (1865).',
                  '短阶段：自新城联合政权（1862年）至张凌翔、马河图死于兴义（1865年）。'),
                P(1865, 1872, 'Jin Wanzhao at Xincheng', '金万照据新城时期',
                  'Short phase: a change of rulers, from the fall of Xingyi (1865) to the fall of Xincheng (1872).', '短阶段：首领更易，自兴义陷落（1865年）至新城陷落（1872年）。')],
        src=SRC_G, reason='Xingyi (Zhang Lingxiang) 1862–1872, Qing holders of territory without era names (G5e; S122 D4 a)')
    add(GZ, 'Jin Wanzhao', '金万照', 1862, 1872, title='title.leader', src=SRC_G, alt_en='Chief akhund; grand administrator', alt_zh='首席掌教；经略大臣',
        nen='A Jahriyya akhund of Chengjiang in Yunnan (1838–1872), head of the joint government; put to death at Guiyang after the fall of Xincheng (1872)',
        nzh='云南澄江哲赫忍耶阿訇（1838—1872年），联合政权之首；新城陷后解贵阳处死（1872年）')
    add(GZ, 'Zhang Lingxiang', '张凌翔', 1862, 1865, title='title.dayuanshuai', role='effective_ruler', src=SRC_G, alt_en='Marshal', alt_zh='元帅',
        nen='A boxing master of Panxian who raised the Dapopu Hui (1858); killed breaking out of Xingyi (January 1865)', nzh='盘县拳师，1858年起大坡铺回民；1865年1月突围兴义阵亡')
    add(GZ, 'Ma Hetu', '马河图', 1862, 1865, title='title.dayuanshuai', role='effective_ruler', src=SRC_G, alt_en='Marshal; the Third Marshal', alt_zh='元帅；三帅主',
        nen='Co-founder of the Dapopu rising; killed with Zhang Lingxiang (January 1865)', nzh='大坡铺起事之共同首领；与张凌翔同死（1865年1月）')
    hui_attrs(GZ, [(1862, 1872)], SRC_G, 'Islam of the Hui; Jin Wanzhao was a Jahriyya akhund', '回民之伊斯兰教；金万照为哲赫忍耶阿訇')
    attr(GZ, 'government_type', 'gov.military', '', 1862, 1872, cert='disputed', src=SRC_G, nen='A council of the chief akhund and the marshals with its '
         'own bureau and ordinances', nzh='首席掌教与诸元帅之联合，自设局署、条例')
    attr(GZ, 'capital', 'place.xincheng_gz', 'seat', 1862, 1872, src=SRC_G, nen='Xincheng (Xingren)', nzh='新城（兴仁）')
    d.add_relation(GZ, QING, 'split_from', start=1862, certainty='certain', source=SRC_G)
    d.add_relation(GZ, QING, 'merged_into', start=1872, certainty='certain', source=SRC_G, note_en='Xincheng taken (1872)', note_zh='新城陷（1872年）')
    ev('Fall of Xingyi (1865)', '兴义之役（1864—1865年）', 'evt.siege', 1864, 1865, [(GZ, 'party', 'phase'), (QING, 'party')],
       'After his commander Ma Zhong went over to the Qing, Zhang Lingxiang and Ma Hetu held Xingyi a month and were killed breaking out.',
       '其部将马忠降清，张凌翔、马河图拒守兴义月余，突围阵亡。', src=SRC_G)
    ev('Fall of Xincheng (1872)', '新城之役（1872年）', 'evt.siege', 1872, 1872, [(GZ, 'party', 'end'), (QING, 'party')],
       'Zhou Dawu\'s Hunan troops took Xincheng; Jin Wanzhao gave himself up to spare the town and was put to death at Guiyang.',
       '周达武湘军克新城；金万照只身赴敌以全城中军民，解贵阳处死。', src=SRC_G)
    phg = ids(GZ)
    M(phg[0], 15, 1863, W + ';' + QSG[21], 0.6, 1863, 'Estimate at 1863: the eight county seats of Xingyi prefecture with their country (about 15 '
      'thousand km²). Population: estimate.' + NO_CLIO, '1863年之估计：兴义府属八城及其乡野（约1.5万平方公里）。人口：估计。' + NO_CLIOZ)
    M(phg[1], 4, 1868, W + ';' + QSG[22], 0.2, 1868, 'Estimate at 1868: Xincheng and the neighbouring country (about 4 thousand km²). Population: '
      'estimate.' + NO_CLIO, '1868年之估计：新城及邻近乡野（约4000平方公里）。人口：估计。' + NO_CLIOZ)
    G_G = dict(econ=D_('War economy of a ruined prefecture; levies remitted.', '残破之府之战时经济；免苛捐。'),
               mil=C_('Took eight county seats; held Xincheng ten years.', '陷八城；据新城十年。'),
               cult=C_('No lasting works.', '无传世之作。'), tech=TECH_QING,
               gov=C_('A council of akhund and marshals with ordinances.', '掌教与元帅之联合，颁条例。'),
               soc=C_('Hui with Han, Miao, Buyei and Yi allies; equality decreed.', '回民与汉、苗、布依、彝联合；宣示民族平等。'))
    rate(GZ, [G_G, dict(G_G, mil=C_('Held Xincheng seven more years against the Hunan army.', '据新城又七年抗湘军。'))])
else:
    X(name_en='Xingyi under Zhang Lingxiang and Jin Wanzhao', name_zh='张凌翔、金万照据兴义', start=1858, end=1872, outcome='i3', related_polity_id=QING,
      source=SRC_G, reason_en='S122 D4 b. ' + G_EN + ' The county seats were taken and lost again (Xingyi 1863, 1866, 1868), so no stable territory '
      'was held for a year (I3).', reason_zh='S122 D4 b。' + G_ZH + '诸城屡陷屡失（兴义1863、1866、1868年），未据稳定之地一年（I3）。')

# ================================================================== 8. Kokonor (Tsogtu Khong Tayiji), 1634–1637 (D5)
SRC_K = 'enwiki;zhwiki;rudn_khoshut'
if SW['D5'] == 'a':
    place('place.kokonor', 'Kokonor', '青海', 'Qinghai Lake', '青海湖', 'The pastures round Kokonor (Qinghai Lake), Tsogtu Khong Tayiji\'s camp (1634–1637); '
          'the point is that of the lake.', '青海湖周之牧地，绰克图台吉之营（1634—1637年）；坐标取青海湖。', '~Qinghai Lake', src=SRC_K)
    KOK = newp('kokonor', fields={'name_en': 'Kokonor', 'name_zh': '青海', 'qualifier_en': 'Tsogtu Khong Tayiji', 'qualifier_zh': '绰克图台吉',
                                  'founder_en': 'Tsogtu Khong Tayiji', 'founder_zh': '绰克图台吉', 'enwiki': ''},
        spans=[{'start': 1634, 'end': 1637, 'start_precision': 'circa', 'certainty': 'probable', 'source': SRC_K,
                'note_en': 'From c. 1634 (S122 D5 a; X0182 retired): Tsogtu Khong Tayiji (Choghtu, 1581–1637), a Khalkha noble of the Tuul and patron '
                           'of the Karma Kagyu, followed Ligdan Khan towards Tibet; when Ligdan died (1634) he went on alone, conquered the Tümed of '
                           'Kokonor and moved his camp there (enwiki "Choghtu Khong Tayiji"; zhwiki dates his entry into Qinghai 1632). From Kokonor he '
                           'sent his son Arslan with an army into central Tibet for the Tsang king and the Karmapa (1635); Arslan turned to the Gelug '
                           'and was killed on his father\'s order. Ends 1637: at the Gelug\'s call Güshi Khan of the Khoshut and the Dzungars came to '
                           'Kokonor (1636) and destroyed Tsogtu\'s army in the Battle of the Bloody Hills (early 1637), killing him (E00651). About three '
                           'years of a prince\'s own ulus with its army, pastures and foreign war after the khagan\'s death (I1; I3; S114 D4 a). The '
                           'Gelug histories make him a villain, the Mongolian tradition a hero (the film of 1945). Labelled "Kokonor (Tsogtu Khong '
                           'Tayiji)"; enwiki is his biography, so no Wikidata is set. Evidence tier A (I4 v1.24): first contemporary record 1621 (his '
                           'rock inscription on the Tuul) and the Fifth Dalai Lama\'s works.' + NONE_READ,
                'note_zh': '约1634年起（S122 D5 a；X0182退役）：绰克图台吉（1581—1637年），喀尔喀图勒河诺颜，噶玛噶举派之施主，随林丹汗西进图藏；1634年林丹汗死，独行其事，'
                           '征服青海土默特部，移牧其地（英文维基“Choghtu Khong Tayiji”；中文维基系其入青海于1632年）。自青海遣子阿尔斯兰率军入卫藏助藏巴汗与噶玛巴（1635年）；阿尔斯兰'
                           '转投格鲁派，为其父下令所杀。1637年而止：应格鲁派之请，和硕特固始汗与准噶尔部至青海（1636年），血山之战（1637年初）尽歼绰克图台吉之军，杀之（E00651）。'
                           '可汗死后约三年，自有兀鲁思、军队、牧地与对外战事（I1；I3；S114 D4 a）。格鲁派史书视之为恶人，蒙古传统则奉为英雄（1945年电影）。标作“青海（绰克图台吉）”；'
                           '英文维基为其传记，故不设Wikidata。证据等级A（I4 v1.24）：最早同时代记载为1621年（图勒河摩崖诗刻）及五世达赖喇嘛之著作。' + NONE_READ_ZH}],
        phases=[P(1634, 1637, 'Tsogtu Khong Tayiji at Kokonor', '绰克图台吉据青海时期',
                  'Short phase: the whole polity, from the conquest of the Kokonor Tümed (c. 1634) to Tsogtu\'s death (1637).',
                  '短阶段：即整个政权，自征服青海土默特（约1634年）至绰克图台吉之死（1637年）。')],
        src=SRC_K, reason='Kokonor (Tsogtu Khong Tayiji) c. 1634–1637, the last G5 leftover (X0182; S122 D5 a)')
    add(KOK, 'Tsogtu Khong Tayiji', '绰克图台吉', 1634, 1637, title='title.khong_tayiji', sp='circa', src=SRC_K, alt_en='Choghtu; Tümengken',
        alt_zh='朝克图；图蒙肯', nen='A great-grandson of Geresenje (1581–1637), poet and builder of the White Castle on the Tuul; killed by Güshi Khan (1637)',
        nzh='格哷森札曾孙（1581—1637年），诗人，于图勒河建白城；为固始汗所杀（1637年）')
    attr(KOK, 'ethnic_group', 'eth.mongol', 'ruling', 1634, 1637, src=SRC_K, nen='Khalkha Mongols', nzh='喀尔喀蒙古')
    attr(KOK, 'language', 'lang.mongolian', 'official', 1634, 1637, src=SRC_K)
    attr(KOK, 'religion', 'rel.vajrayana_buddhism', 'official', 1634, 1637, src=SRC_K, nen='Patron of the Karma Kagyu against the Gelug',
         nzh='噶玛噶举派之施主，与格鲁派相抗')
    attr(KOK, 'government_type', 'gov.confed.tribal', '', 1634, 1637, cert='probable', src=SRC_K, nen='A Chinggisid prince over his own and the conquered '
         'Tümed bands', nzh='黄金家族诺颜统其本部及所征服之土默特诸部')
    attr(KOK, 'capital', 'place.kokonor', 'seat', 1634, 1637, src=SRC_K, nen='The camp at Kokonor', nzh='青海湖之营地')
    d.add_relation(KOK, NYUAN, 'split_from', start=1634, certainty='probable', source=SRC_K, note_en='Ligdan Khan\'s ally, going on alone after his death',
                   note_zh='林丹汗之盟友，汗死后独行其事')
    d.add_relation(KOK, KHOSHUT, 'merged_into', start=1637, certainty='certain', source=SRC_K, note_en='Kokonor taken by Güshi Khan (1637)',
                   note_zh='青海为固始汗所取（1637年）')
    ev('Tsogtu Khong Tayiji\'s conquest of Kokonor', '绰克图台吉征服青海', 'evt.invasion', 1634, 1634, [(KOK, 'party', 'start')],
       'Tsogtu Khong Tayiji conquered the Tümed of Kokonor and moved his camp there after Ligdan Khan\'s death.', '林丹汗死后，绰克图台吉征服青海土默特，移营其地。',
       src=SRC_K)
    ev('Arslan\'s campaign in Tibet', '阿尔斯兰入藏', 'evt.war', 1635, 1635, [(KOK, 'party'), ('P00803', 'affected')],
       'Tsogtu sent his son Arslan into central Tibet for the Tsang king and the Karmapa; Arslan went over to the Gelug and was killed on his father\'s '
       'order.', '绰克图台吉遣子阿尔斯兰入卫藏助藏巴汗与噶玛巴；阿尔斯兰转投格鲁派，为其父下令所杀。', src=SRC_K)
    d.link_event(E_BLOODY_HILLS, KOK, 'party', 'end', source=SRC_K)
    M(ids(KOK)[0], 60, 1635, SRC_K, 0.05, 1635, 'Estimate at 1635: the Kokonor pastures round the lake (about 60 thousand km²). Population: estimate, '
      'Tsogtu\'s Khalkha and the conquered Tümed.' + NO_CLIO, '1635年之估计：青海湖周之牧地（约6万平方公里）。人口：估计，绰克图之喀尔喀部与所征服之土默特。' + NO_CLIOZ)
    rate(KOK, [dict(
        econ=C_('Pastoral herding of the Kokonor grasslands.', '青海草原之游牧。'),
        mil=C_('Conquered the Kokonor Tümed and sent an army to Tibet.', '征服青海土默特，遣军入藏。'),
        cult=C_('Tsogtu\'s poem on the Tuul rock; patronage of the Karma Kagyu.', '绰克图之摩崖诗；护持噶玛噶举派。'),
        tech=C_('The ordinary steppe arms of the time.', '其时草原通行之兵器。'),
        gov=C_('A Chinggisid prince with his son as commander.', '黄金家族诺颜以子为将。'),
        soc=C_('Khalkha and Tümed herders under a migrant prince.', '迁徙诺颜治下之喀尔喀、土默特牧民。'))])
    d.delete_exclusion('X0182', reason='S122 D5 a: Tsogtu Khong Tayiji added as Kokonor (Tsogtu Khong Tayiji) c. 1634–1637', source=SRC_K)
    d.t['retired_ids'][-1]['reason_zh'] = 'S122 D5 a：绰克图台吉立为“青海（绰克图台吉）”，约1634—1637年'

# ================================================================== 9. Records
X(name_en='Jahangir Khoja\'s Kashgar', name_zh='张格尔据喀什噶尔', start=1826, end=1827, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[17],
  reason_en='Jahangir, of the Afaqi khojas, entered from Kokand with Kyrgyz and Kokandi help, took Khotan (seventh month of Daoguang 6, 1826), Kashgar, '
            'Yengisar and Yarkand (eighth month; the councillor Qingxiang killed) and was driven out when Changling retook Kashgar (fourth month of '
            'Daoguang 7, 1827; Qing shi gao ch. 17); captured (first month of 1828) and put to death in Beijing. About eight months of held territory '
            '(I3).',
  reason_zh='白山派和卓张格尔借浩罕、布鲁特之助入境，陷和阗（道光六年七月，1826年）、喀什噶尔、英吉沙尔、叶尔羌（八月；参赞大臣庆祥死之），长龄复喀什噶尔后遁去（道光七年四月，'
            '1827年；《清史稿》卷十七）；1828年正月被擒，解京磔死。据地约八个月（I3）。')
X(name_en='Yusuf Khoja\'s invasion', name_zh='玉素普和卓之乱', start=1830, end=1830, outcome='i3', related_polity_id=QING, source=W + ';' + QSG[17],
  reason_en='Jahangir\'s brother Yusuf, sent by the khan of Kokand, entered Kashgar with Andijani troops and besieged the Qing forts (ninth month of '
            'Daoguang 10, 1830); "the bandits of Kashgar and Yengisar are pacified" (twelfth month; Qing shi gao ch. 17): about three months (I3).',
  reason_zh='张格尔之兄玉素普奉浩罕汗之命率安集延兵入喀什噶尔，围清军城（道光十年九月，1830年）；“喀什噶尔、英吉沙尔回匪平”（十二月；《清史稿》卷十七）：约三个月（I3）。')
X(name_en='Seven Khojas\' invasion', name_zh='七和卓之乱', start=1847, end=1847, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='Katta Tura (Muhammad Emin), Wali Khan and other Afaqi khojas from Kokand took the Muslim city of Kashgar and besieged the Han city and '
            'Yengisar (eighth month of 1847); defeated near Yengisar, they fled back to Kokand after about three months (zhwiki "七和卓之乱") (I3).'
            + NONE_READ,
  reason_zh='卡塔条勒（迈买的明）、倭里罕等白山派和卓自浩罕入，陷喀什噶尔回城，围汉城及英吉沙尔（1847年八月）；于英吉沙尔附近被击溃，约三个月后逃回浩罕（中文维基“七和卓之乱”）（I3）。'
            + NONE_READ_ZH)
X(name_en='Wali Khan\'s Kashgar', name_zh='倭里罕据喀什噶尔', start=1857, end=1857, outcome='i3', related_polity_id=QING, source=W,
  reason_en='Wali Khan took the Muslim city of Kashgar (1857), ruled it by terror (the tower of skulls) and failed before the Han city and Yarkand; '
            'driven out by Qingying\'s relief army after about four months (zhwiki "倭里罕"; enwiki "Jahangir Khoja", see also) (I3).' + NONE_READ,
  reason_zh='倭里罕陷喀什噶尔回城（1857年），残暴（筑人头塔），攻汉城、叶尔羌不下；约四个月后为庆英援军所逐（中文维基“倭里罕”）（I3）。' + NONE_READ_ZH)
X(name_en='Li Wenxue\'s Ailao mountains', name_zh='李文学据哀牢山', start=1856, end=1874, outcome='i5_v3', related_polity_id=PINGNAN, source=ZW,
  reason_en='The Yi leader Li Wenxue rose in the Ailao mountains (1856) as "Generalissimo of the Yi" with his own headquarters, redistributed land and '
            'held some ten counties round Midi; he joined Du Wenxiu, took the office of Grand Commissioner (大司藩) from Dali and marched to its relief '
            '(1872), and was captured and killed (1874) (zhwiki "李文学"). A dependency of Pingnan Guo that fought as its ally, not on its own '
            '(I5 V3); the main narrative (Xia Zhengyin, Ailao yixiong liezhuan) is suspected to be a forgery.' + NONE_READ,
  reason_zh='彝族李文学于哀牢山起事（1856年），称“彝家兵马大元帅”，设帅府，分田，据密滴周围十余州县；与杜文秀联合，受大理“大司藩”之职，1872年驰援大理，1874年被擒杀'
            '（中文维基“李文学”）。为平南国之附属，以盟军作战，未自主对外行动（I5 V3）；主要叙事（夏正寅《哀牢夷雄列传》）或疑伪作。' + NONE_READ_ZH)
X(name_en='Jiang Yingfang\'s Tianzhu', name_zh='姜映芳据天柱', start=1862, end=1862, outcome='i3', related_polity_id=QING, source=ZW + ';' + QSG[21],
  reason_en='The Dong leader Jiang Yingfang, styled "King Dingping who destroys the Qing and restores the Ming", took Tianzhu (fifth month of 1862; '
            '"the bandits took Tianzhu", Qing shi gao ch. 21, sixth month) and lost it in the intercalary eighth month ("the Guizhou army retook '
            'Tianzhu and Qiongshui", ibid.); captured and killed at Tongren (eleventh month of 1862): about three months (I3).',
  reason_zh='侗族姜映芳称“奉天伐暴灭清复明统领义师定平王”，陷天柱（1862年五月；《清史稿》卷二十一，六月“贼匪陷天柱”），闰八月“黔军复天柱、邛水”（同卷）；十一月于铜仁被杀：'
            '约三个月（I3）。')
X(name_en='Pan Mingjie\'s Miao of Guiding', name_zh='潘名杰贵定苗民', start=1855, end=1868, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='The Miao brothers Pan Mingjie and Pan Mingde rose at Haba on the Guiding border (1855) and, with Taiping and sect bands, took Longli, '
            'Guiding, Dingfan, Changzhai, Qingzhen and Xiuwen (1860) and besieged Guiyang (1863); the towns were held for months and retaken, and '
            'Pan surrendered (1868) (zhwiki "潘名杰"). A raiding band without a held territory (I3).' + NONE_READ,
  reason_zh='苗族潘名杰、潘名德兄弟于贵定边哈坝芒起事（1855年），与太平军、号军先后陷龙里、贵定、定番、长寨、清镇、修文（1860年），围贵阳（1863年）；诸城据数月即失，'
            '1868年降清（中文维基“潘名杰”）。无据守之地之流动之众（I3）。' + NONE_READ_ZH)
X(name_en='Yang Yuanbao\'s rising', name_zh='杨元保起事', start=1854, end=1854, outcome='i3', related_polity_id=QING, source=ZW,
  reason_en='The Buyei Yang Yuanbao of Dushan rose with the Heaven and Earth Society (second month of 1854), took Libo and Datang and besieged '
            'Dushan; captured on Xili mountain (fourth month) and put to death at Guiyang: about three months, the first of the Guizhou risings '
            '(zhwiki "杨元保") (I3).' + NONE_READ,
  reason_zh='独山布依族杨元保随天地会起事（1854年二月），陷荔波、大塘，围独山；四月于昔里山被擒，解贵阳处死：约三个月，为贵州诸起事之始（中文维基“杨元保”）（I3）。' + NONE_READ_ZH)
X(name_en='Nian league (Zhang Lexing)', name_zh='捻军（张乐行）', start=1855, end=1868, outcome='non_polity', related_polity_id=QING,
  source=W + ';' + QSG[21],
  reason_en='The Nian bands of the Huaibei swore a league at Zhiheji (1855) with Zhang Lexing as league master styled "King of the Great Han", '
            'organised in five banners; they raided from their walled villages, took Taiping titles (1857; Zhang King Wo, 1860), lost Zhiheji to '
            'Senggerinchin (1863) and roved as the Eastern and Western Nian until 1868 (enwiki "Nian Rebellion"; zhwiki "张乐行"; "the Nian chief Zhang '
            'Luoxing", Qing shi gao ch. 21). A league of banner chiefs whose master held no government over the villages, and from 1857 an ally of '
            'the Taiping (I5 v1.12; the roving years fail I3).',
  reason_zh='淮北捻众于雉河集会盟（1855年），推张乐行为盟主，号“大汉明王”，立五旗；据圩寨四出，1857年受太平天国封号（张1860年封沃王），1863年雉河集为僧格林沁所破，此后分东、西捻'
            '流动至1868年（英文维基“Nian Rebellion”；中文维基“张乐行”；《清史稿》卷二十一“捻首张洛行”）。为旗主之同盟，盟主未治诸圩，1857年后为太平天国之盟军（I5 v1.12；流动之年不符I3）。')
X(name_en='Eighteen Great Battalions of the Shaanxi Hui', name_zh='陕回十八大营', start=1864, end=1869, outcome='non_polity', related_polity_id=QING,
  source=W + ';' + QSG[412],
  reason_en='The Shaanxi Hui driven from the Wei valley (1863–1864) formed eighteen battalions under separate commanders (Bai Yanhu, Ma Zhenghe and '
            'others) on the Dongzhiyuan plateau of eastern Gansu, "said to be two hundred thousand", and raided back into Shaanxi until Zuo Zongtang '
            'took Dongzhiyuan (1869; Qing shi gao ch. 412); then they fled to Jinjipu, Hezhou, Xining and Suzhou. An alliance of commanders without '
            'a head (I5 v1.12, as the Kuidong Thirteen Houses, X0200).',
  reason_zh='自渭河流域被逐之陕回（1863—1864年）于甘肃东部董志原分十八大营，各有首领（白彦虎、马正和等），“号二十万”，屡扰陕西，至1869年左宗棠下董志原（《清史稿》卷四百一十二）；'
            '其后分投金积堡、河州、西宁、肃州。无首之诸将同盟（I5 v1.12，同夔东十三家X0200）。')

d.save()
print('S122 new polities:', NEW, 'switches:', SW)
