"""S350 — S3-G17-B5: Bolivia, Paraguay and Uruguay. The Plurinational State of Bolivia (P00989), the Republic of Paraguay (P00940) and the
Oriental Republic of Uruguay (P00971) re-phased by government type and their ruler lists checked; the Chiriguano and the peoples of the Gran
Chaco recorded (S345 C016, R2 a); the Real Audiencia of Charcas, the Governorate and Intendancy of Paraguay, the Spanish Banda Oriental and
Cisplatina as administrations (W10; S345 C013).
Standards v1.64 (S51: the declaration of independence starts a polity; S322 R5 a and S345 C024: a government that rules in the king's name is a
nominal start; R2 a: frontier peoples need a common ruler or standing government; S309 D1; the S328 labels: every span note states its start
and end status in both languages).
Every ruler row checked against the English Wikipedia ("List of presidents of Bolivia", "List of presidents of Paraguay", "List of presidents of
Uruguay" and the articles named in the sources below) and an independent list: WorldStatesmen "Bolivia", "Paraguay" and "Uruguay", read
2026-12-01; office changes after June 2026 checked by web search (Paraguay: Peña removed and Pedro Alliana sworn in on 6 November 2026;
Bolivia: Rodrigo Paz in office; Uruguay: Yamandú Orsi in office).
PROPOSED 2026-12-01 (S350). Report notes/sessions/2026-12-01-S350-G17-B5.md. Templates: changes/S349_G17_B4.py, changes/S348_G17_B3.py.
Batch size: 52 phases and 217 ruler rows, over the W1 figures; Xuhui chose to keep B5 whole (2026-12-01, before the research).

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Santa Cruz's Bolivia (1828–1836): 'a' gov.rep.presidential (provisional to 1831, then elected under the constitution of 1831; the acting
     heads of 1828–1829 in the same phase) | 'b' gov.personalist.
  D2 Belzu and Córdova (1848–1857): 'a' one gov.personalist phase (Córdova, Belzu's son-in-law, elected in 1855 under his patronage) | 'b'
     Córdova a gov.rep.presidential phase of his own (+1).
  D3 The National Revolution (1952–1964): 'a' gov.auth (the MNR's hegemony: militias, the opposition repressed, elections without alternation)
     | 'b' gov.rep.presidential.
  D4 Bolivia 1964–1971: 'a' one gov.military phase (Barrientos's election of 1966 and Siles Salinas's five months noted) | 'b' three phases
     (military 1964–1966, presidential 1966–1969, military 1969–1971; +2).
  D5 Bolivia 1978–1982: 'a' one gov.military phase (the civilian interims of Guevara and Gueiler noted) | 'b' split at 1979 and 1980 (+2).
  D6 Bolivia since 2019: 'a' one gov.rep.presidential phase (Áñez a constitutional successor, as Mesa and Rodríguez Veltzé) | 'b' Áñez a
     gov.provisional phase (+1).
  D7 Daza's absences at the front (1879): 'a' the acting presidents of the cabinet Guerra and Reyes Ortiz entered as acting rows (+2) |
     'b' not entered.
  D8 The Federal Government Junta (1899): 'a' entered through Pando's row (its military leader, from 12 April 1899; members Reyes Ortiz and
     Pinilla noted) | 'b' its three members (+2).
  D9 Paraguay's start: 'a' stored start 1813 (S51) with "Nominal start: 1811" (the juntas of 1811–1813 ruled in Ferdinand VII's name, as the
     Venezuelan junta of 1810, S348) | 'b' no nominal start.
  D10 Paraguay 1936–1940: 'a' one gov.provisional phase (Franco's revolutionary government, Paiva's provisional presidency, Estigarribia's year
      and his dictatorship of 1940) | 'b' three phases (+2).
  D11 Morínigo (1940–1948): 'a' gov.military | 'b' gov.personalist.
  D12 Paraguay 1948–1954: 'a' gov.party (the Colorado Party the only legal party from 1947) | 'b' gov.rep.presidential.
  D13 The occupation government of 1869–1870: 'a' Rivarola's row from 15 August 1869 (the Provisional Government's triumvirate, disputed while
      López held the interior) | 'b' the triumvirate not entered (Rivarola from 31 August 1870).
  D14 The Guerra Grande (1843–1852): 'a' one gov.provisional phase, Suárez's Government of the Defence and Oribe's Government of the Cerrito
      as rival rows (Oribe disputed) | 'b' gov.rep.presidential, Oribe not entered.
  D15 Uruguay's militarism (1876–1886): 'a' gov.military | 'b' gov.personalist.
  D16 Uruguay's colegiado of 1919–1933: 'a' gov.rep.presidential, presidents only (the presidents of the National Council of Administration
      noted) | 'b' gov.rep.directorial.
  D17 Terra and Baldomir (1933–1943): 'a' one gov.auth phase | 'b' gov.auth 1933–1938, gov.rep.presidential 1938–1943 (+1; Baldomir's coup
      of 1942 then inside a presidential phase).
  D18 The civic-military regime (1973–1985): 'a' gov.military, the civilian presidents it named entered (the Junta of Commanders and the
      Council of National Security noted) | 'b' the military commanders as effective rulers (+ rows).
  D19 The Chiriguano and the peoples of the Gran Chaco (C016): 'a' recorded non_polity (R2 a) | 'b' deferred to the Stage 3 close.
  D20 Administrations (W10): 'a' the Real Audiencia of Charcas, the Governorate and Intendancy of Paraguay, the Spanish Banda Oriental and
      Cisplatina | 'b' Cisplatina not entered (−1).
Run from the repo root:  python changes/S350_G17_B5.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S350')
DATE = '2026-12-01'
W = 'enwiki'
BOL, PRY, URY = 'P00989', 'P00940', 'P00971'
ALL = (BOL, PRY, URY)
CAS, POR, BRE, BRR, UPR, ACF, ARG, CHL, PE1, PBC, PER = ('P00579', 'P00528', 'P00964', 'P01046', 'P00955', 'P00977', 'P01022', 'P00959',
                                                       'P00962', 'P00981', 'P00992')
TAG = ('S3-G17-B5 (S350): ', 'S3-G17-B5（S350）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.south_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    BOW=('enwiki_bolivia_g17b5', 'English Wikipedia, "List of presidents of Bolivia", "Bolivia", "Demographics of Bolivia", "Religion in Bolivia", '
         '"Peruvian–Bolivian War of 1828", "Bolivian Civil War", "Government Junta of Bolivia (1899)", "Government Junta of Bolivia (1943–1944)", '
         '"1936 Bolivian coup d\'état", "Bolivian National Revolution", "Flag of Bolivia" (built-in browser, through the API, S350)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_Bolivia',
         'Heads of state of the Republic of Bolívar (Bolívar 12 August – 29 December 1825; Sucre 29 December 1825 – 25 May 1826), the Bolivian Republic '
         '1826–1868 (Sucre to 18 April 1828; Urdininea acting 18 April – 2 August 1828; Velasco 2 August – 18 December 1828 and 1 January – 24 May 1829; '
         'Santa Cruz 24 May 1829 – 17 February 1839; Calvo acting 18 July 1838 – 17 February 1839; Velasco 22 February 1839 – 10 June 1841; Ágreda 10 June – '
         '9 July 1841; Calvo 9 July – 22 September 1841; Ballivián 27 September 1841 – 23 December 1847; Velasco 18 January – 6 December 1848; Linares '
         'acting 12 October – 6 December 1848; Belzu 6 December 1848 – 15 August 1855; the Government Junta 14 January – 4 May 1861 ...), the Republic '
         '1868–2009 (Guerra and Reyes Ortiz acting presidents of the cabinet April–December 1879; the Government Junta 12 April – 25 October 1899; the '
         'Government Junta 13 July 1920 – 28 January 1921; the Council of Ministers 28 May – 28 June 1930; Barrientos and Ovando co-presidents of the junta '
         '26 May 1965 – 2 January 1966 ...) and the Plurinational State (Morales to 10 November 2019; Áñez 12 November 2019 – 8 November 2020; Arce to 8 '
         'November 2025; "Rodrigo Paz ... 8 November 2025 – Incumbent"); area 1,098,581 km²; the first estimate of 1826 (997,427); "A 2009 estimate of '
         'racial classification put mestizo ... at 68%, indigenous at 20%"; the 2001 census: 78% Catholic, 19% Protestant; Spanish, Quechua and Aymara '
         'official before the constitution of 2009; UN estimates 1950–2015 and INE estimates 2010–2026.'),
    PYW=('enwiki_paraguay_g17b5', 'English Wikipedia, "List of presidents of Paraguay", "Paraguay", "Demographics of Paraguay", "Paraguayan War '
         'casualties", "Independence of Paraguay", "Flag of Paraguay", "February Revolution (Paraguay)", "2026 Paraguayan banking crisis", "Pedro Alliana" '
         '(built-in browser, through the API, S350)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Paraguay',
         'The juntas of 1811 (Velasco, Francia and Zevallos 16 May – 17 June 1811; Yegros president of the Superior Governing Junta 17 June 1811 – 12 '
         'October 1813), the consuls (Francia 12 October 1813 – 12 February 1814 and from 12 June 1814; Yegros 12 February – 12 June 1814), Francia Supreme '
         'Dictator from 3 October 1814 and Perpetual Dictator 30 May 1816 – 20 September 1840, Ortiz, the triumvirate of January 1841, Roque Alonso, the '
         'consuls López and Roque Alonso 12 March 1841 – 13 March 1844, C. A. López to 10 September 1862, F. S. López to 1 March 1870, the triumvirate '
         '"proclaimed by the occupying forces of the Triple Alliance" 15 August 1869 – 31 August 1870, and every president to "Santiago Peña ... 15 August '
         '2023"; "the Triple Alliance War (1864–1870), during which the country lost half its prewar population"; Williams on the census of 1846 ("of the '
         'order of 240,000"); the 2002 census 89.9% Catholic; the 2022 census 6,109,944; Guaraní and Spanish official; Alliana "serving as the president of '
         'Paraguay since 6 November 2026", succeeding Peña, "removed from office".'),
    UYW=('enwiki_uruguay_g17b5', 'English Wikipedia, "List of presidents of Uruguay", "Uruguay", "Demographics of Uruguay", "Religion in Uruguay", '
         '"Banda Oriental", "Cisplatina", "Revolution of Quebracho", "Naval Club Pact", "Flag of Uruguay" (built-in browser, through the API, S350)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_Uruguay',
         'The governors and provisional captains general (Pérez 27 August – 1 December 1828; Suárez 2–22 December 1828; Rondeau 22 December 1828 – 17 '
         'April 1830; Lavalleja 17 April – 24 October 1830), the presidents of the Senate "exercising the Executive Power", Oribe "Self-proclaimed '
         'president of the Gobierno del Cerrito" 16 February 1843 – 8 October 1851 and Suárez "President of the Gobierno de la Defensa", the triumvirate '
         'of 1853–1854, Flores "De facto president ... as Provisional Governor" 1865–1868, Latorre 1876–1880, the 1918 constitution with the National '
         'Council of Administration, the Terrist regime 1933–1942, the National Council of Government 1952–1967 with its rotating presidents, the '
         'civic-military dictatorship 1973–1985, and "Yamandú Orsi ... 1 March 2025 – Incumbent"; the censuses of 1852 (131,969), 1860 (223,238), 1908 '
         '(1,042,686), 1963, 1975 and 2023 (3,444,263) and annual estimates 1881–1950; area 176,215 km²; Catholics 45.7% (2008), "separation of church and '
         'state under the 1918 Constitution"; the 1828–1830 flag of nineteen stripes.'),
    TSW=('enwiki_chaco_peoples_g17b5', 'English Wikipedia, "Ava Guarani people", "Battle of Kuruyuki", "Chiriguano War", "Mbayá", "Abipón people", '
         '"Mocoví", "Qom people", "Real Audiencia of Charcas", "Governorate of Paraguay", "Intendancy of Paraguay" (built-in browser, through the API, S350)',
         'https://en.wikipedia.org/wiki/Ava_Guarani_people',
         'The Chiriguanos "retained their lands in the Andes foothills of southeastern Bolivia from the 16th to the 19th centuries" and "were finally '
         'subjugated in 1892" (Kuruyuki, 28 January 1892, Apiaguaiki Tumpa executed); the Mbayá "kept the Europeans ... at bay" for more than 300 years; the '
         'Abipón, Mocoví and Qom of the Gran Chaco as mobile bands; the Audiencia of Charcas established 4 September 1559 at La Plata; the Governorate of '
         'Paraguay created 16 December 1617; the Intendancy of Paraguay 28 January 1782 to the May Revolution of 1811.'),
    WSB=('worldstatesmen_bolivia_g17b5', 'WorldStatesmen, "Bolivia" (Bolivia.html: Charcas, the presidents of the Audiencia, the presidents), read '
         '2026-12-01 (S350)', 'https://www.worldstatesmen.org/Bolivia.html',
         '"18 Sep 1559 Real Audiencia of Charcas ... created"; "6 Aug 1825 Act of independence of the provinces of Alto Perú"; "11 Aug 1825 Bolivar Republic"; '
         '"28 Oct 1836 - 20 Feb 1839 Component of Peru-Bolivian Confederation"; "1 Oct 1868 Republic of Bolivia (República de Bolivia)(the old style lingers '
         'until 1908)"; "7 Feb 2009 Plurinational State of Bolivia"; capital Sucre, La Paz "de facto since 1898"; every head with the provisional, acting '
         'and dissident governments, from Sucre as military governor (16 May 1825) to "8 Nov 2025 - Rodrigo Paz Pereira"; flags of 1825–1826, 1826–1851 '
         'and from 5 November 1851.'),
    WSY=('worldstatesmen_paraguay_g17b5', 'WorldStatesmen, "Paraguay" (Paraguay.html: the governors, the juntas, the consuls, the dictators, the '
         'presidents, the Allied commanders), read 2026-12-01 (S350)', 'https://www.worldstatesmen.org/Paraguay.html',
         '"14/15 May 1811 Insurrection against royal governor (de facto independence)"; "12 Oct 1813 Republic of Paraguay"; "25 Nov 1842 Paraguayan Congress '
         'formally declared an Act of Independence"; "1 Jan 1869 - 22 Jun 1876 Occupied by Brazil and Argentina"; "21 Jul 1938 Paraguay awarded '
         'three-quarters of the Chaco Boreal"; every head from the government of 16 May 1811 to "15 Aug 2023 - 6 Nov 2026 Santiago Peña Palacios" and "6 Nov '
         '2026 - Hércules Pedro Lorenzo Alliana Rodríguez"; ANR-PC "1947-1962 only legal party"; the Brazilian commanders in Asunción 1869–1876.'),
    WSU=('worldstatesmen_uruguay_g17b5', 'WorldStatesmen, "Uruguay" (Uruguay.html: Montevideo, the Provincia Oriental, Cisplatina, the presidents), '
         'read 2026-12-01 (S350)', 'https://www.worldstatesmen.org/Uruguay.html',
         '"24 Dec 1726 Spanish found San Felipe y Santiago de Montevideo (from 1751, Gobierno Político y Militar de Montevideo ...)"; "20 Jan 1817 - 31 Jul '
         '1821 Portuguese/Brazilian occupation"; "31 Jul 1821 - 25 Aug 1825 Incorporated into Brazil; named Estado Cisplatino"; "27 Aug 1828 Treaty of '
         'Montevideo"; "7 May 1829 Estado Oriental del Uruguay (República Oriental del Uruguay in official use confirmed 18 Jul 1830)"; "1 Mar 1919 '
         'República Oriental del Uruguay"; every head from the governors of Montevideo to "1 Mar 2025 - Yamandú Ramón Antonio Orsi", with Oribe "in '
         'dissidence" 16 Feb 1843 – 8 Oct 1851, Lavalleja governor and captain general 19 Sep 1825 – 2 Dec 1828, Pereira acting 24 Oct – 11 Nov 1838 and '
         '1–25 Mar 1839, Rivera "General in Chief of the Constitutional Army" 11 Nov 1838 – 1 Mar 1839.'),
    XIN=('bol_pry_ury_independent_g17b5', 'Bolivia, Paraguay and Uruguay independent sources: INE Bolivia, "Hitos de la estadística" (anuario 2019 '
         'and 2021); Jiménez, "Bolivia: reflexiones sobre temas de población" (redalyc); Telesca, "Población en Paraguay previa a la guerra" '
         '(corredordelasideas.org) and Última Hora (2015/2026) on the censuses of 1870–1886; Whigham and Potthast (LARR, via ProQuest abstract); the EIAL '
         'article on Uruguay\'s population (74,000 in 1829); The Statesman\'s Year-Book 1921 (Uruguay, the census of 1908); news of November 2026 (Al '
         'Jazeera, Euronews, EFE, Emol, CIDOB) on Peña\'s removal; Diálogo Político, Correo del Sur and The Rio Times on Paz\'s first year (8 November '
         '2026); Presidencia de Uruguay (gub.uy) (search extracts, 2026-12-01)', 'https://anuario.ine.gob.bo/2019/documentos/hitos.pdf',
         'Bolivia: "1831 Recuento poblacional I Censo de Población (1.088.768 habitantes)", 1835 (1.060.777), 1845 (1.378.896), 1854 (2.326.126 with the '
         'estimated "población salvaje"; 1.666.126 in Jiménez), 1882 (1.097.616), 1900 (1.555.818), 1950 (2.704.165); Paraguay: 1846 "between 284,302 and '
         '292,999" (Whigham and Potthast) or about 240,000 (Williams), before the war "no superaba los 450.000 habitantes", the census of 1870 116,351, '
         'the census of 1886 239,774; Uruguay: "74.000 habitantes pueblan 190.000 Km2 en 1829", the census of 1908 1,042,686; Paraguay: "Pedro Alliana '
         'asumió este viernes 6 de noviembre de 2026", Peña "presentó la dimisión el 5 de noviembre y al día siguiente fue destituido por el Senado"; '
         'Bolivia: "Rodrigo Paz cumple este 8 de noviembre su primer año de gobierno"; Uruguay: Orsi president in November 2026.'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {BOL: X2(W, BOW, WSB, XIN), PRY: X2(W, PYW, WSY, XIN), URY: X2(W, UYW, WSU, XIN)}

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('languages', source=BOW, id='lang.aymara', en='Aymara', zh='艾马拉语', parent='', note_en='Aymaran language of the Altiplano; official in '
           'Bolivia with Spanish and Quechua from 1977 and under the constitution of 2009', note_zh='高原之艾马拉语系语言；1977年起与西班牙语、克丘亚语同为玻利维亚官方语言，'
           '2009年宪法亦然', level='language', iso639_3='aym')
d.request_wikidata('languages', 'lang.aymara', 'Aymara language')
d.add_term('places', source=BOW, id='place.la_paz', en='La Paz', zh='拉巴斯', note_en='Seat of the Bolivian government from the Federal War (1898–1899), '
           'while Sucre stayed the constitutional capital', note_zh='联邦战争（1898—1899年）起为玻利维亚政府驻地，苏克雷仍为宪法首都', modern_en='La Paz',
           modern_zh='拉巴斯', country='BOL')
d.request_wikidata('places', 'place.la_paz', 'La Paz')
d.add_term('titles', source=UYW, id='title.governor_and_captain_general', en='Governor and Captain General', zh='总督兼都督', gender='n',
           note_en='Gobernador y Capitán General provisorio: head of the Provincia Oriental (Uruguay) 1825–1830, named by Lavalleja or by the General '
                   'Constituent Assembly', note_zh='临时总督兼都督：1825—1830年东岸省（乌拉圭）首脑，由拉瓦列哈或制宪大会任命')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    if nen.startswith('After a'):     # V6: a span after a gap opens with the gap; the batch tag goes to the end
        nen, nzh = nen + ' ' + TAG[0].rstrip(': ') + '.', nzh + TAG[1].rstrip('：') + '。'
    else:
        nen, nzh = TAG[0] + nen, TAG[1] + nzh
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=nen, note_zh=nzh, drop_phases=True)

d.set_polity(BOL, source=SRC[BOL], enwiki='Bolivia', wikidata='Q750')
SP(BOL, 1, 1825, 1836, XA, XA, CT,
   'Independence declared by the assembly of the provinces of Upper Peru at Chuquisaca (6 August 1825) as the Republic of Bolívar, renamed Bolivia '
   '(October 1825); Bolívar invested with the supreme power (12/18 August – 29 December 1825), Sucre elected under the constitution of 1826 and the '
   'executive transferred from the army to the congress (25 May 1826; WorldStatesmen). The stored start is the declaration (no earlier start is '
   'claimed: the juntas of 1809 ruled in Ferdinand VII\'s name and were crushed, and the provinces of Upper Peru were under the royalists or the army '
   'of liberation until 1825). Phases follow the government type (A.3): Bolívar and Sucre; the crisis of 1828 and Santa Cruz\'s republic (D1 a). '
   'Ends when Santa Cruz made Bolivia a member state of the Peru–Bolivian Confederation (28 October 1836): its foreign relations and war passed '
   'to the Supreme Protector while it kept its own president, congress and administration (dependency gap, §3.3a; S58 D10). Bolivia lived on as a '
   'member and resumed in 1839 (span 2), so no later end is recorded.',
   '上秘鲁诸省议会于丘基萨卡宣布独立（1825年8月6日），称玻利瓦尔共和国，同年10月改称玻利维亚；玻利瓦尔受最高权力（1825年8月12/18日—12月29日），苏克雷依1826年宪法当选，'
   '行政权由军队移交国会（1826年5月25日；WorldStatesmen）。所存起始即独立宣言（未有更早之起始：1809年诸洪他以斐迪南七世之名施政并遭镇压，上秘鲁诸省至1825年为保王派或解放军所据）。'
   '阶段依政体划分（A.3）：玻利瓦尔与苏克雷；1828年危机与圣克鲁斯之共和国（D1 a）。止于圣克鲁斯使玻利维亚成为秘鲁—玻利维亚邦联成员国（1836年10月28日）：其外交与战争归最高护国公，'
   '而保有本国总统、国会与行政（依附中断，§3.3a；S58 D10）。玻利维亚作为成员延续并于1839年恢复（第2段），故不另记其后之终止。')
SP(BOL, 2, 1839, '', XA, '', CT,
   'After a dependency gap (1836–1839: member state of the Peru–Bolivian Confederation, with its own president and congress but foreign relations '
   'and war under the Supreme Protector), Bolivia resumed full independence under the same title when the confederation broke up after Yungay '
   '(20 January 1839): Velasco was proclaimed Provisional Supreme Chief (22 February 1839) and the constitution of 1839 followed (§3.3a dependency '
   'gap: the Bolivian institutions never ceased; S58 D10). The stored start is the resumption (no earlier start is claimed for this span). Phases '
   'follow the government type (A.3): Velasco and Ballivián; Belzu and Córdova (D2 a); Linares; Achá; Melgarejo; Morales and Frías; Daza and the War '
   'of the Pacific; the Conservative oligarchy; the Liberal and Republican governments (D8 a); the junta of 1930–1931; Salamanca and the Chaco War; '
   'military socialism; Peñaranda; Villarroel; the Sexenio; the junta of 1951–1952; the National Revolution (D3 a); the military governments of '
   '1964–1971 (D4 a); Banzer; the coups of 1978–1982 (D5 a); the democracy of 1982–2006; Evo Morales; and the governments since 2019 (D6 a). The '
   'Plurinational State of Bolivia under the constitution of 7 February 2009. Rodrigo Paz president since 8 November 2025. The state continues, so '
   'no end is recorded.',
   '经依附中断（1836—1839年：秘鲁—玻利维亚邦联成员国，保有本国总统与国会，外交与战争归最高护国公）后，邦联于永盖之战（1839年1月20日）后瓦解，玻利维亚以同一国号恢复完全独立：'
   '贝拉斯科被拥立为临时最高首领（1839年2月22日），继以1839年宪法（§3.3a依附中断：玻利维亚机构从未中止；S58 D10）。所存起始即恢复独立（本段未有更早之起始）。阶段依政体划分（A.3）：'
   '贝拉斯科与巴利维安；贝尔苏与科尔多瓦（D2 a）；利纳雷斯；阿查；梅尔加雷霍；莫拉莱斯与弗里亚斯；达萨与太平洋战争；保守派寡头；自由派与共和派政府（D8 a）；1930—1931年军政府；'
   '萨拉曼卡与查科战争；军事社会主义；佩尼亚兰达；比利亚罗埃尔；“六年期”；1951—1952年军政府；国民革命（D3 a）；1964—1971年军政府（D4 a）；班塞尔；1978—1982年诸政变（D5 a）；'
   '1982—2006年民主时期；埃沃·莫拉莱斯；及2019年以来之政府（D6 a）。2009年2月7日宪法下称多民族玻利维亚国。2025年11月8日起总统罗德里戈·帕斯。国家延续，故未记终止。')
d.set_polity(PRY, source=SRC[PRY], enwiki='Paraguay', wikidata='Q733')
SP(PRY, 1, 1813, '', XA, '', CT,
   'Republic proclaimed by the Second National Congress on 12 October 1813, with the Reglamento de Gobierno and the consuls Francia and Yegros: the '
   'first formal act of independence (S51, S58 D6 a); formal Act of Independence 25 November 1842. Nominal start: 1811 (the revolution of 14–15 May '
   '1811 and the Superior Governing Junta under Yegros, which governed Paraguay but kept Ferdinand VII as king and made a treaty of confederation '
   'with Buenos Aires in October 1811; D9 a, as the Venezuelan junta of 1810, S348). The War of the Triple Alliance (1864–1870) and the Allied '
   'occupation of Asunción (1869–1876) did not interrupt the polity: López\'s government held territory until 1 March 1870, while the Provisional '
   'Government set up under the occupation (15 August 1869) led to the constitution of 1870 (D13 a; v1.9). Phases follow the government type (A.3): '
   'the consulate; Francia\'s dictatorship; the juntas and the consulate of 1840–1844; Carlos Antonio López; Francisco Solano López and the war; the '
   'reconstruction and the Colorado governments; the Liberal era; the revolution of 1936 and its aftermath (D10 a); Morínigo (D11 a); the Colorado '
   'one-party governments (D12 a); Stroessner; and the governments since 1989. Pedro Alliana president since 6 November 2026, after the Senate '
   'removed Santiago Peña. The state continues, so no end is recorded.',
   '1813年10月12日第二届国民大会宣布成立共和国，颁布《政府条例》，以弗朗西亚与耶格罗斯为执政：首个正式独立行动（S51，S58 D6 a）；1842年11月25日正式《独立法案》。'
   '名义起始：1811年（1811年5月14—15日革命及耶格罗斯主持之最高执政委员会，其治理巴拉圭而仍奉斐迪南七世为国王，并于1811年10月与布宜诺斯艾利斯订立邦联条约；D9 a，同1810年委内瑞拉洪他，S348）。'
   '三国同盟战争（1864—1870年）及盟军占领亚松森（1869—1876年）未中断本政体：洛佩斯政府控制领土至1870年3月1日，占领下设立之临时政府（1869年8月15日）导向1870年宪法（D13 a；v1.9）。'
   '阶段依政体划分（A.3）：执政府；弗朗西亚之独裁；1840—1844年诸委员会与执政府；卡洛斯·安东尼奥·洛佩斯；弗朗西斯科·索拉诺·洛佩斯与战争；重建与红党政府；自由党时期；'
   '1936年革命及其后（D10 a）；莫里尼戈（D11 a）；红党一党政府（D12 a）；斯特罗斯纳；及1989年以来之政府。参议院罢免圣地亚哥·培尼亚后，2026年11月6日起总统佩德罗·阿利亚纳。国家延续，故未记终止。')
d.set_polity(URY, source=SRC[URY], enwiki='Uruguay', wikidata='Q77')
SP(URY, 1, 1828, '', XA, '', CT,
   'Independent under the Preliminary Peace Convention between Brazil and the United Provinces (27 August 1828; ratified 4 October) that ended the '
   'Cisplatine War; Lavalleja\'s delegate Pérez and then the governors and provisional captains general named by the General Constituent Assembly '
   '(Rondeau from 22 December 1828), the Oriental State of Uruguay (7 May 1829) and the constitution of 18 July 1830. The stored start is the '
   'convention (no earlier start is claimed: the Provincia Oriental of 1825–1828 declared itself part of the United Provinces of the Río de la Plata, '
   'P00955, and Artigas\'s Federal League of 1815–1820 is tested in B6). Phases follow the government type (A.3): the provisional government; '
   'Rivera and Oribe; the Guerra Grande, with the Government of the Defence in Montevideo and Oribe\'s Government of the Cerrito (D14 a); the '
   'governments of 1852–1865; Flores; 1868–1876; the militarism of Latorre and Santos (D15 a); the civilian presidents of 1886–1903; Batlle and '
   'the colegiado (D16 a); Terra and Baldomir (D17 a); 1943–1952; the National Council of Government; 1967–1973; the civic-military regime (D18 a); '
   'and the democracy since 1985. Yamandú Orsi president since 1 March 2025. The state continues, so no end is recorded.',
   '依1828年8月27日巴西与拉普拉塔联合省签订之初步和约（10月4日批准）结束西斯普拉丁战争而独立；拉瓦列哈之代表佩雷斯，继以制宪大会任命之临时总督兼都督（1828年12月22日起为隆多），'
   '1829年5月7日称乌拉圭东岸国，1830年7月18日宪法。所存起始即和约（未有更早之起始：1825—1828年东岸省宣布为拉普拉塔联合省之一部，P00955；1815—1820年阿蒂加斯之联邦同盟于B6检验）。'
   '阶段依政体划分（A.3）：临时政府；里韦拉与奥里韦；大战争，蒙得维的亚之防卫政府与奥里韦之塞里托政府对立（D14 a）；1852—1865年诸政府；弗洛雷斯；1868—1876年；拉托雷与桑托斯之军人统治'
   '（D15 a）；1886—1903年文人总统；巴特列与合议制（D16 a）；特拉与巴尔多米尔（D17 a）；1943—1952年；全国政府委员会；1967—1973年；公民—军事政权（D18 a）；及1985年以来之民主。'
   '2025年3月1日起总统亚曼杜·奥尔西。国家延续，故未记终止。')

PH = {}
PH[BOL] = d.rephase(BOL, [
    P(1825, 1828, 'Bolívar and Sucre', '玻利瓦尔与苏克雷',
      'From the declaration (1825): Bolívar\'s months in Upper Peru, Sucre\'s government, the Lifetime Constitution (1826), the census of 1826 and the '
      'Colombian garrison, until the Chuquisaca mutiny, Gamarra\'s invasion and the Treaty of Piquiza made Sucre leave (April–August 1828).',
      '自独立宣言（1825年）起：玻利瓦尔在上秘鲁之数月，苏克雷之政府，《终身宪法》（1826年），1826年人口估计与哥伦比亚驻军，至丘基萨卡兵变、加马拉入侵与皮基萨条约迫使苏克雷离去（1828年4—8月）止。',
      short=('the Liberators\' founding government', '解放者之建国政府')),
    P(1828, 1836, 'Santa Cruz\'s republic', '圣克鲁斯之共和国',
      'From Sucre\'s departure (1828): the acting presidents Urdininea and Velasco, Blanco\'s killing, Santa Cruz\'s presidency (1829), the constitution '
      'and codes of 1831, the census of 1831, the La Paz–Cochabamba roads and the intervention in Peru (1835), until Bolivia joined the Confederation '
      '(28 October 1836) (D1 a).',
      '自苏克雷离去（1828年）起：代理总统乌尔迪尼内亚与贝拉斯科，布兰科遇害，圣克鲁斯之总统任期（1829年），1831年宪法与法典，1831年人口普查，拉巴斯—科恰班巴道路与干涉秘鲁（1835年），'
      '至玻利维亚加入邦联（1836年10月28日）止（D1 a）。',
      short=('the crisis of 1828 and Santa Cruz\'s presidency', '1828年危机与圣克鲁斯之总统任期')),
    P(1839, 1848, 'Velasco and Ballivián', '贝拉斯科与巴利维安',
      'From the resumption (1839): Velasco\'s restoration and the constitution of 1839, the Peruvian invasion beaten at Ingavi (18 November 1841), '
      'Ballivián\'s presidency, the constitution of 1843 and the census of 1845, until Ballivián resigned (December 1847) and Velasco returned.',
      '自恢复独立（1839年）起：贝拉斯科之复辟与1839年宪法，于因加维击退秘鲁入侵（1841年11月18日），巴利维安之总统任期，1843年宪法与1845年人口普查，至巴利维安辞职（1847年12月）、贝拉斯科复归止。',
      short=('the governments of the restoration', '复国后之政府')),
    P(1848, 1857, 'Belzu and Córdova', '贝尔苏与科尔多瓦',
      'From Belzu\'s rising (1848): his populist rule with the artisans and the "cholos", his dictatorship of 1850–1851, the constitution of 1851 and the '
      'tricolour, the census of 1854, the election of his son-in-law Córdova (1855), until Linares\'s revolt (September 1857) (D2 a).',
      '自贝尔苏起事（1848年）起：其依靠工匠与“乔洛人”之民粹统治，1850—1851年独裁，1851年宪法与三色旗，1854年人口普查，其女婿科尔多瓦当选（1855年），至利纳雷斯起事（1857年9月）止（D2 a）。',
      short=('Belzu\'s rule and its succession', '贝尔苏之统治及其继承')),
    P(1857, 1861, 'Linares\'s dictatorship', '利纳雷斯之独裁',
      'From Linares\'s revolt (1857): the first civilian president, his rule as dictator, administrative and fiscal reforms, until his ministers Achá, '
      'Fernández and Sánchez deposed him (14 January 1861).',
      '自利纳雷斯起事（1857年）起：首位文人总统，其以独裁者身份统治，行政与财政改革，至其部长阿查、费尔南德斯与桑切斯将其废黜（1861年1月14日）止。',
      short=('Linares\'s civilian dictatorship', '利纳雷斯之文人独裁')),
    P(1861, 1864, 'Achá', '阿查',
      'From the junta of January 1861: Achá elected by the assembly (May 1861) and under the constitution of 1861, the massacre of Loreto in La Paz (23 '
      'October 1861), Pérez\'s dissidence (1862), until Melgarejo\'s coup (28 December 1864).',
      '自1861年1月军政府起：阿查由议会选出（1861年5月）并依1861年宪法执政，拉巴斯洛雷托屠杀（1861年10月23日），佩雷斯之异议（1862年），至梅尔加雷霍政变（1864年12月28日）止。',
      short=('Achá\'s government', '阿查之政府')),
    P(1864, 1871, 'Melgarejo', '梅尔加雷霍',
      'From Melgarejo\'s coup (1864): the Treaty of Ayacucho with Brazil (1867) and the Chilean border treaty (1866), the sale of the communities\' '
      'lands, the constitution of 1868, the risings against him, until Morales\'s revolution drove him out (15 January 1871).',
      '自梅尔加雷霍政变（1864年）起：与巴西之阿亚库乔条约（1867年）与智利边界条约（1866年），出售印第安村社土地，1868年宪法，反对他之诸起事，至莫拉莱斯之革命将其逐出（1871年1月15日）止。',
      short=('Melgarejo\'s dictatorship', '梅尔加雷霍之独裁')),
    P(1871, 1876, 'Morales and Frías', '莫拉莱斯与弗里亚斯',
      'From Melgarejo\'s fall (1871): Morales\'s presidency and the constituent assembly, his killing (November 1872), Frías and Adolfo Ballivián under the '
      'constitution, the Chilean treaty of 1874, until Daza\'s coup (4 May 1876).',
      '自梅尔加雷霍倒台（1871年）起：莫拉莱斯之总统任期与制宪大会，其遇害（1872年11月），弗里亚斯与阿道弗·巴利维安依宪法执政，1874年与智利之条约，至达萨政变（1876年5月4日）止。',
      short=('the governments after Melgarejo', '梅尔加雷霍后之政府')),
    P(1876, 1880, 'Daza and the War of the Pacific', '达萨与太平洋战争',
      'From Daza\'s coup (1876): his provisional presidency and the constitution of 1878, the ten-centavo tax on Chilean nitrate, the Chilean seizure of '
      'Antofagasta and the war (1879), the presidents of the cabinet acting while Daza was at the front (D7 a), until his deposition (28 December 1879) '
      'and Campero\'s appointment (January 1880).',
      '自达萨政变（1876年）起：其临时总统任期与1878年宪法，对智利硝石征收十分钱税，智利夺取安托法加斯塔与战争（1879年），达萨赴前线期间内阁主席代理（D7 a），至其被废黜（1879年12月28日）与坎佩罗受任（1880年1月）止。',
      short=('Daza\'s rule and the lost war', '达萨之统治与战败')),
    P(1880, 1899, 'The Conservative oligarchy', '保守派寡头',
      'From Campero\'s presidency (1880): the constitution of 1880, the truce with Chile (1884), the silver-mining presidents Pacheco, Arce, Baptista and '
      'Fernández, the Antofagasta railway, Kuruyuki (1892), until the Federal War (1898–1899) brought down Fernández (April 1899).',
      '自坎佩罗之总统任期（1880年）起：1880年宪法，与智利之停战（1884年），银矿主总统帕切科、阿尔塞、包蒂斯塔与费尔南德斯，安托法加斯塔铁路，库鲁尤基之战（1892年），'
      '至联邦战争（1898—1899年）推翻费尔南德斯（1899年4月）止。'),
    P(1899, 1930, 'The Liberal and Republican governments', '自由派与共和派政府',
      'From the Federal Government Junta (1899; D8 a): La Paz the seat of government, Pando and Montes, the loss of Acre (1903) and the Pacific coast '
      '(1904), tin, the Republican coup and junta of 1920 and Saavedra, Siles\'s attempt to extend his term, until he handed power to the council of '
      'ministers (28 May 1930) and the army took over (June 1930).',
      '自联邦政府委员会（1899年；D8 a）起：拉巴斯为政府驻地，潘多与蒙特斯，丧失阿克里（1903年）与太平洋海岸（1904年），锡矿，1920年共和派政变与委员会及萨韦德拉，'
      '西莱斯企图延长任期，至其将权力交给部长会议（1930年5月28日）、军队接管（1930年6月）止。'),
    P(1930, 1931, 'The junta of 1930–1931', '1930—1931年军政府',
      'From the army\'s takeover (1930): Blanco Galindo\'s Military Government Junta, the referendum of 1931 on the constitution, until Salamanca\'s '
      'inauguration (5 March 1931).',
      '自军队接管（1930年）起：布兰科·加林多之军政府，1931年宪法公投，至萨拉曼卡就职（1931年3月5日）止。',
      short=('the army\'s caretaker junta', '军队之看守军政府')),
    P(1931, 1936, 'Salamanca and the Chaco War', '萨拉曼卡与查科战争',
      'From Salamanca\'s inauguration (1931): the Great Depression, the Chaco War with Paraguay (1932–1935), the army\'s removal of Salamanca at '
      'Villamontes (November 1934), Tejada Sorzano, the truce of 1935, until the coup of 17 May 1936.',
      '自萨拉曼卡就职（1931年）起：大萧条，对巴拉圭之查科战争（1932—1935年），军队于比亚蒙特斯撤换萨拉曼卡（1934年11月），特哈达·索尔萨诺，1935年停战，至1936年5月17日政变止。',
      short=('the elected governments of the Chaco War', '查科战争时期之民选政府')),
    P(1936, 1940, 'Military socialism', '军事社会主义',
      'From the coup of 1936: Toro\'s junta, the nationalisation of Standard Oil (1937), Busch\'s junta and presidency, the constitution of 1938, his '
      'dictatorship and death (1939), Quintanilla\'s provisional government, until Peñaranda took office (15 April 1940).',
      '自1936年政变起：托罗之军政府，标准石油公司国有化（1937年），布施之军政府与总统任期，1938年宪法，其独裁与死亡（1939年），金蒂利亚之临时政府，至佩尼亚兰达就职（1940年4月15日）止。',
      short=('the military governments after the Chaco War', '查科战争后之军政府')),
    P(1940, 1943, 'Peñaranda', '佩尼亚兰达',
      'From Peñaranda\'s election (1940): the Concordancia government, the tin agreements with the United States, the Catavi massacre (December 1942), '
      'until the RADEPA–MNR coup (20 December 1943).',
      '自佩尼亚兰达当选（1940年）起：“协和”政府，与美国之锡协定，卡塔维屠杀（1942年12月），至“祖国理性”—民族主义革命运动政变（1943年12月20日）止。',
      short=('Peñaranda\'s elected government', '佩尼亚兰达之民选政府')),
    P(1943, 1946, 'Villarroel', '比利亚罗埃尔',
      'From the coup of 1943: Villarroel\'s Government Junta with RADEPA and the MNR, his presidency by the convention (1944), the first Indigenous '
      'congress and the abolition of pongueaje (1945), the killings of November 1944, until he was lynched in La Paz (21 July 1946).',
      '自1943年政变起：比利亚罗埃尔与“祖国理性”及民族主义革命运动之政府委员会，其由国民大会推为总统（1944年），首届原住民大会与废除“庞格劳役”（1945年），1944年11月杀戮，至其于拉巴斯遭私刑处死（1946年7月21日）止。',
      short=('the RADEPA–MNR regime', '“祖国理性”—民族主义革命运动政权')),
    P(1946, 1951, 'The Sexenio', '“六年期”',
      'From the rising of July 1946: the provisional juntas of Guillén and Monje, Hertzog and Urriolagoitía, the Catavi massacre of 1949 and the MNR\'s '
      'civil war, the election of 1951 won by Paz Estenssoro, until Urriolagoitía handed power to the army (16 May 1951).',
      '自1946年7月起义起：吉连与蒙赫之临时委员会，赫尔佐格与乌里奥拉戈伊蒂亚，1949年卡塔维屠杀与民族主义革命运动之内战，1951年帕斯·埃斯登索罗赢得选举，至乌里奥拉戈伊蒂亚将权力交给军队（1951年5月16日）止。',
      short=('the oligarchy\'s last governments', '寡头之最后政府')),
    P(1951, 1952, 'The junta of 1951–1952', '1951—1952年军政府',
      'From the "Mamertazo" (1951): Hugo Ballivián\'s Military Junta, which annulled the election, until the National Revolution (9–11 April 1952).',
      '自“马梅尔塔索”（1951年）起：雨果·巴利维安之军政府宣布选举无效，至国民革命（1952年4月9—11日）止。',
      short=('the junta that annulled the election', '宣布选举无效之军政府')),
    P(1952, 1964, 'The National Revolution', '国民革命',
      'From the revolution of April 1952: Paz Estenssoro and Siles Zuazo, universal suffrage, the nationalisation of the tin mines (1952), the agrarian '
      'reform (1953), the workers\' and peasants\' militias, stabilisation (1956), until Barrientos\'s coup against Paz\'s third term (4 November 1964) '
      '(D3 a).',
      '自1952年4月革命起：帕斯·埃斯登索罗与西莱斯·苏亚索，普选权，锡矿国有化（1952年），土地改革（1953年），工人与农民民兵，稳定计划（1956年），至巴里恩托斯发动政变反对帕斯之第三任期（1964年11月4日）止（D3 a）。'),
    P(1964, 1971, 'Barrientos, Ovando and Torres', '巴里恩托斯、奥万多与托雷斯',
      'From the coup of 1964: the Military Junta of Barrientos and Ovando, Barrientos\'s election (1966) and the Military–Peasant Pact, Che Guevara\'s '
      'guerrilla (1966–1967), Siles Salinas after Barrientos\'s death (1969), Ovando\'s nationalisation of Gulf Oil and Torres\'s Popular Assembly, until '
      'Banzer\'s coup (21 August 1971) (D4 a).',
      '自1964年政变起：巴里恩托斯与奥万多之军政府，巴里恩托斯当选（1966年）与“军人—农民协定”，切·格瓦拉之游击队（1966—1967年），巴里恩托斯死后之西莱斯·萨利纳斯（1969年），'
      '奥万多将海湾石油公司国有化与托雷斯之人民大会，至班塞尔政变（1971年8月21日）止（D4 a）。',
      short=('the military governments of 1964–1971', '1964—1971年军政府')),
    P(1971, 1978, 'Banzer', '班塞尔',
      'From Banzer\'s coup (1971): the Popular Nationalist Front with the MNR and the Falange, rule by decree after November 1974, the Tolata massacre '
      '(1974), the oil and gas boom and debts, the Charaña talks with Chile, until the annulled election and Pereda\'s coup (21 July 1978).',
      '自班塞尔政变（1971年）起：与民族主义革命运动及长枪党之人民民族主义阵线，1974年11月后以法令统治，托拉塔屠杀（1974年），石油天然气繁荣与债务，与智利之查拉尼亚谈判，至选举作废与佩雷达政变（1978年7月21日）止。',
      short=('Banzer\'s military government', '班塞尔之军政府')),
    P(1978, 1982, 'The coups of 1978–1982', '1978—1982年诸政变',
      'From Pereda\'s coup (1978): Padilla\'s junta and the election of 1979, the civilian interims of Guevara and Gueiler, Natusch\'s coup and the All '
      'Saints massacre (November 1979), García Meza\'s "Cocaine Coup" (17 July 1980), Torrelio and Vildoso, until Congress elected in 1980 met and Siles '
      'Zuazo took office (10 October 1982) (D5 a).',
      '自佩雷达政变（1978年）起：帕迪利亚之军政府与1979年选举，格瓦拉与盖勒之文人过渡，纳图施政变与万圣节屠杀（1979年11月），加西亚·梅萨之“可卡因政变”（1980年7月17日），'
      '托雷利奥与比尔多索，至1980年选出之国会召开、西莱斯·苏亚索就职（1982年10月10日）止（D5 a）。',
      short=('the years of coups and interim governments', '政变与过渡政府之年')),
    P(1982, 2006, 'Democracy and the New Economic Policy', '民主与新经济政策',
      'From Siles Zuazo\'s inauguration (1982): hyperinflation (1984–1985), Paz Estenssoro\'s New Economic Policy (1985), the "pacted democracy" of Paz '
      'Zamora, Sánchez de Lozada (capitalisation, popular participation) and Banzer, the coca wars, the water and gas wars (2000, 2003), Mesa and '
      'Rodríguez Veltzé, until Morales took office (22 January 2006).',
      '自西莱斯·苏亚索就职（1982年）起：恶性通胀（1984—1985年），帕斯·埃斯登索罗之新经济政策（1985年），帕斯·萨莫拉、桑切斯·德洛萨达（资本化、民众参与）与班塞尔之“协商民主”，'
      '古柯战争，水战争与天然气战争（2000年、2003年），梅萨与罗德里格斯·贝尔采，至莫拉莱斯就职（2006年1月22日）止。'),
    P(2006, 2019, 'Evo Morales', '埃沃·莫拉莱斯',
      'From Morales\'s inauguration (2006): the first Indigenous president, the nationalisation of gas, the constituent assembly and the constitution '
      'of 2009 (the Plurinational State), re-elections in 2009 and 2014, the lost referendum of 2016, until the disputed election of 2019 and his '
      'resignation (10 November 2019).',
      '自莫拉莱斯就职（2006年）起：首位原住民总统，天然气国有化，制宪大会与2009年宪法（多民族国），2009年与2014年连任，2016年公投失利，至2019年有争议之选举与其辞职（2019年11月10日）止。'),
    P(2019, '', 'Áñez, Arce and Paz', '阿涅斯、阿尔塞与帕斯',
      'From the crisis of 2019: Áñez as constitutional successor and the Sacaba and Senkata killings, Arce\'s election (2020), the gas and dollar crisis, '
      'the attempted coup of June 2024, and Rodrigo Paz, elected in the run-off of October 2025 and in office since 8 November 2025; in office in '
      'November 2026 (D6 a).',
      '自2019年危机起：阿涅斯作为宪法继任者与萨卡巴、森卡塔杀戮，阿尔塞当选（2020年），天然气与美元危机，2024年6月未遂政变，以及2025年10月决选当选、2025年11月8日起在任之罗德里戈·帕斯；'
      '2026年11月仍在任（D6 a）。',
      short=('the governments since the crisis of 2019', '2019年危机以来之政府'))],
    source=SRC[BOL], reason='S350: twenty-five phases by government type')
PH[PRY] = d.rephase(PRY, [
    P(1813, 1814, 'The consulate', '执政府',
      'From the Second National Congress (1813): the Reglamento de Gobierno, the consuls Francia and Yegros alternating every four months, the refusal to '
      'send deputies to Buenos Aires, until the congress of October 1814 made Francia Supreme Dictator.',
      '自第二届国民大会（1813年）起：《政府条例》，执政弗朗西亚与耶格罗斯每四个月轮值，拒绝向布宜诺斯艾利斯派遣代表，至1814年10月大会以弗朗西亚为最高独裁者止。',
      short=('the dual consulate of the first republic', '首个共和国之双执政')),
    P(1814, 1840, 'Francia\'s dictatorship', '弗朗西亚之独裁',
      'From the congress of 1814: Francia Supreme Dictator and from 1816 Perpetual Dictator, the closing of the country, the suppression of the Yegros '
      'conspiracy (1820–1821), the expropriation of the Church and the elite, state estancias, until his death (20 September 1840).',
      '自1814年大会起：弗朗西亚任最高独裁者，1816年起为终身独裁者，闭关锁国，镇压耶格罗斯密谋（1820—1821年），没收教会与精英财产，国营牧场，至其去世（1840年9月20日）止。'),
    P(1840, 1844, 'The juntas and the consulate of 1840–1844', '1840—1844年诸委员会与执政府',
      'From Francia\'s death (1840): Ortiz\'s provisional junta, the triumvirate and Roque Alonso\'s barracks coup (1841), the consuls López and Roque '
      'Alonso, the Act of Independence (25 November 1842) and the flag, until the congress elected López president (13 March 1844).',
      '自弗朗西亚去世（1840年）起：奥尔蒂斯之临时委员会，三人执政与罗克·阿隆索之兵营政变（1841年），执政洛佩斯与罗克·阿隆索，《独立法案》（1842年11月25日）与国旗，至大会选洛佩斯为总统（1844年3月13日）止。',
      short=('the provisional governments after Francia', '弗朗西亚后之临时政府')),
    P(1844, 1862, 'Carlos Antonio López', '卡洛斯·安东尼奥·洛佩斯',
      'From his election (1844): the Ley que establece la administración política (1844), the census of 1846, Argentine recognition (1852), the opening '
      'to trade, the railway, the telegraph and the Ybycuí ironworks, the army built up, until his death (10 September 1862).',
      '自其当选（1844年）起：《政治行政法》（1844年），1846年人口普查，阿根廷承认（1852年），对外开放贸易，铁路、电报与伊比库伊铁厂，扩建军队，至其去世（1862年9月10日）止。'),
    P(1862, 1870, 'Francisco Solano López and the Paraguayan War', '弗朗西斯科·索拉诺·洛佩斯与巴拉圭战争',
      'From his succession (1862): the invasion of Mato Grosso and Corrientes (1864–1865), the Treaty of the Triple Alliance, Riachuelo, Curupayty, the '
      'fall of Humaitá and Asunción (1868–1869), the Provisional Government under the occupation (August 1869; D13 a), until López was killed at Cerro '
      'Corá (1 March 1870).',
      '自其继位（1862年）起：入侵马托格罗索与科连特斯（1864—1865年），三国同盟条约，里亚丘埃洛之战，库鲁派蒂之战，乌迈塔与亚松森陷落（1868—1869年），占领下之临时政府（1869年8月；D13 a），'
      '至洛佩斯于塞罗科拉阵亡（1870年3月1日）止。',
      short=('the war that destroyed the López state', '摧毁洛佩斯国家之战争')),
    P(1870, 1904, 'Reconstruction and the Colorado governments', '重建与红党政府',
      'From the end of the war (1870): the constitution of 1870, the Allied occupation to 1876, the treaties with Brazil (1872) and Argentina (1876), the '
      'Hayes award on the Chaco (1878), the sale of public lands, Caballero\'s Colorado Party (1887) and its presidents, until the Liberal revolution '
      '(August–December 1904).',
      '自战争结束（1870年）起：1870年宪法，盟军占领至1876年，与巴西（1872年）及阿根廷（1876年）之条约，海斯总统之查科仲裁（1878年），出售公地，卡瓦列罗之红党（1887年）及其总统，'
      '至自由党革命（1904年8—12月）止。'),
    P(1904, 1936, 'The Liberal era', '自由党时期',
      'From the Liberal revolution (1904): short presidencies and coups (1908, 1911–1912), Schaerer, the civil war of 1922–1923, Eligio Ayala\'s '
      'stabilisation, the Mennonite colonies in the Chaco, the Chaco War with Bolivia (1932–1935) won under Eusebio Ayala and Estigarribia, until the '
      'February Revolution (17 February 1936).',
      '自自由党革命（1904年）起：短暂总统任期与政变（1908年、1911—1912年），舍雷尔，1922—1923年内战，埃利希奥·阿亚拉之稳定，查科之门诺派移民区，于欧塞比奥·阿亚拉与埃斯蒂加里维亚领导下赢得对玻利维亚之查科战争（1932—1935年），'
      '至二月革命（1936年2月17日）止。'),
    P(1936, 1940, 'The revolution of 1936 and its aftermath', '1936年革命及其后',
      'From the February Revolution (1936): Franco\'s revolutionary government and its land reform, the coup of August 1937 and Paiva\'s provisional '
      'presidency, the Chaco peace treaty (1938), Estigarribia\'s election (1939), his dictatorship and the constitution of 1940, until his death in an '
      'air crash (7 September 1940) (D10 a).',
      '自二月革命（1936年）起：佛朗哥之革命政府及其土地改革，1937年8月政变与派瓦之临时总统任期，查科和约（1938年），埃斯蒂加里维亚当选（1939年），其独裁与1940年宪法，至其空难身亡（1940年9月7日）止（D10 a）。',
      short=('the provisional governments of 1936–1940', '1936—1940年之临时政府')),
    P(1940, 1948, 'Morínigo', '莫里尼戈',
      'From Morínigo\'s appointment (1940): rule under the constitution of 1940 with the army, the ban on parties, the "primavera democrática" of 1946, '
      'the civil war of 1947 won with the Colorados, until his overthrow (3 June 1948) (D11 a).',
      '自莫里尼戈受任（1940年）起：依1940年宪法与军队共治，禁止政党，1946年“民主之春”，借红党赢得1947年内战，至其被推翻（1948年6月3日）止（D11 a）。',
      short=('Morínigo\'s military government', '莫里尼戈之军政府')),
    P(1948, 1954, 'The Colorado one-party governments', '红党一党政府',
      'From Morínigo\'s fall (1948): the Colorado Party the only legal party, Natalicio González, Rolón and Molas López overthrown in turn, Chaves\'s '
      'presidency, until Stroessner\'s coup (4–5 May 1954) (D12 a).',
      '自莫里尼戈倒台（1948年）起：红党为唯一合法政党，纳塔利西奥·冈萨雷斯、罗隆与莫拉斯·洛佩斯相继被推翻，查韦斯之总统任期，至斯特罗斯纳政变（1954年5月4—5日）止（D12 a）。',
      short=('the Colorado governments before Stroessner', '斯特罗斯纳以前之红党政府')),
    P(1954, 1989, 'Stroessner', '斯特罗斯纳',
      'From the coup of 1954: Stroessner\'s rule through the army and the Colorado Party under a permanent state of siege, eight re-elections, the '
      'constitution of 1967, the Itaipú treaty (1973) and dam, Operation Condor, until General Rodríguez\'s coup (2–3 February 1989).',
      '自1954年政变起：斯特罗斯纳借军队与红党在长期戒严下统治，八次连任，1967年宪法，伊泰普条约（1973年）与水坝，“秃鹰行动”，至罗德里格斯将军政变（1989年2月2—3日）止。'),
    P(1989, '', 'The governments since 1989', '1989年以来之政府',
      'From Rodríguez\'s coup (1989): his election (May 1989), the constitution of 1992, Wasmosy, the Marzo paraguayo (1999), Duarte, Lugo\'s '
      'impeachment (2012), Cartes, Abdo Benítez and Peña, removed by the Senate on 6 November 2026 in the Ueno Bank crisis, and Pedro Alliana, in '
      'office in November 2026.',
      '自罗德里格斯政变（1989年）起：其当选（1989年5月），1992年宪法，瓦斯莫西，“巴拉圭三月”（1999年），杜阿尔特，卢戈遭弹劾（2012年），卡特斯、阿布多·贝尼特斯与培尼亚，'
      '后者于2026年11月6日乌埃诺银行危机中为参议院罢免，以及佩德罗·阿利亚纳，2026年11月在任。')],
    source=SRC[PRY], reason='S350: twelve phases by government type')
PH[URY] = d.rephase(URY, [
    P(1828, 1830, 'The provisional government', '临时政府',
      'From the peace convention (1828): Pérez for Lavalleja, the General Constituent Assembly at San José and Canelones, Rondeau\'s provisional '
      'government, the Oriental State (May 1829), the constitution of 18 July 1830, until Rivera\'s election (6 November 1830).',
      '自和约（1828年）起：佩雷斯代拉瓦列哈，圣何塞与卡内洛内斯之制宪大会，隆多之临时政府，东岸国（1829年5月），1830年7月18日宪法，至里韦拉当选（1830年11月6日）止。',
      short=('the provisional government before the constitution', '宪法以前之临时政府')),
    P(1830, 1843, 'Rivera and Oribe', '里韦拉与奥里韦',
      'From Rivera\'s election (1830): the Salsipuedes massacre of the Charrúa (1831), Oribe\'s presidency (1835), Rivera\'s rising and the first '
      'Colorado and Blanco divisas (1836), Oribe\'s resignation (1838), Rivera\'s second presidency and his war with Rosas, until his term ran out and '
      'Oribe besieged Montevideo (February–March 1843).',
      '自里韦拉当选（1830年）起：萨尔西普埃德斯屠杀查鲁亚人（1831年），奥里韦之总统任期（1835年），里韦拉起事与最初之红白党派标（1836年），奥里韦辞职（1838年），里韦拉第二任期及其对罗萨斯之战，'
      '至其任期届满、奥里韦围困蒙得维的亚（1843年2—3月）止。'),
    P(1843, 1852, 'The Guerra Grande', '大战争',
      'From the siege of Montevideo (1843): the Government of the Defence under Suárez, backed by France and Britain, against Oribe\'s Government of '
      'the Cerrito, backed by Rosas (D14 a), the Anglo-French blockade, until Urquiza\'s and Brazil\'s intervention ended the siege (8 October 1851) and '
      'Giró was elected (1 March 1852).',
      '自围困蒙得维的亚（1843年）起：苏亚雷斯领导、英法支持之防卫政府，对抗罗萨斯支持之奥里韦塞里托政府（D14 a），英法封锁，至乌尔基萨与巴西之干预结束围城（1851年10月8日）、希罗当选（1852年3月1日）止。',
      short=('the two rival governments of the civil war', '内战之两个对立政府')),
    P(1852, 1865, 'The governments of 1852–1865', '1852—1865年诸政府',
      'From Giró\'s election (1852): the treaties of 1851 with Brazil, the coup of 1853 and the triumvirate, Flores, the Brazilian troops (1854–1856), '
      'the Quinteros executions (1858), Pereira and Berro, Flores\'s Liberating Crusade, until the Brazilian intervention, the siege of Paysandú and '
      'Aguirre\'s surrender (February 1865).',
      '自希罗当选（1852年）起：1851年与巴西之条约，1853年政变与三人执政，弗洛雷斯，巴西驻军（1854—1856年），金特罗斯处决（1858年），佩雷拉与贝罗，弗洛雷斯之“解放十字军”，'
      '至巴西干预、派桑杜之围与阿吉雷投降（1865年2月）止。'),
    P(1865, 1868, 'Flores', '弗洛雷斯',
      'From the fall of Montevideo (1865): Flores as Provisional Governor, the Treaty of the Triple Alliance and the war with Paraguay, until he resigned '
      '(15 February 1868) and was murdered four days later.',
      '自蒙得维的亚陷落（1865年）起：弗洛雷斯任临时总督，三国同盟条约与对巴拉圭战争，至其辞职（1868年2月15日）并于四日后遇害止。',
      short=('Flores\'s provisional dictatorship', '弗洛雷斯之临时独裁')),
    P(1868, 1876, 'Batlle to Varela', '巴特列至巴雷拉',
      'From Lorenzo Batlle\'s election (1868): the Revolution of the Lances (1870–1872) and the Peace of April with the Blancos, Gomensoro and Ellauri, '
      'the mutiny of January 1875 and Pedro Varela\'s "Barbarous Year", until Latorre took power (10 March 1876).',
      '自洛伦索·巴特列当选（1868年）起：长矛革命（1870—1872年）与同白党之四月和约，戈门索罗与埃亚乌里，1875年1月兵变与佩德罗·巴雷拉之“野蛮之年”，至拉托雷掌权（1876年3月10日）止。',
      short=('the civilian governments before militarism', '军人统治以前之文人政府')),
    P(1876, 1886, 'Militarism', '军人统治',
      'From Latorre\'s seizure of power (1876): his rule as Provisional Governor and president, the wire fencing of the estancias, the rural code and '
      'free compulsory schooling (Varela\'s reform, 1877), Santos\'s presidency and Vidal, until the Revolution of Quebracho (March 1886) and Santos\'s '
      'fall (November 1886) (D15 a).',
      '自拉托雷夺权（1876年）起：其以临时总督与总统身份统治，牧场铁丝围栏，农村法典与免费义务教育（巴雷拉改革，1877年），桑托斯之总统任期与比达尔，至克夫拉乔革命（1886年3月）与桑托斯倒台（1886年11月）止（D15 a）。'),
    P(1886, 1903, 'The civilian presidents of 1886–1903', '1886—1903年文人总统',
      'From Tajes\'s presidency (1886): the transition to civilian rule, Herrera y Obes\'s "directed elections", the crisis of 1890, Idiarte Borda, the '
      'Blanco rising of 1897 and Idiarte Borda\'s murder, Cuestas\'s self-coup (1898) and the Pact of La Cruz, until Batlle took office (1 March 1903).',
      '自塔赫斯之总统任期（1886年）起：向文人统治过渡，埃雷拉·伊·奥贝斯之“指导选举”，1890年危机，伊迪亚特·博尔达，1897年白党起事与伊迪亚特·博尔达遇刺，奎斯塔斯自我政变（1898年）与拉克鲁斯协定，'
      '至巴特列就职（1903年3月1日）止。'),
    P(1903, 1933, 'Batlle and the colegiado', '巴特列与合议制',
      'From Batlle\'s first presidency (1903): the civil war of 1904 and Saravia\'s death at Masoller, the batllista reforms (divorce, the eight-hour day, '
      'state companies), the constitution of 1918 with its National Council of Administration (D16 a), separation of church and state, the World Cup of '
      '1930, until Terra\'s self-coup (31 March 1933).',
      '自巴特列首任（1903年）起：1904年内战与萨拉维亚战死于马索列尔，巴特列派改革（离婚、八小时工作日、国营企业），1918年宪法及其全国行政委员会（D16 a），政教分离，1930年世界杯，至特拉自我政变（1933年3月31日）止。'),
    P(1933, 1943, 'Terra and Baldomir', '特拉与巴尔多米尔',
      'From Terra\'s self-coup (1933): the dissolution of parliament and the council, the constitution of 1934, Baldomir\'s election (1938), his coup of '
      'February 1942, until the constitution of 1942 and Amézaga\'s inauguration (1 March 1943) (D17 a).',
      '自特拉自我政变（1933年）起：解散议会与委员会，1934年宪法，巴尔多米尔当选（1938年），其1942年2月政变，至1942年宪法与阿梅萨加就职（1943年3月1日）止（D17 a）。'),
    P(1943, 1952, 'The presidents of 1943–1952', '1943—1952年总统',
      'From Amézaga\'s inauguration (1943): women\'s first presidential vote, wage councils, Luis Batlle Berres and the import-substitution boom, the '
      'Maracanazo (1950), until the constitution of 1952 replaced the presidency with the National Council of Government (1 March 1952).',
      '自阿梅萨加就职（1943年）起：妇女首次参加总统选举，工资委员会，路易斯·巴特列·贝雷斯与进口替代繁荣，“马拉卡纳之殇”（1950年），至1952年宪法以全国政府委员会取代总统（1952年3月1日）止。',
      short=('the elected presidents before the council', '委员会以前之民选总统')),
    P(1952, 1967, 'The National Council of Government', '全国政府委员会',
      'From the constitution of 1952: a nine-member council with a rotating presidency, Colorado majorities to 1959 and Blanco majorities to 1967, '
      'stagnation and inflation, the first Tupamaro actions (1963), until the constitution of 1967 restored the presidency (1 March 1967).',
      '自1952年宪法起：九人委员会，主席轮值，1959年前红党多数、至1967年白党多数，停滞与通胀，图帕马罗斯首次行动（1963年），至1967年宪法恢复总统制（1967年3月1日）止。'),
    P(1967, 1973, 'The presidents of 1967–1973', '1967—1973年总统',
      'From Gestido\'s inauguration (1967): Pacheco\'s "prompt security measures", the Tupamaro insurgency and its defeat by the army (1972), the '
      'Frente Amplio (1971), Bordaberry, until his coup of 27 June 1973.',
      '自赫斯蒂多就职（1967年）起：帕切科之“即时安全措施”，图帕马罗斯叛乱及其为军队所败（1972年），广泛阵线（1971年），博达贝里，至其1973年6月27日政变止。',
      short=('the elected governments before the coup', '政变以前之民选政府')),
    P(1973, 1985, 'The civic-military regime', '公民—军事政权',
      'From the coup of 1973: parliament dissolved, unions and parties banned, Bordaberry removed (1976), Demicheli, Méndez and General Álvarez named by '
      'the military, the rejected constitution of 1980, the Naval Club Pact (1984), until Sanguinetti took office (1 March 1985) (D18 a).',
      '自1973年政变起：解散议会，取缔工会与政党，博达贝里被撤换（1976年），军方任命之德米凯利、门德斯与阿尔瓦雷斯将军，1980年宪法遭否决，海军俱乐部协定（1984年），至桑吉内蒂就职（1985年3月1日）止（D18 a）。'),
    P(1985, '', 'The democracy since 1985', '1985年以来之民主',
      'From Sanguinetti\'s inauguration (1985): the amnesty of 1986 and its referendums, Mercosur (1991), the reform of 1996 with the run-off, the crisis of '
      '2002, the Frente Amplio governments of Vázquez and Mujica (2005–2020), Lacalle Pou, and Yamandú Orsi since 1 March 2025; in office in November 2026.',
      '自桑吉内蒂就职（1985年）起：1986年大赦及其公投，南方共同市场（1991年），1996年改革与决选制，2002年危机，巴斯克斯与穆希卡之广泛阵线政府（2005—2020年），拉卡列·波乌，'
      '以及2025年3月1日起之亚曼杜·奥尔西；2026年11月仍在任。')],
    source=SRC[URY], reason='S350: fifteen phases by government type')

# ------------------------------------------------------------------ 4. RULERS (a source on every row)
N_SET = N_ADD = N_DEL = 0
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November',
                                    'December'], 1)}
def zd(s, year=None):
    """'6 August 1956' -> '1956年8月6日'; 'August 1956' -> '1956年8月'; '1956' -> '1956年'; days may be '12/18'; '30 May/1 June 1816' ->
    '1816年5月30日/6月1日'; a side without a year borrows the other side's year."""
    s = s.strip()
    m = re.fullmatch(r'([\d/]+) ([A-Z][a-z]+)/([\d/]+) ([A-Z][a-z]+)(?: (\d{4}))?', s)
    if m:
        d1, m1, d2, m2, yy = m.groups()
        return f'{yy or year}年{MON[m1]}月{d1}日/{MON[m2]}月{d2}日'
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
    parts = dr.split(' – ')
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    if len(parts) == 2 and left and left.group(1) == yy and re.fullmatch(r'[\d/]+ [A-Z][a-z]+ \d{4}', parts[0]):
        pass
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:      # same year: '1979年8月8日—11月1日'
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
LAB = {'title.president': ('President', '总统'), 'title.provisional_president': ('Provisional president', '临时总统'),
       'title.president_of_government_junta_zhengfujunzhengfuzhuxi': ('President of the Government Junta', '政府军政府主席'),
       'title.consul_of_the_republic': ('Consul of the Republic', '共和国执政'), 'title.supreme_dictator': ('Supreme Dictator', '最高独裁者'),
       'title.perpetual_dictator': ('Perpetual Dictator', '终身独裁者'),
       'title.president_of_the_provisional_junta': ('President of the Provisional Junta', '临时政务委员会主席'),
       'title.general_commander_of_arms': ('Commandant-General of Arms', '武装总司令'),
       'title.president_of_the_national_council_of_government': ('President of the National Council of Government', '全国政府委员会主席'),
       'title.governor_and_captain_general': ('Governor and provisional captain general', '临时总督兼都督'),
       'title.provisional_governor': ('Provisional governor', '临时总督'), 'title.member_of_the_triumvirate': ('Member of the triumvirate', '三人执政成员')}
