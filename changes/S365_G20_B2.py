"""S365 — S3-G20-B2: the modern states of North America re-phased and their ruler lists checked (the United States P00895, the Vermont
Republic P00896, the Republic of Texas P00982, the Confederate States P01020, Canada P01029); the settler governments tested (Watauga,
Franklin, Oregon, Indian Stream, the Red River government) and recorded; the Thirteen Colonies, Newfoundland, the Dominion of Canada before
1931, the Pacific colonies, the Oregon Country and Saint Pierre and Miquelon as administrations (W10); the G20 close.
Standards v1.67 (S51: a declaration by a body that already governs starts the polity; v1.9: one republic through its constitutions; I2 v1.22
T1 and S62 for Canada; I3 with the v1.57 note (dual power) and the S322 R5 a note; the S352 R2 a note; I5 v1.12 and X1599; A.3 roles; the S328
labels; §7c flags).
Every ruler row checked against the English Wikipedia ("List of presidents of the United States", "President of the Continental Congress",
"List of governors of Vermont", "President of the Republic of Texas", "President of the Confederate States of America", "List of governors
general of Canada", "List of prime ministers of Canada") and an independent list: WorldStatesmen "United States of America"
(United_States.html, with the Confederacy and Texas), "Vermont State Government 1777–1791" (US_Vermont.html) and "Canada" (Canada.html), read
2026-12-02; offices after June 2026 checked by web search (Trump in office after the midterms of 3 November 2026, AP; Carney prime minister in
November 2026, pm.gc.ca; Arbour governor general from 8 June 2026, Canada Gazette).
PROPOSED 2026-12-02 (S365). Report notes/sessions/2026-12-02-S365-G20-B2.md. Templates: changes/S362_G19_B6.py, changes/S364_G20_B1.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The United States: 'a' twelve phases (the Continental Congress 1776–1781 gov.provisional; the Confederation 1781–1789
     gov.rep.directorial; then gov.rep.presidential cut at 1803, 1848, 1861, 1865, 1877, 1898, 1933, 1945 and 1991) | 'b' eight phases
     (1789–1861 one phase; 1865–1898 one; 1898–1945 one; −4 phases).
  D2 The Congress years: 'a' the presidents of Congress as presiding officers (new title, head_of_state), Carroll and Ramsay added as acting
     presidents (≥ 1 month, WorldStatesmen), Washington's row as commander-in-chief deleted (A.3: Congress held power) | 'b' Washington kept as an
     effective ruler 1776–1783.
  D3 Vermont: 'a' two phases (the Council of Safety 1777–1778 gov.provisional, with Chittenden as its president added; the governors 1778–1791)
     | 'b' one phase, gov.rep.presidential throughout (−1 phase, −1 row).
  D4 Texas: 'a' one phase 1836–1846 (gov.rep.presidential; Burnet's ad interim government under the constitution of March 1836) | 'b' two
     phases, the ad interim government (March–October 1836) as gov.provisional (+1 phase).
  D5 The Confederacy: 'a' one phase 1861–1865 (gov.rep.presidential; the provisional government of 1861–1862 noted) | 'b' two phases, the
     provisional government (February 1861 – February 1862) as gov.provisional (+1 phase).
  D6 Canada: 'a' three phases (1931–1949, 1949–1982, 1982–); the administrators and deputies acting a month or more added (Duff 1935 and
     1940, Rinfret 1952, Taschereau 1967, Laskin 1974) | 'b' two phases (1931–1982, 1982–; −1 phase).
  D7 Tests: 'a' none passes: the Watauga Association i3 (no state proclaimed), the State of Franklin i3 (North Carolina's courts and officers
     ran beside it: dual power, v1.57), the Provisional Government of Oregon i1 (S322 R5 a), the Republic of Indian Stream i1 (internal
     government only "till such time as we can ascertain to what government we properly belong"), the Red River provisional government i1
     (allegiance to the Crown, S352 R2 a; nine months) | 'b' Franklin (1784–1788) and Indian Stream (1832–1835) added (+2 polities).
  D8 Administrations: 'a' A0930–A0939 (Virginia; Plymouth and Massachusetts Bay; Rhode Island; the other Atlantic colonies; the Dominion of
     Canada 1867–1931; Newfoundland colony and dominion; the Pacific colonies; the Oregon Country as a condominium; Saint Pierre and Miquelon)
     | 'b' the Oregon Country without a row (−1).
  D9 Canada's flag before 1965: 'a' the Canadian Red Ensign (1921 and 1957 designs, government use from 1924 and 1945) | 'b' no row before
     1965 (the Royal Union Flag was the official flag; −2 flag rows).
Run from the repo root:  python changes/S365_G20_B2.py   then  python scripts/validate.py
"""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S365')
DATE = '2026-12-02'
W = 'enwiki'
USA, VER, TEX, CSA, CAN = 'P00895', 'P00896', 'P00982', 'P01020', 'P01029'
ALL = (USA, VER, TEX, CSA, CAN)
GBR, ENG, CWE, FRA, MEX = 'P00859', 'P00487', 'P01429', 'P00339', 'P00999'
POW, WAM, NAR, HAU = 'P02465', 'P02467', 'P02468', 'P02463'
FR_CHAIN = 'P00339;P00949;P00972;P01001;P01008;P01033;P01115;P01157'
TAG = ('S3-G20-B2 (S365): ', 'S3-G20-B2（S365）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR = 'circa', 'exact', ''
REG = 'reg.north_america'
CLIO = 'cliopatria'

# ------------------------------------------------------------------ sources (2026-12-02)
S = dict(
    USW=('enwiki_united_states_g20b2', 'English Wikipedia, "List of presidents of the United States", "President of the Continental Congress", '
         '"United States", "Continental Congress", "Articles of Confederation", "Constitution of the United States", "Demographics of the United '
         'States", "Flag of the United States" and the event articles named in the script (built-in browser, through the API, S365)',
         'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States',
         'The presidents with day dates (Washington "April 30, 1789–March 4, 1797"; Harrison "March 4, 1841–April 4, 1841"; Taylor "March 4, 1849–'
         'July 9, 1850"; Garfield to "September 19, 1881"; Harding to "August 2, 1923"; F. D. Roosevelt to "April 12, 1945"; Kennedy to "November 22, '
         '1963"; Nixon to "August 9, 1974"; Trump "January 20, 2025–Incumbent"); the presidents of the Continental Congress (Hancock "May 24, 1775–'
         'October 29, 1777"; Laurens "November 1, 1777–December 9, 1778"; Huntington "September 28, 1779–July 10, 1781"; Mifflin "November 3, 1783–'
         'June 3, 1784"; Lee "November 30, 1784–November 4, 1785"; Hancock "November 23, 1785–June 5, 1786"; Gorham "June 6, 1786–February 2, '
         '1787"; Griffin "January 22, 1788–November 2, 1788"); the flags of 13 to 50 stars with their years.'),
    WSU=('worldstatesmen_united_states_g20b2', 'WorldStatesmen, "United States of America" (United_States.html: the chronology, the presidents of '
         'the Congress and of the United States, the Confederate States, the California and West Florida republics and the Republic of Texas), '
         'read 2026-12-02 (S365)', 'https://www.worldstatesmen.org/United_States.html',
         '"4 Jul 1776 The British colonies represented in the Continental Congress (s.a.) are proclaimed \'free and independent states\'"; "1 Mar 1781 '
         'United States of America (the \'Articles of Confederation and Perpetual Union\' effective"; "4 Mar 1789 U.S. Constitution effective"; '
         '"Presidents of the United States in Congress Assembled 2 Mar 1781"; "3 Nov 1783 - 31 Oct 1784 Thomas Mifflin"; "3 Nov 1783 - 13 Dec 1783 '
         'Daniel Carroll (acting for Mifflin)"; "23 Nov 1785 - 12 May 1786 David Ramsay (acting for Hancock)"; "15 May 1786 - 5 Nov 1786 Nathaniel '
         'Gorham (acting for Hancock to 5 Jun 1786)"; "22 Jan 1788 - 2 Mar 1789 Cyrus Griffin"; the presidents with day dates and parties to "20 Jan '
         '2025 - Donald John Trump (2nd time)"; "Ethnic groups: White 61.6%, Black 12.4% ... (2020)"; "Religions: Protestant 45.6% ... Roman '
         'Catholic 21.8%"; the capitals (Philadelphia 1774–1776, 1778–1783, 1790–1800; New York City 1785–1790; Trenton 1784; Annapolis 1783–1784; '
         'Princeton 1783; Baltimore 1776–1777; York 1777–1778; Lancaster 1777); the Confederacy ("8 Feb 1861 Confederate States of America founded"; '
         '"18 Feb 1861 - 10 May 1865 Jefferson Davis"); Texas ("2 Mar 1836 Independence"; "29 Dec 1845 Texas admitted to the U.S."; "17 Mar 1836 - '
         '22 Oct 1836 David Gouverneur Burnet"; "9 Dec 1844 - 19 Feb 1846 Anson Jones"; "Population: 135,000 (1845) 38,470 (1836)"; "Ethnic groups: '
         'Anglo-Texan 57%, emigrant Indian 15%, local Indian 12%, black 9%, Tejanos 7% (1836 est.)"; the flags "10 Dec 1836 - 25 Jan 1839" and '
         '"Adopted 25 Jan 1839"; the capitals).'),
    USX=('united_states_independent_g20b2', 'United States independent sources (2026-12-02): the U.S. Census Bureau decennial counts 1790–2020 '
         '(through the enwiki demographic tables, checked against census.gov); AP reporting on the midterm elections of 3 November 2026 (Trump in '
         'office for "the final two years" of his term); the State of Franklin in the Tennessee Encyclopedia and the North Carolina History '
         'encyclopedia ("County courts created under the authority of the new state clashed ... with those that continued to function under North '
         'Carolina authority"); the New England Historical Society and the Pittsburg (N.H.) historical marker on Indian Stream ("about 300", "a '
         'constitution, a bicameral legislature, courts, laws and a militia"; the Coös sheriff "came to collect debts in August 1834")',
         'https://www.census.gov/',
         'AP, 4 November 2026: "The results give Democrats control of the House and Senate for the final two years of Trump\'s term"; North '
         'Carolina History: "County courts created under the authority of the new state clashed—sometimes violently—with those that continued to '
         'function under North Carolina authority"; New England Historical Society: "the sheriff of Coos County, New Hampshire, came to collect '
         'debts in August 1834. Repeatedly rebuffed ... The next day Indian Stream agreed to be annexed by New Hampshire."'),
    VTW=('enwiki_vermont_g20b2', 'English Wikipedia, "Vermont Republic", "List of governors of Vermont" (built-in browser, through the API, S365)',
         'https://en.wikipedia.org/wiki/Vermont_Republic',
         '"a de facto, unrecognized independent state in New England that existed from January 15, 1777, to March 4, 1791"; Chittenden "March 13, '
         '1778–October 13, 1789"; Robinson "October 13, 1789–October 20, 1790"; Chittenden "October 20, 1790–March 4, 1791 (became state governor)".'),
    WSV=('worldstatesmen_vermont_g20b2', 'WorldStatesmen, "Vermont State Government 1777–1791" (US_Vermont.html), read 2026-12-02 (S365)',
         'https://www.worldstatesmen.org/US_Vermont.html',
         '"17 Jan 1777 State of New Connecticut"; "4 Jun 1777 State of Vermont"; "4 Mar 1791 Vermont is admitted to the United States"; "President '
         'of the Council of Safety c.11 Jul 1777-12 Mar 1778 Thomas Chittenden"; governors "13 Mar 1778 - 9 Oct 1789 Thomas Chittenden", "13 Oct '
         '1789 - 14 Oct 1790 Moses Robinson", "20 Oct 1790 - 25 Aug 1797 Thomas Chittenden"; "Capitals: Windsor, Bennington and Manchester '
         '(1777-1791)"; "Population: 10,000 (1770) 47,620 (1780 est.) ... 85,425 (1791 U.S. census)"; "did not formally adopt a flag until 1804".'),
    TXW=('enwiki_texas_csa_g20b2', 'English Wikipedia, "Republic of Texas", "President of the Republic of Texas", "Confederate States of '
         'America", "President of the Confederate States of America", "Flag of Texas", "Flags of the Confederate States of America" (built-in browser, '
         'through the API, S365)', 'https://en.wikipedia.org/wiki/Republic_of_Texas',
         'Texas "a short-lived sovereign country in North America from March 2, 1836, to February 19, 1846"; Burnet "Interim" "March 17, 1836" to '
         '"October 22, 1836"; Jones "December 9, 1844" (left office "December 19, 1846" in the table, against February 19, 1846 in the article); the '
         'Confederacy "formed on February 8, 1861"; Davis "president of the provisional government" from "February 18, 1861", of the permanent '
         'government from "February 22, 1862"; "The Confederate States cabinet declared the Confederacy dissolved May 5, 1865".'),
    CAW=('enwiki_canada_g20b2', 'English Wikipedia, "Canada", "List of governors general of Canada", "List of prime ministers of Canada", '
         '"Canadian Red Ensign", "Flag of Canada", "Newfoundland Colony", "Dominion of Newfoundland", "Newfoundland Commission of Government", '
         '"Colony of Vancouver Island", "Colony of British Columbia (1858–1866)", "Colony of British Columbia (1866–1871)", "Saint Pierre and '
         'Miquelon", "Red River Rebellion" (built-in browser, through the API, S365)', 'https://en.wikipedia.org/wiki/List_of_governors_general_of_Canada',
         'The governors general with day dates (Bessborough "4 April 1931 – 2 November 1935" ... Simon "26 July 2021 – 8 June 2026", Arbour "8 June '
         '2026 – Incumbent"); the prime ministers (Bennett "7 August 1930–23 October 1935" ... Trudeau "4 November 2015–14 March 2025", Carney "14 '
         'March 2025–incumbent"); Newfoundland "made a Crown colony in 1824 and a dominion in 1907", the Commission of Government "dissolved when the '
         'dominion became the tenth province of Canada on March 31, 1949".'),
    WSC=('worldstatesmen_canada_g20b2', 'WorldStatesmen, "Canada" (Canada.html: the chronology, the governors general, administrators and '
         'deputies, the prime ministers), read 2026-12-02 (S365)', 'https://www.worldstatesmen.org/Canada.html',
         '"11 Dec 1931 Statute of Westminster grants full sovereignty to the British dominions"; "1 Apr 1949 Newfoundland accedes to Canada"; "17 '
         'Apr 1982 Constitution Act, 1982"; "29 Sep 1935 - 2 Nov 1935 Sir Lyman Poore Duff (1st time) (acting for Earl of Bessborough)"; "11 Feb 1940 '
         '- 21 Jun 1940 Sir Lyman Poore Duff (2nd time) (administrator)"; "28 Jan 1952 - 28 Feb 1952 Thibodeau Rinfret (administrator)"; "5 Mar 1967 '
         '- 17 Apr 1967 Robert Taschereau (administrator)"; "2 Jul 1974 - 9 Dec 1974 Bora Laskin (administrator) (acting for Léger)"; "23 Jan 2021 - '
         '26 Jul 2021 Richard Wagner (administrator)"; "8 Jun 2026 - Louise Arbour"; "14 Mar 2025 - Mark Joseph Carney"; the flags "26 Jan 1924 - 8 '
         'Oct 1957", "8 Oct 1957 - 15 Feb 1965", "Adopted 15 Feb 1965"; "Religions: Christian 53.3% (includes Roman Catholic 29.9%) ... none/no '
         'religion 34.6% (2021)".'),
    CAX=('canada_independent_g20b2', 'Canada independent sources (2026-12-02): the Canada Gazette, Part I, Extra vol. 160 no. 5 (8 June 2026: '
         'Arbour\'s proclamation and commission); the Prime Minister\'s Office (pm.gc.ca, news releases of 5 May and November 2026); Statistics '
         'Canada census counts 1931–2021 and the origins and religion tables (through the enwiki demographic articles)',
         'https://gazette.gc.ca/rp-pr/p1/2026/2026-06-08-x5/html/extra5-eng.html',
         'Canada Gazette: "PROCLAMATION by Her Excellency the Right Honourable LOUISE ARBOUR announcing the assumption of the powers and functions of '
         'Governor General and Commander-in-Chief of Canada. Dated June 8, 2026"; pm.gc.ca: "Prime Minister Carney meets with President of the '
         'United States Donald J. Trump" (18 November 2026).'),
    TSW=('enwiki_settler_governments_g20b2', 'English Wikipedia, "Watauga Association", "State of Franklin", "Provisional Government of Oregon", '
         '"Republic of Indian Stream", "Oregon Country", "Thirteen Colonies", "Colony of Virginia", "Plymouth Colony", "Massachusetts Bay Colony", '
         '"Colony of Rhode Island and Providence Plantations" (built-in browser, through the API, S365)', 'https://en.wikipedia.org/wiki/State_of_Franklin',
         'Watauga: "no evidence that the Watauga Association ever claimed to be outside the sovereign territory of the British Crown"; Franklin: '
         '"founded with the intent of becoming the 14th state", "ruled as a \'parallel government\' running alongside ... a re-established North '
         'Carolina bureaucracy"; Oregon: the Organic Laws "until such time as the United States of America extend their jurisdiction over us"; '
         'Indian Stream: "to exercise all the powers of a free, sovereign and independent state, so far as it relates to our own internal government '
         'till such time as we can ascertain to what government we properly belong".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
SRC = {USA: X2(W, USW, WSU, USX), VER: X2(W, VTW, WSV), TEX: X2(W, TXW, WSU), CSA: X2(W, TXW, WSU), CAN: X2(W, CAW, WSC, CAX)}

# ------------------------------------------------------------------ vocabulary terms (Wikidata requests)
d.add_term('titles', source=W, id='title.president_of_the_continental_congress', en='President of the Continental Congress', zh='大陆会议主席',
           note_en='The presiding officer of the Second Continental Congress and, from 1 March 1781, of the Congress of the Confederation ("President of '
           'the United States in Congress Assembled"), elected by the delegates for about a year', note_zh='第二届大陆会议及1781年3月1日起邦联国会（“合众国国会主席”）'
           '之主持人，由代表选出，任期约一年', gender='n')
d.add_term('titles', source=W, id='title.president_of_the_council_of_safety', en='President of the Council of Safety', zh='安全委员会主席',
           note_en='Head of a revolutionary council of safety that governed between conventions (Vermont 1777–1778)', note_zh='于议会休会期间执政之革命安全委员会首脑'
           '（佛蒙特，1777—1778年）', gender='n')
for tid, en, zh, nen, nzh, req in [
        ('eth.white_american', 'White Americans (United States census)', '白人（美国人口普查）', 'Census category "White": prevalence rows only, with the '
         'census as source (S70 D9)', '人口普查类别“白人”：仅用于比例条目，以人口普查为据（S70 D9）', 'White Americans'),
        ('eth.african_american', 'African Americans', '非洲裔美国人', 'Americans of African descent (census category "Black or African American"), '
         'enslaved until 1865', '非洲后裔之美国人（人口普查类别“黑人或非洲裔美国人”），1865年前受奴役', 'African Americans'),
        ('eth.english_canadian', 'English Canadians (British origin)', '英裔加拿大人（不列颠裔）', 'Canadians of British Isles origin in the census '
         'origin tables (English, Scottish, Irish and Welsh)', '人口普查族裔表中之不列颠群岛裔加拿大人（英格兰、苏格兰、爱尔兰与威尔士裔）', 'English Canadians'),
        ('eth.french_canadian', 'French Canadians', '法裔加拿大人', 'Canadians of French origin, above all the descendants of the settlers of New '
         'France', '法国裔加拿大人，主要为新法兰西移民之后裔', 'French Canadians')]:
    d.add_term('ethnic_groups', source=W, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, level='people')
    d.request_wikidata('ethnic_groups', tid, req)
for pid_, en, zh, cc, req in [('place.philadelphia', 'Philadelphia', '费城', 'USA', 'Philadelphia'),
                              ('place.new_york_city', 'New York City', '纽约市', 'USA', 'New York City'),
                              ('place.bennington', 'Bennington', '本宁顿', 'USA', 'Bennington, Vermont'),
                              ('place.houston', 'Houston', '休斯敦', 'USA', 'Houston'),
                              ('place.washington_on_the_brazos', 'Washington-on-the-Brazos', '布拉索斯河畔华盛顿', 'USA', 'Washington-on-the-Brazos, Texas'),
                              ('place.montgomery', 'Montgomery', '蒙哥马利', 'USA', 'Montgomery, Alabama')]:
    d.add_term('places', source=W, id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country=cc)
    d.request_wikidata('places', pid_, req)
for pid_, req in [('place.windsor', 'Windsor, Vermont'), ('place.austin', 'Austin, Texas'), ('place.richmond', 'Richmond, Virginia')]:
    d.request_wikidata('places', pid_, req)
d.add_term('countries', source=W, id='SPM', en='Saint Pierre and Miquelon', zh='圣皮埃尔和密克隆', parent='', is_current='true',
           note_en='French overseas collectivity (ISO 3166 SPM)', note_zh='法国海外集体（ISO 3166 SPM）')


def P(s, e, en, zh, nen, nzh, short=None, long=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if long:
        nen, nzh = f'Long phase: {long[0]} ({n} years). ' + nen, f'长阶段：{long[1]}（{n}年）。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. spans and re-phasing (D1, D3–D6)
PH = {}
# --- the United States (D1 a)
d.set_polity(USA, source=SRC[USA], enwiki='United States', wikidata='Q30')
d.set_span(USA, 1, start_precision=XA, certainty=CT, source=SRC[USA],
    note_en=TAG[0] + 'Independence declared on 4 July 1776 by the Second Continental Congress, which governed the colonies, raised the Continental '
    'Army and conducted the war (S51: a declaration by a body that already governs starts the polity); "United States" replaced "United Colonies" '
    'in its commissions (9 September 1776); recognised by Britain in the Treaty of Paris (3 September 1783). Nominal start: 1775 (the Second '
    'Continental Congress from 10 May 1775, governing in the King\'s name, X1598). One republic (v1.9) through the Articles of Confederation (in '
    'force 1 March 1781) and the Constitution (in force 4 March 1789; Washington inaugurated 30 April 1789); the states are members under X1599 '
    'and federal units after 1789 (X1600). The Confederate States (1861–1865, P01020) are a separate polity; the Union government kept its '
    'capital, congress and armies throughout the Civil War, so no gap. Colonies and occupied lands abroad are administrations (A0902, A0904, '
    'A0909, A0911, A0916, A0917 and the G01–G19 rows). The phases follow the government type and the conventional periods (Ph4; D1 a).',
    note_zh=TAG[1] + '1776年7月4日由第二届大陆会议宣布独立，该会议已治理各殖民地、组建大陆军并主持战争（S51：已执政之机构宣布独立即为政权之始）；“合众国”于其委任状中取代'
    '“联合殖民地”（1776年9月9日）；1783年9月3日《巴黎和约》获英国承认。名义起始：1775年（1775年5月10日起之第二届大陆会议，以国王名义治理，X1598）。历《邦联条例》（1781年3月1日'
    '生效）与宪法（1789年3月4日生效；华盛顿1789年4月30日就职）仍为同一共和国（v1.9）；各州依X1599为成员，1789年后为联邦单位（X1600）。美利坚联盟国（1861—1865年，P01020）另立；'
    '内战期间联邦政府始终保有首都、国会与军队，故无中断。海外殖民地与占领地为行政区（A0902、A0904、A0909、A0911、A0916、A0917及G01—G19各条）。阶段依政体与通行分期划分'
    '（Ph4；D1 a）。')
EVT = {}   # phase-boundary events are added in section 8 and linked there
PH[USA] = d.rephase(USA, [
    P(1776, 1781, 'The Continental Congress', '大陆会议',
      'From the Declaration of Independence (1776): the Second Continental Congress as the provisional government of the thirteen states, the '
      'Continental Army under Washington, Saratoga (1777) and the French alliance (1778), until the Articles of Confederation came into force (1 '
      'March 1781).', '自《独立宣言》（1776年）起：第二届大陆会议为十三州之临时政府，华盛顿统率之大陆军，萨拉托加（1777年）与法美同盟（1778年），至《邦联条例》生效'
      '（1781年3月1日）止。', short=('the provisional government of the Congress (Ph2a)', '大陆会议之临时政府（Ph2a）')),
    P(1781, 1789, 'The Confederation period', '邦联时期',
      'From the Articles of Confederation (1781): the Congress of the Confederation as the government of the union, Yorktown (1781), the Treaty of '
      'Paris (1783), the Land Ordinance and the Northwest Ordinance (1785, 1787), Shays\' Rebellion and the Philadelphia Convention, until the '
      'Constitution came into force (1789).', '自《邦联条例》（1781年）起：邦联国会为联盟之政府，约克镇（1781年），《巴黎和约》（1783年），《土地法令》与《西北法令》'
      '（1785、1787年），谢斯起义与费城制宪会议，至宪法生效（1789年）止。', short=('the Congress of the Confederation (Ph2a)', '邦联国会（Ph2a）')),
    P(1789, 1803, 'The early federal republic', '早期联邦共和国',
      'From the Constitution (1789): Washington\'s and Adams\'s administrations, the Bill of Rights (1791), Hamilton\'s funding and the First Bank, '
      'the first parties, the Quasi-War and the election of 1800, until the Louisiana Purchase (1803).', '自宪法（1789年）起：华盛顿与亚当斯政府，《权利法案》'
      '（1791年），汉密尔顿之公债与第一银行，最早之政党，准战争与1800年选举，至路易斯安那购地（1803年）止。'),
    P(1803, 1848, 'Expansion and Jacksonian democracy', '扩张与杰克逊民主',
      'From the Louisiana Purchase (1803): the War of 1812, Florida (1819–1821), the market revolution and the canals, Jacksonian democracy and '
      'Indian removal, the annexation of Texas and Oregon and the Mexican–American War, until the Treaty of Guadalupe Hidalgo (1848).',
      '自路易斯安那购地（1803年）起：1812年战争，佛罗里达（1819—1821年），市场革命与运河，杰克逊民主与印第安人迁移，兼并得克萨斯与俄勒冈及美墨战争，至《瓜达卢佩—伊达尔戈条约》'
      '（1848年）止。'),
    P(1848, 1861, 'The sectional crisis', '南北地域危机',
      'From the Mexican Cession (1848): the California gold rush, the Compromise of 1850, Kansas–Nebraska and the Dred Scott decision, Lincoln\'s '
      'election and secession, until the Civil War began at Fort Sumter (April 1861).', '自墨西哥割地（1848年）起：加利福尼亚淘金热，1850年妥协，堪萨斯—内布拉斯加'
      '法与德雷德·斯科特案，林肯当选与南方脱离，至萨姆特堡之战揭开内战（1861年4月）止。'),
    P(1861, 1865, 'The Civil War', '南北战争',
      'From Fort Sumter (1861): the war with the Confederate States, emancipation (1863), conscription and the national banks, Gettysburg and '
      'Vicksburg, Lincoln\'s re-election, until the surrender of the Confederate armies (April–May 1865).', '自萨姆特堡（1861年）起：与美利坚联盟国之战争，'
      '解放黑奴（1863年），征兵与国民银行，葛底斯堡与维克斯堡，林肯连任，至联盟国军队投降（1865年4—5月）止。',
      short=('a civil war that suspended normal government in eleven states (Ph3)', '内战使十一州之正常治理中止（Ph3）')),
    P(1865, 1877, 'Reconstruction', '重建时期',
      'From the end of the Civil War (1865): the Thirteenth to Fifteenth Amendments, military reconstruction of the South, Johnson\'s impeachment, '
      'the purchase of Alaska (1867) and the transcontinental railroad (1869), until the Compromise of 1877.', '自内战结束（1865年）起：第十三至十五修正案，'
      '南方军事重建，约翰逊遭弹劾，购买阿拉斯加（1867年）与横贯大陆铁路（1869年），至1877年妥协止。'),
    P(1877, 1898, 'The Gilded Age', '镀金时代',
      'From the Compromise of 1877: industrialisation, the railways and the corporations, mass immigration, the end of the Plains wars and Jim Crow '
      'in the South, until the Spanish–American War (1898).', '自1877年妥协起：工业化，铁路与大公司，大规模移民，平原战争结束与南方吉姆·克劳法，至美西战争（1898年）止。'),
    P(1898, 1933, 'Overseas empire and the Progressive Era', '海外帝国与进步时代',
      'From the Spanish–American War (1898): Hawaii, the Philippines and Puerto Rico, the Panama Canal, the Progressive reforms and the Federal '
      'Reserve, the First World War, the 1920s and the crash of 1929, until Roosevelt took office (March 1933).', '自美西战争（1898年）起：夏威夷、菲律宾'
      '与波多黎各，巴拿马运河，进步主义改革与联邦储备体系，第一次世界大战，1920年代与1929年股灾，至罗斯福就职（1933年3月）止。'),
    P(1933, 1945, 'New Deal and Second World War', '新政与第二次世界大战',
      'From the New Deal (1933): the relief and recovery programmes and Social Security, Pearl Harbor (1941), the war in Europe and the Pacific, '
      'the Manhattan Project and Bretton Woods, until the surrender of Japan (1945).', '自新政（1933年）起：救济与复兴计划及社会保障，珍珠港（1941年），欧洲与太平洋'
      '之战争，曼哈顿计划与布雷顿森林体系，至日本投降（1945年）止。'),
    P(1945, 1991, 'The Cold War', '冷战',
      'From the surrender of Japan (1945): the Marshall Plan and NATO, the Korean and Vietnam wars, the civil rights movement, the Moon landings, '
      'détente and the Reagan years, until the dissolution of the Soviet Union (1991).', '自日本投降（1945年）起：马歇尔计划与北约，朝鲜与越南战争，民权运动，'
      '登月，缓和与里根时代，至苏联解体（1991年）止。'),
    P(1991, '', 'After the Cold War', '冷战之后',
      'From the dissolution of the Soviet Union (1991): the sole superpower, the internet economy, the September 11 attacks and the wars in '
      'Afghanistan and Iraq, the financial crisis of 2008, and the presidencies to Trump\'s second term.', '自苏联解体（1991年）起：唯一超级大国，互联网经济，'
      '九一一袭击与阿富汗、伊拉克战争，2008年金融危机，以及至特朗普第二任期之历届总统。')], source=SRC[USA])

# --- the Vermont Republic (D3 a)
d.set_polity(VER, source=SRC[VER], enwiki='Vermont Republic', wikidata='Q1649602')
d.set_span(VER, 1, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[VER],
    note_en=TAG[0] + 'Independence declared by the convention at Westminster on 15 January 1777 (WorldStatesmen 17 January) as New Connecticut, from '
    'New York\'s jurisdiction over the New Hampshire Grants and from Britain; named Vermont on 4 June 1777, with the constitution of 8 July 1777 '
    'that forbade adult slavery. Governed by the Council of Safety (July 1777 – March 1778) and from 13 March 1778 by Governor Chittenden with an '
    'elected assembly; unrecognised but de facto independent, with its own militia, currency and diplomacy (the Haldimand negotiations with '
    'Britain, 1780–1783); Congress refused it a seat. Ends on 4 March 1791, when it was admitted to the United States as the fourteenth state '
    'after New York gave up its claim (1790).',
    note_zh=TAG[1] + '1777年1月15日（WorldStatesmen作1月17日）由威斯敏斯特大会以“新康涅狄格”之名宣布脱离纽约对新罕布什尔授地之管辖及英国而独立；1777年6月4日改称佛蒙特，'
    '1777年7月8日宪法禁止成年奴隶制。由安全委员会治理（1777年7月—1778年3月），1778年3月13日起由奇滕登州长与民选议会治理；未获承认但事实独立，自有民兵、货币与外交（1780—1783年'
    '与英国之霍尔迪曼德谈判）；大陆会议拒绝其席位。1791年3月4日终：纽约放弃主张（1790年）后，作为第十四州加入美国。')
PH[VER] = d.rephase(VER, [
    P(1777, 1778, 'The Council of Safety', '安全委员会',
      'From the declaration of independence (January 1777): the constitution of July 1777, Ticonderoga\'s fall and the Battle of Bennington (16 '
      'August 1777), with the Council of Safety under Chittenden governing, until the first elected governor and assembly met (March 1778) (D3 a).',
      '自宣布独立（1777年1月）起：1777年7月宪法，提康德罗加失守与本宁顿之战（1777年8月16日），由奇滕登领导之安全委员会执政，至首任民选州长与议会就职（1778年3月）止（D3 a）。',
      short=('the provisional Council of Safety (Ph2a)', '临时安全委员会（Ph2a）')),
    P(1778, 1791, 'Chittenden\'s republic', '奇滕登之共和国',
      'From the first elected government (1778): Chittenden\'s governorship, the eastern and western unions, the Haldimand negotiations with '
      'Britain and the Vermont coppers, until admission to the Union (4 March 1791).', '自首届民选政府（1778年）起：奇滕登任州长，东西两次联合，与英国之'
      '霍尔迪曼德谈判及佛蒙特铜币，至加入联邦（1791年3月4日）止。')], source=SRC[VER])

# --- the Republic of Texas (D4 a)
d.set_polity(TEX, source=SRC[TEX], enwiki='Republic of Texas', wikidata='Q170588')
d.set_span(TEX, 1, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[TEX],
    note_en=TAG[0] + 'Independence declared on 2 March 1836 by the convention at Washington-on-the-Brazos, which adopted a constitution and named '
    'Burnet interim president (17 March 1836); won at San Jacinto (21 April 1836) and the Treaties of Velasco, which Mexico never ratified; '
    'recognised by the United States (1837), France (1839), the Netherlands and Britain (1840). Nominal start: 1835 (the Consultation\'s '
    'provisional government of 15 November 1835, which still professed the Mexican constitution of 1824). Mexico held the Rio Grande and the '
    'Comanche held the plains, so the claimed land was larger than the governed (§7b). Ends 1846: admitted to the United States as a state on 29 '
    'December 1845, with the government handed over on 19 February 1846.',
    note_zh=TAG[1] + '1836年3月2日由布拉索斯河畔华盛顿大会宣布独立，该大会通过宪法并任命伯内特为临时总统（1836年3月17日）；圣哈辛托之役（1836年4月21日）获胜，订立墨西哥始终未批准之'
    '《贝拉斯科条约》；获美国（1837年）、法国（1839年）、荷兰与英国（1840年）承认。名义起始：1835年（1835年11月15日协商会议所设之临时政府，仍奉墨西哥1824年宪法）。墨西哥据有格兰德河'
    '一带，科曼奇人据有平原，故所主张之土地大于实际治理者（§7b）。1846年终：1845年12月29日作为州加入美国，1846年2月19日移交政权。')
PH[TEX] = d.rephase(TEX, [
    P(1836, 1846, 'The Republic of Texas', '得克萨斯共和国',
      'One phase (D4 a): from the declaration of independence (1836): the war of independence and San Jacinto, Houston\'s and Lamar\'s presidencies, '
      'the Santa Fe and Mier expeditions, the Mexican raids of 1842 and the debts, until annexation by the United States (1845–1846).',
      '单一阶段（D4 a）：自宣布独立（1836年）起：独立战争与圣哈辛托，休斯顿与拉马尔之总统任期，圣菲与米尔远征，1842年墨西哥之袭击与债务，至被美国兼并（1845—1846年）止。')],
    source=SRC[TEX])

# --- the Confederate States (D5 a)
d.set_polity(CSA, source=SRC[CSA], enwiki='Confederate States of America', wikidata='Q81931')
d.set_span(CSA, 1, start_precision=XA, end_precision=XA, certainty=CT, source=SRC[CSA],
    note_en=TAG[0] + 'Formed on 8 February 1861 by the Provisional Constitution adopted at Montgomery by South Carolina, Mississippi, Florida, '
    'Alabama, Georgia and Louisiana, joined by Texas (March) and after Fort Sumter by Virginia, Arkansas, Tennessee and North Carolina; Davis '
    'provisional president from 18 February 1861 and president under the permanent constitution from 22 February 1862. It held a large territory '
    'with its own government, army and revenue for four years (I1, I3), though no foreign state recognised it; its states are members (X1599). '
    'Ends 1865: Lee\'s surrender at Appomattox (9 April), the cabinet\'s dissolution (5 May) and the capture of Davis (10 May 1865); the land '
    'returned to the United States.',
    note_zh=TAG[1] + '1861年2月8日由南卡罗来纳、密西西比、佛罗里达、亚拉巴马、佐治亚与路易斯安那于蒙哥马利通过《临时宪法》而成立，得克萨斯（3月）及萨姆特堡之后弗吉尼亚、阿肯色、'
    '田纳西与北卡罗来纳相继加入；戴维斯1861年2月18日起任临时总统，1862年2月22日起依永久宪法任总统。以自有政府、军队与税收据有广大领土四年（I1、I3），虽无外国承认；其各州为'
    '成员（X1599）。1865年终：李于阿波马托克斯投降（4月9日），内阁解散（5月5日），戴维斯被俘（1865年5月10日）；其土地归还美国。')
PH[CSA] = d.rephase(CSA, [
    P(1861, 1865, 'The Confederate States', '美利坚联盟国',
      'One phase (D5 a): from the Montgomery convention (1861): the provisional and permanent governments, Lee\'s victories in Virginia, the '
      'blockade, Gettysburg and Vicksburg (1863), Sherman\'s march, until the surrender of the armies and the capture of Davis (1865).',
      '单一阶段（D5 a）：自蒙哥马利大会（1861年）起：临时与永久政府，李在弗吉尼亚之胜利，封锁，葛底斯堡与维克斯堡（1863年），谢尔曼进军，至各军投降与戴维斯被俘（1865年）止。',
      short=('the whole polity, four years of war (Ph5)', '政权全程，四年战争（Ph5）'))], source=SRC[CSA])

# --- Canada (D6 a)
d.set_polity(CAN, source=SRC[CAN], enwiki='Canada', wikidata='Q16')
d.set_span(CAN, 1, start_precision=XA, certainty=CT, source=SRC[CAN],
    note_en=TAG[0] + 'Canada from the Statute of Westminster (in force 11 December 1931), which ended the imperial Parliament\'s power to legislate '
    'for it and confirmed its equal status in external affairs (I2 v1.22 T1, S62). Nominal start: 1867 (Dominion formed by the British North '
    'America Act, 1 July 1867; self-governing, but Britain conducted its foreign relations and declared war for it in 1914; A0934). Steps before '
    '1931: own signature at Versailles (1919), refusal of the Chanak call (1922), the Halibut Treaty signed alone (1923), the Balfour Declaration '
    '(1926) and its own legation in Washington (1927). A Commonwealth realm (U0039) sharing the monarch with the United Kingdom. Newfoundland '
    'joined on 31 March 1949 (A0936); the right of appeal to the Judicial Committee of the Privy Council ended in 1949; the constitution was '
    'patriated by the Constitution Act, 1982 (17 April 1982). Governor General Louise Arbour from 8 June 2026; Prime Minister Mark Carney from 14 '
    'March 2025.',
    note_zh=TAG[1] + '加拿大，自《威斯敏斯特法》生效（1931年12月11日）起：该法终止帝国议会为其立法之权，确认其对外事务之平等地位（I2 v1.22 T1，S62）。名义起始：1867年（1867年7月1日依'
    '《英属北美法》成立自治领；内政自治，但外交由英国主持，1914年由英国代为宣战；A0934）。1931年前之步骤：自行签署凡尔赛和约（1919年）、拒绝查纳克之召（1922年）、单独签订《比目鱼条约》'
    '（1923年）、《贝尔福宣言》（1926年）及自设驻华盛顿使馆（1927年）。为与英国共戴君主之英联邦王国（U0039）。纽芬兰于1949年3月31日加入（A0936）；1949年废止向枢密院司法委员会上诉之权；'
    '依《1982年宪法法》（1982年4月17日）宪法本土化。2026年6月8日起路易丝·阿尔布尔任总督；2025年3月14日起马克·卡尼任总理。')
PH[CAN] = d.rephase(CAN, [
    P(1931, 1949, 'From Westminster to Newfoundland\'s union', '自威斯敏斯特法至纽芬兰加入',
      'From the Statute of Westminster (1931): the Depression and Bennett\'s New Deal, Mackenzie King\'s governments, the Second World War, the '
      'Citizenship Act (1947), until Newfoundland joined and the appeals to the Privy Council ended (1949).', '自《威斯敏斯特法》（1931年）起：大萧条与本内特之'
      '新政，麦肯齐·金政府，第二次世界大战，《公民法》（1947年），至纽芬兰加入与废止向枢密院上诉（1949年）止。'),
    P(1949, 1982, 'The postwar dominion to patriation', '战后至宪法本土化',
      'From Newfoundland\'s union and NATO (1949): postwar growth, the St. Lawrence Seaway, the Maple Leaf flag (1965), Medicare and the Quiet '
      'Revolution, the October Crisis (1970) and the referendum of 1980, until the Constitution Act, 1982.', '自纽芬兰加入与北约（1949年）起：战后增长，'
      '圣劳伦斯航道，枫叶旗（1965年），全民医保与平静革命，十月危机（1970年）与1980年公投，至《1982年宪法法》止。'),
    P(1982, '', 'Under the Constitution Act, 1982', '《1982年宪法法》之下',
      'From patriation and the Charter of Rights and Freedoms (1982): Meech Lake and Charlottetown, free trade and NAFTA, the Quebec referendum of '
      '1995, Nunavut (1999), and the governments to Carney\'s.', '自宪法本土化与《权利与自由宪章》（1982年）起：米奇湖与夏洛特敦协议，自由贸易与北美自贸协定，'
      '1995年魁北克公投，努纳武特（1999年），以及至卡尼之历届政府。')], source=SRC[CAN])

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
PRES, PCC, GOV, PCS = 'title.president', 'title.president_of_the_continental_congress', 'title.governor_zhouzhang', 'title.president_of_the_council_of_safety'
KG, QN, GG, PM = 'title.king', 'title.queen', 'title.governor_general_zongdu', 'title.prime_minister'
LAB = {PRES: ('President', '总统'), PCC: ('President of the Continental Congress', '大陆会议主席'), GOV: ('Governor', '州长'),
       PCS: ('President of the Council of Safety', '安全委员会主席'), KG: ('King', '国王'), QN: ('Queen', '女王'), GG: ('Governor General', '总督'),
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
def dele(pid_, rid, why):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=why, source=SRC[pid_])
    N_DEL += 1
U1, U1Z = 'under a month, not entered (A.3)', '不足一个月，不录（A.3）'

# --- the United States: the presidents of Congress (D2 a), against WorldStatesmen
for rid, s, e, cert, dr, xen, xzh in [
        ('R016549', 1776, 1777, CT, '4 July 1776 – 29 October 1777', 'president from 24 May 1775 (the span starts in 1776); signed the Declaration '
         'first; Charles Thomson acting 29 October – 1 November 1777, ' + U1, '自1775年5月24日起任主席（政权自1776年起）；首签《独立宣言》；查尔斯·汤姆森1777年10月29日—'
         '11月1日代理，' + U1Z),
        ('R016551', 1777, 1778, CT, '1 November 1777 – 9 December 1778', 'South Carolina', '南卡罗来纳'),
        ('R016552', 1778, 1779, CT, '10 December 1778 – 28 September 1779', 'New York; then minister to Spain', '纽约；其后任驻西班牙公使'),
        ('R016553', 1779, 1781, CT, '28 September 1779 – 10 July 1781', 'Connecticut; "President of the United States in Congress Assembled" from 2 '
         'March 1781 under the Articles (WorldStatesmen)', '康涅狄格；依《邦联条例》自1781年3月2日起称“合众国国会主席”（WorldStatesmen）'),
        ('R016554', 1781, 1781, CT, '10 July – 5 November 1781', 'Delaware (WorldStatesmen to 4 November)', '特拉华（WorldStatesmen作至11月4日）'),
        ('R016555', 1781, 1782, CT, '5 November 1781 – 4 November 1782', 'Maryland; the first elected for a full year under the Articles', '马里兰；'
         '依《邦联条例》首位任满一年者'),
        ('R016556', 1782, 1783, CT, '4 November 1782 – 3 November 1783', 'New Jersey; signed the proclamation of peace (1783)', '新泽西；签署和平宣告'
         '（1783年）'),
        ('R016557', 1783, 1784, PB, '3 November 1783 – 3 June 1784', 'Pennsylvania; received Washington\'s resignation (23 December 1783); Congress '
         'adjourned on 3 June 1784 and WorldStatesmen keeps him to 31 October 1784', '宾夕法尼亚；接受华盛顿辞职（1783年12月23日）；国会于1784年6月3日休会，'
         'WorldStatesmen记其任至1784年10月31日'),
        ('R016558', 1784, 1785, CT, '30 November 1784 – 4 November 1785', 'Virginia (WorldStatesmen to 6 November)', '弗吉尼亚（WorldStatesmen作至11月6日）'),
        ('R016559', 1785, 1786, PB, '23 November 1785 – 5 June 1786', 'elected but never attended for illness; Ramsay and Gorham presided in his '
         'stead; resigned', '当选但因病未曾到任；由拉姆齐与戈勒姆代为主持；辞职'),
        ('R016560', 1786, 1787, PB, '6 June 1786 – 2 February 1787', 'Massachusetts; acting for Hancock from 15 May 1786; WorldStatesmen ends him on '
         '5 November 1786, when the session closed without a quorum for the next', '马萨诸塞；1786年5月15日起代理汉考克；WorldStatesmen记其至1786年11月5日，'
         '即会期结束、下届未达法定人数之时'),
        ('R016561', 1787, 1787, CT, '2 February – 4 November 1787', 'Pennsylvania; the Northwest Ordinance; then governor of the Northwest Territory',
         '宾夕法尼亚；《西北法令》；其后任西北领地总督'),
        ('R016562', 1788, 1788, PB, '22 January – 2 November 1788', 'Virginia; the last president; WorldStatesmen keeps him to 2 March 1789, as '
         'Congress lacked a quorum after November 1788', '弗吉尼亚；末任主席；1788年11月后国会不足法定人数，WorldStatesmen记其任至1789年3月2日')]:
    chk(USA, rid, s, e, F, cert, PCC, dr, xen, xzh)
add(USA, 'Daniel Carroll', '丹尼尔·卡罗尔', 1783, 1783, T, PB, PCC, '3 November – 13 December 1783', 'presided for Mifflin until he arrived '
    '(WorldStatesmen only) (D2 a)', '米夫林到任前代为主持（仅见于WorldStatesmen）（D2 a）')
add(USA, 'David Ramsay', '戴维·拉姆齐', 1785, 1786, T, PB, PCC, '23 November 1785 – 12 May 1786', 'chairman for the absent Hancock (WorldStatesmen; '
    'enwiki names him in Hancock\'s entry) (D2 a)', '为缺席之汉考克任主持人（WorldStatesmen；英文维基于汉考克条目提及）（D2 a）')
dele(USA, 'R016550', 'Washington as Commander-in-Chief of the Continental Army (1776–1783) is not a ruler: the Congress appointed him, directed '
     'the war and received his resignation (A.3; D2 a; D2 b keeps him as an effective ruler)')
d.delete_term('titles', 'title.commander_in_chief_of_the_continental_army', reason='no longer used after R016550 was deleted (D2 a)', source=SRC[USA])
# --- the presidents (enwiki "List of presidents of the United States" against WorldStatesmen)
FD, DR, DM, WH, RP, NU = 'Federalist', 'Democratic-Republican', 'Democratic', 'Whig', 'Republican', 'National Union'
ZP = {'': '无党派', FD: '联邦党', DR: '民主共和党', DM: '民主党', WH: '辉格党', RP: '共和党', NU: '全国联合党'}
for rid, s, e, dr, party, xen, xzh in [
        ('R016563', 1789, 1797, '30 April 1789 – 4 March 1797', '', 'the first president, elected unanimously twice', '首任总统，两度全票当选'),
        ('R016564', 1797, 1801, '4 March 1797 – 4 March 1801', FD, '', ''),
        ('R016565', 1801, 1809, '4 March 1801 – 4 March 1809', DR, 'the Louisiana Purchase', '路易斯安那购地'),
        ('R016566', 1809, 1817, '4 March 1809 – 4 March 1817', DR, 'the War of 1812', '1812年战争'),
        ('R016567', 1817, 1825, '4 March 1817 – 4 March 1825', DR, '', ''),
        ('R016568', 1825, 1829, '4 March 1825 – 4 March 1829', DR, 'elected by the House of Representatives', '由众议院选出'),
        ('R016569', 1829, 1837, '4 March 1829 – 4 March 1837', DM, '', ''),
        ('R016570', 1837, 1841, '4 March 1837 – 4 March 1841', DM, '', ''),
        ('R016571', 1841, 1841, '4 March – 4 April 1841', WH, 'died in office', '卒于任上'),
        ('R016572', 1841, 1845, '4 April 1841 – 4 March 1845', WH, 'vice-president, succeeded on Harrison\'s death; expelled by the Whigs (1841)',
         '副总统，哈里森死后继任；遭辉格党开除（1841年）'),
        ('R016573', 1845, 1849, '4 March 1845 – 4 March 1849', DM, 'the Mexican–American War', '美墨战争'),
        ('R016574', 1849, 1850, '4 March 1849 – 9 July 1850', WH, 'sworn in on 5 March (WorldStatesmen\'s start); died in office', '3月5日宣誓就职'
         '（WorldStatesmen以此为始）；卒于任上'),
        ('R016575', 1850, 1853, '9 July 1850 – 4 March 1853', WH, 'vice-president, succeeded on Taylor\'s death', '副总统，泰勒死后继任'),
        ('R016576', 1853, 1857, '4 March 1853 – 4 March 1857', DM, '', ''),
        ('R016577', 1857, 1861, '4 March 1857 – 4 March 1861', DM, '', ''),
        ('R016578', 1861, 1865, '4 March 1861 – 15 April 1865', RP, 'National Union ticket in 1864; assassinated', '1864年以全国联合党名义竞选；遇刺身亡'),
        ('R016579', 1865, 1869, '15 April 1865 – 4 March 1869', NU, 'vice-president, succeeded on Lincoln\'s death; a Democrat; impeached and '
         'acquitted (1868)', '副总统，林肯死后继任；民主党人；遭弹劾获无罪（1868年）'),
        ('R016580', 1869, 1877, '4 March 1869 – 4 March 1877', RP, '', ''),
        ('R016581', 1877, 1881, '4 March 1877 – 4 March 1881', RP, 'by the Compromise of 1877', '经1877年妥协'),
        ('R016582', 1881, 1881, '4 March – 19 September 1881', RP, 'assassinated', '遇刺身亡'),
        ('R016583', 1881, 1885, '19 September 1881 – 4 March 1885', RP, 'vice-president, succeeded on Garfield\'s death', '副总统，加菲尔德死后继任'),
        ('R016584', 1885, 1889, '4 March 1885 – 4 March 1889', DM, 'first term', '第一任期'),
        ('R016585', 1889, 1893, '4 March 1889 – 4 March 1893', RP, '', ''),
        ('R016586', 1893, 1897, '4 March 1893 – 4 March 1897', DM, 'second term', '第二任期'),
        ('R016587', 1897, 1901, '4 March 1897 – 14 September 1901', RP, 'assassinated', '遇刺身亡'),
        ('R016588', 1901, 1909, '14 September 1901 – 4 March 1909', RP, 'vice-president, succeeded on McKinley\'s death', '副总统，麦金莱死后继任'),
        ('R016589', 1909, 1913, '4 March 1909 – 4 March 1913', RP, '', ''),
        ('R016590', 1913, 1921, '4 March 1913 – 4 March 1921', DM, 'the First World War', '第一次世界大战'),
        ('R016591', 1921, 1923, '4 March 1921 – 2 August 1923', RP, 'died in office', '卒于任上'),
        ('R016592', 1923, 1929, '2 August 1923 – 4 March 1929', RP, 'vice-president, succeeded on Harding\'s death', '副总统，哈定死后继任'),
        ('R016593', 1929, 1933, '4 March 1929 – 4 March 1933', RP, '', ''),
        ('R016594', 1933, 1945, '4 March 1933 – 12 April 1945', DM, 'elected four times; died in office', '四度当选；卒于任上'),
        ('R016595', 1945, 1953, '12 April 1945 – 20 January 1953', DM, 'vice-president, succeeded on Roosevelt\'s death', '副总统，罗斯福死后继任'),
        ('R016596', 1953, 1961, '20 January 1953 – 20 January 1961', RP, '', ''),
        ('R016597', 1961, 1963, '20 January 1961 – 22 November 1963', DM, 'assassinated', '遇刺身亡'),
        ('R016598', 1963, 1969, '22 November 1963 – 20 January 1969', DM, 'vice-president, succeeded on Kennedy\'s death', '副总统，肯尼迪死后继任'),
        ('R016599', 1969, 1974, '20 January 1969 – 9 August 1974', RP, 'resigned (Watergate)', '辞职（水门事件）'),
        ('R016600', 1974, 1977, '9 August 1974 – 20 January 1977', RP, 'appointed vice-president (1973), succeeded on Nixon\'s resignation',
         '获任副总统（1973年），尼克松辞职后继任'),
        ('R016601', 1977, 1981, '20 January 1977 – 20 January 1981', DM, '', ''),
        ('R016602', 1981, 1989, '20 January 1981 – 20 January 1989', RP, '', ''),
        ('R016603', 1989, 1993, '20 January 1989 – 20 January 1993', RP, '', ''),
        ('R016604', 1993, 2001, '20 January 1993 – 20 January 2001', DM, '', ''),
        ('R016605', 2001, 2009, '20 January 2001 – 20 January 2009', RP, '', ''),
        ('R016606', 2009, 2017, '20 January 2009 – 20 January 2017', DM, '', ''),
        ('R016607', 2017, 2021, '20 January 2017 – 20 January 2021', RP, 'first term', '第一任期'),
        ('R016608', 2021, 2025, '20 January 2021 – 20 January 2025', DM, '', ''),
        ('R016609', 2025, '', '20 January 2025 – present', RP, 'second term; in office after the midterm elections of 3 November 2026 (AP)',
         '第二任期；2026年11月3日中期选举后仍在任（美联社）')]:
    pen = party or 'no party'
    xen2 = pen + (f'; {xen}' if xen else '')
    xzh2 = ZP[party] + (f'；{xzh}' if xzh else '')
    chk(USA, rid, s, e, F, CT, PRES, dr, xen2, xzh2)
# --- Vermont (enwiki "List of governors of Vermont" against WorldStatesmen)
chk(VER, 'R016610', 1778, 1789, F, CT, GOV, '13 March 1778 – 13 October 1789', 'elected yearly; lost the election of 1789 (WorldStatesmen to 9 '
    'October; Joseph Marsh acting 10–13 October 1789, ' + U1 + ')', '每年改选；1789年选举落败（WorldStatesmen作至10月9日；约瑟夫·马什1789年10月10—13日代理，' + U1Z + '）')
chk(VER, 'R016611', 1789, 1790, F, CT, GOV, '13 October 1789 – 20 October 1790', 'elected by the assembly; lost the election of 1790 (Peter Olcott '
    'acting 15–20 October 1790, ' + U1 + ')', '由议会选出；1790年选举落败（彼得·奥尔科特1790年10月15—20日代理，' + U1Z + '）')
chk(VER, 'R016612', 1790, 1791, F, CT, GOV, '20 October 1790 – 4 March 1791', 'governor of the state of Vermont after admission, to 1797',
    '加入联邦后续任佛蒙特州州长至1797年')
add(VER, 'Thomas Chittenden', '托马斯·奇滕登', 1777, 1778, F, PB, PCS, 'c. 11 July 1777 – 12 March 1778', 'head of the Council of Safety that '
    'governed until the first election (WorldStatesmen; enwiki "Vermont Republic") (D3 a)', '首届选举前执政之安全委员会首脑（WorldStatesmen；英文维基'
    '“Vermont Republic”）（D3 a）', sp=CA)
# --- Texas (enwiki "President of the Republic of Texas" against WorldStatesmen)
for rid, s, e, dr, xen, xzh in [
        ('R017770', 1836, 1836, '17 March – 22 October 1836', 'interim president named by the convention under the constitution of March 1836 '
         '(D4 a)', '依1836年3月宪法由大会任命之临时总统（D4 a）'),
        ('R017771', 1836, 1838, '22 October 1836 – 10 December 1838', 'first term; victor of San Jacinto', '第一任期；圣哈辛托之胜者'),
        ('R017772', 1838, 1841, '10 December 1838 – 13 December 1841', '', ''),
        ('R017773', 1841, 1844, '13 December 1841 – 9 December 1844', 'second term', '第二任期'),
        ('R017774', 1844, 1846, '9 December 1844 – 19 February 1846', 'handed over to the state government (WorldStatesmen and the enwiki article; '
         'the enwiki table has "December 19, 1846")', '向州政府移交政权（WorldStatesmen与英文维基正文；英文维基表格作“1846年12月19日”）')]:
    chk(TEX, rid, s, e, F, CT, PRES, dr, xen, xzh)
# --- the Confederacy
chk(CSA, 'R018654', 1861, 1865, F, CT, PRES, '18 February 1861 – 10 May 1865', 'provisional president, then under the permanent constitution from '
    '22 February 1862; the cabinet dissolved on 5 May 1865 (enwiki) and he was captured on 10 May (WorldStatesmen); Howell Cobb as president of '
    'the Provisional Congress 4–18 February 1861, ' + U1, '临时总统，1862年2月22日起依永久宪法任总统；内阁于1865年5月5日解散（英文维基），其于5月10日被俘'
    '（WorldStatesmen）；豪厄尔·科布1861年2月4—18日为临时国会主席，' + U1Z)
# --- Canada (enwiki lists against WorldStatesmen)
for rid, s, e, title, dr, xen, xzh, role in [
        ('R018869', 1931, 1936, KG, '11 December 1931 – 20 January 1936', 'King of Canada from the Statute of Westminster; died', '自《威斯敏斯特法》起为加拿大国王；'
         '驾崩', None),
        ('R018883', 1936, 1936, KG, '20 January – 11 December 1936', 'abdicated', '退位', None),
        ('R018884', 1936, 1952, KG, '11 December 1936 – 6 February 1952', 'the first sovereign to visit Canada as its king (1939)', '首位以加拿大国王身份访问'
         '加拿大之君主（1939年）', None),
        ('R018889', 1952, 2022, QN, '6 February 1952 – 8 September 2022', 'styled Queen of Canada from 1953', '1953年起称加拿大女王', None),
        ('R018915', 2022, '', KG, '8 September 2022 – present', 'King of Canada (style of 31 January 2024)', '加拿大国王（2024年1月31日之称号）', None),
        ('R018880', 1931, 1935, GG, '4 April 1931 – 2 November 1935', 'Earl of Bessborough; from 1931 appointed on the Canadian prime minister\'s '
         'advice (span from 11 December 1931)', '贝斯伯勒伯爵；1931年起依加拿大总理建议任命（政权自1931年12月11日起）', None),
        ('R018881', 1935, 1940, GG, '2 November 1935 – 11 February 1940', 'Baron Tweedsmuir; died in office', '特威兹缪尔男爵；卒于任上', None),
        ('R018885', 1940, 1946, GG, '21 June 1940 – 12 April 1946', 'Earl of Athlone', '阿斯隆伯爵', None),
        ('R018886', 1946, 1952, GG, '12 April 1946 – 28 January 1952', 'Viscount Alexander of Tunis; the last British-born', '突尼斯的亚历山大子爵；末任英国出生'
         '之总督', None),
        ('R018888', 1952, 1959, GG, '28 February 1952 – 15 September 1959', 'the first Canadian-born since New France', '新法兰西以后首位加拿大出生之总督', None),
        ('R018891', 1959, 1967, GG, '15 September 1959 – 5 March 1967', 'died in office', '卒于任上', None),
        ('R018893', 1967, 1974, GG, '17 April 1967 – 14 January 1974', '', '', None),
        ('R018895', 1974, 1979, GG, '14 January 1974 – 22 January 1979', '', '', None),
        ('R018897', 1979, 1984, GG, '22 January 1979 – 14 May 1984', '', '', None),
        ('R018900', 1984, 1990, GG, '14 May 1984 – 29 January 1990', '', '', None),
        ('R018902', 1990, 1995, GG, '29 January 1990 – 8 February 1995', 'Ray Hnatyshyn', '雷·赫纳丁', None),
        ('R018905', 1995, 1999, GG, '8 February 1995 – 7 October 1999', '', '', None),
        ('R018906', 1999, 2005, GG, '7 October 1999 – 27 September 2005', '', '', None),
        ('R018908', 2005, 2010, GG, '27 September 2005 – 1 October 2010', '', '', None),
        ('R018910', 2010, 2017, GG, '1 October 2010 – 2 October 2017', '', '', None),
        ('R018912', 2017, 2021, GG, '2 October 2017 – 22 January 2021', 'resigned', '辞职', None),
        ('R018914', 2021, 2026, GG, '26 July 2021 – 8 June 2026', 'the first Indigenous governor general', '首位原住民总督', None),
        ('R018917', 2026, '', GG, '8 June 2026 – present', 'installed on 8 June 2026 (Canada Gazette)', '2026年6月8日就职（《加拿大公报》）', None),
        ('R018879', 1931, 1935, PM, '7 August 1930 – 23 October 1935', 'Conservative (span from 11 December 1931)', '保守党（政权自1931年12月11日起）', None),
        ('R018882', 1935, 1948, PM, '23 October 1935 – 15 November 1948', 'Liberal; third time', '自由党；第三次', None),
        ('R018887', 1948, 1957, PM, '15 November 1948 – 21 June 1957', 'Liberal', '自由党', None),
        ('R018890', 1957, 1963, PM, '21 June 1957 – 22 April 1963', 'Progressive Conservative', '进步保守党', None),
        ('R018892', 1963, 1968, PM, '22 April 1963 – 20 April 1968', 'Liberal', '自由党', None),
        ('R018894', 1968, 1979, PM, '20 April 1968 – 4 June 1979', 'Liberal; first time', '自由党；第一次', None),
        ('R018896', 1979, 1980, PM, '4 June 1979 – 3 March 1980', 'Progressive Conservative', '进步保守党', None),
        ('R018898', 1980, 1984, PM, '3 March 1980 – 30 June 1984', 'Liberal; second time; patriation', '自由党；第二次；宪法本土化', None),
        ('R018899', 1984, 1984, PM, '30 June – 17 September 1984', 'Liberal', '自由党', None),
        ('R018901', 1984, 1993, PM, '17 September 1984 – 25 June 1993', 'Progressive Conservative', '进步保守党', None),
        ('R018903', 1993, 1993, PM, '25 June – 4 November 1993', 'Progressive Conservative; the first woman', '进步保守党；首位女性', None),
        ('R018904', 1993, 2003, PM, '4 November 1993 – 12 December 2003', 'Liberal', '自由党', None),
        ('R018907', 2003, 2006, PM, '12 December 2003 – 6 February 2006', 'Liberal', '自由党', None),
        ('R018909', 2006, 2015, PM, '6 February 2006 – 4 November 2015', 'Conservative', '保守党', None),
        ('R018911', 2015, 2025, PM, '4 November 2015 – 14 March 2025', 'Liberal', '自由党', None),
        ('R018916', 2025, '', PM, '14 March 2025 – present', 'Liberal; won the election of 2025; in office in November 2026 (pm.gc.ca)', '自由党；赢得2025年'
         '选举；2026年11月仍在任（加拿大总理府网站）', None)]:
    sp_ = XA
    chk(CAN, rid, s, e, F, CT, title, dr, xen, xzh, sp=sp_)
chk(CAN, 'R018913', 2021, 2021, T, CT, GG, '22 January – 26 July 2021', 'Administrator: the chief justice after Payette\'s resignation (WorldStatesmen '
    'from 23 January)', '行政长官：帕耶特辞职后由首席大法官担任（WorldStatesmen作自1月23日起）')
for en, zh, s, e, dr, xen, xzh in [
        ('Lyman Duff', '莱曼·达夫', 1935, 1935, '29 September – 2 November 1935', 'chief justice, deputy acting for Bessborough (WorldStatesmen) (D6 a)',
         '首席大法官，代理贝斯伯勒（WorldStatesmen）（D6 a）'),
        ('Lyman Duff', '莱曼·达夫', 1940, 1940, '11 February – 21 June 1940', 'Administrator after Tweedsmuir\'s death (WorldStatesmen) (D6 a)',
         '特威兹缪尔去世后任行政长官（WorldStatesmen）（D6 a）'),
        ('Thibaudeau Rinfret', '蒂博多·兰弗雷', 1952, 1952, '28 January – 28 February 1952', 'Administrator between Alexander and Massey (WorldStatesmen) '
         '(D6 a)', '亚历山大与梅西之间任行政长官（WorldStatesmen）（D6 a）'),
        ('Robert Taschereau', '罗伯特·塔舍罗', 1967, 1967, '5 March – 17 April 1967', 'Administrator after Vanier\'s death (WorldStatesmen) (D6 a)',
         '瓦尼埃去世后任行政长官（WorldStatesmen）（D6 a）'),
        ('Bora Laskin', '博拉·拉斯金', 1974, 1974, '2 July – 9 December 1974', 'Administrator acting for the ailing Léger (WorldStatesmen) (D6 a)',
         '代理患病之莱热任行政长官（WorldStatesmen）（D6 a）')]:
    add(CAN, en, zh, s, e, T, PB, GG, dr, xen, xzh, role='governor_general')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, sp=YR, ep=YR, **kw):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_], **kw)
SPANS = {USA: (1776, ''), VER: (1777, 1791), TEX: (1836, 1846), CSA: (1861, 1865), CAN: (1931, '')}
def AS(pid_, attr, val, role, nen, nzh, cert=PB, s=None, e=None, **kw):
    s0, e0 = SPANS[pid_]
    lo = s0 if s is None else max(int(s), s0)
    hi = e0 if e is None else e
    A(pid_, attr, val, role, lo, hi, nen, nzh, cert=cert, sp=XA if lo == s0 else '', ep=XA if (hi == e0 and hi != '') else '', **kw)
def GT(pid_, rows):
    for s_, e_, g_, cert, nen, nzh in rows:
        AS(pid_, 'government_type', g_, '', nen, nzh, cert, s=s_, e=e_)
SH = lambda p, y: dict(share_pct=str(p), share_year=str(y))

# the United States
AS(USA, 'language', 'lang.english', 'official', 'English, the language of government and law; designated the official language by Executive Order '
   '14224 (1 March 2025)', '英语，政府与法律之语言；依第14224号行政令（2025年3月1日）定为官方语言', CT)
AS(USA, 'language', 'lang.english', 'predominant', 'English the first language of the great majority (German, Spanish and others among immigrants)',
   '绝大多数人之母语（移民中有德语、西班牙语等）', PB)
AS(USA, 'religion', 'rel.protestantism', 'predominant', 'Protestants nearly the whole population in the early republic (no established federal '
   'church: First Amendment, 1791)', '早期共和国新教徒几占全部人口（联邦无国教：第一修正案，1791年）', PB, e=1850)
AS(USA, 'religion', 'rel.protestantism', 'majority', 'Protestants a majority as Catholic immigration grew', '天主教移民增加期间新教徒仍为多数', PB, s=1850, e=2012)
AS(USA, 'religion', 'rel.protestantism', 'major', 'Protestants 45.6% (WorldStatesmen; below half in the surveys from about 2012)', '新教徒45.6%'
   '（WorldStatesmen；约2012年起之调查低于半数）', PB, s=2012)
AS(USA, 'religion', 'rel.catholicism', 'minor', 'Catholics a tenth or more from the Irish and German immigration', '爱尔兰与德意志移民后天主教徒达十分之一以上',
   PB, s=1870, e=1950)
AS(USA, 'religion', 'rel.catholicism', 'major', 'Catholics about a quarter after 1950; 21.8% (WorldStatesmen)', '1950年后天主教徒约四分之一；21.8%'
   '（WorldStatesmen）', PB, s=1950)
AS(USA, 'ethnic_group', 'eth.white_american', 'predominant', 'White 80.7% in the census of 1790, 89.5% in 1950 and 80.3% in 1990', '1790年人口普查白人'
   '80.7%，1950年89.5%，1990年80.3%', CT, e=1990, **SH(80.7, 1790))
AS(USA, 'ethnic_group', 'eth.white_american', 'majority', 'White 61.6% in the census of 2020 (WorldStatesmen)', '2020年人口普查白人61.6%（WorldStatesmen）',
   CT, s=1990, **SH(61.6, 2020))
AS(USA, 'ethnic_group', 'eth.african_american', 'minor', 'Black 19.3% in the census of 1790 (nine-tenths enslaved), 11.6% in 1900', '1790年人口普查黑人'
   '19.3%（九成为奴隶），1900年11.6%', CT, e=1920, **SH(19.3, 1790))
AS(USA, 'ethnic_group', 'eth.african_american', 'small', 'Black 9.7% in the census of 1930', '1930年人口普查黑人9.7%', CT, s=1920, e=1970, **SH(9.7, 1930))
AS(USA, 'ethnic_group', 'eth.african_american', 'minor', 'Black 12.4% in the census of 2020 (WorldStatesmen)', '2020年人口普查黑人12.4%（WorldStatesmen）',
   CT, s=1970, **SH(12.4, 2020))
for s_, e_, pl, cert, nen, nzh in [
        (1776, 1783, 'place.philadelphia', PB, 'Philadelphia, the seat of Congress (at Baltimore December 1776 – March 1777, Lancaster and York 1777–1778 '
         'while the British held the city)', '费城，国会驻地（英军据城期间，1776年12月—1777年3月驻巴尔的摩，1777—1778年驻兰开斯特与约克）'),
        (1783, 1785, 'place.itinerant', CT, 'Congress moved between Princeton, Annapolis and Trenton (1783–1785)', '国会辗转于普林斯顿、安纳波利斯与特伦顿'
         '（1783—1785年）'),
        (1785, 1790, 'place.new_york_city', CT, 'New York City, the seat of the Congress and of the first federal government', '纽约市，国会及首届联邦政府驻地'),
        (1790, 1800, 'place.philadelphia', CT, 'Philadelphia, the temporary capital under the Residence Act', '费城，依《驻地法》为临时首都'),
        (1800, '', 'place.washington_d_c', CT, 'Washington, D.C., from November 1800', '华盛顿哥伦比亚特区，1800年11月起')]:
    AS(USA, 'capital', pl, 'seat', nen, nzh, cert, s=s_, e=e_)
GT(USA, [(1776, 1781, 'gov.provisional', CT, 'The Second Continental Congress as the provisional government (D1 a)', '第二届大陆会议为临时政府（D1 a）'),
         (1781, 1789, 'gov.rep.directorial', PB, 'The Congress of the Confederation as a collective executive with a presiding president (D1 a)',
          '邦联国会为集体行政机构，主席主持（D1 a）'),
         (1789, '', 'gov.rep.presidential', CT, 'A president elected for four years under the Constitution of 1789', '依1789年宪法选出、任期四年之总统')])
# Vermont
AS(VER, 'language', 'lang.english', 'official', 'English', '英语', CT)
AS(VER, 'language', 'lang.english', 'predominant', 'English-speaking settlers from New England', '来自新英格兰之英语移民', PB)
AS(VER, 'religion', 'rel.protestantism', 'predominant', 'Congregationalists and Baptists among the New England settlers', '新英格兰移民中之公理会与浸礼会',
   PB)
AS(VER, 'ethnic_group', 'eth.english', 'predominant', 'Settlers of English descent from Connecticut and Massachusetts', '来自康涅狄格与马萨诸塞之英格兰裔'
   '移民', PB)
AS(VER, 'capital', 'place.itinerant', 'seat', 'No fixed capital: the assembly met in several towns (WorldStatesmen: Windsor, Bennington and Manchester)',
   '无固定首都：议会于数镇轮流开会（WorldStatesmen：温莎、本宁顿与曼彻斯特）', CT)
AS(VER, 'capital', 'place.windsor', 'secondary', 'Windsor, where the constitution was adopted (1777) and the assembly often met', '温莎，宪法通过地'
   '（1777年），议会常于此开会', PB)
AS(VER, 'capital', 'place.bennington', 'secondary', 'Bennington, a seat of the Council of Safety and the assembly', '本宁顿，安全委员会与议会驻地之一', PB)
GT(VER, [(1777, 1778, 'gov.provisional', CT, 'The Council of Safety between the conventions (D3 a)', '大会之间之安全委员会（D3 a）'),
         (1778, 1791, 'gov.rep.presidential', CT, 'A governor and council elected yearly with a unicameral assembly (constitution of 1777)', '依1777年宪法每年'
          '选举之州长与参事会及一院制议会')])
# Texas
AS(TEX, 'language', 'lang.english', 'official', 'English, the language of the government and congress (laws also printed in Spanish)', '英语，政府与'
   '国会之语言（法律亦以西班牙语印行）', CT)
AS(TEX, 'language', 'lang.english', 'majority', 'English-speaking Anglo-Texans and their slaves over the Tejanos and the Native peoples', '操英语之'
   '英裔得克萨斯人及其奴隶多于特哈诺人与原住民', PB)
AS(TEX, 'religion', 'rel.protestantism', 'majority', 'Protestant settlers (Methodists and Baptists) over the Catholic Tejanos', '新教移民（卫理会与浸礼会）'
   '多于信奉天主教之特哈诺人', PB)
AS(TEX, 'ethnic_group', 'eth.white_american', 'majority', 'Anglo-Texans 57% in 1836 (WorldStatesmen)', '1836年英裔得克萨斯人57%（WorldStatesmen）', PB,
   **SH(57, 1836))
AS(TEX, 'ethnic_group', 'eth.african_american', 'small', 'Black 9% in 1836, nearly all enslaved (WorldStatesmen)', '1836年黑人9%，几乎全为奴隶'
   '（WorldStatesmen）', PB, **SH(9, 1836))
for s_, e_, pl, cert, nen, nzh in [
        (1836, 1837, 'place.itinerant', CT, 'The government moved with the war: Washington-on-the-Brazos, Harrisburg, Galveston, Velasco and Columbia',
         '政府随战事迁移：布拉索斯河畔华盛顿、哈里斯堡、加尔维斯顿、贝拉斯科与哥伦比亚'),
        (1837, 1839, 'place.houston', CT, 'Houston, the capital from 1837', '休斯敦，1837年起为首都'),
        (1839, 1842, 'place.austin', CT, 'Austin, founded as the capital (1839)', '奥斯汀，作为首都而建（1839年）'),
        (1842, 1845, 'place.washington_on_the_brazos', PB, 'Washington-on-the-Brazos (and Houston in 1842) after the Mexican raids, while Austin held '
         'the archives', '墨西哥袭击后迁至布拉索斯河畔华盛顿（1842年亦曾驻休斯敦），奥斯汀保有档案'),
        (1845, 1846, 'place.austin', CT, 'Austin again from August 1845', '1845年8月起复驻奥斯汀')]:
    AS(TEX, 'capital', pl, 'seat', nen, nzh, cert, s=s_, e=e_)
GT(TEX, [(1836, 1846, 'gov.rep.presidential', CT, 'A president elected for two or three years under the constitution of 1836 (D4 a)', '依1836年宪法'
          '选出、任期二至三年之总统（D4 a）')])
# the Confederacy
AS(CSA, 'language', 'lang.english', 'official', 'English', '英语', CT)
AS(CSA, 'language', 'lang.english', 'predominant', 'English the first language of nearly all', '几乎全体之母语', PB)
AS(CSA, 'religion', 'rel.protestantism', 'predominant', 'Baptists, Methodists and Presbyterians (Catholics in Louisiana)', '浸礼会、卫理会与长老会'
   '（路易斯安那有天主教徒）', PB)
AS(CSA, 'ethnic_group', 'eth.white_american', 'majority', 'Free whites 60% of the eleven states in the census of 1860', '1860年人口普查中十一州之自由白人60%',
   CT, **SH(60, 1860))
AS(CSA, 'ethnic_group', 'eth.african_american', 'major', 'Enslaved people 3.5 million, 39% of the eleven states, in the census of 1860', '1860年人口普查'
   '中十一州之奴隶350万人，占39%', CT, **SH(39, 1860))
AS(CSA, 'capital', 'place.montgomery', 'seat', 'Montgomery, February – May 1861', '蒙哥马利，1861年2月—5月', CT, e=1861)
AS(CSA, 'capital', 'place.richmond', 'seat', 'Richmond, from May 1861 until its evacuation (2 April 1865)', '里士满，1861年5月起至撤离（1865年4月2日）', CT,
   s=1861)
GT(CSA, [(1861, 1865, 'gov.rep.presidential', CT, 'A president under the Provisional Constitution and from 1862 under the permanent constitution '
          '(six-year term) (D5 a)', '依《临时宪法》及1862年起依永久宪法（六年任期）之总统（D5 a）')])
# Canada
AS(CAN, 'language', 'lang.english', 'official', 'English, with French, in parliament and the federal courts (British North America Act, s. 133; '
   'Official Languages Act, 1969)', '英语，与法语并用于议会与联邦法院（《英属北美法》第133条；《官方语言法》，1969年）', CT)
AS(CAN, 'language', 'lang.french', 'official', 'French, with English (British North America Act, s. 133; Official Languages Act, 1969)', '法语，与英语'
   '并用（《英属北美法》第133条；《官方语言法》，1969年）', CT)
AS(CAN, 'language', 'lang.english', 'majority', 'English the mother tongue of about three-fifths (census)', '约五分之三人口之母语（人口普查）', PB)
AS(CAN, 'language', 'lang.french', 'major', 'French the mother tongue of about a quarter, falling to about a fifth (census)', '约四分之一人口之母语，'
   '降至约五分之一（人口普查）', PB)
AS(CAN, 'religion', 'rel.christianity', 'predominant', 'Christians nearly the whole population until the late 20th century', '至二十世纪后期基督徒几占'
   '全部人口', PB, e=2001)
AS(CAN, 'religion', 'rel.christianity', 'majority', 'Christians 53.3% in the census of 2021; no religion 34.6% (WorldStatesmen)', '2021年人口普查基督徒'
   '53.3%；无宗教34.6%（WorldStatesmen）', CT, s=2001, **SH(53.3, 2021))
AS(CAN, 'religion', 'rel.catholicism', 'major', 'Catholics about two-fifths to 1971 and 29.9% in 2021 (WorldStatesmen)', '至1971年天主教徒约五分之二，'
   '2021年29.9%（WorldStatesmen）', PB, **SH(29.9, 2021))
AS(CAN, 'ethnic_group', 'eth.english_canadian', 'majority', 'British Isles origin 51.9% in the census of 1931', '1931年人口普查不列颠群岛裔51.9%', PB,
   e=1951, **SH(51.9, 1931))
AS(CAN, 'ethnic_group', 'eth.english_canadian', 'major', 'British Isles origin under half from the census of 1951; from 2001 most answers are multiple '
   'or "Canadian" and no band is assessed', '1951年人口普查起不列颠群岛裔不足半数；2001年起多数为多重或“加拿大”回答，不再评定比例', PB, s=1951, e=2001)
AS(CAN, 'ethnic_group', 'eth.french_canadian', 'major', 'French origin 28.2% in the census of 1931 and about 29% in 1971; not assessed after 2001',
   '1931年人口普查法国裔28.2%，1971年约29%；2001年后不再评定', PB, e=2001, **SH(28.2, 1931))
AS(CAN, 'capital', 'place.ottawa', 'seat', 'Ottawa', '渥太华', CT)
GT(CAN, [(1931, '', 'gov.mon.realm', CT, 'A Commonwealth realm: the King of Canada, a governor general and a prime minister responsible to the House of '
          'Commons', '英联邦王国：加拿大国王、总督及对众议院负责之总理')])

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (USA, 'alternative', 'United Colonies', '联合殖民地', 1776, 1776, 'Used beside "United States" until the resolution of 9 September 1776',
         '1776年9月9日决议前与“合众国”并用'),
        (VER, 'official', 'Commonwealth of Vermont', '佛蒙特共和国', 1777, 1791, 'The constitution\'s "Commonwealth or State of Vermont"; "Vermontis. Res. '
         'Publica" on its coins', '宪法所称“佛蒙特共和国或州”；其钱币铭“佛蒙特共和国”'),
        (TEX, 'official', 'Republic of Texas', '得克萨斯共和国', 1836, 1846, 'República de Tejas', 'República de Tejas'),
        (CSA, 'official', 'Confederate States of America', '美利坚联盟国', 1861, 1865, '', ''),
        (CAN, 'official', 'Canada', '加拿大', 1931, '', 'Canada; "Dominion of Canada" also in official use until it lapsed after 1967', '加拿大；“加拿大自治领”'
         '亦曾正式使用，1967年后废用'),
        (CAN, 'alternative', 'Dominion of Canada', '加拿大自治领', 1931, 1982, 'The older style, obsolete by 1982 (WorldStatesmen)', '旧称，至1982年已废'
         '（WorldStatesmen）')]:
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
CU = lambda y0, y1, a: CL('United States of America', y0, y1, a)
USC = {1790: 3.929214, 1800: 5.308483, 1810: 7.239881, 1820: 9.638453, 1830: 12.86602, 1840: 17.069453, 1850: 23.191876, 1860: 31.443321,
       1870: 38.558371, 1880: 50.189209, 1890: 62.979766, 1900: 76.212168, 1910: 92.228496, 1920: 106.021537, 1930: 123.202624, 1940: 132.164569,
       1950: 151.325798, 1960: 179.323175, 1970: 203.211926, 1980: 226.545805, 1990: 248.709873, 2000: 281.421906, 2010: 308.745538, 2020: 331.449281}
