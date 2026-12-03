"""S294 — S3-G12-B10: Egypt 1517–1882 and the Sudan to 1916 — Egypt under the Muhammad Ali dynasty (P00924), the Funj Sultanate
(P00763), the Sultanate of Darfur (P00817), the Tunjur Kingdom (P00693) and the Mahdist State (P01041); Mamluk Egypt under the Qazdağlı
beylicate (S284 C072/C074, R1 a) and the Kingdom of Taqali (C068) added; Ottoman Egypt before 1760 and after 1801, the Shaigiya, the
Musabba'at of Kordofan, the Kingdom of Fazughli and the Masalit Sultanate (C068, C083) recorded. Standards v1.59.
Every ruler row checked against English Wikipedia (the lists and articles named in the sources; read in the built-in browser through the
API, 2026-11-24) and against an independent list: WorldStatesmen "Egypt", "The Sudan" and "Traditional States of The Sudan" (built-in
browser). Funj rows before 1692, the Darfur sultans before Tayrab and the Tunjur kings have no independent dated list in the sources read:
probable at most, or disputed where the chronologies differ.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, two added polities, relations, administrations (W10:
Ottoman Egypt 1517–1760 and 1801–1805, French Egypt 1798–1801, Turco-Egyptian Sudan 1821–1882, Egyptian Darfur 1874–1882, Egyptian Crete
and Syria 1830/31–1840), crosswalk (Cliopatria v0.21, cloned 2026-11-24) and ratings (rubric v2.1). No flag recorded (§7c strict).
PROPOSED 2026-11-24 (S294). Report notes/sessions/2026-11-24-S294-G12-B10.md. Template: changes/S293_G12_B9.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Egypt's mamluk households (C072, R1 a): 'a' Mamluk Egypt under the Qazdağlı beylicate added 1760–1798 (Ali Bey's election as shaykh
     al-balad to the French invasion) | 'b' from 1748 (Ibrahim Kâhya's duumvirate) | 'c' recorded i5_v1.
  D2 Ali Bey's independence 1768–1772 (C074): 'a' a phase of the added polity | 'b' a polity of its own (1768–1772).
  D3 Hasan Pasha's expedition and Ismail Bey 1786–1791: 'a' a phase (the household kept the office) | 'b' a gap (two spans).
  D4 Darfur's start: 'a' c. 1650 (O'Fahey's chronology; Sulayman Solong c. 1660–1680) | 'b' c. 1603 kept (Stewart; Nachtigal 1596).
  D5 The Hamaj regency 1762–1821: 'a' phases of the Funj Sultanate under dual rule, the regents as effective_ruler rows | 'b' the Hamaj
     Regency a polity of its own (its own enwiki article).
  D6 Taqali (C068): 'a' added c. 1750–1884 | 'b' recorded defer.
  D7 The Masalit Sultanate (C083): 'a' recorded defer, re-tested with Wadai in G14 | 'b' added 1884–1921 with four sultans.
  D8 Egypt 1878–1882: 'a' a constitutional phase with the prime ministers as head_of_government rows | 'b' no rows, the phase kept.
Run from the repo root:  python changes/S294_G12_B10.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S294')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
EGY, FUN, DAR, TJR, MAH = 'P00924', 'P00763', 'P00817', 'P00693', 'P01041'
OTT, MSS, FR1, GBR, ETH, WAD, MEC = 'P00621', 'P00590', 'P00904', 'P00859', 'P00602', 'P00830', 'P01067'
TAG = ('S3-G12-B10 (S294): ', 'S3-G12-B10（S294）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
SU, WA, KH, MA, KA, PM = 'title.sultan', 'title.wali', 'title.khedive', 'title.mahdi', 'title.khalifa', 'title.prime_minister'
RG, SB, AH, MK = 'title.regent_shezheng', 'title.shaykh_al_balad', 'title.amir_al_hajj', 'title.makk'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    EG=('enwiki_egypt_g12b10', 'English Wikipedia, "Ottoman Egypt", "History of Egypt under the Muhammad Ali dynasty", "List of monarchs of '
        'the Muhammad Ali dynasty", "Khedivate of Egypt", "List of prime ministers of Egypt", "Ali Bey al-Kabir", "Flag of Egypt" (read '
        'through the API in the built-in browser, S294)', 'https://en.wikipedia.org/wiki/List_of_monarchs_of_the_Muhammad_Ali_dynasty',
        'Muhammad Ali wali 17 May 1805–20 July 1848; Ibrahim regent from 15 April 1848, wali 20 July–10 November 1848; Abbas I 10 November 1848–'
        '13 July 1854; Sa\'id to 17 January 1863; Isma\'il 19 January 1863, khedive 8 June 1867, deposed 26 June 1879; Tawfiq 26 June 1879–'
        '7 January 1892. "Absolute monarchs until constitutional rule was established in August 1878": Nubar 28 August 1878, Tawfiq 10 March '
        '1879, Sherif 7 April 1879, Riaz 21 September 1879, Sherif 14 September 1881, al-Barudi 4 February 1882, Raghib 18 June 1882, Urabi in '
        'rebellion 1 July–13 September 1882. The Qazdağlı beys: Ibrahim Kâhya and Ridwan from 1748; Ali Bey shaykh al-balad 1760–March 1766 '
        'and October 1767–28 April 1772, the pasha expelled (1768), coins in his own name (1769); Abu al-Dhahab to 1775; Ismail Bey, then '
        'Ibrahim and Murad to 1786; Hasan Pasha\'s expedition (1786), Ismail Bey to the plague of 1791; Ibrahim and Murad to 1798.'),
    WE=('worldstatesmen_egypt', 'WorldStatesmen, "Egypt" (B. Cahoon; read in the built-in browser, S294)', 'https://www.worldstatesmen.org/Egypt.html',
        'Independent list: Mameluke beys (de facto rulers): Ali Bey 1768–13 April 1773, Abu ad-Dhahab 13 April 1773–10 June 1775, a triumvirate '
        '26 June 1775–August 1777, Ismail Bey August 1777–February 1778, Murad Bey with Ismail Bey February 1778–1786, Ismail Bey with Ali Bey '
        'Defterdar and Hasan Bey 1786–1790, Murad and Ibrahim 1790–25 July 1798; Ottoman walis 1801–1805 (Bardisi acting January–March 1804); '
        'walis from 9 July 1805: Muhammad Ali to 1 September 1848, Ibrahim 1 September–10 November 1848 (regent from 15 April), Muhammad Ali '
        'again to 2 August 1849, Abbas Hilmi 2 August 1849–13 July 1854, Said to 18 January 1863, Ismail (khedive 8 June 1867) to 26 June 1879, '
        'Tawfiq to 7 January 1892; prime ministers from 28 August 1878 with the same dates as enwiki.'),
    HA=('qazdagli_independent', 'Independent extracts on the Qazdağlı beylicate: J. Hathaway, The Politics of Households in Ottoman Egypt: '
        'the Rise of the Qazdağlis (Cambridge 1997), chapter 5 "The ascendancy of Ibrahim Kâhya al-Qazdağli and the emergence of the Qazdağli '
        'beylicate" (contents and summary, cambridge.org); Georgian National Encyclopaedia, "Ibrahim Qatkhuda al-Kazdagli" (de facto ruler '
        '1748–1754) (search extracts, S294)', 'https://www.cambridge.org/core/books/politics-of-households-in-ottoman-egypt/',
        'Secondary confirmation of the household beylicate from Ibrahim Kâhya (1748) and of the duumvirate with Ridwan to 1754.'),
    SD=('enwiki_sudan_g12b10', 'English Wikipedia, "Funj Sultanate", "Hamaj Regency", "Sultanate of Darfur", "List of sultans of Darfur", '
        '"Keira dynasty", "Sulayman Solong", "Tunjur kingdom", "Mahdist State", "Taqali", "Shaigiya tribe", "Fazogli", "Kingdom of Fazughli", '
        '"Masalit people" (read through the API in the built-in browser, S294)', 'https://en.wikipedia.org/wiki/Funj_Sultanate',
        'Funj sultans with Hijri-based dates (Amara Dunqas 1503–1533/34 … Badi VII 1805–1821, Awkal 1787–1788); Hamaj regents 1762–1821 '
        '(Abu Likaylik, Badi wad Rajab, Rajab, Nasir, Idris and Adlan, Muhammad wad Rajab, Muhammad wad Adlan; Hasan wad Rajab in 1821); Sennar\'s '
        'submission 14 June 1821. Darfur: Stewart\'s list (Sulayman 1603–1637 … Ibrahim 1873–24 October 1874; Ali Dinar September 1898–6 November '
        '1916); O\'Fahey: Sulayman c. 1660–1680, Bukr\'s death c. 1720, Umar Lel c. 1730–1739, Tayrab to 1785/86. Tunjur: 15th century to the '
        '1650s, rule in Wadai ended c. 1635. Mahdist State: El Obeid January 1883, Khartoum 26 January 1885, the Mahdi\'s death June 1885, '
        'Omdurman 2 September 1898, Umm Diwaykarat 24 November 1899. Taqali: c. 1750–1884 (Muhammad wad Jayli, Umar I to 1783 … Adam c. 1860–'
        '1884). Fazughli c. 1500–1685. The Shaigiya independent c. 1690–1820 under two meks.'),
    WS=('worldstatesmen_sudan', 'WorldStatesmen, "The Sudan" and "Traditional States of The Sudan" (B. Cahoon; read in the built-in browser, '
        'S294)', 'https://www.worldstatesmen.org/Sudan_states.html',
        'Independent list: Funj sultans from Badi III (6 June 1692–13 April 1716), Unsa III 13 April 1716–8 July 1720, Nul to 8 July 1724, Badi IV '
        'to 25 March 1762, Nasir 1762–1769, Isma\'il 1768–1776, Adlan II 1776–1789, Awkal 1787–1788, Tabl 1788–1789, Badi V 1789–1790, Hassan '
        'Rabihi 1790–1791, Nuwwar 1791–1792, Badi VI 1792–1798, Ranfi 1798–1805, Agban 1804–1805, Badi VII 1805–14 June 1821, with the Hamaj '
        'regents; Darfur sultans c. 1611–1916 (Sulayman c. 1688–1701 … Muhammad Tayrab c. 1762–1785, Abd ar-Rahman 1785–1799, al-Fadl 1799–1838, '
        'al-Husayn 1838–April 1873, Ibrahim 21 April 1873–24 October 1874, Ali Dinar 21 March 1899–22 May 1916); Mahdi 29 June 1881–22 June 1885, '
        'Khalifa to 2 September 1898 (in rebellion to 25 November 1899); Taqali kings (Umar to 1783, Ismail 1783–1800, Abu Bakr 1800–1820, Umar '
        '1820–1835, Ahmad 1835–1840, al-Maryud 1840–1843, Nasir 1843–1864, Adam Umm Dabbalu 1864–14 July 1884); Dar Masalit sultans 1884–1921; '
        'the Musabba\'at of Kordofan (Isawi c. 1734–1751, Hashim c. 1775–1782).'),
    OF=('darfur_chronology_independent', 'Independent extracts on the Keira chronology: R. S. O\'Fahey and J. L. Spaulding, Kingdoms of the Sudan '
        '(Routledge; taylorfrancis.com chapter extract: Sulayman "probably ruled about the middle of the seventeenth century"); Encyclopaedia '
        'Universalis "Darfour" (Tayrab c. 1752–1785); Journal of Conflict Studies 26:2 (2006) (Tayrab 1752–87); EBSCO Research Starters '
        '"Darfur Sultanate" (Sulayman 1596–1637 in the older count); L. Kapteijns, Mahdist Faith and Sudanic Tradition: the History of the '
        'Masalit Sultanate 1870–1930 (KPI 1985), bibliographic record (search extracts, S294)', 'https://www.universalis.fr/encyclopedie/darfour/',
        'Secondary confirmation that the Darfur sultans before Tayrab are dated only by generation counts and that the older dates (1596/1603) '
        'and O\'Fahey\'s (c. 1650–1660) differ by about half a century.'),
    PO=('nile_population_note_g12b10', 'Population literature for Egypt and the Sudan: English Wikipedia "Khedivate of Egypt" (census 1882: '
        '6,805,000), "Mahdist State" (pre-Mahdist 7 million, post-Mahdist 2–3 million), "Ottoman Egypt" (S294)', 'https://en.wikipedia.org/wiki/Khedivate_of_Egypt',
        'Egypt had about 4 million people around 1800 (the French estimate was lower), 4.5 million at the census of 1846 and 6.8 million at that '
        'of 1882; the Sudanese figures are modern guesses with a wide range. Basis for the statement that the earlier populations are rough '
        'estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCE = ';'.join((W, EG, WE))
SRCM = ';'.join((W, EG, WE, HA))
SRCF = ';'.join((W, SD, WS))
SRCD = ';'.join((W, SD, WS, OF))
SRCT = ';'.join((W, SD))
POPS = ';'.join((W, PO))

# ------------------------------------------------------------------ vocabulary
for pid_, f_ in [
        ('place.turra', dict(en='Turra', zh='图拉', note_en='Royal site in the northern Jebel Marra with the palaces and tombs of the early Keira sultans',
                             note_zh='杰贝勒迈拉山北部之王室遗址，有早期凯拉苏丹之宫殿与陵墓', modern_en='Turra', modern_zh='图拉', country='SDN')),
        ('place.el_obeid', dict(en='El Obeid', zh='欧拜伊德', note_en='Chief town of Kordofan; the Mahdi\'s first capital (1883–1885)',
                                note_zh='科尔多凡之首邑；马赫迪之首个都城（1883—1885年）', modern_en='El Obeid', modern_zh='欧拜伊德', country='SDN')),
        ('place.taqali', dict(en='Taqali', zh='塔卡利', note_en='The royal seat of the makks on the Taqali massif in the north-eastern Nuba Mountains',
                              note_zh='努巴山区东北塔卡利山块上诸马克之王座', modern_en='Taqali massif', modern_zh='塔卡利山块', country='SDN'))]:
    d.add_term('places', id=pid_, source=W, **f_)
d.add_term('languages', id='lang.fur', en='Fur', zh='富尔语', note_en='Nilo-Saharan language of the Fur of Jebel Marra, the language of the Keira court',
           note_zh='杰贝勒迈拉山富尔人之尼罗—撒哈拉语言，凯拉宫廷之语言', level='language', iso639_3='fvr', glottocode='furr1244', source=W)
d.add_term('languages', id='lang.tegali', en='Tegali', zh='塔加利语', note_en='Kordofanian (Rashad) language of the Taqali massif',
           note_zh='塔卡利山块之科尔多凡（拉沙德）语言', level='language', source=W)
d.add_term('ethnic_groups', id='eth.hamaj', en='Hamaj', zh='哈马吉', note_en='The pre-Funj peoples of the southern Gezira and the Blue Nile borderlands; the house of the regents of Sennar 1762–1821',
           note_zh='杰济拉南部与青尼罗河边地之丰吉以前诸族；1762—1821年森纳尔摄政家族所属', level='people', source=W)
d.add_term('ethnic_groups', id='eth.nuba', en='Nuba', zh='努巴', note_en='The peoples of the Nuba Mountains of southern Kordofan',
           note_zh='南科尔多凡努巴山区诸族', level='people', source=W)
d.add_term('titles', id=SB, en='Shaykh al-balad', zh='谢赫·巴拉德', gender='m',
           note_en='"Chief of the country": the senior mamluk bey of 18th-century Egypt, the head of the beylicate beside the Ottoman pasha',
           note_zh='“国之首领”：18世纪埃及首席马穆鲁克贝伊，与奥斯曼帕夏并立之贝伊政权首脑', source=W)
d.add_term('titles', id=AH, en='Amir al-hajj', zh='朝觐长官', gender='m',
           note_en='Commander of the Egyptian pilgrim caravan, the second office of the 18th-century beylicate',
           note_zh='埃及朝觐商队之统领，18世纪贝伊政权之第二要职', source=W)
d.add_term('titles', id=MK, en='Makk', zh='马克', gender='m', note_en='King (makk, mek) of a Sudanese kingdom such as Taqali or of a Funj vassal lordship',
           note_zh='苏丹诸王国（如塔卡利）或丰吉附庸领地之王（马克、梅克）', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
WHOLE_SPAN = ('the whole of the second span', '第二时段之全部')

# ------------------------------------------------------------------ 1. labels, spans, fields (legacy polities)
EXP = {EGY: [('1805', '1882')], FUN: [('1504', '1821')], DAR: [('1603', '1874'), ('1898', '1916')], TJR: [('1400', '1650')], MAH: [('1883', '1899')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(EGY, source=SRCE, enwiki='History of Egypt under the Muhammad Ali dynasty', wikidata='Q3057606')
d.set_span(EGY, 1, start_precision='', end_precision='', certainty=C, source=SRCE,
           note_en=TAG[0] + 'Egypt under Muhammad Ali and his house. Muhammad Ali, commander of the Albanian corps, was chosen governor by the '
           'ulama and notables of Cairo and confirmed as wali by the sultan (1805); he destroyed the mamluk beys (1811), built a conscript army, a '
           'fleet and state monopolies, conquered the Sudan (1820–1824), fought for the sultan in Arabia and Greece and twice against him in Syria '
           '(1831–1833, 1839–1841). The firman of 1841 made the governorship hereditary in his house; Isma\'il received the title of khedive (1867). '
           'Egypt paid tribute and its governors were invested by firman (nominal Ottoman suzerainty, I1), but the house made its own wars, '
           'treaties, loans and laws. Ends with the British victory at Tel el-Kebir and the occupation of Cairo (13–14 September 1882), after '
           'which the khedives governed under the British agent (I2 T2; X1181). Nominal end: 1914 (the khedives reigned under the occupation until '
           'the British protectorate deposed Abbas II on 19 December 1914). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '穆罕默德·阿里及其家族治下之埃及。阿尔巴尼亚军团统领穆罕默德·阿里为开罗乌莱玛与显贵推为总督，经苏丹确认为瓦利（1805年）；其消灭马穆鲁克'
           '诸贝伊（1811年），建征兵制军队、舰队与国家专卖，征服苏丹（1820—1824年），为苏丹战于阿拉伯与希腊，又两度与苏丹战于叙利亚（1831—1833、1839—1841年）。'
           '1841年敕令使总督职于其家族世袭；伊斯梅尔受赫迪夫之衔（1867年）。埃及纳贡，其总督经敕令册封（名义奥斯曼宗主权，I1），然该家族自行作战、订约、举债'
           '与立法。以英军于泰勒凯比尔取胜并占领开罗（1882年9月13—14日）终，此后诸赫迪夫于英国代表之下理政（I2 T2；X1181）。名义终止：1914年（诸赫迪夫于占领'
           '下在位，至1914年12月19日英国保护国废黜阿拔斯二世）。证据等级A（I4 v1.24）。')

d.set_polity(FUN, source=SRCF, enwiki='Funj Sultanate', wikidata='Q1475713', present_day_codes='SDN;SSD;ERI;ETH')
d.set_span(FUN, 1, start_precision=CI, end_precision='', certainty=C, source=SRCF,
           note_en=TAG[0] + 'The Funj Sultanate of Sennar (the Blue Sultanate). Amara Dunqas founded Sennar on the Blue Nile (1504, the traditional '
           'date; 1503 in the list), with the Abdallab shaykhs of Qarri as his vicegerents in the north (X1175). At its height under Badi II and '
           'Badi III it reached from the Third Cataract to Fazughli, the Red Sea hills and Kordofan. Badi IV was deposed by the Hamaj general '
           'Muhammad Abu Likaylik (1762), whose family then ruled as regents through Funj sultans of the same house (S294 D5 a: dual rule, a '
           'phase, not a new polity; the Hamaj Regency has an enwiki article of its own). Ends with Badi VII\'s submission to Ismail Pasha at '
           'Sennar (14 June 1821). Evidence tier A (I4 v1.24): Reubeni (1523) and Poncet (1699) before the midpoint.',
           note_zh=TAG[1] + '森纳尔之丰吉苏丹国（蓝色苏丹国）。阿马拉·敦卡斯于青尼罗河畔建森纳尔（1504年，传统年代；名单作1503年），以加里之阿卜杜拉卜谢赫为北方副王'
           '（X1175）。巴迪二世与巴迪三世时极盛，自第三瀑布至法祖格利、红海山地与科尔多凡。巴迪四世为哈马吉将领穆罕默德·阿布·利凯利克所废（1762年），其家族此后'
           '以同一王室之丰吉苏丹为号摄政（S294 D5 a：二元统治，为阶段而非新政权；哈马吉摄政于英文维基另有条目）。以巴迪七世于森纳尔向伊斯梅尔帕夏投降（1821年6月'
           '14日）终。证据等级A（I4 v1.24）：鲁本尼（1523年）与蓬塞（1699年）在中点之前。')

d.set_polity(DAR, source=SRCD, enwiki='Sultanate of Darfur', wikidata='Q1474791', founder_en='Sulayman Solong', founder_zh='苏莱曼·索隆')
d.set_span(DAR, 1, start=1650, start_precision=CI, end_precision='', certainty=DI, source=SRCD, drop_phases=True,
           note_en=TAG[0] + 'The Keira sultanate of the Fur. Tradition names Daali as the founder of the Keira state and Sulayman Solong as its second '
           'founder and first Muslim sultan, who expanded it over the Masalit, Zaghawa and Tunjur; O\'Fahey dates Sulayman to c. 1660–1680 by '
           'generations ("about the middle of the seventeenth century"), while Nachtigal and Stewart have 1596 or 1603–1637 (S294 D4 a: from c. 1650, '
           'when the Keira replaced the Tunjur in Darfur; disputed). Tayrab conquered Kordofan (1785/86) and Abd al-Rahman founded El Fasher '
           '(1791/92); Kordofan was lost to Egypt (1821). Ends when al-Zubayr Rahma Mansur defeated and killed Sultan Ibrahim at Manawashi '
           '(24 October 1874) and Darfur became an Egyptian province. Evidence tier A (I4 v1.24): Browne (1793–1796) and al-Tunisi (1803–1811) '
           'before the midpoint.',
           note_zh=TAG[1] + '富尔人之凯拉苏丹国。传统以达利为凯拉国之创建者，以苏莱曼·索隆为其第二创建者与首位穆斯林苏丹，扩其疆于马萨利特、扎加瓦与通朱尔；奥法希'
           '按世代推其在位约1660—1680年（“约十七世纪中叶”），纳赫蒂加尔与斯图尔特则作1596或1603—1637年（S294 D4 a：自约1650年凯拉取代通朱尔统治达尔富尔起；'
           '有争议）。泰拉卜征服科尔多凡（1785/86年），阿卜杜勒-拉赫曼建法希尔（1791/92年）；科尔多凡失于埃及（1821年）。以祖拜尔·拉赫马·曼苏尔于马纳瓦希败杀'
           '苏丹易卜拉欣（1874年10月24日）、达尔富尔成为埃及之省终。证据等级A（I4 v1.24）：布朗（1793—1796年）与突尼西（1803—1811年）在中点之前。')
d.set_span(DAR, 2, start_precision='', end_precision='', certainty=C, source=SRCD,
           note_en='After a gap (1874–1898: Egyptian, then Mahdist rule), Ali Dinar, a grandson of Muhammad al-Fadl, left Omdurman after the battle '
           '(September 1898) and restored the sultanate at El Fasher: the same house and title within 25 years (§3.3). He paid tribute to the '
           'Anglo-Egyptian Sudan from 1899 but kept his own army and administration, conquered the Masalit (1903–1908) and declared for the Ottoman '
           'Empire (1915). Ends with the Anglo-Egyptian occupation of El Fasher (23 May 1916); Ali Dinar was killed on 6 November 1916.',
           note_zh='经中断（1874—1898年：埃及继而马赫迪统治）后，穆罕默德·法德勒之孙阿里·迪纳尔于恩图曼之战后（1898年9月）离开恩图曼，于法希尔复建苏丹国：同一家族与'
           '称号于25年内复归（§3.3）。其自1899年起向英埃苏丹纳贡，然保有己之军队与行政，征服马萨利特（1903—1908年），并宣布归附奥斯曼帝国（1915年）。以英埃军'
           '占领法希尔（1916年5月23日）终；阿里·迪纳尔于1916年11月6日被杀。')

d.set_polity(TJR, source=SRCT, enwiki='Tunjur kingdom', wikidata='Q21849682', evidence_tier='B', present_day_codes='SDN;TCD',
             founder_en='Ahmad al-Ma\'qur', founder_zh='艾哈迈德·马古尔')
d.set_span(TJR, 1, start_precision='century', end_precision=CI, certainty=PR, source=SRCT,
           note_en=TAG[0] + 'The Tunjur kingdom of northern Darfur, with its early capital at Uri and later seats at Ain Farah, which replaced the '
           'Daju (X1193) in the 15th century and by the early 16th century ruled Wadai as well. The Maba revolt under Abd al-Karim ended its rule '
           'in Wadai (c. 1635, the start of P00830); the Keira of the Fur superseded it in Darfur about the 1650s. Its kings are known only from '
           'tradition (Ahmad al-Ma\'qur the founder, Shau Dorshid the last), with no dated reign. Evidence tier B (I4 v1.24, the foreign-records '
           'note; S294): no record of its own; Uri\'s stone mosque and the palaces are archaeological, and the first dated outside records are of '
           'the Keira period.',
           note_zh=TAG[1] + '北达尔富尔之通朱尔王国，早期都于乌里，后驻艾因法拉，于15世纪取代达朱（X1193），至16世纪初兼统瓦代。阿卜杜勒·卡里姆领导之马巴人起事终其'
           '于瓦代之统治（约1635年，即P00830之始）；约1650年代富尔人之凯拉于达尔富尔取而代之。其诸王仅见于传统（创建者艾哈迈德·马古尔、末王绍·多尔希德），无纪年。'
           '证据等级B（I4 v1.24，外国记载注；S294）：无自身记载；乌里之石砌清真寺与诸宫殿为考古遗存，最早有纪年之外部记载属凯拉时期。')

d.set_polity(MAH, source=SRCF, enwiki='Mahdist State', wikidata='Q3125368', present_day_codes='SDN;SSD')
d.set_span(MAH, 1, start_precision='', end_precision='', certainty=C, source=SRCF,
           note_en=TAG[0] + 'The Mahdist State (the Mahdiyya). Muhammad Ahmad declared himself the Mahdi on Aba Island (June 1881) and led a jihad '
           'against the Turco-Egyptian government from the Nuba Mountains; the polity is counted from the capture of El Obeid, his first capital '
           '(January 1883; the I3 case note of S32). After Shaykan (1883) and the fall of Khartoum (26 January 1885) he ruled the Sudan; the '
           'Khalifa Abdallahi built the state at Omdurman. Ends with the Khalifa\'s death at Umm Diwaykarat (24 November 1899), after the '
           'Anglo-Egyptian victory at Omdurman (2 September 1898); Mahdist holdouts in Darfur to 1909 held no state. Nominal start: 1881 (the '
           'Mahdi\'s proclamation on Aba Island). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '马赫迪国。穆罕默德·艾哈迈德于阿巴岛自称马赫迪（1881年6月），自努巴山区领导对土埃政府之圣战；政权自攻取其首个都城欧拜伊德起算（1883年'
           '1月；S32之I3案例注）。经希坎之战（1883年）与喀土穆陷落（1885年1月26日）后其统治苏丹；哈里发阿卜杜拉希于恩图曼建国。以英埃军于恩图曼取胜（1898年9月2日）'
           '后哈里发于乌姆迪瓦伊卡拉特战死（1899年11月24日）终；达尔富尔之马赫迪残部（至1909年）不成国家。名义起始：1881年（马赫迪于阿巴岛之宣告）。'
           '证据等级A（I4 v1.24）。')

# ------------------------------------------------------------------ 1b. added polities (D1, D6 a)
MAM = d.add_polity(
    fields=dict(name_en='Mamluk Egypt', name_zh='马穆鲁克埃及', qualifier_en='Qazdağlı beylicate', qualifier_zh='卡兹达勒贝伊政权',
                region_id='reg.north_africa', present_day_codes='EGY', founder_en='Ali Bey al-Kabir', founder_zh='阿里贝伊·卡比尔',
                evidence_tier='A', enwiki='Ottoman Egypt', wikidata='Q491507'),
    spans=[dict(start=1760, end=1798, start_precision='', end_precision='', certainty=PR, source=SRCM,
                note_en=TAG[0] + 'Egypt under the beylicate of the Qazdağlı mamluk household (S284 R1 a; S294 D1 a). From the 1740s the office of '
                'shaykh al-balad, held by the senior mamluk bey beside the Porte\'s pasha, passed within the Qazdağlı household (Ibrahim Kâhya and '
                'Ridwan Kâhya ruled jointly 1748–1754); the polity counts from the council of beys\' election of Ali Bey al-Kabir (1760), after which '
                'the beys of his household chose the head of the country among themselves for four decades, the pashas reduced to ceremony and '
                'repeatedly expelled. The beys kept their own mamluk armies and the revenue, and made their own wars: Ali Bey expelled the pasha and '
                'stopped the tribute (1768), coined money in his own name (1769) and conquered the Hejaz and Syria (1770–1771, a phase, S294 D2 a); '
                'Abu al-Dhahab and Murad Bey campaigned in Syria and against the Porte. Hasan Pasha\'s Ottoman expedition (1786) installed another '
                'Qazdağlı bey, Ismail, and Ibrahim and Murad returned after his death (1791) (a phase, S294 D3 a). Ends with the French invasion '
                'and the Battle of the Pyramids (21 July 1798); French Egypt and the Ottoman restoration of 1801–1805 are recorded (X1178, and a '
                'record of this batch). Evidence tier A (I4 v1.24): al-Jabarti and the European consuls.',
                note_zh=TAG[1] + '卡兹达勒马穆鲁克家族贝伊政权治下之埃及（S284 R1 a；S294 D1 a）。1740年代起，由首席马穆鲁克贝伊与奥斯曼帕夏并立所任之“谢赫·巴拉德”'
                '一职于卡兹达勒家族内传递（易卜拉欣·卡赫亚与里德万·卡赫亚1748—1754年共治）；政权自贝伊议会推选阿里贝伊·卡比尔（1760年）起算，此后四十年间其家族诸贝伊'
                '自相推选国之首领，帕夏沦为礼仪性职位并屡遭驱逐。诸贝伊保有己之马穆鲁克军队与财赋，自行作战：阿里贝伊逐帕夏、停贡（1768年），以己名铸币（1769年），征服'
                '汉志与叙利亚（1770—1771年，为一阶段，S294 D2 a）；阿布·扎哈卜与穆拉德贝伊出征叙利亚并与奥斯曼相抗。哈桑帕夏之奥斯曼远征（1786年）扶立另一卡兹达勒贝伊'
                '伊斯梅尔，其卒（1791年）后易卜拉欣与穆拉德复归（为一阶段，S294 D3 a）。以法军入侵与金字塔之战（1798年7月21日）终；法属埃及与1801—1805年奥斯曼恢复统治'
                '另记（X1178及本批之记录）。证据等级A（I4 v1.24）：贾巴尔提与欧洲领事之记载。')],
    phases=[P(1760, 1768, 'Ali Bey\'s rise', '阿里贝伊之崛起',
              'From the election of Ali Bey as shaykh al-balad (1760): his household and the purge of rivals, his exile to Gaza (1766–1767) and return, '
              'until the expulsion of the pasha (1768).', '自阿里贝伊当选谢赫·巴拉德（1760年）起：其家族之扩张与清除对手，流亡加沙（1766—1767年）与归来，至驱逐帕夏'
              '（1768年）止。', short=('a mandatory boundary at the break with the Porte (Ph2), the end of the first years of the beylicate', '与奥斯曼决裂之强制分界（Ph2），贝伊政权初年之终')),
            P(1768, 1772, 'Ali Bey\'s independence', '阿里贝伊之独立',
              'From the expulsion of the pasha (1768): the tribute stopped, coins and the Friday prayer in Ali Bey\'s name (1769), the conquest of the '
              'Hejaz (1770) and of Syria with Zahir al-Umar (1771), until Abu al-Dhahab\'s revolt (1772).', '自驱逐帕夏（1768年）起：停贡，以阿里贝伊之名铸币并于'
              '聚礼中颂其名（1769年），征服汉志（1770年）并与查希尔·欧麦尔取叙利亚（1771年），至阿布·扎哈卜之叛（1772年）止。',
              short=('the years of the open break with the Porte, which historiography treats as a distinct episode (S284 C074)', '公开与奥斯曼决裂之年，史学视为独立之一段（S284 C074）')),
            P(1772, 1786, 'Abu al-Dhahab and the duumvirs', '阿布·扎哈卜与二头执政',
              'From Abu al-Dhahab\'s revolt (1772): Ali Bey\'s defeat at Salihiyya (1773), Abu al-Dhahab\'s Syrian campaign and death at Acre (1775), '
              'Ismail Bey, the joint rule of Ibrahim and Murad, until Hasan Pasha\'s expedition (1786).', '自阿布·扎哈卜之叛（1772年）起：阿里贝伊败于萨利希耶'
              '（1773年），阿布·扎哈卜征叙利亚并卒于阿卡（1775年），伊斯梅尔贝伊，易卜拉欣与穆拉德之共治，至哈桑帕夏之远征（1786年）止。'),
            P(1786, 1791, 'Hasan Pasha\'s restoration', '哈桑帕夏之恢复',
              'From Hasan Pasha\'s landing (1786): Ibrahim and Murad in Upper Egypt, Ismail Bey shaykh al-balad under the Porte\'s commander, until '
              'Ismail\'s death in the plague (1791).', '自哈桑帕夏登陆（1786年）起：易卜拉欣与穆拉德退据上埃及，伊斯梅尔贝伊于奥斯曼统帅之下任谢赫·巴拉德，至伊斯梅尔'
              '死于瘟疫（1791年）止。', short=('an Ottoman military intervention that changed the ruling faction (Ph3)', '改换执政派系之奥斯曼军事干预（Ph3）')),
            P(1791, 1798, 'Ibrahim and Murad', '易卜拉欣与穆拉德',
              'From the return of Ibrahim and Murad (1791): their joint rule as shaykh al-balad and amir al-hajj, the exactions on the European '
              'merchants, until the French invasion (1798).', '自易卜拉欣与穆拉德复归（1791年）起：二人以谢赫·巴拉德与朝觐长官共治，对欧洲商人之勒索，至法军入侵'
              '（1798年）止。', short=('a mandatory boundary at the end of the polity (the French invasion)', '政权终结之强制分界（法军入侵）'))],
    ratings={}, source=SRCM, reason_en='D1 a (S294): S284 C072 and C074 tested under R1 a')

TAQ = d.add_polity(
    fields=dict(name_en='Kingdom of Taqali', name_zh='塔卡利王国', region_id='reg.north_africa', present_day_codes='SDN',
                founder_en='Muhammad wad Jayli', founder_zh='穆罕默德·瓦德·杰伊利', evidence_tier='A', enwiki='Taqali', wikidata='Q1111926'),
    spans=[dict(start=1750, end=1884, start_precision=CI, end_precision='', certainty=PR, source=SRCF,
                note_en=TAG[0] + 'The kingdom of the makks of Taqali on the Taqali massif of the north-eastern Nuba Mountains (S284 C068; S294 D6 a). '
                'Tradition carries the line back to the 16th century, but Ewald dates the state to Muhammad wad Jayli (c. 1750), when Sennar was '
                'declining and Darfur rising; Ismail (1783–1800) extended it over the "ninety-nine hills". The makks paid tribute to Sennar until '
                '1821, beat back three Turco-Egyptian invasions and then accepted a nominal tax with their own succession and army (I5: tribute alone '
                'does not end a polity). Ends when the Mahdists captured Makk Adam (14 July 1884); the makks restored under the Anglo-Egyptian Sudan '
                '(from 1898) were native administrators (I1). Evidence tier A (I4 v1.24): Egyptian and travellers\' records from the 1820s, before '
                'the midpoint.',
                note_zh=TAG[1] + '努巴山区东北塔卡利山块上塔卡利诸马克之王国（S284 C068；S294 D6 a）。传统将世系上溯至16世纪，然伊瓦尔德将其建国定于穆罕默德·瓦德·'
                '杰伊利（约1750年），时森纳尔衰而达尔富尔兴；伊斯梅尔（1783—1800年）扩其统治于“九十九山”。诸马克至1821年向森纳尔纳贡，击退土埃军三次入侵，后接受名义'
                '税赋而保有己之继承与军队（I5：仅纳贡不终止政权）。以马赫迪军俘马克亚当（1884年7月14日）终；英埃苏丹时期（1898年起）复位之诸马克为土著行政官（I1）。'
                '证据等级A（I4 v1.24）：1820年代之埃及与旅行者记载，在中点之前。')],
    phases=[P(1750, 1821, 'The makks under Sennar\'s tribute', '向森纳尔纳贡之诸马克',
              'From Muhammad wad Jayli\'s kingdom (c. 1750): Umar I, the queen mother Ajaid\'s coup (1783), Ismail\'s conquest of the hills, until the '
              'Turco-Egyptian conquest of the Sudan (1821).', '自穆罕默德·瓦德·杰伊利之王国（约1750年）起：欧麦尔一世，王太后阿贾伊德之政变（1783年），伊斯梅尔征服'
              '诸山，至土埃征服苏丹（1821年）止。'),
            P(1821, 1884, 'Under Egyptian tribute', '向埃及纳贡',
              'From the Turco-Egyptian conquest of the Sudan (1821): three invasions repelled, the nominal tax, the succession conflicts of 1840–1880, '
              'until the Mahdist capture of Makk Adam (1884).', '自土埃征服苏丹（1821年）起：击退三次入侵，名义税赋，1840—1880年之继承纷争，至马赫迪军俘马克亚当'
              '（1884年）止。')],
    ratings={}, source=SRCF, reason_en='D6 a (S294): S284 C068 tested; a tributary kingdom with its own succession and army')
assert (MAM, TAQ) == ('P02256', 'P02257'), (MAM, TAQ)   # the administration notes name P02256
NEW = (MAM, TAQ)
OLD = (EGY, FUN, DAR, TJR, MAH)
ALL = OLD + NEW
SRC = {EGY: SRCE, FUN: SRCF, DAR: SRCD, TJR: SRCT, MAH: SRCF, MAM: SRCM, TAQ: SRCF}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[EGY] = d.rephase(EGY, [
    P(1805, 1820, 'Muhammad Ali\'s consolidation', '穆罕默德·阿里之巩固',
      'From Muhammad Ali\'s appointment as wali (1805): the British expedition defeated (1807), the massacre of the mamluks (1811), the war against '
      'the Saudis in Arabia (1811–1818), monopolies and land reform, until the conquest of the Sudan (1820).', '自穆罕默德·阿里受任瓦利（1805年）起：击败英国远征'
      '（1807年），屠杀马穆鲁克（1811年），于阿拉伯对沙特之战（1811—1818年），专卖与土地改革，至征服苏丹（1820年）止。'),
    P(1820, 1841, 'The Sudan, Greece and Syria', '苏丹、希腊与叙利亚',
      'From the conquest of the Sudan (1820): the new army, the Greek war and Navarino (1827), the conquest of Syria (1831–1833), until the firman of '
      'hereditary rule after the war of 1839–1841.', '自征服苏丹（1820年）起：新军，希腊之战与纳瓦里诺（1827年），征服叙利亚（1831—1833年），至1839—1841年战后'
      '之世袭敕令止。'),
    P(1841, 1863, 'The hereditary pashalik', '世袭帕夏辖区',
      'From the firman of 1841: Muhammad Ali\'s last years, Ibrahim, Abbas I\'s retrenchment, Sa\'id and the Suez Canal concession (1854), until the '
      'accession of Isma\'il (1863).', '自1841年敕令起：穆罕默德·阿里之晚年，易卜拉欣，阿拔斯一世之紧缩，赛义德与苏伊士运河特许（1854年），至伊斯梅尔即位'
      '（1863年）止。'),
    P(1863, 1878, 'Isma\'il and the Khedivate', '伊斯梅尔与赫迪夫国',
      'From the accession of Isma\'il (1863): the khedival title (1867), the Suez Canal (1869), expansion to Darfur and the Red Sea coast, the war '
      'with Ethiopia (1874–1876), bankruptcy and the Dual Control (1876), until the first responsible ministry (1878).', '自伊斯梅尔即位（1863年）起：赫迪夫'
      '之衔（1867年），苏伊士运河（1869年），扩张至达尔富尔与红海沿岸，与埃塞俄比亚之战（1874—1876年），破产与双重监管（1876年），至首个负责内阁（1878年）止。'),
    P(1878, 1882, 'The ministries and the Urabi revolt', '内阁与奥拉比起事',
      'From Nubar\'s ministry (1878): constitutional rule under the European ministers, Isma\'il\'s deposition (1879), the Urabi movement and the '
      'organic law (1882), until the British occupation (1882). Ahmed Urabi held Cairo against the khedive from July to September 1882.',
      '自努巴尔内阁（1878年）起：欧洲大臣下之立宪统治，伊斯梅尔被废（1879年），奥拉比运动与组织法（1882年），至英国占领（1882年）止。1882年7—9月艾哈迈德·奥拉比'
      '据开罗对抗赫迪夫。', short=('a mandatory boundary (Ph2 a: a change of government type, constitutional rule from August 1878)', '强制分界（Ph2 a：政体变更，1878年8月起立宪统治）'))],
    source=SRCE, reason='re-phased (§1a)')
PHS[FUN] = d.rephase(FUN, [
    P(1504, 1612, 'Amara Dunqas to the revolt of Ajib', '自阿马拉·敦卡斯至阿吉卜之叛',
      'From the foundation of Sennar (1504): the alliance with the Abdallab, the conquest of the north to Dongola, the Ottoman threat at the Third '
      'Cataract, until Adlan I\'s victory over the Abdallab shaykh Ajib (1611/12).', '自建森纳尔（1504年）起：与阿卜杜拉卜之结盟，北征至栋古拉，奥斯曼于第三瀑布之'
      '威胁，至阿德兰一世战胜阿卜杜拉卜谢赫阿吉卜（1611/12年）止。'),
    P(1612, 1720, 'Badi II and Badi III', '巴迪二世与巴迪三世',
      'From the defeat of Ajib (1612): Rabat I, Badi II\'s conquest of Taqali and the Shilluk borderlands, the conquest of Fazughli (1685), Badi III\'s '
      'slave army, until the deposition of Unsa III and the accession of Nul (1720).', '自阿吉卜败亡（1612年）起：拉巴特一世，巴迪二世征服塔卡利与希卢克边地，'
      '征服法祖格利（1685年），巴迪三世之奴隶军，至乌恩萨三世被废、努勒即位（1720年）止。'),
    P(1720, 1762, 'Nul and Badi IV', '努勒与巴迪四世',
      'From the accession of Nul (1720): the end of royal matrilineality, the victory over Iyasu II on the Dinder (1744), Badi IV\'s personal rule '
      'and the wars with the Musabba\'at for Kordofan, until his deposition (1762).', '自努勒即位（1720年）起：王室母系继承之终，于丁德尔河败伊雅苏二世（1744年），'
      '巴迪四世之亲政与为争科尔多凡与穆萨巴阿特之战，至其被废（1762年）止。'),
    P(1762, 1788, 'Abu Likaylik and the early regents', '阿布·利凯利克与早期摄政',
      'From the Hamaj seizure of Sennar (1762): Abu Likaylik\'s regency, the sultans Nasir and Isma\'il deposed, Adlan II\'s coup and the Battle of '
      'Taras (1785), the loss of Kordofan to Darfur, until the Hamaj restoration (1788).', '自哈马吉夺取森纳尔（1762年）起：阿布·利凯利克之摄政，苏丹纳西尔与伊斯梅尔'
      '被废，阿德兰二世之政变与塔拉斯之战（1785年），科尔多凡失于达尔富尔，至哈马吉复辟（1788年）止。'),
    P(1788, 1821, 'Civil wars and the Turco-Egyptian conquest', '内战与土埃征服',
      'From the Hamaj restoration (1788): short reigns, war among Abu Likaylik\'s sons, Taka and Dongola lost, Muhammad wad Adlan\'s regency (1808), '
      'until Badi VII\'s submission to Ismail Pasha (1821).', '自哈马吉复辟（1788年）起：短暂之在位，阿布·利凯利克诸子之战，失塔卡与栋古拉，穆罕默德·瓦德·阿德兰'
      '之摄政（1808年），至巴迪七世向伊斯梅尔帕夏投降（1821年）止。')],
    source=SRCF, reason='re-phased (§1a)')
PHS[DAR] = d.rephase(DAR, [
    P(1650, 1720, 'Sulayman Solong and his sons', '苏莱曼·索隆及其子孙',
      'From the Keira sultanate of Sulayman Solong (c. 1650): Islam made the state cult, expansion over the Masalit, Zaghawa and Tunjur, Musa and Ahmad '
      'Bukr, the Wadai invasions repelled, until Bukr\'s death (c. 1720).', '自苏莱曼·索隆之凯拉苏丹国（约1650年）起：立伊斯兰教为国教，扩张至马萨利特、扎加瓦与通朱尔，'
      '穆萨与艾哈迈德·布克尔，击退瓦代之入侵，至布克尔卒（约1720年）止。'),
    P(1720, 1752, 'The sons of Bukr and the Wadai war', '布克尔诸子与瓦代之战',
      'From the death of Ahmad Bukr (c. 1720): Muhammad Dawra, Umar Lel\'s capture by Wadai (c. 1739), Abu\'l-Qasim\'s slave army, until the accession of '
      'Muhammad Tayrab (1752).', '自艾哈迈德·布克尔卒（约1720年）起：穆罕默德·道拉，欧麦尔·莱勒为瓦代所俘（约1739年），阿布·卡西姆之奴隶军，至穆罕默德·泰拉卜即位'
      '（1752年）止。'),
    P(1752, 1801, 'Tayrab and the conquest of Kordofan', '泰拉卜与征服科尔多凡',
      'From the accession of Muhammad Tayrab (1752): peace with Wadai, the conquest of Kordofan (1785/86), Abd al-Rahman and the foundation of El Fasher '
      '(1791/92), until the accession of Muhammad al-Fadl (1801).', '自穆罕默德·泰拉卜即位（1752年）起：与瓦代议和，征服科尔多凡（1785/86年），阿卜杜勒-拉赫曼与建'
      '法希尔（1791/92年），至穆罕默德·法德勒即位（1801年）止。'),
    P(1801, 1821, 'Muhammad al-Fadl and Kurra', '穆罕默德·法德勒与库拉',
      'From the accession of Muhammad al-Fadl (1801): the regency of the eunuch Muhammad Kurra and his fall, the sultan\'s personal rule, until the '
      'loss of Kordofan to Egypt (1821).', '自穆罕默德·法德勒即位（1801年）起：宦官穆罕默德·库拉之摄政及其倒台，苏丹之亲政，至科尔多凡失于埃及（1821年）止。'),
    P(1821, 1874, 'Muhammad al-Husayn and the Egyptian conquest', '穆罕默德·侯赛因与埃及征服',
      'From the loss of Kordofan (1821): Muhammad al-Husayn\'s long reign, the slave-trading frontier of al-Zubayr in the Bahr al-Ghazal, until the '
      'Battle of Manawashi (1874).', '自失科尔多凡（1821年）起：穆罕默德·侯赛因之长期在位，祖拜尔于加扎勒河之奴隶贸易边疆，至马纳瓦希之战（1874年）止。'),
    P(1898, 1916, 'Ali Dinar', '阿里·迪纳尔',
      'From Ali Dinar\'s return to El Fasher (1898): tribute to the Anglo-Egyptian Sudan, the Masalit war (1903–1908), the declaration for the Ottomans '
      '(1915), until the Anglo-Egyptian occupation (1916).', '自阿里·迪纳尔返回法希尔（1898年）起：向英埃苏丹纳贡，马萨利特之战（1903—1908年），宣布归附奥斯曼'
      '（1915年），至英埃军占领（1916年）止。')],
    source=SRCD, reason='re-phased (§1a)')
PHS[TJR] = d.rephase(TJR, [
    P(1400, 1635, 'The Tunjur kings', '通朱尔诸王',
      'From the Tunjur kingdom at Uri (15th century): the Daju displaced, the rule over Wadai, the trade with Egypt, until the Maba revolt in Wadai '
      '(c. 1635).', '自乌里之通朱尔王国（15世纪）起：取代达朱，统治瓦代，与埃及贸易，至瓦代之马巴人起事（约1635年）止。',
      long_=('the kings are undated and no turning point is datable before the loss of Wadai', '诸王无纪年，失瓦代之前无可断代之转折点')),
    P(1635, 1650, 'The last years in Darfur', '于达尔富尔之末年',
      'From the loss of Wadai (c. 1635): the Tunjur kingdom confined to northern Darfur, until the Keira took the kingship (c. 1650).',
      '自失瓦代（约1635年）起：通朱尔王国退守北达尔富尔，至凯拉夺取王位（约1650年）止。')],
    source=SRCT, reason='re-phased (§1a)')
PHS[MAH] = d.rephase(MAH, [
    P(1883, 1885, 'The Mahdi', '马赫迪',
      'From the capture of El Obeid (1883): Hicks\'s army destroyed at Shaykan (1883), the siege and fall of Khartoum (1884–1885), until the Mahdi\'s death '
      '(June 1885).', '自攻取欧拜伊德（1883年）起：希克斯之军于希坎被歼（1883年），喀土穆之围与陷落（1884—1885年），至马赫迪卒（1885年6月）止。',
      short=('a mandatory boundary at the founder\'s death (the succession of the Khalifa)', '开国者卒之强制分界（哈里发继位）')),
    P(1885, 1898, 'The Khalifa at Omdurman', '恩图曼之哈里发',
      'From the Khalifa Abdallahi\'s succession (1885): the state at Omdurman, the war with Ethiopia and Gallabat (1889), the defeat at Toski (1889), the '
      'famine of 1888–1892, until the Battle of Omdurman (1898).', '自哈里发阿卜杜拉希继位（1885年）起：恩图曼之国家，与埃塞俄比亚之战与加拉巴特（1889年），'
      '托斯基之败（1889年），1888—1892年之饥荒，至恩图曼之战（1898年）止。'),
    P(1898, 1899, 'The Khalifa in Kordofan', '退据科尔多凡之哈里发',
      'From the Battle of Omdurman (1898): the Khalifa\'s retreat into Kordofan, until his death at Umm Diwaykarat (1899).',
      '自恩图曼之战（1898年）起：哈里发退往科尔多凡，至其战死于乌姆迪瓦伊卡拉特（1899年）止。',
      short=('the last year after the loss of the capital (Ph3)', '失都城后之末年（Ph3）'))],
    source=SRCF, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=SU, alt=None, role='monarch', sp='', ep='', src=None):
    """rid None = add; e None = floruit row (end unknown). name/zh None = keep the legacy name. lst, ind, x: (en, zh) pairs."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = sp, ep, str(e)
    s_ = '' if s == 'u' else str(s)
    if s == 'u':
        sp_ = 'unknown'
    f = dict(start=s_, end=e_, start_precision=sp_, end_precision=ep_, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh)
    if alt is not None:
        f.update(alt_name_en=alt[0], alt_name_zh=alt[1])
    if rid:
        r_ = RUL[rid]
        assert r_['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        f.setdefault('alt_name_en', ''); f.setdefault('alt_name_zh', '')
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [  # phrases in the list dates, translated before the dates (longest first)
    ('(after Hassan Rabihi 1790–1791, found in no other list)', '（其前有哈桑·拉比希1790—1791年，不见于他单）'), ('(co-regent, then sole)', '（共同摄政，继而独任）'),
    ('(co-regent)', '（共同摄政）'), ('(the narrative: from ', '（叙述：自'), (' (the narrative)', '（叙述）'), ('(the narrative)', '（叙述）'), ('(killed at Taras, ', '（战死于塔拉斯，'),
    ('regent ', '摄政'), (', died ', '，卒于'), (', in rebellion to ', '，叛乱至'), ('Tabl ', '塔布勒'), ('Nuwwar ', '努瓦尔'),
    ('shaykh al-balad ', '谢赫·巴拉德'), ('; styled sultan from ', '；自称苏丹自'), ('(adopts the style sultan from ', '（自称苏丹自'),
    ('a triumvirate ', '三头执政'), (', Ismail Bey ', '，伊斯梅尔贝伊'), ('Murad with Ismail Bey ', '穆拉德与伊斯梅尔贝伊'),
    (', with Ali Bey Defterdar and Hasan Bey', '，与阿里贝伊·德夫特尔达尔及哈桑贝伊'), (' (Ewald\'s first ruler)', '（伊瓦尔德所定首位统治者）'),
    ('to 1783 (overthrown by the queen mother Ajaid and Ismail)', '至1783年（为王太后阿贾伊德与伊斯梅尔所推翻）'), ('Umar Abu Zintar walad al-Jayli ', '欧麦尔·阿布·津塔尔·瓦德·杰伊利'),
    ('Abu Bakr walad Isma\'il ', '阿布·巴克尔·瓦德·伊斯梅尔'), ('al-Maryud walad Isma\'il ', '马尔尤德·瓦德·伊斯梅尔'), ('Nasir walad Abi Bakr ', '纳西尔·瓦德·阿比·巴克尔'),
    ('Adam I ', '亚当一世'), ('Mahdi ', '马赫迪'), ('Khalifa ', '哈里发')]
def zhd(t):
    """English list dates to Chinese: '17 June 1710' -> '1710年6月17日', 'July 1695' -> '1695年7月'."""
    for a, b in PHR:
        t = t.replace(a, b)
    M_ = '|'.join(MON)
    t = re.sub(r'(?<!\d)(\d{1,2}) (%s)–(\d{1,2}) (%s) (\d{4})' % (M_, M_), lambda m: f'{m[5]}年{MON[m[2]]}月{m[1]}日—{MON[m[4]]}月{m[3]}日', t)
    t = re.sub(r'(?<![\d ])(%s)–(\d{1,2}) (%s) (\d{4})' % (M_, M_), lambda m: f'{m[4]}年{MON[m[1]]}月—{MON[m[3]]}月{m[2]}日', t)
    t = re.sub(r'(%s)–(%s) (\d{4})' % (M_, M_), lambda m: f'{m[3]}年{MON[m[1]]}—{MON[m[2]]}月', t)
    t = re.sub(r'(?<!\d)(\d{1,2})–(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[4]}年{MON[m[3]]}月{m[1]}—{m[2]}日', t)
    t = re.sub(r'(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[3]}年{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s) (\d{4})' % M_, lambda m: f'{m[2]}年{MON[m[1]]}月', t)
    t = re.sub(r'(\d{1,2}) (%s)' % M_, lambda m: f'{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s)' % M_, lambda m: f'{MON[m[1]]}月', t)
    t = re.sub(r'(\d{4})(/\d{2,4})?(?![\d年/])', lambda m: m[0] + '年', t)
    t = t.replace('c. ', '约').replace('–', '—').replace(' to ', '至').replace('from ', '自').replace(' (AH ', '（伊斯兰历').replace(' (', '（').replace('(', '（').replace(')', '）').replace(' （', '（')
    return t
WS_ = lambda en, zh=None: (f'WorldStatesmen: {en}', f'WorldStatesmen：{zh if zh is not None else zhd(en)}')
XB = lambda en, zh: (f'independent: {en}', f'独立来源：{zh}')
NOI = ('no independent dated list before 1692 in the sources read (probable at most)', '所读资料中1692年前无独立纪年名单（至多为可能）')
L_ = lambda en, zh=None: (en, zh if zh is not None else zhd(en))

# --- Egypt under the Muhammad Ali dynasty: 6 legacy rows checked; the prime ministers of 1878–1882 added (D8 a)
assert len(d.rulers(EGY)) == 6
for rid, s, e, cert, le, we, xe, xz, title in [
        ('R016793', 1805, 1848, C, '17 May 1805–20 July 1848', ('9 July 1805–1 September 1848 (again 10 November 1848–2 August 1849)', '1805年7月9日—1848年9月1日（1848年11月10日—1849年8月2日再任）'),
         'Chosen by the notables of Cairo (May 1805) and invested by firman (July 1805); declared incapable in 1848', '为开罗显贵所推（1805年5月），经敕令册封（1805年7月）；1848年被宣布不能理政', WA),
        ('R016794', 1848, 1848, C, ('regent from 15 April 1848, wali 20 July–10 November 1848', '1848年4月15日起摄政，7月20日—11月10日为瓦利'), ('1 September–10 November 1848 (regent from 15 April)', '1848年9月1日—11月10日（4月15日起摄政）'),
         'Regent for his father, then wali; died 10 November 1848', '先为其父摄政，后为瓦利；1848年11月10日卒', WA),
        ('R016795', 1848, 1854, DI, '10 November 1848–13 July 1854', '2 August 1849–13 July 1854', 'Assassinated', '遇刺', WA),
        ('R016796', 1854, 1863, C, '13 July 1854–17 January 1863', '13 July 1854–18 January 1863', 'Granted the Suez Canal concession (1854)', '授予苏伊士运河特许（1854年）', WA),
        ('R016797', 1863, 1879, C, ('19 January 1863–26 June 1879 (khedive from 8 June 1867)', '1863年1月19日—1879年6月26日（1867年6月8日起为赫迪夫）'), '18 January 1863–26 June 1879',
         'Wali 1863–1867, khedive from 1867; deposed by the sultan under British and French pressure', '1863—1867年为瓦利，1867年起为赫迪夫；在英法压力下为苏丹所废', KH),
        ('R016798', 1879, 1882, C, '26 June 1879–7 January 1892', '26 June 1879–7 January 1892',
         'The row ends with the polity (1882); his reign continued under the British occupation to 1892', '本行随政权止于1882年；其于英国占领下在位至1892年', KH)]:
    R(EGY, rid, None, None, s, e, cert, L_(*le) if isinstance(le, tuple) else L_(le), WS_(*we) if isinstance(we, tuple) else WS_(we), x=(xe, xz), title=title)
for nm, zh, s, e, le, xe, xz in [
        ('Nubar Pasha', '努巴尔帕夏', 1878, 1879, '28 August 1878–23 February 1879', 'The first prime minister, with British and French ministers', '首任首相，内阁有英法大臣'),
        ('Muhammad Tawfiq Pasha', '穆罕默德·陶菲克帕夏', 1879, 1879, '10 March–7 April 1879', 'As heir to the khedivate', '时为赫迪夫继承人'),
        ('Muhammad Sherif Pasha', '穆罕默德·谢里夫帕夏', 1879, 1879, '7 April–18 August 1879', '', ''),
        ('Riaz Pasha', '里亚德帕夏', 1879, 1881, '21 September 1879–10 September 1881', 'Dismissed after the army\'s demonstration at Abdeen', '阿卜丁宫前军队示威后被免'),
        ('Muhammad Sherif Pasha', '穆罕默德·谢里夫帕夏', 1881, 1882, '14 September 1881–4 February 1882', 'Second ministry', '第二次组阁'),
        ('Mahmoud Sami al-Barudi', '马哈茂德·萨米·巴鲁迪', 1882, 1882, '4 February–26 May 1882', 'The nationalist ministry with Urabi as minister of war; the organic law of February 1882', '奥拉比任陆军大臣之民族主义内阁；1882年2月组织法'),
        ('Ismail Raghib Pasha', '伊斯梅尔·拉吉卜帕夏', 1882, 1882, '18 June–21 August 1882', '', ''),
        ('Muhammad Sherif Pasha', '穆罕默德·谢里夫帕夏', 1882, 1882, '21 August 1882–7 January 1884', 'The row ends with the polity (1882)', '本行随政权止于1882年')]:
    R(EGY, None, nm, zh, s, e, C, L_(le), WS_('the same dates', '日期同'), x=(xe, xz), title=PM, role='head_of_government')

# --- the Funj Sultanate: 28 legacy rows checked (enwiki list; WorldStatesmen from 1692); Awkal and the Hamaj regents added (D5 a)
assert len(d.rulers(FUN)) == 28
FR = [  # rid, s, e, cert, enwiki list, WorldStatesmen (None = not listed), remark en, remark zh
    ('R014905', 1504, 1533, PR, '1503–1533/1534 (AH 940)', None, 'The founder of Sennar; the traditional date of the foundation is 1504', '森纳尔之建立者；传统建国年代为1504年'),
    ('R014906', 1533, 1551, PR, '1533/1534–1550/1551 (AH 940–957)', None, '', ''),
    ('R014907', 1551, 1557, PR, '1550/1551–1557/1558 (AH 957–965)', None, '', ''),
    ('R014908', 1557, 1568, PR, '1557/1558 (AH 965)–1568', None, '', ''),
    ('R014909', 1568, 1585, PR, '1568–1585/1586 (AH 994)', None, '', ''),
    ('R014910', 1585, 1587, PR, '1585/1586–1587/1588 (AH 994–996)', None, '', ''),
    ('R014911', 1587, 1591, PR, '1587/1588 (AH 996)–1591', None, '', ''),
    ('R014912', 1591, 1603, PR, '1591–1603/1604 (AH 1012)', None, '', ''),
    ('R014913', 1603, 1606, PR, '1603/1604 (AH 1012)–1606', None, '', ''),
    ('R014914', 1606, 1611, PR, '1606–1611/1612 (AH 1020)', None, 'Defeated the Abdallab shaykh Ajib at Karkoj', '于卡尔科吉败阿卜杜拉卜谢赫阿吉卜'),
    ('R014915', 1611, 1616, PR, '1611/1612–1616/1617 (AH 1020–1025)', None, '', ''),
    ('R014916', 1616, 1644, PR, '1616/1617 (AH 1025)–1644/1645', None, '', ''),
    ('R014917', 1644, 1681, PR, '1644/1645–1681', None, 'Conquered Taqali and the Shilluk borderlands', '征服塔卡利与希卢克边地'),
    ('R014918', 1681, 1692, PR, '1681–1692', None, 'Fazughli conquered (1685)', '征服法祖格利（1685年）'),
    ('R014919', 1692, 1716, C, '1692–1716', '6 June 1692–13 April 1716', 'Built a slave army', '建奴隶军'),
    ('R014920', 1716, 1720, DI, '1719–1720', '13 April 1716–8 July 1720', 'Deposed by the Funj aristocracy (the article: in about 1718)', '为丰吉贵族所废（条目作约1718年）'),
    ('R014921', 1720, 1724, C, '1720–1724', '8 July 1720–8 July 1724', 'Founded a new line of the house', '开创王室新支'),
    ('R014922', 1724, 1762, C, '1724–1762', '8 July 1724–25 March 1762', 'Defeated Iyasu II on the Dinder (1744); deposed by the Hamaj, murdered 1763', '于丁德尔河败伊雅苏二世（1744年）；为哈马吉所废，1763年被杀'),
    ('R014923', 1762, 1768, PR, '1762–1769', '25 March 1762–1769', 'Installed and later removed by Abu Likaylik', '由阿布·利凯利克所立，后被其废黜'),
    ('R014924', 1768, 1776, PR, '1768–1776', '1768–1776', 'Banished to Suakin', '被流放至萨瓦金'),
    ('R014925', 1776, 1789, DI, '1776–1789', '1776–1789', 'Overthrew the regent\'s deputy (1784/85) and was defeated by the Hamaj (1788)', '推翻摄政之副手（1784/85年），为哈马吉所败（1788年）'),
    ('R014926', 1788, 1790, DI, '1788–1790', 'Tabl 1788–1789', '', ''),
    ('R014927', 1790, 1790, DI, '1790', '1789–1790', '', ''),
    ('R014928', 1790, 1791, DI, '1790–1791', 'Nuwwar 1791–1792 (after Hassan Rabihi 1790–1791, found in no other list)', '', ''),
    ('R014929', 1791, 1798, DI, '1791–1798', '1792–1798', '', ''),
    ('R014930', 1798, 1804, DI, '1798–1804', '1798–1805', '', ''),
    ('R014931', 1804, 1805, PR, '1804–1805', '1804–1805', '', ''),
    ('R014932', 1805, 1821, C, '1805–1821', '1805–14 June 1821', 'Submitted to Ismail Pasha at Sennar (14 June 1821)', '于森纳尔向伊斯梅尔帕夏投降（1821年6月14日）')]
for rid, s, e, cert, le, we, xe, xz in FR:
    R(FUN, rid, None, None, s, e, cert, L_(le), WS_(we) if we else NOI, x=(xe, xz))
R(FUN, None, 'Awkal', '奥卡勒', 1787, 1788, DI, L_('1787–1788'), WS_('1787–1788'),
  x=('Raised by the Hamaj while Adlan II held Sennar; the two reigns overlap in both lists', '阿德兰二世据森纳尔时由哈马吉所立；两名单中二人之在位重叠'))
for nm, zh, s, e, cert, le, we, xe, xz in [
        ('Muhammad Abu Likaylik', '穆罕默德·阿布·利凯利克', 1762, 1776, PR, '1762–1775/1776', 'regent 1762–1768, died c. 1775', 'The Hamaj general who deposed Badi IV', '废巴迪四世之哈马吉将领'),
        ('Badi wad Rajab', '巴迪·瓦德·拉贾卜', 1776, 1780, PR, '1775/1776–1780', 'c. 1775–1780', 'Brother of Abu Likaylik; killed by his nephews', '阿布·利凯利克之弟；为其侄所杀'),
        ('Rajab wad Muhammad', '拉贾卜·瓦德·穆罕默德', 1780, 1785, PR, '1780–1786/1787 (killed at Taras, November 1785)', '1780–1786', 'Killed at the Battle of Taras', '战死于塔拉斯之役'),
        ('Nasir wad Muhammad', '纳西尔·瓦德·穆罕默德', 1786, 1798, DI, '1786/1787–1798', '1787–1788', 'Restored the regency over Adlan II (1788); killed by Badi wad Rajab\'s son', '击败阿德兰二世复立摄政（1788年）；为巴迪·瓦德·拉贾卜之子所杀'),
        ('Idris wad Muhammad Abu Likaylik', '伊德里斯·瓦德·穆罕默德·阿布·利凯利克', 1798, 1804, PR, '1798–1804 (co-regent)', '1798–1804', 'Co-regent with his brother Adlan', '与其弟阿德兰共同摄政'),
        ('Adlan wad Muhammad Abu Likaylik', '阿德兰·瓦德·穆罕默德·阿布·利凯利克', 1798, 1804, DI, '1798–1804 (co-regent)', '1804–1805', 'Overthrown by his nephew Muhammad wad Rajab', '为其侄穆罕默德·瓦德·拉贾卜所推翻'),
        ('Muhammad wad Rajab', '穆罕默德·瓦德·拉贾卜', 1804, 1808, DI, '1798–1808 (co-regent, then sole)', 'not listed', 'Killed by Muhammad wad Adlan (1808)', '为穆罕默德·瓦德·阿德兰所杀（1808年）'),
        ('Muhammad wad Adlan', '穆罕默德·瓦德·阿德兰', 1808, 1821, DI, '1804–1821 (the narrative: from 1808)', 'not listed', 'Murdered by his cousin Hasan wad Rajab (April 1821)', '为其堂兄弟哈桑·瓦德·拉贾卜所杀（1821年4月）'),
        ('Hasan wad Rajab', '哈桑·瓦德·拉贾卜', 1821, 1821, PR, 'April–June 1821 (the narrative)', 'not listed', 'Fled to the Ethiopian border before Ismail Pasha\'s arrival', '于伊斯梅尔帕夏到来前逃往埃塞俄比亚边境')]:
    R(FUN, None, nm, zh, s, e, cert, L_(le), WS_(we) if we != 'not listed' else WS_('not listed', '未列'), x=(xe, xz), title=RG, role='effective_ruler')

# --- the Sultanate of Darfur: 12 legacy rows checked; dates before Tayrab after O'Fahey's chronology (D4 a), Stewart's in the notes
assert len(d.rulers(DAR)) == 12
OFX = ('; independent: O\'Fahey and Spaulding (Sulayman "about the middle of the seventeenth century")', '；独立来源：奥法希与斯波尔丁（苏莱曼“约十七世纪中叶”在位）')
for rid, s, e, cert, sp, ep, le, lz, we, wz, xe, xz in [
        ('R015712', 1650, 1680, DI, CI, CI, 'Stewart\'s list 1603–1637; O\'Fahey c. 1660–1680 (the article)', '斯图尔特名单1603—1637年；奥法希作约1660—1680年（条目）',
         'c. 1688–c. 1701', None, 'Nachtigal 1596–1637; the founder of the Keira sultanate', '纳赫蒂加尔作1596—1637年；凯拉苏丹国之建立者'),
        ('R015713', 1680, 1700, DI, CI, CI, 'Stewart\'s list 1637–1682; a short reign (the article)', '斯图尔特名单1637—1682年；在位短暂（条目）',
         'c. 1701–c. 1715 (two reigns)', '约1701—约1715年（两度在位）', '', ''),
        ('R015714', 1700, 1720, DI, CI, CI, 'Stewart\'s list 1682–1722; died c. 1720 (the article)', '斯图尔特名单1682—1722年；约1720年卒（条目）', 'c. 1715–c. 1728', None, '', ''),
        ('R015715', 1720, 1730, DI, CI, CI, 'Stewart\'s list 1722–1732; co-ruler before his father\'s death (the article)', '斯图尔特名单1722—1732年；其父在世时已共治（条目）',
         'not in the list (Ismail Abu Harrana c. 1728–1741)', '名单未列（伊斯梅尔·阿布·哈拉纳约1728—1741年）', '', ''),
        ('R015716', 1730, 1739, DI, CI, CI, 'Stewart\'s list 1732–1739; succeeded c. 1730, captured by Wadai c. 1739 (the article)', '斯图尔特名单1732—1739年；约1730年继位，约1739年为瓦代所俘（条目）',
         'c. 1746–c. 1753', None, '', ''),
        ('R015717', 1739, 1752, DI, CI, '', 'Stewart\'s list 1739–1756', '斯图尔特名单1739—1756年', 'c. 1753–c. 1762', None, 'Killed in favour of his brother Tayrab', '为拥立其弟泰拉卜而被杀'),
        ('R015718', 1752, 1785, PR, '', '', 'Stewart\'s list 1756–1787; to 1785/86 (O\'Fahey, the Keira article)', '斯图尔特名单1756—1787年；至1785/86年（奥法希，凯拉王朝条目）',
         'c. 1762–1785', None, 'Conquered Kordofan; Universalis and the Journal of Conflict Studies date the reign from 1752', '征服科尔多凡；《环球百科》与《冲突研究学刊》以其在位始于1752年'),
        ('R015719', 1785, 1801, PR, '', '', 'Stewart\'s list 1787–1801; 1785/86–c. 1801 (the Keira article)', '斯图尔特名单1787—1801年；1785/86—约1801年（凯拉王朝条目）',
         '1785–1799', None, 'Founded El Fasher (1791/92); corresponded with Bonaparte', '建法希尔（1791/92年）；与波拿巴通信'),
        ('R015720', 1801, 1838, PR, '', '', 'Stewart\'s list 1801–1839', '斯图尔特名单1801—1839年', '1799–1838', None, '', ''),
        ('R015721', 1838, 1873, C, '', '', 'Stewart\'s list 1839–1873', '斯图尔特名单1839—1873年', '1838–April 1873', None, '', ''),
        ('R015722', 1873, 1874, C, '', '', '1873–24 October 1874', None, '21 April 1873–24 October 1874', None, 'Killed at Manawashi', '战死于马纳瓦希'),
        ('R015723', 1898, 1916, C, '', '', 'September 1898–6 November 1916', None, '21 March 1899–22 May 1916', None, 'Killed on 6 November 1916, after the fall of El Fasher', '法希尔陷落后于1916年11月6日被杀')]:
    ind = WS_(we, wz)
    if s < 1750:
        ind = (ind[0] + OFX[0], ind[1] + OFX[1])
    R(DAR, rid, None, None, s, e, cert, L_(le, lz), ind, x=(xe, xz), sp=sp, ep=ep,
      alt=(('Muhammad Tayrab', '穆罕默德·泰拉卜') if rid == 'R015718' else None))

# --- the Tunjur kings (new): two traditional rows (tier B)
R(TJR, None, 'Ahmad al-Ma\'qur', '艾哈迈德·马古尔', 1400, None, PR, L_('the founder in Tunjur tradition, the "wise stranger" at the Daju court', '通朱尔传统中之创建者，达朱宫廷之“智慧异乡人”'),
  XB('O\'Fahey and Spaulding via the article (no dated list)', '经条目引奥法希与斯波尔丁（无纪年名单）'), x=('Traditional; undated', '出自传统；无纪年'), title='title.king', sp='century')
R(TJR, None, 'Shau Dorshid', '绍·多尔希德', 'u', 1650, DI, L_('the last Tunjur king in Darfur (the Darfur article: around the mid-16th century)', '达尔富尔之末代通朱尔王（达尔富尔条目：约16世纪中叶）'),
  XB('O\'Fahey and Spaulding via the article (no dated list)', '经条目引奥法希与斯波尔丁（无纪年名单）'),
  x=('Overthrown by the Keira; the row ends with the polity (c. 1650)', '为凯拉所推翻；本行随政权止于约1650年'), title='title.king', ep=CI)
RUL = {r['ruler_id']: r for r in d.t['rulers']}

# --- the Mahdist State: 2 legacy rows checked
assert len(d.rulers(MAH)) == 2
R(MAH, 'R019187', None, None, 1883, 1885, C, L_('Mahdi 1881–1885 (infobox)', '1881—1885年为马赫迪（信息框）'), WS_('29 June 1881–22 June 1885'),
  x=('Proclaimed Mahdi on Aba Island (June 1881); the row starts with the polity (1883)', '于阿巴岛被宣告为马赫迪（1881年6月）；本行自政权之始（1883年）起'), title=MA,
  alt=('Muhammad al-Mahdi', '穆罕默德·马赫迪'))
R(MAH, 'R019188', None, None, 1885, 1899, C, L_('Khalifa 1885–1899 (infobox)', '1885—1899年为哈里发（信息框）'), WS_('22 June 1885–2 September 1898, in rebellion to 25 November 1899'),
  x=('Killed at Umm Diwaykarat (24 November 1899)', '战死于乌姆迪瓦伊卡拉特（1899年11月24日）'), title=KA, alt=('the Khalifa', '哈里发'))

# --- Mamluk Egypt (new): the heads of the beylicate (enwiki "Ali Bey al-Kabir", "Ottoman Egypt"; WorldStatesmen from 1768)
for nm, zh, s, e, cert, le, we, xe, xz, title in [
        ('Ali Bey al-Kabir', '阿里贝伊·卡比尔', 1760, 1766, C, L_('shaykh al-balad 1760–March 1766'), WS_('not listed before 1768', '1768年前未列'),
         'Elected by the council of beys; forced out by Husayn Bey Kashkash and the pasha Hamza', '由贝伊议会推选；为侯赛因贝伊·卡什卡什与帕夏哈姆扎所逐', SB),
        ('Husayn Bey Kashkash', '侯赛因贝伊·卡什卡什', 1766, 1767, PR, L_('ruled with Khalil Bey after Ali Bey\'s fall (the infobox: his successors)', '阿里贝伊倒台后与哈利勒贝伊共治（信息框：其继任者）'),
         WS_('not listed', '未列'), 'A bey of Ibrahim Kâhya\'s household; left for Gaza (October 1767)', '易卜拉欣·卡赫亚家族之贝伊；1767年10月出走加沙', SB),
        ('Khalil Bey al-Daftardar', '哈利勒贝伊·达夫塔尔达尔', 1766, 1767, PR, L_('ruled with Husayn Bey (the infobox)', '与侯赛因贝伊共治（信息框）'),
         WS_('not listed', '未列'), 'Strangled at Alexandria (July 1768)', '于亚历山大被缢杀（1768年7月）', SB),
        ('Ali Bey al-Kabir', '阿里贝伊·卡比尔', 1767, 1772, C, L_('October 1767–28 April 1772; styled sultan from 1769'), WS_('1768–13 April 1773 (adopts the style sultan from 1769)'),
         'Expelled the pasha (1768), coined money in his own name (1769); died after Salihiyya (8 May 1773)', '逐帕夏（1768年），以己名铸币（1769年）；萨利希耶之战后卒（1773年5月8日）', SB),
        ('Muhammad Bey Abu al-Dhahab', '穆罕默德贝伊·阿布·扎哈卜', 1772, 1775, C, L_('1772–1775 (died before Acre, 1775)', '1772—1775年（1775年卒于阿卡城下）'), WS_('13 April 1773–10 June 1775'),
         'Received the pasha\'s title from the Porte', '受奥斯曼帕夏之衔', SB),
        ('Ismail Bey', '伊斯梅尔贝伊', 1775, 1777, DI, L_('shaykh al-balad after Abu al-Dhahab, driven out by Ibrahim and Murad', '继阿布·扎哈卜为谢赫·巴拉德，为易卜拉欣与穆拉德所逐'),
         WS_('a triumvirate 26 June 1775–August 1777, Ismail Bey August 1777–February 1778'), '', '', SB),
        ('Ibrahim Bey', '易卜拉欣贝伊', 1777, 1786, DI, L_('joint rule with Murad until 1786', '与穆拉德共治至1786年'), WS_('Murad with Ismail Bey February 1778–1786'),
         'Shaykh al-balad; fled to Upper Egypt before Hasan Pasha', '谢赫·巴拉德；哈桑帕夏至时退往上埃及', SB),
        ('Murad Bey', '穆拉德贝伊', 1777, 1786, DI, L_('joint rule with Ibrahim until 1786', '与易卜拉欣共治至1786年'), WS_('February 1778–1786'),
         'Amir al-hajj; co-ruler with Ibrahim', '朝觐长官；与易卜拉欣共治', AH),
        ('Ismail Bey', '伊斯梅尔贝伊', 1786, 1791, C, L_('shaykh al-balad under Hasan Pasha, died in the plague (1791)', '于哈桑帕夏之下为谢赫·巴拉德，死于瘟疫（1791年）'),
         WS_('1786–1790, with Ali Bey Defterdar and Hasan Bey'), 'Installed by the Ottoman commander, a bey of Ali Bey\'s household', '由奥斯曼统帅扶立，阿里贝伊家族之贝伊', SB),
        ('Ibrahim Bey', '易卜拉欣贝伊', 1791, 1798, C, L_('joint rule with Murad, still in office in 1798', '与穆拉德共治，1798年仍在任'), WS_('1790–25 July 1798'),
         'Shaykh al-balad; withdrew to Syria after the Pyramids', '谢赫·巴拉德；金字塔之战后退往叙利亚', SB),
        ('Murad Bey', '穆拉德贝伊', 1791, 1798, C, L_('joint rule with Ibrahim until the French invasion', '与易卜拉欣共治至法军入侵'), WS_('1790–25 July 1798'),
         'Amir al-hajj; defeated at the Pyramids (21 July 1798), later Kléber\'s governor of Upper Egypt (1800–1801)', '朝觐长官；败于金字塔之战（1798年7月21日），后为克莱贝尔之上埃及总督（1800—1801年）', AH)]:
    R(MAM, None, nm, zh, s, e, cert, le, we, x=(xe, xz), title=title)

# --- Taqali (new): nine makks (enwiki list; WorldStatesmen)
for nm, zh, s, e, cert, le, we, sp, ep in [
        ('Muhammad wad Jayli', '穆罕默德·瓦德·杰伊利', 1750, None, PR, 'c. 1750 (Ewald\'s first ruler)', 'not listed', CI, ''),
        ('Umar I', '欧麦尔一世', 'u', 1783, PR, 'to 1783 (overthrown by the queen mother Ajaid and Ismail)', 'Umar Abu Zintar walad al-Jayli to 1783', '', ''),
        ('Ismail I', '伊斯梅尔一世', 1783, 1800, PR, '1783–1800', '1783–1800', '', ''),
        ('Abakr I', '阿巴克尔一世', 1800, 1820, PR, '1800–1820', 'Abu Bakr walad Isma\'il 1800–1820', '', ''),
        ('Umar II', '欧麦尔二世', 1820, 1835, PR, '1820–1835', '1820–1835', '', ''),
        ('Ahmad', '艾哈迈德', 1835, 1840, PR, '1835–1840', '1835–1840', '', ''),
        ('Maryud', '马尔尤德', 1840, 1843, PR, '1840–1843', 'al-Maryud walad Isma\'il 1840–1843', '', ''),
        ('Nasir', '纳西尔', 1843, 1864, DI, '1843–c. 1860', 'Nasir walad Abi Bakr 1843–1864', '', ''),
        ('Adam Umm Dabbalu', '亚当·乌姆·达巴卢', 1864, 1884, DI, 'Adam I c. 1860–1884', '1864–14 July 1884', '', '')]:
    xe, xz = (('Captured by the Mahdists; died in captivity', '为马赫迪军所俘；死于囚中') if s == 1864 else (('The first ruler in Ewald\'s reading; earlier names are semi-legendary', '伊瓦尔德读法中之首位统治者；更早之名半属传说') if s == 1750 else ('', '')))
    R(TAQ, None, nm, zh, s, e, cert, L_(le), WS_(we) if we != 'not listed' else WS_('not listed', '未列'), x=(xe, xz), title=MK, sp=sp, ep=ep)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Arabic, the language of religion, law and the chancery', '阿拉伯语，宗教、法律与文书之语言')
OT = ('Ottoman Turkish, the language of the ruling elite and the army', '奥斯曼土耳其语，统治精英与军队之语言')
SUN = ('Sunni Islam (Maliki, with the Hanafi school of the Turkish elite)', '逊尼派伊斯兰教（马利基派，土耳其精英奉哈乃斐派）')
MAL = ('Maliki Sunni Islam', '马利基派逊尼派伊斯兰教')
ATT = []
GOV = lambda pid_, s, e, g, en, zh, cert=C: ATT.append((pid_, 'government_type', g, '', s, e, en, zh, cert))
ETH_ = lambda pid_, s, e, v, en, zh, cert=PR: ATT.append((pid_, 'ethnic_group', v, 'ruling', s, e, en, zh, cert))
LAN = lambda pid_, s, e, v, role, en, zh, cert=C: ATT.append((pid_, 'language', v, role, s, e, en, zh, cert))
REL = lambda pid_, s, e, v, role, en, zh, cert=C: ATT.append((pid_, 'religion', v, role, s, e, en, zh, cert))
GOV(EGY, 1805, 1878, 'gov.mon.absolute', 'The wali, from 1867 the khedive, ruling through appointed councils', '瓦利（1867年起为赫迪夫）经任命之议会统治')
GOV(EGY, 1878, 1882, 'gov.mon.constitutional', 'Constitutional rule from August 1878: a council of ministers under a prime minister; the Chamber of Deputies (organic law, 1882)', '1878年8月起立宪统治：首相领导之内阁；众议院（1882年组织法）')
LAN(EGY, 1805, 1882, 'lang.classical_arabic', 'official', *AR)
LAN(EGY, 1805, 1882, 'lang.ottoman_turkish', 'official', *OT, cert=PR)
REL(EGY, 1805, 1882, 'rel.sunni_islam', 'official', *SUN)
ETH_(EGY, 1805, 1882, 'eth.albanian', 'The house of Muhammad Ali, Albanians from Kavala, with a Turco-Circassian elite', '穆罕默德·阿里家族，出自卡瓦拉之阿尔巴尼亚人，统治精英为土耳其—切尔克斯人', C)
GOV(FUN, 1504, 1762, 'gov.mon', 'Sultans chosen by the great council from the royal house, ruling through hereditary vassal lords', '由大议会自王室推选之苏丹，经世袭附庸领主统治', PR)
GOV(FUN, 1762, 1821, 'gov.mon.dual', 'Funj sultans reigning while the Hamaj regents ruled (S294 D5 a)', '丰吉苏丹在位而哈马吉摄政掌权（S294 D5 a）')
LAN(FUN, 1504, 1821, 'lang.classical_arabic', 'official', *AR)
LAN(FUN, 1504, 1821, 'lang.nubian', 'major', 'Nubian languages, increasingly replaced by Arabic', '努比亚诸语言，渐为阿拉伯语所代', PR)
REL(FUN, 1504, 1821, 'rel.sunni_islam', 'official', *MAL)
ETH_(FUN, 1504, 1821, 'eth.funj', 'The Funj royal house and aristocracy', '丰吉王室与贵族', C)
ETH_(FUN, 1762, 1821, 'eth.hamaj', 'The Hamaj regents of the house of Abu Likaylik', '阿布·利凯利克家族之哈马吉摄政', C)
for s, e in ((1650, 1874), (1898, 1916)):
    GOV(DAR, s, e, 'gov.mon.absolute', 'Keira sultans with the great title-holders', '凯拉苏丹与诸大衔官', PR)
    LAN(DAR, s, e, 'lang.classical_arabic', 'official', *AR)
    LAN(DAR, s, e, 'lang.fur', 'major', 'Fur, the language of the court and of the Fur heartland', '富尔语，宫廷与富尔腹地之语言', PR)
    REL(DAR, s, e, 'rel.sunni_islam', 'official', 'Sunni Islam (Maliki), the state cult from Sulayman; most Fur long kept older practice', '逊尼派伊斯兰教（马利基派），自苏莱曼起为国教；多数富尔人长期保留旧俗')
    ETH_(DAR, s, e, 'eth.fur', 'The Keira, a Fur house', '凯拉，富尔家族', C)
GOV(TJR, 1400, 1650, 'gov.mon', 'Divine kings of the Tunjur, ruling Darfur and Wadai as overlords', '通朱尔之神圣王，以宗主身份统治达尔富尔与瓦代', PR)
LAN(TJR, 1400, 1650, 'lang.arabic', 'official', 'Arabic, spoken by the Tunjur (no trace of another language survives)', '阿拉伯语，通朱尔人所操（未见他语之遗迹）', PR)
REL(TJR, 1400, 1650, 'rel.sunni_islam', 'official', 'Islam of the rulers and the court', '统治者与宫廷之伊斯兰教', PR)
REL(TJR, 1400, 1650, 'rel.african_traditional', 'majority', 'The traditional religions of the Fur and the Tunjur commoners', '富尔人与通朱尔平民之传统宗教', PR)
ETH_(TJR, 1400, 1650, 'eth.tunjur', 'The Tunjur royal house', '通朱尔王室')
GOV(MAH, 1883, 1899, 'gov.theocracy', 'The Mahdi, then his khalifa, ruling by divine mandate with a council', '马赫迪继而其哈里发奉天命统治，设议会')
LAN(MAH, 1883, 1899, 'lang.classical_arabic', 'official', *AR)
REL(MAH, 1883, 1899, 'rel.sunni_islam', 'official', 'Sunni Islam in the Mahdi\'s reading (the madhhabs abolished)', '马赫迪所释之逊尼派伊斯兰教（废诸教法学派）')
ETH_(MAH, 1883, 1899, 'eth.arab', 'The Mahdi\'s Nile-valley companions and the Baggara Ta\'aisha of the Khalifa', '马赫迪之尼罗河谷同伴与哈里发所属之巴卡拉塔艾沙部')
GOV(MAM, 1760, 1798, 'gov.mon', 'The head of the beylicate (shaykh al-balad, with the amir al-hajj) chosen among the household\'s beys, the Porte\'s pasha ceremonial', '自家族诸贝伊中推选之贝伊政权首脑（谢赫·巴拉德，与朝觐长官），奥斯曼帕夏仅具礼仪', PR)
LAN(MAM, 1760, 1798, 'lang.classical_arabic', 'official', *AR)
LAN(MAM, 1760, 1798, 'lang.ottoman_turkish', 'official', *OT, cert=PR)
REL(MAM, 1760, 1798, 'rel.sunni_islam', 'official', *SUN)
ETH_(MAM, 1760, 1775, 'eth.georgian', 'Ali Bey and the Georgian mamluks of the Qazdağlı household', '阿里贝伊与卡兹达勒家族之格鲁吉亚马穆鲁克')
ETH_(MAM, 1775, 1798, 'eth.circassian', 'Ibrahim and Murad, Circassian mamluks', '切尔克斯马穆鲁克易卜拉欣与穆拉德')
GOV(TAQ, 1750, 1884, 'gov.mon', 'Makks elected from the royal sons, with the council of the eight arabib', '自王子中推选之马克，与八阿拉比卜议会', PR)
LAN(TAQ, 1750, 1884, 'lang.tegali', 'predominant', 'Tegali, the language of the massif', '塔加利语，山块之语言', PR)
LAN(TAQ, 1750, 1884, 'lang.arabic', 'major', 'Arabic, of the court and the trade', '阿拉伯语，宫廷与商贸之语言', PR)
REL(TAQ, 1750, 1884, 'rel.sunni_islam', 'official', *MAL, cert=PR)
ETH_(TAQ, 1750, 1884, 'eth.nuba', 'The Taqali royal house of the Nuba', '努巴人之塔卡利王室', C)
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(EGY, 'place.cairo', 1805, 1882, 'Cairo (the Citadel)', '开罗（城堡）', C),
       (FUN, 'place.sennar', 1504, 1821, 'Sennar', '森纳尔', C),
       (DAR, 'place.turra', 1650, 1700, 'Turra in the Jebel Marra; itinerant fashirs afterwards', '杰贝勒迈拉山之图拉；此后为流动之王营', PR),
       (DAR, 'place.el_fasher', 1791, 1874, 'El Fasher, founded by Abd al-Rahman (1791/92)', '法希尔，阿卜杜勒-拉赫曼所建（1791/92年）', C),
       (DAR, 'place.el_fasher', 1898, 1916, 'El Fasher', '法希尔', C),
       (TJR, 'place.uri', 1400, 1650, 'Uri, the early capital; Ain Farah later', '早期都城乌里；后为艾因法拉', PR),
       (MAH, 'place.el_obeid', 1883, 1885, 'El Obeid', '欧拜伊德', C),
       (MAH, 'place.omdurman', 1885, 1898, 'Omdurman', '恩图曼', C),
       (MAM, 'place.cairo', 1760, 1798, 'Cairo', '开罗', C),
       (TAQ, 'place.taqali', 1750, 1884, 'The royal seat on the Taqali massif', '塔卡利山块上之王座', PR)]
