"""S343 — S3-G16-B8: modern South Africa, Lesotho, Eswatini, Botswana and Namibia (R4). The Union of South Africa (P01058), the Republic of South
Africa (P01181), the Kingdom of Lesotho (P01211), the Republic of Botswana (P01212), the Kingdom of Eswatini (P01218) and the Republic of Namibia
(P01302) re-phased by government type and their ruler lists checked; the four homelands that South Africa declared independent recorded `i2_t3`
(S335 R4 a); the Union as a dominion before the Statute of Westminster and Swaziland under the South African Republic and the British as
administrations (W10; S335 C046).
Standards v1.63 (S309 D1: prime ministers by the dismissal test pending the Stage 3 close; S335 R4 a: the homelands fail I2 T3 throughout, their
territory counting to nobody, §7b; the S328 labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia (the articles named in the sources below) and an independent list: WorldStatesmen
"South Africa", "Lesotho", "Botswana", "Eswatini (Swaziland)", "Namibia" and "South African Homelands", read 2026-11-30; office changes after June
2026 checked by web search.
PROPOSED 2026-11-30 (S343). Report notes/sessions/2026-11-30-S343-G16-B8.md. Templates: changes/S334_G15_B11.py, changes/S342_G16_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Eswatini from 1973: 'a' gov.mon.absolute from Sobhuza's proclamation of 12 April 1973, also under the constitution of 2005 (enwiki "an absolute
     monarchy"; the king appoints and dismisses the prime minister and cabinet, parties barred): monarch and regents only (A.3), the prime ministers
     of 1973– not entered (S295 Morocco, S321 Central African Empire) | 'b' the prime ministers entered as heads of government (+18 rows from 1973;
     from 2006 typed gov.mon.constitutional, +1 government-type row).
  D2 Namibia: 'a' gov.rep.semi_presidential, president-parliamentary (art. 27: "Head of State and of the Government"; the president appoints the prime
     minister, art. 32; enwiki "semi-presidential ... both head of state and head of government"), president only (A.3; S309 D1, as Mozambique S334
     D1 a) | 'b' the prime ministers entered as heads of government (+6 rows).
  D3 Lesotho 1970–1986: 'a' gov.personalist: Jonathan annulled the election of January 1970, suspended the constitution, sent the king abroad and
     ruled by decree and through his party and the Police Mobile Unit; his prime-minister row kept as head of government (the effective ruler) |
     'b' gov.mon.constitutional throughout 1966–1986 (−1 phase: 1966–1970 merged).
  D4 The homelands (S335 R4 a): 'a' four records `i2_t3` (Transkei, Bophuthatswana, Venda, Ciskei), each with its own dates and events | 'b' one
     group record (−3 records).
Run from the repo root:  python changes/S343_G16_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S343')
DATE = '2026-11-30'
W = 'enwiki'
UNI, RSA, LSO, BWA, SWZ, NAM = 'P01058', 'P01181', 'P01211', 'P01212', 'P01218', 'P01302'
UK, ZAR, BAS, SWK = 'P00859', 'P01010', 'P02386', 'P02381'
TAG = ('S3-G16-B8 (S343): ', 'S3-G16-B8（S343）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    ZAW=('enwiki_south_africa_g16b8', 'English Wikipedia, "Union of South Africa", "South Africa", "History of South Africa (1948–1994)", "Prime Minister of '
         'South Africa", "Governor-General of South Africa", "State President of South Africa", "President of South Africa", "Tricameral Parliament", '
         '"South African Constitution of 1983", "Bantustan", "Demographics of South Africa" (census and UN tables), "Flag of South Africa", "Prince Edward '
         'Islands" (built-in browser, through the API, S343)', 'https://en.wikipedia.org/wiki/Union_of_South_Africa',
         'The Union "a self-governing dominion of the British Empire. Its full sovereignty was confirmed with the Balfour Declaration of 1926 and the Statute '
         'of Westminster 1931"; "The Status of the Union Act, passed by the South African Parliament in 1934, incorporated the applicable portions of the '
         'Statute of Westminster into South African law"; the whites-only referendum of 5 October 1960 and the republic of 31 May 1961; prime ministers '
         'Hertzog 30 June 1924 – 5 September 1939, Smuts 5 September 1939 – 4 June 1948, Malan to 30 November 1954, Strijdom to 24 August 1958 (died), '
         'Verwoerd 2 September 1958 – 6 September 1966 (assassinated), Vorster 13 September 1966 – 2 October 1978, P. W. Botha 9 October 1978 – 14 '
         'September 1984 ("Abolished the position of Prime Minister in 1984 and became executive State President"); governors-general Clarendon 26 January '
         '1931 – 5 April 1937, Duncan 5 April 1937 – 17 July 1943, van Zyl 1 January 1946 – 1 January 1951, Jansen 1 January 1951 – 25 November 1959, Swart '
         '11 December 1959 – 30 April 1961; state presidents Swart 31 May 1961 – 31 May 1967, Naudé (acting) 1 June 1967 – 10 April 1968, Fouché to 9 April '
         '1975, Diederichs 19 April 1975 – 21 August 1978 (died), Viljoen (acting) to 10 October 1978, Vorster 10 October 1978 – 4 June 1979, Viljoen 19 '
         'June 1979 – 3 September 1984, "State presidents as head of state and government (Executive, 1984–1994)": P. W. Botha 3 September 1984 – 14 '
         'August 1989, Heunis (acting) 19 January – 15 March 1989, de Klerk 14 August 1989 – 10 May 1994; presidents Mandela 10 May 1994 – 14 June 1999, '
         'Mbeki to 24 September 2008, Motlanthe 25 September 2008 – 9 May 2009, Zuma to 14 February 2018, Ramaphosa from 15 February 2018 (third term from 14 '
         'June 2024 with the ANC, DA, IFP and PA); the constitution of 1983 "replaced the former British-derived Westminster system with an executive '
         'presidency"; area 1,221,037 km²; censuses 1936 9,588,000, 1946 11,415,000, 1951 12,672,000, 1960 16,002,000 (thousands); the UN series 1950–2025 '
         'and the Statistics South Africa mid-year series 2002–2025; the flag of 31 May 1928 – 27 April 1994 and the flag adopted on 27 April 1994.'),
    WSA=('worldstatesmen_south_africa_g16b8', 'WorldStatesmen, "South Africa" (South_Africa.html), read 2026-11-30 (S343)', 'https://www.worldstatesmen.org/South_Africa.html',
         '"11 Dec 1931 Statute of Westminster grants full sovereignty to the British dominions ... (confirmed in South Africa by Status of the Union Act ... '
         '1934 effective 22 Aug 1934)"; "4 Jun 1948 - 11 Feb 1990 Apartheid era"; "31 May 1961 Republic of South Africa"; "1976/77/79/81 Nominal independence '
         'of four black Homelands"; "27 Apr 1994 Re-integration of the homelands"; governors-general Clarendon 26 Jan 1931 – 5 Apr 1937, Duncan 5 Apr 1937 – 17 '
         'Jul 1943, vacant 17–19 Jul 1943, "19 Jul 1943 - 1 Jan 1946 Nicolaas Jacobus de Wet (acting)", van Zyl 1 Jan 1946 – 1 Jan 1951, Jansen 1 Jan 1951 – 25 '
         'Nov 1959, "26 Nov 1959 - 12 Jan 1960 Lucas Cornelius Steyn (1st time) (acting)", Swart 12 Jan 1960 – 1 May 1961, Steyn (acting) 1–31 May 1961; state '
         'presidents as enwiki, Viljoen (acting) from 14 Aug 1978, "3 Sep 1984 - 15 Aug 1989 Pieter Willem "P.W." Botha (acting to 14 Sep 1984)", "19 Jan 1989 '
         '- 15 Mar 1989 Jan Christian "Chris" Heunis (acting for Botha)", de Klerk 15 Aug 1989 – 10 May 1994 (acting to 20 Sep 1989); presidents Mandela 10 May '
         '1994 – 16 Jun 1999, Mbeki 16 Jun 1999 – 25 Sep 2008, Motlanthe 25 Sep 2008 – 9 May 2009, Zuma 9 May 2009 – 14 Feb 2018, Ramaphosa from 14 Feb 2018 '
         '(acting to 15 Feb 2018); prime ministers Hertzog to 5 Sep 1939, Smuts 5 Sep 1939 – 4 Jun 1948, Malan 4 Jun 1948 – 29 Oct 1954, "29 Oct 1954 - 30 Nov '
         '1954 Nicolaas Christiaan "Klasie" Havenga (acting)", Strijdom 30 Nov 1954 – 24 Aug 1958, Swart (acting) 24 Aug – 3 Sep 1958, Verwoerd 3 Sep 1958 – 6 '
         'Sep 1966, Dönges (acting) 6–13 Sep 1966, Vorster 13 Sep 1966 – 28 Sep 1978, Botha 28 Sep 1978 – 14 Sep 1984, "14 Sep 1984 Post abolished"; the '
         'flags of 31 May 1928 – 27 Apr 1994 and from 27 Apr 1994.'),
    ZAX=('south_africa_independent_g16b8', 'South Africa independent sources: Library of Congress, *South Africa: a country study*, "System of Government" '
         '(countrystudies.us); South African History Online, "White referendum" and "Constitution of the Republic of South Africa Act 110 of 1983"; '
         'Wikisource, "Republic of South Africa Constitution Act, 1983"; news of 2026 (BusinessTech 9 November 2026, Rio Times 8 October 2026, AllAfrica, '
         'SONA 2026) (search extracts, 2026-11-30)', 'https://countrystudies.us/south-africa/72.htm',
         '"The South Africa Act served as the Union of South Africa\'s constitution until 1961. The constitution of 1961 was based largely on the South Africa '
         'Act"; the constitution of 1983 "outlined a government led by a president, who served as head of state and chief executive" (country study); "The 1983 '
         'constitution was enacted on 28 September 1983, and came into force on 3 September 1984" and "The position of prime minister was abolished in favour '
         'of a state president" (SAHO); Ramaphosa president and the ANC-led Government of National Unity in office in November 2026, the ANC weighing its '
         'coalition after its worst result in the local elections of 4 November 2026 (BusinessTech; Rio Times: "the National Assembly elects the president").'),
    HLW=('enwiki_homelands_g16b8', 'English Wikipedia, "Transkei", "Bophuthatswana", "Venda (Bantustan)", "Ciskei", "Bantustan" (built-in browser, through the '
         'API, S343)', 'https://en.wikipedia.org/wiki/Bantustan',
         'Infobox areas and populations: Transkei 43,798 km², 2,323,650 (1980), dissolved 27 April 1994; Bophuthatswana 44,109 km², 1,323,315 (1980) and '
         '1,478,950 (1991), "Bophuthatswana crisis 9–11 March 1994"; Venda 7,410 km², 315,545 (1980) and 558,797 (1991), coup 5 April 1990; Ciskei 9,000 '
         'km², 677,920 (1980), re-integrated 27 April 1994; the homelands "largely economically non-viable and politically unstable, relying entirely on '
         'Pretoria\'s financial and military support" ("History of South Africa (1948–1994)").'),
    WSH=('worldstatesmen_homelands_g16b8', 'WorldStatesmen, "South African Homelands" (South_African_homelands.html), read 2026-11-30 (S343)',
         'https://www.worldstatesmen.org/South_African_homelands.html',
         '"Four of the homelands were granted "independence" by South Africa (recognized only by South Africa and each other), these were sometimes together '
         'called as the "TBVC states." ... ceased to exist 27 Apr 1994 and were re-incorporated into South Africa"; Transkei "26 Oct 1976 Declared independent '
         'by South Africa", population 2,323,650 (1980) and 4,746,796 (1992); Bophuthatswana constitution 6 Dec 1977, population 1,323,315 (1980) and 2,489,347 '
         '(1992); Venda constitution 13 Sep 1979, population 315,545 (1980) and 718,207 (1990); Ciskei constitution 4 Dec 1981, population 682,880 (1980) and '
         '1,088,476 (1992); CNIP "1978-1990 only legal party".'),
    HLX=('homelands_independent_g16b8', 'Homelands independent sources (as S335 C052): South African History Online on Bophuthatswana; TRC Report vol. 3 ch. 6; '
         '*Christian Science Monitor*, 14 March 1994; *Sunday Times*, 21 January 2018; *Transformation* (1988) (search extracts, 2026-11-30)',
         'https://www.sahistory.org.za/',
         'Bophuthatswana "granted independence by the South African government" (6 December 1977); the coup of 1988 "reversed by the following day by the '
         'intervention of the South African government and Defence Force" (SAHO); Mangope "removed from office ... by the South African government, which ... '
         'created the homeland" (CSM); the Transkei Defence Force "funded, supplied, trained and armed by the SADF" (*Transformation*).'),
    LSW=('enwiki_lesotho_g16b8', 'English Wikipedia, "Lesotho", "History of Lesotho", "Politics of Lesotho", "List of prime ministers of Lesotho", "Monarchy of '
         'Lesotho", "Moshoeshoe II", "Leabua Jonathan", "South African intervention in Lesotho", "Basutoland", "Demographics of Lesotho" (UN table, WPP 2022), '
         '"Flag of Lesotho" (built-in browser, through the API, S343)', 'https://en.wikipedia.org/wiki/Lesotho',
         'Independence 4 October 1966 "governed by a constitutional monarchy"; "Early results of the first post-independence elections in January 1970 '
         'indicated that the Basotho National Party (BNP) might lose control. Under the leadership of Prime Minister Chief Leabua Jonathan, the ruling BNP '
         'refused to cede power"; "Under a January 1986 Military Council decree, state executive and legislative powers were transferred to the King who was '
         'to act on the advice of the Military Council"; "In 1993, a new constitution was implemented leaving the King without any executive authority"; '
         '"In August 1994, King Letsie III, in collaboration with some members of the military, staged a coup, suspended Parliament, and appointed a ruling '
         'council"; the SADC force "entered Lesotho on September 22, 1998"; the attempted coup of 30 August 2014; Majoro 20 May 2020 – 28 October 2022; '
         'Matekane sworn in 28 October 2022; prime ministers Jonathan 7 July 1965 – 20 January 1986, Lekhanya (Military) 24 January 1986 – 2 May 1991, Ramaema '
         '2 May 1991 – 2 April 1993, Mokhehle 2 April 1993 – 17 August 1994, Phoofolo 17 August – 14 September 1994 (28 days), Mokhehle to 29 May 1998, Mosisili '
         'to 8 June 2012, Thabane to 17 March 2015, Mosisili to 16 June 2017, Thabane to 19 May 2020; kings Moshoeshoe II 4 October 1966 – 12 November 1990 '
         'and 25 January 1995 – 15 January 1996, Letsie III 12 November 1990 – 25 January 1995 and from 7 February 1996; "During the political turmoil of 1970 '
         'and 1990, and for a month after his death in 1996, his wife and Letsie\'s mother, \'Mamohato, acted as regent"; area 30,355 km²; UN series 1950–2010, '
         'WPP 2022 2,281,454 for 2021, the 2024 estimate 2,116,427; the flags of 4 October 1966, 20 January 1987 and 4 October 2006.'),
    WSL=('worldstatesmen_lesotho_g16b8', 'WorldStatesmen, "Lesotho" (Lesotho.htm), read 2026-11-30 (S343)', 'https://www.worldstatesmen.org/Lesotho.htm',
         '"4 Oct 1966 Kingdom of Lesotho (\'Muso oa Lesotho) independence"; "22 Sep 1998 - 15 May 1999 Occupied by Southern African Development Community (SADC) '
         'peacekeeping force"; kings Moshoeshoe II 4 Oct 1966 – 10 Feb 1970 "(in Netherlands exile 31 Mar - 4 Dec 1970)", Jonathan 10 Feb – 5 Jun 1970, "5 Jun '
         '1970 - 5 Dec 1970 Queen \'MaMohato (1st time) -Regent", Moshoeshoe II 5 Dec 1970 – 10 Mar 1990 "(in exile from 10 Mar 1990, formally dethroned 6 Nov '
         '1990)", "10 Mar 1990 - 12 Nov 1990 Queen \'MaMohato (2nd time) -Regent", Letsie III 12 Nov 1990 – 25 Jan 1995, Moshoeshoe II 25 Jan 1995 – 15 Jan 1996, '
         '\'MaMohato regent 15 Jan – 7 Feb 1996, Letsie III from 7 Feb 1996; prime ministers Jonathan 7 Jul 1965 – 20 Jan 1986; "Chairmen of the Military Council '
         '24 Jan 1986 - 2 May 1991 Justin Metsing Lekhanya ... 2 May 1991 - 2 Apr 1993 Elias Phisoana Ramaema"; Mokhehle 2 Apr 1993 – 17 Aug 1994, Phoofolo '
         '(interim) 17 Aug – 14 Sep 1994, Mokhehle 14 Sep 1994 – 29 May 1998 (BCP; 1997 LCD), Mosisili 29 May 1998 – 8 Jun 2012, Thabane 8 Jun 2012 – 17 Mar 2015 '
         '(in South Africa 30 Aug – 3 Sep 2014), Mosisili 17 Mar 2015 – 16 Jun 2017, Thabane 16 Jun 2017 – 20 May 2020, Majoro 20 May 2020 – 28 Oct 2022, '
         'Matekane from 28 Oct 2022 (RFP).'),
    LSX=('lesotho_independent_g16b8', 'Lesotho independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Lesotho '
         '(1966–present)"; US Department of State, Background Note: Lesotho (12/08, UNT web archive); CIA World Leaders (June 2026); Government of Lesotho '
         'press releases and APO (May–November 2026) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/lesotho-1966-present',
         '"The British protectorate of Basutoland formally achieved its independence from the United Kingdom on October 4, 1966" (UCA); "In January 1970 the '
         'ruling Basotho National Party (BNP) appeared set to lose the first post-independence general elections when Prime Minister Leabua Jonathan annulled '
         'the election" (State Department); Matekane prime minister in November 2026 (elected incoming chair of the SADC Organ on 21 October 2026; cabinet '
         'changes of 18 May 2026 by the King on his advice).'),
    BWW=('enwiki_botswana_g16b8', 'English Wikipedia, "Botswana", "President of Botswana", "Politics of Botswana", "Seretse Khama", "Demographics of Botswana" (UN '
         'tables), "Flag of Botswana" (built-in browser, through the API, S343)', 'https://en.wikipedia.org/wiki/Botswana',
         'Republic of Botswana 30 September 1966; presidents Seretse Khama 30 September 1966 – 13 July 1980 (died), Masire 18 July 1980 – 31 March 1998, '
         'Mogae 1 April 1998 – 1 April 2008, Ian Khama 1 April 2008 – 1 April 2018, Masisi 1 April 2018 – 1 November 2024, Boko from 1 November 2024 '
         '(Botswana National Front; UDC); area 581,730 km²; the census of 2022 2,359,609; UN annual series 1950–2021.'),
    WSB=('worldstatesmen_botswana_g16b8', 'WorldStatesmen, "Botswana" (Botswana.html), read 2026-11-30 (S343)', 'https://www.worldstatesmen.org/Botswana.html',
         '"30 Sep 1966 Republic of Botswana, independence from U.K."; presidents Sir Seretse Khama 30 Sep 1966 – 13 Jul 1980, Masire 13 Jul 1980 – 31 Mar 1998 '
         '(acting to 18 Jul 1980), Mogae 1 Apr 1998 – 31 Mar 2008, Ian Khama 1 Apr 2008 – 31 Mar 2018, Masisi 1 Apr 2018 – 31 Oct 2024, Boko from 1 Nov 2024 '
         '(BNF+UDC); prime minister Seretse Khama 3 Mar 1965 – 30 Sep 1966.'),
    BWX=('botswana_independent_g16b8', 'Botswana independent sources: Botswana Daily News (dailynews.gov.bw, 9–13 November 2026), Government of Botswana releases '
         '(gov.bw, 2026), Rio Times (31 October 2026) (search extracts, 2026-11-30)', 'https://dailynews.gov.bw/',
         'President Boko delivered the State of the Nation Address on 9 November 2026 and attended COP31 (10–15 November 2026); Vice-President Ndaba Gaolathe; '
         '"Advocate Duma Boko is the President of Botswana, according to a government release of 12 October 2026" (Rio Times).'),
    SZW=('enwiki_eswatini_g16b8', 'English Wikipedia, "Eswatini", "History of Eswatini", "Politics of Eswatini", "Constitution of Eswatini", "List of monarchs of '
         'Eswatini", "List of prime ministers of Eswatini", "Sobhuza II", "Mswati III", "Lobamba", "Demographics of Eswatini" (UN table), "Flag of Eswatini" '
         '(built-in browser, through the API, S343)', 'https://en.wikipedia.org/wiki/Eswatini',
         '"King Sobhuza repealed the 1968 constitution on 12 April 1973 and dissolved parliament. He assumed all powers of government and prohibited all political '
         'activities and trade unions"; "King Sobhuza II died in August 1982, and Queen Regent Dzeliwe assumed the duties of the head of state. In 1984 [sic: '
         'WorldStatesmen August 1983], an internal dispute led to the replacement of the prime minister and eventual replacement of Dzeliwe by a new Queen Regent '
         'Ntombi"; Mswati III enthroned 25 April 1986; "the introduction of the current Swaziland constitution in 2005"; "Eswatini is an absolute monarchy with '
         'constitutional provisions and Swazi law and Custom"; the king "appoints the prime minister"; "Political parties were banned by the constitution promulgated '
         'on 13 October 1978"; prime ministers Makhosini Dlamini 16 May 1967 – 31 March 1976 and twelve holders to Russell Dlamini (from 4 November 2023); area '
         '17,364 km², the 2023 estimate 1,236,126; UN series 1950–2010; the flag adopted on 6 October 1968 (first hoisted 25 April 1967, registered 30 October 1967).'),
    WSS=('worldstatesmen_eswatini_g16b8', 'WorldStatesmen, "Eswatini (Swaziland)" (Swaziland.html), read 2026-11-30 (S343)', 'https://www.worldstatesmen.org/Swaziland.html',
         '"10 Dec 1894 A convention between the U.K. and Transvaal ... turning Swaziland into a Transvaal protectorate"; "21 Feb 1895 - Jun 1902 Protectorate of South '
         'African Republic"; "6 Jul 1902 - 25 Apr 1967 Protection and administration transferred to the monarch of the U.K. ... (by order-in-council effective 7 Aug '
         '1903)"; "25 Apr 1967 Autonomy granted (Protected State of Swaziland)"; "6 Sep 1968 Independence (Kingdom of Swaziland)"; "19 Apr 2018 Kingdom of Eswatini"; '
         'kings Sobhuza II 25 Apr 1967 – 21 Aug 1982, Queen Dzeliwe (regent) 21 Aug 1982 – 9 Aug 1983, Prince Sozisa ("Authorized Person") 9–18 Aug 1983, Queen '
         'Ntombi (regent) 18 Aug 1983 – 25 Apr 1986, Mswati III from 25 Apr 1986; prime ministers Makhosini Dlamini 16 May 1967 – 17 Mar 1976 (INM; 1973 none) and '
         'the later holders with acting holders; constitution of 8 Feb 2006; Royal and Legislative capital Lobamba.'),
    SZX=('eswatini_independent_g16b8', 'Eswatini independent sources: University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Swaziland '
         '(1968–present)"; ICJ, the King\'s Proclamation of 12 April 1973 (text); Maseko, *African Human Rights Law Journal* 8 (2008); Government of Eswatini '
         'statements (July–August 2026); Rio Times (October 2026) (search extracts, 2026-11-30)', 'https://uca.edu/politicalscience/dadm-project/sub-saharan-africa-region/swaziland-1968-present',
         '"On April 12, 1973, King Sobhuza II declared a state-of-emergency, dissolved the House of Assembly, banned all political parties, and abolished the 1968 '
         'constitution" (UCA); "This Constitution was unlawfully repealed by His Majesty King Sobhuza II on 12 April 1973" (Maseko); "King Mswati III holds executive '
         'authority, Russell Dlamini is prime minister" (Rio Times, October 2026); Russell Dlamini prime minister in August 2026 (government statement).'),
    NAW=('enwiki_namibia_g16b8', 'English Wikipedia, "Namibia", "President of Namibia", "Prime Minister of Namibia", "Politics of Namibia", "Demographics of '
         'Namibia" (UN table), "Flag of Namibia" (built-in browser, through the API, S343)', 'https://en.wikipedia.org/wiki/Namibia',
         'Independence 21 March 1990; presidents Nujoma 21 March 1990 – 21 March 2005, Pohamba to 21 March 2015, Geingob 21 March 2015 – 4 February 2024 (died), '
         'Mbumba (acting from 25 January 2024) 4 February 2024 – 21 March 2025, Nandi-Ndaitwah from 21 March 2025 (58.07% in 2024); prime ministers Geingob 1990–2002, '
         'Gurirab, Angula, Geingob, Kuugongelwa-Amadhila 2015–2025, Ngurare from 21 March 2025; "a semi-presidential representative democratic republic, whereby '
         'the President of Namibia is both head of state and head of government"; area 825,615 km²; the census of 2023 3,022,401 (the infobox labels it 2025); '
         'UN annual series 1950–2017.'),
    WSN=('worldstatesmen_namibia_g16b8', 'WorldStatesmen, "Namibia" (Namibia.htm), read 2026-11-30 (S343)', 'https://www.worldstatesmen.org/Namibia.htm',
         '"21 Mar 1990 Independence from South Africa (Republic of Namibia)"; "1 Mar 1994 Walvis Bay" transferred; presidents Nujoma 21 Mar 1990 – 21 Mar 2005, '
         'Pohamba 21 Mar 2005 – 21 Mar 2015, Geingob 21 Mar 2015 – 4 Feb 2024, Mbumba 24 Jan 2024 – 21 Mar 2025 "(acting for Geingob to 4 Feb 2024, then interim)", '
         'Nandi-Ndaitwah from 21 Mar 2025.'),
    NAX=('namibia_independent_g16b8', 'Namibia independent sources: the Constitution of the Republic of Namibia (UN mission text, arts. 27, 32, 35, 36); '
         'Commonwealth Governance, "Constitution of Namibia"; NAMPA and The Namibian (2026) (search extracts, 2026-11-30)', 'https://www.un.int/namibia/namibia/chapter-5-president',
         '"The President shall be the Head of State and of the Government and the Commander-in-Chief of the Defence Force" (art. 27); the President appoints "the '
         'Prime Minister" (art. 32); "The Prime Minister shall be the leader of Government business in Parliament, shall co-ordinate the work of the Cabinet and '
         'shall advise and assist the President" (art. 36); "Status: Republic with executive President" (Commonwealth Governance); Nandi-Ndaitwah president and '
         'Ngurare prime minister in September 2026 (NAMPA).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms (3 Wikidata requests)
d.add_term('places', source=ZAW, id='place.cape_town', en='Cape Town', zh='开普敦', note_en='The seat of Parliament of the Union and the Republic of South Africa (legislative capital)',
           note_zh='南非联邦与南非共和国议会所在地（立法首都）', modern_en='Cape Town', modern_zh='开普敦', country='ZAF')
d.request_wikidata('places', 'place.cape_town', 'Cape Town')
d.add_term('places', source=SZW, id='place.lobamba', en='Lobamba', zh='洛班巴', note_en='The royal and legislative capital of Eswatini, seat of the Ndlovukati and of Parliament',
           note_zh='埃斯瓦蒂尼之王室与立法首都，太后与议会所在地', modern_en='Lobamba', modern_zh='洛班巴', country='SWZ')
d.request_wikidata('places', 'place.lobamba', 'Lobamba')
d.add_term('titles', source=X2(LSW, WSL), id='title.chairman_military_council_lesotho', en='Chairman of the Military Council', zh='军事委员会主席',
           note_en='Head of the Lesotho junta of 1986–1993, on whose advice the king exercised executive and legislative power', note_zh='1986—1993年莱索托军政府首脑，国王依其建议行使行政与立法权', gender='n')

SRC = {UNI: X2(W, ZAW, WSA, ZAX), RSA: X2(W, ZAW, WSA, ZAX), LSO: X2(W, LSW, WSL, LSX), BWA: X2(W, BWW, WSB, BWX), SWZ: X2(W, SZW, WSS, SZX),
       NAM: X2(W, NAW, WSN, NAX)}
HSRC = X2(W, HLW, WSH, HLX)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
ALL = [UNI, RSA, LSO, BWA, SWZ, NAM]
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(UNI, source=SRC[UNI], enwiki='Union of South Africa', wikidata='Q193619')
SP(UNI, 1, 1931, 1961, XA, XA, CT,
   'The Union of South Africa from the Statute of Westminster (in force 11 December 1931; confirmed by the Status of the Union Act, in force 22 August 1934), '
   'when the dominion\'s legislation ceased to depend on the British Parliament (I2 v1.22 T1, S62): the Cape, Natal, Transvaal and Orange Free State provinces, '
   'with South West Africa held under a League mandate (A0798) and the Prince Edward Islands annexed in 1947–1948. Nominal start: 1910 (the self-governing '
   'dominion uniting the four colonies on 31 May 1910; the dominion of 1910–1931 is an administration, A0800). A Commonwealth realm with a governor-general and '
   'a prime minister answerable to a parliament elected by white voters (and, in the Cape, by Coloured and to 1936 African voters on a qualified franchise). '
   'Phases follow the governments (A.3): Hertzog\'s governments and the Fusion of 1934; Smuts\'s wartime government; and the National Party\'s apartheid '
   'governments from 1948. Ends with the republic (31 May 1961, R1), which continued the same state as P01181; no later end of the Union is recorded.',
   '南非联邦，自《威斯敏斯特法》生效（1931年12月11日；1934年8月22日生效之《联邦地位法》确认）自治领立法不再依赖英国议会起（I2 v1.22 T1，S62）：开普、纳塔尔、德兰士瓦与奥兰治自由邦四省，'
   '并依国际联盟委任统治西南非洲（A0798），1947—1948年兼并爱德华王子群岛。名义起始：1910年（1910年5月31日联合四殖民地之自治领；1910—1931年之自治领为治理区，A0800）。英联邦王国，设总督，'
   '总理对由白人选民（开普另有依资格选举权之有色人种选民，及至1936年之非洲人选民）选出之议会负责。阶段依政府划分（A.3）：赫尔佐格政府与1934年之融合；史末资之战时政府；1948年起国民党之'
   '种族隔离政府。止于共和（1961年5月31日，R1），同一国家延续为P01181；不另记联邦其后之终止。')
d.set_polity(RSA, source=SRC[RSA], enwiki='South Africa', wikidata='Q258')
SP(RSA, 1, 1961, '', XA, '', CT,
   'The Republic of South Africa from 31 May 1961 (R1), after the whites-only referendum of 5 October 1960, outside the Commonwealth until 1994. The stored start '
   'is the republic (no earlier start is claimed: the Union is P01058). Phases follow the government type and the heads of government (A.3): Verwoerd\'s and '
   'Vorster\'s parliamentary republic under a ceremonial state president; P. W. Botha\'s premiership; the executive state presidency of the constitution of 1983 '
   '(in force 3 September 1984) with the tricameral parliament and the states of emergency; de Klerk\'s negotiated transition from the unbanning of 2 February '
   '1990; and, from the interim constitution (27 April 1994) and the constitution of 1996, the presidents elected by the National Assembly: Mandela\'s Government '
   'of National Unity, Mbeki, Motlanthe and Zuma, Ramaphosa, and the second Government of National Unity after the election of 29 May 2024. The four homelands '
   'that South Africa declared independent (Transkei 1976, Bophuthatswana 1977, Venda 1979, Ciskei 1981) fail I2 T3 throughout and are recorded `i2_t3` '
   '(X1516–X1519; S335 R4 a): their territory and people count to nobody from the declarations to their re-incorporation (27 April 1994, §7b). South West '
   'Africa counts with the Republic to Namibia\'s independence (21 March 1990, A0798). The state continues, so no end is recorded.',
   '南非共和国，自1960年10月5日仅限白人之公投后于1961年5月31日成立（R1），至1994年不在英联邦内。所存起始即共和（未有更早之起始：联邦为P01058）。阶段依政体与政府首脑划分（A.3）：'
   '礼仪性国家总统之下维沃尔德与福斯特之议会共和国；P. W. 博塔之总理任期；1983年宪法（1984年9月3日生效）之行政国家总统制，三院制议会与紧急状态；自1990年2月2日解禁起德克勒克之谈判过渡；'
   '以及自临时宪法（1994年4月27日）与1996年宪法起由国民议会选出之总统：曼德拉之民族团结政府，姆贝基、莫特兰特与祖马，拉马福萨，及2024年5月29日选举后之第二次民族团结政府。南非宣布独立之四个'
   '黑人家园（特兰斯凯1976年、博普塔茨瓦纳1977年、文达1979年、西斯凯1981年）始终不合I2 T3，记为`i2_t3`（X1516—X1519；S335 R4 a）：自宣布至重新并入（1994年4月27日）其领土与人口不计入任何'
   '政体（§7b）。西南非洲至纳米比亚独立（1990年3月21日，A0798）计入共和国。国家延续，故未记终止。')
d.set_polity(LSO, source=SRC[LSO], enwiki='Lesotho', wikidata='Q1013')
SP(LSO, 1, 1966, '', XA, '', CT,
   'The Kingdom of Lesotho from independence (4 October 1966), when Basutoland ended (A0785), under Moshoeshoe II with Leabua Jonathan as prime minister. Nominal '
   'start: none (the descendants of Moshoeshoe I reigned under the British as paramount chiefs, but the kingdom of c. 1822–1868 is P02386 and its restoration after '
   '98 years is a new polity, §3.3; linked by `restoration_of`). Phases follow the government type (A.3; D3 a): Jonathan\'s constitutional government; his rule '
   'after he annulled the election of January 1970; the Military Council from the coup of 20 January 1986; the constitution of 1993 and the BCP and LCD governments of '
   'Ntsu Mokhehle, with the king\'s suspension of the government in August–September 1994; Mosisili\'s LCD governments and the SADC intervention of 1998–1999; '
   'the coalition governments from 2012; and Matekane\'s from 2022. The state continues, so no end is recorded.',
   '莱索托王国，自独立（1966年10月4日）巴苏陀兰结束（A0785）起，由莫舒舒二世在位，利阿布亚·乔纳森任首相。名义起始：无（莫舒舒一世之后裔于英国治下以最高酋长在位，然约1822—1868年之王国为'
   'P02386，相隔98年之复立为新政体，§3.3；以`restoration_of`相连）。阶段依政体划分（A.3；D3 a）：乔纳森之宪政政府；1970年1月宣布选举无效后其统治；1986年1月20日政变后之军事委员会；1993年宪法与'
   '恩楚·莫赫莱之巴苏陀兰大会党及莱索托民主大会政府，期间国王于1994年8—9月中止政府；莫西西利之莱索托民主大会政府与1998—1999年南共体干预；2012年起之联合政府；以及2022年起马特卡内之政府。'
   '国家延续，故未记终止。')
d.set_polity(BWA, source=SRC[BWA], enwiki='Botswana', wikidata='Q963')
SP(BWA, 1, 1966, '', XA, '', CT,
   'The Republic of Botswana from independence (30 September 1966), when the Bechuanaland Protectorate ended (A0787), with Seretse Khama as president. The stored '
   'start is independence (no earlier start is claimed: the Ngwato and Tawana kingdoms are P02389 and P02390). A presidential republic whose president, head of '
   'state and government, is elected by the National Assembly (A.3: president only, as Nauru). Phases follow the presidencies: Seretse Khama; Masire; Mogae and '
   'Ian Khama, each succeeding as vice-president; Masisi; and Boko, the first president not of the Botswana Democratic Party, after the election of 30 October '
   '2024. The state continues, so no end is recorded.',
   '博茨瓦纳共和国，自独立（1966年9月30日）贝专纳保护地结束（A0787）起，塞雷茨·卡马任总统。所存起始即独立（未有更早之起始：恩瓦托与塔瓦纳王国为P02389与P02390）。总统兼国家元首与政府首脑、'
   '由国民议会选出之总统制共和国（A.3：仅录总统，同瑙鲁）。阶段依总统任期划分：塞雷茨·卡马；马西雷；以副总统继任之莫哈埃与伊恩·卡马；马西西；以及2024年10月30日选举后首位非博茨瓦纳民主党出身之'
   '总统博科。国家延续，故未记终止。')
d.set_polity(SWZ, source=SRC[SWZ], enwiki='Eswatini', wikidata='Q1050')
SP(SWZ, 1, 1968, '', XA, '', CT,
   'The Kingdom of Swaziland from independence (6 September 1968), when the British protectorate ended (A0802), under Sobhuza II; the Kingdom of Eswatini from 19 '
   'April 2018. Nominal start: none (the Dlamini kings reigned on under the South African Republic and the British as Ngwenyama and paramount chiefs, but the kingdom '
   'of c. 1745–1895 is P02381 and its restoration after 73 years is a new polity, §3.3; linked by `restoration_of`). Phases follow the government type (A.3; D1 a): '
   'the independence constitution with Prince Makhosini Dlamini as prime minister; Sobhuza\'s rule by decree after his proclamation of 12 April 1973; the regencies '
   'of Dzeliwe and Ntfombi (1982–1986); Mswati III\'s reign to the constitution of 2005 (in force 8 February 2006); and his reign under it, with parties still '
   'barred and the unrest of 2021. The state continues, so no end is recorded.',
   '斯威士兰王国，自独立（1968年9月6日）英国保护结束（A0802）起，由索布扎二世在位；2018年4月19日起称埃斯瓦蒂尼王国。名义起始：无（德拉米尼诸王于南非共和国与英国治下以恩圭尼亚马及最高酋长'
   '在位，然约1745—1895年之王国为P02381，相隔73年之复立为新政体，§3.3；以`restoration_of`相连）。阶段依政体划分（A.3；D1 a）：独立宪法，马科西尼·德拉米尼亲王任首相；1973年4月12日宣告后'
   '索布扎之法令统治；泽利韦与恩特芳比之摄政（1982—1986年）；姆斯瓦蒂三世至2005年宪法（2006年2月8日生效）之统治；以及其后之统治，政党仍受禁止，2021年发生动乱。国家延续，故未记终止。')
d.set_polity(NAM, source=SRC[NAM], enwiki='Namibia', wikidata='Q1030')
SP(NAM, 1, 1990, '', XA, '', CT,
   'The Republic of Namibia from independence (21 March 1990) under UN Security Council Resolution 435, when South African rule over South West Africa ended (A0798), '
   'with Sam Nujoma as president; Walvis Bay and the Penguin Islands transferred on 1 March 1994 (A0799). The stored start is independence (no earlier start is claimed: '
   'the captaincies and Ovambo kingdoms are P02399–P02409). The president is "Head of State and of the Government" and appoints the prime minister (art. 27, 32; D2 a: '
   'president only). Phases follow the presidencies under SWAPO: Nujoma; Pohamba; Geingob, who died in office (4 February 2024), and Mbumba\'s interim; and '
   'Nandi-Ndaitwah from 21 March 2025. The state continues, so no end is recorded.',
   '纳米比亚共和国，自依联合国安理会第435号决议独立（1990年3月21日）南非对西南非洲之统治结束（A0798）起，萨姆·努乔马任总统；鲸湾与企鹅群岛于1994年3月1日移交（A0799）。所存起始即独立'
   '（未有更早之起始：诸首领国与奥万博王国为P02399—P02409）。总统为“国家元首与政府首脑”并任命总理（第27、32条；D2 a：仅录总统）。阶段依西南非洲人民组织之总统任期划分：努乔马；波汉巴；'
   '卒于任上（2024年2月4日）之根哥布与姆本巴之过渡；以及2025年3月21日起南迪-恩代特瓦。国家延续，故未记终止。')

PH = {}
PH[UNI] = d.rephase(UNI, [
    P(1931, 1939, 'Hertzog\'s governments and the Fusion', '赫尔佐格政府与融合',
      'From the Statute of Westminster (11 December 1931): Hertzog\'s National Party government, its coalition with Smuts\'s South African Party (1933) and their fusion '
      'into the United Party (5 December 1934), the Status of the Union Act (1934), the removal of the Cape African voters from the common roll (1936), until Hertzog '
      'lost the vote on neutrality and resigned (5 September 1939).',
      '自《威斯敏斯特法》生效（1931年12月11日）起：赫尔佐格之国民党政府，其与史末资之南非党联合（1933年）并融合为统一党（1934年12月5日），《联邦地位法》（1934年），开普非洲人选民被移出共同选民名册'
      '（1936年），至赫尔佐格于中立问题表决失利而辞职（1939年9月5日）止。', short=('the governments of one prime minister, from the Statute of Westminster to the war', '一位总理之政府，自《威斯敏斯特法》至大战')),
    P(1939, 1948, 'Smuts\'s wartime government', '史末资之战时政府',
      'From Smuts\'s appointment and the declaration of war on Germany (6 September 1939): South African forces in East Africa, North Africa and Italy, the Ossewabrandwag, '
      'the founding of the United Nations, the Fagan report, until the National Party won the election of 26 May 1948 (Malan sworn in 4 June 1948).',
      '自史末资获任命与对德宣战（1939年9月6日）起：南非军队于东非、北非与意大利作战，牛车哨兵团，联合国之创立，法根报告，至国民党赢得1948年5月26日选举（马兰于1948年6月4日就职）止。',
      short=('the war and post-war government of one prime minister', '一位总理之战时与战后政府')),
    P(1948, 1961, 'National Party rule and apartheid', '国民党统治与种族隔离',
      'From Malan\'s government (4 June 1948): the apartheid laws (Population Registration and Group Areas Acts, 1950), the Defiance Campaign (1952), the removal of the '
      'Coloured voters (1956), the Freedom Charter and the Treason Trial, Strijdom and Verwoerd, the Sharpeville massacre (21 March 1960) and the banning of the ANC and '
      'PAC, the referendum of 5 October 1960, until the republic (31 May 1961).',
      '自马兰政府（1948年6月4日）起：种族隔离诸法（1950年《人口登记法》与《集团住区法》），蔑视运动（1952年），移除有色人种选民（1956年），《自由宪章》与叛国罪审判，斯特赖登与维沃尔德，'
      '沙佩维尔屠杀（1960年3月21日）与查禁非国大及泛非大，1960年10月5日公投，至共和（1961年5月31日）止。')],
    source=SRC[UNI], reason='S343: three phases by government')
PH[RSA] = d.rephase(RSA, [
    P(1961, 1966, 'Verwoerd\'s republic', '维沃尔德之共和国',
      'From the republic (31 May 1961) and its departure from the Commonwealth: Umkhonto we Sizwe\'s sabotage campaign, the Rivonia trial (1963–1964), the Transkei\'s '
      'self-government (1963), until Verwoerd was assassinated in Parliament (6 September 1966).',
      '自共和（1961年5月31日）及退出英联邦起：民族之矛之破坏行动，里沃尼亚审判（1963—1964年），特兰斯凯自治（1963年），至维沃尔德于议会遇刺（1966年9月6日）止。',
      short=('one prime minister\'s republic, from the republic to his assassination', '一位总理之共和国，自共和至其遇刺')),
    P(1966, 1978, 'Vorster\'s governments', '福斯特之政府',
      'From Vorster\'s premiership (13 September 1966): the Border War in South West Africa and Angola (from 1966; Operation Savannah, 1975–1976), détente, the Soweto '
      'uprising (16 June 1976), the death of Steve Biko (1977), Transkei and Bophuthatswana declared independent (1976, 1977), until the Information Scandal forced his '
      'resignation (28 September 1978).',
      '自福斯特任总理（1966年9月13日）起：西南非洲与安哥拉之边境战争（1966年起；1975—1976年萨凡纳行动），缓和政策，索韦托起义（1976年6月16日），史蒂夫·比科之死（1977年），特兰斯凯与博普塔茨瓦纳'
      '被宣布独立（1976、1977年），至新闻部丑闻迫其辞职（1978年9月28日）止。'),
    P(1978, 1984, 'P. W. Botha\'s premiership', 'P. W. 博塔之总理任期',
      'From Botha\'s premiership (28 September 1978): the "total strategy", the legalising of black trade unions (1979), Venda and Ciskei declared independent (1979, 1981), '
      'raids on the neighbouring states, the referendum of 2 November 1983 on the new constitution, until the office of prime minister was abolished (14 September 1984).',
      '自博塔任总理（1978年9月28日）起：“总体战略”，黑人工会合法化（1979年），文达与西斯凯被宣布独立（1979、1981年），袭击邻国，1983年11月2日新宪法公投，至总理一职废除（1984年9月14日）止。',
      short=('one prime minister\'s government, to the abolition of the office', '一位总理之政府，至该职位废除')),
    P(1984, 1989, 'Botha\'s executive state presidency', '博塔之行政国家总统任期',
      'From the constitution of 1983 (in force 3 September 1984): the executive state president and the tricameral parliament excluding the black majority, the '
      'Vaal uprising and the United Democratic Front, the states of emergency (July 1985; nationwide June 1986), sanctions (1986), Cuito Cuanavale and the New York '
      'accords (1988), Botha\'s stroke (January 1989), until he resigned (14 August 1989).',
      '自1983年宪法（1984年9月3日生效）起：行政国家总统与排除黑人多数之三院制议会，瓦尔起义与联合民主阵线，紧急状态（1985年7月；1986年6月全国），制裁（1986年），奎托夸纳瓦莱与纽约协议（1988年），'
      '博塔中风（1989年1月），至其辞职（1989年8月14日）止。', short=('the executive presidency of one state president', '一位国家总统之行政总统任期')),
    P(1989, 1994, 'De Klerk and the negotiated transition', '德克勒克与谈判过渡',
      'From de Klerk\'s acting state presidency (14 August 1989): the unbanning of the ANC, PAC and SACP (2 February 1990), Mandela\'s release (11 February 1990), '
      'Namibia\'s independence, the repeal of the apartheid laws (1991), the whites-only referendum of 17 March 1992, CODESA and the Multi-Party Negotiating Forum, '
      'the violence in Natal and on the Reef, the interim constitution and the elections of 26–29 April 1994, until Mandela\'s inauguration (10 May 1994).',
      '自德克勒克代理国家总统（1989年8月14日）起：解禁非国大、泛非大与南非共产党（1990年2月2日），曼德拉获释（1990年2月11日），纳米比亚独立，废除种族隔离诸法（1991年），1992年3月17日仅限白人之公投，'
      '民主南非大会与多党谈判论坛，纳塔尔与里夫之暴力，临时宪法与1994年4月26—29日选举，至曼德拉就职（1994年5月10日）止。', short=('the transition under one state president', '一位国家总统治下之过渡')),
    P(1994, 1999, 'Mandela\'s Government of National Unity', '曼德拉之民族团结政府',
      'From Mandela\'s inauguration (10 May 1994) under the interim constitution: the Government of National Unity of the ANC, National Party (to 1996) and IFP, the '
      'Reconstruction and Development Programme, the Truth and Reconciliation Commission, the constitution of 1996 (in force 4 February 1997), until Mbeki\'s '
      'inauguration (16 June 1999).',
      '自曼德拉依临时宪法就职（1994年5月10日）起：非国大、国民党（至1996年）与因卡塔自由党之民族团结政府，重建与发展计划，真相与和解委员会，1996年宪法（1997年2月4日生效），至姆贝基就职'
      '（1999年6月16日）止。', short=('one president\'s term', '一位总统之任期')),
    P(1999, 2008, 'Mbeki\'s presidency', '姆贝基之总统任期',
      'From Mbeki\'s inauguration (16 June 1999): GEAR and growth, the arms deal, AIDS denialism, the dismissal of Deputy President Zuma (2005), the Polokwane conference '
      '(December 2007), the xenophobic riots (May 2008), until the ANC recalled him (resigned 24 September 2008).',
      '自姆贝基就职（1999年6月16日）起：增长、就业与再分配战略及经济增长，军购案，否认艾滋病，罢免副总统祖马（2005年），波罗克瓦尼大会（2007年12月），排外骚乱（2008年5月），至非国大召回之'
      '（2008年9月24日辞职）止。', short=('one president\'s terms, ended by his recall', '一位总统之任期，以其被召回告终')),
    P(2008, 2018, 'Motlanthe and Zuma', '莫特兰特与祖马',
      'From Motlanthe\'s election by the National Assembly (25 September 2008) and Zuma\'s presidency (9 May 2009): the World Cup (2010), the Marikana massacre (2012), '
      'Nkandla and state capture, until Zuma resigned under threat of a no-confidence vote (14 February 2018).',
      '自莫特兰特经国民议会选出（2008年9月25日）与祖马之总统任期（2009年5月9日）起：世界杯（2010年），马里卡纳屠杀（2012年），恩坎德拉与国家俘获，至祖马于不信任投票威胁下辞职（2018年2月14日）止。'),
    P(2018, 2024, 'Ramaphosa\'s ANC government', '拉马福萨之非国大政府',
      'From Ramaphosa\'s election (15 February 2018): the Zondo commission, COVID-19 and the lockdown, the July 2021 unrest, load-shedding and the Phala Phala affair, until '
      'the ANC lost its majority in the election of 29 May 2024.',
      '自拉马福萨当选（2018年2月15日）起：宗多委员会，新冠疫情与封锁，2021年7月骚乱，限电与法拉法拉事件，至非国大于2024年5月29日选举中失去多数止。',
      short=('one president\'s ANC majority government', '一位总统之非国大多数政府')),
    P(2024, '', 'The second Government of National Unity', '第二次民族团结政府',
      'From the election of 29 May 2024: Ramaphosa re-elected by the National Assembly (14 June 2024) at the head of a coalition of the ANC, the Democratic Alliance, the '
      'IFP, the Patriotic Alliance and others; the local elections of 4 November 2026, the ANC\'s worst result, and its debate on the coalition (November 2026).',
      '自2024年5月29日选举起：拉马福萨经国民议会再度当选（2024年6月14日），领导非国大、民主联盟、因卡塔自由党、爱国联盟等组成之联合政府；2026年11月4日地方选举为非国大最差成绩，其就联合政府展开辩论'
      '（2026年11月）。', short=('the coalition since the election of 2024', '2024年选举以来之联合政府'))],
    source=SRC[RSA], reason='S343: ten phases by government type and head of government')
PH[LSO] = d.rephase(LSO, [
    P(1966, 1970, 'Jonathan\'s constitutional government', '乔纳森之宪政政府',
      'From independence (4 October 1966): the Westminster constitution with Moshoeshoe II a constitutional king and Jonathan\'s BNP government, the clash at Thaba Bosiu '
      '(27 December 1966) and the king\'s undertaking to keep out of politics, until the election of 27 January 1970.',
      '自独立（1966年10月4日）起：威斯敏斯特式宪法，莫舒舒二世为立宪君主，乔纳森之巴索托国民党政府，塔巴博修冲突（1966年12月27日）及国王承诺不干政，至1970年1月27日选举止。',
      short=('the constitutional years before the annulled election', '选举被宣布无效前之宪政年代')),
    P(1970, 1986, 'Jonathan\'s rule after the annulled election', '选举被宣布无效后乔纳森之统治',
      'From the annulment of the election and the state of emergency (30–31 January 1970; D3 a): the constitution suspended, the king abroad (March–December 1970), the '
      'BCP leaders detained, the appointed Interim National Assembly (1973), the Lesotho Liberation Army\'s insurgency, the South African raid on Maseru (December 1982) '
      'and blockade, until the coup of 20 January 1986.',
      '自宣布选举无效与紧急状态（1970年1月30—31日；D3 a）起：中止宪法，国王出国（1970年3—12月），拘押巴苏陀兰大会党领导人，委任之临时国民议会（1973年），莱索托解放军之叛乱，南非突袭马塞卢'
      '（1982年12月）与封锁，至1986年1月20日政变止。'),
    P(1986, 1993, 'The Military Council', '军事委员会',
      'From the coup of 20 January 1986: the Military Council under Lekhanya, with executive and legislative power vested in the king on its advice, the expulsion of ANC '
      'refugees, Moshoeshoe II stripped of his powers (February 1990), exiled and deposed (November 1990) in favour of Letsie III, Ramaema\'s coup within the council '
      '(30 April 1991), until the election of 27 March 1993 and the new constitution.',
      '自1986年1月20日政变起：莱卡尼亚领导之军事委员会，行政与立法权依其建议归于国王，驱逐非国大难民，莫舒舒二世被剥夺权力（1990年2月）、流亡并被废黜（1990年11月）而由莱齐三世继位，委员会内部拉马埃马之'
      '政变（1991年4月30日），至1993年3月27日选举与新宪法止。', short=('the junta between two coups and the elections', '两次政变与选举之间之军政府')),
    P(1993, 1998, 'Mokhehle\'s BCP and LCD governments', '莫赫莱之巴苏陀兰大会党与莱索托民主大会政府',
      'From the constitution of 1993 and Mokhehle\'s government (2 April 1993), the BCP holding every elected seat: the army and police mutinies (1994), the king\'s '
      'suspension of the government (17 August – 14 September 1994), Moshoeshoe II\'s restoration (January 1995) and death (January 1996), Mokhehle\'s break from the BCP '
      'to form the LCD (June 1997), until his retirement after the election of 23 May 1998.',
      '自1993年宪法与莫赫莱政府（1993年4月2日）起，巴苏陀兰大会党囊括全部民选议席：军警哗变（1994年），国王中止政府（1994年8月17日—9月14日），莫舒舒二世复位（1995年1月）与去世（1996年1月），'
      '莫赫莱脱离巴苏陀兰大会党另组莱索托民主大会（1997年6月），至1998年5月23日选举后其退休止。', short=('one prime minister\'s governments under the new constitution', '新宪法下一位首相之政府')),
    P(1998, 2012, 'Mosisili\'s LCD governments and the SADC intervention', '莫西西利之莱索托民主大会政府与南共体干预',
      'From Mosisili\'s government (29 May 1998): the protests and army mutiny after the election, the South African and Botswanan intervention (22 September 1998 – May '
      '1999) and the burning of Maseru, the mixed-member electoral system (2002), the floor-crossings that formed the Democratic Congress (2012), until the election of '
      '26 May 2012.',
      '自莫西西利政府（1998年5月29日）起：选举后之抗议与军队哗变，南非与博茨瓦纳之干预（1998年9月22日—1999年5月）与马塞卢被焚，混合选举制（2002年），议员倒戈组成民主大会（2012年），至2012年5月26日选举止。'),
    P(2012, 2022, 'The coalition governments', '联合政府',
      'From Thabane\'s coalition (8 June 2012): the attempted coup of 30 August 2014 and SADC mediation, Mosisili\'s second coalition (2015–2017), Thabane\'s return, '
      'the murders of army commanders (2015, 2017), Thabane\'s resignation over his wife\'s murder (May 2020) and Majoro\'s government, until the election of 7 October 2022.',
      '自塔巴内之联合政府（2012年6月8日）起：2014年8月30日政变未遂与南共体调解，莫西西利第二次联合政府（2015—2017年），塔巴内重任，军队指挥官遇害（2015、2017年），塔巴内因其妻遇害案辞职'
      '（2020年5月）与马约罗政府，至2022年10月7日选举止。'),
    P(2022, '', 'Matekane\'s government', '马特卡内之政府',
      'From Matekane\'s coalition led by his Revolution for Prosperity, formed after the election of 7 October 2022 (sworn in 28 October 2022): the stalled reform '
      'bills and the US tariffs on textiles (2025); in office in November 2026, chair-elect of the SADC Organ on Politics, Defence and Security.',
      '自2022年10月7日选举后由其繁荣革命党领导组成之马特卡内联合政府（2022年10月28日宣誓）起：改革法案受阻与美国对纺织品加征关税（2025年）；2026年11月仍在任，当选南共体政治、防务与安全机构候任主席。',
      short=('the government formed after the election of 2022', '2022年选举后组成之政府'))],
    source=SRC[LSO], reason='S343: seven phases by government type and government')
PH[BWA] = d.rephase(BWA, [
    P(1966, 1980, 'Seretse Khama\'s presidency', '塞雷茨·卡马之总统任期',
      'From independence (30 September 1966): the BDP\'s first governments, the diamond discoveries at Orapa (1967) and Jwaneng (1972) and the Debswana partnership, the '
      'Botswana Defence Force (1977), refuge for Rhodesian and South African exiles, until Khama\'s death (13 July 1980).',
      '自独立（1966年9月30日）起：博茨瓦纳民主党之首届政府，奥拉帕（1967年）与吉瓦能（1972年）发现钻石及德比斯瓦纳合资，博茨瓦纳国防军（1977年），为罗得西亚与南非流亡者提供庇护，至卡马去世'
      '（1980年7月13日）止。'),
    P(1980, 1998, 'Masire\'s presidency', '马西雷之总统任期',
      'From Masire\'s succession (13 July 1980): rapid diamond-led growth, the South African raids on Gaborone (1985–1986), the drought programmes, the founding of SADC in '
      'Gaborone, until he retired (31 March 1998).', '自马西雷继任（1980年7月13日）起：钻石带动之快速增长，南非突袭哈博罗内（1985—1986年），抗旱计划，南共体于哈博罗内创立，至其退休（1998年3月31日）止。'),
    P(1998, 2018, 'Mogae and Ian Khama', '莫哈埃与伊恩·卡马',
      'From Mogae\'s succession (1 April 1998) and Ian Khama\'s (1 April 2008), each the vice-president succeeding to a retiring president: the HIV/AIDS epidemic and the '
      'antiretroviral programme, the relocation of the San from the Central Kalahari, the global financial crisis (2009), until Khama retired (31 March 2018).',
      '自莫哈埃（1998年4月1日）与伊恩·卡马（2008年4月1日）继任起，二人皆以副总统继任退休之总统：艾滋病流行与抗逆转录病毒计划，中卡拉哈里桑人迁移，全球金融危机（2009年），至卡马退休'
      '（2018年3月31日）止。'),
    P(2018, 2024, 'Masisi\'s presidency', '马西西之总统任期',
      'From Masisi\'s succession (1 April 2018): his break with Ian Khama, the BDP\'s re-election (2019), the diamond slump, until the BDP\'s defeat in the election of 30 '
      'October 2024.', '自马西西继任（2018年4月1日）起：与伊恩·卡马决裂，博茨瓦纳民主党连任（2019年），钻石市场低迷，至博茨瓦纳民主党于2024年10月30日选举中落败止。',
      short=('one president\'s term, ended by the BDP\'s defeat', '一位总统之任期，以博茨瓦纳民主党落败告终')),
    P(2024, '', 'Boko\'s UDC government', '博科之民主变革联盟政府',
      'From Boko\'s inauguration (1 November 2024) after the first defeat of the BDP since independence: the diamond downturn, the plan to raise the state\'s stake in De '
      'Beers (2026); in office in November 2026.', '自独立以来博茨瓦纳民主党首次落败后博科就职（2024年11月1日）起：钻石低迷，提高国家于戴比尔斯持股之计划（2026年）；2026年11月仍在任。',
      short=('the first government not of the BDP', '首个非博茨瓦纳民主党政府'))],
    source=SRC[BWA], reason='S343: five phases by presidency')
PH[SWZ] = d.rephase(SWZ, [
    P(1968, 1973, 'The independence constitution', '独立宪法',
      'From independence (6 September 1968): the Westminster constitution, Sobhuza II king and Prince Makhosini Dlamini\'s Imbokodvo National Movement government, until '
      'the opposition NNLC won three seats in the election of May 1972 and the courts upheld its member\'s citizenship.',
      '自独立（1968年9月6日）起：威斯敏斯特式宪法，索布扎二世为国王，马科西尼·德拉米尼亲王之因博科德沃民族运动政府，至反对派恩瓜内民族解放大会于1972年5月选举中获三席、法院确认其议员之公民身份止。',
      short=('the five years of the independence constitution', '独立宪法之五年')),
    P(1973, 1982, 'Sobhuza\'s rule by decree', '索布扎之法令统治',
      'From the king\'s proclamation of 12 April 1973 (D1 a): the constitution repealed, Parliament dissolved, parties banned and a state of emergency; rule by decree and '
      'King\'s Orders-in-Council, the Umbutfo Swaziland Defence Force, the tinkhundla parliament of 1978–1979, the land deal with South Africa, until Sobhuza\'s death '
      '(21 August 1982).', '自国王1973年4月12日宣告（D1 a）起：废除宪法，解散议会，禁止政党，实行紧急状态；以法令与国王枢密令统治，乌姆布图斯威士兰国防军，1978—1979年之廷昆德拉议会，与南非之领土交易，'
      '至索布扎去世（1982年8月21日）止。', short=('the late reign of one king, by decree', '一位国王之晚年，以法令统治')),
    P(1982, 1986, 'The regency', '摄政',
      'From Sobhuza\'s death (21 August 1982): Queen Regent Dzeliwe, the Liqoqo\'s struggle for power, her removal (August 1983) and Queen Regent Ntfombi, the dismissal '
      'of the Liqoqo leaders (October 1985), until Mswati III\'s coronation (25 April 1986).',
      '自索布扎去世（1982年8月21日）起：摄政太后泽利韦，利科科之争权，其被撤换（1983年8月）与摄政太后恩特芳比，罢黜利科科领导人（1985年10月），至姆斯瓦蒂三世加冕（1986年4月25日）止。',
      short=('the regency between two kings', '两王之间之摄政')),
    P(1986, 2006, 'Mswati III\'s rule by decree', '姆斯瓦蒂三世之法令统治',
      'From Mswati III\'s coronation (25 April 1986): the Liqoqo abolished, the tinkhundla elections of 1987, 1993, 1998 and 2003, the student and union protests of the '
      '1990s, the HIV/AIDS epidemic, the constitutional review, until the constitution of 2005 took effect (8 February 2006).',
      '自姆斯瓦蒂三世加冕（1986年4月25日）起：废除利科科，1987、1993、1998与2003年廷昆德拉选举，20世纪90年代之学生与工会抗议，艾滋病流行，宪法审查，至2005年宪法生效（2006年2月8日）止。'),
    P(2006, '', 'The constitution of 2005', '2005年宪法',
      'From the constitution of 2005 (in force 8 February 2006): the king\'s executive authority and appointment of the prime minister and cabinet kept, parties still '
      'barred from elections (2008, 2013, 2018, 2023), the renaming as Eswatini (19 April 2018), the unrest and killings of June–July 2021; Russell Dlamini prime '
      'minister in November 2026.', '自2005年宪法（2006年2月8日生效）起：保留国王之行政权及任命首相与内阁之权，政党仍不得参选（2008、2013、2018、2023年），更名埃斯瓦蒂尼（2018年4月19日），2021年6—7月'
      '动乱与杀戮；2026年11月拉塞尔·德拉米尼任首相。')],
    source=SRC[SWZ], reason='S343: five phases by government type and reign')
PH[NAM] = d.rephase(NAM, [
    P(1990, 2005, 'Nujoma\'s presidency', '努乔马之总统任期',
      'From independence (21 March 1990): SWAPO\'s governments under the constitution of 1990, the transfer of Walvis Bay (1994), the amendment allowing Nujoma a third '
      'term (1998), the Caprivi secessionist attack (1999) and the Angolan war on the border, until Pohamba\'s inauguration (21 March 2005).',
      '自独立（1990年3月21日）起：1990年宪法下西南非洲人民组织之政府，鲸湾移交（1994年），允许努乔马第三任期之修宪（1998年），卡普里维分离主义袭击（1999年）与边境之安哥拉战事，至波汉巴就职'
      '（2005年3月21日）止。'),
    P(2005, 2015, 'Pohamba\'s presidency', '波汉巴之总统任期',
      'From Pohamba\'s inauguration (21 March 2005): two terms of SWAPO majorities, the land reform and mining growth, the constitutional amendment of 2014, until '
      'Geingob\'s inauguration (21 March 2015).', '自波汉巴就职（2005年3月21日）起：西南非洲人民组织两届多数，土地改革与采矿增长，2014年修宪，至根哥布就职（2015年3月21日）止。'),
    P(2015, 2025, 'Geingob and Mbumba', '根哥布与姆本巴',
      'From Geingob\'s inauguration (21 March 2015): the Fishrot scandal (2019), SWAPO\'s reduced majority (2019), the green-hydrogen and oil discoveries, Geingob\'s death '
      '(4 February 2024) and Mbumba\'s interim presidency, until Nandi-Ndaitwah\'s inauguration (21 March 2025).',
      '自根哥布就职（2015年3月21日）起：鱼腐丑闻（2019年），西南非洲人民组织多数减少（2019年），绿氢与石油发现，根哥布去世（2024年2月4日）与姆本巴之过渡总统任期，至南迪-恩代特瓦就职（2025年3月21日）止。'),
    P(2025, '', 'Nandi-Ndaitwah\'s presidency', '南迪-恩代特瓦之总统任期',
      'From the inauguration of Netumbo Nandi-Ndaitwah, the first woman president (21 March 2025), after SWAPO\'s 58% in the election of 27 November 2024; in office in '
      'November 2026.', '自首位女总统内图博·南迪-恩代特瓦就职（2025年3月21日）起，此前西南非洲人民组织于2024年11月27日选举中获58%；2026年11月仍在任。',
      short=('the first term of the present president', '现任总统之首个任期'))],
    source=SRC[NAM], reason='S343: four phases by presidency')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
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
PRES, SPRES, PM, PMS, GG, K, Q, QR = ('title.president', 'title.state_president', 'title.prime_minister', 'title.prime_minister_shouxiang', 'title.governor_general',
                                      'title.king', 'title.queen', 'title.queen_regent')
HG, GGR, MON, REG = 'head_of_government', 'governor_general', 'monarch', 'regent'
EP = ''   # an open end (in office)

# --- the Union of South Africa (A.3 Commonwealth realm: monarch + governor-general + prime minister)
for rid, s, e, tit, nen, nzh in [
        ('R019618', 1931, 1936, K, 'King of South Africa from the Statute of Westminster (11 December 1931; the row clipped to the span) to his death (20 January 1936)',
         '自《威斯敏斯特法》生效（1931年12月11日；本行截于跨度）至其去世（1936年1月20日）为南非国王'),
        ('R019625', 1936, 1936, K, '20 January – 10 December 1936; the Union\'s Abdication Act took effect on 10 December, a day before the British act (enwiki "Edward VIII abdication crisis")',
         '1936年1月20日—12月10日；联邦之《逊位法》于12月10日生效，早英国法令一日'),
        ('R019626', 1936, 1952, K, 'From the abdication (10 December 1936 in South African law) to his death (6 February 1952)', '自逊位（依南非法律为1936年12月10日）至其去世（1952年2月6日）'),
        ('R019633', 1952, 1961, Q, 'Queen of South Africa from 6 February 1952 (styled so by the Royal Style and Titles Act, 1953) to the republic (31 May 1961)',
         '1952年2月6日起为南非女王（依1953年《王室称号法》），至共和（1961年5月31日）')]:
    chk(UNI, rid, s, e, CT, nen, nzh, tit, role=MON)
for rid, s, e, act, nen, nzh, ext in [
        ('R019624', 1931, 1937, F, 'Governor-general 26 January 1931 – 5 April 1937 (the row from the span start)', '总督，1931年1月26日—1937年4月5日（本行自跨度起始）',
         dict(alt_name_en='6th Earl of Clarendon', alt_name_zh='第六代克拉伦登伯爵')),
        ('R019627', 1937, 1943, F, 'Governor-general 5 April 1937 to his death (17 July 1943), the first South African-born holder', '总督，1937年4月5日至其去世（1943年7月17日），首位南非出生之总督',
         dict(alt_name_en='Sir Patrick Duncan', alt_name_zh='帕特里克·邓肯爵士')),
        ('R019629', 1943, 1946, T, 'Chief justice, officer administering the government (acting governor-general) 19 July 1943 – 1 January 1946 (WorldStatesmen; not in the enwiki list)',
         '首席大法官，代行政府职务（代理总督），1943年7月19日—1946年1月1日（WorldStatesmen；英文维基名单未列）', {}),
        ('R019630', 1946, 1951, F, 'Governor-general 1 January 1946 – 1 January 1951', '总督，1946年1月1日—1951年1月1日', {}),
        ('R019632', 1951, 1959, F, 'Governor-general 1 January 1951 to his death (25 November 1959)', '总督，1951年1月1日至其去世（1959年11月25日）', {}),
        ('R019636', 1960, 1961, F, 'Governor-general 12 January 1960 (WorldStatesmen; enwiki 11 December 1959, the appointment) – 30 April 1961, when he resigned to stand for '
         'state president (legacy from 1959); L. C. Steyn administered the government 1–31 May 1961 (under a month, not entered)',
         '总督，1960年1月12日（WorldStatesmen；英文维基作1959年12月11日，为任命日）—1961年4月30日，辞职以竞选国家总统（旧表作1959年起）；斯泰恩于1961年5月1—31日代行政府职务（不足一月，不录）', {})]:
    chk(UNI, rid, s, e, CT if act == F else PB, nen, nzh, GG, role=GGR, acting=act, **ext)
add(UNI, 'Lucas Cornelius Steyn', '卢卡斯·科内利厄斯·斯泰恩', 1959, 1960, PB, 'Chief justice, officer administering the government (acting governor-general) 26 November 1959 – 12 '
    'January 1960 after Jansen\'s death (WorldStatesmen; not in the enwiki list)', '首席大法官，詹森去世后代行政府职务（代理总督），1959年11月26日—1960年1月12日（WorldStatesmen；英文维基名单未列）',
    GG, role=GGR, acting=T)
for rid, s, e, nen, nzh, ext in [
        ('R019623', 1931, 1939, 'National Party, United Party from 5 December 1934; prime minister from 30 June 1924 (the row from the span start) to 5 September 1939, '
         'when the House rejected neutrality', '国民党，1934年12月5日起统一党；1924年6月30日起任总理（本行自跨度起始），至1939年9月5日众议院否决中立', dict(alt_name_en='James Barry Munnik Hertzog', alt_name_zh='詹姆斯·巴里·蒙尼克·赫尔佐格')),
        ('R019628', 1939, 1948, 'United Party; prime minister 5 September 1939 – 4 June 1948 (second time)', '统一党；总理，1939年9月5日—1948年6月4日（第二次）', dict(alt_name_en='Jan Christian Smuts', alt_name_zh='扬·克里斯蒂安·史末资')),
        ('R019631', 1948, 1954, 'National Party; prime minister 4 June 1948 – 30 November 1954 (WorldStatesmen to 29 October 1954, then Havenga acting)', '国民党；总理，1948年6月4日—1954年11月30日'
         '（WorldStatesmen作至1954年10月29日，其后哈文加代理）', dict(alt_name_en='Daniel François Malan', alt_name_zh='丹尼尔·弗朗索瓦·马兰')),
        ('R019634', 1954, 1958, 'National Party; prime minister 30 November 1954 to his death (24 August 1958); C. R. Swart acted for ten days (not entered)',
         '国民党；总理，1954年11月30日至其去世（1958年8月24日）；斯瓦特代理十日（不录）', dict(alt_name_en='J. G. Strijdom', alt_name_zh='约翰内斯·赫拉尔杜斯·斯特赖登')),
        ('R019635', 1958, 1961, 'National Party; prime minister from 2 September 1958 (WorldStatesmen 3 September), the row to the republic (31 May 1961; continued in P01181)',
         '国民党；1958年9月2日（WorldStatesmen作9月3日）起任总理，本行至共和（1961年5月31日；续见P01181）', dict(alt_name_en='Hendrik Frensch Verwoerd', alt_name_zh='亨德里克·弗伦施·维沃尔德'))]:
    chk(UNI, rid, s, e, CT, nen, nzh, PM, role=HG, **ext)
add(UNI, 'Nicolaas Havenga', '尼古拉斯·哈文加', 1954, 1954, PB, 'Minister of finance, acting prime minister 29 October – 30 November 1954 during Malan\'s retirement (WorldStatesmen; '
    'just over a month; not in the enwiki list)', '财政部长，马兰退休期间代理总理，1954年10月29日—11月30日（WorldStatesmen；略逾一月；英文维基名单未列）', PM, role=HG, acting=T,
    alt_name_en='Nicolaas Christiaan Havenga', alt_name_zh='尼古拉斯·克里斯蒂安·哈文加')

# --- the Republic of South Africa (A.3 parliamentary republic 1961–1984: state president + prime minister; presidential from 1984: president only)
for rid, s, e, act, cert, nen, nzh, ext in [
        ('R021585', 1961, 1967, F, CT, 'National Party; the first state president, 31 May 1961 – 31 May 1967 (ceremonial)', '国民党；首任国家总统，1961年5月31日—1967年5月31日（礼仪性）', dict(alt_name_en='C. R. Swart', alt_name_zh='C. R. 斯瓦尔特')),
        ('R021587', 1967, 1968, T, CT, 'Acting state president 1 June 1967 – 10 April 1968, after Dönges, elected, fell ill and died without taking office', '代理国家总统，1967年6月1日—1968年4月10日，当选之东格斯患病未就职而卒',
         dict(alt_name_en='Tom Naudé', alt_name_zh='汤姆·瑙德')),
        ('R021588', 1968, 1975, F, CT, 'State president 10 April 1968 – 9 April 1975 (Jan de Klerk acted for ten days, not entered)', '国家总统，1968年4月10日—1975年4月9日（扬·德克勒克代理十日，不录）', dict(alt_name_en='Jim Fouché', alt_name_zh='吉姆·富谢')),
        ('R021589', 1975, 1978, F, CT, 'State president 19 April 1975 to his death (21 August 1978)', '国家总统，1975年4月19日至其去世（1978年8月21日）', dict(alt_name_en='Nicolaas Johannes Diederichs', alt_name_zh='尼古拉斯·约翰内斯·迪德里希斯')),
        ('R021590', 1978, 1978, T, CT, 'Acting state president 21 August (WorldStatesmen 14 August, for the ailing Diederichs) – 10 October 1978', '代理国家总统，1978年8月21日（WorldStatesmen作8月14日，代患病之迪德里希斯）—10月10日', {}),
        ('R021591', 1978, 1979, F, CT, 'State president 10 October 1978 – 4 June 1979, resigned over the Information Scandal', '国家总统，1978年10月10日—1979年6月4日，因新闻部丑闻辞职', dict(alt_name_en='B. J. Vorster', alt_name_zh='B. J. 福斯特')),
        ('R021593', 1979, 1984, F, CT, 'Acting from 4 June, state president 19 June 1979 – 3 September 1984, when the office became executive', '6月4日起代理，1979年6月19日—1984年9月3日任国家总统，至该职位改为行政职',
         {}),
        ('R021594', 1984, 1989, F, CT, 'National Party; the first executive state president, head of state and government under the constitution of 1983, 3 September 1984 (elected 5 '
         'September, sworn in 14 September) – 14 August 1989 (WorldStatesmen 15 August), resigned after his stroke and a cabinet revolt; Heunis acted January–March 1989',
         '国民党；首任行政国家总统，依1983年宪法兼国家元首与政府首脑，1984年9月3日（9月5日当选，9月14日宣誓）—1989年8月14日（WorldStatesmen作8月15日），中风及内阁反对后辞职；1989年1—3月赫尼斯代理',
         dict(alt_name_en='P. W. Botha', alt_name_zh='P. W. 博塔')),
        ('R021595', 1989, 1994, F, CT, 'National Party; acting from 14 August, elected 20 September 1989, executive state president to 10 May 1994', '国民党；8月14日起代理，1989年9月20日当选，至1994年5月10日任行政国家总统',
         dict(alt_name_en='F. W. de Klerk', alt_name_zh='F. W. 德克勒克'))]:
    chk(RSA, rid, s, e, cert, nen, nzh, SPRES, acting=act, **ext)
add(RSA, 'Chris Heunis', '克里斯·赫尼斯', 1989, 1989, CT, 'Minister of constitutional development, acting state president 19 January – 15 March 1989 for P. W. Botha after his stroke',
    '宪政发展部长，P. W. 博塔中风后代理国家总统，1989年1月19日—3月15日', SPRES, acting=T, alt_name_en='Jan Christiaan Heunis', alt_name_zh='扬·克里斯蒂安·赫尼斯')
for rid, s, e, nen, nzh, ext in [
        ('R021584', 1961, 1966, 'National Party; prime minister from 2 September 1958 (P01058), the row from the republic (31 May 1961) to his assassination (6 September 1966); '
         'Dönges acted for a week (not entered)', '国民党；1958年9月2日起任总理（P01058），本行自共和（1961年5月31日）至其遇刺（1966年9月6日）；东格斯代理一周（不录）', dict(alt_name_en='Hendrik Frensch Verwoerd', alt_name_zh='亨德里克·弗伦施·维沃尔德')),
        ('R021586', 1966, 1978, 'National Party; prime minister 13 September 1966 – 2 October 1978 (WorldStatesmen 28 September), resigned', '国民党；总理，1966年9月13日—1978年10月2日（WorldStatesmen作9月28日），辞职',
         dict(alt_name_en='B. J. Vorster', alt_name_zh='B. J. 福斯特')),
        ('R021592', 1978, 1984, 'National Party; prime minister 9 October 1978 (WorldStatesmen 28 September) – 14 September 1984, when the office was abolished and he became '
         'executive state president', '国民党；总理，1978年10月9日（WorldStatesmen作9月28日）—1984年9月14日，该职位废除，其改任行政国家总统', dict(alt_name_en='P. W. Botha', alt_name_zh='P. W. 博塔'))]:
    chk(RSA, rid, s, e, CT, nen, nzh, PM, role=HG, **ext)
for rid, s, e, nen, nzh, ext in [
        ('R021596', 1994, 1999, 'ANC; elected by the National Assembly, president 10 May 1994 – 14 June 1999 (WorldStatesmen 16 June)', '非国大；经国民议会选出，总统，1994年5月10日—1999年6月14日（WorldStatesmen作6月16日）',
         dict(alt_name_en='Nelson Rolihlahla Mandela', alt_name_zh='纳尔逊·罗利赫拉赫拉·曼德拉')),
        ('R021597', 1999, 2008, 'ANC; president 14 (WorldStatesmen 16) June 1999 – 24 September 2008, re-elected 2004, resigned when the ANC recalled him', '非国大；总统，1999年6月14日（WorldStatesmen作16日）—2008年9月24日，'
         '2004年连任，经非国大召回后辞职', dict(alt_name_en='Thabo Mvuyelwa Mbeki', alt_name_zh='塔博·姆武耶卢瓦·姆贝基')),
        ('R021598', 2008, 2009, 'ANC; elected by the National Assembly, president 25 September 2008 – 9 May 2009 (Matsepe-Casaburri acted for hours on 25 September, not entered)',
         '非国大；经国民议会选出，总统，2008年9月25日—2009年5月9日（马采佩-卡萨布里于9月25日代理数小时，不录）', {}),
        ('R021599', 2009, 2018, 'ANC; president 9 May 2009 – 14 February 2018, re-elected 2014, resigned under threat of a no-confidence vote', '非国大；总统，2009年5月9日—2018年2月14日，2014年连任，'
         '于不信任投票威胁下辞职', dict(alt_name_en='Jacob Gedleyihlekisa Zuma', alt_name_zh='雅各布·格德莱伊勒基萨·祖马')),
        ('R021600', 2018, EP, 'ANC; acting from 14 February, elected 15 February 2018, re-elected 2019 and on 14 June 2024 at the head of the Government of National Unity; in '
         'office in November 2026 (news searches)', '非国大；2月14日起代理，2018年2月15日当选，2019年及2024年6月14日连任并领导民族团结政府；2026年11月仍在任（新闻检索）',
         dict(alt_name_en='Matamela Cyril Ramaphosa', alt_name_zh='马塔梅拉·西里尔·拉马福萨'))]:
    chk(RSA, rid, s, e, CT, nen, nzh, PRES)

# --- the Kingdom of Lesotho (A.3 by government type; D3 a)
chk(LSO, 'R021892', 1966, 1990, CT, 'King from independence (4 October 1966); under house arrest and abroad in 1970 (the queen regent from 5 June to 5 December 1970; WorldStatesmen '
    'lists Jonathan as head of state 10 February – 5 June 1970, not entered), stripped of his powers (February 1990), in exile from 10 March and deposed on 6 November 1990 '
    '(first reign)', '自独立（1966年10月4日）起为国王；1970年遭软禁并出国（1970年6月5日至12月5日由太后摄政；WorldStatesmen列乔纳森于1970年2月10日—6月5日为国家元首，不录），被剥夺权力（1990年2月），'
    '3月10日起流亡，1990年11月6日被废黜（第一次在位）', K, role=MON, alt_name_en='Constantine Bereng Seeiso', alt_name_zh='康斯坦丁·贝伦·塞伊索')
chk(LSO, 'R021894', 1990, 1995, CT, 'King 12 November 1990 – 25 January 1995, installed by the Military Council in his father\'s place; staged the suspension of the government '
    '(August–September 1994) and abdicated in his father\'s favour (first reign)', '国王，1990年11月12日—1995年1月25日，由军事委员会扶立以代其父；1994年8—9月主导中止政府，后让位于其父（第一次在位）', K, role=MON)
chk(LSO, 'R021898', 1995, 1996, CT, 'King 25 January 1995 to his death in a car accident (15 January 1996) (second reign; the queen regent for three weeks after, not entered)',
    '国王，1995年1月25日至其车祸身亡（1996年1月15日）（第二次在位；其后太后摄政三周，不录）', K, role=MON, alt_name_en='Constantine Bereng Seeiso', alt_name_zh='康斯坦丁·贝伦·塞伊索')
chk(LSO, 'R021899', 1996, EP, CT, 'King from 7 February 1996 (crowned 31 October 1997); in office in November 2026', '1996年2月7日起为国王（1997年10月31日加冕）；2026年11月仍在位', K, role=MON)
for s, e, nen, nzh in [(1970, 1970, 'Regent 5 June – 5 December 1970 while Moshoeshoe II was abroad (WorldStatesmen; enwiki "Moshoeshoe II": "During the political turmoil of 1970 and 1990 '
                        '... \'Mamohato, acted as regent")', '摄政，1970年6月5日—12月5日，时莫舒舒二世在国外（WorldStatesmen；英文维基“Moshoeshoe II”：1970与1990年政局动荡期间由马莫哈托摄政）'),
                       (1990, 1990, 'Regent 10 March – 12 November 1990 for the exiled Moshoeshoe II, until Letsie III\'s installation (WorldStatesmen; enwiki)', '摄政，1990年3月10日—11月12日，代流亡之莫舒舒二世，'
                        '至莱齐三世即位（WorldStatesmen；英文维基）')]:
    add(LSO, '\'Mamohato', '马莫哈托', s, e, CT, nen, nzh, QR, role=REG, alt_name_en='\'Mamohato Bereng Seeiso', alt_name_zh='马莫哈托·贝伦·塞伊索')
chk(LSO, 'R021891', 1966, 1986, CT, 'BNP; prime minister from 7 July 1965 (self-governing Basutoland), the row from independence to the coup of 20 January 1986; from the annulled election '
    'of January 1970 he ruled by decree as Tona-Kholo and was the effective ruler (D3 a: gov.personalist)', '巴索托国民党；1965年7月7日起任首相（自治之巴苏陀兰），本行自独立至1986年1月20日政变；1970年1月宣布选举无效后'
    '以“托纳-科洛”名义以法令统治，为实际统治者（D3 a：个人独裁）', PMS, role=HG, alt_name_en='Joseph Leabua Jonathan', alt_name_zh='约瑟夫·利阿布亚·乔纳森')
chk(LSO, 'R021893', 1986, 1991, CT, 'Major-general, chairman of the Military Council 24 January 1986 – 2 May 1991 (the coup of 20 January), deposed by his fellow officers; the king '
    'exercised executive and legislative power on the council\'s advice (legacy title prime minister corrected)', '少将，军事委员会主席，1986年1月24日—1991年5月2日（1月20日政变），为其同僚军官所废黜；'
    '国王依委员会建议行使行政与立法权（旧表头衔“首相”已更正）', 'title.chairman_military_council_lesotho', role=HG)
chk(LSO, 'R021895', 1991, 1993, CT, 'Colonel, chairman of the Military Council 2 May 1991 – 2 April 1993 (legacy title prime minister corrected), handed over to the elected government',
    '上校，军事委员会主席，1991年5月2日—1993年4月2日（旧表头衔“首相”已更正），移交民选政府', 'title.chairman_military_council_lesotho', role=HG)
for rid, s, e, nen, nzh, ext in [
        ('R021896', 1993, 1994, 'BCP; prime minister 2 April 1993 – 17 August 1994, when the king suspended the government (first time)', '巴苏陀兰大会党；首相，1993年4月2日—1994年8月17日，国王中止政府（第一次）',
         dict(alt_name_en='Ntsu Clement Mokhehle', alt_name_zh='恩楚·克莱门特·莫赫莱')),
        ('R021897', 1994, 1998, 'BCP, LCD from June 1997; restored 14 September 1994 (Phoofolo\'s 28-day interim not entered) to 29 May 1998 (second time)', '巴苏陀兰大会党，1997年6月起莱索托民主大会；'
         '1994年9月14日复任（福福洛28日之过渡不录）至1998年5月29日（第二次）', dict(alt_name_en='Ntsu Clement Mokhehle', alt_name_zh='恩楚·克莱门特·莫赫莱')),
        ('R021900', 1998, 2012, 'LCD, DC from 2012; prime minister 29 May 1998 – 8 June 2012 (first time)', '莱索托民主大会，2012年起民主大会；首相，1998年5月29日—2012年6月8日（第一次）',
         dict(alt_name_en='Bethuel Pakalitha Mosisili', alt_name_zh='贝图埃尔·帕卡利塔·莫西西利')),
        ('R021901', 2012, 2015, 'ABC; prime minister 8 June 2012 – 17 March 2015 (first time; fled to South Africa 30 August – 3 September 2014, Metsing acting, not entered)',
         '全巴索托大会；首相，2012年6月8日—2015年3月17日（第一次；2014年8月30日—9月3日逃往南非，梅青代理，不录）', dict(alt_name_en='Tom Motsoahae Thabane', alt_name_zh='汤姆·莫措阿哈埃·塔巴内')),
        ('R021902', 2015, 2017, 'DC; prime minister 17 March 2015 – 16 June 2017 (second time)', '民主大会；首相，2015年3月17日—2017年6月16日（第二次）', dict(alt_name_en='Bethuel Pakalitha Mosisili', alt_name_zh='贝图埃尔·帕卡利塔·莫西西利')),
        ('R021903', 2017, 2020, 'ABC; prime minister 16 June 2017 – 19 May 2020 (WorldStatesmen 20 May), resigned (second time)', '全巴索托大会；首相，2017年6月16日—2020年5月19日（WorldStatesmen作5月20日），辞职（第二次）',
         dict(alt_name_en='Tom Motsoahae Thabane', alt_name_zh='汤姆·莫措阿哈埃·塔巴内')),
        ('R021904', 2020, 2022, 'ABC; prime minister 20 May 2020 – 28 October 2022', '全巴索托大会；首相，2020年5月20日—2022年10月28日', {}),
        ('R021905', 2022, EP, 'RFP; prime minister from 28 October 2022; in office in November 2026 (news searches)', '繁荣革命党；2022年10月28日起任首相；2026年11月仍在任（新闻检索）',
         dict(alt_name_en='Samuel Ntsokoane Matekane', alt_name_zh='塞缪尔·恩措科阿内·马特卡内'))]:
    chk(LSO, rid, s, e, CT, nen, nzh, PMS, role=HG, **ext)

# --- the Republic of Botswana (A.3 presidential, the president elected by the National Assembly: president only)
for rid, s, e, nen, nzh, ext in [
        ('R021906', 1966, 1980, 'BDP; prime minister of the protectorate from 3 March 1965, president from independence (30 September 1966) to his death (13 July 1980)', '博茨瓦纳民主党；1965年3月3日起任保护地总理，'
         '自独立（1966年9月30日）至其去世（1980年7月13日）任总统', dict(alt_name_en='Sir Seretse Khama', alt_name_zh='塞雷茨·卡马爵士')),
        ('R021907', 1980, 1998, 'BDP; vice-president, acting from 13 July, elected 18 July 1980, president to 31 March 1998', '博茨瓦纳民主党；副总统，7月13日起代理，1980年7月18日当选，至1998年3月31日任总统',
         dict(alt_name_en='Quett Ketumile Jonny Masire', alt_name_zh='奎特·凯图米莱·乔尼·马西雷')),
        ('R021908', 1998, 2008, 'BDP; vice-president, president 1 April 1998 – 31 March 2008', '博茨瓦纳民主党；副总统，1998年4月1日—2008年3月31日任总统', dict(alt_name_en='Festus Gontebanye Mogae', alt_name_zh='费斯图斯·贡特班耶·莫哈埃')),
        ('R021909', 2008, 2018, 'BDP; vice-president, president 1 April 2008 – 31 March 2018', '博茨瓦纳民主党；副总统，2008年4月1日—2018年3月31日任总统', dict(alt_name_en='Seretse Khama Ian Khama', alt_name_zh='塞雷茨·卡马·伊恩·卡马')),
        ('R021910', 2018, 2024, 'BDP; vice-president, president 1 April 2018 – 1 November 2024 (WorldStatesmen 31 October), defeated in the election of 30 October 2024',
         '博茨瓦纳民主党；副总统，2018年4月1日—2024年11月1日（WorldStatesmen作10月31日）任总统，于2024年10月30日选举中落败', dict(alt_name_en='Mokgweetsi Eric Keabetswe Masisi', alt_name_zh='莫奎茨·埃里克·凯亚贝茨韦·马西西')),
        ('R021911', 2024, EP, 'BNF (Umbrella for Democratic Change); elected by the National Assembly, president from 1 November 2024; in office in November 2026 (news searches)',
         '博茨瓦纳国民阵线（民主变革联盟）；经国民议会选出，2024年11月1日起任总统；2026年11月仍在任（新闻检索）', dict(alt_name_en='Duma Gideon Boko', alt_name_zh='杜马·吉迪恩·博科'))]:
    chk(BWA, rid, s, e, CT, nen, nzh, PRES, **ext)

# --- the Kingdom of Eswatini (A.3 constitutional 1968–1973: monarch + head of government; autocratic from 1973: monarch and regents; D1 a)
chk(SWZ, 'R021955', 1968, 1982, CT, 'Ngwenyama from 1899 (paramount chief from 22 December 1921), king from 25 April 1967 (protected state), the row from independence (6 September 1968) '
    'to his death (21 August 1982)', '1899年起为恩圭尼亚马（1921年12月22日起为最高酋长），1967年4月25日起为国王（受保护国），本行自独立（1968年9月6日）至其去世（1982年8月21日）', K, role=MON)
chk(SWZ, 'R021956', 1982, 1983, PB, 'Queen regent 21 August 1982 – 9 August 1983 (WorldStatesmen), removed by the Liqoqo (enwiki "History of Eswatini": 1984); Prince Sozisa\'s nine '
    'days as "Authorised Person" not entered', '摄政太后，1982年8月21日—1983年8月9日（WorldStatesmen），为利科科所撤换（英文维基“History of Eswatini”作1984年）；索齐萨亲王任“授权人”九日，不录',
    QR, role=REG, alt_name_en='Dzeliwe Shongwe', alt_name_zh='泽利韦·雄圭')
chk(SWZ, 'R021957', 1983, 1986, CT, 'Queen regent 18 August 1983 – 25 April 1986, the mother of Mswati III', '摄政太后，1983年8月18日—1986年4月25日，姆斯瓦蒂三世之母', QR, role=REG,
    alt_name_en='Ntfombi Tfwala', alt_name_zh='恩特芳比·特夫瓦拉')
chk(SWZ, 'R021958', 1986, EP, CT, 'King from his coronation (25 April 1986); in office in November 2026', '自加冕（1986年4月25日）起为国王；2026年11月仍在位', K, role=MON,
    alt_name_en='Makhosetive Dlamini', alt_name_zh='马科塞蒂韦·德拉米尼')
add(SWZ, 'Makhosini Dlamini', '马科西尼·德拉米尼', 1968, 1973, CT, 'Imbokodvo National Movement; prime minister from 16 May 1967, the row from independence (6 September 1968) to the king\'s '
    'proclamation of 12 April 1973, after which he served at the king\'s pleasure to 31 March 1976 (not entered; D1 a)', '因博科德沃民族运动；1967年5月16日起任首相，本行自独立（1968年9月6日）至国王1973年4月12日之宣告，'
    '其后依国王之意任职至1976年3月31日（不录；D1 a）', PMS, role=HG, alt_name_en='Prince Makhosini Jameson Dlamini', alt_name_zh='马科西尼·贾梅森·德拉米尼亲王')

# --- the Republic of Namibia (A.3 president-parliamentary: president only; D2 a)
for rid, s, e, nen, nzh, act, ext in [
        ('R022887', 1990, 2005, 'SWAPO; elected by the Constituent Assembly (1990), then by popular vote (1994, 1999); president 21 March 1990 – 21 March 2005', '西南非洲人民组织；由制宪议会选出（1990年），'
         '其后经普选（1994、1999年）；总统，1990年3月21日—2005年3月21日', F, dict(alt_name_en='Samuel Shafiishuna Nujoma', alt_name_zh='塞缪尔·沙菲舒纳·努乔马')),
        ('R022888', 2005, 2015, 'SWAPO; president 21 March 2005 – 21 March 2015', '西南非洲人民组织；总统，2005年3月21日—2015年3月21日', F, dict(alt_name_en='Hifikepunye Lucas Pohamba', alt_name_zh='希菲凯普涅·卢卡斯·波汉巴')),
        ('R022889', 2015, 2024, 'SWAPO; president 21 March 2015 to his death (4 February 2024)', '西南非洲人民组织；总统，2015年3月21日至其去世（2024年2月4日）', F, dict(alt_name_en='Hage Gottfried Geingob', alt_name_zh='哈格·戈特弗里德·根哥布')),
        ('R022890', 2024, 2025, 'SWAPO; vice-president, acting from 25 January (WorldStatesmen 24 January), president 4 February 2024 – 21 March 2025', '西南非洲人民组织；副总统，1月25日（WorldStatesmen作24日）起代理，'
         '2024年2月4日—2025年3月21日任总统', F, {}),
        ('R022891', 2025, EP, 'SWAPO; elected 27 November 2024, president from 21 March 2025, the first woman to hold the office; in office in November 2026 (news searches)', '西南非洲人民组织；2024年11月27日当选，'
         '2025年3月21日起任总统，首位女性总统；2026年11月仍在任（新闻检索）', F, dict(alt_name_en='Ndemupelila Netumbo Nandi-Ndaitwah', alt_name_zh='恩德穆佩利拉·内图博·南迪-恩代特瓦'))]:
    chk(NAM, rid, s, e, CT, nen, nzh, PRES, acting=act, **ext)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {UNI: (1931, 1961, XA, XA), RSA: (1961, '', XA, ''), LSO: (1966, '', XA, ''), BWA: (1966, '', XA, ''), SWZ: (1968, '', XA, ''), NAM: (1990, '', XA, '')}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        sp = SPANS[pid_][2] if str(s_) == str(SPANS[pid_][0]) else ''
        ep = SPANS[pid_][3] if str(e_) == str(SPANS[pid_][1]) else ''
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert, sp=sp, ep=ep)
# South Africa (the Union and the Republic)
for pid_ in (UNI, RSA):
    AS(pid_, 'language', 'lang.english', 'official', 'English, official throughout (one of eleven official languages from 1994)', '英语，始终为官方语言（1994年起为十一种官方语言之一）', CT)
    AS(pid_, 'language', 'lang.afrikaans', 'official', 'Afrikaans, official (recognised in place of Dutch from 1925; one of eleven from 1994)', '阿非利卡语，官方语言（1925年起取代荷兰语；1994年起为十一种之一）', CT)
    AS(pid_, 'language', 'lang.zulu', 'major', 'isiZulu, the largest first language (about a fifth to a quarter)', '祖鲁语，第一语言人数最多（约五分之一至四分之一）', PB)
    AS(pid_, 'language', 'lang.xhosa', 'minor', 'isiXhosa, about a sixth', '科萨语，约六分之一', PB)
    AS(pid_, 'ethnic_group', 'eth.zulu', 'major', 'Zulu, the largest people (about a fifth to a quarter)', '祖鲁人，最大民族（约五分之一至四分之一）', PB)
    AS(pid_, 'ethnic_group', 'eth.xhosa', 'minor', 'Xhosa, about a sixth', '科萨人，约六分之一', PB)
    AS(pid_, 'religion', 'rel.christianity', 'majority', 'Christians, about two-thirds to four-fifths (Dutch Reformed, Methodist, Anglican, Catholic and the African independent churches)',
       '基督徒，约三分之二至五分之四（荷兰归正会、卫理公会、圣公会、天主教与非洲独立教会）', PB)
    AS(pid_, 'capital', 'place.pretoria', 'seat', 'Pretoria, the administrative capital and seat of government', '比勒陀利亚，行政首都与政府驻地', CT)
    AS(pid_, 'capital', 'place.cape_town', 'secondary', 'Cape Town, the seat of Parliament (legislative capital); Bloemfontein the judicial capital', '开普敦，议会所在地（立法首都）；布隆方丹为司法首都', CT)
A(UNI, 'ethnic_group', 'eth.boer', 'ruling', 1931, 1961, 'Afrikaners (Boers): every prime minister and the governments\' base, the white minority (about a fifth) holding the vote',
  '阿非利卡人（布尔人）：历任总理及政府之基础，掌握投票权之白人少数（约五分之一）', cert=CT, sp=XA, ep=XA)
A(RSA, 'ethnic_group', 'eth.boer', 'ruling', 1961, 1994, 'Afrikaners (Boers): every state president and prime minister and the National Party\'s base, to the elections of 1994',
  '阿非利卡人（布尔人）：历任国家总统与总理及国民党之基础，至1994年选举', cert=CT, sp=XA)
GT(UNI, [(1931, 1961, 'gov.mon.realm', CT, 'The King or Queen of South Africa, the governor-general and a prime minister answerable to a Parliament elected on a racially restricted franchise',
          '南非国王或女王、总督与对依种族限制选举权选出之议会负责之总理')])
GT(RSA, [(1961, 1984, 'gov.rep.parliamentary', CT, 'The constitution of 1961: a ceremonial state president and a prime minister answerable to a whites-only Parliament',
          '1961年宪法：礼仪性国家总统与对仅限白人之议会负责之总理'),
         (1984, '', 'gov.rep.presidential', CT, 'From the constitution of 1983 (in force 3 September 1984) an executive state president elected by the tricameral Parliament\'s electoral '
          'college; from 1994 a president elected by the National Assembly, head of state and government (A.3 president only, as Nauru)',
          '自1983年宪法（1984年9月3日生效）起由三院制议会选举团选出之行政国家总统；1994年起由国民议会选出之总统，兼国家元首与政府首脑（A.3仅录总统，同瑙鲁）')])
# Lesotho
AS(LSO, 'language', 'lang.sotho', 'predominant', 'Sesotho, the first language of almost everyone and official', '索托语，几乎全体人口之第一语言，官方语言', CT)
AS(LSO, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
AS(LSO, 'ethnic_group', 'eth.sotho', 'predominant', 'Basotho, over 99%', '巴索托人，逾99%', CT)
AS(LSO, 'religion', 'rel.christianity', 'predominant', 'Christians, about nine-tenths', '基督徒，约十分之九', PB)
AS(LSO, 'religion', 'rel.catholicism', 'major', 'Catholics, about two-fifths, the largest church', '天主教徒，约五分之二，最大教会', PB)
AS(LSO, 'capital', 'place.maseru', 'seat', 'Maseru', '马塞卢', CT)
GT(LSO, [(1966, 1970, 'gov.mon.constitutional', CT, 'The independence constitution: a constitutional king and a prime minister answerable to Parliament', '独立宪法：立宪君主与对议会负责之首相'),
         (1970, 1986, 'gov.personalist', PB, 'Jonathan\'s rule after the annulled election, the constitution suspended (D3 a)', '选举被宣布无效后乔纳森之统治，宪法中止（D3 a）'),
         (1986, 1993, 'gov.military', CT, 'The Military Council, on whose advice the king exercised executive and legislative power', '军事委员会，国王依其建议行使行政与立法权'),
         (1993, '', 'gov.mon.constitutional', CT, 'The constitution of 1993: a king without executive authority and a prime minister answerable to the National Assembly', '1993年宪法：无行政权之国王与对国民议会负责之首相')])
# Botswana
AS(BWA, 'language', 'lang.tswana', 'majority', 'Setswana, the first language of about three-quarters and the national language', '茨瓦纳语，约四分之三人口之第一语言，国语', PB)
AS(BWA, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
AS(BWA, 'ethnic_group', 'eth.tswana', 'majority', 'Batswana, about four-fifths of the people by most counts', '茨瓦纳人，多数统计约占五分之四', PB)
AS(BWA, 'religion', 'rel.christianity', 'majority', 'Christians, about four-fifths', '基督徒，约五分之四', PB)
AS(BWA, 'capital', 'place.gaborone', 'seat', 'Gaborone, built as the capital from 1965', '哈博罗内，1965年起建为首都', CT)
GT(BWA, [(1966, '', 'gov.rep.presidential', CT, 'A president elected by the National Assembly, head of state and government (A.3 president only)', '由国民议会选出之总统，兼国家元首与政府首脑（A.3仅录总统）')])
# Eswatini
AS(SWZ, 'language', 'lang.swazi', 'predominant', 'siSwati, the first language of most and official', '斯威士语，大多数人之第一语言，官方语言', CT)
AS(SWZ, 'language', 'lang.english', 'official', 'English, official', '英语，官方语言', CT)
AS(SWZ, 'ethnic_group', 'eth.swazi', 'predominant', 'Swazi, over four-fifths (WorldStatesmen 82.3%, 2000)', '斯威士人，逾五分之四（WorldStatesmen：82.3%，2000年）', PB)
AS(SWZ, 'religion', 'rel.christianity', 'predominant', 'Christians, about nine-tenths (Zionist churches about two-fifths)', '基督徒，约十分之九（锡安教会约五分之二）', PB)
AS(SWZ, 'capital', 'place.mbabane', 'seat', 'Mbabane, the administrative capital', '姆巴巴内，行政首都', CT)
AS(SWZ, 'capital', 'place.lobamba', 'secondary', 'Lobamba, the royal and legislative capital', '洛班巴，王室与立法首都', CT)
GT(SWZ, [(1968, 1973, 'gov.mon.constitutional', CT, 'The independence constitution: the king with a prime minister answerable to Parliament', '独立宪法：国王与对议会负责之首相'),
         (1973, '', 'gov.mon.absolute', CT, 'From the king\'s proclamation of 12 April 1973, and under the constitution of 2005, which kept the king\'s executive authority and his '
          'appointment and dismissal of the prime minister and cabinet, parties barred from elections (D1 a)', '自国王1973年4月12日宣告起，及2005年宪法下（其保留国王之行政权与任免首相及内阁之权，政党不得参选）（D1 a）')])
# Namibia
AS(NAM, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
AS(NAM, 'language', 'lang.oshiwambo', 'major', 'Oshiwambo, the first language of almost half', '奥希万博语，近半数人口之第一语言', PB)
AS(NAM, 'language', 'lang.afrikaans', 'minor', 'Afrikaans, about a tenth as a first language and the lingua franca', '阿非利卡语，约十分之一人口之第一语言及通用语', PB)
AS(NAM, 'ethnic_group', 'eth.ovambo', 'majority', 'Ovambo, about half', '奥万博人，约半数', PB)
AS(NAM, 'religion', 'rel.christianity', 'predominant', 'Christians, about nine-tenths', '基督徒，约十分之九', PB)
AS(NAM, 'religion', 'rel.protestantism', 'major', 'Lutherans, about half, the largest church', '路德宗信徒，约半数，最大教会', PB)
AS(NAM, 'capital', 'place.windhoek', 'seat', 'Windhoek', '温得和克', CT)
GT(NAM, [(1990, '', 'gov.rep.semi_presidential', PB, 'President-parliamentary: the president "Head of State and of the Government" appoints the prime minister (arts. 27, 32; enwiki '
          '"semi-presidential"); A.3 president only (S309 D1; D2 a); SWAPO dominant', '总统—议会制：总统为“国家元首与政府首脑”并任命总理（第27、32条；英文维基“半总统制”）；A.3仅录总统（S309 D1；D2 a）；'
          '西南非洲人民组织居主导')])

# ------------------------------------------------------------------ 5. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (UNI, 'official', 'Union of South Africa', '南非联邦', 1931, 1961, 'Unie van Suid-Afrika in Afrikaans', '阿非利卡语作Unie van Suid-Afrika'),
        (RSA, 'official', 'Republic of South Africa', '南非共和国', 1961, '', 'Republiek van Suid-Afrika in Afrikaans; also in the nine other official languages from 1994', '阿非利卡语作Republiek van Suid-Afrika；1994年起另有九种官方语言之名'),
        (LSO, 'official', 'Kingdom of Lesotho', '莱索托王国', 1966, '', '\'Muso oa Lesotho in Sesotho', '索托语作\'Muso oa Lesotho'),
        (BWA, 'official', 'Republic of Botswana', '博茨瓦纳共和国', 1966, '', 'Lefatshe la Botswana in Setswana', '茨瓦纳语作Lefatshe la Botswana'),
        (NAM, 'official', 'Republic of Namibia', '纳米比亚共和国', 1990, '', '', '')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(LSO, BAS, 'restoration_of', certainty=CT, source=SRC[LSO], note_en='Moshoeshoe I\'s kingdom restored at independence after 98 years of British rule (§3.3: a new polity)',
               note_zh='莫舒舒一世之王国于英国统治98年后随独立复立（§3.3：新政体）')
d.add_relation(SWZ, SWK, 'restoration_of', certainty=CT, source=SRC[SWZ], note_en='The Dlamini kingdom restored at independence after 73 years under the South African Republic and Britain (§3.3: a new polity)',
               note_zh='德拉米尼王国于南非共和国与英国治下73年后随独立复立（§3.3：新政体）')

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB, am=None):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc, am)
UNP = lambda c, y, n: (f'UN estimate for {y}, {n} (enwiki "Demographics of {c}")', f'联合国{y}年估计，{n}（英文维基“{c}人口”）')
ZA1 = ('enwiki "South Africa": 1,221,037 km², with South West Africa under the mandate (enwiki "Namibia": 825,615 km², with Walvis Bay; A0798, counted to the Union and '
       'the Republic, §7b); Cliopatria\'s "South Africa" peaks at 2,060.7 (gis)', '英文维基“South Africa”：1,221,037平方公里，另加委任统治之西南非洲（英文维基“Namibia”：825,615平方公里，含鲸湾；A0798，'
       '计入联邦与共和国，§7b）；Cliopatria“South Africa”峰值2,060.7（gis）')
ZA2 = ('2,046.652 less Transkei (43,798 km²) and Bophuthatswana (44,109 km²), declared independent in 1976 and 1977 and counting to nobody (S335 R4 a; enwiki infoboxes)',
       '2,046.652减特兰斯凯（43,798平方公里）与博普塔茨瓦纳（44,109平方公里），二者于1976与1977年被宣布独立，不计入任何政体（S335 R4 a；英文维基信息框）')
ZA3 = ('2,046.652 less the four homelands (Transkei 43,798, Bophuthatswana 44,109, Venda 7,410 and Ciskei 9,000 km²; S335 R4 a)',
       '2,046.652减四个黑人家园（特兰斯凯43,798、博普塔茨瓦纳44,109、文达7,410与西斯凯9,000平方公里；S335 R4 a）')
ZA4 = ('enwiki "South Africa": 1,221,037 km², the homelands re-incorporated and Namibia independent', '英文维基“South Africa”：1,221,037平方公里，黑人家园重新并入，纳米比亚已独立')
LA = ('enwiki "Lesotho": 30,355 km²; Cliopatria\'s "Lesotho" 31.7', '英文维基“Lesotho”：30,355平方公里；Cliopatria“Lesotho”为31.7')
BA = ('enwiki "Botswana": 581,730 km²; Cliopatria\'s "Republic of Botswana" 577.5', '英文维基“Botswana”：581,730平方公里；Cliopatria“Republic of Botswana”为577.5')
SA_ = ('enwiki "Eswatini": 17,364 km²; Cliopatria\'s "Eswatini" 17.3', '英文维基“Eswatini”：17,364平方公里；Cliopatria“Eswatini”为17.3')
NA = ('enwiki "Namibia": 825,615 km² (with Walvis Bay from 1994); Cliopatria\'s "Namibia" 832.4', '英文维基“Namibia”：825,615平方公里（1994年起含鲸湾）；Cliopatria“Namibia”为832.4')
DER = lambda en, zh: (en, zh)
MEAS = {
    UNI: [M(2046.652, 1939, *ZA1, PB, 10.5, 1939, *DER('derived for 1939: the Union interpolated between the censuses of 1936 (9,588,000) and 1946 (11,415,000) at 1.76% a year (10.11 '
                                                      'million) and South West Africa about 0.4 million (the UN figure of 1950, 485,000, at about 1% a year back)',
                                                      '推算之1939年：联邦据1936年（9,588,000）与1946年（11,415,000）人口普查按年增1.76%插值（10.11百万），加西南非洲约0.4百万（联合国1950年数字485,000按年约1%回推）'), 'derived', PB),
          M(2046.652, 1948, *ZA1, PB, 12.4, 1948, *DER('derived for 1948: the Union interpolated between the censuses of 1946 (11,415,000) and 1951 (12,672,000) (11.92 million) and South '
                                                      'West Africa about 0.47 million', '推算之1948年：联邦据1946年（11,415,000）与1951年（12,672,000）人口普查插值（11.92百万），加西南非洲约0.47百万'), 'derived', PB),
          M(2046.652, 1960, *ZA1, PB, 16.6, 1960, *DER('derived for 1960: the census of 1960 (16,002,000) and South West Africa (590,000, UN)', '推算之1960年：1960年人口普查（16,002,000）加西南非洲（590,000，联合国）'), 'derived', PB)],
    RSA: [M(2046.652, 1966, *ZA1, PB, 20.6, 1966, *DER('derived for 1966: the UN series interpolated (19.92 million) and South West Africa (675,000, UN)', '推算之1966年：联合国序列插值（19.92百万）加西南非洲（675,000，联合国）'), 'derived', PB),
          M(2046.652, 1975, *ZA1, PB, 26.8, 1976, *DER('derived for 1976, before Transkei\'s declaration: the UN series interpolated (25.87 million) and South West Africa (902,000, UN)',
                                                      '推算之1976年，特兰斯凯宣布独立前：联合国序列插值（25.87百万）加西南非洲（902,000，联合国）'), 'derived', PB),
          M(1958.745, 1978, *ZA2, PB, 26.9, 1984, *DER('derived for 1984: the UN series interpolated for the whole country (31.85 million) less the four homelands (about 6.1 million, '
                                                      'interpolated between their counts of 1980, 4.65 million, and of 1990–1992, 9.04 million, WorldStatesmen) and South West Africa (1,062,000, UN)',
                                                      '推算之1984年：全国联合国序列插值（31.85百万）减四个黑人家园（约6.1百万，据其1980年4.65百万与1990—1992年9.04百万之统计插值，WorldStatesmen），加西南非洲（1,062,000，联合国）'), 'derived', DP),
          M(1942.335, 1985, *ZA3, PB, 29.3, 1989, *DER('derived for 1989: the UN series interpolated (35.98 million) less the four homelands (about 7.9 million, interpolated as above) and '
                                                      'South West Africa (1,288,000, UN)', '推算之1989年：联合国序列插值（35.98百万）减四个黑人家园（约7.9百万，插值如上），加西南非洲（1,288,000，联合国）'), 'derived', DP),
          M(1942.335, 1989, *ZA3, PB, 40.5, 1994, *DER('derived for 1994, after the re-incorporation of the homelands (27 April): the UN series interpolated between 1990 (36,801,000) and 1995 '
                                                      '(41,436,000)', '推算之1994年，黑人家园重新并入（4月27日）后：联合国序列于1990年（36,801,000）与1995年（41,436,000）之间插值'), 'derived', PB),
          M(1221.037, 1999, *ZA4, CT, 44.3, 1999, *DER('derived for 1999 between the UN figures for 1995 (41,436,000) and 2000 (44,968,000)', '据联合国1995年（41,436,000）与2000年（44,968,000）数字推算至1999年'), 'derived', PB),
          M(1221.037, 2008, *ZA4, CT, 49.936, 2008, 'mid-year estimate for 2008 (49,935,872; enwiki "Demographics of South Africa", Statistics South Africa)', '2008年年中估计（49,935,872；英文维基“南非人口”，南非统计局）'),
          M(1221.037, 2018, *ZA4, CT, 58.233, 2018, 'mid-year estimate for 2018 (58,233,213; Statistics South Africa)', '2018年年中估计（58,233,213；南非统计局）'),
          M(1221.037, 2024, *ZA4, CT, 63.016, 2024, 'mid-year estimate for 2024 (63,015,904; Statistics South Africa; enwiki infobox)', '2024年年中估计（63,015,904；南非统计局；英文维基信息框）'),
          M(1221.037, 2025, *ZA4, CT, 63.101, 2025, 'mid-year estimate for 2025 (63,100,945; Statistics South Africa)', '2025年年中估计（63,100,945；南非统计局）')],
    LSO: [M(30.355, 1970, *LA, CT, 1.033, 1970, *UNP('Lesotho', 1970, '1,033,000')), M(30.355, 1985, *LA, CT, 1.487, 1985, *UNP('Lesotho', 1985, '1,487,000')),
          M(30.355, 1990, *LA, CT, 1.639, 1990, *UNP('Lesotho', 1990, '1,639,000')), M(30.355, 1995, *LA, CT, 1.795, 1995, *UNP('Lesotho', 1995, '1,795,000')),
          M(30.355, 2010, *LA, CT, 2.171, 2010, *UNP('Lesotho', 2010, '2,171,000')),
          M(30.355, 2021, *LA, CT, 2.281, 2021, 'UN World Population Prospects 2022 for 2021, 2,281,454 (enwiki "Demographics of Lesotho")', '联合国《世界人口展望》2022年版之2021年数字，2,281,454（英文维基“莱索托人口”）'),
          M(30.355, 2024, *LA, CT, 2.116, 2024, 'the 2024 estimate in enwiki "Lesotho" (2,116,427; below the UN series)', '英文维基“Lesotho”2024年估计（2,116,427；低于联合国序列）')],
    BWA: [M(581.73, 1980, *BA, CT, 0.939, 1980, *UNP('Botswana', 1980, '939,000')), M(581.73, 1998, *BA, CT, 1.656, 1998, *UNP('Botswana', 1998, '1,656,000')),
          M(581.73, 2018, *BA, CT, 2.451, 2018, *UNP('Botswana', 2018, '2,451,000')), M(581.73, 2021, *BA, CT, 2.588, 2021, *UNP('Botswana', 2021, '2,588,000')),
          M(581.73, 2025, *BA, CT, 2.47, 2025, 'derived for 2025 from the census of 2022 (2,359,609, below the UN series) at about 1.5% a year', '据2022年人口普查（2,359,609，低于联合国序列）按年增约1.5%推算至2025年', 'derived', PB)],
    SWZ: [M(17.364, 1970, *SA_, CT, 0.446, 1970, *UNP('Eswatini', 1970, '446,000')), M(17.364, 1980, *SA_, CT, 0.603, 1980, *UNP('Eswatini', 1980, '603,000')),
          M(17.364, 1985, *SA_, CT, 0.706, 1985, *UNP('Eswatini', 1985, '706,000')), M(17.364, 2005, *SA_, CT, 1.105, 2005, *UNP('Eswatini', 2005, '1,105,000')),
          M(17.364, 2023, *SA_, CT, 1.236, 2023, 'the 2023 estimate in enwiki "Eswatini" (1,236,126)', '英文维基“Eswatini”2023年估计（1,236,126）')],
    NAM: [M(825.615, 2005, *NA, CT, 1.963, 2005, *UNP('Namibia', 2005, '1,963,000')), M(825.615, 2015, *NA, CT, 2.283, 2015, *UNP('Namibia', 2015, '2,283,000')),
          M(825.615, 2023, *NA, CT, 3.022, 2023, 'census of 2023, 3,022,401 (enwiki "Namibia"; the infobox labels it 2025; above the older UN series)', '2023年人口普查，3,022,401（英文维基“Namibia”；信息框标为2025年；高于旧联合国序列）', 'census', CT),
          M(825.615, 2025, *NA, CT, 3.11, 2025, 'derived for 2025 from the census of 2023 at about 1.5% a year', '据2023年人口普查按年增约1.5%推算至2025年', 'derived', PB)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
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
# the Union
ev('Statute of Westminster in South Africa', '《威斯敏斯特法》于南非生效', 'evt.independence', 1931, 1934, [(UNI, 'party', ST_), (UK, 'party', '')],
   'The Statute of Westminster took effect on 11 December 1931, ending the British Parliament\'s power to legislate for the Union; the Status of the Union Act (in force 22 August 1934) '
   'declared the Union "a sovereign independent state".', '《威斯敏斯特法》于1931年12月11日生效，英国议会不再为联邦立法；《联邦地位法》（1934年8月22日生效）宣布联邦为“主权独立国家”。', SRC[UNI])
ev('Fusion of the National and South African parties', '国民党与南非党之融合', 'evt.reform', 1933, 1934, [(UNI, 'party', '')],
   'Hertzog and Smuts formed a coalition (March 1933) and merged their parties into the United Party (5 December 1934); Malan\'s Purified National Party broke away.',
   '赫尔佐格与史末资组成联合政府（1933年3月），并将两党合并为统一党（1934年12月5日）；马兰之纯正国民党分离。', SRC[UNI])
ev('South Africa\'s entry into the Second World War', '南非加入第二次世界大战', 'evt.war', 1939, 1945, [(UNI, 'party', PH_)],
   'The House of Assembly rejected Hertzog\'s neutrality by 80 votes to 67 (4 September 1939); Smuts became prime minister and South Africa declared war on Germany on 6 September 1939.',
   '众议院以80票对67票否决赫尔佐格之中立（1939年9月4日）；史末资出任总理，南非于1939年9月6日对德宣战。', SRC[UNI])
ev('South African general election of 1948', '1948年南非大选', 'evt.election', 1948, 1948, [(UNI, 'party', PH_)],
   'The National Party and the Afrikaner Party won a majority of seats on 26 May 1948 on the programme of apartheid; Malan became prime minister on 4 June 1948.',
   '国民党与阿非利卡人党于1948年5月26日以种族隔离纲领赢得多数议席；马兰于1948年6月4日出任总理。', SRC[UNI])
ev('Sharpeville massacre', '沙佩维尔屠杀', 'evt.mass_atrocity', 1960, 1960, [(UNI, 'party', '')],
   'Police fired on a pass-law protest at Sharpeville (21 March 1960), killing 69; a state of emergency followed and the ANC and PAC were banned (8 April 1960).',
   '警察向沙佩维尔反通行证法抗议者开枪（1960年3月21日），69人死亡；随后实行紧急状态，非国大与泛非大遭查禁（1960年4月8日）。', SRC[UNI])
ev('South African republic referendum of 1960', '1960年南非共和公投', 'evt.election', 1960, 1961, [(UNI, 'party', EN_), (RSA, 'party', ST_)],
   'White voters approved a republic by 52.3% on 5 October 1960; the Republic of South Africa was proclaimed on 31 May 1961 and left the Commonwealth.',
   '白人选民于1960年10月5日以52.3%赞成共和；南非共和国于1961年5月31日宣告成立并退出英联邦。', SRC[RSA])
# the Republic
ev('Assassination of Hendrik Verwoerd', '维沃尔德遇刺', 'evt.assassination', 1966, 1966, [(RSA, 'party', PH_)],
   'Dimitri Tsafendas stabbed Verwoerd in the House of Assembly on 6 September 1966; Vorster became prime minister on 13 September.', '季米特里·察芬达斯于1966年9月6日在众议院刺杀维沃尔德；福斯特于9月13日出任总理。', SRC[RSA])
ev('Soweto uprising', '索韦托起义', 'evt.revolt', 1976, 1977, [(RSA, 'party', '')],
   'Pupils protesting against Afrikaans as a medium of instruction were fired on in Soweto (16 June 1976); the revolt spread across the country, with hundreds killed.',
   '反对以阿非利卡语为教学语言之学生于索韦托遭枪击（1976年6月16日）；起义蔓延全国，数百人死亡。', SRC[RSA])
ev('South African constitutional referendum of 1983', '1983年南非宪法公投', 'evt.election', 1983, 1984, [(RSA, 'party', PH_)],
   'White voters approved the tricameral constitution by 66.3% on 2 November 1983; it took effect on 3 September 1984, abolishing the office of prime minister in favour of an executive state president.',
   '白人选民于1983年11月2日以66.3%通过三院制宪法；该宪法于1984年9月3日生效，废除总理一职而设行政国家总统。', SRC[RSA])
ev('South African states of emergency of 1985–1990', '1985—1990年南非紧急状态', 'evt.revolt', 1985, 1990, [(RSA, 'party', '')],
   'A partial state of emergency (20 July 1985) and a nationwide one (12 June 1986), renewed yearly, met the township revolt; thousands were detained until it was lifted (1990).',
   '部分地区紧急状态（1985年7月20日）与全国紧急状态（1986年6月12日）逐年延长，以应对黑人城镇之反抗；数千人被拘押，至1990年解除。', SRC[RSA])
ev('Unbanning of the ANC and release of Nelson Mandela', '解禁非国大与释放曼德拉', 'evt.reform', 1990, 1990, [(RSA, 'party', '')],
   'De Klerk announced the unbanning of the ANC, PAC and SACP in Parliament on 2 February 1990; Mandela was released on 11 February 1990.', '德克勒克于1990年2月2日在议会宣布解禁非国大、泛非大与南非共产党；曼德拉于1990年2月11日获释。', SRC[RSA])
ev('South African general election of 1994', '1994年南非大选', 'evt.election', 1994, 1994, [(RSA, 'party', PH_)],
   'The first election by universal suffrage (26–29 April 1994) under the interim constitution, in force from 27 April, when the homelands were re-incorporated; the ANC won 62.6% and Mandela was inaugurated on 10 May 1994.',
   '临时宪法下首次普选（1994年4月26—29日），该宪法自4月27日生效，黑人家园同日重新并入；非国大获62.6%，曼德拉于1994年5月10日就职。', SRC[RSA])
ev('Constitution of South Africa of 1996', '1996年南非宪法', 'evt.constitution', 1996, 1997, [(RSA, 'party', '')],
   'The Constitutional Assembly adopted the final constitution (8 May 1996; certified 4 December), in force from 4 February 1997.', '制宪议会通过正式宪法（1996年5月8日；12月4日获认证），1997年2月4日生效。', SRC[RSA])
ev('Recall of Thabo Mbeki', '姆贝基被召回', 'evt.reform', 2008, 2008, [(RSA, 'party', '')],
   'The ANC\'s National Executive Committee recalled Mbeki (20 September 2008); he resigned with effect from 24 September and the National Assembly elected Motlanthe.',
   '非国大全国执行委员会召回姆贝基（2008年9月20日）；其自9月24日起辞职，国民议会选出莫特兰特。', SRC[RSA])
ev('South African general election of 2024', '2024年南非大选', 'evt.election', 2024, 2024, [(RSA, 'party', PH_)],
   'The ANC fell to 40.2% on 29 May 2024, losing its majority for the first time; Ramaphosa was re-elected by the National Assembly (14 June) at the head of a Government of National Unity with the Democratic Alliance, the IFP and others.',
   '非国大于2024年5月29日得票降至40.2%，首次失去多数；拉马福萨经国民议会再度当选（6月14日），领导与民主联盟、因卡塔自由党等组成之民族团结政府。', SRC[RSA])
# the homelands (S335 R4 a)
ev('Declaration of the independence of Transkei', '宣布特兰斯凯独立', 'evt.partition', 1976, 1976, [(RSA, 'affected', '')],
   'Under the Status of the Transkei Act, South Africa declared the Transkei independent on 26 October 1976; no state but South Africa (and later the other homelands) recognised it (recorded i2_t3, X1516).',
   '南非依《特兰斯凯地位法》于1976年10月26日宣布特兰斯凯独立；除南非（及其后之其他黑人家园）外无国家承认（记为i2_t3，X1516）。', HSRC)
ev('1988 Bophuthatswana coup attempt', '1988年博普塔茨瓦纳政变未遂', 'evt.coup', 1988, 1988, [(RSA, 'party', '')],
   'Soldiers deposed President Mangope (10 February 1988); the South African Defence Force restored him the next day.', '士兵废黜曼戈佩总统（1988年2月10日）；南非国防军于次日使其复位。', HSRC)
ev('Bophuthatswana crisis', '博普塔茨瓦纳危机', 'evt.revolt', 1994, 1994, [(RSA, 'party', '')],
   'Strikes and a police mutiny against Mangope\'s boycott of the elections, an armed incursion by white right-wing militias (9–11 March 1994) and South Africa\'s removal of Mangope (12 March 1994).',
   '反对曼戈佩抵制选举之罢工与警察哗变，白人右翼民兵武装闯入（1994年3月9—11日），南非撤换曼戈佩（1994年3月12日）。', HSRC)
# Lesotho
ev('Independence of Lesotho', '莱索托独立', 'evt.independence', 1966, 1966, [(LSO, 'party', ST_), (UK, 'party', '')],
   'Basutoland became independent as the Kingdom of Lesotho on 4 October 1966 under Moshoeshoe II, with Leabua Jonathan as prime minister.', '巴苏陀兰于1966年10月4日以莱索托王国之名独立，莫舒舒二世在位，利阿布亚·乔纳森任首相。', SRC[LSO])
ev('Lesotho general election of 1970', '1970年莱索托大选', 'evt.election', 1970, 1970, [(LSO, 'party', PH_)],
   'With the BCP ahead in the vote of 27 January 1970, Jonathan annulled the election, declared a state of emergency, suspended the constitution and detained the opposition leaders (30–31 January 1970).',
   '巴苏陀兰大会党于1970年1月27日投票中领先，乔纳森宣布选举无效、实行紧急状态、中止宪法并拘押反对派领导人（1970年1月30—31日）。', SRC[LSO])
ev('1986 Lesotho coup d\'état', '1986年莱索托政变', 'evt.coup', 1986, 1986, [(LSO, 'party', PH_)],
   'After a South African blockade, Major-General Lekhanya overthrew Jonathan (20 January 1986); the Military Council vested executive and legislative power in the king, acting on its advice.',
   '南非封锁之后，莱卡尼亚少将推翻乔纳森（1986年1月20日）；军事委员会将行政与立法权授予依其建议行事之国王。', SRC[LSO])
ev('Lesotho general election of 1993', '1993年莱索托大选', 'evt.election', 1993, 1993, [(LSO, 'party', PH_)],
   'The BCP won all 65 seats on 27 March 1993; the new constitution took effect and Mokhehle became prime minister (2 April 1993).', '巴苏陀兰大会党于1993年3月27日赢得全部65席；新宪法生效，莫赫莱出任首相（1993年4月2日）。', SRC[LSO])
ev('1994 Lesotho constitutional crisis', '1994年莱索托宪政危机', 'evt.coup', 1994, 1994, [(LSO, 'party', '')],
   'King Letsie III, backed by part of the army, dismissed the government and suspended Parliament (17 August 1994); under pressure from South Africa, Botswana and Zimbabwe it was restored on 14 September 1994.',
   '莱齐三世国王在部分军队支持下解散政府、中止议会（1994年8月17日）；在南非、博茨瓦纳与津巴布韦压力下，政府于1994年9月14日恢复。', SRC[LSO])
ev('South African intervention in Lesotho', '南非干预莱索托', 'evt.invasion', 1998, 1999, [(LSO, 'party', PH_)],
   'After protests over the election of 23 May 1998 and a mutiny, South African and Botswanan troops entered Lesotho at the government\'s request (22 September 1998); fighting and looting burned much of Maseru; the force withdrew in May 1999.',
   '1998年5月23日选举引发抗议与哗变后，南非与博茨瓦纳军队应政府之请进入莱索托（1998年9月22日）；战斗与劫掠焚毁马塞卢大部；部队于1999年5月撤离。', SRC[LSO])
ev('Lesotho general election of 2012', '2012年莱索托大选', 'evt.election', 2012, 2012, [(LSO, 'party', PH_)],
   'No party won a majority on 26 May 2012; Tom Thabane formed the first coalition government (8 June 2012) and Mosisili left office peacefully.', '2012年5月26日选举无党获多数；汤姆·塔巴内组成首个联合政府（2012年6月8日），莫西西利和平离任。', SRC[LSO])
ev('2014 Lesotho attempted coup', '2014年莱索托政变未遂', 'evt.coup', 2014, 2014, [(LSO, 'party', '')],
   'Soldiers seized police stations in Maseru (30 August 2014) and Thabane fled to South Africa for three days; SADC mediation brought early elections (February 2015).', '士兵占领马塞卢警察局（2014年8月30日），塔巴内逃往南非三日；南共体调解促成提前选举（2015年2月）。', SRC[LSO])
ev('Lesotho general election of 2022', '2022年莱索托大选', 'evt.election', 2022, 2022, [(LSO, 'party', PH_)],
   'Sam Matekane\'s new Revolution for Prosperity won the most seats on 7 October 2022; he formed a coalition and was sworn in on 28 October 2022.', '萨姆·马特卡内新组之繁荣革命党于2022年10月7日赢得最多议席；其组成联合政府并于2022年10月28日宣誓就职。', SRC[LSO])
# Botswana
ev('Independence of Botswana', '博茨瓦纳独立', 'evt.independence', 1966, 1966, [(BWA, 'party', ST_), (UK, 'party', '')],
   'The Bechuanaland Protectorate became independent as the Republic of Botswana on 30 September 1966, with Seretse Khama as president.', '贝专纳保护地于1966年9月30日以博茨瓦纳共和国之名独立，塞雷茨·卡马任总统。', SRC[BWA])
ev('Botswana general election of 2024', '2024年博茨瓦纳大选', 'evt.election', 2024, 2024, [(BWA, 'party', PH_)],
   'The Umbrella for Democratic Change won a majority on 30 October 2024, ending 58 years of BDP rule; Duma Boko was sworn in on 1 November 2024.', '民主变革联盟于2024年10月30日赢得多数，结束博茨瓦纳民主党58年之执政；杜马·博科于2024年11月1日宣誓就职。', SRC[BWA])
# Eswatini
ev('Independence of Swaziland', '斯威士兰独立', 'evt.independence', 1968, 1968, [(SWZ, 'party', ST_), (UK, 'party', '')],
   'The protected state of Swaziland became independent on 6 September 1968 under Sobhuza II, with Prince Makhosini Dlamini as prime minister.', '受保护国斯威士兰于1968年9月6日独立，索布扎二世在位，马科西尼·德拉米尼亲王任首相。', SRC[SWZ])
ev('Proclamation of 12 April 1973 in Swaziland', '斯威士兰1973年4月12日宣告', 'evt.constitution', 1973, 1973, [(SWZ, 'party', PH_)],
   'Sobhuza II repealed the independence constitution, dissolved Parliament, banned political parties and assumed all powers by proclamation at Lobamba (12 April 1973); he ruled by decree.',
   '索布扎二世于洛班巴以宣告废除独立宪法、解散议会、禁止政党并总揽一切权力（1973年4月12日）；此后以法令统治。', SRC[SWZ])
ev('Death of Sobhuza II', '索布扎二世去世', 'evt.succession', 1982, 1986, [(SWZ, 'party', PH_)],
   'Sobhuza II died on 21 August 1982 after reigning from 1899; Queen Regent Dzeliwe and then Ntfombi governed with the Liqoqo until Mswati III\'s coronation (25 April 1986).',
   '索布扎二世自1899年在位，于1982年8月21日去世；摄政太后泽利韦及其后恩特芳比与利科科共治，至姆斯瓦蒂三世加冕（1986年4月25日）。', SRC[SWZ])
ev('Constitution of Eswatini of 2005', '2005年埃斯瓦蒂尼宪法', 'evt.constitution', 2005, 2006, [(SWZ, 'party', PH_)],
   'Mswati III signed the constitution on 26 July 2005, in force from 8 February 2006: it kept the king\'s executive authority and did not provide for political parties.', '姆斯瓦蒂三世于2005年7月26日签署宪法，2006年2月8日生效：保留国王之行政权，未对政党作出规定。', SRC[SWZ])
ev('2021 Eswatini protests', '2021年埃斯瓦蒂尼抗议', 'evt.revolt', 2021, 2021, [(SWZ, 'party', '')],
   'Pro-democracy protests and riots (June–July 2021) were put down by the army and police, with dozens killed.', '要求民主之抗议与骚乱（2021年6—7月）遭军警镇压，数十人死亡。', SRC[SWZ])
# Namibia
ev('Independence of Namibia', '纳米比亚独立', 'evt.independence', 1990, 1990, [(NAM, 'party', ST_), (RSA, 'party', '')],
   'After the UN-supervised election of November 1989 under Resolution 435, South West Africa became independent as Namibia on 21 March 1990, with Sam Nujoma as president.',
   '依第435号决议于1989年11月举行联合国监督之选举后，西南非洲于1990年3月21日以纳米比亚之名独立，萨姆·努乔马任总统。', SRC[NAM])
ev('Transfer of Walvis Bay to Namibia', '鲸湾移交纳米比亚', 'evt.annexation', 1994, 1994, [(NAM, 'party', ''), (RSA, 'party', '')],
   'South Africa transferred Walvis Bay and the Penguin Islands to Namibia on 1 March 1994 after a joint administration (1992–1994).', '经联合管理（1992—1994年）后，南非于1994年3月1日将鲸湾与企鹅群岛移交纳米比亚。', SRC[NAM])
ev('Caprivi conflict', '卡普里维冲突', 'evt.revolt', 1999, 1999, [(NAM, 'party', '')],
   'The Caprivi Liberation Army attacked Katima Mulilo (2 August 1999); the attack was put down and a long treason trial followed.', '卡普里维解放军袭击卡蒂马穆利洛（1999年8月2日）；袭击被平定，其后为漫长之叛国罪审判。', SRC[NAM])
ev('Namibian general election of 2024', '2024年纳米比亚大选', 'evt.election', 2024, 2025, [(NAM, 'party', PH_)],
   'Netumbo Nandi-Ndaitwah of SWAPO won the presidency with 58.1% on 27 November 2024 and was inaugurated on 21 March 2025, the first woman president.', '西南非洲人民组织之内图博·南迪-恩代特瓦于2024年11月27日以58.1%赢得总统选举，于2025年3月21日就职，为首位女总统。', SRC[NAM])

# ------------------------------------------------------------------ 8. records (exclusions.csv): the four homelands (S335 R4 a; D4 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.south_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S343)', reason_zh=rzh + '（S343）'))
R4 = ('Fails I2 T3 throughout under S335 R4 a (standards v1.63): declared independent by South Africa\'s own statute, recognised by no state but South Africa and the other '
      'homelands, its budget largely paid and its forces trained, armed and paid by Pretoria, and re-incorporated by South Africa\'s act on 27 April 1994; its territory and '
      'people count to nobody (§7b) and are left out of the Republic\'s measures (P01181). ', '依S335 R4 a（标准v1.63）始终不合I2 T3：由南非以本国法令宣布独立，除南非与其他黑人家园外无国家承认，其预算大部由比勒陀利亚'
      '支付，军队由其训练、武装与供养，并于1994年4月27日依南非法令重新并入；其领土与人口不计入任何政体（§7b），不计入共和国（P01181）之数据。')
X('Republic of Transkei (1976–1994)', '特兰斯凯共和国（1976—1994年）', 1976, 1994, XA, XA, 'i2_t3', RSA, HSRC,
  R4[0] + 'The Transkei (43,798 km²; 2,323,650 people in 1980), self-governing from 1963, was declared independent on 26 October 1976 under the Matanzima brothers; it broke off '
  'relations with South Africa in 1978, and Holomisa\'s coup of 30 December 1987 stood, but its army remained South African-funded (D4 a: one record per homeland)',
  R4[1] + '特兰斯凯（43,798平方公里；1980年2,323,650人），1963年起自治，1976年10月26日在马坦齐马兄弟治下被宣布独立；1978年与南非断交，霍洛米萨1987年12月30日之政变得以维持，然其军队仍由南非出资（D4 a：每个黑人家园一条记录）')
X('Republic of Bophuthatswana (1977–1994)', '博普塔茨瓦纳共和国（1977—1994年）', 1977, 1994, XA, XA, 'i2_t3', RSA, HSRC,
  R4[0] + 'Bophuthatswana (44,109 km² in scattered blocks; 1,323,315 people in 1980), declared independent on 6 December 1977 under Lucas Mangope; the SADF restored Mangope '
  'within a day of the coup of 10 February 1988, and South Africa removed him on 12 March 1994 after the crisis of 9–11 March',
  R4[1] + '博普塔茨瓦纳（分散之44,109平方公里；1980年1,323,315人），1977年12月6日在卢卡斯·曼戈佩治下被宣布独立；1988年2月10日政变后一日内南非国防军使曼戈佩复位，1994年3月9—11日危机后南非于3月12日撤换之')
X('Republic of Venda (1979–1994)', '文达共和国（1979—1994年）', 1979, 1994, XA, XA, 'i2_t3', RSA, HSRC,
  R4[0] + 'Venda (7,410 km²; 315,545 people in 1980), declared independent on 13 September 1979 under Patrick Mphephu; Gabriel Ramushwana\'s military coup of 5 April 1990 '
  'stood. It is not the Venda Kingdom of 1864–1898 (P02388)', R4[1] + '文达（7,410平方公里；1980年315,545人），1979年9月13日在帕特里克·姆佩普治下被宣布独立；加布里埃尔·拉穆什瓦纳1990年4月5日之军事政变得以维持。'
  '其非1864—1898年之文达王国（P02388）')
X('Republic of Ciskei (1981–1994)', '西斯凯共和国（1981—1994年）', 1981, 1994, XA, XA, 'i2_t3', RSA, HSRC,
  R4[0] + 'The Ciskei (about 9,000 km²; 677,920 people in 1980), declared independent on 4 December 1981 under Lennox Sebe, with the CNIP the only legal party (1978–1990); '
  'Oupa Gqozo\'s coup of 4 March 1990 stood; the Bisho massacre (7 September 1992)', R4[1] + '西斯凯（约9,000平方公里；1980年677,920人），1981年12月4日在伦诺克斯·塞贝治下被宣布独立，西斯凯民族独立党为唯一合法政党（1978—1990年）；'
  '奥帕·格科佐1990年3月4日之政变得以维持；比绍屠杀（1992年9月7日）')

# ------------------------------------------------------------------ 9. administrations (W10; S335 C046)
AD = []
AD.append(d.add_administration(name_en='Union of South Africa (dominion, 1910–1931)', name_zh='南非联邦（自治领，1910—1931年）', type='colony', start=1910, end=1931,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id='', present_day_codes='ZAF', wikidata='', certainty=CT, source=SRC[UNI],
    note_en='W10 (S343): the self-governing dominion formed on 31 May 1910 from the Cape, Natal (A0781), the Transvaal (A0795) and the Orange River Colony (A0796) under the South '
            'Africa Act 1909, with Botha, Smuts and Hertzog as prime ministers, the conquest of German South West Africa (1915; A0798), the Rand Revolt (1922) and the Balfour '
            'Declaration (1926), until the Statute of Westminster took effect (11 December 1931; I2 T1, S62), when the Union began (P01058). Counted with the United Kingdom (§7b D2), '
            'as the Commonwealth of Australia to 1942 (A0219).',
    note_zh='W10（S343）：依《1909年南非法》于1910年5月31日由开普、纳塔尔（A0781）、德兰士瓦（A0795）与奥兰治河殖民地（A0796）组成之自治领，博塔、史末资与赫尔佐格相继任总理，征服德属西南非洲'
            '（1915年；A0798），兰德起义（1922年）与贝尔福宣言（1926年），至《威斯敏斯特法》生效（1931年12月11日；I2 T1，S62），联邦（P01058）自此开始。计入英国（§7b D2），同澳大利亚联邦至1942年（A0219）。'))
AD.append(d.add_administration(name_en='Swaziland under the South African Republic (1895–1902)', name_zh='南非共和国治下之斯威士兰（1895—1902年）', type='protectorate', start=1895, end=1902,
    start_precision=XA, end_precision=XA, admin_polity_ids=ZAR, native_polity_id=SWK, present_day_codes='SWZ', wikidata='', certainty=CT, source=SRC[SWZ],
    note_en='W10 (S343; S335 C046): the protectorate of the South African Republic under the convention of 10 December 1894, its special commissioner Krogh taking over the '
            'administration on 21 February 1895 (the end of the Swazi Kingdom, P02381), with Ngwane V (Bhunu) and the regent Labotsibeni reigning under it; the Boer officials left at '
            'the outbreak of war (October 1899) and the Swazi governed themselves until the British took over after the Peace of Vereeniging (June 1902; WorldStatesmen "21 Feb 1895 - '
            'Jun 1902"). Counted with the South African Republic (P01010).',
    note_zh='W10（S343；S335 C046）：依1894年12月10日公约之南非共和国保护地，其特别专员克罗格于1895年2月21日接管行政（斯威士王国P02381终止），恩圭尼五世（布努）与摄政拉博齐贝尼于其下在位；'
            '战争爆发时（1899年10月）布尔官员撤离，斯威士人自治，至《弗里尼欣和约》后英国接管（1902年6月；WorldStatesmen“1895年2月21日—1902年6月”）。计入南非共和国（P01010）。'))
AD.append(d.add_administration(name_en='Swaziland (British protectorate, 1902–1968)', name_zh='斯威士兰（英国保护地，1902—1968年）', type='protectorate', start=1902, end=1968,
    start_precision=XA, end_precision=XA, admin_polity_ids=UK, native_polity_id=SWK, present_day_codes='SWZ', wikidata='', certainty=CT, source=SRC[SWZ],
    note_en='W10 (S343; S335 C046): Swaziland administered by the British "by virtue of the conquest and annexation of the South African Republic" from 6 July 1902, under the '
            'Governor of the Transvaal (order-in-council of 1903) and from 1906 the High Commissioner through a resident commissioner, the land partition of 1907, "a protectorate '
            'which approximated in constitutional status a crown colony" (Privy Council, 1926), the Ngwenyama\'s powers restored in 1951, the protected state with Sobhuza II as '
            'king (25 April 1967), until independence (6 September 1968, P01218).',
    note_zh='W10（S343；S335 C046）：自1902年7月6日起英国“凭借征服并兼并南非共和国”治理斯威士兰，先隶德兰士瓦总督（1903年枢密令），1906年起由高级专员经驻扎专员治理，1907年土地划分，'
            '“宪制地位近于王室殖民地之保护地”（枢密院，1926年），1951年恢复恩圭尼亚马之权力，1967年4月25日成为受保护国、索布扎二世为国王，至独立（1968年9月6日，P01218）。'))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21; the A7 screen, S335)
for pid_, name, rel_, q, nen, nzh in [
        (UNI, 'South Africa', 'part', 'Q258', 'The layer 1932–2024 (peak 2,060.7 thousand km², with South West Africa) covers the Union and the Republic; this polity is 1931–1961 (date_check: start +1)',
         '图层1932—2024年（峰值2,060.7千平方公里，含西南非洲）涵盖联邦与共和国；本政体为1931—1961年（date_check：起始+1）'),
        (RSA, 'South Africa', 'part', 'Q258', 'The layer 1932–2024 includes the Union\'s years; this polity is from 1961', '图层1932—2024年含联邦之年份；本政体自1961年起'),
        (LSO, 'Lesotho', 'same', 'Q1013', 'Layer 1967–2024 (31.7); the data has 1966– (date_check: start +1)', '图层1967—2024年（31.7）；本数据自1966年起（date_check：起始+1）'),
        (BWA, 'Republic of Botswana', 'same', 'Q963', 'Layer 1967–2024 (577.5); the data has 1966– (date_check: start +1)', '图层1967—2024年（577.5）；本数据自1966年起（date_check：起始+1）'),
        (SWZ, 'Eswatini', 'same', 'Q1050', 'Layer 1969–2024 (17.3); the data has 1968– (date_check: start +1); the layer "Swaziland" 1885–1907 overlaps P02381 and the protectorates',
         '图层1969—2024年（17.3）；本数据自1968年起（date_check：起始+1）；图层“Swaziland”1885—1907年与P02381及保护地重叠'),
        (NAM, 'Namibia', 'same', 'Q1030', 'Layer 1990–2024 (832.4)', '图层1990—2024年（832.4）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. flags (§7c): the national flags (Commons files checked through the enwiki API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (UNI, 1931, 1961, 'Flag of South Africa (1928–1994).svg', 'Flag of South Africa', '南非国旗', CT, 'The orange-white-blue flag with the Union Jack and the two republics\' flags, adopted on 31 May 1928, '
         'flown with the Union Jack until 1957 (enwiki; WorldStatesmen)', '饰英国国旗与两共和国旗帜之橙白蓝旗，1928年5月31日采用，至1957年与英国国旗并用（英文维基；WorldStatesmen）'),
        (RSA, 1961, 1994, 'Flag of South Africa (1928–1994).svg', 'Flag of South Africa', '南非国旗', CT, 'The flag of 1928, kept by the republic to 27 April 1994', '1928年之国旗，共和国沿用至1994年4月27日'),
        (RSA, 1994, '', 'Flag of South Africa.svg', 'Flag of South Africa', '南非国旗', CT, 'The six-colour flag proclaimed on 20 April and adopted on 27 April 1994 (enwiki)', '六色国旗，1994年4月20日宣布、4月27日采用（英文维基）'),
        (LSO, 1966, 1987, 'Flag of Lesotho (1966–1987).svg', 'Flag of Lesotho', '莱索托国旗', CT, 'Blue with a white mokorotlo, green and red, introduced on 4 October 1966 (enwiki)', '蓝底白色莫科罗特洛帽及绿、红条，1966年10月4日启用（英文维基）'),
        (LSO, 1987, 2006, 'Flag of Lesotho (1987–2006).svg', 'Flag of Lesotho', '莱索托国旗', CT, 'The Military Council\'s flag with the Basotho shield, adopted on 20 January 1987 (enwiki)', '军事委员会之国旗，饰巴索托盾牌，1987年1月20日采用（英文维基）'),
        (LSO, 2006, '', 'Flag of Lesotho.svg', 'Flag of Lesotho', '莱索托国旗', CT, 'Blue, white and green with a black mokorotlo, adopted on 4 October 2006 (enwiki)', '蓝、白、绿三色饰黑色莫科罗特洛帽，2006年10月4日采用（英文维基）'),
        (BWA, 1966, '', 'Flag of Botswana.svg', 'Flag of Botswana', '博茨瓦纳国旗', CT, 'Light blue with a black band edged in white, adopted at independence (30 September 1966)', '浅蓝底饰白边黑带，独立时采用（1966年9月30日）'),
        (SWZ, 1968, '', 'Flag of Eswatini.svg', 'Flag of Eswatini', '埃斯瓦蒂尼国旗', CT, 'The shield and spears on a crimson band, hoisted on 25 April 1967 and adopted on 6 October 1968; '
         'the tassels drawn black in some versions from 2011 (enwiki)', '深红带上饰盾与矛，1967年4月25日升起，1968年10月6日采用；2011年起部分版本流苏绘为黑色（英文维基）'),
        (NAM, 1990, '', 'Flag of Namibia.svg', 'Flag of Namibia', '纳米比亚国旗', CT, 'Blue, red and green with a golden sun, adopted at independence (21 March 1990)', '蓝、红、绿三色饰金色太阳，独立时采用（1990年3月21日）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
TINY = g('D', 'Small defence force.', '小规模国防军。')
ZEC = g('B', 'Africa\'s industrial economy: gold, mining, manufacturing.', '非洲之工业经济：黄金、采矿与制造业。')
ZMIL = g('B', 'The strongest army in Africa.', '非洲最强之军队。')
ZTEC = g('B', 'Advanced industry and science for Africa.', '在非洲属先进之工业与科学。')
ZCU = g('C', 'Literature and press in two languages; censorship.', '两种语言之文学与报刊；审查。')
APA = g('D', 'Racial segregation and dispossession.', '种族隔离与剥夺。')
RT = {
  UNI: [CC(g('B', 'Gold-mining economy recovered after leaving gold.', '放弃金本位后金矿经济复苏。'), g('C', 'Small standing force.', '小规模常备军。'), ZCU, ZTEC,
           g('C', 'Parliamentary rule for a white electorate.', '为白人选民之议会统治。'), g('D', 'Segregation; poor whites and black workers.', '隔离；贫穷白人与黑人劳工。')),
        CC(g('B', 'War industry and growth.', '战时工业与增长。'), g('B', 'Fought in Africa and Italy.', '转战非洲与意大利。'), ZCU, ZTEC,
           g('C', 'Parliamentary rule for a white electorate.', '为白人选民之议会统治。'), g('D', 'Segregation and migrant labour.', '隔离与移民劳工。')),
        CC(ZEC, g('C', 'Small army.', '小规模军队。'), ZCU, ZTEC, g('D', 'Apartheid state; voters struck off.', '种族隔离国家；选民被除名。'), APA)],
  RSA: [CC(ZEC, g('B', 'Rapid rearmament.', '快速重整军备。'), ZCU, ZTEC, g('D', 'Apartheid; bans and detentions.', '种族隔离；查禁与拘押。'), APA),
        CC(ZEC, ZMIL, ZCU, ZTEC, g('D', 'Apartheid; homelands, Soweto.', '种族隔离；黑人家园，索韦托。'), APA),
        CC(ZEC, ZMIL, ZCU, ZTEC, g('D', 'Apartheid and "total strategy".', '种族隔离与“总体战略”。'), APA),
        CC(g('C', 'Sanctions, debt crisis, recession.', '制裁、债务危机与衰退。'), ZMIL, ZCU, ZTEC, g('D', 'Emergency rule and detentions.', '紧急状态统治与拘押。'), g('D', 'Township revolt and repression.', '黑人城镇反抗与镇压。')),
        CC(g('C', 'Recession and sanctions ending.', '衰退与制裁解除。'), ZMIL, ZCU, ZTEC, g('C', 'Negotiated transition.', '谈判过渡。'), g('D', 'Political violence.', '政治暴力。')),
        CC(g('B', 'Recovery after sanctions.', '制裁后复苏。'), g('B', 'Integrated defence force.', '整合之国防军。'), g('B', 'Rainbow-nation culture.', '“彩虹之国”文化。'), ZTEC,
           g('B', 'Democratic government of national unity.', '民主之民族团结政府。'), g('C', 'Deep inequality.', '严重不平等。')),
        CC(g('B', 'Steady growth.', '稳定增长。'), g('C', 'Armed forces declining.', '军力下降。'), g('B', 'Lively culture and media.', '活跃之文化与媒体。'), ZTEC,
           g('B', 'Constitutional democracy.', '宪政民主。'), g('C', 'AIDS crisis; inequality.', '艾滋病危机；不平等。')),
        CC(g('C', 'Slow growth; power cuts.', '增长缓慢；停电。'), g('C', 'Armed forces declining.', '军力下降。'), g('B', 'Lively culture and media.', '活跃之文化与媒体。'), ZTEC,
           g('C', 'State capture and corruption.', '国家俘获与腐败。'), g('C', 'Unemployment and inequality.', '失业与不平等。')),
        CC(g('C', 'Stagnation and load-shedding.', '停滞与限电。'), g('C', 'Underfunded forces.', '经费不足之军队。'), g('B', 'Lively culture and media.', '活跃之文化与媒体。'), ZTEC,
           g('C', 'Democracy; weakened institutions.', '民主；制度受损。'), g('C', 'Unemployment; unrest of 2021.', '失业；2021年骚乱。')),
        CC(g('C', 'Weak growth; reforms.', '增长疲弱；改革。'), g('C', 'Underfunded forces.', '经费不足之军队。'), g('B', 'Lively culture and media.', '活跃之文化与媒体。'), ZTEC,
           g('B', 'Coalition under constitutional rule.', '宪政下之联合政府。'), g('C', 'Unemployment and inequality.', '失业与不平等。'))],
  LSO: [CC(POOR, TINY, OR, OR, g('C', 'Parliamentary monarchy.', '议会君主制。'), POOR),
        CC(g('D', 'Migrant remittances; poverty.', '侨汇；贫困。'), TINY, OR, OR, g('D', 'Rule by decree after a stolen vote.', '窃取选举后以法令统治。'), POOR),
        CC(POOR, TINY, OR, OR, g('D', 'Military junta.', '军政府。'), POOR),
        CC(g('D', 'Water project; poverty.', '水利工程；贫困。'), TINY, OR, OR, g('D', 'Mutinies and a royal coup.', '哗变与王室政变。'), POOR),
        CC(g('D', 'Textiles; poverty.', '纺织业；贫困。'), TINY, OR, OR, g('C', 'Elected governments after intervention.', '干预后之民选政府。'), g('D', 'AIDS epidemic.', '艾滋病流行。')),
        CC(POOR, TINY, OR, OR, g('D', 'Unstable coalitions; coup attempt.', '不稳定联合政府；政变未遂。'), g('D', 'AIDS and poverty.', '艾滋病与贫困。')),
        CC(POOR, TINY, OR, OR, g('C', 'Elected coalition.', '民选联合政府。'), POOR)],
  BWA: [CC(g('C', 'Cattle; diamonds discovered.', '畜牧；发现钻石。'), TINY, OR, OR, g('B', 'Stable multiparty democracy.', '稳定之多党民主。'), POOR),
        CC(g('B', 'Diamond-led boom.', '钻石带动之繁荣。'), TINY, OR, OR, g('B', 'Stable multiparty democracy.', '稳定之多党民主。'), g('C', 'Rising welfare.', '福利提升。')),
        CC(g('B', 'Upper-middle-income economy.', '中高收入经济。'), TINY, OR, OR, g('B', 'Stable democracy, little corruption.', '稳定民主，腐败少。'), g('C', 'AIDS epidemic treated.', '艾滋病得到治疗。')),
        CC(g('C', 'Diamond slump.', '钻石低迷。'), TINY, OR, OR, g('B', 'Stable democracy.', '稳定民主。'), g('C', 'Inequality and unemployment.', '不平等与失业。')),
        CC(g('C', 'Diamond slump.', '钻石低迷。'), TINY, OR, OR, g('B', 'Peaceful change of government.', '和平之政府更替。'), g('C', 'Inequality and unemployment.', '不平等与失业。'))],
  SWZ: [CC(POOR, TINY, OR, OR, g('C', 'Parliamentary monarchy.', '议会君主制。'), POOR),
        CC(g('C', 'Sugar and timber exports.', '糖与木材出口。'), TINY, OR, OR, g('D', 'Royal rule by decree.', '王室法令统治。'), POOR),
        CC(g('C', 'Sugar and timber exports.', '糖与木材出口。'), TINY, OR, OR, g('D', 'Palace struggle in the regency.', '摄政期间之宫廷斗争。'), POOR),
        CC(g('C', 'Manufacturing; sanctions-busting.', '制造业；规避制裁。'), TINY, OR, OR, g('D', 'Absolute monarchy, parties banned.', '绝对君主制，禁止政党。'), g('D', 'AIDS epidemic.', '艾滋病流行。')),
        CC(g('C', 'Lower-middle-income economy.', '中低收入经济。'), TINY, OR, OR, g('D', 'Absolute monarchy; repression of 2021.', '绝对君主制；2021年镇压。'), g('D', 'AIDS and inequality.', '艾滋病与不平等。'))],
  NAM: [CC(g('C', 'Mining and fishing.', '采矿与渔业。'), g('C', 'Small but active army.', '小而活跃之军队。'), OR, OR, g('C', 'Dominant-party democracy.', '一党独大之民主。'), g('D', 'Inequality and AIDS.', '不平等与艾滋病。')),
        CC(g('C', 'Mining growth.', '采矿增长。'), TINY, OR, OR, g('C', 'Dominant-party democracy.', '一党独大之民主。'), g('C', 'Inequality.', '不平等。')),
        CC(g('C', 'Recession; oil finds.', '衰退；发现石油。'), TINY, OR, OR, g('C', 'Democracy; Fishrot scandal.', '民主；鱼腐丑闻。'), g('C', 'Inequality.', '不平等。')),
        CC(g('C', 'Mining; oil and hydrogen hopes.', '采矿；石油与氢能前景。'), TINY, OR, OR, g('C', 'Dominant-party democracy.', '一党独大之民主。'), g('C', 'Inequality.', '不平等。'))]}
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

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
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