def UC(y):
    return (USC[y], y, 'census', CT, f'census of {y}, {int(round(USC[y] * 1e6)):,} (U.S. Census Bureau)', f'{y}年人口普查，{int(round(USC[y] * 1e6)):,}'
            '（美国人口普查局）')
MEAS = {USA: [
    M(1037.124, 1776, 'gis', CT, *CU(1776, 1777, 1037124), 2.5, 1776, 'estimate', PB, 'about 2.5 million in 1776, a fifth of them enslaved (Historical '
      'Statistics, through enwiki)', '1776年约250万，其中五分之一为奴隶（《历史统计》，据英文维基）'),
    M(1062.139, 1788, 'gis', CT, *CU(1788, 1790, 1062139), 3.8, 1789, 'estimate', PB, 'about 3.8 million in 1789, before the first census of 1790 '
      '(3,929,214)', '1789年约380万，1790年首次人口普查前（3,929,214）'),
    M(1185.063, 1800, 'gis', CT, *CU(1800, 1802, 1185063), *UC(1800)),
    M(3453.451, 1848, 'gis', CT, *CU(1848, 1848, 3453451), *UC(1840)),
    M(4301.324, 1860, 'gis', CT, *CU(1859, 1860, 4301324), *UC(1860)),
    M(4004.990, 1865, 'gis', PB, *CU(1865, 1865, 4004990), 22.3, 1861, 'estimate', PB, 'the Union states and territories, about 22 million of the 31.4 '
      'million of 1860 (the eleven seceding states held 9.1 million)', '联邦诸州与领地，1860年3,140万人中约2,200万（脱离之十一州占910万）'),
    M(8275.106, 1875, 'gis', PB, *CU(1873, 1876, 8275106), *UC(1870)),
    M(9402.691, 1890, 'gis', PB, *CU(1890, 1897, 9402691), *UC(1890)),
    M(9907.062, 1910, 'gis', PB, *CU(1908, 1910, 9907062), 138, 1930, 'estimate', PB, 'the census of 1930 (123.2 million) with the Philippines (about '
      '13 million) and Puerto Rico (1.5 million); colonial populations count (§7b D2)', '1930年人口普查（1.232亿）加菲律宾（约1,300万）与波多黎各（150万）；'
      '殖民地人口计入（§7b D2）'),
    M(9814.515, 1935, 'gis', PB, 'Cliopatria\'s "United States of America" layer for 1926–1935, 9,814,515 km²; the layers of 1941–1945 (up to 12.19 '
      'million km²) include wartime bases and occupations, not counted', 'Cliopatria“United States of America”1926—1935年图层，9,814,515平方公里；1941—1945年'
      '图层（最多1,219万平方公里）含战时基地与占领地，不计', 150, 1940, 'estimate', PB, 'the census of 1940 (132.2 million) with the Philippines (16.0 '
      'million, census of 1939) and Puerto Rico (1.9 million); colonial populations count (§7b D2)', '1940年人口普查（1.322亿）加菲律宾（1939年人口普查1,600万）与'
      '波多黎各（190万）；殖民地人口计入（§7b D2）'),
    M(9852.232, 1950, 'gis', PB, *CU(1950, 1952, 9852232), 252.2, 1990, 'estimate', PB, 'the census of 1990 (248.7 million) with Puerto Rico (3.5 '
      'million)', '1990年人口普查（2.487亿）加波多黎各（350万）'),
    M(9875.850, 2010, 'gis', PB, *CU(2006, 2013, 9875850), 334.7, 2020, 'estimate', CT, 'the census of 2020 (331.4 million) with Puerto Rico (3.3 '
      'million)', '2020年人口普查（3.314亿）加波多黎各（330万）')]}