PRES, PROV, JUN, CONS, SDIC, PDIC, PPJ, GCA, NCG, GCG, PGOV, TRI = (
    'title.president', 'title.provisional_president', 'title.president_of_government_junta_zhengfujunzhengfuzhuxi', 'title.consul_of_the_republic',
    'title.supreme_dictator', 'title.perpetual_dictator', 'title.president_of_the_provisional_junta', 'title.general_commander_of_arms',
    'title.president_of_the_national_council_of_government', 'title.governor_and_captain_general', 'title.provisional_governor',
    'title.member_of_the_triumvirate')
def note(title, acting, dr, xen, xzh):
    en_, zh_ = LAB[title]
    if acting == T:
        en_, zh_ = 'Acting ' + en_[0].lower() + en_[1:], '代理' + zh_
    nen = f'{en_}, {dr}' + (f'; {xen}' if xen else '')
    nzh = f'{zh_}，{zr(dr)}' + (f'；{xzh}' if xzh else '')
    return nen, nzh
def chk(pid_, rid, s, e, acting, cert, title, dr, xen='', xzh='', role=None, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=XA, end_precision=XA if e != '' else '', is_acting=acting,
                certainty=cert, title_id=title, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, acting, cert, title, dr, xen='', xzh='', role='head_of_state', **f):
    global N_ADD
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=XA,
                end_precision=XA if e != '' else '', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def drop(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
U1 = 'under a month, not entered (W1 acting rule)'

# --- Bolivia (enwiki "List of presidents of Bolivia" against WorldStatesmen "Bolivia")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017360', 1825, 1825, F, CT, PRES, '12 August – 29 December 1825', 'elected by the General Assembly and invested with the supreme executive power '
         '(WorldStatesmen from 18 August); Serrano (6–11 August) and Sucre (11–12 August) acting before him, ' + U1, '由大会选出并受最高行政权（WorldStatesmen作8月18日起）；'
         '其前塞拉诺（8月6—11日）与苏克雷（8月11—12日）代理，不足一个月，不录'),
        ('R017361', 1825, 1828, F, CT, PRES, '29 December 1825 – 18 April 1828', 'military governor for Bolívar (WorldStatesmen also 16 May – 18 August 1825), '
         'president elected by the Constituent Congress from 28 May 1826 under the Lifetime Constitution; wounded in the Chuquisaca mutiny and left in '
         'August 1828 (enwiki to 18 April 1828; WorldStatesmen to 12 August 1828); Olañeta (25–28 May 1826) ' + U1,
         '为玻利瓦尔任军事总督（WorldStatesmen另记1825年5月16日—8月18日），1826年5月28日起依《终身宪法》由制宪国会选为总统；于丘基萨卡兵变中受伤，1828年8月离去（英文维基至1828年4月18日；'
         'WorldStatesmen至1828年8月12日）；奥拉涅塔（1826年5月25—28日）不足一个月，不录'),
        ('R017362', 1828, 1828, T, CT, PRES, '2 August – 18 December 1828', 'vice-president, acting for Santa Cruz, who did not take office; Loayza (18–26 '
         'December) and Blanco (26 December 1828 – 1 January 1829, killed) ' + U1, '副总统，代未就任之圣克鲁斯；洛艾萨（12月18—26日）与布兰科（1828年12月26日—1829年1月1日，遇害）'
         '不足一个月，不录'),
        ('R017363', 1829, 1829, T, CT, PRES, '1 January – 24 May 1829', 'acting again, from 31 January for Santa Cruz (WorldStatesmen)', '再度代理，1月31日起代圣克鲁斯（WorldStatesmen）'),
        ('R017364', 1829, 1836, F, CT, PRES, '24 May 1829 – 28 October 1836', 'provisional to 1831, then elected under the constitution of 1831 and in 1835 '
         '(WorldStatesmen from 31 January 1829); from 28 October 1836 also Supreme Protector of the Peru–Bolivian Confederation (P00981), during the '
         'dependency gap (D1 a)', '1831年前为临时总统，其后依1831年宪法及1835年当选（WorldStatesmen作1829年1月31日起）；1836年10月28日起兼任秘鲁—玻利维亚邦联最高护国公（P00981），'
         '值依附中断期间（D1 a）'),
        ('R017922', 1839, 1841, F, CT, PRES, '22 February 1839 – 10 June 1841', 'Provisional Supreme Chief to 16 June 1839 and provisional president to 15 '
         'August 1840, elected by the constituent congress; Calvo\'s acting government of 1838–1839 fell in the dependency gap', '至1839年6月16日为临时最高首领，'
         '至1840年8月15日为临时总统，由制宪国会选出；卡尔沃1838—1839年之代理政府值依附中断期间'),
        ('R017923', 1841, 1841, F, PB, PROV, '10 June – 9 July 1841', 'provisional chief after a coup, from 1 July for Santa Cruz, who did not return '
         '(WorldStatesmen)', '政变后之临时首领，7月1日起代未归之圣克鲁斯（WorldStatesmen）'),
        ('R017924', 1841, 1841, T, CT, PRES, '9 July – 22 September 1841', 'for Santa Cruz, who did not return; the office vacant 22–27 September',
         '代未归之圣克鲁斯；9月22—27日空缺'),
        ('R017925', 1841, 1847, F, CT, PRES, '27 September 1841 – 23 December 1847', 'after a coup, provisional to 15 August 1844, victor of Ingavi; Guilarte '
         '(23 December 1847 – 2 January 1848) ' + U1, '政变后上台，至1844年8月15日为临时总统，因加维之战胜者；吉拉尔特（1847年12月23日—1848年1月2日）不足一个月，不录'),
        ('R017926', 1848, 1848, F, CT, PROV, '18 January – 6 December 1848', 'also 2–6 January; Belzu interim 6–18 January ' + U1 + '; elected by the '
         'extraordinary congress on 12 September', '另有1月2—6日；贝尔苏1月6—18日临时执政，不足一个月，不录；9月12日由特别国会选出'),
        ('R017927', 1848, 1855, F, CT, PRES, '6 December 1848 – 15 August 1855', 'in rebellion from 12 October 1848, provisional to 15 August 1850, dictatorship '
         'declared 7 September 1850 – 16 July 1851 (D2 a)', '1848年10月12日起叛乱，至1850年8月15日为临时总统，1850年9月7日—1851年7月16日宣布独裁（D2 a）'),
        ('R017928', 1855, 1857, F, CT, PRES, '15 August 1855 – 9 September 1857', 'elected in 1855 as Belzu\'s son-in-law (WorldStatesmen to 21 October 1857) '
         '(D2 a)', '作为贝尔苏之女婿于1855年当选（WorldStatesmen作至1857年10月21日）（D2 a）'),
        ('R017929', 1857, 1861, F, CT, PROV, '9 September 1857 – 14 January 1861', 'in rebellion from 9 September and in La Paz from 21 October 1857, ruled as '
         'dictator, deposed by his ministers', '9月9日起叛乱，1857年10月21日起据拉巴斯，以独裁者身份统治，为其部长所废'),
        ('R017930', 1861, 1864, F, CT, PRES, '14 January 1861 – 28 December 1864', 'member of the Government Junta with Fernández and Sánchez (14 January – 4 May '
         '1861), president elected by the assembly, provisional to 15 August 1862; Pérez in dissidence in La Paz (August–October 1862) not entered',
         '与费尔南德斯、桑切斯同为政府委员会成员（1861年1月14日—5月4日），由议会选为总统，至1862年8月15日为临时总统；佩雷斯于拉巴斯之异议政府（1862年8—10月）不录'),
        ('R017931', 1864, 1871, F, CT, PRES, '28 December 1864 – 15 January 1871', 'after a coup, provisional to 15 August 1870, dictatorship declared February–May '
         '1869', '政变后上台，至1870年8月15日为临时总统，1869年2—5月宣布独裁'),
        ('R017932', 1871, 1872, F, CT, PRES, '15 January 1871 – 27 November 1872', 'Supreme Chief of the Revolution, provisional to 25 August 1872, killed in '
         'office; Bosque (27–28 November) ' + U1, '革命最高首领，至1872年8月25日为临时总统，在任遇害；博斯克（11月27—28日）不足一个月，不录'),
        ('R017933', 1872, 1873, F, CT, PRES, '28 November 1872 – 9 May 1873', 'constitutional successor as president of the Council of State', '以国务会议主席身份依宪法继任'),
        ('R017934', 1873, 1874, F, CT, PRES, '9 May 1873 – 14 February 1874', 'elected by Congress, died in office', '由国会选出，在任去世'),
        ('R017935', 1874, 1876, F, CT, PRES, '14 February 1874 – 4 May 1876', 'constitutional successor again (acting from 31 January 1874); the Supreme National '
         'Directory in La Paz (January 1875) ' + U1, '再度依宪法继任（1874年1月31日起代理）；拉巴斯之最高国家督政府（1875年1月）不足一个月，不录'),
        ('R017936', 1876, 1879, F, CT, PROV, '4 May 1876 – 28 December 1879', 'after a coup, president elected by the constituent assembly from 15 November 1877, '
         'away at the front from April 1879 (D7 a), deposed in Tacna; Silva\'s junta in La Paz (28 December 1879 – 19 January 1880) ' + U1,
         '政变后上台，1877年11月15日起由制宪大会选为总统，1879年4月起赴前线（D7 a），于塔克纳被废；席尔瓦于拉巴斯之委员会（1879年12月28日—1880年1月19日）不足一个月，不录'),
        ('R017937', 1880, 1884, F, CT, PRES, '19 January 1880 – 4 September 1884', 'named by the junta, elected by the National Convention on 31 May 1880; Arce '
         'acting 1–19 June 1880 ' + U1, '由委员会任命，1880年5月31日由国民大会选出；阿尔塞1880年6月1—19日代理，不足一个月，不录'),
        ('R017938', 1884, 1888, F, CT, PRES, '4 September 1884 – 15 August 1888', 'elected by Congress', '由国会选出'),
        ('R017939', 1888, 1892, F, CT, PRES, '15 August 1888 – 11 August 1892', '', ''),
        ('R017940', 1892, 1896, F, CT, PRES, '11 August 1892 – 19 August 1896', 'elected by Congress', '由国会选出'),
        ('R017941', 1896, 1899, F, CT, PRES, '19 August 1896 – 12 April 1899', 'deposed in the Federal War', '于联邦战争中被推翻'),
        ('R017942', 1899, 1904, F, CT, PRES, '12 April 1899 – 14 August 1904', 'member of the Federal Government Junta with Serapio Reyes Ortiz and Macario '
         'Pinilla, proclaimed 12 December 1898 and governing from 12 April 1899 (D8 a), president elected by the National Convention from 25/28 October 1899',
         '与塞拉皮奥·雷耶斯·奥尔蒂斯、马卡里奥·皮尼利亚同为联邦政府委员会成员，委员会于1898年12月12日宣布成立、1899年4月12日起执政（D8 a），1899年10月25/28日起由国民大会选为总统'),
        ('R017943', 1904, 1909, F, CT, PRES, '14 August 1904 – 12 August 1909', 'first time', '第一次'),
        ('R017944', 1909, 1913, F, CT, PRES, '12 August 1909 – 14 August 1913', '', ''),
        ('R017945', 1913, 1917, F, CT, PRES, '14 August 1913 – 15 August 1917', 'second time', '第二次'),
        ('R017946', 1917, 1920, F, CT, PRES, '15 August 1917 – 12 July 1920', 'deposed by the Republican coup', '为共和派政变推翻'),
        ('R017947', 1920, 1925, F, CT, PRES, '12 July 1920 – 3 September 1925', 'Superior Political Chief of the Revolution (12–13 July 1920) and the leading '
         'member of the Provisional Government Junta (with Escalier, Ramírez and Fernández) to 28 January 1921, then president elected by the National '
         'Convention', '革命最高政治首领（1920年7月12—13日），至1921年1月28日为临时政府委员会之首要成员（与埃斯卡列尔、拉米雷斯、费尔南德斯同任），其后由国民大会选为总统'),
        ('R017948', 1925, 1926, F, CT, PROV, '3 September 1925 – 10 January 1926', 'constitutional successor as president of the Senate', '以参议院议长身份依宪法继任'),
        ('R017949', 1926, 1930, F, CT, PRES, '10 January 1926 – 28 May 1930', 'resigned to the Council of Ministers to seek re-election; the council (28 May – '
         '28 June 1930) not entered as a collective', '为谋连任将权力交予部长会议；该会议（1930年5月28日—6月28日）为集体机构，不录'),
        ('R017950', 1930, 1931, F, CT, JUN, '28 June 1930 – 5 March 1931', 'president of the council of ministers of the Military Government Junta',
         '军政府部长会议主席'),
        ('R017951', 1931, 1934, F, CT, PRES, '5 March 1931 – 27/28 November 1934', 'deposed by the army at Villamontes', '于比亚蒙特斯为军队所废'),
        ('R017952', 1934, 1936, F, CT, PRES, '28 November 1934 – 17 May 1936', 'vice-president, installed by the army; Busch (17–22 May 1936) ' + U1,
         '副总统，由军队扶上台；布施（1936年5月17—22日）不足一个月，不录'),
        ('R017953', 1936, 1937, F, CT, JUN, '22 May 1936 – 13 July 1937', 'president of the Government Junta (from 21 June 1936 the Military Government '
         'Junta)', '政府委员会主席（1936年6月21日起为军政府）'),
        ('R017954', 1937, 1939, F, CT, PRES, '13 July 1937 – 23 August 1939', 'president of the Military Government Junta to 28 May 1938, then elected by the '
         'National Convention; dictatorship declared 24 April 1939; died in office', '至1938年5月28日为军政府主席，其后由国民大会选出；1939年4月24日宣布独裁；在任去世'),
        ('R017955', 1939, 1940, F, CT, PROV, '23 August 1939 – 15 April 1940', 'commander of the army', '陆军司令'),
        ('R017956', 1940, 1943, F, CT, PRES, '15 April 1940 – 20 December 1943', 'elected for the Concordancia', '以“协和”名义当选'),
        ('R017957', 1943, 1946, F, CT, PRES, '20 December 1943 – 21 July 1946', 'president of the Government Junta to 5 April 1944, provisional to 6 August 1944, '
         'then elected by the National Convention; lynched in La Paz', '至1944年4月5日为政府委员会主席，至1944年8月6日为临时总统，其后由国民大会选出；于拉巴斯遭私刑处死'),
        ('R017959', 1946, 1947, F, CT, JUN, '15/17 August 1946 – 10 March 1947', 'president of the Provisional Government Junta', '临时政府委员会主席'),
        ('R017960', 1947, 1949, F, CT, PRES, '10 March 1947 – 22/24 October 1949', 'elected by Congress; on leave from 7 May 1949', '由国会选出；1949年5月7日起休假'),
        ('R017961', 1949, 1951, F, CT, PRES, '24 October 1949 – 16 May 1951', 'vice-president, acting from 7 May 1949, constitutional successor; handed power to '
         'the army (the "Mamertazo")', '副总统，1949年5月7日起代理，依宪法继任；将权力交给军队（“马梅尔塔索”）'),
        ('R017962', 1951, 1952, F, CT, JUN, '16 May 1951 – 11 April 1952', 'chairman of the Military Government Junta; Siles Zuazo (11–15 April 1952) ' + U1,
         '军政府主席；西莱斯·苏亚索（1952年4月11—15日）不足一个月，不录'),
        ('R017963', 1952, 1956, F, CT, PRES, '15/16 April 1952 – 6 August 1956', 'first time, by the revolution that recognised his election of 1951',
         '第一次，由承认其1951年当选之革命扶上台'),
        ('R017964', 1956, 1960, F, CT, PRES, '6 August 1956 – 6 August 1960', 'elected', '当选'),
        ('R017965', 1960, 1964, F, CT, PRES, '6 August 1960 – 4 November 1964', 'second time, re-elected in 1964, deposed', '第二次，1964年连任，被推翻'),
        ('R017966', 1964, 1966, F, CT, JUN, '4/5 November 1964 – 2/3 January 1966', 'president of the Military Junta, co-president with Ovando from 26 May 1965; '
         'resigned to stand for election (D4 a)', '军政府主席，1965年5月26日起与奥万多共任；为参选辞职（D4 a）'),
        ('R017967', 1965, 1966, F, CT, JUN, '26 May 1965 – 6 August 1966', 'co-president with Barrientos, sole president of the junta from 2/3 January 1966 '
         '(also 4–5 November 1964, hours)', '与巴里恩托斯共任，1966年1月2/3日起独任委员会主席（另1964年11月4—5日数小时）'),
        ('R017968', 1969, 1969, F, CT, PRES, '27 April – 26 September 1969', 'vice-president, constitutional successor; deposed by Ovando', '副总统，依宪法继任；为奥万多推翻'),
        ('R017969', 1969, 1970, F, CT, PRES, '26 September 1969 – 6 October 1970', 'after a coup; Miranda and the junta of 6–7 October 1970 ' + U1,
         '政变后上台；米兰达与1970年10月6—7日之委员会不足一个月，不录'),
        ('R017970', 1970, 1971, F, CT, PRES, '7 October 1970 – 21 August 1971', 'after a counter-coup', '反政变后上台'),
        ('R017971', 1971, 1978, F, CT, PRES, '21/22 August 1971 – 21 July 1978', 'after a coup, co-president of the junta for a day; rule by decree from '
         'November 1974', '政变后上台，任委员会共同主席一日；1974年11月起以法令统治'),
        ('R017972', 1978, 1978, F, CT, PRES, '21 July – 24 November 1978', 'after a coup against the annulled election; González Fuentes (hours) not entered',
         '在选举作废后发动政变上台；冈萨雷斯·富恩特斯（数小时）不录'),
        ('R017973', 1978, 1979, F, CT, JUN, '24 November 1978 – 8 August 1979', 'president of the Military Junta, which held the election of 1979', '军政府主席，主持1979年选举'),
        ('R017974', 1979, 1979, F, CT, PRES, '8 August – 1 November 1979', 'interim, elected by Congress as president of the Senate; deposed by Natusch, who '
         'held power for 15 days (' + U1 + ')', '临时，作为参议院议长由国会选出；为纳图施所废，后者掌权十五日（不足一个月，不录）'),
        ('R017975', 1979, 1980, F, CT, PRES, '16/17 November 1979 – 17 July 1980', 'interim, elected by Congress as president of the Chamber of Deputies; deposed '
         'by García Meza', '临时，作为众议院议长由国会选出；为加西亚·梅萨所废'),
        ('R017976', 1980, 1981, F, CT, PRES, '17/18 July 1980 – 4 August 1981', 'after a coup (the "Cocaine Coup"); the Junta of Commanders of 4 August – 4 '
         'September 1981 (Bernal, Torrelio, Pammo) not entered as a collective', '“可卡因政变”后上台；1981年8月4日—9月4日之司令委员会（贝尔纳尔、托雷利奥、帕莫）为集体机构，不录'),
        ('R017977', 1981, 1982, F, CT, PRES, '4 September 1981 – 19 July 1982', 'named by the Junta of Commanders; the junta of 19–21 July 1982 ' + U1,
         '由司令委员会任命；1982年7月19—21日委员会不足一个月，不录'),
        ('R017978', 1982, 1982, F, CT, PRES, '21 July – 10 October 1982', 'named by the junta, handed power to the Congress elected in 1980', '由委员会任命，将权力交给1980年选出之国会'),
        ('R017979', 1982, 1985, F, CT, PRES, '10 October 1982 – 6 August 1985', 'elected by Congress (1980 election)', '由国会选出（1980年选举）'),
        ('R017980', 1985, 1989, F, CT, PRES, '6 August 1985 – 6 August 1989', 'elected by Congress', '由国会选出'),
        ('R017981', 1989, 1993, F, CT, PRES, '6 August 1989 – 6 August 1993', 'elected by Congress', '由国会选出'),
        ('R017982', 1993, 1997, F, CT, PRES, '6 August 1993 – 6 August 1997', 'first time', '第一次'),
        ('R017983', 1997, 2001, F, CT, PRES, '6 August 1997 – 7 August 2001', 'elected by Congress; resigned ill', '由国会选出；因病辞职'),
        ('R017984', 2001, 2002, F, CT, PRES, '7 August 2001 – 6 August 2002', 'vice-president, acting from 1 July 2001, constitutional successor',
         '副总统，2001年7月1日起代理，依宪法继任'),
        ('R017985', 2002, 2003, F, CT, PRES, '6 August 2002 – 17 October 2003', 'second time; resigned in the gas war', '第二次；于天然气战争中辞职'),
        ('R017986', 2003, 2005, F, CT, PRES, '17 October 2003 – 9 June 2005', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R017987', 2005, 2006, F, CT, PRES, '9 June 2005 – 22 January 2006', 'president of the Supreme Court, constitutional successor', '最高法院院长，依宪法继任'),
        ('R017988', 2006, 2019, F, CT, PRES, '22 January 2006 – 10 November 2019', 'elected 2005, 2009 and 2014; resigned after the disputed election of 2019',
         '2005年、2009年与2014年当选；2019年选举争议后辞职'),
        ('R017989', 2019, 2020, F, CT, PRES, '12 November 2019 – 8 November 2020', 'second vice-president of the Senate, constitutional successor (D6 a)',
         '参议院第二副议长，依宪法继任（D6 a）'),
        ('R017990', 2020, 2025, F, CT, PRES, '8 November 2020 – 8 November 2025', 'elected', '当选'),
        ('R017991', 2025, '', F, CT, PRES, '8 November 2025', 'elected in the run-off of 19 October 2025; in office in November 2026 (search, 2026-12-01)',
         '于2025年10月19日决选当选；2026年11月在任（检索，2026-12-01）')]:
    chk(BOL, rid, s, e, act, cert, title, dr, xen, xzh)
