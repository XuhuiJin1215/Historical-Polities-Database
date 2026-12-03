"""S355 — S3-G18-B3: the Lesser Antilles and Trinidad, with the G18 close. Trinidad and Tobago (the realm P01186 and the republic P01263),
Barbados (the realm P01209 and the republic P01358), Grenada (P01245), the Commonwealth of Dominica (P01270), Saint Lucia (P01277), Saint
Vincent and the Grenadines (P01278), Antigua and Barbuda (P01281) and Saint Kitts and Nevis (P01284) re-phased and their ruler lists checked;
the Black Caribs of Saint Vincent tested and recorded; the Republic of Anguilla added (P02430, 1967–1969, D2 b); the French revolutionary
regimes of 1794–1798 recorded (R2 a); the British, French, Dutch, Danish and Swedish colonies, the Knights' islands, the West Indies Federation and the Associated States as
administrations (W10). Standards v1.65 (R1 a, R2 a of S352; v1.64 R3 a; v1.57 I3 note; S309 D1; S354 D14; the S328 labels).
Every ruler row checked against the English Wikipedia ("Governor-General of …", "List of prime ministers of …", "List of presidents of
Trinidad and Tobago", "President of Dominica", "President of Barbados", "Jeffrey Bostic") and an independent list: WorldStatesmen "Trinidad",
"Barbados", "Grenada", "Dominica", "Saint_Lucia", "Saint_Vincent", "Antigua_and_Barbuda", "Saint_Kitts_and_Nevis" (all .html), read
2026-12-01; office changes after June 2026 checked by web search (Finisterre acting governor-general of Saint Lucia from 1 August 2026; the
Grenadian election of 5 November 2026; the incumbents of the other states in office in October–November 2026).
PROPOSED 2026-12-01 (S355); DECIDED 2026-12-01: D2 b, D1 and D3–D9 a; applied the same day. Report notes/sessions/2026-12-01-S355-G18-B3.md. Templates: changes/S354_G18_B2.py, changes/S351_G17_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Black Caribs of Saint Vincent (S352 C013): 'a' non_polity (X1566): chiefs of districts, no standing paramount; the treaty of 1773
     signed by some 28 chiefs of eleven districts | 'b' added c. 1748–1773, disputed (Tourouya, Chatoyer; the treaty read under S345 R3 a).
  D2 The Republic of Anguilla (C024) [CHOSEN b]: 'a' i3: six months of self-rule (July 1967 – January 1968), a year under the Senior British
     Official, six weeks as a republic (February–March 1969) | 'b' added 1967–1969 (+1 polity).
  D3 Grenada 1979–1984: 'a' three phases: the People's Revolutionary Government as a one-party state (gov.party, Marxism–Leninism), the
     governor-general's interim administration (provisional), the realm restored | 'b' the PRG as gov.auth (no phase change).
  D4 Phasing of the realms and republics (S354 D14 practice): 'a' a boundary at each general election that began or ended a party's
     tenure of about a decade (9.5 years or more): 36 phases | 'b' one phase per polity except Grenada (−22 phases).
  D5 Acting rows found in WorldStatesmen only (McShine 1972–1973, Seignoret 1983, King 2007, Dacon to September 2002, Seaton 2015 in both):
     'a' entered as acting, probable | 'b' not entered (−3 rows).
  D6 Articles for the realms: 'a' enwiki blank for the realm of Trinidad and Tobago (1962–1976) and the realm of Barbados (1966–2021): the
     country articles go to the republics (Q754, Q244) | 'b' both Barbados polities linked to Q244 (+1 V43 warning).
  D7 Country codes for the territories (the V12 scope item, S351, S354): 'a' fourteen codes (AIA, VGB, CYM, TCA, MSR, VIR, MTQ, GLP, MAF,
     BLM, ABW, CUW, SXM, BES) | 'b' the parent codes GBR, USA, FRA, NLD.
  D8 The West Indies Associated States (X1553): 'a' six administration rows, type protectorate (the United Kingdom kept defence and external
     affairs) | 'b' the colony rows run on to independence (−6 rows).
  D9 Administrations (W10): 'a' the rows A0860 onwards (§11) | 'b' —.
Run from the repo root:  python changes/S355_G18_B3.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S355')
DATE = '2026-12-01'
W = 'enwiki'
TT1, TT2, BB1, BB2, GD, DM, LC, VC, AG, KN = ('P01186', 'P01263', 'P01209', 'P01358', 'P01245', 'P01270', 'P01277', 'P01278', 'P01281',
                                             'P01284')
OLD = (TT1, TT2, BB1, BB2, GD, DM, LC, VC, AG, KN)
GBR, USA, ENG, CWE, FRK, FR1, FE1, FRB, FRJ, FR2, FE2, FR3, FR4, FR5, CAS = ('P00859', 'P00895', 'P00487', 'P01429', 'P00339', 'P00904',
    'P00920', 'P00949', 'P00972', 'P01001', 'P01008', 'P01033', 'P01115', 'P01157', 'P00579')
NLR, NLK, BAT, DEN, SWE, COU, KHO = 'P00812', 'P00950', 'P00905', 'P00409', 'P00432', 'P02011', 'P00787'
TAG = ('S3-G18-B3 (S355): ', 'S3-G18-B3（S355）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.caribbean'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    TTW=('enwiki_trinidad_g18b3', 'English Wikipedia, "Governor-General of Trinidad and Tobago", "List of presidents of Trinidad and Tobago", '
         '"List of prime ministers of Trinidad and Tobago", "Trinidad and Tobago", "History of Trinidad and Tobago", "History of Tobago", '
         '"Curonian colonization of the Americas", "Demographics of Trinidad and Tobago", "Flag of Trinidad and Tobago", "Jamaat al Muslimeen '
         'coup attempt" and the election articles named in the script (built-in browser, through the API, S355)',
         'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Trinidad_and_Tobago',
         'Queen Elizabeth II 31 August 1962 – 1 August 1976; governors-general Hochoy (to 15 September 1972) and Clarke (to 1 August 1976); '
         'presidents Clarke (1 August 1976; elected 24 September 1976) to 19 March 1987, Hassanali, Robinson, Richards, Carmona, Weekes, '
         'Kangaloo (20 March 2023, incumbent); prime ministers Williams (to his death, 29 March 1981), Chambers, Robinson (19 December 1986), '
         'Manning, Panday, Manning, Persad-Bissessar, Rowley (9 September 2015 – 17 March 2025), Young, Persad-Bissessar (1 May 2025, incumbent); '
         'Trinidad Spanish to 1797; Tobago Dutch, Courlander, French and British, joined to Trinidad in 1889; the elections of 15 December 1986, '
         '7 September 2015 and 28 April 2025; population tables 1950–2025.'),
    TTS=('worldstatesmen_trinidad_g18b3', 'WorldStatesmen, "Trinidad and Tobago" (Trinidad.html), read 2026-12-01 (S355)',
         'https://www.worldstatesmen.org/Trinidad.html',
         'Trinidad a Spanish colony 15 December 1521, settled 15 May 1592, occupied by Britain 18 February 1797 and ceded 27 March 1802; Tobago '
         'British 10 February 1763 (French 1781–1793, 1802–1803); the Colony of Trinidad and Tobago 1 January 1889; the West Indies Federation 3 '
         'January 1958 – 31 May 1962; independence 31 August 1962; the republic 1 August 1976; McShine acting governor-general 15 September 1972 '
         '– 31 January 1973; Clarke acting president to 28 January 1977; Robinson "Jamaat al-Muslimeen hostage 27 Jul - 1 Aug 1990"; the Queen '
         'styled Queen of Trinidad and Tobago from 2 November 1962; ethnic groups (East Indian 35.4%, African 34.2%, 2011) and religions '
         '(Protestant 32.1%, Roman Catholic 21.6%, Hindu 18.2%, Muslim 5%, 2011); the federation\'s governor-general Lord Hailes.'),
    BBW=('enwiki_barbados_g18b3', 'English Wikipedia, "Governor-General of Barbados", "List of prime ministers of Barbados", "President of '
         'Barbados", "Jeffrey Bostic", "Barbados", "History of Barbados", "Monarchy of Barbados", "Republicanism in Barbados", "Demographics of '
         'Barbados", "Flag of Barbados" and the election articles named in the script (built-in browser, through the API, S355)',
         'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Barbados',
         'Governors-general Stow (30 November 1966) to Mason (8 January 2018 – 30 November 2021), with Douglas (1976, 1984), Denys Williams '
         '(1995–1996), Belgrave (1 November 2011 – 30 May 2012) and Greaves (1 July 2017 – 8 January 2018) acting; prime ministers Barrow (30 '
         'November 1966), Adams (8 September 1976, died 11 March 1985), St John, Barrow (died 1 June 1987), Sandiford, Arthur (7 September 1994 – '
         '16 January 2008), Thompson (died 23 October 2010), Stuart, Mottley (25 May 2018, incumbent; elected 2018, 2022, 2026); the republic of '
         '30 November 2021, Mason president to 30 November 2025, Bostic elected 7 October 2025 and in office from 30 November 2025; the elections '
         'of 2 September 1976, 28 May 1986, 6 September 1994, 15 January 2008, 24 May 2018, 19 January 2022, 11 February 2026; population tables.'),
    BBS=('worldstatesmen_barbados_g18b3', 'WorldStatesmen, "Barbados" (Barbados.html), read 2026-12-01 (S355)', 'https://www.worldstatesmen.org/Barbados.html',
         'English colony 17 February 1627 (proprietary to 1652, 1660–1661), crown colony 13 June 1663, royalist 7 May 1650 – 17 January 1652, '
         'part of the Windward Islands 1833–1885, self rule 1 February 1954, the federation 1958–1962, independence 30 November 1966, the '
         'republic 30 November 2021; the governors-general and presidents with day dates (Husbands to 2 November 2011); Barrow premier from 8 '
         'December 1962 and prime minister from 18 November 1966; the Queen styled Queen of Barbados from 4 May 1967; ethnic groups (African '
         'descent 92.4%, 2010) and religions (Protestant 66.3%, Anglican 23.9%, none 20.6%, 2010).'),
    WWW=('enwiki_windwards_g18b3', 'English Wikipedia, "Governor-General of Grenada", "List of prime ministers of Grenada", "People\'s '
         'Revolutionary Government", "United States invasion of Grenada", "President of Dominica", "List of prime ministers of Dominica", '
         '"Governor-General of Saint Lucia", "Prime Minister of Saint Lucia", "Governor-General of Saint Vincent and the Grenadines", "Prime '
         'Minister of Saint Vincent and the Grenadines", "History of Grenada", "History of Saint Lucia", "British Windward Islands", '
         '"Demographics of …", "Flag of …" and the election and disaster articles named in the script (built-in browser, through the API, S355)',
         'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Grenada',
         'Grenada: governors-general de Gale (7 February 1974) to La Grenade (7 May 2013, incumbent); prime ministers Gairy (to 13 March 1979, '
         'deposed), Bishop (PRG, to 14 October 1983), Coard (14–19 October 1983), Austin (Revolutionary Military Council, 19–30 October 1983), '
         'Scoon (31 October – 9 December 1983), Brathwaite (chairman of the Interim Advisory Council, 9 December 1983 – 4 December 1984), Blaize '
         'to D. Mitchell (24 June 2022; re-elected 2026). Dominica: presidents Cools-Lartigue (3 November 1978) to Burton (2 October 2023, '
         'incumbent); prime ministers John to Skerrit (8 January 2004, incumbent). Saint Lucia: governors-general Lewis (22 February 1979) to '
         'Errol Charles (acting 11 November 2021, governor-general 1 November 2024 – 31 July 2026) and Finisterre (acting from 1 August 2026); '
         'prime ministers Compton to Pierre (28 July 2021; re-elected 1 December 2025). Saint Vincent: governors-general Gun-Munro (27 October '
         '1979) to Stanley John (6 January 2026); prime ministers Cato to Gonsalves (to 28 November 2025) and Friday (28 November 2025).'),
    WWS=('worldstatesmen_windwards_g18b3', 'WorldStatesmen, "Grenada" (Grenada.html), "Dominica" (Dominica.html), "Saint Lucia" '
         '(Saint_Lucia.html), "Saint Vincent and the Grenadines" (Saint_Vincent.html), read 2026-12-01 (S355)', 'https://www.worldstatesmen.org/Grenada.html',
         'Grenada French 20 June 1650, British 4 March 1762 (French 1779–1784), Fédon 2 March 1795 – 10 June 1796, the Windward Islands 1833–1960, '
         'associated state 3 March 1967, independence 7 February 1974, the PRG 13 March 1979 – 25 October 1983, occupied by US and East Caribbean '
         'forces 25 October – 6 November 1983; Scoon "detained ... 20-25 Oct 1983"; Coard acting for Bishop 26 September – 8 October 1983. '
         'Dominica: the Carib treaty of 31 March 1660, British 1761/1763 (French 1778–1784), the Leeward Islands 1832–1940, the Windward Islands '
         '1940–1960, associated state 1 March 1967, independence 3 November 1978; Degazon "left Dominica on 11 Jun 1979"; Seignoret "acting for '
         'Lamothe Marie 23 May - 20 Dec 1983". Saint Lucia: French colony 1643, British occupations 1762–1803, British 22 June 1803, '
         'independence 22 February 1979; King acting prime minister from 1 May 2007 for Compton. Saint Vincent: British 26 February 1762, the '
         'Carib treaty of 17 February 1773, the Carib deportation of 1796, associated state 27 October 1969, independence 27 October 1979; '
         'principal chiefs of the Caribs Tourouya, Chatoyer and Duvallé; Dacon acting 3 June – 2 September 2002. Ethnic groups and religions.'),
    LIW=('enwiki_leewards_g18b3', 'English Wikipedia, "Governor-General of Antigua and Barbuda", "List of prime ministers of Antigua and '
         'Barbuda", "Governor-General of Saint Kitts and Nevis", "Prime Minister of Saint Kitts and Nevis", "Saint Christopher-Nevis-Anguilla", '
         '"British Leeward Islands", "History of Antigua and Barbuda", "Demographics of …", "Flag of …" and the election articles named in the '
         'script (built-in browser, through the API, S355)', 'https://en.wikipedia.org/wiki/Governor-General_of_Antigua_and_Barbuda',
         'Antigua: governors-general Jacobs (1 November 1981), Carlisle (to 30 June 2007), Lake-Tack, Rodney Williams (14 August 2014, '
         'incumbent); prime ministers V. Bird, L. Bird (9 March 1994), Spencer (24 March 2004), Browne (13 June 2014; elected 2014, 2018, 2023, '
         '2026). Saint Kitts and Nevis: governors-general Arrindell (19 September 1983), Sebastian, Lawrence, Seaton (acting 19 May – 2 September '
         '2015), Liburd (1 February 2023, incumbent); prime ministers Simmonds, Douglas (7 July 1995), Harris (18 February 2015), Drew (6 August '
         '2022, incumbent); the colony of Saint Christopher-Nevis-Anguilla 1882–1983.'),
    LIS=('worldstatesmen_leewards_g18b3', 'WorldStatesmen, "Antigua and Barbuda" (Antigua_and_Barbuda.html), "Saint Kitts and Nevis" '
         '(Saint_Kitts_and_Nevis.html), "Anguilla" (Anguilla.html), read 2026-12-01 (S355)', 'https://www.worldstatesmen.org/Antigua_and_Barbuda.html',
         'Antigua English 1632, crown colony 1663, the Leeward Islands colony 25 January 1671 – 26 April 1816 and 23 November 1832 – 1 January '
         '1960, associated state 27 February 1967 – 31 October 1981, independence 1 November 1981; Saint Kitts English 28 January 1623, the '
         'French part 1627–1702, associated state 27 February 1967, Anguilla separated 19 December 1980, independence 19 September 1983; Simmonds '
         'to 4 July 1995; Anguilla: the police evicted 30 May 1967, independence proclaimed 12 July 1967, the Senior British Official 8 January '
         '1968 – 9 January 1969, the republic 6 February – 19 March 1969; ethnic groups and religions.'),
    COW=('enwiki_colonies_g18b3', 'English Wikipedia, "Martinique", "History of Martinique", "Guadeloupe", "Montserrat", "History of the '
         'British Virgin Islands", "History of the Cayman Islands", "History of the Turks and Caicos Islands", "Danish West Indies", "Saint '
         'Croix", "United States Virgin Islands", "Colony of Curaçao and Dependencies", "History of Curaçao", "Netherlands Antilles", "Aruba", '
         '"Sint Maarten", "Caribbean Netherlands", "History of Saint Martin", "Collectivity of Saint Martin", "Saint Barthélemy", "West Indies '
         'Federation", "West Indies Associated States" (built-in browser, through the API, S355)', 'https://en.wikipedia.org/wiki/West_Indies_Federation',
         'Martinique settled by d\'Esnambuc 1 September 1635, a department 1946; Guadeloupe settled 1635, taken by Britain 1794 and 1810, a '
         'department 1946; Montserrat settled 1632; Tortola taken by Burt by 13 July 1672; the Caymans English by the Treaty of Madrid (1670) '
         'and dependencies of Jamaica; the Turks and Caicos part of the Bahamas from 1766; Saint Thomas Danish from 25 May 1672, Saint Croix '
         'bought 1733, the islands sold to the United States (31 March 1917); the Knights of Malta ruled Saint Croix 1651–1664; Curaçao taken by '
         'the WIC 1634, the colony of Curaçao and Dependencies 1634–1828 and 1845–1954, the Netherlands Antilles 1954–2010, Aruba a country 1986, '
         'Curaçao and Sint Maarten 10 October 2010; the Treaty of Concordia (1648).'),
    TSW=('enwiki_tests_g18b3', 'English Wikipedia, "Republic of Anguilla", "Anguilla", "Joseph Chatoyer", "First Carib War", "Second Carib '
         'War", "Garifuna", "Fédon\'s rebellion", "Victor Hugues" (built-in browser, through the API, S355)', 'https://en.wikipedia.org/wiki/Republic_of_Anguilla',
         'Anguilla: the referendum of 11 July 1967 (1,813 to 5), the island council under Adams and Webster, Tony Lee from 8 January 1968 under the '
         'interim agreement, the referendum and republic of 6–7 February 1969, Operation Sheepskin (19 March 1969), separation from Saint Kitts on '
         '19 December 1980. Saint Vincent: the Black Caribs led "primarily" by Chatoyer in 1769–1773, the treaty of 1773 "that delineated '
         'boundaries", the Second Carib War (1795–1797), Chatoyer killed 14 March 1795, Duvallé to 1796, the deportation to Roatán (12 April '
         '1797). Fédon\'s rebellion 2 March 1795 – 19 June 1796, "encouraged by French Revolutionary leaders on Guadeloupe"; Hugues governor of '
         'Guadeloupe 1794–1798.'),
    HAN=('hansard_anguilla_g18b3', 'UK Parliament, Hansard: HC Deb 30 January 1968 vol 757 cc1074-5 ("St. Kitts, Nevis and Anguilla"); written answer, '
         '5 February 1969 ("St Kitts Nevis Anguilla"); HL Deb 19 March 1969 vol 300 cc902-13 ("Anguilla: landing of British forces"); HL Deb 23 July '
         '1971 vol 322 cc1314-27 ("Anguilla Bill") (web, S355 D2)', 'https://api.parliament.uk/historic-hansard/commons/1968/jan/30/st-kitts-nevis-and-anguilla',
         'The senior British civil servant was made available "to assist with the administration of Anguilla" (30 January 1968) and "to advise on the '
         'administration" for twelve months (19 March 1969); the Anguillan leader ended the interim settlement on 30 December 1968, Lee was withdrawn, '
         'and the Government stated that Anguilla "re-acquires the full independence and freedom of action which it had prior to our letter of 18th '
         'December, 1967" (5 February 1969).'),
    IX3=('independent_g18b3', 'Independent sources (web search extracts and documents, 2026-12-01): West India Committee, "The Treaty of Paris '
         'and the First Carib War" (2024); Fraser, "Chatoyer, Joseph", Dictionary of Caribbean and Afro-Latin American Biography (Oxford 2016); '
         'University of Warwick, "St Vincent in the late 18th century"; the Jamaica Observer, Jamaica Gleaner, Rio Times and Caribbean National '
         'Weekly (October–November 2026) on the Grenadian election; the Government of Saint Lucia and The Voice (April–August 2026) on the '
         'governor-general; the Government of Saint Vincent (January 2026) on Stanley John; Antigua.news and the AP (May 2026) on the Antiguan '
         'election; SKNIS (October 2026) on Liburd; the UN General Assembly debate (September 2026) and the Congressional Research Service fact '
         'sheet (30 October 2026) on Burton, Skerrit and Persad-Bissessar; Cliopatria v0.21 (S355)',
         'https://westindiacommittee.org/historyheritageculture/wp-content/uploads/2024/03/The-Treaty-of-Paris-and-the-First-Carib-War.pdf',
         'West India Committee: the Garinagu "were led by chiefs, each associated with a community or district"; the treaty of 1773 names chiefs '
         'from eleven districts (some 28 signatures under "Charaibs"); article 2 made them "acknowledge his Majesty to be the rightful sovereign"; '
         'Chatoyer "recognised as the chief of the Garinagu community at Grand Sable" and only later as paramount; Fraser: "paramount chief of '
         'the Caribs", first in the records in 1768 as chief of Grand Sable. The NDC won 14 of 15 seats on 5 November 2026 and Mitchell was '
         'sworn in for a second term; Errol Charles demitted office on 31 July 2026 and Finisterre became acting governor-general on 1 August; '
         'John sworn in on 6 January 2026; Browne sworn in for a fourth term on 1 May 2026.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))
SRC = {TT1: X2(W, TTW, TTS, IX3), TT2: X2(W, TTW, TTS, IX3), BB1: X2(W, BBW, BBS, IX3), BB2: X2(W, BBW, BBS, IX3),
       GD: X2(W, WWW, WWS, IX3), DM: X2(W, WWW, WWS, IX3), LC: X2(W, WWW, WWS, IX3), VC: X2(W, WWW, WWS, IX3),
       AG: X2(W, LIW, LIS, IX3), KN: X2(W, LIW, LIS, IX3)}

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('titles', source=WWW, id='title.chairman_of_the_interim_advisory_council', en='Chairman of the Interim Advisory Council',
           zh='临时咨询委员会主席', note_en='Head of the caretaker government appointed by the governor-general of Grenada after the invasion '
           '(December 1983 – December 1984)', note_zh='入侵后格林纳达总督任命之看守政府首脑（1983年12月—1984年12月）', gender='n')
# D7 a: codes for the non-sovereign territories, as GIB, FLK and PRI (the V12 scope item of the Stage 3 close)
for cc, en, zh, nen, nzh in [
        ('AIA', 'Anguilla', '安圭拉', 'British Overseas Territory (ISO 3166 AIA)', '英国海外领土（ISO 3166 AIA）'),
        ('VGB', 'British Virgin Islands', '英属维尔京群岛', 'British Overseas Territory (ISO 3166 VGB)', '英国海外领土（ISO 3166 VGB）'),
        ('CYM', 'Cayman Islands', '开曼群岛', 'British Overseas Territory (ISO 3166 CYM)', '英国海外领土（ISO 3166 CYM）'),
        ('TCA', 'Turks and Caicos Islands', '特克斯和凯科斯群岛', 'British Overseas Territory (ISO 3166 TCA)', '英国海外领土（ISO 3166 TCA）'),
        ('MSR', 'Montserrat', '蒙特塞拉特', 'British Overseas Territory (ISO 3166 MSR)', '英国海外领土（ISO 3166 MSR）'),
        ('VIR', 'United States Virgin Islands', '美属维尔京群岛', 'Unincorporated territory of the United States (ISO 3166 VIR)', '美国之非建制领土（ISO 3166 VIR）'),
        ('MTQ', 'Martinique', '马提尼克', 'Overseas department and region of France (ISO 3166 MTQ)', '法国海外省与大区（ISO 3166 MTQ）'),
        ('GLP', 'Guadeloupe', '瓜德罗普', 'Overseas department and region of France (ISO 3166 GLP)', '法国海外省与大区（ISO 3166 GLP）'),
        ('MAF', 'Saint Martin', '法属圣马丁', 'Overseas collectivity of France (ISO 3166 MAF)', '法国海外集体（ISO 3166 MAF）'),
        ('BLM', 'Saint Barthélemy', '圣巴泰勒米', 'Overseas collectivity of France (ISO 3166 BLM)', '法国海外集体（ISO 3166 BLM）'),
        ('ABW', 'Aruba', '阿鲁巴', 'Constituent country of the Kingdom of the Netherlands (ISO 3166 ABW)', '荷兰王国之构成国（ISO 3166 ABW）'),
        ('CUW', 'Curaçao', '库拉索', 'Constituent country of the Kingdom of the Netherlands (ISO 3166 CUW)', '荷兰王国之构成国（ISO 3166 CUW）'),
        ('SXM', 'Sint Maarten', '荷属圣马丁', 'Constituent country of the Kingdom of the Netherlands (ISO 3166 SXM)', '荷兰王国之构成国（ISO 3166 SXM）'),
        ('BES', 'Caribbean Netherlands', '荷兰加勒比区', 'Bonaire, Sint Eustatius and Saba, special municipalities of the Netherlands (ISO 3166 BES)',
         '博奈尔、圣尤斯特歇斯与萨巴，荷兰之特别市（ISO 3166 BES）')]:
    d.add_term('countries', source=COW, id=cc, en=en, zh=zh, parent='', is_current='true', note_en=nen, note_zh=nzh)
for tid, en, zh, nen, nzh, iso, req, src in [
        ('lang.trinidadian_creole', 'Trinidadian Creole', '特立尼达克里奥尔语', 'The English-based creole of Trinidad', '特立尼达之英语基础克里奥尔语', 'trf',
         'Trinidadian Creole', TTW),
        ('lang.bajan', 'Bajan', '巴詹语', 'The English-based creole of Barbados', '巴巴多斯之英语基础克里奥尔语', 'bjs', 'Bajan language', BBW),
        ('lang.grenadian_creole_english', 'Grenadian Creole English', '格林纳达克里奥尔英语', 'The English-based creole of Grenada', '格林纳达之英语基础克里奥尔语',
         'gcl', 'Grenadian Creole English', WWW),
        ('lang.antillean_creole', 'Antillean Creole', '安的列斯克里奥尔语', 'The French-based creole (Kwéyòl) of Dominica, Saint Lucia, Martinique and '
         'Guadeloupe', '多米尼克、圣卢西亚、马提尼克与瓜德罗普之法语基础克里奥尔语（Kwéyòl）', 'acf', 'Antillean Creole', WWW),
        ('lang.vincentian_creole', 'Vincentian Creole', '圣文森特克里奥尔语', 'The English-based creole of Saint Vincent', '圣文森特之英语基础克里奥尔语', 'svc',
         'Vincentian Creole', WWW),
        ('lang.antiguan_creole', 'Antiguan and Barbudan Creole', '安提瓜和巴布达克里奥尔语', 'The English-based creole of Antigua and Barbuda',
         '安提瓜和巴布达之英语基础克里奥尔语', 'aig', 'Antiguan and Barbudan Creole', LIW),
        ('lang.saint_kitts_creole', 'Saint Kitts Creole', '圣基茨克里奥尔语', 'The English-based creole of Saint Kitts and Nevis, a variety of Antiguan '
         'and Barbudan Creole', '圣基茨和尼维斯之英语基础克里奥尔语，安提瓜和巴布达克里奥尔语之变体', '', 'Saint Kitts Creole', LIW)]:
    d.add_term('languages', source=src, id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, level='language', iso639_3=iso)
    d.request_wikidata('languages', tid, req)
for tid, en, zh, nen, nzh, req, src in [
        ('eth.indo_trinidadian', 'Indo-Trinidadians and Tobagonians', '印度裔特立尼达和多巴哥人', 'Descendants of the indentured labourers brought from '
         'India (1845–1917) (census category "East Indian")', '1845—1917年自印度输入之契约劳工后裔（人口普查类别“东印度人”）', 'Indo–Trinidadians and Tobagonians', TTW),
        ('eth.afro_trinidadian', 'Afro-Trinidadians and Tobagonians', '非洲裔特立尼达和多巴哥人', 'Trinidadians and Tobagonians of African descent (census '
         'category "African")', '非洲后裔之特立尼达和多巴哥人（人口普查类别“非洲人”）', 'Afro–Trinidadians and Tobagonians', TTW),
        ('eth.afro_barbadian', 'Afro-Barbadians', '非洲裔巴巴多斯人', 'Barbadians of African descent', '非洲后裔之巴巴多斯人', 'Afro-Barbadians', BBW),
        ('eth.afro_grenadian', 'Afro-Grenadians', '非洲裔格林纳达人', 'Grenadians of African descent', '非洲后裔之格林纳达人', 'Afro-Grenadians', WWW),
        ('eth.afro_dominican_dominica', 'Afro-Dominicans (Dominica)', '非洲裔多米尼克人', 'People of Dominica of African descent', '非洲后裔之多米尼克人',
         'Afro-Dominicans (Dominica)', WWW),
        ('eth.afro_saint_lucian', 'Afro-Saint Lucians', '非洲裔圣卢西亚人', 'Saint Lucians of African descent', '非洲后裔之圣卢西亚人', 'Afro–Saint Lucians', WWW),
        ('eth.afro_vincentian', 'Afro-Vincentians', '非洲裔圣文森特人', 'Vincentians of African descent', '非洲后裔之圣文森特人', 'Afro-Vincentians', WWW),
        ('eth.afro_antiguan', 'Afro-Antiguans and Barbudans', '非洲裔安提瓜和巴布达人', 'Antiguans and Barbudans of African descent', '非洲后裔之安提瓜和巴布达人',
         'Afro–Antiguans and Barbudans', LIW),
        ('eth.afro_kittitian', 'Afro-Kittitians and Nevisians', '非洲裔圣基茨和尼维斯人', 'Kittitians and Nevisians of African descent', '非洲后裔之圣基茨和尼维斯人',
         'Afro–Kittitians and Nevisians', LIW)]:
    d.add_term('ethnic_groups', source=src, id=tid, en=en, zh=zh, parent='', note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)
for tid, req in [('place.st_georges', 'St. George\'s, Grenada'), ('place.st_johns', 'St. John\'s, Antigua and Barbuda')]:
    d.request_wikidata('places', tid, req)
d.add_term('places', source=TSW, id='place.the_valley', en='The Valley', zh='瓦利', parent='', note_en='Capital of Anguilla',
           note_zh='安圭拉首府', modern_en='The Valley', modern_zh='瓦利', country='AIA', lat='18.217', lon='-63.057', wikidata='Q30994')
# the S354 place left without coordinates by fetch_wikidata (V43): the nearby village of Maroon Town (enwiki "Maroon Town, Jamaica")
d.set_term('places', 'place.cudjoes_town', source=W, reason='coordinates by hand (V43): the site of Cudjoe\'s Town near Maroon Town, Saint James',
           lat='18.33', lon='-77.818')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (D3 a, D4 a)
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)
PH = {}
ELEC = ('each boundary a general election that began or ended a party\'s tenure of about a decade (D4 a)',
        '各以开始或结束某党约十年执政之大选为界（D4 a）')

# --- Trinidad and Tobago, the realm (1962–1976)
d.set_polity(TT1, source=SRC[TT1], enwiki='', wikidata='')
SP(TT1, 1, 1962, 1976, XA, XA, CT,
   'Independent on 31 August 1962 as a Commonwealth realm under Prime Minister Eric Williams, whose People\'s National Movement had governed the '
   'colony since 1956, after Trinidad declined to stay in a truncated West Indies Federation; the British colony is an administration (A0864). The '
   'stored start is independence (no earlier start is claimed). A member of the union of the Commonwealth realms. One phase: the PNM governed '
   'throughout. Ends when the constitution of 1976 made the country a republic within the Commonwealth (1 August 1976), the last governor-general '
   'Ellis Clarke becoming its first president; the state lives on as the republic (P01263), so no later end is recorded. No enwiki article of its '
   'own: "Trinidad and Tobago" is the republic\'s (D6 a).',
   '1962年8月31日以英联邦王国身份独立，总理埃里克·威廉斯，其人民民族运动自1956年起治理殖民地；此前特立尼达拒绝留在残余之西印度联邦；英国殖民地为行政区（A0864）。所存起始即独立'
   '（未有更早之起始）。为英联邦王国联合之成员。一个阶段：人民民族运动始终执政。止于1976年宪法使国家成为英联邦内之共和国（1976年8月1日），末任总督埃利斯·克拉克成为首任总统；国家以共和国'
   '延续（P01263），故不另记其后之终止。英文维基无专条：“Trinidad and Tobago”属共和国（D6 a）。')
PH[TT1] = d.rephase(TT1, [
    P(1962, 1976, 'Williams\'s realm', '威廉斯之王国',
      'From independence (1962): the PNM governments of Eric Williams, the Black Power Revolution and the army mutiny (1970), the oil boom after 1973, '
      'until the republican constitution (1 August 1976).', '自独立（1962年）起：埃里克·威廉斯之人民民族运动政府，黑人权力革命与军队哗变（1970年），1973年后之石油繁荣，至共和宪法（1976年8月1日）止。')],
    source=SRC[TT1], reason='S355: one phase (D4 a)')

# --- the Republic of Trinidad and Tobago (since 1976)
d.set_polity(TT2, source=SRC[TT2], enwiki='Trinidad and Tobago', wikidata='Q754')
SP(TT2, 1, 1976, '', XA, '', CT,
   'A parliamentary republic within the Commonwealth from 1 August 1976, succeeding the realm (P01186): a president elected by Parliament and a '
   'prime minister responsible to the House of Representatives. The stored start is the republic (no earlier start is claimed). Phases follow the '
   'governing party, ' + ELEC[0] + ': the PNM\'s last decade of unbroken rule, the alternating governments after 1986 (with the Jamaat al Muslimeen '
   'coup attempt of 1990), Rowley\'s two terms and Persad-Bissessar\'s second government since 2025. President Christine Kangaloo since 2023; '
   'Kamla Persad-Bissessar prime minister since 1 May 2025, in office in October 2026. The state continues, so no end is recorded.',
   '1976年8月1日起为英联邦内之议会共和国，承接王国（P01186）：议会选举之总统与对众议院负责之总理。所存起始即共和国（未有更早之起始）。阶段依执政党划分，' + ELEC[1] + '：人民民族运动连续'
   '执政之最后十年，1986年后之轮替政府（含1990年穆斯林协会政变未遂），罗利之两届任期，及2025年以来珀萨德-比塞萨尔之第二届政府。总统克里斯汀·坎加卢2023年起在任；卡姆拉·珀萨德-比塞萨尔'
   '2025年5月1日起任总理，2026年10月在任。国家延续，故未记终止。')
PH[TT2] = d.rephase(TT2, [
    P(1976, 1986, 'The PNM\'s last decade', '人民民族运动之最后十年',
      'From the republic (1976): Williams\'s last years, the oil boom and the state enterprises, Chambers\'s government and the oil slump, until the '
      'NAR won the election of 15 December 1986.', '自共和国（1976年）起：威廉斯之晚年，石油繁荣与国有企业，钱伯斯政府与油价下跌，至全国重建联盟赢得1986年12月15日大选止。'),
    P(1986, 2015, 'Alternating governments', '轮替之政府',
      'From the election of 1986: Robinson\'s NAR and the structural adjustment, the Jamaat al Muslimeen coup attempt (1990), Manning, Panday\'s '
      'first Indo-Trinidadian government (1995), Manning\'s return and the gas-led growth, Persad-Bissessar\'s People\'s Partnership, until the PNM '
      'won the election of 7 September 2015.', '自1986年大选起：罗宾逊之全国重建联盟与结构调整，穆斯林协会政变未遂（1990年），曼宁，潘迪首个印度裔政府（1995年），曼宁复出与天然气带动之增长，'
      '珀萨德-比塞萨尔之人民伙伴关系，至人民民族运动赢得2015年9月7日大选止。'),
    P(2015, 2025, 'Rowley\'s governments', '罗利之政府',
      'From the election of 2015: Rowley\'s two terms, the closure of the Petrotrin refinery (2018), the pandemic, and Young\'s six weeks, until '
      'the UNC won the election of 28 April 2025.', '自2015年大选起：罗利之两届任期，关闭佩特罗特林炼油厂（2018年），疫情，及扬之六周，至联合民族大会党赢得2025年4月28日大选止。'),
    P(2025, '', 'Persad-Bissessar\'s second government', '珀萨德-比塞萨尔第二届政府',
      'From the election of 2025: the UNC government, its alignment with the United States against Venezuela, and the state of emergency of '
      'March–September 2026.', '自2025年大选起：联合民族大会党政府，其与美国一致对抗委内瑞拉，及2026年3—9月之紧急状态。',
      short=('a government in office since April 2025', '2025年4月以来在任之政府'))],
    source=SRC[TT2], reason='S355: four phases at the elections (D4 a)')

# --- Barbados, the realm (1966–2021)
d.set_polity(BB1, source=SRC[BB1], enwiki='', wikidata='')
SP(BB1, 1, 1966, 2021, XA, XA, CT,
   'Independent on 30 November 1966 as a Commonwealth realm under Prime Minister Errol Barrow, after self-rule (1954) and the end of the West '
   'Indies Federation; the English and British colony is an administration (A0865). The stored start is independence (no earlier start is '
   'claimed). A member of the union of the Commonwealth realms. Phases follow the governing party, ' + ELEC[0] + ': Barrow\'s DLP; the BLP of '
   'Adams and St John; the DLP of Barrow and Sandiford; Arthur\'s BLP; the DLP of Thompson and Stuart; Mottley\'s BLP. Ends when Barbados became '
   'a parliamentary republic (30 November 2021), the last governor-general Sandra Mason becoming its first president; the state lives on as the '
   'republic (P01358), so no later end is recorded. No enwiki article of its own: "Barbados" is the republic\'s (D6 a).',
   '1966年11月30日以英联邦王国身份独立，总理埃罗尔·巴罗；此前已自治（1954年），西印度联邦解体；英国殖民地为行政区（A0865）。所存起始即独立（未有更早之起始）。为英联邦王国联合之成员。'
   '阶段依执政党划分，' + ELEC[1] + '：巴罗之民主工党；亚当斯与圣约翰之巴巴多斯工党；巴罗与桑迪福德之民主工党；阿瑟之巴巴多斯工党；汤普森与斯图尔特之民主工党；莫特利之巴巴多斯工党。'
   '止于巴巴多斯成为议会共和国（2021年11月30日），末任总督桑德拉·梅森成为首任总统；国家以共和国延续（P01358），故不另记其后之终止。英文维基无专条：“Barbados”属共和国（D6 a）。')
PH[BB1] = d.rephase(BB1, [
    P(1966, 1976, 'Barrow\'s DLP governments', '巴罗之民主工党政府',
      'From independence (1966): Barrow\'s free secondary education, the tourism growth and the National Insurance scheme, until the BLP won the '
      'election of 2 September 1976.', '自独立（1966年）起：巴罗之免费中等教育，旅游业增长与国民保险，至巴巴多斯工党赢得1976年9月2日大选止。'),
    P(1976, 1986, 'The BLP of Adams and St John', '亚当斯与圣约翰之巴巴多斯工党',
      'From the election of 1976: Tom Adams\'s governments, the support for the Grenada invasion (1983), St John after Adams\'s death (1985), '
      'until the DLP won the election of 28 May 1986.', '自1976年大选起：汤姆·亚当斯之政府，支持入侵格林纳达（1983年），亚当斯去世后之圣约翰（1985年），至民主工党赢得1986年5月28日大选止。'),
    P(1986, 1994, 'The DLP of Barrow and Sandiford', '巴罗与桑迪福德之民主工党',
      'From the election of 1986: Barrow\'s death (1987), Sandiford\'s governments and the fiscal crisis and IMF programme of 1991, until the BLP '
      'won the early election of 6 September 1994.', '自1986年大选起：巴罗去世（1987年），桑迪福德之政府与1991年财政危机及国际货币基金组织计划，至巴巴多斯工党赢得1994年9月6日提前大选止。',
      short=('the DLP\'s eight years between two decade-long BLP tenures', '两段约十年之巴巴多斯工党执政之间民主工党之八年')),
    P(1994, 2008, 'Arthur\'s BLP', '阿瑟之巴巴多斯工党',
      'From the election of 1994: Owen Arthur\'s three terms, the growth of offshore finance and tourism, the constitutional review and the '
      'republic bills, until the DLP won the election of 15 January 2008.', '自1994年大选起：欧文·阿瑟之三届任期，离岸金融与旅游业增长，宪法审议与共和法案，至民主工党赢得2008年1月15日大选止。'),
    P(2008, 2018, 'The DLP of Thompson and Stuart', '汤普森与斯图尔特之民主工党',
      'From the election of 2008: the financial crisis, Thompson\'s death (2010), Stuart\'s governments and the debt and credit downgrades, until '
      'the BLP won every seat on 24 May 2018.', '自2008年大选起：金融危机，汤普森去世（2010年），斯图尔特之政府与债务及评级下调，至巴巴多斯工党于2018年5月24日囊括全部议席止。'),
    P(2018, 2021, 'Mottley\'s first government', '莫特利首届政府',
      'From the election of 2018: Mia Mottley\'s debt restructuring and recovery plan, the pandemic, the Bridgetown Initiative, until the republic '
      '(30 November 2021).', '自2018年大选起：米娅·莫特利之债务重组与复兴计划，疫情，布里奇敦倡议，至共和国（2021年11月30日）止。',
      short=('the realm\'s last three years', '王国最后三年'))],
    source=SRC[BB1], reason='S355: six phases at the elections (D4 a)')

# --- Barbados, the republic (since 2021)
d.set_polity(BB2, source=SRC[BB2], enwiki='Barbados', wikidata='Q244')
SP(BB2, 1, 2021, '', XA, '', CT,
   'A parliamentary republic within the Commonwealth from 30 November 2021, succeeding the realm (P01209): a president elected by the two houses '
   'and a prime minister responsible to the House of Assembly. The stored start is the republic (no earlier start is claimed). One phase: '
   'Mottley\'s BLP won every seat in 2022 and again on 11 February 2026. President Jeffrey Bostic since 30 November 2025. The state continues, so '
   'no end is recorded.',
   '2021年11月30日起为英联邦内之议会共和国，承接王国（P01209）：两院选举之总统与对众议院负责之总理。所存起始即共和国（未有更早之起始）。一个阶段：莫特利之巴巴多斯工党于2022年及2026年'
   '2月11日两度囊括全部议席。总统杰弗里·博斯蒂克2025年11月30日起在任。国家延续，故未记终止。')
PH[BB2] = d.rephase(BB2, [
    P(2021, '', 'Mottley\'s republic', '莫特利之共和国',
      'From the republic (2021): Mason and Bostic as presidents, Mottley\'s re-elections (2022, 2026) and her climate-finance diplomacy.',
      '自共和国（2021年）起：梅森与博斯蒂克任总统，莫特利连任（2022年、2026年）及其气候融资外交。',
      short=('the republic since 2021', '2021年以来之共和国'))],
    source=SRC[BB2], reason='S355: one phase')

# --- Grenada (D3 a, D4 a)
d.set_polity(GD, source=SRC[GD], enwiki='Grenada', wikidata='Q769')
SP(GD, 1, 1974, '', XA, '', CT,
   'Independent on 7 February 1974 as a Commonwealth realm under Prime Minister Eric Gairy, after seven years as an associated state (3 March '
   '1967; the United Kingdom kept defence and external affairs, X1553; an administration, A0879); the French and British colonies are '
   'administrations (A0866, A0867). The stored start is independence (no earlier start is claimed). A member of the union of the Commonwealth '
   'realms throughout: the New JEWEL Movement\'s People\'s Revolutionary Government (13 March 1979) suspended the constitution and ruled by '
   'People\'s Laws as a Marxist–Leninist one-party state but kept the Queen and the governor-general (D3 a: gov.party). The party\'s split ended '
   'it: Coard\'s faction deposed Bishop (14 October 1983), the army under Hudson Austin killed him and formed a Revolutionary Military Council (19 '
   'October), and the United States and Caribbean forces invaded (25 October 1983); the RMC\'s eleven days and Coard\'s five are not entered as '
   'rows (under a month). Governor-General Paul Scoon then governed through an Interim Advisory Council (provisional) until the election of 3 '
   'December 1984 restored the realm. Later phases follow the governing party, ' + ELEC[0] + '. Governor-General Cécile La Grenade since 2013; '
   'Dickon Mitchell prime minister since 2022, re-elected on 5 November 2026. The state continues, so no end is recorded.',
   '1974年2月7日以英联邦王国身份独立，总理埃里克·盖里；此前为联系邦七年（1967年3月3日起；英国保留国防与外交，X1553；行政区，A0879）；法属与英属殖民地为行政区（A0866、A0867）。所存起始'
   '即独立（未有更早之起始）。始终为英联邦王国联合之成员：新宝石运动之人民革命政府（1979年3月13日）中止宪法，以《人民法》作为马列主义一党制国家统治，然保留女王与总督（D3 a：gov.party）。'
   '党之分裂终结之：科尔德派罢黜毕晓普（1983年10月14日），军队在哈德逊·奥斯汀率领下将其杀害并组成革命军事委员会（10月19日），美国与加勒比部队入侵（1983年10月25日）；革命军事委员会之十一日'
   '与科尔德之五日不作为统治者行录入（不足一个月）。其后总督保罗·斯昆经临时咨询委员会治理（临时政府），至1984年12月3日大选恢复王国。此后阶段依执政党划分，' + ELEC[1] + '。总督塞西尔·拉格雷纳德'
   '2013年起在任；迪肯·米切尔2022年起任总理，2026年11月5日连任。国家延续，故未记终止。')
PH[GD] = d.rephase(GD, [
    P(1974, 1979, 'Gairy\'s realm', '盖里之王国',
      'From independence (1974): Eric Gairy\'s GULP government, the Mongoose Gang and the disputed election of 1976, until the New JEWEL Movement '
      'seized power (13 March 1979).', '自独立（1974年）起：埃里克·盖里之格林纳达联合工党政府，“猫鼬帮”与有争议之1976年大选，至新宝石运动夺权（1979年3月13日）止。',
      short=('Gairy\'s five years before the revolution', '革命前盖里之五年')),
    P(1979, 1983, 'The People\'s Revolutionary Government', '人民革命政府',
      'From the revolution of 13 March 1979: Maurice Bishop\'s PRG, the People\'s Laws, the Cuban-built airport at Point Salines and the literacy '
      'campaign, the party\'s split, Bishop\'s killing and the Revolutionary Military Council, until the invasion of 25 October 1983 (D3 a).',
      '自1979年3月13日革命起：莫里斯·毕晓普之人民革命政府，《人民法》，古巴援建之萨林斯角机场与扫盲运动，党之分裂，毕晓普遇害与革命军事委员会，至1983年10月25日入侵止（D3 a）。',
      short=('the revolutionary government', '革命政府')),
    P(1983, 1984, 'The interim administration', '临时政府',
      'From the invasion (25 October 1983): the occupation forces, Governor-General Scoon\'s rule and Brathwaite\'s Interim Advisory Council, until '
      'the election of 3 December 1984 (D3 a).', '自入侵（1983年10月25日）起：占领部队，总督斯昆之统治与布雷思韦特之临时咨询委员会，至1984年12月3日大选止（D3 a）。',
      short=('the caretaker year after the invasion', '入侵后之看守一年')),
    P(1984, 1995, 'Blaize and Brathwaite', '布莱兹与布雷思韦特',
      'From the election of 1984: Blaize\'s New National Party, its split and his death (1989), Jones, Brathwaite\'s NDC (1990) and Brizan, until '
      'the NNP won the election of 20 June 1995.', '自1984年大选起：布莱兹之新民族党，其分裂与布莱兹去世（1989年），琼斯，布雷思韦特之全国民主大会党（1990年）与布里赞，至新民族党赢得1995年6月20日大选止。'),
    P(1995, 2008, 'Keith Mitchell\'s first governments', '基思·米切尔首段执政',
      'From the election of 1995: Keith Mitchell\'s three terms, the sweep of 1999, Hurricane Ivan (2004), until the NDC won the election of 8 July '
      '2008.', '自1995年大选起：基思·米切尔之三届任期，1999年囊括全部议席，伊万飓风（2004年），至全国民主大会党赢得2008年7月8日大选止。'),
    P(2008, '', 'The governments since 2008', '2008年以来之诸政府',
      'From the election of 2008: Thomas\'s NDC government, Keith Mitchell\'s return (2013–2022), Dickon Mitchell\'s NDC (2022), Hurricane Beryl '
      'on Carriacou (2024) and the NDC\'s re-election (5 November 2026).', '自2008年大选起：托马斯之全国民主大会党政府，基思·米切尔复出（2013—2022年），迪肯·米切尔之全国民主大会党（2022年），'
      '贝丽尔飓风袭击卡里亚库（2024年）及全国民主大会党连任（2026年11月5日）。')],
    source=SRC[GD], reason='S355: six phases (D3 a, D4 a)')

# --- the Commonwealth of Dominica (D4 a)
d.set_polity(DM, source=SRC[DM], enwiki='Dominica', wikidata='Q784')
SP(DM, 1, 1978, '', XA, '', CT,
   'Independent on 3 November 1978 as a parliamentary republic within the Commonwealth, the first of the associated states to become a republic, '
   'after eleven years as an associated state (1 March 1967; X1553; an administration, A0878); the British colony is an administration (A0868). '
   'The stored start is independence (no earlier start is claimed: the Kalinago, with the Carib treaty of 1660 and the Carib Reserve of 1903, '
   'are recorded with the island peoples, X1550). A president elected by Parliament and a prime minister responsible to the House of Assembly. '
   'Phases follow the governing party, ' + ELEC[0] + ': the crisis of 1979 (Hurricane David, the general strike, President Degazon\'s flight and '
   'Seraphin\'s interim government), Eugenia Charles\'s fifteen years, Edison James\'s government, and the Labour governments since 2000. '
   'President Sylvanie Burton since 2023; Roosevelt Skerrit prime minister since 2004. The state continues, so no end is recorded.',
   '1978年11月3日以英联邦内之议会共和国独立，为首个成为共和国之联系邦；此前为联系邦十一年（1967年3月1日起；X1553；行政区，A0878）；英国殖民地为行政区（A0868）。所存起始即独立（未有更早'
   '之起始：卡利纳戈人及1660年加勒比条约与1903年加勒比保留地与岛屿诸民族一并记录，X1550）。议会选举之总统与对众议院负责之总理。阶段依执政党划分，' + ELEC[1] + '：1979年危机（戴维飓风，'
   '总罢工，德加宗总统出走与塞拉芬临时政府），尤金妮亚·查尔斯之十五年，埃迪森·詹姆斯政府，及2000年以来之工党政府。总统西尔瓦妮·伯顿2023年起在任；罗斯福·斯凯里特2004年起任总理。国家延续，'
   '故未记终止。')
PH[DM] = d.rephase(DM, [
    P(1978, 1980, 'John and the interim government', '约翰与临时政府',
      'From independence (1978): Patrick John\'s Labour government, Hurricane David (August 1979), the general strike and John\'s fall (June 1979), '
      'Seraphin\'s interim government, until the DFP won the election of 21 July 1980.', '自独立（1978年）起：帕特里克·约翰之工党政府，戴维飓风（1979年8月），总罢工与约翰下台（1979年6月），'
      '塞拉芬临时政府，至自由党赢得1980年7月21日大选止。', short=('the crisis years after independence', '独立后之危机年代')),
    P(1980, 1995, 'Eugenia Charles\'s governments', '尤金妮亚·查尔斯之政府',
      'From the election of 1980: the first woman prime minister of the Caribbean, the coup plots of 1981 (Operation Red Dog), the support for the '
      'Grenada invasion, until the UWP won the election of 12 June 1995.', '自1980年大选起：加勒比首位女总理，1981年政变阴谋（“红狗行动”），支持入侵格林纳达，至联合工人党赢得1995年6月12日大选止。'),
    P(1995, 2000, 'Edison James\'s government', '埃迪森·詹姆斯政府',
      'From the election of 1995: the UWP government and the economic citizenship programme, until Labour won the election of 31 January 2000.',
      '自1995年大选起：联合工人党政府与经济公民计划，至工党赢得2000年1月31日大选止。', short=('one UWP term between two long tenures', '两段长期执政之间联合工人党之一届')),
    P(2000, '', 'The Labour governments since 2000', '2000年以来之工党政府',
      'From the election of 2000: Rosie Douglas and Pierre Charles, Skerrit\'s governments since 2004, Hurricane Maria (2017) and the plan for a '
      'climate-resilient nation.', '自2000年大选起：罗西·道格拉斯与皮埃尔·查尔斯，2004年以来斯凯里特之政府，玛丽亚飓风（2017年）与气候韧性国家计划。')],
    source=SRC[DM], reason='S355: four phases at the elections (D4 a)')

# --- Saint Lucia (D4 a)
d.set_polity(LC, source=SRC[LC], enwiki='Saint Lucia', wikidata='Q760')
SP(LC, 1, 1979, '', XA, '', CT,
   'Independent on 22 February 1979 as a Commonwealth realm under Prime Minister John Compton, after twelve years as an associated state (1 March '
   '1967; X1553; an administration, A0880); the French and British colonies are administrations (A0869, A0870). The stored start is '
   'independence (no earlier start is claimed: the Brigands\' War of 1795–1797 is recorded with the French revolutionary regimes, X1567). A '
   'member of the union of the Commonwealth realms. Phases follow the governing party, ' + ELEC[0] + ': the SLP\'s split government of 1979–1982, '
   'Compton\'s fifteen years, Anthony\'s SLP and the alternating governments since 2006. Felix Finisterre acting governor-general since 1 August '
   '2026; Philip J. Pierre prime minister since 2021, re-elected on 1 December 2025. The state continues, so no end is recorded.',
   '1979年2月22日以英联邦王国身份独立，总理约翰·康普顿；此前为联系邦十二年（1967年3月1日起；X1553；行政区，A0880）；法属与英属殖民地为行政区（A0869、A0870）。所存起始即独立（未有更早'
   '之起始：1795—1797年“匪徒战争”与法国革命政权一并记录，X1567）。为英联邦王国联合之成员。阶段依执政党划分，' + ELEC[1] + '：1979—1982年分裂之工党政府，康普顿之十五年，安东尼之工党与2006年'
   '以来之轮替政府。费利克斯·菲尼斯特雷2026年8月1日起任代理总督；菲利普·J·皮埃尔2021年起任总理，2025年12月1日连任。国家延续，故未记终止。')
PH[LC] = d.rephase(LC, [
    P(1979, 1982, 'Independence and the SLP split', '独立与工党分裂',
      'From independence (1979): Compton\'s months, the SLP victory of July 1979, the feud of Louisy and Odlum, Cenac and Pilgrim\'s interim '
      'government, until the UWP won the election of 3 May 1982.', '自独立（1979年）起：康普顿之数月，工党1979年7月获胜，路易西与奥德鲁姆之争，塞纳克与皮尔格林临时政府，至联合工人党赢得1982年5月3日大选止。',
      short=('the troubled first years', '多事之最初数年')),
    P(1982, 1997, 'Compton\'s governments', '康普顿之政府',
      'From the election of 1982: John Compton\'s UWP governments, the banana economy under the EU preference, Vaughan Lewis (1996), until the SLP '
      'won the election of 23 May 1997.', '自1982年大选起：约翰·康普顿之联合工人党政府，欧盟优惠下之香蕉经济，沃恩·刘易斯（1996年），至工党赢得1997年5月23日大选止。'),
    P(1997, 2006, 'Anthony\'s first governments', '安东尼首段执政',
      'From the election of 1997: Kenny Anthony\'s SLP governments, the end of the banana preference and the turn to tourism, Derek Walcott\'s Nobel '
      'Prize legacy, until the UWP won the election of 11 December 2006.', '自1997年大选起：肯尼·安东尼之工党政府，香蕉优惠终结与转向旅游业，至联合工人党赢得2006年12月11日大选止。',
      short=('Anthony\'s nine and a half years', '安东尼之九年半')),
    P(2006, '', 'The governments since 2006', '2006年以来之诸政府',
      'From the election of 2006: Compton\'s return and death, King, Anthony, Chastanet and Pierre, the citizenship-by-investment programme and the '
      'SLP\'s re-election (2025).', '自2006年大选起：康普顿复出与去世，金，安东尼，查斯坦内特与皮埃尔，投资入籍计划及工党连任（2025年）。')],
    source=SRC[LC], reason='S355: four phases at the elections (D4 a)')

# --- Saint Vincent and the Grenadines (D4 a)
d.set_polity(VC, source=SRC[VC], enwiki='Saint Vincent and the Grenadines', wikidata='Q757')
SP(VC, 1, 1979, '', XA, '', CT,
   'Independent on 27 October 1979 as a Commonwealth realm under Prime Minister Milton Cato, after ten years as an associated state (27 October '
   '1969; X1553; an administration, A0881); the British colony is an administration (A0871). The stored start is independence (no earlier start '
   'is claimed: the Black Caribs of 1700–1796 are recorded non_polity, X1566, D1 a). A member of the union of the Commonwealth realms; the '
   'republican constitution was rejected in the referendum of 25 November 2009. Phases follow the governing party, ' + ELEC[0] + ': Cato\'s SVLP, '
   'James Mitchell\'s NDP, Ralph Gonsalves\'s ULP for nearly a quarter-century, and Godwin Friday\'s NDP since the election of 27 November 2025. '
   'Governor-General Stanley John since 6 January 2026. The state continues, so no end is recorded.',
   '1979年10月27日以英联邦王国身份独立，总理米尔顿·卡托；此前为联系邦十年（1969年10月27日起；X1553；行政区，A0881）；英国殖民地为行政区（A0871）。所存起始即独立（未有更早之起始：'
   '1700—1796年之黑加勒比人录为非政体，X1566，D1 a）。为英联邦王国联合之成员；共和宪法于2009年11月25日公投被否决。阶段依执政党划分，' + ELEC[1] + '：卡托之圣文森特工党，詹姆斯·米切尔之'
   '新民主党，拉尔夫·冈萨尔维斯之团结工党近四分之一世纪，及2025年11月27日大选以来戈德温·弗赖迪之新民主党。总督斯坦利·约翰2026年1月6日起在任。国家延续，故未记终止。')
PH[VC] = d.rephase(VC, [
    P(1979, 1984, 'Cato\'s government', '卡托政府',
      'From independence (1979): the Union Island revolt (December 1979), Cato\'s Labour government, until the NDP won the election of 25 July 1984.',
      '自独立（1979年）起：联合岛起事（1979年12月），卡托之工党政府，至新民主党赢得1984年7月25日大选止。', short=('Cato\'s five years', '卡托之五年')),
    P(1984, 2001, 'James Mitchell\'s governments', '詹姆斯·米切尔之政府',
      'From the election of 1984: Mitchell\'s four terms and Eustace, the banana economy and the offshore sector, until the ULP won the election of '
      '28 March 2001.', '自1984年大选起：米切尔之四届任期与尤斯塔斯，香蕉经济与离岸业，至团结工党赢得2001年3月28日大选止。'),
    P(2001, 2025, 'Gonsalves\'s governments', '冈萨尔维斯之政府',
      'From the election of 2001: Ralph Gonsalves\'s five terms, the defeated referendum of 2009, the Argyle airport (2017), the eruption of La '
      'Soufrière (2021) and Hurricane Beryl (2024), until the NDP won the election of 27 November 2025.', '自2001年大选起：拉尔夫·冈萨尔维斯之五届任期，2009年公投失败，阿盖尔机场（2017年），'
      '苏弗里耶尔火山喷发（2021年）与贝丽尔飓风（2024年），至新民主党赢得2025年11月27日大选止。'),
    P(2025, '', 'Friday\'s government', '弗赖迪政府',
      'From the election of 2025: Godwin Friday\'s NDP government and the new governor-general (2026).', '自2025年大选起：戈德温·弗赖迪之新民主党政府与新任总督（2026年）。',
      short=('a government in office since November 2025', '2025年11月以来在任之政府'))],
    source=SRC[VC], reason='S355: four phases at the elections (D4 a)')

# --- Antigua and Barbuda (D4 a)
d.set_polity(AG, source=SRC[AG], enwiki='Antigua and Barbuda', wikidata='Q781')
SP(AG, 1, 1981, '', XA, '', CT,
   'Independent on 1 November 1981 as a Commonwealth realm under Prime Minister Vere Bird, after fourteen years as an associated state (27 '
   'February 1967; X1553; an administration, A0877) and over Barbuda\'s attempt to secede (1980); the English and British colony is an '
   'administration (A0872). The stored start is independence (no earlier start is claimed). A member of the union of the Commonwealth realms; the '
   'ministers\' oath dropped the monarch in May 2026. Phases follow the governing party, ' + ELEC[0] + ': the Birds\' ABLP, Spencer\'s UPP and '
   'Browne\'s ABLP, re-elected for a fourth term on 30 April 2026. Governor-General Rodney Williams since 2014. The state continues, so no end is '
   'recorded.',
   '1981年11月1日以英联邦王国身份独立，总理维尔·伯德；此前为联系邦十四年（1967年2月27日起；X1553；行政区，A0877），并经巴布达分离未遂（1980年）；英属殖民地为行政区（A0872）。所存起始即独立'
   '（未有更早之起始）。为英联邦王国联合之成员；部长誓词于2026年5月删去君主。阶段依执政党划分，' + ELEC[1] + '：伯德父子之工党，斯宾塞之联合进步党，及布朗之工党，2026年4月30日获第四届连任。'
   '总督罗德尼·威廉斯2014年起在任。国家延续，故未记终止。')
PH[AG] = d.rephase(AG, [
    P(1981, 2004, 'The Birds\' governments', '伯德父子之政府',
      'From independence (1981): Vere Bird\'s and Lester Bird\'s ABLP governments, the arms and corruption scandals, the offshore and casino economy, '
      'until the UPP won the election of 23 March 2004.', '自独立（1981年）起：维尔·伯德与莱斯特·伯德之工党政府，军火与腐败丑闻，离岸与赌场经济，至联合进步党赢得2004年3月23日大选止。'),
    P(2004, 2014, 'Spencer\'s governments', '斯宾塞之政府',
      'From the election of 2004: Baldwin Spencer\'s UPP, the Stanford collapse (2009), until the ABLP won the election of 12 June 2014.',
      '自2004年大选起：鲍德温·斯宾塞之联合进步党，斯坦福崩溃（2009年），至工党赢得2014年6月12日大选止。'),
    P(2014, '', 'Browne\'s governments', '布朗之政府',
      'From the election of 2014: Gaston Browne\'s four terms, Hurricane Irma on Barbuda (2017), the land dispute with Barbuda and the dropping of '
      'the oath to the monarch (2026).', '自2014年大选起：加斯顿·布朗之四届任期，艾尔玛飓风袭击巴布达（2017年），与巴布达之土地争端及废除效忠君主之誓（2026年）。')],
    source=SRC[AG], reason='S355: three phases at the elections (D4 a)')

# --- the Federation of Saint Christopher and Nevis (D4 a)
d.set_polity(KN, source=SRC[KN], enwiki='Saint Kitts and Nevis', wikidata='Q763')
SP(KN, 1, 1983, '', XA, '', CT,
   'Independent on 19 September 1983 as a federal Commonwealth realm under Prime Minister Kennedy Simmonds, after sixteen years as the associated '
   'state of Saint Christopher-Nevis-Anguilla (27 February 1967; X1553; an administration, A0882), from which Anguilla broke away (the Republic of '
   'Anguilla, 1967–1969, P02430, D2 b; separated 19 December 1980); the English and British colony is an administration (A0873). The stored start '
   'is independence (no earlier start is claimed). A member of the union of the Commonwealth realms; Nevis\'s secession referendum of 10 August '
   '1998 fell short of two thirds. Phases follow the governing party, ' + ELEC[0] + ': Simmonds\'s PAM–NRP coalition, Denzil Douglas\'s Labour '
   'government and the governments since 2015. Governor-General Marcella Liburd since 2023; Terrance Drew prime minister since 2022. The state '
   'continues, so no end is recorded.',
   '1983年9月19日以联邦制英联邦王国独立，总理肯尼迪·西蒙兹；此前为圣克里斯托弗—尼维斯—安圭拉联系邦十六年（1967年2月27日起；X1553；行政区，A0882），安圭拉自其中分离（1967—1969年之安圭拉共和国'
   '，P02430，D2 b；1980年12月19日分离）；英属殖民地为行政区（A0873）。所存起始即独立（未有更早之起始）。为英联邦王国联合之成员；尼维斯1998年8月10日分离公投未达三分之二。阶段依执政党'
   '划分，' + ELEC[1] + '：西蒙兹之人民行动运动—尼维斯改革党联合政府，丹齐尔·道格拉斯之工党政府，及2015年以来之诸政府。总督马塞拉·利伯德2023年起在任；特伦斯·德鲁2022年起任总理。国家延续，'
   '故未记终止。')
PH[KN] = d.rephase(KN, [
    P(1983, 1995, 'Simmonds\'s governments', '西蒙兹之政府',
      'From independence (1983): Kennedy Simmonds\'s coalition governments and the last years of the sugar industry, until Labour won the election of '
      '3 July 1995.', '自独立（1983年）起：肯尼迪·西蒙兹之联合政府与制糖业之最后岁月，至工党赢得1995年7月3日大选止。'),
    P(1995, 2015, 'Douglas\'s governments', '道格拉斯之政府',
      'From the election of 1995: Denzil Douglas\'s four terms, the Nevis referendum (1998), the end of the state sugar industry (2005) and the '
      'citizenship-by-investment boom, until Team Unity won the election of 16 February 2015.', '自1995年大选起：丹齐尔·道格拉斯之四届任期，尼维斯公投（1998年），国营制糖业终结（2005年）与投资入籍'
      '热潮，至团结队赢得2015年2月16日大选止。'),
    P(2015, '', 'The governments since 2015', '2015年以来之诸政府',
      'From the election of 2015: Timothy Harris\'s Team Unity and Terrance Drew\'s Labour government (2022).', '自2015年大选起：蒂莫西·哈里斯之团结队与特伦斯·德鲁之工党政府（2022年）。')],
    source=SRC[KN], reason='S355: three phases at the elections (D4 a)')
# --- 3. add: the Republic of Anguilla (D2 b)
AI = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Republic of Anguilla', name_zh='安圭拉共和国', founder_en='Ronald Webster',
                              founder_zh='罗纳德·韦伯斯特', present_day_codes='AIA', enwiki='Republic of Anguilla', wikidata='Q7314425'),
    spans=[dict(start=1967, end=1969, start_precision=XA, end_precision=XA, certainty=DP, source=X2(W, TSW, LIS, HAN),
        note_en=TAG[0] +
        'Added under D2 b (S352 C024; S355): the island\'s own government, tested under I3 and the T2 test of I2. Anguilla expelled the Saint Kitts '
        'police from the associated state of Saint Christopher-Nevis-Anguilla (30 May 1967; A0882) and voted to secede on 11 July 1967 (1,813 to 5); '
        'independence was proclaimed on 12 July (WorldStatesmen; enwiki dates the republic from the referendum). An elected island council under '
        'Peter Adams and then Ronald Webster governed it. Under the interim settlement a British official, Tony Lee, served from 8 January 1968 '
        '"to assist with the administration of Anguilla" (Hansard, 30 January 1968) and "to advise on the administration" (19 March 1969); enwiki '
        'says he would "exercise basic administrative authority along with the Anguilla Council". Read on the British Government\'s own words, '
        'the council kept its authority and Lee advised it (D2 b; the T2 test passes): when the Anguillans ended the settlement (30 December 1968) '
        'and Lee was withdrawn (9 January 1969), London stated that Anguilla "re-acquires the full independence and freedom of action which it had '
        'prior to our letter of 18th December, 1967" (written answer, 5 February 1969). After the referendum of 6 February 1969 (1,739 to 4) Webster '
        'proclaimed a republic, ended by the British landing of 19 March 1969 (Operation Sheepskin). No state recognised it, and it held the island '
        'for under two years, short of the year of undisputed control that I3 reads for a breakaway (hence disputed). The stored start is the '
        'secession of July 1967 (no earlier start is claimed); the stored end is the landing. Anguilla stayed a British dependency, separated from '
        'Saint Kitts on 19 December 1980 (an administration, A0887).',
        note_zh=TAG[1] +
        '依D2 b新增（S352 C024；S355）：该岛自身之政府，依I3与I2之T2检验。安圭拉自圣克里斯托弗—尼维斯—安圭拉联系邦驱逐圣基茨警察（1967年5月30日；A0882），1967年7月11日公投分离'
        '（1,813对5）；7月12日宣布独立（WorldStatesmen；英文维基自公投起算共和国）。由彼得·亚当斯继而罗纳德·韦伯斯特领导之民选岛议会治理。依临时解决方案，英国官员托尼·李自1968年1月8日'
        '“协助安圭拉之行政”（英国议会议事录，1968年1月30日）、“就行政提供建议”（1969年3月19日）；英文维基称其“与安圭拉议会共同行使基本行政权力”。依英国政府自身之表述，议会保有其权力，李仅为'
        '顾问（D2 b；通过T2检验）：安圭拉人终止该方案（1968年12月30日）、李被撤回（1969年1月9日）后，伦敦声明安圭拉“重获其在我方1967年12月18日信函之前所享有之完全独立与行动自由”（书面答复，'
        '1969年2月5日）。1969年2月6日公投（1,739对4）后韦伯斯特宣布共和国，至1969年3月19日英军登陆（“羊皮行动”）而终。无国家承认之，据有该岛不足两年，未达I3对分离政权所读之一年无争议控制'
        '（故可信度有争议）。所存起始即1967年7月之分离（未有更早之起始）；所存终止即登陆。安圭拉仍为英国属地，1980年12月19日与圣基茨分离（行政区，A0887）。')],
    phases=[P(1967, 1969, 'The Anguilla Island Council', '安圭拉岛议会',
              'From the secession (July 1967): the island council under Adams and Webster, the Barbados conference (July 1967), the interim settlement '
              'with Tony Lee as adviser (January 1968 – January 1969), until the referendum of 6 February 1969.',
              '自分离（1967年7月）起：亚当斯与韦伯斯特领导之岛议会，巴巴多斯会议（1967年7月），托尼·李为顾问之临时解决方案（1968年1月—1969年1月），至1969年2月6日公投止。',
              short=('the island council of a breakaway territory, under two years', '分离领土之岛议会，不足两年')),
            P(1969, 1969, 'The republic', '共和国',
              'From the referendum of 6 February 1969: Webster\'s republic, the expulsion of the British envoy William Whitlock (11 March), until the '
              'landing of 19 March 1969.', '自1969年2月6日公投起：韦伯斯特之共和国，驱逐英国特使威廉·惠特洛克（3月11日），至1969年3月19日登陆止。',
              short=('six weeks between the referendum and the British landing', '公投至英军登陆之六周'))],
    ratings={}, source=X2(W, TSW, LIS, HAN), reason_en='S355 D2 b')
SRC[AI] = X2(W, TSW, LIS, HAN)
PH[AI] = [p_['phase_id'] for p_ in d.phases(AI)]
ALL = list(OLD) + [AI]

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
                                    'December'], 1)}
def zd(s, year=None):
    s = s.strip()
    m = re.fullmatch(r'(?:c\. )?(?:([\d/]+) )?(?:([A-Z][a-z]+) ?)?(\d{4})?', s)
    assert m and (m.group(3) or year), s
    dd, mm, yy = m.groups()
    out = ('约' if s.startswith('c. ') else '') + f'{yy or year}年'
    if mm:
        out += f'{MON[mm]}月'
    if dd:
        out += f'{dd}日'
    return out
def zr(dr):
    if dr.endswith(' – present'):
        return zd(dr[:-len(' – present')]) + '至今'
    parts = dr.split(' – ')
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
TT_ = lambda t: next(x for x in d.t['vocab/titles'] if x['id'] == t)
def note(title, acting, dr, xen, xzh):
    en_, zh_ = TT_(title)['en'], TT_(title)['zh']
    if acting == T:
        en_, zh_ = 'Acting ' + en_[0].lower() + en_[1:], '代理' + zh_
    nen = f'{en_}, {dr}' + (f'; {xen}' if xen else '')
    nzh = f'{zh_}，{zr(dr)}' + (f'；{xzh}' if xzh else '')
    return nen, nzh
def chk(pid_, rid, s, e, acting, cert, title, dr, xen='', xzh='', role=None, sp=XA, ep=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep if e != '' else '', is_acting=acting,
                certainty=cert, title_id=title, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, acting, cert, title, dr, xen='', xzh='', role='head_of_state', sp=XA, ep=XA, **f):
    global N_ADD
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
QN, KG, GG, PM, PRES = 'title.queen', 'title.king', 'title.governor_general', 'title.prime_minister', 'title.president'
IAC = 'title.chairman_of_the_interim_advisory_council'
def QUEEN(rid, pid_, s, dr, style_en, style_zh, e=2022):
    chk(pid_, rid, s, e, F, CT, QN, dr, style_en, style_zh)
def KING(rid, pid_, country_en, country_zh):
    chk(pid_, rid, 2022, '', F, CT, KG, '8 September 2022 – present', f'King of {country_en}', f'{country_zh}国王')

# --- Trinidad and Tobago, the realm (enwiki "Governor-General of Trinidad and Tobago" against WorldStatesmen "Trinidad")
QUEEN('R021632', TT1, 1962, '31 August 1962 – 1 August 1976', 'Queen of Trinidad and Tobago (styled so from 2 November 1962, WorldStatesmen)',
      '特立尼达和多巴哥女王（WorldStatesmen：1962年11月2日起用此称号）', e=1976)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R021631', 1962, 1972, F, CT, GG, '31 August 1962 – 15 September 1972', 'the last colonial governor (from 1960), governor-general at '
         'independence', '末任殖民地总督（1960年起），独立时任总督'),
        ('R021634', 1973, 1976, F, CT, GG, '31 January 1973 – 1 August 1976', 'WorldStatesmen; enwiki counts him from 15 September 1972, with no '
         'acting term; became the first president', 'WorldStatesmen；英文维基自1972年9月15日起计，无代理期；后任首任总统'),
        ('R021633', 1962, 1976, F, CT, PM, '31 August 1962 – 1 August 1976', 'PNM; chief minister 1956, premier 1959; elected 1966 and 1971; '
         'continued as prime minister of the republic', '人民民族运动；1956年首席部长，1959年总理；1966、1971年当选；继任共和国总理')]:
    chk(TT1, rid, s, e, act, cert, title, dr, xen, xzh)
add(TT1, 'Arthur McShine', '阿瑟·麦克夏恩', 1972, 1973, T, PB, GG, '15 September 1972 – 31 January 1973', 'chief justice, acting until Clarke '
    'took office (WorldStatesmen only; D5 a)', '首席大法官，代理至克拉克就职（仅见于WorldStatesmen；D5 a）', role='governor_general')

# --- the Republic of Trinidad and Tobago (enwiki "List of presidents …", "List of prime ministers …" against WorldStatesmen)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022371', 1976, 1987, F, CT, PRES, '1 August 1976 – 19 March 1987', 'the last governor-general; interim president until elected on 24 '
         'September 1976 (WorldStatesmen: acting to 28 January 1977, to 13 March 1987; Michael Williams acting 13–18 March 1987, under a month)',
         '末任总督；1976年9月24日当选前为临时总统（WorldStatesmen：代理至1977年1月28日，至1987年3月13日；迈克尔·威廉斯1987年3月13—18日代理，不足一个月）'),
        ('R022374', 1987, 1997, F, CT, PRES, '20 March 1987 – 17 March 1997', 'elected 1987 and 1992 (WorldStatesmen 18 March 1987 – 18 March 1997)',
         '1987、1992年当选（WorldStatesmen作1987年3月18日—1997年3月18日）'),
        ('R022377', 1997, 2003, F, CT, PRES, '18 March 1997 – 17 March 2003', 'former prime minister (enwiki to 16 March)', '前总理（英文维基作至3月16日）'),
        ('R022379', 2003, 2013, F, CT, PRES, '17 March 2003 – 18 March 2013', 'elected 2003 and 2008', '2003、2008年当选'),
        ('R022381', 2013, 2018, F, CT, PRES, '18 March 2013 – 19 March 2018', '', ''),
        ('R022383', 2018, 2023, F, CT, PRES, '19 March 2018 – 20 March 2023', 'the first woman president', '首位女总统'),
        ('R022384', 2023, '', F, CT, PRES, '20 March 2023 – present', 'in office in October 2026', '2026年10月在任'),
        ('R022370', 1976, 1981, F, CT, PM, '1 August 1976 – 29 March 1981', 'PNM; re-elected 1976; died in office', '人民民族运动；1976年连任；卒于任上'),
        ('R022372', 1981, 1986, F, CT, PM, '30 March 1981 – 18 December 1986', 'PNM; won the election of 1981', '人民民族运动；赢得1981年大选'),
        ('R022373', 1986, 1991, F, CT, PM, '18 December 1986 – 17 December 1991', 'NAR (enwiki from 19 December); held hostage by the Jamaat al '
         'Muslimeen 27 July – 1 August 1990', '全国重建联盟（英文维基作12月19日起）；1990年7月27日—8月1日为穆斯林协会扣为人质'),
        ('R022375', 1991, 1995, F, CT, PM, '17 December 1991 – 9 November 1995', 'PNM', '人民民族运动'),
        ('R022376', 1995, 2001, F, CT, PM, '9 November 1995 – 24 December 2001', 'UNC; the first prime minister of Indian descent', '联合民族大会党；首位印度裔总理'),
        ('R022378', 2001, 2010, F, CT, PM, '24 December 2001 – 26 May 2010', 'PNM; appointed after the tied election of 2001; won 2002 and 2007',
         '人民民族运动；2001年选举议席持平后获任命；赢得2002、2007年大选'),
        ('R022380', 2010, 2015, F, CT, PM, '26 May 2010 – 9 September 2015', 'UNC (People\'s Partnership); the first woman prime minister',
         '联合民族大会党（人民伙伴关系）；首位女总理'),
        ('R022382', 2015, 2025, F, CT, PM, '9 September 2015 – 17 March 2025', 'PNM; elected 2015 and 2020; resigned', '人民民族运动；2015、2020年当选；辞职'),
        ('R022385', 2025, 2025, F, CT, PM, '17 March – 1 May 2025', 'PNM; lost the election of 28 April 2025', '人民民族运动；输掉2025年4月28日大选'),
        ('R022386', 2025, '', F, CT, PM, '1 May 2025 – present', 'UNC; in office in October 2026', '联合民族大会党；2026年10月在任')]:
    chk(TT2, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Barbados, the realm (enwiki "Governor-General of Barbados", "List of prime ministers of Barbados" against WorldStatesmen "Barbados")
QUEEN('R021861', BB1, 1966, '30 November 1966 – 30 November 2021', 'Queen of Barbados (styled so from 4 May 1967, WorldStatesmen)',
      '巴巴多斯女王（WorldStatesmen：1967年5月4日起用此称号）', e=2021)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R021859', 1966, 1967, F, CT, GG, '30 November 1966 – 18 May 1967', 'the last colonial governor (from 1959), governor-general at independence',
         '末任殖民地总督（1959年起），独立时任总督'),
        ('R021862', 1967, 1976, F, CT, GG, '18 May 1967 – 9 August 1976', 'the first Barbadian governor-general; died in office', '首位巴巴多斯籍总督；卒于任上'),
        ('R021863', 1976, 1976, T, CT, GG, '9 August – 17 November 1976', 'chief justice', '首席大法官'),
        ('R021864', 1976, 1984, F, CT, GG, '17 November 1976 – 9 January 1984', 'died in office', '卒于任上'),
        ('R021866', 1984, 1984, T, CT, GG, '10 January – 24 February 1984', 'chief justice', '首席大法官'),
        ('R021867', 1984, 1990, F, CT, GG, '24 February 1984 – 6 June 1990', '', ''),
        ('R021871', 1990, 1995, F, CT, GG, '6 June 1990 – 19 December 1995', 'the first woman governor-general; died in office', '首位女总督；卒于任上'),
        ('R021873', 1995, 1996, T, CT, GG, '19 December 1995 – 1 June 1996', 'chief justice', '首席大法官'),
        ('R021874', 1996, 2011, F, CT, GG, '1 June 1996 – 31 October 2011', 'WorldStatesmen to 2 November 2011', 'WorldStatesmen作至2011年11月2日'),
        ('R021877', 2011, 2012, T, CT, GG, '1 November 2011 – 30 May 2012', 'Sandra Mason acting 30 May – 1 June 2012 (two days, not entered)',
         '桑德拉·梅森2012年5月30日—6月1日代理（两日，不录）'),
        ('R021878', 2017, 2018, T, CT, GG, '1 July 2017 – 8 January 2018', '', ''),
        ('R021879', 2018, 2021, F, CT, GG, '8 January 2018 – 30 November 2021', 'became the first president', '后任首任总统'),
        ('R021860', 1966, 1976, F, CT, PM, '30 November 1966 – 8 September 1976', 'DLP; premier from 8 December 1961 (WorldStatesmen: 1962; prime '
         'minister from 18 November 1966); re-elected 1966 and 1971', '民主工党；1961年12月8日起任总理（WorldStatesmen作1962年；1966年11月18日起称总理）；1966、1971年连任'),
        ('R021865', 1976, 1985, F, CT, PM, '8 September 1976 – 11 March 1985', 'BLP; re-elected 1981; died in office', '巴巴多斯工党；1981年连任；卒于任上'),
        ('R021868', 1985, 1986, F, CT, PM, '11 March 1985 – 29 May 1986', 'BLP', '巴巴多斯工党'),
        ('R021869', 1986, 1987, F, CT, PM, '29 May 1986 – 1 June 1987', 'DLP; died in office', '民主工党；卒于任上'),
        ('R021870', 1987, 1994, F, CT, PM, '1 June 1987 – 7 September 1994', 'DLP; re-elected 1991; lost a confidence vote in 1994', '民主工党；1991年连任；1994年不信任案失利'),
        ('R021872', 1994, 2008, F, CT, PM, '7 September 1994 – 16 January 2008', 'BLP; elected 1994, 1999, 2003', '巴巴多斯工党；1994、1999、2003年当选'),
        ('R021875', 2008, 2010, F, CT, PM, '16 January 2008 – 23 October 2010', 'DLP; died in office', '民主工党；卒于任上'),
        ('R021876', 2010, 2018, F, CT, PM, '23 October 2010 – 25 May 2018', 'DLP; re-elected 2013', '民主工党；2013年连任'),
        ('R021880', 2018, 2021, F, CT, PM, '25 May 2018 – 30 November 2021', 'BLP; the first woman prime minister; continued under the republic',
         '巴巴多斯工党；首位女总理；共和国下续任')]:
    chk(BB1, rid, s, e, act, cert, title, dr, xen, xzh)
add(BB1, 'Elliott Belgrave', '埃利奥特·贝尔格雷夫', 2012, 2017, F, CT, GG, '1 June 2012 – 30 June 2017', 'after acting from November 2011',
    '此前自2011年11月起代理', role='governor_general')

# --- Barbados, the republic
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R023492', 2021, 2025, F, CT, PRES, '30 November 2021 – 30 November 2025', 'the last governor-general, elected by Parliament on 20 October 2021',
         '末任总督，2021年10月20日由议会选出'),
        ('R023494', 2025, '', F, CT, PRES, '30 November 2025 – present', 'elected by Parliament on 7 October 2025; BLP', '2025年10月7日由议会选出；巴巴多斯工党'),
        ('R023493', 2021, '', F, CT, PM, '30 November 2021 – present', 'BLP; won every seat in the elections of 19 January 2022 and 11 February 2026',
         '巴巴多斯工党；于2022年1月19日及2026年2月11日大选囊括全部议席')]:
    chk(BB2, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Grenada (enwiki "Governor-General of Grenada", "List of prime ministers of Grenada" against WorldStatesmen "Grenada")
QUEEN('R022185', GD, 1974, '7 February 1974 – 8 September 2022', 'Queen of Grenada; kept by the People\'s Revolutionary Government',
      '格林纳达女王；人民革命政府保留之')
KING('R022200', GD, 'Grenada', '格林纳达')
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R022183', 1974, 1978, F, CT, GG, '7 February 1974 – 4 October 1978', 'governor from 1967, governor-general at independence', '1967年起任总督，独立时任总督', None),
        ('R022186', 1978, 1992, F, CT, GG, '4 October 1978 – 31 July 1992', 'detained 20–25 October 1983; after the invasion he governed through the '
         'Interim Advisory Council (31 October 1983 – 4 December 1984)', '1983年10月20—25日被拘；入侵后经临时咨询委员会治理（1983年10月31日—1984年12月4日）', None),
        ('R022192', 1992, 1996, F, CT, GG, '31 July 1992 – 8 August 1996', 'acting to 6 August 1992', '至1992年8月6日为代理', None),
        ('R022195', 1996, 2008, F, CT, GG, '8 August 1996 – 18 November 2008', 'the office vacant 18–27 November 2008', '2008年11月18—27日职位空缺', None),
        ('R022196', 2008, 2013, F, CT, GG, '27 November 2008 – 7 May 2013', 'WorldStatesmen to 3 May, Lawrence Joseph acting 3–7 May 2013 (under a month)',
         'WorldStatesmen作至5月3日，劳伦斯·约瑟夫2013年5月3—7日代理（不足一个月）', None),
        ('R022199', 2013, '', F, CT, GG, '7 May 2013 – present', 'the first woman governor-general; in office in November 2026', '首位女总督；2026年11月在任', None),
        ('R022184', 1974, 1979, F, CT, PM, '7 February 1974 – 13 March 1979', 'GULP; premier from 1967; re-elected 1976; deposed while abroad',
         '格林纳达联合工党；1967年起任总理；1976年连任；出国期间被推翻', None),
        ('R022187', 1979, 1983, F, CT, PM, '13 March 1979 – 14 October 1983', 'NJM; prime minister of the People\'s Revolutionary Government; deposed '
         'by Coard\'s faction (14 October; WorldStatesmen to 19 October), killed on 19 October 1983; Coard (14–19 October) and Hudson Austin\'s '
         'Revolutionary Military Council (19–30 October) are not entered (under a month)', '新宝石运动；人民革命政府总理；为科尔德派罢黜（10月14日；WorldStatesmen作至10月19日），'
         '1983年10月19日遇害；科尔德（10月14—19日）与哈德逊·奥斯汀之革命军事委员会（10月19—30日）不录（不足一个月）', None),
        ('R022188', 1983, 1984, F, CT, IAC, '9 December 1983 – 4 December 1984', 'appointed by the governor-general (WorldStatesmen: acting from the '
         'invasion)', '总督任命（WorldStatesmen：自入侵起代理）', 'head_of_government'),
        ('R022189', 1984, 1989, F, CT, PM, '4 December 1984 – 19 December 1989', 'NNP, then TNP; died in office', '新民族党，后国民党；卒于任上', None),
        ('R022190', 1989, 1990, F, CT, PM, '20 December 1989 – 16 March 1990', 'TNP', '国民党', None),
        ('R022191', 1990, 1995, F, CT, PM, '16 March 1990 – 1 February 1995', 'NDC; won the election of 1990', '全国民主大会党；赢得1990年大选', None),
        ('R022193', 1995, 1995, F, CT, PM, '1 February – 22 June 1995', 'NDC', '全国民主大会党', None),
        ('R022194', 1995, 2008, F, CT, PM, '22 June 1995 – 9 July 2008', 'NNP; elected 1995, 1999, 2003', '新民族党；1995、1999、2003年当选', None),
        ('R022197', 2008, 2013, F, CT, PM, '9 July 2008 – 20 February 2013', 'NDC', '全国民主大会党', None),
        ('R022198', 2013, 2022, F, CT, PM, '20 February 2013 – 24 June 2022', 'NNP; won every seat in 2013 and 2018', '新民族党；2013、2018年囊括全部议席', None),
        ('R022201', 2022, '', F, CT, PM, '24 June 2022 – present', 'NDC; re-elected on 5 November 2026 (14 of 15 seats)', '全国民主大会党；2026年11月5日连任（15席中之14席）', None)]:
    chk(GD, rid, s, e, act, cert, title, dr, xen, xzh, role=role)

# --- Dominica (enwiki "President of Dominica", "List of prime ministers of Dominica" against WorldStatesmen "Dominica")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022456', 1978, 1979, T, CT, PRES, '3 November 1978 – 16 January 1979', 'the last governor, interim president (WorldStatesmen to 18 January); '
         'acting again 15–16 June 1979 (not entered)', '末任总督，临时总统（WorldStatesmen作至1月18日）；1979年6月15—16日再度代理（不录）'),
        ('R022458', 1979, 1980, F, CT, PRES, '16 January 1979 – 29 January 1980', 'elected by Parliament; left Dominica on 11 June 1979 during the '
         'crisis', '议会选出；1979年6月11日危机中离开多米尼克'),
        ('R022459', 1979, 1980, T, CT, PRES, '21 June 1979 – 25 February 1980', 'acting for the absent Degazon to 29 January 1980 (WorldStatesmen to 15 '
         'February)', '至1980年1月29日代缺席之德加宗行事（WorldStatesmen作至2月15日）'),
        ('R022461', 1980, 1983, F, CT, PRES, '25 February 1980 – 19 December 1983', 'WorldStatesmen 26 February – 20 December', 'WorldStatesmen作2月26日—12月20日'),
        ('R022463', 1983, 1993, F, CT, PRES, '19 December 1983 – 25 October 1993', 'elected 1983 and 1988', '1983、1988年当选'),
        ('R022464', 1993, 1998, F, CT, PRES, '25 October 1993 – 5 October 1998', '', ''),
        ('R022466', 1998, 2003, F, CT, PRES, '6 October 1998 – 1 October 2003', '', ''),
        ('R022469', 2003, 2012, F, CT, PRES, '1 October 2003 – 17 September 2012', 'WorldStatesmen from 2 October; re-elected 2008', 'WorldStatesmen作10月2日起；2008年连任'),
        ('R022471', 2012, 2013, F, CT, PRES, '17 September 2012 – 2 October 2013', '', ''),
        ('R022472', 2013, 2023, F, CT, PRES, '2 October 2013 – 2 October 2023', 'elected 2013 and 2018', '2013、2018年当选'),
        ('R022473', 2023, '', F, CT, PRES, '2 October 2023 – present', 'the first woman and first Kalinago president; in office in September 2026',
         '首位女性及首位卡利纳戈人总统；2026年9月在任'),
        ('R022457', 1978, 1979, F, CT, PM, '3 November 1978 – 25 June 1979', 'DLP; premier from 1974; fell after the general strike (WorldStatesmen to '
         '21 June)', '多米尼克工党；1974年起任总理；总罢工后下台（WorldStatesmen作至6月21日）'),
        ('R022460', 1979, 1980, F, CT, PM, '25 June 1979 – 21 July 1980', 'interim prime minister (DDLP) until the election', '临时总理（民主工党）至大选'),
        ('R022462', 1980, 1995, F, CT, PM, '21 July 1980 – 14 June 1995', 'DFP; the first woman prime minister of the Caribbean; elected 1980, 1985, 1990',
         '自由党；加勒比首位女总理；1980、1985、1990年当选'),
        ('R022465', 1995, 2000, F, CT, PM, '14 June 1995 – 3 February 2000', 'UWP', '联合工人党'),
        ('R022467', 2000, 2000, F, CT, PM, '3 February – 1 October 2000', 'DLP; died in office', '工党；卒于任上'),
        ('R022468', 2000, 2004, F, CT, PM, '1 October 2000 – 6 January 2004', 'DLP; acting to 3 October 2000; died in office; Osborne Riviere acting 6–8 '
         'January 2004 (not entered)', '工党；至2000年10月3日为代理；卒于任上；奥斯本·里维埃2004年1月6—8日代理（不录）'),
        ('R022470', 2004, '', F, CT, PM, '8 January 2004 – present', 'DLP; elected 2005, 2009, 2014, 2019, 2022; in office in November 2026',
         '工党；2005、2009、2014、2019、2022年当选；2026年11月在任')]:
    chk(DM, rid, s, e, act, cert, title, dr, xen, xzh)
add(DM, 'Clarence Seignoret', '克拉伦斯·塞诺雷', 1983, 1983, T, PB, PRES, '23 May – 19 December 1983', 'acting for the ailing Marie '
    '(WorldStatesmen only; D5 a)', '代患病之玛丽行事（仅见于WorldStatesmen；D5 a）')

# --- Saint Lucia (enwiki "Governor-General of Saint Lucia", "Prime Minister of Saint Lucia" against WorldStatesmen "Saint Lucia")
QUEEN('R022577', LC, 1979, '22 February 1979 – 8 September 2022', 'Queen of Saint Lucia', '圣卢西亚女王')
KING('R022596', LC, 'Saint Lucia', '圣卢西亚')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022575', 1979, 1980, F, CT, GG, '22 February 1979 – 19 June 1980', 'governor from 1967', '1967年起任总督'),
        ('R022578', 1980, 1982, F, CT, GG, '19 June 1980 – 12 December 1982', 'acting to 16 December 1981 (WorldStatesmen)', '至1981年12月16日为代理（WorldStatesmen）'),
        ('R022581', 1982, 1987, F, CT, GG, '13 December 1982 – 30 April 1987', 'second term', '第二任'),
        ('R022583', 1987, 1988, T, CT, GG, '30 April 1987 – 10 October 1988', 'acting again 31 August – 17 September 1997 (under a month)',
         '1997年8月31日—9月17日再度代理（不足一个月）'),
        ('R022584', 1988, 1996, F, CT, GG, '10 October 1988 – 1 June 1996', 'acting to 22 February 1992 (WorldStatesmen)', '至1992年2月22日为代理（WorldStatesmen）'),
        ('R022585', 1996, 1997, F, CT, GG, '1 June 1996 – 17 September 1997', 'WorldStatesmen to 31 August 1997', 'WorldStatesmen作至1997年8月31日'),
        ('R022588', 1997, 2017, F, CT, GG, '17 September 1997 – 31 December 2017', 'the first woman governor-general', '首位女总督'),
        ('R022593', 2018, 2021, F, CT, GG, '12 January 2018 – 31 October 2021', 'sworn in on 12 January (WorldStatesmen from 1 January 2018)',
         '1月12日宣誓（WorldStatesmen作2018年1月1日起）'),
        ('R022594', 2021, 2024, T, CT, GG, '11 November 2021 – 31 October 2024', '', ''),
        ('R024196', 2026, '', T, CT, GG, '1 August 2026 – present', 'appointed acting on Charles\'s retirement (Government of Saint Lucia, The Voice); '
         'his deputy during Charles\'s illness from April 2026', '查尔斯退休时获任代理（圣卢西亚政府、《声音报》）；2026年4月起于查尔斯患病期间为其副手'),
        ('R022574', 1979, 1979, F, CT, PM, '22 February – 2 July 1979', 'UWP; premier from 1967', '联合工人党；1967年起任总理'),
        ('R022576', 1979, 1981, F, CT, PM, '2 July 1979 – 4 May 1981', 'SLP; won the election of 1979', '工党；赢得1979年大选'),
        ('R022579', 1981, 1982, F, CT, PM, '4 May 1981 – 17 January 1982', 'SLP', '工党'),
        ('R022580', 1982, 1982, T, CT, PM, '17 January – 3 May 1982', 'PLP; interim prime minister until the election', '进步工党；临时总理至大选'),
        ('R022582', 1982, 1996, F, CT, PM, '3 May 1982 – 2 April 1996', 'UWP; elected 1982, 1987 (twice), 1992', '联合工人党；1982、1987（两次）、1992年当选'),
        ('R022586', 1996, 1997, F, CT, PM, '2 April 1996 – 24 May 1997', 'UWP', '联合工人党'),
        ('R022587', 1997, 2006, F, CT, PM, '24 May 1997 – 11 December 2006', 'SLP; elected 1997 and 2001 (WorldStatesmen to 15 December)', '工党；1997、2001年当选（WorldStatesmen作至12月15日）'),
        ('R022589', 2006, 2007, F, CT, PM, '11 December 2006 – 7 September 2007', 'UWP; ill from May 2007; died in office', '联合工人党；2007年5月起患病；卒于任上'),
        ('R022590', 2007, 2011, F, CT, PM, '7 September 2007 – 30 November 2011', 'UWP', '联合工人党'),
        ('R022591', 2011, 2016, F, CT, PM, '30 November 2011 – 7 June 2016', 'SLP', '工党'),
        ('R022592', 2016, 2021, F, CT, PM, '7 June 2016 – 28 July 2021', 'UWP', '联合工人党'),
        ('R022595', 2021, '', F, CT, PM, '28 July 2021 – present', 'SLP; re-elected on 1 December 2025', '工党；2025年12月1日连任')]:
    chk(LC, rid, s, e, act, cert, title, dr, xen, xzh)
add(LC, 'Errol Charles', '埃罗尔·查尔斯', 2024, 2026, F, CT, GG, '1 November 2024 – 31 July 2026', 'after acting from 2021; demitted office on 31 '
    'July 2026 (Government of Saint Lucia)', '此前自2021年起代理；2026年7月31日卸任（圣卢西亚政府）', role='governor_general')
add(LC, 'Stephenson King', '斯蒂芬森·金', 2007, 2007, T, PB, PM, '1 May – 7 September 2007', 'acting for the ailing Compton (WorldStatesmen only; '
    'D5 a)', '代患病之康普顿行事（仅见于WorldStatesmen；D5 a）', role='head_of_government')

# --- Saint Vincent and the Grenadines (enwiki "Governor-General of …", "Prime Minister of …" against WorldStatesmen "Saint_Vincent")
QUEEN('R022599', VC, 1979, '27 October 1979 – 8 September 2022', 'Queen of Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯女王')
KING('R022610', VC, 'Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022598', 1979, 1985, F, CT, GG, '27 October 1979 – 28 February 1985', 'governor from 1977', '1977年起任总督'),
        ('R022601', 1985, 1988, F, CT, GG, '28 February 1985 – 29 February 1988', '', ''),
        ('R022602', 1988, 1989, T, CT, GG, '29 February 1988 – 20 September 1989', '', ''),
        ('R022603', 1989, 1996, F, CT, GG, '20 September 1989 – 1 June 1996', '', ''),
        ('R022604', 1996, 2002, F, CT, GG, '1 June 1996 – 3 June 2002', 'died in office', '卒于任上'),
        ('R022607', 2002, 2002, T, PB, GG, '3 June – 2 September 2002', 'WorldStatesmen; enwiki to 22 June 2002 (D5 a)', 'WorldStatesmen；英文维基作至2002年6月22日（D5 a）'),
        ('R022608', 2002, 2019, F, CT, GG, '2 September 2002 – 1 August 2019', 'WorldStatesmen; enwiki from 22 June 2002', 'WorldStatesmen；英文维基作2002年6月22日起'),
        ('R022609', 2019, 2026, F, CT, GG, '1 August 2019 – 5 January 2026', 'the first woman governor-general', '首位女总督'),
        ('R022612', 2026, '', F, CT, GG, '6 January 2026 – present', 'sworn in on 6 January 2026 (Government of Saint Vincent)', '2026年1月6日宣誓（圣文森特政府）'),
        ('R022597', 1979, 1984, F, CT, PM, '27 October 1979 – 30 July 1984', 'SVLP; premier from 1974; won the election of 1979', '圣文森特工党；1974年起任总理；赢得1979年大选'),
        ('R022600', 1984, 2000, F, CT, PM, '30 July 1984 – 27 October 2000', 'NDP; elected 1984, 1989, 1994, 1998', '新民主党；1984、1989、1994、1998年当选'),
        ('R022605', 2000, 2001, F, CT, PM, '27 October 2000 – 29 March 2001', 'NDP', '新民主党'),
        ('R022606', 2001, 2025, F, CT, PM, '29 March 2001 – 28 November 2025', 'ULP; elected 2001, 2005, 2010, 2015, 2020', '团结工党；2001、2005、2010、2015、2020年当选'),
        ('R022611', 2025, '', F, CT, PM, '28 November 2025 – present', 'NDP; won the election of 27 November 2025', '新民主党；赢得2025年11月27日大选')]:
    chk(VC, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Antigua and Barbuda (enwiki "Governor-General of …", "List of prime ministers of …" against WorldStatesmen)
QUEEN('R022659', AG, 1981, '1 November 1981 – 8 September 2022', 'Queen of Antigua and Barbuda (styled so from 1 March 1982, WorldStatesmen)',
      '安提瓜和巴布达女王（WorldStatesmen：1982年3月1日起用此称号）')
KING('R022666', AG, 'Antigua and Barbuda', '安提瓜和巴布达')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022657', 1981, 1993, F, CT, GG, '1 November 1981 – 10 June 1993', 'governor from 1967', '1967年起任总督'),
        ('R022660', 1993, 2007, F, CT, GG, '10 June 1993 – 30 June 2007', 'the office vacant to 17 July 2007 (WorldStatesmen: to 17 July)', '职位空缺至2007年7月17日（WorldStatesmen：至7月17日）'),
        ('R022663', 2007, 2014, F, CT, GG, '17 July 2007 – 14 August 2014', 'the first woman governor-general', '首位女总督'),
        ('R022664', 2014, '', F, CT, GG, '14 August 2014 – present', 'kept after the election of 2026 (Antigua Newsroom)', '2026年大选后留任（Antigua Newsroom）'),
        ('R022658', 1981, 1994, F, CT, PM, '1 November 1981 – 9 March 1994', 'ABLP; premier from 1976; elected 1984 and 1989', '工党；1976年起任总理；1984、1989年当选'),
        ('R022661', 1994, 2004, F, CT, PM, '9 March 1994 – 24 March 2004', 'ABLP; elected 1994 and 1999', '工党；1994、1999年当选'),
        ('R022662', 2004, 2014, F, CT, PM, '24 March 2004 – 13 June 2014', 'UPP; elected 2004 and 2009', '联合进步党；2004、2009年当选'),
        ('R022665', 2014, '', F, CT, PM, '13 June 2014 – present', 'ABLP; elected 2014, 2018, 2023 and 30 April 2026; sworn in for a fourth term on 1 '
         'May 2026', '工党；2014、2018、2023年及2026年4月30日当选；2026年5月1日宣誓第四届任期')]:
    chk(AG, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Saint Kitts and Nevis (enwiki "Governor-General of …", "Prime Minister of …" against WorldStatesmen)
QUEEN('R022692', KN, 1983, '19 September 1983 – 8 September 2022', 'Queen of Saint Christopher and Nevis', '圣克里斯托弗和尼维斯女王')
KING('R022698', KN, 'Saint Christopher and Nevis', '圣克里斯托弗和尼维斯')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R022690', 1983, 1995, F, CT, GG, '19 September 1983 – 31 December 1995', 'governor from 1981', '1981年起任总督'),
        ('R022694', 1996, 2013, F, CT, GG, '1 January 1996 – 1 January 2013', 'WorldStatesmen to 2 January', 'WorldStatesmen作至1月2日'),
        ('R022695', 2013, 2015, F, CT, GG, '2 January 2013 – 19 May 2015', '', ''),
        ('R022697', 2015, 2023, F, CT, GG, '2 September 2015 – 31 January 2023', 'after acting from 19 May 2015', '此前自2015年5月19日起代理'),
        ('R022700', 2023, '', F, CT, GG, '1 February 2023 – present', 'the first woman governor-general; in office in October 2026 (SKNIS)', '首位女总督；2026年10月在任（SKNIS）'),
        ('R022691', 1983, 1995, F, CT, PM, '19 September 1983 – 7 July 1995', 'PAM (with the NRP); premier from 1980; elected 1984, 1989, 1993 (WorldStatesmen '
         'to 4 July)', '人民行动运动（与尼维斯改革党）；1980年起任总理；1984、1989、1993年当选（WorldStatesmen作至7月4日）'),
        ('R022693', 1995, 2015, F, CT, PM, '7 July 1995 – 18 February 2015', 'SKNLP; elected 1995, 2000, 2004, 2010', '工党；1995、2000、2004、2010年当选'),
        ('R022696', 2015, 2022, F, CT, PM, '18 February 2015 – 6 August 2022', 'PLP (Team Unity); elected 2015 and 2020', '人民工党（团结队）；2015、2020年当选'),
        ('R022699', 2022, '', F, CT, PM, '6 August 2022 – present', 'SKNLP; won the election of 5 August 2022', '工党；赢得2022年8月5日大选')]:
    chk(KN, rid, s, e, act, cert, title, dr, xen, xzh)
add(KN, 'Tapley Seaton', '塔普利·西顿', 2015, 2015, T, CT, GG, '19 May – 2 September 2015', 'deputy governor-general (enwiki and WorldStatesmen)',
    '副总督（英文维基与WorldStatesmen）', role='governor_general')

# --- the Republic of Anguilla (WorldStatesmen "Anguilla" against enwiki "Republic of Anguilla"; Hansard on Lee's role, D2 b)
CE = 'title.chief_executive'
add(AI, 'Peter Adams', '彼得·亚当斯', 1967, 1967, F, CT, CE, '12 July – 4 August 1967', 'chairman of the Anguilla Island Council (enwiki); deposed when '
    'he agreed to the return to Saint Kitts at the Barbados conference', '安圭拉岛议会主席（英文维基）；因在巴巴多斯会议上同意回归圣基茨而被罢黜')
add(AI, 'Ronald Webster', '罗纳德·韦伯斯特', 1967, 1969, F, CT, CE, '4 August 1967 – 21 February 1969', 'chairman of the council (enwiki); Tony Lee, the '
    'Senior British Official, his adviser from 8 January 1968 to 9 January 1969 (Hansard; WorldStatesmen lists Lee for that year)',
    '议会主席（英文维基）；英国高级官员托尼·李1968年1月8日至1969年1月9日为其顾问（英国议会议事录；WorldStatesmen该年列李）')
add(AI, 'Ronald Webster', '罗纳德·韦伯斯特', 1969, 1969, F, PB, 'title.president', '21 February – 19 March 1969', 'president of the republic '
    '(WorldStatesmen); enwiki calls him chairman again; fled at the landing', '共和国总统（WorldStatesmen）；英文维基仍称主席；登陆时出逃')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows over each polity
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, share=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    extra = dict(share_pct=str(share[0]), share_year=str(share[1])) if share else {}
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **extra)
def spans_of(pid_):
    return [(int(s['start']), s['end'], s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, share=None):
    """One row per span, cut to [s, e]."""
    for s0, e0, sp0, ep0 in spans_of(pid_):
        e0i = int(e0) if e0 else 9999
        lo = max(s0, s) if s is not None else s0
        hi = min(e0i, e) if e is not None else e0i
        if lo >= hi and not (lo == hi == s0 == e0i):
            continue
        sp = sp0 if lo == s0 else ''
        ep = ep0 if hi == e0i else ''
        sh = share if share and lo <= share[1] <= hi else None
        A(pid_, attr, val, role, lo, '' if hi == 9999 else hi, nen, nzh, cert=cert, sp=sp, ep=ep, share=sh)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert)
CAP = {TT1: ('place.port_of_spain', 'Port of Spain', '西班牙港'), TT2: ('place.port_of_spain', 'Port of Spain', '西班牙港'),
       BB1: ('place.bridgetown', 'Bridgetown', '布里奇敦'), BB2: ('place.bridgetown', 'Bridgetown', '布里奇敦'),
       GD: ('place.st_georges', 'St. George\'s', '圣乔治'), DM: ('place.roseau', 'Roseau', '罗索'), LC: ('place.castries', 'Castries', '卡斯特里'),
       VC: ('place.kingstown', 'Kingstown', '金斯敦'), AG: ('place.st_johns', 'St. John\'s', '圣约翰'), KN: ('place.basseterre', 'Basseterre', '巴斯特尔'),
       AI: ('place.the_valley', 'The Valley', '瓦利')}
CRE = {TT1: ('lang.trinidadian_creole', 'predominant'), TT2: ('lang.trinidadian_creole', 'predominant'), BB1: ('lang.bajan', 'predominant'),
       BB2: ('lang.bajan', 'predominant'), GD: ('lang.grenadian_creole_english', 'predominant'), DM: ('lang.antillean_creole', 'major'),
       LC: ('lang.antillean_creole', 'majority'), VC: ('lang.vincentian_creole', 'predominant'), AG: ('lang.antiguan_creole', 'predominant'),
       KN: ('lang.saint_kitts_creole', 'predominant')}
for pid_ in ALL:
    AS(pid_, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
    lang, role = CRE.get(pid_, (None, None))
    nm = next((x for x in d.t['vocab/languages'] if x['id'] == lang), None)
    if nm: AS(pid_, 'language', lang, role, f'{nm["en"]}, the everyday speech of most people (enwiki); prevalence only', f'{nm["zh"]}，多数居民之日常语言（英文维基）；仅为占比', PB)
    cid, cen, czh = CAP[pid_]
    AS(pid_, 'capital', cid, 'seat', cen, czh, CT)
for pid_, share, en_s in [(TT1, None, 'the two largest groups in the censuses of 1960 and 1970'), (TT2, (35.4, 2011), 'East Indian 35.4% in 2011 (WorldStatesmen)')]:
    AS(pid_, 'ethnic_group', 'eth.indo_trinidadian', 'major', en_s, '1960与1970年人口普查之两大群体' if not share else '2011年东印度人35.4%（WorldStatesmen）', CT if share else PB, share=share)
for pid_, share, en_s in [(TT1, None, 'the two largest groups in the censuses of 1960 and 1970'), (TT2, (34.2, 2011), 'African descent 34.2% in 2011 (WorldStatesmen)')]:
    AS(pid_, 'ethnic_group', 'eth.afro_trinidadian', 'major', en_s, '1960与1970年人口普查之两大群体' if not share else '2011年非洲裔34.2%（WorldStatesmen）', CT if share else PB, share=share)
AS(TT2, 'ethnic_group', 'eth.mulatto', 'minor', 'Mixed other 15.3% in 2011, beside mixed African and East Indian 7.7% (WorldStatesmen)',
   '2011年其他混血15.3%，另有非洲与东印度混血7.7%（WorldStatesmen）', CT, share=(15.3, 2011))
for pid_ in (TT1, TT2):
    sh = pid_ == TT2
    AS(pid_, 'religion', 'rel.protestantism', 'major', 'Protestants 32.1% in 2011 (Pentecostals 12%, Anglicans 5.7%; WorldStatesmen)' if sh else
       'Protestants, the largest group with the Catholics', '2011年新教徒32.1%（五旬节派12%，圣公会5.7%；WorldStatesmen）' if sh else '新教徒，与天主教徒同为最大群体',
       CT if sh else PB, share=(32.1, 2011) if sh else None)
    AS(pid_, 'religion', 'rel.catholicism', 'major', 'Roman Catholics 21.6% in 2011 (WorldStatesmen)' if sh else 'Roman Catholics, about a third in the '
       '1960s', '2011年罗马天主教徒21.6%（WorldStatesmen）' if sh else '罗马天主教徒，1960年代约三分之一', CT if sh else PB, share=(21.6, 2011) if sh else None)
    AS(pid_, 'religion', 'rel.hinduism', 'minor', 'Hindus 18.2% in 2011 (WorldStatesmen)' if sh else 'Hindus, about a fifth', '2011年印度教徒18.2%（WorldStatesmen）'
       if sh else '印度教徒，约五分之一', CT if sh else PB, share=(18.2, 2011) if sh else None)
    AS(pid_, 'religion', 'rel.islam', 'small', 'Muslims 5% in 2011 (WorldStatesmen)' if sh else 'Muslims, about 6%', '2011年穆斯林5%（WorldStatesmen）' if sh else
       '穆斯林，约6%', CT if sh else PB, share=(5, 2011) if sh else None)
for pid_, eth, eshare, een, ezh, rel, rrole, rshare, ren, rzh in [
        (BB1, 'eth.afro_barbadian', (92.4, 2010), 'African descent 92.4% in 2010 (WorldStatesmen)', '2010年非洲裔92.4%（WorldStatesmen）', 'rel.protestantism', 'majority',
         (66.3, 2010), 'Protestants 66.3% in 2010 (Anglicans 23.9%, Pentecostals 19.5%; WorldStatesmen)',
         '2010年新教徒66.3%（圣公会23.9%，五旬节派19.5%；WorldStatesmen）'),
        (BB2, 'eth.afro_barbadian', None, 'African descent, as in 2010 (92.4%)', '非洲裔，同2010年（92.4%）', 'rel.protestantism', 'majority', None,
         'Protestants, as in 2010 (66.3%)', '新教徒，同2010年（66.3%）'),
        (GD, 'eth.afro_grenadian', (82.4, 2011), 'African descent 82.4% in 2011 (WorldStatesmen)', '2011年非洲裔82.4%（WorldStatesmen）', 'rel.protestantism', 'major',
         (49.2, 2011), 'Protestants 49.2% in 2011 (WorldStatesmen)', '2011年新教徒49.2%（WorldStatesmen）'),
        (DM, 'eth.afro_dominican_dominica', (84.5, 2011), 'African descent 84.5% in 2011 (WorldStatesmen)', '2011年非洲裔84.5%（WorldStatesmen）', 'rel.catholicism', 'majority',
         (52.7, 2011), 'Roman Catholics 52.7% in 2011 (WorldStatesmen)', '2011年罗马天主教徒52.7%（WorldStatesmen）'),
        (LC, 'eth.afro_saint_lucian', (85.3, 2010), 'Black 85.3% in 2010 (WorldStatesmen)', '2010年黑人85.3%（WorldStatesmen）', 'rel.catholicism', 'majority',
         (61.5, 2010), 'Roman Catholics 61.5% in 2010 (WorldStatesmen)', '2010年罗马天主教徒61.5%（WorldStatesmen）'),
        (VC, 'eth.afro_vincentian', (71.2, 2012), 'African descent 71.2% in 2012 (WorldStatesmen)', '2012年非洲裔71.2%（WorldStatesmen）', 'rel.protestantism', 'majority',
         (75, 2012), 'Protestants 75% in 2012 (Pentecostals 27.6%, Anglicans 13.9%; WorldStatesmen)', '2012年新教徒75%（五旬节派27.6%，圣公会13.9%；WorldStatesmen）'),
        (AG, 'eth.afro_antiguan', (87.3, 2011), 'African descent 87.3% in 2011 (WorldStatesmen)', '2011年非洲裔87.3%（WorldStatesmen）', 'rel.protestantism', 'majority',
         (68.3, 2011), 'Protestants 68.3% in 2011 (Anglicans 17.6%; WorldStatesmen)', '2011年新教徒68.3%（圣公会17.6%；WorldStatesmen）'),
        (KN, 'eth.afro_kittitian', (92.5, 2001), 'African descent 92.5% in 2001 (WorldStatesmen)', '2001年非洲裔92.5%（WorldStatesmen）', 'rel.protestantism', 'majority',
         None, 'Protestants 75.6% (Anglicans 16.6%, Methodists 15.8%; WorldStatesmen, census year not given)', '新教徒75.6%（圣公会16.6%，卫理公会15.8%；WorldStatesmen，未注普查年份）')]:
    erole = 'majority' if eshare and eshare[0] < 80 else 'predominant'
    AS(pid_, 'ethnic_group', eth, erole, een, ezh, CT if eshare else PB, share=eshare)
    AS(pid_, 'religion', rel, rrole, ren, rzh, CT if rshare else PB, share=rshare)
AS(GD, 'religion', 'rel.catholicism', 'major', 'Roman Catholics 36% in 2011 (WorldStatesmen)', '2011年罗马天主教徒36%（WorldStatesmen）', CT, share=(36, 2011))
AS(DM, 'religion', 'rel.protestantism', 'major', 'Protestants 29.7% in 2011 (WorldStatesmen)', '2011年新教徒29.7%（WorldStatesmen）', CT, share=(29.7, 2011))
AS(LC, 'religion', 'rel.protestantism', 'major', 'Protestants 25.5% in 2010 (WorldStatesmen)', '2010年新教徒25.5%（WorldStatesmen）', CT, share=(25.5, 2010))
AS(VC, 'religion', 'rel.catholicism', 'small', 'Roman Catholics 6.3% in 2012 (WorldStatesmen)', '2012年罗马天主教徒6.3%（WorldStatesmen）', CT, share=(6.3, 2012))
AS(AG, 'religion', 'rel.catholicism', 'small', 'Roman Catholics 8.2% in 2011 (WorldStatesmen)', '2011年罗马天主教徒8.2%（WorldStatesmen）', CT, share=(8.2, 2011))
AS(VC, 'ethnic_group', 'eth.mulatto', 'major', 'Mixed 23% in 2012 (WorldStatesmen)', '2012年混血23%（WorldStatesmen）', CT, share=(23, 2012))
AS(GD, 'ethnic_group', 'eth.mulatto', 'minor', 'Mixed 13.3% in 2011 (WorldStatesmen)', '2011年混血13.3%（WorldStatesmen）', CT, share=(13.3, 2011))
AS(LC, 'ethnic_group', 'eth.mulatto', 'minor', 'Mixed 10.9% in 2010 (WorldStatesmen)', '2010年混血10.9%（WorldStatesmen）', CT, share=(10.9, 2010))
AS(GD, 'ideology', 'ideo.marxism_leninism', 'official', 'Marxism–Leninism, the New JEWEL Movement\'s doctrine under the PRG (D3 a)', '马克思列宁主义，人民革命政府下新宝石运动之学说（D3 a）',
   PB, s=1979, e=1983)
REALM = ('The King or Queen, a governor-general and a prime minister responsible to Parliament', '国王或女王、总督与对议会负责之总理')
PARL = ('A president elected by Parliament and a prime minister responsible to Parliament', '议会选举之总统与对议会负责之总理')
for pid_ in (TT1, BB1, LC, VC, AG, KN):
    GT(pid_, [(spans_of(pid_)[0][0], spans_of(pid_)[0][1], 'gov.mon.realm', CT, *REALM)])
for pid_ in (TT2, BB2, DM):
    GT(pid_, [(spans_of(pid_)[0][0], '', 'gov.rep.parliamentary', CT, *PARL)])
GT(GD, [(1974, 1979, 'gov.mon.realm', CT, *REALM),
        (1979, 1983, 'gov.party', PB, 'The New JEWEL Movement\'s People\'s Revolutionary Government, ruling by People\'s Laws under the Queen (D3 a)',
         '新宝石运动之人民革命政府，在女王名下以《人民法》统治（D3 a）'),
        (1983, 1984, 'gov.provisional', CT, 'The governor-general\'s Interim Advisory Council after the invasion (D3 a)', '入侵后总督之临时咨询委员会（D3 a）'),
        (1984, '', 'gov.mon.realm', CT, *REALM)])
GT(AI, [(1967, 1969, 'gov.provisional', PB, 'An elected island council under a chairman, then a proclaimed republic, without a settled constitution',
         '由主席领导之民选岛议会，继而宣布之共和国，未有确定之宪法')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TT1, 'official', 'Trinidad and Tobago', '特立尼达和多巴哥', 1962, 1976, 'The name in the constitution of 1962', '1962年宪法所定名称'),
        (BB1, 'official', 'Barbados', '巴巴多斯', 1966, 2021, 'The name in the constitution of 1966', '1966年宪法所定名称'),
        (BB2, 'official', 'Barbados', '巴巴多斯', 2021, '', 'The name kept by the republic', '共和国沿用之名称'),
        (GD, 'official', 'Grenada', '格林纳达', 1974, '', 'The name in the constitution of 1973', '1973年宪法所定名称'),
        (GD, 'historiographic', 'People\'s Revolutionary Government', '人民革命政府', 1979, 1983, 'The PRG of 1979–1983 (enwiki "People\'s Revolutionary '
         'Government")', '1979—1983年之人民革命政府（英文维基“People\'s Revolutionary Government”）'),
        (LC, 'official', 'Saint Lucia', '圣卢西亚', 1979, '', 'The name in the constitution of 1978', '1978年宪法所定名称'),
        (VC, 'official', 'Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯', 1979, '', 'The name in the constitution of 1979', '1979年宪法所定名称'),
        (AG, 'official', 'Antigua and Barbuda', '安提瓜和巴布达', 1981, '', 'The name in the constitution of 1981', '1981年宪法所定名称')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def interp(tab, y):
    if y in tab:
        return tab[y]
    a = max(k for k in tab if k < y); b = min(k for k in tab if k > y)
    return tab[a] + (tab[b] - tab[a]) * (y - a) / (b - a)
def POP(tab, y, page):
    """(value in millions, method, en, zh) from a series in thousands (enwiki demographics tables, UN estimates)."""
    v = round(interp(tab, y) / 1000, 3 if interp(tab, y) < 1000 else 2)
    if y in tab:
        return v, 'published', f'UN estimate for {y}, {tab[y]:,} thousand (enwiki "{page}")', f'联合国估计{y}年{tab[y]:,}千（英文维基“{page}”）'
    a = max(k for k in tab if k < y); b = min(k for k in tab if k > y)
    return v, 'derived', f'interpolated for {y} ({a}: {tab[a]:,}; {b}: {tab[b]:,} thousand; enwiki "{page}")', \
        f'据{a}年{tab[a]:,}千与{b}年{tab[b]:,}千内插之{y}年数据（英文维基“{page}”）'
AREA = {TT1: (6.12, 'Republic of Trinidad and Tobago', '1963–2024', 6120), TT2: (6.12, 'Republic of Trinidad and Tobago', '1963–2024', 6120),
        BB1: (0.792, 'Barbados', '1967–2024', 792), BB2: (0.792, 'Barbados', '1967–2024', 792), GD: (0.482, 'Grenada', '1976–2024', 482),
        DM: (1.32, 'Commonwealth of Dominica', '1979–2024', 1320), LC: (0.79, 'Saint Lucia', '1979–2024', 790),
        VC: (0.537, 'Saint Vincent', '1969–2024', 537), AG: (0.586, 'Antigua and Barbuda', '1967–2024', 586)}
TAB = {TT1: ({1962: 880, 1970: 946, 1976: 1026}, 'Demographics of Trinidad and Tobago'),
       TT2: ({1976: 1026, 1986: 1184, 2014: 1345, 2016: 1354, 2020: 1367, 2025: 1368}, 'Demographics of Trinidad and Tobago'),
       BB1: ({1976: 247, 1986: 258, 1994: 264.3, 2008: 274.8, 2018: 273.8, 2021: 270.2}, 'Demographics of Barbados'),
       BB2: ({2021: 270.2, 2025: 261.692}, 'Demographics of Barbados'),
       GD: ({1979: 89, 1993: 97.056, 1995: 98.54, 2008: 105.298, 2020: 113.135}, 'Demographics of Grenada'),
       DM: ({1980: 75, 1995: 71, 2000: 70, 2010: 70.712}, 'Demographics of Dominica'),
       LC: ({1982: 119.36, 1996: 147.062, 2006: 162.119, 2020: 181.192}, 'Demographics of Saint Lucia'),
       VC: ({1984: 104, 2000: 108, 2020: 110.696, 2022: 110.872}, 'Demographics of Saint Vincent and the Grenadines'),
       AG: ({2004: 79.196, 2014: 89.391, 2020: 97.895}, 'Demographics of Antigua and Barbuda'),
       KN: ({1990: 41, 2010: 52.65, 2020: 49.347}, 'Demographics of Saint Kitts and Nevis')}
YRS = {TT1: [(1970, 1976)], TT2: [(1980, 1986), (2000, 2015), (2020, 2020), (2025, 2025)],
       BB1: [(1970, 1976), (1980, 1986), (1990, 1994), (2000, 2008), (2010, 2018), (2020, 2021)], BB2: [(2023, 2025)],
       GD: [(1976, 1979), (1980, 1983), (1984, 1984), (1990, 1995), (2000, 2008), (2015, 2020)],
       DM: [(1979, 1980), (1990, 1995), (2000, 2000), (2010, 2010)], LC: [(1980, 1982), (1990, 1996), (2000, 2006), (2015, 2020)],
       VC: [(1980, 1984), (1990, 2000), (2010, 2020), (2025, 2025)], AG: [(1990, 2004), (2010, 2014), (2020, 2020)],
       KN: [(1990, 1990), (2000, 2010), (2020, 2020)], AI: [(1967, 1967), (1969, 1969)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(YRS[pid_]), (pid_, len(rows_), len(YRS[pid_]))
    for (sid, s, e), (ay, py) in zip(rows_, YRS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        if pid_ == AI:
            p, pm, pen, pzh = (0.006, 'derived', f'interpolated for {py} between the censuses of 1960 (5,810) and 1974 (6,519) (enwiki "Demographics of '
                               f'Anguilla")', f'据1960年（5,810人）与1974年（6,519人）人口普查内插之{py}年数据（英文维基“Demographics of Anguilla”）')
            MS(sid, 0.091, ay, 'published', SRC[pid_], CT, 'land area 91 km² (enwiki "Anguilla"); no Cliopatria layer of its own',
               '陆地面积91平方公里（英文维基“Anguilla”）；Cliopatria无专属图层', p, py, pm, SRC[pid_], PB, pen, pzh)
            OURS.add(sid)
            continue
        if pid_ == KN:
            a, am, ac, aen, azh, asrc = 0.261, 'published', CT, 'land area 261 km² (enwiki "Saint Kitts and Nevis"); Cliopatria\'s "Saint Kitts" layer '\
                '(501 km², 1967–2024) also covers Anguilla and sea', '陆地面积261平方公里（英文维基“Saint Kitts and Nevis”）；Cliopatria“Saint Kitts”图层（501平方公里，1967—2024年）兼含安圭拉与海域', SRC[pid_]
        else:
            a, name, yrs, km = AREA[pid_]
            am, ac, asrc = 'gis', CT, X2(SRC[pid_], CLIO)
            aen, azh = f'Cliopatria\'s "{name}" layer for {yrs}, {km:,} km² with inshore waters', f'Cliopatria“{name}”{yrs}年图层，{km:,}平方公里，含近岸水域'
        tab, page = TAB[pid_]
        if pid_ == VC and py == 2025:
            p, pm, pen, pzh = 0.111, 'estimate', 'UN estimate 110,872 for 2022 (enwiki "Demographics of Saint Vincent and the Grenadines"); WorldStatesmen ' \
                '100,647 for 2024', '联合国估计2022年110,872人（英文维基“Demographics of Saint Vincent and the Grenadines”）；WorldStatesmen作2024年100,647人'
        else:
            p, pm, pen, pzh = POP(tab, py, page)
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, SRC[pid_], CT if pm != 'derived' else PB, pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA if e != '' else '')
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
for pid_, en, zh, y, m, dd, nen, nzh in [
        (TT1, 'Independence of Trinidad and Tobago', '特立尼达和多巴哥独立', 1962, 8, 31, 'Trinidad and Tobago became independent on 31 August 1962 under Prime '
         'Minister Eric Williams.', '特立尼达和多巴哥于1962年8月31日在埃里克·威廉斯总理治下独立。'),
        (BB1, 'Independence of Barbados', '巴巴多斯独立', 1966, 11, 30, 'Barbados became independent on 30 November 1966 under Prime Minister Errol Barrow.',
         '巴巴多斯于1966年11月30日在埃罗尔·巴罗总理治下独立。'),
        (GD, 'Independence of Grenada', '格林纳达独立', 1974, 2, 7, 'Grenada became independent on 7 February 1974 under Prime Minister Eric Gairy, amid a '
         'general strike.', '格林纳达于1974年2月7日在埃里克·盖里总理治下独立，时值总罢工。'),
        (DM, 'Independence of Dominica', '多米尼克独立', 1978, 11, 3, 'Dominica became independent as a republic on 3 November 1978.', '多米尼克于1978年11月3日以共和国独立。'),
        (LC, 'Independence of Saint Lucia', '圣卢西亚独立', 1979, 2, 22, 'Saint Lucia became independent on 22 February 1979 under Prime Minister John Compton.',
         '圣卢西亚于1979年2月22日在约翰·康普顿总理治下独立。'),
        (VC, 'Independence of Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯独立', 1979, 10, 27, 'Saint Vincent and the Grenadines became '
         'independent on 27 October 1979 under Prime Minister Milton Cato.', '圣文森特和格林纳丁斯于1979年10月27日在米尔顿·卡托总理治下独立。'),
        (AG, 'Independence of Antigua and Barbuda', '安提瓜和巴布达独立', 1981, 11, 1, 'Antigua and Barbuda became independent on 1 November 1981 under '
         'Prime Minister Vere Bird.', '安提瓜和巴布达于1981年11月1日在维尔·伯德总理治下独立。'),
        (KN, 'Independence of Saint Kitts and Nevis', '圣基茨和尼维斯独立', 1983, 9, 19, 'Saint Christopher and Nevis became independent on 19 September 1983 '
         'under Prime Minister Kennedy Simmonds.', '圣克里斯托弗和尼维斯于1983年9月19日在肯尼迪·西蒙兹总理治下独立。')]:
    ev(en, zh, 'evt.independence', y, y, [(pid_, 'party', ST_), (GBR, 'party', '')], nen, nzh, SRC[pid_], start_month=m, start_day=dd)
ev('Black Power Revolution', '黑人权力革命', 'evt.revolt', 1970, 1970, [(TT1, 'party', '')],
   'Black Power marches from February 1970 led to a state of emergency and an army mutiny at Teteron (21 April 1970), put down within days.',
   '1970年2月起之黑人权力游行导致紧急状态与特特伦军队哗变（1970年4月21日），数日内平息。', SRC[TT1], wikidata='Q4921497')
ev('Republican constitution of Trinidad and Tobago', '特立尼达和多巴哥共和宪法', 'evt.constitution', 1976, 1976, [(TT1, 'party', EN_), (TT2, 'party', ST_)],
   'The constitution of 1976 made Trinidad and Tobago a republic on 1 August 1976; Governor-General Ellis Clarke became president.',
   '1976年宪法使特立尼达和多巴哥于1976年8月1日成为共和国；总督埃利斯·克拉克成为总统。', SRC[TT2], start_month=8, start_day=1)
ev('Barbados becomes a republic', '巴巴多斯改行共和', 'evt.constitution', 2021, 2021, [(BB1, 'party', EN_), (BB2, 'party', ST_)],
   'Barbados became a parliamentary republic on 30 November 2021, with Sandra Mason, the last governor-general, as its first president.',
   '巴巴多斯于2021年11月30日成为议会共和国，末任总督桑德拉·梅森为首任总统。', SRC[BB2], start_month=11, start_day=30)
ev('Grenada Revolution', '格林纳达革命', 'evt.revolution', 1979, 1979, [(GD, 'party', PH_)],
   'The New JEWEL Movement seized the radio station and the barracks on 13 March 1979 while Gairy was abroad and proclaimed the People\'s '
   'Revolutionary Government.', '1979年3月13日新宝石运动趁盖里出国夺取电台与兵营，宣布成立人民革命政府。', SRC[GD], start_month=3, start_day=13)
ev('United States invasion of Grenada', '美国入侵格林纳达', 'evt.invasion', 1983, 1983, [(GD, 'party', PH_), (USA, 'party', '')],
   'US and Caribbean forces landed on 25 October 1983, six days after Bishop\'s killing, and removed the Revolutionary Military Council.',
   '毕晓普遇害六日后，美国与加勒比部队于1983年10月25日登陆，推翻革命军事委员会。', SRC[GD], start_month=10, start_day=25, wikidata='Q501866')
ev('Jamaat al Muslimeen coup attempt', '穆斯林协会政变未遂', 'evt.coup', 1990, 1990, [(TT2, 'party', '')],
   'The Jamaat al Muslimeen stormed Parliament and the state television on 27 July 1990 and held Prime Minister Robinson hostage until 1 August.',
   '穆斯林协会于1990年7月27日攻占议会与国家电视台，扣押罗宾逊总理至8月1日。', SRC[TT2], start_month=7, start_day=27, wikidata='Q6127215')
ev('Operation Red Dog', '红狗行动', 'evt.coup', 1981, 1981, [(DM, 'affected', '')],
   'A plot by American and Canadian mercenaries to restore Patrick John was stopped in New Orleans in April 1981.', '美加雇佣兵图谋扶帕特里克·约翰复位，1981年4月于新奥尔良被阻止。',
   SRC[DM], wikidata='Q2743454')
for pid_, en, zh, y, nen, nzh, q, mark in [
        (TT2, '1986 Trinidad and Tobago general election', '1986年特立尼达和多巴哥大选', 1986, 'The NAR won 33 of 36 seats on 15 December 1986, ending thirty '
         'years of PNM government.', '1986年12月15日全国重建联盟赢得36席中之33席，结束人民民族运动三十年之执政。', 'Q16976134', PH_),
        (TT2, '2015 Trinidad and Tobago general election', '2015年特立尼达和多巴哥大选', 2015, 'The PNM won 23 of 41 seats on 7 September 2015.',
         '2015年9月7日人民民族运动赢得41席中之23席。', 'Q20648308', PH_),
        (TT2, '2025 Trinidad and Tobago general election', '2025年特立尼达和多巴哥大选', 2025, 'The UNC won 26 of 41 seats on 28 April 2025.',
         '2025年4月28日联合民族大会党赢得41席中之26席。', 'Q108239356', PH_),
        (BB1, '1976 Barbadian general election', '1976年巴巴多斯大选', 1976, 'The BLP won 17 of 24 seats on 2 September 1976, returning to power for the first '
         'time since 1961.', '1976年9月2日巴巴多斯工党赢得24席中之17席，为1961年以来首次执政。', 'Q4858572', PH_),
        (BB1, '1986 Barbadian general election', '1986年巴巴多斯大选', 1986, 'The DLP won 24 of 27 seats on 28 May 1986.', '1986年5月28日民主工党赢得27席中之24席。',
         'Q4858574', PH_),
        (BB1, '1994 Barbadian general election', '1994年巴巴多斯大选', 1994, 'The BLP won 19 of 28 seats in the early election of 6 September 1994.',
         '1994年9月6日提前大选中巴巴多斯工党赢得28席中之19席。', 'Q4858576', PH_),
        (BB1, '2008 Barbadian general election', '2008年巴巴多斯大选', 2008, 'The DLP won on 15 January 2008; the referendum on a republic planned with it was '
         'postponed.', '2008年1月15日民主工党获胜；原定同时举行之共和公投延期。', 'Q4026809', PH_),
        (BB1, '2018 Barbadian general election', '2018年巴巴多斯大选', 2018, 'The BLP won all 30 seats on 24 May 2018.', '2018年5月24日巴巴多斯工党囊括全部30席。',
         'Q46994649', PH_),
        (BB2, '2022 Barbadian general election', '2022年巴巴多斯大选', 2022, 'The BLP won all 30 seats again on 19 January 2022, the first election of the '
         'republic.', '2022年1月19日巴巴多斯工党再度囊括全部30席，为共和国首次大选。', 'Q84076952', ''),
        (BB2, '2026 Barbadian general election', '2026年巴巴多斯大选', 2026, 'The BLP won all 30 seats for the third time on 11 February 2026.',
         '2026年2月11日巴巴多斯工党第三次囊括全部30席。', 'Q113127355', ''),
        (GD, '1984 Grenadian general election', '1984年格林纳达大选', 1984, 'The New National Party won 14 of 15 seats on 3 December 1984, the first election '
         'after the invasion.', '1984年12月3日新民族党赢得15席中之14席，为入侵后首次大选。', 'Q5607420', PH_),
        (GD, '1995 Grenadian general election', '1995年格林纳达大选', 1995, 'The NNP won 8 of 15 seats on 20 June 1995.', '1995年6月20日新民族党赢得15席中之8席。',
         'Q5607422', PH_),
        (GD, '2008 Grenadian general election', '2008年格林纳达大选', 2008, 'The NDC won 11 of 15 seats on 8 July 2008.', '2008年7月8日全国民主大会党赢得15席中之11席。',
         'Q3386775', PH_),
        (GD, '2026 Grenadian general election', '2026年格林纳达大选', 2026, 'The NDC won 14 of 15 seats on 5 November 2026, its first consecutive victory.',
         '2026年11月5日全国民主大会党赢得15席中之14席，为其首次连胜。', 'Q115632342', ''),
        (DM, '1980 Dominican general election', '1980年多米尼克大选', 1980, 'The Dominica Freedom Party won 17 of 21 seats on 21 July 1980.',
         '1980年7月21日多米尼克自由党赢得21席中之17席。', 'Q5290871', PH_),
        (DM, '1995 Dominican general election', '1995年多米尼克大选', 1995, 'The United Workers\' Party won 11 of 21 seats on 12 June 1995.',
         '1995年6月12日联合工人党赢得21席中之11席。', 'Q5290874', PH_),
        (DM, '2000 Dominican general election', '2000年多米尼克大选', 2000, 'Labour under Rosie Douglas won on 31 January 2000.', '2000年1月31日罗西·道格拉斯领导之工党获胜。',
         'Q5290875', PH_),
        (LC, '1982 Saint Lucian general election', '1982年圣卢西亚大选', 1982, 'The UWP won 14 of 17 seats on 3 May 1982.', '1982年5月3日联合工人党赢得17席中之14席。',
         'Q7401727', PH_),
        (LC, '1997 Saint Lucian general election', '1997年圣卢西亚大选', 1997, 'The SLP won 16 of 17 seats on 23 May 1997.', '1997年5月23日工党赢得17席中之16席。',
         'Q7401729', PH_),
        (LC, '2006 Saint Lucian general election', '2006年圣卢西亚大选', 2006, 'The UWP returned to power under Compton on 11 December 2006.',
         '2006年12月11日联合工人党在康普顿领导下重新执政。', 'Q7401732', PH_),
        (VC, '1984 Vincentian general election', '1984年圣文森特大选', 1984, 'The NDP won 9 of 13 seats on 25 July 1984.', '1984年7月25日新民主党赢得13席中之9席。',
         'Q7932164', PH_),
        (VC, '2001 Vincentian general election', '2001年圣文森特大选', 2001, 'The ULP won a landslide on 28 March 2001.', '2001年3月28日团结工党大胜。', 'Q7932169', PH_),
        (VC, '2025 Vincentian general election', '2025年圣文森特大选', 2025, 'The NDP defeated the ULP on 27 November 2025, ending Gonsalves\'s 24 years.',
         '2025年11月27日新民主党击败团结工党，结束冈萨尔维斯二十四年之执政。', 'Q103768254', PH_),
        (AG, '2004 Antiguan general election', '2004年安提瓜大选', 2004, 'The UPP defeated the Labour Party on 23 March 2004.', '2004年3月23日联合进步党击败工党。',
         'Q4774835', PH_),
        (AG, '2014 Antiguan general election', '2014年安提瓜大选', 2014, 'The ABLP under Gaston Browne won 14 of 17 seats on 12 June 2014.',
         '2014年6月12日加斯顿·布朗领导之工党赢得17席中之14席。', 'Q15975904', PH_),
        (AG, '2026 Antiguan general election', '2026年安提瓜大选', 2026, 'The ABLP won 15 of 17 seats on 30 April 2026, a fourth consecutive term.',
         '2026年4月30日工党赢得17席中之15席，第四次连任。', 'Q133860767', ''),
        (KN, '1995 Saint Kitts and Nevis general election', '1995年圣基茨和尼维斯大选', 1995, 'Labour won 7 of 11 elected seats on 3 July 1995.',
         '1995年7月3日工党赢得11个民选议席中之7席。', 'Q7401618', PH_),
        (KN, '2015 Saint Kitts and Nevis general election', '2015年圣基茨和尼维斯大选', 2015, 'Team Unity defeated Douglas\'s Labour government on 16 February '
         '2015.', '2015年2月16日团结队击败道格拉斯之工党政府。', 'Q19341266', PH_)]:
    ev(en, zh, 'evt.election', y, y, [(pid_, 'party', mark)], nen, nzh, SRC[pid_], wikidata=q)
for links, en, zh, typ, y, nen, nzh, q, src in [
        ([(DM, 'affected', '')], 'Hurricane David', '戴维飓风', 'evt.natural_disaster', 1979, 'The category 5 hurricane struck Dominica on 29 August 1979, '
         'killing 56 and leaving most of the population homeless.', '五级飓风于1979年8月29日袭击多米尼克，56人遇难，多数居民无家可归。', 'Q3048258', SRC[DM]),
        ([(GD, 'affected', '')], 'Hurricane Ivan', '伊万飓风', 'evt.natural_disaster', 2004, 'The hurricane struck Grenada on 7 September 2004, damaging '
         'most of its buildings.', '飓风于2004年9月7日袭击格林纳达，损毁大部分建筑。', 'Q933067', SRC[GD]),
        ([(DM, 'affected', '')], 'Hurricane Maria', '玛丽亚飓风', 'evt.natural_disaster', 2017, 'The category 5 hurricane devastated Dominica on 18 '
         'September 2017.', '五级飓风于2017年9月18日重创多米尼克。', 'Q40178187', SRC[DM]),
        ([(AG, 'affected', '')], 'Hurricane Irma', '艾尔玛飓风', 'evt.natural_disaster', 2017, 'The category 5 hurricane destroyed most buildings on Barbuda '
         'on 6 September 2017; the island was evacuated.', '五级飓风于2017年9月6日摧毁巴布达大部分建筑；全岛撤离。', 'Q38685186', SRC[AG]),
        ([(VC, 'affected', '')], '2021 eruption of La Soufrière', '2021年苏弗里耶尔火山喷发', 'evt.natural_disaster', 2021, 'The volcano erupted '
         'explosively from 9 April 2021; the north of Saint Vincent was evacuated.', '火山自2021年4月9日起爆发性喷发；圣文森特北部撤离。', 'Q106484310', SRC[VC]),
        ([(GD, 'affected', ''), (VC, 'affected', '')], 'Hurricane Beryl', '贝丽尔飓风', 'evt.natural_disaster', 2024, 'The category 4 hurricane struck '
         'Carriacou and Union Island on 1 July 2024.', '四级飓风于2024年7月1日袭击卡里亚库岛与联合岛。', 'Q126934177', SRC[GD]),
        ([(VC, 'party', '')], '2009 Vincentian constitutional referendum', '2009年圣文森特宪法公投', 'evt.election', 2009, 'A republican constitution '
         'was rejected by 55.6% on 25 November 2009.', '共和宪法于2009年11月25日以55.6%反对票被否决。', 'Q586558', SRC[VC]),
        ([(KN, 'party', '')], '1998 Nevis independence referendum', '1998年尼维斯独立公投', 'evt.election', 1998, 'Nevis voted 62% for secession on '
         '10 August 1998, short of the two thirds required.', '1998年8月10日尼维斯以62%赞成分离，未达所需三分之二。', 'Q16999238', SRC[KN])]:
    ev(en, zh, typ, y, y, links, nen, nzh, src, wikidata=q)

ev('Anguilla secession referendum of 1967', '1967年安圭拉分离公投', 'evt.election', 1967, 1967, [(AI, 'party', ST_)],
   'After the Saint Kitts police were expelled on 30 May 1967 (Anguilla Day), Anguillans voted 1,813 to 5 on 11 July 1967 to secede from the '
   'associated state; independence was proclaimed the next day.', '1967年5月30日（安圭拉日）驱逐圣基茨警察后，安圭拉人于1967年7月11日以1,813对5票表决脱离联系邦；次日宣布独立。',
   SRC[AI], start_month=7, start_day=11)
ev('Anguilla referendum of 1969', '1969年安圭拉公投', 'evt.election', 1969, 1969, [(AI, 'party', PH_)],
   'On 6 February 1969 Anguillans voted 1,739 to 4 against association with Saint Kitts; Webster proclaimed a republic.',
   '1969年2月6日安圭拉人以1,739对4票反对与圣基茨联系；韦伯斯特宣布共和国。', SRC[AI], start_month=2, start_day=6)
ev('Operation Sheepskin', '羊皮行动', 'evt.invasion', 1969, 1969, [(AI, 'party', EN_), (GBR, 'party', '')],
   'About 300 British paratroops and 40 London policemen landed unopposed on 19 March 1969 and restored British rule; a commissioner governed the '
   'island thereafter.', '约三百名英国伞兵与四十名伦敦警察于1969年3月19日未遇抵抗登陆，恢复英国统治；此后由专员治理该岛。', SRC[AI], start_month=3,
   start_day=19, wikidata='Q107418633')

# ------------------------------------------------------------------ 9. relations
d.add_relation(AI, GBR, 'split_from', start=1967, certainty=DP, source=SRC[AI], note_en='Secession of Anguilla from the associated state of '
               'Saint Christopher-Nevis-Anguilla (July 1967), a British protectorate (A0882)', note_zh='安圭拉脱离英国保护下之圣克里斯托弗—尼维斯—安圭拉联系邦（1967年7月；A0882）')
d.add_relation(AI, GBR, 'merged_into', start=1969, certainty=CT, source=SRC[AI], note_en='British rule restored by Operation Sheepskin (19 March 1969)',
               note_zh='羊皮行动恢复英国统治（1969年3月19日）')
for pid_, y, en, zh in [(TT1, 1962, 'Independence of Trinidad and Tobago (31 August 1962)', '特立尼达和多巴哥独立（1962年8月31日）'),
                        (BB1, 1966, 'Independence of Barbados (30 November 1966)', '巴巴多斯独立（1966年11月30日）'),
                        (GD, 1974, 'Independence of Grenada (7 February 1974)', '格林纳达独立（1974年2月7日）'),
                        (DM, 1978, 'Independence of Dominica (3 November 1978)', '多米尼克独立（1978年11月3日）'),
                        (LC, 1979, 'Independence of Saint Lucia (22 February 1979)', '圣卢西亚独立（1979年2月22日）'),
                        (VC, 1979, 'Independence of Saint Vincent and the Grenadines (27 October 1979)', '圣文森特和格林纳丁斯独立（1979年10月27日）'),
                        (AG, 1981, 'Independence of Antigua and Barbuda (1 November 1981)', '安提瓜和巴布达独立（1981年11月1日）'),
                        (KN, 1983, 'Independence of Saint Kitts and Nevis (19 September 1983)', '圣基茨和尼维斯独立（1983年9月19日）')]:
    d.add_relation(pid_, GBR, 'split_from', start=y, certainty=CT, source=SRC[pid_], note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. records (exclusions.csv): D1 a, R2 a (D2 b: the republic added above)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S355)', reason_zh=rzh + '（S355）'))
X('Black Caribs (Garifuna) of Saint Vincent under their chiefs (c. 1700 – 1797)', '圣文森特黑加勒比人（加里富纳人）诸首领治下（约1700—1797年）', 1700, 1797, CA, XA,
  'non_polity', VC, X2(W, TSW, WWS, IX3),
  'Tested under I1, the Oceania reading (S147 R1 a; S352 C013; S355 D1 a): a people is a polity under one paramount over several districts through '
  'subordinate chiefs for about 25 years, or a standing common government. The Black Caribs, of African and Kalinago descent, held the windward '
  'half of Saint Vincent, a neutral island to 1763; WorldStatesmen lists "principal chiefs" (Tourouya before 1748 to after 1762, Chatoyer before '
  '1768 to 1795, Duvallé 1795–1796), and enwiki says the war of 1769–1773 was led "primarily" by Chatoyer. But the Garinagu "were led by chiefs, '
  'each associated with a community or district"; the treaty of 17 February 1773 was signed by some 28 chiefs from eleven districts, Jean Baptiste '
  'first, with Chatoyer "not the most senior chief" and several leading chiefs absent (West India Committee, 2024); Chatoyer was chief of Grand '
  'Sable, "recognised as the Paramount Chief" only late, and in 1795 shared the island\'s command with his brother Duvallé. Chiefs of districts '
  'who acted together in war, without a standing paramount or common government: not a polity. The treaty (article 2) also made them acknowledge '
  'George III as "rightful sovereign" of the island, so under S345 R3 a any polity would have ended by 1773. The Second Carib War (1795–1796) '
  'ended with the deportation of about 5,000 to Baliceaux and Roatán (1797); the Garifuna of Central America go to G19. Under D1 b the Black '
  'Caribs would be added c. 1748–1773, disputed',
  '依I1之大洋洲解读检验（S147 R1 a；S352 C013；S355 D1 a）：一民族须有一位最高首领经下属首领统辖数区约二十五年，或有常设之共同政府，方为政体。黑加勒比人为非洲人与卡利纳戈人之后裔，据有圣文森特'
  '向风之半，该岛1763年前为中立岛；WorldStatesmen列有“首要首领”（图鲁亚，1748年前至1762年后；沙托耶，1768年前至1795年；杜瓦莱，1795—1796年），英文维基称1769—1773年战争“主要”由沙托耶'
  '领导。然加里纳古人“由诸首领领导，各与一社区或地区相关”；1773年2月17日条约由来自十一个地区之约二十八名首领签署，让·巴蒂斯特居首，沙托耶“并非最资深之首领”，数名重要首领缺席（西印度'
  '委员会，2024年）；沙托耶为大沙地首领，晚年始“被认作最高首领”，1795年与其弟杜瓦莱分掌全岛之指挥。各区首领战时联合，无常设之最高首领或共同政府：非政体。条约（第2条）亦使其承认乔治三世为'
  '该岛“合法君主”，故依S345 R3 a，任何政体至迟于1773年终止。第二次加勒比战争（1795—1796年）以约五千人被流放至巴利索岛与罗阿坦岛告终（1797年）；中美洲之加里富纳人归G19。依D1 b，黑加勒比人'
  '将作为约1748—1773年之政体新增，可信度有争议')
X('French revolutionary regimes in the Lesser Antilles (1794 – 1798)', '小安的列斯之法国革命政权（1794—1798年）', 1794, 1798, XA, XA, 'i1', FR1,
  X2(W, TSW, WWS, COW),
  'Recorded under R2 a (S352 C014; standards v1.65): a regime that declares itself part of the metropole\'s state is not a polity. Victor Hugues, '
  'commissioner of the Convention, retook Guadeloupe from the British (1794), applied the abolition of slavery and ran the island and its '
  'privateers until his recall (1798); Julien Fédon held the interior of Grenada from 2 March 1795 to 19 June 1796 under Hugues\'s commission, in '
  'the name of the French Republic (enwiki: its stated purpose "to create a black republic"), but never took St. George\'s; the "brigands" of '
  'Saint Lucia held the island for the Republic in 1795–1796 and the hills to 1797; the Black Caribs\' war of 1795–1796 was fought with French '
  'support (X1566). Each acted for France, which counts them with its colonies (A0884, A0867, A0869); the black officers who governed Guadeloupe '
  'in 1801–1802 (Pélage, Delgrès) did so in France\'s name too',
  '依R2 a记录（S352 C014；标准v1.65）：自称属于宗主国之政权非政体。国民公会特派员维克托·于格自英国人手中收复瓜德罗普（1794年），推行废奴，治理该岛及其私掠船至被召回（1798年）；朱利安·费东'
  '奉于格之委任，以法兰西共和国名义自1795年3月2日至1796年6月19日据有格林纳达内陆（英文维基：其宣称目的“建立黑人共和国”），然始终未取圣乔治；圣卢西亚之“匪徒”于1795—1796年为共和国据有该岛，'
  '据山区至1797年；黑加勒比人1795—1796年之战得法国支援（X1566）。各为法国行事，法国将之计入其殖民地（A0884、A0867、A0869）；1801—1802年治理瓜德罗普之黑人军官（佩拉热、德尔格雷斯）亦以法国名义'
  '行事')

# ------------------------------------------------------------------ 11. administrations (W10; S352 C005, C017, C023; D7 a, D8 a, D9 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA if k.get('end', '') != '' else '')
    k['note_en'] = 'W10 (S355; D9 a): ' + k['note_en']
    k['note_zh'] = 'W10（S355；D9 a）：' + k['note_zh']
    AD.append(d.add_administration(**k))
BR = X2(ENG, CWE, GBR)
FRALL = X2(FRK, FR1, FE1, FRB, FRJ, FR2, FE2, FR3, FR4, FR5)
STT, SBB, SWI, SLI, SCO = X2(W, TTW, TTS), X2(W, BBW, BBS), X2(W, WWW, WWS), X2(W, LIW, LIS), X2(W, COW)
for kw in [
    dict(name_en='Spanish Trinidad (1592–1797)', name_zh='西属特立尼达（1592—1797年）', type='colony', start=1592, end=1797, admin_polity_ids=CAS,
         present_day_codes='TTO', source=STT, note_en='settled from San José de Oruña (15 May 1592), claimed since 1498 and a province from 1521–1526, '
         'under Santo Domingo, New Granada and from 1777 the Captaincy General of Venezuela (A0826), opened to Catholic French settlers by the '
         'cédula of 1783; surrendered to Abercromby (18 February 1797).', note_zh='自圣何塞—德奥鲁尼亚定居（1592年5月15日），1498年起宣称、1521—1526年设省，先后隶属圣多明各、新格拉纳达及1777年'
         '起之委内瑞拉都督府（A0826），1783年敕令向天主教法国移民开放；向阿伯克龙比投降（1797年2月18日）。'),
    dict(name_en='British Trinidad (1797–1889)', name_zh='英属特立尼达（1797—1889年）', type='colony', start=1797, end=1889, admin_polity_ids=GBR,
         present_day_codes='TTO', source=STT, note_en='occupied 18 February 1797 and ceded by Spain at Amiens (27 March 1802); a crown colony without an '
         'assembly, emancipation (1834–1838) and Indian indenture from 1845; joined with Tobago on 1 January 1889 (A0864).', note_zh='1797年2月18日占领，依亚眠条约'
         '（1802年3月27日）由西班牙割让；无议会之直辖殖民地，解放奴隶（1834—1838年）与1845年起之印度契约劳工；1889年1月1日与多巴哥合并（A0864）。'),
    dict(name_en='Courland and Dutch Tobago (1654–1678)', name_zh='库尔兰与荷属多巴哥（1654—1678年）', type='colony', start=1654, end=1678,
         admin_polity_ids=X2(COU, NLR), present_day_codes='TTO', wikidata='Q2984269', source=STT, certainty=PB, note_en='the Duke of Courland\'s colony '
         '(New Courland, 1654–1659, with returns to 1689) beside the Dutch Lampsins colony (New Walcheren, 1654–1677; earlier Dutch posts from 1628); '
         'the French took the island in 1677–1678; neutral and largely abandoned from 1684 to 1763 (not entered).', note_zh='库尔兰公爵之殖民地（新库尔兰，1654—1659年，'
         '至1689年间屡有返回）与荷兰兰普辛斯殖民地（新瓦尔赫伦，1654—1677年；此前1628年起有荷兰据点）并存；法国于1677—1678年夺取该岛；1684—1763年为中立且大体荒弃（不录）。'),
    dict(name_en='British and French Tobago (1763–1889)', name_zh='英属与法属多巴哥（1763—1889年）', type='colony', start=1763, end=1889,
         admin_polity_ids=X2(GBR, FRK, FR1), present_day_codes='TTO', source=STT, note_en='ceded to Britain by the Treaty of Paris (10 February 1763) and '
         'part of the Southern Caribbee Islands; French 1781–1793 and 1802–1803; British from 1803 (confirmed 1814), in the Windward Islands '
         '1833–1889; joined to Trinidad (1889, A0864).', note_zh='依巴黎条约（1763年2月10日）割让英国，属南加勒比群岛；1781—1793年与1802—1803年属法国；1803年起属英国（1814年确认），1833—1889年属向风群岛；'
         '并入特立尼达（1889年，A0864）。'),
    dict(name_en='Colony of Trinidad and Tobago (1889–1962)', name_zh='特立尼达和多巴哥殖民地（1889—1962年）', type='colony', start=1889, end=1962,
         admin_polity_ids=GBR, present_day_codes='TTO', source=STT, note_en='from 1 January 1889 (Tobago a ward from 1899); the oil industry, the labour '
         'riots of 1937, semi-responsible government (1950) and self-government (1956), a province of the West Indies Federation (A0876), until '
         'independence (31 August 1962; P01186).', note_zh='1889年1月1日起（1899年起多巴哥为一区）；石油工业，1937年劳工骚乱，半责任政府（1950年）与自治（1956年），西印度联邦之省（A0876），至独立'
         '（1962年8月31日；P01186）。'),
    dict(name_en='English and British Barbados (1627–1966)', name_zh='英属巴巴多斯（1627—1966年）', type='colony', start=1627, end=1966, admin_polity_ids=BR,
         present_day_codes='BRB', source=SBB, note_en='settled 17 February 1627 under the Courteen syndicate and then the Earl of Carlisle\'s grant; the '
         'royalist resistance (1650–1652), the crown colony (1663) with its own assembly, the sugar and slave economy, Bussa\'s rising (1816; X1555), '
         'the seat of the Windward Islands (1833–1885), self-government (1954), the federation (A0876), until independence (30 November 1966; '
         'P01209).', note_zh='1627年2月17日由科蒂恩财团定居，继属卡莱尔伯爵之封授；保王党抵抗（1650—1652年），具自身议会之直辖殖民地（1663年），蔗糖与奴隶经济，布萨起事（1816年；X1555），'
         '向风群岛之驻地（1833—1885年），自治（1954年），联邦（A0876），至独立（1966年11月30日；P01209）。'),
    dict(name_en='French Grenada (1650–1762)', name_zh='法属格林纳达（1650—1762年）', type='colony', start=1650, end=1762, admin_polity_ids=FRK,
         present_day_codes='GRD', source=SWI, note_en='settled by du Parquet from Martinique (20 June 1650) after war with the Kalinago (Sauteurs, 1651), '
         'under the West India Company (1664–1674) and then the crown; taken by Britain (4 March 1762).', note_zh='迪帕凯自马提尼克定居（1650年6月20日），与卡利纳戈人交战（索特尔，1651年）后，'
         '属西印度公司（1664—1674年）继属王室；为英国所取（1762年3月4日）。'),
    dict(name_en='British Grenada (1762–1967)', name_zh='英属格林纳达（1762—1967年）', type='colony', start=1762, end=1967, admin_polity_ids=X2(GBR, FRK),
         present_day_codes='GRD', source=SWI, note_en='occupied 4 March 1762 and ceded 1763 (seat of the Southern Caribbee Islands); French 1779–1784; '
         'Fédon\'s rising (1795–1796; recorded i1, X1567); the Windward Islands (1833–1960, their capital from 1885); the federation (A0876); until '
         'associated statehood (3 March 1967; A0879).', note_zh='1762年3月4日占领，1763年割让（南加勒比群岛驻地）；1779—1784年属法国；费东起事（1795—1796年；录为i1，X1567）；向风群岛（1833—1960年，'
         '1885年起为其首府）；联邦（A0876）；至成为联系邦（1967年3月3日；A0879）。'),
    dict(name_en='British Dominica (1761–1967)', name_zh='英属多米尼克（1761—1967年）', type='colony', start=1761, end=1967, admin_polity_ids=X2(GBR, FRK),
         present_day_codes='DMA', source=SWI, note_en='left to the Kalinago by the treaties of 1660 and 1686 and neutral from 1748, with French settlers; '
         'occupied by Britain (6 June 1761) and ceded 1763; French 1778–1784; in the Leeward Islands (1832–1940) and the Windward Islands '
         '(1940–1960); the federation (A0876); until associated statehood (1 March 1967; A0878). The Kalinago are recorded with the island peoples '
         '(X1550).', note_zh='依1660年与1686年条约留予卡利纳戈人，1748年起为中立，有法国移民；英国占领（1761年6月6日），1763年割让；1778—1784年属法国；属背风群岛（1832—1940年）与向风群岛（1940—1960年）；'
         '联邦（A0876）；至成为联系邦（1967年3月1日；A0878）。卡利纳戈人与岛屿诸民族一并记录（X1550）。'),
    dict(name_en='French Saint Lucia (1650–1803)', name_zh='法属圣卢西亚（1650—1803年）', type='colony', start=1650, end=1803, admin_polity_ids=X2(FRK, FR1),
         present_day_codes='LCA', source=SWI, certainty=PB, note_en='a French colony from the 1640s (Rousselan, 1650), a dependency of Martinique, '
         'neutral 1723–1744 and 1748–1756 but French-settled, with British occupations (1762–1763, 1778–1784, 1794–1795, 1796–1802) and the Brigands\' '
         'War (recorded i1, X1567); restored to France (1802) and taken by Britain on 22 June 1803.', note_zh='1640年代起为法国殖民地（鲁斯朗，1650年），马提尼克之属地，1723—1744年与1748—1756年为中立'
         '然由法国人定居，其间英国多次占领（1762—1763、1778—1784、1794—1795、1796—1802年）及“匪徒战争”（录为i1，X1567）；归还法国（1802年），1803年6月22日为英国所取。'),
    dict(name_en='British Saint Lucia (1803–1967)', name_zh='英属圣卢西亚（1803—1967年）', type='colony', start=1803, end=1967, admin_polity_ids=GBR,
         present_day_codes='LCA', source=SWI, note_en='taken 22 June 1803 and confirmed by the Treaty of Paris (1814); in the Windward Islands '
         '(1838–1960); the federation (A0876); until associated statehood (1 March 1967; A0880).', note_zh='1803年6月22日夺取，依巴黎条约（1814年）确认；属向风群岛（1838—1960年）；联邦（A0876）；'
         '至成为联系邦（1967年3月1日；A0880）。'),
    dict(name_en='British Saint Vincent (1762–1969)', name_zh='英属圣文森特（1762—1969年）', type='colony', start=1762, end=1969, admin_polity_ids=X2(GBR, FRK),
         present_day_codes='VCT', source=SWI, note_en='neutral to 1762 with French settlers and the Black Caribs; occupied 26 February 1762 and ceded 1763; '
         'the Carib Wars and the treaty of 1773 (the Black Caribs recorded non_polity, X1566); French 1779–1784; the deportation of 1797; the Windward '
         'Islands (1833–1960); the federation (A0876); until associated statehood (27 October 1969; A0881).', note_zh='1762年前为中立，有法国移民与黑加勒比人；1762年2月26日占领，1763年割让；'
         '加勒比战争与1773年条约（黑加勒比人录为非政体，X1566）；1779—1784年属法国；1797年流放；向风群岛（1833—1960年）；联邦（A0876）；至成为联系邦（1969年10月27日；A0881）。'),
    dict(name_en='English and British Antigua (1632–1967)', name_zh='英属安提瓜（1632—1967年）', type='colony', start=1632, end=1967, admin_polity_ids=BR,
         present_day_codes='ATG', source=SLI, note_en='settled from Saint Kitts (1632), with Barbuda leased to the Codringtons (1685–1870); the seat of '
         'the Leeward Islands (1671–1816, 1832–1960); the federation (A0876); until associated statehood (27 February 1967; A0877).',
         note_zh='自圣基茨定居（1632年），巴布达租予科德林顿家族（1685—1870年）；背风群岛之驻地（1671—1816年、1832—1960年）；联邦（A0876）；至成为联系邦（1967年2月27日；A0877）。'),
    dict(name_en='English and British Saint Christopher and Nevis (1623–1967)', name_zh='英属圣克里斯托弗与尼维斯（1623—1967年）', type='colony', start=1623, end=1967,
         admin_polity_ids=BR, present_day_codes='KNA;AIA', source=SLI, note_en='the first English colony in the Caribbean (28 January 1623), sharing Saint '
         'Kitts with the French until 1702 (A0874), with Nevis (1628) and Anguilla (from 1650); French occupations (1666–1671, 1689–1690, 1782–1783); '
         'the Leeward Islands; the colony of Saint Christopher-Nevis-Anguilla (1882); the federation (A0876); until associated statehood (27 '
         'February 1967; A0882).', note_zh='加勒比首个英国殖民地（1623年1月28日），与法国人分治圣基茨至1702年（A0874），含尼维斯（1628年）与安圭拉（1650年起）；法国占领（1666—1671、1689—1690、'
         '1782—1783年）；背风群岛；圣克里斯托弗—尼维斯—安圭拉殖民地（1882年）；联邦（A0876）；至成为联系邦（1967年2月27日；A0882）。'),
    dict(name_en='French Saint-Christophe (1627–1702)', name_zh='法属圣克里斯托弗（1627—1702年）', type='colony', start=1627, end=1702, admin_polity_ids=X2(FRK, KHO),
         present_day_codes='KNA', source=SLI, note_en='the two ends of Saint Kitts under d\'Esnambuc and de Poincy (divided 13 May 1627), the base of the '
         'French Antilles; held by the Knights of Malta 1651–1665 (A0875); the whole island French 1666–1671 and 1689–1690; annexed by Britain (16 '
         'July 1702) and ceded at Utrecht (1713).', note_zh='圣基茨两端归德斯南布克与德普安西（1627年5月13日划分），为法属安的列斯之基地；1651—1665年属马耳他骑士团（A0875）；1666—1671年与1689—1690年'
         '全岛属法；英国吞并（1702年7月16日），依乌得勒支和约割让（1713年）。'),
    dict(name_en='Islands of the Knights of Malta in the Caribbean (1651–1665)', name_zh='马耳他骑士团之加勒比岛屿（1651—1665年）', type='colony', start=1651,
         end=1665, admin_polity_ids=X2(KHO, FRK), present_day_codes='KNA;BLM;MAF;VIR', source=X2(W, COW, SLI), note_en='de Poincy bought French Saint '
         'Kitts, Saint-Barthélemy, Saint-Martin and Saint Croix for the Order (1651), which ruled them in the name of Louis XIV until it sold them to '
         'the French West India Company (1665).', note_zh='德普安西为骑士团购得法属圣基茨、圣巴泰勒米、圣马丁与圣克罗伊（1651年），骑士团以路易十四名义统治，至售予法国西印度公司（1665年）。'),
    dict(name_en='West Indies Federation (1958–1962)', name_zh='西印度联邦（1958—1962年）', type='colony', start=1958, end=1962, admin_polity_ids=GBR,
         present_day_codes='ATG;BRB;DMA;GRD;JAM;KNA;LCA;VCT;TTO;MSR;AIA;CYM;TCA', wikidata='Q652560', source=X2(W, COW, TTS), note_en='a federation of ten '
         'British colonies (3 January 1958 – 31 May 1962) under Governor-General Lord Hailes and Prime Minister Grantley Adams, with its capital at Port '
         'of Spain; the United Kingdom kept defence and external affairs (X1552); dissolved after Jamaica\'s referendum (19 September 1961) and '
         'Trinidad\'s withdrawal. It overlaps the rows of its provinces, which kept their own governors.', note_zh='十个英国殖民地之联邦（1958年1月3日—1962年5月31日），总督黑尔斯勋爵，'
         '总理格兰特利·亚当斯，首都西班牙港；英国保留国防与外交（X1552）；牙买加公投（1961年9月19日）与特立尼达退出后解散。与其各省之行政区重叠，各省保留其总督。')]:
    ADM(**kw)
for nm, zh, s, e, cc, nen, nzh in [   # D8 a: the West Indies Associated States (X1553), type protectorate
        ('Antigua', '安提瓜', 1967, 1981, 'ATG', 'from 27 February 1967 to independence (1 November 1981; P01281)', '1967年2月27日至独立（1981年11月1日；P01281）'),
        ('Dominica', '多米尼克', 1967, 1978, 'DMA', 'from 1 March 1967 to independence (3 November 1978; P01270)', '1967年3月1日至独立（1978年11月3日；P01270）'),
        ('Grenada', '格林纳达', 1967, 1974, 'GRD', 'from 3 March 1967 to independence (7 February 1974; P01245)', '1967年3月3日至独立（1974年2月7日；P01245）'),
        ('Saint Lucia', '圣卢西亚', 1967, 1979, 'LCA', 'from 1 March 1967 to independence (22 February 1979; P01277)', '1967年3月1日至独立（1979年2月22日；P01277）'),
        ('Saint Vincent', '圣文森特', 1969, 1979, 'VCT', 'from 27 October 1969 to independence (27 October 1979; P01278)', '1969年10月27日至独立（1979年10月27日；P01278）'),
        ('Saint Christopher-Nevis-Anguilla', '圣克里斯托弗—尼维斯—安圭拉', 1967, 1983, 'KNA;AIA', 'from 27 February 1967 to independence (19 September 1983; '
         'P01284); Anguilla broke away in 1967 (the Republic of Anguilla, P02430) and was separated on 19 December 1980', '1967年2月27日至独立（1983年9月19日；P01284）；'
         '安圭拉于1967年脱离（安圭拉共和国，P02430），1980年12月19日分离')]:
    ADM(name_en=f'Associated State of {nm} ({s}–{e})', name_zh=f'{zh}联系邦（{s}—{e}年）', type='protectorate', start=s, end=e, admin_polity_ids=GBR,
        present_day_codes=cc, wikidata='Q7985529' if nm == 'Antigua' else '', source=X2(W, COW, SWI, SLI),
        note_en=f'D8 a: a West Indies Associated State under the West Indies Act 1967, self-governing with the United Kingdom responsible for defence and '
        f'external affairs (I2 T1, X1553), {nen}.', note_zh=f'D8 a：依《1967年西印度法》之西印度联系邦，内政自治，英国负责国防与外交（I2 T1，X1553），{nzh}。')
for kw in [
    dict(name_en='French Martinique (1635–)', name_zh='法属马提尼克（1635年—）', type='colony', start=1635, end='', admin_polity_ids=FRALL, present_day_codes='MTQ',
         wikidata='Q17054', source=SCO, note_en='settled by d\'Esnambuc (1 September 1635) for the Company of the American Islands, proprietary under du '
         'Parquet (1650–1658), crown from 1674; British occupations 1762–1763, 1794–1802 and 1809–1814; an overseas department from 1946 and a single '
         'territorial collectivity from 2016, part of France to the present.', note_zh='德斯南布克为美洲群岛公司定居（1635年9月1日），迪帕凯之业主殖民地（1650—1658年），1674年起属王室；英国占领'
         '1762—1763、1794—1802与1809—1814年；1946年起为海外省，2016年起为单一领土集体，至今属法国。'),
    dict(name_en='French Guadeloupe (1635–)', name_zh='法属瓜德罗普（1635年—）', type='colony', start=1635, end='', admin_polity_ids=FRALL, present_day_codes='GLP;BLM',
         wikidata='Q17012', source=SCO, note_en='settled 1635 under L\'Olive and du Plessis, crown from 1674; British occupations 1759–1763, 1794 and '
         '1810–1816 (ceded to Sweden on paper, 1813–1814); Hugues\'s revolutionary regime (1794–1798; recorded i1, X1567) and the restoration of '
         'slavery after Matouba (1802); an overseas department from 1946; Saint-Barthélemy part of it after its Swedish years (A0412) until 2007.',
         note_zh='1635年由洛利夫与迪普莱西定居，1674年起属王室；英国占领1759—1763、1794与1810—1816年（1813—1814年名义上割让瑞典）；于格之革命政权（1794—1798年；录为i1，X1567）与马图巴之役后'
         '恢复奴隶制（1802年）；1946年起为海外省；圣巴泰勒米于其瑞典时期（A0412）后至2007年属之。'),
    dict(name_en='French Saint-Martin (1648–)', name_zh='法属圣马丁（1648年—）', type='colony', start=1648, end='', admin_polity_ids=FRALL, present_day_codes='MAF',
         wikidata='Q126125', source=SCO, note_en='the northern part of Saint Martin under the Treaty of Concordia (1648), the border changing sixteen '
         'times to 1816; held by the Knights 1651–1665 (A0875); part of Guadeloupe until it became an overseas collectivity (2007).',
         note_zh='依协和条约（1648年）分得圣马丁岛北部，至1816年边界变动十六次；1651—1665年属骑士团（A0875）；属瓜德罗普，至2007年成为海外集体。'),
    dict(name_en='Montserrat (1632–)', name_zh='蒙特塞拉特（1632年—）', type='colony', start=1632, end='', admin_polity_ids=BR, present_day_codes='MSR',
         wikidata='Q13353', source=SCO, note_en='settled by Irish Catholics from Saint Kitts (1632); French occupations 1667 and 1782–1783; the Leeward '
         'Islands (1871–1958) and the federation (A0876); a British Overseas Territory to the present, its capital Plymouth destroyed by the volcano '
         '(1995–1997).', note_zh='自圣基茨来之爱尔兰天主教徒定居（1632年）；法国占领1667年与1782—1783年；背风群岛（1871—1958年）与联邦（A0876）；至今为英国海外领土，首府普利茅斯毁于火山（1995—1997年）。'),
    dict(name_en='Anguilla (1650–)', name_zh='安圭拉（1650年—）', type='colony', start=1650, end='', admin_polity_ids=BR, present_day_codes='AIA', wikidata='Q25228',
         source=SLI, note_en='settled from Saint Kitts (1650), formally joined to it (1724) and part of Saint Christopher-Nevis-Anguilla (1882) and the '
         'associated state (A0882); the Republic of Anguilla (1967–1969; P02430, D2 b); British commissioners from 19 March 1969 and a separate '
         'dependency from 19 December 1980, a British Overseas Territory to the present.', note_zh='自圣基茨定居（1650年），正式并入之（1724年），属圣克里斯托弗—尼维斯—安圭拉（1882年）与联系邦（A0882）；'
         '安圭拉共和国（1967—1969年；P02430，D2 b）；1969年3月19日起英国专员治理，1980年12月19日起为单独属地，至今为英国海外领土。'),
    dict(name_en='British Virgin Islands (1672–)', name_zh='英属维尔京群岛（1672年—）', type='colony', start=1672, end='', admin_polity_ids=X2(ENG, GBR), present_day_codes='VGB',
         wikidata='Q25305', source=SCO, note_en='Tortola taken from the Dutch by Burt (by 13 July 1672) and kept after 1674; in the Leeward Islands until '
         '1956, then a separate colony outside the federation; a British Overseas Territory to the present.', note_zh='伯特自荷兰人手中夺取托托拉岛（1672年7月13日前），1674年后保留；'
         '属背风群岛至1956年，此后为联邦以外之单独殖民地；至今为英国海外领土。'),
    dict(name_en='Cayman Islands (1670–)', name_zh='开曼群岛（1670年—）', type='colony', start=1670, end='', admin_polity_ids=X2(ENG, GBR), present_day_codes='CYM',
         wikidata='Q5785', source=SCO, note_en='English with Jamaica by the Treaty of Madrid (1670), settled from Jamaica and governed as its dependency '
         '(A0858) with a local assembly; a separate colony from 1962; a British Overseas Territory to the present.', note_zh='依马德里条约（1670年）随牙买加归英国，自牙买加移民定居并作为其属地治理'
         '（A0858），有地方议会；1962年起为单独殖民地；至今为英国海外领土。'),
    dict(name_en='Turks and Caicos Islands (1766–)', name_zh='特克斯和凯科斯群岛（1766年—）', type='colony', start=1766, end='', admin_polity_ids=GBR,
         present_day_codes='TCA', wikidata='Q18221', source=SCO, certainty=PB, note_en='worked by Bermudian salt rakers from the 1680s; placed under the '
         'Bahamas (1766; A0859), a separate presidency (1848), a dependency of Jamaica (1873–1962), a colony with its own governor from 1973; a British '
         'Overseas Territory to the present.', note_zh='1680年代起百慕大盐工开采；划归巴哈马（1766年；A0859），单独辖区（1848年），牙买加之属地（1873—1962年），1973年起为设总督之殖民地；至今为英国海外领土。'),
    dict(name_en='Danish West Indies (1672–1917)', name_zh='丹属西印度群岛（1672—1917年）', type='colony', start=1672, end=1917, admin_polity_ids=DEN,
         present_day_codes='VIR', wikidata='Q829655', source=SCO, note_en='Saint Thomas settled by the Danish West India Company (25 May 1672), with the '
         'Brandenburg African Company\'s lease (1685–1735), Saint John (1718; the Akwamu rising of 1733–1734, X1555) and Saint Croix bought from France '
         '(1733; earlier the Knights\', A0875); a crown colony from 1754; British occupations 1801–1802 and 1807–1815; sold to the United States (31 '
         'March 1917).', note_zh='丹麦西印度公司定居圣托马斯（1672年5月25日），勃兰登堡非洲公司租借（1685—1735年），圣约翰（1718年；1733—1734年阿夸穆起事，X1555）与自法国购得之圣克罗伊（1733年；'
         '此前属骑士团，A0875）；1754年起为直辖殖民地；英国占领1801—1802与1807—1815年；售予美国（1917年3月31日）。'),
    dict(name_en='United States Virgin Islands (1917–)', name_zh='美属维尔京群岛（1917年—）', type='colony', start=1917, end='', admin_polity_ids=USA,
         present_day_codes='VIR', wikidata='Q11703', source=SCO, note_en='bought from Denmark (31 March 1917), under naval governors to 1931, an '
         'unincorporated territory with citizenship (1927) and elected governors (1970) to the present.', note_zh='自丹麦购得（1917年3月31日），海军总督治理至1931年，至今为非建制领土，具公民身份'
         '（1927年）与民选总督（1970年）。'),
    dict(name_en='Dutch Curaçao and the Dutch Windward Islands (1634–1954)', name_zh='荷属库拉索与荷属向风群岛（1634—1954年）', type='colony', start=1634,
         end=1954, admin_polity_ids=X2(NLR, BAT, NLK), present_day_codes='CUW;ABW;BES;SXM', wikidata='Q1953333', source=SCO, note_en='Curaçao taken by the '
         'West India Company (1634) with Bonaire and Aruba, and the windward islands of Sint Eustatius (1636), Saba (1640) and Sint Maarten (1648); '
         'British occupations 1800–1803 and 1807–1816; governed with Suriname 1828–1845, then the colony of Curaçao and Dependencies to 1954 '
         '(the Territory of Curaçao from 1936, the Netherlands Antilles from 1948).', note_zh='西印度公司夺取库拉索（1634年），连同博奈尔与阿鲁巴，及向风之圣尤斯特歇斯（1636年）、萨巴（1640年）'
         '与圣马丁（1648年）；英国占领1800—1803与1807—1816年；1828—1845年与苏里南合治，此后为库拉索及属地殖民地至1954年（1936年起称库拉索领地，1948年起称荷属安的列斯）。'),
    dict(name_en='Netherlands Antilles (1954–2010)', name_zh='荷属安的列斯（1954—2010年）', type='colony', start=1954, end=2010, admin_polity_ids=NLK,
         present_day_codes='CUW;ABW;BES;SXM', wikidata='Q25227', source=SCO, note_en='a constituent country of the Kingdom under the Charter of 15 '
         'December 1954, the Kingdom keeping defence and foreign affairs (X1552); Aruba left it in 1986 (A0895); dissolved on 10 October 2010.',
         note_zh='依1954年12月15日宪章为王国之构成国，王国保留国防与外交（X1552）；阿鲁巴于1986年脱离（A0895）；2010年10月10日解散。'),
    dict(name_en='Aruba (1986–)', name_zh='阿鲁巴（1986年—）', type='colony', start=1986, end='', admin_polity_ids=NLK, present_day_codes='ABW', wikidata='Q21203',
         source=SCO, note_en='a constituent country of the Kingdom of the Netherlands from 1 January 1986 (status aparte), the Kingdom keeping defence '
         'and foreign affairs (X1552).', note_zh='1986年1月1日起为荷兰王国之构成国（单独地位），王国保留国防与外交（X1552）。'),
    dict(name_en='Curaçao, Sint Maarten and the Caribbean Netherlands (2010–)', name_zh='库拉索、荷属圣马丁与荷兰加勒比区（2010年—）', type='colony', start=2010,
         end='', admin_polity_ids=NLK, present_day_codes='CUW;SXM;BES', source=SCO, note_en='from 10 October 2010 Curaçao and Sint Maarten constituent '
         'countries of the Kingdom and Bonaire, Sint Eustatius and Saba special municipalities of the Netherlands (X1552).', note_zh='2010年10月10日起库拉索与荷属圣马丁为王国之构成国，'
         '博奈尔、圣尤斯特歇斯与萨巴为荷兰之特别市（X1552）。')]:
    ADM(**kw)

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S352)
for pid_, name, rel_, q, nen, nzh in [
        (TT1, 'Republic of Trinidad and Tobago', 'part', 'Q754', 'The layer\'s polygons 1963–1975 are this polity (6.1 thousand km²; date_check: start +1)',
         '图层1963—1975年多边形为本政体（6.1千平方公里；date_check：起始+1）'),
        (TT2, 'Republic of Trinidad and Tobago', 'part', 'Q754', 'The layer\'s polygons 1976–2024 are this polity', '图层1976—2024年多边形为本政体'),
        (BB1, 'Barbados', 'part', 'Q244', 'The layer\'s polygons 1967–2020 are this polity (0.79 thousand km² with inshore waters; date_check: start +1)',
         '图层1967—2020年多边形为本政体（0.79千平方公里，含近岸水域；date_check：起始+1）'),
        (BB2, 'Barbados', 'part', 'Q244', 'The layer\'s polygons 2021–2024 are this polity', '图层2021—2024年多边形为本政体'),
        (GD, 'Grenada', 'same', 'Q769', 'Layer 1976–2024 (0.48 thousand km²; date_check: start +2)', '图层1976—2024年（0.48千平方公里；date_check：起始+2）'),
        (DM, 'Commonwealth of Dominica', 'same', 'Q784', 'Layer 1979–2024 (1.32 thousand km² with inshore waters; date_check: start +1)',
         '图层1979—2024年（1.32千平方公里，含近岸水域；date_check：起始+1）'),
        (LC, 'Saint Lucia', 'same', 'Q760', 'Layer 1979–2024 (0.79 thousand km²)', '图层1979—2024年（0.79千平方公里）'),
        (VC, 'Saint Vincent', 'same', 'Q757', 'Layer 1969–2024, from the associated state (date_check: start −10)', '图层1969—2024年，自联系邦起（date_check：起始−10）'),
        (AG, 'Antigua and Barbuda', 'same', 'Q781', 'Layer 1967–2024, from the associated state (date_check: start −14)', '图层1967—2024年，自联系邦起（date_check：起始−14）'),
        (KN, 'Saint Kitts', 'part', 'Q204989', 'The layer (1967–2024, 501 km², centred in the Virgin Islands) covers the associated state with Anguilla; '
         'its years from 1983 are this polity', '图层（1967—2024年，501平方公里，中心位于维尔京群岛）涵盖含安圭拉之联系邦；其1983年以后为本政体')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on enwiki "Flag of …" and the infoboxes
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (TT1, 1962, 1976, 'Flag of Trinidad and Tobago.svg', 'Flag of Trinidad and Tobago', '特立尼达和多巴哥国旗', CT, 'Designed by Carlisle Chang, adopted '
         'on 31 August 1962', '卡莱尔·张设计，1962年8月31日采用'),
        (TT2, 1976, '', 'Flag of Trinidad and Tobago.svg', 'Flag of Trinidad and Tobago', '特立尼达和多巴哥国旗', CT, 'Kept by the republic', '共和国沿用'),
        (BB1, 1966, 2021, 'Flag of Barbados.svg', 'Flag of Barbados', '巴巴多斯国旗', CT, 'The "Broken Trident", adopted on 30 November 1966',
         '“断三叉戟”旗，1966年11月30日采用'),
        (BB2, 2021, '', 'Flag of Barbados.svg', 'Flag of Barbados', '巴巴多斯国旗', CT, 'Kept by the republic', '共和国沿用'),
        (GD, 1974, '', 'Flag of Grenada.svg', 'Flag of Grenada', '格林纳达国旗', CT, 'Adopted at independence (7 February 1974) and kept by the PRG',
         '独立时采用（1974年2月7日），人民革命政府沿用'),
        (DM, 1978, 1981, 'Flag of Dominica (1978–1981).svg', 'Flag of Dominica', '多米尼克国旗', CT, 'The sisserou flag of Alwin Bully, adopted on 3 '
         'November 1978', '阿尔温·布利设计之帝王鹦鹉旗，1978年11月3日采用'),
        (DM, 1981, 1988, 'Flag of Dominica (1981–1988).svg', 'Flag of Dominica', '多米尼克国旗', CT, 'The small change of 1981', '1981年之小改'),
        (DM, 1988, 1990, 'Flag of Dominica (1988–1990).svg', 'Flag of Dominica', '多米尼克国旗', CT, 'The small change of 1988', '1988年之小改'),
        (DM, 1990, '', 'Flag of Dominica.svg', 'Flag of Dominica', '多米尼克国旗', CT, 'The flag as changed in 1990', '1990年改定之国旗'),
        (LC, 1979, '', 'Flag of Saint Lucia.svg', 'Flag of Saint Lucia', '圣卢西亚国旗', CT, 'Dunstan St Omer\'s flag of 1967 with the blue shade and '
         'triangles modified at independence (22 February 1979); the variant file dated 1979–2002 is not entered (no source dates a change of 2002)',
         '邓斯坦·圣奥梅尔1967年之旗，独立时（1979年2月22日）微调蓝色与三角形；标注1979—2002年之变体文件不录（无资料载2002年之改动）'),
        (VC, 1979, 1985, 'Flag of Saint Vincent and the Grenadines (1979-1985).svg', 'Flag of Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯国旗', CT,
         'Elaine Liverpool\'s flag with the arms on a breadfruit leaf, from independence', '伊莱恩·利物浦设计、面包果叶上饰国徽之旗，独立时起'),
        (VC, 1985, '', 'Flag of Saint Vincent and the Grenadines.svg', 'Flag of Saint Vincent and the Grenadines', '圣文森特和格林纳丁斯国旗', CT,
         'The three green diamonds, adopted on 12 October 1985', '三颗绿色菱形之旗，1985年10月12日采用'),
        (AG, 1981, '', 'Flag of Antigua and Barbuda.svg', 'Flag of Antigua and Barbuda', '安提瓜和巴布达国旗', CT, 'Adopted on 27 February 1967 and kept '
         'at independence', '1967年2月27日采用，独立时沿用'),
        (KN, 1983, '', 'Flag of Saint Kitts and Nevis.svg', 'Flag of Saint Kitts and Nevis', '圣基茨和尼维斯国旗', CT, 'First hoisted at midnight on 19 '
         'September 1983', '1983年9月19日午夜首次升起'),
        (AI, 1967, 1969, 'Flag of Anguilla (1967–1969).svg', 'Three Dolphins flag', '三海豚旗', PB, 'The dolphin flag of the independence period, '
         'unofficially adopted; it replaced the first, widely disliked flag (red, with two mermaids in a blue oval; Commons "Flag of Anguilla (1967).svg"), '
         'not entered as no source dates the change (enwiki "Flag of Anguilla")', '独立期间非正式采用之海豚旗；取代首面不受欢迎之旗（红底，蓝色椭圆内两条美人鱼；Commons“Flag of Anguilla '
         '(1967).svg”），因无资料载更替日期而不录（英文维基“Flag of Anguilla”）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official' if pid_ != AI else 'attested', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
SMALL = g('C', 'Small defence force.', '小规模国防军。')
NOARM = g('D', 'No armed forces; police and coast guard only.', '无武装部队；仅有警察与海岸警卫队。')
WEST = g('C', 'Westminster cabinet government with regular elections.', '定期选举之威斯敏斯特内阁制。')
PARLR = g('C', 'Parliamentary republic with regular elections.', '定期选举之议会共和制。')
BBSOC = g('B', 'Near-universal literacy; very high human development.', '识字率近乎普及；人类发展水平极高。')
TOUR = g('C', 'Tourism and services.', '旅游业与服务业。')
RT = {
  TT1: [CC(g('B', 'Oil and refining; the 1973 boom.', '石油与炼油；1973年繁荣。'), g('C', 'Small regiment; mutiny of 1970.', '小规模团；1970年哗变。'),
           g('B', 'Steelpan, calypso and carnival abroad.', '钢鼓、卡里普索与狂欢节传播海外。'), OR, WEST, g('C', 'Free secondary schooling from 1960s.', '1960年代起免费中学教育。'))],
  TT2: [CC(g('B', 'Oil boom; among the richest in the Americas.', '石油繁荣；美洲最富之列。'), SMALL, g('B', 'Steelpan and calypso worldwide.', '钢鼓与卡里普索风靡全球。'),
           g('B', 'Point Lisas petrochemical estate.', '利萨斯角石化园区。'), PARLR, g('B', 'Oil-funded schooling and health care.', '石油收入支撑之教育与医疗。')),
        CC(g('B', 'Gas and LNG boom of the 2000s.', '2000年代天然气与液化天然气繁荣。'), SMALL, g('B', 'Naipaul\'s Nobel Prize, 2001; soca.', '奈保尔2001年获诺贝尔奖；索卡乐。'),
           g('B', 'World-scale LNG and ammonia exports.', '世界级液化天然气与氨出口。'), g('C', 'Elections; coup attempt of 1990.', '选举；1990年政变未遂。'), OR),
        CC(g('C', 'Recession after the energy slump.', '能源低迷后之衰退。'), SMALL, g('B', 'Carnival and soca abroad.', '狂欢节与索卡乐传播海外。'), OR, PARLR,
           g('C', 'Rising violent crime.', '暴力犯罪上升。')),
        CC(OR, SMALL, g('B', 'Carnival and soca abroad.', '狂欢节与索卡乐传播海外。'), OR, g('C', 'Parliamentary rule; emergency of 2026.', '议会统治；2026年紧急状态。'),
           g('C', 'Rising violent crime.', '暴力犯罪上升。'))],
  BB1: [CC(g('B', 'Tourism and sugar; high incomes.', '旅游业与蔗糖；高收入。'), SMALL, OR, OR, WEST, BBSOC),
        CC(g('B', 'Tourism and light industry; high incomes.', '旅游业与轻工业；高收入。'), SMALL, OR, OR, WEST, BBSOC),
        CC(g('C', 'Fiscal crisis and IMF programme, 1991.', '1991年财政危机与国际货币基金组织计划。'), SMALL, OR, OR, WEST, BBSOC),
        CC(g('B', 'Offshore finance and tourism boom.', '离岸金融与旅游业繁荣。'), SMALL, OR, OR, g('B', 'Social partnership; stable institutions.', '社会伙伴关系；制度稳定。'), BBSOC),
        CC(g('C', 'Stagnation and credit downgrades.', '停滞与评级下调。'), SMALL, g('B', 'Rihanna and Bajan music worldwide.', '蕾哈娜与巴詹音乐风靡全球。'), OR, WEST, BBSOC),
        CC(g('C', 'Debt restructuring and recovery.', '债务重组与复苏。'), SMALL, g('B', 'Rihanna and Bajan music worldwide.', '蕾哈娜与巴詹音乐风靡全球。'), OR, WEST, BBSOC)],
  BB2: [CC(g('B', 'Tourism and services; high incomes.', '旅游业与服务业；高收入。'), SMALL, g('B', 'Rihanna, national hero; Crop Over.', '蕾哈娜获封民族英雄；收获节。'), OR,
           g('B', 'Bridgetown Initiative on climate finance.', '气候融资之布里奇敦倡议。'), BBSOC)],
  GD: [CC(g('D', 'Strikes and decline under Gairy.', '盖里治下罢工与衰退。'), g('C', 'Police and the Mongoose Gang.', '警察与“猫鼬帮”。'), OR, OR,
          g('C', 'Elected but repressive government.', '民选然镇压之政府。'), OR),
       CC(g('C', 'Mixed economy; airport built with Cuba.', '混合经济；与古巴合建机场。'), g('C', 'People\'s Revolutionary Army and militia.', '人民革命军与民兵。'), OR,
          OR, g('C', 'One-party rule by People\'s Laws.', '以《人民法》实行一党统治。'), g('B', 'Literacy drive; free health care and milk.', '扫盲运动；免费医疗与牛奶。')),
       CC(g('D', 'Occupation and caretaker rule.', '占领与看守统治。'), NOARM, OR, OR, g('C', 'Governor-general\'s interim council.', '总督之临时委员会。'), OR),
       CC(OR, NOARM, OR, OR, WEST, OR),
       CC(TOUR, NOARM, OR, OR, WEST, OR),
       CC(TOUR, NOARM, OR, OR, WEST, OR)],
  DM: [CC(g('D', 'Hurricane David destroyed the economy.', '戴维飓风摧毁经济。'), NOARM, OR, OR, g('D', 'Government collapsed in 1979.', '1979年政府倒台。'),
          g('D', 'Most people left homeless, 1979.', '1979年多数居民无家可归。')),
       CC(g('C', 'Bananas under the EU preference.', '欧盟优惠下之香蕉。'), NOARM, OR, OR, PARLR, OR),
       CC(OR, NOARM, OR, OR, PARLR, OR),
       CC(OR, NOARM, OR, OR, PARLR, g('C', 'Rebuilding after Hurricane Maria.', '玛丽亚飓风后重建。'))],
  LC: [CC(OR, NOARM, g('B', 'Arthur Lewis\'s Nobel Prize, 1979.', '阿瑟·刘易斯1979年获诺贝尔奖。'), OR, g('C', 'Ruling party split; three premiers.', '执政党分裂；三任总理。'), OR),
       CC(g('C', 'Bananas under the EU preference.', '欧盟优惠下之香蕉。'), NOARM, g('B', 'Derek Walcott\'s Nobel Prize, 1992.', '德里克·沃尔科特1992年获诺贝尔奖。'), OR, WEST, OR),
       CC(TOUR, NOARM, OR, OR, WEST, OR),
       CC(TOUR, NOARM, OR, OR, WEST, OR)],
  VC: [CC(g('C', 'Bananas and arrowroot.', '香蕉与竹芋。'), NOARM, OR, OR, WEST, OR),
       CC(g('C', 'Bananas and offshore finance.', '香蕉与离岸金融。'), NOARM, OR, OR, WEST, OR),
       CC(OR, NOARM, OR, OR, WEST, OR),
       CC(OR, NOARM, OR, OR, WEST, OR)],
  AG: [CC(TOUR, SMALL, OR, OR, g('C', 'One-family dominance; scandals.', '一家族主导；丑闻。'), OR),
       CC(TOUR, SMALL, OR, OR, WEST, OR),
       CC(g('B', 'Tourism; among the region\'s highest incomes.', '旅游业；本地区最高收入之列。'), SMALL, OR, OR, WEST, OR)],
  KN: [CC(g('C', 'Sugar in decline; tourism.', '蔗糖衰落；旅游业。'), SMALL, OR, OR, WEST, OR),
       CC(g('B', 'Citizenship sales and tourism; high incomes.', '出售公民身份与旅游业；高收入。'), SMALL, OR, OR, WEST, OR),
       CC(g('B', 'Citizenship sales and tourism; high incomes.', '出售公民身份与旅游业；高收入。'), SMALL, OR, OR, WEST, OR)],
  AI: [CC(g('D', 'Poor island without electricity; aid from 1968.', '无电力之贫穷小岛；1968年起有援助。'), g('D', 'Armed volunteers only.', '仅有武装志愿者。'), OR,
          g('D', 'No electricity, piped water or paved roads.', '无电力、自来水或铺装道路。'), g('D', 'Breakaway island council; unrecognised.', '分离之岛议会；未获承认。'), OR),
       CC(g('D', 'Poor island; aid cut off.', '贫穷小岛；援助中断。'), g('D', 'Armed volunteers only.', '仅有武装志愿者。'), OR,
          g('D', 'No electricity, piped water or paved roads.', '无电力、自来水或铺装道路。'), g('D', 'Unrecognised republic of six weeks.', '六周之未获承认共和国。'), OR)]}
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
d.delete_rating(AI, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[AI])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert XS == ['X1566', 'X1567'], XS
assert AD == [f'A{n:04d}' for n in range(860, 897)], AD
assert AI == 'P02430', AI
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r['ruler_id'], r['name_en'], r['start'], r['end']))
print(f'S355: rulers set {N_SET}, added {N_ADD}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD[0], '–', AD[-1], '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