CV = CL('Vermont Republic', 1783, 1790, 27898)
MEAS[VER] = [M(27.898, 1778, 'gis', PB, CV[0] + ', for the same land', CV[1] + '，同一土地', 0.03, 1777, 'estimate', DP, 'interpolated between about '
               '10,000 (1770) and 47,620 (1780 est.) (WorldStatesmen)', '据约一万（1770年）与47,620（1780年估计）内插（WorldStatesmen）'),
             M(27.898, 1785, 'gis', CT, *CV, 0.085425, 1791, 'census', CT, 'the United States census of 1791 in Vermont, 85,425 (WorldStatesmen)',
               '1791年美国人口普查佛蒙特部分，85,425（WorldStatesmen）')]
CX = CL('Republic of Texas', 1836, 1845, 374387)
MEAS[TEX] = [M(374.387, 1840, 'gis', PB, CX[0] + ', the land held east of the Nueces and the Comanche plains', CX[1] + '，即纽埃塞斯河以东及科曼奇平原以外之实控土地',
               0.135, 1845, 'estimate', PB, '135,000 in 1845 (WorldStatesmen; 38,470 in 1836)', '1845年135,000（WorldStatesmen；1836年38,470）')]
CC_ = CL('Confederate States of America', 1861, 1861, 1709891)
MEAS[CSA] = [M(1709.891, 1861, 'gis', CT, *CC_, 9.103332, 1861, 'estimate', CT, 'the census of 1860 in the eleven states, 9,103,332 (3,521,110 '
               'enslaved), taken for 1861', '1860年人口普查之十一州，9,103,332（奴隶3,521,110），作为1861年数据')]
