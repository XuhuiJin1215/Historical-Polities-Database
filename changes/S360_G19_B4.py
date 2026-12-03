"""S360 — S3-G19-B4: the Federal Republic of Central America (P00963), Guatemala (P00990), Honduras (P00991) and Belize (P01282) re-phased and
their ruler lists checked; the Greater Republic of Central America (S356 C042) tested and added as a confederation (I5 v1.12 step 1) with Honduras's
dependency gap for its membership (step 2; the Bolivia precedent, S58 D10); the abortive unions of 1842–1844 and 1852 recorded; the Baymen's
settlement and the Colony of British Honduras, the British posts and colony on the Bay Islands and the American Swan Islands as administrations (W10).
Standards v1.66 (S51: a declaration of independence starts a polity; S53: the founding regime; v1.9: one republic through its constitutions and civil
wars; I5 v1.12; §3.3a dependency gaps; S309 D1; the S328 labels; A.3 roles; the S355 D4 election rule for the realm).
Every ruler row checked against the English Wikipedia ("List of heads of state of the Federal Republic of Central America", "President of
Guatemala", "List of presidents of Honduras", "Governor-General of Belize", "List of prime ministers of Belize") and an independent list:
WorldStatesmen "Guatemala" (Guatemala.htm: Central America, Guatemala, Los Altos), "Honduras" (Honduras.htm: Honduras, Black River, the Bay
Islands, the Swan Islands) and "Belize" (Belize.html), read 2026-12-01; offices after June 2026 checked by web search (Arévalo, Asfura and Briceño in
office in November 2026).
PROPOSED 2026-12-01 (S360); DECIDED 2026-12-01: D1–D12 all a; applied the same day. Report notes/sessions/2026-12-01-S360-G19-B4.md. Templates: changes/S359_G19_B3.py, changes/S355_G18_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Federal Republic's end: 'a' kept at 1841 (disputed): El Salvador, the last member, declared itself a republic on 30 January – 2 February
     1841; Vigil's federal government sat at San Salvador until March 1840 | 'b' 1840 (Morazán's defeat at Guatemala City and Vigil's last day,
     March 1840; El Salvador's start moved to 1840 in B5).
  D2 The Federal Republic's phases: 'a' four: the constituent assembly and its triumvirates (gov.provisional, no ruler rows, A.3), Arce and the civil
     war, Morazán's federation, the dissolution from Nicaragua's exit (April 1838) | 'b' three (the dissolution kept in Morazán's phase; −1 phase).
  D3 Carrera before 1844 and in 1849–1851: 'a' entered as effective ruler (commander-in-chief) beside Rivera Paz (17 April 1839 – 14 December 1844)
     and Paredes (1849 – 6 November 1851), probable | 'b' not entered (−2 rows).
  D4 Guatemala's phases: 'a' eighteen by government type (Carrera's life presidency 1851–1865, Barrios 1873–1885, Estrada Cabrera 1898–1920 and Ubico
     1931–1944 gov.personalist; the army's governments 1963–1966 and 1970–1986 gov.military; Castillo Armas's Liberation 1954–1958 gov.auth) |
     'b' the army's presidents of 1970–1982 elected in managed elections kept gov.rep.presidential (1970–1982 and 1982–1986 split; +1 phase).
  D5 Honduras's phases: 'a' fifteen by government type (Carías 1933–1949 and Lozano 1954–1956 gov.personalist; the juntas and generals of 1956–1957,
     1963–1971 and 1972–1982 gov.military; Micheletti's interim government 2009–2010 gov.provisional) | 'b' 2009–2010 kept inside the republic of
     1982 (−1 phase).
  D6 The Greater Republic of Central America (S356 C042): 'a' added (P02459, 15 September 1896 – 29 November 1898): the Diet of the Treaty of Amapala
     exercised the members' "transient sovereignty" (foreign relations), received and sent envoys and signed conventions, and the United States
     recognised it (I5 v1.12 step 1); Honduras's membership is a dependency gap 1896–1898 (step 2, V3; as Bolivia in the Peru–Bolivian Confederation,
     S58 D10); El Salvador and Nicaragua get the same in B5 | 'b' recorded (non_polity: a diet without an army, revenue or executive; the members'
     spans kept whole; −1 polity, −1 phase, Honduras +0 gaps).
  D7 Rows found in one list only: 'a' entered as acting rows, probable: Francisco Cruz Castro (1869–1870, enwiki), Rosendo Agüero (1893, WorldStatesmen),
     Francisco Bueso (1924, enwiki); the rival governments in dissidence of a month or more entered as disputed rows: Xatruch (1871), José María
     Medina (1875–1876, WorldStatesmen), Carías (1924) | 'b' none of them (−6 rows; Xatruch deleted).
  D8 Collective executives: 'a' no ruler rows for the triumvirates of 1823–1825, the Diet of 1896–1898, the councils of ministers of Honduras, the
     Revolutionary Junta of 1944–1945, the junta of 1907 (rotating chair) and the military junta of 1956–1957 (A.3; S359 D2 a) | 'b' the junta
     chairmen named by enwiki entered (Oquelí Bustillo 1907; +1 row).
  D9 Honduras in 2009: 'a' Micheletti entered as head of state (disputed); Zelaya's term ends at the coup (28 June 2009), his claim noted (he held no
     territory; the Venezuelan interim government reading, X1529) | 'b' Zelaya kept as disputed president to 27 January 2010 (+1 row).
  D10 Belize's phases: 'a' five, at the elections that began or ended a decade-long tenure (S355 D4 rule): 1984, 1998, 2008, 2020 | 'b' two (1981–1998,
      1998–; −3 phases).
  D11 The abortive unions (Confederation of Central America, 1842–1844, and the Federation of 1852): 'a' recorded i3 (X1592): the Supreme Delegate
      sat from March to December 1844 without the members' armies or revenue, the Federation of 1852 for a month | 'b' tested as confederations in B5.
  D12 Administrations (W10): 'a' the Baymen's settlement (c. 1638–1862), the Colony of British Honduras (1862–1981), British Roatán (1742–1752), the
      British Bay Islands (1841–1861) and the American Swan Islands (1863–1972) | 'b' the Swan Islands not entered (an uninhabited guano claim; −1).
Run from the repo root:  python changes/S360_G19_B4.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S360')
DATE = '2026-12-01'
W = 'enwiki'
FED, GTM, HND, BLZ = 'P00963', 'P00990', 'P00991', 'P01282'
OLD = (FED, GTM, HND, BLZ)
CAS, ENG, GBR, USA, MXE, SLV, NIC, CRI = 'P00579', 'P00487', 'P00859', 'P00895', 'P00961', 'P00995', 'P00986', 'P01002'
TAG = ('S3-G19-B4 (S360): ', 'S3-G19-B4（S360）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.central_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    CAW=('enwiki_central_america_g19b4', 'English Wikipedia, "List of heads of state of the Federal Republic of Central America", "Federal Republic of '
         'Central America", "Act of Independence of Central America", "Central America under Mexican rule", "Constitution of the Federal Republic of '
         'Central America", "First Central American Civil War", "Second Central American Civil War", "Greater Republic of Central America", '
         '"Constitution of the Greater Republic of Central America", "Rafael Carrera" (built-in browser, through the API, S360)',
         'https://en.wikipedia.org/wiki/Federal_Republic_of_Central_America',
         'The triumvirates of 10 July 1823 – 29 April 1825; Arce 29 April 1825 – 14 February 1828; Beltranena "Interim President" 14 February 1828 – 13 '
         'April 1829; Morazán "De Facto President" 13 April – 25 June 1829; Barrundia "Interim President" 25 June 1829 – 16 September 1830; Morazán 16 '
         'September 1830 – 16 September 1834 and 14 February 1835 – 1 February 1839; Salazar "Interim President" 16 September 1834 – 14 February 1835; '
         'Vigil "Interim President" 1 February 1839 – 31 March 1840. The Greater Republic "was a short-lived political union between El Salvador, '
         'Honduras, and Nicaragua, lasting from 1896 to 1898"; Treaty of Amapala art. I: the three republics "shall hereafter form a single political '
         'entity for the exercise of sovereignty as regards their intercourse with foreign nations"; art. II: they "do not ... renounce their autonomy '
         'and independence as regards the direction of their internal affairs"; art. III: "a diet composed of one member and one substitute"; '
         '"formally confirmed" 15 September 1896; "U.S. president Grover Cleveland recognized the nation on 24 December 1896"; the constitution of '
         'the United States of Central America and the Executive Federal Council (1 November 1898); dissolved 29 November 1898 after Regalado\'s coup '
         '(13 November 1898); area 263,907 km², "1898 estimate: 1,720,000". Carrera "became de facto ruler of much of Guatemala"; "Carrera reinstated '
         'Rivera Paz as Head of State of Guatemala"; "Back in Guatemala City within a few months, Carrera was commander-in-chief" (1849); "In 1854 ... '
         'Carrera was declared \'supreme and perpetual leader of the nation\' for life".'),
    GTW=('enwiki_guatemala_g19b4', 'English Wikipedia, "President of Guatemala" (the list of presidents), "Guatemala", "History of Guatemala", '
         '"Demographics of Guatemala", "Flag of Guatemala", "1871 Guatemalan Revolution", "Guatemalan Revolution", "1954 Guatemalan coup d\'état", '
         '"Guatemalan Civil War", "Guatemalan genocide", "1993 Guatemalan constitutional crisis" and the event articles named in the script (built-in '
         'browser, through the API, S360)', 'https://en.wikipedia.org/wiki/President_of_Guatemala',
         'Rivera Paz 3 December 1839 – 25 February 1842 and 14 May 1842 – 14 December 1844; López "Acting" 25 February – 14 May 1842; Carrera 14 December '
         '1844 – 16 August 1848 and 6 November 1851 – 14 April 1865; Martínez, Escobar and Paredes 1848–1851; Aycinena "Acting" 14 April – 24 May 1865; '
         'Cerna 24 May 1865 – 29 June 1871; García Granados 29 June 1871 – 4 June 1873; Barrios 4 June 1873 – 2 April 1885; Barillas 6 April 1885 – 15 '
         'March 1892; Reina Barrios to 8 February 1898; Estrada Cabrera 8 February 1898 – 15 April 1920; Herrera to 10 December 1921; Orellana to 26 '
         'September 1926; Chacón to 12 December 1930; Reina Andrade "Acting" 2 January – 14 February 1931; Ubico 14 February 1931 – 1 July 1944; Ponce '
         'Vaides 4 July – 20 October 1944; "Revolutionary Government Junta" 20 October 1944 – 15 March 1945; Arévalo, Árbenz (deposed 27 June 1954); '
         'Castillo Armas 8 July 1954 – 26 July 1957; González López, Flores Avendaño, Ydígoras (deposed 31 March 1963), Peralta Azurdia, Méndez '
         'Montenegro, Arana, Laugerud, Lucas (deposed 23 March 1982), Ríos Montt (deposed 8 August 1983), Mejía Víctores, Cerezo, Serrano (resigned 1 '
         'June 1993), de León Carpio, Arzú, Portillo, Berger, Colom, Pérez Molina (resigned 3 September 2015), Maldonado, Morales, Giammattei, "Bernardo '
         'Arévalo ... 14 January 2024 – Incumbent (Term ends on 14 January 2028)"; populations 1778 396,149, 1880 1,224,602, 1893 1,364,678, 1921 '
         '2,004,900 and the yearly series from 1930 (1940 2,200,000; 1950 3,146,000; 1985 7,920,000; 2000 11,204,000; 2018 census 16,346,950); flags of '
         '1838–1843, 1843–1851, 1851–1858, 1858–1871, 1871–1968, 1968–1997 and 1997 ("The Guatemalan flag has changed throughout history, arriving to '
         'its current design in 1997").'),
    HNW=('enwiki_honduras_g19b4', 'English Wikipedia, "List of presidents of Honduras", "Honduras", "History of Honduras", "History of Honduras '
         '(1932–1982)", "Demographics of Honduras", "Flag of Honduras", "Bay Islands Department", "Swan Islands, Honduras", "2009 Honduran coup '
         'd\'état" and the event articles named in the script (built-in browser, through the API, S360)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Honduras',
         'The heads of state from Dionisio de Herrera (1824) to José Lino Matute (12 November 1838 – 9 January 1839); the presidents from Molina (11 '
         'January – 13 April 1839) to "Nasry Asfura ... 27 January 2026 – Incumbent (Term ends on 27 January 2030)", with the acting presidents (Guerrero '
         '27 April – 10 August 1839; Cruz Castro "Provisional President" 5 September 1869 – 14 January 1870; Bueso 10 March – 27 April 1924), the '
         'Councils of Ministers, Oquelí Bustillo "Chairman of the Provisional Government Junta" (1907), Lozano "Supreme Head of State" (1954–1956), the '
         '"Military Junta" (21 October 1956 – 21 December 1957), López Arellano and Melgar Castro as "Head of State", Paz García "Provisional President" '
         '(1978–1982) and Micheletti "(Disputed)" (28 June 2009 – 27 January 2010); populations 1801 128,453, 1881 307,289, 1887 331,917, 1895 398,877, '
         '1910 553,446, 1916 605,997, 1926 700,811, 1930 854,184, 1935 962,000 and the UN series from 1950 (1,487,000) to 2020 (9,905,000); the flag "On '
         '7 March 1866 five blue stars were placed on the flag", turquoise from 27 January 2022, "On 27 January 2026, the flag returned officially to the '
         'previously used navy blue"; the Bay Islands ceded by the Treaty of Comayagua; the Swan Islands under the Guano Islands Act until 1972.'),
    BZW=('enwiki_belize_g19b4', 'English Wikipedia, "Belize", "British Honduras", "History of Belize", "Governor-General of Belize", "List of prime '
         'ministers of Belize", "Demographics of Belize", "Flag of Belize", the general elections of 1984, 1998, 2008 and 2020 (built-in browser, '
         'through the API, S360)', 'https://en.wikipedia.org/wiki/Governor-General_of_Belize',
         'Governors-general Gordon 21 September 1981 – 17 November 1993, Young to 30 April 2021, Leslie "Acting" 30 April – 27 May 2021 (27 days), '
         'Tzalam 27 May 2021 – incumbent; prime ministers Price 12 September 1981 – 17 December 1984, Esquivel to 7 September 1989, Price to 13 July 1993, '
         'Esquivel to 28 August 1998, Musa to 8 February 2008, Barrow to 12 November 2020, Briceño 12 November 2020 – incumbent (elected 2020 and 2025); '
         'the yearly population series (1981 148,000; 1990 189,000; 2000 249,765; 2010 323,598; 2022 397,484); the flag "adopted on 21 September 1981", '
         '"no standardised specifications ... until 2019".'),
    WSG=('worldstatesmen_guatemala_g19b4', 'WorldStatesmen, "Guatemala" (Guatemala.htm: the chronology, the Kingdom of Guatemala, Central America with '
         'the unions of 1844, 1852, 1896–1898 and 1921–1922, Guatemala, Los Altos, Santo Tomás), read 2026-12-01 (S360)', 'https://www.worldstatesmen.org/Guatemala.htm',
         '"1 Jul 1823 ... form a federation"; "22 Nov 1824 Federal Republic of Central America"; "2 May 1838 Nicaragua exits the Federation"; "26 Oct 1838 '
         'Honduras exits"; "15 Nov 1838 Costa Rica exits"; "17 Apr 1839 Guatemala exits the Federation"; "Mar 1840 Federation effectively dissolved after '
         'successive secessions of the states"; "2 Feb 1841 El Salvador becomes a republic (officially end of the federation)"; "29 Mar 1844 - 1 Dec 1844 '
         'Abortive attempt to create a Confederation of Central America"; "13 Oct 1852 - 10 Nov 1852 Abortive attempt to create a Federation"; "15 Sep '
         '1896 Republic of Greater Central America ... provisional federal authority is constituted at a meeting in San Salvador"; "25 Nov 1898 El '
         'Salvador resumes full sovereignty", "29 Nov 1898 Honduras resumes full sovereignty", "30 Nov 1898 Federation is dissolved"; the Diet of 15 '
         'September 1896 – 1 November 1898 (Castellanos president from 17 September 1896) and the Federal Executive Council (1–29 November 1898); the '
         'Supreme Executive Power "[three members, presidency rotated monthly]"; Arce to 13 April 1829; Morazán "General in Chief of the Allied Armies '
         'Protectors of the Law"; Vigil "(acting)" 1 February 1839 – March 1840; the Guatemalan chiefs and presidents with day dates (Rivera Paz '
         '"acting" chief from 13 April 1839; López "acting for Rivera Paz" from 14 December 1841; Estrada Cabrera "acting to 21 Mar 1898"; the '
         'Revolutionary Government Junta of Arana, Árbenz and Toriello; Peralta Azurdia "Chief of government to 5 May 1966 and then Chief of State"; '
         'Ríos Montt "president of the military junta to 9 Jun 1982"; Mejía Victores "Chief of State"; Serrano to 5 June 1993; "15 Jan 2024 - César '
         'Bernardo Arévalo de León"); "Capital: San Salvador, El Salvador 1835-1840; (Sonsonate, El Salvador 1834-1835; Guatemala City, Guatemala '
         '1821-1834"; "Population: 1,900,000 (1839 est.)"; Guatemala "Ethnic groups: Mestizo ... 56%, Maya 41.7% ... (2018)", "Religions: Evangelical '
         '45.7%, Roman Catholic 42.4% ... (2023)".'),
    WSH=('worldstatesmen_honduras_g19b4', 'WorldStatesmen, "Honduras" (Honduras.htm: the chronology, Comayagua, Tegucigalpa, Honduras, Black River, the '
         'Bay Islands, the Swan Islands), read 2026-12-01 (S360)', 'https://www.worldstatesmen.org/Honduras.htm',
         '"22 Nov 1824 - 26 Oct 1838 Constituent state of the Central American Federation"; "15 Nov 1838 Independence of Honduras from the government '
         'of Central America and other states and governments is reaffirmed"; "15 Sep 1896 - 30 Nov 1898 Part of later aborted attempt at recreating a '
         'Central American Federation"; "28 Mar 1911 - 12 Sep 1919 U.S. protectorate"; the chiefs and presidents with day dates, the Councils of '
         'Ministers, the dissident governments (Xatruch 26 March – 17 May 1871; Medina 16 December 1875 – 8 June 1876; Carías "in dissidence at '
         'Lamaní" 9 February – 28 April 1924), Agüero "acting for Leiva" 9 February – 18 April 1893, Bonilla "governor 1 Nov - 29 Nov 1898", the '
         'Provisional Government Junta of 1907 "(chair rotating every 2 weeks)", the Military Government Junta of 1956–1957, Zelaya "retains '
         'international recognition to 27 Jan 2010", "27 Jan 2026 - Nasry \'Tito\' Juan Asfura Zablah"; the Bay Islands ("11 Apr 1839 ... claimed for '
         'U.K."; "Nov 1841 U.K. asserts sovereignty over Roatán and Bonnacco"; "15 Jun 1852 Colony of the Bay Islands"; "28 Nov 1859 ... ceded to '
         'Honduras ... in the Treaty of Comayagua"; "1 Jun 1861 Honduras takes possession"; "23 Jun 1742 - 1752 Port Royal, on Roatán Island, is '
         're-occupied by the British"); the Swan Islands ("11 Feb 1863 ... annexed by the United States under the Guano Islands Act"; "1 Sep 1972 '
         'Formally restored to Honduras"); "Religions: Protestant Evangelical 55%, Roman Catholic 33.4% ... (2023)"; "Ethnic groups: Mestizo ... 82.9% '
         '... (2013)".'),
    WSB=('worldstatesmen_belize_g19b4', 'WorldStatesmen, "Belize" (Belize.html: the chronology, the superintendents, the lieutenant governors and '
         'governors of British Honduras, the governors-general and prime ministers of Belize), read 2026-12-01 (S360)', 'https://www.worldstatesmen.org/Belize.html',
         '"c.1638 Earliest recorded English settlers to Belize are buccaneers, later known as the Baymen"; "9 Apr 1765 \'Burnaby\'s Code\'"; "10 Mar 1787 '
         'A separate Superintendents of the Settlement in the Bay of Honduras (subordinated to governor of Jamaica)"; "3-10 Sep 1798 Last Spanish attack '
         'on St. George\'s Caye repulsed"; "12 May 1862 British Honduras Colony (subordinate to Jamaica)"; "10 Apr 1871 Crown colony"; "31 Oct 1884 '
         'Separated from Jamaica"; "1 Jan 1964 Self-government achieved"; "1 Jun 1973 Renamed Belize"; "21 Sep 1981 Independence from U.K."; '
         '"24 Nov 1992 Guatemala formally recognizes the independence of Belize"; the governors-general and prime ministers with day dates (Price to 17 '
         'December 1984, Esquivel 17 December 1984 – 7 November 1989, Price to 3 July 1993, Esquivel to 28 August 1998, Musa, Barrow to 12 November 2020, '
         'Briceño); "Ethnic groups: mestizo 52.9%, Creole 25.9%, Maya 11.3%, Garifuna 6.1% ... (2010)"; "Religions: Roman Catholic 40.1%, Protestant '
         '31.5% ... (2010)".'),
    XIN=('central_america_independent_g19b4', 'Central America independent sources (search extracts, 2026-12-01): FRUS 1896 (history.state.gov, nos. '
         '286, 290, 312, 364: the Diet installed at San Salvador "empowered with the foreign representation of the Republics of Nicaragua, Salvador, and '
         'Honduras", the Honduran ministry of foreign affairs "declared suppressed", Cleveland\'s letter to the Diet) and FRUS 1898 no. 106 ("delegated '
         'their transient sovereignty to the diet"); the Treaty of Amapala (sajurin.enriquebolanos.org; Normas Jurídicas de Nicaragua, Justia: "una '
         'sola entidad política para el ejercicio de su soberanía transeúnte", art. 4 on the Diet\'s envoys); the Diet\'s convention with Spain signed at '
         'Guatemala (31 July 1897, ratified by Nicaragua in 1898) and the Primer Congreso Jurídico Centroamericano (Guatemala, 1897), where the '
         '"República Mayor de Centro-América" signed as one party; Encyclopedia.com, "Amapala, Treaties of" (a confederation); Lovell and Lutz, '
         '"Conquest and Population: Maya Demography in Historical Perspective" (LARR, Cambridge Core: Guatemala 1870 1,080,000, 1880 1,224,602, 1921 '
         '2,004,900, 1950 2,870,272 adjusted); Pérez Brignoli, "La población de Centroamérica en el siglo XX" (Diálogos, UCR, 2015); the UCR census '
         'survey (Anuario de Estudios Centroamericanos: the Guatemalan censuses of 1880, 1893 and 1921, the Honduran of 1881 and 1887); CEPAL on the '
         'Honduran counts of 1791 and 1801; the Government of Belize Press Office (2025–2026) and The Rio Times (October–November 2026) on Briceño; '
         'Emisoras Unidas and EFE (November 2026) on Arévalo; La Prensa, EFE and CIDOB (December 2025 – January 2026) on Asfura\'s election and '
         'inauguration', 'https://history.state.gov/historicaldocuments/frus1896/d364',
         'FRUS 1896: "the Central American Diet has been installed in Salvador, empowered with the foreign representation of the Republics of Nicaragua, '
         'Salvador, and Honduras, in conformity with the treaty of Amapala of June 20, 1895"; FRUS 1898: "the States of Honduras, Nicaragua, and El '
         'Salvador delegated their transient sovereignty to the diet of the Greater Republic of Central America"; Lovell and Lutz: indigenous and total '
         'population of Guatemala 1870 (756,000; 1,080,000), 1880 (844,384; 1,224,602), 1921 (1,343,283; 2,004,900), 1940 (1,560,000; 2,400,000); '
         'Belize: "Prime Minister John Briceño told the House of Representatives on Thursday 12 November 2026"; Guatemala: "El presidente Bernardo '
         'Arévalo retomó este lunes, 9 de noviembre, su agenda"; Honduras: Asfura "asumió este martes como nuevo presidente de Honduras para el período '
         '2026-2030" (27 January 2026).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {FED: X2(W, CAW, WSG, XIN), GTM: X2(W, GTW, WSG, XIN), HND: X2(W, HNW, WSH, XIN), BLZ: X2(W, BZW, WSB, XIN)}
GRS = X2(W, CAW, WSG, WSH, XIN)

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('places', source=W, id='place.comayagua', en='Comayagua', zh='科马亚瓜', note_en='The colonial capital of Honduras and the seat of its '
           'governments, alternating with Tegucigalpa, until 1880', note_zh='洪都拉斯殖民时期首府，至1880年为其政府驻地（与特古西加尔巴交替）',
           modern_en='Comayagua', modern_zh='科马亚瓜', country='HND')
d.request_wikidata('places', 'place.comayagua', 'Comayagua')
d.add_term('ethnic_groups', source=W, id='eth.belizean_creole', en='Belizean Creoles', zh='伯利兹克里奥尔人', parent='', note_en='Belizeans of African '
           'and British descent, the Kriol-speaking people of the coast and Belize City', note_zh='非洲与英国后裔之伯利兹人，沿海及伯利兹城操克里奥尔语之民',
           level='people')
d.request_wikidata('ethnic_groups', 'eth.belizean_creole', 'Belizean Creole people')
d.add_term('languages', source=W, id='lang.belizean_creole', en='Belizean Kriol', zh='伯利兹克里奥尔语', parent='lang.germanic', note_en='The '
           'English-based creole of Belize, its lingua franca', note_zh='伯利兹之英语基础克里奥尔语，该国通用语', level='language', iso639_3='bzj')
d.request_wikidata('languages', 'lang.belizean_creole', 'Belizean Creole')
for tid, en, zh, nen, nzh in [
        ('title.general_in_chief_of_the_allied_army', 'General in Chief of the Allied Army Protector of the Law', '护法联军总司令', 'Morazán\'s title as '
         'the head of the federation after the fall of Guatemala City (April–June 1829)', '危地马拉城陷落后莫拉桑作为联邦首脑之称号（1829年4—6月）'),
        ('title.supreme_head_of_state', 'Supreme Head of State', '最高国家元首', 'Jefe Supremo del Estado: Julio Lozano Díaz\'s style in Honduras, '
         '1954–1956', '最高国家元首：胡利奥·洛萨诺·迪亚斯在洪都拉斯之称号，1954—1956年'),
        ('title.commander_in_chief_guatemala', 'Commander-in-Chief of the Army (Guatemala)', '危地马拉军队总司令', 'Rafael Carrera\'s command, from '
         'which he governed Guatemala behind Rivera Paz (1839–1844) and Paredes (1849–1851)', '拉斐尔·卡雷拉之军职，其凭此在里维拉·帕斯（1839—1844年）与帕雷德斯'
         '（1849—1851年）背后统治危地马拉')]:
    d.add_term('titles', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n')


def P(s, e, en, zh, nen, nzh, short=None, long=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if long:
        nen, nzh = f'Long phase: {long[0]} ({n} years). ' + nen, f'长阶段：{long[1]}（{n}年）。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (D1, D2, D4–D6, D10)
PH = {}
# --- the Federal Republic of Central America (D1 a, D2 a)
d.set_polity(FED, source=SRC[FED], enwiki='Federal Republic of Central America', wikidata='Q190025', founder_en='Manuel José Arce',
             founder_zh='曼努埃尔·何塞·阿尔塞')
d.set_span(FED, 1, start=1823, end=1841, start_precision=XA, end_precision=XA, certainty=DP, source=SRC[FED], drop_phases=True,
    note_en=TAG[0] + 'The United Provinces of the Centre of America from the declaration of absolute independence by the National Constituent Assembly '
    '(1 July 1823), after the Mexican annexation (5 January 1822 – 30 June 1823; P00961) (S51); the Federal Republic of Central America under the '
    'constitution of 22 November 1824, with Guatemala, El Salvador, Honduras, Nicaragua and Costa Rica as states (members, X1572; Los Altos from '
    '1838). Nominal start: 1821 (the Act of Independence of Central America, 15 September 1821, whose provinces were annexed to Mexico within four '
    'months). The states governed their own affairs under their chiefs of state while the federation kept war, foreign relations and the federal '
    'district. Civil wars 1826–1829 and 1838–1840; Nicaragua (30 April 1838), Honduras (26 October 1838), Costa Rica (14 November 1838) and Guatemala '
    '(17 April 1839) seceded after the Congress freed the states (30 May 1838), and the federal mandate lapsed on 1 February 1839. Ends 1841 (disputed, '
    'D1 a): Vigil\'s federal government at San Salvador fell with Morazán\'s defeat at Guatemala City (19 March 1840), and El Salvador, the last '
    'member, declared itself a republic on 30 January – 2 February 1841 (P00995). The federation did not live on; the later unions are separate '
    '(X1592; the Greater Republic, P02459), so no later end is recorded.',
    note_zh=TAG[1] + '自国民制宪会议宣布完全独立（1823年7月1日）起称中美洲联合省，此前曾并入墨西哥（1822年1月5日—1823年6月30日；P00961）（S51）；依1824年11月22日宪法为'
    '中美洲联邦共和国，危地马拉、萨尔瓦多、洪都拉斯、尼加拉瓜与哥斯达黎加为其州（成员，X1572；1838年起有洛斯阿尔托斯）。名义起始：1821年（1821年9月15日《中美洲独立法案》，'
    '其诸省四个月内即并入墨西哥）。各州由其州长治理本州事务，联邦掌战争、外交与联邦区。1826—1829年与1838—1840年内战；国会允许各州自主（1838年5月30日）后，尼加拉瓜（1838年'
    '4月30日）、洪都拉斯（1838年10月26日）、哥斯达黎加（1838年11月14日）与危地马拉（1839年4月17日）相继脱离，联邦任期于1839年2月1日届满。1841年终（有争议，D1 a）：'
    '比希尔之联邦政府驻圣萨尔瓦多，随莫拉桑于危地马拉城战败（1840年3月19日）而倒台；最后之成员萨尔瓦多于1841年1月30日—2月2日宣布为共和国（P00995）。联邦未延续；'
    '其后之联合另为一体（X1592；中美洲大共和国，P02459），故不另记其后之终止。')
PH[FED] = d.rephase(FED, [
    P(1823, 1825, 'The Constituent Assembly and the triumvirates', '制宪会议与三人执政',
      'From the declaration of absolute independence (1823): the National Constituent Assembly, the Supreme Executive Power of three members with a '
      'monthly chair (no ruler rows, D8 a), the abolition of slavery (1824) and the constitution of 22 November 1824, until Arce took office as the '
      'first federal president (29 April 1825).',
      '自宣布完全独立（1823年）起：国民制宪会议，三人组成、主席按月轮换之最高行政权（无统治者条目，D8 a），废除奴隶制（1824年）与1824年11月22日宪法，至首任联邦总统'
      '阿尔塞就职（1825年4月29日）止。', short=('the provisional government before the first president', '首任总统前之临时政府')),
    P(1825, 1829, 'Arce and the civil war', '阿尔塞与内战',
      'From Arce\'s inauguration (1825): the quarrel with the liberal government of Guatemala, Arce\'s arrest of its chief Barrundia (1826), the first '
      'civil war between the federal army and the liberals of El Salvador and Honduras under Morazán, Beltranena in charge from 1828, until Morazán '
      'took Guatemala City (13 April 1829).',
      '自阿尔塞就职（1825年）起：与危地马拉自由派州政府之争，阿尔塞逮捕其州长巴伦迪亚（1826年），联邦军与莫拉桑率领之萨尔瓦多、洪都拉斯自由派之第一次内战，1828年起由'
      '贝尔特拉内纳主政，至莫拉桑攻占危地马拉城（1829年4月13日）止。', short=('the first president and the civil war', '首任总统与内战')),
    P(1829, 1838, 'Morazán\'s federation', '莫拉桑之联邦',
      'From the fall of Guatemala City (1829): the expulsion of Arce\'s ministers, the archbishop and the regular orders, Barrundia\'s interim presidency, '
      'Morazán elected (1830) and re-elected (1835), the move of the capital to Sonsonate and San Salvador (1834), the liberal reforms of Gálvez in '
      'Guatemala and the cholera epidemic with Carrera\'s rising (1837), until Nicaragua left the federation (30 April 1838).',
      '自危地马拉城陷落（1829年）起：驱逐阿尔塞之阁员、大主教与修会，巴伦迪亚之临时总统任期，莫拉桑当选（1830年）与连任（1835年），首都迁至松索纳特与圣萨尔瓦多（1834年），'
      '加尔韦斯在危地马拉之自由派改革及霍乱流行与卡雷拉起事（1837年），至尼加拉瓜脱离联邦（1838年4月30日）止。', short=('the liberal federation under Morazán', '莫拉桑之自由派联邦')),
    P(1838, 1841, 'The dissolution', '解体',
      'From Nicaragua\'s exit (1838): the Congress\'s decree freeing the states (30 May 1838), the secessions of Honduras, Costa Rica and Guatemala, the '
      'end of Morazán\'s mandate and Vigil\'s acting presidency (1 February 1839), the second civil war against Carrera\'s Guatemala and the defeat at '
      'Guatemala City (March 1840), until El Salvador declared itself a republic (30 January – 2 February 1841) (D1 a, D2 a).',
      '自尼加拉瓜脱离（1838年）起：国会允许各州自主之法令（1838年5月30日），洪都拉斯、哥斯达黎加与危地马拉相继脱离，莫拉桑任期届满与比希尔代理总统（1839年2月1日），对卡雷拉'
      '之危地马拉之第二次内战与危地马拉城之败（1840年3月），至萨尔瓦多宣布为共和国（1841年1月30日—2月2日）止（D1 a，D2 a）。',
      short=('the secessions and the end of the federation', '诸州脱离与联邦终结'))],
    source=SRC[FED], reason='S360: four phases (D2 a)')

# --- Guatemala (D4 a)
d.set_polity(GTM, source=SRC[GTM], enwiki='Guatemala', wikidata='Q774')
d.set_span(GTM, 1, start=1839, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[GTM], drop_phases=True,
    note_en=TAG[0] + 'The State of Guatemala from its secession from the federation by the decree of 17 April 1839, after Carrera\'s army had taken '
    'Guatemala City and reinstated Rivera Paz (13 April 1839) (S51); it reabsorbed Los Altos (January 1840) and proclaimed itself the Republic of '
    'Guatemala on 21 March 1847 (renaming, v1.7). Nominal start: 1821 (the Act of Independence of Central America signed at Guatemala City, 15 '
    'September 1821; Guatemala was a state of the federation from 1823–1824, X1572). One republic (v1.9) through the conservative regime of Carrera, '
    'the Liberal Revolution of 1871, the dictatorships of Barrios, Estrada Cabrera and Ubico, the revolution of 1944, the coup of 1954, the civil '
    'war (1960–1996) and the constitution of 1985; Guatemala never joined the Greater Republic (1896–1898) and left the Federation of 1921 (X1574). '
    'The phases follow the government type (Appendix B; A.3; D4 a). Bernardo Arévalo president since 15 January 2024, in office in November 2026; '
    'the state continues, so no end is recorded.',
    note_zh=TAG[1] + '危地马拉州自1839年4月17日法令脱离联邦起，此前卡雷拉之军攻占危地马拉城并恢复里维拉·帕斯之职（1839年4月13日）（S51）；1840年1月收复洛斯阿尔托斯，'
    '1847年3月21日宣布为危地马拉共和国（更名，v1.7）。名义起始：1821年（1821年9月15日于危地马拉城签署《中美洲独立法案》；1823—1824年起危地马拉为联邦之州，X1572）。'
    '历经卡雷拉之保守派政权、1871年自由派革命、巴里奥斯、埃斯特拉达·卡夫雷拉与乌维科之独裁、1944年革命、1954年政变、内战（1960—1996年）及1985年宪法，仍为同一共和国（v1.9）；'
    '危地马拉未加入中美洲大共和国（1896—1898年），并退出1921年联邦（X1574）。阶段依政体划分（附录B；A.3；D4 a）。贝尔纳多·阿雷瓦洛2024年1月15日起任总统，2026年11月仍在任；'
    '国家延续，故未记终止。')
PH[GTM] = d.rephase(GTM, [
    P(1839, 1851, 'Rivera Paz, Carrera and the conservative republic', '里维拉·帕斯、卡雷拉与保守派共和国',
      'From the secession (1839): Rivera Paz as chief of state and president with Carrera commanding the army (D3 a), the recovery of Los Altos (1840) '
      'and the victory over Morazán (March 1840), Carrera\'s first presidency (1844–1848) and the proclamation of the republic (1847), the liberal '
      'interlude and Paredes (1848–1851), until the victory at La Arada (2 February 1851) and Carrera\'s return to the presidency (6 November 1851).',
      '自脱离联邦（1839年）起：里维拉·帕斯任州长与总统，卡雷拉统率军队（D3 a），收复洛斯阿尔托斯（1840年）与战胜莫拉桑（1840年3月），卡雷拉首任总统（1844—1848年）与宣布'
      '共和国（1847年），自由派插曲与帕雷德斯（1848—1851年），至阿拉达之捷（1851年2月2日）与卡雷拉复任总统（1851年11月6日）止。'),
    P(1851, 1865, 'Carrera\'s life presidency', '卡雷拉之终身总统任期',
      'From Carrera\'s second presidency (1851): the Acta Constitutiva (1851), the concordat with the Holy See (1852), Carrera "supreme and perpetual '
      'leader of the nation" with the power to name his successor (1854), the war against Walker (1856–1857), the Wyke–Aycinena treaty on Belize '
      '(1859) and the war with El Salvador (1863), until his death (14 April 1865) (D4 a).',
      '自卡雷拉二度任总统（1851年）起：《组织法令》（1851年），与圣座之政教协定（1852年），卡雷拉为有权指定继承人之“国家最高终身领袖”（1854年），对沃克之战（1856—1857年），'
      '关于伯利兹之《怀克—艾西内纳条约》（1859年）与对萨尔瓦多之战（1863年），至其去世（1865年4月14日）止（D4 a）。'),
    P(1865, 1871, 'Cerna', '塞尔纳',
      'From Aycinena\'s interim and Cerna\'s election (1865): the conservative republic without Carrera, Cerna\'s re-election (1869) and the liberal '
      'risings of Cruz and García Granados, until the liberals entered Guatemala City (30 June 1871).',
      '自艾西内纳之临时任期与塞尔纳当选（1865年）起：无卡雷拉之保守派共和国，塞尔纳连任（1869年）及克鲁斯与加西亚·格拉纳多斯之自由派起事，至自由派进入危地马拉城'
      '（1871年6月30日）止。', short=('the last conservative president', '末任保守派总统')),
    P(1871, 1873, 'García Granados\'s provisional government', '加西亚·格拉纳多斯之临时政府',
      'From the Liberal Revolution (1871): García Granados as provisional president, the expulsion of the Jesuits and the archbishop, the new flag, until '
      'Barrios, elected president, took office (4 June 1873).',
      '自自由派革命（1871年）起：加西亚·格拉纳多斯任临时总统，驱逐耶稣会士与大主教，新国旗，至当选总统之巴里奥斯就职（1873年6月4日）止。',
      short=('the provisional government of the Liberal Revolution', '自由派革命之临时政府')),
    P(1873, 1885, 'Barrios', '巴里奥斯',
      'From Barrios\'s inauguration (1873): the Liberal Reform with the secular state, coffee and forced labour (mandamiento), the constitution of 1879, '
      'the treaty with Mexico giving up Chiapas and Soconusco (1882), and the war to unite Central America by force, until Barrios fell at Chalchuapa '
      '(2 April 1885) (D4 a).',
      '自巴里奥斯就职（1873年）起：自由派改革，世俗国家、咖啡与强制劳役（摊派劳工），1879年宪法，与墨西哥放弃恰帕斯与索科努斯科之条约（1882年），以武力统一中美洲之战，'
      '至巴里奥斯战死于查尔丘阿帕（1885年4月2日）止（D4 a）。'),
    P(1885, 1898, 'Barillas and Reina Barrios', '巴里利亚斯与雷纳·巴里奥斯',
      'From Barillas\'s presidency (1885): the end of the war of union, the constitutional reforms of 1885–1887, Barillas\'s handover to his elected '
      'successor (1892), Reina Barrios\'s public works and the Exposición Centroamericana (1897), his dissolution of the Assembly and extension of his '
      'term (1897), until his assassination (8 February 1898).',
      '自巴里利亚斯就任（1885年）起：统一战争结束，1885—1887年修宪，巴里利亚斯将职位移交当选继任者（1892年），雷纳·巴里奥斯之公共工程与中美洲博览会（1897年），其解散议会'
      '并延长任期（1897年），至其遇刺（1898年2月8日）止。'),
    P(1898, 1920, 'Estrada Cabrera', '埃斯特拉达·卡夫雷拉',
      'From Estrada Cabrera\'s accession (1898): twenty-two years of personal rule with managed re-elections, the United Fruit Company and the '
      'railways, the earthquakes of 1917–1918, until the Unionist rising and the Assembly\'s declaration of his incapacity (8–15 April 1920) (D4 a).',
      '自埃斯特拉达·卡夫雷拉上台（1898年）起：二十二年之个人统治与受操控之连任，联合果品公司与铁路，1917—1918年地震，至统一派起事与议会宣布其失能（1920年4月8—15日）止'
      '（D4 a）。'),
    P(1920, 1931, 'Herrera, Orellana and Chacón', '埃雷拉、奥雷利亚纳与查孔',
      'From Herrera\'s presidency (1920): Guatemala\'s membership of the Federation of Central America (1921), Orellana\'s coup (December 1921) and the '
      'quetzal (1925), Chacón\'s presidency and stroke (December 1930), the interims of January 1931, until Ubico took office (14 February 1931).',
      '自埃雷拉任总统（1920年）起：危地马拉加入中美洲联邦（1921年），奥雷利亚纳政变（1921年12月）与格查尔货币（1925年），查孔之总统任期及其中风（1930年12月），1931年1月之'
      '临时总统，至乌维科就职（1931年2月14日）止。'),
    P(1931, 1944, 'Ubico', '乌维科',
      'From Ubico\'s inauguration (1931): personal rule extended by plebiscite and constitutional reform (1935, 1941), the vagrancy law, the police state '
      'and the claim to Belize, Ponce Vaides\'s months after Ubico\'s resignation (1 July 1944), until the October Revolution (20 October 1944) (D4 a).',
      '自乌维科就职（1931年）起：经公民投票与修宪（1935年、1941年）延长之个人统治，流浪法，警察国家与对伯利兹之主张，乌维科辞职（1944年7月1日）后蓬塞·巴德斯之数月，'
      '至十月革命（1944年10月20日）止（D4 a）。'),
    P(1944, 1945, 'The Revolutionary Junta', '革命执政委员会',
      'From the October Revolution (1944): the junta of Arana, Árbenz and Toriello (no ruler rows, D8 a), the elections and the constitution of 1945, '
      'until Arévalo took office (15 March 1945).', '自十月革命（1944年）起：阿拉纳、阿本斯与托列略之执政委员会（无统治者条目，D8 a），选举与1945年宪法，至阿雷瓦洛就职'
      '（1945年3月15日）止。', short=('the revolutionary provisional government', '革命临时政府')),
    P(1945, 1954, 'The Revolution: Arévalo and Árbenz', '革命：阿雷瓦洛与阿本斯',
      'From Arévalo\'s inauguration (1945): the "ten years of spring", the labour code and social security, Árbenz\'s election (1950) and the agrarian '
      'reform of Decree 900 (1952) against the United Fruit Company, until the CIA-backed invasion and Árbenz\'s resignation (27 June 1954).',
      '自阿雷瓦洛就职（1945年）起：“十年之春”，劳动法与社会保障，阿本斯当选（1950年）与针对联合果品公司之第900号法令土地改革（1952年），至中央情报局支持之入侵与阿本斯辞职'
      '（1954年6月27日）止。', short=('the democratic revolution', '民主革命')),
    P(1954, 1958, 'Castillo Armas and the Liberation', '卡斯蒂略·阿马斯与“解放”',
      'From the coup (1954): the military juntas, Castillo Armas as president by plebiscite, the reversal of the land reform and the persecution of the '
      'left, his assassination (26 July 1957), the annulled election of 1957 and Flores Avendaño, until Ydígoras took office (2 March 1958) (D4 a).',
      '自政变（1954年）起：军人执政委员会，卡斯蒂略·阿马斯经公民投票任总统，撤销土地改革并迫害左派，其遇刺（1957年7月26日），1957年选举被宣布无效与弗洛雷斯·阿文达尼奥，'
      '至伊迪戈拉斯就职（1958年3月2日）止（D4 a）。', short=('the anticommunist regime of the Liberation', '“解放”之反共政权')),
    P(1958, 1963, 'Ydígoras', '伊迪戈拉斯',
      'From Ydígoras\'s inauguration (1958): the training ground for the Bay of Pigs invasion, the officers\' revolt of 13 November 1960 and the first '
      'guerrillas, until the army deposed him (31 March 1963).', '自伊迪戈拉斯就职（1958年）起：猪湾入侵之训练基地，1960年11月13日军官起事与最早之游击队，'
      '至军队将其废黜（1963年3月31日）止。', short=('the elected government before the army\'s coup', '军队政变前之民选政府')),
    P(1963, 1966, 'Peralta Azurdia', '佩拉尔塔·阿苏尔迪亚',
      'From the coup (1963): the army\'s government under Peralta Azurdia as chief of government, the constitution of 1965 and the election of 1966, '
      'until Méndez Montenegro took office (1 July 1966) (D4 a).', '自政变（1963年）起：佩拉尔塔·阿苏尔迪亚以政府首脑主持之军政府，1965年宪法与1966年选举，至门德斯·'
      '蒙特内格罗就职（1966年7月1日）止（D4 a）。', short=('the military government', '军政府')),
    P(1966, 1970, 'Méndez Montenegro', '门德斯·蒙特内格罗',
      'From Méndez Montenegro\'s inauguration (1966): a civilian president under the army\'s tutelage and the counter-insurgency campaign in Zacapa and '
      'Izabal, until Arana took office (1 July 1970).', '自门德斯·蒙特内格罗就职（1966年）起：军队监护下之文人总统与萨卡帕、伊萨瓦尔之反游击战，至阿拉纳就职（1970年7月1日）止。',
      short=('the civilian presidency under the army', '军队监护下之文人总统任期')),
    P(1970, 1986, 'The army\'s presidents and juntas', '军人总统与执政委员会',
      'From Arana\'s inauguration (1970): the generals elected in managed elections (Arana, Laugerud, Lucas), the earthquake of 1976, the massacres of '
      'the civil war and the genocide of 1981–1983, the coups of Ríos Montt (1982) and Mejía Víctores (1983), the constituent assembly and the '
      'constitution of 1985, until Cerezo took office (14 January 1986) (D4 a).',
      '自阿拉纳就职（1970年）起：经受操控选举产生之将军（阿拉纳、劳格鲁德、卢卡斯），1976年地震，内战中之屠杀与1981—1983年种族灭绝，里奥斯·蒙特（1982年）与梅希亚·'
      '比克托雷斯（1983年）之政变，制宪会议与1985年宪法，至塞雷索就职（1986年1月14日）止（D4 a）。'),
    P(1986, 1996, 'Civilian rule and the end of the civil war', '文人统治与内战结束',
      'From Cerezo\'s inauguration (1986): the constitution of 1985 in force, the Esquipulas agreements (1987), Serrano\'s self-coup and its defeat '
      '(May–June 1993), de León Carpio, until the peace accord of 29 December 1996 under Arzú.',
      '自塞雷索就职（1986年）起：1985年宪法施行，埃斯基普拉斯协议（1987年），塞拉诺之自我政变及其失败（1993年5—6月），德莱昂·卡尔皮奥，至阿尔苏任内1996年12月29日和平协定止。'),
    P(1996, '', 'The republic after the peace accords', '和平协定后之共和国',
      'From the peace accord (1996): elected presidents of changing parties, the UN commission against impunity (CICIG, 2007–2019), the protests and '
      'Pérez Molina\'s resignation (2015), Arévalo\'s election and the attempts to block his inauguration (2023–2024); Arévalo in office in November 2026.',
      '自和平协定（1996年）起：不同政党之民选总统，联合国反有罪不罚委员会（2007—2019年），抗议与佩雷斯·莫利纳辞职（2015年），阿雷瓦洛当选及阻挠其就职之图谋（2023—2024年）；'
      '2026年11月阿雷瓦洛仍在任。')],
    source=SRC[GTM], reason='S360: eighteen phases by government type (D4 a)')

# --- Honduras (D5 a, D6 a: the dependency gap of the Greater Republic)
d.set_polity(HND, source=SRC[HND], enwiki='Honduras', wikidata='Q783')
d.set_span(HND, 1, start=1838, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[HND], drop_phases=True)
d.add_gap(HND, last_year=1896, resume_year=1898, source=SRC[HND], reason_en='member of the Greater Republic of Central America (D6 a)',
          reason_zh='中美洲大共和国之成员（D6 a）')
d.set_span(HND, 1, end=1896, end_precision=XA, certainty=CT, source=SRC[HND],
    note_en=TAG[0] + 'The State of Honduras from its secession from the federation (26 October 1838; independence "reaffirmed" on 15 November 1838; '
    'constitution of January 1839) (S51), the Republic of Honduras from 1862–1865 (renaming, v1.7). Nominal start: 1821 (the independence of the '
    'provinces of Comayagua and Tegucigalpa, 28–29 September 1821; Honduras was a state of the federation from 1824, X1572). One republic (v1.9) '
    'through the caudillo wars, the Liberal Reform (1876) and the civil wars. Ends 1896 (D6 a): by the Treaty of Amapala (20 June 1895) Honduras, El '
    'Salvador and Nicaragua formed the Greater Republic of Central America (P02459), whose Diet, installed on 15 September 1896, conducted their '
    'foreign relations; the Honduran ministry of foreign affairs was suppressed and Honduras kept its own president, congress and army (dependency '
    'gap, §3.3a; I5 V3; as Bolivia in 1836, S58 D10). Honduras lived on as a member and resumed in 1898 (span 2).',
    note_zh=TAG[1] + '洪都拉斯州自脱离联邦（1838年10月26日；1838年11月15日“重申”独立；1839年1月宪法）起（S51），1862—1865年起称洪都拉斯共和国（更名，v1.7）。名义起始：'
    '1821年（科马亚瓜与特古西加尔巴两省于1821年9月28—29日独立；1824年起洪都拉斯为联邦之州，X1572）。历经考迪罗战争、自由派改革（1876年）与诸内战，仍为同一共和国（v1.9）。'
    '1896年终（D6 a）：依《阿马帕拉条约》（1895年6月20日），洪都拉斯、萨尔瓦多与尼加拉瓜组成中美洲大共和国（P02459），其议会于1896年9月15日成立后掌其外交；洪都拉斯外交部撤销，'
    '而保有本国总统、国会与军队（依附中断，§3.3a；I5 V3；同1836年之玻利维亚，S58 D10）。洪都拉斯作为成员延续并于1898年恢复（第2段）。')
d.set_span(HND, 2, start=1898, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[HND],
    note_en='After a gap (1896–1898: a member of the Greater Republic of Central America), Honduras resumed its full sovereignty when the union broke '
    'up after the Salvadoran coup of 13 November 1898 (29 November 1898, WorldStatesmen; D6 a); the same republic and its president Policarpo Bonilla '
    'continued (§3.3a). It never joined the later unions for a year (the Federation of 1921–1922, X1574). One republic through the banana era, the '
    'Carías dictatorship, the military governments (1956–1982), the constitution of 1982 and the crisis of 2009. The phases follow the government type '
    '(Appendix B; A.3; D5 a). Nasry Asfura president since 27 January 2026, in office in November 2026; the state continues, so no end is recorded. '
    + TAG[0].rstrip(': ') + '.',
    note_zh='经中断（1896—1898年：中美洲大共和国之成员）后，萨尔瓦多1898年11月13日政变致联合解体，洪都拉斯恢复完全主权（1898年11月29日，WorldStatesmen；D6 a）；同一共和国'
    '及其总统波利卡波·博尼利亚延续（§3.3a）。此后未加入任何持续一年之联合（1921—1922年联邦，X1574）。历经香蕉时代、卡里亚斯独裁、军政府（1956—1982年）、1982年宪法与2009年危机，'
    '仍为同一共和国。阶段依政体划分（附录B；A.3；D5 a）。纳斯里·阿斯夫拉2026年1月27日起任总统，2026年11月仍在任；国家延续，故未记终止。' + TAG[1].rstrip('：') + '。')
PH[HND] = d.rephase(HND, [
    P(1838, 1876, 'The caudillo republic', '考迪罗共和国',
      'From the secession (1838): Ferrera\'s and Lindo\'s conservative governments allied with Carrera, the liberal Cabañas overthrown by Guatemala (1855), '
      'Guardiola and the war against Walker (1856–1857), the Bay Islands and the Mosquitia regained by the Treaty of Comayagua (1859–1861), Medina\'s '
      'long rule and the rival governments of 1871–1876, until Soto took power (27 August 1876).',
      '自脱离联邦（1838年）起：费雷拉与林多与卡雷拉结盟之保守派政府，自由派卡瓦尼亚斯为危地马拉推翻（1855年），瓜迪奥拉与对沃克之战（1856—1857年），依《科马亚瓜条约》收回'
      '海湾群岛与莫斯基蒂亚（1859—1861年），梅迪纳之长期统治与1871—1876年之对立政府，至索托掌权（1876年8月27日）止。'),
    P(1876, 1896, 'The Liberal Reform', '自由派改革',
      'From Soto\'s accession (1876): the Liberal Reform with the mining concessions, the codes and the secular state, the capital moved to Tegucigalpa '
      '(1880), Bográn, Leiva and Vásquez, Bonilla\'s revolution with Nicaraguan help (1894), until the Diet of the Greater Republic took over Honduras\'s '
      'foreign relations (15 September 1896) (D6 a).',
      '自索托上台（1876年）起：自由派改革，矿业特许、法典与世俗国家，首都迁至特古西加尔巴（1880年），博格兰、莱瓦与巴斯克斯，博尼利亚在尼加拉瓜援助下之革命（1894年），'
      '至大共和国议会接掌洪都拉斯外交（1896年9月15日）止（D6 a）。'),
    P(1898, 1911, 'Sierra, Bonilla and Dávila', '谢拉、博尼利亚与达维拉',
      'From the end of the union (1898): Bonilla\'s handover to Sierra (1899), Manuel Bonilla\'s presidency, the war with Nicaragua and Zelaya\'s '
      'occupation of Tegucigalpa (1907), Dávila, until the fruit companies\' revolution brought Bertrand to power (28 March 1911).',
      '自联合终结（1898年）起：博尼利亚将职位移交谢拉（1899年），曼努埃尔·博尼利亚之总统任期，与尼加拉瓜之战及塞拉亚占领特古西加尔巴（1907年），达维拉，至果品公司支持之革命'
      '使贝尔特兰掌权（1911年3月28日）止。'),
    P(1911, 1933, 'The banana republic', '香蕉共和国',
      'From Bertrand\'s accession (1911): the Cuyamel and United Fruit concessions on the north coast, Bonilla\'s return and death (1913), Bertrand\'s '
      're-election and the crisis of 1919, López Gutiérrez, the civil war of 1924 with the United States\' mediation, Paz Barahona and Mejía Colindres, '
      'until Carías took office (1 February 1933).',
      '自贝尔特兰上台（1911年）起：北部海岸之库亚梅尔与联合果品公司特许，博尼利亚复出与去世（1913年），贝尔特兰连任与1919年危机，洛佩斯·古铁雷斯，1924年内战与美国调停，'
      '帕斯·巴拉奥纳与梅希亚·科林德雷斯，至卡里亚斯就职（1933年2月1日）止。'),
    P(1933, 1949, 'Carías', '卡里亚斯',
      'From Carías\'s inauguration (1933): the National Party\'s dictatorship, his term extended by the constitution of 1936 and by Congress (1939), the '
      'suppression of the Liberals and the press, the Second World War, until he handed over to Gálvez (1 January 1949) (D5 a).',
      '自卡里亚斯就职（1933年）起：国民党之独裁，以1936年宪法与国会（1939年）延长其任期，压制自由党与新闻，第二次世界大战，至其将职位移交加尔韦斯（1949年1月1日）止（D5 a）。'),
    P(1949, 1954, 'Gálvez', '加尔韦斯',
      'From Gálvez\'s inauguration (1949): the central bank and the income tax, a modest political opening, the general strike of 1954 on the north '
      'coast, until the inconclusive election and Lozano\'s assumption of power (5 December 1954).',
      '自加尔韦斯就职（1949年）起：中央银行与所得税，有限之政治开放，1954年北部海岸总罢工，至选举未决与洛萨诺掌权（1954年12月5日）止。',
      short=('the elected government after Carías', '卡里亚斯之后之民选政府')),
    P(1954, 1956, 'Lozano', '洛萨诺',
      'From Lozano\'s assumption of power (1954): the vice-president ruling as Supreme Head of State after Congress failed to choose a president, his '
      'Consultative Assembly and party, until the army deposed him (21 October 1956) (D5 a).', '自洛萨诺掌权（1954年）起：国会未能选出总统后，副总统以最高国家元首身份'
      '统治，其咨询议会与政党，至军队将其废黜（1956年10月21日）止（D5 a）。', short=('the personal regime of Lozano', '洛萨诺之个人政权')),
    P(1956, 1957, 'The military junta', '军人执政委员会',
      'From the coup (1956): the Military Government Junta (no ruler rows, D8 a), the constituent assembly elected in 1957, until Villeda Morales took '
      'office (21 December 1957) (D5 a).', '自政变（1956年）起：军政府执政委员会（无统治者条目，D8 a），1957年选出之制宪会议，至比列达·莫拉莱斯就职（1957年12月21日）止（D5 a）。',
      short=('the junta before the constitution of 1957', '1957年宪法前之执政委员会')),
    P(1957, 1963, 'Villeda Morales', '比列达·莫拉莱斯',
      'From Villeda Morales\'s inauguration (1957): the Liberal government, the labour code and social security, the agrarian reform law (1962), until '
      'López Arellano\'s coup (3 October 1963).', '自比列达·莫拉莱斯就职（1957年）起：自由党政府，劳动法与社会保障，土地改革法（1962年），至洛佩斯·阿雷利亚诺政变'
      '（1963年10月3日）止。', short=('the Liberal government before the coup', '政变前之自由党政府')),
    P(1963, 1971, 'López Arellano', '洛佩斯·阿雷利亚诺',
      'From the coup (1963): the army\'s government, López Arellano head of the military government and president under the constitution of 1965, the '
      'Football War with El Salvador (1969), until Cruz took office (7 June 1971) (D5 a).', '自政变（1963年）起：军政府，洛佩斯·阿雷利亚诺任军政府首脑并依1965年宪法任总统，'
      '与萨尔瓦多之足球战争（1969年），至克鲁斯就职（1971年6月7日）止（D5 a）。', short=('the first military government', '首届军政府')),
    P(1971, 1972, 'Cruz', '克鲁斯',
      'From Cruz\'s inauguration (1971): the National Party\'s civilian president under the pact of national unity, until López Arellano\'s second coup '
      '(4 December 1972).', '自克鲁斯就职（1971年）起：民族团结协定下国民党之文人总统，至洛佩斯·阿雷利亚诺第二次政变（1972年12月4日）止。',
      short=('the civilian interlude', '文人插曲')),
    P(1972, 1982, 'The military governments', '军政府',
      'From the coup (1972): López Arellano as head of state, the land reform of 1975 and Hurricane Fifi, the Bananagate scandal and Melgar Castro\'s '
      'coup (1975), Paz García\'s junta (1978) and the constituent assembly of 1980, until Suazo Córdova took office under the constitution of 1982 (27 '
      'January 1982) (D5 a).', '自政变（1972年）起：洛佩斯·阿雷利亚诺任国家元首，1975年土地改革与飓风菲菲，“香蕉门”丑闻与梅尔加尔·卡斯特罗政变（1975年），帕斯·加西亚之'
      '执政委员会（1978年）与1980年制宪会议，至苏亚索·科尔多瓦依1982年宪法就职（1982年1月27日）止（D5 a）。'),
    P(1982, 2009, 'The constitutional republic of 1982', '1982年宪政共和国',
      'From the constitution of 1982: elected presidents of the Liberal and National parties, the Contra bases and the army\'s power in the 1980s, '
      'civilian control of the army (1990s), Hurricane Mitch (1998), until Zelaya\'s removal by the army (28 June 2009).', '自1982年宪法起：自由党与国民党之民选'
      '总统，1980年代之反政府武装基地与军队权势，1990年代之文官控制军队，飓风米奇（1998年），至军队罢黜塞拉亚（2009年6月28日）止。'),
    P(2009, 2010, 'The crisis of 2009', '2009年危机',
      'From the coup (2009): Micheletti as interim president named by Congress, unrecognised abroad, while Zelaya returned to the Brazilian embassy (D9 a), '
      'the election of November 2009, until Lobo took office (27 January 2010) (D5 a).', '自政变（2009年）起：国会任命之米切莱蒂任临时总统，未获国际承认，塞拉亚返回巴西'
      '大使馆（D9 a），2009年11月选举，至洛沃就职（2010年1月27日）止（D5 a）。', short=('the interim government after the coup', '政变后之临时政府')),
    P(2010, '', 'The republic since 2010', '2010年以来之共和国',
      'From Lobo\'s inauguration (2010): Hernández\'s presidency and disputed re-election (2017), his extradition to the United States (2022), Xiomara '
      'Castro\'s Libre government and the turquoise flag (2022–2026), and Nasry Asfura since 27 January 2026; in office in November 2026.',
      '自洛沃就职（2010年）起：埃尔南德斯之总统任期与有争议之连任（2017年），其被引渡至美国（2022年），希奥马拉·卡斯特罗之自由与重建党政府与绿松石色国旗（2022—2026年），'
      '以及2026年1月27日起之纳斯里·阿斯夫拉；2026年11月仍在任。')],
    source=SRC[HND], reason='S360: fifteen phases by government type, with the dependency gap 1896–1898 (D5 a, D6 a)')

# --- Belize (D10 a)
ELEC = ('each boundary a general election that began or ended a party\'s tenure of about a decade (S355 D4 rule; D10 a)',
        '各以开始或结束某党约十年执政之大选为界（S355 D4规则；D10 a）')
d.set_polity(BLZ, source=SRC[BLZ], enwiki='Belize', wikidata='Q242')
d.set_span(BLZ, 1, start=1981, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[BLZ], drop_phases=True,
    note_en=TAG[0] + 'Independent on 21 September 1981 as a Commonwealth realm under Prime Minister George Price, whose People\'s United Party had '
    'governed the self-governing colony since 1964 (British Honduras, renamed Belize in 1973; administrations A0905, A0906). The stored start is '
    'independence (no earlier start is claimed: the Battle of St. George\'s Caye (1798) was fought by the British settlement). Guatemala claimed the '
    'territory and recognised the independence only in 1992; British troops stayed until 1994 and a training unit after it; the claim went to the '
    'International Court of Justice after the referendums of 2018–2019. A member of the union of the Commonwealth realms. Phases follow the governing '
    'party, ' + ELEC[0] + '. Froyla Tzalam governor-general since 27 May 2021; Johnny Briceño prime minister since 12 November 2020, re-elected on 12 '
    'March 2025 and in office in November 2026. The state continues, so no end is recorded.',
    note_zh=TAG[1] + '1981年9月21日以英联邦王国身份独立，总理乔治·普赖斯，其人民联合党自1964年起治理自治殖民地（英属洪都拉斯，1973年改称伯利兹；行政区A0905、A0906）。'
    '所存起始即独立（未有更早之起始：1798年圣乔治礁之战系英国定居点所为）。危地马拉主张其领土，至1992年方承认其独立；英军驻留至1994年，其后有训练部队；该主张于2018—2019年'
    '公民投票后提交国际法院。为英联邦王国联合之成员。阶段依执政党划分，' + ELEC[1] + '。弗罗伊拉·察兰姆2021年5月27日起任总督；约翰尼·布里塞尼奥2020年11月12日起任总理，'
    '2025年3月12日连任，2026年11月仍在任。国家延续，故未记终止。')
PH[BLZ] = d.rephase(BLZ, [
    P(1981, 1984, 'Independence under Price', '普赖斯治下之独立',
      'From independence (1981): Price\'s PUP government, the defence agreement with Britain against the Guatemalan claim and the Heads of Agreement '
      '(1981), until the UDP won the election of 14 December 1984 (D10 a).', '自独立（1981年）起：普赖斯之人民联合党政府，为抵御危地马拉主张与英国之防务安排及《协议要点》'
      '（1981年），至联合民主党赢得1984年12月14日大选止（D10 a）。', short=('the end of the PUP\'s first long tenure', '人民联合党首段长期执政之终')),
    P(1984, 1998, 'The alternating governments', '轮替执政',
      'From the election of 1984: Esquivel\'s UDP (1984–1989), Price\'s return (1989–1993), Guatemala\'s recognition of Belize (1992), the British '
      'withdrawal (1994) and Esquivel again (1993–1998), until the PUP won the election of 27 August 1998 (D10 a).', '自1984年大选起：埃斯基维尔之联合民主党'
      '（1984—1989年），普赖斯复出（1989—1993年），危地马拉承认伯利兹（1992年），英军撤出（1994年）与埃斯基维尔再任（1993—1998年），至人民联合党赢得1998年8月27日大选止'
      '（D10 a）。'),
    P(1998, 2008, 'Musa\'s governments', '穆萨之政府',
      'From the election of 1998: Said Musa\'s PUP governments, re-elected in 2003, the debt crisis and the protests of 2005, until the UDP won the '
      'election of 7 February 2008 (D10 a).', '自1998年大选起：赛义德·穆萨之人民联合党政府，2003年连任，债务危机与2005年抗议，至联合民主党赢得2008年2月7日大选止（D10 a）。',
      short=('the PUP\'s decade under Musa', '穆萨治下人民联合党之十年')),
    P(2008, 2020, 'Barrow\'s governments', '巴罗之政府',
      'From the election of 2008: Dean Barrow\'s UDP governments, re-elected in 2012 and 2015, the nationalisation of the telephone and electricity '
      'companies, the referendums of 2018–2019 sending the Guatemalan claim to the ICJ, until the PUP won the election of 11 November 2020 (D10 a).',
      '自2008年大选起：迪安·巴罗之联合民主党政府，2012年与2015年连任，电话与电力公司国有化，2018—2019年公民投票将危地马拉之主张提交国际法院，至人民联合党赢得2020年11月11日'
      '大选止（D10 a）。'),
    P(2020, '', 'Briceño\'s governments', '布里塞尼奥之政府',
      'From the election of 2020: Johnny Briceño\'s PUP governments, the debt restructuring of 2021, the re-election of 12 March 2025; in office in '
      'November 2026.', '自2020年大选起：约翰尼·布里塞尼奥之人民联合党政府，2021年债务重组，2025年3月12日连任；2026年11月仍在任。',
      short=('the PUP\'s return under Briceño', '布里塞尼奥治下人民联合党之复归'))],
    source=SRC[BLZ], reason='S360: five phases at the elections (D10 a)')

# ------------------------------------------------------------------ 3. add: the Greater Republic of Central America (C042; D6 a)
GRC = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Greater Republic of Central America', name_zh='中美洲大共和国',
                               founder_en='Policarpo Bonilla', founder_zh='波利卡波·博尼利亚', present_day_codes='SLV;HND;NIC',
                               enwiki='Greater Republic of Central America', wikidata='Q2741089'),
    spans=[dict(start=1896, end=1898, start_precision=XA, end_precision=XA, certainty=PB, source=GRS,
                note_en=TAG[0] + 'Tested in B4 (S356 C042) and admitted under I5 v1.12 step 1 (D6 a): by the Treaty of Amapala (20 June 1895, signed by '
                'the foreign ministers of El Salvador, Nicaragua and Honduras in Policarpo Bonilla\'s presence) the three republics formed "una sola '
                'entidad política para el ejercicio de su soberanía transeúnte"; the Diet of one delegate each, installed at San Salvador on 15 '
                'September 1896, held "the foreign representation of the Republics" (FRUS 1896), named and received envoys, signed conventions (with '
                'Spain, 1897; the Central American juridical congress of 1897) and was recognised by the United States (24 December 1896), while each '
                'member kept its president, congress, army and revenue (art. II). Its members fail V3 for these years (step 2; dependency gaps in '
                'Honduras, El Salvador and Nicaragua, as Bolivia in the Peru–Bolivian Confederation, S58 D10). The constitution of the United States of '
                'Central America took effect on 1 November 1898 with a Federal Executive Council at Amapala. Ends 1898: Regalado\'s coup in El Salvador '
                '(13–14 November 1898) withdrew it from the union, which the council dissolved on 29 November 1898; the union did not live on, so no '
                'later end is recorded.',
                note_zh=TAG[1] + '于B4检验（S356 C042），依I5 v1.12第1步列入（D6 a）：依《阿马帕拉条约》（1895年6月20日，萨尔瓦多、尼加拉瓜与洪都拉斯三国外长在波利卡波·'
                '博尼利亚在场下签署），三国组成“为行使其对外主权之单一政治实体”；各派代表一人之议会于1896年9月15日在圣萨尔瓦多成立，掌“各共和国之对外代表”（FRUS 1896），'
                '派遣并接受使节，签订条约（1897年与西班牙；1897年中美洲法学大会），并获美国承认（1896年12月24日），各成员国则保有其总统、国会、军队与财政（第二条）。其成员于此数年'
                '不符V3（第2步；洪都拉斯、萨尔瓦多与尼加拉瓜之依附中断，同秘鲁—玻利维亚邦联中之玻利维亚，S58 D10）。中美洲合众国宪法于1898年11月1日生效，于阿马帕拉设联邦执行委员会。'
                '1898年终：萨尔瓦多雷加拉多政变（1898年11月13—14日）使其退出联合，委员会于1898年11月29日宣布解散；联合未延续，故不另记其后之终止。')],
    phases=[P(1896, 1898, 'The Diet of Amapala', '阿马帕拉议会',
              'From the installation of the Diet (1896): the union\'s foreign representation, the recognition by the United States and the conventions '
              'of 1897, the constituent assembly at Managua (27 August 1898) and the United States of Central America (1 November 1898), until the '
              'dissolution after Regalado\'s coup (29 November 1898) (no ruler rows: a collective diet, D8 a).',
              '自议会成立（1896年）起：联合之对外代表，美国之承认与1897年诸条约，马那瓜制宪会议（1898年8月27日）与中美洲合众国（1898年11月1日），至雷加拉多政变后解散'
              '（1898年11月29日）止（无统治者条目：集体议会，D8 a）。', short=('the union of three republics', '三国之联合'))],
    ratings={}, source=GRS)
NEW = (GRC,)
ALL = OLD + NEW
SRC[GRC] = GRS
PH[GRC] = [p['phase_id'] for p in d.phases(GRC)]

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
                                    'December'], 1)}
def zd(s, year=None):
    s = s.strip()
    m = re.fullmatch(r'(?:([\d/]+) )?(?:([A-Z][a-z]+) ?)?(\d{4})?', s)
    assert m and (m.group(3) or year), s
    dd, mm, yy = m.groups()
    out = f'{yy or year}年'
    if mm:
        out += f'{MON[mm]}月'
    if dd:
        out += f'{dd}日'
    return out
def zr(dr):
    if dr.endswith(' – present'):
        return zd(dr[:-len(' – present')]) + '至今'
    parts = dr.split(' – ')
    if len(parts) == 1:
        return zd(parts[0])
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
PRES, HOS, SHS, GIC, CIC = 'title.president', 'title.head_of_state', 'title.supreme_head_of_state', 'title.general_in_chief_of_the_allied_army', \
    'title.commander_in_chief_guatemala'
QN, KG, GG, PM = 'title.queen', 'title.king', 'title.governor_general', 'title.prime_minister'
LAB = {PRES: ('President', '总统'), HOS: ('Head of State', '国家元首'), SHS: ('Supreme Head of State', '最高国家元首'),
       GIC: ('General in Chief of the Allied Army Protector of the Law', '护法联军总司令'), CIC: ('Commander-in-chief of the army, effective ruler',
       '军队总司令，实际统治者'), QN: ('Queen of Belize', '伯利兹女王'), KG: ('King of Belize', '伯利兹国王'), GG: ('Governor-General', '总督'),
       PM: ('Prime Minister', '总理')}
def note(title, acting, dr, xen, xzh):
    en_, zh_ = LAB[title]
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
def drop(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
U1, U1Z = 'under a month, not entered (A.3)', '不足一个月，不录（A.3）'

# --- the Federal Republic (enwiki "List of heads of state of the Federal Republic of Central America" against WorldStatesmen "Guatemala": Central America)
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017312', 1825, 1828, F, CT, PRES, '29 April 1825 – 14 February 1828', 'the first federal president, elected 1825 when Congress set aside Valle\'s '
         'plurality; handed the executive to the vice-president to lead the army (WorldStatesmen lists him to 13 April 1829)', '首任联邦总统，1825年国会'
         '否决巴列之多数票后当选；将行政权交副总统以统军（WorldStatesmen作至1829年4月13日）'),
        ('R017313', 1828, 1829, T, PB, PRES, '14 February 1828 – 13 April 1829', 'vice-president in charge for Arce (enwiki "Interim President"; not in '
         'WorldStatesmen)', '代阿尔塞执政之副总统（英文维基作“临时总统”；WorldStatesmen未列）'),
        ('R017314', 1829, 1829, F, CT, GIC, '13 April – 25 June 1829', 'de facto head after taking Guatemala City (enwiki "De Facto President")', '攻占危地马拉城'
         '后之事实首脑（英文维基作“事实总统”）'),
        ('R017315', 1829, 1830, T, CT, PRES, '25 June 1829 – 16 September 1830', 'as president of the Senate (WorldStatesmen "Senator President")', '以参议院'
         '主席身份（WorldStatesmen作“参议员总统”）'),
        ('R017316', 1830, 1834, F, CT, PRES, '16 September 1830 – 16 September 1834', 'elected 1830', '1830年当选'),
        ('R017317', 1834, 1835, T, CT, PRES, '16 September 1834 – 14 February 1835', 'vice-president, interim after Valle died before taking office', '副总统，'
         '巴列就职前去世后任临时总统'),
        ('R017318', 1835, 1839, F, CT, PRES, '14 February 1835 – 1 February 1839', 're-elected; his mandate lapsed on 1 February 1839', '连任；其任期于1839年'
         '2月1日届满'),
        ('R017319', 1839, 1840, T, CT, PRES, '1 February 1839 – 31 March 1840', 'vice-president in charge at San Salvador (WorldStatesmen "Mar 1840")', '副总统，'
         '驻圣萨尔瓦多执政（WorldStatesmen作“1840年3月”）')]:
    chk(FED, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Guatemala (enwiki "President of Guatemala" against WorldStatesmen "Guatemala")
ROWS = [
    ('R017992', 1839, 1842, F, CT, PRES, '17 April 1839 – 25 February 1842', 'acting chief of state from 13 April 1839 (reinstated by Carrera), president '
     'from 3 December 1839 (WorldStatesmen: López acting for him from 14 December 1841)', '1839年4月13日起为代理州长（由卡雷拉恢复其职），1839年12月3日起为总统'
     '（WorldStatesmen：洛佩斯自1841年12月14日起代其行事）'),
    ('R017993', 1842, 1842, T, CT, PRES, '25 February – 14 May 1842', 'acting for Rivera Paz', '代里维拉·帕斯行事'),
    ('R017994', 1842, 1844, F, CT, PRES, '14 May 1842 – 14 December 1844', 'second term', '第二任'),
    ('R017995', 1844, 1848, F, CT, PRES, '14 December 1844 – 16 August 1848', 'proclaimed the Republic of Guatemala (21 March 1847); resigned before the '
     'liberal and Los Altos risings', '宣布危地马拉共和国（1847年3月21日）；因自由派与洛斯阿尔托斯起事而辞职'),
    ('R017996', 1848, 1848, F, CT, PRES, '16 August – 28 November 1848', 'interim, elected by the Assembly', '临时，议会选出'),
    ('R017997', 1848, 1849, F, CT, PRES, '28 November 1848 – 1 January 1849', 'interim (WorldStatesmen to 3 January 1849)', '临时（WorldStatesmen作至1849年1月3日）'),
    ('R017998', 1849, 1851, F, CT, PRES, '1 January 1849 – 6 November 1851', 'interim; Carrera commander-in-chief from 1849 (D3 a)', '临时；1849年起卡雷拉任'
     '军队总司令（D3 a）'),
    ('R017999', 1851, 1865, F, CT, PRES, '6 November 1851 – 14 April 1865', 'president for life from 21 October 1854 ("supreme and perpetual leader of the '
     'nation"); died in office', '1854年10月21日起为终身总统（“国家最高终身领袖”）；卒于任上'),
    ('R018000', 1865, 1865, T, CT, PRES, '14 April – 24 May 1865', 'acting after Carrera\'s death', '卡雷拉去世后代理'),
    ('R018001', 1865, 1871, F, CT, PRES, '24 May 1865 – 29 June 1871', 'named by Carrera, elected 1865 and 1869; overthrown', '卡雷拉指定，1865年与1869年当选；被推翻'),
    ('R018002', 1871, 1873, F, CT, PRES, '29 June 1871 – 4 June 1873', 'provisional president of the Liberal Revolution (in rebellion from 3 June 1871, '
     'WorldStatesmen)', '自由派革命之临时总统（WorldStatesmen：1871年6月3日起起事）'),
    ('R018003', 1873, 1885, F, CT, PRES, '4 June 1873 – 2 April 1885', 'elected 1873 and 1880; killed at Chalchuapa', '1873年与1880年当选；战死于查尔丘阿帕'),
    ('R018004', 1885, 1892, F, CT, PRES, '6 April 1885 – 15 March 1892', 'acting to 15 March 1886 (WorldStatesmen from 5 April 1885); Sinibaldi (2–5 April '
     '1885) ' + U1, '至1886年3月15日为代理（WorldStatesmen作1885年4月5日起）；西尼巴尔迪（1885年4月2—5日）' + U1Z),
    ('R018005', 1892, 1898, F, CT, PRES, '15 March 1892 – 8 February 1898', 'elected 1892; extended his term after dissolving the Assembly (1897); '
     'assassinated', '1892年当选；解散议会后延长任期（1897年）；遇刺'),
    ('R018006', 1898, 1920, F, CT, PRES, '8 February 1898 – 15 April 1920', 'first designate, acting to 21 March 1898 (WorldStatesmen); re-elected 1904, '
     '1910 and 1916; declared incapable by the Assembly (8 April 1920)', '第一顺位继任人，至1898年3月21日为代理（WorldStatesmen）；1904、1910、1916年连任；'
     '议会宣布其失能（1920年4月8日）'),
    ('R018007', 1920, 1921, F, CT, PRES, '15 April 1920 – 10 December 1921', 'Unionist; acting to 15 September 1920; head of the State of Guatemala in the '
     'Federation from 1 October 1921 (WorldStatesmen); overthrown by Orellana', '统一派；至1920年9月15日为代理；1921年10月1日起为联邦内危地马拉州首脑（WorldStatesmen）；'
     '为奥雷利亚纳推翻'),
    ('R018008', 1921, 1926, F, CT, PRES, '10 December 1921 – 26 September 1926', 'took power by coup, elected 1922; died in office', '以政变掌权，1922年当选；'
     '卒于任上'),
    ('R018009', 1926, 1930, F, CT, PRES, '26 September 1926 – 12 December 1930', 'first designate, elected 1926; incapacitated by a stroke; Palma (13–17 '
     'December 1930) and Manuel María Orellana (17 December 1930 – 2 January 1931) ' + U1, '第一顺位继任人，1926年当选；中风失能；帕尔马（1930年12月13—17日）与'
     '曼努埃尔·玛丽亚·奥雷利亚纳（1930年12月17日—1931年1月2日）' + U1Z),
    ('R018010', 1931, 1931, T, CT, PRES, '2 January – 14 February 1931', 'acting, named by the Assembly', '代理，议会任命'),
    ('R018011', 1931, 1944, F, CT, PRES, '14 February 1931 – 1 July 1944', 'elected unopposed 1931; term extended 1935 and 1941; resigned after the strikes',
     '1931年无对手当选；1935年与1941年延长任期；罢工后辞职'),
    ('R018012', 1944, 1944, F, CT, PRES, '4 July – 20 October 1944', 'provisional, named by the Assembly under the army\'s pressure; overthrown by the '
     'October Revolution; the Revolutionary Government Junta (20 October 1944 – 15 March 1945) has no ruler rows (D8 a)', '临时，在军队压力下由议会任命；'
     '为十月革命推翻；革命政府执政委员会（1944年10月20日—1945年3月15日）无统治者条目（D8 a）'),
    ('R018013', 1945, 1951, F, CT, PRES, '15 March 1945 – 15 March 1951', 'elected December 1944', '1944年12月当选'),
    ('R018014', 1951, 1954, F, CT, PRES, '15 March 1951 – 27 June 1954', 'elected 1950; resigned under the invasion; Díaz (27–29 June) and Monzón\'s juntas '
     '(29 June – 8 July 1954) ' + U1, '1950年当选；在入侵下辞职；迪亚斯（6月27—29日）与蒙松之执政委员会（1954年6月29日—7月8日）' + U1Z),
    ('R018015', 1954, 1957, F, CT, PRES, '8 July 1954 – 26 July 1957', 'chairman of the junta, president from 1 September 1954 (plebiscite of October '
     '1954); assassinated (WorldStatesmen from 7 July 1954)', '执政委员会主席，1954年9月1日起任总统（1954年10月公民投票）；遇刺（WorldStatesmen作1954年7月7日起）'),
    ('R018016', 1957, 1957, F, CT, PRES, '27 July – 24 October 1957', 'first designate, interim; Mendoza Azurdia\'s junta (24–26 October 1957) ' + U1,
     '第一顺位继任人，临时；门多萨·阿苏尔迪亚之执政委员会（1957年10月24—26日）' + U1Z),
    ('R018017', 1957, 1958, F, CT, PRES, '26 October 1957 – 2 March 1958', 'second designate, interim (WorldStatesmen from 27 October)', '第二顺位继任人，'
     '临时（WorldStatesmen作10月27日起）'),
    ('R018018', 1958, 1963, F, CT, PRES, '2 March 1958 – 31 March 1963', 'elected by Congress after the election of January 1958; deposed by the army',
     '1958年1月选举后由国会选出；为军队废黜'),
    ('R018019', 1963, 1966, F, CT, PRES, '31 March 1963 – 1 July 1966', 'chief of government of the army\'s regime, then chief of state from 5 May 1966 '
     '(WorldStatesmen)', '军政府之政府首脑，1966年5月5日起为国家元首（WorldStatesmen）'),
    ('R018020', 1966, 1970, F, CT, PRES, '1 July 1966 – 1 July 1970', 'Revolutionary Party; elected 1966', '革命党；1966年当选'),
    ('R018021', 1970, 1974, F, CT, PRES, '1 July 1970 – 1 July 1974', 'MLN and army; elected 1970', '民族解放运动与军方；1970年当选'),
    ('R018022', 1974, 1978, F, CT, PRES, '1 July 1974 – 1 July 1978', 'elected in the disputed election of 1974', '于有争议之1974年选举中当选'),
    ('R018023', 1978, 1982, F, CT, PRES, '1 July 1978 – 23 March 1982', 'elected 1978; deposed by young officers', '1978年当选；为少壮军官废黜'),
    ('R018024', 1982, 1983, F, CT, PRES, '23 March 1982 – 8 August 1983', 'president of the military junta, sole head from 9 June 1982; deposed', '军人执政'
     '委员会主席，1982年6月9日起为唯一首脑；被废黜'),
    ('R018025', 1983, 1986, F, CT, HOS, '8 August 1983 – 14 January 1986', 'chief of state of the army\'s government; handed over to the elected Cerezo',
     '军政府之国家元首；将权力移交当选之塞雷索'),
    ('R018026', 1986, 1991, F, CT, PRES, '14 January 1986 – 14 January 1991', 'Christian Democrat; elected 1985', '基督教民主党；1985年当选'),
    ('R018027', 1991, 1993, F, CT, PRES, '14 January 1991 – 1 June 1993', 'elected 1990; fled after his self-coup of 25 May 1993 (WorldStatesmen to 5 June); '
     'Espina (1–5 June 1993) ' + U1, '1990年当选；1993年5月25日自我政变后出逃（WorldStatesmen作至6月5日）；埃斯皮纳（1993年6月1—5日）' + U1Z),
    ('R018028', 1993, 1996, F, CT, PRES, '6 June 1993 – 14 January 1996', 'human rights ombudsman, elected by Congress to finish the term', '人权监察官，'
     '国会选出以完成任期'),
    ('R018029', 1996, 2000, F, CT, PRES, '14 January 1996 – 14 January 2000', 'PAN; signed the peace accord (29 December 1996)', '国家进步党；签署和平协定'
     '（1996年12月29日）'),
    ('R018030', 2000, 2004, F, CT, PRES, '14 January 2000 – 14 January 2004', 'FRG', '危地马拉共和阵线'),
    ('R018031', 2004, 2008, F, CT, PRES, '14 January 2004 – 14 January 2008', 'GANA', '全国大联盟'),
    ('R018032', 2008, 2012, F, CT, PRES, '14 January 2008 – 14 January 2012', 'UNE', '全国希望联盟'),
    ('R018033', 2012, 2015, F, CT, PRES, '14 January 2012 – 3 September 2015', 'Patriotic Party; resigned in the customs fraud case', '爱国党；因海关舞弊案辞职'),
    ('R018034', 2015, 2016, F, CT, PRES, '3 September 2015 – 14 January 2016', 'vice-president, completed the term', '副总统，完成任期'),
    ('R018035', 2016, 2020, F, CT, PRES, '14 January 2016 – 14 January 2020', 'FCN', '国家趋同阵线'),
    ('R018036', 2020, 2024, F, CT, PRES, '14 January 2020 – 15 January 2024', 'Vamos (the handover passed midnight; WorldStatesmen to 15 January 2024)',
     '我们走党（交接过午夜；WorldStatesmen作至2024年1月15日）'),
    ('R018037', 2024, '', F, CT, PRES, '15 January 2024 – present', 'Semilla; sworn in after midnight (enwiki 14 January 2024); in office in November 2026 '
     '(Emisoras Unidas, EFE)', '种子运动；午夜后宣誓（英文维基作2024年1月14日）；2026年11月仍在任（Emisoras Unidas、EFE）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(GTM, rid, s, e, act, cert, title, dr, xen, xzh)
add(GTM, 'Rafael Carrera', '拉斐尔·卡雷拉', 1839, 1844, F, PB, CIC, '17 April 1839 – 14 December 1844', 'commander-in-chief who took Guatemala City '
    'and reinstated Rivera Paz (13 April 1839); "de facto ruler" (enwiki) before his own presidency (D3 a)', '攻占危地马拉城并恢复里维拉·帕斯之职（1839年4月13日）之'
    '军队总司令；其本人任总统前之“事实统治者”（英文维基）（D3 a）', role='effective_ruler')
add(GTM, 'Rafael Carrera', '拉斐尔·卡雷拉', 1849, 1851, F, PB, CIC, 'August 1849 – 6 November 1851', 'commander-in-chief after his return from Mexico '
    '(enwiki: "within a few months" of 1849), behind Paredes, until his own second presidency (D3 a)', '自墨西哥返回后任军队总司令（英文维基：1849年“数月之内”），'
    '居帕雷德斯之后，至其第二次任总统止（D3 a）', role='effective_ruler', sp='')

# --- Honduras (enwiki "List of presidents of Honduras" against WorldStatesmen "Honduras"; D7 a, D9 a)
ROWS = [
    ('R024186', 1838, 1839, T, CT, HOS, '12 November 1838 – 10 January 1839', 'acting chief of state when independence was reaffirmed (15 November 1838); '
     'Martínez Salinas (from the secession, 26 October, to 12 November 1838) ' + U1, '重申独立时（1838年11月15日）之代理州长；马丁内斯·萨利纳斯（自脱离联邦之10月26日至'
     '1838年11月12日）' + U1Z),
    ('R018038', 1839, 1839, T, CT, PRES, '11 January – 13 April 1839', 'acting (WorldStatesmen from 10 January); the first styled president; Medina (13–15 '
     'April) and Alvarado (15–27 April 1839) ' + U1, '代理（WorldStatesmen作1月10日起）；首位称总统者；梅迪纳（4月13—15日）与阿尔瓦拉多（1839年4月15—27日）' + U1Z),
    ('R018039', 1839, 1841, T, CT, PRES, '21 September 1839 – 1 January 1841', 'acting; Garrigó, Bustillo and the Council of Ministers (10 August – 21 '
     'September 1839) ' + U1, '代理；加里戈、布斯蒂略与部长会议（1839年8月10日—9月21日）' + U1Z),
    ('R018040', 1841, 1842, F, CT, PRES, '1 January 1841 – 31 December 1842', 'the first constitutional president; the Council of Ministers (1 January – 23 '
     'February 1843) has no ruler row (D8 a)', '首任宪政总统；部长会议（1843年1月1日—2月23日）无统治者条目（D8 a）'),
    ('R018041', 1843, 1844, F, CT, PRES, '23 February 1843 – 31 December 1844', 're-elected', '连任'),
    ('R018042', 1845, 1847, F, CT, PRES, '8 January 1845 – 1 January 1847', 'elected by Congress; the Council of Ministers (1 January – 12 February 1847) '
     'has no ruler row (D8 a)', '国会选出；部长会议（1847年1月1日—2月12日）无统治者条目（D8 a）'),
    ('R018043', 1847, 1852, F, CT, PRES, '12 February 1847 – 1 February 1852', 'provisional 4 February – 16 July 1848 under the new constitution '
     '(WorldStatesmen); Gómez (1 February – 1 March 1852) ' + U1, '1848年2月4日—7月16日依新宪法为临时总统（WorldStatesmen）；戈麦斯（1852年2月1日—3月1日）' + U1Z),
    ('R018044', 1852, 1855, F, CT, PRES, '1 March 1852 – 18 October 1855', 'Liberal; overthrown by Guatemala\'s intervention; Bueso (18 October – 8 '
     'November 1855) ' + U1, '自由派；为危地马拉干涉推翻；布埃索（1855年10月18日—11月8日）' + U1Z),
    ('R018045', 1855, 1856, T, CT, PRES, '8 November 1855 – 17 February 1856', 'acting', '代理'),
    ('R018046', 1856, 1862, F, CT, PRES, '17 February 1856 – 11 January 1862', 'elected 1856 and 1860; assassinated; Montes (11 January – 4 February '
     '1862) ' + U1, '1856年与1860年当选；遇刺；蒙特斯（1862年1月11日—2月4日）' + U1Z),
    ('R018047', 1862, 1862, T, CT, PRES, '4 February – 11 December 1862', 'acting as senior senator; died in office', '以资深参议员身份代理；卒于任上'),
    ('R018048', 1862, 1863, T, CT, PRES, '11 December 1862 – 7 September 1863', 'acting, second time', '第二次代理'),
    ('R018049', 1863, 1863, T, CT, PRES, '7 September – 31 December 1863', 'acting (in dissidence from 20 June 1863, WorldStatesmen)', '代理'
     '（WorldStatesmen：1863年6月20日起另立）'),
    ('R018050', 1863, 1864, T, CT, PRES, '31 December 1863 – 15 March 1864', 'acting (WorldStatesmen to 15 February 1864)', '代理（WorldStatesmen作至1864年2月15日）'),
    ('R018051', 1864, 1872, F, CT, PRES, '15 March 1864 – 26 July 1872', 'elected 1864, 1866 and 1869 (WorldStatesmen from 15 February 1864; provisional '
     '29 September 1865 – 1 February 1866); overthrown by the Guatemalan and Salvadoran invasion', '1864、1866、1869年当选（WorldStatesmen作1864年2月15日起；'
     '1865年9月29日—1866年2月1日为临时）；为危地马拉与萨尔瓦多之入侵推翻'),
    ('R018052', 1871, 1871, F, DP, PRES, '26 March – 17 May 1871', 'provisional president in dissidence against Medina (WorldStatesmen; enwiki does not list '
     'him) (D7 a)', '与梅迪纳对立之临时总统（WorldStatesmen；英文维基未列）（D7 a）'),
    ('R018053', 1872, 1874, F, CT, PRES, '26 July 1872 – 13 January 1874', 'provisional, installed by the invasion (in dissidence from 12 May 1872, '
     'WorldStatesmen); Juan Antonio Medina\'s dissidence (July–August 1872) about a month, not entered', '临时，由入侵扶立（WorldStatesmen：1872年5月12日起另立）；'
     '胡安·安东尼奥·梅迪纳之另立（1872年7—8月）约一个月，不录'),
    ('R018054', 1874, 1876, F, CT, PRES, '13 January 1874 – 8 June 1876', 'provisional to 2 February 1875 (WorldStatesmen); overthrown; Mejía (8–13 June 1876) '
     + U1, '至1875年2月2日为临时（WorldStatesmen）；被推翻；梅希亚（1876年6月8—13日）' + U1Z),
    ('R018055', 1876, 1883, F, CT, PRES, '27 August 1876 – 19 October 1883', 'provisional to 30 May 1877; left the country on 9 May 1883, the Council of '
     'Ministers acting (D8 a); Medina\'s fourth stint (12–27 August 1876) ' + U1, '至1877年5月30日为临时；1883年5月9日出国，部长会议代理（D8 a）；梅迪纳第四次'
     '（1876年8月12—27日）' + U1Z),
    ('R018056', 1883, 1891, F, CT, PRES, '30 November 1883 – 30 November 1891', 'elected 1883 and 1887', '1883年与1887年当选'),
    ('R018057', 1891, 1893, F, CT, PRES, '30 November 1891 – 7 August 1893', 'second term; resigned (Agüero and Vásquez acting for him from February 1893, '
     'WorldStatesmen)', '第二任；辞职（WorldStatesmen：1893年2月起阿圭罗与巴斯克斯代其行事）'),
    ('R018058', 1893, 1894, F, CT, PRES, '7 August 1893 – 22 February 1894', 'acting for Leiva from 18 April 1893 (WorldStatesmen); overthrown by Bonilla '
     'with Nicaraguan help', 'WorldStatesmen：1893年4月18日起代莱瓦行事；为博尼利亚在尼加拉瓜援助下推翻'),
    ('R018059', 1894, 1896, F, CT, PRES, '22 February 1894 – 15 September 1896', 'Liberal; provisional to 1 February 1895; his term continues in span 2 '
     '(the Greater Republic\'s years are a gap, D6 a)', '自由派；至1895年2月1日为临时；其任期于第2段延续（大共和国之年为中断，D6 a）'),
    ('R018060', 1899, 1903, F, CT, PRES, '1 February 1899 – 1 February 1903', 'elected 1898; the Council of Ministers (1–18 February 1903) has no ruler row '
     '(D8 a)', '1898年当选；部长会议（1903年2月1—18日）无统治者条目（D8 a）'),
    ('R018061', 1903, 1907, F, CT, PRES, '13 April 1903 – 25 February 1907', 'won the election of 1902 and seized power from Amapala; overthrown with '
     'Nicaraguan help; the junta of 1907 with a rotating chair (25 February – 18 April 1907) has no ruler row (D8 a)', '赢得1902年选举并自阿马帕拉夺权；在'
     '尼加拉瓜支持下被推翻；轮值主席之1907年执政委员会（1907年2月25日—4月18日）无统治者条目（D8 a）'),
    ('R018062', 1907, 1911, F, CT, PRES, '18 April 1907 – 28 March 1911', 'provisional to 1 March 1908; resigned under the Bonilla rising', '至1908年3月1日为'
     '临时；在博尼利亚起事下辞职'),
    ('R018063', 1911, 1912, T, CT, PRES, '28 March 1911 – 1 February 1912', 'acting under the Tamarind agreement', '依塔马林德协议代理'),
    ('R018064', 1912, 1913, F, CT, PRES, '1 February 1912 – 21 March 1913', 'second time; died in office', '第二次；卒于任上'),
    ('R018065', 1913, 1915, F, CT, PRES, '21 March 1913 – 28 July 1915', 'vice-president, then elected 1915', '副总统，后于1915年当选'),
    ('R018066', 1915, 1916, T, CT, PRES, '28 July 1915 – 1 February 1916', 'acting for Bertrand while he stood for election (WorldStatesmen)', '贝尔特兰参选'
     '期间代其行事（WorldStatesmen）'),
    ('R018067', 1916, 1919, F, CT, PRES, '1 February 1916 – 9 September 1919', 'resigned under the revolt of 1919; Aguirre (9–16 September) and Mejía '
     'Colindres (16 September – 5 October 1919) ' + U1, '在1919年叛乱下辞职；阿吉雷（9月9—16日）与梅希亚·科林德雷斯（1919年9月16日—10月5日）' + U1Z),
    ('R018068', 1919, 1920, T, CT, PRES, '5 October 1919 – 1 February 1920', 'acting', '代理'),
    ('R018069', 1920, 1924, F, CT, PRES, '1 February 1920 – 10 March 1924', 'Liberal; head of the State of Honduras in the Federation of 1921–1922; stayed '
     'on after his term (1 February 1924) and died during the civil war', '自由党；1921—1922年联邦内洪都拉斯州首脑；任期届满（1924年2月1日）后留任，内战中去世'),
    ('R018070', 1924, 1925, F, CT, PRES, '30 April 1924 – 1 February 1925', 'provisional under the Pact of Amapala ending the civil war', '依结束内战之'
     '《阿马帕拉协定》任临时总统'),
    ('R018071', 1925, 1929, F, CT, PRES, '1 February 1925 – 1 February 1929', 'National; elected 1924', '国民党；1924年当选'),
    ('R018072', 1929, 1933, F, CT, PRES, '1 February 1929 – 1 February 1933', 'Liberal; elected 1928', '自由党；1928年当选'),
    ('R018073', 1933, 1949, F, CT, PRES, '1 February 1933 – 1 January 1949', 'National; elected 1932, term extended by the constitution of 1936 and by '
     'Congress in 1939', '国民党；1932年当选，以1936年宪法与1939年国会延长任期'),
    ('R018074', 1949, 1954, F, CT, PRES, '1 January 1949 – 5 December 1954', 'National; elected 1948; left the country before the end of his term', '国民党；'
     '1948年当选；任期届满前出国'),
    ('R018075', 1954, 1956, F, CT, SHS, '5 December 1954 – 21 October 1956', 'vice-president, ruled as Supreme Head of State; deposed by the army; the '
     'Military Government Junta (21 October 1956 – 21 December 1957) has no ruler row (D8 a)', '副总统，以最高国家元首身份统治；为军队废黜；军政府执政委员会'
     '（1956年10月21日—1957年12月21日）无统治者条目（D8 a）'),
    ('R018076', 1957, 1963, F, CT, PRES, '21 December 1957 – 3 October 1963', 'Liberal; elected by the constituent assembly; deposed', '自由党；制宪会议选出；被废黜'),
    ('R018077', 1963, 1971, F, CT, PRES, '3 October 1963 – 7 June 1971', 'head of the military government, president from 6 June 1965 under the new '
     'constitution', '军政府首脑，1965年6月6日起依新宪法任总统'),
    ('R018078', 1971, 1972, F, CT, PRES, '7 June 1971 – 4 December 1972', 'National; elected under the pact of national unity; deposed', '国民党；依民族团结'
     '协定当选；被废黜'),
    ('R018079', 1972, 1975, F, CT, HOS, '4 December 1972 – 22 April 1975', 'head of state of the military government; deposed after the Bananagate scandal',
     '军政府之国家元首；“香蕉门”丑闻后被废黜'),
    ('R018080', 1975, 1978, F, CT, HOS, '22 April 1975 – 7 August 1978', 'head of state of the military government; deposed', '军政府之国家元首；被废黜'),
    ('R018081', 1978, 1982, F, CT, PRES, '7 August 1978 – 27 January 1982', 'president of the military junta, provisional president from 25 July 1980',
     '军人执政委员会主席，1980年7月25日起为临时总统'),
    ('R018082', 1982, 1986, F, CT, PRES, '27 January 1982 – 27 January 1986', 'Liberal; elected 1981', '自由党；1981年当选'),
    ('R018083', 1986, 1990, F, CT, PRES, '27 January 1986 – 27 January 1990', 'Liberal; elected 1985', '自由党；1985年当选'),
    ('R018084', 1990, 1994, F, CT, PRES, '27 January 1990 – 27 January 1994', 'National; elected 1989', '国民党；1989年当选'),
    ('R018085', 1994, 1998, F, CT, PRES, '27 January 1994 – 27 January 1998', 'Liberal; elected 1993', '自由党；1993年当选'),
    ('R018086', 1998, 2002, F, CT, PRES, '27 January 1998 – 27 January 2002', 'Liberal; elected 1997', '自由党；1997年当选'),
    ('R018087', 2002, 2006, F, CT, PRES, '27 January 2002 – 27 January 2006', 'National; elected 2001', '国民党；2001年当选'),
    ('R018088', 2006, 2009, F, CT, PRES, '27 January 2006 – 28 June 2009', 'Liberal; removed and exiled by the army; recognised abroad until 27 January 2010 '
     '(WorldStatesmen) but held no territory (D9 a)', '自由党；为军队罢黜并流放；国际上承认至2010年1月27日（WorldStatesmen），然未据有领土（D9 a）'),
    ('R018089', 2009, 2010, F, DP, PRES, '28 June 2009 – 27 January 2010', 'president of Congress, named interim president by Congress after the coup; '
     'unrecognised abroad (enwiki "Disputed") (D9 a)', '国会主席，政变后由国会任命为临时总统；未获国际承认（英文维基注“有争议”）（D9 a）'),
    ('R018090', 2010, 2014, F, CT, PRES, '27 January 2010 – 27 January 2014', 'National; elected 2009', '国民党；2009年当选'),
    ('R018091', 2014, 2022, F, CT, PRES, '27 January 2014 – 27 January 2022', 'National; elected 2013, re-elected in the disputed election of 2017; '
     'extradited to the United States (2022)', '国民党；2013年当选，于有争议之2017年选举中连任；被引渡至美国（2022年）'),
    ('R018092', 2022, 2026, F, CT, PRES, '27 January 2022 – 27 January 2026', 'Libre; elected 2021; the first woman president', '自由与重建党；2021年当选；'
     '首位女总统'),
    ('R018093', 2026, '', F, CT, PRES, '27 January 2026 – present', 'National; declared elected on 24 December 2025 (40.27%); in office in November 2026 '
     '(EFE, La Prensa)', '国民党；2025年12月24日宣布当选（40.27%）；2026年11月仍在任（EFE、La Prensa）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(HND, rid, s, e, act, cert, title, dr, xen, xzh)
add(HND, 'José María Guerrero', '何塞·玛丽亚·格雷罗', 1839, 1839, T, CT, PRES, '27 April – 10 August 1839', 'acting (WorldStatesmen: José de la Cruz '
    'Guerrero de Arcos y Molina)', '代理（WorldStatesmen：何塞·德拉克鲁斯·格雷罗·德阿科斯—莫利纳）')
add(HND, 'Francisco Cruz Castro', '弗朗西斯科·克鲁斯·卡斯特罗', 1869, 1870, T, PB, PRES, '5 September 1869 – 14 January 1870', '"Provisional President" '
    'during Medina\'s term (enwiki only; D7 a)', '梅迪纳任内之“临时总统”（仅见于英文维基；D7 a）')
add(HND, 'José María Medina', '何塞·玛丽亚·梅迪纳', 1875, 1876, F, DP, PRES, '16 December 1875 – 8 June 1876', 'provisional president in dissidence '
    'against Leiva (WorldStatesmen only; D7 a)', '与莱瓦对立之临时总统（仅见于WorldStatesmen；D7 a）')
add(HND, 'Crescencio Gómez', '克雷森西奥·戈麦斯', 1876, 1876, F, CT, PRES, '13 June – 12 August 1876', 'provisional', '临时')
add(HND, 'Rosendo Agüero', '罗森多·阿圭罗', 1893, 1893, T, PB, PRES, '9 February – 18 April 1893', 'acting for Leiva (WorldStatesmen only; D7 a)',
    '代莱瓦行事（仅见于WorldStatesmen；D7 a）')
add(HND, 'Policarpo Bonilla', '波利卡波·博尼利亚', 1898, 1899, F, CT, PRES, '29 November 1898 – 1 February 1899', 'president again after the union broke '
    'up (WorldStatesmen: "governor" in the United States of Central America 1–29 November 1898); handed over to his elected successor', '联合解体后复为总统'
    '（WorldStatesmen：1898年11月1—29日为中美洲合众国内之“州长”）；将职位移交当选之继任者')
add(HND, 'Juan Ángel Arias Boquín', '胡安·安赫尔·阿里亚斯·博金', 1903, 1903, F, CT, PRES, '18 February – 13 April 1903', 'named by Congress after the '
    'disputed election of 1902 (enwiki from 1 February 1903; WorldStatesmen from 18 February after the Council of Ministers)', '有争议之1902年选举后由国会任命'
    '（英文维基作1903年2月1日起；WorldStatesmen作部长会议之后之2月18日起）')
add(HND, 'Francisco Bueso', '弗朗西斯科·布埃索', 1924, 1924, T, PB, PRES, '10 March – 27 April 1924', 'acting after López Gutiérrez\'s death (enwiki; '
    'WorldStatesmen names the Council of Ministers of the Provisional Government, which he chaired) (D7 a)', '洛佩斯·古铁雷斯去世后代理（英文维基；WorldStatesmen'
    '记为临时政府部长会议，由其主持）（D7 a）')
add(HND, 'Tiburcio Carías Andino', '蒂武尔西奥·卡里亚斯·安迪诺', 1924, 1924, F, DP, PRES, '9 February – 28 April 1924', 'in dissidence at Lamaní, '
    'First Chief of the Liberating Revolution from 24 March (WorldStatesmen; enwiki 27–30 April) (D7 a)', '于拉马尼另立，3月24日起为解放革命第一首领'
    '（WorldStatesmen；英文维基作4月27—30日）（D7 a）')

# --- Belize (enwiki "Governor-General of Belize", "List of prime ministers of Belize" against WorldStatesmen "Belize")
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R022669', 1981, 2022, F, CT, QN, '21 September 1981 – 8 September 2022', 'styled Queen of Belize (WorldStatesmen)', '称伯利兹女王（WorldStatesmen）', 'monarch'),
        ('R022678', 2022, '', F, CT, KG, '8 September 2022 – present', '', '', 'monarch'),
        ('R022668', 1981, 1993, F, CT, GG, '21 September 1981 – 17 November 1993', 'the first governor-general', '首任总督', 'governor_general'),
        ('R022673', 1993, 2021, F, CT, GG, '17 November 1993 – 30 April 2021', 'Leslie acting 30 April – 27 May 2021 (27 days) ' + U1, '莱斯利2021年4月30日—5月27日'
         '代理（27天）' + U1Z, 'governor_general'),
        ('R022677', 2021, '', F, CT, GG, '27 May 2021 – present', 'the first Maya governor-general', '首位玛雅人总督', 'governor_general'),
        ('R022667', 1981, 1984, F, CT, PM, '21 September 1981 – 17 December 1984', 'PUP; premier from 1964 (enwiki counts the prime ministership from 12 '
         'September 1981)', '人民联合党；1964年起任总理（premier）（英文维基作1981年9月12日起任总理）', 'head_of_government'),
        ('R022670', 1984, 1989, F, CT, PM, '17 December 1984 – 7 September 1989', 'UDP (WorldStatesmen to 7 November 1989)', '联合民主党（WorldStatesmen作至'
         '1989年11月7日）', 'head_of_government'),
        ('R022671', 1989, 1993, F, CT, PM, '7 September 1989 – 3 July 1993', 'PUP (enwiki to 13 July, WorldStatesmen to 3 July 1993: the election of 30 June)',
         '人民联合党（英文维基作至7月13日，WorldStatesmen作至1993年7月3日：6月30日选举）', 'head_of_government'),
        ('R022672', 1993, 1998, F, CT, PM, '3 July 1993 – 28 August 1998', 'UDP', '联合民主党', 'head_of_government'),
        ('R022674', 1998, 2008, F, CT, PM, '28 August 1998 – 8 February 2008', 'PUP; re-elected 2003', '人民联合党；2003年连任', 'head_of_government'),
        ('R022675', 2008, 2020, F, CT, PM, '8 February 2008 – 12 November 2020', 'UDP; re-elected 2012 and 2015', '联合民主党；2012年与2015年连任', 'head_of_government'),
        ('R022676', 2020, '', F, CT, PM, '12 November 2020 – present', 'PUP; re-elected 12 March 2025; in office in November 2026 (Government of Belize Press '
         'Office, The Rio Times)', '人民联合党；2025年3月12日连任；2026年11月仍在任（伯利兹政府新闻办公室、The Rio Times）', 'head_of_government')]:
    chk(BLZ, rid, s, e, act, cert, title, dr, xen, xzh, role=role)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, **kw):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **kw)
SPANS = {FED: [(1823, 1841)], GTM: [(1839, '')], HND: [(1838, 1896), (1898, '')], BLZ: [(1981, '')], GRC: [(1896, 1898)]}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, **kw):
    """A row over the given years, cut at the polity's gaps (V10): one row per span it touches."""
    for s0, e0 in SPANS[pid_]:
        lo = s0 if s is None else max(int(s), s0)
        e0n = 9999 if e0 == '' else e0
        hi_ = e0n if e is None else min(9999 if e == '' else int(e), e0n)
        if lo > hi_:
            continue
        hi = '' if hi_ == 9999 else hi_
        A(pid_, attr, val, role, lo, hi, nen, nzh, cert=cert, sp=XA if lo == s0 else '', ep=XA if (hi == e0 and hi != '') else '', **kw)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
