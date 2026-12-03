"""S359 — S3-G19-B3: Mexico from independence. The First Mexican Empire (P00961), the United Mexican States (P00999) and the Republic of
Yucatán (P00994) re-phased and their ruler lists checked; the Maya state of Chan Santa Cruz added (S356 C037, planned W12); the Yaqui under
Cajeme added from the test (C038; D14 a); the insurgent Congress of Anáhuac (C031), Free Chiapas (C035) and the Icaiché (C038) recorded; the
Conservative and Conventionist governments kept as rival rows inside the republic's phases (C039, S217 R3 a); the United States occupation of
1847–1848, the French-backed Second Empire and the occupation of Veracruz (1914) as administrations (W10).
Standards v1.66 (S51: the declaration of independence starts a polity; S53: the Supreme Executive Power is the republic's founding regime;
S62: the Second Mexican Empire is not counted (I2 T3); v1.9: one republic through its constitutions and civil wars; S147 R3 a: indigenous
governments inside a state; S322 R5 a: a government that claims only a place in the state is not a polity; v1.57 I3: guerrilla zones;
S309 D1; the S328 labels).
Every ruler row checked against the English Wikipedia ("List of heads of state of Mexico" and the articles named in the sources below) and
an independent list: WorldStatesmen "Mexico" (Mexico.htm: the Regency, the emperor, the Supreme Executive Power, the presidents, Chiapas
and Yucatán) and "Mexican states M–Z" (Mexico_states2.html: Chan Santa Cruz), read 2026-12-01; the office after June 2026 checked by web
search (Claudia Sheinbaum in office in November 2026).
PROPOSED 2026-12-01 (S359). Report notes/sessions/2026-12-01-S359-G19-B3.md. Templates: changes/S358_G19_B2.py, changes/S351_G17_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The First Empire: 'a' two phases, the Regency (gov.provisional, Iturbide as President of the Regency) and Agustín I (gov.mon.absolute:
     no separate head of government; Congress dissolved in October 1822) | 'b' one phase gov.mon.constitutional (−1 phase).
  D2 The Supreme Executive Power (1823–1824): 'a' no ruler rows (a triumvirate whose chair rotated monthly; S53, A.3) | 'b' the monthly
     presidents of WorldStatesmen entered as rows (+19 rows of a month each).
  D3 Santa Anna's last government (1853–1855): 'a' a gov.personalist phase ("Su Alteza Serenísima") | 'b' kept in the Second Federal Republic's
     presidential phase (−1 phase).
  D4 The Reform War (1857–1861): 'a' Juárez's constitutional government as the republic's line; the Conservative presidents in Mexico City
     (Zuloaga, Miramón) as disputed rows beside it; Zuloaga's guerrilla presidency of 1860–1862 deleted | 'b' the Conservative rows deleted.
  D5 The Porfiriato: 'a' one gov.personalist phase 1876–1911 (Manuel González's term as Díaz's chosen successor noted) | 'b' 1876–1884
     gov.rep.presidential and 1884–1911 gov.personalist (+1 phase).
  D6 Huerta (1913–1914): 'a' gov.military (the Federal Army in power) | 'b' gov.personalist.
  D7 The Convention's presidents (1914–1915): 'a' Gutiérrez, González Garza and Lagos Cházaro kept as disputed rows beside Carranza's
     First Chieftainship | 'b' deleted (−3 rows).
  D8 The ruling party's republic (1929–2000): 'a' gov.auth (a hegemonic party with legal opposition, managed and fraudulent elections),
     three phases split at the PRI's foundation (1946) and the debt crisis (1982) | 'b' gov.rep.presidential.
  D9 The Maximato: 'a' Calles entered as effective ruler, 1929–1935 (Jefe Máximo, behind Portes Gil, Ortiz Rubio and Rodríguez) | 'b' not
     entered.
  D10 The Republic of Yucatán: 'a' spans kept (1841–1843 and 1846–1848, a dependency gap between them); the heads entered as governors after
      WorldStatesmen, the rows in the gap deleted | 'b' one span 1841–1848 (the conventions of 1843 not read as a gap).
  D11 Chan Santa Cruz (C037): 'a' added c. 1850–1901 in three phases (the generals; the Patrons of the Cross, gov.theocracy; the
      governors), "Nominal start: 1847" and "Nominal end: 1935" | 'b' stored start 1847 (the rising).
  D12 The Congress of Anáhuac (C031): 'a' recorded i3 (an itinerant congress with guerrilla zones, v1.57 I3) | 'b' added 1813–1815.
  D13 Free Chiapas (C035): 'a' recorded i1 (it claimed the right to choose between Mexico and Central America; S322 R5 a) | 'b' added
      1823–1824.
  D14 The Yaqui under Cajeme (C038): 'a' added 1875–1886 (a captain-general over the eight towns, with their own government, taxes and
      army, holding the Yaqui valley; the Kīngitanga reading) | 'b' recorded i3.
  D15 The Icaiché (C038): 'a' recorded i1 (the "pacíficos del sur" recognised Mexican sovereignty by the treaty of 1853) | 'b' added
      c. 1853–1890s.
  D16 Administrations (W10): 'a' the United States occupation of Mexico City and the centre (1847–1848), the Second Mexican Empire as a
      French client (1863–1867) and the occupation of Veracruz (1914) | 'b' the Second Empire not entered (−1).
Run from the repo root:  python changes/S359_G19_B3.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S359')
DATE = '2026-12-01'
W = 'enwiki'
EMP, MEX, YUC = 'P00961', 'P00999', 'P00994'
OLD = (EMP, MEX, YUC)
CAS, FRA2, USA, GBR, FRA_J, TEX, FRCA = 'P00579', 'P01008', 'P00895', 'P00859', 'P00972', 'P00982', 'P00963'
TAG = ('S3-G19-B3 (S359): ', 'S3-G19-B3（S359）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.central_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    MXW=('enwiki_mexico_g19b3', 'English Wikipedia, "List of heads of state of Mexico", "Mexico", "First Mexican Empire", "Regency of the Mexican '
         'Empire", "Provisional Government of Mexico", "First Mexican Republic", "Centralist Republic of Mexico", "Second Federal Republic of '
         'Mexico", "Restored Republic", "Porfiriato", "Mexican Revolution", "Convention of Aguascalientes", "Maximato", "Institutional '
         'Revolutionary Party", "Mexican miracle", "Demographics of Mexico", "Flag of Mexico" and the event articles named in the script '
         '(built-in browser, through the API, S359)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Mexico',
         'The Provisional Governing Junta and the First Regency (Iturbide president, 28 September 1821 – 11 April 1822; the Second Regency to 18 May '
         '1822), Agustín I 19 May 1822 – 19 March 1823, the Supreme Executive Power (Bravo, Victoria, Negrete, Michelena, Domínguez, Guerrero; 31 March '
         '1823 – 10 October 1824), every president from Guadalupe Victoria (10 October 1824 – 31 March 1829) to "Claudia Sheinbaum Pardo ... 1 October '
         '2024 – Incumbent (Term ends on 30 September 2030)", with the interim, substitute and provisional presidents, the Conservative presidents of '
         '1858–1860 (Zuloaga, Robles Pezuela, Salas, Miramón, Pavón), the Regency of 1863–1864 and Maximilian (10 April 1864 – 19 June 1867), Carranza '
         'as "Head of the Executive Power, First Chief of the Constitutional Army" (13 August 1914 – 30 April 1917) and the Convention\'s presidents '
         '(Gutiérrez, González Garza, Lagos Cházaro); the PRI "held uninterrupted power in the country for 71 years, from 1929 to 2000" and governed '
         '"as a de-facto one-party state", using "corporatism, co-option, electoral fraud, and political repression"; the Porfiriato "after 1884 ... '
         'under an authoritarian military dictatorship"; the historical populations 1800 (6,000,000), 1832 (7,000,000), 1865 (8,259,080), 1895 '
         '(12,700,294), 1900 (13,607,272) … 2020 (126,014,024) (INEGI).'),
    WSM=('worldstatesmen_mexico_g19b3', 'WorldStatesmen, "Mexico" (Mexico.htm: the chronology, the Regency, the emperors, the Supreme Executive '
         'Power, the presidents and pretenders, the Chairmen of the Council of Ministers of 1864–1867, Chiapas 1823–1824, the Rio Grande and '
         'Yucatán), read 2026-12-01 (S359)', 'https://www.worldstatesmen.org/Mexico.htm',
         '"28 Sep 1821 Declaration of Independence of the Empire"; "29 Mar 1823 Mexico"; "4 Oct 1824 United Mexican States"; "23 Oct 1835 Mexican '
         'Republic"; "22 Aug 1846 United Mexican States"; "14 Sep 1847 - 1 Aug 1848 Northern and Central Mexico occupied by the United States"; '
         '"11 Jul 1863 - 21 Jun 1867 Mexican Empire (under French occupation)"; the Presidents of the Supreme Executive Power by month (Negrete 2 '
         'April 1823 … Victoria 1–10 October 1824); Guerrero "absent from 18 Dec 1829; deposed on 4 Feb 1830"; Juárez "in opposition [interim to 15 '
         'Jun 1861]; in Mexico City 11 Jan 1861 - 31 May 1863; in dissidence from 31 May 1863"; Zuloaga "(3rd time) (interim)" 28 Dec 1860 – 23 Mar '
         '1862; Díaz "general-in-chief of Constitutionalist Army in charge of the executive power to 5 May 1877 ... de facto ruler to 1 Dec 1884"; '
         'Carranza "first chief of Constitutionalist Army in charge of the executive power" 20 Aug 1914; the Convention\'s presidents; Calles "from '
         '1928, self-styled Jefe Máximo de la Revolución"; "1 Oct 2024 - Claudia Sheinbaum Pardo (f)". Chiapas: "8 Jun 1823 Chiapas establishes a '
         'Provisional Supreme Government Junta", "31 Jul 1823 The \'absolute\' independence of Chiapas declared", "24 Oct 1823 Leaders of the Plan de '
         'Chiapas Libre proclaim the right of Chiapas Province to chose between Mexico or Central America", "14 Sep 1824 ... the government junta '
         'proclaims the definitive incorporation of Chiapas into Mexico". Yucatán: "16 Mar 1841 Independence rebellion begins", "1 Oct 1841 Republic '
         'of Yucatán", "15 Dec 1843 Re-incorporated into Mexico", "1 Jan 1846 Independence declared", "17 Aug 1848 Re-incorporated into Mexico"; the '
         'governors Méndez, Barbachano, López Constante and Barret with day dates.'),
    WSQ=('worldstatesmen_mexico_states2_g19b3', 'WorldStatesmen, "Mexican states M - Z" (Mexico_states2.html: Quintana Roo and Chan Santa Cruz), '
         'read 2026-12-01 (S359)', 'https://www.worldstatesmen.org/Mexico_states2.html',
         '"Oct 1850 Chan Santa Cruz ... founded, a rebel capital from 1856 (after a 1853-1856 period of lapse of overall leadership and a Mexican '
         'announcement of the end of war on 4 Mar 1855)"; "4 May 1901 Mexican troops occupy Chan Santa Cruz, some guerrilla activity continues"; '
         '"1915 – 1918 Mayans re-occupy Chan Santa Cruz (Mexican authority recognized in 1918)"; Governors Cecilio Chi (Jul 1847 – Jun 1849), '
         'Florentino Chan (Jul 1849 – Jun 1851), José Venancio Pec (Jun 1851 – 18 Jun 1852), Paulino Pech (Jun 1852 – May 1853), Isac Pat (c. Jun '
         '1853), Calixto Yam (c. Apr 1854), Juan Chable (c. Mar 1856), Claudio Novelo (1856 – Dec 1857); "Patrons of the Cross (in Mayan: Tatich)" '
         'Venancio Puc (Jan 1858 – 23 Dec 1863), Dionisio Zapata (Dec 1863 – 10 Mar 1864), Bonifacio Novelo (Mar 1864 – Jun 1868); Governors José '
         'Crescencio Poot (1868 – Aug 1885), Aniceto Dzul (Aug 1885 – 1890), José Crescencio Puc (1890 – Sep 1894), Román Pec (1894 – Sep 1896), '
         'Felipe Yama (Oct 1896 – Apr 1901), Léon Pat (1901 – Feb 1903); General Francisco May Pech (1915 – 1918).'),
    CSW=('enwiki_chan_santa_cruz_g19b3', 'English Wikipedia, "Chan Santa Cruz", "Caste War of Yucatán", "Republic of Yucatán", "Yaqui Wars", '
         '"Cajemé", "Congress of Chilpancingo", "Constitution of Apatzingán", "Chiapas", "Battle of Orange Walk" (built-in browser, through the '
         'API, S359)', 'https://en.wikipedia.org/wiki/Chan_Santa_Cruz',
         'Chan Santa Cruz, "sometimes referred to as the Maya Free State, was a late 19th-century indigenous Maya state", "the de facto capital for '
         'the Maya during the Caste War"; "The State of the Cross was proclaimed in 1849 in Xocén"; the capital "founded in about 1850 near a sacred '
         'cenote"; "From the late 1850s through 1893, the United Kingdom recognized the Maya free state as a de facto independent nation"; the '
         'Spenser–Mariscal treaty (1893); "occupied by the Mexican army in 1901"; General May\'s "formal peace treaty with the government of Mexico" '
         '(1935). Yucatán: the Act of Independence of 1 October 1841, the conventions of 5 December 1843, the declaration of 1 January 1846. The '
         'Congress of Chilpancingo "exercised de facto governmental functions in territories under insurgent control, even though that control '
         'remained incomplete and contested"; "After royalist pressure forced the Congress to become itinerant"; Chiapas "In 1823, the Junta '
         'General de Gobierno was held, and Chiapas declared independence again", the referendum of September 1824; the Yaqui under Cajemé '
         '"continued the struggle to maintain their independence until 1887"; El Añil "near the village of Vícam"; "In May, 1886, the Mexican army '
         'began a concentrated series of military campaigns against the main Yaqui fort"; "Marcus Canul was a chief of the Icaiche Maya".'),
    XIN=('mexico_independent_g19b3', 'Mexico independent sources: INEGI census series through SEMARNAT, "Compendio de estadísticas ambientales" '
         '(D1_DEMOGRAF01_01) and "Indicadores verdes" (CSE_1.1.3); INEGI, "Sabías que" (the censuses of 1895–1921); Universidad Veracruzana, the 1910 '
         'census tables (1895 12,631,558; 1900 13,607,283; 1910 15,160,369); CNDH, efemérides "Fallece Cajeme" (25 April 1887) and "Sublevación de '
         'los yaquis"; CIPES Sonora, "Aniversario de la muerte de José María Leyva Cajeme" (2024); Corral, "José María Leyva Cajeme. Una biografía" '
         '(INEHRM, 2022); historicalmx.org, "The Rise and Fall of Chan Santa Cruz, 1847 to 1901"; Dumond, "Juan de la Cruz, Venancio Puc, and the '
         'Speaking Cross" (The Americas, Cambridge Core); Reed, The Caste War of Yucatan (Stanford, 1964) as cited there; Kray, Maya-British Conflict '
         'at the Edge of the Yucatecan Caste War (University Press of Colorado, 2023); INAH, Revista Contemporánea, "Las dos últimas lunas de '
         'Chorro" (the pacíficos del sur); Sapper on the independent Indian territories (Wayeb resources); Yaeger et al. (Mesoweb, 2004); FRUS 1873 '
         'on Marcos Canul; news of November 2026 (Excélsior, UnoTV, Animal Político) on Sheinbaum (search extracts, 2026-12-01)',
         'https://www.inegi.org.mx/contenidos/programas/ccpv/2010/doc/sabias_que.pdf',
         'Censuses 1900 13,607,260, 1910 15,160,370, 1921 14,334,780 ("casi 826 mil personas menos que en 1910"), 1930 16,552,720, 1940 19,653,550, '
         '1950 25,791,020, 1960 34,923,130, 1970 48,225,240, 1980 66,846,833, 1990 81,249,645 (INEGI); Cajeme: "en 1874 Cajeme fue designado alcalde '
         'mayor del Yaqui", "A finales de 1875 ... unificó a su voluntad de los ocho pueblos que conformaban la Nación yaqui ... adoptando para sí el '
         'título de capitán general de los ríos Yaqui y Mayo", "Los conservaba independientes de la dominación de los blancos, con su gobierno y sus '
         'autoridades propias", the fall of El Añil and Buatachive (1886), executed at Cócorit 25 April 1887; Chan Santa Cruz: "carry on as an '
         'independent entity within Yucatán for nearly fifty years", Puc "in complete control by 1857", the occupation "on May 4, 1901"; the pacíficos '
         'del sur "así llamados por firmar un tratado de paz con el gobierno central", the caciques of the South "hicieron las paces con los agentes '
         'plenipotenciarios del Gobierno Mexicano" (1853), Chichanhá and Icaiché "católicos que reconocían la soberanía limitada de México", Canul '
         '"said ... to be in the service of the government of Campeche"; "La presidenta Claudia Sheinbaum Pardo encabeza su conferencia mañanera" '
         '(11 November 2026).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {EMP: X2(W, MXW, WSM, XIN), MEX: X2(W, MXW, WSM, XIN), YUC: X2(W, CSW, WSM, XIN)}
CSRC = X2(W, CSW, WSQ, XIN)

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
for tid, en, zh, nen, nzh, men, mzh, req in [
        ('place.veracruz', 'Veracruz', '韦拉克鲁斯', 'The port where Juárez\'s constitutional government sat during the Reform War (4 May 1858 – 11 January '
         '1861)', '改革战争期间华雷斯宪政政府之驻地港口（1858年5月4日—1861年1月11日）', 'Veracruz', '韦拉克鲁斯', 'Veracruz (city)'),
        ('place.chan_santa_cruz', 'Chan Santa Cruz', '昌圣克鲁斯', 'Noh Kah Balam Nah Chan Santa Cruz, the shrine town of the Speaking Cross and the '
         'seat of the Maya state (c. 1850–1901); now Felipe Carrillo Puerto', '会说话的十字架之圣地城镇、玛雅国之驻地（约1850—1901年）；今费利佩卡里略普埃托',
         'Felipe Carrillo Puerto', '费利佩卡里略普埃托', 'Felipe Carrillo Puerto, Quintana Roo'),
        ('place.vicam', 'Vícam', '维坎', 'One of the eight Yaqui towns; Cajeme\'s fortress of El Añil stood near it on the left bank of the Yaqui', '雅基八镇之一；'
         '卡赫梅之阿尼尔要塞位于其附近雅基河左岸', 'Vícam', '维坎', 'Vícam')]:
    d.add_term('places', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='MEX')
    d.request_wikidata('places', tid, req)
d.add_term('ethnic_groups', source=W, id='eth.yaqui', en='Yaqui', zh='雅基人', parent='', note_en='The Yoeme of the eight towns of the Yaqui river '
           '(Sonora)', note_zh='索诺拉雅基河八镇之约埃梅人', level='people')
d.request_wikidata('ethnic_groups', 'eth.yaqui', 'Yaqui')
d.add_term('ethnic_groups', source=W, id='eth.yucatec_maya', en='Yucatec Maya', zh='尤卡坦玛雅人', parent='eth.maya', note_en='The Maya of the '
           'Yucatán peninsula, the macehualob of the Caste War', note_zh='尤卡坦半岛之玛雅人，种姓战争中之马塞瓦尔人', level='people')
d.request_wikidata('ethnic_groups', 'eth.yucatec_maya', 'Yucatec Maya people')
d.add_term('languages', source=W, id='lang.yaqui', en='Yaqui', zh='雅基语', parent='lang.uto_aztecan', note_en='The Cahitan language of the Yaqui',
           note_zh='雅基人之卡伊塔语', level='language', iso639_3='yaq')
d.request_wikidata('languages', 'lang.yaqui', 'Yaqui language')
d.add_term('religions', source=W, id='rel.cruzoob', en='Cult of the Speaking Cross (Cruzoob)', zh='会说话的十字架崇拜（克鲁索布）',
           parent='rel.catholicism', note_en='The Maya church of the Speaking Cross at Chan Santa Cruz: a syncretic Catholicism with Maya priests, the '
           'Tatich (Patron of the Cross) and the Balam Nah', note_zh='昌圣克鲁斯会说话的十字架之玛雅教会：融合玛雅祭司之天主教，有塔蒂奇（十字架守护者）与巴拉姆纳',
           level='branch')
# rel.cruzoob: no enwiki article of its own ("Cruzoob" redirects to the state's article): no Wikidata request (S312a)
for tid, en, zh, nen, nzh in [
        ('title.first_chief_of_the_constitutionalist_army', 'First Chief of the Constitutionalist Army', '护宪军第一首领', 'Primer Jefe del Ejército '
         'Constitucionalista encargado del Poder Ejecutivo: Carranza\'s office, 1914–1917', '护宪军第一首领兼掌行政权：卡兰萨之职务，1914—1917年'),
        ('title.jefe_maximo', 'Maximum Chief of the Revolution', '革命最高领袖', 'Jefe Máximo de la Revolución: Calles\'s style as the power behind '
         'the presidents of the Maximato, 1928–1935', '革命最高领袖：卡列斯作为最高领袖时期诸总统背后掌权者之称号，1928—1935年'),
        ('title.governor_of_yucatan', 'Governor of Yucatán', '尤卡坦首长', 'Gobernador: the head of the Republic of Yucatán under the constitution of '
         '1841', '尤卡坦共和国1841年宪法下之首长（Gobernador）'),
        ('title.tatich', 'Patron of the Cross (Tatich)', '十字架守护者（塔蒂奇）', 'Tatich: the head of the Speaking Cross and of the Maya state at '
         'Chan Santa Cruz, 1858–1868', '塔蒂奇：会说话的十字架及昌圣克鲁斯玛雅国之首领，1858—1868年'),
        ('title.governor_of_chan_santa_cruz', 'Governor (Chan Santa Cruz)', '昌圣克鲁斯首领', 'Gobernador and general of the Cruzoob Maya at Chan '
         'Santa Cruz', '昌圣克鲁斯克鲁索布玛雅人之首领（Gobernador）兼将军'),
        ('title.captain_general_of_the_yaqui', 'Captain-General of the Yaqui and Mayo', '雅基与马约河总首领', 'Capitán general de los ríos Yaqui y '
         'Mayo: Cajeme\'s title over the eight Yaqui towns (1875–1887)', '雅基与马约河总首领：卡赫梅统辖雅基八镇之称号（1875—1887年）')]:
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

# ------------------------------------------------------------------ 2. spans and re-phasing (D1, D3–D10)
PH = {}
d.set_polity(EMP, source=SRC[EMP], enwiki='First Mexican Empire', wikidata='Q285658', present_day_codes='MEX;USA;GTM;SLV;HND;NIC;CRI')
d.set_span(EMP, 1, start=1821, end=1823, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[EMP], drop_phases=True,
    note_en=TAG[0] + 'Independence declared by the Provisional Governing Junta on 28 September 1821, after the Plan of Iguala (24 February 1821) and '
    'the Treaty of Córdoba with the last viceroy (24 August 1821) (S51). Nominal start: 1810 (the Grito de Dolores of 16 September 1810, raised in '
    'Ferdinand VII\'s name; the insurgent Congress of Anáhuac declared independence in 1813 but held only guerrilla zones, X1589). The Regency '
    'governed while the throne was offered to Ferdinand VII or a Bourbon prince; Iturbide, its president, was proclaimed emperor on 19 May 1822 '
    'as Agustín I (D1 a). Central America was annexed in January 1822 and Chiapas stayed with Mexico. Ends 1823: the Plan of Casa Mata (1 '
    'February 1823) turned the army against him; he abdicated (19 March 1823) and Congress declared the empire void (8 April 1823); its successor '
    'is the United Mexican States (P00999). The empire did not live on after the abdication (Iturbide\'s return of July 1824 ended in his '
    'execution), so no later end is recorded.',
    note_zh=TAG[1] + '临时执政委员会于1821年9月28日宣布独立，此前有《伊瓜拉计划》（1821年2月24日）与同末任总督订立之《科尔多瓦条约》（1821年8月24日）（S51）。'
    '名义起始：1810年（1810年9月16日以斐迪南七世之名发出之“多洛雷斯呼声”；阿纳瓦克起义议会于1813年宣布独立，然仅据有游击区，X1589）。王位虚悬以待斐迪南七世或波旁亲王，'
    '其间由摄政委员会治理；其主席伊图尔比德于1822年5月19日被拥立为帝，称阿古斯丁一世（D1 a）。1822年1月兼并中美洲，恰帕斯留属墨西哥。1823年终：《卡萨马塔计划》'
    '（1823年2月1日）使军队倒戈；其退位（1823年3月19日），国会宣布帝国无效（1823年4月8日）；继承者为墨西哥合众国（P00999）。退位后帝国未延续（伊图尔比德1824年7月归国即遭处决），'
    '故不另记其后之终止。')
PH[EMP] = d.rephase(EMP, [
    P(1821, 1822, 'The Regency', '摄政时期',
      'From the declaration of independence (1821): the Provisional Governing Junta and the Regency presided over by Iturbide, the constituent '
      'Congress (February 1822), the annexation of Central America, until the army and the crowd proclaimed Iturbide emperor (18–19 May 1822) (D1 a).',
      '自独立宣言（1821年）起：临时执政委员会与伊图尔比德主持之摄政委员会，制宪国会（1822年2月），兼并中美洲，至军队与民众拥立伊图尔比德为帝（1822年5月18—19日）止（D1 a）。',
      short=('the Regency awaiting a monarch', '待君之摄政')),
    P(1822, 1823, 'Agustín I', '阿古斯丁一世',
      'From Agustín I\'s proclamation (1822): the coronation (21 July 1822), the arrest of deputies and the dissolution of Congress (31 October 1822) '
      'with a National Instituting Junta in its place, Santa Anna\'s Plan of Veracruz and the Plan of Casa Mata, until the abdication (19 March 1823) '
      '(D1 a).',
      '自阿古斯丁一世称帝（1822年）起：加冕（1822年7月21日），逮捕议员与解散国会（1822年10月31日）而代之以国家组建委员会，圣安纳之《韦拉克鲁斯计划》与《卡萨马塔计划》，'
      '至退位（1823年3月19日）止（D1 a）。',
      short=('the emperor\'s reign', '皇帝在位'))],
    source=SRC[EMP], reason='S359: two phases (D1 a)')

d.set_polity(MEX, source=SRC[MEX], enwiki='Mexico', wikidata='Q96', present_day_codes='MEX;USA')
d.set_span(MEX, 1, start=1823, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[MEX], drop_phases=True,
    note_en=TAG[0] + 'The Mexican republic. Founded with the Supreme Executive Power, a triumvirate named by Congress after the fall of the empire '
    '(31 March – 1 April 1823; republic proclaimed 1 November 1823), the founding regime of the republic (S53); its chair rotated monthly, so no '
    'ruler rows until Guadalupe Victoria (D2 a; A.3). One republic (v1.9) through the federal constitution of 1824, the centralist Siete Leyes '
    '(1835–1836) and Bases Orgánicas (1843), the restored federal constitution (1846), the constitution of 1857, the Reform War (1857–1861), the '
    'Porfiriato, the Revolution (1910–1920) and the constitution of 1917: constituent acts and civil wars within the same state. Rival '
    'governments that kept its name and order are rows inside its phases (S217 R3 a; S356 C039): the Conservative presidents in Mexico City '
    '(1858–1860) beside Juárez (D4 a), and the Convention\'s presidents (1914–1915) beside Carranza (D7 a). Lost Texas (1836) and the north (1848; '
    '§3.2). During the French intervention (1863–1867) Juárez\'s government held the north (San Luis Potosí, Saltillo, Monterrey, Chihuahua, Paso '
    'del Norte) and guerrilla forces much of the south, so there is no gap (§3.3a; as Spain 1808–1813); the Second Mexican Empire, installed under '
    'French occupation, is not counted (I2 v1.22 T3, S62) and is recorded as an administration (D16 a). The phases follow the government type '
    '(Appendix B; A.3). Claudia Sheinbaum president since 1 October 2024, in office in November 2026; the state continues, so no end is recorded.',
    note_zh=TAG[1] + '墨西哥共和国。始于帝国倾覆后国会任命之三人执政“最高行政权”（1823年3月31日—4月1日；1823年11月1日宣布共和），为共和国之建国政权（S53）；其主席每月轮换，'
    '故瓜达卢佩·维多利亚之前无统治者条目（D2 a；A.3）。历经1824年联邦宪法、集权制《七部法》（1835—1836年）与《组织基本法》（1843年）、恢复联邦宪法（1846年）、1857年宪法、'
    '改革战争（1857—1861年）、波菲里奥时期、革命（1910—1920年）及1917年宪法，仍为同一共和国（v1.9）：均为同一国家内之制宪行为与内战。保留其国名与国体之对立政府记为其阶段内之条目'
    '（S217 R3 a；S356 C039）：墨西哥城之保守派总统（1858—1860年）与华雷斯并列（D4 a），国民大会之总统（1914—1915年）与卡兰萨并列（D7 a）。失去得克萨斯（1836年）与北部'
    '（1848年；§3.2）。法国干涉期间（1863—1867年）华雷斯政府据有北方（圣路易斯波托西、萨尔蒂约、蒙特雷、奇瓦瓦、北帕索），游击武装控制南方大片地区，故无中断（§3.3a；同西班牙'
    '1808—1813年）；法国占领下扶立之墨西哥第二帝国不计入（I2 v1.22 T3，S62），记为管辖区（D16 a）。阶段依政体划分（附录B；A.3）。2024年10月1日起克劳迪娅·辛鲍姆任总统，'
    '2026年11月仍在任；国家延续，故未记终止。')
PH[MEX] = d.rephase(MEX, [
    P(1823, 1824, 'The Supreme Executive Power', '最高行政权',
      'From the fall of the empire (1823): the triumvirate of Bravo, Victoria and Negrete (with Michelena, Domínguez and Guerrero as substitutes), '
      'the proclamation of the federal republic (1 November 1823), the risings of 1823–1824, Iturbide\'s execution (19 July 1824) and the constitution '
      'of 4 October 1824, until Victoria took office (10 October 1824) (D2 a).',
      '自帝国倾覆（1823年）起：布拉沃、维多利亚与内格雷特之三人执政（米切莱纳、多明格斯与格雷罗为替补），宣布联邦共和国（1823年11月1日），1823—1824年诸起事，处决伊图尔比德'
      '（1824年7月19日）与1824年10月4日宪法，至维多利亚就职（1824年10月10日）止（D2 a）。',
      short=('the provisional triumvirate', '临时三人执政')),
    P(1824, 1835, 'The First Federal Republic', '第一联邦共和国',
      'From Victoria\'s inauguration (1824): the federal constitution of 1824, the last Spanish garrison at San Juan de Ulúa (1825) and Barradas\'s '
      'landing (1829), the disputed election of 1828 and Guerrero, Bustamante\'s coup (1829–1830), Santa Anna and Gómez Farías\'s reforms, until '
      'Congress began the centralist reform (October 1835).',
      '自维多利亚就职（1824年）起：1824年联邦宪法，圣胡安德乌卢阿最后之西班牙守军（1825年）与巴拉达斯登陆（1829年），1828年争议选举与格雷罗，布斯塔曼特政变（1829—1830年），'
      '圣安纳与戈麦斯·法里亚斯之改革，至国会着手集权改制（1835年10月）止。'),
    P(1835, 1846, 'The Centralist Republic', '集权共和国',
      'From the Bases of Reform (23 October 1835): the Siete Leyes and the Supreme Conservative Power (1836), the Texas Revolution (1835–1836), the '
      'Pastry War (1838–1839), the federalist revolts and the secession of Yucatán (1841), the Bases Orgánicas (1843), until the Plan of the '
      'Ciudadela restored the federal constitution (August 1846).',
      '自《改革基础》（1835年10月23日）起：《七部法》与最高保守权（1836年），得克萨斯革命（1835—1836年），糕点战争（1838—1839年），联邦派起事与尤卡坦分离（1841年），'
      '《组织基本法》（1843年），至《城堡计划》恢复联邦宪法（1846年8月）止。'),
    P(1846, 1853, 'The Second Federal Republic and the war with the United States', '第二联邦共和国与美墨战争',
      'From the Plan of the Ciudadela (1846): the Mexican–American War (1846–1848), the fall of Mexico City (14 September 1847) and the Treaty of '
      'Guadalupe Hidalgo (2 February 1848), the reincorporation of Yucatán and the Caste War, Herrera and Arista, until the Plan of the Hospicio '
      'brought Santa Anna back (April 1853).',
      '自《城堡计划》（1846年）起：美墨战争（1846—1848年），墨西哥城陷落（1847年9月14日）与《瓜达卢佩—伊达尔戈条约》（1848年2月2日），尤卡坦重新并入与种姓战争，埃雷拉与'
      '阿里斯塔，至《救济院计划》迎回圣安纳（1853年4月）止。',
      short=('the restored federation and the war', '恢复之联邦与战争')),
    P(1853, 1855, 'Santa Anna\'s dictatorship', '圣安纳之独裁',
      'From Santa Anna\'s return (20 April 1853): rule without a constitution as "Su Alteza Serenísima", the sale of the Mesilla (Gadsden Purchase, '
      '1853–1854), the national anthem (1854), the Revolution of Ayutla, until he left the capital (9–12 August 1855) (D3 a).',
      '自圣安纳复归（1853年4月20日）起：无宪法而以“至尊殿下”统治，出售梅西利亚（加兹登购地，1853—1854年），国歌（1854年），阿尤特拉革命，至其离开首都（1855年8月9—12日）止（D3 a）。',
      short=('Santa Anna\'s last dictatorship', '圣安纳末次独裁')),
    P(1855, 1857, 'The Revolution of Ayutla', '阿尤特拉革命',
      'From the triumph of the Plan of Ayutla (1855): Álvarez\'s and Comonfort\'s interim governments, the Juárez and Lerdo laws, the constituent '
      'Congress and the constitution of 5 February 1857, until Comonfort\'s self-coup under the Plan of Tacubaya (17 December 1857).',
      '自《阿尤特拉计划》胜利（1855年）起：阿尔瓦雷斯与科蒙福特之临时政府，华雷斯法与莱尔多法，制宪国会与1857年2月5日宪法，至科蒙福特依《塔库巴亚计划》自我政变（1857年12月17日）止。',
      short=('the liberal provisional governments', '自由派临时政府')),
    P(1857, 1861, 'The Reform War', '改革战争',
      'From the Plan of Tacubaya (1857): Juárez\'s constitutional government at Guanajuato and Veracruz against the Conservative presidents in Mexico '
      'City (Zuloaga, Miramón), the Reform Laws (1859–1860) and the treaties with the United States (McLane–Ocampo) and Spain (Mon–Almonte), until '
      'the Liberal army entered the capital (25 December 1860) and Juárez returned (11 January 1861) (D4 a).',
      '自《塔库巴亚计划》（1857年）起：华雷斯宪政政府驻瓜纳华托与韦拉克鲁斯，对抗墨西哥城之保守派总统（苏洛阿加、米拉蒙），改革法（1859—1860年）及与美国（麦克莱恩—奥坎波）、'
      '西班牙（蒙—阿尔蒙特）之条约，至自由派军队进入首都（1860年12月25日）、华雷斯返回（1861年1月11日）止（D4 a）。',
      short=('the civil war of the Reform', '改革内战')),
    P(1861, 1867, 'Juárez and the French intervention', '华雷斯与法国干涉',
      'From Juárez\'s return to the capital (1861): the suspension of debt payments, the intervention of France, Britain and Spain, the victory at '
      'Puebla (5 May 1862), the loss of Mexico City (May 1863) and the republic\'s government in the north while Maximilian reigned under French '
      'occupation, until the French withdrew and Querétaro fell (15 May 1867).',
      '自华雷斯返回首都（1861年）起：暂停偿债，法英西三国干涉，普埃布拉之捷（1862年5月5日），失去墨西哥城（1863年5月），法国占领下马克西米利安在位期间共和国政府转驻北方，'
      '至法军撤离、克雷塔罗陷落（1867年5月15日）止。',
      short=('the war against the intervention', '抗击干涉之战')),
    P(1867, 1876, 'The Restored Republic', '共和国恢复时期',
      'From the fall of the Second Empire (1867): Juárez\'s re-election (1867, 1871), the Plan of La Noria, Lerdo de Tejada\'s presidency and the Reform '
      'Laws written into the constitution (1873), the first railway Mexico City–Veracruz (1873), until the Plan of Tuxtepec brought Díaz to power '
      '(November 1876).',
      '自第二帝国倾覆（1867年）起：华雷斯连任（1867年、1871年），《拉诺里亚计划》，莱尔多·德特哈达之总统任期与改革法入宪（1873年），墨西哥城—韦拉克鲁斯首条铁路（1873年），'
      '至《图斯特佩克计划》使迪亚斯掌权（1876年11月）止。',
      short=('Juárez and Lerdo', '华雷斯与莱尔多')),
    P(1876, 1911, 'The Porfiriato', '波菲里奥时期',
      'From Díaz\'s seizure of power (1876): "order and progress", Manuel González\'s term (1880–1884), Díaz re-elected from 1884 with a rubber-stamp '
      'Congress, railways, mines and foreign investment, the rurales and the Yaqui and Maya wars, the Cananea and Río Blanco strikes, until the '
      'Treaty of Ciudad Juárez and Díaz\'s resignation (25 May 1911) (D5 a).',
      '自迪亚斯夺权（1876年）起：“秩序与进步”，曼努埃尔·冈萨雷斯任期（1880—1884年），1884年起迪亚斯连选连任、国会形同橡皮图章，铁路、矿业与外资，乡警与雅基、玛雅之战，'
      '卡纳内亚与里奥布兰科罢工，至《华雷斯城条约》与迪亚斯辞职（1911年5月25日）止（D5 a）。'),
    P(1911, 1913, 'De la Barra and Madero', '德拉巴拉与马德罗',
      'From Díaz\'s resignation (1911): de la Barra\'s interim presidency, Madero\'s election, the Zapatista Plan of Ayala and Orozco\'s rising, until '
      'the Ten Tragic Days and Madero\'s murder (February 1913).',
      '自迪亚斯辞职（1911年）起：德拉巴拉临时总统任期，马德罗当选，萨帕塔派《阿亚拉计划》与奥罗斯科起事，至“悲惨十日”与马德罗遇害（1913年2月）止。',
      short=('the first revolutionary government', '首届革命政府')),
    P(1913, 1914, 'Huerta', '韦尔塔',
      'From Huerta\'s coup (19 February 1913): the Federal Army\'s government, the dissolution of Congress (October 1913), the Constitutionalist '
      'war, the American occupation of Veracruz (April 1914), until Huerta resigned (15 July 1914) (D6 a).',
      '自韦尔塔政变（1913年2月19日）起：联邦军之政府，解散国会（1913年10月），护宪战争，美国占领韦拉克鲁斯（1914年4月），至韦尔塔辞职（1914年7月15日）止（D6 a）。',
      short=('the military government', '军政府')),
    P(1914, 1917, 'The Constitutionalists and the Convention', '护宪派与国民大会',
      'From Huerta\'s fall (1914): the Treaties of Teoloyucan, Carranza as First Chief in charge of the executive, the Convention of Aguascalientes '
      'and its presidents with Villa and Zapata (D7 a), the war of the factions and Celaya (1915), the Querétaro congress and the constitution of '
      '5 February 1917, until Carranza took office as constitutional president (1 May 1917).',
      '自韦尔塔倒台（1914年）起：《特奥洛尤坎条约》，卡兰萨以第一首领兼掌行政，阿瓜斯卡连特斯国民大会及其总统与比利亚、萨帕塔（D7 a），派系战争与塞拉亚之战（1915年），'
      '克雷塔罗制宪会议与1917年2月5日宪法，至卡兰萨就任宪政总统（1917年5月1日）止。',
      short=('the war of the factions', '派系战争')),
    P(1917, 1929, 'The constitutional presidents of the Revolution', '革命之宪政总统',
      'From Carranza\'s inauguration (1917): the constitution of 1917, the Plan of Agua Prieta and Carranza\'s death (1920), Obregón and Calles, the '
      'de la Huerta rebellion (1923–1924), the Cristero War (1926–1929) and Obregón\'s assassination as president-elect (1928), until the National '
      'Revolutionary Party was founded (4 March 1929).',
      '自卡兰萨就职（1917年）起：1917年宪法，《阿瓜普列塔计划》与卡兰萨之死（1920年），奥夫雷贡与卡列斯，德拉韦尔塔叛乱（1923—1924年），基督战争（1926—1929年）与当选总统'
      '奥夫雷贡遇刺（1928年），至国民革命党成立（1929年3月4日）止。'),
    P(1929, 1946, 'The PNR and the PRM', '国民革命党与墨西哥革命党',
      'From the founding of the National Revolutionary Party (1929): the Maximato under Calles (D9 a), Cárdenas\'s land reform and the oil '
      'expropriation (1938), the Party of the Mexican Revolution (1938), Ávila Camacho and the war with the Axis (1942), until the party became '
      'the PRI (18 January 1946) (D8 a).',
      '自国民革命党成立（1929年）起：卡列斯之最高领袖时期（D9 a），卡德纳斯之土地改革与石油国有化（1938年），墨西哥革命党（1938年），阿维拉·卡马乔与对轴心国宣战（1942年），'
      '至该党改组为革命制度党（1946年1月18日）止（D8 a）。'),
    P(1946, 1982, 'The PRI and the Mexican miracle', '革命制度党与墨西哥奇迹',
      'From the founding of the PRI (1946): civilian presidents chosen by the "dedazo", import-substituting growth of about 6% a year, women\'s '
      'suffrage (1953), the Tlatelolco massacre (1968) and the Dirty War, the oil boom, until the debt crisis (August 1982) (D8 a).',
      '自革命制度党成立（1946年）起：由“指定”产生之文人总统，年约6%之进口替代增长，妇女选举权（1953年），特拉特洛尔科屠杀（1968年）与“肮脏战争”，石油繁荣，至债务危机'
      '（1982年8月）止（D8 a）。',
      long=('no change of government type from 1929 to 2000; split at the PRI\'s foundation and the debt crisis', '1929至2000年政体未变；于革命制度党成立与债务危机处分段')),
    P(1982, 2000, 'Crisis, reform and the opening', '危机、改革与开放',
      'From the debt crisis (1982): austerity and privatisation, the disputed election of 1988, NAFTA and the Zapatista rising (1 January 1994), '
      'the peso crisis, the autonomous electoral institute (1996) and the opposition\'s majority in the Chamber (1997), until the PRI lost the '
      'presidency (2 July 2000) (D8 a).',
      '自债务危机（1982年）起：紧缩与私有化，1988年争议选举，北美自由贸易协定与萨帕塔起义（1994年1月1日），比索危机，自主选举机构（1996年）与反对派赢得众议院多数（1997年），'
      '至革命制度党失去总统职位（2000年7月2日）止（D8 a）。'),
    P(2000, '', 'The democratic republic since 2000', '2000年以来之民主共和国',
      'From the election of 2000: alternation between the PAN, the PRI and Morena, the war on the cartels (from 2006), López Obrador\'s presidency and '
      'the judicial reform (2024), and Claudia Sheinbaum since 1 October 2024; in office in November 2026.',
      '自2000年选举起：国家行动党、革命制度党与国家复兴运动轮替执政，打击贩毒集团之战（2006年起），洛佩斯·奥夫拉多尔之总统任期与司法改革（2024年），以及2024年10月1日起之'
      '克劳迪娅·辛鲍姆；2026年11月仍在任。')],
    source=SRC[MEX], reason='S359: eighteen phases by government type')

d.set_polity(YUC, source=SRC[YUC], enwiki='Republic of Yucatán', wikidata='Q671658', founder_en='Miguel Barbachano',
             founder_zh='米格尔·巴尔巴查诺')
d.set_span(YUC, 1, start=1841, end=1843, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[YUC], drop_phases=True,
    note_en=TAG[0] + 'The Republic of Yucatán: the peninsula (Mérida, Campeche, Valladolid, Izamal, Tekax) under its constitution of 31 March 1841. '
    'Independence movement from 16 March 1841, Act of Independence of the Legislative Chamber on 1 October 1841 (S51). Nominal start: 1840 (Imán\'s '
    'federalist rising at Valladolid and Mérida, February 1840, which restored the federal constitution in Yucatán against the Centralist '
    'Republic; the first Republic of Yucatán of May–December 1823 joined the federation, X1574). Santa Anna\'s invasion was beaten before Mérida '
    '(24 April 1843); the conventions of 5 and 15 December 1843 brought Yucatán back into Mexico with its own government, laws and revenue, the '
    'start of a dependency gap (§3.3a; D10 a).',
    note_zh=TAG[1] + '尤卡坦共和国：依1841年3月31日宪法治理之半岛（梅里达、坎佩切、巴利亚多利德、伊萨马尔、特卡克斯）。1841年3月16日起独立运动，1841年10月1日立法院'
    '通过独立法案（S51）。名义起始：1840年（1840年2月伊曼于巴利亚多利德与梅里达之联邦派起事，于尤卡坦恢复联邦宪法以对抗集权共和国；1823年5—12月之第一尤卡坦共和国加入联邦，'
    'X1574）。圣安纳之入侵于梅里达城下败退（1843年4月24日）；1843年12月5日与15日之协定使尤卡坦保留本地政府、法律与税收而重归墨西哥，是为依附中断之始（§3.3a；D10 a）。')
d.set_span(YUC, 2, start=1846, end=1848, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[YUC],
    note_en='After a gap (1843–1846: the dependency under the conventions of December 1843, annulled by Mexico in 1844–1845), the Assembly of '
    'Yucatán re-declared independence on 1 January 1846; the same republic and its governors continued (§3.3a). Yucatán stayed neutral in the '
    'war with the United States; Campeche\'s party under Barret declared for Mexico (1847) and the Caste War broke out (30 July 1847); Barbachano, '
    'needing Mexican aid, decreed the reincorporation on 17 August 1848. The republic did not live on after the reincorporation, so no later end '
    'is recorded. ' + TAG[0].rstrip(': ') + '.',
    note_zh='经中断（1843—1846年：依1843年12月协定之依附，墨西哥于1844—1845年废止该协定）后，尤卡坦议会于1846年1月1日再度宣布独立；同一共和国及其首长延续（§3.3a）。'
    '尤卡坦于美墨战争中保持中立；巴雷特之坎佩切派宣布归附墨西哥（1847年），种姓战争爆发（1847年7月30日）；巴尔巴查诺急需墨西哥援助，于1848年8月17日宣布重新并入。'
    '重新并入后共和国未延续，故不另记其后之终止。' + TAG[1].rstrip('：') + '。')
for ph in sorted(d.phases(YUC), key=lambda p: int(p['start'])):
    if ph['start'] == '1841':
        d.set_phase(ph['phase_id'], source=SRC[YUC], name_en='The first independence', name_zh='第一次独立',
                    note_en='Short phase: the republic before the conventions. From the Act of Independence (1841): the constitution of 1841 with the amparo '
                    'and religious freedom, the treaties of November 1841 rejected by Santa Anna, the Mexican blockade and invasion (1842–1843) beaten before '
                    'Mérida, until the conventions of December 1843 (D10 a).',
                    note_zh='短阶段：协定前之共和国。自独立法案（1841年）起：载有保护令与宗教自由之1841年宪法，1841年11月条约遭圣安纳拒绝，墨西哥之封锁与入侵（1842—1843年）'
                    '于梅里达城下败退，至1843年12月协定止（D10 a）。')
    else:
        d.set_phase(ph['phase_id'], source=SRC[YUC], name_en='The second independence and the Caste War', name_zh='第二次独立与种姓战争',
                    note_en='Short phase: the republic between the gap and the reincorporation. From the declaration of 1 January 1846: neutrality in the '
                    'war with the United States, the civil war of Mérida and Campeche (1846–1847), the Caste War from July 1847 and the offer of '
                    'sovereignty to the United States, Britain and Spain (1848), until the reincorporation (17 August 1848) (D10 a).',
                    note_zh='短阶段：中断与重新并入之间之共和国。自1846年1月1日宣言起：美墨战争中之中立，梅里达与坎佩切之内战（1846—1847年），1847年7月起之种姓战争'
                    '与向美、英、西三国献出主权（1848年），至重新并入（1848年8月17日）止（D10 a）。')
PH[YUC] = [p['phase_id'] for p in sorted(d.phases(YUC), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 3. adds: Chan Santa Cruz (C037; D11 a) and the Yaqui under Cajeme (C038; D14 a)
KG = ('Admitted under the Kīngitanga reading of I1 and I3 (S147 R3 a; v1.57): an indigenous government that proclaimed its own ruler and '
      'institutions and held a territory where the state\'s law did not run, for about a year. ',
      '依I1与I3之基塔昂阿解读（S147 R3 a；v1.57）列入：原住民政府自立统治者与制度，据有国家法律不及之领土约一年以上。')
CSC = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Chan Santa Cruz', name_zh='昌圣克鲁斯', qualifier_en='Maya state of the '
                               'Speaking Cross', qualifier_zh='会说话的十字架之玛雅国', founder_en='José María Barrera', founder_zh='何塞·玛丽亚·巴雷拉',
                               present_day_codes='MEX', enwiki='Chan Santa Cruz', wikidata='Q1061582'),
    spans=[dict(start=1850, end=1901, start_precision=CA, end_precision=XA, certainty=PB, source=CSRC,
                note_en=TAG[0] + KG[0] + 'The Cruzoob ("people of the Cross") of the Caste War founded the shrine town of Noh Kah Balam Nah Chan Santa '
                'Cruz about 1850 (WorldStatesmen: October 1850), after José María Barrera\'s Speaking Cross and the "Proclamation of Juan de la Cruz" '
                '(1849–1850). Nominal start: 1847 (the rising of the eastern Maya under Cecilio Chi and Jacinto Pat, 30 July 1847, whose generals '
                'WorldStatesmen lists from that year; the rebels then held no fixed territory or seat, D11 a). The state held the south and centre of '
                'modern Quintana Roo, with Bacalar (taken 1858), Tulum and Chun Pom, under generals and, in 1858–1868, the Patrons of the Cross; Britain '
                'treated it as de facto independent and traded with it through British Honduras until the Spenser–Mariscal treaty (1893). Mexican '
                'troops occupied Chan Santa Cruz on 4 May 1901. Nominal end: 1935 (guerrilla resistance under the later governors and General '
                'Francisco May, who re-occupied the town in 1915–1918 and signed a peace with Mexico in 1935). Evidence tier A (I4 v1.24): '
                'contemporary Mexican, British and Maya records.',
                note_zh=TAG[1] + KG[1] + '种姓战争中之克鲁索布（“十字架之民”）约于1850年建立圣地城镇诺卡巴兰纳昌圣克鲁斯（WorldStatesmen：1850年10月），先有何塞·玛丽亚·巴雷拉之'
                '会说话的十字架与“胡安·德拉克鲁斯宣言”（1849—1850年）。名义起始：1847年（1847年7月30日塞西利奥·奇与哈辛托·帕特领导之东部玛雅人起事，WorldStatesmen自是年列其将领；'
                '起事者其时无固定领土与驻地，D11 a）。该国据有今金塔纳罗奥州南部与中部，含巴卡拉尔（1858年攻取）、图卢姆与春蓬，由将领统治，1858—1868年由十字架守护者统治；英国视其为'
                '事实独立，经英属洪都拉斯与之贸易，至《斯潘塞—马里斯卡尔条约》（1893年）。1901年5月4日墨西哥军队占领昌圣克鲁斯。名义终止：1935年（其后诸首领与弗朗西斯科·梅将军之游击抵抗，'
                '梅于1915—1918年重占该城，1935年与墨西哥议和）。证据等级A（I4 v1.24）：同时代之墨西哥、英国与玛雅文献。')],
    phases=[P(1850, 1858, 'The Speaking Cross and its generals', '会说话的十字架与其将领',
              'From the founding of the shrine town (c. 1850): Barrera and the Speaking Cross, the generals Florentino Chan and José Venancio Pec, the '
              'Yucatecan raids on the shrine (1851–1852), the years without an overall leader (1853–1856) and the Mexican declaration of the war\'s end '
              '(1855), Claudio Novelo, until Venancio Puc took the Cross (January 1858) (D11 a).',
              '自圣地城镇建立（约1850年）起：巴雷拉与会说话的十字架，将领弗洛伦蒂诺·陈与何塞·维南西奥·佩克，尤卡坦对圣地之袭击（1851—1852年），无总首领之年（1853—1856年）'
              '与墨西哥宣布战争结束（1855年），克劳迪奥·诺韦洛，至维南西奥·普克执掌十字架（1858年1月）止（D11 a）。',
              short=('the founding years under the generals', '将领统治下之建国年代')),
            P(1858, 1868, 'The Patrons of the Cross', '十字架守护者时期',
              'From Venancio Puc\'s accession as Tatich (1858): the capture of Bacalar (February 1858) and the trade with British Honduras, Dionisio '
              'Zapata\'s coup and death (1863–1864), Bonifacio Novelo, until his death (June 1868) (D11 a).',
              '自维南西奥·普克就任塔蒂奇（1858年）起：攻取巴卡拉尔（1858年2月）与同英属洪都拉斯之贸易，迪奥尼西奥·萨帕塔之政变与身死（1863—1864年），博尼法西奥·诺韦洛，'
              '至其去世（1868年6月）止（D11 a）。',
              short=('the theocratic rule of the Tatich', '塔蒂奇之神权统治')),
            P(1868, 1901, 'The governors of Chan Santa Cruz', '昌圣克鲁斯诸首领',
              'From Crescencio Poot (1868): the generals ruling with the Cross, the treaty negotiations sponsored by Britain, the Spenser–Mariscal '
              'treaty (1893) that closed the border trade, Felipe Yama, until the Mexican army under Bravo occupied the town (4 May 1901) (D11 a).',
              '自克雷森西奥·波特（1868年）起：与十字架共治之将领，英国斡旋之条约谈判，关闭边境贸易之《斯潘塞—马里斯卡尔条约》（1893年），费利佩·亚马，至布拉沃率墨西哥军队占领该城'
              '（1901年5月4日）止（D11 a）。')],
    ratings={}, source=CSRC)
YAQ = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='Yaqui Nation', name_zh='雅基族国', qualifier_en='under Cajeme',
                               qualifier_zh='卡赫梅时期', founder_en='Cajeme (José María Leyva)', founder_zh='卡赫梅（何塞·玛丽亚·莱瓦）', present_day_codes='MEX'),
    spans=[dict(start=1875, end=1886, start_precision=XA, end_precision=XA, certainty=PB, source=CSRC,
                note_en=TAG[0] + KG[0] + 'The eight Yaqui towns of the Yaqui river (Cócorit, Bácum, Tórim, Vícam, Pótam, Ráhum, Huírivis, Belem) under '
                'José María Leyva, Cajeme, whom the governor of Sonora had named alcalde mayor of the Yaqui (1874). At the end of 1875 he joined the '
                'opposition to Governor Pesqueira, united the towns under his own will and took the title of captain-general of the Yaqui and Mayo '
                'rivers; he kept them "independent of the domination of the whites, with their own government and authorities" (Corral), with '
                'courts, taxes on the river traffic and an army, and Sonora\'s officials and troops stayed out of the valley until the federal '
                'campaigns of 1885 (D14 a: a government with its own ruler and institutions over a defined territory for about a decade; it did not '
                'claim a place in the Mexican order, unlike the pacíficos, X1591). The towns\' own governors under the mission and republican '
                'regimes were not a common government, so the start is not earlier. Ends 1886: the fall of the forts of El Añil (near Vícam) and Buatachive (May '
                '1886) to General Martínez. Nominal end: 1887 (Cajeme captured at San José de Guaymas and executed at Cócorit, 25 April 1887; Tetabiate\'s '
                'guerrilla continued in the Bacatete to 1897–1901 without the towns, X1573). No enwiki article of its own (the leader\'s and the '
                'wars\' articles): enwiki left blank (S312a). Evidence tier A (I4 v1.24): contemporary Mexican records (Corral\'s biography of 1887).',
                note_zh=TAG[1] + KG[1] + '雅基河之雅基八镇（科科里特、巴昆、托里姆、维坎、波塔姆、拉乌姆、维里维斯、贝伦），由何塞·玛丽亚·莱瓦（卡赫梅）统治；索诺拉州长曾任命其为'
                '雅基区长（1874年）。1875年末，其加入反对佩斯克伊拉州长之阵营，以己意统合诸镇，自称雅基与马约河总首领；其使诸镇“独立于白人统治之外，有本身之政府与官长”（科拉尔），'
                '设法庭、对河运征税并有军队，索诺拉官员与军队不入河谷，至1885年联邦征讨（D14 a：有本身统治者与制度之政府，据有明确领土约十年；与“和平派”不同，其不主张属于墨西哥体制，'
                'X1591）。传教与共和制度下各镇自有之首长并非共同政府，故起始不提前。1886年终：阿尼尔（近维坎）与布阿塔奇韦要塞于1886年5月陷落于马丁内斯将军。名义终止：1887年（卡赫梅于'
                '瓜伊马斯之圣何塞被俘，1887年4月25日于科科里特被处决；特塔维亚特之游击战于巴卡特特山中延续至1897—1901年，然已无诸镇，X1573）。无本身之英文维基条目（仅有人物与战争条目）：'
                'enwiki留空（S312a）。证据等级A（I4 v1.24）：同时代墨西哥文献（科拉尔1887年之传记）。')],
    phases=[P(1875, 1886, 'Cajeme\'s captaincy-general', '卡赫梅之总首领时期',
              'From the rising of late 1875: Cajeme\'s rule over the eight towns, the peace and prosperity of the valley to 1882, the war with Sonora and '
              'the federal army, El Nopalero (1885), until the fall of El Añil and Buatachive (May 1886) (D14 a).',
              '自1875年末起事起：卡赫梅统治八镇，河谷至1882年之和平与繁荣，与索诺拉及联邦军之战争，埃尔诺帕莱罗之战（1885年），至阿尼尔与布阿塔奇韦陷落（1886年5月）止（D14 a）。')],
    ratings={}, source=CSRC)
NEW = (CSC, YAQ)
ALL = OLD + NEW
SRC[CSC] = CSRC
SRC[YAQ] = CSRC
PH[CSC] = [p['phase_id'] for p in sorted(d.phases(CSC), key=lambda p: int(p['start']))]
PH[YAQ] = [p['phase_id'] for p in sorted(d.phases(YAQ), key=lambda p: int(p['start']))]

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
    parts = dr.split(' – ')
    if len(parts) == 1:
        return zd(parts[0])
    if parts[1] == '':
        return zd(parts[0]) + '起'
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
PRES, RG, EMPR, FC, JM, GY, TAT, GCS, CGY = ('title.president', 'title.president_of_the_regency', 'title.emperor',
    'title.first_chief_of_the_constitutionalist_army', 'title.jefe_maximo', 'title.governor_of_yucatan', 'title.tatich',
    'title.governor_of_chan_santa_cruz', 'title.captain_general_of_the_yaqui')
LAB = {PRES: ('President', '总统'), RG: ('President of the Regency', '摄政委员会主席'), EMPR: ('Emperor', '皇帝'),
       FC: ('First Chief of the Constitutionalist Army in charge of the executive', '护宪军第一首领兼掌行政'),
       JM: ('Jefe Máximo, effective ruler', '最高领袖，实际统治者'), GY: ('Governor', '首长'), TAT: ('Patron of the Cross (Tatich)', '十字架守护者（塔蒂奇）'),
       GCS: ('Governor and general', '首领兼将军'), CGY: ('Captain-general of the Yaqui and Mayo', '雅基与马约河总首领')}
def note(title, acting, dr, xen, xzh):
    en_, zh_ = LAB[title]
    if acting == T:
        en_, zh_ = 'Acting ' + en_[0].lower() + en_[1:], '代理' + zh_
    dre = ('from ' + dr[:-3]) if dr.endswith(' – ') else dr
    nen = f'{en_}, {dre}' + (f'; {xen}' if xen else '')
    nzh = f'{zh_}，{zr(dr)}' + (f'；{xzh}' if xzh else '')
    return nen, nzh
def chk(pid_, rid, s, e, acting, cert, title, dr, xen='', xzh='', role=None, sp=XA, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    nen, nzh = note(title, acting, dr, xen, xzh)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=XA if e != '' else '', is_acting=acting,
                certainty=cert, title_id=title, note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, acting, cert, title, dr, xen='', xzh='', role='head_of_state', sp=XA, ep=XA, nen=None, nzh=None, **f):
    global N_ADD
    if nen is None:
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
U1 = 'under a month, not entered (W1 acting rule)'
U1Z = '不足一个月，不录'

# --- the First Empire (enwiki "List of heads of state of Mexico" against WorldStatesmen "Mexico")
chk(EMP, 'R017295', 1821, 1822, F, CT, RG, '28 September 1821 – 18 May 1822', 'president of the First Regency (with O\'Donojú, d. 8 October 1821, '
    'Bárcena, Yáñez and Velázquez de León) and of the Second Regency from 11 April 1822 (D1 a); WorldStatesmen: president of the Provisional '
    'Governing Junta from 24 August 1821', '第一摄政委员会主席（同列者奥多诺胡，1821年10月8日卒，巴尔塞纳、亚涅斯与贝拉斯克斯·德莱昂），1822年4月11日起为第二摄政委员会主席'
    '（D1 a）；WorldStatesmen：1821年8月24日起任临时执政委员会主席')
chk(EMP, 'R017296', 1822, 1823, F, CT, EMPR, '19 May 1822 – 19 March 1823', 'proclaimed by Congress on 19 May, crowned 21 July 1822; abdicated '
    '(WorldStatesmen to 29 March 1823)', '5月19日由国会拥立，1822年7月21日加冕；退位（WorldStatesmen作至1823年3月29日）', role='monarch')

# --- the United Mexican States
ROWS = [
    ('R017333', 1824, 1829, F, CT, PRES, '10 October 1824 – 31 March 1829', 'the first constitutional president, the only one to finish his term '
     'for decades (WorldStatesmen to 1 April 1829)', '首任宪政总统，数十年间唯一任满者（WorldStatesmen作至1829年4月1日）'),
    ('R017334', 1829, 1829, F, CT, PRES, '1 April – 17 December 1829', 'named by Congress after the "resignation" of the president-elect Gómez Pedraza; '
     'left to fight the Jalapa rising (WorldStatesmen: deposed 4 February 1830); Bocanegra (17–23 December) and the triumvirate of Vélez, Quintanar '
     'and Alamán (23–31 December) ' + U1, '当选总统戈麦斯·佩德拉萨“辞职”后由国会任命；离职讨伐哈拉帕起事（WorldStatesmen：1830年2月4日被废）；博卡内格拉（12月17—23日）与'
     '贝莱斯、金塔纳尔、阿拉曼三人执政（12月23—31日）' + U1Z),
    ('R017335', 1830, 1832, F, CT, PRES, '1 January 1830 – 13 August 1832', 'vice-president, assumed the presidency after the conservative coup '
     'against Guerrero (WorldStatesmen: acting, nominally for Guerrero to 4 February 1830)', '副总统，于推翻格雷罗之保守派政变后执掌总统职（WorldStatesmen：代理，'
     '至1830年2月4日名义上代格雷罗）'),
    ('R017336', 1832, 1832, T, CT, PRES, '14 August – 24 December 1832', 'interim, appointed by Congress while Bustamante fought Santa Anna\'s '
     'rising', '临时，布斯塔曼特讨伐圣安纳起事期间由国会任命'),
    ('R017337', 1832, 1833, F, CT, PRES, '24 December 1832 – 31 March 1833', 'completed the term he had been elected to in 1828', '完成其1828年当选之任期'),
    ('R017338', 1833, 1833, T, CT, PRES, '1 April – 16 May 1833', 'vice-president, in charge of the executive in place of the president-elect Santa '
     'Anna; Santa Anna (16 May – 3 June, 18 June – 5 July) and Gómez Farías (3–18 June) ' + U1, '副总统，代当选总统圣安纳执掌行政；圣安纳（5月16日—6月3日、6月18日—'
     '7月5日）与戈麦斯·法里亚斯（6月3—18日）' + U1Z),
    ('R017339', 1833, 1833, T, CT, PRES, '5 July – 27 October 1833', 'vice-president, second time in charge of the executive', '副总统，第二次执掌行政'),
    ('R017340', 1833, 1833, F, CT, PRES, '27 October – 15 December 1833', 'the constitutional president, alternating with the vice-president',
     '宪政总统，与副总统交替执政'),
    ('R017341', 1833, 1834, T, CT, PRES, '16 December 1833 – 24 April 1834', 'vice-president, third time in charge; the liberal reforms', '副总统，第三次执掌；'
     '自由派改革'),
    ('R017342', 1834, 1835, F, CT, PRES, '24 April 1834 – 27 January 1835', 'cancelled the liberal reforms; Congress dismissed Gómez Farías as '
     'vice-president (27 January 1835); Santa Anna stayed titular president to 1837 (WorldStatesmen)', '废止自由派改革；国会罢免戈麦斯·法里亚斯副总统职'
     '（1835年1月27日）；圣安纳名义上任总统至1837年（WorldStatesmen）'),
    ('R017755', 1835, 1836, F, CT, PRES, '28 January 1835 – 27 February 1836', 'interim, appointed by Congress; left office ill and died three days '
     'later (WorldStatesmen: acting for Santa Anna)', '临时，国会任命；因病去职，三日后卒（WorldStatesmen：代圣安纳）'),
    ('R017756', 1836, 1837, F, CT, PRES, '27 February 1836 – 19 April 1837', 'interim to complete the term; the Siete Leyes enacted', '临时，完成任期；'
     '颁行《七部法》'),
    ('R017757', 1837, 1839, F, CT, PRES, '19 April 1837 – 18 March 1839', 'elected in 1837 for eight years under the Siete Leyes', '依《七部法》于1837年当选，任期八年'),
    ('R017758', 1839, 1839, T, CT, PRES, '18 March – 10 July 1839', 'interim, appointed by the Supreme Conservative Power while Bustamante fought the '
     'federalists; Bravo (10–19 July) ' + U1, '临时，布斯塔曼特讨伐联邦派期间由最高保守权任命；布拉沃（7月10—19日）' + U1Z),
    ('R017759', 1839, 1841, F, CT, PRES, '19 July 1839 – 22 September 1841', 'resumed the presidency; Echeverría (22 September – 10 October 1841) ' + U1,
     '复任总统；埃切维里亚（1841年9月22日—10月10日）' + U1Z),
    ('R017760', 1841, 1842, F, CT, PRES, '10 October 1841 – 26 October 1842', 'provisional president named by the Junta of Representatives of the '
     'Departments under the Bases of Tacubaya', '依《塔库巴亚基础》由各省代表委员会任命之临时总统'),
    ('R017761', 1842, 1843, T, CT, PRES, '26 October 1842 – 4 March 1843', 'substitute named by Santa Anna', '圣安纳所任之代行总统'),
    ('R017762', 1843, 1843, F, CT, PRES, '4 March – 4 October 1843', 'provisional, resumed; the Bases Orgánicas', '临时，复任；《组织基本法》'),
    ('R017763', 1843, 1844, T, CT, PRES, '4 October 1843 – 4 June 1844', 'interim, named by Santa Anna', '临时，圣安纳所任'),
    ('R017764', 1844, 1844, F, CT, PRES, '4 June – 12 September 1844', 'elected constitutional president by Congress (2 January 1844); Herrera '
     '(12–21 September) ' + U1, '由国会选为宪政总统（1844年1月2日）；埃雷拉（9月12—21日）' + U1Z),
    ('R017765', 1844, 1844, T, CT, PRES, '21 September – 6 December 1844', 'interim again; arrested for trying to dissolve Congress', '再任临时；'
     '因图谋解散国会被捕'),
    ('R017766', 1844, 1845, F, CT, PRES, '6 December 1844 – 30 December 1845', 'interim, then constitutional president elected by the Senate',
     '先临时，后由参议院选为宪政总统'),
    ('R017767', 1845, 1846, F, CT, PRES, '31 December 1845 – 28 July 1846', 'took power by coup against Herrera; interim president from 12 June '
     '1846; Bravo (28 July – 4 August) ' + U1, '以政变推翻埃雷拉而掌权；1846年6月12日起任临时总统；布拉沃（7月28日—8月4日）' + U1Z),
    ('R018270', 1846, 1846, F, CT, PRES, '5 August – 23 December 1846', 'provisional, after the Plan of the Ciudadela; restored the constitution of 1824',
     '依《城堡计划》任临时总统；恢复1824年宪法'),
    ('R018271', 1846, 1847, T, CT, PRES, '23 December 1846 – 21 March 1847', 'vice-president in charge while Santa Anna commanded against the '
     'invasion; Santa Anna (21 March – 2 April) ' + U1, '圣安纳率军抗击入侵期间以副总统执掌；圣安纳（3月21日—4月2日）' + U1Z),
    ('R018272', 1847, 1847, F, CT, PRES, '2 April – 20 May 1847', 'substitute president appointed by Congress, which abolished the vice-presidency',
     '国会废除副总统职后任命之代行总统'),
    ('R018273', 1847, 1847, F, CT, PRES, '20 May – 15 September 1847', 'interim president elected by Congress (December 1846), resumed; resigned after '
     'the fall of Mexico City', '国会选出之临时总统（1846年12月），复任；墨西哥城陷落后辞职'),
    ('R018274', 1847, 1847, F, CT, PRES, '16 September – 13 November 1847', 'as president of the Supreme Court, at Querétaro (WorldStatesmen: from 22 '
     'September)', '以最高法院院长身份，驻克雷塔罗（WorldStatesmen作9月22日起）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(MEX, rid, s, e, act, cert, title, dr, xen, xzh)
add(MEX, 'Pedro María de Anaya', '佩德罗·玛丽亚·德阿纳亚', 1847, 1848, F, CT, PRES, '13 November 1847 – 8 January 1848', 'interim, elected by Congress; '
    'resigned rather than cede territory', '临时，国会选出；不愿割地而辞职')
add(MEX, 'Manuel de la Peña y Peña', '曼努埃尔·德拉佩尼亚—佩尼亚', 1848, 1848, F, CT, PRES, '8 January – 3 June 1848', 'provisional (interim from 15 May '
    '1848); signed the Treaty of Guadalupe Hidalgo', '临时（1848年5月15日起为暂代）；签署《瓜达卢佩—伊达尔戈条约》')
ROWS = [
    ('R018275', 1848, 1851, F, CT, PRES, '3 June 1848 – 15 January 1851', 'constitutional president; handed over to his elected successor',
     '宪政总统；将职位移交当选之继任者'),
    ('R018276', 1851, 1853, F, CT, PRES, '15 January 1851 – 5 January 1853', 'resigned when Congress refused him powers against the Plan of the Hospicio',
     '国会拒绝授其讨伐《救济院计划》之权力而辞职'),
    ('R018277', 1853, 1853, F, CT, PRES, '6 January – 7 February 1853', 'interim, as president of the Supreme Court', '临时，以最高法院院长身份'),
    ('R018278', 1853, 1853, F, CT, PRES, '8 February – 20 April 1853', 'provisional, "depository of the Supreme Executive Power" (WorldStatesmen)',
     '临时，“最高行政权之受托人”（WorldStatesmen）'),
    ('R018279', 1853, 1855, F, CT, PRES, '20 April 1853 – 12 August 1855', 'sworn as president, ruled as dictator styled "His Most Serene Highness" '
     '(D3 a)', '宣誓就任总统，以“至尊殿下”之称独裁统治（D3 a）'),
    ('R018281', 1855, 1855, F, CT, PRES, '4 October – 11 December 1855', 'interim, chosen by a council of the states\' representatives after the '
     'Revolution of Ayutla', '阿尤特拉革命后由各州代表会议推选之临时总统'),
    ('R018282', 1855, 1858, F, CT, PRES, '11 December 1855 – 21 January 1858', 'interim (substitute for Álvarez), constitutional president from 1 '
     'December 1857; his self-coup under the Plan of Tacubaya (17 December 1857) cost him the office', '临时（代阿尔瓦雷斯），1857年12月1日起任宪政总统；'
     '其依《塔库巴亚计划》之自我政变（1857年12月17日）使其失职'),
    ('R018285', 1858, 1872, F, CT, PRES, '19 January 1858 – 18 July 1872', 'as president of the Supreme Court, constitutional interim president from '
     'the self-coup; his government at Guanajuato, Veracruz (May 1858 – January 1861), Mexico City (January 1861 – May 1863) and in the north '
     'during the French intervention; elected 1861, term extended 1865, re-elected 1867 and 1871; died in office (D4 a)', '以最高法院院长身份，自政变起任'
     '宪政临时总统；其政府驻瓜纳华托、韦拉克鲁斯（1858年5月—1861年1月）、墨西哥城（1861年1月—1863年5月），法国干涉期间转驻北方；1861年当选，1865年延任，1867年与1871年连任；'
     '在任去世（D4 a）'),
    ('R018283', 1858, 1858, F, DP, PRES, '21 January – 23 December 1858', 'Conservative president in Mexico City under the Plan of Tacubaya, beside '
     'Juárez\'s constitutional government (D4 a); enwiki from 11 January 1858; Robles Pezuela (24 December 1858 – 21 January 1859), Salas and '
     'Zuloaga again (January 1859) ' + U1, '依《塔库巴亚计划》驻墨西哥城之保守派总统，与华雷斯宪政政府并立（D4 a）；英文维基作1858年1月11日起；罗夫莱斯·佩苏埃拉'
     '（1858年12月24日—1859年1月21日）、萨拉斯与苏洛阿加再任（1859年1月）' + U1Z),
    ('R018286', 1859, 1860, F, DP, PRES, '2 February 1859 – 24 December 1860', 'Conservative president in Mexico City, substitute for Zuloaga, then '
     'interim; Pavón (13–15 August 1860) ' + U1 + '; defeated at Calpulalpan (22 December 1860) (D4 a)', '驻墨西哥城之保守派总统，先代苏洛阿加，后为临时；帕翁'
     '（1860年8月13—15日）' + U1Z + '；于卡尔普拉尔潘战败（1860年12月22日）（D4 a）'),
    ('R018919', 1872, 1876, F, CT, PRES, '19 July 1872 – 20 November 1876', 'interim as president of the Supreme Court, elected 1872; ousted by the '
     'Plan of Tuxtepec (WorldStatesmen to 28 November 1876, in dissidence to 25 January 1877)', '以最高法院院长身份暂代，1872年当选；为《图斯特佩克计划》'
     '所逐（WorldStatesmen作至1876年11月28日，异议至1877年1月25日）'),
    ('R018920', 1876, 1876, F, DP, PRES, '26 October – 28 November 1876', 'as president of the Supreme Court, voided Lerdo\'s re-election and claimed the '
     'presidency at Guanajuato (WorldStatesmen: in dissidence to 17 January 1877)', '以最高法院院长身份宣布莱尔多连任无效，于瓜纳华托自称总统（WorldStatesmen：'
     '异议至1877年1月17日）'),
    ('R018922', 1876, 1880, F, CT, PRES, '28 November 1876 – 30 November 1880', 'general-in-chief in charge of the executive, then interim, '
     'constitutional president from 5 May 1877 (D5 a)', '总司令兼掌行政，后为临时，1877年5月5日起任宪政总统（D5 a）'),
    ('R018921', 1876, 1877, T, CT, PRES, '6 December 1876 – 17 February 1877', 'substitute named by Díaz while he fought the supporters of Lerdo and '
     'Iglesias', '迪亚斯讨伐莱尔多与伊格莱西亚斯支持者期间所任之代行总统'),
    ('R018923', 1880, 1884, F, CT, PRES, '1 December 1880 – 30 November 1884', 'Díaz\'s chosen successor (D5 a)', '迪亚斯选定之继任者（D5 a）'),
    ('R018924', 1884, 1911, F, CT, PRES, '1 December 1884 – 25 May 1911', 're-elected 1888–1910; resigned under the Treaty of Ciudad Juárez (D5 a)',
     '1888—1910年连任；依《华雷斯城条约》辞职（D5 a）'),
    ('R018925', 1911, 1911, F, CT, PRES, '25 May – 5 November 1911', 'interim under the Treaty of Ciudad Juárez', '依《华雷斯城条约》任临时总统'),
    ('R018926', 1911, 1913, F, CT, PRES, '6 November 1911 – 19 February 1913', 'elected 1911; overthrown in the Ten Tragic Days and murdered; '
     'Lascuráin (about 45 minutes) ' + U1, '1911年当选；于“悲惨十日”被推翻并遇害；拉斯库赖因（约45分钟）' + U1Z),
    ('R018927', 1913, 1914, F, CT, PRES, '19 February 1913 – 15 July 1914', 'took power by coup; Carvajal (15 July – 13 August 1914) ' + U1 + ' (D6 a)',
     '以政变掌权；卡瓦哈尔（1914年7月15日—8月13日）' + U1Z + '（D6 a）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(MEX, rid, s, e, act, cert, title, dr, xen, xzh)
drop(MEX, 'R018280', 'Carrera took office on 15 August 1855 (WorldStatesmen; appointed 12 August) and resigned on 12 September: ' + U1)
drop(MEX, 'R018284', 'Robles Pezuela held the Conservative presidency 24 December 1858 – 21 January 1859 (28 days): ' + U1)
drop(MEX, 'R018287', 'D4 a: Zuloaga\'s third Conservative "presidency" (28 December 1860 – 23 March 1862, WorldStatesmen) was claimed in the field '
     'after the Liberal victory, without the capital or any fixed seat (guerrilla zones, v1.57 I3)')
drop(MEX, 'R018928', 'Carvajal was interim president 15 July – 13 August 1914 (29 days): ' + U1)
chk(MEX, 'R018930', 1914, 1917, F, CT, FC, '13 August 1914 – 30 April 1917', 'head of the executive under the Plan of Guadalupe (WorldStatesmen from '
    '20 August 1914; at Veracruz from November 1914 to October 1915)', '依《瓜达卢佩计划》任行政首长（WorldStatesmen作1914年8月20日起；1914年11月至1915年10月驻韦拉克鲁斯）')
ROWS = [
    ('R018929', 1914, 1915, F, DP, PRES, '6 November 1914 – 16 January 1915', 'provisional president named by the Convention of Aguascalientes, beside '
     'Carranza (D7 a); left Mexico City, in dissidence to 2 June 1915 (WorldStatesmen)', '阿瓜斯卡连特斯国民大会所任之临时总统，与卡兰萨并立（D7 a）；离开墨西哥城，'
     '异议至1915年6月2日（WorldStatesmen）'),
    ('R018931', 1915, 1915, F, DP, PRES, '16 January – 10 June 1915', 'the Convention\'s provisional president, close to Zapata (D7 a)', '国民大会之临时总统，'
     '亲萨帕塔（D7 a）'),
    ('R018932', 1915, 1915, F, DP, PRES, '10 June – 10 October 1915', 'the Convention\'s last president, "in charge of the Executive Power of the '
     'Nation" (WorldStatesmen) (D7 a)', '国民大会之末任总统，“掌国家行政权”（WorldStatesmen）（D7 a）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(MEX, rid, s, e, act, cert, title, dr, xen, xzh)
add(MEX, 'Venustiano Carranza', '韦努斯蒂亚诺·卡兰萨', 1917, 1920, F, CT, PRES, '1 May 1917 – 21 May 1920', 'elected under the constitution of 1917; '
    'overthrown by the Plan of Agua Prieta and killed at Tlaxcalantongo', '依1917年宪法当选；为《阿瓜普列塔计划》推翻，于特拉斯卡兰通戈遇害')
ROWS = [
    ('R018933', 1920, 1920, F, CT, PRES, '1 June – 30 November 1920', 'substitute, elected by Congress after the Agua Prieta rising (WorldStatesmen: '
     'supreme chief of the Liberal Constitutionalist Army from 23 April 1920)', '阿瓜普列塔起事后由国会选出之代行总统（WorldStatesmen：1920年4月23日起任自由护宪军最高首领）'),
    ('R018934', 1920, 1924, F, CT, PRES, '1 December 1920 – 30 November 1924', '', ''),
    ('R018935', 1924, 1928, F, CT, PRES, '1 December 1924 – 30 November 1928', 'the Cristero War; from 1928 "Jefe Máximo"', '基督战争；1928年起称“最高领袖”'),
    ('R018936', 1928, 1930, F, CT, PRES, '1 December 1928 – 5 February 1930', 'provisional, appointed by Congress after Obregón\'s assassination; founded '
     'the PNR with Calles (D9 a)', '奥夫雷贡遇刺后国会任命之临时总统；与卡列斯共创国民革命党（D9 a）'),
    ('R018937', 1930, 1932, F, CT, PRES, '5 February 1930 – 2 September 1932', 'elected 1929; resigned under Calles\'s pressure (WorldStatesmen to 4 '
     'September)', '1929年当选；迫于卡列斯之压力辞职（WorldStatesmen作至9月4日）'),
    ('R018938', 1932, 1934, F, CT, PRES, '4 September 1932 – 30 November 1934', 'substitute, appointed by Congress', '国会任命之代行总统'),
    ('R018939', 1934, 1940, F, CT, PRES, '1 December 1934 – 30 November 1940', 'broke Calles\'s power (1935–1936); the PRM (1938)', '打破卡列斯之权力'
     '（1935—1936年）；墨西哥革命党（1938年）'),
    ('R018940', 1940, 1946, F, CT, PRES, '1 December 1940 – 30 November 1946', '', ''),
    ('R018941', 1946, 1952, F, CT, PRES, '1 December 1946 – 30 November 1952', 'the first civilian president of the PRI', '革命制度党首位文人总统'),
    ('R018942', 1952, 1958, F, CT, PRES, '1 December 1952 – 30 November 1958', '', ''),
    ('R018943', 1958, 1964, F, CT, PRES, '1 December 1958 – 30 November 1964', '', ''),
    ('R018944', 1964, 1970, F, CT, PRES, '1 December 1964 – 30 November 1970', 'the Tlatelolco massacre (1968)', '特拉特洛尔科屠杀（1968年）'),
    ('R018945', 1970, 1976, F, CT, PRES, '1 December 1970 – 30 November 1976', '', ''),
    ('R018946', 1976, 1982, F, CT, PRES, '1 December 1976 – 30 November 1982', '', ''),
    ('R018947', 1982, 1988, F, CT, PRES, '1 December 1982 – 30 November 1988', '', ''),
    ('R018948', 1988, 1994, F, CT, PRES, '1 December 1988 – 30 November 1994', 'elected in the disputed election of 1988', '于1988年争议选举中当选'),
    ('R018949', 1994, 2000, F, CT, PRES, '1 December 1994 – 30 November 2000', '', ''),
    ('R018950', 2000, 2006, F, CT, PRES, '1 December 2000 – 30 November 2006', 'the first president from the opposition since 1929 (PAN)', '1929年以来首位'
     '反对党总统（国家行动党）'),
    ('R018951', 2006, 2012, F, CT, PRES, '1 December 2006 – 30 November 2012', '', ''),
    ('R018952', 2012, 2018, F, CT, PRES, '1 December 2012 – 30 November 2018', '', ''),
    ('R018953', 2018, 2024, F, CT, PRES, '1 December 2018 – 30 September 2024', 'term shortened to end on 30 September by the reform of 2014',
     '依2014年改革任期缩短至9月30日止'),
    ('R018954', 2024, '', F, CT, PRES, '1 October 2024 – ', 'the first woman president; in office in November 2026 (news search, 2026-12-01)',
     '首位女总统；2026年11月仍在任（新闻检索，2026-12-01）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(MEX, rid, s, e, act, cert, title, dr, xen, xzh)
add(MEX, 'Plutarco Elías Calles', '普卢塔科·埃利亚斯·卡列斯', 1929, 1935, F, PB, JM, '4 March 1929 – 18 June 1935', 'the "Jefe Máximo de la Revolución" '
    'behind Portes Gil, Ortiz Rubio and Rodríguez, founder and master of the PNR, until his break with Cárdenas (June 1935; exiled April 1936) (D9 a)',
    '国民革命党之创立者与主宰，于波尔特斯·希尔、奥尔蒂斯·鲁比奥与罗德里格斯背后为“革命最高领袖”，至与卡德纳斯决裂（1935年6月；1936年4月流放）（D9 a）', role='effective_ruler')

# --- the Republic of Yucatán (WorldStatesmen "Mexico": Yucatán; D10 a)
ROWS = [
    ('R018164', 1841, 1841, F, CT, GY, '16 March – 11 June 1841', 'governor from 22 August 1840 (WorldStatesmen), from the independence movement',
     '1840年8月22日起任首长（WorldStatesmen），自独立运动起计'),
    ('R018165', 1841, 1841, F, CT, GY, '11 June – 13 October 1841', 'interim', '临时'),
    ('R018166', 1841, 1842, F, CT, GY, '13 October 1841 – 18 August 1842', 'second time', '第二次'),
    ('R018167', 1842, 1843, F, CT, GY, '18 August 1842 – 14 November 1843', 'second time; beat the Mexican invasion and negotiated the conventions',
     '第二次；击退墨西哥入侵并谈判协定'),
    ('R018168', 1843, 1843, F, CT, GY, '14 November – 15 December 1843', 'third time; governor under the conventions to 15 May 1844 (WorldStatesmen), in '
     'the dependency gap', '第三次；依协定任首长至1844年5月15日（WorldStatesmen），时值依附中断'),
    ('R018170', 1846, 1847, F, CT, GY, '1 January 1846 – 23 January 1847', 'fourth time; governor from 1844 under the conventions, re-declared '
     'independence', '第四次；1844年起依协定任首长，再度宣布独立'),
    ('R018171', 1847, 1847, F, DP, GY, '23 January – 3 October 1847', 'provisional, at the head of the Campeche party that declared for Mexico',
     '临时，宣布归附墨西哥之坎佩切派首领'),
    ('R018172', 1847, 1848, F, CT, GY, '3 October 1847 – 26 March 1848', 'fourth time; offered the sovereignty of Yucatán to the United States, Britain '
     'and Spain', '第四次；向美、英、西三国献出尤卡坦主权'),
    ('R018173', 1848, 1848, F, CT, GY, '26 March – 17 August 1848', 'fifth time; decreed the reincorporation into Mexico (governor of the state to 13 '
     'February 1853)', '第五次；宣布重新并入墨西哥（任该州首长至1853年2月13日）'),
]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(YUC, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Chan Santa Cruz (WorldStatesmen "Mexican states M - Z": Chan Santa Cruz, against enwiki and Dumond; D11 a)
for en, zh, s, e, sp, ep, title, cert, nen, nzh in [
        ('Florentino Chan', '弗洛伦蒂诺·陈', 1850, 1851, CA, XA, GCS, PB, 'Governor and general, from July 1849 (WorldStatesmen; the second "General of '
         'the South" after Jacinto Pat, enwiki) to June 1851; José María Barrera, the founder of the shrine, served the Cross until his death (1852)',
         '首领兼将军，1849年7月起（WorldStatesmen；继哈辛托·帕特之第二任“南方将军”，英文维基）至1851年6月；圣地创立者何塞·玛丽亚·巴雷拉奉侍十字架至其去世（1852年）'),
        ('José Venancio Pec', '何塞·维南西奥·佩克', 1851, 1852, XA, XA, GCS, PB, 'Governor and general, June 1851 – 18 June 1852 (WorldStatesmen; "General '
         'of the North" 1849–1852, enwiki)', '首领兼将军，1851年6月—1852年6月18日（WorldStatesmen；1849—1852年为“北方将军”，英文维基）'),
        ('Paulino Pech', '保利诺·佩奇', 1852, 1853, XA, XA, GCS, PB, 'Governor and general, June 1852 – May 1853 (WorldStatesmen)', '首领兼将军，'
         '1852年6月—1853年5月（WorldStatesmen）'),
        ('Isac Pat', '伊萨克·帕特', 1853, 1853, CA, CA, GCS, DP, 'Governor, c. June 1853 (WorldStatesmen; "lapse of overall leadership" 1853–1856)', '首领，'
         '约1853年6月（WorldStatesmen；1853—1856年“无总首领”）'),
        ('Calixto Yam', '卡利斯托·亚姆', 1854, 1854, CA, CA, GCS, DP, 'Governor, c. April 1854 (WorldStatesmen)', '首领，约1854年4月（WorldStatesmen）'),
        ('Juan Chable', '胡安·查布莱', 1856, 1856, CA, XA, GCS, DP, 'Governor, c. March 1856, died 1856 (WorldStatesmen)', '首领，约1856年3月，1856年卒'
         '（WorldStatesmen）'),
        ('Claudio Novelo', '克劳迪奥·诺韦洛', 1856, 1857, XA, XA, GCS, PB, 'Governor and general, 1856 – December 1857 (WorldStatesmen)', '首领兼将军，'
         '1856年—1857年12月（WorldStatesmen）'),
        ('Venancio Puc', '维南西奥·普克', 1858, 1863, XA, XA, TAT, CT, 'Patron of the Cross, January 1858 – 23 December 1863 (WorldStatesmen); "in complete '
         'control by 1857" (historicalmx); killed in Zapata\'s coup', '十字架守护者，1858年1月—1863年12月23日（WorldStatesmen）；“至1857年已完全掌控”（historicalmx）；'
         '于萨帕塔之政变中被杀'),
        ('Dionisio Zapata', '迪奥尼西奥·萨帕塔', 1863, 1864, XA, XA, GCS, PB, 'General, December 1863 – 10 March 1864 (WorldStatesmen); killed for seeking '
         'peace with Yucatán', '将军，1863年12月—1864年3月10日（WorldStatesmen）；因求和于尤卡坦而被杀'),
        ('Bonifacio Novelo', '博尼法西奥·诺韦洛', 1864, 1868, XA, XA, TAT, CT, 'Patron of the Cross, March 1864 – June 1868 (WorldStatesmen)',
         '十字架守护者，1864年3月—1868年6月（WorldStatesmen）'),
        ('José Crescencio Poot', '何塞·克雷森西奥·波特', 1868, 1885, XA, XA, GCS, CT, 'Governor, 1868 – August 1885 (WorldStatesmen); killed by Dzul',
         '首领，1868年—1885年8月（WorldStatesmen）；为祖尔所杀'),
        ('Aniceto Dzul', '阿尼塞托·祖尔', 1885, 1890, XA, XA, GCS, CT, 'Governor, August 1885 – 1890 (WorldStatesmen)', '首领，1885年8月—1890年（WorldStatesmen）'),
        ('José Crescencio Puc', '何塞·克雷森西奥·普克', 1890, 1894, XA, XA, GCS, PB, 'Governor, 1890 – September 1894 (WorldStatesmen)', '首领，1890年—'
         '1894年9月（WorldStatesmen）'),
        ('Román Pec', '罗曼·佩克', 1894, 1896, XA, XA, GCS, PB, 'Governor, 1894 – September 1896 (WorldStatesmen)', '首领，1894年—1896年9月（WorldStatesmen）'),
        ('Felipe Yama', '费利佩·亚马', 1896, 1901, XA, XA, GCS, PB, 'Governor, October 1896 – April 1901 (WorldStatesmen); Léon Pat (1901 – February '
         '1903) led the resistance after the occupation (the nominal years)', '首领，1896年10月—1901年4月（WorldStatesmen）；莱昂·帕特（1901年—1903年2月）于'
         '占领后领导抵抗（名义年份）')]:
    add(CSC, en, zh, s, e, F, cert, title, '', role='head_of_state', sp=sp, ep=ep, nen=nen, nzh=nzh)
add(YAQ, 'Cajeme', '卡赫梅', 1875, 1886, F, CT, CGY, '', sp=CA, ep=XA, alt_name_en='José María Leyva Pérez', alt_name_zh='何塞·玛丽亚·莱瓦·佩雷斯',
    nen='Captain-general of the Yaqui and Mayo rivers, late 1875 – May 1886 (CIPES; Corral); alcalde mayor of the Yaqui for Sonora from 1874; fled '
    'after Buatachive, captured at San José de Guaymas and executed at Cócorit, 25 April 1887 (CNDH) (D14 a)',
    nzh='雅基与马约河总首领，1875年末—1886年5月（CIPES；科拉尔）；1874年起为索诺拉之雅基区长；布阿塔奇韦之战后逃亡，于瓜伊马斯之圣何塞被俘，1887年4月25日于科科里特被处决（CNDH）（D14 a）')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
d.add_term('ethnic_groups', source=W, id='eth.criollo', en='Criollo', zh='克里奥约人（土生白人）', parent='eth.spaniard', note_en='Spanish Americans '
           'born in the Indies of Spanish descent; the ruling class of the independence states', note_zh='生于美洲之西班牙裔；独立诸国之统治阶层', level='people')
d.request_wikidata('ethnic_groups', 'eth.criollo', 'Criollo people')
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, **kw):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **kw)
SPANS = {EMP: (1821, 1823, XA, XA), MEX: (1823, '', XA, ''), CSC: (1850, 1901, CA, XA), YAQ: (1875, 1886, CA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, **kw):
    s0, e0, sp0, ep0 = SPANS[pid_]
    s1 = s0 if s is None else s
    e1 = e0 if e is None else e
    A(pid_, attr, val, role, s1, e1, nen, nzh, cert=cert, sp=sp0 if str(s1) == str(s0) else '', ep=ep0 if str(e1) == str(e0) else '', **kw)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
# the Republic of Yucatán has two spans: rows per span
def AY(attr, val, role, nen, nzh, cert=PB, **kw):
    for s_, e_ in ((1841, 1843), (1846, 1848)):
        A(YUC, attr, val, role, s_, e_, nen, nzh, cert=cert, sp=XA, ep=XA, **kw)

AS(EMP, 'language', 'lang.spanish', 'official', 'Spanish, the language of the Regency, the Congress and the courts', '西班牙语，摄政委员会、国会与法院之语言', CT)
AS(EMP, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the nation "without tolerance of any other" (Plan of Iguala, art. 1)',
   '天主教，国家之宗教，“不容其他宗教”（《伊瓜拉计划》第1条）', CT)
AS(EMP, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population', '天主教徒几占全部人口', PB)
AS(EMP, 'ethnic_group', 'eth.criollo', 'ruling', 'Iturbide, a criollo of Valladolid (Morelia) of Basque descent', '伊图尔比德，巴利亚多利德（莫雷利亚）之克里奥约人，'
   '巴斯克裔', CT, s=1822)
AS(EMP, 'capital', 'place.mexico_city', 'seat', 'Mexico City', '墨西哥城', CT)
GT(EMP, [(1821, 1822, 'gov.provisional', CT, 'The Provisional Governing Junta and the Regency pending a monarch (D1 a)', '待君期间之临时执政委员会与摄政委员会（D1 a）'),
         (1822, 1823, 'gov.mon.absolute', PB, 'Agustín I with ministers but no head of government; Congress dissolved in October 1822 (D1 a)',
          '阿古斯丁一世有大臣而无政府首脑；1822年10月解散国会（D1 a）')])

AS(MEX, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law (no de jure official language; the law of 2003 made the '
   'indigenous languages national languages beside it)', '西班牙语，政府与法律之语言（无法定官方语言；2003年法律定原住民语言与之同为国家语言）', CT)
AS(MEX, 'language', 'lang.spanish', 'predominant', 'Spanish the first language of over 80% from the early 20th century: speakers of indigenous '
   'languages 16% in the census of 1930 and about 6% in 2020 (INEGI)', '20世纪初起西班牙语为80%以上人口之母语：原住民语言使用者1930年人口普查占16%，2020年约6%（INEGI）',
   PB, s=1930)
AS(MEX, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the nation "perpetually" with no other allowed (constitution of 1824, '
   'art. 3; the Siete Leyes and the Bases Orgánicas), until the law on freedom of worship of 4 December 1860', '天主教，国家“永久”之宗教，不容其他（1824年宪法'
   '第3条；《七部法》与《组织基本法》），至1860年12月4日宗教自由法', CT, e=1860)
AS(MEX, 'religion', 'rel.catholicism', 'predominant', 'Catholics over 80% to the census of 2010 (82.7%, INEGI)', '至2010年人口普查天主教徒逾80%（82.7%，INEGI）',
   PB, e=2020)
AS(MEX, 'religion', 'rel.catholicism', 'majority', 'Catholics 77.7% in the census of 2020 (INEGI; WorldStatesmen 77.8%)', '2020年人口普查天主教徒77.7%'
   '（INEGI；WorldStatesmen作77.8%）', CT, s=2020, share_pct='77.7', share_year='2020')
AS(MEX, 'ideology', 'ideo.secularism', 'official', 'The Reform: separation of Church and state (1859–1860), written into the constitution in 1873 '
   'and kept in the constitution of 1917', '改革：政教分离（1859—1860年），1873年入宪，1917年宪法沿用', CT, s=1860)
AS(MEX, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 59.3% in the census of 1921, the last with a racial classification (indígenas 29.2%, '
   'whites 9.8%)', '1921年人口普查（最后一次含种族分类）梅斯蒂索人59.3%（原住民29.2%，白人9.8%）', PB, s=1921, share_pct='59.3', share_year='1921')
AS(MEX, 'capital', 'place.mexico_city', 'seat', 'Mexico City', '墨西哥城', CT, e=1858)
AS(MEX, 'capital', 'place.veracruz', 'seat', 'Veracruz, the seat of Juárez\'s constitutional government during the Reform War (4 May 1858 – 11 January '
   '1861); the Conservative presidents held Mexico City (D4 a)', '韦拉克鲁斯，改革战争期间华雷斯宪政政府驻地（1858年5月4日—1861年1月11日）；保守派总统据墨西哥城'
   '（D4 a）', CT, s=1858, e=1861)
AS(MEX, 'capital', 'place.mexico_city', 'seat', 'Mexico City, until the government left before the French (31 May 1863)', '墨西哥城，至政府于法军到来前撤离'
   '（1863年5月31日）', CT, s=1861, e=1863)
AS(MEX, 'capital', 'place.itinerant', 'seat', 'Juárez\'s government moving north: San Luis Potosí, Saltillo, Monterrey, Chihuahua and Paso del Norte '
   '(1863–1867)', '华雷斯政府北迁：圣路易斯波托西、萨尔蒂约、蒙特雷、奇瓦瓦与北帕索（1863—1867年）', CT, s=1863, e=1867)
AS(MEX, 'capital', 'place.mexico_city', 'seat', 'Mexico City, from Juárez\'s return (15 July 1867)', '墨西哥城，自华雷斯返回（1867年7月15日）起', CT, s=1867)
GT(MEX, [(1823, 1824, 'gov.provisional', CT, 'The Supreme Executive Power, a triumvirate named by Congress (D2 a)', '国会任命之三人执政最高行政权（D2 a）'),
         (1824, 1835, 'gov.rep.presidential', CT, 'The federal constitution of 1824: a president elected by the state legislatures for four years',
          '1824年联邦宪法：由各州议会选出、任期四年之总统'),
         (1835, 1846, 'gov.rep.presidential', PB, 'The centralist constitutions (the Siete Leyes, the Bases Orgánicas), with presidents made and unmade '
          'by pronunciamientos', '集权宪法（《七部法》、《组织基本法》），总统由“宣言”起事废立'),
         (1846, 1853, 'gov.rep.presidential', CT, 'The constitution of 1824 restored (with the Acta de Reformas of 1847)', '恢复1824年宪法（附1847年《改革法令》）'),
         (1853, 1855, 'gov.personalist', CT, 'Santa Anna ruling without a constitution as "His Most Serene Highness" (D3 a)', '圣安纳无宪法而以“至尊殿下”统治（D3 a）'),
         (1855, 1857, 'gov.provisional', CT, 'The interim governments of the Revolution of Ayutla and the constituent Congress', '阿尤特拉革命之临时政府与制宪国会'),
         (1857, 1861, 'gov.rep.presidential', PB, 'Juárez as constitutional interim president under the constitution of 1857, with rival Conservative '
          'presidents in Mexico City (D4 a)', '华雷斯依1857年宪法任宪政临时总统，墨西哥城另有保守派对立总统（D4 a）'),
         (1861, 1867, 'gov.rep.presidential', CT, 'Juárez under the constitution of 1857, his term extended by decree in 1865', '华雷斯依1857年宪法执政，'
          '1865年以法令延任'),
         (1867, 1876, 'gov.rep.presidential', CT, 'Elected presidents under the constitution of 1857', '依1857年宪法之民选总统'),
         (1876, 1911, 'gov.personalist', CT, 'Díaz\'s rule, directly or through González, with managed re-elections (D5 a)', '迪亚斯直接或经由冈萨雷斯统治，连任受操控'
          '（D5 a）'),
         (1911, 1913, 'gov.rep.presidential', CT, 'De la Barra\'s interim presidency and Madero\'s elected government', '德拉巴拉临时总统任期与马德罗民选政府'),
         (1913, 1914, 'gov.military', PB, 'Huerta with the Federal Army; Congress dissolved in October 1913 (D6 a)', '韦尔塔与联邦军；1913年10月解散国会（D6 a）'),
         (1914, 1917, 'gov.provisional', CT, 'Carranza as First Chief in charge of the executive, with the Convention\'s rival presidents (D7 a)',
          '卡兰萨以第一首领兼掌行政，国民大会另有对立总统（D7 a）'),
         (1917, 1929, 'gov.rep.presidential', PB, 'Presidents elected under the constitution of 1917, with revolts and the Cristero War', '依1917年宪法当选之总统，'
          '伴有叛乱与基督战争'),
         (1929, 2000, 'gov.auth', PB, 'The hegemonic party (PNR 1929, PRM 1938, PRI 1946): opposition parties legal, elections managed and at times '
          'fraudulent, the president chosen by his predecessor (D8 a)', '霸权党（1929年国民革命党，1938年墨西哥革命党，1946年革命制度党）：反对党合法，选举受操控'
          '且时有舞弊，总统由前任指定（D8 a）'),
         (2000, '', 'gov.rep.presidential', CT, 'Elected presidents with alternation of parties under the constitution of 1917', '依1917年宪法之民选总统，政党轮替')])

AY('language', 'lang.spanish', 'official', 'Spanish, the language of the constitution, the Congress and the courts', '西班牙语，宪法、议会与法院之语言', CT)
AY('religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population; the constitution of 1841 granted freedom of worship (art. 79), '
   'so no status row', '天主教徒几占全部人口；1841年宪法保障宗教自由（第79条），故无国教条目', PB)
AY('ethnic_group', 'eth.yucatec_maya', 'majority', 'The Maya about three-quarters of the peninsula\'s people (rough, from the contemporary estimates '
   'of about 500,000 inhabitants)', '玛雅人约占半岛人口四分之三（粗略，据当时约500,000居民之估计）', PB)
AY('capital', 'place.merida', 'seat', 'Mérida', '梅里达', CT)
A(YUC, 'government_type', 'gov.rep.presidential', '', 1841, 1843, 'A governor elected under the constitution of 1841, with a legislature (D10 a)',
  '依1841年宪法选出之首长，并有立法机关（D10 a）', cert=CT, sp=XA, ep=XA)
A(YUC, 'government_type', 'gov.rep.presidential', '', 1846, 1848, 'The governor under the constitution of 1841 (D10 a)', '依1841年宪法之首长（D10 a）',
  cert=CT, sp=XA, ep=XA)

AS(CSC, 'language', 'lang.yucatec_maya', 'official', 'Yucatec Maya, the language of the Cross\'s sermons, the letters and the treaties (with Spanish '
   'for dealings with Yucatán)', '尤卡坦玛雅语，十字架之训示、书信与条约所用语言（与尤卡坦往来兼用西班牙语）', PB)
AS(CSC, 'religion', 'rel.cruzoob', 'official', 'The cult of the Speaking Cross with its Maya priesthood (D11 a)', '会说话的十字架崇拜及其玛雅祭司（D11 a）', CT)
AS(CSC, 'ethnic_group', 'eth.yucatec_maya', 'ruling', 'The Cruzoob Maya; captured Yucatecans served as slaves', '克鲁索布玛雅人；被俘之尤卡坦人沦为奴隶', CT)
AS(CSC, 'capital', 'place.chan_santa_cruz', 'seat', 'Chan Santa Cruz (Noh Kah Balam Nah)', '昌圣克鲁斯（诺卡巴兰纳）', CT)
GT(CSC, [(1850, 1858, 'gov.military', PB, 'The generals ruling with the Speaking Cross; no overall leader 1853–1856 (D11 a)', '与会说话的十字架共治之将领；'
          '1853—1856年无总首领（D11 a）'),
         (1858, 1868, 'gov.theocracy', PB, 'The Patron of the Cross (Tatich) as head of the state (D11 a)', '十字架守护者（塔蒂奇）为国家首领（D11 a）'),
         (1868, 1901, 'gov.military', PB, 'The governors and generals of the Cruzoob companies (D11 a)', '克鲁索布诸连队之首领与将领（D11 a）')])
AS(YAQ, 'language', 'lang.yaqui', 'official', 'Yaqui, the language of the towns\' councils and of Cajeme\'s orders', '雅基语，诸镇议事与卡赫梅号令所用语言', PB)
AS(YAQ, 'religion', 'rel.catholicism', 'predominant', 'The Yaqui Catholicism of the Jesuit missions, kept by the towns\' own temastianes and maestros',
   '耶稣会传教所遗之雅基天主教，由诸镇自有之圣器管理人与教师维持', PB)
AS(YAQ, 'ethnic_group', 'eth.yaqui', 'ruling', 'The Yaqui (Yoeme) of the eight towns', '八镇之雅基人（约埃梅人）', CT)
AS(YAQ, 'capital', 'place.vicam', 'seat', 'The Vícam area, with the fortress of El Añil (Cajeme\'s residence varied among the towns)', '维坎一带及阿尼尔要塞'
   '（卡赫梅之居所随镇而异）', PB)
GT(YAQ, [(1875, 1886, 'gov.personalist', PB, 'Cajeme\'s rule as captain-general over the towns\' governors (D14 a)', '卡赫梅以总首领统辖诸镇首长（D14 a）')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (EMP, 'official', 'Mexican Empire', '墨西哥帝国', 1821, 1823, 'Imperio Mexicano', 'Imperio Mexicano'),
        (MEX, 'historiographic', 'Second Federal Republic', '第二联邦共和国', 1846, 1863, '', ''),
        (MEX, 'historiographic', 'Maximato', '最高领袖时期', 1928, 1934, 'The years of Calles\'s ascendancy (D9 a)', '卡列斯操控之年（D9 a）'),
        (YUC, 'official', 'Republic of Yucatán', '尤卡坦共和国', 1841, 1843, 'República de Yucatán', 'República de Yucatán'),
        (YUC, 'official', 'Republic of Yucatán', '尤卡坦共和国', 1846, 1848, 'República de Yucatán', 'República de Yucatán'),
        (CSC, 'historiographic', 'Maya Free State', '玛雅自由邦', 1850, 1901, 'enwiki', '英文维基'),
        (CSC, 'alternative', 'Noh Kah Balam Nah Chan Santa Cruz', '诺卡巴兰纳昌圣克鲁斯', 1850, 1901, 'The name of the shrine town', '圣地城镇之名'),
        (YAQ, 'alternative', 'Yoeme', '约埃梅', 1875, 1886, 'The Yaqui\'s own name', '雅基人之自称')]:
    if typ == 'historiographic' and pid_ == MEX and en == 'Second Federal Republic' and any(
            n['polity_id'] == MEX and n['name_en'] == en for n in d.t['polity_names']):
        continue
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
IP1 = lambda y: (f'interpolated for {y} between the estimates of 1800 (6.0 million) and 1832 (7.0 million) (enwiki "Demographics of Mexico", INEGI)',
                 f'据英文维基“Demographics of Mexico”（INEGI）1800年（6.0百万）与1832年（7.0百万）之估计内插之{y}年数据')
IP2 = lambda y: (f'interpolated for {y} between the estimate of 1832 (7.0 million) and the count of 1865 (8,259,080) (enwiki, INEGI)',
                 f'据1832年估计（7.0百万）与1865年统计（8,259,080）内插之{y}年数据（英文维基，INEGI）')
IP3 = lambda y: (f'interpolated for {y} between the count of 1865 (8,259,080) and the census of 1895 (12,700,294) (enwiki, INEGI)',
                 f'据1865年统计（8,259,080）与1895年人口普查（12,700,294）内插之{y}年数据（英文维基，INEGI）')
IP4 = lambda y: (f'interpolated for {y} between the censuses of 1910 (15,160,369) and 1921 (14,334,780) (INEGI)',
                 f'据1910年（15,160,369）与1921年（14,334,780）人口普查内插之{y}年数据（INEGI）')
CEN = lambda y, n: (f'census of {y}, {n} (INEGI)', f'{y}年人口普查，{n}（INEGI）')
FE, FR1, CR1, SF1, SF2, SF3, SF4, MX1, MX2, MX3 = (CL('First Mexican Empire', 1822, 1823, 3628013), CL('Federated Republic of Mexico', 1824, 1835, 3188186),
    CL('Centralist Republic of Mexico', 1836, 1839, 2813988), CL('Second Federal Republic of Mexico', 1848, 1852, 2086415),
    CL('Second Federal Republic of Mexico', 1853, 1855, 1924834), CL('Second Federal Republic of Mexico', 1856, 1861, 2006194),
    CL('Second Federal Republic of Mexico', 1862, 1862, 1995392), CL('Mexico', 1868, 1876, 2004040), CL('Mexico', 1900, 1912, 1994911),
    CL('Mexico', 1922, 2024, 1994911))
MXR = (MX2[0] + '; no Cliopatria layer for 1913–1919 (the Revolution\'s factions): the 1900–1912 layer kept, the boundaries unchanged',
       MX2[1] + '；1913—1919年无Cliopatria图层（革命诸派）：沿用1900—1912年图层，边界未变')
MEAS = {
    EMP: [M(3628.013, 1822, 'gis', PB, *FE, 7.8, 1822, 'estimate', DP, 'rough: about 6.6 million in Mexico interpolated for 1822 between the estimates '
            'of 1800 (6.0) and 1832 (7.0) (enwiki, INEGI) and about 1.2 million in Central America, annexed in January 1822', '粗略：据1800年（6.0）与'
            '1832年（7.0）之估计内插墨西哥1822年约6.6百万（英文维基，INEGI），另加1822年1月兼并之中美洲约1.2百万'),
          M(3628.013, 1822, 'gis', PB, *FE, 7.8, 1822, 'estimate', DP, 'rough: as for the Regency (1822), the same year', '粗略：同摄政时期（1822年），同一年份')],
    MEX: [M(3188.186, 1824, 'gis', PB, *FR1, 6.75, 1824, 'estimate', PB, *IP1(1824)),
          M(3188.186, 1830, 'gis', PB, *FR1, 6.94, 1830, 'estimate', PB, *IP1(1830)),
          M(2813.988, 1838, 'gis', PB, *CR1, 7.23, 1838, 'estimate', PB, *IP2(1838)),
          M(2086.415, 1850, 'gis', PB, *SF1, 7.69, 1850, 'estimate', PB, *IP2(1850)),
          M(1924.834, 1854, 'gis', PB, *SF2, 7.84, 1854, 'estimate', PB, *IP2(1854)),
          M(2006.194, 1856, 'gis', PB, *SF3, 7.92, 1856, 'estimate', PB, *IP2(1856)),
          M(2006.194, 1859, 'gis', PB, *SF3, 8.03, 1859, 'estimate', PB, *IP2(1859)),
          M(1995.392, 1862, 'gis', PB, *SF4, 8.14, 1862, 'estimate', PB, *IP2(1862)),
          M(2004.04, 1870, 'gis', PB, *MX1, 9.0, 1870, 'estimate', PB, *IP3(1870)),
          M(1994.911, 1900, 'gis', CT, *MX2, 13.607, 1900, 'census', CT, *CEN(1900, '13,607,272')),
          M(1994.911, 1912, 'gis', CT, *MX2, 15.01, 1912, 'estimate', PB, *IP4(1912)),
          M(1994.911, 1913, 'estimate', PB, *MXR, 14.93, 1913, 'estimate', PB, *IP4(1913)),
          M(1994.911, 1915, 'estimate', PB, *MXR, 14.86, 1915, 'estimate', PB, *IP4(1915)),
          M(1994.911, 1925, 'gis', CT, *MX3, 15.32, 1925, 'estimate', PB, 'interpolated for 1925 between the censuses of 1921 (14,334,780) and 1930 '
            '(16,552,722) (INEGI)', '据1921年（14,334,780）与1930年（16,552,722）人口普查内插之1925年数据（INEGI）'),
          M(1994.911, 1940, 'gis', CT, *MX3, 19.654, 1940, 'census', CT, *CEN(1940, '19,653,552')),
          M(1994.911, 1970, 'gis', CT, *MX3, 48.225, 1970, 'census', CT, *CEN(1970, '48,225,238')),
          M(1994.911, 1990, 'gis', CT, *MX3, 81.25, 1990, 'census', CT, *CEN(1990, '81,249,645')),
          M(1994.911, 2020, 'gis', CT, *MX3, 126.014, 2020, 'census', CT, *CEN(2020, '126,014,024'))],
    YUC: [M(141.6, 1842, 'estimate', PB, 'the peninsula: the modern states of Yucatán, Campeche and Quintana Roo (no Cliopatria layer)', '半岛：今尤卡坦、坎佩切'
            '与金塔纳罗奥三州（无Cliopatria图层）', 0.55, 1842, 'estimate', DP, 'rough: about 500,000–580,000 in the contemporary estimates of the 1830s–1840s '
            '(WorldStatesmen: 504,600 for 1850)', '粗略：1830—1840年代当时估计约500,000—580,000（WorldStatesmen：1850年504,600）'),
          M(90, 1847, 'estimate', DP, 'rough: the peninsula less the east and south (some 50 thousand km²) held by the Maya rebels from 1847', '粗略：半岛减去1847年起为玛雅起事者所据之东部与南部（约50千平方公里）',
            0.5, 1847, 'estimate', DP, 'rough: about 500,000 before the losses of the Caste War (WorldStatesmen: 504,600 for 1850)', '粗略：种姓战争损失前约500,000'
            '（WorldStatesmen：1850年504,600）')],
    CSC: [M(30, 1855, 'estimate', DP, 'rough: the east and south of the peninsula held by the Cruzoob (no Cliopatria layer)', '粗略：克鲁索布所据之半岛东部与南部'
            '（无Cliopatria图层）', 0.04, 1855, 'estimate', DP, 'rough order of magnitude for the Cruzoob of the 1850s; no count found', '1850年代克鲁索布之粗略量级；'
            '未见统计'),
          M(40, 1865, 'estimate', DP, 'rough: the south and centre of modern Quintana Roo with Bacalar, at the state\'s greatest extent', '粗略：今金塔纳罗奥州南部与'
            '中部及巴卡拉尔，该国最大版图', 0.03, 1865, 'estimate', DP, 'rough order of magnitude after the losses of the 1850s; no count found', '1850年代损失后之粗略量级；'
            '未见统计'),
          M(40, 1885, 'estimate', DP, 'rough: as at the greatest extent, to the treaty of 1893', '粗略：同最大版图，至1893年条约', 0.012, 1895, 'estimate', DP,
            'rough: about 10,000–12,000 in the estimates of the 1890s cited in the Caste War literature', '粗略：种姓战争文献所引1890年代估计约10,000—12,000')],
    YAQ: [M(8, 1880, 'estimate', DP, 'rough: the lower Yaqui valley of the eight towns (no Cliopatria layer)', '粗略：八镇所在之雅基河下游河谷（无Cliopatria图层）',
            0.02, 1880, 'estimate', DP, 'rough: 3,000–4,000 Yaqui fighters at El Nopalero (1885, CNDH) imply a people of the order of 20,000', '粗略：埃尔诺帕莱罗之战'
            '（1885年，CNDH）雅基战士3,000—4,000人，推知族众约20,000量级')]}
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
SM, SY, SC = SRC[MEX], SRC[YUC], CSRC
# the empire
ev('Mexican War of Independence', '墨西哥独立战争', 'evt.war', 1810, 1821, [(EMP, 'party', ''), (CAS, 'party', '')],
   'From Hidalgo\'s Grito de Dolores (16 September 1810) through Morelos\'s campaigns and the insurgent Congress, Guerrero\'s guerrilla and the Plan of '
   'Iguala, to the entry of the Army of the Three Guarantees into Mexico City (27 September 1821).', '自伊达尔戈之“多洛雷斯呼声”（1810年9月16日）起，历莫雷洛斯'
   '之征战与起义议会、格雷罗之游击与《伊瓜拉计划》，至三保证军进入墨西哥城（1821年9月27日）。', SM, wikidata='Q68750')
ev('Declaration of Independence of the Mexican Empire', '墨西哥帝国独立宣言', 'evt.independence', 1821, 1821, [(EMP, 'party', ST_), (CAS, 'affected', '')],
   'The Provisional Governing Junta signed the act of independence on 28 September 1821, after the Treaty of Córdoba (24 August 1821).', '临时执政委员会于'
   '《科尔多瓦条约》（1821年8月24日）后，于1821年9月28日签署独立法案。', SM, wikidata='Q767450')
ev('Proclamation of Agustín I', '阿古斯丁一世称帝', 'evt.coup', 1822, 1822, [(EMP, 'party', PH_)],
   'Sergeant Pío Marcha\'s soldiers and the crowd acclaimed Iturbide emperor on the night of 18 May 1822; Congress, under their pressure, elected him the '
   'next day.', '1822年5月18日夜，皮奥·马尔查中士之士兵与民众拥立伊图尔比德为帝；国会迫于压力于次日选举其为帝。', SM)
ev('Plan of Casa Mata', '卡萨马塔计划', 'evt.revolt', 1823, 1823, [(EMP, 'party', EN_), (MEX, 'party', ST_)],
   'The army\'s plan of 1 February 1823, after Santa Anna\'s rising at Veracruz, demanded a new Congress; Agustín I abdicated (19 March) and Congress named '
   'the Supreme Executive Power (31 March 1823).', '1823年2月1日之军队计划，继圣安纳于韦拉克鲁斯起事，要求召开新国会；阿古斯丁一世退位（3月19日），国会任命最高行政权'
   '（1823年3月31日）。', SM, wikidata='Q1817147')
# the republic
ev('Federal Constitution of 1824', '1824年联邦宪法', 'evt.constitution', 1824, 1824, [(MEX, 'party', PH_)],
   'The constitution of 4 October 1824: a federal republic of nineteen states with a president and a vice-president elected by the state legislatures '
   'and Catholicism as the only religion.', '1824年10月4日宪法：十九州组成之联邦共和国，总统与副总统由州议会选出，天主教为唯一宗教。', SM, wikidata='Q771159')
ev('Spanish attempt to reconquer Mexico (1829)', '西班牙1829年重征墨西哥之企图', 'evt.invasion', 1829, 1829, [(MEX, 'party', ''), (CAS, 'party', '')],
   'Barradas\'s expedition from Cuba landed near Tampico (July 1829) and surrendered to Santa Anna and Mier y Terán (11 September 1829).', '巴拉达斯自古巴出发之'
   '远征军于坦皮科附近登陆（1829年7月），向圣安纳与米尔—特兰投降（1829年9月11日）。', SM, wikidata='Q7573442')
ev('Siete Leyes', '七部法', 'evt.constitution', 1835, 1836, [(MEX, 'party', PH_)],
   'The Bases of Reform (23 October 1835) and the Seven Laws (December 1836) replaced the federation with departments and a Supreme Conservative Power.',
   '《改革基础》（1835年10月23日）与《七部法》（1836年12月）以省取代联邦，并设最高保守权。', SM, wikidata='Q4554424')
ev('Texas Revolution', '得克萨斯革命', 'evt.war', 1835, 1836, [(MEX, 'party', ''), (TEX, 'party', ST_)],
   'The Anglo-American settlers and Tejanos of Texas rose against the centralist government, declared independence (2 March 1836) and captured Santa Anna '
   'at San Jacinto (21 April 1836).', '得克萨斯之英裔美国移民与得州墨裔起而反抗集权政府，宣布独立（1836年3月2日），并于圣哈辛托俘获圣安纳（1836年4月21日）。', SM,
   wikidata='Q638530')
ev('Pastry War', '糕点战争', 'evt.war', 1838, 1839, [(MEX, 'party', ''), (FRA_J, 'party', '')],
   'France blockaded and bombarded Veracruz over unpaid claims (November 1838 – March 1839).', '法国因索赔未偿封锁并炮击韦拉克鲁斯（1838年11月—1839年3月）。', SM,
   wikidata='Q856168')
ev('Yucatecan Act of Independence', '尤卡坦独立法案', 'evt.independence', 1841, 1841, [(YUC, 'party', ST_), (MEX, 'affected', '')],
   'After the rising of 16 March 1841 at Mérida, the Legislative Chamber declared Yucatán a free and independent republic on 1 October 1841.',
   '继1841年3月16日梅里达起事后，立法院于1841年10月1日宣布尤卡坦为自由独立之共和国。', SY)
ev('Conventions of December 1843', '1843年12月协定', 'evt.treaty', 1843, 1843, [(YUC, 'party', EN_), (MEX, 'party', '')],
   'Santa Anna\'s government readmitted Yucatán with its own government, laws, customs and revenue (5 and 15 December 1843); Mexico annulled the terms '
   'in 1844–1845.', '圣安纳政府允尤卡坦保留本地政府、法律、关税与税收而重归（1843年12月5日与15日）；墨西哥于1844—1845年废止该条款。', SY)
ev('Yucatecan declaration of 1846', '1846年尤卡坦宣言', 'evt.independence', 1846, 1846, [(YUC, 'party', ST_), (MEX, 'affected', '')],
   'The Assembly of Yucatán re-declared independence on 1 January 1846 after Mexico annulled the conventions.', '墨西哥废止协定后，尤卡坦议会于1846年1月1日'
   '再度宣布独立。', SY)
ev('Plan of the Ciudadela', '城堡计划', 'evt.coup', 1846, 1846, [(MEX, 'party', PH_)],
   'The rising of 4 August 1846 deposed Paredes\'s government and restored the federal constitution of 1824 (22 August 1846).', '1846年8月4日起事推翻帕雷德斯政府，'
   '恢复1824年联邦宪法（1846年8月22日）。', SM)
ev('Mexican–American War', '美墨战争', 'evt.war', 1846, 1848, [(MEX, 'party', ''), (USA, 'party', '')],
   'From the clash on the Rio Grande (April 1846) through Buena Vista, Veracruz, Cerro Gordo and the fall of Mexico City (14 September 1847), ended by the '
   'Treaty of Guadalupe Hidalgo.', '自格兰德河冲突（1846年4月）起，历布埃纳维斯塔、韦拉克鲁斯、塞罗戈多与墨西哥城陷落（1847年9月14日），以《瓜达卢佩—伊达尔戈条约》告终。',
   SM, wikidata='Q6683')
ev('Treaty of Guadalupe Hidalgo', '瓜达卢佩—伊达尔戈条约', 'evt.treaty', 1848, 1848, [(MEX, 'party', ''), (USA, 'party', '')],
   'Signed on 2 February 1848: Mexico ceded Alta California and New Mexico and recognised the Rio Grande border for 15 million dollars.', '1848年2月2日签订：'
   '墨西哥割让上加利福尼亚与新墨西哥，承认格兰德河为界，得1500万美元。', SM, wikidata='Q616109')
ev('Caste War of Yucatán', '尤卡坦种姓战争', 'evt.war', 1847, 1901, [(YUC, 'party', ''), (MEX, 'party', ''), (CSC, 'party', '')],
   'The Maya rising of 30 July 1847, which nearly took Mérida and Campeche (1848), left the east and south to the independent Maya of Chan Santa Cruz until '
   'the Mexican occupation of 1901.', '1847年7月30日之玛雅起事几乎攻占梅里达与坎佩切（1848年），东部与南部归于昌圣克鲁斯之独立玛雅人，至1901年墨西哥占领。', SC,
   wikidata='Q772814')
ev('Reincorporation of Yucatán', '尤卡坦重新并入', 'evt.unification', 1848, 1848, [(YUC, 'party', EN_), (MEX, 'party', '')],
   'Governor Barbachano decreed Yucatán\'s return to Mexico on 17 August 1848 in exchange for Mexican aid against the Maya rising.', '首长巴尔巴查诺于1848年8月17日'
   '宣布尤卡坦重归墨西哥，以换取墨西哥援助对抗玛雅起事。', SY)
ev('Plan of the Hospicio', '救济院计划', 'evt.revolt', 1852, 1853, [(MEX, 'party', PH_)],
   'The conservative rising of Guadalajara (October 1852) forced Arista out and recalled Santa Anna, who took office on 20 April 1853.', '瓜达拉哈拉之保守派起事'
   '（1852年10月）迫使阿里斯塔下台并召回圣安纳，其于1853年4月20日就职。', SM)
ev('Gadsden Purchase', '加兹登购地', 'evt.treaty', 1853, 1854, [(MEX, 'party', ''), (USA, 'party', '')],
   'Santa Anna sold the Mesilla valley to the United States (treaty of 30 December 1853, ratified 1854).', '圣安纳将梅西利亚河谷出售予美国（1853年12月30日条约，'
   '1854年批准）。', SM, wikidata='Q827212')
ev('Plan of Ayutla', '阿尤特拉计划', 'evt.revolution', 1854, 1855, [(MEX, 'party', PH_)],
   'Álvarez\'s and Comonfort\'s liberal revolution of 1 March 1854 drove Santa Anna out (August 1855).', '阿尔瓦雷斯与科蒙福特于1854年3月1日发动之自由派革命，'
   '迫使圣安纳出走（1855年8月）。', SM, wikidata='Q538766')
ev('Federal Constitution of 1857', '1857年联邦宪法', 'evt.constitution', 1857, 1857, [(MEX, 'party', '')],
   'The liberal constitution of 5 February 1857: individual rights, a single-chamber Congress, no established religion named.', '1857年2月5日自由派宪法：个人权利，'
   '一院制国会，未定国教。', SM, wikidata='Q1009194')
ev('Plan of Tacubaya', '塔库巴亚计划', 'evt.coup', 1857, 1857, [(MEX, 'party', PH_)],
   'Zuloaga\'s plan of 17 December 1857, which Comonfort joined, annulled the constitution and opened the Reform War.', '1857年12月17日苏洛阿加之计划，科蒙福特附从，'
   '废除宪法，揭开改革战争。', SM, wikidata='Q9060398')
ev('Reform War', '改革战争', 'evt.civil_war', 1857, 1861, [(MEX, 'party', '')],
   'The civil war between Juárez\'s Liberals and the Conservatives in Mexico City, ended by the battle of Calpulalpan (22 December 1860) and Juárez\'s '
   'return (11 January 1861).', '华雷斯自由派与墨西哥城保守派之内战，以卡尔普拉尔潘之战（1860年12月22日）与华雷斯返回（1861年1月11日）告终。', SM, wikidata='Q2091916')
ev('Juárez\'s return to Mexico City', '华雷斯返回墨西哥城', 'evt.restoration', 1861, 1861, [(MEX, 'party', PH_)],
   'Juárez entered the capital on 11 January 1861; Congress declared him president (15 June 1861).', '华雷斯于1861年1月11日进入首都；国会宣布其为总统（1861年6月15日）。',
   SM)
ev('Second French intervention in Mexico', '第二次法国干涉墨西哥', 'evt.war', 1861, 1867, [(MEX, 'party', ''), (FRA2, 'party', '')],
   'France, Britain and Spain landed at Veracruz (December 1861 – January 1862); the French fought on alone, took Mexico City (June 1863) and installed '
   'Maximilian, and withdrew in 1866–1867.', '法、英、西三国于韦拉克鲁斯登陆（1861年12月—1862年1月）；法国独自续战，攻占墨西哥城（1863年6月）并扶立马克西米利安，'
   '1866—1867年撤军。', SM, wikidata='Q952881')
ev('Battle of Puebla', '普埃布拉战役', 'evt.battle', 1862, 1862, [(MEX, 'party', ''), (FRA2, 'party', '')],
   'Zaragoza\'s army repulsed the French at Puebla on 5 May 1862.', '1862年5月5日萨拉戈萨之军于普埃布拉击退法军。', SM, wikidata='Q1061228')
ev('Siege of Querétaro', '克雷塔罗之围', 'evt.siege', 1867, 1867, [(MEX, 'party', PH_)],
   'Escobedo\'s republican army took Querétaro (15 May 1867) and Maximilian was shot (19 June 1867); Mexico City surrendered (21 June 1867).',
   '埃斯科韦多之共和军攻占克雷塔罗（1867年5月15日），马克西米利安被枪决（1867年6月19日）；墨西哥城投降（1867年6月21日）。', SM, wikidata='Q3486010')
ev('Plan of Tuxtepec', '图斯特佩克计划', 'evt.revolt', 1876, 1876, [(MEX, 'party', PH_)],
   'Díaz\'s rising against Lerdo\'s re-election (January 1876) won at Tecoac (16 November 1876).', '迪亚斯反对莱尔多连任之起事（1876年1月）于特科阿克获胜'
   '（1876年11月16日）。', SM, wikidata='Q7200933')
ev('Spenser–Mariscal treaty', '斯潘塞—马里斯卡尔条约', 'evt.treaty', 1893, 1893, [(MEX, 'party', ''), (GBR, 'party', ''), (CSC, 'affected', '')],
   'The treaty of 8 July 1893 fixed the border of British Honduras and closed the colony\'s arms trade with the Maya of Chan Santa Cruz.', '1893年7月8日条约'
   '划定英属洪都拉斯边界，并关闭该殖民地与昌圣克鲁斯玛雅人之军火贸易。', SC)
ev('Mexican Revolution', '墨西哥革命', 'evt.revolution', 1910, 1920, [(MEX, 'party', '')],
   'From Madero\'s Plan of San Luis Potosí (20 November 1910) through the fall of Díaz, Huerta\'s coup, the war of the factions and the constitution of '
   '1917, to Obregón\'s presidency (December 1920).', '自马德罗之《圣路易斯波托西计划》（1910年11月20日）起，历迪亚斯倒台、韦尔塔政变、派系战争与1917年宪法，'
   '至奥夫雷贡出任总统（1920年12月）。', SM, wikidata='Q214426')
ev('Treaty of Ciudad Juárez', '华雷斯城条约', 'evt.treaty', 1911, 1911, [(MEX, 'party', PH_)],
   'Signed on 21 May 1911 between Díaz\'s government and Madero: Díaz resigned (25 May) and de la Barra became interim president.', '1911年5月21日迪亚斯政府与'
   '马德罗签订：迪亚斯辞职（5月25日），德拉巴拉任临时总统。', SM)
ev('Ten Tragic Days', '悲惨十日', 'evt.coup', 1913, 1913, [(MEX, 'party', PH_)],
   'The rising in Mexico City (9–19 February 1913) ended with Huerta\'s coup and the murder of Madero and Pino Suárez.', '墨西哥城起事（1913年2月9—19日）以'
   '韦尔塔政变及马德罗与皮诺·苏亚雷斯遇害告终。', SM, wikidata='Q1187198')
ev('United States occupation of Veracruz', '美国占领韦拉克鲁斯', 'evt.invasion', 1914, 1914, [(MEX, 'affected', ''), (USA, 'party', '')],
   'American forces landed at Veracruz on 21 April 1914 and held the port until 23 November 1914.', '美军于1914年4月21日在韦拉克鲁斯登陆，据守该港至1914年11月23日。',
   SM, wikidata='Q1316711')
ev('Convention of Aguascalientes', '阿瓜斯卡连特斯国民大会', 'evt.congress', 1914, 1914, [(MEX, 'party', PH_)],
   'The revolutionary chiefs met from 10 October to 9 November 1914, broke with Carranza and named Eulalio Gutiérrez provisional president.', '革命首领于'
   '1914年10月10日至11月9日集会，与卡兰萨决裂，推举欧拉利奥·古铁雷斯为临时总统。', SM, wikidata='Q3689657')
ev('Constitution of 1917', '1917年宪法', 'evt.constitution', 1917, 1917, [(MEX, 'party', PH_)],
   'The constitution of 5 February 1917, drafted at Querétaro: land reform (art. 27), labour rights (art. 123) and secular education.', '1917年2月5日宪法，'
   '于克雷塔罗起草：土地改革（第27条）、劳工权利（第123条）与世俗教育。', SM, wikidata='Q2170072')
ev('Cristero War', '基督战争', 'evt.civil_war', 1926, 1929, [(MEX, 'party', '')],
   'The Catholic rising against Calles\'s anticlerical laws (1926–1929), ended by the arrangements of June 1929.', '天主教徒反抗卡列斯反教权法律之起事（1926—1929年），'
   '以1929年6月之协议告终。', SM, wikidata='Q279662')
ev('Founding of the National Revolutionary Party', '国民革命党成立', 'evt.reform', 1929, 1929, [(MEX, 'party', PH_)],
   'Calles founded the PNR at Querétaro on 4 March 1929, uniting the revolutionary factions in one ruling party.', '卡列斯于1929年3月4日在克雷塔罗创立国民革命党，'
   '将革命诸派统合为一个执政党。', SM)
ev('Mexican oil expropriation', '墨西哥石油国有化', 'evt.reform', 1938, 1938, [(MEX, 'party', '')],
   'Cárdenas nationalised the foreign oil companies on 18 March 1938 (Pemex).', '卡德纳斯于1938年3月18日将外国石油公司收归国有（墨西哥石油公司）。', SM,
   wikidata='Q2161196')
ev('Founding of the Institutional Revolutionary Party', '革命制度党成立', 'evt.reform', 1946, 1946, [(MEX, 'party', PH_)],
   'The Party of the Mexican Revolution was refounded as the PRI on 18 January 1946, with a civilian candidate, Miguel Alemán.', '墨西哥革命党于1946年1月18日'
   '改组为革命制度党，推出文人候选人米格尔·阿莱曼。', SM)
ev('Tlatelolco massacre', '特拉特洛尔科屠杀', 'evt.mass_atrocity', 1968, 1968, [(MEX, 'party', '')],
   'The army and the Olympia battalion fired on student protesters in the Plaza de las Tres Culturas on 2 October 1968.', '1968年10月2日军队与奥林匹亚营在三种文化广场向'
   '抗议学生开火。', SM, wikidata='Q909737')
ev('Mexican debt crisis of 1982', '1982年墨西哥债务危机', 'evt.economic_crisis', 1982, 1982, [(MEX, 'party', PH_)],
   'Mexico declared on 20 August 1982 that it could not service its foreign debt; the banks were nationalised and austerity followed.', '墨西哥于1982年8月20日'
   '宣布无力偿付外债；随即银行国有化并实行紧缩。', SM)
ev('North American Free Trade Agreement', '北美自由贸易协定', 'evt.treaty', 1994, 1994, [(MEX, 'party', ''), (USA, 'party', '')],
   'The free-trade agreement of Mexico, the United States and Canada came into force on 1 January 1994.', '墨西哥、美国与加拿大之自由贸易协定于1994年1月1日生效。',
   SM, wikidata='Q181574')
ev('Zapatista uprising', '萨帕塔起义', 'evt.revolt', 1994, 1994, [(MEX, 'party', '')],
   'The EZLN rose in Chiapas on 1 January 1994; a ceasefire followed on 12 January.', '萨帕塔民族解放军于1994年1月1日在恰帕斯起事；1月12日停火。', SM,
   wikidata='Q23895035')
ev('2000 Mexican general election', '2000年墨西哥大选', 'evt.election', 2000, 2000, [(MEX, 'party', PH_)],
   'Vicente Fox of the PAN won the presidency on 2 July 2000, ending the ruling party\'s 71 years in power.', '国家行动党之比森特·福克斯于2000年7月2日赢得总统选举，'
   '终结执政党71年之执政。', SM, wikidata='Q3645480')
# Chan Santa Cruz and the Yaqui
ev('Founding of Chan Santa Cruz', '昌圣克鲁斯建立', 'evt.independence', 1850, 1850, [(CSC, 'party', ST_)],
   'José María Barrera\'s Speaking Cross at the cenote of Chan Santa Cruz (1850) became the seat of the rebel Maya and of their state.', '何塞·玛丽亚·巴雷拉'
   '于昌圣克鲁斯天然井之会说话的十字架（1850年）成为起事玛雅人及其国家之驻地。', SC, start_precision=CA)
ev('Capture of Bacalar (1858)', '攻取巴卡拉尔（1858年）', 'evt.siege', 1858, 1858, [(CSC, 'party', PH_)],
   'Venancio Puc\'s forces took Bacalar in February 1858 and killed most of its garrison and people, opening the trade route to British Honduras.',
   '维南西奥·普克之军于1858年2月攻取巴卡拉尔，杀其守军与居民大半，打通通往英属洪都拉斯之商路。', SC)
ev('Death of Bonifacio Novelo', '博尼法西奥·诺韦洛之死', 'evt.succession', 1868, 1868, [(CSC, 'party', PH_)],
   'The last Patron of the Cross died in June 1868; the generals under Crescencio Poot ruled thereafter.', '末任十字架守护者于1868年6月去世；其后由克雷森西奥·波特'
   '率领之将领统治。', SC, start_precision=XA)
ev('Mexican occupation of Chan Santa Cruz', '墨西哥占领昌圣克鲁斯', 'evt.invasion', 1901, 1901, [(CSC, 'affected', EN_), (MEX, 'party', '')],
   'General Ignacio Bravo\'s troops entered Chan Santa Cruz on 4 May 1901; the federal Territory of Quintana Roo was created in 1902.', '伊格纳西奥·布拉沃将军之军队于'
   '1901年5月4日进入昌圣克鲁斯；1902年设立金塔纳罗奥联邦领地。', SC)
ev('Yaqui rising of 1875', '1875年雅基起事', 'evt.revolt', 1875, 1875, [(YAQ, 'party', ST_), (MEX, 'affected', '')],
   'Cajeme, alcalde mayor of the Yaqui, joined the opposition to Governor Pesqueira at the end of 1875 and united the eight towns under his rule.',
   '雅基区长卡赫梅于1875年末加入反对佩斯克伊拉州长之阵营，将八镇统合于其统治之下。', SC)
ev('Fall of El Añil and Buatachive', '阿尼尔与布阿塔奇韦陷落', 'evt.battle', 1886, 1886, [(YAQ, 'affected', EN_), (MEX, 'party', '')],
   'The federal columns under General Martínez took the Yaqui forts of El Añil and Buatachive (May 1886); Cajeme fled to the mountains.', '马丁内斯将军所率'
   '联邦纵队攻占雅基之阿尼尔与布阿塔奇韦要塞（1886年5月）；卡赫梅逃入山中。', SC)

# ------------------------------------------------------------------ 9. relations of the added polities
d.add_relation(CSC, MEX, 'split_from', start=1850, certainty=PB, source=CSRC, note_en='the Maya of the Caste War, out of Yucatán\'s territory',
               note_zh='种姓战争之玛雅人，脱离尤卡坦境域')
d.add_relation(CSC, MEX, 'merged_into', start=1901, certainty=CT, source=CSRC, note_en='occupied by the Mexican army (4 May 1901); Territory of Quintana Roo '
               '(1902)', note_zh='墨西哥军队占领（1901年5月4日）；金塔纳罗奥领地（1902年）')
d.add_relation(YAQ, MEX, 'split_from', start=1875, certainty=PB, source=CSRC, note_en='Cajeme\'s rising against Sonora', note_zh='卡赫梅反抗索诺拉之起事')
d.add_relation(YAQ, MEX, 'merged_into', start=1886, certainty=CT, source=CSRC, note_en='the federal conquest of the Yaqui valley', note_zh='联邦征服雅基河谷')

# ------------------------------------------------------------------ 10. records (exclusions.csv): C031, C035, C038 (D12, D13, D15 a)
XS = []
def X(**k):
    XS.append(d.add_exclusion(**k))
X(name_en='Insurgent government of the Congress of Anáhuac ("América Mexicana", 1813–1815)', name_zh='阿纳瓦克议会之起义政府（“墨西哥美洲”，1813—1815年）',
  start=1813, end=1815, start_precision=XA, end_precision=XA, region_id=REG, outcome='i3', related_polity_id=EMP, source=X2(W, CSW, WSM),
  reason_en='Tested in B3 (S356 C031; D12 a). Morelos\'s Congress of Chilpancingo declared the independence of "Northern America" on 6 November 1813 and '
            'gave "Mexican America" the Constitution of Apatzingán (22 October 1814), with a Supreme Government of three; it "exercised de facto '
            'governmental functions in territories under insurgent control, even though that control remained incomplete and contested", and after '
            'Valladolid (December 1813) and the loss of Chilpancingo "royalist pressure forced the Congress to become itinerant" (enwiki); Morelos '
            'was taken in November 1815 and the Congress dissolved at Tehuacán (15 December 1815, "Insurrection extinguished", WorldStatesmen). Its '
            'forces held guerrilla zones in the south that changed hands with the campaigns, not a frontier inside which the viceroyalty\'s officials '
            'and courts did not run (v1.57 I3 note), so it fails I3. Cliopatria\'s "Mexicans" layer (1811–1819) maps these zones. The earlier junta '
            'of Zitácuaro is recorded with the colonies (X1571). Under D12 b it would be added 1813–1815 (S359)',
  reason_zh='于B3检验（S356 C031；D12 a）。莫雷洛斯之奇尔潘辛戈议会于1813年11月6日宣布“北美洲”独立，并于1814年10月22日颁布《阿帕钦甘宪法》予“墨西哥美洲”，设三人最高政府；'
            '其“在起义军控制之地区行使事实上之政府职能，然该控制始终不完整且有争议”，巴利亚多利德之战（1813年12月）与失去奇尔潘辛戈后，“保王派压力迫使议会流动”（英文维基）；'
            '莫雷洛斯于1815年11月被俘，议会于特瓦坎解散（1815年12月15日，“起义熄灭”，WorldStatesmen）。其武装据有南方随战事易手之游击区，而非总督辖区官员与法院不及之边界'
            '（v1.57 I3注），故不符I3。Cliopatria“Mexicans”图层（1811—1819年）所绘即此等地区。此前之锡塔夸罗执政委员会记入殖民地（X1571）。依D12 b，将以1813—1815年添加（S359）')
X(name_en='Free Chiapas (the Provisional Supreme Government Junta of Chiapas, 1823–1824)', name_zh='自由恰帕斯（恰帕斯临时最高政府执政委员会，1823—1824年）',
  start=1823, end=1824, start_precision=XA, end_precision=XA, region_id=REG, outcome='i1', related_polity_id=MEX, source=X2(W, CSW, WSM),
  reason_en='Tested in B3 (S356 C035; D13 a). After the fall of the empire Chiapas set up a Provisional Supreme Government Junta (8 June 1823) and '
            'declared its "absolute" independence (31 July 1823), recognised by the United Provinces of Central America; Filísola dissolved the junta '
            '(5 September 1823), the leaders of the Plan de Chiapas Libre then proclaimed "the right of Chiapas Province to chose between Mexico or '
            'Central America" (24 October 1823), the junta was re-installed (31 October 1823) and, after the referendum, "proclaims the definitive '
            'incorporation of Chiapas into Mexico" (14 September 1824) (WorldStatesmen "Mexico": Chiapas; enwiki "Chiapas"). The junta claimed the '
            'right to choose which state to join, not a state of its own, and its first government lasted five weeks: under the S322 R5 a note a '
            'government that claims only a place in a state it seeks to join is not a polity (i1, with the United Mexican States, P00999). Under D13 '
            'b it would be added 1823–1824 (S359)',
  reason_zh='于B3检验（S356 C035；D13 a）。帝国倾覆后恰帕斯设临时最高政府执政委员会（1823年6月8日），宣布“完全”独立（1823年7月31日），获中美洲联合省承认；菲利索拉解散'
            '该委员会（1823年9月5日），《自由恰帕斯计划》领袖遂宣布“恰帕斯省有权在墨西哥与中美洲之间选择”（1823年10月24日），委员会重设（1823年10月31日），经公民投票后“宣布恰帕斯'
            '最终并入墨西哥”（1824年9月14日）（WorldStatesmen“Mexico”：Chiapas；英文维基“Chiapas”）。该委员会主张择国而入之权，而非自成一国，其首届政府仅存五周：依S322 R5 a，'
            '仅主张于其欲加入之国家中占一席之政府不构成政体（i1，归入墨西哥合众国，P00999）。依D13 b，将以1823—1824年添加（S359）')
X(name_en='Icaiché Maya ("pacíficos del sur" of Chichanhá and Icaiché, c. 1853 – 1890s)', name_zh='伊凯切玛雅人（奇昌哈与伊凯切之“南方和平派”，约1853—1890年代）',
  start=1853, end=1899, start_precision=XA, end_precision=CA, region_id=REG, outcome='i1', related_polity_id=MEX, source=X2(W, CSW, XIN),
  reason_en='Tested in B3 (S356 C038; D15 a). The Maya of the south, with their capital at Chichanhá and from 1863 at Icaiché, made peace in 1853: "the '
            'caciques of the South, José María Tzuc, Andrés Tzima and Juan José Cal, made peace with the plenipotentiary agents of the Mexican Government" '
            '(Sapper), and were called pacíficos del sur for that treaty (INAH); they were "Catholics who recognised the limited sovereignty of Mexico" '
            '(Yaeger et al., after Reed), and their generals Tzuc and Marcos Canul, who raided British Honduras (Orange Walk, 1872), were "said ... to be '
            'in the service of the government of Campeche" (FRUS 1873). A people that recognised the republic\'s sovereignty and whose chiefs held '
            'Mexican commissions is not a polity (I1; the S322 R5 a note; as the Talamanca kings, X1572). Under D15 b it would be added c. 1853 – 1890s '
            '(S359)',
  reason_zh='于B3检验（S356 C038；D15 a）。南方玛雅人以奇昌哈、1863年起以伊凯切为中心，于1853年议和：“南方酋长何塞·玛丽亚·楚克、安德烈斯·奇马与胡安·何塞·卡尔与墨西哥政府'
            '全权代表议和”（萨珀），因此约而称“南方和平派”（INAH）；其为“承认墨西哥有限主权之天主教徒”（耶格尔等，据里德），其将领楚克与马科斯·卡努尔袭击英属洪都拉斯（奥兰治沃克，'
            '1872年），“据称……为坎佩切政府效力”（FRUS 1873）。承认共和国主权、其首领持墨西哥委任之民族不构成政体（I1；S322 R5 a注；同塔拉曼卡诸王，X1572）。依D15 b，'
            '将以约1853—1890年代添加（S359）')

# ------------------------------------------------------------------ 11. administrations (W10; D16 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='United States occupation of Mexico City and central Mexico (1847–1848)', name_zh='美国占领墨西哥城与墨西哥中部（1847—1848年）',
    type='military_occupation', start=1847, end=1848, admin_polity_ids=USA, present_day_codes='MEX', source=X2(W, MXW, WSM),
    note_en='W10 (S359; X1572): Scott\'s army held Mexico City from 14 September 1847 (and Veracruz, Puebla and the northern towns) under the commanding '
            'generals Scott, Butler and Kearny until the evacuation after the Treaty of Guadalupe Hidalgo (12 June – 1 August 1848); the Mexican '
            'government sat at Querétaro, so there is no gap.',
    note_zh='W10（S359；X1572）：斯科特之军自1847年9月14日起据有墨西哥城（及韦拉克鲁斯、普埃布拉与北方诸城），由斯科特、巴特勒与卡尼诸司令统辖，至《瓜达卢佩—伊达尔戈条约》后'
            '撤离（1848年6月12日—8月1日）；墨西哥政府驻克雷塔罗，故无中断。')
ADM(name_en='Second Mexican Empire (1863–1867)', name_zh='墨西哥第二帝国（1863—1867年）', type='client_state', start=1863, end=1867, admin_polity_ids=FRA2,
    present_day_codes='MEX', wikidata='Q371334', source=X2(W, MXW, WSM),
    note_en='W10 (S359; S62: I2 v1.22 T3, retired P01023; D16 a): the Superior Governing Junta and the Regency installed by the French army in Mexico '
            'City (June–July 1863), Maximilian\'s empire from his acceptance (10 April 1864) and landing (29 May 1864), held up by Bazaine\'s '
            'expeditionary corps until its withdrawal (March 1867), ended by the fall of Querétaro (15 May 1867) and Mexico City (21 June 1867). '
            'Juárez\'s republic (P00999) held the north throughout, so the republic has no gap.',
    note_zh='W10（S359；S62：I2 v1.22 T3，已退役之P01023；D16 a）：法军于墨西哥城扶立之最高执政委员会与摄政（1863年6—7月），马克西米利安之帝国自其接受皇位（1864年4月10日）'
            '与登陆（1864年5月29日）起，赖巴赞之远征军维持，至其撤离（1867年3月），以克雷塔罗（1867年5月15日）与墨西哥城（1867年6月21日）之陷落告终。华雷斯之共和国（P00999）'
            '始终据有北方，故共和国无中断。')
ADM(name_en='United States occupation of Veracruz (1914)', name_zh='美国占领韦拉克鲁斯（1914年）', type='military_occupation', start=1914, end=1914,
    admin_polity_ids=USA, present_day_codes='MEX', wikidata='Q1316711', source=X2(W, MXW),
    note_en='W10 (S359; X1572): American forces landed on 21 April 1914 and governed the port under Funston until 23 November 1914, when they handed it to '
            'Carranza\'s forces.', note_zh='W10（S359；X1572）：美军于1914年4月21日登陆，由芬斯顿治理该港，至1914年11月23日移交卡兰萨之军。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S356)
for pid_, name, rel_, q, nen, nzh in [
        (EMP, 'First Mexican Empire', 'same', 'Q285658', 'Layer 1822–1823 (3,628.0, with Central America) (date_check: start +1)', '图层1822—1823年（3,628.0，'
         '含中美洲）（date_check：起始+1）'),
        (MEX, 'Federated Republic of Mexico', 'part', 'Q1109279', 'Layer 1824–1835 (3,188.2): the republic\'s years 1824–1835', '图层1824—1835年（3,188.2）：'
         '共和国1824—1835年'),
        (MEX, 'Centralist Republic of Mexico', 'part', 'Q5062192', 'Layers 1836–1845 (2,814.0 → 2,503.1 without Yucatán and the Rio Grande → 2,813.0)',
         '图层1836—1845年（2,814.0→不含尤卡坦与格兰德河2,503.1→2,813.0）'),
        (MEX, 'Second Federal Republic of Mexico', 'part', 'Q7443295', 'Layers 1846–1864 (2,796.7 → 2,086.4 after 1848 → 1,775.1 in 1864 under the French)',
         '图层1846—1864年（2,796.7→1848年后2,086.4→1864年法国治下1,775.1）'),
        (MEX, 'Mexico', 'part', 'Q96', 'Layers 1868–1912 and 1920–2024 (2,004.0 → 1,994.9); no layer for 1913–1919 (date_check: the 1865–1867 years are in '
         '"Second Mexican Empire", A0903)', '图层1868—1912年与1920—2024年（2,004.0→1,994.9）；1913—1919年无图层（date_check：1865—1867年见“Second Mexican Empire”，'
         'A0903）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): the national flags (Commons files listed on the enwiki pages)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (EMP, 1821, 1823, 'Flag of Mexico (1821-1823).svg', 'Flag of the Mexican Empire', '墨西哥帝国国旗', PB, 'The green, white and red tricolour with the '
         'crowned eagle adopted on 2 November 1821 (WorldStatesmen "2 Nov 1821 - 14 Apr 1823")', '1821年11月2日采用之绿白红三色旗，饰戴冠之鹰（WorldStatesmen'
         '“2 Nov 1821 - 14 Apr 1823”）'),
        (MEX, 1823, 1893, 'Flag of Mexico (1823-1864, 1867-1893).svg', 'Flag of Mexico', '墨西哥国旗', CT, 'The republican eagle without a crown, from 14 '
         'April 1823 (WorldStatesmen); kept by Juárez\'s government during the intervention', '1823年4月14日起之无冠共和之鹰（WorldStatesmen）；干涉期间华雷斯政府沿用'),
        (MEX, 1893, 1916, 'Flag of Mexico (1893-1916).svg', 'Flag of Mexico', '墨西哥国旗', PB, 'The frontal eagle of the Porfiriato (enwiki "Flag of Mexico"; '
         'WorldStatesmen dates the variants 1880 and 1899)', '波菲里奥时期之正面鹰（英文维基“Flag of Mexico”；WorldStatesmen定其变体于1880年与1899年）'),
        (MEX, 1916, 1934, 'Flag of Mexico (1916-1934).svg', 'Flag of Mexico', '墨西哥国旗', CT, 'Carranza\'s eagle in profile, decree of 20 September 1916',
         '卡兰萨之侧面鹰，1916年9月20日法令'),
        (MEX, 1934, 1968, 'Flag of Mexico (1934-1968).svg', 'Flag of Mexico', '墨西哥国旗', CT, 'The eagle of 5 February 1934 (WorldStatesmen)',
         '1934年2月5日之鹰（WorldStatesmen）'),
        (MEX, 1968, '', 'Flag of Mexico.svg', 'Flag of Mexico', '墨西哥国旗', CT, 'Adopted 16 September 1968, confirmed by the law of 1984', '1968年9月16日采用，'
         '1984年法律确认'),
        (YUC, 1841, 1843, 'Flag of the Republic of Yucatan.svg', 'Flag of the Republic of Yucatán', '尤卡坦共和国国旗', PB, 'Raised at Mérida on 16 March 1841: '
         'a green field with five stars for the departments beside red, white and red bands (enwiki)', '1841年3月16日于梅里达升起：绿地饰代表五省之五星，旁为红、白、红三条'
         '（英文维基）'),
        (YUC, 1846, 1848, 'Flag of the Republic of Yucatan.svg', 'Flag of the Republic of Yucatán', '尤卡坦共和国国旗', PB, 'The same flag after the declaration of '
         '1846', '1846年宣言后沿用同一旗帜')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
COUPS = g('D', 'Coups and civil wars.', '政变与内战。')
MILR = g('D', 'Military rule.', '军人统治。')
SMALL = g('C', 'Small army.', '小规模军队。')
NOARMS = g('D', 'No metal or firearms industry.', '无金属或火器工业。')
RT = {
  EMP: [CC(g('D', 'Treasury bankrupt after the war.', '战后国库破产。'), g('C', 'Army of the Three Guarantees.', '三保证军。'), OR, OR,
           g('C', 'Provisional regency awaiting a monarch.', '待君之临时摄政。'), g('B', 'Castes abolished by the Plan of Iguala.', '《伊瓜拉计划》废除种姓。')),
        CC(g('D', 'Bankruptcy and forced loans.', '破产与强制借款。'), g('C', 'Lost the army\'s loyalty.', '失去军队效忠。'), OR, OR,
           g('D', 'Congress dissolved; emperor overthrown.', '解散国会；皇帝被推翻。'), OR)],
  MEX: [CC(g('C', 'British loans, mining hopes.', '英国借款，矿业期望。'), SMALL, OR, OR, g('C', 'Provisional triumvirate; constituent congress.', '临时三人执政；制宪国会。'), OR),
        CC(g('D', 'Mining slump; loans defaulted.', '矿业萧条；借款违约。'), g('B', 'Repelled the Spanish reconquest, 1829.', '击退西班牙1829年重征。'), OR, OR,
           COUPS, g('B', 'Slavery abolished, 1829.', '1829年废除奴隶制。')),
        CC(g('D', 'Stagnation and forced loans.', '停滞与强制借款。'), g('D', 'Lost Texas; Pastry War.', '失去得克萨斯；糕点战争。'), OR, OR,
           g('D', 'Pronunciamientos and secessions.', '“宣言”起事与分离。'), OR),
        CC(g('D', 'War losses; indemnity spent.', '战争损失；赔款耗尽。'), g('D', 'Defeated; lost half the territory.', '战败；失去半壁国土。'), OR, OR,
           g('C', 'Constitutional rule after 1848.', '1848年后宪政统治。'), g('D', 'Caste War in Yucatán.', '尤卡坦种姓战争。')),
        CC(g('D', 'Sold the Mesilla to pay debts.', '出售梅西利亚以偿债。'), SMALL, g('C', 'National anthem adopted, 1854.', '1854年采用国歌。'), OR,
           g('D', 'Personal dictatorship.', '个人独裁。'), OR),
        CC(g('C', 'Church and communal lands put on sale.', '出售教会与公社土地。'), SMALL, OR, OR, g('B', 'Liberal constitution of 1857.', '1857年自由派宪法。'),
           g('B', 'Fueros abolished; equality before the law.', '废除特权；法律面前平等。')),
        CC(g('D', 'Civil war devastation.', '内战破坏。'), g('C', 'Liberal victory in the civil war.', '自由派赢得内战。'), OR, OR,
           g('D', 'Rival governments.', '对立政府。'), g('B', 'Reform Laws: civil registry, secular state.', '改革法：民事登记，世俗国家。')),
        CC(g('D', 'Default, war and occupation.', '违约、战争与占领。'), g('B', 'Won at Puebla; outlasted the French.', '普埃布拉获胜；坚持至法军撤离。'), OR, OR,
           g('C', 'Government in the field.', '流动政府。'), OR),
        CC(g('C', 'Recovery after the wars.', '战后复苏。'), SMALL, g('B', 'Free secular primary schooling.', '免费世俗初等教育。'),
           g('B', 'Mexico City–Veracruz railway, 1873.', '1873年墨西哥城—韦拉克鲁斯铁路。'), g('B', 'Restored constitutional order.', '恢复宪政秩序。'), OR),
        CC(g('A', 'Railways, mining and export boom.', '铁路、矿业与出口繁荣。'), g('C', 'Rurales; wars on the Yaqui and Maya.', '乡警；对雅基与玛雅之战。'),
           g('B', 'Modernismo and national institutions.', '现代主义与国家文化机构。'), g('B', 'Railways from 600 to 19,000 km.', '铁路由600公里增至19,000公里。'),
           g('D', 'Managed re-elections; dictatorship.', '受操控之连任；独裁。'), g('D', 'Peonage and land concentration.', '债役与土地集中。')),
        CC(OR, g('D', 'Revolts of Orozco and Zapata.', '奥罗斯科与萨帕塔之叛乱。'), OR, OR, g('B', 'Free elections of 1911.', '1911年自由选举。'), OR),
        CC(g('D', 'War economy and default.', '战时经济与违约。'), g('D', 'Civil war; Veracruz occupied.', '内战；韦拉克鲁斯被占。'), OR, OR, MILR,
           g('D', 'Repression and political murders.', '镇压与政治谋杀。')),
        CC(g('D', 'Civil war and worthless paper money.', '内战与纸币贬值。'), g('C', 'Constitutionalists won at Celaya.', '护宪派于塞拉亚获胜。'), OR, OR,
           g('C', 'Rival governments; new constitution.', '对立政府；新宪法。'), g('B', 'Land and labour decrees.', '土地与劳工法令。')),
        CC(g('C', 'Oil boom, then the Cristero war.', '石油繁荣，继而基督战争。'), g('D', 'Revolts and the Cristero War.', '叛乱与基督战争。'),
           g('A', 'Muralism; Vasconcelos\'s schools.', '壁画运动；巴斯孔塞洛斯之学校。'), OR, g('C', 'Elections amid revolts and assassinations.', '叛乱与暗杀中之选举。'),
           g('B', 'Land reform begins; labour rights.', '土地改革开始；劳工权利。')),
        CC(g('B', 'Oil nationalised; industry grew.', '石油国有化；工业增长。'), SMALL, g('A', 'Muralists; Spanish exiles; UNAM autonomy.', '壁画家；西班牙流亡者；'
           '墨西哥国立自治大学自治。'), OR, g('C', 'One-party dominance.', '一党独大。'), g('A', 'Cárdenas\'s land reform and schools.', '卡德纳斯之土地改革与学校。')),
        CC(g('A', 'Mexican miracle: about 6% yearly growth.', '墨西哥奇迹：年增长约6%。'), SMALL, g('A', 'Paz, Rulfo, Fuentes; Mexican cinema.', '帕斯、鲁尔福、富恩特斯；'
           '墨西哥电影。'), g('B', 'Industrialisation; Pemex; electrification.', '工业化；墨西哥石油公司；电气化。'), g('D', 'Hegemonic party; Tlatelolco massacre.',
           '霸权党；特拉特洛尔科屠杀。'), g('B', 'Social security; women\'s vote, 1953.', '社会保障；1953年妇女选举权。')),
        CC(g('C', 'Debt and peso crises; NAFTA.', '债务与比索危机；北美自贸协定。'), SMALL, g('B', 'Universities and letters.', '大学与文学。'),
           g('B', 'Export manufacturing.', '出口制造业。'), g('C', 'Electoral opening; autonomous IFE.', '选举开放；自主之联邦选举机构。'),
           g('C', 'Real wages fell after 1982 and 1994.', '1982年与1994年后实际工资下降。')),
        CC(g('B', 'Large middle-income economy.', '大型中等收入经济体。'), g('C', 'Army fighting the cartels.', '军队打击贩毒集团。'), g('B', 'Universities, cinema and '
           'letters.', '大学、电影与文学。'), g('B', 'Automotive and electronics industry.', '汽车与电子工业。'), g('B', 'Elections with alternation of parties.',
           '政党轮替之选举。'), g('C', 'Cartel violence; poverty reduced.', '贩毒集团暴力；贫困减少。'))],
  YUC: [CC(g('C', 'Sugar and henequen; own customs.', '蔗糖与龙舌兰纤维；自有关税。'), g('B', 'Beat Santa Anna\'s invasion, 1843.', '1843年击败圣安纳之入侵。'), OR, OR,
           g('B', 'Constitution with amparo and freedom of worship.', '载有保护令与宗教自由之宪法。'), g('D', 'Maya debt peonage.', '玛雅人之债役。')),
        CC(g('D', 'War devastation.', '战争破坏。'), g('D', 'Nearly overrun in the Caste War.', '种姓战争中几被攻陷。'), OR, OR,
           g('D', 'Civil war; sovereignty offered away.', '内战；献出主权。'), g('D', 'Caste War massacres.', '种姓战争之屠杀。'))],
  CSC: [CC(g('D', 'War and subsistence farming.', '战争与自给农业。'), g('B', 'Held off the Yucatecan armies.', '抵御尤卡坦军队。'),
           g('C', 'Maya church of the Cross.', '十字架之玛雅教会。'), NOARMS, g('C', 'Generals with the oracle Cross.', '将领与神谕十字架。'),
           g('D', 'Captives enslaved.', '俘虏沦为奴隶。')),
        CC(g('C', 'Arms and timber trade with Belize.', '与伯利兹之军火与木材贸易。'), g('B', 'Took Bacalar, 1858.', '1858年攻取巴卡拉尔。'),
           g('C', 'Speaking Cross church.', '会说话的十字架教会。'), NOARMS, g('C', 'Theocratic rule; coups.', '神权统治；政变。'), g('D', 'Captives enslaved.', '俘虏沦为奴隶。')),
        CC(g('C', 'Logging leases to Belize firms.', '向伯利兹公司出租伐木权。'), g('C', 'Held out until 1901.', '坚持至1901年。'), OR, NOARMS,
           g('C', 'Generals ruling with the Cross.', '将领与十字架共治。'), OR)],
  YAQ: [CC(g('C', 'Prosperous valley to 1882.', '河谷至1882年繁荣。'), g('B', 'Held off Sonora for a decade.', '抵御索诺拉十年。'), OR, NOARMS,
           g('C', 'Captain-general over the town governors.', '总首领统辖诸镇首长。'), OR)]}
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
assert NEW == ('P02457', 'P02458'), NEW
assert XS == ['X1589', 'X1590', 'X1591'], XS
assert AD == ['A0902', 'A0903', 'A0904'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S359: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
