"""S106 — S3-G01-G2b: East Asia gap-filling 220–617 (second part): the Tarim city-states.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S106-G01-G2b.md. Template: changes/S105_G01_G2a.py.

The Western Regions were a city-state system of more than thirty units at once under the Han (Han shu ch. 96: "thirty-six,
later more than fifty"), so I6 F1 applies and units pass only by the F3 hegemony route (S86 D4). After the Han the states
"swallowed one another; now there are twenty" (Weilüe, in Sanguozhi ch. 30), and the Wei shu counts sixteen in the 430s: the
system falls below the F1 threshold, so from the Wei period (c. 220) every Tarim state is tested on its own (I1–I4).

New polities (default switches): Shache (Yarkand, c. 25–61), Khotan (60–1006, dependency gaps 91–107 and 648–851), Kucha (c. 50–648,
gap 91–107), Shanshan (c. 61–445, gap 91–107), Shule (127–648), Yanqi (c. 220–448), Yanqi restored (c. 564–648) = 7 (P01472 onwards).
Exclusions: the Protectorate of the Western Regions (non_polity, C063), Jushi (i1, C112), Jushi Posterior (i4), Kabhanda (defer).

Switches (recommendation first; see the report for the tests):
  D1 Khotan 648–851: 'a' one polity with a dependency gap (Tang Four Garrisons, then Tibet; the Viśa kings stayed in place, §3.3a)
     | 'b' Khotan ends 648; the kingdom of 851–1006 is a new polity linked by restoration_of (an interruption over 25 years, §3.3).
  D2 Shanshan's start: 'a' c. 61, when it annexed four neighbours (I6 F3; 77 BCE as nominal start)
     | 'b' 77 BCE as screened in S86 (renamed Shanshan), with the Western Han protectorate (60 BCE–16) as a dependency gap.
  D3 Kucha's end: 'a' 648 (Ashina She'er's conquest; the Anxi protectorate moved to Kucha)
     | 'b' 658, with a gap 648–650 (Tang occupation) and a short span 650–658 (Helibushibi restored by Tang).
  D4 Shache (Yarkand): 'a' added c. 25–61 (I6 F3: Kang and Xian held the states east of the Pamirs for over 30 years)
     | 'b' filter (one of the Han-era Western Regions states).
  D5 Shule: 'a' added 127–648 (F3 from Chenpan; tested singly after the Han) | 'b' defer.
  D6 Yanqi: 'a' added c. 220–448, and the restored kingdom c. 564–648 as a second polity (§3.3) | 'b' defer (one record).
  D7 Jushi (Anterior): 'a' i1 (Han garrisons and installed kings; afterwards a client of the Chinese commanderies at Gaochang
     whose kings fought under Northern Wei command) | 'b' defer.

Run from the repo root:  python changes/S106_G01_G2b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S106_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')}
d = Data('.', session='S106')
W = 'enwiki;zhwiki'
EA = 'reg.east_asia'
(XIONGNU, WHAN, XIN, EHAN, KUSHAN, FLIANG, FQIN, NWEI, HEPH, GAOCHANG, WTURK, TANG, KKH, GUIYI) = (
    'P00120', 'P00124', 'P00144', 'P00147', 'P00148', 'P00170', 'P00180', 'P00190', 'P00211', 'P00219', 'P00264', 'P00266',
    'P00336', 'P00345')
HS, HHS, SGZ, JS, WS102 = 'hanshu96_ws', 'houhanshu88_ws', 'sanguozhi30_ws', 'jinshu97_ws', 'weishu102_ws'
ZS50, SS83, JTS, ZZ, BZ = 'zhoushu50_ws', 'suishu83_ws', 'jiutangshu198_ws', 'zztj_s106_ws', 'berzin_khotan'

WS_NOTE = 'Read in full in the built-in browser on 2026-11-10 (the web fetch tool cannot reach zh.wikisource)'
for args in [
        (HS, 'Ban Gu, Han shu (汉书), ch. 96a–b, Western Regions (西域传), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/漢書/卷096上',
         '2026-11-10', WS_NOTE + '; Loulan/Shanshan (77 BCE), Yarkand (65 BCE), Kucha, Yanqi, the Protector-General (60 BCE)'),
        (HHS, 'Fan Ye, Hou Hanshu (后汉书), ch. 88, Western Regions (西域传), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/後漢書/卷88',
         '2026-11-10', WS_NOTE + '; based on Ban Yong\'s report (c. 125): Yarkand under Kang and Xian, Khotan 60–175, Shule, Yanqi, Jushi'),
        (SGZ, 'Chen Shou, Sanguozhi (三国志), ch. 30, with Yu Huan\'s Weilüe (魏略·西戎传) in Pei Songzhi\'s commentary, read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/三國志/卷30', '2026-11-10', WS_NOTE + '; "now there are twenty" states; the dependants of Shanshan, Khotan, Kucha, Yanqi, Shule, Jushi Posterior'),
        (JS, 'Fang Xuanling et al., Jin shu (晋书), ch. 97, Yanqi and Kucha (焉耆、龟兹), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/晉書/卷097',
         '2026-11-10', WS_NOTE),
        (WS102, 'Wei Shou, Wei shu (魏书), ch. 102, Western Regions (西域), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/魏書/卷102',
         '2026-11-10', WS_NOTE + '; this chapter was lost and restored from Bei shi ch. 97; sixteen states in the 430s'),
        (ZS50, 'Linghu Defen, Zhou shu (周书), ch. 50, Yanqi, Kucha, Khotan (焉耆、龟兹、于阗), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/周書/卷50',
         '2026-11-10', WS_NOTE),
        (SS83, 'Wei Zheng et al., Sui shu (隋书), ch. 83, Western Regions (西域), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/隋書/卷83',
         '2026-11-10', WS_NOTE),
        (JTS, 'Liu Xu et al., Jiu Tangshu (旧唐书), ch. 198, Western Rong (西戎: 焉耆, 龟兹, 疏勒, 于阗), read on Chinese Wikisource',
         'https://zh.wikisource.org/wiki/舊唐書/卷198', '2026-11-10', WS_NOTE),
        (ZZ, 'Sima Guang, Zizhi tongjian (资治通鉴), ch. 97, 105, 106, 124, 125, 199, read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/資治通鑑',
         '2026-11-10', WS_NOTE + '; Yanqi 345, Kucha 383–384, Shanshan 442–448, Khotan 445, Yanqi 448, Kucha and Khotan 648–650'),
        (BZ, 'Alexander Berzin, "Qarakhanid Campaign against Khotan", in The Historical Interaction between the Buddhist and Islamic Cultures before the Mongol Empire (Study Buddhism)',
         'https://studybuddhism.com/en/advanced-studies/history-culture/buddhism-islam-advanced/buddhist-muslim-interaction-later-abbasid-period/qarakhanid-campaign-against-khotan',
         '2026-11-10', 'Scholarly survey: Tibetan rule over Khotan from 790, independence 851, mission of 938, fall to Yusuf Qadir Khan 1006')]:
    d.add_source(*args)

# ------------------------------------------------------------------ vocabulary
for t in [dict(id='eth.saka', en='Saka', zh='塞人', parent='eth.iranian_peoples', level='people', req='Saka',
               note_en='Eastern Iranian people of the steppe and of Khotan, Kashgar and Yarkand in the Tarim basin', note_zh='东伊朗语民族，见于草原及塔里木盆地之于阗、疏勒、莎车'),
          dict(id='eth.tocharian', en='Tocharians', zh='吐火罗人', level='people', req='Tocharians',
               note_en='Speakers of the Tocharian languages in Kucha, Yanqi (Agni) and Turfan', note_zh='龟兹、焉耆、吐鲁番一带说吐火罗语之民族')]:
    req = t.pop('req')
    d.add_term('ethnic_groups', source='enwiki', **t)
    d.request_wikidata('ethnic_groups', t['id'], req)
for t in [dict(id='lang.khotanese', en='Khotanese', zh='于阗语', parent='lang.iranian', level='language', iso639_3='kho',
               note_en='Saka language of Khotan, written in Brahmi from the 5th–6th century (Old, Middle and Late Khotanese); Glottolog code not checked',
               note_zh='于阗之塞语，五至六世纪起以婆罗米文书写（古、中、晚期于阗语）；Glottolog代码未核'),
          dict(id='lang.tocharian', en='Tocharian', zh='吐火罗语族', parent='lang.indo_european', level='branch',
               note_en='Glottolog code not checked', note_zh='Glottolog代码未核'),
          dict(id='lang.tocharian_a', en='Tocharian A (Agnean)', zh='吐火罗语A（焉耆语）', parent='lang.tocharian', level='language', iso639_3='xto',
               note_en='The language of Yanqi (Agni) and Turfan; Glottolog code not checked', note_zh='焉耆、吐鲁番之语言；Glottolog代码未核'),
          dict(id='lang.tocharian_b', en='Tocharian B (Kuchean)', zh='吐火罗语B（龟兹语）', parent='lang.tocharian', level='language', iso639_3='txb',
               note_en='The language of Kucha; Glottolog code not checked', note_zh='龟兹之语言；Glottolog代码未核')]:
    d.add_term('languages', source='enwiki', **t)
PLACES = [dict(id='place.khotan', en='Khotan (Xicheng)', zh='于阗西城', modern_en='Hotan', modern_zh='和田', country='CHN',
               note_en='The royal city at Yotkan, west of modern Hotan; the point is that of Hotan (approximate).', note_zh='王城在今和田以西之约特干；坐标取今和田（近似）。', req='~Hotan'),
          dict(id='place.kucha', en='Kucha (Yancheng)', zh='龟兹延城', modern_en='Kuqa', modern_zh='库车', country='CHN',
               note_en='The royal city of Kucha, by modern Kuqa (Pilang ruins).', note_zh='龟兹王城，在今库车（皮朗古城）。', req='Kuqa'),
          dict(id='place.wuni', en='Wuni', zh='扜泥城', modern_en='Ruoqiang County', modern_zh='若羌县', country='CHN',
               note_en='The Shanshan capital, usually placed at Charkhlik (Ruoqiang); the point is that of Ruoqiang County (approximate).', note_zh='鄯善都城，一般定于若羌（卡克里克）；坐标取今若羌县（近似）。', req='~Ruoqiang County'),
          dict(id='place.shule', en='Shule', zh='疏勒城', modern_en='Kashgar', modern_zh='喀什', country='CHN',
               note_en='The royal city of Shule at modern Kashgar.', note_zh='疏勒王城，在今喀什。', req='Kashgar'),
          dict(id='place.yuanqu', en='Yuanqu', zh='员渠城', modern_en='Yanqi Hui Autonomous County', modern_zh='焉耆回族自治县', country='CHN',
               note_en='The Yanqi capital (later Nanhe), near modern Yanqi town (Karasahr); the point is that of the county (approximate).', note_zh='焉耆都城（后称南河城），在今焉耆镇附近；坐标取县（近似）。', req='~Yanqi Hui Autonomous County'),
          dict(id='place.shache', en='Shache', zh='莎车城', modern_en='Yarkant County', modern_zh='莎车县', country='CHN',
               note_en='The royal city of Yarkand; the point is that of Yarkant County (approximate).', note_zh='莎车王城；坐标取今莎车县（近似）。', req='~Yarkant County')]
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
def attrs(pid, ranges, rows):
    """rows: (attribute, value, role, cert, note_en, note_zh, src, prim_range_index). One row per span range; primary on the range
    that covers most years (standards §7.5), given as an index into ranges."""
    for att, val, role, cert, nen, nzh, src, pi in rows:
        for k, (s, e) in enumerate(ranges):
            attr(pid, att, val, role, s, e, primary='true' if k == pi else 'false', cert=cert, nen=nen, nzh=nzh, src=src)
def longest(ranges):
    return max(range(len(ranges)), key=lambda k: ranges[k][1] - ranges[k][0])
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='enwiki')
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def X(**kw):
    return d.add_exclusion(region_id=EA, **kw)
def ids(pid):
    return [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
F3 = ('It passes the I6 F3 hegemony route in the Western Regions system of more than thirty states (S86 D4)',
      '属西域城邦体系（同时三十余国），经I6 F3霸权途径入选（S86 D4）')
F1 = ('After the Han the Western Regions held about twenty states ("since Jianwu they swallowed one another; now there are twenty", Weilüe), '
      'below the I6 F1 threshold of about thirty, so from then on it is tested on its own',
      '汉以后西域约存二十国（《魏略》：“从建武以来，更相吞灭，于今有二十”），低于I6 F1约三十之门槛，此后单独检验')
GAP91_EN = ('After a dependency gap (91–107: the Eastern Han protectorate; Ban Chao, Protector-General from 91, and his successors levied '
            'the kings\' troops and installed rulers across the Tarim, while the state\'s own kings remained), the protectorate was abolished '
            'in 107 after risings against the Protectors Ren Shang and Duan Xi (Hou Hanshu ch. 88). ')
GAP91_ZH = ('经依附中断（91—107年：东汉都护；班超91年起为都护，其后继者调发诸王之兵，并于塔里木诸国废立君主，而本国王统犹存）后，'
            '诸国围攻都护任尚、段禧，107年诏罢都护（《后汉书》卷八十八）。')
CLERK_EN = ('The Chief Clerks of the Western Regions (123 to the mid-2nd century, and under Wei and Jin) are not counted as a gap: they held '
            'no Protector\'s power and installed no king of this state. ')
CLERK_ZH = '西域长史（123年至二世纪中叶，及魏晋时）不计为中断：其无都护之权，亦未废立本国之王。'

# ================================================================== 1. Shache (Yarkand) (D4)
SC = None
if SW['D4'] == 'a':
    SC = newp('shache', fields={'name_en': 'Shache', 'name_zh': '莎车', 'present_day_codes': 'CHN', 'founder_en': 'Kang', 'founder_zh': '康',
                                'evidence_tier': 'A'},
        spans=[{'start': '25', 'end': '61', 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS,
                'note_en': 'From King Kang\'s league against the Xiongnu early in Guangwu\'s reign (c. 25): Kang "led the neighbouring states to resist the '
                           'Xiongnu" and protected the families of the former Protectorate\'s officers; Dou Rong made him Grand Commandant of the Western '
                           'Regions with "the fifty-five states all subject to him" (29; Hou Hanshu ch. 88). ' + F3[0] + ': Kang and his brother Xian '
                           'held the states east of the Pamirs for over thirty years, killing and installing the kings of Jumi, Xiye, Kucha, Khotan and '
                           'even Ferghana and placing generals in their towns; Xian called himself chanyu after the Han took back the Protector\'s seal '
                           '(41). Han titles were nominal (I1). Ends 61, when King Guangde of Khotan seized Xian by a ruse and annexed Yarkand; Xian was '
                           'killed a year later. Nominally continued until 87: the Xiongnu set up Xian\'s son Bujuzheng and Khotan set up Qili as kings '
                           '(I5 V1), until Ban Chao defeated Yarkand. Nominal start: 65 BCE (the Wusun prince Wannian installed by Han; filtered under I6 '
                           'until its hegemony, S106 D4). Evidence tier A (I4 v1.24): first contemporary record 29 (Han records used by Ban Yong\'s report '
                           'and the Hou Hanshu).',
                'note_zh': '自光武初莎车王康率傍国拒匈奴起（约25年）：康“率傍国拒匈奴”，拥卫故都护吏士妻子；29年窦融承制立康为西域大都尉，“五十五国皆属焉”'
                           '（《后汉书》卷八十八）。' + F3[1] + '：康、贤兄弟控制葱岭以东诸国三十余年，杀立拘弥、西夜、龟兹、于阗乃至大宛之王，遣将镇守其国；'
                           '41年汉收还都护印绶后，贤号“单于”。所受汉号为名义（I1）。61年于阗王广德诱执贤而并其国而止；贤岁余被杀。名义上延续至87年：'
                           '匈奴立贤子不居徵、于阗立齐黎为王（I5 V1），至班超击破莎车。名义起始：前65年（汉立乌孙王子万年；I6筛选至其称霸，S106 D4）。'
                           '证据等级A（I4 v1.24）：最早同时代记载为29年（班勇所记及《后汉书》所据汉代记录）。'}],
        phases=[P(25, 61, 'Reigns of Kang and Xian', '康、贤时期',
                  'From Kang\'s league against the Xiongnu (c. 25): the Grand Commandant of the Western Regions and his brother Xian, who called himself chanyu and ruled the states east of the Pamirs, until Khotan took Yarkand (61).',
                  '自康率傍国拒匈奴（约25年）起：西域大都尉康及其弟贤号单于，统葱岭以东诸国，至于阗取莎车（61年）。')],
        src='enwiki;' + HHS, reason='S106 sweep (Hou Hanshu ch. 88), D4 a')
    d.add_name(SC, 'alternative', 'Yarkand', '莎车', source='enwiki')
    attr(SC, 'capital', 'place.shache', 'seat', 25, 61, src='enwiki;' + HS)
    attr(SC, 'government_type', 'gov.mon', '', 25, 61, src=HHS, nen='Kings with Han titles; subject states under installed kings and generals', nzh='受汉号之王；属国由所立之王与镇守之将统治')
    attr(SC, 'ethnic_group', 'eth.saka', 'ruling', 25, 61, cert='disputed', src='enwiki', nen='Yarkand, like Khotan and Kashgar, is taken to have been Saka', nzh='莎车与于阗、疏勒同，一般认为属塞人')
    add(SC, 'Kang', '康', s=25, e=33, sp='circa', alt_en='King Xuancheng', alt_zh='宣成王', src='zhwiki;' + HHS,
        nen='King from 18 (clipped to the span); Grand Commandant of the Western Regions (29)', nzh='18年即位（按存续期截取）；29年为西域大都尉')
    add(SC, 'Xian', '贤', s=33, e=61, src='zhwiki;' + HHS, nen='Brother of Kang; Han General seal (41); called himself chanyu; seized by Guangde of Khotan (61) and killed a year later',
        nzh='康之弟；41年受汉大将军印；号单于；61年为于阗王广德所执，岁余被杀')
    d.add_relation(SC, EHAN, 'vassal_of', start=29, end=41, certainty='probable', source=HHS, note_en='Nominal: Grand Commandant of the Western Regions (29); Protector\'s seal granted and withdrawn (41)',
                   note_zh='名义上：29年为西域大都尉；41年赐都护印绶后收还')
else:
    X(name_en='Shache (Yarkand)', name_zh='莎车', start=-65, end=61, outcome='filter', related_polity_id=EHAN, source='enwiki;' + HHS,
      reason_en='One of the Han-era Western Regions states, filtered under I6 (S106 D4 b)', reason_zh='汉代西域诸国之一，按I6筛选（S106 D4 b）')

# ================================================================== 2. Khotan (D1)
K1 = SW['D1'] == 'a'
KH_SP = [{'start': '60', 'end': '91', 'certainty': 'probable', 'source': 'enwiki;britannica;' + HHS,
          'note_en': 'From the revolt of Xiumoba (60; Yongping 3, Hou Hanshu ch. 88): Xian of Yarkand had annexed Khotan, moved its king Yulin away (c. 56) and '
                     'ruled it through his general Junde; the Khotanese killed the general, and the noble Xiumoba made himself king and twice routed Yarkand\'s '
                     'armies. His nephew Guangde destroyed Yarkand (61), after which "thirteen states from Jingjue north-west to Shule all submitted". ' + F3[0] +
                     '. Khotan gave a hostage and yearly tribute to the Xiongnu after their siege (c. 61) and sided with Ban Chao from 73: a nominal tie and an '
                     'alliance (I1). Ends the first span in 91, when Ban Chao became Protector-General and the Han protectorate held the Tarim states again '
                     '(dependency gap, span 2). Nominal start: c. 126 BCE (first record, Zhang Qian\'s report; filtered under I6 until its hegemony, S86 D4). '
                     'Traditional (nominal) start: the founding by Kustana, son of Ashoka (Khotanese tradition; legend, v1.16). Evidence tier A (I4 v1.24): '
                     'first contemporary record 60 (Han records used by the Hou Hanshu).',
          'note_zh': '自休莫霸起兵起（60年，永平三年；《后汉书》卷八十八）：莎车王贤并于阗，徙其王俞林（约56年），遣将君得镇守；于阗人杀君得，大人休莫霸自立为王，'
                     '两败莎车兵。其兄子广德灭莎车（61年），“从精绝西北至疏勒十三国皆服从”。' + F3[1] + '。匈奴围之后（约61年）于阗遣质岁贡，73年起从班超：'
                     '名义关系与同盟（I1）。91年班超为都护，汉复统塔里木诸国，第一段至此而止（依附中断，见第二段）。名义起始：约前126年（张骞所报，首见记载；'
                     'I6筛选至其称霸，S86 D4）。传统（名义）起始：阿育王之子瞿萨旦那立国（于阗传说，v1.16）。证据等级A（I4 v1.24）：最早同时代记载为60年'
                     '（《后汉书》所据汉代记录）。'},
         {'start': '107', 'end': '648', 'certainty': 'probable', 'source': 'enwiki;britannica;' + HHS + ';' + WS102 + ';' + JTS,
          'note_en': GAP91_EN + CLERK_EN + 'When the Chief Clerk Wang Jing killed King Jian (152), the Khotanese killed him and the Han could not respond. '
                     'Khotan annexed Rongliu, Jumi, Qule and Pishan (Weilüe) and received titles from Wei and Jin (nominal, I1). The Tuyuhun under Murong Muliyan '
                     'sacked it and killed its king (445), and it was later subject to the Rouran, the Hephthalites and the Western Turks (nominal suzerainty; '
                     'its own kings of the Viśa (尉迟) house). ' +
                     ('Ends the second span in 648, when Tang made Khotan one of the Four Garrisons of the Anxi protectorate after the conquest of Kucha and '
                      'King Fudu Xin went to the Tang court (649; dependency gap, span 3; Jiu Tangshu ch. 198, Zizhi tongjian ch. 199).' if K1 else
                      'Ends 648, when Tang made Khotan one of the Four Garrisons of the Anxi protectorate after the conquest of Kucha and King Fudu Xin went '
                      'to the Tang court (649; Jiu Tangshu ch. 198, Zizhi tongjian ch. 199) (D1 b). Nominally continued under Tang and Tibet (to 851) by the '
                      'Viśa kings; the kingdom of 851–1006 is a separate polity (§3.3: interruption over 25 years).'),
          'note_zh': GAP91_ZH + CLERK_ZH + '152年长史王敬杀于阗王建，于阗人杀王敬，汉不能讨。于阗并戎卢、扜弥（拘弥）、渠勒、皮山（《魏略》），受魏、晋封号'
                     '（名义，I1）。445年吐谷渾慕利延入于阗，杀其王；其后先后役属柔然、嚈哒、西突厥（名义宗主；王统为尉迟氏）。' +
                     ('648年唐破龟兹后以于阗为安西四镇之一，于阗王伏阇信入朝（649年），第二段至此而止（依附中断，见第三段；《旧唐书》卷一百九十八、《资治通鉴》卷一百九十九）。'
                      if K1 else
                      '648年唐破龟兹后以于阗为安西四镇之一，于阗王伏阇信入朝（649年）而止（《旧唐书》卷一百九十八、《资治通鉴》卷一百九十九）（D1 b）。'
                      '尉迟氏王统在唐与吐蕃治下名义延续（至851年）；851—1006年之于阗另为一政权（§3.3：中断逾25年）。')}]
KV_SPAN = {'start': '851', 'end': '1006', 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;britannica;' + BZ}
if K1:
    KV_SPAN['note_en'] = ('After a dependency gap (648–851: Tang\'s Four Garrisons, with Tibetan rule 670–692, and from c. 790 the Tibetan Empire; the Viśa '
                          'kings stayed in place throughout, invested by Tang in 692 and 728 (Jiu Tangshu ch. 198)), Khotan regained its independence as the '
                          'Tibetan Empire broke up (c. 851; Berzin). The same house and title continued under internal self-government (§3.3a dependency '
                          'gap; D1 a). ')
    KV_SPAN['note_zh'] = ('经依附中断（648—851年：唐安西四镇，670—692年为吐蕃所据，约790年起属吐蕃；尉迟氏诸王始终在位，692年、728年受唐册封（《旧唐书》'
                          '卷一百九十八））后，吐蕃崩溃之际于阗复独立（约851年；Berzin）。同一王族与称号延续，内政自主（§3.3a依附中断；D1 a）。')
else:
    KV_SPAN['note_en'] = ('Khotan regained its independence as the Tibetan Empire broke up (c. 851; Berzin), under kings of the Viśa house. Khotan (P-number of '
                          'the earlier polity) ended in 648; Tang\'s Four Garrisons and, from c. 790, Tibetan rule lasted over 25 years, so this is a new '
                          'polity linked by restoration_of (§3.3; D1 b). ')
    KV_SPAN['note_zh'] = ('吐蕃崩溃之际于阗复独立（约851年；Berzin），王统为尉迟氏。前一于阗政权止于648年；唐安西四镇及约790年起之吐蕃统治逾25年，故为另一政权，'
                          '以restoration_of相连（§3.3；D1 b）。')
KV_SPAN['note_en'] += ('Viśa Saṃbhava (Li Shengtian, 912–966) used era names and the titles "king of kings" and emperor, married a daughter of Cao Yijin of '
                       'the Guiyi Circuit (934) and sent envoys to China (938). Khotan took Kashgar from the Kara-Khanids for a time (c. 970), but after a long '
                       'war Yusuf Qadir Khan took it. Ends 1006 (Kara-Khanid conquest; Britannica, Berzin). Evidence tier A (I4 v1.24): Khotanese and Chinese '
                       'documents of the 10th century.')
KV_SPAN['note_zh'] += ('尉迟僧乌波（李圣天，912—966年）建年号，称“王中之王”及皇帝，娶归义军曹议金之女（934年），938年遣使中原。于阗一度自喀喇汗国夺取疏勒（约970年），'
                       '终经长期战争为玉素甫·卡迪尔汗所取。1006年止（喀喇汗国征服；Britannica、Berzin）。证据等级A（I4 v1.24）：十世纪于阗文与汉文文书。')
KH_PH = [P(60, 91, 'Xiumoba and Guangde', '休莫霸、广德时期',
           'From Xiumoba\'s revolt against Yarkand (60): Guangde\'s conquest of Yarkand and the submission of thirteen states of the southern route, until the Han protectorate (91).',
           '自休莫霸叛莎车（60年）起：广德灭莎车，南道十三国服从，至汉复置都护（91年）。'),
         P(107, 445, 'From the end of the Han protectorate', '自汉罢都护起',
           'Long phase: the records give no datable turning point for Khotan between 107 and the Tuyuhun sack of 445. After the gap: the Chief Clerks, the annexation of four neighbours (Weilüe), titles from Wei and Jin, and Buddhism at its height (Faxian, 399).',
           '长阶段：107年至445年吐谷浑入寇间，史无于阗可确定年代之转折点。经中断后：西域长史，兼并四邻（《魏略》），受魏晋封号，佛教鼎盛（法显，399年）。'),
         P(445, 648, 'From the Tuyuhun sack', '自吐谷浑入寇起',
           'Long phase: the change of overlords from the Rouran to the Hephthalites and the Western Turks has no datable turning point in Khotan. From the Tuyuhun sack (445) until the Tang Four Garrisons (648).',
           '长阶段：宗主由柔然而嚈哒、西突厥之更替，于阗无可确定年代之转折点。自吐谷浑入寇（445年）起，至唐置安西四镇（648年）。')]
KV_PH = [P(851, 912, 'Independence from Tibet', '脱离吐蕃自立',
           'From independence as the Tibetan Empire broke up (c. 851): kings of the Viśa house and Late Khotanese documents, until the accession of Viśa Saṃbhava (912).',
           '自吐蕃崩溃之际复独立（约851年）起：尉迟氏诸王与晚期于阗语文书，至尉迟僧乌波即位（912年）。'),
         P(912, 1006, 'From Viśa Saṃbhava (Li Shengtian)', '自李圣天起',
           'From the accession of Viśa Saṃbhava (912): era names and imperial titles, alliance with Dunhuang (934), envoys to China and the war with the Kara-Khanids, until the fall of Khotan (1006).',
           '自尉迟僧乌波即位（912年）起：年号与帝号，与敦煌联姻（934年），遣使中原，与喀喇汗国交战，至于阗陷落（1006年）。')]
if K1:
    KH = newp('khotan', fields={'name_en': 'Khotan', 'name_zh': '于阗', 'present_day_codes': 'CHN', 'founder_en': 'Xiumoba', 'founder_zh': '休莫霸',
                                'evidence_tier': 'A', 'enwiki': 'Kingdom of Khotan'},
              spans=KH_SP + [KV_SPAN], phases=KH_PH + KV_PH, src='enwiki;' + HHS, reason='S86 C107 (C129 covered; S106 D1 a)')
    KV = KH
else:
    KH = newp('khotan', fields={'name_en': 'Khotan', 'name_zh': '于阗', 'present_day_codes': 'CHN', 'founder_en': 'Xiumoba', 'founder_zh': '休莫霸',
                                'evidence_tier': 'A', 'enwiki': 'Kingdom of Khotan'},
              spans=KH_SP, phases=KH_PH, src='enwiki;' + HHS, reason='S86 C107 (S106 D1 b)')
    KV = newp('khotan_visa', fields={'name_en': 'Khotan', 'name_zh': '于阗', 'qualifier_en': 'restored', 'qualifier_zh': '复国', 'present_day_codes': 'CHN',
                                     'evidence_tier': 'A'},
              spans=[KV_SPAN], phases=KV_PH, src='enwiki;' + BZ, reason='S86 C129 (S106 D1 b)')
    d.add_relation(KV, KH, 'restoration_of', certainty='probable', source='enwiki;' + BZ, note_en='The Viśa house regained independence after Tang and Tibetan rule',
                   note_zh='尉迟氏于唐、吐蕃统治后复独立')
d.add_name(KH, 'historiographic', 'Yutian', '于阗', source='enwiki')
d.add_name(KH, 'alternative', 'Gostana', '瞿萨旦那', source='enwiki', note_en='The name in Xuanzang\'s account', note_zh='玄奘所称')
d.add_name(KH, 'alternative', 'Hvatäna', '和阗', source='enwiki', note_en='The name in Khotanese', note_zh='于阗语自称')
KH_R = [(60, 91), (107, 648)] + ([(851, 1006)] if K1 else [])
attrs(KH, KH_R, [('capital', 'place.khotan', 'seat', '', 'Xicheng ("Western City"), at Yotkan', '西城，在约特干', 'enwiki;' + HS, 1),
                 ('government_type', 'gov.mon', '', '', 'Hereditary kings with marquises, generals and city chiefs', '世袭之王，置辅国侯、将、城长', 'enwiki;' + HS, 1),
                 ('ethnic_group', 'eth.saka', 'ruling', 'probable', '', '', 'enwiki', 1)])
attr(KH, 'language', 'lang.gandhari', 'official', 60, 91, primary='false', cert='probable', src='enwiki', nen='Gandhari in Kharosthi script on coins and documents', nzh='钱币与文书用佉卢文健驮逻语')
attr(KH, 'language', 'lang.gandhari', 'official', 107, 500, primary='true', cert='probable', src='enwiki', ep='circa', nen='Official until the 5th century', nzh='至五世纪为官方语言')
attr(KH, 'language', 'lang.khotanese', 'official', 500, 648, primary='false', cert='probable', src='enwiki', sp='circa', nen='Khotanese in Brahmi from the 6th century', nzh='六世纪起以婆罗米文书写于阗语')
attr(KH, 'religion', 'rel.mahayana_buddhism', 'official', 107, 648, primary='true', cert='probable', src='enwiki;' + WS102,
     nen='Mahayana Buddhism: tens of thousands of monks (Faxian, 399); "the king especially reveres it" (Wei shu)', nzh='大乘佛教：僧众数万（法显，399年）；“王尤信尚”（《魏书》）')
if K1:
    attr(KH, 'language', 'lang.khotanese', 'official', 851, 1006, primary='false', src='enwiki', nen='Late Khotanese, the court language of the 10th century', nzh='晚期于阗语，十世纪宫廷语言')
    attr(KH, 'religion', 'rel.mahayana_buddhism', 'official', 851, 1006, primary='false', src='enwiki')
else:
    for att, val, role, nen, nzh, src in [('capital', 'place.khotan', 'seat', 'Xicheng, at Yotkan', '西城，在约特干', 'enwiki'),
                                          ('government_type', 'gov.mon', '', 'Kings of the Viśa house with imperial titles', '尉迟氏之王，用帝号', 'enwiki'),
                                          ('ethnic_group', 'eth.saka', 'ruling', '', '', 'enwiki'),
                                          ('language', 'lang.khotanese', 'official', 'Late Khotanese, the court language', '晚期于阗语，宫廷语言', 'enwiki'),
                                          ('religion', 'rel.mahayana_buddhism', 'official', '', '', 'enwiki')]:
        attr(KV, att, val, role, 851, 1006, src=src, nen=nen, nzh=nzh)
for en, zh, s, e, sp, ep, cert, alt_en, alt_zh, nen, nzh, src in [
        ('Xiumoba', '休莫霸', 60, 61, '', 'circa', '', '', '', 'Khotanese noble who rose against Yarkand (60); killed by an arrow while besieging Yarkand', '于阗大人，60年叛莎车自立；围莎车中流矢死', HHS),
        ('Guangde', '广德', 61, '', 'circa', 'unknown', '', '', '', 'Nephew of Xiumoba; destroyed Yarkand (61); still king in 86, when he installed Qili at Yarkand', '休莫霸兄子；61年灭莎车；86年尚在位，立齐黎为莎车王', HHS),
        ('Fangqian', '放前', 129, 131, 'floruit', 'floruit', '', '', '', 'Killed King Xing of Jumi and set up his own son (129); sent a son to the Han court (131)', '129年杀拘弥王兴，自立其子；131年遣侍子诣阙', HHS),
        ('Jian', '建', '', 152, 'unknown', '', '', '', '', 'Killed by the Han Chief Clerk Wang Jing (152)', '152年为长史王敬所杀', HHS),
        ('Anguo', '安国', 152, '', '', 'unknown', '', '', '', 'Son of Jian, set up after Wang Jing was killed; destroyed Jumi (175)', '建之子，王敬被杀后所立；175年破拘弥', HHS),
        ('Qiuren', '秋仁', 470, 470, 'floruit', 'floruit', 'probable', '', '', 'Detained the Wei envoy Han Yangpi on his way to Persia under Emperor Xianwen (466–471)', '献文帝时留韩羊皮使波斯之使团', WS102),
        ('Beishi Bilian', '卑示闭练', 605, 617, 'circa', 'circa', 'probable', '', '', 'Reigned in the Daye era (605–617), when Khotan sent frequent envoys to Sui', '大业中在位，频遣使朝隋', SS83),
        ('Wumi', '屈密', 632, 632, 'floruit', 'floruit', '', 'Viśa Wumi', '尉迟屋密', 'Of the Viśa (尉迟) house; sent a jade belt to Tang (632)', '姓尉迟；632年遣使献玉带', JTS),
        ('Fudu Xin', '伏阇信', '', 648, 'unknown', '', '', '', '', 'Went to the Tang court with Xue Wanbei (649) and returned as a Tang general; king until c. 665 under Tang', '649年随薛万备入朝，授唐将军号而还；在唐治下为王至约665年', JTS + ';' + ZZ)]:
    add(KH, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, alt_en=alt_en, alt_zh=alt_zh, nen=nen, nzh=nzh, src=src)
for en, zh, s, e, ep, cert, alt_en, alt_zh, nen, nzh in [
        ('Viśa Saṃbhava', '尉迟僧乌波', 912, 966, '', '', 'Li Shengtian', '李圣天', 'Era names Tongqing, Tianxing, Tianshou; titles king of kings and emperor', '年号同庆、天兴、天寿；称王中之王、皇帝'),
        ('Viśa Śūra', '尉迟输罗', 967, 977, '', '', 'Li Congde', '李从德', 'Son of Viśa Saṃbhava; era name Tianzun', '尉迟僧乌波之子；年号天尊'),
        ('Viśa Dharma', '尉迟达磨', 978, 982, '', '', '', '', 'Son of Viśa Śūra; era name Zhongxing', '尉迟输罗之子；年号中兴'),
        ('Viśa Saṃgrāma', '尉迟僧伽罗摩', 986, '', 'unknown', 'disputed', '', '', 'Dated 986 by enwiki; zhwiki dates a king of this name to 899–911 and names the last king Jaga-Lukhalkhalu (983–1006); the kings after 982 are uncertain',
         'enwiki定于986年；中文维基将同名之王定于899—911年，并以扎加卢哈里哈卢（983—1006年）为末王；982年以后之王不确定')]:
    add(KV, en, zh, s=s, e=e, ep=ep, cert=cert, alt_en=alt_en, alt_zh=alt_zh, nen=nen, nzh=nzh, src='enwiki;zhwiki')
d.add_relation(KH, XIONGNU, 'vassal_of', start=61, end=73, certainty='probable', source=HHS, note_en='Nominal: a hostage and yearly tribute of felt after the Xiongnu siege', note_zh='名义上：匈奴围后遣太子为质，岁给罽絮')
d.add_relation(KH, HEPH, 'vassal_of', start=500, end=557, certainty='disputed', source=WS102, note_en='Nominal: among the "thirty or so" states subject to the Hephthalites (Wei shu)', note_zh='名义上：在役属嚈哒之“三十许”国中（《魏书》）')
d.add_relation(KH, WTURK, 'vassal_of', start=603, end=648, certainty='probable', source=JTS, note_en='Nominal: "first a subject of the Western Turks" (Jiu Tangshu)', note_zh='名义上：“先臣于西突厥”（《旧唐书》）')
d.add_relation(KV, KKH, 'merged_into', start=1006, source='enwiki;' + BZ, note_en='Conquered by Yusuf Qadir Khan (1006)', note_zh='1006年为玉素甫·卡迪尔汗所征服')
d.set_crosswalk(KV, 'Kingdom of Khotan', relation='contains' if K1 else 'same', wikidata='Q914898',
                note_en='Cliopatria 888–1009 covers only the last span (' + ('ours 60–1006 with gaps' if K1 else 'ours 851–1006') + ')',
                note_zh='Cliopatria为888—1009年，仅涵盖最后一段（' + ('本库为60—1006年，含中断' if K1 else '本库为851—1006年') + '）', source='cliopatria')

# ================================================================== 3. Kucha (D3)
K3 = SW['D3'] == 'a'
KU_SP = [{'start': '50', 'end': '91', 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS,
          'note_en': 'From the restoration of its own kings (c. 50): Xian of Yarkand had killed the king of Kucha (46) and set up his own son Zeluo; some years '
                     'later the Kuchans killed Zeluo and asked the Xiongnu for a king, who set up the Kuchan noble Shendu (Hou Hanshu ch. 88). Under the '
                     'Xiongnu-backed kings Shendu and Jian, Kucha "held the northern route", made its own nominees kings of Gumo and Wensu and of Shule (73), '
                     'and with Yanqi destroyed the Protector-General Chen Mu (75). ' + F3[0] + '. Xiongnu overlordship was nominal (I1). Ends the first span '
                     'in 91, when Ban Chao deposed King Youliduo, installed the former hostage Bai Ba and made Kucha the seat of the Protector-General '
                     '(dependency gap, span 2). Nominal start: c. 101 BCE (first record, the Wumi hostage in the Han shu; filtered under I6 until its '
                     'hegemony, S86 D4). Evidence tier A (I4 v1.24): first contemporary record c. 50 (Han records used by the Hou Hanshu).',
          'note_zh': '自复立本国之王起（约50年）：46年莎车王贤杀龟兹王，立其子则罗；数岁后龟兹人杀则罗，请王于匈奴，匈奴立龟兹贵人身毒（《后汉书》卷八十八）。'
                     '匈奴所立之王身毒、建时，龟兹“据有北道”，立姑墨、温宿二王及疏勒王（73年），与焉耆共攻没都护陈睦（75年）。' + F3[1] + '。匈奴宗主为名义'
                     '（I1）。91年班超废王尤利多，立前侍子白霸，并以龟兹为都护治所，第一段至此而止（依附中断，见第二段）。名义起始：约前101年（《汉书》扜弥质子事，'
                     '首见记载；I6筛选至其称霸，S86 D4）。证据等级A（I4 v1.24）：最早同时代记载约50年（《后汉书》所据汉代记录）。'},
         {'start': '107', 'end': '648', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS + ';' + JS + ';' + WS102 + ';' + JTS + ';' + ZZ,
          'note_en': GAP91_EN.replace('the state\'s own kings remained', 'Kucha\'s kings of the Bai house ruled under the Protector-General, who resided there') + CLERK_EN +
                     'Kucha held Gumo, Wensu and Weitou as dependants (Weilüe, Wei shu) and fought its own wars; titles from Wei, Jin, Former Liang and Northern '
                     'Wei were nominal (I1). Early in the 4th century Long Hui of Yanqi conquered Kucha and ruled it until he was killed (undated in the Jin shu, '
                     'so no gap is entered). Lü Guang of Former Qin took Kucha (384), drove out Bai Chun and installed his brother Bai Zhen, whose descendants '
                     'reigned thereafter (Zizhi tongjian ch. 105, Wei shu); Northern Wei raided it (448), and it was later subject to the Hephthalites and the '
                     'Western Turks (nominal). ' +
                     ('Ends 648, when Ashina She\'er for Tang captured King Helibushibi, installed his brother Yehu and moved the Anxi protectorate to Kucha '
                      '(Jiu Tangshu ch. 198, Zizhi tongjian ch. 199) (D3 a). Nominally continued until the late 8th century: Tang sent Helibushibi back as king '
                      '(650), and from 658 the Bai kings ruled as Tang area commanders under the protectorate.' if K3 else
                      'Ends the second span in 648, when Ashina She\'er for Tang captured King Helibushibi, installed his brother Yehu and moved the Anxi '
                      'protectorate to Kucha (Jiu Tangshu ch. 198, Zizhi tongjian ch. 199) (gap 648–650, span 3).'),
          'note_zh': GAP91_ZH.replace('而本国王统犹存', '龟兹白氏诸王在驻于其国之都护下为王') + CLERK_ZH +
                     '龟兹役属姑墨、温宿、尉头（《魏略》《魏书》），自有征战；所受魏、晋、前凉、北魏封号为名义（I1）。四世纪初焉耆王龙会袭灭龟兹，据其国至被杀'
                     '（《晋书》无年代，故不录中断）。前秦吕光破龟兹（384年），逐帛纯，立其弟白震，此后诸王皆其后裔（《资治通鉴》卷一百五、《魏书》）；北魏曾攻之'
                     '（448年），其后役属嚈哒、西突厥（名义）。' +
                     ('648年唐阿史那社尔擒其王诃黎布失毕，立其弟叶护，移安西都护府于龟兹而止（《旧唐书》卷一百九十八、《资治通鉴》卷一百九十九）（D3 a）。'
                      '名义上延续至八世纪末：650年唐遣诃黎布失毕归国复为王，658年起白氏诸王为安西都护府下之龟兹都督。' if K3 else
                      '648年唐阿史那社尔擒其王诃黎布失毕，立其弟叶护，移安西都护府于龟兹，第二段至此而止（《旧唐书》卷一百九十八、《资治通鉴》卷一百九十九）'
                      '（中断648—650年，见第三段）。')}]
if not K3:
    KU_SP.append({'start': '650', 'end': '658', 'certainty': 'disputed', 'source': 'enwiki;' + JTS + ';' + ZZ,
                  'note_en': 'After a gap (648–650: Tang occupation after Ashina She\'er\'s conquest, with the Tang-installed king Yehu and the Anxi protectorate '
                             'at Kucha), Tang released Helibushibi and sent him back as king of Kucha (eighth month of 650), and the protectorate returned to '
                             'Xizhou (651). Same king and house restored within 25 years (§3.3). Ends 658, when Tang re-established the Anxi protectorate at '
                             'Kucha after defeating Ashina Helu (D3 b). Nominally continued under Tang until the late 8th century.',
                  'note_zh': '经中断（648—650年：阿史那社尔征服后唐军占领，唐立叶护为王，安西都护府在龟兹）后，唐释诃黎布失毕，遣归国复为龟兹王（650年八月），'
                             '都护府还西州（651年）。同一王与王族于25年内复位（§3.3）。658年唐破阿史那贺鲁后复置安西都护府于龟兹而止（D3 b）。名义上在唐治下延续至八世纪末。'})
KU_PH = [P(50, 91, 'Xiongnu-backed kings', '匈奴所立诸王时期',
           'From the restoration of its own kings (c. 50): kings set up by the Xiongnu, who held the northern route and fought Ban Chao, until the Han protectorate (91).',
           '自复立本国之王（约50年）起：匈奴所立诸王据有北道，与班超相抗，至汉复置都护（91年）。'),
         P(107, 384, 'From the end of the Han protectorate', '自汉罢都护起',
           'Long phase: no datable turning point for Kucha between 107 and Lü Guang\'s conquest (Long Hui\'s rule is undated). After the gap: the Bai kings, the dependants Gumo, Wensu and Weitou, and the rise of Kuchean Buddhism.',
           '长阶段：107年至吕光征服间，龟兹无可确定年代之转折点（龙会统治无年代）。经中断后：白氏诸王，役属姑墨、温宿、尉头，龟兹佛教兴起。'),
         P(384, 648, 'Kings of Bai Zhen\'s line', '白震一系诸王',
           'Long phase: the change of overlords from the Rouran to the Hephthalites and the Western Turks has no datable turning point in Kucha. From Lü Guang\'s conquest and the installation of Bai Zhen (384) until the Tang conquest (648).',
           '长阶段：宗主由柔然而嚈哒、西突厥之更替，龟兹无可确定年代之转折点。自吕光征服并立白震（384年）起，至唐征服（648年）。')]
if not K3:
    KU_PH.append(P(650, 658, 'Restoration of Helibushibi', '诃黎布失毕复位',
                   'After the gap: from the return of Helibushibi as king by leave of Tang (650) until Tang re-established the Anxi protectorate at Kucha (658).',
                   '经中断后：自诃黎布失毕获唐允准归国复位（650年）起，至唐复置安西都护府于龟兹（658年）。'))
KU = newp('kucha', fields={'name_en': 'Kucha', 'name_zh': '龟兹', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Kucha'},
          spans=KU_SP, phases=KU_PH, src='enwiki;' + HHS, reason='S86 C108 (S106 D3 ' + SW['D3'] + ')')
d.add_name(KU, 'historiographic', 'Qiuci', '龟兹', source='enwiki')
d.add_name(KU, 'alternative', 'Kuci', '屈支', source='enwiki', note_en='The name in Xuanzang\'s account', note_zh='玄奘所称')
KU_R = [(50, 91), (107, 648)] + ([] if K3 else [(650, 658)])
attrs(KU, KU_R, [('capital', 'place.kucha', 'seat', '', 'Yancheng, a city with a triple wall and a splendid palace (Jin shu)', '延城，城三重，王宫壮丽（《晋书》）', 'enwiki;' + HS + ';' + JS, 1),
                 ('government_type', 'gov.mon', '', '', 'Kings with marquises, generals and captains (Han shu); land tax and severe laws (Wei shu)', '王置侯、将、千长（《汉书》）；准地征租，刑法甚严（《魏书》）', 'enwiki;' + HS + ';' + WS102, 1),
                 ('ethnic_group', 'eth.tocharian', 'ruling', 'probable', '', '', 'enwiki', 1),
                 ('language', 'lang.tocharian_b', 'official', 'probable', 'Kuchean (Tocharian B), written in Brahmi', '龟兹语（吐火罗语B），以婆罗米文书写', 'enwiki', 1)])
attr(KU, 'religion', 'rel.buddhism', 'official', 107, 648, cert='probable', src='enwiki;' + JS, nen='Sarvastivada Buddhism: "a thousand stupas and temples" (Jin shu); Kumarajiva', nzh='说一切有部佛教：“佛塔庙千所”（《晋书》）；鸠摩罗什')
if not K3:
    attr(KU, 'religion', 'rel.buddhism', 'official', 650, 658, primary='false', cert='probable', src='enwiki')
for en, zh, s, e, sp, ep, cert, alt_en, alt_zh, nen, nzh, src in [
        ('Shendu', '身毒', 50, '', 'circa', 'unknown', '', '', '', 'Kuchan noble set up by the Xiongnu after the Kuchans killed Zeluo', '龟兹人杀则罗后匈奴所立之龟兹贵人', HHS),
        ('Jian', '建', 73, 75, 'floruit', 'floruit', '', '', '', 'Set up by the Xiongnu; took Shule and set up Douti as its king (73); with Yanqi destroyed Chen Mu (75)', '匈奴所立；73年攻破疏勒，立兜题为王；75年与焉耆攻没陈睦', HHS + ';zhwiki'),
        ('Youliduo', '尤利多', '', 91, 'unknown', '', '', '', '', 'Deposed by Ban Chao (91)', '91年为班超所废', 'zhwiki;' + HHS),
        ('Bai Ying', '白英', 110, 127, 'circa', 'circa', 'disputed', '', '', 'Submitted to the Chief Clerk Ban Yong (124)', '124年降于长史班勇', 'zhwiki'),
        ('Bai Shan', '白山', 280, 326, 'circa', 'circa', 'disputed', '', '', 'Insulted King Long An of Yanqi; destroyed by Long An\'s son Long Hui (Jin shu)', '辱焉耆王龙安；为龙安之子龙会所灭（《晋书》）', 'zhwiki;' + JS),
        ('Bai Chun', '帛纯', 349, 384, 'circa', '', 'disputed', '', '', 'Resisted Lü Guang with Hun allies and fled when the city fell (384)', '引狯胡拒吕光，城破出走（384年）', 'zhwiki;' + ZZ),
        ('Bai Zhen', '白震', 384, '', '', 'unknown', '', '', '', 'Brother of Bai Chun, set up by Lü Guang (384); later kings descend from him (Wei shu)', '帛纯之弟，384年吕光所立；后世诸王皆其后（《魏书》）', ZZ + ';' + WS102),
        ('Nirui Mozhu Nasheng', '尼瑞摩珠那胜', 521, '', 'circa', 'unknown', 'disputed', '', '', 'Sent envoys to Liang (c. 521)', '约521年遣使于梁', 'zhwiki'),
        ('Sunizhi', '苏尼咥', 581, 615, 'circa', 'circa', 'disputed', 'Bai Sunizhi', '白苏尼咥', 'Of the Bai house; sent envoys to Sui in the Daye era (Sui shu)', '姓白；大业中遣使朝隋（《隋书》）', 'zhwiki;' + SS83),
        ('Sufabo Kuai', '苏伐勃駃', 615, 618, 'circa', 'circa', '', '', '', 'Sent envoys when Gaozu of Tang came to the throne (618) and died soon after', '唐高祖即位遣使来朝，寻卒', 'zhwiki;' + JTS),
        ('Sufadie', '苏伐叠', 618, 646, 'circa', 'circa', '', '', '', 'Son of Sufabo Kuai; tribute to Tang (630) while subject to the Western Turks', '苏伐勃駃之子；630年遣使献马，而臣于西突厥', JTS),
        ('Helibushibi', '诃黎布失毕', 646, 648, 'circa', '', '', '', '', 'Brother of Sufadie; captured by Ashina She\'er (648)', '苏伐叠之弟；648年为阿史那社尔所擒', JTS + ';' + ZZ)]:
    add(KU, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, alt_en=alt_en, alt_zh=alt_zh, nen=nen, nzh=nzh, src=src)
if not K3:
    add(KU, 'Helibushibi', '诃黎布失毕', s=650, e=658, ep='circa', src=JTS + ';' + ZZ, nen='Sent back as king by Tang (eighth month of 650)', nzh='650年八月唐遣归国复为王')
d.add_relation(KU, XIONGNU, 'vassal_of', start=50, end=91, certainty='probable', source=HHS, note_en='Nominal: kings set up by the Xiongnu at the Kuchans\' request; "Kucha thus belonged to the Xiongnu"',
               note_zh='名义上：应龟兹之请由匈奴立王；“龟兹由是属匈奴”')
d.add_relation(KU, WTURK, 'vassal_of', start=603, end=648, certainty='probable', source=JTS, note_en='Nominal: "a subject of the Western Turks" while paying tribute to Tang', note_zh='名义上：“臣于西突厥”，同时朝贡于唐')
d.add_relation(KU, TANG, 'merged_into', start=648 if K3 else 658, source=JTS + ';' + ZZ, note_en='The Anxi protectorate at Kucha' + ('' if K3 else ' re-established (658)'), note_zh='安西都护府治龟兹' + ('' if K3 else '（658年复置）'))

# ================================================================== 4. Shanshan (D2)
S2 = SW['D2'] == 'a'
SS_LAST = {'start': '107', 'end': '445', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS + ';' + SGZ + ';' + WS102 + ';' + ZZ,
           'note_en': GAP91_EN + 'King Youhuan came over to the acting Chief Clerk Suo Ban (119), and the Chief Clerks kept a garrison and farm colony at '
                      'Loulan, inside Shanshan, under Wei and Jin (to c. 330); this is not counted as a gap: Shanshan kept its own kings, who dated their '
                      'documents by their own regnal years and styled themselves "great king, king of kings, son of heaven" in the Kharosthi documents of '
                      'Niya and Loulan (3rd–4th centuries), and it held Qiemo, Xiaoyuan, Jingjue and Loulan (Weilüe). Titles and hostages to Wei, Jin, '
                      'Former Qin and Northern Liang were nominal (I1); King Xiumituo guided Lü Guang\'s expedition (383). Juqu Wuhui took the capital (442) '
                      'and King Bilong fled to Qiemo. Ends 445, when Wan Duguī of Northern Wei captured King Zhenda; Wei made Han Ba "King of Shanshan" to '
                      'tax its people "as a commandery" (448; Wei shu ch. 102, Zizhi tongjian ch. 125). Nominally continued: its people were scattered by '
                      'the Gaoche (c. 492) and Sui set up a Shanshan commandery (609).',
           'note_zh': GAP91_ZH + '鄯善王尤还降于行长史索班（119年）；魏晋西域长史于鄯善境内之楼兰驻兵屯田（至约330年），不计为中断：鄯善自有其王，'
                      '尼雅、楼兰所出佉卢文书以本王纪年，王号“大王、王中之王、天子”（三至四世纪），并役属且末、小宛、精绝、楼兰（《魏略》）。所受魏、晋、'
                      '前秦、北凉之封号与质子为名义（I1）；383年鄯善王休密驮为吕光乡导。442年沮渠无讳据其都，王比龙奔且末。445年北魏万度归擒其王真达而止；'
                      '448年魏以韩拔为鄯善王，“赋役其民，比之郡县”（《魏书》卷一百二、《资治通鉴》卷一百二十五）。名义上延续：约492年其民为高车所散，609年隋置鄯善郡。'}
if S2:
    SS_SP = [{'start': '61', 'end': '91', 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS + ';' + HS,
              'note_en': 'From its annexations after the death of Xian of Yarkand (c. 61): "Xiaoyuan, Jingjue, Ronglu and Qiemo were annexed by Shanshan", which '
                         'with Khotan became one of the two great states of the southern route (Hou Hanshu ch. 88). ' + F3[0] + '. King Guang killed the '
                         'Xiongnu envoys before Ban Chao and submitted to Han (73): a nominal tie (I1). Ends the first span in 91 (dependency gap, span 2). '
                         'Nominal start: 77 BCE, when Han had King Changgui (Angui) of Loulan assassinated, installed his brother Weituqi, renamed the state '
                         'Shanshan and settled Han soldiers at Yixun at his request (Han shu ch. 96); Loulan is first named in the chanyu\'s letter of 176 BCE. '
                         'Filtered under I6 until its hegemony (S86 screened it from 77 BCE; S106 D2 a). Evidence tier A (I4 v1.24): first contemporary '
                         'record of Shanshan 77 BCE (Han shu).',
              'note_zh': '自莎车王贤死后兼并诸国起（约61年）：“小宛、精绝、戎庐、且末为鄯善所并”，与于阗同为南道二大国（《后汉书》卷八十八）。' + F3[1] +
                         '。73年鄯善王广见班超斩匈奴使，遂降汉：名义关系（I1）。91年第一段止（依附中断，见第二段）。名义起始：前77年，汉使傅介子刺杀楼兰王尝归（安归），'
                         '立其弟尉屠耆，更名其国为鄯善，应其请屯田伊循（《汉书》卷九十六）；楼兰之名首见于前176年单于遗汉书。I6筛选至其称霸（S86自前77年筛选；S106 D2 a）。'
                         '证据等级A（I4 v1.24）：鄯善最早同时代记载为前77年（《汉书》）。'},
             SS_LAST]
    SS_PH = [P(61, 91, 'Hegemony on the southern route', '南道强国时期',
               'From the annexation of Xiaoyuan, Jingjue, Ronglu and Qiemo (c. 61): one of the two great states of the southern route, submitting to Ban Chao (73), until the Han protectorate (91).',
               '自兼并小宛、精绝、戎庐、且末（约61年）起：南道二大国之一，73年降班超，至汉复置都护（91年）。')]
else:
    SS_SP = [{'start': '-77', 'end': '-60', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HS,
              'note_en': 'From the renaming of Loulan as Shanshan (77 BCE): Han had King Changgui (Angui) assassinated, installed his brother Weituqi, renamed the '
                         'state and settled soldiers at Yixun at his request (Han shu ch. 96); as screened in S86 (D2 b). Loulan is first named in the chanyu\'s '
                         'letter of 176 BCE. Ends the first span in 60 BCE, when Han set up the Protectorate of the Western Regions (dependency gap). Evidence '
                         'tier A (I4 v1.24): first contemporary record 77 BCE (Han shu).',
              'note_zh': '自楼兰更名鄯善起（前77年）：汉刺杀楼兰王尝归（安归），立其弟尉屠耆，更名其国，应其请屯田伊循（《汉书》卷九十六）；从S86筛选（D2 b）。'
                         '楼兰之名首见于前176年单于遗汉书。前60年汉置西域都护，第一段至此而止（依附中断）。证据等级A（I4 v1.24）：最早同时代记载为前77年（《汉书》）。'},
             {'start': '16', 'end': '91', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;' + HHS,
              'note_en': 'After a dependency gap (60 BCE–16: the Western Han Protectorate of the Western Regions), the Western Regions broke with Wang Mang (13–16) '
                         'and fell back under the Xiongnu (Hou Hanshu ch. 88). King An sent envoys to Han (38), resisted Xian of Yarkand (45) and asked for a '
                         'Protector; after Xian\'s death Shanshan annexed Xiaoyuan, Jingjue, Ronglu and Qiemo. King Guang submitted to Ban Chao (73). Ends the '
                         'second span in 91 (dependency gap).',
              'note_zh': '经依附中断（前60—16年：西汉西域都护）后，西域背王莽（13—16年），复役属匈奴（《后汉书》卷八十八）。鄯善王安遣使（38年），拒莎车王贤（45年），'
                         '请都护；贤死后鄯善兼并小宛、精绝、戎庐、且末。73年鄯善王广降班超。91年第二段止（依附中断）。'},
             SS_LAST]
    SS_PH = [P(-77, -60, 'Renamed Shanshan', '更名鄯善',
               'From the assassination of King Changgui and the renaming of Loulan (77 BCE): a Han-installed king with Han soldiers at Yixun, until the Protectorate (60 BCE).',
               '自刺杀尝归、楼兰更名（前77年）起：汉所立之王，伊循有汉兵屯田，至置都护（前60年）。'),
             P(16, 91, 'From the loss of the Western Regions', '自西域背莽起',
               'After the gap: from the collapse of Wang Mang\'s protectorate (16): King An, the war with Yarkand and the annexation of four neighbours, until the Han protectorate (91).',
               '经中断后：自王莽都护崩溃（16年）起：鄯善王安，与莎车之战，兼并四邻，至汉复置都护（91年）。')]
SS_PH.append(P(107, 445, 'From the end of the Han protectorate', '自汉罢都护起',
               'Long phase: no datable turning point for Shanshan between 107 and Juqu Wuhui\'s attack (442) that would make a phase of ten years. After the gap: the Kharosthi kingdom of Niya and Loulan, with Chinese garrisons at Loulan, until the Northern Wei conquest (445).',
               '长阶段：107年至沮渠无讳来攻（442年）间，鄯善无可成十年阶段之可确定年代转折点。经中断后：尼雅、楼兰佉卢文书所见之王国，楼兰有中原驻军，至北魏征服（445年）。'))
SS = newp('shanshan', fields={'name_en': 'Shanshan', 'name_zh': '鄯善', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Loulan'},
          spans=SS_SP, phases=SS_PH, src='enwiki;' + HHS, reason='S86 C109 (S106 D2 ' + SW['D2'] + ')')
d.add_name(SS, 'alternative', 'Loulan', '楼兰', source='enwiki', note_en='The name before 77 BCE; later the town of Loulan', note_zh='前77年以前之国名；后为楼兰城之名')
d.add_name(SS, 'alternative', 'Kroraina', '楼兰（Kroraina）', source='enwiki', note_en='The local name in the Kharosthi documents', note_zh='佉卢文书中之本地名称')
SS_R = [(int(s['start']), int(s['end'])) for s in SS_SP]
LI = longest(SS_R)
attrs(SS, SS_R, [('capital', 'place.wuni', 'seat', 'probable', 'Wuni (扜泥), usually placed at Charkhlik', '扜泥城，一般定于卡克里克', 'enwiki;' + HS, LI),
                 ('government_type', 'gov.mon', '', '', 'Kings with marquises and commandants (Han shu); in the Kharosthi documents "great king, king of kings"', '王置辅国侯、都尉（《汉书》）；佉卢文书称“大王、王中之王”', 'enwiki;' + HS, LI),
                 ('ethnic_group', 'eth.tocharian', 'ruling', 'disputed', 'The Kroraina people\'s language is unknown beyond loanwords ("Tocharian C" is disputed)', '楼兰人语言除借词外不详（“吐火罗语C”说有争议）', 'enwiki', LI)])
attr(SS, 'language', 'lang.gandhari', 'official', 107, 445, cert='probable', src='enwiki', nen='Gandhari in Kharosthi script, the administrative language of the 3rd–4th-century documents', nzh='佉卢文健驮逻语，三至四世纪文书之行政语言')
attr(SS, 'religion', 'rel.buddhism', 'official', 107, 445, cert='probable', src='enwiki', nen='Hinayana Buddhism: "more than four thousand monks" (Faxian, 399)', nzh='小乘佛教：“僧四千余人”（法显，399年）')
if not S2:
    add(SS, 'Weituqi', '尉屠耆', s=-77, ep='unknown', src=HS, nen='Brother of Changgui, installed by Han; renamed the state Shanshan (77 BCE)', nzh='尝归之弟，汉所立；更名其国为鄯善（前77年）')
    add(SS, 'An', '安', s=38, e=45, sp='floruit', ep='floruit', src=HHS, nen='Sent envoys to Han (38); defeated by Xian of Yarkand (45)', nzh='38年遣使诣阙；45年为莎车王贤所败')
for en, zh, s, e, sp, ep, cert, alt_en, alt_zh, nen, nzh, src in [
        ('Guang', '广', 73, 73, 'floruit', 'floruit', '', '', '', 'Submitted to Ban Chao after he killed the Xiongnu envoys (73)', '73年班超斩匈奴使后降汉', HHS + ';enwiki'),
        ('Youhuan', '尤还', 112, 124, 'circa', 'circa', 'disputed', '', '', 'Came over to Suo Ban (119) and asked Cao Zong for help against the Xiongnu', '降于索班（119年），求救于曹宗', 'zhwiki;' + HHS),
        ('Tomgraka', '童格罗迦', 200, 236, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents; reign dates after the chronology given by zhwiki (disputed by decades)', '佉卢文书；在位年代据中文维基（各说相差数十年）', 'zhwiki'),
        ('Tajaka', '陀阇迦', 236, 244, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents', '佉卢文书', 'zhwiki'),
        ('Pepiya', '贝地耶', 244, 252, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents', '佉卢文书', 'zhwiki'),
        ('Amgoka', '安归迦', 252, 289, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents; took the title "great king, king of kings, son of heaven"', '佉卢文书；称“大王、王中之王、天子”', 'zhwiki'),
        ('Mahiri', '马希利', 290, 319, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents', '佉卢文书', 'zhwiki'),
        ('Vasmana', '伏色摩那', 319, 331, 'circa', 'circa', 'disputed', '', '', 'Kharosthi documents', '佉卢文书', 'zhwiki'),
        ('Xiumituo', '休密驮', 383, 383, 'floruit', 'floruit', '', '', '', 'Guided Lü Guang\'s expedition with the king of Jushi (383)', '383年与车师前部王同为吕光乡导', ZZ),
        ('Bilong', '比龙', 422, 442, 'circa', '', '', '', '', 'Sent his brother as a hostage to Wei (438); fled to Qiemo before Juqu Anzhou (442)', '438年遣弟入侍于魏；442年避沮渠安周奔且末', WS102 + ';' + ZZ + ';zhwiki'),
        ('Zhenda', '真达', 442, 445, 'circa', '', '', '', '', 'Captured by Wan Duguī and taken to the Wei capital (445)', '445年为万度归所擒，送京师', WS102)]:
    add(SS, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, alt_en=alt_en, alt_zh=alt_zh, nen=nen, nzh=nzh, src=src)
d.add_relation(SS, NWEI, 'merged_into', start=445, source=WS102 + ';' + ZZ, note_en='Conquered by Wan Duguī; Han Ba made "King of Shanshan" as governor (448)', note_zh='万度归征服；448年以韩拔为鄯善王镇之')

# ================================================================== 5. Shule (D5)
SL = None
if SW['D5'] == 'a':
    SL = newp('shule', fields={'name_en': 'Shule', 'name_zh': '疏勒', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Shule Kingdom'},
        spans=[{'start': '127', 'end': '648', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + HHS + ';' + SGZ + ';' + SS83 + ';' + JTS,
                'note_en': 'From the first record of King Chenpan (127; Hou Hanshu ch. 88): banished to the Kushans by King Anguo, he was sent back with Kushan '
                           'troops after Anguo\'s death and replaced the young king Yifu; then "Yarkand broke with Khotan and became subject to Shule, which grew '
                           'strong and could rival Kucha and Khotan". ' + F3[0] + ' (S106 D5): it held Yarkand under Chenpan (to 168) and twelve states '
                           'including Zhenzhong and Yarkand in the Wei period (Weilüe). ' + F1[0] + '. Han titles (Grand Commandant, 127) and Kushan backing '
                           'were nominal (I1); a Han army with the Western Regions states failed before Zhenzhong (170). It sent yearly dues to the Turks '
                           '(Sui shu; nominal). Ends 648, when Tang\'s Four Garrisons, set up after the conquest of Kucha, included Shule (Jiu Tangshu ch. 198). '
                           'Nominally continued under Tang: kings of the Pei house were invested as kings of Shule (728) until the protectorate fell (c. 790). '
                           'Nominal start: c. 120 BCE (first record in the Han shu; filtered under I6 until its hegemony, S86 D4). Evidence tier A (I4 v1.24): '
                           'first contemporary record 127 (Han records used by the Hou Hanshu).',
                'note_zh': '自疏勒王臣磐首见记载起（127年；《后汉书》卷八十八）：臣磐为疏勒王安国徙于月氏，安国死后月氏遣兵送还，夺遗腹印绶而立；“后莎车连畔于窴，'
                           '属疏勒，疏勒以强，故得与龟兹、于窴为敌国”。' + F3[1] + '（S106 D5）：臣磐时役属莎车（至168年），魏时并桢中、莎车等十二国（《魏略》）。' + F1[1] +
                           '。所受汉号（汉大都尉，127年）与贵霜之支持为名义（I1）；170年汉与西域诸国兵攻桢中城不克。岁供突厥（《隋书》；名义）。648年唐破龟兹后置安西四镇，'
                           '疏勒在其中而止（《旧唐书》卷一百九十八）。名义上在唐治下延续：裴氏诸王受册为疏勒王（728年），至安西陷落（约790年）。名义起始：约前120年'
                           '（《汉书》首见；I6筛选至其称霸，S86 D4）。证据等级A（I4 v1.24）：最早同时代记载为127年（《后汉书》所据汉代记录）。'}],
        phases=[P(127, 168, 'Reign of Chenpan', '臣磐时期',
                  'From the first record of Chenpan (127): a king restored by Kushan troops, Grand Commandant of Han, holding Yarkand and rivalling Kucha and Khotan, until his murder by Hede (168).',
                  '自臣磐首见记载（127年）起：贵霜送还之王，汉大都尉，役属莎车，与龟兹、于阗为敌国，至为和得所杀（168年）。'),
                P(168, 648, 'From Hede\'s usurpation', '自和得篡立起',
                  'Long phase: no datable turning point for Shule in the records between the Han siege of Zhenzhong (170) and the Tang conquest. From Hede\'s killing of Chenpan (168): kings who "killed one another", twelve dependent states (Weilüe) and tribute to the Turks, until the Four Garrisons (648).',
                  '长阶段：170年汉攻桢中至唐征服间，史无疏勒可确定年代之转折点。自和得杀臣磐（168年）起：诸王“连相杀害”，役属十二国（《魏略》），岁供突厥，至安西四镇（648年）。')],
        src='enwiki;' + HHS, reason='S86 C110 (S106 D5 a)')
    d.add_name(SL, 'alternative', 'Kashgar', '喀什噶尔', source='enwiki')
    d.add_name(SL, 'alternative', 'Qasha', '佉沙', source='enwiki', note_en='The name in Xuanzang\'s account', note_zh='玄奘所称')
    attr(SL, 'capital', 'place.shule', 'seat', 127, 648, src='enwiki;' + HS)
    attr(SL, 'government_type', 'gov.mon', '', 127, 648, src='enwiki;' + SS83, nen='Kings with twelve great walled towns and dozens of small ones (Sui shu)', nzh='王统大城十二、小城数十（《隋书》）')
    attr(SL, 'ethnic_group', 'eth.saka', 'ruling', 127, 648, cert='probable', src='enwiki', nen='The people of Kashgar spoke a Saka language', nzh='疏勒人说塞语')
    attr(SL, 'religion', 'rel.buddhism', 'official', 168, 648, cert='probable', src='enwiki;' + WS102, nen='Buddhism (the king sent the Buddha\'s robe to Wei, c. 465); Zoroastrian worship also noted in the 7th century', nzh='佛教（约465年其王献佛袈裟于魏）；七世纪亦见祆神崇拜')
    for en, zh, s, e, sp, ep, cert, nen, nzh, src in [
            ('Chenpan', '臣磐', 127, 168, '', '', '', 'King from c. 120 (clipped to the span); Han Grand Commandant (127); shot by his uncle Hede while hunting (168)', '约120年即位（按存续期截取）；127年拜汉大都尉；168年出猎为季父和得所射杀', HHS),
            ('Hede', '和得', 168, '', '', 'unknown', '', 'Killed Chenpan and made himself king; held Zhenzhong against the Han (170)', '杀臣磐自立；170年拒汉于桢中城', HHS),
            ('A Mijue', '阿弥厥', 605, '', 'circa', 'unknown', 'disputed', 'Reigned in the Daye era, when Shule sent envoys to Sui (Sui shu)', '大业中在位，遣使朝隋（《隋书》）', 'zhwiki;' + SS83),
            ('Pei Chuo', '裴绰', 618, 627, 'circa', 'circa', 'disputed', 'Of the Pei house', '姓裴', 'zhwiki'),
            ('Pei Amozhi', '裴阿摩支', 627, 648, 'circa', '', 'disputed', 'Married a Turkic princess; sent horses to Tang (635)', '娶突厥女；635年献名马', 'zhwiki;' + JTS)]:
        add(SL, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, nen=nen, nzh=nzh, src=src)
    d.add_relation(SL, KUSHAN, 'vassal_of', start=127, end=168, certainty='disputed', source=HHS, note_en='Nominal: Chenpan owed his throne to Kushan troops', note_zh='名义上：臣磐赖月氏（贵霜）兵得立')
    d.add_relation(SL, WTURK, 'vassal_of', start=603, end=648, certainty='probable', source=SS83, note_en='Nominal: "every year it sends dues to the Turks" (Sui shu)', note_zh='名义上：“每岁常供送于突厥”（《隋书》）')
else:
    X(name_en='Shule (Kashgar)', name_zh='疏勒', start=127, end=648, outcome='defer', related_polity_id=WTURK, source='enwiki;' + HHS,
      reason_en='Deferred: hegemony under Chenpan (127–168) and in the Wei period, but the record between 170 and 605 is thin (S106 D5 b)', reason_zh='暂缓：臣磐时（127—168年）及魏时称霸，然170至605年记载稀少（S106 D5 b）')

# ================================================================== 6. Yanqi and Yanqi restored (D6)
YQ = YQR = None
if SW['D6'] == 'a':
    YQ = newp('yanqi', fields={'name_en': 'Yanqi', 'name_zh': '焉耆', 'present_day_codes': 'CHN', 'evidence_tier': 'A', 'enwiki': 'Karasahr'},
        spans=[{'start': '220', 'end': '448', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;' + SGZ + ';' + JS + ';' + WS102 + ';' + ZZ,
                'note_en': 'From the end of the Han period (c. 220): ' + F1[0].replace('it is tested', 'Yanqi, a kingdom since the Han, is tested') +
                           ' (S106 D6). It held Weili, Weixu and Shanwang (Weilüe); its king '
                           'Long An sent a son to Jin (280s), and his son Long Hui conquered Kucha and "dominated the western Hu; none east of the Pamirs failed to '
                           'submit" (Jin shu ch. 97). Zhang Jun of Former Liang took its submission (345), and the Long house submitted again to Lü Guang (383–384): '
                           'investitures of the Long house (I1). Ends 448, when Wan Duguī of Northern Wei sacked Yuanqu, King Long Jiushibeina fled to Kucha and '
                           'Tang He was left to govern Yanqi (Wei shu ch. 102, Zizhi tongjian ch. 125). The Long house returned later and is a separate polity '
                           '(Yanqi, restored, from c. 564; §3.3). Nominal start: the 1st century BCE (Han shu; filtered under I6 until c. 220; deferred in S86 D4). '
                           'Evidence tier A (I4 v1.24): first contemporary record the Weilüe (239–265).',
                'note_zh': '自汉末起（约220年）：' + F1[1].replace('此后单独检验', '故自汉即为王国之焉耆此后单独检验') + '（S106 D6）。焉耆役属尉犁、危须、'
                           '山王（《魏略》）；其王龙安太康中遣子入侍，其子龙会袭灭龟兹，“遂霸西胡，葱岭以东莫不服”（《晋书》卷九十七）。前凉张骏伐焉耆降之（345年），'
                           '383—384年又降于吕光：均为对龙氏之册封（I1）。448年北魏万度归屠员渠城，王龙鸠尸卑那奔龟兹，留唐和镇焉耆而止（《魏书》卷一百二、'
                           '《资治通鉴》卷一百二十五）。龙氏后复国，另为一政权（焉耆复国，约564年起；§3.3）。名义起始：前一世纪（《汉书》；I6筛选至约220年；S86 D4暂缓）。'
                           '证据等级A（I4 v1.24）：最早同时代记载为《魏略》（239—265年）。'}],
        phases=[P(220, 345, 'Early Long kings', '早期龙氏诸王',
                  'From the end of the Han (c. 220): the Long kings, the dependants Weili, Weixu and Shanwang, and Long Hui\'s conquest of Kucha, until Former Liang\'s conquest (345).',
                  '自汉末（约220年）起：龙氏诸王，役属尉犁、危须、山王，龙会袭灭龟兹，至前凉征服（345年）。'),
                P(345, 448, 'From Former Liang\'s conquest', '自前凉征服起',
                  'From Zhang Jun\'s conquest (345): a small kingdom submitting to Former Liang and to Lü Guang, until the Northern Wei conquest (448).',
                  '自张骏征服（345年）起：先后降于前凉与吕光之小国，至北魏征服（448年）。')],
        src='enwiki;' + JS, reason='S86 C111 (S106 D6 a)')
    YQR = newp('yanqi_r', fields={'name_en': 'Yanqi', 'name_zh': '焉耆', 'qualifier_en': 'restored', 'qualifier_zh': '复国', 'present_day_codes': 'CHN', 'evidence_tier': 'A'},
        spans=[{'start': '564', 'end': '648', 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;' + ZS50 + ';' + SS83 + ';' + JTS + ';' + ZZ,
                'note_en': 'From the first record of the restored kingdom (564): its king, of the Long house and "a descendant of Long Xi", sent envoys with horses to '
                           'Northern Zhou (Zhou shu ch. 50). Between Northern Wei\'s conquest (448) and this record Yanqi was governed by Wei\'s Tang He and later by a '
                           'son of Qu Jia of Gaochang whom its people asked for after the Hephthalites ravaged it (zhwiki, after the Bei shi): outsiders installed '
                           'from abroad (I5 V1). The interruption cannot be shown to be under 25 years, so this is a new polity linked by restoration_of (§3.3). A '
                           'small state of nine walled towns, often subject to the Western Turks; King Long Tuqizhi sent envoys to Tang (632) and was raided by '
                           'Gaochang. Tang\'s Guo Xiaoke captured him (644) and left his brother Lipozhun in charge, whom the Western Turks replaced by Xuepo Azhi. '
                           'Ends 648, when Ashina She\'er killed Xuepo Azhi and set up his cousin Xiannazhun, and Yanqi came under Tang\'s protectorate (Jiu Tangshu '
                           'ch. 198, Zizhi tongjian ch. 199). Nominally continued until c. 790 under Tang-invested Long kings. Evidence tier A (I4 v1.24): first '
                           'contemporary record 564 (Northern Zhou records used by the Zhou shu).',
                'note_zh': '自复国首见记载起（564年）：其王姓龙，“即前凉张轨所讨龙熙之胤”，遣使献名马于北周（《周书》卷五十）。自北魏征服（448年）至此，焉耆先由魏之唐和镇守，'
                           '后因嚈哒所破，国人请王于高昌麹嘉，嘉遣第二子为王（中文维基，据《北史》）：皆外来所立（I5 V1）。中断无从证明不足25年，故另为一政权，'
                           '以restoration_of相连（§3.3）。国小，九城，常役属西突厥；632年王龙突骑支遣使入唐，屡为高昌所掠。644年唐郭孝恪擒之，留其弟栗婆准摄国事，'
                           '西突厥代以薛婆阿那支。648年阿史那社尔斩薛婆阿那支，立其从父弟先那准，焉耆归唐都护而止（《旧唐书》卷一百九十八、《资治通鉴》卷一百九十九）。'
                           '名义上由唐所册龙氏诸王延续至约790年。证据等级A（I4 v1.24）：最早同时代记载为564年（《周书》所据北周记录）。'}],
        phases=[P(564, 648, 'Restored kingdom', '复国时期',
                  'From the first record of the restored Long kingdom (564): nine walled towns subject to the Western Turks, raided by Gaochang and taken by Tang (644), until the Tang protectorate (648).',
                  '自龙氏复国首见记载（564年）起：九城小国，役属西突厥，为高昌所掠，644年为唐所破，至归唐都护（648年）。')],
        src='enwiki;' + ZS50, reason='S86 C111 (S106 D6 a; §3.3 restoration after 448)')
    for pid, s, e in ((YQ, 220, 448), (YQR, 564, 648)):
        d.add_name(pid, 'alternative', 'Agni', '阿耆尼', source='enwiki', note_en='The name in Xuanzang\'s account', note_zh='玄奘所称')
        d.add_name(pid, 'alternative', 'Karasahr', '喀喇沙尔', source='enwiki', note_en='The later Turkic name of the town', note_zh='后世突厥语城名')
        attr(pid, 'capital', 'place.yuanqu', 'seat', s, e, src='enwiki;' + HS)
        attr(pid, 'government_type', 'gov.mon', '', s, e, src=JS + ';' + WS102, nen='Kings of the Long house over nine walled towns; "no laws" (Wei shu)', nzh='龙氏之王统九城；“无纲纪法令”（《魏书》）')
        attr(pid, 'ethnic_group', 'eth.tocharian', 'ruling', s, e, cert='probable', src='enwiki')
        attr(pid, 'language', 'lang.tocharian_a', 'official', s, e, cert='probable', src='enwiki', nen='Agnean (Tocharian A); "their script is that of the Brahmins" (Wei shu)', nzh='焉耆语（吐火罗语A）；“文字与婆罗门同”（《魏书》）')
        attr(pid, 'religion', 'rel.buddhism', 'official', s, e, cert='probable', src=WS102, nen='"They serve heavenly gods and also revere Buddhism" (Wei shu)', nzh='“俗事天神，并崇信佛法”（《魏书》）')
    for en, zh, s, e, sp, ep, cert, nen, nzh, src in [
            ('Long An', '龙安', 280, 289, 'circa', 'circa', 'disputed', 'Sent a son to the Jin court in the Taikang era (280–289)', '太康中遣子入侍', 'zhwiki;' + JS),
            ('Long Hui', '龙会', 289, 306, 'circa', 'circa', 'disputed', 'Conquered Kucha and dominated the states east of the Pamirs; killed by the Kuchan Luo Yun', '袭灭龟兹，霸西胡；为龟兹人罗云所杀', 'zhwiki;' + JS),
            ('Long Xi', '龙熙', 306, 345, 'circa', 'circa', 'disputed', 'Son of Long Hui; surrendered to Former Liang\'s Yang Xuan (345); the Jin shu has him submit again to Lü Guang', '龙会之子；345年降于前凉杨宣；《晋书》谓其复降吕光', 'zhwiki;' + JS + ';' + ZZ),
            ('Long Jiushibeina', '龙鸠尸卑那', 385, 448, 'circa', '', 'disputed', 'Descendant of Long Xi; fled to Kucha before Wan Duguī (448)', '龙熙之胤；448年避万度归奔龟兹', 'zhwiki;' + WS102 + ';' + ZZ)]:
        add(YQ, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, nen=nen, nzh=nzh, src=src)
    for en, zh, s, e, sp, ep, cert, nen, nzh, src in [
            ('Long Tuqizhi', '龙突骑支', '', 644, 'unknown', '', '', 'Attested from 632; captured by Guo Xiaoke (644); restored by Tang after the polity\'s end (650)', '632年起见于记载；644年为郭孝恪所擒；本政权终结后650年唐复立之', JTS + ';' + ZZ),
            ('Long Lipozhun', '龙栗婆准', 644, 645, '', '', '', 'Brother of Tuqizhi, left in charge by Guo Xiaoke; seized by the Western Turks and killed at Kucha', '突骑支之弟，郭孝恪留摄国事；为西突厥所执，送龟兹杀之', JTS),
            ('Long Xuepo Azhi', '龙薛婆阿那支', 645, 648, '', '', '', 'Cousin of Lipozhun, set up with Western Turkic support; killed by Ashina She\'er (648)', '栗婆准从父兄，赖西突厥得立；648年为阿史那社尔所斩', JTS + ';' + ZZ)]:
        add(YQR, en, zh, s=s, e=e, sp=sp, ep=ep, cert=cert, nen=nen, nzh=nzh, src=src)
    d.add_relation(YQ, FLIANG, 'vassal_of', start=345, end=376, certainty='probable', source=JS + ';' + ZZ, note_en='Nominal: submission to Zhang Jun (345)', note_zh='名义上：降于张骏（345年）')
    d.add_relation(YQ, NWEI, 'merged_into', start=448, source=WS102 + ';' + ZZ, note_en='Conquered by Wan Duguī; Tang He left to govern it', note_zh='为万度归所破；留唐和镇之')
    d.add_relation(YQR, YQ, 'restoration_of', certainty='disputed', source=ZS50, note_en='Kings of the Long house, "descendants of Long Xi" (Zhou shu)', note_zh='龙氏之王，“龙熙之胤”（《周书》）')
    d.add_relation(YQR, WTURK, 'vassal_of', start=603, end=648, certainty='probable', source=JTS, note_en='Nominal: "often subject to the Western Turks" (Jiu Tangshu)', note_zh='名义上：“常役属于西突厥”（《旧唐书》）')
    d.add_relation(YQR, TANG, 'merged_into', start=648, source=JTS + ';' + ZZ, note_en='Under the Anxi protectorate', note_zh='归安西都护府')
else:
    X(name_en='Yanqi (Karasahr)', name_zh='焉耆', start=220, end=648, start_precision='circa', outcome='defer', related_polity_id=NWEI, source='enwiki;' + JS + ';' + WS102,
      reason_en='Deferred: tested singly after the Han; an interruption of unknown length after 448 (S106 D6 b)', reason_zh='暂缓：汉以后单独检验；448年后有长度不明之中断（S106 D6 b）')

# ================================================================== 7. exclusions (standards §2a)
X(name_en='Protectorate of the Western Regions', name_zh='西域都护府', start=-60, end=107, outcome='non_polity', related_polity_id=WHAN, source='enwiki;' + HS + ';' + HHS,
  reason_en='A Han administration over the Tarim states (60 BCE–23, 74–76, 91–107), headed by an appointed Protector-General: not a polity. Its periods of '
            'real control are dependency gaps of the states in the data (91–107; S106). Screening C063; Cliopatria "Protectorate of the Western Regions"',
  reason_zh='汉朝统辖塔里木诸国之机构（前60—23年、74—76年、91—107年），长官都护由朝廷任命：非政权。其实际统辖时期为本库诸国之依附中断（91—107年；S106）。'
            '筛选C063；Cliopatria“西域都护府”')
X(name_en='Jushi (Anterior)', name_zh='车师前国', start=-108, end=450, outcome='i1' if SW['D7'] == 'a' else 'defer', related_polity_id=GAOCHANG,
  source='enwiki;zhwiki;' + HHS + ';' + WS102 + ';' + ZZ,
  reason_en=('Under the Han, the Wuji Colonels garrisoned Gaochang and Jushi and deposed and installed its kings (96, 126, 153; Hou Hanshu ch. 88: I2 T2). After '
             'the Han the Wei and Jin colonels at Gaochang, "in the Jushi borderland" (Weilüe), and from 327 Former Liang\'s Gaochang commandery held most of the '
             'Turfan basin; the Jushi kings guided Lü Guang (383) and fought under Northern Wei command (Che Yiluo, 448) until Juqu Anzhou took Jiaohe (450): a '
             'client without its own foreign relations and war in practice (I1; S106 D7 a). Screening C112' if SW['D7'] == 'a' else
             'Deferred: Han garrisons and installed kings; after the Han a small kingdom beside the Chinese commandery at Gaochang whose independence cannot be '
             'judged from the records (S106 D7 b). Screening C112'),
  reason_zh=('汉代戊己校尉屯驻高昌与车师，废立其王（96、126、153年；《后汉书》卷八十八：I2 T2）。汉以后魏晋校尉驻“车师界”之高昌（《魏略》），327年起前凉高昌郡'
             '据吐鲁番盆地大部；车师王为吕光乡导（383年），随北魏出征（车伊洛，448年），至沮渠安周取交河（450年）：实际上无自主外交与征战之附庸（I1；S106 D7 a）。筛选C112'
             if SW['D7'] == 'a' else
             '暂缓：汉代有驻军并废立其王；汉以后为高昌中原郡县旁之小国，据现存记载无从判定其独立（S106 D7 b）。筛选C112'))
X(name_en='Jushi Posterior', name_zh='车师后国', start=-62, end=260, end_precision='circa', outcome='i4', related_polity_id=EHAN, source='zhwiki;' + HHS + ';' + SGZ,
  reason_en='Under the Han its kings were deposed and installed by Han officers (96, 126, 153: I2 T2). After the Han it is known only from one passage of the '
            'Weilüe (its king Yiduoza with Wei titles, six dependent states), with no dated event or ruler afterwards, so no span can be fixed (I4)',
  reason_zh='汉代其王屡为汉吏所废立（96、126、153年：I2 T2）。汉以后仅见于《魏略》一段（其王壹多杂受魏官号，并有六国），此后无可系年之事与王，无从确定存续期（I4）')
X(name_en='Kabhanda (Hepantuo)', name_zh='渴槃陁', start=436, start_precision='circa', outcome='defer', related_polity_id=HEPH, source='enwiki;' + WS102,
  reason_en='The Tashkurgan kingdom in the Pamirs, which sent envoys to Wei in the Taiyan era and was "attached to the Hephthalites" (Wei shu); to be tested '
            'with the Tang-era records (Xuanzang\'s Kabhanda) in G3 (S106 sweep of the Wei shu\'s sixteen states)',
  reason_zh='葱岭塔什库尔干之国，太延中遣使于魏，“附于嚈哒”（《魏书》）；待G3据唐代记载（玄奘之朅盘陀）检验（S106依《魏书》十六国核查）')

# ================================================================== 8. events (§4a)
ev('Kang named Grand Commandant of the Western Regions', '康为西域大都尉', 'evt.treaty', 29, 29, [(SC, 'party'), (EHAN, 'party')] if SC else [],
   'Dou Rong, acting for the Han court, made Kang of Yarkand Grand Commandant of the Western Regions, with the fifty-five states subject to him.',
   '窦融承制立莎车王康为汉莎车建功怀德王、西域大都尉，五十五国皆属焉。', src=HHS) if SC else None
if SC:
    ev('Xian\'s conquest of Kucha', '莎车王贤并龟兹', 'evt.invasion', 46, 46, [(SC, 'party')],
       'Xian of Yarkand, after defeating Shanshan, killed the king of Kucha and annexed his kingdom, later making his own son Zeluo its king.',
       '莎车王贤破鄯善后攻杀龟兹王，兼其国，后立其子则罗为龟兹王。', src=HHS)
ev('Revolt of Xiumoba', '休莫霸起兵', 'evt.revolt', 60, 60, [(KH, 'party', 'start'), (SC, 'affected')],
   'The Khotanese killed Yarkand\'s general Junde, and the noble Xiumoba made himself king and routed two Yarkand armies.', '于阗人杀莎车将君得，大人休莫霸自立为王，两败莎车兵。', src=HHS)
ev('Khotanese conquest of Yarkand', '于阗灭莎车', 'evt.invasion', 61, 61, [(KH, 'party'), (SC, 'affected', 'end')],
   'King Guangde of Khotan lured Xian out of his city, seized him and annexed Yarkand; thirteen states of the southern route then submitted to Khotan.',
   '于阗王广德诱执莎车王贤，并其国；南道十三国遂服从于阗。', src=HHS)
ev('Kucha\'s revolt against Yarkand', '龟兹叛莎车', 'evt.revolt', 50, 50, [(KU, 'party', 'start'), (SC, 'affected'), (XIONGNU, 'party')],
   'The Kuchans killed Zeluo and Sijian, Xian\'s nominees, and asked the Xiongnu for a king, who set up the Kuchan noble Shendu.',
   '龟兹国人共杀则罗、驷鞬，遣使匈奴请立王，匈奴立龟兹贵人身毒为王。', src=HHS, start_precision='circa')
if S2:
    ev('Shanshan\'s annexations on the southern route', '鄯善兼并南道诸国', 'evt.annexation', 61, 61, [(SS, 'party', 'start')],
       'After Xian\'s death the states fought one another, and Xiaoyuan, Jingjue, Ronglu and Qiemo were annexed by Shanshan.', '贤死后诸国更相攻伐，小宛、精绝、戎庐、且末为鄯善所并。',
       src=HHS, start_precision='circa')
else:
    ev('Assassination of King Changgui of Loulan', '傅介子刺楼兰王', 'evt.assassination', -77, -77, [(SS, 'affected', 'start'), (WHAN, 'party')],
       'The Han envoy Fu Jiezi killed King Changgui at a banquet; Han installed his brother Weituqi and renamed the kingdom Shanshan.', '汉使傅介子于宴席刺杀楼兰王尝归，立其弟尉屠耆，更名其国为鄯善。', src=HS)
    d.link_event('E00127', SS, 'affected', 'end', source=HS)
    ev('Revolt of the Western Regions against Wang Mang', '西域背莽', 'evt.independence', 13, 16, [(SS, 'party', 'start'), (XIN, 'affected')],
       'Yanqi killed the Protector-General Dan Qin (13) and ambushed Wang Jun\'s army (16); the Western Regions broke with China and fell back under the Xiongnu.',
       '焉耆杀都护但钦（13年），伏兵击王骏（16年）；西域遂与中国绝，复役属匈奴。', src=HHS)
ev('Ban Chao made Protector-General', '班超为西域都护', 'evt.annexation', 91, 91, [(KH, 'affected', 'end'), (KU, 'affected', 'end'), (SS, 'affected', 'end'), (EHAN, 'party')],
   'After Dou Xian\'s victories over the Northern Xiongnu, Ban Chao was made Protector-General, resided at Kucha and installed Bai Ba as its king; by 94 the fifty states had all given hostages.',
   '窦宪破北匈奴后，班超为都护，居龟兹，立白霸为龟兹王；至94年五十余国悉纳质内属。', src=HHS)
ev('Abolition of the Protectorate of the Western Regions', '罢西域都护', 'evt.independence', 107, 107, [(KH, 'party', 'start'), (KU, 'party', 'start'), (SS, 'party', 'start'), (EHAN, 'affected')],
   'The Western Regions rose against the Protectors Ren Shang and Duan Xi; the Han court abolished the Protector-General and gave up the Western Regions.',
   '西域背畔，频攻围都护任尚、段禧等，朝廷诏罢都护，遂弃西域。', src=HHS)
for pid in (KH, KU, SS):
    d.link_event('E00143', pid, 'affected', source='enwiki;' + HHS)
if SL:
    ev('Shule\'s expedition against Khotan', '疏勒伐于阗', 'evt.war', 132, 132, [(SL, 'party'), (KH, 'affected')],
       'At the Han governor\'s request Chenpan of Shule led 20,000 men against Khotan, plundered it and restored a king of the old house in Jumi.',
       '敦煌太守徐由遣疏勒王臣磐发二万人击于阗，破之，放兵大掠，更立兴宗人成国为拘弥王。', src=HHS)
ev('Killing of the Chief Clerk Wang Jing', '于阗杀长史王敬', 'evt.assassination', 152, 152, [(KH, 'party'), (EHAN, 'affected')],
   'The Chief Clerk Wang Jing killed King Jian of Khotan at a banquet; the Khotanese burned his camp, beheaded him and set up Jian\'s son Anguo, and the Han did not retaliate.',
   '长史王敬设宴斩于阗王建；于阗侯将焚营舍，斩王敬，立建子安国，汉不能讨。', src=HHS)
if SL:
    ev('Siege of Zhenzhong', '桢中之围', 'evt.siege', 170, 170, [(SL, 'affected'), (EHAN, 'party')],
       'A Han force with the troops of Yanqi, Kucha and Jushi besieged Hede of Shule in Zhenzhong for over forty days and withdrew.', '汉兵与焉耆、龟兹、车师诸国兵三万余人讨疏勒，攻桢中城四十余日不能下，引去。', src=HHS)
ev('Khotanese conquest of Jumi', '于阗破拘弥', 'evt.invasion', 175, 175, [(KH, 'party')],
   'King Anguo of Khotan attacked Jumi, killed its king and many of its people; Han officers set up a former hostage over the thousand survivors.',
   '于阗王安国攻拘弥，大破之，杀其王，死者甚众；戊己校尉、西域长史立拘弥侍子定兴为王，时人众裁千口。', src=HHS)
if YQ:
    ev('Former Liang\'s conquest of Yanqi', '前凉伐焉耆', 'evt.invasion', 345, 345, [(YQ, 'affected', 'phase'), (FLIANG, 'party')],
       'Zhang Jun\'s general Yang Xuan, with Zhang Zhi in the van, defeated King Long Xi, who surrendered with 40,000 of his people.', '张骏遣杨宣率众，张植为前锋，败焉耆王龙熙，熙率群下四万人肉袒降。',
       src=JS + ';' + ZZ)
ev('Lü Guang\'s conquest of Kucha', '吕光破龟兹', 'evt.invasion', 383, 384, [(KU, 'affected', 'phase'), (FQIN, 'party'), (SS, 'party'), (YQ, 'affected')],
   'Lü Guang of Former Qin crossed the desert with the kings of Shanshan and Jushi as guides; Yanqi submitted, and he defeated Kucha and its Hun allies, drove out Bai Chun and set up his brother Bai Zhen.',
   '前秦吕光以鄯善王、车师前部王为乡导越流沙；焉耆等国降，光破龟兹及狯胡援军，帛纯出走，立其弟震为龟兹王。', src=ZZ + ';' + JS)
d.link_event('E00297', SS, 'affected', note_en='Juqu Wuhui took Shanshan on his way west; King Bilong fled to Qiemo', note_zh='沮渠无讳西行据鄯善，王比龙奔且末', source=ZZ + ';' + WS102)
d.link_event('E00240', KH, 'affected', 'phase', note_en='Muliyan entered Khotan, killed its king and held it; tens of thousands died', note_zh='慕利延西入于阗，杀其王，据其地，死者数万人',
             source=ZZ + ';' + WS102)
ev('Northern Wei conquest of Shanshan', '北魏取鄯善', 'evt.invasion', 445, 445, [(SS, 'affected', 'end'), (NWEI, 'party')],
   'Wan Duguī crossed the desert with 5,000 horsemen; King Zhenda surrendered and was taken to the Wei capital, and a Wei garrison stayed.', '万度归以轻骑五千渡流沙，鄯善王真达面缚出降，与诣京都，留军屯守。', src=WS102 + ';' + ZZ)
ev('Northern Wei conquest of Yanqi', '北魏破焉耆', 'evt.invasion', 448, 448, [(YQ, 'affected', 'end'), (NWEI, 'party'), (KU, 'affected')],
   'Wan Duguī sacked Yuanqu; King Long Jiushibeina fled to Kucha, which Wan Duguī then raided, leaving Tang He to govern Yanqi.', '万度归屠员渠城，焉耆王鸠尸卑那奔龟兹；度归西讨龟兹，留唐和镇焉耆。', src=WS102 + ';' + ZZ)
if YQR:
    ev('Tang conquest of Yanqi', '唐破焉耆', 'evt.invasion', 644, 644, [(YQR, 'affected'), (TANG, 'party'), (WTURK, 'affected')],
       'Guo Xiaoke crossed the lake by night, took Yanqi and captured King Long Tuqizhi, leaving his brother Lipozhun in charge.', '郭孝恪夜浮水渡城，擒焉耆王突骑支，留其弟栗婆准摄国事。', src=JTS)
ev('Tang conquest of Kucha', '唐破龟兹', 'evt.invasion', 648, 648, [(KU, 'affected', 'end'), (KH, 'affected', 'end'), (SL, 'affected', 'end'), (YQR, 'affected', 'end'), (TANG, 'party'), (WTURK, 'affected')],
   'Ashina She\'er killed the Turkic-backed king of Yanqi, captured King Helibushibi of Kucha at Bohuan and took over 700 towns; the Anxi protectorate moved to Kucha and the Four Garrisons were set up. Khotan\'s king came to the Tang court.',
   '阿史那社尔斩焉耆王薛婆阿那支，于拨换城擒龟兹王诃黎布失毕，得七百余城；移安西都护府于龟兹，置四镇。于阗王随使入朝。', src=JTS + ';' + ZZ)
if not K3:
    ev('Return of Helibushibi', '诃黎布失毕复为王', 'evt.restoration', 650, 650, [(KU, 'party', 'start'), (TANG, 'party')],
       'Tang sent Helibushibi back to Kucha as king after its chiefs fought over the throne.', '龟兹酋长争立，唐诏复以布失毕为龟兹王，遣归国。', src=ZZ)
    ev('Re-establishment of the Anxi protectorate at Kucha', '安西都护府复治龟兹', 'evt.annexation', 658, 658, [(KU, 'affected', 'end'), (TANG, 'party')],
       'After the defeat of Ashina Helu, Tang moved the Anxi protectorate back to Kucha and re-established the Four Garrisons.', '阿史那贺鲁败后，唐复移安西都护府于龟兹，复置四镇。', src='enwiki')
ev('Independence of Khotan from Tibet', '于阗脱离吐蕃', 'evt.independence', 851, 851, [(KV, 'party', 'start')],
   'As the Tibetan Empire broke up, Khotan regained its independence under its own kings.', '吐蕃崩溃之际，于阗在本国王统下复独立。', src='enwiki;' + BZ, start_precision='circa')
ev('Marriage alliance of Khotan and Dunhuang', '于阗与敦煌联姻', 'evt.treaty', 934, 934, [(KV, 'party'), (GUIYI, 'party')],
   'Viśa Saṃbhava married a daughter of Cao Yijin, ruler of the Guiyi Circuit; Cao Yanlu later married his daughter.', '尉迟僧乌波娶归义军节度使曹议金之女；曹延禄后娶其女。', src='enwiki')
ev('Khotanese capture of Kashgar', '于阗取疏勒', 'evt.invasion', 970, 970, [(KV, 'party'), (KKH, 'affected')],
   'Khotan took Kashgar from the Kara-Khanids for a time and offered China a dancing elephant captured there (971).', '于阗一度自喀喇汗国夺取疏勒，971年以所获舞象献于中原。',
   src='enwiki;' + BZ, start_precision='circa')
ev('Kara-Khanid conquest of Khotan', '喀喇汗国征服于阗', 'evt.invasion', 1006, 1006, [(KV, 'affected', 'end'), (KKH, 'party')],
   'After a long war Yusuf Qadir Khan of Kashgar took Khotan, ending the Buddhist kingdom.', '经长期战争，喀什噶尔之玉素甫·卡迪尔汗攻取于阗，佛教王国告终。', src='enwiki;britannica;' + BZ)

# ================================================================== 9. measures (§7b): one row per phase
DENS_N = 'Population estimate: an order of magnitude; every credible value gives the same grade (D11).'
DENS_Z = '人口估计：数量级；一切可信数值所得等级相同（D11）。'
OASIS_N = ' Area counts the oases and the desert margins they controlled; the grade is uncertain (D/C).'
OASIS_Z = '面积计其所控绿洲及沙漠边缘；等级不确定（D/C）。'
if SC:
    M(ids(SC)[0], 40, 50, 'estimate', 'enwiki', 'disputed', 0.1, 50, 'estimate', HS, 'disputed',
      'Estimate: the Yarkand oasis with the annexed Jumi and Xiye (about 40 thousand km²); kingdoms under installed kings are not counted (§7b). Population estimate: 16,373 people in the Han shu, with the annexed states. ' + DENS_N,
      '估计：莎车绿洲及所并拘弥、西夜（约4万平方公里）；所立王之属国不计（§7b）。人口估计：《汉书》口一万六千余，加所并诸国。' + DENS_Z)
kh = ids(KH)
M(kh[0], 120, 80, 'estimate', 'enwiki', 'disputed', 0.12, 80, 'estimate', HHS, 'disputed',
  'Estimate: Khotan with the annexed Yarkand, Qule and Pishan (about 120 thousand km²); the thirteen submitting states are not counted.' + OASIS_N + ' Population estimate: 83,000 people (Hou Hanshu) with Yarkand. ' + DENS_N,
  '估计：于阗及所并莎车、渠勒、皮山（约12万平方公里）；服从之十三国不计。' + OASIS_Z + '人口估计：口八万三千（《后汉书》）加莎车。' + DENS_Z)
for sid, y in ((kh[1], 300), (kh[2], 600)):
    M(sid, 170, y, 'estimate', WS102, 'disputed', 0.15, y, 'estimate', HHS, 'disputed',
      'Estimate: "its land extends a thousand li" (Wei shu), about 415 km a side with Rongliu, Jumi, Qule and Pishan (about 170 thousand km²). Population estimate: 83,000 in the 2nd century (Hou Hanshu); "five great cities and dozens of small ones" (Wei shu). ' + DENS_N,
      '估计：“其地方亘千里”（《魏书》），约415公里见方，含戎卢、拘弥、渠勒、皮山（约17万平方公里）。人口估计：二世纪口八万三千（《后汉书》）；“部内有大城五，小城数十”（《魏书》）。' + DENS_Z)
for sid, y in zip(ids(KV)[-2:], (900, 950)):
    M(sid, 300, y, 'gis', 'cliopatria', 'disputed', 0.25, y, 'estimate', 'enwiki', 'disputed',
      'Area: Cliopatria\'s Kingdom of Khotan, 888–1009 (302,510 km², with wide desert margins). Population estimate: the oasis of Khotan and its towns. ' + DENS_N,
      '面积：Cliopatria“于阗王国”888—1009年（302,510平方公里，含大片沙漠边缘）。人口估计：于阗绿洲及其城镇。' + DENS_Z)
ku = ids(KU)
M(ku[0], 60, 70, 'estimate', 'enwiki', 'disputed', 0.08, 70, 'estimate', HS, 'disputed',
  'Estimate: the Kucha oasis and Luntai (about 60 thousand km²); Gumo and Wensu under kings it installed are not counted (§7b). Population estimate: 81,317 people (Han shu). ' + DENS_N,
  '估计：龟兹绿洲及轮台（约6万平方公里）；其所立王之姑墨、温宿不计（§7b）。人口估计：口八万一千三百一十七（《汉书》）。' + DENS_Z)
for sid, y in zip(ku[1:], (250, 600, 655)):
    M(sid, 120, y, 'estimate', 'enwiki', 'disputed', 0.1, y, 'estimate', 'enwiki', 'disputed',
      'Estimate: Kucha with the annexed Gumo, Wensu and Weitou (Weilüe), from Luntai to Aksu (about 120 thousand km²).' + OASIS_N + ' ' + DENS_N,
      '估计：龟兹并姑墨、温宿、尉头（《魏略》），自轮台至阿克苏（约12万平方公里）。' + OASIS_Z + DENS_Z)
ss = ids(SS)
SSY = ([80, 300] if S2 else [-70, 80, 300])
for sid, y in zip(ss, SSY):
    a = 50 if y < 0 else 120
    M(sid, a, y, 'estimate', 'enwiki', 'disputed', 0.05, y, 'estimate', HS, 'disputed',
      (f'Estimate: the Lop Nur oases ({a} thousand km²).' if y < 0 else 'Estimate: Shanshan with the annexed Qiemo, Xiaoyuan, Jingjue and Ronglu along the southern route from Lop Nur to Niya (about 120 thousand km²).') +
      OASIS_N + ' Population estimate: 14,100 people in the Han shu, with the annexed states. ' + DENS_N,
      (f'估计：罗布泊诸绿洲（约{a}千平方公里）。' if y < 0 else '估计：鄯善并且末、小宛、精绝、戎卢，沿南道自罗布泊至尼雅（约12万平方公里）。') +
      OASIS_Z + '人口估计：《汉书》口一万四千一百，加所并诸国。' + DENS_Z)
if SL:
    for sid, (a, y, p) in zip(ids(SL), [(125, 150, 0.12), (150, 250, 0.15)]):
        M(sid, a, y, 'estimate', 'enwiki', 'disputed', p, y, 'estimate', HHS, 'disputed',
          (f'Estimate: Shule with Yarkand ({a} thousand km²).' if a == 125 else 'Estimate: Shule with the twelve states of the Weilüe, Zhenzhong and Yarkand among them (about 150 thousand km²).') +
          OASIS_N + ' Population estimate: 21,000 households (Hou Hanshu), about 0.1–0.15 million. ' + DENS_N,
          (f'估计：疏勒并莎车（约{a}千平方公里）。' if a == 125 else '估计：疏勒并《魏略》所载十二国，桢中、莎车在内（约15万平方公里）。') + OASIS_Z + '人口估计：领户二万一千（《后汉书》）。' + DENS_Z)
if YQ:
    for sid, y in zip(ids(YQ), (300, 400)):
        M(sid, 30, y, 'estimate', JS, 'disputed', 0.05, y, 'estimate', HHS, 'disputed',
          '"Four hundred li square" (Jin shu), about 170 km a side (about 30 thousand km²). Population estimate: 52,000 people in the 2nd century (Hou Hanshu). ' + DENS_N,
          '“方四百里”（《晋书》），约170公里见方（约3万平方公里）。人口估计：二世纪口五万二千（《后汉书》）。' + DENS_Z)
    M(ids(YQR)[0], 30, 630, 'estimate', JS, 'disputed', 0.03, 630, 'estimate', JTS, 'disputed',
      'Estimate: the Yanqi basin with its nine walled towns (about 30 thousand km²). Population estimate: "over 2,000 soldiers" (Jiu Tangshu). ' + DENS_N,
      '估计：焉耆盆地及九城（约3万平方公里）。人口估计：“胜兵二千余人”（《旧唐书》）。' + DENS_Z)

# ================================================================== 10. ratings (rubric v2.1, prompt rating-v1)
LE, LZ_ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda en='ordinary for its region.', zh='本地区一般水平。': G('C', LE + en, LZ_ + zh)
TECH_T = G('C', LE + 'the standard technology of the time.', LZ_ + '当时通行之技术。')
OASIS_E = C_LE('irrigated oasis farming and caravan trade.', '绿洲灌溉农业与商队贸易。')
RAT = {}
if SC:
    RAT[SC] = [dict(econ=OASIS_E, mil=G('B', 'Subdued the states east of the Pamirs and attacked Shanshan, Kucha and Ferghana (Hou Hanshu).', '服葱岭以东诸国，攻鄯善、龟兹、大宛（《后汉书》）。'),
                    cult=C_LE(), tech=TECH_T, gov=G('C', 'Kings with Han titles ruling subject states through installed kings and generals.', '受汉号之王，以所立之王与镇守之将统治属国。'),
                    soc=G('D', 'Heavy levies on the subject states; kings killed on suspicion (Hou Hanshu).', '重求赋税，疑诸国欲叛即杀其王（《后汉书》）。'))]
KHR = [dict(econ=C_LE('jade and oasis farming.', '玉石与绿洲农业。'), mil=G('B', 'Destroyed Yarkand; thirteen states from Jingjue to Shule submitted (Hou Hanshu).', '灭莎车；自精绝至疏勒十三国服从（《后汉书》）。'),
            cult=C_LE(), tech=TECH_T, gov=G('C', 'Kings with marquises, generals and city chiefs (Han shu).', '王置辅国侯、将、城长（《汉书》）。'), soc=C_LE()),
       dict(econ=G('B', 'Jade and silk of the southern route; Sino-Kharosthi coins; sericulture by the 5th century.', '南道之玉石与丝绸；汉佉二体钱；五世纪已有蚕桑。'),
            mil=G('C', 'Killed the kings of Jumi (129, 175) and a Han Chief Clerk (152).', '杀拘弥王（129、175年）及汉长史（152年）。'),
            cult=G('B', 'A centre of Mahayana Buddhism: tens of thousands of monks and fourteen great monasteries (Faxian, 399).', '大乘佛教中心：僧众数万，大寺十四（法显，399年）。'),
            tech=TECH_T, gov=G('C', 'Hereditary kings who annexed four neighbours (Weilüe).', '世袭之王，兼并四邻（《魏略》）。'), soc=C_LE()),
       dict(econ=G('B', 'Jade, silk, carpets and felts famed along the Silk Road (Xuanzang).', '玉石、丝绸、地毯、毡毯闻名于丝路（玄奘）。'),
            mil=G('D', 'Sacked by the Tuyuhun (445) and raided by the Rouran; subject to Hephthalites and Turks.', '为吐谷浑所破（445年），为柔然所侵；役属嚈哒、突厥。'),
            cult=G('B', 'Buddhist centre; Khotanese written in Brahmi from the 6th century.', '佛教中心；六世纪起以婆罗米文书写于阗语。'), tech=TECH_T,
            gov=G('C', 'Viśa kings over five great cities and dozens of towns (Wei shu).', '尉迟氏之王统大城五、小城数十（《魏书》）。'), soc=C_LE())]
KVR = [dict(econ=C_LE('jade and oasis farming.', '玉石与绿洲农业。'), mil=C_LE(), cult=G('B', 'Late Khotanese Buddhist literature and documents (Dunhuang).', '晚期于阗语佛教文献与文书（敦煌）。'),
            tech=TECH_T, gov=C_LE('kings of the Viśa house.', '尉迟氏诸王。'), soc=C_LE()),
       dict(econ=C_LE('jade and silk trade with Dunhuang and China.', '与敦煌、中原之玉石丝绸贸易。'), mil=G('C', 'Took Kashgar for a time (c. 970); fell after a long war (1006).', '一度取疏勒（约970年）；久战后陷落（1006年）。'),
            cult=G('B', 'Patron of the Mogao caves at Dunhuang; Late Khotanese Buddhist literature.', '供养敦煌莫高窟；晚期于阗语佛教文献。'), tech=TECH_T,
            gov=G('C', 'Era names, imperial titles and Chinese-style edicts.', '年号、帝号与汉式敕书。'), soc=C_LE())]
if K1:
    RAT[KH] = KHR + KVR
else:
    RAT[KH] = KHR; RAT[KV] = KVR
KUR = [dict(econ=C_LE('oasis farming and iron working.', '绿洲农业与冶铁。'), mil=G('B', 'Held the northern route; with Yanqi destroyed the Protector-General Chen Mu (75).', '据有北道；与焉耆攻没都护陈睦（75年）。'),
            cult=C_LE(), tech=TECH_T, gov=G('C', 'Kings with many marquises, generals and captains (Han shu).', '王置诸侯、将、千长甚众（《汉书》）。'), soc=C_LE()),
       dict(econ=G('B', 'The largest Tarim oasis; its iron and lead supplied the neighbouring states.', '塔里木最大绿洲；铁、铅供给邻国。'),
            mil=G('C', 'Held Gumo, Wensu and Weitou; conquered by Long Hui of Yanqi.', '役属姑墨、温宿、尉头；为焉耆龙会所灭。'),
            cult=G('B', 'Kizil caves begun; Kumarajiva and other Kuchean translators of Buddhist texts.', '克孜尔石窟开凿；鸠摩罗什等龟兹译经僧。'), tech=TECH_T,
            gov=C_LE('hereditary kings of the Bai house.', '白氏世袭之王。'), soc=C_LE()),
       dict(econ=G('B', 'Land tax in grain and silver coin; copper, iron and horses (Wei shu).', '准地征租，无田者税银钱；铜、铁、良马（《魏书》）。'),
            mil=G('C', 'Raided by Wei (448); 50,000 men fought Tang (648).', '为魏所攻（448年）；以五万人拒唐（648年）。'),
            cult=G('B', 'Kizil murals; Kuchean music taken up at the Sui and Tang courts.', '克孜尔壁画；龟兹乐盛行于隋唐宫廷。'), tech=TECH_T,
            gov=G('C', 'Fixed land taxes and harsh laws: a hand and a foot cut for robbery (Wei shu).', '准地征租，刑法严酷：劫贼断一臂并刖一足（《魏书》）。'), soc=C_LE())]
if not K3:
    KUR.append(dict(econ=C_LE(), mil=G('D', 'Restored as a Tang client after its defeat.', '战败后作为唐之附庸复国。'), cult=C_LE(), tech=TECH_T,
                    gov=G('D', 'King sent back by Tang after his capture.', '其王被擒后由唐遣归。'), soc=C_LE()))
RAT[KU] = KUR
SSR = []
if S2:
    SSR.append(dict(econ=C_LE('herding, jade and caravan supply on the southern route.', '畜牧、玉石与南道商队供给。'), mil=G('C', 'Annexed four neighbours; one of the two great states of the south.', '兼并四邻；南道二大国之一。'),
                    cult=C_LE(), tech=TECH_T, gov=C_LE(), soc=C_LE()))
else:
    SSR.append(dict(econ=C_LE('herding, jade and caravan supply on the southern route.', '畜牧、玉石与南道商队供给。'), mil=G('D', 'Han soldiers stationed at Yixun at the king\'s request.', '应王之请，汉兵屯田伊循。'),
                    cult=C_LE(), tech=TECH_T, gov=G('D', 'A king installed by Han after his brother\'s assassination.', '其兄被刺后由汉所立之王。'), soc=C_LE()))
    SSR.append(dict(econ=C_LE('herding, jade and caravan supply on the southern route.', '畜牧、玉石与南道商队供给。'), mil=G('C', 'Resisted Yarkand (45); annexed four neighbours after 61.', '拒莎车（45年）；61年后兼并四邻。'),
                    cult=C_LE(), tech=TECH_T, gov=C_LE(), soc=C_LE()))
SSR.append(dict(econ=C_LE('herding, farming and caravan trade through Loulan.', '畜牧、农业与经楼兰之商队贸易。'), mil=G('C', 'Held Qiemo, Xiaoyuan, Jingjue and Loulan; fell to Juqu Wuhui (442).', '役属且末、小宛、精绝、楼兰；为沮渠无讳所破（442年）。'),
                cult=G('C', 'Buddhism with over 4,000 monks (Faxian); Gandhari in Kharosthi script.', '佛教僧四千余人（法显）；佉卢文健驮逻语。'), tech=TECH_T,
                gov=G('C', 'Kings dating documents by their own regnal years (Kharosthi documents).', '王以本王纪年于文书（佉卢文书）。'), soc=C_LE()))
RAT[SS] = SSR
if SL:
    RAT[SL] = [dict(econ=C_LE('oasis farming and the market of the northern route (Han shu).', '绿洲农业与北道市场（《汉书》）。'), mil=G('C', 'Sent 20,000 men against Khotan (132); held Yarkand.', '发二万人击于阗（132年）；役属莎车。'),
                    cult=C_LE(), tech=TECH_T, gov=G('C', 'A king restored by Kushan troops; Han Grand Commandant (127).', '贵霜兵送还之王；汉大都尉（127年）。'), soc=C_LE()),
               dict(econ=C_LE('rice, millet, copper, iron and brocade (Sui shu).', '稻、粟、铜、铁、锦（《隋书》）。'), mil=G('C', 'Held Zhenzhong against a Han army (170); paid yearly dues to the Turks.', '桢中拒汉兵（170年）；岁供突厥。'),
                    cult=C_LE('Buddhist monasteries (Wei shu, Xuanzang).', '佛寺（《魏书》、玄奘）。'), tech=TECH_T,
                    gov=G('D', 'Its kings repeatedly killed one another (Hou Hanshu).', '诸王连相杀害（《后汉书》）。'), soc=C_LE())]
if YQ:
    YQE = C_LE('fish, salt and farming around Lake Bosten.', '博斯腾湖之鱼盐与农业。')
    RAT[YQ] = [dict(econ=YQE, mil=G('B', 'Long Hui conquered Kucha; all states east of the Pamirs submitted (Jin shu).', '龙会袭灭龟兹；葱岭以东莫不服（《晋书》）。'), cult=C_LE(), tech=TECH_T,
                    gov=G('D', 'Royal guards "without distinction of rank" (Jin shu).', '王有侍卫数十人，“皆倨慢无尊卑之礼”（《晋书》）。'), soc=C_LE()),
               dict(econ=YQE, mil=G('D', 'Submitted to Former Liang (345) and Lü Guang (384); sacked by Wei (448).', '降于前凉（345年）及吕光（384年）；为魏所破（448年）。'),
                    cult=C_LE('Buddhism and the worship of heavenly gods.', '佛教与天神崇拜。'), tech=TECH_T,
                    gov=G('D', 'A small poor state "without laws" (Wei shu).', '国小人贫，“无纲纪法令”（《魏书》）。'), soc=C_LE())]
    RAT[YQR] = [dict(econ=YQE, mil=G('D', 'Raided by Gaochang; its king captured by Tang (644).', '为高昌所掠；其王为唐所擒（644年）。'),
                     cult=C_LE('Buddhism; a script like that of India (Zhou shu).', '佛教；文字与婆罗门同（《周书》）。'), tech=TECH_T,
                     gov=G('D', '"No order in the state" (Sui shu); kings set up by Tang and Turks.', '“国无纲维”（《隋书》）；王由唐与突厥所立。'), soc=C_LE())]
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
print('S106: switches', SW, 'new polities', NEW)