for pid_, pl, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, 'seat', s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (EGY, 'historiographic', 'Egypt under the Muhammad Ali dynasty', '穆罕默德·阿里王朝治下之埃及', 1805, 1882, 'The enwiki title', '英文维基标题'),
        (FUN, 'alternative', 'Sultanate of Sennar', '森纳尔苏丹国', 1504, 1821, 'After the capital', '因都城而名'),
        (FUN, 'alternative', 'Blue Sultanate', '蓝色苏丹国', 1504, 1821, 'Al-Saltana al-Zarqa, the Sudanese name', '苏丹人所称“蓝色苏丹国”'),
        (FUN, 'historiographic', 'Hamaj Regency', '哈马吉摄政', 1762, 1821, 'The enwiki title for the regents\' years', '英文维基对摄政年代之标题'),
        (DAR, 'alternative', 'Keira Sultanate', '凯拉苏丹国', 1650, 1874, 'After the ruling house', '因统治家族而名'),
        (DAR, 'alternative', 'Keira Sultanate', '凯拉苏丹国', 1898, 1916, 'After the ruling house', '因统治家族而名'),
        (TJR, 'alternative', 'Tunjur empire', '通朱尔帝国', 1400, 1650, 'Used in the literature for its rule over Darfur and Wadai', '文献因其统治达尔富尔与瓦代而用'),
        (MAH, 'alternative', 'Mahdiyya', '马赫迪耶', 1883, 1899, 'The Sudanese name of the period and the state', '苏丹人对该时期与国家之称'),
        (MAM, 'historiographic', 'Qazdağlı beylicate', '卡兹达勒贝伊政权', 1760, 1798, 'Hathaway\'s term', '哈瑟韦之用语'),
        (TAQ, 'alternative', 'Tegali', '泰加利', 1750, 1884, 'Variant spelling', '异拼')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no census exists; modern estimates (S294)', '无户口数据；据今人估计（S294）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
