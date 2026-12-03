"""S295 — S3-G12-B11: the Maghreb from 1912 — the Kingdom of Morocco (P01151), the People's Democratic Republic of Algeria (P01191),
the Kingdom of Tunisia (P01148), the Republic of Tunisia (P01154) and the Sahrawi Arab Democratic Republic (P01264); the Republic of the
Rif (S284 C088) added; al-Raisuni 1912–1925 and al-Hiba at Kerdous (carried from S292) recorded; administrations (W10) of French Algeria
(1830–1962), the protectorates of Tunisia and Morocco, the Tangier zone, the Spanish Sahara and Ifni, Mauritanian and Moroccan Western
Sahara. Standards v1.59.
Every ruler row checked against English Wikipedia (the lists named in the sources; read in the built-in browser through the API,
2026-11-24) and against WorldStatesmen ("Morocco", "Algeria", "Tunisia", "Western Sahara"; built-in browser). Office changes after June
2026 checked by web search (the Moroccan head of government of 29 September 2026).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, one added polity, administrations (W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-24) flags (§7c: the five national flags and the Rif's) and ratings (rubric v2.1).
PROPOSED 2026-11-24 (S295). Report notes/sessions/2026-11-24-S295-G12-B11.md. Template: changes/S294_G12_B10.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Morocco 1956–1962: 'a' an autocratic monarchy until the constitution of December 1962, the three prime-minister rows of 1956–1960
     deleted (A.3; named in the phase note) | 'b' a constitutional monarchy from 1956 (the Royal Charter of 1958), the rows kept.
  D2 Algeria's government types: 'a' one-party 1962–1965 and 1976–1989, military 1965–1976 and 1992–1999, semi-presidential 1989–1992
     and from 1999 (6 phases) | 'b' one-party 1962–1989 throughout (the Revolutionary Council a phase, not a type).
  D3 Tunisia's government types: 'a' presidential 1957–1963, one-party 1963–1981 (the single legal party), presidential 1981–2011,
     provisional 2011–2014, semi-presidential 2014–2021, presidential from 2021 (7 phases), prime ministers for 1969–1981 and 2011–2021
     | 'b' presidential 1957–2011 without prime-minister rows (the single-party years a phase only).
  D4 The Republic of the Rif (C088): 'a' added 1921–1926 (an insurgent government holding territory, v1.57 I3 note) | 'b' recorded i3.
  D5 Al-Raisuni 1912–1925: 'a' recorded i3 | 'b' a polity (the Jebala under Raisuni 1913–1922).
  D6 Al-Hiba and Merebbi Rebbo at Kerdous (1912–1934): 'a' recorded i3 | 'b' recorded defer.
  D7 Western Sahara under Morocco from 1976: 'a' an administration of the Kingdom of Morocco (not counted in its area or codes) |
     'b' counted as part of Morocco (area, codes MAR;ESH), no administration.
Run from the repo root:  python changes/S295_G12_B11.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S295')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
MOR, ALG, TUK, TUR, SAD = 'P01151', 'P01191', 'P01148', 'P01154', 'P01264'
ALA, HUS, REG, MAU = 'P00845', 'P00858', 'P01416', 'P01168'
FR_B, FR_J, FR_2R, FR_2E, FR_3, FR_V, FR_4, FR_5 = 'P00949', 'P00972', 'P01001', 'P01008', 'P01033', 'P02099', 'P01115', 'P01157'
ES_R, ES_2, ES_S, GBR, ITA, GER = 'P01037', 'P01099', 'P01106', 'P00859', 'P00870', 'P01073'
TAG = ('S3-G12-B11 (S295): ', 'S3-G12-B11（S295）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    MA=('enwiki_morocco_g12b11', 'English Wikipedia, "List of heads of state of Morocco", "List of heads of government of Morocco", "Morocco", '
        '"Demographics of Morocco", "Years of Lead (Morocco)", "1971 Moroccan coup attempt", "1972 Moroccan coup attempt", "Sand War", '
        '"Green March", "Western Sahara War", "2011 Moroccan constitutional referendum", "Muhammad V of Morocco" (read through the API in the '
        'built-in browser, S295)', 'https://en.wikipedia.org/wiki/List_of_heads_of_government_of_Morocco',
        'Mohammed V sultan 30 October 1955 (second reign)–14 August 1957, king to 26 February 1961; Hassan II to 23 July 1999; Mohammed VI from '
        '23 July 1999. Heads of government: Bekkay 7 December 1955, Balafrej 12 May 1958, Ibrahim 16 December 1958–20 May 1960; direct rule by '
        'Mohammed V and Hassan II to 13 November 1963; Bahnini to 7 June 1965; direct rule by Hassan II to 7 July 1967; Benhima to 7 October '
        '1969; Ahmed Laraki to 6 August 1971; Lamrani to 2 November 1972; Osman to 22 March 1979; Bouabid to 30 November 1983; Lamrani to '
        '30 September 1986; Azzeddine Laraki to 11 August 1992; Lamrani to 25 May 1994; Filali to 4 February 1998; Youssoufi to 9 October 2002; '
        'Jettou to 19 September 2007; El Fassi to 29 November 2011; Benkirane to 17 March 2017; Othmani to 10 September 2021; Akhannouch to '
        '29 September 2026; El Mansouri from 29 September 2026. Censuses: 11.63 million (1960), 15.38 (1971), 26.07 (1994), 29.89 (2004), '
        '33.85 (2014), 36.83 (2024).'),
    WM=('worldstatesmen_morocco', 'WorldStatesmen, "Morocco" (B. Cahoon; Morocco.htm, read in the built-in browser, S295)', 'https://www.worldstatesmen.org/Morocco.htm',
        'Independent list: Muhammad V 6 November 1955–14 August 1957 (sultan), king to 26 February 1961; Hassan II to 23 July 1999; Muhammad VI. '
        'Prime ministers (President of the Council 1955–1963 and 1965–1967): the same as enwiki, with Benhima to 6 October 1969, Benkirane to '
        '5 April 2017, Othmani to 7 October 2021, Akhannouch 7 October 2021–16 October 2026, El Mansouri from 16 October 2026 (the government '
        'formed). French residents-general 28 April 1912–2 March 1956; Spanish high commissioners 3 April 1913–7 April 1956 and the khalifas; '
        'Rif Republic 18 September 1921–27 May 1926 (Abd el-Krim emir to 1 February 1923, then head of state; Ben Hajj Hatmi prime minister '
        'July 1923–27 May 1926); Tangier zone (international administration from 1 June 1925; Spanish occupation 14 June 1940–11 October 1945; '
        'reintegrated 29 October 1956); Ifni (occupied 6 April 1934, retroceded 30 June 1969); al-Hayba in rebellion 18 August–6 September 1912.'),
    AL=('enwiki_algeria_g12b11', 'English Wikipedia, "List of heads of state of Algeria", "List of heads of government of Algeria", "Algeria", '
        '"Demographics of Algeria", "National Liberation Front (Algeria)", "1965 Algerian coup d\'état", "Algerian Civil War", "Hirak (Algeria)", '
        '"Algerian War" (read through the API in the built-in browser, S295)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Algeria',
        'Farès 13 April–25 September 1962; Abbas 25 September 1962–15 September 1963; Ben Bella head of government 27 September 1962, president '
        '15 September 1963–19 June 1965; Boumediene chairman of the Revolutionary Council 19 June 1965–10 December 1976, president to 27 December '
        '1978; Bitat to 9 February 1979; Chadli to 11 January 1992; Boudiaf 14 January–29 June 1992; Kafi 2 July 1992–31 January 1994; Zéroual '
        'to 27 April 1999; Bouteflika to 2 April 2019; Bensalah 9 April–19 December 2019; Tebboune from 19 December 2019. Prime ministers: '
        'Abdelghani 8 March 1979–22 January 1984, Brahimi to 5 November 1988, Merbah to 9 September 1989. Population series 13.12 million (1966) '
        'to 46.89 (2024).'),
    WA=('worldstatesmen_algeria_g12b11', 'WorldStatesmen, "Algeria" (B. Cahoon; the heads of state and government from 1962 and the French '
        'governors; read in the built-in browser, S295)', 'https://www.worldstatesmen.org/Algeria.html',
        'Independent list: Farès president of the Provisional Executive 7 April–25 September 1962; Abbas president of the Constituent Assembly '
        '25–27 September 1962; Ben Bella president of the government 27 September 1962–17 September 1963, president to 19 June 1965; Boumedienne '
        'to 12 December 1976, president to 27 December 1978; Bitat to 9 February 1979; Chadli to 11 January 1992; the Supreme Council of State '
        '14 January 1992–31 January 1994 (Boudiaf, then Kafi from 2 July 1992); Zéroual (state president to 27 November 1995) to 27 April 1999; '
        'Bouteflika to 3 April 2019; Bensalah (acting to 9 April) to 19 December 2019; Tebboune. Prime ministers with the same dates as enwiki; '
        'Ghrieb from 28 August 2025. FLN "1962-1989 only legal party".'),
    TU=('enwiki_tunisia_g12b11', 'English Wikipedia, "List of heads of state of Tunisia", "List of prime ministers of Tunisia", "Kingdom of '
        'Tunisia", "Tunisia", "Demographics of Tunisia", "Bizerte crisis", "1987 Tunisian coup d\'état", "Tunisian revolution" (read through the API '
        'in the built-in browser, S295)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_Tunisia',
        'Muhammad VIII al-Amin king 20 March 1956–25 July 1957; Ben Ammar to 11 April 1956, Bourguiba prime minister to 25 July 1957; Bourguiba '
        'president 25 July 1957–7 November 1987; Ben Ali to 14 January 2011; Mebazaa interim 15 January–13 December 2011; Marzouki to 31 December '
        '2014; Essebsi to 25 July 2019; Ennaceur interim to 23 October 2019; Saied. Prime ministers: office vacant 1957–1969; Ladgham 7 November '
        '1969, Nouira 2 November 1970, Mzali 23 April 1980–8 July 1986, Sfar, Ben Ali, Baccouche, Karoui, Ghannouchi 17 November 1999–27 February '
        '2011, Essebsi to 24 December 2011, Jebali to 13 March 2013, Laarayedh to 29 January 2014, Jomaa to 6 February 2015, Essid to 27 August '
        '2016, Chahed to 27 February 2020, Fakhfakh to 2 September 2020, Mechichi to 25 July 2021, Bouden 11 October 2021, Hachani, Madouri, '
        'Zaafarani from 21 March 2025. Population series 3.93 million (1956) and after.'),
    WT=('worldstatesmen_tunisia_g12b11', 'WorldStatesmen, "Tunisia" (B. Cahoon; the beys, presidents, prime ministers and residents-general; read in '
        'the built-in browser, S295)', 'https://www.worldstatesmen.org/Tunisia.html',
        'Independent list: Muhammad VIII al-Amin 15 May 1943–25 July 1957; presidents with the same dates (Ben Ali to 15 January 2011, '
        'Ghannouchi nominally 14–15 January 2011); prime ministers Ben Ammar 7 August 1954–11 April 1956, Bourguiba to 25 July 1957, Ladgham '
        '19 October 1969–2 November 1970, Nouira to 23 April 1980, Mzali to 8 July 1986 … Mechichi to 25 July 2021, vacant to 11 October 2021, '
        'Zaafarani Zenzari from 21 March 2025. Party notes: Neo-Destour "1963-1964 only legal party", PSD "1964-1981 only legal party". French '
        'resident ministers and residents-general 12 May 1881–20 March 1956 (Esteva under Vichy to 7 May 1943).'),
    SA=('enwiki_sadr_g12b11', 'English Wikipedia, "Sahrawi Arab Democratic Republic", "Prime Minister of the Sahrawi Arab Democratic Republic", '
        '"Bouchraya Hammoudi Bayoun", "Free Zone (region)", "Western Sahara War", "Spanish Sahara", "Tiris al-Gharbiyya" (read through the API in '
        'the built-in browser, S295)', 'https://en.wikipedia.org/wiki/Sahrawi_Arab_Democratic_Republic',
        'Proclaimed at Bir Lehlou 27 February 1976; "officially a one-party semi-presidential republic"; the president is the secretary-general of '
        'the Polisario Front (Brahim Ghali), the prime minister Bouchraya Hammoudi Bayoun (from 13 January 2020); provisional capital Tifariti '
        'from 27 February 2008, administration in the Tindouf camps; controls about 90,000 km² east of the berm.'),
    WW=('worldstatesmen_western_sahara', 'WorldStatesmen, "Western Sahara" (B. Cahoon; the Spanish governors and the SADR; read in the built-in '
        'browser, S295)', 'https://www.worldstatesmen.org/Western_Sahara.html',
        'Independent list: SADR proclaimed 27 February 1976; Mohamed Abdelaziz chairman of the Revolutionary Command Council 30 August 1976, '
        'president 16 October 1982–31 May 2016; Khatri Addouh acting to 12 July 2016; Ibrahim Ghali from 12 July 2016. Prime ministers: Beiba '
        '16 August 1988–18 September 1993, Bayun 19 September 1993–8 September 1995, Beiba to 10 February 1999, Bayun to 29 October 2003, Taleb '
        'Omar to 4 February 2018, Akeik to 13 January 2020, Bayun from 13 January 2020. Spanish protectorate on the coast 26 December 1884; '
        'Spanish West Africa 20 July 1946; overseas province 10 January 1958; administration ended 26 February 1976; partition 14 April 1976; '
        'Mauritania withdrew 5 August 1979; UN-monitored ceasefire 6 September 1991–13 November 2020.'),
    RF=('enwiki_rif_g12b11', 'English Wikipedia, "Republic of the Rif", "Rif War", "Battle of Annual", "Mulai Ahmed er Raisuni", "Ahmed al-Hiba", '
        '"Jebala Tribal Confederation" (read through the API in the built-in browser, S295)', 'https://en.wikipedia.org/wiki/Republic_of_the_Rif',
        'The Rif independent 18 September 1921 (Abd el-Krim emir, a National Council of Notables); the republic formally constituted 1923 with Abd '
        'el-Krim head of state and Ben Hajj Hatmi prime minister; dissolved by Spanish and French forces 27 May 1926 (Abd el-Krim surrendered to '
        'Pétain on 26 May 1926). Raisuni: pasha of Tangier removed 1912, revolt against Spain 1913–1919, submitted to Spain September 1922, '
        'captured by Abd el-Krim January 1925, died April 1925. Al-Hiba: proclaimed sultan at Tiznit, Marrakesh 18 August–6 September 1912, '
        'driven from Taroudant January 1913, at Kerdous from 1915, died there 23 June 1919; succeeded by his brother Merebbi Rebbo.'),
    AD=('enwiki_maghreb_admin_g12b11', 'English Wikipedia, "French Algeria", "French protectorate of Tunisia", "French protectorate in Morocco", '
        '"Spanish protectorate in Morocco", "Tangier International Zone", "Spanish Sahara", "Ifni", "Ifni War", "Tiris al-Gharbiyya", "Tunisian '
        'campaign", "Operation Torch" (read through the API in the built-in browser, S295)', 'https://en.wikipedia.org/wiki/French_Algeria',
        'French Algeria 5 July 1830–5 July 1962 (departments of France from 1848); the Tunisian protectorate 12 May 1881–20 March 1956; the French '
        'protectorate in Morocco 30 March 1912–2 March 1956; the Spanish protectorate 27 November 1912–7 April 1956 (the southern zone to 1958); '
        'the Tangier zone 1924/1925–1956; the Spanish Sahara 1884–1976; Ifni occupied 1934, retroceded 1969; Tiris al-Gharbiyya 1976–1979; the '
        'Axis in Tunisia November 1942–May 1943.'),
    NW=('news_offices_2026_g12b11', 'News reports checked by web search for office changes after June 2026 (S295): Ministry of the Royal Household '
        'statement (maroc.ma), Reuters (bdnews24), AFP (Prothom Alo), Morocco World News, 29–30 September 2026 (El Mansouri appointed head of '
        'government after the election of 23 September 2026); Rio Times (October 2026: Zaafrani Zenzri prime minister of Tunisia); APS and Radio '
        'Algérie (July 2026: Ghrieb prime minister of Algeria); APS (October 2026: Bayoun prime minister of the SADR, Ghali president)',
        'https://www.maroc.ma/en/news/hm-king-appoints-fatima-ezzahra-el-mansouri-head-government-entrusts-her-forming-new-govt',
        'Independent confirmation of the offices held after the knowledge cut-off of June 2026.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCM = ';'.join((W, MA, WM))
SRCA = ';'.join((W, AL, WA))
SRCT = ';'.join((W, TU, WT))
SRCS = ';'.join((W, SA, WW))
SRCR = ';'.join((W, RF, WM))
SRCX = ';'.join((W, AD))
SRCMN = ';'.join((W, MA, WM, NW))

# ------------------------------------------------------------------ vocabulary
for pid_, f_ in [
        ('place.ajdir', dict(en='Ajdir', zh='阿杰迪尔', note_en='Village on the bay of Al Hoceima, seat of Abd el-Krim and of the Rif Republic (1921–1926)',
                             note_zh='胡塞马湾畔之村，阿卜杜·克里姆与里夫共和国之驻地（1921—1926年）', modern_en='Ajdir', modern_zh='阿杰迪尔', country='MAR')),
        ('place.bir_lehlou', dict(en='Bir Lehlou', zh='比尔赫卢', note_en='Oasis east of the Moroccan berm where the SADR was proclaimed (1976); its provisional capital to 2008',
                                  note_zh='摩洛哥沙墙以东之绿洲，撒拉威共和国于此宣布成立（1976年）；至2008年为其临时首都', modern_en='Bir Lehlou', modern_zh='比尔赫卢', country='ESH')),
        ('place.rabouni', dict(en='Rabouni', zh='拉布尼', note_en='The administrative centre of the Sahrawi refugee camps near Tindouf, Algeria, where the SADR government sits',
                               note_zh='阿尔及利亚廷杜夫附近撒拉威难民营之行政中心，撒拉威共和国政府所在', modern_en='Rabouni', modern_zh='拉布尼', country='DZA'))]:
    d.add_term('places', id=pid_, source=W, **f_)
d.add_term('ethnic_groups', id='eth.sahrawi', en='Sahrawi', zh='撒拉威人', note_en='The Hassaniya-speaking peoples of Western Sahara',
           note_zh='西撒哈拉操哈桑尼亚阿拉伯语之诸族', level='people', parent='eth.arab', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10 and short:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND = ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体变更')

# ------------------------------------------------------------------ 1. labels, spans, fields (legacy polities)
EXP = {MOR: [('1956', '')], ALG: [('1962', '')], TUK: [('1956', '1957')], TUR: [('1957', '')], SAD: [('1991', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(MOR, source=SRCM, enwiki='Morocco', wikidata='Q1028')
d.set_span(MOR, 1, start_precision='', end_precision='', certainty=C, source=SRCM,
           note_en=TAG[0] + 'The Kingdom of Morocco. France ended its protectorate by the joint declaration of 2 March 1956 and Spain its zone on 7 April '
           '1956; the Tangier zone was reintegrated on 29 October 1956, the Tarfaya strip in 1958 and Ifni in 1969. Mohammed V reigned as sultan until he '
           'took the title of king (14 August 1957). The constitution of December 1962 made the realm a constitutional monarchy, under which Hassan II '
           'ruled by decree in the state of exception of 1965–1970 and survived the coup attempts of 1971 and 1972; none of these is a break (v1.9). '
           'From the Green March and the Madrid Accords (1975) Morocco administers most of Western Sahara, whose sovereignty is disputed with the SADR '
           '(P01264); it is recorded as an administration and not counted in the area of the kingdom (S295 D7 a). The alternance government (1998), '
           'Mohammed VI\'s accession (1999) and the constitution of 2011 are phases. Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '摩洛哥王国。法国以1956年3月2日之联合声明结束其保护国，西班牙于1956年4月7日结束其占领区；丹吉尔区于1956年10月29日复归，塔尔法亚地带1958年、伊夫尼'
           '1969年复归。穆罕默德五世以苏丹在位，至1957年8月14日称王。1962年12月宪法使之成为君主立宪国，哈桑二世于1965—1970年紧急状态中以敕令统治，并历1971、1972年未遂政变；'
           '皆不构成中断（v1.9）。自绿色进军与马德里协定（1975年）起，摩洛哥管辖西撒哈拉大部，其主权与撒拉威共和国（P01264）有争议；记为行政区，不计入王国面积（S295 D7 a）。'
           '轮替政府（1998年）、穆罕默德六世即位（1999年）与2011年宪法为阶段。证据等级A（I4 v1.24）。')

d.set_polity(ALG, source=SRCA, enwiki='Algeria', wikidata='Q262', founder_en='Ahmed Ben Bella', founder_zh='艾哈迈德·本·贝拉')
d.set_span(ALG, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The People\'s Democratic Republic of Algeria. Independence after the war against France, on the Évian Accords (18 March 1962) '
           'and the referendum of 1 July: proclaimed 5 July 1962. The Provisional Government (GPRA, 1958–1962) held no territory (X1184; its proclamation is '
           'not counted as a start, I3 case note S32). Ben Bella\'s FLN state, Boumediene\'s coup (1965), the single-party constitution of 1976, the multiparty '
           'constitution of 1989, the army\'s cancellation of the elections (1992) and the civil war, and the presidencies from 1999 are phases of one '
           'republic (v1.9; S295 D2 a). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '阿尔及利亚民主人民共和国。对法战争后依埃维昂协议（1962年3月18日）与7月1日公投独立：1962年7月5日宣布。临时政府（1958—1962年）无领土（X1184；'
           '其宣布不计为起始，S32之I3案例注）。本·贝拉之民族解放阵线国家、布迈丁政变（1965年）、1976年一党宪法、1989年多党宪法、军方取消选举（1992年）与内战、1999年以来诸任'
           '总统均为同一共和国之阶段（v1.9；S295 D2 a）。证据等级A（I4 v1.24）。')

d.set_polity(TUK, source=SRCT, enwiki='Kingdom of Tunisia', wikidata='Q6412669')
d.set_span(TUK, 1, start_precision='', end_precision='', certainty=C, source=SRCT,
           note_en=TAG[0] + 'The Kingdom of Tunisia. The protocol of 20 March 1956 ended the French protectorate; the Husainid bey Muhammad VIII al-Amin '
           'reigned with the title of king while Bourguiba\'s government (from 11 April 1956) and the Constituent Assembly (elected 25 March 1956) '
           'prepared the constitution, the Code of Personal Status (August 1956) among the first laws. The Constituent Assembly abolished the monarchy '
           'and proclaimed the republic (25 July 1957, P01154). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '突尼斯王国。1956年3月20日议定书结束法国保护国；侯赛因王朝贝伊穆罕默德八世·阿明以国王之衔在位，布尔吉巴政府（1956年4月11日起）与制宪议会（1956年'
           '3月25日选出）筹备宪法，个人地位法（1956年8月）为首批法律之一。制宪议会废除君主制并宣布共和（1957年7月25日，P01154）。证据等级A（I4 v1.24）。')

d.set_polity(TUR, source=SRCT, enwiki='Tunisia', wikidata='Q948')
d.set_span(TUR, 1, start_precision='', end_precision='', certainty=C, source=SRCT,
           note_en=TAG[0] + 'The Tunisian Republic, proclaimed by the Constituent Assembly (25 July 1957, R1). Bourguiba\'s presidency under the constitution '
           'of 1959, the single-party years of the Neo-Destour and the Destourian Socialist Party (1963–1981), Ben Ali\'s takeover (1987), the '
           'revolution (2011), the constitutions of 2014 and 2022 and Saied\'s exceptional measures of 25 July 2021 are phases of the same republic '
           '(v1.9; S295 D3 a). Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '突尼斯共和国，由制宪议会宣布（1957年7月25日，R1）。1959年宪法下布尔吉巴之总统任期、新宪政党与宪政社会党之一党年代（1963—1981年）、本·阿里掌权'
           '（1987年）、革命（2011年）、2014与2022年宪法及赛义德2021年7月25日之非常措施均为同一共和国之阶段（v1.9；S295 D3 a）。证据等级A（I4 v1.24）。')

d.set_polity(SAD, source=SRCS, enwiki='Sahrawi Arab Democratic Republic', wikidata='Q40362', present_day_codes='ESH;DZA',
             founder_en='El-Ouali Mustapha Sayed', founder_zh='瓦利·穆斯塔法·赛义德')
d.set_span(SAD, 1, start_precision='', end_precision='', certainty=DI, source=SRCS,
           note_en=TAG[0] + 'The Sahrawi Arab Democratic Republic. Proclaimed by the Polisario Front at Bir Lehlou (27 February 1976) as Spain withdrew '
           'under the Madrid Accords; at war with Morocco and Mauritania (Mauritania withdrew in 1979). Counted from the UN-monitored ceasefire '
           '(6 September 1991), which fixed the zone east of the Moroccan berm (the Free Zone, about 90,000 km²) as a territory held by the SADR (I3 '
           'case note S32; during the war Polisario\'s hold on the interior shifted). Nominal start: 1976 (the proclamation). Its government and '
           'most of its people sit in the refugee camps near Tindouf, Algeria (hence the code DZA); it is a member of the African Union (1982). '
           'Polisario ended the ceasefire after the Moroccan operation at Guerguerat (13 November 2020). A one-party state of the Polisario Front '
           'whose secretary-general is president. Evidence tier A (I4 v1.24).',
           note_zh=TAG[1] + '阿拉伯撒哈拉民主共和国。西班牙依马德里协定撤离之际，由波利萨里奥阵线于比尔赫卢宣布成立（1976年2月27日）；与摩洛哥及毛里塔尼亚交战（毛里塔尼亚1979年'
           '退出）。自联合国监督之停火（1991年9月6日）起算，停火使摩洛哥沙墙以东地带（自由区，约9万平方公里）成为撒拉威共和国所据之确定领土（S32之I3案例注；战争期间波利萨里奥'
           '对内陆之控制屡变）。名义起始：1976年（宣布成立）。其政府与多数人口位于阿尔及利亚廷杜夫附近之难民营（故列代码DZA）；为非洲联盟成员（1982年）。摩洛哥于盖尔盖拉特'
           '行动（2020年11月13日）后，波利萨里奥结束停火。波利萨里奥阵线之一党制国家，其总书记任总统。证据等级A（I4 v1.24）。')

# ------------------------------------------------------------------ 1b. added polity (D4 a)
RIF = d.add_polity(
    fields=dict(name_en='Republic of the Rif', name_zh='里夫共和国', region_id='reg.north_africa', present_day_codes='MAR',
                founder_en='Abd el-Krim', founder_zh='阿卜杜·克里姆', evidence_tier='A', enwiki='Republic of the Rif', wikidata='Q37102'),
    spans=[dict(start=1921, end=1926, start_precision='', end_precision='', certainty=C, source=SRCR,
                note_en=TAG[0] + 'The Republic of the Rif (S284 C088; S295 D4 a). After the destruction of the Spanish army at Annual (July 1921) a congress '
                'of the Riffian tribes proclaimed the independence of the Rif (18 September 1921), named Muhammad ibn Abd al-Karim al-Khattabi (Abd el-Krim) '
                'emir and set up a National Council of Notables; the republic was formally constituted (1 February 1923) with a constitution, ministers '
                'responsible to the assembly and Ben Hajj Hatmi as prime minister, a regular army, taxes and courts, and a capital at Ajdir. It held the '
                'Rif and from 1924 much of the Jebala against Spain and struck into the French zone (1925); no state recognised it. An insurgent government '
                'that held and governed a territory for over four years (the v1.57 I3 note). Ends with Abd el-Krim\'s surrender to Pétain (26 May 1926) and '
                'the Franco-Spanish occupation (27 May 1926); resistance in the hills went on into 1927. Evidence tier A (I4 v1.24).',
                note_zh=TAG[1] + '里夫共和国（S284 C088；S295 D4 a）。西班牙军于安瓦勒覆灭（1921年7月）后，里夫诸部大会宣布里夫独立（1921年9月18日），推穆罕默德·伊本·阿卜杜·'
                '卡里姆·哈塔比（阿卜杜·克里姆）为埃米尔，设显贵国民议会；共和国正式组成（1923年2月1日），有宪法、对议会负责之部长与总理本·哈吉·哈特米、常备军、税赋与法庭，'
                '都于阿杰迪尔。其据里夫，1924年起兼据杰巴拉大部以抗西班牙，并攻入法国区（1925年）；无国家承认。为据有并治理领土逾四年之起义政府（v1.57 I3注）。以阿卜杜·克里姆'
                '向贝当投降（1926年5月26日）与法西军占领（1926年5月27日）终；山区抵抗延至1927年。证据等级A（I4 v1.24）。')],
    phases=[P(1921, 1926, 'The Rif War', '里夫战争',
              'The whole polity: from the proclamation of independence after Annual (1921), the constitution of the republic (1923), the conquest of the '
              'Jebala and Raisuni\'s capture (1924–1925), the offensive against the French zone (1925), until the Franco-Spanish landing at Al Hoceima and '
              'the surrender (1925–1926).', '全政权：自安瓦勒之后宣布独立（1921年）起，共和国宪法（1923年），征服杰巴拉并俘雷苏尼（1924—1925年），进攻法国区（1925年），至法西军'
              '于胡塞马登陆与投降（1925—1926年）止。', short=('the whole polity (Ph5)', '全政权（Ph5）'))],
    ratings={}, source=SRCR, reason_en='D4 a (S295): S284 C088 tested under I1 and I3 (the v1.57 note)')
assert RIF == 'P02258', RIF
OLD = (MOR, ALG, TUK, TUR, SAD)
ALL = OLD + (RIF,)
SRC = {MOR: SRCM, ALG: SRCA, TUK: SRCT, TUR: SRCT, SAD: SRCS, RIF: SRCR}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[MOR] = d.rephase(MOR, [
    P(1956, 1962, 'Independence under Mohammed V', '穆罕默德五世治下之独立',
      'From independence (1956): the Istiqlal governments of Bekkay, Balafrej and Ibrahim (1956–1960), the king\'s title (1957), the Rif revolt '
      '(1958–1959), Mohammed V and then Hassan II as their own heads of government (1960–1963), until the constitution of December 1962.',
      '自独立（1956年）起：贝凯、贝拉弗里杰与易卜拉欣之独立党政府（1956—1960年），称王（1957年），里夫起事（1958—1959年），穆罕默德五世继而哈桑二世自任政府首脑'
      '（1960—1963年），至1962年12月宪法止。', short=MAND),
    P(1962, 1975, 'Hassan II and the Years of Lead', '哈桑二世与“铅灰岁月”',
      'From the constitution of 1962: the Sand War with Algeria (1963), the state of exception (1965–1970), the coup attempts of Skhirat (1971) and '
      'of the air force (1972), until the Green March (1975).', '自1962年宪法起：与阿尔及利亚之沙之战（1963年），紧急状态（1965—1970年），斯基拉特（1971年）与空军（1972年）'
      '之未遂政变，至绿色进军（1975年）止。'),
    P(1975, 1999, 'The Green March and the Sahara war', '绿色进军与撒哈拉战争',
      'From the Green March and the Madrid Accords (1975): the war with the Polisario Front and the berms (1980–1987), structural adjustment (1983), '
      'the ceasefire (1991), the constitutions of 1992 and 1996 and the alternance government (1998), until Hassan II\'s death (1999).',
      '自绿色进军与马德里协定（1975年）起：与波利萨里奥阵线之战与沙墙（1980—1987年），结构调整（1983年），停火（1991年），1992与1996年宪法及轮替政府（1998年），至哈桑二世'
      '去世（1999年）止。'),
    P(1999, 2011, 'Mohammed VI\'s early reign', '穆罕默德六世在位初期',
      'From the accession of Mohammed VI (1999): the Amazigh institute (2001), the Casablanca bombings (2003), the family code and the Equity and '
      'Reconciliation Commission (2004), the autonomy plan for the Sahara (2007), until the protests of February 2011 and the constitution.',
      '自穆罕默德六世即位（1999年）起：阿马齐格研究院（2001年），卡萨布兰卡爆炸案（2003年），家庭法与公平和解委员会（2004年），撒哈拉自治方案（2007年），至2011年2月'
      '抗议与宪法止。'),
    P(2011, '', 'The constitution of 2011', '2011年宪法以来',
      'From the constitution of 2011 (Ph3: a new constitution): heads of government from the largest party (Benkirane, Othmani, Akhannouch, El '
      'Mansouri from 2026), Tamazight an official language, the return to the African Union (2017), the Al Hoceima protests, US recognition of the '
      'claim to the Sahara (2020), to the present.', '自2011年宪法（Ph3：新宪法）起：由第一大党组阁之政府首脑（本基兰、奥斯曼尼、阿赫努什，2026年起曼苏里），阿马齐格语列为'
      '官方语言，重返非洲联盟（2017年），胡塞马抗议，美国承认其对撒哈拉之主张（2020年），至今。')],
    source=SRCM, reason='re-phased (§1a)')
PHS[ALG] = d.rephase(ALG, [
    P(1962, 1965, 'Ben Bella\'s republic', '本·贝拉之共和国',
      'From independence (1962): the exodus of the settlers, the FLN as single party, self-management, the constitution of 1963, the Sand War '
      '(1963) and the FFS revolt, until Boumediene\'s coup (1965).', '自独立（1962年）起：移民出走，民族解放阵线为唯一政党，自治管理，1963年宪法，沙之战（1963年）与'
      '社会主义力量阵线起事，至布迈丁政变（1965年）止。', short=MAND),
    P(1965, 1976, 'The Revolutionary Council', '革命委员会时期',
      'From Boumediene\'s coup (19 June 1965): rule by the Revolutionary Council of the army\'s officers, the nationalisation of oil and gas (1971), '
      'state industrialisation and the agrarian revolution, until the National Charter and the constitution of 1976.', '自布迈丁政变（1965年6月19日）起：'
      '军官组成之革命委员会统治，石油与天然气国有化（1971年），国家工业化与土地革命，至国民宪章与1976年宪法止。'),
    P(1976, 1989, 'The single-party constitution', '一党制宪法时期',
      'From the constitution of 1976: Boumediene\'s presidency, Chadli Bendjedid (1979), the Berber Spring (1980), the oil-price collapse (1986) '
      'and the October riots (1988), until the multiparty constitution of 1989.', '自1976年宪法起：布迈丁任总统，沙德利·本·杰迪德（1979年），柏柏尔之春（1980年），'
      '油价暴跌（1986年）与十月骚乱（1988年），至1989年多党宪法止。'),
    P(1989, 1992, 'The multiparty opening', '多党开放',
      'From the constitution of 1989: parties and a free press, the FIS victory in the local elections (1990) and the first round of the legislative '
      'elections (December 1991), until the army\'s intervention (January 1992).', '自1989年宪法起：政党与自由报刊，伊斯兰拯救阵线赢得地方选举（1990年）与议会选举首轮'
      '（1991年12月），至军方干预（1992年1月）止。', short=MAND),
    P(1992, 1999, 'The civil war', '内战',
      'From the army\'s cancellation of the elections (January 1992): the High Council of State, Boudiaf\'s assassination, the war against the FIS '
      'and the GIA and the massacres, Zéroual\'s presidency, the constitution of 1996, until Bouteflika\'s election (1999).', '自军方取消选举（1992年1月）'
      '起：最高国务委员会，布迪亚夫遇刺，对伊斯兰拯救阵线与武装伊斯兰集团之战及屠杀，泽鲁阿勒任总统，1996年宪法，至布特弗利卡当选（1999年）止。', short=MAND),
    P(1999, '', 'From Bouteflika\'s election', '自布特弗利卡当选',
      'From Bouteflika\'s election (1999): the civil concord (1999) and the charter of 2005, hydrocarbon revenues and the repayment of the debt, the '
      'Hirak and Bouteflika\'s resignation (2019), Tebboune and the constitution of 2020, to the present.', '自布特弗利卡当选（1999年）起：民事和睦（1999年）'
      '与2005年宪章，油气收入与偿清外债，“希拉克”运动与布特弗利卡辞职（2019年），特本与2020年宪法，至今。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[TUK] = d.rephase(TUK, [
    P(1956, 1957, 'The Kingdom of Tunisia', '突尼斯王国时期',
      'The whole polity: from independence (20 March 1956): Bourguiba\'s government, the Constituent Assembly and the Code of Personal Status, until '
      'the abolition of the monarchy (25 July 1957).', '全政权：自独立（1956年3月20日）起：布尔吉巴政府、制宪议会与个人地位法，至废除君主制（1957年7月25日）止。',
      short=('the whole polity (Ph5)', '全政权（Ph5）'))],
    source=SRCT, reason='re-phased (§1a)')
PHS[TUR] = d.rephase(TUR, [
    P(1957, 1963, 'Bourguiba\'s first republic', '布尔吉巴之初期共和国',
      'From the proclamation of the republic (1957): the constitution of 1959, the Bizerte crisis (1961), until the ban on the Communist Party left '
      'the Neo-Destour the single legal party (January 1963).', '自宣布共和（1957年）起：1959年宪法，比塞大危机（1961年），至取缔共产党使新宪政党成为唯一合法政党（1963年1月）止。', short=MAND),
    P(1963, 1981, 'Destourian socialism and the single party', '宪政社会主义与一党制',
      'From the single party (1963): the evacuation of Bizerte (1963), Ben Salah\'s cooperatives (1964–1969), Nouira\'s liberal policy (from 1970), '
      'Bourguiba president for life (1975), Black Thursday (1978), until the legalisation of opposition parties (1981).', '自一党制（1963年）起：法军撤出比塞大'
      '（1963年），本·萨拉赫之合作社（1964—1969年），努伊拉之自由化政策（1970年起），布尔吉巴为终身总统（1975年），黑色星期四（1978年），至反对党合法化（1981年）止。'),
    P(1981, 1987, 'The end of the Bourguiba era', '布尔吉巴时代之终',
      'From the legalisation of opposition parties (1981): the bread riots (1984), the succession struggle around the ailing president, until Ben '
      'Ali\'s takeover (7 November 1987).', '自反对党合法化（1981年）起：面包骚乱（1984年），围绕病弱总统之继承之争，至本·阿里掌权（1987年11月7日）止。',
      short=('a mandatory boundary at its start (Ph2 a: the end of the single legal party, 1981); historiography treats the Ben Ali era (from 1987) as '
             'a period of its own (Ph4)', '始于强制分界（Ph2 a：1981年唯一合法政党终止）；史学视本·阿里时代（1987年起）为独立时期（Ph4）')),
    P(1987, 2011, 'Ben Ali', '本·阿里时期',
      'From Ben Ali\'s takeover (1987): the RCD, the National Pact (1988), the repression of Ennahda, economic growth and the constitutional amendment '
      'of 2002, until the revolution (January 2011).', '自本·阿里掌权（1987年）起：宪政民主联盟，国民公约（1988年），镇压复兴运动，经济增长与2002年修宪，至革命（2011年1月）止。'),
    P(2011, 2014, 'The revolution and the transition', '革命与过渡',
      'From the revolution (14 January 2011): the interim president, the Constituent Assembly (October 2011), the troika government of Ennahda, the '
      'assassinations of 2013 and the national dialogue, until the constitution of 2014.', '自革命（2011年1月14日）起：临时总统，制宪议会（2011年10月），复兴运动之'
      '三驾马车政府，2013年暗杀事件与全国对话，至2014年宪法止。', short=MAND),
    P(2014, 2021, 'The constitution of 2014', '2014年宪法时期',
      'From the constitution of 2014: elected presidents and parliaments, the Bardo and Sousse attacks (2015), the Quartet\'s Nobel Peace Prize, '
      'governments of national unity, until Saied\'s exceptional measures (25 July 2021).', '自2014年宪法起：民选总统与议会，巴尔杜与苏塞恐袭（2015年），'
      '四方集团获诺贝尔和平奖，民族团结政府，至赛义德之非常措施（2021年7月25日）止。', short=MAND),
    P(2021, '', 'Saied\'s presidential regime', '赛义德之总统制政权',
      'From the suspension of parliament (25 July 2021): rule by decree, the constitution of 2022, new assemblies elected on low turnout, the arrests '
      'of opponents, Saied\'s re-election (2024), to the present.', '自中止议会（2021年7月25日）起：以政令统治，2022年宪法，低投票率选出之新议会，逮捕反对者，'
      '赛义德连任（2024年），至今。', short=('a mandatory boundary (Ph2 a): a change of government type; the current period', '强制分界（Ph2 a）：政体变更；当前时期'))],
    source=SRCT, reason='re-phased (§1a)')
PHS[SAD] = d.rephase(SAD, [
    P(1991, '', 'The Free Zone and the camps', '自由区与难民营',
      'From the ceasefire (1991): the Settlement Plan and the stalled referendum, the government in the Tindouf camps, Tifariti the provisional '
      'capital (2008), the end of the ceasefire after Guerguerat (2020) and the low-intensity war, to the present.', '自停火（1991年）起：解决计划与'
      '停滞之公投，廷杜夫难民营中之政府，提法里提为临时首都（2008年），盖尔盖拉特事件后停火终止（2020年）与低强度战争，至今。')],
    source=SRCS, reason='re-phased (§1a); the war after 2020 is not a phase of its own (Ph5: under 10 years, no mandatory boundary)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [(' (second reign)', '（第二次在位）'), (' (proclaimed king)', '（称王）'), (' (returned from exile 16 November 1955)', '（1955年11月16日流亡归来）'),
       ('secretary-general of the Polisario Front from 1976, president from 1982; died 31 May 2016', '1976年起任波利萨里奥阵线总书记，1982年起任总统；卒于2016年5月31日'),
       ('chairman of the Revolutionary Command Council 30 August 1976, president 16 October 1982–31 May 2016', '1976年8月30日起任革命指挥委员会主席，1982年10月16日—2016年5月31日任总统'),
       ('interim after Abdelaziz\'s death', '阿卜杜勒-阿齐兹去世后临时任职'), ('secretary-general and president from July 2016', '2016年7月起任总书记与总统'),
       ('emir from the congress of 18 September 1921', '1921年9月18日大会起任埃米尔'),
       ('head of state of the republic constituted in 1923; surrendered 26 May 1926', '1923年组成之共和国之国家元首；1926年5月26日投降'),
       ('prime minister of the republic from 1923', '1923年起任共和国总理'),
       (' (interim)', '（临时）'), (' (acting)', '（代理）'), ('(acting to 9 April)', '（至4月9日为代理）'), (' (state president to 27 November 1995)', '（至1995年11月27日称国家总统）'),
       ('president of the Provisional Executive ', '临时执行机构主席'), ('president of the Constituent Assembly ', '制宪议会主席'),
       ('president of the government ', '政府主席'), ('chairman of the Revolutionary Council ', '革命委员会主席'), ('chairman of the Revolutionary Command Council ', '革命指挥委员会主席'),
       ('president ', '总统'), ('sultan ', '苏丹'), ('king ', '国王'), ('emir ', '埃米尔'), ('head of state ', '国家元首'), ('prime minister ', '总理'),
       ('the same dates', '日期同'), ('not listed', '未列'), (', then ', '，继而'), ('; ', '；'), (' and ', '与')]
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
    return t.replace('–', '—').replace(' to ', '至').replace('from ', '自').replace('From ', '自').replace(' (', '（').replace('(', '（').replace(')', '）')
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
SAME = 'the same dates'
KG, SU, PMS, PM = 'title.king', 'title.sultan', 'title.prime_minister_shouxiang', 'title.prime_minister'

# --- Morocco: 4 monarch rows checked; 3 prime-minister rows of 1956–1960 deleted (D1 a); 16 checked; El Mansouri added
assert len(d.rulers(MOR)) == 23
R(MOR, 'R021364', None, None, 1956, 1957, C, '30 October 1955 (second reign)–14 August 1957 (proclaimed king)', '6 November 1955–14 August 1957 (returned from exile 16 November 1955)',
  x=('The row starts with independence (2 March 1956)', '本行自独立（1956年3月2日）起'), title=SU, role='monarch', alt=('Muhammad V', '穆罕默德五世'))
R(MOR, 'R021366', None, None, 1957, 1961, C, '14 August 1957–26 February 1961', SAME, title=KG, role='monarch', alt=('Muhammad V', '穆罕默德五世'))
R(MOR, 'R021369', None, None, 1961, 1999, C, '26 February 1961–23 July 1999', SAME, title=KG, role='monarch', alt=('Hassan bin Muhammad', '哈桑·本·穆罕默德'))
R(MOR, 'R021381', None, None, 1999, None, C, '23 July 1999–', SAME, title=KG, role='monarch', alt=('Muhammad VI', '穆罕默德六世'))
for rid, nm in (('R021365', 'Mbarek Bekkay'), ('R021367', 'Ahmed Balafrej'), ('R021368', 'Abdallah Ibrahim')):
    assert RUL[rid]['name_en'] == nm, (rid, RUL[rid]['name_en'])
    d.delete_ruler(rid, reason=f'{nm}: head of government under the autocratic monarchy of 1956–1962 (S295 D1 a; A.3 records the monarch only); named in the phase note', source=SRCM)
    N_DEL += 1
for rid, s, e, le, we in [
        ('R021370', 1963, 1965, '13 November 1963–7 June 1965', SAME),
        ('R021371', 1967, 1969, '7 July 1967–7 October 1969', '7 July 1967–6 October 1969'),
        ('R021372', 1969, 1971, '7 October 1969–6 August 1971', '6 October 1969–6 August 1971'),
        ('R021373', 1971, 1972, '6 August 1971–2 November 1972', SAME),
        ('R021374', 1972, 1979, '2 November 1972–22 March 1979', SAME),
        ('R021375', 1979, 1983, '22 March 1979–30 November 1983', SAME),
        ('R021376', 1983, 1986, '30 November 1983–30 September 1986', SAME),
        ('R021377', 1986, 1992, '30 September 1986–11 August 1992', SAME),
        ('R021378', 1992, 1994, '11 August 1992–25 May 1994', SAME),
        ('R021379', 1994, 1998, '25 May 1994–4 February 1998', SAME),
        ('R021380', 1998, 2002, '4 February 1998–9 October 2002', SAME),
        ('R021382', 2002, 2007, '9 October 2002–19 September 2007', SAME),
        ('R021383', 2007, 2011, '19 September 2007–29 November 2011', SAME),
        ('R021384', 2011, 2017, '29 November 2011–17 March 2017', '29 November 2011–5 April 2017'),
        ('R021385', 2017, 2021, '17 March 2017–10 September 2021', '5 April 2017–7 October 2021'),
        ('R021386', 2021, 2026, '10 September 2021–29 September 2026', '7 October 2021–16 October 2026')]:
    x = ('Appointment and departure as in the enwiki list; WorldStatesmen dates the government\'s formation', '任免日期依英文维基名单；WorldStatesmen以政府组成日期为准') if we != SAME else ('', '')
    R(MOR, rid, None, None, s, e, C, le, we, x=x, title=PMS, role='head_of_government', src=SRCMN if s == 2021 else None)
R(MOR, None, 'Fatima Ezzahra El Mansouri', '法蒂玛·扎赫拉·曼苏里', 2026, None, C, '29 September 2026–', '16 October 2026–',
  x=('Appointed by the king after the election of 23 September 2026 (royal cabinet statement and news reports, checked 2026-11-24)',
     '2026年9月23日选举后由国王任命（王室公报与新闻报道，2026年11月24日核对）'), title=PMS, role='head_of_government', src=SRCMN)

# --- Algeria: 13 legacy rows checked (titles corrected); 4 heads of government of the single-party phases added (D2 a)
assert len(d.rulers(ALG)) == 13
for rid, s, e, cert, le, we, title, acting, xe, xz in [
        ('R021713', 1962, 1962, C, '13 April–25 September 1962', 'president of the Provisional Executive 7 April–25 September 1962', 'title.head_of_state', F,
         'The row starts with independence (5 July 1962)', '本行自独立（1962年7月5日）起'),
        ('R021714', 1962, 1963, DI, '25 September 1962–15 September 1963', 'president of the Constituent Assembly 25–27 September 1962', 'title.president_of_peoples_national_assembly', F,
         'Head of state in enwiki; WorldStatesmen makes Ben Bella, president of the government, the head of state from 27 September 1962', '英文维基列为国家元首；WorldStatesmen自1962年9月27日以政府主席本·贝拉为国家元首'),
        ('R021715', 1963, 1965, C, '15 September 1963–19 June 1965', '17 September 1963–19 June 1965', 'title.president', F, 'Deposed by Boumediene', '为布迈丁所废'),
        ('R021716', 1965, 1976, C, '19 June 1965–10 December 1976', '19 June 1965–12 December 1976', 'title.chairman_of_the_revolutionary_council', F, '', ''),
        ('R021717', 1976, 1978, C, '10 December 1976–27 December 1978', '12 December 1976–27 December 1978', 'title.president', F, 'Died in office', '卒于任上'),
        ('R021718', 1978, 1979, C, '27 December 1978–9 February 1979', SAME, 'title.president', T, 'Interim head of state as president of the assembly', '以议会议长任临时国家元首'),
        ('R021719', 1979, 1992, C, '9 February 1979–11 January 1992', SAME, 'title.president', F, 'Resigned under the army\'s pressure', '在军方压力下辞职'),
        ('R021720', 1992, 1992, C, '14 January–29 June 1992', SAME, 'title.chairman_of_the_high_council_of_state', F, 'Assassinated at Annaba', '于安纳巴遇刺'),
        ('R021721', 1992, 1994, C, '2 July 1992–31 January 1994', SAME, 'title.chairman_of_the_high_council_of_state', F, '', ''),
        ('R021722', 1994, 1999, C, '31 January 1994–27 April 1999', '31 January 1994–27 April 1999 (state president to 27 November 1995)', 'title.president', F,
         'Appointed by the High Security Council (1994), elected 16 November 1995', '由最高安全委员会任命（1994年），1995年11月16日当选'),
        ('R021723', 1999, 2019, C, '27 April 1999–2 April 2019', '27 April 1999–3 April 2019', 'title.president', F, 'Resigned during the Hirak', '于“希拉克”运动中辞职'),
        ('R021724', 2019, 2019, C, '9 April–19 December 2019', '3 April 2019–19 December 2019 (acting to 9 April)', 'title.president', T, 'Interim head of state as president of the Council of the Nation', '以民族院议长任临时国家元首'),
        ('R021725', 2019, None, C, '19 December 2019–', SAME, 'title.president', F, '', '')]:
    R(ALG, rid, None, None, s, e, cert, le, we, x=(xe, xz), title=title, acting=acting)
for nm, zh, s, e, le, we, title, xe, xz in [
        ('Ahmed Ben Bella', '艾哈迈德·本·贝拉', 1962, 1963, '27 September 1962–15 September 1963', 'president of the government 27 September 1962–17 September 1963',
         'title.president_of_the_council_of_ministers', 'Head of government until he became president', '任政府首脑至其就任总统'),
        ('Mohamed Ben Ahmed Abdelghani', '穆罕默德·本·艾哈迈德·阿卜杜勒加尼', 1979, 1984, '8 March 1979–22 January 1984', SAME, PM, '', ''),
        ('Abdelhamid Brahimi', '阿卜杜勒哈米德·卜拉希米', 1984, 1988, '22 January 1984–5 November 1988', SAME, PM, '', ''),
        ('Kasdi Merbah', '卡斯迪·迈尔巴赫', 1988, 1989, '5 November 1988–9 September 1989', SAME, PM,
         'Head of government to September 1989; the row ends with the single-party years (the constitution of February 1989)', '任政府首脑至1989年9月；本行止于一党制年代（1989年2月宪法）')]:
    R(ALG, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=title, role='head_of_government')

# --- the Kingdom of Tunisia: 3 legacy rows checked
assert len(d.rulers(TUK)) == 3
R(TUK, 'R021317', None, None, 1956, 1957, C, 'king 20 March 1956–25 July 1957', 'bey 15 May 1943–25 July 1957',
  x=('Bey of Tunis under the protectorate from 1943; deposed by the Constituent Assembly', '1943年起为保护国下之突尼斯贝伊；为制宪议会所废'), title=KG, role='monarch',
  alt=('Lamine Bey', '阿明贝伊'))
R(TUK, 'R021316', None, None, 1956, 1956, C, '7 August 1954–11 April 1956', SAME, x=('The row starts with independence (20 March 1956)', '本行自独立（1956年3月20日）起'),
  title=PM, role='head_of_government')
R(TUK, 'R021318', None, None, 1956, 1957, C, '11 April 1956–25 July 1957', SAME, title=PM, role='head_of_government')

# --- the Republic of Tunisia: 7 presidents checked; 12 heads of government added for the single-party and the 2011–2021 phases (D3 a)
assert len(d.rulers(TUR)) == 7
for rid, s, e, le, we, acting, xe, xz in [
        ('R021395', 1957, 1987, '25 July 1957–7 November 1987', SAME, F, 'Interim head of state 1957–1959, elected 1959; president for life from 1975; removed by Ben Ali',
         '1957—1959年为临时国家元首，1959年当选；1975年起为终身总统；为本·阿里所罢黜'),
        ('R021396', 1987, 2011, '7 November 1987–14 January 2011', '7 November 1987–15 January 2011', F, 'Fled to Saudi Arabia', '出逃沙特阿拉伯'),
        ('R021397', 2011, 2011, '15 January–13 December 2011', SAME, T, 'Interim president as speaker of the Chamber of Deputies', '以众议院议长任临时总统'),
        ('R021398', 2011, 2014, '13 December 2011–31 December 2014', SAME, F, 'Elected by the Constituent Assembly', '由制宪议会选出'),
        ('R021399', 2014, 2019, '31 December 2014–25 July 2019', SAME, F, 'Died in office', '卒于任上'),
        ('R021400', 2019, 2019, '25 July–23 October 2019', SAME, T, 'Interim president as speaker of the assembly', '以议会议长任临时总统'),
        ('R021401', 2019, None, '23 October 2019–', SAME, F, 'Re-elected 2024', '2024年连任')]:
    R(TUR, rid, None, None, s, e, C, le, we, x=(xe, xz), acting=acting)
for nm, zh, s, e, le, we, xe, xz in [
        ('Bahi Ladgham', '巴希·拉德加姆', 1969, 1970, '7 November 1969–2 November 1970', '19 October 1969–2 November 1970', 'Secretary of state for the presidency 1957–1969', '1957—1969年为总统府国务秘书'),
        ('Hédi Nouira', '赫迪·努伊拉', 1970, 1980, '2 November 1970–23 April 1980', SAME, '', ''),
        ('Mohamed Mzali', '穆罕默德·姆扎利', 1980, 1981, '23 April 1980–8 July 1986', SAME,
         'Prime minister to 1986; the row ends with the single-party years (1981; A.3: the presidential type has no head-of-government row)', '任总理至1986年；本行止于一党制年代（1981年；A.3：总统制无政府首脑行）'),
        ('Mohamed Ghannouchi', '穆罕默德·加努希', 2011, 2011, '17 November 1999–27 February 2011', SAME,
         'The row starts with the provisional government (14 January 2011); resigned under protest', '本行自临时政府（2011年1月14日）起；于抗议中辞职'),
        ('Beji Caid Essebsi', '贝吉·卡伊德·埃塞卜西', 2011, 2011, '27 February–24 December 2011', SAME, '', ''),
        ('Hamadi Jebali', '哈马迪·杰巴利', 2011, 2013, '24 December 2011–13 March 2013', '24 December 2011–14 March 2013', '', ''),
        ('Ali Laarayedh', '阿里·拉哈耶德', 2013, 2014, '13 March 2013–29 January 2014', '14 March 2013–29 January 2014', '', ''),
        ('Mehdi Jomaa', '迈赫迪·朱马', 2014, 2015, '29 January 2014–6 February 2015', SAME, 'The technocratic government of the national dialogue', '全国对话之技术官僚政府'),
        ('Habib Essid', '哈比卜·西德', 2015, 2016, '6 February 2015–27 August 2016', SAME, '', ''),
        ('Youssef Chahed', '优素福·沙赫德', 2016, 2020, '27 August 2016–27 February 2020', SAME, '', ''),
        ('Elyes Fakhfakh', '伊利亚斯·法赫法赫', 2020, 2020, '27 February–2 September 2020', SAME, '', ''),
        ('Hichem Mechichi', '希沙姆·迈希希', 2020, 2021, '2 September 2020–25 July 2021', SAME, 'Dismissed by Saied', '为赛义德所免')]:
    R(TUR, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role='head_of_government')

# --- the SADR: 10 legacy rows checked
assert len(d.rulers(SAD)) == 10
for rid, s, e, le, we, title, role, acting, xe, xz in [
        ('R022390', 1991, 2016, 'secretary-general of the Polisario Front from 1976, president from 1982; died 31 May 2016', 'chairman of the Revolutionary Command Council 30 August 1976, president 16 October 1982–31 May 2016',
         'title.president', 'head_of_state', F, 'The row starts with the span (1991)', '本行自时段之始（1991年）起'),
        ('R022398', 2016, 2016, 'interim after Abdelaziz\'s death', '31 May–12 July 2016 (acting)', 'title.president', 'head_of_state', T, 'As speaker of the National Council', '以国民议会议长身份'),
        ('R022399', 2016, None, 'secretary-general and president from July 2016', '12 July 2016–', 'title.president', 'head_of_state', F, '', ''),
        ('R022393', 1991, 1993, 'to 1993', '16 August 1988–18 September 1993', PM, 'head_of_government', F, 'The row starts with the span (1991)', '本行自时段之始（1991年）起'),
        ('R022394', 1993, 1995, '1993–1995', '19 September 1993–8 September 1995', PM, 'head_of_government', F, '', ''),
        ('R022395', 1995, 1999, '1995–1999', '8 September 1995–10 February 1999', PM, 'head_of_government', F, 'His government fell to a vote of no confidence (1999)', '其政府为不信任投票所倒（1999年）'),
        ('R022396', 1999, 2003, '1999–2003', '10 February 1999–29 October 2003', PM, 'head_of_government', F, '', ''),
        ('R022397', 2003, 2018, '2003–2018', '29 October 2003–4 February 2018', PM, 'head_of_government', F, '', ''),
        ('R022400', 2018, 2020, '2018–2020', '4 February 2018–13 January 2020', PM, 'head_of_government', F, '', ''),
        ('R022401', 2020, None, '13 January 2020–', '13 January 2020–', PM, 'head_of_government', F, 'Still in office in October 2026 (APS, checked 2026-11-24)', '2026年10月仍在任（阿尔及利亚通讯社，2026年11月24日核对）')]:
    R(SAD, rid, None, None, s, e, C, le, we, x=(xe, xz), title=title, role=role, acting=acting, src=';'.join((SRCS, NW)) if rid == 'R022401' else None)

# --- the Rif (new): Abd el-Krim and his prime minister
R(RIF, None, 'Abd el-Krim', '阿卜杜·克里姆', 1921, 1923, C, 'emir from the congress of 18 September 1921', 'emir 18 September 1921–1 February 1923',
  x=('Styled emir (amir) of the Rif', '称里夫埃米尔'), title='title.head_of_state', alt=('Muhammad ibn Abd al-Karim al-Khattabi', '穆罕默德·伊本·阿卜杜·卡里姆·哈塔比'))
R(RIF, None, 'Abd el-Krim', '阿卜杜·克里姆', 1923, 1926, C, 'head of state of the republic constituted in 1923; surrendered 26 May 1926', 'head of state 1 February 1923–27 May 1926',
  x=('Exiled to Réunion (1926–1947)', '流放留尼汪（1926—1947年）'), title='title.president', alt=('Muhammad ibn Abd al-Karim al-Khattabi', '穆罕默德·伊本·阿卜杜·卡里姆·哈塔比'))
R(RIF, None, 'Ben Hajj Hatmi', '本·哈吉·哈特米', 1923, 1926, PR, 'prime minister of the republic from 1923', 'prime minister July 1923–27 May 1926',
  title=PM, role='head_of_government')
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
SUN = ('Sunni Islam (Maliki), the state religion', '逊尼派伊斯兰教（马利基派），国教')
ATT = [
    (MOR, 'government_type', 'gov.mon.absolute', '', 1956, 1962, 'The king (sultan to 1957) ruling without a constitution, with appointed governments (S295 D1 a)', '国王（1957年前称苏丹）无宪法而治，政府由其任命（S295 D1 a）', PR),
    (MOR, 'government_type', 'gov.mon.constitutional', '', 1962, '', 'The constitutions of 1962, 1970, 1972, 1992, 1996 and 2011: an executive monarchy with a head of government; the state of exception 1965–1970', '1962、1970、1972、1992、1996与2011年宪法：行政君主制，设政府首脑；1965—1970年紧急状态', C),
    (MOR, 'language', 'lang.classical_arabic', 'official', 1956, '', *AR, C),
    (MOR, 'language', 'lang.berber', 'official', 2011, '', 'Tamazight, official beside Arabic from the constitution of 2011', '阿马齐格语，自2011年宪法起与阿拉伯语同为官方语言', C),
    (MOR, 'religion', 'rel.sunni_islam', 'official', 1956, '', 'Sunni Islam (Maliki), the state religion; the king is Commander of the Faithful', '逊尼派伊斯兰教（马利基派），国教；国王为信士的长官', C),
    (MOR, 'ethnic_group', 'eth.arab', 'ruling', 1956, '', 'The Alaouite sharifian house', '阿拉维谢里夫王室', C),
    (ALG, 'government_type', 'gov.party', '', 1962, 1965, 'The FLN as the single party under Ben Bella (D2 a)', '本·贝拉治下民族解放阵线为唯一政党（D2 a）', C),
    (ALG, 'government_type', 'gov.military', '', 1965, 1976, 'The Revolutionary Council of the army\'s officers under Boumediene, no constitution (D2 a)', '布迈丁治下军官组成之革命委员会，无宪法（D2 a）', PR),
    (ALG, 'government_type', 'gov.party', '', 1976, 1989, 'The FLN the single legal party under the constitution of 1976', '1976年宪法下民族解放阵线为唯一合法政党', C),
    (ALG, 'government_type', 'gov.rep.semi_presidential', '', 1989, 1992, 'The multiparty constitution of 1989: an elected president and a head of government answerable to him (president-parliamentary)', '1989年多党宪法：民选总统与对其负责之政府首脑（总统—议会制）', C),
    (ALG, 'government_type', 'gov.military', '', 1992, 1999, 'The army\'s High Security Council chose the High Council of State (1992) and Zéroual (1994); elections under military control (D2 a)', '军方最高安全委员会选定最高国务委员会（1992年）与泽鲁阿勒（1994年）；选举由军方控制（D2 a）', PR),
    (ALG, 'government_type', 'gov.rep.semi_presidential', '', 1999, '', 'An elected president with a prime minister answerable to him (president-parliamentary); the constitutions of 1996 and 2020', '民选总统与对其负责之总理（总统—议会制）；1996与2020年宪法', C),
    (ALG, 'ideology', 'ideo.arab_socialism', 'official', 1962, 1989, 'Algerian socialism of the Tripoli programme (1962), the Algiers charter (1964) and the National Charter (1976)', '的黎波里纲领（1962年）、阿尔及尔宪章（1964年）与国民宪章（1976年）之阿尔及利亚社会主义', PR),
    (ALG, 'language', 'lang.classical_arabic', 'official', 1962, '', *AR, C),
    (ALG, 'language', 'lang.berber', 'official', 2016, '', 'Tamazight, a national language from 2002 and official from 2016', '阿马齐格语，2002年起为国语，2016年起为官方语言', C),
    (ALG, 'religion', 'rel.sunni_islam', 'official', 1962, '', *SUN, C),
    (ALG, 'ethnic_group', 'eth.arab', 'ruling', 1962, '', 'Arabic-speaking Algerians, with many Kabyle Berbers among the ruling elite', '操阿拉伯语之阿尔及利亚人，统治精英中多卡比尔柏柏尔人', PR),
    (TUK, 'government_type', 'gov.provisional', '', 1956, 1957, 'The bey as king, Bourguiba\'s government and the Constituent Assembly preparing the constitution', '贝伊称王，布尔吉巴政府与筹备宪法之制宪议会', C),
    (TUK, 'language', 'lang.classical_arabic', 'official', 1956, 1957, *AR, C),
    (TUK, 'religion', 'rel.sunni_islam', 'official', 1956, 1957, *SUN, C),
    (TUK, 'ethnic_group', 'eth.turkish', 'ruling', 1956, 1957, 'The Husainid house, of Turkish (Cretan) origin; the government of the Neo-Destour', '侯赛因王室，出自土耳其（克里特）；新宪政党之政府', PR),
    (TUR, 'government_type', 'gov.rep.presidential', '', 1957, 1963, 'The president heads the government (the constitution of 1959)', '总统领导政府（1959年宪法）', C),
    (TUR, 'government_type', 'gov.party', '', 1963, 1981, 'The Neo-Destour, from 1964 the Destourian Socialist Party, the only legal party (D3 a)', '新宪政党（1964年起为宪政社会党）为唯一合法政党（D3 a）', C),
    (TUR, 'government_type', 'gov.rep.presidential', '', 1981, 2011, 'A presidential republic with a dominant party (the PSD, from 1988 the RCD) and a prime minister answerable to the president', '总统制共和国，有主导政党（宪政社会党，1988年起为宪政民主联盟）与对总统负责之总理', C),
    (TUR, 'government_type', 'gov.provisional', '', 2011, 2014, 'Interim president, the Constituent Assembly and the provisional organisation of powers (December 2011)', '临时总统、制宪议会与临时权力组织法（2011年12月）', C),
    (TUR, 'government_type', 'gov.rep.semi_presidential', '', 2014, 2021, 'The constitution of 2014: a directly elected president and a head of government responsible to parliament (premier-presidential)', '2014年宪法：直选总统与对议会负责之政府首脑（总理—总统制）', C),
    (TUR, 'government_type', 'gov.rep.presidential', '', 2021, '', 'Saied\'s exceptional measures (2021) and the constitution of 2022: the president holds executive power and names the government', '赛义德之非常措施（2021年）与2022年宪法：总统掌行政权并任命政府', C),
    (TUR, 'language', 'lang.classical_arabic', 'official', 1957, '', *AR, C),
    (TUR, 'religion', 'rel.sunni_islam', 'official', 1957, '', 'Islam (Maliki), the religion of the state under the constitutions of 1959, 2014 and 2022', '伊斯兰教（马利基派），1959、2014与2022年宪法所定之国家宗教', PR),
    (TUR, 'ethnic_group', 'eth.arab', 'ruling', 1957, '', 'Arabic-speaking Tunisians', '操阿拉伯语之突尼斯人', PR),
    (SAD, 'government_type', 'gov.party', '', 1991, '', 'The Polisario Front, whose secretary-general is president, the only party ("officially a one-party semi-presidential republic")', '波利萨里奥阵线为唯一政党，其总书记任总统（“官方上为一党制半总统制共和国”）', C),
    (SAD, 'language', 'lang.classical_arabic', 'official', 1991, '', 'Arabic, the official language; Hassaniya is spoken and Spanish used', '阿拉伯语为官方语言；通行哈桑尼亚语，兼用西班牙语', C),
    (SAD, 'religion', 'rel.sunni_islam', 'official', 1991, '', *SUN, C),
    (SAD, 'ethnic_group', 'eth.sahrawi', 'ruling', 1991, '', 'The Sahrawi people', '撒拉威人', C),
    (RIF, 'government_type', 'gov.rep', '', 1921, 1926, 'A republic under an emir, then head of state, with a national assembly and ministers (the constitution of 1923)', '先由埃米尔、后由国家元首领导之共和国，有国民议会与部长（1923年宪法）', PR),
    (RIF, 'language', 'lang.berber', 'predominant', 1921, 1926, 'Tarifit, the Berber language of the Rif', '塔里菲特语，里夫之柏柏尔语', PR),
    (RIF, 'language', 'lang.classical_arabic', 'official', 1921, 1926, 'Arabic, the language of the government\'s documents', '阿拉伯语，政府文书之语言', PR),
    (RIF, 'religion', 'rel.sunni_islam', 'official', 1921, 1926, 'Sunni Islam (Maliki); Abd el-Krim enforced the sharia against customary law', '逊尼派伊斯兰教（马利基派）；阿卜杜·克里姆以伊斯兰教法取代习惯法', PR),
    (RIF, 'ethnic_group', 'eth.berber', 'ruling', 1921, 1926, 'The Riffian tribes (the Aith Waryaghar of Abd el-Krim) and their Jebala allies', '里夫诸部（阿卜杜·克里姆所属之艾特瓦里亚加尔部）及其杰巴拉盟友', C)]
for row in ATT:
    A(*row)
for pid_, pl, s, e, nen, nzh, cert, role in [
        (MOR, 'place.rabat', 1956, '', 'Rabat', '拉巴特', C, 'seat'), (ALG, 'place.algiers', 1962, '', 'Algiers', '阿尔及尔', C, 'seat'),
        (TUK, 'place.tunis', 1956, 1957, 'Tunis', '突尼斯', C, 'seat'), (TUR, 'place.tunis', 1957, '', 'Tunis', '突尼斯', C, 'seat'),
        (SAD, 'place.bir_lehlou', 1991, 2008, 'Bir Lehlou, the provisional capital', '比尔赫卢，临时首都', C, 'official'),
        (SAD, 'place.tifariti', 2008, '', 'Tifariti, the provisional capital from 27 February 2008 (Laayoune claimed)', '提法里提，2008年2月27日起为临时首都（主张阿尤恩）', C, 'official'),
        (SAD, 'place.rabouni', 1991, '', 'Rabouni in the Tindouf camps, where the government sits', '廷杜夫难民营中之拉布尼，政府所在', C, 'seat'),
        (RIF, 'place.ajdir', 1921, 1926, 'Ajdir (Targuist after its fall in 1925)', '阿杰迪尔（1925年失陷后为塔尔吉斯特）', PR, 'seat')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MOR, 'alternative', 'Sultanate of Morocco', '摩洛哥苏丹国', 1956, 1957, 'The state under the sultan until the title of king (14 August 1957)', '国王称号（1957年8月14日）前苏丹治下之国家'),
        (MOR, 'official', 'Kingdom of Morocco', '摩洛哥王国', 1957, '', 'Al-Mamlaka al-Maghribiyya', '马格里布王国'),
        (ALG, 'conventional', 'Algeria', '阿尔及利亚', 1962, '', 'The common name', '通称'),
        (TUK, 'alternative', 'Tunisian Kingdom', '突尼斯王国', 1956, 1957, 'Al-Mamlaka al-Tunisiyya', '突尼斯王国'),
        (TUR, 'official', 'Tunisian Republic', '突尼斯共和国', 1957, '', 'Al-Jumhuriyya al-Tunisiyya, the official name', '突尼斯共和国之正式名称'),
        (SAD, 'alternative', 'Sahrawi Republic', '撒拉威共和国', 1991, '', 'The short name', '简称'),
        (RIF, 'alternative', 'Rif Republic', '里夫共和国', 1921, 1926, 'Dawlat al-Jumhuriyya al-Rifiyya', '里夫共和国'),
        (RIF, 'alternative', 'Emirate of the Rif', '里夫埃米尔国', 1921, 1923, 'Abd el-Krim\'s title of emir before the republic was constituted (1923)', '共和国组成（1923年）前阿卜杜·克里姆之埃米尔称号')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
MA_A = lambda y: (446.6, y, 'published', ';'.join((W, MA)), C, 'enwiki "Morocco": 446,550 km² without Western Sahara (S295 D7 a)', '英文维基“摩洛哥”：不计西撒哈拉446,550平方公里（S295 D7 a）')
MA_P = lambda p, y, kind='census': (p, y, 'published', ';'.join((W, MA)), C, f'{kind} of {y}', f'{y}年{"户口普查" if kind == "census" else "估计"}')
AL_A = lambda y: (2381.7, y, 'published', ';'.join((W, AL)), C, 'enwiki "Algeria": 2,381,741 km²', '英文维基“阿尔及利亚”：2,381,741平方公里')
AL_P = lambda p, y: (p, y, 'published', ';'.join((W, AL)), C, f'enwiki series: {p:g} million ({y})', f'英文维基序列：{y}年{p:g}百万')
TU_A = lambda y: (163.6, y, 'published', ';'.join((W, TU)), C, 'enwiki "Tunisia": 163,610 km²', '英文维基“突尼斯”：163,610平方公里')
TU_P = lambda p, y: (p, y, 'published', ';'.join((W, TU)), C, f'enwiki series: {p:g} million ({y})', f'英文维基序列：{y}年{p:g}百万')
MEAS = {
    MOR: [(*MA_A(1960), *MA_P(11.63, 1960)), (*MA_A(1971), *MA_P(15.38, 1971)), (*MA_A(1994), *MA_P(26.07, 1994)), (*MA_A(2004), *MA_P(29.89, 2004)),
          (*MA_A(2024), *MA_P(36.83, 2024))],
    ALG: [(*AL_A(1964), 12.4, 1964, 'estimate', ';'.join((W, AL)), PR, 'projected back from the enwiki series (13.12 million in 1966, growth about 3 per cent a year)', '据英文维基序列回推（1966年1312万，年增约3%）'), (*AL_A(1970), *AL_P(14.69, 1970)), (*AL_A(1980), *AL_P(19.48, 1980)), (*AL_A(1990), *AL_P(25.02, 1990)),
          (*AL_A(1995), *AL_P(28.06, 1995)), (*AL_A(2010), *AL_P(35.98, 2010))],
    TUK: [(*TU_A(1956), *TU_P(3.93, 1956))],
    TUR: [(*TU_A(1960), *TU_P(4.22, 1960)), (*TU_A(1975), *TU_P(5.61, 1975)), (*TU_A(1984), *TU_P(7.03, 1984)), (*TU_A(2000), *TU_P(9.55, 2000)),
          (*TU_A(2014), *(10.98, 2014, 'published', ';'.join((W, TU)), C, 'census of 2014, at the end of the phase', '2014年户口普查，阶段之末')),
          (*TU_A(2014), *(10.98, 2014, 'published', ';'.join((W, TU)), C, 'census of 2014', '2014年户口普查')),
          (*TU_A(2024), *(11.97, 2024, 'published', ';'.join((W, TU)), C, 'census of 2024', '2024年户口普查'))],
    SAD: [(90, 2020, 'estimate', ';'.join((W, SA)), PR, 'the Free Zone east of the berm, enwiki "Sahrawi Arab Democratic Republic"', '沙墙以东之自由区，英文维基“阿拉伯撒哈拉民主共和国”',
           0.17, 2018, 'estimate', ';'.join((W, SA)), DI, 'the refugees in the Tindouf camps (UNHCR planning figure about 173,600) and the nomads of the Free Zone',
           '廷杜夫难民营之难民（联合国难民署规划数约173,600）与自由区之游牧民')],
    RIF: [(9.7, 1924, 'gis', CLIO, PR, 'Cliopatria "Republic of the Rif" 1924 to 1925 (4.9 in 1922–1923)', 'Cliopatria“里夫共和国”1924—1925年（1922—1923年为4.9）',
           0.5, 1924, 'estimate', SRCR, DI, 'the Rif and Jebala tribes; no census exists', '里夫与杰巴拉诸部；无户口数据')]}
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
assert [x[0] for x in ph_rows(TUR)][4:6] == ['P01154-07', 'P01154-08']
for sid, other in (('P01154-07', 'P01154-08'), ('P01154-08', 'P01154-07')):
    m = next(r for r in d.t['measures'] if r['scope_id'] == sid)
    d.set_measure(sid, note_en=m['note_en'] + f' V29: checked against {other} (the same census at the turn of the two phases).',
                  note_zh=m['note_zh'] + f'V29：已与{other}核对（两阶段之交所用同一次户口普查）。', source=m['area_source'], reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', C)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E05698', RIF, 'party', '', source=SRCR)    # Rif War (1921–1926)
d.link_event('E04624', ALG, 'party', '', source=SRCA)    # Évian Accords (1962)
# the Rif
ev('Proclamation of the independence of the Rif', '里夫宣布独立', 'evt.independence', 1921, 1921, [(RIF, 'party', ST_)],
   'A congress of the Riffian tribes at Ajdir declared the Rif independent, named Abd el-Krim emir and set up a National Council of Notables (18 September 1921).',
   '里夫诸部大会于阿杰迪尔宣布里夫独立，推阿卜杜·克里姆为埃米尔，设显贵国民议会（1921年9月18日）。', SRCR)
ev('Battle of Annual', '安瓦勒之战', 'evt.battle', 1921, 1921, [(RIF, 'party', ''), (ES_R, 'party', '')],
   'Abd el-Krim\'s Riffians destroyed General Silvestre\'s army at Annual and drove the Spanish back to Melilla (July–August 1921).',
   '阿卜杜·克里姆之里夫军于安瓦勒歼灭西尔韦斯特将军之军，迫西班牙军退至梅利利亚（1921年7—8月）。', SRCR, wikidata='Q1138460')
ev('Alhucemas landing', '胡塞马登陆', 'evt.invasion', 1925, 1925, [(RIF, 'affected', ''), (ES_R, 'party', ''), (FR_3, 'party', '')],
   'Spanish and French forces landed in the bay of Al Hoceima (8 September 1925) and took Ajdir, while Pétain\'s army advanced from the south.',
   '西法联军于胡塞马湾登陆（1925年9月8日）并取阿杰迪尔，贝当之军自南推进。', SRCR)
EV_IDS.append(d.add_event(name_en='Surrender of Abd el-Krim', name_zh='阿卜杜·克里姆投降', type='evt.battle', start=1926, end=1926, start_precision='', end_precision='',
                          note_en='Encircled at Targuist, Abd el-Krim surrendered to the French (26 May 1926) and the republic was dissolved by the Franco-Spanish forces (27 May); he was exiled to Réunion.',
                          note_zh='阿卜杜·克里姆于塔尔吉斯特被围，向法军投降（1926年5月26日），共和国为法西军解散（5月27日）；其被流放留尼汪。', source=SRCR, certainty=C,
                          links=[(RIF, 'affected', EN_), (FR_3, 'party', ''), (ES_R, 'party', '')]))
# Morocco
ev('Moroccan independence', '摩洛哥独立', 'evt.independence', 1956, 1956, [(MOR, 'party', ST_), (FR_4, 'affected', ''), (ES_S, 'affected', '')],
   'The Franco-Moroccan declaration of 2 March 1956 ended the French protectorate; Spain recognised independence on 7 April 1956 and Tangier was reintegrated on 29 October 1956.',
   '1956年3月2日法摩联合声明结束法国保护国；西班牙于1956年4月7日承认独立，丹吉尔于1956年10月29日复归。', SRCM)
ev('Moroccan constitution of 1962', '1962年摩洛哥宪法', 'evt.constitution', 1962, 1962, [(MOR, 'party', PH_)],
   'The first constitution, drafted for Hassan II and approved by referendum (7 December 1962), made Morocco a constitutional monarchy with an elected chamber.',
   '为哈桑二世起草之首部宪法经公投通过（1962年12月7日），使摩洛哥成为设民选议院之君主立宪国。', SRCM)
ev('Sand War', '沙之战', 'evt.war', 1963, 1964, [(MOR, 'party', ''), (ALG, 'party', '')],
   'Morocco and Algeria fought over the border around Tindouf and Figuig (October 1963); the OAU arranged a ceasefire and the border was left as it stood (February 1964).',
   '摩洛哥与阿尔及利亚为廷杜夫与菲吉格一带边界交战（1963年10月）；非洲统一组织促成停火，边界维持原状（1964年2月）。', SRCM, wikidata='Q1891008')
EV_IDS.append(d.add_event(name_en='State of exception in Morocco', name_zh='摩洛哥紧急状态', type='evt.reform', start=1965, end=1970, start_precision='', end_precision='',
                          note_en='After the Casablanca riots Hassan II dissolved parliament and ruled by decree under article 35 of the constitution (7 June 1965) until the constitution of 1970.',
                          note_zh='卡萨布兰卡骚乱后，哈桑二世依宪法第35条解散议会并以敕令统治（1965年6月7日），至1970年宪法。', source=SRCM, certainty=C, links=[(MOR, 'party', '')]))
ev('Skhirat coup attempt', '斯基拉特未遂政变', 'evt.coup', 1971, 1971, [(MOR, 'party', '')],
   'Cadets under General Medbouh and Colonel Ababou attacked the king\'s birthday reception at Skhirat (10 July 1971); the coup failed and its leaders were executed.',
   '梅德布将军与阿巴布上校所领学员袭击国王于斯基拉特之寿宴（1971年7月10日）；政变失败，首谋被处决。', SRCM, wikidata='Q1136770')
ev('1972 Moroccan coup attempt', '1972年摩洛哥未遂政变', 'evt.coup', 1972, 1972, [(MOR, 'party', '')],
   'Air force jets fired on the king\'s airliner (16 August 1972); General Oufkir, the minister of defence behind the plot, died the same night.',
   '空军战机攻击国王座机（1972年8月16日）；主谋国防大臣乌夫基尔将军当夜死亡。', SRCM, wikidata='Q742728')
ev('Green March and the Madrid Accords', '绿色进军与马德里协定', 'evt.annexation', 1975, 1976, [(MOR, 'party', PH_), (ES_S, 'affected', ''), (MAU, 'party', '')],
   'About 350,000 Moroccans marched into the Spanish Sahara (6 November 1975); by the Madrid Accords (14 November) Spain handed the territory to Morocco and Mauritania, '
   'leaving on 26 February 1976.', '约35万摩洛哥人进入西属撒哈拉（1975年11月6日）；依马德里协定（11月14日）西班牙将该地交予摩洛哥与毛里塔尼亚，于1976年2月26日撤离。',
   SRCM, wikidata='Q870684')
ev('Western Sahara War', '西撒哈拉战争', 'evt.war', 1975, 1991, [(MOR, 'party', ''), (MAU, 'party', '')],
   'The Polisario Front fought Morocco and Mauritania (to 1979) for the territory; Morocco built the berms (1980–1987) and the UN ceasefire took effect on 6 September 1991.',
   '波利萨里奥阵线与摩洛哥及毛里塔尼亚（至1979年）争夺该地；摩洛哥修筑沙墙（1980—1987年），联合国停火于1991年9月6日生效。', SRCS, wikidata='Q1093550')
ev('Death of Hassan II', '哈桑二世去世', 'evt.succession', 1999, 1999, [(MOR, 'party', PH_)],
   'Hassan II died on 23 July 1999 and his son was proclaimed king as Mohammed VI the same day.', '哈桑二世于1999年7月23日去世，其子同日即位为穆罕默德六世。', SRCM)
ev('Moroccan constitution of 2011', '2011年摩洛哥宪法', 'evt.constitution', 2011, 2011, [(MOR, 'party', PH_)],
   'After the protests of the 20 February Movement, a new constitution approved by referendum (1 July 2011) required the king to appoint the head of government from the '
   'largest party and made Tamazight official.', '“2月20日运动”抗议后，新宪法经公投通过（2011年7月1日），规定国王自第一大党任命政府首脑，并以阿马齐格语为官方语言。', SRCM, wikidata='Q1969170')
# Algeria
ev('Algerian independence', '阿尔及利亚独立', 'evt.independence', 1962, 1962, [(ALG, 'party', ST_), (FR_5, 'affected', '')],
   'After the referendum of 1 July 1962 France recognised Algeria\'s independence (3 July), proclaimed on 5 July 1962.',
   '1962年7月1日公投后，法国承认阿尔及利亚独立（7月3日），于1962年7月5日宣布。', SRCA)
ev('1965 Algerian coup d\'état', '1965年阿尔及利亚政变', 'evt.coup', 1965, 1965, [(ALG, 'party', PH_)],
   'Colonel Boumediene, the minister of defence, deposed Ben Bella (19 June 1965) and ruled through a Revolutionary Council.',
   '国防部长布迈丁上校废黜本·贝拉（1965年6月19日），经革命委员会统治。', SRCA, wikidata='Q2999015')
ev('Algerian constitution of 1976', '1976年阿尔及利亚宪法', 'evt.constitution', 1976, 1976, [(ALG, 'party', PH_)],
   'The National Charter (June 1976) and the constitution (November 1976) restored institutions under the FLN as the single party; Boumediene was elected president.',
   '国民宪章（1976年6月）与宪法（1976年11月）在民族解放阵线一党之下恢复国家机构；布迈丁当选总统。', SRCA)
ev('October 1988 riots in Algeria', '1988年10月阿尔及利亚骚乱', 'evt.revolt', 1988, 1988, [(ALG, 'party', '')],
   'Youth riots in Algiers and other cities were put down by the army with several hundred dead (October 1988), forcing political reform.',
   '阿尔及尔等城青年骚乱为军队镇压，死者数百（1988年10月），迫使政治改革。', SRCA)
ev('Algerian constitution of 1989', '1989年阿尔及利亚宪法', 'evt.constitution', 1989, 1989, [(ALG, 'party', PH_)],
   'The constitution approved by referendum (23 February 1989) ended the FLN\'s monopoly and allowed other parties.', '经公投通过之宪法（1989年2月23日）终结民族解放阵线之垄断，允许其他政党。', SRCA)
ev('1992 Algerian coup d\'état', '1992年阿尔及利亚政变', 'evt.coup', 1992, 1992, [(ALG, 'party', PH_)],
   'The army forced Chadli to resign (11 January 1992), cancelled the second round of the legislative elections that the FIS was set to win and set up the High Council of State.',
   '军方迫使沙德利辞职（1992年1月11日），取消伊斯兰拯救阵线将胜之议会选举第二轮，设最高国务委员会。', SRCA)
ev('Algerian Civil War', '阿尔及利亚内战', 'evt.civil_war', 1992, 2002, [(ALG, 'party', '')],
   'The war between the government and Islamist groups (the AIS, the GIA) killed some 150,000–200,000 people; the civil concord (1999) and the GIA\'s defeat ended it.',
   '政府与伊斯兰武装（伊斯兰拯救军、武装伊斯兰集团）之战死者约15万至20万；民事和睦（1999年）与武装伊斯兰集团之覆灭使其终结。', SRCA, wikidata='Q142529')
ev('1999 Algerian presidential election', '1999年阿尔及利亚总统选举', 'evt.election', 1999, 1999, [(ALG, 'party', PH_)],
   'Abdelaziz Bouteflika was elected president (15 April 1999) after the other candidates withdrew, the first civilian since Ben Bella.',
   '其他候选人退出后，阿卜杜勒-阿齐兹·布特弗利卡当选总统（1999年4月15日），为本·贝拉以来首位文人总统。', SRCA)
ev('Hirak', '“希拉克”运动', 'evt.revolt', 2019, 2021, [(ALG, 'party', '')],
   'Mass Friday marches against a fifth term forced Bouteflika to resign (2 April 2019) and continued until the pandemic and the bans of 2021.',
   '反对第五任期之周五大规模游行迫使布特弗利卡辞职（2019年4月2日），并持续至疫情与2021年之禁令。', SRCA, wikidata='Q61829297')
# Tunisia
ev('Tunisian independence', '突尼斯独立', 'evt.independence', 1956, 1956, [(TUK, 'party', ST_), (FR_4, 'affected', '')],
   'The Franco-Tunisian protocol of 20 March 1956 ended the protectorate of 1881.', '1956年3月20日法突议定书结束1881年以来之保护国。', SRCT)
ev('Proclamation of the Tunisian Republic', '突尼斯共和国之宣布', 'evt.revolution', 1957, 1957, [(TUK, 'affected', EN_), (TUR, 'party', ST_)],
   'The Constituent Assembly deposed the bey, abolished the monarchy and proclaimed the republic with Bourguiba as head of state (25 July 1957).',
   '制宪议会废黜贝伊，废除君主制并宣布共和，以布尔吉巴为国家元首（1957年7月25日）。', SRCT)
ev('Bizerte crisis', '比塞大危机', 'evt.battle', 1961, 1961, [(TUR, 'party', ''), (FR_5, 'party', '')],
   'Tunisian forces blockading the French naval base at Bizerte were routed with heavy losses (19–23 July 1961); France left the base in October 1963.',
   '封锁比塞大法国海军基地之突尼斯军惨败（1961年7月19—23日）；法国于1963年10月撤离该基地。', SRCT, wikidata='Q879267')
ev('Ban on the Tunisian Communist Party', '取缔突尼斯共产党', 'evt.reform', 1963, 1963, [(TUR, 'party', PH_)],
   'The Communist Party was banned (January 1963) after a plot against Bourguiba, leaving the Neo-Destour, from 1964 the Destourian Socialist Party, the only legal party.',
   '针对布尔吉巴之密谋后共产党被取缔（1963年1月），新宪政党（1964年起为宪政社会党）成为唯一合法政党。', SRCT)
ev('Black Thursday (1978)', '黑色星期四（1978年）', 'evt.revolt', 1978, 1978, [(TUR, 'party', '')],
   'The army fired on the general strike of the UGTT trade unions (26 January 1978), killing dozens.', '军队向突尼斯劳工总联合会之总罢工开火（1978年1月26日），死者数十人。', SRCT)
ev('Legalisation of opposition parties in Tunisia', '突尼斯反对党合法化', 'evt.reform', 1981, 1981, [(TUR, 'party', PH_)],
   'Bourguiba announced political pluralism (April 1981) and the Communist Party was legalised (July 1981) for the multiparty elections of November 1981.',
   '布尔吉巴宣布政治多元化（1981年4月），共产党获合法地位（1981年7月），以参加1981年11月之多党选举。', SRCT)
ev('1987 Tunisian coup d\'état', '1987年突尼斯政变', 'evt.coup', 1987, 1987, [(TUR, 'party', PH_)],
   'Prime Minister Ben Ali had doctors declare Bourguiba unfit and took over the presidency (7 November 1987).', '总理本·阿里使医生宣布布尔吉巴不能理政而接任总统（1987年11月7日）。', SRCT, wikidata='Q8676049')
ev('Tunisian revolution', '突尼斯革命', 'evt.revolution', 2010, 2011, [(TUR, 'party', PH_)],
   'Protests after the self-immolation of Mohamed Bouazizi (17 December 2010) drove Ben Ali from power (14 January 2011) and began the Arab Spring.',
   '穆罕默德·布瓦吉吉自焚（2010年12月17日）后之抗议迫使本·阿里下台（2011年1月14日），开启阿拉伯之春。', SRCT, wikidata='Q46959')
ev('Tunisian constitution of 2014', '2014年突尼斯宪法', 'evt.constitution', 2014, 2014, [(TUR, 'party', PH_)],
   'The Constituent Assembly adopted the constitution by consensus after the national dialogue (26 January 2014).', '全国对话后制宪议会以共识通过宪法（2014年1月26日）。', SRCT)
ev('2021 Tunisian self-coup', '2021年突尼斯自我政变', 'evt.coup', 2021, 2022, [(TUR, 'party', PH_)],
   'President Saied suspended parliament and dismissed the government (25 July 2021), ruled by decree and had a new constitution approved by referendum (25 July 2022).',
   '赛义德总统中止议会并解散政府（2021年7月25日），以政令统治，并经公投通过新宪法（2022年7月25日）。', SRCT)
# the SADR
ev('Western Sahara ceasefire', '西撒哈拉停火', 'evt.treaty', 1991, 1991, [(SAD, 'party', ST_), (MOR, 'party', '')],
   'Under the UN Settlement Plan the ceasefire between Morocco and the Polisario Front took effect on 6 September 1991, monitored by MINURSO.',
   '依联合国解决计划，摩洛哥与波利萨里奥阵线之停火于1991年9月6日生效，由西撒特派团监督。', SRCS)
ev('Guerguerat crisis', '盖尔盖拉特危机', 'evt.war', 2020, 2020, [(SAD, 'party', ''), (MOR, 'party', '')],
   'Moroccan troops cleared a Sahrawi blockade of the Guerguerat crossing (13 November 2020); the Polisario Front declared the ceasefire over and resumed attacks on the berm.',
   '摩洛哥军清除撒拉威人对盖尔盖拉特口岸之封锁（2020年11月13日）；波利萨里奥阵线宣布停火结束，恢复对沙墙之攻击。', SRCS)
EV_IDS = [e for e in EV_IDS if e]

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='Al-Raisuni in the Jebala (1912–1925)', name_zh='杰巴拉之雷苏尼（1912—1925年）', start=1912, end=1925, outcome='i3', related_polity_id=RIF, source=SRCR,
  reason_en='Tested (S295 D5 a, carried from S292 X1231): removed as pasha of Tangier at Spain\'s instance (1912), the sharif Ahmad al-Raisuni led the Jebala tribes '
  'against the Spanish zone from Tazrut (1913–1919), was beaten at the Fondak (1919), submitted to Spain and fought for it (September 1922–1924), and was captured by '
  'Abd el-Krim\'s men (January 1925); he died a prisoner (April 1925). A war leader and, by turns, Spain\'s ally, he proclaimed no government of his own and held no '
  'territory as a state for any length of time (I3; the v1.57 note)',
  reason_zh='检验（S295 D5 a，承自S292 X1231）：谢里夫艾哈迈德·雷苏尼应西班牙之请被免丹吉尔帕夏之职（1912年），自塔兹鲁特率杰巴拉诸部抗西班牙区（1913—1919年），败于丰达克'
  '（1919年），归顺西班牙并为之作战（1922年9月—1924年），为阿卜杜·克里姆之部所俘（1925年1月），死于囚中（1925年4月）。其为战事首领，时为西班牙之盟友，未宣布自己之政府，'
  '亦未以国家形式长期据有领土（I3；v1.57注）')
X(name_en='Al-Hiba and Merebbi Rebbo at Kerdous and in the Anti-Atlas (1912–1934)', name_zh='凯尔杜斯与反阿特拉斯山中之希巴与梅雷比·雷博（1912—1934年）', start=1912, end=1934,
  outcome='i3', related_polity_id=ALA, source=SRCR,
  reason_en='Tested (S295 D6 a, carried from S292 X1232): after his defeat at Sidi Bou Othman (6 September 1912) and his expulsion from Taroudant (January 1913) al-Hiba, '
  'still styled sultan, found refuge with Addi Ou Ahmed at Kerdous in the Anti-Atlas (1915), received German envoys and died there (23 June 1919); his brother Merebbi '
  'Rebbo led the resistance in the Anti-Atlas and the Sahara until the French and Spanish campaigns of 1934. A pretender sheltered by a local notable, with followers '
  'but no governed territory of his own (I3)',
  reason_zh='检验（S295 D6 a，承自S292 X1232）：西迪布奥特曼之败（1912年9月6日）与被逐出塔鲁丹特（1913年1月）后，仍称苏丹之希巴于反阿特拉斯山之凯尔杜斯受阿迪·乌·艾哈迈德'
  '庇护（1915年），接见德国使者，卒于该地（1919年6月23日）；其弟梅雷比·雷博于反阿特拉斯山与撒哈拉领导抵抗，至1934年法西两国之征讨。为受地方显贵庇护之觊觎者，有追随者而无'
  '自己治理之领土（I3）')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
# no relation added: the Rif's protectorate setting is recorded in the span note and the administrations
ADM = []
FRA = ';'.join((FR_B, FR_J, FR_2R, FR_2E, FR_3, FR_V, FR_4, FR_5))
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, q in [
        ('French Algeria (1830–1962)', '法属阿尔及利亚（1830—1962年）', 'colony', 1830, 1962, FRA, REG, 'DZA', C,
         'From the capture of Algiers (5 July 1830) to independence (5 July 1962): a colony conquered to the Sahara (Abdelkader\'s emirate P00978, Constantine P02255 and '
         'Kabylia), from 1848 three departments of France with the Southern Territories (1902) under the governor-general; under the French State 1940–1942 and the '
         'Free French from 1943; the Algerian War 1954–1962 (X1179).', '自攻占阿尔及尔（1830年7月5日）至独立（1962年7月5日）：征服至撒哈拉之殖民地（阿卜杜卡迪尔之酋长国P00978、'
         '君士坦丁P02255与卡比利亚），1848年起为法国三省，另有南方领地（1902年），隶总督；1940—1942年属法兰西国，1943年起属自由法国；1954—1962年阿尔及利亚战争（X1179）。', 'Q218272'),
        ('French protectorate of Tunisia (1881–1956)', '法属突尼斯保护国（1881—1956年）', 'protectorate', 1881, 1956, ';'.join((FR_3, FR_V, FR_4)), HUS, 'TUN', C,
         'From the Treaty of Bardo (12 May 1881) and the La Marsa convention (1883) to independence (20 March 1956): the Husainid beys reigned under a French resident-general '
         'who ran the administration (X1180).', '自巴尔杜条约（1881年5月12日）与马尔萨协定（1883年）至独立（1956年3月20日）：侯赛因王朝诸贝伊于主持行政之法国总驻扎官之下在位（X1180）。', 'Q2017684'),
        ('Axis-occupied Tunisia (1942–1943)', '轴心国占领之突尼斯（1942—1943年）', 'military_occupation', 1942, 1943, ';'.join((GER, ITA)), '', 'TUN', C,
         'German and Italian forces landed at Tunis after Operation Torch (9 November 1942) and held northern Tunisia, with the Vichy resident-general Esteva in place, '
         'until the Axis surrender at Cape Bon (13 May 1943).', '火炬行动后德意军于突尼斯登陆（1942年11月9日），据有突尼斯北部，维希之总驻扎官埃斯特瓦留任，至轴心国于邦角投降'
         '（1943年5月13日）。', 'Q852365'),
        ('French protectorate in Morocco (1912–1956)', '法属摩洛哥保护国（1912—1956年）', 'protectorate', 1912, 1956, ';'.join((FR_3, FR_V, FR_4)), ALA, 'MAR', C,
         'From the Treaty of Fes (30 March 1912) to independence (2 March 1956): the Alaouite sultans reigned under the resident-general, Lyautey first; the Zaian and Rif '
         'wars, Vichy rule to the Allied landings (November 1942), Mohammed V\'s exile (1953–1955) (X1180).', '自非斯条约（1912年3月30日）至独立（1956年3月2日）：阿拉维苏丹于总驻扎官'
         '（首任利奥泰）之下在位；扎扬与里夫之战，维希统治至盟军登陆（1942年11月），穆罕默德五世流亡（1953—1955年）（X1180）。', 'Q907234'),
        ('Spanish protectorate in Morocco (1912–1956)', '西属摩洛哥保护国（1912—1956年）', 'protectorate', 1912, 1956, ';'.join((ES_R, ES_2, ES_S)), ALA, 'MAR', C,
         'From the Franco-Spanish convention of 27 November 1912 to independence (7 April 1956): the northern zone under a Spanish high commissioner at Tetouan and the '
         'sultan\'s khalifa, and the southern zone of Cape Juby (to 1958); the Rif War (1921–1926), the base of Franco\'s rising (July 1936) (X1180).',
         '自1912年11月27日法西协定至独立（1956年4月7日）：北区由驻得土安之西班牙高级专员与苏丹之哈里发治理，另有朱比角南区（至1958年）；里夫战争（1921—1926年），佛朗哥起事之'
         '基地（1936年7月）（X1180）。', 'Q457242'),
        ('Tangier International Zone (1925–1956)', '丹吉尔国际区（1925—1956年）', 'international_administration', 1925, 1956, ';'.join((FR_3, ES_R, GBR, ITA, FR_4, ES_S)), ALA, 'MAR', C,
         'Under the Tangier statute (1923, in force 1924) an international administration with a legislative assembly governed the city from 1 June 1925 (Italy from 1928) '
         'nominally under the sultan, until its reintegration into Morocco (29 October 1956); Spain occupied it from 1940 to 1945.', '依丹吉尔规约（1923年，1924年生效），'
         '国际行政与立法议会自1925年6月1日起治理该城（意大利1928年加入），名义上属苏丹，至复归摩洛哥（1956年10月29日）；1940—1945年为西班牙所占。', 'Q3497642'),
        ('Spanish occupation of Tangier (1940–1945)', '西班牙占领丹吉尔（1940—1945年）', 'military_occupation', 1940, 1945, ES_S, '', 'MAR', C,
         'Spanish-led troops entered Tangier (14 June 1940) and Spain incorporated it into its zone (4 November 1940) until it restored the international regime (11 October 1945).',
         '西班牙指挥之军队进入丹吉尔（1940年6月14日），西班牙将其并入己区（1940年11月4日），至恢复国际体制（1945年10月11日）。', ''),
        ('Spanish Sahara (1884–1976)', '西属撒哈拉（1884—1976年）', 'colony', 1884, 1976, ';'.join((ES_R, ES_2, ES_S)), '', 'ESH', C,
         'From the protectorate over the Río de Oro coast (26 December 1884) and Saguia el Hamra (1904): the interior occupied from 1934, part of Spanish West Africa (1946), '
         'an overseas province (1958), until Spain left under the Madrid Accords (26 February 1976).', '自里奥德奥罗沿海之保护国（1884年12月26日）与萨基亚阿姆拉（1904年）起：'
         '1934年起占领内陆，属西属西非（1946年），为海外省（1958年），至西班牙依马德里协定撤离（1976年2月26日）。', 'Q689837'),
        ('Spanish Ifni (1934–1969)', '西属伊夫尼（1934—1969年）', 'colony', 1934, 1969, ';'.join((ES_2, ES_S)), '', 'MAR', C,
         'Ceded by Morocco in 1860 but occupied only in 1934; besieged in the Ifni War (1957–1958), a Spanish province from 1958, retroceded to Morocco (30 June 1969).',
         '1860年摩洛哥割让，至1934年方被占领；伊夫尼战争（1957—1958年）中被围，1958年起为西班牙之省，归还摩洛哥（1969年6月30日）。', 'Q763141'),
        ('Mauritanian Western Sahara (1976–1979)', '毛里塔尼亚治下之西撒哈拉（1976—1979年）', 'military_occupation', 1976, 1979, MAU, '', 'ESH', C,
         'Tiris al-Gharbiyya, the southern third of the territory assigned to Mauritania by the partition of 14 April 1976, abandoned after the peace with the Polisario Front '
         '(5 August 1979) and taken over by Morocco.', '依1976年4月14日之分割划归毛里塔尼亚之南部三分之一（西提里斯），与波利萨里奥阵线媾和（1979年8月5日）后放弃，为摩洛哥接管。', 'Q4458092'),
        ('Moroccan-administered Western Sahara (from 1976)', '摩洛哥治下之西撒哈拉（1976年以来）', 'military_occupation', 1976, '', MOR, '', 'ESH', C,
         'The territory west of the berm, about four-fifths of Western Sahara, held by Morocco since the Spanish withdrawal (1976) and Mauritania\'s (1979) and governed as '
         'its "southern provinces"; listed by the UN as a non-self-governing territory and claimed by the SADR (P01264). Recorded as an administration, not counted in the '
         'kingdom\'s area (S295 D7 a).', '沙墙以西、约占西撒哈拉五分之四之地区，自西班牙（1976年）与毛里塔尼亚（1979年）撤离以来为摩洛哥所据，作为其“南部诸省”治理；联合国列为'
         '非自治领土，撒拉威共和国（P01264）主张其主权。记为行政区，不计入王国面积（S295 D7 a）。', '')]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX if nm != 'Moroccan-administered Western Sahara (from 1976)' else ';'.join((W, SA, WW)), **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); no flag (§7c)
for pid_, name, rel_, q, nen, nzh in [
        (MOR, 'Morocco', 'same', 'Q1028', 'Snapshots 1956 to 2024 after independence (380.3 in 1956–1957, 405.8 from 1958, 406.5 from 1976, Western Sahara not drawn); the same layer name covers the sultanate before 1912 (date_check)',
         '独立后快照1956—2024年（1956—1957年380.3，1958年起405.8，1976年起406.5，未绘西撒哈拉）；同一图层名亦涵盖1912年前之苏丹国（date_check）'),
        (ALG, 'People\'s Democratic Republic of Algeria', 'same', 'Q262', 'Snapshots 1963 to 2024 (2323.5–2323.8); the data starts in 1962 (date_check)', '快照1963—2024年（2323.5—2323.8）；本数据始于1962年（date_check）'),
        (TUK, 'Republic of Tunisia', 'part', 'Q948', 'The layer starts in 1956 and covers the kingdom (151.5)', '图层始于1956年，涵盖王国时期（151.5）'),
        (TUR, 'Republic of Tunisia', 'part', 'Q948', 'Snapshots 1958 to 2024 (151.5–151.7); 1956–1957 is the kingdom (P01148)', '快照1958—2024年（151.5—151.7）；1956—1957年为王国（P01148）'),
        (RIF, 'Republic of the Rif', 'same', 'Q37102', 'Snapshots 1922 to 1925 (4.9, then 9.7 from 1924); the data has 1921–1926 (date_check)', '快照1922—1925年（4.9，1924年起9.7）；本数据为1921—1926年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. flags (§7c): the national flags, attested by law
FLG = [
    (MOR, 1956, '', 'Flag of Morocco.svg', 'Flag of Morocco', '摩洛哥国旗', C, SRCM,
     'The red flag with the green pentagram, adopted by Sultan Yusuf\'s dahir of 17 November 1915 under the protectorate and kept at independence (enwiki "Flag of Morocco").',
     '红底绿色五角星旗，保护国时期优素福苏丹1915年11月17日敕令所定，独立后沿用（英文维基“摩洛哥国旗”）。'),
    (ALG, 1962, '', 'Flag of Algeria.svg', 'Flag of Algeria', '阿尔及利亚国旗', C, SRCA,
     'The green and white flag with the red crescent and star of the FLN and the Provisional Government, raised at independence (3 July 1962) and fixed by the law of 25 April 1963 (enwiki "Flag of Algeria").',
     '民族解放阵线与临时政府之绿白两色红新月星旗，独立时（1962年7月3日）升起，1963年4月25日法律确定（英文维基“阿尔及利亚国旗”）。'),
    (TUK, 1956, 1957, 'Flag of the Beylik of Tunis (1831–1881) and Tunisia (1881–1959).svg', 'Flag of Tunisia', '突尼斯国旗', PR, SRCT,
     'The beylical red flag with the crescent and star in a white disc (P00858, 1831), kept under the protectorate and at independence (enwiki "Flag of Tunisia").',
     '贝伊之红底白圆中新月星旗（P00858，1831年），保护国时期与独立时沿用（英文维基“突尼斯国旗”）。'),
    (TUR, 1957, 1959, 'Flag of the Beylik of Tunis (1831–1881) and Tunisia (1881–1959).svg', 'Flag of Tunisia', '突尼斯国旗', PR, SRCT,
     'The same flag, kept by the republic until the constitution of 1 June 1959 described it (art. 4).', '同一旗帜，共和国沿用至1959年6月1日宪法（第4条）加以规定。'),
    (TUR, 1959, '', 'Flag of Tunisia.svg', 'Flag of Tunisia', '突尼斯国旗', C, SRCT,
     'The flag of the constitutions of 1959, 2014 and 2022, its proportions fixed by the law of 30 June 1999 and its design standardised in 2022 (enwiki "Flag of Tunisia").',
     '1959、2014与2022年宪法所定之国旗，1999年6月30日法律定其比例，2022年统一图样（英文维基“突尼斯国旗”）。'),
    (SAD, 1991, '', 'Flag of the Sahrawi Arab Democratic Republic.svg', 'Flag of the Sahrawi Republic', '撒拉威共和国国旗', C, SRCS,
     'The black, white and green tricolour with a red triangle and a red crescent and star, adopted at the proclamation (27 February 1976); the row starts with the span (1991).',
     '黑白绿三色旗，旗杆侧红三角，中有红新月星，宣布成立时（1976年2月27日）采用；本行自时段之始（1991年）起。'),
    (RIF, 1921, 1926, 'Flag of the Republic of the Rif.svg', 'Flag of the Rif Republic', '里夫共和国国旗', PR, SRCR,
     'The red flag with a white lozenge bearing a green crescent and star, shown in the enwiki infobox and in photographs of the Riffian forces.',
     '红底白菱形中绿新月星旗，见于英文维基信息框与里夫军队之照片。')]
for pid_, s_, e_, fn, nen_, nzh_, cert, src, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official' if pid_ != RIF else 'attested', source=src, name_en=nen_, name_zh=nzh_,
               certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states graded in G10–G11 (Spain, Italy, France) and with the Egyptian phases of S294.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
RT = {
  MOR: [CC(g('C', 'Moroccanisation after the protectorate.', '保护国后之经济本土化。'), g('C', 'Army formed; the Rif revolt crushed.', '组建军队；镇压里夫起事。'), OR, OR,
           g('B', 'The monarchy prevailed over the parties.', '王权压倒诸党派。'), OR),
        CC(OR, g('C', 'Sand War stalemate; two coups survived.', '沙之战相持；挺过两次政变。'), OR, OR, g('C', 'Rule by decree; repression of the left.', '以敕令统治；镇压左派。'), g('C', 'Disappearances of the Years of Lead.', '“铅灰岁月”之失踪事件。')),
        CC(g('C', 'Debt crisis and structural adjustment.', '债务危机与结构调整。'), g('B', 'Held the Sahara with the berms.', '以沙墙据守撒哈拉。'), OR, OR,
           g('C', 'Gradual opening to the alternance.', '逐步开放至轮替政府。'), OR),
        CC(g('B', 'Growth, free-trade deals and Tanger Med.', '经济增长、自贸协定与丹吉尔地中海港。'), OR, g('B', 'Amazigh culture recognised.', '承认阿马齐格文化。'), g('B', 'Tanger Med port and motorways.', '丹吉尔地中海港与高速公路。'),
           g('B', 'Truth commission and new family code.', '真相委员会与新家庭法。'), g('B', 'Family code of 2004.', '2004年家庭法。')),
        CC(g('B', 'Car and phosphate exports grew.', '汽车与磷酸盐出口增长。'), g('C', 'A modernised but untested army.', '现代化而未经实战之军队。'), g('B', 'Tamazight official; global sport events.', '阿马齐格语列为官方语言；举办国际体育赛事。'),
           g('B', 'Africa\'s first high-speed rail.', '非洲首条高速铁路。'), g('B', 'Heads of government from elections.', '政府首脑出自选举。'), g('C', 'Youth unemployment; Rif protests.', '青年失业；里夫抗议。'))],
  ALG: [CC(g('D', 'Settler exodus and economic collapse.', '移民出走，经济崩溃。'), g('C', 'Sand War with Morocco.', '与摩洛哥之沙之战。'), OR, OR, g('D', 'Factional strife and the FFS revolt.', '派系斗争与社会主义力量阵线起事。'),
           g('D', 'A million settlers fled; war damage.', '百万移民出逃；战争创伤。')),
        CC(g('B', 'Oil and gas nationalised; heavy industry.', '石油与天然气国有化；重工业。'), OR, g('C', 'Arabisation of schools.', '学校阿拉伯化。'), OR, g('B', 'A stable centralised state.', '稳定之集权国家。'), OR),
        CC(g('C', 'Oil boom, then the 1986 collapse.', '石油繁荣，继而1986年崩溃。'), OR, OR, OR, g('C', 'Single party; the 1988 riots.', '一党制；1988年骚乱。'), OR),
        CC(g('D', 'Debt crisis and shortages.', '债务危机与短缺。'), OR, g('B', 'A free press and parties.', '自由报刊与政党。'), OR, g('D', 'Elections cancelled by the army.', '选举为军方取消。'), OR),
        CC(g('D', 'War and IMF adjustment.', '战争与国际货币基金组织之调整。'), g('C', 'A brutal counter-insurgency.', '残酷之反叛乱战争。'), g('D', 'Writers and journalists murdered.', '作家与记者遇害。'), OR,
           g('D', 'Army rule during civil war.', '内战中之军方统治。'), g('D', 'Massacres of civilians.', '屠杀平民。')),
        CC(g('B', 'Hydrocarbon revenues; foreign debt repaid.', '油气收入；偿清外债。'), g('B', 'A large, well-armed army.', '庞大而装备精良之军队。'), OR, OR, g('C', 'Long presidency; the Hirak.', '长期总统任期；“希拉克”运动。'),
           g('C', 'Civil concord; youth unemployment.', '民事和睦；青年失业。'))],
  TUK: [CC(OR, g('D', 'No army of its own yet.', '尚无自己之军队。'), OR, OR, g('C', 'A transitional government.', '过渡政府。'), g('B', 'Code of Personal Status (1956).', '个人地位法（1956年）。'))],
  TUR: [CC(OR, g('D', 'Defeated at Bizerte (1961).', '败于比塞大（1961年）。'), g('B', 'Secular education reform.', '世俗教育改革。'), OR, g('B', 'Republic and the 1959 constitution.', '共和与1959年宪法。'), g('B', 'Women\'s rights code applied.', '推行妇女权利法典。')),
        CC(g('B', 'Growth under Nouira after 1970.', '1970年后努伊拉治下之增长。'), OR, g('B', 'Mass schooling and secular culture.', '普及教育与世俗文化。'), OR, g('C', 'Single party; president for life.', '一党制；终身总统。'),
           g('C', 'Black Thursday (1978).', '黑色星期四（1978年）。')),
        CC(g('D', 'Fiscal crisis and bread riots.', '财政危机与面包骚乱。'), OR, OR, OR, g('D', 'Succession crisis of an ailing president.', '病弱总统之继承危机。'), g('C', 'Bread riots (1984).', '面包骚乱（1984年）。')),
        CC(g('B', 'Steady growth and tourism.', '稳定增长与旅游业。'), OR, OR, OR, g('C', 'A police state of the RCD.', '宪政民主联盟之警察国家。'), g('C', 'Repression; regional inequality.', '压制；地区不平等。')),
        CC(g('C', 'The revolution\'s economic shock.', '革命之经济冲击。'), OR, g('B', 'Free expression and press.', '言论与新闻自由。'), OR, g('B', 'A consensus constitution drafted.', '起草共识宪法。'),
           g('C', 'Political assassinations (2013).', '政治暗杀（2013年）。')),
        CC(g('C', 'Stagnation after the 2015 attacks.', '2015年恐袭后之停滞。'), OR, g('B', 'Free press; Nobel Peace Prize (2015).', '新闻自由；诺贝尔和平奖（2015年）。'), OR, g('B', 'Democratic elections and alternation.', '民主选举与轮替。'), OR),
        CC(g('C', 'Debt stress; IMF talks stalled.', '债务压力；与国际货币基金组织谈判停滞。'), OR, OR, OR, g('D', 'Rule by decree; opponents jailed.', '以政令统治；反对者入狱。'), g('C', 'Emigration and a crackdown on migrants.', '移民外流与打压移民。'))],
  SAD: [CC(g('D', 'Aid-dependent refugee camps.', '依赖援助之难民营。'), g('C', 'Polisario army; war resumed 2020.', '波利萨里奥军队；2020年战事重启。'), OR, g('D', 'No industry; desert camps.', '无工业；沙漠营地。'),
           g('C', 'One-party government in exile.', '流亡中之一党政府。'), g('D', 'Fifty years in refugee camps.', '难民营中五十年。'))],
  RIF: [CC(g('D', 'War economy under blockade.', '封锁下之战争经济。'), g('A', 'Destroyed a Spanish army at Annual.', '于安瓦勒歼灭西班牙一军。'), OR, OR, g('B', 'A modern ministry, army and taxes.', '新式内阁、军队与赋税。'),
           g('C', 'Gas attacks and famine.', '毒气攻击与饥荒。'))]}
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
