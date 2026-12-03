"""S310 — S3-G13-B11a: Liberia and the western Guinea coast — the Republic of Liberia (P01000) with the Republic of Maryland (P01012),
Sierra Leone as a Commonwealth realm (P01180) and the Republic of Sierra Leone (P01237), the Republic of Côte d'Ivoire (P01172), Ghana as a
Commonwealth realm (P01152) and the Republic of Ghana (P01174); the tested Akan and Agni states carried from S305 (W12): the Fante federation
(X1329), Akyem Abuakwa after c. 1730 (X1330) and the Kingdom of Sanwi (X1333), added; Taylor's NPRAG (S297 C081) tested; administrations
(W10) of the Gold Coast forts and colony, the Ashanti colony, the Northern Territories, British Togoland, Sierra Leone and the Ivory Coast.
First part of B11 as split by Xuhui (2026-11-29: B11a west, B11b Togo, Benin, Nigeria and Biafra). Standards v1.60.
Every ruler row checked against English Wikipedia ("List of presidents of Liberia" [President of Liberia], "Republic of Maryland", "List of
heads of state of Sierra Leone", "List of chief ministers and prime ministers of Sierra Leone", "List of heads of state of Ghana", "Prime
Minister of Ghana", "List of heads of state of Ivory Coast", "List of heads of government of Ivory Coast", "List of rulers of the Akan state
of Akyem Abuakwa", "Kingdom of Sanwi", "Krindjabo", "Fante Confederacy"; read in the built-in browser through the API, 2026-11-29) and
against WorldStatesmen ("Liberia", "Sierra Leone", "Ghana", "Ghana traditional states", "Côte d'Ivoire", "Côte d'Ivoire traditional states";
built-in browser). Office changes after June 2026 checked by web search (none: Boakai, Bio, Mahama and Ouattara in office; Mambé reappointed
prime minister of Côte d'Ivoire on 21 January 2026).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-29), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-29 (S310). Report notes/sessions/2026-11-29-S310-G13-B11a.md. Template: changes/S309_G13_B10b.py, S307_G13_B9b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Taylor's NPRAG and the rival claims of 1990 (S297 C081): 'a' rows of Liberia under S217 R3 a (it claimed to be the government of the
     Republic of Liberia, under the same name and constitution): Charles Taylor `rival_claimant` 1990–1994 (head of the Provisional Government,
     President at Gbarnga from 21 October 1990) and Prince Johnson `rival_claimant` 1990 (9 September–22 November); no record | 'b' Greater
     Liberia added as a polity of its own 1990–1994 (its own army, ministries, currency, radio and port; enwiki "Greater Liberia").
  D2 The Fante federation (X1329): 'a' added, c. 1700–1816, as a polity under I5 v1.12 (a Brafo and a council at Mankessim, later Abora,
     making war and treaties for the member towns: the defensive alliance of Abora, 1715; the coastal coalition against Asante) with no ruler
     rows (the Brafos of the 18th century are unnamed in the sources read) | 'b' recorded `non_polity` (an alliance of towns with no paramount
     ruler, enwiki "Government").
  D3 Akyem Abuakwa after c. 1730 (X1330): 'a' added, c. 1733–1874 (from the second house and the R2 a threshold; Asante's tributary 1742–1826
     as a phase: its own succession, army and wars, e.g. the risings of 1811 and 1814–1816; `vassal_of` Asante), rows `disputed` where enwiki
     and WorldStatesmen differ (1733–1817) | 'b' added with a dependency gap 1742–1826 (two spans: 1733–1742 and 1826–1874).
  D4 The Kingdom of Sanwi (X1333): 'a' added, c. 1740–1843 (tier B, WorldStatesmen's list; its five undated reigns named in a note, not
     entered; ends at the French protectorate treaty of 4 July 1843, R3 a) | 'b' `defer` to the G13 close (one list only for the 18th century).
Run from the repo root:  python changes/S310_G13_B11a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S310')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
LBR, MDL, SLR, SLE, CIV, GHR, GHA = 'P01000', 'P01012', 'P01180', 'P01237', 'P01172', 'P01152', 'P01174'
LEG = [LBR, MDL, SLR, SLE, CIV, GHR, GHA]
GBR, ASA, FAC, NGA, GIN = 'P00859', 'P00857', 'P01031', 'P01195', 'P01158'
FRA3, FRA5, JULY = 'P01033', 'P01157', 'P00972'
FR = {'P00949': (1814, 1830), 'P00972': (1830, 1848), 'P01001': (1848, 1852), 'P01008': (1852, 1870), 'P01033': (1870, 1940),
      'P02099': (1940, 1942), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
TAG = ('S3-G13-B11a (S310): ', 'S3-G13-B11a（S310）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, EX = 'circa', 'exact'

# ------------------------------------------------------------------ sources (2026-11-29)
S = dict(
    LB=('enwiki_liberia_g13b11a', 'English Wikipedia, "List of presidents of Liberia" (President of Liberia), "Liberia", "Demographics of Liberia", '
        '"Republic of Maryland", "Greater Liberia", "First Liberian Civil War", "Second Liberian Civil War", "1980 Liberian coup d\'état", '
        '"Accra Comprehensive Peace Agreement", "Flag of Liberia" (read through the API in the built-in browser, S310)',
        'https://en.wikipedia.org/wiki/List_of_presidents_of_Liberia',
        'Roberts 3 January 1848–7 January 1856 … Tolbert 23 July 1971–12 April 1980; Doe chairman of the People\'s Redemption Council 12 April '
        '1980–6 January 1986, president to 9 September 1990; Sawyer (IGNU) to 7 March 1994; Kpormakpor, Sankawulo and Perry chairmen of the '
        'Council of State to 2 August 1997; Taylor to 11 August 2003; Blah to 14 October 2003; Bryant (NTGL) to 16 January 2006; Johnson Sirleaf, '
        'Weah, Boakai from 22 January 2024. Greater Liberia: the NPFL\'s quasi-state at Gbarnga claiming to be the real Republic of Liberia; the '
        'NPRAG established early 1991, ceased 1994. Maryland governors: McGill to 8 June 1854, Prout to April 1856, Drayton to 18 March 1857. UN '
        'population estimates 1.137 million (1960) … 5.433 (2023).'),
    WLB=('worldstatesmen_liberia_g13b11a', 'WorldStatesmen, "Liberia" (B. Cahoon; Liberia.htm, with Maryland in Liberia; read in the built-in browser, S310)',
         'https://www.worldstatesmen.org/Liberia.htm',
         'Independent list: presidents as enwiki to the day; 9 September–22 November 1990 conflicting claims: Prince Johnson (INPFL, President '
         'from 9 September), Charles Taylor (NPFL, in Gbarnga, head of the Provisional Government from 27 July 1990, President from 21 October), '
         'David Nimley (head of the Ruling Council of State), Amos Sawyer (IGNU, in exile to 22 November). TWP the government party 1878–1980. '
         'Independence 26 July 1847; Maryland incorporated 25 April 1857; financial receivership 1912–1936. Maryland in Liberia 29 May 1854–18 March '
         '1857 (governors McGill acting to 1 June 1854, Prout 8 June 1854–April 1856, Drayton to 3 March 1857). Flag adopted 16 July 1847. Ethnic '
         'groups: Kpelle 20.2% … (2022); religions: Christian 84.9%, Muslim 12% (2022).'),
    SL=('enwiki_sierra_leone_g13b11a', 'English Wikipedia, "List of heads of state of Sierra Leone", "List of chief ministers and prime ministers of '
        'Sierra Leone", "Sierra Leone (1961–1971)", "Sierra Leone", "Demographics of Sierra Leone", "Sierra Leone Civil War", the coups of 1967 '
        'and 1992, "Sierra Leone Colony and Protectorate", "Flag of Sierra Leone" (read through the API in the built-in browser, S310)',
        'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Sierra_Leone',
        'Elizabeth II 27 April 1961–19 April 1971; governors-general Dorman to 5 May 1962, Lightfoot Boston to 23 March 1967, Tejan-Sie 22 April '
        '1968–31 March 1971; NRC chairmen Leigh (5 days) and Juxon-Smith 28 March 1967–18 April 1968; Bangura 4 days. Presidents Stevens 21 April '
        '1971–28 November 1985, Momoh to 29 April 1992, Strasser (NPRC) to 16 January 1996, Bio (SCS) to 29 March 1996, Kabbah to 25 May 1997, '
        'J. P. Koroma (AFRC) to 12 February 1998, Kabbah 13 February 1998–17 September 2007, E. B. Koroma to 4 April 2018, Bio. Prime ministers M. '
        'Margai to 28 April 1964, A. Margai to 21 March 1967, Stevens 26 April 1968–21 April 1971, S. I. Koroma, Kamara-Taylor to 15 June 1978. UN '
        'population estimates 2.341 million (1961) … 8.461 (2023).'),
    WSL=('worldstatesmen_sierra_leone_g13b11a', 'WorldStatesmen, "Sierra Leone" (B. Cahoon; Sierra_Leone.html, read in the built-in browser, S310)',
         'https://www.worldstatesmen.org/Sierra_Leone.html',
         'Independent list: Lightfoot Boston suspended from 23 March 1967; NRC chairmen Leigh (acting) and Juxon-Smith 28 March 1967–18 April 1968; '
         'Tejan-Sie 23 April 1968–31 March 1971 (acting to 29 September 1970); Strasser NPRC chairman, head of state 6 May 1992–16 January 1996; '
         'Bio 17 January–29 March 1996; J. P. Koroma AFRC chairman 26 May 1997, head of state to 13 February 1998. APC the only legal party '
         '1978–1992. Crown colony 1 January 1808, protectorate over the hinterland 31 August 1896, independence 27 April 1961, republic 19 April '
         '1971. Ethnic groups: Temne 35.5%, Mende 33.2% (2013); religions: Muslim 77.1%, Christian 22.9% (2019).'),
    GH=('enwiki_ghana_g13b11a', 'English Wikipedia, "List of heads of state of Ghana", "Prime Minister of Ghana", "Dominion of Ghana", "Ghana", '
        '"Demographics of Ghana", the coups of 1966 and 1981, "June 4th revolution in Ghana", the constitutional referendums of 1960, 1964 and 1992, '
        '"Gold Coast (British colony)", "Northern Territories of the Gold Coast", "British Togoland", "Flag of Ghana" (read through the API in '
        'the built-in browser, S310)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Ghana',
        'Elizabeth II 6 March 1957–1 July 1960; governors-general Arden-Clarke to 14 May 1957, Korsah (acting) to 13 November 1957, Listowel to 1 '
        'July 1960; Nkrumah prime minister to 1 July 1960, president to 24 February 1966; Ankrah (NLC) to 2 April 1969; Afrifa (NLC), Presidential '
        'Commission 3 September 1969–7 August 1970; Ollennu 24 days; Akufo-Addo 31 August 1970–13 January 1972; Busia prime minister 1 October '
        '1969–13 January 1972; Acheampong (NRC, SMC from 9 October 1975) to 5 July 1978; Akuffo to 4 June 1979; Rawlings (AFRC) to 24 September '
        '1979; Limann to 31 December 1981; Rawlings (PNDC) to 7 January 1993, president to 7 January 2001; Kufuor, Mills, Mahama, Akufo-Addo, '
        'Mahama from 7 January 2025. UN population estimates 6.276 million (1957) … 33.788 (2023).'),
    WGH=('worldstatesmen_ghana_g13b11a', 'WorldStatesmen, "Ghana" and "Ghana traditional states" (B. Cahoon; Ghana.html, Ghana_native.html, read in the '
         'built-in browser, S310)', 'https://www.worldstatesmen.org/Ghana.html',
         'Independent list: Korsah acting 15 May–13 November 1957; Afrifa chairman of the Presidential Commission 3 September 1969–7 August 1970; '
         'Acheampong chairman of the NRC, head of state from 18 April 1972, SMC from 9 October 1975; Busia prime minister 3 September 1969–13 '
         'January 1972. CPP the only legal party February 1964–February 1966. British Gold Coast settlements a crown colony 7 May 1821, company '
         'rule 1828–1843, crown colony 1843, separate colony 24 January 1850, Danish forts 1850, Dutch forts 1872, Ashanti and the Northern '
         'Territories annexed 1 January 1902, British Togoland 1916–1957. Flags: 6 March 1957–1 January 1964, 1 January 1964–28 February 1966, '
         're-adopted 28 February 1966. Okyenhenes of Akyem Abuakwa: Ofori Panyin I 1704–April 1727, Owusu Akyem 1727–1742, Pobi Asomaning II '
         '1742–1765, Twum Ampofo I three times (1765–1772, 1783, 1790–1801), Obirikorang Aboree 1772–1783 and 1783–1790, Saforo Apraku 1801–1807, '
         'Atta Wusu Yiakosan 1807–September 1811, Asare Bediako (usurper) 1811, Kofi Asante 1811–1816, Twum Ampofo II 1816–1817, Afia Dokuaa (regent) '
         '1817–1835, Ofori Atta Panyin 1835–March 1859, Atta Obuom March 1859–May 1866, Amoako Atta I May 1866–2 February 1887.'),
    CV=('enwiki_ivory_coast_g13b11a', 'English Wikipedia, "List of heads of state of Ivory Coast", "List of heads of government of Ivory Coast", "Ivory '
        'Coast", "Demographics of Ivory Coast", "1999 Ivorian coup d\'état", "First Ivorian Civil War", "2010–2011 Ivorian crisis", "Flag of Ivory '
        'Coast" (read through the API in the built-in browser, S310)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Ivory_Coast',
        'Houphouët-Boigny 3 November 1960–7 December 1993; Bédié to 24 December 1999; Guéï to 26 October 2000; Gbagbo to 11 April 2011 (deposed in a '
        'civil war); Ouattara from 4 December 2010. Prime ministers from 7 November 1990 (A. Ouattara) … Mambé from 17 October 2023. UN population '
        'estimates 3.709 million (1960) … 30.784 (2023).'),
    WCI=('worldstatesmen_cote_divoire_g13b11a', 'WorldStatesmen, "Côte d\'Ivoire" and "Côte d\'Ivoire traditional states" (B. Cahoon; Cote_dIvorie.html, '
         'Cote_dIvorie_native.html, read in the built-in browser, S310)', 'https://www.worldstatesmen.org/Cote_dIvorie.html',
         'Independent list: Houphouët-Boigny prime minister 30 April 1959, president 7 December 1960–7 December 1993; Guéï president of the '
         'National Committee for Public Salvation to 27 December 1999; Gbagbo to 11 April 2011 (in dissidence from 4 December 2010); Ouattara from 4 '
         'December 2010 (in opposition to 11 April 2011). PDCI the only legal party 1960–1990. French protectorate over Grand-Bassam 1842, over '
         'Assinie and Sanwi 28 September 1843; colony 10 March 1893; autonomy 11 December 1958; independence 7 August 1960. Flag adopted 3 December '
         '1959. Sanwi (Krinjabo): rulers (title Ohene) Zena 1687–1701, Akasini 1701–c. 1740, Amallaman Anoh c. 1740–, Anon N\'Douffou I Kpangni '
         '1751?–1779, Assemien Dihyé 1776–1791, Malan Alloua (f), Kodja Assi, Kodjo Adou (6 years), a vacancy (10 years), Amon Koutoua I, Koua Malan '
         '(7 years), Assemin Dihiye (d. 1834), Amon Kadgo 1834–1840, vacant 1840–1844, Amon N\'Douffou II Koutoua 1844–1885.'),
    AK=('enwiki_akan_g13b11a', 'English Wikipedia, "Fante Confederacy", "Akyem Abuakwa", "List of rulers of the Akan state of Akyem Abuakwa", "Kingdom of '
        'Sanwi", "Krindjabo", "Kingdom of Aowin", "Ashanti–Akim–Akwapim War", "Asante Empire" (read through the API in the built-in browser, S310)',
        'https://en.wikipedia.org/wiki/Fante_Confederacy',
        'Fante: the Brafo and the council at Mankessim (Mfantse Ahenfo Nhyiamu), the 1624 Dutch treaty with Ambro, the Brafo of Fante; Abora '
        'dominant from the 1690s; the 1715 defensive alliance of Fante, Assin and Fetu at Abora; the coastal coalition; Asante invasions of 1806, '
        '1809–1816 replaced the Fante war leaders with chiefs loyal to Kumasi. Akyem Abuakwa: first dynasty to c. 1733, second c. 1733–1817 (Ofori '
        'Panyin I c. 1733–c. 1738, Bakwante c. 1738–1742, Pobi Asomaning II 1742–c. 1744, Owusu Akyem Ohenkoko c. 1744–c. 1750, Twum Ampofo I c. '
        '1750–c. 1760, Obirikorang Aboree c. 1760–1770, Saforo Apraku 1770–?, Atta Wusu Yiakosan ?–1811, Asare Bediako Kwadwo Kuma 1811, Kofi '
        'Asante Bayinyiye 1811–c. 1815, Twum Ampofo II c. 1815–1817), third 1817–1866 (Dokuaa 1817–1835, Ofori Atta Panyin 1835–March 1859, Atta '
        'Obuom May 1859–May 1866), fourth from July 1866 (Amoako Atta I to 2 February 1887). Sanwi: founded about 1740 by Anyi migrants, capital '
        'Krindjabo, a French protectorate by the treaty of 4 July 1843 with King Amon N\'Douffou, a vassal of Asante in the early 19th century.'),
    AD=('enwiki_guinea_coast_admin_g13b11a', 'English Wikipedia, "Portuguese Gold Coast", "Dutch Gold Coast", "Danish Gold Coast", "Brandenburger Gold '
        'Coast", "Gold Coast (British colony)", "Northern Territories of the Gold Coast", "British Togoland", "Sierra Leone Colony and Protectorate", '
        '"History of Ivory Coast" (read through the API in the built-in browser, S310); WorldStatesmen chronologies of Ghana, Sierra Leone and '
        'Côte d\'Ivoire', 'https://en.wikipedia.org/wiki/Gold_Coast_(British_colony)',
        'Elmina 1482–1637 and Axim 1642 Portuguese; Dutch Gold Coast 1598–1872; Danish 1658–1850; Brandenburg 1682–1717 (sold to the Dutch); '
        'British crown colony 1821, the Gold Coast Colony 1874, Ashanti 1896/1902, the Northern Territories 1897/1901, British Togoland 1916, '
        'mandate 1922, trust territory 1946; Sierra Leone colony 1808, protectorate 1896; the Ivory Coast forts 1843, colony 1893.'),
    NW=('news_guinea_coast_2026_g13b11a', 'Web search, November 2026: allAfrica, AFP, Koaci, Reuters, the Liberian Executive Mansion and MICAT on the '
        'four states (no change of head of state; Mambé reappointed prime minister of Côte d\'Ivoire on 21 January 2026 after the elections of '
        'October and December 2025; Ouattara\'s fourth term)', 'https://allafrica.com/',
        'Boakai, Bio and Mahama in office in 2026 (ECOWAS summit at Lungi, Mano River Union meetings); Ouattara re-elected 25 October 2025; Mambé '
        'reappointed 21 January 2026, a vice-prime minister created 23 January 2026.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {LBR: ';'.join((W, LB, WLB)), MDL: ';'.join((W, LB, WLB)), SLR: ';'.join((W, SL, WSL)), SLE: ';'.join((W, SL, WSL)),
       CIV: ';'.join((W, CV, WCI)), GHR: ';'.join((W, GH, WGH)), GHA: ';'.join((W, GH, WGH))}
SRCN = {p: SRC[p] + ';' + NW for p in LEG}
SRCX = ';'.join((W, AD))
FA_SRC = ';'.join((W, AK, WGH))
AY_SRC = ';'.join((W, AK, WGH))
SA_SRC = ';'.join((W, AK, WCI))

# ------------------------------------------------------------------ vocabulary: titles, places, peoples (Wikidata requests, S304a)
for tid, en, zh, nen, nzh, g_, src in [
        ('title.president_of_the_nprag', 'President of the National Patriotic Reconstruction Assembly Government', '全国爱国重建议会政府总统',
         'Taylor\'s office as head of the NPFL\'s government at Gbarnga (1990–1994)', '泰勒任加尔加之全国爱国阵线政府首脑之职（1990—1994年）', 'n', LB),
        ('title.chairman_of_the_nrc_sierra_leone', 'Chairman of the National Reformation Council', '全国改革委员会主席',
         'Head of the Sierra Leonean junta of 1967–1968', '1967—1968年塞拉利昂军政府首脑', 'n', SL),
        ('title.chairman_of_the_nprc', 'Chairman of the National Provisional Ruling Council', '全国临时执政委员会主席',
         'Head of state of Sierra Leone under the junta of 1992–1996', '1992—1996年军政府下之塞拉利昂国家元首', 'n', SL),
        ('title.chairman_of_the_supreme_council_of_state_sierra_leone', 'Chairman of the Supreme Council of State', '最高国务委员会主席',
         'Head of state of Sierra Leone in January–March 1996', '1996年1—3月塞拉利昂国家元首', 'n', SL),
        ('title.chairman_of_the_afrc_sierra_leone', 'Chairman of the Armed Forces Revolutionary Council', '武装部队革命委员会主席',
         'Head of the Sierra Leonean junta of 1997–1998', '1997—1998年塞拉利昂军政府首脑', 'n', SL),
        ('title.chairman_of_the_nlc_ghana', 'Chairman of the National Liberation Council', '全国解放委员会主席',
         'Head of state of Ghana under the junta of 1966–1969', '1966—1969年军政府下之加纳国家元首', 'n', GH),
        ('title.chairman_of_the_presidential_commission_ghana', 'Chairman of the Presidential Commission', '总统委员会主席',
         'Head of the commission exercising the presidency of Ghana in 1969–1970', '1969—1970年代行加纳总统职权之委员会首脑', 'n', GH),
        ('title.chairman_of_the_nrc_ghana', 'Chairman of the National Redemption Council', '全国救赎委员会主席',
         'Head of state of Ghana under the junta of 1972–1975', '1972—1975年军政府下之加纳国家元首', 'n', GH),
        ('title.chairman_of_the_smc_ghana', 'Chairman of the Supreme Military Council', '最高军事委员会主席',
         'Head of state of Ghana under the junta of 1975–1979', '1975—1979年军政府下之加纳国家元首', 'n', GH),
        ('title.chairman_of_the_afrc_ghana', 'Chairman of the Armed Forces Revolutionary Council', '武装部队革命委员会主席',
         'Head of state of Ghana in June–September 1979', '1979年6—9月加纳国家元首', 'n', GH),
        ('title.chairman_of_the_pndc', 'Chairman of the Provisional National Defence Council', '临时全国保卫委员会主席',
         'Head of state of Ghana under the junta of 1981–1993', '1981—1993年军政府下之加纳国家元首', 'n', GH),
        ('title.okyenhene', 'Okyenhene', '奥肯赫内', 'King of Akyem Abuakwa at Kyebi; a woman, Dokuaa, held it 1817–1835', '基比之阿基姆阿布阿夸王；女性多夸于1817—1835年在位', 'n', AK),
        ('title.ohene_of_sanwi', 'Ohene', '奥赫内', 'King of Sanwi at Krindjabo (Agni); a woman, Malan Alloua, is in the list', '克林贾博之桑维王（阿尼人）；王表中有女性马兰·阿卢瓦', 'n', WCI)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_, source=src)
PLACES = [dict(id='place.abidjan', en='Abidjan', zh='阿比让', note_en='Capital of the Ivory Coast from 1934 and of the republic to 1983, then its economic capital',
               note_zh='1934年起为科特迪瓦首府，共和国首都至1983年，此后为经济首都', modern_en='Abidjan', modern_zh='阿比让', country='CIV', wiki='Abidjan'),
          dict(id='place.kyebi', en='Kyebi', zh='基比', note_en='Seat of the Okyenhene of Akyem Abuakwa', note_zh='阿基姆阿布阿夸奥肯赫内之驻地',
               modern_en='Kibi', modern_zh='基比', country='GHA', wiki='Kibi, Ghana'),
          dict(id='place.krindjabo', en='Krindjabo', zh='克林贾博', note_en='Royal capital of Sanwi', note_zh='桑维之王都',
               modern_en='Krindjabo', modern_zh='克林贾博', country='CIV', wiki='Krindjabo')]
for p_ in PLACES:
    wiki = p_.pop('wiki')
    d.add_term('places', source=W, **p_)
    d.request_wikidata('places', p_['id'], wiki)
d.add_term('ethnic_groups', source=W, id='eth.mende', en='Mende', zh='门德', parent='eth.mande_peoples', level='people')
d.request_wikidata('ethnic_groups', 'eth.mende', 'Mende people')


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        assert short, (en, s, e)
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND2 = ('mandatory boundaries (Ph2 a) at both ends: changes of government type', '两端均为强制分界（Ph2 a）：政体变更')
MANDS = ('a mandatory boundary (Ph2 a) at its start: a change of government type', '始于强制分界（Ph2 a）：政体变更')
MANDE = ('a mandatory boundary (Ph2 a) at its end: a change of government type', '止于强制分界（Ph2 a）：政体变更')
WHOLE = ('the whole polity (Ph5)', '为整个政体（Ph5）')

# ------------------------------------------------------------------ 1. fields and spans (legacy polities; spans confirmed)
EXP = {LBR: [('1847', '')], MDL: [('1854', '1857')], SLR: [('1961', '1971')], SLE: [('1971', '')], CIV: [('1960', '')],
       GHR: [('1957', '1960')], GHA: [('1960', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    LBR: ('Liberia', 'Q1014',
          'The Republic of Liberia, declared independent by the settlers of the American Colonization Society\'s Commonwealth of Liberia on 26 '
          'July 1847 (the colony and its predecessors since 1822 are recorded, S297 C059); Maryland joined in 1857. Americo-Liberian republic under '
          'the Republican and True Whig parties, with the True Whig Party governing alone from 1878 (other parties stayed legal; v1.28 de facto: a '
          'presidential republic) until Doe\'s coup of 1980; the People\'s Redemption Council, Doe\'s Second Republic (1986), the civil wars with the '
          'interim governments (1990–1997) and Taylor\'s rival government at Gbarnga (S310 D1 a), Taylor\'s presidency, the National Transitional '
          'Government (2003–2006) and the postwar republic are phases (v1.9). Evidence tier A (I4 v1.24).',
          '利比里亚共和国，由美国殖民协会之利比里亚联邦之定居者于1847年7月26日宣布独立（1822年以来之殖民地及其前身已记录，S297 C059）；1857年并入马里兰。美洲裔利比里亚人之共和国，'
          '共和党与真正辉格党执政，1878年起真正辉格党独自执政（他党仍属合法；依v1.28事实标准：总统共和制），至1980年多伊政变；人民救赎委员会、多伊之第二共和国（1986年）、内战与'
          '临时政府（1990—1997年）及泰勒于加尔加之敌对政府（S310 D1 a）、泰勒总统任期、全国过渡政府（2003—2006年）与战后共和国为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    MDL: ('Republic of Maryland', 'Q544630',
          'The State of Maryland in Liberia, the Maryland State Colonization Society\'s settlement at Cape Palmas (1834; self-governing from 1841), '
          'independent by the referendum of 31 January 1853 and the constitution in force from 29 May 1854; after war with the Grebo it asked for '
          'help from Liberia and was annexed as Maryland County (18 March 1857). Evidence tier A (I4 v1.24).',
          '利比里亚之马里兰州，马里兰州殖民协会于帕尔马斯角之定居地（1834年；1841年起自治），经1853年1月31日公投与1854年5月29日生效之宪法而独立；与格雷博人交战后求援于利比里亚，'
          '并入为马里兰县（1857年3月18日）。证据等级A（I4 v1.24）。'),
    SLR: ('Sierra Leone (1961–1971)', 'Q14920623',
          'Sierra Leone as a Commonwealth realm, from independence (27 April 1961) to the republic (19 April 1971, R1): Elizabeth II as queen, '
          'governors-general and the governments of the Margais and Stevens; the army\'s National Reformation Council ruled from March 1967 to '
          'April 1968 (a phase). Evidence tier A (I4 v1.24).',
          '塞拉利昂作为英联邦王国，自独立（1961年4月27日）至共和国（1971年4月19日，R1）：伊丽莎白二世为女王，总督与马尔盖兄弟及史蒂文斯之政府；1967年3月至1968年4月由军队之'
          '全国改革委员会统治（一阶段）。证据等级A（I4 v1.24）。'),
    SLE: ('Sierra Leone', 'Q1044',
          'The Republic of Sierra Leone from 19 April 1971 (R1). Stevens\'s executive presidency, the APC one-party state (1978–1992, the multiparty '
          'constitution of 1991 never applied before the coup), the NPRC junta (1992–1996), Kabbah\'s first government, the AFRC junta (1997–1998) '
          'and the restored republic through the end of the civil war (2002) are phases (v1.9). Evidence tier A (I4 v1.24).',
          '1971年4月19日起之塞拉利昂共和国（R1）。史蒂文斯之行政总统制、全国人民大会党一党制国家（1978—1992年；1991年多党宪法于政变前未及实施）、全国临时执政委员会军政府'
          '（1992—1996年）、卡巴之首届政府、武装部队革命委员会军政府（1997—1998年）与恢复之共和国（历内战至2002年结束）为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    CIV: ('Ivory Coast', 'Q1008',
          'Independence from France (7 August 1960; autonomous in the French Community from 11 December 1958). Houphouët-Boigny\'s PDCI ruled as '
          'the only legal party until multipartism (1990); Bédié\'s presidency, Guéï\'s junta (1999–2000), Gbagbo\'s presidency with the civil war '
          'of 2002–2007 and the crisis of 2010–2011, and Ouattara\'s presidency are phases (v1.9). Evidence tier A (I4 v1.24).',
          '脱离法国独立（1960年8月7日；1958年12月11日起于法兰西共同体内自治）。乌弗埃-博瓦尼之科特迪瓦民主党为唯一合法政党，至实行多党制（1990年）；贝迪埃总统任期、盖伊军政府'
          '（1999—2000年）、巴博总统任期（含2002—2007年内战与2010—2011年危机）与瓦塔拉总统任期为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    GHR: ('Dominion of Ghana', 'Q5555325',
          'Ghana as a Commonwealth realm, from independence (6 March 1957: the Gold Coast colony, Ashanti, the Northern Territories and British '
          'Togoland) to the republic (1 July 1960, R1): Elizabeth II as queen, governors-general and Nkrumah\'s government. Evidence tier A (I4 v1.24).',
          '加纳作为英联邦王国，自独立（1957年3月6日：黄金海岸殖民地、阿散蒂、北部领地与英属多哥兰）至共和国（1960年7月1日，R1）：伊丽莎白二世为女王，总督与恩克鲁玛政府。'
          '证据等级A（I4 v1.24）。'),
    GHA: ('Ghana', 'Q117',
          'The Republic of Ghana from 1 July 1960 (R1). Nkrumah\'s First Republic and CPP one-party state (1964–1966), the NLC junta, the Second '
          'Republic (1969–1972), the NRC and SMC juntas with the AFRC (1972–1979), the Third Republic, Rawlings\'s PNDC (1981–1993) and the Fourth '
          'Republic are phases (v1.9). Evidence tier A (I4 v1.24).',
          '1960年7月1日起之加纳共和国（R1）。恩克鲁玛之第一共和国与人民大会党一党制国家（1964—1966年）、全国解放委员会军政府、第二共和国（1969—1972年）、全国救赎委员会与最高'
          '军事委员会军政府及武装部队革命委员会（1972—1979年）、第三共和国、罗林斯之临时全国保卫委员会（1981—1993年）与第四共和国为阶段（v1.9）。证据等级A（I4 v1.24）。')}
for p_, (wk, q, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=C, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[LBR] = d.rephase(LBR, [
    P(1847, 1878, 'The settler republic', '定居者共和国',
      'From independence (26 July 1847): Roberts and the Republican Party, recognition by Britain (1848) and the United States (1862), Maryland\'s '
      'annexation (1857), the deposition of Roye (1871), until the True Whig Party took the presidency with Gardiner (January 1878).',
      '自独立（1847年7月26日）起：罗伯茨与共和党，英国（1848年）与美国（1862年）承认，并入马里兰（1857年），罗伊被废（1871年），至真正辉格党以加德纳入主总统府（1878年1月）止。'),
    P(1878, 1944, 'The True Whig ascendancy', '真正辉格党之优势',
      'From Gardiner\'s presidency (1878): True Whig rule, the cessions to Britain and France (1885–1892), the international receivership (1912), '
      'the Firestone concession (1926), the forced-labour scandal and King\'s resignation (1930), Edwin Barclay, until Tubman\'s inauguration (1944).',
      '自加德纳任总统（1878年）起：真正辉格党统治，向英法割地（1885—1892年），国际财政托管（1912年），费尔斯通租让（1926年），强迫劳动丑闻与金辞职（1930年），埃德温·巴克利，至杜伯曼就职（1944年）止。'),
    P(1944, 1980, 'Tubman and Tolbert', '杜伯曼与托尔伯特',
      'From Tubman\'s inauguration (January 1944): the Open Door and Unification policies, iron ore and rubber, the suffrage of the interior, '
      'Tolbert from 1971, the rice riots (1979), until the coup of 12 April 1980.',
      '自杜伯曼就职（1944年1月）起：门户开放与统一政策，铁矿与橡胶，内地居民获选举权，1971年起托尔伯特，大米骚乱（1979年），至1980年4月12日政变止。'),
    P(1980, 1986, 'The People\'s Redemption Council', '人民救赎委员会',
      'From the coup of 12 April 1980: Doe\'s People\'s Redemption Council, the execution of the old ministers, the constitution of 1984 and the '
      'rigged election of 1985, until Doe\'s inauguration as president (6 January 1986).',
      '自1980年4月12日政变起：多伊之人民救赎委员会，处决旧部长，1984年宪法与舞弊之1985年选举，至多伊就任总统（1986年1月6日）止。', short=MAND2),
    P(1986, 1990, 'Doe\'s Second Republic', '多伊之第二共和国',
      'From the constitution of 1986: Doe\'s elected presidency, the Quiwonkpa coup attempt (1985) and the repression of the Gio and Mano, until '
      'the civil war reached Monrovia and Doe was killed (September 1990).',
      '自1986年宪法起：多伊之民选总统任期，奎旺克帕政变未遂（1985年）与镇压吉奥人和马诺人，至内战波及蒙罗维亚、多伊遇害（1990年9月）止。', short=MAND2),
    P(1990, 1997, 'The interim governments of the civil war', '内战中之临时政府',
      'From Doe\'s death (September 1990): Sawyer\'s Interim Government of National Unity in Monrovia under ECOMOG, Taylor\'s rival government at '
      'Gbarnga (S310 D1 a), the Council of State of the Liberia National Transitional Government (1994–1997), until Taylor\'s inauguration (August 1997).',
      '自多伊遇害（1990年9月）起：西非维和部队保护下蒙罗维亚之索耶全国团结临时政府，泰勒于加尔加之敌对政府（S310 D1 a），利比里亚全国过渡政府之国务委员会（1994—1997年），'
      '至泰勒就职（1997年8月）止。', short=MAND2),
    P(1997, 2003, 'Taylor\'s presidency', '泰勒之总统任期',
      'From Taylor\'s inauguration (2 August 1997): his elected presidency, the war in Sierra Leone, the Second Liberian Civil War with LURD and MODEL '
      '(from 1999), until his resignation and Blah\'s interim (August–October 2003).',
      '自泰勒就职（1997年8月2日）起：其民选总统任期，塞拉利昂战争，与利比里亚和解与民主团结会及利比里亚民主运动之第二次利比里亚内战（1999年起），至其辞职与布拉之临时任期（2003年8—10月）止。', short=MAND2),
    P(2003, 2006, 'The National Transitional Government', '全国过渡政府',
      'From the Accra Comprehensive Peace Agreement (August 2003): Bryant\'s National Transitional Government with UNMIL, disarmament and the '
      'elections of 2005, until Johnson Sirleaf\'s inauguration (16 January 2006).',
      '自阿克拉全面和平协议（2003年8月）起：布赖恩特之全国过渡政府与联合国利比里亚特派团，解除武装与2005年选举，至约翰逊·瑟利夫就职（2006年1月16日）止。', short=MAND2),
    P(2006, '', 'The postwar republic', '战后共和国',
      'From Johnson Sirleaf\'s inauguration (January 2006): Africa\'s first elected woman president, debt relief, the Ebola epidemic (2014–2016), '
      'the end of UNMIL (2018), Weah\'s presidency and Boakai\'s from 2024.',
      '自约翰逊·瑟利夫就职（2006年1月）起：非洲首位民选女总统，债务减免，埃博拉疫情（2014—2016年），联合国利比里亚特派团结束（2018年），维阿之总统任期与2024年起博阿凯之总统任期。')],
    source=SRC[LBR], reason='re-phased (§1a)')
PHS[MDL] = d.rephase(MDL, [
    P(1854, 1857, 'The independent State of Maryland', '独立之马里兰州',
      'From the constitution of 29 May 1854: the governors McGill, Prout and Drayton at Harper, the Grebo war (1856–1857) and the help of Liberian '
      'troops under Roberts, until annexation by Liberia (March 1857).',
      '自1854年5月29日宪法起：哈珀之麦吉尔、普劳特与德雷顿诸总督，格雷博战争（1856—1857年）与罗伯茨所率利比里亚军之援助，至并入利比里亚（1857年3月）止。', short=WHOLE)],
    source=SRC[MDL], reason='re-phased (§1a)')
PHS[SLR] = d.rephase(SLR, [
    P(1961, 1967, 'The Margais\' realm', '马尔盖兄弟之王国时期',
      'From independence (27 April 1961): Milton Margai\'s and, from 1964, Albert Margai\'s SLPP governments, the leone (1964), until the disputed '
      'election of March 1967 and the army\'s takeover.',
      '自独立（1961年4月27日）起：米尔顿·马尔盖及1964年起阿尔伯特·马尔盖之塞拉利昂人民党政府，利昂（1964年），至1967年3月有争议之选举与军队接管止。', short=MANDE),
    P(1967, 1968, 'The National Reformation Council', '全国改革委员会',
      'From the coups of 21–23 March 1967: Lansana\'s and the National Reformation Council\'s rule under Juxon-Smith, until the sergeants\' coup of '
      'April 1968 restored civilian rule under Stevens.',
      '自1967年3月21—23日政变起：兰萨纳及朱克森-史密斯领导之全国改革委员会统治，至1968年4月士官政变恢复史蒂文斯之文官统治止。', short=MAND2),
    P(1968, 1971, 'Stevens\'s realm', '史蒂文斯之王国时期',
      'From the return to civilian rule (April 1968): Stevens\'s APC government, the attempted coup of March 1971 and the defence pact with Guinea, '
      'until the republic (19 April 1971).',
      '自恢复文官统治（1968年4月）起：史蒂文斯之全国人民大会党政府，1971年3月未遂政变与同几内亚之防务协定，至共和国（1971年4月19日）止。', short=MANDS)],
    source=SRC[SLR], reason='re-phased (§1a)')
PHS[SLE] = d.rephase(SLE, [
    P(1971, 1978, 'Stevens\'s executive presidency', '史蒂文斯之行政总统制',
      'From the republic (19 April 1971): Stevens as executive president with appointed prime ministers, the diamond trade and repression, until '
      'the one-party constitution (June 1978).',
      '自共和国（1971年4月19日）起：史蒂文斯任行政总统，总理由其任命，钻石贸易与镇压，至一党制宪法（1978年6月）止。', short=MANDE),
    P(1978, 1992, 'The APC one-party state', '全国人民大会党一党制国家',
      'From the referendum of June 1978: the APC as the only legal party under Stevens and, from 1985, Momoh, economic collapse, the RUF\'s invasion '
      '(March 1991) and the multiparty constitution of 1991, until the NPRC coup of 29 April 1992.',
      '自1978年6月公投起：史蒂文斯及1985年起莫莫治下全国人民大会党为唯一合法政党，经济崩溃，革命联合阵线入侵（1991年3月）与1991年多党宪法，至1992年4月29日全国临时执政委员会政变止。'),
    P(1992, 1996, 'The NPRC junta', '全国临时执政委员会军政府',
      'From the coup of 29 April 1992: Strasser\'s National Provisional Ruling Council, the war with the RUF and the Executive Outcomes mercenaries, '
      'Bio\'s palace coup (January 1996) and the elections, until Kabbah\'s inauguration (29 March 1996).',
      '自1992年4月29日政变起：斯特拉塞之全国临时执政委员会，与革命联合阵线之战及“执行结果”雇佣军，比奥之宫廷政变（1996年1月）与选举，至卡巴就职（1996年3月29日）止。', short=MAND2),
    P(1996, 1997, 'Kabbah\'s first government', '卡巴之首届政府',
      'From Kabbah\'s inauguration (29 March 1996): the elected SLPP government and the Abidjan peace accord with the RUF (November 1996), until the '
      'AFRC coup of 25 May 1997.',
      '自卡巴就职（1996年3月29日）起：民选之塞拉利昂人民党政府与同革命联合阵线之阿比让和平协定（1996年11月），至1997年5月25日武装部队革命委员会政变止。', short=MAND2),
    P(1997, 1998, 'The AFRC junta', '武装部队革命委员会军政府',
      'From the coup of 25 May 1997: Johnny Paul Koroma\'s Armed Forces Revolutionary Council in alliance with the RUF in Freetown, Kabbah\'s '
      'government in exile at Conakry, until ECOMOG drove the junta out (February 1998).',
      '自1997年5月25日政变起：约翰尼·保罗·科罗马之武装部队革命委员会与革命联合阵线结盟据弗里敦，卡巴政府流亡科纳克里，至西非维和部队驱逐军政府（1998年2月）止。', short=MAND2),
    P(1998, '', 'The restored republic', '恢复之共和国',
      'From Kabbah\'s return (March 1998): the RUF\'s assault on Freetown (January 1999), the Lomé agreement, UNAMSIL and the British intervention, '
      'the end of the war (2002), the presidencies of Ernest Bai Koroma and, from 2018, Bio, and the Ebola epidemic (2014–2016).',
      '自卡巴复归（1998年3月）起：革命联合阵线进攻弗里敦（1999年1月），洛美协议，联合国塞拉利昂特派团与英国干预，战争结束（2002年），欧内斯特·拜·科罗马及2018年起比奥之总统任期，'
      '埃博拉疫情（2014—2016年）。')],
    source=SRC[SLE], reason='re-phased (§1a)')
PHS[CIV] = d.rephase(CIV, [
    P(1960, 1990, 'Houphouët-Boigny\'s one-party state', '乌弗埃-博瓦尼之一党制国家',
      'From independence (August 1960): the PDCI as the only legal party, the "Ivorian miracle" of cocoa and coffee, close ties with France, the move '
      'of the capital to Yamoussoukro (1983) and the debt crisis, until multipartism (April 1990).',
      '自独立（1960年8月）起：科特迪瓦民主党为唯一合法政党，可可与咖啡之“科特迪瓦奇迹”，与法国关系密切，迁都亚穆苏克罗（1983年）与债务危机，至实行多党制（1990年4月）止。'),
    P(1990, 1999, 'Multipartism and Bédié', '多党制与贝迪埃',
      'From multipartism (1990): Houphouët-Boigny\'s last election and death (1993), Bédié\'s presidency and "Ivoirité", until the coup of 24 December 1999.',
      '自多党制（1990年）起：乌弗埃-博瓦尼最后一次当选与逝世（1993年），贝迪埃总统任期与“科特迪瓦性”，至1999年12月24日政变止。', short=MAND2),
    P(1999, 2000, 'Guéï\'s junta', '盖伊军政府',
      'From the coup of 24 December 1999: Guéï\'s National Committee for Public Salvation, the constitution of 2000 and the disputed election, until '
      'Gbagbo took office after the popular rising (26 October 2000).',
      '自1999年12月24日政变起：盖伊之全国救国委员会，2000年宪法与有争议之选举，至民众起事后巴博就职（2000年10月26日）止。', short=MAND2),
    P(2000, 2011, 'Gbagbo and the civil war', '巴博与内战',
      'From Gbagbo\'s inauguration (October 2000): the rebellion of September 2002 and the division of the country, the Linas-Marcoussis and '
      'Ouagadougou agreements and the governments of national unity, the election of 2010 and the post-electoral crisis, until Gbagbo\'s arrest '
      '(11 April 2011).',
      '自巴博就职（2000年10月）起：2002年9月叛乱与国家分裂，利纳-马库锡与瓦加杜古协议及民族团结政府，2010年选举与选后危机，至巴博被捕（2011年4月11日）止。', short=MANDS),
    P(2011, '', 'Ouattara\'s presidency', '瓦塔拉之总统任期',
      'From the end of the post-electoral crisis (April 2011): Ouattara\'s presidency, fast growth, the constitution of 2016 with a vice-president, '
      'and his third (2020) and fourth (2025) terms.',
      '自选后危机结束（2011年4月）起：瓦塔拉总统任期，经济快速增长，设副总统之2016年宪法，及其第三（2020年）与第四（2025年）任期。')],
    source=SRC[CIV], reason='re-phased (§1a)')
PHS[GHR] = d.rephase(GHR, [
    P(1957, 1960, 'The Ghanaian realm', '加纳王国时期',
      'From independence (6 March 1957): Elizabeth II as queen, Nkrumah\'s CPP government, the Preventive Detention Act (1958) and the Union of '
      'Independent African States with Guinea, until the republic (1 July 1960).',
      '自独立（1957年3月6日）起：伊丽莎白二世为女王，恩克鲁玛之人民大会党政府，《预防性拘留法》（1958年）与同几内亚之独立非洲国家联盟，至共和国（1960年7月1日）止。', short=WHOLE)],
    source=SRC[GHR], reason='re-phased (§1a)')
PHS[GHA] = d.rephase(GHA, [
    P(1960, 1964, 'Nkrumah\'s First Republic', '恩克鲁玛之第一共和国',
      'From the republic (1 July 1960): Nkrumah\'s executive presidency, the Union of African States, the Volta River project and the attempts on '
      'his life, until the one-party referendum (January 1964).',
      '自共和国（1960年7月1日）起：恩克鲁玛之行政总统制，非洲国家联盟，沃尔特河工程与针对其之刺杀，至一党制公投（1964年1月）止。', short=MAND2),
    P(1964, 1966, 'The CPP one-party state', '人民大会党一党制国家',
      'From the referendum of January 1964: the CPP as the only legal party, Nkrumah president for life, the Akosombo Dam (1965), until the coup '
      'of 24 February 1966.',
      '自1964年1月公投起：人民大会党为唯一合法政党，恩克鲁玛任终身总统，阿科松博水坝（1965年），至1966年2月24日政变止。', short=MAND2),
    P(1966, 1969, 'The National Liberation Council', '全国解放委员会',
      'From the coup of 24 February 1966: Ankrah\'s and Afrifa\'s National Liberation Council, the expulsion of aliens planned and the constitution '
      'of 1969, until the Second Republic (September 1969).',
      '自1966年2月24日政变起：安克拉与阿弗里法之全国解放委员会，1969年宪法，至第二共和国（1969年9月）止。', short=MAND2),
    P(1969, 1972, 'The Second Republic', '第二共和国',
      'From the elections of August 1969: Busia\'s Progress Party government under the Presidential Commission and President Akufo-Addo, the Aliens '
      'Compliance Order and the devaluation (1971), until the coup of 13 January 1972.',
      '自1969年8月选举起：总统委员会及阿库福-阿多总统下布西亚之进步党政府，外侨遵守令与货币贬值（1971年），至1972年1月13日政变止。', short=MAND2),
    P(1972, 1979, 'The NRC and SMC juntas', '全国救赎委员会与最高军事委员会军政府',
      'From the coup of 13 January 1972: Acheampong\'s National Redemption Council and Supreme Military Council, "Operation Feed Yourself", the '
      '"Union Government" referendum (1978), Akuffo\'s palace coup, the AFRC of June 1979 and the executions, until the Third Republic (September 1979).',
      '自1972年1月13日政变起：阿昌庞之全国救赎委员会与最高军事委员会，“自给自足行动”，“联合政府”公投（1978年），阿库福之宫廷政变，1979年6月武装部队革命委员会与处决，至第三共和国（1979年9月）止。', short=MAND2),
    P(1979, 1981, 'The Third Republic', '第三共和国',
      'From Limann\'s inauguration (24 September 1979): the PNP government and the economic collapse, until Rawlings\'s coup of 31 December 1981.',
      '自利曼就职（1979年9月24日）起：人民民族党政府与经济崩溃，至1981年12月31日罗林斯政变止。', short=MAND2),
    P(1981, 1993, 'The PNDC', '临时全国保卫委员会',
      'From the coup of 31 December 1981: Rawlings\'s Provisional National Defence Council, the famine and the expulsion of Ghanaians from Nigeria '
      '(1983), the Economic Recovery Programme, the constitution of 1992, until the Fourth Republic (7 January 1993).',
      '自1981年12月31日政变起：罗林斯之临时全国保卫委员会，饥荒与加纳人遭尼日利亚驱逐（1983年），经济复苏计划，1992年宪法，至第四共和国（1993年1月7日）止。'),
    P(1993, '', 'The Fourth Republic', '第四共和国',
      'From the constitution of 1992 (in force 7 January 1993): Rawlings\'s elected presidency, alternation between the NDC and the NPP from 2001, '
      'oil from 2010, the debt crisis of 2022 and Mahama\'s return (2025).',
      '自1992年宪法（1993年1月7日生效）起：罗林斯之民选总统任期，2001年起全国民主大会党与新爱国党轮流执政，2010年起产油，2022年债务危机与马哈马复任（2025年）。')],
    source=SRC[GHA], reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. new polities (X1329, X1330, X1333; W12; D2 a, D3 a, D4 a)
FAN = d.add_polity(
    fields=dict(name_en='Fante federation', name_zh='芳蒂联邦', region_id='reg.west_africa', present_day_codes='GHA', founder_en='', founder_zh='',
                evidence_tier='A', enwiki='Fante Confederacy', wikidata=''),
    spans=[dict(start=1700, end=1816, start_precision=CI, end_precision=EX, certainty=PR, source=FA_SRC,
                note_en=TAG[0] + 'The federation of the Fante towns under the Brafo and the council at Mankessim (X1329; S305 D3), tested by F3 under R2 a and '
                'added under I5 v1.12 (S310 D2 a): the council of the heads of Mankessim\'s quarters, each representing a Fante province, with the Brafo '
                'leading in war and in relations with outside powers, and the oath shrine of Nananom Mpow; from the civil war of the 1690s the Brafo of '
                'Abora led the federation (enwiki "Fante Confederacy"). Counted from about 1700, when the Brafo and the council had restored order and the '
                'federation began its campaigns of conquest (Asebu, Agona, Fetu; 1700–1724, Sanders), the defensive alliance of Fante, Assin and Fetu at Abora '
                '(June 1715) and the coastal coalition that closed the paths to Asante (1778, 1789). Ends with Asante\'s absorption of the Fante country '
                '(1806–1816: the Fante war leaders replaced by chiefs loyal to Kumasi, "an Ashanti province" after 1816). No ruler rows: the Brafos of the '
                '18th century are not named in the sources read; Anomabo\'s leaders (Eno Baisie Kurentsi, Amonu Kuma I) governed a member town. The modern '
                'Fante Confederacy of 1868–1873 is P01031 (succeeded_by, a gap of 52 years). Evidence tier A (I4 v1.24): Dutch and English company records.',
                note_zh=TAG[1] + '布拉福与曼凯西姆议事会治下之芳蒂诸城邦联邦（X1329；S305 D3），依R2 a以F3检验，依I5 v1.12增补（S310 D2 a）：曼凯西姆各区首领组成之议事会，各代表一芳蒂'
                '省份，布拉福主战事与对外关系，誓约神殿纳纳农·姆波；1690年代内战后由阿博拉之布拉福领导联邦（英文维基《芳蒂联盟》）。约自1700年起算，时布拉福与议事会已恢复秩序，联邦开始'
                '征伐（阿塞布、阿戈纳、费图；1700—1724年，桑德斯），芳蒂、阿辛与费图于阿博拉结防御同盟（1715年6月），沿海联盟阻断通往阿散蒂之道路（1778、1789年）。阿散蒂并吞芳蒂地区而止'
                '（1806—1816年：芳蒂军事首领为效忠库马西之酋长所替，1816年后为“阿散蒂一省”）。无统治者行：所读资料未载18世纪诸布拉福之名；阿诺马布之领袖（埃诺·拜西·库伦齐、阿莫努·库马'
                '一世）治理一成员城镇。1868—1873年之近代芳蒂联盟为P01031（继承者，相隔52年）。证据等级A（I4 v1.24）：荷兰与英国公司档案。')],
    phases=[P(1700, 1816, 'Abora\'s federation and the coastal coalition', '阿博拉之联邦与沿海联盟',
              'From about 1700: the conquests of Asebu, Agona and Fetu, the alliance with Assin (1715), Anomabo the chief port of the coast, the coalition '
              'against Asante, the Asante invasions of 1806–1807 and 1809–1816, until the Fante country became an Asante province (1816).',
              '约自1700年起：征服阿塞布、阿戈纳与费图，与阿辛结盟（1715年），阿诺马布为沿岸首要港口，反阿散蒂之联盟，阿散蒂1806—1807年与1809—1816年入侵，至芳蒂地区沦为阿散蒂一省（1816年）止。')],
    ratings={}, source=FA_SRC, reason_en='X1329 (S305 D3) tested, passed (W12): the Fante federation (S310 D2 a, c. 1700–1816)')
AKY = d.add_polity(
    fields=dict(name_en='Akyem Abuakwa', name_zh='阿基姆阿布阿夸', region_id='reg.west_africa', present_day_codes='GHA', founder_en='Ofori Panyin I',
                founder_zh='奥福里·帕宁一世', evidence_tier='A', enwiki='Akyem Abuakwa', wikidata='Q4702038'),
    spans=[dict(start=1733, end=1874, start_precision=CI, end_precision=EX, certainty=DI, source=AY_SRC,
                note_en=TAG[0] + 'The Akan kingdom of the Okyenhene at Kyebi (X1330; S305 D3), tested singly after c. 1730 under R2 a and added (S310 D3 a). '
                'Counted from the second house (Ofori Panyin I, c. 1733, enwiki\'s list; WorldStatesmen dates him 1704–1727), at the R2 a threshold: Akyem '
                'ruled Accra and the west of Akwamu after 1730. Asante conquered it in 1742 (E06599) and took tribute, but Akyem kept its own Okyenhenes, '
                'army and wars (with Akuapem against Asante in 1811 and 1814–1816; at Katamanso on the British side, 1826): a tributary phase (`vassal_of` '
                'Asante 1742–1826, `disputed`), not a gap (enwiki "Ashanti–Akim–Akwapim War": "never subdued by any power"). Ends with the proclamation of '
                'the Gold Coast Colony and its protectorate (24 July 1874; R3 a; enwiki "Akyem Abuakwa" names 1852, the British poll-tax ordinance; '
                'WorldStatesmen gives the protectorate from 1899). The two lists differ for 1704–1817 (rows `disputed`). Nominal start: c. 1500 (Kuntunkrunku, '
                'enwiki). Evidence tier A (I4 v1.24): Danish and Dutch records of Akyem at Accra.',
                note_zh=TAG[1] + '基比奥肯赫内之阿坎王国（X1330；S305 D3），依R2 a于约1730年后单独检验并增补（S310 D3 a）。自第二王系起算（奥福里·帕宁一世，约1733年，英文维基王表；'
                'WorldStatesmen作1704—1727年），合R2 a之门槛：1730年后阿基姆统治阿克拉与阿夸穆西部。1742年阿散蒂征服之（E06599）并取贡，然阿基姆保有自身之奥肯赫内、军队与战争'
                '（1811年及1814—1816年与阿夸平共抗阿散蒂；1826年于卡塔曼索站在英国一方）：为纳贡阶段（`藩属` 阿散蒂 1742—1826年，`存疑`），非中断（英文维基《阿散蒂—阿基姆—阿夸平战争》：'
                '“从未为任何势力所征服”）。黄金海岸殖民地及其保护地宣布成立而止（1874年7月24日；R3 a；英文维基《阿基姆阿布阿夸》作1852年，即英国人头税条例；WorldStatesmen作1899年起为'
                '保护地）。两王表于1704—1817年不一（各行`存疑`）。名义起始：约1500年（昆通克伦库，英文维基）。证据等级A（I4 v1.24）：丹麦与荷兰于阿克拉之阿基姆记载。')],
    phases=[P(1733, 1742, 'Akyem over Accra', '阿基姆统治阿克拉',
              'From the second house (c. 1733): Ofori Panyin I and Bakwante, Akyem\'s rule over Accra and the former Akwamu lands, until Asante\'s conquest (1742).',
              '自第二王系（约1733年）起：奥福里·帕宁一世与巴宽特，阿基姆统治阿克拉与原阿夸穆之地，至阿散蒂征服（1742年）止。',
              short=('a mandatory boundary at its end: the start of a dependency period (Ph2 d)', '止于强制分界：依附期开始（Ph2 d）')),
            P(1742, 1817, 'Tributary of Asante', '阿散蒂之纳贡国',
              'From Asante\'s conquest (1742): tribute to Kumasi, the Okyenhenes of the second house, the rising with Akuapem (1811) and the war of '
              '1814–1816, until the third house (Dokuaa, 1817).',
              '自阿散蒂征服（1742年）起：向库马西纳贡，第二王系诸奥肯赫内，与阿夸平共同起事（1811年）及1814—1816年战争，至第三王系（多夸，1817年）止。'),
            P(1817, 1826, 'Dokuaa under Asante', '阿散蒂治下之多夸',
              'From Dokuaa\'s accession (1817): the third house, Asante\'s supremacy on the coast, the First Anglo-Ashanti War, until Katamanso (1826).',
              '自多夸即位（1817年）起：第三王系，阿散蒂称霸沿岸，第一次英国—阿散蒂战争，至卡塔曼索（1826年）止。',
              short=('mandatory boundaries at both ends: a change of ruling house (Ph2 b) and the end of the dependency (Ph2 d)', '两端均为强制分界：王系更替（Ph2 b）与依附期结束（Ph2 d）')),
            P(1826, 1866, 'Free of Asante', '摆脱阿散蒂',
              'From the victory at Katamanso (1826): Dokuaa, Ofori Atta Panyin and Atta Obuom, the treaty of 1831, ties with the British forts and the '
              'Basel mission, until the fourth house (1866).',
              '自卡塔曼索之胜（1826年）起：多夸、奥福里·阿塔·帕宁与阿塔·奥布奥姆，1831年条约，与英国堡垒及巴塞尔传教会之联系，至第四王系（1866年）止。'),
            P(1866, 1874, 'Amoako Atta I', '阿莫阿科·阿塔一世',
              'From Amoako Atta I (July 1866): the fourth house, the Third Anglo-Ashanti War, until the Gold Coast Colony and protectorate (1874).',
              '自阿莫阿科·阿塔一世（1866年7月）起：第四王系，第三次英国—阿散蒂战争，至黄金海岸殖民地及保护地（1874年）止。',
              short=('a mandatory boundary at its start: a change of ruling house (Ph2 b)', '始于强制分界：王系更替（Ph2 b）'))],
    ratings={}, source=AY_SRC, reason_en='X1330 (S305 D3) tested, passed (W12): Akyem Abuakwa (S310 D3 a, c. 1733–1874)')
SAN = d.add_polity(
    fields=dict(name_en='Kingdom of Sanwi', name_zh='桑维王国', region_id='reg.west_africa', present_day_codes='CIV', founder_en='Amalaman Anoh',
                founder_zh='阿马拉曼·阿诺', evidence_tier='B', enwiki='Kingdom of Sanwi', wikidata='Q1322953'),
    spans=[dict(start=1740, end=1843, start_precision=CI, end_precision=EX, certainty=PR, source=SA_SRC,
                note_en=TAG[0] + 'The Agni (Anyi) kingdom of Sanwi at Krindjabo (X1333; S297 C024; S305 D3), tested singly and added (S310 D4 a): founded about 1740 '
                'by Anyi migrants from the Aowin country (enwiki), who subdued the Agoua at Diby and settled at Krindjabo under their first king Amalaman '
                'Anoh (enwiki "Krindjabo"). Earlier French contact (Aniaba, taken to Paris in 1687) belongs to the Assinie coast before the kingdom. A '
                'vassal of Asante in the early 19th century (enwiki; undated). Ends at the French protectorate treaty signed at Krindjabo on 4 July 1843 '
                'with King Amon N\'Douffou (R3 a; WorldStatesmen dates the treaties with Assinie and Sanwi 28 September 1843). WorldStatesmen\'s list of '
                'Ohenes is the only list for the 18th century; five reigns are undated. Evidence tier B (I4 v1.24): no contemporary record of the kingdom '
                'at the midpoint (1791).',
                note_zh=TAG[1] + '克林贾博之阿尼人桑维王国（X1333；S297 C024；S305 D3），单独检验并增补（S310 D4 a）：约1740年由来自阿奥温地区之阿尼移民所建（英文维基），其于迪比降服阿瓜人，'
                '在首王阿马拉曼·阿诺治下定居克林贾博（英文维基《克林贾博》）。较早之法国接触（1687年阿尼亚巴被带往巴黎）属建国前之阿西尼海岸。19世纪初为阿散蒂之藩属（英文维基；无确切年代）。'
                '1843年7月4日与国王阿蒙·恩杜福于克林贾博签订法国保护条约而止（R3 a；WorldStatesmen作1843年9月28日与阿西尼及桑维之条约）。WorldStatesmen之奥赫内王表为18世纪之唯一'
                '王表；五王无年代。证据等级B（I4 v1.24）：中点（1791年）时无该王国之同时代记载。')],
    phases=[P(1740, 1843, 'The Agni kingdom of Krindjabo', '克林贾博之阿尼王国',
              'From the Anyi settlement (c. 1740): Amalaman Anoh, Anon N\'Douffou I Kpangni, the kingdom between the Aby lagoon and the Bia, tribute to '
              'Asante in the early 19th century, until the French protectorate (1843).',
              '自阿尼人定居（约1740年）起：阿马拉曼·阿诺、阿农·恩杜福一世·克潘尼，阿比潟湖与比亚河间之王国，19世纪初向阿散蒂纳贡，至法国保护（1843年）止。')],
    ratings={}, source=SA_SRC, reason_en='X1333 (S297 C024; S305 D3) tested, passed (W12): the Kingdom of Sanwi (S310 D4 a, c. 1740–1843)')
NEW = [FAN, AKY, SAN]
SRC.update({FAN: FA_SRC, AKY: AY_SRC, SAN: SA_SRC})
ALL = LEG + NEW
d.add_relation(FAN, FAC, 'succeeded_by', certainty=DI, source=FA_SRC,
               note_en='The Fante towns again in confederation at Mankessim (1868), 52 years after Asante\'s absorption of the federation (enwiki "Fante Confederacy")',
               note_zh='芳蒂诸城镇于曼凯西姆再度结盟（1868年），距阿散蒂并吞联邦52年（英文维基《芳蒂联盟》）')
d.add_relation(AKY, ASA, 'vassal_of', start='1742', end='1826', certainty=DI, source=AY_SRC,
               note_en='Tribute to Asante after the conquest of 1742 until Katamanso (1826); its own Okyenhenes, army and wars throughout',
               note_zh='1742年被征服后向阿散蒂纳贡，至卡塔曼索（1826年）；始终保有自身之奥肯赫内、军队与战争')

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [(' (Governor of the Independent State of Maryland in Liberia from ', '（利比里亚之马里兰独立州总督，自'), (' (in exile from ', '（流亡，自'),
       (' (prime minister from ', '（总理，自'), (' (president of the National Committee for Public Salvation to ', '（全国救国委员会主席，至'),
       (' (chairman of the National Reformation Council)', '（全国改革委员会主席）'), (' (retired)', '（退休）'),
       (' (Greater Liberia: the NPRAG established early ', '（大利比里亚：全国爱国重建议会政府建立于'), (', ceased ', '初，终止于'),
       (' (conflicting claims to ', '（对立主张，至'), (' (Owusu Akyem "Tenten")', '（奥武苏·阿基姆“滕滕”）'),
       ('the first king (enwiki "Krindjabo")', '首王（英文维基《克林贾博》）'), ('signed the French protectorate treaty at Krindjabo on ', '于克林贾博签订法国保护条约，'),
       (' (enwiki "Krindjabo")', '（英文维基《克林贾博》）'),
       ('the same dates', '日期同'), ('not listed', '未列'), (' (acting)', '（代理）'), (' (in exile)', '（流亡）'), (' (one row)', '（一行）'),
       ('one row from ', '一行，自'), ('chairman of the NLC ', '全国解放委员会主席'), ('Presidential Commission ', '总统委员会主席'),
       ('NRC to ', '全国救赎委员会主席，至'), ('SMC from ', '最高军事委员会主席，自'), ('head of state from ', '国家元首，自'),
       ('PNDC ', '临时全国保卫委员会主席'), ('AFRC ', '武装部队革命委员会主席'), ('NPRC ', '全国临时执政委员会主席'), ('SCS ', '最高国务委员会主席'),
       ('NRC ', '全国改革委员会主席'), ('suspended from ', '自'), (' (suspended)', '（停职）'), ('prime minister ', '总理'), ('president from ', '总统，自'),
       ('president ', '总统'), ('governor ', '总督'), ('in dissidence from ', '自'), (' as a rival', '起为对立方'), ('in opposition to ', '至'),
       (' as the recognised president', '为受承认之总统'), ('head of the Provisional Government from ', '临时政府首脑，自'),
       (', President in Gbarnga from ', '，于加尔加任总统，自'), ('President from ', '总统，自'),
       ('dates unknown', '年代不详'), ('reign of ', '在位'), (' years', '年'), (' (usurper)', '（篡位者）'), (' (regent)', '（摄政）'),
       ('three times: ', '三度在位：'), ('twice: ', '两度在位：'), ('third house', '第三王系'), ('second house', '第二王系'), ('fourth house', '第四王系'),
       (' (deposed)', '（被废）'), (' (died)', '（卒）'), (' (resigned)', '（辞职）'), (' (assassinated)', '（遇刺）'), (' (killed)', '（被杀）'),
       ('c. ', '约'), ('?', '？'), (' from ', '自'), (' to ', '至'), ('; ', '；'), (' and ', '与'), ('acting', '代理'), (', ', '，')]
def zhd(t):
    for a, b in PHR:
        t = t.replace(a, b)
    M_ = '|'.join(MON)
    t = re.sub(r'(?<!\d)(\d{1,2}) (%s)–(\d{1,2}) (%s) (\d{4})' % (M_, M_), lambda m: f'{m[5]}年{MON[m[2]]}月{m[1]}日—{MON[m[4]]}月{m[3]}日', t)
    t = re.sub(r'(?<!\d)(\d{1,2})–(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[4]}年{MON[m[3]]}月{m[1]}—{m[2]}日', t)
    t = re.sub(r'(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[3]}年{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s) (\d{4})' % M_, lambda m: f'{m[2]}年{MON[m[1]]}月', t)
    t = re.sub(r'(\d{1,2}) (%s)' % M_, lambda m: f'{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(\d{4})(?![\d年月])', lambda m: m[0] + '年', t)
    return t.replace('–', '—').replace(' (', '（').replace('(', '（').replace(')', '）')
def R(pid_, rid, name, zh, s, e, cert, le, we, x=('', ''), title='title.president', role='head_of_state', acting=F, src=None, sp='', ep=''):
    """rid None = add. le, we: list dates (enwiki, WorldStatesmen), converted to Chinese; x: (en, zh) remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {le}; WorldStatesmen: {we}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{zhd(le)}；WorldStatesmen：{zhd(we)}' + (f'。{x[1]}' if x[1] else '')
    f = dict(start=str(s), end='' if e is None else str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert RUL[rid]['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, alt_name_en='', alt_name_zh='', **f)
        N_ADD += 1
def DEL(rid, reason, src):
    global N_DEL
    d.delete_ruler(rid, reason=reason, source=src)
    N_DEL += 1
SAME = 'the same dates'
HS, HG, ER, MO, GG, RC = 'head_of_state', 'head_of_government', 'effective_ruler', 'monarch', 'governor_general', 'rival_claimant'
PRS, PM = 'title.president', 'title.prime_minister'

# --- Liberia: 32 rows checked (dates to the day in both lists); the rival claims of 1990 added (D1 a)
assert len(d.rulers(LBR)) == 32
LIB = [('R018288', 1848, 1856, '3 January 1848–7 January 1856', 'Republican Party (WorldStatesmen: Administration Party); governor of the Commonwealth from 1841', '共和党（WorldStatesmen作行政党）；1841年起任联邦总督'),
       ('R018289', 1856, 1864, '7 January 1856–4 January 1864', '', ''),
       ('R018290', 1864, 1868, '4 January 1864–6 January 1868', '', ''),
       ('R018291', 1868, 1870, '6 January 1868–3 January 1870', 'First time', '第一次'),
       ('R018292', 1870, 1871, '3 January 1870–26 October 1871 (deposed)', 'The first True Whig president; deposed (the Chief Executive Committee, 9 days, not entered)', '首位真正辉格党总统；被废（最高执行委员会，9日，未录）'),
       ('R018293', 1871, 1872, '4 November 1871–1 January 1872', 'Completed Roye\'s term as vice-president', '以副总统身份完成罗伊之任期'),
       ('R018294', 1872, 1876, '1 January 1872–3 January 1876', 'Second time', '第二次'),
       ('R018295', 1876, 1878, '3 January 1876–7 January 1878', 'Second time; the last Republican president', '第二次；末任共和党总统'),
       ('R018296', 1878, 1883, '7 January 1878–20 January 1883 (resigned)', 'True Whig rule continuous from his presidency', '真正辉格党自其任期起连续执政'),
       ('R018297', 1883, 1884, '20 January 1883–7 January 1884', '', ''),
       ('R018298', 1884, 1892, '7 January 1884–4 January 1892', '', ''),
       ('R018299', 1892, 1896, '4 January 1892–12 November 1896 (died)', '', ''),
       ('R018300', 1896, 1900, '12 November 1896–11 December 1900 (resigned)', '', ''),
       ('R018301', 1900, 1904, '11 December 1900–4 January 1904', '', ''),
       ('R018302', 1904, 1912, '4 January 1904–1 January 1912', '', ''),
       ('R018303', 1912, 1920, '1 January 1912–5 January 1920', '', ''),
       ('R018304', 1920, 1930, '5 January 1920–3 December 1930 (resigned)', 'Resigned over the forced-labour scandal', '因强迫劳动丑闻辞职'),
       ('R018305', 1930, 1944, '3 December 1930–3 January 1944', '', ''),
       ('R018306', 1944, 1971, '3 January 1944–23 July 1971 (died)', '', ''),
       ('R018307', 1971, 1980, '23 July 1971–12 April 1980 (assassinated)', 'Killed in the coup', '于政变中被杀')]
for rid, s, e, le, xe, xz in LIB:
    R(LBR, rid, None, None, s, e, C, le, SAME, x=(xe, xz))
R(LBR, 'R018308', None, None, 1980, 1986, C, '12 April 1980–6 January 1986', SAME,
  x=('Head of state and chairman of the People\'s Redemption Council', '国家元首兼人民救赎委员会主席'), title='title.chairman_of_peoples_redemption_council')
R(LBR, 'R018309', None, None, 1986, 1990, C, '6 January 1986–9 September 1990 (killed)', SAME,
  x=('Elected in 1985 (a rigged count); captured and killed by Prince Johnson\'s INPFL', '1985年当选（计票舞弊）；为普林斯·约翰逊之独立全国爱国阵线俘杀'))
R(LBR, 'R018310', None, None, 1990, 1994, C, '9 September 1990–7 March 1994', '22 November 1990–7 March 1994 (in exile from 2 September 1990)',
  x=('President of the Interim Government of National Unity, recognised by ECOWAS and seated in Monrovia under ECOMOG', '全国团结临时政府总统，受西共体承认，在西非维和部队保护下驻蒙罗维亚'),
  title='title.president_of_interim_government_of_national_unity')
for rid, s, e, le, xe, xz in [('R018311', 1994, 1995, '7 March 1994–1 September 1995', '', ''), ('R018312', 1995, 1996, '1 September 1995–3 September 1996', 'Taylor and the other faction leaders sat on the Council of State', '泰勒与其他派系领袖为国务委员会成员'),
                              ('R018313', 1996, 1997, '3 September 1996–2 August 1997', 'The first woman head of state in Africa in modern times', '近代非洲首位女性国家元首')]:
    R(LBR, rid, None, None, s, e, C, le, SAME, x=(xe, xz), title='title.chairman_of_council_of_state')
R(LBR, 'R018314', None, None, 1997, 2003, C, '2 August 1997–11 August 2003 (resigned)', SAME, x=('Elected 1997; went into exile in Nigeria; convicted by the Special Court for Sierra Leone (2012)', '1997年当选；流亡尼日利亚；为塞拉利昂特别法庭定罪（2012年）'))
R(LBR, 'R018315', None, None, 2003, 2003, C, '11 August–14 October 2003 (resigned)', SAME, x=('Vice-president who completed the interim under the peace agreement', '依和平协议完成临时任期之副总统'))
R(LBR, 'R018316', None, None, 2003, 2006, C, '14 October 2003–16 January 2006', SAME, x=('Chairman of the National Transitional Government of Liberia', '利比里亚全国过渡政府主席'), title='title.chairman_of_transitional_government')
R(LBR, 'R018317', None, None, 2006, 2018, C, '16 January 2006–22 January 2018', SAME, x=('Elected 2005 and 2011; the first woman elected head of state in Africa', '2005与2011年当选；非洲首位民选女性国家元首'))
R(LBR, 'R018318', None, None, 2018, 2024, C, '22 January 2018–22 January 2024', SAME, x=('Elected 2017', '2017年当选'))
R(LBR, 'R018319', None, None, 2024, None, C, '22 January 2024–', SAME, x=('Elected 2023; in office in November 2026 (news reports)', '2023年当选；2026年11月在任（新闻报道）'), src=SRCN[LBR])
R(LBR, None, 'Charles Taylor', '查尔斯·泰勒', 1990, 1994, C, 'not listed (Greater Liberia: the NPRAG established early 1991, ceased 1994)',
  'head of the Provisional Government from 27 July 1990, President in Gbarnga from 21 October 1990',
  x=('Rival government of the NPFL at Gbarnga, claiming to be the government of the Republic of Liberia and holding most of the country (S217 R3 a; '
     'S310 D1 a); the row ends with the Liberia National Transitional Government (March 1994)', '全国爱国阵线于加尔加之敌对政府，自称利比里亚共和国政府，据有全国大部（S217 R3 a；'
     'S310 D1 a）；本行止于利比里亚全国过渡政府成立（1994年3月）'), title='title.president_of_the_nprag', role=RC)
R(LBR, None, 'Prince Johnson', '普林斯·约翰逊', 1990, 1990, C, 'not listed', 'President from 9 September 1990 (conflicting claims to 22 November 1990)',
  x=('Leader of the INPFL, which held part of Monrovia and killed Doe; claimed the presidency until the IGNU was installed (David Nimley\'s claim for '
     'Doe\'s Ruling Council of State, also listed by WorldStatesmen, held only the Executive Mansion and is not entered)', '独立全国爱国阵线领袖，据蒙罗维亚一部并杀多伊；'
     '自称总统至全国团结临时政府就位（WorldStatesmen亦列多伊之国家执政委员会之戴维·尼姆利，仅据总统府，未录）'), role=RC)

# --- Maryland: 3 rows checked
assert len(d.rulers(MDL)) == 3
R(MDL, 'R018561', None, None, 1854, 1854, C, '1852–8 June 1854 (Governor of the Independent State of Maryland in Liberia from 29 May 1854)', 'acting from 9 June 1851 to 1 June 1854',
  x=('Governor of the colony from 1852 who carried it into independence (a full appointment, entered however short)', '自1852年任殖民地总督，领其独立（正式任命，虽短亦录）'), title='title.governor')
R(MDL, 'R018562', 'William A. Prout', '威廉·A·普劳特', 1854, 1856, C, '8 June 1854–April 1856', SAME, x=('The first governor elected under the constitution', '依宪法选出之首任总督'), title='title.governor')
R(MDL, 'R018563', None, None, 1856, 1857, C, 'April 1856–18 March 1857', 'April 1856–3 March 1857 (acting to 3 August 1856)',
  x=('Asked Liberia for help against the Grebo and agreed to annexation', '求援于利比里亚以抗格雷博人，同意并入'), title='title.governor')

# --- Ghana (realm): 4 rows checked, Korsah added
assert len(d.rulers(GHR)) == 4
R(GHR, 'R021388', None, None, 1957, 1960, C, '6 March 1957–1 July 1960', SAME, x=('Queen of Ghana from 27 July 1957 (WorldStatesmen)', '1957年7月27日起称加纳女王（WorldStatesmen）'), title='title.queen', role=MO)
R(GHR, 'R021387', 'Charles Arden-Clarke', '查尔斯·阿登-克拉克', 1957, 1957, C, '6 March–14 May 1957', '6 March–15 May 1957', x=('The last colonial governor', '末任殖民地总督'), title='title.governor_general', role=GG)
R(GHR, None, 'Kobina Arku Korsah', '科比纳·阿库·科尔萨', 1957, 1957, C, '14 May–13 November 1957 (acting)', '15 May–13 November 1957 (acting)',
  x=('Chief justice, acting governor-general', '首席大法官，代理总督'), title='title.governor_general', role=GG, acting=T)
R(GHR, 'R021389', 'William Hare, 5th Earl of Listowel', '第五代利斯托韦尔伯爵威廉·黑尔', 1957, 1960, C, '13 November 1957–1 July 1960', '13 November 1957–30 June 1960', x=('', ''), title='title.governor_general', role=GG)
R(GHR, 'R021390', None, None, 1957, 1960, C, '6 March 1957–1 July 1960', 'prime minister 21 March 1952–30 June 1960', x=('Leader of the CPP; prime minister of the colony from 1952', '人民大会党领袖；1952年起任殖民地总理'), title=PM, role=HG)

# --- Ghana (republic): 15 rows checked; Afrifa's commission, Acheampong's SMC and Rawlings's presidency added
assert len(d.rulers(GHA)) == 15
R(GHA, 'R021522', None, None, 1960, 1966, C, '1 July 1960–24 February 1966 (deposed)', SAME,
  x=('Life chairman of the CPP, the only legal party from 1964 (no separate party-leader row); deposed while in Beijing', '人民大会党终身主席，1964年起为唯一合法政党（不另列党领导人）；访北京时被推翻'))
R(GHA, 'R021523', None, None, 1966, 1969, C, '24 February 1966–2 April 1969 (resigned)', SAME, x=('Resigned over a bribery scandal', '因受贿丑闻辞职'), title='title.chairman_of_the_nlc_ghana')
R(GHA, 'R021524', None, None, 1969, 1969, C, '2 April–3 September 1969', SAME, x=('', ''), title='title.chairman_of_the_nlc_ghana')
R(GHA, None, 'Akwasi Afrifa', '阿夸西·阿弗里法', 1969, 1970, C, '3 September 1969–7 August 1970', SAME,
  x=('The three-man Presidential Commission exercised the presidency under the constitution of 1969 (Ollennu acting 24 days, not entered)', '三人总统委员会依1969年宪法行使总统职权（奥伦努代理24日，未录）'),
  title='title.chairman_of_the_presidential_commission_ghana')
R(GHA, 'R021526', None, None, 1970, 1972, C, '31 August 1970–13 January 1972 (deposed)', SAME, x=('Ceremonial president of the parliamentary republic', '议会共和制之礼仪性总统'))
R(GHA, 'R021525', None, None, 1969, 1972, C, '1 October 1969–13 January 1972 (deposed)', '3 September 1969–13 January 1972', x=('Progress Party government; deposed while abroad', '进步党政府；在国外时被推翻'), title=PM, role=HG)
R(GHA, 'R021527', None, None, 1972, 1975, C, 'one row from 13 January 1972 to 5 July 1978', 'NRC to 9 October 1975, head of state from 18 April 1972',
  x=('Chairman of the National Redemption Council', '全国救赎委员会主席'), title='title.chairman_of_the_nrc_ghana')
R(GHA, None, 'Ignatius Kutu Acheampong', '伊格内修斯·库图·阿昌庞', 1975, 1978, C, 'one row from 13 January 1972 to 5 July 1978', 'SMC from 9 October 1975 to 5 July 1978',
  x=('Chairman of the Supreme Military Council; removed by his colleagues (executed 1979)', '最高军事委员会主席；为同僚所撤（1979年被处决）'), title='title.chairman_of_the_smc_ghana')
R(GHA, 'R021528', None, None, 1978, 1979, C, '5 July 1978–4 June 1979 (deposed)', SAME, x=('Executed after the AFRC coup', '武装部队革命委员会政变后被处决'), title='title.chairman_of_the_smc_ghana')
R(GHA, 'R021529', None, None, 1979, 1979, C, '4 June–24 September 1979', SAME, x=('Handed over to the elected president', '交权于民选总统'), title='title.chairman_of_the_afrc_ghana')
R(GHA, 'R021530', None, None, 1979, 1981, C, '24 September 1979–31 December 1981 (deposed)', SAME, x=('People\'s National Party', '人民民族党'))
R(GHA, 'R021531', None, None, 1981, 1993, C, '31 December 1981–7 January 1993', SAME, x=('', ''), title='title.chairman_of_the_pndc')
R(GHA, None, 'Jerry Rawlings', '杰里·罗林斯', 1993, 2001, C, '7 January 1993–7 January 2001', SAME, x=('Elected 1992 and 1996 for the NDC', '代表全国民主大会党于1992与1996年当选'))
for rid, s, e, le, xe, xz in [('R021532', 2001, 2009, '7 January 2001–7 January 2009', 'NPP; elected 2000 and 2004', '新爱国党；2000与2004年当选'),
                              ('R021533', 2009, 2012, '7 January 2009–24 July 2012 (died)', 'NDC', '全国民主大会党'),
                              ('R021534', 2012, 2017, '24 July 2012–7 January 2017', 'First time', '第一次'),
                              ('R021535', 2017, 2025, '7 January 2017–7 January 2025', 'NPP; elected 2016 and 2020', '新爱国党；2016与2020年当选')]:
    R(GHA, rid, None, None, s, e, C, le, SAME, x=(xe, xz))
R(GHA, 'R021536', None, None, 2025, None, C, '7 January 2025–', SAME, x=('Second time; in office in November 2026 (news reports)', '第二次；2026年11月在任（新闻报道）'), src=SRCN[GHA])

# --- Sierra Leone (realm): 9 rows checked; Juxon-Smith's governor-general row deleted (in neither list), his other row retitled
assert len(d.rulers(SLR)) == 9
R(SLR, 'R021577', None, None, 1961, 1971, C, '27 April 1961–19 April 1971', SAME,
  x=('Queen of Sierra Leone from 4 January 1962; head of state also under the National Reformation Council (1967–1968), when the governor-general was suspended',
     '1962年1月4日起称塞拉利昂女王；全国改革委员会时期（1967—1968年）总督停职，仍为国家元首'), title='title.queen', role=MO)
R(SLR, 'R021575', None, None, 1961, 1962, C, '27 April 1961–5 May 1962', SAME, x=('The last colonial governor', '末任殖民地总督'), title='title.governor_general', role=GG)
R(SLR, 'R021578', None, None, 1962, 1967, C, '5 May 1962–23 March 1967', '5 May 1962–22 April 1968 (acting to 11 July 1962; suspended from 23 March 1967)',
  x=('Removed from office by the coup; the row ends with his suspension', '为政变所撤；本行止于停职'), title='title.governor_general', role=GG)
R(SLR, 'R021582', None, None, 1968, 1971, C, '22 March 1968–31 March 1971', '23 April 1968–31 March 1971 (acting to 29 September 1970)',
  x=('Acting until 1970 (one row); enwiki\'s start predates the counter-coup and is read as April (Cole acting 19 days, not entered)', '至1970年为代理（一行）；英文维基之起始早于反政变，读作4月（科尔代理19日，未录）'),
  title='title.governor_general', role=GG)
R(SLR, 'R021576', None, None, 1961, 1964, C, '27 April 1961–28 April 1964 (died)', 'prime minister 9 July 1960–28 April 1964', x=('SLPP; chief minister from 1954', '塞拉利昂人民党；1954年起任首席部长'), title=PM, role=HG)
R(SLR, 'R021579', None, None, 1964, 1967, C, '28 April 1964–21 March 1967', '29 April 1964–21 March 1967', x=('Lost the election of March 1967 (Stevens prime minister for minutes, not entered)', '于1967年3月选举中落败（史蒂文斯任总理仅数分钟，未录）'), title=PM, role=HG)
DEL('R021580', 'Andrew Juxon-Smith was never governor-general: both lists name him chairman of the National Reformation Council (his other row, retitled, S310)', SRC[SLR])
R(SLR, 'R021581', None, None, 1967, 1968, C, '28 March 1967–18 April 1968 (deposed)', '27 March 1967–18 April 1968 (chairman of the National Reformation Council)',
  x=('Head of the junta, listed by both as head of government (Lansana 2 days, Leigh or Genda 5 days and Bangura or Conteh 4 days, not entered)', '军政府首脑，两表均列为政府首脑（兰萨纳2日、利或根达5日、班古拉或孔特4日，未录）'),
  title='title.chairman_of_the_nrc_sierra_leone', role=HG)
R(SLR, 'R021583', None, None, 1968, 1971, C, '26 April 1968–21 April 1971', SAME, x=('APC; prime minister of the realm until the republic', '全国人民大会党；任王国总理至共和国'), title=PM, role=HG)

# --- Sierra Leone (republic): 9 rows checked; junta titles set
assert len(d.rulers(SLE)) == 9
R(SLE, 'R022107', None, None, 1971, 1985, C, '21 April 1971–28 November 1985 (retired)', SAME,
  x=('Executive president with appointed prime ministers to 1978 (president only, A.3); leader of the APC, the only legal party from 1978 (no separate party-leader row) (Cole acting 2 days, not entered)',
     '至1978年为行政总统，总理由其任命（仅列总统，A.3）；全国人民大会党领袖，1978年起为唯一合法政党（不另列党领导人）（科尔代理2日，未录）'))
R(SLE, 'R022108', None, None, 1985, 1992, C, '28 November 1985–29 April 1992 (deposed)', SAME, x=('Chosen by Stevens; deposed by the NPRC', '史蒂文斯所选；为全国临时执政委员会所推翻'))
R(SLE, 'R022109', None, None, 1992, 1996, C, '1 May 1992–16 January 1996 (deposed)', 'NPRC 1 May 1992, head of state from 6 May 1992 to 16 January 1996',
  x=('Chairman of the National Provisional Ruling Council (Kanu of the NPDC 2 days, not entered)', '全国临时执政委员会主席（全国临时防务委员会之卡努2日，未录）'), title='title.chairman_of_the_nprc')
R(SLE, 'R022110', None, None, 1996, 1996, C, '16 January–29 March 1996', '17 January–29 March 1996', x=('Chairman of the Supreme Council of State; handed over to the elected president', '最高国务委员会主席；交权于民选总统'),
  title='title.chairman_of_the_supreme_council_of_state_sierra_leone')
R(SLE, 'R022111', None, None, 1996, 1997, C, '29 March 1996–25 May 1997 (deposed)', SAME, x=('SLPP; elected 1996; in exile at Conakry under the AFRC', '塞拉利昂人民党；1996年当选；武装部队革命委员会时期流亡科纳克里'))
R(SLE, 'R022112', None, None, 1997, 1998, C, '25 May 1997–12 February 1998', 'AFRC 26 May 1997, head of state from 17 June 1997 to 13 February 1998',
  x=('Chairman of the Armed Forces Revolutionary Council, driven out by ECOMOG', '武装部队革命委员会主席，为西非维和部队驱逐'), title='title.chairman_of_the_afrc_sierra_leone')
R(SLE, 'R022113', None, None, 1998, 2007, C, '13 February 1998–17 September 2007', SAME, x=('Second time; restored by ECOMOG (in Freetown from 10 March 1998); re-elected 2002', '第二次；为西非维和部队复位（1998年3月10日返回弗里敦）；2002年连任'))
R(SLE, 'R022114', None, None, 2007, 2018, C, '17 September 2007–4 April 2018', SAME, x=('APC; elected 2007 and 2012', '全国人民大会党；2007与2012年当选'))
R(SLE, 'R022115', None, None, 2018, None, C, '4 April 2018–', SAME, x=('SLPP; elected 2018 and 2023; in office in November 2026 (news reports)', '塞拉利昂人民党；2018与2023年当选；2026年11月在任（新闻报道）'), src=SRCN[SLE])

# --- Côte d'Ivoire: 5 rows checked; Gbagbo's months as a rival added
assert len(d.rulers(CIV)) == 5
R(CIV, 'R021512', None, None, 1960, 1993, C, '3 November 1960–7 December 1993 (died)', '7 December 1960–7 December 1993 (prime minister from 30 April 1959)',
  x=('Leader of the PDCI, the only legal party to 1990 (no separate party-leader row); the row starts with independence (August 1960), when he was head of the government', '科特迪瓦民主党领袖，该党至1990年为唯一合法政党（不另列党领导人）；本行始于独立（1960年8月），时任政府首脑'))
R(CIV, 'R021513', None, None, 1993, 1999, C, '7 December 1993–24 December 1999 (deposed)', SAME, x=('Succeeded as speaker of the assembly; elected 1995', '以议长身份继任；1995年当选'))
R(CIV, 'R021514', None, None, 1999, 2000, C, '24 December 1999–26 October 2000', '24 December 1999–26 October 2000 (president of the National Committee for Public Salvation to 27 December 1999)',
  x=('Head of the junta; fled after claiming victory in the election of October 2000', '军政府首脑；于2000年10月选举宣称获胜后出逃'), title='title.chairman_of_ncps')
R(CIV, 'R021515', None, None, 2000, 2010, C, '26 October 2000–11 April 2011', '26 October 2000–11 April 2011 (in dissidence from 4 December 2010)',
  x=('FPI; the row ends when the Constitutional Council proclaimed him re-elected against the electoral commission\'s result (4 December 2010)', '伊沃里人民阵线；本行止于宪法委员会违背选举委员会结果宣布其连任（2010年12月4日）'))
R(CIV, None, 'Laurent Gbagbo', '洛朗·巴博', 2010, 2011, C, '26 October 2000–11 April 2011 (one row)', 'in dissidence from 4 December 2010 to 11 April 2011',
  x=('Held Abidjan, the army and the presidency against the internationally recognised Ouattara until his arrest (11 April 2011)', '与国际承认之瓦塔拉对峙，据阿比让、军队与总统府，至被捕（2011年4月11日）'), role=RC)
R(CIV, 'R021516', None, None, 2010, None, C, '4 December 2010–', '4 December 2010– (in opposition to 11 April 2011)',
  x=('Recognised by the electoral commission, the UN, the AU and ECOWAS from 4 December 2010, in control from 11 April 2011; re-elected 2015, 2020 and 2025; in office in November 2026 (news reports)',
     '2010年12月4日起受选举委员会、联合国、非盟与西共体承认，2011年4月11日起掌控全国；2015、2020与2025年连任；2026年11月在任（新闻报道）'), src=SRCN[CIV])

# --- Akyem Abuakwa (added; D3 a): enwiki's list with WorldStatesmen's dates in the notes
OK = 'title.okyenhene'
for nm, zh, s, e, sp, ep, cert, le, we, xe, xz in [
        ('Ofori Panyin I', '奥福里·帕宁一世', 1733, 1738, CI, CI, DI, 'c. 1733–c. 1738 (second house)', '1704–April 1727', 'Founder of the second house; moved the capital to Kyebi', '第二王系之祖；迁都基比'),
        ('Bakwante', '巴宽特', 1738, 1742, CI, EX, DI, 'c. 1738–1742', 'not listed', '', ''),
        ('Pobi Asomaning II', '波比·阿索马宁二世', 1742, 1744, EX, CI, DI, '1742–c. 1744', '1742–1765', 'Reigned when Asante conquered Akyem (1742)', '阿散蒂征服阿基姆（1742年）时在位'),
        ('Owusu Akyem Ohenkoko', '奥武苏·阿基姆·奥亨科科', 1744, 1750, CI, CI, DI, 'c. 1744–c. 1750', '1727–1742 (Owusu Akyem "Tenten")', 'The "Red King"', '“红王”'),
        ('Twum Ampofo I', '特武姆·安波福一世', 1750, 1760, CI, CI, DI, 'c. 1750–c. 1760', 'three times: 1765–1772, 1783, 1790–1801', '', ''),
        ('Obirikorang Aboree', '奥比里科朗·阿博雷', 1760, 1770, CI, EX, DI, 'c. 1760–1770', 'twice: 1772–1783, 1783–1790', '', ''),
        ('Saforo Apraku', '萨福罗·阿普拉库', 1770, '', EX, 'unknown', DI, '1770–?', '1801–1807', '', ''),
        ('Atta Wusu Yiakosan', '阿塔·武苏·亚科桑', '', 1811, 'unknown', EX, DI, '?–1811', '1807–September 1811 (died)', 'Rose with Akuapem against Asante (1811)', '与阿夸平共同起兵反阿散蒂（1811年）'),
        ('Asare Bediako Kwadwo Kuma', '阿萨雷·贝迪亚科·夸德沃·库马', 1811, 1811, EX, EX, PR, '1811', '1811 (usurper)', '', ''),
        ('Kofi Asante Bayinyiye', '科菲·阿桑特·巴因伊耶', 1811, 1815, EX, CI, DI, '1811–c. 1815', '1811–1816', 'Fought Asante in the war of 1814–1816', '于1814—1816年战争中抗阿散蒂'),
        ('Twum Ampofo II', '特武姆·安波福二世', 1815, 1817, CI, EX, DI, 'c. 1815–1817', '1816–1817', 'The last of the second house', '第二王系末王'),
        ('Dokuaa', '多夸', 1817, 1835, EX, EX, PR, '1817–1835 (third house)', '1817–1835 (regent)', 'Afia Dokuaa, a woman, ruler in enwiki and regent in WorldStatesmen; led Akyem at Katamanso (1826)', '阿菲娅·多夸，女性，英文维基作统治者，WorldStatesmen作摄政；1826年率阿基姆参与卡塔曼索之战'),
        ('Ofori Atta Panyin', '奥福里·阿塔·帕宁', 1835, 1859, EX, EX, C, '1835–March 1859', '1835–March 1859', '', ''),
        ('Atta Obuom', '阿塔·奥布奥姆', 1859, 1866, EX, EX, C, 'May 1859–May 1866', 'March 1859–May 1866', 'The last of the third house', '第三王系末王'),
        ('Amoako Atta I', '阿莫阿科·阿塔一世', 1866, 1874, EX, EX, C, 'July 1866–2 February 1887 (fourth house)', 'May 1866–2 February 1887',
         'The row ends with the Gold Coast Colony and protectorate (1874); in exile at Lagos 1880–1885', '本行止于黄金海岸殖民地及保护地（1874年）；1880—1885年流亡拉各斯')]:
    R(AKY, None, nm, zh, s, e, cert, le, we, x=(xe, xz), title=OK, role=MO, sp=sp, ep=ep)

# --- Sanwi (added; D4 a): WorldStatesmen's Ohenes, enwiki for the first king and the treaty of 1843
OH = 'title.ohene_of_sanwi'
for nm, zh, s, e, sp, ep, cert, le, we, xe, xz in [
        ('Amalaman Anoh', '阿马拉曼·阿诺', 1740, '', CI, 'unknown', PR, 'the first king (enwiki "Krindjabo")', 'c. 1740–', 'Led the Anyi to Krindjabo', '率阿尼人至克林贾博'),
        ('Anon N\'Douffou I Kpangni', '阿农·恩杜福一世·克潘尼', 1751, 1779, CI, EX, PR, 'not listed', '1751?–1779', '"The Great"', '“大王”'),
        ('Assemien Dihyé', '阿塞米安·迪耶', 1779, 1791, EX, EX, PR, 'not listed', '1776–1791', 'WorldStatesmen\'s start overlaps his predecessor; the row starts in 1779', 'WorldStatesmen之起始与前王重叠；本行始于1779年'),
        ('Assemin Dihiye', '阿塞明·迪希耶', '', 1834, 'unknown', EX, PR, 'not listed', '?–1834 (died)',
         'After Assemien Dihyé WorldStatesmen lists five undated reigns, not entered: Malan Alloua (a woman; a queen mother in enwiki "Krindjabo"), Kodja Assi, Kodjo Adou (6 years), a vacancy (10 years), Amon Koutoua I and Koua Malan (7 years)',
         '阿塞米安·迪耶之后WorldStatesmen列五位无年代之王，未录：马兰·阿卢瓦（女性；英文维基《克林贾博》作王太后）、科贾·阿西、科乔·阿杜（6年）、空位（10年）、阿蒙·库图瓦一世与夸·马兰（7年）'),
        ('Amon Kadgo', '阿蒙·卡德戈', 1834, 1840, EX, EX, PR, 'not listed', '1834–1840', 'Followed by a vacancy (1840–1844, WorldStatesmen)', '其后空位（1840—1844年，WorldStatesmen）'),
        ('Amon N\'Douffou II', '阿蒙·恩杜福二世', 1843, 1843, EX, EX, DI, 'signed the French protectorate treaty at Krindjabo on 4 July 1843 (enwiki "Krindjabo")', '1844–1885',
         'The row is his year before the protectorate; he reigned to 1885 (to 1886, enwiki "Krindjabo")', '本行为保护前之一年；其在位至1885年（英文维基《克林贾博》作1886年）')]:
    R(SAN, None, nm, zh, s, e, cert, le, we, x=(xe, xz), title=OH, role=MO, sp=sp, ep=ep)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, src=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src or SRC[pid_])
GT = 'government_type'
PRES = ('An elected president as head of state and government', '民选总统兼任国家元首与政府首脑')
REALM = ('Elizabeth II as queen, a governor-general and an elected prime minister', '伊丽莎白二世为女王，设总督与民选总理')
GOV = {
    LBR: [('gov.rep.presidential', 1847, 1980, 'A presidential republic of the Americo-Liberian settlers; the True Whig Party governed alone from 1878 while other parties stayed legal (de facto test, v1.28)',
           '美洲裔利比里亚定居者之总统共和制；1878年起真正辉格党独自执政，他党仍属合法（事实标准，v1.28）'),
          ('gov.military', 1980, 1986, 'The People\'s Redemption Council', '人民救赎委员会'),
          ('gov.rep.presidential', 1986, 1990, 'Doe\'s presidency under the constitution of 1986, after a rigged election', '舞弊选举后多伊依1986年宪法任总统'),
          ('gov.provisional', 1990, 1997, 'The Interim Government of National Unity and the Council of State of the Liberia National Transitional Government, with Taylor\'s rival government at Gbarnga',
           '全国团结临时政府与利比里亚全国过渡政府之国务委员会，另有泰勒于加尔加之敌对政府'),
          ('gov.rep.presidential', 1997, 2003, *PRES),
          ('gov.provisional', 2003, 2006, 'The National Transitional Government under the Accra agreement', '依阿克拉协议之全国过渡政府'),
          ('gov.rep.presidential', 2006, '', *PRES)],
    MDL: [('gov.rep.presidential', 1854, 1857, 'An elected governor under the constitution of 1854 (the settlers\' republic)', '依1854年宪法选出之总督（定居者之共和国）')],
    GHR: [('gov.mon.realm', 1957, 1960, *REALM)],
    GHA: [('gov.rep.presidential', 1960, 1964, 'Nkrumah\'s executive presidency under the constitution of 1960, the CPP dominant', '依1960年宪法之恩克鲁玛行政总统制，人民大会党居主导'),
          ('gov.party', 1964, 1966, 'The CPP, the only legal party after the referendum of 1964', '1964年公投后人民大会党为唯一合法政党'),
          ('gov.military', 1966, 1969, 'The National Liberation Council', '全国解放委员会'),
          ('gov.rep.parliamentary', 1969, 1972, 'The Second Republic: a prime minister responsible to parliament beside a ceremonial president (a Presidential Commission to 1970)', '第二共和国：对议会负责之总理与礼仪性总统并立（至1970年为总统委员会）'),
          ('gov.military', 1972, 1979, 'The National Redemption Council, the Supreme Military Council and the AFRC', '全国救赎委员会、最高军事委员会与武装部队革命委员会'),
          ('gov.rep.presidential', 1979, 1981, 'The Third Republic', '第三共和国'),
          ('gov.military', 1981, 1993, 'The Provisional National Defence Council', '临时全国保卫委员会'),
          ('gov.rep.presidential', 1993, '', 'The Fourth Republic under the constitution of 1992', '依1992年宪法之第四共和国')],
    SLR: [('gov.mon.realm', 1961, 1967, *REALM),
          ('gov.military', 1967, 1968, 'The National Reformation Council; the queen\'s governor-general suspended', '全国改革委员会；女王之总督停职'),
          ('gov.mon.realm', 1968, 1971, *REALM)],
    SLE: [('gov.rep.presidential', 1971, 1978, 'An executive president with a prime minister subordinate to him (president only, A.3)', '行政总统，总理从属于总统（仅列总统，A.3）'),
          ('gov.party', 1978, 1992, 'The APC, the only legal party (constitution of 1978); the multiparty constitution of 1991 never applied before the coup', '全国人民大会党为唯一合法政党（1978年宪法）；1991年多党宪法于政变前未及实施'),
          ('gov.military', 1992, 1996, 'The National Provisional Ruling Council and the Supreme Council of State', '全国临时执政委员会与最高国务委员会'),
          ('gov.rep.presidential', 1996, 1997, *PRES),
          ('gov.military', 1997, 1998, 'The Armed Forces Revolutionary Council in alliance with the RUF', '与革命联合阵线结盟之武装部队革命委员会'),
          ('gov.rep.presidential', 1998, '', 'An elected president (a chief minister subordinate to him from 2018)', '民选总统（2018年起设从属于总统之首席部长）')],
    CIV: [('gov.party', 1960, 1990, 'The PDCI, the only legal party', '科特迪瓦民主党为唯一合法政党'),
          ('gov.rep.presidential', 1990, 1999, 'A multiparty presidential republic with prime ministers appointed by the president (president only, A.3)', '多党总统共和制，总理由总统任命（仅列总统，A.3）'),
          ('gov.military', 1999, 2000, 'The National Committee for Public Salvation', '全国救国委员会'),
          ('gov.rep.presidential', 2000, 2011, 'Gbagbo\'s presidency; consensus prime ministers under the peace agreements of 2003–2007', '巴博总统任期；2003—2007年和平协议下之共识总理'),
          ('gov.rep.presidential', 2011, '', 'Ouattara\'s presidency; a vice-president from 2016', '瓦塔拉总统任期；2016年起设副总统')],
    FAN: [('gov.rep.oligarchic', 1700, 1816, 'A federation of towns under an elective Brafo and the council of the heads of Mankessim\'s quarters, with the oath shrine of Nananom Mpow (non-monarchical, enwiki)',
           '城镇联邦，由选任之布拉福与曼凯西姆各区首领组成之议事会治理，辅以纳纳农·姆波誓约神殿（非君主制，英文维基）', PR)],
    AKY: [('gov.mon', 1733, 1874, 'An Okyenhene of the royal houses with the chiefs of the wings', '王族之奥肯赫内与诸翼酋长共治', PR)],
    SAN: [('gov.mon', 1740, 1843, 'An Ohene at Krindjabo, matrilineal succession', '克林贾博之奥赫内，母系继承', PR)]}
for pid_, rows in GOV.items():
    for row in rows:
        v, s, e, nen, nzh = row[:5]
        A(pid_, GT, v, '', s, e, nen, nzh, cert=row[5] if len(row) > 5 else C)
ATT = [
    (LBR, 'language', 'lang.english', 'official', 1847, '', 'English, the official language', '英语，官方语言', C),
    (LBR, 'religion', 'rel.christianity', 'predominant', 1847, '', 'Christianity, 84.9% (2022)', '基督教，84.9%（2022年）', C),
    (LBR, 'ethnic_group', 'eth.americo_liberian', 'ruling', 1847, 1980, 'The Americo-Liberian settlers and their descendants, the ruling group until 1980 (about 2.5%)', '美洲裔利比里亚定居者及其后裔，至1980年为统治群体（约2.5%）', C),
    (LBR, 'ethnic_group', 'eth.kpelle', 'major', 1847, '', 'Kpelle 20.2% (2022), the largest people', '克佩尔人20.2%（2022年），最大族群', C),
    (MDL, 'language', 'lang.english', 'official', 1854, 1857, 'English', '英语', C),
    (MDL, 'religion', 'rel.christianity', 'official', 1854, 1857, 'Christianity (Methodist and Episcopal missions)', '基督教（卫理公会与圣公会传教团）', PR),
    (MDL, 'ethnic_group', 'eth.americo_liberian', 'ruling', 1854, 1857, 'The settlers from Maryland, ruling over Grebo towns', '来自马里兰之定居者，统治格雷博人城镇', C),
    (GHR, 'language', 'lang.english', 'official', 1957, 1960, 'English', '英语', C),
    (GHR, 'language', 'lang.akan', 'major', 1957, 1960, 'Akan (Twi and Fante), the most widely spoken', '阿坎语（契维语与芳蒂语），使用最广', PR),
    (GHR, 'religion', 'rel.christianity', 'majority', 1957, 1960, 'Christianity, the majority in the south', '基督教，南部之多数', PR),
    (GHR, 'ethnic_group', 'eth.akan', 'major', 1957, 1960, 'Akan, the largest group', '阿坎人，最大族群', C),
    (GHA, 'language', 'lang.english', 'official', 1960, '', 'English', '英语', C),
    (GHA, 'language', 'lang.akan', 'major', 1960, '', 'Akan (Twi and Fante), the most widely spoken', '阿坎语（契维语与芳蒂语），使用最广', PR),
    (GHA, 'religion', 'rel.christianity', 'majority', 1960, '', 'Christianity, 71.3% (2021)', '基督教，71.3%（2021年）', C),
    (GHA, 'religion', 'rel.sunni_islam', 'minor', 1960, '', 'Islam, 19.9% (2021)', '伊斯兰教，19.9%（2021年）', C),
    (GHA, 'ethnic_group', 'eth.akan', 'major', 1960, '', 'Akan 45.7% (2021)', '阿坎人45.7%（2021年）', C),
    (GHA, 'ethnic_group', 'eth.ewe', 'minor', 1960, '', 'Ewe 12.8% (2021)', '埃维人12.8%（2021年）', C),
    (SLR, 'language', 'lang.english', 'official', 1961, 1971, 'English (Krio the lingua franca)', '英语（克里奥语为通用语）', C),
    (SLR, 'religion', 'rel.sunni_islam', 'majority', 1961, 1971, 'Islam, the majority', '伊斯兰教，多数', PR),
    (SLR, 'ethnic_group', 'eth.temne', 'major', 1961, 1971, 'Temne, the largest group with the Mende', '滕姆尼人，与门德人同为最大族群', C),
    (SLR, 'ethnic_group', 'eth.mende', 'major', 1961, 1971, 'Mende, the base of the SLPP of the Margais', '门德人，马尔盖兄弟之塞拉利昂人民党之基础', C),
    (SLE, 'language', 'lang.english', 'official', 1971, '', 'English (Krio the lingua franca)', '英语（克里奥语为通用语）', C),
    (SLE, 'religion', 'rel.sunni_islam', 'majority', 1971, '', 'Islam, 77.1% (2019)', '伊斯兰教，77.1%（2019年）', C),
    (SLE, 'religion', 'rel.christianity', 'major', 1971, '', 'Christianity, 22.9% (2019)', '基督教，22.9%（2019年）', C),
    (SLE, 'ethnic_group', 'eth.temne', 'major', 1971, '', 'Temne 35.5% (2013)', '滕姆尼人35.5%（2013年）', C),
    (SLE, 'ethnic_group', 'eth.mende', 'major', 1971, '', 'Mende 33.2% (2013)', '门德人33.2%（2013年）', C),
    (CIV, 'language', 'lang.french', 'official', 1960, '', 'French', '法语', C),
    (CIV, 'language', 'lang.dyula', 'major', 1960, '', 'Dyula, the trade language of the north and the cities', '迪尤拉语，北部与城市之商业语言', PR),
    (CIV, 'religion', 'rel.sunni_islam', 'major', 1960, '', 'Islam, 42.9% (2014)', '伊斯兰教，42.9%（2014年）', C),
    (CIV, 'religion', 'rel.catholicism', 'minor', 1960, '', 'Catholic Christianity, 17.2% (2014)', '天主教，17.2%（2014年）', C),
    (CIV, 'ethnic_group', 'eth.akan', 'major', 1960, '', 'Akan 38% (2021), Houphouët-Boigny\'s and Bédié\'s Baoulé among them', '阿坎人38%（2021年），乌弗埃-博瓦尼与贝迪埃所属之巴乌莱人在内', C),
    (CIV, 'ethnic_group', 'eth.mande_peoples', 'major', 1960, '', 'Northern and southern Mande about 30% (2021)', '北部与南部曼德人约30%（2021年）', C),
    (FAN, 'language', 'lang.akan', 'official', 1700, 1816, 'Akan (Fante)', '阿坎语（芳蒂语）', C),
    (FAN, 'religion', 'rel.akan_religion', 'official', 1700, 1816, 'Akan religion; the shrine of Nananom Mpow enforced the federation\'s oaths', '阿坎宗教；纳纳农·姆波神殿执掌联邦之誓约', C),
    (FAN, 'ethnic_group', 'eth.akan', 'ruling', 1700, 1816, 'The Fante', '芳蒂人', C),
    (AKY, 'language', 'lang.akan', 'official', 1733, 1874, 'Akan (Twi)', '阿坎语（契维语）', C),
    (AKY, 'religion', 'rel.akan_religion', 'official', 1733, 1874, 'Akan religion; the Basel mission at Kyebi from the 1850s', '阿坎宗教；1850年代起巴塞尔传教会驻基比', C),
    (AKY, 'ethnic_group', 'eth.akan', 'ruling', 1733, 1874, 'The Akyem', '阿基姆人', C),
    (SAN, 'language', 'lang.akan', 'official', 1740, 1843, 'Akan (Anyi)', '阿坎语（阿尼语）', PR),
    (SAN, 'religion', 'rel.akan_religion', 'official', 1740, 1843, 'Akan religion', '阿坎宗教', PR),
    (SAN, 'ethnic_group', 'eth.akan', 'ruling', 1740, 1843, 'The Agni (Anyi) over the Agoua and Abouré', '阿尼人统治阿瓜人与阿布雷人', C)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh, cert in [
        (LBR, 'place.monrovia', 'official', 1847, '', 'Monrovia', '蒙罗维亚', C), (MDL, 'place.harper', 'official', 1854, 1857, 'Harper at Cape Palmas', '帕尔马斯角之哈珀', C),
        (GHR, 'place.accra', 'official', 1957, 1960, 'Accra', '阿克拉', C), (GHA, 'place.accra', 'official', 1960, '', 'Accra', '阿克拉', C),
        (SLR, 'place.freetown', 'official', 1961, 1971, 'Freetown', '弗里敦', C), (SLE, 'place.freetown', 'official', 1971, '', 'Freetown', '弗里敦', C),
        (CIV, 'place.abidjan', 'official', 1960, 1983, 'Abidjan', '阿比让', C), (CIV, 'place.yamoussoukro', 'official', 1983, '', 'Yamoussoukro, the capital from 21 March 1983', '亚穆苏克罗，1983年3月21日起为首都', C),
        (CIV, 'place.abidjan', 'seat', 1983, '', 'Abidjan, the seat of most of the government and the economic capital', '阿比让，政府大部驻地与经济首都', C),
        (FAN, 'place.mankessim', 'seat', 1700, 1816, 'Mankessim, the seat of the council and of Nananom Mpow; Abora the leading town (enwiki)', '曼凯西姆，议事会与纳纳农·姆波所在；阿博拉为首要城镇（英文维基）', PR),
        (AKY, 'place.kyebi', 'seat', 1733, 1874, 'Kyebi (Kibi), the seat from Ofori Panyin I', '基比，自奥福里·帕宁一世起为驻地', PR),
        (SAN, 'place.krindjabo', 'seat', 1740, 1843, 'Krindjabo', '克林贾博', C)]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (LBR, 'official', 'Republic of Liberia', '利比里亚共和国', 1847, '', 'Proclaimed 26 July 1847', '1847年7月26日宣布'),
        (MDL, 'official', 'State of Maryland in Liberia', '利比里亚之马里兰州', 1854, 1857, 'The name in the constitution of 1853 ("Commonwealth" and "Independent State" also used)', '1853年宪法之国名（亦用“联邦”与“独立州”）'),
        (GHR, 'official', 'Ghana', '加纳', 1957, 1960, 'The name of the realm', '王国之名'),
        (GHA, 'official', 'Republic of Ghana', '加纳共和国', 1960, '', '', ''),
        (SLR, 'official', 'Sierra Leone', '塞拉利昂', 1961, 1971, 'The name of the realm', '王国之名'),
        (SLE, 'official', 'Republic of Sierra Leone', '塞拉利昂共和国', 1971, '', '', ''),
        (CIV, 'official', 'Republic of Côte d\'Ivoire', '科特迪瓦共和国', 1960, '', 'République de Côte d\'Ivoire; the French name used untranslated from 1985', '法语国名；1985年起不再意译'),
        (FAN, 'alternative', 'Mfantseman', '姆凡策曼', 1700, 1816, 'The Fante nation and its constitution (enwiki)', '芳蒂民族及其体制（英文维基）'),
        (FAN, 'historiographic', 'Fante Confederacy', '芳蒂联盟', 1700, 1816, 'The name of enwiki\'s article, which also covers the modern confederacy of 1868–1873 (P01031)', '英文维基条目之名，亦涵盖1868—1873年之近代联盟（P01031）'),
        (AKY, 'alternative', 'Okyeman', '奥基曼', 1733, 1874, '', ''),
        (SAN, 'alternative', 'Krinjabo', '克林贾博', 1740, 1843, 'After the capital', '以都城名之')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
SM = {LBR: LB, MDL: LB, SLR: SL, SLE: SL, CIV: CV, GHR: GH, GHA: GH, FAN: AK, AKY: AK, SAN: AK}
def AR(a, nm, pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda y: (a, y, 'published', s_, C, f'enwiki "{nm}": {a:g} thousand km²', f'英文维基“{nm}”：{a:g}千平方公里')
def UN(pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda p, y: (p, y, 'estimate', s_, PR, f'UN estimate for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）')
def ES(pid_, a, ay, aen, azh, p, py, pen, pzh):
    s_ = ';'.join((W, SM[pid_]))
    return (a, ay, 'estimate', s_, DI, aen, azh, p, py, 'estimate', s_, DI, pen, pzh)
LA, SA_, CA, GA = AR(111.4, 'Liberia', LBR), AR(71.74, 'Sierra Leone', SLE), AR(322.46, 'Ivory Coast', CIV), AR(238.54, 'Ghana', GHA)
LU, SU, CU, GU = UN(LBR), UN(SLE), UN(CIV), UN(GHA)
SAR, GRA = AR(71.74, 'Sierra Leone', SLR), AR(238.54, 'Ghana', GHR)
SRU, GRU = UN(SLR), UN(GHR)
LBE = ';'.join((W, LB))
MEAS = {
    LBR: [(111.4, 1870, 'published', LBE, PR, 'enwiki "Liberia": 111.4 thousand km² within the borders fixed 1885–1911; the early republic claimed more and held the coast',
           '英文维基“利比里亚”：依1885—1911年所定边界为111.4千平方公里；早期共和国所称更大而实控沿海',
           0.6, 1870, 'estimate', LBE, DI, 'the settlers about 20,000 among the coastal and interior peoples; no census', '定居者约两万，处沿海与内地诸族之间；无普查'),
          (111.4, 1940, 'published', LBE, PR, 'enwiki "Liberia": 111.4 thousand km², after the cessions to Britain and France',
           '英文维基“利比里亚”：向英法割地后为111.4千平方公里',
           0.85, 1940, 'estimate', LBE, DI, 'back-projected from the UN estimate of 0.916 million (1950)', '据联合国1950年估计0.916百万回推'),
          (*LA(1979), *LU(1.932, 1980)), (*LA(1985), *LU(2.306, 1986)), (*LA(1989), *LU(2.508, 1989)), (*LA(1996), *LU(2.383, 1997)),
          (*LA(2002), *LU(3.085, 2003)), (*LA(2005), *LU(3.455, 2006)), (*LA(2023), *LU(5.433, 2023))],
    MDL: [ES(MDL, 2.3, 1855, 'Maryland County today (2,297 km²), the settlements and the Grebo towns about Cape Palmas', '今马里兰县（2297平方公里），帕尔马斯角一带之定居点与格雷博人城镇',
             0.03, 1855, 'about 1,000 settlers among the Grebo; no census', '约一千名定居者处格雷博人之间；无普查')],
    GHR: [(*GRA(1959), *GRU(6.912, 1960))],
    GHA: [(*GA(1963), *GU(7.64, 1964)), (*GA(1965), *GU(8.02, 1966)), (*GA(1968), *GU(8.63, 1969)), (*GA(1971), *GU(9.366, 1972)),
          (*GA(1978), *GU(11.516, 1979)), (*GA(1980), *GU(12.213, 1981)), (*GA(1992), *GU(16.644, 1993)), (*GA(2023), *GU(33.788, 2023))],
    SLR: [(*SAR(1966), *SRU(2.62, 1967)), (*SAR(1968), *SRU(2.672, 1968)), (*SAR(1970), *SRU(2.832, 1971))],
    SLE: [(*SA_(1977), *SU(3.235, 1978)), (*SA_(1990), *SU(4.378, 1991)), (*SA_(1995), *SU(4.347, 1996)), (*SA_(1997), *SU(4.405, 1997)),
          (*SA_(1998), *SU(4.45, 1998)), (*SA_(2023), *SU(8.461, 2023))],
    CIV: [(*CA(1989), *CU(11.911, 1990)), (*CA(1998), *CU(16.346, 1999)), (*CA(2000), *CU(16.8, 2000)), (*CA(2010), *CU(21.563, 2011)), (*CA(2023), *CU(30.784, 2023))],
    FAN: [ES(FAN, 11.5, 1750, 'the coast from the Pra to the Ga country and its hinterland, about 150 by 60 km; no Cliopatria layer', '自普拉河至加人地区之海岸及其腹地，约150乘60公里；Cliopatria无图层',
             0.22, 1750, 'Kea: Mankessim and its hinterland about 80,000 c. 1700, Anomabo over 20,000 in the later 18th century', '基亚：约1700年曼凯西姆及其腹地约八万，18世纪后期阿诺马布逾两万')],
    AKY: [ES(AKY, 9, 1740, 'the Birim valley with Accra and western Akwamu after 1730; no Cliopatria layer', '1730年后比里姆河谷及阿克拉与阿夸穆西部；Cliopatria无图层',
             0.09, 1740, 'the forest about 8–10 per km²; no published figure', '森林每平方公里约8—10人；无公开数字'),
          ES(AKY, 7.8, 1790, 'the Akyem Abuakwa traditional area (about 7,800 km²); no Cliopatria layer', '阿基姆阿布阿夸传统地区（约7800平方公里）；Cliopatria无图层',
             0.07, 1790, 'about 9 per km²; no published figure', '每平方公里约9人；无公开数字'),
          ES(AKY, 7.7, 1820, 'the Akyem Abuakwa traditional area after the flight of 1816; no Cliopatria layer', '1816年出逃后之阿基姆阿布阿夸传统地区；Cliopatria无图层',
             0.065, 1820, 'after the wars of 1811–1816; no published figure', '1811—1816年战争后；无公开数字'),
          ES(AKY, 7.9, 1850, 'the Akyem Abuakwa traditional area; no Cliopatria layer', '阿基姆阿布阿夸传统地区；Cliopatria无图层',
             0.075, 1850, 'about 9–10 per km²; no published figure', '每平方公里约9—10人；无公开数字'),
          ES(AKY, 7.95, 1870, 'the Akyem Abuakwa traditional area; no Cliopatria layer', '阿基姆阿布阿夸传统地区；Cliopatria无图层',
             0.08, 1870, 'about 10 per km²; no published figure', '每平方公里约10人；无公开数字')],
    SAN: [ES(SAN, 5.2, 1800, 'between the Aby lagoon, the Bia and the Tanoé (the Aboisso district, about 6,000 km²); no Cliopatria layer', '阿比潟湖、比亚河与塔诺埃河之间（阿博伊索地区约6000平方公里）；Cliopatria无图层',
             0.035, 1800, 'the lagoon and forest country, about 5–6 per km²; no published figure', '潟湖与森林地带，每平方公里约5—6人；无公开数字')]}
for pid_ in LEG:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v)

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# existing events linked
d.link_event('E06599', AKY, 'affected', PH_, 'The start of Akyem\'s tribute to Asante', '阿基姆向阿散蒂纳贡之始', source=AY_SRC)        # Asante conquest of Akyem (1742)
d.link_event('E06604', AKY, 'party', PH_, 'Akyem under Dokuaa fought on the British side', '阿基姆在多夸率领下站在英国一方', source=AY_SRC)  # Battle of Katamanso (1826)
d.link_event('E06602', FAN, 'party', '', 'The Fante defeated at Abora and Anomabo', '芳蒂人于阿博拉与阿诺马布战败', source=FA_SRC)            # Ashanti–Fante War (1806–1807)
# Liberia and Maryland
ev('Liberian Declaration of Independence', '利比里亚独立宣言', 'evt.independence', 1847, 1847, [(LBR, 'party', ST_)],
   'The convention of the Commonwealth of Liberia declared the colony independent of the American Colonization Society on 26 July 1847 and adopted a constitution modelled on that of the United States.',
   '利比里亚联邦大会于1847年7月26日宣布殖民地脱离美国殖民协会独立，并通过仿效美国之宪法。', SRC[LBR], wikidata='Q6541120')
ev('Independence of the State of Maryland in Liberia', '利比里亚之马里兰州独立', 'evt.independence', 1854, 1854, [(MDL, 'party', ST_)],
   'After the referendum of 31 January 1853, the settlers of Maryland in Liberia brought their constitution into force on 29 May 1854 as an independent state.',
   '经1853年1月31日公投，利比里亚之马里兰定居者于1854年5月29日实施宪法，成为独立国家。', SRC[MDL])
ev('Annexation of Maryland by Liberia', '利比里亚吞并马里兰', 'evt.annexation', 1857, 1857, [(LBR, 'party', ''), (MDL, 'affected', EN_)],
   'Beset by the Grebo, Maryland asked Liberia for help; Liberian troops under Roberts relieved Harper, and Maryland was admitted as a county of Liberia (18 March 1857).',
   '马里兰为格雷博人所困，求援于利比里亚；罗伯茨率利比里亚军解哈珀之围，马里兰并入为利比里亚一县（1857年3月18日）。', SRC[MDL])
ev('Deposition of Edward James Roye', '爱德华·詹姆斯·罗伊被废', 'evt.coup', 1871, 1871, [(LBR, 'party', '')],
   'Accused of embezzling a British loan and of extending his term, President Roye was deposed by Republican leaders (26 October 1871) and died in custody.',
   '罗伊总统被指侵吞英国贷款并延长任期，为共和党领袖所废（1871年10月26日），死于羁押中。', SRC[LBR])
ev('Liberian cessions to Britain and France', '利比里亚向英法割地', 'evt.treaty', 1885, 1892, [(LBR, 'affected', ''), (GBR, 'party', ''), (FRA3, 'party', '')],
   'Liberia gave up its claims west of the Mano River to Sierra Leone (1885) and east of the Cavalla and in the interior to France (1892), fixing most of its present borders.',
   '利比里亚放弃马诺河以西之主张予塞拉利昂（1885年），并将卡瓦拉河以东及内地之主张让予法国（1892年），大致确定今日边界。', SRC[LBR])
ev('1979 Liberian rice riots', '1979年利比里亚大米骚乱', 'evt.revolt', 1979, 1979, [(LBR, 'party', '')],
   'Protests against a rise in the price of rice (14 April 1979) were met with gunfire in Monrovia; Guinean troops helped restore order, and Tolbert\'s government was weakened.',
   '抗议米价上涨（1979年4月14日）于蒙罗维亚遭枪击；几内亚部队协助恢复秩序，托尔伯特政府由是削弱。', SRC[LBR])
ev('1980 Liberian coup d\'état', '1980年利比里亚政变', 'evt.coup', 1980, 1980, [(LBR, 'party', PH_)],
   'Master Sergeant Samuel Doe and enlisted men killed President Tolbert (12 April 1980), ended Americo-Liberian rule and executed thirteen ministers on a Monrovia beach.',
   '军士长塞缪尔·多伊与士兵杀托尔伯特总统（1980年4月12日），终结美洲裔利比里亚人统治，并于蒙罗维亚海滩处决十三名部长。', SRC[LBR], wikidata='Q27628137')
ev('Constitution of Liberia (1986)', '利比里亚1986年宪法', 'evt.constitution', 1986, 1986, [(LBR, 'party', PH_)],
   'The constitution approved by referendum in 1984 took effect with Doe\'s inauguration (6 January 1986) after the rigged elections of October 1985.',
   '1984年公投通过之宪法随多伊于1985年10月舞弊选举后就职（1986年1月6日）而生效。', SRC[LBR])
ev('First Liberian Civil War', '第一次利比里亚内战', 'evt.civil_war', 1989, 1997, [(LBR, 'party', PH_)],
   'Taylor\'s NPFL invaded from Côte d\'Ivoire (24 December 1989); Doe was killed (1990), ECOMOG held Monrovia, factions multiplied, and after the Abuja accords the elections of 1997 made Taylor president.',
   '泰勒之全国爱国阵线自科特迪瓦入侵（1989年12月24日）；多伊遇害（1990年），西非维和部队据守蒙罗维亚，派系林立，阿布贾协议后之1997年选举使泰勒成为总统。', SRC[LBR], wikidata='Q1477500')
ev('Second Liberian Civil War', '第二次利比里亚内战', 'evt.civil_war', 1999, 2003, [(LBR, 'party', '')],
   'LURD from Guinea and, from 2003, MODEL from Côte d\'Ivoire fought Taylor\'s government; the siege of Monrovia (2003) forced his resignation and exile.',
   '来自几内亚之利比里亚和解与民主团结会及2003年起来自科特迪瓦之利比里亚民主运动与泰勒政府作战；2003年蒙罗维亚之围迫其辞职流亡。', SRC[LBR], wikidata='Q1960733')
ev('Accra Comprehensive Peace Agreement', '阿克拉全面和平协议', 'evt.treaty', 2003, 2003, [(LBR, 'party', PH_)],
   'Signed on 18 August 2003 by the government, LURD, MODEL and the parties, it set up the National Transitional Government of Liberia under Gyude Bryant and a UN peacekeeping force.',
   '2003年8月18日由政府、利比里亚和解与民主团结会、利比里亚民主运动及各政党签署，设立布赖恩特领导之利比里亚全国过渡政府与联合国维和部队。', SRC[LBR], wikidata='Q15991254')
ev('2005 Liberian general election', '2005年利比里亚大选', 'evt.election', 2005, 2005, [(LBR, 'party', '')],
   'Ellen Johnson Sirleaf defeated George Weah in the run-off of 8 November 2005, the first woman elected head of state in Africa.',
   '埃伦·约翰逊·瑟利夫于2005年11月8日第二轮投票中击败乔治·维阿，成为非洲首位民选女性国家元首。', SRC[LBR], wikidata='Q839191')
ev('Western African Ebola epidemic', '西非埃博拉疫情', 'evt.epidemic', 2013, 2016, [(LBR, 'affected', ''), (SLE, 'affected', ''), (GIN, 'affected', '')],
   'The largest Ebola outbreak known, from Guinea (December 2013), killed over 11,000 people, nearly all in Guinea, Liberia and Sierra Leone, before it was declared over in 2016.',
   '已知最大之埃博拉疫情，自几内亚（2013年12月）起，致逾一万一千人死亡，几乎全在几内亚、利比里亚与塞拉利昂，2016年宣布结束。', SRC[LBR], wikidata='Q15989108')
# Sierra Leone
ev('Independence of Sierra Leone', '塞拉利昂独立', 'evt.independence', 1961, 1961, [(SLR, 'party', ST_), (GBR, 'party', '')],
   'The Colony and Protectorate of Sierra Leone became independent within the Commonwealth on 27 April 1961, with Milton Margai as prime minister.',
   '塞拉利昂殖民地与保护地于1961年4月27日在英联邦内独立，米尔顿·马尔盖任总理。', SRC[SLR])
ev('1967 Sierra Leonean coups d\'état', '1967年塞拉利昂政变', 'evt.coup', 1967, 1967, [(SLR, 'party', PH_)],
   'After Stevens\'s APC won the election, Brigadier Lansana arrested him (21 March 1967); officers deposed Lansana two days later and set up the National Reformation Council.',
   '史蒂文斯之全国人民大会党胜选后，兰萨纳准将逮捕之（1967年3月21日）；两日后军官推翻兰萨纳，成立全国改革委员会。', SRC[SLR], wikidata='Q126200532')
ev('1968 Sierra Leonean counter-coup', '1968年塞拉利昂反政变', 'evt.coup', 1968, 1968, [(SLR, 'party', PH_)],
   'Private soldiers and NCOs of the Anti-Corruption Revolutionary Movement overthrew the National Reformation Council (17–18 April 1968) and restored civilian rule under Stevens.',
   '反腐败革命运动之士兵与士官推翻全国改革委员会（1968年4月17—18日），恢复史蒂文斯之文官统治。', SRC[SLR])
ev('Proclamation of the Republic of Sierra Leone', '塞拉利昂共和国宣告成立', 'evt.constitution', 1971, 1971, [(SLR, 'affected', EN_), (SLE, 'party', ST_)],
   'Parliament amended the constitution and Sierra Leone became a republic on 19 April 1971; Stevens became executive president two days later.',
   '议会修宪，塞拉利昂于1971年4月19日成为共和国；两日后史蒂文斯任行政总统。', SRC[SLE])
ev('1978 Sierra Leonean constitutional referendum', '1978年塞拉利昂宪法公投', 'evt.election', 1978, 1978, [(SLE, 'party', PH_)],
   'A referendum in June 1978 approved a constitution making the APC the only legal party.', '1978年6月公投通过宪法，定全国人民大会党为唯一合法政党。', SRC[SLE], wikidata='Q7511452')
ev('Sierra Leone Civil War', '塞拉利昂内战', 'evt.civil_war', 1991, 2002, [(SLE, 'party', ''), (LBR, 'party', '')],
   'The RUF, backed by Taylor\'s NPFL, invaded from Liberia (23 March 1991); coups, mercenaries, ECOMOG, UNAMSIL and British troops intervened before the war was declared over (18 January 2002); about 50,000 died.',
   '获泰勒全国爱国阵线支持之革命联合阵线自利比里亚入侵（1991年3月23日）；历经政变、雇佣军、西非维和部队、联合国塞拉利昂特派团与英军干预，2002年1月18日宣布战争结束；约五万人死亡。', SRC[SLE], wikidata='Q795269')
ev('1992 Sierra Leonean coup d\'état', '1992年塞拉利昂政变', 'evt.coup', 1992, 1992, [(SLE, 'party', PH_)],
   'Young officers protesting unpaid wages at the front drove Momoh into exile (29 April 1992) and set up the National Provisional Ruling Council under Valentine Strasser.',
   '抗议前线欠饷之青年军官迫使莫莫流亡（1992年4月29日），成立瓦伦丁·斯特拉塞领导之全国临时执政委员会。', SRC[SLE], wikidata='Q16822144')
ev('1996 Sierra Leonean general election', '1996年塞拉利昂大选', 'evt.election', 1996, 1996, [(SLE, 'party', PH_)],
   'Held under the junta in February and March 1996 despite the war; Ahmad Tejan Kabbah of the SLPP won and took office on 29 March.',
   '1996年2—3月于军政府下举行，虽战事未息；塞拉利昂人民党之艾哈迈德·特詹·卡巴获胜，3月29日就职。', SRC[SLE], wikidata='Q17326872')
ev('1997 Sierra Leonean coup d\'état', '1997年塞拉利昂政变', 'evt.coup', 1997, 1997, [(SLE, 'party', PH_)],
   'Soldiers freed Major Johnny Paul Koroma from prison and seized Freetown (25 May 1997); the Armed Forces Revolutionary Council invited the RUF to share power.',
   '士兵将约翰尼·保罗·科罗马少校救出监狱并占领弗里敦（1997年5月25日）；武装部队革命委员会邀革命联合阵线分享权力。', SRC[SLE])
ev('ECOMOG intervention in Sierra Leone', '西非维和部队干预塞拉利昂', 'evt.invasion', 1998, 1998, [(SLE, 'party', PH_), (NGA, 'party', '')],
   'Nigerian-led ECOMOG forces drove the AFRC and the RUF from Freetown (February 1998) and restored Kabbah\'s government (10 March 1998).',
   '尼日利亚领导之西非维和部队将武装部队革命委员会与革命联合阵线逐出弗里敦（1998年2月），恢复卡巴政府（1998年3月10日）。', SRC[SLE])
ev('Lomé Peace Agreement', '洛美和平协议', 'evt.treaty', 1999, 1999, [(SLE, 'party', '')],
   'Signed on 7 July 1999 by Kabbah and Foday Sankoh, it gave the RUF posts in government and an amnesty; it broke down in May 2000.',
   '1999年7月7日由卡巴与福迪·桑科签署，予革命联合阵线政府职位与大赦；2000年5月破裂。', SRC[SLE], wikidata='Q728770')
# Ghana
ev('Independence of Ghana', '加纳独立', 'evt.independence', 1957, 1957, [(GHR, 'party', ST_), (GBR, 'party', '')],
   'The Gold Coast, with Ashanti, the Northern Territories and British Togoland, became independent as Ghana on 6 March 1957, the first colony in sub-Saharan Africa to do so.',
   '黄金海岸连同阿散蒂、北部领地与英属多哥兰于1957年3月6日以加纳之名独立，为撒哈拉以南非洲首个独立之殖民地。', SRC[GHR])
ev('1960 Ghanaian constitutional referendum', '1960年加纳宪法公投', 'evt.election', 1960, 1960, [(GHR, 'affected', EN_), (GHA, 'party', ST_)],
   'The referendum and presidential election of April 1960 approved a republican constitution with Nkrumah as executive president, in force on 1 July 1960.',
   '1960年4月公投与总统选举通过共和宪法，恩克鲁玛任行政总统，1960年7月1日生效。', SRC[GHA], wikidata='Q2136654')
ev('1964 Ghanaian constitutional referendum', '1964年加纳宪法公投', 'evt.election', 1964, 1964, [(GHA, 'party', PH_)],
   'A referendum in January 1964, with an implausible 99.9% yes, made the CPP the only legal party and Nkrumah president for life.',
   '1964年1月公投以难以置信之99.9%赞成定人民大会党为唯一合法政党，恩克鲁玛为终身总统。', SRC[GHA], wikidata='Q151684')
ev('1966 Ghanaian coup d\'état', '1966年加纳政变', 'evt.coup', 1966, 1966, [(GHA, 'party', PH_)],
   'The army and police overthrew Nkrumah while he was in Beijing (24 February 1966) and set up the National Liberation Council.',
   '军队与警察趁恩克鲁玛访北京时将其推翻（1966年2月24日），成立全国解放委员会。', SRC[GHA], wikidata='Q52705852')
ev('1969 Ghanaian parliamentary election', '1969年加纳议会选举', 'evt.election', 1969, 1969, [(GHA, 'party', PH_)],
   'Busia\'s Progress Party won the election of 29 August 1969, and the Second Republic began with his government (3 September–1 October 1969).',
   '布西亚之进步党于1969年8月29日选举中获胜，第二共和国随其政府开始（1969年9月3日至10月1日）。', SRC[GHA], wikidata='Q428036')
ev('1972 Ghanaian coup d\'état', '1972年加纳政变', 'evt.coup', 1972, 1972, [(GHA, 'party', PH_)],
   'Colonel Acheampong overthrew Busia\'s government after the devaluation (13 January 1972) and formed the National Redemption Council.',
   '货币贬值后阿昌庞上校推翻布西亚政府（1972年1月13日），组成全国救赎委员会。', SRC[GHA])
ev('June 4th revolution in Ghana', '加纳六四革命', 'evt.coup', 1979, 1979, [(GHA, 'party', '')],
   'Junior officers freed Flight Lieutenant Rawlings and overthrew Akuffo\'s SMC (4 June 1979); the AFRC executed eight senior officers, including three former heads of state, before handing over to the elected government.',
   '下级军官救出罗林斯空军上尉，推翻阿库福之最高军事委员会（1979年6月4日）；武装部队革命委员会处决八名高级军官（含三名前国家元首）后交权于民选政府。', SRC[GHA], wikidata='Q6312181')
ev('1979 Ghanaian general election', '1979年加纳大选', 'evt.election', 1979, 1979, [(GHA, 'party', PH_)],
   'Hilla Limann of the People\'s National Party won the presidency (run-off of 9 July 1979) and took office on 24 September.', '人民民族党之希拉·利曼赢得总统选举（1979年7月9日第二轮），9月24日就职。', SRC[GHA], wikidata='Q2115160')
ev('1981 Ghanaian coup d\'état', '1981年加纳政变', 'evt.coup', 1981, 1981, [(GHA, 'party', PH_)],
   'Rawlings overthrew Limann on 31 December 1981 and set up the Provisional National Defence Council.', '罗林斯于1981年12月31日推翻利曼，成立临时全国保卫委员会。', SRC[GHA], wikidata='Q102421173')
ev('1992 Ghanaian constitutional referendum', '1992年加纳宪法公投', 'evt.election', 1992, 1992, [(GHA, 'party', '')],
   'The referendum of 28 April 1992 approved the constitution of the Fourth Republic, in force on 7 January 1993.', '1992年4月28日公投通过第四共和国宪法，1993年1月7日生效。', SRC[GHA], wikidata='Q128876')
# Côte d'Ivoire
ev('Independence of Ivory Coast', '科特迪瓦独立', 'evt.independence', 1960, 1960, [(CIV, 'party', ST_), (FRA5, 'party', '')],
   'Under a special agreement with France, the Republic of Ivory Coast acceded to independence, proclaimed in Abidjan on 7 August 1960.', '依与法国之特别协定，科特迪瓦共和国获得独立，于1960年8月7日在阿比让宣布。', SRC[CIV])
ev('1990 Ivorian presidential election', '1990年科特迪瓦总统选举', 'evt.election', 1990, 1990, [(CIV, 'party', PH_)],
   'After the protests of early 1990, opposition parties were legalised (April 1990); Houphouët-Boigny defeated Gbagbo in the first contested election (28 October 1990) and appointed Ouattara prime minister.',
   '1990年初抗议后反对党合法化（1990年4月）；乌弗埃-博瓦尼于首次竞争性选举（1990年10月28日）中击败巴博，任命瓦塔拉为总理。', SRC[CIV], wikidata='Q3586616')
ev('1999 Ivorian coup d\'état', '1999年科特迪瓦政变', 'evt.coup', 1999, 1999, [(CIV, 'party', PH_)],
   'Mutinous soldiers deposed Bédié on 24 December 1999 and installed General Robert Guéï at the head of the National Committee for Public Salvation.', '哗变士兵于1999年12月24日推翻贝迪埃，拥立罗贝尔·盖伊将军领导全国救国委员会。', SRC[CIV], wikidata='Q4594811')
ev('2000 Ivorian presidential election', '2000年科特迪瓦总统选举', 'evt.election', 2000, 2000, [(CIV, 'party', PH_)],
   'With Ouattara and Bédié excluded, Guéï claimed victory over Gbagbo (22 October 2000); a popular rising made him flee, and Gbagbo took office on 26 October.', '瓦塔拉与贝迪埃被排除后，盖伊宣称击败巴博（2000年10月22日）；民众起事迫其出逃，巴博于10月26日就职。', SRC[CIV], wikidata='Q1236797')
ev('First Ivorian Civil War', '第一次科特迪瓦内战', 'evt.civil_war', 2002, 2007, [(CIV, 'party', '')],
   'A mutiny on 19 September 2002 became a rebellion that held the north; the Linas-Marcoussis (2003) and Ouagadougou (2007) agreements brought the New Forces into government.',
   '2002年9月19日兵变演为叛乱，据有北部；利纳-马库锡（2003年）与瓦加杜古（2007年）协议使新力量入阁。', SRC[CIV], wikidata='Q1021175')
ev('2010–2011 Ivorian crisis', '2010—2011年科特迪瓦危机', 'evt.civil_war', 2010, 2011, [(CIV, 'party', PH_)],
   'Both Gbagbo and Ouattara claimed the election of November 2010; after months of fighting, Ouattara\'s forces with French and UN support captured Gbagbo in Abidjan (11 April 2011); about 3,000 died.',
   '巴博与瓦塔拉均宣称赢得2010年11月选举；数月战斗后，瓦塔拉部队在法国与联合国支持下于阿比让俘获巴博（2011年4月11日）；约三千人死亡。', SRC[CIV], wikidata='Q909819')
ev('2016 Ivorian constitutional referendum', '2016年科特迪瓦宪法公投', 'evt.election', 2016, 2016, [(CIV, 'party', '')],
   'The referendum of 30 October 2016 approved the constitution of the Third Republic, which created a vice-president and a senate.', '2016年10月30日公投通过第三共和国宪法，设副总统与参议院。', SRC[CIV], wikidata='Q26971166')
# The Akan and Agni states
ev('Ashanti–Akim–Akwapim War', '阿散蒂—阿基姆—阿夸平战争', 'evt.war', 1814, 1816, [(ASA, 'party', ''), (AKY, 'party', ''), (FAN, 'affected', EN_)],
   'Asante under Osei Bonsu defeated the Akyem and Akuapem alliance (1814) on its way to the coast, seized Accra and made the Fante country an Asante province (1816).',
   '奥塞·邦苏治下之阿散蒂于南下海岸途中击败阿基姆与阿夸平联军（1814年），夺取阿克拉，并使芳蒂地区成为阿散蒂一省（1816年）。', AY_SRC, wikidata='Q722041')
ev('French protectorate over Sanwi', '法国保护桑维', 'evt.treaty', 1843, 1843, [(SAN, 'affected', EN_), (JULY, 'party', '')],
   'Lieutenant Fleuriot de Langle signed a protectorate treaty with King Amon N\'Douffou at Krindjabo (4 July 1843), and France built Fort Joinville at Assinie.',
   '弗勒里奥·德朗格勒中尉与国王阿蒙·恩杜福于克林贾博签订保护条约（1843年7月4日），法国于阿西尼建茹安维尔堡。', SA_SRC)
ev('Proclamation of the Gold Coast Colony', '黄金海岸殖民地宣布成立', 'evt.annexation', 1874, 1874, [(GBR, 'party', ''), (AKY, 'affected', EN_)],
   'After the Third Anglo-Ashanti War, Britain made the Gold Coast forts a colony and the states of the coast and the Akyem country a protectorate (24 July 1874).',
   '第三次英国—阿散蒂战争后，英国将黄金海岸诸堡垒设为殖民地，沿海诸国与阿基姆地区设为保护地（1874年7月24日）。', AY_SRC)

# ------------------------------------------------------------------ 9. records (exclusions.csv): X1329, X1330, X1333 passed (D2 a, D3 a, D4 a); C081 as rows (D1 a)
for xid, reason, rzh in [
        ('X1329', 'The Fante coalition decided (S310 D2 a): the Fante federation is added, c. 1700–1816, under I5 v1.12', '芳蒂联合已定（S310 D2 a）：依I5 v1.12增补芳蒂联邦，约1700—1816年'),
        ('X1330', 'Akyem Abuakwa after 1730 decided (S310 D3 a): added, c. 1733–1874, with Asante\'s tributary years as a phase', '1730年后之阿基姆阿布阿夸已定（S310 D3 a）：增补，约1733—1874年，阿散蒂纳贡年代为一阶段'),
        ('X1333', 'Sanwi decided (S310 D4 a): the Kingdom of Sanwi is added, c. 1740–1843', '桑维已定（S310 D4 a）：增补桑维王国，约1740—1843年')]:
    d.delete_exclusion(xid, reason=reason, source=SRC[{'X1329': FAN, 'X1330': AKY, 'X1333': SAN}[xid]])
    for r_ in d.t['retired_ids']:
        if r_['id'] == xid and not r_['reason_zh']:
            r_['reason_zh'] = rzh
            d._touch('retired_ids')

# ------------------------------------------------------------------ 10. administrations (W10): the European forts and the colonies before independence
FRS = lambda a, b: ';'.join(p for p, (s, e) in FR.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, cert, nen, nzh, q in [
        ('Portuguese Gold Coast (1482–1642)', '葡属黄金海岸（1482—1642年）', 'colony', 1482, 1642, 'P00528', 'GHA', C,
         'São Jorge da Mina (Elmina, 1482) and the forts of Axim and Shama, governed by Portuguese captains for the gold trade, until the Dutch took Elmina (1637) and Axim (1642).',
         '圣若热达米纳（埃尔米纳，1482年）与阿克西姆、沙马诸堡，由葡萄牙司令为黄金贸易治理，至荷兰攻取埃尔米纳（1637年）与阿克西姆（1642年）止。', 'Q770048'),
        ('Dutch Gold Coast (1598–1872)', '荷属黄金海岸（1598—1872年）', 'colony', 1598, 1872, 'P00812;P00905;P00950', 'GHA', C,
         'Forts of the Dutch West India Company and, from 1791, the Dutch state, with Elmina as their seat from 1637; the forts east of Elmina were exchanged with Britain (1868) and the rest sold to it (6 April 1872).',
         '荷兰西印度公司及1791年起荷兰国家之堡垒，1637年起以埃尔米纳为驻地；埃尔米纳以东诸堡与英国交换（1868年），其余售予英国（1872年4月6日）。', 'Q770776'),
        ('Danish Gold Coast (1658–1850)', '丹属黄金海岸（1658—1850年）', 'colony', 1658, 1850, 'P00409', 'GHA', C,
         'Christiansborg at Osu (Accra) and the forts to the east along the coast to the Volta, governed by the Danish companies and the crown, sold to Britain (30 March 1850).',
         '奥苏（阿克拉）之克里斯蒂安斯堡及沿海向东至沃尔特河之诸堡，由丹麦公司与王室治理，1850年3月30日售予英国。', 'Q770833'),
        ('Brandenburger Gold Coast (1682–1717)', '勃兰登堡黄金海岸（1682—1717年）', 'colony', 1682, 1717, 'P01436;P00780', 'GHA', C,
         'Gross Friedrichsburg at Pokesu (Princes Town) and smaller forts of the Brandenburg African Company and, from 1711, the Prussian crown, sold to the Dutch (18 December 1717).',
         '勃兰登堡非洲公司及1711年起普鲁士王室于波克苏（普林斯敦）之大弗里德里希斯堡与小型堡垒，1717年12月18日售予荷兰。', 'Q700023'),
        ('Gold Coast colony (1821–1957)', '黄金海岸殖民地（1821—1957年）', 'colony', 1821, 1957, GBR, 'GHA', C,
         'The British forts (company posts from 1631), a crown colony under Sierra Leone from 7 May 1821, company rule again 1828–1843, a separate colony from 1850 with the Danish (1850) and Dutch (1872) forts, the Gold Coast Colony and protectorate from 24 July 1874; self-government from 1951, independence as Ghana (6 March 1957).',
         '英国诸堡（1631年起为公司据点），1821年5月7日起为隶属塞拉利昂之直辖殖民地，1828—1843年复归公司治理，1850年起为单独殖民地，并得丹麦（1850年）与荷兰（1872年）诸堡，1874年7月24日起为黄金海岸殖民地及保护地；1951年起自治，1957年3月6日以加纳之名独立。', 'Q503623'),
        ('Ashanti (1896–1957)', '阿散蒂（1896—1957年）', 'colony', 1896, 1957, GBR, 'GHA', C,
         'A British protectorate after the occupation of Kumasi (1896), annexed as a colony under the governor of the Gold Coast (1 January 1902) after the War of the Golden Stool, a region of the Gold Coast from 1953, part of Ghana in 1957.',
         '占领库马西后之英国保护地（1896年），金凳战争后于1902年1月1日并为隶属黄金海岸总督之殖民地，1953年起为黄金海岸之一区，1957年并入加纳。', ''),
        ('Northern Territories of the Gold Coast (1897–1957)', '黄金海岸北部领地（1897—1957年）', 'protectorate', 1897, 1957, GBR, 'GHA', C,
         'The military protectorate north of Ashanti (15 October 1897: Dagbon, Mamprugu, Gonja and the stateless peoples), under a chief commissioner at Tamale from 1902, part of Ghana in 1957.',
         '阿散蒂以北之军事保护地（1897年10月15日：达戈姆巴、曼普鲁古、贡贾及无国家之诸民族），1902年起由驻塔马利之首席专员治理，1957年并入加纳。', 'Q1998749'),
        ('British Togoland (1916–1957)', '英属多哥兰（1916—1957年）', 'mandate', 1916, 1957, GBR, 'GHA', C,
         'The British zone of German Togo (27 December 1916), a League of Nations mandate (1922) and a UN trust territory (1946) governed with the Gold Coast; united with it by the plebiscite of 9 May 1956, part of Ghana in 1957.',
         '德属多哥之英国占领区（1916年12月27日），国际联盟委任统治地（1922年）与联合国托管领土（1946年），与黄金海岸合治；经1956年5月9日公投与之合并，1957年并入加纳。', 'Q797527'),
        ('Sierra Leone Colony and Protectorate (1808–1961)', '塞拉利昂殖民地与保护地（1808—1961年）', 'colony', 1808, 1961, GBR, 'SLE', C,
         'Freetown a crown colony from 1 January 1808 (the Sierra Leone Company\'s settlement before, recorded, S297 C059), seat of the governors of British West Africa at times, with the protectorate over the hinterland from 31 August 1896; self-government from 1954, independence (27 April 1961).',
         '1808年1月1日起弗里敦为直辖殖民地（此前为塞拉利昂公司之定居地，已记录，S297 C059），曾为英属西非总督驻地，1896年8月31日起兼有对腹地之保护地；1954年起自治，1961年4月27日独立。', 'Q30059027'),
        ('French Ivory Coast (1843–1960)', '法属科特迪瓦（1843—1960年）', 'colony', 1843, 1960, FRS(1843, 1960), 'CIV', C,
         'The forts at Grand-Bassam and Assinie under the protectorate treaties of 1842–1843, left to the trader Verdier (1871–1889), a colony from 10 March 1893 within French West Africa (1895), an overseas territory (1946) and the autonomous republic (1958), until independence (7 August 1960).',
         '依1842—1843年保护条约之大巴萨姆与阿西尼诸堡，委于商人维尔迪耶（1871—1889年），1893年3月10日起为殖民地，属法属西非（1895年），1946年为海外领地，1958年为自治共和国，至独立（1960年8月7日）止。', '')]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, **kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-29)
for pid_, name, rel_, q, nen, nzh in [
        (LBR, 'Republic of Liberia', 'same', 'Q1014', 'Snapshots 1848 to 2024 (101.8 to 99.4); the data starts in 1847 (date_check)', '快照1848—2024年（101.8至99.4）；本数据始于1847年（date_check）'),
        (GHR, 'Ghana', 'same', 'Q5555325', 'Snapshots 1958 to 1960 (240.7) for the realm; the data starts in 1957 (date_check)', '王国时期快照1958—1960年（240.7）；本数据始于1957年（date_check）'),
        (GHA, 'Ghana', 'same', 'Q117', 'Snapshots 1960 to 2024 (241.0); the 1960 snapshot is shared with the realm', '快照1960—2024年（241.0）；1960年快照与王国共用'),
        (SLR, 'Sierra Leone', 'same', 'Q14920623', 'Snapshots 1961 to 1972 (74.4), past the republic of 1971 (date_check)', '快照1961—1972年（74.4），越过1971年共和国（date_check）'),
        (SLE, 'Sierra Leone', 'same', 'Q1044', 'Snapshots 1973 to 2024 (74.4); the republic starts in 1971 (date_check)', '快照1973—2024年（74.4）；共和国始于1971年（date_check）'),
        (CIV, 'Republic of Côte d\'Ivoire', 'same', 'Q1008', 'Snapshots 1961 to 2024 (321.6); the data starts in 1960 (date_check)', '快照1961—2024年（321.6）；本数据始于1960年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11b. flags (§7c): the national flags, adopted by law
FLG = [
    (LBR, 1847, '', 'Flag of Liberia.svg', 'Flag of Liberia', '利比里亚国旗', 'official', 'Eleven red and white stripes with a white star on a blue canton, adopted on 16 July 1847 (WorldStatesmen).',
     '十一道红白条纹，蓝色左上角饰白星，1847年7月16日采用（WorldStatesmen）。'),
    (MDL, 1854, 1857, 'Flag of the Republic of Maryland.svg', 'Flag of Maryland in Liberia', '利比里亚之马里兰旗', 'attested', 'The flag of the independent State of Maryland (enwiki infobox, 1854–1857).',
     '独立之马里兰州旗帜（英文维基信息框，1854—1857年）。'),
    (GHR, 1957, 1960, 'Flag of Ghana.svg', 'Flag of Ghana', '加纳国旗', 'official', 'Red, gold and green with a black star, adopted at independence (6 March 1957).', '红金绿三色中饰黑星，独立时采用（1957年3月6日）。'),
    (GHA, 1960, 1964, 'Flag of Ghana.svg', 'Flag of Ghana', '加纳国旗', 'official', 'The flag of 1957, kept by the republic until 1 January 1964.', '1957年之国旗，共和国沿用至1964年1月1日。'),
    (GHA, 1964, 1966, 'Flag of Ghana (1964–1966).svg', 'Flag of Ghana (1964–1966)', '加纳国旗（1964—1966年）', 'official', 'The CPP\'s red, white and green with the black star, the one-party flag (1 January 1964–28 February 1966).',
     '人民大会党之红白绿三色饰黑星，一党制时期国旗（1964年1月1日至1966年2月28日）。'),
    (GHA, 1966, '', 'Flag of Ghana.svg', 'Flag of Ghana', '加纳国旗', 'official', 'The flag of 1957, restored on 28 February 1966.', '1957年之国旗，1966年2月28日恢复。'),
    (SLR, 1961, 1971, 'Flag of Sierra Leone.svg', 'Flag of Sierra Leone', '塞拉利昂国旗', 'official', 'Green, white and blue, adopted at independence (27 April 1961).', '绿白蓝三色，独立时采用（1961年4月27日）。'),
    (SLE, 1971, '', 'Flag of Sierra Leone.svg', 'Flag of Sierra Leone', '塞拉利昂国旗', 'official', 'The flag of 1961, kept by the republic.', '1961年之国旗，共和国沿用。'),
    (CIV, 1960, '', 'Flag of Côte d\'Ivoire.svg', 'Flag of Côte d\'Ivoire', '科特迪瓦国旗', 'official', 'Orange, white and green, adopted on 3 December 1959 (WorldStatesmen).', '橙白绿三色，1959年12月3日采用（WorldStatesmen）。')]
for pid_, s_, e_, fn, nen_, nzh_, evd, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence=evd, source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=C, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S308–S309 and the Akan states of S305.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
WAR = g('D', 'Civil war and collapse of state control.', '内战与国家控制崩溃。')
RT = {
  LBR: [CC(g('D', 'A poor coastal trading economy in debt.', '负债之贫穷沿海贸易经济。'), g('D', 'A weak militia against the interior peoples.', '对内地诸族之民兵孱弱。'), OR, OR,
           g('C', 'A working constitutional republic of settlers.', '运转之定居者宪政共和国。'), g('D', 'Settler domination of the indigenous majority.', '定居者支配土著多数。')),
        CC(g('D', 'Receivership and the Firestone dependence.', '财政托管与依赖费尔斯通。'), g('D', 'Lost territory to Britain and France.', '失地于英法。'), OR, OR,
           g('C', 'Stable one-party oligarchy.', '稳定之一党寡头统治。'), g('D', 'Forced labour exported to Fernando Po.', '强迫劳工输往费尔南多波。')),
        CC(g('B', 'Iron ore and rubber boom under the Open Door.', '门户开放下之铁矿与橡胶繁荣。'), OR, OR, OR, g('C', 'Personal rule within a stable oligarchy.', '稳定寡头中之个人统治。'), g('C', 'Suffrage extended to the interior.', '选举权扩及内地。')),
        CC(g('D', 'Capital flight and decline.', '资本外逃与衰退。'), OR, OR, OR, JUN, g('D', 'Public executions and ethnic favouritism.', '公开处决与族群偏袒。')),
        CC(g('D', 'Debt and collapse of revenue.', '债务与财政收入崩溃。'), OR, OR, OR, g('D', 'A rigged election and repression.', '舞弊选举与镇压。'), g('D', 'Massacres in Nimba County.', '宁巴县屠杀。')),
        CC(g('D', 'The economy destroyed by war.', '经济为战争所毁。'), g('D', 'Factions and foreign peacekeepers.', '派系林立与外国维和部队。'), g('D', 'Child soldiers and atrocity.', '童兵与暴行。'), OR, WAR,
           g('D', 'About 200,000 dead.', '约二十万人死亡。')),
        CC(g('D', 'Sanctions and diamond and timber plunder.', '制裁与钻石、木材掠夺。'), g('D', 'Lost a second civil war.', '输掉第二次内战。'), OR, OR, g('D', 'A warlord presidency.', '军阀总统制。'),
           g('D', 'Renewed displacement and abuse.', '再度流离失所与虐待。')),
        CC(g('D', 'Aid-dependent recovery.', '依赖援助之恢复。'), OR, OR, OR, g('C', 'A UN-backed transition.', '联合国支持之过渡。'), OR),
        CC(g('C', 'Debt relief and slow growth.', '债务减免与缓慢增长。'), OR, OR, OR, g('B', 'Peaceful elected transfers of power.', '民选政权和平交接。'), g('D', 'The Ebola epidemic.', '埃博拉疫情。'))],
  MDL: [CC(g('D', 'A tiny settlement in want.', '贫乏之小定居点。'), g('D', 'Could not hold off the Grebo.', '不能抵御格雷博人。'), OR, OR, OR, OR)],
  GHR: [CC(g('B', 'The world\'s leading cocoa producer with reserves.', '世界首要可可产地，储备充足。'), OR, g('B', 'The beacon of African independence.', '非洲独立之灯塔。'), OR,
           g('C', 'Elected government drifting to detention laws.', '民选政府渐行拘留法。'), OR)],
  GHA: [CC(g('C', 'State industrialisation with cocoa money.', '以可可收入推行国家工业化。'), OR, g('B', 'Pan-African centre of ideas.', '泛非思想中心。'), OR,
           g('C', 'Executive presidency with growing repression.', '行政总统制，压制渐增。'), OR),
        CC(g('D', 'Debt and falling cocoa prices.', '债务与可可价格下跌。'), OR, OR, g('B', 'The Akosombo Dam and Volta Lake.', '阿科松博水坝与沃尔特湖。'), g('D', 'A one-party personal regime.', '一党个人政权。'), OR),
        CC(OR, OR, OR, OR, g('C', 'A junta that returned power to civilians.', '还政于民之军政府。'), OR),
        CC(g('D', 'Devaluation crisis.', '货币贬值危机。'), OR, OR, OR, g('B', 'A parliamentary democracy.', '议会民主制。'), g('D', 'Mass expulsion of aliens.', '大规模驱逐外侨。')),
        CC(g('D', 'Kalabule corruption and inflation.', '“卡拉布莱”腐败与通胀。'), OR, OR, OR, JUN, g('D', 'Executions of former leaders.', '处决前领导人。')),
        CC(g('D', 'Economic collapse.', '经济崩溃。'), OR, OR, OR, g('C', 'An elected but short-lived government.', '民选然短命之政府。'), OR),
        CC(g('C', 'Collapse, then the IMF recovery programme.', '崩溃后实施国际货币基金组织复苏计划。'), OR, OR, OR, g('D', 'Military revolutionary rule.', '军人革命统治。'), g('D', 'Famine and returnees from Nigeria (1983).', '饥荒与自尼日利亚返回者（1983年）。')),
        CC(g('B', 'Steady growth, gold and oil.', '稳定增长，黄金与石油。'), OR, g('B', 'Highlife, literature and a free press.', '高生活音乐、文学与新闻自由。'), OR,
           g('A', 'Repeated peaceful alternation of parties.', '政党多次和平轮替。'), g('B', 'Stable society and falling poverty.', '社会稳定，贫困下降。'))],
  SLR: [CC(g('C', 'Diamonds and iron ore.', '钻石与铁矿。'), OR, OR, OR, g('C', 'Elected governments, ethnic rivalry.', '民选政府，族群对立。'), OR),
        CC(OR, OR, OR, OR, JUN, OR),
        CC(g('C', 'Diamond revenue.', '钻石收入。'), OR, OR, OR, g('C', 'Civilian rule under strain.', '承压之文官统治。'), OR)],
  SLE: [CC(g('D', 'Diamond smuggling and decline.', '钻石走私与衰退。'), OR, OR, OR, g('D', 'Executive rule and repression.', '行政统治与镇压。'), OR),
        CC(g('D', 'Collapse of the state economy.', '国家经济崩溃。'), g('D', 'Could not stop the RUF.', '未能阻止革命联合阵线。'), OR, OR, g('D', 'Corrupt one-party rule.', '腐败之一党统治。'), OR),
        CC(g('D', 'War economy and plunder.', '战争经济与掠夺。'), g('D', 'Relied on mercenaries.', '依赖雇佣军。'), OR, OR, JUN, g('D', 'Amputations and massacres.', '截肢与屠杀。')),
        CC(g('D', 'Ruined by war.', '为战争所毁。'), OR, OR, OR, g('C', 'An elected government at war.', '战时民选政府。'), g('D', 'War atrocities continued.', '战争暴行持续。')),
        CC(g('D', 'Looting of Freetown.', '弗里敦遭劫掠。'), g('D', 'Expelled by ECOMOG.', '为西非维和部队驱逐。'), OR, OR, JUN, g('D', 'Terror in the capital.', '首都恐怖统治。')),
        CC(g('C', 'Recovery on minerals and aid.', '依矿产与援助恢复。'), OR, OR, OR, g('B', 'Peaceful elected transfers since 2007.', '2007年起民选政权和平交接。'), g('D', 'The war\'s end, then Ebola.', '战争结束，继而埃博拉。'))],
  CIV: [CC(g('A', 'The Ivorian miracle of cocoa and coffee.', '可可与咖啡之科特迪瓦奇迹。'), OR, OR, OR, g('C', 'Stable single-party paternalism.', '稳定之一党家长制。'), g('B', 'Prosperity drew millions of migrants.', '繁荣吸引数百万移民。')),
        CC(g('C', 'Adjustment and the CFA devaluation.', '结构调整与非洲法郎贬值。'), OR, OR, OR, g('C', 'Multiparty but exclusionary politics.', '多党然排斥性政治。'), g('D', 'Ivoirité and ethnic tension.', '“科特迪瓦性”与族群紧张。')),
        CC(OR, OR, OR, OR, JUN, OR),
        CC(g('D', 'A divided economy in war.', '战时分裂之经济。'), g('D', 'The country split for years.', '国家分裂多年。'), OR, OR, g('D', 'Civil war and a stolen election.', '内战与窃取选举。'), g('D', 'Massacres in the west.', '西部屠杀。')),
        CC(g('A', 'One of Africa\'s fastest-growing economies.', '非洲增长最快之经济体之一。'), OR, OR, OR, g('C', 'Stable but dominant presidency.', '稳定然一家独大之总统制。'), OR)],
  FAN: [CC(g('B', 'Anomabo the leading port of the coast.', '阿诺马布为沿岸首要港口。'), g('B', 'Conquered Asebu, Agona and Fetu.', '征服阿塞布、阿戈纳与费图。'), OR, OR,
           g('C', 'Council government bound by oaths.', '受誓约约束之议事政府。'), g('D', 'Centre of the slave trade.', '奴隶贸易中心。'))],
  AKY: [CC(g('B', 'Rich gold districts of the Birim.', '比里姆河富饶金矿区。'), g('B', 'Ruled Accra after Akwamu\'s fall.', '阿夸穆衰亡后统治阿克拉。'), OR, OR, OR, OR),
        CC(g('C', 'Gold and trade under tribute.', '纳贡下之黄金与贸易。'), g('C', 'Rose against Asante more than once.', '屡次起兵反阿散蒂。'), OR, OR, OR, OR),
        CC(OR, g('C', 'Fought at Katamanso.', '参与卡塔曼索之战。'), OR, OR, g('C', 'A regency by a woman ruler.', '女性统治者之摄政。'), OR),
        CC(g('C', 'Palm oil and gold trade.', '棕榈油与黄金贸易。'), OR, OR, OR, OR, OR),
        CC(OR, OR, OR, OR, OR, OR)],
  SAN: [CC(g('C', 'Lagoon trade with European ships.', '与欧洲船只之潟湖贸易。'), OR, OR, OR, OR, OR)]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
BAD_ZH = [(r['ruler_id'], r['note_zh']) for r in d.t['rulers'] if r['polity_id'] in ALL and re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh']))]
assert not BAD_ZH, BAD_ZH
d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('new polities', NEW, '| events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| administrations', ADM)
