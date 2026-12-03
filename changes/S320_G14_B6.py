"""S320 — S3-G14-B6: the two Congos (S314 R1 a). The Congo Free State added (1885–1908, in personal union with Belgium; C040); Congo-Léopoldville
and Zaire (P01163), the Democratic Republic of the Congo (P01341), the Republic of the Congo 1960–1969 (P01161), the People's Republic of the Congo
(P01225) and the Republic of the Congo from 1991 (P01334) treated; the State of Katanga added (1960–1963; C043); South Kasai (C044), the Stanleyville
governments (C045) and the rebel governments of the Second Congo War with the M23, the AFC and the FRN (C051) tested; administrations (W10) of the
Belgian Congo and Middle Congo. Standards v1.61.
Every ruler row checked against English Wikipedia ("List of heads of state of the Democratic Republic of the Congo", "Prime Minister of the Democratic
Republic of the Congo", "List of presidents of the Republic of the Congo", "List of prime ministers of the Republic of the Congo"; read in the built-in
browser through the API, 2026-11-29) and against WorldStatesmen ("Congo (Kinshasa)", "Provinces of Congo (Kinshasa) 1960–1966", "Congo (Brazzaville)";
built-in browser). Office changes after June 2026 checked by web search (Sassou Nguesso re-elected 12/15 March 2026, sworn in 16 April 2026; Makosso
reappointed 23 April 2026; Tshisekedi and Suminwa in office in October–November 2026; the FRN founded at Goma 12 October 2026).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, a union, relations, administrations (W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-29), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-29 (S320). Report notes/sessions/2026-11-29-S320-G14-B6.md. Template: changes/S311_G13_B11b.py, S319_G14_B5.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Prime ministers by the S309 D1 dismissal test (A.3): 'a' the DRC from 2006 (art. 78 of the constitution of 2006: the president "met fin à ses
     fonctions sur présentation par celui-ci de la démission du Gouvernement") and the Republic of the Congo 1992–1997 (art. 75 of the constitution of
     1992: the same wording) are premier-presidential, their prime ministers entered; the Republic of the Congo from 2015 (art. 83: "The President of
     the Republic appoints the Prime Minister and terminates his functions") is president-parliamentary, the president only | 'b' president only in all
     three (−14 rows).
  D2 South Kasai (C044): 'a' record `i3` (X1399): an "autonomous" and then "federated" state of the Congo that never declared independence from it,
     reconquered by the central government on 30 December 1961 (about 16 months), with Congolese and UN troops moving through it without conflict from
     1961 (dual power, the v1.57 note) | 'b' added as a polity 1960–1961 (one phase, Kalonji as president and mulopwe; +1 polity).
  D3 The rebel governments of 1998–2003 and the M23, the AFC and the FRN (C051): 'a' record `i3` (X1401): no proclaimed state (S151 R6 a): the RCD
     factions and the MLC administered provinces as movements; the AFC sought an autonomous region and appointed rival governors at Goma and Bukavu
     (from February–March 2025); the FRN (12 October 2026) claims to restore the existing constitution (art. 64), keeping the state's name and order
     (S217 R3 a) | 'b' `defer` the M23/AFC/FRN holdings (since January 2025) to the Stage 3 close with the insurgent re-check (v1.57).
Run from the repo root:  python changes/S320_G14_B6.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S320')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
ZRE, DRC, RC1, PRC, RC2 = 'P01163', 'P01341', 'P01161', 'P01225', 'P01334'
LEG = [ZRE, DRC, RC1, PRC, RC2]
BEL, FRA5 = 'P00974', 'P01157'
FR = {'P01033': (1870, 1940), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
TAG = ('S3-G14-B6 (S320): ', 'S3-G14-B6（S320）：')
F, T = 'false', 'true'
CE, PB, DS = 'certain', 'probable', 'disputed'
XA = 'exact'

# ------------------------------------------------------------------ sources (2026-11-29); keys must not shadow the precision constants (S304)
S = dict(
    KN=('enwiki_drc_g14b6', 'English Wikipedia, "List of heads of state of the Democratic Republic of the Congo", "Prime Minister of the Democratic Republic '
        'of the Congo", "First Congolese Republic", "Zaire", "Democratic Republic of the Congo", "Congo Crisis", "Luluabourg Constitution", "Simba '
        'rebellion", "Free Republic of the Congo", "Demographics of the Democratic Republic of the Congo", "Flag of the Democratic Republic of the Congo" '
        '(read through the API in the built-in browser, S320)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_the_Democratic_Republic_of_the_Congo',
        'Kasa-Vubu 1 July 1960–24 November 1965; Mobutu 24 November 1965–16 May 1997; L.-D. Kabila 17 May 1997–16 January 2001; J. Kabila (acting from 17 '
        'January) 26 January 2001–24 January 2019; Tshisekedi from 24 January 2019. Prime ministers: Lumumba 24 June–5 September 1960, Iléo 5–20 September '
        '1960, Ndele (College of Commissioners-General) 20 September–3 October 1960, Bomboko 3 October 1960–9 February 1961, Gizenga (disputed) 13 December '
        '1960–5 August 1961, Iléo 9 February–2 August 1961, Adoula 2 August 1961–30 June 1964, Tshombe 10 July 1964–13 October 1965, Kimba 13 October–25 '
        'November 1965, Mulamba 25 November 1965–26 October 1966; post abolished to 6 July 1977; first state commissioners Mpinga Kasenda … Kengo; Lunda '
        'Bululu 4 May 1990–1 April 1991 … Likulia 9 April–16 May 1997; post abolished to 30 December 2006; Gizenga … Suminwa from 12 June 2024. UN '
        'population series 15.069 million (1960) … 104.063 (2023).'),
    WKN=('worldstatesmen_drc_g14b6', 'WorldStatesmen, "Congo (Kinshasa)" (B. Cahoon; Congo-Kinshasa.html, with the Free State, the rebel governments of '
         '1964–1965 and 1998–2003 and the Arab Military Territory; read in the built-in browser, S320)', 'https://www.worldstatesmen.org/Congo-Kinshasa.html',
         'Independent list: AIC recognised 23 February 1885; Independent State of the Congo 29 May 1885 (Leopold II sovereign to 15 November 1908); chief '
         'ministers in Brussels (Strauch, Coquilhat, van Eetvelde, Liebrechts); capital Vivi July 1885–1 May 1886, Boma 1886–1929, Léopoldville to 1 July 1966 '
         '(Kinshasa). Kasa-Vubu 27 June 1960–25 November 1965; Gizenga head of state in rebellion at Stanleyville 31 March–5 August 1961; Mobutu 25 November '
         '1965–17 May 1997; L.-D. Kabila; J. Kabila 17 January 2001 (interim to 26 January)–24 January 2019; Tshisekedi. Prime ministers as enwiki (Matata to '
         '20 December 2016); Tshisekedi a rival prime minister into 1994; Mungul Diaka 24 days; Tshisekedi 2–9 April 1997. MPR the only legal party 23 '
         'December 1970–24 April 1990; parties banned 25 May 1997–17 May 2001. People\'s Republic of the Congo at Stanleyville 7 September 1964–December '
         '1965 (Gbenye). Flags 1960–1963, 1963–1966, 1966–1971, 1971–1997, 1997–2006, from 18 February 2006. Ethnic groups: Luba 18%, Kongo 16.1%, Mongo '
         '13.5% (1983); religions: Catholic 29.9%, Protestant 26.7%, other Christian 36.5%, Kimbanguist 2.8% (2014).'),
    BZ=('enwiki_congo_g14b6', 'English Wikipedia, "List of presidents of the Republic of the Congo", "List of prime ministers of the Republic of the Congo", '
        '"Republic of the Congo", "People\'s Republic of the Congo", "Constitution of the Republic of the Congo", "Demographics of the Republic of the Congo", '
        '"Flag of the Republic of the Congo" (read through the API in the built-in browser, S320)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_the_Republic_of_the_Congo',
        'Youlou 15 August 1960–15 August 1963; Massamba-Débat 16 August 1963–4 September 1968; Raoul (acting) 5 September 1968–1 January 1969; Ngouabi 1 '
        'January 1969–18 March 1977; the Military Committee of the PCT 18 March–3 April 1977; Yhombi-Opango 3 April 1977–5 February 1979; Sassou Nguesso 8 '
        'February 1979–31 August 1992; Lissouba 31 August 1992–25 October 1997; Sassou Nguesso from 25 October 1997 (elected 2002, 2009, 2016, 2021, 2026). '
        'Prime ministers: Massamba-Débat, Lissouba 24 December 1963–15 April 1966, Noumazalaye 6 May 1966–12 January 1968, Raoul 4 August 1968–30 December '
        '1969; Lopes 28 July 1973 … Milongo 8 June 1991–2 September 1992 … Kolélas to 15 October 1997; Mvouba 2005–2009; Mouamba 2016–2021; Makosso from 12 '
        'May 2021. UN population series 1.056 million (1960) … 6.183 (2023).'),
    WBZ=('worldstatesmen_congo_g14b6', 'WorldStatesmen, "Congo (Brazzaville)" (B. Cahoon; Congo-Brazzaville.html, with French Equatorial Africa and Middle '
         'Congo; read in the built-in browser, S320)', 'https://www.worldstatesmen.org/Congo-Brazzaville.html',
         'Independent list: Youlou 21 November 1959–15 August 1963; the army commanders 1 day; Massamba-Débat prime minister and chief of the provisional '
         'government 16 August–21 December 1963, president to 4 September 1968; Ngouabi president of the National Council of the Revolution 4 September '
         '1968, head of state 1 January 1969, president of the PCT Central Committee and President 31 December 1969–18 March 1977; Raoul prime minister and '
         'chief of the provisional government 4 September 1968–1 January 1969; the Military Committee of the PCT; Yhombi-Opango 3 April 1977–5 February 1979; '
         'Sassou-Nguesso 7 February 1979–31 August 1992 (party president to 4 June 1991); Lissouba to 24 October 1997 (fled 18 October); Sassou-Nguesso '
         'from 24 October 1997. Prime ministers as enwiki (Moussa 3 December 1990–8 January 1991). Middle Congo colony 29 December 1903; French Equatorial '
         'Africa 15 January 1910; overseas territory 1946; Republic of the Congo 28 November 1958; independence 15 August 1960; People\'s Republic 31 December '
         '1969 (3 January 1970); Republic of the Congo 4 June 1991 (15 March 1992). Flags 1959–1969, 1970–1991, restored 10 June 1991. Ethnic groups: Kongo '
         '40.5%, Teke 16.9%, Mbochi 13.1% (2014–15); religions: Catholic 33.1%, revival churches 22.3%, Protestant 19.9% (2010).'),
    FS=('enwiki_cfs_g14b6', 'English Wikipedia, "Congo Free State", "Proclamation of the Congo Free State", "Congo Arab war", "Belgian Congo" (read through '
        'the API in the built-in browser, S320)', 'https://en.wikipedia.org/wiki/Congo_Free_State',
        'Established 1 July 1885 (the Belgian chambers\' consent of 28 and 30 April 1885); Leopold II sovereign; capital Vivi (1885–1886), Boma (1886–1908); '
        'absolute monarchy in personal union with Belgium; the Congo Arab war 1892–1894, Rejaf 1897; annexed by Belgium 15 November 1908. 2,344,000 km² '
        'allotted at Berlin "with about 30 million people"; Morel: "20 million souls"; infobox 2,345,409 km², 9,130,000 (1907); losses estimated at 5 to '
        '10 million (Forbath, Hochschild, Vansina; disputed).'),
    KT=('enwiki_katanga_g14b6', 'English Wikipedia, "State of Katanga", "South Kasai" (read through the API in the built-in browser, S320); WorldStatesmen, '
        '"Provinces of Congo (Kinshasa) 1960–1966" (Congo-K_Provinces_1960-1966.html, sections Katanga and Sud-Kasaï)', 'https://en.wikipedia.org/wiki/State_of_Katanga',
        'Katanga proclaimed independent 11 July 1960 under Tshombe (CONAKAT), with its own gendarmerie, currency (the Katangese franc), constitution and '
        'assembly; capital Élisabethville; 496,871 km² and 1.7 million (1960); north Katanga retaken by the central government (November 1961); the '
        'secession declared at an end at Kolwezi on 14 January 1963, the remaining parts occupied 21 January 1963 (Operation Grandslam). WorldStatesmen: '
        'Tshombe president 5 August 1960–14 January 1963 (a Congolese prisoner 26 April–22 June 1961, Munongo, Kibwe and Kiwele acting). South Kasai: '
        '"Mining State" proclaimed 9 August 1960, Autonomous State 1 September 1960, Federated State 8 April 1961, Federated Kingdom 1 June 1961 (Kalonji '
        'mulopwe 12 April 1961); "did not explicitly declare full independence from the Republic of the Congo or reject Congolese sovereignty"; Congolese '
        'and UN troops moved through it without conflict from 1961; reconquered 30 December 1961; re-integration completed 2 October 1962.'),
    RB=('enwiki_rebels_g14b6', 'English Wikipedia, "Free Republic of the Congo", "Simba rebellion", "Rally for Congolese Democracy", "Movement for the '
        'Liberation of the Congo", "March 23 Movement", "Congo River Alliance", "Front for the Refoundation of the Nation" (read through the API in the '
        'built-in browser, S320); WorldStatesmen, "Congo (Kinshasa)" (rebel governments)', 'https://en.wikipedia.org/wiki/Free_Republic_of_the_Congo',
        'Gizenga declared his Stanleyville government "the legal successor" to Lumumba\'s (December 1960), stood down in August 1961 and was arrested in '
        'January 1962. The Simba rebels proclaimed a People\'s Republic of the Congo after taking Stanleyville (4 August 1964; proclaimed 7 September); the '
        'Belgian and US intervention of 24 November 1964 retook it. RCD, RCD-G, RCD-K-ML and MLC administrations 1998–2003 (Goma, Kisangani, Bunia, '
        'Gbadolite). The AFC (with the M23) held about 34,000 km² of the Kivus with Goma (January 2025) and Bukavu (February 2025), appointed rival '
        'governors and planned courts, and "seeks to create an autonomous region in the DRC"; it joined the FRN of Joseph Kabila (12 October 2026), which '
        'claims to act under art. 64 of the constitution against "tyranny".'),
    CN=('constitutions_congo_g14b6', 'Constitution of the Democratic Republic of the Congo of 18 February 2006, art. 78 (actualite.cd, memoireonline.com, '
        'search extracts); Constitution of the Republic of the Congo of 15 March 1992, art. 75 (ICL, servat.unibe.ch, web fetch); Constitution of the '
        'Republic of the Congo of 25 October 2015, art. 83 (constituteproject.org, web fetch); Luluabourg constitution of 1 August 1964 (mjp.univ-perp.fr, '
        'memoireonline.com, search extracts)', 'https://constituteproject.org/constitution/Congo_2015',
        'DRC 2006 art. 78: "Le Président de la République nomme le Premier ministre au sein de la majorité parlementaire après consultation de celle-ci. '
        'Il met fin à ses fonctions sur présentation par celui-ci de la démission du gouvernement." Congo 1992 art. 75: the President "shall end the Prime '
        'Minister\'s functions when the Prime Minister presents the resignation of the Government." Congo 2015 art. 83: "The President of the Republic '
        'appoints the Prime Minister and terminates his functions." Luluabourg 1964: the President may dismiss the Prime Minister; a transitional government '
        'pending elections (Tshombe named formateur 6 July 1964).'),
    NW=('news_congos_2026_g14b6', 'Web search, November 2026: APA, AllAfrica, Koaci, Xinhua, Sgg.cg (Congo: the election of 12 and 15 March 2026, investiture '
        '16 April, Makosso\'s resignation 17 April and reappointment 23 April 2026); AllAfrica, mediacongo.net, Al Jazeera, AFP, RFI, The New Times (DRC: '
        'Suminwa prime minister in October 2026; the FRN founded at Goma 12 October 2026; the referendum law no. 26/045 of 9 November 2026)', 'https://allafrica.com/',
        'Congo: Sassou Nguesso re-elected with 94.9%, sworn in 16 April 2026, Makosso reappointed 23 April 2026. DRC: Tshisekedi in office, Suminwa '
        'prime minister (New York, September–October 2026); the constitution of 2006 unchanged in November 2026 (a referendum law promulgated 9 November '
        '2026); Kabila\'s FRN absorbed the AFC (14 October 2026).'),
    AD=('enwiki_congo_admin_g14b6', 'English Wikipedia, "Belgian Congo", "French Congo" (← Middle Congo) (read through the API in the built-in browser, S320); '
        'WorldStatesmen chronologies of Congo (Kinshasa) and Congo (Brazzaville)', 'https://en.wikipedia.org/wiki/Belgian_Congo',
        'Belgian Congo from the annexation of 15 November 1908 to independence (30 June 1960), governors-general Wahis … Cornelis; Middle Congo a colony from '
        '29 December 1903, part of French Equatorial Africa from 15 January 1910, an overseas territory (1946), the Republic of the Congo (28 November 1958), '
        'independence 15 August 1960.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {ZRE: ';'.join((W, KN, WKN)), DRC: ';'.join((W, KN, WKN)), RC1: ';'.join((W, BZ, WBZ)), PRC: ';'.join((W, BZ, WBZ)), RC2: ';'.join((W, BZ, WBZ))}
SRCN = {p: SRC[p] + ';' + NW for p in LEG}
SRCC = {DRC: SRC[DRC] + ';' + CN, RC2: SRC[RC2] + ';' + CN, ZRE: SRC[ZRE] + ';' + CN}
FS_SRC = ';'.join((W, FS, WKN))
KT_SRC = ';'.join((W, KT))
RB_SRC = ';'.join((W, RB, WKN))
SRCX = ';'.join((W, AD))

# ------------------------------------------------------------------ vocabulary: titles, places, peoples, languages (Wikidata requests, S304a)
for tid, en, zh, nen, nzh, g_, src in [
        ('title.sovereign_congo_free_state', 'Sovereign', '君主', 'Leopold II\'s style as head of the Independent State of the Congo (Souverain, Roi-Souverain), 1885–1908',
         '利奥波德二世作为刚果独立国元首之称号（Souverain，国王兼君主），1885—1908年', 'm', FS),
        ('title.chairman_college_of_commissioners_congo', 'Chairman of the College of Commissioners-General', '总委员团主席',
         'Head of the board of graduates installed by Mobutu in Léopoldville (September 1960–February 1961)', '蒙博托于利奥波德维尔所设毕业生委员团之首脑（1960年9月—1961年2月）', 'n', KN),
        ('title.first_state_commissioner', 'First State Commissioner', '首席国务专员', 'Head of government of Zaire under the MPR party-state (1977–1990)',
         '人民革命运动党国体制下扎伊尔之政府首脑（1977—1990年）', 'n', KN),
        ('title.president_of_the_cnr_congo', 'President of the National Council of the Revolution', '全国革命委员会主席',
         'Ngouabi\'s office as head of the officers\' council of Brazzaville (1968–1969), head of state from 1 January 1969', '恩古瓦比作为布拉柴维尔军官委员会首脑之职（1968—1969年），1969年1月1日起兼国家元首', 'n', BZ)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_, source=src)
PLACES = [dict(id='place.vivi', en='Vivi', zh='维维', note_en='First capital of the Congo Free State (1885–1886)', note_zh='刚果自由邦首个首都（1885—1886年）',
               modern_en='Vivi', modern_zh='维维', country='COD', wiki='Vivi, Democratic Republic of the Congo', src=FS),
          dict(id='place.boma', en='Boma', zh='博马', note_en='Capital of the Congo Free State and the Belgian Congo (1886–1929)', note_zh='刚果自由邦与比属刚果首都（1886—1929年）',
               modern_en='Boma', modern_zh='博马', country='COD', wiki='Boma, Democratic Republic of the Congo', src=FS),
          dict(id='place.elisabethville', en='Élisabethville', zh='伊丽莎白维尔', note_en='Capital of the State of Katanga (1960–1963); Lubumbashi from 1966',
               note_zh='加丹加国首都（1960—1963年）；1966年起称卢本巴希', modern_en='Lubumbashi', modern_zh='卢本巴希', country='COD', wiki='Lubumbashi', src=KT)]
for p_ in PLACES:
    wiki, src = p_.pop('wiki'), p_.pop('src')
    d.add_term('places', source=src, **p_)
    d.request_wikidata('places', p_['id'], wiki)
d.request_wikidata('places', 'place.kinshasa', 'Kinshasa')
for eid, en, zh, wiki in [('eth.mongo', 'Mongo', '蒙戈', 'Mongo people'), ('eth.mbochi', 'Mbochi', '姆博希', 'Mbosi people')]:
    d.add_term('ethnic_groups', source=W, id=eid, en=en, zh=zh, parent='eth.bantu', level='people')
    d.request_wikidata('ethnic_groups', eid, wiki)
for lid, en, zh, iso, wiki in [('lang.lingala', 'Lingala', '林加拉语', 'lin', 'Lingala'), ('lang.kituba', 'Kituba', '基图巴语', 'ktu', 'Kituba language'),
                               ('lang.tshiluba', 'Tshiluba', '契卢巴语', 'lua', 'Tshiluba language')]:
    d.add_term('languages', source=W, id=lid, en=en, zh=zh, parent='lang.bantu', level='language', iso639_3=iso)
    d.request_wikidata('languages', lid, wiki)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        assert short, (en, s, e)
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND2 = ('mandatory boundaries (Ph2 a) at both ends: changes of government type', '两端均为强制分界（Ph2 a）：政体变更')
MANDS = ('a mandatory boundary (Ph2 a) at its start: a change of government type', '始于强制分界（Ph2 a）：政体变更')
MANDE = ('a mandatory boundary (Ph2 a) at its end: a change of government type', '止于强制分界（Ph2 a）：政体变更')
MANDSP = ('a mandatory boundary (Ph2 a) at its start: a change of government type; it ends with the polity', '始于强制分界（Ph2 a）：政体变更；与政体同止')
MANDEP = ('it starts with the polity; a mandatory boundary (Ph2 a) at its end: a change of government type', '与政体同始；止于强制分界（Ph2 a）：政体变更')
WHOLE = ('the whole polity (Ph5)', '为整个政体（Ph5）')

# ------------------------------------------------------------------ 1. fields, labels and spans (legacy polities; spans confirmed)
EXP = {ZRE: [('1960', '1997')], DRC: [('1997', '')], RC1: [('1960', '1969')], PRC: [('1969', '1991')], RC2: [('1991', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    ZRE: ('Zaire', 'Q6500954', dict(qualifier_en='', qualifier_zh=''),
          'Independence from Belgium (30 June 1960) as the Republic of the Congo under the Loi fondamentale (parliamentary). The Congo Crisis with the '
          'secessions of Katanga (P02343 added, S320) and South Kasai (X1399) and Gizenga\'s rival government at Stanleyville (a rival_claimant row; X1400), '
          'the Luluabourg constitution and the name Democratic Republic of the Congo (1 August 1964), Mobutu\'s coup (24 November 1965), the MPR party-state '
          '(1967; the only legal party 1970–1990), the name Republic of Zaire (27 October 1971) and the transition of the National Conference (1990–1997) '
          'are phases of the same republic (v1.9). The label is the name of 26 of its 37 years (§8 rule 2). Ends when the AFDL, backed by Rwanda and Uganda, '
          'took Kinshasa (17 May 1997) and Laurent-Désiré Kabila abolished Mobutu\'s institutions (armed re-foundation, v1.21, S42 D4). Evidence tier A '
          '(I4 v1.24).',
          '脱离比利时独立（1960年6月30日），依《基本法》为刚果共和国（议会制）。刚果危机及加丹加（P02343，S320增补）与南开赛（X1399）之分离与基赞加之斯坦利维尔对立政府（对立者行；X1400），'
          '卢卢阿堡宪法与国名刚果民主共和国（1964年8月1日），蒙博托政变（1965年11月24日），人民革命运动党国（1967年；1970—1990年为唯一合法政党），国名扎伊尔共和国（1971年10月27日）'
          '及全国会议之过渡（1990—1997年）均为同一共和国之阶段（v1.9）。标签取其37年中26年之国名（§8第2条）。1997年5月17日卢旺达、乌干达支持之刚果解放民主力量联盟攻克金沙萨、'
          '洛朗-德西雷·卡比拉废除蒙博托之制度而止（武力重建，v1.21，S42 D4）。证据等级A（I4 v1.24）。'),
    DRC: ('Democratic Republic of the Congo', 'Q974', dict(qualifier_en='', qualifier_zh=''),
          'Laurent-Désiré Kabila\'s AFDL took Kinshasa (17 May 1997), abolished Mobutu\'s institutions and re-founded the state as the Democratic Republic of '
          'the Congo under the decree-law of 27 May 1997 (cf. Ethiopia 1991, Libya 2011). The Second Congo War (1998–2003; the rebel administrations recorded, '
          'X1401), Joseph Kabila\'s succession (2001), the transition of 2003–2006, the constitution of 18 February 2006 (premier-presidential, S320 D1 a) and '
          'Tshisekedi\'s presidency (2019) are phases (v1.9). The M23 and the AFC have held Goma and Bukavu since early 2025 and joined Joseph Kabila\'s FRN '
          '(October 2026) without proclaiming a state (X1401, S320 D3 a). Current state: the full official name (§8 rule 1). Evidence tier A (I4 v1.24).',
          '洛朗-德西雷·卡比拉之刚果解放民主力量联盟攻克金沙萨（1997年5月17日），废除蒙博托之制度，依1997年5月27日法令重建国家为刚果民主共和国（参照1991年之埃塞俄比亚、2011年之利比亚）。'
          '第二次刚果战争（1998—2003年；叛军行政已记录，X1401），约瑟夫·卡比拉继任（2001年），2003—2006年过渡，2006年2月18日宪法（总理—总统制，S320 D1 a）与齐塞克迪之总统任期'
          '（2019年）均为阶段（v1.9）。M23与刚果河联盟自2025年初据有戈马与布卡武，2026年10月并入约瑟夫·卡比拉之国家重建阵线，未宣布建国（X1401，S320 D3 a）。现存国家：用全称官方名'
          '（§8第1条）。证据等级A（I4 v1.24）。'),
    RC1: ('', '', dict(qualifier_en='1960–1969', qualifier_zh='1960—1969年'),
          'Independence from France (15 August 1960; autonomous in the French Community from 28 November 1958). Youlou\'s presidency, the Trois Glorieuses '
          '(13–15 August 1963) and Massamba-Débat\'s provisional government, the MNR one-party state (from July 1964) and the National Council of the '
          'Revolution after the coup of September 1968 are phases (v1.9). Ends when Ngouabi proclaimed the People\'s Republic with the Congolese Party of '
          'Labour as Marxist–Leninist vanguard party (31 December 1969, v1.14 clause 2). No English Wikipedia article of its own (enwiki left blank, S312a); '
          'the qualifier gives its years because its label is that of the current republic (§8 rule 5). Evidence tier A (I4 v1.24).',
          '脱离法国独立（1960年8月15日；1958年11月28日起于法兰西共同体内自治）。尤卢之总统任期，“光荣三日”（1963年8月13—15日）与马桑巴-代巴之临时政府，全国革命运动一党制'
          '（1964年7月起）及1968年9月政变后之全国革命委员会均为阶段（v1.9）。1969年12月31日恩古瓦比宣布人民共和国、以刚果劳动党为马列主义先锋党而止（v1.14第2款）。无专属英文维基条目'
          '（enwiki留空，S312a）；因标签与现共和国相同，限定词注明年份（§8第5条）。证据等级A（I4 v1.24）。'),
    PRC: ('People\'s Republic of the Congo', 'Q1152126', dict(qualifier_en='', qualifier_zh=''),
          'Proclaimed on 31 December 1969 (constitution of January 1970): the existing republic redefined as a Marxist–Leninist party-state led by the PCT '
          '(v1.14 clause 2). Ngouabi\'s assassination and the Military Committee of the Party (1977–1979) and Sassou Nguesso\'s PCT state under the '
          'constitution of 1979 are phases. The PCT dropped Marxism–Leninism (December 1990). Ends when the Sovereign National Conference (February–June 1991) '
          'replaced the constitution with a Fundamental Act and restored the name Republic of the Congo (v1.14 clause 1, as Benin 1990); WorldStatesmen dates '
          'the change 4 June 1991. Evidence tier A (I4 v1.24).',
          '1969年12月31日宣布成立（1970年1月宪法）：既有共和国改制为刚果劳动党领导之马列主义党国（v1.14第2款）。恩古瓦比遇刺与党的军事委员会（1977—1979年）及1979年宪法下萨苏-恩格索'
          '之劳动党国家均为阶段。1990年12月劳动党放弃马克思列宁主义。主权全国会议（1991年2—6月）以《基本法》取代宪法、恢复刚果共和国国名而止（v1.14第1款，如1990年之贝宁）；'
          'WorldStatesmen作1991年6月4日。证据等级A（I4 v1.24）。'),
    RC2: ('Republic of the Congo', 'Q971', dict(qualifier_en='1991–', qualifier_zh='1991年—'),
          'The Sovereign National Conference (1991) ended the communist party-state and restored the name, flag and anthem of the Republic of the Congo '
          '(v1.14). Milongo\'s transitional government, Lissouba\'s republic under the constitution of 1992 (premier-presidential, S320 D1 a) with the civil '
          'wars of 1993–1994 and 1997, Sassou Nguesso\'s return by force and the Fundamental Act (October 1997), the presidential constitution of 2002 and the '
          'constitution of 2015 (president-parliamentary, S320 D1 a) are phases (v1.9). Current state: the full official name (§8 rule 1), with its years as '
          'qualifier to tell it from the republic of 1960–1969 (§8 rule 5). Evidence tier A (I4 v1.24).',
          '主权全国会议（1991年）终结共产党国家，恢复刚果共和国之国名、国旗与国歌（v1.14）。米隆戈之过渡政府，1992年宪法下利苏巴之共和国（总理—总统制，S320 D1 a）及1993—1994年与'
          '1997年内战，萨苏-恩格索武力复位与《基本法》（1997年10月），2002年总统制宪法与2015年宪法（总统—议会制，S320 D1 a）均为阶段（v1.9）。现存国家：用全称官方名（§8第1条），'
          '以年份为限定词与1960—1969年之共和国区分（§8第5条）。证据等级A（I4 v1.24）。')}
for p_, (wk, q, lab, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q, **lab)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=CE, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[ZRE] = d.rephase(ZRE, [
    P(1960, 1964, 'The First Republic and the Congo Crisis', '第一共和国与刚果危机',
      'From independence (30 June 1960): the army mutiny and the Belgian intervention, the secessions of Katanga and South Kasai, the UN operation, '
      'Kasa-Vubu\'s dismissal of Lumumba and Mobutu\'s College of Commissioners (September 1960), Lumumba\'s murder (January 1961), Gizenga\'s government '
      'at Stanleyville, Adoula\'s governments after parliament reconvened (August 1961) and the end of Katanga (January 1963), until the Luluabourg '
      'constitution (1 August 1964).',
      '自独立（1960年6月30日）起：军队哗变与比利时干预，加丹加与南开赛分离，联合国行动，卡萨武布罢免卢蒙巴与蒙博托之总委员团（1960年9月），卢蒙巴遇害（1961年1月），'
      '基赞加之斯坦利维尔政府，议会复会后之阿杜拉政府（1961年8月），加丹加终结（1963年1月），至卢卢阿堡宪法（1964年8月1日）止。', short=MANDEP),
    P(1964, 1965, 'Luluabourg and Tshombe', '卢卢阿堡与冲伯',
      'From the Luluabourg constitution (1 August 1964): the Democratic Republic of the Congo, Tshombe\'s transitional government with mercenaries and '
      'the Belgian–American rescue at Stanleyville against the Simba rebellion, the elections of 1965 and Kasa-Vubu\'s dismissal of Tshombe, until '
      'Mobutu\'s coup (24 November 1965).',
      '自卢卢阿堡宪法（1964年8月1日）起：刚果民主共和国，冲伯借雇佣军之过渡政府与比美于斯坦利维尔对辛巴叛乱之营救，1965年选举与卡萨武布罢免冲伯，至蒙博托政变'
      '（1965年11月24日）止。', short=MAND2),
    P(1965, 1967, 'Mobutu\'s military regime', '蒙博托之军政权',
      'From the coup of 24 November 1965: the High Command\'s rule by decree with parties suspended, the public hanging of the "Pentecost plotters" '
      '(1966), Léopoldville renamed Kinshasa (1966) and the Union Minière nationalised, until the founding of the MPR and the constitution of 1967.',
      '自1965年11月24日政变起：最高司令部以法令统治、暂停政党，公开绞死“圣灵降临节密谋者”（1966年），利奥波德维尔更名金沙萨（1966年），上加丹加矿业联合公司国有化，'
      '至人民革命运动成立与1967年宪法止。', short=MAND2),
    P(1967, 1977, 'The MPR party-state and Zairianisation', '人民革命运动党国与扎伊尔化',
      'From the founding of the Popular Movement of the Revolution (20 May 1967) and the constitution of June 1967: the MPR as the single party (the only '
      'legal party from December 1970), authenticité and the name Zaire (1971), Zairianisation of foreign businesses (1973), the Rumble in the Jungle '
      '(1974) and the copper crash, until the first Shaba war (1977).',
      '自人民革命运动成立（1967年5月20日）与1967年6月宪法起：该党为唯一政党（1970年12月起为唯一合法政党），本真化运动与国名扎伊尔（1971年），外资企业扎伊尔化（1973年），'
      '“丛林之战”（1974年）与铜价崩落，至第一次沙巴战争（1977年）止。'),
    P(1977, 1990, 'The Shaba wars and the debt crisis', '沙巴战争与债务危机',
      'From the first Shaba war (March 1977): the first state commissioners, the second invasion and the French and Belgian paratroops at Kolwezi (1978), '
      'debt, inflation and kleptocracy, Mobutu\'s Western alliance and the UDPS (1982), until Mobutu announced multiparty politics (24 April 1990).',
      '自第一次沙巴战争（1977年3月）起：首席国务专员，第二次入侵与法比伞兵空降科卢韦齐（1978年），债务、通胀与盗贼统治，蒙博托之西方同盟与民主与社会进步联盟（1982年），'
      '至蒙博托宣布多党制（1990年4月24日）止。'),
    P(1990, 1997, 'The transition', '过渡时期',
      'From the end of the single party (24 April 1990): the Sovereign National Conference (1991–1992), the army\'s looting of Kinshasa (1991, 1993), rival '
      'prime ministers (1993–1994), the Transitional Act of 1994 and Kengo\'s government, the Rwandan refugee camps in the Kivus, until the AFDL\'s capture '
      'of Kinshasa (17 May 1997).',
      '自一党制终结（1990年4月24日）起：主权全国会议（1991—1992年），军队洗劫金沙萨（1991、1993年），对立总理（1993—1994年），1994年《过渡法》与肯戈政府，基伍之卢旺达难民营，'
      '至刚果解放民主力量联盟攻克金沙萨（1997年5月17日）止。', short=MANDSP)],
    source=SRCC[ZRE], reason='re-phased (§1a)')
PHS[DRC] = d.rephase(DRC, [
    P(1997, 2003, 'The Kabilas and the Second Congo War', '卡比拉父子与第二次刚果战争',
      'From the AFDL\'s capture of Kinshasa (17 May 1997): Laurent-Désiré Kabila\'s rule by decree with parties banned, the Rwandan and Ugandan invasion '
      '(August 1998) and the war of nine African armies, the rebel administrations in the east, his assassination (16 January 2001) and Joseph Kabila, '
      'the Sun City and Pretoria agreements, until the transitional government (30 June 2003).',
      '自刚果解放民主力量联盟攻克金沙萨（1997年5月17日）起：洛朗-德西雷·卡比拉以法令统治并禁止政党，卢旺达与乌干达入侵（1998年8月）及九国军队之战，东部叛军行政，其遇刺'
      '（2001年1月16日）与约瑟夫·卡比拉，太阳城与比勒陀利亚协议，至过渡政府（2003年6月30日）止。',
      short=('it starts with the polity; cut at the transitional government of 30 June 2003, which ended the war\'s partition of the country',
             '与政体同始；断于2003年6月30日过渡政府，结束战争对国家之分割')),
    P(2003, 2006, 'The 1+4 transition', '“1+4”过渡',
      'From the transitional constitution and government (30 June 2003): Joseph Kabila with four vice-presidents from the government, the RCD, the MLC and '
      'the civilian opposition, the integration of the armies, the Ituri conflict and MONUC, the constitutional referendum (December 2005), until the '
      'constitution of 18 February 2006.',
      '自过渡宪法与政府（2003年6月30日）起：约瑟夫·卡比拉与来自政府、刚果民主联盟、刚果解放运动及文官反对派之四位副总统，军队整编，伊图里冲突与联合国刚果特派团，宪法公投'
      '（2005年12月），至2006年2月18日宪法止。', short=MANDE),
    P(2006, 2019, 'The Third Republic under Joseph Kabila', '约瑟夫·卡比拉治下之第三共和国',
      'From the constitution of 18 February 2006: the elections of 2006 and the battle with Bemba\'s guard in Kinshasa (2007), Gizenga and his successors '
      'as prime ministers, the CNDP and M23 wars (2008–2013), the disputed election of 2011, the delayed election of 2018, until Tshisekedi\'s inauguration '
      '(24 January 2019).',
      '自2006年2月18日宪法起：2006年选举与金沙萨对本巴卫队之战（2007年），基赞加及其后任总理，全国保卫人民大会与M23之战（2008—2013年），有争议之2011年选举，延宕之2018年选举，'
      '至齐塞克迪就职（2019年1月24日）止。'),
    P(2019, '', 'Tshisekedi\'s presidency', '齐塞克迪之总统任期',
      'From Tshisekedi\'s inauguration (24 January 2019), the first peaceful transfer of power: the coalition with Kabila and its break (2020–2021), the '
      'disputed election of 2023, the M23 and AFC capture of Goma (January 2025) and Bukavu (February 2025), the Washington and Doha talks, the FRN of '
      'Joseph Kabila (October 2026) and the referendum law of November 2026.',
      '自齐塞克迪就职（2019年1月24日），首次和平移交权力起：与卡比拉之联合及其破裂（2020—2021年），有争议之2023年选举，M23与刚果河联盟攻占戈马（2025年1月）与布卡武（2025年2月），'
      '华盛顿与多哈会谈，约瑟夫·卡比拉之国家重建阵线（2026年10月）与2026年11月公投法。',
      short=('cut at the first peaceful transfer of power (24 January 2019); it runs to the present', '断于首次和平移交权力（2019年1月24日）；延续至今'))],
    source=SRCC[DRC], reason='re-phased (§1a)')
PHS[RC1] = d.rephase(RC1, [
    P(1960, 1963, 'Youlou\'s republic', '尤卢之共和国',
      'From independence (15 August 1960): Abbé Fulbert Youlou\'s presidency with the UDDIA, the presidential constitution of 1961, his support for '
      'Katanga and his plan for a single party, until the Trois Glorieuses (13–15 August 1963).',
      '自独立（1960年8月15日）起：富尔贝·尤卢神父领刚果捍卫非洲利益民主联盟之总统任期，1961年总统制宪法，其支持加丹加与一党制计划，至“光荣三日”（1963年8月13—15日）止。', short=MANDEP),
    P(1963, 1964, 'Massamba-Débat\'s provisional government', '马桑巴-代巴之临时政府',
      'From the Trois Glorieuses (August 1963): the unions\' revolution and the army\'s choice of Massamba-Débat as head of a provisional government, the '
      'constitution of December 1963 and his election as president, until the founding of the MNR (July 1964).',
      '自“光荣三日”（1963年8月）起：工会革命与军队择马桑巴-代巴领导临时政府，1963年12月宪法与其当选总统，至全国革命运动成立（1964年7月）止。', short=MAND2),
    P(1964, 1968, 'The MNR one-party state', '全国革命运动一党制国家',
      'From the founding of the National Movement of the Revolution (2 July 1964): scientific socialism, the JMNR youth militia and Cuban advisers, the '
      'prime ministers Lissouba and Noumazalaye, until the officers\' coup (August–September 1968).',
      '自全国革命运动成立（1964年7月2日）起：科学社会主义，全国革命运动青年民兵与古巴顾问，利苏巴与努马扎莱两任总理，至军官政变（1968年8—9月）止。', short=MAND2),
    P(1968, 1969, 'The National Council of the Revolution', '全国革命委员会',
      'From the coup of August–September 1968: Captain Ngouabi\'s National Council of the Revolution, Raoul as acting head of state and Ngouabi\'s '
      'presidency from 1 January 1969, until the People\'s Republic (31 December 1969).',
      '自1968年8—9月政变起：恩古瓦比上尉之全国革命委员会，拉乌尔代理国家元首，1969年1月1日起恩古瓦比任总统，至人民共和国（1969年12月31日）止。', short=MANDSP)],
    source=SRC[RC1], reason='re-phased (§1a)')
PHS[PRC] = d.rephase(PRC, [
    P(1969, 1977, 'Ngouabi\'s PCT state', '恩古瓦比之劳动党国家',
      'From the People\'s Republic (31 December 1969): the PCT as Marxist–Leninist vanguard party, the red flag, the failed coups of 1970 and 1972 (the M22 '
      'maquis), oil from Pointe-Noire, Lopes and Goma as prime ministers, until Ngouabi\'s assassination (18 March 1977).',
      '自人民共和国（1969年12月31日）起：劳动党为马列主义先锋党，红旗，1970与1972年政变未遂（“M22”游击队），黑角石油，洛佩斯与戈马任总理，至恩古瓦比遇刺（1977年3月18日）止。', short=MANDEP),
    P(1977, 1979, 'The Military Committee of the Party', '党的军事委员会',
      'From Ngouabi\'s assassination (March 1977): the execution of Massamba-Débat and the murder of Cardinal Biayenda, the Military Committee of the PCT '
      'under Yhombi-Opango, until the Central Committee removed him (5 February 1979).',
      '自恩古瓦比遇刺（1977年3月）起：处决马桑巴-代巴与比亚延达枢机遇害，永比-奥潘戈领导之劳动党军事委员会，至中央委员会撤其职（1979年2月5日）止。', short=MAND2),
    P(1979, 1991, 'Sassou Nguesso\'s PCT state', '萨苏-恩格索之劳动党国家',
      'From Sassou Nguesso\'s accession (February 1979): the constitution of 1979, the oil boom and the debt of the 1980s, the Soviet treaty (1981), '
      'structural adjustment, the PCT\'s abandonment of Marxism–Leninism (December 1990), until the Sovereign National Conference renamed the state (June 1991).',
      '自萨苏-恩格索上台（1979年2月）起：1979年宪法，1980年代石油繁荣与债务，对苏条约（1981年），结构调整，劳动党放弃马克思列宁主义（1990年12月），至主权全国会议改国号（1991年6月）止。')],
    source=SRC[PRC], reason='re-phased (§1a)')
PHS[RC2] = d.rephase(RC2, [
    P(1991, 1992, 'The National Conference\'s transition', '全国会议之过渡',
      'From the end of the Sovereign National Conference (June 1991): Milongo\'s transitional government and the Higher Council of the Republic beside '
      'President Sassou Nguesso, the referendum of March 1992, until Lissouba\'s inauguration (31 August 1992).',
      '自主权全国会议结束（1991年6月）起：萨苏-恩格索总统之外有米隆戈之过渡政府与共和国最高委员会，1992年3月公投，至利苏巴就职（1992年8月31日）止。', short=MANDEP),
    P(1992, 1997, 'Lissouba\'s republic', '利苏巴之共和国',
      'From Lissouba\'s inauguration (August 1992): the semi-presidential constitution of 1992 and its prime ministers, the dissolution crisis of 1992, the '
      'militia war of 1993–1994 (Cocoyes, Ninjas, Cobras), Yhombi-Opango\'s government, until Sassou Nguesso\'s victory in the civil war of 1997 '
      '(October 1997).',
      '自利苏巴就职（1992年8月）起：1992年半总统制宪法及其总理，1992年解散危机，1993—1994年民兵战争（“椰子兵”“忍者”“眼镜蛇”），永比-奥潘戈政府，至萨苏-恩格索于1997年内战获胜'
      '（1997年10月）止。', short=MAND2),
    P(1997, 2002, 'The Fundamental Act', '《基本法》时期',
      'From Sassou Nguesso\'s return by force with Angolan troops (October 1997): the Fundamental Act of 24 October 1997 and the National Transitional '
      'Council, the Pool war against the Ninjas and Cocoyes (1998–1999) and the ceasefires, until the presidential constitution of 2002.',
      '自萨苏-恩格索借安哥拉军队武力复位（1997年10月）起：1997年10月24日《基本法》与全国过渡委员会，普尔省对“忍者”与“椰子兵”之战（1998—1999年）与停火，至2002年总统制宪法止。', short=MAND2),
    P(2002, 2015, 'The presidential constitution of 2002', '2002年总统制宪法时期',
      'From the constitution of 20 January 2002: Sassou Nguesso elected in 2002 and 2009, the oil revenues and HIPC debt relief (2010), the Mpila arms '
      'depot explosion (2012), until the constitution of 2015.',
      '自2002年1月20日宪法起：萨苏-恩格索于2002与2009年当选，石油收入与重债穷国减债（2010年），姆皮拉军火库爆炸（2012年），至2015年宪法止。'),
    P(2015, '', 'The constitution of 2015', '2015年宪法时期',
      'From the constitution approved by the referendum of 25 October 2015 (promulgated 6 November): the third-term election of 2016 and the Pool conflict, '
      'the hidden-debt crisis and the IMF programmes, Mouamba and Makosso as prime ministers under the president, and Sassou Nguesso\'s re-elections of '
      '2021 and March 2026.',
      '自2015年10月25日公投通过（11月6日颁布）之宪法起：2016年第三任期选举与普尔冲突，隐性债务危机与国际货币基金组织计划，穆安巴与马科索于总统之下任总理，萨苏-恩格索于2021与2026年3月连任。')],
    source=SRCC[RC2], reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. new polities: the Congo Free State (S314 R1 a, C040) and the State of Katanga (C043)
CFS = d.add_polity(
    fields=dict(name_en='Congo Free State', name_zh='刚果自由邦', region_id='reg.central_africa', present_day_codes='COD', founder_en='Leopold II',
                founder_zh='利奥波德二世', evidence_tier='A', enwiki='Congo Free State', wikidata='Q76048'),
    spans=[dict(start=1885, end=1908, start_precision=XA, end_precision=XA, certainty=CE, source=FS_SRC,
                note_en=TAG[0] + 'Leopold II\'s Independent State of the Congo, added under S314 R1 a (C040): the International Association of the Congo '
                '(from 1879) won recognition of its flag and sovereignty from the United States (April 1884) and the powers at the Berlin conference '
                '(23 February 1885); the Belgian chambers allowed the king to head another state in a union "exclusively personal" (28 and 30 April 1885); '
                'he took the style of Sovereign (29 May 1885, WorldStatesmen) and the state was proclaimed at Banana and Vivi (1 July 1885, enwiki). It had '
                'its own government in Brussels, a governor-general at Vivi and then Boma, the Force Publique, revenue, laws and wars, in personal union with '
                'Belgium (U0113); its territory counts to it, not to Belgium (§3.2, §7b). Ends with the annexation by Belgium (15 November 1908), after which '
                'the Belgian Congo is a colony of Belgium (A0733). Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '利奥波德二世之刚果独立国，依S314 R1 a增补（C040）：刚果国际协会（1879年起）获美国（1884年4月）与柏林会议诸国（1885年2月23日）承认其旗帜与主权；'
                '比利时两院准许国王出任另一国元首，联合“纯属个人”（1885年4月28与30日）；其称君主（1885年5月29日，WorldStatesmen），国家于巴纳纳与维维宣告成立（1885年7月1日，英文维基）。'
                '其于布鲁塞尔有自身政府，于维维继于博马设总督，有公安军、财政、法律与战争，与比利时为共主邦联（U0113）；其领土计入本国而非比利时（§3.2、§7b）。1908年11月15日为比利时兼并而止，'
                '此后比属刚果为比利时殖民地（A0733）。证据等级A（I4 v1.24）。')],
    phases=[P(1885, 1892, 'Foundation and occupation', '建国与占领',
              'From the proclamation (1 July 1885): the stations along the river, the railway concessions and the Belgian loan (1890), the anti-slavery '
              'Brussels conference (1889–1890), Tippu Tip as governor of Stanley Falls (1887), the Stairs expedition against Msiri (1891), until the decrees '
              'of the Domaine privé and the war with the Swahili-Arab traders (1891–1892).',
              '自宣告成立（1885年7月1日）起：沿河诸站，铁路特许与比利时贷款（1890年），布鲁塞尔反奴隶贸易会议（1889—1890年），蒂普·蒂卜任斯坦利瀑布总督（1887年），斯泰尔斯远征'
              '姆西里（1891年），至“私人领地”诸法令与对斯瓦希里—阿拉伯商人之战（1891—1892年）止。',
              short=('it starts with the polity; cut at the decrees of the Domaine privé and the Arab war (1891–1892), which turned the state to forced rubber '
                     'collection and conquest', '与政体同始；断于“私人领地”诸法令与阿拉伯战争（1891—1892年），国家自此转向强迫采集橡胶与征服')),
            P(1892, 1908, 'Red rubber', '红色橡胶',
              'From the Congo Arab war (1892–1894): the conquest of the east and of Katanga, the Lado Enclave and the Nile campaign (Rejaf 1897), the rubber '
              'regime of quotas, hostages and mutilation enforced by the Force Publique and the concession companies, the Casement report (1904) and the '
              'Commission of Inquiry, the Congo Reform Association, until the annexation by Belgium (15 November 1908).',
              '自刚果阿拉伯战争（1892—1894年）起：征服东部与加丹加，拉多飞地与尼罗河战役（雷贾夫，1897年），公安军与特许公司以配额、人质与断肢推行之橡胶制度，凯斯门特报告（1904年）'
              '与调查委员会，刚果改革协会，至比利时兼并（1908年11月15日）止。')],
    ratings={}, source=FS_SRC, reason_en='S314 C040 added under R1 a: the Congo Free State (1885–1908), in personal union with Belgium')
KAT = d.add_polity(
    fields=dict(name_en='State of Katanga', name_zh='加丹加国', region_id='reg.central_africa', present_day_codes='COD', founder_en='Moïse Tshombe',
                founder_zh='摩伊兹·冲伯', evidence_tier='A', enwiki='State of Katanga', wikidata='Q1148907'),
    spans=[dict(start=1960, end=1963, start_precision=XA, end_precision=XA, certainty=CE, source=KT_SRC,
                note_en=TAG[0] + 'The secessionist state of Katanga province (S314 C043, added as screened): proclaimed independent by Moïse Tshombe of '
                'CONAKAT on 11 July 1960 with Belgian support and the Union Minière\'s revenue, with its own constitution (August 1960), assembly, '
                'gendarmerie and mercenaries, currency (the Katangese franc) and capital at Élisabethville; recognised by no state. It held southern Katanga '
                'behind a front line for two and a half years (I3, the v1.57 note: a frontier, not guerrilla zones), while the Baluba north was retaken by '
                'the central government (November 1961). Ends when Tshombe declared the secession over at Kolwezi (14 January 1963, WorldStatesmen; the '
                'remaining parts occupied by the UN on 21 January, enwiki). Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '加丹加省之分离国家（S314 C043，依筛选增补）：1960年7月11日由加丹加部落协会联合会之摩伊兹·冲伯在比利时支持与上加丹加矿业联合公司财源下宣布独立，有自身之宪法'
                '（1960年8月）、议会、宪兵与雇佣军、货币（加丹加法郎）与首都伊丽莎白维尔；无国承认。其于前线之后据有南加丹加两年半（I3，v1.57注：为边界而非游击区），北部巴卢巴地区则为中央政府收复'
                '（1961年11月）。1963年1月14日冲伯于科卢韦齐宣布分离终结而止（WorldStatesmen；1月21日联合国占领余部，英文维基）。证据等级A（I4 v1.24）。')],
    phases=[P(1960, 1963, 'The Katangese secession', '加丹加分离',
              'From the proclamation (11 July 1960): the Belgian officers and the gendarmerie, the war with the Baluba of the north, Lumumba\'s murder near '
              'Élisabethville (January 1961), Tshombe\'s detention in the Congo (April–June 1961), the UN operations Rumpunch and Morthor and Hammarskjöld\'s '
              'death (1961), until Operation Grandslam and the surrender at Kolwezi (January 1963).',
              '自宣布成立（1960年7月11日）起：比利时军官与宪兵，与北部巴卢巴人之战，卢蒙巴于伊丽莎白维尔附近遇害（1961年1月），冲伯于刚果被扣（1961年4—6月），联合国“朗姆酒拳”与'
              '“莫尔托”行动及哈马舍尔德殒命（1961年），至“大满贯”行动与科卢韦齐投降（1963年1月）止。', short=WHOLE)],
    ratings={}, source=KT_SRC, reason_en='S314 C043 added as screened: the State of Katanga (1960–1963)')
assert (CFS, KAT) == ('P02342', 'P02343'), (CFS, KAT)
NEW = [CFS, KAT]
SRC[CFS], SRC[KAT] = FS_SRC, KT_SRC
SRCN[CFS], SRCN[KAT] = FS_SRC, KT_SRC
ALL = LEG + NEW
UN_ = d.add_union('Belgium and the Congo Free State', '比利时—刚果自由邦联合', [(BEL, 1885, 1908), (CFS, 1885, 1908)], source=FS_SRC,
                  note_en='Leopold II, king of the Belgians, was also Sovereign of the Independent State of the Congo, by the Belgian chambers\' resolutions of 28 '
                  'and 30 April 1885 ("exclusively personal"); the two states kept separate governments. Ended by Belgium\'s annexation of the Congo (15 '
                  'November 1908) (S314 R1 a).',
                  note_zh='比利时国王利奥波德二世依比利时两院1885年4月28与30日决议（“纯属个人”）兼任刚果独立国君主；两国各有政府。1908年11月15日比利时兼并刚果而终（S314 R1 a）。')
assert UN_ == 'U0113', UN_
for a_, b_, typ, s_, cert, nen, nzh, src in [
        (CFS, BEL, 'merged_into', 1908, CE, 'Annexed by Belgium by the treaty of cession and the Colonial Charter (15 November 1908); the Belgian Congo is counted to Belgium',
         '依割让条约与《殖民宪章》为比利时兼并（1908年11月15日）；比属刚果计入比利时', FS_SRC),
        (KAT, ZRE, 'split_from', 1960, CE, 'Katanga province seceded (11 July 1960); retaken by the UN and the central government (January 1963)',
         '加丹加省分离（1960年7月11日）；为联合国与中央政府收复（1963年1月）', KT_SRC),
        (RC1, PRC, 'succeeded_by', 1969, CE, 'The People\'s Republic proclaimed on 31 December 1969 (v1.14 clause 2)', '1969年12月31日宣布人民共和国（v1.14第2款）', SRC[RC1]),
        (PRC, RC2, 'succeeded_by', 1991, CE, 'The Sovereign National Conference restored the Republic of the Congo (1991, v1.14 clause 1)', '主权全国会议恢复刚果共和国（1991年，v1.14第1款）', SRC[PRC]),
        (ZRE, DRC, 'succeeded_by', 1997, CE, 'The AFDL took Kinshasa and re-founded the state (17 May 1997, v1.21)', '刚果解放民主力量联盟攻克金沙萨并重建国家（1997年5月17日，v1.21）', SRC[ZRE])]:
    d.add_relation(a_, b_, typ, start=str(s_), certainty=cert, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [(' (prime minister and chief of the provisional government to ', '（总理兼临时政府首脑，至'), (' (head of state from ', '（自'),
       (' (president of the National Council of the Revolution from ', '（全国革命委员会主席，自'), (' (chairman of the College of Commissioners-General)', '（总委员团主席）'),
       (' (rival prime minister into 1994)', '（对立总理，延至1994年）'), (' (in rebellion, at Stanleyville)', '（叛乱中，驻斯坦利维尔）'),
       (' (first state commissioner)', '（首席国务专员）'), (' (interim to ', '（临时，至'), (' (acting from ', '（代理，自'), (' (party president to ', '（党主席，至'),
       (' (a prisoner ', '（被扣押，'), ('one row from ', '一行，自'), (' (disputed)', '（有争议）'), (' (dismissed)', '（被免职）'), (' (fled)', '（出逃）'),
       (' (assassinated)', '（遇刺）'), (' (killed)', '（被杀）'), (' (deposed)', '（被废）'), (' (resigned)', '（辞职）'), (' (died)', '（卒）'), (' (acting)', '（代理）'),
       ('the same dates', '日期同'), ('not listed', '未列'), ('c. ', '约'), ('?', '？'), (' from ', '自'), (' to ', '至'), ('; ', '；'), (' and ', '与'), ('acting', '代理'), (', ', '，')]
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
def R(pid_, rid, name, zh, s, e, cert, le, we, x=('', ''), title='title.president', role='head_of_state', acting=F, src=None, sp='', ep=''):
    """rid None = add. le, we: list dates (enwiki, WorldStatesmen), converted to Chinese; x: (en, zh) remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {le}; WorldStatesmen: {we}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{zhd(le)}；WorldStatesmen：{zhd(we)}' + (f'。{x[1]}' if x[1] else '')
    f = dict(start=str(s), end='' if e is None else str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
    if rid:
        assert RUL[rid]['polity_id'] == pid_, (rid, pid_)
        if name is not None:
            f.update(name_en=name, name_zh=zh)
        d.set_ruler(rid, source=src or SRC[pid_], title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, alt_name_en='', alt_name_zh='', **f)
        N_ADD += 1
SAME = 'the same dates'
HS, HG, MO, RV = 'head_of_state', 'head_of_government', 'monarch', 'rival_claimant'
PRS, PM, FSC = 'title.president', 'title.prime_minister', 'title.first_state_commissioner'

# --- Congo-Léopoldville and Zaire: 8 rows checked, Mulamba deleted (military rule, A.3); Gizenga (rival), 8 first state commissioners, 8 transition prime ministers and Tshisekedi's rival government added
assert len(d.rulers(ZRE)) == 9
R(ZRE, 'R021455', None, None, 1960, 1965, CE, '1 July 1960–24 November 1965 (deposed)', '27 June 1960–25 November 1965',
  x=('Head of state under the Loi fondamentale and president under the Luluabourg constitution; ABAKO', '依《基本法》任国家元首，依卢卢阿堡宪法任总统；刚果人联盟'))
R(ZRE, 'R021453', None, None, 1960, 1960, CE, '24 June–5 September 1960 (dismissed)', '24 June–5 September 1960',
  x=('MNC-L; dismissed by Kasa-Vubu, he kept a rival government until Mobutu\'s takeover (14 September 1960); murdered in Katanga (17 January 1961). Iléo\'s first government (15 days) not entered',
     '刚果民族运动卢蒙巴派；遭卡萨武布罢免，保有对立政府至蒙博托接管（1960年9月14日）；于加丹加遇害（1961年1月17日）。伊莱奥首届政府（15日）未录'), title=PM, role=HG)
R(ZRE, 'R021454', None, None, 1960, 1961, CE, '3 October 1960–9 February 1961', '4 October 1960–9 February 1961 (chairman of the College of Commissioners-General)',
  x=('Chairman of the board of graduates that Mobutu installed after suspending parliament, the government in Léopoldville (Ndele, 13 days, not entered)',
     '蒙博托暂停议会后所设毕业生委员团之主席，为利奥波德维尔之政府（恩德莱，13日，未录）'), title='title.chairman_college_of_commissioners_congo', role=HG)
R(ZRE, None, 'Antoine Gizenga', '安托万·基赞加', 1960, 1961, CE, '13 December 1960–5 August 1961 (disputed)', '13 December 1960–5 August 1961 (in rebellion, at Stanleyville)',
  x=('Lumumba\'s deputy, whose Stanleyville government claimed to be the lawful government of the Republic of the Congo (recognised by the Soviet Union, China and others) and held Orientale and Kivu; joined Adoula\'s government as deputy prime minister (X1400; S217 R3 a)',
     '卢蒙巴之副手，其斯坦利维尔政府自称刚果共和国合法政府（获苏联、中国等承认），据有东方省与基伍；后任阿杜拉政府副总理（X1400；S217 R3 a）'), title=PM, role=RV)
R(ZRE, 'R021456', None, None, 1961, 1961, CE, '9 February–2 August 1961', SAME, x=('Second time; MNC-K; the government formed when the College handed back', '第二次；刚果民族运动卡隆吉派；总委员团交权时所组政府'), title=PM, role=HG)
R(ZRE, 'R021457', None, None, 1961, 1964, CE, '2 August 1961–30 June 1964', SAME, x=('Invested by the reconvened parliament at Lovanium; the end of Katanga (1963)', '经于洛瓦尼姆复会之议会授权；加丹加终结（1963年）'), title=PM, role=HG)
R(ZRE, 'R021458', None, None, 1964, 1965, CE, '10 July 1964–13 October 1965 (dismissed)', SAME,
  x=('Former president of Katanga, head of the transitional government under the Luluabourg constitution; CONACO won the elections of 1965; dismissed by Kasa-Vubu',
     '前加丹加总统，卢卢阿堡宪法下过渡政府首脑；刚果全国大会于1965年选举获胜；遭卡萨武布罢免'), title=PM, role=HG)
R(ZRE, 'R021459', None, None, 1965, 1965, CE, '13 October–25 November 1965 (deposed)', '18 October–14 November 1965',
  x=('Named by Kasa-Vubu, rejected by parliament; hanged in 1966 as a "Pentecost plotter"', '卡萨武布任命，遭议会否决；1966年作为“圣灵降临节密谋者”被绞死'), title=PM, role=HG)
d.delete_ruler('R021460', reason='Léonard Mulamba, prime minister 25 November 1965–26 October 1966 under Mobutu\'s military regime: under A.3 a military regime '
               'records the junta chief only (as S311 did for Kouandété in Dahomey); named in Mobutu\'s note', source=SRC[ZRE])
N_DEL += 1
R(ZRE, 'R022055', None, None, 1965, 1997, CE, '24 November 1965–16 May 1997 (fled)', '25 November 1965–17 May 1997',
  x=('Head of the army\'s High Command after the coup (Mulamba prime minister 1965–1966, not entered: military rule, A.3); founder and president of the MPR, the single party (no separate party-leader row); Mobutu Sese Seko from 10 January 1972; fled before the AFDL',
     '政变后任军队最高司令部首脑（穆兰巴1965—1966年任总理，未录：军人统治，A.3）；人民革命运动创建者与主席，该党为唯一政党（不另列党领导人）；1972年1月10日起称蒙博托·塞塞·塞科；于刚果解放民主力量联盟进军前出逃'))
for nm, zh_, s_, e_, le_, we_, xe, xz in [
        ('Mpinga Kasenda', '姆平加·卡森达', 1977, 1979, '6 July 1977–6 March 1979', SAME, 'The first holder of the restored office', '恢复该职后首任'),
        ('Bo-Boliko Lokonga', '博-博利科·洛孔加', 1979, 1980, '6 March 1979–27 August 1980', SAME, '', ''),
        ('Jean Nguza Karl-i-Bond', '让·恩古扎·卡尔-伊-邦德', 1980, 1981, '27 August 1980–18 April 1981 (resigned)', '27 August 1980–23 April 1981', 'First time; resigned in exile in Belgium', '第一次；于比利时流亡中辞职'),
        ('N\'Singa Udjuu', '恩辛加·乌朱', 1981, 1982, '23 April 1981–5 November 1982', SAME, '', ''),
        ('Léon Kengo wa Dondo', '莱昂·肯戈·瓦·东多', 1982, 1986, '5 November 1982–31 October 1986', SAME, 'First time; the IMF stabilisation programme', '第一次；国际货币基金组织稳定计划'),
        ('Mabi Mulumba', '马比·穆隆巴', 1987, 1988, '22 January 1987–7 March 1988', SAME, '', ''),
        ('Sambwa Pida Nbagui', '桑布瓦·皮达·恩巴吉', 1988, 1988, '7 March–26 November 1988', SAME, '', ''),
        ('Léon Kengo wa Dondo', '莱昂·肯戈·瓦·东多', 1988, 1990, '26 November 1988–4 May 1990', SAME, 'Second time', '第二次')]:
    R(ZRE, None, nm, zh_, s_, e_, CE, le_, we_ + ' (first state commissioner)', x=(f'{xe + "; " if xe else ""}head of government under the MPR party-state (A.3: one-party state)',
      f'{xz + "；" if xz else ""}人民革命运动党国体制下之政府首脑（A.3：一党制国家）'), title=FSC, role=HG)
for nm, zh_, s_, e_, le_, we_, xe, xz, rl in [
        ('Lunda Bululu', '伦达·布卢卢', 1990, 1991, '4 May 1990–1 April 1991', SAME, 'The first government of the transition', '过渡期首届政府', HG),
        ('Mulumba Lukoji', '穆隆巴·卢科吉', 1991, 1991, '1 April–29 September 1991', SAME, '', '', HG),
        ('Étienne Tshisekedi', '艾蒂安·齐塞克迪', 1991, 1991, '29 September–1 November 1991 (dismissed)', SAME, 'First time; UDPS; dismissed by Mobutu (Mungul Diaka, 24 days, not entered)', '第一次；民主与社会进步联盟；遭蒙博托罢免（蒙古尔·迪亚卡，24日，未录）', HG),
        ('Jean Nguza Karl-i-Bond', '让·恩古扎·卡尔-伊-邦德', 1991, 1992, '25 November 1991–15 August 1992', SAME, 'Second time; UFERI', '第二次；独立联邦主义者与共和派联盟', HG),
        ('Étienne Tshisekedi', '艾蒂安·齐塞克迪', 1992, 1993, '15 August 1992–18 March 1993 (dismissed)', SAME, 'Second time; elected by the Sovereign National Conference; dismissed by Mobutu', '第二次；由主权全国会议选出；遭蒙博托罢免', HG),
        ('Étienne Tshisekedi', '艾蒂安·齐塞克迪', 1993, 1994, 'not listed', '18 March 1993 (rival prime minister into 1994)', 'Third time; the High Council of the Republic held him the lawful prime minister against Birindwa (dual institutions until the Transitional Act of 1994)', '第三次；共和国高级委员会视其为对抗比林德瓦之合法总理（双重机构至1994年《过渡法》）', RV),
        ('Faustin Birindwa', '福斯坦·比林德瓦', 1993, 1994, '18 March 1993–14 January 1994', SAME, 'Mobutu\'s prime minister against Tshisekedi', '蒙博托所任、与齐塞克迪对立之总理', HG),
        ('Léon Kengo wa Dondo', '莱昂·肯戈·瓦·东多', 1994, 1997, '6 July 1994–2 April 1997', SAME, 'Third time; elected by the transitional parliament (Tshisekedi\'s third government, 7 days, not entered)', '第三次；由过渡议会选出（齐塞克迪第三届政府，7日，未录）', HG),
        ('Likulia Bolongo', '利库利亚·博隆戈', 1997, 1997, '9 April–16 May 1997 (deposed)', SAME, 'A general named under the state of emergency; fled with Mobutu', '紧急状态下任命之将军；随蒙博托出逃', HG)]:
    R(ZRE, None, nm, zh_, s_, e_, CE, le_, we_, x=(f'{xe + "; " if xe else ""}head of the government of the transition (gov.provisional, A.3)',
      f'{xz + "；" if xz else ""}过渡政府首脑（临时政府，A.3）'), title=PM, role=rl)

# --- Democratic Republic of the Congo: 3 rows checked; 9 prime ministers added (premier-presidential from 2006, D1 a)
assert len(d.rulers(DRC)) == 3
R(DRC, 'R023365', None, None, 1997, 2001, CE, '17 May 1997–16 January 2001 (assassinated)', SAME,
  x=('AFDL; ruled by decree as president and head of government, parties banned to 2001 (no prime minister)', '刚果解放民主力量联盟；以法令兼任总统与政府首脑，至2001年禁止政党（无总理）'))
R(DRC, 'R023366', None, None, 2001, 2019, CE, '26 January 2001–24 January 2019 (acting from 17 January 2001)', '17 January 2001 (interim to 26 January 2001)–24 January 2019',
  x=('Head of the 1+4 transition with four vice-presidents (2003–2006, not entered: the president led the transitional government); elected 2006 and 2011; PPRD',
     '“1+4”过渡首脑，设四位副总统（2003—2006年，未录：总统领导过渡政府）；2006与2011年当选；人民重建与民主党'))
R(DRC, 'R023367', None, None, 2019, None, CE, '24 January 2019–', SAME,
  x=('UDPS; elected 2018 and 2023; in office in November 2026 (news reports)', '民主与社会进步联盟；2018与2023年当选；2026年11月在任（新闻报道）'), src=SRCN[DRC])
for nm, zh_, s_, e_, le_, we_, xe, xz, act in [
        ('Antoine Gizenga', '安托万·基赞加', 2006, 2008, '30 December 2006–10 October 2008 (resigned)', SAME, 'PALU', '统一卢蒙巴党', F),
        ('Adolphe Muzito', '阿道夫·穆济托', 2008, 2012, '10 October 2008–6 March 2012', SAME, 'PALU', '统一卢蒙巴党', F),
        ('Louis Alphonse Koyagialo', '路易·阿方斯·科亚贾洛', 2012, 2012, '6 March–18 April 2012 (acting)', SAME, 'Acting for 43 days', '代理43日', T),
        ('Augustin Matata Ponyo', '奥古斯丁·马塔塔·波尼奥', 2012, 2016, '18 April 2012–17 November 2016', '18 April 2012–20 December 2016', 'PPRD', '人民重建与民主党', F),
        ('Samy Badibanga', '萨米·巴迪班加', 2016, 2017, '17 November 2016–18 May 2017', '20 December 2016–18 May 2017', 'After the Saint-Sylvestre talks', '圣西尔维斯特会谈后', F),
        ('Bruno Tshibala', '布鲁诺·齐巴拉', 2017, 2019, '18 May 2017–7 September 2019', SAME, '', '', F),
        ('Sylvestre Ilunga Ilunkamba', '西尔维斯特·伊伦加·伊伦坎巴', 2019, 2021, '7 September 2019–27 April 2021', SAME, 'PPRD, in the coalition with Kabila', '人民重建与民主党，与卡比拉联合期间', F),
        ('Jean-Michel Sama Lukonde', '让-米歇尔·萨马·卢孔德', 2021, 2024, '27 April 2021–12 June 2024', SAME, '', '', F),
        ('Judith Suminwa', '朱迪特·苏明瓦', 2024, None, '12 June 2024–', SAME, 'The first woman to hold the office; reappointed August 2025; in office in October 2026 (news reports)', '首位女性总理；2025年8月续任；2026年10月在任（新闻报道）', F)]:
    R(DRC, None, nm, zh_, s_, e_, CE, le_, we_, x=(f'{xe + "; " if xe else ""}prime minister under art. 78 of the constitution of 2006 (premier-presidential, S320 D1 a)',
      f'{xz + "；" if xz else ""}依2006年宪法第78条任总理（总理—总统制，S320 D1 a）'), title=PM, role=HG, acting=act, src=SRCC[DRC] + (';' + NW if e_ is None else ''))

# --- Republic of the Congo 1960–1969: 4 rows checked; 2 prime ministers added
assert len(d.rulers(RC1)) == 4
R(RC1, 'R021444', None, None, 1960, 1963, CE, '15 August 1960–15 August 1963 (deposed)', '21 November 1959–15 August 1963',
  x=('UDDIA; prime minister from 1958 and president from November 1959; resigned during the Trois Glorieuses (the army commanders, 1 day, not entered)',
     '刚果捍卫非洲利益民主联盟；1958年起任总理，1959年11月起任总统；于“光荣三日”中辞职（军队指挥官，1日，未录）'))
R(RC1, 'R021445', None, None, 1963, 1968, CE, '16 August 1963–4 September 1968 (deposed)', '16 August 1963–4 September 1968 (prime minister and chief of the provisional government to 21 December 1963)',
  x=('Head of the provisional government, then president under the constitution of December 1963; founder of the MNR, the single party (no separate party-leader row); executed in 1977',
     '临时政府首脑，后依1963年12月宪法任总统；全国革命运动创建者，该党为唯一政党（不另列党领导人）；1977年被处决'))
for nm, zh_, s_, e_, le_ in [('Pascal Lissouba', '帕斯卡尔·利苏巴', 1963, 1966, '24 December 1963–15 April 1966'),
                             ('Ambroise Noumazalaye', '安布鲁瓦兹·努马扎莱', 1966, 1968, '6 May 1966–12 January 1968')]:
    R(RC1, None, nm, zh_, s_, e_, CE, le_, SAME, x=('MNR; prime minister under the constitution of 1963 (A.3: one-party state from 1964)', '全国革命运动；依1963年宪法任总理（A.3：1964年起为一党制国家）'), title=PM, role=HG)
R(RC1, 'R021446', None, None, 1968, 1969, CE, '5 September 1968–1 January 1969 (acting)', '4 September 1968–1 January 1969 (prime minister and chief of the provisional government to 1 January 1969)',
  x=('Prime minister from 4 August 1968 and acting head of state for the National Council of the Revolution', '1968年8月4日起任总理，代全国革命委员会任代理国家元首'), title='title.head_of_state', acting=T)
R(RC1, 'R021447', None, None, 1968, 1969, CE, '1 January–31 December 1969', '1 January–31 December 1969 (president of the National Council of the Revolution from 4 September 1968)',
  x=('Chief of the officers\' council from the coup, head of state from 1 January 1969 (A.3: junta chief); continues in the People\'s Republic', '自政变起任军官委员会首脑，1969年1月1日起兼国家元首（A.3：军政府首脑）；延续于人民共和国'),
  title='title.president_of_the_cnr_congo')

# --- People's Republic of the Congo: 3 rows checked; 6 prime-minister rows added (A.3: communist state)
assert len(d.rulers(PRC)) == 3
R(PRC, 'R022006', None, None, 1969, 1977, CE, '31 December 1969–18 March 1977 (assassinated)', SAME,
  x=('President of the PCT Central Committee and President of the Republic (no separate party-leader row)', '劳动党中央委员会主席兼共和国总统（不另列党领导人）'))
R(PRC, 'R022007', None, None, 1977, 1979, CE, '3 April 1977–5 February 1979 (resigned)', '3 April 1977–5 February 1979',
  x=('President of the Military Committee of the PCT (the collective committee 18 March–3 April 1977 not entered); removed by the Central Committee', '劳动党军事委员会主席（1977年3月18日至4月3日之集体委员会未录）；为中央委员会所撤'))
R(PRC, 'R022008', None, None, 1979, 1991, CE, '8 February 1979–1991', '7 February 1979–4 June 1991 (party president to 4 June 1991)',
  x=('President of the PCT Central Committee and President; one row in enwiki to 31 August 1992 (continued in P01334)', '劳动党中央委员会主席兼总统；英文维基一行至1992年8月31日（续于P01334）'))
for nm, zh_, s_, e_, le_, we_, act, xe, xz in [
        ('Henri Lopes', '亨利·洛佩斯', 1973, 1975, '28 July 1973–18 December 1975', SAME, F, 'The novelist', '小说家'),
        ('Louis Sylvain Goma', '路易·西尔万·戈马', 1975, 1984, '18 December 1975–7 August 1984', SAME, F, 'First time; kept through the Military Committee', '第一次；军事委员会期间留任'),
        ('Ange Édouard Poungui', '安热·爱德华·蓬吉', 1984, 1989, '7 August 1984–7 August 1989', SAME, F, '', ''),
        ('Alphonse Poaty-Souchlaty', '阿方斯·波阿蒂-苏什拉蒂', 1989, 1990, '7 August 1989–3 December 1990 (resigned)', '7 August 1989–3 December 1990', F, '', ''),
        ('Pierre Moussa', '皮埃尔·穆萨', 1990, 1991, '3 December 1990–8 January 1991 (acting)', SAME, T, 'Acting for 36 days', '代理36日'),
        ('Louis Sylvain Goma', '路易·西尔万·戈马', 1991, 1991, '8 January–8 June 1991', SAME, F, 'Second time; replaced by the National Conference\'s choice', '第二次；为全国会议所选者取代')]:
    R(PRC, None, nm, zh_, s_, e_, CE, le_, we_, x=(f'{xe + "; " if xe else ""}PCT; prime minister of the party-state (A.3: communist state)', f'{xz + "；" if xz else ""}劳动党；党国总理（A.3：共产主义国家）'),
      title=PM, role=HG, acting=act)

# --- Republic of the Congo from 1991: 3 rows checked; 6 prime ministers added (1991–1997; from 2015 president-parliamentary, D1 a)
assert len(d.rulers(RC2)) == 3
R(RC2, 'R023256', None, None, 1991, 1992, CE, '15 March–31 August 1992', '4 June 1991–31 August 1992',
  x=('First time; president during the transition with most powers passed to the prime minister chosen by the National Conference; defeated in 1992', '第一次；过渡期间任总统，大部权力移交全国会议所选之总理；1992年落选'))
R(RC2, 'R023257', None, None, 1992, 1997, CE, '31 August 1992–25 October 1997 (deposed)', '31 August 1992–24 October 1997 (fled)',
  x=('UPADS; elected 1992; fled in the civil war', '泛非社会民主联盟；1992年当选；于内战中出逃'))
R(RC2, 'R023258', None, None, 1997, None, CE, '25 October 1997–', '24 October 1997–',
  x=('Second time; in power by force with Angolan troops (Fundamental Act); elected 2002, 2009, 2016, 2021 and on 15 March 2026 (94.9%), sworn in 16 April 2026; prime ministers Mvouba (2005–2009, presidential constitution) and Mouamba and Makosso (from 2016, art. 83: president-parliamentary) not entered (A.3; S320 D1 a); in office in November 2026',
     '第二次；借安哥拉军队以武力掌权（《基本法》）；2002、2009、2016、2021年及2026年3月15日（94.9%）当选，2026年4月16日就职；总理姆武巴（2005—2009年，总统制宪法）与穆安巴、马科索（2016年起，第83条：总统—议会制）未录（A.3；S320 D1 a）；2026年11月在任'),
  src=SRCC[RC2] + ';' + NW)
for nm, zh_, s_, e_, le_, we_, xe, xz in [
        ('André Milongo', '安德烈·米隆戈', 1991, 1992, '8 June 1991–2 September 1992', SAME, 'Head of the transitional government chosen by the National Conference', '全国会议所选之过渡政府首脑'),
        ('Stéphane Maurice Bongho-Nouarra', '斯特凡·莫里斯·邦戈-努阿拉', 1992, 1992, '2 September–6 December 1992', SAME, 'UPADS; overthrown by a censure vote', '泛非社会民主联盟；遭不信任投票推翻'),
        ('Claude Antoine Dacosta', '克洛德·安托万·达科斯塔', 1992, 1993, '6 December 1992–23 June 1993', SAME, 'A national-unity government', '民族团结政府'),
        ('Joachim Yhombi-Opango', '约阿基姆·永比-奥潘戈', 1993, 1996, '23 June 1993–27 August 1996', SAME, 'RDD', '民主与发展联盟'),
        ('Charles David Ganao', '夏尔·达维德·加纳奥', 1996, 1997, '27 August 1996–8 September 1997', SAME, 'UFD', '民主力量联盟'),
        ('Bernard Kolélas', '贝尔纳·科莱拉斯', 1997, 1997, '8 September–15 October 1997 (deposed)', SAME, 'MCDDI; a government of the civil war', '争取民主与全面发展刚果运动；内战政府')]:
    R(RC2, None, nm, zh_, s_, e_, CE, le_, we_, x=(f'{xe}; prime minister under the transition or art. 75 of the constitution of 1992 (premier-presidential, S320 D1 a)',
      f'{xz}；过渡期或依1992年宪法第75条任总理（总理—总统制，S320 D1 a）'), title=PM, role=HG, src=SRCC[RC2])

# --- Congo Free State (added): the sovereign; Katanga (added): the president
R(CFS, None, 'Leopold II', '利奥波德二世', 1885, 1908, CE, '1 July 1885–15 November 1908', '29 May 1885–15 November 1908',
  x=('King of the Belgians and Sovereign of the Independent State of the Congo (Roi-Souverain), ruling from Brussels through his chief ministers (Strauch, Coquilhat, van Eetvelde, Liebrechts) and governors-general at Boma (Janssen, Wahis), not entered (absolute monarchy, A.3); ceded the state to Belgium',
     '比利时国王兼刚果独立国君主（国王兼君主），自布鲁塞尔经首席大臣（施特劳赫、科基拉、范埃特费尔德、列布雷希茨）与博马总督（扬森、瓦伊斯）统治，后者未录（君主专制，A.3）；将国家割让予比利时'),
  title='title.sovereign_congo_free_state', role=MO)
R(KAT, None, 'Moïse Tshombe', '摩伊兹·冲伯', 1960, 1963, CE, '11 July 1960–1963', '5 August 1960–14 January 1963 (a prisoner 26 April–22 June 1961)',
  x=('President of the provincial government from 30 June 1960, who proclaimed the secession; Munongo, Kibwe and Kiwele acted jointly while he was held at Coquilhatville (April–June 1961, not entered: a collective acting body)',
     '1960年6月30日起任省政府主席，宣布分离；其于科基拉维尔被扣期间（1961年4—6月）由穆农戈、基布韦与基韦莱共同代理（未录：集体代理机构）'))

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=CE, src=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src or SRC[pid_])
GT = 'government_type'
PREM = ('Premier-presidential: the president ends the prime minister\'s functions only on the government\'s resignation (A.3; S320 D1 a)',
        '总理—总统制：总统仅于政府辞职时终止总理职务（A.3；S320 D1 a）')