drop(BOL, 'R017958', 'Néstor Guillén, president of the junta 21 July – 15/17 August 1946: under a month (W1 acting rule); noted on R017959')
add(BOL, 'José María Pérez de Urdininea', '何塞·玛丽亚·佩雷斯·德乌尔迪尼内亚', 1828, 1828, T, CT, PRES, '18 April – 2 August 1828', 'president of the Council of '
    'Ministers, acting for the wounded Sucre (enwiki; WorldStatesmen to 12 August)', '部长会议主席，代负伤之苏克雷（英文维基；WorldStatesmen作至8月12日）')
add(BOL, 'José María Linares', '何塞·玛丽亚·利纳雷斯', 1848, 1848, T, PB, PRES, '12 October – 6 December 1848', 'acting for Velasco while Belzu\'s rising spread '
    '(enwiki; not in WorldStatesmen)', '贝尔苏起事蔓延之际代贝拉斯科（英文维基；WorldStatesmen未载）')
add(BOL, 'Pedro José de Guerra', '佩德罗·何塞·德格拉', 1879, 1879, T, CT, PRES, '17 April – 10 September 1879', 'president of the cabinet, acting while Daza was '
    'at the front; died in office (enwiki; D7 a)', '内阁主席，达萨赴前线期间代理；在任去世（英文维基；D7 a）')
