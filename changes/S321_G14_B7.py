"""S321 — S3-G14-B7: the modern states of Cameroon, Chad, the Central African Republic and Empire, Gabon, Equatorial Guinea and São Tomé and
Príncipe (C047); Chad's rival governments (C050) and Ambazonia (C052) tested; administrations (W10) of French Equatorial Africa, French Gabon,
Spanish Guinea and Portuguese São Tomé and Príncipe; the G14 close. Standards v1.61.
Every ruler row checked against English Wikipedia ("List of heads of state of Cameroon", "List of heads of government of Cameroon", "List of heads
of state of Chad", "List of heads of government of Chad", "List of heads of state of the Central African Republic", "Prime Minister of the Central
African Republic", "List of heads of state of Gabon", "List of heads of government of Gabon", "List of heads of state of Equatorial Guinea", "List of
heads of government of Equatorial Guinea", "List of presidents of São Tomé and Príncipe", "List of prime ministers of São Tomé and Príncipe"; read in
the built-in browser through the API, 2026-11-29) and against WorldStatesmen ("Cameroon", "Chad", "Central African Republic", "Gabon", "Equatorial
Guinea", "São Tomé and Príncipe"; built-in browser). Office changes after June 2026 checked by web search (Biya sworn in 6 November 2025, Ngute still
prime minister in August 2026; Chad's revision of October 2025 and Halina's government of 1 April 2026; Moloua reappointed 15 May 2026; Osa Nsue
reappointed 19 June 2026 and the capital moved to Ciudad de la Paz 2 January 2026; Vila Nova re-elected 19 July 2026 and Ramos reappointed November 2026).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, relations, administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-29), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-29 (S321). Report notes/sessions/2026-11-29-S321-G14-B7.md. Template: changes/S320_G14_B6.py, S311_G13_B11b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Prime ministers by the S309 D1 dismissal test (A.3), read in the constitutions (Digithèque MJP): 'a' premier-presidential, prime ministers
     entered: Chad 1996–2018 (art. 79: the president "met fin à ses fonctions sur présentation par celui-ci de la démission du Gouvernement") and from
     2024 (art. 85 of the constitution of 2023, version of 2025, the same wording); the Central African Republic from 2016 (art. 53 of 2016 and art. 86
     of 2023: the president ends the prime minister's functions only after a censure vote); São Tomé and Príncipe from 1990 (art. 117(2): the president
     "só pode demitir o Governo quando tal se torne necessário para assegurar o regular funcionamento das instituições democráticas"); president-
     parliamentary, the president only: Cameroon from 1990 (art. 10: "Il met fin à leurs fonctions"), Gabon 1990–2023 (art. 15 as revised 1994: "de sa
     propre initiative"), the CAR 1993–2003 and 2005–2013 (constitutions of 1995 and 2004: "met fin à ses fonctions"; 2004 art. 40 "à tout moment"),
     Equatorial Guinea from 1991 (art. 39 f: "nomme et révoque le premier ministre") | 'b' president only in all (−37 rows).
  D2 Chad's rival governments (C050): 'a' the GUNT of Goukouni Oueddei after his overthrow (October 1982–September 1987, at Bardaï in the Libyan-held
     north) as a rival_claimant row of P01170 (S217 R3 a: it claimed to be Chad's lawful government in the same state order); Habré's FAN in the east
     (1980–1982) and the GUNT in exile (1987–1989) recorded `i3` (X1402) | 'b' record only, no rival row (−1 row).
  D3 Ambazonia (C052): 'a' record `i3` (X1403): a state proclaimed on 1 October 2017 whose interim governments sit in exile and are split, while the
     militias hold or contest rural areas of the Northwest and Southwest without an administration acting as a state for about a year (I3, the v1.57
     note) | 'b' `defer` to the Stage 3 close with the insurgent re-check (v1.57).
  D4 The Central African Empire's prime ministers: 'a' gov.mon.absolute, the emperor only (art. 38 of the imperial constitution: the emperor ends the
     prime minister's functions "à tout moment") | 'b' gov.mon.constitutional, Patassé and Maïdou entered (+2 rows).
Run from the repo root:  python changes/S321_G14_B7.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S321')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
CMR, TCD, CAF, CAE, GAB, GNQ, STP = 'P01169', 'P01170', 'P01166', 'P01261', 'P01173', 'P01219', 'P01255'
ALL = [CMR, TCD, CAF, CAE, GAB, GNQ, STP]
FRA5, POR, LBY, NGA = 'P01157', 'P01059', 'P01222', 'P01195'
FR = {'P00972': (1830, 1848), 'P01001': (1848, 1852), 'P01008': (1852, 1870), 'P01033': (1870, 1940), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
ES = {'P00579': (1230, 1873), 'P01036': (1873, 1874), 'P01037': (1874, 1931), 'P01099': (1931, 1939), 'P01106': (1936, 1975)}
PT = {'P00528': (1128, 1910), 'P01059': (1910, 2026)}
TAG = ('S3-G14-B7 (S321): ', 'S3-G14-B7（S321）：')
F, T = 'false', 'true'
CE, PB, DS = 'certain', 'probable', 'disputed'
XA = 'exact'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    CM=('enwiki_cameroon_g14b7', 'English Wikipedia, "List of heads of state of Cameroon", "List of heads of government of Cameroon", "Cameroon", '
        '"Demographics of Cameroon", "Flag of Cameroon" (read through the API in the built-in browser, S321)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Cameroon',
        'Ahidjo 5 May 1960–6 November 1982 (resigned); Biya from 6 November 1982 (elected 1984 … 2018, 2025). Prime ministers: Ahidjo 1 January–15 May 1960, '
        'Assalé 15 May 1960–1 October 1961; East and West Cameroon prime ministers 1961–1972; post abolished 2 June 1972–30 June 1975; Biya 30 June 1975–6 '
        'November 1982, Bello Bouba Maigari 6 November 1982–22 August 1983, Ayang 22 August 1983–25 January 1984; post abolished to 26 April 1991; Hayatou, '
        'Achidi Achu, Musonge, Inoni, Yang, Ngute from 4 January 2019. Area 475,442 km²; UN mid-year series 5.118 million (1960) … 28.373 (2023).'),
    WCM=('worldstatesmen_cameroon_g14b7', 'WorldStatesmen, "Cameroon" (B. Cahoon; Cameroon.html, with French and British Cameroons; read in the built-in '
         'browser, S321)', 'https://www.worldstatesmen.org/Cameroon.html',
         'Independent list: Ahidjo head of state 1 January–5 May 1960, president 5 May 1960–6 November 1982 (UC; 1966 UNC); Biya from 6 November 1982 (UNC; 1985 '
         'RDPC). Prime ministers as enwiki. UNC the only legal party 1966–1985, RDPC 1985–1990. Capital Yaoundé (Buea for West Cameroon 1961–1972). Flags 29 '
         'October 1957–1 October 1961, 1 October 1961–20 May 1975, from 20 May 1975. Ethnic groups: Bamileke-Bamum 22.2%, Biu-Mandara 16.4%, Arab-Choa/Hausa/'
         'Kanuri 13.5% (2022); religions: Catholic 33.1%, Sunni Muslim 30.6%, Protestant 27.1% (2022).'),
    TD=('enwiki_chad_g14b7', 'English Wikipedia, "List of heads of state of Chad", "List of heads of government of Chad", "Chad", "Transitional Government of '
        'National Unity (Chad)", "Toyota War", "Demographics of Chad", "Flag of Chad" (read through the API in the built-in browser, S321)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Chad',
        'Tombalbaye 11 August 1960–13 April 1975 (assassinated); Odingar 2 days; Malloum 15 April 1975–23 March 1979; Goukouni 23 March–29 April 1979; Lol '
        'Mahamat Choua 29 April–3 September 1979; Goukouni 3 September 1979–7 June 1982; Habré 7 June 1982–2 December 1990; I. Déby 2 December 1990 (interim to '
        '28 February 1991)–20 April 2021; M. Déby 20 April 2021–23 May 2024 (transitional), president from 23 May 2024. Prime ministers: Habré 29 August 1978–23 '
        'March 1979; Ngardoum 19 May–19 June 1982; Bawoyeu 4 March 1991 … Padacké to 4 May 2018; post abolished to 26 April 2021; Padacké, Kebzabo, Masra '
        '(transitional); Halina from 23 May 2024. UN series 2.954 million (1960) … 18.768 (2023).'),
    WTD=('worldstatesmen_chad_g14b7', 'WorldStatesmen, "Chad" (B. Cahoon; Chad.html, with the Government of National Salvation at Bardaï; read in the built-in '
         'browser, S321)', 'https://www.worldstatesmen.org/Chad.html',
         'Independent list: Tombalbaye president 11 August 1960–13 April 1975 (head of state to 23 April 1962; PPT, 1973 MNRCS); Malloum president of the '
         'Superior Military Council to 12 May 1975, head of state to 29 August 1978, then president to 23 March 1979; Goukouni president of the Provisional '
         'Council of State 23 March–29 April 1979; Lol Mahamat Choua president of the GUNT 29 April–3 September 1979; Goukouni 3 September 1979–7 June 1982; '
         'Habré 7 June 1982–1 December 1990; Bawoyeu interim 1–2 December 1990; I. Déby 2 December 1990–20 April 2021; M. Déby from 20 April 2021 '
         '(transitional president 10 October 2022–23 May 2024). Prime ministers as enwiki (Padacké to 10 May 2018; Halina from 24 May 2024). Government of '
         'National Salvation at Bardaï: Goukouni October 1982–11 September 1987, Acheikh ibn Oumar September 1987–March 1988, Goukouni March 1988–1989 (in '
         'Libya and Algeria). Capital Fort-Lamy to 6 September 1973, then N\'Djamena. Flag adopted 6 November 1959. Ethnic groups: Sara 30.5%, Kanembu/Bornu/'
         'Buduma 9.8%, Arab 9.7% (2014/15); religions: Muslim 52.1%, Protestant 23.9%, Catholic 20% (2014/15).'),
    CF=('enwiki_car_g14b7', 'English Wikipedia, "List of heads of state of the Central African Republic", "Prime Minister of the Central African Republic", '
        '"Central African Republic", "Central African Empire", "Demographics of the Central African Republic", "Flag of the Central African Republic" (read '
        'through the API in the built-in browser, S321)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_the_Central_African_Republic',
        'Dacko 14 August 1960–1 January 1966; Bokassa 1 January 1966–4 December 1976, emperor to 21 September 1979; Dacko 21 September 1979–1 September 1981; '
        'Kolingba chairman of the CMRN 1 September 1981–21 September 1985, president to 22 October 1993; Patassé 22 October 1993–15 March 2003; Bozizé 15 '
        'March 2003–24 March 2013; Djotodia 24 March 2013–10 January 2014; Nguendet 13 days; Samba-Panza 23 January 2014–30 March 2016; Touadéra from 30 '
        'March 2016 (elected 2015–16, 2020–21, 2025). Prime ministers: Domitien 2 January 1975–7 April 1976; Patassé 5 September 1976–14 July 1978; Maïdou '
        'to 26 September 1979; Ayandho, Lebouder, Bozanga to 1 September 1981; Frank 15 March 1991 … Moloua from 7 February 2022. UN mid-year series 1.680 '
        'million (1960) … 5.457 (2021); area 622,984 km².'),
    WCF=('worldstatesmen_car_g14b7', 'WorldStatesmen, "Central African Republic" (B. Cahoon; Central_African_Republic.html; read in the built-in browser, '
         'S321)', 'https://www.worldstatesmen.org/Central_African_Republic.html',
         'Independent list: Dacko 14 August 1960–1 January 1966 (acting to 12 November 1960); Bokassa 1 January 1966–4 December 1976, emperor 4 December '
         '1976–20 September 1979 ("Emperor of Central Africa … united within … the MESAN"); Dacko 21 September 1979–1 September 1981; Kolingba 1 September '
         '1981–22 October 1993 (chairman of the CMRN and chief of state to 21 September 1985); Patassé; Bozizé; Djotodia to 18 July 2013, then chief of state '
         'of the transition to 10 January 2014; Samba-Panza 23 January 2014–30 March 2016; Touadéra from 30 March 2016. Prime ministers: Domitien 6 June '
         '1974–4 April 1976; Patassé 5 September 1976–14 July 1978; Maïdou 14 July 1978–24 September 1979; Ayandho to 12 November 1980; Lebouder to 3 April '
         '1981; Bozanga to 1 September 1981; Frank 15 March 1991 … Moloua from 9 February 2022. MESAN the only legal party November 1962–1979, RDC 1987–1991. '
         'Ethnic groups: Gbaya 28.8%, Banda 22.9%, Mandjia 9.9% (2003); religions: Catholic 34.6%, Protestant 15.7%, other Christian 22.9%, Muslim 13.8% (2020).'),
    GA=('enwiki_gabon_g14b7', 'English Wikipedia, "List of heads of state of Gabon", "List of heads of government of Gabon", "Gabon", "Demographics of Gabon", '
        '"Flag of Gabon" (read through the API in the built-in browser, S321)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Gabon',
        'M\'ba 17 August 1960–28 November 1967 (died; the coup of 17–19 February 1964); O. Bongo 28 November 1967 (vice-president acting to 2 December)–8 June '
        '2009; Divungi Di Ndinge acting 6 May–10 June 2009; Rogombé 10 June–16 October 2009; A. Bongo 16 October 2009–30 August 2023 (deposed); Oligui Nguema '
        '30 August 2023 (transitional)–3 May 2025, president from 3 May 2025. Prime ministers: M\'ba 17 August 1960–21 February 1961; post abolished to 16 April '
        '1975; Mébiame 16 April 1975–3 May 1990; Oyé-Mba … Bilie By Nze to 30 August 2023; Ndong Sima acting 7 September 2023–4 May 2025; post abolished. UN '
        'mid-year series 0.513 million (1960) … 2.458 (2023); area 267,668 km².'),
    WGA=('worldstatesmen_gabon_g14b7', 'WorldStatesmen, "Gabon" (B. Cahoon; Gabon.html, with Gabon and dependencies 1839–1886; read in the built-in browser, '
         'S321)', 'https://www.worldstatesmen.org/Gabon.html',
         'Independent list: M\'ba 17 August 1960–17 February 1964 and 19 February 1964–28 November 1967 (head of state to 21 February 1961); the Revolutionary '
         'Committee and Aubame 17–19 February 1964; A.-B. (Omar) Bongo 28 November 1967–8 June 2009; Rogombé interim 10 June–16 October 2009; Ali Bongo 16 '
         'October 2009–30 August 2023; Oligui Nguema president of the CTRI 30 August–4 September 2023, transitional president to 3 May 2025, then president. '
         'PDG the only legal party 1968–1990. Chronology: first treaty 9 February 1839, Fort-d\'Aumale 1843, French Gabon colony 16 December 1883, part of '
         'French Congo 27 April 1886, Gabon colony 29 December 1903, French Equatorial Africa 15 January 1910, autonomy 28 November 1958, independence 17 August '
         '1960. Ethnic groups: Fang 23.5%, Shira-Punu/Vili 20.6% (2021); religions: Protestant 46.4%, Catholic 29.8%, Muslim 10.8% (2021).'),
    GQ=('enwiki_eqguinea_g14b7', 'English Wikipedia, "List of heads of state of Equatorial Guinea", "List of heads of government of Equatorial Guinea", '
        '"Equatorial Guinea", "Spanish Guinea", "Demographics of Equatorial Guinea", "Flag of Equatorial Guinea" (read through the API in the built-in browser, '
        'S321)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Equatorial_Guinea',
        'Macías Nguema 12 October 1968–3 August 1979 (deposed; IPGE, PUNT); Obiang from 3 August 1979 (chairman of the Supreme Military Council 1979–1982; '
        'PDGE from 1987). Prime ministers: post abolished 12 October 1968–15 August 1982; Seriche Bioko 15 August 1982–4 March 1992; Siale Bileka … Osa Nsue '
        'from 17 August 2024. Population series 0.270 million (1960) … 1.938 (2025); area 28,050 km².'),
    WGQ=('worldstatesmen_eqguinea_g14b7', 'WorldStatesmen, "Equatorial Guinea" (B. Cahoon; Equatorial_Guinea.html; read in the built-in browser, S321)', 'https://www.worldstatesmen.org/Equatorial_Guinea.html',
         'Independent list: Macías Nguema 12 October 1968–3 August 1979 (IPGE; 1970 PUNT); Obiang from 3 August 1979 (chairman of the Revolutionary Military '
         'Council to 25 August 1979, of the Supreme Military Council to 12 October 1982; 1987 PDGE). Prime ministers: Seriche Bioko 12 October 1982–23 January '
         '1992 … Osa Nsue from 19 August 2024. PUNT the state party 7 July 1970–August 1979; PDGE 1987–1991. Capital Santa Isabel 1858–1973, Malabo 1973–2 '
         'January 2026, Ciudad de la Paz. Flags to 8 October 1968, 1968–1969, 1969–1973, 1973–21 August 1979, re-adopted 21 August 1979. Spanish Guinea 11 '
         'August 1926; Spain took possession of Fernando Póo 24 October 1778, reclaimed it 23 February 1843 (British administration 1827–1858), the navy took '
         'over 27 May 1858; Río Muni 1885 (Treaty of Paris 1900); autonomous community 1 January 1964; independence 12 October 1968. French official 1998, '
         'Portuguese 2010. Ethnic groups: Fang 78.1%, Bubi 9.4% (2011); religions: Catholic 88% (2015).'),
    ST=('enwiki_stp_g14b7', 'English Wikipedia, "List of presidents of São Tomé and Príncipe", "List of prime ministers of São Tomé and Príncipe", "São Tomé '
        'and Príncipe", "Portuguese São Tomé and Príncipe", "Demographics of São Tomé and Príncipe", "2026 São Toméan presidential election" (read through the '
        'API in the built-in browser, S321)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_S%C3%A3o_Tom%C3%A9_and_Pr%C3%ADncipe',
        'Pinto da Costa 12 July 1975–4 March 1991; d\'Alva acting 4 March–3 April 1991; Trovoada 3 April 1991–3 September 2001 (the junta of 15–21 August 1995); '
        'de Menezes 3 September 2001–3 September 2011 (the junta of 16–23 July 2003); Pinto da Costa 2011–2016; Carvalho 2016–2021; Vila Nova from 2 October '
        '2021 (re-elected 19 July 2026). Prime ministers: Trovoada 12 July 1975–9 April 1979; post abolished to 8 January 1988; Rocha da Costa to 7 February '
        '1991; Daio … Trovoada to 6 January 2025; Ilza Amado Vaz 3 days; Ramos from 12 January 2025. Area 964 km².'),
    WST=('worldstatesmen_stp_g14b7', 'WorldStatesmen, "São Tomé and Príncipe" (B. Cahoon; Sao_Tome.html; read in the built-in browser, S321)', 'https://www.worldstatesmen.org/Sao_Tome.html',
         'Independent list: presidents and prime ministers as enwiki (Graça 25 October 1994–31 December 1995; das Neves 7 October 2002–18 September 2004; '
         'G. Costa 12 December 2012–29 November 2014; Trovoada to 14 January 2025; Ramos from 14 January 2025). Chronology: discovered 21 December 1470; '
         'colony (donataria) 1485, crown colony 19 December 1522; province 1836; colony 1926; overseas province 1951; autonomy 21 December 1974; '
         'independence 12 July 1975. Flag adopted 5 November 1975. Ethnic groups: Forros 79.5%, Angolares 7.6% (2000); religions: Catholic 55.7% (2012).'),
    CN=('constitutions_g14b7', 'Constitutions read in the Digithèque MJP (mjp.univ-perp.fr, built-in browser, S321): Chad 1996 (version of 2005) art. 79, '
        '2018 (preface), 2023 (version of 2025) art. 85 and 152; Gabon 1991 art. 15 (revision of 18 March 1994) and 2024 art. 69; Cameroon 1972 (revisions of '
        '1975, 1984, 1991) and 1996 art. 10; Central African Republic 1976 (imperial) art. 38, 1995, 2004 art. 40, 2016 art. 53, 2023 art. 86; Equatorial '
        'Guinea 1991 (version of 1995) art. 39 f and 57; São Tomé and Príncipe 1990/2003 art. 117(2) (Lusa and Jornal Económico, January 2025, search extracts)', 'https://mjp.univ-perp.fr/constit/td2023.htm',
        'Chad 1996 art. 79 and 2023 art. 85: "Le Président de la République nomme le Premier ministre. Il met fin à ses fonctions sur présentation par celui-ci '
        'de la démission du Gouvernement." Gabon 1991 art. 15 (1994): "Il met fin à ses fonctions, de sa propre initiative, ou sur la présentation … de la '
        'démission du Gouvernement, ou à la suite d\'un vote de défiance". Cameroon 1996 art. 10: "nomme le Premier ministre … Il met fin à leurs fonctions." '
        'CAR 1995 and 2004: "Il nomme le premier ministre, chef du Gouvernement et met fin à ses fonctions"; 2004 art. 40: "à tout moment"; 2016 art. 53 and '
        '2023 art. 86: "Il est mis fin aux fonctions du Premier Ministre par le Président de la République, à la suite d\'une motion de censure adoptée à la '
        'majorité des deux tiers". Empire 1976 art. 38: "Il peut être mis fin aux fonctions du Premier Ministre par l\'Empereur à tout moment". Equatorial '
        'Guinea 1991 art. 39 f: the president "nomme et révoque le premier ministre". São Tomé art. 117(2): the president "só pode demitir o Governo quando tal '
        'se torne necessário para assegurar o regular funcionamento das instituições democráticas, ouvido o Conselho de Estado". Gabon 2024 art. 69: the '
        'president is head of government, assisted by a vice-president of the government.'),
    NW=('news_b7_2026_g14b7', 'Web search, November 2026: dgtcfm.cm, AllAfrica, AP, AFP (Biya sworn in 6 November 2025; Ngute prime minister in August 2026); '
        'HRW, FIDH, Koaci, Tchadinfos, APA (Chad: the revision of 3 and 8 October 2025, seven-year terms without limit and a vice-prime minister; Halina '
        'reappointed, government of 1 April 2026); APA, Koaci, RFI (CAR: Touadéra\'s third term, Moloua reappointed 15 May 2026); Koaci, Ecomatin, Financial '
        'Afrik, AllAfrica (Equatorial Guinea: the capital moved by decree-law of 2 January 2026, Osa Nsue reappointed 19 June 2026); Reuters, EU EOM, '
        'Observador, Forbes África Lusófona, Africanews (São Tomé: Vila Nova re-elected 19 July 2026 with 55.88%, Ramos reappointed after the elections of 27 '
        'September 2026)', 'https://allafrica.com/',
        'Cameroon: Biya re-elected 12 October 2025 (53.7%), sworn in 6 November 2025; the government of Ngute (from 4 January 2019) unchanged in August 2026. '
        'Chad: the constitutional revision promulgated 8 October 2025; Halina reappointed after the new legislature, government of 1 April 2026. CAR: Moloua '
        'reappointed 15 May 2026 under the constitution of 2023. Equatorial Guinea: Ciudad de la Paz the capital from 2 January 2026; Osa Nsue reappointed 19 '
        'June 2026. São Tomé: Vila Nova re-elected (confirmed 28 July 2026); Ramos reappointed by decree no. 32/2026.'),
    RG=('chad_rival_govts_g14b7', 'English Wikipedia, "Transitional Government of National Unity (Chad)", "Toyota War", "Chadian–Libyan war" (read through the '
        'API in the built-in browser, S321); WorldStatesmen, "Chad" (the Government of National Salvation at Bardaï)', 'https://en.wikipedia.org/wiki/Transitional_Government_of_National_Unity_(Chad)',
        'The GUNT nominally ruled Chad 1979–1982; Habré, its former defence minister, fought it from 1980 and took N\'Djamena on 7 June 1982; the GUNT under '
        'Goukouni became the coalition of the opposition, with massive Libyan support, holding the north (Bardaï, Faya-Largeau) behind the 16th parallel '
        '(1983–1987); Libya refused to recognise Habré\'s legitimacy; the Toyota War (1987) drove the Libyans out; Goukouni broke with Libya (1986–1987), '
        'Acheikh ibn Oumar led the remnant into exile.'),
    AMB=('ambazonia_g14b7', 'English Wikipedia, "Ambazonia", "Interim Government of Ambazonia", "Ambazonian leadership crisis", "Anglophone Crisis" (read '
         'through the API and search extracts, S321); Immigration and Refugee Board of Canada, Responses to Information Requests (2026; GCR2P 2026-03-16, '
         'Bertelsmann 2026); UCDP actor 7332; Vatican News (April 2026)', 'https://en.wikipedia.org/wiki/Ambazonia',
         'Independence declared by Sisiku Ayuk Tabe on 1 October 2017; the Interim Government formed 31 October 2017, its leaders arrested in Abuja (5 January '
         '2018) and imprisoned in Cameroon; since then four people claim its presidency and the Ambazonia Governing Council competes with it; "no country has '
         'recognized Ambazonia\'s existence as of 2026"; supportive militias "have exerted control over parts of the claimed territory"; a three-day ceasefire '
         'for the papal visit (April 2026).'),
    AD=('enwiki_b7_admin_g14b7', 'English Wikipedia, "French Equatorial Africa", "Spanish Guinea", "Portuguese São Tomé and Príncipe" (read through the API in '
        'the built-in browser, S321); WorldStatesmen chronologies of Gabon, Equatorial Guinea and São Tomé and Príncipe', 'https://en.wikipedia.org/wiki/French_Equatorial_Africa',
        'French Equatorial Africa 1910–1958, a federation of Gabon, Middle Congo, Ubangi-Shari and Chad governed from Brazzaville; Spanish Guinea, the insular '
        'and continental territories of Spain in the Gulf of Guinea from 1778 to independence in 1968; Portuguese São Tomé and Príncipe a colony from the '
        'discovery (1470) to 1975.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {CMR: ';'.join((W, CM, WCM)), TCD: ';'.join((W, TD, WTD)), CAF: ';'.join((W, CF, WCF)), CAE: ';'.join((W, CF, WCF)),
       GAB: ';'.join((W, GA, WGA)), GNQ: ';'.join((W, GQ, WGQ)), STP: ';'.join((W, ST, WST))}
SRCN = {p: SRC[p] + ';' + NW for p in ALL}
SRCC = {p: SRC[p] + ';' + CN for p in ALL}
SRCCN = {p: SRC[p] + ';' + CN + ';' + NW for p in ALL}
SRCX = ';'.join((W, AD))

# ------------------------------------------------------------------ vocabulary: titles, places, peoples, languages (Wikidata requests, S304a)
for tid, en, zh, nen, nzh, g_, src in [
        ('title.president_of_the_gunt_chad', 'President of the Transitional Government of National Unity', '民族团结过渡政府主席',
         'Head of state of Chad under the Lagos accords (1979–1982), and of Goukouni\'s rival government at Bardaï after 1982', '依拉各斯协议之乍得国家元首（1979—1982年），1982年后为古库尼于巴尔代之对立政府首脑', 'n', TD),
        ('title.chairman_of_the_cmrn_car', 'Chairman of the Military Committee for National Recovery', '全国复兴军事委员会主席',
         'Head of the Central African junta (September 1981–September 1985, CMRN)', '中非军政府首脑（1981年9月—1985年9月，CMRN）', 'n', CF),
        ('title.head_of_state_of_the_transition_car', 'Head of State of the Transition', '过渡期国家元首',
         'Title of the Central African heads of state under the transitional charter of 2013 (Djotodia, Samba-Panza)', '2013年过渡宪章下中非国家元首之称号（乔托迪亚、桑巴-潘扎）', 'n', CF),
        ('title.chairman_of_the_smc_equatorial_guinea', 'Chairman of the Supreme Military Council', '最高军事委员会主席',
         'Obiang\'s office as head of the Equatoguinean junta (August 1979–October 1982)', '奥比昂作为赤道几内亚军政府首脑之职（1979年8月—1982年10月）', 'n', GQ)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_, source=src)
d.add_term('places', source=GQ, id='place.malabo', en='Malabo', zh='马拉博', note_en='Capital of Spanish Guinea and of Equatorial Guinea to 2026; Santa Isabel until 1973',
           note_zh='西属几内亚与赤道几内亚首都，至2026年；1973年前称圣伊萨贝尔', modern_en='Malabo', modern_zh='马拉博', country='GNQ')
d.request_wikidata('places', 'place.malabo', 'Malabo')
for eid, en, zh, par, wiki in [('eth.banda', 'Banda', '班达', 'eth.atlantic_congo_peoples', 'Banda people'), ('eth.punu', 'Punu', '普努', 'eth.bantu', 'Punu people'),
                               ('eth.bubi', 'Bubi', '布比', 'eth.bantu', 'Bubi people')]:
    d.add_term('ethnic_groups', source=W, id=eid, en=en, zh=zh, parent=par, level='people')
    d.request_wikidata('ethnic_groups', eid, wiki)
for lid, en, zh, par, iso, wiki in [('lang.fang', 'Fang', '芳语', 'lang.bantu', 'fan', 'Fang language'), ('lang.forro', 'Forro', '福罗语', 'lang.romance', 'cri', 'Forro Creole')]:
    d.add_term('languages', source=W, id=lid, en=en, zh=zh, parent=par, level='language', iso639_3=iso)
    d.request_wikidata('languages', lid, wiki)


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
MANDSP = ('a mandatory boundary (Ph2 a) at its start: a change of government type; it ends with the polity', '始于强制分界（Ph2 a）：政体变更；与政体同止')
MANDEP = ('it starts with the polity; a mandatory boundary (Ph2 a) at its end: a change of government type', '与政体同始；止于强制分界（Ph2 a）：政体变更')
MANDSG = ('it starts after the gap; a mandatory boundary (Ph2 a) at its end: a change of government type', '始于间断之后；止于强制分界（Ph2 a）：政体变更')
WHOLE = ('the whole polity (Ph5)', '为整个政体（Ph5）')

# ------------------------------------------------------------------ 1. fields, labels and spans (legacy polities; spans confirmed)
EXP = {CMR: [('1960', '')], TCD: [('1960', '')], CAF: [('1960', '1976'), ('1979', '')], CAE: [('1976', '1979')], GAB: [('1960', '')],
       GNQ: [('1968', '')], STP: [('1975', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    CMR: ('Cameroon', 'Q1009',
          'Independence of French Cameroun (1 January 1960; Ahidjo head of state, president from 5 May 1960). The union with the former British Southern '
          'Cameroons as the Federal Republic (1 October 1961) absorbed a trust territory, not a state (A0728), so it is a phase. The UNC single party (1966), '
          'the unitary United Republic (1972), Biya\'s succession (1982), the return to several parties (December 1990, president-parliamentary, S321 D1 a), the '
          'lifting of term limits (2008) and the Anglophone crisis with the proclamation of Ambazonia (2017; X1403, S321 D3 a) are phases of the same republic '
          '(v1.9). Current state: the full official name (§8 rule 1). Evidence tier A (I4 v1.24).',
          '法属喀麦隆独立（1960年1月1日；阿希乔为国家元首，1960年5月5日起任总统）。1961年10月1日与原英属南喀麦隆合组联邦共和国，所并为托管领土而非国家（A0728），故为阶段。'
          '喀麦隆民族联盟一党制（1966年）、单一制联合共和国（1972年）、比亚继任（1982年）、恢复多党（1990年12月，总统—议会制，S321 D1 a）、取消任期限制（2008年）及英语区危机与'
          '“安巴佐尼亚”宣布（2017年；X1403，S321 D3 a）均为同一共和国之阶段（v1.9）。现存国家：用全称官方名（§8第1条）。证据等级A（I4 v1.24）。'),
    TCD: ('Chad', 'Q657',
          'Independence from France (11 August 1960). Tombalbaye\'s PPT state (the only party from January 1962) and the FROLINAT rebellion, the Superior '
          'Military Council (1975), the civil war and the GUNT (1979–1982), Habré\'s rule (1982–1990) with the GUNT as a rival government at Bardaï (a '
          'rival_claimant row, S321 D2 a; X1402), Déby\'s transition (1990–1996), the constitution of 1996 (premier-presidential, S321 D1 a), the presidential '
          'constitution of 2018, the military transition after Déby\'s death (2021) and the constitution of 2023 (premier-presidential) are phases of the same '
          'republic (v1.9); the Aouzou Strip under Libyan occupation 1973–1994 is A0689. Current state: the full official name (§8 rule 1). Evidence tier A '
          '(I4 v1.24).',
          '脱离法国独立（1960年8月11日）。托姆巴尔巴耶之乍得进步党国家（1962年1月起为唯一政党）与乍得民族解放阵线叛乱、最高军事委员会（1975年）、内战与民族团结过渡政府（1979—1982年）、'
          '哈布雷统治（1982—1990年）及民族团结过渡政府于巴尔代之对立政府（对立者行，S321 D2 a；X1402）、代比之过渡（1990—1996年）、1996年宪法（总理—总统制，S321 D1 a）、2018年总统制'
          '宪法、代比死后之军人过渡（2021年）及2023年宪法（总理—总统制）均为同一共和国之阶段（v1.9）；1973—1994年利比亚占领之奥祖地带见A0689。现存国家：用全称官方名（§8第1条）。'
          '证据等级A（I4 v1.24）。'),
    CAE: ('Central African Empire', 'Q189988',
          'Bokassa proclaimed the Central African Empire at the MESAN congress (4 December 1976; crowned 4 December 1977) under an imperial constitution: '
          'monarchy, R1. The emperor ended his prime ministers\' functions "à tout moment" (art. 38), so the type is autocratic monarchy and only the emperor '
          'is entered (S321 D4 a). Ends when French troops (Operation Caban) restored Dacko and the republic (20–21 September 1979). Evidence tier A (I4 v1.24).',
          '博卡萨于黑非洲社会进化运动大会宣布中非帝国（1976年12月4日；1977年12月4日加冕），依帝国宪法：君主制，R1。皇帝可“随时”终止总理职务（第38条），故政体为君主专制，仅列皇帝'
          '（S321 D4 a）。1979年9月20—21日法军（“卡邦”行动）恢复达科与共和国而止。证据等级A（I4 v1.24）。'),
    GAB: ('Gabon', 'Q1000',
          'Independence from France (17 August 1960). M\'ba\'s presidency with the coup of February 1964 reversed by French troops, Bongo\'s PDG state (the only '
          'party 1968–1990), the National Conference and the constitution of 1991 (president-parliamentary, S321 D1 a), Ali Bongo\'s presidency (2009), the coup '
          'of 30 August 2023 and the presidential constitution of 2024 (Oligui Nguema elected in April 2025) are phases of the same republic (v1.9). Current '
          'state: the full official name (§8 rule 1). Evidence tier A (I4 v1.24).',
          '脱离法国独立（1960年8月17日）。姆巴之总统任期及1964年2月为法军平定之政变、邦戈之加蓬民主党国家（1968—1990年为唯一政党）、全国会议与1991年宪法（总统—议会制，S321 D1 a）、'
          '阿里·邦戈之总统任期（2009年）、2023年8月30日政变及2024年总统制宪法（奥利吉·恩圭马2025年4月当选）均为同一共和国之阶段（v1.9）。现存国家：用全称官方名（§8第1条）。'
          '证据等级A（I4 v1.24）。'),
    GNQ: ('Equatorial Guinea', 'Q983',
          'Independence from Spain (12 October 1968). Macías Nguema\'s constitutional presidency and his PUNT dictatorship (from 1970–1971), Obiang\'s coup and '
          'the Supreme Military Council (1979), his personal rule under the constitution of 1982, the PDGE single party (1987) and the multiparty constitution '
          'of 1991 (a prime minister appointed and revoked by the president, S321 D1 a) are phases of the same republic (v1.9). The capital moved from Malabo '
          'to Ciudad de la Paz on 2 January 2026. Current state: the full official name (§8 rule 1). Evidence tier A (I4 v1.24).',
          '脱离西班牙独立（1968年10月12日）。马西埃·恩圭马之宪政总统任期及其国家统一工人党独裁（1970—1971年起）、奥比昂政变与最高军事委员会（1979年）、1982年宪法下之个人统治、'
          '赤道几内亚民主党一党制（1987年）及1991年多党宪法（总理由总统任免，S321 D1 a）均为同一共和国之阶段（v1.9）。2026年1月2日首都自马拉博迁至拉巴斯城。现存国家：用全称官方名'
          '（§8第1条）。证据等级A（I4 v1.24）。'),
    STP: ('São Tomé and Príncipe', 'Q1039',
          'Independence from Portugal (12 July 1975) as the Democratic Republic; the MLSTP was the sole party under the constitution of 5 November 1975. The '
          'multiparty constitution of 1990 (premier-presidential, S321 D1 a), the brief juntas of August 1995 and July 2003 (one week each, in the notes) and '
          'the revision of 2003 are phases of the same republic (v1.9). Current state: the full official name (§8 rule 1). Evidence tier A (I4 v1.24).',
          '1975年7月12日脱离葡萄牙独立为民主共和国；依1975年11月5日宪法，圣多美和普林西比解放运动为唯一政党。1990年多党宪法（总理—总统制，S321 D1 a）、1995年8月与2003年7月之短暂'
          '军政府（各约一周，见注）及2003年修宪均为同一共和国之阶段（v1.9）。现存国家：用全称官方名（§8第1条）。证据等级A（I4 v1.24）。')}
for p_, (wk, q, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=CE, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)
d.set_polity(CAF, source=SRC[CAF], enwiki='Central African Republic', wikidata='Q929')
d.set_span(CAF, 1, start_precision='', end_precision='', certainty=CE, source=SRC[CAF],
           note_en=TAG[0] + 'Independence from France (13 August 1960; Dacko president from 14 August). Dacko\'s MESAN state (the only party from November '
           '1962) and Bokassa\'s Saint-Sylvestre coup (1 January 1966), after which he ruled through the MESAN, are phases (v1.9). Ends when Bokassa proclaimed '
           'the Central African Empire (4 December 1976, R1). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '脱离法国独立（1960年8月13日；达科8月14日起任总统）。达科之黑非洲社会进化运动国家（1962年11月起为唯一政党）及博卡萨“圣西尔维斯特”政变（1966年1月1日）'
           '后经该党统治，均为阶段（v1.9）。1976年12月4日博卡萨宣布中非帝国而止（R1）。证据等级A（I4 v1.24）。')
d.set_span(CAF, 2, start_precision='', end_precision='', certainty=CE, source=SRC[CAF],
           note_en='After a gap (1976–1979: Bokassa\'s Central African Empire), David Dacko, the first president, returned with French troops and the '
           'republic was restored (21 September 1979; §3.3). Dacko\'s restoration, Kolingba\'s Military Committee (1981), the RDC single party (1986), the '
           'democratic opening (1991), Patassé\'s and Bozizé\'s republics under the constitutions of 1995 and 2004 (president-parliamentary, S321 D1 a), the '
           'transitions of 2003–2005 and 2013–2016 after the Séléka took Bangui, and the constitutions of 2016 and 2023 (premier-presidential) are phases (v1.9). '
           'Current state: the full official name (§8 rule 1). S3-G14-B7 (S321).',
           note_zh='经中断（1976—1979年：博卡萨之中非帝国）后，首任总统大卫·达科随法军返国，共和国恢复（1979年9月21日；§3.3）。达科复位、科林巴之军事委员会（1981年）、'
           '中非民主联合会一党制（1986年）、民主开放（1991年）、1995与2004年宪法下帕塔塞与博齐泽之共和国（总统—议会制，S321 D1 a）、2003—2005年与塞雷卡攻占班吉后2013—2016年之过渡'
           '及2016与2023年宪法（总理—总统制）均为阶段（v1.9）。现存国家：用全称官方名（§8第1条）。S3-G14-B7（S321）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[CMR] = d.rephase(CMR, [
    P(1960, 1961, 'The Republic of Cameroon', '喀麦隆共和国',
      'From independence (1 January 1960): Ahidjo head of state and then president under the constitution of 4 March 1960 with Assalé as prime minister '
      'responsible to the assembly, French troops against the UPC maquis in the Bamileke country and the Sanaga, the UN plebiscites in the British '
      'Cameroons (February 1961), until the federation (1 October 1961).',
      '自独立（1960年1月1日）起：阿希乔先任国家元首，继依1960年3月4日宪法任总统，阿萨莱任对议会负责之总理，法军于巴米累克地区与萨纳加对付喀麦隆人民联盟游击队，英属喀麦隆之'
      '联合国公民投票（1961年2月），至联邦成立（1961年10月1日）止。', short=MANDEP),
    P(1961, 1966, 'The Federal Republic', '联邦共和国',
      'From the federation with the former Southern Cameroons (1 October 1961): a federal president with Foncha as vice-president, the federated states of '
      'East and West Cameroon with their own prime ministers, Ahidjo\'s pressure on the other parties, until their merger into the Cameroon National Union '
      '(1 September 1966).',
      '自与原南喀麦隆组成联邦（1961年10月1日）起：联邦总统与副总统丰查，东西喀麦隆联邦州各有总理，阿希乔对他党施压，至各党并入喀麦隆民族联盟（1966年9月1日）止。', short=MAND2),
    P(1966, 1972, 'The single party in the federation', '联邦内之一党制',
      'From the UNC (1 September 1966): the only legal party, the end of the UPC rebellion (Ouandié executed 1971), the West Cameroon prime ministers '
      'brought into line, until the referendum on the unitary state (20 May 1972).',
      '自喀麦隆民族联盟成立（1966年9月1日）起：唯一合法政党，喀麦隆人民联盟叛乱终结（1971年处决瓦安迪），西喀麦隆总理就范，至单一制国家公投（1972年5月20日）止。', short=MANDS),
    P(1972, 1982, 'The United Republic under Ahidjo', '阿希乔治下之联合共和国',
      'From the referendum of 20 May 1972 (constitution of 2 June): the United Republic of Cameroon, the oil boom from 1977, the prime minister restored for '
      'Biya (1975), until Ahidjo\'s resignation (6 November 1982).',
      '自1972年5月20日公投（6月2日宪法）起：喀麦隆联合共和国，1977年起石油繁荣，为比亚恢复总理职（1975年），至阿希乔辞职（1982年11月6日）止。'),
    P(1982, 1990, 'Biya\'s New Deal', '比亚之“新政”',
      'From Biya\'s succession (6 November 1982): the break with Ahidjo, the abortive coup of 6 April 1984, the Republic of Cameroon (February 1984), the UNC '
      'renamed RDPC (1985), the fall in oil and cocoa prices and the IMF, until the laws on liberties and parties (19 December 1990).',
      '自比亚继任（1982年11月6日）起：与阿希乔决裂，1984年4月6日政变未遂，国名喀麦隆共和国（1984年2月），民族联盟改称喀麦隆人民民主联盟（1985年），石油与可可价格下跌及国际货币'
      '基金组织，至自由与政党诸法（1990年12月19日）止。', short=MANDE),
    P(1990, 2008, 'Multiparty Cameroon', '多党制喀麦隆',
      'From the laws of December 1990: the prime minister restored (April 1991), the "ghost towns" campaign, Biya\'s contested re-election (1992), the '
      'constitution of 1996, the Bakassi dispute settled by the ICJ (2002) and the Greentree Agreement (2006), until the constitutional amendment lifting '
      'term limits and the riots of February 2008.',
      '自1990年12月诸法起：恢复总理（1991年4月），“死城”运动，比亚有争议之连任（1992年），1996年宪法，国际法院裁决巴卡西争端（2002年）与《绿树协议》（2006年），至取消任期限制之'
      '修宪与2008年2月骚乱止。', short=None),
    P(2008, '', 'Biya\'s late rule and the Anglophone crisis', '比亚晚期统治与英语区危机',
      'From the amendment of April 2008: Boko Haram in the Far North (from 2014), the Anglophone protests (2016) and the proclamation of Ambazonia (1 October '
      '2017) with the war in the Northwest and Southwest, Biya\'s re-elections of 2011, 2018 and 12 October 2025 (sworn in 6 November 2025), with Ngute as '
      'prime minister.',
      '自2008年4月修宪起：极北地区之“博科圣地”（2014年起），英语区抗议（2016年）与“安巴佐尼亚”宣布（2017年10月1日）及西北、西南之战，比亚于2011、2018年及2025年10月12日连任'
      '（2025年11月6日就职），恩古特任总理。')],
    source=SRCC[CMR], reason='re-phased (§1a)')
PHS[TCD] = d.rephase(TCD, [
    P(1960, 1975, 'Tombalbaye\'s republic', '托姆巴尔巴耶之共和国',
      'From independence (11 August 1960): the PPT the only party (January 1962), the presidential constitution of 1962, the tax riots of Mangalmé (1965) and '
      'the FROLINAT rebellion (1966) put down with French troops (1968–1972), the "authenticity" campaign and the MNRCS (1973), Fort-Lamy renamed N\'Djamena '
      '(1973), until Tombalbaye was killed in the coup of 13 April 1975.',
      '自独立（1960年8月11日）起：乍得进步党为唯一政党（1962年1月），1962年总统制宪法，芒加尔梅抗税骚乱（1965年）与民族解放阵线叛乱（1966年）借法军镇压（1968—1972年），'
      '“本真化”运动与全国文化社会革命运动（1973年），拉密堡更名恩贾梅纳（1973年），至托姆巴尔巴耶于1975年4月13日政变中被杀止。'),
    P(1975, 1979, 'The Superior Military Council', '最高军事委员会',
      'From the coup of 13 April 1975: Malloum\'s Superior Military Council, the Libyan occupation of Aouzou, the FROLINAT advance and the Fundamental Charter '
      '(29 August 1978) with Habré as prime minister, until the battle of N\'Djamena and Malloum\'s fall (February–March 1979).',
      '自1975年4月13日政变起：马卢姆之最高军事委员会，利比亚占领奥祖，民族解放阵线推进与《基本宪章》（1978年8月29日）下哈布雷任总理，至恩贾梅纳之战与马卢姆下台'
      '（1979年2—3月）止。', short=MAND2),
    P(1979, 1982, 'The Transitional Government of National Unity', '民族团结过渡政府',
      'From the Kano and Lagos accords (March–August 1979): the GUNT of the armed factions under Goukouni, the war between his FAP and Habré\'s FAN in '
      'N\'Djamena (1980), the Libyan intervention and the inter-African force, until Habré took N\'Djamena (7 June 1982).',
      '自卡诺与拉各斯协议（1979年3—8月）起：古库尼领导之各武装派别民族团结过渡政府，其人民武装部队与哈布雷北方武装部队于恩贾梅纳交战（1980年），利比亚干预与泛非部队，至哈布雷'
      '攻占恩贾梅纳（1982年6月7日）止。', short=MAND2),
    P(1982, 1990, 'Habré\'s rule', '哈布雷之统治',
      'From the fall of N\'Djamena (7 June 1982): Habré\'s Fundamental Act, the DDS political police and its massacres, the GUNT as a rival government at '
      'Bardaï with Libyan troops north of the 16th parallel, the French operations Manta and Épervier, the UNIR (1984), the Toyota War (1987) and the '
      'constitution of 1989, until Déby\'s MPS took N\'Djamena (1–2 December 1990).',
      '自恩贾梅纳陷落（1982年6月7日）起：哈布雷之《基本法》，文献与安全局政治警察及其屠杀，民族团结过渡政府于巴尔代为对立政府、利比亚军驻北纬16度以北，法军“蝠鲼”与“雀鹰”'
      '行动，全国独立与革命联盟（1984年），“丰田战争”（1987年）与1989年宪法，至代比之爱国拯救运动攻占恩贾梅纳（1990年12月1—2日）止。', short=MAND2),
    P(1990, 1996, 'Déby\'s transition', '代比之过渡',
      'From the fall of Habré (December 1990): the National Charter of 28 February 1991, parties legalised (1992), the Sovereign National Conference (1993) '
      'and the Higher Transitional Council, prime ministers of the transition, until the constitution approved by referendum (31 March 1996).',
      '自哈布雷倒台（1990年12月）起：1991年2月28日《国家宪章》，政党合法化（1992年），主权全国会议（1993年）与最高过渡委员会，过渡期总理，至1996年3月31日公投通过宪法止。', short=MAND2),
    P(1996, 2018, 'The constitution of 1996', '1996年宪法',
      'From the constitution of 1996 (premier-presidential, art. 79): Déby\'s elections (1996, 2001), oil from Doba through the Cameroon pipeline (2003), '
      'the referendum lifting term limits (2005), the rebel raids on N\'Djamena (2006, 2008), the rapprochement with Sudan (2010) and the fight against Boko '
      'Haram, until the constitution of 4 May 2018.',
      '自1996年宪法（总理—总统制，第79条）起：代比当选（1996、2001年），多巴石油经喀麦隆管道外运（2003年），取消任期限制之公投（2005年），叛军袭击恩贾梅纳（2006、2008年），'
      '与苏丹和解（2010年）及打击“博科圣地”，至2018年5月4日宪法止。', short=None),
    P(2018, 2021, 'The Fourth Republic', '第四共和国',
      'From the constitution of 4 May 2018: a presidential system without a prime minister, the revision of December 2020 restoring a vice-president, until '
      'Déby, re-elected on 11 April 2021, was killed fighting FACT rebels (20 April 2021).',
      '自2018年5月4日宪法起：无总理之总统制，2020年12月修宪恢复副总统，至2021年4月11日连任之代比于对“乍得变革与和谐阵线”作战中阵亡（2021年4月20日）止。', short=MAND2),
    P(2021, 2024, 'The military transition', '军人过渡',
      'From Déby\'s death (20 April 2021): the Transitional Military Council of Mahamat Déby suspending the constitution, the transitional charter, the '
      'national dialogue extending the transition (October 2022) and the repression of 20 October 2022, the referendum on a new constitution (17 December '
      '2023), until Mahamat Déby\'s election and investiture (23 May 2024).',
      '自代比之死（2021年4月20日）起：马哈马特·代比之过渡军事委员会中止宪法，过渡宪章，全国对话延长过渡（2022年10月）与2022年10月20日镇压，新宪法公投（2023年12月17日），'
      '至马哈马特·代比当选并就职（2024年5月23日）止。', short=MAND2),
    P(2024, '', 'The Fifth Republic', '第五共和国',
      'From the investiture of 23 May 2024 under the constitution of 2023 (premier-presidential, art. 85): Halina\'s governments, the end of the French bases '
      '(January 2025), the revision of October 2025 for seven-year terms without limit and a vice-prime minister.',
      '自2024年5月23日依2023年宪法（总理—总统制，第85条）就职起：哈利纳之政府，法军基地撤离（2025年1月），2025年10月修宪改为七年任期且不限连任并设副总理。', short=MANDSP)],
    source=SRCCN[TCD], reason='re-phased (§1a)')
PHS[CAF] = d.rephase(CAF, [
    P(1960, 1966, 'Dacko\'s republic', '达科之共和国',
      'From independence (13 August 1960): Dacko\'s presidency after Boganda\'s death, the MESAN the only party (November 1962), the presidential election of '
      '1964, the budget crisis and ties with China, until Bokassa\'s Saint-Sylvestre coup (31 December 1965–1 January 1966).',
      '自独立（1960年8月13日）起：博甘达死后达科之总统任期，黑非洲社会进化运动为唯一政党（1962年11月），1964年总统选举，财政危机与对华关系，至博卡萨“圣西尔维斯特”政变'
      '（1965年12月31日—1966年1月1日）止。', short=('it starts with the polity; cut at the coup of 1 January 1966, after which Bokassa ruled the same MESAN state', '与政体同始；断于1966年1月1日政变，此后博卡萨统治同一黑非洲社会进化运动国家')),
    P(1966, 1976, 'Bokassa\'s republic', '博卡萨之共和国',
      'From the coup of 1 January 1966: Bokassa president, then president for life (1972) and marshal (1974), ruling through the MESAN with the army, the '
      'diamond and ivory trade, Domitien as prime minister (1975–1976) and Patassé (1976), until the proclamation of the Empire (4 December 1976).',
      '自1966年1月1日政变起：博卡萨任总统，继为终身总统（1972年）与元帅（1974年），倚军队经黑非洲社会进化运动统治，钻石与象牙贸易，多米蒂安（1975—1976年）与帕塔塞（1976年）'
      '先后任总理，至宣布帝国（1976年12月4日）止。', short=None),
    P(1979, 1981, 'Dacko\'s restoration', '达科复位',
      'From Operation Caban (21 September 1979): Dacko restored by French troops, the UDC as the only party (1980), Ayandho, Lebouder and Bozanga as prime '
      'ministers, the multiparty constitution and the disputed election of March 1981, until Kolingba\'s coup (1 September 1981).',
      '自“卡邦”行动（1979年9月21日）起：达科由法军扶复位，中非民主联盟为唯一政党（1980年），阿扬多、勒布德与博藏加任总理，多党宪法与1981年3月有争议之选举，至科林巴政变'
      '（1981年9月1日）止。', short=MANDSG),
    P(1981, 1986, 'The Military Committee for National Recovery', '全国复兴军事委员会',
      'From the coup of 1 September 1981: Kolingba\'s Military Committee for National Recovery with parties suspended, Patassé\'s failed coup (March 1982), '
      'until the constitution of 21 November 1986 and the RDC.',
      '自1981年9月1日政变起：科林巴之全国复兴军事委员会，暂停政党，帕塔塞政变未遂（1982年3月），至1986年11月21日宪法与中非民主联合会止。', short=MAND2),
    P(1986, 1991, 'Kolingba\'s RDC state', '科林巴之中非民主联合会国家',
      'From the constitution of 1986: the RDC the only party, Bokassa\'s return and trial (1986–1987), structural adjustment, until the constitutional '
      'revision of 1991 allowing parties and restoring a prime minister.',
      '自1986年宪法起：中非民主联合会为唯一政党，博卡萨回国受审（1986—1987年），结构调整，至1991年修宪允许政党并恢复总理止。', short=MAND2),
    P(1991, 1993, 'The democratic opening', '民主开放',
      'From the revision of 1991: Frank, Malendoma and Lakoué as prime ministers of the transition, the great national debate (1992), the annulled election '
      'of October 1992, until the elections of 1993 that Patassé won (inaugurated 22 October 1993).',
      '自1991年修宪起：弗朗克、马朗多马与拉库埃任过渡期总理，全国大辩论（1992年），1992年10月选举被取消，至帕塔塞获胜之1993年选举（1993年10月22日就职）止。', short=MAND2),
    P(1993, 2003, 'Patassé\'s republic', '帕塔塞之共和国',
      'From Patassé\'s inauguration (22 October 1993): the constitution of 1995 (president-parliamentary), the army mutinies of 1996–1997 and the Bangui '
      'accords, MINURCA, his re-election (1999), the coup attempts of 2001 and the Libyan and Congolese MLC troops, until Bozizé took Bangui (15 March 2003).',
      '自帕塔塞就职（1993年10月22日）起：1995年宪法（总统—议会制），1996—1997年兵变与班吉协议，联合国中非特派团，其连任（1999年），2001年政变未遂及利比亚与刚果解放运动部队，'
      '至博齐泽攻占班吉（2003年3月15日）止。', short=None),
    P(2003, 2005, 'Bozizé\'s transition', '博齐泽之过渡',
      'From the coup of 15 March 2003: Bozizé\'s transitional regime with Goumba and Gaombalet as prime ministers, the national dialogue (2003) and the '
      'referendum on the constitution (December 2004), until the elections of 2005 (Bozizé inaugurated 11 June 2005).',
      '自2003年3月15日政变起：博齐泽之过渡政权，贡巴与加翁巴莱任总理，全国对话（2003年）与宪法公投（2004年12月），至2005年选举（博齐泽2005年6月11日就职）止。', short=MAND2),
    P(2005, 2013, 'Bozizé\'s republic', '博齐泽之共和国',
      'From the elections of 2005 under the constitution of 2004 (president-parliamentary): the Bush War in the north (2004–2007), the peace accords of '
      'Birao and Libreville, Bozizé\'s re-election (2011), the Séléka offensive (December 2012) and Tiangaye\'s unity government, until the Séléka took Bangui '
      '(24 March 2013).',
      '自依2004年宪法（总统—议会制）举行之2005年选举起：北部“丛林战争”（2004—2007年），比劳与利伯维尔和平协议，博齐泽连任（2011年），塞雷卡攻势（2012年12月）与蒂扬盖之团结'
      '政府，至塞雷卡攻占班吉（2013年3月24日）止。', short=MAND2),
    P(2013, 2016, 'The Séléka and the transition', '塞雷卡与过渡',
      'From the fall of Bangui (24 March 2013): Djotodia\'s Séléka regime and the transitional charter, the anti-balaka and the sectarian killings, the '
      'French operation Sangaris and MINUSCA, Samba-Panza\'s transition (January 2014), the Bangui Forum and the referendum of December 2015, until '
      'Touadéra\'s inauguration (30 March 2016).',
      '自班吉陷落（2013年3月24日）起：乔托迪亚之塞雷卡政权与过渡宪章，反巴拉卡与教派屠杀，法军“红蝴蝶”行动与联合国中非稳定团，桑巴-潘扎之过渡（2014年1月），班吉论坛与2015年12月'
      '公投，至图瓦德拉就职（2016年3月30日）止。', short=MAND2),
    P(2016, '', 'Touadéra\'s republic', '图瓦德拉之共和国',
      'From Touadéra\'s inauguration (30 March 2016) under the constitution of 2016 (premier-presidential, art. 53): the Khartoum peace accord (2019), Wagner '
      'and Russian instructors, the CPC rebels\' offensive (2020–2021), the constitution of 30 August 2023 (art. 86, seven-year terms without limit), '
      'Touadéra\'s third term (elected December 2025) with Moloua as prime minister.',
      '自图瓦德拉依2016年宪法（总理—总统制，第53条）就职（2016年3月30日）起：喀土穆和平协议（2019年），瓦格纳与俄罗斯教官，“变革爱国者联盟”叛军攻势（2020—2021年），2023年8月30日'
      '宪法（第86条，七年任期且不限连任），图瓦德拉第三任期（2025年12月当选），莫卢阿任总理。', short=MANDSP)],
    source=SRCCN[CAF], reason='re-phased (§1a)')
PHS[CAE] = d.rephase(CAE, [
    P(1976, 1979, 'Bokassa I', '博卡萨一世',
      'From the proclamation (4 December 1976): the imperial constitution, the coronation at Bangui (4 December 1977) costing about a third of the budget, '
      'Patassé and Maïdou as prime ministers, the schoolchildren\'s protests and the massacre at Ngaragba prison (April 1979), until Operation Caban (20–21 '
      'September 1979).',
      '自宣布帝国（1976年12月4日）起：帝国宪法，班吉加冕（1977年12月4日）耗费约三分之一预算，帕塔塞与马伊杜任总理，学生抗议与恩加拉巴监狱屠杀（1979年4月），至“卡邦”行动'
      '（1979年9月20—21日）止。', short=WHOLE)],
    source=SRCC[CAE], reason='re-phased (§1a)')
PHS[GAB] = d.rephase(GAB, [
    P(1960, 1967, 'M\'ba\'s presidency', '姆巴之总统任期',
      'From independence (17 August 1960): M\'ba prime minister and head of state, then president under the constitution of 21 February 1961, the coup of '
      '17–19 February 1964 reversed by French paratroopers, until his death (28 November 1967).',
      '自独立（1960年8月17日）起：姆巴先任总理兼国家元首，继依1961年2月21日宪法任总统，1964年2月17—19日政变为法国伞兵平定，至其去世（1967年11月28日）止。', short=MANDEP),
    P(1967, 1990, 'Bongo\'s PDG state', '邦戈之加蓬民主党国家',
      'From Bongo\'s succession (28 November 1967): the PDG the only party (March 1968), the oil and manganese economy, Mébiame as prime minister (1975–1990), '
      'the Transgabonais railway, until the National Conference (March–April 1990) restored several parties.',
      '自邦戈继任（1967年11月28日）起：加蓬民主党为唯一政党（1968年3月），石油与锰矿经济，梅比亚姆任总理（1975—1990年），横贯加蓬铁路，至全国会议（1990年3—4月）恢复多党止。'),
    P(1990, 2009, 'Multiparty Gabon under Omar Bongo', '奥马尔·邦戈治下之多党制加蓬',
      'From the National Conference (1990): the constitution of 26 March 1991 (president-parliamentary from the revision of 1994), the contested elections of '
      '1993, the Paris accords, term limits removed (2003), until Bongo\'s death (8 June 2009).',
      '自全国会议（1990年）起：1991年3月26日宪法（1994年修宪后为总统—议会制），1993年有争议之选举，巴黎协议，取消任期限制（2003年），至邦戈去世（2009年6月8日）止。'),
    P(2009, 2023, 'Ali Bongo\'s presidency', '阿里·邦戈之总统任期',
      'From Rogombé\'s interim and the election of August 2009: Ali Bongo\'s presidency, the post-election violence of 2016, his stroke (2018) and the '
      'attempted coup of January 2019, until his proclaimed re-election and the coup of 30 August 2023.',
      '自罗贡贝之临时任期与2009年8月选举起：阿里·邦戈之总统任期，2016年选后暴力，其中风（2018年）与2019年1月政变未遂，至宣布其连任与2023年8月30日政变止。', short=MANDE),
    P(2023, 2025, 'The transition of the CTRI', '过渡与恢复制度委员会之过渡',
      'From the coup of 30 August 2023: Oligui Nguema\'s Committee for the Transition and the Restoration of Institutions, Ndong Sima as acting prime minister, '
      'the national dialogue (April 2024) and the referendum on the constitution (16 November 2024), until Oligui Nguema\'s election and investiture (3 May '
      '2025).',
      '自2023年8月30日政变起：奥利吉·恩圭马之过渡与恢复制度委员会，恩东·西马任代理总理，全国对话（2024年4月）与宪法公投（2024年11月16日），至奥利吉·恩圭马当选并就职'
      '（2025年5月3日）止。', short=MAND2),
    P(2025, '', 'The Fifth Republic', '第五共和国',
      'From the investiture of 3 May 2025 under the constitution of 2024: a presidential system in which the president heads the government with a '
      'vice-president of the government, the prime minister abolished, and Oligui Nguema\'s Union of Builders (2025).',
      '自2025年5月3日依2024年宪法就职起：总统兼政府首脑、设政府副总统之总统制，废除总理，奥利吉·恩圭马之建设者民主联盟（2025年）。', short=MANDSP)],
    source=SRCCN[GAB], reason='re-phased (§1a)')
PHS[GNQ] = d.rephase(GNQ, [
    P(1968, 1971, 'The constitutional republic', '宪政共和国',
      'From independence (12 October 1968): Macías Nguema elected president under the constitution of 1968, the crisis with Spain and the flight of the '
      'Spanish community (1969), Ondó Edú\'s death and the failed coup of March 1969, until the decrees of 1971 that gave Macías full powers and the PUNT.',
      '自独立（1968年10月12日）起：马西埃·恩圭马依1968年宪法当选总统，与西班牙之危机及西班牙侨民出逃（1969年），翁多·埃杜之死与1969年3月政变未遂，至1971年授予马西埃全权之诸法令'
      '与国家统一工人党止。', short=MANDEP),
    P(1971, 1979, 'Macías Nguema\'s dictatorship', '马西埃·恩圭马之独裁',
      'From the decrees of 1971: the PUNT the only party, Macías president for life (1972) under the constitution of 1973, the terror against the educated '
      'and the Bubi, forced labour, the flight of about a third of the population, until Obiang\'s coup (3 August 1979).',
      '自1971年诸法令起：国家统一工人党为唯一政党，马西埃依1973年宪法为终身总统（1972年），对知识阶层与布比人之恐怖，强迫劳动，约三分之一人口出逃，至奥比昂政变（1979年8月3日）止。', short=MAND2),
    P(1979, 1982, 'The Supreme Military Council', '最高军事委员会',
      'From the coup of 3 August 1979: Obiang\'s Revolutionary and then Supreme Military Council, Macías\'s trial and execution (September 1979), until the '
      'constitution of 1982 and Obiang\'s seven-year term (October 1982).',
      '自1979年8月3日政变起：奥比昂之革命军事委员会继最高军事委员会，审判并处决马西埃（1979年9月），至1982年宪法与奥比昂之七年任期（1982年10月）止。', short=MAND2),
    P(1982, 1987, 'Obiang\'s personal rule', '奥比昂之个人统治',
      'From the constitution of 1982: Obiang as president with Seriche Bioko as prime minister, no parties, the CFA franc (1985) and the coup attempts of 1983 '
      'and 1986, until the founding of the PDGE (October 1987).',
      '自1982年宪法起：奥比昂任总统、塞里切·比奥科任总理，无政党，加入非洲法郎区（1985年），1983与1986年政变未遂，至赤道几内亚民主党成立（1987年10月）止。', short=MAND2),
    P(1987, 1991, 'The PDGE single party', '赤道几内亚民主党一党制',
      'From the PDGE (11 October 1987): the only legal party, Obiang\'s unopposed election (1989), until the multiparty constitution approved in November 1991.',
      '自赤道几内亚民主党成立（1987年10月11日）起：唯一合法政党，奥比昂无对手当选（1989年），至1991年11月通过多党宪法止。', short=MAND2),
    P(1991, '', 'The multiparty republic and the oil state', '多党共和国与石油国家',
      'From the constitution of 1991: a dominant PDGE and contested elections, the oil boom from 1996, the mercenary coup plot of 2004, the constitution of '
      '2012 with a vice-president (Teodoro Nguema Obiang Mangue from 2016), Obiang\'s re-elections, the capital moved to Ciudad de la Paz (2 January 2026) '
      'and Osa Nsue reappointed prime minister (June 2026).',
      '自1991年宪法起：赤道几内亚民主党独大与有争议之选举，1996年起石油繁荣，2004年雇佣兵政变阴谋，2012年宪法设副总统（2016年起为特奥多罗·恩圭马·奥比昂·曼盖），奥比昂连任，'
      '首都迁至拉巴斯城（2026年1月2日）及奥萨·恩苏埃再任总理（2026年6月）。', short=MANDSP)],
    source=SRCCN[GNQ], reason='re-phased (§1a)')
PHS[STP] = d.rephase(STP, [
    P(1975, 1990, 'The MLSTP state', '解放运动党国',
      'From independence (12 July 1975): the MLSTP the only party, nationalised plantations and Angolan and Cuban advisers, Trovoada\'s removal as prime '
      'minister (1979), the reforms and the IMF programme (1985–1987), the prime minister restored (1988), until the multiparty constitution approved by '
      'referendum (22 August 1990; promulgated 10 September).',
      '自独立（1975年7月12日）起：圣多美和普林西比解放运动为唯一政党，种植园国有化与安哥拉、古巴顾问，特罗瓦达被免总理（1979年），改革与国际货币基金组织计划（1985—1987年），恢复'
      '总理（1988年），至1990年8月22日公投通过多党宪法（9月10日颁布）止。', short=None),
    P(1990, 2003, 'The constitution of 1990', '1990年宪法',
      'From the constitution of 1990 (premier-presidential): the PCD\'s victory (1991), Trovoada\'s presidency and his conflicts with the prime ministers, '
      'the junta of 15–21 August 1995, de Menezes\'s election (2001), until the constitutional revision of January 2003 restricting the president\'s power '
      'to dismiss the government.',
      '自1990年宪法（总理—总统制）起：民主统一党获胜（1991年），特罗瓦达之总统任期及其与历任总理之冲突，1995年8月15—21日军政府，德梅内塞斯当选（2001年），至2003年1月修宪限制总统'
      '解散政府之权止。'),
    P(2003, '', 'The revised constitution', '修订宪法下之共和国',
      'From the revision of 2003: the junta of 16–23 July 2003, the joint oil zone with Nigeria, governments of the ADI and the MLSTP, Trovoada\'s fourth '
      'government dismissed (January 2025), Vila Nova\'s re-election (19 July 2026) and Ramos reappointed after the elections of September 2026.',
      '自2003年修宪起：2003年7月16—23日军政府，与尼日利亚之共同石油区，独立民主行动党与解放运动党轮流执政，特罗瓦达第四届政府遭解散（2025年1月），维拉·诺瓦连任（2026年7月19日），'
      '2026年9月选举后拉莫斯再任总理。')],
    source=SRCCN[STP], reason='re-phased (§1a)')

# (No relation from the Empire back to the republic: P01166 starts before P01261, V18; the restoration is the opening of P01166's second span.)

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [(' (head of state to ', '（国家元首，至'), (' (chairman of the CMRN and chief of state to ', '（全国复兴军事委员会主席兼国家元首，至'),
       (' (president of the Superior Military Council to ', '（最高军事委员会主席，至'), (' (president of the Provisional Council of State)', '（临时国务委员会主席）'),
       (' (president of the GUNT)', '（民族团结过渡政府主席）'), (' (president of the Command Council of the Armed Forces of the North to ', '（北方武装部队指挥委员会主席，至'),
       (' (chairman of the Supreme Military Council to ', '（最高军事委员会主席，至'), (' (chief of state of the transition from ', '（自'),
       (' (president of the CTRI to ', '（过渡与恢复制度委员会主席，至'), (' (transitional president to ', '（过渡总统，至'),
       (' (president of the Transitional Military Council)', '（过渡军事委员会主席）'), (' (Government of National Salvation, at Bardaï)', '（民族拯救政府，驻巴尔代）'),
       (' (interim to ', '（临时，至'), (' (acting to ', '（代理，至'), (' (acting from ', '（代理，自'), (' (one row through the junta of ', '（一行，跨越军政府，'),
       (' (interim)', '（临时）'), (' (transitional)', '（过渡）'), (' (proposed)', '（提名）'), (' (disputed)', '（有争议）'), (' (dismissed)', '（被免职）'),
       (' (fled)', '（出逃）'), (' (assassinated)', '（遇刺）'), (' (killed)', '（被杀）'), (' (deposed)', '（被废）'), (' (resigned)', '（辞职）'), (' (died)', '（卒）'),
       (' (acting)', '（代理）'), ('the same dates', '日期同'), ('not listed', '未列'), ('c. ', '约'), ('?', '？'), (' from ', '自'), (' to ', '至'), ('; ', '；'),
       (' and ', '与'), ('acting', '代理'), (', ', '，')]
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
SAME = 'the same dates'
HS, HG, MO, RV = 'head_of_state', 'head_of_government', 'monarch', 'rival_claimant'
PRS, PM = 'title.president', 'title.prime_minister'
ONE = ('head of government under the one-party state (A.3)', '一党制国家下之政府首脑（A.3）')
PROV = ('head of the government of the transition (gov.provisional, A.3)', '过渡政府首脑（临时政府，A.3）')
PREMP = ('prime minister under a premier-presidential constitution (A.3; S321 D1 a)', '总理—总统制宪法下之总理（A.3；S321 D1 a）')
def X2(xe, xz, base):
    return (f'{xe}; {base[0]}' if xe else base[0][0].upper() + base[0][1:], f'{xz}；{base[1]}' if xz else base[1])

# --- Cameroon: 2 rows checked; Assalé, Biya, Bello Bouba Maigari and Ayang added as prime ministers
assert len(d.rulers(CMR)) == 2
R(CMR, 'R021494', None, None, 1960, 1982, CE, '5 May 1960–6 November 1982 (resigned)', '1 January 1960–6 November 1982 (head of state to 5 May 1960)',
  x=('Prime minister and head of state from independence, president from 5 May 1960; UC, from 1966 the UNC, the single party (no separate party-leader row); resigned on health grounds',
     '自独立起任总理兼国家元首，1960年5月5日起任总统；喀麦隆联盟，1966年起为唯一政党喀麦隆民族联盟（不另列党领导人）；以健康为由辞职'))
R(CMR, 'R021495', None, None, 1982, None, CE, '6 November 1982–', SAME,
  x=('Ahidjo\'s constitutional successor; UNC, RDPC from 1985; re-elected 1984, 1988, 1992, 1997, 2004, 2011, 2018 and 12 October 2025 (sworn in 6 November 2025); prime ministers from 1991 not entered (art. 10: president-parliamentary, A.3; S321 D1 a: Hayatou, Achidi Achu, Musonge, Inoni, Yang, Ngute); in office in November 2026',
     '阿希乔之宪定继任者；喀麦隆民族联盟，1985年起为喀麦隆人民民主联盟；1984、1988、1992、1997、2004、2011、2018年及2025年10月12日连任（2025年11月6日就职）；1991年起之总理未录（第10条：总统—议会制，A.3；S321 D1 a：哈亚图、阿奇迪·阿丘、穆松格、伊诺尼、扬、恩古特）；2026年11月在任'),
  src=SRCCN[CMR])
R(CMR, None, 'Charles Assalé', '夏尔·阿萨莱', 1960, 1961, CE, '15 May 1960–1 October 1961', SAME,
  x=('UC; prime minister responsible to the National Assembly under the constitution of 1960 (gov.rep.parliamentary, A.3); then prime minister of East Cameroon to 1965 (a federated state, not entered)',
     '喀麦隆联盟；依1960年宪法任对国民议会负责之总理（议会共和制，A.3）；其后至1965年任东喀麦隆总理（联邦州，未录）'), title=PM, role=HG)
for nm, zh_, s_, e_, le_, we_, xe, xz in [
        ('Paul Biya', '保罗·比亚', 1975, 1982, '30 June 1975–6 November 1982', SAME, 'The office restored; became president', '恢复该职；后任总统'),
        ('Bello Bouba Maigari', '贝洛·布巴·迈加里', 1982, 1983, '6 November 1982–22 August 1983', SAME, 'Dismissed in the break with Ahidjo', '与阿希乔决裂时遭免'),
        ('Luc Ayang', '吕克·阿扬', 1983, 1984, '22 August 1983–25 January 1984', SAME, 'The office abolished on 25 January 1984 (restored 1991)', '1984年1月25日该职被废（1991年恢复）')]:
    R(CMR, None, nm, zh_, s_, e_, CE, le_, we_, x=X2(xe, xz, ONE), title=PM, role=HG)

# --- Chad: 6 rows checked (Mahamat Déby's split); Goukouni (1979), Lol Mahamat Choua, Ngardoum, Mahamat Déby as president, Goukouni's rival GUNT, the prime ministers of 1991–2018 and Halina added
assert len(d.rulers(TCD)) == 6
R(TCD, 'R021496', None, None, 1960, 1975, CE, '11 August 1960–13 April 1975 (assassinated)', '11 August 1960–13 April 1975 (head of state to 23 April 1962)',
  x=('Also prime minister to 1975 (no separate row); PPT, from 1973 the MNRCS, the single party; N\'Garta Tombalbaye from 30 August 1973; killed in the coup (Odingar\'s two days not entered)',
     '至1975年兼任总理（不另列）；乍得进步党，1973年起为全国文化社会革命运动，为唯一政党；1973年8月30日起称恩加尔塔·托姆巴尔巴耶；于政变中被杀（奥丁加尔两日未录）'))
R(TCD, 'R021497', None, None, 1975, 1979, CE, '15 April 1975–23 March 1979 (resigned)', '15 April 1975–23 March 1979 (president of the Superior Military Council to 12 May 1975)',
  x=('Head of the Superior Military Council, head of state from 12 May 1975 and president under the Fundamental Charter from 29 August 1978, with Habré as prime minister (not entered: military rule, A.3)',
     '最高军事委员会首脑，1975年5月12日起任国家元首，1978年8月29日起依《基本宪章》任总统，哈布雷任总理（未录：军人统治，A.3）'), title='title.head_of_state')
R(TCD, None, 'Goukouni Oueddei', '古库尼·韦戴', 1979, 1979, CE, '23 March–29 April 1979', '23 March–29 April 1979 (president of the Provisional Council of State)',
  x=('First time; FROLINAT-FAP; head of the Provisional Council of State under the Kano accord (37 days)', '第一次；民族解放阵线—人民武装部队；依卡诺协议任临时国务委员会首脑（37日）'), title='title.head_of_state', src=SRC[TCD] + ';' + RG)
R(TCD, None, 'Lol Mahamat Choua', '洛尔·马哈马特·舒阿', 1979, 1979, CE, '29 April–3 September 1979', SAME,
  x=('MPLT; president of the first Transitional Government of National Unity', '乍得人民解放运动；首届民族团结过渡政府主席'), title='title.president_of_the_gunt_chad', src=SRC[TCD] + ';' + RG)
R(TCD, 'R021498', None, None, 1979, 1982, CE, '3 September 1979–7 June 1982 (deposed)', '3 September 1979–7 June 1982 (president of the GUNT)',
  x=('Second time; president of the Provisional Administrative Committee and from 10 November 1979 of the GUNT under the Lagos accord; driven out by Habré', '第二次；依拉各斯协议任临时行政委员会主席，1979年11月10日起任民族团结过渡政府主席；为哈布雷逐走'),
  title='title.president_of_the_gunt_chad', src=SRC[TCD] + ';' + RG)
R(TCD, None, 'Djidingar Dono Ngardoum', '吉丁加尔·多诺·恩加尔杜姆', 1982, 1982, CE, '19 May–19 June 1982', SAME,
  x=('RUDT; prime minister of the GUNT in its last month (gov.provisional, A.3), kept by Habré for twelve days', '全国统一与民主联盟；民族团结过渡政府最后一月之总理（临时政府，A.3），哈布雷留任十二日'), title=PM, role=HG, src=SRC[TCD] + ';' + RG)
R(TCD, 'R021499', None, None, 1982, 1990, CE, '7 June 1982–2 December 1990 (deposed)', '7 June 1982–1 December 1990 (president of the Command Council of the Armed Forces of the North to 19 June 1982)',
  x=('FAN, from 1984 the UNIR; president of the Council of State to 21 October 1982, then president; personal rule (gov.personalist, A.3); fled before Déby\'s MPS; convicted of crimes against humanity at Dakar (2016)',
     '北方武装部队，1984年起为全国独立与革命联盟；至1982年10月21日任国务委员会主席，后任总统；个人统治（个人独裁，A.3）；于代比之爱国拯救运动进军前出逃；2016年于达喀尔被判危害人类罪'))
R(TCD, None, 'Goukouni Oueddei', '古库尼·韦戴', 1982, 1987, PB, 'not listed', 'October 1982–11 September 1987 (Government of National Salvation, at Bardaï)',
  x=('Third time, in rivalry: the GUNT claimed to be Chad\'s lawful government and held the north with Libyan troops (Bardaï, Faya-Largeau) until the Toyota War; Goukouni broke with Libya (1986–1987); Acheikh ibn Oumar (1987–1988) and Goukouni again (1988–1989) led it in exile, not entered (S321 D2 a; S217 R3 a; X1402)',
     '第三次，处对立：民族团结过渡政府自称乍得合法政府，借利比亚军队据有北部（巴尔代、法亚-拉若），至“丰田战争”；古库尼与利比亚决裂（1986—1987年）；阿谢赫·伊本·奥马尔（1987—1988年）与古库尼再度（1988—1989年）于流亡中领导之，未录（S321 D2 a；S217 R3 a；X1402）'),
  title='title.president_of_the_gunt_chad', role=RV, src=SRC[TCD] + ';' + RG)
R(TCD, 'R021500', None, None, 1990, 2021, CE, '2 December 1990–20 April 2021 (killed)', '2 December 1990–20 April 2021',
  x=('MPS; president of the Council of State to 4 March 1991 (Bawoyeu\'s one-day interim not entered); elected 1996, 2001, 2006, 2011, 2016, 2021; Idriss Déby Itno from 2006; killed at the front against FACT',
     '爱国拯救运动；至1991年3月4日任国务委员会主席（巴沃耶乌一日临时未录）；1996、2001、2006、2011、2016、2021年当选；2006年起称伊德里斯·代比·伊特诺；于对“乍得变革与和谐阵线”之前线阵亡'))
R(TCD, 'R021501', None, None, 2021, 2024, CE, '20 April 2021–23 May 2024 (transitional)', '20 April 2021–23 May 2024 (president of the Transitional Military Council)',
  x=('Head of the Transitional Military Council and from 10 October 2022 transitional president; the transitional prime ministers Padacké, Kebzabo and Masra not entered (military rule, A.3)',
     '过渡军事委员会首脑，2022年10月10日起任过渡总统；过渡总理帕达凯、凯布扎博与马斯拉未录（军人统治，A.3）'), title='title.transitional_president')
R(TCD, None, 'Mahamat Déby', '马哈马特·代比', 2024, None, CE, '23 May 2024–', SAME,
  x=('Elected 6 May 2024 (61%) under the constitution of 2023; MPS; marshal (2024); the revision of October 2025 gave seven-year terms without limit; in office in November 2026',
     '依2023年宪法于2024年5月6日当选（61%）；爱国拯救运动；元帅（2024年）；2025年10月修宪改为七年任期且不限连任；2026年11月在任'), src=SRCCN[TCD])
for nm, zh_, s_, e_, le_, we_, xe, xz, base in [
        ('Jean Alingué Bawoyeu', '让·阿林盖·巴沃耶乌', 1991, 1992, '4 March 1991–20 May 1992', SAME, 'UDR; the first prime minister of the National Charter', '民主共和联盟；《国家宪章》下首任总理', PROV),
        ('Joseph Yodoyman', '约瑟夫·约多伊曼', 1992, 1993, '20 May 1992–7 April 1993', SAME, 'ANDR', '全国民主复兴联盟', PROV),
        ('Fidèle Moungar', '菲德勒·蒙加尔', 1993, 1993, '7 April–6 November 1993', SAME, 'ACTUS; elected by the Sovereign National Conference', '乍得统一与社会主义行动党；由主权全国会议选出', PROV),
        ('Delwa Kassiré Koumakoye', '德尔瓦·卡西雷·库马科耶', 1993, 1995, '6 November 1993–8 April 1995', SAME, 'First time; RNDP', '第一次；全国发展与进步联盟', PROV),
        ('Koibla Djimasta', '科伊布拉·吉马斯塔', 1995, 1997, '8 April 1995–17 May 1997', SAME, 'UDR; prime minister under the transition and from 1996 under art. 79', '民主共和联盟；先于过渡期、1996年起依第79条任总理', PROV),
        ('Nassour Guelendouksia Ouaido', '纳苏尔·盖朗杜克西亚·瓦伊多', 1997, 1999, '17 May 1997–13 December 1999', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Nagoum Yamassoum', '纳古姆·亚马松', 1999, 2002, '13 December 1999–12 June 2002', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Haroun Kabadi', '哈龙·卡巴迪', 2002, 2003, '12 June 2002–24 June 2003', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Moussa Faki', '穆萨·法基', 2003, 2005, '24 June 2003–3 February 2005', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Pascal Yoadimnadji', '帕斯卡尔·约阿迪姆纳吉', 2005, 2007, '3 February 2005–23 February 2007 (died)', SAME, 'MPS; died in office (Younousmi\'s three-day interim not entered)', '爱国拯救运动；卒于任上（尤努斯米三日临时未录）', PREMP),
        ('Delwa Kassiré Koumakoye', '德尔瓦·卡西雷·库马科耶', 2007, 2008, '26 February 2007–15 April 2008', '26 February 2007–16 April 2008', 'Second time; RNDP', '第二次；全国发展与进步联盟', PREMP),
        ('Youssouf Saleh Abbas', '优素福·萨利赫·阿巴斯', 2008, 2010, '15 April 2008–5 March 2010', '16 April 2008–5 March 2010', 'Non-party', '无党派', PREMP),
        ('Emmanuel Nadingar', '埃马纽埃尔·纳丁加尔', 2010, 2013, '5 March 2010–21 January 2013', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Djimrangar Dadnadji', '吉姆朗加尔·达德纳吉', 2013, 2013, '21 January–21 November 2013', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Kalzeubet Pahimi Deubet', '卡尔泽贝·帕希米·德贝', 2013, 2016, '21 November 2013–15 February 2016', SAME, 'MPS', '爱国拯救运动', PREMP),
        ('Albert Pahimi Padacké', '阿尔贝·帕希米·帕达凯', 2016, 2018, '15 February 2016–4 May 2018', '15 February 2016–10 May 2018', 'RNDT; the office abolished by the constitution of 2018; transitional prime minister again 2021–2022 (not entered: military rule)', '全国乍得民主人士联盟；2018年宪法废除该职；2021—2022年再任过渡总理（未录：军人统治）', PREMP)]:
    R(TCD, None, nm, zh_, s_, e_, CE, le_, we_, x=X2(xe, xz, base), title=PM, role=HG, src=SRCC[TCD])
R(TCD, None, 'Allamaye Halina', '阿拉马耶·哈利纳', 2024, None, CE, '23 May 2024–', '24 May 2024–',
  x=('Non-party; reappointed after the legislature of 2025 and again with the government of 1 April 2026 (with a vice-prime minister); prime minister under art. 85 of the constitution of 2023 (premier-presidential, A.3; S321 D1 a); in office in November 2026',
     '无党派；2025年新议会后及2026年4月1日政府（设副总理）再获任命；依2023年宪法第85条任总理（总理—总统制，A.3；S321 D1 a）；2026年11月在任'), title=PM, role=HG, src=SRCCN[TCD])

# --- Central African Republic: 9 rows checked (Kolingba split); Kolingba as president, the prime ministers of the one-party, transitional and premier-presidential phases added
assert len(d.rulers(CAF)) == 9
R(CAF, 'R021476', None, None, 1960, 1966, CE, '14 August 1960–1 January 1966 (deposed)', '14 August 1960–1 January 1966 (acting to 12 November 1960)',
  x=('First time; president of the government from 1 May 1959; MESAN, the single party from November 1962 (no separate party-leader row)', '第一次；1959年5月1日起任政府总理；黑非洲社会进化运动，1962年11月起为唯一政党（不另列党领导人）'))
R(CAF, 'R021477', None, None, 1966, 1976, CE, '1 January 1966–4 December 1976', SAME,
  x=('Seized power in the Saint-Sylvestre coup and ruled through the MESAN; president for life (1972), marshal (1974); became emperor (P01261)', '于“圣西尔维斯特”政变夺权，经黑非洲社会进化运动统治；终身总统（1972年），元帅（1974年）；后称帝（P01261）'))
R(CAF, 'R022535', None, None, 1979, 1981, CE, '21 September 1979–1 September 1981 (deposed)', SAME,
  x=('Second time; restored by French troops; founder of the UDC (1980); elected March 1981 (disputed)', '第二次；由法军扶复位；中非民主联盟创建者（1980年）；1981年3月当选（有争议）'))
R(CAF, 'R022536', None, None, 1981, 1985, CE, '1 September 1981–21 September 1985', '1 September 1981–22 October 1993 (chairman of the CMRN and chief of state to 21 September 1985)',
  x=('Chairman of the Military Committee for National Recovery after the coup; also head of government (no prime minister 1981–1991)', '政变后任全国复兴军事委员会主席；兼政府首脑（1981—1991年无总理）'), title='title.chairman_of_the_cmrn_car')
R(CAF, None, 'André Kolingba', '安德烈·科林巴', 1985, 1993, CE, '21 September 1985–22 October 1993', '1 September 1981–22 October 1993',
  x=('Head of state after the CMRN was dissolved, president under the constitution of 1986 and founder of the RDC (the single party to 1991); lost the election of 1993', '全国复兴军事委员会解散后任国家元首，依1986年宪法任总统，中非民主联合会创建者（至1991年为唯一政党）；于1993年选举中落败'))
R(CAF, 'R022537', None, None, 1993, 2003, CE, '22 October 1993–15 March 2003 (deposed)', SAME,
  x=('MLPC; elected 1993 and 1999; prime ministers under the constitution of 1995 not entered (president-parliamentary, A.3; S321 D1 a: Mandaba, Koyambounou, Ngoupandé, Gbezera-Bria, Dologuélé, Ziguélé)',
     '中非人民解放运动；1993与1999年当选；1995年宪法下之总理未录（总统—议会制，A.3；S321 D1 a：曼达巴、科扬布努、恩古潘德、格贝泽拉-布里亚、多洛盖莱、齐盖莱）'))
R(CAF, 'R022538', None, None, 2003, 2013, CE, '15 March 2003–24 March 2013 (deposed)', SAME,
  x=('Took Bangui by force; elected 2005 and 2011 under the constitution of 2004; KNK from 2009; prime ministers 2005–2013 not entered (art. 40: "à tout moment", A.3; S321 D1 a: Doté, Touadéra)',
     '以武力攻占班吉；依2004年宪法于2005与2011年当选；2009年起属“为劳动而劳动”全国统一党；2005—2013年总理未录（第40条：“随时”，A.3；S321 D1 a：多泰、图瓦德拉）'))
R(CAF, 'R022539', None, None, 2013, 2014, CE, '24 March 2013–10 January 2014 (resigned)', '24 March 2013–10 January 2014 (chief of state of the transition from 18 July 2013)',
  x=('Leader of the Séléka; self-proclaimed president, then head of state of the transition under the charter of July 2013; resigned at N\'Djamena (Nguendet\'s 13 days not entered)', '塞雷卡领导人；自封总统，继依2013年7月宪章任过渡期国家元首；于恩贾梅纳辞职（恩根代13日未录）'),
  title='title.head_of_state_of_the_transition_car')
R(CAF, 'R022540', None, None, 2014, 2016, CE, '23 January 2014–30 March 2016', SAME,
  x=('Elected by the National Transitional Council; the first woman head of state of the country', '由全国过渡委员会选出；该国首位女性国家元首'), title='title.head_of_state_of_the_transition_car')
R(CAF, 'R022541', None, None, 2016, None, CE, '30 March 2016–', SAME,
  x=('Elected 2015–2016, 2020–2021 and December 2025 (third term under the constitution of 2023, invested in 2026); MCU from 2018; in office in November 2026', '2015—2016、2020—2021年及2025年12月当选（依2023年宪法之第三任期，2026年就职）；2018年起属团结之心运动；2026年11月在任'), src=SRCCN[CAF])
for nm, zh_, s_, e_, le_, we_, xe, xz, base in [
        ('Elisabeth Domitien', '伊丽莎白·多米蒂安', 1975, 1976, '2 January 1975–7 April 1976 (dismissed)', '6 June 1974–4 April 1976', 'MESAN; the first woman prime minister in Africa', '黑非洲社会进化运动；非洲首位女总理', ONE),
        ('Ange-Félix Patassé', '昂热-费利克斯·帕塔塞', 1976, 1976, '5 September–3 December 1976', '5 September 1976–14 July 1978', 'First time; MESAN; prime minister of the Empire to 1978 (not entered, D4 a)', '第一次；黑非洲社会进化运动；1978年前任帝国总理（未录，D4 a）', ONE),
        ('Bernard Ayandho', '贝尔纳·阿扬多', 1979, 1980, '26 September 1979–22 August 1980', '24 September 1979–12 November 1980', 'MESAN, then UDC (Maïdou\'s five days not entered)', '黑非洲社会进化运动，后为中非民主联盟（马伊杜五日未录）', ONE),
        ('Jean-Pierre Lebouder', '让-皮埃尔·勒布德', 1980, 1981, '12 November 1980–4 April 1981', '12 November 1980–3 April 1981', 'UDC', '中非民主联盟', ONE),
        ('Simon Narcisse Bozanga', '西蒙·纳西斯·博藏加', 1981, 1981, '4 April–1 September 1981 (deposed)', '3 April–1 September 1981', 'UDC; overthrown with Dacko', '中非民主联盟；随达科被推翻', ONE),
        ('Édouard Frank', '爱德华·弗朗克', 1991, 1992, '15 March 1991–4 December 1992', SAME, 'RDC; the first prime minister of the opening', '中非民主联合会；开放后首任总理', PROV),
        ('Timothée Malendoma', '蒂莫泰·马朗多马', 1992, 1993, '4 December 1992–26 February 1993 (dismissed)', SAME, 'Forum Civique', '公民论坛', PROV),
        ('Enoch Dérant Lakoué', '埃诺克·德朗·拉库埃', 1993, 1993, '26 February–25 October 1993', '26 February–24 October 1993', 'PSD', '社会民主党', PROV),
        ('Abel Goumba', '阿贝尔·贡巴', 2003, 2003, '23 March–11 December 2003', '23 March–12 December 2003', 'FPP; acting head of the government council in 1959', '爱国进步阵线；1959年曾代理政府会议首脑', PROV),
        ('Célestin Gaombalet', '塞莱斯坦·加翁巴莱', 2003, 2005, '12 December 2003–11 June 2005', SAME, 'Non-party', '无党派', PROV),
        ('Nicolas Tiangaye', '尼古拉·蒂扬盖', 2013, 2014, '17 January 2013–10 January 2014 (resigned)', '17 January 2013–25 January 2014', 'The opposition\'s prime minister under the Libreville accords, kept by the Séléka; resigned with Djotodia', '依利伯维尔协议出任之反对派总理，为塞雷卡留任；与乔托迪亚同辞', PROV),
        ('André Nzapayeké', '安德烈·恩扎帕耶凯', 2014, 2014, '25 January–10 August 2014', '25 January–14 August 2014', 'Non-party', '无党派', PROV),
        ('Mahamat Kamoun', '马哈马特·卡蒙', 2014, 2016, '10 August 2014–2 April 2016', '14 August 2014–2 April 2016', 'Non-party; the first Muslim prime minister', '无党派；首位穆斯林总理', PROV),
        ('Simplice Sarandji', '森普利斯·萨兰吉', 2016, 2019, '2 April 2016–27 February 2019', SAME, 'KNK, then MCU', '“为劳动而劳动”全国统一党，后为团结之心运动', PREMP),
        ('Firmin Ngrébada', '菲尔曼·恩格雷巴达', 2019, 2021, '27 February 2019–15 June 2021', SAME, 'MCU', '团结之心运动', PREMP),
        ('Henri-Marie Dondra', '亨利-马里·东德拉', 2021, 2022, '15 June 2021–7 February 2022', '15 June 2021–9 February 2022', 'Non-party', '无党派', PREMP)]:
    R(CAF, None, nm, zh_, s_, e_, CE, le_, we_, x=X2(xe, xz, base), title=PM, role=HG, src=SRCC[CAF] if base is PREMP else SRC[CAF])
R(CAF, None, 'Félix Moloua', '费利克斯·莫卢阿', 2022, None, CE, '7 February 2022–', '9 February 2022–',
  x=('MCU; reappointed on 15 May 2026 under the constitution of 2023 (art. 86); prime minister under a premier-presidential constitution (A.3; S321 D1 a); in office in November 2026',
     '团结之心运动；2026年5月15日依2023年宪法（第86条）再获任命；总理—总统制宪法下之总理（A.3；S321 D1 a）；2026年11月在任'), title=PM, role=HG, src=SRCCN[CAF])

# --- Central African Empire: 1 row checked
assert len(d.rulers(CAE)) == 1
R(CAE, 'R022362', 'Bokassa I', '博卡萨一世', 1976, 1979, CE, '4 December 1976–21 September 1979 (deposed)', '4 December 1976–20 September 1979',
  x=('Jean-Bédel Bokassa, "Emperor of Central Africa by the will of the Central African people, united within the MESAN"; crowned 4 December 1977; deposed by French troops while in Libya; the prime ministers Patassé (1976–1978) and Maïdou (1978–1979) not entered (art. 38, "à tout moment": autocratic monarchy, A.3; S321 D4 a)',
     '让-贝德尔·博卡萨，“依团结于黑非洲社会进化运动之中非人民意志之中非皇帝”；1977年12月4日加冕；访利比亚时为法军所废；总理帕塔塞（1976—1978年）与马伊杜（1978—1979年）未录（第38条“随时”：君主专制，A.3；S321 D4 a）'),
  title='title.emperor', role=MO, src=SRCC[CAE])

# --- Gabon: 5 rows checked (Oligui's split); Oligui as president and Mébiame added
assert len(d.rulers(GAB)) == 5
R(GAB, 'R021517', None, None, 1960, 1967, CE, '17 August 1960–28 November 1967 (died)', '17 August 1960–28 November 1967 (head of state to 21 February 1961)',
  x=('Prime minister and head of state at independence, president from 21 February 1961; BDG; the coup of 17–19 February 1964 (the Revolutionary Committee and Aubame, two days, not entered) reversed by French troops',
     '独立时任总理兼国家元首，1961年2月21日起任总统；加蓬民主集团；1964年2月17—19日政变（革命委员会与奥巴梅两日未录）为法军平定'))
R(GAB, 'R021518', 'Omar Bongo', '奥马尔·邦戈', 1967, 2009, CE, '28 November 1967–8 June 2009 (died)', SAME,
  x=('Vice-president who succeeded M\'ba; founder of the PDG, the single party 1968–1990; Albert-Bernard Bongo to 1973, Omar Bongo Ondimba from 2003; prime ministers from 1990 not entered (art. 15: president-parliamentary, A.3; S321 D1 a); Divungi Di Ndinge acted for him in his last illness (6 May–8 June 2009, not entered)',
     '继姆巴之副总统；加蓬民主党创建者，该党1968—1990年为唯一政党；1973年前称阿尔贝-贝尔纳·邦戈，2003年起称奥马尔·邦戈·翁丁巴；1990年起之总理未录（第15条：总统—议会制，A.3；S321 D1 a）；其病重时由迪文吉·迪恩丁盖代理（2009年5月6日—6月8日，未录）'))
R(GAB, 'R021519', None, None, 2009, 2009, CE, '10 June–16 October 2009 (interim)', SAME,
  x=('President of the Senate, interim president until the election', '参议院议长，至选举前任临时总统'), acting=T)
R(GAB, 'R021520', None, None, 2009, 2023, CE, '16 October 2009–30 August 2023 (deposed)', SAME,
  x=('PDG; elected 2009 and 2016; Maganga-Moussavou acted during his illness (2018–2019, not entered); deposed hours after his proclaimed re-election', '加蓬民主党；2009与2016年当选；其病中由马甘加-穆萨武代理（2018—2019年，未录）；于宣布连任数小时后被废'))
R(GAB, 'R021521', None, None, 2023, 2025, CE, '30 August 2023–3 May 2025 (transitional)', '30 August 2023–3 May 2025 (president of the CTRI to 4 September 2023)',
  x=('Head of the Committee for the Transition and the Restoration of Institutions, transitional president from 4 September 2023; the acting prime minister Ndong Sima not entered (military rule, A.3)',
     '过渡与恢复制度委员会首脑，2023年9月4日起任过渡总统；代理总理恩东·西马未录（军人统治，A.3）'), title='title.transitional_president')
R(GAB, None, 'Brice Oligui Nguema', '布里斯·奥利吉·恩圭马', 2025, None, CE, '3 May 2025–', SAME,
  x=('Elected 12 April 2025 (94.85%) under the constitution of 2024, president and head of government (art. 69); founder of the UDB (2025); in office in November 2026',
     '依2024年宪法于2025年4月12日当选（94.85%），总统兼政府首脑（第69条）；建设者民主联盟创建者（2025年）；2026年11月在任'), src=SRCCN[GAB])
R(GAB, None, 'Léon Mébiame', '莱昂·梅比亚姆', 1975, 1990, CE, '16 April 1975–3 May 1990', SAME,
  x=X2('PDG; the office restored after fourteen years', 'PDG；该职于十四年后恢复', ONE), title=PM, role=HG)

# --- Equatorial Guinea: 2 rows checked (Obiang's split); Obiang as president and Seriche Bioko added
assert len(d.rulers(GNQ)) == 2
R(GNQ, 'R021959', 'Francisco Macías Nguema', '弗朗西斯科·马西埃·恩圭马', 1968, 1979, CE, '12 October 1968–3 August 1979 (deposed)', SAME,
  x=('IPGE, from 1970 the PUNT, the single party; president for life (1972); Masie Nguema Biyogo Ñegue Ndong from 1976; executed after trial (29 September 1979)',
     '赤道几内亚人民理念党，1970年起为唯一政党国家统一工人党；终身总统（1972年）；1976年起称马西埃·恩圭马·比约戈·涅盖·恩东；受审后被处决（1979年9月29日）'))
R(GNQ, 'R021960', None, None, 1979, 1982, CE, '3 August 1979–12 October 1982', '3 August 1979– (chairman of the Supreme Military Council to 12 October 1982)',
  x=('Chairman of the Revolutionary Military Council to 25 August 1979, then of the Supreme Military Council', '至1979年8月25日任革命军事委员会主席，继任最高军事委员会主席'), title='title.chairman_of_the_smc_equatorial_guinea')
R(GNQ, None, 'Teodoro Obiang Nguema Mbasogo', '特奥多罗·奥比昂·恩圭马·姆巴索戈', 1982, None, CE, '12 October 1982–', '3 August 1979–',
  x=('President under the constitution of 1982; founder of the PDGE (1987), the single party to 1991; re-elected 1989, 1996, 2002, 2009, 2016, 2022; prime ministers from 1991 not entered (art. 39 f: appointed and revoked by the president, A.3; S321 D1 a); in office in November 2026',
     '依1982年宪法任总统；赤道几内亚民主党创建者（1987年），该党至1991年为唯一政党；1989、1996、2002、2009、2016、2022年连任；1991年起之总理未录（第39条f款：由总统任免，A.3；S321 D1 a）；2026年11月在任'), src=SRCCN[GNQ])
R(GNQ, None, 'Cristino Seriche Bioko', '克里斯蒂诺·塞里切·比奥科', 1987, 1991, CE, '15 August 1982–4 March 1992', '12 October 1982–23 January 1992',
  x=X2('One row from 1987: prime minister from 1982, entered only while the PDGE was the single party (1987–1991; personal rule 1982–1987 and a president-parliamentary prime minister from 1991 are not entered, A.3)',
       '自1987年起一行：1982年起任总理，仅录赤道几内亚民主党为唯一政党期间（1987—1991年；1982—1987年个人统治与1991年起总统—议会制下之总理不录，A.3）', ONE), title=PM, role=HG)

# --- São Tomé and Príncipe: 6 rows checked; d'Alva, Trovoada's second row cut at the junta, and the prime ministers added
assert len(d.rulers(STP)) == 6
R(STP, 'R022276', None, None, 1975, 1991, CE, '12 July 1975–4 March 1991', SAME,
  x=('First time; MLSTP, the single party to 1990 (no separate party-leader row)', '第一次；圣多美和普林西比解放运动，至1990年为唯一政党（不另列党领导人）'))
R(STP, None, 'Leonel Mário d\'Alva', '莱昂内尔·马里奥·达尔瓦', 1991, 1991, CE, '4 March–3 April 1991 (acting)', '4 March–3 April 1991 (interim)',
  x=('President of the National Assembly, acting president until Trovoada took office', '国民议会议长，于特罗瓦达就职前代理总统'), acting=T)
R(STP, 'R022277', None, None, 1991, 2001, CE, '3 April 1991–3 September 2001', '3 April 1991–3 September 2001 (one row through the junta of 15–21 August 1995)',
  x=('Elected 1991 (independent) and 1996 (ADI); deposed by Quintas de Almeida\'s junta for six days (15–21 August 1995, not entered: under a month) and restored', '1991年（无党派）与1996年（独立民主行动党）当选；为金塔斯·德阿尔梅达之军政府废黜六日（1995年8月15—21日，未录：不足一月）后复位'))
R(STP, 'R022278', None, None, 2001, 2011, CE, '3 September 2001–3 September 2011', '3 September 2001–3 September 2011 (one row through the junta of 16–23 July 2003)',
  x=('MDFM-PL; deposed by Fernando Pereira\'s junta while abroad for a week (16–23 July 2003, not entered) and restored; re-elected 2006', '民主变革力量运动—自由党；出访时为费尔南多·佩雷拉之军政府废黜一周（2003年7月16—23日，未录）后复位；2006年连任'))
R(STP, 'R022279', None, None, 2011, 2016, CE, '3 September 2011–3 September 2016', SAME, x=('Second time; independent', '第二次；无党派'))
R(STP, 'R022280', None, None, 2016, 2021, CE, '3 September 2016–2 October 2021', SAME, x=('ADI; twice prime minister (1994, 2001–2002)', '独立民主行动党；曾两任总理（1994年、2001—2002年）'))
R(STP, 'R022281', None, None, 2021, None, CE, '2 October 2021–', SAME,
  x=('ADI to 2026; dismissed Trovoada\'s government (6 January 2025); re-elected on 19 July 2026 (55.88%) with the MLSTP\'s backing; in office in November 2026', '至2026年属独立民主行动党；解散特罗瓦达政府（2025年1月6日）；获解放运动支持于2026年7月19日连任（55.88%）；2026年11月在任'), src=SRCN[STP])
for nm, zh_, s_, e_, le_, we_, xe, xz, base in [
        ('Miguel Trovoada', '米格尔·特罗瓦达', 1975, 1979, '12 July 1975–9 April 1979 (dismissed)', SAME, 'MLSTP; removed and later exiled; president 1991–2001', '解放运动；被免职后流亡；1991—2001年任总统', ONE),
        ('Celestino Rocha da Costa', '塞莱斯蒂诺·罗沙·达科斯塔', 1988, 1990, '8 January 1988–7 February 1991', SAME, 'MLSTP; the office restored; one row to 1990 (the multiparty constitution; his last months under it not entered)', '解放运动；恢复该职；一行至1990年（多党宪法；其后数月不录）', ONE)]:
    R(STP, None, nm, zh_, s_, e_, CE, le_, we_, x=X2(xe, xz, base), title=PM, role=HG)
for nm, zh_, s_, e_, le_, we_, xe, xz in [
        ('Daniel Daio', '丹尼尔·达约', 1991, 1992, '7 February 1991–16 May 1992 (dismissed)', SAME, 'PCD; the first prime minister of the multiparty constitution', '民主统一党；多党宪法下首任总理'),
        ('Norberto Costa Alegre', '诺尔贝托·科斯塔·阿莱格雷', 1992, 1994, '16 May 1992–2 July 1994 (dismissed)', SAME, 'PCD', '民主统一党'),
        ('Evaristo Carvalho', '埃瓦里斯托·卡瓦略', 1994, 1994, '7 July–25 October 1994', SAME, 'First time; non-party, then ADI', '第一次；无党派，后属独立民主行动党'),
        ('Carlos Graça', '卡洛斯·格拉萨', 1994, 1995, '25 October 1994–31 December 1995', '25 October 1994–31 December 1995 (one row through the junta of 15–21 August 1995)', 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Armindo Vaz d\'Almeida', '阿明多·瓦斯·达尔梅达', 1995, 1996, '31 December 1995–19 November 1996', SAME, 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Raul Bragança Neto', '劳尔·布拉干萨·内托', 1996, 1999, '19 November 1996–5 January 1999', SAME, 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Guilherme Posser da Costa', '吉列尔梅·波塞尔·达科斯塔', 1999, 2001, '5 January 1999–26 September 2001', '5 January 1999–18 September 2001', 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Evaristo Carvalho', '埃瓦里斯托·卡瓦略', 2001, 2002, '26 September 2001–28 March 2002', SAME, 'Second time; ADI', '第二次；独立民主行动党'),
        ('Gabriel Costa', '加布里埃尔·科斯塔', 2002, 2002, '28 March–7 October 2002', SAME, 'First time; non-party', '第一次；无党派'),
        ('Maria das Neves', '玛丽亚·达斯内维斯', 2002, 2004, '7 October 2002–18 September 2004', '7 October 2002–18 September 2004 (one row through the junta of 16–23 July 2003)', 'MLSTP-PSD; the first woman prime minister', '解放运动—社会民主党；首位女总理'),
        ('Damião Vaz d\'Almeida', '达米昂·瓦斯·达尔梅达', 2004, 2005, '18 September 2004–8 June 2005', SAME, 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Maria do Carmo Silveira', '玛丽亚·多卡尔莫·西尔韦拉', 2005, 2006, '8 June 2005–21 April 2006', SAME, 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Tomé Vera Cruz', '托梅·维拉·克鲁斯', 2006, 2008, '21 April 2006–14 February 2008', SAME, 'MDFM-PL', '民主变革力量运动—自由党'),
        ('Patrice Trovoada', '帕特里斯·特罗瓦达', 2008, 2008, '14 February–22 June 2008', SAME, 'First time; ADI', '第一次；独立民主行动党'),
        ('Joaquim Rafael Branco', '若阿金·拉斐尔·布朗库', 2008, 2010, '22 June 2008–14 August 2010', SAME, 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Patrice Trovoada', '帕特里斯·特罗瓦达', 2010, 2012, '14 August 2010–12 December 2012', SAME, 'Second time; ADI', '第二次；独立民主行动党'),
        ('Gabriel Costa', '加布里埃尔·科斯塔', 2012, 2014, '12 December 2012–25 December 2014', '12 December 2012–29 November 2014', 'Second time; UDD, backed by the MLSTP-PSD', '第二次；民主与发展联盟，获解放运动—社会民主党支持'),
        ('Patrice Trovoada', '帕特里斯·特罗瓦达', 2014, 2018, '25 December 2014–3 December 2018', '29 November 2014–3 December 2018', 'Third time; ADI', '第三次；独立民主行动党'),
        ('Jorge Bom Jesus', '若热·邦热苏斯', 2018, 2022, '3 December 2018–10 November 2022', '3 December 2018–11 November 2022', 'MLSTP-PSD', '解放运动—社会民主党'),
        ('Patrice Trovoada', '帕特里斯·特罗瓦达', 2022, 2025, '11 November 2022–6 January 2025 (dismissed)', '11 November 2022–14 January 2025', 'Fourth time; ADI; his government dismissed by the president under art. 117(2) (Ilza Amado Vaz, proposed for three days, not entered)', '第四次；独立民主行动党；其政府遭总统依第117条第2款解散（伊尔扎·阿马多·瓦斯获提名三日，未录）')]:
    R(STP, None, nm, zh_, s_, e_, CE, le_, we_, x=X2(xe, xz, PREMP), title=PM, role=HG, src=SRCC[STP])
R(STP, None, 'Américo Ramos', '阿梅里科·拉莫斯', 2025, None, CE, '12 January 2025–', '14 January 2025–',
  x=('ADI; reappointed (decree no. 32/2026) after the elections of 27 September 2026, heading the 20th constitutional government; prime minister under a premier-presidential constitution (A.3; S321 D1 a); in office in November 2026',
     '独立民主行动党；2026年9月27日选举后再获任命（第32/2026号总统令），领导第二十届宪政政府；总理—总统制宪法下之总理（A.3；S321 D1 a）；2026年11月在任'), title=PM, role=HG, src=SRCCN[STP])

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=CE, src=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src or SRC[pid_])
GT = 'government_type'
PREM = ('Premier-presidential: the president ends the prime minister\'s functions only on the government\'s resignation or a censure vote (A.3; S321 D1 a)',
        '总理—总统制：总统仅于政府辞职或不信任投票后终止总理职务（A.3；S321 D1 a）')
PPAR = ('President-parliamentary: the president appoints and dismisses the prime minister (A.3; S321 D1 a)', '总统—议会制：总统任免总理（A.3；S321 D1 a）')
GOV = {
    CMR: [('gov.rep.parliamentary', 1960, 1961, 'The constitution of 1960: a president elected by the assembly and a prime minister responsible to it', '1960年宪法：议会选出之总统与对其负责之总理'),
          ('gov.rep.presidential', 1961, 1966, 'The federal constitution: a federal president and vice-president, with prime ministers only in the federated states', '联邦宪法：联邦总统与副总统，仅联邦州设总理'),
          ('gov.party', 1966, 1972, 'The UNC, the only legal party from 1966', '喀麦隆民族联盟，1966年起为唯一合法政党'),
          ('gov.party', 1972, 1982, 'The UNC party-state of the United Republic', '联合共和国之喀麦隆民族联盟党国'),
          ('gov.party', 1982, 1990, 'The UNC, from 1985 the RDPC, the only legal party', '喀麦隆民族联盟，1985年起为喀麦隆人民民主联盟，唯一合法政党'),
          ('gov.rep.semi_presidential', 1990, 2008, PPAR[0] + ' (the revisions of 1991; art. 10 of 1996)', PPAR[1] + '（1991年修宪；1996年第10条）', PB),
          ('gov.rep.semi_presidential', 2008, '', PPAR[0] + ' (art. 10 of 1996)', PPAR[1] + '（1996年第10条）')],
    TCD: [('gov.party', 1960, 1975, 'The PPT, the only legal party from January 1962 (dominant from independence)', '乍得进步党，1962年1月起为唯一合法政党（独立起即居主导）'),
          ('gov.military', 1975, 1979, 'The Superior Military Council', '最高军事委员会'),
          ('gov.provisional', 1979, 1982, 'The Transitional Government of National Unity under the Kano and Lagos accords', '依卡诺与拉各斯协议之民族团结过渡政府'),
          ('gov.personalist', 1982, 1990, 'Habré\'s personal rule through the FAN, the DDS and from 1984 the UNIR', '哈布雷经北方武装部队、文献与安全局及1984年起之全国独立与革命联盟实行个人统治'),
          ('gov.provisional', 1990, 1996, 'The National Charter of 1991 and the transition of the Sovereign National Conference', '1991年《国家宪章》与主权全国会议之过渡'),
          ('gov.rep.semi_presidential', 1996, 2018, PREM[0] + ' (art. 79 of 1996)', PREM[1] + '（1996年第79条）'),
          ('gov.rep.presidential', 2018, 2021, 'The constitution of 2018: a president as head of government, the prime minister abolished', '2018年宪法：总统兼政府首脑，废除总理'),
          ('gov.military', 2021, 2024, 'The Transitional Military Council and the military-led transition', '过渡军事委员会与军方主导之过渡'),
          ('gov.rep.semi_presidential', 2024, '', PREM[0] + ' (art. 85 of 2023, version of 2025)', PREM[1] + '（2023年宪法第85条，2025年版）')],
    CAF: [('gov.party', 1960, 1966, 'The MESAN, the only legal party from November 1962', '黑非洲社会进化运动，1962年11月起为唯一合法政党'),
          ('gov.party', 1966, 1976, 'Bokassa\'s rule through the MESAN, the only legal party', '博卡萨经唯一合法政党黑非洲社会进化运动统治'),
          ('gov.party', 1979, 1981, 'The MESAN, renamed UDC (1980), the only party until the constitution of February 1981', '黑非洲社会进化运动，1980年改称中非民主联盟，至1981年2月宪法为唯一政党'),
          ('gov.military', 1981, 1986, 'The Military Committee for National Recovery', '全国复兴军事委员会'),
          ('gov.party', 1986, 1991, 'The RDC, the only legal party under the constitution of 1986', '1986年宪法下唯一合法政党中非民主联合会'),
          ('gov.provisional', 1991, 1993, 'The transition to several parties with prime ministers of the opening', '向多党制过渡，设开放期总理'),
          ('gov.rep.semi_presidential', 1993, 2003, PPAR[0] + ' (the constitution of 1995)', PPAR[1] + '（1995年宪法）'),
          ('gov.provisional', 2003, 2005, 'Bozizé\'s transitional regime and the National Transitional Council', '博齐泽之过渡政权与全国过渡委员会'),
          ('gov.rep.semi_presidential', 2005, 2013, PPAR[0] + ' (art. 40 of 2004: "à tout moment")', PPAR[1] + '（2004年第40条：“随时”）'),
          ('gov.provisional', 2013, 2016, 'The transitional charter of 2013 and the National Transitional Council', '2013年过渡宪章与全国过渡委员会'),
          ('gov.rep.semi_presidential', 2016, '', PREM[0] + ' (art. 53 of 2016, art. 86 of 2023)', PREM[1] + '（2016年第53条，2023年第86条）')],
    CAE: [('gov.mon.absolute', 1976, 1979, 'The emperor\'s rule under the imperial constitution, able to end the prime minister\'s functions "à tout moment" (art. 38; S321 D4 a)', '皇帝依帝国宪法统治，可“随时”终止总理职务（第38条；S321 D4 a）')],
    GAB: [('gov.rep.presidential', 1960, 1967, 'The constitution of 1961: a president as head of government (M\'ba prime minister and head of state to February 1961)', '1961年宪法：总统兼政府首脑（姆巴至1961年2月任总理兼国家元首）'),
          ('gov.party', 1967, 1990, 'The PDG, the only legal party from March 1968', '加蓬民主党，1968年3月起为唯一合法政党'),
          ('gov.rep.semi_presidential', 1990, 2009, PPAR[0] + ' (art. 15 of 1991 as revised in 1994)', PPAR[1] + '（1991年宪法第15条，1994年修订）'),
          ('gov.rep.semi_presidential', 2009, 2023, PPAR[0] + ' (art. 15)', PPAR[1] + '（第15条）'),
          ('gov.military', 2023, 2025, 'The Committee for the Transition and the Restoration of Institutions', '过渡与恢复制度委员会'),
          ('gov.rep.presidential', 2025, '', 'The constitution of 2024: the president heads the government with a vice-president of the government (art. 69)', '2024年宪法：总统领导政府，设政府副总统（第69条）')],
    GNQ: [('gov.rep.presidential', 1968, 1971, 'The constitution of 1968: an elected president with several parties', '1968年宪法：多党制下之民选总统'),
          ('gov.party', 1971, 1979, 'The PUNT, the state party from 1970–1971', '国家统一工人党，1970—1971年起为国家政党'),
          ('gov.military', 1979, 1982, 'The Supreme Military Council', '最高军事委员会'),
          ('gov.personalist', 1982, 1987, 'Obiang\'s rule under the constitution of 1982 without parties', '1982年宪法下无政党之奥比昂统治'),
          ('gov.party', 1987, 1991, 'The PDGE, the only legal party', '赤道几内亚民主党，唯一合法政党'),
          ('gov.rep.presidential', 1991, '', 'A dominant-party presidential republic: the prime minister appointed and revoked by the president (art. 39 f; S321 D1 a)', '一党独大之总统制共和国：总理由总统任免（第39条f款；S321 D1 a）')],
    STP: [('gov.party', 1975, 1990, 'The MLSTP, the only party under the constitution of 1975', '1975年宪法下唯一政党圣多美和普林西比解放运动'),
          ('gov.rep.semi_presidential', 1990, 2003, PREM[0] + ' (the constitution of 1990; the text of 1990 not read)', PREM[1] + '（1990年宪法；未读1990年原文）', PB),
          ('gov.rep.semi_presidential', 2003, '', PREM[0] + ' (art. 117(2) as revised in 2003)', PREM[1] + '（2003年修订之第117条第2款）')]}
for pid_, rows in GOV.items():
    for row in rows:
        v, s, e, nen, nzh = row[:5]
        A(pid_, GT, v, '', s, e, nen, nzh, cert=row[5] if len(row) > 5 else CE, src=SRCC[pid_])
ATT = [
    (CMR, 'language', 'lang.french', 'official', 1960, '', 'French', '法语', CE), (CMR, 'language', 'lang.english', 'official', 1961, '', 'English, official with the federation (1961)', '英语，自联邦成立（1961年）起为官方语言', CE),
    (CMR, 'religion', 'rel.catholicism', 'major', 1960, '', 'Catholic Christianity, 33.1% (2022)', '天主教，33.1%（2022年）', CE),
    (CMR, 'religion', 'rel.sunni_islam', 'major', 1960, '', 'Sunni Islam, 30.6% (2022), in the north', '逊尼派伊斯兰教，30.6%（2022年），在北部', CE),
    (CMR, 'religion', 'rel.protestantism', 'major', 1960, '', 'Protestant Christianity, 27.1% (2022)', '新教，27.1%（2022年）', CE),
    (CMR, 'ethnic_group', 'eth.bamileke', 'major', 1960, '', 'Bamileke-Bamum 22.2% (2022)', '巴米累克—巴蒙人22.2%（2022年）', CE),
    (CMR, 'ethnic_group', 'eth.fula', 'minor', 1960, '', 'The Fulani of the north, Ahidjo\'s people', '北部之富拉尼人，阿希乔所属民族', PB),
    (TCD, 'language', 'lang.french', 'official', 1960, '', 'French', '法语', CE), (TCD, 'language', 'lang.arabic', 'major', 1960, 1991, 'Arabic (Chadian Arabic), the lingua franca of the north', '阿拉伯语（乍得阿拉伯语），北部通用语', CE),
    (TCD, 'language', 'lang.arabic', 'official', 1991, '', 'Arabic, official with French (National Charter, art. 4; constitution of 1996, art. 9)', '阿拉伯语，与法语同为官方语言（《国家宪章》第4条；1996年宪法第9条）', CE),
    (TCD, 'religion', 'rel.islam', 'majority', 1960, '', 'Islam, 52.1% (2014/15)', '伊斯兰教，52.1%（2014/15年）', CE),
    (TCD, 'religion', 'rel.protestantism', 'major', 1960, '', 'Protestant Christianity, 23.9% (2014/15)', '新教，23.9%（2014/15年）', CE),
    (TCD, 'religion', 'rel.catholicism', 'major', 1960, '', 'Catholic Christianity, 20% (2014/15)', '天主教，20%（2014/15年）', CE),
    (TCD, 'ethnic_group', 'eth.sara', 'major', 1960, '', 'Sara 30.5% (2014/15), Tombalbaye\'s and Malloum\'s people', '萨拉人30.5%（2014/15年），托姆巴尔巴耶与马卢姆所属民族', CE),
    (TCD, 'ethnic_group', 'eth.kanembu', 'minor', 1960, '', 'Kanembu, Bornu and Buduma 9.8% (2014/15)', '加涅姆布、博尔努与布杜马人9.8%（2014/15年）', CE),
    (TCD, 'ethnic_group', 'eth.arab', 'minor', 1960, '', 'Arab 9.7% (2014/15)', '阿拉伯人9.7%（2014/15年）', CE)]
for pid_, sp in [(CAF, (1960, 1976)), (CAE, (1976, 1979)), (CAF, (1979, ''))]:
    s, e = sp
    ATT += [(pid_, 'language', 'lang.french', 'official', s, e, 'French', '法语', CE),
            (pid_, 'religion', 'rel.catholicism', 'major', s, e, 'Catholic Christianity, 34.6% (2020)', '天主教，34.6%（2020年）', CE),
            (pid_, 'religion', 'rel.protestantism', 'major', s, e, 'Protestant and other Christian churches, 38.6% (2020)', '新教及其他基督教会，38.6%（2020年）', CE),
            (pid_, 'religion', 'rel.islam', 'minor', s, e, 'Islam, 13.8% (2020)', '伊斯兰教，13.8%（2020年）', CE),
            (pid_, 'ethnic_group', 'eth.gbaya', 'major', s, e, 'Gbaya 28.8% (2003)', '巴亚人28.8%（2003年）', CE),
            (pid_, 'ethnic_group', 'eth.banda', 'major', s, e, 'Banda 22.9% (2003)', '班达人22.9%（2003年）', CE)]
ATT += [(CAF, 'language', 'lang.sango', 'major', 1960, 1976, 'Sango, the national lingua franca', '桑戈语，全国通用语', CE), (CAE, 'language', 'lang.sango', 'major', 1976, 1979, 'Sango, the national lingua franca', '桑戈语，全国通用语', CE),
        (CAF, 'language', 'lang.sango', 'major', 1979, 1991, 'Sango, the national lingua franca', '桑戈语，全国通用语', CE), (CAF, 'language', 'lang.sango', 'official', 1991, '', 'Sango, official with French from 1991', '桑戈语，1991年起与法语同为官方语言', PB),
        (GAB, 'language', 'lang.french', 'official', 1960, '', 'French', '法语', CE), (GAB, 'language', 'lang.fang', 'major', 1960, '', 'Fang, the largest vernacular', '芳语，最大之本土语言', CE),
        (GAB, 'religion', 'rel.protestantism', 'major', 1960, '', 'Protestant Christianity, 46.4% with the revival churches (2021)', '新教，含复兴教会46.4%（2021年）', CE),
        (GAB, 'religion', 'rel.catholicism', 'major', 1960, '', 'Catholic Christianity, 29.8% (2021)', '天主教，29.8%（2021年）', CE),
        (GAB, 'religion', 'rel.islam', 'minor', 1960, '', 'Islam, 10.8% (2021)', '伊斯兰教，10.8%（2021年）', CE),
        (GAB, 'ethnic_group', 'eth.fang', 'major', 1960, '', 'Fang 23.5% (2021)', '芳人23.5%（2021年）', CE),
        (GAB, 'ethnic_group', 'eth.punu', 'major', 1960, '', 'Shira-Punu and Vili 20.6% (2021)', '希拉—普努与维利人20.6%（2021年）', CE),
        (GAB, 'ethnic_group', 'eth.myene', 'minor', 1960, '', 'Myene 4.4% (2021), the coastal peoples of Libreville and Port-Gentil', '米耶内人4.4%（2021年），利伯维尔与让蒂尔港沿海诸族', CE),
        (GNQ, 'language', 'lang.spanish', 'official', 1968, '', 'Spanish', '西班牙语', CE), (GNQ, 'language', 'lang.french', 'official', 1998, '', 'French, official from 21 January 1998', '法语，1998年1月21日起为官方语言', CE),
        (GNQ, 'language', 'lang.portuguese', 'official', 2010, '', 'Portuguese, official from 20 July 2010', '葡萄牙语，2010年7月20日起为官方语言', CE),
        (GNQ, 'language', 'lang.fang', 'major', 1968, '', 'Fang, the language of the majority', '芳语，多数人之语言', CE),
        (GNQ, 'religion', 'rel.catholicism', 'majority', 1968, '', 'Catholic Christianity, 88% (2015)', '天主教，88%（2015年）', CE),
        (GNQ, 'ethnic_group', 'eth.fang', 'majority', 1968, '', 'Fang 78.1% (2011); Macías and Obiang from the Esangui clan of Mongomo', '芳人78.1%（2011年）；马西埃与奥比昂出自蒙戈莫之埃桑吉氏族', CE),
        (GNQ, 'ethnic_group', 'eth.bubi', 'minor', 1968, '', 'Bubi 9.4% (2011), of Bioko', '布比人9.4%（2011年），比奥科岛', CE),
        (STP, 'language', 'lang.portuguese', 'official', 1975, '', 'Portuguese', '葡萄牙语', CE), (STP, 'language', 'lang.forro', 'major', 1975, '', 'Forro (Santome), the creole of São Tomé', '福罗语（圣多美语），圣多美之克里奥尔语', CE),
        (STP, 'religion', 'rel.catholicism', 'majority', 1975, '', 'Catholic Christianity, 55.7% (2012)', '天主教，55.7%（2012年）', CE),
        (STP, 'ethnic_group', 'eth.forro', 'majority', 1975, '', 'Forros and mestiços 79.5% (2000)', '福罗人与混血人79.5%（2000年）', CE)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh in [
        (CMR, 'place.yaounde', 'official', 1960, '', 'Yaoundé', '雅温得'), (TCD, 'place.ndjamena', 'official', 1960, '', 'Fort-Lamy, renamed N\'Djamena on 6 September 1973', '拉密堡，1973年9月6日更名恩贾梅纳'),
        (CAF, 'place.bangui', 'official', 1960, 1976, 'Bangui', '班吉'), (CAE, 'place.bangui', 'official', 1976, 1979, 'Bangui (the emperor resided at Bérengo)', '班吉（皇帝居于贝伦戈）'),
        (CAF, 'place.bangui', 'official', 1979, '', 'Bangui', '班吉'), (GAB, 'place.libreville', 'official', 1960, '', 'Libreville', '利伯维尔'),
        (GNQ, 'place.malabo', 'official', 1968, 2026, 'Santa Isabel, renamed Malabo in 1973; capital to 2 January 2026', '圣伊萨贝尔，1973年更名马拉博；首都至2026年1月2日'),
        (GNQ, 'place.ciudad_de_la_paz', 'official', 2026, '', 'Ciudad de la Paz (Djibloho), the capital by decree-law of 2 January 2026', '拉巴斯城（吉布洛霍），依2026年1月2日法令为首都'),
        (STP, 'place.sao_tome', 'official', 1975, '', 'São Tomé', '圣多美')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, src=SRCN[pid_] if pid_ == GNQ else None)

# ------------------------------------------------------------------ 6. names (Cameroon's four official names kept)
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TCD, 'official', 'Republic of Chad', '乍得共和国', 1960, '', 'République du Tchad; جمهورية تشاد', '法语国名：République du Tchad；阿拉伯语国名：جمهورية تشاد'),
        (CAF, 'official', 'Central African Republic', '中非共和国', 1960, 1976, 'République centrafricaine', '法语国名：République centrafricaine'),
        (CAF, 'official', 'Central African Republic', '中非共和国', 1979, '', 'République centrafricaine; Ködörösêse tî Bêafrîka (Sango)', '法语国名：République centrafricaine；桑戈语：Ködörösêse tî Bêafrîka'),
        (CAE, 'official', 'Central African Empire', '中非帝国', 1976, 1979, 'Empire centrafricain', '法语国名：Empire centrafricain'),
        (GAB, 'official', 'Gabonese Republic', '加蓬共和国', 1960, '', 'République gabonaise', '法语国名：République gabonaise'),
        (GNQ, 'official', 'Republic of Equatorial Guinea', '赤道几内亚共和国', 1968, '', 'República de Guinea Ecuatorial', '西班牙语国名：República de Guinea Ecuatorial'),
        (STP, 'official', 'Democratic Republic of São Tomé and Príncipe', '圣多美和普林西比民主共和国', 1975, '', 'República Democrática de São Tomé e Príncipe', '葡萄牙语国名：República Democrática de São Tomé e Príncipe')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
SM = {CMR: CM, TCD: TD, CAF: CF, CAE: CF, GAB: GA, GNQ: GQ, STP: ST}
NM = {CMR: 'Cameroon', TCD: 'Chad', CAF: 'Central African Republic', CAE: 'Central African Republic', GAB: 'Gabon', GNQ: 'Equatorial Guinea', STP: 'São Tomé and Príncipe'}
def ROW(pid_, a, pairs, label='UN estimate'):
    s_ = ';'.join((W, SM[pid_]))
    out = []
    for y, p in pairs:
        pen, pzh = ((f'{label} for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）') if label == 'UN estimate'
                    else (f'enwiki infobox estimate for {y}', f'英文维基信息框{y}年估计'))
        out.append((a, y, 'published', s_, CE, f'enwiki "{NM[pid_]}": {a:g} thousand km²', f'英文维基“{NM[pid_]}”：{a:g}千平方公里', p, y, 'estimate', s_, PB, pen, pzh))
    return out
def INF(pid_, a, y, p):
    return ROW(pid_, a, [(y, p)], label='infobox')
MEAS = {
    CMR: [(424.323, 1960, 'published', CLIO, PB, 'Cliopatria v0.21 layer "Republic of Cameroon" for 1960, before the federation', 'Cliopatria v0.21“喀麦隆共和国”1960年图层，联邦成立前',
           5.118, 1960, 'estimate', ';'.join((W, CM)), PB, 'UN estimate for 1960 (enwiki "Demographics"), with the British Southern Cameroons', '联合国1960年估计（英文维基“人口”），含英属南喀麦隆')]
         + ROW(CMR, 475.442, [(1963, 5.428), (1969, 6.286), (1977, 7.797), (1990, 11.431), (2000, 15.092), (2015, 23.013)]),
    TCD: ROW(TCD, 1280, [(1970, 3.656), (1975, 4.114), (1980, 4.554), (1985, 5.151), (1995, 6.998), (2010, 11.227), (2020, 16.936), (2023, 18.768)]) + INF(TCD, 1280, 2026, 20.032),
    CAF: ROW(CAF, 622.984, [(1963, 1.776), (1970, 2.067), (1980, 2.415), (1983, 2.495), (1988, 2.657), (1992, 2.992), (1998, 3.555), (2004, 4.115), (2008, 4.467), (2014, 4.799), (2021, 5.457)]),
    CAE: ROW(CAE, 622.984, [(1978, 2.366)]),
    GAB: ROW(GAB, 267.668, [(1963, 0.533), (1980, 0.749), (2000, 1.273), (2015, 2.029), (2023, 2.458)]) + INF(GAB, 267.668, 2026, 2.6474),
    GNQ: ROW(GNQ, 28.05, [(1970, 0.320803), (1975, 0.287901), (1980, 0.288644), (1985, 0.385547), (1990, 0.474274), (2025, 1.938431)]),
    STP: ROW(STP, 0.964, [(1980, 0.095), (2000, 0.141), (2020, 0.211122)])}
for pid_ in ALL:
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CE)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E06380', TCD, 'party', '', source=SRC[TCD] + ';' + RG)
# Cameroon
ev('Independence of Cameroon', '喀麦隆独立', 'evt.independence', 1960, 1960, [(CMR, 'party', ST_), (FRA5, 'party', '')],
   'French Cameroun, a UN trust territory, became independent as the Republic of Cameroon on 1 January 1960, with Ahidjo as prime minister and head of state.', '联合国托管领土法属喀麦隆于1960年1月1日独立为喀麦隆共和国，阿希乔任总理兼国家元首。', SRC[CMR])
ev('Federation of Cameroon', '喀麦隆联邦成立', 'evt.unification', 1961, 1961, [(CMR, 'party', PH_)],
   'After the UN plebiscite of February 1961, in which the Southern Cameroons voted to join Cameroon, the Federal Republic of Cameroon was formed on 1 October 1961 (the Northern Cameroons joined Nigeria).',
   '1961年2月联合国公民投票中南喀麦隆选择并入喀麦隆，喀麦隆联邦共和国于1961年10月1日成立（北喀麦隆并入尼日利亚）。', SRC[CMR])
ev('1972 Cameroonian constitutional referendum', '1972年喀麦隆宪法公投', 'evt.election', 1972, 1972, [(CMR, 'party', PH_)],
   'The referendum of 20 May 1972 replaced the federation with the unitary United Republic of Cameroon (constitution of 2 June 1972).', '1972年5月20日公投以单一制之喀麦隆联合共和国取代联邦（1972年6月2日宪法）。', SRC[CMR])
ev('Resignation of Ahmadou Ahidjo', '阿赫马杜·阿希乔辞职', 'evt.reform', 1982, 1982, [(CMR, 'party', PH_)],
   'Ahidjo resigned on 4 November 1982 and Biya, his prime minister, became president on 6 November under the constitution.', '阿希乔于1982年11月4日辞职，其总理比亚依宪法于11月6日继任总统。', SRC[CMR])
ev('1984 Cameroonian coup attempt', '1984年喀麦隆政变未遂', 'evt.coup', 1984, 1984, [(CMR, 'affected', '')],
   'Republican Guard officers loyal to Ahidjo tried to overthrow Biya on 6 April 1984 and were defeated after days of fighting in Yaoundé.', '效忠阿希乔之共和国卫队军官于1984年4月6日企图推翻比亚，经雅温得数日激战被击败。', SRC[CMR])
ev('Greentree Agreement', '《绿树协议》', 'evt.treaty', 2006, 2006, [(CMR, 'party', ''), (NGA, 'party', '')],
   'Nigeria agreed at Greentree, New York (12 June 2006) to withdraw from the Bakassi peninsula after the ICJ ruling of 2002; the handover was completed on 14 August 2008.',
   '尼日利亚于纽约绿树（2006年6月12日）同意依2002年国际法院裁决撤出巴卡西半岛；2008年8月14日完成移交。', SRC[CMR])
ev('2008 Cameroonian constitutional amendment', '2008年喀麦隆修宪', 'evt.constitution', 2008, 2008, [(CMR, 'party', PH_)],
   'The National Assembly lifted the presidential term limit in April 2008, after the riots of February 2008.', '2008年2月骚乱后，国民议会于2008年4月取消总统任期限制。', SRC[CMR])
ev('Anglophone Crisis', '英语区危机', 'evt.civil_war', 2017, '', [(CMR, 'party', '')],
   'Separatists proclaimed Ambazonia in the Northwest and Southwest on 1 October 2017; the war between the army and separatist militias has displaced hundreds of thousands (X1403).',
   '分离主义者于2017年10月1日在西北与西南大区宣布“安巴佐尼亚”；军队与分离主义民兵之战致数十万人流离失所（X1403）。', SRC[CMR] + ';' + AMB)
ev('2025 Cameroonian presidential election', '2025年喀麦隆总统选举', 'evt.election', 2025, 2025, [(CMR, 'party', '')],
   'Biya was declared re-elected with 53.7% against Issa Tchiroma Bakary (12 October 2025) amid deadly protests, and sworn in on 6 November 2025.', '比亚于2025年10月12日以53.7%得票被宣布击败伊萨·奇罗马·巴卡里连任，伴随致命抗议，2025年11月6日就职。', SRCN[CMR])
# Chad
ev('Independence of Chad', '乍得独立', 'evt.independence', 1960, 1960, [(TCD, 'party', ST_), (FRA5, 'party', '')],
   'Chad became independent from France on 11 August 1960 under Tombalbaye.', '乍得于1960年8月11日在托姆巴尔巴耶领导下脱离法国独立。', SRC[TCD])
ev('First Chadian Civil War', '第一次乍得内战', 'evt.civil_war', 1965, 1979, [(TCD, 'party', '')],
   'From the Mangalmé riots (1965) and the founding of FROLINAT (1966), northern and eastern rebels fought the southern-led government, which French troops supported (1968–1972, 1978).',
   '自芒加尔梅骚乱（1965年）与民族解放阵线成立（1966年）起，北部与东部叛军对抗南方主导之政府，法军予以支持（1968—1972、1978年）。', SRC[TCD])
ev('1975 Chadian coup d\'état', '1975年乍得政变', 'evt.coup', 1975, 1975, [(TCD, 'party', PH_)],
   'Army officers killed Tombalbaye on 13 April 1975 and set up the Superior Military Council under Malloum.', '军官于1975年4月13日杀死托姆巴尔巴耶，成立马卢姆领导之最高军事委员会。', SRC[TCD])
ev('Kano and Lagos accords', '卡诺与拉各斯协议', 'evt.treaty', 1979, 1979, [(TCD, 'party', PH_)],
   'Conferences at Kano and Lagos (March–August 1979) set up the Transitional Government of National Unity of the armed factions.', '卡诺与拉各斯会议（1979年3—8月）组成各武装派别之民族团结过渡政府。', SRC[TCD] + ';' + RG)
ev('Second Chadian Civil War', '第二次乍得内战', 'evt.civil_war', 1979, 1982, [(TCD, 'party', '')],
   'Habré\'s FAN fought Goukouni\'s GUNT, backed by Libya, in N\'Djamena (1980) and the east, and took the capital on 7 June 1982.', '哈布雷之北方武装部队与利比亚支持之古库尼民族团结过渡政府于恩贾梅纳（1980年）与东部交战，并于1982年6月7日攻占首都。', SRC[TCD] + ';' + RG)
ev('Toyota War', '丰田战争', 'evt.war', 1987, 1987, [(TCD, 'party', ''), (LBY, 'party', '')],
   'Chadian forces in Toyota pickups drove the Libyans from Fada, Ouadi Doum and Faya-Largeau (January–March 1987) and raided Maaten al-Sarra in Libya (September 1987).',
   '乍得军以丰田皮卡将利比亚军逐出法达、瓦迪杜姆与法亚-拉若（1987年1—3月），并袭击利比亚境内之马坦萨拉（1987年9月）。', SRC[TCD] + ';' + RG)
ev('1990 Chadian coup d\'état', '1990年乍得政变', 'evt.coup', 1990, 1990, [(TCD, 'party', PH_)],
   'Déby\'s MPS, advancing from Sudan, took N\'Djamena on 1–2 December 1990 and Habré fled.', '代比之爱国拯救运动自苏丹推进，于1990年12月1—2日攻占恩贾梅纳，哈布雷出逃。', SRC[TCD])
ev('1996 Chadian constitutional referendum', '1996年乍得宪法公投', 'evt.election', 1996, 1996, [(TCD, 'party', PH_)],
   'The constitution was approved by referendum on 31 March 1996 (61.4%) and promulgated on 14 April.', '宪法于1996年3月31日经公投通过（61.4%），4月14日颁布。', SRCC[TCD])
ev('Battle of N\'Djamena (2008)', '恩贾梅纳之战（2008年）', 'evt.battle', 2008, 2008, [(TCD, 'party', '')],
   'Rebels from Sudan reached the presidential palace on 2–3 February 2008 before being repulsed.', '来自苏丹之叛军于2008年2月2—3日攻至总统府后被击退。', SRC[TCD])
ev('2018 Chadian constitution', '2018年乍得宪法', 'evt.constitution', 2018, 2018, [(TCD, 'party', PH_)],
   'The National Assembly adopted a presidential constitution abolishing the prime minister (30 April; promulgated 4 May 2018).', '国民议会通过废除总理之总统制宪法（4月30日；2018年5月4日颁布）。', SRCC[TCD])
ev('2021 Chadian military takeover', '2021年乍得军人接管', 'evt.coup', 2021, 2021, [(TCD, 'party', PH_)],
   'After Déby was killed fighting FACT rebels, a Transitional Military Council under his son Mahamat suspended the constitution (20 April 2021).', '代比于对“乍得变革与和谐阵线”作战中阵亡后，其子马哈马特领导之过渡军事委员会中止宪法（2021年4月20日）。', SRC[TCD])
ev('2024 Chadian presidential election', '2024年乍得总统选举', 'evt.election', 2024, 2024, [(TCD, 'party', PH_)],
   'Mahamat Déby was elected with 61% (6 May 2024) and invested on 23 May under the constitution of 2023.', '马哈马特·代比以61%得票当选（2024年5月6日），5月23日依2023年宪法就职。', SRC[TCD])
# Central African Republic and Empire
ev('Independence of the Central African Republic', '中非共和国独立', 'evt.independence', 1960, 1960, [(CAF, 'party', ST_), (FRA5, 'party', '')],
   'Ubangi-Shari became independent from France as the Central African Republic on 13 August 1960.', '乌班吉沙立于1960年8月13日脱离法国独立为中非共和国。', SRC[CAF])
ev('Saint-Sylvestre coup d\'état', '“圣西尔维斯特”政变', 'evt.coup', 1966, 1966, [(CAF, 'party', PH_)],
   'Colonel Bokassa overthrew Dacko in the night of 31 December 1965–1 January 1966.', '博卡萨上校于1965年12月31日至1966年1月1日夜间推翻达科。', SRC[CAF])
ev('Proclamation of the Central African Empire', '中非帝国宣告成立', 'evt.constitution', 1976, 1976, [(CAF, 'party', EN_), (CAE, 'party', ST_)],
   'Bokassa proclaimed the Empire with an imperial constitution at the MESAN congress (4 December 1976) and was crowned a year later.', '博卡萨于黑非洲社会进化运动大会以帝国宪法宣布帝国（1976年12月4日），一年后加冕。', SRCC[CAE])
ev('Ngaragba prison massacre', '恩加拉巴监狱屠杀', 'evt.mass_atrocity', 1979, 1979, [(CAE, 'affected', '')],
   'About a hundred schoolchildren arrested after protests against compulsory uniforms were killed in Ngaragba prison (April 1979), with Bokassa reported present.', '约百名因抗议强制校服被捕之学生于恩加拉巴监狱被杀（1979年4月），据报博卡萨在场。', SRC[CAE])
ev('Operation Caban', '“卡邦”行动', 'evt.invasion', 1979, 1979, [(CAE, 'affected', EN_), (FRA5, 'party', '')],
   'French troops flew Dacko into Bangui while Bokassa was in Libya and restored the republic (20–21 September 1979).', '博卡萨访利比亚期间，法军将达科空运至班吉，恢复共和国（1979年9月20—21日）。', SRC[CAE])
ev('1981 Central African coup d\'état', '1981年中非政变', 'evt.coup', 1981, 1981, [(CAF, 'party', PH_)],
   'General Kolingba removed Dacko on 1 September 1981 and set up the Military Committee for National Recovery.', '科林巴将军于1981年9月1日撤换达科，成立全国复兴军事委员会。', SRC[CAF])
ev('1993 Central African general election', '1993年中非大选', 'evt.election', 1993, 1993, [(CAF, 'party', PH_)],
   'Patassé defeated Kolingba and others in the presidential election of August–September 1993, the first alternation by vote.', '帕塔塞于1993年8—9月总统选举中击败科林巴等人，为首次经选举之政权更替。', SRC[CAF])
ev('2003 Central African coup d\'état', '2003年中非政变', 'evt.coup', 2003, 2003, [(CAF, 'party', PH_)],
   'Bozizé\'s forces took Bangui on 15 March 2003 while Patassé was abroad.', '博齐泽部队于2003年3月15日趁帕塔塞出国攻占班吉。', SRC[CAF])
ev('Central African Republic Civil War', '中非共和国内战', 'evt.civil_war', 2012, '', [(CAF, 'party', '')],
   'The Séléka offensive (December 2012), the fall of Bangui (March 2013) and the war between ex-Séléka and anti-balaka militias, later the CPC rebellion (2020–2021), with French, UN, Rwandan and Russian forces involved.',
   '塞雷卡攻势（2012年12月）、班吉陷落（2013年3月）及前塞雷卡与反巴拉卡民兵之战，后为“变革爱国者联盟”叛乱（2020—2021年），法国、联合国、卢旺达与俄罗斯部队介入。', SRC[CAF])
ev('Fall of Bangui (2013)', '班吉陷落（2013年）', 'evt.coup', 2013, 2013, [(CAF, 'party', PH_)],
   'The Séléka took Bangui on 24 March 2013 and Djotodia proclaimed himself president.', '塞雷卡于2013年3月24日攻占班吉，乔托迪亚自封总统。', SRC[CAF])
ev('2023 Central African constitutional referendum', '2023年中非宪法公投', 'evt.election', 2023, 2023, [(CAF, 'party', '')],
   'The constitution of the Seventh Republic, with seven-year presidential terms without limit, was approved on 30 July and promulgated on 30 August 2023.', '第七共和国宪法规定总统七年任期且不限连任，于7月30日通过，2023年8月30日颁布。', SRCC[CAF])
# Gabon
ev('Independence of Gabon', '加蓬独立', 'evt.independence', 1960, 1960, [(GAB, 'party', ST_), (FRA5, 'party', '')],
   'Gabon became independent from France on 17 August 1960 under M\'ba.', '加蓬于1960年8月17日在姆巴领导下脱离法国独立。', SRC[GAB])
ev('1964 Gabon coup d\'état', '1964年加蓬政变', 'evt.coup', 1964, 1964, [(GAB, 'affected', '')],
   'Officers deposed M\'ba and installed Aubame (17–18 February 1964); French paratroopers restored M\'ba on 19 February.', '军官废黜姆巴并扶立奥巴梅（1964年2月17—18日）；法国伞兵于2月19日恢复姆巴。', SRC[GAB])
ev('Gabonese National Conference', '加蓬全国会议', 'evt.reform', 1990, 1990, [(GAB, 'party', PH_)],
   'The National Conference (March–April 1990) ended the single-party system; the multiparty constitution followed on 26 March 1991.', '全国会议（1990年3—4月）终结一党制；1991年3月26日颁布多党宪法。', SRCC[GAB])
ev('2009 Gabonese presidential election', '2009年加蓬总统选举', 'evt.election', 2009, 2009, [(GAB, 'party', PH_)],
   'After Omar Bongo\'s death, Ali Bongo was elected on 30 August 2009 amid opposition protests.', '奥马尔·邦戈去世后，阿里·邦戈于2009年8月30日当选，反对派抗议。', SRC[GAB])
ev('2023 Gabonese coup d\'état', '2023年加蓬政变', 'evt.coup', 2023, 2023, [(GAB, 'party', PH_)],
   'Officers of the Republican Guard under Oligui Nguema deposed Ali Bongo on 30 August 2023, hours after his re-election was announced.', '共和国卫队军官在奥利吉·恩圭马率领下于2023年8月30日废黜阿里·邦戈，距宣布其连任仅数小时。', SRC[GAB])
ev('2025 Gabonese presidential election', '2025年加蓬总统选举', 'evt.election', 2025, 2025, [(GAB, 'party', PH_)],
   'Oligui Nguema was elected with 94.85% on 12 April 2025 under the constitution approved by referendum on 16 November 2024, and invested on 3 May.', '奥利吉·恩圭马依2024年11月16日公投通过之宪法于2025年4月12日以94.85%得票当选，5月3日就职。', SRCC[GAB])
# Equatorial Guinea
ev('Independence of Equatorial Guinea', '赤道几内亚独立', 'evt.independence', 1968, 1968, [(GNQ, 'party', ST_), ('P01106', 'party', '')],
   'Spanish Guinea became independent as the Republic of Equatorial Guinea on 12 October 1968, with Macías Nguema as president.', '西属几内亚于1968年10月12日独立为赤道几内亚共和国，马西埃·恩圭马任总统。', SRC[GNQ])
ev('1979 Equatoguinean coup d\'état', '1979年赤道几内亚政变', 'evt.coup', 1979, 1979, [(GNQ, 'party', PH_)],
   'Lieutenant-Colonel Obiang, Macías\'s nephew, overthrew him on 3 August 1979; Macías was tried and shot in September.', '马西埃之侄奥比昂中校于1979年8月3日推翻之；马西埃于9月受审后被枪决。', SRC[GNQ])
ev('1991 Equatoguinean constitutional referendum', '1991年赤道几内亚宪法公投', 'evt.election', 1991, 1991, [(GNQ, 'party', PH_)],
   'A constitution allowing several parties was approved by referendum on 17 November 1991.', '允许多党之宪法于1991年11月17日经公投通过。', SRCC[GNQ])
ev('2004 Equatorial Guinea coup attempt', '2004年赤道几内亚政变未遂', 'evt.coup', 2004, 2004, [(GNQ, 'affected', '')],
   'A mercenary plot led by Simon Mann was foiled when his aircraft was seized at Harare (March 2004).', '西蒙·曼领导之雇佣兵阴谋因其飞机在哈拉雷被扣而败露（2004年3月）。', SRC[GNQ])
ev('Relocation of the capital of Equatorial Guinea', '赤道几内亚迁都', 'evt.reform', 2026, 2026, [(GNQ, 'party', '')],
   'A decree-law of 2 January 2026 made Ciudad de la Paz (Djibloho) on the mainland the capital in place of Malabo.', '2026年1月2日法令以大陆上之拉巴斯城（吉布洛霍）取代马拉博为首都。', SRCN[GNQ])
# São Tomé and Príncipe
ev('Independence of São Tomé and Príncipe', '圣多美和普林西比独立', 'evt.independence', 1975, 1975, [(STP, 'party', ST_), (POR, 'party', '')],
   'After the Algiers agreement with Portugal (November 1974) and a transitional government, São Tomé and Príncipe became independent on 12 July 1975.', '与葡萄牙签订阿尔及尔协议（1974年11月）并经过渡政府后，圣多美和普林西比于1975年7月12日独立。', SRC[STP])
ev('1990 São Toméan constitutional referendum', '1990年圣多美宪法公投', 'evt.election', 1990, 1990, [(STP, 'party', PH_)],
   'A multiparty constitution was approved by referendum on 22 August 1990 and promulgated on 10 September.', '多党宪法于1990年8月22日经公投通过，9月10日颁布。', SRC[STP])
ev('1995 São Tomé and Príncipe coup d\'état', '1995年圣多美和普林西比政变', 'evt.coup', 1995, 1995, [(STP, 'affected', '')],
   'Soldiers under Lieutenant Quintas de Almeida detained Trovoada (15 August 1995); he was restored after a week under an amnesty.', '金塔斯·德阿尔梅达中尉率士兵扣押特罗瓦达（1995年8月15日）；一周后依大赦协议复位。', SRC[STP])
ev('2003 São Tomé and Príncipe coup d\'état', '2003年圣多美和普林西比政变', 'evt.coup', 2003, 2003, [(STP, 'affected', '')],
   'Major Fernando Pereira seized power while de Menezes was in Nigeria (16 July 2003); the president returned a week later under a mediated agreement.', '费尔南多·佩雷拉少校趁德梅内塞斯在尼日利亚夺权（2003年7月16日）；一周后经调解总统返国复职。', SRC[STP])
ev('2026 São Toméan presidential election', '2026年圣多美总统选举', 'evt.election', 2026, 2026, [(STP, 'party', '')],
   'Vila Nova was re-elected in the first round with 55.88% against Nito d\'Abreu (19 July 2026), with a record abstention.', '维拉·诺瓦于第一轮以55.88%得票击败尼托·达布雷乌连任（2026年7月19日），弃权率创纪录。', SRCN[STP])

# ------------------------------------------------------------------ 9. records (exclusions.csv): C050, C052 tested (D2 a, D3 a)
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(**kw))
X(name_en='Rival governments of Chad (the FAN 1980–1982; the GUNT at Bardaï and in exile, 1982–1989)', name_zh='乍得敌对政府（1980—1982年北方武装部队；1982—1989年驻巴尔代及流亡之民族团结过渡政府）',
  start=1980, end=1989, start_precision='', end_precision='', region_id='reg.central_africa', outcome='i3', related_polity_id=TCD, source=SRC[TCD] + ';' + RG,
  reason_en='S314 C050 tested (S321 D2 a). Habré, the GUNT\'s dismissed defence minister, held eastern Chad with his FAN (1980–1982) as an armed faction that '
  'proclaimed no state and took N\'Djamena in June 1982 (S151 R6 a). After its overthrow the GUNT under Goukouni claimed to remain Chad\'s lawful government, '
  'kept the state\'s name and held the north with Libyan troops until the Toyota War (1983–1987): under the S217 R3 a note it is part of P01170, recorded as '
  'a rival_claimant row (October 1982–September 1987). Acheikh ibn Oumar (1987–1988) and Goukouni (1988–1989) led its remnant in Libya and Algeria without '
  'territory (I3). Under b the GUNT would have no rival row.',
  reason_zh='S314 C050已检验（S321 D2 a）。民族团结过渡政府被免职之国防部长哈布雷以其北方武装部队据有乍得东部（1980—1982年），为未宣布建国之武装派别，1982年6月攻占恩贾梅纳'
  '（S151 R6 a）。被推翻后，古库尼领导之民族团结过渡政府自称仍为乍得合法政府，保留国名，借利比亚军队据有北部至“丰田战争”（1983—1987年）：依S217 R3 a注属P01170，以对立者行记录'
  '（1982年10月—1987年9月）。阿谢赫·伊本·奥马尔（1987—1988年）与古库尼（1988—1989年）于利比亚与阿尔及利亚领导其残部，无领土（I3）。依b则民族团结过渡政府不设对立者行。')
X(name_en='Ambazonia (from 2017)', name_zh='安巴佐尼亚（2017年起）', start=2017, end='', start_precision='', end_precision='', region_id='reg.central_africa',
  outcome='i3', related_polity_id=CMR, source=SRC[CMR] + ';' + AMB + ';' + NW,
  reason_en='S314 C052 tested (S321 D3 a, web search November 2026). Sisiku Ayuk Tabe proclaimed the Federal Republic of Ambazonia in the Northwest and '
  'Southwest of Cameroon on 1 October 2017; its Interim Government was formed on 31 October 2017 and its leaders were arrested in Abuja (5 January 2018) and '
  'imprisoned in Cameroon. Since then four people claim its presidency, the Ambazonia Governing Council competes with it, and both act from exile. Militias '
  'hold or contest rural areas, enforce lockdowns and tax, but no Ambazonian administration has acted as a state over a defined territory for about a year '
  '(I3, the v1.57 note: guerrilla zones, not a frontier); no state recognises it in 2026. Recorded `i3` with the Anglophone Crisis (an event of P01169); '
  're-checked with the insurgent polities at the Stage 3 close (under b, deferred there).',
  reason_zh='S314 C052已检验（S321 D3 a，2026年11月网络检索）。西西库·阿尤克·塔贝于2017年10月1日在喀麦隆西北与西南大区宣布“安巴佐尼亚联邦共和国”；其临时政府于2017年10月31日'
  '组成，领导人于阿布贾被捕（2018年1月5日）并囚于喀麦隆。此后四人争称其总统，安巴佐尼亚管理委员会与之竞争，二者皆在流亡中活动。民兵据有或争夺农村地区，强制封锁并征税，然无安巴'
  '佐尼亚行政机构于确定领土上作为国家运作约一年（I3，v1.57注：为游击区而非边界）；2026年无国承认。以`i3`记录，并以英语区危机为P01169之事件；于第三阶段收尾时随叛乱政体复核'
  '（依b则延至该时）。')

# ------------------------------------------------------------------ 10. administrations (W10): French Equatorial Africa, French Gabon, Spanish Guinea, Portuguese São Tomé
def OV(m, a, b):
    return ';'.join(p for p, (s, e) in m.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, nen, nzh, q in [
        ('French Equatorial Africa (1910–1958)', '法属赤道非洲（1910—1958年）', 'colony', 1910, 1958, OV(FR, 1910, 1958), 'GAB;COG;CAF;TCD',
         'The federation of the French colonies of Gabon, Middle Congo, Ubangi-Shari and Chad under a governor-general at Brazzaville, from the decree of 15 '
         'January 1910 (French Congo before, A0732); a unitary colony 1934–1937, rallied to Free France in August 1940 (Gabon by force, November 1940), a group '
         'of overseas territories (1946), until the territories became autonomous republics in the French Community (28 November 1958). Its colonies are '
         'A0725, A0726, A0734 and the Gabon colony recorded here (S314 C036).',
         '法国于加蓬、中刚果、乌班吉沙立与乍得诸殖民地之联邦，驻布拉柴维尔之总督统辖，始于1910年1月15日法令（此前为法属刚果，A0732）；1934—1937年为单一殖民地，1940年8月归附'
         '自由法国（加蓬于1940年11月以武力归附），1946年为海外领地集团，至诸领地于法兰西共同体内成为自治共和国（1958年11月28日）止。其殖民地见A0725、A0726、A0734及此处所录加蓬殖民地'
         '（S314 C036）。', 'Q271894'),
        ('French Gabon (1843–1886)', '法属加蓬（1843—1886年）', 'colony', 1843, 1886, OV(FR, 1843, 1886), 'GAB',
         'The French posts of the Gabon estuary from Fort-d\'Aumale (1843; treaties with the Mpongwe chiefs from 1839) and Libreville (1849), under the naval '
         'division of the west coast, Gorée and Senegal by turns and a colony from 16 December 1883, until joined to French Congo (27 April 1886, A0732). The '
         'Orungu kingdom to 1873 is P02336 (S314 C010, C036).',
         '加蓬河口之法国据点，自奥马尔堡（1843年；1839年起与姆蓬圭酋长订约）与利伯维尔（1849年）起，先后隶属西海岸海军分舰队、戈雷与塞内加尔，1883年12月16日为殖民地，至1886年4月27日'
         '并入法属刚果（A0732）止。1873年前之奥伦古王国见P02336（S314 C010、C036）。', ''),
        ('Gabon (1910–1960)', '加蓬殖民地（1910—1960年）', 'colony', 1910, 1960, OV(FR, 1910, 1960), 'GAB',
         'The colony of Gabon (separate from 29 December 1903) within French Equatorial Africa from 15 January 1910, with the Woleu-Ntem and the Ogooué; a region '
         'of the unitary colony (1934–1937), held for Vichy until the Free French took Libreville (10–12 November 1940), an overseas territory (1946) and the '
         'autonomous Gabonese Republic (28 November 1958), until independence (17 August 1960).',
         '加蓬殖民地（1903年12月29日起单独设立），1910年1月15日起属法属赤道非洲，辖沃勒-恩特姆与奥果韦；1934—1937年为单一殖民地之一区，效忠维希至自由法国攻占利伯维尔'
         '（1940年11月10—12日），1946年为海外领地，1958年11月28日为自治之加蓬共和国，至独立（1960年8月17日）止。', ''),
        ('Spanish Guinea (1858–1968)', '西属几内亚（1858—1968年）', 'colony', 1858, 1968, OV(ES, 1858, 1968), 'GNQ',
         'Fernando Póo and its dependencies, ceded by Portugal by the treaties of San Ildefonso and El Pardo (1777–1778), held briefly (1778–1781), reclaimed in '
         '1843 after the British base at Port Clarence (1827–1858), and governed by Spain from 1858 with Annobón, Corisco and the Elobeys and from 1885–1900 Río '
         'Muni; united as Spanish Guinea (1926), held by the Nationalists from 1936, an overseas province (1956), two provinces (1959) and the autonomous '
         'community (1964), until independence (12 October 1968). The Bubi paramountcy is X1388, Corisco X1389.',
         '费尔南多波岛及其属地，依圣伊尔德方索与帕尔多条约（1777—1778年）由葡萄牙割让，短暂占据（1778—1781年），英国克拉伦斯港基地（1827—1858年）之后于1843年收回，1858年起由西班牙'
         '治理，辖安诺本、科里斯科与埃洛贝群岛，1885—1900年起辖木尼河；1926年合为西属几内亚，1936年起为国民军所据，1956年为海外省，1959年分为两省，1964年为自治共同体，至独立'
         '（1968年10月12日）止。布比人最高酋长制见X1388，科里斯科见X1389。', 'Q1232509'),
        ('Portuguese São Tomé and Príncipe (1485–1975)', '葡属圣多美和普林西比（1485—1975年）', 'colony', 1485, 1975, OV(PT, 1485, 1975), 'STP',
         'The islands discovered in 1470–1471 and granted to captains-donatary (São Tomé 1485, Príncipe 1500), a crown colony (1522; Príncipe 1753), the '
         'sugar and slave entrepôt and later the cocoa and coffee roças worked by contract labourers (the Batepá massacre, 1953), a province (1836), colony (1926) '
         'and overseas province (1951), with the Dutch and French occupations of 1599, 1641–1648 and 1709 in between, until autonomy (21 December 1974) and '
         'independence (12 July 1975) (S314 C010).',
         '1470—1471年发现之群岛，授予领主船长（圣多美1485年，普林西比1500年），1522年为王室殖民地（普林西比1753年），为蔗糖与奴隶转运地，后为契约劳工耕作之可可与咖啡种植园（1953年'
         '巴特帕屠杀），1836年为省，1926年为殖民地，1951年为海外省，其间有1599、1641—1648与1709年荷兰与法国之占领，至自治（1974年12月21日）与独立（1975年7月12日）止（S314 C010）。', 'Q7232692')]:
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, name_zh=nz, end=e_, start_precision='',
                                    certainty=CE, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-29)
for pid_, name, rel_, q, nen, nzh in [
        (CMR, 'Republic of Cameroon', 'same', 'Q1009', 'Snapshots 1960 (424.3) and 1961–2024 (465.7, with the Southern Cameroons)', '快照1960年（424.3）与1961—2024年（465.7，含南喀麦隆）'),
        (TCD, 'Republic of Chad', 'same', 'Q657', 'Snapshots 1961–2024 (1,273.1); the polity starts in 1960 (date_check)', '快照1961—2024年（1273.1）；本政体始于1960年（date_check）'),
        (CAF, 'Central African Republic', 'same', 'Q929', 'Snapshots 1961–2024 (620.0); the layer runs through the Empire years (1976–1979, P01261) without a break (date_check)', '快照1961—2024年（620.0）；该图层不间断涵盖帝国时期（1976—1979年，P01261）（date_check）'),
        (CAE, 'Central African Republic', 'part', 'Q929', 'No Empire layer: its years are inside the layer "Central African Republic"', '无帝国图层：其年份在“中非共和国”图层内'),
        (GAB, 'Gabon', 'same', 'Q1000', 'Snapshots 1961–2024 (265.0); the polity starts in 1960 (date_check)', '快照1961—2024年（265.0）；本政体始于1960年（date_check）'),
        (GNQ, 'Equatorial Guinea', 'same', 'Q983', 'Snapshots 1969–2024 (28.0); the polity starts in 1968 (date_check)', '快照1969—2024年（28.0）；本政体始于1968年（date_check）'),
        (STP, 'São Tomé and Príncipe', 'same', 'Q1039', 'Snapshots 1976–2024 (1.8); the polity starts in 1975 (date_check)', '快照1976—2024年（1.8）；本政体始于1975年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11b. flags (§7c): the national flags, adopted by law or proclamation
FLG = [
    (CMR, 1960, 1961, 'Flag of Cameroon (1957–1961).svg', 'Flag of Cameroon', '喀麦隆国旗', 'Vertical green, red and yellow, adopted for the autonomous state (29 October 1957; WorldStatesmen).', '绿红黄三色竖条，自治国时期采用（1957年10月29日；WorldStatesmen）。'),
    (CMR, 1961, 1975, 'Flag of Cameroon (1961–1975).svg', 'Flag of Cameroon', '喀麦隆国旗', 'The same with two yellow stars for the two federated states (1 October 1961–20 May 1975).', '同式，饰代表两联邦州之两颗黄星（1961年10月1日至1975年5月20日）。'),
    (CMR, 1975, '', 'Flag of Cameroon.svg', 'Flag of Cameroon', '喀麦隆国旗', 'One yellow star in the red stripe, for the unitary state (20 May 1975).', '红条中饰一颗黄星，象征单一制国家（1975年5月20日）。'),
    (TCD, 1960, '', 'Flag of Chad.svg', 'Flag of Chad', '乍得国旗', 'Vertical blue, gold and red, adopted on 6 November 1959 (WorldStatesmen; constitution of 2018, art. 8).', '蓝金红三色竖条，1959年11月6日采用（WorldStatesmen；2018年宪法第8条）。'),
    (CAF, 1960, 1976, 'Flag of the Central African Republic.svg', 'Flag of the Central African Republic', '中非共和国国旗', 'Four horizontal stripes crossed by a vertical red one, with a yellow star, designed by Boganda (1 December 1958).', '四道横条与一道红色竖条交叉，饰黄星，博甘达设计（1958年12月1日）。'),
    (CAE, 1976, 1979, 'Flag of the Central African Republic.svg', 'Flag of the Central African Republic', '中非共和国国旗', 'The republic\'s flag kept as the national flag of the Empire (the imperial standard is not entered).', '共和国国旗沿用为帝国国旗（皇帝旗不录）。'),
    (CAF, 1979, '', 'Flag of the Central African Republic.svg', 'Flag of the Central African Republic', '中非共和国国旗', 'Boganda\'s flag of 1958, restored with the republic (21 September 1979).', '博甘达1958年之国旗，随共和国恢复（1979年9月21日）。'),
    (GAB, 1960, '', 'Flag of Gabon.svg', 'Flag of Gabon', '加蓬国旗', 'Horizontal green, yellow and blue, adopted on 9 August 1960 (WorldStatesmen).', '绿黄蓝三色横条，1960年8月9日采用（WorldStatesmen）。'),
    (GNQ, 1973, 1979, 'Flag of Equatorial Guinea (1973–1979).svg', 'Flag of Equatorial Guinea', '赤道几内亚国旗', 'The tricolour with Macías Nguema\'s arms (1973–21 August 1979; the variants of 1968–1973 are not entered).', '三色旗饰马西埃·恩圭马之国徽（1973年至1979年8月21日；1968—1973年诸变体不录）。'),
    (GNQ, 1979, '', 'Flag of Equatorial Guinea.svg', 'Flag of Equatorial Guinea', '赤道几内亚国旗', 'The independence flag with the silk-cotton tree arms, re-adopted on 21 August 1979.', '饰木棉树国徽之独立国旗，1979年8月21日恢复。'),
    (STP, 1975, '', 'Flag of São Tomé and Príncipe.svg', 'Flag of São Tomé and Príncipe', '圣多美和普林西比国旗', 'Green, yellow and green with a red triangle and two black stars, adopted on 5 November 1975.', '绿黄绿三色横条饰红色三角与两颗黑星，1975年11月5日采用。')]
for pid_, s_, e_, fn, nen_, nzh_, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official', source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=CE, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S308–S311 and S320.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
ONEP = g('D', 'Personal rule through a single party.', '经单一政党之个人统治。')
OIL = g('C', 'An oil economy dependent on rents.', '依赖石油租金之经济。')
POOR = g('D', 'One of the poorest economies in the world.', '世界最贫困经济体之一。')
WAR = g('D', 'Civil war and lost control of territory.', '内战与失去领土控制。')
FRA = g('C', 'Defended by French troops and advisers.', '倚法国军队与顾问防卫。')
HUM = g('D', 'Mass displacement and humanitarian emergency.', '大规模流离与人道紧急状况。')
RT = {
  CMR: [CC(OR, g('C', 'French troops fought the UPC maquis.', '法军与喀麦隆人民联盟游击队作战。'), OR, OR, g('C', 'A new state under a strong executive.', '强势行政下之新国家。'), g('D', 'War in the Bamileke country.', '巴米累克地区之战。')),
        CC(g('C', 'Cocoa, coffee and timber exports.', '可可、咖啡与木材出口。'), OR, OR, OR, g('C', 'A federation dominated by its president.', '总统主导之联邦。'), OR),
        CC(OR, OR, OR, OR, ONEP, OR),
        CC(g('B', 'Oil from 1977 and steady growth.', '1977年起之石油与稳定增长。'), OR, OR, OR, ONEP, g('C', 'Schools and roads expanded.', '学校与道路扩建。')),
        CC(g('C', 'Oil boom, then the price fall.', '石油繁荣，继而价格下跌。'), OR, g('B', 'Makossa and Cameroon\'s footballers abroad.', '马科萨音乐与海外喀麦隆足球员。'), OR, ONEP, OR),
        CC(g('D', 'Recession, devaluation and debt.', '衰退、贬值与债务。'), OR, g('B', 'The Indomitable Lions and makossa.', '“不屈雄狮”与马科萨音乐。'), OR, g('D', 'Contested elections under one ruler.', '一人统治下有争议之选举。'), OR),
        CC(OR, g('C', 'Fought Boko Haram and the separatists.', '对抗“博科圣地”与分离主义者。'), OR, OR, g('D', 'An absent, aged president without limits.', '无任期限制、常缺位之高龄总统。'), HUM)],
  TCD: [CC(POOR, FRA, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), ONEP, g('D', 'Rebellion in the north and east.', '北部与东部叛乱。')),
        CC(POOR, g('D', 'Lost the north to FROLINAT and Libya.', '北部失于民族解放阵线与利比亚。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), JUN, OR),
        CC(POOR, WAR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Rival factions sharing a collapsed state.', '各派共处之崩溃国家。'), HUM),
        CC(POOR, g('B', 'Drove Libya out in the Toyota War.', '以“丰田战争”逐出利比亚。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Terror by the DDS political police.', '文献与安全局政治警察之恐怖。'), g('D', 'Massacres and famine.', '屠杀与饥荒。')),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'A transition run by the armed movement.', '武装运动主导之过渡。'), OR),
        CC(OIL, g('C', 'A battle-hardened army against rebels and Boko Haram.', '久经战阵之军队对抗叛军与“博科圣地”。'), OR, OR, g('D', 'Dominant-party rule and term limits removed.', '一党独大与取消任期限制。'), g('D', 'Poverty and refugee crises.', '贫困与难民危机。')),
        CC(OIL, g('C', 'Deployed against jihadists in the Sahel.', '于萨赫勒部署对抗圣战分子。'), OR, OR, g('D', 'A presidency without a prime minister.', '无总理之总统制。'), OR),
        CC(OIL, OR, OR, OR, JUN, g('D', 'Protesters killed in 2022.', '2022年抗议者遇害。')),
        CC(OIL, OR, OR, OR, g('D', 'Unlimited terms after a managed transition.', '操控过渡后之不限任期。'), g('D', 'Refugees from Sudan\'s war.', '苏丹战争之难民。'))],
  CAF: [CC(POOR, g('D', 'A tiny army.', '微小军队。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), ONEP, OR),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Bokassa\'s erratic dictatorship.', '博卡萨之乖张独裁。'), g('D', 'Arbitrary violence.', '任意暴力。')),
        CC(POOR, FRA, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'A restoration imposed by France.', '法国扶植之复位。'), OR),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), JUN, OR),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), ONEP, OR),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('C', 'An opening to several parties and a vote.', '向多党与选举开放。'), OR),
        CC(POOR, g('D', 'Army mutinies against the government.', '军队对政府兵变。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Elected rule wrecked by mutinies.', '民选统治毁于兵变。'), OR),
        CC(POOR, OR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'A regime born of a coup.', '政变所生之政权。'), OR),
        CC(POOR, g('D', 'Could not hold the north against rebels.', '无力守住北部对抗叛军。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Rigged elections and rebellion.', '舞弊选举与叛乱。'), HUM),
        CC(POOR, WAR, OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'State collapse under militias.', '民兵之下国家崩溃。'), g('D', 'Sectarian massacres.', '教派屠杀。')),
        CC(POOR, g('D', 'Relies on UN, Rwandan and Russian forces.', '依赖联合国、卢旺达与俄罗斯部队。'), OR, g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'Term limits removed in 2023.', '2023年取消任期限制。'), HUM)],
  CAE: [CC(POOR, OR, g('D', 'A Napoleonic coronation without a culture to show.', '无文化可言之拿破仑式加冕。'), g('D', 'Little modern infrastructure.', '现代基础设施甚少。'), g('D', 'An emperor\'s personal despotism.', '皇帝个人专制。'), g('D', 'Schoolchildren massacred in 1979.', '1979年学生遭屠杀。'))],
  GAB: [CC(g('C', 'Timber, manganese and early oil.', '木材、锰矿与早期石油。'), FRA, OR, OR, g('C', 'An elected president saved by France.', '为法国所救之民选总统。'), OR),
        CC(g('B', 'Oil wealth: among Africa\'s highest incomes.', '石油财富：非洲最高收入之列。'), FRA, OR, g('C', 'The Transgabonais railway.', '横贯加蓬铁路。'), ONEP, g('C', 'Schools spread with oil money.', '以石油收入普及学校。')),
        CC(OIL, OR, OR, OR, g('D', 'Contested elections under Bongo.', '邦戈治下有争议之选举。'), OR),
        CC(OIL, OR, OR, OR, g('D', 'Dynastic rule and disputed votes.', '王朝式统治与有争议之选举。'), OR),
        CC(OIL, OR, OR, OR, JUN, OR),
        CC(OIL, OR, OR, OR, g('C', 'An elected president after a coup.', '政变后之民选总统。'), OR)],
  GNQ: [CC(g('D', 'Cocoa collapse after the Spaniards left.', '西班牙人离去后可可崩溃。'), g('D', 'A tiny army.', '微小军队。'), OR, OR, g('D', 'A new republic sliding into dictatorship.', '滑向独裁之新共和国。'), OR),
        CC(g('D', 'Economic collapse and forced labour.', '经济崩溃与强迫劳动。'), g('D', 'A militia state.', '民兵国家。'), g('D', 'Churches closed, the educated killed.', '教堂关闭，知识阶层遭杀戮。'), g('D', 'Regression in every field.', '全面倒退。'), g('D', 'One of Africa\'s worst tyrannies.', '非洲最恶劣暴政之一。'), g('D', 'A third of the people fled.', '三分之一人口出逃。')),
        CC(g('D', 'Recovery from ruin.', '自废墟中恢复。'), OR, OR, OR, JUN, OR),
        CC(g('D', 'Poverty before oil.', '石油前之贫困。'), OR, OR, OR, g('D', 'Personal rule without parties.', '无政党之个人统治。'), OR),
        CC(g('D', 'Poverty before oil.', '石油前之贫困。'), OR, OR, OR, ONEP, OR),
        CC(g('B', 'Offshore oil: the highest income per head in Africa for a time.', '近海石油：一度为非洲人均收入最高。'), OR, OR, OR, g('D', 'Dynastic one-man rule.', '王朝式一人统治。'), g('D', 'Oil wealth not shared.', '石油财富未惠及民众。'))],
  STP: [CC(g('D', 'Nationalised cocoa estates declined.', '国有化可可园衰落。'), g('D', 'A tiny army.', '微小军队。'), OR, OR, ONEP, g('C', 'Literacy and health spread.', '识字与卫生普及。')),
        CC(g('D', 'Aid-dependent with falling cocoa.', '依赖援助，可可下滑。'), g('D', 'A tiny army that staged a coup.', '曾发动政变之微小军队。'), OR, OR, g('C', 'Competitive elections and alternation.', '竞争性选举与政党轮替。'), OR),
        CC(g('D', 'Aid-dependent; oil hopes unrealised.', '依赖援助；石油希望未实现。'), g('D', 'A tiny army.', '微小军队。'), OR, OR, g('C', 'Alternation despite frequent government crises.', '政府危机频仍而仍有轮替。'), g('C', 'Health and schooling above the regional mean.', '卫生与教育高于地区平均。'))]}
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