GOV = {
    ZRE: [('gov.rep.parliamentary', 1960, 1964, 'The Loi fondamentale of 1960: a head of state and a prime minister responsible to parliament (Mobutu\'s College of Commissioners, September 1960–February 1961, in the note)',
           '1960年《基本法》：国家元首与对议会负责之总理（蒙博托之总委员团，1960年9月—1961年2月，见注）'),
          ('gov.provisional', 1964, 1965, 'The Luluabourg constitution\'s transitional government pending elections, the president able to dismiss the prime minister', '卢卢阿堡宪法下待选举之过渡政府，总统可罢免总理'),
          ('gov.military', 1965, 1967, 'The army\'s High Command ruling by decree with parties suspended', '军队最高司令部以法令统治，暂停政党'),
          ('gov.party', 1967, 1977, 'The MPR, the single party de facto from 1967 and by law from December 1970', '人民革命运动，1967年起事实上、1970年12月起依法为唯一政党'),
          ('gov.party', 1977, 1990, 'The MPR party-state (the party the "supreme institution" from 1974)', '人民革命运动党国（1974年起该党为“最高机构”）'),
          ('gov.provisional', 1990, 1997, 'The transition: the National Conference, the High Council of the Republic and the Transitional Act of 1994 beside President Mobutu', '过渡期：蒙博托总统之外有全国会议、共和国高级委员会与1994年《过渡法》')],
    DRC: [('gov.provisional', 1997, 2003, 'Rule by decree under the decree-law of 27 May 1997, parties banned to 2001', '依1997年5月27日法令以法令统治，至2001年禁止政党'),
          ('gov.provisional', 2003, 2006, 'The transitional constitution of 2003: a president and four vice-presidents', '2003年过渡宪法：总统与四位副总统'),
          ('gov.rep.semi_presidential', 2006, 2019, *PREM), ('gov.rep.semi_presidential', 2019, '', *PREM)],
    RC1: [('gov.rep.presidential', 1960, 1963, 'Youlou\'s presidency under the constitutions of 1959 and 1961', '1959与1961年宪法下尤卢之总统任期'),
          ('gov.provisional', 1963, 1964, 'Massamba-Débat\'s provisional government and the constitution of December 1963', '马桑巴-代巴之临时政府与1963年12月宪法'),
          ('gov.party', 1964, 1968, 'The MNR, the single party from July 1964', '全国革命运动，1964年7月起为唯一政党'),
          ('gov.military', 1968, 1969, 'The National Council of the Revolution under Ngouabi', '恩古瓦比领导之全国革命委员会')],
    PRC: [('gov.party.communist', 1969, 1977, 'The PCT, the Marxist–Leninist vanguard and only legal party', '劳动党，马克思列宁主义先锋党与唯一合法政党'),
          ('gov.military', 1977, 1979, 'The Military Committee of the PCT', '劳动党军事委员会'),
          ('gov.party.communist', 1979, 1991, 'The PCT under the constitution of 1979 (Marxism–Leninism dropped December 1990)', '1979年宪法下之劳动党（1990年12月放弃马克思列宁主义）')],
    RC2: [('gov.provisional', 1991, 1992, 'The National Conference\'s Fundamental Act: Milongo\'s government and the Higher Council of the Republic beside President Sassou Nguesso', '全国会议之《基本法》：萨苏-恩格索总统之外有米隆戈政府与共和国最高委员会'),
          ('gov.rep.semi_presidential', 1992, 1997, PREM[0] + ' (art. 75 of the constitution of 1992)', PREM[1] + '（1992年宪法第75条）'),
          ('gov.provisional', 1997, 2002, 'The Fundamental Act of 24 October 1997 and the National Transitional Council', '1997年10月24日《基本法》与全国过渡委员会'),
          ('gov.rep.presidential', 2002, 2015, 'The constitution of 2002: an elected president as head of state and government', '2002年宪法：民选总统兼任国家元首与政府首脑'),
          ('gov.rep.semi_presidential', 2015, '', 'President-parliamentary: the president appoints the prime minister and terminates his functions (art. 83 of the constitution of 2015; president only, A.3; S320 D1 a)',
           '总统—议会制：总统任命总理并终止其职务（2015年宪法第83条；仅列总统，A.3；S320 D1 a）')],
    CFS: [('gov.mon.absolute', 1885, 1892, 'The Sovereign\'s absolute rule by decree from Brussels, without a Congolese or Belgian legislature', '君主自布鲁塞尔以法令专制统治，无刚果或比利时立法机构'),
          ('gov.mon.absolute', 1892, 1908, 'The Sovereign\'s absolute rule by decree (the Domaine de la Couronne and the concession companies)', '君主以法令专制统治（王室领地与特许公司）')],
    KAT: [('gov.rep.presidential', 1960, 1963, 'A president with a national assembly under the constitution of August 1960', '1960年8月宪法下之总统与国民议会')]}
