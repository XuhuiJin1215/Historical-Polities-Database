"""S349 — S3-G17-B4: Ecuador and Peru. The Peruvian Republic (P00962), the Peru–Bolivian Confederation (P00981), the Republic of Peru
(P00992) and the Republic of Ecuador (P00975) re-phased by government type and their ruler lists checked; the Free Province of Guayaquil
added (S345 C033); the State of Quito (C028), Iquicha (C040) and the Jungle Nation (C047) tested and recorded; the Real Audiencia of Quito
and the Chilean occupation of Lima as administrations (W10; S345 C013).
Standards v1.64 (S51: the declaration of independence starts a polity; S322 R5 a and S345 C024: a government that rules in the king's name
is not a polity of its own; I3 about a year (the Mali Federation reading, S308); S309 D1; the S328 labels: every span note states its
start and end status in both languages).
Every ruler row checked against the English Wikipedia ("List of presidents of Peru", "List of heads of state of Ecuador" and the articles
named in the sources below) and an independent list: WorldStatesmen "Peru" and "Ecuador", read 2026-12-01; office changes after June 2026
checked by web search (Peru: Keiko Fujimori inaugurated 28 July 2026; Ecuador: Noboa's leave of November 2026).
PROPOSED 2026-12-01 (S349). Report notes/sessions/2026-12-01-S349-G17-B4.md. Templates: changes/S348_G17_B3.py, changes/S347_G17_B2.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Peru's Supreme Governing Junta (1822–1823): 'a' entered by its president La Mar (members Alvarado and Salazar noted, as S348 D8) |
     'b' its three members (+2 rows).
  D2 Orbegoso and his rivals (1833–1836): 'a' Orbegoso one row 1833–1836 (WorldStatesmen: provisional president throughout), Bermúdez
     (1834) and Salaverry (1835–1836) as disputed rival rows | 'b' enwiki's split: Orbegoso in three terms, Bermúdez and Salaverry certain.
  D3 Santa Cruz's legacy row of 1836 in the Peruvian Republic: 'a' deleted (his protectorship of the South- and North-Peruvian States
     belongs to the members, X1526, and the confederation, R017769) | 'b' kept as head of state 1836.
  D4 The Confederation's government type: 'a' gov.personalist (Santa Cruz as Supreme Protector with full powers; the Pact of Tacna never
     ratified) | 'b' gov.provisional.
  D5 Peru's government type (S309 D1): 'a' gov.rep.presidential, presidents only; the presidents of the Council of Ministers, censurable
     by Congress, listed for the Stage 3 close | 'b' gov.rep.semi_presidential (president-parliamentary) from 1980 (no change in rows).
  D6 Rival governments in Peru's anarchy and the War of the Pacific: 'a' Nieto's and Castilla's juntas (1843–1844) and Cáceres
     (1883–1885) entered as disputed rows (+3) | 'b' not entered (noted only).
  D7 Peru 1930–1939: 'a' one phase gov.auth (the juntas of 1930–1931 noted) | 'b' the juntas a gov.military phase of their own (+1).
  D8 Peru 1948–1956: 'a' one phase gov.military (Odría's junta and his unopposed election of 1950) | 'b' gov.military 1948–1950 and
     gov.auth 1950–1956 (+1 phase).
  D9 García Moreno's Ecuador: 'a' 1861–1876 gov.personalist (probable), presidents only | 'b' gov.rep.presidential, or García Moreno as
     effective ruler under Carrión and Espinosa (+1 row).
  D10 Ecuador's juntas of 1925–1926: 'a' the first junta's weekly directors not entered; the second junta's director Albornoz kept |
      'b' the first junta's members entered (+8 rows).
  D11 Ecuador 1935–1938: 'a' gov.military (Páez and Enríquez Gallo as Supreme Chiefs installed and removed by the army) | 'b'
      gov.personalist.
  D12 The Free Province of Guayaquil (C033): 'a' added 1820–1822, gov.rep.directorial, its president Olmedo entered | 'b' the
      triumvirs Ximena and Roca entered too (+2 rows).
  D13 The State of Quito (C028): 'a' recorded i1 (its constitution of 15 February 1812 kept Ferdinand VII as monarch, as Cundinamarca's
      of 1811, C024, S348 D3) | 'b' added 1811–1812 (+1 polity).
  D14 Iquicha (C040): 'a' recorded i3 (royalist peasants fighting for the king; no state proclaimed) | 'b' deferred to the Stage 3 close.
  D15 The Jungle Nation (C047): 'a' recorded i3 (about nine months, 22 May 1899 – March 1900, while the government's commissioner held
      Iquitos) | 'b' added 1899–1900.
  D16 Administrations (W10): 'a' the Real Audiencia of Quito (1563–1822) and the Chilean occupation of Lima (1881–1884) | 'b' Quito only.
Run from the repo root:  python changes/S349_G17_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S349')
DATE = '2026-12-01'
W = 'enwiki'
PE1, PBC, PER, ECU = 'P00962', 'P00981', 'P00992', 'P00975'
CAS, GCO, BOL, CHL, COL = 'P00579', 'P00960', 'P00989', 'P00959', 'P01045'
TAG = ('S3-G17-B4 (S349): ', 'S3-G17-B4（S349）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    PEW=('enwiki_peru_g17b4', 'English Wikipedia, "List of presidents of Peru", "Peru", "Protectorate of San Martín", "History of Peru (1821–1842)", '
         '"Peru–Bolivian Confederation", "Republic of North Peru", "Republic of South Peru", "Demographics of Peru", "Demographic history of Peru", '
         '"Religion in Peru", "Peruvian political crisis (2016–present)", "Flag of Peru" (built-in browser, through the API, S349)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_Peru',
         'Presidents of the Protectorate (San Martín 3 August 1821 – 20 September 1822), the Peruvian Republic 1822–1836 (La Mar, president of the '
         'Supreme Junta, 21 September 1822 – 27 February 1823; Riva Agüero 28 February – 23 June 1823; Valdivieso 23 June – 7 August 1823; Tagle 16 '
         'August 1823 – 10 February 1824; Bolívar, Dictator, 10 February 1824 – 27 January 1827; Santa Cruz, President of the Council, 27 January – 9 '
         'June 1827; La Mar 9 June 1827 – 6 June 1829; Gutiérrez de la Fuente 6 June – 31 August 1829; Gamarra 31 August 1829 – 19 December 1833; '
         'Orbegoso 20 December 1833 – 4 January 1834, 29 January 1834 – 25 February 1835 and 8 January – 3 August 1836; Bermúdez 4–28 January 1834; '
         'Salaverry 25 February 1835 – 7 February 1836), the Confederation (Santa Cruz, Supreme Protector, 28 October 1836 – 20 February 1839), the '
         'Restored Republic (Gamarra 24 August 1838) and every president to "Keiko Fujimori ... 28 July 2026 – Incumbent", with the interim heads, '
         'the juntas and the rival juntas of 1843–1844; area 1,285,216 km²; the Confederation "a loose confederation made up of three states", "de facto '
         'establishment dated from 28 October 1836"; the 2017 census: Catholics 76.03%, Evangelicals 14.07% (aged 12+), mestizos 60.2%, Amerindians '
         'about 25%; the counts of 1836 (1,373,736), 1850 (2,001,123) and 1876 (2,699,106); 1900 3,690,000, 1925 5,140,000; UN estimates 1950–2020.'),
    ECW=('enwiki_ecuador_g17b4', 'English Wikipedia, "List of heads of state of Ecuador", "Ecuador", "Demographics of Ecuador", "Religion in Ecuador", '
         '"Free Province of Guayaquil", "Quito Revolution (1809–1812)", "Real Audiencia of Quito", "Flag of Ecuador", "Flag of Guayaquil" (built-in browser, '
         'through the API, S349)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Ecuador',
         'Presidents of the State (1830–1835) and Republic of Ecuador with the acting presidents, the triumvirate of 1845, the provisional '
         'governments of 1925–1926, the juntas of 1963–1966 and 1972–1979 and "Daniel Noboa ... 23 November 2023 – Incumbent"; the de facto heads '
         '(Rocafuerte and Valdivieso 1833–1835, the Provisional Government and Franco in 1859–1861, Alfaro and Carbo in 1883); Ecuador "emerged as a '
         'sovereign state in 1830"; the 2022 census: mestizos 77.5% (71.9% in 2000), Amerindians 7.7%; Catholics 80.4%, Protestants 11.3% (INEC '
         '2012); "After the Constitution of 1869, the official religion became Catholicism"; the Free Province of Guayaquil "a South American state that '
         'emerged between 1820 and 1822", its Reglamento "The State of Guayaquil is free and independent", annexed to Colombia 31 July 1822; the State '
         'of Quito: "On 9 October 1811 ... Just two days later, Quito proclaimed its total independence from Spain", the constitution of 15 February 1812, '
         'Ibarra (1 December 1812); the Real Audiencia of Quito "created by Royal Decree on 29 August 1563", "ended in 1822".'),
    TSW=('enwiki_tested_peru_g17b4', 'English Wikipedia, "Iquicha", "Antonio Huachaca", "Federal State of Loreto", "Jungle Nation", "War of the Pacific", '
         '"Chilean occupation of Peru" (built-in browser, through the API, S349)', 'https://en.wikipedia.org/wiki/Iquicha',
         'Iquicha "a republiqueta and de facto autonomous region formed in Huanta by General Antonio Huachaca, a mestizo loyal to the Spanish Empire", the '
         'Iquicha war of 1825–1828, "By 1838, the authorities used the expression republiqueta", the Treaty of Yanallay (15 November 1839); the Federal '
         'State of Loreto (2 May – 10 July 1896) "an integral part of Peru"; the Jungle Nation "proclaimed on 22 May 1899, by colonel Emilio Vizcarra", '
         '"reincorporated into Peru in 1900, shortly after the death of Vizcarra on 27 February 1900".'),
    WSP=('worldstatesmen_peru_g17b4', 'WorldStatesmen, "Peru" (Peru.htm: the viceroys, the Protector, the presidents, the North- and South-Peruvian '
         'States, the presidents of the Council of Ministers), read 2026-12-01 (S349)', 'https://www.worldstatesmen.org/Peru.htm',
         '"15 Jul 1821 Peru"; "17 Dec 1822 Peruvian Republic"; "28 Oct 1836 - 20 Feb 1839 Part of the Peru-Bolivia Confederation"; "23 Aug 1838 Peruvian '
         'Republic"; "28 Sep 1881 - 23 Oct 1883 Chilean occupation", Chilean governor Patricio Lynch 17 May 1881 – 23 Oct 1883; "28 Jul 1980 Republic of '
         'Peru"; every head with the acting, rival and "in rebellion" governments (Salazar y Baquíjano acting 9 Jun – 22 Aug 1827; Orbegoso provisional '
         '21 Dec 1833 – 11 Aug 1836; Bermúdez 4 Jan – 24 Apr 1834 and Salaverry 23 Feb 1835 – 7 Feb 1836 "in rebellion"; Nieto 3 Sep 1843 – 17 Feb 1844 '
         'and Castilla 21 Feb – 10 Dec 1844, juntas of the "Free Departments"; Cáceres 28 Oct 1883 – 3 Dec 1885 "in dissidence") to "28 Jul 2026 - Keiko '
         'Sofía Fujimori Higuchi"; North Peru "Population: 850,000 (1840, est.)", South Peru "Population: 500,000 (1840, est.)"; the ethnic groups and '
         'religions of 2017 and 2023.'),
    WSE=('worldstatesmen_ecuador_g17b4', 'WorldStatesmen, "Ecuador" (Ecuador.html: Quito, Guayaquil, Cuenca, the Southern District, Ecuador), read '
         '2026-12-01 (S349)', 'https://www.worldstatesmen.org/Ecuador.html',
         '"27 Sep 1563 Real Audiencia of Quito founded"; "11 Oct 1811 - 8 Nov 1812 Estado de Quito declares independence, in rebellion", the bishop Cuero '
         'y Caicedo president of its government junta 9 Sep 1811 – 8 Nov 1812; Guayaquil "9 Oct 1820 Province of Guayaquil declares independence", "31 '
         'Jul 1822 Incorporation into Gran Colombia", Olmedo president of the Superior Government Junta 8 Nov 1820 – 13 Jul 1822; "13 May 1830 State of '
         'the South of Colombia", "23 Sep 1830 State of Ecuador", "13 Aug 1835 Republic of Ecuador"; every head with the acting and rebel governments '
         'from Flores (14 May 1830) to "23 Nov 2023 - Daniel Roy Gilchrist Noboa Azín", including the Provisional Government Junta of 1925–1926 with its '
         'weekly vocal directors, "15 Jan 2013 - 18 Feb 2013 Lenín Boltaire Moreno Garcés (acting for Correa)".'),
    XIN=('peru_ecuador_independent_g17b4', 'Peru and Ecuador independent sources: Gapminder and UN DESA via Statista, "Population of Ecuador from 1800 to '
         '2020"; INEI, Compendio Estadístico Perú (the censuses of 1940–2017); The Statesman\'s Year-Book 1921 (the Peruvian censuses of 1862 and 1876); '
         'Gootenberg, "Population and Ethnicity in Early Republican Peru" (Latin American Research Review); Constitución Quiteña de 1812 '
         '(constitutionnet.org); Wikisource, Reglamento Provisorio de Gobierno de Guayaquil (1820); El Universo (9 October 1820); Mora (core.ac.uk), '
         '"Joaquín Capelo: Comisionado Especial ... de Loreto (1899–1900)"; news of July and November 2026 (Al Jazeera, AP, Andina; Latin Times, Primicias) '
         '(search extracts, 2026-12-01)', 'https://statista.com/statistics/1066880/population-ecuador-historical',
         'Ecuador 1830 0.59, 1840 0.70, 1850 0.81, 1860 0.92, 1870 1.03, 1880 1.15, 1890 1.29, 1910 1.68, 1930 2.04, 1935 2.29, 1937 2.40, 1945 2.91, 1960 '
         '4.54, 1965 5.24, 1970 6.07, 1975 6.99, 1990 10.23, 2010 15.01, 2020 17.64 million (Gapminder/UN); Peru 1940 7,023,111, 1961 10,420,357, 1972 '
         '14,121,564, 1981 17,762,231, 1993 22,639,443, 2017 31,237,385 (INEI); "The census returns of 1862 showed a total population of 2,487,916", 1876 '
         '"13.8 per cent. were white, 1.9 per cent. negroes, 57.6 per cent. Indian, 24.8 per cent. mestizos" (Statesman\'s Year-Book); the 1791 count '
         '"1,076,997 Peruvians, including some 609,000 Indians" (Gootenberg); the Quito constitution: "El Estado de Quito es, y será independiente de otro '
         'Estado y Gobierno en cuanto a su administración y economía interior" and "reconoce ... por su Monarca al señor don Fernando Séptimo, siempre que '
         'libre de la dominación francesa"; Guayaquil: "La provincia de Guayaquil es libre e independiente", Olmedo elected president on 8 November 1820; '
         'Capelo commissioner and prefect of Loreto 1899–1900; Keiko Fujimori "sworn in as President of the Republic for the 2026-2031 term on Tuesday, '
         'July 28"; Ecuador\'s Assembly approved Noboa\'s 14-day leave (10 November 2026), the vice-president Pinto acting 12–18 and 20–26 November.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('ethnic_groups', source=XIN, id='eth.indigena', en='Indígena (Spanish American census)', zh='原住民（西语美洲人口普查）', parent='',
           note_en='Census category: prevalence rows only, with the census or survey as source (S70 D9); the "Indians" of the Peruvian counts of 1791–1940 and '
                   'the self-identified Indigenous peoples (Quechua, Aymara, Amazonian) of the censuses of Peru and Ecuador',
           note_zh='人口普查类别：仅用于占比行，并以普查或调查为来源（S70 D9）；秘鲁1791—1940年统计之“印第安人”及秘鲁、厄瓜多尔人口普查中自认之原住民（克丘亚人、艾马拉人、亚马孙诸族）',
           level='people')
d.request_wikidata('ethnic_groups', 'eth.indigena', 'Indigenous peoples of the Americas')
d.add_term('places', source=ECW, id='place.guayaquil', en='Guayaquil', zh='瓜亚基尔', note_en='Port on the Guayas river; capital of the Free Province of '
           'Guayaquil (1820–1822)', note_zh='瓜亚斯河畔港口；瓜亚基尔自由省首府（1820—1822年）', modern_en='Guayaquil', modern_zh='瓜亚基尔', country='ECU')
d.request_wikidata('places', 'place.guayaquil', 'Guayaquil')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [PE1, PBC, PER, ECU]
SRC = {PE1: X2(W, PEW, WSP, XIN), PBC: X2(W, PEW, WSP), PER: X2(W, PEW, WSP, XIN), ECU: X2(W, ECW, WSE, XIN)}
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(PE1, source=SRC[PE1], enwiki='', present_day_codes='PER')
SP(PE1, 1, 1821, 1836, XA, XA, CT,
   'Peru from the declaration of independence in Lima (15/28 July 1821; S51) and San Martín\'s Protectorate (3 August 1821), the Peruvian Republic '
   'from the Constituent Congress (20 September 1822; WorldStatesmen "17 Dec 1822 Peruvian Republic"), while the royalists held the highlands to '
   'Ayacucho (9 December 1824) and Callao to January 1826. No English Wikipedia article covers this polity alone ("History of Peru (1821–1842)" is a '
   'period article), so enwiki is left blank (S312a). The stored start is the declaration (no earlier start is claimed: San Martín\'s landing at '
   'Paracas in September 1820 and the provisional regulations of Huaura, February 1821, came before any Peruvian government). Phases follow the '
   'government (A.3): the Protectorate; the Constituent Congress and its presidents; Bolívar\'s dictatorship (1824–1827); the constitutional '
   'presidents and the civil wars to 1836 (D2 a). Ends when Santa Cruz\'s army, called in by Orbegoso, beat Salaverry (Socabaya, 7 February 1836) '
   'and the assemblies of Sicuani and Huaura divided Peru into the South- and North-Peruvian States (March and August 1836), members of the '
   'Peru–Bolivian Confederation (P00981; X1526). Peru restored in 1838 is a separate polity (P00992; S12), so no later end is recorded.',
   '秘鲁，自利马宣布独立（1821年7月15/28日；S51）与圣马丁之护国政府（1821年8月3日）起，自制宪国会（1822年9月20日；WorldStatesmen“1822年12月17日秘鲁共和国”）起称秘鲁共和国；'
   '其间保王派据高原至阿亚库乔之战（1824年12月9日），据卡亚俄至1826年1月。英文维基无专述此政体之条目（“History of Peru (1821–1842)”为时期条目），故enwiki留空（S312a）。'
   '所存起始即独立宣言（未有更早之起始：1820年9月圣马丁登陆帕拉卡斯与1821年2月瓦乌拉临时条例皆在任何秘鲁政府成立以前）。阶段依政府划分（A.3）：护国政府；制宪国会及其总统；'
   '玻利瓦尔之独裁（1824—1827年）；宪政总统与至1836年之内战（D2 a）。止于奥尔贝戈索招来之圣克鲁斯军击败萨拉韦里（索卡巴亚，1836年2月7日），西奎尼与瓦乌拉议会将秘鲁分为南秘鲁国与北秘鲁国'
   '（1836年3月与8月），为秘鲁—玻利维亚邦联之成员（P00981；X1526）。1838年恢复之秘鲁为另一政体（P00992；S12），故不另记其后之终止。')
d.set_polity(PBC, source=SRC[PBC], enwiki='Peru–Bolivian Confederation', wikidata='Q899706', present_day_codes='PER;BOL')
SP(PBC, 1, 1836, 1839, XA, XA, CT,
   'The Peru–Bolivian Confederation of the South-Peruvian State, the North-Peruvian State and Bolivia under Andrés de Santa Cruz as Supreme '
   'Protector, proclaimed on 28 October 1836 after his victory in the Salaverry–Santa Cruz War; the Pact of Tacna (1 May 1837) was never ratified by '
   'the member congresses. Its members are recorded as members, not polities (I5 V3, X1526; Bolivia\'s dependency gap, P00989). The stored start is '
   'the proclamation (no earlier start is claimed: the two Peruvian states existed from March and August 1836 under Santa Cruz as their Protector). '
   'One phase (D4 a). Ends with the War of the Confederation: Chile and the Peruvian exiles\' United Restoration Army won at Yungay (20 January 1839), '
   'Santa Cruz resigned (20 February 1839) and Gamarra proclaimed the dissolution (25 August 1839); the confederation did not live on, so no later '
   'end is recorded.',
   '秘鲁—玻利维亚邦联，由南秘鲁国、北秘鲁国与玻利维亚组成，安德烈斯·德圣克鲁斯任最高护国公，于其赢得萨拉韦里—圣克鲁斯战争后之1836年10月28日宣布成立；《塔克纳条约》（1837年5月1日）'
   '始终未获成员国国会批准。其成员记为成员而非政体（I5 V3，X1526；玻利维亚之依附中断，P00989）。所存起始即宣布成立（未有更早之起始：两秘鲁国自1836年3月与8月起即以圣克鲁斯为护国公）。'
   '一个阶段（D4 a）。止于邦联战争：智利与秘鲁流亡者之联合复国军于永盖获胜（1839年1月20日），圣克鲁斯辞职（1839年2月20日），加马拉宣布邦联解散（1839年8月25日）；邦联未延续，'
   '故不另记其后之终止。')
d.set_polity(PER, source=SRC[PER], enwiki='Peru', wikidata='Q419')
SP(PER, 1, 1838, '', XA, '', CT,
   'The Restoration government: Gamarra was proclaimed provisional president in Lima on 24 August 1838 with the Chilean "Restoration Army" and held '
   'territory in the north until Yungay (20 January 1839) — a founding regime holding territory (S57, as the Dominican Restoration of 1863; S58 D11). '
   'Separate from the Peruvian Republic of 1821–1836 (P00962; S12, §3.3 c3: the Huancayo constitution of 1839 replaced that of 1834). The stored start '
   'is the proclamation (no earlier start is claimed). Phases follow the government type (A.3; presidents only, D5 a): the Restoration; the military '
   'anarchy; the guano age; Prado\'s dictatorship; Balta and the Civilistas; the War of the Pacific, when rival governments held the interior while '
   'Chile occupied Lima (1881–1884; not a gap, §3.3a; A0828; D6 a); the Second Militarism; the Aristocratic Republic; Leguía\'s Oncenio; Sánchez Cerro '
   'and Benavides (D7 a); Prado and Bustamante; Odría (D8 a); Prado; the junta of 1962–1963; Belaúnde; the Revolutionary Government of the Armed '
   'Forces; the restored democracy; Fujimori after the self-coup of 1992; and the governments since 2000. Keiko Fujimori president since 28 July '
   '2026. The state continues, so no end is recorded.',
   '复国政府：1838年8月24日加马拉在智利“复国军”支持下于利马被推举为临时总统，并控制北部领土至永盖之战（1839年1月20日）——持有领土之建国政权（S57，同1863年多米尼加复国；S58 D11）。'
   '与1821—1836年秘鲁共和国分立（P00962；S12，§3.3第3条：1839年万卡约宪法取代1834年宪法）。所存起始即推举（未有更早之起始）。阶段依政体划分（A.3；仅录总统，D5 a）：复国；军事无政府期；'
   '鸟粪时代；普拉多之独裁；巴尔塔与文官派；太平洋战争，其间智利占领利马（1881—1884年；不构成中断，§3.3a；A0828；D6 a），对立政府据守内地；第二军人统治期；贵族共和国；莱吉亚之“十一年”；'
   '桑切斯·塞罗与贝纳维德斯（D7 a）；普拉多与布斯塔曼特；奥德里亚（D8 a）；普拉多；1962—1963年军政府；贝朗德；武装部队革命政府；恢复之民主；1992年自我政变后之藤森；及2000年以来之政府。'
   '2026年7月28日起总统藤森庆子。国家延续，故未记终止。')
d.set_polity(ECU, source=SRC[ECU], enwiki='Ecuador', wikidata='Q736')
SP(ECU, 1, 1830, '', XA, '', CT,
   'Ecuador from the secession of the Southern District from Gran Colombia (Quito assembly, 13 May 1830; Flores Chief of State 14 May), the State of '
   'Ecuador under the constitution of 23 September 1830 and the Republic of Ecuador from 13 August 1835, one republic since (v1.9). The stored start '
   'is the secession (no earlier start is claimed: Gran Colombia is P00960, the State of Quito of 1811–1812 is recorded as X1541 and the Free Province '
   'of Guayaquil of 1820–1822 is P02420). Phases follow the government type (A.3): the Floreana; the Marcist governments; the crisis of 1859 (four '
   'rival governments); García Moreno (D9 a); Veintemilla; the Progressive era; the Liberal State; the Julian Revolution and Ayora (D10 a); the crisis '
   'governments of 1931–1935; the Supreme Chiefs of 1935–1938 (D11 a); Arroyo del Río and Velasco; the democratic years 1948–1963; the junta of '
   '1963–1966; 1966–1972; the military governments of 1972–1979; the return to democracy; Correa; and the governments since 2017. Daniel Noboa '
   'president since 23 November 2023 (re-elected 2025). The state continues, so no end is recorded.',
   '厄瓜多尔，自南方区脱离大哥伦比亚（基多议会，1830年5月13日；弗洛雷斯5月14日任国家首领）起，依1830年9月23日宪法称厄瓜多尔国，1835年8月13日起称厄瓜多尔共和国，此后为同一共和国（v1.9）。'
   '所存起始即分离（未有更早之起始：大哥伦比亚为P00960，1811—1812年基多国记为X1541，1820—1822年瓜亚基尔自由省为P02420）。阶段依政体划分（A.3）：弗洛雷斯时期；三月派政府；1859年危机'
   '（四个对立政府）；加西亚·莫雷诺（D9 a）；温蒂米利亚；进步时期；自由派国家；七月革命与阿约拉（D10 a）；1931—1935年危机政府；1935—1938年最高首领（D11 a）；阿罗约·德尔里奥与贝拉斯科；'
   '1948—1963年民主时期；1963—1966年军政府；1966—1972年；1972—1979年军政府；回归民主；科雷亚；及2017年以来之政府。2023年11月23日起总统丹尼尔·诺沃亚（2025年连任）。国家延续，故未记终止。')

PH = {}
PH[PE1] = d.rephase(PE1, [
    P(1821, 1822, 'San Martín\'s Protectorate', '圣马丁之护国政府',
      'From the declaration of independence (1821): San Martín as Protector, the Provisional Statute, the abolition of the mita and Indian tribute, the '
      'ministries of García del Río, Monteagudo and Unanue, the Guayaquil Conference (July 1822), until he resigned before the Constituent Congress '
      '(20 September 1822).',
      '自独立宣言（1821年）起：圣马丁任护国公，《临时章程》，废除米塔与印第安人贡赋，加西亚·德尔里奥、蒙特阿古多与乌纳努诸部，瓜亚基尔会议（1822年7月），至其于制宪国会前辞职（1822年9月20日）止。',
      short=('the provisional government of the Protector', '护国公之临时政府')),
    P(1822, 1824, 'The Constituent Congress', '制宪国会',
      'From the Congress\'s first session (1822): the Supreme Governing Junta (D1 a), the defeats of the Intermedios campaign, the Balconcillo mutiny '
      'and Riva-Agüero\'s presidency, the royalist entry into Lima, the constitution of 12 November 1823 and Tagle\'s presidency, until Congress made '
      'Bolívar dictator (10 February 1824).',
      '自国会首次会议（1822年）起：最高执政委员会（D1 a），中部港口战役之败，巴尔孔西略兵变与里瓦—阿圭罗之总统任期，保王派入利马，1823年11月12日宪法与塔格莱之总统任期，'
      '至国会以玻利瓦尔为独裁者（1824年2月10日）止。',
      short=('the Congress\'s governments before Bolívar', '玻利瓦尔以前之国会政府')),
    P(1824, 1827, 'Bolívar\'s dictatorship', '玻利瓦尔之独裁',
      'From Bolívar\'s dictatorship (1824): Junín and Ayacucho (August and December 1824), the surrender of Callao (January 1826), Upper Peru made '
      'Bolivia (1825), the Lifetime Constitution (1826) and Santa Cruz\'s Council of Government, until Lima repudiated the Lifetime Constitution (27 '
      'January 1827) and Congress elected La Mar (June 1827).',
      '自玻利瓦尔之独裁（1824年）起：胡宁与阿亚库乔之战（1824年8月与12月），卡亚俄投降（1826年1月），上秘鲁成为玻利维亚（1825年），《终身宪法》（1826年）与圣克鲁斯之政府委员会，'
      '至利马废弃《终身宪法》（1827年1月27日）、国会选出拉马尔（1827年6月）止。',
      short=('the Liberator\'s rule and its liquidation', '解放者之统治及其清算')),
    P(1827, 1836, 'The first constitutional presidents', '最初之宪政总统',
      'From La Mar\'s election (1827): the constitution of 1828, the war with Gran Colombia (1828–1829), Gamarra\'s presidency, the convention and '
      'constitution of 1834, Orbegoso against Bermúdez (1834) and Salaverry (1835–1836) (D2 a), until Santa Cruz\'s victory and the division of Peru '
      '(1836).',
      '自拉马尔当选（1827年）起：1828年宪法，对大哥伦比亚之战（1828—1829年），加马拉之总统任期，1834年国民大会及宪法，奥尔贝戈索对贝穆德斯（1834年）与萨拉韦里（1835—1836年）（D2 a），'
      '至圣克鲁斯获胜、秘鲁分立（1836年）止。',
      short=('the constitutional presidents and the civil wars', '宪政总统与内战'))],
    source=SRC[PE1], reason='S349: four phases by government')
PH[PBC] = d.rephase(PBC, [
    P(1836, 1839, 'The Supreme Protector\'s confederation', '最高护国公之邦联',
      'From the proclamation (1836): the Congress of Tacna and its pact (1837), Chile\'s and Argentina\'s declarations of war, the Treaty of Paucarpata '
      '(November 1837), Orbegoso\'s secession of North Peru (July 1838), the Restoration Army in Lima, until Yungay and Santa Cruz\'s resignation (1839).',
      '自宣布成立（1836年）起：塔克纳会议及其条约（1837年），智利与阿根廷宣战，保卡尔帕塔条约（1837年11月），奥尔贝戈索使北秘鲁分离（1838年7月），复国军入利马，至永盖之战与圣克鲁斯辞职（1839年）止。',
      short=('the whole polity, three years', '政体之全部，三年'))],
    source=SRC[PBC], reason='S349: one phase (D4 a)')
PH[PER] = d.rephase(PER, [
    P(1838, 1841, 'The Restoration', '复国',
      'From Gamarra\'s proclamation (1838): the United Restoration Army\'s campaign, Yungay (1839), the constitution of Huancayo (November 1839), '
      'Vivanco\'s rising in Arequipa (1841), until Gamarra was killed invading Bolivia at Ingavi (18 November 1841).',
      '自加马拉被推举（1838年）起：联合复国军之战役，永盖之战（1839年），万卡约宪法（1839年11月），比万科于阿雷基帕起事（1841年），至加马拉入侵玻利维亚、阵亡于因加维（1841年11月18日）止。',
      short=('Gamarra\'s restored republic', '加马拉恢复之共和国')),
    P(1841, 1845, 'The military anarchy', '军事无政府期',
      'From Gamarra\'s death (1841): Menéndez, Torrico and Vidal, Vivanco\'s Directorate (1843–1844), the rival juntas of the "Free Departments" (D6 a), '
      'Domingo Elías\'s Semana Magna, Carmen Alto (22 July 1844), until Castilla\'s election (20 April 1845).',
      '自加马拉之死（1841年）起：梅嫩德斯、托里科与比达尔，比万科之督政府（1843—1844年），“自由省份”之对立委员会（D6 a），多明戈·埃利亚斯之“伟大一周”，卡门阿尔托之战（1844年7月22日），'
      '至卡斯蒂利亚当选（1845年4月20日）止。',
      short=('the governments between Ingavi and Castilla', '因加维之战至卡斯蒂利亚之间之政府')),
    P(1845, 1865, 'The guano age', '鸟粪时代',
      'From Castilla\'s first presidency (1845): guano exports, Echenique and the consolidation scandal, the Liberal Revolution of 1854 and the abolition '
      'of slavery and Indian tribute, the constitutions of 1856 and 1860, San Román and Pezet, the Spanish seizure of the Chincha Islands (1864), until '
      'Prado\'s revolt overthrew Pezet (November 1865).',
      '自卡斯蒂利亚首任总统（1845年）起：鸟粪出口，埃切尼克与债务整合丑闻，1854年自由派革命与废除奴隶制及印第安人贡赋，1856年与1860年宪法，圣罗曼与佩塞特，西班牙夺取钦查群岛（1864年），'
      '至普拉多起事推翻佩塞特（1865年11月）止。'),
    P(1865, 1868, 'Prado\'s dictatorship', '普拉多之独裁',
      'From Prado\'s seizure of Lima (1865): his rule as Supreme Chief, the alliance with Chile and the war with Spain, the defence of Callao (2 May '
      '1866), the constitution of 1867, until the Arequipa and Chiclayo risings forced him out (January 1868).',
      '自普拉多夺取利马（1865年）起：其以最高首领身份之统治，与智利结盟及对西班牙战争，卡亚俄保卫战（1866年5月2日），1867年宪法，至阿雷基帕与奇克拉约起事迫其去职（1868年1月）止。',
      short=('Prado\'s rule as Supreme Chief', '普拉多以最高首领身份之统治')),
    P(1868, 1879, 'Balta and the Civilistas', '巴尔塔与文官派',
      'From Balta\'s presidency (1868): the Dreyfus contract and the railways, the Gutiérrez brothers\' coup (July 1872), Manuel Pardo, the first civilian '
      'president, and the Civilista Party, the guano and nitrate crisis, until Chile declared war (5 April 1879) and Prado left the country (December 1879).',
      '自巴尔塔之总统任期（1868年）起：德雷福斯合同与铁路，古铁雷斯兄弟政变（1872年7月），首位文人总统曼努埃尔·帕尔多与文官党，鸟粪与硝石危机，至智利宣战（1879年4月5日）、普拉多出国（1879年12月）止。'),
    P(1879, 1885, 'The War of the Pacific', '太平洋战争',
      'From Piérola\'s dictatorship (December 1879): the fall of Lima (January 1881), the governments of García Calderón, Montero and Iglesias in the '
      'interior while Chile occupied Lima (A0828), Cáceres\'s Breña campaign, the Treaty of Ancón (1883) and the civil war of 1884–1885 (D6 a), until '
      'Iglesias gave up and Arenas\'s council called elections (December 1885).',
      '自皮耶罗拉之独裁（1879年12月）起：利马陷落（1881年1月），智利占领利马期间加西亚·卡尔德龙、蒙特罗与伊格莱西亚斯之内地政府（A0828），卡塞雷斯之布雷尼亚战役，安孔条约（1883年）与1884—1885年内战'
      '（D6 a），至伊格莱西亚斯放弃、阿雷纳斯之委员会召集选举（1885年12月）止。',
      short=('wartime and rival governments', '战时与对立政府')),
    P(1885, 1895, 'The Second Militarism', '第二军人统治期',
      'From the end of the civil war (1885): Cáceres\'s presidency, the Grace Contract (1889), Morales Bermúdez, Cáceres\'s disputed return (1894), until '
      'the Coalition\'s civil war brought Piérola into Lima (March 1895).',
      '自内战结束（1885年）起：卡塞雷斯之总统任期，格雷斯合同（1889年），莫拉莱斯·贝穆德斯，卡塞雷斯有争议之再度执政（1894年），至联盟之内战使皮耶罗拉进入利马（1895年3月）止。'),
    P(1895, 1919, 'The Aristocratic Republic', '贵族共和国',
      'From the Coalition\'s victory (1895): Piérola\'s second presidency and the Civilista governments, sugar, cotton and rubber exports, Leguía\'s first '
      'term, Billinghurst and Benavides\'s coup (1914), Pardo\'s second term, until Leguía\'s coup (4 July 1919).',
      '自联盟获胜（1895年）起：皮耶罗拉之第二任期与文官党政府，蔗糖、棉花与橡胶出口，莱吉亚之首任，比林赫斯特与贝纳维德斯政变（1914年），帕尔多之第二任期，至莱吉亚政变（1919年7月4日）止。'),
    P(1919, 1930, 'Leguía\'s Oncenio', '莱吉亚之“十一年”',
      'From Leguía\'s coup (1919): the "Patria Nueva", the constitution of 1920, re-elections in 1924 and 1929, foreign loans and public works, the '
      'Salomón–Lozano Treaty and the return of Tacna (1929), until Sánchez Cerro\'s revolt (August 1930).',
      '自莱吉亚政变（1919年）起：“新祖国”，1920年宪法，1924年与1929年连任，外债与公共工程，萨洛蒙—洛萨诺条约与塔克纳归还（1929年），至桑切斯·塞罗起事（1930年8月）止。'),
    P(1930, 1939, 'Sánchez Cerro and Benavides', '桑切斯·塞罗与贝纳维德斯',
      'From Sánchez Cerro\'s revolt (1930): the juntas of 1930–1931 (D7 a), the election of 1931 and the persecution of APRA, the Trujillo rising (1932), '
      'the war with Colombia, Sánchez Cerro\'s murder (1933), Benavides appointed by Congress, the annulled election of 1936 and rule by decree, until '
      'Prado took office (8 December 1939).',
      '自桑切斯·塞罗起事（1930年）起：1930—1931年诸军政府（D7 a），1931年选举与迫害阿普拉党，特鲁希略起义（1932年），对哥伦比亚战争，桑切斯·塞罗遇刺（1933年），国会任命贝纳维德斯，'
      '1936年选举作废与以法令统治，至普拉多就职（1939年12月8日）止。',
      short=('the governments after Leguía\'s fall', '莱吉亚倒台后之政府')),
    P(1939, 1948, 'Prado and Bustamante', '普拉多与布斯塔曼特',
      'From Prado\'s presidency (1939): the war with Ecuador (1941) and the Rio Protocol, the Second World War, Bustamante\'s National Democratic Front '
      'with APRA, the Callao naval rising (3 October 1948), until Odría\'s coup (27–29 October 1948).',
      '自普拉多之总统任期（1939年）起：对厄瓜多尔战争（1941年）与里约议定书，第二次世界大战，布斯塔曼特与阿普拉党之全国民主阵线，卡亚俄海军起义（1948年10月3日），至奥德里亚政变（1948年10月27—29日）止。',
      short=('the elected governments of 1939–1948', '1939—1948年之民选政府')),
    P(1948, 1956, 'Odría\'s Ochenio', '奥德里亚之“八年”',
      'From Odría\'s coup (1948): the Military Junta, Haya de la Torre\'s asylum, Odría\'s unopposed election (1950; D8 a), the Internal Security Law and '
      'the export boom of the Korean War, until Prado took office (28 July 1956).',
      '自奥德里亚政变（1948年）起：军政府，阿亚·德拉托雷之政治庇护，奥德里亚无对手当选（1950年；D8 a），《内部安全法》与朝鲜战争带动之出口繁荣，至普拉多就职（1956年7月28日）止。',
      short=('the military regime of Odría', '奥德里亚之军政权')),
    P(1956, 1962, 'Prado\'s second presidency', '普拉多之第二任期',
      'From Prado\'s inauguration (1956): the "Convivencia" with APRA, the fishmeal boom, peasant land invasions, until the armed forces annulled the '
      'election of 1962 and deposed him (18 July 1962).',
      '自普拉多就职（1956年）起：与阿普拉党之“共处”，鱼粉繁荣，农民占地，至武装部队宣布1962年选举无效并将其废黜（1962年7月18日）止。',
      short=('Prado\'s civilian government', '普拉多之文人政府')),
    P(1962, 1963, 'The junta of 1962–1963', '1962—1963年军政府',
      'From the coup (1962): the institutional junta of Pérez Godoy and Lindley, the National Planning Institute, until the elections of June 1963 and '
      'Belaúnde\'s inauguration (28 July 1963).',
      '自政变（1962年）起：佩雷斯·戈多伊与林德利之体制性军政府，国家计划研究所，至1963年6月选举与贝朗德就职（1963年7月28日）止。',
      short=('the armed forces\' caretaker junta', '武装部队之看守军政府')),
    P(1963, 1968, 'Belaúnde\'s first presidency', '贝朗德之首任',
      'From Belaúnde\'s inauguration (1963): agrarian reform blocked by the APRA–UNO majority, the guerrillas of 1965, the devaluation of 1967 and the '
      'Act of Talara with the International Petroleum Company, until Velasco\'s coup (3 October 1968).',
      '自贝朗德就职（1963年）起：土地改革受阿普拉党与全国奥德里亚联盟之多数阻挠，1965年游击队，1967年货币贬值与同国际石油公司之《塔拉拉协议》，至贝拉斯科政变（1968年10月3日）止。',
      short=('Belaúnde\'s elected government', '贝朗德之民选政府')),
    P(1968, 1980, 'The Revolutionary Government of the Armed Forces', '武装部队革命政府',
      'From Velasco\'s coup (1968): the nationalisation of the IPC, the agrarian reform of 1969, Quechua made official (1975), Morales Bermúdez\'s '
      '"second phase" (1975), the Constituent Assembly and the constitution of 1979, until Belaúnde took office again (28 July 1980).',
      '自贝拉斯科政变（1968年）起：国际石油公司国有化，1969年土地改革，克丘亚语成为官方语言（1975年），莫拉莱斯·贝穆德斯之“第二阶段”（1975年），制宪大会与1979年宪法，至贝朗德再度就职（1980年7月28日）止。'),
    P(1980, 1992, 'The restored democracy', '恢复之民主',
      'From Belaúnde\'s second presidency (1980): the Shining Path\'s war, the debt crisis, García\'s nationalisation of the banks and hyperinflation, '
      'Fujimori\'s election (1990) and the "Fujishock", until the self-coup of 5 April 1992.',
      '自贝朗德第二任期（1980年）起：光辉道路之战争，债务危机，加西亚之银行国有化与恶性通胀，藤森当选（1990年）与“藤森冲击”，至1992年4月5日自我政变止。'),
    P(1992, 2000, 'Fujimori after the self-coup', '自我政变后之藤森',
      'From the self-coup (1992): Congress dissolved, Guzmán\'s capture, the constitution of 1993, re-election in 1995, the Cenepa war, the Japanese '
      'embassy siege, the disputed third election (2000) and the Vladivideos, until Fujimori\'s flight and removal (November 2000).',
      '自自我政变（1992年）起：解散国会，古斯曼被捕，1993年宪法，1995年连任，塞内帕战争，日本大使馆人质危机，有争议之第三次选举（2000年）与“弗拉迪录像”，至藤森出逃并被免职（2000年11月）止。',
      short=('Fujimori\'s authoritarian government', '藤森之威权政府')),
    P(2000, '', 'The governments since 2000', '2000年以来之政府',
      'From Paniagua\'s transitional government (2000): Toledo, García, Humala, the political crisis from 2016 with presidents removed or resigning '
      '(Kuczynski, Vizcarra, Merino, Castillo after his self-coup attempt, Boluarte, Jerí), Balcázar, and the election of Keiko Fujimori, inaugurated on '
      '28 July 2026 under a bicameral Congress; in office in November 2026.',
      '自帕尼亚瓜之过渡政府（2000年）起：托莱多，加西亚，乌马拉，2016年起之政治危机中总统接连被罢免或辞职（库琴斯基、比斯卡拉、梅里诺、自我政变未遂之卡斯蒂略、博卢阿尔特、赫里），巴尔卡萨尔，'
      '以及藤森庆子当选，2026年7月28日于两院制国会下就职；2026年11月仍在任。')],
    source=SRC[PER], reason='S349: nineteen phases by government type')
PH[ECU] = d.rephase(ECU, [
    P(1830, 1845, 'The Floreana', '弗洛雷斯时期',
      'From the secession (1830): Flores\'s presidency, the annexation and loss of Cauca (1830–1832), the Galápagos claimed (1832), the Chihuahuas war '
      'and Rocafuerte\'s presidency (1834–1839), Flores\'s second term and the "Charter of Slavery" of 1843, until the March Revolution in Guayaquil '
      '(6 March 1845).',
      '自分离（1830年）起：弗洛雷斯之总统任期，考卡之并入与丧失（1830—1832年），宣称拥有加拉帕戈斯群岛（1832年），“奇瓦瓦人”战争与罗卡富埃特之总统任期（1834—1839年），弗洛雷斯第二任期与1843年“奴隶宪章”，'
      '至瓜亚基尔三月革命（1845年3月6日）止。'),
    P(1845, 1859, 'The Marcist governments', '三月派政府',
      'From the March Revolution (1845): the provisional triumvirate, Roca, Noboa, Urbina\'s abolition of slavery (1851) and of Indian tribute (1857), '
      'Robles, until the Peruvian blockade of Guayaquil and the collapse of Robles\'s government (1859).',
      '自三月革命（1845年）起：临时三人执政，罗卡，诺沃亚，乌尔比纳废除奴隶制（1851年）与印第安人贡赋（1857年），罗夫莱斯，至秘鲁封锁瓜亚基尔、罗夫莱斯政府崩溃（1859年）止。'),
    P(1859, 1861, 'The crisis of 1859', '1859年危机',
      'From the collapse of Robles\'s government (1859): the Provisional Government in Quito, Franco\'s Guayaquil allied with Peru, the governments of '
      'Cuenca and Loja, the Mapasingue agreement, until García Moreno and Flores took Guayaquil (24 September 1860) and the convention made García Moreno '
      'president (1861).',
      '自罗夫莱斯政府崩溃（1859年）起：基多临时政府，与秘鲁结盟之弗朗哥之瓜亚基尔，昆卡与洛哈政府，马帕辛格协定，至加西亚·莫雷诺与弗洛雷斯攻取瓜亚基尔（1860年9月24日）、国民大会以加西亚·莫雷诺为总统（1861年）止。',
      short=('four rival governments', '四个对立政府')),
    P(1861, 1876, 'García Moreno', '加西亚·莫雷诺',
      'From García Moreno\'s presidency (1861): the Concordat (1862), the wars with Colombia, Carrión and Espinosa, García Moreno\'s coup (1869) and the '
      '"Black Charter", the consecration to the Sacred Heart (1873), his murder (6 August 1875) and Borrero\'s elected presidency, until Veintemilla\'s '
      'coup (8 September 1876) (D9 a).',
      '自加西亚·莫雷诺之总统任期（1861年）起：政教协定（1862年），对哥伦比亚之战，卡里翁与埃斯皮诺萨，加西亚·莫雷诺政变（1869年）与“黑色宪章”，献国于圣心（1873年），其遇刺（1875年8月6日）与博雷罗之民选总统任期，'
      '至温蒂米利亚政变（1876年9月8日）止（D9 a）。'),
    P(1876, 1883, 'Veintemilla', '温蒂米利亚',
      'From Veintemilla\'s coup (1876): his rule as Supreme Chief and president, the constitution of 1878, his self-proclamation as Supreme Chief (1882) '
      'and the Restoration war against him, until the fall of Guayaquil (9 July 1883) and the convention of October 1883.',
      '自温蒂米利亚政变（1876年）起：其以最高首领与总统身份之统治，1878年宪法，其再度自立为最高首领（1882年）与反对他之“复辟”战争，至瓜亚基尔陷落（1883年7月9日）与1883年10月之国民大会止。',
      short=('Veintemilla\'s dictatorship', '温蒂米利亚之独裁')),
    P(1883, 1895, 'The Progressive era', '进步时期',
      'From the convention of 1883: Caamaño, Flores Jijón and Cordero, Alfaro\'s montoneras, the "sale of the flag" scandal (1894), until Alfaro\'s '
      'Liberal Revolution (5 June 1895).',
      '自1883年国民大会起：卡马尼奥，弗洛雷斯·希洪与科尔德罗，阿尔法罗之游击队，“出卖国旗”丑闻（1894年），至阿尔法罗之自由派革命（1895年6月5日）止。'),
    P(1895, 1925, 'The Liberal State', '自由派国家',
      'From the Liberal Revolution (1895): Alfaro\'s two presidencies, the secular constitutions of 1897 and 1906, the Guayaquil–Quito railway (1908), the '
      'civil war of 1911–1912 and Alfaro\'s murder, Plaza and the plutocracy of the Guayaquil banks, the massacre of 15 November 1922, until the Julian '
      'Revolution (9 July 1925).',
      '自自由派革命（1895年）起：阿尔法罗之两任总统，1897年与1906年世俗宪法，瓜亚基尔—基多铁路（1908年），1911—1912年内战与阿尔法罗遇害，普拉萨与瓜亚基尔银行之财阀统治，1922年11月15日屠杀，'
      '至七月革命（1925年7月9日）止。'),
    P(1925, 1931, 'The Julian Revolution and Ayora', '七月革命与阿约拉',
      'From the young officers\' coup (1925): the two provisional government juntas (D10 a), Ayora as provisional president, the Kemmerer mission and the '
      'Central Bank, the constitution of 1929, until the army forced Ayora out (24 August 1931).',
      '自青年军官政变（1925年）起：两届临时政府委员会（D10 a），阿约拉任临时总统，凯默勒使团与中央银行，1929年宪法，至军队迫阿约拉去职（1931年8月24日）止。',
      short=('the juntas and Ayora\'s reforms', '委员会与阿约拉之改革')),
    P(1931, 1935, 'The crisis governments', '危机政府',
      'From Ayora\'s fall (1931): acting presidents, Bonifaz\'s disqualification and the Four Days\' War in Quito (August–September 1932), Martínez Mera, '
      'Velasco Ibarra\'s first presidency and his attempt to dissolve Congress, until the army deposed him (August 1935).',
      '自阿约拉倒台（1931年）起：代理总统，博尼法斯被取消资格与基多“四日战争”（1932年8—9月），马丁内斯·梅拉，贝拉斯科·伊瓦拉首任及其解散国会之企图，至军队将其废黜（1935年8月）止。',
      short=('the unstable governments of 1931–1935', '1931—1935年之不稳定政府')),
    P(1935, 1938, 'The Supreme Chiefs', '最高首领',
      'From the army\'s choice of Páez (1935): his rule by decree and the Law of Social Security, the army\'s removal of Páez for Enríquez Gallo (October '
      '1937) and his Labour Code, until the constituent assembly of August 1938 (D11 a).',
      '自军队选立派斯（1935年）起：其以法令统治与《社会保障法》，军队以恩里克斯·加略取代派斯（1937年10月）及其《劳动法典》，至1938年8月制宪大会止（D11 a）。',
      short=('the army\'s Supreme Chiefs', '军队拥立之最高首领')),
    P(1938, 1948, 'Arroyo del Río and Velasco', '阿罗约·德尔里奥与贝拉斯科',
      'From the constituent assembly (1938): Mosquera and the acting presidents, Arroyo del Río, the war with Peru (1941) and the Rio Protocol (1942), "La '
      'Gloriosa" (May 1944), Velasco\'s second presidency and his dictatorship of 1946, Mancheno\'s coup (1947), until Galo Plaza took office (1 September '
      '1948).',
      '自制宪大会（1938年）起：莫斯克拉与代理总统，阿罗约·德尔里奥，对秘鲁战争（1941年）与里约议定书（1942年），“光荣革命”（1944年5月），贝拉斯科第二任期及其1946年独裁，曼切诺政变（1947年），'
      '至加洛·普拉萨就职（1948年9月1日）止。'),
    P(1948, 1963, 'The democratic years', '民主时期',
      'From Galo Plaza\'s presidency (1948): the banana boom, the first constitutional successions since the 1920s (Velasco 1952, Ponce 1956, Velasco '
      '1960), Arosemena Monroy\'s succession (1961), until the military junta deposed him (11 July 1963).',
      '自加洛·普拉萨之总统任期（1948年）起：香蕉繁荣，20世纪20年代以来首次宪政交接（1952年贝拉斯科、1956年蓬塞、1960年贝拉斯科），阿罗塞梅纳·蒙罗伊继任（1961年），至军政府将其废黜（1963年7月11日）止。'),
    P(1963, 1966, 'The junta of 1963–1966', '1963—1966年军政府',
      'From the coup (1963): the Military Government Junta of Castro Jijón, the agrarian reform of 1964 and the ban on the Communist Party, until the '
      'junta fell to protests (29 March 1966).',
      '自政变（1963年）起：卡斯特罗·希洪之军政府，1964年土地改革与取缔共产党，至军政府因抗议倒台（1966年3月29日）止。',
      short=('the military junta', '军政府')),
    P(1966, 1972, 'Yerovi, Arosemena and Velasco', '耶罗维、阿罗塞梅纳与贝拉斯科',
      'From the junta\'s fall (1966): Yerovi\'s interim, Otto Arosemena and the constitution of 1967, Velasco Ibarra\'s fifth presidency and his self-coup '
      '(22 June 1970), until the army deposed him (15 February 1972).',
      '自军政府倒台（1966年）起：耶罗维之临时政府，奥托·阿罗塞梅纳与1967年宪法，贝拉斯科·伊瓦拉第五任期及其自我政变（1970年6月22日），至军队将其废黜（1972年2月15日）止。',
      short=('civilian governments between the juntas', '两届军政府之间之文人政府')),
    P(1972, 1979, 'The military governments', '军政府时期',
      'From the Carnavalazo (1972): Rodríguez Lara\'s Nationalist Revolutionary Government and the oil boom, OPEC membership, the Supreme Council of '
      'Government (1976), the referendum on the constitution of 1978, until Roldós took office (10 August 1979).',
      '自“狂欢节政变”（1972年）起：罗德里格斯·拉腊之民族主义革命政府与石油繁荣，加入欧佩克，最高政府委员会（1976年），1978年宪法公投，至罗尔多斯就职（1979年8月10日）止。',
      short=('the armed forces\' governments', '武装部队之政府')),
    P(1979, 2007, 'The return to democracy', '回归民主',
      'From Roldós\'s inauguration (1979): his death and Hurtado, the Paquisha war (1981), Febres Cordero and Borja, the Cenepa war and the peace of 1998, '
      'Bucaram\'s removal (1997), the banking crisis and dollarisation, the coup of 21 January 2000, Gutiérrez\'s fall (2005), until Correa took office '
      '(15 January 2007).',
      '自罗尔多斯就职（1979年）起：其死后之乌尔塔多，帕基沙战争（1981年），费夫雷斯·科尔德罗与博尔哈，塞内帕战争与1998年和约，布卡拉姆被罢免（1997年），银行危机与美元化，2000年1月21日政变，'
      '古铁雷斯倒台（2005年），至科雷亚就职（2007年1月15日）止。'),
    P(2007, 2017, 'Correa\'s Citizens\' Revolution', '科雷亚之“公民革命”',
      'From Correa\'s inauguration (2007): the Constituent Assembly and the constitution of 2008, the default on foreign debt, the police revolt of 30 '
      'September 2010, re-elections in 2009 and 2013 and the concentration of power, until Moreno took office (24 May 2017).',
      '自科雷亚就职（2007年）起：制宪大会与2008年宪法，外债违约，2010年9月30日警察叛乱，2009年与2013年连任及权力集中，至莫雷诺就职（2017年5月24日）止。'),
    P(2017, '', 'Moreno, Lasso and Noboa', '莫雷诺、拉索与诺沃亚',
      'From Moreno\'s inauguration (2017): the break with Correa, the protests of 2019, Lasso\'s "muerte cruzada" (2023), Noboa\'s election and the internal '
      'armed conflict declared against the gangs (January 2024), his re-election (2025), the rejected referendum of November 2025 and his leave for the '
      'local elections of November 2026; in office in November 2026.',
      '自莫雷诺就职（2017年）起：与科雷亚决裂，2019年抗议，拉索之“交叉死亡”（2023年），诺沃亚当选并对帮派宣布国内武装冲突（2024年1月），其连任（2025年），2025年11月公投被否决，'
      '以及为2026年11月地方选举请假；2026年11月仍在任。',
      short=('the governments from 2017', '2017年起之政府'))],
    source=SRC[ECU], reason='S349: eighteen phases by government type')

# ------------------------------------------------------------------ 3. the Free Province of Guayaquil (C033; D12 a)
GYSRC = X2(W, ECW, WSE, XIN)
GYQ = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Free Province of Guayaquil', name_zh='瓜亚基尔自由省',
                               founder_en='José Joaquín de Olmedo', founder_zh='何塞·华金·德奥尔梅多', present_day_codes='ECU;PER',
                               enwiki='Free Province of Guayaquil', wikidata='Q3892131'),
    spans=[dict(start=1820, end=1822, start_precision=XA, end_precision=XA, certainty=CT, source=GYSRC,
        note_en=TAG[0] + 'The Free Province of Guayaquil (S345 C033): the city rose against the Spanish governor on 9 October 1820 and declared the province '
        'independent; an electoral college of 57 deputies of its towns adopted the Provisional Regulation of Government (8–11 November 1820: "the province of '
        'Guayaquil is free and independent", with no king named; S51) and elected José Joaquín de Olmedo president of a Superior Government Junta of three, '
        'with Rafael Ximena and Francisco María Roca (D12 a). It held the coast from Esmeraldas to Tumbes, raised the Protective Division of Quito and, with '
        'Sucre\'s Colombian auxiliaries (1821), won at Yaguachi and shared in Pichincha (24 May 1822), outside Colombia and Peru (I1, I3: about 21 months). '
        'The stored start is the rising (no earlier start is claimed: the royalist province belonged to the Audiencia of Quito, A0827). Ends when Bolívar '
        'entered the city with his army (11 July 1822), took the political and military command (13 July) and had the electoral college vote the annexation '
        'to Colombia (31 July 1822; P00960); Olmedo went into exile. The province did not live on, so no later end is recorded. Evidence tier A (I4 v1.24).',
        note_zh=TAG[1] + '瓜亚基尔自由省（S345 C033）：该城于1820年10月9日起事反对西班牙总督并宣布本省独立；由各镇57名代表组成之选举团通过《临时政府条例》（1820年11月8—11日：“瓜亚基尔省自由独立”，'
        '未称国王；S51），选举何塞·华金·德奥尔梅多为三人最高政府委员会主席，与拉斐尔·希梅纳、弗朗西斯科·玛丽亚·罗卡同任（D12 a）。其据有自埃斯梅拉达斯至通贝斯之海岸，组建基多保护师，'
        '并与苏克雷之哥伦比亚援军（1821年）赢得亚瓜奇之战、参与皮钦查之战（1822年5月24日），独立于哥伦比亚与秘鲁之外（I1、I3：约二十一个月）。所存起始即起事（未有更早之起始：保王派之该省隶属基多检审法院，'
        'A0827）。止于玻利瓦尔率军入城（1822年7月11日），掌政治与军事指挥权（7月13日），并令选举团表决并入哥伦比亚（1822年7月31日；P00960）；奥尔梅多流亡。该省未延续，故不另记其后之终止。证据等级A（I4 v1.24）。')],
    phases=[P(1820, 1822, 'Olmedo\'s free province', '奥尔梅多之自由省',
              'From the rising of 9 October 1820: the electoral college and the Provisional Regulation, the Protective Division of Quito, the defeats at '
              'Huachi and Tanizahua and the victory of Yaguachi with Sucre (1821), Pichincha (1822), until Bolívar\'s takeover and the annexation to Colombia '
              '(July 1822).',
              '自1820年10月9日起事起：选举团与《临时条例》，基多保护师，瓦奇与塔尼萨瓦之败及与苏克雷共同赢得亚瓜奇之战（1821年），皮钦查之战（1822年），至玻利瓦尔接管与并入哥伦比亚（1822年7月）止。',
              short=('the whole polity, two years', '政体之全部，两年'))],
    ratings={}, source=GYSRC, reason_en='S349 D12 a: added (S345 C033)')
SRC[GYQ] = GYSRC
ALL = OLD + [GYQ]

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
PRES, PROT, SGJ, DIC, PGC, SCH, PROV, INT, SDIR, SPROT, PPJ, PJ, PTRI, PSGJ = (
    'title.president', 'title.protector', 'title.president_of_the_supreme_governing_junta', 'title.dictator_ducaizhe', 'title.president_of_the_governing_council',
    'title.supreme_chief', 'title.provisional_president', 'title.interim_president', 'title.supreme_director', 'title.supreme_protector',
    'title.president_of_the_provisional_junta', 'title.president_of_government_junta', 'title.president_of_the_triumvirate',
    'title.president_of_the_superior_governing_junta')
U1 = 'acting for under a month, not entered (W1 acting rule)'

# --- the Peruvian Republic, 1821–1836 (D1 a, D2 a, D3 a)
chk(PE1, 'R017297', 1821, 1822, CT, 'Protector of Peru by his decree of 3 August 1821 to 20 September 1822, when he resigned before the Constituent Congress; Torre Tagle '
    'governed as Supreme Delegate while he was away at Guayaquil (January–August 1822)', '依其1821年8月3日之法令任秘鲁护国公，至1822年9月20日于制宪国会前辞职；其赴瓜亚基尔期间由托雷·塔格莱以最高代表身份主政'
    '（1822年1—8月）', PROT, alt_name_en='José Francisco de San Martín y Matorras', alt_name_zh='何塞·弗朗西斯科·德圣马丁—马托拉斯')
chk(PE1, 'R017298', 1822, 1823, CT, 'President of the Supreme Governing Junta named by Congress, 21/22 September 1822 – 27 February 1823, with Felipe Antonio Alvarado and '
    'Manuel Salazar y Baquíjano (D1 a); removed by the army\'s Balconcillo mutiny', '国会任命之最高执政委员会主席，1822年9月21/22日—1823年2月27日，委员为费利佩·安东尼奥·阿尔瓦拉多与'
    '曼努埃尔·萨拉萨尔—巴基哈诺（D1 a）；为军队之巴尔孔西略兵变所罢', SGJ, alt_name_en='José Domingo de la Merced de La Mar y Cortázar', alt_name_zh='何塞·多明戈·德拉梅塞德·德拉马尔—科塔萨尔')
chk(PE1, 'R017299', 1823, 1823, CT, 'First president of Peru, imposed on Congress by the army, 28 February – 23 June 1823; deposed by Congress, he held out in Trujillo to '
    '25 November 1823 (WorldStatesmen); Sucre (WorldStatesmen) and Francisco Valdivieso (enwiki) held the executive in Lima for some weeks after his deposition, not entered',
    '秘鲁首任总统，由军队强加于国会，1823年2月28日—6月23日；为国会罢黜后据特鲁希略至1823年11月25日（WorldStatesmen）；其被黜后苏克雷（WorldStatesmen）与弗朗西斯科·巴尔迪维索（英文维基）'
    '在利马掌行政权数周，不录', PRES, alt_name_en='José Mariano de la Riva Agüero y Sánchez Boquete', alt_name_zh='何塞·马里亚诺·德拉里瓦·阿圭罗—桑切斯·博克特')
chk(PE1, 'R017300', 1823, 1824, CT, 'Supreme political and military chief from 20 July 1823 (WorldStatesmen), president named by Congress 16 August 1823 – 10/18 February '
    '1824, when Congress gave Bolívar dictatorial powers; went over to the royalists at Callao', '自1823年7月20日起任最高政治与军事首领（WorldStatesmen），1823年8月16日由国会任命为总统，'
    '至1824年2月10/18日国会授玻利瓦尔独裁权；后投奔卡亚俄之保王派', PRES, alt_name_en='José Bernardo de Tagle y Portocarrero, marqués de Torre Tagle',
    alt_name_zh='何塞·贝尔纳多·德塔格莱—波托卡雷罗，托雷·塔格莱侯爵')
chk(PE1, 'R017301', 1824, 1826, CT, 'Dictator by the Congress\'s decree of 10 February 1824, from 10 February 1825 "in charge of the Supreme Command"; left Peru in September '
    '1826 (WorldStatesmen to 30 November 1826; enwiki to 27 January 1827, when Lima repudiated his Lifetime Constitution)', '依国会1824年2月10日法令任独裁者，1825年2月10日起“掌最高统帅权”；'
    '1826年9月离开秘鲁（WorldStatesmen作至1826年11月30日；英文维基作至1827年1月27日利马废弃其《终身宪法》之日）', DIC,
    alt_name_en='Simón José Antonio de la Santísima Trinidad Bolívar y Palacios', alt_name_zh='西蒙·何塞·安东尼奥·德拉桑蒂西玛·特立尼达·玻利瓦尔—帕拉西奥斯')
chk(PE1, 'R017302', 1826, 1827, PB, 'President of the Council of Government left by Bolívar, from 3 September 1826 (WorldStatesmen; enwiki from 27 January 1827) to 9 June '
    '1827, governing in his name until Lima repudiated the Lifetime Constitution (27 January 1827); later Supreme Protector of the Confederation (R017769)',
    '玻利瓦尔所留政府委员会主席，自1826年9月3日（WorldStatesmen；英文维基作1827年1月27日）至1827年6月9日，以其名义施政，至利马废弃《终身宪法》（1827年1月27日）；后任邦联最高护国公（R017769）',
    PGC, acting=T, alt_name_en='José Andrés de Santa Cruz Villavicencio y Calahumana', alt_name_zh='何塞·安德烈斯·德圣克鲁斯·比利亚维森西奥—卡拉乌马纳')
add(PE1, 'Manuel Salazar y Baquíjano', '曼努埃尔·萨拉萨尔—巴基哈诺', 1827, 1827, PB, 'Vice-president, acting president 9 June – 22 August 1827 until La Mar, elected by '
    'Congress, reached Lima (WorldStatesmen; enwiki dates La Mar from 9 June)', '副总统，代理总统，1827年6月9日—8月22日，至国会选出之拉马尔抵达利马（WorldStatesmen；英文维基作拉马尔6月9日就任）',
    PRES, acting=T, alt_name_en='Manuel José de Salazar y Baquíjano, conde de Vista Florida', alt_name_zh='曼努埃尔·何塞·德萨拉萨尔—巴基哈诺，比斯塔弗洛里达伯爵')
chk(PE1, 'R017303', 1827, 1829, CT, 'Elected by Congress 9 June 1827, in office 22 August 1827 – 6/7 June 1829; led the war against Gran Colombia and was deposed by '
    'Gutiérrez de la Fuente after Tarqui', '1827年6月9日由国会选出，1827年8月22日—1829年6月6/7日在任；领导对大哥伦比亚之战，塔尔基之战后为古铁雷斯·德拉富恩特所废', PRES,
    alt_name_en='José Domingo de la Merced de La Mar y Cortázar', alt_name_zh='何塞·多明戈·德拉梅塞德·德拉马尔—科塔萨尔')
add(PE1, 'Antonio Gutiérrez de la Fuente', '安东尼奥·古铁雷斯·德拉富恩特', 1829, 1829, CT, 'Provisional Supreme Chief after deposing La Mar, 6 June – 31 August/1 September '
    '1829 (enwiki; WorldStatesmen)', '废黜拉马尔后任临时最高首领，1829年6月6日—8月31日/9月1日（英文维基；WorldStatesmen）', SCH)
chk(PE1, 'R017304', 1829, 1833, CT, 'Provisional president from 31 August/1 September 1829, elected by Congress (December 1829), to the end of his term (19/20 December 1833)',
    '自1829年8月31日/9月1日起任临时总统，由国会选出（1829年12月），至任期届满（1833年12月19/20日）', PRES, alt_name_en='Agustín Gamarra y Messía', alt_name_zh='奥古斯丁·加马拉—梅西亚')
chk(PE1, 'R017305', 1833, 1836, CT, 'Provisional president chosen by the National Convention, 20/21 December 1833 – 11 August 1836 (WorldStatesmen; D2 a): driven from Lima by '
    'Bermúdez (January 1834) and restored, he lost Lima to Salaverry (February 1835) and called in Santa Cruz from the south; enwiki counts three terms (to 4 January 1834, '
    '29 January 1834 – 25 February 1835, 8 January – 3 August 1836); then provisional president of North Peru (X1526)', '国民大会选出之临时总统，1833年12月20/21日—1836年8月11日'
    '（WorldStatesmen；D2 a）：1834年1月为贝穆德斯逐出利马后复位，1835年2月为萨拉韦里夺去利马，自南方召来圣克鲁斯；英文维基分为三任（至1834年1月4日、1834年1月29日—1835年2月25日、'
    '1836年1月8日—8月3日）；其后任北秘鲁临时总统（X1526）', PROV, alt_name_en='Luis José de las Mercedes de Orbegoso y Moncada Galindo', alt_name_zh='路易斯·何塞·德拉斯梅塞德斯·德奥尔贝戈索—蒙卡达·加林多')
add(PE1, 'Pedro Pablo Bermúdez', '佩德罗·巴勃罗·贝穆德斯', 1834, 1834, DP, 'Provisional Supreme Chief proclaimed by Gamarra\'s party, 4 January 1834, holding Lima to 28 '
    'January and the centre in rebellion to 24 April 1834, when his army embraced Orbegoso\'s at Maquinhuayo (enwiki; WorldStatesmen); a rival to R017305 (D2 a)',
    '加马拉派拥立之临时最高首领，1834年1月4日起，据利马至1月28日，据中部叛乱至1834年4月24日其军与奥尔贝戈索军于马金瓦约相拥和解（英文维基；WorldStatesmen）；与R017305对立（D2 a）',
    SCH, alt_name_en='Pedro Pablo Bermúdez Ascarza', alt_name_zh='佩德罗·巴勃罗·贝穆德斯·阿斯卡萨')
chk(PE1, 'R017306', 1835, 1836, DP, 'Supreme Chief after his coup at Callao, 23/25 February 1835, holding Lima and the north until Santa Cruz beat him at Socabaya (7 '
    'February 1836); shot 18 February 1836; a rival to Orbegoso, who held the south (D2 a)', '于卡亚俄政变后任最高首领，1835年2月23/25日起，据利马与北方，至圣克鲁斯于索卡巴亚将其击败'
    '（1836年2月7日）；1836年2月18日被枪决；与据南方之奥尔贝戈索对立（D2 a）', SCH, alt_name_en='Felipe Santiago de Salaverry del Solar', alt_name_zh='费利佩·圣地亚哥·德萨拉韦里·德尔索拉尔')
drop(PE1, 'R017307', 'D3 a: Santa Cruz ruled Peru in 1836 as Supreme Protector of the South-Peruvian State (from 17 March) and the North-Peruvian State (from 16 August), '
     'the members of the confederation (X1526), and then as Supreme Protector of the Peru–Bolivian Confederation (R017769); he was never president of the Peruvian Republic')

# --- the Peru–Bolivian Confederation (D4 a)
chk(PBC, 'R017769', 1836, 1839, CT, 'Supreme Protector of the South-Peruvian (17 March 1836) and North-Peruvian States (16 August 1836) and of the confederation proclaimed on '
    '28 October 1836 (the title confirmed by the Pact of Tacna, 1 May 1837, never ratified), while president of Bolivia; resigned 20 February 1839 after Yungay; the '
    'provisional presidents of the two Peruvian states (Orbegoso, Riva-Agüero; Herrera, Tristán) are not entered (members, X1526)', '南秘鲁国（1836年3月17日）与北秘鲁国'
    '（1836年8月16日）及1836年10月28日宣布成立之邦联之最高护国公（此衔经1837年5月1日《塔克纳条约》确认，该约未获批准），同时任玻利维亚总统；永盖之战后于1839年2月20日辞职；'
    '两秘鲁国之临时总统（奥尔贝戈索、里瓦—阿圭罗；埃雷拉、特里斯坦）不录（成员，X1526）', SPROT, alt_name_en='José Andrés de Santa Cruz Villavicencio y Calahumana',
    alt_name_zh='何塞·安德烈斯·德圣克鲁斯·比利亚维森西奥—卡拉乌马纳')

# --- the Free Province of Guayaquil (D12 a)
add(GYQ, 'José Joaquín de Olmedo', '何塞·华金·德奥尔梅多', 1820, 1822, CT, 'Political Chief from the rising (9 October 1820), president of the Superior Government Junta '
    'elected by the electoral college 8 November 1820 – 13 July 1822, with Rafael Ximena and Francisco María Roca as triumvirs (D12 a); José Gregorio Escobedo presided over '
    'the provisional junta of 14 October – 8 November 1820 (WorldStatesmen), under a month; Bolívar took the command 13–31 July 1822, under a month, not entered',
    '自起事（1820年10月9日）起任政治首领，1820年11月8日—1822年7月13日任选举团选出之最高政府委员会主席，拉斐尔·希梅纳与弗朗西斯科·玛丽亚·罗卡为同僚（D12 a）；1820年10月14日—11月8日'
    '由何塞·格雷戈里奥·埃斯科贝多主持临时委员会（WorldStatesmen），不足一个月；1822年7月13—31日玻利瓦尔接掌指挥权，不足一个月，不录', PSGJ,
    alt_name_en='José Joaquín Eufrasio de Olmedo y Maruri', alt_name_zh='何塞·华金·欧夫拉西奥·德奥尔梅多—马鲁里')

# --- the Republic of Peru, 1838– (enwiki "List of presidents of Peru" against WorldStatesmen "Peru"; presidents only, D5 a)
for rid, s, e, act, cert, title, nen, nzh in [
        ('R024208', 1838, 1839, F, CT, PROV, 'Provisional president proclaimed by an open cabildo in Lima, 24 August 1838, with the United Restoration Army, to 15 August 1839 '
         '(enwiki; WorldStatesmen counts his provisional presidency to 11 July 1840 and one term to 1841)', '1838年8月24日偕联合复国军于利马由公开市政会议推举之临时总统，至1839年8月15日'
         '（英文维基；WorldStatesmen将其临时总统任期计至1840年7月11日，并计为至1841年之一任）'),
        ('R018094', 1839, 1841, F, CT, PRES, 'President under the constitution of Huancayo, 15 August 1839 – killed at Ingavi, 18 November 1841; Vivanco\'s rising in Arequipa '
         '(January–May 1841) not entered', '依万卡约宪法任总统，1839年8月15日—1841年11月18日阵亡于因加维；比万科于阿雷基帕之起事（1841年1—5月）不录'),
        ('R018095', 1841, 1842, T, CT, INT, 'President of the Council of State, acting head of state 18 November 1841 – 16 August 1842, deposed by Torrico', '国务会议主席，代理国家元首，'
         '1841年11月18日—1842年8月16日，为托里科所废'),
        ('R018096', 1842, 1842, F, CT, SCH, 'Supreme Chief after his coup, 16 August – 17/19 October 1842, beaten by Vidal at Agua Santa', '政变后任最高首领，1842年8月16日—10月17/19日，'
         '于阿瓜桑塔为比达尔所败'),
        ('R018097', 1842, 1843, T, CT, INT, 'Second vice-president of the Council of State, in rebellion from July 1842, acting head of state 17/19 October 1842 – 15/16 March 1843; '
         'Justo Figuerola acted four days after him, not entered', '国务会议第二副主席，1842年7月起叛乱，1842年10月17/19日—1843年3月15/16日代理国家元首；其后胡斯托·菲格罗拉代理四日，不录'),
        ('R018098', 1843, 1844, F, CT, SDIR, 'Supreme Director, 20 March 1843 – 17 June 1844 in Lima (enwiki to 22 July 1844, his defeat at Carmen Alto)', '最高督政官，1843年3月20日—1844年6月17日'
         '在利马（英文维基作至1844年7月22日卡门阿尔托之败）'),
        ('R018099', 1844, 1844, F, CT, SCH, 'Political and military chief in Lima during Vivanco\'s absence, 17 June – 10 August 1844 (the "Semana Magna")', '比万科离京期间任利马政治与军事首领，'
         '1844年6月17日—8月10日（“伟大一周”）'),
        ('R018100', 1844, 1844, T, CT, INT, 'Acting head of state 10/11 August – 7 October 1844', '代理国家元首，1844年8月10/11日—10月7日'),
        ('R018101', 1844, 1845, T, CT, INT, 'President of the Council of State, acting head of state again 7 October 1844 – 20 April 1845, until Castilla\'s election', '国务会议主席，'
         '1844年10月7日—1845年4月20日再度代理国家元首，至卡斯蒂利亚当选'),
        ('R018102', 1845, 1851, F, CT, PRES, 'President 20 April 1845 – 20 April 1851 (first time)', '总统，1845年4月20日—1851年4月20日（第一次）'),
        ('R018103', 1851, 1855, F, CT, PRES, 'President 20 April 1851 – 5 January 1855, overthrown by the Liberal Revolution (La Palma); Elías\'s rising of December 1853, under '
         'a month, not entered', '总统，1851年4月20日—1855年1月5日，为自由派革命（拉帕尔马之战）推翻；1853年12月埃利亚斯起事不足一个月，不录'),
        ('R018104', 1855, 1862, F, CT, PRES, 'Provisional president (in rebellion from 1 May 1854) from 5 January 1855, constitutional president from 24 October 1858 to 24 October 1862 '
         '(second time)', '自1855年1月5日起任临时总统（1854年5月1日起叛乱），1858年10月24日起任宪政总统，至1862年10月24日（第二次）'),
        ('R018105', 1862, 1863, F, CT, PRES, 'President 24 October 1862 – his death, 3 April 1863', '总统，1862年10月24日—1863年4月3日去世'),
        ('R018106', 1863, 1863, T, CT, INT, 'Second vice-president, acting president 9 April – 5 August 1863 until Pezet returned from Europe', '第二副总统，代理总统，1863年4月9日—8月5日，至佩塞特自欧洲归国'),
        ('R018107', 1863, 1865, F, CT, PRES, 'First vice-president succeeding San Román, 5 August 1863 – 8 November 1865, overthrown after the Vivanco–Pareja Treaty with Spain; '
         'Diez Canseco acted 8–28 November 1865, under a month, not entered', '第一副总统继圣罗曼之位，1863年8月5日—1865年11月8日，因与西班牙之比万科—帕雷哈条约被推翻；迪埃斯·坎塞科'
         '1865年11月8—28日代理，不足一个月，不录'),
        ('R018108', 1865, 1868, F, CT, SCH, 'Provisional Supreme Chief after taking Lima, 28 November 1865 – 15 February 1867, then president under the constitution of 1867 to 7 '
         'January 1868, when the risings of Arequipa and Chiclayo forced him out', '攻取利马后任临时最高首领，1865年11月28日—1867年2月15日，其后依1867年宪法任总统至1868年1月7日，因阿雷基帕与奇克拉约起事被迫去职'),
        ('R018109', 1868, 1868, T, CT, INT, 'Acting president 7 January – 2 August 1868 (in rebellion from September 1867), until Balta\'s election', '代理总统，1868年1月7日—8月2日（1867年9月起叛乱），至巴尔塔当选'),
        ('R018110', 1868, 1872, F, CT, PRES, 'President 2 August 1868 – 22 July 1872, deposed and killed in the Gutiérrez brothers\' coup; Tomás Gutiérrez (4 days) and Mariano '
         'Herencia Zevallos (7 days) not entered', '总统，1868年8月2日—1872年7月22日，于古铁雷斯兄弟政变中被废并遇害；托马斯·古铁雷斯（四日）与马里亚诺·埃伦西亚·塞瓦略斯（七日）不录'),
        ('R018111', 1872, 1876, F, CT, PRES, 'Civilista Party; the first civilian president, 2 August 1872 – 2 August 1876', '文官党；首位文人总统，1872年8月2日—1876年8月2日'),
        ('R018112', 1876, 1879, F, CT, PRES, 'President 2 August 1876 – 18/23 December 1879, when he left for Europe during the War of the Pacific (second time); La Puerta acted '
         'five days, not entered', '总统，1876年8月2日—1879年12月18/23日，太平洋战争中赴欧洲（第二次）；拉普埃尔塔代理五日，不录'),
        ('R018113', 1879, 1881, F, CT, SCH, 'Supreme Chief after his coup, 23 December 1879 ("supreme chief and protector of the indigenous race" from May 1880); after the fall of '
         'Lima he governed from the interior and resigned 28 November/28 December 1881', '政变后任最高首领，1879年12月23日起（1880年5月起称“最高首领兼原住民保护者”）；利马陷落后自内地治理，'
         '1881年11月28日/12月28日辞职'),
        ('R018114', 1881, 1881, F, PB, PROV, 'Provisional president chosen by notables at Magdalena under the Chilean occupation, 12 March 1881 (WorldStatesmen) – his arrest and '
         'deportation by the Chileans, 6 November 1881; a rival to Piérola until July 1881', '智利占领下由名流于马格达莱纳推举之临时总统，1881年3月12日（WorldStatesmen）—1881年11月6日为智利人逮捕并押解出境；'
         '至1881年7月与皮耶罗拉对立'),
        ('R018115', 1881, 1883, T, PB, INT, 'First vice-president, acting president for the deported García Calderón from Cajamarca and Arequipa, 6/15 November 1881 – 28 October 1883 '
         '(WorldStatesmen; enwiki to 28 October 1882)', '第一副总统，自卡哈马卡与阿雷基帕代被押解之加西亚·卡尔德龙任总统，1881年11月6/15日—1883年10月28日（WorldStatesmen；英文维基作至1882年10月28日）'),
        ('R018116', 1882, 1885, F, PB, PRES, 'Supreme Chief of the north from 31 August 1882 (enwiki from 30 December 1882, "Regenerator President"), signed the Treaty of Ancón '
         '(1883) and was recognised by Chile, provisional president from 1 March 1884 to his resignation, 3 December 1885', '自1882年8月31日起任北方最高首领（英文维基作1882年12月30日起，“复兴总统”），'
         '签署安孔条约（1883年）并获智利承认，1884年3月1日起任临时总统至1885年12月3日辞职'),
        ('R018117', 1885, 1886, T, CT, INT, 'President of the Council of Ministers, acting head of state 3 December 1885 – 3 June 1886', '部长会议主席，代理国家元首，1885年12月3日—1886年6月3日'),
        ('R018118', 1886, 1890, F, CT, PRES, 'Constitutional Party; president 3 June 1886 – 10 August 1890 (first time)', '立宪党；总统，1886年6月3日—1890年8月10日（第一次）'),
        ('R018119', 1890, 1894, F, CT, PRES, 'Constitutional Party; president 10 August 1890 – his death, 1 April 1894', '立宪党；总统，1890年8月10日—1894年4月1日去世'),
        ('R018120', 1894, 1894, T, CT, INT, 'Second vice-president, acting president 1 April – 10 August 1894', '第二副总统，代理总统，1894年4月1日—8月10日'),
        ('R018121', 1894, 1895, F, CT, PRES, 'President 10 August 1894 – 20 March 1895 (second time), after a disputed election; resigned when the Coalition took Lima', '总统，'
         '1894年8月10日—1895年3月20日（第二次），经有争议之选举；联盟攻入利马后辞职'),
        ('R018122', 1895, 1895, F, CT, PJ, 'Civilista Party; president of the governing junta 20 March – 8 September 1895', '文官党；执政委员会主席，1895年3月20日—9月8日'),
        ('R018123', 1895, 1899, F, CT, PRES, 'Democratic Party; president 8 September 1895 – 8 September 1899 (second time)', '民主党；总统，1895年9月8日—1899年9月8日（第二次）'),
        ('R018124', 1899, 1903, F, CT, PRES, 'Civilista and Democratic parties; president 8 September 1899 – 8 September 1903', '文官党与民主党；总统，1899年9月8日—1903年9月8日'),
        ('R018125', 1903, 1904, F, CT, PRES, 'Civilista Party; president 8 September 1903 – his death, 7 May 1904', '文官党；总统，1903年9月8日—1904年5月7日去世'),
        ('R018126', 1904, 1904, T, CT, INT, 'Second vice-president, acting president 18 April/7 May – 24 September 1904', '第二副总统，代理总统，1904年4月18日/5月7日—9月24日'),
        ('R018127', 1904, 1908, F, CT, PRES, 'Civilista Party; president 24 September 1904 – 24 September 1908 (first time)', '文官党；总统，1904年9月24日—1908年9月24日（第一次）'),
        ('R018128', 1908, 1912, F, CT, PRES, 'Civilista Party; president 24 September 1908 – 24 September 1912 (first time)', '文官党；总统，1908年9月24日—1912年9月24日（第一次）'),
        ('R018129', 1912, 1914, F, CT, PRES, 'Democratic Party; president 24 September 1912 – deposed by Benavides, 4 February 1914', '民主党；总统，1912年9月24日—1914年2月4日为贝纳维德斯所废'),
        ('R018130', 1914, 1915, F, CT, PJ, 'President of the government junta after his coup, 4 February 1914, provisional president from 15 May 1914 to 18 August 1915 (first time)',
         '政变后任政府委员会主席，1914年2月4日起，1914年5月15日起任临时总统至1915年8月18日（第一次）'),
        ('R018131', 1915, 1919, F, CT, PRES, 'Civilista Party; president 18 August 1915 – deposed by Leguía, 4 July 1919 (second time)', '文官党；总统，1915年8月18日—1919年7月4日为莱吉亚所废（第二次）'),
        ('R018132', 1919, 1930, F, CT, PRES, 'Provisional president after his coup, 4 July 1919, constitutional from 12 October 1919, re-elected 1924 and 1929, to his overthrow, 25 '
         'August 1930 (second time); Manuel María Ponce\'s junta (two days) not entered', '政变后任临时总统，1919年7月4日起，1919年10月12日起任宪政总统，1924年与1929年连任，至1930年8月25日被推翻'
         '（第二次）；曼努埃尔·玛丽亚·庞塞之军政府（两日）不录'),
        ('R018133', 1930, 1931, F, CT, PJ, 'President of the government junta 27 August 1930 – 1 March 1931 (first time); Holguín (six hours), Elías Arias (four days) and Jiménez '
         '(six days) not entered', '政府委员会主席，1930年8月27日—1931年3月1日（第一次）；奥尔金（六小时）、埃利亚斯·阿里亚斯（四日）与希门尼斯（六日）不录'),
        ('R018134', 1931, 1931, F, CT, PJ, 'President of the national government junta 11 March – 8 December 1931, which held the election of October 1931', '全国政府委员会主席，'
         '1931年3月11日—12月8日，主持1931年10月选举'),
        ('R018135', 1931, 1933, F, CT, PRES, 'Revolutionary Union; president 8 December 1931 – murdered, 30 April 1933 (second time)', '革命联盟；总统，1931年12月8日—1933年4月30日遇刺（第二次）'),
        ('R018136', 1933, 1939, F, CT, PRES, 'Chosen by the Constituent Congress, 30 April 1933, term extended after the annulled election of 1936, to 8 December 1939 (second time)',
         '1933年4月30日由制宪国会选出，1936年选举作废后延长任期，至1939年12月8日（第二次）'),
        ('R018137', 1939, 1945, F, CT, PRES, 'President 8 December 1939 – 28 July 1945 (first time)', '总统，1939年12月8日—1945年7月28日（第一次）'),
        ('R018138', 1945, 1948, F, CT, PRES, 'National Democratic Front; president 28 July 1945 – deposed by Odría, 29 October 1948', '全国民主阵线；总统，1945年7月28日—1948年10月29日为奥德里亚所废'),
        ('R018139', 1948, 1950, F, CT, PJ, 'President of the Military Government Junta 29/30 October 1948 – 1 June 1950, when he stood down to run for president (first time)',
         '军政府主席，1948年10月29/30日—1950年6月1日，为参选总统而离职（第一次）'),
        ('R018140', 1950, 1950, T, CT, PJ, 'President of the Military Government Junta 1 June – 28 July 1950 while Odría ran unopposed', '军政府主席，1950年6月1日—7月28日，其间奥德里亚无对手参选'),
        ('R018141', 1950, 1956, F, CT, PRES, 'Elected unopposed (1950); president 28 July 1950 – 28 July 1956 (second time)', '无对手当选（1950年）；总统，1950年7月28日—1956年7月28日（第二次）'),
        ('R018142', 1956, 1962, F, CT, PRES, 'Peruvian Democratic Movement; president 28 July 1956 – deposed by the armed forces, 18 July 1962 (second time)', '秘鲁民主运动；总统，'
         '1956年7月28日—1962年7月18日为武装部队所废（第二次）'),
        ('R018143', 1962, 1963, F, CT, PJ, 'President of the government junta of the armed forces 18 July 1962 – 3 March 1963, removed by his fellow members', '武装部队政府委员会主席，'
         '1962年7月18日—1963年3月3日，为委员会同僚撤换'),
        ('R018144', 1963, 1963, F, CT, PJ, 'President of the government junta 3 March – 28 July 1963', '政府委员会主席，1963年3月3日—7月28日'),
        ('R018145', 1963, 1968, F, CT, PRES, 'Popular Action; president 28 July 1963 – deposed by Velasco, 3 October 1968 (first time)', '人民行动党；总统，1963年7月28日—1968年10月3日为贝拉斯科所废（第一次）'),
        ('R018146', 1968, 1975, F, CT, PRES, 'President of the Revolutionary Government of the Armed Forces, 3 October 1968 – deposed by Morales Bermúdez, 29 August 1975', '武装部队革命政府总统，'
         '1968年10月3日—1975年8月29日为莫拉莱斯·贝穆德斯所废'),
        ('R018147', 1975, 1980, F, CT, PRES, 'President of the Revolutionary Government of the Armed Forces, 30 August 1975 – 28 July 1980', '武装部队革命政府总统，1975年8月30日—1980年7月28日'),
        ('R018148', 1980, 1985, F, CT, PRES, 'Popular Action; president 28 July 1980 – 28 July 1985 (second time)', '人民行动党；总统，1980年7月28日—1985年7月28日（第二次）'),
        ('R018149', 1985, 1990, F, CT, PRES, 'APRA; president 28 July 1985 – 28 July 1990 (first time)', '阿普拉党；总统，1985年7月28日—1990年7月28日（第一次）'),
        ('R018150', 1990, 2000, F, CT, PRES, 'Cambio 90; president 28 July 1990, head of the Government of Emergency and National Reconstruction after the self-coup (5 April 1992), '
         'to his removal by Congress, 21 November 2000; García y García and San Román, named by the dissolved Congress in 1992, held no power, not entered', '改变90；总统，'
         '1990年7月28日起，1992年4月5日自我政变后任紧急与国家重建政府首脑，至2000年11月21日为国会免职；1992年被解散之国会所任命之加西亚—加西亚与圣罗曼未掌实权，不录'),
        ('R018151', 2000, 2001, F, CT, PRES, 'Popular Action; president of Congress, president of the transitional government 22 November 2000 – 28 July 2001', '人民行动党；国会主席，'
         '过渡政府总统，2000年11月22日—2001年7月28日'),
        ('R018152', 2001, 2006, F, CT, PRES, 'Possible Peru; president 28 July 2001 – 28 July 2006', '可能的秘鲁党；总统，2001年7月28日—2006年7月28日'),
        ('R018153', 2006, 2011, F, CT, PRES, 'APRA; president 28 July 2006 – 28 July 2011 (second time)', '阿普拉党；总统，2006年7月28日—2011年7月28日（第二次）'),
        ('R018154', 2011, 2016, F, CT, PRES, 'Peruvian Nationalist Party; president 28 July 2011 – 28 July 2016', '秘鲁民族主义党；总统，2011年7月28日—2016年7月28日'),
        ('R018155', 2016, 2018, F, CT, PRES, 'Peruvians for Change; president 28 July 2016 – resigned, 23 March 2018', '秘鲁人争取变革党；总统，2016年7月28日—2018年3月23日辞职'),
        ('R018156', 2018, 2020, F, CT, PRES, 'First vice-president succeeding Kuczynski, 23 March 2018 – removed by Congress, 9 November 2020; Aráoz\'s claim of 30 September – 1 '
         'October 2019 and Merino\'s five days (10–15 November 2020) not entered', '第一副总统继库琴斯基之位，2018年3月23日—2020年11月9日为国会罢免；阿劳斯2019年9月30日—10月1日之自称与梅里诺之五日'
         '（2020年11月10—15日）不录'),
        ('R018157', 2020, 2021, F, CT, PRES, 'Purple Party; president of Congress succeeding to the presidency, 17 November 2020 – 28 July 2021', '紫色党；国会主席继任总统，2020年11月17日—2021年7月28日'),
        ('R018158', 2021, 2022, F, CT, PRES, 'Free Peru; president 28 July 2021 – removed after his attempted self-coup, 7 December 2022', '自由秘鲁党；总统，2021年7月28日—2022年12月7日因自我政变未遂被罢免'),
        ('R018159', 2022, 2025, F, CT, PRES, 'First vice-president succeeding Castillo, 7 December 2022 – removed by Congress, 10 October 2025', '第一副总统继卡斯蒂略之位，2022年12月7日—2025年10月10日为国会罢免'),
        ('R018160', 2025, 2026, F, CT, PRES, 'We Are Peru; president of Congress succeeding to the presidency, 10 October 2025 – censured by Congress, 17 February 2026 (a '
         'constitutional successor, not an acting president, as Sagasti)', '我们是秘鲁党；国会主席继任总统，2025年10月10日—2026年2月17日为国会谴责去职（宪法继任者，非代理总统，同萨加斯蒂）'),
        ('R018161', 2026, 2026, F, CT, PRES, 'President of Congress succeeding to the presidency, 18 February – 28 July 2026 (a constitutional successor, as Sagasti)', '国会主席继任总统，'
         '2026年2月18日—7月28日（宪法继任者，同萨加斯蒂）'),
        ('R024209', 2026, '', F, CT, PRES, 'Popular Force; elected in the run-off of June 2026, sworn in on 28 July 2026 for 2026–2031 (Andina, AP; enwiki "Incumbent"; '
         'WorldStatesmen); in office in November 2026', '人民力量党；2026年6月决选当选，2026年7月28日宣誓就任2026—2031年任期（安第斯通讯社、美联社；英文维基“在任”；WorldStatesmen）；2026年11月仍在任')]:
    sp_, ep_ = XA, (XA if e != '' else '')
    chk(PER, rid, s, e, cert, nen, nzh, title, sp=sp_, ep=ep_, acting=act)
# D6 a: the rival juntas and Cáceres's insurrectionary government
add(PER, 'Domingo Nieto', '多明戈·涅托', 1843, 1844, DP, 'President of the provisional supreme governing junta of the "Free Departments" (Moquegua and the south) against '
    'Vivanco, 3 September 1843 – his death, 17 February 1844 (enwiki; WorldStatesmen); a rival to R018098 (D6 a)', '“自由省份”（莫克瓜与南方）反对比万科之临时最高执政委员会主席，'
    '1843年9月3日—1844年2月17日去世（英文维基；WorldStatesmen）；与R018098对立（D6 a）', PPJ, alt_name_en='Domingo Nieto Márquez', alt_name_zh='多明戈·涅托·马尔克斯')
add(PER, 'Ramón Castilla', '拉蒙·卡斯蒂利亚', 1844, 1844, DP, 'President of the junta of the "Free Departments" after Nieto, 17/21 February 1844, in rebellion until his '
    'victory at Carmen Alto (22 July 1844) and in charge of the south to 10 December 1844 (enwiki; WorldStatesmen); a rival to R018098 and R018099 (D6 a)', '涅托之后任“自由省份”委员会主席，'
    '1844年2月17/21日起，叛乱至卡门阿尔托获胜（1844年7月22日），主政南方至1844年12月10日（英文维基；WorldStatesmen）；与R018098、R018099对立（D6 a）', PPJ,
    alt_name_en='Ramón Castilla y Marquesado', alt_name_zh='拉蒙·卡斯蒂利亚—马尔克萨多')
add(PER, 'Andrés Avelino Cáceres', '安德烈斯·阿韦利诺·卡塞雷斯', 1883, 1885, DP, 'Acting president in the central highlands, nominally for García Calderón, from 28 October 1883, '
    'in dissidence against Iglesias and from 16 July 1884 as president, until Iglesias resigned (3 December 1885) (WorldStatesmen; enwiki notes the civil war of 1884–1885); a '
    'rival to R018116 (D6 a)', '自1883年10月28日起名义上代加西亚·卡尔德龙于中部高原任代理总统，与伊格莱西亚斯对立，1884年7月16日起自称总统，至伊格莱西亚斯辞职（1885年12月3日）'
    '（WorldStatesmen；英文维基载1884—1885年内战）；与R018116对立（D6 a）', PRES, acting=T, alt_name_en='Andrés Avelino Cáceres Dorregaray', alt_name_zh='安德烈斯·阿韦利诺·卡塞雷斯·多雷加赖')

# --- the Republic of Ecuador (enwiki "List of heads of state of Ecuador" against WorldStatesmen "Ecuador")
for rid, s, e, act, cert, title, nen, nzh in [
        ('R017551', 1830, 1834, F, CT, PRES, 'Chief of the Administration from 13/14 May 1830, president under the constitution from 22 September/14 August 1830 to 10 September 1834 '
         '(first time)', '自1830年5月13/14日起任行政首领，依宪法自1830年9月22日/8月14日起任总统至1834年9月10日（第一次）'),
        ('R017552', 1834, 1839, F, CT, PRES, 'Supreme Chief of Guayas in rebellion from October 1833, recognised by the pact with Flores (1834): president from 10 September 1834 '
         '(enwiki; WorldStatesmen from 18 January 1835 after a vacancy), interim from June 1835 and constitutional from 8 August 1835 to 31 January 1839', '1833年10月起任瓜亚斯叛乱最高首领，'
         '经与弗洛雷斯之协定（1834年）获承认：自1834年9月10日起任总统（英文维基；WorldStatesmen作空缺后自1835年1月18日起），1835年6月起临时、1835年8月8日起依宪法在任至1839年1月31日'),
        ('R017553', 1839, 1845, F, CT, PRES, 'President 31 January/1 February 1839 – 6 March/18 June 1845 (second time), re-elected under the "Charter of Slavery" (1843) and deposed '
         'by the March Revolution', '总统，1839年1月31日/2月1日—1845年3月6日/6月18日（第二次），依“奴隶宪章”（1843年）连任，为三月革命推翻'),
        ('R017554', 1845, 1845, F, CT, PTRI, 'President of the provisional triumvirate of the March Revolution (with Vicente Ramón Roca and Diego Noboa), 6 March – 8 December 1845',
         '三月革命临时三人执政主席（与比森特·拉蒙·罗卡、迭戈·诺沃亚同任），1845年3月6日—12月8日'),
        ('R017555', 1845, 1849, F, CT, PRES, 'President 8 December 1845 – 15 October 1849', '总统，1845年12月8日—1849年10月15日'),
        ('R017556', 1849, 1850, T, CT, INT, 'Vice-president, acting president 15 October 1849 – June/December 1850 (first time); Elizalde\'s rebel government in Guayaquil (1850) not '
         'entered', '副总统，代理总统，1849年10月15日—1850年6月/12月（第一次）；伊利萨尔德在瓜亚基尔之叛乱政府（1850年）不录'),
        ('R017557', 1850, 1851, F, CT, PRES, 'Supreme Chief in Guayaquil from June 1850, interim president 8 December 1850, president 26 February – deposed by Urbina, July 1851',
         '1850年6月起任瓜亚基尔最高首领，1850年12月8日任临时总统，1851年2月26日起任总统，至1851年7月为乌尔比纳所废'),
        ('R017558', 1851, 1856, F, CT, PRES, 'Supreme Chief after his coup (13/24 July 1851), interim president, president 17 July 1852 – 15 October 1856; abolished slavery (1851)',
         '政变后任最高首领（1851年7月13/24日），临时总统，1852年7月17日—1856年10月15日任总统；废除奴隶制（1851年）'),
        ('R017559', 1856, 1859, F, CT, PRES, 'President 16 October 1856 – 31 August/17 September 1859, when his government collapsed under the Peruvian blockade', '总统，'
         '1856年10月16日—1859年8月31日/9月17日，其政府于秘鲁封锁下崩溃'),
        ('R017560', 1859, 1860, F, DP, SCH, 'Supreme Chief of Guayas (and of Azuay), 17 September 1859 – 24 September 1860, allied with Peru (the Treaty of Mapasingue, 1860); a '
         'rival to the Provisional Government of Quito, beaten at Guayaquil by García Moreno and Flores', '瓜亚斯（及阿苏艾）最高首领，1859年9月17日—1860年9月24日，与秘鲁结盟'
         '（马帕辛格条约，1860年）；与基多临时政府对立，于瓜亚基尔为加西亚·莫雷诺与弗洛雷斯所败'),
        ('R017561', 1859, 1865, F, CT, SCH, 'Head of the Provisional Government of Quito from 25 May/4 June 1859, Supreme Chief, interim president 17 January 1861 and president 2 April '
         '1861 – 30/31 August 1865 (first time); Carvajal acted seven days after him, not entered', '1859年5月25日/6月4日起任基多临时政府首脑，最高首领，1861年1月17日任临时总统，1861年4月2日—'
         '1865年8月30/31日任总统（第一次）；其后卡瓦哈尔代理七日，不录'),
        ('R017562', 1865, 1867, F, CT, PRES, 'Conservative; president 7 September 1865 – 6 November 1867, forced to resign', '保守党；总统，1865年9月7日—1867年11月6日，被迫辞职'),
        ('R017563', 1867, 1868, T, CT, INT, 'Vice-president, acting president 6/7 November 1867 – 20 January 1868', '副总统，代理总统，1867年11月6/7日—1868年1月20日'),
        ('R017564', 1868, 1869, F, CT, PRES, 'Conservative; president 20 January 1868 – deposed by García Moreno, 19 January 1869', '保守党；总统，1868年1月20日—1869年1月19日为加西亚·莫雷诺所废'),
        ('R017565', 1869, 1869, T, CT, INT, 'Interim president after his coup, 19 January – 16/19 May 1869 (second time)', '政变后任临时总统，1869年1月19日—5月16/19日（第二次）'),
        ('R017566', 1869, 1869, T, CT, INT, 'Acting president 16/19 May – 10 August 1869 (second time), while the "Black Charter" was adopted', '代理总统，1869年5月16/19日—8月10日（第二次），其间通过“黑色宪章”'),
        ('R017567', 1869, 1875, F, CT, PRES, 'President under the constitution of 1869, 10 August 1869 – murdered, 6 August 1875 (third time)', '依1869年宪法任总统，1869年8月10日—1875年8月6日遇刺（第三次）'),
        ('R017568', 1875, 1875, T, CT, INT, 'Minister of the Interior, acting president 6 August – 15 September/8 October 1875', '内政部长，代理总统，1875年8月6日—9月15日/10月8日'),
        ('R017569', 1875, 1875, T, CT, INT, 'Acting president 15 September/8 October – 9 December 1875', '代理总统，1875年9月15日/10月8日—12月9日'),
        ('R017570', 1875, 1876, F, CT, PRES, 'Elected October 1875; president 9 December 1875 – deposed by Veintemilla, 18 December 1876', '1875年10月当选；总统，1875年12月9日—1876年12月18日为温蒂米利亚所废'),
        ('R017571', 1876, 1883, F, CT, SCH, 'Supreme Chief after his coup (8 September 1876; in Quito from 18 December), interim and constitutional president 1878–1882, Supreme Chief '
         'again from April 1882, until the fall of Guayaquil (9 July 1883)', '政变后任最高首领（1876年9月8日；12月18日入基多），1878—1882年任临时与宪政总统，1882年4月起再任最高首领，至瓜亚基尔陷落（1883年7月9日）'),
        ('R017572', 1883, 1883, F, DP, SCH, 'Supreme Chief of Manabí and Esmeraldas in rebellion against Veintemilla, February – 11 October 1883 (WorldStatesmen; enwiki); a rival to '
         'the Provisional Government of Quito (first time)', '马纳比与埃斯梅拉达斯最高首领，反对温蒂米利亚，1883年2月—10月11日（WorldStatesmen；英文维基）；与基多临时政府对立（第一次）'),
        ('R017574', 1883, 1883, T, PB, INT, 'Member of the Provisional Government of 1883, interim head 15 October – 23 November 1883 after the convention met (WorldStatesmen; enwiki '
         'dates Caamaño from 15 October)', '1883年临时政府成员，国民大会开会后任临时首脑，1883年10月15日—11月23日（WorldStatesmen；英文维基作卡马尼奥10月15日就任）'),
        ('R017575', 1883, 1888, F, CT, PRES, 'Progressive; interim president 15 October/23 November 1883, president 10 February 1884 – 30 June 1888', '进步派；1883年10月15日/11月23日任临时总统，'
         '1884年2月10日—1888年6月30日任总统'),
        ('R017576', 1888, 1888, T, CT, INT, 'Acting president 1 July – 17 August 1888', '代理总统，1888年7月1日—8月17日'),
        ('R017577', 1888, 1892, F, CT, PRES, 'Progressive; president 17 August 1888 – 1 July 1892', '进步派；总统，1888年8月17日—1892年7月1日'),
        ('R017578', 1892, 1895, F, CT, PRES, 'Progressive; president 1 July 1892 – resigned after the "sale of the flag", 16 April 1895', '进步派；总统，1892年7月1日—1895年4月16日因“出卖国旗”辞职'),
        ('R017579', 1895, 1895, T, CT, INT, 'Vice-president, acting president 16 April – 5 June/23 August 1895, until Alfaro\'s revolution', '副总统，代理总统，1895年4月16日—6月5日/8月23日，至阿尔法罗革命'),
        ('R017580', 1895, 1901, F, CT, SCH, 'Supreme Chief from Guayaquil (5/19 June 1895; Quito from 4 September), interim president 9 October 1896, president under the constitution '
         'of 1897 to 31 August/1 September 1901 (first time)', '自瓜亚基尔起任最高首领（1895年6月5/19日；9月4日入基多），1896年10月9日任临时总统，依1897年宪法任总统至1901年8月31日/9月1日（第一次）'),
        ('R017581', 1901, 1905, F, CT, PRES, 'Liberal; president 1 September 1901 – 31 August 1905 (first time)', '自由党；总统，1901年9月1日—1905年8月31日（第一次）'),
        ('R017582', 1905, 1906, F, CT, PRES, 'Liberal; president 1 September 1905 – deposed by Alfaro, 15/16 January 1906', '自由党；总统，1905年9月1日—1906年1月15/16日为阿尔法罗所废'),
        ('R017583', 1906, 1911, F, CT, SCH, 'Supreme Chief after his coup (16 January 1906), president under the constitution of 1906 to 11/12 August 1911 (second time)', '政变后任最高首领'
         '（1906年1月16日），依1906年宪法任总统至1911年8月11/12日（第二次）'),
        ('R017584', 1911, 1911, F, CT, PRES, 'Liberal; president 1 September – his death, 21 December 1911; Freile Zaldumbide\'s first acting presidency (20 days) not entered',
         '自由党；总统，1911年9月1日—12月21日去世；弗雷莱·萨尔敦比德首次代理（二十日）不录'),
        ('R017585', 1911, 1912, T, CT, INT, 'President of the Senate, acting president 21/22 December 1911 – 5/6 March 1912 during the civil war; the rival Supreme Chiefs Flavio '
         'Alfaro and Montero (under a month) not entered', '参议院议长，内战期间代理总统，1911年12月21/22日—1912年3月5/6日；对立之最高首领弗拉维奥·阿尔法罗与蒙特罗（不足一个月）不录'),
        ('R017586', 1912, 1912, T, CT, INT, 'President of the Chamber, acting president 6 March – 1/6 August 1912; Baquerizo acted after him until 1 September, under a month or about '
         'one, not entered', '众议院议长，代理总统，1912年3月6日—8月1/6日；其后巴克里索代理至9月1日，约一个月或不足，不录'),
        ('R017587', 1912, 1916, F, CT, PRES, 'Liberal; president 1 September 1912 – 31 August 1916 (second time)', '自由党；总统，1912年9月1日—1916年8月31日（第二次）'),
        ('R017588', 1916, 1920, F, CT, PRES, 'Liberal; president 1 September 1916 – 31 August 1920', '自由党；总统，1916年9月1日—1920年8月31日'),
        ('R017589', 1920, 1924, F, CT, PRES, 'Radical Liberal; president 1 September 1920 – 31 August 1924', '激进自由党；总统，1920年9月1日—1924年8月31日'),
        ('R017590', 1924, 1925, F, CT, PRES, 'Radical Liberal; president 1 September 1924 – deposed by the Julian Revolution, 9 July 1925; the first provisional junta (10 July 1925 – '
         '10 January 1926), with a weekly "vocal director", not entered (D10 a)', '激进自由党；总统，1924年9月1日—1925年7月9日为七月革命推翻；第一届临时委员会（1925年7月10日—1926年1月10日）'
         '每周轮值“主任委员”，不录（D10 a）'),
        ('R017591', 1926, 1926, F, PB, PJ, 'Director of the second provisional government junta, 10 January – 10 March 1926 (WorldStatesmen; D10 a); Julio Enrique Moreno directed it '
         'for three weeks after him, not entered', '第二届临时政府委员会主任，1926年1月10日—3月10日（WorldStatesmen；D10 a）；其后胡利奥·恩里克·莫雷诺主持三周，不录'),
        ('R017592', 1926, 1931, F, CT, PROV, 'Provisional president from 1/3 April 1926, interim from October 1928, president under the constitution of 1929 from 17 April 1929 to 24 '
         'August 1931, forced out by the army', '自1926年4月1/3日起任临时总统，1928年10月起任过渡总统，依1929年宪法自1929年4月17日起任总统至1931年8月24日，为军队逼退'),
        ('R017593', 1931, 1931, T, CT, INT, 'Minister of the Interior, acting president 24 August – 15 October 1931', '内政部长，代理总统，1931年8月24日—10月15日'),
        ('R017594', 1931, 1932, T, CT, INT, 'President of the Senate, acting president 15 October 1931 – 28 August 1932 (third time), until the Four Days\' War; Freile Larrea (four days) '
         'not entered', '参议院议长，代理总统，1931年10月15日—1932年8月28日（第三次），至“四日战争”；弗雷莱·拉雷亚（四日）不录'),
        ('R017595', 1932, 1932, T, CT, INT, 'Acting president 2 September – 5 December 1932', '代理总统，1932年9月2日—12月5日'),
        ('R017596', 1932, 1933, F, CT, PRES, 'President 5 December 1932 – forced to resign, 19/20 October 1933', '总统，1932年12月5日—1933年10月19/20日被迫辞职'),
        ('R017597', 1933, 1934, T, CT, INT, 'Acting president 20/21 October 1933 – 31 August 1934', '代理总统，1933年10月20/21日—1934年8月31日'),
        ('R017598', 1934, 1935, F, CT, PRES, 'President 1 September 1934 – deposed by the army, 21 August 1935 (first time)', '总统，1934年9月1日—1935年8月21日为军队所废（第一次）'),
        ('R017599', 1935, 1935, T, CT, INT, 'Minister of the Interior, acting president 21 August – 26 September 1935', '内政部长，代理总统，1935年8月21日—9月26日'),
        ('R017600', 1935, 1937, F, CT, SCH, 'Supreme Chief appointed by the army, 26 September 1935, interim president from 10 August 1937, removed by the army 23 October 1937 (D11 a)',
         '1935年9月26日由军队任命为最高首领，1937年8月10日起任临时总统，1937年10月23日为军队撤换（D11 a）'),
        ('R017601', 1937, 1938, F, CT, SCH, 'Minister of Defence, Supreme Chief 23 October 1937 – 10 August 1938 (D11 a)', '国防部长，最高首领，1937年10月23日—1938年8月10日（D11 a）'),
        ('R017602', 1938, 1938, T, CT, INT, 'Interim president chosen by the constituent assembly, 10 August – 1/2 December 1938', '制宪大会选出之临时总统，1938年8月10日—12月1/2日'),
        ('R017603', 1938, 1939, F, CT, PRES, 'Radical Liberal; president 2 December 1938 – his death, 17 November 1939; Arroyo del Río acted 22 days after him, not entered', '激进自由党；'
         '总统，1938年12月2日—1939年11月17日去世；其后阿罗约·德尔里奥代理二十二日，不录'),
        ('R017604', 1939, 1940, T, CT, INT, 'Acting president 11 December 1939 – 10 August 1940; Julio Enrique Moreno (21 days) not entered', '代理总统，1939年12月11日—1940年8月10日；'
         '胡利奥·恩里克·莫雷诺（二十一日）不录'),
        ('R017605', 1940, 1944, F, CT, PRES, 'Radical Liberal; president 1 September 1940 – overthrown by "La Gloriosa", 28/29 May 1944', '激进自由党；总统，1940年9月1日—1944年5月28/29日为“光荣革命”推翻'),
        ('R017606', 1944, 1947, F, CT, PRES, 'President 31 May/1 June 1944, dictator after dissolving the constituent assembly (March 1946), to his overthrow by Mancheno, 23/24 August '
         '1947 (second time); Mancheno (10 days) and Suárez Veintimilla (15 days) not entered', '总统，1944年5月31日/6月1日起，解散制宪大会（1946年3月）后行独裁，至1947年8月23/24日为曼切诺推翻'
         '（第二次）；曼切诺（十日）与苏亚雷斯·温蒂米利亚（十五日）不录'),
        ('R017607', 1947, 1948, F, CT, PRES, 'Chosen by Congress, president 16/17 September 1947 – 31 August 1948', '国会选出，总统，1947年9月16/17日—1948年8月31日'),
        ('R017608', 1948, 1952, F, CT, PRES, 'National Democratic Civic Movement; president 1 September 1948 – 31 August 1952', '全国民主公民运动；总统，1948年9月1日—1952年8月31日'),
        ('R017609', 1952, 1956, F, CT, PRES, 'Velasquista; president 1 September 1952 – 31 August 1956 (third time)', '贝拉斯科派；总统，1952年9月1日—1956年8月31日（第三次）'),
        ('R017610', 1956, 1960, F, CT, PRES, 'Social Christian; president 1 September 1956 – 31 August 1960', '社会基督教党；总统，1956年9月1日—1960年8月31日'),
        ('R017611', 1960, 1961, F, CT, PRES, 'Velasquista; president 1 September 1960 – deposed, 7 November 1961 (fourth time)', '贝拉斯科派；总统，1960年9月1日—1961年11月7日被废（第四次）'),
        ('R017612', 1961, 1963, F, CT, PRES, 'Vice-president succeeding Velasco, 7 November 1961 – deposed by the armed forces, 11 July 1963', '副总统继贝拉斯科之位，1961年11月7日—1963年7月11日为武装部队所废'),
        ('R017613', 1963, 1966, F, CT, PJ, 'Chairman of the Military Government Junta 11 July 1963 – 29 March 1966; Telmo Vargas (one day) not entered', '军政府主席，1963年7月11日—1966年3月29日；'
         '特尔莫·巴尔加斯（一日）不录'),
        ('R017614', 1966, 1966, T, CT, INT, 'Interim president named by the notables, 30 March – 16 November 1966', '名流推举之临时总统，1966年3月30日—11月16日'),
        ('R017615', 1966, 1968, F, CT, PRES, 'Interim president chosen by the constituent assembly, 16 November 1966, constitutional from 25/28 May 1967 to 31 August 1968', '制宪大会选出之临时总统，'
         '1966年11月16日起，1967年5月25/28日起依宪法在任至1968年8月31日'),
        ('R017616', 1968, 1972, F, CT, PRES, 'Velasquista; president 1 September 1968, dictator after his self-coup (22 June 1970), deposed by the army 15 February 1972 (fifth time)',
         '贝拉斯科派；总统，1968年9月1日起，自我政变（1970年6月22日）后行独裁，1972年2月15日为军队所废（第五次）'),
        ('R017617', 1972, 1976, F, CT, PRES, 'President of the Nationalist Revolutionary Government of the armed forces, 15 February 1972 – 11 January 1976', '武装部队民族主义革命政府总统，'
         '1972年2月15日—1976年1月11日'),
        ('R017618', 1976, 1979, F, CT, PJ, 'President of the Supreme Council of Government (with Durán Arcentales and Leoro), 11 January 1976 – 10 August 1979', '最高政府委员会主席'
         '（与杜兰·阿森塔莱斯、莱奥罗同任），1976年1月11日—1979年8月10日'),
        ('R017619', 1979, 1981, F, CT, PRES, 'Concentration of People\'s Forces; president 10 August 1979 – killed in an air crash, 24 May 1981', '人民力量集中党；总统，1979年8月10日—1981年5月24日死于空难'),
        ('R017620', 1981, 1984, F, CT, PRES, 'Popular Democracy; vice-president succeeding Roldós, 24 May 1981 – 10 August 1984', '人民民主党；副总统继罗尔多斯之位，1981年5月24日—1984年8月10日'),
        ('R017621', 1984, 1988, F, CT, PRES, 'Social Christian; president 10 August 1984 – 10 August 1988', '社会基督教党；总统，1984年8月10日—1988年8月10日'),
        ('R017622', 1988, 1992, F, CT, PRES, 'Democratic Left; president 10 August 1988 – 10 August 1992', '民主左派党；总统，1988年8月10日—1992年8月10日'),
        ('R017623', 1992, 1996, F, CT, PRES, 'Republican Unity; president 10 August 1992 – 10 August 1996', '共和团结党；总统，1992年8月10日—1996年8月10日'),
        ('R017624', 1996, 1997, F, CT, PRES, 'Roldosist; president 10 August 1996 – removed by Congress for "mental incapacity", 6 February 1997', '罗尔多斯派；总统，1996年8月10日—1997年2月6日'
         '以“精神无能”为由被国会罢免'),
        ('R017625', 1997, 1998, F, CT, INT, 'President of Congress, interim president 6/11 February 1997 – 10 August 1998; Rosalía Arteaga (two days) not entered', '国会主席，临时总统，'
         '1997年2月6/11日—1998年8月10日；罗莎莉亚·阿特亚加（两日）不录'),
        ('R017626', 1998, 2000, F, CT, PRES, 'Popular Democracy; president 10 August 1998 – overthrown, 21 January 2000; the Junta of National Salvation (one day) not entered',
         '人民民主党；总统，1998年8月10日—2000年1月21日被推翻；救国委员会（一日）不录'),
        ('R017627', 2000, 2003, F, CT, PRES, 'Vice-president succeeding Mahuad, 22 January 2000 – 15 January 2003', '副总统继马瓦德之位，2000年1月22日—2003年1月15日'),
        ('R017628', 2003, 2005, F, CT, PRES, 'Patriotic Society; president 15 January 2003 – removed by Congress, 20 April 2005', '爱国社会党；总统，2003年1月15日—2005年4月20日为国会罢免'),
        ('R017629', 2005, 2007, F, CT, PRES, 'Vice-president succeeding Gutiérrez, 20 April 2005 – 15 January 2007', '副总统继古铁雷斯之位，2005年4月20日—2007年1月15日'),
        ('R017630', 2007, 2017, F, CT, PRES, 'PAIS Alliance; president 15 January 2007 – 24 May 2017, re-elected 2009 and 2013', '主权祖国联盟；总统，2007年1月15日—2017年5月24日，2009年与2013年连任'),
        ('R017631', 2017, 2021, F, CT, PRES, 'PAIS Alliance; president 24 May 2017 – 24 May 2021', '主权祖国联盟；总统，2017年5月24日—2021年5月24日'),
        ('R017632', 2021, 2023, F, CT, PRES, 'CREO; president 24 May 2021 – 23 November 2023, ending his term early by dissolving the Assembly ("muerte cruzada")', '创造机会运动；总统，'
         '2021年5月24日—2023年11月23日，以解散国会（“交叉死亡”）提前结束任期'),
        ('R017633', 2023, '', F, CT, PRES, 'National Democratic Action; president 23 November 2023, re-elected April 2025 to 2029; vice-president María José Pinto acted during his leave '
         'for the local elections (12–18 and 20–26 November 2026, under a month), not entered; in office in November 2026', '国家民主行动党；总统，2023年11月23日起，2025年4月连任至2029年；'
         '其为地方选举请假期间副总统玛丽亚·何塞·平托代理（2026年11月12—18日与20—26日，不足一个月），不录；2026年11月仍在任')]:
    sp_, ep_ = XA, (XA if e != '' else '')
    chk(ECU, rid, s, e, cert, nen, nzh, title, sp=sp_, ep=ep_, acting=act)
drop(ECU, 'R017573', f'Pedro Carbo, Supreme Chief of Guayas in rebellion 17 September – 11 October 1883, under a month (WorldStatesmen; W1 acting rule); noted on Alfaro\'s row')
add(ECU, 'José Félix Valdivieso', '何塞·费利克斯·巴尔迪维索', 1834, 1835, DP, 'Supreme Chief proclaimed in Quito against Flores and Rocafuerte, 13 July 1834 – 18 January '
    '1835, beaten at Miñarica (enwiki; WorldStatesmen); a rival to R017552', '于基多被拥立反对弗洛雷斯与罗卡富埃特之最高首领，1834年7月13日—1835年1月18日，败于米尼亚里卡（英文维基；WorldStatesmen）；与R017552对立',
    SCH, alt_name_en='José Félix Valdivieso y Valdivieso', alt_name_zh='何塞·费利克斯·巴尔迪维索—巴尔迪维索')
add(ECU, 'Lenín Moreno', '列宁·莫雷诺', 2013, 2013, PB, 'Vice-president, acting president for Correa during his re-election campaign, 15 January – 18 February 2013 '
    '(WorldStatesmen; not in enwiki\'s list)', '副总统，科雷亚竞选连任期间代理总统，2013年1月15日—2月18日（WorldStatesmen；英文维基列表未载）', PRES, acting=T,
    alt_name_en='Lenín Boltaire Moreno Garcés', alt_name_zh='列宁·博尔泰尔·莫雷诺·加尔塞斯')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {PE1: (1821, 1836, XA, XA), PBC: (1836, 1839, XA, XA), PER: (1838, '', XA, ''), ECU: (1830, '', XA, ''), GYQ: (1820, 1822, XA, XA)}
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
AS(PER, 'language', 'lang.quechuan', 'official', 'Quechua official from Velasco\'s decree of 27 May 1975, co-official where it predominates under the constitutions of 1979 and 1993',
   '克丘亚语自贝拉斯科1975年5月27日之法令起为官方语言，依1979年与1993年宪法于其通行地区为共同官方语言', CT, s=1975)
for pid_ in (PE1, PBC, GYQ):
    AS(pid_, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state in the constitutions and regulations of the independence era',
       '天主教，独立时期诸宪法与条例所定之国家宗教', CT)
AS(PER, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state under the constitutions to 1979', '天主教，至1979年诸宪法所定之国家宗教', CT, e=1979)
AS(PER, 'religion', 'rel.catholicism', 'majority', 'Catholics 89% in the census of 1981 and 76% in 2017 (aged 12+); the constitution recognises the Church\'s role',
   '1981年人口普查天主教徒89%，2017年76%（十二岁以上）；宪法承认教会之作用', CT, s=1979)
AS(PER, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly evangelical, 12.5% in the census of 2007 and 14.1% in 2017', '新教徒，多为福音派，2007年人口普查12.5%，2017年14.1%', CT, s=2007)
AS(ECU, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state to the liberal constitution of 1906 (only Catholics citizens under the "Black Charter" '
   'of 1869)', '天主教，至1906年自由派宪法为国家宗教（1869年“黑色宪章”下仅天主教徒为公民）', CT, e=1906)
AS(ECU, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population after the separation of church and state (1906)', '政教分离（1906年）后天主教徒几占全体人口',
   PB, s=1906, e=2000)
AS(ECU, 'religion', 'rel.catholicism', 'majority', 'Catholics 80.4% in the INEC survey of 2012', '2012年国家统计局调查天主教徒80.4%', CT, s=2000)
AS(ECU, 'religion', 'rel.protestantism', 'minor', 'Protestants, mostly evangelical, 11.3% in the INEC survey of 2012', '新教徒，多为福音派，2012年国家统计局调查11.3%', CT, s=2010)
AS(PE1, 'ethnic_group', 'eth.indigena', 'majority', '"Indians" about 609,000 of 1,076,997 in the count of 1791 (57%; Gootenberg); prevalence only (S70 D9)',
   '1791年统计1,076,997人中“印第安人”约609,000（57%；古滕伯格）；仅为占比（S70 D9）', PB)
AS(PBC, 'ethnic_group', 'eth.indigena', 'majority', 'Indigenous people the majority in Peru (57.6% in 1876) and Bolivia; prevalence only', '原住民在秘鲁（1876年57.6%）与玻利维亚皆占多数；仅为占比', PB)
AS(PER, 'ethnic_group', 'eth.indigena', 'majority', '"Indians" 57.6% in the census of 1876 (Statesman\'s Year-Book); prevalence only', '1876年人口普查“印第安人”57.6%（《政治家年鉴》）；仅为占比', PB, e=1940)
AS(PER, 'ethnic_group', 'eth.indigena', 'major', 'Indians 2,874,196 of 7,023,111 in the census of 1940 (41%); self-identified Quechua, Aymara and Amazonian peoples 25.8% in 2017',
   '1940年人口普查7,023,111人中印第安人2,874,196（41%）；2017年自认克丘亚人、艾马拉人与亚马孙诸族25.8%', PB, s=1940)
AS(PER, 'ethnic_group', 'eth.mestizo', 'major', 'Mestizos 24.8% in the census of 1876 (Statesman\'s Year-Book); the largest group in the later counts', '1876年人口普查梅斯蒂索人24.8%'
   '（《政治家年鉴》）；其后统计中为最大群体', PB, e=2017)
AS(PER, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 60.2% in the census of 2017', '2017年人口普查梅斯蒂索人60.2%', CT, s=2017)
AS(ECU, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 71.9% in the census of 2001 and 77.5% in 2022', '2001年人口普查梅斯蒂索人71.9%，2022年77.5%', CT, s=2001)
AS(ECU, 'ethnic_group', 'eth.indigena', 'small', 'Self-identified Indigenous peoples about 7% in the censuses of 2001–2022 (7.7% in 2022)', '2001—2022年人口普查自认原住民约7%（2022年7.7%）', CT, s=2001)
AS(PE1, 'capital', 'place.lima', 'seat', 'Lima (the royalists reoccupied it in June–July 1823 and from February to December 1824, when Bolívar governed from Trujillo)',
   '利马（保王派于1823年6—7月及1824年2—12月重占，其间玻利瓦尔自特鲁希略治理）', CT)
AS(PBC, 'capital', 'place.tacna', 'seat', 'Tacna, seat of the congress of 1837 (WorldStatesmen); Santa Cruz governed from Lima and La Paz in turn', '塔克纳，1837年会议所在地（WorldStatesmen）；'
   '圣克鲁斯轮流于利马与拉巴斯治理', PB)
AS(PER, 'capital', 'place.lima', 'seat', 'Lima (the governments of 1881–1883 sat in the interior while Chile occupied it, A0828)', '利马（1881—1883年智利占领期间政府驻内地，A0828）', CT)
AS(ECU, 'capital', 'place.quito', 'seat', 'Quito', '基多', CT)
AS(GYQ, 'capital', 'place.guayaquil', 'seat', 'Guayaquil', '瓜亚基尔', CT)
GT(PE1, [(1821, 1824, 'gov.provisional', CT, 'San Martín\'s Protectorate under the Provisional Statute (1821), then the Constituent Congress and the executives it named or '
          'was forced to accept', '依《临时章程》（1821年）之圣马丁护国政府，其后为制宪国会及其所任命或被迫接受之行政首脑'),
         (1824, 1827, 'gov.personalist', CT, 'Bolívar\'s dictatorship granted by Congress, and his Lifetime Constitution (1826)', '国会授予之玻利瓦尔独裁及其《终身宪法》（1826年）'),
         (1827, 1836, 'gov.rep.presidential', CT, 'The constitutions of 1828 and 1834: a president elected by Congress or the electoral colleges; the risings of 1834 and 1835 noted '
          '(D2 a)', '1828年与1834年宪法：由国会或选举团选出之总统；1834年与1835年之叛乱另注（D2 a）')])
GT(PBC, [(1836, 1839, 'gov.personalist', PB, 'Santa Cruz as Supreme Protector with full powers over the member states; the Pact of Tacna never ratified (D4 a)',
          '圣克鲁斯以最高护国公身份对各成员国握有全权；《塔克纳条约》未获批准（D4 a）')])
GT(GYQ, [(1820, 1822, 'gov.rep.directorial', PB, 'A Superior Government Junta of three elected by the electoral college under the Provisional Regulation (D12 a)',
          '依《临时条例》由选举团选出之三人最高政府委员会（D12 a）')])
GT(PER, [(1838, 1841, 'gov.rep.presidential', PB, 'Gamarra\'s provisional presidency and the constitution of Huancayo (1839)', '加马拉之临时总统任期与万卡约宪法（1839年）'),
         (1841, 1845, 'gov.provisional', CT, 'Acting heads of state, supreme chiefs and Vivanco\'s Directorate, with rival juntas (D6 a)', '代理国家元首、最高首领与比万科之督政府，并有对立委员会（D6 a）'),
         (1845, 1865, 'gov.rep.presidential', CT, 'Castilla, Echenique and their successors under the constitutions of 1839, 1856 and 1860; Castilla provisional 1855–1858',
          '依1839年、1856年与1860年宪法之卡斯蒂利亚、埃切尼克及其继任者；卡斯蒂利亚1855—1858年为临时总统'),
         (1865, 1868, 'gov.personalist', CT, 'Prado\'s rule as Supreme Chief', '普拉多以最高首领身份之统治'),
         (1868, 1879, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1860', '依1860年宪法之民选总统'),
         (1879, 1885, 'gov.provisional', CT, 'Piérola\'s dictatorship and the rival provisional governments of the war (D6 a)', '皮耶罗拉之独裁与战时对立临时政府（D6 a）'),
         (1885, 1919, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1860; Benavides\'s junta and provisional presidency (1914–1915) noted',
          '依1860年宪法之民选总统；贝纳维德斯之军政府与临时总统任期（1914—1915年）另注'),
         (1919, 1930, 'gov.personalist', CT, 'Leguía\'s Oncenio: rule through the constitution of 1920, amended for his re-elections of 1924 and 1929', '莱吉亚之“十一年”：借1920年宪法统治，'
          '并修宪以于1924年与1929年连任'),
         (1930, 1939, 'gov.auth', PB, 'The juntas of 1930–1931 (D7 a), Sánchez Cerro\'s presidency with APRA outlawed, Benavides\'s rule by decree after the annulled election of 1936',
          '1930—1931年诸军政府（D7 a），取缔阿普拉党下之桑切斯·塞罗总统任期，1936年选举作废后贝纳维德斯以法令统治'),
         (1939, 1948, 'gov.rep.presidential', CT, 'Prado and Bustamante, elected under the constitution of 1933', '依1933年宪法当选之普拉多与布斯塔曼特'),
         (1948, 1956, 'gov.military', PB, 'Odría\'s Military Government Junta and his unopposed election (D8 a)', '奥德里亚之军政府及其无对手当选（D8 a）'),
         (1956, 1962, 'gov.rep.presidential', CT, 'Prado\'s elected presidency', '普拉多之民选总统任期'),
         (1962, 1963, 'gov.military', CT, 'The institutional junta of the armed forces', '武装部队之体制性军政府'),
         (1963, 1968, 'gov.rep.presidential', CT, 'Belaúnde\'s elected presidency', '贝朗德之民选总统任期'),
         (1968, 1980, 'gov.military', CT, 'The Revolutionary Government of the Armed Forces', '武装部队革命政府'),
         (1980, 1992, 'gov.rep.presidential', CT, 'The constitution of 1979: elected presidents; the president of the Council of Ministers, answerable to Congress, not entered (D5 a, '
          'S309 D1)', '1979年宪法：民选总统；对国会负责之部长会议主席不录（D5 a，S309 D1）'),
         (1992, 2000, 'gov.auth', CT, 'Fujimori\'s rule after the self-coup: Congress dissolved, the constitution of 1993, the disputed elections of 2000', '自我政变后藤森之统治：解散国会，'
          '1993年宪法，有争议之2000年选举'),
         (2000, '', 'gov.rep.presidential', CT, 'The constitution of 1993: elected presidents and constitutional successors; prime ministers not entered (D5 a, S309 D1); a bicameral '
          'Congress from 2026', '1993年宪法：民选总统与宪法继任者；总理不录（D5 a，S309 D1）；2026年起两院制国会')])
GT(ECU, [(1830, 1859, 'gov.rep.presidential', CT, 'Presidents elected by Congress under the constitutions of 1830–1852; the risings of 1834–1835, 1845 and 1850–1851 noted',
          '依1830—1852年诸宪法由国会选出之总统；1834—1835年、1845年与1850—1851年之起事另注'),
         (1859, 1861, 'gov.provisional', CT, 'Four rival governments (Quito, Guayaquil, Cuenca, Loja) until the convention of 1861', '四个对立政府（基多、瓜亚基尔、昆卡、洛哈），至1861年国民大会'),
         (1861, 1883, 'gov.personalist', PB, 'García Moreno\'s Catholic autocracy and the "Black Charter" of 1869 (D9 a), then Veintemilla\'s rule as Supreme Chief; Borrero\'s elected '
          'year (1875–1876) noted', '加西亚·莫雷诺之天主教专制与1869年“黑色宪章”（D9 a），其后为温蒂米利亚以最高首领身份之统治；博雷罗之民选一年（1875—1876年）另注'),
         (1883, 1925, 'gov.rep.presidential', CT, 'The Progressive presidents and the Liberal State under the constitutions of 1884, 1897 and 1906; Alfaro\'s seizures of power (1895, '
          '1906) noted', '依1884年、1897年与1906年宪法之进步派总统与自由派国家；阿尔法罗之夺权（1895年、1906年）另注'),
         (1925, 1931, 'gov.provisional', PB, 'The provisional government juntas and Ayora\'s provisional presidency to the constitution of 1929 (D10 a)', '临时政府委员会与阿约拉之临时总统任期，至1929年宪法（D10 a）'),
         (1931, 1935, 'gov.rep.presidential', PB, 'Acting and elected presidents under the constitution of 1929', '依1929年宪法之代理与民选总统'),
         (1935, 1938, 'gov.military', PB, 'Supreme Chiefs installed and removed by the army (D11 a)', '由军队拥立与撤换之最高首领（D11 a）'),
         (1938, 1963, 'gov.rep.presidential', CT, 'Elected presidents under the constitutions of 1938, 1945 and 1946; Velasco\'s dictatorship of 1946–1947 and Mancheno\'s coup noted',
          '依1938年、1945年与1946年宪法之民选总统；贝拉斯科1946—1947年之独裁与曼切诺政变另注'),
         (1963, 1966, 'gov.military', CT, 'The Military Government Junta', '军政府'),
         (1966, 1972, 'gov.rep.presidential', PB, 'Interim and elected presidents under the constitution of 1967; Velasco\'s rule by decree after June 1970 noted', '依1967年宪法之临时与民选总统；'
          '1970年6月后贝拉斯科以法令统治另注'),
         (1972, 1979, 'gov.military', CT, 'The Nationalist Revolutionary Government and the Supreme Council of Government', '民族主义革命政府与最高政府委员会'),
         (1979, '', 'gov.rep.presidential', CT, 'Elected presidents under the constitutions of 1978, 1998 and 2008; Correa\'s concentration of power noted', '依1978年、1998年与2008年宪法之民选总统；'
          '科雷亚之权力集中另注')])

# ------------------------------------------------------------------ 6. names and relations
for pid_, typ, en, zh, s, e, nen, nzh in [
        (PE1, 'official', 'Peru', '秘鲁', 1821, 1822, 'The State of Peru of the Protectorate (Estado del Perú)', '护国政府时期之秘鲁国（Estado del Perú）'),
        (PE1, 'official', 'Peruvian Republic', '秘鲁共和国', 1822, 1836, 'República Peruana, from the Constituent Congress (WorldStatesmen "17 Dec 1822")', 'República Peruana，自制宪国会起（WorldStatesmen“1822年12月17日”）'),
        (PBC, 'official', 'Peru–Bolivian Confederation', '秘鲁—玻利维亚邦联', 1836, 1839, 'Confederación Perú-Boliviana', '西班牙语作Confederación Perú-Boliviana'),
        (PER, 'official', 'Peruvian Republic', '秘鲁共和国', 1838, 1980, 'República Peruana (also Republic of Peru in sporadic official use)', 'República Peruana（亦间或正式称秘鲁共和国）'),
        (PER, 'official', 'Republic of Peru', '秘鲁共和国', 1980, '', 'República del Perú, under the constitution of 1979 (WorldStatesmen "28 Jul 1980")', 'República del Perú，依1979年宪法（WorldStatesmen“1980年7月28日”）'),
        (GYQ, 'official', 'Free Province of Guayaquil', '瓜亚基尔自由省', 1820, 1822, 'Provincia Libre de Guayaquil', '西班牙语作Provincia Libre de Guayaquil'),
        (GYQ, 'alternative', 'State of Guayaquil', '瓜亚基尔国', 1820, 1822, 'Used in the Provisional Regulation and the junta\'s proclamations', '见于《临时条例》与委员会之文告')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)
d.add_relation(GYQ, CAS, 'split_from', start=1820, certainty=CT, source=GYSRC, note_en='The rising of 9 October 1820', note_zh='1820年10月9日起事')
d.add_relation(GYQ, GCO, 'merged_into', start=1822, certainty=CT, source=GYSRC, note_en='Annexed to Colombia by the electoral college, 31 July 1822, after Bolívar took the '
               'command', note_zh='玻利瓦尔接掌指挥权后，选举团于1822年7月31日表决并入哥伦比亚')

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
def M(a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh):
    return (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh)
PC = ('Cliopatria\'s "Republic of Peru" 1822–2024, peak 1,471,490 km², with Tarapacá, Arica and the Amazonian lands Peru held or claimed', 'Cliopatria“Republic of Peru”1822—2024年，'
      '峰值1,471,490平方公里，含塔拉帕卡、阿里卡及秘鲁据有或主张之亚马孙土地')
PA = ('enwiki "Peru": 1,285,216 km², the territory since the Tacna settlement of 1929', '英文维基“Peru”：1,285,216平方公里，1929年塔克纳解决后之领土')
EA = ('Cliopatria\'s "Republic of Ecuador" 1834–2024, peak 262,830 km²', 'Cliopatria“Republic of Ecuador”1834—2024年，峰值262,830平方公里')
CEN = lambda y, n, src: (f'census of {y}, {n} ({src})', f'{y}年人口普查，{n}（{src}）')
GE = lambda y, n: (f'Gapminder/UN series via Statista for {y}, {n} million', f'Statista所载Gapminder/联合国序列{y}年数据，{n}百万')
UN = lambda y, n: (f'UN estimate for {y}, {n} thousand (enwiki "Demographics of Peru")', f'联合国{y}年估计{n}千（英文维基“Demographics of Peru”）')
IP = lambda y, a, b: (f'interpolated for {y} between the counts of {a} and {b}', f'据{a}年与{b}年统计内插之{y}年数据')
MEAS = {
    PE1: [M(1471.49, 1821, 'gis', DP, *PC, 1.3, 1821, 'estimate', DP, 'rough estimate: about 1.3 million in 1800 (Gapminder/UN via Statista) and 1,373,736 in 1836',
            '粗略估计：1800年约1.3百万（Statista所载Gapminder/联合国序列），1836年1,373,736'),
          M(1471.49, 1823, 'gis', DP, *PC, 1.3, 1823, 'estimate', DP, 'rough estimate, as for 1821; the royalists held the highlands', '粗略估计，同1821年；保王派据高原'),
          M(1471.49, 1825, 'gis', PB, *PC, 1.33, 1825, 'estimate', DP, *IP(1825, 1797, 1836)),
          M(1471.49, 1830, 'gis', PB, *PC, 1.374, 1836, 'census', PB, 'the count of 1836, 1,373,736 (enwiki "Demographic history of Peru")', '1836年统计1,373,736（英文维基“Demographic history of Peru”）')],
    PBC: [M(3195.64, 1837, 'gis', PB, 'Cliopatria\'s "Peru-Bolivian Confederation" 1836–1839, peak 3,195,637 km²', 'Cliopatria“Peru-Bolivian Confederation”1836—1839年，峰值3,195,637平方公里',
            2.4, 1837, 'estimate', DP, 'rough estimate: North Peru 850,000 and South Peru 500,000 (WorldStatesmen, 1840 estimates) and Bolivia about one million',
            '粗略估计：北秘鲁850,000与南秘鲁500,000（WorldStatesmen，1840年估计），玻利维亚约一百万')],
    GYQ: [M(55, 1821, 'estimate', DP, 'rough estimate: the coastal government of Guayaquil from Esmeraldas to Tumbes (the present Guayas, Santa Elena, Manabí, Los Ríos and El Oro, '
            'with Tumbes)', '粗略估计：自埃斯梅拉达斯至通贝斯之瓜亚基尔沿海辖区（今瓜亚斯、圣埃伦娜、马纳比、洛斯里奥斯与埃尔奥罗，含通贝斯）',
            0.09, 1821, 'estimate', DP, 'rough estimate: about a sixth of the Audiencia of Quito\'s people (present Ecuador 0.53 million in 1821, Gapminder/UN via Statista)',
            '粗略估计：约为基多检审法院辖区人口之六分之一（今厄瓜多尔范围1821年0.53百万，Statista所载Gapminder/联合国序列）')],
    PER: [M(1471.49, 1840, 'gis', PB, *PC, 1.55, 1840, 'estimate', PB, *IP(1840, 1836, 1850)),
          M(1471.49, 1843, 'gis', PB, *PC, 1.75, 1843, 'estimate', PB, *IP(1843, 1836, 1850)),
          M(1471.49, 1855, 'gis', PB, *PC, 2.001, 1850, 'census', PB, 'the count of 1850, 2,001,123 (enwiki "Demographic history of Peru")', '1850年统计2,001,123（英文维基“Demographic history of Peru”）'),
          M(1471.49, 1866, 'gis', PB, *PC, 2.55, 1866, 'estimate', PB, *IP(1866, 1862, 1876)),
          M(1471.49, 1876, 'gis', PB, *PC, 2.699, 1876, 'census', CT, 'the census of 1876, 2,699,106 (enwiki "Demographic history of Peru"; the Statesman\'s Year-Book gives '
            '2,660,881)', '1876年人口普查2,699,106（英文维基“Demographic history of Peru”；《政治家年鉴》作2,660,881）'),
          M(1471.49, 1880, 'gis', DP, *PC, 2.7, 1880, 'estimate', PB, 'the census of 1876 carried forward: no count during the war', '1876年人口普查数沿用：战时无统计'),
          M(1285.216, 1890, 'published', PB, *PA, 3.0, 1890, 'estimate', PB, 'interpolated for 1890 between 2,699,106 in 1876 and 3,690,000 in 1900 (enwiki "Demographic history of Peru")',
            '据1876年2,699,106与1900年3,690,000（英文维基“Demographic history of Peru”）内插之1890年数据'),
          M(1285.216, 1905, 'published', PB, *PA, 3.69, 1900, 'estimate', PB, 'the estimate for 1900, 3,690,000 (enwiki "Demographic history of Peru")', '1900年估计3,690,000（英文维基“Demographic history of Peru”）'),
          M(1285.216, 1925, 'published', PB, *PA, 5.14, 1925, 'estimate', PB, 'the estimate for 1925, 5,140,000 (enwiki "Demographic history of Peru")', '1925年估计5,140,000（英文维基“Demographic history of Peru”）'),
          M(1285.216, 1935, 'published', CT, *PA, 6.4, 1935, 'estimate', PB, 'interpolated for 1935 between 5,140,000 in 1925 and the census of 1940, 7,023,111', '据1925年5,140,000与1940年人口普查7,023,111内插之1935年数据'),
          M(1285.216, 1940, 'published', CT, *PA, 7.023, 1940, 'census', CT, *CEN(1940, '7,023,111', 'INEI')),
          M(1285.216, 1955, 'published', CT, *PA, 8.787, 1955, 'published', PB, *UN(1955, '8,787')),
          M(1285.216, 1961, 'published', CT, *PA, 10.42, 1961, 'census', CT, *CEN(1961, '10,420,357', 'INEI')),
          M(1285.216, 1963, 'published', CT, *PA, 11.0, 1963, 'estimate', PB, *IP(1963, 1961, 1972)),
          M(1285.216, 1965, 'published', CT, *PA, 11.608, 1965, 'published', PB, *UN(1965, '11,608')),
          M(1285.216, 1972, 'published', CT, *PA, 14.122, 1972, 'census', CT, *CEN(1972, '14,121,564', 'INEI')),
          M(1285.216, 1981, 'published', CT, *PA, 17.762, 1981, 'census', CT, *CEN(1981, '17,762,231', 'INEI')),
          M(1285.216, 1993, 'published', CT, *PA, 22.639, 1993, 'census', CT, *CEN(1993, '22,639,443', 'INEI')),
          M(1285.216, 2017, 'published', CT, *PA, 31.237, 2017, 'census', CT, *CEN(2017, '31,237,385 with the omitted population (29,381,884 counted)', 'INEI'))],
    ECU: [M(262.83, 1840, 'gis', PB, *EA, 0.7, 1840, 'estimate', PB, *GE(1840, '0.70')),
          M(262.83, 1850, 'gis', PB, *EA, 0.81, 1850, 'estimate', PB, *GE(1850, '0.81')),
          M(262.83, 1860, 'gis', PB, *EA, 0.92, 1860, 'estimate', PB, *GE(1860, '0.92')),
          M(262.83, 1870, 'gis', PB, *EA, 1.03, 1870, 'estimate', PB, *GE(1870, '1.03')),
          M(262.83, 1880, 'gis', PB, *EA, 1.15, 1880, 'estimate', PB, *GE(1880, '1.15')),
          M(262.83, 1890, 'gis', PB, *EA, 1.29, 1890, 'estimate', PB, *GE(1890, '1.29')),
          M(262.83, 1910, 'gis', PB, *EA, 1.68, 1910, 'estimate', PB, *GE(1910, '1.68')),
          M(262.83, 1930, 'gis', PB, *EA, 2.04, 1930, 'estimate', PB, *GE(1930, '2.04')),
          M(262.83, 1933, 'gis', PB, *EA, 2.19, 1933, 'estimate', PB, *GE(1933, '2.19')),
          M(262.83, 1937, 'gis', PB, *EA, 2.4, 1937, 'estimate', PB, *GE(1937, '2.40')),
          M(262.83, 1945, 'gis', PB, *EA, 2.91, 1945, 'estimate', PB, *GE(1945, '2.91')),
          M(262.83, 1955, 'gis', CT, *EA, 3.96, 1955, 'estimate', PB, *GE(1955, '3.96')),
          M(262.83, 1965, 'gis', CT, *EA, 5.24, 1965, 'estimate', PB, *GE(1965, '5.24')),
          M(262.83, 1970, 'gis', CT, *EA, 6.07, 1970, 'estimate', PB, *GE(1970, '6.07')),
          M(262.83, 1975, 'gis', CT, *EA, 6.99, 1975, 'estimate', PB, *GE(1975, '6.99')),
          M(262.83, 1990, 'gis', CT, *EA, 10.23, 1990, 'estimate', PB, *GE(1990, '10.23')),
          M(262.83, 2010, 'gis', CT, *EA, 15.01, 2010, 'estimate', PB, *GE(2010, '15.01')),
          M(262.83, 2020, 'gis', CT, *EA, 17.64, 2020, 'estimate', PB, *GE(2020, '17.64'))]}
POP_OUT = {(PE1, 1836)}   # the count of 1836 falls on the last year of P00962 (inside), kept for clarity
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, am, ac, aen, azh, p, py, pm, pc, pen, pzh) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e, (sid, s, e, ay)
        assert s <= py <= e or (pid_, py) in POP_OUT, (sid, s, e, py)
        asrc = X2(SRC[pid_], CLIO) if am == 'gis' else SRC[pid_]
        psrc = X2(SRC[pid_], XIN) if pm in ('estimate', 'census') and pid_ in (ECU, PER) else SRC[pid_]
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
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA if e != '' else '')
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
SP1, SPB, SPE, SEC = SRC[PE1], SRC[PBC], SRC[PER], SRC[ECU]
# the Peruvian Republic
ev('Peruvian War of Independence', '秘鲁独立战争', 'evt.war', 1811, 1826, [(PE1, 'party', ''), (CAS, 'party', '')],
   'The wars from the first risings (1811) to the surrender of the royalists at Callao (January 1826): San Martín\'s expedition (1820), Bolívar\'s and Sucre\'s campaigns of '
   '1823–1824.', '自最初之起事（1811年）至卡亚俄保王派投降（1826年1月）之诸战争：圣马丁之远征（1820年），玻利瓦尔与苏克雷1823—1824年之战役。', SP1, wikidata='Q68478')
ev('Declaration of the independence of Peru', '秘鲁独立宣言', 'evt.independence', 1821, 1821, [(PE1, 'party', ST_), (CAS, 'affected', '')],
   'An open cabildo in Lima signed the act of independence on 15 July 1821 and San Martín proclaimed it on 28 July; he took the title of Protector on 3 August.',
   '利马公开市政会议于1821年7月15日签署独立法案，圣马丁于7月28日宣布独立；8月3日其就任护国公。', SP1)
ev('First Constituent Congress of Peru', '秘鲁第一届制宪国会', 'evt.congress', 1822, 1825, [(PE1, 'party', PH_)],
   'Installed on 20 September 1822, when San Martín resigned before it; it named the Supreme Governing Junta, adopted the constitution of 1823 and gave Bolívar dictatorial '
   'powers (February 1824).', '1822年9月20日开幕，圣马丁于其前辞职；其任命最高执政委员会，通过1823年宪法，并授玻利瓦尔独裁权（1824年2月）。', SP1)
ev('Guayaquil Conference', '瓜亚基尔会议', 'evt.congress', 1822, 1822, [(PE1, 'party', ''), (GCO, 'party', ''), (GYQ, 'affected', '')],
   'San Martín and Bolívar met at Guayaquil on 26–27 July 1822, days after Bolívar had annexed the province to Colombia; San Martín withdrew from Peru soon after.',
   '圣马丁与玻利瓦尔于1822年7月26—27日在瓜亚基尔会晤，时玻利瓦尔已将该省并入哥伦比亚数日；其后不久圣马丁退出秘鲁。', SP1, wikidata='Q1441451')
ev('Battle of Ayacucho', '阿亚库乔之战', 'evt.battle', 1824, 1824, [(PE1, 'party', PH_), (GCO, 'party', ''), (CAS, 'party', '')],
   'Sucre\'s army defeated Viceroy La Serna on 9 December 1824, ending Spanish rule in Peru; it came ten months after Congress made Bolívar dictator (10 February 1824).',
   '苏克雷之军于1824年12月9日击败总督拉塞尔纳，终结西班牙在秘鲁之统治；时距国会授玻利瓦尔独裁权（1824年2月10日）十个月。', SP1, wikidata='Q934157')
ev('Repudiation of the Lifetime Constitution in Peru', '秘鲁废弃《终身宪法》', 'evt.reform', 1827, 1827, [(PE1, 'party', PH_)],
   'The cabildo of Lima repudiated Bolívar\'s Lifetime Constitution on 27 January 1827; a new congress elected La Mar president on 9 June 1827.', '利马市政会议于1827年1月27日废弃玻利瓦尔之《终身宪法》；'
   '新国会于1827年6月9日选拉马尔为总统。', SP1)
ev('Gran Colombia–Peru War', '大哥伦比亚—秘鲁战争', 'evt.war', 1828, 1829, [(PE1, 'party', ''), (GCO, 'party', '')],
   'La Mar invaded the Southern District of Colombia; Sucre beat him at Tarqui (27 February 1829) and the Treaty of Guayaquil restored the borders.',
   '拉马尔入侵哥伦比亚南方区；苏克雷于塔尔基将其击败（1829年2月27日），瓜亚基尔条约恢复边界。', SP1, wikidata='Q1972316')
ev('Peruvian Civil War of 1834', '1834年秘鲁内战', 'evt.civil_war', 1834, 1834, [(PE1, 'party', '')],
   'Gamarra\'s party proclaimed Bermúdez Supreme Chief against Orbegoso (January 1834); a popular rising restored Orbegoso in Lima and the armies embraced at Maquinhuayo (April).',
   '加马拉派拥立贝穆德斯为最高首领反对奥尔贝戈索（1834年1月）；民众起事使奥尔贝戈索复位于利马，两军于马金瓦约相拥和解（4月）。', SP1, wikidata='Q16473092')
ev('Salaverry–Santa Cruz War', '萨拉韦里—圣克鲁斯战争', 'evt.war', 1835, 1836, [(PE1, 'party', EN_), (PBC, 'party', ST_), (BOL, 'party', '')],
   'Orbegoso called in Santa Cruz against Salaverry\'s coup; Santa Cruz won at Yanacocha (August 1835) and Socabaya (7 February 1836), and the assemblies of Sicuani and Huaura '
   'created the South- and North-Peruvian States, confederated with Bolivia on 28 October 1836.', '奥尔贝戈索召圣克鲁斯以对抗萨拉韦里之政变；圣克鲁斯于亚纳科查（1835年8月）与索卡巴亚'
   '（1836年2月7日）获胜，西奎尼与瓦乌拉议会建立南、北秘鲁国，于1836年10月28日与玻利维亚组成邦联。', SP1, wikidata='Q5887865')
# the Confederation
ev('Pact of Tacna', '塔克纳条约', 'evt.treaty', 1837, 1837, [(PBC, 'party', ''), (BOL, 'party', '')],
   'The congress of plenipotentiaries at Tacna signed the fundamental law of the confederation on 1 May 1837; none of the three member congresses ratified it.',
   '塔克纳全权代表大会于1837年5月1日签署邦联根本法；三个成员国国会均未批准。', SPB)
ev('War of the Confederation', '邦联战争', 'evt.war', 1836, 1839, [(PBC, 'party', EN_), (PER, 'party', ST_), (CHL, 'party', '')],
   'Chile (December 1836) and the Argentine Confederation (1837) declared war on the Peru–Bolivian Confederation; after the Treaty of Paucarpata (1837) failed, the United '
   'Restoration Army of Chileans and Peruvian exiles landed again (1838) and won at Yungay.', '智利（1836年12月）与阿根廷邦联（1837年）对秘鲁—玻利维亚邦联宣战；保卡尔帕塔条约（1837年）失败后，'
   '智利人与秘鲁流亡者之联合复国军再度登陆（1838年）并于永盖获胜。', SPB, wikidata='Q601811')
ev('Battle of Yungay', '永盖之战', 'evt.battle', 1839, 1839, [(PBC, 'party', ''), (PER, 'party', ''), (CHL, 'party', '')],
   'Bulnes\'s United Restoration Army defeated Santa Cruz on 20 January 1839; the confederation collapsed and Santa Cruz resigned on 20 February.',
   '布尔内斯之联合复国军于1839年1月20日击败圣克鲁斯；邦联瓦解，圣克鲁斯于2月20日辞职。', SPB, wikidata='Q2890439')
# Peru
ev('Battle of Ingavi', '因加维之战', 'evt.battle', 1841, 1841, [(PER, 'party', PH_), (BOL, 'party', '')],
   'Gamarra, invading Bolivia, was defeated and killed by Ballivián on 18 November 1841; the military anarchy followed.', '入侵玻利维亚之加马拉于1841年11月18日为巴利维安击败并阵亡；随后为军事无政府期。',
   SPE, wikidata='Q1782533')
ev('Peruvian Civil War of 1843–1844', '1843—1844年秘鲁内战', 'evt.civil_war', 1843, 1844, [(PER, 'party', '')],
   'The juntas of the southern "Free Departments" under Nieto and then Castilla fought Vivanco\'s Directorate and beat it at Carmen Alto (22 July 1844).',
   '南方“自由省份”之委员会先后由涅托与卡斯蒂利亚领导，与比万科之督政府作战，于卡门阿尔托将其击败（1844年7月22日）。', SPE, wikidata='Q16573170')
ev('Election of Ramón Castilla (1845)', '拉蒙·卡斯蒂利亚当选（1845年）', 'evt.election', 1845, 1845, [(PER, 'party', PH_)],
   'Congress proclaimed Castilla president, inaugurated on 20 April 1845, ending the military anarchy.', '国会宣布卡斯蒂利亚当选总统，1845年4月20日就职，军事无政府期结束。', SPE)
ev('Liberal Revolution of 1854', '1854年自由派革命', 'evt.revolution', 1854, 1855, [(PER, 'party', '')],
   'Castilla\'s rising against Echenique abolished Indian tribute and slavery (1854) and won at La Palma (5 January 1855).', '卡斯蒂利亚反对埃切尼克之起事废除印第安人贡赋与奴隶制（1854年），'
   '并于拉帕尔马获胜（1855年1月5日）。', SPE, wikidata='Q5479162')
ev('Peruvian Civil War of 1856–1858', '1856—1858年秘鲁内战', 'evt.civil_war', 1856, 1858, [(PER, 'party', '')],
   'Vivanco\'s conservative rising against Castilla and the liberal constitution of 1856, ended with the storming of Arequipa (March 1858).', '比万科反对卡斯蒂利亚与1856年自由派宪法之保守派起事，'
   '以攻陷阿雷基帕（1858年3月）告终。', SPE, wikidata='Q5887718')
ev('Chincha Islands War', '钦查群岛战争', 'evt.war', 1864, 1866, [(PER, 'party', PH_), (CAS, 'party', ''), (CHL, 'party', ''), (ECU, 'party', '')],
   'Spain seized the guano islands (April 1864); the Vivanco–Pareja treaty provoked Prado\'s rising (November 1865), which allied Peru with Chile, Ecuador and Bolivia against Spain.',
   '西班牙夺取鸟粪群岛（1864年4月）；比万科—帕雷哈条约激起普拉多起事（1865年11月），秘鲁遂与智利、厄瓜多尔、玻利维亚结盟对抗西班牙。', SPE, wikidata='Q742813')
ev('Battle of Callao', '卡亚俄之战', 'evt.battle', 1866, 1866, [(PER, 'party', ''), (CAS, 'party', '')],
   'Méndez Núñez\'s squadron bombarded Callao on 2 May 1866 and withdrew from the Pacific.', '门德斯·努涅斯之舰队于1866年5月2日炮击卡亚俄，随后撤出太平洋。', SPE, wikidata='Q2394918')
ev('Fall of Mariano Ignacio Prado (1868)', '马里亚诺·伊格纳西奥·普拉多下台（1868年）', 'evt.revolt', 1867, 1868, [(PER, 'party', PH_)],
   'The risings of Arequipa (Diez Canseco) and Chiclayo (Balta) forced Prado to resign (January 1868); Balta was elected and took office on 2 August 1868.',
   '阿雷基帕（迪埃斯·坎塞科）与奇克拉约（巴尔塔）起事迫普拉多辞职（1868年1月）；巴尔塔当选，1868年8月2日就职。', SPE)
ev('War of the Pacific', '太平洋战争', 'evt.war', 1879, 1884, [(PER, 'party', PH_), (CHL, 'party', ''), (BOL, 'party', '')],
   'Chile declared war on Peru on 5 April 1879; it took Tarapacá, Tacna and Lima (January 1881) and occupied the coast until the Treaty of Ancón; Peru lost Tarapacá and Arica.',
   '智利于1879年4月5日对秘鲁宣战；夺取塔拉帕卡、塔克纳与利马（1881年1月），占领沿海至安孔条约；秘鲁丧失塔拉帕卡与阿里卡。', SPE, wikidata='Q152004')
ev('Battle of San Juan and Chorrillos', '圣胡安与乔里约斯之战', 'evt.battle', 1881, 1881, [(PER, 'party', ''), (CHL, 'party', '')],
   'The Chilean army broke Piérola\'s lines south of Lima on 13 January 1881 and won again at Miraflores; Lima was occupied on 17 January.', '智利军于1881年1月13日突破皮耶罗拉在利马以南之防线，'
   '复胜于米拉弗洛雷斯；1月17日占领利马。', SPE, wikidata='Q3772977')
ev('Treaty of Ancón', '安孔条约', 'evt.treaty', 1883, 1883, [(PER, 'party', ''), (CHL, 'party', '')],
   'Iglesias\'s government ceded Tarapacá and left Tacna and Arica to Chile for ten years (20 October 1883); the Chilean forces left Lima.', '伊格莱西亚斯政府割让塔拉帕卡，'
   '并将塔克纳与阿里卡交智利十年（1883年10月20日）；智利军撤出利马。', SPE, wikidata='Q1475005')
ev('Peruvian Civil War of 1884–1885', '1884—1885年秘鲁内战', 'evt.civil_war', 1884, 1885, [(PER, 'party', PH_)],
   'Cáceres fought Iglesias\'s government recognised by Chile and took Lima (December 1885); Iglesias resigned and Arenas\'s council called elections that made Cáceres president.',
   '卡塞雷斯与获智利承认之伊格莱西亚斯政府作战并攻取利马（1885年12月）；伊格莱西亚斯辞职，阿雷纳斯之委员会召集选举，卡塞雷斯当选总统。', SPE, wikidata='Q2834353')
ev('Peruvian Civil War of 1894–1895', '1894—1895年秘鲁内战', 'evt.civil_war', 1894, 1895, [(PER, 'party', PH_)],
   'The Civil–Democratic Coalition rose against Cáceres\'s disputed return; Piérola\'s montoneros entered Lima in March 1895.', '文官—民主联盟起事反对卡塞雷斯有争议之再度执政；皮耶罗拉之游击队于1895年3月进入利马。',
   SPE, wikidata='Q5887721')
ev('1914 Peruvian coup d\'état', '1914年秘鲁政变', 'evt.coup', 1914, 1914, [(PER, 'party', '')],
   'Colonel Benavides deposed Billinghurst on 4 February 1914 with the backing of the Civilista elite.', '贝纳维德斯上校于1914年2月4日在文官党精英支持下废黜比林赫斯特。', SPE, wikidata='Q96023960')
ev('1919 Peruvian coup d\'état', '1919年秘鲁政变', 'evt.coup', 1919, 1919, [(PER, 'party', PH_)],
   'Leguía, the president-elect, seized power on 4 July 1919 to forestall Congress, beginning the Oncenio.', '当选总统莱吉亚于1919年7月4日夺权以先发制国会，开启“十一年”。', SPE, wikidata='Q74728118')
ev('1930 Peruvian coup d\'état', '1930年秘鲁政变', 'evt.coup', 1930, 1930, [(PER, 'party', PH_)],
   'Commander Sánchez Cerro rose at Arequipa on 22 August 1930; Leguía was deposed on 25 August and died in prison (1932).', '桑切斯·塞罗少校于1930年8月22日在阿雷基帕起事；莱吉亚于8月25日被废，'
   '1932年死于狱中。', SPE, wikidata='Q102427006')
d.link_event('E07767', PER, 'party', '', source=SPE)
ev('Election of Manuel Prado (1939)', '曼努埃尔·普拉多当选（1939年）', 'evt.election', 1939, 1939, [(PER, 'party', PH_)],
   'Prado, Benavides\'s candidate, won the election of October 1939 and took office on 8 December 1939.', '贝纳维德斯属意之普拉多赢得1939年10月选举，1939年12月8日就职。', SPE)
ev('Ecuadorian–Peruvian War', '厄瓜多尔—秘鲁战争', 'evt.war', 1941, 1941, [(PER, 'party', ''), (ECU, 'party', '')],
   'Peru overran El Oro and the disputed Amazonian lands in July 1941; the war ended with the Rio Protocol.', '秘鲁于1941年7月攻占埃尔奥罗与有争议之亚马孙土地；战争以里约议定书告终。', SPE, wikidata='Q1500631')
ev('Rio Protocol', '里约议定书', 'evt.treaty', 1942, 1942, [(PER, 'party', ''), (ECU, 'party', '')],
   'Signed at Rio de Janeiro on 29 January 1942 under the guarantee of the United States, Brazil, Argentina and Chile, it gave Peru most of the disputed Amazonian territory.',
   '1942年1月29日在里约热内卢签署，由美国、巴西、阿根廷与智利担保，将大部分有争议之亚马孙领土划归秘鲁。', SEC, wikidata='Q1801868')
ev('1948 Peruvian coup d\'état', '1948年秘鲁政变', 'evt.coup', 1948, 1948, [(PER, 'party', PH_)],
   'General Odría rose at Arequipa on 27 October 1948 and deposed Bustamante on 29 October.', '奥德里亚将军于1948年10月27日在阿雷基帕起事，10月29日废黜布斯塔曼特。', SPE, wikidata='Q115743689')
ev('Election of Manuel Prado (1956)', '曼努埃尔·普拉多当选（1956年）', 'evt.election', 1956, 1956, [(PER, 'party', PH_)],
   'Prado won the election of June 1956 with APRA\'s votes and took office on 28 July 1956.', '普拉多借阿普拉党之选票赢得1956年6月选举，1956年7月28日就职。', SPE)
ev('1962 Peruvian coup d\'état', '1962年秘鲁政变', 'evt.coup', 1962, 1962, [(PER, 'party', PH_)],
   'The armed forces deposed Prado on 18 July 1962, annulling an election in which Haya de la Torre had led.', '武装部队于1962年7月18日废黜普拉多，宣布阿亚·德拉托雷领先之选举无效。', SPE, wikidata='Q102046883')
ev('Election of Fernando Belaúnde (1963)', '费尔南多·贝朗德当选（1963年）', 'evt.election', 1963, 1963, [(PER, 'party', PH_)],
   'Belaúnde won the election held by the junta on 9 June 1963 and took office on 28 July.', '贝朗德赢得军政府于1963年6月9日举行之选举，7月28日就职。', SPE)
ev('1968 Peruvian coup d\'état', '1968年秘鲁政变', 'evt.coup', 1968, 1968, [(PER, 'party', PH_)],
   'General Velasco deposed Belaúnde on 3 October 1968 and installed the Revolutionary Government of the Armed Forces.', '贝拉斯科将军于1968年10月3日废黜贝朗德，建立武装部队革命政府。', SPE, wikidata='Q60728640')
ev('Return to civilian rule in Peru (1980)', '秘鲁恢复文人统治（1980年）', 'evt.election', 1980, 1980, [(PER, 'party', PH_)],
   'Belaúnde won the election of May 1980 under the constitution of 1979 and took office on 28 July 1980; the Shining Path began its war on election eve.', '贝朗德依1979年宪法赢得1980年5月选举，'
   '1980年7月28日就职；光辉道路于选举前夕发动战争。', SPE)
ev('Internal conflict in Peru', '秘鲁国内冲突', 'evt.civil_war', 1980, '', [(PER, 'party', '')],
   'The Shining Path and the MRTA fought the state from 1980; about 69,000 died by 2000 (Truth and Reconciliation Commission); remnants remain in the VRAEM valleys.',
   '光辉道路与图帕克·阿马鲁革命运动自1980年起与国家作战；至2000年约六万九千人死亡（真相与和解委员会）；残部仍存于阿普里马克、埃内与曼塔罗河谷。', SPE, wikidata='Q852133')
ev('1992 Peruvian self-coup', '1992年秘鲁自我政变', 'evt.coup', 1992, 1992, [(PER, 'party', PH_)],
   'Fujimori dissolved Congress and suspended the constitution on 5 April 1992 with the army\'s backing.', '藤森于1992年4月5日在军队支持下解散国会并中止宪法。', SPE, wikidata='Q2893606')
ev('Cenepa War', '塞内帕战争', 'evt.war', 1995, 1995, [(PER, 'party', ''), (ECU, 'party', '')],
   'Fighting in the upper Cenepa valley (January–February 1995) ended in a ceasefire; the Brasília peace of 1998 settled the border.', '上塞内帕河谷之战斗（1995年1—2月）以停火告终；1998年巴西利亚和约解决边界。',
   SEC, wikidata='Q2337340')
ev('2000 Peruvian general election', '2000年秘鲁大选', 'evt.election', 2000, 2000, [(PER, 'party', PH_)],
   'Fujimori\'s disputed third election; the Vladivideos scandal drove him to flee to Japan and Congress removed him (21 November 2000); Paniagua led the transition.',
   '藤森有争议之第三次当选；“弗拉迪录像”丑闻使其逃往日本，国会将其免职（2000年11月21日）；帕尼亚瓜领导过渡。', SPE, wikidata='Q1627570')
ev('2022 Peruvian self-coup attempt', '2022年秘鲁自我政变未遂', 'evt.coup', 2022, 2022, [(PER, 'party', '')],
   'Castillo tried to dissolve Congress on 7 December 2022; Congress removed him the same day and Boluarte succeeded.', '卡斯蒂略于2022年12月7日企图解散国会；国会当日将其罢免，由博卢阿尔特继任。',
   SPE, wikidata='Q115626981')
ev('2026 Peruvian general election', '2026年秘鲁大选', 'evt.election', 2026, 2026, [(PER, 'party', '')],
   'The first elections for a bicameral Congress since 1992; Keiko Fujimori won the presidential run-off of June by fewer than 50,000 votes and took office on 28 July 2026.',
   '1992年以来首次两院制国会选举；藤森庆子以不足五万票之差赢得6月总统决选，2026年7月28日就职。', X2(SPE, XIN), wikidata='Q106625113')
# Ecuador
if not any(x['event_id'] == 'E07757' and x['polity_id'] == ECU and x['marks'] == ST_ for x in d.t['event_polities']):
    d.link_event('E07757', ECU, 'party', ST_, source=SEC)
ev('March Revolution (Ecuador)', '三月革命（厄瓜多尔）', 'evt.revolution', 1845, 1845, [(ECU, 'party', PH_)],
   'Guayaquil rose against Flores on 6 March 1845; a provisional triumvirate under Olmedo governed until Roca\'s election, and Flores went into exile under the Treaty of La Virginia.',
   '瓜亚基尔于1845年3月6日起事反对弗洛雷斯；奥尔梅多领导之临时三人执政治理至罗卡当选，弗洛雷斯依拉维尔希尼亚条约流亡。', SEC, wikidata='Q10746587')
ev('Ecuadorian crisis of 1859', '1859年厄瓜多尔危机', 'evt.civil_war', 1859, 1860, [(ECU, 'party', PH_), (PER, 'party', '')],
   'Under a Peruvian blockade Robles\'s government collapsed into four rival governments (Quito, Guayaquil, Cuenca, Loja); Franco ceded border lands to Peru at Mapasingue (1860), and '
   'García Moreno and Flores took Guayaquil on 24 September 1860.', '在秘鲁封锁下罗夫莱斯政府崩解为四个对立政府（基多、瓜亚基尔、昆卡、洛哈）；弗朗哥于马帕辛格向秘鲁割让边地（1860年），'
   '加西亚·莫雷诺与弗洛雷斯于1860年9月24日攻取瓜亚基尔。', SEC)
ev('National Convention of 1861 (Ecuador)', '1861年国民大会（厄瓜多尔）', 'evt.congress', 1861, 1861, [(ECU, 'party', PH_)],
   'The convention made García Moreno interim (17 January) and constitutional president (2 April 1861) and adopted the constitution of 1861.', '国民大会推举加西亚·莫雷诺为临时总统（1月17日）'
   '与宪政总统（1861年4月2日），并通过1861年宪法。', SEC)
ev('Assassination of Gabriel García Moreno', '加夫列尔·加西亚·莫雷诺遇刺', 'evt.assassination', 1875, 1875, [(ECU, 'party', '')],
   'García Moreno was cut down at the presidential palace in Quito on 6 August 1875, at the start of his third term.', '加西亚·莫雷诺于1875年8月6日在基多总统府遇刺身亡，时值其第三任期之初。', SEC)
ev('Veintemilla\'s coup (1876)', '温蒂米利亚政变（1876年）', 'evt.coup', 1876, 1876, [(ECU, 'party', PH_)],
   'General Veintemilla rose at Guayaquil on 8 September 1876, beat Borrero\'s forces at Galte and entered Quito in December.', '温蒂米利亚将军于1876年9月8日在瓜亚基尔起事，于加尔特击败博雷罗之军，12月入基多。', SEC)
ev('Restoration war against Veintemilla', '反温蒂米利亚之“复辟”战争', 'evt.civil_war', 1882, 1883, [(ECU, 'party', PH_)],
   'Conservatives and liberals rose when Veintemilla proclaimed himself Supreme Chief (1882); the Provisional Government of Quito, Alfaro in Manabí and the armies of the south '
   'took Guayaquil on 9 July 1883.', '温蒂米利亚自立为最高首领（1882年）后保守派与自由派起事；基多临时政府、马纳比之阿尔法罗与南方诸军于1883年7月9日攻取瓜亚基尔。', SEC)
ev('Liberal Revolution of 1895', '1895年自由派革命', 'evt.revolution', 1895, 1895, [(ECU, 'party', PH_)],
   'Guayaquil proclaimed Alfaro Supreme Chief on 5 June 1895; he took Quito in September after Gatazo.', '瓜亚基尔于1895年6月5日拥阿尔法罗为最高首领；其于加塔索之战后9月攻取基多。', SEC, wikidata='Q1822896')
ev('Murder of Eloy Alfaro', '埃洛伊·阿尔法罗遇害', 'evt.assassination', 1912, 1912, [(ECU, 'party', '')],
   'After the civil war of 1911–1912 Alfaro and his companions were dragged from prison and burned by a mob in Quito on 28 January 1912 (the "Hoguera Bárbara").',
   '1911—1912年内战后，阿尔法罗及其同伴于1912年1月28日在基多被暴民拖出监狱焚烧（“野蛮篝火”）。', SEC)
ev('July Revolution (Ecuador)', '七月革命（厄瓜多尔）', 'evt.coup', 1925, 1925, [(ECU, 'party', PH_)],
   'Young officers of the League of Military deposed Córdova on 9 July 1925 and set up provisional government juntas against the Guayaquil banks.', '军人联盟之青年军官于1925年7月9日废黜科尔多瓦，'
   '建立反对瓜亚基尔银行之临时政府委员会。', SEC, wikidata='Q1712418')
ev('Fall of Isidro Ayora', '伊西德罗·阿约拉下台', 'evt.coup', 1931, 1931, [(ECU, 'party', PH_)],
   'A barracks revolt forced Ayora to resign on 24 August 1931; a decade of acting presidents followed.', '兵营哗变迫阿约拉于1931年8月24日辞职；其后十年代理总统迭出。', SEC)
ev('Four Days\' War (1932)', '四日战争（1932年）', 'evt.civil_war', 1932, 1932, [(ECU, 'party', '')],
   'Fighting in Quito (28 August – 1 September 1932) after Congress disqualified the president-elect Neptalí Bonifaz.', '国会取消当选总统内普塔利·博尼法斯资格后基多之战斗（1932年8月28日—9月1日）。', SEC)
ev('Overthrow of Velasco Ibarra (1935)', '贝拉斯科·伊瓦拉被推翻（1935年）', 'evt.coup', 1935, 1935, [(ECU, 'party', PH_)],
   'The army deposed Velasco Ibarra (21 August 1935) after he tried to dissolve Congress and named Federico Páez Supreme Chief (26 September).', '贝拉斯科·伊瓦拉企图解散国会后，'
   '军队将其废黜（1935年8月21日），并任命费德里科·派斯为最高首领（9月26日）。', SEC)
ev('Constituent Assembly of 1938 (Ecuador)', '1938年制宪大会（厄瓜多尔）', 'evt.congress', 1938, 1938, [(ECU, 'party', PH_)],
   'Enríquez Gallo handed power to an assembly that met on 10 August 1938 and chose Borrero and then Mosquera Narváez as president.', '恩里克斯·加略将权力交予1938年8月10日开会之制宪大会，'
   '其先后选博雷罗与莫斯克拉·纳瓦埃斯为总统。', SEC)
ev('La Gloriosa (1944)', '“光荣革命”（1944年）', 'evt.revolution', 1944, 1944, [(ECU, 'party', '')],
   'The rising of Guayaquil on 28 May 1944 overthrew Arroyo del Río after the defeat of 1941 and brought Velasco Ibarra back.', '1944年5月28日瓜亚基尔起义在1941年战败后推翻阿罗约·德尔里奥，迎回贝拉斯科·伊瓦拉。', SEC)
ev('Election of Galo Plaza (1948)', '加洛·普拉萨当选（1948年）', 'evt.election', 1948, 1948, [(ECU, 'party', PH_)],
   'Galo Plaza won the election of June 1948 and took office on 1 September, the first of three presidents to complete their terms.', '加洛·普拉萨赢得1948年6月选举，9月1日就职，为接连三位完成任期总统之首。', SEC)
ev('1963 Ecuadorian coup d\'état', '1963年厄瓜多尔政变', 'evt.coup', 1963, 1963, [(ECU, 'party', PH_)],
   'The armed forces deposed Arosemena Monroy on 11 July 1963 and set up a four-man Military Government Junta.', '武装部队于1963年7月11日废黜阿罗塞梅纳·蒙罗伊，成立四人军政府。', SEC, wikidata='Q126080238')
ev('Fall of the Ecuadorian military junta (1966)', '厄瓜多尔军政府倒台（1966年）', 'evt.revolt', 1966, 1966, [(ECU, 'party', PH_)],
   'Student and commercial protests forced the junta out on 29 March 1966; the notables named Clemente Yerovi interim president.', '学生与商界抗议迫军政府于1966年3月29日下台；名流推举克莱门特·耶罗维为临时总统。', SEC)
ev('El Carnavalazo', '“狂欢节政变”', 'evt.coup', 1972, 1972, [(ECU, 'party', PH_)],
   'General Rodríguez Lara deposed Velasco Ibarra on 15 February 1972, before an election the populist Assad Bucaram was expected to win.', '罗德里格斯·拉腊将军于1972年2月15日废黜贝拉斯科·伊瓦拉，'
   '时值民粹派阿萨德·布卡拉姆预期获胜之选举以前。', SEC, wikidata='Q116762709')
ev('1978–1979 Ecuadorian general election', '1978—1979年厄瓜多尔大选', 'evt.election', 1978, 1979, [(ECU, 'party', PH_)],
   'After the referendum on the constitution of 1978, Jaime Roldós won the run-off of April 1979 and took office on 10 August 1979.', '1978年宪法公投后，海梅·罗尔多斯赢得1979年4月决选，'
   '1979年8月10日就职。', SEC)
ev('Paquisha War', '帕基沙战争', 'evt.war', 1981, 1981, [(ECU, 'party', ''), (PER, 'party', '')],
   'Clashes in the Cordillera del Cóndor in January–February 1981 ended with Peru retaking the posts.', '1981年1—2月于孔多尔山脉之冲突以秘鲁夺回哨所告终。', SEC, wikidata='Q1760930')
ev('2000 Ecuadorian coup d\'état', '2000年厄瓜多尔政变', 'evt.coup', 2000, 2000, [(ECU, 'party', '')],
   'Indigenous protesters and colonels under Lucio Gutiérrez took the Congress building on 21 January 2000; the high command handed power to vice-president Noboa next day.',
   '原住民抗议者与卢西奥·古铁雷斯率领之上校们于2000年1月21日占领国会大楼；次日最高统帅部将权力交予副总统诺沃亚。', SEC, wikidata='Q4120789')
ev('Ecuadorian Constituent Assembly of 2007–2008', '2007—2008年厄瓜多尔制宪大会', 'evt.congress', 2007, 2008, [(ECU, 'party', PH_)],
   'Called by Correa after his inauguration (15 January 2007), it drafted the constitution of 2008, approved by referendum in September 2008.', '科雷亚就职（2007年1月15日）后召集，起草2008年宪法，'
   '经2008年9月公投通过。', SEC)
ev('2010 Ecuadorian crisis', '2010年厄瓜多尔危机', 'evt.revolt', 2010, 2010, [(ECU, 'party', '')],
   'A police revolt on 30 September 2010 held Correa in a hospital until the army freed him.', '2010年9月30日警察叛乱将科雷亚困于医院，至军队将其救出。', SEC, wikidata='Q1787420')
ev('2017 Ecuadorian general election', '2017年厄瓜多尔大选', 'evt.election', 2017, 2017, [(ECU, 'party', PH_)],
   'Lenín Moreno, Correa\'s former vice-president, won the run-off of April 2017 and took office on 24 May 2017.', '科雷亚之前副总统列宁·莫雷诺赢得2017年4月决选，2017年5月24日就职。', SEC)
ev('Ecuadorian conflict (2024–present)', '厄瓜多尔冲突（2024年至今）', 'evt.civil_war', 2024, '', [(ECU, 'party', '')],
   'Noboa declared an internal armed conflict against the gangs on 9 January 2024; states of emergency and curfews continued through 2026.', '诺沃亚于2024年1月9日对帮派宣布国内武装冲突；'
   '紧急状态与宵禁持续至2026年。', X2(SEC, XIN), wikidata='Q124221028')
# the Free Province of Guayaquil
ev('Independence of Guayaquil', '瓜亚基尔独立', 'evt.independence', 1820, 1820, [(GYQ, 'party', ST_), (CAS, 'affected', '')],
   'Officers of the garrison and the city\'s patriots seized the barracks on 9 October 1820 and declared Guayaquil independent; Olmedo became Political Chief.',
   '驻军军官与城中爱国者于1820年10月9日夺取兵营并宣布瓜亚基尔独立；奥尔梅多任政治首领。', GYSRC)
ev('Battle of Yaguachi', '亚瓜奇之战', 'evt.battle', 1821, 1821, [(GYQ, 'party', ''), (GCO, 'party', ''), (CAS, 'party', '')],
   'Sucre and the Guayaquil troops defeated the royalists at Yaguachi on 19 August 1821, securing the province.', '苏克雷与瓜亚基尔军于1821年8月19日在亚瓜奇击败保王派，保住该省。', GYSRC, wikidata='Q2890399')
ev('Battle of Pichincha', '皮钦查之战', 'evt.battle', 1822, 1822, [(GYQ, 'party', ''), (GCO, 'party', ''), (CAS, 'party', '')],
   'Sucre\'s army of Colombians, Peruvians and the Guayaquil division defeated Aymerich on the slopes of Pichincha on 24 May 1822; Quito surrendered the next day.',
   '苏克雷率哥伦比亚人、秘鲁人与瓜亚基尔师于1822年5月24日在皮钦查山坡击败艾梅里奇；次日基多投降。', GYSRC, wikidata='Q1402751')
ev('Annexation of Guayaquil to Colombia', '瓜亚基尔并入哥伦比亚', 'evt.annexation', 1822, 1822, [(GYQ, 'party', EN_), (GCO, 'party', '')],
   'Bolívar entered Guayaquil with his army on 11 July 1822, took the political and military command on 13 July and had the electoral college vote the annexation on 31 July.',
   '玻利瓦尔于1822年7月11日率军入瓜亚基尔，7月13日接掌政治与军事指挥权，并令选举团于7月31日表决并入。', GYSRC)

# ------------------------------------------------------------------ 9. records (exclusions.csv): C028, C040, C047
XS = []
XS.append(d.add_exclusion(name_en='State of Quito (1811–1812)', name_zh='基多国（1811—1812年）', start=1811, end=1812, start_precision=XA, end_precision=XA,
    region_id=REG, outcome='i1', related_polity_id=ECU, source=X2(W, ECW, WSE, XIN),
    reason_en='Tested in B4 (S345 C028; D13 a). The second Quito junta broke with the Regency (9–11 October 1811; enwiki "proclaimed its total independence from Spain"; '
              'WorldStatesmen "11 Oct 1811 - 8 Nov 1812 Estado de Quito declares independence, in rebellion") and its congress adopted the constitution of 15 February 1812, '
              'by which the State of Quito was "independent of any other State and Government as to its administration and internal economy" but recognised "as its Monarch '
              'Don Fernando Séptimo, provided that, free of French domination", he could reign without prejudice to it (the text, constitutionnet.org). A state that kept '
              'the king as its monarch claimed to be a self-governing part of the Spanish monarchy, as Cundinamarca under its constitution of 1811 (C024; S348 D3, whose '
              'years under Ferdinand are a nominal start), so it is not a polity of its own (I1; S322 R5 a); Montes took Quito on 8 November 1812 and the last army fell at '
              'Ibarra (1 December 1812). Under D13 b it would be added for 1811–1812 (about thirteen months, I3 passed) (S349)',
    reason_zh='于B4检验（S345 C028；D13 a）。基多第二届洪他与摄政会议决裂（1811年10月9—11日；英文维基“宣布完全脱离西班牙独立”；WorldStatesmen“1811年10月11日—1812年11月8日基多国宣布独立，叛乱中”），'
              '其议会通过1812年2月15日宪法，依此基多国“就其行政与内部经济而言独立于任何其他国家与政府”，但承认“堂费尔南多七世为其君主，只要其摆脱法国统治”而能无损于该宪法治国（宪法原文，constitutionnet.org）。'
              '以国王为君主之国家自称为西班牙君主国之自治部分，同昆迪纳马卡依其1811年宪法（C024；S348 D3，其奉斐迪南之年为名义起始），故非独立政体（I1；S322 R5 a）；蒙特斯于1812年11月8日攻取基多，'
              '最后之军队于伊巴拉覆灭（1812年12月1日）。依D13 b，将以1811—1812年（约十三个月，通过I3）增补（S349）'))
XS.append(d.add_exclusion(name_en='Iquicha (Huanta) (1825–1839)', name_zh='伊基查（万塔）（1825—1839年）', start=1825, end=1839, start_precision=XA, end_precision=XA,
    region_id=REG, outcome='i3', related_polity_id=PER, source=X2(W, TSW),
    reason_en='Tested in B4 (S345 C040; D14 a). The Iquichano peasants of the Huanta highlands under Antonio Huachaca, a brigadier of the Royal Army, rose for the Spanish king '
              'against the republic (March and December 1825, June 1826, October–November 1827), were beaten at Uchuraccay and Ccano (1828) and kept up a guerrilla from the '
              'jungle; they backed Orbegoso (1834) and the Confederation (1836–1839), when Huachaca was a justice of the peace and governor under Santa Cruz, and submitted '
              'by the Treaty of Yanallay (15 November 1839). They fought "for Religion, Crown and Homeland" and proclaimed no state of their own; "republiqueta" was the '
              'authorities\' word for the area they held (enwiki "Iquicha"), so they are a rising, not a polity (I3; S322 R5 a). Under D14 b the test would be deferred to '
              'the Stage 3 close (S349)',
    reason_zh='于B4检验（S345 C040；D14 a）。万塔高原之伊基查农民在王家军准将安东尼奥·瓦查卡率领下为西班牙国王起事反对共和国（1825年3月与12月、1826年6月、1827年10—11月），'
              '败于乌丘拉凯与卡诺（1828年），其后自丛林坚持游击；其支持奥尔贝戈索（1834年）与邦联（1836—1839年），其间瓦查卡于圣克鲁斯治下任治安法官与总督，并依亚纳利亚伊条约归顺（1839年11月15日）。'
              '其为“宗教、王冠与祖国”而战，未宣布自己之国家；“小共和国”乃当局对其所据地区之称呼（英文维基“Iquicha”），故为起事而非政体（I3；S322 R5 a）。依D14 b，检验将推迟至第三阶段收尾（S349）'))
XS.append(d.add_exclusion(name_en='Jungle Nation (Loreto) (1899–1900)', name_zh='丛林国（洛雷托）（1899—1900年）', start=1899, end=1900, start_precision=XA, end_precision=XA,
    region_id=REG, outcome='i3', related_polity_id=PER, source=X2(W, TSW, XIN),
    reason_en='Tested in B4 (S345 C047; D15 a). Colonel Emilio Vizcarra, the former prefect, proclaimed the department of Loreto independent as the "Jungle Nation" on 22 May '
              '1899 and styled himself Supreme Leader; López de Romaña sent troops against him and Joaquín Capelo as special commissioner and prefect of Loreto (1899–1900); '
              'Vizcarra was killed by a crowd at Moyobamba on 27 February 1900 and his state fell within days (enwiki "Jungle Nation"; Mora on Capelo). It held its ground '
              'for about nine months, under the year that I3 asks (the Mali Federation reading, S308), as the Federal State of Loreto of 1896 (C021). Under D15 b it would be '
              'added for 1899–1900 (S349)',
    reason_zh='于B4检验（S345 C047；D15 a）。前省长埃米利奥·比斯卡拉上校于1899年5月22日宣布洛雷托省独立为“丛林国”，自称最高领袖；洛佩斯·德罗马尼亚派兵讨伐，并派华金·卡佩洛任洛雷托特别专员兼省长'
              '（1899—1900年）；比斯卡拉于1900年2月27日在莫约班巴为群众所杀，其国数日内瓦解（英文维基“Jungle Nation”；莫拉论卡佩洛）。其据地约九个月，未达I3所要求之一年（马里联邦之解读，S308），'
              '同1896年洛雷托联邦州（C021）。依D15 b，将以1899—1900年增补（S349）'))

# ------------------------------------------------------------------ 10. administrations (W10; S345 C013; D16 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Real Audiencia of Quito (1563–1822)', name_zh='基多检审法院辖区（1563—1822年）', type='colony', start=1563, end=1822, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='ECU;COL;PER', wikidata='Q1759249', source=X2(W, ECW, WSE),
    note_en='W10 (S349; S345 C013): the audiencia and presidency of Quito created by the royal decree of 29 August 1563 (installed 1564), with Quito, Cuenca, Loja, Guayaquil, Popayán '
            'and Pasto, under the Viceroyalty of Peru (A0807) and from 1717/1739 of New Granada (A0824); suppressed 1718–1722; deposed by the juntas of 1809 and 1810–1812, whose '
            'State of Quito is recorded (X1541); Guayaquil free from 1820 (P02420); ended by Pichincha (24 May 1822) and the union with Colombia (P00960). Counted with the Crown of Castile.',
    note_zh='W10（S349；S345 C013）：依1563年8月29日王室法令设立（1564年开院）之基多检审法院与主席辖区，辖基多、昆卡、洛哈、瓜亚基尔、波帕扬与帕斯托，隶秘鲁总督辖区（A0807），1717/1739年起隶新格拉纳达（A0824）；'
            '1718—1722年中止；为1809年及1810—1812年诸洪他所黜，其基多国记录在案（X1541）；瓜亚基尔1820年起自由（P02420）；止于皮钦查之战（1822年5月24日）与并入哥伦比亚（P00960）。计入卡斯蒂利亚王国。')
ADM(name_en='Chilean occupation of Lima (1881–1884)', name_zh='智利占领利马（1881—1884年）', type='military_occupation', start=1881, end=1884, admin_polity_ids=CHL, native_polity_id='',
    present_day_codes='PER', wikidata='Q5098798', source=X2(W, TSW, WSP),
    note_en='W10 (S349; D16 a): Lima and the central coast under the Chilean army after Chorrillos and Miraflores (17 January 1881), with Patricio Lynch as governor (17 May 1881 – 23 October '
            '1883, WorldStatesmen) while Peruvian governments held the interior (P00992, not a gap: §3.3a, so no native polity is entered, V30), until the Chileans left Lima after the Treaty of Ancón (1883–1884). '
            'Tarapacá passed to Chile and Tacna and Arica were held by it (to 1929 and for good).',
    note_zh='W10（S349；D16 a）：乔里约斯与米拉弗洛雷斯之战后（1881年1月17日）智利军治下之利马与中部沿海，帕特里西奥·林奇任总督（1881年5月17日—1883年10月23日，WorldStatesmen），其间秘鲁政府据守内地'
            '（P00992，不构成中断：§3.3a，故不录本土政体，V30），至安孔条约后智利军撤出利马（1883—1884年）。塔拉帕卡归智利，塔克纳（至1929年）与阿里卡（永久）为其据有。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (PE1, 'Republic of Peru', 'part', '', 'Layer 1822–2024 (peak 1,471.5) covers the Peruvian Republic of 1821–1836 and the Republic of Peru (P00992) (date_check: start +1)',
         '图层1822—2024年（峰值1,471.5）涵盖1821—1836年秘鲁共和国与秘鲁共和国（P00992）（date_check：起始+1）'),
        (PER, 'Republic of Peru', 'part', 'Q419', 'Layer 1822–2024 (peak 1,471.5), with the Peruvian Republic of 1821–1836 (P00962)', '图层1822—2024年（峰值1,471.5），含1821—1836年秘鲁共和国（P00962）'),
        (PBC, 'Peru-Bolivian Confederation', 'same', 'Q899706', 'Layer 1836–1839 (3,195.6)', '图层1836—1839年（3,195.6）'),
        (ECU, 'Republic of Ecuador', 'same', 'Q736', 'Layer 1834–2024 (262.8); the polity is 1830– (date_check: start +4)', '图层1834—2024年（262.8）；本政体自1830年起（date_check：起始+4）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. flags (§7c): the national flags (Commons files checked through the Commons API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (PE1, 1821, 1822, 'Flag of Peru (1821–1822).svg', 'Flag of Peru', '秘鲁国旗', CT, 'San Martín\'s diagonal flag with the sun over the mountains, decreed 21 October 1820 (enwiki "Flag '
         'of Peru"); Torre Tagle\'s design of March 1822 was replaced in May', '圣马丁之斜分旗饰山上太阳，1820年10月21日颁令（英文维基“Flag of Peru”）；托雷·塔格莱1822年3月之设计于5月被取代'),
        (PE1, 1822, 1825, 'Flag of Peru (1822–1825).svg', 'Flag of Peru', '秘鲁国旗', CT, 'Red, white and red vertical stripes with a sun, decreed by Torre Tagle on 31 May 1822',
         '红白红竖条饰太阳，托雷·塔格莱1822年5月31日颁令'),
        (PE1, 1825, 1836, 'Flag of Peru (1825–1884).svg', 'Flag of the Peruvian Republic', '秘鲁共和国国旗', CT, 'The flag of the law of national symbols of 25 February 1825',
         '1825年2月25日国家象征法所定之旗'),
        (PBC, 1836, 1839, 'Flag of the Peru-Bolivian Confederation.svg', 'Flag of the Peru–Bolivian Confederation', '秘鲁—玻利维亚邦联旗', PB, 'The confederation\'s flag of the Pact '
         'of Tacna (1837), with the arms of the three states (Commons)', '《塔克纳条约》（1837年）所定之邦联旗，饰三国国徽（维基共享资源）'),
        (PER, 1838, 1884, 'Flag of Peru (1825–1884).svg', 'Flag of the Peruvian Republic', '秘鲁共和国国旗', CT, 'The symbols of 1825 restored with the republic (enwiki "Flag of Peru")',
         '随共和国恢复之1825年国家象征（英文维基“Flag of Peru”）'),
        (PER, 1884, 1950, 'Flag of Peru (1884–1950).svg', 'Flag of Peru', '秘鲁国旗', PB, 'The flag with the arms used as both civil and state flag before 1950 (enwiki)', '1950年前兼作民用与国家旗之饰国徽旗（英文维基）'),
        (PER, 1950, '', 'Flag of Peru.svg', 'Flag of Peru', '秘鲁国旗', CT, 'Red, white and red; the plain flag made the national flag by Odría in 1950 (enwiki "Flag of Peru")',
         '红白红三色；1950年奥德里亚定无徽之旗为国旗（英文维基“Flag of Peru”）'),
        (ECU, 1830, 1835, 'Flag of Ecuador (1830–1835).svg', 'Flag of the State of Ecuador', '厄瓜多尔国国旗', PB, 'The Gran Colombian tricolour as kept by the State of Ecuador (Commons)',
         '厄瓜多尔国沿用之大哥伦比亚三色旗（维基共享资源）'),
        (ECU, 1835, 1845, 'Flag of Ecuador (1835–1845).svg', 'Flag of Ecuador', '厄瓜多尔国旗', PB, 'Yellow, blue and red, first adopted by law in 1835 (enwiki "Flag of Ecuador")',
         '黄蓝红三色，1835年首次依法采用（英文维基“Flag of Ecuador”）'),
        (ECU, 1845, 1860, 'Flag of Ecuador (1845–1860).svg', 'Flag of Ecuador', '厄瓜多尔国旗', CT, 'The white and blue flag of the March Revolution (Commons)', '三月革命之白蓝旗（维基共享资源）'),
        (ECU, 1860, '', 'Flag of Ecuador.svg', 'Flag of Ecuador', '厄瓜多尔国旗', CT, 'Yellow (double width), blue and red, restored by García Moreno on 26 September 1860; the arms added '
         'for official use in 1900', '黄（双倍宽）蓝红三色，加西亚·莫雷诺于1860年9月26日恢复；1900年起官方用旗加饰国徽'),
        (GYQ, 1820, 1822, 'Flag of Guayaquil.svg', 'Flag of the Free Province of Guayaquil', '瓜亚基尔自由省旗', CT, 'Blue and white stripes with three white stars, raised on 9 October '
         '1820 (enwiki "Flag of Ecuador"); Bolívar replaced it with the Colombian flag (1822)', '蓝白条纹饰三颗白星，1820年10月9日升起（英文维基“Flag of Ecuador”）；玻利瓦尔以哥伦比亚旗取代之（1822年）')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
WAR = g('D', 'Mines and trade ruined by war.', '矿业与贸易毁于战争。')
CASTE = g('C', 'Caste society; slavery kept.', '种姓社会；保留奴隶制。')
FACT = g('D', 'Coups and civil wars.', '政变与内战。')
CIV = g('C', 'Caudillo civil wars.', '考迪罗内战。')
GUANO = g('B', 'Guano boom funds the state.', '鸟粪繁荣支撑国家。')
EXPORT = g('C', 'Export economy, slow growth.', '出口经济，增长缓慢。')
INEQ = g('C', 'Deep inequality, rural poverty.', '深度不平等，农村贫困。')
SMALL = g('C', 'Small army.', '小规模军队。')
ARMY = g('C', 'Army in power.', '军队掌权。')
ELECT = g('B', 'Elected governments.', '民选政府。')
CACAO = g('C', 'Cacao exports and slow growth.', '可可出口，增长缓慢。')
RT = {
  PE1: [CC(WAR, g('C', 'Liberating army, royalists unbeaten.', '解放军，保王派未败。'), OR, OR, g('C', 'Provisional Protectorate.', '临时护国政府。'), g('C', 'Mita and tribute abolished.', '废除米塔与贡赋。')),
        CC(WAR, g('D', 'Lost the Intermedios campaign.', '中部港口战役失利。'), OR, OR, g('D', 'Mutinies; two rival presidents.', '兵变；两总统对立。'), CASTE),
        CC(WAR, g('A', 'Junín and Ayacucho ended Spanish rule.', '胡宁与阿亚库乔之战终结西班牙统治。'), OR, OR, g('C', 'Foreign dictator; Lifetime Constitution.', '外来独裁者；终身宪法。'), CASTE),
        CC(g('D', 'Debt default, mining slump.', '债务违约，矿业萧条。'), g('C', 'Lost to Gran Colombia.', '败于大哥伦比亚。'), OR, OR, FACT, CASTE)],
  PBC: [CC(g('C', 'Tariff reform, free ports.', '关税改革，自由港。'), g('C', 'Won early, lost at Yungay.', '先胜，败于永盖。'), OR, OR, g('C', 'Personal protectorate, unratified.', '个人护国，未经批准。'), CASTE)],
  GYQ: [CC(g('C', 'Cacao port, open trade.', '可可港口，自由贸易。'), g('C', 'Raised an army; shared Pichincha.', '组建军队；参与皮钦查之战。'), OR, OR, g('C', 'Elected junta, provisional rules.', '民选委员会，临时条例。'), g('C', 'Slaves\' children freed.', '奴隶子女获自由。'))],
  PER: [CC(g('D', 'Post-war ruin.', '战后凋敝。'), g('C', 'Won Yungay; killed at Ingavi.', '赢得永盖之战；阵亡于因加维。'), OR, OR, g('C', 'Provisional, then constitutional.', '先临时后立宪。'), CASTE),
        CC(g('D', 'Anarchy before guano.', '鸟粪以前之无政府。'), CIV, OR, OR, FACT, CASTE),
        CC(GUANO, g('C', 'Navy rebuilt; civil wars.', '重建海军；内战。'), OR, g('C', 'First railway (1851).', '首条铁路（1851年）。'), g('C', 'Castilla\'s stable rule.', '卡斯蒂利亚之稳定统治。'),
           g('B', 'Slavery and tribute abolished.', '废除奴隶制与贡赋。')),
        CC(GUANO, g('B', 'Repelled Spain at Callao.', '于卡亚俄击退西班牙。'), OR, OR, g('D', 'Dictatorship and revolt.', '独裁与叛乱。'), OR),
        CC(g('C', 'Railways, then debt crisis.', '铁路，继而债务危机。'), g('C', 'Ironclad navy.', '铁甲海军。'), OR, g('B', 'Andean railways.', '安第斯铁路。'), g('B', 'First civilian president.', '首位文人总统。'), INEQ),
        CC(g('D', 'Occupied, ruined, bankrupt.', '被占领，残破，破产。'), g('D', 'Defeated; lost Tarapacá.', '战败；失去塔拉帕卡。'), OR, OR, g('D', 'Rival governments.', '对立政府。'),
           g('D', 'War and Chinese labourers\' killings.', '战争与杀害华工。')),
        CC(g('C', 'Grace Contract; slow recovery.', '格雷斯合同；缓慢恢复。'), g('C', 'Breña veterans in power.', '布雷尼亚老兵掌权。'), OR, OR, g('C', 'Military presidents.', '军人总统。'), INEQ),
        CC(g('B', 'Sugar, cotton, rubber, copper.', '蔗糖、棉花、橡胶、铜。'), SMALL, g('B', 'Modernist letters; universities.', '现代派文学；大学。'), OR, g('C', 'Oligarchic elections.', '寡头选举。'),
           g('D', 'Putumayo atrocities; peonage.', '普图马约暴行；债役。')),
        CC(g('B', 'Foreign loans and public works.', '外债与公共工程。'), SMALL, g('B', 'Indigenismo; Mariátegui, Vallejo.', '原住民主义；马里亚特吉、巴列霍。'), g('C', 'Roads and Lima\'s growth.', '公路与利马发展。'),
           g('C', 'Personal rule by re-election.', '以连任行个人统治。'), INEQ),
        CC(g('C', 'Depression, slow recovery.', '大萧条，缓慢恢复。'), g('C', 'Leticia war with Colombia.', '与哥伦比亚之莱蒂西亚战争。'), OR, OR, g('D', 'APRA banned; rule by decree.', '取缔阿普拉党；以法令统治。'),
           g('D', 'Trujillo massacre.', '特鲁希略屠杀。')),
        CC(g('C', 'Wartime exports.', '战时出口。'), g('B', 'Won the 1941 war.', '赢得1941年战争。'), OR, OR, ELECT, INEQ),
        CC(g('B', 'Korean War export boom.', '朝鲜战争出口繁荣。'), ARMY, OR, OR, g('D', 'Military rule, APRA banned.', '军人统治，取缔阿普拉党。'), INEQ),
        CC(g('B', 'Fishmeal and mining boom.', '鱼粉与矿业繁荣。'), SMALL, g('B', 'Arguedas, Vargas Llosa.', '阿格达斯、巴尔加斯·略萨。'), OR, ELECT, g('C', 'Land invasions.', '占地运动。')),
        CC(g('B', 'Fishmeal boom.', '鱼粉繁荣。'), ARMY, OR, OR, g('C', 'Caretaker junta.', '看守军政府。'), INEQ),
        CC(g('B', 'Growth, then devaluation.', '增长，继而贬值。'), g('C', 'Crushed the 1965 guerrillas.', '镇压1965年游击队。'), g('B', 'Literary boom.', '文学爆炸。'), OR, ELECT, g('C', 'Land reform blocked.', '土地改革受阻。')),
        CC(g('C', 'Nationalisations, then debt.', '国有化，继而债务。'), g('C', 'Large Soviet-armed forces.', '苏制装备之庞大军队。'), OR, OR, g('D', 'Military dictatorship.', '军事独裁。'),
           g('B', 'Land reform; Quechua official.', '土地改革；克丘亚语为官方语言。')),
        CC(g('D', 'Debt crisis, hyperinflation.', '债务危机，恶性通胀。'), g('C', 'Losing to the Shining Path.', '对光辉道路节节失利。'), OR, OR, g('C', 'Elected but besieged.', '民选而受困。'),
           g('D', 'Insurgency and massacres.', '叛乱与屠杀。')),
        CC(g('B', 'Stabilisation and privatisation.', '稳定化与私有化。'), g('B', 'Defeated the Shining Path.', '击败光辉道路。'), OR, OR, g('D', 'Self-coup, rigged re-election.', '自我政变，操纵连任。'),
           g('D', 'Forced sterilisations; abuses.', '强制绝育；侵权。')),
        CC(g('B', 'Mining boom, fast growth.', '矿业繁荣，快速增长。'), g('C', 'Modest forces.', '中等军力。'), g('B', 'Nobel Prize 2010; cuisine.', '2010年诺贝尔奖；美食。'), g('C', 'Growing digital base.', '数字基础渐增。'),
           g('C', 'Elected, chronically unstable.', '民选而长期不稳。'), INEQ)],
  ECU: [CC(CACAO, CIV, OR, OR, g('C', 'Caudillo constitutional rule.', '考迪罗立宪统治。'), CASTE),
        CC(CACAO, CIV, OR, OR, g('C', 'Unstable elected governments.', '不稳定之民选政府。'), g('B', 'Slavery and tribute abolished.', '废除奴隶制与贡赋。')),
        CC(g('D', 'Blockade and civil war.', '封锁与内战。'), g('D', 'Peruvian blockade, divided armies.', '秘鲁封锁，军队分裂。'), OR, OR, g('D', 'Four rival governments.', '四个对立政府。'), OR),
        CC(CACAO, g('C', 'Lost to Colombia twice.', '两败于哥伦比亚。'), g('B', 'Polytechnic and Catholic schools.', '理工学院与天主教学校。'), g('C', 'Roads from Quito.', '自基多修路。'),
           g('C', 'Catholic autocracy.', '天主教专制。'), g('D', 'Non-Catholics excluded.', '排斥非天主教徒。')),
        CC(CACAO, CIV, OR, OR, g('D', 'Dictatorship and revolt.', '独裁与叛乱。'), OR),
        CC(g('C', 'Cacao boom begins.', '可可繁荣开始。'), SMALL, OR, OR, g('C', 'Elected oligarchic governments.', '民选寡头政府。'), INEQ),
        CC(g('B', 'Cacao boom, railway.', '可可繁荣，铁路。'), CIV, g('B', 'Secular schools, civil marriage.', '世俗学校，民事婚姻。'), g('B', 'Guayaquil–Quito railway.', '瓜亚基尔—基多铁路。'),
           g('C', 'Liberal oligarchy, banks rule.', '自由派寡头，银行当道。'), g('D', 'Massacre of 1922.', '1922年屠杀。')),
        CC(g('C', 'Cacao collapse; Central Bank.', '可可崩溃；中央银行。'), ARMY, OR, OR, g('C', 'Reforming juntas.', '改革派委员会。'), g('C', 'Social laws begin.', '社会立法开始。')),
        CC(g('D', 'Depression.', '大萧条。'), CIV, OR, OR, g('D', 'Four presidents in four years.', '四年四位总统。'), INEQ),
        CC(g('D', 'Depression.', '大萧条。'), ARMY, OR, OR, g('D', 'Army-made Supreme Chiefs.', '军队拥立之最高首领。'), g('C', 'Labour Code (1938).', '劳动法典（1938年）。')),
        CC(g('C', 'Slow recovery.', '缓慢恢复。'), g('D', 'Defeated by Peru in 1941.', '1941年败于秘鲁。'), OR, OR, g('C', 'Unstable, coups.', '不稳定，政变。'), INEQ),
        CC(g('B', 'Banana boom.', '香蕉繁荣。'), SMALL, OR, OR, ELECT, INEQ),
        CC(g('C', 'Banana slump.', '香蕉衰退。'), ARMY, OR, OR, g('D', 'Military junta.', '军政府。'), g('C', 'Agrarian reform begun.', '土地改革开始。')),
        CC(g('C', 'Slow growth.', '增长缓慢。'), SMALL, OR, OR, g('C', 'Elected, then rule by decree.', '民选，继而以法令统治。'), INEQ),
        CC(g('B', 'Oil boom, OPEC.', '石油繁荣，加入欧佩克。'), ARMY, OR, OR, g('D', 'Military governments.', '军政府。'), INEQ),
        CC(g('C', 'Debt crisis; dollarisation.', '债务危机；美元化。'), g('C', 'Held the Cenepa.', '守住塞内帕。'), OR, OR, g('C', 'Presidents ousted.', '总统屡遭推翻。'), g('C', 'Indigenous movement rises.', '原住民运动兴起。')),
        CC(g('B', 'Oil-funded growth.', '石油支撑之增长。'), g('C', 'Modest forces.', '中等军力。'), OR, g('C', 'Roads and hydro dams.', '公路与水电站。'), g('C', 'Elected, power concentrated.', '民选而集权。'),
           g('B', 'Poverty fell sharply.', '贫困大幅下降。')),
        CC(g('C', 'Austerity and slow growth.', '紧缩与增长缓慢。'), g('C', 'War on the gangs.', '对帮派之战。'), OR, OR, g('C', 'Elected, under strain.', '民选而受压。'), g('D', 'Gang violence, high murder rate.', '帮派暴力，高凶杀率。'))]}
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
d.delete_rating(GYQ, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=GYSRC)

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
assert GYQ == 'P02420', GYQ
assert XS == ['X1541', 'X1542', 'X1543'], XS
assert AD == ['A0827', 'A0828'], AD

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: (int(q['start']), int(q['end'] or 2026)))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
