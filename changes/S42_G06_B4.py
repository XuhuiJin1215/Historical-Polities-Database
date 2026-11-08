"""S42 — Stage 2.9, regional pass G06 West, Central and Southern Africa, batch B4: polities starting 1960 to the present (44).

The independent states of West, Central and Southern Africa: realms and their republics (Nigeria, Sierra Leone, the Gambia,
Rhodesia), the republics under v1.9, the communist party-states under v1.14 (Benin, Congo-Brazzaville, Angola; Cabo Verde,
Guinea-Bissau and São Tomé checked), the Central African Empire, Lesotho and Eswatini. Spans checked against English Wikipedia.
Rules: R1 realm → republic, v1.7 renaming, v1.9 republics, v1.14 communist party-states, I1 de facto independence, I2.
Decisions are switches below (see notes/sessions/2026-11-06-S42-G06-B4.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S42_G06_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S42) -----------------------------------------------------------------------------------------
NOTES = True            # D1: source and note on every B4 span; names; ruler fixes (Balewa, Zimbabwe Rhodesia)
BURKINA = 'merge'       # D2: 'merge' = Upper Volta + Burkina Faso one polity 1960– (Sankara's CNR renamed the state on
                        #     4 August 1984, a year after taking power: renaming by the same regime, v1.7; not a
                        #     communist party-state); 'keep' = two polities
ZAIRE = 'merge'         # D3: 'merge' = Republic of the Congo (Léopoldville) + Zaire one polity 1960–1997 (Mobutu's coup
                        #     1965 and the renaming of 1971 are phases, v1.7/v1.9); 'keep' = two polities
DRC_1997 = 'keep'       # D4: 'keep' = new polity from 1997 (AFDL armed overthrow; Mobutu's institutions abolished, state
                        #     re-founded as the DRC; cf. Ethiopia 1991, Libya 2011); 'merge' = one polity 1960– (v1.9 state
                        #     continuity, cf. Uganda 1979). 'merge' needs ZAIRE = 'merge'
BENIN_START = 1975      # D5: People's Republic of Benin from 30 Nov 1975 = redefinition of the existing republic with a
                        #     vanguard party (v1.14 clause 2); 1972 = from Kérékou's coup (clause 3, as Somalia 1969)
CONGO_END = 1991        # D6: People's Republic of the Congo ends 1991 = Sovereign National Conference replaced the
                        #     constitution and restored the name (formal redefinition, v1.14 clause 1; as Benin 1990);
                        #     1992 = constitution approved by referendum 15 March 1992 (enwiki infobox)
LUSO_SPLIT = False      # D8: Cabo Verde, Guinea-Bissau, São Tomé: one-party states whose parties (PAIGC/PAICV, MLSTP) were
                        #     the constitutional leading force, but neither state proclaimed Marxism–Leninism → no split
                        #     (v1.9). True = treat as communist party-states built by the founding regime (clause 3) and
                        #     split at the end: Cabo Verde 1992 (new constitution), Guinea-Bissau 1991 (amendment ending the
                        #     PAIGC's leading role), São Tomé 1990 (new constitution)
GB_START = 1973         # D9: Guinea-Bissau from the PAIGC's declaration of independence (24 Sep 1973; held most of the
                        #     countryside, recognised by most UN members; I1, as Eritrea 1991); 1974 = Portuguese recognition
RELATIONS = True        # D10: succession links

d = Data('.', session='S42')
W = 'enwiki'
DIS = 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def fold(keep, others, why_en, why_zh):
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


B4 = ['P01160', 'P01165', 'P01167', 'P01168', 'P01172', 'P01174', 'P01175', 'P01176', 'P01177', 'P01178', 'P01180', 'P01195',
      'P01205', 'P01231', 'P01237', 'P01243', 'P01251', 'P01259', 'P01287', 'P01298', 'P01161', 'P01163', 'P01166', 'P01169',
      'P01170', 'P01173', 'P01219', 'P01225', 'P01233', 'P01255', 'P01261', 'P01334', 'P01341', 'P01181', 'P01201', 'P01204',
      'P01211', 'P01212', 'P01218', 'P01227', 'P01254', 'P01280', 'P01302', 'P01331']
if DRC_1997 == 'merge' and ZAIRE != 'merge':
    raise SystemExit('DRC_1997 = merge needs ZAIRE = merge')

# ---- D2 Burkina Faso -------------------------------------------------------------------------------------------------
if BURKINA == 'merge':
    fold('P01167', ['P01287'], 'renaming by the same regime (v1.7)', '同一政权之更名（v1.7）')
    d.set_polity('P01167', name_en='Burkina Faso', name_zh='布基纳法索', source=W)
    d.add_name('P01167', 'official', 'Republic of Upper Volta', '上沃尔特共和国', start=1960, end=1984, source=W)
    d.add_name('P01167', 'official', 'Burkina Faso', '布基纳法索', start=1984, source=W,
               note_en='Name given by Sankara\'s National Council of the Revolution (4 August 1984)',
               note_zh='桑卡拉之全国革命委员会所定国名（1984年8月4日）')
    d.set_ruler(rid('P01167', 'Thomas Sankara', 1983), end=1987, source=W, reason='one row after the merge (president 1983–1987)')
    d.delete_ruler(rid('P01167', 'Thomas Sankara', 1984), reason='duplicate after the merge (Upper Volta + Burkina Faso)', source=W)

# ---- D3/D4 Congo-Léopoldville, Zaire, DRC ----------------------------------------------------------------------------
if ZAIRE == 'merge':
    fold('P01163', ['P01233'], 'coup and renaming within the same republic (v1.7, v1.9)', '同一共和国内之政变与更名（v1.7、v1.9）')
    d.set_polity('P01163', name_en='Republic of Zaire', name_zh='扎伊尔共和国', qualifier_en='', qualifier_zh='', source=W)
    d.add_name('P01163', 'official', 'Republic of the Congo', '刚果共和国', start=1960, end=1964, source=W,
               note_en='Conventionally Congo-Léopoldville', note_zh='通称刚果（利奥波德维尔）')
    d.add_name('P01163', 'official', 'Democratic Republic of the Congo', '刚果民主共和国', start=1964, end=1971, source=W,
               note_en='Luluabourg constitution (1 August 1964)', note_zh='卢卢阿堡宪法（1964年8月1日）')
    d.add_name('P01163', 'official', 'Republic of Zaire', '扎伊尔共和国', start=1971, end=1997, source=W,
               note_en='Renamed by Mobutu (27 October 1971)', note_zh='蒙博托改国号（1971年10月27日）')
    keep_m = rid('P01163', 'Mobutu Sese Seko')
    d.set_ruler(keep_m, start=1965, alt_name_en='Joseph-Désiré Mobutu', alt_name_zh='约瑟夫-德西雷·蒙博托', source=W,
                reason='one row after the merge: president from the coup of 24 November 1965; took the name Mobutu Sese Seko in 1972')
    d.delete_ruler(rid('P01163', 'Joseph-Désiré Mobutu'), reason='duplicate after the merge (Congo-Léopoldville + Zaire)', source=W)
    if DRC_1997 == 'merge':
        fold('P01163', ['P01341'], 'armed overthrow of the regime, the state continuing (v1.9)', '政权遭武力推翻，国家延续（v1.9）')
        d.set_polity('P01163', name_en='Democratic Republic of the Congo', name_zh='刚果民主共和国', source=W)
        d.add_name('P01163', 'official', 'Democratic Republic of the Congo', '刚果民主共和国', start=1997, source=W)

# ---- D5 Benin --------------------------------------------------------------------------------------------------------
if BENIN_START != 1975:
    span('P01165', end=BENIN_START, drop_phases=True)
    span('P01251', start=BENIN_START)
    d.delete_ruler(rid('P01165', 'Mathieu Kérékou'), reason='moves to the People\'s Republic (from the 1972 coup, v1.14 clause 3)', source=W)
    d.set_ruler(rid('P01251', 'Mathieu Kérékou'), start=1972, source=W, reason='head of state from the coup of 26 October 1972')

# ---- D6 People's Republic of the Congo -------------------------------------------------------------------------------
if CONGO_END != 1992:
    span('P01225', end=CONGO_END)
    span('P01334', start=CONGO_END)
    d.set_ruler(rid('P01225', 'Denis Sassou Nguesso', 1979), end=CONGO_END, source=W, reason='end of the People\'s Republic (1991)')
    d.set_ruler(rid('P01334', 'Denis Sassou Nguesso', 1992), start=CONGO_END, source=W,
                reason='remained president under the National Conference until August 1992')

# ---- D9 Guinea-Bissau start ------------------------------------------------------------------------------------------
if GB_START != 1973:
    span('P01243', start=GB_START)
    d.set_ruler(rid('P01243', 'Luís Cabral'), start=GB_START, source=W, reason='independence recognised by Portugal (10 September 1974)')

# ---- D1 rulers -------------------------------------------------------------------------------------------------------
if NOTES:
    d.set_ruler(rid('P01160', 'Abubakar Tafawa Balewa'), end=1963, source=W, reason='prime minister of the realm until the republic (1963)')
    d.add_ruler('P01195', role='head_of_government', title_id='title.prime_minister', name_en='Abubakar Tafawa Balewa',
                name_zh='阿布巴卡尔·塔法瓦·巴勒瓦', start=1963, end=1966, source=W,
                reason='prime minister of the First Republic until killed in the coup of 15 January 1966')
    d.add_ruler('P01227', role='head_of_state', title_id='title.president', name_en='Josiah Zion Gumede', name_zh='约西亚·锡安·古梅德',
                start=1979, end=1979, source=W, reason='President of Zimbabwe Rhodesia (1 June – 12 December 1979)')
    d.add_ruler('P01227', role='head_of_government', title_id='title.prime_minister', name_en='Abel Muzorewa', name_zh='阿贝尔·穆佐雷瓦',
                start=1979, end=1979, source=W, reason='Prime Minister of Zimbabwe Rhodesia (1 June – 11 December 1979)')

# ---- D8 Lusophone one-party states (alternative) ---------------------------------------------------------------------
LUSO = {  # pid: (year, new name_en, name_zh, qualifier for the one-party polity en, zh)
    'P01259': (1992, 'Republic of Cabo Verde', '佛得角共和国', 'one-party state', '一党制时期'),
    'P01243': (1991, 'Republic of Guinea-Bissau', '几内亚比绍共和国', 'one-party state', '一党制时期'),
    'P01255': (1990, 'Democratic Republic of São Tomé and Príncipe', '圣多美和普林西比民主共和国', 'one-party state', '一党制时期'),
}
NEW = {}
if LUSO_SPLIT:
    for pid, (y, en, zh, qen, qzh) in LUSO.items():
        cross = [r for r in d.rulers(pid) if int(r['start']) < y < int(r['end'] or 9999)]
        nid = d.split(pid, y, new={'name_en': en, 'name_zh': zh, 'qualifier_en': '', 'qualifier_zh': ''},
                      old={'qualifier_en': qen, 'qualifier_zh': qzh}, source=W,
                      reason_en='end of the one-party state treated as the end of a communist party-state (v1.14 clause 1)',
                      reason_zh='一党制之终结视同共产党国家之终结（v1.14第1款）')
        NEW[pid] = nid
        for r in cross:
            d.add_ruler(nid, role=r['role'], title_id=r['title_id'], name_en=r['name_en'], name_zh=r['name_zh'], start=y,
                        end=r['end'], source=W, reason='continues across the split')
            d.set_ruler(r['ruler_id'], end=y, source=W, reason='split (v1.14 alternative)')

# ---- D1 notes --------------------------------------------------------------------------------------------------------
LUSO_EN = ('the party was the constitutional leading force, but the state never proclaimed itself Marxist–Leninist, so v1.14 '
           'does not apply (v1.9)')
LUSO_ZH = '该党为宪法所定领导力量，然国家从未宣布为马克思列宁主义国家，故不适用v1.14（v1.9）'
N = {
    'P01160': ('Independence from Britain as a Commonwealth realm (1 October 1960). Ends with the republic (1 October 1963, R1)',
               '以英联邦王国脱离英国独立（1960年10月1日）。1963年10月1日成立共和国而止（R1）'),
    'P01195': ('Republic within the Commonwealth from 1 October 1963 (R1). The coups of 1966, 1975, 1983, 1985 and 1993, the civil '
               'war against the secession of Biafra (1967–1970) and the Second (1979–1983) and Fourth (1999–) Republics are phases of '
               'the same republic: the numbering marks new constitutions, not a collapse of the state (v1.9)',
               '1963年10月1日起为英联邦内共和国（R1）。1966、1975、1983、1985、1993年政变，平定比夫拉分离之内战（1967—1970年），以及第二共和国'
               '（1979—1983年）与第四共和国（1999年起）均为同一共和国之阶段：序号标志新宪法，而非国家崩溃（v1.9）'),
    'P01165': (('Independence from France (1 August 1960). The coups of 1963, 1965, 1967, 1969 and 1972, the rotating Presidential '
                'Council (1970–1972) and Kérékou\'s proclamation of Marxism–Leninism (30 November 1974) are phases (v1.9). Ends when '
                'the state was redefined as the People\'s Republic of Benin with a vanguard party (30 November 1975, v1.14 clause 2)')
               if BENIN_START == 1975 else
               ('Independence from France (1 August 1960). The coups of 1963, 1965, 1967 and 1969 and the rotating Presidential '
                'Council (1970–1972) are phases (v1.9). Ends with Kérékou\'s coup (26 October 1972), whose regime built the communist '
                'party-state (v1.14 clause 3)'),
               ('脱离法国独立（1960年8月1日）。1963、1965、1967、1969、1972年政变，轮值总统委员会（1970—1972年），以及克雷库宣布马克思列宁主义'
                '（1974年11月30日）均为阶段（v1.9）。1975年11月30日国家改制为贝宁人民共和国并设先锋党而止（v1.14第2款）')
               if BENIN_START == 1975 else
               ('脱离法国独立（1960年8月1日）。1963、1965、1967、1969年政变及轮值总统委员会（1970—1972年）均为阶段（v1.9）。'
                '克雷库政变（1972年10月26日）而止，其政权建立共产党国家（v1.14第3款）')),
    'P01251': (('Kérékou, in power since the coup of 26 October 1972, proclaimed Marxism–Leninism (30 November 1974) and a year later '
                'renamed the state the People\'s Republic of Benin, with the People\'s Revolutionary Party of Benin as sole vanguard '
                'party (30 November 1975): an existing state redefined as a communist party-state (v1.14 clause 2). ' if BENIN_START == 1975
                else 'Kérékou\'s coup (26 October 1972) brought to power the regime that built the communist party-state: Marxism–'
                'Leninism proclaimed (1974), the state renamed and the PRPB founded as vanguard party (1975), later steps of the '
                'founding regime (v1.14 clause 3). ') +
               'Marxism–Leninism was dropped (7 December 1989). Ends when the National Conference renamed the state the Republic of '
               'Benin (1 March 1990, v1.14 clause 1)',
               ('自1972年10月26日政变掌权之克雷库宣布马克思列宁主义（1974年11月30日），翌年改国号为贝宁人民共和国，以贝宁人民革命党为唯一先锋党'
                '（1975年11月30日）：既有国家改制为共产党国家（v1.14第2款）。' if BENIN_START == 1975 else
                '克雷库政变（1972年10月26日）使建立共产党国家之政权上台：宣布马克思列宁主义（1974年）、改国号并建先锋党贝宁人民革命党（1975年），'
                '均为建国政权之后续步骤（v1.14第3款）。') +
               '1989年12月7日放弃马克思列宁主义。1990年3月1日全国会议改国号为贝宁共和国而止（v1.14第1款）'),
    'P01298': ('The sovereign National Conference (February 1990) ended the communist party-state under Kérékou and renamed the state '
               '(1 March 1990, v1.14). The constitution approved by referendum (December 1990) and Soglo\'s election (1991) followed; '
               'one polity under the republic rule since (v1.9)',
               '主权全国会议（1990年2月）于克雷库治下终结共产党国家并改国号（1990年3月1日，v1.14）。其后公投通过宪法（1990年12月），索格洛当选'
               '（1991年）；此后依共和国规则为同一政体（v1.9）'),
    'P01168': ('Independence from France (28 November 1960) as the Islamic Republic of Mauritania. The coups of 1978, 1980, 1984, 2005 '
               'and 2008 and the 1991 constitution are phases (v1.9); Mauritania held southern Western Sahara 1976–1979',
               '以毛里塔尼亚伊斯兰共和国脱离法国独立（1960年11月28日）。1978、1980、1984、2005、2008年政变及1991年宪法均为阶段（v1.9）；'
               '1976—1979年据有西撒哈拉南部'),
    'P01172': ('Independence from France (7 August 1960). Houphouët-Boigny\'s one-party rule (to 1990), Guéï\'s coup (1999) and the '
               'civil wars (2002–2007, 2010–2011) are phases (v1.9)',
               '脱离法国独立（1960年8月7日）。乌弗埃-博瓦尼一党统治（至1990年）、格伊政变（1999年）及内战（2002—2007、2010—2011年）均为阶段（v1.9）'),
    'P01174': ('Republic from 1 July 1960 (R1; the realm of 1957–1960 is a separate polity). Nkrumah\'s one-party state (1964), the '
               'coups of 1966, 1972, 1978, 1979 and 1981 and the Second (1969), Third (1979) and Fourth (1993) Republics are phases (v1.9)',
               '1960年7月1日起为共和国（R1；1957—1960年之王国另为一政体）。恩克鲁玛一党制（1964年），1966、1972、1978、1979、1981年政变，'
               '以及第二（1969年）、第三（1979年）、第四（1993年）共和国均为阶段（v1.9）'),
    'P01175': ('Proclaimed 22 September 1960 by the Sudanese Republic after the breakup of the Mali Federation with Senegal (20 June – '
               '20 August 1960). Modibo Keïta\'s socialist one-party state was not constitutionally Marxist–Leninist (v1.14 not applied). '
               'The coups of 1968, 1991, 2012, 2020 and 2021 and the loss of the north to rebels (2012–2013) are phases (v1.9)',
               '马里联邦（与塞内加尔，1960年6月20日至8月20日）解体后，苏丹共和国于1960年9月22日宣布成立。莫迪博·凯塔之社会主义一党制宪法上非'
               '马列主义（不适用v1.14）。1968、1991、2012、2020、2021年政变及北部为叛军所据（2012—2013年）均为阶段（v1.9）'),
    'P01176': ('Independence from France (3 August 1960). The coups of 1974, 1996, 1999, 2010 and 2023 and the seven numbered republics '
               'are phases (v1.9)',
               '脱离法国独立（1960年8月3日）。1974、1996、1999、2010、2023年政变及七个序号共和国均为阶段（v1.9）'),
    'P01177': ('Independent within the Mali Federation (20 June 1960); left it on 20 August 1960. Senghor\'s dominant-party rule and the '
               'Senegambia Confederation with the Gambia (1982–1989) are phases (v1.9)',
               '于马里联邦内独立（1960年6月20日），1960年8月20日退出。桑戈尔一党独大及与冈比亚之塞内冈比亚邦联（1982—1989年）均为阶段（v1.9）'),
    'P01178': ('Independence from France (27 April 1960). The coups of 1963 and 1967, Eyadéma\'s rule (1967–2005) and the 2024 '
               'constitution, under which the President of the Council of Ministers leads the government (2025), are phases (v1.9)',
               '脱离法国独立（1960年4月27日）。1963、1967年政变，埃亚德马统治（1967—2005年），以及2024年宪法（2025年起部长会议主席领导政府）均为阶段（v1.9）'),
    'P01180': ('Commonwealth realm from independence (27 April 1961); the military National Reformation Council (1967–1968) is a phase. '
               'Ends with the republic (19 April 1971, R1)',
               '自独立（1961年4月27日）起为英联邦王国；军人国家改革委员会（1967—1968年）为阶段。1971年4月19日成立共和国而止（R1）'),
    'P01237': ('Republic from 19 April 1971 (R1). Stevens\'s one-party state (1978–1991), the NPRC (1992–1996) and AFRC (1997–1998) '
               'juntas and the civil war (1991–2002) are phases (v1.9)',
               '1971年4月19日起为共和国（R1）。史蒂文斯一党制（1978—1991年）、全国临时执政委员会（1992—1996年）与武装部队革命委员会（1997—1998年）'
               '军政府及内战（1991—2002年）均为阶段（v1.9）'),
    'P01205': ('Commonwealth realm from independence (18 February 1965) until the republic (24 April 1970, R1)',
               '自独立（1965年2月18日）至共和国成立（1970年4月24日，R1）为英联邦王国'),
    'P01231': ('Republic from 24 April 1970 (R1). The Senegambia Confederation (1982–1989), Jammeh\'s coup (1994) and the 1997 '
               'constitution are phases (v1.9)',
               '1970年4月24日起为共和国（R1）。塞内冈比亚邦联（1982—1989年）、贾梅政变（1994年）及1997年宪法均为阶段（v1.9）'),
    'P01243': (('Independence declared by the PAIGC at Madina do Boé (24 September 1973), while it administered most of the countryside; '
                'recognised by most UN members within months and by Portugal on 10 September 1974 (I1, as Eritrea 1991). ' if GB_START == 1973
                else 'Independence recognised by Portugal (10 September 1974); the PAIGC\'s declaration (24 September 1973) is nominal. ') +
               ('The PAIGC one-party state (to 1991), the coups of 1980, 2003, 2012 and 2025 and the civil war (1998–1999) are phases; '
                + LUSO_EN if not LUSO_SPLIT else
                'The PAIGC one-party state (treated under v1.14 as a communist party-state built by the founding regime) ends with the '
                'constitutional amendment of May 1991 that ended the party\'s leading role'),
               (('几内亚比绍非洲独立党于马迪纳-杜博埃宣布独立（1973年9月24日），时已治理大部乡野；数月内获多数联合国会员国承认，1974年9月10日获葡萄牙承认'
                 '（I1，如1991年之厄立特里亚）。' if GB_START == 1973 else '1974年9月10日获葡萄牙承认独立；该党1973年9月24日之宣言为名义上之起点。') +
                ('该党一党制（至1991年），1980、2003、2012、2025年政变及内战（1998—1999年）均为阶段；' + LUSO_ZH if not LUSO_SPLIT else
                 '该党一党制（依v1.14视为建国政权所建之共产党国家）至1991年5月修宪终止该党领导地位而止'))),
    'P01259': (('Independence from Portugal (5 July 1975), governed by the PAIGC (from 1981 the PAICV) as a one-party state; the party\'s '
                'leading role (1980 constitution, article 4) was repealed in 1990 and a new constitution adopted in 1992; ' + LUSO_EN)
               if not LUSO_SPLIT else
               ('Independence from Portugal (5 July 1975), governed by the PAIGC (from 1981 the PAICV) as a one-party state (treated '
                'under v1.14 as a communist party-state built by the founding regime); ends with the constitution of 1992'),
               ('脱离葡萄牙独立（1975年7月5日），由几佛独立党（1981年起为佛得角独立党）一党执政；该党领导地位（1980年宪法第4条）于1990年废除，1992年行新宪法；'
                + LUSO_ZH) if not LUSO_SPLIT else
               '脱离葡萄牙独立（1975年7月5日），由几佛独立党（1981年起为佛得角独立党）一党执政（依v1.14视为建国政权所建之共产党国家）；1992年新宪法而止'),
    'P01255': (('Independence from Portugal (12 July 1975) as the Democratic Republic; the MLSTP was the sole party under the '
                'constitution of 5 November 1975. The multiparty constitution of 1990 and the coup attempts of 1995 and 2003 are phases; '
                + LUSO_EN) if not LUSO_SPLIT else
               ('Independence from Portugal (12 July 1975); MLSTP one-party state (treated under v1.14 as a communist party-state built '
                'by the founding regime). Ends with the multiparty constitution of 1990'),
               ('以民主共和国脱离葡萄牙独立（1975年7月12日）；依1975年11月5日宪法，圣普解放运动为唯一政党。1990年多党制宪法及1995、2003年政变未遂'
                '均为阶段；' + LUSO_ZH) if not LUSO_SPLIT else
               '脱离葡萄牙独立（1975年7月12日）；圣普解放运动一党制（依v1.14视为建国政权所建之共产党国家）。1990年多党制宪法而止'),
    'P01161': ('Independence from France (15 August 1960). The Trois Glorieuses revolution (August 1963), Massamba-Débat\'s MNR single '
               'party and Ngouabi\'s coup (September 1968) are phases (v1.9). Ends when Ngouabi proclaimed the People\'s Republic with '
               'the Congolese Party of Labour as Marxist–Leninist vanguard party (31 December 1969, v1.14 clause 2)',
               '脱离法国独立（1960年8月15日）。"光荣三日"革命（1963年8月）、马桑巴-代巴之全国革命运动一党制及恩古瓦比政变（1968年9月）均为阶段（v1.9）。'
               '1969年12月31日恩古瓦比宣布人民共和国、以刚果劳动党为马列主义先锋党而止（v1.14第2款）'),
    'P01225': ('Proclaimed on 31 December 1969 (constitution of January 1970): the existing republic redefined as a Marxist–Leninist '
               'party-state led by the PCT (v1.14 clause 2). Ngouabi\'s assassination (1977) and the 1979 constitution are phases. The '
               'PCT dropped Marxism–Leninism (December 1990). ' +
               ('Ends when the Sovereign National Conference (February–June 1991) replaced the constitution with a Fundamental Act and '
                'restored the name Republic of the Congo (v1.14 clause 1, as Benin 1990); the new constitution followed in March 1992'
                if CONGO_END == 1991 else
                'The Sovereign National Conference (1991) restored the name; ends with the constitution approved by referendum '
                '(15 March 1992, v1.14 clause 1)'),
               '1969年12月31日宣布成立（1970年1月宪法）：既有共和国改制为刚果劳动党领导之马列主义党国（v1.14第2款）。恩古瓦比遇刺（1977年）与1979年宪法均为阶段。'
               '1990年12月劳动党放弃马克思列宁主义。' +
               ('主权全国会议（1991年2—6月）以《基本法》取代宪法、恢复刚果共和国国名而止（v1.14第1款，如1990年之贝宁）；1992年3月行新宪法'
                if CONGO_END == 1991 else '主权全国会议（1991年）恢复国名；1992年3月15日公投通过宪法而止（v1.14第1款）')),
    'P01334': ('The Sovereign National Conference (1991) ended the communist party-state and restored the name, flag and anthem of the '
               'Republic of the Congo (v1.14); constitution of 1992. The civil wars of 1993–1994 and 1997–1999 (Sassou Nguesso\'s return '
               'with Angolan support) and the constitutions of 2002 and 2015 are phases (v1.9)',
               '主权全国会议（1991年）终结共产党国家，恢复刚果共和国之国名、国旗与国歌（v1.14）；1992年宪法。1993—1994年与1997—1999年内战'
               '（萨苏-恩格索借安哥拉之助复位）及2002、2015年宪法均为阶段（v1.9）'),
    'P01166': ('Independence from France (13 August 1960). Bokassa\'s Saint-Sylvestre coup (1 January 1966) is a phase. Ends when '
               'Bokassa proclaimed the Central African Empire (4 December 1976, R1)',
               '脱离法国独立（1960年8月13日）。博卡萨之圣西尔维斯特政变（1966年1月1日）为阶段。1976年12月4日博卡萨宣布中非帝国而止（R1）'),
    'P01261': ('Bokassa proclaimed the Central African Empire (4 December 1976; crowned 4 December 1977): monarchy, R1. Ends when '
               'French troops (Operation Caban) restored Dacko and the republic (20–21 September 1979)',
               '博卡萨宣布中非帝国（1976年12月4日；1977年12月4日加冕）：君主制，R1。1979年9月20—21日法军（卡邦行动）扶达科复位、恢复共和而止'),
    'P01169': ('Independence of French Cameroun (1 January 1960). The union with the former British Southern Cameroons as the Federal '
               'Republic (1 October 1961) absorbed a trust territory, not a state, so it is a phase; so are the unitary United Republic '
               '(1972) and the name Republic of Cameroon (1984) (v1.7, v1.9)',
               '法属喀麦隆独立（1960年1月1日）。与前英属南喀麦隆联合为联邦共和国（1961年10月1日）乃并入托管领土而非国家，故为阶段；'
               '单一制之联合共和国（1972年）与国名喀麦隆共和国（1984年）亦然（v1.7、v1.9）'),
    'P01170': ('Independence from France (11 August 1960). The civil wars (1965–1979, 1979–1982), the Transitional Government of '
               'National Unity (1979–1982), the seizures of N\'Djamena by Habré (1982) and Déby (1990) and the Libyan occupation of the '
               'Aouzou Strip (to 1994) are phases: the state continued (v1.9)',
               '脱离法国独立（1960年8月11日）。内战（1965—1979、1979—1982年）、民族团结过渡政府（1979—1982年）、哈布雷（1982年）与代比（1990年）'
               '武力夺取恩贾梅纳，以及利比亚占领奥祖地带（至1994年）均为阶段：国家延续（v1.9）'),
    'P01173': ('Independence from France (17 August 1960). The Bongo period (1967–2023) and the 2023 coup are phases (v1.9)',
               '脱离法国独立（1960年8月17日）。邦戈时期（1967—2023年）与2023年政变均为阶段（v1.9）'),
    'P01219': ('Independence from Spain (12 October 1968). Macías Nguema\'s one-party dictatorship and Obiang\'s coup (3 August 1979) '
               'are phases (v1.9)',
               '脱离西班牙独立（1968年10月12日）。马西埃·恩圭马一党独裁与奥比昂政变（1979年8月3日）均为阶段（v1.9）'),
    'P01181': ('Republic from 31 May 1961 (R1), outside the Commonwealth until 1994. Apartheid, the tricameral constitution (1983) and '
               'the negotiated end of apartheid under the interim (1993) and final (1996) constitutions are phases of the same republic '
               '(v1.9). The nominally independent bantustans (Transkei, Bophuthatswana, Venda, Ciskei, 1976–1994) are excluded as '
               'puppet states',
               '1961年5月31日起为共和国（R1），至1994年不在英联邦内。种族隔离、三院制宪法（1983年）以及依临时宪法（1993年）与正式宪法（1996年）'
               '谈判终结种族隔离均为同一共和国之阶段（v1.9）。名义独立之黑人家园（特兰斯凯、博普塔茨瓦纳、文达、西斯凯，1976—1994年）作为傀儡国排除'),
    'P01201': ('Independence from Britain as a republic (24 October 1964). Kaunda\'s one-party "Second Republic" (1972–1991) and the '
               'Third Republic (1991) are phases (v1.9)',
               '以共和国脱离英国独立（1964年10月24日）。卡翁达一党制"第二共和国"（1972—1991年）与第三共和国（1991年）均为阶段（v1.9）'),
    'P01204': ('Unilateral Declaration of Independence by Ian Smith\'s government (11 November 1965), still professing loyalty to the '
               'Queen; recognised by no state, but in effective control of Southern Rhodesia (I1). Ends with the republic (2 March '
               '1970, R1)',
               '伊恩·史密斯政府单方面宣布独立（1965年11月11日），仍奉女王为君；未获任何国家承认，然实际控制南罗得西亚（I1）。1970年3月2日成立共和国而止（R1）'),
    'P01227': ('Republic proclaimed 2 March 1970 (R1). The Internal Settlement constitution renamed the state Zimbabwe Rhodesia under a '
               'majority government led by Abel Muzorewa (1 June 1979): a new constitution and name of the same unrecognised state, a '
               'phase (v1.7, v1.9). Ends when it returned to British rule as the colony of Southern Rhodesia under the Lancaster House '
               'Agreement (12 December 1979, I2)',
               '1970年3月2日宣布共和国（R1）。"内部解决"宪法于穆佐雷瓦领导之多数派政府下改国号为津巴布韦-罗得西亚（1979年6月1日）：同一未获承认国家之新宪法'
               '与国名，为阶段（v1.7、v1.9）。1979年12月12日依兰开斯特大厦协议复归英国统治为南罗得西亚殖民地而止（I2）'),
    'P01280': ('Independence from Britain (18 April 1980) after elections under the Lancaster House Agreement. The executive presidency '
               '(1987), the 2013 constitution and the 2017 military intervention that replaced Mugabe with Mnangagwa are phases (v1.9)',
               '依兰开斯特大厦协议选举后脱离英国独立（1980年4月18日）。行政总统制（1987年）、2013年宪法及2017年以姆南加古瓦取代穆加贝之军事干预均为阶段（v1.9）'),
    'P01211': ('Independence from Britain as a kingdom under Moshoeshoe II (4 October 1966). Jonathan\'s suspension of the constitution '
               '(1970), military rule (1986–1993), the deposition (1990) and restoration (1995) of Moshoeshoe II and the South African-led '
               'intervention (1998) are phases',
               '以莫肖肖二世为王脱离英国独立（1966年10月4日）。乔纳森中止宪法（1970年）、军政（1986—1993年）、莫肖肖二世被废（1990年）与复位（1995年）'
               '及南非主导之干预（1998年）均为阶段'),
    'P01212': ('Independence from Britain as a republic (30 September 1966); multiparty rule throughout',
               '以共和国脱离英国独立（1966年9月30日）；始终为多党制'),
    'P01218': ('Independence from Britain (6 September 1968) under Sobhuza II of the Dlamini dynasty, which had ruled Swaziland before '
               'the British protectorate (1903–1968; the earlier kingdom is a Stage 7 candidate). Sobhuza\'s repeal of the constitution '
               '(1973) is a phase (v1.4); the name changed from Swaziland to Eswatini in 2018 (v1.7)',
               '在德拉米尼王朝之索布扎二世治下脱离英国独立（1968年9月6日）；该王朝于英国保护（1903—1968年）前已统治斯威士兰（前期王国为第七阶段候选）。'
               '索布扎废除宪法（1973年）为阶段（v1.4）；2018年国名由斯威士兰改为埃斯瓦蒂尼（v1.7）'),
    'P01254': ('Independence from Portugal proclaimed by the MPLA in Luanda (11 November 1975), recognised as the government of Angola '
               'while the civil war with UNITA and the FNLA went on. The MPLA, which founded the state, made itself a Marxist–Leninist '
               'vanguard party (MPLA–Labour Party, December 1977): a later step of the founding regime (v1.14 clause 3). Multiparty rule '
               'was introduced in 1991 (a phase); ends with the constitutional law of 16 September 1992 that renamed the state the '
               'Republic of Angola (v1.14 clause 1, as Mongolia 1992)',
               '安人运于罗安达宣布脱离葡萄牙独立（1975年11月11日），在与安盟、安解阵内战中获承认为安哥拉政府。建国之安人运自改为马列主义先锋党（安人运—劳动党，'
               '1977年12月）：建国政权之后续步骤（v1.14第3款）。1991年实行多党制（阶段）；1992年9月16日宪法性法律改国号为安哥拉共和国而止（v1.14第1款，如1992年之蒙古）'),
    'P01331': ('The constitutional law of 16 September 1992 renamed the state the Republic of Angola and ended the People\'s Republic '
               '(v1.14). The renewed civil war (1992–2002) and the 2010 constitution are phases (v1.9)',
               '1992年9月16日宪法性法律改国号为安哥拉共和国，终结人民共和国（v1.14）。再起之内战（1992—2002年）与2010年宪法均为阶段（v1.9）'),
    'P01302': ('Independence from South African administration (21 March 1990) under UN Security Council Resolution 435; South Africa '
               'transferred Walvis Bay in 1994',
               '依联合国安理会第435号决议脱离南非管治独立（1990年3月21日）；1994年南非移交鲸湾'),
}
BF = (('Independence from France as the Republic of Upper Volta (5 August 1960). The coups of 1966, 1980, 1982, 1983, 1987, 2015 and '
       '2022 are phases (v1.9). Sankara\'s National Council of the Revolution, in power since 4 August 1983, renamed the state Burkina '
       'Faso on 4 August 1984: a renaming by the same regime (v1.7), and the CNR, which ruled without a constitution, was not a '
       'communist party-state',
       '以上沃尔特共和国脱离法国独立（1960年8月5日）。1966、1980、1982、1983、1987、2015、2022年政变均为阶段（v1.9）。自1983年8月4日掌权之桑卡拉'
       '全国革命委员会于1984年8月4日改国号为布基纳法索：同一政权之更名（v1.7）；该委员会无宪法而治，非共产党国家'))
if BURKINA == 'merge':
    N['P01167'] = BF
else:
    N['P01167'] = ('Independence from France (5 August 1960). The coups of 1966, 1980, 1982 and 1983 are phases (v1.9). Ends with the '
                   'renaming to Burkina Faso (4 August 1984)', '脱离法国独立（1960年8月5日）。1966、1980、1982、1983年政变均为阶段（v1.9）。'
                   '1984年8月4日更名布基纳法索而止')
    N['P01287'] = ('Renamed Burkina Faso by Sankara\'s National Council of the Revolution (4 August 1984). The coups of 1987, 2015 and '
                   '2022 are phases (v1.9)', '桑卡拉之全国革命委员会改国号为布基纳法索（1984年8月4日）。1987、2015、2022年政变均为阶段（v1.9）')
ZR_END = ('Ends when the AFDL rebellion, backed by Rwanda and Uganda, took Kinshasa and Mobutu fled (17 May 1997): armed overthrow '
          'and re-founding of the state as the Democratic Republic of the Congo',
          '1997年5月17日卢旺达、乌干达支持之刚果解放民主力量联盟攻克金沙萨、蒙博托出逃而止：政权遭武力推翻，国家重建为刚果民主共和国')
ZR = ('Independence from Belgium (30 June 1960). The Congo Crisis (1960–1965), with the secessions of Katanga and South Kasai and the '
      'Stanleyville government, the Luluabourg constitution and the name Democratic Republic of the Congo (1964), Mobutu\'s coup '
      '(24 November 1965) and his renaming of the state Republic of Zaire (27 October 1971) are phases of the same republic (v1.7, v1.9)',
      '脱离比利时独立（1960年6月30日）。刚果危机（1960—1965年，含加丹加与南开赛分离及斯坦利维尔政府）、卢卢阿堡宪法与国名刚果民主共和国（1964年）、'
      '蒙博托政变（1965年11月24日）及其改国号为扎伊尔共和国（1971年10月27日）均为同一共和国之阶段（v1.7、v1.9）')
DRC = ('Laurent-Désiré Kabila\'s AFDL took Kinshasa (17 May 1997), abolished Mobutu\'s institutions and re-founded the state as the '
       'Democratic Republic of the Congo (cf. Ethiopia 1991, Libya 2011). The Second Congo War (1998–2003), the transition (2003–2006) '
       'and the 2006 constitution are phases (v1.9)',
       '洛朗-德西雷·卡比拉之刚果解放民主力量联盟攻克金沙萨（1997年5月17日），废除蒙博托之制度，重建国家为刚果民主共和国（参照1991年之埃塞俄比亚、2011年之利比亚）。'
       '第二次刚果战争（1998—2003年）、过渡期（2003—2006年）及2006年宪法均为阶段（v1.9）')
if ZAIRE == 'merge' and DRC_1997 == 'merge':
    N['P01163'] = (ZR[0] + '. Kabila\'s AFDL took Kinshasa and renamed the state the Democratic Republic of the Congo (17 May 1997); '
                   'the Second Congo War (1998–2003) and the 2006 constitution are phases: the state continued (v1.9)',
                   ZR[1] + '。卡比拉之刚果解放民主力量联盟攻克金沙萨并改国号为刚果民主共和国（1997年5月17日）；第二次刚果战争（1998—2003年）与2006年宪法均为阶段：国家延续（v1.9）')
elif ZAIRE == 'merge':
    N['P01163'] = (ZR[0] + '. ' + ZR_END[0], ZR[1] + '。' + ZR_END[1])
    N['P01341'] = DRC
else:
    N['P01163'] = ('Independence from Belgium (30 June 1960). The Congo Crisis (1960–1965), the name Democratic Republic of the Congo '
                   '(1964) and Mobutu\'s coup (1965) are phases (v1.9). Ends with the renaming to Zaire (27 October 1971)',
                   '脱离比利时独立（1960年6月30日）。刚果危机（1960—1965年）、国名刚果民主共和国（1964年）与蒙博托政变（1965年）均为阶段（v1.9）。'
                   '1971年10月27日改称扎伊尔而止')
    N['P01233'] = ('Renamed Republic of Zaire by Mobutu (27 October 1971). ' + ZR_END[0], '蒙博托改国号为扎伊尔共和国（1971年10月27日）。' + ZR_END[1])
    N['P01341'] = DRC
LUSO_NEW = {
    'P01259': ('The 1992 constitution established multiparty democracy (v1.14 alternative: end of the one-party state)',
               '1992年宪法确立多党民主（v1.14备选：一党制终结）'),
    'P01243': ('The constitutional amendment of May 1991 ended the PAIGC\'s leading role (v1.14 alternative). The coups of 2003, 2012 and '
               '2025 and the civil war (1998–1999) are phases (v1.9)',
               '1991年5月修宪终止几佛独立党之领导地位（v1.14备选）。2003、2012、2025年政变及内战（1998—1999年）均为阶段（v1.9）'),
    'P01255': ('The multiparty constitution of 1990 ended the MLSTP one-party state (v1.14 alternative). The coup attempts of 1995 and '
               '2003 are phases (v1.9)', '1990年多党制宪法终结圣普解放运动一党制（v1.14备选）。1995、2003年政变未遂均为阶段（v1.9）'),
}

if NOTES:
    alive = {p['polity_id'] for p in d.t['polities']}
    for pid, (en, zh) in N.items():
        if pid in alive:
            span(pid, note_en=en, note_zh=zh)
    for pid, nid in NEW.items():
        span(nid, note_en=LUSO_NEW[pid][0], note_zh=LUSO_NEW[pid][1])
    for pid in B4 + list(NEW.values()):
        if pid in alive or pid in NEW.values():
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))
    # names
    for pid, en, zh, a, b in (
            ('P01169', 'Republic of Cameroon', '喀麦隆共和国', 1960, 1961),
            ('P01169', 'Federal Republic of Cameroon', '喀麦隆联邦共和国', 1961, 1972),
            ('P01169', 'United Republic of Cameroon', '喀麦隆联合共和国', 1972, 1984),
            ('P01169', 'Republic of Cameroon', '喀麦隆共和国', 1984, ''),
            ('P01218', 'Kingdom of Swaziland', '斯威士兰王国', 1968, 2018),
            ('P01218', 'Kingdom of Eswatini', '埃斯瓦蒂尼王国', 2018, ''),
            ('P01227', 'Zimbabwe Rhodesia', '津巴布韦-罗得西亚', 1979, 1979)):
        d.add_name(pid, 'official', en, zh, start=a, end=b, source=W)
    for pid, en, zh in (('P01172', 'Ivory Coast', '象牙海岸'), ('P01259', 'Cape Verde', '佛得角'),
                        ('P01165', 'Dahomey', '达荷美'), ('P01204', 'Southern Rhodesia (UDI)', '南罗得西亚（单方面独立）')):
        d.add_name(pid, 'alternative', en, zh, source=W)

# ---- D10 relations ---------------------------------------------------------------------------------------------------
if RELATIONS:
    alive = {p['polity_id'] for p in d.t['polities']}

    def rel(a, b, y, en='', zh='', t='succeeded_by'):
        if a in alive and b in alive and a != b:
            d.add_relation(a, b, t, start=y, source=W, note_en=en, note_zh=zh)
    RR = ('Realm → republic (R1)', '王国→共和国（R1）')
    rel('P01160', 'P01195', 1963, *RR)
    rel('P01180', 'P01237', 1971, *RR)
    rel('P01205', 'P01231', 1970, *RR)
    rel('P01204', 'P01227', 1970, *RR)
    rel('P01227', 'P01280', 1980, 'After British rule as the colony of Southern Rhodesia (December 1979 – April 1980)',
        '其间复为英国南罗得西亚殖民地（1979年12月—1980年4月）')
    rel('P01165', 'P01251', BENIN_START, 'Communist party-state established (v1.14)', '建立共产党国家（v1.14）')
    rel('P01251', 'P01298', 1990, 'End of the communist party-state (v1.14)', '共产党国家终结（v1.14）')
    rel('P01161', 'P01225', 1969, 'Communist party-state established (v1.14)', '建立共产党国家（v1.14）')
    rel('P01225', 'P01334', CONGO_END, 'End of the communist party-state (v1.14)', '共产党国家终结（v1.14）')
    rel('P01254', 'P01331', 1992, 'End of the communist party-state (v1.14)', '共产党国家终结（v1.14）')
    if ZAIRE == 'merge':
        rel('P01163', 'P01341', 1997, 'Armed overthrow of Mobutu (AFDL)', '蒙博托遭武力推翻（刚果解放民主力量联盟）')
    else:
        rel('P01163', 'P01233', 1971, 'Renaming', '更名')
        rel('P01233', 'P01341', 1997, 'Armed overthrow of Mobutu (AFDL)', '蒙博托遭武力推翻（刚果解放民主力量联盟）')
    if BURKINA != 'merge':
        rel('P01167', 'P01287', 1984, 'Renaming', '更名')
    rel('P01166', 'P01261', 1976, 'Empire proclaimed (R1)', '宣布帝国（R1）')
    # (no CAE → CAR link for 1979: the republic is the same polity resuming after a gap, and V18 needs a successor to
    #  start after its predecessor; the CAR's second span note records the restoration)
    for pid, nid in NEW.items():
        rel(pid, nid, LUSO[pid][0], 'End of the one-party state (v1.14 alternative)', '一党制终结（v1.14备选）')

d.save()