C1, C2 = CL('Canada', 1932, 1948, 9630616), CL('Canada', 1949, 1972, 10026223)
C3 = CL('Canada', 1976, 2024, 10026223)
MEAS[CAN] = [M(9630.616, 1941, 'gis', CT, *C1, 11.506655, 1941, 'census', CT, 'census of 1941, 11,506,655 (Statistics Canada)', '1941年人口普查，'
               '11,506,655（加拿大统计局）'),
             M(10026.223, 1971, 'gis', CT, *C2, 24.343181, 1981, 'census', CT, 'census of 1981, 24,343,181 (Statistics Canada)', '1981年人口普查，'
               '24,343,181（加拿大统计局）'),
             M(10026.223, 2021, 'gis', CT, *C3, 36.991981, 2021, 'census', CT, 'census of 2021, 36,991,981 (Statistics Canada)', '2021年人口普查，'
               '36,991,981（加拿大统计局）')]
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
SU, SV, SX, SC_, SN = SRC[USA], SRC[VER], SRC[TEX], SRC[CSA], SRC[CAN]
# links to existing events
for eid, pid_, role, marks, src in [
        ('E08245', USA, 'party', PH_, SU),       # Treaty of Guadalupe Hidalgo, 1848
        ('E05694', USA, 'party', PH_, SU),       # Spanish–American War, 1898
        ('E00728', USA, 'party', PH_, SU),       # Surrender of Japan, 1945
        ('E02711', USA, 'affected', PH_, SU),    # Dissolution of the Soviet Union, 1991
        ('E00727', USA, 'party', '', SU),        # Pacific War
        ('E00759', USA, 'party', '', SU),        # Korean War
        ('E04070', CAN, 'party', '', SN),        # Founding of NATO
        ('E00759', CAN, 'party', '', SN),        # Korean War
        ('E04446', CAN, 'party', ST_, SN),       # Statute of Westminster 1931
        ('E08272', CAN, 'party', '', SN),        # North American Free Trade Agreement
        ('E08238', TEX, 'party', ST_, SX)]:      # Texas Revolution
    d.link_event(eid, pid_, role, marks, source=src)