NOC = ('; no Cliopatria layer', '；Cliopatria无图层')
MEAS = {}
MEAS[EGY] = [(*G('Muhammad Ali dynasty', 1811, 1821, 604.6, 1815), *EST(4.2, 1815, '; Egypt about 4 million around 1800', '；埃及约1800年时约4百万')),
             (*G('Muhammad Ali dynasty', 1834, 1839, 2313.6, 1835), *EST(7.0, 1835, '; Egypt, the Sudan, Syria and Crete', '；埃及、苏丹、叙利亚与克里特')),
             (*G('Muhammad Ali dynasty', 1848, 1864, 1834.7, 1850), *EST(6.5, 1850, '; Egypt 4.5 million at the census of 1846, with the Sudan', '；埃及1846年户口4.5百万，另加苏丹')),
             (*G('Khedivate of Egypt', 1877, 1879, 3002.7, 1877), *EST(10.5, 1877, '; Egypt about 6.5 million, with the Sudan and Darfur', '；埃及约6.5百万，另加苏丹与达尔富尔')),
             (*G('Khedivate of Egypt', 1880, 1884, 3002.7, 1881), *(11.0, 1882, 'census', POPS, PR, 'Egypt 6.8 million at the census of 1882, with an estimate for the Sudan', '埃及1882年户口6.8百万，另加苏丹之估计'))]