add(BOL, 'Serapio Reyes Ortiz', '塞拉皮奥·雷耶斯·奥尔蒂斯', 1879, 1879, T, CT, PRES, '11 September – 28 December 1879', 'president of the cabinet, acting while '
    'Daza was at the front (enwiki; D7 a)', '内阁主席，达萨赴前线期间代理（英文维基；D7 a）')
add(BOL, 'René Barrientos', '雷内·巴里恩托斯', 1966, 1969, F, CT, PRES, '6 August 1966 – 27 April 1969', 'elected in July 1966; killed in a helicopter crash '
    '(D4 a)', '1966年7月当选；直升机失事身亡（D4 a）', alt_name_en='René Barrientos Ortuño', alt_name_zh='雷内·巴里恩托斯·奥尔图尼奥')

# --- Paraguay (enwiki "List of presidents of Paraguay" against WorldStatesmen "Paraguay")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R016863', 1813, 1814, F, CT, CONS, '12 October 1813 – 12 February 1814', 'first turn of four months; the two consuls ruled jointly under the Reglamento '
         'de Gobierno; Yegros\'s Superior Governing Junta of 1811–1813 falls in the nominal start (D9 a)', '首个四个月轮值；两执政依《政府条例》共治；耶格罗斯1811—1813年之最高执政委员会属名义起始（D9 a）'),
        ('R016864', 1814, 1814, F, CT, CONS, '12 February – 12 June 1814', 'his turn (WorldStatesmen counts him consul 12 October 1813 – 12 June 1814)',
         '其轮值（WorldStatesmen计其执政任期为1813年10月12日—1814年6月12日）'),
        ('R016865', 1814, 1814, F, CT, CONS, '12 June – 3 October 1814', 'second turn', '第二次轮值'),
        ('R016866', 1814, 1816, F, CT, SDIC, '3/4 October 1814 – 30 May/1 June 1816', 'named by the congress of 1814 for five years', '由1814年大会任命，任期五年'),
        ('R016867', 1816, 1840, F, CT, PDIC, '30 May/1 June 1816 – 20 September 1840', 'named for life by the congress of 1816; died in office', '由1816年大会任命为终身，在任去世'),
        ('R016868', 1840, 1841, F, CT, PPJ, '20 September 1840 – 22 January 1841', 'the army\'s junta after Francia\'s death; the triumvirate of Medina, Benítez '
         'and Campos (22 January – 9 February 1841) ' + U1, '弗朗西亚死后军队之委员会；梅迪纳、贝尼特斯与坎波斯之三人执政（1841年1月22日—2月9日）不足一个月，不录'),
        ('R016869', 1841, 1841, F, CT, GCA, '9 February – 12/14 March 1841', 'after a barracks coup, until the congress named the consuls', '兵营政变后掌权，至大会任命执政'),
        ('R016870', 1841, 1844, F, CT, CONS, '12/14 March 1841 – 13 March 1844', 'with Roque Alonso, ruling jointly ("First Consul")', '与罗克·阿隆索共治（“第一执政”）'),
        ('R016871', 1841, 1844, F, CT, CONS, '12/14 March 1841 – 13 March 1844', 'with López, ruling jointly ("Second Consul")', '与洛佩斯共治（“第二执政”）'),
        ('R016872', 1844, 1862, F, CT, PRES, '13/14 March 1844 – 10 September 1862', 'elected by the congress for ten years in 1844, three in 1854 and ten in '
         '1857; died in office', '由大会选出，1844年任期十年、1854年三年、1857年十年；在任去世'),
        ('R016873', 1862, 1870, F, CT, PRES, '10 September 1862 – 1 March 1870', 'interim to 16 October 1862, then elected by the congress; "in rebellion" from 15 '
         'August 1869 against the Provisional Government (WorldStatesmen); killed at Cerro Corá', '至1862年10月16日为临时总统，其后由大会选出；1869年8月15日起对临时政府而言“叛乱中”'
         '（WorldStatesmen）；于塞罗科拉阵亡'),
        ('R016874', 1869, 1871, F, PB, PRES, '15 August 1869 – 18 December 1871', 'member of the triumvirate of the Provisional Government (with Loizaga and Díaz de '
         'Bedoya) set up under the Allied occupation, a rival to R016873 until March 1870 (D13 a), provisional president from 1 September 1870 and elected '
         'on 25 November 1870; Machaín (31 August – 1 September 1870) ' + U1, '盟军占领下所设临时政府三人执政之一（与洛伊萨加、迪亚斯·德贝多亚同任），至1870年3月与R016873对立（D13 a），'
         '1870年9月1日起任临时总统，1870年11月25日当选；马查因（1870年8月31日—9月1日）不足一个月，不录'),
        ('R016875', 1871, 1874, F, CT, PRES, '18 December 1871 – 25 November 1874', 'vice-president, completed Rivarola\'s term (WorldStatesmen "acting")',
         '副总统，完成里瓦罗拉之任期（WorldStatesmen作“代理”）'),
        ('R016876', 1874, 1877, F, CT, PRES, '25 November 1874 – 12 April 1877', 'murdered', '遇刺'),
        ('R016877', 1877, 1878, F, CT, PRES, '12 April 1877 – 25 November 1878', 'vice-president, completed Gill\'s term', '副总统，完成希尔之任期'),
        ('R016878', 1878, 1880, F, CT, PRES, '25 November 1878 – 4 September 1880', 'died in office; Saguier prevented from succeeding (hours)', '在任去世；萨吉耶被阻继任（数小时）'),
        ('R016879', 1880, 1886, F, CT, PRES, '4 September 1880 – 25 November 1886', 'named by the congress after the army forced Saguier out, provisional to 25 '
         'November 1882, then elected; founder of the Colorado Party (1887)', '军队迫萨吉耶去职后由大会任命，至1882年11月25日为临时总统，其后当选；红党创立者（1887年）'),
        ('R016880', 1886, 1890, F, CT, PRES, '25 November 1886 – 25 November 1890', '', ''),
        ('R016881', 1890, 1894, F, CT, PRES, '25 November 1890 – 9 June 1894', 'forced to resign by a coup', '被政变逼迫辞职'),
        ('R016882', 1894, 1894, F, CT, PRES, '9 June – 25 November 1894', 'vice-president, completed the term', '副总统，完成任期'),
        ('R016883', 1894, 1898, F, CT, PRES, '25 November 1894 – 25 November 1898', '', ''),
        ('R016884', 1898, 1902, F, CT, PRES, '25 November 1898 – 9 January 1902', 'forced to resign by a coup', '被政变逼迫辞职'),
        ('R016885', 1902, 1902, F, CT, PRES, '9 January – 25 November 1902', 'vice-president, completed the term', '副总统，完成任期'),
        ('R016886', 1902, 1904, F, CT, PRES, '25 November 1902 – 19 December 1904', 'resigned in the Liberal revolution', '于自由党革命中辞职'),
        ('R016887', 1904, 1905, F, CT, PROV, '19 December 1904 – 9 December 1905', 'named by the congress after the revolution; deposed', '革命后由大会任命；被推翻'),
        ('R016888', 1905, 1906, F, CT, PROV, '9 December 1905 – 25 November 1906', 'named by the congress', '由大会任命'),
        ('R016889', 1906, 1908, F, CT, PRES, '25 November 1906 – 4 July 1908', 'deposed', '被推翻'),
        ('R016890', 1908, 1910, F, CT, PRES, '4 July 1908 – 25 November 1910', 'vice-president, completed the term after the coup (first time)', '副总统，政变后完成任期（第一次）'),
        ('R016891', 1910, 1911, F, CT, PRES, '25 November 1910 – 17 January 1911', 'first time; deposed', '第一次；被推翻'),
        ('R016892', 1911, 1911, F, CT, PROV, '17 January – 5 July 1911', 'de facto after a coup; resigned', '政变后之事实总统；辞职'),
        ('R016893', 1911, 1912, F, CT, PROV, '5 July 1911 – 28 February 1912', 'named by the congress; the triumvirate of 14–17 January 1912 and Peña (28 '
         'February – 22 March 1912) ' + U1, '由大会任命；1912年1月14—17日之三人执政与培尼亚（1912年2月28日—3月22日）不足一个月，不录'),
        ('R016894', 1912, 1912, F, CT, PROV, '22 March – 15 August 1912', 'named by the congress (second time)', '由大会任命（第二次）'),
        ('R016895', 1912, 1916, F, CT, PRES, '15 August 1912 – 15 August 1916', '', ''),
        ('R016896', 1916, 1919, F, CT, PRES, '15 August 1916 – 5 June 1919', 'died in office', '在任去世'),
        ('R016897', 1919, 1920, F, CT, PRES, '5/6 June 1919 – 15 August 1920', 'vice-president, completed Franco\'s term', '副总统，完成佛朗哥之任期'),
        ('R016898', 1920, 1921, F, CT, PRES, '15 August 1920 – 29 October/7 November 1921', 'second time; resigned; Paiva (29 October – 7 November 1921) ' + U1,
         '第二次；辞职；派瓦（1921年10月29日—11月7日）不足一个月，不录'),
        ('R016899', 1921, 1923, F, CT, PROV, '7 November 1921 – 12 April 1923', 'named by the congress; resigned in the civil war', '由大会任命；于内战中辞职'),
        ('R016900', 1923, 1924, F, CT, PROV, '12 April 1923 – 17 March 1924', 'named by the congress; resigned to stand for election', '由大会任命；为参选辞职'),
        ('R016901', 1924, 1924, F, CT, PROV, '17 March – 15 August 1924', 'named by the congress', '由大会任命'),
        ('R016902', 1924, 1928, F, CT, PRES, '15 August 1924 – 15 August 1928', 'second time, elected', '第二次，当选'),
        ('R016903', 1928, 1932, F, CT, PRES, '15 August 1928 – 15 August 1932', 'stood down for his impeachment trial 25 October 1931 – 27/28 January 1932 and '
         'was acquitted', '于1931年10月25日—1932年1月27/28日接受弹劾审理期间去职，获判无罪'),
        ('R016904', 1932, 1936, F, CT, PRES, '15 August 1932 – 17 February 1936', 'second time; Paraguay\'s president in the Chaco War; deposed by the February '
         'Revolution; Smith (17–20 February 1936) ' + U1, '第二次；查科战争期间之巴拉圭总统；为二月革命推翻；史密斯（1936年2月17—20日）不足一个月，不录'),
        ('R016905', 1936, 1937, F, CT, PROV, '17/20 February 1936 – 13/15 August 1937', 'head of the revolutionary government; deposed (D10 a)', '革命政府首脑；被推翻（D10 a）'),
        ('R016906', 1937, 1939, F, CT, PROV, '13/16 August 1937 – 15 August 1939', 'de facto after the coup, provisional president named by the congress from 11/12 '
         'October 1938 (D10 a)', '政变后之事实总统，1938年10月11/12日起由大会任命为临时总统（D10 a）'),
        ('R016907', 1939, 1940, F, CT, PRES, '15 August 1939 – 7 September 1940', 'elected; assumed full powers on 18 February 1940 and gave the constitution of '
         '1940; killed in an air crash (D10 a)', '当选；1940年2月18日自握全权并颁布1940年宪法；空难身亡（D10 a）'),
        ('R016908', 1940, 1948, F, CT, PRES, '7/8 September 1940 – 3 June 1948', 'minister of war, named by the cabinet and the army, provisional to 16 October '
         '1940, elected unopposed in 1943; deposed (D11 a); Marín (council of ministers, one day) not entered', '陆军部长，由内阁与军队任命，至1940年10月16日为临时总统，'
         '1943年无对手当选；被推翻（D11 a）；马林（部长会议，一日）不录'),
        ('R016909', 1948, 1948, F, CT, PROV, '3 June – 15 August 1948', 'president of the Supreme Court, named by the congress', '最高法院院长，由大会任命'),
        ('R016910', 1948, 1949, F, CT, PRES, '15 August 1948 – 30 January 1949', 'elected as the only candidate; deposed; Rolón (30 January – 26 February 1949) '
         + U1, '作为唯一候选人当选；被推翻；罗隆（1949年1月30日—2月26日）不足一个月，不录'),
        ('R016911', 1949, 1949, F, CT, PRES, '26/27 February – 11 September 1949', 'after a coup, provisional to 14 May 1949, then elected; deposed',
         '政变后上台，至1949年5月14日为临时总统，其后当选；被推翻'),
        ('R016912', 1949, 1954, F, CT, PRES, '11 September 1949 – 4/8 May 1954', 'named by the congress, provisional to 15 August 1953, re-elected; deposed by '
         'Stroessner\'s coup', '由大会任命，至1953年8月15日为临时总统，连任；为斯特罗斯纳政变推翻'),
        ('R016913', 1954, 1954, F, CT, PROV, '6/8 May – 15 August 1954', 'president of the Government Junta in rebellion to 8 May, then provisional president '
         'named by the congress', '至5月8日为叛乱中之政府委员会主席，其后由大会任命为临时总统'),
        ('R016914', 1954, 1989, F, CT, PRES, '15 August 1954 – 3 February 1989', 'elected unopposed in 1954 and re-elected seven times; deposed by Rodríguez',
         '1954年无对手当选，其后七次连任；为罗德里格斯推翻'),
        ('R016915', 1989, 1993, F, CT, PRES, '3 February 1989 – 15 August 1993', 'de facto after the coup, provisional to 15 May 1989, then elected', '政变后之事实总统，'
         '至1989年5月15日为临时总统，其后当选'),
        ('R016916', 1993, 1998, F, CT, PRES, '15 August 1993 – 15 August 1998', 'the first civilian president elected in over forty years', '四十余年来首位民选文人总统'),
        ('R016917', 1998, 1999, F, CT, PRES, '15 August 1998 – 28 March 1999', 'resigned in the Marzo paraguayo', '于“巴拉圭三月”中辞职'),
        ('R016918', 1999, 2003, F, CT, PRES, '28 March 1999 – 15 August 2003', 'president of the Senate, constitutional successor (the vice-president Argaña '
         'murdered)', '参议院议长，依宪法继任（副总统阿尔加尼亚遇刺）'),
        ('R016919', 2003, 2008, F, CT, PRES, '15 August 2003 – 15 August 2008', '', ''),
        ('R016920', 2008, 2012, F, CT, PRES, '15 August 2008 – 22 June 2012', 'removed by impeachment', '遭弹劾去职'),
        ('R016921', 2012, 2013, F, CT, PRES, '22 June 2012 – 15 August 2013', 'vice-president, completed Lugo\'s term', '副总统，完成卢戈之任期'),
        ('R016922', 2013, 2018, F, CT, PRES, '15 August 2013 – 15 August 2018', '', ''),
        ('R016923', 2018, 2023, F, CT, PRES, '15 August 2018 – 15 August 2023', '', ''),
        ('R016924', 2023, 2026, F, CT, PRES, '15 August 2023 – 6 November 2026', 'resigned on 5 November and removed by the Senate in an impeachment trial on 6 '
         'November 2026 in the Ueno Bank crisis, then arrested (search, 2026-12-01; WorldStatesmen)', '于乌埃诺银行危机中，2026年11月5日辞职，11月6日经参议院弹劾审理罢免，随即被捕'
         '（检索，2026-12-01；WorldStatesmen）')]:
    chk(PRY, rid, s, e, act, cert, title, dr, xen, xzh)
add(PRY, 'Emiliano González Navero', '埃米利亚诺·冈萨雷斯·纳韦罗', 1931, 1932, T, CT, PRES, '25 October 1931 – 27/28 January 1932', 'vice-president, acting '
    'for Guggiari during his impeachment trial (third time in office)', '副总统，瓜吉亚里受弹劾审理期间代理（第三次执政）')
add(PRY, 'Pedro Alliana', '佩德罗·阿利亚纳', 2026, '', F, CT, PRES, '6 November 2026', 'vice-president, sworn in as constitutional successor after Peña\'s '
    'removal, to complete the term to August 2028; in office in November 2026 (search, 2026-12-01; enwiki "Pedro Alliana"; WorldStatesmen)',
    '副总统，培尼亚被罢免后依宪法继任宣誓就职，任期至2028年8月；2026年11月在任（检索，2026-12-01；英文维基“Pedro Alliana”；WorldStatesmen）',
    alt_name_en='Hércules Pedro Lorenzo Alliana Rodríguez', alt_name_zh='埃尔库莱斯·佩德罗·洛伦索·阿利亚纳·罗德里格斯')

