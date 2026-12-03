"""S311 — S3-G13-B11b: the eastern Guinea coast — the Togolese Republic (P01178), the Republic of Dahomey (P01165), the People's Republic
of Benin (P01251), the Republic of Benin (P01298), the Federation of Nigeria as a Commonwealth realm (P01160) and the Federal Republic of
Nigeria (P01195); Biafra added (S297 C078); Boko Haram's proclaimed caliphate and ISWAP tested (S297 C083); administrations (W10) of German
and French Togoland, French Dahomey, the Portuguese fort at Ouidah, Lagos, the Niger Coast Protectorate, the Royal Niger Company, Northern
and Southern Nigeria and the Colony and Protectorate of Nigeria. Second part of B11 as split by Xuhui (2026-11-29). Standards v1.60.
Every ruler row checked against English Wikipedia ("List of heads of state of Togo" [President of Togo], "Prime Minister of Togo", "List of
heads of state of Benin" [List of presidents of Benin], "Prime Minister of Benin" [List of prime ministers of Benin], "List of heads of state
of Nigeria" [List of presidents of Nigeria], "Prime Minister of Nigeria", "Governor-General of Nigeria", "List of presidents of Biafra";
read in the built-in browser through the API, 2026-11-29) and against WorldStatesmen ("Togo", "Benin", "Nigeria" with Biafra; built-in
browser). Office changes after June 2026 checked by web search (Wadagni president of Benin from 24 May 2026; Savi de Tové, Gnassingbé and
Tinubu in office in November 2026).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-29), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-29 (S311). Report notes/sessions/2026-11-29-S311-G13-B11b.md. Template: changes/S310_G13_B11a.py, S309_G13_B10b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Togo's semi-presidential subtype, 1991–2025 (S309 D1 test): 'a' president-parliamentary (art. 66 of the constitution of 1992 as
     revised: "The President of the Republic appoints the Prime Minister. He terminates his functions"): the president only (A.3), no
     prime-minister rows | 'b' premier-presidential: the 13 prime ministers from Koffigoh (1991) to Tomegah Dogbé (2025) added as
     head-of-government rows.
  D2 Boko Haram's caliphate and ISWAP (S297 C083): 'a' one record X1361 `i3`: the caliphate proclaimed at Gwoza (24 August 2014) held its
     territory about seven months (lost by March 2015: under the year of I3); ISWAP (from 2015/2016) proclaims no state of its own, is a
     province of the Islamic State (P01998, whose note counts its provinces as affiliates), and its mainland holdings are guerrilla zones
     beside army garrisons (the v1.57 note) | 'b' ISWAP `defer` to the Stage 3 close (its Lake Chad islands, with dawawin, courts and taxes
     since about 2018, tested there with the re-check of insurgent polities, v1.57).
  D3 The one-party periods of the first republics: 'a' phases of their own where a single party was the only legal party (Togo: the CUT
     after the dissolution of the opposition, January 1962–1963; Dahomey: the PDU after the ban on the UDD, April 1961–1963, and the PDD,
     1964–1965; WorldStatesmen, enwiki "Sylvanus Olympio", "History of Togo", "Hubert Maga") | 'b' presidential republics throughout the
     civilian governments of 1960–1965 (−3 phases).
Run from the repo root:  python changes/S311_G13_B11b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S311')
DATE = '2026-11-29'
W, CLIO = 'enwiki', 'cliopatria'
TGO, DAH, PRB, BEN, NGF, NGA = 'P01178', 'P01165', 'P01251', 'P01298', 'P01160', 'P01195'
LEG = [TGO, DAH, PRB, BEN, NGF, NGA]
GBR, GER, POR, PORR, FRA5, ISL = 'P00859', 'P01035', 'P00528', 'P01059', 'P01157', 'P01998'
FR = {'P00949': (1814, 1830), 'P00972': (1830, 1848), 'P01001': (1848, 1852), 'P01008': (1852, 1870), 'P01033': (1870, 1940),
      'P02099': (1940, 1942), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
TAG = ('S3-G13-B11b (S311): ', 'S3-G13-B11b（S311）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, EX = 'circa', 'exact'

# ------------------------------------------------------------------ sources (2026-11-29)
S = dict(
    TG=('enwiki_togo_g13b11b', 'English Wikipedia, "List of heads of state of Togo" (President of Togo), "Prime Minister of Togo", "Togo", '
        '"History of Togo", "Sylvanus Olympio", "Nicolas Grunitzky", "Demographics of Togo", "1963 Togolese coup d\'état", "1967 Togolese coup '
        'd\'état", "2005 Togolese presidential election", "Constitution of Togo", "Flag of Togo" (read through the API in the built-in browser, S311)',
        'https://en.wikipedia.org/wiki/President_of_Togo',
        'Olympio 27 April 1960–13 January 1963 (prime minister to 12 April 1961); Bodjollé 2 days; Grunitzky 16 January 1963–13 January 1967; '
        'Dadjo 16 January–14 April 1967; Eyadéma 14 April 1967–5 February 2005 (military to 1969, RPT); Faure Gnassingbé 5–25 February 2005, '
        'Bonfoh Abass 25 February–4 May 2005, Gnassingbé 4 May 2005–3 May 2025; Savi de Tové from 3 May 2025; prime ministers 1991–2025 '
        '(Koffigoh … Tomegah Dogbé); President of the Council of Ministers Gnassingbé from 3 May 2025. Olympio dissolved the opposition '
        'parties in January 1962; parties banned after the coup of 1967; the RPT the single party from 1969; the National Conference of 1991. '
        'UN population estimates 1.651 million (1960) … 9.196 (2023).'),
    WTG=('worldstatesmen_togo_g13b11b', 'WorldStatesmen, "Togo" (B. Cahoon; Togo.html, read in the built-in browser, S311)',
         'https://www.worldstatesmen.org/Togo.html',
         'Independent list: Olympio 27 April 1960–13 January 1963 (prime minister, head of state to 27 April 1961); Bodjollé (Military '
         'Insurrectionary Committee) 13–15 January 1963; Grunitzky 15 January 1963–14 January 1967 (provisional government to 10 May 1963); '
         'Dadjo (National Reconciliation Committee) 14 January–14 April 1967; Eyadéma to 5 February 2005; Faure Gnassingbé 6–25 February 2005 '
         '(acting from 21 February); Abass Bonfoh (acting) to 4 May 2005; Gnassingbé to 3 May 2025; Savi de Tové from 3 May 2025. CUT the only '
         'legal party 1962–1963, RPT 1969–19 April 1991. German protectorate 5 July 1884; Anglo-French occupation 26–27 August 1914; partition '
         '27 December 1916; mandates 20 July 1922; trust territory 13 December 1946; autonomous republic 29 August 1956; independence 27 April '
         '1960. Ethnic groups: Adja-Ewe/Mina 42.4%, Kabye/Tem 25.9% (2013/14); religions: Christian 49.2%, Muslim 18.6%, traditional 17% (2022).'),
    BN=('enwiki_benin_g13b11b', 'English Wikipedia, "List of heads of state of Benin" (List of presidents of Benin), "Prime Minister of Benin" '
        '(List of prime ministers of Benin), "Republic of Dahomey", "People\'s Republic of Benin", "Benin", "Hubert Maga", "Demographics of '
        'Benin", the coups of 1963 and 1972, the referendums of 1968 and 1990, the elections of 1970, 1991, 2006, 2016 and 2026, "2025 Beninese '
        'coup attempt", "Flag of Benin" (read through the API in the built-in browser, S311)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Benin',
        'Maga 1 August 1960–28 October 1963; Soglo (acting) to 25 January 1964; Apithy to 27 November 1965; Ahomadégbé 2 days; Congacou 23 '
        'days; Soglo 22 December 1965–17 December 1967; Hachème, Kouandété; Alley to 17 July 1968; Zinsou to 10 December 1969; Kouandété 3 '
        'days; de Souza (Directory) to 7 May 1970; Maga to 7 May 1972; Ahomadégbé to 26 October 1972; Kérékou to 4 April 1991; Soglo to 4 April '
        '1996; Kérékou to 6 April 2006; Yayi to 6 April 2016; Talon to 24 May 2026; Wadagni from 24 May 2026. Prime ministers: Ahomadégbé 25 '
        'January 1964–29 November 1965; Kouandété 1967–1968; Soglo (acting) 12 March 1990–4 April 1991; Houngbédji 1996–1998; Koupaki 2011–2013; '
        'L. Zinsou 2015–2016. A one-party state by November 1962. UN population estimates 2.517 million (1960) … 14.814 (2025).'),
    WBN=('worldstatesmen_benin_g13b11b', 'WorldStatesmen, "Benin" (B. Cahoon; Benin.html, with the fort of São João Baptista de Ajudá; read in '
         'the built-in browser, S311)', 'https://www.worldstatesmen.org/Benin.html',
         'Independent list: Maga 30 July 1960–27 October 1963 (prime minister to 31 December 1960); provisional government 1 day; Soglo (head '
         'of the provisional government) 28 October 1963–25 January 1964; Apithy to 29 November 1965; Congacou to 22 December 1965; Soglo to 17 '
         'December 1967; Kouandété (chief of state) 4 days; Alley (chief of state) to 17 July 1968; Zinsou to 10 December 1969; de Souza '
         '(president of the Directory) 12 December 1969–7 May 1970; Maga and Ahomadégbé presidents of the Presidential Council; Kérékou 26 '
         'October 1972–4 April 1991, secretary of the PRPB 30 November 1975–28 February 1990; Soglo, Kérékou, Yayi, Talon to 24 May 2026; Tigri '
         '(in rebellion, hours) 7 December 2025; Wadagni from 24 May 2026. PDU the state party 1960–1963 (UDD to 11 April 1961), PDD the sole '
         'legal party 1963–22 December 1965, PRPB 1975–8 December 1989. Porto-Novo protectorate 14 April 1882; colony of Dahomey and '
         'dependencies 22 June 1893; autonomy 6 December 1958; independence 1 August 1960; People\'s Republic 30 November 1975; Republic of Benin '
         '1 March 1990. Capital Porto-Novo, seat of government Cotonou. Ethnic groups: Fon 38.4%, Adja 15.1%, Yoruba 12%, Bariba 9.6% (2013); '
         'religions: Muslim 27.7%, Catholic 25.5%, Protestant 13.5%, Vodun 11.6% (2013). The Portuguese fort at Ouidah 1721–1 August 1961.'),
    NG=('enwiki_nigeria_g13b11b', 'English Wikipedia, "List of heads of state of Nigeria" (List of presidents of Nigeria), "Prime Minister of '
        'Nigeria", "Governor-General of Nigeria", "Federation of Nigeria", "Nigeria", "Demographics of Nigeria", "Nigerian Civil War", the coups '
        'of 1966, 1975, 1983, 1985 and 1993, "Interim National Government", the elections of 1979, 1993, 1999 and 2015, "Boko Haram insurgency", '
        '"Flag of Nigeria" (read through the API in the built-in browser, S311)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Nigeria',
        'Elizabeth II 1 October 1960–1 October 1963; governors-general Robertson to 16 November 1960, Azikiwe to 1 October 1963; Balewa prime '
        'minister 1 October 1960–15 January 1966; Azikiwe president 1 October 1963–16 January 1966; Aguiyi-Ironsi to 29 July 1966; Gowon 1 '
        'August 1966–29 July 1975; Murtala Muhammed to 13 February 1976; Obasanjo to 1 October 1979; Shagari to 31 December 1983; Buhari to 27 '
        'August 1985; Babangida to 26 August 1993; Shonekan to 17 November 1993; Abacha to 8 June 1998; Abubakar to 29 May 1999; Obasanjo, '
        'Yar\'Adua to 5 May 2010, Jonathan from 6 May 2010, Buhari, Tinubu from 29 May 2023. UN population estimates 45.054 million (1960) … '
        '237.528 (2025).'),
    WNG=('worldstatesmen_nigeria_g13b11b', 'WorldStatesmen, "Nigeria" (B. Cahoon; Nigeria.html, with the Niger Territories, Northern and '
         'Southern Nigeria, Lagos and Biafra; read in the built-in browser, S311)', 'https://www.worldstatesmen.org/Nigeria.html',
         'Independent list: Robertson to 16 November 1960; Azikiwe governor-general and president to 16 January 1966; Nzeogwu (in rebellion) 1 '
         'day; Aguiyi-Ironsi 16 January–29 July 1966; Gowon 1 August 1966–29 July 1975; Murtala Mohammed; Obasanjo 14 February 1976–1 October '
         '1979; Shagari; Buhari; Babangida (President, Commander-in-chief); Shonekan (head of the Interim National Government; chairman of the '
         'Transitional Council 4 January–26 August 1993); Abacha and Abubakar (heads of state); Obasanjo; Yar\'Adua (incapacitated from 9 '
         'February 2010); Jonathan from 9 February 2010 (acting to 5 May 2010); Buhari; Osinbajo acting 6–20 June 2016, 19 January–13 March 2017 '
         'and 7 May–19 August 2017; Tinubu. Balewa prime minister 30 August 1957–15 January 1966; Dipcharima acting 2 days. Lagos annexed 6 '
         'August 1861; Oil Rivers Protectorate 5 June 1885; Royal Niger Company 10 July 1886–31 December 1899; Niger Coast Protectorate 13 May '
         '1893; Northern and Southern Nigeria 1 January 1900; Southern Nigeria with Lagos 1 May 1906; Colony and Protectorate of Nigeria 1 '
         'January 1914; independence 1 October 1960; capital Abuja from 12 December 1991. Ethnic groups: Hausa 30%, Yoruba 15.5%, Igbo 15.2%, '
         'Fulani 6% (2018); religions: Muslim 53.5%, Catholic 10.6%, other Christian 35.3% (2018). Biafra 30 May 1967–15 January 1970: Ojukwu '
         'head of state 30 May 1967–15 January 1970, Efiong acting 8–15 January 1970; capitals Enugu, Umuahia, Owerri; recognised by Tanzania, '
         'Gabon, Ivory Coast, Zambia and Haiti.'),
    BF=('enwiki_biafra_g13b11b', 'English Wikipedia, "Biafra", "List of presidents of Biafra", "Republic of Benin (1967)", "Biafran pound", '
        '"Aburi Accord", "Flag of Biafra" (read through the API in the built-in browser, S311)', 'https://en.wikipedia.org/wiki/Biafra',
        'The Republic of Biafra declared 30 May 1967 by the Eastern Region; capitals Enugu (1967), Umuahia (1967–1969), Owerri (1969–1970); '
        'Ojukwu 30 May 1967–8 January 1970, Effiong 8–15 January 1970; area 77,306 km² and population 13.5 million (1967); Igbo 70%; surrendered '
        '15 January 1970.'),
    IS=('enwiki_iswap_g13b11b', 'English Wikipedia, "Islamic State – West Africa Province", "Boko Haram", "2015 West African offensive" (read '
        'through the API in the built-in browser, S311); The New Humanitarian, "When rebels rule: ISWAP\'s formula" (July 2025), International '
        'Crisis Group, report 273 and briefing 180, ADF, "ISWAP drains Lake Chad region through taxes" (August 2025) (search extracts)',
        'https://en.wikipedia.org/wiki/Islamic_State_%E2%80%93_West_Africa_Province',
        'Shekau declared Gwoza part of an Islamic caliphate (24 August 2014); about 50,000 km² held in January 2015; Gwoza retaken 27 March 2015. '
        'ISWAP an administrative division (wilayat) of the Islamic State; "despite not fully controlling the areas where it is present" it has '
        'governorates, sharia courts and taxes; ICG: "from its territorial base on the banks and islands of Lake Chad … a guerrilla war"; '
        'TNH: dawawin (ministries), $191 million a year in taxes.'),
    AD=('enwiki_bight_admin_g13b11b', 'English Wikipedia, "Togoland", "French Togoland", "French Dahomey", "Fort of São João Baptista de Ajudá", '
        '"Lagos Colony", "Niger Coast Protectorate", "Royal Niger Company", "Northern Nigeria Protectorate", "Southern Nigeria Protectorate", '
        '"Colonial Nigeria" (read through the API in the built-in browser, S311); WorldStatesmen chronologies of Togo, Benin and Nigeria',
        'https://en.wikipedia.org/wiki/Colonial_Nigeria',
        'Togoland 1884–1914 (about 90,400 km²); French Togoland mandate 1922, trust territory 1946–1960; French Dahomey 1894–1958, independence '
        '1960; the Portuguese fort of Ouidah 1721 (reoccupied 1865) to 1961; Lagos annexed 6 August 1861, colony 5 March 1862, to 1906; Oil Rivers '
        'Protectorate 1884, Niger Coast Protectorate 12 May 1893, to 1 January 1900; Royal Niger Company 1886–1900; Northern and Southern Nigeria '
        '1900–1914; Nigeria 1914–1960.'),
    NW=('news_bight_2026_g13b11b', 'Web search, November 2026: AP, AFP, Africanews, APA, ISS, allAfrica, the Nigerian State House and '
        'republicoftogo.com on the three states (Wadagni elected 12 April and sworn in 24 May 2026; Gnassingbé President of the Council at the '
        'Francophonie summit, 14 November 2026; Tinubu campaigning for 2027)', 'https://allafrica.com/',
        'Benin: Wadagni elected with about 94% (12 April 2026), sworn in 24 May 2026 for seven years under the constitutional revision of November '
        '2025 (a Senate created). Togo: Gnassingbé President of the Council since 3 May 2025, the presidency ceremonial. Nigeria: Tinubu in '
        'office, candidate in 2027.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {TGO: ';'.join((W, TG, WTG)), DAH: ';'.join((W, BN, WBN)), PRB: ';'.join((W, BN, WBN)), BEN: ';'.join((W, BN, WBN)),
       NGF: ';'.join((W, NG, WNG)), NGA: ';'.join((W, NG, WNG))}
SRCN = {p: SRC[p] + ';' + NW for p in LEG}
SRCX = ';'.join((W, AD))
BF_SRC = ';'.join((W, BF, WNG))
IS_SRC = ';'.join((W, IS))

# ------------------------------------------------------------------ vocabulary: titles, places, peoples (Wikidata requests, S304a)
for tid, en, zh, nen, nzh, g_, src in [
        ('title.chairman_of_the_national_reconciliation_committee_togo', 'Chairman of the National Reconciliation Committee', '全国和解委员会主席',
         'Head of the Togolese officers\' committee of January–April 1967', '1967年1—4月多哥军官委员会首脑', 'n', TG),
        ('title.head_of_the_provisional_government_dahomey', 'Head of the Provisional Government', '临时政府首脑',
         'Soglo\'s office as head of state of Dahomey in 1963–1964', '索格洛于1963—1964年任达荷美国家元首之职', 'n', BN),
        ('title.chairman_of_the_military_directorate_dahomey', 'Chairman of the Military Directorate', '军事督政府主席',
         'Head of the three-officer directorate of Dahomey in 1969–1970', '1969—1970年达荷美三人军官督政府首脑', 'n', BN),
        ('title.chairman_of_the_provisional_ruling_council', 'Chairman of the Provisional Ruling Council', '临时执政委员会主席',
         'Head of state of Nigeria under the junta of 1993–1999', '1993—1999年军政府下之尼日利亚国家元首', 'n', NG)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g_, source=src)
PLACES = [dict(id='place.cotonou', en='Cotonou', zh='科托努', note_en='Seat of the government of Dahomey and Benin from 1960 (the capital is Porto-Novo)',
               note_zh='1960年起为达荷美与贝宁政府驻地（首都为波多诺伏）', modern_en='Cotonou', modern_zh='科托努', country='BEN', wiki='Cotonou'),
          dict(id='place.enugu', en='Enugu', zh='埃努古', note_en='Capital of the Eastern Region and the first capital of Biafra (1967)',
               note_zh='东区首府，比夫拉首个首都（1967年）', modern_en='Enugu', modern_zh='埃努古', country='NGA', wiki='Enugu (city)'),
          dict(id='place.umuahia', en='Umuahia', zh='乌穆阿希亚', note_en='Capital of Biafra from October 1967 to April 1969', note_zh='1967年10月至1969年4月为比夫拉首都',
               modern_en='Umuahia', modern_zh='乌穆阿希亚', country='NGA', wiki='Umuahia'),
          dict(id='place.owerri', en='Owerri', zh='奥韦里', note_en='Last capital of Biafra (1969–1970)', note_zh='比夫拉末任首都（1969—1970年）',
               modern_en='Owerri', modern_zh='奥韦里', country='NGA', wiki='Owerri')]
for p_ in PLACES:
    wiki = p_.pop('wiki')
    d.add_term('places', source=W, **p_)
    d.request_wikidata('places', p_['id'], wiki)
d.request_wikidata('places', 'place.abuja', 'Abuja')
d.add_term('ethnic_groups', source=W, id='eth.kabye', en='Kabye', zh='卡比耶', parent='eth.atlantic_congo_peoples', level='people')
d.request_wikidata('ethnic_groups', 'eth.kabye', 'Kabye people')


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
WHOLE = ('the whole polity (Ph5)', '为整个政体（Ph5）')

# ------------------------------------------------------------------ 1. fields and spans (legacy polities; spans confirmed)
EXP = {TGO: [('1960', '')], DAH: [('1960', '1975')], PRB: [('1975', '1990')], BEN: [('1990', '')], NGF: [('1960', '1963')], NGA: [('1963', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    TGO: ('Togo', 'Q945',
          'Independence from France as the end of the UN trusteeship (27 April 1960). Olympio\'s government, the CUT one-party state after the '
          'dissolution of the opposition (January 1962; S311 D3 a), Grunitzky\'s presidency after the coup of 1963, the officers\' rule after the '
          'coup of 1967, Eyadéma\'s RPT one-party state (1969–1991), the multiparty constitution of 1992 under Eyadéma (president-parliamentary, '
          'S311 D1 a), Faure Gnassingbé\'s presidency (2005–2025) and the parliamentary Fifth Republic of the constitution of 6 May 2024 (from 3 May '
          '2025, the President of the Council leading the executive) are phases (v1.9). Evidence tier A (I4 v1.24).',
          '以联合国托管终止脱离法国独立（1960年4月27日）。奥林匹奥政府、解散反对党后之多哥统一委员会一党制国家（1962年1月；S311 D3 a）、1963年政变后之格鲁尼茨基总统任期、'
          '1967年政变后之军官统治、埃亚德马之多哥人民联盟一党制国家（1969—1991年）、埃亚德马治下之1992年多党宪法（总统—议会制，S311 D1 a）、福雷·纳辛贝之总统任期（2005—2025年）'
          '与2024年5月6日宪法之议会制第五共和国（2025年5月3日起由部长会议主席领导行政）为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    DAH: ('Republic of Dahomey', 'Q798431',
          'Independence from France (1 August 1960; autonomous in the French Community from 4 December 1958). Maga\'s presidency, the PDU and PDD '
          'one-party states (1961–1963, 1964–1965; S311 D3 a), the army\'s interventions of 1963, 1965, 1967 and 1969, Zinsou\'s provisional '
          'presidency, the Presidential Council (1970–1972) and Kérékou\'s Military Revolutionary Government after the coup of 26 October 1972 are '
          'phases (v1.9). Ends when the state was redefined as the People\'s Republic of Benin with a vanguard party (30 November 1975, v1.14 '
          'clause 2). Evidence tier A (I4 v1.24).',
          '脱离法国独立（1960年8月1日；1958年12月4日起于法兰西共同体内自治）。马加之总统任期，达荷美统一党与达荷美民主党之一党制国家（1961—1963年、1964—1965年；S311 D3 a），'
          '军队1963、1965、1967与1969年之干预，津苏之临时总统任期，总统委员会（1970—1972年）及1972年10月26日政变后克雷库之军事革命政府为阶段（v1.9）。1975年11月30日国家改制为'
          '设先锋党之贝宁人民共和国而止（v1.14第2款）。证据等级A（I4 v1.24）。'),
    PRB: ('People\'s Republic of Benin', 'Q862701',
          'Kérékou, in power since the coup of 26 October 1972, proclaimed Marxism–Leninism (30 November 1974) and a year later renamed the state the '
          'People\'s Republic of Benin with the People\'s Revolutionary Party of Benin as sole vanguard party (30 November 1975): an existing state '
          'redefined as a communist party-state (v1.14 clause 2); the Fundamental Law of 1977 and the Revolutionary National Assembly (1979). '
          'Marxism–Leninism and the party\'s leading role were dropped (7–8 December 1989). Ends when the National Conference renamed the state the '
          'Republic of Benin (1 March 1990, v1.14 clause 1). Evidence tier A (I4 v1.24).',
          '自1972年10月26日政变掌权之克雷库宣布马克思列宁主义（1974年11月30日），翌年改国号为贝宁人民共和国，以贝宁人民革命党为唯一先锋党（1975年11月30日）：既有国家改制为'
          '共产党国家（v1.14第2款）；1977年《根本法》与革命国民议会（1979年）。1989年12月7—8日放弃马克思列宁主义与党之领导地位。1990年3月1日全国会议改国号为贝宁共和国而止'
          '（v1.14第1款）。证据等级A（I4 v1.24）。'),
    BEN: ('Benin', 'Q962',
          'The sovereign National Conference (19–28 February 1990) ended the communist party-state under Kérékou and renamed the state (1 March 1990, '
          'v1.14); Soglo\'s transitional government, the constitution approved by referendum (December 1990), and the elected presidencies of Soglo, '
          'Kérékou, Yayi, Talon and, from 24 May 2026, Wadagni are phases (v1.9); the failed coup of 7 December 2025 and the constitutional revision '
          'of November 2025 (a Senate, seven-year terms) fall in the last. Evidence tier A (I4 v1.24).',
          '主权全国会议（1990年2月19—28日）于克雷库治下终结共产党国家并改国号（1990年3月1日，v1.14）；索格洛之过渡政府，公投通过之宪法（1990年12月），及索格洛、克雷库、亚伊、'
          '塔隆与2026年5月24日起瓦达尼之民选总统任期为阶段（v1.9）；2025年12月7日未遂政变与2025年11月修宪（设参议院、任期七年）属末一阶段。证据等级A（I4 v1.24）。'),
    NGF: ('Federation of Nigeria', 'Q5440850',
          'Nigeria as a Commonwealth realm, from independence (1 October 1960: the Colony and Protectorate with its three regions and the Northern '
          'Cameroons from 1961) to the republic (1 October 1963, R1): Elizabeth II as queen, governors-general and Balewa\'s federal government. '
          'Evidence tier A (I4 v1.24).',
          '尼日利亚作为英联邦王国，自独立（1960年10月1日：殖民地与保护地及其三区，1961年起并北喀麦隆）至共和国（1963年10月1日，R1）：伊丽莎白二世为女王，总督与巴勒瓦之联邦政府。'
          '证据等级A（I4 v1.24）。'),
    NGA: ('Nigeria', 'Q1033',
          'Republic within the Commonwealth from 1 October 1963 (R1). The First Republic, the military governments after the coups of January and '
          'July 1966 through the civil war against Biafra (1967–1970, P02296 added, S311), the oil boom under Gowon, Murtala Muhammed and Obasanjo, '
          'the Second Republic (1979–1983), Buhari\'s and Babangida\'s juntas with Shonekan\'s Interim National Government (1993), Abacha\'s and '
          'Abubakar\'s Provisional Ruling Council and the Fourth Republic (1999–) are phases of the same republic: the numbering marks new '
          'constitutions, not a collapse of the state (v1.9). The Boko Haram caliphate of 2014–2015 and ISWAP are recorded (X1361, S311 D2 a). '
          'Evidence tier A (I4 v1.24).',
          '1963年10月1日起为英联邦内共和国（R1）。第一共和国，1966年1月与7月政变后之军政府历对比夫拉之内战（1967—1970年，P02296增补，S311），戈翁、穆尔塔拉·穆罕默德与奥巴桑乔'
          '治下之石油繁荣，第二共和国（1979—1983年），布哈里与巴班吉达之军政府及肖内坎之临时国民政府（1993年），阿巴查与阿布巴卡尔之临时执政委员会及第四共和国（1999年起）均为同一'
          '共和国之阶段：序号标志新宪法，而非国家崩溃（v1.9）。2014—2015年博科圣地之哈里发国与伊斯兰国西非省已记录（X1361，S311 D2 a）。证据等级A（I4 v1.24）。')}
for p_, (wk, q, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=C, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[TGO] = d.rephase(TGO, [
    P(1960, 1962, 'Olympio\'s republic', '奥林匹奥之共和国',
      'From independence (27 April 1960): Olympio as prime minister and head of state, president under the constitution of April 1961, the CUT '
      'government and its austerity, until the dissolution of the opposition parties (January 1962).',
      '自独立（1960年4月27日）起：奥林匹奥任总理兼国家元首，依1961年4月宪法任总统，多哥统一委员会政府及其紧缩政策，至解散反对党（1962年1月）止。', short=MANDE),
    P(1962, 1963, 'The CUT one-party state', '多哥统一委员会一党制国家',
      'From the dissolution of the opposition (January 1962): the CUT as the only legal party, the arrest and exile of opposition leaders, until '
      'Olympio was killed in the soldiers\' coup of 13 January 1963.',
      '自解散反对党（1962年1月）起：多哥统一委员会为唯一合法政党，反对派领袖被捕与流亡，至1963年1月13日士兵政变中奥林匹奥遇害止。', short=MAND2),
    P(1963, 1967, 'Grunitzky\'s national union', '格鲁尼茨基之民族团结',
      'From the coup of January 1963: Grunitzky\'s provisional government of all parties, the constitution and elections of May 1963, his '
      'rivalry with Vice-President Meatchi, until the coup of 13 January 1967.',
      '自1963年1月政变起：格鲁尼茨基之各党临时政府，1963年5月宪法与选举，其与副总统梅亚奇之争，至1967年1月13日政变止。', short=MAND2),
    P(1967, 1969, 'The officers\' rule', '军官统治',
      'From the coup of 13 January 1967: Dadjo\'s National Reconciliation Committee and, from April 1967, Eyadéma ruling by decree with the parties '
      'banned, until the founding of the RPT (November 1969).',
      '自1967年1月13日政变起：达乔之全国和解委员会及1967年4月起埃亚德马以法令统治并禁止政党，至多哥人民联盟成立（1969年11月）止。', short=MAND2),
    P(1969, 1991, 'The RPT one-party state', '多哥人民联盟一党制国家',
      'From the founding of the Rally of the Togolese People (29 November 1969): the RPT as the only legal party, Eyadéma\'s cult of personality, '
      'phosphate revenues and the Lomé conventions, the constitution of 1979, until the legalisation of parties (April 1991).',
      '自多哥人民联盟成立（1969年11月29日）起：该党为唯一合法政党，埃亚德马之个人崇拜，磷酸盐收入与洛美公约，1979年宪法，至政党合法化（1991年4月）止。'),
    P(1991, 2005, 'Multiparty politics under Eyadéma', '埃亚德马治下之多党政治',
      'From the legalisation of parties (April 1991): the National Conference and Koffigoh\'s transition, the army\'s attack on the prime minister '
      '(December 1991), the constitution of 1992, the disputed elections of 1993, 1998 and 2003 and the EU\'s suspension of aid, until Eyadéma\'s '
      'death (5 February 2005).',
      '自政党合法化（1991年4月）起：全国会议与科菲戈之过渡，军队攻击总理（1991年12月），1992年宪法，有争议之1993、1998与2003年选举及欧盟中止援助，至埃亚德马逝世（2005年2月5日）止。'),
    P(2005, 2025, 'Faure Gnassingbé\'s presidency', '福雷·纳辛贝之总统任期',
      'From Eyadéma\'s death (February 2005): the army\'s installation of his son, the ECOWAS pressure and the violent election of April 2005, the '
      'Global Political Agreement (2006), UNIR (2012), the protests of 2017–2018 and the constitution of 2024, until the Fifth Republic (3 May 2025).',
      '自埃亚德马逝世（2005年2月）起：军队拥立其子，西共体施压与2005年4月暴力选举，《全面政治协议》（2006年），争取共和联盟（2012年），2017—2018年抗议与2024年宪法，至第五共和国（2025年5月3日）止。'),
    P(2025, '', 'The Fifth Republic', '第五共和国',
      'From the constitution of 6 May 2024 in force (3 May 2025): a parliamentary republic with a ceremonial president elected by parliament and '
      'Faure Gnassingbé as President of the Council of Ministers, the head of the executive without term limits.',
      '自2024年5月6日宪法生效（2025年5月3日）起：议会共和制，礼仪性总统由议会选举，福雷·纳辛贝任部长会议主席，为不受任期限制之行政首脑。', short=MANDS)],
    source=SRC[TGO], reason='re-phased (§1a)')
PHS[DAH] = d.rephase(DAH, [
    P(1960, 1961, 'Maga\'s multiparty republic', '马加之多党共和国',
      'From independence (1 August 1960): Maga as president with the PDU, the presidential constitution of November 1960, Ahomadégbé\'s UDD in '
      'opposition, until the ban on the UDD (April 1961).',
      '自独立（1960年8月1日）起：马加任总统并领达荷美统一党，1960年11月总统制宪法，阿奥马德格贝之达荷美民主联盟在野，至该联盟被禁（1961年4月）止。', short=MANDE),
    P(1961, 1963, 'The PDU one-party state', '达荷美统一党一党制国家',
      'From the ban on the UDD (April 1961): the PDU as the state party, Ahomadégbé\'s imprisonment, until the general strike and Soglo\'s coup '
      '(28 October 1963).',
      '自达荷美民主联盟被禁（1961年4月）起：达荷美统一党为国家政党，阿奥马德格贝入狱，至总罢工与索格洛政变（1963年10月28日）止。', short=MAND2),
    P(1963, 1964, 'Soglo\'s provisional government', '索格洛之临时政府',
      'From the coup of 28 October 1963: Colonel Soglo at the head of the provisional government, the new constitution and the elections of January '
      '1964, until Apithy\'s inauguration (25 January 1964).',
      '自1963年10月28日政变起：索格洛上校领导临时政府，新宪法与1964年1月选举，至阿皮蒂就职（1964年1月25日）止。', short=MAND2),
    P(1964, 1965, 'Apithy and Ahomadégbé', '阿皮蒂与阿奥马德格贝',
      'From the constitution of January 1964: President Apithy beside Vice-President Ahomadégbé as head of government, the PDD as the only legal '
      'party, until their quarrel and the army\'s second takeover (November–December 1965).',
      '自1964年1月宪法起：阿皮蒂总统与任政府首脑之阿奥马德格贝副总统并立，达荷美民主党为唯一合法政党，至二人争执与军队再度接管（1965年11—12月）止。', short=MAND2),
    P(1965, 1968, 'Soglo\'s and Alley\'s military rule', '索格洛与阿莱之军人统治',
      'From the coup of 22 December 1965: General Soglo\'s military government, the young officers\' coup of December 1967 and Alley\'s Military '
      'Revolutionary Committee, the boycotted election of May 1968, until the army handed power to Zinsou (17 July 1968).',
      '自1965年12月22日政变起：索格洛将军之军政府，1967年12月青年军官政变与阿莱之军事革命委员会，遭抵制之1968年5月选举，至军队交权于津苏（1968年7月17日）止。', short=MAND2),
    P(1968, 1969, 'Zinsou\'s provisional presidency', '津苏之临时总统任期',
      'From the army\'s choice of Zinsou (17 July 1968), confirmed by referendum (28 July): a civilian government of reform and austerity, until '
      'Kouandété\'s coup (10 December 1969).',
      '自军队选定津苏（1968年7月17日）并经公投确认（7月28日）起：改革与紧缩之文官政府，至夸恩代泰政变（1969年12月10日）止。', short=MAND2),
    P(1969, 1970, 'The Military Directorate', '军事督政府',
      'From the coup of December 1969: the three-officer Directorate under de Souza, the elections of March 1970 annulled amid regional violence, '
      'until the Presidential Council (7 May 1970).',
      '自1969年12月政变起：德·苏扎领导之三人军官督政府，1970年3月选举因地区暴力被宣告无效，至总统委员会（1970年5月7日）止。', short=MAND2),
    P(1970, 1972, 'The Presidential Council', '总统委员会',
      'From 7 May 1970: the collegial presidency of Maga, Ahomadégbé and Apithy with a chairman rotating every two years (Maga, then Ahomadégbé), '
      'until the coup of 26 October 1972.',
      '自1970年5月7日起：马加、阿奥马德格贝与阿皮蒂之集体总统制，主席每两年轮换（马加，继以阿奥马德格贝），至1972年10月26日政变止。', short=MAND2),
    P(1972, 1975, 'Kérékou\'s Military Revolutionary Government', '克雷库之军事革命政府',
      'From the coup of 26 October 1972: Major Kérékou\'s Military Revolutionary Government, the nationalisations and the proclamation of '
      'Marxism–Leninism (30 November 1974), until the People\'s Republic (30 November 1975).',
      '自1972年10月26日政变起：克雷库少校之军事革命政府，国有化与宣布马克思列宁主义（1974年11月30日），至人民共和国（1975年11月30日）止。',
      short=('a mandatory boundary (Ph2 a) at its start: a change of government type; it ends with the polity', '始于强制分界（Ph2 a）：政体变更；与政体同止'))],
    source=SRC[DAH], reason='re-phased (§1a)')
PHS[PRB] = d.rephase(PRB, [
    P(1975, 1990, 'The Marxist–Leninist party-state', '马克思列宁主义党国',
      'From 30 November 1975: the PRPB as the only legal party, the Fundamental Law (1977), the mercenary raid on Cotonou (January 1977), Kérékou\'s '
      'election by the Revolutionary National Assembly (1980), the banking collapse and unpaid salaries, the abandonment of Marxism–Leninism '
      '(December 1989), until the National Conference renamed the state (1 March 1990).',
      '自1975年11月30日起：贝宁人民革命党为唯一合法政党，《根本法》（1977年），雇佣军突袭科托努（1977年1月），克雷库由革命国民议会选举（1980年），银行崩溃与欠薪，放弃马克思列宁主义（1989年12月），'
      '至全国会议改国号（1990年3月1日）止。')],
    source=SRC[PRB], reason='re-phased (§1a)')
PHS[BEN] = d.rephase(BEN, [
    P(1990, 1991, 'The transition of the National Conference', '全国会议之过渡',
      'From the renaming of the state (1 March 1990): Kérékou as president with his powers passed to Soglo\'s transitional government, the High '
      'Council of the Republic, the referendum of December 1990, until Soglo\'s inauguration (4 April 1991).',
      '自改国号（1990年3月1日）起：克雷库任总统而权力移交索格洛之过渡政府，共和国高级委员会，1990年12月公投，至索格洛就职（1991年4月4日）止。', short=MANDE),
    P(1991, 2006, 'The democratic renewal', '民主复兴',
      'From Soglo\'s inauguration (April 1991): the first peaceful defeat of an incumbent in mainland Africa (1991, 1996), Kérékou\'s return by '
      'election (1996, 2001), the CFA devaluation (1994), until Yayi\'s inauguration (6 April 2006).',
      '自索格洛就职（1991年4月）起：非洲大陆首次和平击败在任者（1991、1996年），克雷库经选举复任（1996、2001年），非洲法郎贬值（1994年），至亚伊就职（2006年4月6日）止。'),
    P(2006, 2016, 'Yayi\'s presidency', '亚伊之总统任期',
      'From Yayi\'s inauguration (April 2006): the ICC Ponzi scandal (2010), his re-election (2011) and the two-term limit respected, until '
      'Talon\'s inauguration (6 April 2016).',
      '自亚伊就职（2006年4月）起：ICC庞氏骗局丑闻（2010年），其连任（2011年）并遵守两届任期限制，至塔隆就职（2016年4月6日）止。'),
    P(2016, '', 'Talon and Wadagni', '塔隆与瓦达尼',
      'From Talon\'s inauguration (April 2016): economic reform, the exclusion of opposition parties from the elections of 2019 and 2021, jihadist '
      'attacks in the north from 2021, the failed coup of 7 December 2025, the constitutional revision of November 2025 and Wadagni\'s presidency '
      'from 24 May 2026.',
      '自塔隆就职（2016年4月）起：经济改革，反对党被排除于2019与2021年选举，2021年起北部圣战攻击，2025年12月7日未遂政变，2025年11月修宪及2026年5月24日起瓦达尼之总统任期。')],
    source=SRC[BEN], reason='re-phased (§1a)')
PHS[NGF] = d.rephase(NGF, [
    P(1960, 1963, 'The Nigerian realm', '尼日利亚王国时期',
      'From independence (1 October 1960): Elizabeth II as queen, Balewa\'s NPC–NCNC coalition, the Western Region crisis and emergency (1962), the '
      'disputed census of 1962–1963 and the Mid-Western Region, until the republic (1 October 1963).',
      '自独立（1960年10月1日）起：伊丽莎白二世为女王，巴勒瓦之北方人民大会党—尼日利亚国民议会联合政府，西区危机与紧急状态（1962年），有争议之1962—1963年人口普查与中西区，至共和国（1963年10月1日）止。', short=WHOLE)],
    source=SRC[NGF], reason='re-phased (§1a)')
PHS[NGA] = d.rephase(NGA, [
    P(1963, 1966, 'The First Republic', '第一共和国',
      'From the republic (1 October 1963): President Azikiwe and Prime Minister Balewa, the disputed elections of 1964 and the Western Region\'s '
      'violence (1965), until the majors\' coup of 15 January 1966.',
      '自共和国（1963年10月1日）起：阿齐基韦总统与巴勒瓦总理，有争议之1964年选举与西区暴乱（1965年），至1966年1月15日少校政变止。', short=MAND2),
    P(1966, 1970, 'Military rule and the civil war', '军人统治与内战',
      'From the coup of January 1966: Aguiyi-Ironsi\'s unification decree, the July counter-coup and the massacres of Igbo in the north, Gowon\'s '
      'twelve states (1967), the war against Biafra and the blockade, until Biafra\'s surrender (January 1970).',
      '自1966年1月政变起：阿吉伊-伊龙西之统一法令，7月反政变与北方屠杀伊博人，戈翁之十二州（1967年），对比夫拉之战与封锁，至比夫拉投降（1970年1月）止。', short=MANDS),
    P(1970, 1979, 'The oil boom under military rule', '军人统治下之石油繁荣',
      'From the end of the war (January 1970): reconciliation, oil wealth and OPEC (1971), FESTAC, the indigenisation decrees, Murtala Muhammed\'s '
      'coup (1975) and Obasanjo\'s transition, until the Second Republic (1 October 1979).',
      '自战争结束（1970年1月）起：和解，石油财富与加入欧佩克（1971年），第二届世界黑人与非洲艺术文化节，本土化法令，穆尔塔拉·穆罕默德政变（1975年）与奥巴桑乔之过渡，至第二共和国（1979年10月1日）止。', short=MANDE),
    P(1979, 1983, 'The Second Republic', '第二共和国',
      'From the constitution of 1979: Shagari\'s presidential government, the oil glut and the expulsion of illegal aliens (1983), the disputed '
      'elections of 1983, until the coup of 31 December 1983.',
      '自1979年宪法起：沙加里之总统制政府，石油过剩与驱逐非法外侨（1983年），有争议之1983年选举，至1983年12月31日政变止。', short=MAND2),
    P(1983, 1993, 'Buhari and Babangida', '布哈里与巴班吉达',
      'From the coup of 31 December 1983: Buhari\'s War Against Indiscipline, Babangida\'s coup (1985), structural adjustment, the move of the '
      'capital to Abuja (1991), the annulled election of 12 June 1993 and Shonekan\'s Interim National Government, until Abacha\'s takeover '
      '(17 November 1993).',
      '自1983年12月31日政变起：布哈里之“反无纪律战争”，巴班吉达政变（1985年），结构调整，迁都阿布贾（1991年），被宣告无效之1993年6月12日选举与肖内坎之临时国民政府，至阿巴查接管（1993年11月17日）止。'),
    P(1993, 1999, 'Abacha and Abubakar', '阿巴查与阿布巴卡尔',
      'From Abacha\'s takeover (November 1993): the Provisional Ruling Council, the imprisonment of Abiola, the execution of Ken Saro-Wiwa and '
      'suspension from the Commonwealth (1995), Abacha\'s death (1998) and Abubakar\'s transition, until the Fourth Republic (29 May 1999).',
      '自阿巴查接管（1993年11月）起：临时执政委员会，监禁阿比奥拉，处决肯·萨罗-维瓦与被英联邦暂停成员资格（1995年），阿巴查逝世（1998年）与阿布巴卡尔之过渡，至第四共和国（1999年5月29日）止。', short=MANDE),
    P(1999, '', 'The Fourth Republic', '第四共和国',
      'From the constitution of 1999 (29 May 1999): Obasanjo, Yar\'Adua, Jonathan, Buhari and Tinubu, the first defeat of an incumbent (2015), the '
      'Niger Delta militancy, the Boko Haram insurgency from 2009 and banditry in the north-west, and Africa\'s largest population.',
      '自1999年宪法（1999年5月29日）起：奥巴桑乔、亚拉杜瓦、乔纳森、布哈里与提努布，首次击败在任者（2015年），尼日尔三角洲武装活动，2009年起博科圣地叛乱与西北盗匪，非洲人口最多之国。')],
    source=SRC[NGA], reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. Biafra added (S297 C078)
BIA = d.add_polity(
    fields=dict(name_en='Republic of Biafra', name_zh='比夫拉共和国', region_id='reg.west_africa', present_day_codes='NGA', founder_en='Chukwuemeka Odumegwu Ojukwu',
                founder_zh='楚库埃梅卡·奥杜梅古·奥朱古', evidence_tier='A', enwiki='Biafra', wikidata='Q178469'),
    spans=[dict(start=1967, end=1970, start_precision=EX, end_precision=EX, certainty=C, source=BF_SRC,
                note_en=TAG[0] + 'The secessionist republic of Nigeria\'s Eastern Region (S297 C078, added as screened): proclaimed by its military governor '
                'Ojukwu on 30 May 1967 after the massacres of 1966 and the failure of the Aburi Accord, with its own army, administration, courts, '
                'currency (the Biafran pound, 1968) and capital (Enugu, Umuahia from October 1967, Owerri from April 1969), recognised by Tanzania, '
                'Gabon, Côte d\'Ivoire, Zambia and Haiti (1968–1969). It held a defined, shrinking territory behind a front line for over two years '
                '(I3, the v1.57 note: a frontier, not guerrilla zones); its army created the short-lived Republic of Benin in the Mid-West (X1266). '
                'Ends with the surrender of 15 January 1970 (Effiong\'s broadcast of 12 January; WorldStatesmen: re-integration 12 January). Evidence '
                'tier A (I4 v1.24).',
                note_zh=TAG[1] + '尼日利亚东区之分离共和国（S297 C078，依筛选增补）：1966年屠杀与阿布里协议失败后，由其军事总督奥朱古于1967年5月30日宣布成立，有自身之军队、行政、法院、'
                '货币（比夫拉镑，1968年）与首都（埃努古，1967年10月起乌穆阿希亚，1969年4月起奥韦里），获坦桑尼亚、加蓬、科特迪瓦、赞比亚与海地承认（1968—1969年）。其于前线之后据有确定而'
                '日缩之领土逾两年（I3，v1.57注：为边界而非游击区）；其军队于中西区建立短命之贝宁共和国（X1266）。1970年1月15日投降而止（埃芬1月12日广播；WorldStatesmen作1月12日重新并入）。'
                '证据等级A（I4 v1.24）。')],
    phases=[P(1967, 1970, 'The war republic', '战时共和国',
              'From the proclamation (30 May 1967): the loss of Enugu and Port Harcourt, the federal blockade, famine and the Biafran airlift, the '
              'move to Umuahia and Owerri, until Ojukwu\'s flight and the surrender (January 1970).',
              '自宣布成立（1967年5月30日）起：失去埃努古与哈科特港，联邦封锁，饥荒与比夫拉空运，迁至乌穆阿希亚与奥韦里，至奥朱古出逃与投降（1970年1月）止。', short=WHOLE)],
    ratings={}, source=BF_SRC, reason_en='S297 C078 added as screened: the Republic of Biafra (1967–1970)')
NEW = [BIA]
SRC[BIA] = BF_SRC
SRCN[BIA] = BF_SRC
ALL = LEG + NEW
d.add_relation(BIA, NGA, 'split_from', start='1967', certainty=C, source=BF_SRC,
               note_en='The Eastern Region seceded (30 May 1967); retaken by the federation in the civil war (January 1970)',
               note_zh='东区分离（1967年5月30日）；内战中为联邦收复（1970年1月）')
assert BIA == 'P02296', BIA

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [(' (prime minister and head of state to ', '（总理兼国家元首，至'), (' (president of the provisional government to ', '（临时政府主席，至'),
       (' (president of the National Reconciliation Committee)', '（全国和解委员会主席）'), (' (acting from ', '（代理，自'),
       (' (prime minister to ', '（总理，至'), (' (head of the provisional government)', '（临时政府首脑）'), (' (chief of state)', '（国家元首）'),
       (' (president of the Directory)', '（督政府主席）'), (' (president of the Presidential Council)', '（总统委员会主席）'),
       ('; secretary of the PRPB ', '；贝宁人民革命党总书记，'), (' (head of the Interim National Government)', '（临时国民政府首脑）'),
       (' (incapacitated from ', '（自'), (' (one row from ', '（一行，自'), ('one row from ', '一行，自'), ('prime minister ', '总理'),
       (' (interim)', '（临时）'), (' (fled)', '（出逃）'), (' (assassinated)', '（遇刺）'), (' (killed)', '（被杀）'), (' (deposed)', '（被废）'),
       (' (resigned)', '（辞职）'), (' (died)', '（卒）'), (' (acting)', '（代理）'), ('the same dates', '日期同'), ('not listed', '未列'),
       ('c. ', '约'), ('?', '？'), (' from ', '自'), (' to ', '至'), ('; ', '；'), (' and ', '与'), ('acting', '代理'), (', ', '，')]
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
HS, HG, MO, GG = 'head_of_state', 'head_of_government', 'monarch', 'governor_general'
PRS, PM = 'title.president', 'title.prime_minister'
HFMG = 'title.head_of_the_federal_military_government'

# --- Togo: 8 rows checked; Faure Gnassingbé's first 20 days added; prime ministers 1991–2025 not entered (D1 a)
assert len(d.rulers(TGO)) == 8
R(TGO, 'R021563', None, None, 1960, 1963, C, '27 April 1960–13 January 1963 (assassinated)', '27 April 1960–13 January 1963 (prime minister and head of state to 27 April 1961)',
  x=('Prime minister and head of state at independence, president under the constitution of April 1961; leader of the CUT, the only legal party from January 1962 (no separate party-leader row); killed in the coup (Bodjollé\'s insurrection committee, 2 days, not entered)',
     '独立时任总理兼国家元首，依1961年4月宪法任总统；多哥统一委员会领袖，该党1962年1月起为唯一合法政党（不另列党领导人）；于政变中遇害（博乔莱之起义委员会，2日，未录）'))
R(TGO, 'R021564', None, None, 1963, 1967, C, '16 January 1963–13 January 1967 (deposed)', '15 January 1963–14 January 1967 (president of the provisional government to 10 May 1963)',
  x=('Head of a national-union government of all parties; elected in May 1963 under a new constitution', '各党民族团结政府首脑；1963年5月依新宪法当选'))
R(TGO, 'R021565', None, None, 1967, 1967, C, '16 January–14 April 1967', '14 January–14 April 1967 (president of the National Reconciliation Committee)',
  x=('Chairman of the committee set up by the officers after the coup', '政变后军官所设委员会之主席'), title='title.chairman_of_the_national_reconciliation_committee_togo')
R(TGO, 'R021566', None, None, 1967, 2005, C, '14 April 1967–5 February 2005 (died)', SAME,
  x=('Ruled by decree with parties banned to 1969; founder and president of the RPT, the only legal party 1969–1991 (no separate party-leader row); elected under the constitution of 1992 in 1993, 1998 and 2003, with prime ministers he could dismiss (president only, A.3; S311 D1 a)',
     '至1969年以法令统治并禁止政党；多哥人民联盟创建者与主席，该党1969—1991年为唯一合法政党（不另列党领导人）；依1992年宪法于1993、1998与2003年当选，总理可由其罢免（仅列总统，A.3；S311 D1 a）'))
R(TGO, None, 'Faure Gnassingbé', '福雷·纳辛贝', 2005, 2005, C, '5–25 February 2005 (resigned)', '6–25 February 2005 (acting from 21 February 2005)',
  x=('First time; installed by the army on his father\'s death against the constitution (the speaker should have succeeded); resigned under ECOWAS and AU pressure (a full installation, entered however short)',
     '第一次；其父逝世后由军队违宪拥立（本应由议长继任）；于西共体与非盟压力下辞职（正式就任，虽短亦录）'))
R(TGO, 'R021567', None, None, 2005, 2005, C, '25 February–4 May 2005 (acting)', SAME,
  x=('Speaker of the National Assembly, interim president until the election of April 2005', '国民议会议长，临时总统至2005年4月选举'), acting=T)
R(TGO, 'R021568', None, None, 2005, 2025, C, '4 May 2005–3 May 2025', SAME,
  x=('Second time; elected 2005, 2010, 2015 and 2020; leader of the RPT and from 2012 of UNIR (prime ministers not entered: president-parliamentary, S311 D1 a)',
     '第二次；2005、2010、2015与2020年当选；多哥人民联盟及2012年起争取共和联盟领袖（总理未录：总统—议会制，S311 D1 a）'))
R(TGO, 'R021569', None, None, 2025, None, C, '3 May 2025–', SAME,
  x=('Ceremonial president elected by parliament under the constitution of 6 May 2024; in office in November 2026 (news reports)', '依2024年5月6日宪法由议会选出之礼仪性总统；2026年11月在任（新闻报道）'), src=SRCN[TGO])
R(TGO, 'R021570', None, None, 2025, None, C, '3 May 2025–', SAME,
  x=('President of the Council of Ministers, the head of the executive under the constitution of 2024 as leader of the majority party (UNIR), without term limits; in office in November 2026 (news reports)',
     '部长会议主席，依2024年宪法以多数党（争取共和联盟）领袖身份任行政首脑，不受任期限制；2026年11月在任（新闻报道）'),
  title='title.president_of_the_council_of_ministers', role=HG, src=SRCN[TGO])

# --- Dahomey: 10 rows checked; Ahomadégbé as head of government (1964–1965) added
assert len(d.rulers(DAH)) == 10
R(DAH, 'R021466', None, None, 1960, 1963, C, '1 August 1960–28 October 1963 (deposed)', '30 July 1960–27 October 1963 (prime minister to 31 December 1960)',
  x=('Leader of the PDU, the state party from 1961 (no separate party-leader row); the provisional government of Maga, Apithy and Ahomadégbé (1 day) not entered',
     '达荷美统一党领袖，该党1961年起为国家政党（不另列党领导人）；马加、阿皮蒂与阿奥马德格贝之临时政府（1日）未录'))
R(DAH, 'R021467', None, None, 1963, 1964, C, '28 October 1963–25 January 1964 (acting)', '28 October 1963–25 January 1964 (head of the provisional government)',
  x=('Army chief of staff at the head of the provisional government until the elections of January 1964', '陆军参谋长，领导临时政府至1964年1月选举'), title='title.head_of_the_provisional_government_dahomey')
R(DAH, 'R021468', None, None, 1964, 1965, C, '25 January 1964–27 November 1965 (resigned)', '25 January 1964–29 November 1965',
  x=('President under the constitution of 1964 beside Ahomadégbé as head of government, the PDD the only legal party (Ahomadégbé acting 2 days and Congacou 23 days, not entered)',
     '依1964年宪法任总统，阿奥马德格贝为政府首脑，达荷美民主党为唯一合法政党（阿奥马德格贝代理2日、孔加库23日，未录）'))
R(DAH, None, 'Justin Ahomadégbé-Tomêtin', '朱斯坦·阿奥马德格贝-托梅坦', 1964, 1965, C, 'prime minister 25 January 1964–29 November 1965', '25 January 1964–29 November 1965',
  x=('Vice-president and head of government under the constitution of 1964, listed with the prime ministers by both', '依1964年宪法任副总统兼政府首脑，两表均列于总理之中'), title=PM, role=HG)
R(DAH, 'R021469', None, None, 1965, 1967, C, '22 December 1965–17 December 1967 (deposed)', SAME,
  x=('Second time; took power from Congacou and ruled with the army (Hachème 3 days and Kouandété 1 day, not entered)', '第二次；自孔加库手中夺权，与军队共治（阿谢姆3日、夸恩代泰1日，未录）'))
R(DAH, 'R021470', None, None, 1967, 1968, C, '21 December 1967–17 July 1968 (acting)', '21 December 1967–17 July 1968 (chief of state)',
  x=('Chief of state for the Military Revolutionary Committee, with Kouandété as prime minister (not entered: military rule, head of state only)', '军事革命委员会之国家元首，夸恩代泰任总理（未录：军人统治，仅列国家元首）'),
  title='title.chief_of_state')
R(DAH, 'R021471', None, None, 1968, 1969, C, '17 July 1968–10 December 1969 (deposed)', SAME,
  x=('A civilian chosen by the army and confirmed by the referendum of 28 July 1968; deposed by Kouandété (3 days, not entered)', '军队选定、经1968年7月28日公投确认之文官；为夸恩代泰所废（3日，未录）'))
R(DAH, 'R021472', None, None, 1969, 1970, C, '13 December 1969–7 May 1970', '12 December 1969–7 May 1970 (president of the Directory)',
  x=('Chairman of the three-officer Military Directorate', '三人军官督政府主席'), title='title.chairman_of_the_military_directorate_dahomey')
R(DAH, 'R021473', None, None, 1970, 1972, C, '7 May 1970–7 May 1972', '7 May 1970–7 May 1972 (president of the Presidential Council)',
  x=('Second time; first chairman of the Presidential Council of Maga, Ahomadégbé and Apithy, the chair rotating every two years', '第二次；马加、阿奥马德格贝与阿皮蒂之总统委员会首任主席，主席每两年轮换'),
  title='title.chairman_of_the_presidential_council')
R(DAH, 'R021474', None, None, 1972, 1972, C, '7 May–26 October 1972 (deposed)', '7 May–26 October 1972 (president of the Presidential Council)',
  x=('Second chairman of the Presidential Council; deposed by the army', '总统委员会第二任主席；为军队所废'), title='title.chairman_of_the_presidential_council')
R(DAH, 'R021475', None, None, 1972, 1975, C, '26 October 1972–30 November 1975', 'one row from 26 October 1972 to 4 April 1991',
  x=('President of the Military Revolutionary Government; proclaimed Marxism–Leninism (30 November 1974)', '军事革命政府总统；宣布马克思列宁主义（1974年11月30日）'))

# --- People's Republic of Benin: 1 row checked
assert len(d.rulers(PRB)) == 1
R(PRB, 'R022266', None, None, 1975, 1990, C, '30 November 1975–1 March 1990', 'one row from 26 October 1972 to 4 April 1991; secretary of the PRPB 30 November 1975–28 February 1990',
  x=('Head of the PRPB, the only legal party (no separate party-leader row); elected president by the Revolutionary National Assembly in 1980, 1984 and 1989', '贝宁人民革命党首脑，该党为唯一合法政党（不另列党领导人）；1980、1984与1989年由革命国民议会选为总统'))

# --- Republic of Benin: 5 rows checked; Soglo as prime minister of the transition and Wadagni added
assert len(d.rulers(BEN)) == 5
R(BEN, 'R022814', None, None, 1990, 1991, C, '1 March 1990–4 April 1991', 'one row from 26 October 1972 to 4 April 1991',
  x=('President during the transition, most of his powers passed to the prime minister chosen by the National Conference', '过渡期间任总统，大部权力移交全国会议所选之总理'))
R(BEN, None, 'Nicéphore Soglo', '尼塞福尔·索格洛', 1990, 1991, C, '12 March 1990–4 April 1991 (acting)', '12 March 1990–4 April 1991 (interim)',
  x=('Prime minister of the transition elected by the National Conference, head of the government', '全国会议选出之过渡总理，政府首脑'), title=PM, role=HG, acting=T)
R(BEN, 'R022815', None, None, 1991, 1996, C, '4 April 1991–4 April 1996', SAME, x=('Elected 1991; defeated by Kérékou in 1996', '1991年当选；1996年败于克雷库'))
R(BEN, 'R022816', None, None, 1996, 2006, C, '4 April 1996–6 April 2006', SAME,
  x=('Second time; elected 1996 and 2001 (Houngbédji prime minister 1996–1998 not entered: a presidential republic, A.3)', '第二次；1996与2001年当选（洪贝吉1996—1998年任总理，未录：总统共和制，A.3）'))
R(BEN, 'R022817', None, None, 2006, 2016, C, '6 April 2006–6 April 2016', SAME,
  x=('Elected 2006 and 2011 (prime ministers Koupaki and L. Zinsou not entered, A.3)', '2006与2011年当选（总理库帕基与L·津苏未录，A.3）'))
R(BEN, 'R022818', None, None, 2016, 2026, C, '6 April 2016–24 May 2026', SAME, x=('Elected 2016 and 2021; the coup attempt of 7 December 2025 failed within hours', '2016与2021年当选；2025年12月7日政变图谋数小时内失败'), src=SRCN[BEN])
R(BEN, None, 'Romuald Wadagni', '罗穆亚尔德·瓦达尼', 2026, None, C, '24 May 2026–', SAME,
  x=('Elected 12 April 2026 for a seven-year term; in office in November 2026 (news reports)', '2026年4月12日当选，任期七年；2026年11月在任（新闻报道）'), src=SRCN[BEN])

# --- Federation of Nigeria (realm): 4 rows checked
assert len(d.rulers(NGF)) == 4
R(NGF, 'R021441', None, None, 1960, 1963, C, '1 October 1960–1 October 1963', SAME, x=('Queen of Nigeria from 31 August 1961 (WorldStatesmen)', '1961年8月31日起称尼日利亚女王（WorldStatesmen）'), title='title.queen', role=MO)
R(NGF, 'R021440', None, None, 1960, 1960, C, '1 October–16 November 1960', '15 June 1955–16 November 1960', x=('The last colonial governor-general, kept at independence', '末任殖民地总督，独立后留任'), title='title.governor_general', role=GG)
R(NGF, 'R021442', None, None, 1960, 1963, C, '16 November 1960–1 October 1963', SAME, x=('The first Nigerian governor-general', '首位尼日利亚人总督'), title='title.governor_general', role=GG)
R(NGF, 'R021443', None, None, 1960, 1963, C, '1 October 1960–1 October 1963', 'one row from 30 August 1957 to 15 January 1966', x=('NPC; prime minister of the colony from 1957', '北方人民大会党；1957年起任殖民地总理'), title=PM, role=HG)

# --- Federal Republic of Nigeria: 17 rows checked; Jonathan's and Osinbajo's acting presidencies added
assert len(d.rulers(NGA)) == 17
R(NGA, 'R021742', None, None, 1963, 1966, C, '1 October 1963–16 January 1966', SAME, x=('Ceremonial president of the parliamentary republic; abroad during the coup', '议会共和制之礼仪性总统；政变时在国外'))
R(NGA, 'R023867', None, None, 1963, 1966, C, '1 October 1963–15 January 1966 (assassinated)', 'one row from 30 August 1957 to 15 January 1966',
  x=('Killed in the coup of 15 January 1966 (Dipcharima acting 2 days, not entered)', '于1966年1月15日政变中遇害（迪普查里马代理2日，未录）'), title=PM, role=HG)
R(NGA, 'R021743', None, None, 1966, 1966, C, '16 January–29 July 1966 (killed)', '16 January–29 July 1966',
  x=('Took power after the failed coup of the majors (Nzeogwu 1 day, not entered); killed in the counter-coup', '少校政变失败后掌权（恩泽奥古1日，未录）；于反政变中被杀'), title=HFMG)
R(NGA, 'R021744', None, None, 1966, 1975, C, '1 August 1966–29 July 1975 (deposed)', SAME, x=('Led the federation through the civil war; deposed while abroad', '领导联邦历经内战；在国外时被推翻'), title=HFMG)
R(NGA, 'R021745', None, None, 1975, 1976, C, '29 July 1975–13 February 1976 (assassinated)', '29 July 1975–13 February 1976', x=('Killed in Dimka\'s failed coup', '于丁卡未遂政变中遇害'), title=HFMG)
R(NGA, 'R021746', None, None, 1976, 1979, C, '13 February 1976–1 October 1979', '14 February 1976–1 October 1979', x=('Handed over to the elected president', '交权于民选总统'), title=HFMG)
R(NGA, 'R021747', None, None, 1979, 1983, C, '1 October 1979–31 December 1983 (deposed)', SAME, x=('NPN; elected 1979 and 1983', '尼日利亚国民党；1979与1983年当选'))
R(NGA, 'R021748', None, None, 1983, 1985, C, '31 December 1983–27 August 1985 (deposed)', SAME, x=('Chairman of the Supreme Military Council', '最高军事委员会主席'), title=HFMG)
R(NGA, 'R021749', None, None, 1985, 1993, C, '27 August 1985–26 August 1993 (resigned)', SAME,
  x=('Military president and chairman of the Armed Forces Ruling Council; annulled the election of 12 June 1993 (Shonekan chairman of the Transitional Council from January 1993 not entered: military rule, head of state only)',
     '军人总统兼武装部队执政委员会主席；宣布1993年6月12日选举无效（肖内坎1993年1月起任过渡委员会主席，未录：军人统治，仅列国家元首）'))
R(NGA, 'R021750', None, None, 1993, 1993, C, '26 August–17 November 1993 (deposed)', '26 August–17 November 1993 (head of the Interim National Government)',
  x=('A civilian appointed by Babangida, removed by Abacha', '巴班吉达任命之文官，为阿巴查所撤'), title='title.interim_president')
R(NGA, 'R021751', None, None, 1993, 1998, C, '17 November 1993–8 June 1998 (died)', SAME, x=('Head of state and chairman of the Provisional Ruling Council', '国家元首兼临时执政委员会主席'), title='title.chairman_of_the_provisional_ruling_council')
R(NGA, 'R021752', None, None, 1998, 1999, C, '9 June 1998–29 May 1999', SAME, x=('Handed over to the elected president', '交权于民选总统'), title='title.chairman_of_the_provisional_ruling_council')
R(NGA, 'R021753', None, None, 1999, 2007, C, '29 May 1999–29 May 2007', SAME, x=('Second time; PDP; elected 1999 and 2003', '第二次；人民民主党；1999与2003年当选'))
R(NGA, 'R021754', None, None, 2007, 2010, C, '29 May 2007–5 May 2010 (died)', '29 May 2007–5 May 2010 (incapacitated from 9 February 2010)', x=('PDP; ill abroad from November 2009', '人民民主党；2009年11月起在国外患病'))
R(NGA, None, 'Goodluck Jonathan', '古德勒克·乔纳森', 2010, 2010, C, 'not listed', '9 February–5 May 2010 (acting)',
  x=('Vice-president, acting president by resolution of the National Assembly during Yar\'Adua\'s illness', '副总统，国民议会决议于亚拉杜瓦患病期间代理总统'), acting=T)
R(NGA, 'R021755', None, None, 2010, 2015, C, '6 May 2010–29 May 2015', '6 May 2010–29 May 2015 (one row from 9 February 2010)',
  x=('PDP; succeeded on Yar\'Adua\'s death; elected 2011; the first incumbent defeated at the polls (2015)', '人民民主党；亚拉杜瓦逝世后继任；2011年当选；首位于选举中落败之在任者（2015年）'))
R(NGA, 'R021756', None, None, 2015, 2023, C, '29 May 2015–29 May 2023', SAME, x=('Second time; APC; elected 2015 and 2019', '第二次；全体进步大会党；2015与2019年当选'))
for s_txt, z_txt in [('19 January–13 March 2017 (acting)', 'First time (a fortnight in June 2016 not entered)'), ('7 May–19 August 2017 (acting)', 'Second time')]:
    R(NGA, None, 'Yemi Osinbajo', '耶米·奥辛巴乔', 2017, 2017, C, 'not listed', s_txt,
      x=(f'Vice-president, acting president during Buhari\'s medical leave in London; {z_txt.lower()}',
         '副总统，布哈里赴伦敦病休期间代理总统；' + ('第一次（2016年6月之两周未录）' if z_txt.startswith('First') else '第二次')), acting=T)
R(NGA, 'R021757', None, None, 2023, None, C, '29 May 2023–', SAME, x=('APC; elected 2023; in office in November 2026 (news reports)', '全体进步大会党；2023年当选；2026年11月在任（新闻报道）'), src=SRCN[NGA])

# --- Biafra (added): 1 row
R(BIA, None, 'Chukwuemeka Odumegwu Ojukwu', '楚库埃梅卡·奥杜梅古·奥朱古', 1967, 1970, C, '30 May 1967–8 January 1970 (fled)', '30 May 1967–15 January 1970',
  x=('Military governor of the Eastern Region who proclaimed the republic; fled to Côte d\'Ivoire (Effiong acting 8–15 January 1970, who surrendered, not entered)',
     '宣布成立共和国之东区军事总督；出逃科特迪瓦（埃芬于1970年1月8—15日代理并投降，未录）'), title='title.head_of_state')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, src=None):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=src or SRC[pid_])
GT = 'government_type'
PRES = ('An elected president as head of state and government', '民选总统兼任国家元首与政府首脑')
MIL = ('A military committee rules as an institution', '军事委员会作为机构执政')
PRPA = ('President-parliamentary: an elected president who may end the prime minister\'s functions (art. 66; president only, A.3; S311 D1 a)',
        '总统—议会制：民选总统可终止总理职务（第66条；仅列总统，A.3；S311 D1 a）')
GOV = {
    TGO: [('gov.rep.presidential', 1960, 1962, 'Olympio as prime minister and head of state, then president under the constitution of April 1961', '奥林匹奥任总理兼国家元首，后依1961年4月宪法任总统'),
          ('gov.party', 1962, 1963, 'The CUT, the only legal party after the dissolution of the opposition (January 1962; S311 D3 a)', '解散反对党（1962年1月）后多哥统一委员会为唯一合法政党（S311 D3 a）'),
          ('gov.rep.presidential', 1963, 1967, 'Grunitzky\'s presidency with a national-union government (constitution of May 1963)', '格鲁尼茨基之总统任期与民族团结政府（1963年5月宪法）'),
          ('gov.military', 1967, 1969, 'The officers\' National Reconciliation Committee, then Eyadéma by decree with the parties banned', '军官之全国和解委员会，后埃亚德马以法令统治并禁止政党'),
          ('gov.party', 1969, 1991, 'The RPT, the only legal party (constitution of 1979)', '多哥人民联盟为唯一合法政党（1979年宪法）'),
          ('gov.rep.semi_presidential', 1991, 2005, PRPA[0] + ' (the National Conference\'s transition until the constitution of 14 October 1992)', PRPA[1] + '（1992年10月14日宪法前为全国会议之过渡）'),
          ('gov.rep.semi_presidential', 2005, 2025, *PRPA),
          ('gov.rep.parliamentary', 2025, '', 'The constitution of 6 May 2024: a ceremonial president elected by parliament and a President of the Council of Ministers leading the executive',
           '2024年5月6日宪法：议会选举之礼仪性总统与领导行政之部长会议主席')],
    DAH: [('gov.rep.presidential', 1960, 1961, 'Maga\'s presidency with an opposition party (the UDD)', '马加之总统任期，另有反对党（达荷美民主联盟）'),
          ('gov.party', 1961, 1963, 'The PDU, the state party after the ban on the UDD (April 1961; S311 D3 a)', '达荷美民主联盟被禁（1961年4月）后达荷美统一党为国家政党（S311 D3 a）'),
          ('gov.military', 1963, 1964, 'Soglo\'s provisional government of the army', '索格洛之军队临时政府'),
          ('gov.party', 1964, 1965, 'The PDD, the only legal party under the constitution of 1964 (S311 D3 a)', '依1964年宪法达荷美民主党为唯一合法政党（S311 D3 a）'),
          ('gov.military', 1965, 1968, 'Soglo\'s military government and Alley\'s Military Revolutionary Committee', '索格洛之军政府与阿莱之军事革命委员会'),
          ('gov.provisional', 1968, 1969, 'Zinsou, a civilian named by the army and confirmed by referendum, pending a new constitution', '军队任命、经公投确认之文官津苏，以待新宪法'),
          ('gov.military', 1969, 1970, 'The three-officer Military Directorate', '三人军官督政府'),
          ('gov.rep.directorial', 1970, 1972, 'The Presidential Council of the three party leaders, the chair rotating every two years', '三党领袖之总统委员会，主席每两年轮换'),
          ('gov.military', 1972, 1975, 'Kérékou\'s Military Revolutionary Government', '克雷库之军事革命政府')],
    PRB: [('gov.party.communist', 1975, 1990, 'The PRPB, the Marxist–Leninist vanguard and only legal party (its leading role dropped 8 December 1989)', '贝宁人民革命党，马克思列宁主义先锋党与唯一合法政党（1989年12月8日放弃领导地位）')],
    BEN: [('gov.provisional', 1990, 1991, 'The National Conference\'s transition: Soglo\'s government and the High Council of the Republic beside President Kérékou', '全国会议之过渡：克雷库总统之外有索格洛政府与共和国高级委员会'),
          ('gov.rep.presidential', 1991, 2006, 'The constitution of 1990: an elected president as head of state and government', '1990年宪法：民选总统兼任国家元首与政府首脑'),
          ('gov.rep.presidential', 2006, 2016, *PRES),
          ('gov.rep.presidential', 2016, '', 'An elected president (a Senate and seven-year terms from the revision of November 2025)', '民选总统（2025年11月修宪后设参议院、任期七年）')],
    NGF: [('gov.mon.realm', 1960, 1963, 'Elizabeth II as queen, a governor-general and an elected federal prime minister', '伊丽莎白二世为女王，设总督与民选联邦总理')],
    NGA: [('gov.rep.parliamentary', 1963, 1966, 'A ceremonial president and a prime minister responsible to the federal parliament', '礼仪性总统与对联邦议会负责之总理'),
          ('gov.military', 1966, 1970, 'The Supreme Military Council under the Head of the Federal Military Government', '联邦军政府元首领导之最高军事委员会'),
          ('gov.military', 1970, 1979, 'The Supreme Military Council', '最高军事委员会'),
          ('gov.rep.presidential', 1979, 1983, 'The constitution of 1979 on the American model', '仿美国模式之1979年宪法'),
          ('gov.military', 1983, 1993, 'The Supreme Military Council and the Armed Forces Ruling Council, ending with the Interim National Government (August–November 1993)', '最高军事委员会与武装部队执政委员会，末为临时国民政府（1993年8—11月）'),
          ('gov.military', 1993, 1999, 'The Provisional Ruling Council', '临时执政委员会'),
          ('gov.rep.presidential', 1999, '', 'The constitution of 1999', '1999年宪法')],
    BIA: [('gov.military', 1967, 1970, 'Ojukwu\'s military government with a Consultative Assembly and a Council of Chiefs', '奥朱古之军政府，设咨询议会与酋长会议')]}
for pid_, rows in GOV.items():
    for row in rows:
        v, s, e, nen, nzh = row[:5]
        A(pid_, GT, v, '', s, e, nen, nzh, cert=row[5] if len(row) > 5 else C)
BENIN_ATT = lambda pid_, s, e: [
    (pid_, 'language', 'lang.french', 'official', s, e, 'French', '法语', C),
    (pid_, 'language', 'lang.fon', 'major', s, e, 'Fon, the most widely spoken in the south', '丰语，南部使用最广', PR),
    (pid_, 'religion', 'rel.sunni_islam', 'major', s, e, 'Islam, 27.7% (2013)', '伊斯兰教，27.7%（2013年）', C),
    (pid_, 'religion', 'rel.catholicism', 'major', s, e, 'Catholic Christianity, 25.5% (2013)', '天主教，25.5%（2013年）', C),
    (pid_, 'religion', 'rel.vodun', 'minor', s, e, 'Vodun, 11.6% (2013)', '伏都教，11.6%（2013年）', C),
    (pid_, 'ethnic_group', 'eth.fon', 'major', s, e, 'Fon and related 38.4% (2013)', '丰人及相关族群38.4%（2013年）', C),
    (pid_, 'ethnic_group', 'eth.aja', 'minor', s, e, 'Adja and related 15.1% (2013)', '阿贾人及相关族群15.1%（2013年）', C),
    (pid_, 'ethnic_group', 'eth.yoruba', 'minor', s, e, 'Yoruba and related 12% (2013)', '约鲁巴人及相关族群12%（2013年）', C)]
NIG_ATT = lambda pid_, s, e: [
    (pid_, 'language', 'lang.english', 'official', s, e, 'English', '英语', C),
    (pid_, 'language', 'lang.hausa', 'major', s, e, 'Hausa, the lingua franca of the north', '豪萨语，北部通用语', PR),
    (pid_, 'language', 'lang.yoruba', 'minor', s, e, 'Yoruba, in the south-west', '约鲁巴语，西南部', PR),
    (pid_, 'language', 'lang.igbo', 'minor', s, e, 'Igbo, in the south-east', '伊博语，东南部', PR),
    (pid_, 'religion', 'rel.sunni_islam', 'majority', s, e, 'Islam, 53.5% (2018)', '伊斯兰教，53.5%（2018年）', C),
    (pid_, 'religion', 'rel.christianity', 'major', s, e, 'Christianity, 45.9% (2018)', '基督教，45.9%（2018年）', C),
    (pid_, 'ethnic_group', 'eth.hausa', 'major', s, e, 'Hausa 30% (2018)', '豪萨人30%（2018年）', C),
    (pid_, 'ethnic_group', 'eth.yoruba', 'minor', s, e, 'Yoruba 15.5% (2018)', '约鲁巴人15.5%（2018年）', C),
    (pid_, 'ethnic_group', 'eth.igbo', 'minor', s, e, 'Igbo 15.2% (2018)', '伊博人15.2%（2018年）', C)]
ATT = [
    (TGO, 'language', 'lang.french', 'official', 1960, '', 'French', '法语', C),
    (TGO, 'language', 'lang.ewe', 'major', 1960, '', 'Ewe, the language of the south (Kabiyè in the north)', '埃维语，南部语言（北部为卡比耶语）', PR),
    (TGO, 'religion', 'rel.christianity', 'major', 1960, '', 'Christianity, 49.2% (2022)', '基督教，49.2%（2022年）', C),
    (TGO, 'religion', 'rel.sunni_islam', 'minor', 1960, '', 'Islam, 18.6% (2022)', '伊斯兰教，18.6%（2022年）', C),
    (TGO, 'religion', 'rel.african_traditional', 'minor', 1960, '', 'Traditional religion, 17% (2022)', '传统宗教，17%（2022年）', C),
    (TGO, 'ethnic_group', 'eth.ewe', 'major', 1960, '', 'Adja-Ewe and Mina 42.4% (2013/14)', '阿贾—埃维人与米纳人42.4%（2013/14年）', C),
    (TGO, 'ethnic_group', 'eth.kabye', 'major', 1960, '', 'Kabye and Tem 25.9% (2013/14); the Kabye have dominated the army since Eyadéma', '卡比耶人与特姆人25.9%（2013/14年）；埃亚德马以来卡比耶人主导军队', C),
    *BENIN_ATT(DAH, 1960, 1975), *BENIN_ATT(PRB, 1975, 1990), *BENIN_ATT(BEN, 1990, ''),
    (PRB, 'ideology', 'ideo.marxism_leninism', 'official', 1975, 1989, 'Marxism–Leninism, proclaimed 30 November 1974, dropped 7 December 1989', '马克思列宁主义，1974年11月30日宣布，1989年12月7日放弃', C),
    *NIG_ATT(NGF, 1960, 1963), *NIG_ATT(NGA, 1963, ''),
    (BIA, 'language', 'lang.english', 'official', 1967, 1970, 'English', '英语', C),
    (BIA, 'language', 'lang.igbo', 'majority', 1967, 1970, 'Igbo, the language of most Biafrans', '伊博语，多数比夫拉人之语言', PR),
    (BIA, 'religion', 'rel.christianity', 'majority', 1967, 1970, 'Christianity (Catholic and Protestant), the majority', '基督教（天主教与新教），多数', PR),
    (BIA, 'ethnic_group', 'eth.igbo', 'majority', 1967, 1970, 'Igbo about 70%, with Efik, Ibibio, Ijaw and Ogoni minorities', '伊博人约70%，另有埃菲克、伊比比奥、伊乔与奥戈尼少数', C)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh, cert in [
        (TGO, 'place.lome', 'official', 1960, '', 'Lomé', '洛美', C),
        (DAH, 'place.porto_novo', 'official', 1960, 1975, 'Porto-Novo, the official capital', '波多诺伏，法定首都', C), (DAH, 'place.cotonou', 'seat', 1960, 1975, 'Cotonou, the seat of government', '科托努，政府驻地', C),
        (PRB, 'place.porto_novo', 'official', 1975, 1990, 'Porto-Novo, the official capital', '波多诺伏，法定首都', C), (PRB, 'place.cotonou', 'seat', 1975, 1990, 'Cotonou, the seat of government', '科托努，政府驻地', C),
        (BEN, 'place.porto_novo', 'official', 1990, '', 'Porto-Novo, the official capital', '波多诺伏，法定首都', C), (BEN, 'place.cotonou', 'seat', 1990, '', 'Cotonou, the seat of government', '科托努，政府驻地', C),
        (NGF, 'place.lagos', 'official', 1960, 1963, 'Lagos', '拉各斯', C), (NGA, 'place.lagos', 'official', 1963, 1991, 'Lagos, to 12 December 1991', '拉各斯，至1991年12月12日', C),
        (NGA, 'place.abuja', 'official', 1991, '', 'Abuja, the capital from 12 December 1991', '阿布贾，1991年12月12日起为首都', C),
        (BIA, 'place.enugu', 'official', 1967, 1967, 'Enugu, to its fall (October 1967)', '埃努古，至其陷落（1967年10月）', C), (BIA, 'place.umuahia', 'official', 1967, 1969, 'Umuahia, October 1967–April 1969', '乌穆阿希亚，1967年10月至1969年4月', C),
        (BIA, 'place.owerri', 'official', 1969, 1970, 'Owerri, from April 1969 (Awka in the last days)', '奥韦里，1969年4月起（末日为奥卡）', C)]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (TGO, 'official', 'Togolese Republic', '多哥共和国', 1960, '', 'République togolaise', '法语国名：République togolaise'),
        (DAH, 'official', 'Republic of Dahomey', '达荷美共和国', 1960, 1975, 'République du Dahomey', '法语国名：République du Dahomey'),
        (PRB, 'official', 'People\'s Republic of Benin', '贝宁人民共和国', 1975, 1990, 'République populaire du Bénin', '法语国名：République populaire du Bénin'),
        (BEN, 'official', 'Republic of Benin', '贝宁共和国', 1990, '', 'République du Bénin', '法语国名：République du Bénin'),
        (NGF, 'official', 'Federation of Nigeria', '尼日利亚联邦', 1960, 1963, 'The name of the realm', '王国之名'),
        (NGA, 'official', 'Federal Republic of Nigeria', '尼日利亚联邦共和国', 1963, '', '', ''),
        (NGA, 'alternative', 'Republic of Nigeria', '尼日利亚共和国', 1966, 1966, 'Aguiyi-Ironsi\'s unitary name (24 May–1 September 1966)', '阿吉伊-伊龙西之单一制国名（1966年5月24日至9月1日）'),
        (BIA, 'official', 'Republic of Biafra', '比夫拉共和国', 1967, 1970, '', '')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' and pc == DI else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
SM = {TGO: TG, DAH: BN, PRB: BN, BEN: BN, NGF: NG, NGA: NG, BIA: BF}
def AR(a, nm, pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda y: (a, y, 'published', s_, C, f'enwiki "{nm}": {a:g} thousand km²', f'英文维基“{nm}”：{a:g}千平方公里')
def UN(pid_):
    s_ = ';'.join((W, SM[pid_]))
    return lambda p, y: (p, y, 'estimate', s_, PR, f'UN estimate for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）')
TA, DA, PA, BA, FA, NA = AR(56.785, 'Togo', TGO), AR(114.763, 'Benin', DAH), AR(114.763, 'Benin', PRB), AR(114.763, 'Benin', BEN), AR(923.768, 'Nigeria', NGF), AR(923.768, 'Nigeria', NGA)
TU, DU, PU, BU, FU, NU = UN(TGO), UN(DAH), UN(PRB), UN(BEN), UN(NGF), UN(NGA)
MEAS = {
    TGO: [(*TA(1961), *TU(1.679, 1961)), (*TA(1962), *TU(1.707, 1962)), (*TA(1966), *TU(1.882, 1966)), (*TA(1968), *TU(2.039, 1968)),
          (*TA(1990), *TU(3.876, 1990)), (*TA(2004), *TU(5.565, 2004)), (*TA(2023), *TU(9.196, 2023)),
          (*TA(2025), 9.62, 2025, 'estimate', ';'.join((W, TG)), PR, 'projected from the UN series (9.196 million in 2023, about 2.3% a year)', '据联合国序列推算（2023年9.196百万，年增约2.3%）')],
    DAH: [(*DA(1960), *DU(2.517, 1960)), (*DA(1962), *DU(2.605, 1962)), (*DA(1963), *DU(2.653, 1963)), (*DA(1965), *DU(2.758, 1965)),
          (*DA(1967), *DU(2.873, 1967)), (*DA(1969), *DU(2.998, 1969)), (*DA(1970), *DU(3.065, 1970)), (*DA(1971), *DU(3.135, 1971)), (*DA(1974), *DU(3.363, 1974))],
    PRB: [(*PA(1989), *PU(5.122, 1989))],
    BEN: [(*BA(1990), *BU(5.281, 1990)), (*BA(2005), *BU(8.426, 2005)), (*BA(2015), *BU(11.361, 2015)), (*BA(2025), *BU(14.814, 2025))],
    NGF: [(*FA(1962), *FU(46.965, 1962))],
    NGA: [(*NA(1965), *NU(50.087, 1965)), (*NA(1968), *NU(53.433, 1968)), (*NA(1978), *NU(69.327, 1978)), (*NA(1982), *NU(78.379, 1982)),
          (*NA(1992), *NU(102.373, 1992)), (*NA(1998), *NU(119.846, 1998)), (*NA(2025), *NU(237.528, 2025))],
    BIA: [(77.306, 1967, 'published', ';'.join((W, BF)), PR, 'enwiki "Biafra" infobox: 77,306 km² at the proclamation; it shrank to a few thousand by 1969–1970',
           '英文维基“比夫拉”信息框：宣布时77306平方公里；至1969—1970年缩至数千',
           13.5, 1967, 'estimate', ';'.join((W, BF, WNG)), PR, 'enwiki and WorldStatesmen: 13.5 million in 1967 (the Eastern Region\'s population)', '英文维基与WorldStatesmen：1967年1350万（东区人口）')]}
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

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# Togo
ev('Independence of Togo', '多哥独立', 'evt.independence', 1960, 1960, [(TGO, 'party', ST_), (FRA5, 'party', '')],
   'With the end of the UN trusteeship, Olympio proclaimed the independence of the Togolese Republic in Lomé on 27 April 1960.', '联合国托管终止，奥林匹奥于1960年4月27日在洛美宣布多哥共和国独立。', SRC[TGO])
ev('Dissolution of the Togolese opposition parties', '多哥反对党被解散', 'evt.reform', 1962, 1962, [(TGO, 'party', PH_)],
   'After an alleged plot, Olympio\'s government dissolved the Togolese Progress Party and Juvento (January 1962) and arrested or exiled their leaders.', '据称之阴谋后，奥林匹奥政府解散多哥进步党与多哥青年运动（1962年1月），逮捕或流放其领袖。', SRC[TGO])
ev('1963 Togolese coup d\'état', '1963年多哥政变', 'evt.coup', 1963, 1963, [(TGO, 'party', PH_)],
   'Former colonial soldiers led by Étienne Eyadéma killed President Olympio (13 January 1963), the first coup in post-colonial Africa; Grunitzky was called back to lead a provisional government.',
   '埃蒂安·埃亚德马率领之前殖民地士兵杀害奥林匹奥总统（1963年1月13日），为后殖民非洲首次政变；格鲁尼茨基被召回领导临时政府。', SRC[TGO], wikidata='Q4571240')
ev('1967 Togolese coup d\'état', '1967年多哥政变', 'evt.coup', 1967, 1967, [(TGO, 'party', PH_)],
   'Lieutenant-Colonel Eyadéma deposed Grunitzky (13 January 1967); a National Reconciliation Committee under Dadjo ruled until Eyadéma took the presidency (14 April 1967).',
   '埃亚德马中校推翻格鲁尼茨基（1967年1月13日）；达乔领导之全国和解委员会执政，至埃亚德马就任总统（1967年4月14日）。', SRC[TGO], wikidata='Q16639048')
ev('Founding of the Rally of the Togolese People', '多哥人民联盟成立', 'evt.reform', 1969, 1969, [(TGO, 'party', PH_)],
   'Eyadéma founded the RPT as the single national party (29 November 1969) and became its president.', '埃亚德马创建多哥人民联盟为唯一全国政党（1969年11月29日），自任主席。', SRC[TGO])
ev('Togolese National Conference', '多哥全国会议', 'evt.congress', 1991, 1991, [(TGO, 'party', PH_)],
   'After the legalisation of parties (April 1991), the national forum declared itself sovereign (July 1991), elected Koffigoh prime minister and set up the High Council of the Republic; the army attacked the prime minister\'s office in December.',
   '政党合法化（1991年4月）后，全国论坛宣布自身拥有主权（1991年7月），选科菲戈为总理并设共和国高级委员会；12月军队攻击总理府。', SRC[TGO])
ev('1992 Togolese constitutional referendum', '1992年多哥宪法公投', 'evt.election', 1992, 1992, [(TGO, 'party', '')],
   'The constitution of the Fourth Republic was approved on 27 September 1992 and promulgated on 14 October.', '第四共和国宪法于1992年9月27日通过，10月14日颁布。', SRC[TGO], wikidata='Q7813210')
ev('2005 Togolese presidential election', '2005年多哥总统选举', 'evt.election', 2005, 2005, [(TGO, 'party', PH_)],
   'After Eyadéma\'s death the army installed his son Faure (5 February 2005); under ECOWAS pressure he stepped down and won the election of 24 April 2005, followed by violence in which hundreds died.',
   '埃亚德马逝世后军队拥立其子福雷（2005年2月5日）；于西共体压力下其辞职，并赢得2005年4月24日选举，其后暴力致数百人死亡。', SRC[TGO], wikidata='Q3586640')
ev('Inauguration of the Fifth Togolese Republic', '多哥第五共和国成立', 'evt.constitution', 2025, 2025, [(TGO, 'party', PH_)],
   'The constitution adopted by the National Assembly on 19 April 2024 and promulgated on 6 May 2024 took full effect when parliament elected Savi de Tové president and Faure Gnassingbé took office as President of the Council of Ministers (3 May 2025).',
   '国民议会2024年4月19日通过、5月6日颁布之宪法于议会选萨维·德·托维为总统、福雷·纳辛贝就任部长会议主席时全面生效（2025年5月3日）。', SRCN[TGO])
# Dahomey and Benin
ev('Independence of Dahomey', '达荷美独立', 'evt.independence', 1960, 1960, [(DAH, 'party', ST_), (FRA5, 'party', '')],
   'Dahomey acceded to independence, proclaimed in Porto-Novo on 1 August 1960, with Hubert Maga as president.', '达荷美获得独立，1960年8月1日于波多诺伏宣布，于贝尔·马加任总统。', SRC[DAH])
ev('Ban on the Dahomeyan Democratic Union', '达荷美民主联盟被禁', 'evt.reform', 1961, 1961, [(DAH, 'party', PH_)],
   'Maga\'s government dissolved Ahomadégbé\'s UDD (11 April 1961) and later jailed him; the PDU remained as the state party.', '马加政府解散阿奥马德格贝之达荷美民主联盟（1961年4月11日），其后将其下狱；达荷美统一党成为国家政党。', SRC[DAH])
ev('1963 Dahomeyan coup d\'état', '1963年达荷美政变', 'evt.coup', 1963, 1963, [(DAH, 'party', PH_)],
   'After strikes and riots in Cotonou, Colonel Christophe Soglo took power (28 October 1963) and organised a new constitution and elections.', '科托努罢工与骚乱后，克里斯托夫·索格洛上校掌权（1963年10月28日），主持新宪法与选举。', SRC[DAH], wikidata='Q4571089')
ev('1964 Dahomeyan constitutional referendum and elections', '1964年达荷美宪法公投与选举', 'evt.election', 1964, 1964, [(DAH, 'party', PH_)],
   'The referendum and elections of January 1964 approved a constitution with Apithy as president and Ahomadégbé as vice-president and head of government, under the single PDD.',
   '1964年1月公投与选举通过宪法，阿皮蒂任总统，阿奥马德格贝任副总统兼政府首脑，实行达荷美民主党一党制。', SRC[DAH])
ev('1965 Dahomeyan coups d\'état', '1965年达荷美政变', 'evt.coup', 1965, 1965, [(DAH, 'party', PH_)],
   'Soglo forced Apithy and Ahomadégbé out (29 November 1965), installed the speaker Congacou, and took power himself on 22 December 1965.', '索格洛迫使阿皮蒂与阿奥马德格贝去职（1965年11月29日），扶立议长孔加库，并于1965年12月22日亲自掌权。', SRC[DAH])
ev('1967 Dahomeyan coup d\'état', '1967年达荷美政变', 'evt.coup', 1967, 1967, [(DAH, 'party', '')],
   'Young officers under Major Kouandété deposed Soglo (17 December 1967); Lieutenant-Colonel Alley became chief of state with Kouandété as prime minister.', '夸恩代泰少校领导之青年军官推翻索格洛（1967年12月17日）；阿莱中校任国家元首，夸恩代泰任总理。', SRC[DAH])
ev('1968 Dahomeyan constitutional referendum', '1968年达荷美宪法公投', 'evt.election', 1968, 1968, [(DAH, 'party', PH_)],
   'After the boycotted election of May, the army named Émile Derlin Zinsou president (17 July 1968), confirmed by the referendum of 28 July 1968.', '5月选举遭抵制后，军队任命埃米尔·德尔兰·津苏为总统（1968年7月17日），经1968年7月28日公投确认。', SRC[DAH], wikidata='Q5208935')
ev('1969 Dahomeyan coup d\'état', '1969年达荷美政变', 'evt.coup', 1969, 1969, [(DAH, 'party', PH_)],
   'Kouandété deposed Zinsou (10 December 1969); the army set up a three-officer Directorate under Paul-Émile de Souza.', '夸恩代泰推翻津苏（1969年12月10日）；军队设立保罗-埃米尔·德·苏扎领导之三人督政府。', SRC[DAH])
ev('1970 Dahomeyan presidential election', '1970年达荷美总统选举', 'evt.election', 1970, 1970, [(DAH, 'party', PH_)],
   'The election of March 1970 was annulled amid regional violence; the three leaders Maga, Ahomadégbé and Apithy agreed to rule as a Presidential Council (7 May 1970).',
   '1970年3月选举因地区暴力被宣告无效；马加、阿奥马德格贝与阿皮蒂三位领袖同意组成总统委员会共治（1970年5月7日）。', SRC[DAH], wikidata='Q5208938')
ev('1972 Dahomeyan coup d\'état', '1972年达荷美政变', 'evt.coup', 1972, 1972, [(DAH, 'party', PH_)],
   'Major Mathieu Kérékou overthrew the Presidential Council (26 October 1972) and formed the Military Revolutionary Government.', '马蒂厄·克雷库少校推翻总统委员会（1972年10月26日），组成军事革命政府。', SRC[DAH], wikidata='Q63123297')
ev('Proclamation of the People\'s Republic of Benin', '贝宁人民共和国宣告成立', 'evt.constitution', 1975, 1975, [(DAH, 'affected', EN_), (PRB, 'party', ST_)],
   'On 30 November 1975 Kérékou renamed Dahomey the People\'s Republic of Benin and founded the People\'s Revolutionary Party of Benin as its vanguard party.', '1975年11月30日克雷库改达荷美国号为贝宁人民共和国，并创建贝宁人民革命党为先锋党。', SRC[PRB])
ev('1977 mercenary raid on Cotonou', '1977年雇佣军突袭科托努', 'evt.invasion', 1977, 1977, [(PRB, 'affected', '')],
   'Mercenaries led by Bob Denard landed at Cotonou airport (16 January 1977) to overthrow Kérékou and withdrew after a few hours of fighting.', '鲍勃·德纳尔率领之雇佣军于科托努机场登陆（1977年1月16日）欲推翻克雷库，激战数小时后撤离。', SRC[PRB])
ev('National Conference of Benin', '贝宁全国会议', 'evt.congress', 1990, 1990, [(PRB, 'affected', EN_), (BEN, 'party', ST_)],
   'The National Conference of the Active Forces of the Nation (19–28 February 1990) declared itself sovereign, ended the party-state, renamed the country and chose Nicéphore Soglo as prime minister; Africa\'s model for the conferences of the 1990s.',
   '国家活力全国会议（1990年2月19—28日）宣布自身拥有主权，终结党国，改国号并选尼塞福尔·索格洛为总理；为1990年代非洲诸全国会议之范例。', SRC[BEN])
ev('1990 Beninese constitutional referendum', '1990年贝宁宪法公投', 'evt.election', 1990, 1990, [(BEN, 'party', '')],
   'The constitution of the Republic of Benin was approved by referendum on 2 December 1990.', '贝宁共和国宪法于1990年12月2日经公投通过。', SRC[BEN], wikidata='Q1313921')
ev('1991 Beninese presidential election', '1991年贝宁总统选举', 'evt.election', 1991, 1991, [(BEN, 'party', PH_)],
   'Soglo defeated Kérékou in the run-off of 24 March 1991, the first peaceful transfer of power by election in mainland sub-Saharan Africa.', '索格洛于1991年3月24日第二轮投票中击败克雷库，为撒哈拉以南非洲大陆首次以选举和平移交权力。', SRC[BEN], wikidata='Q4888046')
ev('2006 Beninese presidential election', '2006年贝宁总统选举', 'evt.election', 2006, 2006, [(BEN, 'party', PH_)],
   'With Kérékou and Soglo barred by age and term limits, the banker Thomas Boni Yayi won the run-off of 19 March 2006.', '克雷库与索格洛因年龄与任期限制不得参选，银行家托马斯·博尼·亚伊于2006年3月19日第二轮胜选。', SRC[BEN], wikidata='Q3559231')
ev('2016 Beninese presidential election', '2016年贝宁总统选举', 'evt.election', 2016, 2016, [(BEN, 'party', PH_)],
   'The businessman Patrice Talon defeated Prime Minister Lionel Zinsou in the run-off of 20 March 2016.', '商人帕特里斯·塔隆于2016年3月20日第二轮投票中击败总理利奥内尔·津苏。', SRC[BEN], wikidata='Q21575032')
ev('2025 Beninese coup attempt', '2025年贝宁政变图谋', 'evt.coup', 2025, 2025, [(BEN, 'affected', '')],
   'Soldiers led by Lieutenant-Colonel Pascal Tigri announced Talon\'s removal on state television (7 December 2025); loyal troops with Nigerian air support put the attempt down within hours.',
   '帕斯卡尔·蒂格里中校率领之士兵于国家电视台宣布罢黜塔隆（2025年12月7日）；忠诚部队在尼日利亚空中支援下于数小时内平息之。', SRCN[BEN], wikidata='Q137266485')
ev('2026 Beninese presidential election', '2026年贝宁总统选举', 'evt.election', 2026, 2026, [(BEN, 'party', '')],
   'Finance Minister Romuald Wadagni, Talon\'s chosen successor, won about 94% of the vote on 12 April 2026 against Paul Hounkpè and was sworn in on 24 May 2026.', '塔隆选定之继任者、财政部长罗穆亚尔德·瓦达尼于2026年4月12日以约94%得票击败保罗·洪克佩，5月24日宣誓就职。', SRCN[BEN], wikidata='Q106747008')
# Nigeria and Biafra
ev('Independence of Nigeria', '尼日利亚独立', 'evt.independence', 1960, 1960, [(NGF, 'party', ST_), (GBR, 'party', '')],
   'The Colony and Protectorate of Nigeria became independent within the Commonwealth on 1 October 1960, with Balewa as prime minister.', '尼日利亚殖民地与保护地于1960年10月1日在英联邦内独立，巴勒瓦任总理。', SRC[NGF])
ev('Proclamation of the Federal Republic of Nigeria', '尼日利亚联邦共和国宣告成立', 'evt.constitution', 1963, 1963, [(NGF, 'affected', EN_), (NGA, 'party', ST_)],
   'The republican constitution took effect on 1 October 1963, with Azikiwe as president and Balewa remaining prime minister.', '共和宪法于1963年10月1日生效，阿齐基韦任总统，巴勒瓦续任总理。', SRC[NGA])
ev('1966 Nigerian coup d\'état', '1966年尼日利亚政变', 'evt.coup', 1966, 1966, [(NGA, 'party', PH_)],
   'Majors led by Chukwuma Nzeogwu killed Prime Minister Balewa and the premiers of the North and West (15 January 1966); General Aguiyi-Ironsi put down the plotters and took power.',
   '楚库马·恩泽奥古等少校杀害巴勒瓦总理及北区与西区总理（1966年1月15日）；阿吉伊-伊龙西将军平定政变者并掌权。', SRC[NGA], wikidata='Q16205928')
ev('1966 Nigerian counter-coup', '1966年尼日利亚反政变', 'evt.coup', 1966, 1966, [(NGA, 'party', '')],
   'Northern officers killed Aguiyi-Ironsi (29 July 1966) and made Yakubu Gowon head of state; massacres of Igbo in the north followed.', '北方军官杀害阿吉伊-伊龙西（1966年7月29日），拥戈翁为国家元首；北方随即发生屠杀伊博人事件。', SRC[NGA], wikidata='Q16908992')
ev('Aburi Accord', '阿布里协议', 'evt.treaty', 1967, 1967, [(NGA, 'party', '')],
   'Meeting at Aburi in Ghana (4–5 January 1967), Gowon and Ojukwu agreed on a loose confederation of the regions; the two sides read it differently and it was never carried out.', '戈翁与奥朱古于加纳阿布里会晤（1967年1月4—5日），同意各区松散之邦联；双方解读不一，终未实行。', SRC[NGA], wikidata='Q4670660')
ev('Biafran declaration of independence', '比夫拉宣布独立', 'evt.independence', 1967, 1967, [(BIA, 'party', ST_), (NGA, 'affected', '')],
   'After Gowon divided the regions into twelve states, Ojukwu proclaimed the Eastern Region the independent Republic of Biafra (30 May 1967).', '戈翁将各区分为十二州后，奥朱古宣布东区为独立之比夫拉共和国（1967年5月30日）。', BF_SRC)
ev('Nigerian Civil War', '尼日利亚内战', 'evt.civil_war', 1967, 1970, [(NGA, 'party', PH_), (BIA, 'party', '')],
   'Federal troops invaded Biafra (6 July 1967), took Enugu, Port Harcourt and Umuahia and blockaded the enclave; famine killed perhaps one to two million people before Biafra surrendered (15 January 1970).',
   '联邦军攻入比夫拉（1967年7月6日），攻取埃努古、哈科特港与乌穆阿希亚并封锁飞地；比夫拉投降（1970年1月15日）前饥荒或致一百万至二百万人死亡。', SRC[NGA], wikidata='Q829875')
ev('Surrender of Biafra', '比夫拉投降', 'evt.annexation', 1970, 1970, [(BIA, 'affected', EN_), (NGA, 'party', '')],
   'After Ojukwu fled, Philip Effiong announced the end of the secession (12 January 1970) and surrendered at Lagos (15 January); Gowon declared "no victor, no vanquished".', '奥朱古出逃后，菲利普·埃芬宣布结束分离（1970年1月12日）并于拉各斯投降（1月15日）；戈翁宣布“无胜者，无败者”。', BF_SRC)
ev('1975 Nigerian coup d\'état', '1975年尼日利亚政变', 'evt.coup', 1975, 1975, [(NGA, 'party', '')],
   'Officers deposed Gowon while he was at an OAU summit in Kampala (29 July 1975) and installed Murtala Muhammed.', '军官趁戈翁出席坎帕拉非统组织峰会时将其推翻（1975年7月29日），拥立穆尔塔拉·穆罕默德。', SRC[NGA], wikidata='Q66741952')
ev('1979 Nigerian presidential election', '1979年尼日利亚总统选举', 'evt.election', 1979, 1979, [(NGA, 'party', PH_)],
   'Shehu Shagari of the NPN won the election of 11 August 1979 and took office on 1 October under the new presidential constitution.', '尼日利亚国民党之谢胡·沙加里赢得1979年8月11日选举，10月1日依新总统制宪法就职。', SRC[NGA], wikidata='Q7033048')
ev('1983 Nigerian coup d\'état', '1983年尼日利亚政变', 'evt.coup', 1983, 1983, [(NGA, 'party', PH_)],
   'The army overthrew Shagari (31 December 1983) and installed Major-General Muhammadu Buhari at the head of the Supreme Military Council.', '军队推翻沙加里（1983年12月31日），拥立穆罕默杜·布哈里少将领导最高军事委员会。', SRC[NGA], wikidata='Q23540878')
ev('1985 Nigerian coup d\'état', '1985年尼日利亚政变', 'evt.coup', 1985, 1985, [(NGA, 'party', '')],
   'General Ibrahim Babangida deposed Buhari in a palace coup (27 August 1985) and took the title of president.', '易卜拉欣·巴班吉达将军以宫廷政变推翻布哈里（1985年8月27日），自称总统。', SRC[NGA], wikidata='Q65122502')
ev('1993 Nigerian presidential election', '1993年尼日利亚总统选举', 'evt.election', 1993, 1993, [(NGA, 'party', '')],
   'Moshood Abiola won the election of 12 June 1993, widely seen as Nigeria\'s freest; Babangida annulled it and handed over to an Interim National Government under Shonekan (26 August).',
   '莫舒德·阿比奥拉赢得1993年6月12日选举，被普遍视为尼日利亚最自由之选举；巴班吉达宣布其无效，并交权于肖内坎领导之临时国民政府（8月26日）。', SRC[NGA], wikidata='Q7033051')
ev('1993 Nigerian coup d\'état', '1993年尼日利亚政变', 'evt.coup', 1993, 1993, [(NGA, 'party', PH_)],
   'General Sani Abacha forced Shonekan to resign (17 November 1993), dissolved the democratic institutions and formed the Provisional Ruling Council.', '萨尼·阿巴查将军迫使肖内坎辞职（1993年11月17日），解散民主机构并组成临时执政委员会。', SRC[NGA], wikidata='Q85726877')
ev('1999 Nigerian presidential election', '1999年尼日利亚总统选举', 'evt.election', 1999, 1999, [(NGA, 'party', PH_)],
   'Olusegun Obasanjo of the PDP won the election of 27 February 1999 and took office on 29 May under the new constitution, ending military rule.', '人民民主党之奥卢塞贡·奥巴桑乔赢得1999年2月27日选举，5月29日依新宪法就职，结束军人统治。', SRC[NGA], wikidata='Q1603123')
ev('Boko Haram insurgency', '博科圣地叛乱', 'evt.civil_war', 2009, '', [(NGA, 'party', '')],
   'After its leader Mohammed Yusuf was killed (July 2009), Boko Haram waged war on the state in the north-east; it split in 2016 between Shekau\'s faction and ISWAP; tens of thousands have died and millions fled (X1361).',
   '其领袖穆罕默德·优素福遇害（2009年7月）后，博科圣地于东北部对国家作战；2016年分裂为谢考派与伊斯兰国西非省；数万人死亡，数百万人流离（X1361）。', SRC[NGA], wikidata='Q1569328')
ev('Chibok schoolgirls kidnapping', '奇博克女学生绑架案', 'evt.mass_atrocity', 2014, 2014, [(NGA, 'affected', '')],
   'Boko Haram abducted 276 schoolgirls from Chibok in Borno State (14–15 April 2014); many were held for years.', '博科圣地于博尔诺州奇博克绑架276名女学生（2014年4月14—15日）；多人被扣押多年。', SRC[NGA], wikidata='Q16725863')
ev('2015 West African offensive', '2015年西非攻势', 'evt.war', 2015, 2015, [(NGA, 'party', '')],
   'Nigerian, Chadian, Nigerien and Cameroonian forces drove Boko Haram from the towns it held, retaking Gwoza (27 March 2015) and ending its proclaimed caliphate.', '尼日利亚、乍得、尼日尔与喀麦隆部队将博科圣地逐出所据城镇，收复格沃扎（2015年3月27日），终结其宣布之哈里发国。', IS_SRC, wikidata='Q19893709')
ev('2015 Nigerian general election', '2015年尼日利亚大选', 'evt.election', 2015, 2015, [(NGA, 'party', '')],
   'Muhammadu Buhari of the APC defeated President Jonathan (28–29 March 2015), the first time an incumbent lost a Nigerian presidential election.', '全体进步大会党之穆罕默杜·布哈里击败乔纳森总统（2015年3月28—29日），为尼日利亚总统选举中首次在任者落败。', SRC[NGA], wikidata='Q18205072')

# ------------------------------------------------------------------ 9. records (exclusions.csv): C083 tested (D2 a)
X_NEW = []
X_NEW.append(d.add_exclusion(
    name_en='Boko Haram\'s proclaimed caliphate (2014–2015) and ISWAP (from 2015)', name_zh='博科圣地宣布之哈里发国（2014—2015年）与伊斯兰国西非省（2015年起）',
    start=2014, end='', region_id='reg.west_africa', outcome='i3', related_polity_id=NGA, source=IS_SRC, start_precision='', end_precision='',
    reason_en='S297 C083 tested (S311 D2 a). Shekau declared Gwoza part of an Islamic caliphate (24 August 2014) and his fighters held about 50,000 km² '
    'of Borno, Yobe and Adamawa by January 2015, but the regional offensive retook the towns by March 2015 (Gwoza 27 March): about seven months, '
    'under the year of I3. Shekau pledged allegiance to the Islamic State (March 2015) and the group became its West Africa Province; ISWAP (from '
    'the split of 2016) proclaims no state of its own and counts itself a province of the Islamic State (P01998, whose note treats its provinces '
    'as affiliates, not its territory). It taxes and judges in the countryside of northern Borno and on the islands of Lake Chad, but beside '
    'Nigerian and allied garrisons and "despite not fully controlling the areas where it is present" (enwiki): guerrilla zones, not a frontier '
    '(the v1.57 note; S151 R6 a). Re-checked with the insurgent polities at the Stage 3 close.',
    reason_zh='S297 C083已检验（S311 D2 a）。谢考宣布格沃扎为伊斯兰哈里发国之一部（2014年8月24日），其武装至2015年1月据有博尔诺、约贝与阿达马瓦约五万平方公里，然地区攻势于2015年3月'
    '收复诸城（格沃扎3月27日）：约七个月，未及I3之一年。谢考效忠伊斯兰国（2015年3月），该组织成为其西非省；伊斯兰国西非省（2016年分裂起）未宣布自身国家，自视为伊斯兰国（P01998，'
    '其注视诸省为附属而非其领土）之一省。其于博尔诺北部乡间与乍得湖诸岛征税、审判，然与尼日利亚及盟军驻军并存，且“未完全控制其活动地区”（英文维基）：为游击区而非边界（v1.57注；'
    'S151 R6 a）。于第三阶段收尾时随叛乱政体一并复核。'))

# ------------------------------------------------------------------ 10. administrations (W10): Togoland, Dahomey, the Ouidah fort, the Nigerian colonies
FRS = lambda a, b: ';'.join(p for p, (s, e) in FR.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, cert, nen, nzh, q in [
        ('German Togoland (1884–1914)', '德属多哥兰（1884—1914年）', 'protectorate', 1884, 1914, GER, 'TGO;GHA', C,
         'The German protectorate declared by Nachtigal on 5 July 1884 (under Kamerun to 1891), extended inland to about 90,400 km², a model colony for its finances, with Lomé the capital from 1897; overrun by British and French troops (August 1914).',
         '纳赫蒂加尔于1884年7月5日宣布之德国保护地（至1891年隶属喀麦隆），向内陆扩展至约90400平方公里，以财政自给号为模范殖民地，1897年起以洛美为首府；1914年8月为英法军队攻占。', 'Q161062'),
        ('French Togoland (1914–1960)', '法属多哥（1914—1960年）', 'mandate', 1914, 1960, FRS(1914, 1960), 'TGO', C,
         'The French zone of German Togo, occupied in August 1914 and partitioned with Britain (27 December 1916), a League of Nations mandate (1922) joined to Dahomey in 1935–1937, a UN trust territory (1946) and an autonomous republic (1956), until independence (27 April 1960).',
         '德属多哥之法国占领区，1914年8月占领，1916年12月27日与英国分治，国际联盟委任统治地（1922年），1935—1937年并入达荷美管理，联合国托管领土（1946年）与自治共和国（1956年），至独立（1960年4月27日）止。', 'Q797214'),
        ('French Dahomey (1882–1960)', '法属达荷美（1882—1960年）', 'colony', 1882, 1960, FRS(1882, 1960), 'BEN', C,
         'The French protectorate over Porto-Novo (14 April 1882) and Cotonou, the French Establishments of the Gulf of Benin (1886), the conquest of the Kingdom of Dahomey (1892–1894) and the colony of Dahomey and dependencies (1894), part of French West Africa (1899), an overseas territory (1946) and an autonomous republic (December 1958), until independence (1 August 1960).',
         '法国对波多诺伏（1882年4月14日）与科托努之保护，贝宁湾法国属地（1886年），征服达荷美王国（1892—1894年）与达荷美及其属地殖民地（1894年），属法属西非（1899年），海外领地（1946年）与自治共和国（1958年12月），至独立（1960年8月1日）止。', 'Q797505'),
        ('Fort of São João Baptista de Ajudá (1721–1961)', '维达圣若昂·巴蒂斯塔堡（1721—1961年）', 'colony', 1721, 1961, ';'.join((POR, PORR)), 'BEN', C,
         'The Portuguese fort at Ouidah (Whydah), built in 1721 for the slave trade under Brazil to 1822, abandoned for long periods and reoccupied in 1865, kept by Portugal inside French Dahomey until Dahomey annexed it (1 August 1961).',
         '葡萄牙于维达之堡垒，1721年为奴隶贸易而建，至1822年隶属巴西，长期废弃，1865年重新占据，于法属达荷美境内为葡萄牙所保有，至达荷美吞并之（1961年8月1日）止。', 'Q1969968'),
        ('Lagos Colony (1861–1906)', '拉各斯殖民地（1861—1906年）', 'colony', 1861, 1906, GBR, 'NGA', C,
         'Lagos annexed under the threat of force on 6 August 1861 and declared a colony (5 March 1862), administered with Sierra Leone and the Gold Coast at times, with a protectorate over Yorubaland from the 1890s; merged into Southern Nigeria (1 May 1906).',
         '1861年8月6日以武力威胁吞并拉各斯，1862年3月5日宣布为殖民地，曾与塞拉利昂及黄金海岸合治，1890年代起兼有对约鲁巴兰之保护地；1906年5月1日并入南尼日利亚。', 'Q472146'),
        ('Niger Coast Protectorate (1884–1900)', '尼日尔海岸保护地（1884—1900年）', 'protectorate', 1884, 1900, GBR, 'NGA', C,
         'The Oil Rivers Protectorate over the delta and Calabar (1884, confirmed at the Berlin Conference), renamed the Niger Coast Protectorate (12 May 1893), merged into Southern Nigeria (1 January 1900).',
         '对三角洲与卡拉巴尔之油河保护地（1884年，经柏林会议确认），1893年5月12日更名尼日尔海岸保护地，1900年1月1日并入南尼日利亚。', 'Q2566427'),
        ('Royal Niger Company territories (1886–1900)', '皇家尼日尔公司领地（1886—1900年）', 'protectorate', 1886, 1900, GBR, 'NGA', C,
         'The territories on the lower Niger and Benue governed under a royal charter (10 July 1886) by the Royal Niger Company of George Goldie from Asaba, until the charter was surrendered (1 January 1900).',
         '依皇家特许状（1886年7月10日）由乔治·戈尔迪之皇家尼日尔公司自阿萨巴治理之尼日尔河下游与贝努埃河领地，至交还特许状（1900年1月1日）止。', 'Q1806380'),
        ('Northern Nigeria Protectorate (1900–1914)', '北尼日利亚保护地（1900—1914年）', 'protectorate', 1900, 1914, GBR, 'NGA', C,
         'The protectorate formed from the company\'s northern territories (1 January 1900), which conquered the Sokoto Caliphate and Borno (1902–1903) and ruled through the emirs under Lugard, until amalgamation (1 January 1914).',
         '由公司北部领地组成之保护地（1900年1月1日），征服索科托哈里发国与博尔诺（1902—1903年），卢加德治下经埃米尔间接统治，至合并（1914年1月1日）止。', 'Q585408'),
        ('Southern Nigeria (1900–1914)', '南尼日利亚（1900—1914年）', 'protectorate', 1900, 1914, GBR, 'NGA', C,
         'The Southern Nigeria Protectorate (1 January 1900) from the Niger Coast Protectorate and the company\'s southern territories, the Colony and Protectorate of Southern Nigeria with Lagos (1 May 1906), until amalgamation (1 January 1914).',
         '由尼日尔海岸保护地与公司南部领地组成之南尼日利亚保护地（1900年1月1日），1906年5月1日与拉各斯合为南尼日利亚殖民地与保护地，至合并（1914年1月1日）止。', 'Q2062030'),
        ('Colony and Protectorate of Nigeria (1914–1960)', '尼日利亚殖民地与保护地（1914—1960年）', 'colony', 1914, 1960, GBR, 'NGA', C,
         'The amalgamation of Northern and Southern Nigeria under Lugard (1 January 1914), with the British Cameroons administered with it from 1916 (G14), regions with responsible government from 1951, the autonomous Federation of Nigeria (1954), until independence (1 October 1960).',
         '卢加德治下北、南尼日利亚合并（1914年1月1日），1916年起兼管英属喀麦隆（G14），1951年起各区实行责任政府，1954年为自治之尼日利亚联邦，至独立（1960年10月1日）止。', 'Q2046345')]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, **kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-29)
for pid_, name, rel_, q, nen, nzh in [
        (TGO, 'Togo', 'same', 'Q945', 'Snapshots 1960 (56.5) and 1961 to 2024 (56.3)', '快照1960年（56.5）与1961—2024年（56.3）'),
        (DAH, 'Republic of Benin', 'part', 'Q962', 'One layer 1961 to 2024 (117.6) for the three Beninese polities; the data starts in 1960 (date_check)', '1961—2024年单一图层（117.6）涵盖三个贝宁政体；本数据始于1960年（date_check）'),
        (PRB, 'Republic of Benin', 'part', 'Q962', 'Part of the layer 1961 to 2024 (117.6)', '属1961—2024年图层（117.6）之一部'),
        (BEN, 'Republic of Benin', 'same', 'Q962', 'The layer 1961 to 2024 (117.6), which also covers Dahomey and the People\'s Republic', '1961—2024年图层（117.6），亦涵盖达荷美与人民共和国'),
        (NGF, 'Federal Republic of Nigeria', 'part', 'Q1033', 'The layer from 1961 (910.8) covers the realm\'s last years; the data starts in 1960 (date_check)', '1961年起之图层（910.8）涵盖王国末年；本数据始于1960年（date_check）'),
        (NGA, 'Federal Republic of Nigeria', 'same', 'Q1033', 'Snapshots 1961 to 1968 (910.8) and 1969 to 2024 (911.1); the republic starts in 1963 (date_check); no Biafra layer', '快照1961—1968年（910.8）与1969—2024年（911.1）；共和国始于1963年（date_check）；无比夫拉图层')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11b. flags (§7c): the national flags, adopted by law
FLG = [
    (TGO, 1960, '', 'Flag of Togo.svg', 'Flag of Togo', '多哥国旗', 'official', 'Five green and yellow stripes with a white star on a red canton, designed by Paul Ahyi and adopted on 27 April 1960 (enwiki "Flag of Togo").',
     '五道绿黄条纹，红色左上角饰白星，保罗·阿伊设计，1960年4月27日采用（英文维基《多哥国旗》）。'),
    (DAH, 1960, 1975, 'Flag of Benin.svg', 'Flag of Dahomey', '达荷美国旗', 'official', 'Green at the hoist with yellow over red, adopted on 16 November 1959 and used until 1975 (enwiki "Flag of Benin"; WorldStatesmen).',
     '旗杆侧绿色，余为黄红上下，1959年11月16日采用，沿用至1975年（英文维基《贝宁国旗》；WorldStatesmen）。'),
    (PRB, 1975, 1990, 'Flag of Benin (1975–1990).svg', 'Flag of the People\'s Republic of Benin', '贝宁人民共和国国旗', 'official', 'A green field with a red star in the canton (30 November 1975–1 August 1990).',
     '绿底，左上角饰红星（1975年11月30日至1990年8月1日）。'),
    (BEN, 1990, '', 'Flag of Benin.svg', 'Flag of Benin', '贝宁国旗', 'official', 'The flag of 1959, restored on 1 August 1990.', '1959年之国旗，1990年8月1日恢复。'),
    (NGF, 1960, 1963, 'Flag of Nigeria.svg', 'Flag of Nigeria', '尼日利亚国旗', 'official', 'Green, white and green, designed by Taiwo Akinkunmi and adopted at independence (1 October 1960).', '绿白绿三色，泰沃·阿金昆米设计，独立时采用（1960年10月1日）。'),
    (NGA, 1963, '', 'Flag of Nigeria.svg', 'Flag of Nigeria', '尼日利亚国旗', 'official', 'The flag of 1960, kept by the republic.', '1960年之国旗，共和国沿用。'),
    (BIA, 1967, 1970, 'Flag of Biafra.svg', 'Flag of Biafra', '比夫拉国旗', 'official', 'Red, black and green with a rising sun, adopted at the proclamation (30 May 1967; enwiki infobox).', '红黑绿三色饰旭日，宣布成立时采用（1967年5月30日；英文维基信息框）。')]
for pid_, s_, e_, fn, nen_, nzh_, evd, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence=evd, source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=C, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S308–S310.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
POOR = g('D', 'A poor economy dependent on France.', '依赖法国之贫穷经济。')
RT = {
  TGO: [CC(g('C', 'Cocoa, coffee and phosphates under austerity.', '紧缩下之可可、咖啡与磷酸盐。'), g('D', 'A tiny army of a few hundred.', '仅数百人之微小军队。'), OR, OR,
           g('C', 'An elected government turning authoritarian.', '转向威权之民选政府。'), OR),
        CC(OR, g('D', 'Could not stop a handful of veterans.', '不能阻止少数退伍兵。'), OR, OR, g('D', 'Opposition banned, then a coup.', '取缔反对派，继而政变。'), g('D', 'Arrests and exile of opponents.', '逮捕与流放反对者。')),
        CC(OR, OR, OR, OR, g('C', 'A fragile coalition of all parties.', '脆弱之各党联合。'), OR),
        CC(OR, OR, OR, OR, JUN, OR),
        CC(g('C', 'Phosphate boom, then debt.', '磷酸盐繁荣，继而负债。'), OR, OR, OR, g('D', 'Personal one-party rule.', '一党个人统治。'), g('D', 'Repression and a personality cult.', '镇压与个人崇拜。')),
        CC(g('D', 'Aid suspended and decline.', '援助中止与衰退。'), OR, OR, OR, g('D', 'Rigged elections under a strongman.', '强人治下之舞弊选举。'), g('D', 'Political violence and exile.', '政治暴力与流亡。')),
        CC(g('C', 'Lomé a port and banking hub.', '洛美成为港口与银行中心。'), OR, OR, OR, g('D', 'Dynastic rule and contested elections.', '王朝式统治与有争议之选举。'), OR),
        CC(g('C', 'Growth led by the port of Lomé.', '洛美港带动增长。'), OR, OR, OR, g('D', 'Power entrenched without term limits.', '不受任期限制之巩固权力。'), OR)],
  DAH: [CC(POOR, OR, OR, OR, g('C', 'A fragile multiparty government.', '脆弱之多党政府。'), g('D', 'Bitter regional rivalry of three leaders.', '三位领袖之激烈地区对立。')),
        CC(POOR, OR, OR, OR, g('D', 'A single state party.', '单一国家政党。'), g('D', 'The opposition leader jailed.', '反对派领袖入狱。')),
        CC(POOR, OR, OR, OR, JUN, OR),
        CC(POOR, OR, OR, OR, g('D', 'A one-party diarchy that deadlocked.', '陷入僵局之一党二元共治。'), g('D', 'Regional rivalry.', '地区对立。')),
        CC(POOR, OR, OR, OR, JUN, OR),
        CC(g('D', 'Austerity in a bankrupt state.', '破产国家之紧缩。'), OR, OR, OR, g('D', 'A civilian appointed by the army.', '军队任命之文官。'), OR),
        CC(POOR, OR, OR, OR, JUN, g('D', 'Election violence.', '选举暴力。')),
        CC(POOR, OR, OR, OR, g('C', 'A rotating council that kept peace.', '维持和平之轮值委员会。'), OR),
        CC(POOR, OR, OR, OR, JUN, OR)],
  PRB: [CC(g('D', 'State banks collapsed and salaries went unpaid.', '国营银行崩溃，工资拖欠。'), OR, OR, OR, g('D', 'A military-led Marxist party-state.', '军人主导之马克思主义党国。'),
           g('D', 'Political prisoners and exile.', '政治犯与流亡。'))],
  BEN: [CC(g('D', 'A bankrupt state under reform.', '改革中之破产国家。'), OR, OR, OR, g('B', 'The model National Conference.', '典范之全国会议。'), OR),
        CC(g('C', 'Recovery on cotton and the port.', '依棉花与港口恢复。'), OR, OR, OR, g('B', 'Repeated peaceful alternation.', '多次和平轮替。'), g('C', 'Civil liberties widely respected.', '公民自由普遍受尊重。')),
        CC(g('C', 'Steady growth on cotton and transit trade.', '依棉花与转口贸易稳定增长。'), OR, OR, OR, g('B', 'Term limits respected.', '遵守任期限制。'), OR),
        CC(g('B', 'Fast growth and fiscal reform.', '快速增长与财政改革。'), g('D', 'Jihadist attacks in the north.', '北部圣战攻击。'), OR, OR, g('C', 'Opposition excluded from elections.', '反对派被排除于选举。'), OR)],
  NGF: [CC(g('C', 'Cocoa, groundnuts and palm oil; oil beginning.', '可可、花生与棕榈油；石油起步。'), OR, g('B', 'A lively press and literature.', '活跃之报刊与文学。'), OR,
           g('C', 'Federal parliamentary rule under regional strain.', '承受地区压力之联邦议会统治。'), OR)],
  NGA: [CC(g('C', 'Agricultural exports and early oil.', '农产品出口与早期石油。'), OR, g('B', 'Achebe, Soyinka and the Ibadan school.', '阿契贝、索因卡与伊巴丹学派。'), OR,
           g('D', 'Rigged elections and regional violence.', '舞弊选举与地区暴力。'), g('D', 'Ethnic polarisation.', '族群两极化。')),
        CC(g('D', 'War economy and blockade.', '战争经济与封锁。'), g('B', 'Raised a 250,000-man army and won the war.', '组建二十五万大军并赢得战争。'), OR, OR, JUN,
           g('D', 'Pogroms and famine in the east.', '东部之屠杀与饥荒。')),
        CC(g('B', 'Oil boom and OPEC membership.', '石油繁荣与加入欧佩克。'), g('B', 'The largest army in black Africa.', '黑非洲最大之军队。'), g('B', 'FESTAC 77 in Lagos.', '拉各斯第二届世界黑人艺术节。'), OR,
           g('C', 'A junta that handed power to civilians.', '还政于民之军政府。'), g('C', 'Reconciliation after the war.', '战后和解。')),
        CC(g('D', 'Oil glut and corruption.', '石油过剩与腐败。'), OR, OR, OR, g('C', 'An elected but corrupt republic.', '民选然腐败之共和国。'), g('D', 'Mass expulsion of aliens.', '大规模驱逐外侨。')),
        CC(g('D', 'Structural adjustment and decline.', '结构调整与衰退。'), g('B', 'Led ECOMOG in Liberia.', '领导西非维和部队入利比里亚。'), g('B', 'Soyinka\'s Nobel Prize (1986).', '索因卡获诺贝尔奖（1986年）。'), OR,
           g('D', 'Military rule and an annulled election.', '军人统治与被宣告无效之选举。'), OR),
        CC(g('D', 'Plunder and sanctions.', '掠夺与制裁。'), g('B', 'ECOMOG in Sierra Leone.', '西非维和部队入塞拉利昂。'), OR, OR, g('D', 'Abacha\'s dictatorship.', '阿巴查之独裁。'),
           g('D', 'Execution of Ken Saro-Wiwa.', '处决肯·萨罗-维瓦。')),
        CC(g('B', 'Africa\'s largest economy at times.', '一度为非洲最大经济体。'), g('C', 'Insurgency and banditry unchecked.', '叛乱与盗匪未能遏止。'), g('A', 'Nollywood and Afrobeats with world reach.', '影响遍及世界之瑙莱坞与非洲节拍。'), OR,
           g('C', 'Alternation at the polls, weak institutions.', '选举轮替，制度薄弱。'), g('D', 'Boko Haram, kidnapping and poverty.', '博科圣地、绑架与贫困。'))],
  BIA: [CC(g('D', 'Blockade and famine.', '封锁与饥荒。'), g('C', 'Held out thirty months against larger forces.', '以寡敌众坚守三十个月。'), OR, g('C', 'Improvised refineries and weapons.', '自制炼油厂与武器。'),
           g('D', 'Military rule in wartime.', '战时军人统治。'), g('D', 'Famine killed perhaps a million.', '饥荒或致百万人死亡。'))]}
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('new polities', NEW, '| events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
