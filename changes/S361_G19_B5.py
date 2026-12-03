"""S361 — S3-G19-B5: El Salvador (P00995) and Nicaragua (P00986) re-phased and their ruler lists checked, each with the dependency gap
1896–1898 for its membership of the Greater Republic of Central America (P02459; S360 D6 a, I5 v1.12 step 2); the Mosquito Reserve under
Nicaraguan sovereignty and the second United States intervention as administrations (W10).
Standards v1.66 (S51: a declaration of independence starts a polity; v1.9: one republic through its constitutions and civil wars; §3.3a
dependency gaps; I2 v1.22 T2 and S62: no gap for the United States presence of 1912–1933; the S328 labels; A.3 roles; the S360 D7 and D8 rules
for rival governments and juntas).
Every ruler row checked against the English Wikipedia ("List of heads of state of El Salvador", "List of heads of state of Nicaragua") and an
independent list: WorldStatesmen "El Salvador" (El_Salvador.html) and "Nicaragua" (Nicaragua.htm: Nicaragua, the rival governments of
1854–1857, the Mosquito Coast, the U.S. commanders), read 2026-12-01; offices after June 2026 checked by web search (Bukele, Ortega and Murillo in
office in November 2026).
PROPOSED 2026-12-01 (S361). Report notes/sessions/2026-12-01-S361-G19-B5.md. Templates: changes/S360_G19_B4.py, changes/S359_G19_B3.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 El Salvador's phases: 'a' fifteen by government type (Hernández Martínez 1931–1944 gov.personalist; the army's governments 1944–1982
     gov.military in four phases; Magaña's provisional presidency 1982–1984) | 'b' the military era 1944–1979 as one phase (−2 phases).
  D2 The Meléndez–Quiñónez dynasty (1913–1927): 'a' gov.auth (a hegemonic National Democratic Party, presidents elected unopposed within two
     families) | 'b' gov.rep.presidential (no phase change).
  D3 Bukele: 'a' a boundary at 1 May 2021 (the new Assembly removed the Constitutional Chamber and the attorney general), gov.auth from 2021 (the
     state of exception from 2022, the re-election of 2024, indefinite re-election from 2025) | 'b' one presidential phase since 2019 (−1 phase).
  D4 Nicaragua's phases: 'a' seventeen by government type (Walker's war 1855–1857 and the Junta 1979–1985 gov.provisional; Zelaya 1893–1909 and
     the Somozas 1936–1979 gov.personalist) | 'b' the Conservative Thirty Years split at 1879 and the Somoza era as one phase (±0).
  D5 Ortega since 2007: 'a' 2007–2017 presidential, gov.personalist from 10 January 2017 (the term won in 2016 without a registered opposition,
     Murillo vice-president, later co-president) | 'b' one phase 2007– as gov.auth (−1 phase).
  D6 Nicaragua 1985–1990: 'a' gov.rep.presidential (the FSLN dominant, but the election of 1984, the pluralist constitution of 1987 and the defeat
     of 1990 accepted) | 'b' gov.party (no phase change).
  D7 Junta chiefs: 'a' Duarte as President of the Revolutionary Government Junta (22 December 1980 – 2 May 1982) and Ortega as Coordinator of the
     Junta of National Reconstruction (from 4 March 1981; the legacy row cut) | 'b' no rows for either (A.3; S360 D8 a; −1 row added, 1 deleted).
  D8 The Somozas behind other presidents: 'a' effective-ruler rows as Chief Director of the National Guard: Somoza García 9 June 1936 – 1 January
     1937 and 26 May 1947 – 7 May 1950, Somoza Debayle 1 May 1972 – 1 December 1974 | 'b' not entered (−3 rows).
  D9 Rival governments of a month or more and rows in one list (the S360 D7 rule): 'a' disputed rows for José María Estrada at Somotillo (1856),
     Francisco Baca at León (1869), Juan Francisco Baca (1896), Juan José Estrada at Bluefields (1909–1910), Marcos Mairena (1912) and Sacasa at
     Puerto Cabezas (1926–1927), the legacy rows of Selva (1844–1845), Alfaro (1851), Castellón and Escoto (1854–1855) and Walker (1856–1857)
     marked disputed; Machado (1893, WorldStatesmen) added as acting | 'b' none added (−7 rows).
  D10 The Mosquito Reserve (12 September 1861 – 7 August 1894): 'a' an administration (protectorate under Nicaragua, native polity P02456) |
      'b' a third span of the Mosquito Kingdom (an autonomous reserve; +1 span, +1 phase, 0 administrations).
  D11 The United States in Nicaragua: 'a' the second intervention (23 December 1926 – 3 January 1933) as a military occupation counted to nobody;
      no gap (S62); the legation guard of 1913–1925 and the Corn Islands lease (1914–1971, never taken up) noted | 'b' no administration row.
Run from the repo root:  python changes/S361_G19_B5.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S361')
DATE = '2026-12-01'
W = 'enwiki'
SLV, NIC = 'P00995', 'P00986'
OLD = (SLV, NIC)
FED, GTM, HND, CRI, GBR, USA, GRC, MSQ = 'P00963', 'P00990', 'P00991', 'P01002', 'P00859', 'P00895', 'P02459', 'P02456'
TAG = ('S3-G19-B5 (S361): ', 'S3-G19-B5（S361）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.central_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    SVW=('enwiki_el_salvador_g19b5', 'English Wikipedia, "List of heads of state of El Salvador" (← "List of presidents of El Salvador"), "El Salvador", '
         '"History of El Salvador", "Demographics of El Salvador", "Flag of El Salvador", "La Matanza", "Salvadoran Civil War", "Chapultepec Peace '
         'Accords", "2021 Salvadoran political crisis", "Salvadoran gang crackdown" and the event articles named in the script (built-in browser, '
         'through the API, S361)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_El_Salvador',
         'The heads of state of the State of El Salvador (1824–1841) and "President of the Republic of El Salvador (Count Resets: 1841–present)": Lindo '
         '"Provisional President" 30 January – 20 June 1841 and president to 1 February 1842; the acting presidents with day dates (Marín, Villacorta, '
         'Arce, Palacios, J. E. Guzmán, Medina, Quirós, Dueñas, San Martín, Gómez, Hernández, Zepeda, Barrios, Peralta, Méndez, Guirola, Rosales); '
         'Gutiérrez "Provisional President" 10 June 1894 and president 1 March 1895 – 14 November 1898; Regalado from 14 November 1898; the "Civic '
         'Directory" (2–4 December 1931), the "Revolutionary Council of Government" (14 December 1948 – 14 September 1950), the "Junta of Government" '
         'and the "Civic-Military Directory" (1960–1962) and the "Revolutionary Government Junta" (15 October 1979 – 2 May 1982) as collective '
         'entries; Magaña 2 May 1982 – 1 June 1984; "Nayib Bukele ... 1 June 2019 – Incumbent" with Rodríguez de Guevara "Acting President" 1 December '
         '2023 – 1 June 2024; populations of the UN series (1950 2,200,000 … 2020 6,486,000) and the census of 2007 (5,744,113); the flag of Arce (20 '
         'February 1822, "El Salvador used this flag until 1865"), the striped flags of 1865–1912 ("one star was added in 1869, 1873, and 1875"), the '
         'triband of 17 May 1912 and the flag "adopted ... on 24 March 1916".'),
    NIW=('enwiki_nicaragua_g19b5', 'English Wikipedia, "List of heads of state of Nicaragua" (← "Co-presidents of Nicaragua"), "Nicaragua", "History of '
         'Nicaragua", "Demographics of Nicaragua", "Flag of Nicaragua", "Mosquito Coast", "Filibuster War", "United States occupation of Nicaragua", '
         '"Nicaraguan Civil War (1926–1927)", "Nicaraguan Revolution", "Protests against Daniel Ortega" and the event articles named in the script '
         '(built-in browser, through the API, S361)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Nicaragua',
         '"Supreme directors (1838–1854)": Núñez 30 April 1838 – 5 January 1839; Rocha, del Cossío, Rivas, Ulloa, Valladares, Rivas; Buitrago 4 March '
         '1841 – 1 April 1843; Pérez "resigned due to Salvadoran Invasion"; Selva "Appointed by invading forces of Francisco Malespín, in Masaya"; '
         'Sandoval, Guerrero, Ramírez; Abaunza, Pineda, Alfaro "In dissent. Government in Granada", Vega, Pineda; Chamorro; Castellón "Provisional in '
         'rebellion, from León"; Escoto. "Presidents of the Republic of Nicaragua (1854–2025)": Chamorro 30 April 1854 – 12 March 1855; Estrada '
         '"Acting"; Rivas "Provisional" 30 October 1855 – 24 June 1857; "William Walker ... Usurper 12 July 1856 – 1 May 1857"; the "Government Junta '
         'Máximo Jerez and Tomás Martínez" 24 June – 15 November 1857; Martínez to 1 March 1867 … Zelaya 25 July 1893 – 21 December 1909; Madriz, '
         'Estrada, Díaz; Emiliano Chamorro "De facto" 14 March – 11 November 1926; Brenes "Acting" 9 June 1936 – 1 January 1937; Argüello 1–26 May '
         '1947; Lacayo; Román y Reyes; the "Liberal-Conservative Junta" 1 May 1972 – 1 December 1974; the "Junta of National Reconstruction '
         '(Coordinator: Daniel Ortega)" 18 July 1979 – 10 January 1985; Ortega 10 January 2007 – 18 February 2025; "Co-Presidents ... Daniel Ortega '
         'Rosario Murillo ... since 18 February 2025"; the UN population series (1950 1,295,000 … 2020 6,625,000); the flag "first adopted on '
         'September 11th, 1908, but not made official until August 27, 1971".'),
    WSS=('worldstatesmen_el_salvador_g19b5', 'WorldStatesmen, "El Salvador" (El_Salvador.html: the chronology, the chiefs of the State of El Salvador '
         'and the presidents), read 2026-12-01 (S361)', 'https://www.worldstatesmen.org/El_Salvador.html',
         '"Mar 1840 Federal authorities cease to exist"; "2 Feb 1841 Secession by Salvador formally decreed"; "18 Feb 1859 Republic of Salvador"; '
         '"15 Sep 1896 - 25 Nov 1898 Part of later aborted attempt at recreating a Central American Federation"; "25 Nov 1898 Republic of El Salvador"; '
         '"1 Oct 1921 - 4 Feb 1922 State of El Salvador"; the presidents with day dates (Lindo "provisional" from 22 February 1841; Guzmán "acting to '
         '20 Sep 1842"; Gutiérrez "in rebellion to 10 Jun 1894 ... Governor 1-13 Nov 1898"; Regalado from 14 November 1898; the Revolutionary Council '
         'of Government 1948–1950, the Junta of Government 1960–1961, the Civic-Military Directory 1961–1962, the Revolutionary Junta of 15 October '
         '1979; "22 Dec 1980 - 2 May 1982 José Napoleón Duarte Fuentes (president of the Revolutionary Junta)"; "1 Jun 2019 - Nayib Armando Bukele '
         'Ortez"); "Ethnic groups: Mestizo 86.3%, White 12.7%, Indigenous 0.2% ... (2007)"; "Religions: Roman Catholic 43.9%, Protestant 39.6% ... '
         '(2023)".'),
    WSN=('worldstatesmen_nicaragua_g19b5', 'WorldStatesmen, "Nicaragua" (Nicaragua.htm: the chronology, Nicaragua, the rival governments of 1854–1857, '
         'the Mosquito Coast, the U.S. military commanders), read 2026-12-01 (S361)', 'https://www.worldstatesmen.org/Nicaragua.htm',
         '"30 Apr 1838 Separation from the Federation sanctioned"; "28 Feb 1854 Republic of Nicaragua"; "11 Jun 1854 - 1 May 1857 Rival Nicaraguan '
         'governments"; "15 Sep 1896 - 30 Nov 1898 Part of later aborted attempt"; "17 Nov 1909 - 19 Jun 1916 De facto U.S. protectorate"; "5 Aug '
         '1914 - 25 Apr 1971 Corn Islands are leased to United States"; "19 Jun 1916 - 2 Jan 1933 U.S. protectorate"; "25 Jan 1922 - 3 Aug 1925 U.S. '
         'troops were deployed to reinforce the legation guard in Managua"; "23 Dec 1926 - 3 Jan 1933 U.S. occupation"; the directors and presidents '
         'with day dates and the dissident governments (Selva "acting, in dissidence in Masaya"; Alfaro "in rebellion"; Baca 29 June – 24 October '
         '1869 "in dissidence in León"; Sacasa "acting for Sacasa" Chaves 25 December 1890 – 1 March 1891; Machado 1 June – 12 July 1893; Zelaya '
         '"governor 1 Nov - 1 Dec 1898"; Juan Francisco Baca 24 February – May 1896 "in dissidence"; Juan José Estrada "provisional [in dissidence to '
         '21 Aug 1910]" from 11 October 1909; Mairena 3 August – October 1912 "in dissidence"; Sacasa 1 December 1926 – 20 May 1927 "in dissidence, in '
         'Puerto Cabezas"; the Government Junta of National Reconstruction with "José Daniel Ortega Saavedra (coordinator from 4 Mar 1981)"; '
         '"Co-President 30 Jan 2025 - Rosario María Murillo Zambrana"); the rival governments (León 11 June 1854 – 30 October 1855: Castellón, '
         'Escoto; Granada 1856 – 1 May 1857: Ferrer, "Guillermo Walker"; Somotillo 29 June – 12 September 1856: Estrada, del Castillo); the Mosquito '
         'Coast ("28 Jan 1860 U.K agrees to end protectorate"; "12 Sep 1861 Kingdom transformed into Mosquito Reservation under Nicaraguan '
         'sovereignty"; "7 Aug 1894 Reservation abolished (ratified 28 Feb 1895)"; the hereditary chiefs and the vice-presidents of the Executive '
         'Council); the commanders of the Marines (1910–1913, 1927–1933) and of the legation detachment (1913–1925); "Ethnic groups: Mestizo ... 63.1% '
         '... (2000)"; "Religions: Roman Catholic 44.9%, Protestant 38.7% ... (2020)".'),
    XIN=('central_america_independent_g19b5', 'Central America independent sources (search extracts, 2026-12-01): Anuario de Estudios Centroamericanos '
         '(UCR) on the Salvadoran population of the 19th century after Barón Castro (1821 about 250,000; 1855 Squier\'s 394,000; the censuses of 1878, '
         '554,785, and 1882, 612,943; the count of 1892 "de poca validez"); Diario El Mundo on the Banco Central de Reserva\'s census series (1930 '
         '1,434,361; 1950 1,855,917; 1961 2,510,984; 1971 3,554,648; 1992 5,118,599; 2007 5,744,113; 2024 6,029,976); Pérez Brignoli, "La población de '
         'Centroamérica en el siglo XX" (Diálogos, UCR, 2015); INIDE on the Nicaraguan censuses (first census 1906; 1971 1,877,952; 2005 5,142,098); '
         'Reuters, EFE, NTN24 and Primicias (18–19 November 2026) on Bukele\'s registration for February 2027; La Nación, La Prensa (Honduras), La '
         'Tribuna and Primera Hora (9–11 November 2026) on Ortega and the co-president Murillo; El Peruano/EFE (July 2026) on the term extended to '
         '2027', 'https://diario.elmundo.sv/economia/en-94-anos-la-poblacion-salvadorena-aumento-45-millones',
         'El Mundo: "Hace 94 años, la población de El Salvador era de 1,434,361. Para el censo de 1950, subió a 1,855,917"; UCR: "1878 554.785 (censo) '
         '1882 612.943 (censo)"; Reuters (19 November 2026): "El Salvador\'s Nayib Bukele was expected to register his candidacy on Thursday to seek an '
         'unprecedented third term"; La Nación (10 November 2026): Ortega "participó junto a su esposa y copresidenta, Rosario Murillo".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {SLV: X2(W, SVW, WSS, XIN), NIC: X2(W, NIW, WSN, XIN)}

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('places', source=W, id='place.leon_nicaragua', en='León (Nicaragua)', zh='莱昂（尼加拉瓜）', note_en='The colonial capital of Nicaragua, '
           'the seat of the Liberal (Democratic) governments, alternating with Granada, until Managua was made the capital (1852)', note_zh='尼加拉瓜'
           '殖民时期首府，自由派（民主派）政府驻地，与格拉纳达交替，至马那瓜定为首都（1852年）', modern_en='León', modern_zh='莱昂', country='NIC')
d.request_wikidata('places', 'place.leon_nicaragua', 'León, Nicaragua')
d.add_term('titles', source=W, id='title.chief_director_national_guard', en='Chief Director of the National Guard', zh='国民警卫队总司令',
           note_en='Jefe Director de la Guardia Nacional de Nicaragua: the Somozas\' command, from which they governed behind other presidents',
           note_zh='尼加拉瓜国民警卫队总司令：索摩查家族之军职，其凭此在其他总统背后统治', gender='n')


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

# ------------------------------------------------------------------ 2. spans and re-phasing (D1–D6; the S360 D6 a gaps)
PH = {}
GAPN = ('member of the Greater Republic of Central America (S360 D6 a)', '中美洲大共和国之成员（S360 D6 a）')
# --- El Salvador (D1 a – D3 a)
d.set_polity(SLV, source=SRC[SLV], enwiki='El Salvador', wikidata='Q792')
d.set_span(SLV, 1, start=1841, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[SLV], drop_phases=True)
d.add_gap(SLV, last_year=1896, resume_year=1898, source=SRC[SLV], reason_en=GAPN[0], reason_zh=GAPN[1])
d.set_span(SLV, 1, end=1896, end_precision=XA, certainty=CT, source=SRC[SLV],
    note_en=TAG[0] + 'The State of El Salvador from its declaration as a free and independent republic (30 January – 2 February 1841), the last '
    'member of the federation after its authorities ceased to exist in March 1840 (S51; S360 D1 a), the Republic of El Salvador from 18 February 1859 '
    '(renaming, v1.7). Nominal start: 1821 (the province\'s independence of 21 September 1821 within the Kingdom of Guatemala; El Salvador was a '
    'state of the federation from 1824, X1572). One republic (v1.9) through the wars with Guatemala and Honduras, the conservative and liberal '
    'governments and the coffee economy. Ends 1896 (S360 D6 a): by the Treaty of Amapala (20 June 1895) El Salvador, Honduras and Nicaragua formed the '
    'Greater Republic of Central America (P02459), whose Diet, installed at San Salvador on 15 September 1896, conducted their foreign relations; '
    'El Salvador kept its president, assembly and army (dependency gap, §3.3a; I5 V3; as Bolivia in 1836, S58 D10). El Salvador lived on as a member '
    'and resumed in 1898 (span 2).',
    note_zh=TAG[1] + '萨尔瓦多州自宣布为自由独立之共和国（1841年1月30日—2月2日）起，为联邦机构1840年3月停止存在后之最后成员（S51；S360 D1 a），1859年2月18日起称萨尔瓦多共和国'
    '（更名，v1.7）。名义起始：1821年（1821年9月21日该省于危地马拉王国内独立；1824年起萨尔瓦多为联邦之州，X1572）。历经与危地马拉、洪都拉斯之战争，保守派与自由派政府及咖啡经济，'
    '仍为同一共和国（v1.9）。1896年终（S360 D6 a）：依《阿马帕拉条约》（1895年6月20日），萨尔瓦多、洪都拉斯与尼加拉瓜组成中美洲大共和国（P02459），其议会于1896年9月15日'
    '在圣萨尔瓦多成立后掌其外交；萨尔瓦多保有本国总统、议会与军队（依附中断，§3.3a；I5 V3；同1836年之玻利维亚，S58 D10）。萨尔瓦多作为成员延续并于1898年恢复（第2段）。')
d.set_span(SLV, 2, start=1898, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[SLV],
    note_en='After a gap (1896–1898: a member of the Greater Republic of Central America), El Salvador resumed its full sovereignty after General '
    'Regalado\'s coup of 13–14 November 1898 withdrew it from the United States of Central America (25 November 1898, WorldStatesmen; S360 D6 a); the '
    'same republic continued (§3.3a). It was a state of the Federation of 1921–1922 for four months (X1574). One republic through the '
    'Meléndez–Quiñónez dynasty, Hernández Martínez and La Matanza (1932), the military governments (1944–1979), the juntas and the civil war '
    '(1979–1992), the constitution of 1983 and the peace accords of 1992. The phases follow the government type (Appendix B; A.3; D1 a – D3 a). Nayib '
    'Bukele president since 1 June 2019, re-elected in 2024 and registered as a candidate for February 2027, in office in November 2026; the state '
    'continues, so no end is recorded. ' + TAG[0].rstrip(': ') + '.',
    note_zh='经中断（1896—1898年：中美洲大共和国之成员）后，雷加拉多将军1898年11月13—14日政变使萨尔瓦多退出中美洲合众国，萨尔瓦多恢复完全主权（1898年11月25日，WorldStatesmen；'
    'S360 D6 a）；同一共和国延续（§3.3a）。曾为1921—1922年联邦之州四个月（X1574）。历经梅伦德斯—基尼奥内斯王朝、埃尔南德斯·马丁内斯与“大屠杀”（1932年）、军政府'
    '（1944—1979年）、执政委员会与内战（1979—1992年）、1983年宪法与1992年和平协定，仍为同一共和国。阶段依政体划分（附录B；A.3；D1 a—D3 a）。纳伊布·布克尔2019年6月1日起'
    '任总统，2024年连任，并登记为2027年2月选举之候选人，2026年11月仍在任；国家延续，故未记终止。' + TAG[1].rstrip('：') + '。')
PH[SLV] = d.rephase(SLV, [
    P(1841, 1871, 'The early republic', '早期共和国',
      'From the declaration of 1841: Lindo and the conservative presidents allied with Carrera, Malespín\'s invasion of Nicaragua (1844–1845), the '
      'defeat at La Arada (1851), the earthquake of 1854 and the capital at Cojutepeque and Santa Tecla, the war against Walker (1856–1857), Gerardo '
      'Barrios\'s liberal government overthrown by Carrera (1863) and Dueñas\'s conservative rule, until the liberal revolution of April 1871.',
      '自1841年宣言起：林多及与卡雷拉结盟之保守派总统，马莱斯平入侵尼加拉瓜（1844—1845年），阿拉达之败（1851年），1854年地震与首都暂驻科胡特佩克及圣特克拉，抗击沃克之战'
      '（1856—1857年），赫拉尔多·巴里奥斯之自由派政府为卡雷拉推翻（1863年）与杜埃尼亚斯之保守派统治，至1871年4月自由派革命止。'),
    P(1871, 1896, 'The liberal republic', '自由派共和国',
      'From González\'s revolution (1871): the liberal constitutions, Zaldívar\'s abolition of the communal lands (1881–1882) and the coffee economy, '
      'the war with Barrios of Guatemala (Chalchuapa, 1885), Menéndez\'s constitution of 1886, the Ezetas and the Revolution of the 44 (1894), until '
      'the Diet of the Greater Republic took over El Salvador\'s foreign relations (15 September 1896) (S360 D6 a).',
      '自冈萨雷斯革命（1871年）起：自由派诸宪法，萨尔迪瓦尔废除公社土地（1881—1882年）与咖啡经济，与危地马拉巴里奥斯之战（查尔丘阿帕，1885年），梅嫩德斯之1886年宪法，'
      '埃塞塔兄弟与“四十四人革命”（1894年），至大共和国议会接掌萨尔瓦多外交（1896年9月15日）止（S360 D6 a）。'),
    P(1898, 1913, 'Regalado and the coffee republic', '雷加拉多与咖啡共和国',
      'From the end of the union (1898): Regalado\'s presidency and the orderly successions of Escalón, Figueroa and Araujo, the war with Guatemala '
      '(1906), the National Guard (1912) and the new flag, until Araujo\'s assassination (9 February 1913).',
      '自联合终结（1898年）起：雷加拉多之总统任期，埃斯卡隆、菲格罗亚与阿劳霍之有序继任，与危地马拉之战（1906年），国民警卫队（1912年）与新国旗，至阿劳霍遇刺（1913年2月9日）止。'),
    P(1913, 1927, 'The Meléndez–Quiñónez dynasty', '梅伦德斯—基尼奥内斯王朝',
      'From Araujo\'s death (1913): Carlos and Jorge Meléndez and their brother-in-law Quiñónez Molina, elected unopposed through the National '
      'Democratic Party and its Liga Roja, the Federation of 1921–1922, until Romero Bosque took office (1 March 1927) (D2 a).',
      '自阿劳霍去世（1913年）起：卡洛斯与豪尔赫·梅伦德斯及其姻亲基尼奥内斯·莫利纳，经国民民主党及其“红色联盟”无对手当选，1921—1922年联邦，至罗梅罗·博斯克就职'
      '（1927年3月1日）止（D2 a）。'),
    P(1927, 1931, 'Romero Bosque and Araujo', '罗梅罗·博斯克与阿劳霍',
      'From Romero Bosque\'s inauguration (1927): the break with the dynasty, the free election of January 1931 won by Arturo Araujo and the Depression, '
      'until the military coup of 2 December 1931.', '自罗梅罗·博斯克就职（1927年）起：与王朝决裂，阿图罗·阿劳霍赢得之1931年1月自由选举与大萧条，至1931年12月2日军事政变止。',
      short=('the democratic opening before the coup', '政变前之民主开放')),
    P(1931, 1944, 'Hernández Martínez', '埃尔南德斯·马丁内斯',
      'From the coup (1931): Maximiliano Hernández Martínez\'s rule, the peasant rising of January 1932 and La Matanza, his Pro Patria party and the '
      'terms extended by the assemblies of 1935, 1939 and 1944, until the Strike of Fallen Arms forced him out (9 May 1944) (D1 a).',
      '自政变（1931年）起：马克西米利亚诺·埃尔南德斯·马丁内斯之统治，1932年1月农民起义与“大屠杀”，其祖国党与1935、1939、1944年议会之延任，至“垂臂罢工”迫其下台'
      '（1944年5月9日）止（D1 a）。'),
    P(1944, 1948, 'Aguirre y Salinas and Castaneda Castro', '阿吉雷·萨利纳斯与卡斯塔涅达·卡斯特罗',
      'From the fall of Hernández Martínez (1944): Menéndez\'s interim, Aguirre y Salinas\'s coup (October 1944) and the unopposed election of General '
      'Castaneda Castro (1945), until the young officers deposed him (14 December 1948) (D1 a).', '自埃尔南德斯·马丁内斯倒台（1944年）起：梅嫩德斯之过渡，阿吉雷·萨利纳斯'
      '政变（1944年10月）与卡斯塔涅达·卡斯特罗将军无对手当选（1945年），至少壮军官将其废黜（1948年12月14日）止（D1 a）。',
      short=('the generals after Hernández Martínez', '埃尔南德斯·马丁内斯之后之将军们')),
    P(1948, 1960, 'Osorio and Lemus', '奥索里奥与莱穆斯',
      'From the "Revolution of 1948": the Revolutionary Council of Government (1948–1950), the constitution of 1950 and the colonels of the PRUD, '
      'Osorio and Lemus, with social security and public works, until the coup of 26 October 1960 (D1 a).', '自“1948年革命”起：革命政府委员会（1948—1950年），'
      '1950年宪法与革命民主统一党之上校奥索里奥与莱穆斯，伴有社会保障与公共工程，至1960年10月26日政变止（D1 a）。'),
    P(1960, 1979, 'The National Conciliation Party', '民族和解党',
      'From the coup (1960): the Junta of Government and the Civic-Military Directory (1960–1962), the constitution of 1962 and the colonels of the '
      'PCN (Rivera, Sánchez Hernández, Molina, Romero), the Common Market, the Football War (1969), the stolen election of 1972 and the rising '
      'repression, until the young officers\' coup (15 October 1979) (D1 a).', '自政变（1960年）起：执政委员会与军民督政府（1960—1962年），1962年宪法与民族和解党之'
      '上校们（里维拉、桑切斯·埃尔南德斯、莫利纳、罗梅罗），共同市场，足球战争（1969年），1972年被窃取之选举与日益加剧之镇压，至少壮军官政变（1979年10月15日）止（D1 a）。'),
    P(1979, 1982, 'The Revolutionary Government Junta', '革命政府执政委员会',
      'From the coup (1979): the juntas of officers, Christian Democrats and civilians, the land reform and nationalisations of 1980, Archbishop '
      'Romero\'s murder and the start of the civil war, Duarte president of the junta from December 1980 (D7 a), until the Constituent Assembly named '
      'Magaña (2 May 1982) (D1 a).', '自政变（1979年）起：由军官、基督教民主党人与文人组成之执政委员会，1980年土地改革与国有化，罗梅罗大主教遇害与内战开始，1980年12月起'
      '杜阿尔特任执政委员会主席（D7 a），至制宪会议任命马加尼亚（1982年5月2日）止（D1 a）。', short=('the juntas at the start of the civil war', '内战初期之执政委员会')),
    P(1982, 1984, 'Magaña', '马加尼亚',
      'From the Constituent Assembly\'s choice (1982): Magaña\'s provisional presidency under the assembly led by D\'Aubuisson, the constitution of 20 '
      'December 1983, until Duarte took office after the election of 1984 (1 June 1984) (D1 a).', '自制宪会议之选择（1982年）起：多比松主持之议会下马加尼亚之临时总统任期，'
      '1983年12月20日宪法，至杜阿尔特于1984年选举后就职（1984年6月1日）止（D1 a）。', short=('the provisional presidency before the constitution of 1983', '1983年宪法前之临时总统任期')),
    P(1984, 1992, 'Duarte, Cristiani and the civil war', '杜阿尔特、克里斯蒂亚尼与内战',
      'From Duarte\'s inauguration (1984): the elected Christian Democratic government amid the war with the FMLN, the earthquake of 1986, ARENA\'s '
      'Cristiani (1989), the offensive of November 1989 and the murder of the Jesuits, until the Chapultepec Peace Accords (16 January 1992).',
      '自杜阿尔特就职（1984年）起：与法拉本多·马蒂民族解放阵线交战中之民选基督教民主党政府，1986年地震，民族共和联盟之克里斯蒂亚尼（1989年），1989年11月攻势与耶稣会士遇害，'
      '至查普尔特佩克和平协定（1992年1月16日）止。', short=('the elected governments during the civil war', '内战中之民选政府')),
    P(1992, 2019, 'The republic of the peace accords', '和平协定后之共和国',
      'From the peace accords (1992): the FMLN a party, the National Civil Police, ARENA\'s presidents to 2009 and the FMLN\'s Funes and Sánchez Cerén, '
      'dollarisation (2001), the gangs and emigration, until Bukele took office (1 June 2019).', '自和平协定（1992年）起：法拉本多·马蒂民族解放阵线成为政党，国家民事警察，'
      '民族共和联盟之总统至2009年及法拉本多·马蒂民族解放阵线之富内斯与桑切斯·塞伦，美元化（2001年），帮派与移民潮，至布克尔就职（2019年6月1日）止。'),
    P(2019, 2021, 'Bukele\'s first two years', '布克尔之首两年',
      'From Bukele\'s inauguration (2019): the soldiers in the Assembly (9 February 2020) and the pandemic decrees, until the new Assembly removed the '
      'judges of the Constitutional Chamber and the attorney general (1 May 2021) (D3 a).', '自布克尔就职（2019年）起：军人进入议会（2020年2月9日）与疫情法令，至新议会'
      '罢免宪法法庭法官与总检察长（2021年5月1日）止（D3 a）。', short=('Bukele under the constitutional checks', '宪政制衡下之布克尔')),
    P(2021, '', 'Bukele\'s rule', '布克尔之统治',
      'From the removal of the judges (2021): the bitcoin law, the state of exception against the gangs from March 2022 and the mass imprisonment, '
      'Bukele\'s re-election (2024) after leave from office, indefinite re-election and a six-year term (2025), the third candidacy for February 2027; '
      'in office in November 2026 (D3 a).', '自罢免法官（2021年）起：比特币法，2022年3月起针对帮派之紧急状态与大规模关押，布克尔休假后连任（2024年），无限期连任与六年任期'
      '（2025年），参选2027年2月之第三任期；2026年11月仍在任（D3 a）。', short=('the concentration of power under Bukele', '布克尔治下之权力集中'))],
    source=SRC[SLV], reason='S361: fifteen phases by government type, with the dependency gap 1896–1898 (D1 a – D3 a; S360 D6 a)')

# --- Nicaragua (D4 a – D6 a)
d.set_polity(NIC, source=SRC[NIC], enwiki='Nicaragua', wikidata='Q811')
d.set_span(NIC, 1, start=1838, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[NIC], drop_phases=True)
d.add_gap(NIC, last_year=1896, resume_year=1898, source=SRC[NIC], reason_en=GAPN[0], reason_zh=GAPN[1])
d.set_span(NIC, 1, end=1896, end_precision=XA, certainty=CT, source=SRC[NIC],
    note_en=TAG[0] + 'The State of Nicaragua from the constituent assembly\'s separation from the federation (30 April 1838, promulgated 2 May) (S51), '
    'the Republic of Nicaragua from 28 February 1854 (renaming, v1.7). Nominal start: 1821 (the independence of the Kingdom of Guatemala, 15 '
    'September 1821, with León\'s separate declaration of 28 September; Nicaragua was a state of the federation from 1825, X1572). One republic (v1.9) '
    'through the wars of León and Granada, the civil war of 1854–1855 and William Walker\'s usurpation (1856–1857; rows disputed, D9 a), the '
    'Conservative Thirty Years and Zelaya\'s Liberal Revolution, which incorporated the Mosquito Reserve (1894; A0910). Ends 1896 (S360 D6 a): by the '
    'Treaty of Amapala (20 June 1895) Nicaragua, El Salvador and Honduras formed the Greater Republic of Central America (P02459), whose Diet, '
    'installed on 15 September 1896, conducted their foreign relations; Nicaragua kept its president, congress and army (dependency gap, §3.3a; I5 '
    'V3; as Bolivia in 1836, S58 D10). Nicaragua lived on as a member and resumed in 1898 (span 2).',
    note_zh=TAG[1] + '尼加拉瓜州自制宪会议决定脱离联邦（1838年4月30日，5月2日颁布）起（S51），1854年2月28日起称尼加拉瓜共和国（更名，v1.7）。名义起始：1821年（1821年9月15日'
    '危地马拉王国独立，莱昂另于9月28日宣布；1825年起尼加拉瓜为联邦之州，X1572）。历经莱昂与格拉纳达之战、1854—1855年内战与威廉·沃克之篡位（1856—1857年；条目标为有争议，'
    'D9 a）、保守派三十年与塞拉亚之自由派革命（其并入米斯基托保留地，1894年；A0910），仍为同一共和国（v1.9）。1896年终（S360 D6 a）：依《阿马帕拉条约》（1895年6月20日），'
    '尼加拉瓜、萨尔瓦多与洪都拉斯组成中美洲大共和国（P02459），其议会于1896年9月15日成立后掌其外交；尼加拉瓜保有本国总统、国会与军队（依附中断，§3.3a；I5 V3；'
    '同1836年之玻利维亚，S58 D10）。尼加拉瓜作为成员延续并于1898年恢复（第2段）。')
d.set_span(NIC, 2, start=1898, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[NIC],
    note_en='After a gap (1896–1898: a member of the Greater Republic of Central America), Nicaragua resumed its full sovereignty when the union '
    'broke up after the Salvadoran coup of November 1898 (1 December 1898, WorldStatesmen; S360 D6 a); the same republic and its president Zelaya '
    'continued (§3.3a). One republic (v1.9) through the United States presence of 1909–1933 (the national governments continued and no foreign '
    'authority held supreme power over them, so no gap: I2 v1.22 T2, S62; the occupation of 1926–1933 is A0911, D11 a), the Somoza dynasty '
    '(1936–1979), the Sandinista revolution (not a communist party-state under v1.14: the constitution of 1987 kept party pluralism, D6 a), the '
    'elected governments of 1990–2007 and Ortega\'s return; the reform of January 2025 made Daniel Ortega and Rosario Murillo co-presidents. The '
    'phases follow the government type (Appendix B; A.3; D4 a, D5 a). Both co-presidents in office in November 2026; the state continues, so no '
    'end is recorded. ' + TAG[0].rstrip(': ') + '.',
    note_zh='经中断（1896—1898年：中美洲大共和国之成员）后，萨尔瓦多1898年11月政变致联合解体，尼加拉瓜恢复完全主权（1898年12月1日，WorldStatesmen；S360 D6 a）；同一共和国'
    '及其总统塞拉亚延续（§3.3a）。历经1909—1933年美国之存在（本国政府延续，外国未掌最高权力，故无中断：I2 v1.22 T2，S62；1926—1933年之占领为A0911，D11 a）、索摩查王朝'
    '（1936—1979年）、桑地诺革命（依v1.14不属共产党党国：1987年宪法保留多党制，D6 a）、1990—2007年之民选政府与奥尔特加复出，仍为同一共和国（v1.9）；2025年1月修宪使丹尼尔·'
    '奥尔特加与罗萨里奥·穆里略同任联合总统。阶段依政体划分（附录B；A.3；D4 a，D5 a）。两位联合总统2026年11月仍在任；国家延续，故未记终止。' + TAG[1].rstrip('：') + '。')
PH[NIC] = d.rephase(NIC, [
    P(1838, 1855, 'The supreme directors', '最高统领时期',
      'From the separation (1838): the supreme directors elected by the assembly amid the wars of Liberal León and Conservative Granada, Malespín\'s '
      'siege of León (1844–1845), the British seizure of San Juan del Norte for the Mosquito (1848), Managua made the capital (1852), the constitution '
      'of 1854 and the civil war between Chamorro\'s Granada and Castellón\'s León, until Walker\'s filibusters took Granada (13 October 1855).',
      '自脱离联邦（1838年）起：自由派莱昂与保守派格拉纳达交战中由议会选出之最高统领，马莱斯平围攻莱昂（1844—1845年），英国为米斯基托人夺取圣胡安德尔诺特（1848年），马那瓜'
      '定为首都（1852年），1854年宪法与查莫罗之格拉纳达对卡斯特利翁之莱昂之内战，至沃克之冒险者攻占格拉纳达（1855年10月13日）止。'),
    P(1855, 1857, 'Walker and the National War', '沃克与民族战争',
      'From the fall of Granada (1855): Rivas\'s provisional presidency under Walker, Walker\'s usurpation of the presidency and the restoration of '
      'slavery (1856), the war of the Central American allies and Rivas\'s government at León, until Walker\'s surrender at Rivas (1 May 1857) and '
      'the end of the binomial junta (D4 a, D9 a).', '自格拉纳达陷落（1855年）起：沃克控制下里瓦斯之临时总统任期，沃克篡夺总统职位并恢复奴隶制（1856年），中美洲联军之战与'
      '里瓦斯在莱昂之政府，至沃克于里瓦斯投降（1857年5月1日）与二人执政委员会结束止（D4 a，D9 a）。', short=('the filibuster war', '冒险者战争')),
    P(1857, 1893, 'The Conservative Thirty Years', '保守派三十年',
      'From the end of the war (1857): Martínez and the constitution of 1858, the Treaty of Managua (1860) and the Mosquito Reserve (A0910), the '
      'Conservative presidents chosen among the Granada families every four years, the Jesuits\' expulsion (1881) and the railway, until Zelaya\'s '
      'Liberal Revolution (July 1893) (D4 a).', '自战争结束（1857年）起：马丁内斯与1858年宪法，《马那瓜条约》（1860年）与米斯基托保留地（A0910），每四年由格拉纳达诸家族中'
      '选出之保守派总统，驱逐耶稣会士（1881年）与铁路，至塞拉亚之自由派革命（1893年7月）止（D4 a）。'),
    P(1893, 1896, 'Zelaya\'s revolution', '塞拉亚之革命',
      'From the Liberal Revolution (1893): Zelaya\'s junta and the "Libérrima" constitution separating Church and state, the incorporation of the '
      'Mosquito Reserve (1894), the Leonese rising of 1896, until the Diet of the Greater Republic took over Nicaragua\'s foreign relations (15 '
      'September 1896) (D4 a; S360 D6 a).', '自自由派革命（1893年）起：塞拉亚之执政委员会与政教分离之“最自由”宪法，并入米斯基托保留地（1894年），1896年莱昂起事，至大共和国'
      '议会接掌尼加拉瓜外交（1896年9月15日）止（D4 a；S360 D6 a）。', short=('Zelaya before the union', '联合前之塞拉亚')),
    P(1898, 1909, 'Zelaya\'s dictatorship', '塞拉亚之独裁',
      'From the end of the union (1898): Zelaya\'s re-elections (1902, 1906), the railways and coffee, the war with Honduras and the occupation of '
      'Tegucigalpa (1907), the quarrel over the canal and the execution of two Americans, until his resignation under the Knox Note (21 December '
      '1909) (D4 a).', '自联合终结（1898年）起：塞拉亚之连任（1902、1906年），铁路与咖啡，与洪都拉斯之战与占领特古西加尔巴（1907年），运河之争与处决两名美国人，至其因《诺克斯照会》'
      '辞职（1909年12月21日）止（D4 a）。'),
    P(1909, 1912, 'The fall of the Liberals', '自由派之倒台',
      'From Zelaya\'s resignation (1909): Madriz and Estrada\'s Bluefields rising backed by the United States, the Dawson Pacts and Díaz\'s '
      'presidency, the customs receivership, until Mena\'s rising and the landing of the Marines (August 1912).', '自塞拉亚辞职（1909年）起：马德里斯与美国支持之埃斯特拉达'
      '布卢菲尔兹起事，《道森协定》与迪亚斯之总统任期，海关接管，至梅纳起事与海军陆战队登陆（1912年8月）止。', short=('the civil war after Zelaya', '塞拉亚之后之内战')),
    P(1912, 1926, 'The Conservative republic under the protectorate', '保护下之保守派共和国',
      'From the Marines\' intervention (1912): Díaz, the Chamorros and Martínez under United States financial and military supervision, the '
      'Bryan–Chamorro Treaty (1914), the legation guard to August 1925, Solórzano\'s coalition, until Emiliano Chamorro\'s coup (14 March 1926).',
      '自海军陆战队干预（1912年）起：美国财政与军事监管下之迪亚斯、查莫罗家族与马丁内斯，《布赖恩—查莫罗条约》（1914年），使馆卫队至1925年8月，索洛萨诺之联合政府，'
      '至埃米利亚诺·查莫罗政变（1926年3月14日）止。'),
    P(1926, 1933, 'The Constitutionalist War and the second intervention', '护宪战争与第二次干预',
      'From Chamorro\'s coup (1926): the Liberal rising and Sacasa\'s government at Puerto Cabezas (D9 a), the Marines\' return and the Pact of Espino '
      'Negro (1927), Sandino\'s war, the elections of 1928 and 1932 supervised by the United States and the National Guard, until the Marines left '
      '(2 January 1933) (D11 a).', '自查莫罗政变（1926年）起：自由派起事与萨卡萨在卡贝萨斯港之政府（D9 a），海军陆战队重返与《埃斯皮诺内格罗协定》（1927年），桑地诺之战，'
      '美国监督之1928年与1932年选举及国民警卫队，至海军陆战队撤离（1933年1月2日）止（D11 a）。', short=('the occupation and Sandino\'s war', '占领与桑地诺之战')),
    P(1933, 1936, 'Sacasa', '萨卡萨',
      'From Sacasa\'s inauguration (1933): the peace with Sandino and his murder by the National Guard (21 February 1934), the rise of Somoza García, '
      'until Somoza forced Sacasa out (9 June 1936).', '自萨卡萨就职（1933年）起：与桑地诺之和平及其为国民警卫队杀害（1934年2月21日），索摩查·加西亚之崛起，至索摩查迫使萨卡萨'
      '下台（1936年6月9日）止。', short=('the elected government after the occupation', '占领后之民选政府')),
    P(1936, 1956, 'Somoza García', '索摩查·加西亚',
      'From Sacasa\'s fall (1936): Anastasio Somoza García\'s rule as president and Chief Director of the National Guard (D8 a), the constitution of '
      '1939, the Liberal Nationalist Party, the puppet presidents of 1947–1950, until he was shot at León (21 September 1956, died 29 September) (D4 a).',
      '自萨卡萨倒台（1936年）起：阿纳斯塔西奥·索摩查·加西亚以总统与国民警卫队总司令身份统治（D8 a），1939年宪法，自由民族党，1947—1950年之傀儡总统，至其于莱昂遇刺'
      '（1956年9月21日，29日身亡）止（D4 a）。'),
    P(1956, 1967, 'Luis Somoza and Schick', '路易斯·索摩查与希克',
      'From the assassination (1956): Luis Somoza\'s presidency with his brother at the head of the Guard, the Central American Common Market, the '
      'Bay of Pigs base, the FSLN founded (1961), Schick\'s presidency (1963–1966), until Anastasio Somoza Debayle took office (1 May 1967) (D4 a).',
      '自遇刺（1956年）起：路易斯·索摩查之总统任期，其弟掌国民警卫队，中美洲共同市场，猪湾行动基地，桑地诺民族解放阵线成立（1961年），希克之总统任期（1963—1966年），'
      '至阿纳斯塔西奥·索摩查·德瓦伊莱就职（1967年5月1日）止（D4 a）。'),
    P(1967, 1979, 'Somoza Debayle', '索摩查·德瓦伊莱',
      'From his inauguration (1967): the junta of 1972–1974 behind which he kept the Guard (D8 a), the Managua earthquake (1972) and the diverted aid, '
      'Pedro Joaquín Chamorro\'s murder (1978) and the insurrection, until he fled (17 July 1979) (D4 a).', '自其就职（1967年）起：1972—1974年执政委员会（其仍掌国民'
      '警卫队，D8 a），马那瓜地震（1972年）与被挪用之援助，佩德罗·华金·查莫罗遇害（1978年）与起义，至其出逃（1979年7月17日）止（D4 a）。'),
    P(1979, 1985, 'The Junta of National Reconstruction', '全国重建执政委员会',
      'From the Sandinista victory (19 July 1979): the Junta of National Reconstruction and the Council of State, the literacy crusade and the '
      'confiscations, Ortega coordinator from March 1981 (D7 a), the Contra war, until Ortega took office after the election of 1984 (10 January '
      '1985) (D4 a).', '自桑地诺胜利（1979年7月19日）起：全国重建执政委员会与国务委员会，扫盲运动与没收，1981年3月起奥尔特加任协调人（D7 a），反政府武装战争，至奥尔特加于'
      '1984年选举后就职（1985年1月10日）止（D4 a）。', short=('the revolutionary junta', '革命执政委员会')),
    P(1985, 1990, 'Ortega\'s first presidency', '奥尔特加首任总统期',
      'From Ortega\'s inauguration (1985): the Contra war and the US embargo, hyperinflation, the constitution of 1987 and the Esquipulas accords, '
      'until Violeta Chamorro took office after winning the election of 1990 (25 April 1990) (D6 a).', '自奥尔特加就职（1985年）起：反政府武装战争与美国禁运，恶性通胀，'
      '1987年宪法与埃斯基普拉斯协议，至比奥莱塔·查莫罗赢得1990年选举后就职（1990年4月25日）止（D6 a）。', short=('the Sandinista government in the Contra war', '反政府武装战争中之桑地诺政府')),
    P(1990, 2007, 'The elected governments', '民选政府',
      'From Chamorro\'s inauguration (1990): demobilisation and the end of the Contra war, the reforms of 1995, Hurricane Mitch (1998), Alemán and '
      'Bolaños and the Ortega–Alemán pact (2000), until Ortega took office again (10 January 2007).', '自查莫罗就职（1990年）起：复员与反政府武装战争结束，1995年改革，'
      '飓风米奇（1998年），阿莱曼与博拉尼奥斯及奥尔特加—阿莱曼协定（2000年），至奥尔特加再次就职（2007年1月10日）止。'),
    P(2007, 2017, 'Ortega\'s return', '奥尔特加复出',
      'From Ortega\'s return (2007): the ALBA alliance and Venezuelan aid, the courts\' removal of the term limit (2009) and the re-elections of 2011 '
      'and 2016, the opposition stripped of its party, until Ortega began his third consecutive term with Murillo as vice-president (10 January '
      '2017) (D5 a).', '自奥尔特加复出（2007年）起：美洲玻利瓦尔联盟与委内瑞拉援助，法院取消任期限制（2009年）与2011、2016年连任，反对派被剥夺政党资格，至奥尔特加以穆里略为'
      '副总统开始第三个连续任期（2017年1月10日）止（D5 a）。'),
    P(2017, '', 'The Ortega–Murillo regime', '奥尔特加—穆里略政权',
      'From the third term (2017): the protests of April 2018 crushed with some 300 dead, the election of 2021 with the opposition candidates jailed, '
      'the expulsions of prisoners and the stripping of nationality (2023), the co-presidency of Ortega and Murillo under the reform of January 2025 '
      'and the term extended to 2027; in office in November 2026 (D5 a).', '自第三个任期（2017年）起：2018年4月抗议遭镇压，约三百人死亡，2021年选举中反对派候选人被监禁，'
      '驱逐囚犯与剥夺国籍（2023年），依2025年1月修宪之奥尔特加与穆里略联合总统制，任期延至2027年；2026年11月仍在任（D5 a）。',
      short=('the current regime of the couple, ongoing', '夫妇二人之现政权，仍在延续'))],
    source=SRC[NIC], reason='S361: seventeen phases by government type, with the dependency gap 1896–1898 (D4 a – D6 a; S360 D6 a)')
ALL = OLD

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
PRES, SD, JP, CO, CP, CDG = 'title.president', 'title.supreme_director_zuigaotongling', 'title.president_of_government_junta', \
    'title.coordinator_of_the_junta_of_national_reconstruction', 'title.co_president', 'title.chief_director_national_guard'
LAB = {PRES: ('President', '总统'), SD: ('Supreme Director', '最高统领'), JP: ('President of the Revolutionary Government Junta', '革命政府执政委员会主席'),
       CO: ('Coordinator of the Junta of National Reconstruction', '全国重建执政委员会协调人'), CP: ('Co-President', '联合总统'),
       CDG: ('Chief Director of the National Guard, effective ruler', '国民警卫队总司令，实际统治者')}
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
def zname(rid):
    return next(x['name_zh'] for x in d.t['rulers'] if x['ruler_id'] == rid)
U1, U1Z = 'under a month, not entered (A.3)', '不足一个月，不录（A.3）'
E1, E1Z = 'enwiki only (WorldStatesmen keeps the president in office)', '仅见于英文维基（WorldStatesmen作总统在任）'

# --- El Salvador (enwiki "List of heads of state of El Salvador" against WorldStatesmen "El Salvador")
ROWS = [
    ('R018174', 1841, 1842, F, CT, PRES, '30 January 1841 – 1 February 1842', 'provisional head of state from 7 January 1841 and provisional president '
     'from the declaration (WorldStatesmen from 22 February 1841); Arce acting 20–28 June 1841 ' + U1, '1841年1月7日起任临时国家元首，宣言后任临时总统'
     '（WorldStatesmen作1841年2月22日起）；阿尔塞1841年6月20—28日代理，' + U1Z),
    ('R018175', 1842, 1842, T, CT, PRES, '1 February – 12 April 1842', '', ''),
    ('R018176', 1842, 1842, F, CT, PRES, '12 April – 30 June 1842', 'Villacorta acting 30 June – 19 July 1842, ' + U1, '比利亚科尔塔1842年6月30日—7月19日代理，' + U1Z),
    ('R018177', 1842, 1842, T, PB, PRES, '19 July – 26 September 1842', E1 + '; Guzmán "acting to 20 Sep 1842"', E1Z + '；古斯曼“代理至1842年9月20日”'),
    ('R018178', 1842, 1843, F, CT, PRES, '26 September 1842 – 26 January 1843', '', ''),
    ('R018179', 1843, 1843, T, PB, PRES, '26 January – 8 March 1843', E1, E1Z),
    ('R018180', 1843, 1844, F, CT, PRES, '8 March 1843 – 31 January 1844', 'Palacios acting 1–7 February 1844, ' + U1, '帕拉西奥斯1844年2月1—7日代理，' + U1Z),
    ('R018181', 1844, 1844, F, CT, PRES, '7 February – 9 May 1844', 'elected 1844 (WorldStatesmen keeps him to 15 February 1845)', '1844年当选'
     '（WorldStatesmen作至1845年2月15日）'),
    ('R018182', 1844, 1844, T, PB, PRES, '9 May – 16 June 1844', E1, E1Z),
    ('R018183', 1844, 1844, F, CT, PRES, '16 June – 25 October 1844', 'left to lead the invasion of Nicaragua', '离职以率军入侵尼加拉瓜'),
    ('R018184', 1844, 1845, T, CT, PRES, '25 October 1844 – 16 February 1845', 'acting while Malespín campaigned in Nicaragua; turned against him '
     '(WorldStatesmen: "in rebellion from 2 Feb 1845")', '马莱斯平征战尼加拉瓜期间代理；后与之反目（WorldStatesmen：“1845年2月2日起叛乱”）'),
    ('R018185', 1845, 1845, T, PB, PRES, '16 February – 25 April 1845', E1 + ' (WorldStatesmen has Guzmán from 15 February 1845)', '仅见于英文维基'
     '（WorldStatesmen作古斯曼1845年2月15日起在任）'),
    ('R018186', 1845, 1846, T, CT, PRES, '25 April 1845 – 1 February 1846', 'Palacios acting 1–21 February 1846, ' + U1, '帕拉西奥斯1846年2月1—21日代理，' + U1Z),
    ('R018187', 1846, 1848, F, CT, PRES, '21 February 1846 – 1 February 1848', 'elected 1846; Palacios acting 12–21 July 1846, ' + U1, '1846年当选；'
     '帕拉西奥斯1846年7月12—21日代理，' + U1Z),
    ('R018188', 1848, 1851, F, CT, PRES, '7 February 1848 – 12 January 1851', 'elected 1848 and 1850; Medina and Quirós (1–7 February 1848), '
     'Rodríguez and Quirós (26 January – 4 February 1850) acting, ' + U1 + '; WorldStatesmen to 1 March 1851', '1848、1850年当选；梅迪纳与基罗斯'
     '（1848年2月1—7日）、罗德里格斯与基罗斯（1850年1月26日—2月4日）代理，' + U1Z + '；WorldStatesmen作至1851年3月1日'),
    ('R018189', 1851, 1851, T, PB, PRES, '12 January – 19 March 1851', E1 + ' (Vasconcelos to 1 March)', '仅见于英文维基（巴斯孔塞洛斯至3月1日）'),
    ('R018190', 1851, 1851, T, CT, PRES, '19 March – 3 May 1851', 'WorldStatesmen from 1 March 1851', 'WorldStatesmen作1851年3月1日起'),
    ('R018191', 1851, 1854, F, CT, PRES, '3 May 1851 – 1 February 1854', 'acting to 1 February 1852, then elected; San Martín acting 30 January – 1 '
     'February 1852, ' + U1, '至1852年2月1日为代理，其后当选；圣马丁1852年1月30日—2月1日代理，' + U1Z),
    ('R018192', 1854, 1854, F, CT, PRES, '15 February – 26 September 1854', 'elected 1854; Gómez acting 1–15 February 1854, ' + U1, '1854年当选；'
     '戈麦斯1854年2月1—15日代理，' + U1Z),
    ('R018193', 1854, 1854, T, PB, PRES, '26 September – 13 November 1854', E1, E1Z),
    ('R018194', 1854, 1856, F, CT, PRES, '13 November 1854 – 1 February 1856', 'the capital moved to Cojutepeque after the earthquake of 16 April 1854',
     '1854年4月16日地震后首都迁至科胡特佩克'),
    ('R018195', 1856, 1856, F, CT, PRES, '12 February – 12 May 1856', 'elected 1856; Dueñas acting 1–12 February 1856, ' + U1, '1856年当选；杜埃尼亚斯'
     '1856年2月1—12日代理，' + U1Z),
    ('R018196', 1856, 1856, T, PB, PRES, '12 May – 19 July 1856', E1, E1Z),
    ('R018197', 1856, 1858, F, CT, PRES, '19 July 1856 – 1 February 1858', 'sent the Salvadoran contingent against Walker; Zepeda acting 1–7 February '
     '1858, ' + U1, '派萨尔瓦多部队抗击沃克；塞佩达1858年2月1—7日代理，' + U1Z),
    ('R018198', 1858, 1858, F, CT, PRES, '7 February – 24 June 1858', 'elected 1858', '1858年当选'),
    ('R018199', 1858, 1858, T, PB, PRES, '24 June – 16 September 1858', E1, E1Z),
    ('R018200', 1858, 1859, F, CT, PRES, '16 September 1858 – 19 January 1859', 'deposed de facto 19 January 1859; Guzmán (25 January – 15 February) and '
     'Peralta (15 February – 12 March 1859) acting, ' + U1, '1859年1月19日事实上被废；古斯曼（1月25日—2月15日）与佩拉尔塔（1859年2月15日—3月12日）代理，' + U1Z),
    ('R018201', 1859, 1860, F, CT, PRES, '12 March 1859 – 16 December 1860', 'acting to 1 February 1860, then elected', '至1860年2月1日为代理，其后当选'),
    ('R018202', 1860, 1861, T, PB, PRES, '16 December 1860 – 7 February 1861', E1, E1Z),
    ('R018203', 1861, 1863, F, CT, PRES, '7 February 1861 – 26 October 1863', 'overthrown by Carrera\'s invasion; left the country 19 November 1863 '
     '(WorldStatesmen)', '为卡雷拉入侵所推翻；1863年11月19日离境（WorldStatesmen）'),
    ('R018204', 1863, 1871, F, CT, PRES, '26 October 1863 – 12 April 1871', 'provisional to 1 February 1865 ("in rebellion from 10 Jul 1863", '
     'WorldStatesmen), then elected 1864 and 1869; deposed (WorldStatesmen to 15 April 1871)', '至1865年2月1日为临时总统（WorldStatesmen：“1863年7月10日起'
     '叛乱”），其后于1864、1869年当选；被推翻（WorldStatesmen作至1871年4月15日）'),
    ('R018205', 1871, 1872, F, CT, PRES, '12 April 1871 – 10 May 1872', 'provisional to 1 February 1872, then elected', '至1872年2月1日为临时总统，其后当选'),
    ('R018206', 1872, 1872, T, PB, PRES, '10 May – 9 July 1872', E1, E1Z),
    ('R018207', 1872, 1876, F, CT, PRES, '9 July 1872 – 1 February 1876', '', ''),
    ('R018208', 1876, 1876, F, CT, PRES, '1 February – 1 May 1876', 'elected January 1876; forced out under Guatemalan pressure', '1876年1月当选；在危地马拉'
     '压力下被迫下台'),
    ('R018209', 1876, 1884, F, CT, PRES, '1 May 1876 – 6 April 1884', 'provisional to 1880 (enwiki; WorldStatesmen "provisional to 19 Jul 1876 and 2-25 '
     'Feb 1880")', '至1880年为临时总统（英文维基；WorldStatesmen：“至1876年7月19日及1880年2月2—25日为临时”）'),
    ('R018210', 1884, 1884, T, PB, PRES, '6 April – 21 August 1884', E1, E1Z),
    ('R018211', 1884, 1885, F, CT, PRES, '21 August 1884 – 14 May 1885', 'resigned during Menéndez\'s rising (WorldStatesmen to 19 May)', '梅嫩德斯起事期间辞职'
     '（WorldStatesmen作至5月19日）'),
    ('R018212', 1885, 1885, F, CT, PRES, '14 May – 18 June 1885', 'provisional (WorldStatesmen 19 May – 19 June)', '临时（WorldStatesmen作5月19日—6月19日）'),
    ('R018213', 1885, 1890, F, CT, PRES, '22 June 1885 – 22 June 1890', 'provisional to 1 March 1887 (in rebellion from 15 May 1885, WorldStatesmen); '
     'Rosales 18–22 June 1885, ' + U1 + '; died in the Ezetas\' coup', '至1887年3月1日为临时总统（WorldStatesmen：1885年5月15日起叛乱）；罗萨莱斯1885年6月18—22日，'
     + U1Z + '；死于埃塞塔兄弟之政变'),
    ('R018214', 1890, 1894, F, CT, PRES, '22 June 1890 – 10 June 1894', 'provisional to 1 March 1891; overthrown by the Revolution of the 44', '至1891年'
     '3月1日为临时总统；为“四十四人革命”推翻'),
    ('R018215', 1894, 1896, F, CT, PRES, '10 June 1894 – 15 September 1896', 'provisional to 1 March 1895; in office to 14 November 1898 (governor of the '
     'State of El Salvador in the United States of Central America 1–13 November 1898, WorldStatesmen); the row cut at the gap (S360 D6 a)',
     '至1895年3月1日为临时总统；在任至1898年11月14日（1898年11月1—13日为中美洲合众国内萨尔瓦多州州长，WorldStatesmen）；条目于中断处截止（S360 D6 a）'),
    ('R018216', 1898, 1903, F, CT, PRES, '14 November 1898 – 1 March 1903', 'his coup ended the union; provisional to 1 March 1899, then elected',
     '其政变终结联合；至1899年3月1日为临时总统，其后当选'),
    ('R018217', 1903, 1907, F, CT, PRES, '1 March 1903 – 1 March 1907', '', ''),
    ('R018218', 1907, 1911, F, CT, PRES, '1 March 1907 – 1 March 1911', '', ''),
    ('R018219', 1911, 1913, F, CT, PRES, '1 March 1911 – 9 February 1913', 'attacked on 4 February and died on 9 February 1913', '1913年2月4日遇袭，2月9日身亡'),
    ('R018220', 1913, 1914, F, CT, PRES, '9 February 1913 – 29 August 1914', 'provisional; stepped down to stand for election (WorldStatesmen keeps him to '
     '1 March 1919, with Quiñónez acting)', '临时；为参选而离职（WorldStatesmen作在任至1919年3月1日，由基尼奥内斯代理）'),
    ('R018221', 1914, 1915, T, CT, PRES, '29 August 1914 – 1 March 1915', 'provisional (WorldStatesmen: acting for Meléndez)', '临时（WorldStatesmen：代梅伦德斯）'),
    ('R018222', 1915, 1918, F, CT, PRES, '1 March 1915 – 21 December 1918', 'elected 1915; left office ill', '1915年当选；因病离职'),
    ('R018223', 1918, 1919, T, CT, PRES, '21 December 1918 – 1 March 1919', 'provisional (WorldStatesmen: acting for Meléndez)', '临时（WorldStatesmen：代梅伦德斯）'),
    ('R018224', 1919, 1923, F, CT, PRES, '1 March 1919 – 1 March 1923', 'head of the State of El Salvador in the Federation of Central America 1 October '
     '1921 – 4 February 1922 (WorldStatesmen; X1574)', '1921年10月1日—1922年2月4日为中美洲联邦内萨尔瓦多州元首（WorldStatesmen；X1574）'),
    ('R018225', 1923, 1927, F, CT, PRES, '1 March 1923 – 1 March 1927', 'elected unopposed (D2 a)', '无对手当选（D2 a）'),
    ('R018226', 1927, 1931, F, CT, PRES, '1 March 1927 – 1 March 1931', '', ''),
    ('R018227', 1931, 1931, F, CT, PRES, '1 March – 2 December 1931', 'elected in the free election of January 1931; deposed by the army (WorldStatesmen to 4 '
     'December); the Civic Directory 2–4 December 1931, ' + U1, '于1931年1月自由选举中当选；为军队推翻（WorldStatesmen作至12月4日）；公民督政府1931年12月2—4日，' + U1Z),
    ('R018228', 1931, 1934, F, CT, PRES, '4 December 1931 – 28 August 1934', 'provisional as vice-president; stepped down to stand for election',
     '以副总统身份任临时总统；为参选而离职'),
    ('R018229', 1934, 1935, T, CT, PRES, '28 August 1934 – 1 March 1935', 'provisional (WorldStatesmen: acting for Hernández Martínez from 29 August)',
     '临时（WorldStatesmen：8月29日起代埃尔南德斯·马丁内斯）'),
    ('R018230', 1935, 1944, F, CT, PRES, '1 March 1935 – 9 May 1944', 'elected 1935; terms extended by the assemblies of 1939 and 1944; resigned after the '
     'Strike of Fallen Arms', '1935年当选；1939与1944年议会延长其任期；“垂臂罢工”后辞职'),
    ('R018231', 1944, 1944, F, CT, PRES, '9 May – 21 October 1944', 'provisional; deposed', '临时；被推翻'),
    ('R018232', 1944, 1945, F, CT, PRES, '21 October 1944 – 1 March 1945', 'provisional after his coup; Molina\'s rival government 4–7 November 1944, ' + U1,
     '其政变后任临时总统；莫利纳之对立政府1944年11月4—7日，' + U1Z),
    ('R018233', 1945, 1948, F, CT, PRES, '1 March 1945 – 14 December 1948', 'elected unopposed; deposed by the young officers; the Revolutionary Council of '
     'Government (14 December 1948 – 14 September 1950) was a collective executive, no row (A.3)', '无对手当选；为少壮军官推翻；革命政府委员会（1948年12月14日—'
     '1950年9月14日）为集体执政，不录（A.3）'),
    ('R018234', 1950, 1956, F, CT, PRES, '14 September 1950 – 14 September 1956', 'elected 1950 (PRUD)', '1950年当选（革命民主统一党）'),
    ('R018235', 1956, 1960, F, CT, PRES, '14 September 1956 – 26 October 1960', 'deposed; the Junta of Government (to 25 January 1961) and the Civic-Military '
     'Directory (to 25 January 1962) were collective executives, no rows (A.3; S360 D8 a)', '被推翻；执政委员会（至1961年1月25日）与军民督政府（至1962年1月25日）'
     '为集体执政，不录（A.3；S360 D8 a）'),
    ('R018236', 1962, 1962, F, CT, PRES, '25 January – 1 July 1962', 'provisional, named by the Constituent Assembly', '临时，由制宪会议任命'),
    ('R018237', 1962, 1967, F, CT, PRES, '1 July 1962 – 1 July 1967', 'PCN', '民族和解党'),
    ('R018238', 1967, 1972, F, CT, PRES, '1 July 1967 – 1 July 1972', 'PCN', '民族和解党'),
    ('R018239', 1972, 1977, F, CT, PRES, '1 July 1972 – 1 July 1977', 'PCN; the election of 1972 taken from Duarte', '民族和解党；1972年选举胜果为其夺自杜阿尔特'),
    ('R018240', 1977, 1979, F, CT, PRES, '1 July 1977 – 15 October 1979', 'PCN; deposed by the young officers; the Revolutionary Government Junta from 15 '
     'October 1979 (collective, without a chief until Duarte, D7 a)', '民族和解党；为少壮军官推翻；1979年10月15日起为革命政府执政委员会（集体执政，至杜阿尔特前无首长，D7 a）'),
    ('R018241', 1982, 1984, F, CT, PRES, '2 May 1982 – 1 June 1984', 'provisional, elected by the Constituent Assembly', '临时，由制宪会议选出'),
    ('R018242', 1984, 1989, F, CT, PRES, '1 June 1984 – 1 June 1989', 'PDC', '基督教民主党'),
    ('R018243', 1989, 1994, F, CT, PRES, '1 June 1989 – 1 June 1994', 'ARENA', '民族共和联盟'),
    ('R018244', 1994, 1999, F, CT, PRES, '1 June 1994 – 1 June 1999', 'ARENA', '民族共和联盟'),
    ('R018245', 1999, 2004, F, CT, PRES, '1 June 1999 – 1 June 2004', 'ARENA', '民族共和联盟'),
    ('R018246', 2004, 2009, F, CT, PRES, '1 June 2004 – 1 June 2009', 'ARENA', '民族共和联盟'),
    ('R018247', 2009, 2014, F, CT, PRES, '1 June 2009 – 1 June 2014', 'FMLN', '法拉本多·马蒂民族解放阵线'),
    ('R018248', 2014, 2019, F, CT, PRES, '1 June 2014 – 1 June 2019', 'FMLN', '法拉本多·马蒂民族解放阵线'),
    ('R018249', 2019, 2023, F, CT, PRES, '1 June 2019 – 1 December 2023', 'GANA, then Nuevas Ideas; on leave to stand for re-election (enwiki counts his '
     'term without a break)', '民族团结大联盟，后为新思想党；为竞选连任而休假（英文维基作任期未中断）'),
    ('R018250', 2023, 2024, T, CT, PRES, '1 December 2023 – 1 June 2024', 'designated by the Legislative Assembly during Bukele\'s leave', '布克尔休假期间由立法议会指定'),
    ('R018251', 2024, '', F, CT, PRES, '1 June 2024 – present', 're-elected 4 February 2024; indefinite re-election from July 2025; registered as a '
     'candidate for February 2027 and in office in November 2026 (Reuters, EFE, NTN24)', '2024年2月4日连任；2025年7月起可无限期连任；2026年11月登记为2027年2月选举'
     '候选人且仍在任（路透社、埃菲社、NTN24）')]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(SLV, rid, s, e, act, cert, title, dr, xen, xzh)
add(SLV, 'José Napoleón Duarte', zname('R018242'), 1980, 1982, F, PB, JP, '22 December 1980 – 2 May 1982', 'named president of the Revolutionary '
    'Government Junta (WorldStatesmen; enwiki lists the junta as a collective) (D7 a)', '获任革命政府执政委员会主席（WorldStatesmen；英文维基将执政委员会列为集体）（D7 a）')

# --- Nicaragua (enwiki "List of heads of state of Nicaragua" against WorldStatesmen "Nicaragua"; D7 a – D9 a)
ROWS = [
    ('R017794', 1838, 1839, F, CT, SD, '30 April 1838 – 5 January 1839', 'head of the state since 1837; the first director after the separation',
     '1837年起任州元首；脱离联邦后首任统领'),
    ('R017795', 1839, 1839, T, PB, SD, '5 January 1839 – 1839', 'enwiki to 30 June 1839; WorldStatesmen has del Cossío from early 1839', '英文维基作至1839年'
     '6月30日；WorldStatesmen作1839年初起为德尔科西奥'),
    ('R017796', 1839, 1839, T, PB, SD, '1839', 'two terms, to 15 May and from 21 May (WorldStatesmen) or 27 July (enwiki) to October 1839; Rivas (15–21 '
     'May) and Ulloa (20 October – 7 November 1839), ' + U1, '两任，至5月15日及自5月21日（WorldStatesmen）或7月27日（英文维基）至1839年10月；里瓦斯（5月15—21日）'
     '与乌略亚（1839年10月20日—11月7日），' + U1Z),
    ('R017797', 1839, 1840, T, CT, SD, '7 November 1839 – 21 September 1840', 'WorldStatesmen to 27 August 1840', 'WorldStatesmen作至1840年8月27日'),
    ('R017798', 1840, 1841, T, CT, SD, '21 September 1840 – 4 March 1841', 'WorldStatesmen from 27 August 1840', 'WorldStatesmen作1840年8月27日起'),
    ('R017799', 1841, 1843, F, CT, SD, '4 March 1841 – 1 April 1843', 'elected 1841', '1841年当选'),
    ('R017800', 1843, 1843, T, CT, SD, '1 April – 31 May 1843', '', ''),
    ('R017801', 1843, 1844, F, CT, SD, '31 May 1843 – 4 November 1844', 'elected by the assembly; resigned during Malespín\'s invasion', '由议会选出；马莱斯平'
     '入侵期间辞职'),
    ('R017802', 1844, 1845, T, CT, SD, '4 November 1844 – 24 January 1845', 'at León during the siege', '围城期间驻莱昂'),
    ('R017803', 1844, 1845, F, DP, SD, '16 December 1844 – 20 January 1845', 'named by Malespín\'s invading army at Masaya (in dissidence) (D9 a)',
     '由马莱斯平之入侵军于马萨亚任命（对立政府）（D9 a）'),
    ('R017804', 1845, 1845, T, CT, SD, '20 January – 4 April 1845', 'provisional at Masaya to 24 January, then acting until the election', '至1月24日为马萨亚'
     '之临时统领，其后代理至选举'),
    ('R017805', 1845, 1847, F, CT, SD, '4 April 1845 – 12 March 1847', 'elected 1845 (WorldStatesmen to 1 April 1847); Morales acting 12 March – 6 April '
     '1847, ' + U1, '1845年当选（WorldStatesmen作至1847年4月1日）；莫拉莱斯1847年3月12日—4月6日代理，' + U1Z),
    ('R017806', 1847, 1849, F, CT, SD, '6 April 1847 – 1 January 1849', 'appointed by the assembly after losing the election', '败选后由议会任命'),
    ('R017807', 1849, 1849, T, CT, SD, '1 January – 8 March 1849', 'Rosales acting 8 March – 1 April 1849, ' + U1, '罗萨莱斯1849年3月8日—4月1日代理，' + U1Z),
    ('R017808', 1849, 1851, F, CT, SD, '1 April 1849 – 1 April 1851', 'elected 1849', '1849年当选'),
    ('R017809', 1851, 1851, T, CT, SD, '1 April – 5 May 1851', '', ''),
    ('R017810', 1851, 1851, F, CT, SD, '5 May – 4 August 1851', 'deposed by José Trinidad Muñoz\'s coup at León', '为何塞·特立尼达·穆尼奥斯于莱昂之政变推翻'),
    ('R017811', 1851, 1851, T, CT, SD, '4 August – 11 November 1851', 'acting senator under Muñoz at León (WorldStatesmen from 5 August)', '穆尼奥斯控制下'
     '于莱昂任代理参议员（WorldStatesmen作8月5日起）'),
    ('R017812', 1851, 1851, T, DP, SD, '11 August – 2 November 1851', 'head of the government at Granada loyal to Pineda (in dissidence); Montenegro 5–11 '
     'August 1851, ' + U1 + ' (D9 a)', '忠于皮内达之格拉纳达政府首脑（对立政府）；蒙特内格罗1851年8月5—11日，' + U1Z + '（D9 a）'),
    ('R017813', 1851, 1852, T, PB, SD, '11 November 1851 – 1852', 'named by the assembly after Chamorro\'s victory over Muñoz (enwiki only; WorldStatesmen '
     'has Pineda from 11 November 1851)', '查莫罗战胜穆尼奥斯后由议会任命（仅见于英文维基；WorldStatesmen作1851年11月11日起为皮内达）'),
    ('R017814', 1851, 1853, F, CT, SD, '11 November 1851 – 1 April 1853', 'restored after Muñoz\'s defeat', '穆尼奥斯败后复职'),
    ('R017815', 1853, 1854, F, CT, SD, '1 April 1853 – 30 April 1854', 'elected 1853; director until the constitution of 1854 (WorldStatesmen to 28 '
     'February 1854)', '1853年当选；任统领至1854年宪法（WorldStatesmen作至1854年2月28日）'),
    ('R017817', 1854, 1855, F, CT, PRES, '30 April 1854 – 12 March 1855', 'the first president under the constitution of 1854 (provisional, then '
     'acting, WorldStatesmen); died of illness at Granada during the civil war', '1854年宪法下首任总统（WorldStatesmen作先临时后代理）；内战中于格拉纳达病逝'),
    ('R017816', 1854, 1855, F, DP, SD, '11 June 1854 – 2 September 1855', 'provisional director of the Democrats\' government at León (in rebellion), '
     'which hired Walker\'s filibusters; died of cholera (D9 a)', '民主派莱昂政府之临时统领（叛乱政府），其雇用沃克之冒险者；死于霍乱（D9 a）'),
    ('R017818', 1855, 1855, T, DP, SD, '2 September – 30 October 1855', 'acting at León (D9 a)', '于莱昂代理（D9 a）'),
    ('R017819', 1855, 1855, T, CT, PRES, '12 March – 22 October 1855', 'acting president of the Legitimist government at Granada (WorldStatesmen to 25 '
     'October); Corral de facto 12–20 March 1855, ' + U1, '格拉纳达正统派政府之代理总统（WorldStatesmen作至10月25日）；科拉尔1855年3月12—20日为事实首脑，' + U1Z),
    ('R017820', 1855, 1857, F, CT, PRES, '30 October 1855 – 24 June 1857', 'provisional under the Walker–Corral treaty; broke with Walker in June 1856 and '
     'governed from León with the Central American allies', '依沃克—科拉尔条约任临时总统；1856年6月与沃克决裂，与中美洲联军驻莱昂执政'),
    ('R017821', 1856, 1857, F, DP, PRES, '12 July 1856 – 1 May 1857', 'inaugurated at Granada after his own election (enwiki "Usurper"); Ferrer provisional '
     '21 June – 12 July 1856, ' + U1 + '; surrendered at Rivas (D9 a)', '自办选举后于格拉纳达就职（英文维基作“篡位者”）；费雷尔1856年6月21日—7月12日为临时总统，' + U1Z
     + '；于里瓦斯投降（D9 a）'),
    ('R017822', 1857, 1867, F, CT, PRES, '15 November 1857 – 1 March 1867', 'after the binomial junta of Martínez and Jerez (24 June – 15 November 1857; '
     'collective, no row); re-elected 1863', '继马丁内斯与赫雷斯之二人执政委员会（1857年6月24日—11月15日；集体，不录）；1863年连任'),
    ('R017823', 1867, 1871, F, CT, PRES, '1 March 1867 – 1 March 1871', '', ''),
    ('R017824', 1871, 1875, F, CT, PRES, '1 March 1871 – 1 March 1875', '', ''),
    ('R017825', 1875, 1879, F, CT, PRES, '1 March 1875 – 1 March 1879', '', ''),
    ('R017826', 1879, 1883, F, CT, PRES, '1 March 1879 – 1 March 1883', '', ''),
    ('R017827', 1883, 1887, F, CT, PRES, '1 March 1883 – 1 March 1887', '', ''),
    ('R017828', 1887, 1889, F, CT, PRES, '1 March 1887 – 1 August 1889', 'died in office; Osorno acting 1–5 August 1889, ' + U1, '在任内去世；奥索尔诺1889年'
     '8月1—5日代理，' + U1Z),
    ('R017829', 1889, 1891, T, CT, PRES, '5 August 1889 – 1 January 1891', 'as the senior senator (WorldStatesmen: president from 5 August 1889)', '以首席'
     '参议员身份（WorldStatesmen作1889年8月5日起为总统）'),
    ('R017830', 1891, 1891, T, CT, PRES, '1 January – 1 March 1891', 'completing Carazo\'s term (enwiki counts him as president; WorldStatesmen: acting for '
     'Sacasa from 25 December 1890)', '补足卡拉索之任期（英文维基作总统；WorldStatesmen：1890年12月25日起代萨卡萨）'),
    ('R017831', 1891, 1893, F, CT, PRES, '1 March 1891 – 1 June 1893', 'elected 1890; driven out by the revolution of 1893 (WorldStatesmen to 1 June; enwiki '
     'to 11 July)', '1890年当选；为1893年革命逐出（WorldStatesmen作至6月1日；英文维基作至7月11日）'),
    ('R017832', 1893, 1896, F, CT, PRES, '25 July 1893 – 15 September 1896', 'president of the junta to 15 September 1893 (WorldStatesmen from 31 July), then '
     'elected; the row cut at the gap (S360 D6 a)', '至1893年9月15日为执政委员会主席（WorldStatesmen作7月31日起），其后当选；条目于中断处截止（S360 D6 a）'),
    ('R017833', 1909, 1910, F, CT, PRES, '21 December 1909 – 20 August 1910', 'elected by Congress; resigned as Estrada\'s army advanced; José Dolores Estrada '
     '(20–27 August) and Mena (27–30 August 1910) acting, ' + U1, '由国会选出；埃斯特拉达之军逼近时辞职；何塞·多洛雷斯·埃斯特拉达（8月20—27日）与梅纳（1910年8月27—30日）'
     '代理，' + U1Z),
    ('R017834', 1910, 1911, F, CT, PRES, '30 August 1910 – 9 May 1911', 'provisional; resigned in favour of Díaz', '临时；辞职让位迪亚斯'),
    ('R017835', 1911, 1917, F, CT, PRES, '9 May 1911 – 1 January 1917', 'vice-president, then elected 1912', '副总统，其后于1912年当选'),
    ('R017836', 1917, 1921, F, CT, PRES, '1 January 1917 – 1 January 1921', '', ''),
    ('R017837', 1921, 1923, F, CT, PRES, '1 January 1921 – 12 October 1923', 'died in office; Rosendo Chamorro acting 12–27 October 1923, ' + U1, '在任内去世；'
     '罗森多·查莫罗1923年10月12—27日代理，' + U1Z),
    ('R017838', 1923, 1925, F, CT, PRES, '27 October 1923 – 1 January 1925', 'vice-president completing the term (WorldStatesmen from 15 October)', '以副总统'
     '身份补足任期（WorldStatesmen作10月15日起）'),
    ('R017839', 1925, 1926, F, CT, PRES, '1 January 1925 – 14 March 1926', 'elected 1924; forced out by Chamorro\'s coup', '1924年当选；为查莫罗政变逼退'),
    ('R017840', 1926, 1926, F, PB, PRES, '14 March – 11 November 1926', 'de facto after his coup, unrecognised by the United States (WorldStatesmen: '
     'acting); Uriza acting 11–14 November 1926, ' + U1, '政变后为事实总统，未获美国承认（WorldStatesmen：代理）；乌里萨1926年11月11—14日代理，' + U1Z),
    ('R017841', 1926, 1929, F, CT, PRES, '14 November 1926 – 1 January 1929', 'named by Congress and recognised by the United States', '由国会任命，获美国承认'),
    ('R017842', 1929, 1933, F, CT, PRES, '1 January 1929 – 1 January 1933', 'elected 1928 under US supervision', '1928年于美国监督下当选'),
    ('R017843', 1933, 1936, F, CT, PRES, '1 January 1933 – 9 June 1936', 'elected 1932; forced out by Somoza García', '1932年当选；为索摩查·加西亚逼退'),
    ('R017844', 1936, 1937, T, CT, PRES, '9 June 1936 – 1 January 1937', 'named by Congress under Somoza (D8 a)', '索摩查控制下由国会任命（D8 a）'),
    ('R017845', 1937, 1947, F, CT, PRES, '1 January 1937 – 1 May 1947', 'elected 1936; term extended by the constitution of 1939', '1936年当选；1939年宪法延长任期'),
    ('R017846', 1947, 1947, T, CT, PRES, '26 May – 15 August 1947', 'named by Congress after Somoza deposed Argüello (president 1–26 May 1947, ' + U1 + ')',
     '索摩查废黜阿圭略（1947年5月1—26日任总统，' + U1Z + '）后由国会任命'),
    ('R017847', 1947, 1950, F, CT, PRES, '15 August 1947 – 6 May 1950', 'named by the constituent assembly; died in office; Zurita 6–7 May 1950, ' + U1,
     '由制宪会议任命；在任内去世；苏里塔1950年5月6—7日，' + U1Z),
    ('R017848', 1950, 1956, F, CT, PRES, '7 May 1950 – 29 September 1956', 'shot at León on 21 September, died on 29 September 1956', '1956年9月21日于莱昂遇刺，'
     '9月29日身亡'),
    ('R017849', 1956, 1963, F, CT, PRES, '29 September 1956 – 1 May 1963', 'acting from 21 September (WorldStatesmen from 28 September), elected 1957',
     '9月21日起代理（WorldStatesmen作9月28日起），1957年当选'),
    ('R017850', 1963, 1966, F, CT, PRES, '1 May 1963 – 3 August 1966', 'died in office; Montenegro acting for a day, ' + U1, '在任内去世；蒙特内格罗代理一日，' + U1Z),
    ('R017851', 1966, 1967, F, CT, PRES, '4 August 1966 – 1 May 1967', 'vice-president completing the term (WorldStatesmen from 3 August)', '以副总统身份补足'
     '任期（WorldStatesmen作8月3日起）'),
    ('R017852', 1967, 1972, F, CT, PRES, '1 May 1967 – 1 May 1972', 'the National Government Junta (1 May 1972 – 1 December 1974) was a collective '
     'executive, no row (A.3; D8 a)', '国民政府执政委员会（1972年5月1日—1974年12月1日）为集体执政，不录（A.3；D8 a）'),
    ('R017853', 1974, 1979, F, CT, PRES, '1 December 1974 – 17 July 1979', 'resigned and fled; Urcuyo 17–18 July 1979, ' + U1, '辞职出逃；乌尔库约1979年7月17—18日，' + U1Z),
    ('R017854', 1981, 1985, F, CT, CO, '4 March 1981 – 10 January 1985', 'member of the junta from 18 July 1979, its coordinator from 4 March 1981 '
     '(WorldStatesmen; enwiki names him as coordinator) (D7 a)', '1979年7月18日起为执政委员会成员，1981年3月4日起任协调人（WorldStatesmen；英文维基列其为协调人）（D7 a）'),
    ('R017855', 1985, 1990, F, CT, PRES, '10 January 1985 – 25 April 1990', 'elected 1984', '1984年当选'),
    ('R017856', 1990, 1997, F, CT, PRES, '25 April 1990 – 10 January 1997', 'UNO; elected 1990', '全国反对派联盟；1990年当选'),
    ('R017857', 1997, 2002, F, CT, PRES, '10 January 1997 – 10 January 2002', 'PLC', '宪政自由党'),
    ('R017858', 2002, 2007, F, CT, PRES, '10 January 2002 – 10 January 2007', 'PLC', '宪政自由党'),
    ('R017859', 2007, 2025, F, CT, PRES, '10 January 2007 – 18 February 2025', 'FSLN; elected 2006, re-elected 2011, 2016 and 2021', '桑地诺民族解放阵线；'
     '2006年当选，2011、2016、2021年连任'),
    ('R017860', 2025, '', F, CT, CP, '18 February 2025 – present', 'under the constitutional reform of January 2025 (WorldStatesmen 30 January); in office '
     'in November 2026 (La Nación, La Prensa)', '依2025年1月修宪（WorldStatesmen作1月30日）；2026年11月仍在任（《国家报》、《新闻报》）'),
    ('R017861', 2025, '', F, CT, CP, '18 February 2025 – present', 'vice-president from 10 January 2017; co-president under the reform of January 2025 '
     '(WorldStatesmen 30 January); in office in November 2026 (La Nación, La Tribuna)', '2017年1月10日起任副总统；依2025年1月修宪任联合总统（WorldStatesmen作'
     '1月30日）；2026年11月仍在任（《国家报》、《论坛报》）')]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(NIC, rid, s, e, act, cert, title, dr, xen, xzh)
add(NIC, 'José María Estrada', zname('R017819'), 1856, 1856, T, DP, PRES, '29 June – 13 August 1856', 'acting president of the Legitimists at Somotillo '
    '(WorldStatesmen only); killed by Walker\'s men; del Castillo to 12 September 1856, ' + U1 + ' (D9 a)', '正统派于索莫蒂略之代理总统（仅见于WorldStatesmen）；'
    '为沃克之人所杀；德尔卡斯蒂略至1856年9月12日，' + U1Z + '（D9 a）')
add(NIC, 'Francisco Baca', '弗朗西斯科·巴卡', 1869, 1869, F, DP, PRES, '29 June – 24 October 1869', 'provisional president of the Liberal rising at León '
    '(WorldStatesmen only; Jerez for a day before him) (D9 a)', '莱昂自由派起事之临时总统（仅见于WorldStatesmen；其前赫雷斯一日）（D9 a）')
add(NIC, 'Salvador Machado', '萨尔瓦多·马查多', 1893, 1893, T, PB, PRES, '1 June – 12 July 1893', 'acting after Sacasa\'s fall (WorldStatesmen; enwiki 11–15 '
    'July); a Government Junta 12–16 July and Zavala 16–31 July 1893, ' + U1 + ' (D9 a)', '萨卡萨倒台后代理（WorldStatesmen；英文维基作7月11—15日）；政府执政委员会'
    '7月12—16日与萨瓦拉1893年7月16—31日，' + U1Z + '（D9 a）')
add(NIC, 'Juan Francisco Baca', '胡安·弗朗西斯科·巴卡', 1896, 1896, T, DP, PRES, '24 February – May 1896', 'acting president of the Leonese Liberals\' rising '
    'against Zelaya (WorldStatesmen only) (D9 a)', '莱昂自由派反塞拉亚起事之代理总统（仅见于WorldStatesmen）（D9 a）', ep='')
add(NIC, 'José Santos Zelaya', zname('R017832'), 1898, 1909, F, CT, PRES, '1 December 1898 – 21 December 1909', 'president again when Nicaragua resumed '
    'its sovereignty (WorldStatesmen: governor in the United States of Central America 1 November – 1 December 1898); re-elected 1902 and 1906; resigned '
    'under the Knox Note', '尼加拉瓜恢复主权后复为总统（WorldStatesmen：1898年11月1日—12月1日为中美洲合众国内之州长）；1902、1906年连任；因《诺克斯照会》辞职')
add(NIC, 'Juan José Estrada', zname('R017834'), 1909, 1910, F, DP, PRES, '11 October 1909 – 20 August 1910', 'provisional president of the rising at '
    'Bluefields, in dissidence until Madriz resigned (WorldStatesmen) (D9 a)', '布卢菲尔兹起事之临时总统，至马德里斯辞职前为对立政府（WorldStatesmen）（D9 a）')
add(NIC, 'Marcos Mairena', '马科斯·迈雷纳', 1912, 1912, F, DP, PRES, '3 August – October 1912', 'provisional president of Mena\'s rising, in dissidence '
    '(WorldStatesmen only); Zeledón 23 September – 4 October 1912, ' + U1 + ' (D9 a)', '梅纳起事之临时总统，对立政府（仅见于WorldStatesmen）；塞莱东1912年9月23日—'
    '10月4日，' + U1Z + '（D9 a）', ep='')
add(NIC, 'Juan Bautista Sacasa', zname('R017843'), 1926, 1927, F, DP, PRES, '1 December 1926 – 20 May 1927', 'constitutional president of the Liberals at '
    'Puerto Cabezas, in dissidence (recognised by Mexico), until the Pact of Espino Negro (WorldStatesmen) (D9 a)', '自由派于卡贝萨斯港之宪政总统，对立政府（获墨西哥'
    '承认），至《埃斯皮诺内格罗协定》（WorldStatesmen）（D9 a）')
add(NIC, 'Anastasio Somoza García', zname('R017845'), 1936, 1937, F, PB, CDG, '9 June 1936 – 1 January 1937', 'forced Sacasa out and ruled through the '
    'Guard behind Brenes until his own inauguration (D8 a)', '逼退萨卡萨，在布雷内斯背后经国民警卫队统治，至其本人就职（D8 a）', role='effective_ruler')
add(NIC, 'Anastasio Somoza García', zname('R017845'), 1947, 1950, F, PB, CDG, '26 May 1947 – 7 May 1950', 'deposed Argüello and ruled through the Guard '
    'behind Lacayo and Román y Reyes (D8 a)', '废黜阿圭略，在拉卡约与罗曼·伊·雷耶斯背后经国民警卫队统治（D8 a）', role='effective_ruler')
add(NIC, 'Anastasio Somoza Debayle', zname('R017852'), 1972, 1974, F, PB, CDG, '1 May 1972 – 1 December 1974', 'kept the Guard and the power behind the '
    'National Government Junta, and headed the emergency committee after the earthquake (D8 a)', '在国民政府执政委员会背后仍掌国民警卫队与实权，地震后主持紧急委员会'
    '（D8 a）', role='effective_ruler')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, **kw):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **kw)
SPANS = {SLV: [(1841, 1896), (1898, '')], NIC: [(1838, 1896), (1898, '')]}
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

# El Salvador
AS(SLV, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law (official in the constitution of 1983, art. 62)', '西班牙语，'
   '政府与法律之语言（1983年宪法第62条定为官方语言）', CT)
AS(SLV, 'language', 'lang.spanish', 'predominant', 'Spanish the language of nearly all Salvadorans (Nawat nearly lost after 1932)', '几乎全体萨尔瓦多人之语言'
   '（纳瓦特语于1932年后几近消失）', PB)
AS(SLV, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state, until the liberal constitution of 1886', '天主教，国教，至1886年'
   '自由派宪法', PB, e=1886)
AS(SLV, 'ideology', 'ideo.secularism', 'official', 'The secular state of the liberal constitution of 1886, kept in the later constitutions (the Catholic '
   'Church\'s legal personality recognised in 1983)', '1886年自由派宪法之世俗国家，此后历部宪法沿用（1983年承认天主教会法人地位）', PB, s=1886)
AS(SLV, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population until the Protestant growth', '天主教徒几占全部人口，至新教增长',
   PB, e=1980)
AS(SLV, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1980, e=2010)
AS(SLV, 'religion', 'rel.catholicism', 'major', 'Catholics 43.9% in 2023 (WorldStatesmen)', '2023年天主教徒43.9%（WorldStatesmen）', PB, s=2010, **SH(43.9, 2023))
AS(SLV, 'religion', 'rel.protestantism', 'minor', 'Evangelicals growing from the 1970s', '1970年代起福音派增长', PB, s=1980, e=2000)
AS(SLV, 'religion', 'rel.protestantism', 'major', 'Protestants 39.6% in 2023 (WorldStatesmen)', '2023年新教徒39.6%（WorldStatesmen）', PB, s=2000, **SH(39.6, 2023))
AS(SLV, 'ethnic_group', 'eth.mestizo', 'majority', 'Ladinos (mestizos) a majority in the 19th century, beside Indigenous communities of the west and centre '
   '(Barón Castro)', '19世纪拉迪诺人（梅斯蒂索人）为多数，西部与中部另有原住民社群（巴龙·卡斯特罗）', PB, e=1930)
AS(SLV, 'ethnic_group', 'eth.mestizo', 'predominant', 'Mestizos 86.3% in the census of 2007 (WorldStatesmen); the Indigenous 5.6% in 1930 and 0.2% in '
   '2007', '2007年人口普查梅斯蒂索人86.3%（WorldStatesmen）；原住民1930年占5.6%，2007年占0.2%', CT, s=1930, **SH(86.3, 2007))
AS(SLV, 'capital', 'place.san_salvador', 'seat', 'San Salvador (the government at Cojutepeque and Santa Tecla after the earthquake of 1854, back in 1859)',
   '圣萨尔瓦多（1854年地震后政府暂驻科胡特佩克与圣特克拉，1859年迁回）', CT)
GT(SLV, [(1841, 1913, 'gov.rep.presidential', PB, 'Presidents chosen by assemblies, elections and coups, with Guatemalan interventions; the liberal '
          'constitution of 1886', '由议会、选举与政变产生之总统，伴有危地马拉干预；1886年自由派宪法'),
         (1913, 1927, 'gov.auth', PB, 'The Meléndez–Quiñónez dynasty: presidents elected unopposed through the National Democratic Party (D2 a)',
          '梅伦德斯—基尼奥内斯王朝：经国民民主党无对手当选之总统（D2 a）'),
         (1927, 1931, 'gov.rep.presidential', CT, 'Romero Bosque\'s opening and the free election of 1931', '罗梅罗·博斯克之开放与1931年自由选举'),
         (1931, 1944, 'gov.personalist', CT, 'Hernández Martínez\'s dictatorship with the Pro Patria party (D1 a)', '埃尔南德斯·马丁内斯与祖国党之独裁（D1 a）'),
         (1944, 1982, 'gov.military', PB, 'The army ruling through its presidents, official parties (PRUD, PCN) and juntas, to the Revolutionary Government '
          'Junta of 1979–1982 (D1 a)', '军队经其总统、官方政党（革命民主统一党、民族和解党）与执政委员会统治，至1979—1982年革命政府执政委员会（D1 a）'),
         (1982, 1984, 'gov.provisional', CT, 'Magaña\'s provisional presidency under the Constituent Assembly (D1 a)', '制宪会议下马加尼亚之临时总统任期（D1 a）'),
         (1984, 2021, 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1983', '依1983年宪法选出之总统'),
         (2021, '', 'gov.auth', PB, 'Bukele\'s rule after the removal of the Constitutional Chamber: a state of exception since 2022, re-election in 2024 and '
          'indefinite re-election from 2025 (D3 a)', '罢免宪法法庭后布克尔之统治：2022年起之紧急状态，2024年连任与2025年起无限期连任（D3 a）')])

# Nicaragua (rows cut at the gap of 1896–1898)
AS(NIC, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law (official in the constitution of 1987, art. 11, with the '
   'Caribbean coast\'s languages official there)', '西班牙语，政府与法律之语言（1987年宪法第11条定为官方语言，加勒比海岸诸语言于当地亦为官方语言）', CT)
AS(NIC, 'language', 'lang.spanish', 'predominant', 'Spanish the first language of nearly all Nicaraguans (95% in 2005)', '几乎全体尼加拉瓜人之母语'
   '（2005年95%）', PB)
AS(NIC, 'language', 'lang.miskito', 'minor', 'Miskito on the Caribbean coast after the incorporation of the Mosquito Reserve (2.2% in 2005)', '米斯基托'
   '保留地并入后加勒比海岸之米斯基托语（2005年2.2%）', PB, s=1894)
AS(NIC, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state, until Zelaya\'s constitution of 1893', '天主教，国教，至1893年'
   '塞拉亚宪法', PB, e=1893)
AS(NIC, 'ideology', 'ideo.secularism', 'official', 'The separation of Church and state of the "Libérrima" (1893); no state religion in the constitution '
   'of 1987', '“最自由”宪法（1893年）之政教分离；1987年宪法无国教', PB, s=1893)
AS(NIC, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population until the Protestant growth', '天主教徒几占全部人口，至新教增长',
   PB, e=1980)
AS(NIC, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1980, e=2010)
AS(NIC, 'religion', 'rel.catholicism', 'major', 'Catholics 44.9% in 2020 (WorldStatesmen)', '2020年天主教徒44.9%（WorldStatesmen）', PB, s=2010, **SH(44.9, 2020))
AS(NIC, 'religion', 'rel.protestantism', 'minor', 'Moravians on the coast, evangelicals growing from the 1970s', '海岸之摩拉维亚弟兄会，1970年代起福音派增长',
   PB, s=1894, e=2000)
AS(NIC, 'religion', 'rel.protestantism', 'major', 'Protestants 38.7% in 2020 (WorldStatesmen)', '2020年新教徒38.7%（WorldStatesmen）', PB, s=2000, **SH(38.7, 2020))
AS(NIC, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 63.1% in 2000 (WorldStatesmen), the majority of the Pacific and central regions throughout',
   '2000年梅斯蒂索人63.1%（WorldStatesmen），一直为太平洋与中部地区之多数', PB, **SH(63.1, 2000))
AS(NIC, 'ethnic_group', 'eth.miskito', 'minor', 'The Miskito of the former reserve and the Mosquitia', '前保留地与莫斯基蒂亚之米斯基托人', PB, s=1894)
AS(NIC, 'capital', 'place.leon_nicaragua', 'seat', 'León, the seat of most governments (alternating with Granada) until Managua was made the capital '
   '(1852)', '莱昂，多数政府之驻地（与格拉纳达交替），至马那瓜定为首都（1852年）', PB, e=1852)
AS(NIC, 'capital', 'place.managua', 'seat', 'Managua, the capital by the decree of 5 February 1852, the fixed seat of government from 1858', '马那瓜，依'
   '1852年2月5日法令定为首都，1858年起为固定之政府驻地', CT, s=1852)
GT(NIC, [(1838, 1855, 'gov.rep.presidential', PB, 'Supreme directors elected by assemblies amid the wars of León and Granada', '莱昂与格拉纳达交战中由议会'
          '选出之最高统领'),
         (1855, 1857, 'gov.provisional', PB, 'Rivas\'s provisional presidency, Walker\'s usurpation and the allied war (D4 a)', '里瓦斯之临时总统任期、沃克之篡位与联军'
          '之战（D4 a）'),
         (1857, 1893, 'gov.rep.presidential', CT, 'The Conservative presidents elected every four years under the constitution of 1858', '依1858年宪法每四年'
          '选出之保守派总统'),
         (1893, 1909, 'gov.personalist', CT, 'Zelaya\'s dictatorship under the "Libérrima" (D4 a)', '“最自由”宪法下塞拉亚之独裁（D4 a）'),
         (1909, 1936, 'gov.rep.presidential', PB, 'Presidents under United States supervision, with civil wars and coups (no gap, S62)', '美国监管下之总统，伴有'
          '内战与政变（无中断，S62）'),
         (1936, 1979, 'gov.personalist', CT, 'The Somoza dynasty, ruling through the presidency and the National Guard (D4 a, D8 a)', '索摩查王朝，经总统职位与'
          '国民警卫队统治（D4 a，D8 a）'),
         (1979, 1985, 'gov.provisional', CT, 'The Junta of National Reconstruction (D4 a, D7 a)', '全国重建执政委员会（D4 a，D7 a）'),
         (1985, 2017, 'gov.rep.presidential', PB, 'Presidents elected under the constitution of 1987 (with the Statute of 1984 before it) (D6 a)', '依1987年宪法'
          '（此前为1984年章程）选出之总统（D6 a）'),
         (2017, '', 'gov.personalist', PB, 'Ortega and Murillo\'s rule: elections without opposition, the repression of 2018, the co-presidency of 2025 '
          '(D5 a)', '奥尔特加与穆里略之统治：无反对派之选举，2018年镇压，2025年联合总统制（D5 a）')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (SLV, 'official', 'State of El Salvador', '萨尔瓦多州', 1841, 1859, 'Estado del Salvador (WorldStatesmen)', 'Estado del Salvador（WorldStatesmen）'),
        (SLV, 'official', 'Republic of El Salvador', '萨尔瓦多共和国', 1859, 1896, 'República del Salvador (from 18 February 1859)', 'República del Salvador'
         '（1859年2月18日起）'),
        (SLV, 'official', 'Republic of El Salvador', '萨尔瓦多共和国', 1898, '', 'República de El Salvador (from 25 November 1898; the form "El Salvador" '
         'legally certified in 1915)', 'República de El Salvador（1898年11月25日起；“El Salvador”之形式于1915年获法律确认）'),
        (NIC, 'official', 'State of Nicaragua', '尼加拉瓜州', 1838, 1854, 'Estado de Nicaragua', 'Estado de Nicaragua'),
        (NIC, 'official', 'Republic of Nicaragua', '尼加拉瓜共和国', 1854, 1896, 'República de Nicaragua (from 28 February 1854)', 'República de Nicaragua'
         '（1854年2月28日起）'),
        (NIC, 'official', 'Republic of Nicaragua', '尼加拉瓜共和国', 1898, '', 'República de Nicaragua (from 6 December 1898)', 'República de Nicaragua'
         '（1898年12月6日起）')]:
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
# El Salvador: Barón Castro's estimates and the censuses (UCR; BCR via El Mundo)
SVP = {1821: 0.25, 1855: 0.394, 1878: 0.554785, 1882: 0.612943, 1930: 1.434361, 1950: 1.855917, 1961: 2.510984, 1971: 3.554648, 1992: 5.118599,
       2007: 5.744113, 2024: 6.029976}
SVC = {1878, 1882, 1930, 1950, 1961, 1971, 1992, 2007, 2024}
def SP(y, cert=PB):
    p = geo(SVP, y)
    if y in SVC:
        return p, y, 'census', CT, f'census of {y}, {int(round(SVP[y] * 1e6)):,} (Barón Castro after the UCR survey; the BCR series)', f'{y}年人口普查，' \
            f'{int(round(SVP[y] * 1e6)):,}（巴龙·卡斯特罗，据哥斯达黎加大学综述；中央储备银行系列）'
    if y in SVP:
        return p, y, 'estimate', cert, f'the estimate for {y} in Barón Castro\'s table (Squier\'s 394,000)', f'巴龙·卡斯特罗表中{y}年之估计（斯奎尔之394,000）'
    k = sorted(SVP); lo = max(x for x in k if x <= y); hi = min(x for x in k if x >= y)
    return p, y, 'estimate', cert, f'interpolated for {y} between the censuses of {lo} and {hi} (BCR series; Barón Castro)', f'据{lo}年与{hi}年人口普查内插之{y}年'\
        f'数据（中央储备银行系列；巴龙·卡斯特罗）'
SV1, SV2 = CL('Republic of El Salvador', 1840, 1978, 21708), CL('Republic of El Salvador', 1992, 2024, 21708)
SVO = ('the official area of 21,041 km² (enwiki infobox; no Cliopatria layer for 1979–1991)', '官方面积21,041平方公里（英文维基信息框；Cliopatria无1979—1991年图层）')
MEAS = {SLV: [M(21.708, 1855, 'gis', CT, *SV1, *SP(1855)), M(21.708, 1882, 'gis', CT, *SV1, *SP(1882)), M(21.708, 1905, 'gis', CT, *SV1, *SP(1905)),
              M(21.708, 1920, 'gis', CT, *SV1, *SP(1920)), M(21.708, 1930, 'gis', CT, *SV1, *SP(1930)), M(21.708, 1940, 'gis', CT, *SV1, *SP(1940)),
              M(21.708, 1946, 'gis', CT, *SV1, *SP(1946)), M(21.708, 1950, 'gis', CT, *SV1, *SP(1950)), M(21.708, 1971, 'gis', CT, *SV1, *SP(1971)),
              M(21.041, 1980, 'estimate', CT, *SVO, *SP(1980)), M(21.041, 1983, 'estimate', CT, *SVO, *SP(1983)), M(21.708, 1992, 'gis', CT, *SV2, *SP(1992)),
              M(21.708, 2007, 'gis', CT, *SV2, *SP(2007)), M(21.708, 2020, 'gis', CT, *SV2, *SP(2020)), M(21.708, 2024, 'gis', CT, *SV2, *SP(2024))]}
# Nicaragua: rough 19th-century anchors, the census of 1906 and the UN series from 1950 (enwiki "Demographics of Nicaragua")
NIP = {1850: 0.25, 1906: 0.505, 1950: 1.295, 1960: 1.775, 1970: 2.4, 1980: 3.25, 1990: 4.138, 2000: 5.069, 2010: 5.824, 2020: 6.625}
def NP(y):
    p = geo(NIP, y)
    if y >= 1950:
        return p, y, 'estimate', CT, f'the UN series for {y} (enwiki "Demographics of Nicaragua")', f'{y}年联合国系列数值（英文维基“Demographics of Nicaragua”）'
    return p, y, 'estimate', DP, (f'rough: interpolated between about a quarter million about 1850 (contemporary estimates), about half a million in the '
                                  f'first census (1906) and the UN figure for 1950'), '粗略：据约1850年之约二十五万（同时代估计）、首次人口普查（1906年）之约五十万与' \
        '联合国1950年数值内插'
N1, N2, N3, N4 = CL('Republic of Nicaragua', 1846, 1859, 111716), CL('Republic of Nicaragua', 1861, 1894, 111859), \
    CL('Republic of Nicaragua', 1895, 1897, 132490), CL('Republic of Nicaragua', 1898, 2024, 132576)
MEAS[NIC] = [M(111.716, 1850, 'gis', CT, *N1, *NP(1850)), M(111.716, 1856, 'gis', CT, *N1, *NP(1856)), M(111.859, 1880, 'gis', CT, *N2, *NP(1880)),
             M(132.49, 1895, 'gis', CT, *N3, *NP(1895)), M(132.576, 1906, 'gis', CT, *N4, *NP(1906)), M(132.576, 1910, 'gis', CT, *N4, *NP(1910)),
             M(132.576, 1920, 'gis', CT, *N4, *NP(1920)), M(132.576, 1930, 'gis', CT, *N4, *NP(1930)), M(132.576, 1935, 'gis', CT, *N4, *NP(1935)),
             M(132.576, 1950, 'gis', CT, *N4, *NP(1950)), M(132.576, 1960, 'gis', CT, *N4, *NP(1960)), M(132.576, 1970, 'gis', CT, *N4, *NP(1970)),
             M(132.576, 1980, 'gis', CT, *N4, *NP(1980)), M(132.576, 1990, 'gis', CT, *N4, *NP(1990)), M(132.576, 2000, 'gis', CT, *N4, *NP(2000)),
             M(132.576, 2010, 'gis', CT, *N4, *NP(2010)), M(132.576, 2020, 'gis', CT, *N4, *NP(2020))]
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
SS, SN = SRC[SLV], SRC[NIC]
# links to events of B4 (S360)
d.link_event('E08290', SLV, 'party', ST_, source=SS)
d.link_event('E08291', SLV, 'party', source=SS)
d.link_event('E08286', NIC, 'party', source=SN)
d.link_event('E08316', SLV, 'party', EN_, source=SS)
d.link_event('E08316', NIC, 'party', EN_, source=SN)
d.link_event('E08317', NIC, 'affected', source=SN)
# El Salvador
ev('War of 1863 between Guatemala and El Salvador', '1863年危地马拉与萨尔瓦多之战', 'evt.war', 1863, 1863, [(SLV, 'party', ''), (GTM, 'party', '')],
   'Carrera invaded El Salvador against Gerardo Barrios, was repulsed at Coatepeque (February 1863) and took San Salvador after a siege (26 October 1863), '
   'installing Dueñas.', '卡雷拉为对付赫拉尔多·巴里奥斯入侵萨尔瓦多，于科阿特佩克被击退（1863年2月），后围攻并攻占圣萨尔瓦多（1863年10月26日），扶立杜埃尼亚斯。', SS)
ev('Salvadoran revolution of 1871', '1871年萨尔瓦多革命', 'evt.revolt', 1871, 1871, [(SLV, 'party', PH_)],
   'Santiago González\'s liberal rising, backed by the Honduran government, deposed Dueñas (April 1871).', '圣地亚哥·冈萨雷斯之自由派起事在洪都拉斯政府支持下推翻'
   '杜埃尼亚斯（1871年4月）。', SS)
ev('Constitution of El Salvador of 1886', '1886年萨尔瓦多宪法', 'evt.constitution', 1886, 1886, [(SLV, 'party', '')],
   'Menéndez\'s liberal constitution of 13 August 1886 separated Church and state; it lasted until 1939.', '梅嫩德斯之1886年8月13日自由派宪法实行政教分离，'
   '施行至1939年。', SS)
ev('Revolution of the 44', '四十四人革命', 'evt.revolt', 1894, 1894, [(SLV, 'party', '')],
   'The rising of 44 exiles at Santa Ana (29 April 1894) overthrew the Ezeta brothers and brought Rafael Antonio Gutiérrez to power (June 1894).',
   '四十四名流亡者于圣安娜起事（1894年4月29日），推翻埃塞塔兄弟，使拉斐尔·安东尼奥·古铁雷斯掌权（1894年6月）。', SS, wikidata='Q9068529')
ev('Assassination of Manuel Enrique Araujo', '曼努埃尔·恩里克·阿劳霍遇刺', 'evt.assassination', 1913, 1913, [(SLV, 'party', PH_)],
   'President Araujo was attacked with machetes in a San Salvador park on 4 February and died on 9 February 1913; Carlos Meléndez succeeded him.',
   '阿劳霍总统于1913年2月4日在圣萨尔瓦多一公园遭砍刀袭击，2月9日身亡；卡洛斯·梅伦德斯继任。', SS)
ev('1927 Salvadoran presidential election', '1927年萨尔瓦多总统选举', 'evt.election', 1927, 1927, [(SLV, 'party', PH_)],
   'Pío Romero Bosque, the dynasty\'s candidate, was elected in January 1927 and then broke with the Meléndez–Quiñónez family.', '王朝候选人皮奥·罗梅罗·博斯克'
   '于1927年1月当选，其后与梅伦德斯—基尼奥内斯家族决裂。', SS, wikidata='Q7406530')
ev('1931 Salvadoran coup d\'état', '1931年萨尔瓦多政变', 'evt.coup', 1931, 1931, [(SLV, 'party', PH_)],
   'Young officers deposed President Arturo Araujo (2 December 1931); the Civic Directory handed power to Vice-President Hernández Martínez (4 December).',
   '少壮军官推翻阿图罗·阿劳霍总统（1931年12月2日）；公民督政府将权力交副总统埃尔南德斯·马丁内斯（12月4日）。', SS, wikidata='Q85722045')
ev('La Matanza', '萨尔瓦多大屠杀', 'evt.mass_atrocity', 1932, 1932, [(SLV, 'party', '')],
   'After the peasant rising in the west (22 January 1932) the army and militias killed some 10,000 to 40,000 people, most of them Indigenous Pipil.',
   '西部农民起义（1932年1月22日）后，军队与民兵杀害约一万至四万人，多为皮皮尔原住民。', SS, wikidata='Q939859')
ev('Strike of Fallen Arms', '垂臂罢工', 'evt.revolt', 1944, 1944, [(SLV, 'party', PH_)],
   'The general strike of students, workers and businesses (from 5 May 1944) forced Hernández Martínez to resign (9 May 1944).', '学生、工人与商户之总罢工'
   '（1944年5月5日起）迫使埃尔南德斯·马丁内斯辞职（1944年5月9日）。', SS)
ev('Salvadoran coup of 1948', '1948年萨尔瓦多政变', 'evt.coup', 1948, 1948, [(SLV, 'party', PH_)],
   'Young officers deposed Castaneda Castro (14 December 1948) when he sought to extend his term, and set up the Revolutionary Council of Government.',
   '少壮军官于卡斯塔涅达·卡斯特罗谋求延任时将其推翻（1948年12月14日），成立革命政府委员会。', SS)
ev('1960 Salvadoran coup d\'état', '1960年萨尔瓦多政变', 'evt.coup', 1960, 1960, [(SLV, 'party', PH_)],
   'Officers and civilians deposed Lemus (26 October 1960) and formed the Junta of Government.', '军官与文人推翻莱穆斯（1960年10月26日），组成执政委员会。', SS,
   wikidata='Q126123426')
ev('1961 Salvadoran coup d\'état', '1961年萨尔瓦多政变', 'evt.coup', 1961, 1961, [(SLV, 'party', '')],
   'Conservative officers replaced the junta with the Civic-Military Directory (25 January 1961).', '保守派军官以军民督政府取代执政委员会（1961年1月25日）。', SS,
   wikidata='Q126123449')
ev('1979 Salvadoran coup d\'état', '1979年萨尔瓦多政变', 'evt.coup', 1979, 1979, [(SLV, 'party', PH_)],
   'Reformist young officers deposed General Romero (15 October 1979) and formed the Revolutionary Government Junta with civilian members.', '改革派少壮'
   '军官推翻罗梅罗将军（1979年10月15日），与文人成员组成革命政府执政委员会。', SS, wikidata='Q84806169')
ev('Salvadoran Civil War', '萨尔瓦多内战', 'evt.civil_war', 1979, 1992, [(SLV, 'party', '')],
   'The war between the government, backed by the United States, and the FMLN guerrillas (from 1980), with about 75,000 dead, until the peace of 1992.',
   '美国支持之政府与法拉本多·马蒂民族解放阵线游击队（1980年起）之战，约七万五千人死亡，至1992年和平止。', SS, wikidata='Q1783607')
ev('El Mozote massacre', '埃尔莫索特大屠杀', 'evt.mass_atrocity', 1981, 1981, [(SLV, 'party', '')],
   'The Atlacatl Battalion killed some 800 or more villagers at El Mozote and nearby hamlets in Morazán (11–12 December 1981).', '阿特拉卡特尔营于莫拉桑省'
   '埃尔莫索特及附近村落杀害约八百余名村民（1981年12月11—12日）。', SS, wikidata='Q1414900')
ev('1982 Salvadoran Constitutional Assembly election', '1982年萨尔瓦多制宪会议选举', 'evt.election', 1982, 1982, [(SLV, 'party', PH_)],
   'The election of 28 March 1982 gave the right a majority in the Constituent Assembly, which named Magaña provisional president (2 May 1982).',
   '1982年3月28日选举使右派在制宪会议中占多数，该会议任命马加尼亚为临时总统（1982年5月2日）。', SS, wikidata='Q7406488')
ev('1984 Salvadoran presidential election', '1984年萨尔瓦多总统选举', 'evt.election', 1984, 1984, [(SLV, 'party', PH_)],
   'Duarte of the Christian Democrats beat D\'Aubuisson in the run-off of 6 May 1984 and took office on 1 June.', '基督教民主党之杜阿尔特于1984年5月6日决选'
   '击败多比松，6月1日就职。', SS, wikidata='Q7406542')
ev('Chapultepec Peace Accords', '查普尔特佩克和平协定', 'evt.treaty', 1992, 1992, [(SLV, 'party', PH_)],
   'The government and the FMLN signed the peace accords at Chapultepec Castle, Mexico City (16 January 1992), ending the civil war.', '政府与法拉本多·马蒂'
   '民族解放阵线于墨西哥城查普尔特佩克城堡签署和平协定（1992年1月16日），结束内战。', SS, wikidata='Q2740101')
ev('2019 Salvadoran presidential election', '2019年萨尔瓦多总统选举', 'evt.election', 2019, 2019, [(SLV, 'party', PH_)],
   'Nayib Bukele (GANA) won in the first round on 3 February 2019, ending the alternation of ARENA and the FMLN.', '纳伊布·布克尔（民族团结大联盟）于2019年'
   '2月3日首轮胜选，结束民族共和联盟与法拉本多·马蒂民族解放阵线之轮替。', SS, wikidata='Q54849954')
ev('2021 Salvadoran political crisis', '2021年萨尔瓦多政治危机', 'evt.coup', 2021, 2021, [(SLV, 'party', PH_)],
   'On its first day (1 May 2021) the Legislative Assembly with Nuevas Ideas\' majority removed the five judges of the Constitutional Chamber and the '
   'attorney general.', '新思想党占多数之立法议会于首日（2021年5月1日）罢免宪法法庭五名法官与总检察长。', SS, wikidata='Q106906095')
ev('Salvadoran gang crackdown', '萨尔瓦多打击帮派行动', 'evt.reform', 2022, '', [(SLV, 'party', '')],
   'The state of exception declared on 27 March 2022 after a wave of killings, renewed since, with some 80,000 people imprisoned.', '一波杀戮后于2022年3月27日'
   '宣布之紧急状态，此后持续延长，约八万人被关押。', SS, wikidata='Q111653302')
ev('2024 Salvadoran general election', '2024年萨尔瓦多大选', 'evt.election', 2024, 2024, [(SLV, 'party', '')],
   'Bukele, re-elected on 4 February 2024 under the court ruling of 2021 despite the constitutional bar, took office again on 1 June 2024.', '布克尔依2021年'
   '法院裁决，不顾宪法限制，于2024年2月4日连任，6月1日再度就职。', SS)
# Nicaragua
ev('Secession of Nicaragua from the federation', '尼加拉瓜脱离联邦', 'evt.independence', 1838, 1838, [(NIC, 'party', ST_), (FED, 'affected', '')],
   'The Nicaraguan constituent assembly declared the state separate from the federation on 30 April 1838 (promulgated 2 May), the first to leave.',
   '尼加拉瓜制宪会议于1838年4月30日宣布本州脱离联邦（5月2日颁布），为首个退出者。', SN)
ev('Nicaraguan civil war of 1854–1855', '1854—1855年尼加拉瓜内战', 'evt.civil_war', 1854, 1855, [(NIC, 'party', '')],
   'The Democrats of León under Castellón rose against Fruto Chamorro\'s Legitimist government at Granada (May 1854) and hired William Walker\'s '
   'filibusters (1855).', '卡斯特利翁领导之莱昂民主派起兵反对弗鲁托·查莫罗之格拉纳达正统派政府（1854年5月），并雇用威廉·沃克之冒险者（1855年）。', SN)
ev('Filibuster War', '冒险者战争', 'evt.war', 1855, 1857, [(NIC, 'party', PH_), (SLV, 'party', ''), (GTM, 'party', ''), (HND, 'party', ''), (CRI, 'party', '')],
   'William Walker took Granada (13 October 1855), made himself president (12 July 1856) and was beaten by the armies of Costa Rica, Guatemala, El '
   'Salvador, Honduras and the Nicaraguan factions, surrendering at Rivas (1 May 1857).', '威廉·沃克攻占格拉纳达（1855年10月13日），自立为总统（1856年7月12日），'
   '为哥斯达黎加、危地马拉、萨尔瓦多、洪都拉斯之军与尼加拉瓜各派击败，于里瓦斯投降（1857年5月1日）。', SN, wikidata='Q5027839')
ev('Treaty of Managua', '马那瓜条约', 'evt.treaty', 1860, 1860, [(NIC, 'party', ''), (GBR, 'party', '')],
   'Britain recognised Nicaraguan sovereignty over the Mosquito Coast (28 January 1860), with an autonomous reserve for the Miskito.', '英国承认尼加拉瓜对莫斯基托'
   '海岸之主权（1860年1月28日），为米斯基托人设自治保留地。', SN, wikidata='Q7837136')
ev('Liberal Revolution of 1893 in Nicaragua', '1893年尼加拉瓜自由派革命', 'evt.revolution', 1893, 1893, [(NIC, 'party', PH_)],
   'The Liberals of León rose against Sacasa\'s Conservatives (April–July 1893); José Santos Zelaya became president of the junta (July 1893).',
   '莱昂自由派起兵反对萨卡萨之保守派（1893年4—7月）；何塞·桑托斯·塞拉亚任执政委员会主席（1893年7月）。', SN)
ev('Incorporation of the Mosquito Reserve', '并入米斯基托保留地', 'evt.annexation', 1894, 1894, [(NIC, 'party', '')],
   'Nicaraguan troops occupied Bluefields (February 1894); after a brief United States landing the Miskito convention accepted incorporation (20 November '
   '1894), the reserve having been declared abolished on 7 August 1894.', '尼加拉瓜军占领布卢菲尔兹（1894年2月）；美军短暂登陆后，米斯基托大会接受并入（1894年11月20日），'
   '保留地已于1894年8月7日宣布废除。', SN)
ev('Fall of José Santos Zelaya', '何塞·桑托斯·塞拉亚倒台', 'evt.revolt', 1909, 1909, [(NIC, 'party', PH_), (USA, 'party', '')],
   'Estrada\'s rising at Bluefields (October 1909), the execution of two Americans and the Knox Note forced Zelaya to resign (21 December 1909).',
   '埃斯特拉达于布卢菲尔兹起事（1909年10月）、处决两名美国人与《诺克斯照会》迫使塞拉亚辞职（1909年12月21日）。', SN)
ev('United States occupation of Nicaragua', '美国占领尼加拉瓜', 'evt.invasion', 1912, 1933, [(NIC, 'party', PH_), (USA, 'party', '')],
   'The Marines landed during Mena\'s rising (August 1912), kept a legation guard at Managua to 1925 and returned in force from December 1926 against '
   'the Liberals and Sandino until 2 January 1933.', '海军陆战队于梅纳起事期间登陆（1912年8月），在马那瓜驻使馆卫队至1925年，1926年12月起大举重返，对付自由派与桑地诺，'
   '至1933年1月2日。', SN, wikidata='Q2304042')
ev('Bryan–Chamorro Treaty', '布赖恩—查莫罗条约', 'evt.treaty', 1914, 1914, [(NIC, 'party', ''), (USA, 'party', '')],
   'For three million dollars Nicaragua gave the United States the perpetual right to a canal route and a 99-year lease of the Corn Islands (signed 5 '
   'August 1914, in force 1916; abrogated 1970).', '尼加拉瓜以三百万美元给予美国开凿运河之永久权利与玉米岛九十九年租约（1914年8月5日签署，1916年生效；1970年废止）。',
   SN, wikidata='Q2983294')
ev('Nicaraguan Civil War (1926–1927)', '尼加拉瓜内战（1926—1927年）', 'evt.civil_war', 1926, 1927, [(NIC, 'party', PH_)],
   'The Constitutionalist War of the Liberals against Chamorro\'s coup and Díaz\'s government, ended by the Pact of Espino Negro under United States '
   'mediation.', '自由派反对查莫罗政变与迪亚斯政府之护宪战争，以美国斡旋之《埃斯皮诺内格罗协定》告终。', SN, wikidata='Q1553256')
ev('Pact of Espino Negro', '埃斯皮诺内格罗协定', 'evt.treaty', 1927, 1927, [(NIC, 'party', ''), (USA, 'party', '')],
   'Moncada\'s Liberals agreed with Henry Stimson to disarm in exchange for elections supervised by the United States (4 May 1927); Sandino refused.',
   '蒙卡达之自由派与亨利·史汀生约定解除武装，以换取美国监督之选举（1927年5月4日）；桑地诺拒绝。', SN, wikidata='Q7123120')
ev('Inauguration of Juan Bautista Sacasa', '胡安·包蒂斯塔·萨卡萨就职', 'evt.election', 1933, 1933, [(NIC, 'party', PH_)],
   'Sacasa, elected in November 1932 under United States supervision, took office on 1 January 1933; the last Marines left the next day, leaving the '
   'National Guard under Somoza García.', '萨卡萨于1932年11月在美国监督下当选，1933年1月1日就职；最后一批海军陆战队次日撤离，留下索摩查·加西亚统领之国民警卫队。', SN)
ev('Assassination of Augusto César Sandino', '奥古斯托·塞萨尔·桑地诺遇害', 'evt.assassination', 1934, 1934, [(NIC, 'party', '')],
   'Sandino was seized after a dinner with President Sacasa and shot by the National Guard on Somoza\'s order (21 February 1934).', '桑地诺与萨卡萨总统晚宴后被捕，'
   '依索摩查之令为国民警卫队枪杀（1934年2月21日）。', SN)
ev('Somoza\'s seizure of power in 1936', '1936年索摩查夺权', 'evt.coup', 1936, 1936, [(NIC, 'party', PH_)],
   'The National Guard forced President Sacasa to resign (6 June 1936); Somoza García was elected in December and took office on 1 January 1937.',
   '国民警卫队迫使萨卡萨总统辞职（1936年6月6日）；索摩查·加西亚于12月当选，1937年1月1日就职。', SN)
ev('Assassination of Anastasio Somoza García', '阿纳斯塔西奥·索摩查·加西亚遇刺', 'evt.assassination', 1956, 1956, [(NIC, 'party', PH_)],
   'The poet Rigoberto López Pérez shot Somoza at a party in León (21 September 1956); he died in the Canal Zone on 29 September.', '诗人里戈韦托·洛佩斯·佩雷斯'
   '于莱昂一聚会上枪击索摩查（1956年9月21日）；其于9月29日死于运河区。', SN)
ev('1967 Nicaraguan general election', '1967年尼加拉瓜大选', 'evt.election', 1967, 1967, [(NIC, 'party', PH_)],
   'Anastasio Somoza Debayle won the election of 5 February 1967, after the massacre of opposition marchers in Managua (22 January 1967).', '阿纳斯塔西奥·'
   '索摩查·德瓦伊莱赢得1967年2月5日选举，此前反对派游行者于马那瓜遭屠杀（1967年1月22日）。', SN, wikidata='Q17082138')
ev('1972 Nicaragua earthquake', '1972年尼加拉瓜地震', 'evt.natural_disaster', 1972, 1972, [(NIC, 'affected', '')],
   'The earthquake of 23 December 1972 destroyed central Managua and killed about 10,000 people; the diversion of the aid discredited Somoza.', '1972年12月23日'
   '地震摧毁马那瓜市中心，约一万人死亡；援助被挪用使索摩查声名扫地。', SN, wikidata='Q924446')
ev('Nicaraguan Revolution', '尼加拉瓜革命', 'evt.revolution', 1978, 1979, [(NIC, 'party', PH_)],
   'After Pedro Joaquín Chamorro\'s murder (10 January 1978) the FSLN-led insurrection drove Somoza out; the Sandinistas entered Managua on 19 July 1979.',
   '佩德罗·华金·查莫罗遇害（1978年1月10日）后，桑地诺民族解放阵线领导之起义逐走索摩查；桑地诺分子于1979年7月19日进入马那瓜。', SN, wikidata='Q1463516')
ev('Contra War', '反政府武装战争', 'evt.civil_war', 1981, 1990, [(NIC, 'party', ''), (USA, 'party', '')],
   'The war of the Contras, armed and financed by the United States from Honduras and Costa Rica, against the Sandinista government, with some 30,000 '
   'dead, ended by the Esquipulas process and the election of 1990.', '美国自洪都拉斯与哥斯达黎加武装并资助之反政府武装对桑地诺政府之战，约三万人死亡，以埃斯基普拉斯进程与'
   '1990年选举告终。', SN)
ev('1990 Nicaraguan general election', '1990年尼加拉瓜大选', 'evt.election', 1990, 1990, [(NIC, 'party', PH_)],
   'Violeta Chamorro of the UNO coalition beat Ortega on 25 February 1990; the Sandinistas handed over power on 25 April.', '全国反对派联盟之比奥莱塔·查莫罗于'
   '1990年2月25日击败奥尔特加；桑地诺分子于4月25日移交权力。', SN, wikidata='Q7024485')
ev('2006 Nicaraguan general election', '2006年尼加拉瓜大选', 'evt.election', 2006, 2006, [(NIC, 'party', '')],
   'Ortega won with 38% on 5 November 2006 under the threshold lowered by his pact with Alemán, and took office on 10 January 2007.', '奥尔特加依其与阿莱曼之'
   '协定降低之门槛，于2006年11月5日以38%得票胜选，2007年1月10日就职。', SN, wikidata='Q3586482')
ev('2016 Nicaraguan general election', '2016年尼加拉瓜大选', 'evt.election', 2016, 2016, [(NIC, 'party', '')],
   'Ortega, with Rosario Murillo as running mate, was re-elected on 6 November 2016 after the courts had stripped the main opposition of its party.',
   '奥尔特加以罗萨里奥·穆里略为竞选搭档，在法院剥夺主要反对派政党资格后于2016年11月6日连任。', SN, wikidata='Q22092112')
ev('Protests against Daniel Ortega', '反对丹尼尔·奥尔特加之抗议', 'evt.revolt', 2018, 2018, [(NIC, 'party', '')],
   'The protests that began over the social-security reform (18 April 2018) were crushed by the police and paramilitaries, with some 300 dead.',
   '因社会保障改革而起之抗议（2018年4月18日起）为警察与准军事组织镇压，约三百人死亡。', SN, wikidata='Q54866508')
ev('2021 Nicaraguan general election', '2021年尼加拉瓜大选', 'evt.election', 2021, 2021, [(NIC, 'party', '')],
   'Ortega and Murillo were re-elected on 7 November 2021 after seven opposition candidates had been arrested.', '七名反对派候选人被捕后，奥尔特加与穆里略于'
   '2021年11月7日连任。', SN, wikidata='Q104815252')
ev('Nicaraguan constitutional reform of 2025', '2025年尼加拉瓜修宪', 'evt.constitution', 2025, 2025, [(NIC, 'party', '')],
   'The reform approved in January 2025 created the co-presidency of Ortega and Murillo, a six-year term and the co-presidents\' coordination of the other '
   'branches.', '2025年1月通过之修宪设立奥尔特加与穆里略之联合总统制，任期六年，并由联合总统协调其他权力部门。', SN)

# ------------------------------------------------------------------ 9. relations
for a, b, typ, s, e, cert, src, nen, nzh in [
        (SLV, GRC, 'member_of', 1896, '', CT, SS, 'member state of the Greater Republic, 1896–1898 (S360 D6 a)', '中美洲大共和国成员国，1896—1898年（S360 D6 a）'),
        (NIC, GRC, 'member_of', 1896, '', CT, SN, 'member state of the Greater Republic, 1896–1898 (S360 D6 a)', '中美洲大共和国成员国，1896—1898年（S360 D6 a）')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. administrations (W10; D10 a, D11 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Mosquito Reserve (1861–1894)', name_zh='米斯基托保留地（1861—1894年）', type='protectorate', start=1861, end=1894, admin_polity_ids=NIC,
    native_polity_id=MSQ, present_day_codes='NIC', source=X2(W, NIW, WSN),
    note_en='W10 (S361; D10 a): under the Treaty of Managua (28 January 1860) the Miskito kept an autonomous reserve on the coast under Nicaraguan '
            'sovereignty, constituted by the Municipal Constitution of 12–13 September 1861 at Bluefields, with hereditary chiefs (George IV, '
            'William Henry Clarence, George V, Jonathan Charles Frederick, Robert Henry Clarence) and vice-presidents of the Executive Council; the '
            'Austrian emperor\'s award (1881) upheld its autonomy; Nicaragua occupied Bluefields (12 February 1894) and abolished the reserve (7 August '
            '1894; ratified 28 February 1895). The Mosquito Kingdom (P02456) ended in 1844 under the protection-treaty reading (S358 D19 a).',
    note_zh='W10（S361；D10 a）：依《马那瓜条约》（1860年1月28日），米斯基托人于海岸保有尼加拉瓜主权下之自治保留地，依1861年9月12—13日于布卢菲尔兹颁布之《市政宪章》设立，'
            '设世袭首领（乔治四世、威廉·亨利·克拉伦斯、乔治五世、乔纳森·查尔斯·弗雷德里克、罗伯特·亨利·克拉伦斯）与执行委员会副主席；奥地利皇帝之仲裁（1881年）维持其自治；'
            '尼加拉瓜占领布卢菲尔兹（1894年2月12日）并废除保留地（1894年8月7日；1895年2月28日批准）。米斯基托王国（P02456）依保护条约解读止于1844年（S358 D19 a）。')
ADM(name_en='United States occupation of Nicaragua (1926–1933)', name_zh='美国占领尼加拉瓜（1926—1933年）', type='military_occupation', start=1926, end=1933,
    admin_polity_ids=USA, present_day_codes='NIC', source=X2(W, NIW, WSN), wikidata='Q2304042',
    note_en='W10 (S361; D11 a): the Marines\' second intervention, from the landing at Puerto Cabezas (23 December 1926, WorldStatesmen) to the '
            'withdrawal (2–3 January 1933), with up to some 5,000 men garrisoning the towns, officering the National Guard, fighting Sandino in the '
            'Segovias and supervising the elections of 1928–1932; the Nicaraguan governments continued, so no gap (I2 v1.22 T2, S62). The landing of '
            '1912 and the legation guard at Managua (January 1913 – August 1925) and the Corn Islands lease of the Bryan–Chamorro Treaty (1914–1971, '
            'never taken up) are noted here.',
    note_zh='W10（S361；D11 a）：海军陆战队之第二次干预，自卡贝萨斯港登陆（1926年12月23日，WorldStatesmen）至撤离（1933年1月2—3日），最多约五千人驻守诸城镇，为国民警卫队'
            '军官，在塞哥维亚山区与桑地诺作战，并监督1928—1932年选举；尼加拉瓜政府延续，故无中断（I2 v1.22 T2，S62）。1912年之登陆与马那瓜使馆卫队（1913年1月—1925年8月）'
            '以及《布赖恩—查莫罗条约》之玉米岛租约（1914—1971年，从未使用）附记于此。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S356)
for pid_, name, rel_, q, nen, nzh in [
        (SLV, 'Republic of El Salvador', 'same', 'Q792', 'Layers 1840–1978 and 1992–2024 (21.7; none for 1979–1991) (date_check: start −1; the gap of '
         '1896–1898 is not in Cliopatria)', '图层1840—1978年与1992—2024年（21.7；1979—1991年无）（date_check：起始−1；1896—1898年之中断Cliopatria未见）'),
        (NIC, 'Republic of Nicaragua', 'same', 'Q811', 'Layers 1840–2024 (111.7–132.6: without the Mosquito Coast in 1846–1859 and 1861–1894) '
         '(date_check: start +2; the gap of 1896–1898 is not in Cliopatria)', '图层1840—2024年（111.7—132.6：1846—1859年与1861—1894年不含莫斯基托海岸）'
         '（date_check：起始+2；1896—1898年之中断Cliopatria未见）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on the enwiki pages (imageinfo checked)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (SLV, 1841, 1865, 'Flag of El Salvador (1822–1865).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'Arce\'s blue-white-blue triband (20 February '
         '1822), "used ... until 1865" (enwiki)', '阿尔塞之蓝白蓝三色旗（1822年2月20日），“沿用至1865年”（英文维基）'),
        (SLV, 1865, 1869, 'Flag of El Salvador (June 1865).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'The striped "conservative flag" of Dueñas '
         '(decree of 14 February, approved 28 April 1865), with eleven stars from June 1865', '杜埃尼亚斯之条纹“保守派国旗”（1865年2月14日法令，4月28日批准），1865年6月起'
         '饰十一星'),
        (SLV, 1869, 1873, 'Flag of El Salvador (1869–1873).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'Twelve stars (Ahuachapán, 1869)', '十二星'
         '（阿瓦查潘，1869年）'),
        (SLV, 1873, 1875, 'Flag of El Salvador (1873–1875).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'Thirteen stars (Cabañas, 1873)', '十三星'
         '（卡瓦尼亚斯，1873年）'),
        (SLV, 1875, 1896, 'Flag of El Salvador (1875–1912).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'Fourteen stars (Morazán, 1875)', '十四星'
         '（莫拉桑，1875年）'),
        (SLV, 1898, 1912, 'Flag of El Salvador (1875–1912).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'The flag of 1875 after the union', '联合解体后之1875年国旗'),
        (SLV, 1912, 1916, 'Flag of El Salvador (1912–1916).svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'The triband adopted on 17 May 1912, first hoisted on '
         '15 September 1912', '1912年5月17日采用、1912年9月15日首次升起之三色旗'),
        (SLV, 1916, '', 'Flag of El Salvador.svg', 'Flag of El Salvador', '萨尔瓦多国旗', CT, 'Adopted on 24 March 1916 (Law of National Symbols, 1972); not flown '
         'in the Federation, 15 September 1921 – 29 January 1922', '1916年3月24日采用（1972年《国家象征法》）；联邦期间（1921年9月15日—1922年1月29日）未使用'),
        (NIC, 1838, 1858, 'Flag of Nicaragua (1839-1858).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', PB, 'The state flag after the federation (the Commons file '
         'dates it 1839–1858; enwiki says the federal flag was kept until 1854 and a yellow-white-scarlet tricolour followed)', '脱离联邦后之州旗（Commons文件标为'
         '1839—1858年；英文维基称联邦旗沿用至1854年，其后为黄白猩红三色旗）'),
        (NIC, 1858, 1889, 'Flag of Nicaragua (1858-1889 and 1893-1896).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', PB, 'The flag of the Conservative republic '
         '(Commons file)', '保守派共和国之国旗（Commons文件）'),
        (NIC, 1889, 1893, 'Flag of Nicaragua (1889–1893).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', PB, 'The flag of 1889 (Commons file)', '1889年国旗（Commons文件）'),
        (NIC, 1893, 1896, 'Flag of Nicaragua (1858-1889 and 1893-1896).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', PB, 'The flag of 1858 restored (Commons '
         'file)', '恢复之1858年国旗（Commons文件）'),
        (NIC, 1898, 1908, 'Flag of Nicaragua (1896–1908).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', PB, 'The blue-white flag of the union kept after it (Commons '
         'file)', '联合解体后沿用之联合时期蓝白旗（Commons文件）'),
        (NIC, 1908, 1971, 'Flag of Nicaragua (1908–1971).svg', 'Flag of Nicaragua', '尼加拉瓜国旗', CT, 'The United Provinces\' flag readopted on 11 September 1908 '
         '(enwiki)', '1908年9月11日重新采用之联合省旗（英文维基）'),
        (NIC, 1971, '', 'Flag of Nicaragua.svg', 'Flag of Nicaragua', '尼加拉瓜国旗', CT, 'Made official on 27 August 1971 (enwiki); the FSLN flag added to '
         'the national symbols in January 2025', '1971年8月27日正式确定（英文维基）；2025年1月桑地诺民族解放阵线旗列入国家象征')]:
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
ELECT = g('B', 'Competitive elections.', '竞争性选举。')
RT = {
  SLV: [CC(g('C', 'Indigo exports.', '靛蓝出口。'), g('D', 'Beaten by Guatemala, 1851 and 1863.', '1851年与1863年败于危地马拉。'), OR,
           g('D', 'No roads or railways.', '无公路与铁路。'), COUPS, OR),
        CC(g('B', 'Coffee boom.', '咖啡繁荣。'), g('C', 'Held off Barrios, 1885.', '1885年挡住巴里奥斯。'), g('C', 'Liberal schools.', '自由派学校。'),
           g('C', 'Railway and telegraph.', '铁路与电报。'), g('C', 'Liberal constitutions; coups.', '自由派宪法；政变。'),
           g('D', 'Communal lands abolished.', '废除公社土地。')),
        CC(g('B', 'Coffee prosperity.', '咖啡繁荣。'), SMALL, OR, g('C', 'Railways to the ports.', '通往港口之铁路。'), g('C', 'Orderly successions.', '有序继任。'),
           g('D', 'Landless peasants.', '无地农民。')),
        CC(g('B', 'Coffee export economy.', '咖啡出口经济。'), SMALL, OR, OR, g('D', 'Family dynasty; managed elections.', '家族王朝；受操控之选举。'),
           g('D', 'Landless peasants.', '无地农民。')),
        CC(g('D', 'Coffee price collapse.', '咖啡价格崩溃。'), SMALL, OR, OR, ELECT, OR),
        CC(g('C', 'Central bank, 1934.', '1934年中央银行。'), SMALL, OR, OR, DICT, g('D', 'La Matanza, 1932.', '1932年大屠杀。')),
        CC(OR, SMALL, OR, OR, MILR, OR),
        CC(g('C', 'Cotton and coffee growth.', '棉花与咖啡增长。'), SMALL, OR, OR, MILR, g('C', 'Social security begun.', '开始社会保障。')),
        CC(g('B', 'Industry in the Common Market.', '共同市场中之工业。'), g('C', 'Won the Football War\'s battles.', '足球战争中战场获胜。'), OR, OR, MILR,
           g('D', 'Repression; land hunger.', '镇压；土地饥渴。')),
        CC(g('D', 'War and capital flight.', '战争与资本外逃。'), g('C', 'Army fighting the FMLN.', '军队与民族解放阵线作战。'), OR, OR, MILR,
           g('D', 'Death squads; El Mozote.', '敢死队；埃尔莫索特。')),
        CC(g('D', 'War economy.', '战时经济。'), g('C', 'US-trained army.', '美国训练之军队。'), OR, OR, g('C', 'Provisional; new constitution.', '临时；新宪法。'),
           g('D', 'Death squads.', '敢死队。')),
        CC(g('D', 'War and earthquake.', '战争与地震。'), g('C', 'Large counter-insurgency army.', '大规模反游击军队。'), OR, OR,
           g('C', 'Elected amid war.', '战争中之民选政府。'), g('D', 'Killings of civilians.', '平民遭杀害。')),
        CC(g('C', 'Remittances; dollarisation.', '侨汇；美元化。'), SMALL, OR, OR, ELECT, g('D', 'Gang violence; emigration.', '帮派暴力；移民潮。')),
        CC(OR, SMALL, OR, OR, g('C', 'Popular president testing limits.', '试探限度之高人气总统。'), g('C', 'Pandemic measures.', '疫情措施。')),
        CC(g('C', 'Bitcoin experiment; IMF deal.', '比特币试验；与国际货币基金组织协议。'), SMALL, OR, g('C', 'Digital currency push.', '推行数字货币。'),
           g('D', 'Courts captured; re-election.', '控制法院；连任。'), g('C', 'Homicides fall; mass detention.', '凶杀率下降；大规模关押。'))],
  NIC: [CC(g('D', 'Poor cattle economy.', '贫困之牧业经济。'), g('D', 'Invaded by Malespín.', '遭马莱斯平入侵。'), OR, g('D', 'No roads.', '无公路。'), COUPS, OR),
        CC(g('D', 'War devastation.', '战争破坏。'), g('D', 'Filibuster war.', '冒险者战争。'), OR, OR, g('D', 'Usurper and rival governments.', '篡位者与对立政府。'),
           g('D', 'Slavery decreed by Walker.', '沃克下令恢复奴隶制。')),
        CC(g('C', 'Coffee begins.', '咖啡起步。'), SMALL, OR, g('C', 'First railway.', '首条铁路。'), g('B', 'Stable Conservative presidents.', '稳定之保守派总统。'), OR),
        CC(OR, g('C', 'Took the Mosquitia.', '收复莫斯基蒂亚。'), OR, OR, DICT, g('C', 'Church and state separated.', '政教分离。')),
        CC(g('C', 'Coffee and railways.', '咖啡与铁路。'), g('B', 'Beat Honduras, 1907.', '1907年击败洪都拉斯。'), OR, g('C', 'Railways extended.', '铁路延伸。'),
           DICT, OR),
        CC(g('D', 'Debt and receivership.', '债务与接管。'), g('D', 'Civil war.', '内战。'), OR, OR, COUPS, OR),
        CC(g('D', 'Finances under US control.', '财政受美国控制。'), g('D', 'Marines\' protectorate.', '海军陆战队之保护。'), OR, OR,
           g('C', 'Conservative presidents under US supervision.', '美国监管下之保守派总统。'), OR),
        CC(g('D', 'Depression; war.', '萧条；战争。'), g('D', 'Occupied; Sandino\'s war.', '被占领；桑地诺之战。'), OR, OR,
           g('C', 'US-supervised elections.', '美国监督之选举。'), OR),
        CC(g('D', 'Depression.', '萧条。'), g('C', 'National Guard formed.', '组建国民警卫队。'), OR, OR, g('C', 'Elected; Guard ascendant.', '民选；警卫队坐大。'), OR),
        CC(g('C', 'Cotton and coffee; Somoza estates.', '棉花与咖啡；索摩查庄园。'), g('C', 'National Guard.', '国民警卫队。'), OR, OR, DICT,
           g('D', 'Repression.', '镇压。')),
        CC(g('B', 'Common Market growth.', '共同市场增长。'), g('C', 'National Guard.', '国民警卫队。'), OR, OR, DICT, OR),
        CC(g('C', 'Earthquake; aid diverted.', '地震；援助被挪用。'), g('D', 'Guard lost to the insurrection.', '警卫队败于起义。'), OR, OR, DICT,
           g('D', 'Repression and massacres.', '镇压与屠杀。')),
        CC(g('D', 'Confiscations; war economy.', '没收；战时经济。'), g('B', 'Large Sandinista army.', '庞大之桑地诺军队。'), g('B', 'Literacy crusade.', '扫盲运动。'),
           OR, g('C', 'Revolutionary junta.', '革命执政委员会。'), g('B', 'Literacy and health campaigns.', '扫盲与卫生运动。')),
        CC(g('D', 'Hyperinflation; embargo.', '恶性通胀；禁运。'), g('B', 'Held off the Contras.', '挡住反政府武装。'), OR, OR,
           g('C', 'Dominant party; elections.', '主导政党；选举。'), g('C', 'War and conscription.', '战争与征兵。')),
        CC(g('D', 'Second-poorest in the Americas.', '美洲第二贫穷。'), SMALL, OR, OR, ELECT, g('D', 'Poverty; Mitch.', '贫困；米奇。')),
        CC(g('C', 'Growth with Venezuelan aid.', '委内瑞拉援助下之增长。'), SMALL, OR, OR, g('C', 'Elections bent by pacts and courts.', '受协定与法院扭曲之选举。'), OR),
        CC(g('D', 'Recession after 2018; sanctions.', '2018年后衰退；制裁。'), SMALL, g('D', 'Universities and NGOs closed.', '大学与非政府组织被关闭。'), OR,
           DICT, g('D', 'Repression; exile of opponents.', '镇压；反对者流亡。'))]}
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

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert AD == ['A0910', 'A0911'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S361: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