# --- Uruguay (enwiki "List of presidents of Uruguay" against WorldStatesmen "Uruguay")
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R017367', 1828, 1828, F, PB, GCG, '27 August – 1 December 1828', 'named by Lavalleja (enwiki); WorldStatesmen counts Lavalleja himself governor and '
         'captain general to 2 December 1828; Suárez (2–22 December 1828) ' + U1, '由拉瓦列哈任命（英文维基）；WorldStatesmen计拉瓦列哈本人任总督兼都督至1828年12月2日；'
         '苏亚雷斯（1828年12月2—22日）不足一个月，不录'),
        ('R017368', 1828, 1830, F, CT, GCG, '22 December 1828 – 17 April 1830', 'named by the General Constituent Assembly', '由制宪大会任命'),
        ('R017369', 1830, 1830, F, CT, GCG, '17 April – 24 October/6 November 1830', 'named by the assembly, from 24 October acting for Rivera; Pérez (President of '
         'the Senate, 24 October – 6 November 1830 in enwiki) ' + U1, '由制宪大会任命，10月24日起代里韦拉；佩雷斯（参议院议长，英文维基作1830年10月24日—11月6日）不足一个月，不录'),
        ('R017370', 1830, 1834, F, CT, PRES, '6 November 1830 – 24 October 1834', 'first constitutional president (first time)', '首位宪政总统（第一次）'),
        ('R017371', 1834, 1835, T, CT, PRES, '24 October 1834 – 1 March 1835', 'president of the Senate exercising the executive power', '参议院议长行使行政权'),
        ('R017372', 1835, 1838, F, CT, PRES, '1 March 1835 – 24 October 1838', 'resigned under Rivera\'s rising', '于里韦拉起事下辞职'),
        ('R017373', 1838, 1839, T, PB, PRES, '24 October 1838 – 1 March 1839', 'president of the Senate exercising the executive power (enwiki); WorldStatesmen '
         'has him acting 24 October – 11 November 1838 and 1–25 March 1839, with Rivera as General in Chief between', '参议院议长行使行政权（英文维基）；WorldStatesmen作其代理'
         '1838年10月24日—11月11日与1839年3月1—25日，其间由里韦拉以总司令身份掌权'),
        ('R017374', 1839, 1843, F, CT, PRES, '1/25 March 1839 – 1 March 1843', 'second time (General in Chief of the Constitutional Army from 11 November 1838, '
         'WorldStatesmen)', '第二次（WorldStatesmen作1838年11月11日起任护宪军总司令）'),
        ('R017375', 1843, 1851, F, DP, PRES, '16 February 1843 – 8 October 1851', 'self-proclaimed president of the Government of the Cerrito, besieging '
         'Montevideo with Rosas\'s backing, a rival to R017376 (WorldStatesmen "in dissidence"; D14 a)', '自立之塞里托政府总统，在罗萨斯支持下围困蒙得维的亚，与R017376对立'
         '（WorldStatesmen作“异议中”；D14 a）'),
        ('R017376', 1843, 1852, T, CT, PRES, '1 March 1843 – 15/16 February 1852', 'president of the Senate exercising the executive power: the Government of '
         'the Defence in Montevideo (D14 a); Berro (16 February – 1 March 1852) ' + U1, '参议院议长行使行政权：蒙得维的亚之防卫政府（D14 a）；贝罗（1852年2月16日—3月1日）不足一个月，不录'),
        ('R017377', 1852, 1853, F, CT, PRES, '1 March 1852 – 24/25 September 1853', 'deposed by a coup', '为政变推翻'),
        ('R017378', 1853, 1853, F, CT, TRI, '25 September – 22 October 1853', 'member of the Provisional Government with Rivera and Flores; died in office',
         '与里韦拉、弗洛雷斯同为临时政府成员；在任去世'),
        ('R017379', 1853, 1854, F, CT, TRI, '25 September 1853 – 13 January 1854', 'member of the Provisional Government; died on his way to Montevideo',
         '临时政府成员；赴蒙得维的亚途中去世'),
        ('R017380', 1853, 1855, F, CT, PRES, '25 September 1853 – 10 September 1855', 'member of the Provisional Government, president from 12 March 1854; resigned; '
         'Lamas in dissidence (29 August – 11 September 1855) ' + U1, '临时政府成员，1854年3月12日起任总统；辞职；拉马斯之异议政府（1855年8月29日—9月11日）不足一个月，不录'),
        ('R017381', 1855, 1856, T, CT, PRES, '10 September 1855 – 15 February 1856', 'president of the Senate exercising the executive power; Plá (15 February – 1 '
         'March 1856) ' + U1, '参议院议长行使行政权；普拉（1856年2月15日—3月1日）不足一个月，不录'),
        ('R017382', 1856, 1860, F, CT, PRES, '1 March 1856 – 1 March 1860', '', ''),
        ('R017383', 1860, 1864, F, CT, PRES, '1 March 1860 – 1 March 1864', '', ''),
        ('R017384', 1864, 1865, T, CT, PRES, '1 March 1864 – 15 February 1865', 'president of the Senate exercising the executive power; resigned under the '
         'Brazilian invasion; Villalba (15–20 February 1865) ' + U1, '参议院议长行使行政权；于巴西入侵下辞职；比利亚尔瓦（1865年2月15—20日）不足一个月，不录'),
        ('R017385', 1865, 1868, F, CT, PGOV, '20 February 1865 – 15 February 1868', 'de facto after the Brazilian invasion; murdered four days after resigning; '
         'Varela (15 February – 1 March 1868) ' + U1, '巴西入侵后之事实统治者；辞职四日后遇害；巴雷拉（1868年2月15日—3月1日）不足一个月，不录'),
        ('R017386', 1868, 1872, F, CT, PRES, '1 March 1868 – 1 March 1872', '', ''),
        ('R017387', 1872, 1873, T, CT, PRES, '1 March 1872 – 14 February/1 March 1873', 'president of the Senate exercising the executive power', '参议院议长行使行政权'),
        ('R017388', 1873, 1875, F, CT, PRES, '1 March 1873 – 15/22 January 1875', 'deposed by the mutiny of January 1875', '为1875年1月兵变推翻'),
        ('R017389', 1875, 1876, F, CT, PRES, '22 January 1875 – 10 March 1876', 'named after the mutiny (provisional governor 15–22 January 1875, WorldStatesmen); '
         'ousted by Latorre', '兵变后受任（WorldStatesmen作1875年1月15—22日为临时总督）；为拉托雷逐出'),
        ('R017390', 1876, 1880, F, CT, PRES, '10 March 1876 – 15 March 1880', 'provisional governor to 1 March 1879, then elected by the General Assembly; resigned '
         '(D15 a)', '至1879年3月1日为临时总督，其后由大会选出；辞职（D15 a）'),
        ('R017391', 1880, 1882, F, CT, PRES, '15 March 1880 – 1 March 1882', 'acting for Latorre from 2 January 1880 (WorldStatesmen); Flangini (28 February – 1 '
         'March 1882) not entered', '1880年1月2日起代拉托雷（WorldStatesmen）；弗兰希尼（1882年2月28日—3月1日）不录'),
        ('R017392', 1882, 1886, F, CT, PRES, '1 March 1882 – 1 March 1886', 'first time', '第一次'),
        ('R017393', 1886, 1886, F, CT, PRES, '1 March – 24 May 1886', 'second time; resigned', '第二次；辞职'),
        ('R017394', 1886, 1886, T, CT, PRES, '24 May – 18 November 1886', 'president of the Senate exercising the executive power; resigned after the Quebracho '
         'rising and an attempt on his life', '参议院议长行使行政权；克夫拉乔起事与遇刺未遂后辞职'),
        ('R017395', 1886, 1890, F, CT, PRES, '18 November 1886 – 1 March 1890', 'general, elected by the General Assembly; led the transition to civilian rule',
         '将军，由大会选出；主导向文人统治之过渡'),
        ('R017396', 1890, 1894, F, CT, PRES, '1 March 1890 – 1 March 1894', 'Stewart (1–21 March 1894) ' + U1, '斯图尔特（1894年3月1—21日）不足一个月，不录'),
        ('R017397', 1894, 1897, F, CT, PRES, '21 March 1894 – 25 August 1897', 'murdered', '遇刺'),
        ('R017398', 1897, 1899, T, CT, PRES, '25 August 1897 – 15 February 1899', 'president of the Senate exercising the executive power, de facto after his '
         'self-coup of 10 February 1898; Batlle (15 February – 1 March 1899) ' + U1, '参议院议长行使行政权，1898年2月10日自我政变后为事实统治者；巴特列（1899年2月15日—3月1日）'
         '不足一个月，不录'),
        ('R017399', 1899, 1903, F, CT, PRES, '1 March 1899 – 1 March 1903', 'elected by the General Assembly', '由大会选出'),
        ('R017400', 1903, 1907, F, CT, PRES, '1 March 1903 – 1 March 1907', 'first term', '首任'),
        ('R017401', 1907, 1911, F, CT, PRES, '1 March 1907 – 1 March 1911', '', ''),
        ('R017402', 1911, 1915, F, CT, PRES, '1 March 1911 – 1 March 1915', 'second term', '第二任'),
        ('R017403', 1915, 1919, F, CT, PRES, '1 March 1915 – 1 March 1919', '', ''),
        ('R017404', 1919, 1923, F, CT, PRES, '1 March 1919 – 1 March 1923', 'beside the National Council of Administration (presidents Viera and Batlle), not '
         'entered (D16 a)', '与全国行政委员会并立（主席比埃拉与巴特列），后者不录（D16 a）'),
        ('R017405', 1923, 1927, F, CT, PRES, '1 March 1923 – 1 March 1927', 'the first popularly elected president; the council\'s presidents Sosa and Herrera not '
         'entered (D16 a)', '首位民选总统；委员会主席索萨与埃雷拉不录（D16 a）'),
        ('R017406', 1927, 1931, F, CT, PRES, '1 March 1927 – 1 March 1931', 'the council\'s presidents Batlle, Caviglia and Brum not entered (D16 a)',
         '委员会主席巴特列、卡维利亚与布鲁姆不录（D16 a）'),
        ('R017407', 1931, 1938, F, CT, PRES, '1 March 1931 – 19 June 1938', 'de facto after his self-coup of 31 March 1933, provisional president elected by '
         'the convention of 1934 (D17 a)', '1933年3月31日自我政变后为事实统治者，由1934年制宪会议选为临时总统（D17 a）'),
        ('R017408', 1938, 1943, F, CT, PRES, '19 June 1938 – 1 March 1943', 'elected; de facto after his coup of 21 February 1942 (D17 a)', '当选；1942年2月21日政变后为事实统治者（D17 a）'),
        ('R017409', 1943, 1947, F, CT, PRES, '1 March 1943 – 1 March 1947', '', ''),
        ('R017410', 1947, 1947, F, CT, PRES, '1 March – 2 August 1947', 'died in office', '在任去世'),
        ('R017411', 1947, 1951, F, CT, PRES, '2 August 1947 – 1 March 1951', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R017412', 1951, 1952, F, CT, PRES, '1 March 1951 – 1 March 1952', 'the last president before the National Council of Government', '全国政府委员会以前之末任总统'),
        ('R017413', 1952, 1955, F, CT, NCG, '1 March 1952 – 1 March 1955', 'presided over the first council for the rest of the term; the council\'s presidents are entered as heads of state, as in the '
         'legacy rows', '于余下任期主持首届委员会；委员会主席作为国家元首录入，同既有行'),
        ('R017414', 1955, 1956, F, CT, NCG, '1 March 1955 – 1 March 1956', 'rotating presidency', '轮值主席'),
        ('R017415', 1956, 1957, F, CT, NCG, '1 March 1956 – 1 March 1957', 'rotating presidency', '轮值主席'),
        ('R017416', 1957, 1958, F, CT, NCG, '1 March 1957 – 1 March 1958', 'rotating presidency', '轮值主席'),
        ('R017417', 1958, 1959, F, CT, NCG, '1 March 1958 – 1 March 1959', 'rotating presidency', '轮值主席'),
        ('R017418', 1959, 1960, F, CT, NCG, '1 March 1959 – 1 March 1960', 'rotating presidency; the first Blanco majority since 1865', '轮值主席；1865年以来首次白党多数'),
        ('R017419', 1960, 1961, F, CT, NCG, '1 March 1960 – 1 March 1961', 'rotating presidency', '轮值主席'),
        ('R017420', 1961, 1962, F, CT, NCG, '1 March 1961 – 1 March 1962', 'rotating presidency', '轮值主席'),
        ('R017421', 1962, 1963, F, CT, NCG, '1 March 1962 – 1 March 1963', 'rotating presidency', '轮值主席'),
        ('R017422', 1963, 1964, F, CT, NCG, '1 March 1963 – 1 March 1964', 'rotating presidency', '轮值主席'),
        ('R017423', 1964, 1965, F, CT, NCG, '1 March 1964 – 7 February 1965', 'rotating presidency; died in office', '轮值主席；在任去世'),
        ('R017424', 1965, 1966, F, CT, NCG, '7 February 1965 – 1 March 1966', 'rotating presidency', '轮值主席'),
        ('R017425', 1966, 1967, F, CT, NCG, '1 March 1966 – 1 March 1967', 'the last president of the council', '委员会末任主席'),
        ('R017426', 1967, 1967, F, CT, PRES, '1 March – 6 December 1967', 'died in office', '在任去世'),
        ('R017427', 1967, 1972, F, CT, PRES, '6 December 1967 – 1 March 1972', 'vice-president, constitutional successor', '副总统，依宪法继任'),
        ('R017428', 1972, 1976, F, CT, PRES, '1 March 1972 – 12 June 1976', 'elected; dissolved parliament on 27 June 1973 and ruled with the military until '
         'they removed him (D18 a)', '当选；1973年6月27日解散议会，与军方共治至被其撤换（D18 a）'),
        ('R017429', 1976, 1976, F, CT, PRES, '12 June – 1 September 1976', 'named by the military (D18 a)', '由军方任命（D18 a）'),
        ('R017430', 1976, 1981, F, CT, PRES, '1 September 1976 – 1 September 1981', 'named by the Council of the Nation for five years (D18 a)', '由国家委员会任命，任期五年（D18 a）'),
        ('R017431', 1981, 1985, F, CT, PRES, '1 September 1981 – 12 February 1985', 'general, named by the military (D18 a); Addiego (12 February – 1 March 1985) '
         + U1, '将军，由军方任命（D18 a）；阿迪耶戈（1985年2月12日—3月1日）不足一个月，不录'),
        ('R017432', 1985, 1990, F, CT, PRES, '1 March 1985 – 1 March 1990', 'first time', '第一次'),
        ('R017433', 1990, 1995, F, CT, PRES, '1 March 1990 – 1 March 1995', '', ''),
        ('R017434', 1995, 2000, F, CT, PRES, '1 March 1995 – 1 March 2000', 'second time', '第二次'),
        ('R017435', 2000, 2005, F, CT, PRES, '1 March 2000 – 1 March 2005', '', ''),
        ('R017436', 2005, 2010, F, CT, PRES, '1 March 2005 – 1 March 2010', 'first time', '第一次'),
        ('R017437', 2010, 2015, F, CT, PRES, '1 March 2010 – 1 March 2015', '', ''),
        ('R017438', 2015, 2020, F, CT, PRES, '1 March 2015 – 1 March 2020', 'second time', '第二次'),
        ('R017439', 2020, 2025, F, CT, PRES, '1 March 2020 – 1 March 2025', '', ''),
        ('R017440', 2025, '', F, CT, PRES, '1 March 2025', 'elected in the run-off of 24 November 2024; in office in November 2026 (search, 2026-12-01)',
         '于2024年11月24日决选当选；2026年11月在任（检索，2026-12-01）')]:
    chk(URY, rid, s, e, act, cert, title, dr, xen, xzh)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows (split at Bolivia's gap, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    sp = XA if str(s) in ('1825', '1839', '1813', '1828') else ''
    ep = XA if str(e) == '1836' else ''
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
def AB(attr, val, role, s, e, nen, nzh, cert=PB):
    """Bolivia: one row per span when the range crosses the gap 1836–1839."""
    s, e = int(s), (int(e) if e != '' else None)
    if s < 1836 and (e is None or e > 1839):
        A(BOL, attr, val, role, s, 1836, nen, nzh, cert)
        A(BOL, attr, val, role, 1839, '' if e is None else e, nen, nzh, cert)
    else:
        A(BOL, attr, val, role, s, '' if e is None else e, nen, nzh, cert)
for pid_, s0 in ((PRY, 1813), (URY, 1828)):
    A(pid_, 'language', 'lang.spanish', 'official', s0, '', 'Spanish, the language of government', '西班牙语，政府之语言', CT)
AB('language', 'lang.spanish', 'official', 1825, '', 'Spanish, the language of government', '西班牙语，政府之语言', CT)
for lg, en_, zh_ in (('lang.quechuan', 'Quechua', '克丘亚语'), ('lang.aymara', 'Aymara', '艾马拉语'), ('lang.guarani', 'Guaraní', '瓜拉尼语')):
    AB('language', lg, 'official', 2009, '', f'{en_}, one of the official languages of the constitution of 2009 (Spanish, Quechua and Aymara were the official '
       'languages before it, enwiki "Demographics of Bolivia")', f'{zh_}，2009年宪法所列官方语言之一（此前西班牙语、克丘亚语与艾马拉语为官方语言，英文维基“Demographics of Bolivia”）', CT)
A(PRY, 'language', 'lang.guarani', 'official', 1992, '', 'Guaraní, co-official with Spanish under the constitution of 1992 and spoken by most Paraguayans',
  '瓜拉尼语，依1992年宪法与西班牙语同为官方语言，为多数巴拉圭人所使用', CT)
AB('religion', 'rel.catholicism', 'official', 1825, 2009, 'Catholicism, the religion of the state under the constitutions to 2009', '天主教，至2009年诸宪法所定之国家宗教', CT)
AB('religion', 'rel.catholicism', 'majority', 2009, '', 'Catholics 78% in the census of 2001 and 65% in 2023 (WorldStatesmen); the constitution of 2009 '
   'makes the state secular', '2001年人口普查天主教徒78%，2023年65%（WorldStatesmen）；2009年宪法规定国家世俗', CT)
AB('religion', 'rel.protestantism', 'minor', 2001, '', 'Protestants, mostly evangelical, 19% in the census of 2001 and 19.6% in 2023', '新教徒，多为福音派，'
   '2001年人口普查19%，2023年19.6%', CT)
A(PRY, 'religion', 'rel.catholicism', 'official', 1813, 1992, 'Catholicism, the religion of the state to the constitution of 1992 (Francia subjected the '
  'Church to the state)', '天主教，至1992年宪法为国家宗教（弗朗西亚使教会从属于国家）', CT)
A(PRY, 'religion', 'rel.catholicism', 'predominant', 1992, '', 'Catholics 89.9% in the census of 2002 and 80.4% in 2023 (WorldStatesmen)', '2002年人口普查天主教徒89.9%，'
  '2023年80.4%（WorldStatesmen）', CT)
A(URY, 'religion', 'rel.catholicism', 'official', 1828, 1919, 'Catholicism, the religion of the state under the constitution of 1830, until the separation of '
  'church and state in the constitution of 1918 (in force 1919)', '天主教，依1830年宪法为国家宗教，至1918年宪法（1919年施行）政教分离', CT)
A(URY, 'religion', 'rel.catholicism', 'majority', 1919, 1990, 'Catholics the majority after the separation, in the most secular country of the Americas '
  '(enwiki "Religion in Uruguay")', '政教分离后天主教徒仍占多数，乌拉圭为美洲最世俗之国家（英文维基“Religion in Uruguay”）', PB)
A(URY, 'religion', 'rel.catholicism', 'major', 1990, '', 'Catholics 45.7% in the INE survey of 2008 and 42% in the Pew survey of 2014', '2008年国家统计局调查'
  '天主教徒45.7%，2014年皮尤调查42%', CT)
A(URY, 'religion', 'rel.protestantism', 'minor', 2000, '', 'Protestants 11% (Latinobarómetro 2010) to 15% (Pew 2014)', '新教徒11%（拉美晴雨表2010年）至15%（皮尤2014年）', PB)
AB('ethnic_group', 'eth.indigena', 'majority', 1825, 2009, 'Indians the majority in the counts of the 19th and 20th centuries (Dalence\'s count of 1845: '
   'Indian communities and the uncounted "población salvaje"; enwiki: Bolivia "inhabited mostly by Mestizo, Quechua and Aymara"); prevalence only (S70 D9)',
   '19与20世纪诸统计中印第安人占多数（达伦塞1845年统计：印第安村社及未计入之“野蛮人口”；英文维基：玻利维亚“主要居民为梅斯蒂索人、克丘亚人与艾马拉人”）；仅为占比（S70 D9）')
AB('ethnic_group', 'eth.mestizo', 'majority', 2009, '', 'Mestizos 68% in the estimate of 2009 (enwiki "Bolivia"; WorldStatesmen); prevalence only',
   '2009年估计梅斯蒂索人68%（英文维基“Bolivia”；WorldStatesmen）；仅为占比')
AB('ethnic_group', 'eth.indigena', 'major', 2009, '', 'Indigenous 20% by "racial classification" but 44% self-identified as members of an Indigenous group, '
   'mostly Quechua or Aymara (2009 estimate); prevalence only', '按“种族分类”原住民20%，而自认属某原住民群体者44%，多为克丘亚人或艾马拉人（2009年估计）；仅为占比')
A(PRY, 'ethnic_group', 'eth.mestizo', 'majority', 1813, '', 'Mestizos of Spanish and Guaraní descent about 75% (enwiki "Demographics of Paraguay"; '
  'WorldStatesmen 85.6% in 2000); prevalence only (S70 D9)', '西班牙与瓜拉尼混血之梅斯蒂索人约75%（英文维基“Demographics of Paraguay”；WorldStatesmen作2000年85.6%）；仅为占比（S70 D9）')
A(URY, 'ethnic_group', 'eth.blanco', 'predominant', 1828, '', 'Almost 88% of sole or partial European descent, the highest share of self-identified whites '
  'in Latin America (enwiki "Demographics of Uruguay"); prevalence only (S70 D9)', '约88%为纯欧洲或部分欧洲血统，拉丁美洲自认白人比例最高（英文维基“Demographics of Uruguay”）；仅为占比（S70 D9）')
AB('capital', 'place.sucre', 'seat', 1825, 1899, 'Chuquisaca (La Plata), renamed Sucre in 1839; the presidents often governed from La Paz or Cochabamba',
   '丘基萨卡（拉普拉塔），1839年改名苏克雷；总统常驻拉巴斯或科恰班巴施政', CT)
AB('capital', 'place.la_paz', 'seat', 1899, '', 'La Paz, the seat of government since the Federal War (WorldStatesmen "de facto since 1898")',
   '拉巴斯，联邦战争以来之政府驻地（WorldStatesmen“1898年起事实上”）', CT)
AB('capital', 'place.sucre', 'official', 1899, '', 'Sucre, the constitutional capital and seat of the judiciary', '苏克雷，宪法首都与司法机关所在地', CT)
A(PRY, 'capital', 'place.asuncion', 'seat', 1813, '', 'Asunción (Luque and Piribebuy in 1868–1869, while the Allies took Asunción)', '亚松森（1868—1869年盟军攻取亚松森期间'
  '迁卢克与皮里贝布伊）', CT)
A(URY, 'capital', 'place.montevideo', 'seat', 1828, '', 'Montevideo (the provisional government sat at Canelones and San José in 1828–1829; Oribe\'s Government '
  'of the Cerrito sat outside the besieged city, 1843–1851)', '蒙得维的亚（临时政府1828—1829年驻卡内洛内斯与圣何塞；奥里韦之塞里托政府1843—1851年驻被围城外）', CT)

d.delete_term('places', 'place.chuquisaca', reason='used only by the legacy capital row of P00989, replaced by place.sucre (Chuquisaca renamed Sucre in 1839; '
              'same coordinates, no Wikidata item)', source=BOW)

def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert)
GT(BOL, [(1825, 1828, 'gov.rep.presidential', PB, 'Bolívar invested with the supreme power, then Sucre elected under the Lifetime Constitution of 1826',
          '玻利瓦尔受最高权力，其后苏克雷依1826年《终身宪法》当选'),
         (1828, 1836, 'gov.rep.presidential', PB, 'Acting heads and Santa Cruz, provisional to 1831 and then elected under the constitution of 1831 (D1 a)',
          '代理元首与圣克鲁斯，1831年前为临时总统，其后依1831年宪法当选（D1 a）'),
         (1839, 1848, 'gov.rep.presidential', PB, 'Velasco and Ballivián, provisional and then elected under the constitutions of 1839 and 1843',
          '贝拉斯科与巴利维安，先临时后依1839年与1843年宪法当选'),
         (1848, 1857, 'gov.personalist', PB, 'Belzu\'s rule, with his dictatorship of 1850–1851, and his son-in-law Córdova (D2 a)', '贝尔苏之统治（含1850—1851年独裁）及其女婿科尔多瓦（D2 a）'),
         (1857, 1861, 'gov.personalist', CT, 'Linares\'s dictatorship', '利纳雷斯之独裁'),
         (1861, 1864, 'gov.rep.presidential', PB, 'Achá, from the junta of 1861, elected under the constitution of 1861', '阿查，出自1861年委员会，依1861年宪法当选'),
         (1864, 1871, 'gov.personalist', CT, 'Melgarejo\'s dictatorship', '梅尔加雷霍之独裁'),
         (1871, 1876, 'gov.rep.presidential', CT, 'Morales, Frías and Ballivián under the constitutions of 1871', '依1871年宪法之莫拉莱斯、弗里亚斯与巴利维安'),
         (1876, 1880, 'gov.personalist', PB, 'Daza\'s rule after his coup, elected by his constituent assembly (1877)', '达萨政变后之统治，由其制宪大会选出（1877年）'),
         (1880, 1930, 'gov.rep.presidential', CT, 'Presidents elected by Congress or by restricted suffrage under the constitution of 1880; the Federal Government '
          'Junta of 1899 (D8 a) and the junta of 1920 noted', '依1880年宪法由国会或有限选举选出之总统；1899年联邦政府委员会（D8 a）与1920年委员会另注'),
         (1930, 1931, 'gov.military', CT, 'The Military Government Junta', '军政府'),
         (1931, 1936, 'gov.rep.presidential', CT, 'Salamanca, elected, and Tejada Sorzano, installed by the army as his constitutional successor',
          '当选之萨拉曼卡，及由军队扶持、依宪法继任之特哈达·索尔萨诺'),
         (1936, 1940, 'gov.military', CT, 'Military socialism: the juntas of Toro and Busch, Busch\'s dictatorship and Quintanilla', '军事社会主义：托罗与布施之军政府，布施之独裁与金蒂利亚'),
         (1940, 1943, 'gov.rep.presidential', CT, 'Peñaranda, elected for the Concordancia', '以“协和”名义当选之佩尼亚兰达'),
         (1943, 1946, 'gov.military', PB, 'Villarroel\'s RADEPA–MNR junta and his presidency by the convention', '比利亚罗埃尔之“祖国理性”—民族主义革命运动委员会及其由国民大会推举之总统任期'),
         (1946, 1951, 'gov.rep.presidential', CT, 'The provisional juntas of 1946–1947, then Hertzog and Urriolagoitía, elected by restricted suffrage',
          '1946—1947年临时委员会，其后为有限选举选出之赫尔佐格与乌里奥拉戈伊蒂亚'),
         (1951, 1952, 'gov.military', CT, 'The Military Junta', '军政府'),
         (1952, 1964, 'gov.auth', PB, 'The MNR\'s revolutionary hegemony: universal suffrage but militias, the opposition repressed and no alternation (D3 a)',
          '民族主义革命运动之革命霸权：普选而有民兵、镇压反对派、无政党轮替（D3 a）'),
         (1964, 1971, 'gov.military', PB, 'The Military Junta, Barrientos\'s elected presidency and Siles Salinas (1966–1969) noted, Ovando and Torres (D4 a)',
          '军政府，巴里恩托斯之民选总统任期与西莱斯·萨利纳斯（1966—1969年）另注，奥万多与托雷斯（D4 a）'),
         (1971, 1978, 'gov.military', CT, 'Banzer\'s government with the armed forces, by decree from 1974', '班塞尔与武装部队之政府，1974年起以法令统治'),
         (1978, 1982, 'gov.military', PB, 'Military presidents and juntas; the civilian interims of Guevara and Gueiler (1979–1980) noted (D5 a)',
          '军人总统与军政府；格瓦拉与盖勒之文人过渡（1979—1980年）另注（D5 a）'),
         (1982, '', 'gov.rep.presidential', CT, 'Presidents elected by the people or, failing a majority, by Congress (to 2009), and constitutional successors '
          '(D6 a)', '由人民选出、无过半数时由国会选出（至2009年）之总统，及宪法继任者（D6 a）')])