# the United States
ev('United States Declaration of Independence', '美国独立宣言', 'evt.independence', 1776, 1776, [(USA, 'party', ST_), (GBR, 'affected', '')],
   'The Second Continental Congress voted for independence on 2 July and adopted the Declaration on 4 July 1776, proclaiming the thirteen colonies '
   '"free and independent states".', '第二届大陆会议于1776年7月2日表决独立，7月4日通过宣言，宣布十三殖民地为“自由独立之国家”。', SU, wikidata='Q127912')
ev('American Revolutionary War', '美国独立战争', 'evt.war', 1775, 1783, [(USA, 'party', ''), (GBR, 'party', ''), (VER, 'party', '')],
   'From Lexington and Concord (19 April 1775) through Saratoga (1777), the French alliance and Yorktown (1781) to the Treaty of Paris (1783).',
   '自列克星敦与康科德（1775年4月19日）起，历萨拉托加（1777年）、法美同盟与约克镇（1781年），至《巴黎和约》（1783年）止。', SU, wikidata='Q40949')
ev('Articles of Confederation in force', '《邦联条例》生效', 'evt.constitution', 1781, 1781, [(USA, 'party', PH_)],
   'Maryland\'s ratification brought the Articles of Confederation and Perpetual Union into force on 1 March 1781.', '马里兰之批准使《邦联与永久联合条例》'
   '于1781年3月1日生效。', SU, wikidata='Q493620')