for pid_, rows in GOV.items():
    for row in rows:
        v, s, e, nen, nzh = row[:5]
        A(pid_, GT, v, '', s, e, nen, nzh)
DRC_ATT = lambda pid_, s, e: [
    (pid_, 'language', 'lang.french', 'official', s, e, 'French', '法语', CE),
    (pid_, 'language', 'lang.lingala', 'major', s, e, 'Lingala, a national language, the language of Kinshasa and the army', '林加拉语，国家语言，金沙萨与军队之语言', CE),
    (pid_, 'language', 'lang.swahili', 'major', s, e, 'Swahili, a national language of the east', '斯瓦希里语，东部之国家语言', CE),
    (pid_, 'language', 'lang.kongo', 'minor', s, e, 'Kikongo, a national language of the west', '刚果语，西部之国家语言', CE),
    (pid_, 'language', 'lang.tshiluba', 'minor', s, e, 'Tshiluba, a national language of the Kasai', '契卢巴语，开赛之国家语言', CE),
    (pid_, 'religion', 'rel.catholicism', 'major', s, e, 'Catholic Christianity, 29.9% (2014)', '天主教，29.9%（2014年）', CE),
    (pid_, 'religion', 'rel.protestantism', 'major', s, e, 'Protestant Christianity, 26.7% (2014; other Christian 36.5%)', '新教，26.7%（2014年；其他基督教36.5%）', CE),
    (pid_, 'ethnic_group', 'eth.luba', 'major', s, e, 'Luba 18% (1983)', '卢巴人18%（1983年）', CE),
    (pid_, 'ethnic_group', 'eth.kongo', 'major', s, e, 'Kongo 16.1% (1983)', '刚果人16.1%（1983年）', CE),
    (pid_, 'ethnic_group', 'eth.mongo', 'major', s, e, 'Mongo 13.5% (1983)', '蒙戈人13.5%（1983年）', CE)]
