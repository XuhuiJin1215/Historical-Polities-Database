"""S296 — S3-G12-B12: Egypt from 1922, Libya from 1951 and Sudan from 1956 — the Kingdom of Egypt (P01086), the Republic of Egypt
(P01144), the Arab Republic of Egypt with the United Arab Republic (P01156), the Kingdom of Libya (P01143), the Libyan Arab Jamahiriya
(P01222), the State of Libya (P01356) and the Republic of the Sudan (P01149); the Government of Peace and Unity (S284 C093) added; Sanusi
Cyrenaica (C080) and the Tripolitanian Republic (C087) recorded; administrations (W10) of British Egypt (1882–1922), the Anglo-Egyptian
Sudan, Italian, British and French Libya, Israeli Sinai and the Aouzou Strip; the G12 close. Standards v1.59.
Every ruler row checked against English Wikipedia (the lists named in the sources; read in the built-in browser through the API,
2026-11-24) and against WorldStatesmen ("Egypt", "Libya", "The Sudan"; built-in browser). Office changes after June 2026 checked by web
search (no change in Egypt, Libya or Sudan to November 2026).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, one added polity, administrations (W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-24), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-24 (S296). Report notes/sessions/2026-11-24-S296-G12-B12.md. Template: changes/S295_G12_B11.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Egypt 1922–1923 (before the constitution of 19 April 1923): 'a' a constitutional monarchy from 1922 (the council of ministers
     under a prime minister, the constitution an event) | 'b' an autocratic phase 1922–1923, Sarwat and Nasim deleted.
  D2 Egypt's government types: 'a' military 1952–1956 (the RCC), one-party 1956–1976 (the Liberation Rally, the National Union, the
     ASU), presidential 1976–2011, military 2011–2012 (SCAF), presidential 2012–2013, provisional 2013–2014, presidential from 2014;
     heads of government only for 1958–1976 | 'b' one-party 1953–1976 (no military phase; Nasser's RCC years one-party).
  D3 Sudan 1989–2019: 'a' a military regime throughout (Bashir's RCC-NS, then his presidency backed by the army; the Interim National
     Constitution of 2005 a phase boundary) | 'b' military 1989–1993, presidential 1993–2019 (the dominant National Congress).
  D4 The Government of Peace and Unity (RSF, Nyala, from 2025): 'a' a polity of its own under the S217 R3 a note (its own transitional
     constitution and Presidential Council, governing Darfur and West Kordofan for over a year) | 'b' a phase of the Sudan with
     rival_claimant rows (Hemedti, al-Ta'ishi).
  D5 The Tripolitanian Republic and al-Baruni's governments (1911–1922): 'a' recorded i3 | 'b' added 1918–1922.
  D6 The Kingdom of Libya: 'a' one phase 1951–1969 (the federal and unitary years together; 1963–1969 would be a six-year phase
     without a mandatory boundary) | 'b' two phases at the abolition of the federation (1963), the second a rare short phase.
  D7 Petubastis III (c. 522–520 BCE, carried from S286 to the G12 close): 'a' recorded i3 | 'b' added as a polity (tier B).
Run from the repo root:  python changes/S296_G12_B12.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S296')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
KEG, REG_, ARE, KLY, JAM, SOL, SUD = 'P01086', 'P01144', 'P01156', 'P01143', 'P01222', 'P01356', 'P01149'
EGO, MAH, SYR, SSD, ISR, GBR, ITA, FR_4, OTT = 'P00924', 'P01041', 'P01116', 'P01354', 'P01133', 'P00859', 'P00870', 'P01115', 'P00621'
TAG = ('S3-G12-B12 (S296): ', 'S3-G12-B12（S296）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    EG=('enwiki_egypt_g12b12', 'English Wikipedia, "List of presidents of Egypt", "List of prime ministers of Egypt", "Kingdom of Egypt", '
        '"Republic of Egypt (1953–1958)", "United Arab Republic", "Egypt", "Demographics of Egypt", "Egyptian revolution of 1952", '
        '"Revolutionary Command Council (Egypt)", "Flag of Egypt" (read through the API in the built-in browser, S296)',
        'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Egypt',
        'Fuad I king 15 March 1922–28 April 1936; Farouk to 26 July 1952; Fuad II to 18 June 1953. Prime ministers: Sarwat 1 March 1922 … '
        'Hilaly 22–23 July 1952, Ali Maher 23 July–7 September 1952, Naguib 7 September 1952–25 February 1954, Nasser 18 April 1954–29 '
        'September 1962, Ali Sabri to 3 October 1965, Mohieddin to 10 September 1966, Sulayman to 19 June 1967, Nasser to 28 September 1970, '
        'Fawzi 21 October 1970–16 January 1972, Aziz Sedky to 26 March 1973, Sadat to 25 September 1974, Hegazy to 16 April 1975, Salem to '
        '2 October 1978. Presidents: Naguib 18 June 1953–14 November 1954; Nasser chairman of the RCC to 23 June 1956, president to 28 '
        'September 1970; Sadat (acting 28 September–15 October 1970) to 6 October 1981; Abu Taleb interim to 14 October 1981; Mubarak to 11 '
        'February 2011; Tantawi chairman of SCAF to 30 June 2012; Morsi to 3 July 2013; Mansour interim 4 July 2013–8 June 2014; Sisi. '
        'Censuses 14.18 million (1927), 18.97 (1947), 26.09 (1960), 30.08 (1966), 36.63 (1976), 59.31 (1996), 94.80 (2017).'),
    WE=('worldstatesmen_egypt_g12b12', 'WorldStatesmen, "Egypt" (B. Cahoon; Egypt.html, read in the built-in browser, S296)', 'https://www.worldstatesmen.org/Egypt.html',
        'Independent list: Fuad I 16 March 1922–28 April 1936; Faruq I to 26 July 1952 (regents Ali Mahir 28 April–8 May 1936, Prince '
        'Muhammad Ali 8 May 1936–29 July 1937); Ahmad Fuad II 26 July 1952–18 June 1953 (regent Amir Muhammad Abdul Moneim 5 August 1952–18 '
        'June 1953). Chairmen of the RCC: Nasser 23 July–25 August 1952, Naguib 25 August 1952–25 February 1954 and 8 March–14 November 1954, '
        'Nasser 14 November 1954–25 June 1956. Presidents and prime ministers with the dates of enwiki within days (Nasser president 25 June '
        '1956; Sadat interim to 17 October 1970). Flags: 10 December 1923–8 April 1958, UAR 8 April 1958–2 March 1972, 2 March 1972–4 October '
        '1984, adopted 4 October 1984.'),
    LY=('enwiki_libya_g12b12', 'English Wikipedia, "List of heads of state of Libya", "Prime Minister of Libya", "Kingdom of Libya", "History '
        'of Libya under Muammar Gaddafi", "Libya", "Demographics of Libya", "Libyan civil war (2014–2020)", "House of Representatives (Libya)", '
        '"Flag of Libya" (read through the API in the built-in browser, S296)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Libya',
        'Idris I 24 December 1951–1 September 1969; Gaddafi chairman of the RCC to 2 March 1977, secretary-general of the GPC to 2 March 1979, '
        'then Brotherly Leader to 2011; GPC secretaries-general al-Obeidi to 7 January 1981, Rajab to 15 February 1984, Umar to 7 October 1990, '
        'as-Sawsa to 18 January 1992, az-Zanati to 3 March 2008, K\'eba to 5 March 2009, Shamekh to 26 January 2010, al-Zwai to 23 August 2011. '
        'NTC: Abdul Jalil 5 March 2011–8 August 2012; GNC: Magariaf 9 August 2012–28 May 2013, Atigha acting to 25 June 2013, Abusahmain to 5 '
        'April 2016 (recognised to 4 August 2014); HoR: Aguila Saleh 5 August 2014–15 March 2021 (recognised to 12 March 2016); Presidential '
        'Council: al-Sarraj 30 March 2016–15 March 2021, al-Menfi. Prime ministers: the kingdom 1951–1969; Jibril 5 March–23 October 2011, '
        'Tarhouni caretaker to 24 November 2011, El-Keib to 14 November 2012, Zeidan to 11 March 2014, al-Thani to 5 April 2016 (then for the '
        'HoR to 15 March 2021), al-Hassi 6 September 2014–31 March 2015 and al-Ghawil to 5 April 2016 (NSG, Tripoli; al-Ghawil again 14 October '
        '2016–16 March 2017), Dbeibeh from 15 March 2021, Bashagha 3 March 2022–16 May 2023 and Hammad from 16 May 2023 (GNS, for the HoR). '
        'Censuses 1.09 million (1954), 1.56 (1964), 2.25 (1973), 3.64 (1984), 5.66 (2006).'),
    WL=('worldstatesmen_libya_g12b12', 'WorldStatesmen, "Libya" (B. Cahoon; Libya.htm with Tripolitania, Cyrenaica and Fezzan, read in the '
        'built-in browser, S296)', 'https://www.worldstatesmen.org/Libya.htm',
        'Independent list: Idris I 24 December 1951–1 September 1969; Qadhdhafi leader of the revolution 1 September 1969–10 August 2011 (at '
        'Sirte to 20 October 2011); the same heads of state and prime ministers within days (az-Zanati from 18 November 1992; Jibril from 23 March '
        '2011; Aguila Saleh recognised to 30 March 2016 and again designated by the Benghazi parliament from 13 August 2024). Tripolitania: '
        'independent government Oct 1911–23 March 1913 (al-Baruni), Tripolitanian Republic 16 November 1918–1923, annexed 12 November 1922; '
        'Cyrenaica: Italian recognition of the Sanusiya 25 October 1920, de-recognised 1929, Emirate proclaimed 1 March 1949, recognised by the '
        'UK 1 June 1949; Fezzan: Sanusiya rule 1909–1914 and 1915–1923, French military territory 1943–1951; UN administration 10 December '
        '1949–24 December 1951. Libyan occupation of the Aozou strip 28 November 1972–30 May 1994.'),
    SD=('enwiki_sudan_g12b12', 'English Wikipedia, "List of heads of state of Sudan", "Prime Minister of Sudan", "Sudan", "Demographics of '
        'Sudan", "Sovereignty Council of Sudan", "Comprehensive Peace Agreement", "Sudanese civil war (2023–present)", "Flag of Sudan" (read '
        'through the API in the built-in browser, S296)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Sudan',
        'First Sovereignty Council 26 December 1955–17 November 1958; Abboud to 16 November 1964; Sirr al-Khatim acting to 3 December 1964; '
        'Second and Third Sovereignty Councils; al-Azhari 10 June 1965–25 May 1969; Nimeiry to 19 July 1971 and 22 July 1971–6 April 1985 '
        '(Babiker al-Nur 19–22 July 1971); Swar al-Dahab to 6 May 1986; al-Mirghani to 30 June 1989; al-Bashir to 11 April 2019; Ibn Auf one '
        'day; al-Burhan from 12 April 2019 (TSC chairman from 21 August 2019). Prime ministers: al-Azhari to 5 July 1956, Khalil to 17 November '
        '1958, Abboud, Sirr al-Khatim 30 October 1964–2 June 1965, Mahgoub 10 June 1965–25 July 1966, Sadiq al-Mahdi 27 July 1966–18 May 1967, '
        'Mahgoub to 25 May 1969, Awadalla, Nimeiry, Rashid Bakr 11 August 1976–10 September 1977, Nimeiry, Daf\'allah 22 April 1985–6 May '
        '1986, Sadiq al-Mahdi 6 May 1986–30 June 1989; post abolished to 2017; Hamdok 21 August 2019–25 October 2021 and 21 November 2021–2 '
        'January 2022; Osman Hussein acting, Kamil Idris from 31 May 2025. Census 10.26 million (1956).'),
    WS=('worldstatesmen_sudan_g12b12', 'WorldStatesmen, "The Sudan" (B. Cahoon; Sudan.html, read in the built-in browser, S296)', 'https://www.worldstatesmen.org/Sudan.html',
        'Independent list: the (First) Sovereignty Council 1 January 1956–17 November 1958 (five members); Abbud 17 November 1958–15 November '
        '1964; the Second and Third Sovereignty Councils (rotating presidency); al-Azhari president of the council from 12 June 1965, head of '
        'state 8 July 1965–25 May 1969; Nimeiry 25 May 1969–19 July 1971, 22 July 1971–6 April 1985 (Babikr al-Nur and Hashim al-Atta 19–22 July '
        '1971); Suwar al-Dhahab to 6 May 1986; al-Mirghani to 30 June 1989; al-Bashir 30 June 1989–11 April 2019; al-Burhan 12 April–20 August '
        '2019, then the Sovereignty Council chaired by him; Muhammad Hamdan Dagalo "Hemeti" from 30 August 2025 and al-Ta\'ishi from 31 August '
        '2025 at the head of the rival government. Prime ministers as enwiki within days (Khalil from 8 July 1956, Mahgoub from 14 June 1965, '
        'Sadiq al-Mahdi from 4 August 1966). Capital Port Sudan 15 April 2023–11 January 2026.'),
    GP=('enwiki_gpu_g12b12', 'English Wikipedia, "Government of Peace and Unity", "Rapid Support Forces", "Siege of El Fasher" (read through the '
        'API in the built-in browser, S296); EUAA, "Sudan: Country Focus" (October 2026)', 'https://en.wikipedia.org/wiki/Government_of_Peace_and_Unity',
        'Transitional constitutional framework adopted 4 March 2025; government announced by Hemedti 15 April 2025; Presidential Council (15 '
        'members, Hemedti president of its presidium, al-Hilu vice-president) and cabinet (al-Ta\'ishi prime minister) named 26 July 2025; seat '
        'at Nyala; controls the five Darfur states except parts of North Darfur and West Kordofan (November 2025); a parallel bank (January '
        '2026), central bank governor and banknotes (May 2026), an Interim Council of Justice (April 2026) and state administrators (November '
        '2026). Recognised by no state; condemned by the African Union.'),
    AD=('enwiki_ne_africa_admin_g12b12', 'English Wikipedia, "History of Egypt under the British", "Sultanate of Egypt", "Anglo-Egyptian Sudan", '
        '"Italian Libya", "Italian Tripolitania", "Italian Cyrenaica", "British Military Administration (Libya)", "Fezzan", "Aouzou Strip", '
        '"Israeli occupation of the Sinai Peninsula", "Tripolitanian Republic", "Emirate of Cyrenaica", "Sanusiyya", "Second Italo-Senussi '
        'War" (read through the API in the built-in browser, S296)', 'https://en.wikipedia.org/wiki/Anglo-Egyptian_Sudan',
        'British occupation of Egypt 1882, protectorate 18 December 1914–28 February 1922; Anglo-Egyptian condominium 19 January 1899–1 January '
        '1956; Italian occupation of Libya from October 1911 (Ouchy 18 October 1912), the colonies of Tripolitania and Cyrenaica, united as '
        'Libya 1 January 1934, the end of Italian rule 13 May 1943; British administration of Cyrenaica and Tripolitania 1942/1943–1951, French '
        'Fezzan-Ghadames 1943–1951; Israeli Sinai 1967–1982; Libyan Aouzou 1973–1994. Tripolitanian Republic proclaimed 16 November 1918, '
        'dissolved 12 July 1919, re-established November 1919, civil war from 1920, Italian control by 1923; al-Rajma accord 25 October 1920; '
        'Emirate of Cyrenaica 1 March 1949–24 December 1951 under a British resident.'),
    NW=('news_offices_2026_g12b12', 'News reports checked by web search for office changes after June 2026 (S296): QNA (31 October 2026: '
        'al-Menfi head of the Presidential Council), Al Jazeera (1 September 2026: Dbeibah prime minister, the eastern and western camps), '
        'Egypt Today and Sudan Tribune (30 October and 9 November 2026: President al-Sisi, al-Burhan chairman of the Sovereignty Council), '
        'EUAA "Sudan: Country Focus" (October 2026: two de facto governments, Port Sudan and Nyala)', 'https://qna.org.qa/en/News-Area/News/2026-10/31/libyas-presidential-council-chief-welcomes-12-month-unsmil-extension',
        'Independent confirmation of the offices held after the knowledge cut-off of June 2026.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCE = ';'.join((W, EG, WE))
SRCL = ';'.join((W, LY, WL))
SRCD = ';'.join((W, SD, WS))
SRCG = ';'.join((W, GP, WS))
SRCX = ';'.join((W, AD))
SRCEN = ';'.join((W, EG, WE, NW))
SRCLN = ';'.join((W, LY, WL, NW))
SRCDN = ';'.join((W, SD, WS, NW))

# ------------------------------------------------------------------ vocabulary
for pid_, f_ in [
        ('place.benghazi', dict(en='Benghazi', zh='班加西', note_en='Chief city of Cyrenaica; co-capital of the Kingdom of Libya (1951–1972) and seat of the eastern institutions from 2014',
                                note_zh='昔兰尼加首城；利比亚王国之共同首都（1951—1972年），2014年起东部机构之驻地', modern_en='Benghazi', modern_zh='班加西', country='LBY')),
        ('place.nyala', dict(en='Nyala', zh='尼亚拉', note_en='Capital of South Darfur; seat of the Government of Peace and Unity (from 2025)',
                             note_zh='南达尔富尔州首府；和平与团结政府之驻地（2025年起）', modern_en='Nyala', modern_zh='尼亚拉', country='SDN')),
        ('place.port_sudan', dict(en='Port Sudan', zh='苏丹港', note_en='Red Sea port; seat of the Sudanese government during the war (2023–2026)',
                                  note_zh='红海港口；战争期间苏丹政府之驻地（2023—2026年）', modern_en='Port Sudan', modern_zh='苏丹港', country='SDN'))]:
    d.add_term('places', id=pid_, source=W, **f_)
d.add_term('titles', id='title.chairman_of_scaf', en='Chairman of the Supreme Council of the Armed Forces', zh='武装部队最高委员会主席',
           note_en='Head of the Egyptian military council that ruled after Mubarak\'s fall (2011–2012)', note_zh='穆巴拉克下台后执政之埃及军事委员会首脑（2011—2012年）', gender='n', source=W)
d.add_term('titles', id='title.president_of_the_sovereignty_council', en='President of the Sovereignty Council', zh='主权委员会主席',
           note_en='Permanent president of the Sudanese collective head of state (al-Azhari, 1965–1969)', note_zh='苏丹集体国家元首之常任主席（阿扎里，1965—1969年）', gender='n', source=W)
d.add_term('titles', id='title.president_of_the_presidential_council', en='President of the Presidential Council', zh='总统委员会主席',
           note_en='Head of the Presidential Council of the Government of Peace and Unity (Sudan, from 2025)', note_zh='和平与团结政府总统委员会之首脑（苏丹，2025年起）', gender='n', source=W)
d.add_term('ethnic_groups', id='eth.baggara', en='Baggara', zh='巴加拉人', note_en='Cattle-herding Arab tribes of Darfur and Kordofan (the Rizeigat, Ta\'isha and others)',
           note_zh='达尔富尔与科尔多凡之牧牛阿拉伯部落（里宰加特、塔伊沙等）', level='people', parent='eth.arab', source=W)


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10 and short:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND = ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体变更')
MAND2 = ('mandatory boundaries (Ph2 a) at both ends: changes of government type', '两端均为强制分界（Ph2 a）：政体变更')

# ------------------------------------------------------------------ 1. labels, spans, fields (legacy polities)
EXP = {KEG: [('1922', '1953')], REG_: [('1953', '1958')], ARE: [('1958', '')], KLY: [('1951', '1969')], JAM: [('1969', '2011')],
       SOL: [('2011', '')], SUD: [('1956', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(KEG, source=SRCE, enwiki='Kingdom of Egypt', wikidata='Q124943', founder_en='Fuad I', founder_zh='福阿德一世')
d.set_span(KEG, 1, start_precision='', end_precision='', certainty=C, source=SRCE,
           note_en=TAG[0] + 'The Kingdom of Egypt. Britain ended its protectorate by the unilateral declaration of 28 February 1922, reserving the security '
           'of imperial communications, defence, the protection of foreign interests and minorities, and the Sudan; Sultan Fuad took the title of '
           'king (15 March 1922). The constitution of 19 April 1923 set up a parliamentary monarchy (S296 D1 a: a constitutional monarchy from 1922, '
           'with a council of ministers under a prime minister). The British occupation and protectorate of 1882–1922 are recorded in X1181 and in '
           'two administrations. The Anglo-Egyptian treaty of 1936 narrowed the reservations and the Montreux convention (1937) ended the '
           'capitulations. The Free Officers\' coup of 23 July 1952 forced Farouk to abdicate for his infant son; the Revolutionary Command Council '
           'ruled behind a regency until it abolished the monarchy (18 June 1953, R1). The Sudan remained a condominium (A-record, not counted in '
           'the area). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '埃及王国。英国以1922年2月28日之单方面声明结束保护国，保留帝国交通安全、国防、保护外国利益与少数民族及苏丹诸事项；苏丹福阿德称王（1922年3月15日）。'
           '1923年4月19日宪法建立议会君主制（S296 D1 a：自1922年为君主立宪国，设由首相领导之内阁）。1882—1922年英国占领与保护记于X1181及两个行政区。1936年英埃条约缩小保留'
           '事项，蒙特勒公约（1937年）废除治外法权。自由军官1952年7月23日政变迫使法鲁克让位于其幼子；革命指导委员会于摄政之后执政，至1953年6月18日废除君主制（R1）。苏丹仍为'
           '共管地（另记，不计入面积）。证据等级A（I4 v1.24）。')

d.set_polity(REG_, source=SRCE, enwiki='Republic of Egypt (1953–1958)', wikidata='Q3087763')
d.set_span(REG_, 1, start_precision='', end_precision='', certainty=C, source=SRCE,
           note_en=TAG[0] + 'The Republic of Egypt, proclaimed by the Revolutionary Command Council (18 June 1953, R1) with Naguib as president. Nasser '
           'displaced Naguib (1954), the RCC dissolved itself under the constitution of 1956 and Nasser was elected president (23 June 1956; S296 '
           'D2 a: military to 1956, then one-party). The nationalisation of the Suez Canal and the Suez war (1956) fall in the second phase. Ends '
           'when Egypt and Syria formed the United Arab Republic, a new unitary state (22 February 1958; P01156). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '埃及共和国，由革命指导委员会宣布（1953年6月18日，R1），纳吉布为总统。纳赛尔取代纳吉布（1954年），革命指导委员会依1956年宪法自行解散，纳赛尔'
           '当选总统（1956年6月23日；S296 D2 a：1956年前为军政府，其后为一党制）。苏伊士运河国有化与苏伊士战争（1956年）属第二阶段。1958年2月22日埃及与叙利亚组成新的单一制'
           '国家阿拉伯联合共和国（P01156）而止。证据等级A（I4 v1.24）。')

d.set_polity(ARE, source=SRCE, enwiki='Egypt', wikidata='Q79', present_day_codes='EGY;SYR')
d.set_span(ARE, 1, start_precision='', end_precision='', certainty=C, source=SRCE,
           note_en=TAG[0] + 'The United Arab Republic and the Arab Republic of Egypt. Egypt and Syria united as the United Arab Republic (22 February '
           '1958), a unitary state under Nasser with Cairo as its capital, Syria its Northern Region (P01116 has a gap 1958–1961; the United Arab '
           'States with the Kingdom of Yemen, 1958–1961, a confederation, is not a union of crowns). Syria seceded after the coup of 28 September '
           '1961; Egypt kept the name until it became the Arab Republic of Egypt (11 September 1971), a renaming, not a re-founding (v1.7). Nasser\'s '
           'single-party state, Sadat\'s multiparty opening (1976) and the peace with Israel, Mubarak, the revolution (2011), the military council, '
           'Morsi, the army\'s takeover (2013) and Sisi\'s presidency are phases (v1.9; S296 D2 a). Sinai, occupied by Israel 1967–1982, is recorded '
           'as an administration. Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '阿拉伯联合共和国与阿拉伯埃及共和国。埃及与叙利亚合并为阿拉伯联合共和国（1958年2月22日），纳赛尔治下之单一制国家，都开罗，叙利亚为其北方区（P01116'
           '于1958—1961年中断；与也门王国之阿拉伯合众国（1958—1961年）为邦联，非君主联合）。1961年9月28日政变后叙利亚退出；埃及沿用国名至1971年9月11日改称阿拉伯埃及共和国，'
           '为更名而非重新立国（v1.7）。纳赛尔之一党制国家、萨达特之多党开放（1976年）与对以色列和平、穆巴拉克、革命（2011年）、军事委员会、穆尔西、军方接管（2013年）与塞西'
           '之总统任期均为阶段（v1.9；S296 D2 a）。西奈于1967—1982年为以色列占领，记为行政区。证据等级A（I4 v1.24）。')

d.set_polity(KLY, source=SRCL, enwiki='Kingdom of Libya', wikidata='Q31454', founder_en='Idris I', founder_zh='伊德里斯一世')
d.set_span(KLY, 1, start_precision='', end_precision='', certainty=C, source=SRCL,
           note_en=TAG[0] + 'The United Kingdom of Libya under Idris I, independent on 24 December 1951 under the UN resolution of 21 November 1949, '
           'joining Cyrenaica, Tripolitania and the Fezzan, which had been under British and French administration since 1942–1943 (administrations; '
           'Idris\'s Emirate of Cyrenaica 1949–1951 is recorded i2_t1, X1254). A federal constitutional monarchy until the amendment of 27 April 1963 '
           'made it the unitary Kingdom of Libya; oil exports began in 1961 (S296 D6 a: one phase). Overthrown by Gaddafi\'s Free Officers (1 '
           'September 1969, R1). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '伊德里斯一世之利比亚联合王国，依1949年11月21日联合国决议于1951年12月24日独立，合昔兰尼加、的黎波里塔尼亚与费赞，三地自1942—1943年起处英法管理之下'
           '（行政区；伊德里斯之昔兰尼加埃米尔国1949—1951年记为i2_t1，X1254）。1963年4月27日修宪使之成为单一制之利比亚王国前为联邦制君主立宪国；1961年起出口石油（S296 D6 a：'
           '一个阶段）。1969年9月1日为卡扎菲之自由军官所推翻（R1）。证据等级A（I4 v1.24）。')

d.set_polity(JAM, source=SRCL, enwiki='History of Libya under Muammar Gaddafi', wikidata='Q17435890', founder_en='Muammar Gaddafi', founder_zh='穆阿迈尔·卡扎菲')
d.set_span(JAM, 1, start_precision='', end_precision='', certainty=C, source=SRCL,
           note_en=TAG[0] + 'Gaddafi\'s Free Officers overthrew the monarchy (1 September 1969, R1): the Libyan Arab Republic under the Revolutionary '
           'Command Council. The Declaration on the Establishment of the Authority of the People (2 March 1977) made it the Socialist People\'s Libyan '
           'Arab Jamahiriya ("Great" from 1986), a renaming and reorganisation under the same regime, not a re-founding (v1.7, v1.9); from 1979 '
           'Gaddafi held no formal office but ruled as Leader of the Revolution (a personalist regime, Appendix B). Ended with the fall of Tripoli '
           'to the rebels (August 2011) and Gaddafi\'s death at Sirte (20 October 2011); the armed re-foundation starts the State of Libya (v1.21). '
           'Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '卡扎菲之自由军官推翻君主制（1969年9月1日，R1）：革命指挥委员会治下之阿拉伯利比亚共和国。《人民权力确立宣言》（1977年3月2日）使之成为社会主义阿拉伯'
           '利比亚人民民众国（1986年冠以“大”），为同一政权下之更名与改组，非重新立国（v1.7、v1.9）；1979年起卡扎菲不任正式职务而以革命领袖统治（个人独裁，附录B）。2011年8月'
           '的黎波里为反对派所克、10月20日卡扎菲死于苏尔特而亡；武装重新立国开启利比亚国（v1.21）。证据等级A（I4 v1.24）。')

d.set_polity(SOL, source=SRCL, enwiki='Libya', wikidata='Q1016')
d.set_span(SOL, 1, start_precision='', end_precision='', certainty=C, source=SRCL,
           note_en=TAG[0] + 'The State of Libya. The National Transitional Council, formed at Benghazi (5 March 2011), held eastern Libya from the start '
           'of the revolution and took Tripoli (August 2011); the Constitutional Declaration of 3 August 2011 governs the transition, which has '
           'not ended (a provisional government throughout). The General National Congress (2012), the split between the House of Representatives '
           'in the east and the Tripoli authorities (from 2014), the Government of National Accord (2016) and the Government of National Unity '
           '(2021) are phases of the same state; the governments that keep the state\'s name and order on either side are rival_claimant rows '
           '(S217 R3 a, S284 C093). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '利比亚国。全国过渡委员会于班加西成立（2011年3月5日），革命伊始即据有利比亚东部，2011年8月克的黎波里；2011年8月3日之《宪法宣言》规范至今未结束之'
           '过渡（始终为临时政府）。国民大会（2012年）、东部众议院与的黎波里当局之分裂（2014年起）、民族团结政府（2016年）与全国团结政府（2021年）均为同一国家之阶段；双方沿用'
           '国名与国家秩序之政府记为对立主张者（S217 R3 a，S284 C093）。证据等级A（I4 v1.24）。')

d.set_polity(SUD, source=SRCD, enwiki='Sudan', wikidata='Q1049', present_day_codes='SDN;SSD', founder_en='Ismail al-Azhari', founder_zh='伊斯梅尔·阿扎里')
d.set_span(SUD, 1, start_precision='', end_precision='', certainty=C, source=SRCD,
           note_en=TAG[0] + 'The Republic of the Sudan, independent from the Anglo-Egyptian condominium (1 January 1956; administration). Abboud\'s coup '
           '(1958), the October revolution (1964), Nimeiry\'s coup (1969; the Democratic Republic of the Sudan) and his single party (1971–1985), the '
           'transitional military council (1985), the third parliamentary period (1986), Bashir\'s coup (1989), the Comprehensive Peace Agreement '
           '(2005), the secession of South Sudan (9 July 2011, P01354), the revolution (2019), the coup of 2021 and the war from 2023 are phases of '
           'the same republic (v1.9; S296 D3 a). The RSF\'s Government of Peace and Unity at Nyala (from 2025) is a polity of its own (S296 D4 a). '
           'Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '苏丹共和国，脱离英埃共管独立（1956年1月1日；行政区）。阿布德政变（1958年）、十月革命（1964年）、尼迈里政变（1969年；苏丹民主共和国）及其一党制'
           '（1971—1985年）、过渡军事委员会（1985年）、第三议会时期（1986年）、巴希尔政变（1989年）、全面和平协议（2005年）、南苏丹独立（2011年7月9日，P01354）、革命（2019年）、'
           '2021年政变及2023年起之战争均为同一共和国之阶段（v1.9；S296 D3 a）。快速支援部队于尼亚拉之和平与团结政府（2025年起）另为政权（S296 D4 a）。证据等级A（I4 v1.24）。')

# ------------------------------------------------------------------ 1b. added polity (D4 a)
GPU = d.add_polity(
    fields=dict(name_en='Government of Peace and Unity', name_zh='和平与团结政府', region_id='reg.north_africa', present_day_codes='SDN',
                founder_en='Mohamed Hamdan Dagalo', founder_zh='穆罕默德·哈姆丹·达加洛', evidence_tier='A', enwiki='Government of Peace and Unity', wikidata='Q132717949'),
    spans=[dict(start=2025, end='', start_precision='', end_precision='', certainty=DI, source=SRCG,
                note_en=TAG[0] + 'The Government of Peace and Unity (S284 C093; S296 D4 a), the rival government of the Rapid Support Forces and the Sudan '
                'Founding Alliance (Tasis) in the Sudanese civil war. The alliance adopted a transitional constitution (Nairobi, 4 March 2025) that '
                'replaces the Sovereignty Council with a Presidential Council and divides the country into eight regions; Hemedti announced the '
                'government (15 April 2025) and the council and cabinet were named at Nyala (26 July 2025) and sworn in (30 August 2025). It claims the '
                'whole Sudan but proclaims its own state order (a new constitution and head-of-state office) and governs the Darfur states and West '
                'Kordofan with the RSF, its own governors, courts, revenue and from 2026 a parallel bank and banknotes: a polity under the S217 R3 a '
                'note. Counted from 2025; recognised by no state and condemned by the African Union. Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '和平与团结政府（S284 C093；S296 D4 a），苏丹内战中快速支援部队与苏丹建国联盟（Tasis）之对立政府。联盟通过过渡宪法（内罗毕，2025年3月4日），以'
                '总统委员会取代主权委员会，并分全国为八区；赫梅蒂宣布成立政府（2025年4月15日），委员会与内阁于尼亚拉任命（2025年7月26日）并宣誓就职（2025年8月30日）。其主张全苏丹，'
                '然另立国家秩序（新宪法与元首职位），以快速支援部队、自任之州长、法庭、税收及2026年起之平行银行与纸币治理达尔富尔诸州与西科尔多凡：依S217 R3 a注为政权。自2025年'
                '起算；无国家承认，非洲联盟予以谴责。证据等级A（I4 v1.24）。')],
    phases=[P(2025, '', 'The Tasis government at Nyala', '尼亚拉之建国联盟政府',
              'The whole polity: from the formation of the government (2025): the fall of El Fasher (October 2025), the Darfur and Kordofan fronts, '
              'the parallel bank and currency (2026), to the present.', '全政权：自政府成立（2025年）起：法希尔陷落（2025年10月），达尔富尔与科尔多凡战线，平行银行与货币（2026年），'
              '至今。', short=('the whole polity (Ph5)', '全政权（Ph5）'))],
    ratings={}, source=SRCG, reason_en='D4 a (S296): S284 C093 tested under I1, I3 and the S217 R3 a note')
assert GPU == 'P02259', GPU
d.add_relation(GPU, SUD, 'split_from', start='2025', certainty=PR, source=SRCG,
               note_en='The RSF\'s rival government at Nyala, formed during the civil war against the Sudanese Armed Forces (2025).',
               note_zh='快速支援部队于尼亚拉之对立政府，成立于对苏丹武装部队之内战中（2025年）。')
OLD = (KEG, REG_, ARE, KLY, JAM, SOL, SUD)
ALL = OLD + (GPU,)
SRC = {KEG: SRCE, REG_: SRCE, ARE: SRCE, KLY: SRCL, JAM: SRCL, SOL: SRCL, SUD: SRCD, GPU: SRCG}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[KEG] = d.rephase(KEG, [
    P(1922, 1936, 'Fuad I and the constitution of 1923', '福阿德一世与1923年宪法',
      'From the declaration of independence (1922): the constitution of 1923, the Wafd governments of Zaghloul and Nahhas against the palace '
      'and minority cabinets, Sidqi\'s constitution of 1930 (restored 1935), until Fuad\'s death and the treaty of 1936.',
      '自独立宣言（1922年）起：1923年宪法，扎格卢勒与纳哈斯之华夫脱党政府与王宫及少数派内阁之争，西德基之1930年宪法（1935年恢复旧宪），至福阿德去世与1936年条约止。'),
    P(1936, 1952, 'Farouk and the treaty of 1936', '法鲁克与1936年条约',
      'From Farouk\'s accession and the Anglo-Egyptian treaty (1936): the end of the capitulations (1937), the war and the Abdeen incident '
      '(1942), El Alamein, the Arab League (1945), the Palestine war (1948), until the Cairo fire and the coup of July 1952.',
      '自法鲁克即位与英埃条约（1936年）起：废除治外法权（1937年），大战与阿卜丁宫事件（1942年），阿拉曼，阿拉伯国家联盟（1945年），巴勒斯坦战争（1948年），至开罗大火与1952年'
      '7月政变止。'),
    P(1952, 1953, 'The Free Officers and the regency', '自由军官与摄政',
      'From the Free Officers\' coup (23 July 1952): Farouk\'s abdication for the infant Fuad II, the regency council, the land reform and the '
      'dissolution of the parties under the Revolutionary Command Council (Ali Maher\'s and Naguib\'s cabinets), until the republic (18 June 1953).',
      '自自由军官政变（1952年7月23日）起：法鲁克让位于幼主福阿德二世，摄政委员会，革命指导委员会治下之土地改革与解散政党（阿里·马希尔与纳吉布内阁），至共和（1953年6月18日）止。',
      short=('a mandatory boundary (Ph2 a): a change of government type, and the end of the polity', '强制分界（Ph2 a）：政体变更，及政权之终'))],
    source=SRCE, reason='re-phased (§1a)')
PHS[REG_] = d.rephase(REG_, [
    P(1953, 1956, 'The Revolutionary Command Council', '革命指导委员会时期',
      'From the republic (1953): Naguib\'s presidency, the crisis of March 1954 and his removal by Nasser (November 1954), the Anglo-Egyptian '
      'evacuation agreement (1954) and the suppression of the Muslim Brotherhood, until the constitution of 1956 and Nasser\'s election.',
      '自共和（1953年）起：纳吉布任总统，1954年3月危机及其为纳赛尔所黜（1954年11月），英埃撤军协定（1954年）与镇压穆斯林兄弟会，至1956年宪法与纳赛尔当选止。', short=MAND),
    P(1956, 1958, 'Nasser\'s presidency and Suez', '纳赛尔之总统任期与苏伊士',
      'From the constitution of 1956 and Nasser\'s election (June 1956): the British evacuation of the canal zone, the nationalisation of the '
      'Suez Canal and the Suez war (1956), the National Union (1957), until the union with Syria (February 1958).',
      '自1956年宪法与纳赛尔当选（1956年6月）起：英军撤出运河区，苏伊士运河国有化与苏伊士战争（1956年），国民联盟（1957年），至与叙利亚合并（1958年2月）止。',
      short=('a mandatory boundary (Ph2 a) at its start, and the end of the polity', '始于强制分界（Ph2 a），及政权之终'))],
    source=SRCE, reason='re-phased (§1a)')
PHS[ARE] = d.rephase(ARE, [
    P(1958, 1961, 'The United Arab Republic', '阿拉伯联合共和国时期',
      'From the union of Egypt and Syria (February 1958): Nasser president of a unitary state with Cairo as capital, the National Union, the '
      'Syrian land reform and the nationalisations of 1961, until Syria\'s secession (28 September 1961).',
      '自埃及与叙利亚合并（1958年2月）起：纳赛尔为都开罗之单一制国家总统，国民联盟，叙利亚土地改革与1961年国有化，至叙利亚退出（1961年9月28日）止。',
      short=('the union with Syria, a period of its own in historiography with a sixth of the territory and population that the state lost at '
             'its end (Ph5 rare short phase; Ph3)', '与叙利亚合并时期，史学视为独立时期，其末国家失去约六分之一之领土与人口（Ph5罕见短阶段；Ph3）')),
    P(1961, 1976, 'Arab socialism and the single party', '阿拉伯社会主义与一党制',
      'From Syria\'s secession (1961): the National Charter and the Arab Socialist Union (1962), the war in Yemen, the Six-Day War and the loss '
      'of Sinai (1967), the war of attrition, Nasser\'s death and Sadat\'s corrective revolution (1970–1971), the October War (1973) and the '
      'opening of the economy (1974), until the return of parties (1976).',
      '自叙利亚退出（1961年）起：国民宪章与阿拉伯社会主义联盟（1962年），也门战争，六日战争与失去西奈（1967年），消耗战，纳赛尔去世与萨达特之纠偏革命（1970—1971年），十月战争'
      '（1973年）与经济开放（1974年），至恢复政党（1976年）止。'),
    P(1976, 1981, 'Sadat\'s multiparty opening', '萨达特之多党开放',
      'From the platforms of the Arab Socialist Union becoming parties (1976): the bread riots (1977), Sadat\'s visit to Jerusalem, Camp David '
      'and the peace treaty with Israel (1978–1979), the National Democratic Party, until Sadat\'s assassination (6 October 1981).',
      '自阿拉伯社会主义联盟之论坛改为政党（1976年）起：面包骚乱（1977年），萨达特访问耶路撒冷，戴维营与对以色列和约（1978—1979年），民族民主党，至萨达特遇刺（1981年10月6日）止。',
      short=('a mandatory boundary at its start (Ph2 a: the end of the single legal party, 1976); historiography treats the Mubarak era (from '
             '1981) as a period of its own (Ph4)', '始于强制分界（Ph2 a：1976年唯一合法政党终止）；史学视穆巴拉克时代（1981年起）为独立时期（Ph4）')),
    P(1981, 2011, 'Mubarak', '穆巴拉克时期',
      'From Mubarak\'s accession (1981): the emergency law, the return of Sinai (1982) and Taba, the Islamist insurgency of the 1990s, economic '
      'reform and privatisation, the elections of 2005 and 2010, until the revolution (January–February 2011).',
      '自穆巴拉克继任（1981年）起：紧急状态法，收回西奈（1982年）与塔巴，1990年代伊斯兰武装叛乱，经济改革与私有化，2005与2010年选举，至革命（2011年1—2月）止。'),
    P(2011, 2012, 'The military council', '军事委员会时期',
      'From Mubarak\'s resignation (11 February 2011): rule by the Supreme Council of the Armed Forces, the constitutional declaration and the '
      'parliamentary elections, until the election of Morsi (June 2012).', '自穆巴拉克辞职（2011年2月11日）起：武装部队最高委员会统治，宪法宣言与议会选举，至穆尔西当选（2012年6月）止。',
      short=MAND2),
    P(2012, 2013, 'Morsi', '穆尔西时期',
      'From Morsi\'s inauguration (30 June 2012): the constitutional declaration of November 2012, the constitution of December 2012 and the '
      'mass protests, until the army deposed him (3 July 2013).', '自穆尔西就职（2012年6月30日）起：2012年11月宪法宣言，2012年12月宪法与大规模抗议，至军方将其废黜（2013年7月3日）止。',
      short=MAND2),
    P(2013, 2014, 'The interim presidency', '临时总统时期',
      'From the army\'s takeover (3 July 2013): the interim president Mansour, the dispersal of the Rabaa sit-in, the constitution of January '
      '2014, until Sisi\'s inauguration (8 June 2014).', '自军方接管（2013年7月3日）起：临时总统曼苏尔，驱散拉巴阿静坐，2014年1月宪法，至塞西就职（2014年6月8日）止。', short=MAND2),
    P(2014, '', 'Sisi', '塞西时期',
      'From Sisi\'s inauguration (2014): the new Suez Canal (2015), the IMF programme and the devaluations, the constitutional amendments of '
      '2019, the war in Sinai, the New Administrative Capital, to the present.', '自塞西就职（2014年）起：新苏伊士运河（2015年），国际货币基金组织计划与货币贬值，2019年修宪，'
      '西奈战事，新行政首都，至今。')],
    source=SRCE, reason='re-phased (§1a)')
PHS[KLY] = d.rephase(KLY, [
    P(1951, 1969, 'The Sanusi monarchy', '赛努西君主制',
      'The whole polity: from independence (1951): the federal kingdom with Tripoli and Benghazi as capitals, the British and American bases, '
      'the oil discoveries (1959) and exports (1961), the unitary kingdom (1963), until the coup of 1 September 1969 (S296 D6 a).',
      '全政权：自独立（1951年）起：以的黎波里与班加西为首都之联邦王国，英美基地，发现石油（1959年）与出口（1961年），单一制王国（1963年），至1969年9月1日政变止（S296 D6 a）。')],
    source=SRCL, reason='re-phased (§1a)')
PHS[JAM] = d.rephase(JAM, [
    P(1969, 1977, 'The Libyan Arab Republic', '阿拉伯利比亚共和国时期',
      'From the coup of 1 September 1969: rule by the Revolutionary Command Council, the evacuation of the British and American bases (1970), '
      'the oil nationalisations, the Zuwara speech and the cultural revolution (1973), the Federation of Arab Republics, until the '
      'Declaration on the Establishment of the Authority of the People (2 March 1977).', '自1969年9月1日政变起：革命指挥委员会统治，英美基地撤离（1970年），石油国有化，'
      '祖瓦拉讲话与文化革命（1973年），阿拉伯共和国联邦，至《人民权力确立宣言》（1977年3月2日）止。', short=MAND),
    P(1977, 1999, 'The Jamahiriya', '民众国时期',
      'From the Jamahiriya (1977): the people\'s congresses and revolutionary committees, the war in Chad (1978–1987), the American bombing '
      '(1986), Lockerbie (1988) and the UN sanctions (1992), until their suspension (April 1999).', '自民众国（1977年）起：人民代表大会与革命委员会，乍得战争（1978—1987年），'
      '美国轰炸（1986年），洛克比空难（1988年）与联合国制裁（1992年），至制裁中止（1999年4月）止。'),
    P(1999, 2011, 'From the suspension of the sanctions', '自制裁中止',
      'From the suspension of the UN sanctions (1999): the African Union initiative, the renunciation of weapons of mass destruction (2003), '
      'the return of Western oil companies, until the uprising of February 2011 and the civil war.', '自联合国制裁中止（1999年）起：非洲联盟倡议，放弃大规模杀伤性武器'
      '（2003年），西方石油公司回归，至2011年2月起义与内战止。')],
    source=SRCL, reason='re-phased (§1a); the boundary of 1999 follows the conventional periodisation (Ph4: Vandewalle), marked by a stored event')
PHS[SOL] = d.rephase(SOL, [
    P(2011, 2014, 'The transition', '过渡时期',
      'From the National Transitional Council (2011): the fall of Tripoli and Gaddafi\'s death, the elections of 2012 and the General National '
      'Congress, the militias, the attack on the US mission in Benghazi (2012), until the split of 2014.', '自全国过渡委员会（2011年）起：的黎波里陷落与卡扎菲之死，2012年选举与国民'
      '大会，民兵，美国驻班加西机构遇袭（2012年），至2014年分裂止。',
      short=('the transition before the split, a period of its own in historiography (Ph5 rare short phase)', '分裂前之过渡，史学视为独立时期（Ph5罕见短阶段）')),
    P(2014, '', 'The divided state', '分裂之国',
      'From the elections of June 2014 and Haftar\'s Operation Dignity: the second civil war between the House of Representatives in the east '
      'and the Tripoli authorities, the Libyan Political Agreement (2015) and the Government of National Accord, Haftar\'s offensive on Tripoli '
      '(2019–2020), the ceasefire (October 2020), the Government of National Unity (2021) and the rival eastern governments, to the present.',
      '自2014年6月选举与哈夫塔尔之“尊严行动”起：东部众议院与的黎波里当局之第二次内战，利比亚政治协议（2015年）与民族团结政府，哈夫塔尔进攻的黎波里（2019—2020年），停火（2020年'
      '10月），全国团结政府（2021年）与东部对立政府，至今。')],
    source=SRCL, reason='re-phased (§1a)')
PHS[SUD] = d.rephase(SUD, [
    P(1956, 1958, 'The first parliamentary government', '第一议会时期',
      'From independence (1956): the Sovereignty Council, the governments of al-Azhari and Khalil, the mutiny in the south (1955) and the '
      'elections of 1958, until Abboud\'s coup (17 November 1958).', '自独立（1956年）起：主权委员会，阿扎里与哈利勒政府，南方兵变（1955年）与1958年选举，至阿布德政变'
      '（1958年11月17日）止。', short=MAND),
    P(1958, 1964, 'Abboud\'s military government', '阿布德之军政府',
      'From Abboud\'s coup (1958): the Supreme Council of the Armed Forces, the Nile Waters Agreement (1959), the Arabisation and Islamisation '
      'of the south and the Anyanya revolt, until the October revolution (1964).', '自阿布德政变（1958年）起：武装部队最高委员会，尼罗河水协定（1959年），南方之阿拉伯化与伊斯兰化及'
      '阿尼亚尼亚起事，至十月革命（1964年）止。', short=MAND2),
    P(1964, 1969, 'The second parliamentary government', '第二议会时期',
      'From the October revolution (1964): the transitional government, the Sovereignty Council under al-Azhari, the governments of Mahgoub and '
      'Sadiq al-Mahdi, until Nimeiry\'s coup (25 May 1969).', '自十月革命（1964年）起：过渡政府，阿扎里主持之主权委员会，马吉卜与萨迪克·马赫迪之政府，至尼迈里政变（1969年5月25日）止。',
      short=MAND2),
    P(1969, 1971, 'The May revolution', '五月革命时期',
      'From Nimeiry\'s coup (1969): the Revolutionary Command Council, the nationalisations, the Aba Island massacre (1970) and the communist '
      'coup of July 1971, until Nimeiry\'s election as president and the single party (October 1971).', '自尼迈里政变（1969年）起：革命指挥委员会，国有化，阿巴岛屠杀（1970年）'
      '与1971年7月共产党政变，至尼迈里当选总统与一党制（1971年10月）止。', short=MAND2),
    P(1971, 1985, 'Nimeiry and the Sudanese Socialist Union', '尼迈里与苏丹社会主义联盟',
      'From Nimeiry\'s election and the single party (1971): the Addis Ababa Agreement and southern autonomy (1972), the constitution of 1973, '
      'national reconciliation (1977), the September Laws (1983) and the second civil war, until the uprising and the coup of April 1985.',
      '自尼迈里当选与一党制（1971年）起：亚的斯亚贝巴协定与南方自治（1972年），1973年宪法，民族和解（1977年），九月法令（1983年）与第二次内战，至1985年4月起义与政变止。'),
    P(1985, 1986, 'The Transitional Military Council', '过渡军事委员会时期',
      'From the coup of 6 April 1985: Swar al-Dahab\'s Transitional Military Council and al-Jazuli Daf\'allah\'s government, until the elected '
      'government (May 1986).', '自1985年4月6日政变起：苏瓦尔·达哈卜之过渡军事委员会与贾祖利·达法拉之政府，至民选政府（1986年5月）止。', short=MAND2),
    P(1986, 1989, 'The third parliamentary government', '第三议会时期',
      'From the elections of 1986: the Supreme Council under al-Mirghani and Sadiq al-Mahdi\'s coalitions, the war in the south and the famine, '
      'until Bashir\'s coup (30 June 1989).', '自1986年选举起：米尔加尼主持之最高委员会与萨迪克·马赫迪之联合政府，南方战争与饥荒，至巴希尔政变（1989年6月30日）止。', short=MAND2),
    P(1989, 2005, 'The National Salvation revolution', '救国革命时期',
      'From Bashir\'s coup (1989): the Revolutionary Command Council for National Salvation, Turabi\'s Islamist programme, the war in the south, '
      'the constitution of 1998 and the split with Turabi (1999), oil exports (1999), the war in Darfur (2003), until the Comprehensive Peace '
      'Agreement (January 2005).', '自巴希尔政变（1989年）起：救国革命指挥委员会，图拉比之伊斯兰纲领，南方战争，1998年宪法与图拉比决裂（1999年），石油出口（1999年），达尔富尔战争'
      '（2003年），至全面和平协议（2005年1月）止。'),
    P(2005, 2019, 'The Comprehensive Peace Agreement', '全面和平协议时期',
      'From the Comprehensive Peace Agreement and the Interim National Constitution (2005; Ph3: a new constitution): the government of national '
      'unity with the SPLM, the ICC warrants (2009), the secession of South Sudan (2011) and the loss of most of the oil, the protests of '
      '2018–2019, Bashir\'s fall (April 2019) and the Transitional Military Council, until the Constitutional Declaration (August 2019).',
      '自全面和平协议与临时国家宪法（2005年；Ph3：新宪法）起：与苏丹人民解放运动之民族团结政府，国际刑事法院逮捕令（2009年），南苏丹独立（2011年）与失去大部分石油，2018—2019年'
      '抗议，巴希尔下台（2019年4月）与过渡军事委员会，至宪法宣言（2019年8月）止。'),
    P(2019, 2021, 'The civilian-military transition', '军民过渡时期',
      'From the Constitutional Declaration (August 2019): the Transitional Sovereignty Council and Hamdok\'s government, the Juba peace agreement '
      '(2020), until the military coup of 25 October 2021.', '自宪法宣言（2019年8月）起：过渡主权委员会与哈姆杜克政府，朱巴和平协议（2020年），至2021年10月25日军事政变止。',
      short=MAND2),
    P(2021, '', 'Military rule and the war', '军人统治与战争',
      'From the coup of 25 October 2021: Burhan\'s Sovereignty Council, the war with the Rapid Support Forces from April 2023, the government at '
      'Port Sudan (2023–2026), the recapture of Khartoum (2025) and the RSF\'s rival government in Darfur, to the present.', '自2021年10月25日政变起：'
      '布尔汉之主权委员会，2023年4月起与快速支援部队之战争，苏丹港之政府（2023—2026年），收复喀土穆（2025年）与快速支援部队于达尔富尔之对立政府，至今。',
      short=('a mandatory boundary (Ph2 a): a change of government type; the current period', '强制分界（Ph2 a）：政体变更；当前时期'))],
    source=SRCD, reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [('prime minister ', '首相'), ('chairman of the RCC ', '革命指导委员会主席'), ('the same dates', '日期同'), ('not listed', '未列'), (', then ', '，继而'), ('; ', '；'), (' and ', '与')]
def zhd(t):
    for a, b in PHR:
        t = t.replace(a, b)
    M_ = '|'.join(MON)
    t = re.sub(r'(?<!\d)(\d{1,2}) (%s)–(\d{1,2}) (%s) (\d{4})' % (M_, M_), lambda m: f'{m[5]}年{MON[m[2]]}月{m[1]}日—{MON[m[4]]}月{m[3]}日', t)
    t = re.sub(r'(?<!\d)(\d{1,2})–(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[4]}年{MON[m[3]]}月{m[1]}—{m[2]}日', t)
    t = re.sub(r'(\d{1,2}) (%s) (\d{4})' % M_, lambda m: f'{m[3]}年{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(%s) (\d{4})' % M_, lambda m: f'{m[2]}年{MON[m[1]]}月', t)
    t = re.sub(r'(\d{1,2}) (%s)' % M_, lambda m: f'{MON[m[2]]}月{m[1]}日', t)
    t = re.sub(r'(\d{4})(?![\d年月])', lambda m: m[0] + '年', t)
    return t.replace('–', '—').replace(' (', '（').replace('(', '（').replace(')', '）')
def R(pid_, rid, name, zh, s, e, cert, le, we, x=('', ''), title='title.president', role='head_of_state', acting=F, alt=None, src=None):
    """rid None = add. le, we: English list dates (enwiki, WorldStatesmen), converted to Chinese; x: (en, zh) remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {le}; WorldStatesmen: {we}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{zhd(le)}；WorldStatesmen：{zhd(we)}' + (f'。{x[1]}' if x[1] else '')
    f = dict(start=str(s), end='' if e is None else str(e), start_precision='', end_precision='', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
    if alt is not None:
        f.update(alt_name_en=alt[0], alt_name_zh=alt[1])
    if rid:
        assert RUL[rid]['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        f.setdefault('alt_name_en', ''); f.setdefault('alt_name_zh', '')
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
def DEL(rid, nm, reason, src):
    global N_DEL
    assert RUL[rid]['name_en'] == nm, (rid, RUL[rid]['name_en'])
    d.delete_ruler(rid, reason=reason, source=src)
    N_DEL += 1
SAME = 'the same dates'
KG, PM, PRS, RG = 'title.king', 'title.prime_minister', 'title.president', 'title.regent'
HG, RV, MO = 'head_of_government', 'rival_claimant', 'monarch'
NAS = ('Gamal Abdel Nasser', '贾迈勒·阿卜杜-纳赛尔')

# --- the Kingdom of Egypt: 3 kings and 31 prime ministers checked; 1 prime minister of the military phase deleted; Naguib the RCC's
#     chairman (effective ruler); Hilaly's second cabinet and 2 regents added
assert len(d.rulers(KEG)) == 36
R(KEG, 'R020043', None, None, 1922, 1936, C, '15 March 1922–28 April 1936', '16 March 1922–28 April 1936',
  x=('Sultan from 9 October 1917 under the protectorate; took the title of king', '保护国时期自1917年10月9日为苏丹；改称国王'), title=KG, role=MO)
R(KEG, 'R020058', None, None, 1936, 1952, C, '28 April 1936–26 July 1952', SAME, x=('Abdicated after the coup', '政变后退位'), title=KG, role=MO)
R(KEG, 'R020075', None, None, 1952, 1953, C, '26 July 1952–18 June 1953', SAME,
  x=('An infant; reigned under a regency council until the republic', '幼主；于摄政委员会下在位至共和'), title=KG, role=MO)
R(KEG, None, 'Muhammad Ali Tewfik', '穆罕默德·阿里·陶菲克', 1936, 1937, C, 'not listed', '8 May 1936–29 July 1937',
  x=('Prince, head of the regency council during Farouk\'s minority (Ali Maher regent 28 April–8 May 1936, under a month)',
     '亲王，法鲁克未成年期间摄政委员会之首（阿里·马希尔摄政1936年4月28日—5月8日，不足一月）'), title=RG, role='regent')
R(KEG, None, 'Muhammad Abdel Moneim', '穆罕默德·阿卜杜勒·穆奈姆', 1952, 1953, C, 'not listed', '5 August 1952–18 June 1953',
  x=('Prince, head of the regency council for Fuad II with Bahey El Din Barakat and Rashad Mehanna (to October 1952)',
     '亲王，与巴哈丁·巴拉卡特及拉沙德·迈赫纳（至1952年10月）同为福阿德二世之摄政委员会首脑'), title=RG, role='regent')
for rid, s, e, le, we, xe, xz in [
        ('R020041', 1922, 1922, '1 March–30 November 1922', SAME, '', ''),
        ('R020042', 1922, 1923, '30 November 1922–15 March 1923', SAME, '', ''),
        ('R020044', 1923, 1924, '15 March 1923–26 January 1924', SAME, '', ''),
        ('R020045', 1924, 1924, '26 January–24 November 1924', SAME, 'The first Wafd government after the elections of 1924', '1924年选举后首届华夫脱党政府'),
        ('R020046', 1924, 1926, '24 November 1924–7 June 1926', SAME, '', ''),
        ('R020047', 1926, 1927, '7 June 1926–26 April 1927', SAME, '', ''),
        ('R020048', 1927, 1928, '26 April 1927–16 March 1928', SAME, '', ''),
        ('R020049', 1928, 1928, '16 March–27 June 1928', SAME, '', ''),
        ('R020050', 1928, 1929, '27 June 1928–4 October 1929', SAME, 'Governed with parliament suspended', '在议会停开下执政'),
        ('R020051', 1929, 1930, '4 October 1929–1 January 1930', SAME, '', ''),
        ('R020052', 1930, 1930, '1 January–20 June 1930', SAME, '', ''),
        ('R020053', 1930, 1933, '20 June 1930–22 September 1933', SAME, 'Replaced the constitution of 1923 with that of 1930', '以1930年宪法取代1923年宪法'),
        ('R020054', 1933, 1934, '22 September 1933–15 November 1934', SAME, '', ''),
        ('R020055', 1934, 1936, '15 November 1934–30 January 1936', SAME, 'Restored the constitution of 1923 (December 1935)', '恢复1923年宪法（1935年12月）'),
        ('R020056', 1936, 1936, '30 January–9 May 1936', SAME, '', ''),
        ('R020057', 1936, 1937, '9 May 1936–29 December 1937', SAME, 'Signed the Anglo-Egyptian treaty of 1936', '签订1936年英埃条约'),
        ('R020059', 1937, 1939, '29 December 1937–18 August 1939', SAME, '', ''),
        ('R020060', 1939, 1940, '18 August 1939–28 June 1940', SAME, '', ''),
        ('R020061', 1940, 1940, '28 June–15 November 1940', '28 June–14 November 1940', 'Died in office', '卒于任上'),
        ('R020062', 1940, 1942, '15 November 1940–6 February 1942', '15 November 1940–5 February 1942', '', ''),
        ('R020063', 1942, 1944, '6 February 1942–10 October 1944', '5 February 1942–10 October 1944', 'Imposed on the king by the British (the Abdeen incident)', '英国强加于国王（阿卜丁宫事件）'),
        ('R020064', 1944, 1945, '10 October 1944–24 February 1945', SAME, 'Assassinated', '遇刺'),
        ('R020065', 1945, 1946, '26 February 1945–17 February 1946', SAME, '', ''),
        ('R020066', 1946, 1946, '17 February–9 December 1946', SAME, '', ''),
        ('R020067', 1946, 1948, '9 December 1946–28 December 1948', SAME, 'Assassinated', '遇刺'),
        ('R020068', 1948, 1949, '28 December 1948–26 July 1949', SAME, '', ''),
        ('R020069', 1949, 1950, '26 July 1949–12 January 1950', SAME, '', ''),
        ('R020070', 1950, 1952, '12 January 1950–27 January 1952', SAME, 'Dismissed after the Cairo fire', '开罗大火后被免'),
        ('R020071', 1952, 1952, '27 January–2 March 1952', SAME, '', ''),
        ('R020072', 1952, 1952, '2 March–2 July 1952', SAME, '', ''),
        ('R020073', 1952, 1952, '2–22 July 1952', SAME, '', '')]:
    R(KEG, rid, None, None, s, e, C, le, we, x=(xe, xz), title=PM, role=HG)
R(KEG, None, 'Ahmed Naguib el-Hilaly Pasha', '艾哈迈德·纳吉布·希拉利帕夏', 1952, 1952, C, '22–23 July 1952', SAME,
  x=('Second cabinet, deposed by the coup the next day (a full appointment)', '第二届内阁，次日为政变所废（正式任命）'), title=PM, role=HG)
DEL('R020074', 'Aly Maher Pasha', 'Ali Maher\'s cabinet of 23 July–7 September 1952 served under the Revolutionary Command Council (military phase, S296 D2 a; A.3 records the '
    'junta chief and the head of state); named in the phase note', SRCE)
R(KEG, 'R020076', None, None, 1952, 1953, C, 'prime minister 7 September 1952–18 June 1953', 'chairman of the RCC 25 August 1952–25 February 1954',
  x=('Commander-in-chief and head of the Free Officers\' Revolutionary Command Council from the coup of 23 July 1952 (WorldStatesmen: Nasser chairman 23 July–25 August '
     '1952); prime minister from 7 September 1952; the effective ruler beside the regency', '自1952年7月23日政变起为总司令与自由军官革命指导委员会首脑（WorldStatesmen：纳赛尔'
     '1952年7月23日—8月25日任主席）；1952年9月7日起兼首相；为摄政之外之实际统治者'), title='title.chairman_of_the_rcc', role='effective_ruler')

# --- the Republic of Egypt: Naguib checked; Nasser's row cut to the RCC chairmanship; Nasser as president added
assert len(d.rulers(REG_)) == 2
R(REG_, 'R021266', None, None, 1953, 1954, C, '18 June 1953–14 November 1954', '18 June 1953–14 November 1954',
  x=('Also chairman of the RCC and prime minister to 18 April 1954; removed by Nasser (briefly deposed 25–27 February 1954)', '兼革命指导委员会主席，至1954年4月18日兼总理；'
     '为纳赛尔所黜（1954年2月25—27日一度被免）'))
R(REG_, 'R021267', *NAS, 1954, 1956, C, '14 November 1954–23 June 1956', '14 November 1954–25 June 1956',
  x=('Chairman of the RCC, acting head of state; prime minister from 18 April 1954', '革命指导委员会主席，代行国家元首职权；1954年4月18日起任总理'), title='title.chairman_of_the_rcc')
R(REG_, None, *NAS, 1956, 1958, C, '23 June 1956–22 February 1958', '25 June 1956–22 February 1958',
  x=('Elected by referendum under the constitution of 1956; also prime minister (no separate row, A.3)', '依1956年宪法经公投当选；兼总理（不另列行，A.3）'))

# --- the Arab Republic of Egypt: 5 presidents checked, 2 rows deleted (Sadat's second row, Abu Taleb); 7 heads of government of the single-party
#     years added (D2 a)
assert len(d.rulers(ARE)) == 9
R(ARE, 'R021413', *NAS, 1958, 1970, C, '22 February 1958–28 September 1970', SAME,
  x=('President of the United Arab Republic; also prime minister 1958–1962 and 1967–1970 (no separate row); died in office', '阿拉伯联合共和国总统；1958—1962与1967—1970年兼总理'
     '（不另列行）；卒于任上'))
R(ARE, 'R021414', None, None, 1970, 1981, C, '15 October 1970–6 October 1981', '29 September 1970–6 October 1981',
  x=('Acting from 28 September 1970; prime minister 1973–1974 and 1980–1981 (no separate row); assassinated', '1970年9月28日起代理；1973—1974与1980—1981年兼总理（不另列行）；遇刺'))
DEL('R022056', 'Anwar Sadat', 'Sadat\'s second row (1971–1981) repeated one continuous tenure split at the renaming of the state (A.2); merged into R021414', SRCE)
DEL('R022057', 'Sufi Abu Taleb', 'interim president for eight days (6–14 October 1981), under a month (A.3)', SRCE)
R(ARE, 'R022058', None, None, 1981, 2011, C, '14 October 1981–11 February 2011', SAME, x=('Resigned during the revolution', '于革命中辞职'))
R(ARE, 'R022059', None, None, 2011, 2012, C, '11 February 2011–30 June 2012', SAME, x=('Chairman of the military council, de facto head of state', '军事委员会主席，事实上之国家元首'),
  title='title.chairman_of_scaf')
R(ARE, 'R022060', None, None, 2012, 2013, C, '30 June 2012–3 July 2013', SAME, x=('Deposed by the army', '为军方所废'))
R(ARE, 'R022061', None, None, 2013, 2014, C, '4 July 2013–8 June 2014', '3 July 2013–8 June 2014', x=('Interim president, president of the Supreme Constitutional Court', '临时总统，'
  '最高宪法法院院长'), title='title.interim_president', acting=T)
R(ARE, 'R022062', None, None, 2014, None, C, '8 June 2014–', SAME, x=('In office in November 2026 (news reports)', '2026年11月仍在任（新闻报道）'), src=SRCEN)
for nm, zh, s, e, le, we, xe, xz in [
        ('Ali Sabri', '阿里·萨布里', 1962, 1965, '29 September 1962–3 October 1965', SAME, 'Styled president of the Executive Council to 1964', '1964年前称执行委员会主席'),
        ('Zakaria Mohieddin', '扎卡里亚·毛希丁', 1965, 1966, '3 October 1965–10 September 1966', SAME, '', ''),
        ('Mohamed Sedki Sulayman', '穆罕默德·西德基·苏莱曼', 1966, 1967, '10 September 1966–19 June 1967', SAME, '', ''),
        ('Mahmoud Fawzi', '马哈茂德·法齐', 1970, 1972, '21 October 1970–16 January 1972', '21 October 1970–17 January 1972', '', ''),
        ('Aziz Sedky', '阿齐兹·西德基', 1972, 1973, '16 January 1972–26 March 1973', '17 January 1972–26 March 1973', '', ''),
        ('Abdel Aziz Hegazy', '阿卜杜勒-阿齐兹·希贾齐', 1974, 1975, '25 September 1974–16 April 1975', SAME, '', ''),
        ('Mamdouh Salem', '马姆杜赫·萨利姆', 1975, 1976, '16 April 1975–2 October 1978', SAME,
         'The row ends with the single-party years (November 1976); prime minister to 1978 under the presidential republic (A.3)', '本行止于一党制年代（1976年11月）；'
         '其后于总统制共和国下任总理至1978年（A.3）')]:
    R(ARE, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role=HG)

# --- the Kingdom of Libya: Idris and 11 prime ministers checked
assert len(d.rulers(KLY)) == 12
R(KLY, 'R021255', 'Idris I', '伊德里斯一世', 1951, 1969, C, '24 December 1951–1 September 1969', SAME, x=('Deposed while abroad', '出国期间被废'), title=KG, role=MO,
  alt=('Muhammad Idris al-Senussi', '穆罕默德·伊德里斯·赛努西'))
for rid, s, e, le, we, xe, xz in [
        ('R021254', 1951, 1954, '29 March 1951–19 February 1954', '24 December 1951–19 February 1954',
         'Head of the provisional government from 29 March 1951; the row starts with independence', '1951年3月29日起任临时政府首脑；本行自独立起'),
        ('R021256', 1954, 1954, '19 February–12 April 1954', SAME, '', ''),
        ('R021257', 1954, 1957, '12 April 1954–26 May 1957', SAME, '', ''),
        ('R021258', 1957, 1960, '26 May 1957–17 October 1960', SAME, '', ''),
        ('R021259', 1960, 1963, '17 October 1960–19 March 1963', SAME, '', ''),
        ('R021260', 1963, 1964, '19 March 1963–20 January 1964', SAME, 'Carried the abolition of the federal system (April 1963)', '推行废除联邦制（1963年4月）'),
        ('R021261', 1964, 1965, '20 January 1964–20 March 1965', SAME, '', ''),
        ('R021262', 1965, 1967, '20 March 1965–2 July 1967', SAME, '', ''),
        ('R021263', 1967, 1967, '2 July–25 October 1967', SAME, '', ''),
        ('R021264', 1967, 1968, '25 October 1967–4 September 1968', SAME, '', ''),
        ('R021265', 1968, 1969, '4 September 1968–31 August 1969', SAME, 'Deposed in the coup', '于政变中被废')]:
    R(KLY, rid, None, None, s, e, C, le, we, x=(xe, xz), title=PM, role=HG)

# --- the Jamahiriya: 11 rows checked; Gaddafi's leader row an effective_ruler row from 1979
assert len(d.rulers(JAM)) == 11
R(JAM, 'R021999', None, None, 1969, 1977, C, '1 September 1969–2 March 1977', SAME, x=('Chairman of the Revolutionary Command Council; also prime minister 1970–1972 (no separate row)',
  '革命指挥委员会主席；1970—1972年兼总理（不另列行）'), title='title.chairman_of_the_rcc')
R(JAM, 'R022426', None, None, 1977, 1979, C, '2 March 1977–2 March 1979', SAME, title='title.secretary_general_of_the_general_peoples_congress')
R(JAM, 'R022427', None, None, 1979, 2011, C, '2 March 1979–20 October 2011', '1 September 1969–10 August 2011',
  x=('Brotherly Leader and Guide of the Revolution: after renouncing his formal posts (2 March 1979) he kept control of the state, the army and the revolutionary '
     'committees; WorldStatesmen counts him as leader from 1969; killed at Sirte (20 October 2011)', '兄弟领袖与革命导师：1979年3月2日辞去正式职务后仍掌控国家、军队与革命委员会；'
     'WorldStatesmen自1969年起计其为领袖；死于苏尔特（2011年10月20日）'), title='title.brotherly_leader_and_guide_of_the_revolution', role='effective_ruler')
for rid, s, e, le, we in [
        ('R022428', 1979, 1981, '2 March 1979–7 January 1981', SAME),
        ('R022429', 1981, 1984, '7 January 1981–15 February 1984', SAME),
        ('R022430', 1984, 1990, '15 February 1984–7 October 1990', SAME),
        ('R022431', 1990, 1992, '7 October 1990–18 January 1992', '7 October 1990–18 November 1992'),
        ('R022432', 1992, 2008, '18 January 1992–3 March 2008', '18 November 1992–3 March 2008'),
        ('R022433', 2008, 2009, '3 March 2008–5 March 2009', SAME),
        ('R022434', 2009, 2010, '5 March 2009–26 January 2010', SAME),
        ('R022435', 2010, 2011, '26 January 2010–23 August 2011', '26 January 2010–10 August 2011')]:
    R(JAM, rid, None, None, s, e, C, le, we, x=('The formal head of state under the Jamahiriya', '民众国之名义国家元首'), title='title.secretary_general_of_the_general_peoples_congress')

# --- the State of Libya: 6 heads of state checked (Abusahmain and Aguila Saleh cut at the loss of recognition); rival rows and prime ministers added
assert len(d.rulers(SOL)) == 6
R(SOL, 'R023476', None, None, 2011, 2012, C, '5 March 2011–8 August 2012', SAME, x=('At Benghazi until the fall of Tripoli', '的黎波里陷落前驻班加西'),
  title='title.chairman_of_the_national_transitional_council')
R(SOL, 'R023477', None, None, 2012, 2013, C, '9 August 2012–28 May 2013', SAME, x=('Resigned under the Political Isolation Law (Atigha acting for 28 days)', '依政治隔离法辞职（阿提加代理28日）'),
  title='title.president_of_the_general_national_congress')
R(SOL, 'R023478', None, None, 2013, 2014, C, '25 June 2013–4 August 2014', SAME, x=('Recognised head of state until the House of Representatives met', '至众议院开会前为公认之国家元首'),
  title='title.president_of_the_general_national_congress')
R(SOL, None, 'Nouri Abusahmain', '努里·阿布·萨赫曼', 2014, 2016, C, '4 August 2014–5 April 2016', SAME,
  x=('President of the rump General National Congress at Tripoli, rival to the House of Representatives (S217 R3 a)', '的黎波里残余国民大会主席，与众议院对立（S217 R3 a）'),
  title='title.president_of_the_general_national_congress', role=RV)
R(SOL, 'R023479', None, None, 2014, 2016, C, '5 August 2014–12 March 2016', '5 August 2014–30 March 2016',
  x=('President of the House of Representatives, the recognised head of state until the Presidential Council (2016)', '众议院议长，至总统委员会（2016年）前为公认之国家元首'),
  title='title.president_of_the_house_of_representatives')
R(SOL, None, 'Aguila Saleh Issa', '阿吉拉·萨利赫·伊萨', 2016, 2021, C, '12 March 2016–15 March 2021', '30 March 2016–10 March 2021',
  x=('Head of the House of Representatives at Tobruk, which did not accept the Government of National Accord (S217 R3 a)', '图卜鲁格众议院议长，不承认民族团结政府（S217 R3 a）'),
  title='title.president_of_the_house_of_representatives', role=RV)
R(SOL, None, 'Aguila Saleh Issa', '阿吉拉·萨利赫·伊萨', 2024, None, PR, 'not listed', '13 August 2024–',
  x=('Designated head of state by the House of Representatives when it withdrew recognition from the Presidential Council (S217 R3 a)', '众议院撤销对总统委员会之承认时'
     '被指定为国家元首（S217 R3 a）'), title='title.president_of_the_house_of_representatives', role=RV, src=SRCLN)
R(SOL, 'R023480', None, None, 2016, 2021, C, '30 March 2016–15 March 2021', '30 March 2016–10 March 2021',
  x=('Also prime minister of the Government of National Accord (no separate row)', '兼民族团结政府总理（不另列行）'), title='title.chairman_of_the_presidential_council')
R(SOL, 'R023481', None, None, 2021, None, C, '15 March 2021–', '10 March 2021–', x=('In office in November 2026 (news reports)', '2026年11月仍在任（新闻报道）'),
  title='title.chairman_of_the_presidential_council', src=SRCLN)
for nm, zh, s, e, le, we, role, acting, xe, xz in [
        ('Mahmoud Jibril', '马哈茂德·吉卜里勒', 2011, 2011, '5 March–23 October 2011', '23 March–23 October 2011', HG, F, 'Head of the NTC\'s executive board', '全国过渡委员会执行局主席'),
        ('Ali Tarhouni', '阿里·塔尔胡尼', 2011, 2011, '23 October–24 November 2011', SAME, HG, T, 'Caretaker', '看守'),
        ('Abdurrahim El-Keib', '阿卜杜勒-拉希姆·基卜', 2011, 2012, '24 November 2011–14 November 2012', SAME, HG, F, 'Interim prime minister of the NTC', '全国过渡委员会之临时总理'),
        ('Ali Zeidan', '阿里·扎伊丹', 2012, 2014, '14 November 2012–11 March 2014', SAME, HG, F, 'Removed by a vote of no confidence', '经不信任投票去职'),
        ('Abdullah al-Thani', '阿卜杜拉·萨尼', 2014, 2016, '11 March 2014–12 March 2016', '11 March 2014–30 March 2016', HG, F,
         'Recognised prime minister, from August 2014 at Tobruk and Bayda', '公认之总理，2014年8月起驻图卜鲁格与贝达'),
        ('Abdullah al-Thani', '阿卜杜拉·萨尼', 2016, 2021, '12 March 2016–15 March 2021', '30 March 2016–15 March 2021', RV, F,
         'Prime minister for the House of Representatives (S217 R3 a)', '众议院所立之总理（S217 R3 a）'),
        ('Omar al-Hassi', '奥马尔·哈西', 2014, 2015, '6 September 2014–31 March 2015', '6 September 2014–1 April 2015', RV, F,
         'Prime minister of the National Salvation Government at Tripoli (S217 R3 a)', '的黎波里救国政府总理（S217 R3 a）'),
        ('Khalifa al-Ghawil', '哈利法·古韦勒', 2015, 2016, '31 March 2015–5 April 2016', '1 April 2015–5 April 2016', RV, F,
         'Prime minister of the National Salvation Government at Tripoli (S217 R3 a)', '的黎波里救国政府总理（S217 R3 a）'),
        ('Khalifa al-Ghawil', '哈利法·古韦勒', 2016, 2017, '14 October 2016–16 March 2017', SAME, RV, F,
         'Recreated the National Salvation Government in part of Tripoli (S217 R3 a)', '于的黎波里部分地区重建救国政府（S217 R3 a）'),
        ('Abdul Hamid Dbeibeh', '阿卜杜勒-哈米德·德贝巴', 2021, None, '15 March 2021–', SAME, HG, F,
         'Prime minister of the Government of National Unity; in office in November 2026 (news reports)', '全国团结政府总理；2026年11月仍在任（新闻报道）'),
        ('Fathi Bashagha', '法特希·巴沙加', 2022, 2023, '3 March 2022–16 May 2023', SAME, RV, F,
         'Prime minister of the Government of National Stability for the House of Representatives (S217 R3 a)', '众议院所立民族稳定政府之总理（S217 R3 a）'),
        ('Osama Hammad', '奥萨马·哈马德', 2023, None, '16 May 2023–', SAME, RV, F,
         'Prime minister of the Government of National Stability at Benghazi, acting to 13 August 2024 (S217 R3 a)', '班加西民族稳定政府总理，至2024年8月13日为代理（S217 R3 a）')]:
    R(SOL, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role=role, acting=acting, src=SRCLN if e is None else None)

# --- the Sudan: 15 rows checked; 4 deleted (al-Azhari 1956–1958, Abboud as prime minister, al-Atta); 3 heads of government added
assert len(d.rulers(SUD)) == 19
DEL('R021320', 'Ismail al-Azhari', 'al-Azhari was prime minister in 1956; the head of state 1956–1958 was the five-member Sovereignty Council (a collective body, not entered)', SRCD)
DEL('R021323', 'Ibrahim Abboud', 'Abboud as prime minister 1958–1964 repeats his row as junta chief (military phase; A.3)', SRCD)
DEL('R022001', 'Hashem al-Atta', 'the communist coup of 19–22 July 1971 held power for three days (enwiki names Babiker al-Nur as its head); named in the phase note', SRCD)
for rid, s, e, le, we, title, role, xe, xz in [
        ('R021319', 1956, 1956, '1 January–5 July 1956', '1 January–8 July 1956', PM, HG,
         'Prime minister from 6 January 1954 under the condominium; the row starts with independence', '共管时期自1954年1月6日任总理；本行自独立起'),
        ('R021321', 1956, 1958, '5 July 1956–17 November 1958', '8 July 1956–18 November 1958', PM, HG, '', ''),
        ('R021322', 1958, 1964, '17 November 1958–16 November 1964', '17 November 1958–15 November 1964', 'title.chairman_of_the_supreme_council', 'head_of_state',
         'President of the Supreme Council of the Armed Forces and prime minister; resigned after the October revolution', '武装部队最高委员会主席兼总理；十月革命后辞职'),
        ('R021324', 1964, 1965, '30 October 1964–2 June 1965', '31 October 1964–14 June 1965', PM, HG, 'Head of the transitional government', '过渡政府首脑'),
        ('R021326', 1965, 1969, '10 June 1965–25 May 1969', '12 June 1965–25 May 1969', 'title.president_of_the_sovereignty_council', 'head_of_state',
         'Permanent president of the Sovereignty Council; sole head of state from 8 July 1965 (WorldStatesmen)', '主权委员会常任主席；1965年7月8日起为唯一国家元首（WorldStatesmen）'),
        ('R021325', 1965, 1966, '10 June 1965–25 July 1966', '14 June 1965–4 August 1966', PM, HG, '', ''),
        ('R021327', 1966, 1967, '27 July 1966–18 May 1967', '4 August 1966–18 May 1967', PM, HG, '', ''),
        ('R021328', 1967, 1969, '18 May 1967–25 May 1969', SAME, PM, HG, '', ''),
        ('R022000', 1969, 1971, '25 May 1969–19 July 1971', '25 May 1969–12 October 1971', 'title.chairman_of_the_nrcc', 'head_of_state',
         'Chairman of the Revolutionary Command Council; briefly deposed by the coup of 19–22 July 1971', '革命指挥委员会主席；1971年7月19—22日一度为政变所黜'),
        ('R022002', 1971, 1985, '22 July 1971–6 April 1985', '12 October 1971–6 April 1985', PRS, 'head_of_state',
         'President from 12 October 1971 and chairman of the Sudanese Socialist Union; the row starts with the single party; deposed', '1971年10月12日起任总统兼苏丹社会主义联盟主席；'
         '本行自一党制起；被废'),
        ('R022717', 1985, 1986, '6 April 1985–6 May 1986', SAME, 'title.chairman_of_the_transitional_military_council', 'head_of_state', '', ''),
        ('R022718', 1986, 1989, '6 May 1986–30 June 1989', SAME, 'title.chairman_of_the_supreme_council', 'head_of_state', 'Deposed', '被废'),
        ('R022719', 1989, 1993, '30 June 1989–11 April 2019', '30 June 1989–16 October 1993', 'title.chairman_of_the_rccns', 'head_of_state',
         'Chairman of the Revolutionary Command Council for National Salvation until it dissolved itself', '救国革命指挥委员会主席，至该会自行解散'),
        ('R022720', 1993, 2019, '30 June 1989–11 April 2019', '16 October 1993–11 April 2019', PRS, 'head_of_state', 'President from 16 October 1993; deposed by the army', '1993年10月16日起任总统；为军方所废'),
        ('R022721', 2019, 2019, '12 April–21 August 2019', '12 April–20 August 2019', 'title.chairman_of_the_transitional_military_council', 'head_of_state',
         'After Ibn Auf\'s one day', '继伊本·奥夫一日之后')]:
    R(SUD, rid, None, None, s, e, C, le, we, x=(xe, xz), title=title, role=role)
R(SUD, 'R022722', None, None, 2019, None, C, '21 August 2019–', '20 August 2019–',
  x=('Chairman of the Sovereignty Council through the coup of 25 October 2021 and the war; in office in November 2026 (news reports)', '历经2021年10月25日政变与战争任主权委员会主席；'
     '2026年11月仍在任（新闻报道）'), title='title.chairman_of_the_transitional_sovereignty_council', src=SRCDN)
for nm, zh, s, e, le, we, xe, xz in [
        ('Rashid Bakr', '拉希德·巴克尔', 1976, 1977, '11 August 1976–10 September 1977', SAME, 'The only prime minister of the single-party years other than Nimeiry himself',
         '一党制年代中尼迈里本人之外唯一之总理'),
        ('Sadiq al-Mahdi', '萨迪克·马赫迪', 1986, 1989, '6 May 1986–30 June 1989', SAME, 'Second tenure; deposed by the coup of 1989', '第二次任职；为1989年政变所废'),
        ('Abdalla Hamdok', '阿卜杜拉·哈姆杜克', 2019, 2021, '21 August 2019–25 October 2021', SAME,
         'Deposed by the coup; restored 21 November 2021–2 January 2022 under military rule (not entered, A.3)', '为政变所废；军人统治下2021年11月21日—2022年1月2日复任（不列，A.3）')]:
    R(SUD, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role=HG)

# --- the Government of Peace and Unity (new): Hemedti
R(GPU, None, 'Mohamed Hamdan Dagalo', '穆罕默德·哈姆丹·达加洛', 2025, None, C, '15 April 2025–', '30 August 2025–',
  x=('Commander of the Rapid Support Forces; president of the presidium of the Presidential Council (named 26 July 2025, sworn in 30 August 2025). Prime minister '
     'al-Ta\'ishi not entered (military rule, A.3)', '快速支援部队司令；总统委员会主席团主席（2025年7月26日任命，8月30日宣誓）。总理塔伊希不列（军人统治，A.3）'),
  title='title.president_of_the_presidential_council', alt=('Hemedti', '赫梅蒂'), src=';'.join((SRCG, NW)))
RUL = {r['ruler_id']: r for r in d.t['rulers']}

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Standard Arabic, the official language', '标准阿拉伯语，官方语言')
SUN = ('Sunni Islam, the religion of the state', '逊尼派伊斯兰教，国教')
SUNM = ('Sunni Islam (Maliki), the religion of the state', '逊尼派伊斯兰教（马利基派），国教')
ATT = [
    (KEG, 'government_type', 'gov.mon.constitutional', '', 1922, 1952, 'A king with a council of ministers under a prime minister; the constitutions of 1923 and 1930 (S296 D1 a)',
     '国王与首相领导之内阁；1923与1930年宪法（S296 D1 a）', C),
    (KEG, 'government_type', 'gov.military', '', 1952, 1953, 'The Free Officers\' Revolutionary Command Council ruling behind the regency (S296 D2 a)',
     '自由军官之革命指导委员会于摄政之后执政（S296 D2 a）', C),
    (KEG, 'language', 'lang.classical_arabic', 'official', 1922, 1953, *AR, C),
    (KEG, 'religion', 'rel.sunni_islam', 'official', 1922, 1953, 'Islam, the religion of the state under the constitution of 1923; a Coptic Christian minority',
     '1923年宪法所定之国教伊斯兰教；科普特基督教少数', C),
    (KEG, 'ethnic_group', 'eth.turkish', 'ruling', 1922, 1953, 'The house of Muhammad Ali, of Albanian-Turkish origin, and a Turco-Egyptian pasha elite',
     '源出阿尔巴尼亚—土耳其之穆罕默德·阿里王室及土耳其—埃及帕夏精英', PR),
    (REG_, 'government_type', 'gov.military', '', 1953, 1956, 'The Revolutionary Command Council of the Free Officers; parties dissolved (January 1953) (S296 D2 a)',
     '自由军官之革命指导委员会；政党解散（1953年1月）（S296 D2 a）', C),
    (REG_, 'government_type', 'gov.party', '', 1956, 1958, 'The constitution of 1956: Nasser\'s presidency with the Liberation Rally and the National Union (1957) as the only political organisation',
     '1956年宪法：纳赛尔任总统，解放大会与国民联盟（1957年）为唯一政治组织', PR),
    (REG_, 'language', 'lang.classical_arabic', 'official', 1953, 1958, *AR, C),
    (REG_, 'religion', 'rel.sunni_islam', 'official', 1953, 1958, *SUN, C),
    (REG_, 'ethnic_group', 'eth.arab', 'ruling', 1953, 1958, 'Egyptian army officers of the Free Officers', '自由军官之埃及军官', C),
    (ARE, 'government_type', 'gov.party', '', 1958, 1976, 'The National Union and from 1962 the Arab Socialist Union, the only legal political organisation (S296 D2 a)',
     '国民联盟及1962年起之阿拉伯社会主义联盟为唯一合法政治组织（S296 D2 a）', C),
    (ARE, 'government_type', 'gov.rep.presidential', '', 1976, 2011, 'Parties allowed (1976–1977); a presidential republic with the dominant National Democratic Party and a prime minister answerable to the president',
     '准许政党（1976—1977年）；总统制共和国，有主导之民族民主党与对总统负责之总理', C),
    (ARE, 'government_type', 'gov.military', '', 2011, 2012, 'The Supreme Council of the Armed Forces', '武装部队最高委员会', C),
    (ARE, 'government_type', 'gov.rep.presidential', '', 2012, 2013, 'An elected president; the constitution of December 2012', '民选总统；2012年12月宪法', PR),
    (ARE, 'government_type', 'gov.provisional', '', 2013, 2014, 'The interim president under the army\'s roadmap; the constitution of January 2014', '军方路线图下之临时总统；2014年1月宪法', C),
    (ARE, 'government_type', 'gov.rep.presidential', '', 2014, '', 'The president heads the executive and names the prime minister (the constitution of 2014, amended 2019)', '总统领导行政并任命总理（2014年宪法，2019年修订）', C),
    (ARE, 'ideology', 'ideo.arab_socialism', 'official', 1961, 1976, 'Nasser\'s Arab socialism of the July laws (1961) and the National Charter (1962)', '纳赛尔之阿拉伯社会主义：七月法令（1961年）与国民宪章（1962年）', C),
    (ARE, 'language', 'lang.classical_arabic', 'official', 1958, '', *AR, C),
    (ARE, 'religion', 'rel.sunni_islam', 'official', 1958, '', 'Islam, the religion of the state (the constitutions of 1971 and 2014); a Coptic Christian minority', '伊斯兰教为国教（1971与2014年宪法）；科普特基督教少数', C),
    (ARE, 'ethnic_group', 'eth.arab', 'ruling', 1958, '', 'Arabic-speaking Egyptians', '操阿拉伯语之埃及人', C),
    (KLY, 'government_type', 'gov.mon.constitutional', '', 1951, 1969, 'The constitution of 1951: a federal and from 1963 unitary constitutional monarchy with a prime minister', '1951年宪法：联邦制、1963年起单一制之君主立宪国，设首相', C),
    (KLY, 'language', 'lang.classical_arabic', 'official', 1951, 1969, *AR, C),
    (KLY, 'religion', 'rel.sunni_islam', 'official', 1951, 1969, 'Sunni Islam (Maliki), the religion of the state; the king head of the Sanusi order', '逊尼派伊斯兰教（马利基派）为国教；国王为赛努西教团之首', C),
    (KLY, 'ethnic_group', 'eth.arab', 'ruling', 1951, 1969, 'The Sanusi house and the Cyrenaican tribes', '赛努西王室与昔兰尼加诸部', C),
    (JAM, 'government_type', 'gov.military', '', 1969, 1977, 'The Revolutionary Command Council of the Free Officers', '自由军官之革命指挥委员会', C),
    (JAM, 'government_type', 'gov.personalist', '', 1977, 2011, 'Gaddafi\'s rule over the people\'s congresses and committees, the example of Appendix B', '卡扎菲凌驾人民代表大会与委员会之统治，附录B之例', C),
    (JAM, 'ideology', 'ideo.arab_socialism', 'official', 1969, 2011, 'Arab nationalism and socialism, from 1975 Gaddafi\'s Third International Theory (the Green Book)', '阿拉伯民族主义与社会主义，1975年起为卡扎菲之第三世界理论（绿皮书）', PR),
    (JAM, 'language', 'lang.classical_arabic', 'official', 1969, 2011, *AR, C),
    (JAM, 'religion', 'rel.sunni_islam', 'official', 1969, 2011, *SUNM, C),
    (JAM, 'ethnic_group', 'eth.arab', 'ruling', 1969, 2011, 'Gaddafi\'s Qadhadhfa and allied tribes of the centre and the Fezzan', '卡扎菲所属之卡扎法部及中部与费赞之盟部', PR),
    (SOL, 'government_type', 'gov.provisional', '', 2011, '', 'The Constitutional Declaration of 2011: interim bodies (the NTC, the GNC, the House of Representatives, the Presidential Council) pending a constitution',
     '2011年宪法宣言：待定宪法之临时机构（全国过渡委员会、国民大会、众议院、总统委员会）', C),
    (SOL, 'language', 'lang.classical_arabic', 'official', 2011, '', *AR, C),
    (SOL, 'religion', 'rel.sunni_islam', 'official', 2011, '', 'Islam the religion of the state and the sharia the main source of legislation (the Constitutional Declaration)', '伊斯兰教为国教，伊斯兰教法为立法主要来源（宪法宣言）', C),
    (SOL, 'ethnic_group', 'eth.arab', 'ruling', 2011, '', 'Arabic-speaking Libyans; Amazigh, Tuareg and Tebu minorities', '操阿拉伯语之利比亚人；阿马齐格、图阿雷格与图布少数', C),
    (SUD, 'government_type', 'gov.rep.parliamentary', '', 1956, 1958, 'The Transitional Constitution of 1956: a collective Sovereignty Council and a prime minister responsible to parliament', '1956年过渡宪法：集体主权委员会与对议会负责之总理', C),
    (SUD, 'government_type', 'gov.military', '', 1958, 1964, 'The Supreme Council of the Armed Forces under Abboud', '阿布德之武装部队最高委员会', C),
    (SUD, 'government_type', 'gov.rep.parliamentary', '', 1964, 1969, 'The restored Transitional Constitution: the Sovereignty Council and governments responsible to the assembly', '恢复之过渡宪法：主权委员会与对议会负责之政府', C),
    (SUD, 'government_type', 'gov.military', '', 1969, 1971, 'Nimeiry\'s Revolutionary Command Council', '尼迈里之革命指挥委员会', C),
    (SUD, 'government_type', 'gov.party', '', 1971, 1985, 'The Sudanese Socialist Union the only legal party; the constitution of 1973', '苏丹社会主义联盟为唯一合法政党；1973年宪法', C),
    (SUD, 'government_type', 'gov.military', '', 1985, 1986, 'The Transitional Military Council', '过渡军事委员会', C),
    (SUD, 'government_type', 'gov.rep.parliamentary', '', 1986, 1989, 'The Transitional Constitution of 1985: the Supreme Council and Sadiq al-Mahdi\'s governments', '1985年过渡宪法：最高委员会与萨迪克·马赫迪之政府', C),
    (SUD, 'government_type', 'gov.military', '', 1989, 2019, 'Bashir\'s Revolutionary Command Council for National Salvation (to 1993), then his presidency backed by the army and the National Congress; '
     'the elections of 1996–2015 under its control (S296 D3 a)', '巴希尔之救国革命指挥委员会（至1993年），继而由军方与全国大会党支持之总统任期；1996—2015年选举受其控制（S296 D3 a）', PR),
    (SUD, 'government_type', 'gov.provisional', '', 2019, 2021, 'The Constitutional Declaration of August 2019: a joint civilian-military Sovereignty Council and a civilian prime minister',
     '2019年8月宪法宣言：军民联合之主权委员会与文官总理', C),
    (SUD, 'government_type', 'gov.military', '', 2021, '', 'The army\'s Sovereignty Council after the coup of 25 October 2021; prime ministers appointed by it', '2021年10月25日政变后军方之主权委员会；总理由其任命', C),
    (SUD, 'ideology', 'ideo.islamism', 'official', 1983, 2019, 'The September Laws (1983) and the Islamist programme of the National Islamic Front and the National Congress', '九月法令（1983年）与民族伊斯兰阵线及全国大会党之伊斯兰纲领', PR),
    (SUD, 'language', 'lang.classical_arabic', 'official', 1956, '', 'Standard Arabic, the official language (English also official from 2005)', '标准阿拉伯语为官方语言（2005年起英语亦为官方语言）', C),
    (SUD, 'religion', 'rel.sunni_islam', 'official', 1956, '', 'Sunni Islam, the religion of the majority and of the state; Christians and traditional religions in the south (to 2011)', '逊尼派伊斯兰教为多数与国家之宗教；南方有基督徒与传统宗教（至2011年）', PR),
    (SUD, 'ethnic_group', 'eth.arab', 'ruling', 1956, '', 'The Arabic-speaking elite of the Nile valley', '尼罗河谷操阿拉伯语之精英', C),
    (GPU, 'government_type', 'gov.military', '', 2025, '', 'The RSF commander heads a nominally civilian Presidential Council and cabinet; the RSF rules the territory', '快速支援部队司令领导名义上之文官总统委员会与内阁；快速支援部队统治其地', PR),
    (GPU, 'language', 'lang.classical_arabic', 'official', 2025, '', *AR, C),
    (GPU, 'religion', 'rel.sunni_islam', 'official', 2025, '', 'Sunni Islam; the transitional constitution declares a secular state', '逊尼派伊斯兰教；过渡宪法宣布为世俗国家', PR),
    (GPU, 'ethnic_group', 'eth.baggara', 'ruling', 2025, '', 'The Rizeigat and other Baggara tribes of the RSF, with the Nuba of the SPLM-North', '快速支援部队之里宰加特等巴加拉诸部，与苏丹人民解放运动（北方）之努巴人', PR)]
for row in ATT:
    A(*row)
for pid_, pl, s, e, nen, nzh, cert, role in [
        (KEG, 'place.cairo', 1922, 1953, 'Cairo', '开罗', C, 'official'), (REG_, 'place.cairo', 1953, 1958, 'Cairo', '开罗', C, 'official'),
        (ARE, 'place.cairo', 1958, '', 'Cairo (the New Administrative Capital under construction)', '开罗（新行政首都在建）', C, 'official'),
        (KLY, 'place.tripoli_libya', 1951, 1969, 'Tripoli, co-capital with Benghazi', '的黎波里，与班加西同为首都', C, 'official'),
        (KLY, 'place.benghazi', 1951, 1969, 'Benghazi, co-capital to 1972', '班加西，至1972年为共同首都', C, 'official'),
        (JAM, 'place.tripoli_libya', 1969, 2011, 'Tripoli', '的黎波里', C, 'official'), (SOL, 'place.tripoli_libya', 2011, '', 'Tripoli (the eastern institutions at Tobruk and Benghazi from 2014)',
                                                                                         '的黎波里（2014年起东部机构驻图卜鲁格与班加西）', C, 'official'),
        (SUD, 'place.khartoum', 1956, '', 'Khartoum', '喀土穆', C, 'official'),
        (SUD, 'place.port_sudan', 2023, 2026, 'Port Sudan, the seat of the government during the war (WorldStatesmen: to 11 January 2026)', '苏丹港，战争期间政府驻地（WorldStatesmen：至2026年1月11日）', C, 'seat'),
        (GPU, 'place.nyala', 2025, '', 'Nyala', '尼亚拉', C, 'seat')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (KEG, 'official', 'Kingdom of Egypt', '埃及王国', 1922, 1953, 'Al-Mamlaka al-Misriyya', '埃及王国'),
        (REG_, 'official', 'Republic of Egypt', '埃及共和国', 1953, 1958, 'Jumhuriyyat Misr', '埃及共和国'),
        (ARE, 'conventional', 'Egypt', '埃及', 1958, '', 'The common name', '通称'),
        (KLY, 'official', 'United Kingdom of Libya', '利比亚联合王国', 1951, 1963, 'The federal kingdom', '联邦王国'),
        (KLY, 'official', 'Kingdom of Libya', '利比亚王国', 1963, 1969, 'The unitary kingdom from 27 April 1963', '1963年4月27日起之单一制王国'),
        (SOL, 'official', 'Libya', '利比亚', 2011, 2013, 'The name under the Constitutional Declaration', '宪法宣言下之国名'),
        (SOL, 'official', 'State of Libya', '利比亚国', 2013, '', 'Dawlat Libya, adopted by the General National Congress (January 2013)', '国民大会所定之名（2013年1月）'),
        (GPU, 'alternative', 'Tasis government', '建国联盟政府', 2025, '', 'After the Sudan Founding Alliance (Tasis) that formed it', '以组建该政府之苏丹建国联盟（Tasis）为名')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
EGS, LYS, SDS = ';'.join((W, EG)), ';'.join((W, LY)), ';'.join((W, SD))
EG_A = lambda y: (1010.4, y, 'published', EGS, C, 'enwiki "Egypt": 1,010,408 km²; the Sudan not counted', '英文维基“埃及”：1,010,408平方公里；不计苏丹')
EG_C = lambda p, y: (p, y, 'published', EGS, C, f'census of {y}', f'{y}年户口普查')
EG_E = lambda p, y, en, zh: (p, y, 'estimate', EGS, PR, en, zh)
LY_A = lambda y: (1759.5, y, 'published', LYS, C, 'enwiki "Libya": 1,759,541 km²', '英文维基“利比亚”：1,759,541平方公里')
LY_C = lambda p, y: (p, y, 'published', LYS, C, f'census of {y}', f'{y}年户口普查')
SD_A = lambda y: (2505.8, y, 'published', SDS, C, 'enwiki "Sudan": 2,505,813 km² before the secession of South Sudan', '英文维基“苏丹”：南苏丹独立前2,505,813平方公里')
SD_B = lambda y: (1886.1, y, 'published', SDS, C, 'enwiki "Sudan": 1,886,068 km² after 2011', '英文维基“苏丹”：2011年后1,886,068平方公里')
SD_E = lambda p, y: (p, y, 'estimate', SDS, PR, 'interpolated between the censuses of 1956 (10.26 million), 1973 (14.11) and 1983 (20.59)', '据1956年（1026万）、1973年（1411万）与1983年（2059万）户口普查内插')
MEAS = {
    KEG: [(*EG_A(1927), *EG_C(14.18, 1927)), (*EG_A(1947), *EG_C(18.97, 1947)),
          (*EG_A(1952), *EG_E(21.4, 1952, 'interpolated between the censuses of 1947 (18.97 million) and 1960 (26.09)', '据1947年（1897万）与1960年（2609万）户口普查内插'))],
    REG_: [(*EG_A(1955), *EG_E(23.1, 1955, 'interpolated between the censuses of 1947 and 1960', '据1947与1960年户口普查内插')),
           (*EG_A(1957), *EG_E(24.3, 1957, 'interpolated between the censuses of 1947 and 1960', '据1947与1960年户口普查内插'))],
    ARE: [(1195.6, 1960, 'published', EGS, C, 'Egypt 1,010.4 and Syria 185.2 (Cliopatria "United Arab Republic" 1,199.3)', '埃及1,010.4与叙利亚185.2（Cliopatria“阿拉伯联合共和国”1,199.3）',
           30.66, 1960, 'published', EGS, C, 'the censuses of 1960: Egypt 26.09, Syria 4.57', '1960年户口普查：埃及2609万，叙利亚457万'),
          (*EG_A(1966), *EG_C(30.08, 1966)),
          (950.1, 1976, 'gis', CLIO, C, 'Cliopatria "Arab Republic of Egypt" 1976–1982: Sinai under Israeli occupation not counted (§7b)', 'Cliopatria“阿拉伯埃及共和国”1976—1982年：'
           '以色列占领之西奈不计（§7b）', *EG_C(36.63, 1976)),
          (*EG_A(1996), *EG_C(59.31, 1996)),
          (*EG_A(2012), *EG_E(82, 2012, 'CAPMAS estimate', '埃及中央公共动员与统计局估计')),
          (*EG_A(2013), *EG_E(84, 2013, 'CAPMAS estimate', '埃及中央公共动员与统计局估计')),
          (*EG_A(2014), *EG_E(86, 2014, 'CAPMAS estimate', '埃及中央公共动员与统计局估计')),
          (*EG_A(2017), *EG_C(94.8, 2017))],
    KLY: [(*LY_A(1964), *LY_C(1.56, 1964))],
    JAM: [(*LY_A(1973), *LY_C(2.25, 1973)), (*LY_A(1984), *LY_C(3.64, 1984)), (*LY_A(2006), *LY_C(5.66, 2006))],
    SOL: [(*LY_A(2012), 6.2, 2012, 'estimate', LYS, PR, 'enwiki series estimate', '英文维基序列估计'),
          (*LY_A(2024), 7.36, 2024, 'estimate', ';'.join((W, LY, WL)), PR, 'WorldStatesmen estimate for 2024', 'WorldStatesmen之2024年估计')],
    SUD: [(*SD_A(1956), 10.26, 1956, 'published', SDS, C, 'census of 1955–1956', '1955—1956年户口普查'),
          (*SD_A(1960), *SD_E(11.1, 1960)), (*SD_A(1966), *SD_E(12.4, 1966)), (*SD_A(1970), *SD_E(13.4, 1970)),
          (*SD_A(1973), 14.11, 1973, 'published', SDS, PR, 'census of 1973 (the south undercounted)', '1973年户口普查（南方漏计）'),
          (*SD_A(1985), *SD_E(21.8, 1985)), (*SD_A(1988), *SD_E(23.0, 1988)),
          (*SD_A(1993), 24.94, 1993, 'published', SDS, PR, 'census of 1993', '1993年户口普查'),
          (*SD_A(2008), 39.15, 2008, 'published', SDS, C, 'census of 2008 with the south (30.89 in the north)', '2008年户口普查含南方（北方3089万）'),
          (*SD_B(2020), 44.4, 2020, 'estimate', SDS, PR, 'UN estimate', '联合国估计'),
          (*SD_B(2024), 50.47, 2024, 'estimate', ';'.join((W, SD, WS)), PR, 'WorldStatesmen estimate for 2024; millions displaced by the war', 'WorldStatesmen之2024年估计；战争致数百万人流离')],
    GPU: [(550, 2025, 'estimate', SRCG, DI, 'the five Darfur states without parts of North Darfur, West Kordofan and parts of North and South Kordofan (November 2025)',
           '五个达尔富尔州（北达尔富尔部分除外）、西科尔多凡及南北科尔多凡部分（2025年11月）',
           10, 2025, 'estimate', SRCG, DI, 'Darfur and West Kordofan at the census of 2008 (about 8.8 million) grown and less the refugees in Chad',
           '据2008年户口普查达尔富尔与西科尔多凡约880万人推算并扣除逃往乍得之难民')]}
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v)

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E03537', ARE, 'party', '', source=SRCE)    # North Yemen civil war (1962–1970)
# Egypt
ev('Unilateral Declaration of Egyptian Independence', '埃及单方面独立宣言', 'evt.independence', 1922, 1922, [(KEG, 'party', ST_), (GBR, 'party', '')],
   'Britain ended its protectorate (28 February 1922), reserving four matters to its discretion; Sultan Fuad took the title of king (15 March 1922).',
   '英国结束其保护国（1922年2月28日），保留四项事务由其裁量；苏丹福阿德称王（1922年3月15日）。', SRCE, wikidata='Q2583161')
ev('Egyptian constitution of 1923', '1923年埃及宪法', 'evt.constitution', 1923, 1923, [(KEG, 'party', '')],
   'The constitution of 19 April 1923 made Egypt a parliamentary monarchy with a bicameral parliament; the Wafd won the first elections (January 1924).',
   '1923年4月19日宪法使埃及成为设两院之议会君主国；华夫脱党赢得首届选举（1924年1月）。', SRCE, wikidata='Q2898743')
ev('Anglo-Egyptian treaty of 1936', '1936年英埃条约', 'evt.treaty', 1936, 1936, [(KEG, 'party', PH_), (GBR, 'party', '')],
   'Nahhas\'s government and Britain signed a treaty of alliance (26 August 1936): British forces limited to the canal zone, Egypt admitted to the League of Nations (1937).',
   '纳哈斯政府与英国签订同盟条约（1936年8月26日）：英军限于运河区，埃及加入国际联盟（1937年）。', SRCE, wikidata='Q617634')
ev('Abdeen Palace incident', '阿卜丁宫事件', 'evt.coup', 1942, 1942, [(KEG, 'party', ''), (GBR, 'party', '')],
   'British tanks surrounded the Abdeen Palace and the ambassador forced Farouk to appoint Nahhas prime minister (4 February 1942).',
   '英军坦克包围阿卜丁宫，大使迫法鲁克任命纳哈斯为首相（1942年2月4日）。', SRCE, wikidata='Q4664717')
ev('Cairo fire', '开罗大火', 'evt.revolt', 1952, 1952, [(KEG, 'party', '')],
   'Riots after the British attack on the Ismailia police burned the European centre of Cairo (26 January 1952, Black Saturday); the king dismissed Nahhas.',
   '英军攻击伊斯梅利亚警察后之骚乱焚毁开罗欧洲区（1952年1月26日，黑色星期六）；国王罢免纳哈斯。', SRCE, wikidata='Q2015343')
ev('Egyptian revolution of 1952', '1952年埃及革命', 'evt.coup', 1952, 1952, [(KEG, 'party', PH_)],
   'The Free Officers under Naguib and Nasser seized power (23 July 1952) and forced Farouk to abdicate for his infant son (26 July 1952).',
   '纳吉布与纳赛尔领导之自由军官夺权（1952年7月23日），迫法鲁克让位于其幼子（1952年7月26日）。', SRCE, wikidata='Q1780431')
ev('Declaration of the Republic of Egypt', '埃及宣布共和', 'evt.revolution', 1953, 1953, [(KEG, 'affected', EN_), (REG_, 'party', ST_)],
   'The Revolutionary Command Council abolished the monarchy and proclaimed the republic with Naguib as president (18 June 1953).',
   '革命指导委员会废除君主制，宣布共和，以纳吉布为总统（1953年6月18日）。', SRCE)
ev('Egyptian constitution of 1956', '1956年埃及宪法', 'evt.constitution', 1956, 1956, [(REG_, 'party', PH_)],
   'A presidential constitution approved by referendum (23 June 1956), which also elected Nasser president; the Revolutionary Command Council dissolved itself.',
   '经公投通过之总统制宪法（1956年6月23日），同时选举纳赛尔为总统；革命指导委员会自行解散。', SRCE)
ev('Formation of the United Arab Republic', '阿拉伯联合共和国成立', 'evt.unification', 1958, 1958, [(REG_, 'affected', EN_), (SYR, 'affected', EN_), (ARE, 'party', ST_)],
   'Egypt and Syria merged into the United Arab Republic, approved by referendums (21 February 1958) and proclaimed on 22 February 1958 with Nasser as president.',
   '埃及与叙利亚合并为阿拉伯联合共和国，经公投通过（1958年2月21日），于1958年2月22日宣布，纳赛尔为总统。', SRCE)
ev('Syrian secession from the United Arab Republic', '叙利亚退出阿拉伯联合共和国', 'evt.coup', 1961, 1961, [(ARE, 'affected', PH_), (SYR, 'party', ST_)],
   'Syrian officers seized Damascus (28 September 1961) and restored Syrian independence; Nasser accepted the secession, keeping the name of the union for Egypt.',
   '叙利亚军官夺取大马士革（1961年9月28日），恢复叙利亚独立；纳赛尔接受其退出，埃及沿用联合之国名。', SRCE)
ev('Death of Gamal Abdel Nasser', '纳赛尔去世', 'evt.succession', 1970, 1970, [(ARE, 'party', '')],
   'Nasser died of a heart attack (28 September 1970) after the Arab summit on Black September; vice-president Sadat succeeded him (15 October 1970).',
   '纳赛尔于黑九月阿拉伯峰会后死于心脏病（1970年9月28日）；副总统萨达特继任（1970年10月15日）。', SRCE)
ev('Corrective revolution (Egypt)', '纠偏革命（埃及）', 'evt.coup', 1971, 1971, [(ARE, 'party', '')],
   'Sadat purged Ali Sabri\'s faction (15 May 1971) and had the constitution of September 1971 adopted, renaming the state the Arab Republic of Egypt.',
   '萨达特清洗阿里·萨布里一派（1971年5月15日），并通过1971年9月宪法，改国名为阿拉伯埃及共和国。', SRCE, wikidata='Q15063100')
ev('Federation of Arab Republics', '阿拉伯共和国联邦', 'evt.unification', 1972, 1977, [(ARE, 'party', ''), (JAM, 'party', ''), (SYR, 'party', '')],
   'A loose federation of Egypt, Libya and Syria approved by referendums (1971), in force from 1 January 1972, with common flags but no common government; dissolved in 1977.',
   '埃及、利比亚与叙利亚之松散联邦，经公投通过（1971年），1972年1月1日生效，有共同旗帜而无共同政府；1977年解散。', SRCE, wikidata='Q44642')
ev('Return to multiparty politics in Egypt', '埃及恢复多党政治', 'evt.reform', 1976, 1977, [(ARE, 'party', PH_)],
   'Sadat let the three platforms of the Arab Socialist Union become parties (11 November 1976); the Political Parties Law (June 1977) ended the single organisation.',
   '萨达特准许阿拉伯社会主义联盟之三个论坛改为政党（1976年11月11日）；政党法（1977年6月）结束单一组织。', SRCE)
ev('Assassination of Anwar Sadat', '萨达特遇刺', 'evt.assassination', 1981, 1981, [(ARE, 'party', PH_)],
   'Islamist officers shot Sadat at the October victory parade (6 October 1981); Mubarak was confirmed president by referendum (14 October 1981).',
   '伊斯兰主义军官于十月胜利阅兵时枪杀萨达特（1981年10月6日）；穆巴拉克经公投确认为总统（1981年10月14日）。', SRCE, wikidata='Q2756743')
ev('Egyptian revolution of 2011', '2011年埃及革命', 'evt.revolution', 2011, 2011, [(ARE, 'party', PH_)],
   'Eighteen days of protests centred on Tahrir Square (25 January–11 February 2011) forced Mubarak to resign and hand power to the military council.',
   '以解放广场为中心之十八日抗议（2011年1月25日—2月11日）迫使穆巴拉克辞职并将权力交予军事委员会。', SRCE, wikidata='Q29198')
ev('2012 Egyptian presidential election', '2012年埃及总统选举', 'evt.election', 2012, 2012, [(ARE, 'party', PH_)],
   'Mohamed Morsi of the Muslim Brotherhood won the run-off against Ahmed Shafik and took office on 30 June 2012.', '穆斯林兄弟会之穆罕默德·穆尔西于决选中胜艾哈迈德·沙菲克，于2012年6月30日就职。',
   SRCE, wikidata='Q861684')
ev('2013 Egyptian coup d\'état', '2013年埃及政变', 'evt.coup', 2013, 2013, [(ARE, 'party', PH_)],
   'After mass protests the army under Sisi deposed Morsi (3 July 2013) and named the chief justice Adly Mansour interim president; the Rabaa sit-in was dispersed in August.',
   '大规模抗议后，塞西领导之军方废黜穆尔西（2013年7月3日），任命首席大法官阿德利·曼苏尔为临时总统；8月驱散拉巴阿静坐。', SRCE, wikidata='Q13605743')
ev('2014 Egyptian presidential election', '2014年埃及总统选举', 'evt.election', 2014, 2014, [(ARE, 'party', PH_)],
   'Abdel Fattah el-Sisi was elected president (May 2014) and took office on 8 June 2014.', '阿卜杜勒-法塔赫·塞西当选总统（2014年5月），于2014年6月8日就职。', SRCE, wikidata='Q14303464')
# Libya
ev('Libyan independence', '利比亚独立', 'evt.independence', 1951, 1951, [(KLY, 'party', ST_), (GBR, 'affected', ''), (FR_4, 'affected', '')],
   'Under the UN resolution of 21 November 1949, Idris proclaimed the independence of the United Kingdom of Libya (24 December 1951).',
   '依1949年11月21日联合国决议，伊德里斯宣布利比亚联合王国独立（1951年12月24日）。', SRCL)
ev('Abolition of the Libyan federation', '废除利比亚联邦', 'evt.reform', 1963, 1963, [(KLY, 'party', '')],
   'A constitutional amendment (27 April 1963) abolished the three provinces\' autonomy and renamed the state the Kingdom of Libya.',
   '修宪（1963年4月27日）废除三省自治，改国名为利比亚王国。', SRCL)
ev('1969 Libyan revolution', '1969年利比亚革命', 'evt.coup', 1969, 1969, [(KLY, 'affected', EN_), (JAM, 'party', ST_)],
   'Gaddafi\'s Free Officers seized power without bloodshed while Idris was in Turkey (1 September 1969) and proclaimed the Libyan Arab Republic.',
   '伊德里斯在土耳其期间，卡扎菲之自由军官不流血夺权（1969年9月1日），宣布阿拉伯利比亚共和国。', SRCL, wikidata='Q6107218')
ev('Declaration on the Establishment of the Authority of the People', '人民权力确立宣言', 'evt.constitution', 1977, 1977, [(JAM, 'party', PH_)],
   'The General People\'s Congress adopted the declaration at Sabha (2 March 1977), founding the Jamahiriya and dissolving the Revolutionary Command Council.',
   '全国人民代表大会于塞卜哈通过该宣言（1977年3月2日），建立民众国并解散革命指挥委员会。', SRCL, wikidata='Q20065125')
ev('Chadian–Libyan war', '乍得—利比亚战争', 'evt.war', 1978, 1987, [(JAM, 'party', '')],
   'Libya intervened in Chad\'s civil war from the Aouzou Strip; the Toyota War (1987) drove its army out of northern Chad.', '利比亚自奥祖地带介入乍得内战；丰田战争（1987年）'
   '将其军逐出乍得北部。', SRCL)
ev('1986 United States bombing of Libya', '1986年美国轰炸利比亚', 'evt.battle', 1986, 1986, [(JAM, 'affected', '')],
   'American aircraft struck Tripoli and Benghazi (15 April 1986) in retaliation for the Berlin discotheque bombing.', '美国飞机轰炸的黎波里与班加西（1986年4月15日），以报复柏林迪斯科舞厅爆炸案。',
   SRCL, wikidata='Q922661')
ev('United Nations sanctions on Libya', '联合国对利比亚之制裁', 'evt.economic_crisis', 1992, 1999, [(JAM, 'affected', '')],
   'Security Council resolutions 748 (1992) and 883 (1993) imposed an air, arms and partial oil-equipment embargo until Libya surrendered the Lockerbie suspects.',
   '安理会第748（1992年）与883（1993年）号决议实施航空、武器与部分石油设备禁运，至利比亚交出洛克比嫌犯。', SRCL, wikidata='Q2181855')
ev('Suspension of the United Nations sanctions on Libya', '中止联合国对利比亚之制裁', 'evt.treaty', 1999, 1999, [(JAM, 'party', PH_)],
   'Libya handed over the two Lockerbie suspects (5 April 1999) and the UN sanctions were suspended, opening its return to international relations.',
   '利比亚交出两名洛克比嫌犯（1999年4月5日），联合国制裁中止，开启其重返国际关系。', SRCL)
ev('Libyan civil war (2011)', '2011年利比亚内战', 'evt.civil_war', 2011, 2011, [(JAM, 'affected', EN_), (SOL, 'party', ST_)],
   'The uprising of February 2011 became a civil war; NATO intervened under resolution 1973, the rebels took Tripoli (August) and Gaddafi was killed at Sirte (20 October 2011).',
   '2011年2月之起义演为内战；北约依第1973号决议介入，反对派攻克的黎波里（8月），卡扎菲死于苏尔特（2011年10月20日）。', SRCL, wikidata='Q81545')
ev('Libyan civil war (2014–2020)', '利比亚内战（2014—2020年）', 'evt.civil_war', 2014, 2020, [(SOL, 'party', PH_)],
   'After the elections of June 2014 Haftar\'s Operation Dignity and the Libya Dawn coalition split the country between the House of Representatives and Tripoli; '
   'the ceasefire of 23 October 2020 ended the war.', '2014年6月选举后，哈夫塔尔之“尊严行动”与“利比亚黎明”联盟使全国分裂为众议院与的黎波里两方；2020年10月23日停火结束战争。',
   SRCL, wikidata='Q16911838')
ev('Libyan Political Agreement', '利比亚政治协议', 'evt.treaty', 2015, 2015, [(SOL, 'party', '')],
   'Signed at Skhirat (17 December 2015) under UN auspices, it created the Presidential Council and the Government of National Accord, which reached Tripoli in March 2016.',
   '于联合国主持下在斯基拉特签署（2015年12月17日），设总统委员会与民族团结政府，后者于2016年3月进入的黎波里。', SRCL)
# Sudan
ev('Sudanese independence', '苏丹独立', 'evt.independence', 1956, 1956, [(SUD, 'party', ST_), (GBR, 'affected', ''), (REG_, 'affected', '')],
   'The Sudanese parliament declared independence (19 December 1955), effective 1 January 1956, ending the Anglo-Egyptian condominium.',
   '苏丹议会宣布独立（1955年12月19日），1956年1月1日生效，结束英埃共管。', SRCD)
ev('1958 Sudanese coup d\'état', '1958年苏丹政变', 'evt.coup', 1958, 1958, [(SUD, 'party', PH_)],
   'General Ibrahim Abboud took power (17 November 1958), reportedly at the invitation of the prime minister Abdallah Khalil.', '易卜拉欣·阿布德将军夺权（1958年11月17日），'
   '据称应总理阿卜杜拉·哈利勒之邀。', SRCD, wikidata='Q102883329')
ev('October 1964 Revolution', '1964年十月革命', 'evt.revolution', 1964, 1964, [(SUD, 'party', PH_)],
   'Strikes and demonstrations in Khartoum (21–30 October 1964) forced Abboud to hand power to a civilian transitional government.', '喀土穆罢工与示威（1964年10月21—30日）'
   '迫使阿布德将权力交予文官过渡政府。', SRCD)
ev('1969 Sudanese coup d\'état', '1969年苏丹政变', 'evt.coup', 1969, 1969, [(SUD, 'party', PH_)],
   'Colonel Gaafar Nimeiry and the Free Officers seized power (25 May 1969) and proclaimed the Democratic Republic of the Sudan.', '加法尔·尼迈里上校与自由军官夺权（1969年5月25日），'
   '宣布苏丹民主共和国。', SRCD, wikidata='Q21515053')
ev('1971 Sudanese coup attempt', '1971年苏丹未遂政变', 'evt.coup', 1971, 1971, [(SUD, 'party', '')],
   'Communist officers under Hashem al-Atta deposed Nimeiry (19 July 1971); he was restored three days later and the communist leaders were executed.',
   '哈希姆·阿塔领导之共产党军官废黜尼迈里（1971年7月19日）；三日后尼迈里复位，共产党首领被处决。', SRCD)
ev('Addis Ababa Agreement (1972)', '亚的斯亚贝巴协定（1972年）', 'evt.treaty', 1972, 1972, [(SUD, 'party', '')],
   'The agreement with the Anyanya (27 February 1972) ended the first civil war and gave the south regional autonomy.', '与阿尼亚尼亚之协定（1972年2月27日）结束第一次内战，予南方地区自治。',
   SRCD, wikidata='Q2082182')
ev('Second Sudanese Civil War', '第二次苏丹内战', 'evt.civil_war', 1983, 2005, [(SUD, 'party', '')],
   'The war between the government and the SPLA in the south, begun after the abrogation of southern autonomy and the September Laws (1983), killed about two million people.',
   '废除南方自治与九月法令（1983年）后，政府与南方苏丹人民解放军之战争，死者约二百万。', SRCD, wikidata='Q842380')
ev('1985 Sudanese coup d\'état', '1985年苏丹政变', 'evt.coup', 1985, 1985, [(SUD, 'party', PH_)],
   'After an uprising in Khartoum the army under Swar al-Dahab deposed Nimeiry (6 April 1985) and promised elections within a year.', '喀土穆起义后，苏瓦尔·达哈卜领导之军方废黜尼迈里'
   '（1985年4月6日），承诺一年内选举。', SRCD, wikidata='Q63099653')
ev('1986 Sudanese general election', '1986年苏丹大选', 'evt.election', 1986, 1986, [(SUD, 'party', PH_)],
   'The Umma party won the elections of April 1986; Sadiq al-Mahdi formed a coalition and al-Mirghani chaired the Supreme Council (6 May 1986).', '乌玛党赢得1986年4月选举；'
   '萨迪克·马赫迪组建联合政府，米尔加尼主持最高委员会（1986年5月6日）。', SRCD)
ev('1989 Sudanese coup d\'état', '1989年苏丹政变', 'evt.coup', 1989, 1989, [(SUD, 'party', PH_)],
   'Brigadier Omar al-Bashir, backed by the National Islamic Front, seized power (30 June 1989).', '民族伊斯兰阵线支持之奥马尔·巴希尔准将夺权（1989年6月30日）。', SRCD, wikidata='Q606081')
ev('War in Darfur', '达尔富尔战争', 'evt.civil_war', 2003, 2020, [(SUD, 'party', '')],
   'Rebels in Darfur rose in 2003; the government and the Janjaweed militias, later the RSF, waged a campaign the ICC treated as genocide; the Juba agreement (2020) ended it formally.',
   '达尔富尔叛军于2003年起事；政府与金戈威德民兵（后之快速支援部队）展开国际刑事法院视为种族灭绝之征讨；朱巴协议（2020年）正式结束之。', SRCD, wikidata='Q190758')
ev('Comprehensive Peace Agreement', '全面和平协议', 'evt.treaty', 2005, 2005, [(SUD, 'party', PH_)],
   'Signed at Naivasha (9 January 2005), it ended the second civil war, set up the Interim National Constitution (July 2005) and promised the south a referendum.',
   '于奈瓦沙签署（2005年1月9日），结束第二次内战，制定临时国家宪法（2005年7月），并许南方公投。', SRCD, wikidata='Q1424647')
ev('Independence of South Sudan', '南苏丹独立', 'evt.independence', 2011, 2011, [(SUD, 'affected', ''), (SSD, 'party', '')],
   'After the referendum of January 2011 South Sudan became independent (9 July 2011), taking about a quarter of the Sudan\'s territory and most of its oil.',
   '2011年1月公投后南苏丹独立（2011年7月9日），带走苏丹约四分之一领土与大部分石油。', SRCD)
ev('Sudanese revolution', '苏丹革命', 'evt.revolution', 2018, 2019, [(SUD, 'party', PH_)],
   'Protests from December 2018 led the army to depose Bashir (11 April 2019); after the massacre of June 2019 the Constitutional Declaration (17 August 2019) set up a joint '
   'Sovereignty Council and Hamdok\'s civilian government.', '2018年12月起之抗议促使军方废黜巴希尔（2019年4月11日）；2019年6月屠杀后，宪法宣言（2019年8月17日）设联合主权委员会与'
   '哈姆杜克之文官政府。', SRCD, wikidata='Q60289711')
ev('2021 Sudanese coup d\'état', '2021年苏丹政变', 'evt.coup', 2021, 2021, [(SUD, 'party', PH_)],
   'Burhan dissolved the transitional government and arrested Hamdok (25 October 2021), ending the civilian partnership.', '布尔汉解散过渡政府并逮捕哈姆杜克（2021年10月25日），结束军民合作。',
   SRCD, wikidata='Q109229068')
ev('Sudanese civil war (2023–present)', '苏丹内战（2023年至今）', 'evt.civil_war', 2023, '', [(SUD, 'party', ''), (GPU, 'party', '')],
   'War between the Sudanese Armed Forces and the Rapid Support Forces from 15 April 2023; the army retook Khartoum (2025) while the RSF took El Fasher and held Darfur.',
   '自2023年4月15日起苏丹武装部队与快速支援部队之战争；军方收复喀土穆（2025年），快速支援部队攻占法希尔并据达尔富尔。', SRCD, wikidata='Q117716414')
ev('Formation of the Government of Peace and Unity', '和平与团结政府成立', 'evt.revolt', 2025, 2025, [(GPU, 'party', ST_), (SUD, 'affected', '')],
   'Hemedti announced the RSF\'s government (15 April 2025); its Presidential Council and cabinet were named at Nyala (26 July 2025) and sworn in (30 August 2025).',
   '赫梅蒂宣布快速支援部队之政府（2025年4月15日）；其总统委员会与内阁于尼亚拉任命（2025年7月26日）并宣誓就职（2025年8月30日）。', SRCG)
ev('Siege of El Fasher', '法希尔围城', 'evt.siege', 2024, 2025, [(SUD, 'party', ''), (GPU, 'party', '')],
   'The RSF besieged the last army stronghold in Darfur from May 2024 and took it in October 2025 amid mass killings of civilians.', '快速支援部队自2024年5月围困军方在达尔富尔之最后据点，'
   '于2025年10月攻占，伴随大规模屠杀平民。', SRCG, wikidata='Q118219527')
EV_IDS = [e for e in EV_IDS if e]

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='The Sanusi order in the eastern Sahara (c. 1856–1913) and the Fezzan (1915–1923)', name_zh='东撒哈拉之赛努西教团（约1856—1913年）与费赞（1915—1923年）',
  start=1856, end=1923, start_precision='circa', outcome='i3', related_polity_id=KLY, source=SRCX,
  reason_en='Tested (S284 C080, S296): from Jaghbub (1856) and Kufra (1895) the heads of the Sanusi order ran a network of lodges along the oases of Cyrenaica and the eastern '
  'Sahara, collected tithes, armed their followers and fought the French in Kanem and Borku (1901–1913); in the Fezzan Sayyid Muhammad al-Abid ruled for the order in 1909–1914 '
  'and 1915–1923 (WorldStatesmen). A religious order that proclaimed no state, under the Ottoman governors of Benghazi until 1912 and then at war with Italy, its authority '
  'running beside the governors\' in the coastal towns (I3 dual power; the S151 R6 note)',
  reason_zh='检验（S284 C080，S296）：赛努西教团首领自杰格布卜（1856年）与库夫拉（1895年）经营昔兰尼加与东撒哈拉诸绿洲之道堂网络，征什一税，武装信众，于加涅姆与博尔库抗法'
  '（1901—1913年）；费赞由赛义德·穆罕默德·阿比德代教团统治于1909—1914与1915—1923年（WorldStatesmen）。为未宣布国家之宗教教团，1912年前处班加西奥斯曼总督之下，其后与意大利'
  '交战，其权力于沿海城镇与总督并行（I3双重权力；S151 R6注）')
X(name_en='The Sanusi emirate of the interior under the al-Rajma accord (1920–1923)', name_zh='拉杰马协定下之赛努西内陆埃米尔国（1920—1923年）', start=1920, end=1923,
  outcome='i1', related_polity_id=ITA, source=SRCX,
  reason_en='Tested (S284 C080, S296): by the al-Rajma accord (25 October 1920) Italy recognised Idris as emir of the oases of the interior (Jaghbub, Awjila, Jalu, Kufra) with '
  'his own administration, under Italian sovereignty and with joint military camps; Italy repudiated it and resumed the war (1923). An autonomy within the Italian colony of '
  'Cyrenaica (I1), recorded with the Kingdom of Italy',
  reason_zh='检验（S284 C080，S296）：依拉杰马协定（1920年10月25日），意大利承认伊德里斯为内陆诸绿洲（杰格布卜、奥吉拉、贾卢、库夫拉）之埃米尔，自有行政，处意大利主权之下并设'
  '联合军营；意大利废约复战（1923年）。为意属昔兰尼加殖民地内之自治（I1），记于意大利王国')
X(name_en='Emirate of Cyrenaica (1949–1951)', name_zh='昔兰尼加埃米尔国（1949—1951年）', start=1949, end=1951, outcome='i2_t1', related_polity_id=GBR, source=SRCX,
  reason_en='Tested (S284 C080, S296): Idris proclaimed Cyrenaica an independent emirate at Benghazi (1 March 1949), recognised by Britain (1 June 1949), which kept defence, '
  'foreign affairs and a resident (Eric de Candole) under the British military administration; the UN resolution of 21 November 1949 directed the independence of all Libya, '
  'which the emirate joined (24 December 1951). Fails I2 T1; Idris\'s span starts with the Kingdom of Libya (P01143)',
  reason_zh='检验（S284 C080，S296）：伊德里斯于班加西宣布昔兰尼加为独立埃米尔国（1949年3月1日），英国承认之（1949年6月1日），而于英国军事管理下保留国防、外交与驻扎官（埃里克·'
  '德坎多尔）；1949年11月21日联合国决议规定全利比亚独立，埃米尔国并入之（1951年12月24日）。不符I2 T1；伊德里斯之时段始于利比亚王国（P01143）')
X(name_en='Al-Baruni\'s government in the Jabal Nafusa (1911–1913) and the Tripolitanian Republic (1918–1922)', name_zh='巴鲁尼于内富塞山之政府（1911—1913年）与的黎波里塔尼亚共和国'
  '（1918—1922年）', start=1911, end=1922, outcome='i3', related_polity_id=ITA, source=SRCX,
  reason_en='Tested (S284 C087, S296 D5 a): Sulayman al-Baruni held the Ibadi Jabal Nafusa against Italy (October 1911–March 1913). The Tripolitanian Republic, proclaimed at '
  'Msallata (16 November 1918) with a council of four and a consultative council of 24 chiefs, held the hinterland between the Nafusa mountains and Misrata while Italy kept '
  'Tripoli and Homs; its leaders accepted the Italian statute and dissolved it (12 July 1919), re-founded it as a reform committee (November 1919) and fell into civil war (from '
  'August 1920) before the Italian reconquest (1922–1923). Two organs whose four leaders acted separately, no common forces or administration, and under eight months of '
  'independence before the statute: no government that ran a territory for about a year (I3; the v1.57 note)',
  reason_zh='检验（S284 C087，S296 D5 a）：苏莱曼·巴鲁尼据伊巴德派之内富塞山抗意大利（1911年10月—1913年3月）。的黎波里塔尼亚共和国于迈塞拉泰宣布（1918年11月16日），设四人委员会'
  '与24名酋长之协商会议，据内富塞山至米苏拉塔间之腹地，意大利仅保有的黎波里与霍姆斯；其领袖接受意大利规约并解散之（1919年7月12日），复改组为改革委员会（1919年11月），'
  '1920年8月起陷入内战，终为意大利再征服（1922—1923年）。二机构之四首领各自为政，无共同军队与行政，接受规约前独立不足八月：非治理领土约一年之政府（I3；v1.57注）')
X(name_en='Rebellion of Petubastis III (c. 522–520 BCE)', name_zh='佩图巴斯提斯三世之叛（约公元前522—前520年）', start=-522, end=-520, start_precision='circa', end_precision='circa',
  outcome='i3', related_polity_id='P00085', source=';'.join((W, EG)),
  reason_en='Tested at the G12 close (carried from S286; S296 D7 a): Seheruibre Petubastis, probably of the Saite line, took the royal titulary in the disorder after '
  'Cambyses\' death, may have had his residence at Amheida in the Dakhla Oasis (temple blocks with his titulary) and was crowned at Memphis, before Darius I restored '
  'Persian rule (c. 520 BCE). A rebel king known from a few monuments and seals, with no attested territory held for about a year against the satrap (I3, as Inaros X1189)',
  reason_zh='于G12收尾时检验（承自S286；S296 D7 a）：塞赫鲁伊布雷·佩图巴斯提斯或出自赛斯王系，于冈比西斯死后之乱中称王，或驻达赫拉绿洲之阿姆海达（神庙石块有其王衔），'
  '并于孟菲斯加冕，后大流士一世恢复波斯统治（约公元前520年）。为仅见于少数遗物与印章之叛王，无证据表明其据有领土约一年以抗总督（I3，同伊纳罗斯X1189）')
X(name_en='Psammetichus IV, a possible rebel king (480s BCE)', name_zh='普萨美提克四世，或为叛王（公元前480年代）', start=-487, end=-484, start_precision='decade', end_precision='decade',
  outcome='i4', related_polity_id='P00085', source=';'.join((W, EG)),
  reason_en='Tested at the G12 close (carried from S286): a ruler proposed by Cruz-Uribe (1980) from a Demotic papyrus of a year 2, a sistrum handle, a scarab and an ushabti, '
  'perhaps the leader of the revolt at Xerxes\' accession or Inaros\' father; the attestations cannot be tied to one ruler (I4)',
  reason_zh='于G12收尾时检验（承自S286）：克鲁兹-乌里韦（1980年）据第二年之世俗体纸草、叉铃柄、圣甲虫与沙布提俑所拟之统治者，或为薛西斯即位时叛乱之首领，或为伊纳罗斯之父；诸证据'
  '无法归于一人（I4）')
assert X_NEW == ['X1252', 'X1253', 'X1254', 'X1255', 'X1256', 'X1257'], X_NEW

# ------------------------------------------------------------------ 9. administrations (W10)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, q, src in [
        ('British occupation of Egypt (1882–1914)', '英国占领埃及（1882—1914年）', 'military_occupation', 1882, 1914, GBR, EGO, 'EGY', C,
         'From the defeat of Urabi at Tel el-Kebir (13 September 1882): the khedives reigned under the British agent and consul-general (Cromer 1883–1907), whose "advice" bound '
         'the ministers, the "veiled protectorate" (X1181), until the protectorate of 18 December 1914.', '自特勒凯比尔击败奥拉比（1882年9月13日）起：诸赫迪夫于英国代表兼总领事'
         '（克罗默，1883—1907年）之下在位，其“建议”约束大臣，即“隐蔽之保护国”（X1181），至1914年12月18日保护国止。', 'Q2474428', SRCX),
        ('Sultanate of Egypt (1914–1922)', '埃及苏丹国（1914—1922年）', 'protectorate', 1914, 1922, GBR, EGO, 'EGY', C,
         'Britain declared a protectorate (18 December 1914), deposed Abbas Hilmi and made Hussein Kamel and then Fuad sultans under a high commissioner; martial law, the revolution '
         'of 1919 and the Milner mission, until the declaration of 28 February 1922 (X1181).', '英国宣布保护国（1914年12月18日），废阿拔斯·希尔米，先后立侯赛因·卡迈勒与福阿德为苏丹，'
         '隶高级专员；戒严、1919年革命与米尔纳使团，至1922年2月28日宣言（X1181）。', 'Q370173', SRCX),
        ('Anglo-Egyptian Sudan (1899–1956)', '英埃苏丹（1899—1956年）', 'condominium', 1899, 1956, ';'.join((GBR, KEG, REG_)), MAH, 'SDN;SSD', C,
         'The condominium agreement of 19 January 1899 after the conquest of the Mahdist State: a British governor-general named by the khedive on Britain\'s recommendation, Egypt '
         'a co-dominus in name (its army withdrawn 1924); self-government from the agreement of 1953, independence 1 January 1956 (X1182). The Egyptian co-domini before 1922 have '
         'no polity row.', '征服马赫迪国后之1899年1月19日共管协定：英国推荐、赫迪夫任命之英国总督，埃及名义上共管（1924年撤军）；1953年协定后自治，1956年1月1日独立（X1182）。'
         '1922年前之埃及共管者无政权行。', 'Q541455', SRCX),
        ('Italian Libya (1911–1943)', '意属利比亚（1911—1943年）', 'colony', 1911, 1943, ITA, '', 'LBY', C,
         'From the landings at Tripoli (October 1911) and the Treaty of Ouchy (18 October 1912): the colonies of Tripolitania and Cyrenaica, with the interior held by the Sanusi and '
         'the Tripolitanians until the reconquest (1922–1932; Omar Mukhtar hanged 1931), united as Libya (1 January 1934) and joined to metropolitan Italy (1939), until the Axis '
         'surrender in Tunisia (13 May 1943) (X1183).', '自登陆的黎波里（1911年10月）与乌希条约（1912年10月18日）起：的黎波里塔尼亚与昔兰尼加殖民地，内陆为赛努西教团与的黎波里塔尼亚人'
         '所据至再征服（1922—1932年；奥马尔·穆赫塔尔1931年被绞死），合为利比亚（1934年1月1日）并入意大利本土（1939年），至轴心国于突尼斯投降（1943年5月13日）（X1183）。', 'Q284568', SRCX),
        ('British Military Administration of Libya (1942–1951)', '英国军事管理之利比亚（1942—1951年）', 'military_occupation', 1942, 1951, GBR, '', 'LBY', C,
         'Cyrenaica (from November 1942) and Tripolitania (from January 1943) under British military administration; Italy renounced Libya (Paris, 1947); the Emirate of Cyrenaica '
         '(1949, X1254) and the UN commissioner Adrian Pelt (from 1949) prepared independence (24 December 1951).', '昔兰尼加（1942年11月起）与的黎波里塔尼亚（1943年1月起）处英国军事管理'
         '之下；意大利放弃利比亚（巴黎，1947年）；昔兰尼加埃米尔国（1949年，X1254）与联合国专员阿德里安·佩尔特（1949年起）筹备独立（1951年12月24日）。', 'Q16953965', SRCX),
        ('French Fezzan (1943–1951)', '法属费赞（1943—1951年）', 'military_occupation', 1943, 1951, FR_4, '', 'LBY', C,
         'Free French forces from Chad took the Fezzan (January 1943); the military territory of Fezzan-Ghadames, with the Sayf al-Nasr family as local chiefs, until Libyan '
         'independence (24 December 1951).', '乍得出发之自由法国军攻取费赞（1943年1月）；费赞—古达米斯军事领地，以赛夫·纳斯尔家族为地方首领，至利比亚独立（1951年12月24日）。', '', SRCX),
        ('Israeli-occupied Sinai (1967–1982)', '以色列占领之西奈（1967—1982年）', 'military_occupation', 1967, 1982, ISR, '', 'EGY', C,
         'Israel occupied the Sinai in the Six-Day War (June 1967) and returned it under the peace treaty of 1979, the last part on 25 April 1982 (Taba in 1989); an earlier '
         'occupation lasted from November 1956 to March 1957. Not counted in Egypt\'s area for the phase 1976–1981 (§7b).', '以色列于六日战争中占领西奈（1967年6月），依1979年和约归还，'
         '最后部分于1982年4月25日交还（塔巴1989年）；此前一次占领自1956年11月至1957年3月。1976—1981年阶段不计入埃及面积（§7b）。', '', SRCE),
        ('Libyan-occupied Aouzou Strip (1973–1994)', '利比亚占领之奥祖地带（1973—1994年）', 'military_occupation', 1973, 1994, JAM, '', 'TCD', C,
         'Libya occupied the strip on the Chadian border from 1973 (WorldStatesmen: 28 November 1972) and annexed it (1975); the International Court of Justice awarded it to Chad '
         '(1994) and Libya withdrew (30 May 1994).', '利比亚自1973年（WorldStatesmen：1972年11月28日）占领乍得边境之该地带并吞并之（1975年）；国际法院判归乍得（1994年），利比亚撤出'
         '（1994年5月30日）。', 'Q581292', SRCL)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24)
