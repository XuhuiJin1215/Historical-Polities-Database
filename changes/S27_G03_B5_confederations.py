"""S27 — Stage 2.6, regional pass G03, batch B5: confederations (v1.12 I5), plus a retrospective check of G01/G02.

South Asia: the Sikh Confederacy and the Maratha confederates (Gwalior, Indore, Nagpur, Baroda), the pending cases in
standards §I5 (v1.12). Retrospective: confederations in East, Southeast, Central and North Asia (Gaya, Samhan, Yamatai,
Negeri Sembilan, the Xianbei, and others checked). Spans checked against English Wikipedia.
Decisions are switches below (see notes/sessions/2026-11-02-S27-G03-B5-confederations.md). Proposed values are the
recommendations.

Run from the repo root:  python changes/S27_G03_B5_confederations.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S27) -----------------------------------------------------------------------------------------
SIKH_CONFED = True     # D1: add the Sikh Confederacy 1748–1799 (Sarbat Khalsa, Dal Khalsa), succeeded by the Sikh Empire;
                       #     the misls are not recorded separately
MARATHA = True         # D2: add Gwalior (Scindia) 1761–1817, Indore (Holkar) 1761–1818, Nagpur (Bhonsle) 1739–1818,
                       #     each member_of the Maratha Empire; Baroda not added (D3)
NAGPUR_START = 1739    # D2b: Nagpur from 1739 (Raghuji I; own wars and the 1751 treaty with Bengal). Alternative: 1761
GWALIOR_END = 1817     # D2c: Gwalior ends with the Treaty of Gwalior (Nov 1817). Alternatives: 1804 (Burhanpur), 1818
GAYA = True            # D4: add the Gaya confederacy 42 (traditional, disputed)–562, succeeded by Silla
NEGERI_SEMBILAN = True # D5: add Negeri Sembilan 1773–1876 (elected Yamtuan Besar; ends when the districts each made their
                       #     own agreements with the British after Bukit Putus). Alternative end: 1889
NS_END = 1876
XIANBEI = True         # D6: add the Xianbei confederation of Tanshihuai c. 156–c. 189 (tribal confederation, one polity)
YAMATAI_NOTE = True    # D7: no separate Yamatai; add a note to the Yamato kingship span

d = Data('.', session='S27')
W = 'enwiki'


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, attrs=(), reason, sp='', ep='',
               tier='A', certainty='', region='reg.south_asia', codes='IND'):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': region, 'present_day_codes': codes, 'evidence_tier': tier}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'certainty': certainty, 'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, attributes=list(attrs), source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


def rulers(pid, rows, title, role='monarch'):
    for n, z, s, e, *pr in rows:
        kw = {}
        if pr:
            kw = {'start_precision': pr[0], 'end_precision': pr[1]}
        d.add_ruler(pid, role=role, title_id=title, name_en=n, name_zh=z, start=s, end=e, source=W,
                    reason='ruler per English Wikipedia', **kw)


def place(pid, en, zh, country):
    if not any(r['id'] == pid for r in d.t['vocab/places']):
        d.add_term('places', id=pid, en=en, zh=zh, modern_en=en, modern_zh=zh, country=country, source=W)
    return pid


def A(attribute, value, role):
    return {'attribute': attribute, 'value_id': value, 'role': role}


def CAP(p):
    return {'attribute': 'capital', 'value_id': p, 'role': 'symbolic'}


if SIKH_CONFED:
    d.add_term('titles', id='title.jathedar', en='Jathedar', zh='贾特达尔', gender='n', source=W)
    amr = place('place.amritsar', 'Amritsar', '阿姆利则', 'IND')
    sc = new_polity('P00911', fields={'name_en': 'Sikh Confederacy', 'name_zh': '锡克邦联', 'founder_en': 'Nawab Kapur Singh',
                                      'founder_zh': '纳瓦卜·卡普尔·辛格'},
                    start=1748, end=1799, phase_en='Misl era', phase_zh='米斯尔时期', codes='IND;PAK',
                    attrs=[A('ethnic_group', 'eth.punjabi', 'ruling'), A('language', 'lang.punjabi', 'official'),
                           A('religion', 'rel.sikhism', 'official'), CAP(amr)],
                    note_en='A gurmata of the Sarbat Khalsa at Amritsar (29 March 1748) organised the misls and a common army, '
                            'the Dal Khalsa; the Sarbat Khalsa met twice a year and the misls acted together towards other '
                            'states (I5, v1.12). The misls are not recorded separately. Ends 7 July 1799, when Ranjit Singh '
                            'took Lahore (Sikh Empire)',
                    note_zh='1748年3月29日，阿姆利则的萨尔巴特·卡尔萨大会通过决议，组建诸米斯尔与共同军队“卡尔萨军”（Dal Khalsa）；'
                            '大会每年两度召开，诸米斯尔对外一致行动（I5，v1.12）。诸米斯尔不单列。1799年7月7日兰吉特·辛格取拉合尔'
                            '（锡克帝国）而止',
                    reason='confederation with standing common institutions (I5, v1.12)')
    rulers(sc, [('Nawab Kapur Singh', '纳瓦卜·卡普尔·辛格', 1748, 1753),
                ('Jassa Singh Ahluwalia', '贾萨·辛格·阿卢瓦利亚', 1753, 1783),
                ('Naina Singh', '奈纳·辛格', 1783, 1799)], 'title.jathedar', role='head_of_state')
    d.add_relation(sc, 'P00911', 'succeeded_by', start=1799, source=W)

if MARATHA:
    MAR = [A('ethnic_group', 'eth.marathi', 'ruling'), A('language', 'lang.marathi', 'official'),
           A('religion', 'rel.hinduism', 'official')]
    gw = new_polity('P00847', fields={'name_en': 'Gwalior State', 'name_zh': '瓜廖尔国', 'qualifier_en': 'Scindia',
                                      'qualifier_zh': '辛迪亚', 'founder_en': 'Ranoji Scindia', 'founder_zh': '拉诺吉·辛迪亚'},
                    start=1761, end=GWALIOR_END, sp='circa', phase_en='Scindia ascendancy', phase_zh='辛迪亚鼎盛',
                    attrs=MAR + [CAP('place.ujjain')],
                    note_en='Included from c. 1761 (I5, v1.12): after Panipat the Scindias kept their own succession, army and '
                            'revenue and made their own wars and treaties (Mahadji at Delhi from 1771; guarantor of the '
                            'Treaty of Salbai, 1782), while remaining members of the Maratha Confederacy. Ends with the Treaty '
                            'of Gwalior (5 November 1817), a subsidiary alliance (I2); the Treaty of Burhanpur (1804) had '
                            'provided a subsidiary force but did not end Scindia’s independent policy. Capital Ujjain, then '
                            'Lashkar (Gwalior) from 1810. Nominally continued as a princely state until 1948',
                    note_zh='约1761年起列入（I5，v1.12）：帕尼帕特之战后，辛迪亚家族自有继承、军队与财政，自行征战缔约（马哈吉1771年起'
                            '控制德里；1782年《萨尔拜条约》担保人），同时仍为马拉塔邦联成员。1817年11月5日《瓜廖尔条约》（附属同盟）'
                            '而止（I2）；1804年《布尔汉布尔条约》虽设附属军，未终止其独立政策。都乌贾因，1810年迁拉什卡尔（瓜廖尔）。'
                            '名义上作为土邦延续至1948年',
                    reason='Maratha confederate that acted as a state (I5, v1.12)')
    rulers(gw, [('Jankoji Rao Scindia', '詹科吉·拉奥·辛迪亚', 1761, 1761),
                ('Kedarji Rao Scindia', '凯达尔吉·拉奥·辛迪亚', 1763, 1764),
                ('Manaji Rao Scindia', '马纳吉·拉奥·辛迪亚', 1764, 1768),
                ('Mahadji Scindia', '马哈吉·辛迪亚', 1768, 1794),
                ('Daulat Rao Scindia', '道拉特·拉奥·辛迪亚', 1794, GWALIOR_END)], 'title.maharaja')
    d.add_relation(gw, 'P00847', 'member_of', start=1761, end=GWALIOR_END, source=W)

    mah = place('place.maheshwar', 'Maheshwar', '马赫什瓦尔', 'IND')
    ind = new_polity('P00847', fields={'name_en': 'Indore State', 'name_zh': '印多尔国', 'qualifier_en': 'Holkar',
                                       'qualifier_zh': '霍尔卡', 'founder_en': 'Malhar Rao Holkar', 'founder_zh': '马尔哈尔·拉奥·霍尔卡'},
                     start=1761, end=1818, sp='circa', phase_en='Holkar ascendancy', phase_zh='霍尔卡鼎盛',
                     attrs=MAR + [CAP(mah)],
                     note_en='Included from c. 1761 (I5, v1.12): after Panipat the Holkars kept their own succession, army and '
                             'revenue and made their own wars and treaties as members of the Maratha Confederacy; Yashwantrao '
                             'Holkar took Poona (1802) and fought the British (1804–1805; Treaty of Rajghat). Ends with the '
                             'Treaty of Mandsaur (6 January 1818) (I2). Capital Maheshwar from 1767; Indore from November 1818. '
                             'Nominally continued as a princely state until 1948',
                     note_zh='约1761年起列入（I5，v1.12）：帕尼帕特之战后，霍尔卡家族自有继承、军队与财政，作为马拉塔邦联成员自行征战缔约；'
                             '亚什万特·拉奥·霍尔卡1802年取浦那，1804—1805年与英国作战（《拉杰加特条约》）。1818年1月6日《曼德索尔条约》'
                             '而止（I2）。1767年起都马赫什瓦尔，1818年11月迁印多尔。名义上作为土邦延续至1948年',
                     reason='Maratha confederate that acted as a state (I5, v1.12)')
    rulers(ind, [('Malhar Rao Holkar', '马尔哈尔·拉奥·霍尔卡', 1761, 1766),
                 ('Male Rao Holkar', '马莱·拉奥·霍尔卡', 1766, 1767)], 'title.maharaja')
    rulers(ind, [('Ahilyabai Holkar', '阿希利娅·拜·霍尔卡', 1767, 1795)], 'title.maharani')
    rulers(ind, [('Tukoji Rao Holkar I', '图科吉·拉奥·霍尔卡一世', 1795, 1797),
                 ('Kashi Rao Holkar', '卡希·拉奥·霍尔卡', 1797, 1798),
                 ('Yashwant Rao Holkar', '亚什万特·拉奥·霍尔卡', 1798, 1811),
                 ('Malhar Rao Holkar III', '马尔哈尔·拉奥·霍尔卡三世', 1811, 1818)], 'title.maharaja')
    d.add_relation(ind, 'P00847', 'member_of', start=1761, end=1818, source=W)

    ngp = place('place.nagpur', 'Nagpur', '那格浦尔', 'IND')
    ns = NAGPUR_START
    nag = new_polity('P00847', fields={'name_en': 'Kingdom of Nagpur', 'name_zh': '那格浦尔王国', 'qualifier_en': 'Bhonsle',
                                       'qualifier_zh': '蓬斯勒', 'founder_en': 'Raghuji I Bhonsle', 'founder_zh': '拉古吉一世·蓬斯勒'},
                     start=ns, end=1818, phase_en='Bhonsle kingdom', phase_zh='蓬斯勒王国', attrs=MAR + [CAP(ngp)],
                     note_en=('Raghuji I Bhonsle took Nagpur from its Gond rulers (1739); the Bhonsles made their own wars and '
                              'treaties (the Bengal campaigns ended by the treaty with Alivardi Khan, 1751) as members of the '
                              'Maratha Confederacy (I5, v1.12). ' if ns == 1739 else
                              'Included from 1761 (I5, v1.12), as for Gwalior and Indore; Bhonsle rule at Nagpur began in 1739. ')
                             + 'Ends with the treaty after Sitabuldi (9 January 1818); the subsidiary treaty of 1816 had not '
                               'stopped Appa Sahib’s war of 1817. Nominally continued until annexed under the doctrine of '
                               'lapse (1853)',
                     note_zh=('拉古吉一世·蓬斯勒1739年自贡德王手中取那格浦尔；蓬斯勒家族作为马拉塔邦联成员自行征战缔约（孟加拉之役，'
                              '1751年与阿里瓦尔迪·汗立约而止）（I5，v1.12）。' if ns == 1739 else
                              '与瓜廖尔、印多尔同自1761年列入（I5，v1.12）；蓬斯勒家族1739年起统治那格浦尔。')
                             + '锡塔布尔迪之战后1818年1月9日条约而止；1816年附属条约未能阻止阿帕·萨希卜1817年之战。名义上延续至1853年'
                               '依“无嗣失权”被吞并',
                     reason='Maratha confederate that acted as a state (I5, v1.12)')
    rows = [('Raghuji I Bhonsle', '拉古吉一世·蓬斯勒', 1739, 1755), ('Janoji Bhonsle', '贾诺吉·蓬斯勒', 1755, 1772),
            ('Mudhoji I Bhonsle', '穆德霍吉一世·蓬斯勒', 1772, 1788), ('Raghuji II Bhonsle', '拉古吉二世·蓬斯勒', 1788, 1816),
            ('Parsoji Bhonsle', '帕尔索吉·蓬斯勒', 1816, 1817), ('Mudhoji II Bhonsle', '穆德霍吉二世·蓬斯勒', 1817, 1818)]
    rows = [(n, z, max(s, ns), e) for n, z, s, e in rows if e >= ns]
    rulers(nag, rows, 'title.raja')
    for r in d.rulers(nag):
        if r['name_en'] == 'Mudhoji II Bhonsle':
            d.set_ruler(r['ruler_id'], alt_name_en='Appa Sahib', alt_name_zh='阿帕·萨希卜', source=W, reason='known as Appa Sahib')
    d.add_relation(nag, 'P00847', 'member_of', start=ns, end=1818, source=W)

if GAYA:
    gim = place('place.gimhae', 'Gimhae', '金海', 'KOR')
    gy = new_polity('P00143', fields={'name_en': 'Gaya Confederacy', 'name_zh': '伽倻联盟', 'founder_en': 'Suro',
                                      'founder_zh': '首露王'},
                    start=42, end=562, certainty='disputed', region='reg.east_asia', codes='KOR',
                    phase_en='Gaya league', phase_zh='伽倻诸国', attrs=[A('religion', 'rel.korean_shamanism', 'official'), CAP(gim)],
                    note_en='Traditional founding by Suro of Geumgwan Gaya (42, Samguk yusa); modern historians place the '
                            'confederacy securely from the 2nd–3rd century. A league of Gaya statelets led first by Geumgwan '
                            'Gaya (fell to Silla in 532) and from the 5th century by Daegaya, which joined Baekje against Silla '
                            '(554); ends with Silla’s conquest of Daegaya (562). Members are not recorded separately (I5, v1.12)',
                    note_zh='传统上由金官伽倻首露王建立（42年，《三国遗事》）；现代史家认为联盟确切存在于2—3世纪以后。伽倻诸小国的联盟，'
                            '先以金官伽倻为首（532年亡于新罗），5世纪起以大伽倻为首，554年联合百济攻新罗；562年新罗灭大伽倻而止。'
                            '成员国不单列（I5，v1.12）',
                    reason='confederation treated as a polity in historiography (I5, v1.12)')
    d.add_relation(gy, 'P00139', 'merged_into', start=562, source=W)

if NEGERI_SEMBILAN:
    d.add_term('titles', id='title.yamtuan_besar', en='Yang di-Pertuan Besar', zh='严端', gender='m', source=W)
    smn = place('place.seri_menanti', 'Seri Menanti', '神安池', 'MYS')
    nsm = new_polity('P00785', fields={'name_en': 'Negeri Sembilan', 'name_zh': '森美兰', 'qualifier_en': 'confederation of the luak',
                                       'qualifier_zh': '诸卢阿克邦联', 'founder_en': 'Raja Melewar', 'founder_zh': '拉惹·米列华'},
                     start=1773, end=NS_END, region='reg.southeast_asia', codes='MYS',
                     phase_en='Confederation of the nine luak', phase_zh='九卢阿克邦联',
                     attrs=[A('ethnic_group', 'eth.minangkabau', 'ruling'), A('language', 'lang.classical_malay', 'official'),
                            A('religion', 'rel.sunni_islam', 'official'), CAP(smn)],
                     note_en='Raja Melewar, from Pagaruyung, was installed as the first Yamtuan Besar (1773) with the consent '
                             'of the territorial chiefs of the luak, who chose each ruler and fought under him (I5, v1.12). '
                             + ('After Sungai Ujong took a British Resident (1874), the war of Bukit Putus (1875–1876) ended in '
                                'defeat; from 1876 each district made its own agreement with the British, and the confederation '
                                'no longer acted as a unit. Re-formed under British protection (1889, 1895), which is not '
                                'counted (I2)' if NS_END == 1876 else
                                'Ends 1889, when the remaining luak placed themselves under British protection (I2)'),
                     note_zh='来自帕加鲁容的拉惹·米列华于1773年经诸卢阿克领主同意，就任首位严端；领主们推选统治者并随之作战（I5，v1.12）。'
                             + ('双溪乌绒1874年接受英国驻扎官后，武吉布突之战（1875—1876）失败；1876年起各区分别与英国订约，邦联不再'
                                '作为整体行动。1889、1895年在英国保护下重组，不计入（I2）' if NS_END == 1876 else
                                '1889年其余卢阿克接受英国保护而止（I2）'),
                     reason='confederation with an elected common ruler (I5, v1.12)')
    rulers(nsm, [('Raja Melewar', '拉惹·米列华', 1773, 1795), ('Raja Hitam', '拉惹·伊淡', 1795, 1808),
                 ('Raja Lenggang', '拉惹·棱岸', 1808, 1824), ('Yamtuan Radin', '严端拉丁', 1824, 1861),
                 ('Yamtuan Imam', '严端伊玛目', 1861, 1869), ('Tuanku Antah', '端姑安达', 1872, NS_END)], 'title.yamtuan_besar')

if XIANBEI:
    d.add_term('titles', id='title.daren', en='Daren', zh='大人', gender='m', source=W)
    xb = new_polity('P00201', fields={'name_en': 'Xianbei Confederation', 'name_zh': '鲜卑联盟', 'qualifier_en': 'Tanshihuai',
                                      'qualifier_zh': '檀石槐', 'founder_en': 'Tanshihuai', 'founder_zh': '檀石槐'},
                    start=156, end=189, sp='circa', ep='circa', region='reg.east_asia', codes='MNG;CHN',
                    phase_en='Tanshihuai’s confederation', phase_zh='檀石槐联盟',
                    attrs=[A('ethnic_group', 'eth.xianbei', 'ruling'), A('language', 'lang.xianbei', 'official'),
                           A('religion', 'rel.xianbei_shamanism', 'official')],
                    note_en='Tanshihuai united the Xianbei tribes (first raid on Han, 156) in a tribal confederation under one '
                            'supreme chief, divided into three sections with a court at Mount Danhan; it broke up after his son '
                            'Helian was killed (c. 189). Kebineng’s later union south of the Gobi (to 235) is not recorded '
                            'separately (tribal confederation, one polity: I5)',
                    note_zh='檀石槐统一鲜卑诸部（156年首次寇汉），建立由一位最高首领统率的部落联盟，分为三部，王庭设于弹汗山；其子和连'
                            '被杀（约189年）后瓦解。轲比能其后在漠南的联合（至235年）不单列（部落联盟作一个政权：I5）',
                    reason='tribal confederation under one supreme ruler, missing (I5)')
    rulers(xb, [('Tanshihuai', '檀石槐', 156, 181, 'circa', ''), ('Helian', '和连', 181, 189, '', 'circa')], 'title.daren')

if YAMATAI_NOTE:
    sp = d.spans('P00160')[0]
    if 'Yamatai' not in sp['note_en']:
        d.set_span('P00160', 1, source=sp['source'] or W,
                   note_en=sp['note_en'].rstrip('. ') + '. Himiko’s Wa (Yamatai), which sent envoys to Wei in 239, is not '
                           'recorded separately: its location (Kyushu or Kinai) and its relation to Yamato are disputed',
                   note_zh=sp['note_zh'].rstrip('。') + '。卑弥呼的倭国（邪马台国，239年遣使曹魏）不单列：其位置（九州或畿内）及与大和的关系有争议')

d.save()