ev('Treaty of Paris (1783)', '巴黎和约（1783年）', 'evt.treaty', 1783, 1784, [(USA, 'party', ''), (GBR, 'party', '')],
   'Britain recognised the independence of the United States with the Mississippi as its western boundary (signed 3 September 1783, ratified 1784).',
   '英国承认美国独立，以密西西比河为其西界（1783年9月3日签订，1784年批准）。', SU, wikidata='Q217450')
ev('Constitution of the United States in force', '美国宪法生效', 'evt.constitution', 1789, 1789, [(USA, 'party', PH_)],
   'The Constitution, ratified by eleven states, took effect on 4 March 1789; Washington was inaugurated on 30 April.', '经十一州批准之宪法于1789年3月4日生效；'
   '华盛顿于4月30日就职。', SU, wikidata='Q11698')
ev('Louisiana Purchase', '路易斯安那购地', 'evt.annexation', 1803, 1803, [(USA, 'party', PH_)],
   'The United States bought Louisiana from France (treaty of 30 April 1803; transfer 20 December 1803), doubling its territory.',
   '美国自法国购得路易斯安那（1803年4月30日条约；12月20日移交），领土倍增。', SU, wikidata='Q193155')
ev('War of 1812', '1812年战争', 'evt.war', 1812, 1815, [(USA, 'party', ''), (GBR, 'party', '')],
   'War with Britain over maritime rights and the frontier: the burning of Washington (1814), the Treaty of Ghent (24 December 1814) and New Orleans '
   '(January 1815).', '为海上权利与边疆而与英国交战：华盛顿被焚（1814年），《根特条约》（1814年12月24日）与新奥尔良之战（1815年1月）。', SU, wikidata='Q26013')
ev('American Civil War', '南北战争', 'evt.civil_war', 1861, 1865, [(USA, 'party', PH_), (CSA, 'party', '')],
   'From the bombardment of Fort Sumter (12 April 1861) to the surrender of the Confederate armies (April–June 1865); about 620,000 soldiers died.',
   '自炮击萨姆特堡（1861年4月12日）至联盟国军队投降（1865年4—6月）；约六十二万士兵死亡。', SU, wikidata='Q8676')
ev('Conclusion of the American Civil War', '南北战争结束', 'evt.treaty', 1865, 1865, [(USA, 'party', PH_), (CSA, 'party', EN_)],
   'Lee surrendered at Appomattox (9 April 1865), Johnston at Bennett Place (26 April); the Confederate cabinet dissolved (5 May) and Davis was captured '
   '(10 May 1865).', '李于阿波马托克斯投降（1865年4月9日），约翰斯顿于贝内特宅投降（4月26日）；联盟国内阁解散（5月5日），戴维斯被俘（1865年5月10日）。', SU,
   wikidata='Q5158727')
ev('Alaska Purchase', '购买阿拉斯加', 'evt.annexation', 1867, 1867, [(USA, 'party', '')],
   'The United States bought Russian America for $7.2 million (treaty of 30 March 1867; transfer 18 October 1867; A0929).', '美国以720万美元购得俄属美洲'
   '（1867年3月30日条约；10月18日移交；A0929）。', SU, wikidata='Q309029')
ev('Compromise of 1877', '1877年妥协', 'evt.election', 1877, 1877, [(USA, 'party', PH_)],
   'The disputed election of 1876 was settled for Hayes, and the last federal troops left the South\'s statehouses, ending Reconstruction.', '1876年'
   '争议选举以海斯胜出了结，最后之联邦军队撤离南方州议会，重建时期结束。', SU, wikidata='Q2983570')
ev('New Deal', '新政', 'evt.reform', 1933, 1939, [(USA, 'party', PH_)],
   'Roosevelt\'s relief, recovery and reform programmes from his inauguration (4 March 1933): banking reform, public works, the Social Security Act '
   '(1935) and labour law.', '罗斯福自就职（1933年3月4日）起之救济、复兴与改革计划：银行改革、公共工程、《社会保障法》（1935年）与劳动法。', SU, wikidata='Q186356')
ev('Attack on Pearl Harbor', '珍珠港事件', 'evt.battle', 1941, 1941, [(USA, 'party', '')],
   'Japan\'s attack on the Pacific Fleet at Pearl Harbor (7 December 1941) brought the United States into the Second World War.', '日本袭击珍珠港之太平洋舰队'
   '（1941年12月7日），使美国加入第二次世界大战。', SU, wikidata='Q52418')
ev('September 11 attacks', '九一一袭击事件', 'evt.battle', 2001, 2001, [(USA, 'party', '')],
   'Al-Qaeda\'s hijacked airliners struck the World Trade Center and the Pentagon (11 September 2001), killing nearly 3,000; the war in Afghanistan '
   'followed.', '基地组织劫持之客机撞击世界贸易中心与五角大楼（2001年9月11日），近三千人遇难；继之以阿富汗战争。', SU, wikidata='Q10806')
# Vermont
ev('Vermont\'s declaration of independence', '佛蒙特宣布独立', 'evt.independence', 1777, 1777, [(VER, 'party', ST_)],
   'The convention at Westminster declared the New Hampshire Grants an independent state, New Connecticut (15 January 1777), renamed Vermont in '
   'June; the constitution followed on 8 July 1777.', '威斯敏斯特大会宣布新罕布什尔授地为独立之“新康涅狄格”州（1777年1月15日），6月改称佛蒙特；1777年7月8日'
   '通过宪法。', SV)
ev('Battle of Bennington', '本宁顿之战', 'evt.battle', 1777, 1777, [(VER, 'party', ''), (GBR, 'party', '')],
   'New Hampshire and Vermont militia under Stark and Warner destroyed Burgoyne\'s foraging force near Bennington (16 August 1777).',
   '斯塔克与沃纳率领之新罕布什尔与佛蒙特民兵于本宁顿附近歼灭伯戈因之征粮部队（1777年8月16日）。', SV, wikidata='Q1754313')
ev('Admission of Vermont to the Union', '佛蒙特加入联邦', 'evt.annexation', 1791, 1791, [(VER, 'party', EN_), (USA, 'party', '')],
   'After New York gave up its claim (1790) and a convention at Bennington ratified the Constitution (10 January 1791), Vermont was admitted as the '
   'fourteenth state on 4 March 1791.', '纽约放弃主张（1790年）且本宁顿大会批准宪法（1791年1月10日）后，佛蒙特于1791年3月4日作为第十四州加入。', SV)
# Texas
ev('Texas Declaration of Independence', '得克萨斯独立宣言', 'evt.independence', 1836, 1836, [(TEX, 'party', ST_), (MEX, 'affected', '')],
   'The convention at Washington-on-the-Brazos declared Texas independent of Mexico (2 March 1836) and adopted a constitution.', '布拉索斯河畔华盛顿大会'
   '宣布得克萨斯脱离墨西哥独立（1836年3月2日）并通过宪法。', SX, wikidata='Q1186774')
ev('Battle of San Jacinto', '圣哈辛托之战', 'evt.battle', 1836, 1836, [(TEX, 'party', ''), (MEX, 'party', '')],
   'Houston\'s army routed Santa Anna\'s and captured him (21 April 1836); the Treaties of Velasco followed (14 May).', '休斯顿之军击溃圣安纳之军并将其俘获'
   '（1836年4月21日）；继之以《贝拉斯科条约》（5月14日）。', SX, wikidata='Q841278')
ev('Texas annexation', '得克萨斯并入美国', 'evt.annexation', 1845, 1846, [(TEX, 'party', EN_), (USA, 'party', '')],
   'By the joint resolution of Congress (1 March 1845) and the Texan convention\'s consent, Texas was admitted as a state on 29 December 1845; '
   'President Jones handed over to Governor Henderson on 19 February 1846.', '依国会联合决议（1845年3月1日）及得克萨斯大会之同意，得克萨斯于1845年12月29日'
   '作为州加入；琼斯总统于1846年2月19日向亨德森州长移交。', SX, wikidata='Q1187072')
# the Confederacy
ev('Formation of the Confederate States', '美利坚联盟国成立', 'evt.independence', 1861, 1861, [(CSA, 'party', ST_), (USA, 'affected', '')],
   'Delegates of six seceded states met at Montgomery (4 February 1861), adopted the Provisional Constitution (8 February) and chose Davis as '
   'president (inaugurated 18 February).', '六个脱离州之代表于蒙哥马利集会（1861年2月4日），通过《临时宪法》（2月8日），推举戴维斯为总统（2月18日就职）。', SC_,
   wikidata='Q7252727')
# Canada
ev('Canada in World War II', '第二次世界大战中之加拿大', 'evt.war', 1939, 1945, [(CAN, 'party', '')],
   'Canada declared war on Germany by its own act (10 September 1939), ran the air training plan, escorted the Atlantic convoys and landed at '
   'Juno Beach (1944).', '加拿大以自身之法令对德宣战（1939年9月10日），主持空军训练计划，护送大西洋船队，并登陆朱诺海滩（1944年）。', SN, wikidata='Q106715343')
ev('Newfoundland joins Canada', '纽芬兰加入加拿大', 'evt.annexation', 1949, 1949, [(CAN, 'party', PH_)],
   'After the referendums of 1948 Newfoundland became the tenth province on 31 March 1949 (Newfoundland Act; A0936).', '经1948年公投，纽芬兰于1949年3月31日'
   '成为第十省（《纽芬兰法》；A0936）。', SN, wikidata='Q9143629')
ev('Patriation of the Canadian constitution', '加拿大宪法本土化', 'evt.constitution', 1982, 1982, [(CAN, 'party', PH_), (GBR, 'affected', '')],
   'The Constitution Act, 1982, with the Charter of Rights and Freedoms and an amending formula, was proclaimed on 17 April 1982; Quebec did not '
   'sign.', '含《权利与自由宪章》与修宪程序之《1982年宪法法》于1982年4月17日公布；魁北克未签署。', SN, wikidata='Q1230986')
ev('1995 Quebec referendum', '1995年魁北克公投', 'evt.election', 1995, 1995, [(CAN, 'party', '')],
   'Quebec voters rejected sovereignty by 50.58% to 49.42% (30 October 1995).', '魁北克选民以50.58%对49.42%否决主权（1995年10月30日）。', SN,
   wikidata='Q943044')

# ------------------------------------------------------------------ 9. relations
for a, b, typ, s, e, cert, src, nen, nzh in [
        (CAN, GBR, 'split_from', 1931, '', CT, SN, 'Statute of Westminster, 11 December 1931', '1931年12月11日《威斯敏斯特法》')]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. records (D7 a)
REC = []
ST = X2(W, TSW, WSU, USX)
def REC_(**k):
    REC.append(d.add_exclusion(region_id=REG, **k))
REC_(name_en='Watauga Association (1772 – 1776)', name_zh='沃托加协会（1772—1776年）', start=1772, end=1776, start_precision=XA, end_precision=XA,
     outcome='i3', related_polity_id=USA,
     reason_en='Tested in B2 (S363 C023; D7 a). The settlers on land leased from the Cherokee outside any colony\'s jurisdiction adopted the Articles '
     'of Association (1772) for courts, a militia and land titles, and in 1775–1776 petitioned North Carolina, which annexed the Washington District '
     'in November 1776. enwiki: "no evidence that the Watauga Association ever claimed to be outside the sovereign territory of the British Crown". '
     'A self-governing settlement that proclaimed no state fails I3 ("proclaimed or was recognised as a state"; the S151 R6 a note) (S365)',
     reason_zh='于B2检验（S363 C023；D7 a）。租用切罗基人土地、位于各殖民地管辖以外之移民通过《协会章程》（1772年），设法院、民兵与地契，1775—1776年向北卡罗来纳请愿，后者于1776年'
     '11月并入华盛顿区。英文维基：“无证据表明沃托加协会曾自称位于英王主权领土以外”。未宣布建国之自治定居点不合I3（“宣布为国家或获承认为国家”；S151 R6 a注）（S365）', source=ST)
REC_(name_en='State of Franklin (1784 – 1788)', name_zh='富兰克林州（1784—1788年）', start=1784, end=1788, start_precision=XA, end_precision=XA,
     outcome='i3', related_polity_id=USA,
     reason_en='Tested in B2 (S363 C023; D7 a). The western counties of North Carolina declared themselves independent of the state (23 August 1784), '
     'elected Sevier governor, adopted the Holston constitution, made treaties with the Cherokee (Dumplin Creek 1785, Coyatee 1786) and petitioned '
     'Congress for admission as the fourteenth state (1785). North Carolina rescinded its cession and kept its own courts and officers in the same '
     'counties: "County courts created under the authority of the new state clashed ... with those that continued to function under North Carolina '
     'authority" (North Carolina History), and from 1787 Tipton\'s re-established government sat at Jonesborough beside Sevier\'s. A government whose '
     'institutions ran in dual power beside a rival state present throughout fails I3 (v1.57 note); Sevier swore allegiance to North Carolina in '
     'February 1789. Under D7 b it would be added for 1784–1788, as Vermont is (S365)',
     reason_zh='于B2检验（S363 C023；D7 a）。北卡罗来纳西部诸县宣布脱离该州独立（1784年8月23日），选塞维尔为州长，通过霍尔斯顿宪法，与切罗基人缔约（1785年邓普林溪、1786年科亚蒂），'
     '并请求国会接纳为第十四州（1785年）。北卡罗来纳撤回割让，并于同一诸县保留其法院与官员：“新州设立之县法院与仍依北卡罗来纳权力运作之县法院相冲突”（《北卡罗来纳历史》），1787年起'
     '蒂普顿重建之政府与塞维尔之政府同驻琼斯伯勒。机构与始终在场之对立国家并存之双重政权不合I3（v1.57注）；塞维尔于1789年2月宣誓效忠北卡罗来纳。若取D7 b，将如佛蒙特般列入1784—1788年'
     '（S365）', source=ST)
