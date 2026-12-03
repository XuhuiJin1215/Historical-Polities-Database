"""S353 — S3-G18-B1: Hispaniola before independence and Haiti. The Empire of Haiti (P00919), the State of Haiti (P00926), the Kingdom of
Haiti (P00939), the Republic of Haiti (P00927) and the Second Empire (P01004) re-phased by government type and their ruler lists checked; the
Taíno cacicazgos of Maguana and Jaragua (R1 a), Enriquillo's Bahoruco and Rigaud's Department of the South added; Maguá, Marién, Higüey,
Agüeybaná's Boriquén, Le Maniel, Goman's Grand'Anse, the rival governments of 1868–1869, Toussaint Louverture's Saint-Domingue and the
governors of Tortuga and the South recorded; Spanish Hispaniola, French Tortuga, Saint-Domingue, the British occupation and the United States
occupation of Haiti as administrations (W10).
Standards v1.65 (R1 a: the Oceania reading of I1 for the Taíno cacicazgos, tier B; R2 a: a regime that declares itself part of the
metropole's state is not a polity; v1.64 R3 a: maroon polities and their treaties; S322 R5 a; S217 R3 a; S309 D1; the S328 labels).
Every ruler row checked against the English Wikipedia ("List of heads of state of Haiti", "List of prime ministers of Haiti" and the articles
named in the sources below) and an independent list: WorldStatesmen "Haiti" (Haiti.htm), read 2026-12-01; office changes after June 2026
checked by web search (Alix Didier Fils-Aimé sole executive since 7 February 2026; the elections postponed to 18 July 2027).
PROPOSED 2026-12-01 (S353). Report notes/sessions/2026-12-01-S353-G18-B1.md. Templates: changes/S351_G17_B6.py, changes/S346_G17_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Jaragua (S352 C003): 'a' added c. 1475–1503, tier B (Bohechío consolidating his rule c. 1475 after the union of Zui and Yáquimo,
     Anacaona his successor 1500; probable) | 'b' non_polity.
  D2 Maguana (C003): 'a' added c. 1470–1496, tier B (Caonabo's dated conquest c. 1470; disputed) | 'b' non_polity.
  D3 Maguá, Marién and Higüey (C003) and Agüeybaná's Boriquén (C004): 'a' non_polity (caciques known only for the contact decade, R1 a) |
     'b' Higüey added 1492–1504 (Cayacoa and his successor Cotubanamá read as a recorded predecessor, +1 polity).
  D4 Enriquillo's Bahoruco (C006): 'a' added 1519–1533 (the Kīngitanga and maroon reading, S345 R3 a; ends with the peace of 1533) | 'b' i3.
  D5 Le Maniel (C012): 'a' non_polity (no common ruler or council: "each governs his family") | 'b' deferred to the Stage 3 close.
  D6 Rigaud's Department of the South (C019): 'a' added 1810–1812 (it proclaimed its own state and dealt with Pétion by treaty; disputed) |
     'b' i1 under the S322 R5 a note (a department of Haiti).
  D7 Goman's Grand'Anse (C018): 'a' i3 (guerrilla zones; Goman recognised Christophe) | 'b' deferred.
  D8 The Republic of the North and the Southern State of Haiti, 1868–1869 (C021): 'a' i3 (rival governments of a civil war that kept
     Haiti's name and constitution, S217 R3 a), with Nissage-Saget and Domingue as rival_claimant rows of the republic | 'b' two polities.
  D9 Pétion's republic (1806–1818): 'a' gov.rep.presidential (a president elected by the Senate, for life from 1816) | 'b' gov.personalist
     from 1816 (+1 phase).
  D10 Boyer's presidency for life (1818–1843): 'a' gov.auth | 'b' gov.personalist.
  D11 Haiti since 1987 (S309 D1): 'a' gov.rep.semi_presidential, premier-presidential by the dismissal test (art. 137-1: the president ends
      the prime minister's duties only on the government's resignation), the prime ministers entered | 'b' president-parliamentary, presidents
      only (−22 rows).
  D12 Aristide in exile (1993–1994): 'a' his row kept as head of state, disputed, beside Cédras as effective ruler | 'b' a rival_claimant row.
  D13 Haiti without an elected president (2021–): 'a' one gov.provisional phase | 'b' split at the Transitional Presidential Council (2024; +1).
  D14 Effective rulers: 'a' Septimus Rameau (1874–1876) and Raoul Cédras (1991–1994) entered as effective_ruler | 'b' noted only (−2 rows).
  D15 Administrations (W10): 'a' Spanish Hispaniola (1492–1697), French Tortuga (1640–1665), Saint-Domingue (1665–1803), the British occupation
      of Saint-Domingue (1793–1798) and the United States occupation of Haiti (1915–1934); Spanish Santo Domingo after 1697 left to B2 | 'b' —.
Run from the repo root:  python changes/S353_G18_B1.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S353')
DATE = '2026-12-01'
W = 'enwiki'
EMP, STA, REP, KIN, EM2 = 'P00919', 'P00926', 'P00927', 'P00939', 'P01004'
OLD = (EMP, STA, KIN, REP, EM2)
CAS, FRK, FRR, GBR, USA, DOM1 = 'P00579', 'P00339', 'P00904', 'P00859', 'P00895', 'P00998'
TAG = ('S3-G18-B1 (S353): ', 'S3-G18-B1（S353）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.caribbean'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-01)
S = dict(
    HAW=('enwiki_haiti_g18b1', 'English Wikipedia, "List of heads of state of Haiti", "List of prime ministers of Haiti", "Haiti", "First Empire of Haiti", '
         '"State of Haiti", "Kingdom of Haiti", "Republic of Haiti (1806–1820)", "Second Empire of Haiti", "Flag of Haiti", "Demographics of Haiti", '
         '"Sylvain Salnave", "Michel Domingue", "Jean-Nicolas Nissage Saget", "André Rigaud", "Jérôme-Maximilien Borgella", "Jean-Baptiste Perrier", '
         '"Alix Didier Fils-Aimé" and the event articles named in the script; frwiki "André Rigaud (militaire)", "Nissage Saget" (built-in browser, '
         'through the API, S353)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Haiti',
         'Dessalines Governor-General 1 January – 22 September 1804, Jacques I 22 September 1804 – 17 October 1806 (crowned 8 October 1804); '
         'Christophe Provisional Chief 17 October 1806 – 17 February 1807, President 17 February 1807 – 28 March 1811, Henry I 28 March 1811 – 8 October '
         '1820; South Haiti: Pétion 17 October 1806 – 29 March 1818 (president for life from 9 October 1816), Boyer 30 March 1818 – 13 February 1843; '
         'every president, provisional president and council to "Alix Didier Fils-Aimé ... 7 February 2026 – Incumbent"; the prime ministers from Célestin '
         '(9 February 1988) to Fils-Aimé (10 November 2024); UN estimates 1950–2021 (3,247,000 in 1950; 11,448,000 in 2021); the census of 2003 '
         '(8,812,245); the flags of 1804–1986; Rigaud "proclama l\'indépendance de l\'État du Sud" (3 November 1810), the Miragoâne pact with Pétion '
         '(2 December 1810), Borgella "négocia ... la réunification du Sud", 21 March 1812; Goman "essentially ran a separate, independent government", '
         '1807–1819, financed by Christophe; Domingue "president of the autonomous states of the south of Haiti" 8 May 1868 – December 1869.'),
    WSH=('worldstatesmen_haiti_g18b1', 'WorldStatesmen, "Haiti" (Haiti.htm; Haiti.html is a 404): Saint-Domingue, the British occupation, Haiti (North), '
         'Haiti, the Department of the South, the Republic of the North, the Southern State of Haiti, the Northern Republic and Artibonite, read '
         '2026-12-01 (S353)', 'https://www.worldstatesmen.org/Haiti.htm',
         'French governors of Tortuga from 30 August 1640 (Levasseur to July 1652); the governors of Saint-Domingue; Toussaint-Louverture 1 April 1797 – '
         '5 May 1802 ("from 4 Mar 1801, captain-general"); British military governors 19 September 1793 – 2 October 1798; "27 Dec 1806 - 26 Oct 1820 '
         'Split between competing North and South regimes"; Blanchet acting 19 January – 10 March 1807; Pétion 10 March 1807 – 29 March 1818; Boyer 1 '
         'April 1818 – 14 March 1843; the presidents, councils and provisional governments with day dates; "Presidents of the Military Government" 1988–'
         '1990; the prime ministers 1988–2024 ("Vacant" 21 October 1997 – 26 March 1999); "Department of the South" 3 November 1810 – 20 March 1812 '
         '(Rigaud general-in-chief, president of the council from 9 January 1811; Borgella from 21 September 1811); "Republic of the North" 25 April 1868 '
         '– 27 December 1869 (Nissage-Saget); "Southern State of Haiti" 8 May 1868 – 27 December 1869 (Domingue); "U.S. occupation" 9 July 1915 – 15 '
         'August 1934.'),
    TAW=('enwiki_taino_g18b1', 'English Wikipedia, "Chiefdoms of Hispaniola", "Jaragua (Hispaniola)", "Caonabo", "Anacaona", "Guarionex", '
         '"Guacanagaríx", "Agüeybaná II", "Enriquillo", "El Maniel", "Taíno", "Taíno language"; eswiki "Taínos de La Española", "Bohechío", "Caonabo", '
         '"Cayacoa", "Cotubanamá", "Agüeybaná", "Enriquillo" (built-in browser, through the API, S353)', 'https://en.wikipedia.org/wiki/Chiefdoms_of_Hispaniola',
         'Five cacicazgos "each headed by a cacique. Below him were lesser caciques presiding over villages or districts and nitaínos"; Jaragua "emerged '
         'as the union of two previous cacicazgos, Zui and Yáquimo", 26 nitaínos, seat at Guava near Léogâne; Maguana 21 nitaínos, centre at Corral de los '
         'Indios; Caonabo, born in the Lucayan islands, "conquered the cacicazgo of Maguana in 1470"; "as of 1475, Bohechío was consolidating his own '
         'rule"; Anacaona ruler of Jaragua after Bohechío\'s death in 1500 (eswiki: c. 1502), captured at the massacre of 1503; Caonabo captured by Ojeda '
         '(March 1495, eswiki; 1494, enwiki), his brother Manicaotex defeated; Cayacoa "dominaba la parte oriental" at contact, Cotubanamá hanged 1504; '
         'Agüeybaná received Ponce de León in 1508, his brother succeeded and led the rising of 1511; Enriquillo rebelled in the Bahoruco 1519–1533, '
         '"aceptó la paz ofrecida por los españoles" (1533), cacique of Boyá to his death (27 September 1535); El Maniel, the maroon settlements of the '
         'border sierras.'),
    HIX=('independent_haiti_g18b1', 'Independent sources (web search extracts, 2026-12-01): Oviedo, Historia general (Vassar translation, Book V) and '
         'Acento (Santo Domingo) on Enriquillo and Barrionuevo (1533); Schwaller, "Contested Conquests" (University of Kansas); "No obedecen a nadie, '
         'sino cada uno gobierna a su familia" (Anuario Colombiano / SciELO, on the maniel of Bahoruco 1785–1795) and Project MUSE on Naranjo (1790); '
         'Wilson, Hispaniola: Caribbean Chiefdoms (1990) and the Florida Museum (S352); the Constitution of 1987, arts. 137 and 137-1, and GlobalSecurity '
         '"Haiti Government"; the IACHR report of 1994; Clio-Infra, Total population of Haiti (built-in browser); Reuters (The Star, 28 October 2026), Al '
         'Jazeera (7 February 2026) and CSIS on the transition (S353)', 'https://www.globalsecurity.org/military/world/haiti/government.htm',
         'Oviedo: Barrionuevo left Santo Domingo on 8 May 1533 and found Enrique at his seat in the mountains; Don Enrique came near Azua on 26 August 1533 '
         'to confirm the peace; Acento: Enriquillo "se someten a la obediencia real" on receiving the cédula; Schwaller: Enrique "lived outside Spanish '
         'control for over a decade"; the maniel of Bahoruco "no obedecen a nadie, sino cada uno gobierna a su familia", Naranjo "founded in 1790 after '
         'years of wrangling"; Wilson: "large cacicazgos ... comprising 70 or more villages under the authority of a paramount cacique"; art. 137-1: "The '
         'President of the Republic shall terminate the duties of the Prime Minister upon the latter\'s submission of the Government\'s resignation"; '
         'GlobalSecurity: the prime minister "cannot be dismissed by the president"; Clio-Infra population (thousands) 1800 723, 1820 938, 1850 1,150, '
         '1870 1,560, 1900 1,809, 1910 2,124, 1920 2,422, 1930 2,751, 1940 3,097; Reuters: the first round moved to 18 July 2027; Al Jazeera: the council '
         '"handed power to US-backed Prime Minister Alix Didier Fils-Aime" (7 February 2026).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {p: X2(W, HAW, WSH, HIX) for p in OLD}
TSRC = X2(W, TAW, HIX)

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
for src, tid, en, zh, nen, nzh, gnd in [
        (TAW, 'title.cacique', 'Cacique', '卡西克', 'Taíno chief of a chiefdom (cacicazgo); kept untranslated as in the historiography (A.4)', '泰诺酋长国（cacicazgo）之酋长；依史学惯例保留原称（A.4）', 'm'),
        (TAW, 'title.cacica', 'Cacica', '女卡西克', 'A woman ruling a Taíno chiefdom (Anacaona of Jaragua)', '统治泰诺酋长国之女性（哈拉瓜之阿纳卡奥纳）', 'f'),
        (WSH, 'title.general_in_chief', 'General-in-Chief', '总司令', 'Commander of a seceded army acting as head of its government (Rigaud in the South, 1810–1811)',
         '兼为政府首脑之分离军队司令（南部之里戈，1810—1811年）', 'n'),
        (WSH, 'title.president_of_the_departmental_council', 'President of the Council', '省议会主席', 'Head of the council of the Department of the South (Les Cayes, 1811–1812)',
         '南部省议会之首脑（莱凯，1811—1812年）', 'n'),
        (HAW, 'title.vice_president_of_the_council_of_secretaries_of_state', 'Vice-President of the Council of Secretaries of State', '国务秘书会议副主席',
         'Septimus Rameau, charged by Domingue\'s decree of 10 September 1874 with the public functions', '依多曼格1874年9月10日法令主持公共事务之塞普蒂默斯·拉莫', 'n')]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gnd)
for src, tid, en, zh, nen, nzh, men, mzh, cc, req in [
        (TAW, 'place.yaguana', 'Yaguana (Guava)', '亚瓜纳（瓜瓦）', 'Seat of the caciques of Jaragua near modern Léogâne', '哈拉瓜酋长之驻地，近今莱奥甘', 'Léogâne', '莱奥甘', 'HTI', 'Léogâne'),
        (TAW, 'place.corral_de_los_indios', 'Corral de los Indios', '印第安人围场', 'The ceremonial plaza of Maguana at Juan de Herrera, San Juan province; no article of its own: '
         'the point is that of San Juan de la Maguana', '马瓜纳之祭祀广场，在圣胡安省胡安德埃雷拉；无专条：坐标取圣胡安—德拉马瓜纳', 'Juan de Herrera, San Juan', '圣胡安省胡安德埃雷拉', 'DOM',
         '~San Juan de la Maguana'),
        (TAW, 'place.bahoruco', 'Sierra de Bahoruco', '巴奥鲁科山脉', 'Enriquillo\'s mountain refuge in south-western Hispaniola', '伊斯帕尼奥拉西南部恩里基约之山中据点', 'Baoruco Mountain Range',
         '巴奥鲁科山脉', 'DOM', 'Baoruco Mountain Range'),
        (WSH, 'place.les_cayes', 'Les Cayes', '莱凯', 'Chief town of the South of Haiti', '海地南部之首府', 'Les Cayes', '莱凯', 'HTI', 'Les Cayes')]:
    d.add_term('places', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', tid, req)
d.add_term('languages', source=TAW, id='lang.taino', en='Taíno', zh='泰诺语', parent='', note_en='The Arawakan language of the Greater Antilles and the Bahamas, extinct in the 16th '
           'century', note_zh='大安的列斯与巴哈马之阿拉瓦克语，16世纪消亡', level='language', iso639_3='tnq')
d.request_wikidata('languages', 'lang.taino', 'Taíno language')
d.add_term('religions', source=TAW, id='rel.taino_religion', en='Taíno religion', zh='泰诺宗教', parent='rel.american_indigenous', note_en='The zemí cults, the behiques and '
           'the cohoba ritual', note_zh='泽米崇拜、贝伊克巫师与科霍巴仪式', level='tradition')
d.request_wikidata('religions', 'rel.taino_religion', 'Indigenous mythologies of the Caribbean')
d.add_term('ethnic_groups', source=TAW, id='eth.taino', en='Taíno', zh='泰诺人', parent='', note_en='The Arawakan people of the Greater Antilles and the Bahamas at contact',
           note_zh='接触时期大安的列斯与巴哈马之阿拉瓦克民族', level='people')
d.request_wikidata('ethnic_groups', 'eth.taino', 'Taíno')
d.add_term('ethnic_groups', source=HAW, id='eth.afro_haitian', en='Afro-Haitians', zh='非洲裔海地人', parent='', note_en='Haitians of African descent (census and survey '
           'category "Black")', note_zh='非洲后裔之海地人（人口普查与调查类别“黑人”）', level='people')
d.request_wikidata('ethnic_groups', 'eth.afro_haitian', 'Afro-Haitians')


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    if nen.startswith('After a'):
        nen, nzh = nen + ' ' + TAG[0].rstrip(': ') + '.', nzh + TAG[1].rstrip('：') + '。'
    else:
        nen, nzh = TAG[0] + nen, TAG[1] + nzh
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=nen, note_zh=nzh, drop_phases=True)
PH = {}

d.set_polity(EMP, source=SRC[EMP], enwiki='First Empire of Haiti', wikidata='Q2006756')
SP(EMP, 1, 1804, 1806, XA, XA, CT,
   'Independence declared at Gonaïves on 1 January 1804 by the generals of the Indigenous Army, with Jean-Jacques Dessalines as Governor-General for '
   'life; proclaimed Emperor Jacques I (22 September 1804, crowned 8 October) under the imperial constitution of 20 May 1805. Nominal start: 1801 '
   '(Toussaint Louverture\'s constitution of 8 July 1801 made him governor for life of Saint-Domingue but declared the island "a single colony, which '
   'is part of the French Empire": recorded i1 under R2 a, S352). One phase. Ends with Dessalines\'s assassination at Pont-Rouge (17 October 1806), '
   'after which Christophe held the north (P00926) and the constituent assembly founded the republic in the south and west (P00927). The empire did '
   'not live on, so no later end is recorded.',
   '1804年1月1日原住民军将领于戈纳伊夫宣布独立，让-雅克·德萨林任终身总督；依1805年5月20日帝国宪法，其于1804年9月22日称帝为雅克一世（10月8日加冕）。名义起始：1801年（杜桑·卢维杜尔1801年'
   '7月8日宪法立其为圣多明克终身总督，然宣称该岛为“法兰西帝国之一部分之单一殖民地”：依R2 a录为i1，S352）。一个阶段。止于德萨林于红桥遇刺（1806年10月17日），其后克里斯托夫据北方'
   '（P00926），制宪会议于南部与西部建立共和国（P00927）。帝国未延续，故不另记其后之终止。')
PH[EMP] = d.rephase(EMP, [
    P(1804, 1806, 'The empire of Dessalines', '德萨林之帝国',
      'From the declaration of independence (1804): the massacre of the remaining French, the imperial constitution of 1805, the campaign against Santo '
      'Domingo (1805), the land verification and the officers\' discontent, until the assassination of Jacques I (17 October 1806).',
      '自独立宣言（1804年）起：屠杀残留法国人，1805年帝国宪法，进攻圣多明各之战役（1805年），土地清查与军官之不满，至雅克一世遇刺（1806年10月17日）止。',
      short=('the whole polity, two years', '政体之全部，两年'))],
    source=SRC[EMP], reason='S353: one phase')

d.set_polity(STA, source=SRC[STA], enwiki='State of Haiti', wikidata='Q2150951')
SP(STA, 1, 1806, 1811, XA, XA, CT,
   'The northern state of Henri Christophe: chosen Provisional Chief of the Haitian Government after Dessalines\'s death (17 October 1806), he was elected '
   'president under the republican constitution of 27 December 1806 but rejected its weak presidency, marched on Port-au-Prince and, repulsed, ruled the '
   'north and the Artibonite from Cap-Haïtien and Milot as President and Generalissimo for life under the constitution of 17 February 1807 (enwiki '
   'dates the State from that constitution). The stored start is his provisional government (no earlier start is claimed: he was a general of the '
   'empire, P00919). One phase. Ends when Christophe proclaimed himself King Henri I (28 March 1811) under a royal constitution: a change of state form '
   '(v1.19 (a), (c); P00939). The State did not live on, so no later end is recorded.',
   '亨利·克里斯托夫之北方国家：德萨林死后（1806年10月17日）其被推为海地政府临时首脑，依1806年12月27日共和宪法当选总统，然拒绝该宪法下之弱势总统职位，进军太子港，受挫后依1807年2月17日'
   '宪法以终身总统兼大元帅自海地角与米洛统治北部与阿蒂博尼特（英文维基以该宪法为海地国之始）。所存起始为其临时政府（未有更早之起始：其为帝国将领，P00919）。一个阶段。止于克里斯托夫'
   '依王国宪法自立为国王亨利一世（1811年3月28日）：国体改变（v1.19 (a)、(c)；P00939）。海地国未延续，故不另记其后之终止。')
PH[STA] = d.rephase(STA, [
    P(1806, 1811, 'Christophe\'s presidency in the north', '克里斯托夫之北方总统任期',
      'From Christophe\'s provisional government (1806): the war with the South, the siege of Port-au-Prince (1807 and 1812), the constitution of 1807, '
      'the fermage of the plantations and the army, until the proclamation of the kingdom (28 March 1811).',
      '自克里斯托夫临时政府（1806年）起：与南方之战，围攻太子港（1807年与1812年），1807年宪法，种植园租佃制与军队，至宣布王国（1811年3月28日）止。',
      short=('the whole polity, five years', '政体之全部，五年'))],
    source=SRC[STA], reason='S353: one phase')

d.set_polity(KIN, source=SRC[KIN], enwiki='Kingdom of Haiti', wikidata='Q1472105')
SP(KIN, 1, 1811, 1820, XA, XA, CT,
   'Kingdom of Henri I in the north, proclaimed on 28 March 1811 (crowned 2 June 1811), with a hereditary nobility, the Code Henry, schools and a royal '
   'press, the capital Cap-Henry and the palace of Sans-Souci at Milot with the Citadelle Laferrière. The stored start is the proclamation (no earlier '
   'start is claimed: the State of Haiti, P00926). One phase. Ends when, after a stroke and a mutiny, Henri I shot himself (8 October 1820) and the north '
   'joined Boyer\'s republic (26 October 1820). His heir Jacques-Victor Henry was killed ten days later without being proclaimed, so no later end is '
   'recorded.',
   '北方亨利一世之王国，1811年3月28日宣布（6月2日加冕），设世袭贵族，颁《亨利法典》，办学校与王家印刷所，都亨利角，于米洛建无忧宫与拉费里埃城堡。所存起始即宣布（未有更早之起始：海地国，'
   'P00926）。一个阶段。止于亨利一世中风且遭兵变后开枪自尽（1820年10月8日），北方归附布瓦耶之共和国（1820年10月26日）。其继承人雅克-维克托·亨利未经宣布，十日后被杀，故不另记其后之终止。')
PH[KIN] = d.rephase(KIN, [
    P(1811, 1820, 'The kingdom of Henri I', '亨利一世之王国',
      'From the proclamation (1811): the coronation and the new nobility, the Code Henry, the building of Sans-Souci and the Citadelle, the war with '
      'the republic and the defence against France (1814), the schools of the 1810s, until the king\'s suicide (8 October 1820).',
      '自宣布王国（1811年）起：加冕与新贵族，《亨利法典》，营建无忧宫与城堡，与共和国之战及抵御法国（1814年），1810年代之学校，至国王自尽（1820年10月8日）止。',
      short=('the whole polity, nine years', '政体之全部，九年'))],
    source=SRC[KIN], reason='S353: one phase')

d.set_polity(EM2, source=SRC[EM2], enwiki='Second Empire of Haiti', wikidata='Q2979717')
SP(EM2, 1, 1849, 1859, XA, XA, CT,
   'Faustin Soulouque, president since 1847, proclaimed himself Emperor Faustin I (26 August 1849; imperial constitution of 20 September 1849, crowned '
   '18 April 1852), a change of state form (R1, v1.19 (a)). The stored start is the proclamation (no earlier start is claimed: his presidency belongs to '
   'the republic, P00927). One phase. His campaigns against the Dominican Republic failed (1849, 1855–1856). Ends when Fabre Geffrard\'s revolution at '
   'Gonaïves deposed him (15 January 1859) and restored the republic. Faustin went into exile and the empire did not live on, so no later end is recorded.',
   '1847年起任总统之福斯坦·苏鲁克自立为皇帝福斯坦一世（1849年8月26日；1849年9月20日帝国宪法，1852年4月18日加冕），国体改变（R1，v1.19 (a)）。所存起始即称帝（未有更早之起始：'
   '其总统任期属共和国，P00927）。一个阶段。其进攻多米尼加共和国之战役均告失败（1849年、1855—1856年）。止于法布尔·热弗拉尔于戈纳伊夫起事将其推翻（1859年1月15日）并恢复共和国。福斯坦流亡，'
   '帝国未延续，故不另记其后之终止。')
PH[EM2] = d.rephase(EM2, [
    P(1849, 1859, 'The empire of Faustin I', '福斯坦一世之帝国',
      'From the proclamation (1849): the imperial nobility and the coronation, the state coffee monopoly and the depreciation of the gourde, the '
      'persecution of the mulatto opposition, the failed invasions of the east (1849, 1855–1856), until Geffrard\'s revolution (January 1859).',
      '自称帝（1849年）起：帝国贵族与加冕，国家咖啡专营与古德贬值，迫害穆拉托反对派，进攻东部失败（1849年、1855—1856年），至热弗拉尔起事（1859年1月）止。')],
    source=SRC[EM2], reason='S353: one phase')

d.set_polity(REP, source=SRC[REP], enwiki='Haiti', wikidata='Q790')
SP(REP, 1, 1806, 1849, XA, XA, CT,
   'Founded by the constituent assembly at Port-au-Prince (constitution of 27 December 1806) after Dessalines\'s death; Christophe, elected president, '
   'refused the office, and the Senate elected Alexandre Pétion (9 March 1807; president for life under the constitution of 2 June 1816): the republic '
   'held the south and west ("South Haiti") while Christophe held the north (P00926, P00939). The stored start is the republic\'s first government of '
   'October–December 1806 (no earlier start is claimed: the empire, P00919). Rigaud\'s Department of the South seceded in 1810–1812 (D6 a, an added '
   'polity). Jean-Pierre Boyer reunited Haiti after Christophe\'s death (October 1820) and took the eastern, formerly Spanish part of the island '
   '(February 1822): the republic ruled all Hispaniola until the Dominican independence of 27 February 1844 (P00998). France recognised Haitian '
   'independence for an indemnity (17 April 1825). Phases follow the government type (A.3): Pétion\'s republic (D9 a); Boyer\'s presidency for life '
   '(D10 a); the presidencies after the Revolution of 1843. Ends 1849 (first span): President Faustin Soulouque proclaimed himself emperor (26 August '
   '1849; P01004).',
   '德萨林死后由太子港制宪会议建立（1806年12月27日宪法）；当选总统之克里斯托夫拒绝就任，参议院选出亚历山大·佩蒂翁（1807年3月9日；依1816年6月2日宪法为终身总统）：共和国据南部与西部'
   '（“南海地”），克里斯托夫据北方（P00926、P00939）。所存起始为共和国1806年10—12月之首届政府（未有更早之起始：帝国，P00919）。里戈之南部省于1810—1812年分离（D6 a，另立政体）。'
   '让-皮埃尔·布瓦耶于克里斯托夫死后（1820年10月）统一海地，并于1822年2月取得岛之东部原西班牙属地：共和国统治全伊斯帕尼奥拉，至1844年2月27日多米尼加独立（P00998）。法国以赔款为条件'
   '承认海地独立（1825年4月17日）。阶段依政体划分（A.3）：佩蒂翁之共和国（D9 a）；布瓦耶之终身总统任期（D10 a）；1843年革命后之诸总统任期。1849年止（第一段）：总统福斯坦·苏鲁克自立为'
   '皇帝（1849年8月26日；P01004）。')
SP(REP, 2, 1859, 1915, XA, XA, CT,
   'After a gap (1849–1859: Faustin Soulouque\'s Second Empire of Haiti, P01004), the republic was re-established by Fabre Geffrard, who put the '
   'constitution of 1846 back in force (1859; §3.3). Phases follow the government type (A.3): Geffrard; Salnave and the civil war of 1868–1869, whose '
   'rival governments of the north and south are recorded i3 (D8 a) with their leaders as rival claimants; the Liberal governments of 1870–1879; '
   'Salomon; the presidencies of 1888–1902 (the civil war of 1888–1889 and Hyppolite\'s Northern Republic, recorded in S352); and Nord Alexis and '
   'the caco presidencies. Ends 1915 (second span): after the killing of President Vilbrun Guillaume Sam, US Marines landed on 28 July 1915 and the '
   'occupation took control of the government (I2 v1.22 T2, S62; A0846).',
   '经中断（1849—1859年：福斯坦·苏鲁克之海地第二帝国，P01004）后，法布尔·热弗拉尔重建共和国，恢复1846年宪法（1859年；§3.3）。阶段依政体划分（A.3）：热弗拉尔；萨尔纳夫与1868—1869年内战，'
   '其南北对立政府录为i3（D8 a），其领导人录为对立主张者；1870—1879年自由派政府；萨洛蒙；1888—1902年诸总统（1888—1889年内战与伊波利特之北方共和国，已于S352记录）；以及诺尔·亚历克西与'
   '“卡科”总统时期。1915年止（第二段）：总统维尔布兰·纪尧姆·萨姆遇害后，美国海军陆战队于1915年7月28日登陆，占领当局掌控政府（I2 v1.22 T2，S62；A0846）。')
SP(REP, 3, 1934, '', XA, '', CT,
   'After a gap (1915–1934: the US occupation from 28 July 1915, A0846: under the treaty of 1915 American officials controlled the customs, finances and '
   'gendarmerie with binding authority, the legislature was dissolved in 1917 and a constitution drafted under US supervision adopted by plebiscite '
   '(1918); presidents were chosen under US control (Dartiguenave, Borno, Roy); I2 v1.22 T2, S62), the republic resumed with the legislature elected in '
   '1930 and the withdrawal of the last US Marines (15 August 1934): the same republic after 19 years, never re-founded (§3.3). The stored start of this '
   'span is the withdrawal (no earlier start is claimed: Vincent, president since 18 November 1930, governed under the occupation). Phases follow the '
   'government type (A.3): Vincent and Lescot; the Revolution of 1946 and Estimé; the junta and Magloire; the provisional governments of 1956–1957; '
   'the Duvaliers (two phases); the military governments of 1986–1990; the election of 1990; the military regime of 1991–1994 (D12 a); the republic '
   'under the constitution of 1987, semi-presidential by the dismissal test (D11 a); the interim of 2004–2006; and the transition without an elected '
   'president since the assassination of Jovenel Moïse (7 July 2021; D13 a): Prime Minister Ariel Henry, the Transitional Presidential Council '
   '(April 2024 – February 2026) and, from 7 February 2026, Prime Minister Alix Didier Fils-Aimé as sole executive, in office in November 2026 with '
   'the elections moved to 18 July 2027. The state continues, so no end is recorded.',
   '经中断（1915—1934年：1915年7月28日起美国占领，A0846：依1915年条约美国官员以有约束力之权限掌控海关、财政与宪兵，议会于1917年被解散，在美国监督下起草之宪法经公投通过（1918年）；'
   '总统在美国控制下产生（达蒂格纳夫、博尔诺、鲁瓦）；I2 v1.22 T2，S62）后，随1930年选出议会及最后一批美国海军陆战队撤离（1934年8月15日），共和国恢复：十九年后仍为同一共和国，从未重建'
   '（§3.3）。本段所存起始即撤军（未有更早之起始：1930年11月18日起任总统之樊尚在占领下施政）。阶段依政体划分（A.3）：樊尚与莱斯科；1946年革命与埃斯蒂梅；军政府与马格卢瓦尔；1956—1957年'
   '临时政府；杜瓦利埃父子（两个阶段）；1986—1990年军政府；1990年选举；1991—1994年军政权（D12 a）；依1987年宪法之共和国，依罢免标准为半总统制（D11 a）；2004—2006年过渡；以及若弗内尔·'
   '莫伊兹遇刺（2021年7月7日；D13 a）后无民选总统之过渡：总理阿里埃尔·亨利、过渡总统委员会（2024年4月—2026年2月），以及2026年2月7日起以总理身份独掌行政之阿利克斯·迪迪埃·菲斯-埃梅，'
   '2026年11月仍在任，选举推迟至2027年7月18日。国家延续，故未记终止。')
PH[REP] = d.rephase(REP, [
    P(1806, 1818, 'Pétion\'s republic', '佩蒂翁之共和国',
      'From the constitution of 1806: Pétion\'s election by the Senate (1807), the war with Christophe, the land grants to soldiers, the secession of '
      'the South (1810–1812), the constitution of 1816 and the presidency for life, the aid to Bolívar (1815–1816), until Pétion\'s death (29 March '
      '1818) (D9 a).',
      '自1806年宪法起：参议院选佩蒂翁为总统（1807年），与克里斯托夫之战，分地予士兵，南部分离（1810—1812年），1816年宪法与终身总统职，援助玻利瓦尔（1815—1816年），至佩蒂翁去世'
      '（1818年3月29日）止（D9 a）。'),
    P(1818, 1843, 'Boyer\'s presidency for life', '布瓦耶之终身总统任期',
      'From Boyer\'s election (1818): the end of Goman\'s revolt, the reunion with the north (1820), the unification of Hispaniola (1822), the French '
      'indemnity of 1825, the Rural Code of 1826, the earthquake of 1842, until the Revolution of 1843 (D10 a).',
      '自布瓦耶当选（1818年）起：戈曼起事告终，与北方重新统一（1820年），统一伊斯帕尼奥拉（1822年），1825年法国赔款，1826年《农村法典》，1842年地震，至1843年革命止（D10 a）。'),
    P(1843, 1849, 'The presidencies after the Revolution of 1843', '1843年革命后之诸总统任期',
      'From Boyer\'s fall (1843): Hérard\'s provisional government and the constitution of 1843, the Dominican independence (1844), the Piquet rising of '
      'the south, the short presidencies of Guerrier, Pierrot and Riché ("la politique de doublure"), Soulouque\'s election (1847) and the massacre of '
      '1848, until he proclaimed the empire (1849).',
      '自布瓦耶下台（1843年）起：埃拉尔之临时政府与1843年宪法，多米尼加独立（1844年），南部皮凯起事，盖里耶、皮埃罗与里切之短暂任期（“替身政治”），苏鲁克当选（1847年）与1848年屠杀，'
      '至其称帝（1849年）止。', short=('the presidencies between Boyer and the empire', '布瓦耶与帝国之间之诸总统任期')),
    P(1859, 1867, 'Geffrard\'s presidency', '热弗拉尔之总统任期',
      'From the restoration of the republic (1859): the Concordat with the Holy See (1860), the Spanish annexation of the Dominican Republic and the '
      'Restoration War next door, the cotton boom, the risings of Salnave, until Geffrard\'s resignation (13 March 1867).',
      '自恢复共和国（1859年）起：与圣座之政教协定（1860年），邻国西班牙兼并多米尼加与复国战争，棉花繁荣，萨尔纳夫之起事，至热弗拉尔辞职（1867年3月13日）止。',
      short=('Geffrard\'s presidency for life', '热弗拉尔之终身总统任期')),
    P(1867, 1870, 'Salnave and the civil war', '萨尔纳夫与内战',
      'From Geffrard\'s resignation (1867): Salnave as Protector and president under the constitution of 1867, his break with the chambers, the cacos '
      'of the north and the civil war of 1868–1869 with the rival governments of the north and the south (D8 a), until his flight and execution '
      '(December 1869 – January 1870) and the provisional government.',
      '自热弗拉尔辞职（1867年）起：萨尔纳夫依1867年宪法为保护者与总统，与两院决裂，北方之“卡科”与1868—1869年内战及南北对立政府（D8 a），至其出逃与被处决（1869年12月—1870年1月）'
      '及临时政府止。', short=('Salnave\'s presidency and the civil war', '萨尔纳夫之总统任期与内战')),
    P(1870, 1879, 'The Liberal governments of 1870–1879', '1870—1879年自由派政府',
      'From Nissage-Saget\'s election (1870): the parliamentary practice of the Liberal and National parties, Domingue and Rameau (1874–1876) and the '
      'treaty with the Dominican Republic (1874), the revolution of 1876 and Boisrond-Canal\'s presidency, until the risings of 1879.',
      '自尼萨热-萨热当选（1870年）起：自由党与国民党之议会政治，多曼格与拉莫（1874—1876年）及与多米尼加之条约（1874年），1876年革命与布瓦龙-卡纳尔之总统任期，至1879年起事止。',
      short=('the governments between the civil war and Salomon', '内战与萨洛蒙之间之诸政府')),
    P(1879, 1888, 'Salomon\'s presidency', '萨洛蒙之总统任期',
      'From Salomon\'s election (1879): the National Bank (1880), the Universal Postal Union (1881), the crushing of the Liberal revolt at Miragoâne '
      '(1883), his re-election (1886), until his fall (10 August 1888).',
      '自萨洛蒙当选（1879年）起：国民银行（1880年），加入万国邮政联盟（1881年），镇压米拉戈阿讷之自由派起事（1883年），连任（1886年），至其下台（1888年8月10日）止。',
      short=('the presidency of the National Party\'s founder', '国民党创始人之总统任期')),
    P(1888, 1902, 'Hyppolite and Sam', '伊波利特与萨姆',
      'From Salomon\'s fall (1888): Légitime\'s presidency and the civil war with Hyppolite\'s Northern Republic (1888–1889), Hyppolite\'s public works '
      'and the Môle Saint-Nicolas affair (1891), Tirésias Simon Sam and the Lüders affair (1897), until his departure (May 1902).',
      '自萨洛蒙下台（1888年）起：莱吉蒂姆之总统任期及其与伊波利特之北方共和国之内战（1888—1889年），伊波利特之公共工程与圣尼古拉角事件（1891年），蒂雷西亚·西蒙·萨姆与吕德斯事件'
      '（1897年），至其离职（1902年5月）止。'),
    P(1902, 1915, 'Nord Alexis and the caco presidencies', '诺尔·亚历克西与“卡科”总统时期',
      'From the civil war of 1902: Nord Alexis\'s presidency and the Consolidation trial, Antoine Simon, Leconte and the explosion of the palace (1912), '
      'the six presidents raised by the cacos (1911–1915), until the killing of Vilbrun Guillaume Sam and the US landing (28 July 1915).',
      '自1902年内战起：诺尔·亚历克西之总统任期与“合并债务”审判，安托万·西蒙，勒孔特与总统府爆炸（1912年），“卡科”拥立之六位总统（1911—1915年），至维尔布兰·纪尧姆·萨姆遇害与美军登陆'
      '（1915年7月28日）止。'),
    P(1934, 1946, 'Vincent and Lescot', '樊尚与莱斯科',
      'From the US withdrawal (1934): Vincent\'s constitution and plebiscites (1935, 1939), the Parsley massacre of Haitians in the Dominican Republic '
      '(1937), Lescot\'s war-time dictatorship and the anti-superstition campaign, until the Revolution of 1946 (January).',
      '自美军撤离（1934年）起：樊尚之宪法与公民投票（1935年、1939年），多米尼加境内屠杀海地人之“欧芹大屠杀”（1937年），莱斯科之战时独裁与“反迷信运动”，至1946年1月革命止。'),
    P(1946, 1950, 'The Revolution of 1946 and Estimé', '1946年革命与埃斯蒂梅',
      'From the Revolution of 1946: Lavaud\'s Military Executive Committee, Estimé\'s election by the assembly (16 August 1946), the labour laws and the '
      'Bicentennial exposition of Port-au-Prince, until the army deposed him (10 May 1950).',
      '自1946年革命起：拉沃之军事执行委员会，议会选出埃斯蒂梅（1946年8月16日），劳工立法与太子港二百周年博览会，至军队将其推翻（1950年5月10日）止。',
      short=('the democratic interlude after Lescot', '莱斯科后之民主插曲')),
    P(1950, 1956, 'The junta and Magloire', '军政府与马格卢瓦尔',
      'From the coup of 1950: Lavaud\'s Government Junta, Colonel Paul Magloire\'s election (October 1950), the coffee boom and tourism, Hurricane Hazel '
      '(1954), until his attempt to extend his term and his fall (12 December 1956).',
      '自1950年政变起：拉沃之政府军政团，保罗·马格卢瓦尔上校当选（1950年10月），咖啡繁荣与旅游业，黑兹尔飓风（1954年），至其谋求延任而下台（1956年12月12日）止。',
      short=('the army\'s rule under Magloire', '马格卢瓦尔治下之军方统治')),
    P(1956, 1957, 'The provisional governments of 1956–1957', '1956—1957年临时政府',
      'From Magloire\'s fall (1956): Pierre-Louis, Sylvain, the Executive Government Council, Fignolé\'s nineteen days and Kébreau\'s Military Council, '
      'until Duvalier took office (22 October 1957).',
      '自马格卢瓦尔下台（1956年）起：皮埃尔-路易，西尔万，执行政府委员会，菲尼奥莱之十九日与凯布罗之军事委员会，至杜瓦利埃就职（1957年10月22日）止。',
      short=('ten months of provisional governments', '十个月之临时政府')),
    P(1957, 1971, 'François Duvalier', '弗朗索瓦·杜瓦利埃',
      'From Duvalier\'s inauguration (1957): the Tontons Macoutes, the purge of the army, the presidency for life (1964), the massacres of 1963–1964 and '
      'the exiles, until his death (21 April 1971).',
      '自杜瓦利埃就职（1957年）起：“通通马库特”，清洗军队，终身总统（1964年），1963—1964年屠杀与流亡，至其去世（1971年4月21日）止。'),
    P(1971, 1986, 'Jean-Claude Duvalier', '让-克洛德·杜瓦利埃',
      'From Jean-Claude Duvalier\'s succession (1971): the assembly industries and foreign aid, the boat people, the swine eradication of the 1980s, the '
      'protests of 1985, until his flight (7 February 1986).',
      '自让-克洛德·杜瓦利埃继位（1971年）起：装配工业与外援，“船民”，1980年代扑杀猪只，1985年抗议，至其出逃（1986年2月7日）止。'),
    P(1986, 1990, 'The military governments of 1986–1990', '1986—1990年军政府',
      'From Duvalier\'s flight (1986): Namphy\'s National Council of Government, the constitution of 1987 and the aborted election of November 1987, '
      'Manigat under the army\'s tutelage (1988), Namphy\'s and Avril\'s military governments, until Avril\'s resignation (10 March 1990).',
      '自杜瓦利埃出逃（1986年）起：南菲之国家治理委员会，1987年宪法与1987年11月流产之选举，军方监护下之马尼加（1988年），南菲与阿夫里尔之军政府，至阿夫里尔辞职（1990年3月10日）止。',
      short=('the army\'s rule after the Duvaliers', '杜瓦利埃之后之军方统治')),
    P(1990, 1991, 'The election of 1990', '1990年选举',
      'From Avril\'s resignation (1990): Ertha Pascal-Trouillot\'s provisional presidency under the constitution of 1987, the election of 16 December '
      '1990, Lafontant\'s failed coup, Aristide\'s inauguration (7 February 1991) and Préval as prime minister, until the coup of 29–30 September 1991.',
      '自阿夫里尔辞职（1990年）起：依1987年宪法之埃尔塔·帕斯卡尔-特鲁约临时总统任期，1990年12月16日选举，拉方唐政变未遂，阿里斯蒂德就职（1991年2月7日）与普雷瓦尔任总理，至1991年'
      '9月29—30日政变止。', short=('the first free election and Aristide\'s first months', '首次自由选举与阿里斯蒂德之最初数月')),
    P(1991, 1994, 'The military regime of 1991–1994', '1991—1994年军政权',
      'From the coup of 1991: Cédras\'s command of the army, the provisional presidents Nérette and Jonassaint and Bazin\'s government, the OAS and UN '
      'embargoes, the Governors Island Accord (1993) and Aristide\'s government in exile (D12 a), until the US-led intervention and Aristide\'s return '
      '(October 1994).',
      '自1991年政变起：塞德拉斯统率军队，临时总统内雷特与若纳桑及巴赞政府，美洲国家组织与联合国禁运，《总督岛协议》（1993年）与阿里斯蒂德之流亡政府（D12 a），至美国主导之干预与阿里斯蒂德'
      '归国（1994年10月）止。', short=('the army\'s rule after the coup of 1991', '1991年政变后之军方统治')),
    P(1994, 2004, 'The constitutional republic of 1994–2004', '1994—2004年宪政共和国',
      'From Aristide\'s return (1994): the disbanding of the army (1995), Préval\'s presidency and the institutional crisis of 1997–1999, the disputed '
      'elections of 2000, Aristide\'s second presidency, until the rebellion and his departure (29 February 2004) (D11 a).',
      '自阿里斯蒂德归国（1994年）起：解散军队（1995年），普雷瓦尔之总统任期与1997—1999年制度危机，有争议之2000年选举，阿里斯蒂德第二任，至叛乱与其离境（2004年2月29日）止（D11 a）。'),
    P(2004, 2006, 'The interim government of 2004–2006', '2004—2006年过渡政府',
      'From Aristide\'s departure (2004): Boniface Alexandre\'s provisional presidency and Latortue\'s government, MINUSTAH, until Préval\'s inauguration '
      '(14 May 2006).', '自阿里斯蒂德离境（2004年）起：博尼法斯·亚历山大之临时总统任期与拉托尔蒂政府，联合国稳定特派团，至普雷瓦尔就职（2006年5月14日）止。',
      short=('the interim after the coup of 2004', '2004年政变后之过渡')),
    P(2006, 2021, 'The elected presidencies of 2006–2021', '2006—2021年民选总统任期',
      'From Préval\'s second inauguration (2006): the earthquake of 12 January 2010 and the cholera epidemic, Martelly, Privert\'s provisional presidency '
      '(2016–2017), Moïse and the protests of 2018–2019, the lapse of parliament (2020), until Moïse\'s assassination (7 July 2021) (D11 a).',
      '自普雷瓦尔第二次就职（2006年）起：2010年1月12日地震与霍乱疫情，马尔泰利，普里韦尔之临时总统任期（2016—2017年），莫伊兹与2018—2019年抗议，议会任期届满（2020年），至莫伊兹遇刺'
      '（2021年7月7日）止（D11 a）。'),
    P(2021, '', 'The transition without an elected president', '无民选总统之过渡',
      'From Moïse\'s assassination (2021): Ariel Henry\'s government, the gang war and the Viv Ansanm coalition, the Transitional Presidential Council '
      '(April 2024 – February 2026), the Kenyan-led mission and the UN Gang Suppression Force, Fils-Aimé as sole executive from 7 February 2026, and the '
      'elections moved to July 2027 (D13 a).',
      '自莫伊兹遇刺（2021年）起：阿里埃尔·亨利政府，帮派战争与“共同生活”联盟，过渡总统委员会（2024年4月—2026年2月），肯尼亚领导之特派团与联合国镇压帮派部队，2026年2月7日起菲斯-埃梅'
      '独掌行政，选举推迟至2027年7月（D13 a）。', short=('the transition since 2021, still open', '2021年以来之过渡，尚未结束'))],
    source=SRC[REP], reason='S353: twenty-two phases by government type')

# ------------------------------------------------------------------ 3. adds: Maguana (D2 a), Jaragua (D1 a), Enriquillo's Bahoruco (D4 a), the South (D6 a)
def NEW(fields, spans, phases, src):
    return d.add_polity(fields=dict(region_id=REG, **fields), spans=spans, phases=phases, ratings={}, source=src)
def SPAN(s, e, sp, ep, cert, src, nen, nzh):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

MAG = NEW(dict(evidence_tier='B', name_en='Cacicazgo of Maguana', name_zh='马瓜纳酋长国', founder_en='Caonabo', founder_zh='卡奥纳博', present_day_codes='DOM',
               enwiki='', wikidata=''),
    [SPAN(1470, 1496, CA, XA, DP, TSRC,
        'The chiefdom of central Hispaniola, tested under R1 a (S352 C003; D2 a): its paramount cacique Caonabo, born in the Lucayan islands, conquered '
        'Maguana about 1470 (enwiki "Anacaona") and ruled its 21 nitaínos (districts) through lesser caciques from the ceremonial centre of the Corral de los '
        'Indios, with tribute in cassava and labour (Wilson 1990: "70 or more villages under the authority of a paramount cacique"). The dated conquest '
        'shows about 25 years of rule, as R1 a asks, but the date is from later accounts and Curet reads the five "kingdoms" partly as a Spanish schema: '
        'certainty disputed. The stored start is the conquest (no earlier start is claimed: the earlier cacicazgo is unrecorded). Caonabo destroyed La '
        'Navidad (1493) and attacked Santo Tomás; captured by Ojeda (March 1495) he died at sea (1496); his brother Manicaotex was defeated and Maguana '
        'was brought under Columbus\'s tribute. Ends with that submission (1496; V1). The chiefdom did not live on, so no later end is recorded. Evidence '
        'tier B (I4 v1.24): first contemporary record 1493 (Columbus\'s second voyage); the conquest of c. 1470 is known from later accounts. No article '
        'of its own in enwiki ("Chiefdoms of Hispaniola" covers the five; S312a).',
        '伊斯帕尼奥拉中部之酋长国，依R1 a检验（S352 C003；D2 a）：其最高酋长卡奥纳博生于卢卡亚群岛，约1470年征服马瓜纳（英文维基“Anacaona”），自“印第安人围场”祭祀中心经次级酋长统治其'
        '二十一个尼泰诺（区），征收木薯与劳役（威尔逊1990：“七十余村落归一最高酋长统辖”）。有年代之征服显示约二十五年之统治，合R1 a之要求，然年代出自后世记述，且库雷将五“王国”部分视为'
        '西班牙之图式：可信度有争议。所存起始即征服（未有更早之起始：此前之酋长国无记载）。卡奥纳博摧毁拉纳维达德（1493年）并进攻圣托马斯；为奥赫达所俘（1495年3月），死于海上（1496年）；'
        '其弟马尼卡奥特克斯战败，马瓜纳纳入哥伦布之贡赋。止于该次臣服（1496年；V1）。酋长国未延续，故不另记其后之终止。证据等级B（I4 v1.24）：最早同时代记载为1493年（哥伦布第二次航行）；'
        '约1470年之征服见于后世记述。英文维基无专条（“Chiefdoms of Hispaniola”合述五国；S312a）。')],
    [P(1470, 1496, 'Caonabo\'s Maguana', '卡奥纳博之马瓜纳',
       'From Caonabo\'s conquest (c. 1470): the alliance with Jaragua through his marriage to Anacaona, the wars with Marién, the destruction of La Navidad '
       '(1493), the attack on Santo Tomás and Caonabo\'s capture (1495), until Manicaotex\'s defeat and the tribute (1496).',
       '自卡奥纳博征服（约1470年）起：借与阿纳卡奥纳之婚姻与哈拉瓜结盟，与马里恩之战，摧毁拉纳维达德（1493年），进攻圣托马斯与卡奥纳博被俘（1495年），至马尼卡奥特克斯战败与纳贡（1496年）止。')],
    TSRC)
JAR = NEW(dict(evidence_tier='B', name_en='Cacicazgo of Jaragua', name_zh='哈拉瓜酋长国', founder_en='Bohechío', founder_zh='博埃奇奥', present_day_codes='HTI;DOM',
               enwiki='Jaragua (Hispaniola)', wikidata='Q6159468'),
    [SPAN(1475, 1503, CA, XA, PB, TSRC,
        'The chiefdom of south-western Hispaniola, the largest of the five, tested under R1 a (S352 C003; D1 a): it "emerged as the union of two previous '
        'cacicazgos, Zui and Yáquimo", and its paramount cacique Bohechío, "as of 1475 ... consolidating his own rule" in the west (enwiki "Anacaona"), '
        'ruled 26 nitaínos through lesser caciques from Yaguana (Guava, near Léogâne), with tribute in cassava and cotton; his sister Anacaona succeeded '
        'him (1500; c. 1502 in eswiki). The union and the recorded succession show about 25 years of paramount rule (R1 a); the reading of the "kingdoms" '
        'is disputed (Curet), so certainty probable. The stored start is Bohechío\'s consolidation (no earlier start is claimed: the union of Zui and '
        'Yáquimo is undated). Jaragua paid tribute to Bartholomew Columbus from 1497 but kept its caciques and sheltered Roldán\'s rebels. Ends with '
        'Ovando\'s massacre of the caciques at Jaragua (1503; V1). Nominal end: 1504 (Anacaona, taken to Santo Domingo, was hanged). Evidence tier B '
        '(I4 v1.24): first contemporary record 1496–1497 (Bartholomew Columbus\'s visits); the earlier reign is known from later accounts.',
        '伊斯帕尼奥拉西南部之酋长国，五国中最大者，依R1 a检验（S352 C003；D1 a）：其“由此前两个酋长国祖伊与亚基莫合并而成”，最高酋长博埃奇奥“至1475年……正在巩固其统治”（英文维基'
        '“Anacaona”），自亚瓜纳（瓜瓦，近莱奥甘）经次级酋长统治二十六个尼泰诺，征收木薯与棉花；其妹阿纳卡奥纳继位（1500年；西班牙文维基作约1502年）。合并与有记载之继位显示约二十五年之'
        '最高统治（R1 a）；“王国”之解读有争议（库雷），故可信度为较可能。所存起始为博埃奇奥之巩固（未有更早之起始：祖伊与亚基莫之合并无年代）。哈拉瓜自1497年向巴尔托洛梅·哥伦布纳贡，然'
        '保有其酋长，并庇护罗尔丹之叛众。止于奥万多于哈拉瓜屠杀诸酋长（1503年；V1）。名义终止：1504年（阿纳卡奥纳被押至圣多明各处绞）。证据等级B（I4 v1.24）：最早同时代记载为1496—1497年'
        '（巴尔托洛梅·哥伦布之来访）；此前之统治见于后世记述。')],
    [P(1475, 1503, 'Bohechío and Anacaona', '博埃奇奥与阿纳卡奥纳',
       'From Bohechío\'s consolidation (c. 1475): the alliance with Maguana, the wars in the south-west (Yuboa, Guacayarima), Bartholomew Columbus\'s '
       'visits and the tribute (1496–1497), Roldán\'s rebels, Anacaona\'s rule (1500), until Ovando\'s massacre (1503).',
       '自博埃奇奥巩固统治（约1475年）起：与马瓜纳结盟，西南之战（尤博阿、瓜卡亚里马），巴尔托洛梅·哥伦布来访与纳贡（1496—1497年），罗尔丹之叛众，阿纳卡奥纳之统治（1500年），至奥万多'
       '之屠杀（1503年）止。')],
    TSRC)
ENR = NEW(dict(evidence_tier='A', name_en='Bahoruco of Enriquillo', name_zh='恩里基约之巴奥鲁科', qualifier_en='Enriquillo\'s rebellion', qualifier_zh='恩里基约起事',
               founder_en='Enriquillo', founder_zh='恩里基约', present_day_codes='DOM;HTI', enwiki='', wikidata=''),
    [SPAN(1519, 1533, XA, XA, PB, TSRC,
        'The Taíno cacique Enrique (Enriquillo), of the house of Jaragua, raised by the Franciscans and an encomienda foreman at San Juan de la Maguana, '
        'rebelled in 1519 and held the Sierra de Bahoruco with Taíno and African followers for fourteen years: his captains and warriors defeated the '
        'Audiencia\'s expeditions, and he "lived outside Spanish control for over a decade" (Schwaller). Tested under the Kīngitanga and maroon reading '
        '(S147 R3 a; v1.64 S345 R3 a; S352 C006; D4 a): a ruler with his own force and law holding a territory where colonial law did not run, for well '
        'over a year; certainty probable (D4 b: a rising, i3). The stored start is the rising (no earlier start is claimed). Charles V sent Francisco de '
        'Barrionuevo, who met him in the mountains (May–August 1533): Enrique received the royal letter, "se someten a la obediencia real" with his people, '
        'and was granted freedom and the title "Don"; the peace is read as a protection treaty (S345 R3 a), ending the polity in the year the colony acted on '
        'it (1533: his submission and settlement under the Audiencia). Nominal end: 1535 (Don Enrique, cacique of Boyá, died on 27 September 1535). '
        'Evidence tier A (I4 v1.24): first contemporary record 1520s (the Audiencia\'s letters; Oviedo and Las Casas). No article of its own in enwiki '
        '("Enriquillo" is the biography; S312a).',
        '泰诺酋长恩里克（恩里基约），出身哈拉瓜家族，由方济各会抚养，曾为圣胡安—德拉马瓜纳之委托监护工头，1519年起事，率泰诺与非洲追随者据巴奥鲁科山脉十四年：其将领与战士击败检审法院之'
        '远征，“十余年间处于西班牙控制之外”（施瓦勒）。依基恩吉坦加与逃奴解读检验（S147 R3 a；v1.64 S345 R3 a；S352 C006；D4 a）：一名统治者以其自身武力与法度据有殖民地法律不行之领土，远逾'
        '一年；可信度为较可能（D4 b：起事，i3）。所存起始即起事（未有更早之起始）。查理五世遣弗朗西斯科·德巴里奥努埃沃，于山中会见之（1533年5—8月）：恩里克接受王函，与其部众“归顺王权”，'
        '获自由与“唐”之称号；此和约读作保护条约（S345 R3 a），于殖民地据之施行之年终止政体（1533年：其归顺并受检审法院安置）。名义终止：1535年（博亚酋长唐恩里克于1535年9月27日去世）。'
        '证据等级A（I4 v1.24）：最早同时代记载为1520年代（检审法院之信函；奥维多与拉斯卡萨斯）。英文维基无专条（“Enriquillo”为人物条目；S312a）。')],
    [P(1519, 1533, 'Enriquillo\'s Bahoruco', '恩里基约之巴奥鲁科',
       'From the rising (1519): the flight to the Bahoruco, the defeat of the Audiencia\'s expeditions, the African runaways who joined him, the royal '
       'cédula of 1532 and Barrionuevo\'s mission, until the peace and submission (1533).',
       '自起事（1519年）起：退入巴奥鲁科，击败检审法院之远征，非洲逃奴来投，1532年王室敕令与巴里奥努埃沃之使命，至和约与归顺（1533年）止。')],
    TSRC)
SSRC = X2(W, HAW, WSH, HIX)
SOU = NEW(dict(evidence_tier='A', name_en='Department of the South', name_zh='南部省', qualifier_en='Haiti', qualifier_zh='海地', founder_en='André Rigaud',
               founder_zh='安德烈·里戈', present_day_codes='HTI', enwiki='', wikidata=''),
    [SPAN(1810, 1812, XA, XA, DP, SSRC,
        'André Rigaud, Toussaint\'s rival of the 1790s, returned from France (April 1810), was made commander of the South by Pétion and on 3 November 1810, '
        'pressed by the southern mulatto bourgeoisie, broke with him: at Les Cayes he set up "un gobierno propio, llamado Gobierno Departamental" '
        '(Acento) with himself as general-in-chief and, from 9 January 1811, president of its council; frwiki: he "proclama l\'indépendance de l\'État du '
        'Sud". At the bridge of Miragoâne (2 December 1810) he and Pétion agreed a pact of non-aggression and solidarity against Christophe. Tested under '
        'I1, I3 and the S322 R5 a note (S352 C019; D6 a): its own government, army and revenue over the southern peninsula for sixteen months, and a treaty '
        'with the republic, make it a polity; its name kept the word "department" and it never sought foreign recognition, so certainty disputed (D6 b: i1, '
        'a department of Haiti). The stored start is the secession (no earlier start is claimed: Rigaud\'s South of 1796–1800 was French, recorded i1 '
        'under R2 a). Rigaud died on 18 September 1811; his successor Jérôme-Maximilien Borgella negotiated the return, and the South rejoined the '
        'republic on 20–21 March 1812 (P00927). The department did not live on, so no later end is recorded. No article of its own in enwiki (S312a).',
        '杜桑于1790年代之对手安德烈·里戈自法国返回（1810年4月），受佩蒂翁任为南部司令，1810年11月3日在南部穆拉托资产阶级推动下与之决裂：于莱凯建立“自身之政府，称为省政府”（阿森托），'
        '自任总司令，1811年1月9日起兼其议会主席；法文维基：其“宣布南方国独立”。于米拉戈阿讷桥（1810年12月2日）其与佩蒂翁订立互不侵犯并共抗克里斯托夫之协定。依I1、I3与S322 R5 a附注检验'
        '（S352 C019；D6 a）：以其自身政府、军队与税收统治南部半岛十六个月，并与共和国订约，故为政体；然其名称保留“省”字且未寻求外国承认，故可信度有争议（D6 b：i1，海地之一省）。所存起始'
        '即分离（未有更早之起始：1796—1800年里戈之南部属法国，依R2 a录为i1）。里戈于1811年9月18日去世；其继任者热罗姆-马克西米利安·博尔热拉谈判回归，南部于1812年3月20—21日重归共和国'
        '（P00927）。南部省未延续，故不另记其后之终止。英文维基无专条（S312a）。')],
    [P(1810, 1812, 'Rigaud\'s and Borgella\'s South', '里戈与博尔热拉之南部',
       'From the secession (3 November 1810): the pact of Miragoâne, the council at Les Cayes, Rigaud\'s death (September 1811) and Borgella\'s presidency, '
       'until the reunion with the republic (March 1812).', '自分离（1810年11月3日）起：米拉戈阿讷协定，莱凯之议会，里戈去世（1811年9月）与博尔热拉之主席任期，至与共和国重新统一（1812年3月）止。',
       short=('the whole polity, sixteen months', '政体之全部，十六个月'))],
    SSRC)
SRC.update({MAG: TSRC, JAR: TSRC, ENR: TSRC, SOU: SSRC})
NEWP = [MAG, JAR, ENR, SOU]
ALL = list(OLD) + NEWP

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
    yy = re.search(r'(\d{4})$', parts[-1]).group(1)
    left = re.search(r'(\d{4})$', parts[0])
    out = [zd(parts[0], yy)] + [zd(p) for p in parts[1:]]
    if len(out) == 2 and not left:
        out[1] = out[1].split('年', 1)[1]
    return '—'.join(out)
TT = lambda t: next(x for x in d.t['vocab/titles'] if x['id'] == t)
def note(title, acting, dr, xen, xzh):
    en_, zh_ = TT(title)['en'], TT(title)['zh']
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
U1 = 'under a month, not entered (W1 acting rule)'
U1Z = '不足一个月，不录'
PRES, PROV, PFL, PM, EMPT, KING, GGL, PCG = ('title.president', 'title.provisional_president', 'title.president_for_life', 'title.prime_minister',
                                            'title.emperor', 'title.king', 'title.governor_general_for_life', 'title.provisional_chief_of_government')
PPG = 'title.president_of_the_provisional_government_linshizhengfuzhuxi'
TPC = 'title.chairman_of_the_transitional_presidential_council'

# --- the First Empire, the State and Kingdom, the Second Empire (enwiki "List of heads of state of Haiti" against WorldStatesmen "Haiti")
chk(EMP, 'R024192', 1804, 1804, F, CT, GGL, '1 January – 22 September 1804', 'Governor-General for life of the Island of Haiti, named by the generals '
    'at Gonaïves (WorldStatesmen to 8 October 1804)', '由将领于戈纳伊夫推举之海地岛终身总督（WorldStatesmen作至1804年10月8日）', role='head_of_state')
chk(EMP, 'R016773', 1804, 1806, F, CT, EMPT, '22 September 1804 – 17 October 1806', 'Jacques I, proclaimed at Port-au-Prince, crowned 8 October 1804 '
    '(WorldStatesmen from 8 October); assassinated at Pont-Rouge', '雅克一世，于太子港称帝，1804年10月8日加冕（WorldStatesmen作10月8日起）；于红桥遇刺', role='monarch')
chk(STA, 'R016800', 1806, 1807, F, CT, PCG, '17 October 1806 – 17 February 1807', 'Provisional Chief of the Haitian Government (accepted 23 October 1806, '
    'WorldStatesmen); elected president of the republic on 28 December 1806 but did not take office', '海地政府临时首脑（1806年10月23日接受，WorldStatesmen）；'
    '1806年12月28日当选共和国总统，然未就任', role='head_of_state')
chk(STA, 'R016801', 1807, 1811, F, CT, PRES, '17 February 1807 – 28 March 1811', 'President and Generalissimo of the Land and Sea Forces of Haiti for life '
    'under the constitution of 1807', '依1807年宪法为终身海地陆海军总统兼大元帅')
chk(KIN, 'R016858', 1811, 1820, F, CT, KING, '28 March 1811 – 8 October 1820', 'Henri I, crowned 2 June 1811; shot himself at Sans-Souci; his son Jacques-'
    'Victor Henry was not proclaimed', '亨利一世，1811年6月2日加冕；于无忧宫开枪自尽；其子雅克-维克托·亨利未经宣布', role='monarch')
chk(EM2, 'R018531', 1849, 1859, F, CT, EMPT, '26 August 1849 – 15 January 1859', 'Faustin I, crowned 18 April 1852; deposed by Geffrard and exiled',
    '福斯坦一世，1852年4月18日加冕；为热弗拉尔推翻并流亡', role='monarch')

# --- the Republic of Haiti, first span (enwiki against WorldStatesmen)
add(REP, 'Bruno Blanchet', '布鲁诺·布朗谢', 1807, 1807, T, PB, PRES, '19 January – 10 March 1807', 'Secretary of State, acting after Christophe\'s '
    'election lapsed (WorldStatesmen; not in enwiki, which dates Pétion from 17 October 1806)', '国务秘书，于克里斯托夫之当选失效后代理（WorldStatesmen；英文维基无，其以佩蒂翁'
    '自1806年10月17日起）')
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R016802', 1807, 1816, F, CT, PRES, '10 March 1807 – 9 October 1816', 'elected by the Senate on 9 March 1807, re-elected 1811 and 1815 (Imbert '
         'acting a day each time, ' + U1 + '; enwiki from 17 October 1806 as leader of the South)', '参议院于1807年3月9日选出，1811年与1815年连任（因贝尔各代理一日，' + U1Z +
         '；英文维基以其自1806年10月17日起领导南方）'),
        ('R016803', 1818, 1843, F, CT, PFL, '30 March 1818 – 13 February 1843', 'elected by the Senate after Pétion\'s death; reunited Haiti (1820) and '
         'Hispaniola (1822); overthrown by the Revolution of 1843 (WorldStatesmen 1 April 1818 – 14 March 1843)', '佩蒂翁死后由参议院选出；统一海地（1820年）与伊斯帕尼奥拉（1822年）；'
         '为1843年革命推翻（WorldStatesmen作1818年4月1日—1843年3月14日）'),
        ('R016804', 1843, 1844, F, PB, PRES, '4 April 1843 – 3 May 1844', 'chief of the revolution from 27 January 1843; chaired the Provisional Government '
         'from 17 April 1843 and was president from 4 January 1844 (WorldStatesmen); enwiki president from 4 April 1843; deposed', '自1843年1月27日为革命首领；自1843年'
         '4月17日主持临时政府，1844年1月4日起任总统（WorldStatesmen）；英文维基作1843年4月4日起任总统；被推翻'),
        ('R016805', 1844, 1845, F, CT, PRES, '3 May 1844 – 15 April 1845', 'died in office', '卒于任上'),
        ('R016806', 1845, 1846, F, CT, PRES, '16 April 1845 – 1 March 1846', 'after the Council of Secretaries of State (15 April – 3 May 1845, ' + U1 +
         '; WorldStatesmen from 3 May 1845); deposed', '继国务秘书会议（1845年4月15日—5月3日，' + U1Z + '；WorldStatesmen作1845年5月3日起）之后；被推翻'),
        ('R016807', 1846, 1847, F, CT, PRES, '1 March 1846 – 27 February 1847', 'died in office', '卒于任上'),
        ('R016808', 1847, 1849, F, CT, PRES, '2 March 1847 – 26 August 1849', 'elected by the Senate; proclaimed himself emperor (P01004, R018531)',
         '参议院选出；自立为皇帝（P01004，R018531）')]:
    chk(REP, rid, s, e, act, cert, title, dr, xen, xzh)
add(REP, 'Alexandre Pétion', '亚历山大·佩蒂翁', 1816, 1818, F, CT, PFL, '9 October 1816 – 29 March 1818', 'president for life under the constitution '
    'of 2 June 1816; died in office', '依1816年6月2日宪法为终身总统；卒于任上')

# --- second span
for rid, s, e, act, cert, title, dr, xen, xzh in [
        ('R018590', 1859, 1867, F, CT, PRES, '15 January 1859 – 13 March 1867', 'president of the revolutionary committee at Gonaïves from 23 December 1858 '
         '(WorldStatesmen); president for life under the constitution of 1846; resigned', '自1858年12月23日任戈纳伊夫革命委员会主席（WorldStatesmen）；依1846年宪法为终身'
         '总统；辞职'),
        ('R018591', 1867, 1867, F, PB, PROV, '13 March – 4 May 1867', 'president of the provisional government (WorldStatesmen 20 March – 2 May 1867, after '
         'the Council of Secretaries of State, ' + U1 + ')', '临时政府主席（WorldStatesmen作1867年3月20日—5月2日，继国务秘书会议之后，' + U1Z + '）'),
        ('R018592', 1867, 1869, F, CT, PRES, '4 May 1867 – 27 December 1869', 'Protector of the Republic, elected president under the constitution of 14 '
         'June 1867; fled Port-au-Prince on 19 December 1869, captured and shot (15 January 1870)', '共和国保护者，依1867年6月14日宪法当选总统；1869年12月19日逃离太子港，被俘'
         '枪决（1870年1月15日）'),
        ('R018593', 1870, 1874, F, CT, PRES, '20 March 1870 – 14 May 1874', 'elected by the National Assembly; completed his term (the Council of '
         'Secretaries of State, 14 May – 14 June 1874, ' + U1 + ')', '国民议会选出；任满（国务秘书会议，1874年5月14日—6月14日，' + U1Z + '）'),
        ('R018594', 1874, 1876, F, CT, PRES, '14 June 1874 – 15 April 1876', 'elected for eight years; left the government to Septimus Rameau (D14 a); '
         'overthrown', '当选任期八年；将政事交予塞普蒂默斯·拉莫（D14 a）；被推翻'),
        ('R018595', 1876, 1876, F, CT, PROV, '23 April – 17 July 1876', 'chairman of the Provisional Government (WorldStatesmen to 19 July)',
         '临时政府主席（WorldStatesmen作至7月19日）'),
        ('R018596', 1876, 1879, F, CT, PRES, '17 July 1876 – 17 July 1879', 'resigned (the Public Order Committee, 17–26 July 1879, ' + U1 + ')',
         '辞职（公共秩序委员会，1879年7月17—26日，' + U1Z + '）'),
        ('R018597', 1879, 1879, F, PB, PROV, '26 July – 3 October 1879', 'enwiki; WorldStatesmen names him a member of the Provisional Government; '
         'Hyppolite\'s weeks (3–26 October 1879) ' + U1, '据英文维基；WorldStatesmen以其为临时政府成员；伊波利特之数周（1879年10月3—26日）' + U1Z),
        ('R018598', 1879, 1888, F, CT, PRES, '26 October 1879 – 10 August 1888', 'president of the provisional government from 3 October 1879 '
         '(WorldStatesmen); re-elected 1886; overthrown', '自1879年10月3日任临时政府主席（WorldStatesmen）；1886年连任；被推翻'),
        ('R018599', 1888, 1888, F, CT, PROV, '10 August – 16 October 1888', 'exercising the executive in Port-au-Prince, then president of the Provisional '
         'Government', '于太子港行使行政权，继任临时政府主席'),
        ('R018600', 1888, 1889, F, CT, PRES, '16 October 1888 – 22 August 1889', 'Chief of the Executive Power to 18 December 1888, then president; '
         'resigned before Hyppolite\'s advance (enwiki to 23 August)', '至1888年12月18日为行政首脑，继任总统；于伊波利特进军前辞职（英文维基作至8月23日）'),
        ('R018601', 1889, 1889, F, PB, PROV, '23 August – 17 October 1889', 'enwiki; WorldStatesmen counts Hyppolite from 23 August 1889',
         '据英文维基；WorldStatesmen以伊波利特自1889年8月23日起任'),
        ('R018602', 1889, 1896, F, CT, PRES, '17 October 1889 – 24 March 1896', 'died in office (the Council of Secretaries of State, 24 March – 1 April '
         '1896, ' + U1 + ')', '卒于任上（国务秘书会议，1896年3月24日—4月1日，' + U1Z + '）'),
        ('R018603', 1896, 1902, F, CT, PRES, '31 March 1896 – 12 May 1902', 'left office at the end of his term (WorldStatesmen 1 April 1896 – 13 May 1902)',
         '任满离职（WorldStatesmen作1896年4月1日—1902年5月13日）'),
        ('R018604', 1902, 1902, F, CT, PROV, '14 May – 17 December 1902', 'President of the Committee of Public Safety to 26 May, then of the Provisional '
         'Government; Firmin\'s rival council in the Artibonite recorded (X1556)', '至5月26日为公安委员会主席，继任临时政府主席；菲尔曼于阿蒂博尼特之对立委员会已记录（X1556）'),
        ('R018605', 1902, 1908, F, CT, PRES, '17 December 1902 – 2 December 1908', 'Chief of the Executive Power to 23 December 1902; overthrown (the '
         'Commission for Public Order, 2–6 December 1908, ' + U1 + ')', '至1902年12月23日为行政首脑；被推翻（公共秩序委员会，1908年12月2—6日，' + U1Z + '）'),
        ('R018606', 1908, 1911, F, CT, PRES, '6 December 1908 – 2 August 1911', 'overthrown', '被推翻'),
        ('R018607', 1911, 1912, F, CT, PRES, '15 August 1911 – 8 August 1912', 'Supreme Chief of the Revolution from 21 July 1911 (WorldStatesmen); killed in '
         'the explosion of the National Palace', '自1911年7月21日为革命最高首领（WorldStatesmen）；死于国家宫爆炸'),
        ('R018608', 1912, 1913, F, CT, PRES, '8 August 1912 – 2 May 1913', 'died in office', '卒于任上'),
        ('R018609', 1913, 1914, F, CT, PRES, '12 May 1913 – 27 January 1914', 'WorldStatesmen from 4 May 1913; overthrown (Polynice\'s days, ' + U1 + ')',
         'WorldStatesmen作1913年5月4日起；被推翻（波利尼斯之数日，' + U1Z + '）'),
        ('R018610', 1914, 1914, F, CT, PRES, '8 February – 29 October 1914', 'overthrown', '被推翻'),
        ('R018611', 1914, 1915, F, CT, PRES, '7 November 1914 – 22 February 1915', 'overthrown', '被推翻'),
        ('R018612', 1915, 1915, F, CT, PRES, '25 February – 28 July 1915', 'killed by a crowd after the massacre of political prisoners; the US landing '
         'followed', '屠杀政治犯后为民众所杀；随即美军登陆')]:
    chk(REP, rid, s, e, act, cert, title, dr, xen, xzh)
add(REP, 'Jean-Nicolas Nissage Saget', '让-尼古拉·尼萨热·萨热', 1869, 1870, F, CT, PPG, '27 December 1869 – 20 March 1870', 'after Salnave\'s fall, until '
    'the National Assembly elected him president', '萨尔纳夫下台后，至国民议会选其为总统')
add(REP, 'Septimus Rameau', '塞普蒂默斯·拉莫', 1874, 1876, F, PB, 'title.vice_president_of_the_council_of_secretaries_of_state', '10 September 1874 – 15 April '
    '1876', 'charged by Domingue\'s decree with the public functions, "the true ruler of Haiti" (enwiki; D14 a); killed at Les Cayes, 1876',
    '依多曼格法令主持公共事务，“海地之真正统治者”（英文维基；D14 a）；1876年于莱凯被杀', role='effective_ruler')
for en, zh, s, e, title, dr, xen, xzh in [
        ('Jean-Nicolas Nissage Saget', '让-尼古拉·尼萨热·萨热', 1868, 1869, PROV, '25 April 1868 – 27 December 1869', 'provisional president of the Republic '
         'of the North at Gonaïves against Salnave (WorldStatesmen; D8 a, X1563); president of Haiti from 1870', '于戈纳伊夫与萨尔纳夫对立之北方共和国临时总统（WorldStatesmen；'
         'D8 a，X1563）；1870年起任海地总统'),
        ('Michel Domingue', '米歇尔·多曼格', 1868, 1869, PRES, '8 May 1868 – 27 December 1869', 'president of the Southern State of Haiti at Les Cayes '
         '(WorldStatesmen; D8 a, X1563); president of Haiti from 1874', '莱凯之海地南方国总统（WorldStatesmen；D8 a，X1563）；1874年起任海地总统'),
        ('Florvil Hyppolite', '弗洛维尔·伊波利特', 1888, 1889, PPG, '27 November 1888 – 22 August 1889', 'president of the provisional government of the '
         'Republic of Northern Haiti at Gonaïves, in civil war with Légitime (WorldStatesmen; recorded i3, X1556)', '于戈纳伊夫与莱吉蒂姆内战之北海地共和国临时政府主席'
         '（WorldStatesmen；录为i3，X1556）')]:
    add(REP, en, zh, s, e, F, DP, title, dr, xen, xzh, role='rival_claimant')

# --- third span
for rid, s, e, act, cert, title, dr, xen, xzh, role in [
        ('R018616', 1934, 1941, F, CT, PRES, '15 August 1934 – 15 May 1941', 'president since 18 November 1930 under the occupation (A.7: from the span\'s '
         'start); term extended by the constitution of 1935 and the plebiscite of 1939', '1930年11月18日起于占领下任总统（A.7：自本段起始计）；依1935年宪法与1939年公民投票延任', None),
        ('R018617', 1941, 1946, F, CT, PRES, '15 May 1941 – 11 January 1946', 'deposed by the army after the student strikes', '学生罢课后为军队推翻', None),
        ('R018618', 1946, 1946, F, CT, 'title.chairman_of_the_military_executive_committee', '11 January – 16 August 1946', '', '', None),
        ('R018619', 1946, 1950, F, CT, PRES, '16 August 1946 – 10 May 1950', 'elected by the National Assembly; deposed', '国民议会选出；被推翻', None),
        ('R018620', 1950, 1950, F, CT, 'title.chairman_of_the_government_junta', '10 May – 6 December 1950', '', '', None),
        ('R018621', 1950, 1956, F, CT, PRES, '6 December 1950 – 12 December 1956', 'elected in October 1950 by direct suffrage; forced out', '1950年10月直选当选；被迫下台', None),
        ('R018622', 1956, 1957, F, CT, PROV, '12 December 1956 – 3 February 1957', 'Provisional Chief of the Executive Power', '临时行政首脑', None),
        ('R018623', 1957, 1957, F, CT, PROV, '7 February – 2 April 1957', 'the Executive Government Council (6 April – 20 May 1957, rotating presidency), '
         'Cantave\'s days and Fignolé\'s nineteen days (25 May – 14 June 1957) not entered (a council without one head; ' + U1 + ')', '执行政府委员会（1957年4月6日—5月20日，'
         '轮值主席）、坎塔夫之数日与菲尼奥莱之十九日（1957年5月25日—6月14日）不录（委员会无单一首脑；' + U1Z + '）', None),
        ('R018624', 1957, 1957, F, CT, 'title.chairman_of_the_military_council', '14 June – 22 October 1957', '', '', None),
        ('R018625', 1957, 1964, F, CT, PRES, '22 October 1957 – 22 June 1964', '', '', None),
        ('R018626', 1964, 1971, F, CT, PFL, '22 June 1964 – 21 April 1971', 'also Supreme Chief of the Haitian Nation; died in office', '兼海地民族最高领袖；卒于任上', None),
        ('R018627', 1971, 1986, F, CT, PFL, '21 April 1971 – 7 February 1986', 'fled to France', '出逃法国', None),
        ('R018628', 1986, 1988, F, CT, 'title.president_of_the_national_council_of_government_guojiazhiliweiyuanhuizhuxi', '7 February 1986 – 7 February 1988',
         '', '', None),
        ('R018629', 1988, 1988, F, CT, PRES, '7 February – 20 June 1988', 'elected in the army-run election of January 1988; Martial Célestin his prime '
         'minister (in a military phase, A.3: not entered); deposed', '于军方主持之1988年1月选举中当选；其总理马夏尔·塞莱斯坦（军政府阶段，A.3：不录）；被推翻', None),
        ('R018630', 1988, 1988, F, CT, PRES, '20 June – 17 September 1988', 'President of the Military Government (WorldStatesmen); deposed', '军政府总统'
         '（WorldStatesmen）；被推翻', None),
        ('R018631', 1988, 1990, F, CT, PRES, '17 September 1988 – 10 March 1990', 'President of the Military Government; resigned (Abraham\'s three days, '
         + U1 + ')', '军政府总统；辞职（亚伯拉罕之三日，' + U1Z + '）', None),
        ('R018632', 1990, 1991, F, CT, PROV, '13 March 1990 – 7 February 1991', 'judge of the Court of Cassation, chosen under the constitution of 1987; '
         'Roger Lafontant\'s hours as self-proclaimed president (6–7 January 1991) ' + U1, '最高法院法官，依1987年宪法推选；罗歇·拉方唐自称总统之数小时（1991年1月6—7日）'
         + U1Z, None),
        ('R018633', 1991, 1991, F, CT, PRES, '7 February – 29 September 1991', 'elected on 16 December 1990; overthrown and exiled', '1990年12月16日当选；被推翻并流亡', None),
        ('R018634', 1991, 1992, F, CT, PROV, '8 October 1991 – 19 June 1992', 'installed by parliament under the army', '军方控制下由议会推立', None),
        ('R018635', 1992, 1993, T, CT, PM, '19 June 1992 – 15 June 1993', 'prime minister heading the Council of Ministers that exercised the presidency '
         '(WorldStatesmen: acting president); prime minister to 30 August 1993', '以总理领导行使总统职权之部长会议（WorldStatesmen：代理总统）；总理任至1993年8月30日', 'head_of_state'),
        ('R018636', 1993, 1994, F, DP, PRES, '15 June 1993 – 12 May 1994', 'president in exile, "recognized in Haiti" after the Governors Island Accord '
         '(WorldStatesmen) and abroad, while the army ruled (D12 a)', '流亡总统，《总督岛协议》后“在海地获承认”（WorldStatesmen）并获国际承认，而军方掌权（D12 a）', None),
        ('R018637', 1994, 1994, F, PB, PROV, '12 May – 12 October 1994', 'installed by the army and the rump parliament; not recognised abroad',
         '由军方与残余议会推立；未获国际承认', None),
        ('R018638', 1994, 1996, F, CT, PRES, '12 October 1994 – 7 February 1996', 'restored by the US-led intervention', '由美国主导之干预恢复', None),
        ('R018639', 1996, 2001, F, CT, PRES, '7 February 1996 – 7 February 2001', '', '', None),
        ('R018640', 2001, 2004, F, CT, PRES, '7 February 2001 – 29 February 2004', 'left the country under rebel and US pressure', '于叛军与美国压力下离境', None),
        ('R018641', 2004, 2006, F, CT, PROV, '29 February 2004 – 14 May 2006', 'President of the Court of Cassation, successor under the constitution',
         '最高法院院长，依宪法继任', None),
        ('R018642', 2006, 2011, F, CT, PRES, '14 May 2006 – 14 May 2011', '', '', None),
        ('R018643', 2011, 2016, F, CT, PRES, '14 May 2011 – 7 February 2016', 'Evans Paul\'s Council of Ministers (7–14 February 2016) ' + U1,
         '埃文斯·保罗之部长会议（2016年2月7—14日）' + U1Z, None),
        ('R018644', 2016, 2017, F, CT, PROV, '14 February 2016 – 7 February 2017', 'elected by the National Assembly', '国民议会选出', None),
        ('R018645', 2017, 2021, F, CT, PRES, '7 February 2017 – 7 July 2021', 'assassinated; Claude Joseph\'s acting presidency (7–20 July 2021) ' + U1,
         '遇刺；克洛德·约瑟夫之代理总统（2021年7月7—20日）' + U1Z, None),
        ('R018646', 2021, 2024, T, CT, PM, '20 July 2021 – 24 April 2024', 'acting prime minister heading the government without a president; left the '
         'country on 25 February 2024 and resigned on the council\'s installation', '无总统时期领导政府之代理总理；2024年2月25日离境，于委员会就职时辞职', None),
        ('R018647', 2024, 2024, F, CT, TPC, '30 April – 7 October 2024', '', '', None),
        ('R018648', 2024, 2025, F, CT, TPC, '7 October 2024 – 7 March 2025', '', '', None),
        ('R018649', 2025, 2025, F, CT, TPC, '7 March – 7 August 2025', '', '', None),
        ('R018650', 2025, 2026, F, CT, TPC, '7 August 2025 – 7 February 2026', 'the council handed power to the prime minister at the end of its mandate',
         '委员会任满将权力移交总理', None)]:
    chk(REP, rid, s, e, act, cert, title, dr, xen, xzh, role=role)
chk(REP, 'R018651', 2024, '', T, CT, PM, '10 November 2024 – present', 'appointed by the Transitional Presidential Council; the council\'s vote to remove '
    'him (23 January 2026) was not carried out; sole executive since 7 February 2026, in office in November 2026', '由过渡总统委员会任命；委员会罢免其之表决（2026年1月23日）'
    '未执行；2026年2月7日起独掌行政，2026年11月仍在任', role='head_of_government')
add(REP, 'Raoul Cédras', '拉乌尔·塞德拉斯', 1991, 1994, F, CT, 'title.commander_in_chief_of_the_armed_forces', '30 September 1991 – 12 October 1994',
    'leader of the coup, chairman of the junta to 8 October 1991 and "de facto leader to 12 Oct 1994" (WorldStatesmen; D14 a)', '政变领导人，至1991年10月8日'
    '为军政府主席，“至1994年10月12日为实际领导人”（WorldStatesmen；D14 a）', role='effective_ruler')
for en, zh, s, e, act, cert, dr, xen, xzh in [
        ('René Préval', '勒内·普雷瓦尔', 1991, 1991, F, CT, '13 February – 11 October 1991', 'ratified by parliament; deposed with Aristide',
         '经议会批准；与阿里斯蒂德一同被推翻'),
        ('Robert Malval', '罗贝尔·马尔瓦尔', 1993, 1994, F, PB, '30 August 1993 – 8 November 1994', 'named by Aristide under the Governors Island Accord, '
         'governed little under the army (the army\'s prime ministers Honorat and Bazin are not entered in a military phase, A.3)', '依《总督岛协议》由阿里斯蒂德任命，军方'
         '统治下少有施政（军方所立总理奥诺拉与巴赞在军政府阶段不录为总理，A.3）'),
        ('Smarck Michel', '斯马克·米歇尔', 1994, 1995, F, CT, '8 November 1994 – 7 November 1995', '', ''),
        ('Claudette Werleigh', '克洛黛特·韦尔莱', 1995, 1996, F, CT, '7 November 1995 – 27 February 1996', '', ''),
        ('Rosny Smarth', '罗斯尼·斯马尔', 1996, 1997, F, CT, '27 February 1996 – 20 October 1997', 'resigned in June 1997, in office until 20 October; the post '
         'then stayed vacant to March 1999 (parliament rejected Ericq Pierre and Hervé Denis)', '1997年6月辞职，留任至10月20日；其后职位空缺至1999年3月（议会否决埃里克·皮埃尔与'
         '埃尔韦·德尼）'),
        ('Jacques-Édouard Alexis', '雅克-爱德华·亚历克西', 1999, 2001, F, CT, '26 March 1999 – 2 March 2001', '', ''),
        ('Jean Marie Chérestal', '让·马里·谢雷斯塔尔', 2001, 2002, F, CT, '2 March 2001 – 15 March 2002', '', ''),
        ('Yvon Neptune', '伊冯·内普蒂纳', 2002, 2004, F, CT, '15 March 2002 – 12 March 2004', '', ''),
        ('Gérard Latortue', '热拉尔·拉托尔蒂', 2004, 2006, F, CT, '12 March 2004 – 9 June 2006', 'head of the interim government beside the provisional president',
         '临时总统之侧领导过渡政府'),
        ('Jacques-Édouard Alexis', '雅克-爱德华·亚历克西', 2006, 2008, F, CT, '9 June 2006 – 5 September 2008', 'censured by the Senate after the food riots',
         '粮食骚乱后遭参议院弹劾'),
        ('Michèle Pierre-Louis', '米歇尔·皮埃尔-路易', 2008, 2009, F, CT, '5 September 2008 – 11 November 2009', 'removed by a Senate vote of censure', '遭参议院不信任案罢免'),
        ('Jean-Max Bellerive', '让-马克斯·贝勒里夫', 2009, 2011, F, CT, '11 November 2009 – 18 October 2011', '', ''),
        ('Garry Conille', '加里·科尼耶', 2011, 2012, F, CT, '18 October 2011 – 16 May 2012', '', ''),
        ('Laurent Lamothe', '洛朗·拉莫特', 2012, 2014, F, CT, '16 May 2012 – 20 December 2014', 'Florence Duperval Guillaume\'s acting weeks (20 December 2014 – '
         '16 January 2015) ' + U1, '弗洛朗丝·迪佩瓦尔·纪尧姆之代理数周（2014年12月20日—2015年1月16日）' + U1Z),
        ('Evans Paul', '埃文斯·保罗', 2015, 2016, F, CT, '16 January 2015 – 26 February 2016', '', ''),
        ('Fritz Jean', '弗里茨·让', 2016, 2016, F, PB, '26 February – 28 March 2016', 'his government was not ratified by parliament (WorldStatesmen from 25 '
         'February)', '其政府未获议会批准（WorldStatesmen作2月25日起）'),
        ('Enex Jean-Charles', '埃内克斯·让-夏尔', 2016, 2017, F, CT, '28 March 2016 – 21 March 2017', '', ''),
        ('Jack Guy Lafontant', '杰克·居伊·拉方唐', 2017, 2018, F, CT, '21 March 2017 – 17 September 2018', 'resigned after the fuel riots', '燃油骚乱后辞职'),
        ('Jean-Henry Céant', '让-亨利·塞昂', 2018, 2019, F, CT, '17 September 2018 – 21 March 2019', 'removed by a vote of no confidence', '遭不信任投票罢免')]:
    add(REP, en, zh, s, e, act, cert, PM, dr, xen, xzh, role='head_of_government')
for en, zh, s, e, act, cert, dr, xen, xzh in [
        ('Jean-Michel Lapin', '让-米歇尔·拉潘', 2019, 2020, T, DP, '21 March 2019 – 4 March 2020', 'acting, never ratified (enwiki); WorldStatesmen ends him on 22 '
         'July 2019 and lists Fritz-William Michel as acting from then (also never ratified)', '代理，始终未获批准（英文维基）；WorldStatesmen以其止于2019年7月22日，其后列'
         '弗里茨-威廉·米歇尔为代理（亦未获批准）'),
        ('Joseph Jouthe', '约瑟夫·茹特', 2020, 2021, F, CT, '4 March 2020 – 13 April 2021', 'appointed by decree without parliament (lapsed in January 2020)',
         '因议会已于2020年1月任满，以法令任命'),
        ('Claude Joseph', '克洛德·约瑟夫', 2021, 2021, T, CT, '14 April – 20 July 2021', 'interim; acting head of state after Moïse\'s death until Henry took '
         'office', '临时；莫伊兹死后代行国家元首职权，至亨利就任'),
        ('Michel Patrick Boisvert', '米歇尔·帕特里克·布瓦韦尔', 2024, 2024, T, CT, '25 February – 3 June 2024', 'acting for Henry, then interim prime minister '
         'from 24 April 2024', '代亨利行事，2024年4月24日起为临时总理'),
        ('Garry Conille', '加里·科尼耶', 2024, 2024, F, CT, '3 June – 10 November 2024', 'named by the Transitional Presidential Council; removed by it',
         '由过渡总统委员会任命；为其免职')]:
    add(REP, en, zh, s, e, act, cert, PM, dr, xen, xzh, role='head_of_government')

# --- the added polities
for pid_, en, zh, s, e, title, dr, xen, xzh, sp, ep, cert in [
        (MAG, 'Caonabo', '卡奥纳博', 1470, 1495, 'title.cacique', 'c. 1470 – March 1495', 'born in the Lucayan islands; conquered Maguana about 1470; captured '
         'by Ojeda (1494 in enwiki), died at sea 1496', '生于卢卡亚群岛；约1470年征服马瓜纳；为奥赫达所俘（英文维基作1494年），1496年死于海上', CA, XA, PB),
        (MAG, 'Manicaotex', '马尼卡奥特克斯', 1495, 1496, 'title.cacique', '1495 – 1496', 'brother of Caonabo, who led Maguana in the war of 1495 and submitted '
         '(eswiki "Manicatex"; Las Casas)', '卡奥纳博之弟，于1495年之战中领导马瓜纳并臣服（西班牙文维基作“Manicatex”；拉斯卡萨斯）', XA, XA, PB),
        (JAR, 'Bohechío', '博埃奇奥', 1475, 1500, 'title.cacique', 'c. 1475 – 1500', 'consolidating his rule as of 1475 (enwiki "Anacaona"); died 1500 (eswiki '
         'c. 1502)', '至1475年正巩固其统治（英文维基“Anacaona”）；1500年去世（西班牙文维基作约1502年）', CA, XA, PB),
        (JAR, 'Anacaona', '阿纳卡奥纳', 1500, 1503, 'title.cacica', '1500 – 1503', 'sister of Bohechío and widow of Caonabo; captured at the massacre of '
         'Jaragua and hanged at Santo Domingo (1504)', '博埃奇奥之妹、卡奥纳博之遗孀；于哈拉瓜屠杀中被俘，在圣多明各被绞死（1504年）', XA, XA, CT),
        (ENR, 'Enriquillo', '恩里基约', 1519, 1533, 'title.cacique', '1519 – 1533', 'Enrique del Bahoruco, styled Don Enrique after the peace; cacique of Boyá '
         'under the Audiencia to his death (27 September 1535)', '巴奥鲁科之恩里克，和约后称唐恩里克；在检审法院下为博亚酋长，至其去世（1535年9月27日）', XA, XA, CT)]:
    add(pid_, en, zh, s, e, F, cert, title, dr, xen, xzh, role='monarch', sp=sp, ep=ep)
for en, zh, s, e, title, dr, xen, xzh in [
        ('André Rigaud', '安德烈·里戈', 1810, 1811, 'title.general_in_chief', '3 November 1810 – 9 January 1811', 'head of the seceded South (WorldStatesmen)',
         '分离之南部之首脑（WorldStatesmen）'),
        ('André Rigaud', '安德烈·里戈', 1811, 1811, 'title.president_of_the_departmental_council', '9 January – 18 September 1811', 'died in office',
         '卒于任上'),
        ('Jérôme-Maximilien Borgella', '热罗姆-马克西米利安·博尔热拉', 1811, 1812, 'title.president_of_the_departmental_council', '21 September 1811 – 20 March '
         '1812', 'chosen by the assembly as Rigaud\'s successor; negotiated the reunion with Pétion', '议会推举为里戈之继任者；与佩蒂翁谈判重新统一')]:
    add(SOU, en, zh, s, e, F, CT, title, dr, xen, xzh, role='head_of_state')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows (split at the republic's gaps, V10)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, share=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    extra = dict(share_pct=str(share[0]), share_year=str(share[1])) if share else {}
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **extra)
def spans_of(pid_):
    return [(int(s['start']), s['end'], s['start_precision'], s['end_precision']) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, share=None):
    """One row per span, cut to [s, e]."""
    for s0, e0, sp0, ep0 in spans_of(pid_):
        e0i = int(e0) if e0 else 9999
        lo = max(s0, s) if s is not None else s0
        hi = min(e0i, e) if e is not None else e0i
        if lo >= hi and not (lo == hi == s0 == e0i):
            continue
        sp = sp0 if lo == s0 else ''
        ep = ep0 if hi == e0i else ''
        sh = share if share and lo <= share[1] <= hi else None
        A(pid_, attr, val, role, lo, '' if hi == 9999 else hi, nen, nzh, cert=cert, sp=sp, ep=ep, share=sh)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        A(pid_, 'government_type', g_, '', s_, e_, nen, nzh, cert=cert)
HTP = (EMP, STA, KIN, REP, EM2, SOU)
for pid_ in HTP:
    AS(pid_, 'language', 'lang.french', 'official', 'French, the language of the constitutions, laws and administration', '法语，宪法、法律与行政之语言', CT)
    AS(pid_, 'language', 'lang.haitian_creole', 'predominant', 'Haitian Creole, the first language of nearly all Haitians (enwiki "Haiti"); prevalence only',
       '海地克里奥尔语，几乎全体海地人之第一语言（英文维基“Haiti”）；仅为占比', PB)
    AS(pid_, 'ethnic_group', 'eth.afro_haitian', 'predominant', 'Black 94.2% in the estimate of 2000 (WorldStatesmen; 95% in enwiki "Haiti"); prevalence only',
       '2000年估计黑人94.2%（WorldStatesmen；英文维基“Haiti”作95%）；仅为占比', PB, share=(94.2, 2000) if pid_ == REP else None)
AS(REP, 'language', 'lang.haitian_creole', 'official', 'Haitian Creole an official language beside French under the constitution of 1987 (art. 5)',
   '依1987年宪法（第5条）与法语并为官方语言', CT, s=1987)
AS(EMP, 'religion', 'rel.catholicism', 'predominant', 'Catholicism, the religion of almost all; the constitution of 1805 recognised no dominant religion '
   '(enwiki "First Empire of Haiti"); Vodou practised alongside it', '天主教，几乎全民之宗教；1805年宪法不承认主导宗教（英文维基“First Empire of Haiti”）；伏都教与之并行', PB)
for pid_ in (STA, KIN, EM2, SOU):
    AS(pid_, 'religion', 'rel.catholicism', 'official', 'Catholicism, the religion of the state in its constitution (enwiki infobox)', '天主教，其宪法所定之国家宗教'
       '（英文维基信息框）', PB)
AS(REP, 'religion', 'rel.catholicism', 'official', 'Catholicism, "the religion of all Haitians" and of the state in the constitutions from 1806, with the '
   'Concordat of 1860, until the constitution of 1987 established freedom of worship', '天主教，自1806年起诸宪法所定“全体海地人之宗教”与国家宗教，并有1860年政教协定，'
   '至1987年宪法确立宗教自由', PB, e=1987)
AS(REP, 'religion', 'rel.catholicism', 'majority', 'Roman Catholics 65.9% in 2020 (WorldStatesmen); many also practise elements of Vodou, an official '
   'religion since 2003', '2020年天主教徒65.9%（WorldStatesmen）；多人兼行伏都教之元素，伏都教2003年起为官方承认宗教', CT, s=1987, share=(65.9, 2020))
AS(REP, 'religion', 'rel.protestantism', 'major', 'Protestants 28% in 2020 (WorldStatesmen), mostly Baptist and Pentecostal', '2020年新教徒28%（WorldStatesmen），'
   '多为浸信会与五旬节派', PB, s=1990, share=(28, 2020))
for pid_, pl, nen, nzh, cert in [
        (EMP, 'place.port_au_prince', 'Port-au-Prince (enwiki); Dessalines often resided at Marchand (Dessalines) in the Artibonite', '太子港（英文维基）；德萨林常驻阿蒂博尼特之'
         '马尔尚（德萨林城）', PB),
        (STA, 'place.milot', 'Milot (enwiki; WorldStatesmen "Milot 1806-1811"), beside Cap-Haïtien', '米洛（英文维基；WorldStatesmen“1806—1811年米洛”），近海地角', PB),
        (KIN, 'place.cap_henri', 'Cap-Henri (Cap-Haïtien), with the palace of Sans-Souci at Milot', '亨利角（海地角），并米洛之无忧宫', CT),
        (REP, 'place.port_au_prince', 'Port-au-Prince', '太子港', CT), (EM2, 'place.port_au_prince', 'Port-au-Prince', '太子港', CT),
        (SOU, 'place.les_cayes', 'Les Cayes (WorldStatesmen)', '莱凯（WorldStatesmen）', CT)]:
    AS(pid_, 'capital', pl, 'seat', nen, nzh, cert)
for pid_ in (MAG, JAR, ENR):
    AS(pid_, 'language', 'lang.taino', 'official', 'Taíno, the language of the caciques and their people (no writing)', '泰诺语，酋长及其人民之语言（无文字）', PB)
    AS(pid_, 'religion', 'rel.taino_religion', 'official', 'The zemí cults of the caciques and behiques' if pid_ != ENR else 'Catholicism was Enriquillo\'s own faith; '
       'his Taíno followers kept the zemí cults', '酋长与贝伊克巫师之泽米崇拜' if pid_ != ENR else '恩里基约本人信奉天主教；其泰诺追随者保留泽米崇拜', PB)
    AS(pid_, 'ethnic_group', 'eth.taino', 'ruling', 'Taíno caciques (Caonabo was born in the Lucayan islands)' if pid_ == MAG else 'Taíno caciques',
       '泰诺酋长（卡奥纳博生于卢卡亚群岛）' if pid_ == MAG else '泰诺酋长', CT)
AS(ENR, 'religion', 'rel.catholicism', 'ruling', 'Enriquillo, raised by the Franciscans, kept the Catholic observances in the mountains (eswiki)',
   '由方济各会抚养之恩里基约在山中仍守天主教礼规（西班牙文维基）', CT)
AS(MAG, 'capital', 'place.corral_de_los_indios', 'seat', 'The ceremonial centre at the Corral de los Indios (enwiki)', '印第安人围场之祭祀中心（英文维基）', PB)
AS(JAR, 'capital', 'place.yaguana', 'seat', 'Yaguana (Guava) near Léogâne (enwiki)', '莱奥甘附近之亚瓜纳（瓜瓦）（英文维基）', CT)
AS(ENR, 'capital', 'place.bahoruco', 'seat', 'Enriquillo\'s seat in the Bahoruco mountains, where Barrionuevo found him (Oviedo)', '巴里奥努埃沃寻得恩里基约之巴奥鲁科山中驻地'
   '（奥维多）', CT)
GT(EMP, [(1804, 1806, 'gov.mon.absolute', CT, 'A governor-general for life, then an emperor ruling through the army under the constitution of 1805',
          '终身总督，继为依1805年宪法借军队统治之皇帝')])
GT(STA, [(1806, 1811, 'gov.personalist', PB, 'Christophe as president and generalissimo for life, ruling through the army', '克里斯托夫以终身总统兼大元帅借军队统治')])
GT(KIN, [(1811, 1820, 'gov.mon.absolute', CT, 'A hereditary king with a created nobility and a council', '设新封贵族与枢密会议之世袭国王')])
GT(EM2, [(1849, 1859, 'gov.mon.absolute', CT, 'An emperor with a created nobility; the constitution of 1849 "de jure semi-constitutional" (enwiki)',
          '设新封贵族之皇帝；1849年宪法“名义上半立宪”（英文维基）')])
GT(SOU, [(1810, 1812, 'gov.military', PB, 'A general-in-chief with a council of the department', '总司令偕省议会')])
for pid_ in (MAG, JAR):
    GT(pid_, [(spans_of(pid_)[0][0], spans_of(pid_)[0][1], 'gov.mon', PB, 'A paramount cacique over lesser caciques and nitaínos, succeeded in his lineage',
               '统辖次级酋长与尼泰诺之最高酋长，世系相承')])
GT(ENR, [(1519, 1533, 'gov.mon', PB, 'A cacique with his captains in the mountains', '山中之酋长偕其将领')])
GT(REP, [(1806, 1818, 'gov.rep.presidential', PB, 'A president elected by the Senate under the constitution of 1806; for life from 1816 (D9 a)',
          '依1806年宪法由参议院选出之总统；1816年起终身（D9 a）'),
         (1818, 1843, 'gov.auth', PB, 'Boyer\'s presidency for life with a compliant Senate and the army (D10 a)', '布瓦耶之终身总统任期，参议院顺从，倚仗军队（D10 a）'),
         (1843, 1849, 'gov.auth', PB, 'Presidents raised by army revolts and the Council of State', '由军队起事与国务会议拥立之总统'),
         (1859, 1867, 'gov.auth', PB, 'Geffrard\'s presidency for life under the constitution of 1846', '依1846年宪法之热弗拉尔终身总统任期'),
         (1867, 1870, 'gov.auth', PB, 'Salnave as Protector and president, ruling against the chambers in civil war', '萨尔纳夫以保护者与总统身份，于内战中与两院对抗'),
         (1870, 1879, 'gov.rep.presidential', CT, 'Presidents elected by the National Assembly under the constitution of 1867', '依1867年宪法由国民议会选出之总统'),
         (1879, 1888, 'gov.auth', PB, 'Salomon\'s National Party rule under the constitution of 1879', '依1879年宪法之萨洛蒙国民党统治'),
         (1888, 1902, 'gov.auth', PB, 'Generals elected by the assembly after civil wars', '内战后由议会选出之将军'),
         (1902, 1915, 'gov.auth', PB, 'Generals raised to the presidency by caco armies', '由“卡科”武装拥立为总统之将军'),
         (1934, 1946, 'gov.auth', CT, 'Vincent\'s and Lescot\'s presidencies extended by plebiscite and decree', '借公民投票与法令延任之樊尚与莱斯科'),
         (1946, 1950, 'gov.rep.presidential', PB, 'A president elected by the National Assembly after the military committee of 1946', '1946年军事委员会后由国民议会选出之总统'),
         (1950, 1956, 'gov.military', PB, 'The Government Junta and Colonel Magloire, elected with the army\'s backing', '政府军政团与在军方支持下当选之马格卢瓦尔上校'),
         (1956, 1957, 'gov.provisional', CT, 'Provisional presidents, a council and a military council', '临时总统、委员会与军事委员会'),
         (1957, 1971, 'gov.personalist', CT, 'François Duvalier\'s dictatorship, president for life from 1964', '弗朗索瓦·杜瓦利埃之独裁，1964年起终身总统'),
         (1971, 1986, 'gov.personalist', CT, 'Jean-Claude Duvalier, president for life', '终身总统让-克洛德·杜瓦利埃'),
         (1986, 1990, 'gov.military', CT, 'The National Council of Government and the military governments', '国家治理委员会与军政府'),
         (1990, 1991, 'gov.rep.semi_presidential', PB, 'The constitution of 1987 restored: a provisional president, then an elected president with a prime '
          'minister responsible to parliament', '恢复1987年宪法：临时总统，继为民选总统偕对议会负责之总理'),
         (1991, 1994, 'gov.military', CT, 'The army under Cédras with provisional presidents (D12 a)', '塞德拉斯统率之军队偕临时总统（D12 a）'),
         (1994, 2004, 'gov.rep.semi_presidential', CT, 'An elected president and a prime minister the president cannot dismiss (art. 137-1; D11 a)',
          '民选总统与总统不能罢免之总理（第137-1条；D11 a）'),
         (2004, 2006, 'gov.provisional', CT, 'A provisional president and an interim prime minister', '临时总统与过渡总理'),
         (2006, 2021, 'gov.rep.semi_presidential', CT, 'An elected president and a prime minister responsible to parliament (D11 a)', '民选总统与对议会负责之总理（D11 a）'),
         (2021, '', 'gov.provisional', CT, 'An acting prime minister, the Transitional Presidential Council and a sole prime minister (D13 a)',
          '代理总理、过渡总统委员会与独掌行政之总理（D13 a）')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (STA, 'official', 'State of Haiti', '海地国', 1807, 1811, 'État d\'Haïti, under the constitution of 17 February 1807', 'État d\'Haïti，依1807年2月17日宪法'),
        (KIN, 'official', 'Kingdom of Haiti', '海地王国', 1811, 1820, 'Royaume d\'Haïti; "Kingdom of Hayti" in English accounts', 'Royaume d\'Haïti；英文记述作“Kingdom of Hayti”'),
        (EM2, 'official', 'Empire of Haiti', '海地帝国', 1849, 1859, 'Empire d\'Haïti', 'Empire d\'Haïti'),
        (REP, 'historiographic', 'South Haiti', '南海地', 1806, 1820, 'The republic while Christophe held the north (enwiki "Republic of Haiti (1806–1820)")',
         '克里斯托夫据北方期间之共和国（英文维基“Republic of Haiti (1806–1820)”）'),
        (SOU, 'historiographic', 'State of the South', '南方国', 1810, 1812, '"État du Sud" (frwiki), "State of the South" (enwiki "André Rigaud")',
         '“État du Sud”（法文维基），“State of the South”（英文维基“André Rigaud”）'),
        (JAR, 'alternative', 'Xaraguá', '夏拉瓜', 1475, 1503, 'The Taíno form of the name (enwiki)', '泰诺语之名称形式（英文维基）')]:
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
CLIP = {1800: 723, 1820: 938, 1850: 1150, 1870: 1560, 1900: 1809, 1910: 2124, 1920: 2422, 1930: 2751, 1940: 3097}
def ci(y):
    ks = sorted(CLIP)
    if y in CLIP:
        return CLIP[y] / 1000
    a = max(k for k in ks if k < y); b = min(k for k in ks if k > y)
    return round((CLIP[a] + (CLIP[b] - CLIP[a]) * (y - a) / (b - a)) / 1000, 2)
def CIN(y):
    if y in CLIP:
        return (f'Clio-Infra total population for {y}', f'Clio-Infra {y}年总人口')
    a = max(k for k in CLIP if k < y); b = min(k for k in CLIP if k > y)
    return (f'interpolated for {y} in the Clio-Infra series ({a}: {CLIP[a]:,}; {b}: {CLIP[b]:,} thousand)',
            f'据Clio-Infra序列内插之{y}年数据（{a}年：{CLIP[a]:,}千；{b}年：{CLIP[b]:,}千）')
UN = {1950: 3.247, 1955: 3.546, 1957: 3.684, 1965: 4.274, 1980: 5.647, 1986: 6.375, 1990: 6.925, 1992: 7.206, 2000: 8.36, 2005: 9.112, 2015: 10.564,
      2021: 11.448}
UNH = lambda y: (f'UN estimate for {y}, {UN[y] * 1000:,.0f} thousand (enwiki "Demographics of Haiti")', f'联合国{y}年估计{UN[y] * 1000:,.0f}千（英文维基“Demographics of Haiti”）')
HL = {(1805, 1806): 31153, (1807, 1808): 31180, (1809, 1821): 31153, (1822, 1845): 84407, (1846, 1848): 31180, (1849, 1858): 31180, (1859, 1860): 31180,
      (1861, 1864): 31153, (1865, 1915): 31180, (1936, 1957): 31180, (1958, 1986): 31180, (1987, 2024): 31180}
HN = {(1805, 1806): 'Empire of Haiti', (1849, 1858): 'Second Empire of Haiti', (1958, 1986): 'Republic of Haiti (Duvalier family)'}
def HC(y0, y1):
    return CL(HN.get((y0, y1), 'Republic of Haiti'), y0, y1, HL[(y0, y1)])
NOR = ('rough: the North, Nord-Ouest, Nord-Est, Artibonite and Centre departments (about 14,200 km²); Cliopatria draws all western Hispaniola as the republic',
       '粗略：北部、西北、东北、阿蒂博尼特与中部诸省（约14,200平方公里）；Cliopatria将整个伊斯帕尼奥拉西部画作共和国')
HALF = lambda y: (f'rough: half of the Clio-Infra figure for Haiti interpolated for {y} ({ci(y) * 1000:,.0f} thousand)', f'粗略：据Clio-Infra内插之{y}年海地人口'
                  f'（{ci(y) * 1000:,.0f}千）之半')
MEAS = {
    EMP: [M(31.153, 1805, 'gis', PB, *HC(1805, 1806), ci(1805), 1805, 'estimate', DP, *(lambda a, b: (a + '; contemporary counts after the war were '
          'lower (some 380,000–400,000)', b + '；战后同时代统计较低（约三十八万至四十万）'))(*CIN(1805)))],
    STA: [M(14, 1808, 'estimate', DP, *NOR, round(ci(1808) / 2, 2), 1808, 'estimate', DP, *HALF(1808))],
    KIN: [M(14, 1815, 'estimate', DP, *NOR, round(ci(1815) / 2, 2), 1815, 'estimate', DP, *HALF(1815))],
    EM2: [M(31.18, 1850, 'gis', PB, *HC(1849, 1858), 1.15, 1850, 'estimate', PB, *CIN(1850))],
    REP: [M(17, 1812, 'estimate', DP, 'rough: the West, South, Sud-Est, Grand\'Anse and Nippes departments (about 13,600 km²) with the Artibonite fringe; '
            'Cliopatria draws all western Hispaniola as the republic', '粗略：西部、南部、东南、大湾与尼普斯诸省（约13,600平方公里）及阿蒂博尼特边缘；Cliopatria将整个伊斯帕尼奥拉西部画作'
            '共和国', round(ci(1812) / 2, 2), 1812, 'estimate', DP, *HALF(1812)),
          M(84.407, 1830, 'gis', PB, *HC(1822, 1845), 1.09, 1830, 'estimate', DP, 'rough: about 1,010 thousand in Haiti, interpolated in the Clio-Infra series '
            '(1820: 938; 1850: 1,150 thousand), and some 80,000 in the eastern part', '粗略：海地约1,010千（据Clio-Infra序列1820年938千、1850年1,150千内插）及东部约八万'),
          M(31.18, 1847, 'gis', PB, *HC(1846, 1848), ci(1847), 1847, 'estimate', PB, *CIN(1847)),
          M(31.153, 1862, 'gis', PB, *HC(1861, 1864), ci(1862), 1862, 'estimate', PB, *CIN(1862)),
          M(31.18, 1868, 'gis', PB, *HC(1865, 1915), ci(1868), 1868, 'estimate', PB, *CIN(1868)),
          M(31.18, 1870, 'gis', PB, *HC(1865, 1915), ci(1870), 1870, 'estimate', PB, *CIN(1870)),
          M(31.18, 1885, 'gis', PB, *HC(1865, 1915), ci(1885), 1885, 'estimate', PB, *CIN(1885)),
          M(31.18, 1900, 'gis', PB, *HC(1865, 1915), ci(1900), 1900, 'estimate', PB, *CIN(1900)),
          M(31.18, 1910, 'gis', PB, *HC(1865, 1915), ci(1910), 1910, 'estimate', PB, *CIN(1910)),
          M(31.18, 1940, 'gis', CT, *HC(1936, 1957), ci(1940), 1940, 'estimate', PB, *CIN(1940)),
          M(31.18, 1950, 'gis', CT, *HC(1936, 1957), UN[1950], 1950, 'published', PB, *UNH(1950)),
          M(31.18, 1955, 'gis', CT, *HC(1936, 1957), UN[1955], 1955, 'published', PB, *UNH(1955)),
          M(31.18, 1957, 'gis', CT, *HC(1936, 1957), UN[1957], 1957, 'published', PB, *UNH(1957)),
          M(31.18, 1965, 'gis', CT, *HC(1958, 1986), UN[1965], 1965, 'published', PB, *UNH(1965)),
          M(31.18, 1980, 'gis', CT, *HC(1958, 1986), UN[1980], 1980, 'published', PB, *UNH(1980)),
          M(31.18, 1986, 'gis', CT, *HC(1958, 1986), UN[1986], 1986, 'published', PB, *UNH(1986)),
          M(31.18, 1990, 'gis', CT, *HC(1987, 2024), UN[1990], 1990, 'published', PB, *UNH(1990)),
          M(31.18, 1992, 'gis', CT, *HC(1987, 2024), UN[1992], 1992, 'published', PB, *UNH(1992)),
          M(31.18, 2000, 'gis', CT, *HC(1987, 2024), UN[2000], 2000, 'published', PB, *UNH(2000)),
          M(31.18, 2005, 'gis', CT, *HC(1987, 2024), UN[2005], 2005, 'published', PB, *UNH(2005)),
          M(31.18, 2015, 'gis', CT, *HC(1987, 2024), UN[2015], 2015, 'published', PB, *UNH(2015)),
          M(31.18, 2021, 'gis', CT, *HC(1987, 2024), UN[2021], 2021, 'published', PB, *UNH(2021))],
    MAG: [M(15, 1490, 'estimate', DP, 'rough: central Hispaniola between the Cordillera Central and the south coast (no Cliopatria layer)', '粗略：中央山脉与南岸之间之'
            '伊斯帕尼奥拉中部（无Cliopatria图层）', 0.1, 1490, 'estimate', DP, 'rough order of magnitude: estimates for all Hispaniola in 1492 run from about '
            '100,000 to over a million, and 60,000 remained in 1508 (enwiki)', '粗略量级：1492年全伊斯帕尼奥拉之估计自约十万至逾百万，1508年余六万（英文维基）')],
    JAR: [M(25, 1495, 'estimate', DP, 'rough: south-western Hispaniola, the largest chiefdom (no Cliopatria layer)', '粗略：伊斯帕尼奥拉西南部，最大之酋长国（无Cliopatria图层）',
            0.12, 1495, 'estimate', DP, 'rough order of magnitude, as for Maguana', '粗略量级，同马瓜纳')],
    ENR: [M(2, 1525, 'estimate', DP, 'rough: the Sierra de Bahoruco held by the rebels (no Cliopatria layer)', '粗略：起事者所据之巴奥鲁科山脉（无Cliopatria图层）',
            0.0005, 1525, 'estimate', DP, 'rough: Enrique met Barrionuevo with six captains and some seventy armed men; a few hundred with families',
            '粗略：恩里克率六名将领与约七十名武装人员会见巴里奥努埃沃；连同家眷数百人')],
    SOU: [M(7, 1811, 'estimate', DP, 'rough: the southern peninsula from Miragoâne (WorldStatesmen map; no Cliopatria layer of its own)', '粗略：自米拉戈阿讷以西之南部半岛'
            '（WorldStatesmen地图；无单独Cliopatria图层）', 0.2, 1811, 'estimate', DP, 'rough: about a quarter of the Clio-Infra figure for Haiti', '粗略：Clio-Infra海地人口之约四分之一')]}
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
SR = SRC[REP]
# Hispaniola before 1804
ev('Caonabo\'s conquest of Maguana', '卡奥纳博征服马瓜纳', 'evt.invasion', 1470, 1470, [(MAG, 'party', ST_)],
   'Caonabo, a cacique from the Lucayan islands, conquered the cacicazgo of Maguana (enwiki "Anacaona"; later accounts).', '来自卢卡亚群岛之酋长卡奥纳博征服马瓜纳酋长国'
   '（英文维基“Anacaona”；后世记述）。', TSRC, start_precision=CA, end_precision=CA, certainty=DP)
ev('Consolidation of Jaragua under Bohechío', '博埃奇奥巩固哈拉瓜', 'evt.unification', 1475, 1475, [(JAR, 'party', ST_)],
   'Bohechío, ruling the union of Zui and Yáquimo, consolidated his rule in the west and allied with Caonabo through his sister Anacaona.',
   '统治祖伊与亚基莫合并之地之博埃奇奥巩固其在西部之统治，并借其妹阿纳卡奥纳与卡奥纳博结盟。', TSRC, start_precision=CA, end_precision=CA, certainty=PB)
ev('Destruction of La Navidad', '摧毁拉纳维达德', 'evt.battle', 1493, 1493, [(MAG, 'party', ''), (CAS, 'affected', '')],
   'Caonabo\'s warriors destroyed the fort Columbus had left on the north coast and killed its 39 men; Columbus found it in ruins in November 1493.',
   '卡奥纳博之战士摧毁哥伦布留于北岸之要塞，杀其三十九人；哥伦布于1493年11月见其已成废墟。', TSRC)
ev('Spanish conquest of Maguana', '西班牙征服马瓜纳', 'evt.invasion', 1495, 1496, [(MAG, 'affected', EN_), (CAS, 'party', '')],
   'Ojeda captured Caonabo (March 1495); his brother Manicaotex was defeated and Maguana brought under Columbus\'s tribute of gold and cotton.',
   '奥赫达俘获卡奥纳博（1495年3月）；其弟马尼卡奥特克斯战败，马瓜纳被纳入哥伦布之黄金与棉花贡赋。', TSRC)
ev('Jaragua massacre', '哈拉瓜屠杀', 'evt.mass_atrocity', 1503, 1503, [(JAR, 'affected', EN_), (CAS, 'party', '')],
   'Governor Ovando, received by Anacaona at Jaragua, had the assembled caciques (40–80) burned in their meeting house; Anacaona was taken to Santo '
   'Domingo and hanged.', '总督奥万多受阿纳卡奥纳款待于哈拉瓜，将聚集之酋长（四十至八十人）焚于会所；阿纳卡奥纳被押至圣多明各处绞。', TSRC)
ev('Enriquillo\'s revolt', '恩里基约起事', 'evt.revolt', 1519, 1533, [(ENR, 'party', ST_), (CAS, 'party', '')],
   'Enrique rose against his encomendero at San Juan de la Maguana and held the Sierra de Bahoruco for fourteen years against the Audiencia\'s expeditions.',
   '恩里克于圣胡安—德拉马瓜纳反抗其委托监护主，据巴奥鲁科山脉十四年，抵御检审法院之远征。', TSRC)
ev('Peace of Barrionuevo', '巴里奥努埃沃和约', 'evt.treaty', 1533, 1533, [(ENR, 'party', EN_), (CAS, 'party', '')],
   'Charles V\'s envoy Francisco de Barrionuevo met Enrique in the mountains and gave him the royal letter: freedom for him and his people and the title '
   'Don, against his submission (August 1533).', '查理五世之使者弗朗西斯科·德巴里奥努埃沃于山中会见恩里克，交予王函：以归顺换取其本人与部众之自由及“唐”之称号（1533年8月）。', TSRC)
# Haiti
ev('Haitian Revolution', '海地革命', 'evt.war', 1791, 1804, [(EMP, 'party', ''), (FRR, 'party', '')],
   'From the rising of the northern plain (August 1791) to the defeat of Leclerc\'s and Rochambeau\'s expedition at Vertières (18 November 1803) and '
   'the French evacuation; Toussaint\'s Saint-Domingue of 1798–1802 is recorded i1 (R2 a, X1561).', '自北部平原起义（1791年8月）至勒克莱尔与罗尚博之远征军于韦尔蒂埃尔战败（1803年11月18日）及'
   '法军撤离；1798—1802年杜桑之圣多明克录为i1（R2 a，X1561）。', SRC[EMP], wikidata='Q201542')
ev('Haitian Declaration of Independence', '海地独立宣言', 'evt.independence', 1804, 1804, [(EMP, 'party', ST_), (FRR, 'affected', '')],
   'Proclaimed at Gonaïves on 1 January 1804 by Dessalines and the generals of the Indigenous Army, naming the country Haiti.', '1804年1月1日德萨林与原住民军将领于戈纳伊夫宣布，'
   '定国名为海地。', SRC[EMP], start_month=1, start_day=1)
ev('1804 Haiti massacre', '1804年海地屠杀', 'evt.mass_atrocity', 1804, 1804, [(EMP, 'party', '')],
   'On Dessalines\'s orders most of the remaining French population was killed (February–April 1804).', '依德萨林之命，残留之法国居民多被杀害（1804年2—4月）。', SRC[EMP])
ev('Haitian Constitution of 1805', '1805年海地宪法', 'evt.constitution', 1805, 1805, [(EMP, 'party', '')],
   'The imperial constitution of 20 May 1805: an emperor named by the army, no dominant religion, all Haitians "known as blacks".', '1805年5月20日帝国宪法：皇帝由军队推举，'
   '无主导宗教，全体海地人“均称黑人”。', SRC[EMP])
ev('Assassination of Dessalines', '德萨林遇刺', 'evt.assassination', 1806, 1806, [(EMP, 'party', EN_), (STA, 'party', ST_), (REP, 'party', ST_)],
   'Jacques I was killed at Pont-Rouge near Port-au-Prince (17 October 1806) by officers of the South and West; Christophe and Pétion divided the country.',
   '雅克一世于太子港附近红桥为南部与西部军官所杀（1806年10月17日）；克里斯托夫与佩蒂翁瓜分国家。', SRC[EMP], start_month=10, start_day=17)
ev('Haitian Constitution of 1806', '1806年海地宪法', 'evt.constitution', 1806, 1806, [(REP, 'party', '')],
   'The constituent assembly\'s constitution of 27 December 1806 vested power in the Senate, which elected the president.', '制宪会议1806年12月27日宪法将权力授予参议院，由其选举总统。', SR)
ev('Haitian Constitution of 1807', '1807年海地宪法', 'evt.constitution', 1807, 1807, [(STA, 'party', '')],
   'Christophe\'s constitution of 17 February 1807 made him President and Generalissimo for life of the State of Haiti.', '克里斯托夫1807年2月17日宪法立其为海地国终身总统兼大元帅。', SRC[STA])
ev('Secession of the South (1810)', '南部分离（1810年）', 'evt.revolt', 1810, 1810, [(SOU, 'party', ST_), (REP, 'affected', '')],
   'Rigaud broke with Pétion at Les Cayes on 3 November 1810 and set up the departmental government of the South.', '里戈于1810年11月3日在莱凯与佩蒂翁决裂，建立南部省政府。', SSRC)
ev('Pact of Miragoâne', '米拉戈阿讷协定', 'evt.treaty', 1810, 1810, [(SOU, 'party', ''), (REP, 'party', '')],
   'Pétion and Rigaud met on the bridge of Miragoâne (2 December 1810) and agreed not to fight each other and to stand together against Christophe.',
   '佩蒂翁与里戈于米拉戈阿讷桥会晤（1810年12月2日），约定互不交战并共抗克里斯托夫。', SSRC)
ev('Proclamation of the Kingdom of Haiti', '宣布海地王国', 'evt.succession', 1811, 1811, [(STA, 'party', EN_), (KIN, 'party', ST_)],
   'The council of state proclaimed Christophe King Henri I (28 March 1811); he was crowned on 2 June 1811.', '国务会议宣布克里斯托夫为国王亨利一世（1811年3月28日）；1811年6月2日加冕。', SRC[KIN])
ev('Reunion of the South (1812)', '南部重新统一（1812年）', 'evt.unification', 1812, 1812, [(SOU, 'party', EN_), (REP, 'party', '')],
   'After Rigaud\'s death Borgella negotiated with Pétion and the South rejoined the republic without a fight (20–21 March 1812).', '里戈死后博尔热拉与佩蒂翁谈判，南部未经战斗重归共和国'
   '（1812年3月20—21日）。', SSRC)
ev('Death of Pétion', '佩蒂翁去世', 'evt.succession', 1818, 1818, [(REP, 'party', PH_)],
   'Pétion died on 29 March 1818; the Senate elected Jean-Pierre Boyer president for life.', '佩蒂翁于1818年3月29日去世；参议院选让-皮埃尔·布瓦耶为终身总统。', SR)
ev('Fall of the Kingdom of Haiti', '海地王国覆亡', 'evt.unification', 1820, 1820, [(KIN, 'affected', EN_), (REP, 'party', '')],
   'After Henri I\'s suicide (8 October 1820) the north submitted and Boyer entered Cap-Henry (26 October 1820).', '亨利一世自尽（1820年10月8日）后北方归顺，布瓦耶进入亨利角（1820年10月26日）。', SR)
ev('Unification of Hispaniola', '统一伊斯帕尼奥拉', 'evt.annexation', 1822, 1822, [(REP, 'party', '')],
   'Boyer occupied Santo Domingo (9 February 1822) after the short-lived Republic of Spanish Haiti (X0004); the island was ruled from Port-au-Prince to 1844.',
   '短暂之西属海地共和国（X0004）之后，布瓦耶占领圣多明各（1822年2月9日）；全岛由太子港统治至1844年。', SR)
ev('French recognition of Haitian independence', '法国承认海地独立', 'evt.treaty', 1825, 1825, [(REP, 'party', '')],
   'Charles X\'s ordinance of 17 April 1825, accepted by Boyer under the guns of a French fleet, recognised Haiti against an indemnity of 150 million francs.',
   '查理十世1825年4月17日敕令，布瓦耶于法国舰队炮口下接受，以一亿五千万法郎赔款换取承认海地。', SR)
ev('Revolution of 1843', '1843年革命', 'evt.revolt', 1843, 1843, [(REP, 'party', PH_)],
   'The Praslin manifesto and Hérard\'s revolt drove Boyer out (13 February – March 1843).', '普拉斯兰宣言与埃拉尔之起事迫使布瓦耶出走（1843年2月13日至3月）。', SR)
ev('Dominican War of Independence', '多米尼加独立战争', 'evt.war', 1844, 1856, [(REP, 'party', ''), (EM2, 'party', ''), (DOM1, 'party', '')],
   'From the Dominican declaration of 27 February 1844 to Soulouque\'s last failed campaign (1855–1856).', '自1844年2月27日多米尼加宣布独立至苏鲁克最后一次失败之战役（1855—1856年）。', SR)
ev('Proclamation of Faustin I', '福斯坦一世称帝', 'evt.succession', 1849, 1849, [(REP, 'party', EN_), (EM2, 'party', ST_)],
   'President Soulouque had himself proclaimed emperor by the chambers (26 August 1849).', '总统苏鲁克由两院宣布为皇帝（1849年8月26日）。', SRC[EM2])
ev('Revolution of 1859 (Haiti)', '1859年革命（海地）', 'evt.coup', 1858, 1859, [(EM2, 'affected', EN_), (REP, 'party', ST_)],
   'Geffrard rose at Gonaïves (22 December 1858) and Faustin I abdicated (15 January 1859).', '热弗拉尔于戈纳伊夫起事（1858年12月22日），福斯坦一世退位（1859年1月15日）。', SR)
ev('Haitian Concordat of 1860', '1860年海地政教协定', 'evt.treaty', 1860, 1860, [(REP, 'party', '')],
   'Geffrard\'s concordat with the Holy See (28 March 1860) brought French clergy and church schools.', '热弗拉尔与圣座之政教协定（1860年3月28日）引入法国教士与教会学校。', SR)
ev('Resignation of Geffrard', '热弗拉尔辞职', 'evt.succession', 1867, 1867, [(REP, 'party', PH_)],
   'Facing Salnave\'s rising, Geffrard resigned (13 March 1867) and left for Jamaica.', '面对萨尔纳夫之起事，热弗拉尔辞职（1867年3月13日）并前往牙买加。', SR)
ev('Haitian Civil War of 1868–1869', '1868—1869年海地内战', 'evt.civil_war', 1868, 1869, [(REP, 'party', '')],
   'The cacos of the north and the governments at Gonaïves and Les Cayes against Salnave, ending with his fall (December 1869; X1563).', '北方“卡科”与戈纳伊夫、莱凯之政府对抗萨尔纳夫，'
   '以其下台告终（1869年12月；X1563）。', SR)
ev('Election of Nissage-Saget', '尼萨热-萨热当选', 'evt.election', 1870, 1870, [(REP, 'party', PH_)],
   'The National Assembly elected Nissage-Saget president for four years (19–20 March 1870).', '国民议会选尼萨热-萨热为总统，任期四年（1870年3月19—20日）。', SR)
ev('Election of Salomon', '萨洛蒙当选', 'evt.election', 1879, 1879, [(REP, 'party', PH_)],
   'After the risings of 1879 the National Assembly elected Lysius Salomon president (23–26 October 1879).', '1879年起事后国民议会选利西乌斯·萨洛蒙为总统（1879年10月23—26日）。', SR)
ev('Haitian Civil War of 1888–1889', '1888—1889年海地内战', 'evt.civil_war', 1888, 1889, [(REP, 'party', PH_)],
   'Légitime at Port-au-Prince against Hyppolite\'s Republic of Northern Haiti (X1556), ending with Hyppolite\'s victory (August 1889).', '太子港之莱吉蒂姆对抗伊波利特之'
   '北海地共和国（X1556），以伊波利特获胜告终（1889年8月）。', SR)
ev('Haitian Civil War of 1902', '1902年海地内战', 'evt.civil_war', 1902, 1902, [(REP, 'party', PH_)],
   'Firmin\'s executive council in the Artibonite against Nord Alexis; Admiral Killick blew up his ship (6 September 1902).', '菲尔曼于阿蒂博尼特之执行委员会对抗诺尔·亚历克西；'
   '基利克海军上将炸沉其舰（1902年9月6日）。', SR)
ev('United States invasion of Haiti', '美国入侵海地', 'evt.invasion', 1915, 1915, [(REP, 'affected', EN_), (USA, 'party', '')],
   'US Marines landed at Port-au-Prince on 28 July 1915 after President Sam\'s killing; the treaty of September 1915 placed Haiti under US control (A0846).',
   '萨姆总统遇害后，美国海军陆战队于1915年7月28日在太子港登陆；1915年9月条约使海地受美国控制（A0846）。', SR, start_month=7, start_day=28)
ev('End of the United States occupation of Haiti', '美国结束占领海地', 'evt.restoration', 1934, 1934, [(REP, 'party', ST_), (USA, 'party', '')],
   'The last Marines left on 15 August 1934 under Roosevelt\'s Good Neighbor policy; US control of the customs lasted to 1941–1947.', '依罗斯福“睦邻政策”，最后一批陆战队于1934年8月15日撤离；'
   '美国对海关之控制延续至1941—1947年。', SR)
ev('Parsley massacre', '欧芹大屠杀', 'evt.mass_atrocity', 1937, 1937, [(REP, 'affected', ''), ('P01210', 'party', '')],
   'Trujillo\'s army killed thousands of Haitians in the Dominican borderlands (October 1937).', '特鲁希略之军队在多米尼加边境地区杀害数千海地人（1937年10月）。', SR)
ev('Revolution of 1946 (Haiti)', '1946年革命（海地）', 'evt.revolt', 1946, 1946, [(REP, 'party', PH_)],
   'Student strikes forced Lescot out (11 January 1946); a military committee ruled until Estimé\'s election (16 August 1946).', '学生罢课迫使莱斯科下台（1946年1月11日）；'
   '军事委员会执政至埃斯蒂梅当选（1946年8月16日）。', SR)
ev('1950 Haitian coup d\'état', '1950年海地政变', 'evt.coup', 1950, 1950, [(REP, 'party', PH_)],
   'The army deposed Estimé (10 May 1950) and Colonel Magloire\'s junta took power.', '军队推翻埃斯蒂梅（1950年5月10日），马格卢瓦尔上校之军政府掌权。', SR)
ev('Fall of Magloire', '马格卢瓦尔下台', 'evt.revolt', 1956, 1956, [(REP, 'party', PH_)],
   'A general strike forced Magloire out when he tried to stay beyond his term (12 December 1956).', '马格卢瓦尔谋求延任，总罢工迫其下台（1956年12月12日）。', SR)
ev('1957 Haitian general election', '1957年海地大选', 'evt.election', 1957, 1957, [(REP, 'party', PH_)],
   'François Duvalier won the army-run election of 22 September 1957 and took office on 22 October.', '弗朗索瓦·杜瓦利埃于1957年9月22日军方主持之选举中获胜，10月22日就职。', SR)
ev('Death of François Duvalier', '弗朗索瓦·杜瓦利埃去世', 'evt.succession', 1971, 1971, [(REP, 'party', PH_)],
   'Duvalier died on 21 April 1971; his son Jean-Claude, named heir by the constitution of January 1971, succeeded as president for life.',
   '杜瓦利埃于1971年4月21日去世；依1971年1月宪法立为继承人之其子让-克洛德继任终身总统。', SR)
ev('Fall of Jean-Claude Duvalier', '让-克洛德·杜瓦利埃下台', 'evt.revolt', 1986, 1986, [(REP, 'party', PH_)],
   'After months of protests Duvalier fled to France on 7 February 1986; Namphy\'s National Council of Government took power.', '数月抗议后杜瓦利埃于1986年2月7日出逃法国；'
   '南菲之国家治理委员会掌权。', SR)
ev('Haitian Constitution of 1987', '1987年海地宪法', 'evt.constitution', 1987, 1987, [(REP, 'party', '')],
   'Approved by referendum on 29 March 1987: a dual executive of president and prime minister, Creole an official language.', '1987年3月29日经公投通过：总统与总理之双首长行政，'
   '克里奥尔语为官方语言。', SR)
ev('Resignation of Avril', '阿夫里尔辞职', 'evt.succession', 1990, 1990, [(REP, 'party', PH_)],
   'Avril resigned (10 March 1990) and Ertha Pascal-Trouillot became provisional president to organise elections.', '阿夫里尔辞职（1990年3月10日），埃尔塔·帕斯卡尔-特鲁约任临时总统以组织选举。', SR)
ev('1991 Haitian coup d\'état', '1991年海地政变', 'evt.coup', 1991, 1991, [(REP, 'party', PH_)],
   'The army under Cédras overthrew Aristide (29–30 September 1991).', '塞德拉斯率军推翻阿里斯蒂德（1991年9月29—30日）。', SR)
ev('Operation Uphold Democracy', '维护民主行动', 'evt.invasion', 1994, 1995, [(REP, 'party', PH_), (USA, 'party', '')],
   'The US-led multinational force landed on 19 September 1994; the military leaders left and Aristide returned (15 October 1994).', '美国主导之多国部队于1994年9月19日登陆；'
   '军方领导人离开，阿里斯蒂德归国（1994年10月15日）。', SR)
ev('2004 Haitian coup d\'état', '2004年海地政变', 'evt.coup', 2004, 2004, [(REP, 'party', PH_)],
   'The rebellion from Gonaïves and US pressure forced Aristide out (29 February 2004).', '自戈纳伊夫兴起之叛乱与美国压力迫使阿里斯蒂德出走（2004年2月29日）。', SR)
ev('2006 Haitian general election', '2006年海地大选', 'evt.election', 2006, 2006, [(REP, 'party', PH_)],
   'Préval was elected president in February 2006 and took office on 14 May 2006.', '普雷瓦尔于2006年2月当选总统，5月14日就职。', SR)
ev('2010 Haiti earthquake', '2010年海地地震', 'evt.natural_disaster', 2010, 2010, [(REP, 'affected', '')],
   'The earthquake of 12 January 2010 destroyed much of Port-au-Prince; government estimates of the dead ran from 220,000 to 316,000.', '2010年1月12日地震摧毁太子港大部；'
   '政府估计死亡二十二万至三十一万六千人。', SR, start_month=1, start_day=12)
ev('Assassination of Jovenel Moïse', '若弗内尔·莫伊兹遇刺', 'evt.assassination', 2021, 2021, [(REP, 'party', PH_)],
   'President Moïse was killed at his residence on 7 July 2021; Ariel Henry became acting prime minister (20 July).', '总统莫伊兹于2021年7月7日在官邸遇害；阿里埃尔·亨利任代理总理（7月20日）。',
   SR, start_month=7, start_day=7)

# ------------------------------------------------------------------ 9. relations
d.add_relation(SOU, REP, 'split_from', start=1810, certainty=CT, source=SSRC, note_en='Rigaud\'s secession at Les Cayes (3 November 1810)',
               note_zh='里戈于莱凯分离（1810年11月3日）')
d.add_relation(SOU, REP, 'merged_into', start=1812, certainty=CT, source=SSRC, note_en='The South rejoined the republic (20–21 March 1812)',
               note_zh='南部重归共和国（1812年3月20—21日）')

# ------------------------------------------------------------------ 10. records (exclusions.csv): D3, D5, D7, D8 a; R2 a (C010, C015)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=REG, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S353)', reason_zh=rzh + '（S353）'))
X('Taíno cacicazgos of Maguá, Marién and Higüey (c. 1492 – 1504)', '马瓜、马里恩与伊圭之泰诺酋长国（约1492—1504年）', 1492, 1504, CA, XA, 'non_polity', '', TSRC,
  'Tested under R1 a (S352 C003; S353 D3 a). Guarionex of Maguá (21 nitaínos, seat near Santo Cerro), Guacanagarí of Marién (14 nitaínos, seat at El '
  'Guárico) and Cayacoa of Higüey, followed by Cotubanamá (hanged 1504), are known only from the contact decade: no predecessor, dated conquest or union '
  'shows the 25 years of paramount rule the Oceania reading asks (the enwiki claim that Guarionex was Guacanagarí\'s son is unsourced). Guarionex was '
  'captured in 1497 and 1502, Guacanagarí allied with the Spanish, and Higüey was conquered in 1503–1504. Under D3 b Higüey would be added 1492–1504',
  '依R1 a检验（S352 C003；S353 D3 a）。马瓜之瓜里奥内克斯（二十一个尼泰诺，驻圣塞罗附近）、马里恩之瓜卡纳加里（十四个尼泰诺，驻埃尔瓜里科）与伊圭之卡亚科阿及其继任者科图巴纳马（1504年'
  '被绞死）仅见于接触时期之十年：无前任、有年代之征服或合并可示大洋洲解读所要求之二十五年最高统治（英文维基称瓜里奥内克斯为瓜卡纳加里之子，无出处）。瓜里奥内克斯于1497年与1502年被俘，'
  '瓜卡纳加里与西班牙人结盟，伊圭于1503—1504年被征服。依D3 b，伊圭将作为1492—1504年之政体新增')
X('Cacicazgo of Agüeybaná in Boriquén (Puerto Rico, 1508 – 1511)', '博里肯（波多黎各）之阿圭巴纳酋长国（1508—1511年）', 1508, 1511, XA, XA, 'non_polity', '', TSRC,
  'Tested under R1 a (S352 C004; S353 D3 a). Agüeybaná I, "el cacique taíno más importante" of the island at Guaynía, received Ponce de León in 1508 and '
  'was succeeded by his brother Agüeybaná II, who led the rising of 1511 and was killed; the other caciques of the island fought with him. Both are '
  'known only from the conquest years, and whether Agüeybaná ruled the island\'s caciques or was the first among them is not recorded: a paramountcy of '
  'about 25 years cannot be shown',
  '依R1 a检验（S352 C004；S353 D3 a）。阿圭巴纳一世为岛上居瓜伊尼亚之“最重要之泰诺酋长”，1508年接待庞塞·德莱昂，其弟阿圭巴纳二世继位，领导1511年起事并战死；岛上其他酋长与之并肩作战。'
  '二人仅见于征服年间，阿圭巴纳究竟统辖全岛酋长抑或仅为其中之首无记载：无从证明约二十五年之最高统治')
X('Colonial governors who held territory by their own forces while professing allegiance (Jean Le Vasseur\'s Tortuga, 1640–1652; André Rigaud\'s South of '
  'Saint-Domingue, 1796–1800)', '以自身武力据地而自称效忠之殖民地总督（让·勒瓦瑟之托尔图加，1640—1652年；安德烈·里戈之圣多明克南部，1796—1800年）', 1640, 1800, XA, XA, 'i1', FRK,
  X2(W, WSH, HAW),
  'Recorded under R2 a (S352 C010; standards v1.65). François Le Vasseur, sent by the lieutenant-general de Poincy, took Tortuga (30 August 1640, '
  'WorldStatesmen; commandant from November 1641), fortified it and refused de Poincy\'s orders while calling himself its French governor, until his '
  'murder (July 1652); Rigaud held the South as a general of the French Republic against Toussaint until the War of Knives (June 1799 – August 1800). '
  'Neither claimed a state of its own; both are counted with the colony (A0843, A0844)',
  '依R2 a记录（S352 C010；标准v1.65）。弗朗索瓦·勒瓦瑟受副总督德普安西派遣，取得托尔图加（1640年8月30日，WorldStatesmen；1641年11月起任司令），筑垒自守，以法国总督自居而拒受德普安西'
  '之令，至其遇害（1652年7月）；里戈以法兰西共和国将军身份据南部对抗杜桑，至“刀之战争”（1799年6月—1800年8月）。二者均未主张自身之国家；均计入殖民地（A0843、A0844）')
X('Maniel of Bahoruco (Le Maniel; c. 1660 – 1795)', '巴奥鲁科之逃奴村（勒马尼埃尔；约1660—1795年）', 1660, 1795, CA, XA, 'non_polity', '', TSRC,
  'Tested under the S345 R3 a reading (S352 C012; S353 D5 a). The maroons of the Bahoruco and the border sierras between Saint-Domingue and Santo Domingo, '
  'formed "over a century" before 1784 (enwiki "El Maniel"), raided both colonies, moved across the border when attacked and negotiated with the French '
  'and Spanish authorities (1782–1785); a settlement at Naranjo was "founded in 1790 after years of wrangling" (Project MUSE). Chiefs of bands are named '
  '(Michel, captured 1719; Santiago in the 1780s), but the study of the reducción finds that "no obedecen a nadie, sino cada uno gobierna a su familia" '
  'and that each group followed its own strategy: no ruler or council chosen by the community held a territory for it (the Kīngitanga reading)',
  '依S345 R3 a解读检验（S352 C012；S353 D5 a）。巴奥鲁科与圣多明克、圣多明各边界山地之逃奴，于1784年以前“一个多世纪”即已形成（英文维基“El Maniel”），袭扰两殖民地，受攻则越界，并与法国'
  '及西班牙当局谈判（1782—1785年）；纳兰霍定居点“经多年纷争于1790年建立”（Project MUSE）。有诸团伙首领之名（米歇尔，1719年被俘；1780年代之圣地亚哥），然关于其归化之研究认为“他们不服从'
  '任何人，各人管治其家”，各群体各行其策：无社群推举之统治者或议会为其据有领土（基恩吉坦加解读）')
X('Saint-Domingue under Toussaint Louverture (1798 – 1802)', '杜桑·卢维杜尔治下之圣多明克（1798—1802年）', 1798, 1802, XA, XA, 'i1', EMP, X2(W, WSH, HAW),
  'Recorded under R2 a (S352 C015; standards v1.65). Toussaint, French general-in-chief, forced out Hédouville (October 1798), made the Maitland '
  'convention with Britain (1798), defeated Rigaud (1800), occupied Santo Domingo (January 1801) and gave the colony the constitution of 8 July 1801, '
  'which made him governor for life but declared the island "a single colony, which is part of the French Empire"; Leclerc\'s expedition ended it (6 '
  'May 1802). The constitution of 1801 is the nominal start of the Empire of Haiti (P00919); Cliopatria\'s "Haiti" layer 1792–1802 corresponds; Toussaint '
  'is listed with the hereditary governors for the Stage 3 close (S196 D1)',
  '依R2 a记录（S352 C015；标准v1.65）。法国总司令杜桑逐走埃杜维尔（1798年10月），与英国订立梅特兰协定（1798年），击败里戈（1800年），占领圣多明各（1801年1月），并于1801年7月8日颁布殖民地'
  '宪法，立其为终身总督，然宣称该岛为“法兰西帝国之一部分之单一殖民地”；勒克莱尔之远征终结之（1802年5月6日）。1801年宪法为海地帝国（P00919）之名义起始；Cliopatria“Haiti”1792—1802年图层'
  '与之对应；杜桑列入第三阶段收尾之世袭总督条目（S196 D1）')
X('Goman\'s Grand\'Anse (1807 – 1820)', '戈曼之大湾（1807—1820年）', 1807, 1820, XA, XA, 'i3', REP, X2(W, HAW),
  'Tested on I3 and the v1.57 note (S352 C018; S353 D7 a). Jean-Baptiste Perrier (Goman), a maroon captain of the Platons risings, led the peasants of the '
  'southern Grand\'Anse from 1807 and "for a brief period ... essentially ran a separate, independent government", financed by Christophe, whose authority '
  'he recognised; Boyer\'s campaign ended the revolt (1819–1820). His bands held mountain zones that changed hands with the campaigns, without a proclaimed '
  'state or a frontier, and he acted as Christophe\'s ally',
  '依I3与v1.57附注检验（S352 C018；S353 D7 a）。普拉通起事之逃奴首领让-巴蒂斯特·佩里耶（戈曼）自1807年领导大湾南部之农民，“一度……实际上运行一个独立之政府”，受克里斯托夫资助并承认其权威；'
  '布瓦耶之征讨终结其起事（1819—1820年）。其部众所据为随战事易手之山区，无宣布之国家与边界，且以克里斯托夫盟友身份行事')
X('Republic of the North and Southern State of Haiti (1868 – 1869)', '北方共和国与海地南方国（1868—1869年）', 1868, 1869, XA, XA, 'i3', REP, X2(W, WSH, HAW),
  'Tested under S217 R3 a, v1.9 and the S322 R5 a note (S352 C021; S353 D8 a). Against President Salnave, Nissage-Saget formed a provisional government of '
  'the "Republic of the North" at Gonaïves (25 April 1868) and Michel Domingue the "Southern State of Haiti" at Les Cayes (8 May 1868); allied, they '
  'besieged Port-au-Prince and took it in December 1869, and their leaders then governed the republic (Nissage-Saget president 1870, Domingue 1874). They '
  'claimed to restore the republic of 1867 and kept Haiti\'s name and constitution, so they are rival governments of a civil war within the republic: '
  'their leaders are entered as rival claimants of P00927 (D8 b: two polities added)',
  '依S217 R3 a、v1.9与S322 R5 a附注检验（S352 C021；S353 D8 a）。为对抗萨尔纳夫总统，尼萨热-萨热于戈纳伊夫组建“北方共和国”临时政府（1868年4月25日），米歇尔·多曼格于莱凯组建“海地南方国”'
  '（1868年5月8日）；二者联合围攻太子港并于1869年12月攻克，其领导人随后执掌共和国（尼萨热-萨热1870年任总统，多曼格1874年）。其宣称恢复1867年之共和国，保留海地国号与宪法，故为共和国内战中'
  '之对立政府：其领导人录为P00927之对立主张者（D8 b：新增两个政体）')

# ------------------------------------------------------------------ 11. administrations (W10; S352 C005, C017; D15 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
ADM(name_en='Spanish Hispaniola (1492–1697)', name_zh='西属伊斯帕尼奥拉（1492—1697年）', type='colony', start=1492, end=1697, admin_polity_ids=CAS, native_polity_id='',
    present_day_codes='DOM;HTI', wikidata='Q2919465', source=X2(W, HAW, TAW, WSH),
    note_en='W10 (S353; S352 C005; D15 a): La Navidad (December 1492), La Isabela (1494) and Santo Domingo (1496), the Columbian Viceroyalty to 1526, the '
    'Royal Audiencia (1511) and the Captaincy General of Santo Domingo; the Taíno cacicazgos fell by 1504 (Maguana and Jaragua, P02424–P02425) and '
    'Enriquillo held the Bahoruco 1519–1533 (P02426); the north and west were abandoned after the Devastations of Osorio (1605–1606), and France\'s hold '
    'on the west was recognised at Ryswick (20 September 1697). Spanish Santo Domingo after 1697 is entered in B2.',
    note_zh='W10（S353；S352 C005；D15 a）：拉纳维达德（1492年12月）、拉伊莎贝拉（1494年）与圣多明各（1496年），至1526年之哥伦布总督辖区，王家检审法院（1511年）与圣多明各都督府；泰诺诸酋长国'
    '至1504年覆亡（马瓜纳与哈拉瓜，P02424—P02425），恩里基约于1519—1533年据巴奥鲁科（P02426）；北部与西部于奥索里奥之“荒废”（1605—1606年）后被弃，法国对西部之占有于里斯维克（1697年9月20日）'
    '获承认。1697年后之西属圣多明各于B2录入。')
ADM(name_en='French Tortuga (1640–1665)', name_zh='法属托尔图加（1640—1665年）', type='colony', start=1640, end=1665, admin_polity_ids=FRK, native_polity_id='',
    present_day_codes='HTI', wikidata='', source=X2(W, WSH),
    note_en='W10 (S353; S352 C005, C010): Le Vasseur\'s Tortuga (30 August 1640) under the lieutenant-general of the French Isles, the Knights of Malta\'s '
    'possession (1651–1665), the Spanish occupation of 1654–1655 and the English posts of 1631–1635, 1639–1641 and 1656–1660 (not entered); continued by '
    'the West India Company\'s colony of Tortuga and the Coast of Saint-Domingue (A0844).',
    note_zh='W10（S353；S352 C005、C010）：法属群岛副总督辖下勒瓦瑟之托尔图加（1640年8月30日），马耳他骑士团所领（1651—1665年），1654—1655年西班牙占领与1631—1635、1639—1641、1656—1660年英国'
    '据点（不录）；由西印度公司之托尔图加与圣多明克海岸殖民地（A0844）延续。')
ADM(name_en='Saint-Domingue (1665–1803)', name_zh='圣多明克（1665—1803年）', type='colony', start=1665, end=1803, admin_polity_ids=X2(FRK, FRR), native_polity_id='',
    present_day_codes='HTI', wikidata='Q861551', source=X2(W, WSH),
    note_en='W10 (S353; S352 C005; D15 a): d\'Ogeron\'s governorship of Tortuga and the Coast (6 June 1665) under the French West India Company, the colony '
    'recognised at Ryswick (1697), governors-general from 1714, the richest sugar colony of the 18th century; the revolution from 1791, the civil '
    'commissioners, Toussaint (recorded i1, X1561), Leclerc\'s and Rochambeau\'s expedition, until the French evacuated Cap-Français (29 November 1803).',
    note_zh='W10（S353；S352 C005；D15 a）：法国西印度公司辖下多热龙之托尔图加与海岸总督任期（1665年6月6日），里斯维克承认之殖民地（1697年），1714年起设总督，18世纪最富之蔗糖殖民地；1791年起之'
    '革命，民政专员，杜桑（录为i1，X1561），勒克莱尔与罗尚博之远征，至法军撤离法兰西角（1803年11月29日）。')
ADM(name_en='British occupation of Saint-Domingue (1793–1798)', name_zh='英国占领圣多明克（1793—1798年）', type='military_occupation', start=1793, end=1798,
    admin_polity_ids=GBR, native_polity_id='', present_day_codes='HTI', wikidata='', source=X2(W, WSH),
    note_en='W10 (S353; S352 C005): British forces landed at Jérémie (19 September 1793) at the planters\' invitation and took Port-au-Prince (June 1794); '
    'military governors from Whitelocke to Maitland, who evacuated by his convention with Toussaint (2 October 1798).',
    note_zh='W10（S353；S352 C005）：英军应种植园主之邀于热雷米登陆（1793年9月19日），攻取太子港（1794年6月）；军事总督自怀特洛克至梅特兰，后者依与杜桑之协定撤离（1798年10月2日）。')
ADM(name_en='United States occupation of Haiti (1915–1934)', name_zh='美国占领海地（1915—1934年）', type='military_occupation', start=1915, end=1934, admin_polity_ids=USA,
    native_polity_id=REP, present_day_codes='HTI', wikidata='Q3298759', source=X2(W, WSH, HAW),
    note_en='W10 (S353; S352 C017; D15 a): the gap of the Republic of Haiti (P00927): US Marines from 28 July 1915, the treaty of 16 September 1915 (customs, '
    'finances, gendarmerie), the dissolution of the legislature (1917), the constitution of 1918, the Caco War of Charlemagne Péralte (recorded i3, X1555), '
    'the High Commissioner (1922–1930), until the withdrawal (15 August 1934).',
    note_zh='W10（S353；S352 C017；D15 a）：海地共和国（P00927）之中断期：1915年7月28日起美国海军陆战队，1915年9月16日条约（海关、财政、宪兵），解散议会（1917年），1918年宪法，夏勒马涅·'
    '佩拉尔特之“卡科战争”（录为i3，X1555），高级专员（1922—1930年），至撤军（1934年8月15日）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21; the A7 screen, S352)
for pid_, name, rel_, q, nen, nzh in [
        (EMP, 'Empire of Haiti', 'part', 'Q2006756', 'Layer 1805–1915 named after the First Empire; its years 1805–1806 are this polity (31.2 thousand km²) '
         '(date_check: start +1)', '图层1805—1915年以第一帝国命名；其1805—1806年部分为本政体（3.12万平方公里）（date_check：起始+1）'),
        (STA, 'Empire of Haiti', 'part', 'Q2006756', 'The layer draws all western Hispaniola as the republic in 1807–1821; the northern State is not drawn '
         'apart', '图层于1807—1821年将整个伊斯帕尼奥拉西部画作共和国；北方之海地国未单独绘出'),
        (KIN, 'Empire of Haiti', 'part', 'Q2006756', 'As for the State of Haiti: the kingdom is inside the republic\'s polygon of 1809–1821', '同海地国：王国在共和国'
         '1809—1821年之多边形内'),
        (REP, 'Empire of Haiti', 'part', 'Q2006756', 'The layer\'s republic polygons 1807–1848 and 1859–1915 (31.2; 84.4 thousand km² with the east in '
         '1822–1845) are this polity\'s first two spans', '图层1807—1848年与1859—1915年之共和国多边形（3.12万；1822—1845年连东部8.44万平方公里）为本政体之前两段'),
        (REP, 'Republic of Haiti', 'same', 'Q790', 'Layer 1936–2024 (31.2 thousand km²); the span resumes 1934 (date_check: start +2)', '图层1936—2024年（3.12万平方公里）；'
         '本段自1934年恢复（date_check：起始+2）'),
        (EM2, 'Empire of Haiti', 'part', 'Q2006756', 'The layer\'s "Second Empire of Haiti" polygon 1849–1858 (31.2 thousand km²) is this polity (date_check: '
         'end −1)', '图层“Second Empire of Haiti”1849—1858年多边形（3.12万平方公里）为本政体（date_check：终止−1）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files listed on enwiki "Flag of Haiti" and the infoboxes
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (EMP, 1804, 1805, 'Flag of Haiti (1803–1804).svg', 'Flag of Haiti', '海地国旗', PB, 'The blue and red bicolour of independence (WorldStatesmen 1 January 1804 – '
         '20 May 1805)', '独立时之蓝红双色旗（WorldStatesmen 1804年1月1日—1805年5月20日）'),
        (EMP, 1805, 1806, 'Flag of Haiti (1964–1986, civil).svg', 'Flag of the Empire of Haiti', '海地帝国国旗', CT, 'The black and red vertical bicolour of '
         'the constitution of 1805 (enwiki "Flag of Haiti")', '1805年宪法所定之黑红竖双色旗（英文维基“Flag of Haiti”）'),
        (STA, 1806, 1811, 'Flag of Haiti (1806–1811).svg', 'Flag of the State of Haiti', '海地国国旗', CT, 'enwiki "Flag of Haiti"', '英文维基“Flag of Haiti”'),
        (KIN, 1811, 1820, 'Flag of Haiti (1964–1986, civil).svg', 'Flag of the Kingdom of Haiti', '海地王国国旗', PB, 'The black and red bicolour (enwiki "Flag of '
         'Haiti"; WorldStatesmen 20 May 1805 – 8 October 1820)', '黑红双色旗（英文维基“Flag of Haiti”；WorldStatesmen 1805年5月20日—1820年10月8日）'),
        (REP, 1806, 1849, 'Flag of Haiti (1807–1849).svg', 'Flag of the Republic of Haiti', '海地共和国国旗', CT, 'The blue and red horizontal bicolour of the '
         'republic', '共和国之蓝红横双色旗'),
        (EM2, 1849, 1859, 'Flag of Haiti (1849–1859).svg', 'Flag of the Empire of Haiti', '海地帝国国旗', CT, 'enwiki "Flag of Haiti"', '英文维基“Flag of Haiti”'),
        (REP, 1859, 1915, 'Flag of Haiti (1820–1849, 1859–1964).svg', 'Flag of Haiti', '海地国旗', CT, 'The blue and red bicolour with the arms (state flag)',
         '附国徽之蓝红双色旗（国家旗）'),
        (REP, 1934, 1964, 'Flag of Haiti (1820–1849, 1859–1964).svg', 'Flag of Haiti', '海地国旗', CT, 'The same flag after the occupation', '占领后沿用之同一旗帜'),
        (REP, 1964, 1986, 'Flag of Haiti (1964–1986).svg', 'Flag of Haiti', '海地国旗', CT, 'Duvalier\'s black and red flag (21 June 1964 – 25 February 1986)',
         '杜瓦利埃之黑红旗（1964年6月21日—1986年2月25日）'),
        (REP, 1986, '', 'Flag of Haiti.svg', 'Flag of Haiti', '海地国旗', CT, 'The blue and red flag restored on 25 February 1986', '1986年2月25日恢复之蓝红旗')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
SMALL = g('C', 'Small army.', '小规模军队。')
ARMY = g('C', 'Army in power.', '军队掌权。')
MILR = g('D', 'Military rule.', '军人统治。')
STONE = g('D', 'Stone and wood tools; no metalworking beyond gold.', '石器木器；除黄金外无金属加工。')
RT = {
  EMP: [CC(g('D', 'Plantations ruined; forced labour on state estates.', '种植园荒废；国有庄园之强迫劳动。'), g('B', 'Won independence; fortified the interior.', '赢得独立；于内地筑垒。'),
           OR, OR, g('D', 'Despotic rule ended in assassination.', '专制统治以遇刺告终。'), g('D', 'Massacre of the French; forced field labour.', '屠杀法国人；强迫田间劳动。'))],
  STA: [CC(g('C', 'Plantations kept working under military discipline.', '种植园在军纪下维持运作。'), g('B', 'Large army; held the north against the South.', '大军；据北方抗南方。'),
           OR, g('C', 'Citadelle Laferrière begun.', '始建拉费里埃城堡。'), g('C', 'Military state under a president for life.', '终身总统治下之军事国家。'),
           g('D', 'Forced labour on leased estates.', '租佃庄园之强迫劳动。'))],
  KIN: [CC(g('B', 'Sugar exports revived under the Code Henry.', '《亨利法典》下蔗糖出口复兴。'), g('B', 'Standing army and the Citadelle.', '常备军与城堡。'),
           g('B', 'Sans-Souci, schools and a royal press.', '无忧宫、学校与王家印刷所。'), g('B', 'Citadelle Laferrière and palaces.', '拉费里埃城堡与宫殿。'),
           g('C', 'Absolute monarchy with a created nobility.', '设新封贵族之专制君主制。'), g('D', 'Forced labour on the estates.', '庄园之强迫劳动。'))],
  EM2: [CC(g('D', 'State monopolies and a collapsing gourde.', '国家专营与古德崩溃。'), g('D', 'Failed invasions of the Dominican Republic.', '入侵多米尼加失败。'), OR, OR,
           g('D', 'Autocracy, purges and massacres.', '专制、清洗与屠杀。'), g('D', 'Persecution of the mulatto elite.', '迫害穆拉托精英。'))],
  REP: [CC(g('C', 'Smallholdings replaced the plantations.', '小农地取代种植园。'), g('C', 'Stalemate with the North.', '与北方相持。'), g('C', 'Lycée Pétion founded, 1816.', '1816年创办佩蒂翁中学。'),
           OR, g('C', 'Senate republic, then a president for life.', '参议院共和国，继为终身总统。'), g('B', 'Land distributed to soldiers.', '分地予士兵。')),
        CC(g('D', 'The French indemnity of 1825.', '1825年法国赔款。'), g('B', 'United Haiti and Hispaniola.', '统一海地与伊斯帕尼奥拉。'), OR, OR,
           g('C', 'Long, stable presidency for life.', '长期稳定之终身总统任期。'), g('C', 'Rural Code bound peasants to estates.', '《农村法典》将农民束缚于庄园。')),
        CC(g('D', 'Debt and disorder.', '债务与混乱。'), g('D', 'Lost the east, 1844.', '1844年失去东部。'), OR, OR, g('D', 'Coups and short presidencies.', '政变与短暂之总统任期。'),
           g('D', 'Piquet risings and the massacre of 1848.', '皮凯起事与1848年屠杀。')),
        CC(g('C', 'Cotton boom of the 1860s.', '1860年代之棉花繁荣。'), SMALL, g('B', 'Concordat schools; Haitian letters.', '政教协定学校；海地文学。'), OR,
           g('C', 'Authoritarian presidency.', '威权总统任期。'), OR),
        CC(g('D', 'Civil war and paper money.', '内战与纸币。'), g('D', 'Civil war.', '内战。'), OR, OR, g('D', 'Civil war; Salnave executed.', '内战；萨尔纳夫被处决。'),
           g('D', 'War in the countryside.', '乡村战乱。')),
        CC(OR, SMALL, OR, OR, g('C', 'Parliamentary politics, overturned in 1876.', '议会政治，1876年遭推翻。'), OR),
        CC(g('C', 'Coffee exports; National Bank, 1880.', '咖啡出口；1880年国民银行。'), g('C', 'Crushed the revolt of 1883.', '镇压1883年起事。'), OR,
           g('B', 'Telegraph and the Postal Union.', '电报与万国邮政联盟。'), g('C', 'National Party rule.', '国民党统治。'), OR),
        CC(g('C', 'Coffee exports.', '咖啡出口。'), g('C', 'Civil war of 1888–1889.', '1888—1889年内战。'), g('B', 'Firmin\'s The Equality of Human Races.', '菲尔曼《论人种平等》。'),
           g('B', 'Hyppolite\'s bridges, markets and telegraph.', '伊波利特之桥梁、市场与电报。'), g('C', 'Generals elected after civil war.', '内战后当选之将军。'), OR),
        CC(g('D', 'Foreign debt and the Consolidation scandal.', '外债与“合并债务”丑闻。'), g('D', 'Caco armies toppled presidents.', '“卡科”武装推翻总统。'), OR, OR,
           g('D', 'Six presidents in four years.', '四年六任总统。'), g('D', 'Violence; massacre of prisoners, 1915.', '暴力；1915年屠杀囚犯。')),
        CC(g('D', 'Depression; customs still under US control.', '大萧条；海关仍受美国控制。'), SMALL, g('B', 'Indigéniste literature and art.', '本土主义文学与艺术。'), OR,
           g('D', 'Plebiscites and dictatorship.', '公民投票与独裁。'), g('D', 'Anti-superstition campaign against Vodou.', '针对伏都教之“反迷信运动”。')),
        CC(OR, SMALL, g('B', 'Haitian art movement; Bicentennial exposition.', '海地艺术运动；二百周年博览会。'), OR, g('C', 'Elected by the assembly; deposed by the army.', '议会选出；为军队推翻。'),
           g('B', 'Labour laws and unions.', '劳工法与工会。')),
        CC(g('B', 'Coffee boom and tourism.', '咖啡繁荣与旅游业。'), ARMY, g('B', 'Haitian art renaissance.', '海地艺术复兴。'), OR, MILR, OR),
        CC(g('D', 'Strikes and paralysis.', '罢工与瘫痪。'), ARMY, OR, OR, g('D', 'Five governments in ten months.', '十个月五届政府。'), g('D', 'Street violence.', '街头暴力。')),
        CC(g('D', 'Aid cut; stagnation.', '援助中断；停滞。'), g('C', 'Militia replaced the purged army.', '民兵取代遭清洗之军队。'), g('D', 'Intellectuals killed or exiled.', '知识分子被杀或流亡。'),
           OR, g('D', 'Personalist terror.', '个人恐怖统治。'), g('D', 'Tens of thousands killed.', '数以万计之人被杀。')),
        CC(g('C', 'Assembly plants and foreign aid.', '装配工厂与外援。'), SMALL, g('D', 'Censorship.', '审查。'), OR, g('D', 'Dynastic dictatorship.', '世袭独裁。'),
           g('D', 'Repression and mass emigration.', '镇压与大规模移民。')),
        CC(g('D', 'Decline and smuggling.', '衰退与走私。'), ARMY, OR, OR, MILR, g('D', 'Election-day massacre, 1987.', '1987年选举日屠杀。')),
        CC(g('D', 'Poorest economy of the Americas.', '美洲最贫穷之经济。'), SMALL, OR, OR, g('B', 'First free election, 1990.', '1990年首次自由选举。'), OR),
        CC(g('D', 'Embargo.', '禁运。'), MILR, OR, OR, MILR, g('D', 'Repression and refugees.', '镇压与难民。')),
        CC(g('D', 'Aid-dependent stagnation.', '依赖外援之停滞。'), g('D', 'Army disbanded, 1995.', '1995年解散军队。'), OR, OR, g('C', 'Elected governments; disputed votes.', '民选政府；有争议之选举。'), OR),
        CC(g('D', 'Collapse after the coup.', '政变后崩溃。'), g('D', 'UN force kept order.', '联合国部队维持秩序。'), OR, OR, g('C', 'Interim government.', '过渡政府。'),
           g('D', 'Gang and political violence.', '帮派与政治暴力。')),
        CC(g('D', 'Earthquake of 2010.', '2010年地震。'), g('D', 'UN mission; no army until 2017.', '联合国特派团；2017年前无军队。'), OR, OR,
           g('C', 'Elected presidents; delayed elections.', '民选总统；选举延误。'), g('D', 'Cholera epidemic and poverty.', '霍乱疫情与贫困。')),
        CC(g('D', 'Economy strangled by gang blockades.', '帮派封锁扼杀经济。'), g('D', 'Gangs hold most of the capital.', '帮派控制首都大部。'), OR,
           g('D', 'Power and roads collapsing.', '电力与道路崩坏。'), g('D', 'No elected officials since 2023.', '2023年以来无民选官员。'), g('D', 'Mass displacement and hunger.', '大规模流离与饥饿。'))],
  MAG: [CC(g('C', 'Cassava gardens and alluvial gold.', '木薯园与冲积金。'), g('C', 'Destroyed La Navidad.', '摧毁拉纳维达德。'), g('C', 'Ceremonial plazas and zemí cults.', '祭祀广场与泽米崇拜。'),
           STONE, g('C', 'Paramount cacique over nitaínos.', '统辖尼泰诺之最高酋长。'), OR)],
  JAR: [CC(g('C', 'Cassava, cotton and fisheries.', '木薯、棉花与渔业。'), OR, g('B', 'Areítos and Anacaona\'s songs.', '阿雷伊托歌舞与阿纳卡奥纳之诗歌。'), STONE,
           g('C', 'Largest chiefdom; twenty-six districts.', '最大之酋长国；二十六区。'), OR)],
  ENR: [CC(g('D', 'Mountain refuge farming and raids.', '山中避难地农业与劫掠。'), g('B', 'Defeated Spanish expeditions for fourteen years.', '十四年间击败西班牙远征。'), OR,
           g('D', 'Captured Spanish arms only.', '仅有缴获之西班牙武器。'), g('C', 'A cacique with captains.', '酋长偕将领。'), g('C', 'Refuge for Taíno and Africans.', '泰诺人与非洲人之避难地。'))],
  SOU: [CC(OR, g('C', 'A separate army; no war fought.', '独立军队；未经交战。'), OR, OR, g('C', 'General-in-chief and council.', '总司令与议会。'), OR)]}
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
for pid_ in NEWP:
    d.delete_rating(pid_, reason='polity-level row left by add_polity; every phase graded under rubric v2.1 (V45)', source=SRC[pid_])

# ------------------------------------------------------------------ 15. nominal years asserted (V46); rulers inside spans; IDs as planned
import nominal_labels
assert NEWP == ['P02424', 'P02425', 'P02426', 'P02427'], NEWP
assert XS == ['X1557', 'X1558', 'X1559', 'X1560', 'X1561', 'X1562', 'X1563'], XS
assert AD == ['A0842', 'A0843', 'A0844', 'A0845', 'A0846'], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r['ruler_id'], r['name_en'], r['start'], r['end']))
print(f'S353: rulers set {N_SET}, added {N_ADD}; phases', {p: len(v) for p, v in PH.items()}, '+ 4 added; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', XS, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