MEAS[FUN] = [(*G('Funj Sultanate', 1540, 1608, 630.1, 1580), *EST(0.8, 1580)),
             (*G('Funj Sultanate', 1636, 1768, 626.2, 1690), *EST(1.0, 1690, '; at the height of Sennar', '；森纳尔鼎盛时')),
             (*G('Funj Sultanate', 1636, 1768, 626.2, 1740), *EST(0.95, 1740)),
             (*EA(FUN, 500, 1775, 'Sennar, the Gezira and the Nile north to Dongola, without Kordofan; Cliopatria keeps 627.0', '森纳尔、杰济拉与北至栋古拉之尼罗河，不含科尔多凡；Cliopatria仍作627.0'), *EST(0.85, 1775)),
             (*EA(FUN, 150, 1810, 'the Gezira only after 1802; Cliopatria keeps 627.0', '1802年后仅杰济拉；Cliopatria仍作627.0'), *EST(0.4, 1810, '; civil wars', '；内战'))]
MEAS[DAR] = [(*G('Sultanate of Darfur', 1636, 1821, 294.4, 1690), *EST(0.5, 1690)),
             (*G('Sultanate of Darfur', 1636, 1821, 294.4, 1740), *EST(0.55, 1740)),
             (*EA(DAR, 480, 1795, 'Darfur with Kordofan from 1785/86; Cliopatria keeps 294.4', '达尔富尔兼1785/86年起之科尔多凡；Cliopatria仍作294.4'), *EST(1.0, 1795, '; Browne\'s estimate for Darfur about 200,000 at the capital\'s market range', '；布朗对达尔富尔之估计')),
             (*EA(DAR, 480, 1810, 'as before', '同前'), *EST(1.1, 1810)),
             (*G('Sultanate of Darfur', 1822, 1872, 294.0, 1850), *EST(0.9, 1850)),
             (*EA(DAR, 250, 1905, 'Darfur with the Masalit and Zaghawa borderlands; Cliopatria draws the British Empire', '达尔富尔兼马萨利特与扎加瓦边地；Cliopatria绘大英帝国'), *EST(0.6, 1905, '; after the Mahdist wars and famines', '；马赫迪战争与饥荒之后'))]
