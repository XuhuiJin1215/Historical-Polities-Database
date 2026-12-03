"""S333 — S3-G15-B10b: modern Rwanda, Burundi and South Sudan, with the Shilluk Kingdom. The Republic of Rwanda (P01192), the Kingdom of
Burundi (1962–1966, P01185), the Republic of Burundi (P01213), the Republic of South Sudan (P01354) and the Shilluk Kingdom (P00752) re-phased
(the modern states by government type) and their ruler lists checked; Gbudwe's Zande kingdom (S322 C063) and the proclaimed governments of
southern Sudan (C077) tested and recorded; Burundi's Republic of Martyazo (May 1972) recorded; the Lado Enclave as an administration (W10;
S322 C064). The second half of B10, split at the start of S332 (Xuhui, 2026-11-30: "Split B10a / B10b"; the region's one re-plan).
Standards v1.62 (R2; R4; S217 R3 a; S309 D1: prime ministers by the dismissal test pending the Stage 3 close; the v1.57 I3 note on
proclaimed governments; the S328 labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia (the rendered lists named in the sources below) and an independent list:
WorldStatesmen "Rwanda", "Burundi" and "South Sudan" (with the Shilluk reths, the Lado Enclave and the governments in exile), read
2026-11-30; office changes after June 2026 checked by web search.
PROPOSED 2026-11-30 (S333). Report notes/sessions/2026-11-30-S333-G15-B10b.md. Templates: changes/S332_G15_B10a.py, changes/S331_G15_B9.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Shilluk Kingdom: 'a' start c. 1650 at Bwoc, the first reth of the dated list (Mercer 1971 dates Shilluk trade and politics "from the
     mid-seventeenth century"; enwiki: "After 1650 ... a strengthening of royal authority"), traditional start c. 1490 (Nyikang) in the note,
     the six reths before Bwoc deleted, the list re-dated to WorldStatesmen (agreeing with enwiki's c. 1670–1690, c. 1690–1710 and c. 1780–1820),
     end 1861 kept, nominal end none (the reth reigns today) | 'b' start c. 1600 at Odak Ocollo (enwiki: "King Odak Ochollo (c. 1600–1635)"):
     +2 rows kept (Ocøllø and Diwääd), the first phase from c. 1600.
  D2 Rwanda 1965–1973: 'a' gov.party from the election of 10 March 1965 (MDR-Parmehutu "the sole legal party"; the regime "banned all other
     political parties in 1965", EBSCO) | 'b' gov.rep.presidential 1962–1973 (no act of law found; −1 phase).
  D3 The multiparty constitutions with a prime minister the president appoints and dismisses (Rwanda 1991–1994 and from 2003; Burundi
     1992–1996): 'a' gov.rep.semi_presidential, president-parliamentary (the 1991 constitution, art. 44: the president "shall appoint the Prime
     Minister and shall terminate his duties"; the government also answers to the National Assembly, arts. 82–83): president only (A.3; S309
     D1 dismissal test) | 'b' the prime ministers entered as heads of government: +3 rows (Rwanda 1991–1994), +5 (Rwanda from 2003), +4
     (Burundi 1992–1996).
  D4 Rwanda 1994–2000: 'a' Paul Kagame entered as effective ruler (vice-president and minister of defence, 19 July 1994 – 24 March 2000;
     "considered to be Rwanda's de facto leader since 1994", enwiki) beside President Bizimungu | 'b' no effective-ruler row (−1 row).
  D5 Burundi's regime types, 1966–1992: 'a' gov.military 1966–1981 (Micombero's National Revolutionary Council; Bagaza's Supreme
     Revolutionary Council) and 1987–1992 (Buyoya's Military Committee for National Salvation), gov.party 1981–1987 (the constitution of 1981,
     UPRONA the only party) | 'b' gov.party 1966–1976 and 1980–1987 (UPRONA "only legal party 1966–76, 1980–91", WorldStatesmen), gov.military
     1976–1980 and 1987–1992 (the phase boundary of 1981 moves to 1980; Micombero's phase re-typed).
  D6 Gbudwe's Zande kingdom (S322 C063): 'a' recorded `i4` (one dated ruler, c. 1870–1905, with no dated succession; the X1381–X1382 reading
     of G14) | 'b' added c. 1870–1905, tier A (Junker, Casati and the Egyptian records), with a gap 1882–1884 (Gbudwe a prisoner of the Egyptian
     government): +1 polity, 2 phases, 1 row.
  D7 Records: the governments in exile of southern Sudan (1967–1970) and the Southern Sudan Liberation Movement (1971–1972) `i3`; the
     Republic of Martyazo (1–9 May 1972) `i3` | 'b' the SSLM of Joseph Lagu deferred to the Stage 3 close with the insurgent re-check.
Run from the repo root:  python changes/S333_G15_B10b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S333')
DATE = '2026-11-30'
W = 'enwiki'
RWA, BK, BDR, SSD, SHI = 'P01192', 'P01185', 'P01213', 'P01354', 'P00752'
BEL, SDN, CFS, BUR0 = 'P00974', 'P01149', 'P02342', 'P00850'
TAG = ('S3-G15-B10b (S333): ', 'S3-G15-B10b（S333）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    RWW=('enwiki_rwanda_g15b10b', 'English Wikipedia, "Rwanda", "History of Rwanda", "Politics of Rwanda", "List of presidents of Rwanda" and "Prime Minister of '
         'Rwanda" (rendered tables), "Constitution of Rwanda", "Grégoire Kayibanda", "Juvénal Habyarimana", "National Revolutionary Movement for Development", '
         '"Rwandan Patriotic Front", "Arusha Accords (Rwanda)", "Rwandan genocide", "Pasteur Bizimungu", "Paul Kagame", "Demographics of Rwanda" (UN table), '
         '"Flag of Rwanda" (built-in browser, through the API, S333)', 'https://en.wikipedia.org/wiki/Rwanda',
         'Presidents: Mbonyumutwa 28 January – 26 October 1961, Kayibanda 26 October 1961 – 5 July 1973 (independence 1 July 1962), Habyarimana 5 July 1973 – 6 '
         'April 1994, Sindikubwabo 8 April – 19 July 1994, Bizimungu 19 July 1994 – 23 March 2000, Kagame from 24 March 2000 (sworn 22 April 2000; elected 2003, '
         '2010, 2017, 2024); prime ministers: post abolished 1 July 1962 – 12 October 1991, Nsanzimana 12 October 1991 – 2 April 1992, Nsengiyaremye to 18 July '
         '1993, Uwilingiyimana to 7 April 1994 (assassinated), Kambanda 9 April – 19 July 1994, Twagiramungu to 31 August 1995, Rwigema to 8 March 2000, Makuza '
         'to 7 October 2011, Habumuremyi, Murekezi, Ngirente to 25 July 2025, Nsengiyumva from 25 July 2025; "By 1965, Parmehutu was the only legal party in the '
         'country"; the MRND established 5 July 1975, "From 1978 to 1991, the MRND was the only legal political party"; the RPF government of national unity; '
         '"Political organizing was banned until 2003"; Kagame "is considered to be Rwanda\'s de facto leader since 1994, from 1994 till 2000 while Vice President '
         'and Minister of Defence"; the constitution adopted by referendum on 26 May 2003 ("a presidential system"; "Politics of Rwanda": "a semi-presidential '
         'republic"), amended by referendum on 18 December 2015; area 26,338 km²; the flag of 1961 with a black "R" added in September 1961, the present flag adopted '
         'on 31 December 2001.'),
    WSR=('worldstatesmen_rwanda_g15b10b', 'WorldStatesmen, "Rwanda" (Rwanda.htm), read 2026-11-30 (S333)', 'https://www.worldstatesmen.org/Rwanda.htm',
         '28 Jan 1961 Rwandan Republic, UN trusteeship retained; 1 Jul 1962 independence; 4 Jun 2003 Republic of Rwanda; presidents Mbonyumutwa 28 Jan – 26 Oct 1961, '
         'Kayibanda 26 Oct 1961 – 5 Jul 1973 (MDR-Parmehutu), Habyarimana 5 Jul 1973 – 6 Apr 1994 ("president of the Committee for Peace and National Unity to 1 Aug '
         '1973"; Mil, 1975 MRND), Sindikubwabo 8 Apr – 18 Jul 1994 ("president of the National Development Council"), Bizimungu 19 Jul 1994 – 23 Mar 2000, Kagame '
         'from 23 Mar 2000 (interim to 22 Apr 2000); prime ministers as enwiki (Nsengiyumva from 25 Jul 2025); constitutions of 1995 (5 May 1995 – 26 May 2003) '
         'and 2003; MRND "1978–81 only legal party, 1975–1991".'),
    RWX=('rwanda_independent_g15b10b', 'Rwanda independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Rwanda '
         '(1962–present)"; the Constitution of the Rwandese Republic of 10 June 1991 (ICL project, University of Bern); EBSCO Research Starters, "Rwandan Hutus '
         'Overthrow Tutsi Monarchy"; University of Pennsylvania African Studies Center, "Rwanda – History"; UNHCR Refworld chronology; the Arusha Peace Agreement '
         '(1993); news of 2025–2026 (The New Times, Reuters via MyJoyOnline, Rio Times) (search extracts, 2026-11-30)',
         'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/rwanda-1962-present',
         'The Parmehutu regime "banned all other political parties in 1965" (EBSCO); "The constitution of 1962 was partially suspended, and the National Assembly '
         'dissolved" after the coup of 1973, the MRND launched in 1975 "as the nation\'s sole political party" (UPenn), "declared the only legal political party" '
         '(Refworld, July 1975); the constitution of 1991, art. 44: the president "shall appoint the Prime Minister and shall terminate his duties", art. 50: the '
         'government "shall be accountable to the National Assembly", arts. 82–83 censure; the Arusha Peace Agreement made the constitution of 1991 and the Accords '
         '"the Fundamental Law that shall govern the Country during the Transition period"; Kagame appointed Justin Nsengiyumva prime minister on 25 July 2025; '
         'no change of the presidency in 2026 (the United States sanctioned Rwanda\'s army in March 2026).'),
    BUW=('enwiki_burundi_g15b10b', 'English Wikipedia, "Burundi", "History of Burundi", "Kingdom of Burundi", "List of presidents of Burundi" and "Prime Minister '
         'of Burundi" (rendered tables), "Union for National Progress", "Mwambutsa IV of Burundi", "Ntare V of Burundi", "Michel Micombero", "Jean-Baptiste '
         'Bagaza", "Pierre Buyoya", "Ikiza", "Burundian Civil War", "Arusha Accords (Burundi)", "Demographics of Burundi" (UN table), "Flag of Burundi" (built-in '
         'browser, through the API, S333)', 'https://en.wikipedia.org/wiki/Burundi',
         'Independence 1 July 1962 as a constitutional monarchy under Mwambutsa IV; prime ministers Muhirwa 20 October 1961 – 10 June 1963, Ngendandumwe 18 June 1963 '
         '– 6 April 1964 and 7–15 January 1965 (assassinated), Nyamoya 6 April 1964 – 7 January 1965, Masumbuko (acting) 15–26 January 1965, Bamina 26 January – 30 '
         'September 1965, Biha 13 October 1965 – 8 July 1966, Micombero 11 July – 28 November 1966; the Hutu officers\' coup attempt of October 1965, Mwambutsa\'s flight; '
         '"On 8 July Ntare declared the dismissal of Prime Minister Léopold Biha and the suspension of the constitution"; on 28 November Micombero "abolished the '
         'monarchy and proclaimed Burundi a republic"; "Micombero declared Burundi a one-party state with UPRONA as the only legal party. He abolished the parliament '
         'and instead set up a \'National Revolutionary Council\'" ("effectively a military dictatorship"); Bagaza\'s coup of 1 November 1976, "the 30-member Supreme '
         'Revolutionary Council", dissolved in 1979, UPRONA\'s resurgence, the constitution of 1981; Buyoya\'s coup of 3 September 1987, "chairman of a 31-person '
         'military committee of national safety", Prime Minister Sibomana from October 1988, the constitution of 1992; presidents Ndadaye 10 July – 21 October 1993 '
         '(assassinated), Ngeze 21–27 October 1993, Kinigi (acting) 27 October 1993 – 5 February 1994, Ntaryamira to 6 April 1994, Ntibantunganya to 25 July 1996, '
         'Buyoya 25 July 1996 – 30 April 2003, Ndayizeye to 26 August 2005, Nkurunziza to 8 June 2020 (died), Ndayishimiye from 18 June 2020; prime ministers Nyamoya '
         '1972–1973, Nzambimana 1976–1978, Sibomana 1988–1993, Kinigi, Kanyenkiko, Nduwayo, Ndimira to 12 June 1998, post abolished to 24 June 2020, Bunyoni, '
         'Ndirakobuca, Ntahontuye from 5 August 2025; the Ikiza (1972); the civil war of 1993–2005; Gitega the political capital from December 2018; area 27,834 km²; '
         'the flag of 1967, its ratio changed on 27 September 1982.'),
    WSB=('worldstatesmen_burundi_g15b10b', 'WorldStatesmen, "Burundi" (Burundi.html; with Martyazo), read 2026-11-30 (S333)', 'https://www.worldstatesmen.org/Burundi.html',
         '1 Jul 1962 independence (Kingdom of Burundi); 28 Nov 1966 Republic of Burundi; constitutions of 1961, 1962, 1974, 1981, 13 Mar 1992 – 6 Jun 1998, 2001, 18 '
         'Mar 2005 – 7 Jun 2018, 7 Jun 2018; capital Bujumbura 1962 – 16 Jan 2019, then Gitega; Mwambutsa IV 30 Nov 1915 – 8 Jul 1966; Prince Charles Ndizeye '
         '(acting head of state) 8 Jul – 1 Sep 1966, Ntare V 1 Sep – 28 Nov 1966; presidents Micombero 28 Nov 1966 – 1 Nov 1976 (Mil/UPRONA), Bagaza 2 Nov 1976 – 3 '
         'Sep 1987 ("president of the Supreme Revolutionary Council to 9 Nov 1976"), Buyoya 3 Sep 1987 – 10 Jul 1993 ("president of the Military Committee for '
         'National Salvation to 9 Sep 1987"), Ndadaye, Ngeze ("chairman Committee of Public Salvation, in rebellion"), Kinigi (acting), Ntaryamira, Ntibantunganya '
         '(interim to 1 Oct 1994), Buyoya 25 Jul 1996 – 30 Apr 2003 ("provisional to 11 Jun 1998"), Ndayizeye, Nkurunziza (Niyombare 13–15 May 2015 "in rebellion"), '
         'Ndayishimiye from 18 Jun 2020; prime ministers as enwiki; UPRONA "only legal party 1966–76, 1980–91, dissolved Nov 1976–1980"; Martyazo: "1 May 1972 Hutu '
         'rebels proclaim secessionist state, Republic of Martyazo (République de Martyazo), inside the mountainous Vuzigo commune", "9 May 1972 Rebellion ended", '
         'president Antoine Serukwavu (?); flags 1962–1966, 29 Nov 1966 – 28 Jun 1967, adopted 28 Jun 1967.'),
    BUX=('burundi_independent_g15b10b', 'Burundi independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Burundi '
         '(1962–present)"; University of Pennsylvania African Studies Center, "Burundi – History"; UNHCR Refworld chronology; the UBC peace-agreements database; '
         'news of 2026 (AFP via EWN and AllAfrica, Africanews, Xinhua, CIA World Leaders) (search extracts, 2026-11-30)',
         'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/burundi-1962-present',
         '"Prime Minister Micombero suspended the constitution and dissolved the parliament in November 1966 ... The National Revolutionary Council (NRC) headed by '
         'Michel Micombero took control of the government on November 29, 1966. The NRC confirmed the status of the UPRONA as the country\'s" sole party (UCA); in '
         '1976 "the sole political party is abolished. A Supreme Revolutionary Council under military control is established" (Refworld); 1981 "UPRONA becomes the '
         'sole official party, and its president the sole candidate for the president" (UPenn); in 1987 "the civilian constitution of 1981 is abrogated and a 31 '
         'member Military Committee for National Salvation is formed to rule the country" (Refworld); Ndayishimiye named the CNDD-FDD candidate for the election '
         'of 2027 (26 April 2026), chairman of the African Union for 2026; Prime Minister Ntahontuye (CIA, May 2026).'),
    SSW=('enwiki_south_sudan_g15b10b', 'English Wikipedia, "South Sudan", "Politics of South Sudan", "List of heads of state of South Sudan" (rendered table), '
         '"South Sudanese Civil War", "Anyanya", "Joseph Lagu", "List of historical unrecognized states", "Lado Enclave", "Demographics of South Sudan" (UN table), '
         '"Flag of South Sudan" (built-in browser, through the API, S333)', 'https://en.wikipedia.org/wiki/South_Sudan',
         'Southern Sudan Autonomous Region 1972–1983 and 2005–2011 (presidents of the Government of Southern Sudan: Garang 9–30 July 2005, Kiir from 11 August 2005); '
         'the Republic of South Sudan from 9 July 2011, President Salva Kiir; "In July 2013, Kiir dismissed all his Ministers, including Vice President Riek '
         'Machar"; the civil war from December 2013 between the SPLM in government and the SPLM-IO; the Anyanya founded at Kampala on 19 August 1963; Aggrey Jaden\'s '
         'Southern Sudan Provisional Government, renamed the Nile Provisional Government under Gordon Muortat Mayen (1969); Lagu "assumed leadership of the movement '
         'both politically and militarily ... renamed the South Sudan Liberation Movement", the Addis Ababa agreement of 1972; the Lado Enclave "a leased territory '
         'administered by the Congo Free State and later by the Belgian Congo that existed from 1894 until 1910", the lease of 12 May 1894, Chaltin\'s victory at '
         'Rejaf (February 1897); area 619,745 km²; the flag adopted in 2005 for the autonomous region.'),
    WSS=('worldstatesmen_south_sudan_g15b10b', 'WorldStatesmen, "South Sudan" (South_Sudan.html; with the Shilluk reths, the Lado Enclave and the rebel governments), '
         'read 2026-11-30 (S333)', 'https://www.worldstatesmen.org/South_Sudan.html',
         '9 Jul 2005 Autonomous Government of Southern Sudan; 9 Jul 2011 independence; President Salva Kiir Mayardit from 9 Jul 2011; "Governments in Exile (Based in '
         'Kampala, Uganda)": the Southern Sudan Provisional Government (Aug 1967 – 27 Mar 1969; president Aggrey Jaden 15 Aug 1967 – 27 Mar 1969, at Bungu), the '
         'Provisional Government of the Nile (Mar 1969 – 23 Jul 1970; Gordon Muortat Mayen), the Anyidi Revolutionary Government "in opposition to NPG" (16 Jul '
         '1969 – Apr 1970; Emilio Tafeng Odongi); the SSLF/SSLM under Joseph Lagu Oct 1969 – 28 Mar 1972; the Lado Enclave (Congo occupation from 17 Feb 1897, handed '
         'to the Anglo-Egyptian Sudan 10 Jun 1910, capital Rejaf); the Shilluk: "c.1545 Shilluk (Chollo) kingdom founded"; reths Nyikang c.1545, Col, Dak, Nyidoro to '
         'c.1600, Odak Ocwolo c.1600–c.1635, Duwat c.1635–c.1650, Bwoc c.1650–c.1660, Akac c.1660–c.1661, Abudok nya Bwoc (f) c.1661–c.1667, Tokot c.1667–c.1690, '
         'Tugo c.1690–c.1710, Okon c.1710–c.1715, Nyadwai c.1715–c.1745, Ngu Abab (in rebellion) c.1740–c.1745, Muko c.1745–c.1750, Wak c.1750–c.1760, Tyelgut '
         'c.1760–c.1770, Kudit c.1770–c.1780, Yor Nyakwac c.1780–c.1820, Aney c.1820–c.1825, Akwot c.1825–c.1835, Awin c.1835–c.1840, Akoc c.1840–c.1845, Nyidok '
         'c.1845 – Feb 1859, Acin 1859, Kwadker 1859–1861, Ajang 1861–1875 … Kwongo wad Dak Padiet from 27 Apr 1993; population 12,703,714 (2024).'),
    SSX=('south_sudan_independent_g15b10b', 'South Sudan independent sources: Human Rights Watch (15 September 2025); International IDEA Democracy Tracker (September '
         '2025); UN Security Council S/2026/58 (2 February 2026); Al Jazeera (22 September 2025, 23 September and 14 November 2026); AP via ABC News (September '
         '2026); Africa Center for Strategic Studies, "Elections 2026"; The EastAfrican (November 2026) (search extracts, 2026-11-30)',
         'https://www.hrw.org/news/2025/09/15/south-sudan-ensure-due-process-fair-trials-of-opposition',
         'Machar placed under house arrest on 26 March 2025 after the Nasir attack, charged on 11 September 2025 with murder, treason and crimes against humanity and '
         'suspended as first vice president; his trial opened on 22 September 2025; Kiir reinstated James Wani Igga as vice-president in place of Benjamin Bol Mel '
         '(12 November 2025); Kiir dissolved the transitional unity government and appointed a caretaker administration (September 2026); the elections set for 22 '
         'December 2026 were postponed to 11 February 2027 (14 November 2026).'),
    SHX=('shilluk_independent_g15b10b', 'Shilluk independent sources: Mercer, "Shilluk Trade and Politics from the Mid-Seventeenth Century to 1861", Journal of '
         'African History 12 (1971) (title and abstract); Ogot (ed.), UNESCO General History of Africa V (1998), as cited in enwiki "Shilluk Kingdom"; Beswick, '
         '"The Role of Slavery in the Rise and Fall of the Shilluk Kingdom" (2014) (search extracts, 2026-11-30)', 'https://doi.org/10.1017/s0021853700010859',
         'Shilluk trade and politics are studied from the mid-seventeenth century, when royal authority grew, to 1861, the end of the independent kingdom; the reths '
         'are dated by reigns from the mid-17th century, the earlier kings by tradition only.'),
    GBX=('zande_independent_g15b10b', 'Zande independent sources: Braak, Overcoming ruptures: Zande identity, governance, and tradition (Leiden 2023), timeline; Eye '
         'Radio (9 February 2022) and the Rift Valley Institute coronation report (2022); the Pitt Rivers Museum Southern Sudan project (Evans-Pritchard photographs) '
         '(search extracts, 2026-11-30)', 'https://scholarlypublications.universiteitleiden.nl/access/item%3A3304679/view',
         '"+-1860-1905, Febr. 10th Reign of King Gbudwe, ended when he was killed during or after an Anglo-Egyptian colonial military patrol"; "the death of the '
         'last sovereign ruler, Gbudwe ... in 1905"; "+-1600-1855 Ascent of Avungara, formation of Zande kingdoms, competition"; the Azande Kingdom revived as a '
         'traditional monarchy at Yambio on 9 February 2022 ("the Azande has never had a successor for more than a century").'),
    WGB=('enwiki_gbudwe_g15b10b', 'English Wikipedia, "Gbudwe", "Azande people" (built-in browser, through the API, S333)', 'https://en.wikipedia.org/wiki/Gbudwe',
         'Gbudwe Bazingbi (Yambio), "the Azande King in South Sudan from 1870–1905"; a civil war with his brothers after their father\'s death in the early 1870s; '
         'captured by an Egyptian expedition from the Bahr el Ghazal under Lupton Bey in 1882 and released by the Mahdists the next year; defeated the Mahdist force '
         'of Arabi Dafalla at Burekiwe (1898); attacked the Belgian forts (1904); killed or died in British custody on 10 February 1905, "with his demise the era of '
         'Azande independence was finally over"; the Vungara princes "distributed provinces to all his sons".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'
SHSRC = X2(W, 'enwiki_shilluk_g15b10b', 'worldstatesmen_south_sudan_g15b10b', 'shilluk_independent_g15b10b')
d.add_source('enwiki_shilluk_g15b10b', 'English Wikipedia, "Shilluk Kingdom", "Shilluk people" (built-in browser, through the API, S333)',
             'https://en.wikipedia.org/wiki/Shilluk_Kingdom', DATE,
             '"According to Shilluk legends, the kingdom was founded in 1490" by Nyikang; King Odak Ochollo (c. 1600–1635) allied with Darfur; "After 1650 the Shilluk '
             'population ... appeared to gain a sense of national unity, accompanied by a strengthening of royal authority", "the military success of the Shilluk King '
             'Dhokoth (c. 1670–1690)"; "King Tugø ... (c. 1690–1710) ... founded Fashoda as the permanent residence of the Shilluk kings"; the peak in the 18th century as '
             'Sennar declined, expansion to the confluence of the Niles; Reth Nyokwejø (Yör) c. 1780–1820, when Dinka and Nuer crossed the Sobat; "The first confirmed '
             'slave raid by northerners into Shilluk land occurred in 1826"; "the destruction of the kingdom in the early 1860s"; "The Shilluk king is currently not an '
             'independent political leader, but a traditional chieftain"; Reth Kwongo Dak Padiet from 1993; "during the nineteenth century they were estimated at '
             '200,000".')

# ------------------------------------------------------------------ vocabulary terms
d.add_term('ethnic_groups', source=SSW, id='eth.nuer', en='Nuer', zh='努尔', parent='eth.nilotic_peoples', note_en='The Nilotic Naath of the Upper Nile and Sobat basins',
           note_zh='上尼罗河与索巴特河流域之尼罗特纳斯人', level='people')
d.request_wikidata('ethnic_groups', 'eth.nuer', 'Nuer people')

SRC = {RWA: X2(W, RWW, WSR, RWX), BK: X2(W, BUW, WSB, BUX), BDR: X2(W, BUW, WSB, BUX), SSD: X2(W, SSW, WSS, SSX), SHI: SHSRC}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [RWA, BK, BDR, SSD, SHI]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(RWA, source=SRC[RWA], enwiki='Rwanda', wikidata='Q1037')
SP(RWA, 1, 1962, '', XA, '', CT,
   'The Rwandese Republic from independence (1 July 1962), when the UN trusteeship over Ruanda-Urundi ended (A0752), Grégoire Kayibanda its president; '
   'named the Republic of Rwanda by the constitution of 2003. Nominal start: 1961 (the republic proclaimed at Gitarama on 28 January 1961, the monarchy '
   'abolished, under the Belgian trusteeship: I2). Phases follow the government type and the regimes (A.3; D2 a, D3 a, D4 a): Kayibanda\'s republic; the '
   'Parmehutu one-party state from 1965; Habyarimana\'s military government after the coup of 5 July 1973; the MRND one-party state from 1975; the '
   'multiparty constitution of 10 June 1991 during the war with the RPF; the genocide of April–July 1994 under the interim government; the RPF\'s government of '
   'national unity under the Fundamental Law (the constitution of 1991 and the Arusha Accords); Kagame\'s presidency in the transition; and the constitution '
   'of 2003. The state continues, so no end is recorded.',
   '卢旺达共和国（Rwandese Republic），自独立（1962年7月1日）起，是日联合国对卢旺达—乌隆迪之托管结束（A0752），格雷戈瓦·卡伊班达为总统；2003年宪法改称卢旺达共和国（Republic of Rwanda）。'
   '名义起始：1961年（1961年1月28日于吉塔拉马宣布共和、废除君主制，时在比利时托管下：I2）。阶段依政体与政权划分（A.3；D2 a、D3 a、D4 a）：卡伊班达之共和国；1965年起帕梅胡图党一党制国家；'
   '1973年7月5日政变后哈比亚利马纳之军政府；1975年起全国发展革命运动一党制国家；与卢旺达爱国阵线交战期间之1991年6月10日多党宪法；1994年4—7月临时政府治下之种族灭绝；'
   '依《基本法》（1991年宪法与《阿鲁沙协定》）之爱国阵线民族团结政府；过渡期间卡加梅之总统任期；以及2003年宪法。国家延续，故未记终止。')
d.set_polity(BK, source=SRC[BK], enwiki='', wikidata='')
SP(BK, 1, 1962, 1966, XA, XA, CT,
   'The Kingdom of Burundi as an independent constitutional monarchy, from the end of the UN trusteeship (1 July 1962; A0752) to the republic (28 November '
   '1966, R1): Mwambutsa IV, mwami since 1915, with UPRONA prime ministers; a restoration of the kingdom of P00850, which ended in 1903 (§3.3: an '
   'interruption of 59 years under German and Belgian rule). The stored start is independence (no other start is claimed for this polity: the monarchy\'s years under colonial '
   'rule are recorded as the end status of P00850). The assassinations of Ngendandumwe (January 1965), the Hutu officers\' coup attempt and Mwambutsa\'s flight '
   '(October 1965), Prince Charles Ndizeye\'s seizure of power as Ntare V (8 July 1966, the constitution suspended). Ends when Prime Minister Michel Micombero '
   'deposed Ntare V and proclaimed the republic (28 November 1966); the monarchy was abolished, so no later end is recorded (Ntare V was killed in 1972). The '
   'enwiki article "Kingdom of Burundi" covers the kingdom from the 17th century and is set on P00850 only. Evidence tier A (I4 v1.24).',
   '布隆迪王国作为独立之君主立宪国，自联合国托管结束（1962年7月1日；A0752）至共和（1966年11月28日，R1）：1915年起在位之姆瓦米姆瓦姆布察四世与乌普罗纳党总理；系P00850王国之复国，该王国止于1903年（§3.3：'
   '德比统治下中断59年）。所存起始即独立（本政体未有其他起始：君主于殖民时期之岁月记作P00850之终止状态）。恩根丹杜姆韦遇刺（1965年1月），胡图族军官政变未遂与姆瓦姆布察出逃（1965年10月），'
   '查尔斯·恩迪泽耶王子以恩塔雷五世夺权（1966年7月8日，宪法中止）。止于总理米歇尔·米孔贝罗废黜恩塔雷五世、宣布共和（1966年11月28日）；君主制废除，故不另记其后之终止（恩塔雷五世于1972年遇害）。'
   '英文维基“Kingdom of Burundi”条目涵盖17世纪以来之王国，仅设于P00850。证据等级A（I4 v1.24）。')
d.set_polity(BDR, source=SRC[BDR], enwiki='Burundi', wikidata='Q967')
SP(BDR, 1, 1966, '', XA, '', CT,
   'The Republic of Burundi proclaimed by Michel Micombero (28 November 1966, R1). The stored start is the republic (no earlier start is claimed). Phases follow '
   'the government type and the regimes (A.3; D3 a, D5 a): Micombero\'s National Revolutionary Council and the Ikiza of 1972; Bagaza\'s Supreme Revolutionary '
   'Council (1976); the UPRONA one-party constitution of 1981; Buyoya\'s Military Committee for National Salvation (1987); the multiparty constitution of 13 '
   'March 1992 and Ndadaye\'s election; the civil war after his assassination (October 1993); Buyoya\'s second coup (25 July 1996); the transitional '
   'constitutional act of June 1998 and the Arusha transitional government of 1 November 2001; the constitution of 2005 under Nkurunziza, the third-term crisis '
   'of 2015, and Ndayishimiye\'s presidency under the constitution of 2018, Gitega the political capital. The state continues, so no end is recorded.',
   '布隆迪共和国，由米歇尔·米孔贝罗宣布（1966年11月28日，R1）。所存起始即共和（未有更早之起始）。阶段依政体与政权划分（A.3；D3 a、D5 a）：米孔贝罗之全国革命委员会与1972年之“伊基扎”；'
   '巴加扎之最高革命委员会（1976年）；1981年乌普罗纳党一党制宪法；布约亚之救国军事委员会（1987年）；1992年3月13日多党宪法与恩达达耶当选；其遇刺（1993年10月）后之内战；布约亚第二次政变'
   '（1996年7月25日）；1998年6月过渡宪法法令与2001年11月1日之阿鲁沙过渡政府；恩库伦齐扎治下之2005年宪法、2015年第三任期危机，以及恩达伊施米耶依2018年宪法之总统任期，基特加为政治首都。'
   '国家延续，故未记终止。')
d.set_polity(SSD, source=SRC[SSD], enwiki='South Sudan', wikidata='Q958')
SP(SSD, 1, 2011, '', XA, '', CT,
   'The Republic of South Sudan from independence (9 July 2011), after the referendum of January 2011 under the Comprehensive Peace Agreement, Salva Kiir its '
   'president under the transitional constitution of 2011. The stored start is independence (no earlier start is claimed: the autonomous Government of Southern '
   'Sudan of 2005–2011 was a unit of Sudan, X1410, and the governments in exile of 1967–1970 are recorded `i3`, D7 a). Phases follow the regime\'s crises: '
   'independence and the first government; the civil war between the SPLM in government and Riek Machar\'s SPLM-IO (December 2013 – February 2020) with the '
   'agreements of 2015 and 2018; the revitalised transitional government of national unity (22 February 2020); Machar\'s arrest (26 March 2025), his trial and '
   'the end of the unity government (dissolved in September 2026), the elections postponed to February 2027. The state continues, so no end is recorded.',
   '南苏丹共和国，自独立（2011年7月9日）起，系依《全面和平协议》于2011年1月公投后独立，萨尔瓦·基尔依2011年过渡宪法任总统。所存起始即独立（未有更早之起始：2005—2011年南苏丹自治政府为苏丹之单位，X1410；'
   '1967—1970年之流亡政府记作`i3`，D7 a）。阶段依政权之危机划分：独立与首届政府；执政之苏人解与里克·马沙尔之苏人解（反对派）之内战（2013年12月—2020年2月）及2015、2018年之协议；'
   '重振之过渡民族团结政府（2020年2月22日）；马沙尔被捕（2025年3月26日）、受审与团结政府终结（2026年9月解散），选举推迟至2027年2月。国家延续，故未记终止。')
d.set_polity(SHI, source=SRC[SHI], enwiki='Shilluk Kingdom', wikidata='Q3482103')
SP(SHI, 1, 1650, 1861, CA, XA, PB,
   'The kingdom of the Shilluk (Chollo) on the left bank of the White Nile from Lake No northwards, under the reth, a sacred king of the line of Nyikang, from '
   'Bwoc, the first reth of the dated list, about 1650 (D1 a: Mercer\'s study of Shilluk trade and politics begins in the mid-17th century, when "a '
   'strengthening of royal authority" followed; WorldStatesmen\'s dates agree with enwiki\'s for Dhokoth, Tugo and Yor). Traditional (nominal) start: c. 1490 '
   '(Nyikang, founder in Shilluk legend, "the kingdom was founded in 1490"; WorldStatesmen c. 1545), the six reths before Bwoc (Nyikang, Col, Dak, Nyidoro, Odak '
   'Ocollo, Duwat) being known from tradition only. Fashoda the royal seat from Tugo (c. 1690); the height of the kingdom in the 18th century as Sennar '
   'declined, its canoes raiding down the White Nile; the Dinka and Nuer crossing of the Sobat under Yor Nyakwac (c. 1780–1820) and the Turco-Egyptian slave '
   'raids from 1826. Ends in 1861 with the death of Kwadker in the wars with the Turco-Egyptian government and the slavers (Mercer ends the independent kingdom '
   'in 1861; enwiki: "the destruction of the kingdom in the early 1860s"). Nominal end: none (the reths reigned on under Egyptian, Mahdist and Anglo-Egyptian '
   'rule and the reth reigns today as a traditional king, Kwongo Dak Padiet from 1993). Evidence tier B (I4 v1.24): first contemporary record 18th century (the '
   'first European and Funj reports, James Bruce in 1772: borderline to the midpoint of 1755, decided by the reth list before it, which is tradition).',
   '希卢克（乔洛）人之王国，位于白尼罗河左岸自诺湖以北，由雷斯即尼扬卡恩一系之神圣王统治，自有年代王表之首位雷斯布沃克约1650年起（D1 a：默瑟之希卢克贸易与政治研究始于17世纪中叶，'
   '其时“王权加强”；WorldStatesmen所载多科思、图戈与约尔之年代与英文维基相合）。传统（名义）起始：约1490年（希卢克传说之开国者尼扬卡恩，“王国建于1490年”；WorldStatesmen作约1545年），'
   '布沃克之前六位雷斯（尼扬卡恩、科尔、达克、尼多罗、奥达克·奥科洛、杜瓦特）仅见于传说。自图戈（约1690年）起法绍达为王都；18世纪桑纳尔衰落时王国臻于极盛，其独木舟沿白尼罗河下行劫掠；'
   '约尔·尼亚克瓦奇（约1780—1820年）时丁卡人与努尔人渡索巴特河，1826年起土埃政府之奴隶劫掠。止于1861年克瓦德克尔死于与土埃政府及奴隶贩子之战（默瑟以1861年为独立王国之终；英文维基：'
   '“王国于1860年代初被毁”）。名义终止：无（雷斯于埃及、马赫迪与英埃统治下继续在位，今仍为传统国王，1993年起为夸恩戈·达克·帕迪耶特）。证据等级B（I4 v1.24）：最早同时代记载为18世纪'
   '（欧洲与丰吉之最早报道，1772年詹姆斯·布鲁斯：距中点1755年属临界，依其前之雷斯王表为传说而定）。')

PH = {}
PH[RWA] = d.rephase(RWA, [
    P(1962, 1965, 'Kayibanda\'s republic', '卡伊班达之共和国',
      'From independence (1 July 1962): the Hutu republic of the Parmehutu with Kayibanda as president (elected 26 October 1961), the UNAR ministers dismissed '
      '(February 1963), the Inyenzi raid from Burundi and the massacres of Tutsi in Gikongoro (December 1963), until the election of 10 March 1965, held with '
      'Parmehutu the only legal party (D2 a).', '自独立（1962年7月1日）起：帕梅胡图党之胡图族共和国，卡伊班达任总统（1961年10月26日当选），罢免卢旺达民族联盟部长（1963年2月），'
      '“伊年齐”自布隆迪来袭与吉孔戈罗之屠杀图西人（1963年12月），至1965年3月10日选举，时帕梅胡图党为唯一合法政党（D2 a）。', short=('three years before the one-party election', '一党选举前之三年')),
    P(1965, 1973, 'The Parmehutu one-party state', '帕梅胡图党一党制国家',
      'From the election of 10 March 1965, Kayibanda unopposed and MDR-Parmehutu winning every seat after the other parties were banned: the re-election of 1969, '
      'the regional rivalry of the south against the northern officers and the anti-Tutsi purges of 1973, until Habyarimana\'s coup (5 July 1973) (D2 a).',
      '自1965年3月10日选举起，其他政党被禁后卡伊班达无对手当选，民主共和运动—帕梅胡图党囊括全部议席：1969年连任，南方与北方军官之地域对立及1973年之反图西清洗，至哈比亚利马纳政变（1973年7月5日）止（D2 a）。',
      short=('eight years of single-party rule', '八年一党统治')),
    P(1973, 1975, 'Habyarimana\'s military government', '哈比亚利马纳之军政府',
      'From the coup of 5 July 1973: the Committee for Peace and National Unity of the army officers, the National Assembly dissolved and the constitution of 1962 '
      'partly suspended, Parmehutu suspended, Habyarimana president with the officers\' committee, until the founding of the MRND (5 July 1975).',
      '自1973年7月5日政变起：军官之和平与民族团结委员会，解散国民议会并部分中止1962年宪法，中止帕梅胡图党，哈比亚利马纳与军官委员会共治，至全国发展革命运动成立（1975年7月5日）止。',
      short=('two years of army rule', '两年军人统治')),
    P(1975, 1991, 'The MRND one-party state', '全国发展革命运动一党制国家',
      'From the founding of the MRND as the only party (5 July 1975), every citizen a member under the constitution of 1978: Habyarimana re-elected unopposed in '
      '1978, 1983 and 1988, the akazu of his northern circle, the collapse of coffee prices and the RPF\'s invasion from Uganda (1 October 1990), until the '
      'multiparty constitution (10 June 1991).', '自全国发展革命运动作为唯一政党成立（1975年7月5日）起，依1978年宪法全体公民皆为党员：哈比亚利马纳于1978、1983与1988年无对手连任，'
      '其北方亲信之“阿卡祖”，咖啡价格崩跌，卢旺达爱国阵线自乌干达入侵（1990年10月1日），至多党宪法（1991年6月10日）止。'),
    P(1991, 1994, 'The multiparty transition and the war', '多党过渡与战争',
      'From the constitution of 10 June 1991, with a prime minister the president appointed and dismissed (D3 a): the opposition parties in coalition governments '
      'under Nsengiyaremye and Uwilingiyimana, the civil war with the RPF, the Hutu Power movement and the Interahamwe, the Arusha Accords (4 August 1993) and '
      'UNAMIR, until the shooting down of Habyarimana\'s plane (6 April 1994).', '自1991年6月10日宪法起，总理由总统任免（D3 a）：恩森吉亚雷米耶与乌维林吉伊马纳之反对党联合政府，'
      '与卢旺达爱国阵线之内战，“胡图权力”运动与联攻派民兵，《阿鲁沙协定》（1993年8月4日）与联合国卢旺达援助团，至哈比亚利马纳座机被击落（1994年4月6日）止。',
      short=('three years of war and transition', '三年战争与过渡')),
    P(1994, 1994, 'The genocide and the interim government', '种族灭绝与临时政府',
      'From the assassination of Habyarimana (6 April 1994) and of Prime Minister Uwilingiyimana (7 April): the interim government of Sindikubwabo and Kambanda '
      '(9 April) at Kigali and Gitarama, the genocide in which some 500,000 to 800,000 Tutsi and moderate Hutu were killed in about a hundred days, the RPF\'s '
      'renewed war and the fall of Kigali (4 July), until the RPF formed its government (19 July 1994).',
      '自哈比亚利马纳遇刺（1994年4月6日）与乌维林吉伊马纳总理遇害（4月7日）起：辛迪库布瓦博与坎班达之临时政府（4月9日）驻基加利与吉塔拉马，约百日内五十万至八十万图西人与温和派胡图人遭杀戮之种族灭绝，'
      '爱国阵线重启战争与基加利陷落（7月4日），至爱国阵线组建政府（1994年7月19日）止。', short=('the hundred days of the genocide', '种族灭绝之百日')),
    P(1994, 2000, 'The government of national unity', '民族团结政府',
      'From the RPF\'s government of 19 July 1994, President Bizimungu with Paul Kagame as vice-president, minister of defence and effective ruler (D4 a), under the '
      'Fundamental Law (the constitution of 1991 and the Arusha Accords): the refugee camps in Zaire, the Kibeho killings (1995), the First and Second Congo Wars '
      '(1996–2003), the insurgency in the north-west, the gacaca courts in preparation, until Bizimungu\'s resignation (23 March 2000).',
      '自爱国阵线1994年7月19日政府起，比齐蒙古任总统，保罗·卡加梅任副总统、国防部长与实际领导人（D4 a），依《基本法》（1991年宪法与《阿鲁沙协定》）：扎伊尔之难民营，基贝霍杀戮（1995年），'
      '第一次与第二次刚果战争（1996—2003年），西北部之叛乱，筹备“加卡卡”法庭，至比齐蒙古辞职（2000年3月23日）止。', short=('six years of the transitional government', '过渡政府之六年')),
    P(2000, 2003, 'Kagame\'s transitional presidency', '卡加梅之过渡总统任期',
      'From Kagame\'s succession (24 March 2000; sworn 22 April): Makuza\'s government, the Second Congo War to the Pretoria agreement (2002), the new flag and '
      'anthem (2001–2002), until the constitution adopted by referendum on 26 May 2003 and promulgated on 4 June 2003.',
      '自卡加梅继任（2000年3月24日；4月22日宣誓）起：马库扎政府，第二次刚果战争至《比勒陀利亚协议》（2002年），新国旗与国歌（2001—2002年），至2003年5月26日公投通过、6月4日颁布之宪法止。',
      short=('three years before the constitution', '宪法前之三年')),
    P(2003, '', 'The constitution of 2003', '2003年宪法时期',
      'From the constitution of 4 June 2003, an elected president beside a prime minister he appoints and dismisses (D3 a), the RPF dominant: Kagame elected in '
      '2003, 2010, 2017 and 2024 after the referendum of 2015 lifted his term limits, the growth and the gacaca courts (to 2012), the M23 wars in the Kivus and the '
      'sanctions of 2026, Prime Minister Nsengiyumva from 2025.', '自2003年6月4日宪法起，民选总统与其任免之总理并存（D3 a），爱国阵线居主导：卡加梅于2003、2010、2017与2024年当选，'
      '其间2015年公投取消其任期限制，经济增长与“加卡卡”法庭（至2012年），基伍之“M23”战争与2026年之制裁，2025年起恩森吉尤姆瓦任总理。')],
    source=SRC[RWA], reason='S333: re-cut by government type and regimes (A.3; D2 a, D3 a, D4 a)')
PH[BK] = d.rephase(BK, [
    P(1962, 1966, 'Mwambutsa IV\'s constitutional monarchy', '姆瓦姆布察四世之君主立宪',
      'From independence (1 July 1962): UPRONA governments after Rwagasore\'s murder (1961), the Hutu–Tutsi rivalry, Ngendandumwe\'s assassination (15 January '
      '1965), the elections of May 1965 won by Hutu candidates, the king\'s appointment of Biha and the Hutu officers\' coup attempt (October 1965), Mwambutsa\'s '
      'flight to Switzerland, until Prince Charles Ndizeye deposed his father (8 July 1966).', '自独立（1962年7月1日）起：鲁瓦加索尔遇害（1961年）后之乌普罗纳党政府，胡图与图西之对立，'
      '恩根丹杜姆韦遇刺（1965年1月15日），1965年5月胡图候选人胜选之选举，国王任命比哈与胡图族军官政变未遂（1965年10月），姆瓦姆布察出走瑞士，至查尔斯·恩迪泽耶王子废黜其父（1966年7月8日）止。',
      short=('four years of the independent kingdom', '独立王国之四年')),
    P(1966, 1966, 'Ntare V and Micombero', '恩塔雷五世与米孔贝罗',
      'From Prince Charles Ndizeye\'s seizure of power (8 July 1966), the constitution suspended and Captain Michel Micombero his prime minister (11 July): Ndizeye '
      'crowned as Ntare V (1 September), the army\'s growing power, until Micombero deposed him during a visit to Kinshasa and proclaimed the republic (28 November '
      '1966).', '自查尔斯·恩迪泽耶王子夺权（1966年7月8日）起，宪法中止，米歇尔·米孔贝罗上尉任其总理（7月11日）：恩迪泽耶加冕为恩塔雷五世（9月1日），军队权势日增，'
      '至米孔贝罗趁其访问金沙萨时废黜之并宣布共和（1966年11月28日）止。', short=('the four months of Ntare V', '恩塔雷五世之四个月'))],
    source=SRC[BK], reason='S333: two phases (the kingdom of Mwambutsa IV and Ntare V)')
PH[BDR] = d.rephase(BDR, [
    P(1966, 1976, 'Micombero\'s First Republic', '米孔贝罗之第一共和国',
      'From the republic (28 November 1966): the National Revolutionary Council of officers in place of parliament, UPRONA the only party, the purges of Hutu '
      'officers (1969), the Hutu rising in the south and the Ikiza of 1972 in which the army killed some 100,000 to 300,000 Hutu, Ntare V killed (29 April 1972), '
      'the constitution of 1974, until Bagaza\'s coup (1 November 1976) (D5 a).', '自共和（1966年11月28日）起：以军官组成之全国革命委员会代替议会，乌普罗纳党为唯一政党，清洗胡图族军官（1969年），'
      '南部胡图人起事与1972年军队杀戮约十万至三十万胡图人之“伊基扎”，恩塔雷五世遇害（1972年4月29日），1974年宪法，至巴加扎政变（1976年11月1日）止（D5 a）。'),
    P(1976, 1981, 'Bagaza\'s Supreme Revolutionary Council', '巴加扎之最高革命委员会',
      'From Jean-Baptiste Bagaza\'s coup (1 November 1976): the 30-member Supreme Revolutionary Council of Tutsi officers, the constitution suspended and UPRONA '
      'dissolved, land and electoral reforms, villagisation, the council dissolved and UPRONA revived (1979–1980), until the constitution of 1981 (D5 a).',
      '自让—巴蒂斯特·巴加扎政变（1976年11月1日）起：三十名图西族军官组成之最高革命委员会，中止宪法、解散乌普罗纳党，土地与选举改革，村落化，委员会解散而乌普罗纳党复兴（1979—1980年），'
      '至1981年宪法止（D5 a）。', short=('five years of military council rule', '五年军事委员会统治')),
    P(1981, 1987, 'The UPRONA one-party state', '乌普罗纳党一党制国家',
      'From the constitution approved by referendum on 18 November 1981, UPRONA the only party and its president the only candidate: the National Assembly of 1982, '
      'Bagaza re-elected unopposed (1984), the campaign against the Catholic Church, until Buyoya\'s coup (3 September 1987) (D5 a).',
      '自1981年11月18日公投通过之宪法起，乌普罗纳党为唯一政党，其主席为唯一候选人：1982年国民议会，巴加扎无对手连任（1984年），打压天主教会，至布约亚政变（1987年9月3日）止（D5 a）。',
      short=('six years of the one-party constitution', '一党制宪法之六年')),
    P(1987, 1992, 'Buyoya\'s Military Committee', '布约亚之救国军事委员会',
      'From Pierre Buyoya\'s coup (3 September 1987): the constitution of 1981 abrogated and the 31-member Military Committee for National Salvation in power, the '
      'Ntega and Marangara killings (August 1988), a Hutu prime minister (Sibomana, October 1988), the Charter of National Unity approved by referendum (1991), '
      'until the multiparty constitution (13 March 1992) (D5 a).', '自皮埃尔·布约亚政变（1987年9月3日）起：废除1981年宪法，三十一人之救国军事委员会掌权，恩特加与马兰加拉杀戮（1988年8月），'
      '胡图族总理（西博马纳，1988年10月），公投通过《民族团结宪章》（1991年），至多党宪法（1992年3月13日）止（D5 a）。', short=('five years of the military committee', '军事委员会之五年')),
    P(1992, 1993, 'The constitution of 1992 and Ndadaye', '1992年宪法与恩达达耶',
      'From the multiparty constitution of 13 March 1992, an elected president beside a prime minister he appoints and dismisses (D3 a): the elections of June 1993 '
      'won by Melchior Ndadaye and FRODEBU, the first Hutu president (10 July 1993), until his assassination in the officers\' coup attempt (21 October 1993).',
      '自1992年3月13日多党宪法起，民选总统与其任免之总理并存（D3 a）：梅尔希奥·恩达达耶与布隆迪民主阵线赢得1993年6月选举，首位胡图族总统（1993年7月10日），至其于军官政变未遂中遇刺（1993年10月21日）止。',
      short=('the year and a half of the multiparty transition', '多党过渡之一年半')),
    P(1993, 1996, 'The civil war presidencies', '内战中之总统们',
      'From Ndadaye\'s assassination (21 October 1993): the killings of Tutsi and the army\'s reprisals, Kinigi\'s acting government, Ntaryamira killed with '
      'Habyarimana (6 April 1994), Ntibantunganya under the Convention of Government (September 1994), the CNDD-FDD rebellion, until Buyoya\'s coup (25 July 1996).',
      '自恩达达耶遇刺（1993年10月21日）起：屠杀图西人与军队报复，基尼吉之代理政府，恩塔里亚米拉与哈比亚利马纳同遭杀害（1994年4月6日），依《政府公约》之恩蒂班通加尼亚（1994年9月），'
      '保卫民主全国委员会—保卫民主力量之叛乱，至布约亚政变（1996年7月25日）止。', short=('three years of civil war under elected governments', '民选政府下之三年内战')),
    P(1996, 1998, 'Buyoya\'s second coup', '布约亚第二次政变',
      'From Buyoya\'s coup (25 July 1996): the constitution of 1992 suspended, Buyoya provisional president with the army, the regional sanctions (1996–1999), '
      'regroupment camps, the Arusha talks under Nyerere, until the transitional constitutional act (6 June 1998).',
      '自布约亚政变（1996年7月25日）起：中止1992年宪法，布约亚依靠军队任临时总统，地区制裁（1996—1999年），集中营，尼雷尔主持之阿鲁沙谈判，至过渡宪法法令（1998年6月6日）止。',
      short=('two years of military rule', '两年军人统治')),
    P(1998, 2001, 'The partnership government', '伙伴政府',
      'From the transitional constitutional act of 6 June 1998, the "partnership" of Buyoya with FRODEBU in the National Assembly, two vice-presidents and no '
      'prime minister: the Arusha Peace and Reconciliation Agreement (28 August 2000) under Nyerere and Mandela, until the transitional government (1 November 2001).',
      '自1998年6月6日过渡宪法法令起，布约亚与国民议会中之布隆迪民主阵线“伙伴”共治，设两名副总统而不设总理：曼德拉与尼雷尔主持之《阿鲁沙和平与和解协议》（2000年8月28日），至过渡政府（2001年11月1日）止。',
      short=('three years of the partnership', '伙伴共治之三年')),
    P(2001, 2005, 'The Arusha transitional government', '阿鲁沙过渡政府',
      'From the transitional government of 1 November 2001 under the Arusha Agreement and the transitional constitution: Buyoya for eighteen months, then Domitien '
      'Ndayizeye (30 April 2003), the CNDD-FDD ceasefire (November 2003), the African Union and UN missions, the constitution approved by referendum (28 February '
      '2005), until Nkurunziza\'s inauguration (26 August 2005).', '自依《阿鲁沙协议》与过渡宪法之2001年11月1日过渡政府起：布约亚执政十八个月，继以多米蒂安·恩达伊泽耶（2003年4月30日），'
      '保卫民主力量停火（2003年11月），非盟与联合国特派团，宪法经公投通过（2005年2月28日），至恩库伦齐扎就职（2005年8月26日）止。', short=('four years of the transition', '过渡之四年')),
    P(2005, 2015, 'Nkurunziza\'s presidency', '恩库伦齐扎之总统任期',
      'From Pierre Nkurunziza\'s inauguration under the constitution of 2005 (26 August 2005), a president with two vice-presidents and ethnic quotas: the FNL '
      'ceasefire (2006–2009), the election of 2010 boycotted by the opposition, until his bid for a third term and the unrest of April–May 2015.',
      '自皮埃尔·恩库伦齐扎依2005年宪法就职（2005年8月26日）起，总统与两名副总统并设族群配额：民族解放力量停火（2006—2009年），反对派抵制之2010年选举，至其谋求第三任期与2015年4—5月之动乱止。',
      short=('ten years of the first presidency under the constitution of 2005', '2005年宪法下首个总统任期之十年')),
    P(2015, 2020, 'The third-term crisis', '第三任期危机',
      'From the protests against Nkurunziza\'s third term (April 2015) and General Niyombare\'s failed coup (13–15 May 2015): the disputed election of July 2015, '
      'repression and some 400,000 refugees, Burundi\'s withdrawal from the ICC (2017), the constitution of 2018 approved by referendum, Gitega the political '
      'capital, until Nkurunziza\'s death (8 June 2020).', '自反对恩库伦齐扎第三任期之抗议（2015年4月）与尼约姆巴雷将军政变失败（2015年5月13—15日）起：2015年7月有争议之选举，镇压与约四十万难民，'
      '退出国际刑事法院（2017年），2018年宪法经公投通过，基特加为政治首都，至恩库伦齐扎卒（2020年6月8日）止。', short=('five years of the third term', '第三任期之五年')),
    P(2020, '', 'Ndayishimiye\'s presidency', '恩达伊施米耶之总统任期',
      'From Évariste Ndayishimiye\'s inauguration under the constitution of 2018 (18 June 2020), with a prime minister he appoints and dismisses: Bunyoni\'s fall '
      '(2022), the troops in eastern Congo against the M23, the CNDD-FDD\'s sweep of the elections of 2025, the African Union chairmanship (2026) and the approach '
      'to the election of 2027.', '自埃瓦里斯特·恩达伊施米耶依2018年宪法就职（2020年6月18日）起，总理由其任免：本约尼失势（2022年），出兵刚果东部对抗“M23”，保卫民主力量包揽2025年选举，'
      '任非洲联盟轮值主席（2026年），迈向2027年选举。', short=('six years of the present presidency', '现任总统任期之六年'))],
    source=SRC[BDR], reason='S333: re-cut by government type and regimes (A.3; D3 a, D5 a)')
PH[SSD] = d.rephase(SSD, [
    P(2011, 2013, 'Independence and the first government', '独立与首届政府',
      'From independence (9 July 2011): Kiir\'s SPLM government with Riek Machar as vice-president, the oil shutdown and the Heglig war with Sudan (2012), Kiir\'s '
      'dismissal of the whole cabinet (July 2013), until the fighting in Juba (15 December 2013).', '自独立（2011年7月9日）起：基尔之苏人解政府，里克·马沙尔任副总统，石油停产与对苏丹之黑格利格战争（2012年），'
      '基尔罢免全体内阁（2013年7月），至朱巴战斗（2013年12月15日）止。', short=('two years before the civil war', '内战前之两年')),
    P(2013, 2020, 'The civil war', '内战',
      'From the fighting in Juba (15 December 2013): the war of the SPLM and the SPLM-IO, the massacres at Bor, Bentiu and Malakal, about 400,000 killed and four '
      'million displaced, the agreement of August 2015 and the unity government\'s collapse (July 2016), the revitalised agreement (12 September 2018), until the '
      'revitalised transitional government (22 February 2020).', '自朱巴战斗（2013年12月15日）起：苏人解与苏人解（反对派）之战，博尔、本提乌与马拉卡勒之屠杀，约四十万人死亡、四百万人流离，'
      '2015年8月之协议与团结政府崩溃（2016年7月），重振协议（2018年9月12日），至重振之过渡政府（2020年2月22日）止。', short=('six years of civil war', '六年内战')),
    P(2020, 2025, 'The revitalised unity government', '重振之团结政府',
      'From the revitalised transitional government of national unity (22 February 2020), Machar first vice-president among five: the transitional period '
      'extended in 2022 and 2024, the war in Sudan from 2023 and its refugees, Kiir\'s rotations of officials, until Machar\'s arrest after the Nasir attack (26 '
      'March 2025).', '自重振之过渡民族团结政府（2020年2月22日）起，马沙尔为五名副总统中之第一副总统：过渡期于2022与2024年两度延长，2023年起之苏丹战争及其难民，基尔频繁轮换官员，'
      '至纳西尔袭击后马沙尔被捕（2025年3月26日）止。', short=('five years of the unity government', '团结政府之五年')),
    P(2025, '', 'Machar\'s trial and the end of the unity government', '马沙尔受审与团结政府终结',
      'From Machar\'s house arrest (26 March 2025): his indictment and suspension as first vice-president (September 2025), the trial at Juba, the fighting with the '
      'SPLA-IO and the White Army, Kiir\'s dissolution of the transitional government for a caretaker administration (September 2026), the elections postponed '
      'from December 2026 to February 2027.', '自马沙尔遭软禁（2025年3月26日）起：其被起诉并停任第一副总统（2025年9月），朱巴之审判，与苏人解（反对派）及“白军”之战斗，基尔解散过渡政府、'
      '改设看守政府（2026年9月），选举自2026年12月推迟至2027年2月。', short=('the present crisis', '当前之危机'))],
    source=SRC[SSD], reason='S333: re-cut by the regime\'s crises (the government type unchanged)')
PH[SHI] = d.rephase(SHI, [
    P(1650, 1690, 'The rise of royal authority', '王权之兴起',
      'From Bwoc, the first reth of the dated list (c. 1650): the growth of the reth\'s authority and of the Shilluk\'s sense of unity, the raids on the Dinka and the '
      'Nuba hills, Queen Abudok, and the victories of Tokot (Dhokoth), until Tugo\'s accession (c. 1690).', '自有年代王表之首位雷斯布沃克（约1650年）起：雷斯权威与希卢克人统一意识之增长，劫掠丁卡人与努巴山，'
      '女王阿布多克，以及托科特（多科思）之胜利，至图戈即位（约1690年）止。'),
    P(1690, 1780, 'Fashoda and the northward expansion', '法绍达与向北扩张',
      'From Tugo (c. 1690), who founded Fashoda as the permanent royal seat and set the investiture rituals: the drought of 1684 and the canoe raids down the White '
      'Nile, the rebellion of Ngu Abab (c. 1740–1745), the kingdom\'s control of the ferries between Sennar and Kordofan and its push to the confluence of the '
      'Niles as Sennar declined, until the accession of Yor Nyakwac (c. 1780).', '自图戈（约1690年）起，其建法绍达为永久王都并定立即位仪式：1684年旱灾与沿白尼罗河下行之独木舟劫掠，'
      '恩古·阿巴卜之叛（约1740—1745年），王国控制桑纳尔与科尔多凡间之渡口，并于桑纳尔衰落时推进至两尼罗河交汇处，至约尔·尼亚克瓦奇即位（约1780年）止。'),
    P(1780, 1861, 'Yor Nyakwac and the Turkiyya', '约尔·尼亚克瓦奇与土埃统治',
      'From Yor Nyakwac (c. 1780), the longest reign of the list: the Dinka and Nuer crossing of the Sobat, the fall of Sennar to Muhammad Ali (1821), the first '
      'confirmed slave raid on the Shilluk (1826) and the river expeditions from 1839, the traders\' stations on the White Nile, until Kwadker\'s death in the war '
      'of 1861 (D1 a).', '自约尔·尼亚克瓦奇（约1780年）起，王表中在位最久者：丁卡人与努尔人渡索巴特河，桑纳尔为穆罕默德·阿里所灭（1821年），首次确证之对希卢克奴隶劫掠（1826年）与1839年起之溯河远征，'
      '白尼罗河上之商站，至克瓦德克尔死于1861年之战止（D1 a）。')],
    source=SRC[SHI], reason='S333: re-cut from the first dated reth (D1 a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added and deleted (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role=None, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role='head_of_state', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(rid, reason):
    global N_DEL
    d.delete_ruler(rid, reason=reason, source=SHSRC)
    N_DEL += 1
PRES, PM, MW, VP = 'title.president', 'title.prime_minister', 'title.mwami', 'title.vice_president'
HG, EF, RC = 'head_of_government', 'effective_ruler', 'rival_claimant'

# --- the Republic of Rwanda: enwiki against WorldStatesmen; by government type (A.3; D2 a, D3 a, D4 a)
chk(RWA, 'R021726', 1962, 1973, CT, 'MDR-Parmehutu; president elected by the legislative assembly on 26 October 1961 under the trusteeship, the row from independence (1 July 1962) to '
    'the coup of 5 July 1973; executive president; as president of MDR-Parmehutu he led the only legal party from 1965, so no separate party-leader row (A.3; D2 a)',
    '民主共和运动—帕梅胡图党；1961年10月26日于托管下由立法议会选为总统，本行自独立（1962年7月1日）至1973年7月5日政变；行政总统；作为帕梅胡图党主席，自1965年起领导唯一合法政党，故不另列党领导人（A.3；D2 a）',
    PRES)
chk(RWA, 'R021727', 1973, 1994, CT, 'Military, MRND from 1975; head of state from the coup of 5 July 1973 (president of the Committee for Peace and National Unity to 1 August 1973, '
    'WorldStatesmen), president to his death when his plane was shot down (6 April 1994); as president of the MRND he led the only party 1975–1991, so no separate '
    'party-leader row (A.3); from June 1991 an elected president with a prime minister he appointed and dismissed (D3 a)', '军人，1975年起全国发展革命运动；自1973年7月5日政变起任国家元首'
    '（至1973年8月1日为和平与民族团结委员会主席，WorldStatesmen），任总统至其座机被击落身亡（1994年4月6日）；作为全国发展革命运动主席，1975—1991年领导唯一政党，故不另列党领导人（A.3）；'
    '1991年6月起为任免总理之民选总统（D3 a）', PRES)
chk(RWA, 'R021728', 1994, 1994, CT, 'MRND; speaker of the National Development Council, interim president from 8/9 April to 19 July 1994 (WorldStatesmen to 18 July), head of the '
    'interim government that conducted the genocide; fled to Zaire (gov.provisional, A.3)', '全国发展革命运动；全国发展委员会议长，1994年4月8/9日至7月19日任临时总统（WorldStatesmen作7月18日），'
    '主导种族灭绝之临时政府之元首；逃往扎伊尔（gov.provisional，A.3）', 'title.interim_president')
add(RWA, 'Jean Kambanda', '让·坎班达', 1994, 1994, CT, 'MDR (Hutu Power wing); prime minister of the interim government, 9 April – 19 July 1994, entered as head of the provisional '
    'government with the interim president (A.3; as the provisional governments of Uganda, Ethiopia and Madagascar); convicted of genocide by the ICTR (1998)',
    '民主共和运动（“胡图权力”派）；临时政府总理，1994年4月9日—7月19日，与临时总统并作为临时政府首脑录入（A.3；如乌干达、埃塞俄比亚与马达加斯加之临时政府）；1998年被卢旺达问题国际刑事法庭判犯灭绝种族罪',
    PM, role=HG)
chk(RWA, 'R021729', 1994, 2000, CT, 'RPF; president of the government of national unity, 19 July 1994 – 23 March 2000 (resigned), under the Fundamental Law (gov.provisional, A.3); '
    'power lay with Vice-President Kagame (D4 a)', '卢旺达爱国阵线；民族团结政府总统，1994年7月19日—2000年3月23日（辞职），依《基本法》（gov.provisional，A.3）；实权在副总统卡加梅（D4 a）',
    PRES)
add(RWA, 'Paul Kagame', '保罗·卡加梅', 1994, 2000, PB, 'RPF; vice-president and minister of defence, commander of the Rwandan Patriotic Army, 19 July 1994 – 24 March 2000: '
    '"considered to be Rwanda\'s de facto leader since 1994, from 1994 till 2000 while Vice President and Minister of Defence" (enwiki); entered as effective ruler beside '
    'President Bizimungu (A.3 any type; D4 a)', '卢旺达爱国阵线；副总统兼国防部长、卢旺达爱国军司令，1994年7月19日—2000年3月24日：“自1994年起被视为卢旺达之实际领导人，1994至2000年任副总统兼国防部长”'
    '（英文维基）；作为实际领导人与比齐蒙古总统并录（A.3任何政体；D4 a）', VP, role=EF)
add(RWA, 'Faustin Twagiramungu', '福斯坦·特瓦吉拉蒙古', 1994, 1995, CT, 'MDR; prime minister of the government of national unity named in the Arusha Accords, 19 July 1994 – 31 August '
    '1995 (resigned), head of the provisional government with the president (A.3)', '民主共和运动；《阿鲁沙协定》指定之民族团结政府总理，1994年7月19日—1995年8月31日（辞职），与总统并为临时政府首脑（A.3）',
    PM, role=HG)
add(RWA, 'Pierre-Célestin Rwigema', '皮埃尔—塞莱斯坦·鲁维杰马', 1995, 2000, CT, 'MDR; prime minister, 31 August 1995 – 8 March 2000, head of the provisional government with the '
    'president (A.3)', '民主共和运动；总理，1995年8月31日—2000年3月8日，与总统并为临时政府首脑（A.3）', PM, role=HG)
add(RWA, 'Bernard Makuza', '贝尔纳·马库扎', 2000, 2003, CT, 'MDR, without party from 2003; prime minister from 8 March 2000 (to 7 October 2011), the row to the constitution of 4 '
    'June 2003, after which the prime minister is not entered (president-parliamentary, A.3; D3 a)', '民主共和运动，2003年起无党派；2000年3月8日起任总理（至2011年10月7日），本行至2003年6月4日宪法，'
    '此后总理不录（总统—议会制，A.3；D3 a）', PM, role=HG)
chk(RWA, 'R021730', 2000, '', CT, 'RPF; interim president from 24 March 2000 (WorldStatesmen 23 March), sworn in on 22 April 2000, elected in 2003, 2010, 2017 and 2024 (99.18%); '
    'appoints and dismisses the prime minister (Nsengiyumva from 25 July 2025), who is not entered (A.3; D3 a)', '卢旺达爱国阵线；2000年3月24日起任临时总统（WorldStatesmen作3月23日），'
    '2000年4月22日宣誓，2003、2010、2017与2024年（99.18%）当选；任免总理（2025年7月25日起为恩森吉尤姆瓦），总理不录（A.3；D3 a）', PRES, ep=YR)

# --- the Kingdom of Burundi: enwiki against WorldStatesmen (A.3 constitutional monarchy: monarch + head of government)
chk(BK, 'R021624', 1962, 1966, CT, 'Mwami from 30 November 1915 (regency to 1929), the row from independence (1 July 1962) to his deposition by his son (8 July 1966); in Switzerland '
    'from November 1965', '1915年11月30日起为姆瓦米（至1929年摄政），本行自独立（1962年7月1日）至被其子废黜（1966年7月8日）；1965年11月起居瑞士', MW, role='monarch',
    alt_name_en='Charles Mwambutsa Bangiricenge', alt_name_zh='查尔斯·姆瓦姆布察·班吉里琴格')
chk(BK, 'R021629', 1966, 1966, CT, 'Prince Charles Ndizeye; head of state from his seizure of power (8 July 1966), mwami as Ntare V from 1 September 1966, deposed by Micombero on 28 '
    'November 1966; killed in Burundi in April 1972', '查尔斯·恩迪泽耶王子；自夺权（1966年7月8日）起为国家元首，1966年9月1日起为姆瓦米恩塔雷五世，1966年11月28日为米孔贝罗所废；1972年4月于布隆迪遇害',
    MW, role='monarch', alt_name_en='Charles Ndizeye', alt_name_zh='查尔斯·恩迪泽耶')
for rid, s, e, nen, nzh in [
        ('R021623', 1962, 1963, 'UPRONA; prime minister from 20 October 1961 (after Rwagasore\'s murder), the row from independence to 10 June 1963',
         '乌普罗纳党；1961年10月20日（鲁瓦加索尔遇害后）起任总理，本行自独立至1963年6月10日'),
        ('R021625', 1963, 1964, 'UPRONA, Hutu; prime minister 18 June 1963 – 6 April 1964; again 7–15 January 1965 (eight days, not entered separately: under a month), assassinated',
         '乌普罗纳党，胡图族；总理，1963年6月18日—1964年4月6日；1965年1月7—15日再任（八日，不足一月，不另列），遇刺'),
        ('R021626', 1964, 1965, 'UPRONA; prime minister 6 April 1964 – 7 January 1965', '乌普罗纳党；总理，1964年4月6日—1965年1月7日'),
        ('R021627', 1965, 1965, 'UPRONA, Hutu; prime minister 26 January – 30 September 1965 (after Pié Masumbuko\'s eleven days as acting prime minister, not entered)',
         '乌普罗纳党，胡图族；总理，1965年1月26日—9月30日（此前皮耶·马松布科代理总理十一日，不录）'),
        ('R021628', 1965, 1966, 'UPRONA, Ganwa; prime minister appointed by the mwami, 13 October 1965 – 8 July 1966, wounded in the coup attempt of October 1965, dismissed by Ndizeye',
         '乌普罗纳党，甘瓦人；由姆瓦米任命之总理，1965年10月13日—1966年7月8日，于1965年10月政变未遂中负伤，为恩迪泽耶所罢免'),
        ('R021630', 1966, 1966, 'UPRONA, army captain; prime minister 11 July – 28 November 1966, when he deposed Ntare V and became president of the republic (P01213)',
         '乌普罗纳党，陆军上尉；总理，1966年7月11日—11月28日，是日废黜恩塔雷五世并任共和国总统（P01213）')]:
    chk(BK, rid, s, e, CT, nen, nzh, 'title.prime_minister_shouxiang', role=HG)

# --- the Republic of Burundi: enwiki against WorldStatesmen; by government type (A.3; D3 a, D5 a)
for rid, s, e, cert, nen, nzh, extra in [
        ('R021912', 1966, 1976, CT, 'UPRONA, army officer; president from the republic (28 November 1966), head of the National Revolutionary Council, to Bagaza\'s coup (1 November 1976); '
         'junta chief and head of state (A.3 military; D5 a); his prime minister Nyamoya (15 July 1972 – 5 June 1973) is not entered', '乌普罗纳党，军官；自共和（1966年11月28日）起任总统、'
         '全国革命委员会首脑，至巴加扎政变（1976年11月1日）；军政府首脑兼国家元首（A.3军政；D5 a）；其总理尼亚莫亚（1972年7月15日—1973年6月5日）不录', {}),
        ('R021913', 1976, 1987, CT, 'Military, UPRONA from 1979; chairman of the Supreme Revolutionary Council from the coup of 1 November 1976, president from 10 November 1976 (WorldStatesmen '
         '2 November), to Buyoya\'s coup (3 September 1987); as president of UPRONA he led the only party 1981–1987, so no separate party-leader row (A.3; D5 a); Prime Minister '
         'Nzambimana (1976–1978) not entered', '军人，1979年起乌普罗纳党；自1976年11月1日政变起任最高革命委员会主席，1976年11月10日（WorldStatesmen作11月2日）起任总统，至布约亚政变（1987年9月3日）；'
         '作为乌普罗纳党主席，1981—1987年领导唯一政党，故不另列党领导人（A.3；D5 a）；总理恩赞比马纳（1976—1978年）不录', {}),
        ('R021914', 1987, 1993, CT, 'Military, UPRONA; chairman of the Military Committee for National Salvation from the coup of 3 September 1987, president (proclaimed 9 September, sworn 2 '
         'October 1987) to 10 July 1993; Prime Minister Sibomana (19 October 1988 – 10 July 1993) not entered (A.3 military; under the constitution of 1992 president-parliamentary, D3 a)',
         '军人，乌普罗纳党；自1987年9月3日政变起任救国军事委员会主席，总统（9月9日宣布，1987年10月2日宣誓）至1993年7月10日；总理西博马纳（1988年10月19日—1993年7月10日）不录（A.3军政；1992年宪法下为总统—议会制，D3 a）', {}),
        ('R021915', 1993, 1993, CT, 'FRODEBU, Hutu; elected president 1 June 1993, in office 10 July – 21 October 1993, killed in the officers\' coup attempt; Prime Minister Kinigi not entered '
         '(D3 a)', '布隆迪民主阵线，胡图族；1993年6月1日当选总统，1993年7月10日—10月21日在任，于军官政变未遂中遇害；总理基尼吉不录（D3 a）', {}),
        ('R021916', 1993, 1994, CT, 'UPRONA, Tutsi; prime minister from 10 July 1993, acting head of state with her government after the coup, 27 October 1993 – 5 February 1994 (François '
         'Ngeze\'s six days as head of the coup\'s committee not entered)', '乌普罗纳党，图西族；1993年7月10日起任总理，政变后与其政府代行国家元首职权，1993年10月27日—1994年2月5日（弗朗索瓦·恩盖泽任政变委员会首脑六日，不录）',
         {'acting': T}),
        ('R021917', 1994, 1994, CT, 'FRODEBU, Hutu; president elected by the National Assembly, 5 February – 6 April 1994, killed with Habyarimana when their plane was shot down at Kigali',
         '布隆迪民主阵线，胡图族；国民议会选出之总统，1994年2月5日—4月6日，与哈比亚利马纳同机于基加利被击落身亡', {}),
        ('R021918', 1994, 1996, CT, 'FRODEBU, Hutu; interim president from 6 April 1994, president under the Convention of Government from 1 October 1994 to Buyoya\'s coup (25 July 1996); '
         'Prime Ministers Kanyenkiko and Nduwayo not entered (D3 a)', '布隆迪民主阵线，胡图族；1994年4月6日起任临时总统，1994年10月1日起依《政府公约》任总统，至布约亚政变（1996年7月25日）；'
         '总理坎彦基科与恩杜瓦约不录（D3 a）', {}),
        ('R021919', 1996, 2003, CT, 'UPRONA, military; provisional president from the coup of 25 July 1996 (to 11 June 1998, WorldStatesmen), president under the transitional constitutional '
         'act of 1998 and of the transitional government of 2001 to 30 April 2003 (gov.military to 1998, then gov.provisional, A.3); Prime Minister Ndimira (1996–1998) not entered',
         '乌普罗纳党，军人；自1996年7月25日政变起任临时总统（至1998年6月11日，WorldStatesmen），依1998年过渡宪法法令及2001年过渡政府任总统至2003年4月30日（至1998年为gov.military，此后gov.provisional，A.3）；'
         '总理恩迪米拉（1996—1998年）不录', {}),
        ('R021920', 2003, 2005, CT, 'FRODEBU, Hutu; vice-president of the transitional government from 2001, president 30 April 2003 – 26 August 2005 under the Arusha rotation',
         '布隆迪民主阵线，胡图族；2001年起任过渡政府副总统，依阿鲁沙轮替于2003年4月30日—2005年8月26日任总统', {}),
        ('R021921', 2005, 2020, CT, 'CNDD-FDD; president elected by parliament on 19 August 2005, in office 26 August 2005 – 8 June 2020 (died); re-elected 2010 and 2015 (the third term); head '
         'of state and government under the constitution of 2005', '保卫民主全国委员会—保卫民主力量；2005年8月19日由议会选出，2005年8月26日—2020年6月8日在任（卒）；2010与2015年（第三任期）连任；'
         '依2005年宪法兼国家元首与政府首脑', {}),
        ('R021922', 2020, '', CT, 'CNDD-FDD, general; president from 18 June 2020 under the constitution of 2018, which restored a prime minister he appoints and dismisses (Bunyoni 2020–2022, '
         'Ndirakobuca 2022–2025, Ntahontuye from 5 August 2025; not entered, A.3); the party\'s candidate for the election of 2027 (26 April 2026); chairman of the African Union for 2026',
         '保卫民主全国委员会—保卫民主力量，将军；2020年6月18日起依2018年宪法任总统，该宪法恢复由其任免之总理（本约尼2020—2022年、恩迪拉科布卡2022—2025年、2025年8月5日起恩塔洪图耶；不录，A.3）；'
         '2027年选举之该党候选人（2026年4月26日）；2026年非洲联盟主席', {'ep': YR})]:
    chk(BDR, rid, s, e, cert, nen, nzh, PRES, **extra)

# --- the Republic of South Sudan: enwiki against WorldStatesmen (A.3 presidential: president only)
chk(SSD, 'R023469', 2011, '', CT, 'SPLM; president of the Government of Southern Sudan from 11 August 2005 (acting from 1 August), the row from independence (9 July 2011); head of '
    'state and government under the transitional constitution; his vice-presidents (Machar 2011–2013, 2016 and 2020–2025, suspended in September 2025) are not entered (A.3); '
    'dissolved the unity government for a caretaker administration in September 2026', '苏丹人民解放运动；2005年8月11日（8月1日起代理）起任南苏丹政府主席，本行自独立（2011年7月9日）起；'
    '依过渡宪法兼国家元首与政府首脑；其副总统（马沙尔2011—2013、2016与2020—2025年，2025年9月停职）不录（A.3）；2026年9月解散团结政府改设看守政府', PRES, ep=YR,
    alt_name_en='Salva Kiir Mayardit', alt_name_zh='萨尔瓦·基尔·马亚尔迪特')

# --- the Shilluk Kingdom: WorldStatesmen ("Shilluk (Chollo)") against enwiki (D1 a); monarch and a rival claimant (A.3 monarchy)
for rid, why in [('R014705', 'Nyikang, the founder in tradition (traditional start c. 1490, in the span note)'), ('R014706', 'a son of Nyikang known from tradition only'),
                 ('R014707', 'a son of Nyikang known from tradition only'), ('R014708', 'a reth known from tradition only'),
                 ('R014709', 'Odak Ocollo, dated c. 1600–1635 by enwiki from tradition, before the first dated reth (D1 a; under b he is kept)'),
                 ('R014710', 'Duwat, c. 1635–1650 in WorldStatesmen, before the first dated reth (D1 a; under b he is kept)')]:
    dele(rid, f'S333 D1 a: the span starts c. 1650 with Bwoc, the first reth of the dated list; {why}')
ALTZH = {"Bwoc wad Duwat": "布沃克·瓦德·杜瓦特", "Abudok nya Bwoc": "阿布多克·尼亚·布沃克", "Tokot wad Bwoc": "托科特·瓦德·布沃克", "Tugo wad Tokot": "图戈·瓦德·托科特", "Okon wad Tugo": "奥孔·瓦德·图戈", "Nyadwai wad Tugo": "尼亚德瓦伊·瓦德·图戈", "Muko wad Nyadwai": "穆科·瓦德·尼亚德瓦伊", "Wak wad Nyadwai": "瓦克·瓦德·尼亚德瓦伊", "Tyelgut wad Nyadwai": "蒂耶尔古特·瓦德·尼亚德瓦伊", "Kudit wad Okon": "库迪特·瓦德·奥孔", "Yor Nyakwac wad Kudit": "约尔·尼亚克瓦奇·瓦德·库迪特", "Aney wad Nyakwac": "阿内伊·瓦德·尼亚克瓦奇", "Akwot wad Nyakwac": "阿克沃特·瓦德·尼亚克瓦奇", "Awin wad Nyakwac": "阿温·瓦德·尼亚克瓦奇", "Akoc wad Akwot": "阿科奇·瓦德·阿克沃特", "Nyidok wad Nyakwac": "尼多克·瓦德·尼亚克瓦奇", "Kwadker wad Akwot": "克瓦德克尔·瓦德·阿克沃特"}
for rid, s, e, sp, ep, cert, alt, nen, nzh, extra in [
        ('R014711', 1650, 1660, CA, CA, PB, 'Bwoc wad Duwat', 'c. 1650 – c. 1660 (WorldStatesmen; the legacy list 1642–1652); the first reth of the dated list (span start, D1 a)',
         '约1650—约1660年（WorldStatesmen；旧王表作1642—1652年）；有年代王表之首位雷斯（时段起点，D1 a）', {}),
        ('R014712', 1661, 1667, CA, CA, PB, 'Abudok nya Bwoc', 'c. 1661 – c. 1667 (WorldStatesmen; legacy 1652–1662); a queen, daughter of Bwoc, the only woman of the list',
         '约1661—约1667年（WorldStatesmen；旧王表作1652—1662年）；女王，布沃克之女，王表中唯一女性', {}),
        ('R014713', 1667, 1690, CA, CA, PB, 'Tokot wad Bwoc', 'c. 1667 – c. 1690 (WorldStatesmen; enwiki "Dhokoth (c. 1670–1690)", whose victories consolidated royal power; legacy 1662–1682)',
         '约1667—约1690年（WorldStatesmen；英文维基“多科思（约1670—1690年）”，其胜利巩固王权；旧王表作1662—1682年）', {}),
        ('R014714', 1690, 1710, CA, CA, PB, 'Tugo wad Tokot', 'c. 1690 – c. 1710 (WorldStatesmen and enwiki; legacy 1682–1702); founded Fashoda as the permanent royal seat',
         '约1690—约1710年（WorldStatesmen与英文维基；旧王表作1682—1702年）；建法绍达为永久王都', {}),
        ('R014715', 1710, 1715, CA, CA, PB, 'Okon wad Tugo', 'c. 1710 – c. 1715 (WorldStatesmen; legacy 1702–1707)', '约1710—约1715年（WorldStatesmen；旧王表作1702—1707年）', {}),
        ('R014716', 1715, 1745, CA, CA, PB, 'Nyadwai wad Tugo', 'c. 1715 – c. 1745 (WorldStatesmen, as Nyadwai wad Tugo; legacy Dikwör Tugo 1707–1737: the same son of Tugo, father of Muko, '
         'Wak and Tyelgut)', '约1715—约1745年（WorldStatesmen作尼亚德瓦伊·瓦德·图戈；旧王表作迪克沃尔·图戈，1707—1737年：同为图戈之子、穆科、瓦克与蒂耶尔古特之父）', {}),
        ('R014717', 1745, 1750, CA, CA, PB, 'Muko wad Nyadwai', 'c. 1745 – c. 1750 (WorldStatesmen; legacy 1737–1742)', '约1745—约1750年（WorldStatesmen；旧王表作1737—1742年）', {}),
        ('R014718', 1750, 1760, CA, CA, PB, 'Wak wad Nyadwai', 'c. 1750 – c. 1760 (WorldStatesmen; legacy 1742–1752)', '约1750—约1760年（WorldStatesmen；旧王表作1742—1752年）', {}),
        ('R014719', 1760, 1770, CA, CA, PB, 'Tyelgut wad Nyadwai', 'c. 1760 – c. 1770 (WorldStatesmen; legacy 1752–1762)', '约1760—约1770年（WorldStatesmen；旧王表作1752—1762年）', {}),
        ('R014720', 1770, 1780, CA, CA, PB, 'Kudit wad Okon', 'c. 1770 – c. 1780 (WorldStatesmen; legacy 1762–1772)', '约1770—约1780年（WorldStatesmen；旧王表作1762—1772年）', {}),
        ('R014721', 1780, 1820, CA, CA, PB, 'Yor Nyakwac wad Kudit', 'c. 1780 – c. 1820 (WorldStatesmen and enwiki, Reth Nyokwejø; legacy 1772–1812); the Dinka and Nuer crossed the Sobat in his reign',
         '约1780—约1820年（WorldStatesmen与英文维基，雷斯尼奥克韦焦；旧王表作1772—1812年）；其在位时丁卡人与努尔人渡索巴特河', {}),
        ('R014722', 1820, 1825, CA, CA, PB, 'Aney wad Nyakwac', 'c. 1820 – c. 1825 (WorldStatesmen; legacy 1812–1817)', '约1820—约1825年（WorldStatesmen；旧王表作1812—1817年）', {}),
        ('R014723', 1825, 1835, CA, CA, PB, 'Akwot wad Nyakwac', 'c. 1825 – c. 1835 (WorldStatesmen; legacy 1817–1827); the first confirmed slave raid on the Shilluk (1826)',
         '约1825—约1835年（WorldStatesmen；旧王表作1817—1827年）；首次确证之对希卢克奴隶劫掠（1826年）', {}),
        ('R014724', 1835, 1840, CA, CA, PB, 'Awin wad Nyakwac', 'c. 1835 – c. 1840 (WorldStatesmen; legacy 1827–1831)', '约1835—约1840年（WorldStatesmen；旧王表作1827—1831年）', {}),
        ('R014725', 1840, 1845, CA, CA, PB, 'Akoc wad Akwot', 'c. 1840 – c. 1845 (WorldStatesmen; legacy 1831–1836)', '约1840—约1845年（WorldStatesmen；旧王表作1831—1836年）', {}),
        ('R014726', 1845, 1859, CA, XA, PB, 'Nyidok wad Nyakwac', 'c. 1845 – February 1859, died (WorldStatesmen; legacy 1836–1859)', '约1845—1859年2月，卒（WorldStatesmen；旧王表作1836—1859年）', {}),
        ('R014727', 1859, 1861, XA, XA, PB, 'Kwadker wad Akwot', '1859–1861, killed (WorldStatesmen); the last reth of the independent kingdom (span end); Ajang wad Nyidok (1861–1875) and the '
         'later reths reigned under the Turco-Egyptian government', '1859—1861年，遇害（WorldStatesmen）；独立王国之末代雷斯（时段终点）；阿姜·瓦德·尼多克（1861—1875年）及其后诸雷斯于土埃政府下在位', {})]:
    chk(SHI, rid, s, e, cert, nen, nzh, 'title.reth', sp=sp, ep=ep, role='monarch', alt_name_en=alt, alt_name_zh=ALTZH[alt], **extra)
add(SHI, 'Akac', '阿卡奇', 1660, 1661, PB, 'c. 1660 – c. 1661 (WorldStatesmen); between Bwoc and his daughter Abudok; not in the legacy list', '约1660—约1661年（WorldStatesmen）；介于布沃克与其女阿布多克之间；旧王表无',
    'title.reth', sp=CA, ep=CA, role='monarch')
add(SHI, 'Ngu Abab', '恩古·阿巴卜', 1740, 1745, PB, 'c. 1740 – c. 1745, "in rebellion" against Nyadwai (WorldStatesmen); a rival claimant (A.3)', '约1740—约1745年，反叛尼亚德瓦伊（WorldStatesmen）；对立君主（A.3）',
    'title.reth', sp=CA, ep=CA, role=RC)
add(SHI, 'Acin wad Akwot', '阿钦·瓦德·阿克沃特', 1859, 1859, PB, 'Reth in 1859 between Nyidok and Kwadker (WorldStatesmen); the length of the reign is not given (the A.3 one-month rule cannot be '
    'tested)', '1859年介于尼多克与克瓦德克尔之间之雷斯（WorldStatesmen）；在位长短未详（A.3一月之限无从核验）', 'title.reth', role='monarch')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {RWA: (1962, '', XA, ''), BK: (1962, 1966, XA, XA), BDR: (1966, '', XA, ''), SSD: (2011, '', XA, ''), SHI: (1650, 1861, CA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
# Rwanda
AS(RWA, 'language', 'lang.kinyarwanda', 'official', 'Kinyarwanda, the national language and official throughout', '卢旺达语，国语，始终为官方语言', CT)
AS(RWA, 'language', 'lang.kinyarwanda', 'predominant', 'Kinyarwanda, the first language of almost the whole population', '卢旺达语，几乎全体人口之第一语言', CT)
AS(RWA, 'language', 'lang.french', 'official', 'French, official throughout (in decline after 1994)', '法语，始终为官方语言（1994年后式微）', CT)
A(RWA, 'language', 'lang.english', 'official', 1996, '', 'English, official from the revision of the Fundamental Law of 18 January 1996 (WorldStatesmen)', '英语，自1996年1月18日修订《基本法》起为官方语言（WorldStatesmen）', cert=CT)
A(RWA, 'language', 'lang.swahili', 'official', 2017, '', 'Swahili, official from 2017', '斯瓦希里语，2017年起为官方语言', cert=PB)
AS(RWA, 'ethnic_group', 'eth.hutu', 'predominant', 'Hutu, about 85% (estimates; the ethnic census categories were abolished after 1994)', '胡图人，约85%（估计；1994年后废除族群普查类别）', PB)
AS(RWA, 'ethnic_group', 'eth.tutsi', 'minor', 'Tutsi, about 14% before the genocide (and again after the refugees\' return)', '图西人，种族灭绝前约14%（难民回归后复近此数）', PB)
A(RWA, 'ethnic_group', 'eth.hutu', 'ruling', 1962, 1994, 'The Hutu republics of Kayibanda and Habyarimana, with ethnic identity cards and quotas excluding Tutsi from power in practice (§7.2)',
  '卡伊班达与哈比亚利马纳之胡图共和国，以族群身份证与配额于实际上将图西人排除于权力之外（§7.2）', cert=PB, sp=XA, ep=XA)
AS(RWA, 'religion', 'rel.christianity', 'predominant', 'Christians, over 90% (Catholic, Protestant and Adventist)', '基督徒，逾90%（天主教、新教与复临派）', PB)
AS(RWA, 'religion', 'rel.catholicism', 'major', 'Catholics, the largest church (about 40–60% over the period, falling after 1994)', '天主教徒，最大教会（其间约40%—60%，1994年后下降）', PB)
AS(RWA, 'capital', 'place.kigali', 'seat', 'Kigali', '基加利', CT)
for s_, e_, g_, sp, ep, cert, nen, nzh in [
        (1962, 1965, 'gov.rep.presidential', XA, '', CT, 'An executive president, head of state and government (constitution of 1962), Parmehutu dominant', '行政总统兼国家元首与政府首脑（1962年宪法），帕梅胡图党居主导'),
        (1965, 1973, 'gov.party', '', '', PB, 'MDR-Parmehutu the only legal party from the election of 10 March 1965 (D2 a)', '自1965年3月10日选举起民主共和运动—帕梅胡图党为唯一合法政党（D2 a）'),
        (1973, 1975, 'gov.military', '', '', CT, 'The Committee for Peace and National Unity of army officers, the assembly dissolved', '军官之和平与民族团结委员会，议会解散'),
        (1975, 1991, 'gov.party', '', '', CT, 'The MRND the only party (codified by the constitution of 1978)', '全国发展革命运动为唯一政党（1978年宪法予以确认）'),
        (1991, 1994, 'gov.rep.semi_presidential', '', '', PB, 'President-parliamentary: the president appoints and dismisses the prime minister, whose government also answers to the National Assembly '
         '(the constitution of 10 June 1991, arts. 44, 50, 82–83; A.3 president only; S309 D1; D3 a)', '总统—议会制：总统任免总理，政府亦对国民议会负责（1991年6月10日宪法第44、50、82—83条；A.3仅录总统；S309 D1；D3 a）'),
        (1994, 2003, 'gov.provisional', '', '', CT, 'The interim government of April–July 1994 and the RPF\'s government of national unity under the Fundamental Law (the constitution of 1991, the '
         'Arusha Accords and the RPF\'s declaration), party activity banned to 2003', '1994年4—7月之临时政府与依《基本法》（1991年宪法、《阿鲁沙协定》与爱国阵线宣言）之爱国阵线民族团结政府，至2003年禁止政党活动'),
        (2003, '', 'gov.rep.semi_presidential', '', '', PB, 'President-parliamentary under the constitution of 2003: an elected president who appoints and dismisses the prime minister, the government '
         'answering also to parliament (enwiki "Politics of Rwanda": semi-presidential; "Constitution of Rwanda": presidential); the RPF dominant (A.3 president only; D3 a)',
         '2003年宪法下之总统—议会制：民选总统任免总理，政府亦对议会负责（英文维基“Politics of Rwanda”作半总统制；“Constitution of Rwanda”作总统制）；爱国阵线居主导（A.3仅录总统；D3 a）')]:
    A(RWA, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert, sp=sp, ep=ep)
# Burundi (kingdom and republic)
for pid_ in (BK, BDR):
    AS(pid_, 'language', 'lang.kirundi', 'official', 'Kirundi, official and national', '基隆迪语，官方语言与国语', CT)
    AS(pid_, 'language', 'lang.kirundi', 'predominant', 'Kirundi, the first language of almost the whole population', '基隆迪语，几乎全体人口之第一语言', CT)
    AS(pid_, 'language', 'lang.french', 'official', 'French, official', '法语，官方语言', CT)
    AS(pid_, 'ethnic_group', 'eth.hutu', 'predominant', 'Hutu, about 85%', '胡图人，约85%', PB)
    AS(pid_, 'ethnic_group', 'eth.tutsi', 'minor', 'Tutsi, about 14%', '图西人，约14%', PB)
    AS(pid_, 'religion', 'rel.catholicism', 'majority', 'Catholics, about 60%', '天主教徒，约60%', PB)
    AS(pid_, 'religion', 'rel.protestantism', 'major', 'Protestants and other churches, about a quarter, growing', '新教及其他教会，约四分之一，渐增', PB)
A(BDR, 'language', 'lang.english', 'official', 2014, '', 'English, official from 2014', '英语，2014年起为官方语言', cert=PB)
A(BDR, 'ethnic_group', 'eth.tutsi', 'ruling', 1966, 1993, 'The Tutsi (mostly Hima of Bururi) held the army, the presidency and UPRONA in practice under Micombero, Bagaza and Buyoya (§7.2), to the election of 1993',
  '米孔贝罗、巴加扎与布约亚治下，图西人（多为布鲁里之希马人）实际掌握军队、总统职位与乌普罗纳党（§7.2），至1993年选举', cert=PB, sp=XA, ep=XA)
A(BK, 'capital', 'place.bujumbura', 'seat', 1962, 1966, 'Bujumbura (Usumbura to 1962), the seat of government', '布琼布拉（1962年前称乌松布拉），政府驻地', cert=CT, sp=XA, ep=XA)
A(BK, 'capital', 'place.gitega', 'secondary', 1962, 1966, 'Gitega (Kitega), the royal capital (WorldStatesmen "Kitega c.1680–1966")', '基特加，王都（WorldStatesmen“基特加约1680—1966年”）', cert=PB, sp=XA, ep=XA, primary=F)
A(BDR, 'capital', 'place.bujumbura', 'seat', 1966, 2019, 'Bujumbura, the capital to the move of the political capital (WorldStatesmen to 16 January 2019); the economic capital after', '布琼布拉，至政治首都迁移前为首都（WorldStatesmen至2019年1月16日）；此后为经济首都', cert=CT, sp=XA)
A(BDR, 'capital', 'place.gitega', 'seat', 2019, '', 'Gitega, the political capital by the law of December 2018 (in force January 2019)', '基特加，依2018年12月法律为政治首都（2019年1月生效）', cert=PB)
A(BK, 'government_type', 'gov.mon.constitutional', '', 1962, 1966, 'The mwami with UPRONA prime ministers under the constitution of 1962; Ntare V suspended it on 8 July 1966 but ruled with a prime minister and cabinet to November',
  '依1962年宪法，姆瓦米与乌普罗纳党总理共治；恩塔雷五世于1966年7月8日中止宪法，但至11月仍与总理及内阁共治', cert=PB, sp=XA, ep=XA)
for s_, e_, g_, sp, cert, nen, nzh in [
        (1966, 1981, 'gov.military', XA, PB, 'The army ruling through Micombero\'s National Revolutionary Council (1966) and Bagaza\'s Supreme Revolutionary Council (1976–1979), UPRONA its instrument (D5 a)',
         '军队经米孔贝罗之全国革命委员会（1966年）与巴加扎之最高革命委员会（1976—1979年）统治，乌普罗纳党为其工具（D5 a）'),
        (1981, 1987, 'gov.party', '', PB, 'UPRONA the only party under the constitution of 1981 (D5 a)', '依1981年宪法乌普罗纳党为唯一政党（D5 a）'),
        (1987, 1992, 'gov.military', '', CT, 'The Military Committee for National Salvation (1987)', '救国军事委员会（1987年）'),
        (1992, 1996, 'gov.rep.semi_presidential', '', PB, 'President-parliamentary under the constitution of 13 March 1992: an elected president who appoints and dismisses the prime minister (A.3 '
         'president only; D3 a); in force to its suspension in 1996', '1992年3月13日宪法下之总统—议会制：民选总统任免总理（A.3仅录总统；D3 a）；施行至1996年中止'),
        (1996, 1998, 'gov.military', '', CT, 'Buyoya\'s military government after the coup of 25 July 1996, the constitution suspended', '1996年7月25日政变后布约亚之军政府，宪法中止'),
        (1998, 2005, 'gov.provisional', '', CT, 'The transitional constitutional act of 6 June 1998 and the transitional government of the Arusha Agreement (1 November 2001)',
         '1998年6月6日过渡宪法法令与《阿鲁沙协议》之过渡政府（2001年11月1日）'),
        (2005, '', 'gov.rep.presidential', '', CT, 'The constitutions of 2005 and 2018: a president, head of state and government (with a prime minister he appoints and dismisses from 2020); the CNDD-FDD dominant',
         '2005年与2018年宪法：总统兼国家元首与政府首脑（2020年起设由其任免之总理）；保卫民主力量居主导')]:
    A(BDR, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert, sp=sp)
# South Sudan
AS(SSD, 'language', 'lang.english', 'official', 'English, the official language (Juba Arabic the spoken lingua franca)', '英语，官方语言（朱巴阿拉伯语为通用口语）', CT)
AS(SSD, 'ethnic_group', 'eth.dinka', 'major', 'Dinka (Jieng), about 36% (WorldStatesmen, 2020)', '丁卡人（吉恩），约36%（WorldStatesmen，2020年）', PB)
AS(SSD, 'ethnic_group', 'eth.nuer', 'minor', 'Nuer (Naath), about 16% (WorldStatesmen, 2020)', '努尔人（纳斯），约16%（WorldStatesmen，2020年）', PB)
AS(SSD, 'religion', 'rel.christianity', 'majority', 'Christians, about 60% (Catholic 40%, Protestant 20%) (WorldStatesmen, 2020)', '基督徒，约60%（天主教40%、新教20%）（WorldStatesmen，2020年）', PB)
AS(SSD, 'religion', 'rel.african_traditional', 'major', 'Traditional African religions, about a third (WorldStatesmen, 2020)', '非洲传统宗教，约三分之一（WorldStatesmen，2020年）', PB)
AS(SSD, 'religion', 'rel.sunni_islam', 'small', 'Muslims, about 6% (WorldStatesmen, 2020)', '穆斯林，约6%（WorldStatesmen，2020年）', PB)
AS(SSD, 'capital', 'place.juba', 'seat', 'Juba', '朱巴', CT)
AS(SSD, 'government_type', 'gov.rep.presidential', '', 'The president head of state and government under the transitional constitution of 2011 and the revitalised agreement of 2018, the vice-presidents '
   'appointed by him; elections not yet held', '依2011年过渡宪法与2018年重振协议，总统兼国家元首与政府首脑，副总统由其任命；尚未举行选举', PB)
# Shilluk
AS(SHI, 'language', 'lang.shilluk', 'predominant', 'Shilluk (Dhøg Cøllø), a Western Nilotic language', '希卢克语（乔洛语），西尼罗特语言', CT)
AS(SHI, 'ethnic_group', 'eth.shilluk', 'predominant', 'The Shilluk (Chollo), about 200,000 in the 19th century', '希卢克（乔洛）人，19世纪约二十万', PB)
AS(SHI, 'ethnic_group', 'eth.shilluk', 'ruling', 'The royal clan (Kwareth) of the descendants of Nyikang', '尼扬卡恩后裔之王族（夸雷斯）', CT)
AS(SHI, 'religion', 'rel.shilluk_imperial_cult', 'official', 'The cult of Nyikang embodied in the reth, the sacred king (Seligman, Frazer)', '体现于神圣王雷斯之尼扬卡恩崇拜（塞利格曼、弗雷泽）', CT)
AS(SHI, 'religion', 'rel.shilluk_imperial_cult', 'predominant', 'The Shilluk religion of Nyikang and Juok', '尼扬卡恩与朱奥克之希卢克宗教', PB)
A(SHI, 'capital', 'place.fashoda', 'seat', 1690, 1861, 'Fashoda (Kodok), the royal residence and investiture seat founded by Tugo', '法绍达（科多克），图戈所建之王居与即位之地', cert=PB, sp=CA, ep=XA)
AS(SHI, 'government_type', 'gov.mon.absolute', '', 'A sacred kingship: the reth elected from the royal clan by the chiefs of the northern and southern halves (Gher and Luak), ritually installed at '
   'Fashoda, with the village chiefs of the podh under him', '神圣王权：雷斯由北南两半（盖尔与卢阿克）之首领于王族中推选，于法绍达举行即位礼，下辖各“波德”村落之首领', PB)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (RWA, 'official', 'Rwandese Republic', '卢旺达共和国（1962—2003年称号）', 1962, 2003, 'The official name to the constitution of 2003 (République rwandaise)', '2003年宪法前之正式名称（République rwandaise）'),
        (RWA, 'official', 'Repubulika y\'u Rwanda', '卢旺达共和国（卢旺达语）', 1962, '', 'The Kinyarwanda official name', '卢旺达语正式名称'),
        (BK, 'official', 'Ingoma y\'Uburundi', '布隆迪王国（基隆迪语）', 1962, 1966, 'The Kirundi name (Royaume du Burundi)', '基隆迪语名称（Royaume du Burundi）'),
        (BDR, 'official', 'Repuburika y\'Uburundi', '布隆迪共和国（基隆迪语）', 1966, '', 'The Kirundi official name (République du Burundi)', '基隆迪语正式名称（République du Burundi）'),
        (SHI, 'alternative', 'Chollo Kingdom', '乔洛王国', 1650, 1861, 'From the Shilluk self-name Cøllø (Pödh Cøllø, "the land of the Chollo")', '源自希卢克人自称乔洛（Pödh Cøllø，“乔洛之地”）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
UNP = lambda c, y: (f'UN estimate for {y} (enwiki "Demographics of {c}")', f'联合国{y}年估计（英文维基“{c}人口”）')
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB, am=None):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am)
RA = ('enwiki "Rwanda": 26,338 km²; Cliopatria\'s "Republic of Rwanda" 25.6', '英文维基“Rwanda”：26,338平方公里；Cliopatria“Republic of Rwanda”为25.6')
BA = ('enwiki "Burundi": 27,834 km²; Cliopatria\'s "Republic of Burundi" 24.2', '英文维基“Burundi”：27,834平方公里；Cliopatria“Republic of Burundi”为24.2')
SA = ('enwiki "South Sudan": 619,745 km²; Cliopatria\'s "South Sudan" 615.9', '英文维基“South Sudan”：619,745平方公里；Cliopatria“South Sudan”为615.9')
HA = ('rough estimate: the Shilluk strip on both banks of the White Nile from Lake No to about 12° N and the lower Sobat; no Cliopatria layer', '粗略估计：白尼罗河两岸自诺湖至北纬约12度及索巴特河下游之希卢克地带；Cliopatria无图层')
HP = ('rough estimate from enwiki\'s "during the nineteenth century they were estimated at 200,000"', '据英文维基“十九世纪估计为二十万”之粗略估计')
MEAS = {
    RWA: [M(26.338, 1963, *RA, CT, 3.191, 1963, *UNP('Rwanda', 1963)), M(26.338, 1970, *RA, CT, 3.896, 1970, *UNP('Rwanda', 1970)),
          M(26.338, 1974, *RA, CT, 4.386, 1974, *UNP('Rwanda', 1974)), M(26.338, 1985, *RA, CT, 6.267, 1985, *UNP('Rwanda', 1985)),
          M(26.338, 1992, *RA, CT, 7.657, 1992, *UNP('Rwanda', 1992)), M(26.338, 1994, *RA, CT, 6.733, 1994, *UNP('Rwanda', 1994)),
          M(26.338, 1997, *RA, CT, 7.667, 1997, *UNP('Rwanda', 1997)), M(26.338, 2002, *RA, CT, 8.372, 2002, *UNP('Rwanda', 2002)),
          M(26.338, 2023, *RA, CT, 13.954, 2023, *UNP('Rwanda', 2023))],
    BK: [M(27.834, 1964, *BA, CT, 3.033, 1964, *UNP('Burundi', 1964)), M(27.834, 1966, *BA, CT, 3.193, 1966, *UNP('Burundi', 1966))],
    BDR: [M(27.834, 1970, *BA, CT, 3.498, 1970, *UNP('Burundi', 1970)), M(27.834, 1978, *BA, CT, 4.039, 1978, *UNP('Burundi', 1978)),
          M(27.834, 1985, *BA, CT, 4.948, 1985, *UNP('Burundi', 1985)), M(27.834, 1990, *BA, CT, 5.484, 1990, *UNP('Burundi', 1990)),
          M(27.834, 1992, *BA, CT, 5.743, 1992, *UNP('Burundi', 1992)), M(27.834, 1995, *BA, CT, 5.933, 1995, *UNP('Burundi', 1995)),
          M(27.834, 1997, *BA, CT, 5.924, 1997, *UNP('Burundi', 1997)), M(27.834, 2000, *BA, CT, 6.308, 2000, *UNP('Burundi', 2000)),
          M(27.834, 2003, *BA, CT, 6.861, 2003, *UNP('Burundi', 2003)), M(27.834, 2010, *BA, CT, 9.127, 2010, *UNP('Burundi', 2010)),
          M(27.834, 2018, *BA, CT, 11.493, 2018, *UNP('Burundi', 2018)), M(27.834, 2022, *BA, CT, 13.138, 2022, *UNP('Burundi', 2022))],
    SSD: [M(619.745, 2012, *SA, CT, 10.702, 2012, *UNP('South Sudan', 2012)), M(619.745, 2016, *SA, CT, 11.066, 2016, *UNP('South Sudan', 2016)),
          M(619.745, 2022, *SA, CT, 10.895, 2022, *UNP('South Sudan', 2022)),
          M(619.745, 2025, *SA, CT, 11.42, 2025, 'derived for 2025 from the UN estimate for 2023 (11.147 million) at about 1.2% a year; WorldStatesmen gives 12.70 for 2024',
            '据联合国2023年估计（11.147百万）按年增约1.2%推算至2025年；WorldStatesmen作2024年12.70', 'derived', PB)],
    SHI: [M(10, 1670, *HA, DP, 0.15, 1670, *HP, 'estimate', DP, 'estimate'), M(15, 1750, *HA, DP, 0.2, 1750, *HP, 'estimate', DP, 'estimate'),
          M(12, 1830, *HA, DP, 0.2, 1830, *HP, 'estimate', DP, 'estimate')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
ALL = OLD
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        MS(sid, a, ay, am or 'published', SRC[pid_], ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
R_, B_ = SRC[RWA], SRC[BDR]
# Rwanda
ev('Independence of Rwanda', '卢旺达独立', 'evt.independence', 1962, 1962, [(RWA, 'party', ST_), (BEL, 'party', '')],
   'The UN General Assembly ended the Belgian trusteeship over Ruanda-Urundi, and Rwanda became independent as a republic on 1 July 1962 under President Kayibanda.',
   '联合国大会终止比利时对卢旺达—乌隆迪之托管，卢旺达于1962年7月1日以共和国独立，卡伊班达任总统。', R_)
ev('Rwandan general election of 1965', '1965年卢旺达大选', 'evt.election', 1965, 1965, [(RWA, 'party', PH_)],
   'The first direct election (10 March 1965) was held with MDR-Parmehutu as the only legal party: Kayibanda was re-elected unopposed and the party won all 47 seats.',
   '首次直接选举（1965年3月10日）时民主共和运动—帕梅胡图党为唯一合法政党：卡伊班达无对手连任，该党囊括全部47席。', R_)
ev('1973 Rwandan coup d\'état', '1973年卢旺达政变', 'evt.coup', 1973, 1973, [(RWA, 'party', PH_)],
   'Major-General Juvénal Habyarimana, minister of defence, deposed Kayibanda on 5 July 1973; the Committee for Peace and National Unity dissolved the assembly; Kayibanda died in custody (1976).',
   '国防部长朱韦纳尔·哈比亚利马纳少将于1973年7月5日废黜卡伊班达；和平与民族团结委员会解散议会；卡伊班达于羁押中死去（1976年）。', R_)
ev('Founding of the MRND', '全国发展革命运动成立', 'evt.reform', 1975, 1975, [(RWA, 'party', PH_)],
   'Habyarimana founded the National Revolutionary Movement for Development on 5 July 1975 as the only party; the constitution of 1978 made every citizen a member.',
   '哈比亚利马纳于1975年7月5日创立全国发展革命运动为唯一政党；1978年宪法规定全体公民皆为党员。', R_)
ev('Rwandan Civil War', '卢旺达内战', 'evt.civil_war', 1990, 1994, [(RWA, 'party', '')],
   'The Rwandan Patriotic Front invaded from Uganda on 1 October 1990; the war, paused by the Arusha Accords (1993), resumed with the genocide and ended with the RPF\'s victory (July 1994).',
   '卢旺达爱国阵线于1990年10月1日自乌干达入侵；战争因《阿鲁沙协定》（1993年）暂停，随种族灭绝重启，以爱国阵线胜利（1994年7月）告终。', R_)
ev('Rwandan constitution of 1991', '1991年卢旺达宪法', 'evt.constitution', 1991, 1991, [(RWA, 'party', PH_)],
   'The constitution promulgated on 10 June 1991 allowed opposition parties and created the office of prime minister, appointed and dismissed by the president (art. 44).',
   '1991年6月10日颁布之宪法允许反对党，并设总理一职，由总统任免（第44条）。', X2(R_, RWX))
ev('Arusha Accords (1993)', '《阿鲁沙协定》（1993年）', 'evt.treaty', 1993, 1993, [(RWA, 'party', '')],
   'The government and the RPF signed the Arusha peace agreement on 4 August 1993: a broad-based transitional government under Twagiramungu, power-sharing and army integration, with UNAMIR to oversee it.',
   '政府与爱国阵线于1993年8月4日签署《阿鲁沙和平协定》：由特瓦吉拉蒙古领导之广泛过渡政府、分享权力与军队整编，由联合国卢旺达援助团监督。', X2(R_, RWX))
ev('Assassination of Habyarimana and Ntaryamira', '哈比亚利马纳与恩塔里亚米拉遇刺', 'evt.assassination', 1994, 1994, [(RWA, 'affected', PH_), (BDR, 'affected', '')],
   'The plane carrying the presidents of Rwanda and Burundi was shot down over Kigali on 6 April 1994, killing both; the attackers remain unknown.',
   '载有卢旺达与布隆迪总统之飞机于1994年4月6日在基加利上空被击落，二人皆罹难；袭击者至今不明。', X2(R_, B_))
ev('Rwandan genocide', '卢旺达种族灭绝', 'evt.mass_atrocity', 1994, 1994, [(RWA, 'party', '')],
   'From 7 April to mid-July 1994 the army, the Interahamwe and the interim government\'s officials killed some 500,000 to 800,000 Tutsi and moderate Hutu.',
   '1994年4月7日至7月中旬，军队、联攻派民兵与临时政府官员杀害约五十万至八十万图西人与温和派胡图人。', R_)
ev('Formation of the Rwandan government of national unity', '卢旺达民族团结政府成立', 'evt.succession', 1994, 1994, [(RWA, 'party', PH_)],
   'After taking Kigali (4 July) and the north-west, the RPF formed a government of national unity on 19 July 1994 with Pasteur Bizimungu as president and Paul Kagame as vice-president.',
   '爱国阵线攻取基加利（7月4日）与西北部后，于1994年7月19日组建民族团结政府，帕斯特尔·比齐蒙古任总统，保罗·卡加梅任副总统。', R_)
ev('Constitution of Rwanda (2003)', '卢旺达宪法（2003年）', 'evt.constitution', 2003, 2003, [(RWA, 'party', PH_)],
   'The constitution approved by referendum on 26 May 2003 (93%) and promulgated on 4 June ended the transition, renamed the state the Republic of Rwanda and led to the elections of August–September 2003.',
   '2003年5月26日公投（93%）通过、6月4日颁布之宪法结束过渡，国名改为卢旺达共和国，并引出2003年8—9月之选举。', R_)
ev('Rwandan constitutional referendum of 2015', '2015年卢旺达修宪公投', 'evt.constitution', 2015, 2015, [(RWA, 'party', '')],
   'Amendments approved on 18 December 2015 (about 98%) let Kagame stand for a third term in 2017 and, with five-year terms from 2024, potentially to 2034.',
   '2015年12月18日（约98%）通过之修正案使卡加梅得于2017年竞选第三任期，并自2024年起实行五年任期，或可执政至2034年。', R_)
for eid in ('E07003', 'E07004', 'E07008'):
    d.link_event(eid, RWA, 'party', source=R_)
d.link_event('E07004', BDR, 'party', source=B_)
# Burundi
ev('Independence of Burundi', '布隆迪独立', 'evt.independence', 1962, 1962, [(BK, 'party', ST_), (BEL, 'party', '')],
   'Burundi became independent on 1 July 1962 as a constitutional monarchy under Mwambutsa IV, when the UN trusteeship over Ruanda-Urundi ended.',
   '1962年7月1日联合国对卢旺达—乌隆迪之托管结束，布隆迪以姆瓦姆布察四世治下之君主立宪国独立。', SRC[BK])
ev('Assassination of Pierre Ngendandumwe', '皮埃尔·恩根丹杜姆韦遇刺', 'evt.assassination', 1965, 1965, [(BK, 'affected', '')],
   'Prime Minister Ngendandumwe, a Hutu, was shot dead on 15 January 1965, a week after his reappointment; a Rwandan Tutsi employed by the US embassy was convicted.',
   '胡图族总理恩根丹杜姆韦于1965年1月15日、再任一周后遭枪杀；一名受雇于美国大使馆之卢旺达图西人被定罪。', SRC[BK])
ev('1965 Burundian coup attempt', '1965年布隆迪政变未遂', 'evt.coup', 1965, 1965, [(BK, 'affected', '')],
   'Hutu officers and gendarmes attacked the royal palace and wounded Prime Minister Biha (18–19 October 1965); the army under Micombero crushed them and killed Hutu leaders; Mwambutsa left for Europe.',
   '胡图族军官与宪兵攻击王宫并击伤比哈总理（1965年10月18—19日）；米孔贝罗统率之军队镇压之并杀害胡图领袖；姆瓦姆布察出走欧洲。', SRC[BK])
ev('July 1966 Burundian coup d\'état', '1966年7月布隆迪政变', 'evt.coup', 1966, 1966, [(BK, 'party', PH_)],
   'Prince Charles Ndizeye deposed his absent father on 8 July 1966, suspended the constitution and named Captain Micombero prime minister; he was crowned Ntare V on 1 September.',
   '查尔斯·恩迪泽耶王子于1966年7月8日废黜出走之父，中止宪法并任命米孔贝罗上尉为总理；9月1日加冕为恩塔雷五世。', SRC[BK])
ev('November 1966 Burundian coup d\'état', '1966年11月布隆迪政变', 'evt.coup', 1966, 1966, [(BK, 'affected', EN_), (BDR, 'party', ST_)],
   'While Ntare V was in Kinshasa, Micombero deposed him on 28 November 1966, abolished the monarchy and proclaimed the Republic of Burundi with himself as president.',
   '恩塔雷五世在金沙萨时，米孔贝罗于1966年11月28日将其废黜，废除君主制并宣布布隆迪共和国，自任总统。', X2(B_, BUX))
ev('Ikiza', '伊基扎', 'evt.mass_atrocity', 1972, 1973, [(BDR, 'party', '')],
   'After a Hutu rising in the south (29 April 1972), which killed perhaps 1,000–2,000 Tutsi and proclaimed the Republic of Martyazo (X record), the army and the JRR killed some 100,000 to 300,000 Hutu, the educated above all.',
   '1972年4月29日南部胡图人起事，杀害约一千至二千图西人并宣布马尔蒂亚佐共和国（见记录），此后军队与卢瓦加索尔革命青年杀害约十万至三十万胡图人，尤以受教育者为甚。', B_)
ev('1976 Burundian coup d\'état', '1976年布隆迪政变', 'evt.coup', 1976, 1976, [(BDR, 'party', PH_)],
   'Lieutenant-Colonel Jean-Baptiste Bagaza deposed Micombero on 1 November 1976; the Supreme Revolutionary Council suspended the constitution and dissolved UPRONA.',
   '让—巴蒂斯特·巴加扎中校于1976年11月1日废黜米孔贝罗；最高革命委员会中止宪法并解散乌普罗纳党。', X2(B_, BUX))
ev('Burundian constitution of 1981', '1981年布隆迪宪法', 'evt.constitution', 1981, 1981, [(BDR, 'party', PH_)],
   'The constitution approved by referendum on 18 November 1981 made UPRONA the only party and its president the only presidential candidate; a National Assembly was elected in 1982.',
   '1981年11月18日公投通过之宪法规定乌普罗纳党为唯一政党、其主席为唯一总统候选人；1982年选出国民议会。', X2(B_, BUX))
ev('1987 Burundian coup d\'état', '1987年布隆迪政变', 'evt.coup', 1987, 1987, [(BDR, 'party', PH_)],
   'Major Pierre Buyoya deposed Bagaza while he was in Canada (3 September 1987), abrogated the constitution of 1981 and ruled through the Military Committee for National Salvation.',
   '皮埃尔·布约亚少校趁巴加扎在加拿大时将其废黜（1987年9月3日），废除1981年宪法，经救国军事委员会统治。', X2(B_, BUX))
ev('Ntega and Marangara killings', '恩特加与马兰加拉杀戮', 'evt.mass_atrocity', 1988, 1988, [(BDR, 'party', '')],
   'A Hutu rising in the northern communes of Ntega and Marangara (August 1988) killed some hundreds of Tutsi; the army\'s reprisals killed about 20,000 Hutu.',
   '北部恩特加与马兰加拉两区胡图人起事（1988年8月），杀害数百图西人；军队报复杀害约二万胡图人。', B_)
ev('Burundian constitution of 1992', '1992年布隆迪宪法', 'evt.constitution', 1992, 1992, [(BDR, 'party', PH_)],
   'The constitution approved by referendum and promulgated on 13 March 1992 restored multiparty politics, an elected president and a prime minister appointed by him.',
   '经公投通过、1992年3月13日颁布之宪法恢复多党政治、民选总统及由其任命之总理。', X2(B_, WSB))
ev('1993 Burundian presidential election', '1993年布隆迪总统选举', 'evt.election', 1993, 1993, [(BDR, 'party', '')],
   'Melchior Ndadaye of FRODEBU defeated Buyoya on 1 June 1993 (65%) and took office on 10 July as Burundi\'s first Hutu and first elected president.',
   '布隆迪民主阵线之梅尔希奥·恩达达耶于1993年6月1日击败布约亚（65%），7月10日就职，为布隆迪首位胡图族与首位民选总统。', B_)
ev('Assassination of Melchior Ndadaye', '梅尔希奥·恩达达耶遇刺', 'evt.coup', 1993, 1993, [(BDR, 'affected', PH_)],
   'Tutsi officers attacked the presidential palace and killed Ndadaye on 21 October 1993; the coup failed, but the killings of Tutsi and the army\'s reprisals began the civil war.',
   '图西族军官于1993年10月21日攻入总统府杀害恩达达耶；政变失败，然对图西人之屠杀与军队报复遂启内战。', B_)
ev('Burundian Civil War', '布隆迪内战', 'evt.civil_war', 1993, 2005, [(BDR, 'party', '')],
   'The war between the Tutsi-led army and the Hutu rebel movements (the CNDD-FDD, the FNL) from October 1993 killed some 300,000 people; it ended with the ceasefires of 2003 and the elections of 2005.',
   '1993年10月起图西人主导之军队与胡图叛乱运动（保卫民主力量、民族解放力量）之战争致约三十万人死亡；以2003年之停火与2005年之选举告终。', B_)
ev('1996 Burundian coup d\'état', '1996年布隆迪政变', 'evt.coup', 1996, 1996, [(BDR, 'party', PH_)],
   'The army deposed President Ntibantunganya and restored Pierre Buyoya on 25 July 1996; neighbouring states imposed sanctions to 1999.',
   '军队于1996年7月25日废黜恩蒂班通加尼亚总统，扶立皮埃尔·布约亚复位；邻国实施制裁至1999年。', B_)
ev('Burundian transitional constitutional act of 1998', '1998年布隆迪过渡宪法法令', 'evt.constitution', 1998, 1998, [(BDR, 'party', PH_)],
   'The act of 6 June 1998 set up the "partnership" of Buyoya\'s government with the FRODEBU-led National Assembly, with two vice-presidents in place of a prime minister.',
   '1998年6月6日之法令确立布约亚政府与布隆迪民主阵线主导之国民议会之“伙伴”关系，以两名副总统代替总理。', X2(B_, WSB))
ev('Arusha Peace and Reconciliation Agreement', '《阿鲁沙和平与和解协议》', 'evt.treaty', 2000, 2000, [(BDR, 'party', '')],
   'Signed at Arusha on 28 August 2000 under Mandela\'s mediation, it set ethnic power-sharing and a transition of 36 months; the main armed movements joined later.',
   '2000年8月28日于曼德拉调停下在阿鲁沙签署，确定族群分权与三十六个月之过渡；主要武装运动后来加入。', B_)
ev('Burundian transitional government of 2001', '2001年布隆迪过渡政府', 'evt.reform', 2001, 2001, [(BDR, 'party', PH_)],
   'The transitional government of the Arusha Agreement took office on 1 November 2001, with Buyoya as president for 18 months and Ndayizeye (FRODEBU) as vice-president, then president.',
   '《阿鲁沙协议》之过渡政府于2001年11月1日就职，布约亚任总统十八个月，恩达伊泽耶（布隆迪民主阵线）任副总统，继任总统。', B_)
ev('Constitution of Burundi (2005)', '布隆迪宪法（2005年）', 'evt.constitution', 2005, 2005, [(BDR, 'party', PH_)],
   'The constitution approved by referendum on 28 February 2005 set ethnic quotas and two vice-presidents; parliament elected Pierre Nkurunziza president on 19 August 2005.',
   '2005年2月28日公投通过之宪法规定族群配额与两名副总统；议会于2005年8月19日选举皮埃尔·恩库伦齐扎为总统。', B_)
ev('2015 Burundian unrest', '2015年布隆迪动乱', 'evt.revolt', 2015, 2015, [(BDR, 'party', PH_)],
   'Protests against Nkurunziza\'s bid for a third term (from 26 April 2015), General Niyombare\'s failed coup (13–15 May) and the disputed election of July left hundreds dead and some 400,000 refugees.',
   '反对恩库伦齐扎谋求第三任期之抗议（2015年4月26日起）、尼约姆巴雷将军政变失败（5月13—15日）与7月有争议之选举，致数百人死亡、约四十万人沦为难民。', X2(B_, WSB))
ev('Burundian constitutional referendum of 2018', '2018年布隆迪修宪公投', 'evt.constitution', 2018, 2018, [(BDR, 'party', '')],
   'The constitution approved on 17 May 2018 (promulgated 7 June) lengthened the presidential term to seven years and restored the office of prime minister from 2020.',
   '2018年5月17日通过（6月7日颁布）之宪法将总统任期延至七年，并自2020年恢复总理一职。', X2(B_, WSB))
ev('Death of Pierre Nkurunziza', '皮埃尔·恩库伦齐扎去世', 'evt.succession', 2020, 2020, [(BDR, 'affected', PH_)],
   'Nkurunziza died on 8 June 2020, after the election of May won by his chosen successor Évariste Ndayishimiye, who was sworn in early on 18 June.',
   '恩库伦齐扎于2020年6月8日去世，时其选定之继任者埃瓦里斯特·恩达伊施米耶已赢得5月选举，并于6月18日提前宣誓就职。', B_)
# South Sudan
d.link_event('E06399', SSD, 'party', ST_, source=SRC[SSD])
S_ = X2(SRC[SSD], SSX)
ev('South Sudanese Civil War', '南苏丹内战', 'evt.civil_war', 2013, 2020, [(SSD, 'party', PH_)],
   'Fighting in Juba on 15 December 2013 between troops loyal to Kiir and to Machar became a civil war of the SPLM and the SPLM-IO that killed about 400,000 people, ended by the formation of the unity government (22 February 2020).',
   '2013年12月15日朱巴效忠基尔与马沙尔之部队交火，演成苏人解与苏人解（反对派）之内战，约四十万人死亡，以团结政府成立（2020年2月22日）告终。', SRC[SSD])
ev('Agreement on the Resolution of the Conflict in South Sudan', '《解决南苏丹冲突协议》', 'evt.treaty', 2015, 2015, [(SSD, 'party', '')],
   'The IGAD-mediated agreement of 17–26 August 2015 restored Machar as first vice-president in a transitional government (April 2016), which broke down in the Juba fighting of July 2016.',
   '伊加特调停之2015年8月17—26日协议使马沙尔复任第一副总统、组建过渡政府（2016年4月），该政府于2016年7月朱巴战斗中瓦解。', SRC[SSD])
ev('Revitalised Agreement on the Resolution of the Conflict in South Sudan', '《重振解决南苏丹冲突协议》', 'evt.treaty', 2018, 2018, [(SSD, 'party', '')],
   'Signed at Addis Ababa on 12 September 2018, it provided for a revitalised transitional government with five vice-presidents and elections after a transition, repeatedly extended.',
   '2018年9月12日于亚的斯亚贝巴签署，规定设五名副总统之重振过渡政府及过渡期后之选举，过渡期屡经延长。', SRC[SSD])
ev('Formation of the Revitalised Transitional Government of National Unity', '重振之过渡民族团结政府成立', 'evt.reform', 2020, 2020, [(SSD, 'party', PH_)],
   'Machar was sworn in as first vice-president on 22 February 2020, forming the unity government of the revitalised agreement.',
   '马沙尔于2020年2月22日宣誓就任第一副总统，组成重振协议之团结政府。', SRC[SSD])
ev('Nasir attack and the arrest of Riek Machar', '纳西尔袭击与里克·马沙尔被捕', 'evt.revolt', 2025, 2025, [(SSD, 'affected', PH_)],
   'After the White Army\'s attack on the garrison at Nasir, Machar was placed under house arrest on 26 March 2025, charged with treason and crimes against humanity and suspended as first vice-president (September 2025); his trial opened on 22 September 2025.',
   '“白军”袭击纳西尔驻军后，马沙尔于2025年3月26日遭软禁，被控叛国与危害人类罪并停任第一副总统（2025年9月）；其审判于2025年9月22日开庭。', S_)
ev('Dissolution of the South Sudanese unity government', '南苏丹团结政府解散', 'evt.reform', 2026, 2026, [(SSD, 'party', '')],
   'Kiir dissolved the revitalised transitional government in September 2026, removed his vice-presidents and appointed a caretaker administration; the elections of 22 December 2026 were postponed to 11 February 2027 (14 November 2026).',
   '基尔于2026年9月解散重振过渡政府，罢免各副总统并任命看守政府；2026年12月22日之选举推迟至2027年2月11日（2026年11月14日宣布）。', S_)
# Shilluk
ev('Founding of Fashoda', '法绍达之建立', 'evt.reform', 1690, 1710, [(SHI, 'party', PH_)],
   'Reth Tugo (c. 1690–1710) made Fashoda the permanent residence of the Shilluk kings and set the elaborate rituals of investiture held there.',
   '雷斯图戈（约1690—1710年）以法绍达为希卢克诸王之永久居所，并定立于此举行之繁复即位仪式。', SHSRC, certainty=PB, start_precision=CA, end_precision=CA)
ev('Turco-Egyptian slave raids on the Shilluk', '土埃政府对希卢克之奴隶劫掠', 'evt.war', 1826, 1861, [(SHI, 'affected', EN_)],
   'The first confirmed slave raid from the north (1826), the river expeditions from 1839 and the traders\' stations led to the wars in which Reth Kwadker died (1861) and the kingdom was broken.',
   '首次确证之北方奴隶劫掠（1826年）、1839年起之溯河远征与商站，引致雷斯克瓦德克尔战死（1861年）、王国瓦解之诸战。', SHSRC, certainty=PB, end_precision=XA)

# ------------------------------------------------------------------ 8. records (exclusions.csv): the tests of C063 and C077 and the Republic of Martyazo (D6 a, D7 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S333)', reason_zh=rzh + '（S333）'))
X('Zande kingdom of Gbudwe at Yambio and the other Zande kingdoms of South Sudan (c. 1860–1905)', '扬比奥之格布德韦赞德王国及南苏丹其他赞德王国（约1860—1905年）', 1860, 1905, CA, XA,
  'i4', SHI, X2(W, WGB, GBX),
  'Tested on I4 (S322 C063; S333 D6 a), with the G14 record of the Uele kingdoms (X1382). Gbudwe (Mbio, called Yambio), a Vungara prince, ruled the largest Zande kingdom in '
  'the Sudan from about 1870 (enwiki; Braak: "+-1860-1905") after a civil war with his brothers, was taken prisoner by an Egyptian expedition from the Bahr el Ghazal (1882), '
  'freed by the Mahdists (1883–1884), defeated a Mahdist force at Burekiwe (1898) and died in British hands on 10 February 1905, "the last sovereign ruler"; the '
  'other Vungara kingdoms of the Sudan (Tambura, the sons of Gbudwe in their provinces) were held by his sons and brothers at once. Each kingdom has one dated ruler and no '
  'dated succession of two rulers in the sources read (the I4 reading of X1381–X1382); under b Gbudwe\'s kingdom would be added c. 1870–1905 with a gap 1882–1884. The '
  'Azande Kingdom revived at Yambio in 2022 is a traditional monarchy',
  '依I4检验（S322 C063；S333 D6 a），并参G14乌埃莱诸王国之记录（X1382）。格布德韦（姆比奥，号扬比奥），旺加拉王子，约1870年起（英文维基；布拉克：“约1860—1905年”）经与诸兄弟内战后统治苏丹最大之赞德王国，'
  '为巴尔加扎勒之埃及远征军所俘（1882年），获马赫迪派释放（1883—1884年），于布雷基韦击败马赫迪军（1898年），1905年2月10日死于英军之手，为“最后之主权统治者”；苏丹之其他旺加拉王国（坦布拉、'
  '格布德韦诸子之属地）同时为其子与兄弟所据。所读资料中各王国仅有一位有年代之统治者，而无两位相继有年代之统治者（X1381—X1382之I4读法）；依b，格布德韦王国将以约1870—1905年增补，1882—1884年为间断。'
  '2022年于扬比奥复兴之赞德王国为传统君主制')
X('Proclaimed governments of southern Sudan (the Southern Sudan Provisional Government 1967–1969, the Nile Provisional Government 1969–1970, the Anyidi Revolutionary Government '
  '1969–1970, the Southern Sudan Liberation Movement 1971–1972)', '南苏丹之宣布政府（1967—1969年南苏丹临时政府、1969—1970年尼罗临时政府、1969—1970年阿尼迪革命政府、1971—1972年南苏丹解放运动）',
  1967, 1972, XA, XA, 'i3', SSD, X2(W, SSW, WSS),
  'Tested on I3 under the v1.57 note (S322 C077; S333 D7 a). Aggrey Jaden\'s Southern Sudan Provisional Government (August 1967 – March 1969), Gordon Muortat Mayen\'s Nile '
  'Provisional Government (1969–1970) and Emilio Tafeng\'s rival Anyidi Revolutionary Government (July 1969 – April 1970) proclaimed a southern state but are listed by '
  'WorldStatesmen as "Governments in Exile (Based in Kampala, Uganda)": they had no administration of their own over a defined territory (I3: no territory). The Anyanya '
  'held guerrilla zones that changed hands with the campaigns; Joseph Lagu\'s Southern Sudan Liberation Front / Movement (October 1969 – March 1972) united its commands '
  'but sought self-government within Sudan and ran no state administration behind a frontier, and the Addis Ababa Agreement (27 March 1972) made the south an autonomous '
  'region (X1410). Under b the SSLM would be deferred to the Stage 3 close with the insurgent re-check',
  '依v1.57说明检验I3（S322 C077；S333 D7 a）。阿格里·贾登之南苏丹临时政府（1967年8月—1969年3月）、戈登·穆奥尔塔特·马延之尼罗临时政府（1969—1970年）与埃米利奥·塔芬之对立阿尼迪革命政府'
  '（1969年7月—1970年4月）宣布南方国家，然WorldStatesmen列为“流亡政府（驻乌干达坎帕拉）”：无自己之行政治理明确领土（I3：无领土）。阿尼亚尼亚仅据随战事易手之游击区；约瑟夫·拉古之南苏丹解放阵线/运动'
  '（1969年10月—1972年3月）统一其指挥，然求苏丹境内之自治，未于边界之后运作国家行政，《亚的斯亚贝巴协定》（1972年3月27日）使南方成为自治区（X1410）。依b，南苏丹解放运动将随叛乱运动复核暂缓至第三阶段收尾')
X('Republic of Martyazo (1972)', '马尔蒂亚佐共和国（1972年）', 1972, 1972, XA, XA, 'i3', BDR, X2(W, BUW, WSB),
  'Recorded (S333 D7 a). Hutu rebels of the rising of 29 April 1972 proclaimed the "République de Martyazo" at Vyanda in the hills of Vuzigo commune, Bururi (1 May 1972, '
  'WorldStatesmen; president "Antoine Serukwavu?"), with a red and green flag and "people\'s tribunals"; the army retook the lakeshore by 5 May and the government announced '
  '"complete military control over southern Burundi" on 10 May (enwiki "Ikiza"; WorldStatesmen: ended 9 May). Nine days, far short of I3\'s year; the rising and its '
  'repression are in the event "Ikiza"',
  '记录（S333 D7 a）。1972年4月29日起事之胡图叛军于布鲁里省武齐戈区山中之维扬达宣布“马尔蒂亚佐共和国”（1972年5月1日，WorldStatesmen；总统“安托万·塞鲁夸武？”），升红绿旗并设“人民法庭”；'
  '军队于5月5日前收复湖岸，政府于5月10日宣布“完全控制布隆迪南部”（英文维基“Ikiza”；WorldStatesmen作5月9日终结）。仅九日，远不及I3之一年；起事与镇压见事件“伊基扎”')

# ------------------------------------------------------------------ 9. relations: the successions are in the data (P01185 → P01213, P01354 split from P01149)

# ------------------------------------------------------------------ 10. administrations (W10; S322 C064)
AD = []
AD.append(d.add_administration(name_en='Lado Enclave (1894–1910)', name_zh='拉多飞地（1894—1910年）', type='leased_territory', start=1894, end=1910, start_precision=XA, end_precision=XA,
    admin_polity_ids=X2(CFS, BEL), native_polity_id='', present_day_codes='SSD;UGA', wikidata='Q371883', certainty=CT, source=X2(W, SSW, WSS),
    note_en='W10 (S333; S322 C064): the west bank of the upper Nile leased to Leopold II for his lifetime by the Anglo-Congolese treaty of 12 May 1894 (the wider Bahr el Ghazal lease '
            'reduced by the Franco-Congolese treaty of 14 August 1894 and given up in 1906), occupied by the Congo Free State after Chaltin\'s victory over the Mahdists at Rejaf '
            '(17 February 1897), governed from Rejaf and Lado under the commandants of the Uele, from 1908 by the Belgian Congo, until it was handed to the Anglo-Egyptian Sudan '
            'after Leopold\'s death (10 June 1910), its southern part going to Uganda in 1912.',
    note_zh='W10（S333；S322 C064）：依1894年5月12日英刚条约以利奥波德二世终身为期租借之上尼罗河西岸（更广之巴尔加扎勒租借地经1894年8月14日法刚条约缩减，1906年放弃），沙尔坦于雷贾夫击败马赫迪军'
            '（1897年2月17日）后由刚果自由邦占领，由乌埃莱之高级指挥官自雷贾夫与拉多治理，1908年起归比属刚果，至利奥波德卒后移交英埃苏丹（1910年6月10日），其南部于1912年划归乌干达。'))

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, cloned 2026-11-30)
for pid_, name, rel_, q, nen, nzh in [
        (RWA, 'Republic of Rwanda', 'same', 'Q1037', 'Snapshots 1963–1972, 1973–1995 and 1996–2024 (25.6 thousand km²); the data has 1962– (date_check: start +1)', '快照1963—1972、1973—1995与1996—2024年（25.6千平方公里）；本数据自1962年起（date_check：起始+1）'),
        (BK, 'Republic of Burundi', 'part', 'Q967', 'The single snapshot 1963–2024 (24.2) begins in the kingdom; this polity is 1962–1966 (date_check: start +1)', '单一快照1963—2024年（24.2）始于王国时期；本政体为1962—1966年（date_check：起始+1）'),
        (BDR, 'Republic of Burundi', 'part', 'Q967', 'The snapshot 1963–2024 (24.2) includes the kingdom\'s years; this polity is from 1966', '快照1963—2024年（24.2）含王国之数年；本政体自1966年起'),
        (SSD, 'South Sudan', 'same', 'Q958', 'Snapshot 2014–2024 (615.9); 2011–2013 are drawn inside "Republic of Sudan" (date_check: start +3)', '快照2014—2024年（615.9）；2011—2013年绘于“Republic of Sudan”之内（date_check：起始+3）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10c. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (RWA, 1962, 2001, 'Flag of Rwanda (1962–2001).svg', 'Flag of Rwanda', '卢旺达国旗', CT, 'A vertical red, yellow and green tricolour adopted after the coup of Gitarama (28 January 1961), with a black "R" added in September 1961 (enwiki)',
         '红黄绿竖三色旗，吉塔拉马政变（1961年1月28日）后采用，1961年9月加黑色“R”（英文维基）'),
        (RWA, 2001, '', 'Flag of Rwanda.svg', 'Flag of Rwanda', '卢旺达国旗', CT, 'Light blue, yellow and green with a golden sun, adopted on 31 December 2001 (enwiki; WorldStatesmen from 1 January 2002)',
         '浅蓝、黄、绿三色加金色太阳，2001年12月31日采用（英文维基；WorldStatesmen作2002年1月1日）'),
        (BK, 1962, 1966, 'Flag of Burundi (1962–1966).svg', 'Flag of the Kingdom of Burundi', '布隆迪王国国旗', CT, 'The saltire flag with the royal drum (karyenda) and a sorghum plant in the white disc, 1 July 1962 – 28 November 1966 (WorldStatesmen)',
         '白圆盘中饰王鼓（卡里恩达）与高粱之交叉旗，1962年7月1日—1966年11月28日（WorldStatesmen）'),
        (BDR, 1966, 1967, 'Flag of Burundi (1966–1967).svg', 'Flag of Burundi', '布隆迪国旗', CT, 'The republican flag of 29 November 1966 – 28 June 1967, the drum removed (WorldStatesmen)', '1966年11月29日—1967年6月28日之共和国旗，去王鼓（WorldStatesmen）'),
        (BDR, 1967, '', 'Flag of Burundi.svg', 'Flag of Burundi', '布隆迪国旗', CT, 'The white saltire with three red stars, adopted on 28 June 1967 (WorldStatesmen); ratio 3:5 from 27 September 1982 (enwiki)', '白色交叉加三颗红星，1967年6月28日采用（WorldStatesmen）；1982年9月27日起比例3:5（英文维基）'),
        (SSD, 2011, '', 'Flag of South Sudan.svg', 'Flag of South Sudan', '南苏丹国旗', CT, 'The SPLM\'s flag adopted for Southern Sudan in 2005 and kept at independence (enwiki)', '2005年为南苏丹采用之苏人解旗帜，独立后沿用（英文维基）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
REP = g('D', 'Mass repression and killings.', '大规模镇压与杀戮。')
WAR = g('D', 'Civil war and insurgencies.', '内战与叛乱。')
SMIL = g('D', 'Small army.', '小规模军队。')
FARM = g('D', 'Poor, densely farmed land; coffee.', '贫穷而耕作稠密之地；咖啡。')
RT = {
  RWA: [CC(FARM, SMIL, OR, OR, g('C', 'Presidential rule; opposition squeezed out.', '总统统治；反对派被排挤。'), g('D', 'Massacres of Tutsi; refugees abroad.', '屠杀图西人；难民流亡。')),
        CC(FARM, SMIL, OR, OR, g('D', 'One-party rule; regional purges.', '一党统治；地域清洗。'), g('D', 'Tutsi excluded and purged.', '图西人遭排斥与清洗。')),
        CC(FARM, SMIL, OR, OR, g('D', 'Military committee rule.', '军事委员会统治。'), POOR),
        CC(g('C', 'Aid-led growth until the coffee crash.', '援助带动增长，至咖啡价格崩跌。'), g('C', 'Army fought the RPF from 1990.', '1990年起军队与爱国阵线作战。'), OR, OR, g('D', 'Totalitarian one-party state.', '极权一党制国家。'), POOR),
        CC(g('D', 'War economy; aid cuts.', '战时经济；援助削减。'), g('D', 'Lost ground to the RPF.', '对爱国阵线节节失利。'), OR, OR, g('D', 'Fragile multiparty transition.', '脆弱之多党过渡。'), g('D', 'Hate propaganda and militias.', '仇恨宣传与民兵。')),
        CC(g('D', 'Collapse.', '崩溃。'), g('D', 'Defeated by the RPF.', '为爱国阵线所败。'), g('D', 'Hate radio; churches as killing sites.', '仇恨电台；教堂成屠场。'), OR, g('D', 'Genocidal interim government.', '实施种族灭绝之临时政府。'), g('D', 'Genocide of the Tutsi.', '对图西人之种族灭绝。')),
        CC(g('D', 'Reconstruction from ruin.', '自废墟中重建。'), g('B', 'Won two Congo wars\' campaigns.', '于两次刚果战争中取胜。'), OR, OR, g('C', 'RPF-led transitional rule.', '爱国阵线主导之过渡统治。'), g('D', 'Refugees, revenge killings, prisons full.', '难民、报复杀戮、监狱爆满。')),
        CC(g('C', 'Recovery and reforms.', '复苏与改革。'), g('B', 'Strong army in the Congo.', '刚果境内之强大军队。'), OR, OR, g('C', 'Transitional presidency; parties curbed.', '过渡总统任期；限制政党。'), g('C', 'Gacaca justice prepared.', '筹备加卡卡司法。')),
        CC(g('B', 'Fast growth; services and tourism.', '高速增长；服务业与旅游业。'), g('B', 'Effective army; peacekeeping.', '高效军队；维和。'), OR, g('B', 'Digital government and drones.', '数字政府与无人机。'),
           g('C', 'Efficient but authoritarian.', '高效而专制。'), g('B', 'Health and gender gains.', '卫生与性别平等之进步。'))],
  BK: [CC(FARM, SMIL, OR, OR, g('C', 'Constitutional monarchy under strain.', '承压之君主立宪。'), g('D', 'Ethnic violence; Ngendandumwe killed.', '族群暴力；恩根丹杜姆韦遇刺。')),
       CC(FARM, SMIL, OR, OR, g('D', 'Constitution suspended; army rising.', '宪法中止；军队崛起。'), POOR)],
  BDR: [CC(FARM, g('D', 'Army turned on Hutu civilians.', '军队屠戮胡图平民。'), OR, OR, g('D', 'Military dictatorship.', '军事独裁。'), g('D', 'The Ikiza genocide of 1972.', '1972年“伊基扎”种族灭绝。')),
        CC(FARM, SMIL, OR, OR, g('D', 'Military council rule.', '军事委员会统治。'), POOR),
        CC(g('C', 'Coffee and aid; villagisation.', '咖啡与援助；村落化。'), SMIL, OR, OR, g('D', 'One-party rule; Church persecuted.', '一党统治；迫害教会。'), POOR),
        CC(g('C', 'Structural adjustment.', '结构调整。'), SMIL, OR, OR, g('D', 'Military junta.', '军政府。'), g('D', 'Ntega and Marangara killings.', '恩特加与马兰加拉杀戮。')),
        CC(FARM, SMIL, OR, OR, g('C', 'Multiparty constitution; free election.', '多党宪法；自由选举。'), POOR),
        CC(g('D', 'War collapse.', '战乱崩溃。'), g('D', 'Army fought Hutu rebels.', '军队与胡图叛军作战。'), OR, OR, g('D', 'Weak coalition governments.', '软弱之联合政府。'), WAR),
        CC(g('D', 'Regional sanctions.', '地区制裁。'), g('D', 'Counter-insurgency camps.', '反叛乱集中营。'), OR, OR, g('D', 'Military rule.', '军人统治。'), WAR),
        CC(g('D', 'War economy.', '战时经济。'), g('D', 'Civil war continued.', '内战持续。'), OR, OR, g('C', 'Partnership government.', '伙伴政府。'), WAR),
        CC(g('D', 'Ruined economy.', '经济残破。'), g('D', 'Ceasefires with rebels.', '与叛军停火。'), OR, OR, g('C', 'Power-sharing transition.', '分权过渡。'), WAR),
        CC(POOR, g('C', 'AMISOM troops in Somalia.', '非盟驻索马里特派团部队。'), OR, OR, g('C', 'Elected government, ethnic quotas.', '民选政府，族群配额。'), POOR),
        CC(g('D', 'Aid cut; economic slump.', '援助中断；经济衰退。'), g('C', 'Purged after the coup attempt.', '政变未遂后遭清洗。'), OR, OR, g('D', 'Repression of the third term.', '第三任期之镇压。'), REP),
        CC(g('D', 'Fuel and currency crises.', '燃料与货币危机。'), g('C', 'Troops in eastern Congo.', '部队驻刚果东部。'), OR, OR, g('D', 'Dominant-party rule.', '一党独大。'), POOR)],
  SSD: [CC(g('D', 'Oil shutdown; poverty.', '石油停产；贫困。'), g('C', 'Heglig war with Sudan.', '与苏丹之黑格利格战争。'), OR, OR, g('D', 'Kleptocratic one-party dominance.', '盗贼统治之一党独大。'), POOR),
        CC(g('D', 'War and famine.', '战争与饥荒。'), g('D', 'Army split in civil war.', '军队于内战中分裂。'), OR, OR, g('D', 'Collapsed governance.', '治理崩溃。'), g('D', 'Ethnic massacres; famine.', '族群屠杀；饥荒。')),
        CC(g('D', 'Oil-dependent poverty.', '依赖石油之贫困。'), g('D', 'Unintegrated rival forces.', '未整编之对立武装。'), OR, OR, g('D', 'Stalled transitional government.', '停滞之过渡政府。'), POOR),
        CC(g('D', 'Oil exports disrupted.', '石油出口受阻。'), g('D', 'Renewed fighting.', '战事复燃。'), OR, OR, g('D', 'Opposition leader on trial.', '反对派领袖受审。'), WAR)],
  SHI: [CC(g('D', 'Sorghum, cattle and raiding.', '高粱、牛群与劫掠。'), g('C', 'Raids on Dinka and Nuba.', '劫掠丁卡人与努巴人。'), g('C', 'Sacred kingship of Nyikang.', '尼扬卡恩之神圣王权。'), OR, g('C', 'Reth and village chiefs.', '雷斯与村落首领。'), OR),
        CC(g('C', 'Control of the Nile ferries.', '控制尼罗河渡口。'), g('B', 'Canoe raids down the Nile.', '沿尼罗河之独木舟劫掠。'), g('C', 'Fashoda investiture rites.', '法绍达即位礼。'), OR, g('C', 'Centralised sacred kingship.', '集权之神圣王权。'), OR),
        CC(g('D', 'Slave raids drained the land.', '奴隶劫掠耗竭其地。'), g('D', 'Lost the Sobat; defeated.', '失索巴特河；战败。'), g('C', 'Sacred kingship of Nyikang.', '尼扬卡恩之神圣王权。'), OR, g('C', 'Reth and village chiefs.', '雷斯与村落首领。'), g('D', 'Enslavement by raiders.', '遭劫掠者奴役。'))]}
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

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