REC_(name_en='Provisional Government of Oregon (1843 – 1849)', name_zh='俄勒冈临时政府（1843—1849年）', start=1843, end=1849, start_precision=XA,
     end_precision=XA, outcome='i1', related_polity_id=USA,
     reason_en='Tested in B2 (S363 C023; D7 a). The settlers of the Willamette valley in the jointly occupied Oregon Country (A0938) adopted the Organic '
     'Laws at Champoeg (2 May 1843) with an executive committee, from 1845 a governor, a legislature and courts; the laws held only "until such time '
     'as the United States of America extend their jurisdiction over us", and the government gave way to the Oregon Territory (1848–1849). A '
     'government that claims only to be a unit of the state it seeks to join is not a polity (the S322 R5 a note; as Deseret, X1600) (S365)',
     reason_zh='于B2检验（S363 C023；D7 a）。共管之俄勒冈地区（A0938）威拉米特河谷之移民于尚普格通过《组织法》（1843年5月2日），设行政委员会，1845年起设总督、议会与法院；该法仅施行'
     '“至美利坚合众国将其管辖延伸至我等之时”，政府其后让位于俄勒冈领地（1848—1849年）。仅自称为其欲加入之国家之一单位之政府不构成政权（S322 R5 a注；同德塞雷特，X1600）（S365）',
     source=ST)
REC_(name_en='Republic of Indian Stream (1832 – 1835)', name_zh='印第安溪共和国（1832—1835年）', start=1832, end=1835, start_precision=XA,
     end_precision=XA, outcome='i1', related_polity_id=USA,
     reason_en='Tested in B2 (S363 C033; D7 a). About 300 settlers of the land claimed by both New Hampshire and Lower Canada adopted a constitution '
     '(9 July 1832) with an assembly, council, courts and militia and rebuffed the Coös sheriff for a year (1834–1835), until they accepted '
     'annexation by New Hampshire under the threat of its militia (5 August 1835). The constitution claimed "all the powers of a free, sovereign and '
     'independent state, so far as it relates to our own internal government till such time as we can ascertain to what government we properly '
     'belong": internal self-government pending its assignment to one of two states, with no external sovereignty claimed, is not a polity (I1; the '
     'S322 R5 a note). Under D7 b it would be added for 1832–1835 (S365)',
     reason_zh='于B2检验（S363 C033；D7 a）。新罕布什尔与下加拿大均主张之土地上约三百名移民通过宪法（1832年7月9日），设议会、参事会、法院与民兵，并抵制科斯县治安官达一年（1834—1835年），'
     '至在新罕布什尔民兵威胁下接受并入（1835年8月5日）。宪法所称为“就我等内部治理而言，行使自由、主权与独立国家之一切权力，至我等能确定所属之政府为止”：仅于确定归属两国之一以前自行'
     '内部治理、不主张对外主权者不构成政权（I1；S322 R5 a注）。若取D7 b，将列入1832—1835年（S365）', source=ST)
REC_(name_en='Red River provisional government (December 1869 – August 1870)', name_zh='红河临时政府（1869年12月—1870年8月）', start=1869, end=1870,
     start_precision=XA, end_precision=XA, outcome='i1', related_polity_id=GBR,
     reason_en='Tested in B2 (S363 C036; D7 a). After the Hudson\'s Bay Company\'s rule lapsed and before the transfer of Rupert\'s Land to Canada (A0928), '
     'Louis Riel\'s Métis set up a provisional government at Fort Garry (8 December 1869), called a convention of English and French parishes, tried '
     'and shot Thomas Scott and negotiated the Manitoba Act (1870); Riel withdrew before Wolseley\'s expedition (24 August 1870). It professed '
     'allegiance to the Crown and sought entry into Canada as a province: a regime that claims a place in another state is not a polity (I1; the '
     'S352 R2 a and S322 R5 a notes), and it held the settlement for under nine months (I3) (S365)',
     reason_zh='于B2检验（S363 C036；D7 a）。哈德逊湾公司之统治失效后、鲁珀特地移交加拿大（A0928）以前，路易·瑞尔之梅蒂斯人于加里堡设临时政府（1869年12月8日），召集英法两语教区大会，'
     '审判并枪决托马斯·斯科特，谈成《马尼托巴法》（1870年）；沃尔斯利远征军到达前瑞尔撤离（1870年8月24日）。其宣称效忠英王并求以省之身份加入加拿大：主张于他国中占一席之政权不构成'
     '政权（I1；S352 R2 a与S322 R5 a注），且据有定居点不足九个月（I3）（S365）', source=X2(W, CAW))

# ------------------------------------------------------------------ 11. administrations (W10; D8 a)
AD = []
def ADM(**k):
    k.setdefault('certainty', CT); k.setdefault('start_precision', XA); k.setdefault('end_precision', XA)
    AD.append(d.add_administration(**k))
SA = X2(W, TSW, WSU)
EB = f'{ENG};{CWE};{GBR}'
ADM(name_en='Colony of Virginia (1607–1776)', name_zh='弗吉尼亚殖民地（1607—1776年）', type='colony', start=1607, end=1776, admin_polity_ids=EB,
    native_polity_id=POW, present_day_codes='USA', wikidata='Q1070529', source=SA,
    note_en='W10 (S365; X1598; D8 a): from Jamestown (1607) under the Virginia Company, a royal colony from 1624 with the House of Burgesses (1619); '
            'the Powhatan land after the treaty of 1646 (P02465) as tributary towns under the colony, until the declaration of independence (1776). '
            'Counted with the Kingdom of England, the Commonwealth (1649–1660) and from 1707 Great Britain.',
    note_zh='W10（S365；X1598；D8 a）：自弗吉尼亚公司之詹姆斯敦（1607年）起，1624年起为王室殖民地，设下议院（1619年）；1646年条约后之波瓦坦土地（P02465）为殖民地治下之纳贡城镇，'
            '至宣布独立（1776年）止。计入英格兰王国、共和国（1649—1660年）及1707年起之大不列颠。')
ADM(name_en='Plymouth Colony and Massachusetts Bay (1620–1776)', name_zh='普利茅斯殖民地与马萨诸塞湾（1620—1776年）', type='colony', start=1620, end=1776,
    admin_polity_ids=EB, native_polity_id=WAM, present_day_codes='USA', wikidata='Q1191350', source=SA,
    note_en='W10 (S365; X1598; D8 a): the Pilgrims\' Plymouth Colony (1620) and the Massachusetts Bay Colony (1630), joined in the Province of '
            'Massachusetts Bay (1691) after the Dominion of New England (1686–1689); the Wampanoag land after the Taunton agreement (1671, P02467) and '
            'King Philip\'s War, until the declaration of independence (1776).',
    note_zh='W10（S365；X1598；D8 a）：清教徒之普利茅斯殖民地（1620年）与马萨诸塞湾殖民地（1630年），新英格兰自治领（1686—1689年）后合为马萨诸塞湾省（1691年）；陶顿协议（1671年，'
            'P02467）与菲利普王战争后之万帕诺亚格土地，至宣布独立（1776年）止。')
ADM(name_en='Colony of Rhode Island and Providence Plantations (1636–1776)', name_zh='罗得岛与普罗维登斯种植园殖民地（1636—1776年）', type='colony',
    start=1636, end=1776, admin_polity_ids=EB, native_polity_id=NAR, present_day_codes='USA', wikidata='Q2335224', source=SA,
    note_en='W10 (S365; X1598; D8 a): Roger Williams\'s Providence (1636) and the towns on Narragansett Bay, chartered in 1644 and 1663; the '
            'Narragansett land after the treaty of 1645 (P02468) and King Philip\'s War, until the declaration of independence (1776).',
    note_zh='W10（S365；X1598；D8 a）：罗杰·威廉斯之普罗维登斯（1636年）及纳拉甘西特湾诸镇，1644与1663年获特许；1645年条约（P02468）与菲利普王战争后之纳拉甘西特土地，至宣布独立'
            '（1776年）止。')
ADM(name_en='The other English and British colonies of the Atlantic seaboard (1623–1776)', name_zh='大西洋沿岸其他英格兰与英国殖民地（1623—1776年）',
    type='colony', start=1623, end=1776, admin_polity_ids=EB, present_day_codes='USA', wikidata='Q179997', source=SA,
    note_en='W10 (S365; X1598; D8 a): New Hampshire (1623), Maryland (1634), Connecticut (1636) and New Haven, New York and New Jersey taken from New '
            'Netherland (1664; A0918), Delaware, Pennsylvania (1681), the Carolinas (1663) and Georgia (1732), the rest of the Thirteen Colonies, '
            'until the declaration of independence (1776).',
    note_zh='W10（S365；X1598；D8 a）：新罕布什尔（1623年）、马里兰（1634年）、康涅狄格（1636年）与纽黑文、取自新尼德兰之纽约与新泽西（1664年；A0918）、特拉华、宾夕法尼亚（1681年）、'
            '卡罗来纳（1663年）与佐治亚（1732年），即十三殖民地之其余部分，至宣布独立（1776年）止。')
ADM(name_en='Dominion of Canada before the Statute of Westminster (1867–1931)', name_zh='《威斯敏斯特法》前之加拿大自治领（1867—1931年）', type='colony',
    start=1867, end=1931, admin_polity_ids=GBR, present_day_codes='CAN', source=X2(W, CAW, WSC),
    note_en='W10 (S365; D8 a): the federation of 1 July 1867 under the British North America Act, with Rupert\'s Land (1870), British Columbia (1871), '
            'Prince Edward Island (1873) and the Arctic islands (1880), self-governing, but Britain conducted its foreign relations until the Statute '
            'of Westminster took effect (11 December 1931; I2 T1, S62), when Canada (P01029) begins; counted with the United Kingdom (§7b D2), as '
            'A0219 and A0800.',
    note_zh='W10（S365；D8 a）：依《英属北美法》于1867年7月1日成立之联邦，并入鲁珀特地（1870年）、不列颠哥伦比亚（1871年）、爱德华王子岛（1873年）与北极群岛（1880年），内政自治，'
            '然外交由英国主持，至《威斯敏斯特法》生效（1931年12月11日；I2 T1，S62）、加拿大（P01029）开始为止；计入联合王国（§7b D2），同A0219与A0800。')
ADM(name_en='Newfoundland Colony (1610–1907)', name_zh='纽芬兰殖民地（1610—1907年）', type='colony', start=1610, end=1907, admin_polity_ids=EB,
    present_day_codes='CAN', wikidata='Q2984260', source=X2(W, CAW),
    note_en='W10 (S365; X1598; D8 a): from the Cuper\'s Cove colony (1610) and the fishing stations, a crown colony from 1824 with representative '
            '(1832) and responsible government (1855), Labrador attached; the French Plaisance (1662–1713) was part of New France; until it became a '
            'dominion (26 September 1907).',
    note_zh='W10（S365；X1598；D8 a）：自库珀斯湾殖民地（1610年）与诸渔站起，1824年起为王室殖民地，1832年设代议、1855年设责任政府，兼辖拉布拉多；法属普莱桑斯（1662—1713年）属新法兰西；'
            '至成为自治领（1907年9月26日）止。')
ADM(name_en='Dominion of Newfoundland and the Commission of Government (1907–1949)', name_zh='纽芬兰自治领与托管政府（1907—1949年）', type='colony',
    start=1907, end=1949, admin_polity_ids=GBR, present_day_codes='CAN', wikidata='Q38610', source=X2(W, CAW, WSC),
    note_en='W10 (S365; X1602; D8 a): a dominion that never adopted the Statute of Westminster, governed from 16 February 1934 by a Commission '
            'appointed by and answerable to the British government, until it joined Canada as its tenth province (31 March 1949).',
    note_zh='W10（S365；X1602；D8 a）：从未采纳《威斯敏斯特法》之自治领，1934年2月16日起由英国政府任命并对其负责之委员会治理，至作为第十省加入加拿大（1949年3月31日）止。')
ADM(name_en='Colonies of Vancouver Island and British Columbia (1849–1871)', name_zh='温哥华岛与不列颠哥伦比亚殖民地（1849—1871年）', type='colony',
    start=1849, end=1871, admin_polity_ids=GBR, present_day_codes='CAN', wikidata='Q918861', source=X2(W, CAW),
    note_en='W10 (S365; X1598; D8 a): the Colony of Vancouver Island (1849) and the mainland Colony of British Columbia (1858), united in 1866, until '
            'British Columbia joined Canada (20 July 1871).', note_zh='W10（S365；X1598；D8 a）：温哥华岛殖民地（1849年）与大陆之不列颠哥伦比亚殖民地（1858年），'
            '1866年合并，至不列颠哥伦比亚加入加拿大（1871年7月20日）止。')
ADM(name_en='Oregon Country under joint occupation (1818–1846)', name_zh='共同占领之俄勒冈地区（1818—1846年）', type='condominium', start=1818, end=1846,
    admin_polity_ids=f'{GBR};{USA}', present_day_codes='USA;CAN', wikidata='Q388164', source=X2(W, TSW, WSU),
    note_en='W10 (S365; D8 a): the land west of the Rockies between 42° N and 54°40′ N, open to both powers by the Treaty of 1818, administered in '
            'practice by the Hudson\'s Bay Company from Fort Vancouver and, for the American settlers, by the Provisional Government (1843, X1621), '
            'until the Oregon Treaty divided it at the 49th parallel (15 June 1846). D8 b: no row (counted to nobody).',
    note_zh='W10（S365；D8 a）：落基山以西、北纬42度至54度40分之间之土地，依1818年条约向两国开放，实际由哈德逊湾公司自温哥华堡管理，美国移民则由临时政府（1843年，X1621）管理，'
            '至《俄勒冈条约》以北纬49度分割（1846年6月15日）止。D8 b：不设条目（不计入任何政权）。')
