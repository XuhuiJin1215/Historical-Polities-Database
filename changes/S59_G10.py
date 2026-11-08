"""S59 — Stage 2.13, regional pass G10 Oceania (24 sheet rows, one batch).

Australia; Melanesia (Kingdom of Fiji, Fiji realm, Republic of Fiji, Papua New Guinea, Solomon Islands, Vanuatu); Micronesia (Yapese
Empire, Saudeleur dynasty, Nauru, Federated States of Micronesia, Kiribati, Palau, Marshall Islands); Polynesia (Tuʻi Tonga Empire,
Kingdom of Tahiti, Hawaiian Kingdom, Republic of Hawaii, New Zealand, Samoa, Cook Islands, Kingdom of Tonga, Niue, Tuvalu).
Spans checked against English Wikipedia (November 2026) and incumbents against news reports (RNZ, PINA, ABC).
Rules: I1, I2, I3, I4 (v1.16 traditional starts), §3.2, §3.3, §3.3a (dependency gaps, v1.9 binding advice), v1.4, v1.9, v1.18
(nominal starts), A.2, A.3, and the S53 (founding regimes), S57 (realm → republic is R1) conventions.
Decisions are switches below (see notes/sessions/2026-11-07-S59-G10.md). Values are the recommendations, approved by Xuhui and applied on 2026-11-07.

Run from the repo root:  python changes/S59_G10.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S59) -----------------------------------------------------------------------------------------
NOTES = True            # D1: source and bilingual note on every G10 span; names; founders
YAP = 'remove'          # D2: 'remove' = the Yapese "Empire" is Gagil's sawei tribute network among chiefdoms, not a state (I1, I4; as
                        #     Simien, S35); 'keep' = keep as tier B, c. 950 – 1886 (Spanish garrison on Yap), I1 marked disputed
SAUD_TIER = 'B'         # D3: Saudeleur dynasty c. 1100 – c. 1628 (circa, disputed); 'B' = tradition with archaeology (Nan Madol); 'A' = keep
TT_END = 1845           # D4: Tuʻi Tonga Empire, tier B, c. 950 (v1.16 clause 1); end 1845 = George Tupou I's kingdom (nominally to 1865);
                        #     1865 = keep (death of the last Tuʻi Tonga); 1799 = outbreak of the civil wars (no central authority)
TONGA = 'separate'      # D5: Kingdom of Tonga 1845–1900 (missing): 'separate' = new polity, restoration_of link from the kingdom of 1970
                        #     (binding British advice from 1905, §3.3a v1.9: no dependency gap; 70 years > 25, §3.3 c5; as Brunei);
                        #     'depgap' = one polity 1845– with a dependency gap 1900–1970; 'none' = Stage 7 candidate only
TAHITI_END = 1842       # D6: 1842 = French protectorate accepted (9 September 1842, I2), nominally to 1880; 1880 = keep
HAWAII_REP = 1893       # D7: 1893 = Republic of Hawaii counted from the Provisional Government (founding regime, S53; 18 months, I3 met);
                        #     1894 = keep (proclamation of the Republic, 4 July 1894)
COMPACT = 'compact'     # D8: 'compact' = FSM 1986, Marshall Islands 1986, Palau 1994 (Compacts of Free Association end the trusteeship;
                        #     the 1979/1981 constitutions are nominal starts, v1.18); 'constitution' = FSM 1979, RMI 1979, Palau 1981
RULERS = True           # D10–D11: Fiji (heads of the interim military governments, Kingdom premiers, a wrong 2001 row), Tonga premiers,
                        #     Tahiti, Hawaii; incumbents
LINEAGES = True         # D12
RELATIONS = True        # D13

d = Data('.', session='S59')
W = 'enwiki'

AUS, FJK, FJ1, PNG, SLB, VUT, FJR = 'P01049', 'P01034', 'P01228', 'P01256', 'P01271', 'P01279', 'P01291'
YAPE, SAUD, NRU, FSM, KIR, PLW, MHL = 'P00418', 'P00504', 'P01221', 'P01274', 'P01276', 'P01283', 'P01289'
TT, TAH, HAW, HAWR, NZL, WSM, COK, TON, NIU, TUV = (
    'P00421', 'P00902', 'P00906', 'P01047', 'P01055', 'P01189', 'P01206', 'P01230', 'P01247', 'P01272')
USA = 'P00895'


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def span(pid, n=1, **kw):
    if pid in alive():
        d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def ruler(pid, en, zh, a, b, title, role, why, **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


def rel(a, b, t, start='', end='', en='', zh='', **kw):
    if a and b and a in alive() and b in alive():
        d.add_relation(a, b, t, start=start, end=end, source=W, note_en=en, note_zh=zh, **kw)


# ---- D2 Yapese Empire -------------------------------------------------------------------------------------------------------
if YAP == 'remove':
    d.remove_polity(YAPE, source=W,
                    reason_en='I1/I4 (S59 D2): the "Yapese Empire" is the sawei, a ritual tribute and exchange relationship between the '
                              'chiefdom of Gagil (Gatchepar village) and the outer islands; Yap itself was divided among the paramount '
                              'villages of Gagil, Tamil and Rull, with no common government; the founder Yangolap is mythical and the '
                              'legacy dates 950–1400 have no basis (as Simien, S35)',
                    reason_zh='I1/I4（S59 D2）："雅浦帝国"即萨威制度，为加吉尔酋邦（加查佩尔村）与外岛之间的仪式性朝贡与交换关系；雅浦本岛分属'
                              '加吉尔、塔米尔、鲁尔诸最高村落，并无共同政府；创立者杨格拉普属神话人物，旧数据950—1400年无据（同西门，S35）')
else:
    span(YAPE, end=1886, start_precision='circa', certainty='disputed')
    d.set_polity(YAPE, evidence_tier='B', source=W)

# ---- D3 Saudeleur ---------------------------------------------------------------------------------------------------------------
span(SAUD, start_precision='circa', end_precision='circa', certainty='disputed')
if SAUD_TIER == 'B':
    d.set_polity(SAUD, evidence_tier='B', source=W)

# ---- D4 Tuʻi Tonga Empire -------------------------------------------------------------------------------------------------------
d.set_polity(TT, evidence_tier='B', source=W)
lauf = rid(TT, 'Laufilitonga')
if TT_END == 1799:
    d.delete_ruler(lauf, source=W, reason='Tuʻi Tonga 1827–1865, after the end of the polity in 1799 (nominal; named in the end note)')
    span(TT, end=1799, start_precision='circa', certainty='disputed')
elif TT_END == 1845:
    span(TT, end=1845, start_precision='circa', certainty='disputed')
    d.set_ruler(lauf, end=1845, source=W, reason='clipped to the span (A.7); remained Tuʻi Tonga until his death in 1865',
                note_en='Tuʻi Tonga from 1827 after his defeat at Velata (1826); a sacred king without political power; the title lapsed at '
                        'his death in 1865',
                note_zh='1826年韦拉塔之战失败后，于1827年即图伊汤加位；为无政治实权的神圣君主；1865年去世后此称号遂废')
else:
    span(TT, start_precision='circa', certainty='disputed')

# ---- D5 Kingdom of Tonga 1845–1900 ----------------------------------------------------------------------------------------------
TON1 = None
TON_RULERS = (('George Tupou I', '乔治·图普一世', 1845, 1893, 'title.king', 'monarch',
               'Tāufaʻāhau, Tuʻi Kanokupolu, proclaimed King of Tonga (December 1845)', {'alt_name_en': 'Tāufaʻāhau', 'alt_name_zh': '陶法阿豪'}),
              ('George Tupou II', '乔治·图普二世', 1893, 1900, 'title.king', 'monarch',
               'clipped to the span (A.7); reigned 1893–1918', {'note_en': 'Reigned 1893–1918; Tonga a British protected state from 1900',
                                                                 'note_zh': '在位1893—1918年；1900年起汤加为英国保护国'}),
              ('Tēvita ʻUnga', '泰维塔·乌恩加', 1876, 1879, 'title.premier', 'head_of_government',
               'first Premier under the constitution of 1875 (1 January 1876 – 18 December 1879)', {}),
              ('Shirley Waldemar Baker', '雪利·沃尔德马·贝克', 1881, 1890, 'title.premier', 'head_of_government',
               'Premier April 1881 – July 1890', {}),
              ('Siaosi Tukuʻaho', '西奥西·图库阿霍', 1890, 1893, 'title.premier', 'head_of_government', 'Premier July 1890 – 1893', {}),
              ('Siosateki Veikune', '西奥萨特基·韦库内', 1893, 1900, 'title.premier', 'head_of_government',
               'clipped to the span (A.7); Premier 1893 – January 1905', {'note_en': 'Premier 1893 – January 1905',
                                                                          'note_zh': '1893年至1905年1月任总理'}))
if TONGA == 'separate':
    TON1 = d.add_polity(fields={'name_en': 'Kingdom of Tonga', 'name_zh': '汤加王国', 'qualifier_en': '19th century',
                                'qualifier_zh': '19世纪', 'region_id': 'reg.polynesia', 'present_day_codes': 'TON',
                                'founder_en': 'George Tupou I', 'founder_zh': '乔治·图普一世', 'evidence_tier': 'A'},
                        spans=[{'start': 1845, 'end': 1900}],
                        phases=[{'name_en': 'Unification under Tupou I', 'name_zh': '图普一世统一', 'start': 1845, 'end': 1875},
                                {'name_en': 'Constitutional Kingdom', 'name_zh': '立宪王国', 'start': 1876, 'end': 1900}],
                        ratings={'area': 'D', 'pop': 'D', 'econ': 'D', 'mil': 'D', 'cult': 'C', 'tech': 'D', 'gov': 'C', 'soc': 'C',
                                 'note_en': 'Provisional (S59); re-rate in Stage 3', 'note_zh': '暂定（S59）；第三阶段重评'},
                        attributes=[{'attribute': 'ethnic_group', 'value_id': 'eth.tongan', 'role': 'ruling'},
                                    {'attribute': 'language', 'value_id': 'lang.tongan', 'role': 'official'},
                                    {'attribute': 'religion', 'value_id': 'rel.protestantism', 'role': 'official'},
                                    {'attribute': 'capital', 'value_id': 'place.nukualofa', 'role': 'seat'}],
                        source=W, reason_en='the Tupou kingdom from George Tupou I (1845) to the British protectorate (1900); missing from '
                                            'the data (S59 D5)')
    host = TON1
elif TONGA == 'depgap':
    d.add_span(TON, start=1845, end=1900, source=W,
               phase={'name_en': 'Kingdom under Tupou I and II', 'name_zh': '图普一世与二世时期', 'start': 1845, 'end': 1900})
    host = TON
else:
    host = None
if host:
    for en, zh, a, b, t, role, why, kw in TON_RULERS:
        ruler(host, en, zh, a, b, t, role, why, **kw)

# ---- D6 Tahiti --------------------------------------------------------------------------------------------------------------------
span(TAH, certainty='disputed')
if RULERS:
    p2 = rid(TAH, 'Pōmare II', 1803)
    d.delete_ruler(rid(TAH, 'Pōmare II', 1815), source=W, reason='joined with his 1803 row: one continuous reign (A.2); in 1808–1815 he '
                   'held Moʻorea after being driven from Tahiti')
    d.set_ruler(p2, end=1821, source=W, reason='one reign 1803–1821 (A.2)',
                note_en='Driven from Tahiti by rival chiefs in 1808, he held Moʻorea and returned after the Battle of Te Feipī (12 November 1815)',
                note_zh='1808年被敌对酋长逐出塔希提，据守莫雷阿，1815年11月12日特费皮之战后返回')
if TAHITI_END == 1842:
    span(TAH, end=1842, drop_phases=True)
    d.delete_ruler(rid(TAH, 'Pōmare V'), source=W, reason='reigned 1877–1880 under the French protectorate, after the end of the polity '
                   '(nominal; named in the end note)')
    d.set_ruler(rid(TAH, 'Pōmare IV'), end=1842, source=W, reason='clipped to the span (A.7)',
                note_en='Queen 1827–1877; ruled under the French protectorate from 9 September 1842',
                note_zh='1827—1877年在位；1842年9月9日起在法国保护下统治')

# ---- D7 Republic of Hawaii ------------------------------------------------------------------------------------------------------------
if HAWAII_REP == 1893:
    span(HAWR, start=1893)
    d.set_ruler(rid(HAWR, 'Sanford Dole'), start=1893, source=W,
                reason='President of the Provisional Government from 17 January 1893, then of the Republic (4 July 1894 – 1898)',
                note_en='President of the Provisional Government (1893–1894), then President of the Republic of Hawaii (1894–1898)',
                note_zh='临时政府总统（1893—1894年），后任夏威夷共和国总统（1894—1898年）')

# ---- D8 Compact states -----------------------------------------------------------------------------------------------------------------
if COMPACT == 'compact':
    span(FSM, start=1986)
    d.set_ruler(rid(FSM, 'Tosiwo Nakayama'), start=1986, source=W, reason='clipped to the span (A.7); President from 1979')
    span(PLW, start=1994)
    for name, a in (('Haruo Remeliik', 1981), ('Thomas Remengesau Sr.', 1985), ('Alfonso Oiterong', 1985), ('Lazarus Salii', 1985),
                    ('Thomas Remengesau Sr.', 1988), ('Ngiratkel Etpison', 1989)):
        d.delete_ruler(rid(PLW, name, a), source=W, reason='President under the 1981 constitution within the UN Trust Territory, before '
                       'the Compact (1994); named in the nominal-start note')
    d.set_ruler(rid(PLW, 'Kuniwo Nakamura'), start=1994, source=W, reason='clipped to the span (A.7); President from 1993')
    d.set_polity(PLW, founder_en='Kuniwo Nakamura', founder_zh='中村国雄', source=W)
    d.set_ruler(rid(MHL, 'Amata Kabua'), start=1986, source=W, reason='clipped to the span (A.7); President from 1979')
else:
    span(MHL, start=1979)

# ---- D10 Fiji ------------------------------------------------------------------------------------------------------------------------------
if RULERS:
    d.add_term('titles', id='title.head_of_the_interim_military_government', en='Head of the Interim Military Government',
               zh='临时军政府首脑', gender='n', source=W)
    ruler(FJR, 'Sitiveni Rabuka', '西蒂韦尼·兰布卡', 1987, 1987, 'title.head_of_the_interim_military_government', 'head_of_state',
          'proclaimed the republic and headed the interim military government, 7 October – 5 December 1987', is_acting='true')
    ruler(FJR, 'Frank Bainimarama', '弗兰克·拜尼马拉马', 2000, 2000, 'title.head_of_the_interim_military_government', 'head_of_state',
          'head of the interim military government after Mara\'s resignation, 29 May – 13 July 2000', is_acting='true')
    d.set_ruler(rid(FJR, 'Frank Bainimarama', 2006), title_id='title.head_of_the_interim_military_government', is_acting='true',
                source=W, reason='styled Head of the Interim Military Government, 5 December 2006 – 4 January 2007, not President')
    d.delete_ruler(rid(FJR, 'Mahendra Chaudhry', 2001), source=W,
                   reason='no 2001 tenure: after the Court of Appeal ruling Iloilo appointed Tevita Momoedonu for two days (14–16 March '
                          '2001, under a month, A.3), then reappointed Qarase')
    d.set_polity(FJR, founder_en='Sitiveni Rabuka', founder_zh='西蒂韦尼·兰布卡', source=W)
    for en, zh, a, b, why, kw in (('Sydney Burt', '悉尼·伯特', 1871, 1872, 'Premier 5 June 1871 – 18 May 1872', {}),
                                  ('George Austin Woods', '乔治·奥斯汀·伍兹', 1872, 1874, 'Premier 18 May 1872 – 23 March 1874', {}),
                                  ('John Bates Thurston', '约翰·贝茨·瑟斯顿', 1874, 1874, 'acting Premier 23 March – 10 October 1874',
                                   {'is_acting': 'true'})):
        ruler(FJK, en, zh, a, b, 'title.premier', 'head_of_government', why, **kw)

# ---- D11 Tonga premiers 1970– and other rulers ---------------------------------------------------------------------------------------------
if RULERS:
    d.set_ruler(rid(TON, 'Feleti Sevele'), start=2006, source=W, reason='Prime Minister from 11 February 2006 (acting until March 2006)')
    ruler(TON, 'Fatafehi Tuʻipelehake', '法塔费希·图伊佩莱哈克', 1970, 1991, 'title.prime_minister_shouxiang', 'head_of_government',
          'clipped to the span (A.7); Premier from 16 December 1965, Prime Minister to 22 August 1991',
          note_en='Premier from 1965; Prime Minister to 22 August 1991', note_zh='1965年起任总理；首相至1991年8月22日')
    ruler(TON, 'Siaosi Vaea', '西奥西·瓦埃亚', 1991, 2000, 'title.prime_minister_shouxiang', 'head_of_government',
          'Prime Minister 22 August 1991 – 3 January 2000', alt_name_en='Baron Vaea', alt_name_zh='瓦埃亚男爵')
    ruler(TON, 'Tupou VI', '图普六世', 2000, 2006, 'title.prime_minister_shouxiang', 'head_of_government',
          'Prime Minister 3 January 2000 – 11 February 2006, as Prince ʻUlukālala Lavaka Ata', alt_name_en='ʻUlukālala Lavaka Ata',
          alt_name_zh='乌卢卡拉拉·拉瓦卡·阿塔')

# ---- D1 names, founders, notes ----------------------------------------------------------------------------------------------------------------
if NOTES:
    nm(TT, 'historiographic', 'Tongan Empire', '汤加帝国')
    nm(FJK, 'official', 'Kingdom of Viti', '维提王国', 1871, 1874, note_en='Matanitu o Viti', note_zh='Matanitu o Viti')
    nm(FJ1, 'historiographic', 'Dominion of Fiji', '斐济自治领', 1970, 1987)
    nm(FJR, 'official', 'Republic of Fiji', '斐济共和国', 1987, 1998)
    nm(FJR, 'official', 'Republic of the Fiji Islands', '斐济群岛共和国', 1998, 2011)
    nm(FJR, 'official', 'Republic of Fiji', '斐济共和国', 2011, '')
    nm(HAW, 'official', 'Kingdom of Hawaii', '夏威夷王国', 1795, 1893, note_en='Ke Aupuni Hawaiʻi', note_zh='Ke Aupuni Hawaiʻi')
    if HAWAII_REP == 1893:
        nm(HAWR, 'official', 'Provisional Government of Hawaii', '夏威夷临时政府', 1893, 1894)
    nm(HAWR, 'official', 'Republic of Hawaii', '夏威夷共和国', 1894, 1898)
    nm(NZL, 'historiographic', 'Dominion of New Zealand', '新西兰自治领', 1907, 1947)
    nm(WSM, 'official', 'Independent State of Western Samoa', '西萨摩亚独立国', 1962, 1997)
    nm(WSM, 'official', 'Independent State of Samoa', '萨摩亚独立国', 1997, '')

    span(SAUD, note_en='The Saudeleur dynasty, the first government uniting Pohnpei, ruling from Nan Madol. Counted from c. 1100 (disputed): '
                       'Pohnpeian tradition tells of the twin founders Olisihpa and Olosohpa, and the megalithic building of Nan Madol (from c. '
                       '1180–1200) shows a centralised polity by then (I4 v1.16, clause 1). Tier B: oral tradition with archaeological support; '
                       'the rulers are known only by name and are not listed (A.2). Ends c. 1628: conquest by Isokelekel from Kosrae, who replaced '
                       'the Saudeleur with the decentralised Nahnmwarki chiefdoms (archaeological date; tradition places it in the 16th century).',
               note_zh='绍德雷尔王朝，首个统一波纳佩岛的政权，以南马都尔为都。约自1100年起（有争议）：波纳佩传说记述双胞胎创立者奥利西帕与奥洛索帕，'
                       '南马都尔巨石建筑（约1180—1200年起）表明其时已有集权政体（I4 v1.16第1款）。B级：口述传统并有考古佐证；君主仅知其名，不予列出（A.2）。'
                       '约1628年终：来自科斯雷的伊索克莱克尔征服该王朝，以分散的南姆瓦基酋邦取代之（考古年代；传说定于16世纪）。')
    if YAP == 'keep':
        span(YAPE, note_en='Gagil\'s tributary network (sawei) over the outer islands from Ulithi to Puluwat, centred on Gatchepar village. '
                           'Counted from c. 950 (tradition; disputed). The sawei is a ritual and exchange relationship among chiefdoms; Yap itself was '
                           'divided among the paramount villages of Gagil, Tamil and Rull, so the "empire" is a modern label (I1 disputed; S59 D2 '
                           'alternative). Ends 1886: Spanish garrison on Yap after the Carolines dispute (1885); the sawei voyages continued into the '
                           'early 20th century.',
                   note_zh='以加吉尔加查佩尔村为中心、对乌利西至普卢瓦特诸外岛的朝贡网络（萨威制度）。按传说约自950年起（有争议）。萨威为酋邦间的仪式与交换关系；'
                           '雅浦本岛分属加吉尔、塔米尔、鲁尔诸最高村落，"帝国"为现代称谓（I1存疑；S59 D2备选）。1886年终：卡罗林群岛争端（1885年）后西班牙在雅浦驻军；'
                           '萨威航行延续至20世纪初。')
    tt_head_en = ('The Tuʻi Tonga maritime chiefdom ("Tongan Empire") centred on Muʻa (Lapaha), Tongatapu. Counted from c. 950 (disputed): '
                  'oral tradition makes ʻAhoʻeitu, son of the god Tangaloa, the first Tuʻi Tonga, and the references treat the line as possibly '
                  'historical (I4 v1.16, clause 1). Tier B: oral tradition and archaeology (the langi tombs of Muʻa, the Haʻamonga ʻa Maui '
                  'trilithon); European accounts from 1616. From the 15th century the Tuʻi Tonga was a sacred king and political power passed to '
                  'the Tuʻi Haʻatakalaua and from c. 1610 to the Tuʻi Kanokupolu (internal, R2: phases). ')
    tt_head_zh = ('以汤加塔布岛穆阿（拉帕哈）为中心的图伊汤加海洋酋邦（"汤加帝国"）。约自950年起（有争议）：口述传统以天神坦加洛阿之子阿霍埃图为首任'
                  '图伊汤加，相关文献视此世系可能真实存在（I4 v1.16第1款）。B级：口述传统与考古（穆阿的朗吉王陵、哈阿蒙加毛伊三石门）；1616年起有欧洲记载。'
                  '15世纪起图伊汤加成为神圣君主，政权先归图伊哈阿塔卡劳阿，约1610年起归图伊卡诺库波卢（内部更替，R2：阶段）。')
    if TT_END == 1845:
        span(TT, note_en=tt_head_en + 'The civil wars from 1799 are a phase. Ends 1845: Tāufaʻāhau, Tuʻi Kanokupolu, was proclaimed King of '
                         'Tonga as George Tupou I and founded the Tupou kingdom. Nominally continued until 1865, when the last Tuʻi Tonga, '
                         'Laufilitonga, died and the title lapsed.',
             note_zh=tt_head_zh + '1799年起的内战为阶段。1845年终：图伊卡诺库波卢陶法阿豪称汤加国王，号乔治·图普一世，建立图普王国。名义上延续至1865年，'
                         '末代图伊汤加劳菲利汤加去世，此称号遂废。')
    elif TT_END == 1799:
        span(TT, note_en=tt_head_en + 'Ends 1799: the assassination of the Tuʻi Kanokupolu Tukuʻaho began half a century of civil war without a '
                         'central authority (S59 D4 alternative). Nominally continued until 1865, when the last Tuʻi Tonga, Laufilitonga, died '
                         'and the title lapsed.',
             note_zh=tt_head_zh + '1799年终：图伊卡诺库波卢图库阿霍遇刺，此后半个世纪内战，再无中央权威（S59 D4备选）。名义上延续至1865年，末代图伊汤加'
                         '劳菲利汤加去世，此称号遂废。')
    else:
        span(TT, note_en=tt_head_en + 'Ends 1865 with the death of the last Tuʻi Tonga, Laufilitonga, whose title lapsed; from 1845 George '
                         'Tupou I\'s kingdom held political power (S59 D4 alternative).',
             note_zh=tt_head_zh + '1865年末代图伊汤加劳菲利汤加去世、称号废止而终；1845年起乔治·图普一世的王国掌握政权（S59 D4备选）。')

    t1_en = ('The Tupou kingdom: Tāufaʻāhau, Tuʻi Kanokupolu, was proclaimed King of Tonga as George Tupou I (December 1845) and completed '
             'the unification of Tonga in 1852; the Code of Vavaʻu (1839, 1850), the emancipation edict (1862) and the constitution of 4 '
             'November 1875 built the modern state. Ends 1900: by the Treaty of Friendship of 18 May 1900 Tonga became a British protected '
             'state and Britain conducted its foreign relations (I2). ')
    t1_zh = ('图普王国：图伊卡诺库波卢陶法阿豪于1845年12月称汤加国王，号乔治·图普一世，1852年完成统一；《瓦瓦乌法典》（1839、1850年）、解放敕令'
             '（1862年）及1875年11月4日宪法奠定近代国家。1900年终：依1900年5月18日《友好条约》，汤加成为英国保护国，由英国处理其对外关系（I2）。')
    if TONGA == 'separate':
        span(TON1, note_en=t1_en + 'The supplementary agreement of 18 January 1905 obliged the government to consult the British Agent and '
                               'take his advice (binding advice until 1958), so the protectorate is not a dependency gap (§3.3a v1.9, as '
                               'Brunei). Nominally continued as a British protected state until 4 June 1970; the restored kingdom is a '
                               'separate polity (Kingdom of Tonga, 1970–).',
             note_zh=t1_zh + '1905年1月18日补充协定规定政府须咨询英国代表并接受其意见（具约束力的建议至1958年），故保护国时期不属依附中断（§3.3a v1.9，同文莱）。'
                               '名义上作为英国保护国延续至1970年6月4日；复国后的王国另立为一政体（汤加王国，1970年—）。')
        span(TON, note_en='Kingdom of Tonga from the end of the British protectorate (4 June 1970), under the Tupou house and the constitution '
                          'of 1875. A restoration of the kingdom of 1845–1900 after 70 years under a protectorate with binding British advice '
                          '(1905–1958), so a new polity linked by restoration_of (§3.3 criterion 5, §3.3a v1.9; as Brunei). The reforms of 2010 '
                          '(Prime Minister elected by the Legislative Assembly) are a phase (v1.4). King Tupou VI since 2012; Prime Minister '
                          'Lord Fakafānua since December 2025.',
             note_zh='汤加王国，自英国保护国终止（1970年6月4日）起，由图普王室依1875年宪法统治。在英国具约束力建议之下（1905—1958年）的70年保护国时期之后复国，'
                     '为1845—1900年王国的复辟，另立新政体并以"复辟自"关联（§3.3第5条、§3.3a v1.9；同文莱）。2010年改革（首相由立法议会选举）为阶段（v1.4）。'
                     '国王图普六世（2012年起）；首相法卡法努阿勋爵（2025年12月起）。')
    elif TONGA == 'depgap':
        span(TON, 1, note_en=t1_en + 'The kingdom kept its own government and the constitution of 1875, so the protectorate is treated as a '
                                   'dependency gap (§3.3a; S59 D5 alternative).',
             note_zh=t1_zh + '王国保有自己的政府与1875年宪法，故保护国时期按依附中断处理（§3.3a；S59 D5备选）。')
        span(TON, 2, note_en='After a dependency gap (1900–1970: British protected state under the Treaty of Friendship of 1900), the kingdom '
                             'regained full sovereignty on 4 June 1970 under the same house and the constitution of 1875. The reforms of 2010 '
                             '(Prime Minister elected by the Legislative Assembly) are a phase (v1.4). King Tupou VI since 2012; Prime Minister '
                             'Lord Fakafānua since December 2025.',
             note_zh='经依附中断（1900—1970年：依1900年《友好条约》为英国保护国）后，王国于1970年6月4日在同一王室与1875年宪法下恢复完全主权。2010年改革'
                     '（首相由立法议会选举）为阶段（v1.4）。国王图普六世（2012年起）；首相法卡法努阿勋爵（2025年12月起）。')
    else:
        span(TON, note_en='Kingdom of Tonga from the end of the British protectorate (4 June 1970), under the Tupou house and the constitution '
                          'of 1875; the kingdom of 1845–1900 is a Stage 7 candidate (S59 D5 alternative). King Tupou VI since 2012; Prime '
                          'Minister Lord Fakafānua since December 2025.',
             note_zh='汤加王国，自英国保护国终止（1970年6月4日）起，由图普王室依1875年宪法统治；1845—1900年王国列为第七阶段候选（S59 D5备选）。'
                     '国王图普六世（2012年起）；首相法卡法努阿勋爵（2025年12月起）。')

    tah_en = ('The Pōmare kingdom of Tahiti, Moʻorea and dependencies. Counted from 1788 (disputed; 1791 in other references), when Pōmare I '
              'had united the chiefdoms of Tahiti. Pōmare II, driven from Tahiti in 1808, held Moʻorea and returned after the Battle of Te '
              'Feipī (12 November 1815): no gap (§3.3a). ')
    tah_zh = ('波马雷王朝统治的塔希提王国（塔希提、莫雷阿及属岛）。自1788年起（有争议；另说1791年），时波马雷一世已统一塔希提诸酋邦。波马雷二世1808年'
              '被逐出塔希提，据守莫雷阿，1815年11月12日特费皮之战后返回：不构成中断（§3.3a）。')
    if TAHITI_END == 1842:
        span(TAH, note_en=tah_en + 'Ends 1842: Queen Pōmare IV accepted a French protectorate (9 September 1842; I2), enforced from 1843 and '
                                   'confirmed after the Franco-Tahitian War (1844–1847). Nominally continued under the protectorate until 29 '
                                   'June 1880, when Pōmare V ceded Tahiti to France.',
             note_zh=tah_zh + '1842年终：女王波马雷四世接受法国保护（1842年9月9日；I2），1843年起实施，法塔战争（1844—1847年）后确认。名义上在保护国下延续至'
                              '1880年6月29日，波马雷五世将塔希提割让予法国。')
    else:
        span(TAH, note_en=tah_en + 'The French protectorate (1842–1880) is kept inside the span (S59 D6 alternative). Ends 29 June 1880: '
                                   'Pōmare V ceded Tahiti to France.',
             note_zh=tah_zh + '法国保护国时期（1842—1880年）保留于时段内（S59 D6备选）。1880年6月29日终：波马雷五世将塔希提割让予法国。')

    span(HAW, note_en='Kingdom of Hawaii (Ke Aupuni Hawaiʻi), founded by Kamehameha I\'s conquest of Oʻahu (Battle of Nuʻuanu, 1795); Kauaʻi '
                      'and Niʻihau submitted by agreement in 1810. Constitutional monarchy from 1840; the constitutions of 1840, 1852 and 1864 '
                      'and the "Bayonet Constitution" of 1887 are phases (v1.4). The British occupation of 1843 (Paulet affair, five months) is '
                      'not a gap. Ends 1893: Queen Liliʻuokalani was overthrown on 17 January 1893 by the Committee of Safety with the support '
                      'of US marines.',
         note_zh='夏威夷王国，卡美哈梅哈一世征服瓦胡岛（1795年努乌阿努之战）而建；考爱岛与尼伊豪岛于1810年依协议归附。1840年起为君主立宪；1840、1852、'
                 '1864年宪法及1887年"刺刀宪法"为阶段（v1.4）。1843年英国占领（保莱特事件，五个月）不构成中断。1893年终：1893年1月17日，治安委员会在美国'
                 '海军陆战队支持下推翻女王利留卡拉尼。')
    if HAWAII_REP == 1893:
        span(HAWR, note_en='The Provisional Government proclaimed after the overthrow of the monarchy (17 January 1893), which held the islands '
                           'and was recognised de facto by the foreign consuls, and the Republic of Hawaii it proclaimed under the constitution '
                           'of 4 July 1894 — one regime under Sanford Dole (a founding regime counts from its first government holding territory, '
                           'S53; the provisional government lasted 18 months, so I3 does not exclude it). The US minister\'s protectorate '
                           '(February–April 1893) lasted under a year and is not a gap. Ends 1898: annexed by the United States (Newlands '
                           'Resolution, 7 July 1898; transfer of sovereignty 12 August 1898).',
             note_zh='君主制被推翻（1893年1月17日）后成立的临时政府控制全境并获各国领事事实承认，又依1894年7月4日宪法宣布成立夏威夷共和国——为桑福德·多尔'
                     '领导的同一政权（建国政权自其首个控制领土的政府起算，S53；临时政府存续18个月，I3不排除）。美国公使宣布的保护（1893年2—4月）不足一年，'
                     '不构成中断。1898年终：被美国兼并（1898年7月7日纽兰兹决议；8月12日移交主权）。')
    else:
        span(HAWR, note_en='Republic of Hawaii, proclaimed on 4 July 1894 by the Provisional Government formed after the overthrow of the '
                           'monarchy (17 January 1893); the Provisional Government is not counted (S59 D7 alternative). Ends 1898: annexed by '
                           'the United States (Newlands Resolution, 7 July 1898; transfer of sovereignty 12 August 1898).',
             note_zh='夏威夷共和国，由君主制被推翻（1893年1月17日）后成立的临时政府于1894年7月4日宣布成立；临时政府不计（S59 D7备选）。1898年终：被美国'
                     '兼并（1898年7月7日纽兰兹决议；8月12日移交主权）。')

    span(FJK, note_en='Kingdom of Fiji (Kingdom of Viti, Matanitu o Viti), proclaimed on 5 June 1871 with Seru Epenisa Cakobau, Vunivalu of '
                      'Bau, as king, under a constitution and a cabinet dominated by European settlers. Ends 1874: Cakobau and the chiefs ceded '
                      'Fiji to the United Kingdom (Deed of Cession, 10 October 1874).',
         note_zh='斐济王国（维提王国），1871年6月5日宣布成立，以包岛酋长塞鲁·埃佩尼萨·萨空鲍为国王，实行宪法，内阁由欧洲移民主导。1874年终：萨空鲍与'
                 '诸酋长将斐济割让予英国（1874年10月10日《割让契约》）。')
    span(FJ1, note_en='Fiji as a Commonwealth realm from independence (10 October 1970). Ends 1987: after the coups of 14 May and 25 September '
                      '1987 Sitiveni Rabuka abrogated the constitution and proclaimed a republic on 7 October 1987 (realm → republic, R1, S57).',
         note_zh='斐济自独立（1970年10月10日）起为英联邦王国。1987年终：1987年5月14日与9月25日两次政变后，西蒂韦尼·兰布卡废除宪法，于10月7日宣布共和'
                 '（王国→共和国，R1，S57）。')
    span(FJR, note_en='Republic of Fiji from its proclamation by Rabuka\'s interim military government (7 October 1987); Republic of the Fiji '
                      'Islands 1998–2011. The coups of 2000 and 2006, the abrogation of the 1997 constitution (2009) and the constitution of '
                      '2013 are phases (v1.9). President Ratu Naiqama Lalabalavu since November 2024; Prime Minister Sitiveni Rabuka since '
                      'December 2022 (general election due by February 2027).',
         note_zh='斐济共和国，自兰布卡临时军政府宣布成立（1987年10月7日）起；1998—2011年称斐济群岛共和国。2000年与2006年政变、1997年宪法被废（2009年）'
                 '及2013年宪法均为阶段（v1.9）。总统拉图·奈卡马·拉拉巴拉武（2024年11月起）；总理西蒂韦尼·兰布卡（2022年12月起；大选须于2027年2月前举行）。')
    span(AUS, note_en='Commonwealth of Australia from federation (1 January 1901). Counted from federation, as the other dominions; whether the '
                      'dominions meet I2 before the Statute of Westminster (adopted by Australia in 1942, with effect from 1939) is decided at '
                      '2.14 (S41). Prime Minister Anthony Albanese since 2022; Governor-General Sam Mostyn since July 2024.',
         note_zh='澳大利亚联邦，自联邦成立（1901年1月1日）起。与其他自治领同样自建立起算；《威斯敏斯特法令》（澳大利亚1942年采纳，追溯至1939年）之前各自治领'
                 '是否符合I2，留待2.14决定（S41）。总理安东尼·阿尔巴尼斯（2022年起）；总督萨姆·莫斯廷（2024年7月起）。')
    span(NZL, note_en='New Zealand from dominion status (26 September 1907). Counted from 1907, as the other dominions; I2 before the Statute '
                      'of Westminster (adopted 1947) is decided at 2.14 (S41). Governor-General Dame Cindy Kiro since 2021 (term extended to '
                      '31 March 2027); Prime Minister Christopher Luxon since 2023 (general election of 7 November 2026; official results '
                      'due 27 November).',
         note_zh='新西兰，自取得自治领地位（1907年9月26日）起。与其他自治领同样自1907年起算；《威斯敏斯特法令》（1947年采纳）之前是否符合I2，留待2.14决定'
                 '（S41）。总督辛迪·基罗（2021年起，任期延至2027年3月31日）；总理克里斯托弗·拉克森（2023年起；2026年11月7日大选，正式结果11月27日公布）。')
    span(PNG, note_en='Independent State of Papua New Guinea from independence (16 September 1975), a Commonwealth realm. The Bougainville '
                      'conflict (1988–1998) is a phase. Prime Minister James Marape since 2019; Governor-General Sir Bob Dadae since 2017.',
         note_zh='巴布亚新几内亚独立国，自独立（1975年9月16日）起，为英联邦王国。布干维尔冲突（1988—1998年）为阶段。总理詹姆斯·马拉佩（2019年起）；'
                 '总督鲍勃·达达埃（2017年起）。')
    span(SLB, note_en='Solomon Islands from independence (7 July 1978), a Commonwealth realm. The ethnic tensions and the coup of 2000 and the '
                      'RAMSI mission (2003–2017) are phases. Prime Minister Jeremiah Manele since May 2024; Governor-General Sir David Tiva '
                      'Kapu since July 2024.',
         note_zh='所罗门群岛，自独立（1978年7月7日）起，为英联邦王国。族群冲突与2000年政变及区域援助团（2003—2017年）为阶段。总理杰里迈亚·马内莱'
                 '（2024年5月起）；总督戴维·蒂瓦·卡普（2024年7月起）。')
    span(VUT, note_en='Republic of Vanuatu from independence (30 July 1980), ending the Anglo-French condominium of the New Hebrides; the '
                      'Santo secession (1980) was suppressed within months. President Nikenike Vurobaravu since 2022; Prime Minister Jotham '
                      'Napat since February 2025.',
         note_zh='瓦努阿图共和国，自独立（1980年7月30日）起，结束新赫布里底英法共管；桑托岛分离运动（1980年）数月内即被平息。总统尼克尼克·武罗巴拉武'
                 '（2022年起）；总理乔瑟姆·纳帕特（2025年2月起）。')
    span(NRU, note_en='Republic of Nauru from independence (31 January 1968). President David Adeang since 2023 (re-elected October 2025).',
         note_zh='瑙鲁共和国，自独立（1968年1月31日）起。总统戴维·阿迪昂（2023年起，2025年10月连任）。')
    span(KIR, note_en='Republic of Kiribati from independence (12 July 1979). President Taneti Maamau since 2016 (re-elected 2020, 2024).',
         note_zh='基里巴斯共和国，自独立（1979年7月12日）起。总统塔内希·马茂（2016年起，2020、2024年连任）。')
    span(WSM, note_en='Independent State of Samoa (Western Samoa until 1997) from independence (1 January 1962); under the Treaty of '
                      'Friendship of 1962 New Zealand acts for Samoa abroad only on request, so I2 is met. The constitutional crisis of 2021 is '
                      'a phase. O le Ao o le Malo Tuimalealiʻifano Vaʻaletoʻa Sualauvi II since 2017; Prime Minister Laʻauli Leuatea Schmidt '
                      'since September 2025.',
         note_zh='萨摩亚独立国（1997年前称西萨摩亚），自独立（1962年1月1日）起；依1962年《友好条约》，新西兰仅应请求代萨摩亚处理对外事务，故符合I2。'
                 '2021年宪政危机为阶段。国家元首图伊马莱阿利伊法诺·瓦阿莱托阿·苏阿劳维二世（2017年起）；总理拉乌利·莱乌阿泰阿·施密特（2025年9月起）。')
    span(COK, note_en='Cook Islands as a self-governing state in free association with New Zealand from 4 August 1965. New Zealand kept '
                      'responsibility for external affairs and defence, exercised since the Joint Centenary Declaration (2001) only at the Cook '
                      'Islands\' request; whether free association meets I2 before 2001 is decided at 2.14 with the dominions (S41). Prime '
                      'Minister Mark Brown since 2020 (re-elected August 2026).',
         note_zh='库克群岛，自1965年8月4日起为与新西兰自由联系的自治国家。新西兰保留对外事务与防务责任，自《百年联合宣言》（2001年）起仅应库克群岛请求行使；'
                 '2001年前自由联系是否符合I2，留待2.14与自治领一并决定（S41）。总理马克·布朗（2020年起，2026年8月连任）。')
    span(NIU, note_en='Niue as a self-governing state in free association with New Zealand from 19 October 1974; I2 as for the Cook Islands '
                      '(decided at 2.14). Prime Minister Dalton Tagelagi since 2020 (re-elected May 2026).',
         note_zh='纽埃，自1974年10月19日起为与新西兰自由联系的自治国家；I2问题同库克群岛（留待2.14决定）。总理道尔顿·塔格拉吉（2020年起，2026年5月连任）。')
    span(TUV, note_en='Tuvalu from independence (1 October 1978), a Commonwealth realm. Prime Minister Feleti Teo since February 2024; '
                      'Governor-General Tofiga Vaevalu Falani since 2021.',
         note_zh='图瓦卢，自独立（1978年10月1日）起，为英联邦王国。总理费莱蒂·特奥（2024年2月起）；总督托菲加·瓦埃瓦卢·法拉尼（2021年起）。')
    if COMPACT == 'compact':
        span(FSM, note_en='Federated States of Micronesia from the Compact of Free Association with the United States (3 November 1986), which '
                          'ended the UN trusteeship for the FSM. Nominal start: 1979 (constitutional government of 10 May 1979 within the '
                          'US-administered Trust Territory; sovereignty from 1986, I1/I2). Under the Compact the United States is responsible for '
                          'defence; the FSM conducts its own foreign relations (UN member 1991). President Wesley Simina since 2023.',
             note_zh='密克罗尼西亚联邦，自与美国的《自由联系条约》生效（1986年11月3日）、联合国托管终止起。名义起始：1979年（1979年5月10日在美国管理的托管领土内'
                     '成立宪政政府；主权自1986年起，I1/I2）。依条约美国负责防务；联邦自主处理外交（1991年加入联合国）。总统韦斯利·西米纳（2023年起）。')
        span(PLW, note_en='Republic of Palau from the Compact of Free Association with the United States (1 October 1994), which ended the last '
                          'UN trusteeship. Nominal start: 1981 (constitution of 1 January 1981 within the Trust Territory; sovereignty from 1994, '
                          'I1/I2; presidents 1981–1993 not listed). Capital Ngerulmud since 2006. President Surangel Whipps Jr. since 2021 '
                          '(re-elected 2024).',
             note_zh='帕劳共和国，自与美国的《自由联系条约》生效（1994年10月1日）、最后一块联合国托管领土终止起。名义起始：1981年（1981年1月1日在托管领土内'
                     '施行宪法；主权自1994年起，I1/I2；1981—1993年诸总统不列）。2006年起以恩吉鲁穆德为首都。总统小苏朗格尔·惠普斯（2021年起，2024年连任）。')
        span(MHL, note_en='Republic of the Marshall Islands from the Compact of Free Association with the United States (21 October 1986). '
                          'Nominal start: 1979 (constitution of 1 May 1979 within the Trust Territory; sovereignty from 1986, I1/I2). President '
                          'Hilda Heine since January 2024.',
             note_zh='马绍尔群岛共和国，自与美国的《自由联系条约》生效（1986年10月21日）起。名义起始：1979年（1979年5月1日在托管领土内施行宪法；主权自1986年起，'
                     'I1/I2）。总统希尔达·海涅（2024年1月起）。')
    else:
        for pid, en, zh in ((FSM, 'Federated States of Micronesia from its constitutional government (10 May 1979); the Compact of Free '
                                  'Association (3 November 1986) is a phase (S59 D8 alternative). President Wesley Simina since 2023.',
                             '密克罗尼西亚联邦，自宪政政府成立（1979年5月10日）起；《自由联系条约》（1986年11月3日）为阶段（S59 D8备选）。总统韦斯利·西米纳（2023年起）。'),
                            (PLW, 'Republic of Palau from its constitution (1 January 1981); the Compact of Free Association (1 October 1994) '
                                  'is a phase (S59 D8 alternative). President Surangel Whipps Jr. since 2021.',
                             '帕劳共和国，自宪法施行（1981年1月1日）起；《自由联系条约》（1994年10月1日）为阶段（S59 D8备选）。总统小苏朗格尔·惠普斯（2021年起）。'),
                            (MHL, 'Republic of the Marshall Islands from its constitution (1 May 1979); the Compact of Free Association (21 '
                                  'October 1986) is a phase (S59 D8 alternative). President Hilda Heine since January 2024.',
                             '马绍尔群岛共和国，自宪法施行（1979年5月1日）起；《自由联系条约》（1986年10月21日）为阶段（S59 D8备选）。总统希尔达·海涅（2024年1月起）。')):
            span(pid, note_en=en, note_zh=zh)

# ---- D12 lineages -----------------------------------------------------------------------------------------------------------------------------
if LINEAGES:
    live = alive()
    d.add_lineage('Tonga', '汤加', [p for p in (TT, TON1, TON) if p and p in live], source=W,
                  note_en='Tuʻi Tonga Empire and the Tupou kingdom (before and after the British protectorate)',
                  note_zh='图伊汤加帝国与图普王国（英国保护前后）')
    d.add_lineage('Fiji', '斐济', [FJK, FJ1, FJR], source=W, note_en='Kingdom of Fiji, Fiji realm and Republic of Fiji',
                  note_zh='斐济王国、斐济（英联邦王国）与斐济共和国')
    d.add_lineage('Hawaii', '夏威夷', [HAW, HAWR], source=W, note_en='Hawaiian Kingdom and Republic of Hawaii',
                  note_zh='夏威夷王国与夏威夷共和国')

# ---- D13 relations ------------------------------------------------------------------------------------------------------------------------------
if RELATIONS:
    if TT_END == 1845:
        rel(TT, TON1 or (TON if TONGA == 'depgap' else None), 'succeeded_by', 1845, en='George Tupou I proclaimed King of Tonga',
            zh='乔治·图普一世称汤加国王')
    if TONGA == 'separate':
        rel(TON, TON1, 'restoration_of', en='end of the British protectorate, 4 June 1970', zh='1970年6月4日英国保护终止')
    rel(FJ1, FJR, 'succeeded_by', 1987, en='republic proclaimed, 7 October 1987', zh='1987年10月7日宣布共和')
    rel(HAW, HAWR, 'succeeded_by', HAWAII_REP, en='overthrow of the monarchy, 17 January 1893', zh='1893年1月17日君主制被推翻')
    rel(HAWR, USA, 'merged_into', 1898, en='annexation (Newlands Resolution, 7 July 1898)', zh='兼并（1898年7月7日纽兰兹决议）')

d.save()