GT(PRY, [(1813, 1814, 'gov.rep.directorial', PB, 'Two consuls alternating under the Reglamento de Gobierno', '依《政府条例》轮值之两执政'),
         (1814, 1840, 'gov.personalist', CT, 'Francia\'s dictatorship, perpetual from 1816', '弗朗西亚之独裁，1816年起终身'),
         (1840, 1844, 'gov.provisional', CT, 'The provisional junta, the commandant-general and the consuls named by the congress', '临时委员会、武装总司令与大会任命之执政'),
         (1844, 1870, 'gov.personalist', CT, 'The López presidents, with the powers of the law of 1844', '洛佩斯父子之总统统治，依1844年法律握有大权'),
         (1870, 1936, 'gov.rep.presidential', CT, 'Presidents under the constitution of 1870, with frequent coups and congressional appointees', '依1870年宪法之总统，政变频繁，多由国会任命'),
         (1936, 1940, 'gov.provisional', PB, 'Franco\'s revolutionary government, Paiva\'s provisional presidency and Estigarribia, with his dictatorship of 1940 '
          '(D10 a)', '佛朗哥之革命政府，派瓦之临时总统任期与埃斯蒂加里维亚及其1940年独裁（D10 a）'),
         (1940, 1948, 'gov.military', PB, 'Morínigo\'s rule with the army under the constitution of 1940 (D11 a)', '莫里尼戈依1940年宪法与军队共治（D11 a）'),
         (1948, 1954, 'gov.party', PB, 'The Colorado Party the only legal party (1947–1962, WorldStatesmen) (D12 a)', '红党为唯一合法政党（1947—1962年，WorldStatesmen）（D12 a）'),
         (1954, 1989, 'gov.personalist', CT, 'Stroessner\'s rule through the army and the Colorado Party', '斯特罗斯纳借军队与红党之统治'),
         (1989, '', 'gov.rep.presidential', CT, 'Rodríguez\'s transition and the constitution of 1992: elected presidents and constitutional successors',
          '罗德里格斯之过渡与1992年宪法：民选总统与宪法继任者')])