MEAS[TJR] = [(*EA(TJR, 350, 1550, 'northern Darfur with Wadai' + NOC[0], '北达尔富尔兼瓦代' + NOC[1]), *EST(0.4, 1550)),
             (*EA(TJR, 120, 1640, 'northern Darfur' + NOC[0], '北达尔富尔' + NOC[1]), *EST(0.2, 1640))]
MEAS[MAH] = [(*EA(MAH, 1500, 1884, 'Kordofan, Darfur and the Nile valley held by the Mahdists before the fall of Khartoum' + NOC[0], '喀土穆陷落前马赫迪军所据之科尔多凡、达尔富尔与尼罗河谷' + NOC[1]), *EST(6.0, 1884, '; the infobox has 7 million before the Mahdiyya', '；信息框作马赫迪时期前7百万')),
             (*G('Mahdist State', 1890, 1894, 2327.4, 1890), *EST(2.5, 1895, '; 2–3 million after the wars and famines (the infobox)', '；战争与饥荒后2—3百万（信息框）')),
             (*EA(MAH, 400, 1899, 'the Khalifa\'s camps in Kordofan after Omdurman; Cliopatria draws 2242.2 to 1899', '恩图曼之战后哈里发于科尔多凡之营地；Cliopatria至1899年作2242.2'), *EST(1.0, 1899))]