SH = lambda p, y: dict(share_pct=str(p), share_year=str(y))

# the Federal Republic
AS(FED, 'language', 'lang.spanish', 'official', 'Spanish, the language of the constitution, the Congress and the courts', '西班牙语，宪法、国会与法院之语言', CT)
AS(FED, 'religion', 'rel.catholicism', 'official', 'Catholicism "with the exclusion of the public exercise of any other" (constitution of 1824, art. 11)',
   '天主教，“排除任何其他宗教之公开活动”（1824年宪法第11条）', CT)
AS(FED, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population (WorldStatesmen: 85% in 1824, rough)', '天主教徒几占全部人口'
   '（WorldStatesmen：1824年85%，粗略）', PB)
AS(FED, 'ethnic_group', 'eth.mestizo', 'major', 'Mestizos about 39% in the estimate of 1840, Amerindians 37%, Creoles 23% (WorldStatesmen)', '1840年估计'
   '梅斯蒂索人约39%，美洲原住民37%，克里奥约人23%（WorldStatesmen）', PB, **SH(39, 1840))
AS(FED, 'capital', 'place.guatemala_city', 'seat', 'Guatemala City, the federal capital to 1834', '危地马拉城，至1834年为联邦首都', CT, e=1834)
AS(FED, 'capital', 'place.san_salvador', 'seat', 'San Salvador from 1834–1835 (Sonsonate in 1834–1835, WorldStatesmen), the seat of Morazán\'s and Vigil\'s '
   'governments', '1834—1835年起为圣萨尔瓦多（1834—1835年在松索纳特，WorldStatesmen），莫拉桑与比希尔政府驻地', CT, s=1834)