for pid_, name, rel_, q, nen, nzh in [
        (KEG, 'Kingdom of Egypt', 'same', 'Q124943', 'Snapshots 1922 to 1952 (1005.4–1007.4, without the Sudan); the data runs to 1953 (date_check)', '快照1922—1952年（1005.4—1007.4，不含苏丹）；本数据至1953年（date_check）'),
        (REG_, 'Republic of Egypt', 'same', 'Q3087763', 'Snapshots 1953 to 1957 (1011.4; 948.8 from 1956 with Sinai occupied)', '快照1953—1957年（1011.4；1956年起西奈被占为948.8）'),
        (ARE, 'United Arab Republic', 'part', 'Q170468', 'Snapshots 1958 to 1972 (1199.3 to 1966, then 950.1); Syria drawn after its secession (1961) and the name kept to 1972 (date_check)',
         '快照1958—1972年（至1966年1199.3，其后950.1）；叙利亚退出（1961年）后仍绘入，国名沿用至1972年（date_check）'),
        (ARE, 'Arab Republic of Egypt', 'part', 'Q79', 'Snapshots 1973 to 2024 (1011.2; 950.1 in 1976–1982)', '快照1973—2024年（1011.2；1976—1982年950.1）'),
        (KLY, 'Kingdom of Libya', 'same', 'Q31454', 'Snapshots 1953 to 1968 (1614.0); the data has 1951–1969 (date_check)', '快照1953—1968年（1614.0）；本数据为1951—1969年（date_check）'),
        (JAM, 'Libyan Arab Republic', 'same', 'Q17435890', 'Snapshots 1969 to 2013 (1614.0); the data ends in 2011 (date_check)', '快照1969—2013年（1614.0）；本数据止于2011年（date_check）'),
        (SOL, 'State of Libya', 'same', 'Q1016', 'Snapshots 2014 to 2024 (1614.0); the data starts in 2011 (date_check)', '快照2014—2024年（1614.0）；本数据始于2011年（date_check）'),
        (SUD, 'Republic of Sudan', 'same', 'Q1049', 'Snapshots 1956 to 2024 (2477.0–2477.4 to 2013, 1861.9 from 2014; the secession was in 2011, date_check)',
         '快照1956—2024年（至2013年2477.0—2477.4，2014年起1861.9；南苏丹2011年独立，date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. flags (§7c): the national flags, attested by law
FLG = [
    (KEG, 1923, 1953, 'Flag of Egypt (1922–1958).svg', 'Flag of the Kingdom of Egypt', '埃及王国国旗', C, SRCE,
     'The green flag with a white crescent and three stars, decreed on 10 December 1923 (WorldStatesmen; enwiki "Flag of Egypt").', '绿底白新月三星旗，1923年12月10日颁定（WorldStatesmen；英文维基“埃及国旗”）。'),
    (REG_, 1953, 1958, 'Flag of Egypt (1922–1958).svg', 'Flag of Egypt', '埃及国旗', C, SRCE,
     'The same flag kept by the republic until the union with Syria; the red-white-black Liberation flag was used beside it.', '共和国沿用同一旗帜至与叙利亚合并；红白黑三色解放旗与之并用。'),
    (ARE, 1958, 1972, 'Flag of the United Arab Republic.svg', 'Flag of the United Arab Republic', '阿拉伯联合共和国国旗', C, SRCE,
     'The red, white and black tricolour with two green stars, adopted for the union (1958) and kept by Egypt until 1972.', '红白黑三色旗，中有二绿星，合并时采用（1958年），埃及沿用至1972年。'),
    (ARE, 1972, 1984, 'Flag of Egypt (1972–1984).svg', 'Flag of Egypt', '埃及国旗', C, SRCE,
     'The tricolour with the golden hawk of Quraish of the Federation of Arab Republics (1972).', '阿拉伯共和国联邦之古莱什金鹰三色旗（1972年）。'),
    (ARE, 1984, '', 'Flag of Egypt.svg', 'Flag of Egypt', '埃及国旗', C, SRCE,
     'The tricolour with the eagle of Saladin, adopted on 4 October 1984.', '萨拉丁之鹰三色旗，1984年10月4日采用。'),
    (KLY, 1951, 1969, 'Flag of Libya (1951–1969).svg', 'Flag of the Kingdom of Libya', '利比亚王国国旗', C, SRCL,
     'The red, black and green flag with the white crescent and star of the Sanusi, fixed by the constitution of 1951.', '1951年宪法所定之红黑绿三色旗，中有赛努西白新月星。'),
    (JAM, 1969, 1972, 'Flag of Libya (1969–1972).svg', 'Flag of the Libyan Arab Republic', '阿拉伯利比亚共和国国旗', C, SRCL,
     'The red, white and black tricolour of the Arab Liberation flag (1969).', '阿拉伯解放旗之红白黑三色旗（1969年）。'),
    (JAM, 1972, 1977, 'Flag of Libya (1972–1977).svg', 'Flag of Libya', '利比亚国旗', C, SRCL,
     'The tricolour with the hawk of Quraish of the Federation of Arab Republics (1 January 1972).', '阿拉伯共和国联邦之古莱什鹰三色旗（1972年1月1日）。'),
    (JAM, 1977, 2011, 'Flag of Libya (1977–2011).svg', 'Flag of the Jamahiriya', '民众国国旗', C, SRCL,
     'The plain green flag adopted after Sadat\'s visit to Jerusalem (11 November 1977).', '萨达特访问耶路撒冷后采用之纯绿旗（1977年11月11日）。'),
    (SOL, 2011, '', 'Flag of Libya.svg', 'Flag of Libya', '利比亚国旗', C, SRCL,
     'The flag of the kingdom, used by the NTC from 2011 and re-adopted by the Constitutional Declaration (3 August 2011).', '王国之旗，2011年起为全国过渡委员会所用，经宪法宣言（2011年8月3日）重新采用。'),
    (SUD, 1956, 1970, 'Flag of Sudan (1956–1970).svg', 'Flag of the Sudan', '苏丹国旗', C, SRCD,
     'The blue, yellow and green tricolour adopted at independence.', '独立时采用之蓝黄绿三色旗。'),
    (SUD, 1970, '', 'Flag of Sudan.svg', 'Flag of the Sudan', '苏丹国旗', C, SRCD,
     'The pan-Arab red, white and black tricolour with a green triangle, adopted on 20 May 1970.', '泛阿拉伯红白黑三色旗，旗杆侧绿三角，1970年5月20日采用。')]
for pid_, s_, e_, fn, nen_, nzh_, cert, src, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official', source=src, name_en=nen_, name_zh=nzh_, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of G11 B26 and S295 (Morocco, Algeria, Tunisia) and with Egypt under Muhammad Ali (S294).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
RT = {
  KEG: [CC(g('C', 'Cotton economy hit by the Depression.', '棉花经济受大萧条打击。'), g('D', 'A small army under British garrisons.', '英国驻军下之弱小军队。'),
           g('B', 'Cairo the centre of the Arab literary revival.', '开罗为阿拉伯文学复兴之中心。'), OR, g('C', 'Parliament against palace and British pressure.', '议会受王宫与英国挤压。'), OR),
        CC(g('C', 'Wartime boom, then inflation.', '战时繁荣，继而通胀。'), g('D', 'Defeated in Palestine (1948).', '败于巴勒斯坦（1948年）。'),
           g('B', 'Cairo cinema, radio and Mahfouz.', '开罗电影、广播与马哈福兹。'), OR, g('D', 'Corrupt court and unstable cabinets.', '宫廷腐败，内阁不稳。'),
           g('D', 'Rural poverty and the Cairo fire.', '农村贫困与开罗大火。')),
        CC(OR, OR, OR, OR, g('C', 'Junta rule behind a regency.', '摄政背后之军政府。'), g('B', 'The land reform of September 1952.', '1952年9月土地改革。'))],
  REG_: [CC(OR, g('C', 'Evacuation of the canal zone negotiated.', '谈判达成运河区撤军。'), OR, OR, g('C', 'Power struggle; Brotherhood suppressed.', '权力斗争；镇压兄弟会。'),
            g('B', 'Land reform redistributed estates.', '土地改革重分大地产。')),
         CC(g('B', 'The Suez Canal nationalised.', '苏伊士运河国有化。'), g('C', 'Beaten in Sinai, saved by diplomacy.', '于西奈战败，赖外交得救。'), OR, OR,
            g('B', 'Nasser consolidated with mass support.', '纳赛尔获民众支持而巩固。'), OR)],
  ARE: [CC(OR, OR, g('B', 'Cairo\'s radio and press led the Arab world.', '开罗之广播与报刊引领阿拉伯世界。'), OR, g('D', 'The union collapsed after three years.', '合并三年而瓦解。'), OR),
        CC(g('C', 'Nationalisation; losses of 1967.', '国有化；1967年之损失。'), g('C', 'Defeat in 1967; canal crossing 1973.', '1967年战败；1973年渡过运河。'),
           g('B', 'Umm Kulthum and Nasserist media.', '乌姆·库勒苏姆与纳赛尔派媒体。'), g('B', 'The Aswan High Dam completed (1970).', '阿斯旺高坝建成（1970年）。'),
           g('C', 'One-party rule and purges.', '一党统治与清洗。'), g('B', 'Free education and land reform.', '免费教育与土地改革。')),
        CC(g('B', 'Oil, canal and remittance revenues.', '石油、运河与侨汇收入。'), OR, OR, OR, g('C', 'Controlled pluralism.', '受控之多元化。'), g('C', 'Bread riots (1977).', '面包骚乱（1977年）。')),
        CC(OR, OR, OR, OR, g('C', 'Thirty years of emergency law.', '三十年紧急状态法。'), g('C', 'Poverty and Islamist violence.', '贫困与伊斯兰暴力。')),
        CC(g('D', 'Tourism and investment collapsed.', '旅游与投资崩溃。'), OR, g('B', 'A burst of free expression.', '言论自由之迸发。'), OR, g('D', 'Military council amid unrest.', '动荡中之军事委员会。'),
           g('D', 'Maspero and Port Said killings.', '马斯佩罗与塞得港杀戮。')),
        CC(g('D', 'Fuel shortages and reserves crisis.', '燃料短缺与外汇储备危机。'), OR, OR, OR, g('D', 'Polarised rule ended by a coup.', '两极化之统治以政变告终。'), g('D', 'Sectarian and street violence.', '教派与街头暴力。')),
        CC(g('D', 'Dependent on Gulf aid.', '依赖海湾援助。'), OR, OR, OR, g('D', 'Rule by an army-backed interim.', '军方支持之临时统治。'), g('D', 'The Rabaa massacre (August 2013).', '拉巴阿屠杀（2013年8月）。')),
        CC(g('C', 'Megaprojects, debt and devaluations.', '大型工程、债务与贬值。'), g('B', 'A large, re-equipped army.', '庞大且重新装备之军队。'), OR,
           g('B', 'New Suez Canal and a new capital.', '新苏伊士运河与新首都。'), g('C', 'Stable but repressive rule.', '稳定而压制之统治。'), g('C', 'Inflation and tens of thousands jailed.', '通胀与数万人入狱。'))],
  KLY: [CC(g('B', 'From aid dependence to an oil boom.', '由依赖援助至石油繁荣。'), g('D', 'A small army; foreign bases.', '弱小军队；外国基地。'), OR, OR,
           g('C', 'A weak monarchy resting on the tribes.', '倚仗部落之弱势君主制。'), OR)],
  JAM: [CC(g('B', 'Oil nationalised; revenues soared.', '石油国有化；收入激增。'), OR, g('D', 'The cultural revolution of 1973.', '1973年文化革命。'), OR,
           g('C', 'Junta rule by the RCC.', '革命指挥委员会之军政府统治。'), g('B', 'Housing, schools and welfare.', '住房、学校与福利。')),
        CC(g('C', 'Oil slump and sanctions.', '油价下跌与制裁。'), g('D', 'Defeated in Chad (1987).', '于乍得战败（1987年）。'), g('D', 'Censorship and revolutionary committees.', '审查与革命委员会。'),
           g('B', 'The Great Man-Made River.', '大人工河工程。'), g('D', 'Erratic personal rule; terror abroad.', '反复无常之个人统治；境外恐袭。'), OR),
        CC(g('B', 'Oil revenues after the sanctions.', '制裁后之石油收入。'), OR, OR, OR, g('C', 'Personal rule, reintegrated abroad.', '个人统治，重返国际。'), OR)],
  SOL: [CC(g('D', 'Oil output disrupted by militias.', '民兵扰乱石油生产。'), g('D', 'No national army; militias.', '无国家军队；民兵林立。'), OR, OR,
           g('D', 'Weak interim bodies.', '软弱之临时机构。'), g('D', 'Revenge killings and displacement.', '报复杀戮与流离失所。')),
        CC(g('D', 'Rival central banks and oil blockades.', '对立之中央银行与石油封锁。'), g('D', 'Civil war and foreign forces.', '内战与外国军队。'), OR, OR,
           g('D', 'Two rival governments.', '两个对立政府。'), g('D', 'Migrant abuse; the Derna flood (2023).', '虐待移民；德尔纳洪灾（2023年）。'))],
  SUD: [CC(OR, g('D', 'Southern mutiny unresolved.', '南方兵变未解决。'), OR, OR, g('C', 'Fragile party coalitions.', '脆弱之政党联盟。'), OR),
        CC(OR, g('C', 'Anyanya insurgency contained.', '遏制阿尼亚尼亚叛乱。'), OR, OR, g('C', 'Orderly but narrow junta.', '有序而狭隘之军政府。'), g('D', 'Forced Islamisation of the south.', '南方强制伊斯兰化。')),
        CC(g('D', 'Stagnation and debt.', '停滞与债务。'), g('D', 'War in the south spread.', '南方战事蔓延。'), OR, OR, g('D', 'Unstable coalitions.', '不稳定之联合政府。'), OR),
        CC(g('D', 'Hasty nationalisations.', '仓促之国有化。'), OR, OR, OR, g('D', 'Coup and counter-coup.', '政变与反政变。'), g('D', 'The Aba Island massacre (1970).', '阿巴岛屠杀（1970年）。')),
        CC(g('C', 'Breadbasket plans, then debt crisis.', '“粮仓”计划，继而债务危机。'), OR, OR, OR, g('C', 'Peace of 1972 undone in 1983.', '1972年之和平于1983年毁弃。'),
           g('C', 'September Laws (1983).', '九月法令（1983年）。')),
        CC(g('D', 'Famine and bankruptcy.', '饥荒与破产。'), OR, OR, OR, g('B', 'Power handed to an elected government.', '将权力交予民选政府。'), g('D', 'Famine of 1984–1985.', '1984—1985年饥荒。')),
        CC(g('D', 'Inflation and war costs.', '通胀与战争开支。'), g('D', 'Losing ground to the SPLA.', '对苏丹人民解放军节节失利。'), OR, OR, g('D', 'Paralysed coalitions.', '瘫痪之联合政府。'),
           g('D', 'Famine of 1988 in the south.', '1988年南方饥荒。')),
        CC(g('C', 'Isolation, then oil from 1999.', '孤立，1999年起出口石油。'), g('D', 'Endless war in the south.', '南方战争无尽。'), g('D', 'Islamist censorship.', '伊斯兰主义审查。'), OR,
           g('D', 'Islamist military dictatorship.', '伊斯兰主义军事独裁。'), g('D', 'War deaths and slave raids.', '战争死亡与掳奴。')),
        CC(g('C', 'Oil boom, then lost to the south.', '石油繁荣，继而随南方而失。'), g('D', 'Lost the south; Darfur atrocities.', '失去南方；达尔富尔暴行。'), OR,
           g('C', 'The Merowe dam.', '麦洛维大坝。'), g('D', 'ICC-indicted president.', '遭国际刑事法院起诉之总统。'), g('D', 'The Darfur genocide.', '达尔富尔种族灭绝。')),
        CC(g('D', 'Inflation and arrears.', '通胀与欠款。'), OR, g('B', 'Freedom of expression restored.', '恢复言论自由。'), OR, g('C', 'Fragile civilian-military partnership.', '脆弱之军民合作。'), OR),
        CC(g('D', 'War destroyed the economy.', '战争摧毁经济。'), g('D', 'Lost Darfur to the RSF.', '失达尔富尔于快速支援部队。'), g('D', 'Museums and archives looted.', '博物馆与档案遭劫。'),
           g('D', 'Infrastructure destroyed.', '基础设施被毁。'), g('D', 'Junta and divided state.', '军政府与分裂国家。'), g('D', 'Famine and the largest displacement.', '饥荒与最大规模之流离失所。'))],
  GPU: [CC(g('D', 'Looting and a cash shortage.', '劫掠与现金短缺。'), g('B', 'Took El Fasher and held Darfur.', '攻占法希尔并据达尔富尔。'), g('D', 'No functioning schools.', '学校无法运作。'),
           g('D', 'Services destroyed.', '公共服务被毁。'), g('D', 'Militia rule with civilian facade.', '披文官外衣之民兵统治。'), g('D', 'Mass atrocities in El Fasher.', '法希尔大规模暴行。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
for r in d.t['rulers']:
    if r['polity_id'] in ALL:
        assert not re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh'])), (r['ruler_id'], r['note_zh'])
d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