MEAS[MAM] = [(*EA(MAM, 950, 1765, 'Egypt from the Mediterranean to Aswan with the deserts; Cliopatria draws the Ottoman Empire', '自地中海至阿斯旺之埃及连同沙漠；Cliopatria绘奥斯曼帝国'), *EST(4.0, 1765)),
             (*EA(MAM, 1200, 1771, 'Egypt with the Hejaz and southern Syria at the height of Ali Bey\'s campaigns', '阿里贝伊征战极盛时之埃及兼汉志与叙利亚南部'), *EST(5.0, 1771)),
             (*EA(MAM, 950, 1780, 'Egypt', '埃及'), *EST(3.8, 1780)),
             (*EA(MAM, 950, 1788, 'Egypt, with Upper Egypt held by Ibrahim and Murad', '埃及，上埃及为易卜拉欣与穆拉德所据'), *EST(3.6, 1788, '; famine and plague', '；饥荒与瘟疫')),
             (*EA(MAM, 950, 1795, 'Egypt', '埃及'), *EST(3.5, 1795, '; the French estimates of 1800 were lower', '；1800年法国估计更低'))]
MEAS[TAQ] = [(*EA(TAQ, 15, 1800, 'the Taqali massif and the "ninety-nine hills"' + NOC[0], '塔卡利山块与“九十九山”' + NOC[1]), *EST(0.1, 1800)),
             (*EA(TAQ, 15, 1850, 'as before' + NOC[0], '同前' + NOC[1]), *EST(0.12, 1850))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E05740', EGY, 'party', '', source=SRCE)   # Greek War of Independence: Ibrahim's army in the Morea (1825–1828)
d.link_event('E05743', EGY, 'party', '', source=SRCE)   # Navarino: the Egyptian fleet destroyed (1827)
d.link_event('E03459', MAM, 'party', '', source=SRCM)   # Zahir al-Umar's campaign of 1771: Abu al-Dhahab's army in Syria
d.link_event('E03460', MAM, 'party', '', source=SRCM)   # Siege of Acre (1775): Abu al-Dhahab's campaign, his death
# Mamluk Egypt
ev('Election of Ali Bey as shaykh al-balad', '阿里贝伊当选谢赫·巴拉德', 'evt.succession', 1760, 1760, [(MAM, 'party', ST_)],
   'In the absence of Ali Bey al-Ghazzawi on the pilgrimage, the council of beys chose Ali Bey of Ibrahim Kâhya\'s household as head of the country.',
   '阿里贝伊·加扎维赴朝觐期间，贝伊议会推选易卜拉欣·卡赫亚家族之阿里贝伊为国之首领。', SRCM)
ev('Ali Bey\'s expulsion of the Ottoman governor', '阿里贝伊驱逐奥斯曼总督', 'evt.revolt', 1768, 1769, [(MAM, 'party', PH_), (OTT, 'affected', '')],
   'Ali Bey ousted the pasha Rakım Mehmed (November 1768), stopped the tribute and in 1769 had coins struck and the Friday prayer said in his own name.',
   '阿里贝伊逐帕夏拉克姆·穆罕默德（1768年11月），停贡，1769年以己名铸币并于聚礼中颂其名。', SRCM)
ev('Ali Bey\'s conquest of the Hejaz', '阿里贝伊征服汉志', 'evt.invasion', 1770, 1770, [(MAM, 'party', ''), (MEC, 'affected', '')],
   'Egyptian forces took Jeddah and Mecca, where Ali Bey installed a sharif who proclaimed him sultan of Egypt and khan of the two seas.',
   '埃及军取吉达与麦加，阿里贝伊立一谢里夫，后者宣布其为埃及苏丹与两海之汗。', SRCM)
ev('Abu al-Dhahab\'s revolt against Ali Bey', '阿布·扎哈卜叛阿里贝伊', 'evt.revolt', 1772, 1773, [(MAM, 'party', PH_)],
   'Abu al-Dhahab abandoned Syria, marched on Cairo (April 1772) and defeated Ali Bey at Salihiyya (April 1773); Ali Bey died a prisoner.',
   '阿布·扎哈卜弃叙利亚而进军开罗（1772年4月），于萨利希耶败阿里贝伊（1773年4月）；阿里贝伊被俘而死。', SRCM)
ev('Ottoman expedition to Egypt (1786–1787)', '奥斯曼远征埃及（1786—1787年）', 'evt.invasion', 1786, 1787, [(MAM, 'affected', PH_), (OTT, 'party', '')],
   'Cezayirli Gazi Hasan Pasha landed at Alexandria, entered Cairo (1 August 1786), drove Ibrahim and Murad into Upper Egypt and made Ismail Bey shaykh al-balad.',
   '杰扎伊尔利·加齐·哈桑帕夏于亚历山大登陆，入开罗（1786年8月1日），逐易卜拉欣与穆拉德于上埃及，立伊斯梅尔贝伊为谢赫·巴拉德。', SRCM, certainty=C)
ev('Plague of 1791 in Egypt', '1791年埃及瘟疫', 'evt.epidemic', 1791, 1791, [(MAM, 'affected', PH_)],
   'A plague in Cairo killed Ismail Bey and most of his household; Ibrahim and Murad were recalled to govern.', '开罗瘟疫致伊斯梅尔贝伊及其家族多人死亡；易卜拉欣与穆拉德被召回执政。', SRCM)
ev('French invasion of Egypt', '法国入侵埃及', 'evt.invasion', 1798, 1801, [(MAM, 'affected', EN_), (FR1, 'party', ''), (OTT, 'party', ''), (GBR, 'party', '')],
   'Bonaparte landed at Alexandria (1 July 1798) and defeated the beys at the Pyramids (21 July); the French held Egypt until the Anglo-Ottoman campaign forced them out (1801).',
   '波拿巴于亚历山大登陆（1798年7月1日），于金字塔之战败诸贝伊（7月21日）；法军据埃及至英奥联军迫其撤离（1801年）。', SRCM, certainty=C, wikidata='Q253684')
# Egypt under the Muhammad Ali dynasty
ev('Muhammad Ali\'s appointment as wali of Egypt', '穆罕默德·阿里受任埃及瓦利', 'evt.succession', 1805, 1805, [(EGY, 'party', ST_), (OTT, 'affected', '')],
   'The ulama and notables of Cairo deposed Khurshid Pasha and chose Muhammad Ali (May 1805); the sultan confirmed him by firman (July 1805).',
   '开罗乌莱玛与显贵废胡尔希德帕夏而推穆罕默德·阿里（1805年5月）；苏丹以敕令确认之（1805年7月）。', SRCE, certainty=C)
ev('Massacre of the Mamluks (1811)', '屠杀马穆鲁克（1811年）', 'evt.mass_atrocity', 1811, 1811, [(EGY, 'party', '')],
   'Muhammad Ali had the mamluk beys killed in the Cairo Citadel (1 March 1811) and their households hunted down in the provinces.',
   '穆罕默德·阿里于开罗城堡屠杀马穆鲁克诸贝伊（1811年3月1日），并于各省追剿其家族。', SRCE, certainty=C)
ev('Turco-Egyptian conquest of the Sudan', '土埃征服苏丹', 'evt.invasion', 1820, 1824,
   [(EGY, 'party', PH_), (FUN, 'affected', EN_), (DAR, 'affected', PH_), (TAQ, 'affected', PH_)],
   'Ismail Pasha\'s army took Dongola and the Shaigiya (1820), received Badi VII\'s submission at Sennar (14 June 1821), and the Defterdar took Kordofan from '
   'Darfur (August 1821); the Ja\'aliyyin revolt (1822) was crushed; three expeditions failed against Taqali.',
   '伊斯梅尔帕夏之军取栋古拉与沙伊吉亚（1820年），于森纳尔受巴迪七世之降（1821年6月14日），德夫特尔达尔自达尔富尔手中取科尔多凡（1821年8月）；贾阿林人起事'
   '（1822年）被镇压；对塔卡利之三次远征失利。', SRCF, certainty=C, wikidata='Q28162775')
ev('Egyptian–Ottoman War (1831–1833)', '埃及—奥斯曼战争（1831—1833年）', 'evt.war', 1831, 1833, [(EGY, 'party', ''), (OTT, 'party', '')],
   'Ibrahim Pasha conquered Syria, defeated the Ottoman army at Konya (1832) and won Syria and Adana at Kütahya (1833).',
   '易卜拉欣帕夏征服叙利亚，于科尼亚败奥斯曼军（1832年），并于屈塔希亚和约中获叙利亚与阿达纳（1833年）。', SRCE, certainty=C)
ev('Egyptian–Ottoman War (1839–1841)', '埃及—奥斯曼战争（1839—1841年）', 'evt.war', 1839, 1841, [(EGY, 'party', PH_), (OTT, 'party', ''), (GBR, 'party', '')],
   'Ibrahim defeated the Ottomans at Nezib (1839); the European intervention forced Egypt out of Syria, and the firman of 1841 granted the house hereditary rule of Egypt.',
   '易卜拉欣于内济卜败奥斯曼军（1839年）；欧洲干预迫埃及撤出叙利亚，1841年敕令予其家族世袭统治埃及。', SRCE, certainty=C)
ev('Khedival firman of 1867', '1867年赫迪夫敕令', 'evt.reform', 1867, 1867, [(EGY, 'party', ''), (OTT, 'affected', '')],
   'Sultan Abdülaziz granted Isma\'il the title of khedive (8 June 1867), after changing the succession to primogeniture in his line (1866).',
   '苏丹阿卜杜勒-阿齐兹授伊斯梅尔赫迪夫之衔（1867年6月8日），此前已将继承改为其一系之长子继承（1866年）。', SRCE, certainty=C)
ev('Ethiopian–Egyptian War', '埃塞俄比亚—埃及战争', 'evt.war', 1874, 1876, [(EGY, 'party', ''), (ETH, 'party', '')],
   'Egyptian armies invading the Ethiopian highlands were destroyed at Gundet (1875) and Gura (1876).', '入侵埃塞俄比亚高原之埃及军于贡德特（1875年）与古拉（1876年）被歼。', SRCE, certainty=C)
ev('Egyptian bankruptcy and the Dual Control', '埃及破产与双重监管', 'evt.economic_crisis', 1876, 1876, [(EGY, 'affected', '')],
   'Egypt suspended payments on its debt; the Caisse de la Dette and the Anglo-French Dual Control took charge of its finances.', '埃及暂停偿债；公债局与英法双重监管接管其财政。', SRCE, certainty=C)
ev('Formation of Nubar\'s ministry', '努巴尔内阁之组成', 'evt.reform', 1878, 1878, [(EGY, 'party', PH_)],
   'Isma\'il accepted a responsible council of ministers under Nubar Pasha with British and French ministers (28 August 1878).', '伊斯梅尔接受努巴尔帕夏领导、有英法大臣之负责内阁（1878年8月28日）。', SRCE, certainty=C)
ev('Urabi revolt', '奥拉比起事', 'evt.revolt', 1879, 1882, [(EGY, 'party', '')],
   'Army officers under Ahmed Urabi forced a nationalist ministry and the organic law (1881–1882) and held Cairo against the khedive (July–September 1882).',
   '艾哈迈德·奥拉比领导之军官迫成民族主义内阁与组织法（1881—1882年），并据开罗对抗赫迪夫（1882年7—9月）。', SRCE, certainty=C, wikidata='Q2143253')
ev('Anglo-Egyptian War (1882)', '英埃战争（1882年）', 'evt.invasion', 1882, 1882, [(EGY, 'affected', EN_), (GBR, 'party', '')],
   'British forces bombarded Alexandria (11 July), defeated Urabi at Tel el-Kebir (13 September) and occupied Cairo (14 September 1882).',
   '英军炮击亚历山大（7月11日），于泰勒凯比尔败奥拉比（9月13日），占领开罗（1882年9月14日）。', SRCE, certainty=C, wikidata='Q616939')
ev('Egyptian conquest of Darfur', '埃及征服达尔富尔', 'evt.invasion', 1874, 1874, [(DAR, 'affected', EN_), (EGY, 'party', '')],
   'Al-Zubayr Rahma Mansur defeated and killed Sultan Ibrahim at Manawashi (24 October 1874); Darfur was made an Egyptian province.',
   '祖拜尔·拉赫马·曼苏尔于马纳瓦希败杀苏丹易卜拉欣（1874年10月24日）；达尔富尔成为埃及之省。', SRCD, certainty=C)
# the Funj Sultanate
ev('Foundation of Sennar', '森纳尔之建立', 'evt.unification', 1504, 1504, [(FUN, 'party', ST_)],
   'Amara Dunqas and the Funj, allied with the Abdallab of Abdallah Jamma, founded the sultanate at Sennar on the Blue Nile (the traditional date).',
   '阿马拉·敦卡斯与丰吉人联合阿卜杜拉·贾马之阿卜杜拉卜，于青尼罗河畔森纳尔建苏丹国（传统年代）。', SRCF, sp=CI)
ev('Revolt of Ajib', '阿吉卜之叛', 'evt.revolt', 1606, 1612, [(FUN, 'party', PH_)],
   'The Abdallab shaykh Ajib rose against the Funj sultans and was killed at Karkoj by Adlan I (1611/12); the Abdallab kept their northern vicegerency.',
   '阿卜杜拉卜谢赫阿吉卜起而反抗丰吉苏丹，为阿德兰一世杀于卡尔科吉（1611/12年）；阿卜杜拉卜保有其北方副王之位。', SRCF)
ev('Funj conquest of Fazughli', '丰吉征服法祖格利', 'evt.invasion', 1685, 1685, [(FUN, 'party', '')],
   'Sennar annexed the kingdom of Fazughli on the upper Blue Nile and made it a province.', '森纳尔吞并青尼罗河上游之法祖格利王国，设为省。', SRCF)
ev('Deposition of Unsa III', '乌恩萨三世被废', 'evt.coup', 1718, 1720, [(FUN, 'party', PH_)],
   'The Funj aristocracy deposed Unsa III and raised Nul, a kinsman who founded a new line; royal matrilineal succession was abandoned.',
   '丰吉贵族废乌恩萨三世而立其族人努勒，后者开创新支；王室母系继承遂废。', SRCF)
ev('Battle of the Dinder (1744)', '丁德尔河之战（1744年）', 'evt.battle', 1744, 1744, [(FUN, 'party', ''), (ETH, 'party', '')],
   'Badi IV\'s army defeated the invading army of the Ethiopian emperor Iyasu II on the Dinder.', '巴迪四世之军于丁德尔河击败埃塞俄比亚皇帝伊雅苏二世之入侵军。', SRCF)
ev('Hamaj seizure of Sennar', '哈马吉夺取森纳尔', 'evt.coup', 1762, 1762, [(FUN, 'party', PH_)],
   'Muhammad Abu Likaylik and the Funj army of Kordofan deposed Badi IV at Alays and entered Sennar (27 March 1762), installing his son Nasir.',
   '穆罕默德·阿布·利凯利克与科尔多凡之丰吉军于阿莱斯废巴迪四世，入森纳尔（1762年3月27日），立其子纳西尔。', SRCF, certainty=C)
ev('Battle of Taras', '塔拉斯之战', 'evt.battle', 1785, 1785, [(FUN, 'party', '')],
   'The regent Rajab was killed fighting the forces of Sultan Adlan II (November 1785), who briefly restored the sultan\'s power.',
   '摄政拉贾卜与苏丹阿德兰二世之军交战阵亡（1785年11月），后者短暂恢复苏丹之权。', SRCF)
ev('Darfur conquest of Kordofan', '达尔富尔征服科尔多凡', 'evt.invasion', 1785, 1786, [(DAR, 'party', ''), (FUN, 'affected', '')],
   'Sultan Tayrab\'s army drove the Musabba\'at sultan Hashim from Kordofan and annexed it to Darfur.', '苏丹泰拉卜之军逐穆萨巴阿特苏丹哈希姆出科尔多凡并将其并入达尔富尔。', SRCD)
ev('Hamaj restoration of 1788', '1788年哈马吉复辟', 'evt.restoration', 1788, 1788, [(FUN, 'party', PH_)],
   'The regent Nasir wad Muhammad defeated Adlan II and restored the Hamaj regency; Adlan died soon after.', '摄政纳西尔·瓦德·穆罕默德击败阿德兰二世，恢复哈马吉摄政；阿德兰旋卒。', SRCF)
# Darfur, the Tunjur, Taqali
ev('Keira accession in Darfur', '凯拉于达尔富尔登位', 'evt.succession', 1650, 1650, [(DAR, 'party', ST_), (TJR, 'affected', EN_)],
   'Sulayman Solong of the Keira took the kingship of Darfur from the Tunjur and made Islam the state cult (dated by generations; Stewart and Nachtigal earlier).',
   '凯拉之苏莱曼·索隆自通朱尔取达尔富尔王位，立伊斯兰教为国教（按世代推定；斯图尔特与纳赫蒂加尔作更早）。', SRCD, sp=CI, certainty=DI)
ev('Darfur–Wadai war (c. 1739)', '达尔富尔—瓦代战争（约1739年）', 'evt.war', 1739, 1739, [(DAR, 'party', ''), (WAD, 'party', '')],
   'Umar Lel invaded Wadai and was captured when his army deserted him in the final battle.', '欧麦尔·莱勒入侵瓦代，于决战中为其军所弃而被俘。', SRCD, sp=CI)
ev('Restoration of the Sultanate of Darfur', '达尔富尔苏丹国之复建', 'evt.restoration', 1898, 1898, [(DAR, 'party', ST_)],
   'Ali Dinar left Omdurman after the battle and re-established the Keira sultanate at El Fasher.', '恩图曼之战后阿里·迪纳尔离开恩图曼，于法希尔复建凯拉苏丹国。', SRCD, certainty=C)
ev('Anglo-Egyptian invasion of Darfur', '英埃入侵达尔富尔', 'evt.invasion', 1916, 1916, [(DAR, 'affected', EN_), (GBR, 'party', '')],
   'An Anglo-Egyptian force defeated Ali Dinar at Beringia and occupied El Fasher (23 May 1916); Ali Dinar was killed on 6 November.',
   '英埃军于贝林吉亚败阿里·迪纳尔，占领法希尔（1916年5月23日）；阿里·迪纳尔于11月6日被杀。', SRCD, certainty=C)
ev('Maba revolt in Wadai', '瓦代之马巴人起事', 'evt.revolt', 1635, 1635, [(TJR, 'affected', PH_), (WAD, 'party', '')],
   'Abd al-Karim led the Maba against the Tunjur rulers of Wadai and founded his own sultanate.', '阿卜杜勒·卡里姆率马巴人反抗瓦代之通朱尔统治者，自建苏丹国。', SRCT, sp=CI)
ev('Foundation of the Kingdom of Taqali', '塔卡利王国之建立', 'evt.unification', 1750, 1750, [(TAQ, 'party', ST_)],
   'Muhammad wad Jayli united the Taqali massif into a kingdom while Sennar declined.', '森纳尔衰落之际，穆罕默德·瓦德·杰伊利统一塔卡利山块为王国。', SRCF, sp=CI)
ev('Mahdist conquest of Taqali', '马赫迪军征服塔卡利', 'evt.invasion', 1884, 1884, [(TAQ, 'affected', EN_), (MAH, 'party', '')],
   'A Mahdist army captured Makk Adam (14 July 1884), who died in captivity; risings continued under his sons.', '马赫迪军俘马克亚当（1884年7月14日），其死于囚中；其诸子继续起事。', SRCF, certainty=C)
# the Mahdist State
ev('Siege of El Obeid', '欧拜伊德之围', 'evt.siege', 1882, 1883, [(MAH, 'party', ST_)],
   'The Mahdi\'s Ansar besieged El Obeid from September 1882; the garrison surrendered (January 1883) and the town became the Mahdist capital.',
   '马赫迪之辅士自1882年9月围欧拜伊德；守军于1883年1月投降，该城成为马赫迪国都城。', SRCF, certainty=C)
ev('Battle of Shaykan', '希坎之战', 'evt.battle', 1883, 1883, [(MAH, 'party', '')],
   'The Mahdists destroyed Hicks Pasha\'s Egyptian army near El Obeid (November 1883).', '马赫迪军于欧拜伊德附近歼灭希克斯帕夏之埃及军（1883年11月）。', SRCF, certainty=C, wikidata='Q478597')
ev('Siege of Khartoum', '喀土穆之围', 'evt.siege', 1884, 1885, [(MAH, 'party', '')],
   'The Mahdists besieged Gordon in Khartoum from March 1884 and stormed it (26 January 1885).', '马赫迪军自1884年3月围戈登于喀土穆，并于1885年1月26日攻陷之。', SRCF, certainty=C, wikidata='Q815159')
ev('Death of the Mahdi', '马赫迪之死', 'evt.succession', 1885, 1885, [(MAH, 'party', PH_)],
   'Muhammad Ahmad died at Omdurman (22 June 1885) and the Khalifa Abdallahi succeeded him.', '穆罕默德·艾哈迈德卒于恩图曼（1885年6月22日），哈里发阿卜杜拉希继之。', SRCF, certainty=C)
ev('Battle of Gallabat', '加拉巴特之战', 'evt.battle', 1889, 1889, [(MAH, 'party', ''), (ETH, 'party', '')],
   'The Ethiopian emperor Yohannes IV was killed attacking the Mahdist army at Gallabat (March 1889).', '埃塞俄比亚皇帝约翰尼斯四世于加拉巴特进攻马赫迪军时阵亡（1889年3月）。', SRCF, certainty=C)
ev('Battle of Omdurman', '恩图曼之战', 'evt.battle', 1898, 1898, [(MAH, 'party', PH_), (GBR, 'party', '')],
   'Kitchener\'s Anglo-Egyptian army destroyed the Khalifa\'s army before Omdurman (2 September 1898).', '基奇纳之英埃军于恩图曼城下歼灭哈里发之军（1898年9月2日）。', SRCF, certainty=C, wikidata='Q1137302')
ev('Battle of Umm Diwaykarat', '乌姆迪瓦伊卡拉特之战', 'evt.battle', 1899, 1899, [(MAH, 'affected', EN_), (GBR, 'party', '')],
   'Wingate\'s column caught the Khalifa in Kordofan; Abdallahi was killed with his commanders (24 November 1899).', '温盖特之纵队于科尔多凡追及哈里发；阿卜杜拉希与其诸将战死（1899年11月24日）。', SRCF, certainty=C, wikidata='Q476402')

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='Ottoman Egypt under the pashas and the Faqari and Qasimi beys (1517–1760)', name_zh='帕夏与法卡里、卡西米诸贝伊治下之奥斯曼埃及（1517—1760年）',
  start=1517, end=1760, outcome='i5_v1', related_polity_id=OTT, source=SRCM,
  reason_en='Tested (S294 D1 a, S284 C072, R1 a): after the conquest of 1517 Egypt was governed by pashas appointed and rotated by the Porte; from the 17th '
  'century the mamluk beys of the Faqari and Qasimi factions held the treasury, the provinces and the offices of amir al-hajj and shaykh al-balad and deposed '
  'many governors (Ridwan Bey al-Faqari dominant 1631–1656; thirty-four governors deposed 1688–1755), but power passed between rival factions by war and '
  'murder rather than within one household by its own process for about 25 years, and the Porte\'s pasha still governed between the factions\' struggles. '
  'Ibrahim Kâhya\'s duumvirate (1748–1754) and the shaykhs of 1754–1760 begin the household\'s ascendancy counted from 1760 (V1)',
  reason_zh='检验（S294 D1 a，S284 C072，R1 a）：1517年征服后埃及由奥斯曼任命并轮换之帕夏治理；17世纪起法卡里与卡西米两派之马穆鲁克贝伊掌财库、诸省及朝觐长官与'
  '谢赫·巴拉德之职，屡废总督（法卡里派之里德万贝伊1631—1656年当权；1688—1755年废总督三十四人），然权力经战争与谋杀于对立派系间转移，而非在一家族内依其'
  '自身程序传递约25年，派系争斗之间帕夏仍理政。易卜拉欣·卡赫亚之二头执政（1748—1754年）与1754—1760年诸谢赫为家族崛起之始，政权自1760年起算（V1）')