GT(FED, [(1823, 1825, 'gov.provisional', CT, 'The National Constituent Assembly and its Supreme Executive Power of three (D2 a)', '国民制宪会议及其三人最高'
          '行政权（D2 a）'),
         (1825, 1841, 'gov.rep.presidential', PB, 'A federal president elected under the constitution of 1824, with civil wars and interim presidents',
          '依1824年宪法选出之联邦总统，伴有内战与临时总统')])

# Guatemala
AS(GTM, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law (official in the constitution of 1985, art. 143, with the '
   'Mayan, Garifuna and Xinca languages recognised)', '西班牙语，政府与法律之语言（1985年宪法第143条定为官方语言，并承认玛雅、加里富纳与辛卡诸语言）', CT)
AS(GTM, 'language', 'lang.spanish', 'majority', 'Spanish the first language of about two-thirds from the mid-20th century (enwiki: about 65%)', '20世纪中叶起'
   '约三分之二人口以西班牙语为母语（英文维基：约65%）', PB, s=1950)
AS(GTM, 'religion', 'rel.catholicism', 'official', 'Catholicism, the state religion of the conservative republic, until the Liberal Revolution\'s '
   'separation of Church and state (1871–1879)', '天主教，保守派共和国之国教，至自由派革命实行政教分离（1871—1879年）', CT, e=1871)
AS(GTM, 'ideology', 'ideo.secularism', 'official', 'The Liberal Reform: the secular state of the constitution of 1879, kept in the later constitutions',
   '自由派改革：1879年宪法之世俗国家，此后历部宪法沿用', CT, s=1879)
AS(GTM, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population until the Protestant growth from the 1960s', '天主教徒几占全部'
   '人口，至1960年代起新教增长', PB, e=1970)
AS(GTM, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1970, e=2015)
AS(GTM, 'religion', 'rel.catholicism', 'major', 'Catholics 42.4% in 2023 (WorldStatesmen)', '2023年天主教徒42.4%（WorldStatesmen）', PB, s=2015, **SH(42.4, 2023))
AS(GTM, 'religion', 'rel.protestantism', 'minor', 'Evangelicals growing from the 1960s', '1960年代起福音派增长', PB, s=1970, e=1990)
AS(GTM, 'religion', 'rel.protestantism', 'major', 'Evangelicals 45.7% in 2023 (WorldStatesmen)', '2023年福音派45.7%（WorldStatesmen）', PB, s=1990, **SH(45.7, 2023))
AS(GTM, 'ethnic_group', 'eth.maya', 'majority', 'The indigenous (Maya) population 69% in the census of 1880 and 65% in 1940 (Lovell and Lutz)', '1880年'
   '人口普查原住民（玛雅人）占69%，1940年占65%（洛弗尔与卢茨）', PB, e=1964, **SH(69, 1880))
AS(GTM, 'ethnic_group', 'eth.maya', 'major', 'Maya 41.7% in the census of 2018 (WorldStatesmen)', '2018年人口普查玛雅人41.7%（WorldStatesmen）', CT, s=1964,
   **SH(41.7, 2018))
AS(GTM, 'ethnic_group', 'eth.mestizo', 'major', 'Ladinos (mestizos) about a third until the mid-20th century', '至20世纪中叶拉迪诺人（梅斯蒂索人）约占三分之一',
   PB, e=1964)
AS(GTM, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos (Ladinos) 56% in the census of 2018 (WorldStatesmen)', '2018年人口普查梅斯蒂索人（拉迪诺人）'
   '56%（WorldStatesmen）', CT, s=1964, **SH(56, 2018))
AS(GTM, 'capital', 'place.guatemala_city', 'seat', 'Guatemala City', '危地马拉城', CT)
GT(GTM, [(1839, 1851, 'gov.rep.presidential', PB, 'Chiefs of state and presidents chosen by the assembly, with Carrera\'s army behind them (D3 a)',
          '由议会选出之州长与总统，背后为卡雷拉之军队（D3 a）'),
         (1851, 1865, 'gov.personalist', CT, 'Carrera as president for life with the power to name his successor (D4 a)', '卡雷拉为有权指定继承人之终身总统（D4 a）'),
         (1865, 1871, 'gov.rep.presidential', PB, 'Cerna elected under the Acta Constitutiva', '塞尔纳依《组织法令》当选'),
         (1871, 1873, 'gov.provisional', CT, 'The provisional government of the Liberal Revolution', '自由派革命之临时政府'),
         (1873, 1885, 'gov.personalist', CT, 'Barrios\'s dictatorship, with the constitution of 1879 (D4 a)', '巴里奥斯之独裁，附1879年宪法（D4 a）'),
         (1885, 1898, 'gov.rep.presidential', PB, 'Presidents under the constitution of 1879 as reformed, with Reina Barrios\'s extension of 1897',
          '依修订之1879年宪法之总统，附雷纳·巴里奥斯1897年延任'),
         (1898, 1920, 'gov.personalist', CT, 'Estrada Cabrera\'s dictatorship with managed re-elections (D4 a)', '埃斯特拉达·卡夫雷拉之独裁与受操控之连任（D4 a）'),
         (1920, 1931, 'gov.rep.presidential', PB, 'Elected presidents, with Orellana\'s coup of 1921', '民选总统，附奥雷利亚纳1921年政变'),
         (1931, 1944, 'gov.personalist', CT, 'Ubico\'s dictatorship, his term extended by plebiscite (D4 a)', '乌维科之独裁，以公民投票延长任期（D4 a）'),
         (1944, 1945, 'gov.provisional', CT, 'The Revolutionary Government Junta (D8 a)', '革命政府执政委员会（D8 a）'),
         (1945, 1954, 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1945', '依1945年宪法选出之总统'),
         (1954, 1958, 'gov.auth', PB, 'Castillo Armas\'s anticommunist regime: the left banned, the president confirmed by plebiscite (D4 a)', '卡斯蒂略·阿马斯之'
          '反共政权：取缔左派，总统经公民投票确认（D4 a）'),
         (1958, 1963, 'gov.rep.presidential', CT, 'Ydígoras elected under the constitution of 1956', '伊迪戈拉斯依1956年宪法当选'),
         (1963, 1966, 'gov.military', CT, 'The army\'s government under Peralta Azurdia (D4 a)', '佩拉尔塔·阿苏尔迪亚之军政府（D4 a）'),
         (1966, 1970, 'gov.rep.presidential', PB, 'A civilian president under the constitution of 1965, with the army\'s autonomy', '依1965年宪法之文人总统，'
          '军队自主'),
         (1970, 1986, 'gov.military', PB, 'The army\'s candidates elected in managed elections, then the juntas of 1982–1986 (D4 a)', '经受操控选举当选之军方候选人，'
          '继以1982—1986年军人执政（D4 a）'),
         (1986, '', 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1985', '依1985年宪法选出之总统')])

# Honduras (rows cut at the gap of 1896–1898)
AS(HND, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law (official in the constitution of 1982, art. 6)', '西班牙语，'
   '政府与法律之语言（1982年宪法第6条定为官方语言）', CT)
AS(HND, 'language', 'lang.spanish', 'predominant', 'Spanish the language of nearly all Hondurans', '几乎全体洪都拉斯人之语言', PB)
AS(HND, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state until the Liberal Reform (constitution of 1880)', '天主教，'
   '国教，至自由派改革（1880年宪法）', CT, e=1880)
AS(HND, 'ideology', 'ideo.secularism', 'official', 'The Liberal Reform: separation of Church and state from the constitution of 1880, kept since',
   '自由派改革：1880年宪法起政教分离，沿用至今', CT, s=1880)
AS(HND, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population until the Protestant growth', '天主教徒几占全部人口，至新教增长',
   PB, e=1980)
AS(HND, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1980, e=2010)
AS(HND, 'religion', 'rel.catholicism', 'major', 'Catholics 33.4% in 2023 (WorldStatesmen)', '2023年天主教徒33.4%（WorldStatesmen）', PB, s=2010, **SH(33.4, 2023))
AS(HND, 'religion', 'rel.protestantism', 'minor', 'Evangelicals growing from the 1970s', '1970年代起福音派增长', PB, s=1980, e=2000)
AS(HND, 'religion', 'rel.protestantism', 'major', 'Evangelicals about a third to two-fifths', '福音派约占三分之一至五分之二', PB, s=2000, e=2020)
AS(HND, 'religion', 'rel.protestantism', 'majority', 'Evangelical Protestants 55% in 2023 (WorldStatesmen)', '2023年福音派新教徒55%（WorldStatesmen）', PB, s=2020,
   **SH(55, 2023))
AS(HND, 'ethnic_group', 'eth.mestizo', 'majority', 'Ladinos (mestizos) a majority in the census of 1887, the indigenous about 30% at the start of the '
   'century (Newson)', '1887年人口普查拉迪诺人（梅斯蒂索人）为多数，世纪初原住民约30%（纽森）', PB, e=1950)
AS(HND, 'ethnic_group', 'eth.mestizo', 'predominant', 'Mestizos 82.9% in 2013 (WorldStatesmen)', '2013年梅斯蒂索人82.9%（WorldStatesmen）', CT, s=1950,
   **SH(82.9, 2013))
AS(HND, 'capital', 'place.comayagua', 'seat', 'Comayagua, the seat of most governments (alternating with Tegucigalpa) until 1880', '科马亚瓜，至1880年为多数'
   '政府之驻地（与特古西加尔巴交替）', PB, e=1880)
AS(HND, 'capital', 'place.tegucigalpa', 'seat', 'Tegucigalpa, the capital from 1880 (Soto)', '特古西加尔巴，1880年起为首都（索托）', CT, s=1880)
GT(HND, [(1838, 1876, 'gov.rep.presidential', PB, 'Presidents chosen by Congress or by caudillos, with coups and rival governments', '由国会或考迪罗选定之总统，'
          '伴有政变与对立政府'),
         (1876, 1933, 'gov.rep.presidential', PB, 'Presidents under the liberal constitutions of 1880, 1894 and 1924, with civil wars', '依1880、1894、1924年自由派宪法'
          '之总统，伴有内战'),
         (1933, 1949, 'gov.personalist', CT, 'Carías\'s dictatorship, his term extended twice (D5 a)', '卡里亚斯之独裁，两度延长任期（D5 a）'),
         (1949, 1954, 'gov.rep.presidential', CT, 'Gálvez elected under the constitution of 1936', '加尔韦斯依1936年宪法当选'),
         (1954, 1956, 'gov.personalist', CT, 'Lozano as Supreme Head of State without Congress (D5 a)', '洛萨诺以最高国家元首身份统治，无国会（D5 a）'),
         (1956, 1957, 'gov.military', CT, 'The Military Government Junta (D5 a, D8 a)', '军政府执政委员会（D5 a，D8 a）'),
         (1957, 1963, 'gov.rep.presidential', CT, 'Villeda Morales under the constitution of 1957', '比列达·莫拉莱斯依1957年宪法执政'),
         (1963, 1971, 'gov.military', CT, 'López Arellano\'s military government (D5 a)', '洛佩斯·阿雷利亚诺之军政府（D5 a）'),
         (1971, 1972, 'gov.rep.presidential', CT, 'Cruz elected under the pact of national unity', '克鲁斯依民族团结协定当选'),
         (1972, 1982, 'gov.military', CT, 'The military heads of state and the junta of 1978 (D5 a)', '军人国家元首与1978年执政委员会（D5 a）'),
         (1982, 2009, 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1982', '依1982年宪法选出之总统'),
         (2009, 2010, 'gov.provisional', PB, 'Micheletti\'s interim government after the coup (D5 a, D9 a)', '政变后米切莱蒂之临时政府（D5 a，D9 a）'),
         (2010, '', 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1982', '依1982年宪法选出之总统')])

# Belize
AS(BLZ, 'language', 'lang.english', 'official', 'English, the official language', '英语，官方语言', CT)
AS(BLZ, 'language', 'lang.belizean_creole', 'major', 'Kriol, the lingua franca, spoken by most Belizeans', '克里奥尔语，通用语，多数伯利兹人能说', PB)
AS(BLZ, 'language', 'lang.spanish', 'major', 'Spanish, the first language of about half the people by the 2010s', '西班牙语，2010年代约半数人口之母语', PB)
AS(BLZ, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority until the census of 2000 (about half)', '至2000年人口普查天主教徒为多数（约半数）', PB, e=2000)
AS(BLZ, 'religion', 'rel.catholicism', 'major', 'Catholics 40.1% in the census of 2010 (WorldStatesmen)', '2010年人口普查天主教徒40.1%（WorldStatesmen）', CT,
   s=2000, **SH(40.1, 2010))
AS(BLZ, 'religion', 'rel.protestantism', 'major', 'Protestants 31.5% in the census of 2010 (WorldStatesmen)', '2010年人口普查新教徒31.5%（WorldStatesmen）', CT,
   **SH(31.5, 2010))
AS(BLZ, 'ethnic_group', 'eth.mestizo', 'major', 'Mestizos the largest group, below half, until the census of 2010', '至2010年人口普查梅斯蒂索人为最大族群，'
   '不足半数', PB, e=2010)
AS(BLZ, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 52.9% in the census of 2010 (WorldStatesmen)', '2010年人口普查梅斯蒂索人52.9%（WorldStatesmen）', CT,
   s=2010, **SH(52.9, 2010))
AS(BLZ, 'ethnic_group', 'eth.belizean_creole', 'major', 'Creoles 25.9% in the census of 2010 (WorldStatesmen), the largest group in the colony', '2010年'
   '人口普查克里奥尔人25.9%（WorldStatesmen），殖民地时期为最大族群', CT, **SH(25.9, 2010))
AS(BLZ, 'capital', 'place.belmopan', 'seat', 'Belmopan, the capital since 1970', '贝尔莫潘，1970年起为首都', CT)
GT(BLZ, [(1981, '', 'gov.mon.realm', CT, 'A Commonwealth realm with a governor-general and a prime minister responsible to the House of Representatives',
          '英联邦王国，设总督与对众议院负责之总理')])

# the Greater Republic
AS(GRC, 'language', 'lang.spanish', 'official', 'Spanish, the language of the Treaty of Amapala and the Diet', '西班牙语，《阿马帕拉条约》与议会之语言', CT)
AS(GRC, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population of the three republics', '三国人口几乎全为天主教徒', PB)
AS(GRC, 'ethnic_group', 'eth.mestizo', 'majority', 'Ladinos (mestizos) the majority in the three republics (rough)', '三国人口多数为拉迪诺人（梅斯蒂索人）（粗略）', DP)
AS(GRC, 'capital', 'place.san_salvador', 'seat', 'San Salvador, where the Diet was installed (Amapala the designated capital; the Federal Executive '
   'Council sat there in November 1898)', '圣萨尔瓦多，议会成立之地（阿马帕拉为指定首都；联邦执行委员会1898年11月驻此）', PB)
GT(GRC, [(1896, 1898, 'gov.rep', PB, 'A league of three republics with a Diet conducting their foreign relations (D6 a; as the Argentine Confederation of '
          '1831–1835)', '三国之联盟，由议会掌其外交（D6 a；同1831—1835年之阿根廷邦联）')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (HND, 'official', 'State of Honduras', '洪都拉斯州', 1838, 1862, 'Estado de Honduras', 'Estado de Honduras'),
        (HND, 'official', 'Republic of Honduras', '洪都拉斯共和国', 1862, 1896, 'República de Honduras (from 1862–1865; WorldStatesmen)', 'República de Honduras'
         '（1862—1865年起；WorldStatesmen）'),
        (HND, 'official', 'Republic of Honduras', '洪都拉斯共和国', 1898, '', 'República de Honduras', 'República de Honduras'),
        (BLZ, 'official', 'Belize', '伯利兹', 1981, '', 'The name in the constitution of 1981', '1981年宪法所定名称'),
        (GRC, 'official', 'Greater Republic of Central America', '中美洲大共和国', 1896, 1898, 'República Mayor de Centro América', 'República Mayor de Centro América'),
        (GRC, 'official', 'United States of Central America', '中美洲合众国', 1898, 1898, 'Estados Unidos de Centro América (1–29 November 1898)',
         'Estados Unidos de Centro América（1898年11月1—29日）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh)
def CL(name, y0, y1, a):
    return (f'Cliopatria\'s "{name}" layer for {y0}–{y1}, {a:,} km²', f'Cliopatria“{name}”{y0}—{y1}年图层，{a:,}平方公里')
def geo(tab, y):
    ks = sorted(tab)
    lo = max(k for k in ks if k <= y); hi = min(k for k in ks if k >= y)
    if lo == hi:
        return tab[lo]
    return round(tab[lo] * (tab[hi] / tab[lo]) ** ((y - lo) / (hi - lo)), 3)
GTP = {1778: 0.396149, 1870: 1.08, 1880: 1.224602, 1893: 1.364678, 1921: 2.0049, 1940: 2.2, 1945: 2.44, 1950: 3.146, 1955: 3.619, 1960: 4.141,
       1965: 4.736, 1970: 5.416, 1975: 6.194, 1980: 7.001, 1985: 7.92, 1990: 8.89, 2020: 17.916}
HNP = {1801: 0.128453, 1881: 0.307289, 1887: 0.331917, 1895: 0.398877, 1910: 0.553446, 1916: 0.605997, 1926: 0.700811, 1930: 0.854184, 1935: 0.962,
       1950: 1.487, 1955: 1.717, 1960: 2.002, 1965: 2.353, 1970: 2.691, 1975: 3.108, 1990: 4.904, 2010: 8.317, 2020: 9.905}
def GI(y):
    k = sorted(GTP)
    lo = max(x for x in k if x <= y); hi = min(x for x in k if x >= y)
    if lo == hi:
        return (f'the series value for {y} (enwiki "Demographics of Guatemala"; Lovell and Lutz)', f'{y}年系列数值（英文维基“Demographics of Guatemala”；洛弗尔与卢茨）')
    return (f'interpolated for {y} between {lo} ({GTP[lo]:g} million) and {hi} ({GTP[hi]:g} million) (enwiki "Demographics of Guatemala"; Lovell and Lutz)',
            f'据{lo}年（{GTP[lo]:g}百万）与{hi}年（{GTP[hi]:g}百万）内插之{y}年数据（英文维基“Demographics of Guatemala”；洛弗尔与卢茨）')
def HI(y):
    k = sorted(HNP)
    lo = max(x for x in k if x <= y); hi = min(x for x in k if x >= y)
    if lo == hi:
        return (f'the series value for {y} (enwiki "Demographics of Honduras"; the UN series from 1950)', f'{y}年系列数值（英文维基“Demographics of Honduras”；'
                '1950年起为联合国系列）')
    return (f'interpolated for {y} between {lo} ({HNP[lo]:g} million) and {hi} ({HNP[hi]:g} million) (enwiki "Demographics of Honduras"; CEPAL)',
            f'据{lo}年（{HNP[lo]:g}百万）与{hi}年（{HNP[hi]:g}百万）内插之{y}年数据（英文维基“Demographics of Honduras”；CEPAL）')
CEN = lambda y, n: (f'census of {y}, {n}', f'{y}年人口普查，{n}')
def GP(y, cert=PB):
    p = geo(GTP, y)
    m = 'census' if y in (1880, 1893, 1921) else 'estimate'
    txt = CEN(y, f'{int(GTP[y] * 1e6):,}') if m == 'census' else GI(y)
    return p, y, m, (CT if m == 'census' else cert), txt[0], txt[1]
def HP(y, cert=PB):
    p = geo(HNP, y)
    m = 'census' if y in (1881, 1887, 1895, 1910, 1916, 1926, 1930) else 'estimate'
    txt = CEN(y, f'{int(HNP[y] * 1e6):,}') if m == 'census' else HI(y)
    return p, y, m, (CT if m == 'census' else cert), txt[0], txt[1]
UPC = CL('United Provinces of Central America', 1824, 1839, 443683)
G1, G2, G3, G4 = (CL('Guatemala', 1842, 1912, 109084), CL('Guatemala', 1920, 1978, 109084), CL('Guatemala', 1979, 1991, 108915),
                  CL('Guatemala', 1992, 2024, 109084))
H1, H2, H3, H4, H5 = (CL('Honduras', 1846, 1852, 108992), CL('Honduras', 1861, 1894, 115625), CL('Honduras', 1895, 1978, 115175),
                      CL('Honduras', 1979, 1991, 115119), CL('Honduras', 1992, 2024, 115175))
BZ = CL('Belize', 1983, 2024, 22651)
FPOP = lambda y, p: (p, y, 'estimate', DP, f'rough: back-projected from WorldStatesmen\'s 1.9 million for 1839 at about 2% a year (no census of the '
                     f'federation)', f'粗略：据WorldStatesmen之1839年1.9百万以年约2%回推（联邦无人口普查）')
MEAS = {
    FED: [M(443.683, 1824, 'gis', PB, *UPC, *FPOP(1824, 1.4)),
          M(443.683, 1827, 'gis', PB, *UPC, *FPOP(1827, 1.5)),
          M(443.683, 1834, 'gis', PB, *UPC, *FPOP(1834, 1.7)),
          M(443.683, 1838, 'gis', PB, UPC[0] + ', before the secessions of 1838–1839', UPC[1] + '，1838—1839年诸州脱离前', 1.9, 1839, 'estimate', PB,
            'WorldStatesmen\'s estimate for 1839 (1,900,000)', 'WorldStatesmen之1839年估计（1,900,000）')],
    GTM: [M(109.084, 1845, 'gis', CT, *G1, *GP(1845, DP)), M(109.084, 1858, 'gis', CT, *G1, *GP(1858, DP)), M(109.084, 1868, 'gis', CT, *G1, *GP(1868)),
          M(109.084, 1872, 'gis', CT, *G1, *GP(1872)), M(109.084, 1880, 'gis', CT, *G1, *GP(1880)), M(109.084, 1893, 'gis', CT, *G1, *GP(1893)),
          M(109.084, 1910, 'gis', CT, *G1, *GP(1910)), M(109.084, 1921, 'gis', CT, *G2, *GP(1921)), M(109.084, 1940, 'gis', CT, *G2, *GP(1940)),
          M(109.084, 1945, 'gis', CT, *G2, *GP(1945)), M(109.084, 1950, 'gis', CT, *G2, *GP(1950, CT)), M(109.084, 1955, 'gis', CT, *G2, *GP(1955, CT)),
          M(109.084, 1960, 'gis', CT, *G2, *GP(1960, CT)), M(109.084, 1965, 'gis', CT, *G2, *GP(1965, CT)), M(109.084, 1968, 'gis', CT, *G2, *GP(1968)),
          M(108.915, 1980, 'gis', CT, *G3, *GP(1980, CT)), M(108.915, 1990, 'gis', CT, *G3, *GP(1990, CT)), M(109.084, 2020, 'gis', CT, *G4, *GP(2020, CT))],
    HND: [M(108.992, 1850, 'gis', PB, *H1, *HP(1850, DP)), M(115.625, 1887, 'gis', CT, *H2, *HP(1887)), M(115.175, 1910, 'gis', CT, *H3, *HP(1910)),
          M(115.175, 1926, 'gis', CT, *H3, *HP(1926)), M(115.175, 1935, 'gis', CT, *H3, *HP(1935)), M(115.175, 1950, 'gis', CT, *H3, *HP(1950, CT)),
          M(115.175, 1955, 'gis', CT, *H3, *HP(1955, CT)), M(115.175, 1957, 'gis', CT, *H3, *HP(1957)), M(115.175, 1960, 'gis', CT, *H3, *HP(1960, CT)),
          M(115.175, 1965, 'gis', CT, *H3, *HP(1965, CT)), M(115.175, 1972, 'gis', CT, *H3, *HP(1972)), M(115.175, 1975, 'gis', CT, *H3, *HP(1975, CT)),
          M(115.119, 1990, 'gis', CT, *H4, *HP(1990, CT)), M(115.175, 2010, 'gis', CT, *H5, *HP(2010, CT)), M(115.175, 2020, 'gis', CT, *H5, *HP(2020, CT))],
    BLZ: [M(22.651, 1983, 'gis', CT, *BZ, 0.148, 1981, 'estimate', CT, 'the yearly series for 1981 (enwiki "Demographics of Belize")', '1981年系列数值'
            '（英文维基“Demographics of Belize”）'),
          M(22.651, 1990, 'gis', CT, *BZ, 0.189, 1990, 'estimate', CT, 'the yearly series for 1990 (enwiki)', '1990年系列数值（英文维基）'),
          M(22.651, 2000, 'gis', CT, *BZ, 0.249765, 2000, 'estimate', CT, 'the yearly series for 2000 (enwiki)', '2000年系列数值（英文维基）'),
          M(22.651, 2010, 'gis', CT, *BZ, 0.323598, 2010, 'estimate', CT, 'the yearly series for 2010 (enwiki)', '2010年系列数值（英文维基）'),
          M(22.651, 2022, 'gis', CT, *BZ, 0.397484, 2022, 'census', CT, 'census of 2022, 397,484 (enwiki)', '2022年人口普查，397,484（英文维基）')],
    GRC: [M(263.907, 1898, 'estimate', PB, 'the three republics (enwiki infobox, 263,907 km²; no Cliopatria layer)', '三国合计（英文维基信息框，263,907平方公里；'
            '无Cliopatria图层）', 1.72, 1898, 'estimate', PB, 'the estimate for 1898 in the enwiki infobox (1,720,000)', '英文维基信息框之1898年估计（1,720,000）')]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e, (sid, s, e, ay)
        assert s <= py <= e, (sid, s, e, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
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
SF, SG, SHN, SB = SRC[FED], SRC[GTM], SRC[HND], SRC[BLZ]
# the Federal Republic
ev('Act of Independence of Central America', '中美洲独立法案', 'evt.independence', 1821, 1821, [(CAS, 'affected', '')],
   'The provincial deputation and the notables at Guatemala City declared the independence of the Kingdom of Guatemala from Spain on 15 September 1821.',
   '1821年9月15日，省议会与名流于危地马拉城宣布危地马拉王国脱离西班牙独立。', SF, wikidata='Q5656897')
ev('Annexation of Central America to the Mexican Empire', '中美洲并入墨西哥帝国', 'evt.annexation', 1822, 1823, [(MXE, 'party', '')],
   'The provinces of the former Kingdom of Guatemala joined the Mexican Empire on 5 January 1822; Filísola\'s army subdued San Salvador (1823); the '
   'annexation was declared void on 1 July 1823.', '前危地马拉王国诸省于1822年1月5日并入墨西哥帝国；菲利索拉之军平定圣萨尔瓦多（1823年）；1823年7月1日宣布并入无效。',
   SF, wikidata='Q5695562')
ev('Declaration of the absolute independence of Central America', '中美洲宣布完全独立', 'evt.independence', 1823, 1823, [(FED, 'party', ST_)],
   'The National Constituent Assembly declared the provinces "free and independent of old Spain, of Mexico and of any other power" on 1 July 1823.',
   '1823年7月1日，国民制宪会议宣布诸省“脱离旧西班牙、墨西哥及任何其他强权而自由独立”。', SF)
ev('Constitution of the Federal Republic of Central America', '中美洲联邦共和国宪法', 'evt.constitution', 1824, 1824, [(FED, 'party', '')],
   'The federal constitution of 22 November 1824, modelled on those of the United States and of Cádiz.', '1824年11月22日联邦宪法，仿美国宪法与加的斯宪法。', SF,
   wikidata='Q5784702')
ev('First Central American Civil War', '第一次中美洲内战', 'evt.civil_war', 1826, 1829, [(FED, 'party', PH_)],
   'Arce\'s federal government and the Guatemalan conservatives against the liberals of El Salvador and Honduras under Morazán, who took Guatemala City '
   'on 13 April 1829.', '阿尔塞之联邦政府与危地马拉保守派对莫拉桑率领之萨尔瓦多、洪都拉斯自由派，后者于1829年4月13日攻占危地马拉城。', SF, wikidata='Q17633452')
ev('Second Central American Civil War', '第二次中美洲内战', 'evt.civil_war', 1838, 1840, [(FED, 'party', PH_), (HND, 'party', '')],
   'Morazán\'s federalists against Carrera and the seceding states, from Nicaragua\'s exit (1838) to Morazán\'s defeat at Guatemala City (March 1840).',
   '莫拉桑之联邦派对卡雷拉与脱离诸州，自尼加拉瓜退出（1838年）至莫拉桑于危地马拉城战败（1840年3月）。', SF, wikidata='Q20015062')
ev('Secession of Honduras from the federation', '洪都拉斯脱离联邦', 'evt.independence', 1838, 1838, [(HND, 'party', ST_), (FED, 'affected', '')],
   'The Honduran assembly declared the state independent of the federation on 26 October 1838, reaffirmed on 15 November 1838.', '1838年10月26日洪都拉斯议会宣布'
   '本州脱离联邦独立，1838年11月15日重申。', SHN)
ev('Secession of Guatemala from the federation', '危地马拉脱离联邦', 'evt.independence', 1839, 1839, [(GTM, 'party', ST_), (FED, 'affected', '')],
   'After Carrera took Guatemala City and reinstated Rivera Paz (13 April 1839), the Guatemalan assembly\'s decree of 17 April 1839 resumed the state\'s '
   'sovereignty.', '卡雷拉攻占危地马拉城并恢复里维拉·帕斯之职（1839年4月13日）后，危地马拉议会1839年4月17日法令恢复本州主权。', SG)
ev('Morazán\'s defeat at Guatemala City', '莫拉桑于危地马拉城之败', 'evt.battle', 1840, 1840, [(GTM, 'party', ''), (FED, 'affected', '')],
   'Morazán took Guatemala City on 18 March 1840 but was routed by Carrera the next day and went into exile; Vigil\'s federal government ended.',
   '莫拉桑于1840年3月18日攻占危地马拉城，次日为卡雷拉击溃并流亡；比希尔之联邦政府随之终结。', SF)
ev('Salvadoran declaration of 1841', '1841年萨尔瓦多宣言', 'evt.independence', 1841, 1841, [(SLV, 'party', ''), (FED, 'affected', EN_)],
   'El Salvador, the last member of the federation, declared itself a free and independent republic (30 January – 2 February 1841).', '联邦最后之成员萨尔瓦多'
   '宣布为自由独立之共和国（1841年1月30日—2月2日）。', SF)
# Guatemala
ev('Battle of La Arada', '阿拉达之战', 'evt.battle', 1851, 1851, [(GTM, 'party', PH_), (HND, 'party', '')],
   'Carrera beat the allied Honduran and Salvadoran army near Chiquimula (2 February 1851), securing the conservative order in Guatemala.', '卡雷拉于奇基穆拉附近'
   '击败洪都拉斯与萨尔瓦多联军（1851年2月2日），稳固危地马拉之保守派秩序。', SG, wikidata='Q2890498')
ev('Carrera made president for life', '卡雷拉成为终身总统', 'evt.reform', 1854, 1854, [(GTM, 'party', '')],
   'A junta of notables declared Carrera "supreme and perpetual leader of the nation" with the power to name his successor (21 October 1854).',
   '名流会议宣布卡雷拉为有权指定继承人之“国家最高终身领袖”（1854年10月21日）。', SG)
ev('Wyke–Aycinena Treaty', '怀克—艾西内纳条约', 'evt.treaty', 1859, 1859, [(GTM, 'party', ''), (GBR, 'party', '')],
   'Guatemala recognised the boundary of British Honduras (30 April 1859) in exchange for a road the British never built; Guatemala later renounced it (1940).',
   '危地马拉承认英属洪都拉斯之边界（1859年4月30日），以换取英国从未修建之道路；危地马拉后废止之（1940年）。', SG)
ev('Death of Rafael Carrera', '拉斐尔·卡雷拉之死', 'evt.succession', 1865, 1865, [(GTM, 'party', PH_)],
   'Carrera died on 14 April 1865; Aycinena acted until the assembly elected Cerna, Carrera\'s choice.', '卡雷拉于1865年4月14日去世；艾西内纳代理，至议会选出卡雷拉所选之'
   '塞尔纳。', SG)
ev('1871 Guatemalan Revolution', '1871年危地马拉革命', 'evt.revolution', 1871, 1871, [(GTM, 'party', PH_)],
   'The liberals under García Granados and Barrios rose in Mexico\'s border country and took Guatemala City (30 June 1871), ending thirty years of '
   'conservative rule.', '加西亚·格拉纳多斯与巴里奥斯率自由派于墨西哥边境起事，攻占危地马拉城（1871年6月30日），结束三十年保守派统治。', SG, wikidata='Q6107157')
ev('Battle of Chalchuapa', '查尔丘阿帕之战', 'evt.battle', 1885, 1885, [(GTM, 'party', PH_), (SLV, 'party', '')],
   'Barrios, trying to unite Central America by force, was killed attacking Salvadoran positions at Chalchuapa (2 April 1885).', '巴里奥斯欲以武力统一中美洲，'
   '于查尔丘阿帕进攻萨尔瓦多阵地时阵亡（1885年4月2日）。', SG, wikidata='Q2888283')
ev('Assassination of José María Reina Barrios', '何塞·玛丽亚·雷纳·巴里奥斯遇刺', 'evt.assassination', 1898, 1898, [(GTM, 'party', PH_)],
   'Reina Barrios was shot in Guatemala City on 8 February 1898; Estrada Cabrera, the first designate, took power.', '雷纳·巴里奥斯于1898年2月8日在危地马拉城'
   '遭枪杀；第一顺位继任人埃斯特拉达·卡夫雷拉掌权。', SG)
ev('Fall of Estrada Cabrera', '埃斯特拉达·卡夫雷拉倒台', 'evt.revolt', 1920, 1920, [(GTM, 'party', PH_)],
   'The Unionist Party and the Assembly declared Estrada Cabrera insane (8 April 1920); after a week of fighting he surrendered (15 April 1920).',
   '统一党与议会宣布埃斯特拉达·卡夫雷拉精神失常（1920年4月8日）；经一周战斗后其投降（1920年4月15日）。', SG)
ev('Election of Jorge Ubico', '豪尔赫·乌维科当选', 'evt.election', 1931, 1931, [(GTM, 'party', PH_)],
   'Ubico, the only candidate, was elected in February 1931 and took office on 14 February 1931.', '乌维科为唯一候选人，于1931年2月当选，2月14日就职。', SG)
ev('Guatemalan Revolution', '危地马拉革命', 'evt.revolution', 1944, 1954, [(GTM, 'party', PH_)],
   'The strikes that forced Ubico out (June 1944), the October Revolution against Ponce Vaides (20 October 1944) and the reforms of Arévalo and Árbenz, '
   'the "ten years of spring".', '迫使乌维科下台之罢工（1944年6月），推翻蓬塞·巴德斯之十月革命（1944年10月20日）及阿雷瓦洛与阿本斯之改革，“十年之春”。', SG,
   wikidata='Q5614269')
ev('Decree 900', '第900号法令', 'evt.reform', 1952, 1952, [(GTM, 'party', '')],
   'Árbenz\'s agrarian reform law (17 June 1952) expropriated uncultivated estates, including United Fruit lands, for some 100,000 families.', '阿本斯之土地改革法'
   '（1952年6月17日）征收闲置庄园（包括联合果品公司土地），分予约十万户。', SG, wikidata='Q5249665')
ev('1954 Guatemalan coup d\'état', '1954年危地马拉政变', 'evt.coup', 1954, 1954, [(GTM, 'party', PH_), (USA, 'party', '')],
   'The CIA-organised invasion by Castillo Armas\'s Liberation Army and the army\'s refusal to fight forced Árbenz to resign (27 June 1954).', '中央情报局组织之'
   '卡斯蒂略·阿马斯“解放军”入侵与军队拒战迫使阿本斯辞职（1954年6月27日）。', SG, wikidata='Q976887')
ev('Assassination of Carlos Castillo Armas', '卡洛斯·卡斯蒂略·阿马斯遇刺', 'evt.assassination', 1957, 1957, [(GTM, 'party', '')],
   'Castillo Armas was shot by a palace guard on 26 July 1957.', '卡斯蒂略·阿马斯于1957年7月26日为宫廷卫兵枪杀。', SG)
ev('Guatemalan coup of 1963', '1963年危地马拉政变', 'evt.coup', 1963, 1963, [(GTM, 'party', PH_)],
   'The army under Defence Minister Peralta Azurdia deposed Ydígoras (31 March 1963) to prevent Arévalo\'s return in the election.', '国防部长佩拉尔塔·阿苏尔迪亚'
   '率军队废黜伊迪戈拉斯（1963年3月31日），以阻止阿雷瓦洛于选举中复出。', SG)
ev('Guatemalan Civil War', '危地马拉内战', 'evt.civil_war', 1960, 1996, [(GTM, 'party', '')],
   'From the officers\' revolt of 13 November 1960 to the peace accord of 29 December 1996: the army and its paramilitaries against the leftist '
   'guerrillas (from 1982 the URNG); about 200,000 killed or disappeared.', '自1960年11月13日军官起事至1996年12月29日和平协定：军队及其准军事组织对左翼游击队'
   '（1982年起为危地马拉全国革命联盟）；约二十万人遇害或失踪。', SG, wikidata='Q1282732')
ev('Guatemalan genocide', '危地马拉种族灭绝', 'evt.mass_atrocity', 1981, 1983, [(GTM, 'party', '')],
   'The army\'s scorched-earth campaigns against the Maya of the highlands under Lucas García and Ríos Montt.', '卢卡斯·加西亚与里奥斯·蒙特治下军队对高地玛雅人之'
   '焦土作战。', SG, wikidata='Q2789344')
ev('1982 Guatemalan coup d\'état', '1982年危地马拉政变', 'evt.coup', 1982, 1982, [(GTM, 'party', '')],
   'Young officers deposed Lucas García (23 March 1982) and installed a junta under Ríos Montt.', '少壮军官废黜卢卡斯·加西亚（1982年3月23日），扶立里奥斯·蒙特'
   '为首之执政委员会。', SG, wikidata='Q113835155')
ev('Constitution of Guatemala of 1985', '1985年危地马拉宪法', 'evt.constitution', 1985, 1985, [(GTM, 'party', '')],
   'The constituent assembly adopted the constitution of 31 May 1985, in force from 14 January 1986 with Cerezo\'s inauguration.', '制宪会议通过1985年5月31日'
   '宪法，1986年1月14日随塞雷索就职施行。', SG, wikidata='Q5164195')
ev('Cerezo\'s inauguration', '塞雷索就职', 'evt.election', 1986, 1986, [(GTM, 'party', PH_)],
   'Vinicio Cerezo, elected in December 1985, became the first civilian president in sixteen years (14 January 1986).', '1985年12月当选之比尼西奥·塞雷索就任十六年来'
   '首位文人总统（1986年1月14日）。', SG)
ev('1993 Guatemalan constitutional crisis', '1993年危地马拉宪政危机', 'evt.coup', 1993, 1993, [(GTM, 'party', '')],
   'Serrano dissolved Congress and the courts (25 May 1993); the Constitutional Court, the army and the protests forced him out (1 June 1993).',
   '塞拉诺解散国会与法院（1993年5月25日）；宪法法院、军队与抗议迫其下台（1993年6月1日）。', SG, wikidata='Q4588556')
ev('Guatemalan peace accord of 1996', '1996年危地马拉和平协定', 'evt.treaty', 1996, 1996, [(GTM, 'party', PH_)],
   'The Agreement on a Firm and Lasting Peace between the government and the URNG, signed on 29 December 1996.', '政府与危地马拉全国革命联盟于1996年12月29日签署'
   '《稳定持久和平协定》。', SG)
ev('2015 Guatemalan protests', '2015年危地马拉抗议', 'evt.revolt', 2015, 2015, [(GTM, 'party', '')],
   'Mass protests over the customs fraud uncovered by the CICIG led to the resignation and arrest of President Pérez Molina (3 September 2015).',
   '反有罪不罚委员会揭露之海关舞弊引发大规模抗议，致佩雷斯·莫利纳总统辞职被捕（2015年9月3日）。', SG, wikidata='Q20857005')
ev('2023 Guatemalan general election', '2023年危地马拉大选', 'evt.election', 2023, 2023, [(GTM, 'party', '')],
   'Bernardo Arévalo of Semilla won the run-off of 20 August 2023 and took office on 15 January 2024 after the prosecutors\' attempts to block him.',
   '种子运动之贝尔纳多·阿雷瓦洛赢得2023年8月20日决选，在检方阻挠后于2024年1月15日就职。', SG, wikidata='Q105748077')
# Honduras and the Greater Republic
ev('Treaty of Comayagua', '科马亚瓜条约', 'evt.treaty', 1859, 1861, [(HND, 'party', ''), (GBR, 'party', '')],
   'Britain ceded the Bay Islands and recognised Honduran sovereignty over the Mosquitia in Honduras (28 November 1859); Honduras took possession on 1 June '
   '1861.', '英国割让海湾群岛并承认洪都拉斯对其境内莫斯基蒂亚之主权（1859年11月28日）；洪都拉斯于1861年6月1日接管。', SHN)
ev('Soto\'s Liberal Reform', '索托之自由派改革', 'evt.reform', 1876, 1883, [(HND, 'party', PH_)],
   'Marco Aurelio Soto and Ramón Rosa\'s reforms: the codes, the mining and railway concessions, public schooling, the separation of Church and state '
   '(1880) and the move of the capital to Tegucigalpa (1880).', '马尔科·奥雷利奥·索托与拉蒙·罗萨之改革：法典，矿业与铁路特许，公共教育，政教分离（1880年）与首都迁至'
   '特古西加尔巴（1880年）。', SHN)
ev('Founding of the Greater Republic of Central America', '中美洲大共和国成立', 'evt.unification', 1896, 1896,
   [(GRC, 'party', ST_), (HND, 'party', EN_), (SLV, 'party', ''), (NIC, 'party', '')],
   'Under the Treaty of Amapala (20 June 1895) the Diet of Honduras, El Salvador and Nicaragua was installed at San Salvador on 15 September 1896 and took '
   'over their foreign relations.', '依《阿马帕拉条约》（1895年6月20日），洪都拉斯、萨尔瓦多与尼加拉瓜之议会于1896年9月15日在圣萨尔瓦多成立，接掌三国外交。', GRS)
ev('Dissolution of the Greater Republic of Central America', '中美洲大共和国解体', 'evt.coup', 1898, 1898, [(GRC, 'affected', EN_), (SLV, 'party', '')],
   'General Tomás Regalado\'s coup in El Salvador (13–14 November 1898) withdrew it from the United States of Central America; the Federal Executive Council '
   'declared the union dissolved (29 November 1898) and Honduras resumed its sovereignty.', '托马斯·雷加拉多将军于萨尔瓦多发动政变（1898年11月13—14日），使其退出'
   '中美洲合众国；联邦执行委员会宣布联合解体（1898年11月29日），洪都拉斯恢复主权。', GRS)
ev('Honduran civil war of 1924', '1924年洪都拉斯内战', 'evt.civil_war', 1924, 1924, [(HND, 'party', '')],
   'After the disputed election of 1923 and López Gutiérrez\'s stay in office, Carías\'s revolution took Tegucigalpa; the United States brokered the Pact of '
   'Amapala and Tosta\'s provisional government (April 1924).', '1923年争议选举与洛佩斯·古铁雷斯留任后，卡里亚斯之革命攻占特古西加尔巴；美国斡旋《阿马帕拉协定》与托斯塔'
   '临时政府（1924年4月）。', SHN)
ev('Honduran revolution of 1911', '1911年洪都拉斯革命', 'evt.revolt', 1911, 1911, [(HND, 'party', PH_)],
   'Manuel Bonilla\'s rising from British Honduras (from December 1910), financed by the banana planter Samuel Zemurray, forced Dávila out; the '
   'Tamarind agreement brokered by the United States made Bertrand acting president (28 March 1911).', '曼努埃尔·博尼利亚自英属洪都拉斯起事（1910年12月起），'
   '由香蕉种植园主塞缪尔·泽默里资助，迫使达维拉下台；美国斡旋之塔马林德协议使贝尔特兰任代理总统（1911年3月28日）。', SHN)
ev('Inauguration of Tiburcio Carías Andino', '蒂武尔西奥·卡里亚斯·安迪诺就职', 'evt.election', 1933, 1933, [(HND, 'party', PH_)],
   'Carías, elected in October 1932, took office on 1 February 1933 and ruled until 1949.', '卡里亚斯于1932年10月当选，1933年2月1日就职，统治至1949年。', SHN)
ev('1954 Honduras general strike', '1954年洪都拉斯总罢工', 'evt.revolt', 1954, 1954, [(HND, 'party', PH_)],
   'The banana workers\' strike on the north coast (May–July 1954) won the right to organise and led to the labour code.', '北部海岸香蕉工人罢工（1954年5—7月）'
   '争得组织权，促成劳动法。', SHN, wikidata='Q5532394')
ev('Honduran coup of 1956', '1956年洪都拉斯政变', 'evt.coup', 1956, 1956, [(HND, 'party', PH_)],
   'The army deposed Lozano (21 October 1956) and governed through a junta until the constitution of 1957.', '军队废黜洛萨诺（1956年10月21日），经执政委员会统治至'
   '1957年宪法。', SHN)
ev('1963 Honduran coup d\'état', '1963年洪都拉斯政变', 'evt.coup', 1963, 1963, [(HND, 'party', PH_)],
   'Colonel López Arellano deposed Villeda Morales ten days before the election (3 October 1963).', '洛佩斯·阿雷利亚诺上校于选举前十日废黜比列达·莫拉莱斯'
   '（1963年10月3日）。', SHN, wikidata='Q4571109')
ev('Football War', '足球战争', 'evt.war', 1969, 1969, [(HND, 'party', ''), (SLV, 'party', '')],
   'The four-day war of July 1969 after Honduras expelled Salvadoran settlers, with the World Cup qualifiers as its spark.', '1969年7月洪都拉斯驱逐萨尔瓦多移民后'
   '爆发之四日战争，以世界杯预选赛为导火索。', SHN, wikidata='Q223085')
ev('1972 Honduran coup d\'état', '1972年洪都拉斯政变', 'evt.coup', 1972, 1972, [(HND, 'party', PH_)],
   'López Arellano deposed President Cruz (4 December 1972) and ruled as head of state.', '洛佩斯·阿雷利亚诺废黜克鲁斯总统（1972年12月4日），以国家元首身份统治。',
   SHN, wikidata='Q126123367')
ev('1975 Honduran coup d\'état', '1975年洪都拉斯政变', 'evt.coup', 1975, 1975, [(HND, 'party', '')],
   'After the Bananagate bribery scandal the army replaced López Arellano with Melgar Castro (22 April 1975).', '“香蕉门”贿赂丑闻后，军队以梅尔加尔·卡斯特罗取代'
   '洛佩斯·阿雷利亚诺（1975年4月22日）。', SHN, wikidata='Q4576634')
ev('1981 Honduran general election', '1981年洪都拉斯大选', 'evt.election', 1981, 1981, [(HND, 'party', '')],
   'The Liberal Suazo Córdova won the election of 29 November 1981 and took office under the constitution of 1982 (27 January 1982).', '自由党人苏亚索·科尔多瓦'
   '赢得1981年11月29日大选，依1982年宪法就职（1982年1月27日）。', SHN, wikidata='Q15816543')
ev('Hurricane Mitch', '飓风米奇', 'evt.natural_disaster', 1998, 1998, [(HND, 'affected', ''), (GTM, 'affected', ''), (NIC, 'affected', '')],
   'The hurricane of October–November 1998 killed about 7,000 in Honduras and destroyed much of its infrastructure and crops.', '1998年10—11月之飓风在洪都拉斯致约'
   '七千人死亡，摧毁其大部分基础设施与作物。', SHN, wikidata='Q390115')
ev('2009 Honduran coup d\'état', '2009年洪都拉斯政变', 'evt.coup', 2009, 2009, [(HND, 'party', PH_)],
   'The army seized President Zelaya on the morning of his non-binding referendum and flew him to Costa Rica (28 June 2009); Congress named Micheletti.',
   '军队于塞拉亚总统举行非约束性公投当日清晨将其拘押并送往哥斯达黎加（2009年6月28日）；国会任命米切莱蒂。', SHN, wikidata='Q1073488')
ev('Inauguration of Porfirio Lobo', '波菲里奥·洛沃就职', 'evt.election', 2010, 2010, [(HND, 'party', PH_)],
   'Lobo, elected in November 2009, took office on 27 January 2010, ending the interim government; Zelaya left for the Dominican Republic.', '2009年11月当选之'
   '洛沃于2010年1月27日就职，结束临时政府；塞拉亚前往多米尼加共和国。', SHN)
ev('2025 Honduran general election', '2025年洪都拉斯大选', 'evt.election', 2025, 2025, [(HND, 'party', '')],
   'Nasry Asfura of the National Party was declared elected on 24 December 2025 after a disputed count and took office on 27 January 2026.', '国民党之纳斯里·'
   '阿斯夫拉经争议计票后于2025年12月24日宣布当选，2026年1月27日就职。', SHN, wikidata='Q110160181')
# Belize
ev('Independence of Belize', '伯利兹独立', 'evt.independence', 1981, 1981, [(BLZ, 'party', ST_), (GBR, 'party', '')],
   'Belize became independent on 21 September 1981, with British forces staying against the Guatemalan claim.', '伯利兹于1981年9月21日独立，英军留驻以防危地马拉之主张。',
   SB)
for y_, en_, q_, nen, nzh in [
        (1984, '1984 Belizean general election', 'Q4883007', 'The UDP under Esquivel won the election of 14 December 1984, ending the PUP\'s rule since 1961.',
         '埃斯基维尔领导之联合民主党赢得1984年12月14日大选，结束人民联合党自1961年以来之执政。'),
        (1998, '1998 Belizean general election', 'Q3722293', 'The PUP under Said Musa won 26 of 29 seats on 27 August 1998.', '赛义德·穆萨领导之人民联合党于1998年'
         '8月27日赢得29席中之26席。'),
        (2008, '2008 Belizean general election', 'Q4883012', 'The UDP under Dean Barrow won 25 of 31 seats on 7 February 2008.', '迪安·巴罗领导之联合民主党于2008年'
         '2月7日赢得31席中之25席。'),
        (2020, '2020 Belizean general election', 'Q30588520', 'The PUP under Johnny Briceño won 26 of 31 seats on 11 November 2020.', '约翰尼·布里塞尼奥领导之人民联合党'
         '于2020年11月11日赢得31席中之26席。')]:
    zh_ = f'{y_}年伯利兹大选'
    ev(en_, zh_, 'evt.election', y_, y_, [(BLZ, 'party', PH_)], nen, nzh, SB, wikidata=q_)

# ------------------------------------------------------------------ 9. relations
for a, b, typ, s, e, cert, src, nen, nzh in [
        (FED, MXE, 'split_from', 1823, '', CT, SF, 'the absolute independence after the annexation of 1822–1823', '1822—1823年并入后之完全独立'),
        (FED, SLV, 'succeeded_by', 1841, '', DP, SF, 'El Salvador, the last member, declared itself a republic (D1 a)', '最后之成员萨尔瓦多宣布为共和国（D1 a）'),
        (GTM, FED, 'split_from', 1839, '', CT, SG, 'the decree of 17 April 1839', '1839年4月17日法令'),
        (HND, FED, 'split_from', 1838, '', CT, SHN, 'the secession of 26 October 1838', '1838年10月26日脱离'),
        (HND, GRC, 'member_of', 1896, '', CT, GRS, 'member state of the Greater Republic, 1896–1898 (D6 a)', '中美洲大共和国成员国，1896—1898年（D6 a）')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. records (exclusions.csv): D11 a
XS = []
def X(**k):
    XS.append(d.add_exclusion(**k))
X(name_en='Abortive Central American unions (the Confederation of Central America of the Pact of Chinandega, 1842–1844; the Federation of Central '
          'America, October–November 1852)', name_zh='中美洲未成之联合（《奇南德加公约》之中美洲邦联，1842—1844年；中美洲联邦，1852年10—11月）',
  start=1842, end=1852, start_precision=XA, end_precision=XA, region_id=REG, outcome='i3', related_polity_id=FED, source=X2(W, CAW, WSG),
  reason_en='Recorded in B4 (D11 a). El Salvador, Honduras and Nicaragua agreed at Chinandega (1842) on a confederation whose Supreme Delegate, Fruto '
            'Chamorro, sat from 29 March to 1 December 1844 (after a federal council under Juan Lindo in March 1844; Guatemala left in June 1844), '
            'without the members\' armies or revenue and amid the war of 1844–1845 between them; the Federation of 1852 had provisional presidents for '
            'four weeks (13 October – 10 November 1852) (WorldStatesmen "Guatemala": Central America). Neither held its members\' foreign relations for '
            'about a year (I3; I5 v1.12 step 1 fails), so the members stay whole. The Greater Republic of 1896–1898 is P02459; the Federation of '
            '1921–1922 is X1574 (S360)',
  reason_zh='于B4记录（D11 a）。萨尔瓦多、洪都拉斯与尼加拉瓜于奇南德加（1842年）议定邦联，其最高代表弗鲁托·查莫罗自1844年3月29日至12月1日在任（此前1844年3月有'
            '胡安·林多主持之联邦委员会；危地马拉于1844年6月退出），无成员国之军队与财政，且成员国间爆发1844—1845年战争；1852年联邦仅有为期四周之临时总统（1852年10月13日—'
            '11月10日）（WorldStatesmen“Guatemala”：Central America）。二者均未掌成员国外交约一年（I3；不符I5 v1.12第1步），故成员国保持完整。1896—1898年大共和国为'
            'P02459；1921—1922年联邦为X1574（S360）')

# ------------------------------------------------------------------ 11. administrations (W10; D12 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Baymen\'s settlement in the Bay of Honduras (c. 1638–1862)', name_zh='洪都拉斯湾之湾民定居点（约1638—1862年）', type='colony', start=1638,
    end=1862, start_precision=CA, certainty=PB, admin_polity_ids=X2(ENG, GBR), present_day_codes='BLZ', source=X2(W, BZW, WSB),
    note_en='W10 (S360; X1571): English logwood cutters (the Baymen) on the Belize river from about 1638, tolerated by the treaties of 1670, 1763, 1783 and '
            '1786 under Spanish sovereignty; governed by their Public Meeting and magistrates under Burnaby\'s Code (1765), under the superintendent of '
            'the Black River settlement (1749–1787; A0900) and then by their own superintendents subordinate to Jamaica (from 10 March 1787); the Spanish '
            'attack on St. George\'s Caye repulsed (September 1798); a colony in practice from 1840, until the letters patent of 1862 (A0906).',
    note_zh='W10（S360；X1571）：约1638年起伯利兹河上之英格兰洋苏木伐木者（湾民），依1670、1763、1783与1786年诸条约在西班牙主权下获容许；由其公众大会与治安官依《伯纳比法典》'
            '（1765年）治理，先隶黑河定居点监督（1749—1787年；A0900），1787年3月10日起由隶属牙买加之本地监督治理；击退西班牙对圣乔治礁之进攻（1798年9月）；1840年起实为殖民地，'
            '至1862年特许状（A0906）。')
ADM(name_en='Colony of British Honduras (1862–1981)', name_zh='英属洪都拉斯殖民地（1862—1981年）', type='colony', start=1862, end=1981, admin_polity_ids=GBR,
    present_day_codes='BLZ', wikidata='Q1643555', source=X2(W, BZW, WSB),
    note_en='W10 (S360; X1572): a colony under a lieutenant governor subordinate to Jamaica from 12 May 1862, a crown colony from 1871, separate from Jamaica '
            '(31 October 1884); semi-responsible government (1954), self-government under Premier George Price (1 January 1964), renamed Belize (1 June '
            '1973), until independence (21 September 1981; P01282).',
    note_zh='W10（S360；X1572）：1862年5月12日起为隶属牙买加之副总督治下殖民地，1871年为直辖殖民地，1884年10月31日脱离牙买加；半责任政府（1954年），乔治·普赖斯总理治下'
            '自治（1964年1月1日），改称伯利兹（1973年6月1日），至独立（1981年9月21日；P01282）。')
ADM(name_en='British Roatán (Port Royal, 1742–1752)', name_zh='英属罗阿坦（皇家港，1742—1752年）', type='military_occupation', start=1742, end=1752, certainty=PB,
    admin_polity_ids=GBR, present_day_codes='HND', source=X2(W, HNW, WSH),
    note_en='W10 (S360; X1571): Port Royal on Roatán re-occupied and fortified by the British under John Caulfield (23 June 1742) during the War of Jenkins\' '
            'Ear, abandoned in 1752; the woodcutters\' refuge of 1779–1782 under Dalrymple, ended by the Spanish destruction of Port Royal (March 1782), '
            'is noted here (WorldStatesmen "Honduras": Bay Islands).',
    note_zh='W10（S360；X1571）：詹金斯之耳战争期间，英国于1742年6月23日由约翰·考尔菲尔德重占并设防罗阿坦岛皇家港，1752年放弃；1779—1782年达尔林普尔治下之伐木者避难地，'
            '以西班牙摧毁皇家港（1782年3月）告终，附记于此（WorldStatesmen“Honduras”：Bay Islands）。')
ADM(name_en='British Bay Islands (1841–1861)', name_zh='英属海湾群岛（1841—1861年）', type='colony', start=1841, end=1861, admin_polity_ids=GBR,
    present_day_codes='HND', source=X2(W, HNW, WSH),
    note_en='W10 (S360; X1572): the islands settled from the Caymans from 1836, claimed by the superintendent of Belize (11 April 1839) and held by Britain '
            'from November 1841 under chief magistrates, the Colony of the Bay Islands from 15 June 1852 (lieutenant governor: the superintendent of '
            'Belize); ceded to Honduras by the Treaty of Comayagua (28 November 1859) and handed over on 1 June 1861.',
    note_zh='W10（S360；X1572）：1836年起自开曼移民定居，伯利兹监督于1839年4月11日宣布占有，1841年11月起由英国以首席治安官管辖，1852年6月15日起为海湾群岛殖民地（副总督由'
            '伯利兹监督兼任）；依《科马亚瓜条约》（1859年11月28日）割让洪都拉斯，1861年6月1日交接。')
ADM(name_en='Swan Islands under the United States (1863–1972)', name_zh='美国治下之天鹅群岛（1863—1972年）', type='colony', start=1863, end=1972, certainty=PB,
    admin_polity_ids=USA, present_day_codes='HND', wikidata='Q1547671', source=X2(W, HNW, WSH),
    note_en='W10 (S360; X1572; D12 a): claimed under the Guano Islands Act (11 February 1863) and worked by guano companies, later a radio, weather and '
            'aviation station with a handful of residents; Honduras maintained its claim, and the United States ceded the islands by the treaty of 22 '
            'November 1971 (in force 1 September 1972).',
    note_zh='W10（S360；X1572；D12 a）：依《鸟粪岛法》（1863年2月11日）宣布占有，由鸟粪公司经营，后为无线电、气象与航空站，居民寥寥；洪都拉斯坚持主张，美国依1971年11月22日'
            '条约（1972年9月1日生效）归还诸岛。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S356)
for pid_, name, rel_, q, nen, nzh in [
        (FED, 'United Provinces of Central America', 'same', 'Q190025', 'Layer 1824–1839 (443.7) (date_check: start +1, end −2)', '图层1824—1839年（443.7）'
         '（date_check：起始+1，终止−2）'),
        (GTM, 'Guatemala', 'same', 'Q774', 'Layers 1840–2024 (82.8 without Los Altos in 1840–1841; 109.1 from 1842) (date_check: start +1)', '图层1840—2024年'
         '（1840—1841年不含洛斯阿尔托斯为82.8；1842年起109.1）（date_check：起始+1）'),
        (HND, 'Honduras', 'same', 'Q783', 'Layers 1840–2024 (109.0–115.6; no gap for 1897) (date_check: start +2; the gap of 1896–1898 is not in Cliopatria)',
         '图层1840—2024年（109.0—115.6；1897年无中断）（date_check：起始+2；1896—1898年之中断Cliopatria未见）'),
        (BLZ, 'Belize', 'same', 'Q242', 'Layer 1983–2024 (22.7) (date_check: start +2)', '图层1983—2024年（22.7）（date_check：起始+2）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on the enwiki pages (imageinfo checked)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (FED, 1823, 1824, 'Flag of the United Provinces of Central America.svg', 'Flag of the United Provinces of Central America', '中美洲联合省旗', CT,
         'The blue-white-blue triband with the arms of the United Provinces (WorldStatesmen: 21 August 1823 – 22 November 1824)', '饰联合省国徽之蓝白蓝三色旗'
         '（WorldStatesmen：1823年8月21日—1824年11月22日）'),
        (FED, 1824, 1841, 'Flag of the Federal Republic of Central America.svg', 'Flag of the Federal Republic of Central America', '中美洲联邦共和国国旗', CT,
         'The triband with the federal arms of the constitution of 1824 (WorldStatesmen to March 1840)', '饰1824年宪法联邦国徽之三色旗（WorldStatesmen作至1840年3月）'),
        (GTM, 1839, 1843, 'Flag of Guatemala (1838-1843).svg', 'Flag of the State of Guatemala', '危地马拉州旗', PB, 'The state flag (WorldStatesmen "1839 - 26 '
         'Oct 1843")', '州旗（WorldStatesmen“1839 - 26 Oct 1843”）'),
        (GTM, 1843, 1851, 'Flag of Guatemala (1843-1851).svg', 'Flag of Guatemala', '危地马拉国旗', PB, 'From 26 October 1843 (WorldStatesmen)', '1843年10月26日起'
         '（WorldStatesmen）'),
        (GTM, 1851, 1858, 'Flag of Guatemala (1851-1858).svg', 'Flag of Guatemala', '危地马拉国旗', CT, 'The conservative flag with the Spanish red and yellow '
         'added (14 March 1851)', '加入西班牙红黄二色之保守派国旗（1851年3月14日）'),
        (GTM, 1858, 1871, 'Flag of Guatemala (1858–1871).svg', 'Flag of Guatemala', '危地马拉国旗', CT, 'From 31 May 1858 (WorldStatesmen)', '1858年5月31日起'
         '（WorldStatesmen）'),
        (GTM, 1871, 1968, 'Flag of Guatemala (1871–1968).svg', 'Flag of Guatemala', '危地马拉国旗', CT, 'The vertical blue-white-blue flag with the quetzal arms of '
         '17 August and 18 November 1871', '1871年8月17日与11月18日之竖条蓝白蓝旗，饰格查尔鸟国徽'),
        (GTM, 1968, 1997, 'Flag of Guatemala (1968–1997).svg', 'Flag of Guatemala', '危地马拉国旗', CT, 'The arms redrawn (15 September 1968)', '国徽重绘'
         '（1968年9月15日）'),
        (GTM, 1997, '', 'Flag of Guatemala.svg', 'Flag of Guatemala', '危地马拉国旗', CT, 'The current design of 1997 (enwiki)', '1997年之现行式样（英文维基）'),
        (HND, 1838, 1866, 'Flag of Honduras (1839-1866).svg', 'Flag of Honduras', '洪都拉斯国旗', PB, 'The plain blue-white-blue triband kept after the union '
         '(enwiki)', '联合解体后沿用之素面蓝白蓝三色旗（英文维基）'),
        (HND, 1866, 1896, 'Flag of Honduras (1866–1949).svg', 'Flag of Honduras', '洪都拉斯国旗', CT, 'Five stars added by Medina\'s decree (16 February – 7 March '
         '1866)', '梅迪纳法令加五星（1866年2月16日—3月7日）'),
        (HND, 1898, 1949, 'Flag of Honduras (1866–1949).svg', 'Flag of Honduras', '洪都拉斯国旗', CT, 'The flag of 1866 after the union', '联合解体后之1866年国旗'),
        (HND, 1949, 2022, 'Flag of Honduras (1949–2022, 2026–present).svg', 'Flag of Honduras', '洪都拉斯国旗', CT, 'Decree of 18–26 January 1949 under Gálvez',
         '加尔韦斯任内1949年1月18—26日法令'),
        (HND, 2022, 2026, 'Flag of Honduras (2022–2026).svg', 'Flag of Honduras', '洪都拉斯国旗', CT, 'The turquoise shade flown from Xiomara Castro\'s inauguration '
         '(27 January 2022)', '自希奥马拉·卡斯特罗就职（2022年1月27日）起悬挂之绿松石色'),
        (HND, 2026, '', 'Flag of Honduras (1949–2022, 2026–present).svg', 'Flag of Honduras', '洪都拉斯国旗', CT, 'The navy blue restored on 27 January 2026',
         '2026年1月27日恢复海军蓝'),
        (BLZ, 1981, 2019, 'Flag of Belize (1981–2019).svg', 'Flag of Belize', '伯利兹国旗', CT, 'Adopted on independence day (21 September 1981)', '独立日'
         '（1981年9月21日）采用'),
        (BLZ, 2019, '', 'Flag of Belize.svg', 'Flag of Belize', '伯利兹国旗', CT, 'The standardised specification of 2019', '2019年标准化规格'),
        (GRC, 1896, 1898, 'Flag of the Greater Republic of Central America (1898).svg', 'Flag of the Greater Republic of Central America', '中美洲大共和国国旗',
         PB, 'The old federation\'s flag with gold stars (Treaty of Amapala, art. 11: the arms and flag "serán los mismos de la antigua federación"; enwiki '
         'dates the file 1898)', '旧联邦国旗饰金星（《阿马帕拉条约》第11条：国徽与国旗“与旧联邦相同”；英文维基标为1898年）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
COUPS = g('D', 'Coups and civil wars.', '政变与内战。')
MILR = g('D', 'Military rule.', '军人统治。')
DICT = g('D', 'Personal dictatorship.', '个人独裁。')
SMALL = g('C', 'Small army.', '小规模军队。')
EXP = g('C', 'Coffee and banana exports.', '咖啡与香蕉出口。')
ELECT = g('B', 'Competitive elections.', '竞争性选举。')
POOR = g('D', 'Mass poverty and forced labour.', '普遍贫困与强制劳役。')
RT = {
  FED: [CC(g('D', 'Bankrupt treasury; British loan.', '国库破产；英国借款。'), SMALL, OR, OR, g('C', 'Constituent assembly; triumvirates.', '制宪会议；三人执政。'),
           g('A', 'Slavery abolished, 1824.', '1824年废除奴隶制。')),
        CC(g('D', 'War and unpaid debts.', '战争与未偿债务。'), g('C', 'Civil war between federal and state forces.', '联邦与州军内战。'), OR, OR, COUPS, OR),
        CC(g('D', 'Indigo slump; debts.', '靛蓝萧条；债务。'), g('B', 'Morazán\'s victories.', '莫拉桑之胜。'), g('B', 'Liberal schools and press.', '自由派学校与报刊。'),
           OR, g('C', 'Liberal federal government amid revolts.', '叛乱中之自由派联邦政府。'), g('B', 'Civil marriage, jury trials.', '民事婚姻，陪审审判。')),
        CC(g('D', 'War devastation.', '战争破坏。'), g('D', 'Lost the war to Carrera.', '败于卡雷拉。'), OR, OR, g('D', 'Federation dissolving.', '联邦解体。'),
           g('D', 'Cholera and civil war.', '霍乱与内战。'))],
  GTM: [CC(g('C', 'Cochineal exports.', '胭脂虫出口。'), g('B', 'Carrera beat Morazán and Los Altos.', '卡雷拉胜莫拉桑与洛斯阿尔托斯。'), OR, OR,
           g('C', 'Assembly presidents under the army.', '军队之下之议会总统。'), OR),
        CC(g('C', 'Cochineal, then early coffee.', '胭脂虫，继而早期咖啡。'), g('B', 'Won at La Arada; fought Walker.', '阿拉达获胜；抗击沃克。'), OR, OR, DICT,
           g('C', 'Indigenous lands protected.', '保护原住民土地。')),
        CC(g('C', 'Coffee spreading.', '咖啡扩展。'), SMALL, OR, OR, g('C', 'Conservative presidential rule.', '保守派总统统治。'), OR),
        CC(EXP, SMALL, OR, OR, g('C', 'Provisional revolutionary government.', '革命临时政府。'), OR),
        CC(g('B', 'Coffee boom; railways begun.', '咖啡繁荣；铁路兴建。'), g('C', 'Lost the war of union.', '统一战争失败。'), g('B', 'Secular schools; university.', '世俗学校；大学。'),
           g('B', 'Telegraph and railways.', '电报与铁路。'), DICT, POOR),
        CC(g('B', 'Coffee prosperity to 1897.', '1897年前咖啡繁荣。'), SMALL, g('B', 'Exposición Centroamericana, 1897.', '1897年中美洲博览会。'), g('C', 'Railway building.', '铁路建设。'),
           g('C', 'Presidents with extended terms.', '延长任期之总统。'), POOR),
        CC(g('C', 'Coffee and United Fruit.', '咖啡与联合果品公司。'), SMALL, OR, g('C', 'Railway to Puerto Barrios.', '通巴里奥斯港之铁路。'), DICT, POOR),
        CC(g('C', 'Quetzal currency; coffee.', '格查尔货币；咖啡。'), SMALL, OR, OR, g('C', 'Elections and a coup.', '选举与政变。'), POOR),
        CC(g('C', 'Depression; roads built.', '萧条；修路。'), SMALL, OR, g('C', 'Roads and airfields.', '公路与机场。'), DICT, g('D', 'Vagrancy law forced labour.', '流浪法强制劳动。')),
        CC(OR, SMALL, OR, OR, g('C', 'Revolutionary junta; new constitution.', '革命执政委员会；新宪法。'), g('B', 'Forced labour abolished.', '废除强制劳动。')),
        CC(g('B', 'Growth; agrarian reform.', '增长；土地改革。'), SMALL, g('B', 'Literacy and schooling drive.', '扫盲与教育运动。'), OR, ELECT,
           g('A', 'Labour code, social security, land reform.', '劳动法、社会保障、土地改革。')),
        CC(OR, g('C', 'Won by a CIA-backed invasion.', '借中情局支持之入侵取胜。'), OR, OR, g('D', 'Anticommunist dictatorship.', '反共独裁。'),
           g('D', 'Land reform reversed; repression.', '撤销土地改革；镇压。')),
        CC(g('C', 'Central American Common Market.', '中美洲共同市场。'), SMALL, OR, OR, g('C', 'Elected president; revolts.', '民选总统；叛乱。'), OR),
        CC(g('C', 'Common market growth.', '共同市场增长。'), g('C', 'Counter-insurgency.', '反游击战。'), OR, OR, MILR, OR),
        CC(g('C', 'Steady growth.', '稳定增长。'), g('C', 'Counter-insurgency campaigns.', '反游击作战。'), OR, OR, g('C', 'Civilian president under the army.', '军队监护下之文人总统。'),
           g('D', 'Death squads.', '敢死队。')),
        CC(g('C', 'Growth, then the 1980s crisis.', '增长，继而1980年代危机。'), g('C', 'Large counter-insurgency army.', '大规模反游击军队。'), OR, OR, MILR,
           g('D', 'Genocide in the highlands.', '高地种族灭绝。')),
        CC(g('C', 'Debt crisis and recovery.', '债务危机与复苏。'), g('C', 'Civil war continuing.', '内战持续。'), OR, OR,
           g('C', 'Civilian rule; a failed self-coup.', '文人统治；自我政变失败。'), g('D', 'Poverty and impunity.', '贫困与有罪不罚。')),
        CC(g('B', 'Largest economy of Central America.', '中美洲最大经济体。'), SMALL, g('B', 'Maya languages recognised; universities.', '承认玛雅语言；大学。'),
           OR, g('C', 'Elections amid corruption.', '腐败中之选举。'), g('C', 'High poverty; peace held.', '高度贫困；和平维持。'))],
  HND: [CC(g('D', 'Poor ranching and mining.', '贫困之牧业与矿业。'), g('D', 'Invaded by Guatemala and Walker.', '遭危地马拉与沃克入侵。'), OR,
           g('D', 'No roads or railways.', '无公路与铁路。'), COUPS, OR),
        CC(g('C', 'Mining concessions.', '矿业特许。'), SMALL, g('B', 'Codes, schools, national library.', '法典、学校、国家图书馆。'), g('C', 'Telegraph; first railway.', '电报；首条铁路。'),
           g('C', 'Liberal reform; revolts.', '自由派改革；叛乱。'), OR),
        CC(g('C', 'Banana concessions begin.', '香蕉特许开始。'), g('D', 'Defeated by Nicaragua, 1907.', '1907年败于尼加拉瓜。'), OR, OR, COUPS, OR),
        CC(g('B', 'World\'s leading banana exporter.', '世界首要香蕉出口国。'), g('D', 'Civil war; US marines.', '内战；美国海军陆战队。'), OR,
           g('C', 'Fruit-company railways.', '果品公司铁路。'), COUPS, g('D', 'Company towns.', '公司城镇。')),
        CC(g('C', 'Banana disease; depression.', '香蕉病害；萧条。'), SMALL, OR, OR, DICT, g('D', 'Repression of opponents.', '镇压反对派。')),
        CC(g('C', 'Central bank; income tax.', '中央银行；所得税。'), SMALL, OR, OR, g('C', 'Elected president.', '民选总统。'), OR),
        CC(OR, SMALL, OR, OR, DICT, g('B', 'Strike won union rights.', '罢工争得工会权利。')),
        CC(OR, SMALL, OR, OR, MILR, OR),
        CC(g('C', 'Common market growth.', '共同市场增长。'), SMALL, OR, OR, ELECT, g('B', 'Labour code; social security.', '劳动法；社会保障。')),
        CC(OR, g('D', 'Lost the Football War.', '足球战争失利。'), OR, OR, MILR, OR),
        CC(OR, SMALL, OR, OR, g('C', 'Pact government.', '协定政府。'), OR),
        CC(g('C', 'Hurricane Fifi; growth.', '飓风菲菲；增长。'), SMALL, OR, OR, MILR, g('C', 'Land reform of 1975.', '1975年土地改革。')),
        CC(g('C', 'Maquilas and remittances.', '加工出口与侨汇。'), g('C', 'Contra bases; US aid.', '反政府武装基地；美援。'), OR, OR, ELECT,
           g('D', 'Poverty; Mitch\'s devastation.', '贫困；米奇之破坏。')),
        CC(g('D', 'Aid suspended after the coup.', '政变后援助中止。'), SMALL, OR, OR, g('D', 'Unrecognised coup government.', '未获承认之政变政府。'), g('D', 'Repression of protests.', '镇压抗议。')),
        CC(g('C', 'Remittances; maquilas.', '侨汇；加工出口。'), SMALL, OR, OR, g('C', 'Elections; disputed re-election.', '选举；争议连任。'),
           g('D', 'Violence and emigration.', '暴力与移民潮。'))],
  BLZ: [CC(g('C', 'Sugar and citrus.', '蔗糖与柑橘。'), g('D', 'Defended by British troops.', '依赖英军防卫。'), OR, OR, ELECT, OR),
        CC(g('C', 'Tourism and agriculture.', '旅游与农业。'), g('D', 'Tiny defence force.', '微小防卫部队。'), OR, OR, ELECT, OR),
        CC(g('C', 'Debt crisis.', '债务危机。'), g('D', 'Tiny defence force.', '微小防卫部队。'), OR, OR, ELECT, OR),
        CC(g('C', 'Oil and tourism.', '石油与旅游。'), g('D', 'Tiny defence force.', '微小防卫部队。'), OR, OR, ELECT, OR),
        CC(g('C', 'Debt restructuring; tourism.', '债务重组；旅游。'), g('D', 'Tiny defence force.', '微小防卫部队。'), OR, OR, ELECT, OR)],
  GRC: [CC(EXP, g('D', 'No common army.', '无共同军队。'), OR, OR, g('C', 'A diet for foreign affairs only.', '仅掌外交之议会。'), OR)]}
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
for pid_ in NEW:
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert NEW == ('P02459',), NEW
assert XS == ['X1592'], XS
assert AD == ['A0905', 'A0906', 'A0907', 'A0908', 'A0909'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S360: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