RC_ATT = lambda pid_, s, e: [
    (pid_, 'language', 'lang.french', 'official', s, e, 'French', '法语', CE),
    (pid_, 'language', 'lang.lingala', 'major', s, e, 'Lingala, a national language of the north and Brazzaville', '林加拉语，北部与布拉柴维尔之国家语言', CE),
    (pid_, 'language', 'lang.kituba', 'major', s, e, 'Kituba (Munukutuba), a national language of the south', '基图巴语（穆努库图巴语），南部之国家语言', CE),
    (pid_, 'religion', 'rel.catholicism', 'major', s, e, 'Catholic Christianity, 33.1% (2010)', '天主教，33.1%（2010年）', CE),
    (pid_, 'religion', 'rel.protestantism', 'major', s, e, 'Protestant and revival churches, 42.2% (2010)', '新教与复兴教会，42.2%（2010年）', CE),
    (pid_, 'ethnic_group', 'eth.kongo', 'major', s, e, 'Kongo 40.5% (2014–15)', '刚果人40.5%（2014—15年）', CE),
    (pid_, 'ethnic_group', 'eth.teke', 'minor', s, e, 'Teke 16.9% (2014–15)', '泰凯人16.9%（2014—15年）', CE),
    (pid_, 'ethnic_group', 'eth.mbochi', 'minor', s, e, 'Mbochi 13.1% (2014–15); the Mbochi north has held power under Ngouabi, Yhombi-Opango and Sassou Nguesso', '姆博希人13.1%（2014—15年）；恩古瓦比、永比-奥潘戈与萨苏-恩格索治下姆博希人之北部掌权', CE)]