X(name_en='Egypt between the French evacuation and Muhammad Ali (1801–1805)', name_zh='法军撤离至穆罕默德·阿里之间之埃及（1801—1805年）', start=1801, end=1805,
  outcome='i5_v1', related_polity_id=OTT, source=SRCE,
  reason_en='Tested (S294): after the French left, the Porte appointed governors (Hüsrev, Ali Jazairli, Khurshid) while the mamluk beys under Osman Bardisi '
  'and Muhammad al-Alfi and the Albanian corps under Muhammad Ali fought for Cairo; Bardisi and Ibrahim Bey held Cairo with the Albanians from 1803 to March '
  '1804 (WorldStatesmen: Bardisi acting governor), about a year, without a household succession. The Porte\'s confirmation of Muhammad Ali (1805) starts P00924 (V1)',
  reason_zh='检验（S294）：法军撤离后奥斯曼任命总督（胡斯雷夫、阿里·杰扎伊尔利、胡尔希德），而奥斯曼·巴尔迪西与穆罕默德·阿尔菲所领之马穆鲁克贝伊与穆罕默德·阿里'
  '所领之阿尔巴尼亚军争夺开罗；巴尔迪西与易卜拉欣贝伊借阿尔巴尼亚军自1803年至1804年3月据开罗（WorldStatesmen：巴尔迪西为代理总督），约一年，无家族继承。奥斯曼'
  '确认穆罕默德·阿里（1805年）为P00924之始（V1）')
X(name_en='Shaigiya confederation (c. 1690–1820)', name_zh='沙伊吉亚联盟（约1690—1820年）', start=1690, end=1820, outcome='defer', related_polity_id=FUN, source=SRCF,
  start_precision=CI,
  reason_en='Tested (S294, S284 C068): the Shaigiya threw off Abdallab and Funj rule around 1690 and raided from Dongola to Shendi until the Turco-Egyptian '
  'conquest (Korti, 1820), but they were ruled by two meks at once (Jawish and Zubayr in Burckhardt\'s day, of the Hannik and Kajbar sections), and no '
  'succession of their meks is dated in the sources read: whether a common government acted for the confederation (I1) is not settled. Deferred',
  reason_zh='检验（S294，S284 C068）：沙伊吉亚约1690年脱离阿卜杜拉卜与丰吉之统治，自栋古拉至申迪劫掠，至土埃征服（库尔提，1820年），然同时由两位梅克统治（布尔克哈特时'
  '为贾维什与祖拜尔，分属汉尼克与卡杰巴尔两支），所读资料未载其梅克之纪年世系：联盟是否有代其行事之共同政府（I1）未定。暂缓')
X(name_en='Musabba\'at sultanate of Kordofan (c. 1730–1785)', name_zh='科尔多凡之穆萨巴阿特苏丹国（约1730—1785年）', start=1730, end=1785, outcome='defer', related_polity_id=DAR,
  source=SRCD, start_precision=CI,
  reason_en='Tested (S294, S284 C068): exiled Keira under Tunsam\'s line ruled parts of Kordofan (Isawi c. 1734–1751, Hashim c. 1775–1782 in WorldStatesmen) '
  'between Funj and Darfur conquests (Sennar\'s rule restored 1755–c. 1775 and 1782–1785); the independent years are short, broken and dated only "c.". Deferred '
  'until a dated account of the Musabba\'at is read',
  reason_zh='检验（S294，S284 C068）：通萨姆一支之流亡凯拉于丰吉与达尔富尔征服之间统治科尔多凡部分地区（WorldStatesmen：伊萨维约1734—1751年、哈希姆约1775—1782年）'
  '（森纳尔统治于1755—约1775年及1782—1785年恢复）；独立年代短而断续，且仅有约数。待读到穆萨巴阿特之纪年记述前暂缓')
X(name_en='Kingdom of Fazughli (c. 1500–1685)', name_zh='法祖格利王国（约1500—1685年）', start=1500, end=1685, outcome='i4', related_polity_id=FUN, source=SRCF,
  start_precision=CI,
  reason_en='Tested (S294, S284 C068): oral traditions make Fazughli on the upper Blue Nile a refuge of the Alodian kings after the fall of Soba, a buffer '
  'between Sennar and Ethiopia until the Funj conquest (1685); no ruler of it is named or dated in the sources read (the Jebel Mahadid tradition is '
  'archaeological) (I4)',
  reason_zh='检验（S294，S284 C068）：口传以青尼罗河上游之法祖格利为索巴陷落后阿勒瓦诸王之避难地，为森纳尔与埃塞俄比亚之间之缓冲，至丰吉征服（1685年）；所读资料'
  '未载其任何统治者之名与年代（杰贝勒马哈迪德传统属考古）（I4）')