GT(URY, [(1828, 1830, 'gov.provisional', CT, 'Governors and provisional captains general named by the General Constituent Assembly', '由制宪大会任命之临时总督兼都督'),
         (1830, 1843, 'gov.rep.presidential', CT, 'Presidents elected by the General Assembly under the constitution of 1830', '依1830年宪法由大会选出之总统'),
         (1843, 1852, 'gov.provisional', PB, 'Two rival governments: the Defence in Montevideo and Oribe\'s Cerrito (D14 a)', '两个对立政府：蒙得维的亚之防卫政府与奥里韦之塞里托政府（D14 a）'),
         (1852, 1865, 'gov.rep.presidential', CT, 'Presidents elected by the General Assembly; the triumvirate of 1853–1854 noted', '由大会选出之总统；1853—1854年三人执政另注'),
         (1865, 1868, 'gov.personalist', CT, 'Flores as Provisional Governor', '弗洛雷斯任临时总督'),
         (1868, 1876, 'gov.rep.presidential', CT, 'Presidents elected by the General Assembly', '由大会选出之总统'),
         (1876, 1886, 'gov.military', PB, 'Latorre\'s and Santos\'s militarism (D15 a)', '拉托雷与桑托斯之军人统治（D15 a）'),
         (1886, 1933, 'gov.rep.presidential', CT, 'Civilian presidents; the dual executive with the National Council of Administration under the constitution of '
          '1918 (D16 a)', '文人总统；1918年宪法下与全国行政委员会之双重行政（D16 a）'),
         (1933, 1943, 'gov.auth', PB, 'Terra\'s self-coup and the constitution of 1934, Baldomir and his coup of 1942 (D17 a)', '特拉之自我政变与1934年宪法，巴尔多米尔及其1942年政变（D17 a）'),
         (1943, 1952, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1942', '依1942年宪法之民选总统'),
         (1952, 1967, 'gov.rep.directorial', CT, 'The National Council of Government of nine with a rotating presidency', '九人全国政府委员会，主席轮值'),
         (1967, 1973, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1967', '依1967年宪法之民选总统'),
         (1973, 1985, 'gov.military', CT, 'The civic-military regime: presidents named by the armed forces (D18 a)', '公民—军事政权：由武装部队任命之总统（D18 a）'),
         (1985, '', 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1967 as amended (1996)', '依1967年宪法（1996年修正）之民选总统')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (BOL, 'alternative', 'Bolivian Republic', '玻利维亚共和国', 1826, 1836, 'República Boliviana, the style from 1826 (WorldStatesmen: "Republic of Bolivia" '
         'from 1868, "the old style lingers until 1908")', 'República Boliviana，1826年起之国号（WorldStatesmen：1868年起称“Republic of Bolivia”，“旧称延续至1908年”）'),
        (BOL, 'alternative', 'Bolivian Republic', '玻利维亚共和国', 1839, 1868, 'República Boliviana, to the constitution of 1868', 'República Boliviana，至1868年宪法'),
        (PRY, 'official', 'Republic of Paraguay', '巴拉圭共和国', 1813, '', 'República del Paraguay, proclaimed by the congress of 1813', 'República del Paraguay，1813年大会宣布'),
        (URY, 'alternative', 'State of Montevideo', '蒙得维的亚国', 1828, 1829, 'Estado de Montevideo, "occasionally used as the name of the state, but never formally '
         'approved" (WorldStatesmen)', 'Estado de Montevideo，“偶用作国名，但从未正式批准”（WorldStatesmen）')]:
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
B1 = CL('Bolivia', 1825, 1867, 1815215)
B2 = CL('Bolivia', 1868, 1904, 1575928) + ()
B2 = (B2[0] + ', after the Treaty of Ayacucho with Brazil (1867)', B2[1] + '，阿亚库乔条约（1867年）之后')
B3 = (CL('Bolivia', 1905, 1935, 1328495)[0] + ', after the loss of Acre and the coast', CL('Bolivia', 1905, 1935, 1328495)[1] + '，丧失阿克里与海岸之后')
B4 = (CL('Bolivia', 1936, 2024, 1084419)[0] + ', after the Chaco War (enwiki 1,098,581 km²)', CL('Bolivia', 1936, 2024, 1084419)[1] + '，查科战争之后（英文维基1,098,581平方公里）')
Y1 = CL('Paraguay', 1811, 1864, 321604)
Y2 = (CL('Paraguay', 1877, 1931, 158603)[0] + ': the land east of the Paraguay river; the Chaco claimed but not held', CL('Paraguay', 1877, 1931, 158603)[1] + '：巴拉圭河以东；查科有主张而未控制')
Y3 = (CL('Paraguay', 1936, 2024, 402453)[0] + ' (enwiki 406,752 km²)', CL('Paraguay', 1936, 2024, 402453)[1] + '（英文维基406,752平方公里）')
U0 = (CL('Oriental Republic of Uruguay', 1828, 2024, 180733)[0] + ' (enwiki 176,215 km²)', CL('Oriental Republic of Uruguay', 1828, 2024, 180733)[1] + '（英文维基176,215平方公里）')
CEN = lambda y, n, src: (f'census of {y}, {n} ({src})', f'{y}年人口普查，{n}（{src}）')
IP = lambda y, a, b: (f'interpolated for {y} between the counts of {a} and {b}', f'据{a}年与{b}年统计内插之{y}年数据')
UNB = lambda y, n: (f'UN estimate for {y}, {n} thousand (enwiki "Demographics of Bolivia")', f'联合国{y}年估计{n}千（英文维基“Demographics of Bolivia”）')
UNY = lambda y, n: (f'UN estimate for {y}, {n} thousand (enwiki "Demographics of Paraguay")', f'联合国{y}年估计{n}千（英文维基“Demographics of Paraguay”）')
UNU = lambda y, n: (f'estimate for {y}, {n} (enwiki "Demographics of Uruguay")', f'{y}年估计{n}（英文维基“Demographics of Uruguay”）')
MEAS = {
    BOL: [M(1815.215, 1826, 'gis', PB, *B1, 0.997, 1826, 'estimate', PB, 'the estimate of 1826 from the count of 1796, 997,427 (INE; enwiki)',
            '1826年据1796年统计所作估计997,427（国家统计局；英文维基）'),
          M(1815.215, 1831, 'gis', PB, *B1, 1.089, 1831, 'census', PB, *CEN(1831, '1,088,768', 'INE')),
          M(1815.215, 1845, 'gis', PB, *B1, 1.379, 1845, 'census', PB, *CEN(1845, '1,378,896', 'INE; Jiménez')),
          M(1815.215, 1854, 'gis', PB, *B1, 1.666, 1854, 'census', DP, 'the count of 1854, 1,666,126 (Jiménez; INE gives 2,326,126 with the estimated '
            'uncounted peoples)', '1854年统计1,666,126（希门尼斯；国家统计局含未计入族群之估计作2,326,126）'),
          M(1815.215, 1858, 'gis', PB, *B1, 1.656, 1858, 'estimate', DP, *IP(1858, 1854, 1900)),
          M(1815.215, 1862, 'gis', PB, *B1, 1.647, 1862, 'estimate', DP, *IP(1862, 1854, 1900)),
          M(1815.215, 1866, 'gis', PB, *B1, 1.637, 1866, 'estimate', DP, *IP(1866, 1854, 1900)),
          M(1575.928, 1873, 'gis', PB, *B2, 1.621, 1873, 'estimate', DP, *IP(1873, 1854, 1900)),
          M(1575.928, 1878, 'gis', PB, *B2, 1.609, 1878, 'estimate', DP, 'interpolated for 1878 between the counts of 1854 and 1900 (the count of 1882, '
            '1,097,616, is an undercount)', '据1854年与1900年统计内插之1878年数据（1882年统计1,097,616偏低）'),
          M(1575.928, 1890, 'gis', PB, *B2, 1.581, 1890, 'estimate', DP, *IP(1890, 1854, 1900)),
          M(1328.495, 1910, 'gis', PB, *B3, 1.556, 1900, 'census', PB, *CEN(1900, '1,555,818', 'Jiménez; INE')),
          M(1328.495, 1930, 'gis', PB, *B3, 2.245, 1930, 'estimate', PB, *IP(1930, 1900, 1950)),
          M(1328.495, 1933, 'gis', PB, *B3, 2.314, 1933, 'estimate', PB, *IP(1933, 1900, 1950)),
          M(1084.419, 1938, 'gis', CT, *B4, 2.429, 1938, 'estimate', PB, *IP(1938, 1900, 1950)),
          M(1084.419, 1941, 'gis', CT, *B4, 2.498, 1941, 'estimate', PB, *IP(1941, 1900, 1950)),
          M(1084.419, 1945, 'gis', CT, *B4, 2.589, 1945, 'estimate', PB, *IP(1945, 1900, 1950)),
          M(1084.419, 1950, 'gis', CT, *B4, 2.704, 1950, 'census', CT, *CEN(1950, '2,704,165', 'INE; Jiménez')),
          M(1084.419, 1951, 'gis', CT, *B4, 2.79, 1951, 'estimate', PB, 'interpolated for 1951 between the UN estimates for 1950 (2,714 thousand) and 1955 '
            '(3,100 thousand)', '据联合国1950年（2,714千）与1955年（3,100千）估计内插之1951年数据'),
          M(1084.419, 1960, 'gis', CT, *B4, 3.353, 1960, 'published', PB, *UNB(1960, '3,353')),
          M(1084.419, 1965, 'gis', CT, *B4, 3.751, 1965, 'published', PB, *UNB(1965, '3,751')),
          M(1084.419, 1975, 'gis', CT, *B4, 4.786, 1975, 'published', PB, *UNB(1975, '4,786')),
          M(1084.419, 1980, 'gis', CT, *B4, 5.369, 1980, 'published', PB, *UNB(1980, '5,369')),
          M(1084.419, 1995, 'gis', CT, *B4, 7.635, 1995, 'published', PB, *UNB(1995, '7,635')),
          M(1084.419, 2010, 'gis', CT, *B4, 10.077, 2010, 'published', PB, 'INE estimate for 2010, 10,076,577 (enwiki "Demographics of Bolivia"; the census of '
            '2012 counted 10,059,856)', '国家统计局2010年估计10,076,577（英文维基“Demographics of Bolivia”；2012年人口普查10,059,856）'),
          M(1084.419, 2020, 'gis', CT, *B4, 11.64, 2020, 'published', PB, 'INE estimate for 2020, 11,640,016 (enwiki "Demographics of Bolivia")',
            '国家统计局2020年估计11,640,016（英文维基“Demographics of Bolivia”）')],
    PRY: [M(321.604, 1814, 'gis', PB, *Y1, 0.2, 1814, 'estimate', DP, 'rough estimate: about 200,000, below the 240,000 or so of 1846 (Williams; Telesca)',
            '粗略估计：约200,000，低于1846年之约240,000（威廉斯；特莱斯卡）'),
          M(321.604, 1830, 'gis', PB, *Y1, 0.22, 1830, 'estimate', DP, 'rough estimate between about 200,000 in the 1810s and 240,000 in 1846',
            '介于1810年代约200,000与1846年240,000之间之粗略估计'),
          M(321.604, 1842, 'gis', PB, *Y1, 0.24, 1842, 'estimate', DP, 'rough estimate near the census of 1846', '接近1846年人口普查之粗略估计'),
          M(321.604, 1846, 'gis', PB, *Y1, 0.29, 1846, 'census', DP, 'the census of 1846 as corrected by Whigham and Potthast, 284,302–292,999 (Williams read '
            'about 240,000)', '惠格姆与波塔斯特校正之1846年人口普查，284,302—292,999（威廉斯作约240,000）'),
          M(321.604, 1864, 'gis', PB, *Y1, 0.45, 1864, 'estimate', DP, 'upper estimate before the war, "no superaba los 450.000 habitantes" (Telesca); half or '
            'more died in the war', '战前上限估计，“不超过450,000人”（特莱斯卡）；半数以上死于战争'),
          M(158.603, 1886, 'gis', PB, *Y2, 0.24, 1886, 'census', PB, 'the census of 1886, 239,774 (Última Hora; the census of 1870 counted 116,351)',
            '1886年人口普查239,774（《最后时刻报》；1870年人口普查116,351）'),
          M(158.603, 1920, 'gis', PB, *Y2, 0.9, 1920, 'estimate', DP, *IP(1920, 1886, 1950)),
          M(402.453, 1938, 'gis', CT, *Y3, 1.24, 1938, 'estimate', DP, *IP(1938, 1886, 1950)),
          M(402.453, 1945, 'gis', CT, *Y3, 1.38, 1945, 'estimate', DP, *IP(1945, 1886, 1950)),
          M(402.453, 1950, 'gis', CT, *Y3, 1.473, 1950, 'published', PB, *UNY(1950, '1,473')),
          M(402.453, 1970, 'gis', CT, *Y3, 2.483, 1970, 'published', PB, *UNY(1970, '2,483')),
          M(402.453, 2022, 'gis', CT, *Y3, 6.11, 2022, 'census', CT, *CEN(2022, '6,109,944', 'enwiki "Paraguay"'))],
    URY: [M(180.733, 1829, 'gis', CT, *U0, 0.074, 1829, 'estimate', PB, 'about 74,000 in 1829 (EIAL)', '1829年约74,000（EIAL）'),
          M(180.733, 1836, 'gis', CT, *U0, 0.09, 1836, 'estimate', DP, *IP(1836, 1829, 1852)),
          M(180.733, 1852, 'gis', CT, *U0, 0.132, 1852, 'census', PB, *CEN(1852, '131,969', 'enwiki "Demographics of Uruguay"')),
          M(180.733, 1860, 'gis', CT, *U0, 0.223, 1860, 'census', PB, *CEN(1860, '223,238', 'enwiki "Demographics of Uruguay"')),
          M(180.733, 1866, 'gis', CT, *U0, 0.3, 1866, 'estimate', PB, *IP(1866, 1860, 1881)),
          M(180.733, 1872, 'gis', CT, *U0, 0.375, 1872, 'estimate', PB, *IP(1872, 1860, 1881)),
          M(180.733, 1881, 'gis', CT, *U0, 0.488, 1881, 'published', PB, *UNU(1881, '487,700')),
          M(180.733, 1890, 'gis', CT, *U0, 0.689, 1890, 'published', PB, *UNU(1890, '689,100')),
          M(180.733, 1908, 'gis', CT, *U0, 1.043, 1908, 'census', CT, *CEN(1908, '1,042,686', 'enwiki; Statesman\'s Year-Book 1921')),
          M(180.733, 1938, 'gis', CT, *U0, 2.108, 1938, 'published', PB, *UNU(1938, '2,108,000')),
          M(180.733, 1947, 'gis', CT, *U0, 2.317, 1947, 'published', PB, *UNU(1947, '2,317,000')),
          M(180.733, 1963, 'gis', CT, *U0, 2.596, 1963, 'census', CT, *CEN(1963, '2,595,510', 'enwiki "Demographics of Uruguay"')),
          M(180.733, 1970, 'gis', CT, *U0, 2.81, 1970, 'published', PB, 'UN estimate for 1970, 2,810,000 (enwiki "Demographics of Uruguay")',
            '联合国1970年估计2,810,000（英文维基“Demographics of Uruguay”）'),
          M(180.733, 1975, 'gis', CT, *U0, 2.788, 1975, 'census', CT, *CEN(1975, '2,788,429', 'enwiki "Demographics of Uruguay"')),
          M(180.733, 2023, 'gis', CT, *U0, 3.444, 2023, 'census', CT, *CEN(2023, '3,444,263', 'enwiki "Demographics of Uruguay"'))]}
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
SB, SY, SU = SRC[BOL], SRC[PRY], SRC[URY]
# existing events linked
d.link_event('E07811', BOL, 'party', ST_, source=SB)          # Yungay: the confederation breaks up and Bolivia resumes (span 2)
d.link_event('E07810', BOL, 'party', '', source=SB)           # War of the Confederation
d.link_event('E07702', PRY, 'party', PH_, source=SY)          # Paraguayan War (1864–1870): the phase of 1862 lies outside; marks only phases inside
d.link_event('E07702', URY, 'party', PH_, source=SU)          # Uruguay 1865 phase
d.link_event('E07693', URY, 'party', ST_, source=SU)          # Cisplatine War ends with Uruguay's independence (1828)
# Bolivia
ev('Bolivian War of Independence', '玻利维亚独立战争', 'evt.war', 1809, 1825, [(BOL, 'party', ST_), (CAS, 'party', '')],
   'From the juntas of Chuquisaca and La Paz (1809) through the republiquetas of the guerrillas to Sucre\'s campaign and the death of Olañeta at Tumusla (April '
   '1825).', '自丘基萨卡与拉巴斯洪他（1809年）经游击队之“小共和国”，至苏克雷之战役与奥拉涅塔死于图穆斯拉（1825年4月）。', SB, wikidata='Q68475')
ev('Bolivian Declaration of Independence', '玻利维亚独立宣言', 'evt.independence', 1825, 1825, [(BOL, 'party', ST_), (CAS, 'affected', '')],
   'The assembly of the provinces of Upper Peru declared independence at Chuquisaca on 6 August 1825 and named the state after Bolívar (11 August).',
   '上秘鲁诸省议会于1825年8月6日在丘基萨卡宣布独立，并以玻利瓦尔之名命名国家（8月11日）。', SB, wikidata='Q2918225')
ev('Bolivian Constitution of 1826', '1826年玻利维亚宪法', 'evt.constitution', 1826, 1826, [(BOL, 'party', '')],
   'Bolívar\'s Lifetime Constitution, with a president for life, adopted by the constituent congress in November 1826; Sucre took office under it.',
   '玻利瓦尔之《终身宪法》设终身总统，1826年11月由制宪国会通过；苏克雷依此就职。', SB, wikidata='Q73069935')
ev('Peruvian–Bolivian War of 1828', '1828年秘鲁—玻利维亚战争', 'evt.invasion', 1828, 1828, [(BOL, 'party', PH_), (PE1, 'party', '')],
   'After the Chuquisaca mutiny wounded Sucre (18 April 1828), Gamarra\'s Peruvian army invaded and the Treaty of Piquiza (6 July) required the Colombian '
   'troops and Sucre to leave.', '丘基萨卡兵变伤及苏克雷（1828年4月18日）后，加马拉之秘鲁军入侵，皮基萨条约（7月6日）要求哥伦比亚军与苏克雷撤离。', SB, wikidata='Q5816677')
ev('Belzu\'s revolution of 1848', '1848年贝尔苏革命', 'evt.coup', 1848, 1848, [(BOL, 'party', PH_)],
   'Belzu rose against Velasco and defeated him at Yamparáez (6 December 1848), beginning his seven years of populist rule.', '贝尔苏起兵反对贝拉斯科，于亚姆帕拉埃斯击败之'
   '（1848年12月6日），开始其七年之民粹统治。', SB)
ev('Linares\'s revolution of 1857', '1857年利纳雷斯革命', 'evt.coup', 1857, 1857, [(BOL, 'party', PH_)],
   'Linares rose against Córdova on 9 September 1857 and took La Paz on 21 October.', '利纳雷斯于1857年9月9日起兵反对科尔多瓦，10月21日攻取拉巴斯。', SB)
ev('Overthrow of Linares', '利纳雷斯被推翻', 'evt.coup', 1861, 1861, [(BOL, 'party', PH_)],
   'Linares\'s ministers Achá, Fernández and Sánchez deposed him on 14 January 1861 and ruled as a junta until the assembly elected Achá (May 1861).',
   '利纳雷斯之部长阿查、费尔南德斯与桑切斯于1861年1月14日将其废黜，以委员会执政至议会选出阿查（1861年5月）。', SB)
ev('Melgarejo\'s coup', '梅尔加雷霍政变', 'evt.coup', 1864, 1864, [(BOL, 'party', PH_)],
   'General Mariano Melgarejo overthrew Achá on 28 December 1864.', '马里亚诺·梅尔加雷霍将军于1864年12月28日推翻阿查。', SB)
ev('Treaty of Ayacucho (1867)', '阿亚库乔条约（1867年）', 'evt.treaty', 1867, 1867, [(BOL, 'party', ''), (BRE, 'party', '')],
   'Melgarejo\'s treaty with Brazil (27 March 1867) fixed the Amazonian border and gave Brazil lands Bolivia had claimed, while granting Bolivia the Acre.',
   '梅尔加雷霍与巴西之条约（1867年3月27日）划定亚马孙边界，将玻利维亚所主张之土地让与巴西，阿克里归玻利维亚。', SB, wikidata='Q951212')
ev('Fall of Melgarejo', '梅尔加雷霍倒台', 'evt.revolt', 1870, 1871, [(BOL, 'party', PH_)],
   'The rising led by Agustín Morales took La Paz on 15 January 1871 and Melgarejo fled to Peru.', '阿古斯丁·莫拉莱斯领导之起事于1871年1月15日攻取拉巴斯，梅尔加雷霍逃往秘鲁。', SB)
ev('Daza\'s coup', '达萨政变', 'evt.coup', 1876, 1876, [(BOL, 'party', PH_)], 'General Hilarión Daza overthrew Frías on 4 May 1876.',
   '伊拉里翁·达萨将军于1876年5月4日推翻弗里亚斯。', SB)
ev('Deposition of Daza', '达萨被废', 'evt.coup', 1879, 1880, [(BOL, 'party', PH_)],
   'After the retreat from Camarones the army deposed Daza at Tacna and La Paz (27–28 December 1879); the junta named Campero president (January 1880) and the '
   'National Convention adopted the constitution of 1880.', '自卡马罗内斯撤退后，军队于塔克纳与拉巴斯废黜达萨（1879年12月27—28日）；委员会任命坎佩罗为总统（1880年1月），国民大会通过1880年宪法。', SB)
ev('Battle of Kuruyuki', '库鲁尤基之战', 'evt.battle', 1892, 1892, [(BOL, 'party', '')],
   'Bolivian troops and militia crushed the Chiriguano rising of Apiaguaiki Tumpa near Cuevo on 28 January 1892, ending four centuries of Chiriguano '
   'resistance (X1544).', '玻利维亚军队与民兵于1892年1月28日在奎沃附近镇压阿皮亚瓜伊基·通帕之奇里瓜诺起事，结束奇里瓜诺人四百年之抵抗（X1544）。', X2(SB, TSW), wikidata='Q28220719')
ev('Bolivian Civil War (1898–1899)', '玻利维亚内战（1898—1899年）', 'evt.civil_war', 1898, 1899, [(BOL, 'party', PH_)],
   'The Federal War between the Conservative government in Sucre and the Liberals of La Paz with Aymara allies under Zárate Willka; the Federal Government Junta '
   'took power (12 April 1899) and La Paz became the seat of government.', '苏克雷保守派政府与拉巴斯自由派及萨拉特·维尔卡率领之艾马拉盟友间之联邦战争；联邦政府委员会掌权（1899年4月12日），拉巴斯成为政府驻地。',
   SB, wikidata='Q5887712')
ev('Acre War', '阿克里战争', 'evt.war', 1899, 1903, [(BOL, 'party', ''), (BRR, 'party', '')],
   'Brazilian rubber tappers of the Acre rose against Bolivian rule (from 1899); Brazil intervened and Bolivia gave up the territory.', '阿克里之巴西割胶工人起而反对玻利维亚统治（1899年起）；巴西干预，玻利维亚放弃该地。',
   SB, wikidata='Q2606574')
ev('Treaty of Petrópolis', '彼得罗波利斯条约', 'evt.treaty', 1903, 1903, [(BOL, 'party', ''), (BRR, 'party', '')],
   'Bolivia ceded the Acre to Brazil for two million pounds and a railway around the Madeira rapids (17 November 1903).', '玻利维亚以二百万英镑与绕过马德拉河急流之铁路为代价，将阿克里割让巴西（1903年11月17日）。',
   SB, wikidata='Q1122547')
ev('Treaty of Peace and Friendship (1904)', '1904年和平友好条约', 'evt.treaty', 1904, 1904, [(BOL, 'party', ''), (CHL, 'party', '')],
   'Bolivia recognised Chile\'s sovereignty over the Litoral in exchange for the Arica–La Paz railway and free transit (20 October 1904).', '玻利维亚承认智利对沿海省之主权，'
   '换取阿里卡—拉巴斯铁路与自由过境（1904年10月20日）。', SB, wikidata='Q473661')
ev('Republican coup of 1920', '1920年共和派政变', 'evt.coup', 1920, 1920, [(BOL, 'party', '')],
   'The Republican Party overthrew Gutiérrez Guerra on 12 July 1920; a junta governed until the convention elected Saavedra (January 1921).',
   '共和党于1920年7月12日推翻古铁雷斯·格拉；委员会执政至国民大会选出萨韦德拉（1921年1月）。', SB)
ev('Revolution of 1930 in Bolivia', '1930年玻利维亚革命', 'evt.coup', 1930, 1930, [(BOL, 'party', PH_)],
   'Students and the army rose against Siles\'s attempt to extend his rule (June 1930); a Military Government Junta under Blanco Galindo took over (28 June).',
   '学生与军队起而反对西莱斯延长统治之企图（1930年6月）；布兰科·加林多领导之军政府接管（6月28日）。', SB)
ev('Bolivian general election of 1931', '1931年玻利维亚大选', 'evt.election', 1931, 1931, [(BOL, 'party', PH_)],
   'The junta held the election of January 1931 with a referendum on constitutional reforms; Daniel Salamanca, the Genuine Republican, took office on 5 March.',
   '军政府于1931年1月举行选举并就宪法改革举行公投；真正共和党之达尼埃尔·萨拉曼卡于3月5日就职。', SB)
ev('Chaco War', '查科战争', 'evt.war', 1932, 1935, [(BOL, 'party', ''), (PRY, 'party', '')],
   'War over the Chaco Boreal between Bolivia and Paraguay (June 1932 – June 1935); Paraguay won and the peace treaty of 21 July 1938 gave it most of the Chaco.',
   '玻利维亚与巴拉圭争夺北查科之战争（1932年6月—1935年6月）；巴拉圭获胜，1938年7月21日和约使其得到查科大部。', X2(SB, SY), wikidata='Q223126')
ev('1936 Bolivian coup d\'état', '1936年玻利维亚政变', 'evt.coup', 1936, 1936, [(BOL, 'party', PH_)],
   'After a general strike, Busch and the army overthrew Tejada Sorzano on 17 May 1936 and opened the period of military socialism under Toro.', '大罢工之后，布施与军队于1936年5月17日推翻特哈达·索尔萨诺，开启托罗领导之军事社会主义时期。',
   SB, wikidata='Q75720321')
ev('Election of Peñaranda', '佩尼亚兰达当选', 'evt.election', 1940, 1940, [(BOL, 'party', PH_)],
   'General Enrique Peñaranda, candidate of the Concordancia of the traditional parties, was elected in March 1940 and took office on 15 April.',
   '传统政党“协和”之候选人恩里克·佩尼亚兰达将军于1940年3月当选，4月15日就职。', SB)
ev('Government Junta of Bolivia (1943–1944)', '玻利维亚政府委员会（1943—1944年）', 'evt.coup', 1943, 1944, [(BOL, 'party', PH_)],
   'The RADEPA officers and the MNR overthrew Peñaranda on 20 December 1943 and ruled as a junta under Villarroel until 5 April 1944.', '“祖国理性”军官与民族主义革命运动于1943年12月20日推翻佩尼亚兰达，'
   '以比利亚罗埃尔为首之委员会执政至1944年4月5日。', SB, wikidata='Q106610850')
ev('1946 La Paz riots', '1946年拉巴斯暴动', 'evt.revolt', 1946, 1946, [(BOL, 'party', PH_)],
   'Teachers, students and workers rose in La Paz and lynched Villarroel on 21 July 1946; a junta of judges under Guillén and Monje took over.',
   '教师、学生与工人于拉巴斯起事，1946年7月21日私刑处死比利亚罗埃尔；吉连与蒙赫领导之法官委员会接管。', SB, wikidata='Q107304913')
ev('Mamertazo', '马梅尔塔索', 'evt.coup', 1951, 1951, [(BOL, 'party', PH_)],
   'To keep the MNR\'s winner Paz Estenssoro out, Urriolagoitía handed power to the army (16 May 1951) and a Military Junta under Hugo Ballivián annulled the '
   'election.', '为阻止民族主义革命运动之胜选者帕斯·埃斯登索罗上台，乌里奥拉戈伊蒂亚将权力交给军队（1951年5月16日），雨果·巴利维安领导之军政府宣布选举无效。', SB)
ev('Bolivian National Revolution', '玻利维亚国民革命', 'evt.revolution', 1952, 1952, [(BOL, 'party', PH_)],
   'The MNR, the miners and the police defeated the army in La Paz (9–11 April 1952) and brought Paz Estenssoro to power: universal suffrage, the '
   'nationalisation of the mines and the agrarian reform followed.', '民族主义革命运动、矿工与警察于拉巴斯击败军队（1952年4月9—11日），使帕斯·埃斯登索罗掌权：继以普选权、矿山国有化与土地改革。',
   SB, wikidata='Q4414118')
ev('1964 Bolivian coup d\'état', '1964年玻利维亚政变', 'evt.coup', 1964, 1964, [(BOL, 'party', PH_)],
   'Vice-president René Barrientos and General Ovando overthrew Paz Estenssoro on 4 November 1964, beginning eighteen years of mostly military rule.',
   '副总统雷内·巴里恩托斯与奥万多将军于1964年11月4日推翻帕斯·埃斯登索罗，开启十八年以军人为主之统治。', SB, wikidata='Q28454110')
ev('Ñancahuazú Guerrilla', '尼扬卡瓦苏游击战', 'evt.revolt', 1966, 1967, [(BOL, 'party', '')],
   'Che Guevara\'s National Liberation Army fought in south-eastern Bolivia from November 1966 until his capture and execution at La Higuera (October 1967).',
   '切·格瓦拉之民族解放军自1966年11月在玻利维亚东南部作战，至其于拉伊格拉被俘处决（1967年10月）。', SB, wikidata='Q1322079')
ev('1971 Bolivian coup d\'état', '1971年玻利维亚政变', 'evt.coup', 1971, 1971, [(BOL, 'party', PH_)],
   'Colonel Hugo Banzer, backed by the MNR and the Falange, overthrew Torres after fighting in Santa Cruz and La Paz (19–22 August 1971).', '雨果·班塞尔上校在民族主义革命运动与长枪党支持下，'
   '经圣克鲁斯与拉巴斯战斗推翻托雷斯（1971年8月19—22日）。', SB, wikidata='Q116880048')
ev('July 1978 Bolivian coup d\'état', '1978年7月玻利维亚政变', 'evt.coup', 1978, 1978, [(BOL, 'party', PH_)],
   'After the fraudulent election of July 1978 was annulled, General Juan Pereda took power (21 July 1978).', '1978年7月舞弊选举作废后，胡安·佩雷达将军掌权（1978年7月21日）。',
   SB, wikidata='Q129259431')
ev('García Meza\'s coup', '加西亚·梅萨政变', 'evt.coup', 1980, 1980, [(BOL, 'party', '')],
   'General Luis García Meza overthrew Lidia Gueiler on 17 July 1980 to stop the inauguration of Siles Zuazo, with the help of drug traffickers (the "Cocaine '
   'Coup").', '路易斯·加西亚·梅萨将军于1980年7月17日推翻莉迪亚·盖勒以阻止西莱斯·苏亚索就职，得到毒贩协助（“可卡因政变”）。', SB)
ev('Return to democracy in Bolivia', '玻利维亚回归民主', 'evt.restoration', 1982, 1982, [(BOL, 'party', PH_)],
   'The military handed power to the Congress elected in 1980, which elected Siles Zuazo; he took office on 10 October 1982.', '军方将权力交给1980年选出之国会，国会选出西莱斯·苏亚索，'
   '其于1982年10月10日就职。', SB)
ev('Bolivian gas war', '玻利维亚天然气战争', 'evt.revolt', 2003, 2003, [(BOL, 'party', '')],
   'Protests against exporting gas through Chile were met with killings in El Alto; Sánchez de Lozada resigned on 17 October 2003.', '反对经智利出口天然气之抗议在埃尔阿尔托遭杀戮镇压；'
   '桑切斯·德洛萨达于2003年10月17日辞职。', SB, wikidata='Q1877202')
ev('2005 Bolivian general election', '2005年玻利维亚大选', 'evt.election', 2005, 2006, [(BOL, 'party', PH_)],
   'Evo Morales of the MAS won an absolute majority on 18 December 2005, the first since the return to democracy, and took office on 22 January 2006.',
   '争取社会主义运动之埃沃·莫拉莱斯于2005年12月18日获绝对多数（回归民主以来首次），2006年1月22日就职。', SB, wikidata='Q3586934')
ev('Constitution of Bolivia (2009)', '玻利维亚宪法（2009年）', 'evt.constitution', 2009, 2009, [(BOL, 'party', '')],
   'Approved by referendum on 25 January 2009 and promulgated on 7 February: the Plurinational State of Bolivia, with 36 official Indigenous languages and a '
   'secular state.', '2009年1月25日经公投通过，2月7日颁布：多民族玻利维亚国，原住民语言36种为官方语言，国家世俗。', SB, wikidata='Q1062983')
ev('2019 Bolivian political crisis', '2019年玻利维亚政治危机', 'evt.revolt', 2019, 2019, [(BOL, 'party', PH_)],
   'After disputed results of the election of 20 October 2019, protests and the army\'s call led Morales to resign (10 November); Áñez succeeded as second '
   'vice-president of the Senate (12 November).', '2019年10月20日选举结果遭质疑后，抗议与军方之呼吁使莫拉莱斯辞职（11月10日）；阿涅斯以参议院第二副议长身份继任（11月12日）。',
   SB, wikidata='Q74457482')
# Paraguay
ev('Second National Congress of Paraguay', '巴拉圭第二届国民大会', 'evt.congress', 1813, 1813, [(PRY, 'party', ST_)],
   'The congress of about a thousand deputies proclaimed the Republic of Paraguay on 12 October 1813 and adopted the Reglamento de Gobierno with two consuls.',
   '约千名代表之大会于1813年10月12日宣布成立巴拉圭共和国，通过设两执政之《政府条例》。', SY)
ev('Francia named Supreme Dictator', '弗朗西亚被任命为最高独裁者', 'evt.reform', 1814, 1816, [(PRY, 'party', PH_)],
   'The congress of October 1814 made Francia Supreme Dictator for five years; that of May–June 1816 made him Perpetual Dictator.', '1814年10月大会以弗朗西亚为最高独裁者，任期五年；'
   '1816年5—6月大会以其为终身独裁者。', SY)
ev('Death of Francia', '弗朗西亚去世', 'evt.succession', 1840, 1840, [(PRY, 'party', PH_)],
   'Francia died on 20 September 1840 without a successor; the army formed a provisional junta under Manuel Antonio Ortiz.', '弗朗西亚于1840年9月20日去世，未立继承人；军队组成以曼努埃尔·安东尼奥·奥尔蒂斯为首之临时委员会。', SY)
ev('Paraguayan Act of Independence', '巴拉圭《独立法案》', 'evt.independence', 1842, 1842, [(PRY, 'party', '')],
   'The congress convened by the consuls López and Roque Alonso formally declared independence on 25 November 1842 and adopted the national flag.',
   '执政洛佩斯与罗克·阿隆索召集之大会于1842年11月25日正式宣布独立，并通过国旗。', SY, wikidata='Q5915169')
ev('Election of Carlos Antonio López', '卡洛斯·安东尼奥·洛佩斯当选', 'evt.reform', 1844, 1844, [(PRY, 'party', PH_)],
   'The congress of March 1844 adopted the law establishing the political administration and elected López president for ten years (13 March 1844).',
   '1844年3月大会通过《政治行政法》，选洛佩斯为总统，任期十年（1844年3月13日）。', SY)
ev('Succession of Francisco Solano López', '弗朗西斯科·索拉诺·洛佩斯继位', 'evt.succession', 1862, 1862, [(PRY, 'party', PH_)],
   'On his father\'s death (10 September 1862) Francisco Solano López became interim president and was elected by the congress on 16 October.',
   '其父去世（1862年9月10日）后，弗朗西斯科·索拉诺·洛佩斯任临时总统，10月16日由大会选出。', SY)
ev('Treaty of the Triple Alliance', '三国同盟条约', 'evt.treaty', 1865, 1865, [(URY, 'party', ''), (BRE, 'party', ''), (ARG, 'party', ''), (PRY, 'affected', '')],
   'Brazil, Argentina and Flores\'s Uruguay allied against Paraguay on 1 May 1865 and agreed its territorial losses in advance.', '巴西、阿根廷与弗洛雷斯之乌拉圭于1865年5月1日结盟对付巴拉圭，'
   '并预先议定其领土损失。', X2(SY, SU), wikidata='Q1782419')
ev('Battle of Curupayty', '库鲁派蒂之战', 'evt.battle', 1866, 1866, [(PRY, 'party', ''), (BRE, 'party', ''), (ARG, 'party', '')],
   'Paraguay\'s greatest victory of the war (22 September 1866): the Allied assault on the trenches of Curupayty failed with heavy losses.', '巴拉圭在战争中最大之胜利（1866年9月22日）：'
   '盟军强攻库鲁派蒂战壕失败，损失惨重。', SY, wikidata='Q2305019')
ev('Battle of Cerro Corá', '塞罗科拉之战', 'evt.battle', 1870, 1870, [(PRY, 'party', PH_), (BRE, 'party', '')],
   'Brazilian troops overran López\'s last camp on 1 March 1870 and killed him, ending the war.', '巴西军队于1870年3月1日攻破洛佩斯最后营地并将其击毙，战争结束。', SY, wikidata='Q3504617')
ev('Paraguayan Constitution of 1870', '1870年巴拉圭宪法', 'evt.constitution', 1870, 1870, [(PRY, 'party', '')],
   'The constituent convention elected under the Allied occupation adopted a liberal constitution on 18 November 1870, in force until 1940.',
   '盟军占领下选出之制宪会议于1870年11月18日通过自由主义宪法，施行至1940年。', SY)
ev('Liberal revolution of 1904', '1904年自由党革命', 'evt.revolt', 1904, 1904, [(PRY, 'party', PH_)],
   'The Liberals rose in August 1904 and forced Escurra out by the Pact of Pilcomayo (12 December 1904), ending the Colorado governments.', '自由党人于1904年8月起事，'
   '以皮尔科马约协定（1904年12月12日）迫埃斯库拉去职，结束红党政府。', SY)
ev('Paraguayan Civil War (1922–1923)', '巴拉圭内战（1922—1923年）', 'evt.civil_war', 1922, 1923, [(PRY, 'party', '')],
   'Liberal factions and the army fought from May 1922 to July 1923; Eusebio Ayala resigned and Eligio Ayala won.', '自由党派系与军队自1922年5月至1923年7月交战；欧塞比奥·阿亚拉辞职，'
   '埃利希奥·阿亚拉获胜。', SY, wikidata='Q4147509')
ev('February Revolution (Paraguay)', '二月革命（巴拉圭）', 'evt.coup', 1936, 1936, [(PRY, 'party', PH_)],
   'Veterans of the Chaco War deposed Eusebio Ayala on 17 February 1936 and made Colonel Rafael Franco provisional president.', '查科战争老兵于1936年2月17日废黜欧塞比奥·阿亚拉，'
   '拥拉斐尔·佛朗哥上校为临时总统。', SY, wikidata='Q25340151')
ev('Chaco Peace Treaty', '查科和约', 'evt.treaty', 1938, 1938, [(PRY, 'party', ''), (BOL, 'party', '')],
   'Signed at Buenos Aires on 21 July 1938: about three-quarters of the Chaco Boreal went to Paraguay (approved by referendum on 15 August 1938).',
   '1938年7月21日于布宜诺斯艾利斯签订：北查科约四分之三归巴拉圭（1938年8月15日经公投批准）。', X2(SY, SB))
ev('Death of Estigarribia', '埃斯蒂加里维亚去世', 'evt.succession', 1940, 1940, [(PRY, 'party', PH_)],
   'President Estigarribia died in an air crash on 7 September 1940; the cabinet and the army named the war minister Higinio Morínigo.', '埃斯蒂加里维亚总统于1940年9月7日空难身亡；'
   '内阁与军队任命陆军部长伊希尼奥·莫里尼戈。', SY)
ev('Paraguayan Civil War (1947)', '巴拉圭内战（1947年）', 'evt.civil_war', 1947, 1947, [(PRY, 'party', '')],
   'Febreristas, Liberals and Communists with much of the army rose against Morínigo (March–August 1947); the Colorado militias won and the party became the only '
   'legal one.', '二月党人、自由党人与共产党人联合大部军队起而反对莫里尼戈（1947年3—8月）；红党民兵获胜，该党成为唯一合法政党。', SY, wikidata='Q1122422')
ev('Overthrow of Morínigo', '莫里尼戈被推翻', 'evt.coup', 1948, 1948, [(PRY, 'party', PH_)],
   'Colorado officers deposed Morínigo on 3 June 1948; the Supreme Court president Frutos completed the term.', '红党军官于1948年6月3日废黜莫里尼戈；最高法院院长弗鲁托斯完成其任期。', SY)
ev('1954 Paraguayan coup d\'état', '1954年巴拉圭政变', 'evt.coup', 1954, 1954, [(PRY, 'party', PH_)],
   'General Alfredo Stroessner overthrew Chaves on 4–5 May 1954 and was elected unopposed in July.', '阿尔弗雷多·斯特罗斯纳将军于1954年5月4—5日推翻查韦斯，7月无对手当选。', SY, wikidata='Q30586190')
ev('Itaipu Treaty', '伊泰普条约', 'evt.treaty', 1973, 1973, [(PRY, 'party', ''), (BRR, 'party', '')], 'Paraguay and Brazil agreed on 26 April 1973 to build the '
   'Itaipú dam on the Paraná.', '巴拉圭与巴西于1973年4月26日协议在巴拉那河上修建伊泰普水坝。', SY)
ev('1989 Paraguayan coup d\'état', '1989年巴拉圭政变', 'evt.coup', 1989, 1989, [(PRY, 'party', PH_)],
   'General Andrés Rodríguez overthrew Stroessner on 2–3 February 1989 and was elected president in May.', '安德烈斯·罗德里格斯将军于1989年2月2—3日推翻斯特罗斯纳，5月当选总统。',
   SY, wikidata='Q19601700')
ev('Paraguayan Constitution of 1992', '1992年巴拉圭宪法', 'evt.constitution', 1992, 1992, [(PRY, 'party', '')],
   'Promulgated on 20 June 1992: a single five-year presidential term, Guaraní co-official, a secular state.', '1992年6月20日颁布：总统单一五年任期，瓜拉尼语为共同官方语言，国家世俗。',
   SY, wikidata='Q3308792')
ev('Marzo paraguayo', '巴拉圭三月', 'evt.revolt', 1999, 1999, [(PRY, 'party', '')],
   'The murder of vice-president Argaña (23 March 1999) and the killing of protesters led Cubas to resign (28 March).', '副总统阿尔加尼亚遇刺（1999年3月23日）与抗议者遭杀害，使库巴斯辞职（3月28日）。',
   SY, wikidata='Q1122032')
ev('Impeachment of Fernando Lugo', '费尔南多·卢戈遭弹劾', 'evt.succession', 2012, 2012, [(PRY, 'party', '')],
   'Congress removed Lugo in a one-day trial after the Curuguaty killings (22 June 2012); vice-president Franco succeeded.', '库鲁瓜蒂杀戮事件后，国会以一日审理罢免卢戈'
   '（2012年6月22日）；副总统佛朗哥继任。', SY, wikidata='Q3179803')
ev('2026 Paraguayan banking crisis', '2026年巴拉圭银行危机', 'evt.economic_crisis', 2026, 2026, [(PRY, 'party', '')],
   'The collapse of Ueno Bank (from 3 November 2026) led Peña to resign and the Senate to remove him on 6 November; vice-president Pedro Alliana was sworn in the '
   'same day.', '乌埃诺银行崩溃（2026年11月3日起）使培尼亚辞职，参议院于11月6日将其罢免；副总统佩德罗·阿利亚纳当日宣誓就职。', SY, wikidata='Q142059724')
# Uruguay
ev('Preliminary Peace Convention (1828)', '初步和约（1828年）', 'evt.treaty', 1828, 1828, [(URY, 'party', ST_), (BRE, 'party', ''), (UPR, 'party', '')],
   'Brazil and the United Provinces agreed at Rio de Janeiro on 27 August 1828 to the independence of the Oriental Province (ratified 4 October).',
   '巴西与拉普拉塔联合省于1828年8月27日在里约热内卢议定东岸省独立（10月4日批准）。', SU, wikidata='Q24202')
ev('Constitution of Uruguay of 1830', '1830年乌拉圭宪法', 'evt.constitution', 1830, 1830, [(URY, 'party', PH_)],
   'Sworn on 18 July 1830; the General Assembly elected Rivera the first constitutional president (6 November 1830).', '1830年7月18日宣誓施行；大会选里韦拉为首任宪政总统（1830年11月6日）。',
   SU, wikidata='Q971488')
ev('Uruguayan Civil War', '乌拉圭内战', 'evt.civil_war', 1839, 1851, [(URY, 'party', PH_), (ACF, 'party', '')],
   'The Guerra Grande between Rivera\'s Colorados, backed by France, Britain and the Argentine Unitarians, and Oribe\'s Blancos, backed by Rosas; it ended in '
   'October 1851 with "neither victors nor vanquished".', '里韦拉之红党（得法、英与阿根廷统一派支持）与奥里韦之白党（得罗萨斯支持）间之大战争；1851年10月以“无胜者亦无败者”告终。',
   SU, wikidata='Q2672972')
ev('Great Siege of Montevideo', '蒙得维的亚大围城', 'evt.siege', 1843, 1851, [(URY, 'party', '')],
   'Oribe\'s army besieged Montevideo from 16 February 1843 to 8 October 1851, while his Government of the Cerrito ruled the countryside.', '奥里韦军自1843年2月16日至1851年10月8日围困蒙得维的亚，'
   '其塞里托政府统治乡间。', SU, wikidata='Q6130117')
ev('Platine War', '拉普拉塔战争', 'evt.war', 1851, 1852, [(URY, 'party', PH_), (BRE, 'party', ''), (ACF, 'party', '')],
   'Brazil, Urquiza\'s Entre Ríos and the Uruguayan Colorados defeated Oribe (1851) and Rosas at Caseros (3 February 1852).', '巴西、乌尔基萨之恩特雷里奥斯与乌拉圭红党击败奥里韦（1851年）'
   '并于卡塞罗斯击败罗萨斯（1852年2月3日）。', SU, wikidata='Q3042457')
ev('Uruguayan War', '乌拉圭战争', 'evt.war', 1864, 1865, [(URY, 'party', PH_), (BRE, 'party', '')],
   'Brazil and Flores\'s Liberating Crusade overthrew the Blanco government (August 1864 – February 1865) after the siege of Paysandú; Paraguay entered the '
   'conflict.', '巴西与弗洛雷斯之“解放十字军”经派桑杜之围推翻白党政府（1864年8月—1865年2月）；巴拉圭随之卷入冲突。', SU, wikidata='Q3042463')
ev('Murder of Venancio Flores', '贝南西奥·弗洛雷斯遇刺', 'evt.assassination', 1868, 1868, [(URY, 'party', PH_)],
   'Flores was murdered in Montevideo on 19 February 1868, four days after leaving power; the General Assembly elected Lorenzo Batlle (1 March).',
   '弗洛雷斯于1868年2月19日在蒙得维的亚遇刺，时离任四日；大会选出洛伦索·巴特列（3月1日）。', SU)
ev('Revolution of the Lances', '长矛革命', 'evt.civil_war', 1870, 1872, [(URY, 'party', '')],
   'Timoteo Aparicio\'s Blanco rising (1870–1872) ended with the Peace of April, which gave the Blancos four departments.', '蒂莫特奥·阿帕里西奥之白党起事（1870—1872年）以四月和约告终，'
   '白党获四个省。', SU, wikidata='Q7318719')
ev('Latorre\'s seizure of power', '拉托雷夺权', 'evt.coup', 1876, 1876, [(URY, 'party', PH_)],
   'Colonel Lorenzo Latorre ousted Pedro Varela on 10 March 1876 and ruled as Provisional Governor.', '洛伦索·拉托雷上校于1876年3月10日逐出佩德罗·巴雷拉，以临时总督身份统治。', SU)
ev('Revolution of Quebracho', '克夫拉乔革命', 'evt.revolt', 1886, 1886, [(URY, 'party', PH_)],
   'Colorados, Blancos and Constitutionalists rose against Santos in March 1886; though beaten, they forced the conciliation that brought Tajes to power '
   '(November 1886).', '红党、白党与立宪派于1886年3月起而反对桑托斯；虽败，仍迫成和解，使塔赫斯掌权（1886年11月）。', SU, wikidata='Q96401679')
ev('Election of Batlle y Ordóñez', '巴特列·伊·奥多涅斯当选', 'evt.election', 1903, 1903, [(URY, 'party', PH_)],
   'The General Assembly elected José Batlle y Ordóñez president on 1 March 1903; Saravia\'s Blancos rose the same month.', '大会于1903年3月1日选何塞·巴特列·伊·奥多涅斯为总统；'
   '萨拉维亚之白党当月起事。', SU)
ev('Revolution of 1904', '1904年革命', 'evt.civil_war', 1904, 1904, [(URY, 'party', '')],
   'The last Blanco civil war ended with Saravia\'s death after Masoller (September 1904) and the Peace of Aceguá.', '最后一次白党内战以萨拉维亚于马索列尔之战后身亡（1904年9月）与阿塞瓜和约告终。',
   SU, wikidata='Q6107175')
ev('Constitution of Uruguay of 1918', '1918年乌拉圭宪法', 'evt.constitution', 1918, 1919, [(URY, 'party', '')],
   'Approved by plebiscite in November 1917 and in force from 1 March 1919: a president and a National Council of Administration, direct elections and the '
   'separation of church and state.', '1917年11月经公投通过，1919年3月1日起施行：总统与全国行政委员会并立，直接选举，政教分离。', SU, wikidata='Q5784655')
ev('Terra\'s self-coup', '特拉自我政变', 'evt.coup', 1933, 1933, [(URY, 'party', PH_)],
   'President Gabriel Terra dissolved parliament and the National Council of Administration on 31 March 1933.', '加夫列尔·特拉总统于1933年3月31日解散议会与全国行政委员会。', SU)
ev('Baldomir\'s coup', '巴尔多米尔政变', 'evt.coup', 1942, 1942, [(URY, 'party', '')],
   'President Baldomir dissolved parliament on 21 February 1942 (the "golpe bueno") to replace the constitution of 1934; the constitution of 1942 followed.',
   '巴尔多米尔总统于1942年2月21日解散议会（“善意政变”）以取代1934年宪法；继以1942年宪法。', SU)
ev('Inauguration of Amézaga', '阿梅萨加就职', 'evt.succession', 1943, 1943, [(URY, 'party', PH_)],
   'Juan José de Amézaga, elected in November 1942 under the new constitution, took office on 1 March 1943.', '依新宪法于1942年11月当选之胡安·何塞·德阿梅萨加于1943年3月1日就职。', SU)
ev('Constitution of Uruguay of 1952', '1952年乌拉圭宪法', 'evt.constitution', 1951, 1952, [(URY, 'party', PH_)],
   'Approved by plebiscite in December 1951 and in force from 1 March 1952: the presidency replaced by the nine-member National Council of Government.',
   '1951年12月经公投通过，1952年3月1日起施行：以九人全国政府委员会取代总统。', SU, wikidata='Q5784659')
ev('Constitution of Uruguay of 1967', '1967年乌拉圭宪法', 'evt.constitution', 1966, 1967, [(URY, 'party', PH_)],
   'Approved by plebiscite in November 1966: the presidency restored from 1 March 1967.', '1966年11月经公投通过：1967年3月1日起恢复总统制。', SU, wikidata='Q5784664')
ev('1973 Uruguayan coup d\'état', '1973年乌拉圭政变', 'evt.coup', 1973, 1973, [(URY, 'party', PH_)],
   'President Bordaberry, with the armed forces, dissolved parliament on 27 June 1973; the unions\' general strike was broken.', '博达贝里总统与武装部队于1973年6月27日解散议会；'
   '工会之总罢工遭瓦解。', SU, wikidata='Q389853')
ev('1980 Uruguayan constitutional referendum', '1980年乌拉圭宪法公投', 'evt.election', 1980, 1980, [(URY, 'party', '')],
   'Voters rejected the military\'s draft constitution on 30 November 1980 (57% against), opening the way to the transition.', '选民于1980年11月30日否决军方之宪法草案（57%反对），'
   '为过渡开辟道路。', SU, wikidata='Q3392834')
ev('Naval Club Pact', '海军俱乐部协定', 'evt.treaty', 1984, 1985, [(URY, 'party', PH_)],
   'The military agreed with the Colorados, the Frente Amplio and the Civic Union (3 August 1984) on the election of November 1984; Sanguinetti took office on '
   '1 March 1985.', '军方与红党、广泛阵线及公民联盟达成协议（1984年8月3日），举行1984年11月选举；桑吉内蒂于1985年3月1日就职。', SU, wikidata='Q9054188')

# ------------------------------------------------------------------ 9. records (exclusions.csv): C016 (D19 a)
XS = []
XS.append(d.add_exclusion(name_en='Chiriguano (Ava Guaraní) and the peoples of the Gran Chaco (c. 1560–1911)', name_zh='奇里瓜诺（阿瓦瓜拉尼）与大查科诸民族（约1560—1911年）',
    start=1560, end=1911, start_precision=CA, end_precision=CA, region_id=REG, outcome='non_polity', related_polity_id=BOL, source=X2(W, TSW, BOW),
    reason_en='Recorded under R2 a in B5 (S345 C016; D19 a; standards v1.64: frontier peoples need a common ruler or standing government). The Chiriguanos '
              '(Ava Guaraní) "retained their lands in the Andes foothills of southeastern Bolivia from the 16th to the 19th centuries" against the Inca, Spain '
              'and Bolivia until Kuruyuki (28 January 1892), and the Mbayá-Guaycurú, Abipón, Mocoví and Qom (Toba) of the Gran Chaco raided the frontiers of '
              'Paraguay, Bolivia and Argentina into the 20th century; Spain and Portugal made treaties with particular Abipón and Mbayá chiefs (1770s, 1791). '
              'But they lived in villages and mobile bands under their own chiefs, with no paramount ruler, council or government acting for all of them '
              '(enwiki "Ava Guarani people", "Mbayá", "Abipón people", "Qom people"), so they are not a polity (I1, the Wayuu reading, X1539). Apiaguaiki '
              'Tumpa\'s messianic rising of 1891–1892 lasted weeks. Under D19 b the record would be deferred to the Stage 3 close (S350)',
    reason_zh='于B5依R2 a记录（S345 C016；D19 a；标准v1.64：边疆民族须有共同统治者或常设政府）。奇里瓜诺人（阿瓦瓜拉尼人）“自16至19世纪保有玻利维亚东南安第斯山麓之土地”，'
              '先后抵御印加、西班牙与玻利维亚，至库鲁尤基之战（1892年1月28日）；大查科之姆巴亚—瓜伊库鲁人、阿比蓬人、莫科维人与科姆人（托巴人）侵扰巴拉圭、玻利维亚与阿根廷边疆至20世纪；'
              '西班牙与葡萄牙曾与个别阿比蓬与姆巴亚酋长订约（1770年代、1791年）。然其生活于各自酋长治下之村落与游动群体，无为全体行事之最高统治者、议事会或政府'
              '（英文维基“Ava Guarani people”“Mbayá”“Abipón people”“Qom people”），故非政体（I1，同瓦尤人之解读，X1539）。阿皮亚瓜伊基·通帕1891—1892年之弥赛亚起事仅历数周。'
              '依D19 b，该记录将推迟至第三阶段收尾（S350）'))

# ------------------------------------------------------------------ 10. administrations (W10; S345 C013; D20 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Real Audiencia of Charcas (1559–1825)', name_zh='查尔卡斯检审法院辖区（1559—1825年）', type='colony', start=1559, end=1825, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='BOL', wikidata='Q1432160', source=X2(W, TSW, WSB),
    note_en='W10 (S350; S345 C013): the audiencia established at La Plata (Chuquisaca) by the decree of 4 September 1559 (WorldStatesmen 18 September), over the '
            'province of Charcas with Potosí and at first also Paraguay and the Río de la Plata; under the Viceroyalty of Peru (A0807) and from 1776 of the Río '
            'de la Plata ("Upper Peru"); the juntas of 1809 ruled in Ferdinand VII\'s name; ended by Sucre\'s occupation and the independence of Bolivia '
            '(6 August 1825; P00989). Counted with the Crown of Castile.',
    note_zh='W10（S350；S345 C013）：依1559年9月4日法令设于拉普拉塔（丘基萨卡）之检审法院（WorldStatesmen作9月18日），辖查尔卡斯省及波托西，初亦辖巴拉圭与拉普拉塔；隶秘鲁总督辖区（A0807），'
            '1776年起隶拉普拉塔总督辖区（“上秘鲁”）；1809年诸洪他以斐迪南七世之名施政；止于苏克雷之占领与玻利维亚独立（1825年8月6日；P00989）。计入卡斯蒂利亚王国。')
ADM(name_en='Governorate and Intendancy of Paraguay (1617–1811)', name_zh='巴拉圭总督辖区与监政区（1617—1811年）', type='colony', start=1617, end=1811, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='PRY', wikidata='Q41839', source=X2(W, TSW, WSY),
    note_en='W10 (S350; S345 C013): the Governorate of Paraguay (Guayrá) split from the Río de la Plata by the decree of 16 December 1617, seat Asunción, with '
            'the Jesuit missions (1604–1768) and the Comunero risings (1721–1735); the Intendancy of Paraguay in the Viceroyalty of the Río de la Plata from '
            '28 January 1782; ended by the May Revolution (14–15 May 1811), whose juntas are the nominal start of the Republic of Paraguay (P00940). Counted '
            'with the Crown of Castile.',
    note_zh='W10（S350；S345 C013）：依1617年12月16日法令自拉普拉塔分出之巴拉圭（瓜伊拉）总督辖区，驻亚松森，含耶稣会传教区（1604—1768年）与公社派起事（1721—1735年）；'
            '1782年1月28日起为拉普拉塔总督辖区之巴拉圭监政区；止于五月革命（1811年5月14—15日），其诸委员会为巴拉圭共和国（P00940）之名义起始。计入卡斯蒂利亚王国。')
ADM(name_en='Spanish Banda Oriental (1724–1814)', name_zh='西班牙东岸地区（1724—1814年）', type='colony', start=1724, end=1814, start_precision=CA, admin_polity_ids=CAS,
    native_polity_id='', present_day_codes='URY', wikidata='Q617103', source=X2(W, UYW, WSU),
    note_en='W10 (S350; S345 C013): Montevideo founded in 1724–1726 against the Portuguese of Colonia do Sacramento (A0808, held to 1777), the Political and '
            'Military Government of Montevideo from 1751 under Buenos Aires and the Viceroyalty of the Río de la Plata, the British occupation of 1807; the '
            'royalist stronghold of 1810–1814 fell to the United Provinces (23 June 1814). The Provincia Oriental of 1814–1817 (P00955, the Federal League '
            'tested in B6) and Cisplatina (1817–1828) follow. Counted with the Crown of Castile.',
    note_zh='W10（S350；S345 C013）：为对抗萨克拉门托殖民地之葡萄牙人（A0808，据守至1777年）于1724—1726年建立蒙得维的亚，1751年起为隶布宜诺斯艾利斯与拉普拉塔总督辖区之蒙得维的亚政治与军事政府，'
            '1807年英国占领；1810—1814年保王派据点于1814年6月23日落入拉普拉塔联合省之手。其后为1814—1817年东岸省（P00955；联邦同盟于B6检验）与西斯普拉丁（1817—1828年）。计入卡斯蒂利亚王国。')
ADM(name_en='Cisplatina (1817–1828)', name_zh='西斯普拉丁（1817—1828年）', type='military_occupation', start=1817, end=1828, admin_polity_ids=f'{POR};{BRE}',
    native_polity_id='', present_day_codes='URY', wikidata='Q616523', source=X2(W, UYW, WSU),
    note_en='W10 (S350; D20 a): the Luso-Brazilian army under Lecor took Montevideo (20 January 1817) from Artigas; the Cisplatine congress voted the '
            'incorporation into the United Kingdom of Portugal, Brazil and the Algarves (31 July 1821) and the province stayed with the Empire of Brazil (P00964) '
            'after 1822; the Thirty-Three Orientals\' rising (1825) and the Cisplatine War ended with Uruguay\'s independence (P00971; 1828). Entered as an '
            'occupation by the army that held it throughout (Portugal, then Brazil).',
    note_zh='W10（S350；D20 a）：莱科尔率葡巴军自阿蒂加斯手中夺取蒙得维的亚（1817年1月20日）；西斯普拉丁会议表决并入葡萄牙、巴西与阿尔加维联合王国（1821年7月31日），1822年后该省归巴西帝国（P00964）；'
            '三十三东岸人起事（1825年）与西斯普拉丁战争以乌拉圭独立告终（P00971；1828年）。以始终据有该地之军队（先葡萄牙后巴西）所行占领录入。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21; the A7 screen, S345)
for pid_, name, rel_, q, nen, nzh in [
        (BOL, 'Bolivia', 'same', 'Q750', 'Layer 1825–2024 (1,815.2 → 1,575.9 → 1,328.5 → 1,084.4), with the dependency gap of 1836–1839 inside it',
         '图层1825—2024年（1,815.2→1,575.9→1,328.5→1,084.4），其中含1836—1839年依附中断'),
        (PRY, 'Paraguay', 'same', 'Q733', 'Layer 1811–2024 (321.6 → 158.6 → 402.5; no polygon 1870–1876); the polity is 1813– with the nominal start 1811 '
         '(date_check: start −2)', '图层1811—2024年（321.6→158.6→402.5；1870—1876年无多边形）；本政体自1813年起，名义起始1811年（date_check：起始−2）'),
        (URY, 'Oriental Republic of Uruguay', 'same', 'Q77', 'Layer 1828–2024 (180.7)', '图层1828—2024年（180.7）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. flags (§7c): the national flags (Commons files listed on the enwiki flag pages)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (BOL, 1825, 1826, 'Flag of Bolivia (1825-1826).svg', 'Flag of the Republic of Bolívar', '玻利瓦尔共和国国旗', CT, 'Green, red and green with five ovals, adopted '
         '17 August 1825 (WorldStatesmen; enwiki "Flag of Bolivia")', '绿红绿饰五椭圆，1825年8月17日采用（WorldStatesmen；英文维基“Flag of Bolivia”）'),
        (BOL, 1826, 1836, 'Flag of Bolivia (1826-1851).svg', 'Flag of Bolivia', '玻利维亚国旗', CT, 'Yellow, red and green, adopted 25 July 1826', '黄红绿三色，1826年7月25日采用'),
        (BOL, 1839, 1851, 'Flag of Bolivia (1826-1851).svg', 'Flag of Bolivia', '玻利维亚国旗', CT, 'The flag of 1826, restored with the full independence',
         '1826年之旗，随完全独立恢复'),
        (BOL, 1851, '', 'Flag of Bolivia.svg', 'Flag of Bolivia', '玻利维亚国旗', CT, 'Red, yellow and green, adopted by Belzu\'s law of 5 November 1851; the state '
         'flag bears the arms; the Wiphala a national symbol from 2009', '红黄绿三色，贝尔苏1851年11月5日法令采用；国家旗饰国徽；2009年起维帕拉旗为国家象征'),
        (PRY, 1813, 1842, 'Flag of Paraguay (1812-1826).svg', 'First flag of the Republic of Paraguay', '巴拉圭共和国第一面国旗', PB, 'The red, white and blue '
         'tricolour of 1812 "in force when Paraguay was declared a republic" in 1813; Francia also used the blue flag of May 1811 from 1826 (enwiki "Flag of '
         'Paraguay"; the Commons file is described "from 1812 to 1842")', '1812年之红白蓝三色旗，1813年宣布共和国时“正在使用”；弗朗西亚1826年起亦用1811年5月之蓝旗（英文维基“Flag of Paraguay”；共享资源文件注为“1812至1842年”）'),
        (PRY, 1842, 1990, 'Flag of Paraguay (1842–1954).svg', 'Flag of Paraguay', '巴拉圭国旗', PB, 'The tricolour with the national seal on the obverse and the '
         'treasury seal on the reverse, adopted 25 November 1842; the proportions and the seals were redrawn in 1954 and the 1960s, and this file stands for '
         'them (enwiki)', '正面饰国徽、背面饰财政印之三色旗，1842年11月25日采用；1954年与1960年代重绘比例与印章，本文件代表之（英文维基）'),
        (PRY, 1990, 2013, 'Flag of Paraguay (1990–2013).svg', 'Flag of Paraguay', '巴拉圭国旗', CT, 'The seals redrawn in 1990 (enwiki; WorldStatesmen)', '1990年重绘印章（英文维基；WorldStatesmen）'),
        (PRY, 2013, '', 'Flag of Paraguay.svg', 'Flag of Paraguay', '巴拉圭国旗', CT, 'The seals redrawn by the law of 15 July 2013 (WorldStatesmen)', '2013年7月15日法律重绘印章（WorldStatesmen）'),
        (URY, 1828, 1830, 'Flag of Uruguay (1828-1830).svg', 'Flag of the Oriental State of Uruguay', '乌拉圭东岸国国旗', CT, 'Nine light-blue stripes on white (nineteen '
         'stripes in all) with the Sun of May, adopted by the law of 18 December 1828 (enwiki "Flag of Uruguay")', '白底九道浅蓝条纹（共十九条）饰五月太阳，1828年12月18日法律采用（英文维基“Flag of Uruguay”）'),
        (URY, 1830, '', 'Flag of Uruguay.svg', 'Flag of Uruguay', '乌拉圭国旗', CT, 'Nine stripes of white and blue with the Sun of May, fixed by the law of 11 July '
         '1830', '白蓝相间九条纹饰五月太阳，1830年7月11日法律确定')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
CASTE = g('C', 'Indian tribute and caste society kept.', '保留印第安人贡赋与种姓社会。')
COUPS = g('D', 'Coups and civil wars.', '政变与内战。')
MILR = g('D', 'Military rule.', '军人统治。')
ARMY = g('C', 'Army in power.', '军队掌权。')
SMALL = g('C', 'Small army.', '小规模军队。')
ELECT = g('B', 'Elected governments.', '民选政府。')
OLIG = g('C', 'Oligarchic elections.', '寡头选举。')
DEP = g('D', 'Depression.', '大萧条。')
INEQ = g('C', 'Deep inequality, rural poverty.', '深度不平等，农村贫困。')
RT = {
  BOL: [CC(g('D', 'Potosí mines ruined by war.', '波托西矿业毁于战争。'), g('C', 'Colombian garrison, then mutiny.', '哥伦比亚驻军，继而兵变。'), OR, OR,
           g('C', 'Founding constitution, foreign rulers.', '建国宪法，外来统治者。'), CASTE),
        CC(g('C', 'Recovery under Santa Cruz.', '圣克鲁斯治下恢复。'), g('B', 'Won the Peruvian campaign of 1835–1836.', '赢得1835—1836年秘鲁战役。'),
           g('B', 'Universities of La Paz and Cochabamba.', '拉巴斯与科恰班巴大学。'), OR, g('B', 'Codes and orderly rule.', '法典与有序统治。'), CASTE),
        CC(OR, g('B', 'Beat Peru at Ingavi.', '于因加维击败秘鲁。'), OR, OR, g('C', 'Coups, then constitutional rule.', '政变，继而立宪统治。'), CASTE),
        CC(OR, OR, OR, OR, g('D', 'Dictatorship and endless revolts.', '独裁与无休止之叛乱。'), g('C', 'Populism for artisans; tribute kept.', '为工匠之民粹；保留贡赋。')),
        CC(OR, OR, OR, OR, g('C', 'Civilian dictator, reforms.', '文人独裁者，改革。'), CASTE),
        CC(OR, OR, OR, OR, g('D', 'Massacre of political prisoners.', '屠杀政治犯。'), CASTE),
        CC(g('D', 'Debased coin, lands sold.', '货币贬值，土地被卖。'), g('D', 'Lands lost by treaty.', '因条约丧失土地。'), OR, OR, g('D', 'Capricious dictatorship.', '任性之独裁。'),
           g('D', 'Indian communities\' lands seized.', '印第安村社土地被夺。')),
        CC(g('C', 'Silver revival.', '白银复苏。'), SMALL, OR, OR, g('C', 'Short constitutional governments.', '短暂之立宪政府。'), CASTE),
        CC(g('D', 'War and the lost coast.', '战争与失去海岸。'), g('D', 'Defeated; lost the Litoral.', '战败；失去沿海省。'), OR, OR, g('D', 'Coup regime, deposed.', '政变政权，被废黜。'), CASTE),
        CC(g('B', 'Silver boom.', '白银繁荣。'), SMALL, OR, g('B', 'Railway to the Pacific.', '通往太平洋之铁路。'), OLIG, g('D', 'Kuruyuki; communal lands seized.', '库鲁尤基；村社土地被夺。')),
        CC(g('B', 'Tin boom.', '锡矿繁荣。'), g('D', 'Lost Acre to Brazil.', '将阿克里输给巴西。'), OR, g('B', 'Railway network built.', '建成铁路网。'), OLIG,
           g('D', 'Haciendas expand; Indian revolts crushed.', '庄园扩张；镇压印第安人起事。')),
        CC(DEP, ARMY, OR, OR, g('C', 'Caretaker junta.', '看守军政府。'), OR),
        CC(DEP, g('D', 'Lost the Chaco War.', '输掉查科战争。'), OR, OR, g('D', 'Army deposed the president.', '军队废黜总统。'), g('D', 'Heavy war losses.', '战争损失惨重。')),
        CC(g('C', 'Standard Oil nationalised.', '标准石油公司国有化。'), ARMY, OR, OR, MILR, g('B', 'Social constitution and labour code.', '社会宪法与劳动法典。')),
        CC(g('C', 'Wartime tin exports.', '战时锡出口。'), ARMY, OR, OR, OLIG, g('D', 'Catavi massacre.', '卡塔维屠杀。')),
        CC(OR, ARMY, OR, OR, g('D', 'Military junta, political killings.', '军政府，政治杀戮。'), g('B', 'Pongueaje abolished.', '废除“庞格劳役”。')),
        CC(OR, SMALL, OR, OR, OLIG, g('D', 'Massacres and civil war.', '屠杀与内战。')),
        CC(OR, ARMY, OR, OR, g('D', 'Annulled the election.', '宣布选举无效。'), OR),
        CC(g('C', 'Mines nationalised; inflation, then stabilisation.', '矿山国有化；通胀，继而稳定。'), g('C', 'Army purged; militias.', '清洗军队；民兵。'), OR, OR,
           g('C', 'Hegemonic revolutionary party.', '霸权之革命政党。'), g('A', 'Universal suffrage and land reform freed the peasants.', '普选与土地改革解放农民。')),
        CC(OR, g('C', 'Defeated Che\'s guerrilla.', '击败切之游击队。'), OR, OR, MILR, g('D', 'Massacres in the mining camps.', '矿区屠杀。')),
        CC(g('B', 'Oil, gas and soy boom.', '石油、天然气与大豆繁荣。'), ARMY, OR, OR, MILR, g('D', 'Repression; Tolata massacre.', '镇压；托拉塔屠杀。')),
        CC(g('D', 'Debt crisis.', '债务危机。'), ARMY, OR, OR, g('D', 'Coups and narco-dictatorship.', '政变与毒品独裁。'), g('D', 'Killings and torture.', '杀戮与酷刑。')),
        CC(g('C', 'Hyperinflation, then slow growth.', '恶性通胀，继而缓慢增长。'), SMALL, OR, OR, g('B', 'Pacted democracy, peaceful alternation.', '协商民主，和平轮替。'), INEQ),
        CC(g('B', 'Gas boom, fast growth.', '天然气繁荣，快速增长。'), SMALL, g('B', 'Indigenous cultures recognised.', '承认原住民文化。'), OR,
           g('C', 'Elected, power concentrated.', '民选而集权。'), g('B', 'Poverty fell sharply.', '贫困大幅下降。')),
        CC(g('D', 'Dollar and fuel crisis.', '美元与燃料危机。'), SMALL, OR, OR, g('C', 'Contested transitions, elected.', '有争议之过渡，民选。'), OR)],
  PRY: [CC(OR, OR, OR, OR, g('C', 'Dual consulate.', '双执政。'), OR),
        CC(g('C', 'Autarky, state estancias.', '自给自足，国营牧场。'), OR, g('D', 'Isolation; seminary closed.', '闭关；关闭神学院。'), OR,
           g('C', 'Austere, stable autocracy.', '简朴而稳定之专制。'), g('C', 'Elite and Church expropriated.', '没收精英与教会财产。')),
        CC(OR, OR, OR, OR, g('C', 'Provisional juntas and consuls.', '临时委员会与执政。'), OR),
        CC(g('B', 'Trade opened, state enterprise.', '开放贸易，国营企业。'), g('B', 'Largest army of the region.', '地区最大之军队。'), OR,
           g('B', 'Railway, telegraph, ironworks.', '铁路、电报、铁厂。'), g('C', 'Personal rule, ordered.', '有序之个人统治。'), g('C', 'Free-womb law, 1842.', '1842年自由胎儿法。')),
        CC(g('D', 'Ruined by total war.', '毁于总体战。'), g('D', 'Army annihilated by the alliance.', '军队为同盟歼灭。'), OR, OR,
           g('D', 'Dictator led the country to ruin.', '独裁者使国家覆灭。'), g('D', 'Population halved or worse.', '人口减半以上。')),
        CC(g('C', 'Land sales, slow recovery.', '出售土地，缓慢恢复。'), g('D', 'Occupied to 1876.', '被占领至1876年。'), OR, OR, g('C', 'Colorado governments, coups.', '红党政府，政变。'), OR),
        CC(OR, g('A', 'Won the Chaco War.', '赢得查科战争。'), OR, OR, COUPS, OR),
        CC(OR, ARMY, OR, OR, COUPS, g('B', 'Febrerista land reform.', '二月党人之土地改革。')),
        CC(OR, ARMY, OR, OR, g('D', 'Dictatorship and civil war.', '独裁与内战。'), g('D', 'Repression, exile.', '镇压，流亡。')),
        CC(g('D', 'Inflation and instability.', '通胀与动荡。'), ARMY, OR, OR, g('D', 'One party, coups.', '一党，政变。'), OR),
        CC(g('B', 'Itaipú and the 1970s boom.', '伊泰普与1970年代繁荣。'), ARMY, OR, g('B', 'Itaipú dam.', '伊泰普水坝。'), g('D', 'Long dictatorship.', '长期独裁。'),
           g('D', 'Repression; Aché atrocities.', '镇压；阿切人遭暴行。')),
        CC(g('B', 'Soy and beef export growth.', '大豆与牛肉出口增长。'), SMALL, OR, OR, g('C', 'Elected; impeachments.', '民选；弹劾。'), INEQ)],
  URY: [CC(OR, OR, OR, OR, g('C', 'Provisional government.', '临时政府。'), OR),
        CC(OR, SMALL, OR, OR, g('C', 'Caudillo constitutional rule.', '考迪罗立宪统治。'), g('D', 'Salsipuedes massacre of the Charrúa.', '萨尔西普埃德斯屠杀查鲁亚人。')),
        CC(g('D', 'Nine-year siege.', '九年围城。'), OR, OR, OR, g('D', 'Two rival governments.', '两个对立政府。'), g('B', 'Slavery abolished, 1842–1846.', '废除奴隶制，1842—1846年。')),
        CC(g('C', 'Sheep and recovery.', '养羊与恢复。'), SMALL, OR, OR, COUPS, OR),
        CC(OR, g('C', 'Ally in the Paraguayan War.', '巴拉圭战争之盟国。'), OR, OR, g('D', 'Provisional dictatorship.', '临时独裁。'), OR),
        CC(g('C', 'Crisis of 1875.', '1875年危机。'), SMALL, OR, OR, g('C', 'Elected but violent.', '民选而暴力。'), OR),
        CC(g('B', 'Fenced ranches modernised.', '围栏牧场现代化。'), ARMY, g('B', 'Free compulsory schooling.', '免费义务教育。'), g('B', 'Railways and telegraph.', '铁路与电报。'),
           MILR, OR),
        CC(g('B', 'Exports and immigration.', '出口与移民。'), SMALL, g('B', 'Schools and press.', '学校与报刊。'), g('B', 'Port and railways.', '港口与铁路。'), OLIG, OR),
        CC(g('B', 'Meat packing and exports.', '肉类加工与出口。'), SMALL, g('B', 'Secular education and letters.', '世俗教育与文学。'), g('B', 'Electrification and state firms.', '电气化与国营企业。'),
           g('A', 'Pioneering democracy and secular reforms.', '开创性民主与世俗改革。'), g('A', 'Eight-hour day, pensions, divorce.', '八小时工作日、养老金、离婚。')),
        CC(g('C', 'Depression recovery.', '大萧条后恢复。'), SMALL, OR, OR, g('D', 'Self-coups.', '自我政变。'), OR),
        CC(g('B', 'Wartime and import-substitution boom.', '战时与进口替代繁荣。'), SMALL, OR, OR, ELECT, g('B', 'Wage councils, welfare.', '工资委员会，福利。')),
        CC(g('D', 'Stagnation and inflation.', '停滞与通胀。'), SMALL, OR, OR, g('B', 'Collegial democracy.', '合议制民主。'), g('B', 'Welfare state.', '福利国家。')),
        CC(g('D', 'Inflation.', '通胀。'), g('C', 'Defeated the Tupamaros.', '击败图帕马罗斯。'), OR, OR, g('D', 'Emergency rule.', '紧急统治。'), g('D', 'Violence and repression.', '暴力与镇压。')),
        CC(g('C', 'Liberalisation, then the 1982 crash.', '自由化，继而1982年崩溃。'), ARMY, g('D', 'Censorship and exile.', '审查与流亡。'), OR, MILR,
           g('D', 'Mass political imprisonment.', '大规模政治监禁。')),
        CC(g('B', 'Steady growth, high income.', '稳定增长，高收入。'), SMALL, OR, g('B', 'Plan Ceibal; digital access.', '塞博计划；数字普及。'),
           g('A', 'Full democracy, peaceful alternation.', '完全民主，和平轮替。'), g('B', 'Broad welfare and rights reforms.', '广泛福利与权利改革。'))]}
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

# ------------------------------------------------------------------ 14. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S350: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      '; records', XS, '; administrations', AD)
d.save()