ATT = [*DRC_ATT(ZRE, 1960, 1997), *DRC_ATT(DRC, 1997, ''), *RC_ATT(RC1, 1960, 1969), *RC_ATT(PRC, 1969, 1991), *RC_ATT(RC2, 1991, ''),
       (PRC, 'ideology', 'ideo.marxism_leninism', 'official', 1969, 1990, 'Marxism–Leninism, the PCT\'s doctrine to December 1990', '马克思列宁主义，劳动党之学说，至1990年12月', CE),
       (RC1, 'ideology', 'ideo.marxism_leninism', 'official', 1964, 1968, 'The MNR\'s "scientific socialism", its declared doctrine', '全国革命运动之“科学社会主义”，其宣示之学说', PB),
       (CFS, 'language', 'lang.french', 'official', 1885, 1908, 'French, the language of the state (de facto)', '法语，国家语言（事实上）', CE),
       (CFS, 'language', 'lang.lingala', 'major', 1885, 1908, 'Lingala (Bangala), the river and Force Publique language', '林加拉语（班加拉语），河流沿线与公安军之语言', PB),
       (CFS, 'religion', 'rel.catholicism', 'major', 1885, 1908, 'Catholic Christianity, favoured by the state (Belgian missions)', '天主教，受国家扶持（比利时传教会）', CE),
       (CFS, 'religion', 'rel.african_traditional', 'majority', 1885, 1908, 'Traditional religions, the majority', '传统宗教，多数', PB),
       (CFS, 'ethnic_group', 'eth.bantu', 'majority', 1885, 1908, 'Bantu peoples (Kongo, Luba, Mongo and others) under Belgian and other European officers', '班图诸族（刚果、卢巴、蒙戈等）处于比利时及其他欧洲官员之下', CE),
       (KAT, 'language', 'lang.french', 'official', 1960, 1963, 'French', '法语', CE),
       (KAT, 'language', 'lang.swahili', 'major', 1960, 1963, 'Swahili, the lingua franca of the Copperbelt', '斯瓦希里语，铜带之通用语', CE),
       (KAT, 'religion', 'rel.catholicism', 'majority', 1960, 1963, 'Catholic Christianity, 71% (1965)', '天主教，71%（1965年）', CE),
       (KAT, 'ethnic_group', 'eth.lunda', 'major', 1960, 1963, 'Lunda 37% (1965), the base of CONAKAT', '隆达人37%（1965年），加丹加部落协会联合会之基础', CE),
       (KAT, 'ethnic_group', 'eth.luba', 'major', 1960, 1963, 'Baluba 30% (1965), mostly opposed to the secession', '巴卢巴人30%（1965年），多反对分离', CE)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh in [
        (ZRE, 'place.leopoldville', 'official', 1960, 1966, 'Léopoldville, renamed Kinshasa on 1 July 1966', '利奥波德维尔，1966年7月1日更名金沙萨'),
        (ZRE, 'place.kinshasa', 'official', 1966, 1997, 'Kinshasa', '金沙萨'), (DRC, 'place.kinshasa', 'official', 1997, '', 'Kinshasa', '金沙萨'),
        (RC1, 'place.brazzaville', 'official', 1960, 1969, 'Brazzaville', '布拉柴维尔'), (PRC, 'place.brazzaville', 'official', 1969, 1991, 'Brazzaville', '布拉柴维尔'),
        (RC2, 'place.brazzaville', 'official', 1991, '', 'Brazzaville', '布拉柴维尔'),
        (CFS, 'place.vivi', 'official', 1885, 1886, 'Vivi, July 1885–May 1886 (the government\'s seat in Brussels)', '维维，1885年7月至1886年5月（政府驻布鲁塞尔）'),
        (CFS, 'place.boma', 'official', 1886, 1908, 'Boma, from 1 May 1886 (the government\'s seat in Brussels)', '博马，1886年5月1日起（政府驻布鲁塞尔）'),
        (KAT, 'place.elisabethville', 'official', 1960, 1963, 'Élisabethville', '伊丽莎白维尔')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ZRE, 'alternative', 'Congo-Léopoldville', '刚果（利奥波德维尔）', 1960, 1966, 'The conventional name of the republic before the renaming of its capital', '首都更名前共和国之通称'),
        (ZRE, 'alternative', 'Congo-Kinshasa', '刚果（金沙萨）', 1966, 1971, 'The conventional name after 1966', '1966年后之通称'),
        (DRC, 'official', 'Democratic Republic of the Congo', '刚果民主共和国', 1997, '', 'République démocratique du Congo', '法语国名：République démocratique du Congo'),
        (DRC, 'alternative', 'Congo-Kinshasa', '刚果（金）', 1997, '', 'The conventional short form', '通用简称'),
        (RC1, 'official', 'Republic of the Congo', '刚果共和国', 1960, 1969, 'République du Congo', '法语国名：République du Congo'),
        (RC1, 'alternative', 'Congo-Brazzaville', '刚果（布拉柴维尔）', 1960, 1969, 'The conventional name', '通称'),
        (PRC, 'official', 'People\'s Republic of the Congo', '刚果人民共和国', 1969, 1991, 'République populaire du Congo', '法语国名：République populaire du Congo'),
        (RC2, 'official', 'Republic of the Congo', '刚果共和国', 1991, '', 'République du Congo', '法语国名：République du Congo'),
        (RC2, 'alternative', 'Congo-Brazzaville', '刚果（布）', 1991, '', 'The conventional short form', '通用简称'),
        (CFS, 'official', 'Independent State of the Congo', '刚果独立国', 1885, 1908, 'État indépendant du Congo', '法语国名：État indépendant du Congo'),
        (CFS, 'conventional', 'Congo Free State', '刚果自由邦', 1885, 1908, '', ''),
        (KAT, 'official', 'State of Katanga', '加丹加国', 1960, 1963, 'État du Katanga', '法语国名：État du Katanga')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' and pc == DS else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
SM = {ZRE: KN, DRC: KN, RC1: BZ, PRC: BZ, RC2: BZ, CFS: FS, KAT: KT}
def AR(a, nm, pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda y: (a, y, 'published', s_, CE, f'enwiki "{nm}": {a:g} thousand km²', f'英文维基“{nm}”：{a:g}千平方公里')
def UN(pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda p, y: (p, y, 'estimate', s_, PB, f'UN estimate for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）')
def ROW(pid_, nm, a, pairs):
    ar, un = AR(a, nm, pid_), UN(pid_)
    return [(*ar(y), *un(p, y)) for y, p in pairs]
MEAS = {
    ZRE: ROW(ZRE, 'Democratic Republic of the Congo', 2345.409, [(1963, 16.287), (1965, 17.183), (1967, 18.191), (1976, 23.325), (1989, 34.931), (1996, 44.995)]),
    DRC: ROW(DRC, 'Democratic Republic of the Congo', 2345.409, [(2002, 52.943), (2005, 57.865), (2018, 88.613), (2023, 104.063)]),
    RC1: ROW(RC1, 'Republic of the Congo', 342, [(1962, 1.112), (1964, 1.174), (1967, 1.278), (1969, 1.356)]),
    PRC: ROW(PRC, 'Republic of the Congo', 342, [(1976, 1.665), (1978, 1.747), (1990, 2.385)]),
    RC2: ROW(RC2, 'Republic of the Congo', 342, [(1992, 2.521), (1996, 2.817), (2001, 3.254), (2014, 4.945), (2023, 6.183)]),
    CFS: [(2344, 1885, 'published', ';'.join((W, FS)), PB, 'enwiki "Congo Free State": 2,344,000 km² allotted to the International Association at Berlin (1885)',
           '英文维基“刚果自由邦”：柏林会议划归国际协会之2344000平方公里（1885年）',
           20, 1885, 'estimate', ';'.join((W, FS)), DS, 'E. D. Morel\'s "20 million souls" (enwiki "Congo Free State"); no census before 1924', '莫雷尔所称“两千万人”（英文维基“刚果自由邦”）；1924年前无人口普查'),
          (2345.409, 1907, 'published', ';'.join((W, FS)), CE, 'enwiki infobox: 2,345,409 km² (with the Lado Enclave leased 1894–1910)', '英文维基信息框：2345409平方公里（含1894—1910年租借之拉多飞地）',
           9.13, 1907, 'estimate', ';'.join((W, FS)), DS, 'enwiki infobox: 9,130,000 in 1907; losses of 5 to 10 million in the period are estimated (Forbath, Hochschild, Vansina)',
           '英文维基信息框：1907年913万；估计此期间损失五百万至一千万（福巴斯、霍赫希尔德、范西纳）')],
    KAT: [(496.871, 1960, 'published', ';'.join((W, KT)), CE, 'enwiki "State of Katanga" infobox: 496,871 km², the province\'s area; the north was lost from late 1960',
           '英文维基“加丹加国”信息框：496871平方公里，为全省面积；北部自1960年末失去',
           1.7, 1960, 'estimate', ';'.join((W, KT)), PB, 'enwiki infobox: 1,700,000 (1960)', '英文维基信息框：170万（1960年）')]}
for pid_ in LEG:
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CE)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
for eid, pid_, role, mk in [('E04579', CFS, 'party', EN_), ('E04587', ZRE, 'party', ST_), ('E06983', CFS, 'party', ''), ('E06984', CFS, 'party', ''), ('E06987', CFS, 'party', '')]:
    d.link_event(eid, pid_, role, mk, source=SRC[pid_])
# The Congo Free State
ev('Proclamation of the Congo Free State', '刚果自由邦宣告成立', 'evt.independence', 1885, 1885, [(CFS, 'party', ST_), (BEL, 'party', '')],
   'After the powers recognised the International Association\'s sovereignty at Berlin and the Belgian chambers allowed a personal union (April 1885), Leopold II took the style of Sovereign (29 May) and the Independent State of the Congo was proclaimed at Banana and Vivi (1 July 1885).',
   '列强于柏林承认国际协会之主权、比利时两院准许共主邦联（1885年4月）后，利奥波德二世称君主（5月29日），刚果独立国于巴纳纳与维维宣告成立（1885年7月1日）。', FS_SRC)
ev('Congo Arab war', '刚果阿拉伯战争', 'evt.war', 1892, 1894, [(CFS, 'party', PH_)],
   'The Free State\'s Force Publique under Dhanis, with Ngongo Lutete\'s defection, defeated the Swahili-Arab traders of the Lualaba and Lake Tanganyika (Sefu, Rumaliza), taking Nyangwe and Kasongo (1893) and the east.',
   '达尼斯率领之自由邦公安军在恩贡戈·卢泰泰倒戈后击败卢阿拉巴与坦噶尼喀湖之斯瓦希里—阿拉伯商人（塞富、鲁马利扎），攻占尼扬圭与卡松戈（1893年）及东部。', FS_SRC)
ev('Battle of Rejaf', '雷贾夫之战', 'evt.battle', 1897, 1897, [(CFS, 'party', '')],
   'A Free State column under Chaltin defeated the Mahdists at Rejaf on the Nile (17 February 1897), securing the Lado Enclave leased from Britain.',
   '沙尔坦率领之自由邦纵队于尼罗河畔雷贾夫击败马赫迪派（1897年2月17日），确保自英国租借之拉多飞地。', FS_SRC)
# Congo-Léopoldville, Zaire and Katanga
ev('Katanga secession', '加丹加分离', 'evt.revolt', 1960, 1963, [(KAT, 'party', ST_), (ZRE, 'party', '')],
   'Tshombe proclaimed Katanga independent (11 July 1960) with Belgian officers and the Union Minière\'s money; the UN operations of 1961–1962 and Operation Grandslam (December 1962–January 1963) ended it at Kolwezi (14–21 January 1963).',
   '冲伯借比利时军官与上加丹加矿业联合公司资金宣布加丹加独立（1960年7月11日）；1961—1962年联合国行动与“大满贯”行动（1962年12月至1963年1月）于科卢韦齐终结之（1963年1月14—21日）。', KT_SRC)
ev('Assassination of Patrice Lumumba', '帕特里斯·卢蒙巴遇刺', 'evt.assassination', 1961, 1961, [(ZRE, 'affected', ''), (KAT, 'party', '')],
   'Deposed and arrested, Lumumba was flown to Élisabethville and shot by Katangese forces with Belgian officers present (17 January 1961).', '遭废黜被捕之卢蒙巴被押往伊丽莎白维尔，于比利时军官在场下为加丹加部队枪决（1961年1月17日）。', KT_SRC)
ev('Operation Grandslam', '“大满贯”行动', 'evt.war', 1962, 1963, [(KAT, 'affected', EN_), (ZRE, 'party', '')],
   'UN forces took Élisabethville (December 1962), Jadotville and Kolwezi, ending the Katangese secession (January 1963).', '联合国部队攻占伊丽莎白维尔（1962年12月）、雅多维尔与科卢韦齐，终结加丹加分离（1963年1月）。', KT_SRC)
ev('Luluabourg Constitution', '卢卢阿堡宪法', 'evt.constitution', 1964, 1964, [(ZRE, 'party', PH_)],
   'Approved by referendum (June–July 1964) and promulgated on 1 August 1964, the federal constitution renamed the state the Democratic Republic of the Congo; Tshombe led the transitional government.', '经公投通过（1964年6—7月）并于1964年8月1日颁布之联邦宪法改国号为刚果民主共和国；冲伯领导过渡政府。', SRCC[ZRE])
ev('Simba rebellion', '辛巴叛乱', 'evt.revolt', 1963, 1965, [(ZRE, 'affected', '')],
   'The Lumumbist rebellions of Mulele in Kwilu and of the Simbas in the east took Stanleyville (August 1964) and proclaimed a People\'s Republic of the Congo, broken by Tshombe\'s mercenaries and the Belgian–American Dragon Rouge operation (24 November 1964) (X1400).',
   '穆勒莱于奎卢与辛巴于东部之卢蒙巴派叛乱攻占斯坦利维尔（1964年8月）并宣布刚果人民共和国，为冲伯之雇佣军与比美“红龙”行动（1964年11月24日）击溃（X1400）。', RB_SRC)
ev('1965 Congolese coup d\'état', '1965年刚果政变', 'evt.coup', 1965, 1965, [(ZRE, 'party', PH_)],
   'After Kasa-Vubu dismissed Tshombe and parliament rejected Kimba, General Mobutu deposed Kasa-Vubu (24 November 1965) and the High Command took power.', '卡萨武布罢免冲伯、议会否决金巴之后，蒙博托将军废黜卡萨武布（1965年11月24日），最高司令部掌权。', SRC[ZRE])
ev('Founding of the Popular Movement of the Revolution', '人民革命运动成立', 'evt.reform', 1967, 1967, [(ZRE, 'party', PH_)],
   'Mobutu founded the MPR by the N\'Sele Manifesto (20 May 1967); the constitution of June 1967 followed, and a constitutional amendment made it the only legal party (December 1970).', '蒙博托以《恩塞莱宣言》创建人民革命运动（1967年5月20日）；随后为1967年6月宪法，1970年12月修宪使其成为唯一合法政党。', SRC[ZRE])
ev('Shaba I', '第一次沙巴战争', 'evt.invasion', 1977, 1977, [(ZRE, 'affected', PH_)],
   'Katangese exiles of the FNLC invaded Shaba from Angola (March 1977) and were driven back with Moroccan troops flown in by France.', '刚果民族解放阵线之加丹加流亡者自安哥拉入侵沙巴（1977年3月），在法国空运之摩洛哥部队协助下被击退。', SRC[ZRE])
ev('Shaba II', '第二次沙巴战争', 'evt.invasion', 1978, 1978, [(ZRE, 'affected', '')],
   'The FNLC took Kolwezi (May 1978); French Legion and Belgian paratroopers retook it.', '刚果民族解放阵线攻占科卢韦齐（1978年5月）；法国外籍军团与比利时伞兵收复之。', SRC[ZRE])
ev('End of the single party in Zaire', '扎伊尔一党制终结', 'evt.reform', 1990, 1990, [(ZRE, 'party', PH_)],
   'Mobutu announced the end of the MPR\'s monopoly and a transition to multiparty politics (24 April 1990).', '蒙博托宣布终结人民革命运动之垄断并向多党政治过渡（1990年4月24日）。', SRC[ZRE])
ev('Sovereign National Conference of Zaire', '扎伊尔主权全国会议', 'evt.congress', 1991, 1992, [(ZRE, 'party', '')],
   'The conference (August 1991–December 1992) declared itself sovereign, elected Tshisekedi prime minister (August 1992) and set up the High Council of the Republic, against Mobutu\'s resistance.', '会议（1991年8月至1992年12月）宣布自身拥有主权，选齐塞克迪为总理（1992年8月）并设共和国高级委员会，蒙博托抵制之。', SRC[ZRE])
ev('First Congo War', '第一次刚果战争', 'evt.war', 1996, 1997, [(ZRE, 'affected', EN_), (DRC, 'party', ST_)],
   'The AFDL of Laurent-Désiré Kabila, created and armed by Rwanda and Uganda after the refugee crisis in the Kivus, marched across Zaire (October 1996–May 1997) and took Kinshasa (17 May 1997).', '基伍难民危机后由卢旺达与乌干达建立并武装之洛朗-德西雷·卡比拉刚果解放民主力量联盟横贯扎伊尔（1996年10月至1997年5月），攻克金沙萨（1997年5月17日）。', SRC[DRC])
ev('Second Congo War', '第二次刚果战争', 'evt.war', 1998, 2003, [(DRC, 'party', '')],
   'Rwanda, Uganda and the RCD and MLC rebels against Kabila, defended by Angola, Zimbabwe and Namibia (August 1998–2003); the Lusaka ceasefire (1999), MONUC, the Sun City and Pretoria agreements and the transitional government of 30 June 2003 (X1401).',
   '卢旺达、乌干达与刚果民主联盟及刚果解放运动叛军对卡比拉，安哥拉、津巴布韦与纳米比亚助其防守（1998年8月至2003年）；卢萨卡停火（1999年），联合国刚果特派团，太阳城与比勒陀利亚协议及2003年6月30日过渡政府（X1401）。', RB_SRC)
ev('Assassination of Laurent-Désiré Kabila', '洛朗-德西雷·卡比拉遇刺', 'evt.assassination', 2001, 2001, [(DRC, 'affected', '')],
   'Kabila was shot by a bodyguard in Kinshasa (16 January 2001); his son Joseph succeeded him.', '卡比拉于金沙萨为保镖枪杀（2001年1月16日）；其子约瑟夫继任。', SRC[DRC])
ev('2005 Congolese constitutional referendum', '2005年刚果宪法公投', 'evt.election', 2005, 2005, [(DRC, 'party', '')],
   'The constitution of the Third Republic was approved on 18–19 December 2005 and promulgated on 18 February 2006.', '第三共和国宪法于2005年12月18—19日通过，2006年2月18日颁布。', SRCC[DRC])
ev('2018 Congolese general election', '2018年刚果大选', 'evt.election', 2018, 2018, [(DRC, 'party', '')],
   'The long-delayed election of 30 December 2018 declared Félix Tshisekedi president over Martin Fayulu, whose supporters and the Catholic observers disputed the count; the first peaceful transfer of power (24 January 2019).', '久延之2018年12月30日选举宣布费利克斯·齐塞克迪胜过马丁·法尤卢当选，后者支持者与天主教观察员质疑计票；首次和平移交权力（2019年1月24日）。', SRC[DRC])
ev('M23 offensive (2025)', '2025年M23攻势', 'evt.invasion', 2025, 2025, [(DRC, 'affected', '')],
   'The M23 and the AFC, with Rwandan troops, took Goma (27 January 2025) and Bukavu (16 February 2025) and set up rival provincial governments in the Kivus (X1401).', 'M23与刚果河联盟在卢旺达部队协助下攻占戈马（2025年1月27日）与布卡武（2025年2月16日），于基伍设立对立省政府（X1401）。', RB_SRC)
# Brazzaville
ev('Independence of the Republic of the Congo', '刚果共和国独立', 'evt.independence', 1960, 1960, [(RC1, 'party', ST_), (FRA5, 'party', '')],
   'The Republic of the Congo, autonomous in the French Community from 28 November 1958, became independent on 15 August 1960 under Fulbert Youlou.', '1958年11月28日起于法兰西共同体内自治之刚果共和国于1960年8月15日在富尔贝·尤卢领导下独立。', SRC[RC1])
ev('Trois Glorieuses', '光荣三日', 'evt.revolution', 1963, 1963, [(RC1, 'party', PH_)],
   'A general strike and demonstrations in Brazzaville (13–15 August 1963) forced Youlou to resign; the army handed power to Massamba-Débat.', '布拉柴维尔总罢工与示威（1963年8月13—15日）迫使尤卢辞职；军队交权于马桑巴-代巴。', SRC[RC1])
ev('Founding of the National Movement of the Revolution', '全国革命运动成立', 'evt.reform', 1964, 1964, [(RC1, 'party', PH_)],
   'The MNR was founded as the single party of scientific socialism (2 July 1964).', '全国革命运动作为科学社会主义之唯一政党成立（1964年7月2日）。', SRC[RC1])
ev('1968 Congolese coup d\'état', '1968年刚果政变', 'evt.coup', 1968, 1968, [(RC1, 'party', PH_)],
   'Paratroopers freed Captain Ngouabi (31 July 1968); the National Council of the Revolution took power and Massamba-Débat was removed (4 September 1968).', '伞兵解救恩古瓦比上尉（1968年7月31日）；全国革命委员会掌权，马桑巴-代巴被撤（1968年9月4日）。', SRC[RC1])
ev('Proclamation of the People\'s Republic of the Congo', '刚果人民共和国宣告成立', 'evt.constitution', 1969, 1969, [(RC1, 'affected', EN_), (PRC, 'party', ST_)],
   'On 31 December 1969 Ngouabi founded the Congolese Party of Labour and proclaimed the People\'s Republic; the constitution of January 1970 followed.', '1969年12月31日恩古瓦比创建刚果劳动党并宣布人民共和国；随后为1970年1月宪法。', SRC[PRC])
ev('Assassination of Marien Ngouabi', '马里安·恩古瓦比遇刺', 'evt.assassination', 1977, 1977, [(PRC, 'affected', PH_)],
   'Ngouabi was killed in Brazzaville (18 March 1977); the Military Committee of the PCT took power and executed Massamba-Débat.', '恩古瓦比于布拉柴维尔遇害（1977年3月18日）；劳动党军事委员会掌权并处决马桑巴-代巴。', SRC[PRC])
ev('Removal of Yhombi-Opango', '永比-奥潘戈被撤', 'evt.coup', 1979, 1979, [(PRC, 'party', PH_)],
   'The PCT Central Committee dissolved the Military Committee and removed Yhombi-Opango (5 February 1979); Sassou Nguesso became party president and head of state.', '劳动党中央委员会解散军事委员会、撤换永比-奥潘戈（1979年2月5日）；萨苏-恩格索任党主席与国家元首。', SRC[PRC])
ev('National Conference of the Congo', '刚果全国会议', 'evt.congress', 1991, 1991, [(PRC, 'affected', EN_), (RC2, 'party', ST_)],
   'The Sovereign National Conference (25 February–10 June 1991) abolished the party-state\'s constitution, restored the Republic of the Congo and chose André Milongo as prime minister.', '主权全国会议（1991年2月25日至6月10日）废除党国宪法，恢复刚果共和国并选安德烈·米隆戈为总理。', SRC[RC2])
ev('1992 Republic of the Congo presidential election', '1992年刚果共和国总统选举', 'evt.election', 1992, 1992, [(RC2, 'party', PH_)],
   'Pascal Lissouba defeated Bernard Kolélas in the run-off of 16 August 1992, Sassou Nguesso eliminated in the first round.', '帕斯卡尔·利苏巴于1992年8月16日第二轮击败贝尔纳·科莱拉斯，萨苏-恩格索首轮出局。', SRC[RC2])
ev('Republic of the Congo Civil War (1997–1999)', '刚果共和国内战（1997—1999年）', 'evt.civil_war', 1997, 1999, [(RC2, 'party', PH_)],
   'Lissouba\'s attack on Sassou Nguesso\'s residence (June 1997) began a war won by the Cobras with Angolan troops (October 1997); the Ninja and Cocoye militias fought on in the Pool and the south until the ceasefires of 1999.', '利苏巴进攻萨苏-恩格索官邸（1997年6月）引发战争，“眼镜蛇”借安哥拉部队获胜（1997年10月）；“忍者”与“椰子兵”民兵于普尔与南部续战至1999年停火。', SRC[RC2])
ev('2002 Republic of the Congo constitutional referendum', '2002年刚果共和国宪法公投', 'evt.election', 2002, 2002, [(RC2, 'party', PH_)],
   'The presidential constitution was approved on 20 January 2002, abolishing the office of prime minister.', '总统制宪法于2002年1月20日通过，废除总理一职。', SRC[RC2])
ev('2015 Republic of the Congo constitutional referendum', '2015年刚果共和国宪法公投', 'evt.election', 2015, 2015, [(RC2, 'party', PH_)],
   'The constitution lifting the age and term limits and restoring a prime minister was approved on 25 October 2015 and promulgated on 6 November.', '取消年龄与任期限制并恢复总理一职之宪法于2015年10月25日通过，11月6日颁布。', SRCC[RC2])
ev('2026 Republic of the Congo presidential election', '2026年刚果共和国总统选举', 'evt.election', 2026, 2026, [(RC2, 'party', '')],
   'Sassou Nguesso was re-elected with 94.9% (12 and 15 March 2026) and sworn in on 16 April 2026.', '萨苏-恩格索以94.9%得票连任（2026年3月12与15日），2026年4月16日就职。', SRCN[RC2])

# ------------------------------------------------------------------ 9. records (exclusions.csv): C044, C045, C051 tested (D2 a, D3 a)
X_NEW = []
def X(**kw):
    X_NEW.append(d.add_exclusion(**kw))
X(name_en='South Kasai (1960–1962)', name_zh='南开赛（1960—1962年）', start=1960, end=1962, start_precision='', end_precision='', region_id='reg.central_africa',
  outcome='i3', related_polity_id=ZRE, source=KT_SRC,
  reason_en='S314 C044 tested (S320 D2 a). Albert Kalonji proclaimed the "Mining State" of South Kasai (9 August 1960), then an Autonomous State (1 September '
  '1960), a Federated State (8 April 1961) and a Federated Kingdom with himself as mulopwe (April–June 1961), with a provisional constitution, a constabulary '
  'of about 3,000 and its own stamps, at Bakwanga. It never declared independence from the Republic of the Congo or rejected its sovereignty (enwiki), its '
  'leaders sat in the Congolese parliament, and from 1961 Congolese and UN troops moved through it without conflict: an autonomous member state in dual '
  'power beside the Congolese state (the v1.57 note), not a proclaimed state of its own (I3). The central government reconquered it on 30 December 1961 '
  '(about 16 months) and made it a province (August–October 1962). Under b it would be a polity 1960–1961.',
  reason_zh='S314 C044已检验（S320 D2 a）。阿尔贝·卡隆吉宣布南开赛“矿业国”（1960年8月9日），继为自治国（1960年9月1日）、联邦成员国（1961年4月8日）及以其本人为“穆洛普韦”之联邦王国'
  '（1961年4—6月），有临时宪法、约三千人之警队与自身邮票，驻巴夸恩加。其从未宣布脱离刚果共和国独立或否认其主权（英文维基），其领袖于刚果议会任职，1961年起刚果与联合国部队通行其境'
  '而无冲突：为与刚果国家并存之双重权力下自治成员邦（v1.57注），非自行宣布之国家（I3）。中央政府于1961年12月30日收复之（约16个月），并设为省（1962年8—10月）。依b则为1960—1961年之政体。')
X(name_en='Free Republic of the Congo (1960–1962) and the People\'s Republic of the Congo at Stanleyville (1964–1965)', name_zh='刚果自由共和国（1960—1962年）与斯坦利维尔之刚果人民共和国（1964—1965年）',
  start=1960, end=1965, start_precision='', end_precision='', region_id='reg.central_africa', outcome='i3', related_polity_id=ZRE, source=RB_SRC,
  reason_en='S314 C045 tested (S320). Gizenga\'s government at Stanleyville (13 December 1960–August 1961) claimed to be the legal successor of Lumumba\'s '
  'government of the Republic of the Congo and kept its name and order: under the S217 R3 a note it is part of P01163, recorded as a rival_claimant row; '
  'he rejoined Adoula\'s government (August 1961) and was arrested (January 1962). The Simba rebels proclaimed a People\'s Republic of the Congo after taking '
  'Stanleyville (4 August 1964; proclaimed 7 September) under Gbenye, a new state order, but held their capital under four months (Dragon Rouge, 24 November '
  '1964) and then only shifting guerrilla zones in exile to December 1965: under I3\'s year (the v1.57 note).',
  reason_zh='S314 C045已检验（S320）。基赞加之斯坦利维尔政府（1960年12月13日至1961年8月）自称卢蒙巴之刚果共和国政府之合法继承者，保留其国名与体制：依S217 R3 a注属P01163，'
  '以对立者行记录；其于1961年8月重入阿杜拉政府，1962年1月被捕。辛巴叛军攻占斯坦利维尔（1964年8月4日）后于格贝尼耶领导下宣布刚果人民共和国（9月7日），属新国家体制，然据其首都不足四个月'
  '（“红龙”行动，1964年11月24日），其后至1965年12月仅于流亡中据有变动之游击区：未及I3之一年（v1.57注）。')
X(name_en='Rebel governments of the Second Congo War (1998–2003) and the M23, the Congo River Alliance and the FRN (2012–2013, from 2022)', name_zh='第二次刚果战争之叛军政府（1998—2003年）与M23、刚果河联盟及国家重建阵线（2012—2013年、2022年起）',
  start=1998, end='', start_precision='', end_precision='', region_id='reg.central_africa', outcome='i3', related_polity_id=DRC, source=RB_SRC + ';' + NW,
  reason_en='S314 C051 tested (S320 D3 a, web search November 2026). The RCD (Goma, 1998), its factions RCD-Goma, RCD-K-ML and RCD-N, and Bemba\'s MLC '
  '(Gbadolite) ran provincial administrations with Rwandan and Ugandan troops until the transitional government of 2003, as movements that proclaimed no state '
  '(S151 R6 a). The M23 held Goma for ten days (2012) and, with the Congo River Alliance, has held about 34,000 km² of the Kivus with Goma (January 2025) and '
  'Bukavu (February 2025), appointing rival governors, taxing minerals and planning courts, while seeking "an autonomous region in the DRC"; on 12 October '
  '2026 the AFC joined Joseph Kabila\'s Front for the Refoundation of the Nation, which claims to act under art. 64 of the existing constitution against '
  '"tyranny" and so keeps the state\'s name and order (S217 R3 a). No proclaimed state: `i3`, re-checked with the insurgent polities at the Stage 3 close '
  '(under b the M23/AFC/FRN holdings are deferred there).',
  reason_zh='S314 C051已检验（S320 D3 a，2026年11月网络检索）。刚果民主联盟（戈马，1998年）及其派系（戈马派、基桑加尼—解放运动派、国民派）与本巴之刚果解放运动（巴多利特）在卢旺达与乌干达部队支持下'
  '经营省级行政，至2003年过渡政府，均为未宣布建国之运动（S151 R6 a）。M23曾据戈马十日（2012年），并与刚果河联盟自2025年1月据戈马、2月据布卡武，占基伍约三万四千平方公里，任命对立省长、'
  '征收矿产税并筹设法院，所求为“刚果民主共和国内之自治区”；2026年10月12日刚果河联盟并入约瑟夫·卡比拉之国家重建阵线，该阵线自称依现行宪法第64条反抗“暴政”，故保留国家之名与体制'
  '（S217 R3 a）。未宣布建国：`i3`，于第三阶段收尾时随叛乱政体复核（依b则将其据地延至该时决定）。')

# ------------------------------------------------------------------ 10. administrations (W10): the Belgian Congo, Middle Congo
FRS = lambda a, b: ';'.join(p for p, (s, e) in FR.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, nen, nzh, q in [
        ('Belgian Congo (1908–1960)', '比属刚果（1908—1960年）', 'colony', 1908, 1960, BEL, 'COD',
         'The colony of the Kingdom of Belgium from the annexation of the Congo Free State (15 November 1908) under the Colonial Charter, governed by a '
         'governor-general at Boma and from 1929 at Léopoldville under the Belgian ministry of colonies, with the Katanga under the Comité Spécial to 1910; loyal '
         'to the government in London (1940–1944); until independence (30 June 1960) (S314 X1373).',
         '依《殖民宪章》自兼并刚果自由邦（1908年11月15日）起为比利时王国之殖民地，由驻博马（1929年起驻利奥波德维尔）之总督在比利时殖民部之下治理，加丹加至1910年归特别委员会；'
         '1940—1944年效忠伦敦政府；至独立（1960年6月30日）止（S314 X1373）。', 'Q213510'),
        ('Middle Congo (1910–1960)', '中刚果（1910—1960年）', 'colony', 1910, 1960, FRS(1910, 1960), 'COG',
         'The colony of Middle Congo (separate from 29 December 1903) within French Equatorial Africa from 15 January 1910, with Brazzaville the federal '
         'capital, rallied to Free France (28 August 1940), an overseas territory (1946) and the autonomous Republic of the Congo (28 November 1958), until '
         'independence (15 August 1960). French Congo before 1910 is A0732; the federation is recorded in B7.',
         '中刚果殖民地（1903年12月29日起单独设立），1910年1月15日起属法属赤道非洲，布拉柴维尔为联邦首府，1940年8月28日归附自由法国，1946年为海外领地，1958年11月28日为自治之刚果共和国，'
         '至独立（1960年8月15日）止。1910年前之法属刚果见A0732；联邦于B7记录。', '')]:
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, name_zh=nz, end=e_, start_precision='',
                                    certainty=CE, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-29)
for pid_, name, rel_, q, nen, nzh in [
        (ZRE, 'Democratic Republic of the Congo', 'part', 'Q974', 'Snapshots 1960–1972 (2,308) cover the first years of P01163; the A7 screen matched this layer to P01161 by mistake (S314 C048)',
         '快照1960—1972年（2308）涵盖P01163之前期；A7筛查误配至P01161（S314 C048）'),
        (ZRE, 'Zaire', 'same', 'Q6500954', 'Snapshots 1973–1995 (2,307.4); the polity runs 1960–1997 (date_check); the A7 screen matched the Brazzaville layer to P01163 by mistake',
         '快照1973—1995年（2307.4）；本政体为1960—1997年（date_check）；A7筛查误将布拉柴维尔图层配至P01163'),
        (DRC, 'Democratic Republic of the Congo', 'same', 'Q974', 'Snapshots 1996–2024 (2,308); the polity starts in 1997 (date_check); the layer also covers 1960–1972 (P01163)',
         '快照1996—2024年（2308）；本政体始于1997年（date_check）；该图层亦涵盖1960—1972年（P01163）'),
        (RC1, 'Republic of the Congo', 'part', 'Q971', 'One layer 1961–2024 (345.7) for the three Brazzaville polities; the data starts in 1960 (date_check)', '1961—2024年单一图层（345.7）涵盖三个布拉柴维尔政体；本数据始于1960年（date_check）'),
        (PRC, 'Republic of the Congo', 'part', 'Q971', 'Part of the layer 1961–2024 (345.7)', '属1961—2024年图层（345.7）之一部'),
        (RC2, 'Republic of the Congo', 'same', 'Q971', 'The layer 1961–2024 (345.7), which also covers 1960–1991 (P01161, P01225)', '1961—2024年图层（345.7），亦涵盖1960—1991年（P01161、P01225）'),
        (CFS, 'Belgian Congo', 'part', 'Q213510', 'Snapshots 1890–1907 of the layer "Belgian Congo" (1,824.5 → 2,308) are the Free State; from 1908 the colony counts to Belgium (P00974)',
         '“比属刚果”图层1890—1907年快照（1824.5→2308）为自由邦；1908年起殖民地计入比利时（P00974）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11b. flags (§7c): the national flags, adopted by law or proclamation
FLG = [
    (CFS, 1885, 1908, 'Flag of the Congo Free State.svg', 'Flag of the Congo Free State', '刚果自由邦旗', 'Blue with a gold five-pointed star, the flag of the International Association recognised in 1884–1885 (enwiki "Flag of the Democratic Republic of the Congo"; WorldStatesmen).',
     '蓝底金色五角星，1884—1885年获承认之国际协会旗帜（英文维基《刚果民主共和国国旗》；WorldStatesmen）。'),
    (KAT, 1960, 1963, 'Flag of Katanga.svg', 'Flag of Katanga', '加丹加国旗', 'Red and white with a green stripe and three copper crosses, adopted at the secession (enwiki infobox).', '红白两色饰绿色斜条与三枚铜十字，分离时采用（英文维基信息框）。'),
    (ZRE, 1960, 1963, 'Flag of the Republic of the Congo (Léopoldville) (1960–1963).svg', 'Flag of the Republic of the Congo', '刚果共和国国旗', 'The Free State\'s blue with a large yellow star and six small stars for the provinces (1 July 1960–1 July 1963, WorldStatesmen).',
     '自由邦之蓝底，饰一大黄星与代表六省之六小星（1960年7月1日至1963年7月1日，WorldStatesmen）。'),
    (ZRE, 1963, 1966, 'Flag of the Republic of the Congo (Léopoldville) (1963–1966).svg', 'Flag of the Republic of the Congo', '刚果共和国国旗', 'Blue with a red diagonal stripe edged in yellow and a yellow star (1 July 1963–1 December 1966).', '蓝底饰黄边红色斜条与黄星（1963年7月1日至1966年12月1日）。'),
    (ZRE, 1966, 1971, 'Flag of the Democratic Republic of the Congo (1966–1971).svg', 'Flag of the Democratic Republic of the Congo', '刚果民主共和国国旗', 'The same design in a lighter blue (1 December 1966–21 November 1971).', '同式而蓝色较浅（1966年12月1日至1971年11月21日）。'),
    (ZRE, 1971, 1997, 'Flag of Zaire (1971–1997).svg', 'Flag of Zaire', '扎伊尔国旗', 'Green with a yellow disc and a hand holding a flaming torch (21 November 1971–17 May 1997).', '绿底黄圆中饰手执火炬（1971年11月21日至1997年5月17日）。'),
    (DRC, 1997, 2006, 'Flag of the Democratic Republic of the Congo (1997–2006).svg', 'Flag of the Democratic Republic of the Congo', '刚果民主共和国国旗', 'The flag of 1960 restored by Kabila (17 May 1997–18 February 2006).', '卡比拉恢复之1960年国旗（1997年5月17日至2006年2月18日）。'),
    (DRC, 2006, '', 'Flag of the Democratic Republic of the Congo.svg', 'Flag of the Democratic Republic of the Congo', '刚果民主共和国国旗', 'Sky blue with a red diagonal edged in yellow and a yellow star, adopted with the constitution (18 February 2006).', '天蓝底饰黄边红色斜条与黄星，随宪法采用（2006年2月18日）。'),
    (RC1, 1960, 1969, 'Flag of the Republic of the Congo.svg', 'Flag of the Republic of the Congo', '刚果共和国国旗', 'Green and red divided by a yellow diagonal band, adopted on 15 September 1959 (enwiki "Flag of the Republic of the Congo").', '黄色斜带分隔绿红两色，1959年9月15日采用（英文维基《刚果共和国国旗》）。'),
    (PRC, 1969, 1991, 'Flag of the People\'s Republic of the Congo.svg', 'Flag of the People\'s Republic of the Congo', '刚果人民共和国国旗', 'Red with the state emblem in the canton (31 December 1969–10 June 1991).', '红底，左上角饰国徽（1969年12月31日至1991年6月10日）。'),
    (RC2, 1991, '', 'Flag of the Republic of the Congo.svg', 'Flag of the Republic of the Congo', '刚果共和国国旗', 'The flag of 1959, restored on 10 June 1991.', '1959年之国旗，1991年6月10日恢复。')]
for pid_, s_, e_, fn, nen_, nzh_, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official', source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=CE, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S308–S311 and the colonial-era states of G13.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
OIL = g('C', 'An oil economy dependent on rents.', '依赖石油租金之经济。')
CUL = g('B', 'Congolese rumba and soukous, heard across Africa.', '刚果伦巴与苏库斯音乐，传遍非洲。')
RT = {
  ZRE: [CC(g('D', 'Collapse after independence and secession of the copper province.', '独立后崩溃，铜矿省分离。'), g('D', 'A mutinous army that lost two provinces.', '哗变之军队，失去两省。'),
           CUL, OR, g('D', 'State collapse, secessions and rival governments.', '国家崩溃、分离与对立政府。'), g('D', 'Massacres in Kasai and flight of officials.', '开赛屠杀与官员出逃。')),
        CC(g('D', 'War-damaged economy.', '受战争破坏之经济。'), g('D', 'Relied on mercenaries against the Simbas.', '依靠雇佣军对抗辛巴。'), CUL, OR,
           g('D', 'A transitional government in crisis.', '陷入危机之过渡政府。'), g('D', 'Rebellion and hostage killings.', '叛乱与人质遇害。')),
        CC(g('C', 'Nationalisation of the copper mines.', '铜矿国有化。'), g('C', 'Mutinies put down with Western help.', '借西方之助平定兵变。'), CUL, OR, JUN, OR),
        CC(g('C', 'Copper boom, then Zairianisation and the price crash.', '铜业繁荣，继以扎伊尔化与价格崩落。'), g('C', 'A large army reliant on foreign advisers.', '依赖外国顾问之庞大军队。'),
           g('B', 'Authenticité and Franco\'s OK Jazz.', '本真化运动与佛朗哥之OK爵士乐团。'), OR, g('D', 'Personal one-party rule.', '一党个人统治。'), g('D', 'Repression and a personality cult.', '镇压与个人崇拜。')),
        CC(g('D', 'Kleptocracy, hyperinflation and debt.', '盗贼统治、恶性通胀与债务。'), g('D', 'Needed French and Moroccan troops in Shaba.', '沙巴须法国与摩洛哥援军。'), CUL, OR,
           g('D', 'Kleptocratic one-party rule.', '盗贼式一党统治。'), g('D', 'Collapsing services and poverty.', '公共服务崩溃与贫困。')),
        CC(g('D', 'Hyperinflation and looting by the army.', '恶性通胀与军队劫掠。'), g('D', 'An army that looted its own capital.', '洗劫本国首都之军队。'), CUL, OR,
           g('D', 'Dual institutions and stalled transition.', '双重机构与停滞之过渡。'), g('D', 'State collapse and refugee crisis.', '国家崩溃与难民危机。'))],
  DRC: [CC(g('D', 'War economy and plunder of minerals.', '战争经济与矿产掠夺。'), g('D', 'Survived only with Angolan and Zimbabwean armies.', '仅赖安哥拉与津巴布韦军队得存。'), CUL, OR,
           g('D', 'Rule by decree over a divided country.', '对分裂国家以法令统治。'), g('D', 'Millions dead from war and disease.', '战争与疾病致数百万人死亡。')),
        CC(g('D', 'Recovery under donors.', '援助下之复苏。'), g('D', 'Integrating rival armies; Ituri unrest.', '整编对立军队；伊图里动荡。'), CUL, OR,
           g('D', 'A power-sharing transition.', '分权之过渡。'), g('D', 'Humanitarian emergency in the east.', '东部人道紧急状况。')),
        CC(g('C', 'Mining boom in copper and cobalt.', '铜钴采矿繁荣。'), g('D', 'Could not defeat the M23 without the UN.', '无联合国不能击败M23。'), CUL, OR,
           g('D', 'Disputed elections and a delayed vote.', '有争议之选举与延宕之投票。'), g('D', 'Mass poverty and conflict in the east.', '大规模贫困与东部冲突。')),
        CC(g('C', 'Cobalt boom for the battery industry.', '电池工业带动之钴业繁荣。'), g('D', 'Lost Goma and Bukavu to the M23.', '戈马与布卡武失于M23。'), CUL, OR,
           g('D', 'Weak institutions and a third-term push.', '制度薄弱与谋求第三任期。'), g('D', 'Displacement and hunger in the east.', '东部流离失所与饥饿。'))],
  RC1: [CC(g('C', 'Timber and transit trade.', '木材与转口贸易。'), g('D', 'A tiny army.', '微小军队。'), OR, OR, g('C', 'An elected government turning authoritarian.', '转向威权之民选政府。'), OR),
        CC(OR, OR, OR, OR, g('D', 'A provisional government after a revolt.', '起义后之临时政府。'), OR),
        CC(OR, g('D', 'Militias rivalled the army.', '民兵与军队相抗。'), OR, OR, g('D', 'A single-party state with a youth militia.', '设青年民兵之一党制国家。'), g('D', 'Political killings.', '政治谋杀。')),
        CC(OR, OR, OR, OR, JUN, OR)],
  PRC: [CC(OIL, OR, OR, OR, g('D', 'A Marxist party-state ruled by officers.', '军官主导之马克思主义党国。'), g('C', 'Free schooling widened literacy.', '免费教育扩大识字。')),
        CC(OIL, OR, OR, OR, JUN, g('D', 'Executions after Ngouabi\'s murder.', '恩古瓦比遇害后之处决。')),
        CC(g('C', 'Oil boom, then debt.', '石油繁荣，继而负债。'), OR, g('C', 'Lopes and the Brazzaville writers.', '洛佩斯与布拉柴维尔作家群。'), OR, g('D', 'One-party rule.', '一党统治。'), g('C', 'High literacy for the region.', '识字率居地区前列。'))],
  RC2: [CC(g('D', 'Bankrupt state under adjustment.', '结构调整下之破产国家。'), OR, OR, OR, g('B', 'A national conference and peaceful transition.', '全国会议与和平过渡。'), OR),
        CC(g('D', 'Debt and falling oil prices.', '债务与油价下跌。'), g('D', 'Militias fought the state.', '民兵与国家交战。'), OR, OR, g('D', 'Elected rule wrecked by militia war.', '民选统治毁于民兵战争。'), g('D', 'Civil war in Brazzaville.', '布拉柴维尔内战。')),
        CC(g('D', 'War damage and arrears.', '战争破坏与欠款。'), g('C', 'Won with Angolan help.', '借安哥拉之助获胜。'), OR, OR, g('D', 'Rule after a victory in civil war.', '内战获胜后之统治。'), g('D', 'War and displacement in the Pool.', '普尔之战争与流离。')),
        CC(OIL, OR, OR, OR, g('D', 'Dominant-party rule.', '一党独大之统治。'), g('C', 'Recovery after the wars.', '战后恢复。')),
        CC(g('D', 'Hidden debt and recession.', '隐性债务与衰退。'), OR, OR, OR, g('D', 'Term limits removed.', '取消任期限制。'), OR)],
  CFS: [CC(g('D', 'Ivory and a few river stations.', '象牙与少数河站。'), g('C', 'The Force Publique built up by conquest.', '借征服扩建公安军。'), OR, g('C', 'Steamers on the river; railway begun.', '河上轮船；铁路开工。'),
           g('D', 'A king\'s private state run from Brussels.', '自布鲁塞尔经营之国王私产。'), g('D', 'Forced porterage and slave raids.', '强迫搬运与掠奴。')),
        CC(g('C', 'Rubber boom built on forced labour.', '建于强迫劳动之橡胶繁荣。'), g('B', 'Defeated the Swahili-Arabs and reached the Nile.', '击败斯瓦希里—阿拉伯人，抵达尼罗河。'), OR,
           g('C', 'The Matadi–Léopoldville railway (1898).', '马塔迪—利奥波德维尔铁路（1898年）。'), g('D', 'Terror by quotas and hostages.', '以配额与人质推行恐怖。'), g('D', 'Mass deaths from violence and famine.', '暴力与饥荒致大规模死亡。'))],
  KAT: [CC(g('B', 'Union Minière kept the copper flowing.', '矿业联合公司维持铜产。'), g('C', 'A gendarmerie with mercenaries.', '雇佣兵参与之宪兵。'), OR, OR,
           g('D', 'A secessionist regime backed by Belgium.', '比利时支持之分离政权。'), g('D', 'War against the Baluba.', '对巴卢巴人之战。'))]}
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

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))
BAD_ZH = [(r['ruler_id'], r['note_zh']) for r in d.t['rulers'] if r['polity_id'] in ALL and re.search(r'[A-Za-z]{4,}', re.sub(r'WorldStatesmen|enwiki|Cliopatria|AH', '', r['note_zh']))]
assert not BAD_ZH, BAD_ZH
d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('new polities', NEW, '| union', UN_, '| events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