X(name_en='Masalit Sultanate (1884–1921)', name_zh='马萨利特苏丹国（1884—1921年）', start=1884, end=1921, outcome='defer', related_polity_id=WAD, source=SRCD,
  reason_en='Tested (S294 D7 a, S284 C083): Hajjam Hasab Allah united the Masalit after 1874 and Ismail Abd al-Nabi founded the sultanate (1883/84); his '
  'successors fought the Mahdists, Wadai, Ali Dinar (1903–1908) and France (Dorothé, 1910) before accepting the Anglo-Egyptian Sudan (1919–1922) (Kapteijns '
  '1985). The sources read disagree on the reigns (WorldStatesmen: Abu Bakr to 1907; enwiki: the sultan killed by Ali Dinar in 1903) and on the years of '
  'vassalage to Wadai and Darfur. Deferred, to be re-tested with Wadai and the border sultanates in G14',
  reason_zh='检验（S294 D7 a，S284 C083）：哈贾姆·哈萨布·安拉于1874年后统一马萨利特，伊斯梅尔·阿卜杜勒-纳比建苏丹国（1883/84年）；其继任者与马赫迪军、瓦代、阿里·'
  '迪纳尔（1903—1908年）及法国（多罗泰，1910年）交战，后接受英埃苏丹（1919—1922年）（卡普泰因斯1985年）。所读资料于在位年代（WorldStatesmen：阿布·巴克尔至'
  '1907年；英文维基：苏丹于1903年为阿里·迪纳尔所杀）及臣属瓦代与达尔富尔之年代互异。暂缓，于G14与瓦代及边境诸苏丹国一并重检')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (MAM, OTT, 'vassal_of', 1760, 1798, PR, 'Nominal Ottoman suzerainty: the Porte\'s pasha kept a ceremonial place; Ali Bey stopped the tribute 1768–1772', '名义奥斯曼宗主权：奥斯曼帕夏保有礼仪地位；阿里贝伊于1768—1772年停贡'),
        (EGY, OTT, 'vassal_of', 1805, 1882, PR, 'Nominal Ottoman suzerainty: investiture by firman and the annual tribute', '名义奥斯曼宗主权：敕令册封与年贡'),
        (FUN, EGY, 'merged_into', 1821, '', C, 'Badi VII\'s submission to Ismail Pasha; the Turco-Egyptian Sudan', '巴迪七世向伊斯梅尔帕夏投降；土埃苏丹'),
        (DAR, EGY, 'merged_into', 1874, '', C, 'Darfur an Egyptian province after Manawashi', '马纳瓦希之战后达尔富尔为埃及之省'),
        (DAR, GBR, 'vassal_of', 1899, 1915, PR, 'Ali Dinar\'s annual tribute to the Anglo-Egyptian Sudan until his declaration for the Ottomans', '阿里·迪纳尔向英埃苏丹之年贡，至其宣布归附奥斯曼'),
        (TJR, DAR, 'succeeded_by', 1650, '', PR, 'The Keira took the kingship of Darfur from the Tunjur', '凯拉自通朱尔取达尔富尔王位'),
        (TAQ, FUN, 'vassal_of', 1750, 1821, PR, 'Annual payments to Sennar', '向森纳尔之年贡'),
        (TAQ, EGY, 'vassal_of', 1821, 1882, PR, 'A nominal tax to the Turco-Egyptian Sudan', '向土埃苏丹之名义税赋'),
        (TAQ, MAH, 'merged_into', 1884, '', C, 'The Mahdist capture of Makk Adam', '马赫迪军俘马克亚当')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Ottoman Egypt (1517–1760)', '奥斯曼埃及（1517—1760年）', 'colony', 1517, 1760, OTT, MSS, 'EGY', C,
         'Egypt as an Ottoman eyalet under pashas appointed by the Porte, with the mamluk beys of the Faqari and Qasimi factions in the provincial offices, until the '
         'Qazdağlı beylicate (1760; P02256). Recorded i5_v1 (this batch).', '奥斯曼之埃及省，由奥斯曼任命之帕夏治理，法卡里与卡西米两派马穆鲁克贝伊任省级要职，至卡兹达勒贝伊'
         '政权（1760年；P02256）。记为i5_v1（本批）。', SRCM),
        ('French Egypt (1798–1801)', '法属埃及（1798—1801年）', 'military_occupation', 1798, 1801, FR1, MAM, 'EGY', C,
         'Egypt under the French army of Bonaparte, Kléber and Menou, with a council of notables (diwan) in Cairo and Murad Bey as Kléber\'s governor of Upper Egypt '
         '(1800–1801), until the capitulations of Cairo and Alexandria (1801; X1178).', '波拿巴、克莱贝尔与梅努之法军治下之埃及，开罗设显贵议会，穆拉德贝伊为克莱贝尔之上埃及'
         '总督（1800—1801年），至开罗与亚历山大投降（1801年；X1178）。', SRCM),
        ('Ottoman Egypt (1801–1805)', '奥斯曼埃及（1801—1805年）', 'colony', 1801, 1805, OTT, MAM, 'EGY', PR,
         'Egypt under the Porte\'s governors after the French evacuation, contested by the mamluk beys and the Albanian corps, until Muhammad Ali\'s appointment '
         '(1805; P00924). Recorded i5_v1 (this batch).', '法军撤离后奥斯曼总督治下之埃及，马穆鲁克贝伊与阿尔巴尼亚军相争，至穆罕默德·阿里受任（1805年；P00924）。记为i5_v1（本批）。', SRCE),
        ('Egyptian Crete (1830–1840)', '埃及之克里特（1830—1840年）', 'colony', 1830, 1840, EGY, '', 'GRC', C,
         'Crete granted to Muhammad Ali for his part in the Greek war (1830), returned to direct Ottoman rule under the settlement of 1840.',
         '克里特因穆罕默德·阿里参与希腊之战而授予之（1830年），依1840年之安排归还奥斯曼直辖。', SRCE),
        ('Egyptian Syria (1831–1840)', '埃及之叙利亚（1831—1840年）', 'colony', 1831, 1840, EGY, '', 'SYR;LBN;ISR;PSE;JOR;TUR', C,
         'Syria, Palestine and Adana under Ibrahim Pasha after the conquest of 1831–1832 (recognised at Kütahya, 1833), until the European intervention of 1840 (X1176).',
         '1831—1832年征服后易卜拉欣帕夏治下之叙利亚、巴勒斯坦与阿达纳（1833年屈塔希亚承认），至1840年欧洲干预（X1176）。', SRCE),
        ('Turco-Egyptian Sudan (1821–1882)', '土埃苏丹（1821—1882年）', 'colony', 1821, 1882, EGY, FUN, 'SDN;SSD', C,
         'The Sudan under governors-general appointed from Cairo (the Turkiyya), from the conquest of Sennar to the British occupation of Egypt (X1176); the '
         'administration continued under the occupied Khedivate until the fall of Khartoum (1885).', '开罗所派总督治下之苏丹（土耳其统治期），自征服森纳尔至英国占领埃及'
         '（X1176）；其行政于被占领之赫迪夫国下延续至喀土穆陷落（1885年）。', SRCF),
        ('Egyptian Darfur (1874–1882)', '埃及之达尔富尔（1874—1882年）', 'colony', 1874, 1882, EGY, DAR, 'SDN', C,
         'Darfur as an Egyptian province after Manawashi, under Hassan Hilmi and Slatin, with Keira pretenders in revolt, continuing under the occupied Khedivate '
         'until the Mahdist conquest (1883).', '马纳瓦希之战后为埃及之省之达尔富尔，由哈桑·希勒米与斯拉廷治理，凯拉觊觎者起事，于被占领之赫迪夫国下延续至马赫迪军征服（1883年）。', SRCD)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); no flag (§7c)
for pid_, name, rel_, q, nen, nzh in [
        (EGY, 'Muhammad Ali dynasty', 'same', 'Q3057606', 'Snapshots 1805 to 1865 (1.8 thousand km² for 1805–1810, a drawing error; 604.6 for 1811–1821, 1643.4 with the Sudan, 2313.6 '
         'with Syria 1834–1839, 1834.7 from 1848); continued as "Khedivate of Egypt"; the data has 1805–1882 (date_check)', '快照1805—1865年（1805—1810年作1.8千平方公里，系绘图之误；'
         '1811—1821年604.6，兼苏丹1643.4，1834—1839年兼叙利亚2313.6，1848年起1834.7）；其后为“埃及赫迪夫国”；本数据为1805—1882年（date_check）'),
        (EGY, 'Khedivate of Egypt', 'same', 'Q127861', 'Snapshots 1866 to 1884 (1834.7, then 3002.7 from 1877); the data ends the polity in 1882 (date_check)', '快照1866—1884年（1834.7，1877年起3002.7）；本数据政权止于1882年（date_check）'),
        (FUN, 'Funj Sultanate', 'same', 'Q1475713', 'Snapshots 1507 to 1821 (626.2–630.3 thousand km², unchanged after the losses of the later 18th century); the data has 1504–1821 (date_check)', '快照1507—1821年（62.62万—63.03万平方公里，18世纪后期之失地未反映）；本数据为1504—1821年（date_check）'),
        (DAR, 'Sultanate of Darfur', 'same', 'Q1474791', 'Snapshots 1609 to 1876 (294.0–296.6 thousand km², Kordofan not drawn); the data has c. 1650–1874 and 1898–1916 (date_check)', '快照1609—1876年（29.40万—29.66万平方公里，未绘科尔多凡）；本数据为约1650—1874与1898—1916年（date_check）'),
        (MAH, 'Mahdist State', 'same', 'Q3125368', 'Snapshots 1890 to 1899 (2327.4 to 2242.2 thousand km²); 1883–1889 not drawn; the data has 1883–1899 (date_check)', '快照1890—1899年（232.74万至224.22万平方公里）；1883—1889年未绘；本数据为1883—1899年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the Ottoman Maghreb phases graded in S293 and the Mamluk Sultanate phases graded in S290.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
NT = g('C', 'Nile-valley farming and building.', '尼罗河谷之农耕与营建。')
ST = g('C', 'Savanna farming, herding and building.', '草原农牧与营建。')
RT = {
  EGY: [CC(g('B', 'State monopolies and cotton begun.', '国家专卖与棉花种植之始。'), g('B', 'Destroyed the mamluks; won in Arabia.', '消灭马穆鲁克；胜于阿拉伯。'), OR, g('B', 'Factories, canals and arsenals.', '工厂、运河与兵工厂。'),
           g('B', 'Centralised the state after the beys.', '贝伊之后集权于国家。'), g('C', 'Corvée and conscription.', '徭役与征兵。')),
        CC(g('A', 'Long-staple cotton and a state economy.', '长绒棉与国家经济。'), g('A', 'Conquered the Sudan and Syria; beat the Ottomans.', '征服苏丹与叙利亚；败奥斯曼。'), g('B', 'Schools, missions abroad and the Bulaq press.', '学校、出国使团与布拉克印刷所。'),
           g('A', 'Arsenals, a modern fleet and factories.', '兵工厂、新式舰队与工厂。'), g('B', 'A centralised bureaucracy.', '集权之官僚体系。'), g('C', 'Conscription and forced labour.', '征兵与强迫劳动。')),
        CC(g('B', 'Railways and the Suez concession.', '铁路与苏伊士特许。'), g('C', 'The army reduced after 1841.', '1841年后军队裁减。'), OR, g('B', 'The Alexandria–Cairo railway.', '亚历山大—开罗铁路。'),
           g('B', 'Hereditary rule settled by firman.', '敕令确立世袭统治。'), g('B', 'Private land ownership extended.', '扩大私有土地。')),
        CC(g('B', 'Cotton boom, then bankruptcy.', '棉花繁荣，继而破产。'), g('C', 'Expanded in Africa; beaten by Ethiopia.', '扩张于非洲；败于埃塞俄比亚。'), g('B', 'Opera, museums and schools.', '歌剧院、博物馆与学校。'),
           g('A', 'The Suez Canal and telegraphs.', '苏伊士运河与电报。'), g('C', 'Absolutism ending in foreign control.', '专制终致外国监管。'), g('C', 'Heavy taxation of the peasants.', '农民赋税沉重。')),
        CC(g('D', 'Debt control by the powers.', '列强监管债务。'), g('D', 'Defeated at Tel el-Kebir.', '败于泰勒凯比尔。'), g('B', 'A nationalist press.', '民族主义报刊。'), OR,
           g('C', 'Ministries changed under pressure.', '内阁于压力下更迭。'), g('C', 'Unrest and the Alexandria riots.', '动荡与亚历山大骚乱。'))],
  FUN: [CC(g('C', 'Gold and slave trade with Egypt.', '与埃及之黄金与奴隶贸易。'), g('B', 'Conquered the north to Dongola.', '北征至栋古拉。'), L('an early sultanate.', '一早期苏丹国。'), ST,
           g('C', 'Sultan over vassal lords.', '统领附庸领主之苏丹。'), OR),
        CC(g('B', 'Red Sea and Egyptian trade at Sennar.', '森纳尔之红海与埃及贸易。'), g('B', 'Conquered Taqali and Fazughli.', '征服塔卡利与法祖格利。'), g('B', 'Sufi schools spread Islam.', '苏菲学校传播伊斯兰教。'), ST,
           g('B', 'Royal trade monopoly and a slave army.', '王室贸易专营与奴隶军。'), OR),
        CC(OR, g('B', 'Repelled Iyasu II (1744).', '击退伊雅苏二世（1744年）。'), OR, ST, g('C', 'Badi IV\'s purges and arbitrary rule.', '巴迪四世之清洗与专断。'), OR),
        CC(g('C', 'Trade shrank with Kordofan lost.', '失科尔多凡而贸易萎缩。'), g('C', 'Lost Kordofan to Darfur.', '科尔多凡失于达尔富尔。'), OR, ST, g('D', 'Regents and sultans at war.', '摄政与苏丹相攻。'), g('C', 'Factional violence.', '派系暴力。')),
        CC(g('D', 'Sennar in ruins.', '森纳尔沦为废墟。'), g('D', 'Fell without resistance (1821).', '不战而降（1821年）。'), OR, ST, g('D', 'Civil war among the regents.', '摄政间之内战。'), g('D', 'Endless civil war.', '无休止之内战。'))],
  DAR: [CC(g('C', 'Forty Days Road trade.', '四十日之路贸易。'), g('B', 'Expanded over its neighbours.', '扩张至邻部。'), L('Islam made the state cult.', '立伊斯兰教为国教。'), ST, g('C', 'Divine kingship with title-holders.', '神圣王权与衔官。'), OR),
        CC(OR, g('D', 'A sultan captured by Wadai.', '苏丹为瓦代所俘。'), OR, ST, g('D', 'Fratricidal succession wars.', '兄弟相残之继承战争。'), g('C', 'Wars and new cattle tax.', '战争与新牛税。')),
        CC(g('B', 'Caravan trade to Asyut at its height.', '至艾斯尤特之商队贸易极盛。'), g('A', 'Conquered Kordofan.', '征服科尔多凡。'), g('B', 'Scholars settled; El Fasher founded.', '学者定居；建法希尔。'), ST,
           g('B', 'A centralised court at El Fasher.', '法希尔之集权宫廷。'), OR),
        CC(g('B', 'Trade with Egypt continued.', '与埃及之贸易延续。'), g('C', 'Held Kordofan to 1821.', '据科尔多凡至1821年。'), g('B', 'Al-Tunisi\'s account of the court.', '突尼西对宫廷之记述。'), ST, g('C', 'Regency of the eunuch Kurra.', '宦官库拉之摄政。'), OR),
        CC(OR, g('D', 'Conquered by al-Zubayr (1874).', '为祖拜尔所征服（1874年）。'), OR, ST, g('C', 'A long but weakening reign.', '长期而渐弱之统治。'), OR),
        CC(OR, g('C', 'Beat the Masalit; fell in 1916.', '败马萨利特；1916年陷落。'), OR, ST, g('B', 'Ali Dinar\'s restored administration.', '阿里·迪纳尔恢复之行政。'), g('C', 'Famine and war.', '饥荒与战争。'))],
  TJR: [CC(g('C', 'Trade with Egypt in slaves and gold.', '与埃及之奴隶与黄金贸易。'), g('C', 'Overlords of Darfur and Wadai.', '达尔富尔与瓦代之宗主。'), L('stone palaces and a mosque at Uri.', '乌里之石宫与清真寺。'), ST,
           L('a kingdom known from tradition.', '仅见于传统之王国。'), OR),
        CC(OR, g('D', 'Lost Wadai and then Darfur.', '先失瓦代，继失达尔富尔。'), L('a reduced kingdom.', '一缩小之王国。'), ST, L('the last kings.', '末代诸王。'), OR)],
  MAH: [CC(g('D', 'War economy and plunder.', '战争经济与掠夺。'), g('S', 'Destroyed Hicks\'s army and took Khartoum.', '歼灭希克斯之军并取喀土穆。'), g('B', 'A Mahdist religious revival.', '马赫迪宗教复兴。'), OR,
           g('C', 'A movement turning into a state.', '运动转为国家。'), g('C', 'War and displacement.', '战争与流离。')),
        CC(g('D', 'Famine and collapse of trade.', '饥荒与贸易崩溃。'), g('B', 'Beat Ethiopia at Gallabat; lost at Toski.', '于加拉巴特败埃塞俄比亚；败于托斯基。'), OR, OR,
           g('B', 'A centralised state at Omdurman.', '恩图曼之集权国家。'), g('D', 'Famine of 1888–1892; population halved.', '1888—1892年饥荒；人口减半。')),
        CC(g('D', 'No economy beyond the camps.', '营地之外无经济。'), g('D', 'Routed at Omdurman and Umm Diwaykarat.', '败于恩图曼与乌姆迪瓦伊卡拉特。'), OR, OR, g('D', 'A fugitive government.', '流亡之政府。'), g('D', 'Flight and famine.', '逃亡与饥荒。'))],
  MAM: [CC(g('B', 'Coffee trade through Cairo.', '经开罗之咖啡贸易。'), g('C', 'Mamluk household armies.', '马穆鲁克家族军队。'), OR, NT, g('C', 'A council of beys and purges.', '贝伊议会与清洗。'), OR),
        CC(g('B', 'Coins and customs in Ali Bey\'s name.', '以阿里贝伊之名铸币征关税。'), g('A', 'Took the Hejaz and Damascus.', '取汉志与大马士革。'), OR, NT, g('B', 'Ali Bey\'s centralised rule.', '阿里贝伊之集权统治。'), OR),
        CC(g('C', 'Exactions on merchants.', '勒索商人。'), g('C', 'Syrian campaign; then faction war.', '叙利亚之役；继而派系之战。'), OR, NT, g('C', 'Duumvirs quarrelling.', '二头执政相争。'), g('C', 'Famine of 1784.', '1784年饥荒。')),
        CC(g('D', 'Plague and famine.', '瘟疫与饥荒。'), g('D', 'Occupied by an Ottoman force.', '为奥斯曼军所占。'), OR, NT, g('C', 'A Porte-installed bey.', '奥斯曼扶立之贝伊。'), g('D', 'Plague of 1791.', '1791年瘟疫。')),
        CC(g('C', 'Exactions on the French merchants.', '勒索法国商人。'), g('D', 'Routed at the Pyramids.', '败于金字塔之战。'), OR, NT, g('C', 'Duumvirs\' extortionate rule.', '二头执政之苛政。'), OR)],
  TAQ: [CC(OR, g('B', 'United the hills; held off neighbours.', '统一诸山；抵御邻国。'), L('a mountain kingdom.', '一山地王国。'), ST, g('C', 'Makks with a council of arabib.', '诸马克与阿拉比卜议会。'), OR),
        CC(OR, g('B', 'Repelled three Egyptian invasions.', '击退埃及三次入侵。'), L('a mountain kingdom.', '一山地王国。'), ST, g('D', 'Succession conflicts 1840–1880.', '1840—1880年之继承纷争。'), OR)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

for r in d.t['rulers']:
    if r['polity_id'] in ALL:
        assert not re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh'])), (r['ruler_id'], r['note_zh'])
d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