ADM(name_en='Saint Pierre and Miquelon under France (1763–)', name_zh='法属圣皮埃尔和密克隆（1763年—）', type='colony', start=1763, admin_polity_ids=FR_CHAIN,
    present_day_codes='SPM', wikidata='Q34617', source=X2(W, CAW), end_precision='',
    note_en='W10 (S365; X1600; D8 a): the islands left to France by the Treaty of Paris (1763) for its fishermen, taken by Britain in 1778–1783 and '
            '1793–1816, French again from 1816, an overseas territory (1946), department (1976) and collectivity (1985, 2003) to the present. Counted '
            'with the French states in turn.',
    note_zh='W10（S365；X1600；D8 a）：《巴黎和约》（1763年）留予法国渔民之群岛，1778—1783年与1793—1816年为英国所占，1816年起复归法国，先后为海外领地（1946年）、省（1976年）与集体'
            '（1985、2003年）至今。依次计入各法国政权。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21)
for pid_, name, rel_, q, nen, nzh in [
        (USA, 'United States of America', 'same', 'Q30', 'Layers 1776–2024; the layers of 1941–1947 include wartime bases and occupations (date_check: none)',
         '1776—2024年图层；1941—1947年图层含战时基地与占领地（date_check：无）'),
        (VER, 'Vermont Republic', 'same', 'Q1649602', 'One layer 1783–1790 (27.9) (date_check: start +6, end −1)', '1783—1790年一个图层（27.9）（date_check：'
         '起始+6，终止−1）'),
        (TEX, 'Republic of Texas', 'same', 'Q170588', 'One layer 1836–1845 (374.4) (date_check: end −1)', '1836—1845年一个图层（374.4）（date_check：终止−1）'),
        (CSA, 'Confederate States of America', 'same', 'Q81931', 'Layers 1861–1865, shrinking from 1,709.9 to 1,084.7', '1861—1865年图层，自1,709.9缩至1,084.7'),
        (CAN, 'Canada', 'same', 'Q16', 'Layers 1932–2024 (date_check: start +1)', '1932—2024年图层（date_check：起始+1）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 13. flags (§7c): Commons files on the enwiki pages (imageinfo checked)
USF = [(1776, 1777, 'Flag of the United States (1776–1777).svg', 'attested', PB, 'The Continental Colours (Grand Union Flag), raised in January 1776 and '
        'used until the Flag Resolution', '大陆旗（大联合旗），1776年1月升起，使用至《国旗决议》'),
       (1777, 1795, 'Flag of the United States (1777–1795).svg', 'official', CT, '13 stars and 13 stripes, Flag Resolution of 14 June 1777', '13星13条，'
        '1777年6月14日《国旗决议》')]
for y0, y1, n in [(1795, 1818, 15), (1818, 1819, 20), (1819, 1820, 21), (1820, 1822, 23), (1822, 1836, 24), (1836, 1837, 25), (1837, 1845, 26),
                  (1845, 1846, 27), (1846, 1847, 28), (1847, 1848, 29), (1848, 1851, 30), (1851, 1858, 31), (1858, 1859, 32), (1859, 1861, 33),
                  (1861, 1863, 34), (1863, 1865, 35), (1865, 1867, 36), (1867, 1877, 37), (1877, 1890, 38), (1890, 1891, 43), (1891, 1896, 44),
                  (1896, 1908, 45), (1908, 1912, 46), (1912, 1959, 48), (1959, 1960, 49)]:
    st = '15 stars and 15 stripes (Flag Act of 1794)' if n == 15 else f'{n} stars, a star added for each new state (Flag Act of 1818)'
    sz = '15星15条（1794年《国旗法》）' if n == 15 else f'{n}星，每增一州添一星（1818年《国旗法》）'
    USF.append((y0, y1, f'Flag of the United States ({y0}–{y1}).svg', 'official', CT, st, sz))
USF.append((1960, '', 'Flag of the United States.svg', 'official', CT, '50 stars, from 4 July 1960', '50星，1960年7月4日起'))
for s_, e_, f_, evd, cert, nen, nzh in USF:
    d.add_flag(USA, start=s_, end=e_, commons_file=f_, evidence=evd, source=SU, name_en='Flag of the United States', name_zh='美国国旗', certainty=cert,
               note_en=nen, note_zh=nzh)
for pid_, s_, e_, f_, en, zh, evd, cert, nen, nzh in [
        (TEX, 1836, 1839, 'Flag of the Republic of Texas (1836–1839).svg', 'Burnet Flag', '伯内特旗', 'official', CT, 'A gold star on azure, adopted by '
         'Congress on 10 December 1836 (WorldStatesmen: to 25 January 1839)', '蔚蓝底金星，1836年12月10日国会采用（WorldStatesmen：至1839年1月25日）'),
        (TEX, 1839, 1846, 'Flag of Texas.svg', 'Lone Star Flag', '孤星旗', 'official', CT, 'Adopted 25 January 1839', '1839年1月25日采用'),
        (CSA, 1861, 1863, 'Flag of the Confederate States (1861–1863).svg', 'Stars and Bars', '星条旗（联盟国第一面国旗）', 'official', CT, 'The first '
         'national flag of 4 March 1861; the stars grew from 7 to 13 in 1861 (versions not entered: same start year)', '1861年3月4日之第一面国旗；1861年间'
         '星数自7增至13（各版本同年开始，不另录）'),
        (CSA, 1863, 1865, 'Flag of the Confederate States (1863–1865).svg', 'Stainless Banner', '纯白旗', 'official', CT, 'The second national flag, '
         'Flag Act of 1 May 1863', '第二面国旗，1863年5月1日《国旗法》'),
        (CSA, 1865, 1865, 'Flag of the Confederate States (1865).svg', 'Blood-Stained Banner', '染血旗', 'official', CT, 'The third national flag, '
         'Flag Act of 4 March 1865', '第三面国旗，1865年3月4日《国旗法》'),
        (CAN, 1931, 1957, 'Flag of Canada (1921–1957).svg', 'Canadian Red Ensign', '加拿大红船旗', 'official', PB, 'The Red Ensign with the arms of 1921, '
         'authorised for government use abroad (1924) and on federal buildings (1945); the Royal Union Flag stayed the official flag until 1965 (D9 a)',
         '附1921年国徽之红船旗，获准用于政府海外场合（1924年）及联邦建筑（1945年）；皇家联合旗至1965年仍为正式国旗（D9 a）'),
        (CAN, 1957, 1965, 'Flag of Canada (1957–1965).svg', 'Canadian Red Ensign', '加拿大红船旗', 'official', PB, 'The Red Ensign with the arms as '
         'redrawn in 1957 (WorldStatesmen: 8 October 1957 – 15 February 1965) (D9 a)', '附1957年重绘国徽之红船旗（WorldStatesmen：1957年10月8日—1965年'
         '2月15日）（D9 a）'),
        (CAN, 1965, '', 'Flag of Canada.svg', 'Flag of Canada', '加拿大国旗', 'official', CT, 'The Maple Leaf flag, proclaimed 15 February 1965',
         '枫叶旗，1965年2月15日公布')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence=evd, source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 14. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
RT = {
  USA: [CC(g('C', 'Atlantic farm and trade economy; Continental currency collapsed.', '大西洋农业与贸易经济；大陆币崩溃。'),
           g('B', 'Won Saratoga; with France, held Britain off.', '赢得萨拉托加；联合法国抵挡英国。'),
           g('A', 'Declaration of Independence shaped later revolutions.', '《独立宣言》影响后世诸革命。'), OR,
           g('C', 'Congress without taxing power; states\' requisitions.', '国会无征税权；依赖各州摊派。'),
           g('B', 'Literate farmers with wide landholding; slavery.', '识字之自耕农，土地广泛持有；奴隶制。')),
        CC(g('C', 'Postwar depression; state trade barriers.', '战后萧条；各州贸易壁垒。'),
           g('D', 'Tiny army; Shays\' Rebellion; British forts kept.', '军队极小；谢斯起义；英军保留边境要塞。'),
           g('B', 'The Federalist Papers; Northwest Ordinance\'s principles.', '《联邦党人文集》；《西北法令》之原则。'), OR,
           g('C', 'Articles: no executive or revenue of its own.', '《邦联条例》：无行政首长与自有财源。'),
           g('B', 'Land Ordinance reserved school lots; slavery barred northwest.', '《土地法令》预留学校用地；西北禁奴。')),
        CC(g('B', 'Hamilton\'s funding and the First Bank; neutral Atlantic trade.', '汉密尔顿之公债与第一银行；中立之大西洋贸易。'),
           g('C', 'Won the Northwest Indian War; Quasi-War at sea.', '赢得西北印第安战争；海上准战争。'),
           g('B', 'Webster\'s speller; a republican press.', '韦伯斯特拼字书；共和派报刊。'),
           g('B', 'Whitney\'s cotton gin (1793).', '惠特尼之轧棉机（1793年）。'),
           g('S', 'The federal Constitution and Bill of Rights, models for later republics.', '联邦宪法与《权利法案》，为后世共和国之典范。'),
           g('B', 'Widespread land and literacy among whites; slavery.', '白人中土地与识字普遍；奴隶制。')),
        CC(g('A', 'Cotton exports, canals and the market revolution.', '棉花出口、运河与市场革命。'),
           g('B', 'Took Florida; defeated Mexico, 1846–1848.', '取得佛罗里达；1846—1848年击败墨西哥。'),
           g('B', 'Cooper, Poe, Emerson: the American Renaissance.', '库珀、爱伦·坡、爱默生：美国文艺复兴。'),
           g('A', 'Steamboats, Morse\'s telegraph (1844), interchangeable parts.', '汽船、莫尔斯电报（1844年）、可互换零件。'),
           g('A', 'Two-party system; peaceful transfers; white manhood suffrage.', '两党制；和平交接；白人男子普选。'),
           g('B', 'Common schools in the North; Indian removal; slavery.', '北方公立学校；印第安人迁移；奴隶制。')),
        CC(g('A', 'Railways and California gold; second industrial economy.', '铁路与加利福尼亚黄金；第二大工业经济体。'),
           g('C', 'Small regular army; no major war.', '常备军规模小；无大战。'),
           g('B', 'Uncle Tom\'s Cabin; Leaves of Grass.', '《汤姆叔叔的小屋》；《草叶集》。'),
           g('A', 'McCormick\'s reaper, Colt\'s revolver, the elevator.', '麦考密克收割机、柯尔特左轮、电梯。'),
           g('B', 'Compromises failed; Dred Scott; secession.', '妥协失败；德雷德·斯科特案；南方脱离。'),
           g('B', 'Free schools and mass immigration; four million enslaved.', '免费学校与大规模移民；四百万人受奴役。')),
        CC(g('A', 'Northern industry outproduced the South; greenbacks and national banks.', '北方工业产量压倒南方；绿钞与国民银行。'),
           g('A', 'Raised two million soldiers; ironclads and railways.', '征兵二百万；铁甲舰与铁路。'),
           g('B', 'Gettysburg Address; Emancipation Proclamation.', '葛底斯堡演说；《解放奴隶宣言》。'),
           g('A', 'Monitor ironclad, repeating rifles, military telegraph.', '“监视者”号铁甲舰、连发步枪、军用电报。'),
           g('B', 'Kept the Union; habeas corpus suspended.', '保住联邦；暂停人身保护令。'),
           g('C', 'About 620,000 dead; four million freed.', '约六十二万人死亡；四百万人获自由。')),
        CC(g('A', 'Transcontinental railroad (1869); industrial boom; Panic of 1873.', '横贯大陆铁路（1869年）；工业繁荣；1873年恐慌。'),
           g('C', 'Demobilised army; Plains wars.', '复员之军队；平原战争。'),
           g('B', 'Twain and Whitman; the Reconstruction amendments.', '马克·吐温与惠特曼；重建修正案。'),
           g('A', 'Air brake, typewriter, Bell\'s telephone (1876).', '空气制动器、打字机、贝尔电话（1876年）。'),
           g('B', 'Reconstruction amendments; impeachment; disputed 1876 election.', '重建修正案；弹劾；1876年选举争议。'),
           g('B', 'Freedmen\'s schools; Black suffrage, later rolled back.', '自由民学校；黑人选举权，后遭剥夺。')),
        CC(g('A', 'Largest industrial output by the 1890s; Standard Oil, steel.', '1890年代工业产量居世界首位；标准石油、钢铁。'),
           g('C', 'Small army after the Plains wars; the new steel navy.', '平原战争后军队规模小；新建钢铁海军。'),
           g('B', 'Twain and James; the Chicago skyscraper.', '马克·吐温与亨利·詹姆斯；芝加哥摩天楼。'),
           g('S', 'Edison\'s electric light and power; the telephone network.', '爱迪生之电灯与电力；电话网络。'),
           g('B', 'Patronage; the Pendleton civil-service act (1883).', '分肥制；《彭德尔顿文官法》（1883年）。'),
           g('B', 'Mass schooling; urban slums; Jim Crow laws.', '大众教育；城市贫民窟；吉姆·克劳法。')),
        CC(g('A', 'Largest economy; creditor nation after 1918; the 1929 crash.', '最大经济体；1918年后为债权国；1929年股灾。'),
           g('A', 'Beat Spain (1898); American Expeditionary Forces in France (1918).', '击败西班牙（1898年）；美国远征军赴法（1918年）。'),
           g('A', 'Hollywood films and jazz spread worldwide.', '好莱坞电影与爵士乐风行世界。'),
           g('S', 'Ford\'s assembly line (1913); the Wright brothers\' aeroplane.', '福特之流水线（1913年）；莱特兄弟之飞机。'),
           g('A', 'Progressive reforms; the Federal Reserve; women\'s suffrage (1920).', '进步主义改革；联邦储备体系；妇女选举权（1920年）。'),
           g('B', 'High wages and high schools; Depression unemployment of a quarter.', '高工资与中学普及；大萧条时四分之一失业。')),
        CC(g('S', 'Arsenal of democracy; the Bretton Woods system (1944).', '民主国家兵工厂；布雷顿森林体系（1944年）。'),
           g('S', 'Won a two-ocean war; the atomic bomb.', '赢得两洋战争；原子弹。'),
           g('A', 'Hollywood\'s golden age; swing; refugee scholars.', '好莱坞黄金时代；摇摆乐；流亡学者。'),
           g('S', 'Manhattan Project, radar, ENIAC.', '曼哈顿计划、雷达、ENIAC计算机。'),
           g('A', 'New Deal agencies; wartime mobilisation under law.', '新政机构；依法进行战时动员。'),
           g('A', 'Social Security Act (1935); the GI Bill (1944).', '《社会保障法》（1935年）；《退伍军人权利法》（1944年）。')),
        CC(g('S', 'The dollar system; the Marshall Plan; a third of world output.', '美元体系；马歇尔计划；占世界产出三分之一。'),
           g('S', 'NATO and Pacific alliances; nuclear superpower.', '北约与太平洋同盟；核超级大国。'),
           g('S', 'American films, music and universities shaped a global culture.', '美国电影、音乐与大学塑造全球文化。'),
           g('S', 'Transistor, Moon landing, ARPANET.', '晶体管、登月、阿帕网。'),
           g('A', 'Civil Rights Acts; Watergate resolved by law.', '《民权法》；水门事件依法解决。'),
           g('A', 'Mass higher education; Medicare (1965).', '高等教育普及；联邦医疗保险（1965年）。')),
        CC(g('S', 'The dollar the reserve currency; leading technology firms.', '美元为储备货币；领先之科技企业。'),
           g('S', 'Bases and fleets worldwide; Gulf, Afghanistan and Iraq wars.', '基地与舰队遍布全球；海湾、阿富汗与伊拉克战争。'),
           g('A', 'Internet platforms, films and universities.', '互联网平台、电影与大学。'),
           g('S', 'The web\'s commercial growth, smartphones, AI models.', '万维网商业化、智能手机、人工智能模型。'),
           g('A', 'Federal constitutional order; high rule-of-law indices.', '联邦宪政秩序；法治指数较高。'),
           g('A', 'HDI about 0.93; life expectancy below other rich states.', '人类发展指数约0.93；预期寿命低于其他富国。'))],
  VER: [CC(OR, g('C', 'Militia at Bennington, 1777.', '1777年本宁顿之民兵。'), OR, OR,
           g('C', 'Council of Safety governing by emergency.', '安全委员会以紧急方式执政。'), OR),
        CC(g('C', 'Frontier farming; its own copper coins (1785).', '边疆农业；自铸铜币（1785年）。'),
           g('C', 'Militia held its land against New York.', '民兵守土以抗纽约。'),
           g('C', 'Constitution of 1777 barred adult slavery.', '1777年宪法禁止成年奴隶制。'), OR,
           g('B', 'Written constitution; yearly elected governor and assembly.', '成文宪法；每年选举之州长与议会。'),
           g('B', 'Town schools; no adult slavery.', '城镇学校；无成年奴隶制。'))],
  TEX: [CC(g('C', 'Cotton and cattle; paper money and debts.', '棉花与牛；纸币与债务。'),
           g('C', 'Won San Jacinto; repelled the raids of 1842.', '赢得圣哈辛托；击退1842年之袭击。'), OR, OR,
           g('C', 'Constitution of 1836; chronic insolvency.', '1836年宪法；长期财政困窘。'),
           g('C', 'Land grants to settlers; slavery protected.', '向移民授地；奴隶制受保护。'))],
  CSA: [CC(g('D', 'Blockade; inflation over 9,000%.', '封锁；通胀逾九千个百分点。'),
           g('B', 'Lee\'s victories to 1863, then defeat.', '1863年前李之胜利，其后战败。'), OR,
           g('C', 'Submarine Hunley; ironclad Virginia.', '“亨利”号潜艇；“弗吉尼亚”号铁甲舰。'),
           g('C', 'Permanent constitution; state-rights quarrels; conscription.', '永久宪法；州权争执；征兵。'),
           g('D', 'Slavery; bread riots of 1863.', '奴隶制；1863年面包暴动。'))],
  CAN: [CC(g('B', 'Depression, then wartime industry.', '大萧条，其后为战时工业。'),
           g('B', 'Large Atlantic escort navy; Juno Beach (1944).', '大西洋护航海军规模庞大；朱诺海滩（1944年）。'), OR,
           g('C', 'Wartime industry; National Research Council.', '战时工业；国家研究委员会。'),
           g('A', 'Stable parliamentary government; peaceful elections.', '稳定之议会政府；和平选举。'),
           g('B', 'Unemployment insurance (1940); family allowance (1944).', '失业保险（1940年）；家庭津贴（1944年）。')),
        CC(g('A', 'Resource and manufacturing growth; the Auto Pact (1965).', '资源与制造业增长；《汽车协定》（1965年）。'),
           g('C', 'NATO forces; UN peacekeeping from Suez (1956).', '北约部队；自苏伊士（1956年）起之联合国维和。'),
           g('B', 'Expo 67; the Quiet Revolution in Quebec.', '1967年世博会；魁北克平静革命。'),
           g('B', 'CANDU reactor; Canadarm (1981).', 'CANDU反应堆；加拿大臂（1981年）。'),
           g('A', 'Stable parliamentary rule; bilingual federal state.', '稳定之议会统治；双语联邦国家。'),
           g('A', 'Medicare (1966); public pensions.', '全民医保（1966年）；公共养老金。')),
        CC(g('A', 'G7 member; NAFTA trade.', '七国集团成员；北美自贸协定贸易。'),
           g('C', 'NATO missions; Afghanistan (2001–2014).', '北约任务；阿富汗（2001—2014年）。'),
           g('B', 'The Charter cited by courts abroad.', '《宪章》为外国法院所援引。'),
           g('B', 'BlackBerry; deep-learning research.', '黑莓手机；深度学习研究。'),
           g('A', 'Charter of Rights; high rule-of-law indices.', '《权利宪章》；法治指数高。'),
           g('A', 'HDI about 0.94; universal health care.', '人类发展指数约0.94；全民医疗。'))]}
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
assert REC == ['X1619', 'X1620', 'X1621', 'X1622', 'X1623'], REC
assert AD == [f'A{n:04d}' for n in range(930, 940)], AD
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside span', r))
print(f'S365: rulers set {N_SET}, added {N_ADD}, deleted {N_DEL}; phases', {p: len(v) for p, v in PH.items()}, '; events', len(EV_IDS),
      f'({EV_IDS[0]}–{EV_IDS[-1]}); records', REC, '; administrations', AD, '; labels:',
      {p: [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(p)] for p in ALL})
d.save()
