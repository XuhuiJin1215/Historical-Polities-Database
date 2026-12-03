"""S348 — S3-G17-B3: New Granada and Venezuela. The United Provinces of New Granada (P00937), the First, Second and Third Republics of
Venezuela (P00938, P01433, P01434), Gran Colombia (P00960), the Republic of Colombia (P01045) and the Bolivarian Republic of Venezuela
(P01342) re-phased by government type and their ruler lists checked; the Free and Independent State of Cundinamarca added (S345 C029); the
Wayuu (C017) and the provincial states of the independence unions (C027) recorded; the New Kingdom of Granada, the Viceroyalty of New
Granada, the Province of Venezuela and the Captaincy General of Venezuela as administrations (W10; S345 C013).
Standards v1.64 (R4 a: the provinces of the independence unions are members; R2 a: frontier peoples need a common ruler or standing
government; S51: the declaration of independence starts a polity; S62: Venezuela since January 2026 re-checked under I2; S309 D1; the S328
labels: every span note states its start and end status in both languages).
Every ruler row checked against the English Wikipedia ("List of presidents of Colombia", "List of presidents of Venezuela" and the articles
named in the sources below) and an independent list: WorldStatesmen "Colombia" and "Venezuela", read 2026-12-01; office changes after June
2026 checked by web search.
PROPOSED 2026-12-01 (S348). Report notes/sessions/2026-12-01-S348-G17-B3.md. Templates: changes/S347_G17_B2.py, changes/S346_G17_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The triumvirate of the United Provinces (1814–1815): 'a' entered by its presiding members in turn (WorldStatesmen: Castillo y Rada,
     García Rovira, Pey, Rodríguez Torices; 4 rows, 3 legacy member rows replaced) | 'b' every member entered (about 8 rows).
  D2 The executive of the First Republic: 'a' the three members of the first triumvirate (Mendoza, Escalona, Padrón; weekly rotating
     chair) and Miranda; the second triumvirate of April–May 1812 noted on Miranda's row | 'b' the second triumvirate entered too (+3).
  D3 Cundinamarca's start (C029): 'a' the declaration of absolute independence (July 1813), with its years under Ferdinand VII as king
     (1811–1813) as the nominal start (S51, X1527) | 'b' from the constitution of April 1811 (+2 years, +2 rows).
  D4 The Third Republic's start: 'a' 1817 kept (Angostura taken, the Council of State), with Bolívar's proclamation as Supreme Chief
     (May 1816) as the nominal start | 'b' from 1816.
  D5 Gran Colombia 1828–1830: 'a' gov.personalist (Bolívar's Organic Decree of 27 August 1828 suspended the constitution) | 'b'
     gov.rep.presidential (no phase boundary in 1828: −1 phase).
  D6 Reyes's Quinquenio (1904–1909): 'a' gov.personalist (Congress closed, a hand-picked National Assembly) | 'b' gov.rep.presidential.
  D7 Colombia 1946–1953: 'a' gov.rep.presidential (elected presidents; Congress closed under the state of siege from November 1949, noted)
     | 'b' gov.auth from 1949 (+1 phase).
  D8 The Colombian junta of 1957–1958: 'a' its president Gabriel París entered (enwiki and WorldStatesmen list him) | 'b' its five members
     (+4 rows).
  D9 Venezuela 1945–1948: 'a' one phase, gov.provisional (the Revolutionary Government Junta governed 28 of its 37 months; Gallegos
     elected under the constitution of 1947, noted) | 'b' Gallegos's presidency split off (+1 short phase).
  D10 Venezuelan strongmen behind nominal presidents: 'a' Gómez entered as effective ruler 1914–1922 and 1929–1931 and Pérez Jiménez
     1950–1952 (+3 rows) | 'b' not entered (presidents only).
  D11 Venezuela after 1999: 'a' 1999–2013 gov.rep.presidential (probable; a hybrid regime noted), 2013–2026 gov.auth (probable) | 'b'
     gov.auth from 1999 or from 2017.
  D12 Venezuela since January 2026 (S62): 'a' a phase of the same polity, gov.auth, Delcy Rodríguez acting president (no treaty control
     or occupation authority, I2 T2 re-checked) | 'b' no separate phase (the Maduro phase continues).
Run from the repo root:  python changes/S348_G17_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S348')
DATE = '2026-12-01'
W = 'enwiki'
UPNG, VE1, VE2, VE3, GCO, COL, VEN = 'P00937', 'P00938', 'P01433', 'P01434', 'P00960', 'P01045', 'P01342'
CAS, ECU, PAN, USA = 'P00579', 'P00975', 'P01052', 'P00895'
TAG = ('S3-G17-B3 (S348): ', 'S3-G17-B3（S348）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'
EP = ''

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    NGW=('enwiki_new_granada_g17b3', 'English Wikipedia, "United Provinces of New Granada", "First Republic of New Granada", "Free and Independent State of '
         'Cundinamarca", "Spanish reconquest of New Granada", "Bogotá Province" (built-in browser, through the API, S348)',
         'https://en.wikipedia.org/wiki/United_Provinces_of_New_Granada',
         'The United Provinces "from 1810 to 1816 ... a federation with a parliamentary system, consisting of a weak executive and strong congress"; the Act '
         'of Federation of 27 November 1811 "ratified by the provinces of Antioquia, Cartagena, Neiva, Pamplona and Tunja", "each province was free to write '
         'its own constitution and form its own government"; a triumvirate inaugurated 5 October 1814; Congress in Santa Fe from 12 January 1815 after '
         'Bolívar forced Cundinamarca into the Union (December 1814); "reconquered by Spain in 1816". List table: Torres president of the Congress 27 October '
         '1812 – 5 October 1814; triumvirs Castillo y Rada, Fernández Madrid, Camacho (5 October 1814 – 25 January 1815), García Rovira (25 November 1814 – 25 '
         'March 1815), Pey (25 March – 15 November 1815), Valenzuela, Rodríguez Torices (28 July – 15 November 1815), Villavicencio; presidents Torres 15 '
         'November 1815 – 12 March 1816, Fernández Madrid 14 March – 22 June 1816, García Rovira 22 June – 16 July 1816, Serrano 16 July – 16 September 1816. '
         'Cundinamarca: the constitution of April 1811 "established Cundinamarca as a Catholic and constitutional monarchy, under the absent Ferdinand VII (it '
         'would only declare full independence from Spain in August 1813)"; Lozano president 1 April – 29 September 1811, Nariño 30 September 1811 – 13 '
         'August 1813 ("dictator for life" June 1813), Manuel Bernardo Álvarez 13 August 1813 – 12 December 1814 ("Independence declared on 16 July 1813"); '
         'Nariño captured at Pasto (May 1814); "Bolívar ... to force terms in December" 1814. Bogotá Province: population 119,779 (1789), 172,000 (1820).'),
    VZW=('enwiki_venezuela_independence_g17b3', 'English Wikipedia, "First Republic of Venezuela", "Second Republic of Venezuela", "Third Republic of '
         'Venezuela", "Venezuelan Declaration of Independence", "Admirable Campaign", "Congress of Angostura", "Guayana campaign" (built-in browser, through the '
         'API, S348)', 'https://en.wikipedia.org/wiki/First_Republic_of_Venezuela',
         'The First Republic "lasting from 5 July 1811, to 25 July 1812", the Supreme Junta of Caracas (19 April 1810) taking power "in the name of Ferdinand '
         'VII", the congress "set up a triumvirate"; the Second Republic "declared by Simón Bolívar on 7 August 1813", "Caracas was reoccupied by the '
         'Royalists on 16 July 1814, after a series of defeats at the hands of José Tomás Boves"; the Third Republic 1817–1819, "Appointments to the Council of '
         'State were done by its Supreme Commander, Simón Bolívar", ended when the Congress of Angostura "decreed the union of Venezuela with New Granada".'),
    GCW=('enwiki_gran_colombia_g17b3', 'English Wikipedia, "Gran Colombia", "Dissolution of Gran Colombia", "Colombian Constitution of 1821", "Convention of '
         'Ocaña" (built-in browser, through the API, S348)', 'https://en.wikipedia.org/wiki/Gran_Colombia',
         '"proclaimed through the Fundamental Law of the Republic of Colombia, issued during the Congress of Angostura (1819), but did not come into being '
         'until the Congress of Cúcuta (1821) promulgated the Constitution of Cúcuta. It was constituted as a unitary centralist state"; "dissolved in 1831"; '
         'population after independence 2,583,799; Bolívar president 1819 – 4 May 1830 with vice-presidents Zea (16 February 1819 – 21 March 1820), Roscio (21 '
         'March 1820 – 10 March 1821), Nariño (4 April – 6 June 1821), Castillo y Rada (6 June – 3 October 1821), Santander (3 October 1821 – 27 August 1828); '
         'Mosquera 4 May – 4 September 1830, Urdaneta 4 September 1830 – 30 April 1831, Caycedo vice-president 30 April – 21 November 1831.'),
    COLW=('enwiki_colombia_g17b3', 'English Wikipedia, "Colombia", "List of presidents of Colombia", "Demographics of Colombia", "Religion in Colombia", '
          '"Regeneration (Colombia)", "Rafael Reyes", "La Violencia", "National Front (Colombia)", "Gustavo Rojas Pinilla", "1953 Colombian coup d\'état", '
          '"Colombian Constitution of 1886", "Colombian Constitution of 1991", "Thousand Days\' War", "Secession of Panama from Colombia", "Flag of Colombia" '
          '(built-in browser, through the API, S348)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Colombia',
          'Presidents of the Republic of New Granada, the Granadine Confederation, the United States of Colombia and the Republic of Colombia from 1832 to "Abelardo '
          'de la Espriella Otero ... 7 August 2026 – Incumbent"; "The 21 June 2026 election run-off vote ended in a win for right-wing candidate, Abelardo de la '
          'Espriella"; area 1,141,748 km²; the censuses 1835 1,687,109; 1851 2,243,730; 1864 2,441,300; 1870 2,681,637; 1905 4,533,777; 1918 5,855,077; 1938 '
          '8,701,816; 1951 11,548,172; 1964 17,484,508; 1985 27,837,932; 1993 33,109,839; 2005 41,468,384; 2018 48,258,494; 2026 (projection) 53,399,171; UN '
          '1955 14,225,000; the 2018 census "non-ethnic population" 87.6%, Indigenous 4.3%; Catholics 70.9%, Protestants 16.7%; "Rojas deposed the President '
          'of Colombia in a coup d\'état ... then under the military junta of General Gabriel París"; Panama seceded 1903.'),
    VENW=('enwiki_venezuela_g17b3', 'English Wikipedia, "Venezuela", "List of presidents of Venezuela", "Demographics of Venezuela", "Religion in Venezuela", '
          '"Juan Vicente Gómez", "Marcos Pérez Jiménez", "Antonio Guzmán Blanco", "El Trienio Adeco", "Puntofijo Pact", "Delcy Rodríguez", "2026 United States '
          'intervention in Venezuela", "Flag of Venezuela" (built-in browser, through the API, S348)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Venezuela',
          'Presidents of the State of Venezuela, the United States of Venezuela, the Republic and the Bolivarian Republic with acting presidents and their days in '
          'office; Delcy Rodríguez "acting president 5 January 2026 – Incumbent"; "In 2026, U.S. forces captured Maduro and Vice President Delcy Rodríguez was '
          'sworn in as acting president"; "Gómez remained the most powerful man in Venezuela until his death in 1935"; "The most powerful man in the military '
          'junta (1948–58) was Pérez Jiménez"; Guzmán Blanco "served 13 nonconsecutive years, between 1870 and 1887"; area 916,445 km²; the censuses 1873 '
          '1,732,411; 1891 2,221,572; 1920 2,479,525; 1941 3,850,771; 1950 5,034,838; 1971 10,721,522; 1990 18,105,265; 2001 23,232,553; 2011 27,722,793; '
          '2021 28,237,826; mixed race about 51%, whites 43%; Catholics 71%, Protestants 17% (2011 poll); "democratic backsliding into an authoritarian '
          'state under the Chávez and Maduro administrations"; the Democracy Index downgraded Venezuela to "an authoritarian regime in 2017".'),
    COW=('enwiki_spanish_colonies_g17b3', 'English Wikipedia, "New Kingdom of Granada", "Viceroyalty of New Granada", "Venezuela Province", "Klein-Venedig", '
         '"Captaincy General of Venezuela", "Wayuu people" (built-in browser, through the API, S348)', 'https://en.wikipedia.org/wiki/Viceroyalty_of_New_Granada',
         'The New Kingdom of Granada "governed by the president of the Real Audiencia of Santa Fe", "The audiencia was established by the crown in 1549", "within '
         'the Viceroyalty of Peru"; the Viceroyalty of New Granada "the name given on 27 May 1717", "suspended in 1723", "restored in 1739 until the independence '
         'movement suspended it again in 1810", the kingdom and viceroyalty "ceased to exist altogether around 1819"; the Venezuela Province "a province of the '
         'Spanish Empire (from 1527)", Klein-Venedig "between 1528 to 1546" under the Welser; the Captaincy General of Venezuela "created on September 8, 1777"; '
         'the Wayuu "were never subjugated by the Spanish", rebellions of 1701–1769, "Families in the Wayuu culture are divided into clans".'),
    WSC=('worldstatesmen_colombia_g17b3', 'WorldStatesmen, "Colombia" (Colombia.html: New Granada, Cundinamarca, Cartagena, Antioquia, Tunja, the United '
         'Provinces, Gran Colombia, Colombia), read 2026-12-01 (S348)', 'https://www.worldstatesmen.org/Colombia.html',
         '"27 Nov 1811 - 1816 United Provinces of New Granada"; Cundinamarca "4 Apr 1811 Independence", "Government is carried out in the name of Fernando VII", '
         '"19 Jul 1813 Monarchy abolished", "12 Dec 1814 Incorporation into United Provinces", Nariño president 19 Jul 1813 – 14 May 1814, Álvarez 14 May – 20 Dec '
         '1814; Cartagena "11 Nov 1811 Independence", "4 Oct 1812 Incorporation into United Provinces"; Antioquia and Tunja; the United Provinces: Torres 4 Oct '
         '1812 – 5/6 Oct 1814, Castillo y Rada (acting) to 28 Nov 1814, García Rovira to 28 Mar 1815, Pey to 28 Jul 1815, Rodríguez Torices to 15 Nov 1815, Torres '
         'to 14 Mar 1816, Fernández Madrid to 22 Jun 1816, Mejía (acting) to 30 Jun 1816, García Rovira 30 Jun – 10 Jul 1816, Serrano from 16 Jul 1816; Gran '
         'Colombia: Bolívar 17 Dec 1819 – 4 May 1830, Caycedo (acting) to 13 Jun 1830, Mosquera to 4 Sep 1830, Urdaneta (acting) 5 Sep 1830 – 30 Apr 1831, '
         'Caycedo (acting) 14 Apr – 21 Nov 1831; Colombia: every president and acting president from 21 Nov 1831 to "7 Aug 2026 - Abelardo Gabriel de la '
         'Espriella Otero"; viceroys and presidents of New Granada 1538–1822.'),
    WSV=('worldstatesmen_venezuela_g17b3', 'WorldStatesmen, "Venezuela" (Venezuela.html), read 2026-12-01 (S348)', 'https://www.worldstatesmen.org/Venezuela.html',
         '"8 Sep 1777 Separate Captaincy-general of Venezuela"; "14 Jul 1811 Independence"; the First Triumvirate 28 Mar 1811 – 3 Apr 1812 (Mendoza, Escalona, '
         'Padrón, "president rotating weekly"), the Second Triumvirate 3 Apr – 19 May 1812, Miranda "General-in-Chief of the Land and Sea Forces" 19 May – 25 Jul '
         '1812; "8 Aug 1813 - 8 Sep 1814 Insurrectional government", Bolívar General-in-Chief and Liberator; "7 May 1816 Renewed independence", Bolívar Supreme '
         'Chief 6 May 1816 – 15 Feb 1819, president 15 Feb – 17 Dec 1819; presidents from 13 Jan 1830 with every acting president (Urbaneja 20 Jan – 1 Mar 1847, '
         'Guzmán Blanco 17 Jun – 24 Jul 1863 and 18 Mar – 7 Jun 1865, Díez 27 Apr – 15 Sep 1886, Ayala 29 Apr – 3 Jun 1910, Itriago Chacín 13 Jun – 13 Jul 1931, '
         'Maduro "acting for incapacitated Chávez" 10 Dec 2012 – 5 Mar 2013), the juntas of 1945–1948, 1948–1952 and 1958–1959, and "4 Jan 2026 - Delcy Eloína '
         'Rodríguez Gómez (acting for absent Maduro)"; captains-general to Morales (nominal) 1823.'),
    XIN=('newgranada_venezuela_independent_g17b3', 'New Granada and Venezuela independent sources: Gapminder and UN DESA via Statista, "Population of Venezuela '
         'from 1810 to 2020"; Encyclopedia of Latin American History and Culture, "Colonial Era" (Venezuela; encyclopedia.com); Nuevo Mundo Mundos Nuevos (the '
         'pardos of the Province of Caracas); Johns Hopkins / MUSE chapter "From Colony to Liberal Republic" (Venezuela 1804–1811); El Espectador (the census of '
         '1777–1778 of New Granada); news of January–April 2026 (AP via PBS and WLRN, Al Jazeera, Reuters via Buenos Aires Times) (search extracts, 2026-12-01)',
         'https://www.statista.com/statistics/1067145/population-venezuela-historical/',
         'Venezuela 1811 0.72, 1813 0.72, 1818 0.75, 1845 1.20, 1860 1.50, 1866 1.62, 1946 4.70, 1958 7.56 million (Gapminder/UN); "Perhaps 15 to 20 percent of '
         'the total population in 1800 of approximately 900,000 could be classified as indigenous" (Encyclopedia); the pardos "reached nearly 45% of the total" '
         'of the Province of Caracas early in the 19th century (Nuevo Mundo); Humboldt "estimated the population ... at approximately 800,000, whereas an official '
         'census in 1811 placed the number at 1 million" (MUSE); New Granada 1777–1778: slaves 8%, "los libres de todos los colores" 46% (El Espectador); '
         'Rodríguez "remained Venezuela\'s acting president" after the 90-day term set by the court (AP, 6 April 2026).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
for vocab, src, tid, en, zh, parent, nen, nzh, extra, req in [
        ('ethnic_groups', VENW, 'eth.blanco', 'Blanco (Spanish American census)', '白人（西语美洲人口普查）', '', 'Census category: prevalence rows only, with the census or '
         'survey as source (S70 D9); "whites" of the Venezuelan and Colombian counts', '人口普查类别：仅用于占比行，并以普查或调查为来源（S70 D9）；委内瑞拉与哥伦比亚统计之“白人”',
         dict(level='people'), 'White Latin Americans'),
        ('ethnic_groups', COLW, 'eth.afro_colombian', 'Afro-Colombians', '非洲裔哥伦比亚人', '', 'Colombians of African descent (census categories "negro, mulato, '
         'afrodescendiente", raizal and palenquero), concentrated on the Pacific and Caribbean coasts', '非洲裔哥伦比亚人（人口普查类别“黑人、穆拉托人、非洲裔”、拉伊萨尔人与帕连克罗人），集中于太平洋与加勒比海岸',
         dict(level='people'), 'Afro-Colombians')]:
    d.add_term(vocab, source=src, id=tid, en=en, zh=zh, parent=parent, note_en=nen, note_zh=nzh, **extra)
    d.request_wikidata(vocab, tid, req)
d.add_term('titles', source=VENW, id='title.commander_in_chief_of_the_armed_forces', en='Commander-in-Chief of the Armed Forces', zh='武装部队总司令',
           note_en='The army command from which a strongman ruled behind nominal presidents (Gómez in Venezuela 1914–1922 and 1929–1931)',
           note_zh='强人据以在名义总统幕后统治之军队统帅职（委内瑞拉戈麦斯，1914—1922年与1929—1931年）', gender='n')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [UPNG, VE1, VE2, VE3, GCO, COL, VEN]
SRC = {UPNG: X2(W, NGW, WSC, XIN), VE1: X2(W, VZW, WSV, XIN), VE2: X2(W, VZW, WSV, XIN), VE3: X2(W, VZW, WSV, XIN), GCO: X2(W, GCW, WSC),
       COL: X2(W, COLW, WSC, XIN), VEN: X2(W, VENW, WSV, XIN)}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(UPNG, source=SRC[UPNG], enwiki='United Provinces of New Granada', wikidata='Q2249661')
SP(UPNG, 1, 1811, 1816, XA, XA, CT,
   'The United Provinces of New Granada from the Act of Federation of 27 November 1811, a confederation of provinces that had deposed the viceroy\'s '
   'officers (Antioquia, Cartagena, Neiva, Pamplona and Tunja, later others), each with its own constitution and government, under a Congress that from '
   'October 1812 held the federal executive and from October 1814 shared it with a triumvirate. Its member provinces are recorded as members, not polities '
   '(R4 a, X1540); Cundinamarca, which stayed outside until Bolívar forced it in (December 1814), is P02419. Nominal start: 1810 (the Supreme Junta of '
   'Santa Fe of 20 July 1810 and the provincial juntas, which ruled in Ferdinand VII\'s name, X1527; enwiki dates the state 1810–1816). Ends with Morillo\'s '
   'reconquest: Cartagena fell in December 1815, Bogotá on 6 May 1816 and Popayán on 29 June, and the last president, Fernando Serrano, gave up in '
   'September 1816 (A0824). Nominal end: 1819 (the patriot government of Casanare under Juan Nepomuceno Moreno as interim president of New Granada, '
   'December 1818 – September 1819, until Boyacá and Gran Colombia, P00960).',
   '新格拉纳达联合省，自1811年11月27日《联邦法案》起，为罢黜总督官员之诸省（安蒂奥基亚、卡塔赫纳、内瓦、潘普洛纳与通哈，后有他省加入）之邦联，各省自有宪法与政府，'
   '联邦国会自1812年10月起掌联邦行政权，1814年10月起与三头执政分掌。其成员省记为成员而非政体（R4 a，X1540）；昆迪纳马卡留在联合之外，至玻利瓦尔迫其加入（1814年12月），为P02419。'
   '名义起始：1810年（1810年7月20日圣菲最高洪他与各省洪他，以斐迪南七世名义施政，X1527；英文维基将此国定为1810—1816年）。止于莫里略之再征服：卡塔赫纳1815年12月陷落，'
   '波哥大1816年5月6日、波帕扬6月29日失守，末任总统费尔南多·塞拉诺于1816年9月放弃（A0824）。名义终止：1819年（胡安·内波穆塞诺·莫雷诺以新格拉纳达临时总统身份主持之卡萨纳雷爱国政府，'
   '1818年12月—1819年9月，至博亚卡之战与大哥伦比亚，P00960）。')
d.set_polity(VE1, source=SRC[VE1], enwiki='First Republic of Venezuela', wikidata='Q8935')
SP(VE1, 1, 1811, 1812, XA, XA, CT,
   'The First Republic of Venezuela (the American Confederation of Venezuela) from the declaration of independence by the Congress of the provinces (5 '
   'July 1811; S51) and the federal constitution of 21 December 1811, governed by an executive triumvirate with a weekly rotating chair (D2 a) and from 19 '
   'May 1812 by Miranda as General-in-Chief with dictatorial powers. Nominal start: 1810 (the Supreme Junta of Caracas of 19 April 1810, which ruled in '
   'Ferdinand VII\'s name, X1527). Ends with Miranda\'s capitulation to Monteverde at San Mateo (25 July 1812) after the earthquake of 26 March 1812 '
   '(A0826); no later end is recorded (the Second Republic of 1813 is a re-foundation, P01433; §3.3 c4, S58 D5).',
   '委内瑞拉第一共和国（委内瑞拉美洲邦联），自诸省国会宣布独立（1811年7月5日；S51）与1811年12月21日联邦宪法起，由每周轮值主席之三人行政委员会治理（D2 a），'
   '1812年5月19日起由米兰达以具独裁权之总司令身份治理。名义起始：1810年（1810年4月19日以斐迪南七世名义施政之加拉加斯最高洪他，X1527）。止于1812年3月26日地震后，'
   '米兰达于圣马特奥向蒙特韦德投降（1812年7月25日）（A0826）；不另记其后之终止（1813年之第二共和国为重建，P01433；§3.3 c4，S58 D5）。')
d.set_polity(VE2, source=SRC[VE2], enwiki='Second Republic of Venezuela', wikidata='Q8950')
SP(VE2, 1, 1813, 1814, XA, XA, CT,
   'The Second Republic of Venezuela, re-founded by Bolívar\'s Admirable Campaign from New Granada: he entered Caracas on 6–7 August 1813 and ruled as '
   'General-in-Chief and, from 14 October 1813, as Liberator with dictatorial powers, without restoring the constitution of 1811, while Mariño held the '
   'east. The stored start is the entry into Caracas (no earlier start is claimed: the First Republic is P00938). Ends with Boves\'s royalist llaneros: '
   'La Puerta (15 June 1814), Caracas evacuated (July 1814), Bolívar\'s departure (8 September 1814) and the last republican forces destroyed at Urica '
   '(5 December 1814) and Maturín (11 December); no later end is recorded.',
   '委内瑞拉第二共和国，由玻利瓦尔自新格拉纳达发动之“可敬的战役”重建：1813年8月6—7日进入加拉加斯，以总司令及自1813年10月14日起以具独裁权之“解放者”身份统治，未恢复1811年宪法，'
   '马里尼奥据东部。所存起始即进入加拉加斯（未有更早之起始：第一共和国为P00938）。止于博韦斯之保王党平原骑兵：拉普埃尔塔（1814年6月15日），撤离加拉加斯（1814年7月），'
   '玻利瓦尔离去（1814年9月8日），残余共和军于乌里卡（1814年12月5日）与马图林（12月11日）覆灭；不另记其后之终止。')
d.set_polity(VE3, source=SRC[VE3], enwiki='Third Republic of Venezuela', wikidata='Q8951')
SP(VE3, 1, 1817, 1819, XA, XA, CT,
   'The Third Republic of Venezuela from the Guayana campaign: Angostura taken (17 July 1817) and made the seat of a republican government with Bolívar as '
   'Supreme Chief, a Council of State (October 1817) and, from 15 February 1819, the Congress of Angostura, which elected him president and adopted a '
   'constitution (D4 a). Nominal start: 1816 (Bolívar proclaimed Supreme Chief on Margarita, 6–7 May 1816, before the republic held a seat of government; '
   'WorldStatesmen "7 May 1816 Renewed independence"). Ends when the Congress united Venezuela and New Granada as the Republic of Colombia by the '
   'Fundamental Law of 17 December 1819 (P00960); no later end is recorded.',
   '委内瑞拉第三共和国，自圭亚那战役起：攻占安戈斯图拉（1817年7月17日）并以之为共和政府驻地，玻利瓦尔任最高首领，设国务会议（1817年10月），1819年2月15日起有安戈斯图拉国会，'
   '选其为总统并通过宪法（D4 a）。名义起始：1816年（玻利瓦尔于玛格丽塔岛被宣布为最高首领，1816年5月6—7日，时共和国尚无政府驻地；WorldStatesmen“1816年5月7日重新独立”）。'
   '止于国会依1819年12月17日《根本法》将委内瑞拉与新格拉纳达合组为哥伦比亚共和国（P00960）；不另记其后之终止。')
d.set_polity(GCO, source=SRC[GCO], enwiki='Gran Colombia', wikidata='Q199821', present_day_codes='COL;VEN;ECU')
SP(GCO, 1, 1819, 1831, XA, XA, CT,
   'The Republic of Colombia (Gran Colombia) from the Fundamental Law of the Congress of Angostura (17 December 1819) uniting Venezuela and New Granada '
   'after Boyacá (7 August 1819); Panama joined in November 1821 and Quito and Guayaquil in 1822; a unitary state under the constitution of Cúcuta (30 '
   'August 1821). The stored start is the Fundamental Law (no earlier start is claimed: the Third Republic and the United Provinces are P01434 and P00937). '
   'Phases follow the government (A.3): the constitutional presidency with vice-presidents governing in Bolívar\'s absence; Bolívar\'s dictatorship '
   'under the Organic Decree (27 August 1828; D5 a); the constitution of 1830 and Urdaneta\'s rule. Ends with the dissolution: Venezuela (1830) and '
   'Ecuador (May 1830) seceded, Urdaneta gave up (30 April – 2 May 1831) and the central departments formed the State of New Granada (21 November 1831, '
   'P01045); no later end is recorded.',
   '哥伦比亚共和国（大哥伦比亚），自博亚卡之战（1819年8月7日）后安戈斯图拉国会《根本法》（1819年12月17日）合并委内瑞拉与新格拉纳达起；巴拿马1821年11月、基多与瓜亚基尔1822年加入；'
   '依库库塔宪法（1821年8月30日）为单一制国家。所存起始即《根本法》（未有更早之起始：第三共和国与联合省分别为P01434与P00937）。阶段依政府划分（A.3）：玻利瓦尔外出期间由副总统治理之宪制总统制；'
   '依《组织法令》（1828年8月27日；D5 a）之玻利瓦尔独裁；1830年宪法与乌达内塔之统治。止于解体：委内瑞拉（1830年）与厄瓜多尔（1830年5月）分离，乌达内塔放弃（1831年4月30日—5月2日），'
   '中部各省组成新格拉纳达国（1831年11月21日，P01045）；不另记其后之终止。')
d.set_polity(COL, source=SRC[COL], enwiki='Colombia', wikidata='Q739')
SP(COL, 1, 1831, '', XA, '', CT,
   'The republic formed by the central departments of Gran Colombia (the State of New Granada, 21 November 1831; the constitution of 1 March 1832): the '
   'Republic of New Granada, the Granadine Confederation (1858), the United States of New Granada and of Colombia (1861–1886) and the Republic of Colombia '
   '(constitution of 1886, replaced in 1991), one polity through its civil wars and the swings between federalism and centralism (v1.9; S58 D8); its '
   'federal states of 1858–1886 are I1 units (X1525); Panama seceded in 1903 (P01052). The stored start is the State of New Granada (no earlier start is '
   'claimed: Gran Colombia is P00960). Phases follow the government type (A.3): the presidential republic, divided at the liberal reforms (1849); '
   'Mosquera\'s provisional government (1861–1863); the Rionegro federation; the Regeneración; Reyes\'s Quinquenio (D6 a); the Conservative and Liberal '
   'republics; the Conservative governments of La Violencia (D7 a); the military regime and junta (1953–1958; D8 a); the National Front; and the '
   'governments after it, divided at the constitution of 1991 and by the governing presidents. Abelardo de la Espriella president since 7 August 2026. '
   'The state continues, so no end is recorded.',
   '大哥伦比亚中部各省组成之共和国（新格拉纳达国，1831年11月21日；1832年3月1日宪法）：新格拉纳达共和国、格拉纳达邦联（1858年）、新格拉纳达合众国与哥伦比亚合众国（1861—1886年）'
   '及哥伦比亚共和国（1886年宪法，1991年为新宪法取代），历经内战与联邦制、集权制之更替为一个政体（v1.9；S58 D8）；1858—1886年之联邦诸州为I1单位（X1525）；1903年巴拿马分离（P01052）。'
   '所存起始即新格拉纳达国（未有更早之起始：大哥伦比亚为P00960）。阶段依政体划分（A.3）：总统制共和国，以自由派改革（1849年）为界分为二；莫斯克拉之临时政府（1861—1863年）；'
   '里奥内格罗联邦；“复兴”；雷耶斯之“五年期”（D6 a）；保守派与自由派共和国；“暴力时期”之保守派政府（D7 a）；军政权与军政府（1953—1958年；D8 a）；国民阵线；及其后之历届政府，'
   '以1991年宪法为界并依执政总统划分。2026年8月7日起总统阿韦拉多·德拉埃斯普列利亚。国家延续，故未记终止。')
d.set_polity(VEN, source=SRC[VEN], enwiki='Venezuela', wikidata='Q717')
SP(VEN, 1, 1830, '', XA, '', CT,
   'Venezuela from its secession from Gran Colombia: Páez as Chief of State (13 January 1830), the congress of Valencia and the constitution of 22 September '
   '1830 (State of Venezuela), one republic since (v1.9; S58 D9): the United States of Venezuela (1864–1953), the Republic of Venezuela and the Bolivarian '
   'Republic (1999); its states are I1 units (X1525). The "Fourth" and "Fifth" Republics are political labels, not re-foundations (S56). The stored start '
   'is the secession (no earlier start is claimed: the Third Republic and Gran Colombia are P01434 and P00960). Phases follow the government type (A.3): '
   'the Conservative oligarchy and the Monagas; the March Revolution and the Federal War; Falcón\'s federation; Guzmán Blanco; the liberal presidents to '
   'Crespo; the Andean dictatorships of Castro and Gómez (D10 a); López Contreras and Medina; the Trienio (D9 a); the military regime; the junta of 1958; '
   'the Punto Fijo democracy, divided at the Caracazo (1989); Chávez; Maduro (D11 a); and since 3 January 2026, when US forces captured Maduro, the '
   'government of the acting president Delcy Rodríguez, installed by the Supreme Court and the National Assembly and recognised by the United States in '
   'March 2026, under strong US influence but no treaty control or occupation authority (I2 T2 re-checked, D12 a; S62, to be re-checked yearly). The '
   'state continues, so no end is recorded.',
   '委内瑞拉，自脱离大哥伦比亚起：派斯任国家首领（1830年1月13日），巴伦西亚议会与1830年9月22日宪法（委内瑞拉国），此后为同一共和国（v1.9；S58 D9）：委内瑞拉合众国（1864—1953年）、'
   '委内瑞拉共和国与玻利瓦尔共和国（1999年）；其各州为I1单位（X1525）。“第四”与“第五”共和国为政治标签，非重建（S56）。所存起始即分离（未有更早之起始：第三共和国与大哥伦比亚分别为P01434与P00960）。'
   '阶段依政体划分（A.3）：保守派寡头与莫纳加斯兄弟；三月革命与联邦战争；法尔孔之联邦；古斯曼·布兰科；至克雷斯波之自由派总统；卡斯特罗与戈麦斯之安第斯独裁（D10 a）；'
   '洛佩斯·孔特雷拉斯与梅迪纳；“三年期”（D9 a）；军政权；1958年军政府；蓬托菲霍民主，以“加拉加斯暴动”（1989年）为界；查韦斯；马杜罗（D11 a）；以及自2026年1月3日美军俘获马杜罗起，'
   '由最高法院与国民议会授权、2026年3月获美国承认之代总统德尔西·罗德里格斯政府，受美国强大影响，但无条约控制或占领当局（复核I2 T2，D12 a；S62，每年复核）。国家延续，故未记终止。')

PH = {}
PH[UPNG] = d.rephase(UPNG, [
    P(1811, 1816, 'The Foolish Fatherland', '“愚蠢的祖国”',
      'From the Act of Federation (1811): the Congress at Ibagué, Villa de Leyva and Tunja, the wars with Cundinamarca (Ventaquemada, San Victorino), Bolívar\'s '
      'Cartagena Manifesto and Admirable Campaign (1813), the triumvirate (1814), the taking of Bogotá (December 1814) and the Congress in Santa Fe, until '
      'Morillo\'s reconquest (1815–1816).',
      '自《联邦法案》（1811年）起：伊瓦格、莱瓦镇与通哈之国会，与昆迪纳马卡之战（文塔克马达、圣维克托里诺），玻利瓦尔之《卡塔赫纳宣言》与“可敬的战役”（1813年），三头执政（1814年），'
      '攻占波哥大（1814年12月）与国会迁至圣菲，至莫里略之再征服（1815—1816年）止。',
      short=('the whole polity, five years', '政体之全部，五年'))],
    source=SRC[UPNG], reason='S348: one phase')
PH[VE1] = d.rephase(VE1, [
    P(1811, 1812, 'The First Republic', '第一共和国',
      'From the declaration of independence (1811): the federal constitution, the Valencia rising, the earthquake of March 1812, Monteverde\'s advance and '
      'Miranda\'s dictatorship, until the capitulation of San Mateo (July 1812).',
      '自独立宣言（1811年）起：联邦宪法，巴伦西亚叛乱，1812年3月地震，蒙特韦德之进军与米兰达之独裁，至圣马特奥投降（1812年7月）止。',
      short=('the whole polity, one year', '政体之全部，一年'))],
    source=SRC[VE1], reason='S348: one phase')
PH[VE2] = d.rephase(VE2, [
    P(1813, 1814, 'The Admirable Campaign and the War to the Death', '“可敬的战役”与“殊死战”',
      'From the entry into Caracas (August 1813): the decree of War to the Death, Bolívar acclaimed Liberator, the battles against Boves, until La Puerta, the '
      'emigration to the east and Urica (1814).',
      '自进入加拉加斯（1813年8月）起：“殊死战”法令，玻利瓦尔被拥为“解放者”，对博韦斯诸战，至拉普埃尔塔、东迁与乌里卡（1814年）止。',
      short=('the whole polity, one year', '政体之全部，一年'))],
    source=SRC[VE2], reason='S348: one phase')
PH[VE3] = d.rephase(VE3, [
    P(1817, 1819, 'The Angostura government', '安戈斯图拉政府',
      'From the taking of Angostura (1817): Piar\'s execution, the Council of State, the campaigns in the llanos with Páez, the Congress of Angostura and its '
      'constitution (1819), Bolívar\'s crossing of the Andes and Boyacá, until the Fundamental Law (December 1819).',
      '自攻占安戈斯图拉（1817年）起：处决皮亚尔，国务会议，与派斯在平原之诸战役，安戈斯图拉国会及其宪法（1819年），玻利瓦尔翻越安第斯山与博亚卡之战，至《根本法》（1819年12月）止。',
      short=('the whole polity, two years', '政体之全部，两年'))],
    source=SRC[VE3], reason='S348: one phase')
PH[GCO] = d.rephase(GCO, [
    P(1819, 1828, 'The Republic of Colombia under Bolívar and Santander', '玻利瓦尔与桑坦德治下之哥伦比亚共和国',
      'From the Fundamental Law (1819): Carabobo (1821), the constitution of Cúcuta, Panama, Quito and Guayaquil joined (1821–1822), the campaigns in Peru '
      'with Santander governing as vice-president, the Cosiata in Venezuela (1826), until the failed Convention of Ocaña (April–June 1828).',
      '自《根本法》（1819年）起：卡拉沃沃之战（1821年），库库塔宪法，巴拿马、基多与瓜亚基尔加入（1821—1822年），秘鲁诸战役期间由副总统桑坦德治国，委内瑞拉之“科西亚塔”（1826年），'
      '至奥卡尼亚制宪会议失败（1828年4—6月）止。',
      short=('the constitutional republic to the Convention of Ocaña', '至奥卡尼亚制宪会议之宪制共和国')),
    P(1828, 1830, 'Bolívar\'s dictatorship', '玻利瓦尔之独裁',
      'From the Organic Decree (27 August 1828; D5 a): the September conspiracy against Bolívar, the war with Peru (1828–1829), Córdova\'s revolt, until the '
      'Admirable Congress (January 1830).',
      '自《组织法令》（1828年8月27日；D5 a）起：九月谋刺玻利瓦尔，对秘鲁战争（1828—1829年），科尔多瓦叛乱，至“可敬的国会”（1830年1月）止。',
      short=('Bolívar\'s rule by decree', '玻利瓦尔以法令统治')),
    P(1830, 1831, 'The dissolution', '解体',
      'From the Admirable Congress (1830): Venezuela\'s and Ecuador\'s secession, the constitution of 1830 and Mosquera\'s presidency, Urdaneta\'s coup '
      '(September 1830) and Bolívar\'s death, until Urdaneta\'s fall and the State of New Granada (1831).',
      '自“可敬的国会”（1830年）起：委内瑞拉与厄瓜多尔分离，1830年宪法与莫斯克拉之总统任期，乌达内塔政变（1830年9月）与玻利瓦尔逝世，至乌达内塔倒台与新格拉纳达国成立（1831年）止。',
      short=('the last year of the union', '联合之最后一年'))],
    source=SRC[GCO], reason='S348: three phases by government')
PH[COL] = d.rephase(COL, [
    P(1831, 1849, 'The Republic of New Granada', '新格拉纳达共和国',
      'From the State of New Granada (1831): the constitution of 1832, Santander\'s presidency, the War of the Supremes (1839–1842), the constitution of 1843 '
      'and Mosquera\'s reforms, the first Liberal and Conservative parties (1848), until José Hilario López\'s election by Congress (7 March 1849).',
      '自新格拉纳达国（1831年）起：1832年宪法，桑坦德之总统任期，“最高者战争”（1839—1842年），1843年宪法与莫斯克拉之改革，最早之自由党与保守党（1848年），至何塞·伊拉里奥·洛佩斯由国会选出（1849年3月7日）止。'),
    P(1849, 1861, 'The liberal reforms and the Granadine Confederation', '自由派改革与格拉纳达邦联',
      'From López\'s presidency (1849): the abolition of slavery (1851), the constitution of 1853, Melo\'s coup and the civil war of 1854, the provinces '
      'made federal states (1855–1857), the Granadine Confederation (1858) and Mosquera\'s revolt from Cauca (1860), until Mosquera took Bogotá (18 July 1861).',
      '自洛佩斯之总统任期（1849年）起：废除奴隶制（1851年），1853年宪法，梅洛政变与1854年内战，各省改为联邦州（1855—1857年），格拉纳达邦联（1858年）与莫斯克拉自考卡起兵（1860年），'
      '至莫斯克拉攻占波哥大（1861年7月18日）止。'),
    P(1861, 1863, 'Mosquera\'s provisional government', '莫斯克拉之临时政府',
      'From the taking of Bogotá (1861): Mosquera as provisional president of the United States of New Granada, the expropriation of Church property, the war '
      'against the Confederation\'s last forces (to 1862), until the convention of Rionegro chose an executive (February–May 1863).',
      '自攻占波哥大（1861年）起：莫斯克拉任新格拉纳达合众国临时总统，没收教会财产，与邦联残余力量之战（至1862年），至里奥内格罗制宪会议选定行政首脑（1863年2—5月）止。',
      short=('the provisional government between the civil war and the constitution', '内战与宪法之间之临时政府')),
    P(1863, 1886, 'The United States of Colombia', '哥伦比亚合众国',
      'From the constitution of Rionegro (8 May 1863): nine sovereign states, two-year presidencies of the Radical Liberals, the civil wars of 1876–1877 and '
      '1884–1885, Núñez\'s Independent Liberals, until the constitution of 1886 (5 August 1886).',
      '自里奥内格罗宪法（1863年5月8日）起：九个主权州，激进自由派之两年任期总统，1876—1877年与1884—1885年内战，努涅斯之独立自由派，至1886年宪法（1886年8月5日）止。'),
    P(1886, 1904, 'The Regeneración', '“复兴”',
      'From the constitution of 1886: the centralist Republic of Colombia, the Concordat (1887), Núñez, Caro and the National Party, the Thousand Days\' War '
      '(1899–1902) and the secession of Panama (3 November 1903), until Reyes\'s inauguration (7 August 1904).',
      '自1886年宪法起：集权之哥伦比亚共和国，政教协定（1887年），努涅斯、卡罗与国民党，千日战争（1899—1902年）与巴拿马分离（1903年11月3日），至雷耶斯就职（1904年8月7日）止。'),
    P(1904, 1909, 'Reyes\'s Quinquenio', '雷耶斯之“五年期”',
      'From Reyes\'s inauguration (1904): Congress closed and replaced by a National Assembly (1905), the term extended, public works and the first '
      'industries, until Reyes left the country and resigned (June–July 1909).',
      '自雷耶斯就职（1904年）起：关闭国会，以国民大会代之（1905年），延长任期，公共工程与最早之工业，至雷耶斯出国并辞职（1909年6—7月）止。',
      short=('Reyes\'s rule by decree (D6 a)', '雷耶斯以法令统治（D6 a）')),
    P(1909, 1930, 'The Conservative Hegemony', '保守派霸权时期',
      'From González Valencia\'s presidency (1909): the reform of 1910 and the Republican Union, the Thomson–Urrutia Treaty and the indemnity for Panama '
      '(1921–1922), coffee exports and the Kemmerer mission, the banana massacre (1928), until the Liberal Olaya Herrera took office (7 August 1930).',
      '自冈萨雷斯·巴伦西亚之总统任期（1909年）起：1910年改革与共和联盟，汤姆森—乌鲁蒂亚条约与巴拿马赔款（1921—1922年），咖啡出口与凯默勒使团，香蕉园大屠杀（1928年），'
      '至自由派奥拉亚·埃雷拉就职（1930年8月7日）止。'),
    P(1930, 1946, 'The Liberal Republic', '自由派共和国',
      'From Olaya Herrera\'s inauguration (1930): the war with Peru over Leticia (1932–1933), López Pumarejo\'s "Revolution on the March" and the reform of '
      '1936, Santos, López\'s second term and the Pasto coup attempt (1944), until the Conservative Ospina Pérez took office (7 August 1946).',
      '自奥拉亚·埃雷拉就职（1930年）起：与秘鲁之莱蒂西亚战争（1932—1933年），洛佩斯·普马雷霍之“行进中的革命”与1936年改革，桑托斯，洛佩斯之第二任期与帕斯托政变未遂（1944年），'
      '至保守派奥斯皮纳·佩雷斯就职（1946年8月7日）止。'),
    P(1946, 1953, 'The Conservative governments of La Violencia', '“暴力时期”之保守派政府',
      'From Ospina Pérez\'s inauguration (1946): Gaitán\'s murder and the Bogotazo (9 April 1948), La Violencia, Congress closed under the state of siege '
      '(November 1949), Laureano Gómez\'s election unopposed and Urdaneta Arbeláez acting (1951), until Rojas Pinilla\'s coup (13 June 1953).',
      '自奥斯皮纳·佩雷斯就职（1946年）起：盖坦遇刺与“波哥大事件”（1948年4月9日），“暴力时期”，戒严下关闭国会（1949年11月），劳雷亚诺·戈麦斯无对手当选与乌达内塔·阿韦拉埃斯代理（1951年），'
      '至罗哈斯·皮尼利亚政变（1953年6月13日）止。',
      short=('the Conservative governments between the elections of 1946 and the coup (D7 a)', '1946年选举至政变之保守派政府（D7 a）')),
    P(1953, 1958, 'The military regime', '军政权',
      'From Rojas Pinilla\'s coup (1953): the amnesty for the guerrillas, the National Constituent Assembly, women\'s suffrage (1954), censorship and the '
      'students\' massacre, the general strike and Rojas\'s fall (10 May 1957), the military junta (D8 a) and the plebiscite of December 1957, until Lleras '
      'Camargo took office (7 August 1958).',
      '自罗哈斯·皮尼利亚政变（1953年）起：赦免游击队，国民制宪大会，妇女选举权（1954年），新闻审查与屠杀学生，总罢工与罗哈斯倒台（1957年5月10日），军政府（D8 a）与1957年12月公投，'
      '至耶拉斯·卡马戈就职（1958年8月7日）止。',
      short=('Rojas Pinilla and the junta', '罗哈斯·皮尼利亚与军政府')),
    P(1958, 1974, 'The National Front', '国民阵线',
      'From Lleras Camargo\'s inauguration (1958): the Liberal and Conservative parties alternating in the presidency and sharing offices, the Alliance for '
      'Progress and agrarian reform, the FARC and ELN guerrillas (1964), the disputed election of 1970 and the M-19, until López Michelsen took office (7 '
      'August 1974).',
      '自耶拉斯·卡马戈就职（1958年）起：自由党与保守党轮流执掌总统职位并分享官职，争取进步联盟与土地改革，哥伦比亚革命武装力量与民族解放军游击队（1964年），1970年争议选举与4月19日运动，'
      '至洛佩斯·米切尔森就职（1974年8月7日）止。'),
    P(1974, 1991, 'After the National Front', '国民阵线之后',
      'From López Michelsen\'s inauguration (1974): the bonanza of coffee and the drug cartels, Turbay\'s security statute, Betancur\'s peace talks and the '
      'Palace of Justice siege (1985), the war on the Medellín cartel and the murders of presidential candidates (1989–1990), until the constitution of 4 '
      'July 1991.',
      '自洛佩斯·米切尔森就职（1974年）起：咖啡繁荣与贩毒集团，图尔巴伊之安全法令，贝坦库尔之和谈与司法宫围攻（1985年），对麦德林集团之战与总统候选人遇刺（1989—1990年），至1991年7月4日宪法止。'),
    P(1991, 2002, 'The constitution of 1991', '1991年宪法',
      'From the constitution of 1991: the Constitutional Court and the tutela, Escobar\'s death (1993), Samper\'s campaign-finance scandal, the paramilitary '
      'AUC, Pastrana\'s demilitarised zone at El Caguán and Plan Colombia, until Uribe\'s inauguration (7 August 2002).',
      '自1991年宪法起：宪法法院与权利保护令，埃斯科瓦尔之死（1993年），桑佩尔竞选献金丑闻，准军事组织哥伦比亚联合自卫军，帕斯特拉纳之卡古安非军事区与哥伦比亚计划，至乌里韦就职（2002年8月7日）止。'),
    P(2002, 2022, 'Democratic security and the peace agreement', '民主安全与和平协议',
      'From Uribe\'s inauguration (2002): democratic security and the AUC demobilisation, Uribe\'s re-election (2006), Santos\'s talks in Havana and the peace '
      'agreement with the FARC (2016) after its rejection in the referendum, Duque and the protests of 2019–2021, until Petro took office (7 August 2022).',
      '自乌里韦就职（2002年）起：民主安全政策与联合自卫军复员，乌里韦连任（2006年），桑托斯之哈瓦那谈判及公投否决后与哥伦比亚革命武装力量达成之和平协议（2016年），杜克与2019—2021年抗议，'
      '至佩特罗就职（2022年8月7日）止。'),
    P(2022, '', 'Petro and de la Espriella', '佩特罗与德拉埃斯普列利亚',
      'From Petro\'s inauguration (2022): the first left-wing government, "total peace" talks with armed groups, reforms blocked in Congress, and the election '
      'of Abelardo de la Espriella in the run-off of 21 June 2026, inaugurated on 7 August 2026; in office in November 2026.',
      '自佩特罗就职（2022年）起：首个左翼政府，与武装团体之“全面和平”谈判，改革受阻于国会，2026年6月21日决选中阿韦拉多·德拉埃斯普列利亚当选，2026年8月7日就职；2026年11月仍在任。',
      short=('the governments from 2022', '2022年起之政府'))],
    source=SRC[COL], reason='S348: fifteen phases by government type and governing presidents')
PH[VEN] = d.rephase(VEN, [
    P(1830, 1858, 'The oligarchies and the Monagas', '寡头统治与莫纳加斯兄弟',
      'From the secession (1830): Páez\'s Conservative oligarchy, the Revolution of the Reforms (1835), Soublette, the Liberal Party (1840), José Tadeo Monagas\'s '
      'assault on Congress (24 January 1848) and the Monagas brothers\' rule, the abolition of slavery (1854), until the March Revolution (1858).',
      '自分离（1830年）起：派斯之保守派寡头，改革革命（1835年），苏夫莱特，自由党（1840年），何塞·塔德奥·莫纳加斯冲击国会（1848年1月24日）与莫纳加斯兄弟之统治，废除奴隶制（1854年），至三月革命（1858年）止。'),
    P(1858, 1863, 'The March Revolution and the Federal War', '三月革命与联邦战争',
      'From the March Revolution (1858): Julián Castro\'s provisional government, the constitution of 1858, the Federal War (1859–1863), Páez\'s dictatorship '
      '(1861–1863), until the Treaty of Coche (24 April 1863).',
      '自三月革命（1858年）起：胡利安·卡斯特罗之临时政府，1858年宪法，联邦战争（1859—1863年），派斯之独裁（1861—1863年），至科切条约（1863年4月24日）止。',
      short=('provisional and wartime governments', '临时与战时政府')),
    P(1863, 1870, 'Falcón\'s federation', '法尔孔之联邦',
      'From the Treaty of Coche (1863): Falcón\'s presidency and the federal constitution of 1864 (the United States of Venezuela), Guzmán Blanco acting, the '
      'Blue Revolution (1867–1868) and the Monagas restoration, until Guzmán Blanco\'s April Revolution (27 April 1870).',
      '自科切条约（1863年）起：法尔孔之总统任期与1864年联邦宪法（委内瑞拉合众国），古斯曼·布兰科代理，蓝色革命（1867—1868年）与莫纳加斯派复辟，至古斯曼·布兰科之四月革命（1870年4月27日）止。',
      short=('the federal republic before Guzmán Blanco', '古斯曼·布兰科以前之联邦共和国')),
    P(1870, 1888, 'Guzmán Blanco', '古斯曼·布兰科',
      'From the April Revolution (1870): the Septenio, Quinquenio and Bienio, with Linares Alcántara, Crespo and others between his terms, free primary '
      'education (1870), the public works of Caracas and the conflict with the Church, until Rojas Paúl took office (5 July 1888).',
      '自四月革命（1870年）起：“七年期”“五年期”与“两年期”，其任期之间由利纳雷斯·阿尔坎塔拉、克雷斯波等人执政，免费初等教育（1870年），加拉加斯之公共工程与政教冲突，至罗哈斯·保罗就职（1888年7月5日）止。'),
    P(1888, 1899, 'The liberal presidents to Crespo', '至克雷斯波之自由派总统',
      'From Rojas Paúl\'s inauguration (1888): the break with Guzmán Blanco, Andueza\'s attempt to extend his term and Crespo\'s Legalist Revolution (1892), '
      'the Guayana boundary crisis with Britain (1895), Andrade\'s election, until Cipriano Castro\'s Restorative Liberal Revolution took Caracas (October 1899).',
      '自罗哈斯·保罗就职（1888年）起：与古斯曼·布兰科决裂，安杜埃萨谋求延任与克雷斯波之“合法主义革命”（1892年），与英国之圭亚那边界危机（1895年），安德拉德当选，'
      '至西普里亚诺·卡斯特罗之“复兴自由革命”攻占加拉加斯（1899年10月）止。',
      short=('the liberal presidents between Guzmán Blanco and Castro', '古斯曼·布兰科与卡斯特罗之间之自由派总统')),
    P(1899, 1935, 'The Andean dictatorships of Castro and Gómez', '卡斯特罗与戈麦斯之安第斯独裁',
      'From the Restorative Liberal Revolution (1899): Castro\'s rule, the Liberating Revolution and the blockade of 1902–1903, Gómez\'s coup (19 December '
      '1908) and his rule as president or behind provisional presidents (D10 a), the oil boom from the 1920s, the Generation of 1928, until Gómez\'s death (17 '
      'December 1935).',
      '自“复兴自由革命”（1899年）起：卡斯特罗之统治，解放革命与1902—1903年封锁，戈麦斯政变（1908年12月19日）及其以总统身份或于临时总统幕后之统治（D10 a），20世纪20年代起之石油繁荣，'
      '“1928年一代”，至戈麦斯去世（1935年12月17日）止。'),
    P(1935, 1945, 'López Contreras and Medina', '洛佩斯·孔特雷拉斯与梅迪纳',
      'From Gómez\'s death (1935): López Contreras\'s gradual opening and the February Programme, the constitution of 1936, Medina Angarita\'s presidency, the '
      'parties legalised and the oil law of 1943, until the coup of 18 October 1945.',
      '自戈麦斯去世（1935年）起：洛佩斯·孔特雷拉斯之渐进开放与“二月纲领”，1936年宪法，梅迪纳·安加里塔之总统任期，政党合法化与1943年石油法，至1945年10月18日政变止。'),
    P(1945, 1948, 'The Trienio', '“三年期”',
      'From the coup of 1945: the Revolutionary Government Junta of Democratic Action and young officers under Betancourt, universal suffrage and the '
      'constitution of 1947, Gallegos\'s election and presidency (February–November 1948; D9 a), until the coup of 24 November 1948.',
      '自1945年政变起：由民主行动党与青年军官组成、贝坦科尔特主持之革命政府委员会，普选权与1947年宪法，加列戈斯当选与执政（1948年2—11月；D9 a），至1948年11月24日政变止。',
      short=('the Trienio Adeco', '民主行动党“三年期”')),
    P(1948, 1958, 'The military regime', '军政权',
      'From the coup of 1948: the Military Junta under Delgado Chalbaud, his murder (1950) and Suárez Flamerich, the election of 1952 set aside and Pérez '
      'Jiménez\'s presidency, the New National Ideal and the public works, until his overthrow (23 January 1958).',
      '自1948年政变起：德尔加多·查尔包德主持之军政府，其遇害（1950年）与苏亚雷斯·弗拉梅里奇，1952年选举结果被弃置与佩雷斯·希门内斯之总统任期，“新国家理想”与公共工程，至其被推翻（1958年1月23日）止。'),
    P(1958, 1959, 'The junta of 1958', '1958年政府委员会',
      'From the overthrow of Pérez Jiménez (23 January 1958): the Government Junta under Larrazábal and then Sanabria, the Puntofijo Pact (31 October 1958) and '
      'the elections of December 1958, until Betancourt took office (13 February 1959).',
      '自推翻佩雷斯·希门内斯（1958年1月23日）起：先后由拉腊萨瓦尔与萨纳夫里亚主持之政府委员会，蓬托菲霍协定（1958年10月31日）与1958年12月选举，至贝坦科尔特就职（1959年2月13日）止。',
      short=('the transition between the dictatorship and the elected government', '独裁与民选政府之间之过渡')),
    P(1959, 1989, 'The Punto Fijo democracy', '蓬托菲霍民主',
      'From Betancourt\'s inauguration (1959): Democratic Action and COPEI alternating, the constitution of 1961, the defeat of the guerrillas, the oil boom '
      'and the nationalisation of oil (1976), the debt crisis and Black Friday (1983), until the Caracazo (27 February 1989).',
      '自贝坦科尔特就职（1959年）起：民主行动党与基督教社会党轮流执政，1961年宪法，击败游击队，石油繁荣与石油国有化（1976年），债务危机与“黑色星期五”（1983年），至“加拉加斯暴动”（1989年2月27日）止。'),
    P(1989, 1999, 'The crisis of the Punto Fijo system', '蓬托菲霍体制之危机',
      'From the Caracazo (1989): the austerity programme, the coup attempts of February and November 1992, Pérez\'s impeachment (1993), Caldera\'s second '
      'presidency and the banking crisis, until Chávez took office (2 February 1999).',
      '自“加拉加斯暴动”（1989年）起：紧缩计划，1992年2月与11月政变未遂，佩雷斯遭弹劾（1993年），卡尔德拉第二任期与银行危机，至查韦斯就职（1999年2月2日）止。',
      short=('the last decade of the two-party system', '两党体制之最后十年')),
    P(1999, 2013, 'Chávez and the Bolivarian Revolution', '查韦斯与玻利瓦尔革命',
      'From Chávez\'s inauguration (1999): the constitution of 1999, the coup of April 2002 and the oil strike, the recall referendum (2004), the social '
      'missions and nationalisations, the United Socialist Party (2007) and indefinite re-election (2009), until Chávez\'s death (5 March 2013) (D11 a).',
      '自查韦斯就职（1999年）起：1999年宪法，2002年4月政变与石油罢工，罢免公投（2004年），社会“使命”计划与国有化，统一社会主义党（2007年）与无限期连任（2009年），至查韦斯去世（2013年3月5日）止（D11 a）。'),
    P(2013, 2026, 'Maduro', '马杜罗',
      'From Chávez\'s death (2013): Maduro\'s narrow election, the economic collapse and hyperinflation, the opposition Assembly overridden and the '
      'Constituent Assembly (2017), the emigration of millions, the disputed elections of 2018 and 2024, until US forces captured Maduro (3 January 2026) '
      '(D11 a).',
      '自查韦斯去世（2013年）起：马杜罗以微弱多数当选，经济崩溃与恶性通胀，反对派议会被架空与制宪大会（2017年），数百万人移居国外，2018年与2024年争议选举，至美军俘获马杜罗（2026年1月3日）止（D11 a）。'),
    P(2026, '', 'Delcy Rodríguez\'s acting presidency', '德尔西·罗德里格斯之代总统任期',
      'From Maduro\'s capture (3 January 2026): Delcy Rodríguez acting president by order of the Supreme Court (sworn in 5 January), US recognition and the '
      'opening of the oil sector, the amnesty law and the purge of Maduro loyalists, her term extended past the court\'s 90 days; in office in November 2026 '
      '(D12 a; S62).',
      '自马杜罗被俘（2026年1月3日）起：德尔西·罗德里格斯依最高法院之令任代总统（1月5日宣誓），美国承认与石油部门开放，大赦法与清洗马杜罗派，其任期越过法院所定之九十日；2026年11月仍在任（D12 a；S62）。',
      short=('the acting government after the US intervention (D12 a)', '美国干预后之代理政府（D12 a）'))],
    source=SRC[VEN], reason='S348: fifteen phases by government type')

# ------------------------------------------------------------------ 3. the Free and Independent State of Cundinamarca (C029; D3 a)
CUSRC = X2(W, NGW, WSC)
CUN = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Free and Independent State of Cundinamarca', name_zh='昆迪纳马卡自由独立国',
                               founder_en='Antonio Nariño', founder_zh='安东尼奥·纳里尼奥', present_day_codes='COL', enwiki='Free and Independent State of Cundinamarca',
                               wikidata='Q3591854'),
    spans=[dict(start=1813, end=1814, start_precision=XA, end_precision=XA, certainty=CT, source=CUSRC,
        note_en=TAG[0] + 'The State of Cundinamarca, the province of Santa Fe de Bogotá, which never joined the United Provinces (S345 C029): its electoral college '
        'abolished the monarchy and declared absolute independence (16–19 July 1813; S51), under Antonio Nariño as president and "dictator for life" (June 1813), '
        'with its own constitution, army and the old viceregal capital; it fought the federalists (Ventaquemada, December 1812; San Victorino, 9 January 1813) and '
        'the royalists of the south (D3 a). Nominal start: 1811 (the State of Cundinamarca under the constitution of April 1811, a constitutional monarchy under '
        'the absent Ferdinand VII with Lozano and then Nariño as "president and vicegerent of the King\'s person", X1527). Ends when Bolívar\'s federal army '
        'took Bogotá and Cundinamarca entered the United Provinces (12 December 1814; P00937); the state did not live on, so no later end is recorded. Evidence '
        'tier A (I4 v1.24).',
        note_zh=TAG[1] + '昆迪纳马卡国，即圣菲波哥大省，从未加入联合省（S345 C029）：其选举团废除君主制并宣布完全独立（1813年7月16—19日；S51），由安东尼奥·纳里尼奥任总统及“终身独裁者”'
        '（1813年6月），自有宪法、军队并据旧总督辖区首府；与联邦派（文塔克马达，1812年12月；圣维克托里诺，1813年1月9日）及南方保王派交战（D3 a）。名义起始：1811年（依1811年4月宪法之昆迪纳马卡国，'
        '为以缺位之斐迪南七世为君之立宪君主国，先后由洛萨诺与纳里尼奥任“总统兼国王代理人”，X1527）。止于玻利瓦尔之联邦军攻占波哥大、昆迪纳马卡并入联合省（1814年12月12日；P00937）；'
        '国家未延续，故不另记其后之终止。证据等级A（I4 v1.24）。')],
    phases=[P(1813, 1814, 'Nariño\'s republic', '纳里尼奥之共和国',
              'From the declaration of independence (1813): Nariño\'s Army of the South, the taking of Popayán (January 1814), his defeat and capture at Pasto (May '
              '1814), Manuel Bernardo Álvarez\'s government, until Bolívar\'s siege and capture of Bogotá (December 1814).',
              '自独立宣言（1813年）起：纳里尼奥之南方军，攻占波帕扬（1814年1月），其于帕斯托战败被俘（1814年5月），曼努埃尔·贝尔纳多·阿尔瓦雷斯之政府，至玻利瓦尔围攻并攻占波哥大（1814年12月）止。',
              short=('the whole polity, one year', '政体之全部，一年'))],
    ratings={}, source=CUSRC, reason_en='S348 D3 a: added (S345 C029)')
SRC[CUN] = CUSRC
ALL = OLD + [CUN]

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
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
def drop(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
PRES, VP, PCG, PTR, MTR, MET, SCH, DIC, GEN, PJ = ('title.president', 'title.vice_president', 'title.president_of_the_congress', 'title.president_of_the_triumvirate',
                                                  'title.member_of_the_triumvirate', 'title.member_of_the_executive_triumvirate', 'title.supreme_chief',
                                                  'title.dictator_ducaizhe', 'title.generalissimo', 'title.president_of_government_junta')
HS, HG, EFF, RIV = 'head_of_state', 'head_of_government', 'effective_ruler', 'rival_claimant'
U1 = 'acting for under a month, not entered (W1 acting rule)'
U1Z = '代理不足一个月，不录（W1代理规则）'

# --- the United Provinces of New Granada (D1 a: the triumvirate by its presiding members, WorldStatesmen)
chk(UPNG, 'R016840', 1812, 1814, CT, 'President of the Congress in charge of the federal executive, 4/27 October 1812 – 5/6 October 1814 (WorldStatesmen; enwiki 27 '
    'October); before October 1812 the Congress had no executive', '国会主席兼掌联邦行政权，1812年10月4/27日—1814年10月5/6日（WorldStatesmen；英文维基作10月27日）；1812年10月以前国会无行政首脑',
    PCG, alt_name_en='José Camilo Clemente Torres Tenorio', alt_name_zh='何塞·卡米洛·克莱门特·托雷斯·特诺里奥')
add(UPNG, 'José María del Castillo y Rada', '何塞·玛丽亚·德尔卡斯蒂略—拉达', 1814, 1814, PB, 'Deputy for Cartagena; interim member presiding over the triumvirate from its '
    'inauguration, 5/6 October – 28 November 1814 (WorldStatesmen, acting; D1 a); his fellow interim members were José Fernández Madrid and Joaquín Camacho',
    '卡塔赫纳议员；三头执政成立起之临时主持成员，1814年10月5/6日—11月28日（WorldStatesmen作代理；D1 a）；同为临时成员者为何塞·费尔南德斯·马德里与华金·卡马乔', PTR, acting=T)
chk(UPNG, 'R016844', 1814, 1815, PB, 'Governor of Socorro; presiding member of the triumvirate 28 November 1814 – 28 March 1815 (WorldStatesmen; enwiki 25 November – 25 '
    'March; D1 a)', '索科罗省长；三头执政主持成员，1814年11月28日—1815年3月28日（WorldStatesmen；英文维基作11月25日—3月25日；D1 a）', PTR,
    alt_name_en='José Custodio Cayetano García Rovira', alt_name_zh='何塞·库斯托迪奥·卡耶塔诺·加西亚·罗维拉')
add(UPNG, 'José Miguel Pey', '何塞·米格尔·佩伊', 1815, 1815, PB, 'Governor of Bogotá; presiding member of the triumvirate 28 March – 28 July 1815 (WorldStatesmen; enwiki '
    '"the first president of the triumvirate" after 21 January 1815; D1 a)', '波哥大省长；三头执政主持成员，1815年3月28日—7月28日（WorldStatesmen；英文维基称其为1815年1月21日后“三头执政首任主席”；D1 a）',
    PTR, alt_name_en='José Miguel Pey y García de Andrade', alt_name_zh='何塞·米格尔·佩伊—加西亚·德安德拉德')
add(UPNG, 'Manuel Rodríguez Torices', '曼努埃尔·罗德里格斯·托里塞斯', 1815, 1815, PB, 'President of the State of Cartagena; presiding member of the triumvirate 28 July – '
    '15 November 1815 (WorldStatesmen; D1 a); Antonio Villavicencio and Crisanto Valenzuela sat as members in 1815', '卡塔赫纳国总统；三头执政主持成员，1815年7月28日—11月15日'
    '（WorldStatesmen；D1 a）；1815年安东尼奥·比利亚维森西奥与克里桑托·巴伦苏埃拉曾为成员', PTR)
drop(UPNG, 'R016842', 'José Fernández Madrid sat in the triumvirate only as an interim member (October 1814 – January 1815) and did not preside (D1 a); his presidency of '
     '1816 is R016849')
drop(UPNG, 'R016847', 'Antonio Villavicencio was a member of the triumvirate from 17 August 1815 but did not preside (D1 a); noted on Rodríguez Torices\'s row')
chk(UPNG, 'R016848', 1815, 1816, CT, 'President of the United Provinces 15 November 1815 – 12/14 March 1816, when he left Bogotá before Morillo\'s advance; shot 5 October 1816',
    '联合省总统，1815年11月15日—1816年3月12/14日，因莫里略进逼离开波哥大；1816年10月5日被枪决', PRES)
chk(UPNG, 'R016849', 1816, 1816, CT, 'President 14 March – 22 June 1816; capitulated and was deported to Spain', '总统，1816年3月14日—6月22日；投降后被押往西班牙', PRES,
    alt_name_en='José Luis Álvaro Alvino Fernández Madrid', alt_name_zh='何塞·路易斯·阿尔瓦罗·阿尔维诺·费尔南德斯·马德里')
drop(UPNG, 'R024200', f'Liborio Mejía, {U1} (22–30 June 1816, WorldStatesmen); noted on García Rovira\'s row')
chk(UPNG, 'R024201', 1816, 1816, PB, 'President again 22 June/30 June – 10/16 July 1816 (enwiki; WorldStatesmen), after Liborio Mejía had acted eight days; shot 8 August 1816',
    '再任总统，1816年6月22日/30日—7月10/16日（英文维基；WorldStatesmen），此前利博里奥·梅希亚代理八日；1816年8月8日被枪决', PRES)
chk(UPNG, 'R016850', 1816, 1816, CT, 'Last president, 16 July – September 1816, in Pamplona and the llanos; gave up and fled; died 1819', '末任总统，1816年7月16日—9月，'
    '辗转潘普洛纳与平原；放弃并出逃；1819年卒', PRES, ep=CA, alt_name_en='Manuel Fernando Serrano y Uribe', alt_name_zh='曼努埃尔·费尔南多·塞拉诺—乌里韦')

# --- the First Republic of Venezuela (D2 a)
chk(VE1, 'R016851', 1811, 1812, CT, 'Member of the first executive triumvirate 28 March 1811 – 3 April 1812, the chair rotating weekly among its three members (WorldStatesmen; '
    'D2 a); the declaration of independence fell in its term (5 July 1811)', '第一届三人行政委员会成员，1811年3月28日—1812年4月3日，三名成员每周轮值主席（WorldStatesmen；D2 a）；'
    '独立宣言（1811年7月5日）在其任内', MET, alt_name_en='José Cristóbal Hurtado de Mendoza', alt_name_zh='何塞·克里斯托瓦尔·乌尔塔多·德门多萨')
add(VE1, 'Juan de Escalona', '胡安·德埃斯卡洛纳', 1811, 1812, CT, 'Member of the first executive triumvirate 28 March 1811 – 3 April 1812 (WorldStatesmen; D2 a)',
    '第一届三人行政委员会成员，1811年3月28日—1812年4月3日（WorldStatesmen；D2 a）', MET)
add(VE1, 'Baltasar Padrón', '巴尔塔萨尔·帕德隆', 1811, 1812, CT, 'Member of the first executive triumvirate 28 March 1811 – 3 April 1812 (WorldStatesmen; D2 a)',
    '第一届三人行政委员会成员，1811年3月28日—1812年4月3日（WorldStatesmen；D2 a）', MET)
chk(VE1, 'R016854', 1812, 1812, CT, 'General-in-Chief of the Land and Sea Forces ("Generalissimo") with dictatorial powers, 19 May – 25 July 1812, when he capitulated at San '
    'Mateo; the second triumvirate (Ustáriz, Espejo, Rodríguez del Toro, Roscio; 3 April – 19 May 1812) not entered (D2 a)', '陆海军总司令（“大元帅”），具独裁权，1812年5月19日—7月25日'
    '于圣马特奥投降；第二届三人执政（乌斯塔里斯、埃斯佩霍、罗德里格斯·德尔托罗、罗西奥；1812年4月3日—5月19日）不录（D2 a）', GEN, alt_name_en='Sebastián Francisco de Miranda y Rodríguez',
    alt_name_zh='塞巴斯蒂安·弗朗西斯科·德米兰达—罗德里格斯')

# --- the Second and Third Republics
chk(VE2, 'R016855', 1813, 1814, CT, 'General-in-Chief from his entry into Caracas (6–7 August 1813), acclaimed Liberator (14 October 1813) and granted dictatorial powers by '
    'the assembly of 2 January 1814; left Venezuela 8 September 1814; Mariño ruled the east as Supreme Chief', '自进入加拉加斯（1813年8月6—7日）起任总司令，1813年10月14日被拥为“解放者”，'
    '1814年1月2日议会授予独裁权；1814年9月8日离开委内瑞拉；马里尼奥以最高首领身份统治东部', DIC)
chk(VE3, 'R016856', 1817, 1819, CT, 'Supreme Chief of the Republic, proclaimed on Margarita 6–7 May 1816 (D4 a), governing from Angostura from July 1817 with the Council of '
    'State, to 15 February 1819', '共和国最高首领，1816年5月6—7日于玛格丽塔岛被宣布（D4 a），1817年7月起偕国务会议自安戈斯图拉治理，至1819年2月15日', SCH)
chk(VE3, 'R016857', 1819, 1819, CT, 'President elected by the Congress of Angostura, 15/17 February – 17 December 1819; Zea presided in the capital while he campaigned in New '
    'Granada; then president of Colombia (R017287)', '安戈斯图拉国会选出之总统，1819年2月15/17日—12月17日；其于新格拉纳达作战期间由塞亚在首都主政；其后任哥伦比亚总统（R017287）', PRES)

# --- Cundinamarca (D3 a)
add(CUN, 'Antonio Nariño', '安东尼奥·纳里尼奥', 1813, 1814, PB, 'President of the State from September 1811 ("dictator for life" June 1813); president of the independent '
    'state from 19 July 1813 (WorldStatesmen) until captured at Pasto (May 1814), while leading the Army of the South from September 1813; died 1823',
    '自1811年9月起任国家总统（1813年6月为“终身独裁者”）；自1813年7月19日起任独立国总统（WorldStatesmen），1813年9月起率南方军，至1814年5月于帕斯托被俘；1823年卒', PRES,
    alt_name_en='Antonio Amador José Nariño y Álvarez del Casal', alt_name_zh='安东尼奥·阿马多尔·何塞·纳里尼奥—阿尔瓦雷斯·德尔卡萨尔')
add(CUN, 'Manuel Bernardo Álvarez', '曼努埃尔·贝尔纳多·阿尔瓦雷斯', 1813, 1814, PB, 'Governing Bogotá from 13 August 1813 in Nariño\'s absence (enwiki), president 14 May '
    '1814 (WorldStatesmen) until the surrender to Bolívar (12 December 1814); shot by the royalists 1816', '纳里尼奥外出期间自1813年8月13日起主政波哥大（英文维基），1814年5月14日任总统'
    '（WorldStatesmen），至向玻利瓦尔投降（1814年12月12日）；1816年为保王党枪决', PRES, alt_name_en='Manuel de Bernardo Álvarez del Casal', alt_name_zh='曼努埃尔·德贝尔纳多·阿尔瓦雷斯·德尔卡萨尔')

# --- Gran Colombia
chk(GCO, 'R017287', 1819, 1830, CT, 'President from the Fundamental Law (17 December 1819; "President-Liberator" from 14 January 1820), re-elected 1826; dictator under the '
    'Organic Decree from 27 August 1828 (D5 a); resigned 4 May 1830, died 17 December 1830', '自《根本法》（1819年12月17日；1820年1月14日起称“总统—解放者”）起任总统，1826年连任；'
    '1828年8月27日起依《组织法令》为独裁者（D5 a）；1830年5月4日辞职，1830年12月17日卒', PRES)
chk(GCO, 'R017286', 1819, 1820, CT, 'Vice-president 17 December 1819 – 21 March 1820, exercising the executive at Angostura while Bolívar campaigned', '副总统，1819年12月17日—1820年3月21日，'
    '玻利瓦尔作战期间在安戈斯图拉行使行政权', VP, acting=T, alt_name_en='Francisco Antonio Zea Díaz', alt_name_zh='弗朗西斯科·安东尼奥·塞亚·迪亚斯')
chk(GCO, 'R017288', 1820, 1821, CT, 'Vice-president 21 March 1820 – his death, 10 March 1821, exercising the executive in Bolívar\'s absence', '副总统，1820年3月21日—1821年3月10日去世，'
    '玻利瓦尔外出期间行使行政权', VP, acting=T, alt_name_en='Juan Germán Roscio Nieves', alt_name_zh='胡安·赫尔曼·罗西奥·涅韦斯')
chk(GCO, 'R017289', 1821, 1821, CT, 'Vice-president appointed by Bolívar, 4 April – 6 June 1821, opening the Congress of Cúcuta', '玻利瓦尔任命之副总统，1821年4月4日—6月6日，主持库库塔国会开幕',
    VP, acting=T, alt_name_en='Antonio Amador José Nariño y Álvarez del Casal', alt_name_zh='安东尼奥·阿马多尔·何塞·纳里尼奥—阿尔瓦雷斯·德尔卡萨尔')
chk(GCO, 'R017290', 1821, 1821, CT, 'Vice-president 6 June – 3 October 1821, during the Congress of Cúcuta', '副总统，1821年6月6日—10月3日，库库塔国会期间', VP, acting=T)
chk(GCO, 'R017291', 1821, 1827, PB, 'Vice-president from 3 October 1821, governing in Bogotá while Bolívar campaigned in the south and in Peru until Bolívar resumed the '
    'executive (10 September 1827); the vice-presidency abolished 27 August 1828', '自1821年10月3日起任副总统，玻利瓦尔转战南方与秘鲁期间在波哥大治国，至玻利瓦尔恢复行使行政权'
    '（1827年9月10日）；副总统职位于1828年8月27日废除', VP, acting=T, alt_name_en='Francisco José de Paula Santander y Omaña', alt_name_zh='弗朗西斯科·何塞·德保拉·桑坦德—奥马尼亚')
add(GCO, 'Domingo Caycedo', '多明戈·凯塞多', 1830, 1830, CT, 'President of the Council of State, acting president 4 May – 13 June 1830 after Bolívar\'s resignation '
    '(WorldStatesmen)', '国务会议主席，玻利瓦尔辞职后代理总统，1830年5月4日—6月13日（WorldStatesmen）', PRES, acting=T, alt_name_en='Domingo Caycedo y Sanz de Santamaría',
    alt_name_zh='多明戈·凯塞多—桑斯·德圣玛丽亚')
chk(GCO, 'R017292', 1830, 1830, CT, 'President elected by the Admirable Congress (4 May 1830), in office 13 June – 4 September 1830, overthrown by Urdaneta', '“可敬的国会”选出之总统'
    '（1830年5月4日），1830年6月13日—9月4日在任，为乌达内塔推翻', PRES, alt_name_en='Joaquín Mariano de Mosquera y Arboleda', alt_name_zh='华金·马里亚诺·德莫斯克拉—阿沃莱达')
chk(GCO, 'R017293', 1830, 1831, CT, 'General in charge of the executive after the coup of 4–5 September 1830, awaiting Bolívar\'s return (WorldStatesmen: acting); gave up '
    'after the Apulo agreement (30 April – 2 May 1831)', '1830年9月4—5日政变后掌行政权之将军，以待玻利瓦尔归来（WorldStatesmen作代理）；阿普洛协议后放弃（1831年4月30日—5月2日）', PRES,
    alt_name_en='Rafael José Urdaneta Faría', alt_name_zh='拉斐尔·何塞·乌达内塔·法里亚')
chk(GCO, 'R017294', 1831, 1831, CT, 'Vice-president, acting president from 14/30 April 1831 (in opposition to Urdaneta, in Bogotá from 2 May) to the State of New Granada '
    '(21 November 1831)', '副总统，自1831年4月14/30日起代理总统（与乌达内塔对立，5月2日入波哥大），至新格拉纳达国成立（1831年11月21日）', PRES, acting=T)

# --- Colombia: presidents (enwiki "List of presidents of Colombia" against WorldStatesmen, which also lists the acting presidents)
drop(COL, 'R017634', f'Domingo Caycedo, {U1} (21–23 November 1831, WorldStatesmen); his acting presidency of 1831 is the Gran Colombian row R017294')
for rid, s, e, act, cert, nen, nzh in [
        ('R017635', 1831, 1832, T, CT, 'General, acting president 23 November 1831 – 10 March 1832, chosen by the convention', '将军，代理总统，1831年11月23日—1832年3月10日，由制宪会议选出'),
        ('R017636', 1832, 1832, T, CT, 'Vice-president, acting president 10 March – 7 October 1832 until Santander returned from exile', '副总统，代理总统，1832年3月10日—10月7日，至桑坦德自流亡归来'),
        ('R017637', 1832, 1837, F, CT, 'Elected by the convention (10 March 1832), in office 7 October 1832 – 1 April 1837', '由制宪会议选出（1832年3月10日），1832年10月7日—1837年4月1日在任'),
        ('R017638', 1837, 1841, F, CT, 'Ministerial; 1 April 1837 – 1 April 1841; the War of the Supremes from 1839', '内阁派；1837年4月1日—1841年4月1日；1839年起“最高者战争”'),
        ('R017639', 1841, 1845, F, CT, 'Ministerial; 2 May 1841 – 1 April 1845 (WorldStatesmen; enwiki 1 April 1841); Aranzazu acted while he led the army against the Supremes',
         '内阁派；1841年5月2日—1845年4月1日（WorldStatesmen；英文维基作1841年4月1日）；其率军讨伐“最高者”期间由阿兰萨苏代理'),
        ('R017640', 1841, 1842, T, PB, 'President of the Council of State, acting president 19 October 1841 – 19 May 1842 while Herrán campaigned (not in enwiki\'s list or '
         'WorldStatesmen; the legacy row kept as probable)', '国务会议主席，埃兰作战期间代理总统，1841年10月19日—1842年5月19日（英文维基列表与WorldStatesmen皆未载；保留原有行，作“很可能”）'),
        ('R017642', 1845, 1849, F, CT, '1 April 1845 – 1 April 1849 (first time)', '1845年4月1日—1849年4月1日（第一次）'),
        ('R017643', 1849, 1853, F, CT, 'Liberal; elected by Congress 7 March 1849, in office 1 April 1849 – 1 April 1853; abolished slavery (1851)', '自由党；1849年3月7日由国会选出，'
         '1849年4月1日—1853年4月1日在任；废除奴隶制（1851年）'),
        ('R017644', 1853, 1854, F, CT, 'Liberal; 1 April 1853 – deposed by Melo, 17 April 1854 (second time)', '自由党；1853年4月1日—1854年4月17日为梅洛推翻（第二次）'),
        ('R017645', 1854, 1854, F, CT, 'General, Supreme Chief of the Provisional Government after his coup, 17 April – 4 December 1854, when the constitutional armies retook '
         'Bogotá', '将军，政变后任临时政府最高首领，1854年4月17日—12月4日，宪政军收复波哥大'),
        ('R017646', 1854, 1855, T, CT, 'Vice-president, acting president of the constitutional government from 5 August 1854 (at Ibagué), in Bogotá from 4 December 1854 to 1 '
         'April 1855', '副总统，自1854年8月5日起代理宪政政府总统（于伊瓦格），1854年12月4日—1855年4月1日在波哥大'),
        ('R017647', 1855, 1857, T, CT, 'Conservative; vice-president, acting president 1 April 1855 – 1 April 1857', '保守党；副总统，代理总统，1855年4月1日—1857年4月1日'),
        ('R017648', 1857, 1861, F, CT, 'Conservative; 1 April 1857 – 1 April 1861, president of the Granadine Confederation from 1858', '保守党；1857年4月1日—1861年4月1日，1858年起为格拉纳达邦联总统'),
        ('R018587', 1861, 1861, F, DP, 'Liberal; proclaimed by the rebels in Cartagena, 25 January – 31 March/18 July 1861 ("in dissidence", WorldStatesmen); a rival to the '
         'Confederation\'s government', '自由党；由卡塔赫纳起事者拥立，1861年1月25日—3月31日/7月18日（WorldStatesmen“异议”）；与邦联政府对立'),
        ('R018588', 1861, 1861, T, CT, 'Conservative; procurator-general, acting president 1 April – 18 July 1861, captured when Mosquera took Bogotá', '保守党；总检察长，代理总统，'
         '1861年4月1日—7月18日，莫斯克拉攻占波哥大时被俘'),
        ('R018589', 1861, 1863, F, CT, 'Provisional president of the United States of New Granada and Supreme Director of War, 18 July 1861 – 4 February 1863 (the Confederation\'s '
         'last acting presidents Gutiérrez Vergara and Canal held out to January 1863, not entered)', '新格拉纳达合众国临时总统兼最高战争指挥，1861年7月18日—1863年2月4日（邦联末任代理总统'
         '古铁雷斯·贝尔加拉与卡纳尔坚持至1863年1月，不录）'),
        ('R018754', 1863, 1864, F, CT, 'Radical Liberal; president chosen by the convention of Rionegro, 14 May 1863 – 1 April 1864 (third time)', '激进自由派；由里奥内格罗制宪会议选为总统，'
         '1863年5月14日—1864年4月1日（第三次）'),
        ('R018755', 1864, 1866, F, CT, 'Radical Liberal; 1/10 April 1864 – 1 April 1866 (first time)', '激进自由派；1864年4月1/10日—1866年4月1日（第一次）'),
        ('R018756', 1866, 1866, T, CT, 'Acting president 1 April – 20 May 1866, until Mosquera arrived', '代理总统，1866年4月1日—5月20日，至莫斯克拉到任'),
        ('R018757', 1866, 1867, F, CT, '20 May 1866 – deposed and imprisoned 23 May 1867 (fourth time)', '1866年5月20日—1867年5月23日被推翻并囚禁（第四次）'),
        ('R018758', 1867, 1867, T, DP, 'Acting president "in dissidence" for Mosquera, 12 May – 28 June 1867 (WorldStatesmen); a rival to Santos Acosta\'s government',
         '“异议”中代莫斯克拉之代理总统，1867年5月12日—6月28日（WorldStatesmen）；与桑托斯·阿科斯塔政府对立'),
        ('R018759', 1867, 1868, F, CT, 'Radical Liberal; second designate, president after the coup against Mosquera, 23 May 1867 – 1 April 1868', '激进自由派；第二指定继任人，'
         '推翻莫斯克拉后任总统，1867年5月23日—1868年4月1日'),
        ('R018760', 1868, 1870, F, CT, 'Radical Liberal; 1 April 1868 – 1 April 1870', '激进自由派；1868年4月1日—1870年4月1日'),
        ('R018761', 1870, 1872, F, CT, 'Radical Liberal; 1 April 1870 – 1 April 1872', '激进自由派；1870年4月1日—1872年4月1日'),
        ('R018762', 1872, 1874, F, CT, 'Radical Liberal; 1 April 1872 – 1 April 1874 (second time)', '激进自由派；1872年4月1日—1874年4月1日（第二次）'),
        ('R018763', 1874, 1876, F, CT, 'Radical Liberal; 1 April 1874 – 1 April 1876', '激进自由派；1874年4月1日—1876年4月1日'),
        ('R018764', 1876, 1878, F, CT, 'Radical Liberal; 1 April 1876 – 1 April 1878; the civil war of 1876–1877', '激进自由派；1876年4月1日—1878年4月1日；1876—1877年内战'),
        ('R018765', 1878, 1880, F, CT, 'Independent Liberal; 1 April 1878 – 1/8 April 1880', '独立自由派；1878年4月1日—1880年4月1/8日'),
        ('R018766', 1880, 1882, F, CT, 'Independent Liberal; 8 April 1880 – 1 April 1882 (first time)', '独立自由派；1880年4月8日—1882年4月1日（第一次）'),
        ('R018767', 1882, 1882, F, CT, 'Independent Liberal; 1 April – his death, 21 December 1882', '独立自由派；1882年4月1日—12月21日去世'),
        ('R018768', 1882, 1884, F, CT, 'Independent Liberal; designate, president 22 December 1882 – 1 April 1884 (Clímaco Calderón acted one day)', '独立自由派；指定继任人，'
         '1882年12月22日—1884年4月1日任总统（克利马科·卡尔德龙代理一日）'),
        ('R018769', 1884, 1884, T, CT, 'Acting president 1 April – 11 August 1884 until Núñez arrived', '代理总统，1884年4月1日—8月11日，至努涅斯到任'),
        ('R018770', 1884, 1886, F, CT, 'Nationalist; 11 August 1884 – 1 April 1886 (second time); the civil war of 1884–1885 and the Regeneración', '国民党；1884年8月11日—1886年4月1日'
         '（第二次）；1884—1885年内战与“复兴”'),
        ('R024203', 1886, 1887, T, CT, 'Acting president for Núñez 1 April 1886 – 6 January 1887; promulgated the constitution of 1886', '代努涅斯任代理总统，1886年4月1日—1887年1月6日；颁布1886年宪法'),
        ('R024204', 1887, 1887, T, CT, 'Vice-president, acting for Núñez 6 January – 4 June 1887', '副总统，代努涅斯行使职权，1887年1月6日—6月4日'),
        ('R024205', 1887, 1894, F, CT, 'Nationalist; president under the constitution of 1886 from 4 June 1887 (third time), re-elected 1892, mostly at Cartagena with designates '
         'acting for him (Payán 1887–1888, Holguín 1888–1892, Caro from 1892), to his death, 18 September 1894', '国民党；自1887年6月4日起依1886年宪法任总统（第三次），1892年连任，'
         '多居卡塔赫纳，由指定继任人代理（帕扬1887—1888年，奥尔金1888—1892年，卡罗1892年起），至1894年9月18日去世'),
        ('R024206', 1888, 1892, T, CT, 'Nationalist; designate, acting for Núñez 7 August 1888 – 7 August 1892', '国民党；指定继任人，代努涅斯行使职权，1888年8月7日—1892年8月7日'),
        ('R019287', 1892, 1898, F, CT, 'Nationalist; vice-president acting for Núñez from 7 August 1892, president on his death (18 September 1894) to 7 August 1898', '国民党；'
         '副总统，自1892年8月7日起代努涅斯行使职权，其去世（1894年9月18日）后任总统至1898年8月7日'),
        ('R019288', 1898, 1900, F, CT, 'Nationalist; aged 84, in office 3 November 1898 – deposed by Marroquín\'s coup 31 July 1900', '国民党；时年八十四岁，1898年11月3日—1900年7月31日'
         '在任，为马罗金政变推翻'),
        ('R019289', 1900, 1904, F, CT, 'Nationalist, then Conservative; vice-president, president after the coup of 31 July 1900 to 7 August 1904; the Thousand Days\' War and '
         'Panama\'s secession', '国民党，后为保守党；副总统，1900年7月31日政变后任总统至1904年8月7日；千日战争与巴拿马分离'),
        ('R019290', 1904, 1909, F, CT, 'Conservative; 7 August 1904 – left office 9 June, resigned 27 July 1909; the Quinquenio (D6 a)', '保守党；1904年8月7日—1909年6月9日离任、7月27日辞职；“五年期”（D6 a）'),
        ('R019291', 1909, 1910, F, CT, 'Conservative; chosen by Congress for the rest of the term, 4/7 August 1909 – 7 August 1910', '保守党；由国会选出完成余下任期，1909年8月4/7日—1910年8月7日'),
        ('R019292', 1910, 1914, F, CT, 'Republican Union; 7 August 1910 – 7 August 1914', '共和联盟；1910年8月7日—1914年8月7日'),
        ('R019293', 1914, 1918, F, CT, 'Conservative; 7 August 1914 – 7 August 1918', '保守党；1914年8月7日—1918年8月7日'),
        ('R019294', 1918, 1921, F, CT, 'Conservative; 7 August 1918 – resigned 11 November 1921', '保守党；1918年8月7日—1921年11月11日辞职'),
        ('R019295', 1921, 1922, T, CT, 'Conservative; designate, acting for Suárez 11 November 1921 – 7 August 1922 (second time)', '保守党；指定继任人，代苏亚雷斯行使职权，1921年11月11日—1922年8月7日（第二次）'),
        ('R019296', 1922, 1926, F, CT, 'Conservative; 7 August 1922 – 7 August 1926', '保守党；1922年8月7日—1926年8月7日'),
        ('R019297', 1926, 1930, F, CT, 'Conservative; 7 August 1926 – 7 August 1930', '保守党；1926年8月7日—1930年8月7日'),
        ('R019298', 1930, 1934, F, CT, 'Liberal; 7 August 1930 – 7 August 1934', '自由党；1930年8月7日—1934年8月7日'),
        ('R019299', 1934, 1938, F, CT, 'Liberal; 7 August 1934 – 7 August 1938 (first time)', '自由党；1934年8月7日—1938年8月7日（第一次）'),
        ('R019300', 1938, 1942, F, CT, 'Liberal; 7 August 1938 – 7 August 1942', '自由党；1938年8月7日—1942年8月7日'),
        ('R019301', 1942, 1945, F, CT, 'Liberal; 7 August 1942 – resigned 7 August 1945 (second time); Echandía acted 1943–1944', '自由党；1942年8月7日—1945年8月7日辞职（第二次）；埃昌迪亚于1943—1944年代理'),
        ('R019302', 1943, 1944, T, CT, 'Liberal; designate, acting for López 19 November 1943 – 16 May 1944 (WorldStatesmen)', '自由党；指定继任人，代洛佩斯行使职权，1943年11月19日—1944年5月16日（WorldStatesmen）'),
        ('R019304', 1945, 1946, T, CT, 'Liberal; designate, acting president 7 August 1945 – 7 August 1946 for the rest of López\'s term (first time)', '自由党；指定继任人，'
         '代理总统完成洛佩斯余下任期，1945年8月7日—1946年8月7日（第一次）'),
        ('R019305', 1946, 1950, F, CT, 'Conservative; 7 August 1946 – 7 August 1950; Congress closed under the state of siege (9 November 1949)', '保守党；1946年8月7日—1950年8月7日；'
         '戒严下关闭国会（1949年11月9日）'),
        ('R019306', 1950, 1953, F, CT, 'Conservative; elected unopposed (1949), 7 August 1950 – deposed 13 June 1953; Urdaneta Arbeláez acted from 5 November 1951', '保守党；'
         '无对手当选（1949年），1950年8月7日—1953年6月13日被推翻；乌达内塔·阿韦拉埃斯自1951年11月5日起代理'),
        ('R019307', 1951, 1953, T, CT, 'Conservative; designate, acting for Gómez 5 November 1951 – 13 June 1953', '保守党；指定继任人，代戈麦斯行使职权，1951年11月5日—1953年6月13日'),
        ('R019308', 1953, 1957, F, CT, 'General; president after his coup of 13 June 1953, confirmed by the National Constituent Assembly (1954), to 10 May 1957', '将军；1953年6月13日'
         '政变后任总统，经国民制宪大会确认（1954年），至1957年5月10日'),
        ('R019309', 1958, 1962, F, CT, 'Liberal (National Front); 7 August 1958 – 7 August 1962 (second time)', '自由党（国民阵线）；1958年8月7日—1962年8月7日（第二次）'),
        ('R019310', 1962, 1966, F, CT, 'Conservative (National Front); 7 August 1962 – 7 August 1966', '保守党（国民阵线）；1962年8月7日—1966年8月7日'),
        ('R019311', 1966, 1970, F, CT, 'Liberal (National Front); 7 August 1966 – 7 August 1970', '自由党（国民阵线）；1966年8月7日—1970年8月7日'),
        ('R019312', 1970, 1974, F, CT, 'Conservative (National Front); 7 August 1970 – 7 August 1974', '保守党（国民阵线）；1970年8月7日—1974年8月7日'),
        ('R019313', 1974, 1978, F, CT, 'Liberal; 7 August 1974 – 7 August 1978', '自由党；1974年8月7日—1978年8月7日'),
        ('R019314', 1978, 1982, F, CT, 'Liberal; 7 August 1978 – 7 August 1982', '自由党；1978年8月7日—1982年8月7日'),
        ('R019315', 1982, 1986, F, CT, 'Conservative; 7 August 1982 – 7 August 1986', '保守党；1982年8月7日—1986年8月7日'),
        ('R019316', 1986, 1990, F, CT, 'Liberal; 7 August 1986 – 7 August 1990', '自由党；1986年8月7日—1990年8月7日'),
        ('R019317', 1990, 1994, F, CT, 'Liberal; 7 August 1990 – 7 August 1994', '自由党；1990年8月7日—1994年8月7日'),
        ('R019318', 1994, 1998, F, CT, 'Liberal; 7 August 1994 – 7 August 1998', '自由党；1994年8月7日—1998年8月7日'),
        ('R019319', 1998, 2002, F, CT, 'Conservative; 7 August 1998 – 7 August 2002', '保守党；1998年8月7日—2002年8月7日'),
        ('R019320', 2002, 2010, F, CT, 'Colombia First; 7 August 2002 – 7 August 2010 (re-elected 2006)', '哥伦比亚第一；2002年8月7日—2010年8月7日（2006年连任）'),
        ('R019321', 2010, 2018, F, CT, 'Social Party of National Unity; 7 August 2010 – 7 August 2018 (re-elected 2014)', '民族团结社会党；2010年8月7日—2018年8月7日（2014年连任）'),
        ('R019322', 2018, 2022, F, CT, 'Democratic Center; 7 August 2018 – 7 August 2022', '民主中心党；2018年8月7日—2022年8月7日'),
        ('R019323', 2022, 2026, F, CT, 'Humane Colombia (Historic Pact); 7 August 2022 – 7 August 2026', '人道哥伦比亚（历史公约）；2022年8月7日—2026年8月7日'),
        ('R024207', 2026, EP, F, CT, 'Defenders of the Homeland; elected in the run-off of 21 June 2026, from 7 August 2026; in office in November 2026 (enwiki, WorldStatesmen)',
         '祖国捍卫者；2026年6月21日决选中当选，2026年8月7日起任职；2026年11月仍在任（英文维基、WorldStatesmen）')]:
    chk(COL, rid, s, e, cert, nen, nzh, PRES, acting=act, ep='' if e == EP else XA)
drop(COL, 'R018586', 'Ospina Rodríguez\'s single presidency (1857–1861) split in the legacy list at the Confederation (1858); R017648 now covers it')
drop(COL, 'R019286', 'Núñez\'s presidency of 1887–1894 split in the legacy list; R024205 now covers it')
drop(COL, 'R019303', 'López Pumarejo\'s second term (1942–1945) split around Echandía\'s acting presidency in the legacy list; R019301 now covers it')
drop(COL, 'R017641', 'Herrán\'s presidency (1841–1845) split around Aranzazu\'s acting presidency in the legacy list; R017639 now covers it')
for en, zh, s, e, cert, nen, nzh, f_ in [
        ('Domingo Caycedo', '多明戈·凯塞多', 1841, 1841, CT, 'Vice-president, acting president 1 April – 2 May 1841 until Herrán took office (WorldStatesmen)', '副总统，代理总统，'
         '1841年4月1日—5月2日，至埃兰就职（WorldStatesmen）', dict(alt_name_en='Domingo Caycedo y Sanz de Santamaría', alt_name_zh='多明戈·凯塞多—桑斯·德圣玛丽亚')),
        ('Tomás Herrera', '托马斯·埃雷拉', 1854, 1854, PB, 'Liberal; designate, acting president of the constitutional government against Melo, 21 April – 5 August 1854, at '
         'Chocontá and Ibagué (WorldStatesmen "in rebellion"); killed in the retaking of Bogotá', '自由党；指定继任人，反梅洛之宪政政府代理总统，1854年4月21日—8月5日，于乔孔塔与伊瓦格'
         '（WorldStatesmen作“叛乱中”）；于收复波哥大时阵亡', {}),
        ('Eustorgio Salgar', '欧斯托希奥·萨尔加尔', 1863, 1863, PB, 'Radical Liberal; president of the executive ministry of five chosen by the convention of Rionegro, 10 February – '
         '14 May 1863 (WorldStatesmen; Zaldúa presided six days before)', '激进自由派；里奥内格罗制宪会议所选五人行政部之主席，1863年2月10日—5月14日（WorldStatesmen；此前萨尔杜阿主持六日）', {}),
        ('Eliseo Payán', '埃利塞奥·帕扬', 1887, 1888, CT, 'Vice-president, acting for Núñez again 13 December 1887 – 8 February 1888 (WorldStatesmen)', '副总统，再度代努涅斯行使职权，'
         '1887年12月13日—1888年2月8日（WorldStatesmen）', {}),
        ('José Manuel Marroquín', '何塞·曼努埃尔·马罗金', 1898, 1898, CT, 'Vice-president, acting until the aged Sanclemente took office, 7 August – 3 November 1898 (WorldStatesmen; '
         'first time)', '副总统，代理至年迈之桑克莱门特就职，1898年8月7日—11月3日（WorldStatesmen；第一次）', {}),
        ('Jorge Holguín', '豪尔赫·奥尔金', 1909, 1909, CT, 'Conservative; designate, acting for Reyes 9 June – 4 August 1909 (WorldStatesmen; first time)', '保守党；指定继任人，'
         '代雷耶斯行使职权，1909年6月9日—8月4日（WorldStatesmen；第一次）', {})]:
    add(COL, en, zh, s, e, cert, nen, nzh, PRES, acting=T, **f_)
add(COL, 'Gabriel París Gordillo', '加夫列尔·帕里斯·戈迪略', 1957, 1958, CT, 'General; president of the Military Junta of Government, 10 May 1957 – 7 August 1958 (enwiki '
    '"de facto president"; WorldStatesmen); the other members (Deogracias Fonseca, Rafael Navas Pardo, Rubén Piedrahita, Luis Ernesto Ordóñez) not entered (D8 a)',
    '将军；政府军事委员会主席，1957年5月10日—1958年8月7日（英文维基“事实上之总统”；WorldStatesmen）；其他成员（德奥格拉西亚斯·丰塞卡、拉斐尔·纳瓦斯·帕尔多、鲁文·皮德拉伊塔、'
    '路易斯·埃内斯托·奥多涅斯）不录（D8 a）', PJ)

# --- Venezuela: presidents (enwiki "List of presidents of Venezuela" against WorldStatesmen)
for rid in ('R017456', 'R018775', 'R021305'):
    nm = next(x['name_en'] for x in d.t['rulers'] if x['ruler_id'] == rid)
    drop(VEN, rid, f'{nm}, {U1} (José María Carreño 28 July – 20 August 1835; Guillermo Tell Villegas 16–27 April 1870; Octavio Lepage 21 May – 5 June 1993)')
drop(VEN, 'R018771', 'Falcón\'s rule (1863–1868) split in the legacy list at the federal constitution of 1864; R017471 now covers it')
for rid, s, e, act, cert, nen, nzh, title in [
        ('R017454', 1830, 1835, F, CT, 'Conservative; Chief of State from 13 January 1830, president of the State to 20 January 1835 (first time)', '保守派；1830年1月13日起任国家首领，'
         '任国家总统至1835年1月20日（第一次）', PRES),
        ('R017455', 1835, 1835, F, CT, 'Conservative; 9 February – deposed by the Revolution of the Reforms 8 July 1835 (first time)', '保守派；1835年2月9日—7月8日为改革革命推翻（第一次）', PRES),
        ('R017457', 1835, 1836, F, CT, 'Restored by Páez 20 August 1835 – resigned 24 April 1836 (second time)', '派斯恢复其职，1835年8月20日—1836年4月24日辞职（第二次）', PRES),
        ('R017458', 1836, 1837, T, CT, 'Vice-president, acting 24 April 1836 – 20 January 1837', '副总统，代理，1836年4月24日—1837年1月20日', PRES),
        ('R017459', 1837, 1837, T, CT, 'Acting 20/27 January – 11 March 1837', '代理，1837年1月20/27日—3月11日', PRES),
        ('R017460', 1837, 1839, T, CT, 'Vice-president, acting 11 March 1837 – 1 February 1839 (first time)', '副总统，代理，1837年3月11日—1839年2月1日（第一次）', PRES),
        ('R017461', 1839, 1843, F, CT, 'Conservative; 1 February 1839 – 20/28 January 1843 (second time)', '保守派；1839年2月1日—1843年1月20/28日（第二次）', PRES),
        ('R017462', 1843, 1847, F, CT, 'Conservative; 28 January 1843 – 20 January 1847 (second time)', '保守派；1843年1月28日—1847年1月20日（第二次）', PRES),
        ('R017463', 1847, 1851, F, CT, 'Páez\'s candidate, 1 March 1847 – 20 January 1851; broke with the Conservatives, assault on Congress (24 January 1848)', '派斯所荐之候选人，'
         '1847年3月1日—1851年1月20日；与保守派决裂，冲击国会（1848年1月24日）', PRES),
        ('R017464', 1851, 1855, F, CT, 'Liberal; 5 February 1851 – 20 January 1855; abolished slavery (24 March 1854)', '自由派；1851年2月5日—1855年1月20日；废除奴隶制（1854年3月24日）', PRES),
        ('R017465', 1855, 1858, F, CT, 'Liberal; 31 January 1855 – resigned 15 March 1858 (second time)', '自由派；1855年1月31日—1858年3月15日辞职（第二次）', PRES),
        ('R017466', 1858, 1859, F, CT, 'General; leader of the March Revolution, provisional chief of state from 18 March 1858, interim president, deposed 2 August 1859',
         '将军；三月革命领袖，1858年3月18日起任临时国家首领，后为临时总统，1859年8月2日被推翻', PRES),
        ('R017467', 1859, 1859, T, CT, 'Acting 2 August – 29 September 1859 (first time)', '代理，1859年8月2日—9月29日（第一次）', PRES),
        ('R017468', 1859, 1861, F, CT, 'Conservative; acting from 29 September 1859, elected president 10/12 April 1860 – resigned 20 May 1861', '保守派；1859年9月29日起代理，'
         '1860年4月10/12日当选总统—1861年5月20日辞职', PRES),
        ('R017469', 1861, 1861, T, CT, 'Vice-president, acting 20/21 May – 29 August 1861, deposed by Páez\'s supporters (second time)', '副总统，代理，1861年5月20/21日—8月29日，'
         '为派斯支持者推翻（第二次）', PRES),
        ('R017470', 1861, 1863, F, CT, 'Supreme Chief (dictator) 29 August / 10 September 1861 – 15/17 June 1863, ended by the Treaty of Coche (third time)', '最高首领（独裁者），'
         '1861年8月29日/9月10日—1863年6月15/17日，止于科切条约（第三次）', SCH),
        ('R017471', 1863, 1868, F, CT, 'Liberal general of the Federal War; provisional president 15 June / 24 July 1863, president under the federal constitution of 1864 to 25/27 '
         'April 1868 (Guzmán Blanco acted for him in 1863 and 1865, Bruzual in 1868)', '联邦战争之自由派将领；1863年6月15日/7月24日起任临时总统，依1864年联邦宪法任总统至1868年4月25/27日'
         '（古斯曼·布兰科于1863与1865年、布鲁苏阿尔于1868年代理）', PRES),
        ('R018772', 1868, 1868, T, CT, 'Liberal; first designate, acting 25 April – 28 June 1868, overthrown by the Blue Revolution', '自由派；第一指定继任人，代理，1868年4月25日—6月28日，'
         '为蓝色革命推翻', PRES),
        ('R018773', 1868, 1869, T, CT, 'Liberal; president of the National Executive under Monagas 28 June 1868, acting president to 20 February / 8 March 1869 (first time)',
         '自由派；1868年6月28日起于莫纳加斯下任国家行政委员会主席，代理总统至1869年2月20日/3月8日（第一次）', PRES),
        ('R018774', 1869, 1870, F, CT, 'Blue (Monagas) general; president 20 February 1869 – 16 April 1870 (WorldStatesmen: acting to 20 March 1870)', '蓝党（莫纳加斯派）将军；'
         '总统，1869年2月20日—1870年4月16日（WorldStatesmen作代理至1870年3月20日）', PRES),
        ('R018776', 1870, 1877, F, CT, 'Liberal; General-in-Chief after the April Revolution (27 April 1870), provisional president, constitutional president 1873 – 27 February 1877 '
         '(the Septenio)', '自由派；四月革命（1870年4月27日）后任总司令，临时总统，1873年—1877年2月27日任宪法总统（“七年期”）', PRES),
        ('R018777', 1877, 1878, F, CT, 'Liberal; 27 February / 2 March 1877 – his death, 30 November 1878', '自由派；1877年2月27日/3月2日—1878年11月30日去世', PRES),
        ('R018778', 1878, 1879, T, CT, 'Liberal; acting 15 December 1878 / 1 January – 13/26 February 1879, until Guzmán Blanco\'s Revindicating Revolution', '自由派；代理，'
         '1878年12月15日/1879年1月1日—1879年2月13/26日，至古斯曼·布兰科之“恢复革命”', PRES),
        ('R018779', 1879, 1884, F, CT, 'Liberal; Supreme Director 26 February 1879, president to 27 April 1884 (the Quinquenio)', '自由派；1879年2月26日任最高指挥，任总统至1884年4月27日（“五年期”）', PRES),
        ('R018780', 1884, 1886, F, CT, 'Liberal; 27 April 1884 – 27 April 1886 (first time)', '自由派；1884年4月27日—1886年4月27日（第一次）', PRES),
        ('R018781', 1886, 1887, F, CT, 'Liberal; 15 September 1886 – left for Europe 8 August 1887 (the Bienio; WorldStatesmen to 5 July 1888)', '自由派；1886年9月15日—1887年8月8日赴欧'
         '（“两年期”；WorldStatesmen作至1888年7月5日）', PRES),
        ('R018782', 1887, 1888, T, CT, 'President of the Federal Council, acting 8 August 1887 – 2/5 July 1888', '联邦委员会主席，代理，1887年8月8日—1888年7月2/5日', PRES),
        ('R018783', 1888, 1890, F, CT, 'Liberal; 2/5 July 1888 – 19 March 1890', '自由派；1888年7月2/5日—1890年3月19日', PRES),
        ('R018784', 1890, 1892, F, CT, '19 March 1890 – 17 June 1892, overthrown by the Legalist Revolution after seeking to extend his term', '1890年3月19日—1892年6月17日，'
         '谋求延任后为“合法主义革命”推翻', PRES),
        ('R018785', 1892, 1892, T, CT, 'President of the Federal Council, acting 17 June – 31 August / 2 September 1892 (second time)', '联邦委员会主席，代理，1892年6月17日—8月31日/9月2日（第二次）', PRES),
        ('R018786', 1892, 1892, T, CT, 'Acting 31 August / 2 September – 6/7 October 1892, when Crespo entered Caracas', '代理，1892年8月31日/9月2日—10月6/7日，克雷斯波进入加拉加斯', PRES),
        ('R018787', 1892, 1898, F, CT, 'Liberal general of the Legalist Revolution; 7 October 1892 – 28 February 1898 (provisional to 14 March 1894; second time)', '“合法主义革命”之'
         '自由派将领；1892年10月7日—1898年2月28日（至1894年3月14日为临时；第二次）', PRES),
        ('R018788', 1898, 1899, F, CT, 'Liberal; 28 February 1898 – 20 October 1899, overthrown by the Restorative Liberal Revolution', '自由派；1898年2月28日—1899年10月20日，为“复兴自由革命”推翻', PRES),
        ('R018789', 1899, 1908, F, CT, 'General; Supreme Chief from 23 October 1899, provisional and constitutional president; left for Europe 24 November 1908, deposed by Gómez '
         '19 December 1908 (suspended to 13 August 1909)', '将军；1899年10月23日起任最高首领，历任临时与宪法总统；1908年11月24日赴欧，1908年12月19日为戈麦斯推翻（停职至1909年8月13日）', PRES),
        ('R018790', 1908, 1913, F, CT, 'General; acting from 19 December 1908, provisional president 1909–1910, president 3 June 1910 – 5 August 1913, when he took command of the '
         'army and left the presidency to Gil Fortoul (first time)', '将军；1908年12月19日起代理，1909—1910年任临时总统，1910年6月3日—1913年8月5日任总统，其后自掌军队、将总统职让予希尔·福尔图尔（第一次）', PRES),
        ('R018791', 1913, 1914, T, CT, 'President of the Council of Government, acting 5 August 1913 – 19 April 1914', '政府委员会主席，代理，1913年8月5日—1914年4月19日', PRES),
        ('R018792', 1914, 1922, F, CT, 'Provisional president 19 April 1914 – 24 June 1922 while the president-elect Gómez remained commander-in-chief at Maracay (D10 a)',
         '临时总统，1914年4月19日—1922年6月24日，当选总统戈麦斯留任总司令驻马拉凯（D10 a）', PRES),
        ('R018793', 1922, 1929, F, CT, 'President 24 June 1922 – 30 May 1929 (second time)', '总统，1922年6月24日—1929年5月30日（第二次）', PRES),
        ('R018794', 1929, 1931, F, CT, 'President 30 May 1929 – 13 June 1931, chosen when Gómez declined the office and kept the army (D10 a)', '总统，1929年5月30日—1931年6月13日，'
         '因戈麦斯辞受总统职而留掌军队获选（D10 a）', PRES),
        ('R018795', 1931, 1935, F, CT, 'President 13 July 1931 – his death, 17 December 1935 (third time; Pedro Itriago Chacín acted 13 June – 13 July 1931)', '总统，'
         '1931年7月13日—1935年12月17日去世（第三次；佩德罗·伊特里亚戈·查辛于1931年6月13日—7月13日代理）', PRES),
        ('R018796', 1935, 1941, F, CT, 'General; acting from 18 December 1935, president 1936 – 5 May 1941 (Arminio Borjas acted ten days in April 1936)', '将军；1935年12月18日起代理，'
         '1936年—1941年5月5日任总统（阿尔米尼奥·博尔哈斯于1936年4月代理十日）', PRES),
        ('R018797', 1941, 1945, F, CT, 'General (PDV); 5 May 1941 – deposed 18 October 1945', '将军（委内瑞拉民主党）；1941年5月5日—1945年10月18日被推翻', PRES),
        ('R018798', 1945, 1948, F, CT, 'Democratic Action; president of the Revolutionary Government Junta 18/19 October 1945 – 15 February 1948 (D9 a)', '民主行动党；革命政府委员会主席，'
         '1945年10月18/19日—1948年2月15日（D9 a）', PJ),
        ('R018799', 1948, 1948, F, CT, 'Democratic Action; elected December 1947, 15 February – deposed 24 November 1948', '民主行动党；1947年12月当选，1948年2月15日—11月24日被推翻', PRES),
        ('R018800', 1948, 1950, F, CT, 'Lieutenant colonel; president of the Military Junta 24 November 1948 – his murder, 13 November 1950, with Pérez Jiménez and Llovera Páez',
         '中校；军政府主席，1948年11月24日—1950年11月13日遇害，同僚为佩雷斯·希门内斯与略韦拉·派斯', PJ),
        ('R018801', 1950, 1952, F, CT, 'Civilian president of the Government Junta 27 November 1950 – 2 December 1952, under Pérez Jiménez and Llovera Páez (D10 a)', '政府委员会'
         '文职主席，1950年11月27日—1952年12月2日，受制于佩雷斯·希门内斯与略韦拉·派斯（D10 a）', PJ),
        ('R021295', 1952, 1958, F, CT, 'Colonel, then general; provisional president from 2 December 1952 after the election was set aside, president 19 April 1953 – overthrown 23 '
         'January 1958', '上校，后为将军；1952年12月2日选举结果被弃置后任临时总统，1953年4月19日—1958年1月23日任总统，后被推翻', PRES),
        ('R021296', 1958, 1958, F, CT, 'Rear admiral; president of the Government Junta 23 January – 14 November 1958, resigned to stand in the election', '海军少将；政府委员会主席，'
         '1958年1月23日—11月14日，辞职参选', PJ),
        ('R021297', 1958, 1959, T, CT, 'Civilian member, president of the Government Junta 14 November 1958 – 13 February 1959', '文职成员，政府委员会主席，1958年11月14日—1959年2月13日', PJ),
        ('R021298', 1959, 1964, F, CT, 'Democratic Action; 13 February 1959 – 11 March 1964 (second time)', '民主行动党；1959年2月13日—1964年3月11日（第二次）', PRES),
        ('R021299', 1964, 1969, F, CT, 'Democratic Action; 11 March 1964 – 11 March 1969', '民主行动党；1964年3月11日—1969年3月11日', PRES),
        ('R021300', 1969, 1974, F, CT, 'COPEI; 11 March 1969 – 12 March 1974 (first time)', '基督教社会党；1969年3月11日—1974年3月12日（第一次）', PRES),
        ('R021301', 1974, 1979, F, CT, 'Democratic Action; 12 March 1974 – 12 March 1979 (first time)', '民主行动党；1974年3月12日—1979年3月12日（第一次）', PRES),
        ('R021302', 1979, 1984, F, CT, 'COPEI; 12 March 1979 – 2 February 1984', '基督教社会党；1979年3月12日—1984年2月2日', PRES),
        ('R021303', 1984, 1989, F, CT, 'Democratic Action; 2 February 1984 – 2 February 1989', '民主行动党；1984年2月2日—1989年2月2日', PRES),
        ('R021304', 1989, 1993, F, CT, 'Democratic Action; 2 February 1989 – suspended 21 May 1993, removed 31 August 1993 (second time); Octavio Lepage acted 15 days',
         '民主行动党；1989年2月2日—1993年5月21日停职，1993年8月31日被免（第二次）；奥克塔维奥·莱帕赫代理十五日', PRES),
        ('R021306', 1993, 1994, T, CT, 'Independent senator elected by Congress; acting from 5 June 1993, interim president to 2 February 1994', '国会选出之独立参议员；1993年6月5日起代理，'
         '任临时总统至1994年2月2日', PRES),
        ('R021307', 1994, 1999, F, CT, 'National Convergence; 2 February 1994 – 2 February 1999 (second time)', '国民汇合党；1994年2月2日—1999年2月2日（第二次）', PRES),
        ('R023368', 1999, 2013, F, CT, 'Fifth Republic Movement, then PSUV; 2 February 1999 – his death, 5 March 2013 (ousted 11–14 April 2002 for 47 hours; Carmona and Cabello, '
         'one day each, not entered; Elías Jaua acted three times in 2011–2012 for under a month)', '第五共和国运动，后为统一社会主义党；1999年2月2日—2013年3月5日去世（2002年4月11—14日'
         '被逐四十七小时；卡尔莫纳与卡韦略各一日，不录；埃利亚斯·豪阿于2011—2012年三度代理，均不足一个月）', PRES),
        ('R023369', 2013, 2026, F, CT, 'PSUV; acting president on Chávez\'s death (5 March 2013), elected 14 April 2013, re-elected 2018 and (disputed) 2024; captured by US forces 3 '
         'January 2026 and held in the United States (Guaidó, 2019–2023, and Edmundo González, from 2025, claimed the presidency without holding territory: X1525/S345 C025)',
         '统一社会主义党；查韦斯去世时（2013年3月5日）代理总统，2013年4月14日当选，2018年与（争议之）2024年连任；2026年1月3日为美军俘获并羁押于美国（瓜伊多，2019—2023年，与埃德蒙多·冈萨雷斯，'
         '2025年起，宣称总统职位而未据有领土：S345 C025）', PRES),
        ('R023370', 2026, EP, T, CT, 'PSUV; executive vice-president from 2018, acting president by order of the Supreme Court from 3/4 January 2026, sworn in 5 January; still acting '
         'in November 2026 after the court\'s 90 days lapsed (enwiki, WorldStatesmen; AP, 6 April 2026)', '统一社会主义党；2018年起任执行副总统，2026年1月3/4日起依最高法院之令代理总统，'
         '1月5日宣誓；法院所定九十日届满后至2026年11月仍为代总统（英文维基、WorldStatesmen；美联社2026年4月6日）', PRES)]:
    chk(VEN, rid, s, e, cert, nen, nzh, title, acting=act, ep='' if e == EP else XA)
for en, zh, s, e, cert, nen, nzh, title, role, act in [
        ('Diego Bautista Urbaneja', '迭戈·包蒂斯塔·乌尔巴内哈', 1847, 1847, CT, 'Vice-president, acting 20 January – 1 March 1847 (enwiki, WorldStatesmen)', '副总统，代理，'
         '1847年1月20日—3月1日（英文维基、WorldStatesmen）', PRES, HS, T),
        ('Antonio Guzmán Blanco', '安东尼奥·古斯曼·布兰科', 1863, 1863, CT, 'Vice-president, acting for Falcón 17 June – 24 July 1863 (WorldStatesmen; first time)', '副总统，'
         '代法尔孔行使职权，1863年6月17日—7月24日（WorldStatesmen；第一次）', PRES, HS, T),
        ('Antonio Guzmán Blanco', '安东尼奥·古斯曼·布兰科', 1865, 1865, CT, 'Vice-president, acting for Falcón 18 March – 7 June 1865 (WorldStatesmen; second time)', '副总统，'
         '代法尔孔行使职权，1865年3月18日—6月7日（WorldStatesmen；第二次）', PRES, HS, T),
        ('José Tadeo Monagas', '何塞·塔德奥·莫纳加斯', 1868, 1868, PB, 'Leader of the Blue Revolution; General-in-Chief and de facto ruler from the taking of Caracas (27/28 June '
         '1868) to his death, 18 November 1868, with Villegas as president of the National Executive (enwiki "de facto president")', '蓝色革命领袖；自攻占加拉加斯（1868年6月27/28日）'
         '起任总司令及实际统治者，至1868年11月18日去世，比列加斯任国家行政委员会主席（英文维基“事实上之总统”）', PRES, EFF, F),
        ('Manuel Antonio Díez', '曼努埃尔·安东尼奥·迪耶斯', 1886, 1886, CT, 'Liberal; acting 27 April – 15 September 1886 (enwiki, WorldStatesmen)', '自由派；代理，1886年4月27日—9月15日'
         '（英文维基、WorldStatesmen）', PRES, HS, T),
        ('Jesús Ramón Ayala', '赫苏斯·拉蒙·阿亚拉', 1910, 1910, CT, 'General; acting 29 April – 3 June 1910 (WorldStatesmen)', '将军；代理，1910年4月29日—6月3日（WorldStatesmen）', PRES, HS, T),
        ('Juan Vicente Gómez', '胡安·比森特·戈麦斯', 1914, 1922, PB, 'President-elect (1915) and commander-in-chief at Maracay, the effective ruler behind the provisional president '
         'Márquez Bustillos, 19 April 1914 – 24 June 1922 (enwiki "the most powerful man in Venezuela"; D10 a)', '当选总统（1915年）兼总司令驻马拉凯，临时总统马克斯·布斯蒂略斯幕后之实际统治者，'
         '1914年4月19日—1922年6月24日（英文维基“委内瑞拉最有权势之人”；D10 a）', 'title.commander_in_chief_of_the_armed_forces', EFF, F),
        ('Juan Vicente Gómez', '胡安·比森特·戈麦斯', 1929, 1931, PB, 'Commander-in-chief, the effective ruler behind President Juan Bautista Pérez, 30 May 1929 – 13 June 1931 '
         '(D10 a)', '总司令，胡安·包蒂斯塔·佩雷斯总统幕后之实际统治者，1929年5月30日—1931年6月13日（D10 a）', 'title.commander_in_chief_of_the_armed_forces', EFF, F),
        ('Pedro Itriago Chacín', '佩德罗·伊特里亚戈·查辛', 1931, 1931, PB, 'Acting 13 June – 13 July 1931, one month (WorldStatesmen; not in enwiki\'s list)', '代理，1931年6月13日—7月13日，'
         '一个月（WorldStatesmen；英文维基列表未载）', PRES, HS, T),
        ('Marcos Pérez Jiménez', '马科斯·佩雷斯·希门内斯', 1950, 1952, PB, 'Lieutenant colonel, minister of defence and member of the junta, its strongman after Delgado Chalbaud\'s '
         'murder, 13 November 1950 – 2 December 1952 (enwiki "dictator of Venezuela from 1950"; D10 a)', '中校，国防部长兼军政府成员，德尔加多·查尔包德遇害后为其强人，1950年11月13日—1952年12月2日'
         '（英文维基“1950年起为委内瑞拉独裁者”；D10 a）', 'title.member_of_the_military_junta', EFF, F),
        ('Nicolás Maduro', '尼古拉斯·马杜罗', 2012, 2013, PB, 'Vice-president, acting for the incapacitated Chávez 10 December 2012 – 5 March 2013 (enwiki, WorldStatesmen)',
         '副总统，代失能之查韦斯行使职权，2012年12月10日—2013年3月5日（英文维基、WorldStatesmen）', PRES, HS, T)]:
    add(VEN, en, zh, s, e, cert, nen, nzh, title, role=role, acting=act)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {UPNG: (1811, 1816, XA, XA), VE1: (1811, 1812, XA, XA), VE2: (1813, 1814, XA, XA), VE3: (1817, 1819, XA, XA), GCO: (1819, 1831, XA, XA),
         COL: (1831, '', XA, ''), VEN: (1830, '', XA, ''), CUN: (1813, 1814, XA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None):
    s0, e0, sp0, ep0 = SPANS[pid_]
    s1 = s0 if s is None else s
    e1 = e0 if e is None else e
    A(pid_, attr, val, role, s1, e1, nen, nzh, cert=cert, sp=sp0 if str(s1) == str(s0) else '', ep=ep0 if str(e1) == str(e0) else '')
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
for pid_ in ALL:
    AS(pid_, 'language', 'lang.spanish', 'official', 'Spanish, the language of government', '西班牙语，政府之语言', CT)
for pid_ in (UPNG, VE1, VE2, VE3, CUN, GCO):
    AS(pid_, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state in the constitutions of the independence era', '天主教，独立时期诸宪法所定之国家宗教', CT)
AS(UPNG, 'ethnic_group', 'eth.mestizo', 'major', '"Libres de todos los colores" (free people of mixed descent) 46% in the census of 1777–1778 of New Granada, slaves 8% (El '
   'Espectador; prevalence only, S70 D9)', '新格拉纳达1777—1778年人口普查“各色自由人”（混血自由人）占46%，奴隶8%（《观察家报》；仅为占比，S70 D9）', PB)
for pid_ in (VE1, VE2, VE3):
    AS(pid_, 'ethnic_group', 'eth.pardo', 'major', 'Pardos nearly 45% of the Province of Caracas early in the 19th century, whites about a quarter (Nuevo Mundo); prevalence only',
       '19世纪初加拉加斯省帕尔多人近45%，白人约四分之一（《新世界》）；仅为占比', PB)
A(UPNG, 'capital', 'place.tunja', 'seat', 1811, 1815, 'The Congress sat at Ibagué and Villa de Leyva and, from October 1812, at Tunja', '国会先后驻伊瓦格与莱瓦镇，1812年10月起驻通哈',
  cert=PB, sp=XA)
A(UPNG, 'capital', 'place.bogota', 'seat', 1815, 1816, 'Santa Fe de Bogotá from January 1815 to May 1816', '1815年1月至1816年5月为圣菲波哥大', cert=CT, ep=XA)
for pid_ in (VE1, VE2):
    AS(pid_, 'capital', 'place.caracas', 'seat', 'Caracas (Valencia was named federal capital in February 1812)' if pid_ == VE1 else 'Caracas',
       '加拉加斯（1812年2月巴伦西亚被定为联邦首都）' if pid_ == VE1 else '加拉加斯', CT)
AS(VE3, 'capital', 'place.angostura', 'seat', 'Angostura (Ciudad Bolívar)', '安戈斯图拉（玻利瓦尔城）', CT)
AS(CUN, 'capital', 'place.bogota', 'seat', 'Santa Fe de Bogotá, the former viceregal capital', '圣菲波哥大，旧总督辖区首府', CT)
A(GCO, 'capital', 'place.angostura', 'seat', 1819, 1821, 'Angostura, seat of the Congress of 1819–1821', '安戈斯图拉，1819—1821年国会驻地', cert=CT, sp=XA)
A(GCO, 'capital', 'place.bogota', 'seat', 1821, 1831, 'Bogotá, the capital under the constitution of Cúcuta', '波哥大，库库塔宪法所定之首都', cert=CT, ep=XA)
AS(COL, 'capital', 'place.bogota', 'seat', 'Bogotá', '波哥大', CT)
AS(VEN, 'capital', 'place.caracas', 'seat', 'Caracas (the constituent congress of 1830 met at Valencia)', '加拉加斯（1830年制宪议会在巴伦西亚召开）', CT)
GT(UPNG, [(1811, 1816, 'gov.rep.parliamentary', PB, 'A confederal Congress holding the executive, from October 1814 with a triumvirate it elected (enwiki "a parliamentary '
           'system, consisting of a weak executive and strong congress")', '掌行政权之邦联国会，1814年10月起设其选出之三头执政（英文维基“议会制，行政弱而国会强”）')])
GT(VE1, [(1811, 1812, 'gov.rep.directorial', CT, 'A collective executive of three with a weekly rotating chair under the Congress; Miranda\'s dictatorship of May–July 1812 '
          'noted (D2 a)', '国会下设三人集体行政，每周轮值主席；1812年5—7月米兰达之独裁另注（D2 a）')])
GT(VE2, [(1813, 1814, 'gov.personalist', PB, 'Bolívar ruled as General-in-Chief and Liberator with dictatorial powers, without the constitution of 1811', '玻利瓦尔以总司令与“解放者”身份'
          '具独裁权统治，未行1811年宪法')])
GT(VE3, [(1817, 1819, 'gov.provisional', CT, 'Bolívar as Supreme Chief with a Council of State, then the Congress of Angostura and its constitution of 1819', '玻利瓦尔以最高首领偕国务会议治理，'
          '其后为安戈斯图拉国会及1819年宪法')])
GT(CUN, [(1813, 1814, 'gov.personalist', PB, 'Nariño\'s dictatorship within the constitution of Cundinamarca (D3 a)', '昆迪纳马卡宪法框架下纳里尼奥之独裁（D3 a）')])
GT(GCO, [(1819, 1828, 'gov.rep.presidential', CT, 'The Fundamental Law of 1819 and the constitution of Cúcuta: an elected president and vice-president, a Congress',
          '1819年《根本法》与库库塔宪法：民选总统与副总统，国会'),
         (1828, 1830, 'gov.personalist', CT, 'Bolívar\'s dictatorship under the Organic Decree of 27 August 1828 (D5 a)', '依1828年8月27日《组织法令》之玻利瓦尔独裁（D5 a）'),
         (1830, 1831, 'gov.rep.presidential', PB, 'The constitution of 1830 and Mosquera\'s presidency; Urdaneta held the executive after his coup pending Bolívar\'s return',
          '1830年宪法与莫斯克拉之总统任期；乌达内塔政变后掌行政权以待玻利瓦尔归来')])
AS(COL, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population to the late 20th century; the religion of the nation under the constitution of 1886 '
   'and the Concordat of 1887', '至20世纪晚期天主教徒几占全体人口；依1886年宪法与1887年政教协定为国家宗教', PB, e=1991)
AS(COL, 'religion', 'rel.catholicism', 'majority', 'Catholics 70.9% in surveys of about 2010 and 73% in 2022 (enwiki "Religion in Colombia")', '约2010年之调查天主教徒70.9%，2022年73%'
   '（英文维基“Religion in Colombia”）', PB, s=1991)
AS(COL, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly evangelical, 14–17% (2010–2022 surveys)', '新教徒，多为福音派，14—17%（2010—2022年调查）', PB, s=2005)
AS(COL, 'ethnic_group', 'eth.mestizo', 'major', 'Mestizos about half (49% in the Federal Research Division estimate; the census counts whites and mestizos together, 87.6% in 2018)',
   '梅斯蒂索人约占一半（联邦研究部估计49%；人口普查将白人与梅斯蒂索人合计，2018年为87.6%）', PB)
AS(COL, 'ethnic_group', 'eth.blanco', 'major', 'Whites 19–37% in the estimates (Federal Research Division 37%, Latinobarómetro 2023 26.4%); prevalence only', '白人于各估计中占19—37%'
   '（联邦研究部37%，2023年拉丁美洲晴雨表26.4%）；仅为占比', PB)
AS(COL, 'ethnic_group', 'eth.afro_colombian', 'small', 'Afro-Colombians 6.8% in the census of 2018 (raizal and palenquero included)', '2018年人口普查非洲裔哥伦比亚人6.8%（含拉伊萨尔人与帕连克罗人）',
   CT, s=2018)
GT(COL, [(1831, 1849, 'gov.rep.presidential', CT, 'The constitutions of 1832 and 1843: an elected president with a four-year term and a Congress, a restricted franchise',
          '1832年与1843年宪法：任期四年之民选总统与国会，选举权受限'),
         (1849, 1861, 'gov.rep.presidential', CT, 'The constitutions of 1853 (universal male suffrage) and 1858 (the Granadine Confederation); Melo\'s eight-month dictatorship '
          'of 1854 noted', '1853年宪法（成年男子普选）与1858年宪法（格拉纳达邦联）；1854年梅洛八个月之独裁另注'),
         (1861, 1863, 'gov.provisional', CT, 'Mosquera as provisional president and Supreme Director of War, ruling by decree until the convention of Rionegro', '莫斯克拉以临时总统兼最高战争指挥'
          '身份以法令统治，至里奥内格罗制宪会议'),
         (1863, 1886, 'gov.rep.presidential', CT, 'The constitution of Rionegro: a federal union of nine sovereign states with a president elected for two years', '里奥内格罗宪法：'
          '九个主权州之联邦，总统任期两年'),
         (1886, 1904, 'gov.rep.presidential', CT, 'The constitution of 1886: a centralist republic with a six-year presidency, a restricted franchise and the National Party\'s '
          'exclusion of the Liberals', '1886年宪法：集权共和国，总统任期六年，选举权受限，国民党排斥自由党'),
         (1904, 1909, 'gov.personalist', PB, 'Reyes closed Congress, ruled through a National Assembly he chose and extended his term (D6 a)', '雷耶斯关闭国会，通过其选定之国民大会统治并延长任期（D6 a）'),
         (1909, 1953, 'gov.rep.presidential', CT, 'The constitution of 1886 as reformed in 1910 and 1936: elected presidents for four years; Congress closed under the state '
          'of siege from November 1949 (D7 a)', '经1910年与1936年修订之1886年宪法：任期四年之民选总统；1949年11月起戒严下关闭国会（D7 a）'),
         (1953, 1958, 'gov.military', CT, 'Rojas Pinilla\'s military government and the Military Junta of 1957–1958 (D8 a)', '罗哈斯·皮尼利亚之军政府与1957—1958年军事委员会（D8 a）'),
         (1958, '', 'gov.rep.presidential', CT, 'The National Front (1958–1974) and the elected presidents since; the constitution of 1991', '国民阵线（1958—1974年）及此后之民选总统；1991年宪法')])
AS(VEN, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population to the late 20th century', '至20世纪晚期天主教徒几占全体人口', PB, e=2000)
AS(VEN, 'religion', 'rel.catholicism', 'majority', 'Catholics 71% in the GIS XXI poll of 2011', '2011年GIS XXI民调天主教徒71%', PB, s=2000)
AS(VEN, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly evangelical, 17% (2011 poll; 20% by the Evangelical Council)', '新教徒，多为福音派，17%（2011年民调；福音派理事会称20%）', PB, s=2000)
AS(VEN, 'ethnic_group', 'eth.pardo', 'major', 'Pardos nearly half the population in the first decades of the republic (about 45% of the Province of Caracas in the early 19th '
   'century, Nuevo Mundo); prevalence only', '共和国初数十年帕尔多人近半（19世纪初加拉加斯省约45%，《新世界》）；仅为占比', PB, e=1873)
AS(VEN, 'ethnic_group', 'eth.mestizo', 'majority', 'Mixed race ("moreno") about 51% in the National Statistics Institute\'s figures (2011)', '国家统计局数据混血（“莫雷诺”）约51%（2011年）', PB, s=2011)
AS(VEN, 'ethnic_group', 'eth.blanco', 'major', 'Whites about 43% in the National Statistics Institute\'s figures (2011)', '国家统计局数据白人约43%（2011年）', PB, s=2011)
GT(VEN, [(1830, 1858, 'gov.rep.presidential', CT, 'The constitution of 1830: a president elected indirectly for four years, a Congress, a restricted franchise; the Monagas '
          'brothers\' rule from 1848 under the same forms', '1830年宪法：间接选出、任期四年之总统，国会，选举权受限；1848年起莫纳加斯兄弟依同一形式统治'),
         (1858, 1863, 'gov.provisional', CT, 'Castro\'s provisional government after the March Revolution, then wartime governments and Páez\'s dictatorship as Supreme Chief',
          '三月革命后卡斯特罗之临时政府，其后为战时政府与派斯以最高首领身份之独裁'),
         (1863, 1870, 'gov.rep.presidential', CT, 'Falcón\'s provisional and constitutional presidency under the federal constitution of 1864', '依1864年联邦宪法法尔孔之临时与宪法总统任期'),
         (1870, 1888, 'gov.personalist', CT, 'Guzmán Blanco\'s rule as president or through chosen successors (enwiki: 13 years between 1870 and 1887)', '古斯曼·布兰科以总统身份'
          '或通过其所择继任者之统治（英文维基：1870—1887年间十三年）'),
         (1888, 1899, 'gov.rep.presidential', PB, 'Civilian and military liberal presidents under the constitutions of 1881 and 1893, with Crespo\'s Legalist Revolution', '依1881年与1893年宪法之'
          '文武自由派总统，及克雷斯波之“合法主义革命”'),
         (1899, 1935, 'gov.personalist', CT, 'The Andean dictatorships of Castro and Gómez, Gómez ruling as president or as commander-in-chief behind provisional presidents (D10 a)',
          '卡斯特罗与戈麦斯之安第斯独裁，戈麦斯以总统身份或以总司令身份于临时总统幕后统治（D10 a）'),
         (1935, 1945, 'gov.rep.presidential', PB, 'López Contreras and Medina, presidents elected by Congress under the constitution of 1936, with a gradual opening', '洛佩斯·孔特雷拉斯与梅迪纳，'
          '依1936年宪法由国会选出之总统，逐步开放'),
         (1945, 1948, 'gov.provisional', CT, 'The Revolutionary Government Junta (October 1945 – February 1948) and Gallegos\'s elected presidency under the constitution of 1947 (D9 a)',
          '革命政府委员会（1945年10月—1948年2月）与依1947年宪法之加列戈斯民选总统任期（D9 a）'),
         (1948, 1958, 'gov.military', CT, 'The Military Junta (1948–1952) and Pérez Jiménez\'s presidency (1952–1958)', '军政府（1948—1952年）与佩雷斯·希门内斯之总统任期（1952—1958年）'),
         (1958, 1959, 'gov.provisional', CT, 'The Government Junta of Larrazábal and Sanabria pending the elections of December 1958', '拉腊萨瓦尔与萨纳夫里亚之政府委员会，以待1958年12月选举'),
         (1959, 2013, 'gov.rep.presidential', CT, 'The Punto Fijo democracy under the constitution of 1961, and from 1999 Chávez\'s elected presidency under the constitution of 1999, '
          'with increasing concentration of power (D11 a)', '依1961年宪法之蓬托菲霍民主，及1999年起依1999年宪法之查韦斯民选总统任期，权力日益集中（D11 a）'),
         (2013, '', 'gov.auth', PB, 'Maduro\'s rule: the opposition Assembly overridden (2016–2017), the Constituent Assembly, elections without competitors (2018) or disputed (2024); '
          'continued under the acting president from January 2026 (D11 a, D12 a)', '马杜罗之统治：反对派议会被架空（2016—2017年），制宪大会，无竞争者之选举（2018年）或争议选举（2024年）；'
          '2026年1月起于代总统下延续（D11 a、D12 a）')])

# ------------------------------------------------------------------ 6. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (UPNG, 'historiographic', 'First Republic of New Granada', '新格拉纳达第一共和国', 1811, 1816, 'Also "la Patria Boba", the Foolish Fatherland', '又称“愚蠢的祖国”'),
        (VE2, 'official', 'Republic of Venezuela', '委内瑞拉共和国', 1813, 1814, 'The name used officially by Bolívar\'s government', '玻利瓦尔政府正式使用之名'),
        (VE2, 'historiographic', 'Second Republic of Venezuela', '委内瑞拉第二共和国', 1813, 1814, 'Segunda República', '西班牙语作Segunda República'),
        (VE3, 'official', 'Republic of Venezuela', '委内瑞拉共和国', 1817, 1819, 'República de Venezuela', '西班牙语作República de Venezuela'),
        (VE3, 'historiographic', 'Third Republic of Venezuela', '委内瑞拉第三共和国', 1817, 1819, 'Tercera República', '西班牙语作Tercera República'),
        (GCO, 'official', 'Republic of Colombia', '哥伦比亚共和国', 1819, 1831, 'República de Colombia; "Gran Colombia" is a historians\' term', '西班牙语作República de Colombia；“大哥伦比亚”为史家之称'),
        (CUN, 'official', 'Free and Independent State of Cundinamarca', '昆迪纳马卡自由独立国', 1813, 1814, 'Estado Libre e Independiente de Cundinamarca', '西班牙语作Estado Libre e Independiente de Cundinamarca'),
        (CUN, 'alternative', 'Republic of Cundinamarca', '昆迪纳马卡共和国', 1813, 1814, 'After the monarchy was abolished (1813)', '废除君主制（1813年）后之称')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(CUN, CAS, 'split_from', start=1813, certainty=CT, source=CUSRC, note_en='Absolute independence declared, July 1813', note_zh='1813年7月宣布完全独立')
d.add_relation(CUN, UPNG, 'merged_into', start=1814, certainty=CT, source=CUSRC, note_en='Forced into the United Provinces by Bolívar, 12 December 1814', note_zh='1814年12月12日为玻利瓦尔迫入联合省')
d.add_relation(GCO, CAS, 'split_from', start=1819, certainty=CT, source=SRC[GCO], note_en='The Fundamental Law of 17 December 1819; recognised by Spain for Colombia only in 1881',
               note_zh='1819年12月17日《根本法》；西班牙至1881年方承认哥伦比亚')

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh)
NG = ('Cliopatria\'s "Republic of New Granada" 1834–1858, 1,423,060 km², with Panama', 'Cliopatria“Republic of New Granada”1834—1858年，1,423,060平方公里，含巴拿马')
USC = ('Cliopatria\'s "United States of Colombia" and "Republic of Colombia" layers, 1,223,348 km²', 'Cliopatria“United States of Colombia”与“Republic of Colombia”图层，1,223,348平方公里')
CA_ = ('enwiki "Colombia": 1,141,748 km², without Panama', '英文维基“Colombia”：1,141,748平方公里，不含巴拿马')
VA = ('enwiki "Venezuela": 916,445 km² (Cliopatria\'s "Venezuela" 937.2)', '英文维基“Venezuela”：916,445平方公里（Cliopatria“Venezuela”为937.2）')
CEN = lambda y, n, art: (f'census of {y}, {n} (enwiki "{art}")', f'{y}年人口普查，{n}（英文维基“{art}”）')
GM = lambda y, n: (f'Gapminder/UN series via Statista for {y}, {n} million', f'Statista所载Gapminder/联合国序列{y}年数据，{n}百万')
IP = lambda y, a, b: (f'interpolated for {y} between the censuses of {a} and {b} (enwiki "Demographics of Colombia")', f'据{a}年与{b}年人口普查内插之{y}年数据（英文维基“Demographics of Colombia”）')
MEAS = {
    UPNG: [M(1341, 1813, 'gis', DP, 'Cliopatria\'s "New Granada" 1811–1821, peak 1,341,011 km², the whole New Kingdom; the union held five to nine of its provinces',
             'Cliopatria“New Granada”1811—1821年，峰值1,341,011平方公里，即整个新王国；联合省仅据其五至九省', 1.4, 1811, 'published', DP,
             'New Granada in 1810, 1,400,000 (enwiki "Demographics of Colombia"), of which the union held part', '1810年新格拉纳达1,400,000（英文维基“Demographics of Colombia”），联合省仅据其一部')],
    VE1: [M(400.4, 1811, 'gis', PB, 'Cliopatria\'s "Republic of Venezuela" 1811–1814, 400,399 km²', 'Cliopatria“Republic of Venezuela”1811—1814年，400,399平方公里',
            0.72, 1811, 'estimate', PB, 'Gapminder/UN series via Statista for 1811, 0.72 million; an official count of 1811 gave 1 million (MUSE)', 'Statista所载Gapminder/联合国序列1811年0.72百万；1811年官方统计为一百万（MUSE）')],
    VE2: [M(400.4, 1813, 'gis', PB, 'Cliopatria\'s "Republic of Venezuela" 1811–1814, 400,399 km²', 'Cliopatria“Republic of Venezuela”1811—1814年，400,399平方公里',
            0.72, 1813, 'estimate', PB, *GM(1813, '0.72'))],
    VE3: [M(450, 1818, 'estimate', DP, 'rough estimate: Guayana, Margarita and the llanos of Apure held by the republic', '粗略估计：共和国所据之圭亚那、玛格丽塔与阿普雷平原',
            0.25, 1818, 'estimate', DP, 'rough estimate: about a third of Venezuela\'s 0.75 million (Gapminder/UN 1818)', '粗略估计：约为委内瑞拉0.75百万之三分之一（Gapminder/联合国1818年）')],
    CUN: [M(223.3, 1814, 'gis', PB, 'Cliopatria\'s "Cundinamarca" 1814, 223,335 km²', 'Cliopatria“Cundinamarca”1814年，223,335平方公里',
            0.15, 1814, 'estimate', DP, 'rough estimate for the province of Bogotá between 119,779 in 1789 and 172,000 in 1820 (enwiki "Bogotá Province")', '波哥大省之粗略估计，介于1789年119,779与1820年172,000之间（英文维基“Bogotá Province”）')],
    GCO: [M(4322.8, 1825, 'gis', PB, 'Cliopatria\'s "Gran Colombia" 1822–1833, peak 4,322,815 km², with Panama and Quito', 'Cliopatria“Gran Colombia”1822—1833年，峰值4,322,815平方公里，含巴拿马与基多',
            2.584, 1825, 'published', PB, 'population after independence, 2,583,799 (enwiki "Gran Colombia")', '独立后人口2,583,799（英文维基“Gran Colombia”）'),
          M(4322.8, 1829, 'gis', PB, 'Cliopatria\'s "Gran Colombia" 1822–1833, peak 4,322,815 km²', 'Cliopatria“Gran Colombia”1822—1833年，峰值4,322,815平方公里',
            2.584, 1829, 'estimate', PB, 'the population after independence, 2,583,799 (enwiki "Gran Colombia"), carried forward: no later count', '独立后人口2,583,799（英文维基“Gran Colombia”）沿用：其后无统计'),
          M(1423.1, 1831, 'gis', PB, *NG, 1.4, 1830, 'estimate', DP, 'rough estimate for New Granada with Panama, between 1.327 million in 1825 (present-day Colombia, enwiki "Gran '
            'Colombia") and the census of 1835', '新格拉纳达含巴拿马之粗略估计，介于1825年1.327百万（今哥伦比亚范围，英文维基“Gran Colombia”）与1835年人口普查之间')],
    COL: [M(1423.06, 1840, 'gis', PB, *NG, 1.687, 1835, 'census', CT, *CEN(1835, '1,687,109', 'Demographics of Colombia')),
          M(1423.06, 1855, 'gis', PB, *NG, 2.244, 1851, 'census', CT, *CEN(1851, '2,243,730', 'Demographics of Colombia')),
          M(1423.06, 1862, 'gis', PB, *NG, 2.4, 1862, 'estimate', PB, *IP(1862, 1851, 1864)),
          M(1223.348, 1870, 'gis', PB, *USC, 2.682, 1870, 'census', CT, *CEN(1870, '2,681,637', 'Demographics of Colombia')),
          M(1223.348, 1895, 'gis', PB, *USC, 4.0, 1895, 'estimate', PB, *IP(1895, 1870, 1905)),
          M(1141.748, 1905, 'published', CT, *CA_, 4.534, 1905, 'census', CT, *CEN(1905, '4,533,777', 'Demographics of Colombia')),
          M(1141.748, 1918, 'published', CT, *CA_, 5.855, 1918, 'census', CT, *CEN(1918, '5,855,077', 'Demographics of Colombia')),
          M(1141.748, 1938, 'published', CT, *CA_, 8.702, 1938, 'census', CT, *CEN(1938, '8,701,816', 'Demographics of Colombia')),
          M(1141.748, 1951, 'published', CT, *CA_, 11.548, 1951, 'census', CT, *CEN(1951, '11,548,172', 'Demographics of Colombia')),
          M(1141.748, 1955, 'published', CT, *CA_, 14.225, 1955, 'published', PB, 'UN estimate for 1955, 14,225,000 (enwiki "Demographics of Colombia")', '联合国1955年估计14,225,000（英文维基“Demographics of Colombia”）'),
          M(1141.748, 1964, 'published', CT, *CA_, 17.485, 1964, 'census', CT, *CEN(1964, '17,484,508', 'Demographics of Colombia')),
          M(1141.748, 1985, 'published', CT, *CA_, 27.838, 1985, 'census', CT, *CEN(1985, '27,837,932', 'Demographics of Colombia')),
          M(1141.748, 1993, 'published', CT, *CA_, 33.11, 1993, 'census', CT, *CEN(1993, '33,109,839', 'Demographics of Colombia')),
          M(1141.748, 2005, 'published', CT, *CA_, 41.468, 2005, 'census', CT, *CEN(2005, '41,468,384', 'Demographics of Colombia')),
          M(1141.748, 2026, 'published', CT, *CA_, 53.399, 2026, 'published', PB, 'the projection for 2026, 53,399,171 (enwiki "Demographics of Colombia"; census of 2018: 48,258,494)',
            '2026年预测53,399,171（英文维基“Demographics of Colombia”；2018年人口普查48,258,494）')],
    VEN: [M(916.445, 1845, 'published', CT, *VA, 1.2, 1845, 'estimate', PB, *GM(1845, '1.20')),
          M(916.445, 1860, 'published', CT, *VA, 1.5, 1860, 'estimate', PB, *GM(1860, '1.50')),
          M(916.445, 1866, 'published', CT, *VA, 1.62, 1866, 'estimate', PB, *GM(1866, '1.62')),
          M(916.445, 1873, 'published', CT, *VA, 1.732, 1873, 'census', CT, *CEN(1873, '1,732,411', 'Demographics of Venezuela')),
          M(916.445, 1891, 'published', CT, *VA, 2.222, 1891, 'census', CT, *CEN(1891, '2,221,572', 'Demographics of Venezuela')),
          M(916.445, 1920, 'published', CT, *VA, 2.48, 1920, 'census', CT, *CEN(1920, '2,479,525', 'Demographics of Venezuela')),
          M(916.445, 1941, 'published', CT, *VA, 3.851, 1941, 'census', CT, *CEN(1941, '3,850,771', 'Demographics of Venezuela')),
          M(916.445, 1946, 'published', CT, *VA, 4.7, 1946, 'estimate', PB, *GM(1946, '4.70')),
          M(916.445, 1950, 'published', CT, *VA, 5.035, 1950, 'census', CT, *CEN(1950, '5,034,838', 'Demographics of Venezuela')),
          M(916.445, 1958, 'published', CT, *VA, 7.56, 1958, 'estimate', PB, *GM(1958, '7.56')),
          M(916.445, 1971, 'published', CT, *VA, 10.722, 1971, 'census', CT, *CEN(1971, '10,721,522', 'Demographics of Venezuela')),
          M(916.445, 1990, 'published', CT, *VA, 18.105, 1990, 'census', CT, *CEN(1990, '18,105,265', 'Demographics of Venezuela')),
          M(916.445, 2001, 'published', CT, *VA, 23.233, 2001, 'census', CT, *CEN(2001, '23,232,553', 'Demographics of Venezuela')),
          M(916.445, 2021, 'published', CT, *VA, 28.238, 2021, 'published', CT, 'the estimate for 2021, 28,237,826 (enwiki "Demographics of Venezuela"), after the emigration',
            '2021年估计28,237,826（英文维基“Demographics of Venezuela”），移民潮之后'),
          M(916.445, 2026, 'published', CT, *VA, 28.517, 2026, 'estimate', PB, 'the estimate for 2025, 28,516,896 (enwiki "Demographics of Venezuela"), carried to 2026; enwiki "Venezuela" gives 31.8 '
            'million', '2025年估计28,516,896（英文维基“Demographics of Venezuela”）沿用至2026年；英文维基“Venezuela”作31.8百万')]}
POP_OUT = set()   # every population year inside its phase (V26)
NAMES_ = {UPNG: 'UPNG', CUN: 'CUN', GCO: 'GCO', VEN: 'VEN'}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e, (sid, s, e, ay)
        assert s <= py <= e or (NAMES_.get(pid_), py) in POP_OUT, (sid, s, e, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        psrc = X2(SRC[pid_], XIN) if pm == 'estimate' and pid_ in (VE1, VE2, VE3, VEN) else SRC[pid_]
        MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh)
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
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
NV, CV = X2(SRC[UPNG], NGW), X2(SRC[VE1], VZW)
# the independence era
ev('Act of Federation of the United Provinces of New Granada', '新格拉纳达联合省《联邦法案》', 'evt.constitution', 1811, 1811, [(UPNG, 'party', ST_)],
   'The Congress of the provinces signed the Act of Federation on 27 November 1811, a confederation in which each province kept its own constitution and government; '
   'Cundinamarca refused to join.', '诸省国会于1811年11月27日签署《联邦法案》，组成各省自保宪法与政府之邦联；昆迪纳马卡拒绝加入。', NV)
ev('Venezuelan Declaration of Independence', '委内瑞拉独立宣言', 'evt.independence', 1811, 1811, [(VE1, 'party', ST_), (CAS, 'affected', '')],
   'The Congress of the Venezuelan provinces declared independence on 5 July 1811, the first Spanish American colony to do so; the federal constitution followed on 21 December.',
   '委内瑞拉诸省国会于1811年7月5日宣布独立，为西属美洲殖民地之首；12月21日颁布联邦宪法。', CV, wikidata='Q3382350')
ev('1812 Caracas earthquake', '1812年加拉加斯地震', 'evt.natural_disaster', 1812, 1812, [(VE1, 'affected', '')],
   'The earthquake of 26 March 1812 destroyed Caracas and other republican towns, killing perhaps 15,000–20,000; the clergy presented it as divine punishment and royalist '
   'support grew.', '1812年3月26日地震摧毁加拉加斯及其他共和派城镇，死者或达一万五千至两万；教士称之为天谴，保王派声势渐长。', CV, wikidata='Q3646645')
ev('Capitulation of San Mateo', '圣马特奥投降', 'evt.treaty', 1812, 1812, [(VE1, 'party', EN_), (CAS, 'party', '')],
   'Miranda capitulated to Monteverde on 25 July 1812, ending the First Republic; he was handed over to the Spanish and died in prison at Cádiz (1816).',
   '米兰达于1812年7月25日向蒙特韦德投降，第一共和国终结；其被交予西班牙人，1816年死于加的斯狱中。', CV)
ev('Battle of San Victorino', '圣维克托里诺之战', 'evt.battle', 1813, 1813, [(CUN, 'party', ''), (UPNG, 'party', '')],
   'Nariño\'s Cundinamarca defeated the federal army besieging Bogotá on 9 January 1813, after its defeat at Ventaquemada (2 December 1812).',
   '纳里尼奥之昆迪纳马卡于1813年1月9日击败围攻波哥大之联邦军，此前曾于文塔克马达战败（1812年12月2日）。', CUSRC)
ev('Admirable Campaign', '可敬的战役', 'evt.war', 1813, 1813, [(VE2, 'party', ST_), (UPNG, 'party', ''), (CAS, 'party', '')],
   'With an army authorised by the Congress of the United Provinces, Bolívar marched from Cúcuta (May 1813) through the Venezuelan Andes and entered Caracas on 6–7 August '
   '1813, proclaiming the War to the Death on the way.', '玻利瓦尔率联合省国会授权之军队自库库塔出发（1813年5月），穿越委内瑞拉安第斯山，于1813年8月6—7日进入加拉加斯，途中宣布“殊死战”。',
   X2(CV, NV), wikidata='Q8940')
ev('Independence of Cundinamarca', '昆迪纳马卡独立', 'evt.independence', 1813, 1813, [(CUN, 'party', ST_), (CAS, 'affected', '')],
   'The electoral college of Cundinamarca abolished the monarchy and declared absolute independence from Spain (16–19 July 1813), after naming Nariño dictator for life.',
   '昆迪纳马卡选举团于任命纳里尼奥为终身独裁者后，废除君主制并宣布脱离西班牙完全独立（1813年7月16—19日）。', CUSRC)
ev('Second Battle of La Puerta', '第二次拉普埃尔塔之战', 'evt.battle', 1814, 1814, [(VE2, 'party', ''), (CAS, 'party', '')],
   'Boves\'s royalist llaneros routed Bolívar and Mariño on 15 June 1814; Caracas was evacuated in July and its people fled east.', '1814年6月15日博韦斯之保王党平原骑兵击溃玻利瓦尔与马里尼奥；'
   '7月撤离加拉加斯，居民东逃。', CV, wikidata='Q2889067')
ev('Battle of Urica', '乌里卡之战', 'evt.battle', 1814, 1814, [(VE2, 'party', EN_), (CAS, 'party', '')],
   'The last republican army was destroyed at Urica on 5 December 1814, Boves himself being killed; Maturín fell on 11 December, ending the Second Republic.',
   '1814年12月5日最后之共和军于乌里卡覆灭，博韦斯本人阵亡；12月11日马图林陷落，第二共和国终结。', CV, wikidata='Q5723109')
ev('Capture of Bogotá (1814)', '攻占波哥大（1814年）', 'evt.siege', 1814, 1814, [(CUN, 'party', EN_), (UPNG, 'party', '')],
   'Bolívar, commanding the army of the United Provinces, besieged and took Bogotá (10–12 December 1814), forcing Cundinamarca into the union.', '玻利瓦尔统率联合省军队围攻并攻占波哥大'
   '（1814年12月10—12日），迫使昆迪纳马卡加入联合。', X2(CUSRC, NGW))
ev('Spanish reconquest of New Granada', '西班牙再征服新格拉纳达', 'evt.invasion', 1815, 1816, [(UPNG, 'party', EN_), (CAS, 'party', '')],
   'Morillo\'s expeditionary army besieged and took Cartagena (August–December 1815) and entered Bogotá (6 May 1816); the patriot leaders were executed in the "regime of '
   'terror" (1816–1819).', '莫里略之远征军围攻并攻占卡塔赫纳（1815年8—12月），进入波哥大（1816年5月6日）；爱国领袖于“恐怖统治”（1816—1819年）中被处决。', NV, wikidata='Q8961')
ev('Guayana campaign', '圭亚那战役', 'evt.war', 1816, 1817, [(VE3, 'party', ST_), (CAS, 'party', '')],
   'Piar and Bolívar took the province of Guayana, winning at San Félix (11 April 1817) and taking Angostura (17 July 1817), which became the republic\'s capital.',
   '皮亚尔与玻利瓦尔夺取圭亚那省，于圣费利克斯获胜（1817年4月11日）并攻占安戈斯图拉（1817年7月17日），以之为共和国首都。', CV, wikidata='Q2935368')
ev('Congress of Angostura', '安戈斯图拉国会', 'evt.congress', 1819, 1819, [(VE3, 'party', ''), (GCO, 'party', ST_)],
   'The congress opened on 15 February 1819 with Bolívar\'s address, elected him president, adopted a constitution for Venezuela and on 17 December 1819 passed the Fundamental '
   'Law creating the Republic of Colombia.', '国会于1819年2月15日以玻利瓦尔之演说开幕，选其为总统，通过委内瑞拉宪法，并于1819年12月17日通过创建哥伦比亚共和国之《根本法》。', X2(CV, GCW),
   wikidata='Q847056')
ev('Battle of Boyacá', '博亚卡之战', 'evt.battle', 1819, 1819, [(VE3, 'party', ''), (CAS, 'party', '')],
   'Bolívar\'s army, after crossing the Andes, defeated the royalists at the Boyacá bridge on 7 August 1819; the viceroy fled and Bogotá was taken on 10 August.',
   '玻利瓦尔之军翻越安第斯山后，于1819年8月7日在博亚卡桥击败保王军；总督出逃，8月10日攻占波哥大。', X2(CV, GCW), wikidata='Q1150410')
ev('Battle of Carabobo', '卡拉沃沃之战', 'evt.battle', 1821, 1821, [(GCO, 'party', ''), (CAS, 'party', '')],
   'Bolívar defeated La Torre at Carabobo on 24 June 1821, securing Venezuela except Puerto Cabello (surrendered November 1823).', '1821年6月24日玻利瓦尔于卡拉沃沃击败拉托雷，'
   '除卡贝略港（1823年11月投降）外确保委内瑞拉。', GCW, wikidata='Q388210')
ev('Colombian Constitution of 1821', '1821年哥伦比亚宪法', 'evt.constitution', 1821, 1821, [(GCO, 'party', '')],
   'The Congress of Cúcuta adopted the constitution of 30 August 1821, a unitary, centralist republic with Bogotá as capital, and elected Bolívar and Santander.',
   '库库塔国会通过1821年8月30日宪法，建立以波哥大为首都之单一集权共和国，并选出玻利瓦尔与桑坦德。', GCW, wikidata='Q224714')
ev('Convention of Ocaña', '奥卡尼亚制宪会议', 'evt.congress', 1828, 1828, [(GCO, 'party', PH_)],
   'The convention to revise the constitution (April–June 1828) broke up between Bolívar\'s and Santander\'s supporters; Bolívar assumed dictatorial powers by the Organic Decree '
   'of 27 August 1828.', '修宪会议（1828年4—6月）因玻利瓦尔派与桑坦德派对立而解散；玻利瓦尔依1828年8月27日《组织法令》取得独裁权。', GCW, wikidata='Q2893195')
ev('Dissolution of Gran Colombia', '大哥伦比亚解体', 'evt.partition', 1830, 1831, [(GCO, 'party', EN_), (VEN, 'party', ST_), (ECU, 'party', ''), (COL, 'party', ST_)],
   'Venezuela under Páez (1830) and Ecuador under Flores (May 1830) seceded; after Bolívar\'s death and Urdaneta\'s fall, the central departments formed the State of New '
   'Granada (21 November 1831).', '委内瑞拉（1830年，派斯）与厄瓜多尔（1830年5月，弗洛雷斯）分离；玻利瓦尔去世、乌达内塔倒台后，中部各省组成新格拉纳达国（1831年11月21日）。',
   X2(GCW, SRC[COL], SRC[VEN]), wikidata='Q5808489')
ev('Admirable Congress', '“可敬的国会”', 'evt.constitution', 1830, 1830, [(GCO, 'party', PH_)],
   'The constituent congress (January–May 1830) adopted the constitution of 1830, accepted Bolívar\'s resignation and elected Joaquín Mosquera president.', '制宪国会（1830年1—5月）'
   '通过1830年宪法，接受玻利瓦尔辞职并选华金·莫斯克拉为总统。', GCW)
# Colombia
ev('War of the Supremes', '最高者战争', 'evt.civil_war', 1839, 1842, [(COL, 'party', '')],
   'Regional caudillos styling themselves "supreme chiefs" rose against Márquez\'s government (1839–1842) and were defeated by Herrán and Mosquera.', '自称“最高首领”之地方考迪罗'
   '起兵反抗马克斯政府（1839—1842年），为埃兰与莫斯克拉所败。', SRC[COL], wikidata='Q3071310')
ev('Colombian Civil War of 1854', '1854年哥伦比亚内战', 'evt.civil_war', 1854, 1854, [(COL, 'party', '')],
   'General Melo overthrew Obando (17 April 1854); the constitutionalist Liberals and Conservatives united against him and retook Bogotá on 4 December 1854.', '梅洛将军推翻奥班多'
   '（1854年4月17日）；宪政派自由党与保守党联合反之，于1854年12月4日收复波哥大。', SRC[COL], wikidata='Q3118955')
ev('Colombian Civil War (1860–1862)', '1860—1862年哥伦比亚内战', 'evt.civil_war', 1860, 1862, [(COL, 'party', PH_)],
   'Mosquera, governor of Cauca, rebelled against the Granadine Confederation (8 May 1860), took Bogotá (18 July 1861) and defeated its last forces by 1862.', '考卡州长莫斯克拉起兵反'
   '格拉纳达邦联（1860年5月8日），攻占波哥大（1861年7月18日），至1862年击败其残余力量。', SRC[COL], wikidata='Q3067868')
ev('Constitution of Rionegro', '里奥内格罗宪法', 'evt.constitution', 1863, 1863, [(COL, 'party', PH_)],
   'The Liberal convention of Rionegro adopted the constitution of 8 May 1863, creating the United States of Colombia of nine sovereign states with two-year presidencies.',
   '里奥内格罗自由派制宪会议通过1863年5月8日宪法，建立由九个主权州组成、总统任期两年之哥伦比亚合众国。', SRC[COL])
ev('Colombian Civil War (1884–1885)', '1884—1885年哥伦比亚内战', 'evt.civil_war', 1884, 1885, [(COL, 'party', '')],
   'The Radical Liberals rose against Núñez; their defeat at La Humareda (17 June 1885) let Núñez declare the constitution of Rionegro void.', '激进自由派起兵反努涅斯；其于拉乌马雷达战败'
   '（1885年6月17日）后，努涅斯宣布里奥内格罗宪法无效。', SRC[COL], wikidata='Q3118957')
ev('Colombian Constitution of 1886', '1886年哥伦比亚宪法', 'evt.constitution', 1886, 1886, [(COL, 'party', PH_)],
   'The council of delegates adopted the constitution of 5 August 1886, a centralist Republic of Colombia with a six-year presidency and Catholicism as the religion of the '
   'nation; it lasted, amended, to 1991.', '代表会议通过1886年8月5日宪法，建立总统任期六年、以天主教为国家宗教之集权哥伦比亚共和国；经修订沿用至1991年。', SRC[COL], wikidata='Q2995129')
ev('Thousand Days\' War', '千日战争', 'evt.civil_war', 1899, 1902, [(COL, 'party', '')],
   'The Liberals rose against the National Party government (17 October 1899 – 21 November 1902); between 100,000 and 180,000 died.', '自由党起兵反抗国民党政府（1899年10月17日—'
   '1902年11月21日）；死者十万至十八万。', SRC[COL], wikidata='Q43378')
ev('Secession of Panama from Colombia', '巴拿马脱离哥伦比亚', 'evt.independence', 1903, 1903, [(COL, 'affected', ''), (PAN, 'party', ST_), (USA, 'party', '')],
   'With US backing, the department of Panama declared independence on 3 November 1903; Colombia recognised it by the Thomson–Urrutia Treaty (1921–1922).', '在美国支持下，'
   '巴拿马省于1903年11月3日宣布独立；哥伦比亚依汤姆森—乌鲁蒂亚条约（1921—1922年）承认之。', SRC[COL], wikidata='Q3089201')
ev('Colombia–Peru War', '哥伦比亚—秘鲁战争', 'evt.war', 1932, 1933, [(COL, 'party', '')],
   'Peruvian irregulars seized Leticia (September 1932); after fighting on the Putumayo the League of Nations brokered the return of Leticia to Colombia (1933–1934).',
   '秘鲁非正规军夺取莱蒂西亚（1932年9月）；普图马约河之战后，国际联盟斡旋使莱蒂西亚归还哥伦比亚（1933—1934年）。', SRC[COL], wikidata='Q1536533')
ev('Bogotazo', '波哥大事件', 'evt.revolt', 1948, 1948, [(COL, 'party', '')],
   'The murder of the Liberal leader Jorge Eliécer Gaitán on 9 April 1948 set off riots that destroyed central Bogotá and opened La Violencia.', '1948年4月9日自由党领袖豪尔赫·埃列塞尔·盖坦遇刺，'
   '引发摧毁波哥大市中心之骚乱，开启“暴力时期”。', SRC[COL], wikidata='Q2327438')
ev('La Violencia', '暴力时期', 'evt.civil_war', 1948, 1958, [(COL, 'party', '')],
   'Partisan war between Liberals and Conservatives in the countryside (1948–1958) killed some 200,000 people.', '自由党与保守党在乡间之党派战争（1948—1958年），死者约二十万。', SRC[COL],
   wikidata='Q185407')
ev('1953 Colombian coup d\'état', '1953年哥伦比亚政变', 'evt.coup', 1953, 1953, [(COL, 'party', PH_)],
   'General Rojas Pinilla, commander of the armed forces, took power bloodlessly on 13 June 1953 from Laureano Gómez and his acting president Urdaneta.', '武装部队司令罗哈斯·皮尼利亚将军于'
   '1953年6月13日自劳雷亚诺·戈麦斯及其代理总统乌达内塔手中不流血夺权。', SRC[COL], wikidata='Q5147882')
ev('National Front (Colombia)', '国民阵线（哥伦比亚）', 'evt.reform', 1958, 1974, [(COL, 'party', PH_)],
   'Under the pacts of Benidorm and Sitges, approved by the plebiscite of 1 December 1957, Liberals and Conservatives alternated in the presidency and shared all offices (1958–1974).',
   '依贝尼多姆与锡切斯协定（经1957年12月1日公投批准），自由党与保守党轮流执掌总统职位并分享一切官职（1958—1974年）。', SRC[COL], wikidata='Q268566')
ev('Colombian conflict', '哥伦比亚武装冲突', 'evt.civil_war', 1964, '', [(COL, 'party', '')],
   'The internal armed conflict among the state, the FARC, the ELN and other guerrillas, paramilitaries and drug cartels, from 1964; the FARC demobilised after 2016, other groups fight on.',
   '国家、哥伦比亚革命武装力量、民族解放军等游击队、准军事组织与贩毒集团之间之国内武装冲突，始于1964年；2016年后革命武装力量复员，其他团体仍在作战。', SRC[COL], wikidata='Q169072', end_precision='')
ev('Palace of Justice siege', '司法宫围攻事件', 'evt.siege', 1985, 1985, [(COL, 'party', '')],
   'The M-19 seized the Palace of Justice in Bogotá on 6 November 1985; the army\'s assault left about a hundred dead, among them half the Supreme Court.', '4月19日运动于1985年11月6日占领'
   '波哥大司法宫；军队强攻致约百人死亡，其中有最高法院半数法官。', SRC[COL], wikidata='Q829836')
ev('Colombian Constitution of 1991', '1991年哥伦比亚宪法', 'evt.constitution', 1991, 1991, [(COL, 'party', PH_)],
   'The constituent assembly elected in 1990 adopted the constitution of 4 July 1991, with the Constitutional Court, the tutela and recognition of a multi-ethnic nation.',
   '1990年选出之制宪大会通过1991年7月4日宪法，设宪法法院与权利保护令，并承认多民族国家。', SRC[COL], wikidata='Q2837647')
ev('Colombian peace process', '哥伦比亚和平进程', 'evt.treaty', 2012, 2016, [(COL, 'party', '')],
   'Santos\'s government negotiated with the FARC in Havana (2012–2016); after the referendum of 2 October 2016 rejected the first text, a revised agreement was signed on 24 '
   'November 2016.', '桑托斯政府与哥伦比亚革命武装力量在哈瓦那谈判（2012—2016年）；2016年10月2日公投否决初稿后，修订协议于2016年11月24日签署。', SRC[COL], wikidata='Q5858325')
ev('2026 Colombian presidential election', '2026年哥伦比亚总统选举', 'evt.election', 2026, 2026, [(COL, 'party', '')],
   'Abelardo de la Espriella of Defenders of the Homeland won the run-off of 21 June 2026 with 49.7% against Iván Cepeda (48.7%) and took office on 7 August 2026.',
   '祖国捍卫者之阿韦拉多·德拉埃斯普列利亚于2026年6月21日决选中以49.7%对伊万·塞佩达（48.7%）获胜，2026年8月7日就职。', SRC[COL], wikidata='Q112183465')
# Venezuela
ev('Revolution of the Reforms', '改革革命', 'evt.revolt', 1835, 1836, [(VEN, 'party', '')],
   'Officers led by Mariño deposed President Vargas (8 July 1835); Páez restored him in August and the last rebels surrendered on 1 March 1836.', '马里尼奥率军官推翻巴尔加斯总统'
   '（1835年7月8日）；派斯于8月恢复其职，最后之叛军于1836年3月1日投降。', SRC[VEN], wikidata='Q6107209')
ev('Assault on the Venezuelan Congress (1848)', '1848年冲击委内瑞拉国会事件', 'evt.coup', 1848, 1848, [(VEN, 'party', '')],
   'José Tadeo Monagas\'s supporters attacked the Conservative Congress, which was preparing to impeach him (24 January 1848); Páez\'s rising failed and the Monagas brothers '
   'ruled to 1858.', '何塞·塔德奥·莫纳加斯之支持者冲击正准备弹劾他之保守派国会（1848年1月24日）；派斯起兵失败，莫纳加斯兄弟执政至1858年。', SRC[VEN])
ev('March Revolution (Venezuela)', '三月革命（委内瑞拉）', 'evt.revolution', 1858, 1858, [(VEN, 'party', PH_)],
   'Liberals and Conservatives united behind Julián Castro forced José Tadeo Monagas to resign (15 March 1858).', '自由党与保守党联合拥立胡利安·卡斯特罗，迫使何塞·塔德奥·莫纳加斯辞职'
   '（1858年3月15日）。', SRC[VEN], wikidata='Q5484545')
ev('Federal War', '联邦战争', 'evt.civil_war', 1859, 1863, [(VEN, 'party', '')],
   'The Federalist Liberals of Zamora and Falcón fought the Conservative governments (1859–1863); perhaps 100,000 or more died.', '萨莫拉与法尔孔之联邦派自由党与保守派政府交战'
   '（1859—1863年）；死者或逾十万。', SRC[VEN], wikidata='Q1479636')
ev('Treaty of Coche', '科切条约', 'evt.treaty', 1863, 1863, [(VEN, 'party', PH_)],
   'The agreement of 24 April 1863 between Páez\'s government and the Federalists ended the Federal War and handed power to Falcón.', '1863年4月24日派斯政府与联邦派之协议结束联邦战争，'
   '将权力移交法尔孔。', SRC[VEN], wikidata='Q6151933')
ev('Blue Revolution (Venezuela)', '蓝色革命（委内瑞拉）', 'evt.revolution', 1867, 1868, [(VEN, 'party', '')],
   'An alliance of Conservatives and dissident Liberals under José Tadeo Monagas overthrew Falcón\'s government and took Caracas (June 1868).', '何塞·塔德奥·莫纳加斯领导之保守派与'
   '异议自由派联盟推翻法尔孔政府并攻占加拉加斯（1868年6月）。', SRC[VEN], wikidata='Q4929666')
ev('April Revolution (Venezuela)', '四月革命（委内瑞拉）', 'evt.revolution', 1870, 1870, [(VEN, 'party', PH_)],
   'Guzmán Blanco\'s Liberals took Caracas on 27 April 1870, beginning his eighteen years of dominance.', '古斯曼·布兰科之自由派于1870年4月27日攻占加拉加斯，开启其十八年之支配。',
   SRC[VEN], wikidata='Q28663968')
ev('Legalist Revolution', '合法主义革命', 'evt.revolution', 1892, 1892, [(VEN, 'party', '')],
   'Crespo rose against Andueza Palacio\'s attempt to extend his term (March–October 1892) and entered Caracas on 6–7 October 1892.', '克雷斯波起兵反对安杜埃萨·帕拉西奥谋求延任'
   '（1892年3—10月），于1892年10月6—7日进入加拉加斯。', SRC[VEN], wikidata='Q5676916')
ev('Restorative Liberal Revolution', '复兴自由革命', 'evt.revolution', 1899, 1899, [(VEN, 'party', PH_)],
   'Cipriano Castro marched from Táchira with the Andeans (May–October 1899) and took power in Caracas (23 October 1899), beginning the Andean rule to 1945.', '西普里亚诺·卡斯特罗率安第斯人'
   '自塔奇拉进军（1899年5—10月），于加拉加斯夺权（1899年10月23日），开启延续至1945年之安第斯人统治。', SRC[VEN], wikidata='Q3727804')
ev('Venezuelan crisis of 1902–1903', '1902—1903年委内瑞拉危机', 'evt.siege', 1902, 1903, [(VEN, 'party', '')],
   'Britain, Germany and Italy blockaded Venezuela over unpaid debts and damages (December 1902 – February 1903); the Hague tribunal later favoured the blockading powers.',
   '英、德、意因未付债务与损害赔偿封锁委内瑞拉（1902年12月—1903年2月）；海牙仲裁庭后裁定有利于封锁国。', SRC[VEN], wikidata='Q481367')
ev('1908 Venezuelan coup d\'état', '1908年委内瑞拉政变', 'evt.coup', 1908, 1908, [(VEN, 'party', '')],
   'Vice-President Gómez took power on 19 December 1908 while Castro was in Europe for medical treatment, and ruled until his death in 1935.', '副总统戈麦斯趁卡斯特罗赴欧就医，于1908年12月19日'
   '夺权，统治至1935年去世。', SRC[VEN], wikidata='Q5882499')
ev('Generation of 1928', '1928年一代', 'evt.revolt', 1928, 1928, [(VEN, 'party', '')],
   'Students of the Central University protested against Gómez in February 1928 and joined a failed military rising in April; many, Betancourt among them, went into exile.',
   '中央大学学生于1928年2月抗议戈麦斯，4月参与失败之兵变；多人流亡，贝坦科尔特亦在其中。', SRC[VEN], wikidata='Q5532595')
ev('1945 Venezuelan coup d\'état', '1945年委内瑞拉政变', 'evt.coup', 1945, 1945, [(VEN, 'party', PH_)],
   'Young officers and Democratic Action overthrew Medina Angarita on 18 October 1945 and formed the Revolutionary Government Junta under Betancourt.', '青年军官与民主行动党于1945年10月18日'
   '推翻梅迪纳·安加里塔，组成贝坦科尔特主持之革命政府委员会。', SRC[VEN], wikidata='Q4565608')
ev('1948 Venezuelan coup d\'état', '1948年委内瑞拉政变', 'evt.coup', 1948, 1948, [(VEN, 'party', PH_)],
   'Delgado Chalbaud, Pérez Jiménez and Llovera Páez overthrew the elected president Gallegos on 24 November 1948.', '德尔加多·查尔包德、佩雷斯·希门内斯与略韦拉·派斯于1948年11月24日推翻'
   '民选总统加列戈斯。', SRC[VEN], wikidata='Q4566363')
ev('1958 Venezuelan coup d\'état', '1958年委内瑞拉政变', 'evt.coup', 1958, 1958, [(VEN, 'party', PH_)],
   'After a general strike and a navy and air force rising, Pérez Jiménez fled on 23 January 1958 and a Government Junta under Admiral Larrazábal took power.', '总罢工与海空军起事后，'
   '佩雷斯·希门内斯于1958年1月23日出逃，拉腊萨瓦尔海军少将主持之政府委员会掌权。', SRC[VEN], wikidata='Q3798246')
ev('Puntofijo Pact', '蓬托菲霍协定', 'evt.treaty', 1958, 1958, [(VEN, 'party', '')],
   'Democratic Action, COPEI and the URD agreed on 31 October 1958 to respect the elections and share power, excluding the Communists; it shaped Venezuelan democracy to 1998.',
   '民主行动党、基督教社会党与民主共和联盟于1958年10月31日约定尊重选举结果并分享权力，排除共产党；此协定塑造委内瑞拉民主至1998年。', SRC[VEN], wikidata='Q1720550')
ev('Caracazo', '加拉加斯暴动', 'evt.revolt', 1989, 1989, [(VEN, 'party', PH_)],
   'Riots against the austerity programme began on 27 February 1989; the security forces killed hundreds, perhaps thousands.', '1989年2月27日爆发反紧缩计划之骚乱；安全部队杀死数百人，或达数千。',
   SRC[VEN], wikidata='Q1035320')
ev('February 1992 Venezuelan coup attempt', '1992年2月委内瑞拉政变未遂', 'evt.coup', 1992, 1992, [(VEN, 'party', '')],
   'Lieutenant Colonel Hugo Chávez\'s Bolivarian officers tried to overthrow Pérez on 4 February 1992 and failed; a second attempt followed in November.', '查韦斯中校之玻利瓦尔派军官于'
   '1992年2月4日试图推翻佩雷斯，未果；11月再有一次。', SRC[VEN], wikidata='Q73101291')
ev('Constitution of Venezuela', '委内瑞拉宪法', 'evt.constitution', 1999, 1999, [(VEN, 'party', PH_)],
   'The Constituent Assembly elected in July 1999 drafted the constitution of the Bolivarian Republic, approved by referendum on 15 December 1999.', '1999年7月选出之制宪大会起草玻利瓦尔共和国宪法，'
   '经1999年12月15日公投通过。', SRC[VEN], wikidata='Q891364')
ev('2002 Venezuelan coup attempt', '2002年委内瑞拉政变未遂', 'evt.coup', 2002, 2002, [(VEN, 'party', '')],
   'Chávez was removed on 11 April 2002 and Pedro Carmona installed, but the army restored him after 47 hours (14 April).', '查韦斯于2002年4月11日被罢黜，佩德罗·卡尔莫纳上台，'
   '四十七小时后（4月14日）军队使其复位。', SRC[VEN], wikidata='Q8807')
ev('2017 Venezuelan Constituent Assembly election', '2017年委内瑞拉制宪大会选举', 'evt.election', 2017, 2017, [(VEN, 'party', '')],
   'A Constituent Assembly chosen on 30 July 2017 without the opposition took over the powers of the opposition-led National Assembly.', '2017年7月30日在反对派缺席下选出之制宪大会'
   '接管反对派主导之国民议会之权力。', SRC[VEN], wikidata='Q30044434')
ev('Venezuelan presidential crisis', '委内瑞拉总统危机', 'evt.succession', 2019, 2023, [(VEN, 'party', '')],
   'The National Assembly declared Maduro\'s second term illegitimate and its president Juan Guaidó acting president (23 January 2019), recognised by some fifty states, until the '
   'interim government was dissolved (January 2023).', '国民议会宣布马杜罗第二任期不合法，并以议长胡安·瓜伊多为代总统（2019年1月23日），获约五十国承认，至临时政府解散（2023年1月）。',
   SRC[VEN], wikidata='Q60569233')
ev('2026 United States intervention in Venezuela', '2026年美国干预委内瑞拉', 'evt.invasion', 2026, 2026, [(VEN, 'party', PH_), (USA, 'party', '')],
   'US forces struck Venezuela and captured Maduro and his wife on 3 January 2026; the Supreme Court made Vice-President Delcy Rodríguez acting president, and the United States '
   'recognised her government in March 2026.', '美军于2026年1月3日打击委内瑞拉并俘获马杜罗夫妇；最高法院以副总统德尔西·罗德里格斯为代总统，美国于2026年3月承认其政府。',
   X2(SRC[VEN], XIN), wikidata='Q137671016')

# ------------------------------------------------------------------ 9. records (exclusions.csv): R2 a (C017), R4 a (C027)
XS = []
XS.append(d.add_exclusion(name_en='Wayuu of the Guajira (to the 1900s)', name_zh='瓜希拉之瓦尤人（至20世纪）', start=1600, end=1900, start_precision=CA, end_precision=CA,
    region_id=REG, outcome='non_polity', related_polity_id=COL, source=X2(W, COW, XIN),
    reason_en='Recorded under R2 a (S345 C017; standards v1.64: frontier peoples need a common ruler or standing government). The Wayuu of the Guajira peninsula were never '
              'subjugated by Spain, rose in 1701, 1727, 1741, 1757, 1761 and 1768–1769, armed themselves through Dutch and British smugglers, and Spain made truces with '
              'particular chiefs; but they lived in matrilineal clans without a common ruler, council or government acting for all of them (enwiki "Wayuu people"), so '
              'they are not a polity (I1, the Oceania reading of S147 R1 a). Under R2 b they would be tested on whether the colony treated with them as a unit (S348)',
    reason_zh='依R2 a记录（S345 C017；标准v1.64：边疆民族须有共同统治者或常设政府）。瓜希拉半岛之瓦尤人从未为西班牙征服，于1701、1727、1741、1757、1761与1768—1769年起事，'
              '经荷兰与英国走私者取得武器，西班牙与个别酋长订立休战；然其生活于母系氏族，无为全体行事之共同统治者、议事会或政府（英文维基“Wayuu people”），故非政体'
              '（I1，S147 R1 a之大洋洲解读）。依R2 b，将以殖民地是否视其为一个整体与之交涉加以检验（S348）'))
XS.append(d.add_exclusion(name_en='Provincial states of New Granada and the provinces of Venezuela in the independence unions (1810–1816)',
    name_zh='独立联合中之新格拉纳达省邦与委内瑞拉诸省（1810—1816年）', start=1810, end=1816, start_precision=XA, end_precision=XA, region_id=REG, outcome='i5_v3',
    related_polity_id=UPNG, source=X2(W, NGW, WSC, WSV),
    reason_en='Recorded under R4 a (S345 C027; standards v1.64: the provinces of the independence unions are members). Cartagena (independent 11 November 1811, a state from 20 '
              'January 1812, in the union by the Act of Federation and from 4 October 1812, WorldStatesmen), Antioquia (a state from 1811, rejoined 1812–1813), Tunja, '
              'Socorro, Pamplona, Neiva, Mariquita, Popayán and Casanare had their own juntas, constitutions and presidents but sat in the Congress of the United Provinces '
              '(P00937), whose wars on the royalists and on Cundinamarca were the union\'s, and whose quarrels with it (Cartagena against Bolívar, 1815) were civil wars '
              'within it (I5 V3, as the Swiss cantons, S230 R4 a); the provinces of the American Confederation of Venezuela (P00938) likewise. Cundinamarca, which stayed '
              'outside every union, is P02419. Under R4 b each would be tested singly on V1–V3 (Cartagena expected to pass for 1811–1815) (S348)',
    reason_zh='依R4 a记录（S345 C027；标准v1.64：独立联合之诸省为成员）。卡塔赫纳（1811年11月11日独立，1812年1月20日起为国，依《联邦法案》并自1812年10月4日起属联合，WorldStatesmen）、'
              '安蒂奥基亚（1811年起为国，1812—1813年重新加入）、通哈、索科罗、潘普洛纳、内瓦、马里基塔、波帕扬与卡萨纳雷各有洪他、宪法与总统，然皆列席联合省国会（P00937），'
              '其对保王派与昆迪纳马卡之战为联合之战，其与联合之争执（1815年卡塔赫纳对玻利瓦尔）为联合内之内战（I5 V3，同瑞士诸州，S230 R4 a）；委内瑞拉美洲邦联（P00938）之诸省亦然。'
              '留在一切联合之外之昆迪纳马卡为P02419。依R4 b，将逐一以V1—V3检验（卡塔赫纳预计1811—1815年通过）（S348）'))

# ------------------------------------------------------------------ 10. administrations (W10; S345 C013)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='New Kingdom of Granada (1538–1717)', name_zh='新格拉纳达王国（1538—1717年）', type='colony', start=1538, end=1717, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='COL', wikidata='Q2077264', source=X2(W, COW, WSC),
    note_en='W10 (S348; S345 X1523): the Spanish provinces of the interior from Jiménez de Quesada\'s conquest of the Muisca and the founding of Santa Fe de Bogotá (6 August '
            '1538; the zipazgo and zacazgo, P02414 and P02415), with Santa Marta (1525), Cartagena (1533) and Popayán; governors, then the Real Audiencia of Santa Fe (1549/1550) '
            'and its presidents, within the Viceroyalty of Peru (A0807), until the Viceroyalty of New Granada (27 May 1717). Counted with the Crown of Castile.',
    note_zh='W10（S348；S345 X1523）：自希门内斯·德克萨达征服穆伊斯卡人并建圣菲波哥大（1538年8月6日；兹帕辖区与扎克辖区，P02414与P02415）起之西班牙内地诸省，含圣玛尔塔（1525年）、'
            '卡塔赫纳（1533年）与波帕扬；先设总督，后设圣菲检审法院（1549/1550年）及其主席，属秘鲁总督辖区（A0807），至新格拉纳达总督辖区（1717年5月27日）止。计入卡斯蒂利亚王国。')
ADM(name_en='Viceroyalty of New Granada (1717–1819)', name_zh='新格拉纳达总督辖区（1717—1819年）', type='colony', start=1717, end=1819, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='COL;ECU;PAN', wikidata='Q8965', source=X2(W, COW, WSC),
    note_en='W10 (S348; S345 C013): the viceroyalty created on 27 May 1717, suspended 1723–1739 (back under Peru) and restored on 20 August 1739 with the audiencias of Santa Fe, '
            'Quito and Panama; Venezuela was detached in 1777 (A0826); the comunero revolt of 1781; deposed by the juntas of 1810, during which the United Provinces (P00937) '
            'and Cundinamarca (P02419) held the centre while Santa Marta, Panama, Popayán and Quito stayed royalist; restored by Morillo\'s reconquest (1816), until Boyacá '
            '(7 August 1819) and Gran Colombia (P00960); royalists held Cartagena to October 1821, Panama to November 1821 and Quito to 1822 (WorldStatesmen viceroys to 1822). '
            'Counted with the Crown of Castile.',
    note_zh='W10（S348；S345 C013）：1717年5月27日设立之总督辖区，1723—1739年中止（复归秘鲁），1739年8月20日恢复，辖圣菲、基多与巴拿马检审法院；1777年委内瑞拉析出（A0826）；1781年公社起义；'
            '1810年为诸洪他所黜，其间联合省（P00937）与昆迪纳马卡（P02419）据中部，圣玛尔塔、巴拿马、波帕扬与基多仍属保王派；经莫里略再征服（1816年）恢复，至博亚卡之战（1819年8月7日）与大哥伦比亚'
            '（P00960）止；保王派据卡塔赫纳至1821年10月、巴拿马至1821年11月、基多至1822年（WorldStatesmen所列总督至1822年）。计入卡斯蒂利亚王国。')
ADM(name_en='Province of Venezuela (1527–1777)', name_zh='委内瑞拉省（1527—1777年）', type='colony', start=1527, end=1777, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='VEN', wikidata='Q3408341', source=X2(W, COW, WSV),
    note_en='W10 (S348; S345 C013): the Spanish province from the founding of Coro by Juan de Ampíes (1527), granted to the Welser of Augsburg as Klein-Venedig (1528–1546), with '
            'Caracas as capital from 1577, under the audiencia of Santo Domingo, with New Andalusia (Cumaná), Margarita, Guayana and Maracaibo as neighbouring provinces; the '
            'Guipuzcoan Company\'s cacao monopoly (1728–1784), until the Captaincy General (8 September 1777). Counted with the Crown of Castile.',
    note_zh='W10（S348；S345 C013）：自胡安·德安皮耶斯建科罗（1527年）起之西班牙省，曾授予奥格斯堡韦尔泽家族为“小威尼斯”（1528—1546年），1577年起以加拉加斯为首府，属圣多明各检审法院，'
            '邻有新安达卢西亚（库马纳）、玛格丽塔、圭亚那与马拉开波诸省；吉普斯夸公司之可可专营（1728—1784年），至都督辖区（1777年9月8日）止。计入卡斯蒂利亚王国。')
ADM(name_en='Captaincy General of Venezuela (1777–1821)', name_zh='委内瑞拉都督辖区（1777—1821年）', type='colony', start=1777, end=1821, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='VEN', wikidata='Q10463', source=X2(W, COW, WSV),
    note_en='W10 (S348; S345 C013): the provinces of Venezuela, Cumaná, Guayana, Maracaibo, Margarita and Trinidad (to 1797) united under a captain general (8 September 1777) '
            'with an intendancy and the audiencia of Caracas (1786); deposed by the junta of 19 April 1810; royalist rule restored after each republic (1812–1813, 1814–1817), '
            'until Carabobo (24 June 1821) and Gran Colombia (P00960); Puerto Cabello held out to 8 November 1823 (WorldStatesmen: Morales "nominal" captain general to 1823). '
            'Counted with the Crown of Castile.',
    note_zh='W10（S348；S345 C013）：委内瑞拉、库马纳、圭亚那、马拉开波、玛格丽塔与特立尼达（至1797年）诸省统归都督（1777年9月8日），设监政署与加拉加斯检审法院（1786年）；1810年4月19日为洪他所黜；'
            '每一共和国覆亡后保王派统治恢复（1812—1813年、1814—1817年），至卡拉沃沃之战（1821年6月24日）与大哥伦比亚（P00960）止；卡贝略港坚持至1823年11月8日（WorldStatesmen：莫拉莱斯为“名义”都督至1823年）。'
            '计入卡斯蒂利亚王国。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (UPNG, 'New Granada', 'same', 'Q2249661', 'Layer 1811–1821 (1,341.0), running on through the reconquest; the polity ends 1816 (date_check: end +5)',
         '图层1811—1821年（1,341.0），延至再征服期间；本政体止于1816年（date_check：终止+5）'),
        (VE1, 'Republic of Venezuela', 'part', 'Q8935', 'Layer 1811–1814 (400.4) covers the First and Second Republics (P01433)', '图层1811—1814年（400.4）涵盖第一与第二共和国（P01433）'),
        (VE2, 'Republic of Venezuela', 'part', 'Q8950', 'Layer 1811–1814 (400.4) covers the First (P00938) and Second Republics', '图层1811—1814年（400.4）涵盖第一（P00938）与第二共和国'),
        (CUN, 'Cundinamarca', 'same', 'Q3591854', 'Layer 1814 only (223.3); the polity is 1813–1814 (date_check: start −1)', '图层仅1814年（223.3）；本政体为1813—1814年（date_check：起始−1）'),
        (GCO, 'Gran Colombia', 'same', 'Q199821', 'Layer 1822–1833 (4,322.8); the polity is 1819–1831 (date_check: start −3, end −2)', '图层1822—1833年（4,322.8）；本政体为1819—1831年'
         '（date_check：起始−3，终止−2）'),
        (COL, 'Republic of New Granada', 'part', 'Q739', 'Layer 1834–1858 (1,423.1), with Panama', '图层1834—1858年（1,423.1），含巴拿马'),
        (COL, 'United States of Colombia', 'part', 'Q739', 'Layer 1863–1865 (1,223.3)', '图层1863—1865年（1,223.3）'),
        (COL, 'Republic of Colombia', 'part', 'Q739', 'Layer 1866–2024 (1,223.3)', '图层1866—2024年（1,223.3）'),
        (VEN, 'Venezuela', 'same', 'Q717', 'Layer 1834–2024 (937.2); the polity is 1830– (date_check: start +4)', '图层1834—2024年（937.2）；本政体自1830年起（date_check：起始+4）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (UPNG, 1811, 1814, 'Flag of New Granada (1811-1814).svg', 'Flag of the United Provinces of New Granada', '新格拉纳达联合省旗', PB, 'The flag used by the United Provinces to 1814 (Commons '
         'file "1811-1814")', '联合省至1814年所用之旗（维基共享资源文件“1811-1814”）'),
        (UPNG, 1814, 1816, 'Flag of New Granada (1814-1816).svg', 'Flag of the United Provinces of New Granada', '新格拉纳达联合省旗', PB, 'The flag adopted by the Congress on 26 April 1814 '
         '(WorldStatesmen)', '国会于1814年4月26日采用之旗（WorldStatesmen）'),
        (VE1, 1811, 1812, 'Flag of the First Republic of Venezuela.svg', 'Flag of the First Republic of Venezuela', '委内瑞拉第一共和国国旗', CT, 'Miranda\'s yellow, blue and red tricolour of 1806, '
         'adopted by the Congress in 1811 with unequal stripes (enwiki "Flag of Venezuela")', '米兰达1806年之黄蓝红三色旗，1811年由国会采用，条纹不等宽（英文维基“Flag of Venezuela”）'),
        (VE2, 1813, 1814, 'Flag of the Second Republic of Venezuela.svg', 'Flag of the Second Republic of Venezuela', '委内瑞拉第二共和国国旗', PB, 'The flag of the Second Republic (Commons)',
         '第二共和国之旗（维基共享资源）'),
        (VE3, 1817, 1819, 'Bandera de la Tercera República de Venezuela, 1817-1819.svg', 'Flag of the Third Republic of Venezuela', '委内瑞拉第三共和国国旗', PB, 'The Angostura flag; Bolívar\'s '
         'decree of 20 November 1817 added an eighth star for Guayana (enwiki "Flag of Venezuela")', '安戈斯图拉旗；玻利瓦尔1817年11月20日之法令为圭亚那增添第八颗星（英文维基“Flag of Venezuela”）'),
        (GCO, 1819, 1820, 'Flag of Gran Colombia (1819–1820).svg', 'Flag of the Republic of Colombia', '哥伦比亚共和国国旗', PB, 'The first flag of the republic (Commons "1819–1820")',
         '共和国之首面国旗（维基共享资源“1819–1820”）'),
        (GCO, 1820, 1821, 'Flag of Gran Colombia (1820–1821).svg', 'Flag of the Republic of Colombia', '哥伦比亚共和国国旗', PB, 'The flag of 1820–1821 (Commons)', '1820—1821年之旗（维基共享资源）'),
        (GCO, 1821, 1831, 'Flag of Gran Colombia.svg', 'Flag of the Republic of Colombia', '哥伦比亚共和国国旗', CT, 'The yellow, blue and red tricolour with the arms, adopted by the Congress '
         'of Cúcuta (12 July 1821)', '饰国徽之黄蓝红三色旗，库库塔国会采用（1821年7月12日）'),
        (COL, 1831, 1834, 'Flag of New Granada (1830-1834).svg', 'Flag of New Granada', '新格拉纳达国旗', PB, 'The Gran Colombian flag as kept to 1834 (WorldStatesmen "1830 - 9 May 1834")',
         '沿用至1834年之大哥伦比亚旗（WorldStatesmen“1830 - 9 May 1834”）'),
        (COL, 1834, 1861, 'Flag of New Granada.svg', 'Flag of the Republic of New Granada', '新格拉纳达共和国国旗', CT, 'The colours of Gran Colombia, adopted by the Congress of New Granada on 9 May 1834 (enwiki "Flag of Colombia")',
         '大哥伦比亚之颜色，新格拉纳达国会于1834年5月9日采用（英文维基“Flag of Colombia”）'),
        (COL, 1861, '', 'Flag of Colombia.svg', 'Flag of Colombia', '哥伦比亚国旗', CT, 'Yellow (double width), blue and red, adopted 26 November 1861 (WorldStatesmen)', '黄（双倍宽）蓝红三色，1861年11月26日采用（WorldStatesmen）'),
        (VEN, 1830, 1836, 'Flag of Venezuela (1830-1836).svg', 'Flag of the State of Venezuela', '委内瑞拉国国旗', PB, 'The flag of 1830–1836 (Commons)', '1830—1836年之旗（维基共享资源）'),
        (VEN, 1836, 1859, 'Flag of Venezuela (1836–1859).svg', 'Flag of Venezuela', '委内瑞拉国旗', PB, 'The stripes made equal in 1836 (enwiki "Flag of Venezuela")', '1836年条纹改为等宽（英文维基“Flag of Venezuela”）'),
        (VEN, 1859, 1863, 'Flag of Venezuela (1859–1863).svg', 'Flag of Venezuela', '委内瑞拉国旗', PB, 'The flag of the March Revolution and the Federal War years (Commons)', '三月革命与联邦战争年代之旗（维基共享资源）'),
        (VEN, 1863, 1905, 'Flag of Venezuela (1863–1905).svg', 'Flag of the United States of Venezuela', '委内瑞拉合众国国旗', CT, 'The federal tricolour with seven stars (Commons)', '七星联邦三色旗（维基共享资源）'),
        (VEN, 1905, 1930, 'Flag of Venezuela (1905–1930).svg', 'Flag of the United States of Venezuela', '委内瑞拉合众国国旗', CT, 'The flag of 1905–1930 (Commons)', '1905—1930年之旗（维基共享资源）'),
        (VEN, 1930, 2006, 'Flag of Venezuela (1930–2006).svg', 'Flag of Venezuela', '委内瑞拉国旗', CT, 'Yellow, blue and red with an arc of seven stars; the arms added on the state flag from 17 February 1954 (enwiki)', '黄蓝红三色饰七星弧；1954年2月17日起国家旗加国徽（英文维基）'),
        (VEN, 2006, '', 'Flag of Venezuela.svg', 'Flag of Venezuela', '委内瑞拉国旗', CT, 'Eight stars from 2006, after Bolívar\'s decree of 1817 (enwiki)', '2006年起依玻利瓦尔1817年法令为八颗星（英文维基）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
WAR = g('D', 'Trade and plantations ruined by war.', '贸易与种植园毁于战争。')
WEAKMIL = g('D', 'Defeated and destroyed by the royalists.', '为保王派击败并覆灭。')
CASTE = g('C', 'Caste society; slavery kept.', '种姓社会；保留奴隶制。')
FACT = g('D', 'Factional strife, no stable executive.', '派系纷争，无稳定行政。')
COFFEE = g('C', 'Coffee exports and slow growth.', '咖啡出口，增长缓慢。')
CIV = g('C', 'Partisan civil wars.', '党派内战。')
INEQ = g('C', 'Deep inequality and rural poverty.', '深度不平等与农村贫困。')
OIL = g('B', 'Oil exports fund the state.', '石油出口支撑国家。')
RT = {
  UPNG: [CC(WAR, WEAKMIL, OR, OR, FACT, CASTE)],
  VE1: [CC(WAR, WEAKMIL, g('C', 'Enlightened declaration and constitution.', '启蒙之宣言与宪法。'), OR, g('D', 'Triumvirate, then capitulation.', '三头执政，终至投降。'), CASTE)],
  VE2: [CC(WAR, g('C', 'Won the Admirable Campaign, then routed.', '赢得可敬的战役，旋即溃败。'), OR, OR, g('D', 'Wartime dictatorship.', '战时独裁。'), g('D', 'War to the Death; massacres.', '“殊死战”；屠杀。'))],
  VE3: [CC(WAR, g('B', 'Won Boyacá after crossing the Andes.', '翻越安第斯山后赢得博亚卡之战。'), OR, OR, g('C', 'Council of State and Congress at Angostura.', '安戈斯图拉之国务会议与国会。'), CASTE)],
  CUN: [CC(WAR, g('C', 'Beat the federalists, lost at Pasto.', '击败联邦派，败于帕斯托。'), OR, OR, g('D', 'Nariño\'s dictatorship.', '纳里尼奥之独裁。'), CASTE)],
  GCO: [CC(g('C', 'War debts; British loans.', '战争债务；英国贷款。'), g('A', 'Liberated four countries, decisive at Ayacucho.', '解放四国，于阿亚库乔起决定作用。'), OR, OR,
           g('C', 'Centralist constitution, regional strain.', '集权宪法，地区紧张。'), g('C', 'Manumission law; slavery kept.', '解放奴隶子女法；保留奴隶制。')),
        CC(g('C', 'Debt default; stagnation.', '债务违约；停滞。'), g('C', 'War with Peru.', '对秘鲁战争。'), OR, OR, g('D', 'Dictatorship by decree.', '以法令行独裁。'), CASTE),
        CC(g('D', 'Collapse of the union.', '联合崩解。'), g('D', 'Army split by region.', '军队按地区分裂。'), OR, OR, g('D', 'Coup and secessions.', '政变与分离。'), CASTE)],
  COL: [CC(g('C', 'Gold, tobacco, slow trade.', '黄金、烟草，贸易迟缓。'), g('C', 'Won the War of the Supremes.', '赢得最高者战争。'), OR, OR, g('C', 'Constitutional, oligarchic.', '立宪而寡头。'), CASTE),
        CC(g('C', 'Free trade and tobacco boom.', '自由贸易与烟草繁荣。'), CIV, OR, OR, g('C', 'Liberal reforms; a coup.', '自由派改革；政变。'), g('C', 'Slavery abolished 1851.', '1851年废除奴隶制。')),
        CC(g('D', 'War and expropriations.', '战争与没收。'), CIV, OR, OR, g('D', 'Provisional rule by decree.', '临时政府以法令统治。'), OR),
        CC(g('C', 'Tobacco, cinchona, then coffee.', '烟草、金鸡纳树皮，继而咖啡。'), g('D', 'Small army; civil wars.', '小规模军队；内战。'), g('B', 'Liberal press and education reform.', '自由派报刊与教育改革。'),
           OR, g('C', 'Weak federation, short terms.', '软弱联邦，任期短暂。'), OR),
        CC(COFFEE, g('D', 'Thousand Days\' War; lost Panama.', '千日战争；失去巴拿马。'), OR, OR, g('C', 'Exclusionary centralism.', '排他之集权。'), CIV),
        CC(COFFEE, g('D', 'Small army.', '小规模军队。'), OR, OR, g('C', 'Personal rule by decree.', '以法令行个人统治。'), OR),
        CC(g('B', 'Coffee boom and Panama indemnity.', '咖啡繁荣与巴拿马赔款。'), g('D', 'Small army.', '小规模军队。'), OR, g('C', 'Railways and air transport begin.', '铁路与航空运输起步。'),
           g('B', 'Stable elected governments.', '稳定之民选政府。'), g('C', 'Banana massacre; labour unrest.', '香蕉园大屠杀；劳工动荡。')),
        CC(g('B', 'Coffee and early industry.', '咖啡与早期工业。'), g('C', 'Won the Leticia war.', '赢得莱蒂西亚战争。'), g('B', 'Liberal education and culture.', '自由派教育与文化。'), OR,
           g('B', 'Competitive elections, reform.', '竞争性选举，改革。'), OR),
        CC(g('C', 'Growth amid violence.', '暴力中增长。'), CIV, OR, OR, g('D', 'Congress closed, state of siege.', '关闭国会，戒严。'), g('D', 'La Violencia: 200,000 dead.', '“暴力时期”：二十万人死亡。')),
        CC(g('C', 'Coffee bonanza and public works.', '咖啡繁荣与公共工程。'), g('C', 'Army in power.', '军队掌权。'), OR, OR, g('D', 'Military rule, censorship.', '军人统治，新闻审查。'), g('C', 'Violence waning; women\'s vote.', '暴力减弱；妇女投票权。')),
        CC(g('B', 'Import substitution and growth.', '进口替代与增长。'), g('C', 'Counter-insurgency.', '反叛乱作战。'), g('A', 'García Márquez and the Latin American boom.', '加西亚·马尔克斯与拉美文学爆炸。'), OR,
           g('C', 'Closed power-sharing.', '封闭之权力分享。'), INEQ),
        CC(g('B', 'Steady growth; drug economy.', '稳定增长；毒品经济。'), g('C', 'Guerrillas and cartels.', '游击队与贩毒集团。'), g('B', 'Literature, music, Nobel Prize 1982.', '文学、音乐，1982年诺贝尔奖。'), OR,
           g('C', 'Elected governments under siege.', '受围困之民选政府。'), g('D', 'Mass violence and displacement.', '大规模暴力与流离失所。')),
        CC(g('B', 'Opening; oil and coal.', '开放；石油与煤炭。'), g('C', 'Losing ground to the FARC.', '对革命武装力量节节失利。'), g('B', 'Rich popular culture.', '丰富之大众文化。'), OR,
           g('B', 'New constitution and court.', '新宪法与宪法法院。'), g('D', 'Displacement and massacres.', '流离失所与屠杀。')),
        CC(g('B', 'Oil, mining and services growth.', '石油、矿业与服务业增长。'), g('B', 'Large modern forces; FARC defeated.', '庞大现代军队；击败革命武装力量。'), g('B', 'Global music and literature.', '全球性之音乐与文学。'),
           g('C', 'Growing digital and science base.', '数字与科学基础渐增。'), g('B', 'Stable elections; peace accord.', '稳定选举；和平协议。'), INEQ),
        CC(g('C', 'Slow growth, fiscal strain.', '增长缓慢，财政紧张。'), g('B', 'Large modern forces.', '庞大现代军队。'), g('B', 'Global music and literature.', '全球性之音乐与文学。'), OR,
           g('B', 'Peaceful alternation of power.', '和平之政权更替。'), INEQ)],
  VEN: [CC(g('C', 'Coffee and cacao exports.', '咖啡与可可出口。'), g('C', 'Caudillo armies.', '考迪罗军队。'), OR, OR, g('C', 'Oligarchic constitutional rule.', '寡头立宪统治。'), CASTE),
        CC(g('D', 'Ruin of the Federal War.', '联邦战争之破坏。'), CIV, OR, OR, g('D', 'Provisional and wartime rule.', '临时与战时统治。'), g('D', 'Perhaps 100,000 dead.', '或十万人死亡。')),
        CC(g('D', 'Post-war ruin.', '战后凋敝。'), CIV, OR, OR, g('C', 'Weak federal government.', '软弱之联邦政府。'), OR),
        CC(g('C', 'Coffee boom; foreign loans.', '咖啡繁荣；外国贷款。'), g('C', 'Caudillo armies.', '考迪罗军队。'), g('B', 'Free schooling; public buildings.', '免费教育；公共建筑。'), OR,
           g('C', 'Autocratic modernisation.', '专制现代化。'), OR),
        CC(COFFEE, CIV, OR, OR, g('C', 'Unstable liberal governments.', '不稳定之自由派政府。'), OR),
        CC(g('B', 'Oil boom from the 1920s.', '20世纪20年代起石油繁荣。'), g('C', 'Professional army under Gómez.', '戈麦斯治下之职业军队。'), OR, OR, g('D', 'Dictatorship and repression.', '独裁与镇压。'), OR),
        CC(OIL, g('C', 'Small forces.', '小规模军队。'), OR, OR, g('C', 'Gradual opening.', '逐步开放。'), OR),
        CC(OIL, g('C', 'Small forces.', '小规模军队。'), g('B', 'Gallegos and the Trienio\'s culture.', '加列戈斯与“三年期”文化。'), OR, g('C', 'Revolutionary junta, then elections.', '革命委员会，继而选举。'), g('B', 'Universal suffrage and social laws.', '普选权与社会立法。')),
        CC(g('A', 'Oil boom, public works.', '石油繁荣，公共工程。'), g('C', 'Army in power.', '军队掌权。'), OR, g('B', 'Highways and modern Caracas.', '公路与现代加拉加斯。'), g('D', 'Military dictatorship.', '军事独裁。'), OR),
        CC(OIL, g('C', 'Small forces.', '小规模军队。'), OR, OR, g('C', 'Transitional junta.', '过渡委员会。'), OR),
        CC(g('A', 'Oil wealth, OPEC founder, high income.', '石油财富，欧佩克创始国，高收入。'), g('C', 'Defeated the guerrillas.', '击败游击队。'), g('B', 'Universities and arts.', '大学与艺术。'),
           g('B', 'Oil industry and infrastructure.', '石油工业与基础设施。'), g('B', 'Stable two-party democracy.', '稳定之两党民主。'), g('C', 'Rising urban poverty.', '城市贫困上升。')),
        CC(g('C', 'Austerity and banking crisis.', '紧缩与银行危机。'), g('C', 'Coup attempts.', '政变未遂。'), OR, OR, g('C', 'Democracy in crisis.', '危机中之民主。'), g('C', 'Riots; poverty rising.', '骚乱；贫困上升。')),
        CC(OIL, g('C', 'Regional influence through oil.', '借石油施展地区影响。'), OR, OR, g('C', 'Elected but concentrating power.', '民选而集权。'), g('C', 'Missions cut poverty for a time.', '社会“使命”一度减贫。')),
        CC(g('D', 'Collapse and hyperinflation.', '崩溃与恶性通胀。'), g('C', 'Army as regime pillar.', '军队为政权支柱。'), OR, OR, g('D', 'Authoritarian rule, rigged votes.', '威权统治，操纵选举。'), g('D', 'Mass emigration and hunger.', '大规模移民与饥饿。')),
        CC(g('D', 'Broken economy, oil reopened.', '经济残破，石油重新开放。'), g('D', 'Unable to resist the US raid.', '无力抵御美军突袭。'), OR, OR, g('D', 'Acting government under US pressure.', '美国压力下之代理政府。'), g('D', 'Poverty and emigration.', '贫困与移民。'))]}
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
d.delete_rating(CUN, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=CUSRC)

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert CUN == 'P02419', CUN
assert XS == ['X1539', 'X1540'], XS
assert AD == ['A0823', 'A0824', 'A0825', 'A0826'], AD

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
