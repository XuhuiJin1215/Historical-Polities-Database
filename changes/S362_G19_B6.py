"""S362 — S3-G19-B6: Costa Rica (the First Republic P01002 and the Second Republic P01140) and Panama (P01052) re-phased and their ruler lists
checked; the State of the Isthmus (1840–1841) and the Bayano maroons (c. 1552–1558) added from their tests; the Guna General Congress and the later
maroon bands recorded; Castilla de Oro, Scottish New Caledonia, the Providence Island colony, Bermuda, the Panama Canal Zone and the United States
invasion of 1989–1990 as administrations (W10); the G19 close.
Standards v1.66 (S51: a declaration of independence starts a polity; v1.9: one republic through its constitutions and coups; S53: the Second
Republic of Costa Rica from the Founding Junta; I2 v1.22 T2 and S62: no gap for the United States' intervention right in Panama; I3 and the v1.57
note; the S147 R3 a reading and the S345 R3 a maroon note; the S322 R5 a note; the S328 labels; A.3 roles; the S360 D7 and D8 rules for rival
governments and juntas; the S361 D8 reading of effective rulers behind presidents).
Every ruler row checked against the English Wikipedia ("List of presidents of Costa Rica", "List of presidents of Panama" (→ "President of Panama"))
and an independent list: WorldStatesmen "Costa Rica" (Costa_Rica.html) and "Panama" (Panama.htm: Panama, the State of the Isthmus, the Canal Zone,
the Guna general caciques), read 2026-12-01; offices after June 2026 checked by web search (Fernández and Mulino in office in November 2026).
PROPOSED 2026-12-01 (S362). Report notes/sessions/2026-12-01-S362-G19-B6.md. Templates: changes/S361_G19_B5.py, changes/S360_G19_B4.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The First Republic of Costa Rica (1838–1948): 'a' ten phases by government type (Carrillo 1838–1842 and Guardia 1870–1882 gov.personalist,
     Tinoco 1917–1919 gov.personalist; the rest gov.rep.presidential) | 'b' seven phases (1842–1849 joined to Mora's decade, 1882–1890 to the
     liberal republic, 1917–1919 kept; −3 phases).
  D2 The Second Republic (1948–): 'a' five phases: the Founding Junta 1948–1949 (gov.provisional), the developmental state 1949–1982, the two-party
     republic 1982–2014, the PAC governments 2014–2022, Chaves and Fernández since 2022 | 'b' three phases (the junta, 1949–1982, 1982–; −2 phases).
  D3 Panama: 'a' ten phases by government type (the Provisional Government Junta 1903–1904 gov.provisional; the National Guard's regime 1968–1989
     gov.military in three phases: Torrijos to 1978, the opening to 1983, Noriega) | 'b' Torrijos 1968–1981 gov.personalist and Noriega
     1983–1989 gov.personalist (no phase change).
  D4 Panama's commanders: 'a' Torrijos, Paredes and Noriega as effective rulers (Commander of the National Guard, new title; the legacy head-of-state
     rows changed), Flores Aguilar added (1981–1982, WorldStatesmen) | 'b' the three legacy rows deleted, no commander rows (−4 rows).
  D5 Juntas: 'a' the chairs only: Arango as Chairman of the Provisional Government Junta (1903–1904) and Pinilla as President of the Provisional Junta
     (1968–1969); the legacy rows of the other members (Arias, Boyd, Espinosa 1903; Urrutia 1968–1969) deleted (A.3; S360 D8 a) | 'b' the four
     member rows kept as head-of-state rows (+4 rows).
  D6 Rival governments of a month or more (the S360 D7 rule): 'a' disputed rows for Jeptha Duncan (15 February – 15 June 1945, "acting, in
     dissidence") and Eric Arturo Delvalle (26 February 1988 – 1 September 1989, recognised by the United States) | 'b' neither (−2 rows).
  D7 The State of the Isthmus (18 November 1840 – 31 December 1841): 'a' added as a polity (I3: thirteen months; the constitution of 1841 "libre,
     independiente y soberano", reunion only with a federal New Granada) | 'b' recorded i1 under the S322 R5 a note, as the State of Quito (X1541).
  D8 The Bayano maroons: 'a' added for King Bayano's years (c. 1552–1558, tier B), ended by his capture; the later maroon bands of the Bayano,
     Cerro de Cabra and Portobelo (c. 1560–1582) recorded i4 with Felipillo's palenque | 'b' the polity continued to the peace of Santa Cruz la Real
     (1582) as a second phase (+1 phase, one record narrower).
  D9 The Guna General Congress (1880–1908/1919): 'a' recorded i1: its general caciques held Colombia's commission for the Tulenega comarca (1870)
     and dealt with the presidents at Bogotá | 'b' added 1880–1908 (+1 polity).
  D10 Administrations: 'a' Castilla de Oro and Tierra Firme (1510–1717), Scottish New Caledonia (1698–1700), the Providence Island colony
      (1630–1641), English and British Bermuda (1612–, new code BMU) and the Panama Canal Zone (1904–1979, leased territory) | 'b' Bermuda and
      Providence left to G20 and the Caribbean lists (−2 rows).
  D11 The United States invasion of Panama (20 December 1989 – 31 January 1990): 'a' a military occupation counted to nobody, no gap (S62; as
      A0911) | 'b' no administration row.
Run from the repo root:  python changes/S362_G19_B6.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S362')
DATE = '2026-12-01'
W = 'enwiki'
CR1, CR2, PAN = 'P01002', 'P01140', 'P01052'
OLD = (CR1, CR2, PAN)
FED, COL, GBR, USA, ENG, CWE, CAS, SCO, NIC = 'P00963', 'P01045', 'P00859', 'P00895', 'P00487', 'P01429', 'P00579', 'P00341', 'P00986'
TAG = ('S3-G19-B6 (S362): ', 'S3-G19-B6（S362）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.central_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    CRW=('enwiki_costa_rica_g19b6', 'English Wikipedia, "List of presidents of Costa Rica", "Costa Rica", "First Costa Rican Republic", "Free State of '
         'Costa Rica", "History of Costa Rica", "Demographics of Costa Rica", "1864 Costa Rican census", "Flag of Costa Rica", "Costa Rican Civil War" '
         'and the event articles named in the script (built-in browser, through the API, S362)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Costa_Rica',
         'The heads of state 1824–1848 by years (Carrillo "1838–1842 ... Second term. Deposed in a coup d\'état"; Morazán "April–September 1842 ... '
         'executed on 15 September 1842"; Pinto "September 1842 ... quickly resigned"; Oreamuno "November–December 1844"); the presidents from Castro Madriz '
         '"31 August 1848" with day dates (Mora Porras 26 November 1849 – 14 August 1859; Guardia "Provisional 1870–1872"; Herrera "Appointed by Guardia"; '
         'Lizano "Acting president" 6–20 July 1882; Soto with "Carlos Durán Cartín ... acting president 1889–1890"; Tinoco 27 January 1917 – 13 August 1919; '
         'Quirós 13 August – 2 September 1919; León Herrera 20 April – 8 May 1948; Figueres 8 May 1948 – 8 November 1949 "De facto"; Fernández Delgado '
         '"8 May 2026 – Incumbent"); the censuses of 1864 (120,499) to 2022 (5,044,197); the First Republic "between the proclamation of the Republic of '
         'Costa Rica ... 31 August 1848 and the Costa Rican Civil War of 1948"; the flag "officially adopted on 29 September 1848", the state variant '
         'updated "in 1906, 1964, and 1998", the 1840–42 version with the stripes "white-blue-white".'),
    PAW=('enwiki_panama_g19b6', 'English Wikipedia, "List of presidents of Panama" (→ "President of Panama"), "Panama", "Tomás de Herrera", "State of '
         'Panama", "Demographics of Panama", "Flag of Panama", "Panama Canal Zone", "United States invasion of Panama", "Guna Yala", "Guna people", '
         '"San Blas Rebellion" and the event articles named in the script (built-in browser, through the API, S362)',
         'https://en.wikipedia.org/wiki/President_of_Panama',
         'Tomás de Herrera "Superior Chief of State" 18 November 1840 – 8 June 1841 and "President" to 31 December 1841; Brid 3–4 November 1903; the junta '
         'of Arango, Arias, Boyd and Espinosa (9 November – 7 December 1903); the presidents and acting presidents with day dates (Obaldía 24 June – 27 '
         'December 1907; Mendoza, Boyd, Pablo Arosemena acting 1910–1912; Urriola, Díaz, Lefevre acting; Alfaro 16 January 1931; Jiménez "Provisional '
         'president" 15 June 1945; Chiari 20–24 November 1949; Pinilla "Chairman of the Provisional Junta ... Ruled jointly with Bolívar Urrutia Parrilla"; '
         'Lakas "Chairman of the Provisional Junta from 1969 to 1972"; Delvalle and Solís Palma "Acting president"; Rodríguez "Deposed in the US invasion"; '
         'Mulino "1 July 2024 – Incumbent"); the military rulers ("Omar Torrijos ... Styled as Maximum Leader of the Panamanian Revolution"; Paredes 3 '
         'March 1982 – 12 August 1983; Noriega 12 August 1983 – 20 December 1989); the censuses of 1911 (336,742) to 2023 (4,064,780); the flag made by '
         'María de la Ossa de Amador, at first with "the upper left quadrant ... blue", adopted by "ley 48 de 1925"; Guna Yala: "By the Colombian Act of '
         'June 4, 1870 Tulenega Shire was created ... The head of regional government was generally a commissioner appointed by the central government"; '
         'the "Republic of Tule ... for a few days" (1925).'),
    WSC=('worldstatesmen_costa_rica_g19b6', 'WorldStatesmen, "Costa Rica" (Costa_Rica.html: the chronology, the governors, the supreme chiefs and the '
         'presidents, Talamanca), read 2026-12-01 (S362)', 'https://www.worldstatesmen.org/Costa_Rica.html',
         '"15 Nov 1838 State of Costa Rica"; "10 Apr 1844 Free State of Costa Rica"; "31 Aug 1848 Republic of Costa Rica"; the supreme chiefs and '
         'presidents with day dates (Carrillo "27 May 1838 - 12 Apr 1842"; Morazán "12 Apr 1842 - 14 Sep 1842 (provisional to 15 Jul 1842)"; Pinto "11 '
         'Sep 1842 - 27 Sep 1842"; Alfaro "27 Sep 1842 - 29 Nov 1844 (provisional)"; Oreamuno "29 Nov 1844 - 7 Jun 1846" with Moya "Dec 1844 - 30 Apr 1845 '
         '(acting for Oreamuno)" and Gallegos "1 May 1845 - 7 Jun 1846 (acting for Oreamuno)"; Castro Madriz "8 May 1847 - 16 Nov 1849 (provisional to 31 '
         'Aug 1848)"; Herrera "30 Jul 1876 - 23 Sep 1877 (acting)"; Durán "7 Nov 1889 - 8 May 1890 (acting for Soto)"; Tinoco "27 Jan 1917 - 20 Aug '
         '1919"; Figueres "(president of Founding Junta of the Second Republic)"; "8 May 2026 - Laura Virginia Fernández Delgado"); Talamanca "c.1862 - '
         'Jan 1910 Paramount chiefs of the Bribri ... recognized the government of Costa Rica as their supreme ruler"; "Ethnic groups: White or Mestizo '
         '83.6% ... (2011)"; "Religions: Roman Catholic (official) 47.5%, Evangelical and Pentecostal 19.8% ... (2021)"; the header flags (Nov 1838 – 15 '
         'Nov 1840, 21 Apr 1840 – Sep 1842, Sep 1842 – 29 Sep 1848, 29 Sep 1848 – 27 Nov 1906, 27 Nov 1906 – 21 Oct 1964, from 21 Oct 1964).'),
    WSP=('worldstatesmen_panama_g19b6', 'WorldStatesmen, "Panama" (Panama.htm: the chronology, the governors of Castilla de Oro and Panama, the State '
         'of the Isthmus, the presidents, the de facto rulers, New Caledonia, the Panama Canal Zone, the indigenous comarcas), read 2026-12-01 (S362)',
         'https://www.worldstatesmen.org/Panama.htm',
         '"14 Jul 1513 Province of Castilla de Oro"; "16 Feb 1533 Renamed Gobernación de Tierrafirme"; "19 Jan 1537 - 1556 Duchy of Veragua"; "3 Nov 1698 '
         '- 11 Apr 1700 Scottish colony at Darien"; "28 Nov 1821 Independence from Spain, part of New Granada"; "18 Nov 1840 State of Panama ... the '
         'province of Panamá is proclaimed a sovereign state"; "20 Mar 1841 State of the Isthmus ... an independent and sovereign state by fundamental '
         'law passed 18 Mar 1841"; "31 Dec 1841 Provinces of Panamá and Veraguas are re-incorporated into Colombia (effective 16 Mar 1842)"; Herrera '
         '"Superior Civil Chief of the State of Panama 18 Nov 1840 - 20 Mar 1841", "Superior Chief of State" to 11 Jun 1841, "President of the State of '
         'the Isthmus 11 Jun 1841 - 31 Dec 1841"; "4 Nov 1903 Republic of Panama"; "13 Feb 1904 - 25 Jul 1939 U.S. protectorate"; "20 Dec 1989 - 31 Jan '
         '1990 U.S. occupation"; the presidents with day dates (Duncan "15 Feb 1945 - 15 Jun 1945 (acting, in dissidence)"; Delvalle "continues in '
         'rebellion to 1 Sep 1989"); the de facto rulers (Torrijos "commander National Guard; from 11 Oct 1972, Maximum Leader", Florencio Flores Aguilar, '
         'Paredes, Noriega); the Canal Zone ("18 Nov 1903 ... leased to the U.S."; "4 May 1904 Canal Zone formally turned over"; "1 Oct 1979 U.S. returns '
         'the Canal Zone to Panama"); Guna Yala ("1880 General Congress of Kuna first meets"; "1908 Kuna (western part) recognize Panama authority (in '
         '1919 also the eastern part)"; the general caciques Inanaginya 1880–1907, Inabaginya, Simral Colman, Nele Kantule); "Ethnic groups: Mestizo ... 65% '
         '... (2010)"; "Religions: Protestant Evangelical 55%, Roman Catholic 33.4% ... (2023)"; the header flag "Adopted 20 Dec 1903".'),
    XCP=('costa_rica_panama_independent_g19b6', 'Costa Rica and Panama independent sources (search extracts, 2026-12-01): the Universidad de Costa Rica\'s '
         'compendium (IICE) of the censuses 1864–2011 and the Revista Médica de Costa Rica (the count of 1824, 65,393); INEC Panamá (the censuses 1911–2023); '
         'Pérez, Jeografía física i política del Estado de Panamá (the counts of 1843 and 1851); Castillero Calvo (BINAL: about 130,000 inhabitants about '
         '1840); the Organo Judicial de Panamá (the Constitution of 1841: "El Estado del Istmo es libre, independiente, y soberano"); La Estrella de Panamá and '
         'La Prensa on the State of the Isthmus; La Prensa (Panamá), "Cimarronaje en Panamá: ilusión y realidad"; Tardieu, Revista Complutense de Historia '
         'de América 48 (2022), on "el reino cimarrón de Bayano"; Hidalgo Pérez, Universitat de Barcelona thesis (2018), on the parcialidades of Bayano, '
         'Cerro de Cabra and Portobelo; Panamá América and La Prensa on Inanaginya and Inabaginya; snl.no, CIDOB and newsinamerica.com on Laura Fernández '
         '(November 2026); The Rio Times (October 2026) and La Prensa on Mulino', 'https://iice.ucr.ac.cr/compendio/1%20Poblaci%C3%B3n/pdfs/PE-103x.pdf',
         'IICE: "País 120.499 182.073 243.205 471.524 800.875 1.336.274 1.871.780 2.416.804 3.810.179 4.301.712"; Organo Judicial: "Artículo 1.- El Estado '
         'del Istmo es libre, independiente, y soberano"; La Prensa: "Más importante y mejor documentado es el movimiento cimarrón encabezado por Bayano"; '
         'Tardieu: "Vencido el reino cimarrón de Bayano a fines del siglo XVI"; Panamá América: Inanaginya "designado como Primer Cacique de la Comarca '
         'Tulenega"; La Prensa: Inabaginya "reconocido como general por los gobiernos de Colombia y Panamá"; newsinamerica.com (November 2026): "la '
         'mandataria Laura Fernández disfruta del respaldo de la mayoría"; The Rio Times: "Panama politics in October 2026 revolves around President José '
         'Raúl Mulino".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {CR1: X2(W, CRW, WSC, XCP), CR2: X2(W, CRW, WSC, XCP), PAN: X2(W, PAW, WSP, XCP)}

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests; D4 a title; D10 a code)
d.add_term('titles', source=W, id='title.commander_national_guard_panama', en='Commander of the National Guard (Panama)', zh='国民警卫队司令（巴拿马）',
           note_en='Comandante de la Guardia Nacional (from 1983 of the Panama Defense Forces): the command from which Torrijos, Paredes and Noriega governed '
           'behind the presidents (1968–1989)', note_zh='巴拿马国民警卫队司令（1983年起为巴拿马国防军司令）：托里霍斯、帕雷德斯与诺列加凭此在总统背后统治（1968—1989年）', gender='n')
d.add_term('ethnic_groups', source=W, id='eth.afro_panamanian', en='Afro-Panamanians', zh='非洲裔巴拿马人', note_en='Panamanians of African descent '
           '(census categories "negro" and "afrodescendiente"), from the colonial slaves and cimarrones and the West Indian canal and railway workers',
           note_zh='非洲后裔之巴拿马人（人口普查类别“黑人”与“非洲后裔”），源自殖民时期之奴隶与逃奴及修建运河与铁路之西印度工人')
d.request_wikidata('ethnic_groups', 'eth.afro_panamanian', 'Afro-Panamanians')
d.add_term('countries', source=W, id='BMU', en='Bermuda', zh='百慕大', parent='', is_current='true', note_en='British Overseas Territory (ISO 3166 BMU)',
           note_zh='英国海外领土（ISO 3166 BMU）')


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

# ------------------------------------------------------------------ 2. spans and re-phasing (D1–D3)
PH = {}
# --- the First Republic of Costa Rica (D1 a)
d.set_polity(CR1, source=SRC[CR1], enwiki='First Costa Rican Republic', wikidata='Q60038319')
d.set_span(CR1, 1, start=1838, end=1948, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[CR1], drop_phases=True,
    note_en=TAG[0] + 'The State of Costa Rica from Braulio Carrillo\'s separation from the dissolving federation (14 November 1838; WorldStatesmen 15 '
    'November) (S51), a Free State from 10 April 1844, the Republic of Costa Rica proclaimed by Castro Madriz on 31 August 1848 (renamings with the '
    'constitutions of 1844, 1847 and 1848: v1.7). Nominal start: 1821 (the province\'s independence of 29 October 1821 and its own provisional juntas '
    'from 1 December 1821; Costa Rica was part of the Mexican Empire in 1822–1823 and a state of the federation from 1824, X1572). One republic (v1.9) '
    'through Morazán\'s invasion and execution (1842), the coups of 1859, 1868 and 1870, Guardia\'s rule and the constitution of 1871, the Liberal '
    'State and Tinoco\'s dictatorship (1917–1919); the Bribri kings of Talamanca recognised it as their supreme ruler (1862–1910, X1572: no '
    'administration row). The phases follow the government type (Appendix B; D1 a). Ends 1948: the civil war (12 March – 19 April 1948) overthrew '
    'Picado\'s government and the Founding Junta of the Second Republic (P01140) took power on 8 May 1948, suspended the constitution of 1871 and '
    'abolished the army (S53).',
    note_zh=TAG[1] + '哥斯达黎加州自布劳利奥·卡里略脱离解体中之联邦（1838年11月14日；WorldStatesmen作11月15日）起（S51），1844年4月10日起称自由邦，1848年8月31日由卡斯特罗·'
    '马德里斯宣布为哥斯达黎加共和国（随1844、1847与1848年宪法更名：v1.7）。名义起始：1821年（1821年10月29日该省独立，1821年12月1日起自设临时执政委员会；1822—1823年属墨西哥'
    '帝国，1824年起为联邦之州，X1572）。历经莫拉桑入侵与被处决（1842年）、1859、1868与1870年政变、瓜迪亚之统治与1871年宪法、自由主义国家及蒂诺科独裁（1917—1919年），仍为同一'
    '共和国（v1.9）；塔拉曼卡之布里布里国王承认其为最高统治者（1862—1910年，X1572：不设行政区条目）。阶段依政体划分（附录B；D1 a）。1948年终：内战（1948年3月12日—4月19日）推翻'
    '皮卡多政府，第二共和国创建委员会（P01140）于1948年5月8日掌权，中止1871年宪法并废除军队（S53）。')
PH[CR1] = d.rephase(CR1, [
    P(1838, 1842, 'Carrillo\'s state', '卡里略之国',
      'From the separation (1838): Braulio Carrillo, head of state by the coup of 27 May 1838, governed by decree, made himself head for life by the '
      'Decree of Bases and Guarantees (8 March 1841), fixed the capital at San José and encouraged coffee, until Morazán\'s landing and the Pact of El '
      'Jocote overthrew him (12 April 1842) (D1 a).', '自脱离联邦（1838年）起：布劳利奥·卡里略经1838年5月27日政变任国家元首，以法令治国，依《基础与保障法令》（1841年3月8日）'
      '自任终身元首，定都圣何塞并鼓励咖啡种植，至莫拉桑登陆与《埃尔霍科特协定》将其推翻（1842年4月12日）止（D1 a）。', short=('Carrillo\'s dictatorship', '卡里略之独裁')),
    P(1842, 1849, 'From Morazán to the Republic', '自莫拉桑至共和国',
      'From Morazán\'s arrival (1842): his provisional rule and his execution after the rising of September 1842, the provisional chiefs Alfaro, '
      'Oreamuno and Gallegos, the constitutions of 1844 and 1847, the Republic proclaimed by Castro Madriz (31 August 1848) and the flag of 1848, until '
      'Juan Rafael Mora took office (26 November 1849) (D1 a).', '自莫拉桑到来（1842年）起：其临时统治与1842年9月起事后被处决，临时元首阿尔法罗、奥雷亚穆诺与加列戈斯，1844与'
      '1847年宪法，卡斯特罗·马德里斯宣布共和国（1848年8月31日）与1848年国旗，至胡安·拉斐尔·莫拉就职（1849年11月26日）止（D1 a）。',
      short=('the unsettled years before the Republic', '共和国建立前之动荡年代')),
    P(1849, 1859, 'Mora and the National Campaign', '莫拉与国民战役',
      'From Mora\'s inauguration (1849): the coffee exports to Britain, Spain\'s recognition (1850), the National Campaign against Walker (Santa Rosa and '
      'Rivas, 1856) and the cholera, the Cañas–Jerez Treaty with Nicaragua (1858), until Mora was deposed (14 August 1859).', '自莫拉就职（1849年）起：'
      '向英国之咖啡出口，西班牙承认（1850年），抗击沃克之国民战役（圣罗莎与里瓦斯，1856年）与霍乱，与尼加拉瓜之《卡尼亚斯—赫雷斯条约》（1858年），至莫拉被推翻（1859年8月14日）止。'),
    P(1859, 1870, 'The coffee oligarchy', '咖啡寡头',
      'From Mora\'s fall (1859): Montealegre, Jiménez and Castro Madriz elected among the coffee families, Mora\'s execution after his landing (1860), '
      'the census of 1864, the army\'s coup of 1868, until Guardia\'s coup (27 April 1870).', '自莫拉倒台（1859年）起：咖啡家族中选出之蒙特阿莱格雷、希门尼斯与'
      '卡斯特罗·马德里斯，莫拉登陆后被处决（1860年），1864年人口普查，1868年军队政变，至瓜迪亚政变（1870年4月27日）止。'),
    P(1870, 1882, 'Guardia', '瓜迪亚',
      'From the coup (1870): Tomás Guardia\'s rule as provisional chief and president, the constitution of 1871 and the abolition of the death penalty '
      '(1882), the Atlantic railway contract with Meiggs and Keith and the debt, the presidents he made and unmade (1876–1877), until his death in '
      'office (6 July 1882) (D1 a).', '自政变（1870年）起：托马斯·瓜迪亚以临时首领与总统身份之统治，1871年宪法与废除死刑（1882年），与梅格斯及基思之大西洋铁路合同与债务，'
      '其扶立与废黜之总统（1876—1877年），至其在任去世（1882年7月6日）止（D1 a）。'),
    P(1882, 1890, 'The Olympians\' reforms', '“奥林匹斯派”之改革',
      'From Guardia\'s death (1882): Próspero Fernández and Bernardo Soto, the liberal laws of 1884 (the Jesuits expelled, cemeteries secularised), '
      'Mauro Fernández\'s school reform (1886), until the government\'s candidate lost the election of 1889 and Rodríguez took office (8 May 1890).',
      '自瓜迪亚去世（1882年）起：普罗斯佩罗·费尔南德斯与贝尔纳多·索托，1884年自由派法律（驱逐耶稣会士、公墓世俗化），毛罗·费尔南德斯之教育改革（1886年），至政府候选人于1889年选举'
      '落败、罗德里格斯就职（1890年5月8日）止。', short=('the liberal reforms before the election of 1889', '1889年选举前之自由派改革')),
    P(1890, 1917, 'The liberal republic', '自由派共和国',
      'From Rodríguez\'s inauguration (1890): presidents chosen in indirect elections (Yglesias, Esquivel, González Víquez, Jiménez), the Atlantic '
      'railway completed (1890) and the banana economy of the United Fruit Company (1899), González Flores\'s tax reforms, until Tinoco\'s coup (27 '
      'January 1917).', '自罗德里格斯就职（1890年）起：经间接选举产生之总统（伊格莱西亚斯、埃斯基韦尔、冈萨雷斯·比克斯、希门尼斯），大西洋铁路竣工（1890年）与联合果品公司之香蕉经济'
      '（1899年），冈萨雷斯·弗洛雷斯之税制改革，至蒂诺科政变（1917年1月27日）止。'),
    P(1917, 1919, 'Tinoco', '蒂诺科',
      'From the coup (1917): Federico Tinoco\'s dictatorship, his unopposed election and the constitution of 1917, the United States\' non-recognition, '
      'until the risings and his flight (August 1919) (D1 a).', '自政变（1917年）起：费德里科·蒂诺科之独裁，其无对手当选与1917年宪法，美国不予承认，至起事与其出逃（1919年8月）止'
      '（D1 a）。', short=('Tinoco\'s dictatorship', '蒂诺科之独裁')),
    P(1919, 1940, 'The liberal democracy', '自由民主',
      'From Tinoco\'s fall (1919): Aguilar\'s provisional presidency, the constitution of 1871 restored, Acosta, the Coto War with Panama (1921), the '
      'secret ballot (1925–1927), Jiménez and González Víquez, the Communist Party (1931) and the banana strike of 1934, until Calderón took office (8 May '
      '1940).', '自蒂诺科倒台（1919年）起：阿吉拉尔之临时总统任期，恢复1871年宪法，阿科斯塔，与巴拿马之科托战争（1921年），秘密投票（1925—1927年），希门尼斯与冈萨雷斯·比克斯，'
      '共产党（1931年）与1934年香蕉罢工，至卡尔德龙就职（1940年5月8日）止。'),
    P(1940, 1948, 'Calderón and the social reforms', '卡尔德龙与社会改革',
      'From Calderón\'s inauguration (1940): the University of Costa Rica, social security (1941), the Social Guarantees (1943) and the Labour Code with '
      'the Church and the communists, Picado, the disputed election of February 1948, until the civil war and the Founding Junta (8 May 1948).',
      '自卡尔德龙就职（1940年）起：哥斯达黎加大学，社会保障（1941年），与教会及共产党人合作之《社会保障条款》（1943年）与《劳动法》，皮卡多，1948年2月有争议之选举，至内战与创建'
      '委员会（1948年5月8日）止。', short=('the social-reform governments before the civil war', '内战前之社会改革政府'))],
    source=SRC[CR1], reason='S362: ten phases by government type (D1 a)')

# --- the Second Republic (D2 a)
d.set_polity(CR2, source=SRC[CR2], enwiki='Costa Rica', wikidata='Q800')
d.set_span(CR2, 1, start=1948, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[CR2], drop_phases=True,
    note_en=TAG[0] + 'Founded by the Founding Junta of the Second Republic under José Figueres (8 May 1948 – 8 November 1949), which governed by decree, '
    'abolished the army (1 December 1948), nationalised the banks and had the constitution of 7 November 1949 drafted; counted from the junta, the '
    'founding regime (S53). Historiography numbers it the Second Republic: an armed overthrow followed by a re-founded constitutional order (§3.3 '
    'criterion 4). The same republic through the Calderonista invasions of 1948 and 1955, the debt crisis of 1980–1982, the peace plan of 1987 and the '
    'end of the two-party system (2014). The phases follow the elections that began or ended a period of a decade or more (D2 a). Laura Fernández '
    'president since 8 May 2026 and in office in November 2026; the state continues, so no end is recorded. ' + TAG[0].rstrip(': ') + '.',
    note_zh=TAG[1] + '由何塞·菲格雷斯领导之第二共和国创建委员会建立（1948年5月8日—1949年11月8日），以法令治国，废除军队（1948年12月1日），将银行国有化，并主持起草1949年11月7日宪法；'
    '自该委员会即建国政权起算（S53）。史学称第二共和国：武装推翻后重建宪政秩序（§3.3第4条）。历经1948与1955年卡尔德龙派入侵、1980—1982年债务危机、1987年和平计划与两党制终结'
    '（2014年），仍为同一共和国。阶段依开启或结束十年以上时期之选举划分（D2 a）。劳拉·费尔南德斯2026年5月8日起任总统，2026年11月仍在任；国家延续，故未记终止。' + TAG[1].rstrip('：') + '。')
PH[CR2] = d.rephase(CR2, [
    P(1948, 1949, 'The Founding Junta', '创建委员会',
      'From the junta\'s installation (1948): Figueres\'s decrees, the abolition of the army, the bank nationalisation and the 10% tax on wealth, the '
      'constituent assembly elected in December 1948 and the constitution of 1949, until Ulate took office (8 November 1949) (D2 a).', '自委员会成立（1948年）起：'
      '菲格雷斯之法令，废除军队，银行国有化与10%财产税，1948年12月选出之制宪会议与1949年宪法，至乌拉特就职（1949年11月8日）止（D2 a）。', short=('the founding junta', '创建委员会')),
    P(1949, 1982, 'The developmental welfare state', '发展型福利国家',
      'From Ulate\'s inauguration (1949): the National Liberation Party\'s governments and their alternation with the opposition, the electricity '
      'institute (1949) and the autonomous institutions, the Calderonista invasion of 1955, the Common Market and import substitution, Oduber\'s and '
      'Carazo\'s state enterprises, until the debt crisis and Monge\'s inauguration (8 May 1982) (D2 a).', '自乌拉特就职（1949年）起：民族解放党之政府及其与反对派'
      '之轮替，电力研究所（1949年）与诸自治机构，1955年卡尔德龙派入侵，共同市场与进口替代，奥杜维尔与卡拉索之国营企业，至债务危机与蒙赫就职（1982年5月8日）止（D2 a）。',
      long=('one constitutional order with regular alternation', '同一宪政秩序与定期轮替')),
    P(1982, 2014, 'The two-party republic', '两党制共和国',
      'From Monge\'s inauguration (1982): the adjustment after the debt crisis, Arias\'s peace plan for Central America (Esquipulas, 1987), the '
      'alternation of National Liberation and the Social Christian Unity Party (1983), the free-trade agreement approved by referendum (2007), until '
      'Solís of the Citizens\' Action Party took office (8 May 2014) (D2 a).', '自蒙赫就职（1982年）起：债务危机后之调整，阿里亚斯之中美洲和平计划（埃斯基普拉斯，1987年），'
      '民族解放党与基督教社会团结党（1983年）之轮替，经公投批准之自由贸易协定（2007年），至公民行动党之索利斯就职（2014年5月8日）止（D2 a）。',
      long=('the alternation of two parties', '两党轮替')),
    P(2014, 2022, 'The Citizens\' Action governments', '公民行动党政府',
      'From Solís\'s inauguration (2014): the end of the two-party system, the fiscal reform of 2018, the pandemic and the IMF agreement, until Chaves '
      'took office (8 May 2022) (D2 a).', '自索利斯就职（2014年）起：两党制终结，2018年税制改革，疫情与国际货币基金组织协议，至查韦斯就职（2022年5月8日）止（D2 a）。',
      short=('the two Citizens\' Action presidencies', '公民行动党之两届总统任期')),
    P(2022, '', 'Chaves and Fernández', '查韦斯与费尔南德斯',
      'From Chaves\'s inauguration (2022): the confrontations with the courts and the assembly, the rising homicides, the Sovereign People\'s Party, '
      'Laura Fernández elected in the first round (1 February 2026) as his successor and in office since 8 May 2026; in office in November 2026 (D2 a).',
      '自查韦斯就职（2022年）起：与法院及议会之对抗，凶杀率上升，主权人民党，劳拉·费尔南德斯作为其继承者于首轮当选（2026年2月1日），2026年5月8日起在任；2026年11月仍在任（D2 a）。',
      short=('the Chavista governments, ongoing', '查韦斯派政府，仍在延续'))],
    source=SRC[CR2], reason='S362: five phases (D2 a)')

# --- Panama (D3 a)
d.set_polity(PAN, source=SRC[PAN], enwiki='Panama', wikidata='Q804')
d.set_span(PAN, 1, start=1903, end='', start_precision=XA, end_precision='', certainty=CT, source=SRC[PAN], drop_phases=True,
    note_en=TAG[0] + 'Independence from Colombia on 3 November 1903 (the Republic proclaimed on 4 November), secured by the United States, which received '
    'the Canal Zone by the Hay–Bunau-Varilla Treaty (18 November 1903; A0916). Article 136 of the constitution of 1904 allowed United States '
    'intervention until the Hull–Alfaro Treaty (1936, ratified 1939): an intervention right, a limit and not control (I2 v1.22 T2, S62; no gap). The '
    'State of the Isthmus of 1840–1841 (P02460) is a separate polity (D7 a). One republic (v1.9) through the coups of 1931, 1941 and 1968, the National '
    'Guard\'s regime of Torrijos and Noriega (1968–1989) and the United States invasion (A0917, D11 a). The canal passed to Panama on 31 December 1999. '
    'The phases follow the government type (Appendix B; D3 a). José Raúl Mulino president since 1 July 2024 and in office in November 2026; the state '
    'continues, so no end is recorded.',
    note_zh=TAG[1] + '1903年11月3日在美国支持下脱离哥伦比亚独立（11月4日宣布共和国），美国依《海—布诺-瓦里亚条约》（1903年11月18日）获运河区（A0916）。1904年宪法第136条准许美国干预，'
    '至《赫尔—阿尔法罗条约》（1936年签订，1939年批准）方止：属干预权，为限制而非控制（I2 v1.22 T2，S62；无中断）。1840—1841年地峡国（P02460）为另一政体（D7 a）。历经1931、1941与'
    '1968年政变，托里霍斯与诺列加之国民警卫队政权（1968—1989年）及美国入侵（A0917，D11 a），仍为同一共和国（v1.9）。运河于1999年12月31日移交巴拿马。阶段依政体划分（附录B；D3 a）。'
    '何塞·劳尔·穆利诺2024年7月1日起任总统，2026年11月仍在任；国家延续，故未记终止。')
PH[PAN] = d.rephase(PAN, [
    P(1903, 1904, 'The Provisional Government Junta', '临时政府执政委员会',
      'From independence (1903): the junta of Arango, Arias and Boyd, the Hay–Bunau-Varilla Treaty, the constituent convention and the constitution of '
      '15 February 1904, until Amador took office (20 February 1904) (D3 a, D5 a).', '自独立（1903年）起：阿兰戈、阿里亚斯与博伊德之执政委员会，《海—布诺-瓦里亚条约》，制宪'
      '大会与1904年2月15日宪法，至阿马多尔就职（1904年2月20日）止（D3 a，D5 a）。', short=('the founding junta', '建国执政委员会')),
    P(1904, 1931, 'The protectorate republic', '受保护之共和国',
      'From Amador\'s inauguration (1904): the Conservative and Liberal presidents under Article 136, the army disbanded (1904), the United States\' '
      'supervision of the elections of 1908, 1912 and 1918 and the occupation of Chiriquí (1918–1920), Porras\'s presidencies, the Coto War (1921), the '
      'Kuna rising of 1925 and the rent strike, until Acción Comunal\'s coup (2 January 1931).', '自阿马多尔就职（1904年）起：第136条下之保守派与自由派总统，解散军队（1904年），'
      '美国监督1908、1912与1918年选举及占领奇里基（1918—1920年），波拉斯之诸任期，科托战争（1921年），1925年库纳人起事与租户罢工，至“社区行动”政变（1931年1月2日）止。'),
    P(1931, 1941, 'Acción Comunal and the Arias brothers', '“社区行动”与阿里亚斯兄弟',
      'From the coup (1931): Alfaro\'s presidency, Harmodio Arias and the University of Panama, the Hull–Alfaro Treaty ending the intervention clause '
      '(1936, ratified 1939), Arnulfo Arias\'s nationalist constitution of 1941, until the coup that deposed him (9 October 1941).', '自政变（1931年）起：'
      '阿尔法罗之总统任期，哈莫迪奥·阿里亚斯与巴拿马大学，终结干预条款之《赫尔—阿尔法罗条约》（1936年签订，1939年批准），阿努尔福·阿里亚斯之1941年民族主义宪法，至推翻其之政变'
      '（1941年10月9日）止。'),
    P(1941, 1952, 'The police and the unstable presidencies', '警察与动荡之总统任期',
      'From the coup (1941): de la Guardia and the United States bases of the war, the constituent assembly and the constitution of 1946, the disputed '
      'elections of 1948, the National Police under Remón making and unmaking presidents (1949–1951), until Remón took office as president (1 October '
      '1952).', '自政变（1941年）起：德拉瓜迪亚与战时美国基地，制宪会议与1946年宪法，1948年有争议之选举，雷蒙领导之国家警察扶立与废黜总统（1949—1951年），至雷蒙就任总统（1952年10月'
      '1日）止。'),
    P(1952, 1968, 'The National Guard republic', '国民警卫队共和国',
      'From Remón\'s inauguration (1952): the police made a National Guard, the Remón–Eisenhower Treaty (1955) and Remón\'s assassination, de la '
      'Guardia, Chiari and Robles chosen among the oligarchy\'s parties, the flag riots of January 1964, until the National Guard deposed Arnulfo Arias '
      '(11 October 1968).', '自雷蒙就职（1952年）起：警察改组为国民警卫队，《雷蒙—艾森豪威尔条约》（1955年）与雷蒙遇刺，寡头政党中选出之德拉瓜迪亚、恰里与罗夫莱斯，1964年1月国旗骚乱，'
      '至国民警卫队推翻阿努尔福·阿里亚斯（1968年10月11日）止。'),
    P(1968, 1978, 'Torrijos\'s revolution', '托里霍斯之革命',
      'From the coup (1968): the Provisional Junta, Torrijos as commander and from 1972 "Maximum Leader" under the constitution of 1972, the land reform '
      'and the Labour Code, the banking centre, the Torrijos–Carter Treaties (1977), until Torrijos\'s special powers ended and Royo took office (11 '
      'October 1978) (D3 a, D4 a).', '自政变（1968年）起：临时执政委员会，托里霍斯任司令并依1972年宪法自1972年起为“最高领袖”，土地改革与《劳动法》，银行中心，《托里霍斯—卡特条约》'
      '（1977年），至托里霍斯之特别权力终止、罗约就职（1978年10月11日）止（D3 a，D4 a）。'),
    P(1978, 1983, 'The opening and Torrijos\'s death', '开放与托里霍斯之死',
      'From Royo\'s inauguration (1978): the Democratic Revolutionary Party and the return of the parties, the canal treaties in force (1 October 1979), '
      'Torrijos\'s death in an air crash (31 July 1981), the commanders Flores and Paredes, until Noriega took command of the Guard (12 August 1983) (D3 '
      'a, D4 a).', '自罗约就职（1978年）起：民主革命党与政党回归，运河条约生效（1979年10月1日），托里霍斯坠机身亡（1981年7月31日），司令弗洛雷斯与帕雷德斯，至诺列加接掌警卫队'
      '（1983年8月12日）止（D3 a，D4 a）。', short=('the military regime after Torrijos', '托里霍斯之后之军政权')),
    P(1983, 1989, 'Noriega', '诺列加',
      'From Noriega\'s command (1983): the Panama Defense Forces, the fraud of 1984 and Spadafora\'s murder (1985), the United States\' sanctions and '
      'indictment (1988), Delvalle\'s dismissal and the annulled election of May 1989, until the United States invasion (20 December 1989) (D3 a, D4 a, '
      'D6 a).', '自诺列加掌兵权（1983年）起：巴拿马国防军，1984年选举舞弊与斯帕达福拉遇害（1985年），美国制裁与起诉（1988年），德尔巴列被罢免与1989年5月被宣布无效之选举，至美国入侵'
      '（1989年12月20日）止（D3 a，D4 a，D6 a）。', short=('Noriega\'s regime', '诺列加政权')),
    P(1989, 1999, 'The restored democracy', '恢复之民主',
      'From the invasion (1989): Endara sworn in, the army abolished (1990, constitutionally 1994), Pérez Balladares and the privatisations, the Panama '
      'Canal Authority, until the canal passed to Panama (31 December 1999).', '自入侵（1989年）起：恩达拉宣誓就职，废除军队（1990年，1994年入宪），佩雷斯·巴利亚达雷斯与私有化，'
      '巴拿马运河管理局，至运河移交巴拿马（1999年12月31日）止。'),
    P(1999, '', 'The Panamanian canal', '巴拿马人之运河',
      'From the handover of the canal (1999): Moscoso, Torrijos, Martinelli, Varela, Cortizo and Mulino elected every five years, the canal\'s expansion '
      '(2007–2016), the protests of 2023 against the mining contract and the mine\'s closure, the United States\' claims on the canal (2025); Mulino in '
      'office in November 2026.', '自运河移交（1999年）起：每五年选出之莫斯科索、托里霍斯、马蒂内利、巴雷拉、科尔蒂索与穆利诺，运河扩建（2007—2016年），2023年反对采矿合同之抗议与'
      '矿山关闭，美国对运河之主张（2025年）；穆利诺2026年11月仍在任。')],
    source=SRC[PAN], reason='S362: ten phases by government type (D3 a)')

# ------------------------------------------------------------------ 3. adds: the State of the Isthmus (D7 a) and the Bayano maroons (D8 a)
ISW = X2(W, PAW, WSP, XCP)
IST = d.add_polity(fields=dict(region_id=REG, evidence_tier='A', name_en='State of the Isthmus', name_zh='地峡国', founder_en='Tomás de Herrera',
                               founder_zh='托马斯·德埃雷拉', present_day_codes='PAN'),
    spans=[dict(start=1840, end=1841, start_precision=XA, end_precision=XA, certainty=CT, source=ISW,
                note_en=TAG[0] + 'Tested in B6 (S356 C036; G17 S345 §8) and added under I3 (D7 a): during the War of the Supremes an assembly at Panama City '
                'proclaimed the province a sovereign state (18 November 1840) under Colonel Tomás de Herrera; with Veraguas it formed the State of the '
                'Isthmus by the fundamental law of 18 March 1841 (WorldStatesmen: "an independent and sovereign state"), and its constitution declared it '
                '"libre, independiente, y soberano" with the boundaries of the two provinces; the convention replaced "Republic of New Granada" with '
                '"State of the Isthmus" in all official acts (decree of 26 April 1841, FRUS) and Herrera was elected president (11 June 1841). It would '
                'rejoin New Granada only as a federal state, so it claimed a state of its own and is judged by what it did (the S322 R5 a note does not '
                'apply; contrast the State of Quito, X1541). It held the isthmus for thirteen months (I3). Evidence tier A (I4 v1.24): first '
                'contemporary record 1840 (the act of the assembly of 18 November 1840). Ends 1841: after Herrera\'s envoys negotiated with the '
                'victorious government, Panama and Veraguas were reincorporated into New Granada (31 December 1841; effective 16 March 1842); the state '
                'did not live on, so no later end is recorded.',
                note_zh=TAG[1] + '于B6检验（S356 C036；G17 S345 §8），依I3列入（D7 a）：至上者战争期间，巴拿马城之议会宣布该省为主权国家（1840年11月18日），由托马斯·德埃雷拉上校领导；'
                '依1841年3月18日基本法与贝拉瓜斯组成地峡国（WorldStatesmen：“独立主权国家”），其宪法宣布其“自由、独立、主权”，疆界为两省之界；制宪大会令一切官方文书以“地峡国”取代'
                '“新格拉纳达共和国”（1841年4月26日法令，FRUS），埃雷拉当选总统（1841年6月11日）。其仅愿以联邦州身份重返新格拉纳达，故主张自身之国家，依其所为判断（不适用S322 R5 a'
                '注释；对照基多国，X1541）。据有地峡十三个月（I3）。证据等级A（I4 v1.24）：最早同时代记载为1840年（1840年11月18日议会决议）。1841年终：埃雷拉之使者与获胜之政府谈判后，'
                '巴拿马与贝拉瓜斯重新并入新格拉纳达（1841年12月31日；1842年3月16日生效）；该国未延续，故不另记其后之终止。')],
    phases=[P(1840, 1841, 'Herrera\'s state', '埃雷拉之国',
              'From the proclamation (1840): Herrera as superior chief and then president, the constitution of 1841 and the convention at Panama City, '
              'Veraguas joined, until the reincorporation into New Granada (31 December 1841) (D7 a).', '自宣布（1840年）起：埃雷拉先后任最高首领与总统，1841年宪法与'
              '巴拿马城之制宪大会，贝拉瓜斯加入，至重新并入新格拉纳达（1841年12月31日）止（D7 a）。', short=('the thirteen months of the sovereign isthmus', '主权地峡之十三个月'))],
    ratings={}, source=ISW)
BYW = X2(W, PAW, XCP)
BAY = d.add_polity(fields=dict(region_id=REG, evidence_tier='B', name_en='Bayano maroons', name_zh='巴亚诺逃奴', founder_en='Bayano',
                               founder_zh='巴亚诺', present_day_codes='PAN', enwiki='Bayano', wikidata='Q2176608'),
    spans=[dict(start=1552, end=1558, start_precision=CA, end_precision=CA, certainty=PB, source=BYW,
                note_en=TAG[0] + 'Tested in B6 (S356 C028; G17 S345 §8) and added under the Kīngitanga reading (S147 R3 a) with the maroon note (S345 R3 '
                'a) (D8 a): the cimarrones who rose in 1552 chose Bayano as their king, and their palenque of Ronconcholon on the Chepo (later Bayano) '
                'river, with its own armed force of 400 to 1,200 men, a "bishop" and a mosque, was a territory where the audiencia\'s law did not run for '
                'some six years; La Prensa calls it the "most important and best documented" maroon movement and Tardieu the "reino cimarrón de Bayano". '
                'Governor Sosa freed Bayano on a promise of peace that he did not keep, so no treaty ended the polity. Evidence tier B (I4 v1.24): first '
                'contemporary record 1556 (the viceroy Cañete\'s commission to Pedro de Ursúa), after the midpoint; the account is Pedro de Aguado\'s '
                '(1581). Ends c. 1558: Ursúa, offering a settlement near Nombre de Dios, drugged Bayano and his captains at a feast and captured them; '
                'Bayano was sent to Peru and Spain. The later bands of the Bayano, Cerro de Cabra and Portobelo, which made peace in 1579–1582, are '
                'recorded with Felipillo\'s palenque (X1593, D8 a); the polity did not live on, so no later end is recorded.',
                note_zh=TAG[1] + '于B6检验（S356 C028；G17 S345 §8），依基英加运动解读（S147 R3 a）与逃奴注释（S345 R3 a）列入（D8 a）：1552年起事之逃奴推巴亚诺为王，其位于奇波河'
                '（后称巴亚诺河）之龙孔乔隆寨有四百至一千二百人之武装、一位“主教”与一座清真寺，约六年间为检审法院法令所不及之领土；《新闻报》称其为“最重要且记载最详”之逃奴运动，塔迪厄称之为'
                '“巴亚诺逃奴王国”。总督索萨以和平承诺释放巴亚诺，然其未守约，故无条约终结该政体。证据等级B（I4 v1.24）：最早同时代记载为1556年（总督卡涅特委任佩德罗·德乌尔苏亚），晚于中点；'
                '记述出自佩德罗·德阿瓜多（1581年）。约1558年终：乌尔苏亚以在农布雷德迪奥斯附近安置为饵，于宴会中迷倒巴亚诺及其首领并将其擒获；巴亚诺被送往秘鲁与西班牙。1579—1582年议和之'
                '巴亚诺、卡夫拉山与波托韦洛诸部，与费利皮略之寨一并记录（X1593，D8 a）；该政体未延续，故不另记其后之终止。')],
    phases=[P(1552, 1558, 'King Bayano\'s palenque', '巴亚诺王之寨',
              'From the rising (c. 1552): the palenque of Ronconcholon, the raids on the Camino Real between Panama and Nombre de Dios, Bayano\'s capture by '
              'Carreño and release by Governor Sosa, Ursúa\'s campaign from 1556, until Bayano\'s capture by treachery (c. 1558) (D8 a).', '自起事（约1552年）起：'
              '龙孔乔隆寨，袭击巴拿马与农布雷德迪奥斯之间之王家大道，巴亚诺为卡雷尼奥所擒后获总督索萨释放，乌尔苏亚自1556年之征讨，至巴亚诺中计被擒（约1558年）止（D8 a）。',
              short=('the maroon kingdom of the 1550s', '1550年代之逃奴王国'))],
    ratings={}, source=BYW)
NEW = (IST, BAY)
ALL = OLD + NEW
SRC[IST], SRC[BAY] = ISW, BYW
PH[IST] = [p['phase_id'] for p in d.phases(IST)]
PH[BAY] = [p['phase_id'] for p in d.phases(BAY)]
for pid_ in NEW:
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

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
    if len(parts) == 1:
        return zd(parts[0])
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
PRES, HOS, JP, KG, CNG = 'title.president', 'title.head_of_state', 'title.president_of_government_junta', 'title.king', \
    'title.commander_national_guard_panama'
LAB = {PRES: ('President', '总统'), HOS: ('Head of State (Supreme Chief)', '国家元首（最高首领）'), JP: ('President of the Government Junta', '执政委员会主席'),
       KG: ('King', '国王'), CNG: ('Commander of the National Guard, effective ruler', '国民警卫队司令，实际统治者')}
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
def dele(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
def zname(rid):
    return next(x['name_zh'] for x in d.t['rulers'] if x['ruler_id'] == rid)
U1, U1Z = 'under a month, not entered (A.3)', '不足一个月，不录（A.3）'

# --- the First Republic of Costa Rica (enwiki "List of presidents of Costa Rica" against WorldStatesmen "Costa Rica")
ROWS = [
    ('R017788', 1838, 1842, F, CT, HOS, '27 May 1838 – 12 April 1842', 'head of the state by his coup, separated it from the federation (14 November '
     '1838); head for life by the Decree of Bases and Guarantees (1841); deposed by Morazán', '经政变任州元首，使其脱离联邦（1838年11月14日）；依《基础与保障法令》'
     '（1841年）为终身元首；为莫拉桑推翻'),
    ('R017789', 1842, 1842, F, CT, HOS, '12 April – 14 September 1842', 'provisional to 15 July 1842; deposed by the rising of San José and executed (15 '
     'September 1842); Pinto, "Supreme Commander of the United Pueblos" (11–27 September 1842), ' + U1, '至1842年7月15日为临时；为圣何塞起事推翻并处决'
     '（1842年9月15日）；平托为“联合人民最高统帅”（1842年9月11—27日），' + U1Z),
    ('R017790', 1842, 1844, F, CT, HOS, '27 September 1842 – 29 November 1844', 'provisional', '临时'),
    ('R017791', 1844, 1846, F, PB, HOS, '29 November 1844 – 7 June 1846', 'elected under the constitution of 1844; withdrew in December 1844 (enwiki '
     '"November–December 1844 ... Deposed") and others acted for him (WorldStatesmen keeps him to 7 June 1846)', '依1844年宪法当选；1844年12月离职（英文维基'
     '“1844年11—12月……被推翻”），由他人代理（WorldStatesmen作在任至1846年6月7日）'),
    ('R017792', 1845, 1846, T, CT, HOS, '1 May 1845 – 7 June 1846', 'acting for Oreamuno as first designate (WorldStatesmen); enwiki counts a term '
     '1845–1846', '以第一指定人身份代理奥雷亚穆诺（WorldStatesmen）；英文维基作1845—1846年任期'),
    ('R017793', 1846, 1847, F, CT, HOS, '7 June 1846 – 8 May 1847', 'provisional after the coup of 7 June 1846; provisional president under the '
     'constitution of 1847 from 10 February 1847', '1846年6月7日政变后之临时元首；自1847年2月10日起依1847年宪法任临时总统'),
    ('R018324', 1847, 1849, F, CT, PRES, '8 May 1847 – 16 November 1849', 'head of state, provisional to 31 August 1848, when he proclaimed the Republic '
     '("Founder of the Republic"); resigned; Miguel Mora acting 16–26 November 1849, ' + U1, '国家元首，至1848年8月31日为临时，是日宣布共和国（“共和国之父”）；辞职；'
     '米格尔·莫拉1849年11月16—26日代理，' + U1Z),
    ('R018325', 1849, 1859, F, CT, PRES, '26 November 1849 – 14 August 1859', 'acting to 30 December 1849, re-elected 1853 and 1859; led the National '
     'Campaign; deposed', '至1849年12月30日为代理，1853与1859年连任；领导国民战役；被推翻'),
    ('R018326', 1859, 1863, F, CT, PRES, '14 August 1859 – 8 May 1863', 'provisional to 29 April 1860, then elected', '至1860年4月29日为临时，其后当选'),
    ('R018327', 1863, 1866, F, CT, PRES, '8 May 1863 – 8 May 1866', '', ''),
    ('R018328', 1866, 1868, F, CT, PRES, '8 May 1866 – 1 November 1868', 'deposed by the army', '为军队推翻'),
    ('R018329', 1868, 1870, F, CT, PRES, '1 November 1868 – 27 April 1870', 'provisional to 8 May 1869 (WorldStatesmen); deposed by Guardia', '至1869年5月8日'
     '为临时（WorldStatesmen）；为瓜迪亚推翻'),
    ('R018330', 1870, 1870, F, CT, PRES, '27 April – 9 August 1870', 'provisional chief named by Guardia', '由瓜迪亚任命之临时首领'),
    ('R018331', 1870, 1876, F, CT, PRES, '10 August 1870 – 8 May 1876', 'provisional chief to 8 May 1872, then elected', '至1872年5月8日为临时首领，其后当选'),
    ('R018332', 1876, 1876, F, CT, PRES, '8 May – 30 July 1876', 'elected 1876; deposed by Guardia', '1876年当选；为瓜迪亚推翻'),
    ('R018333', 1876, 1877, T, CT, PRES, '30 July 1876 – 11 September 1877', 'appointed by Guardia (WorldStatesmen: acting, to 23 September 1877)',
     '由瓜迪亚任命（WorldStatesmen：代理，至1877年9月23日）'),
    ('R018334', 1877, 1882, F, CT, PRES, '11 September 1877 – 6 July 1882', 'de facto ruler, provisional to 8 May 1880 (WorldStatesmen); died in office; '
     'Lizano acting 6–20 July 1882, ' + U1, '事实上之统治者，至1880年5月8日为临时（WorldStatesmen）；在任去世；利萨诺1882年7月6—20日代理，' + U1Z),
    ('R018335', 1882, 1885, F, CT, PRES, '20 July 1882 – 12 March 1885', 'acting to 10 August 1882 (WorldStatesmen); died in office', '至1882年8月10日为代理'
     '（WorldStatesmen）；在任去世'),
    ('R018336', 1885, 1890, F, CT, PRES, '12 March 1885 – 8 May 1890', 'acting to 8 May 1886, then elected; Durán acted for him from 7 November 1889',
     '至1886年5月8日为代理，其后当选；1889年11月7日起杜兰代其行职'),
    ('R018337', 1890, 1894, F, CT, PRES, '8 May 1890 – 8 May 1894', 'the opposition\'s candidate, winner of the election of 1889', '反对派候选人，1889年选举获胜者'),
    ('R018338', 1894, 1902, F, CT, PRES, '8 May 1894 – 8 May 1902', 're-elected 1897', '1897年连任'),
    ('R018339', 1902, 1906, F, CT, PRES, '8 May 1902 – 8 May 1906', '', ''),
    ('R018340', 1906, 1910, F, CT, PRES, '8 May 1906 – 8 May 1910', '', ''),
    ('R018341', 1910, 1914, F, CT, PRES, '8 May 1910 – 8 May 1914', '', ''),
    ('R018342', 1914, 1917, F, CT, PRES, '8 May 1914 – 27 January 1917', 'designated by Congress; deposed by Tinoco', '由国会指定；为蒂诺科推翻'),
    ('R018343', 1917, 1919, F, CT, PRES, '27 January 1917 – 13 August 1919', 'provisional chief of government to 11 April 1917, then elected unopposed; fled '
     '(WorldStatesmen to 20 August 1919); Quirós acting 13 August – 2 September 1919, ' + U1, '至1917年4月11日为临时政府首脑，其后无对手当选；出逃（WorldStatesmen'
     '作至1919年8月20日）；基罗斯1919年8月13日—9月2日代理，' + U1Z),
    ('R018344', 1919, 1920, F, CT, PRES, '2 September 1919 – 8 May 1920', 'provisional', '临时'),
    ('R018345', 1920, 1924, F, CT, PRES, '8 May 1920 – 8 May 1924', '', ''),
    ('R018346', 1924, 1928, F, CT, PRES, '8 May 1924 – 8 May 1928', '', ''),
    ('R018347', 1928, 1932, F, CT, PRES, '8 May 1928 – 8 May 1932', '', ''),
    ('R018348', 1932, 1936, F, CT, PRES, '8 May 1932 – 8 May 1936', '', ''),
    ('R018349', 1936, 1940, F, CT, PRES, '8 May 1936 – 8 May 1940', '', ''),
    ('R018350', 1940, 1944, F, CT, PRES, '8 May 1940 – 8 May 1944', '', ''),
    ('R018351', 1944, 1948, F, CT, PRES, '8 May 1944 – 20 April 1948', 'left on "terminal" leave after the civil war (WorldStatesmen); Santos León Herrera '
     'acting 20 April – 8 May 1948, ' + U1, '内战后“离任”休假（WorldStatesmen）；桑托斯·莱昂·埃雷拉1948年4月20日—5月8日代理，' + U1Z)]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(CR1, rid, s, e, act, cert, title, dr, xen, xzh)
add(CR1, 'José Rafael Moya Murillo', '何塞·拉斐尔·莫亚·穆里略', 1844, 1845, T, PB, HOS, 'December 1844 – 30 April 1845', 'acting for Oreamuno (WorldStatesmen '
    'only)', '代理奥雷亚穆诺（仅见于WorldStatesmen）', sp=YR)
add(CR1, 'Carlos Durán Cartín', '卡洛斯·杜兰·卡廷', 1889, 1890, T, CT, PRES, '7 November 1889 – 8 May 1890', 'acting for Soto during the election of 1889',
    '1889年选举期间代理索托')

# --- the Second Republic
ROWS = [
    ('R021194', 1948, 1949, F, CT, JP, '8 May 1948 – 8 November 1949', 'President of the Founding Junta of the Second Republic, de facto', '第二共和国创建委员会'
     '主席，事实上'),
    ('R021195', 1949, 1953, F, CT, PRES, '8 November 1949 – 8 November 1953', 'winner of the election of February 1948', '1948年2月选举获胜者'),
    ('R021196', 1953, 1958, F, CT, PRES, '8 November 1953 – 8 May 1958', 'PLN', '民族解放党'),
    ('R021197', 1958, 1962, F, CT, PRES, '8 May 1958 – 8 May 1962', '', ''),
    ('R021198', 1962, 1966, F, CT, PRES, '8 May 1962 – 8 May 1966', 'PLN', '民族解放党'),
    ('R021199', 1966, 1970, F, CT, PRES, '8 May 1966 – 8 May 1970', '', ''),
    ('R021200', 1970, 1974, F, CT, PRES, '8 May 1970 – 8 May 1974', 'PLN', '民族解放党'),
    ('R021201', 1974, 1978, F, CT, PRES, '8 May 1974 – 8 May 1978', 'PLN', '民族解放党'),
    ('R021202', 1978, 1982, F, CT, PRES, '8 May 1978 – 8 May 1982', 'Unity Coalition', '团结联盟'),
    ('R021203', 1982, 1986, F, CT, PRES, '8 May 1982 – 8 May 1986', 'PLN', '民族解放党'),
    ('R021204', 1986, 1990, F, CT, PRES, '8 May 1986 – 8 May 1990', 'PLN; Nobel Peace Prize 1987', '民族解放党；1987年诺贝尔和平奖'),
    ('R021205', 1990, 1994, F, CT, PRES, '8 May 1990 – 8 May 1994', 'PUSC', '基督教社会团结党'),
    ('R021206', 1994, 1998, F, CT, PRES, '8 May 1994 – 8 May 1998', 'PLN', '民族解放党'),
    ('R021207', 1998, 2002, F, CT, PRES, '8 May 1998 – 8 May 2002', 'PUSC', '基督教社会团结党'),
    ('R021208', 2002, 2006, F, CT, PRES, '8 May 2002 – 8 May 2006', 'PUSC', '基督教社会团结党'),
    ('R021209', 2006, 2010, F, CT, PRES, '8 May 2006 – 8 May 2010', 'PLN', '民族解放党'),
    ('R021210', 2010, 2014, F, CT, PRES, '8 May 2010 – 8 May 2014', 'PLN', '民族解放党'),
    ('R021211', 2014, 2018, F, CT, PRES, '8 May 2014 – 8 May 2018', 'PAC', '公民行动党'),
    ('R021212', 2018, 2022, F, CT, PRES, '8 May 2018 – 8 May 2022', 'PAC', '公民行动党'),
    ('R021213', 2022, 2026, F, CT, PRES, '8 May 2022 – 8 May 2026', 'PPSD', '社会民主进步党'),
    ('R021214', 2026, '', F, CT, PRES, '8 May 2026 – present', 'Sovereign People\'s Party; elected in the first round on 1 February 2026; in office in '
     'November 2026 (newsinamerica.com, snl.no)', '主权人民党；2026年2月1日首轮当选；2026年11月仍在任（newsinamerica.com、snl.no）')]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(CR2, rid, s, e, act, cert, title, dr, xen, xzh)

# --- Panama (enwiki "President of Panama" against WorldStatesmen "Panama"; D4 a – D6 a)
JUN = 'a member of the Provisional Government Junta, not its chair (A.3; S360 D8 a): the chair is Arango (D5 a)'
dele(PAN, 'R019453', 'Espinosa joined the Provisional Government Junta (9 November – 7 December 1903) as a member; ' + JUN)
dele(PAN, 'R019455', 'Arias, ' + JUN)
dele(PAN, 'R019456', 'Boyd, ' + JUN + '; his acting presidency of 1–5 October 1910 is under a month')
dele(PAN, 'R019490', 'Urrutia, a member of the Provisional Junta of 1968–1969 beside its president Pinilla, not its chair (A.3; S360 D8 a; D5 a)')
dele(PAN, 'R019487', 'Chiari\'s presidency 1960–1964 is one row (R019486): Bernardino González acted for six days in March 1963 (under a month)')
ROWS = [
    ('R019454', 1903, 1904, F, CT, JP, '4 November 1903 – 20 February 1904', 'Chairman of the Provisional Government Junta with Tomás Arias and Federico '
     'Boyd (and Manuel Espinosa, 9 November – 7 December 1903); Brid, president of the municipal council, 3–4 November 1903, ' + U1 + ' (D5 a)',
     '与托马斯·阿里亚斯及费德里科·博伊德组成之临时政府执政委员会主席（曼努埃尔·埃斯皮诺萨1903年11月9日—12月7日亦为成员）；市议会主席布里德1903年11月3—4日，' + U1Z + '（D5 a）'),
    ('R019457', 1904, 1907, F, CT, PRES, '20 February 1904 – 24 June 1907', 'elected by the convention; Obaldía acted for him during his journey abroad '
     '(WorldStatesmen keeps him in office to 1 October 1908)', '由制宪大会选出；出国期间由奥瓦尔迪亚代理（WorldStatesmen作在任至1908年10月1日）'),
    ('R019458', 1907, 1907, T, CT, PRES, '24 June – 27 December 1907', 'as first designate', '以第一指定人身份'),
    ('R019459', 1907, 1908, F, CT, PRES, '29 December 1907 – 1 October 1908', '', ''),
    ('R019460', 1908, 1910, F, CT, PRES, '1 October 1908 – 1 March 1910', 'elected under United States supervision (1908); died in office', '1908年于美国监督下'
     '当选；在任去世'),
    ('R019461', 1910, 1910, T, CT, PRES, '1 March – 1 October 1910', 'as second designate; Boyd acting 1–5 October 1910, ' + U1, '以第二指定人身份；博伊德1910年'
     '10月1—5日代理，' + U1Z),
    ('R019462', 1910, 1912, T, CT, PRES, '5 October 1910 – 1 October 1912', '', ''),
    ('R019463', 1912, 1916, F, CT, PRES, '1 October 1912 – 1 October 1916', 'PL', '自由党'),
    ('R019464', 1916, 1918, F, CT, PRES, '1 October 1916 – 3 June 1918', 'died in office', '在任去世'),
    ('R019465', 1918, 1918, T, CT, PRES, '3 June – 1 October 1918', 'Pedro Antonio Díaz acting 1–12 October 1918, ' + U1, '佩德罗·安东尼奥·迪亚斯1918年10月'
     '1—12日代理，' + U1Z),
    ('R019466', 1918, 1920, F, CT, PRES, '12 October 1918 – 30 January 1920', 'chosen by the assembly after Valdés\'s death', '巴尔德斯去世后由议会选出'),
    ('R019467', 1920, 1920, T, CT, PRES, '30 January – 1 October 1920', 'while Porras stood for re-election', '波拉斯竞选连任期间'),
    ('R019468', 1920, 1924, F, CT, PRES, '1 October 1920 – 1 October 1924', 'the Coto War with Costa Rica (1921)', '与哥斯达黎加之科托战争（1921年）'),
    ('R019469', 1924, 1928, F, CT, PRES, '1 October 1924 – 1 October 1928', 'PL', '自由党'),
    ('R019470', 1928, 1931, F, CT, PRES, '1 October 1928 – 2 January 1931', 'deposed by Acción Comunal\'s coup (enwiki 3 January); Harmodio Arias acting '
     '2–16 January 1931, ' + U1, '为“社区行动”政变推翻（英文维基作1月3日）；哈莫迪奥·阿里亚斯1931年1月2—16日代理，' + U1Z),
    ('R019471', 1931, 1932, T, CT, PRES, '16 January 1931 – 1 October 1932', 'as designate (WorldStatesmen: acting; enwiki to 5 June 1932)', '以指定人身份'
     '（WorldStatesmen：代理；英文维基作至1932年6月5日）'),
    ('R019472', 1932, 1936, F, CT, PRES, '1 October 1932 – 1 October 1936', 'Doctrinaire Liberal', '正统自由党'),
    ('R019473', 1936, 1939, F, CT, PRES, '1 October 1936 – 16 December 1939', 'died in office; Ezequiel Fernández acting 16–18 December 1939, ' + U1,
     '在任去世；埃塞基耶尔·费尔南德斯1939年12月16—18日代理，' + U1Z),
    ('R019474', 1939, 1940, T, CT, PRES, '18 December 1939 – 1 October 1940', '', ''),
    ('R019475', 1940, 1941, F, CT, PRES, '1 October 1940 – 9 October 1941', 'his constitution of 1941; deposed while abroad', '其1941年宪法；出国期间被推翻'),
    ('R019476', 1941, 1945, F, CT, PRES, '9 October 1941 – 15 June 1945', 'named after the coup, acting to 21 October 1941 (WorldStatesmen)', '政变后获任，'
     '至1941年10月21日为代理（WorldStatesmen）'),
    ('R019477', 1945, 1948, F, CT, PRES, '15 June 1945 – 1 October 1948', 'provisional, elected by the constituent assembly (enwiki to 7 August 1948); '
     'Obarrio\'s rival government of 12–13 July 1948, ' + U1, '临时，由制宪会议选出（英文维基作至1948年8月7日）；奥瓦里奥1948年7月12—13日之对立政府，' + U1Z),
    ('R019478', 1948, 1949, F, CT, PRES, '1 October 1948 – 28 July 1949', 'left office ill and died 23 August 1949', '因病离职，1949年8月23日去世'),
    ('R019479', 1949, 1949, F, CT, PRES, '28 July – 24 November 1949', 'acting to 23 August 1949; forced by Remón to resign (20 November) and withdrew the '
     'resignation; Chiari sworn in 20–24 November 1949, ' + U1, '至1949年8月23日为代理；为雷蒙所迫辞职（11月20日）后撤回辞呈；恰里1949年11月20—24日宣誓就职，' + U1Z),
    ('R019480', 1949, 1951, F, CT, PRES, '24 November 1949 – 9 May 1951', 'installed by Remón\'s police as the winner of 1948; deposed', '由雷蒙之警察'
     '作为1948年选举之胜者扶立；被推翻'),
    ('R019481', 1951, 1952, F, CT, PRES, '9 May 1951 – 1 October 1952', 'vice-president, acting to 25 May 1951 (WorldStatesmen)', '副总统，至1951年5月25日为代理'
     '（WorldStatesmen）'),
    ('R019482', 1952, 1955, F, CT, PRES, '1 October 1952 – 2 January 1955', 'assassinated', '遇刺身亡'),
    ('R019483', 1955, 1955, F, CT, PRES, '2 January – 29 March 1955', 'suspended 15 January and removed by the assembly (29 March 1955)', '1月15日被停职，'
     '1955年3月29日为议会罢免'),
    ('R019484', 1955, 1956, F, CT, PRES, '15 January 1955 – 1 October 1956', 'acting for Guizado to 29 March 1955, then president', '至1955年3月29日代理吉萨多，'
     '其后任总统'),
    ('R019485', 1956, 1960, F, CT, PRES, '1 October 1956 – 1 October 1960', 'CPN', '全国爱国联盟'),
    ('R019486', 1960, 1964, F, CT, PRES, '1 October 1960 – 1 October 1964', 'PLN; the flag riots of January 1964 and the break with the United States; '
     'Bernardino González acting 17–23 March 1963, ' + U1, '国家自由党；1964年1月国旗骚乱与对美断交；贝尔纳迪诺·冈萨雷斯1963年3月17—23日代理，' + U1Z),
    ('R019488', 1964, 1968, F, CT, PRES, '1 October 1964 – 1 October 1968', 'impeached by the assembly in March 1968 but kept in office by the Guard (Delvalle '
     '"in dissidence" 24 March – 5 April 1968, ' + U1 + '); Arnulfo Arias 1–11 October 1968, ' + U1, '1968年3月遭议会弹劾，然由警卫队保其在任（德尔巴列1968年3月24日—'
     '4月5日为对立政府，' + U1Z + '）；阿努尔福·阿里亚斯1968年10月1—11日，' + U1Z),
    ('R019489', 1968, 1969, F, CT, JP, '13 October 1968 – 19 December 1969', 'President of the Provisional Junta named by the National Guard, with Colonel '
     'Urrutia (D5 a); the military junta of 12–13 October 1968, ' + U1, '国民警卫队任命之临时执政委员会主席，与乌鲁蒂亚上校共治（D5 a）；1968年10月12—13日之军人执政'
     '委员会，' + U1Z),
    ('R019492', 1969, 1978, F, CT, PRES, '19 December 1969 – 11 October 1978', 'president of the Provisional Junta to 11 October 1972, then president under '
     'the constitution of 1972', '至1972年10月11日为临时执政委员会主席，其后依1972年宪法任总统'),
    ('R019493', 1978, 1982, F, CT, PRES, '11 October 1978 – 31 July 1982', 'elected by the Assembly of Representatives; forced out by Paredes', '由代表大会'
     '选出；为帕雷德斯所迫下台'),
    ('R019495', 1982, 1984, F, CT, PRES, '31 July 1982 – 13 February 1984', 'forced out', '被迫下台'),
    ('R019497', 1984, 1984, F, CT, PRES, '13 February – 11 October 1984', 'vice-president', '副总统'),
    ('R019498', 1984, 1985, F, CT, PRES, '11 October 1984 – 28 September 1985', 'declared winner of the fraudulent election of 1984; forced out by '
     'Noriega', '1984年舞弊选举中被宣布获胜；为诺列加所迫下台'),
    ('R019499', 1985, 1988, F, CT, PRES, '28 September 1985 – 26 February 1988', 'vice-president (enwiki: acting); dismissed after he tried to remove '
     'Noriega', '副总统（英文维基：代理）；试图撤换诺列加后被罢免'),
    ('R019500', 1988, 1989, T, CT, PRES, '26 February 1988 – 1 September 1989', 'named by the assembly under Noriega', '诺列加控制下由议会任命'),
    ('R019501', 1989, 1989, F, CT, PRES, '1 September – 20 December 1989', 'provisional, after the annulled election of May 1989; deposed by the invasion',
     '临时，于1989年5月选举被宣布无效之后；为入侵推翻'),
    ('R019502', 1989, 1994, F, CT, PRES, '20 December 1989 – 1 September 1994', 'sworn in at a United States base as the winner of May 1989', '作为1989年5月'
     '选举之胜者于美国基地宣誓就职'),
    ('R019503', 1994, 1999, F, CT, PRES, '1 September 1994 – 1 September 1999', 'PRD', '民主革命党'),
    ('R019504', 1999, 2004, F, CT, PRES, '1 September 1999 – 1 September 2004', 'Arnulfista Party; the canal handed over on 31 December 1999', '阿努尔福党；'
     '1999年12月31日接收运河'),
    ('R019505', 2004, 2009, F, CT, PRES, '1 September 2004 – 1 July 2009', 'PRD', '民主革命党'),
    ('R019506', 2009, 2014, F, CT, PRES, '1 July 2009 – 1 July 2014', 'Democratic Change', '民主变革党'),
    ('R019507', 2014, 2019, F, CT, PRES, '1 July 2014 – 1 July 2019', 'Panameñista Party', '巴拿马主义党'),
    ('R019508', 2019, 2024, F, CT, PRES, '1 July 2019 – 1 July 2024', 'PRD', '民主革命党'),
    ('R019509', 2024, '', F, CT, PRES, '1 July 2024 – present', 'Realizing Goals; in office in November 2026 (The Rio Times, La Prensa)', '实现目标党；2026年11月'
     '仍在任（The Rio Times、《新闻报》）')]
for rid, s, e, act, cert, title, dr, xen, xzh in ROWS:
    chk(PAN, rid, s, e, act, cert, title, dr, xen, xzh)
# D4 a: the commanders behind the presidents
for rid, s, e, dr, xen, xzh in [
        ('R019491', 1968, 1981, '11 October 1968 – 31 July 1981', 'led the coup of 1968; "Maximum Leader of the Panamanian Revolution" with powers under '
         'the constitution of 1972 to 11 October 1978; killed in an air crash (D4 a)', '领导1968年政变；依1972年宪法至1978年10月11日为拥有权力之“巴拿马革命最高领袖”；'
         '坠机身亡（D4 a）'),
        ('R019494', 1982, 1983, '3 March 1982 – 12 August 1983', 'forced Royo out (D4 a)', '迫使罗约下台（D4 a）'),
        ('R019496', 1983, 1989, '12 August 1983 – 20 December 1989', 'commander of the Panama Defense Forces from 29 September 1983, "Maximum Leader of '
         'National Liberation" from 15 December 1989; deposed by the invasion (D4 a)', '1983年9月29日起任巴拿马国防军司令，1989年12月15日起为“民族解放最高领袖”；为入侵'
         '推翻（D4 a）')]:
    chk(PAN, rid, s, e, F, CT, CNG, dr, xen, xzh, role='effective_ruler')
add(PAN, 'Florencio Flores Aguilar', '弗洛伦西奥·弗洛雷斯·阿吉拉尔', 1981, 1982, F, PB, CNG, '1 August 1981 – 3 March 1982', 'Torrijos\'s successor in '
    'command (WorldStatesmen only; "31 Jun 1981" there) (D4 a)', '托里霍斯之指挥继任者（仅见于WorldStatesmen；该站作“1981年6月31日”）（D4 a）', role='effective_ruler')
# D6 a: rival governments of a month or more
add(PAN, 'Jeptha Brawner Duncan', '杰弗塔·布劳纳·邓肯', 1945, 1945, F, DP, PRES, '15 February – 15 June 1945', 'acting, in dissidence, named by the '
    'dissolved assembly against de la Guardia (WorldStatesmen only) (D6 a)', '代理，对立政府，由被解散之议会任命以对抗德拉瓜迪亚（仅见于WorldStatesmen）（D6 a）')
add(PAN, 'Eric Arturo Delvalle', zname('R019499'), 1988, 1989, F, DP, PRES, '26 February 1988 – 1 September 1989', 'continued in rebellion after his '
    'dismissal, recognised by the United States, from January 1989 in exile in Miami (WorldStatesmen) (D6 a)', '被罢免后继续对抗，获美国承认，1989年1月起流亡迈阿密'
    '（WorldStatesmen）（D6 a）')
# --- the State of the Isthmus and the Bayano maroons
add(IST, 'Tomás de Herrera', '托马斯·德埃雷拉', 1840, 1841, F, CT, HOS, '18 November 1840 – 31 December 1841', 'Superior Civil Chief of the State of '
    'Panama to 20 March 1841, Superior Chief of State to 11 June 1841, then President of the State of the Isthmus (WorldStatesmen; enwiki "Superior Chief '
    'of State" to 8 June 1841)', '至1841年3月20日为巴拿马州最高民政首领，至1841年6月11日为最高国家首领，其后为地峡国总统（WorldStatesmen；英文维基作“最高国家首领”至1841年'
    '6月8日）')
add(BAY, 'Bayano', '巴亚诺', 1552, 1558, F, PB, KG, 'c. 1552 – c. 1558', '"El Rey Negro Bayano", chosen king by the cimarrones; captured by Ursúa and sent '
    'to Peru and Spain (Aguado; La Prensa)', '“黑人王巴亚诺”，为逃奴推举为王；为乌尔苏亚所擒并送往秘鲁与西班牙（阿瓜多；《新闻报》）', sp=CA, ep=CA)

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, **kw):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **kw)
SPANS = {CR1: (1838, 1948), CR2: (1948, ''), PAN: (1903, ''), IST: (1840, 1841), BAY: (1552, 1558)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, **kw):
    s0, e0 = SPANS[pid_]
    lo = s0 if s is None else max(int(s), s0)
    hi = e0 if e is None else e
    A(pid_, attr, val, role, lo, hi, nen, nzh, cert=cert, sp=XA if lo == s0 and pid_ != BAY else '',
      ep=XA if (hi == e0 and hi != '' and pid_ != BAY) else '', **kw)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
SH = lambda p, y: dict(share_pct=str(p), share_year=str(y))

# Costa Rica, the First Republic
AS(CR1, 'language', 'lang.spanish', 'official', 'Spanish, the language of government and law', '西班牙语，政府与法律之语言', CT)
AS(CR1, 'language', 'lang.spanish', 'predominant', 'Spanish the language of nearly all Costa Ricans (English-based creole among the West Indian workers '
   'of Limón from the 1870s)', '几乎全体哥斯达黎加人之语言（1870年代起利蒙之西印度工人操英语基础克里奥尔语）', PB)
AS(CR1, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state under every constitution (the liberal laws of 1884 '
   'secularised schools and cemeteries)', '天主教，历部宪法所定之国教（1884年自由派法律使学校与公墓世俗化）', CT)
AS(CR1, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population', '天主教徒几占全部人口', PB)
AS(CR1, 'ethnic_group', 'eth.blanco', 'majority', 'Whites and mestizos of the Central Valley, counted together as the majority (the census of 1864 '
   'distinguished few Indigenous and Black inhabitants)', '中央谷地之白人与梅斯蒂索人，合计为多数（1864年人口普查所记原住民与黑人甚少）', PB)
AS(CR1, 'capital', 'place.san_jose', 'seat', 'San José, the capital since 1823 and fixed by Carrillo (1838)', '圣何塞，1823年起为首都，卡里略定之（1838年）', CT)
GT(CR1, [(1838, 1842, 'gov.personalist', CT, 'Carrillo\'s rule by decree, head for life from 1841 (D1 a)', '卡里略以法令统治，1841年起为终身元首（D1 a）'),
         (1842, 1870, 'gov.rep.presidential', PB, 'Heads of state and presidents chosen by elections and coups; the Republic from 1848', '经选举与政变产生之'
          '国家元首与总统；1848年起为共和国'),
         (1870, 1882, 'gov.personalist', CT, 'Guardia\'s rule as provisional chief, president and power behind the presidents (D1 a)', '瓜迪亚以临时首领、总统'
          '及总统背后之实权者身份统治（D1 a）'),
         (1882, 1917, 'gov.rep.presidential', PB, 'Liberal presidents under the constitution of 1871, indirect elections; the opposition\'s victory of '
          '1889', '依1871年宪法之自由派总统，间接选举；1889年反对派获胜'),
         (1917, 1919, 'gov.personalist', CT, 'Tinoco\'s dictatorship (D1 a)', '蒂诺科之独裁（D1 a）'),
         (1919, 1948, 'gov.rep.presidential', CT, 'Presidents elected under the restored constitution of 1871, the secret ballot from 1925', '依恢复之1871年'
          '宪法选出之总统，1925年起秘密投票')])
# Costa Rica, the Second Republic
AS(CR2, 'language', 'lang.spanish', 'official', 'Spanish, the official language (constitution of 1949, art. 76)', '西班牙语，官方语言（1949年宪法第76条）', CT)
AS(CR2, 'language', 'lang.spanish', 'predominant', 'Spanish the language of nearly all Costa Ricans', '几乎全体哥斯达黎加人之语言', PB)
AS(CR2, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state (constitution of 1949, art. 75)', '天主教，国教（1949年宪法第75条）', CT)
AS(CR2, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population until the evangelical growth', '天主教徒几占全部人口，至福音派增长',
   PB, e=1980)
AS(CR2, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1980, e=2010)
AS(CR2, 'religion', 'rel.catholicism', 'major', 'Catholics 47.5% in 2021 (WorldStatesmen)', '2021年天主教徒47.5%（WorldStatesmen）', PB, s=2010, **SH(47.5, 2021))
AS(CR2, 'religion', 'rel.protestantism', 'minor', 'Evangelicals growing from the 1970s', '1970年代起福音派增长', PB, s=1980, e=2010)
AS(CR2, 'religion', 'rel.protestantism', 'major', 'Evangelicals and Pentecostals 19.8% and other Protestants 1.2% in 2021 (WorldStatesmen)', '2021年福音派与'
   '五旬节派19.8%，其他新教1.2%（WorldStatesmen）', PB, s=2010, **SH(21, 2021))
AS(CR2, 'ethnic_group', 'eth.blanco', 'predominant', 'White or mestizo 83.6% in the census of 2011, one census category (WorldStatesmen); mulatto 6.7%, '
   'Indigenous 2.4%', '2011年人口普查白人或梅斯蒂索人83.6%，为同一普查类别（WorldStatesmen）；穆拉托6.7%，原住民2.4%', CT, **SH(83.6, 2011))
AS(CR2, 'capital', 'place.san_jose', 'seat', 'San José', '圣何塞', CT)
GT(CR2, [(1948, 1949, 'gov.provisional', CT, 'The Founding Junta of the Second Republic (D2 a)', '第二共和国创建委员会（D2 a）'),
         (1949, '', 'gov.rep.presidential', CT, 'Presidents elected under the constitution of 1949, without an army', '依1949年宪法选出之总统，无军队')])
# Panama
AS(PAN, 'language', 'lang.spanish', 'official', 'Spanish, the official language (constitution of 1972, art. 7)', '西班牙语，官方语言（1972年宪法第7条）', CT)
AS(PAN, 'language', 'lang.spanish', 'predominant', 'Spanish the first language of most Panamanians (English among the West Indian canal workers, the '
   'Indigenous languages in the comarcas)', '多数巴拿马人之母语（西印度运河工人操英语，诸特区操原住民语言）', PB)
AS(PAN, 'religion', 'rel.catholicism', 'predominant', 'Catholics nearly the whole population (the constitutions recognise it as the religion of the '
   'majority, without a state religion)', '天主教徒几占全部人口（历部宪法承认其为多数人之宗教，无国教）', PB, e=1980)
AS(PAN, 'religion', 'rel.catholicism', 'majority', 'Catholics a majority as the evangelical churches grew', '福音派教会增长期间天主教徒仍为多数', PB, s=1980, e=2015)
AS(PAN, 'religion', 'rel.catholicism', 'major', 'Catholics 33.4% in 2023 (WorldStatesmen; earlier surveys gave a larger share)', '2023年天主教徒33.4%'
   '（WorldStatesmen；此前调查比例较高）', PB, s=2015, **SH(33.4, 2023))
AS(PAN, 'religion', 'rel.protestantism', 'minor', 'Protestants among the West Indians, evangelicals growing from the 1970s', '西印度人中之新教徒，1970年代起'
   '福音派增长', PB, s=1980, e=2000)
AS(PAN, 'religion', 'rel.protestantism', 'major', 'Evangelicals a growing minority', '福音派为增长中之少数', PB, s=2000, e=2015)
AS(PAN, 'religion', 'rel.protestantism', 'majority', 'Protestant evangelicals 55% in 2023 (WorldStatesmen)', '2023年新教福音派55%（WorldStatesmen）', PB, s=2015,
   **SH(55, 2023))
AS(PAN, 'ethnic_group', 'eth.mestizo', 'majority', 'Mestizos 65% in the census of 2010 (WorldStatesmen)', '2010年人口普查梅斯蒂索人65%（WorldStatesmen）', CT,
   **SH(65, 2010))
AS(PAN, 'ethnic_group', 'eth.afro_panamanian', 'major', 'People of African descent 31.7% in the census of 2023 (enwiki "Demographics of Panama"); 9.2% '
   'Black and 6.8% mulatto in 2010', '2023年人口普查非洲后裔31.7%（英文维基“Demographics of Panama”）；2010年黑人9.2%、穆拉托6.8%', PB, **SH(31.7, 2023))
AS(PAN, 'capital', 'place.panama_city', 'seat', 'Panama City', '巴拿马城', CT)
GT(PAN, [(1903, 1904, 'gov.provisional', CT, 'The Provisional Government Junta (D3 a)', '临时政府执政委员会（D3 a）'),
         (1904, 1968, 'gov.rep.presidential', PB, 'Presidents under the constitutions of 1904, 1941 and 1946, with coups, police interventions and United '
          'States supervision (no gap, S62)', '1904、1941与1946年宪法下之总统，伴有政变、警察干预与美国监督（无中断，S62）'),
         (1968, 1989, 'gov.military', CT, 'The National Guard\'s regime under Torrijos, Paredes and Noriega (D3 a, D4 a)', '托里霍斯、帕雷德斯与诺列加之国民警卫队'
          '政权（D3 a，D4 a）'),
         (1989, '', 'gov.rep.presidential', CT, 'Presidents elected every five years, without an army (1990)', '每五年选出之总统，无军队（1990年）')])
# the State of the Isthmus and the Bayano maroons
AS(IST, 'language', 'lang.spanish', 'official', 'Spanish', '西班牙语', CT)
AS(IST, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state', '天主教，国教', PB)
AS(IST, 'capital', 'place.panama_city', 'seat', 'Panama City, the seat of the convention and of Herrera\'s government', '巴拿马城，制宪大会与埃雷拉政府之驻地', CT)
GT(IST, [(1840, 1841, 'gov.rep.presidential', PB, 'A superior chief and from June 1841 a president under the constitution of 1841', '最高首领，1841年6月起依'
          '1841年宪法为总统')])
GT(BAY, [(1552, 1558, 'gov.mon', PB, 'A king chosen by the maroons, with captains and a "bishop" (Aguado)', '逃奴推举之国王，下有首领与一位“主教”（阿瓜多）')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (PAN, 'official', 'Republic of Panama', '巴拿马共和国', 1903, '', 'República de Panamá (from 4 November 1903)', 'República de Panamá（1903年11月4日起）'),
        (IST, 'official', 'State of Panama', '巴拿马州', 1840, 1841, 'Estado de Panamá (18 November 1840 – 20 March 1841)', 'Estado de Panamá（1840年11月18日—'
         '1841年3月20日）'),
        (IST, 'official', 'State of the Isthmus', '地峡国', 1841, 1841, 'Estado del Istmo (from 20 March 1841)', 'Estado del Istmo（1841年3月20日起）'),
        (BAY, 'historiographic', 'Kingdom of Bayano', '巴亚诺王国', '', '', '"reino cimarrón de Bayano" (Tardieu)', '“巴亚诺逃奴王国”（塔迪厄）'),
        (CR2, 'official', 'Republic of Costa Rica', '哥斯达黎加共和国', 1948, '', 'República de Costa Rica', 'República de Costa Rica')]:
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
def POP(tab, cens, label_en, label_zh):
    def f(y, cert=PB):
        p = geo(tab, y)
        if y in cens:
            return p, y, 'census', CT, f'census of {y}, {int(round(tab[y] * 1e6)):,} ({label_en})', f'{y}年人口普查，{int(round(tab[y] * 1e6)):,}（{label_zh}）'
        k = sorted(tab); lo = max(x for x in k if x <= y); hi = min(x for x in k if x >= y)
        return p, y, 'estimate', cert, f'interpolated for {y} between the counts of {lo} and {hi} ({label_en})', f'据{lo}年与{hi}年统计内插之{y}年数据（{label_zh}）'
    return f
# Costa Rica: the count of 1824 and the censuses 1864–2022 (IICE, UCR; enwiki)
CRP = {1824: 0.065393, 1864: 0.120499, 1883: 0.182073, 1892: 0.243205, 1927: 0.471524, 1950: 0.800875, 1963: 1.336274, 1973: 1.87178, 1984: 2.416809,
       2000: 3.810179, 2011: 4.301712, 2022: 5.044197}
CP = POP(CRP, {1864, 1883, 1892, 1927, 1950, 1963, 1973, 1984, 2000, 2011, 2022}, 'the census series of the IICE, Universidad de Costa Rica; INEC',
         '哥斯达黎加大学经济科学研究所人口普查系列；国家统计与普查局')
C1 = CL('Republic of Costa Rica', 1840, 2024, 56086)
MEAS = {CR1: [M(56.086, 1840, 'gis', CT, *C1, *CP(1840)), M(56.086, 1845, 'gis', CT, *C1, *CP(1845)), M(56.086, 1855, 'gis', CT, *C1, *CP(1855)),
              M(56.086, 1864, 'gis', CT, *C1, *CP(1864)), M(56.086, 1875, 'gis', CT, *C1, *CP(1875)), M(56.086, 1883, 'gis', CT, *C1, *CP(1883)),
              M(56.086, 1892, 'gis', CT, *C1, *CP(1892)), M(56.086, 1918, 'gis', CT, *C1, *CP(1918)), M(56.086, 1927, 'gis', CT, *C1, *CP(1927)),
              M(56.086, 1944, 'gis', CT, *C1, *CP(1944))],
        CR2: [M(56.086, 1949, 'gis', CT, *C1, *CP(1949)), M(56.086, 1963, 'gis', CT, *C1, *CP(1963)), M(56.086, 2000, 'gis', CT, *C1, *CP(2000)),
              M(56.086, 2018, 'gis', CT, *C1, *CP(2018)), M(56.086, 2022, 'gis', CT, *C1, *CP(2022))]}
# Panama: the count of 1851 (Pérez) and the censuses 1911–2023 (INEC Panamá; the Canal Zone's population excluded)
PAP = {1851: 0.138108, 1911: 0.336742, 1920: 0.446098, 1930: 0.467459, 1940: 0.622576, 1950: 0.805285, 1960: 1.075541, 1970: 1.428082, 1980: 1.805287,
       1990: 2.329329, 2000: 2.839177, 2010: 3.405813, 2023: 4.06478}
PP = POP(PAP, {1911, 1920, 1930, 1940, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2023}, 'the census series of INEC Panamá; the count of 1851 in Pérez',
         '巴拿马国家统计与普查局人口普查系列；佩雷斯所载1851年统计')
P1, P2 = CL('Republic of Panama', 1905, 1999, 82267), CL('Republic of Panama', 2000, 2024, 83323)
PO = ('the official area of 75,417 km² (enwiki infobox; no Cliopatria layer before 1905)', '官方面积75,417平方公里（英文维基信息框；Cliopatria于1905年前无图层）')
MEAS[PAN] = [M(75.417, 1903, 'estimate', CT, *PO, *PP(1903)), M(82.267, 1920, 'gis', CT, *P1, *PP(1920)), M(82.267, 1940, 'gis', CT, *P1, *PP(1940)),
             M(82.267, 1950, 'gis', CT, *P1, *PP(1950)), M(82.267, 1960, 'gis', CT, *P1, *PP(1960)), M(82.267, 1970, 'gis', CT, *P1, *PP(1970)),
             M(82.267, 1980, 'gis', CT, *P1, *PP(1980)), M(82.267, 1985, 'gis', CT, *P1, *PP(1985)), M(82.267, 1990, 'gis', CT, *P1, *PP(1990)),
             M(83.323, 2023, 'gis', CT, *P2, *PP(2023))]
MEAS[IST] = [M(75.417, 1841, 'estimate', PB, 'the provinces of Panama and Veraguas, about the land of present Panama (official 75,417 km²; no Cliopatria '
               'layer)', '巴拿马与贝拉瓜斯两省，约当今巴拿马之土地（官方75,417平方公里；Cliopatria无图层）', 0.13, 1840, 'estimate', PB, 'about 130,000 about 1840 '
               '(Castillero Calvo, BINAL; 119,002 in the count of 1843, Pérez)', '约1840年约十三万（卡斯蒂列罗·卡尔沃，巴拿马国家图书馆；1843年统计119,002，佩雷斯）')]
MEAS[BAY] = [M(1, 1555, 'estimate', DP, 'rough: the Bayano (Chepo) river valley held from the palenque', '粗略：自寨所控制之巴亚诺（奇波）河谷', 0.0012, 1555,
               'estimate', DP, 'rough: the force of 400 to 1,200 maroons (enwiki "Bayano", "Bayano Wars")', '粗略：四百至一千二百名逃奴之武装（英文维基“Bayano”、'
               '“Bayano Wars”）')]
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
SC, SP_ = SRC[CR1], SRC[PAN]
# links to existing events
d.link_event('E08286', CR1, 'party', source=SC)            # the Second Central American Civil War, 1838–1840
d.link_event('E07759', IST, 'party', source=ISW)          # the War of the Supremes
# Costa Rica, the First Republic
ev('Costa Rica\'s separation from the Federation', '哥斯达黎加脱离联邦', 'evt.independence', 1838, 1838, [(CR1, 'party', ST_), (FED, 'affected', '')],
   'Braulio Carrillo\'s government declared Costa Rica separated from the dissolving Federal Republic of Central America (14 November 1838).',
   '布劳利奥·卡里略政府宣布哥斯达黎加脱离解体中之中美洲联邦共和国（1838年11月14日）。', SC)
ev('Decree of Bases and Guarantees', '《基础与保障法令》', 'evt.constitution', 1841, 1841, [(CR1, 'party', '')],
   'Carrillo\'s decree of 8 March 1841 replaced the constitution and made him head of state for life.', '卡里略1841年3月8日之法令取代宪法，使其成为终身国家元首。', SC)
ev('Morazán\'s invasion of Costa Rica', '莫拉桑入侵哥斯达黎加', 'evt.invasion', 1842, 1842, [(CR1, 'party', PH_)],
   'Francisco Morazán landed at Caldera, won over Carrillo\'s army by the Pact of El Jocote (11 April 1842) and ruled until the rising of September; '
   'he was shot at San José on 15 September 1842.', '弗朗西斯科·莫拉桑于卡尔德拉登陆，以《埃尔霍科特协定》（1842年4月11日）争取卡里略之军队，统治至9月起事；1842年9月15日于圣何塞被枪决。',
   SC)
ev('Proclamation of the Republic of Costa Rica', '宣布哥斯达黎加共和国', 'evt.constitution', 1848, 1848, [(CR1, 'party', '')],
   'Castro Madriz proclaimed the Republic of Costa Rica on 31 August 1848, under the constitution of 1847 as reformed in 1848; the new flag followed on '
   '29 September.', '卡斯特罗·马德里斯依1848年修订之1847年宪法于1848年8月31日宣布哥斯达黎加共和国；9月29日采用新国旗。', SC)
ev('Battle of Santa Rosa', '圣罗莎之战', 'evt.battle', 1856, 1856, [(CR1, 'party', ''), (NIC, 'affected', '')],
   'The Costa Rican army routed Walker\'s filibusters at the hacienda of Santa Rosa in Guanacaste (20 March 1856).', '哥斯达黎加军队于瓜纳卡斯特之圣罗莎庄园击溃沃克之冒险者'
   '（1856年3月20日）。', SC, wikidata='Q3246529')
ev('Second Battle of Rivas', '第二次里瓦斯之战', 'evt.battle', 1856, 1856, [(CR1, 'party', ''), (NIC, 'affected', '')],
   'Mora\'s army held Rivas against Walker (11 April 1856), where the drummer Juan Santamaría burned the filibusters\' stronghold.', '莫拉之军队于里瓦斯抵挡沃克'
   '（1856年4月11日），鼓手胡安·圣玛丽亚焚毁冒险者之据点。', SC, wikidata='Q7443116')
ev('Costa Rican coup of 1859', '1859年哥斯达黎加政变', 'evt.coup', 1859, 1859, [(CR1, 'party', PH_)],
   'Officers allied with the coffee families deposed President Mora (14 August 1859); he was shot after a failed landing at Puntarenas (30 September 1860).',
   '与咖啡家族结盟之军官推翻莫拉总统（1859年8月14日）；其于蓬塔雷纳斯登陆失败后被枪决（1860年9月30日）。', SC)
ev('Costa Rican coup of 1870', '1870年哥斯达黎加政变', 'evt.coup', 1870, 1870, [(CR1, 'party', PH_)],
   'Tomás Guardia and the barracks of San José deposed Jesús Jiménez (27 April 1870); Guardia took power in August.', '托马斯·瓜迪亚与圣何塞军营推翻赫苏斯·希门尼斯'
   '（1870年4月27日）；瓜迪亚于8月掌权。', SC)
ev('Costa Rican Constitution of 1871', '1871年哥斯达黎加宪法', 'evt.constitution', 1871, 1871, [(CR1, 'party', '')],
   'Guardia\'s constitution of 7 December 1871, suspended 1877–1882 and 1917–1919, governed Costa Rica until 1948.', '瓜迪亚之1871年12月7日宪法，1877—1882年与'
   '1917—1919年中止，施行至1948年。', SC, wikidata='Q20014207')
ev('1889 Costa Rican general election', '1889年哥斯达黎加大选', 'evt.election', 1889, 1889, [(CR1, 'party', '')],
   'The opposition\'s José Joaquín Rodríguez beat the government\'s candidate; the popular rising of 7 November 1889 forced the government to accept the '
   'result.', '反对派之何塞·华金·罗德里格斯击败政府候选人；1889年11月7日民众起事迫使政府接受结果。', SC, wikidata='Q16492544')
ev('1917 Costa Rican coup d\'état', '1917年哥斯达黎加政变', 'evt.coup', 1917, 1917, [(CR1, 'party', PH_)],
   'War Minister Federico Tinoco deposed President González Flores (27 January 1917).', '陆军部长费德里科·蒂诺科推翻冈萨雷斯·弗洛雷斯总统（1917年1月27日）。', SC,
   wikidata='Q21002917')
ev('Fall of Tinoco', '蒂诺科倒台', 'evt.revolt', 1919, 1919, [(CR1, 'party', PH_)],
   'Student and teacher protests, the Sapoá rising and the murder of Tinoco\'s brother made Tinoco flee (August 1919); the constitution of 1871 was '
   'restored.', '学生与教师之抗议、萨波阿起事及蒂诺科之弟遇害，迫使蒂诺科出逃（1919年8月）；恢复1871年宪法。', SC)
ev('Coto War', '科托战争', 'evt.war', 1921, 1921, [(CR1, 'party', ''), (PAN, 'party', ''), (USA, 'affected', '')],
   'Costa Rica and Panama fought over the Coto region (21 February – 5 March 1921); under United States pressure Panama gave up the land.', '哥斯达黎加与'
   '巴拿马为科托地区交战（1921年2月21日—3月5日）；在美国压力下巴拿马放弃该地。', SC, wikidata='Q5887735')
ev('Social Guarantees', '《社会保障条款》', 'evt.reform', 1943, 1943, [(CR1, 'party', '')],
   'Calderón\'s constitutional chapter of social rights (1942–1943) and the Labour Code of 1943, passed with the Church and the communists.', '卡尔德龙与教会'
   '及共产党人合作通过之宪法社会权利章（1942—1943年）与1943年《劳动法》。', SC, wikidata='Q16570664')
ev('1948 Costa Rican general election', '1948年哥斯达黎加大选', 'evt.election', 1948, 1948, [(CR1, 'party', '')],
   'Otilio Ulate won on 8 February 1948; the Calderonista congress annulled the result (1 March), which set off the civil war.', '奥蒂利奥·乌拉特于1948年2月8日'
   '获胜；卡尔德龙派国会宣布结果无效（3月1日），引发内战。', SC, wikidata='Q5174916')
ev('Costa Rican Civil War', '哥斯达黎加内战', 'evt.civil_war', 1948, 1948, [(CR1, 'party', EN_), (CR2, 'party', ST_)],
   'José Figueres\'s National Liberation Army defeated the government and the communists (12 March – 19 April 1948), some 2,000 dead; the Founding '
   'Junta took power on 8 May.', '何塞·菲格雷斯之民族解放军击败政府与共产党人（1948年3月12日—4月19日），约两千人死亡；创建委员会于5月8日掌权。', SC, wikidata='Q3434218')
# the Second Republic
SC2 = SRC[CR2]
ev('Abolition of the army of Costa Rica', '哥斯达黎加废除军队', 'evt.reform', 1948, 1948, [(CR2, 'party', '')],
   'Figueres declared the army abolished at the Bellavista barracks (1 December 1948); the constitution of 1949 forbade a standing army (art. 12).',
   '菲格雷斯于贝拉维斯塔兵营宣布废除军队（1948年12月1日）；1949年宪法禁止常备军（第12条）。', SC2)
ev('Constitution of Costa Rica', '哥斯达黎加宪法', 'evt.constitution', 1949, 1949, [(CR2, 'party', PH_)],
   'The constitution of 7 November 1949, in force from the next day, when the junta handed power to Ulate.', '1949年11月7日宪法，次日委员会将权力移交乌拉特时生效。', SC2,
   wikidata='Q4231522')
ev('1955 invasion of Costa Rica', '1955年入侵哥斯达黎加', 'evt.invasion', 1955, 1955, [(CR2, 'party', ''), (NIC, 'party', '')],
   'Calderonista exiles backed by Somoza invaded from Nicaragua (January 1955) and were driven back with the help of the OAS and United States aircraft.',
   '获索摩查支持之卡尔德龙派流亡者自尼加拉瓜入侵（1955年1月），在美洲国家组织与美国飞机协助下被击退。', SC2)
ev('Costa Rican debt crisis of 1980–1982', '1980—1982年哥斯达黎加债务危机', 'evt.economic_crisis', 1980, 1982, [(CR2, 'party', PH_)],
   'Carazo suspended payments on the foreign debt (1981); the colón lost most of its value and inflation reached about 90% before Monge\'s adjustment.',
   '卡拉索暂停偿付外债（1981年）；科朗大幅贬值，通胀率在蒙赫调整前达约90%。', SC2)
ev('Esquipulas Peace Agreement', '埃斯基普拉斯和平协议', 'evt.treaty', 1987, 1987, [(CR2, 'party', ''), (NIC, 'party', '')],
   'The Central American presidents signed Óscar Arias\'s peace plan at Esquipulas (7 August 1987); Arias received the Nobel Peace Prize.', '中美洲各国总统于'
   '埃斯基普拉斯签署奥斯卡·阿里亚斯之和平计划（1987年8月7日）；阿里亚斯获诺贝尔和平奖。', SC2, wikidata='Q5399259')
ev('Costa Rican free trade referendum of 2007', '2007年哥斯达黎加自由贸易公投', 'evt.election', 2007, 2007, [(CR2, 'party', '')],
   'The first national referendum approved the free-trade agreement with the United States and Central America (CAFTA-DR) by 51.6% (7 October 2007).',
   '首次全国公投以51.6%批准与美国及中美洲之自由贸易协定（2007年10月7日）。', SC2)
ev('2014 Costa Rican general election', '2014年哥斯达黎加大选', 'evt.election', 2014, 2014, [(CR2, 'party', PH_)],
   'Luis Guillermo Solís of the Citizens\' Action Party won the run-off of 6 April 2014 after his rival withdrew, ending the two-party system.', '公民行动党之'
   '路易斯·吉列尔莫·索利斯于对手退出后赢得2014年4月6日决选，终结两党制。', SC2, wikidata='Q5828737')
ev('2022 Costa Rican general election', '2022年哥斯达黎加大选', 'evt.election', 2022, 2022, [(CR2, 'party', PH_)],
   'Rodrigo Chaves beat José María Figueres in the run-off of 3 April 2022.', '罗德里戈·查韦斯于2022年4月3日决选中击败何塞·玛丽亚·菲格雷斯。', SC2, wikidata='Q109529669')
ev('2026 Costa Rican general election', '2026年哥斯达黎加大选', 'evt.election', 2026, 2026, [(CR2, 'party', '')],
   'Laura Fernández, Chaves\'s chosen successor, won in the first round with about 48% (1 February 2026).', '查韦斯选定之继承者劳拉·费尔南德斯于首轮以约48%得票获胜'
   '（2026年2月1日）。', SC2, wikidata='Q131703615')
# Panama
ev('Hay–Bunau-Varilla Treaty', '《海—布诺-瓦里亚条约》', 'evt.treaty', 1903, 1903, [(PAN, 'party', ''), (USA, 'party', '')],
   'Signed on 18 November 1903 by Bunau-Varilla for Panama: the United States received a ten-mile Canal Zone in perpetuity with rights "as if it were the '
   'sovereign" and guaranteed Panama\'s independence.', '1903年11月18日由布诺-瓦里亚代表巴拿马签署：美国永久获得宽十英里之运河区，享有“如同主权者”之权利，并保证巴拿马独立。', SP_,
   wikidata='Q676676')
ev('Constitution of Panama of 1904', '1904年巴拿马宪法', 'evt.constitution', 1904, 1904, [(PAN, 'party', PH_)],
   'The constitution of 15 February 1904, whose Article 136 allowed the United States to intervene anywhere in Panama to restore order.', '1904年2月15日宪法，'
   '其第136条准许美国于巴拿马任何地方干预以恢复秩序。', SP_)
ev('Panamanian coup of 1931', '1931年巴拿马政变', 'evt.coup', 1931, 1931, [(PAN, 'party', PH_)],
   'The nationalist society Acción Comunal seized the presidential palace (2 January 1931) and deposed Florencio Arosemena; the United States did not '
   'intervene.', '民族主义团体“社区行动”占领总统府（1931年1月2日），推翻弗洛伦西奥·阿罗塞梅纳；美国未予干预。', SP_)
ev('Hull–Alfaro Treaty', '《赫尔—阿尔法罗条约》', 'evt.treaty', 1936, 1939, [(PAN, 'party', ''), (USA, 'party', '')],
   'The treaty of 2 March 1936, ratified by the United States in 1939, ended the guarantee and the intervention right of 1903–1904 and raised the canal '
   'annuity.', '1936年3月2日条约，美国于1939年批准，终结1903—1904年之保证与干预权并提高运河年金。', SP_)
ev('Panamanian coup of 1941', '1941年巴拿马政变', 'evt.coup', 1941, 1941, [(PAN, 'party', PH_)],
   'While Arnulfo Arias was abroad, his ministers and the police chief replaced him with Ricardo Adolfo de la Guardia (9 October 1941).', '阿努尔福·阿里亚斯出国期间，'
   '其部长与警察局长以里卡多·阿道弗·德拉瓜迪亚取而代之（1941年10月9日）。', SP_)
ev('Assassination of José Antonio Remón', '何塞·安东尼奥·雷蒙遇刺', 'evt.assassination', 1955, 1955, [(PAN, 'party', '')],
   'President Remón was machine-gunned at the Juan Franco racetrack (2 January 1955); his successor Guizado was impeached for the murder.', '雷蒙总统于胡安·弗朗科'
   '赛马场遭机枪扫射身亡（1955年1月2日）；其继任者吉萨多因此案被弹劾。', SP_)
ev('Martyrs\' Day', '烈士日', 'evt.revolt', 1964, 1964, [(PAN, 'party', ''), (USA, 'party', '')],
   'The riots over the Panamanian flag at Balboa High School in the Canal Zone (9–12 January 1964) left 21 Panamanians and four Americans dead; Panama '
   'broke relations with the United States.', '运河区巴尔博亚中学之巴拿马国旗事件引发骚乱（1964年1月9—12日），21名巴拿马人与4名美国人死亡；巴拿马与美国断交。', SP_, wikidata='Q1426779')
ev('1968 Panamanian coup d\'état', '1968年巴拿马政变', 'evt.coup', 1968, 1968, [(PAN, 'party', PH_)],
   'The National Guard under Torrijos and Martínez deposed Arnulfo Arias eleven days after his inauguration (11 October 1968).', '托里霍斯与马丁内斯领导之国民警卫队'
   '于阿努尔福·阿里亚斯就职十一天后将其推翻（1968年10月11日）。', SP_, wikidata='Q5882533')
ev('Torrijos–Carter Treaties', '《托里霍斯—卡特条约》', 'evt.treaty', 1977, 1979, [(PAN, 'party', PH_), (USA, 'party', '')],
   'Signed on 7 September 1977 and ratified in 1978: the Canal Zone was abolished on 1 October 1979 and the canal passed to Panama on 31 December 1999.',
   '1977年9月7日签署，1978年批准：运河区于1979年10月1日撤销，运河于1999年12月31日移交巴拿马。', SP_, wikidata='Q277343')
ev('Death of Omar Torrijos', '奥马尔·托里霍斯之死', 'evt.succession', 1981, 1981, [(PAN, 'party', '')],
   'Torrijos died when his aircraft crashed in Coclé (31 July 1981); the command of the Guard passed to Flores, Paredes and Noriega.', '托里霍斯之座机于科克莱坠毁身亡'
   '（1981年7月31日）；警卫队指挥权先后归弗洛雷斯、帕雷德斯与诺列加。', SP_)
ev('Noriega\'s assumption of command', '诺列加接掌兵权', 'evt.succession', 1983, 1983, [(PAN, 'party', PH_)],
   'Manuel Noriega succeeded Paredes as commander of the National Guard (12 August 1983) and made it the Panama Defense Forces.', '曼努埃尔·诺列加接替帕雷德斯任'
   '国民警卫队司令（1983年8月12日），将其改组为巴拿马国防军。', SP_)
ev('1989 Panamanian general election', '1989年巴拿马大选', 'evt.election', 1989, 1989, [(PAN, 'party', '')],
   'The opposition\'s Guillermo Endara won on 7 May 1989; Noriega annulled the election and his paramilitaries beat the opposition leaders.', '反对派之吉列尔莫·'
   '恩达拉于1989年5月7日获胜；诺列加宣布选举无效，其准军事人员殴打反对派领袖。', SP_, wikidata='Q7129988')
ev('United States invasion of Panama', '美国入侵巴拿马', 'evt.invasion', 1989, 1990, [(PAN, 'party', PH_), (USA, 'party', '')],
   'Operation Just Cause (20 December 1989 – 31 January 1990) overthrew Noriega, who surrendered on 3 January 1990; Endara was sworn in at a United States '
   'base.', '“正义事业行动”（1989年12月20日—1990年1月31日）推翻诺列加，其于1990年1月3日投降；恩达拉于美国基地宣誓就职。', SP_, wikidata='Q459282')
ev('Panama Canal handover', '巴拿马运河移交', 'evt.treaty', 1999, 1999, [(PAN, 'party', PH_), (USA, 'party', '')],
   'Under the Torrijos–Carter Treaties the United States handed the canal and the last bases to Panama on 31 December 1999.', '依《托里霍斯—卡特条约》，美国于'
   '1999年12月31日将运河与最后之基地移交巴拿马。', SP_)
ev('2023 Panamanian protests', '2023年巴拿马抗议', 'evt.revolt', 2023, 2023, [(PAN, 'party', '')],
   'Protests against the contract of the Cobre Panamá mine (October–November 2023) ended when the Supreme Court declared it unconstitutional and the mine '
   'closed.', '反对巴拿马铜矿合同之抗议（2023年10—11月）以最高法院宣布该合同违宪、矿山关闭告终。', SP_, wikidata='Q123415710')
# the State of the Isthmus and the Bayano maroons
ev('Proclamation of the State of the Isthmus', '宣布地峡国', 'evt.independence', 1840, 1841, [(IST, 'party', ST_), (COL, 'affected', '')],
   'An assembly at Panama City proclaimed the province a sovereign state (18 November 1840); with Veraguas it became the State of the Isthmus by the '
   'fundamental law of 18 March 1841.', '巴拿马城之议会宣布该省为主权国家（1840年11月18日）；依1841年3月18日基本法与贝拉瓜斯组成地峡国。', ISW)
ev('Reincorporation of the Isthmus into New Granada', '地峡重新并入新格拉纳达', 'evt.annexation', 1841, 1841, [(IST, 'party', EN_), (COL, 'party', '')],
   'After the government of New Granada won the War of the Supremes, the convention agreed to rejoin it (31 December 1841; effective 16 March 1842).',
   '新格拉纳达政府赢得至上者战争后，制宪大会同意重新并入（1841年12月31日；1842年3月16日生效）。', ISW)
ev('Bayano Wars', '巴亚诺战争', 'evt.war', 1552, 1558, [(BAY, 'party', ST_), (CAS, 'party', '')],
   'The maroons of King Bayano raided the road between Panama and Nombre de Dios from their palenque on the Bayano river (c. 1552 – 1558); the second war '
   '(1579–1582) ended with the peace settlements.', '巴亚诺王之逃奴自巴亚诺河之寨袭击巴拿马与农布雷德迪奥斯之间之道路（约1552—1558年）；第二次战争（1579—1582年）以和平安置告终。',
   BYW, wikidata='Q21070659', start_precision=CA, end_precision=CA)
ev('Capture of Bayano', '巴亚诺被擒', 'evt.battle', 1558, 1558, [(BAY, 'party', EN_), (CAS, 'party', '')],
   'Pedro de Ursúa, sent by the viceroy Cañete, drugged Bayano and his captains at a feast under a flag of truce and captured them (c. 1558).',
   '总督卡涅特所派之佩德罗·德乌尔苏亚于停战旗下之宴会中迷倒巴亚诺及其首领并将其擒获（约1558年）。', BYW, start_precision=CA, end_precision=CA)

# ------------------------------------------------------------------ 9. relations
for a, b, typ, s, e, cert, src, nen, nzh in [
        (IST, COL, 'split_from', 1840, '', CT, ISW, 'proclaimed a sovereign state, 18 November 1840', '1840年11月18日宣布为主权国家'),
        (IST, COL, 'merged_into', 1841, '', CT, ISW, 'reincorporated into New Granada, 31 December 1841', '1841年12月31日重新并入新格拉纳达')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. records (D8 a, D9 a)
REC = []
REC.append(d.add_exclusion(name_en='Maroon bands of Tierra Firme other than Bayano\'s kingdom (Felipillo\'s palenque, c. 1549–1551; the parcialidades of '
    'the Bayano, Cerro de Cabra and Portobelo, c. 1560–1582)', name_zh='巴亚诺王国以外之陆地省逃奴诸部（约1549—1551年费利皮略之寨；约1560—1582年巴亚诺、卡夫拉山与'
    '波托韦洛诸部）', start=1549, end=1582, start_precision=CA, end_precision=XA, region_id=REG, outcome='i4', related_polity_id=BAY,
    reason_en='Tested in B6 with the Bayano maroons (S356 C028; D8 a). Felipillo\'s palenque on the Gulf of San Miguel was destroyed within about two '
    'years; after Bayano\'s capture the maroons regrouped in bands, among them the Portobelo band under Luis de Mozambique, "elected king of his rebellion", '
    'and Antón Mandinga, which "formed two independent bands" (La Prensa) and made peace in 1579–1582 (Santiago del Príncipe, Santa Cruz la Real; Hidalgo '
    'Pérez). The sources read do not give their rulers\' years, seats or territories before the peace negotiations, so they are recorded under I4; '
    'under D8 b the Bayano band would continue P02461 to 1582 (S362)',
    reason_zh='于B6与巴亚诺逃奴一并检验（S356 C028；D8 a）。费利皮略位于圣米格尔湾之寨约两年内即被摧毁；巴亚诺被擒后逃奴重组为诸部，其中波托韦洛部由“被推举为其起事之王”之'
    '路易斯·德莫桑比克与安东·曼丁加率领，“组成两个独立之部”（《新闻报》），于1579—1582年议和（圣地亚哥德尔普林西佩、圣克鲁斯拉雷亚尔；伊达尔戈·佩雷斯）。所读资料未载其'
    '首领在议和谈判前之年份、驻地与领土，故依I4记录；若取D8 b，巴亚诺部将使P02461延续至1582年（S362）', source=BYW))
REC.append(d.add_exclusion(name_en='Guna General Congress and its general caciques (1880–1908/1919)', name_zh='古纳大会议及其总酋长（1880—1908/1919年）',
    start=1880, end=1919, start_precision=XA, end_precision=XA, region_id=REG, outcome='i1', related_polity_id=PAN,
    reason_en='Tested in B6 (S356 C041; D9 a). The General Congress first met in 1880 under the general cacique (saila dummad) Inanaginya (1880–1907), '
    'followed by Inabaginya in the east and Simral Colman and Nele Kantule in the west (WorldStatesmen). Colombia\'s law of 4 June 1870 had created '
    'the Tulenega comarca under a commissioner it appointed and recognised the Guna as owners of the land; Inanaginya was "designado como Primer Cacique '
    'de la Comarca Tulenega" and travelled to Bogotá to treat with the presidents (1886, 1907), and Inabaginya was recognised as a general by Colombia and '
    'Panama (Panamá América, La Prensa). A people whose chiefs held the republic\'s commission and recognised its sovereignty is not a polity (I1; as '
    'the Talamanca kings, X1572, and the Icaiché, X1591); the western Guna recognised Panama in 1908 and the eastern in 1919. The Republic of Tule (1925) '
    'is X1574 (S362)',
    reason_zh='于B6检验（S356 C041；D9 a）。大会议于1880年首次召开，由总酋长（saila dummad）伊纳纳金亚（1880—1907年）主持，其后东部为伊纳巴金亚，西部为辛拉尔·科尔曼与'
    '内莱·坎图莱（WorldStatesmen）。哥伦比亚1870年6月4日法律设立图莱内加特区，由其任命之专员管辖，并承认古纳人为土地所有者；伊纳纳金亚“被任命为图莱内加特区首任酋长”，'
    '曾赴波哥大与历任总统交涉（1886、1907年），伊纳巴金亚获哥伦比亚与巴拿马承认为将军（《巴拿马美洲报》、《新闻报》）。其首领持共和国委任并承认其主权之民族不构成政权（I1；'
    '同塔拉曼卡国王，X1572，及伊凯切人，X1591）；西部古纳人于1908年、东部于1919年承认巴拿马。图莱共和国（1925年）为X1574（S362）', source=X2(W, PAW, WSP, XCP)))

# ------------------------------------------------------------------ 11. administrations (W10; D10 a, D11 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Castilla de Oro and Tierra Firme (1510–1717)', name_zh='黄金卡斯蒂利亚与陆地省（1510—1717年）', type='colony', start=1510, end=1717,
    admin_polity_ids=CAS, present_day_codes='PAN;COL', wikidata='Q2941434', source=X2(W, PAW, WSP),
    note_en='W10 (S362; X1571; D10 a): from Santa María la Antigua del Darién (September 1510) and the governorships of Veragua and Castilla de Oro '
            '(1513) under Pedrarias, who founded Panama City (1519), the conquest of the Cueva chiefdoms (X1588), the Gobernación de Tierra Firme (1533) '
            'with the Duchy of Veragua of the Columbus heirs (1537–1556), the audiencias of Panama (1538–1543, 1565–1718), the fairs of Portobelo, the '
            'Bayano maroons (P02461, c. 1552–1558), Morgan\'s sack of Panama (1671) and the Scottish colony at Darién (A0913), until the audiencia was '
            'subordinated and the Viceroyalty of New Granada created (1717; A0824). Counted with the Crown of Castile.',
    note_zh='W10（S362；X1571；D10 a）：自达连之圣玛丽亚拉安提瓜（1510年9月）及佩德拉里亚斯治下之贝拉瓜与黄金卡斯蒂利亚总督辖区（1513年）起，其建巴拿马城（1519年），征服奎瓦诸酋邦'
            '（X1588），陆地省总督辖区（1533年）及哥伦布后人之贝拉瓜公爵领（1537—1556年），巴拿马检审法院（1538—1543年、1565—1718年），波托韦洛集市，巴亚诺逃奴（P02461，约1552—'
            '1558年），摩根洗劫巴拿马（1671年）与达连之苏格兰殖民地（A0913），至检审法院降级、新格拉纳达总督辖区设立（1717年；A0824）止。计入卡斯蒂利亚王国。')
ADM(name_en='Scottish New Caledonia (1698–1700)', name_zh='苏格兰新喀里多尼亚（1698—1700年）', type='colony', start=1698, end=1700, admin_polity_ids=SCO,
    present_day_codes='PAN', wikidata='Q1166080', source=X2(W, PAW, WSP),
    note_en='W10 (S362; X1571; D10 a): the Company of Scotland\'s colony of New Caledonia with its town of New Edinburgh on the Darién coast (3 November '
            '1698), abandoned in June 1699, reoccupied by the second expedition and surrendered to the Spanish siege (11 April 1700); the Darien scheme.',
    note_zh='W10（S362；X1571；D10 a）：苏格兰公司于达连海岸之新喀里多尼亚殖民地及其新爱丁堡镇（1698年11月3日），1699年6月放弃，第二批远征队重新占据后向西班牙围军投降'
            '（1700年4月11日）；达连计划。')
ADM(name_en='Providence Island colony (1630–1641)', name_zh='普罗维登斯岛殖民地（1630—1641年）', type='colony', start=1630, end=1641, admin_polity_ids=ENG,
    present_day_codes='COL', wikidata='Q7252447', source=X2(W, PAW),
    note_en='W10 (S362; X1571; D10 a; handed over by G18): the Puritan colony of the Providence Island Company on Providencia and San Andrés off the '
            'Mosquito Coast, a base for privateering and slaves and the Company\'s dealings with the Miskito, taken by the Spanish (May 1641).',
    note_zh='W10（S362；X1571；D10 a；由G18移交）：普罗维登斯岛公司于莫斯基托海岸外之普罗维登西亚与圣安德烈斯所设之清教徒殖民地，为私掠与奴隶之基地及公司与米斯基托人往来之所，'
            '为西班牙人攻占（1641年5月）。')
ADM(name_en='English and British Bermuda (1612–)', name_zh='英属百慕大（1612年—）', type='colony', start=1612, admin_polity_ids=f'{ENG};{CWE};{GBR}',
    present_day_codes='BMU', wikidata='Q23635', source=X2(W, PAW), end_precision='',
    note_en='W10 (S362; X1571, X1572; D10 a; handed over by G18): settled by the Virginia Company after the wreck of the Sea Venture (1609), with a governor '
            'from 1612; governed by the Somers Isles Company (1615) with an assembly from 1620, a crown colony from 1684, the base of the Royal Navy\'s '
            'North America station, a British Overseas Territory to the present; code BMU added as the Caribbean territory codes (S355 D7 a).',
    note_zh='W10（S362；X1571、X1572；D10 a；由G18移交）：“海上冒险”号失事（1609年）后由弗吉尼亚公司开拓，1612年起设总督；由萨默斯群岛公司治理（1615年），1620年起设议会，1684年起为'
            '王室殖民地，为皇家海军北美基地，至今为英国海外领土；依加勒比诸领土代码之例增设BMU代码（S355 D7 a）。')
ADM(name_en='Panama Canal Zone (1904–1979)', name_zh='巴拿马运河区（1904—1979年）', type='leased_territory', start=1904, end=1979, admin_polity_ids=USA,
    present_day_codes='PAN', wikidata='Q498979', source=X2(W, PAW, WSP),
    note_en='W10 (S362; X1572; D10 a): granted to the United States "in perpetuity" by the Hay–Bunau-Varilla Treaty (18 November 1903) and turned over on 4 '
            'May 1904, governed by the Isthmian Canal Commission and from 1914 by the governors of the Panama Canal, with its own courts, police and '
            'post; the boundary revised in 1955; abolished by the Torrijos–Carter Treaties (1 October 1979), after which the canal area under Panamanian '
            'sovereignty was run by the joint Panama Canal Commission until 31 December 1999.',
    note_zh='W10（S362；X1572；D10 a）：依《海—布诺-瓦里亚条约》（1903年11月18日）“永久”授予美国，1904年5月4日移交，由地峡运河委员会治理，1914年起由巴拿马运河总督治理，自设法院、'
            '警察与邮政；1955年调整边界；依《托里霍斯—卡特条约》撤销（1979年10月1日），其后巴拿马主权下之运河区由联合之巴拿马运河委员会管理至1999年12月31日。')
ADM(name_en='United States occupation of Panama (1989–1990)', name_zh='美国占领巴拿马（1989—1990年）', type='military_occupation', start=1989, end=1990,
    admin_polity_ids=USA, present_day_codes='PAN', wikidata='Q459282', source=X2(W, PAW, WSP),
    note_en='W10 (S362; D11 a): the invasion of 20 December 1989 and the occupation to 31 January 1990 (WorldStatesmen), under General Stiner\'s Joint '
            'Task Force South; Endara\'s government was sworn in on the first day and governed, so no gap (I2 v1.22 T2, S62; as A0911).',
    note_zh='W10（S362；D11 a）：1989年12月20日之入侵与至1990年1月31日之占领（WorldStatesmen），由斯泰纳将军之南方联合特遣部队执行；恩达拉政府于首日宣誓就职并施政，故无中断'
            '（I2 v1.22 T2，S62；同A0911）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21)
for pid_, name, rel_, q, nen, nzh in [
        (CR1, 'Republic of Costa Rica', 'part', 'Q800', 'One layer 1840–2024 (56.1; official 51,100 km²) for both republics (date_check: start +2)',
         '1840—2024年一个图层（56.1；官方51,100平方公里），涵盖两个共和国（date_check：起始+2）'),
        (CR2, 'Republic of Costa Rica', 'part', 'Q800', 'One layer 1840–2024 for both republics; the split of 1948 (S53) is not in Cliopatria',
         '1840—2024年一个图层涵盖两个共和国；1948年之划分（S53）Cliopatria未见'),
        (PAN, 'Republic of Panama', 'same', 'Q804', 'Layers 1905–1999 (82.3) and 2000–2024 (83.3), above the official 75,417 km² (date_check: start +2)',
         '图层1905—1999年（82.3）与2000—2024年（83.3），高于官方75,417平方公里（date_check：起始+2）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on the enwiki pages (imageinfo checked)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (CR1, 1838, 1840, 'Flag of Costa Rica (1838–1840).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', PB, 'The state flag after the separation (WorldStatesmen: '
         'November 1838 – 15 November 1840)', '脱离联邦后之州旗（WorldStatesmen：1838年11月—1840年11月15日）'),
        (CR1, 1840, 1842, 'Flag of Costa Rica (1840–1842).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'White-blue-white (enwiki: "the 1840–42 version '
         'reversed the stripes")', '白蓝白（英文维基：“1840—42年版本将条纹颠倒”）'),
        (CR1, 1842, 1848, 'Flag of Costa Rica (1842–1848).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', PB, 'The flag of the Free State (WorldStatesmen: September '
         '1842 – 29 September 1848)', '自由邦国旗（WorldStatesmen：1842年9月—1848年9月29日）'),
        (CR1, 1848, 1906, 'Flag of Costa Rica (1848–1906).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'The five stripes with the red centre "officially '
         'adopted on 29 September 1848" (enwiki), state flag with the arms of 1848', '“1848年9月29日正式采用”之红色居中五条纹旗（英文维基），附1848年国徽之国家旗'),
        (CR1, 1906, 1948, 'State flag of Costa Rica (1906–1964).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'State flag with the arms of 27 November 1906',
         '附1906年11月27日国徽之国家旗'),
        (CR2, 1948, 1964, 'State flag of Costa Rica (1906–1964).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'State flag with the arms of 1906', '附1906年国徽之国家旗'),
        (CR2, 1964, 1998, 'State flag of Costa Rica (1964–1998).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'State flag with the arms of 21 October 1964',
         '附1964年10月21日国徽之国家旗'),
        (CR2, 1998, '', 'Flag of Costa Rica (state).svg', 'Flag of Costa Rica', '哥斯达黎加国旗', CT, 'State flag with the arms as revised in 1998', '附1998年修订国徽之国家旗'),
        (PAN, 1903, '', 'Flag of Panama.svg', 'Flag of Panama', '巴拿马国旗', CT, 'Made by María de la Ossa de Amador; adopted 20 December 1903 (WorldStatesmen), '
         'by law 48 of 1925 (enwiki); the first version of 4 November 1903 had the blue quarter at the top left', '玛丽亚·德拉奥萨·德阿马多尔制作；1903年12月20日采用'
         '（WorldStatesmen），依1925年第48号法律确立（英文维基）；1903年11月4日之初版蓝色方块位于左上')]:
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
NOARMY = g('C', 'No army; police only.', '无军队；仅有警察。')
ELECT = g('B', 'Competitive elections.', '竞争性选举。')
RT = {
  CR1: [CC(g('C', 'Coffee begins.', '咖啡起步。'), SMALL, OR, OR, DICT, OR),
        CC(g('C', 'Coffee exports grow.', '咖啡出口增长。'), g('D', 'Invaded by Morazán.', '遭莫拉桑入侵。'), OR, OR, COUPS, OR),
        CC(g('B', 'Coffee boom to Britain.', '对英咖啡繁荣。'), g('B', 'Beat Walker, 1856.', '1856年击败沃克。'), OR, OR, g('C', 'Mora\'s strong presidency.', '莫拉之强势总统任期。'),
           g('D', 'Cholera killed a tenth.', '霍乱致十分之一人口死亡。')),
        CC(g('B', 'Coffee prosperity.', '咖啡繁荣。'), SMALL, OR, OR, g('C', 'Oligarchic elections; coups.', '寡头选举；政变。'), OR),
        CC(g('C', 'Railway debt.', '铁路债务。'), SMALL, OR, g('C', 'Atlantic railway begun.', '开建大西洋铁路。'), DICT, g('B', 'Death penalty abolished.', '废除死刑。')),
        CC(g('C', 'Coffee and railway.', '咖啡与铁路。'), SMALL, g('B', 'Free compulsory schooling.', '免费义务教育。'), OR, g('C', 'Liberal reformers; managed votes.', '自由派改革者；受操控之投票。'), OR),
        CC(g('B', 'Coffee and bananas.', '咖啡与香蕉。'), SMALL, g('B', 'Wide literacy.', '识字率高。'), g('C', 'Railway to Limón.', '通往利蒙之铁路。'), g('B', 'Indirect elections, orderly successions.', '间接选举，有序继任。'), OR),
        CC(g('D', 'War-time slump.', '战时萧条。'), SMALL, OR, OR, DICT, g('D', 'Repression.', '镇压。')),
        CC(g('C', 'Depression hit coffee.', '萧条打击咖啡。'), g('D', 'Lost the Coto War\'s battles.', '科托战争中战场失利。'), g('B', 'Schools and press.', '学校与报业。'), OR,
           ELECT, g('C', 'Banana strike, 1934.', '1934年香蕉罢工。')),
        CC(OR, SMALL, g('B', 'University of Costa Rica.', '哥斯达黎加大学。'), OR, g('C', 'Disputed elections; civil war.', '有争议之选举；内战。'), g('A', 'Social security and labour code.', '社会保障与劳动法。'))],
  CR2: [CC(g('C', 'Banks nationalised.', '银行国有化。'), g('C', 'Won the civil war; army abolished.', '赢得内战；废除军队。'), OR, OR, g('C', 'Junta by decree.', '委员会以法令治国。'),
           g('B', 'Reforms kept.', '改革得以保留。')),
        CC(g('B', 'Steady growth; coffee, bananas.', '稳定增长；咖啡与香蕉。'), NOARMY, g('B', 'Universal schooling.', '普及教育。'), g('C', 'Electricity institute.', '电力研究所。'),
           g('A', 'Stable democracy.', '稳定之民主。'), g('A', 'Welfare state.', '福利国家。')),
        CC(g('B', 'Adjustment, then diversified exports.', '调整后出口多元化。'), NOARMY, g('B', 'Peace plan; Nobel.', '和平计划；诺贝尔奖。'), g('B', 'Microchip exports.', '芯片出口。'),
           g('A', 'Stable democracy.', '稳定之民主。'), g('A', 'High life expectancy.', '预期寿命高。')),
        CC(g('B', 'Services and tourism.', '服务业与旅游业。'), NOARMY, OR, g('B', 'Medical devices industry.', '医疗器械产业。'), ELECT, g('B', 'Universal health care.', '全民医疗。')),
        CC(g('B', 'OECD member; growth.', '经合组织成员；增长。'), NOARMY, OR, g('B', 'Medical devices industry.', '医疗器械产业。'), g('B', 'Elections; clashes with courts.', '选举；与法院冲突。'),
           g('C', 'Rising homicides.', '凶杀率上升。'))],
  PAN: [CC(OR, g('D', 'Depends on US guarantee.', '依赖美国保证。'), OR, OR, g('C', 'Founding junta.', '建国执政委员会。'), OR),
        CC(g('B', 'Canal-zone economy.', '运河区经济。'), g('D', 'No army; US interventions.', '无军队；美国干预。'), OR, g('B', 'Canal built.', '运河建成。'),
           g('C', 'Supervised elections.', '受监督之选举。'), g('D', 'West Indian workers excluded.', '西印度工人受排斥。')),
        CC(g('C', 'Depression.', '萧条。'), g('D', 'National Police only.', '仅有国家警察。'), g('B', 'University of Panama.', '巴拿马大学。'), OR, COUPS, OR),
        CC(g('B', 'Wartime base boom.', '战时基地繁荣。'), g('D', 'Police state-makers.', '警察左右政局。'), OR, OR, COUPS, OR),
        CC(g('B', 'Colón free zone; growth.', '科隆自由区；增长。'), g('C', 'National Guard.', '国民警卫队。'), OR, OR, g('C', 'Oligarchic elections.', '寡头选举。'),
           g('D', 'Flag riots, 1964.', '1964年国旗骚乱。')),
        CC(g('B', 'Banking centre.', '银行中心。'), g('C', 'National Guard.', '国民警卫队。'), OR, OR, MILR, g('B', 'Land and labour reforms.', '土地与劳动改革。')),
        CC(g('C', 'Debt grows.', '债务增长。'), g('C', 'National Guard.', '国民警卫队。'), OR, OR, MILR, OR),
        CC(g('D', 'Sanctions; collapse, 1988.', '制裁；1988年崩溃。'), g('C', 'Defense Forces.', '国防军。'), OR, OR, MILR, g('D', 'Repression; murders.', '镇压；谋杀。')),
        CC(g('C', 'Recovery after invasion.', '入侵后复苏。'), NOARMY, OR, OR, ELECT, OR),
        CC(g('A', 'Canal and fastest growth in the region.', '运河与地区最快增长。'), NOARMY, OR, g('B', 'Canal expansion.', '运河扩建。'), ELECT,
           g('C', 'High inequality.', '高度不平等。'))],
  IST: [CC(g('C', 'Transit trade.', '过境贸易。'), SMALL, OR, OR, g('C', 'Constitution of 1841.', '1841年宪法。'), OR)],
  BAY: [CC(g('D', 'Raiding economy.', '劫掠经济。'), g('C', 'Held off Spain for years.', '多年抵挡西班牙。'), g('C', 'Muslim and Christian worship.', '穆斯林与基督教崇拜。'),
           g('D', 'Forest palenque.', '林中之寨。'), g('C', 'Chosen king.', '推举之国王。'), g('C', 'Freedom from slavery.', '摆脱奴役。'))]}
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
assert NEW == ('P02460', 'P02461'), NEW
assert REC == ['X1593', 'X1594'], REC
assert AD == ['A0912', 'A0913', 'A0914', 'A0915', 'A0916', 'A0917'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S362: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', REC, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
