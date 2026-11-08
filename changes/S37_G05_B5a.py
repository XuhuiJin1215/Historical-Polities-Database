"""S37 — Stage 2.8, regional pass G05 North and East Africa, batch B5a: polities starting 1900–1969 (27).

Independent Egypt, Libya, Tunisia, Morocco, Sudan, Algeria, Somalia, Madagascar, the Great Lakes states, the East African
Commonwealth realms and republics, Mauritius; plus the later renamings of these states, which fold into them here.
Spans checked against English Wikipedia.
Rules: R1 (state form; renaming is not re-proclamation, v1.7), v1.9 republic rule (republics continue through coups, juntas and
new constitutions; split at state collapse and re-founding or a change of state form), union states as new polities (Yemen 1990,
S32), Commonwealth realm → republic splits (R1; Ceylon, Pakistan), I3 case note S32 (nominal proclamations), v1.11 end notes.
Decisions are switches below (see notes/sessions/2026-11-03-S37-G05-B5a.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S37_G05_B5a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S37) -----------------------------------------------------------------------------------------
PRECISION = True      # D1: notes (incl. nominal starts/ends) and sources on every B5a span; realms → republics kept split (R1)
SUDAN = 'merge'       # D2: 'merge' = Republic of Sudan 1956– one polity (P01223 1969 and P01288 1985 folded in: coups and
                      #     renamings, v1.9); 'keep' = three polities
LIBYA = 'merge'       # D3: 'merge' = Gaddafi's Libya 1969–2011 one polity (Libyan Arab Republic + Jamahiriya 1977: renaming
                      #     and a new system under the same regime, v1.7/v1.9); 'keep' = two polities
SOMALIA = 'keep'      # D4 (revised under v1.14, S38): 'keep' = Somali Republic 1960–1969 and Somali Democratic Republic 1969–1991
                      #     (Barre's regime founded a communist party-state: scientific socialism 1970, vanguard party 1976);
                      #     'merge' = one polity 1960–1991 (the original S37 proposal under v1.9 alone)
MADAGASCAR = 'keep'   # D5 (revised under v1.14, S38): 'keep' = Malagasy Republic 1960–1975, Democratic Republic of Madagascar
                      #     1975–1992 (a Marxist–Leninist state by the 1975 Charter), Republic of Madagascar 1992–;
                      #     'merge' = one polity 1960– (the original S37 proposal under v1.9 alone)
EGYPT = 'B'           # D6: 'B' = United Arab Republic 1958 and Arab Republic of Egypt 1971 one polity (renaming after Syria's
                      #     secession, v1.7); Republic of Egypt 1953–1958 stays separate (the union was a new state, as Yemen
                      #     1990 and Tanzania 1964); 'A' = all three one polity 1953– (union treated as a phase);
                      #     'keep' = three polities
RELATIONS = True      # D7: succession and union relations among the B5a polities

d = Data('.', session='S37')
W = 'enwiki'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def fold(keep, others, why_en, why_zh):
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


NOTES = {
    'P01086': ('Britain ended its protectorate unilaterally (28 February 1922), reserving defence, communications, the Sudan and the '
               'protection of foreigners; Sultan Fuad took the title of king (March 1922). The Sultanate of Egypt (1914–1922) was a '
               'British protectorate and is not included (I2). The Anglo-Egyptian Treaty (1936) narrowed the reservations. Ended '
               'when the Revolutionary Command Council abolished the monarchy (18 June 1953, R1)',
               '英国单方面终止保护（1922年2月28日），保留国防、交通、苏丹与保护外侨诸事项；苏丹福阿德称王（1922年3月）。埃及苏丹国（1914—1922年）为英国保护国，'
               '不收录（I2）。1936年英埃条约缩小保留事项。1953年6月18日革命指导委员会废除君主制而止（R1）'),
    'P01143': ('United Kingdom of Libya under Idris I, independent from British and French administration (24 December 1951); federal '
               'until 1963, then the Kingdom of Libya. Idris\'s Emirate of Cyrenaica (1949–1951) was under British administration '
               '(not included). Overthrown by Gaddafi\'s Free Officers (1 September 1969, R1)',
               '伊德里斯一世之利比亚联合王国，脱离英法管理而独立（1951年12月24日）；1963年前为联邦，后称利比亚王国。伊德里斯之昔兰尼加埃米尔国（1949—1951年）处英国管理之下'
               '（不收录）。1969年9月1日为卡扎菲之自由军官所推翻（R1）'),
    'P01144': ('Republic proclaimed by the Revolutionary Command Council (18 June 1953, R1). Ends when Egypt and Syria formed the '
               'United Arab Republic, a new unitary state (22 February 1958)',
               '革命指导委员会宣布共和（1953年6月18日，R1）。1958年2月22日埃及与叙利亚组成新的单一制国家阿拉伯联合共和国而止'),
    'P01148': ('Independence from the French protectorate (20 March 1956) under the Husainid bey Muhammad VIII al-Amin, who took the '
               'title of king. The Constituent Assembly abolished the monarchy (25 July 1957, R1)',
               '于侯赛因王朝贝伊穆罕默德八世·阿明治下脱离法国保护独立（1956年3月20日），其称国王。1957年7月25日制宪议会废除君主制（R1）'),
    'P01151': ('Independence from the French protectorate (2 March 1956); the Spanish zone (April 1956) and Tangier (October 1956) '
               'followed, Tarfaya (1958) and Ifni (1969) later. Mohammed V reigned as sultan until he took the title of king (August '
               '1957). The coups attempted in 1971 and 1972 are not breaks',
               '脱离法国保护独立（1956年3月2日）；随后收回西班牙区（1956年4月）与丹吉尔（1956年10月），后收回塔尔法亚（1958年）与伊夫尼（1969年）。'
               '穆罕默德五世以苏丹在位，至1957年8月称王。1971、1972年未遂政变不构成中断'),
    'P01154': ('Republic proclaimed (25 July 1957, R1). Ben Ali\'s takeover (1987), the revolution (2011) and the constitutions of 2014 '
               'and 2022 are phases of the same republic (v1.9)',
               '宣布共和（1957年7月25日，R1）。本·阿里掌权（1987年）、革命（2011年）及2014、2022年宪法均为同一共和国之阶段（v1.9）'),
    'P01191': ('Independence after the war against France (5 July 1962). The Provisional Government (GPRA), proclaimed in exile in '
               '1958, held no territory: nominal start, not counted (I3 case note S32). Boumediene\'s coup (1965), the army\'s '
               'intervention (1992) and the civil war are phases of the same republic (v1.9)',
               '对法战争后独立（1962年7月5日）。1958年于流亡中宣布之临时政府未控制领土：名义上之起始，不计入（S32之I3案例说明）。布迈丁政变（1965年）、'
               '军方干预（1992年）及内战均为同一共和国之阶段（v1.9）'),
    'P01179': ('Commonwealth realm on independence (9 December 1961); became a republic a year later (R1)',
               '独立时为英联邦王国（1961年12月9日）；一年后改行共和（R1）'),
    'P01184': ('Republic within the Commonwealth (9 December 1962, R1) under Julius Nyerere. Ends with the union with Zanzibar, a new '
               'state (26 April 1964)', '尼雷尔治下之英联邦内共和国（1962年12月9日，R1）。1964年4月26日与桑给巴尔合并为新国家而止'),
    'P01183': ('Commonwealth realm on independence (9 October 1962); a year later the federal constitution made the Kabaka of Buganda '
               'president (R1)', '独立时为英联邦王国（1962年10月9日）；一年后联邦宪法以布干达卡巴卡为总统（R1）'),
    'P01197': ('Republic from 9 October 1963 (R1), with the Kabaka of Buganda as president. Obote\'s 1966–1967 constitutions, which '
               'abolished the kingdoms, Amin\'s coup (1971), the war of 1979 and Museveni\'s takeover (1986) are phases of the same '
               'republic (v1.9)', '1963年10月9日起为共和国（R1），布干达卡巴卡任总统。奥博特1966—1967年宪法（废除诸王国）、阿明政变（1971年）、1979年战争及穆塞韦尼掌权（1986年）'
               '均为同一共和国之阶段（v1.9）'),
    'P01185': ('Independence from Belgian trusteeship as a kingdom under Mwambutsa IV (1 July 1962). Ends when Michel Micombero '
               'deposed Ntare V and proclaimed a republic (28 November 1966, R1)',
               '于姆瓦姆布察四世治下脱离比利时托管、以王国独立（1962年7月1日）。1966年11月28日米孔贝罗废恩塔雷五世、宣布共和而止（R1）'),
    'P01192': ('Independence from Belgian trusteeship (1 July 1962). The republic proclaimed at Gitarama (28 January 1961) was under '
               'Belgian trusteeship: nominal start, not counted (I2). Habyarimana\'s coup (1973), the genocide and the RPF victory '
               '(1994) are phases of the same republic (v1.9)',
               '脱离比利时托管独立（1962年7月1日）。吉塔拉马宣布之共和国（1961年1月28日）尚处比利时托管之下：名义上之起始，不计入（I2）。哈比亚利马纳政变（1973年）、'
               '种族灭绝及卢旺达爱国阵线胜利（1994年）均为同一共和国之阶段（v1.9）'),
    'P01193': ('Commonwealth realm on independence (12 December 1963); became a republic a year later (R1)',
               '独立时为英联邦王国（1963年12月12日）；一年后改行共和（R1）'),
    'P01200': ('Republic from 12 December 1964 (R1). The one-party state (1982–1991) and the 2010 constitution are phases (v1.9)',
               '1964年12月12日起为共和国（R1）。一党制（1982—1991年）与2010年宪法均为阶段（v1.9）'),
    'P01198': ('Commonwealth realm on independence (6 July 1964); became a republic two years later (R1)',
               '独立时为英联邦王国（1964年7月6日）；两年后改行共和（R1）'),
    'P01214': ('Republic from 6 July 1966 (R1). Banda\'s one-party rule and the multiparty constitution (1994) are phases (v1.9)',
               '1966年7月6日起为共和国（R1）。班达一党统治与多党宪法（1994年）均为阶段（v1.9）'),
    'P01202': ('Union of Tanganyika and Zanzibar (26 April 1964), a new state like Yemen in 1990; named the United Republic of '
               'Tanganyika and Zanzibar until October 1964. Zanzibar keeps its own government. The People\'s Republic of Zanzibar (January–'
               'April 1964, after the revolution) lasted about three months, too short for I3',
               '坦噶尼喀与桑给巴尔合并（1964年4月26日），为新国家，如1990年之也门；1964年10月前称坦噶尼喀和桑给巴尔联合共和国。桑给巴尔保有自身政府。桑给巴尔人民共和国（1964年1—4月，革命后）仅存约三月，未满I3'),
    'P01213': ('Republic proclaimed by Michel Micombero (28 November 1966, R1). The coups of 1976, 1987 and 1996, the civil war '
               '(1993–2005) and the 2005 constitution are phases of the same republic (v1.9)',
               '米孔贝罗宣布共和（1966年11月28日，R1）。1976、1987、1996年政变、内战（1993—2005年）及2005年宪法均为同一共和国之阶段（v1.9）'),
    'P01216': ('Commonwealth realm on independence (12 March 1968); became a republic in 1992 (R1)',
               '独立时为英联邦王国（1968年3月12日）；1992年改行共和（R1）'),
}

B5A = ['P01086', 'P01143', 'P01144', 'P01148', 'P01149', 'P01151', 'P01154', 'P01156', 'P01162', 'P01164', 'P01179', 'P01191',
       'P01183', 'P01184', 'P01185', 'P01192', 'P01193', 'P01197', 'P01198', 'P01200', 'P01202', 'P01213', 'P01214', 'P01216',
       'P01222', 'P01223', 'P01224']

# ---- D1 notes --------------------------------------------------------------------------------------------------------
if PRECISION:
    for pid, (en, zh) in NOTES.items():
        span(pid, note_en=en, note_zh=zh)

# ---- D2 Sudan --------------------------------------------------------------------------------------------------------
SUD = ('Independence from the Anglo-Egyptian condominium (1 January 1956). Nimeiry\'s coup (1969; Democratic Republic of the Sudan), '
       'the 1985 coup, Bashir\'s coup (1989), the revolution (2019), the secession of South Sudan (2011) and the civil war from 2023 '
       'are phases of the same republic (v1.9)',
       '脱离英埃共管独立（1956年1月1日）。尼迈里政变（1969年；苏丹民主共和国）、1985年政变、巴希尔政变（1989年）、革命（2019年）、南苏丹独立（2011年）及2023年起之内战'
       '均为同一共和国之阶段（v1.9）')
if SUDAN == 'merge':
    fold('P01149', ['P01223', 'P01288'], 'coups and renamings of the same republic (v1.9)', '同一共和国之政变与更名（v1.9）')
    d.set_polity('P01149', qualifier_en='', qualifier_zh='', source=W)
    span('P01149', note_en=SUD[0], note_zh=SUD[1])
    d.add_name('P01149', 'official', 'Republic of the Sudan', '苏丹共和国', start=1956, end=1969, source=W)
    d.add_name('P01149', 'official', 'Democratic Republic of the Sudan', '苏丹民主共和国', start=1969, end=1985, source=W)
    d.add_name('P01149', 'official', 'Republic of the Sudan', '苏丹共和国', start=1985, source=W)
elif PRECISION:
    span('P01149', note_en=SUD[0].split('. ')[0], note_zh=SUD[1].split('。')[0])

# ---- D3 Libya --------------------------------------------------------------------------------------------------------
LIB = ('Gaddafi\'s Free Officers overthrew the monarchy (1 September 1969, R1): Libyan Arab Republic. The Jamahiriya ("state of the '
       'masses", 1977; "Great" added 1986) renamed the state and reorganised it under the same regime, not a re-founding (v1.7, v1.9). '
       'Ended with the fall of Tripoli to the rebels (August 2011) and Gaddafi\'s death (October 2011)',
       '卡扎菲之自由军官推翻君主制（1969年9月1日，R1）：阿拉伯利比亚共和国。民众国（“群众之国”，1977年；1986年冠以“大”）为同一政权下之更名与改组，非重新立国'
       '（v1.7、v1.9）。2011年8月的黎波里为反对派所克、10月卡扎菲身亡而亡')
if LIBYA == 'merge':
    fold('P01222', ['P01266'], 'renaming and reorganisation under the same regime (v1.7, v1.9)', '同一政权下之更名与改组（v1.7、v1.9）')
    d.set_polity('P01222', name_en='Libyan Arab Jamahiriya', name_zh='阿拉伯利比亚民众国', source=W)
    span('P01222', note_en=LIB[0], note_zh=LIB[1])
    d.add_name('P01222', 'official', 'Libyan Arab Republic', '阿拉伯利比亚共和国', start=1969, end=1977, source=W)
    d.add_name('P01222', 'official', 'Socialist People\'s Libyan Arab Jamahiriya', '社会主义阿拉伯利比亚人民民众国', start=1977, end=1986, source=W)
    d.add_name('P01222', 'official', 'Great Socialist People\'s Libyan Arab Jamahiriya', '大阿拉伯利比亚人民社会主义民众国', start=1986, end=2011, source=W)
elif PRECISION:
    span('P01222', note_en=LIB[0].split('. ')[0], note_zh=LIB[1].split('。')[0])

# ---- D4 Somalia ------------------------------------------------------------------------------------------------------
SOM = ('Union of the State of Somaliland (independent 26 June 1960; five days, too short for I3) and the Trust Territory of Somalia '
       '(1 July 1960). Siad Barre\'s coup (21 October 1969; Somali Democratic Republic) is a phase (v1.9). Ended with the collapse '
       'of the state when Barre fled Mogadishu (January 1991)',
       '索马里兰国（1960年6月26日独立；五日，未满I3）与索马里托管地合并（1960年7月1日）。西亚德·巴雷政变（1969年10月21日；索马里民主共和国）为阶段（v1.9）。'
       '1991年1月巴雷逃离摩加迪沙、国家崩溃而亡')
if SOMALIA == 'merge':
    fold('P01162', ['P01224'], 'coup and renaming of the same republic (v1.9)', '同一共和国之政变与更名（v1.9）')
    span('P01162', note_en=SOM[0], note_zh=SOM[1])
    d.add_name('P01162', 'official', 'Somali Republic', '索马里共和国', start=1960, end=1969, source=W)
    d.add_name('P01162', 'official', 'Somali Democratic Republic', '索马里民主共和国', start=1969, end=1991, source=W)
else:
    span('P01162', note_en='Union of the State of Somaliland (independent 26 June 1960; five days, too short for I3) and the Trust Territory '
                           'of Somalia (1 July 1960). Ends with Siad Barre\'s coup (21 October 1969), whose regime founded a communist '
                           'party-state (v1.14)',
         note_zh='索马里兰国（1960年6月26日独立；五日，未满I3）与索马里托管地合并（1960年7月1日）。1969年10月21日西亚德·巴雷政变而止，其政权建立共产党国家（v1.14）')
    span('P01224', note_en='Siad Barre\'s Supreme Revolutionary Council seized power (21 October 1969) and renamed the state; it proclaimed '
                           'scientific socialism (1970) and founded the Somali Revolutionary Socialist Party as the vanguard party (1976), '
                           'later steps of the regime that founded the polity (v1.14). Ended with the collapse of the state when Barre fled '
                           'Mogadishu (January 1991)',
         note_zh='西亚德·巴雷之最高革命委员会夺权（1969年10月21日）并改国号；宣布科学社会主义（1970年），建立索马里革命社会主义党为先锋党（1976年），'
                 '均为建立该政体之政权的后续步骤（v1.14）。1991年1月巴雷逃离摩加迪沙、国家崩溃而亡')

# ---- D5 Madagascar ---------------------------------------------------------------------------------------------------
MAD = ('Independence from France (26 June 1960). The Malagasy Republic proclaimed in October 1958 was autonomous within the French '
       'Community: nominal start, not counted (I2). Ratsiraka\'s Democratic Republic (1975), the Third Republic (1992), the crises '
       'of 2002 and 2009 and the Fourth Republic (2010) are phases of the same republic (v1.9, as Korea)',
       '脱离法国独立（1960年6月26日）。1958年10月宣布之马达加斯加共和国为法兰西共同体内之自治国：名义上之起始，不计入（I2）。拉齐拉卡之民主共和国（1975年）、'
       '第三共和国（1992年）、2002与2009年危机及第四共和国（2010年）均为同一共和国之阶段（v1.9，如韩国）')
if MADAGASCAR == 'merge':
    fold('P01164', ['P01253', 'P01332'], 'new constitutions of the same republic (v1.9)', '同一共和国之新宪法（v1.9）')
    d.set_polity('P01164', name_en='Republic of Madagascar', name_zh='马达加斯加共和国', source=W)
    span('P01164', note_en=MAD[0], note_zh=MAD[1])
    d.add_name('P01164', 'official', 'Malagasy Republic', '马尔加什共和国', start=1960, end=1975, source=W)
    d.add_name('P01164', 'official', 'Democratic Republic of Madagascar', '马达加斯加民主共和国', start=1975, end=1992, source=W)
    d.add_name('P01164', 'official', 'Republic of Madagascar', '马达加斯加共和国', start=1992, source=W)
else:
    span('P01164', note_en='Independence from France (26 June 1960). The Malagasy Republic proclaimed in October 1958 was autonomous within the '
                           'French Community: nominal start, not counted (I2). The military government of 1972–1975 is a phase. Ends with the '
                           'Democratic Republic proclaimed under the Charter of the Socialist Revolution (December 1975, v1.14)',
         note_zh='脱离法国独立（1960年6月26日）。1958年10月宣布之马达加斯加共和国为法兰西共同体内之自治国：名义上之起始，不计入（I2）。1972—1975年军政府为阶段。'
                 '1975年12月依《社会主义革命宪章》宣布民主共和国而止（v1.14）')
    span('P01253', note_en='Didier Ratsiraka\'s Democratic Republic of Madagascar, a Marxist–Leninist state under the Charter of the Socialist '
                           'Revolution approved by referendum (December 1975; v1.14). Multiparty politics allowed from 1990 (a phase). Ends '
                           'with the constitution of the Third Republic (1992, v1.14)',
         note_zh='拉齐拉卡之马达加斯加民主共和国，依公投通过之《社会主义革命宪章》为马克思列宁主义国家（1975年12月；v1.14）。1990年起允许多党（阶段）。1992年第三共和国宪法而止（v1.14）')
    span('P01332', note_en='The constitution of the Third Republic (1992) ended the Marxist–Leninist order (v1.14). The crises of 2002 and 2009 '
                           'and the Fourth Republic (2010) are phases (v1.9)',
         note_zh='第三共和国宪法（1992年）终结马克思列宁主义秩序（v1.14）。2002与2009年危机及第四共和国（2010年）均为阶段（v1.9）')

# ---- D6 Egypt --------------------------------------------------------------------------------------------------------
UAR = ('Egypt and Syria united as the United Arab Republic (22 February 1958), a unitary state under Nasser with Cairo as capital. '
       'Syria seceded (September 1961); Egypt kept the name until it became the Arab Republic of Egypt (September 1971), a renaming, '
       'not a re-founding (v1.7). Sadat, Mubarak, the revolution (2011), Morsi and the army\'s takeover (2013) are phases (v1.9)',
       '埃及与叙利亚合并为阿拉伯联合共和国（1958年2月22日），纳赛尔治下之单一制国家，都开罗。叙利亚退出（1961年9月）；埃及沿用国名至1971年9月改称阿拉伯埃及共和国，'
       '为更名而非重新立国（v1.7）。萨达特、穆巴拉克、革命（2011年）、穆尔西及军方接管（2013年）均为阶段（v1.9）')
if EGYPT == 'B':
    fold('P01156', ['P01234'], 'renaming of the same state after Syria\'s secession (v1.7)', '叙利亚退出后同一国家之更名（v1.7）')
    d.set_polity('P01156', name_en='Arab Republic of Egypt', name_zh='阿拉伯埃及共和国', source=W)
    d.add_name('P01156', 'official', 'United Arab Republic', '阿拉伯联合共和国', start=1958, end=1971, source=W)
    d.add_name('P01156', 'official', 'Arab Republic of Egypt', '阿拉伯埃及共和国', start=1971, source=W)
    span('P01156', note_en=UAR[0], note_zh=UAR[1])
elif EGYPT == 'A':
    fold('P01144', ['P01156', 'P01234'], 'one Egyptian republic 1953–: the union with Syria (1958–1961) a phase, then renamings (v1.7, v1.9)',
         '1953年起同一埃及共和国：与叙利亚之合并（1958—1961年）为阶段，其后更名（v1.7、v1.9）')
    d.set_polity('P01144', name_en='Arab Republic of Egypt', name_zh='阿拉伯埃及共和国', source=W)
    d.add_name('P01144', 'official', 'Republic of Egypt', '埃及共和国', start=1953, end=1958, source=W)
    d.add_name('P01144', 'official', 'United Arab Republic', '阿拉伯联合共和国', start=1958, end=1971, source=W)
    d.add_name('P01144', 'official', 'Arab Republic of Egypt', '阿拉伯埃及共和国', start=1971, source=W)
    span('P01144', note_en=NOTES['P01144'][0].split('. Ends')[0] + '. ' + UAR[0], note_zh=NOTES['P01144'][1].split('。1958')[0] + '。' + UAR[1])
elif PRECISION:
    span('P01156', note_en=UAR[0].split('. Syria')[0], note_zh=UAR[1].split('。叙利亚')[0])

# ---- D7 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    def cur(pid):
        r = next((r for r in d.t['retired_ids'] if r['id'] == pid), None)
        return r['replaced_by'] if r else pid
    have = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}

    def rel(a, b, t, y='', **kw):
        a, b = cur(a), cur(b)
        if a != b and (a, b, t) not in have and (b, a, t) not in have:
            d.add_relation(a, b, t, start=y, source=W, **kw); have.add((a, b, t))
    for a, b, y in (('P01086', 'P01144', 1953), ('P01143', 'P01222', 1969), ('P01222', 'P01356', 2011), ('P01148', 'P01154', 1957),
                    ('P01179', 'P01184', 1962), ('P01183', 'P01197', 1963), ('P01193', 'P01200', 1964), ('P01198', 'P01214', 1966),
                    ('P01185', 'P01213', 1966), ('P01216', 'P01333', 1992), ('P00602', 'P01244', 1974)):
        rel(a, b, 'succeeded_by', y)
    for a, b, y in (('P01144', 'P01156', 1958), ('P01184', 'P01202', 1964)):
        rel(a, b, 'merged_into', y)
    rel('P01354', 'P01149', 'split_from', 2011)
    rel('P01320', 'P01224', 'split_from', 1991)
    for a, b, y in (('P01162', 'P01224', 1969), ('P01164', 'P01253', 1975), ('P01253', 'P01332', 1992)):
        rel(a, b, 'succeeded_by', y)

d.save()
