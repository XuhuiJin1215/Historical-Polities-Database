"""S308 — S3-G13-B10a: the modern states of the western Sahel and Senegambia — the Islamic Republic of Mauritania (P01168), the Republic
of Senegal (P01177), The Gambia as a Commonwealth realm (P01205) and the Republic of The Gambia (P01231), the Republic of Guinea-Bissau
(P01243), the Republic of Cabo Verde (P01259) and the Republic of Guinea (P01158); the Mali Federation (S297 C075) and the Senegambia
Confederation (C080) tested; administrations (W10) of French Senegal, Mauritania and Guinea, British Gambia, Portuguese Guinea and Cabo
Verde. B10 was split by Xuhui (S308, 2026-11-25: "Split B10a / B10b"); Mali, Burkina Faso and Niger follow in B10b. Standards v1.60.
Every ruler row checked against English Wikipedia (the lists named in the sources; read in the built-in browser through the API,
2026-11-25) and against WorldStatesmen ("Mauritania", "Senegal", "The Gambia", "Guinea-Bissau", "Cabo Verde", "Guinea"; built-in
browser). Office changes after June 2026 checked by web search (Cabo Verde: Hopffer Almada acting 15 September–15 November 2026, Neves
re-elected 15 November 2026, Carvalho prime minister from 19 June 2026; Guinea-Bissau: Horta N'Tam's transition; no change elsewhere).
Spans, re-phasing, rulers, dated attributes, per-phase measures, events, names, records, administrations (W10), crosswalk (Cliopatria
v0.21, cloned 2026-11-25), flags (§7c) and ratings (rubric v2.1).
PROPOSED 2026-11-25 (S308). Report notes/sessions/2026-11-25-S308-G13-B10a.md. Templates: changes/S296_G12_B12.py, changes/S307_G13_B9b.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Mali Federation (20 June–20 August 1960): 'a' recorded i3 (independent for two months; self-governing inside the French Community
     before) | 'b' added as a polity (1960), Senegal and the Sudanese Republic starting at the break-up.
  D2 The Senegambia Confederation (1982–1989): 'a' recorded non_polity (I5 v1.12: confederal president, council, assembly and a joint
     army, but each member kept its own foreign relations, UN seat and treaties; outsiders never dealt with it as a unit) | 'b' added as a
     confederation 1982–1989 with Senegal and The Gambia `member_of`.
  D3 Senegal 1962–1974 (the UPS the only party in practice from 1966, PRA-Senegal absorbed): 'a' presidential throughout from 1962 (no
     party was banned by law for that reason after 1964; opposition re-legalised in stages from 1974) | 'b' a one-party phase 1966–1974
     (gov.party) with Abdou Diouf's prime ministership 1970–1974 entered.
Run from the repo root:  python changes/S308_G13_B10a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S308')
DATE = '2026-11-25'
W, CLIO = 'enwiki', 'cliopatria'
MRT, SEN, GMR, GMB, GNB, CPV, GIN = 'P01168', 'P01177', 'P01205', 'P01231', 'P01243', 'P01259', 'P01158'
ALL = [MRT, SEN, GMR, GMB, GNB, CPV, GIN]
GBR, POR, PRP = 'P00859', 'P00528', 'P01059'
FR = {'P00949': (1814, 1830), 'P00972': (1830, 1848), 'P01001': (1848, 1852), 'P01008': (1852, 1870), 'P01033': (1870, 1940),
      'P02099': (1940, 1942), 'P01115': (1940, 1958), 'P01157': (1958, 2026)}
TAG = ('S3-G13-B10a (S308): ', 'S3-G13-B10a（S308）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-11-25)
S = dict(
    MR=('enwiki_mauritania_g13b10a', 'English Wikipedia, "List of heads of state of Mauritania", "List of prime ministers of Mauritania", '
        '"Mauritania", "Demographics of Mauritania", "Colonial Mauritania", "Mauritania–Senegal Border War", the coups of 1978, 1984, 2005 and '
        '2008, "Flag of Mauritania" (read through the API in the built-in browser, S308)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Mauritania',
        'Moktar Ould Daddah 28 November 1960–10 July 1978 (prime minister to 20 August 1961); Mustafa Ould Salek to 3 June 1979; Louly to 4 January '
        '1980; Haidalla to 12 December 1984; Taya to 3 August 2005; Ely Ould Mohamed Vall (CMJD) to 19 April 2007; Abdallahi to 6 August 2008; '
        'Abdel Aziz (High Council of State) to 15 April 2009; Ba Mamadou Mbaré interim to 5 August 2009; Abdel Aziz to 1 August 2019; Ghazouani. '
        'Prime minister post abolished 20 August 1961–6 April 1979. UN population estimates 0.84 million (1960) … 4.38 (2019).'),
    WMR=('worldstatesmen_mauritania_g13b10a', 'WorldStatesmen, "Mauritania" (B. Cahoon; Mauritania.htm, read in the built-in browser, S308)',
         'https://www.worldstatesmen.org/Mauritania.htm',
         'Independent list: Daddah president 28 November 1960–10 July 1978 (prime minister acting as head of state to 25 September 1961); Salek '
         'president of the Military Committee of National Restoration 10 July 1978–6 April 1979, then of the Military Committee for National '
         'Salvation to 3 June 1979; Louly, Haidalla, Taya (CMSN) to 18 April 1992; Taya president to 3 August 2005; Vall (CMJD); Abdallahi; Abdel Aziz '
         'president of the High Council of State 6 August 2008–15 April 2009; Ba Mamadou dit M\'Baré interim to 5 August 2009; Abdel Aziz to 1 August 2019 '
         '(Laghdaf acting 14 October–24 November 2012); Ghazouani. PPM the only legal party October 1961–July 1978. Protectorate 12 May 1903, civil '
         'territory 18 October 1904, colony 12 January 1920, autonomy 28 November 1958. Flags 1 April 1959–28 November 2017, adopted 28 November 2017.'),
    SN=('enwiki_senegal_g13b10a', 'English Wikipedia, "List of presidents of Senegal", "Prime Minister of Senegal", "Mamadou Dia", "Senegal", '
        '"Demographics of Senegal", "Mali Federation", "Senegambia Confederation", "Casamance conflict", "History of Senegal" (read through the API '
        'in the built-in browser, S308)', 'https://en.wikipedia.org/wiki/President_of_Senegal',
        'Senghor 6 September 1960–31 December 1980; Diouf 1 January 1981–1 April 2000; Wade to 2 April 2012; Sall to 2 April 2024; Faye. Prime '
        'ministers: Dia 18 May 1960 (in office from 1957 under autonomy)–18 December 1962; post abolished to 26 February 1970. Mali Federation '
        'independent 20 June 1960, dissolved by Senegal\'s withdrawal 20 August 1960; Senegambia Confederation 1 February 1982–30 September 1989.'),
    WSN=('worldstatesmen_senegal_g13b10a', 'WorldStatesmen, "Senegal" (B. Cahoon; Senegal.html with French West Africa, read in the built-in '
         'browser, S308)', 'https://www.worldstatesmen.org/Senegal.html',
         'Independent list: Dia president of the Council 20 June–5 September 1960 and prime minister 24 January 1959–18 December 1962; Senghor 5 '
         'September 1960–31 December 1980; Diouf 1 January 1981–1 April 2000 (president of Senegambia 1 February 1982–30 September 1989); Wade; Sall; '
         'Faye from 2 April 2024. UPS the ruling party 1960–1974; PDS founded 31 July 1974. French reoccupation 25 January 1817; French West Africa '
         '16 June 1895; autonomy 25 November 1958; Mali Federation 4 April 1959; withdrawal 20 August 1960. Flag adopted 20 August 1960.'),
    GM=('enwiki_gambia_g13b10a', 'English Wikipedia, "List of heads of state of the Gambia", "The Gambia (1965–1970)", "The Gambia", '
        '"Demographics of the Gambia", "1981 Gambian coup attempt", "1994 Gambian coup d\'état", "2016–2017 Gambian constitutional crisis", '
        '"Gambia Colony and Protectorate" (read through the API in the built-in browser, S308)', 'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_the_Gambia',
        'Elizabeth II 18 February 1965–24 April 1970; governors-general Sir John Paul to 9 February 1966, Sir Farimang Singateh to 24 April 1970; '
        'prime minister Jawara. Presidents: Jawara 24 April 1970–22 July 1994; Jammeh chairman of the AFPRC to 6 November 1996, president to 21 '
        'January 2017; Barrow from 19 January 2017.'),
    WGM=('worldstatesmen_gambia_g13b10a', 'WorldStatesmen, "The Gambia" (B. Cahoon; Gambia.html, read in the built-in browser, S308)',
         'https://www.worldstatesmen.org/Gambia.html',
         'Independent list: the Queen 18 February 1965–24 April 1970; governors-general Paul to 9 February 1966, Singhateh to 24 April 1970 (acting '
         'to 11 August 1966; Alieu Jack acting January–April 1970); prime minister Jawara 4 October 1963–24 April 1970; Jawara president 24 April '
         '1970–22 July 1994 (Kukoi Samba Sanyang in rebellion 30 July–5 August 1981); Jammeh chairman of the AFPRC to 26 July 1996, head of state to 18 '
         'October 1996, president to 21 January 2017; Barrow from 19 January 2017 (in Dakar to 26 January 2017). Gambia a separate colony 28 '
         'November 1888, protectorate 1894, colony and protectorate 11 January 1901; Senegambia 1 February 1982–30 September 1989.'),
    GW=('enwiki_guinea_bissau_g13b10a', 'English Wikipedia, "List of heads of state of Guinea-Bissau", "List of heads of government of '
        'Guinea-Bissau", "Guinea-Bissau", "Demographics of Guinea-Bissau", "Guinea-Bissau Civil War", the coups of 1980, 2003, 2012 and 2025, '
        '"Portuguese Guinea", "Boe, Guinea-Bissau" (read through the API in the built-in browser, S308)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Guinea-Bissau',
        'Luís Cabral chairman of the Council of State 24 September 1973–14 November 1980; Vieira chairman of the Council of the Revolution to 14 May '
        '1984, of the Council of State 16 May 1984, president from 29 September 1994 to 10 May 1999; Mané 7–14 May 1999; Sanhá acting to 17 February '
        '2000; Yala to 14 September 2003; Seabra 14 days; Rosa acting to 1 October 2005; Vieira to 2 March 2009; Raimundo Pereira acting to 8 '
        'September 2009; Sanhá to 9 January 2012; Pereira acting to 12 April 2012; Kuruma 29 days; Nhamadjo acting 11 May 2012–23 June 2014; Vaz to '
        '27 February 2020; Embaló to 26 November 2025; Incanha one day; Horta Inta-A Na Man transitional president from 27 November 2025. Prime '
        'ministers Mendes 24 September 1973–7 July 1978, Teixeira to 28 September 1978, Vieira to 14 November 1980.'),
    WGW=('worldstatesmen_guinea_bissau_g13b10a', 'WorldStatesmen, "Guinea-Bissau" (B. Cahoon; Guinea-Bissau.htm, read in the built-in browser, S308)',
         'https://www.worldstatesmen.org/Guinea-Bissau.htm',
         'Independent list: Cabral president of the Council of State 24 September 1973–14 November 1980 (in Bissau from 19 October 1974); Vieira '
         'president of the Council of the Revolution to 14 May 1984, of the Council of State 16 May 1984–29 September 1994, president to 7 May 1999; '
         'the same later heads of state within days; Horta Inta-A Na Man transitional from 27 November 2025. PAIGC secretaries-general: Amílcar '
         'Cabral to 20 January 1973, Aristides Pereira 22 July 1973–20 January 1981. Independence declared at Madina do Boé 24 September 1973, '
         'recognised by Portugal 10 September 1974; Portuguese Guinea separated from Cabo Verde 18 March 1879. Flag adopted 24 September 1973.'),
    CV=('enwiki_cabo_verde_g13b10a', 'English Wikipedia, "List of presidents of Cape Verde", "List of prime ministers of Cape Verde", "Cape Verde", '
        '"Demographics of Cape Verde", "Portuguese Cape Verde", "Janira Hopffer Almada", "2026 Cape Verdean presidential election" (read through '
        'the API in the built-in browser and by search, S308)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Cape_Verde',
        'Presidents: Aristides Pereira 8 July 1975–22 March 1991; Mascarenhas Monteiro to 22 March 2001; Pires to 9 September 2011; Fonseca to 9 '
        'November 2021; Neves (Hopffer Almada acting 15 September–15 November 2026; Neves re-elected 15 November 2026). Prime ministers: Pires 8 July '
        '1975–4 April 1991; Veiga to 29 July 2000; Gualberto do Rosário (acting, then prime minister 5 October 2000) to 1 February 2001; Neves to 22 '
        'April 2016; Correia e Silva to 19 June 2026; Carvalho.'),
    WCV=('worldstatesmen_cabo_verde_g13b10a', 'WorldStatesmen, "Cabo Verde (Cape Verde)" (B. Cahoon; Cape_Verde.html, read in the built-in browser, S308)',
         'https://www.worldstatesmen.org/Cape_Verde.html',
         'Independent list: presidents Pereira 5 July 1975–22 March 1991, Mascarenhas Monteiro, Pires, Fonseca, Neves, Hopffer Almada (acting) from '
         '15 September 2026; prime ministers Pires 8 July 1975–4 April 1991, Veiga to 5 October 2000 (Gualberto do Rosário acting from 29 July 2000), '
         'Neves 1 February 2001–22 April 2016, Correia e Silva to 19 June 2026, Carvalho. PAICV the state party 20 January 1981–17 February 1990 '
         '(the leading role abolished). Flags 5 July 1975–25 September 1992, adopted 25 September 1992.'),
    GN=('enwiki_guinea_g13b10a', 'English Wikipedia, "List of heads of state of Guinea", "List of prime ministers of Guinea", "Guinea", '
        '"Demographics of Guinea", "French Guinea", "1958 Guinean constitutional referendum", "Operation Green Sea", the coups of 1984, 2008 and '
        '2021, "2025 Guinean constitutional referendum", "2025 Guinean presidential election" (read through the API in the built-in browser, S308)',
        'https://en.wikipedia.org/wiki/List_of_heads_of_state_of_Guinea',
        'Sékou Touré 2 October 1958–26 March 1984; Beavogui 8 days; Conté 3 April 1984–22 December 2008; Dadis Camara 23 December 2008–3 December '
        '2009; Konaté to 21 December 2010; Condé to 5 September 2021; Doumbouya (transition) to 17 January 2026, elected president from 17 January '
        '2026. Prime ministers: Beavogui 26 April 1972–3 April 1984; Diarra Traoré 5 April–18 December 1984; post abolished to 1996.'),
    WGN=('worldstatesmen_guinea_g13b10a', 'WorldStatesmen, "Guinea" (B. Cahoon; Guinea.html, read in the built-in browser, S308)',
         'https://www.worldstatesmen.org/Guinea.html',
         'Independent list: Sékou Touré 2 October 1958–26 March 1984 (president of the government to 28 January 1961); Conté 3 April 1984–22 December '
         '2008 (president of the CMRN to 5 April 1984); Dadis Camara 24 December 2008–21 December 2010 (left the country December 2009; Konaté acting '
         'from 5 December 2009); Condé; Doumbouya president of the Transition 27 September 2021–17 January 2026, then president. Prime ministers '
         'Beavogui 26 April 1972–3 April 1984. Rivières du Sud colony 1 August 1891, French Guinea 10 March 1893, constitution of 26 September 2025. '
         'Flag adopted 2 October 1958.'),
    NW=('news_offices_2026_g13b10a', 'Web search, November 2026: Reuters, AFP and RTP on the Cabo Verdean presidential election of 15 November '
        '2026 and the interim of Janira Hopffer Almada; Al Jazeera, AFP and allAfrica on Horta N\'Tam\'s transition in Guinea-Bissau', 'https://www.reuters.com/',
        'Neves suspended his functions on 14 September 2026 to campaign; the speaker Hopffer Almada acted as president; Neves re-elected in the first '
        'round (63.8%) on 15 November 2026. Horta N\'Tam sworn in as transitional president for one year on 27 November 2025; a transition charter '
        'bars him from standing.'),
    AD=('enwiki_senegambia_admin_g13b10a', 'English Wikipedia, "French West Africa", "History of Senegal", "Colonial Mauritania", "French Guinea", '
        '"Gambia Colony and Protectorate", "Portuguese Guinea", "Portuguese Cape Verde" (read through the API in the built-in browser, S308); '
        'WorldStatesmen chronologies of the six countries', 'https://en.wikipedia.org/wiki/French_West_Africa',
        'French Senegal from the reoccupation of Saint-Louis (25 January 1817) to 1960; French West Africa 16 June 1895–1958; Mauritania a '
        'protectorate 1903, colony 1920; Rivières du Sud 1882–1891, French Guinea 1891/1893–1958; British Bathurst 1816, Gambia colony 1888, '
        'protectorate 1894; Portuguese Guinea 1879–1974, separated from Cabo Verde; Cabo Verde settled 1462, overseas province 1951–1975.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = {MRT: ';'.join((W, MR, WMR)), SEN: ';'.join((W, SN, WSN)), GMR: ';'.join((W, GM, WGM)), GMB: ';'.join((W, GM, WGM)),
       GNB: ';'.join((W, GW, WGW)), CPV: ';'.join((W, CV, WCV)), GIN: ';'.join((W, GN, WGN))}
SRCN = {p: SRC[p] + ';' + NW for p in (GNB, CPV)}
SRCX = ';'.join((W, AD))

# ------------------------------------------------------------------ vocabulary
d.add_term('places', id='place.madina_do_boe', en='Madina do Boé', zh='马迪纳-多博埃', note_en='Village in the Boé region where the PAIGC '
           'declared the independence of Guinea-Bissau (24 September 1973); its seat to 1974', note_zh='博埃地区村落，几佛独立党于此宣布几内亚比绍独立'
           '（1973年9月24日）；至1974年为其驻地', modern_en='Madina do Boé', modern_zh='马迪纳-多博埃', country='GNB', source=GW)
d.request_wikidata('places', 'place.madina_do_boe', 'Boe, Guinea-Bissau')
for eid, en, zh, nen, nzh, wiki in [
        ('eth.balanta', 'Balanta', '巴兰塔', 'Rice-farming people of coastal Guinea-Bissau, the largest group of the army', '几内亚比绍沿海种稻之民族，军中最大群体', 'Balanta people'),
        ('eth.susu', 'Susu', '苏苏', 'Mande people of coastal Guinea (Conakry) and Sierra Leone', '几内亚（科纳克里）与塞拉利昂沿海之曼德民族', 'Susu people'),
        ('eth.cape_verdean', 'Cape Verdean', '佛得角人', 'The Creole people of the Cabo Verde islands, of mixed African and Portuguese descent', '佛得角群岛之克里奥尔民族，非洲与葡萄牙混合血统', 'Cape Verdeans')]:
    d.add_term('ethnic_groups', id=eid, en=en, zh=zh, note_en=nen, note_zh=nzh, level='people',
               parent='eth.mande_peoples' if eid == 'eth.susu' else ('eth.atlantic_congo_peoples' if eid == 'eth.balanta' else ''), source=W)
    d.request_wikidata('ethnic_groups', eid, wiki)
for tid, en, zh, nen, nzh, src in [
        ('title.chairman_of_the_cmrn_mauritania', 'Chairman of the Military Committee for National Recovery', '全国复兴军事委员会主席',
         'Head of the Mauritanian junta of July 1978–April 1979 (CMRN)', '1978年7月—1979年4月毛里塔尼亚军政府首脑（CMRN）', MR),
        ('title.chairman_of_the_cmsn', 'Chairman of the Military Committee for National Salvation', '全国救国军事委员会主席',
         'Head of state of Mauritania under the CMSN junta (1979–1992)', '全国救国军事委员会军政府下之毛里塔尼亚国家元首（1979—1992年）', MR),
        ('title.chairman_of_the_cmjd', 'Chairman of the Military Council for Justice and Democracy', '正义与民主军事委员会主席',
         'Head of the Mauritanian junta of 2005–2007', '2005—2007年毛里塔尼亚军政府首脑', MR),
        ('title.chairman_of_the_afprc', 'Chairman of the Armed Forces Provisional Ruling Council', '武装部队临时执政委员会主席',
         'Head of the Gambian junta of 1994–1996', '1994—1996年冈比亚军政府首脑', GM),
        ('title.transitional_president', 'Transitional President', '过渡总统',
         'Head of state of a transition after a coup (Guinea 2021–2026, Guinea-Bissau from 2025)', '政变后过渡期之国家元首（几内亚2021—2026年，几内亚比绍2025年起）', GW),
        ('title.secretary_general_of_the_paigc', 'Secretary-General of the PAIGC', '几佛独立党总书记',
         'Leader of the African Party for the Independence of Guinea and Cape Verde, the ruling party of both states', '几内亚和佛得角独立党之领导人，两国之执政党', GW)]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n', source=src)


def P(s, e, en, zh, nen, nzh, short=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10 and short:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    assert n >= 10 or short, (en, s, e)
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
MAND = ('a mandatory boundary (Ph2 a): a change of government type', '强制分界（Ph2 a）：政体变更')
MAND2 = ('mandatory boundaries (Ph2 a) at both ends: changes of government type', '两端均为强制分界（Ph2 a）：政体变更')
MANDC = ('a mandatory boundary (Ph2 a) at its start: a change of government type; the current period', '始于强制分界（Ph2 a）：政体变更；当前时期')

# ------------------------------------------------------------------ 1. fields and spans (legacy polities; spans confirmed)
EXP = {MRT: [('1960', '')], SEN: [('1960', '')], GMR: [('1965', '1970')], GMB: [('1970', '')], GNB: [('1973', '')], CPV: [('1975', '')], GIN: [('1958', '')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))
SPAN = {
    MRT: ('Mauritania', 'Q1025', None,
          'The Islamic Republic of Mauritania, independent from France on 28 November 1960 (autonomous in the French Community from 28 November 1958). '
          'Moktar Ould Daddah\'s Mauritanian People\'s Party absorbed the other parties (October–December 1961) and was the only legal party until the '
          'coup of 10 July 1978 (S308: the months before the merger are counted with the one-party phase). Mauritania held the southern third of '
          'Western Sahara (Tiris al-Gharbiyya) 1976–1979 (an administration, A0680). The military committees ruled 1978–1992 (CMRN, then CMSN); the '
          'constitution of 1991 and Taya\'s election (1992) opened the elected presidency; the coups of 2005 and 2008 and the transitions of 2007 '
          'and 2009 are phases (v1.9). Evidence tier A (I4 v1.24).',
          '毛里塔尼亚伊斯兰共和国，1960年11月28日脱离法国独立（1958年11月28日起于法兰西共同体内自治）。穆克塔尔·乌尔德·达达赫之毛里塔尼亚人民党吸收他党（1961年10—12月），'
          '为唯一合法政党，至1978年7月10日政变（S308：合并前数月计入一党制阶段）。1976—1979年据西撒哈拉南部三分之一（西提里斯，行政区A0680）。1978—1992年军事委员会执政'
          '（全国复兴军事委员会，继为全国救国军事委员会）；1991年宪法与塔亚当选（1992年）开启民选总统制；2005与2008年政变及2007与2009年过渡为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    SEN: ('Senegal', 'Q1041', None,
          'The Republic of Senegal. Autonomous in the French Community from 25 November 1958, it formed the Mali Federation with the Sudanese Republic '
          '(4 April 1959), independent on 20 June 1960; Senegal withdrew on 20 August 1960 and its independence starts there (the federation is X1358, '
          'S308 D1 a). Senghor\'s presidency beside Mamadou Dia\'s government ended in the crisis of December 1962 and the presidential constitution of '
          '1963 (S308 D3 a: presidential from 1962, the UPS dominant). The Senegambia Confederation with The Gambia (1982–1989) is recorded as X1359 '
          '(S308 D2 a). Peaceful alternations in 2000, 2012 and 2024. Evidence tier A (I4 v1.24).',
          '塞内加尔共和国。1958年11月25日起于法兰西共同体内自治，与苏丹共和国组成马里联邦（1959年4月4日），1960年6月20日独立；塞内加尔于1960年8月20日退出，其独立自此起算'
          '（联邦另记为X1358，S308 D1 a）。桑戈尔任总统、马马杜·迪亚主政府之格局终于1962年12月危机与1963年总统制宪法（S308 D3 a：1962年起为总统制，塞内加尔进步联盟居主导）。'
          '与冈比亚之塞内冈比亚邦联（1982—1989年）另记为X1359（S308 D2 a）。2000、2012与2024年和平政党轮替。证据等级A（I4 v1.24）。'),
    GMR: ('The Gambia (1965–1970)', 'Q7735661', None,
          'The Gambia as a Commonwealth realm, from independence (18 February 1965) to the republic (24 April 1970, R1): Elizabeth II as queen, a '
          'governor-general and Dawda Jawara\'s government. Evidence tier A (I4 v1.24).',
          '英联邦王国时期之冈比亚，自独立（1965年2月18日）至共和（1970年4月24日，R1）：伊丽莎白二世为女王，设总督，达乌达·贾瓦拉主政府。证据等级A（I4 v1.24）。'),
    GMB: ('The Gambia', 'Q1005', None,
          'The Republic of The Gambia from 24 April 1970 (R1). Jawara\'s presidency survived the coup attempt of 1981 with Senegalese troops; the '
          'Senegambia Confederation (1982–1989, X1359), Jammeh\'s coup of 22 July 1994, the Second Republic (constitution of 1997, Jammeh elected 1996) '
          'and Barrow\'s presidency after the crisis of 2016–2017 are phases (v1.9). Evidence tier A (I4 v1.24).',
          '1970年4月24日起之冈比亚共和国（R1）。贾瓦拉之总统任期赖塞内加尔军队度过1981年政变未遂；塞内冈比亚邦联（1982—1989年，X1359）、1994年7月22日贾梅政变、第二共和国'
          '（1997年宪法，贾梅1996年当选）及2016—2017年危机后之巴罗任期为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    GNB: ('Guinea-Bissau', 'Q1007', None,
          'Independence declared by the PAIGC at Madina do Boé (24 September 1973) while it administered most of the countryside; recognised by most UN '
          'members within months and by Portugal on 10 September 1974 (I1, as Eritrea 1991). The PAIGC was the leading force of state and society, but the '
          'state never proclaimed itself Marxist–Leninist, so v1.14 does not apply. The coup of 1980 (Vieira\'s Council of the Revolution), the '
          'single party restored in 1984, the multiparty opening of 1991, the civil war (1998–1999), the coups of 2003, 2012 and 2025 and their '
          'transitions are phases (v1.9). Evidence tier A (I4 v1.24).',
          '几佛独立党于马迪纳-多博埃宣布独立（1973年9月24日），其时治理大部分乡村；数月内获多数联合国成员承认，1974年9月10日获葡萄牙承认（I1，同1991年厄立特里亚）。几佛独立党'
          '为国家与社会之领导力量，然国家从未自称马克思列宁主义国家，故不适用v1.14。1980年政变（维埃拉之革命委员会）、1984年恢复一党制、1991年多党开放、内战（1998—1999年）、'
          '2003、2012与2025年政变及其过渡为阶段（v1.9）。证据等级A（I4 v1.24）。'),
    CPV: ('Cape Verde', 'Q1011', None,
          'Independence from Portugal (5 July 1975), governed by the PAIGC (from 1981 the PAICV) as a one-party state; the party\'s leading role was '
          'repealed on 17 February 1990 (WorldStatesmen), multiparty elections were held in January 1991 and a new constitution adopted in 1992. The '
          'party was the constitutional leading force, but the state never proclaimed itself Marxist–Leninist, so v1.14 does not apply (S308: kept; '
          'WorldStatesmen calls the PAICV Marxist–Leninist in 1981–1990). Evidence tier A (I4 v1.24).',
          '1975年7月5日脱离葡萄牙独立，由几佛独立党（1981年起为佛得角独立党）以一党制治理；1990年2月17日废除该党之领导地位（WorldStatesmen），1991年1月举行多党选举，'
          '1992年通过新宪法。该党为宪法所定之领导力量，然国家从未自称马克思列宁主义国家，故不适用v1.14（S308：维持；WorldStatesmen称1981—1990年之佛得角独立党为马克思列宁主义政党）。'
          '证据等级A（I4 v1.24）。'),
    GIN: ('Guinea', 'Q1006', None,
          'Independence by referendum (28 September 1958; proclaimed 2 October 1958). Sékou Touré\'s PDG party-state (the People\'s Revolutionary Republic '
          '1978–1984) was not constitutionally Marxist–Leninist, so v1.14 does not apply; one polity under the republic rule (v1.9) through the coups '
          'of 1984, 2008 and 2021, the elected presidencies of Conté and Condé, and the constitution of 26 September 2025 under which Doumbouya was '
          'elected (inaugurated 17 January 2026). Evidence tier A (I4 v1.24).',
          '经公投独立（1958年9月28日；10月2日宣布）。塞古·杜尔之几内亚民主党党国（1978—1984年称人民革命共和国）在宪法上非马克思列宁主义，故不适用v1.14；1984、2008与2021年'
          '政变、孔戴与阿尔法·孔戴之民选总统任期及2025年9月26日宪法（敦布亚据之当选，2026年1月17日就职）皆在共和国规则（v1.9）下同属一个政权。证据等级A（I4 v1.24）。')}
for p_, (wk, q, fd, nen, nzh) in SPAN.items():
    d.set_polity(p_, source=SRC[p_], enwiki=wk, wikidata=q)
    d.set_span(p_, 1, start_precision='', end_precision='', certainty=C, source=SRC[p_], note_en=TAG[0] + nen, note_zh=TAG[1] + nzh)

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[MRT] = d.rephase(MRT, [
    P(1960, 1978, 'Ould Daddah and the People\'s Party', '达达赫与人民党',
      'From independence (1960): Ould Daddah\'s presidency, the Mauritanian People\'s Party as the only legal party (1961), Nouakchott built as the '
      'capital, the nationalisation of the MIFERMA iron mines (1974), the partition of Western Sahara and the war with the Polisario (1975–1978), '
      'until the coup of July 1978.',
      '自独立（1960年）起：达达赫任总统，毛里塔尼亚人民党为唯一合法政党（1961年），兴建首都努瓦克肖特，铁矿公司国有化（1974年），瓜分西撒哈拉及与波利萨里奥之战'
      '（1975—1978年），至1978年7月政变止。'),
    P(1978, 1992, 'The military committees', '军事委员会时期',
      'From the coup of July 1978: the Military Committees for National Recovery and for National Salvation, peace with the Polisario and the '
      'withdrawal from Western Sahara (1979), Haidalla\'s sharia courts and the abolition of slavery (1981), Taya\'s coup (1984) and the border war '
      'with Senegal (1989–1991), until the constitution of 1991 and Taya\'s election (1992).',
      '自1978年7月政变起：全国复兴与全国救国军事委员会，与波利萨里奥媾和并撤出西撒哈拉（1979年），海达拉之伊斯兰法庭与废除奴隶制（1981年），塔亚政变（1984年），与塞内加尔之边界'
      '战争（1989—1991年），至1991年宪法与塔亚当选（1992年）止。'),
    P(1992, 2005, 'Taya\'s elected presidency', '塔亚之民选总统任期',
      'From the constitution of 1991 and Taya\'s election (1992): a multiparty presidency dominated by the PRDS, relations with Israel (1999), the '
      'failed coup of 2003, until the coup of August 2005.',
      '自1991年宪法与塔亚当选（1992年）起：社会民主共和党主导之多党总统制，与以色列建交（1999年），2003年政变未遂，至2005年8月政变止。'),
    P(2005, 2007, 'The Military Council for Justice and Democracy', '正义与民主军事委员会',
      'From the coup of 3 August 2005: Vall\'s junta, the constitutional referendum of 2006 and the elections, until Abdallahi\'s inauguration (April 2007).',
      '自2005年8月3日政变起：瓦勒之军政府，2006年宪法公投与选举，至阿卜达拉希就职（2007年4月）止。', short=MAND2),
    P(2007, 2008, 'Abdallahi\'s presidency', '阿卜达拉希之总统任期',
      'From Abdallahi\'s inauguration (April 2007), the first freely elected president: the return of refugees from Senegal and the law against slavery '
      '(2007), until the coup of August 2008.',
      '自阿卜达拉希就职（2007年4月）起，首位自由选举之总统：自塞内加尔接回难民及反奴隶制法（2007年），至2008年8月政变止。', short=MAND2),
    P(2008, 2009, 'The High Council of State', '最高国务委员会',
      'From the coup of 6 August 2008: Abdel Aziz\'s High Council of State, the Dakar agreement and the interim of Ba Mamadou Mbaré, until Abdel '
      'Aziz\'s election and inauguration (August 2009).',
      '自2008年8月6日政变起：阿卜杜勒·阿齐兹之最高国务委员会，达喀尔协议与巴·马马杜·姆巴雷之临时任期，至阿卜杜勒·阿齐兹当选并就职（2009年8月）止。', short=MAND2),
    P(2009, '', 'Abdel Aziz and Ghazouani', '阿卜杜勒·阿齐兹与加祖阿尼',
      'From Abdel Aziz\'s inauguration (August 2009): the campaign against AQIM, the constitutional referendum of 2017 (Senate abolished, new flag), the '
      'first transfer of power between elected presidents (2019) and Ghazouani\'s re-election (2024).',
      '自阿卜杜勒·阿齐兹就职（2009年8月）起：打击伊斯兰马格里布基地组织，2017年宪法公投（废参议院，新国旗），民选总统之间首次权力交接（2019年）与加祖阿尼连任（2024年）。')],
    source=SRC[MRT], reason='re-phased (§1a)')
PHS[SEN] = d.rephase(SEN, [
    P(1960, 1962, 'Senghor and Dia', '桑戈尔与迪亚',
      'From the break-up of the Mali Federation (August 1960): Senghor as president beside Mamadou Dia\'s government responsible to the assembly, '
      'until the crisis of December 1962 and Dia\'s arrest.',
      '自马里联邦解体（1960年8月）起：桑戈尔任总统，马马杜·迪亚之政府对议会负责，至1962年12月危机与迪亚被捕止。', short=MAND),
    P(1962, 1981, 'Senghor\'s presidency', '桑戈尔之总统任期',
      'From the crisis of December 1962 and the presidential constitution of 1963: the UPS dominant and alone from 1966, the prime ministership '
      'restored for Diouf (1970), the controlled return of parties from 1974, until Senghor\'s resignation (31 December 1980).',
      '自1962年12月危机与1963年总统制宪法起：塞内加尔进步联盟居主导，1966年起独存，1970年为迪乌夫恢复总理职，1974年起有控制地恢复政党，至桑戈尔辞职（1980年12月31日）止。'),
    P(1981, 2000, 'Diouf\'s presidency', '迪乌夫之总统任期',
      'From Diouf\'s succession (1 January 1981): full multipartism (1981), the Senegambia Confederation (1982–1989), the Casamance conflict, the border '
      'war with Mauritania (1989–1991) and the CFA devaluation (1994), until his defeat in the election of 2000.',
      '自迪乌夫继任（1981年1月1日）起：全面多党制（1981年），塞内冈比亚邦联（1982—1989年），卡萨芒斯冲突，与毛里塔尼亚之边界战争（1989—1991年），非洲法郎贬值（1994年），'
      '至其于2000年选举中落败止。'),
    P(2000, 2012, 'Wade and the alternation', '瓦德与政党轮替',
      'From the first alternation (April 2000): Wade\'s presidency, the constitution of 2001, the Joola ferry disaster (2002) and large public works, '
      'until his defeat by Macky Sall (2012).',
      '自首次政党轮替（2000年4月）起：瓦德之总统任期，2001年宪法，若拉号渡轮海难（2002年）与大型公共工程，至其败于马基·萨勒（2012年）止。'),
    P(2012, '', 'Sall and Faye', '萨勒与法耶',
      'From Sall\'s election (April 2012): the Plan Sénégal Émergent, offshore oil and gas, the crisis over the postponed election of 2024 and the '
      'victory of PASTEF with Bassirou Diomaye Faye (April 2024).',
      '自萨勒当选（2012年4月）起：“塞内加尔振兴计划”，近海油气，2024年选举推迟引发之危机，及帕斯泰夫党之巴西鲁·迪奥马耶·法耶获胜（2024年4月）。')],
    source=SRC[SEN], reason='re-phased (§1a)')
PHS[GMR] = d.rephase(GMR, [
    P(1965, 1970, 'The Gambian realm', '冈比亚王国时期',
      'The whole polity: from independence (18 February 1965) under Elizabeth II and Jawara\'s government, through the failed republic referendum of '
      '1965, until the republic (24 April 1970).',
      '全部政权：自独立（1965年2月18日）起，伊丽莎白二世为君、贾瓦拉主政府，经1965年共和公投失败，至共和（1970年4月24日）止。',
      short=('the whole polity (Ph5)', '全部政权（Ph5）'))],
    source=SRC[GMR], reason='re-phased (§1a)')
PHS[GMB] = d.rephase(GMB, [
    P(1970, 1994, 'Jawara\'s First Republic', '贾瓦拉之第一共和国',
      'From the republic (1970): Jawara\'s presidency and the PPP\'s rule in a multiparty system, the coup attempt of 1981 crushed by Senegalese '
      'troops, the Senegambia Confederation (1982–1989), until the coup of July 1994.',
      '自共和（1970年）起：贾瓦拉之总统任期与人民进步党于多党制中执政，1981年政变未遂为塞内加尔军队平定，塞内冈比亚邦联（1982—1989年），至1994年7月政变止。'),
    P(1994, 1996, 'The AFPRC military government', '武装部队临时执政委员会',
      'From Jammeh\'s coup (22 July 1994): the Armed Forces Provisional Ruling Council, until the presidential election of September 1996 and '
      'Jammeh\'s inauguration (November 1996).',
      '自贾梅政变（1994年7月22日）起：武装部队临时执政委员会，至1996年9月总统选举与贾梅就职（1996年11月）止。', short=MAND2),
    P(1996, 2017, 'Jammeh\'s Second Republic', '贾梅之第二共和国',
      'From Jammeh\'s inauguration (1996) and the constitution of 1997: the APRC\'s rule, the withdrawal from the Commonwealth (2013) and the '
      '"Islamic Republic" style (2015), until his defeat in the election of December 2016 and his departure (January 2017).',
      '自贾梅就职（1996年）与1997年宪法起：争取爱国重新定向与建设联盟执政，退出英联邦（2013年），自称“伊斯兰共和国”（2015年），至其于2016年12月选举中落败并离境（2017年1月）止。'),
    P(2017, '', 'Barrow\'s presidency', '巴罗之总统任期',
      'From the crisis of 2016–2017 and the ECOWAS intervention that installed Barrow (January 2017): the return to the Commonwealth (2018), the truth '
      'commission and the draft constitutions.',
      '自2016—2017年危机与西共体干预扶巴罗就任（2017年1月）起：重返英联邦（2018年），真相委员会与宪法草案。',
      short=('the end of Jammeh\'s 22-year rule by election and ECOWAS intervention, a period of its own in historiography (Ph5 rare short phase); '
             'the current period', '贾梅22年统治以选举与西共体干预告终，史学视为独立时期（Ph5罕见短阶段）；当前时期'))],
    source=SRC[GMB], reason='re-phased (§1a)')
PHS[GNB] = d.rephase(GNB, [
    P(1973, 1980, 'Luís Cabral and the PAIGC', '路易斯·卡布拉尔与几佛独立党',
      'From the declaration at Madina do Boé (1973): the end of the war and Portugal\'s recognition (1974), the PAIGC state under Luís Cabral with '
      'the project of union with Cabo Verde, until Vieira\'s coup (November 1980).',
      '自马迪纳-多博埃宣言（1973年）起：战争结束与葡萄牙承认（1974年），路易斯·卡布拉尔治下之几佛独立党国家及与佛得角联合之构想，至维埃拉政变（1980年11月）止。', short=MAND),
    P(1980, 1984, 'The Council of the Revolution', '革命委员会时期',
      'From Vieira\'s coup (14 November 1980): the military Council of the Revolution, the break with Cabo Verde, until the constitution of May 1984.',
      '自维埃拉政变（1980年11月14日）起：军人革命委员会，与佛得角决裂，至1984年5月宪法止。', short=MAND2),
    P(1984, 1991, 'Vieira\'s single-party state', '维埃拉之一党制国家',
      'From the constitution of May 1984: the PAIGC the only party under Vieira, the purges of 1985–1986 and the structural adjustment, until the '
      'constitutional revision of May 1991 that legalised other parties.',
      '自1984年5月宪法起：维埃拉治下几佛独立党为唯一政党，1985—1986年清洗与结构调整，至1991年5月修宪准许他党止。', short=MAND2),
    P(1991, 1999, 'Multiparty opening and civil war', '多党开放与内战',
      'From the constitutional revision of 1991: the prime ministership restored, Vieira elected (1994), the army revolt of Ansumane Mané and the '
      'civil war with Senegalese and Guinean intervention (June 1998), until Vieira\'s overthrow (May 1999).',
      '自1991年修宪起：恢复总理职，维埃拉当选（1994年），安苏马内·马内兵变及塞内加尔与几内亚干预之内战（1998年6月），至维埃拉被推翻（1999年5月）止。', short=MAND2),
    P(1999, 2000, 'The junta\'s transition', '军政府之过渡',
      'From the junta\'s victory (May 1999): Malam Bacai Sanhá\'s interim under Mané\'s military junta, until Kumba Yala\'s inauguration (February 2000).',
      '自军政府获胜（1999年5月）起：马内军政府下马拉姆·巴凯·萨尼亚之临时任期，至孔巴·亚拉就职（2000年2月）止。', short=MAND2),
    P(2000, 2003, 'Kumba Yala\'s presidency', '孔巴·亚拉之总统任期',
      'From Yala\'s inauguration (February 2000): Mané killed in a revolt (November 2000), a rapid turnover of governments and the dissolution of the '
      'assembly, until the coup of September 2003.',
      '自亚拉就职（2000年2月）起：马内于兵变中被杀（2000年11月），政府频繁更迭，议会被解散，至2003年9月政变止。', short=MAND2),
    P(2003, 2005, 'The transition charter', '过渡宪章时期',
      'From the coup of 14 September 2003: Henrique Rosa\'s interim under a transition charter with the National Transition Council, the elections of '
      '2004, until Vieira\'s return as elected president (October 2005).',
      '自2003年9月14日政变起：过渡宪章与全国过渡委员会下恩里克·罗萨之临时任期，2004年选举，至维埃拉当选重任总统（2005年10月）止。', short=MAND2),
    P(2005, 2012, 'Vieira\'s return and Sanhá', '维埃拉复出与萨尼亚',
      'From Vieira\'s return (2005): cocaine transit and army factions, the killings of the chief of staff and of Vieira (March 2009), Sanhá\'s presidency '
      'and the mutiny of 2010, until the coup of April 2012.',
      '自维埃拉复出（2005年）起：可卡因转运与军中派系，总参谋长与维埃拉遇害（2009年3月），萨尼亚之总统任期与2010年兵变，至2012年4月政变止。', short=MAND2),
    P(2012, 2014, 'The transition of 2012', '2012年过渡期',
      'From the coup of 12 April 2012: Serifo Nhamadjo\'s transition under ECOWAS mediation, until Vaz\'s inauguration (June 2014).',
      '自2012年4月12日政变起：西共体斡旋下塞里福·尼扬贾乔之过渡，至瓦斯就职（2014年6月）止。', short=MAND2),
    P(2014, 2025, 'Vaz and Embaló', '瓦斯与恩巴洛',
      'From Vaz\'s inauguration (June 2014): the conflicts between president and assembly, Embaló\'s contested election (2019–2020), the dissolution of '
      'the assembly (2023), until the coup of November 2025.',
      '自瓦斯就职（2014年6月）起：总统与议会之冲突，恩巴洛当选之争议（2019—2020年），解散议会（2023年），至2025年11月政变止。'),
    P(2025, '', 'The High Military Command', '军事最高指挥部',
      'From the coup of 26 November 2025 that suspended the count of the presidential election: General Horta N\'Tam\'s one-year transition and its charter.',
      '自2025年11月26日中止总统选举计票之政变起：奥尔塔·恩塔姆将军为期一年之过渡及其宪章。', short=MANDC)],
    source=SRC[GNB], reason='re-phased (§1a)')
PHS[CPV] = d.rephase(CPV, [
    P(1975, 1990, 'Pereira and the single party', '佩雷拉与一党制',
      'From independence (1975): Aristides Pereira\'s presidency and Pedro Pires\'s government under the PAIGC, the break with Guinea-Bissau and the '
      'PAICV (1981), drought relief and agrarian reform, until the repeal of the party\'s leading role (February 1990).',
      '自独立（1975年）起：几佛独立党治下阿里斯蒂德斯·佩雷拉任总统、佩德罗·皮雷斯主政府，与几内亚比绍决裂并成立佛得角独立党（1981年），旱灾救济与土地改革，至废除该党领导地位'
      '（1990年2月）止。'),
    P(1990, '', 'The multiparty republic', '多党共和国',
      'From the end of the single party (1990): the MpD\'s victory (1991), the constitution of 1992 and the new flag, alternations between the MpD and '
      'the PAICV, graduation from least-developed status (2007) and Neves\'s re-election (2026).',
      '自一党制终结（1990年）起：争取民主运动获胜（1991年），1992年宪法与新国旗，争取民主运动与佛得角独立党轮流执政，脱离最不发达国家行列（2007年），内维斯连任（2026年）。')],
    source=SRC[CPV], reason='re-phased (§1a)')
PHS[GIN] = d.rephase(GIN, [
    P(1958, 1984, 'Sékou Touré and the PDG', '塞古·杜尔与几内亚民主党',
      'From the "no" to de Gaulle and independence (1958): Sékou Touré\'s party-state, the break with France, the Portuguese raid of 1970 (Operation '
      'Green Sea) and the purges of Camp Boiro, the People\'s Revolutionary Republic (1978), until Touré\'s death (March 1984).',
      '自对戴高乐说“不”与独立（1958年）起：塞古·杜尔之党国，与法国决裂，1970年葡萄牙突袭（绿海行动）与布瓦罗营清洗，人民革命共和国（1978年），至杜尔去世（1984年3月）止。'),
    P(1984, 1993, 'The Military Committee for National Recovery', '全国复兴军事委员会',
      'From the coup of 3 April 1984: Conté\'s junta, economic liberalisation, the failed coup of 1985, the Fundamental Law of 1990 and the transition, '
      'until the first multiparty presidential election (December 1993).',
      '自1984年4月3日政变起：孔戴之军政府，经济自由化，1985年政变未遂，1990年根本法与过渡，至首次多党总统选举（1993年12月）止。', short=MAND2),
    P(1993, 2008, 'Conté\'s elected presidency', '孔戴之民选总统任期',
      'From Conté\'s election (1993): the PUP\'s rule, the mutiny of 1996, the incursions from Liberia and Sierra Leone (2000–2001), the strikes of 2007, '
      'until Conté\'s death (December 2008).',
      '自孔戴当选（1993年）起：统一与进步党执政，1996年兵变，来自利比里亚与塞拉利昂之入侵（2000—2001年），2007年罢工，至孔戴去世（2008年12月）止。'),
    P(2008, 2010, 'The CNDD junta', '全国民主和发展委员会军政府',
      'From the coup of 23 December 2008: Dadis Camara\'s junta, the stadium massacre of 28 September 2009 and his wounding, Konaté\'s interim, until '
      'Condé\'s inauguration (December 2010).',
      '自2008年12月23日政变起：达迪斯·卡马拉之军政府，2009年9月28日体育场屠杀与其受伤，科纳特之代理任期，至阿尔法·孔戴就职（2010年12月）止。', short=MAND2),
    P(2010, 2021, 'Alpha Condé', '阿尔法·孔戴',
      'From Condé\'s inauguration (December 2010): the Ebola epidemic (2014–2016), the bauxite boom and Simandou, the constitution of 2020 and a third '
      'term, until the coup of September 2021.',
      '自阿尔法·孔戴就职（2010年12月）起：埃博拉疫情（2014—2016年），铝土矿繁荣与西芒杜铁矿，2020年宪法与第三任期，至2021年9月政变止。'),
    P(2021, 2026, 'The CNRD transition', '全国团结发展委员会过渡期',
      'From the coup of 5 September 2021: Doumbouya\'s National Committee of Reconciliation and Development, the transition charter, the dissolution '
      'of parties, the constitutional referendum of September 2025 and the election of December 2025, until his inauguration (January 2026).',
      '自2021年9月5日政变起：敦布亚之全国团结发展委员会，过渡宪章，解散政党，2025年9月宪法公投与2025年12月选举，至其就职（2026年1月）止。', short=MAND2),
    P(2026, '', 'Doumbouya\'s elected presidency', '敦布亚之民选总统任期',
      'From Doumbouya\'s inauguration under the constitution of 2025 (17 January 2026).',
      '自敦布亚依2025年宪法就职（2026年1月17日）起。', short=MANDC)],
    source=SRC[GIN], reason='re-phased (§1a)')

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
RUL = {r['ruler_id']: r for r in d.t['rulers']}
MON = {m: i for i, m in enumerate(['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], 1)}
PHR = [('the same dates', '日期同'), ('not listed', '未列'), ('left the country in ', '离境于'), ('acting for Camara', '代理卡马拉'), ('acting for Neves', '代理内维斯'),
       ('president of the CNRD to ', '全国团结发展委员会主席至'), (' (CMRN), then CMSN to ', '（全国复兴军事委员会），继为全国救国军事委员会，至'), (' (one row)', '（一行）'),
       ('premier from ', '首席部长自'), (', prime minister to ', '，总理至'), (' (AFPRC), head of state to ', '（武装部队临时执政委员会），国家元首至'),
       (' (sworn in at Dakar)', '（于达喀尔宣誓）'), (' (as chairman of the Council of State)', '（任国务委员会主席）'), (' (transitional)', '（过渡）'),
       ('one row from ', '一行，自'), (' (from 1957 under autonomy)', '（自治时期自1957起）'), ('president of the Council ', '部长会议主席'),
       (', also acting head of state ', '，并代行国家元首'), ('secretary-general of the PAIGC', '几佛独立党总书记'), ('president of Cabo Verde', '佛得角总统'),
       ('Gualberto do Rosário ', '瓜尔贝托·杜罗萨里奥'), ('(CMSN)', '（全国救国军事委员会）'), ('prime minister from ', '总理，自'), ('prime minister ', '总理'), (' from ', '自'), (' to ', '至'), ('; ', '；'), (' and ', '与'),
       ('acting', '代理'), ('interim', '临时'), (', ', '，')]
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
def R(pid_, rid, name, zh, s, e, cert, le, we, x=('', ''), title='title.president', role='head_of_state', acting=F, src=None):
    """rid None = add. le, we: list dates (enwiki, WorldStatesmen), converted to Chinese; x: (en, zh) remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {le}; WorldStatesmen: {we}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{zhd(le)}；WorldStatesmen：{zhd(we)}' + (f'。{x[1]}' if x[1] else '')
    f = dict(start=str(s), end='' if e is None else str(e), start_precision='', end_precision='', is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh)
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
HS, HG, PL, MO, GG = 'head_of_state', 'head_of_government', 'party_leader', 'monarch', 'governor_general'
PRS, PM, IP, TP = 'title.president', 'title.prime_minister', 'title.interim_president', 'title.transitional_president'
CMSN = 'title.chairman_of_the_cmsn'

# --- Mauritania: 11 rows checked; Salek's CMSN months and Taya's elected presidency added (titles changed); junta titles set
assert len(d.rulers(MRT)) == 11
R(MRT, 'R021483', None, None, 1960, 1978, C, '28 November 1960–10 July 1978', SAME,
  x=('Prime minister from 23 June 1959, acting as head of state to 25 September 1961 (WorldStatesmen), president under the constitution of 20 May 1961; '
     'leader of the PPM, the only legal party; deposed', '1959年6月23日起任总理，至1961年9月25日代行国家元首（WorldStatesmen），依1961年5月20日宪法任总统；唯一合法政党人民党领袖；被推翻'))
R(MRT, 'R021484', None, None, 1978, 1979, C, '10 July 1978–3 June 1979', '10 July 1978–6 April 1979 (CMRN), then CMSN to 3 June 1979',
  x=('Chairman of the Military Committee for National Recovery', '全国复兴军事委员会主席'), title='title.chairman_of_the_cmrn_mauritania')
R(MRT, None, 'Mustafa Ould Salek', '穆斯塔法·乌尔德·萨勒克', 1979, 1979, C, 'one row to 3 June 1979', '6 April–3 June 1979',
  x=('Chairman of the Military Committee for National Salvation after the reorganisation of April 1979; resigned', '1979年4月改组后任全国救国军事委员会主席；辞职'), title=CMSN)
R(MRT, 'R021485', None, None, 1979, 1980, C, '3 June 1979–4 January 1980', SAME, x=('Deposed by Haidalla', '为海达拉所废'), title=CMSN)
R(MRT, 'R021486', None, None, 1980, 1984, C, '4 January 1980–12 December 1984', SAME, x=('Deposed while abroad', '出国期间被推翻'), title=CMSN)
R(MRT, 'R021487', None, None, 1984, 1992, C, '12 December 1984–3 August 2005 (one row)', '12 December 1984–18 April 1992 (CMSN)',
  x=('Chairman of the CMSN until the constitution of 1991 took effect', '任全国救国军事委员会主席，至1991年宪法生效'), title=CMSN)
R(MRT, None, 'Maaouya Ould Sid\'Ahmed Taya', '马阿维亚·乌尔德·西迪艾哈迈德·塔亚', 1992, 2005, C, 'one row from 12 December 1984 to 3 August 2005', '18 April 1992–3 August 2005',
  x=('Elected president (1992, 1997, 2003); deposed while abroad', '当选总统（1992、1997、2003年）；出国期间被推翻'))
R(MRT, 'R021488', None, None, 2005, 2007, C, '3 August 2005–19 April 2007', SAME, x=('Chairman of the Military Council for Justice and Democracy; handed over to the elected president', '正义与民主军事委员会主席；交权于民选总统'),
  title='title.chairman_of_the_cmjd')
R(MRT, 'R021489', None, None, 2007, 2008, C, '19 April 2007–6 August 2008', SAME, x=('Deposed', '被推翻'))
R(MRT, 'R021490', None, None, 2008, 2009, C, '6 August 2008–15 April 2009', SAME, x=('President of the High Council of State; resigned to stand for election', '最高国务委员会主席；为参选辞职'),
  title='title.chairman_of_the_high_council_of_state')
R(MRT, 'R021491', None, None, 2009, 2009, C, '15 April–5 August 2009', SAME, x=('Interim, as president of the Senate', '以参议院议长身份临时任职'), title=IP)
R(MRT, 'R021492', None, None, 2009, 2019, C, '5 August 2009–1 August 2019', SAME,
  x=('Moulaye Ould Mohamed Laghdaf acted for him 14 October–24 November 2012 while he was treated in France (WorldStatesmen only; not entered)',
     '2012年10月14日—11月24日其于法国就医期间由穆拉伊·乌尔德·穆罕默德·拉格达夫代行（仅见于WorldStatesmen；未录）'))
R(MRT, 'R021493', 'Mohamed Ould Ghazouani', '穆罕默德·乌尔德·加祖阿尼', 2019, None, C, '1 August 2019–', SAME, x=('Re-elected 2024; in office in November 2026', '2024年连任；2026年11月在任'))

# --- Senegal: 5 presidents checked; Mamadou Dia added (head of government of the parliamentary phase)
assert len(d.rulers(SEN)) == 5
R(SEN, 'R021558', None, None, 1960, 1980, C, '6 September 1960–31 December 1980', '5 September 1960–31 December 1980',
  x=('Elected by the assembly after the break-up of the Mali Federation; resigned', '马里联邦解体后由议会选出；辞职'))
R(SEN, 'R021559', None, None, 1981, 2000, C, '1 January 1981–1 April 2000', SAME, x=('Succeeded as constitutional successor (prime minister); defeated in 2000', '以总理身份依宪继任；2000年落败'))
R(SEN, 'R021560', None, None, 2000, 2012, C, '1 April 2000–2 April 2012', SAME)
R(SEN, 'R021561', None, None, 2012, 2024, C, '2 April 2012–2 April 2024', SAME)
R(SEN, 'R021562', None, None, 2024, None, C, '2 April 2024–', SAME, x=('In office in November 2026', '2026年11月在任'))
R(SEN, None, 'Mamadou Dia', '马马杜·迪亚', 1960, 1962, C, 'prime minister 18 May 1960 (from 1957 under autonomy)–18 December 1962',
  'president of the Council 24 January 1959–18 December 1962, also acting head of state 20 June–5 September 1960',
  x=('President of the Council of Ministers, responsible to the assembly; the row starts at independence; arrested in the crisis of December 1962',
     '部长会议主席，对议会负责；本行始于独立；1962年12月危机中被捕'), title='title.president_of_the_council', role=HG)

# --- The Gambia (realm): 4 rows checked
assert len(d.rulers(GMR)) == 4
R(GMR, 'R021824', None, None, 1965, 1970, C, '18 February 1965–24 April 1970', SAME, x=('Queen of The Gambia from 18 June 1965 (WorldStatesmen)', '1965年6月18日起称冈比亚女王（WorldStatesmen）'),
  title='title.queen', role=MO)
R(GMR, 'R021823', 'John Warburton Paul', '约翰·沃伯顿·保罗', 1965, 1966, C, '18 February 1965–9 February 1966', SAME, x=('The last colonial governor', '末任殖民地总督'), title='title.governor_general', role=GG)
R(GMR, 'R021826', 'Farimang Mamadi Singateh', '法里芒·马马迪·辛加特', 1966, 1970, C, '9 February 1966–24 April 1970', SAME,
  x=('Acting to 11 August 1966; Alieu Jack acted for him January–April 1970 (WorldStatesmen only; not entered)', '至1966年8月11日为代理；1970年1—4月由阿利乌·杰克代行（仅见于WorldStatesmen；未录）'),
  title='title.governor_general', role=GG)
R(GMR, 'R021825', None, None, 1965, 1970, C, 'premier from 1962, prime minister to 24 April 1970', 'prime minister 4 October 1963–24 April 1970',
  x=('The row starts at independence', '本行始于独立'), title=PM, role=HG)

# --- The Gambia (republic): 3 rows checked; Jammeh's AFPRC chairmanship split from his presidency
assert len(d.rulers(GMB)) == 3
R(GMB, 'R022050', None, None, 1970, 1994, C, '24 April 1970–22 July 1994', SAME, x=('Restored by Senegalese troops after the coup attempt of 30 July 1981; deposed', '1981年7月30日政变未遂后赖塞内加尔军队复位；被推翻'))
R(GMB, 'R022051', None, None, 1994, 1996, C, '22 July 1994–6 November 1996', '22 July 1994–26 July 1996 (AFPRC), head of state to 18 October 1996',
  x=('Chairman of the Armed Forces Provisional Ruling Council', '武装部队临时执政委员会主席'), title='title.chairman_of_the_afprc')
R(GMB, None, 'Yahya Jammeh', '叶海亚·贾梅', 1996, 2017, C, '6 November 1996–21 January 2017', '18 October 1996–21 January 2017',
  x=('Elected 1996, 2001, 2006, 2011; refused to leave after his defeat in December 2016 until the ECOWAS intervention', '1996、2001、2006、2011年当选；2016年12月落败后拒不离任，至西共体干预'))
R(GMB, 'R022052', None, None, 2017, None, C, '19 January 2017–', '19 January 2017– (sworn in at Dakar)', x=('In office in November 2026', '2026年11月在任'))

# --- Guinea-Bissau: 14 rows checked; Vieira's presidency split by title; party leader and 3 prime ministers of the one-party phase added
assert len(d.rulers(GNB)) == 14
R(GNB, 'R022166', None, None, 1973, 1980, C, '24 September 1973–14 November 1980', SAME,
  x=('Chairman of the Council of State; in Bissau from 19 October 1974; deposed', '国务委员会主席；1974年10月19日抵比绍；被推翻'), title='title.chairman_of_the_council_of_state')
R(GNB, 'R022167', None, None, 1980, 1984, C, '14 November 1980–14 May 1984', SAME, x=('Chairman of the Council of the Revolution (Carmen Pereira acted 14–16 May 1984, two days, not entered)',
  '革命委员会主席（卡门·佩雷拉代理1984年5月14—16日，仅两日，未录）'), title='title.chairman_of_the_revolutionary_council')
R(GNB, 'R022168', None, None, 1984, 1994, C, '16 May 1984–29 September 1994 (as chairman of the Council of State)', '16 May 1984–29 September 1994',
  x=('Chairman of the Council of State under the constitution of 1984', '依1984年宪法任国务委员会主席'), title='title.chairman_of_the_council_of_state')
R(GNB, None, 'João Bernardo Vieira', '若昂·贝尔纳多·维埃拉', 1994, 1999, C, '29 September 1994–10 May 1999', '27 September 1994–7 May 1999',
  x=('Elected president (1994); deposed by Mané\'s junta (Mané, 7–14 May 1999, a week, not entered)', '当选总统（1994年）；为马内军政府推翻（马内1999年5月7—14日，仅一周，未录）'))
R(GNB, 'R022169', None, None, 1999, 2000, C, '14 May 1999–17 February 2000 (acting)', '14 May 1999–17 February 2000 (interim)', x=('Interim under the military junta', '军政府下之临时总统'), title=IP)
R(GNB, 'R022170', 'Kumba Yala', '孔巴·亚拉', 2000, 2003, C, '17 February 2000–14 September 2003', SAME,
  x=('Deposed (Veríssimo Correia Seabra\'s military committee, 14 days, not entered)', '被推翻（韦里西莫·科雷亚·塞亚布拉之军事委员会，14日，未录）'))
R(GNB, 'R022171', None, None, 2003, 2005, C, '28 September 2003–1 October 2005 (acting)', '28 September 2003–1 October 2005 (interim)',
  x=('Interim under the transition charter', '过渡宪章下之临时总统'), title=IP)
R(GNB, 'R022172', None, None, 2005, 2009, C, '1 October 2005–2 March 2009', SAME, x=('Assassinated', '遇刺'))
R(GNB, 'R022173', None, None, 2009, 2009, C, '3 March–8 September 2009', SAME, x=('Acting, as president of the assembly', '以议长身份代理'), acting=T)
R(GNB, 'R022174', None, None, 2009, 2012, C, '8 September 2009–9 January 2012', SAME, x=('Died in office', '卒于任上'))
R(GNB, 'R022175', None, None, 2012, 2012, C, '9 January–12 April 2012', SAME,
  x=('Acting; deposed (Mamadu Ture Kuruma\'s military command, 29 days, not entered)', '代理；被推翻（马马杜·图雷·库鲁马之军事指挥部，29日，未录）'), acting=T)
R(GNB, 'R022176', None, None, 2012, 2014, C, '11 May 2012–23 June 2014 (acting)', '10 May 2012–23 June 2014 (transitional)', x=('Transitional president under ECOWAS mediation', '西共体斡旋下之过渡总统'), title=IP)
R(GNB, 'R022177', None, None, 2014, 2020, C, '23 June 2014–27 February 2020', SAME, x=('Cipriano Cassamá named interim by the opposition 27–29 June 2019, not entered', '2019年6月27—29日反对派推西普里亚诺·卡萨马为临时总统，未录'))
R(GNB, 'R022178', None, None, 2020, 2025, C, '27 February 2020–26 November 2025', SAME, x=('Deposed (Dinis Incanha\'s high command, one day, not entered)', '被推翻（迪尼斯·因康哈之最高指挥部，一日，未录）'))
R(GNB, 'R022179', 'Horta N\'Tam', '奥尔塔·恩塔姆', 2025, None, C, '27 November 2025–', SAME,
  x=('Transitional president for one year under the transition charter; in office in November 2026 (news reports)', '依过渡宪章任期一年之过渡总统；2026年11月在任（新闻报道）'), title=TP, src=SRCN[GNB])
d.rename_ruler('R022179', source=SRCN[GNB], reason='alternative name', alt_name_en='Horta Inta-A Na Man', alt_name_zh='奥尔塔·因塔-阿·纳·曼')
R(GNB, None, 'Aristides Pereira', '阿里斯蒂德斯·佩雷拉', 1973, 1980, C, 'not listed (secretary-general of the PAIGC; president of Cabo Verde)', '22 July 1973–20 January 1981',
  x=('Secretary-general of the binational PAIGC after Amílcar Cabral\'s murder; the row ends with Vieira\'s coup, after which the Guinean branch broke away',
     '阿米尔卡·卡布拉尔遇害后任两国共同之几佛独立党总书记；本行止于维埃拉政变，其后几内亚比绍支部分离'), title='title.secretary_general_of_the_paigc', role=PL)
R(GNB, None, 'Francisco Mendes', '弗朗西斯科·门德斯', 1973, 1978, C, '24 September 1973–7 July 1978', SAME, x=('Chief commissioner (prime minister); died in office', '首席专员（总理）；卒于任上'), title=PM, role=HG)
R(GNB, None, 'Constantino Teixeira', '康斯坦蒂诺·特谢拉', 1978, 1978, C, '7 July–28 September 1978', SAME, title=PM, role=HG)
R(GNB, None, 'João Bernardo Vieira', '若昂·贝尔纳多·维埃拉', 1978, 1980, C, '28 September 1978–14 November 1980', SAME, x=('Prime minister until his own coup', '任总理至其自身发动政变'), title=PM, role=HG)

# --- Cabo Verde: 5 presidents checked; Hopffer Almada (acting) and 6 prime ministers added
assert len(d.rulers(CPV)) == 5
R(CPV, 'R022339', None, None, 1975, 1991, C, '8 July 1975–22 March 1991', '5 July 1975–22 March 1991',
  x=('Also secretary-general of the PAIGC and the PAICV (to July 1990), so no separate party-leader row', '兼任几佛独立党与佛得角独立党总书记（至1990年7月），故不另列党领导人'))
R(CPV, 'R022340', None, None, 1991, 2001, C, '22 March 1991–22 March 2001', SAME)
R(CPV, 'R022341', None, None, 2001, 2011, C, '22 March 2001–9 September 2011', SAME)
R(CPV, 'R022342', None, None, 2011, 2021, C, '9 September 2011–9 November 2021', SAME)
R(CPV, 'R022343', None, None, 2021, None, C, '9 November 2021–', SAME,
  x=('Suspended his functions 14 September–15 November 2026 to stand for re-election; re-elected 15 November 2026 (news reports)', '2026年9月14日—11月15日为竞选连任暂停职务；2026年11月15日连任（新闻报道）'), src=SRCN[CPV])
R(CPV, None, 'Janira Hopffer Almada', '雅尼拉·霍普弗·阿尔马达', 2026, 2026, C, '15 September–15 November 2026 (acting)', '15 September 2026– (acting for Neves)',
  x=('Acting as president of the National Assembly while Neves stood for re-election (news reports)', '内维斯竞选连任期间以国民议会议长身份代理（新闻报道）'), acting=T, src=SRCN[CPV])
for nm, zh, s, e, le, we, xe, xz in [
        ('Pedro Pires', '佩德罗·皮雷斯', 1975, 1991, '8 July 1975–4 April 1991', SAME, 'Prime minister of the single-party state and of the transition', '一党制国家及过渡期之总理'),
        ('Carlos Veiga', '卡洛斯·维加', 1991, 2000, '4 April 1991–29 July 2000', '4 April 1991–5 October 2000 (Gualberto do Rosário acting from 29 July 2000)', 'The MpD\'s first government', '争取民主运动首届政府'),
        ('Gualberto do Rosário', '瓜尔贝托·杜罗萨里奥', 2000, 2001, '29 July 2000 (acting; prime minister from 5 October 2000)–1 February 2001', '29 July 2000–1 February 2001', 'One row for the acting months and the full term', '代理数月与正式任期合为一行'),
        ('José Maria Neves', '若泽·马里亚·内维斯', 2001, 2016, '1 February 2001–22 April 2016', SAME, '', ''),
        ('Ulisses Correia e Silva', '乌利塞斯·科雷亚-席尔瓦', 2016, 2026, '22 April 2016–19 June 2026', SAME, 'Defeated in the legislative election of May 2026', '于2026年5月议会选举中落败'),
        ('Francisco Carvalho', '弗朗西斯科·卡瓦略', 2026, None, '19 June 2026–', SAME, 'In office in November 2026', '2026年11月在任')]:
    R(CPV, None, nm, zh, s, e, C, le, we, x=(xe, xz), title=PM, role=HG, src=SRCN[CPV] if s == 2026 else None)

# --- Guinea: 6 rows checked; Doumbouya's elected presidency and Beavogui (prime minister of the party-state) added
assert len(d.rulers(GIN)) == 6
R(GIN, 'R021425', None, None, 1958, 1984, C, '2 October 1958–26 March 1984', SAME,
  x=('President of the government to 28 January 1961; secretary-general of the PDG, the only party (no separate party-leader row); died in office '
     '(Beavogui acting 26 March–3 April 1984, eight days, not entered)', '至1961年1月28日为政府主席；几内亚民主党（唯一政党）总书记（不另列党领导人）；卒于任上'
     '（贝阿沃吉代理1984年3月26日—4月3日，仅八日，未录）'))
R(GIN, 'R021426', None, None, 1984, 2008, C, '3 April 1984–22 December 2008', SAME,
  x=('President of the Military Committee for National Recovery, president of the republic from 5 April 1984; elected 1993, 1998, 2003; died in office',
     '全国复兴军事委员会主席，1984年4月5日起任共和国总统；1993、1998、2003年当选；卒于任上'))
R(GIN, 'R021427', None, None, 2008, 2009, C, '23 December 2008–3 December 2009', '24 December 2008–21 December 2010 (left the country in December 2009)',
  x=('President of the National Council for Democracy and Development; wounded in an assassination attempt and evacuated (December 2009)',
     '全国民主和发展委员会主席；遇刺受伤后撤离（2009年12月）'), title='title.chairman_of_ncdd')
R(GIN, 'R021428', None, None, 2009, 2010, C, '3 December 2009–21 December 2010', '5 December 2009–21 December 2010 (acting for Camara)', x=('Acting', '代理'), acting=T)
R(GIN, 'R021429', None, None, 2010, 2021, C, '21 December 2010–5 September 2021', SAME, x=('Deposed', '被推翻'))
R(GIN, 'R021430', None, None, 2021, 2026, C, '5 September 2021–17 January 2026', '5 September 2021–17 January 2026 (president of the CNRD to 27 September 2021)',
  x=('President of the Transition', '过渡期总统'), title=TP)
R(GIN, None, 'Mamady Doumbouya', '马马迪·敦布亚', 2026, None, C, '17 January 2026–', SAME, x=('Elected under the constitution of 2025; in office in November 2026', '依2025年宪法当选；2026年11月在任'))
R(GIN, None, 'Louis Lansana Beavogui', '路易斯·兰萨纳·贝阿沃吉', 1972, 1984, C, '26 April 1972–3 April 1984', SAME,
  x=('Prime minister of the PDG party-state; deposed by the coup', '几内亚民主党党国之总理；为政变所废'), title=PM, role=HG)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C):
    primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision='', end_precision='', is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GT = 'government_type'
PTY = ('The ruling party the only legal party', '执政党为唯一合法政党')
MIL = ('A military committee rules as an institution', '军事委员会作为机构执政')
PRES = ('An elected president heads the state and the government; the prime minister answers to him (president-parliamentary)', '民选总统为国家与政府首脑；总理对其负责（总统—议会制）')
SEMI = ('An elected president beside a prime minister responsible to the assembly and the president (president-parliamentary: president only, A.3)',
        '民选总统与对议会及总统负责之总理并存（总统—议会制：仅列总统，A.3）')
PROV = ('A transitional authority under a charter after a coup, pending elections', '政变后依宪章设立之过渡当局，以待选举')
GOV = {
    MRT: [('gov.party', 1960, 1978, 'Ould Daddah\'s PPM, the only legal party from October 1961 (the months before the merger counted with it, S308)',
           '达达赫之人民党，1961年10月起为唯一合法政党（合并前数月一并计入，S308）'), ('gov.military', 1978, 1992, 'The CMRN and the CMSN', '全国复兴与全国救国军事委员会'),
          ('gov.rep.presidential', 1992, 2005, 'The constitution of 1991: Taya\'s elected presidency, the PRDS dominant', '1991年宪法：塔亚之民选总统制，社会民主共和党居主导'),
          ('gov.military', 2005, 2007, 'The Military Council for Justice and Democracy', '正义与民主军事委员会'),
          ('gov.rep.presidential', 2007, 2008, *PRES), ('gov.military', 2008, 2009, 'The High Council of State', '最高国务委员会'), ('gov.rep.presidential', 2009, '', *PRES)],
    SEN: [('gov.rep.parliamentary', 1960, 1962, 'Senghor president beside Dia\'s government responsible to the assembly', '桑戈尔任总统，迪亚之政府对议会负责'),
          ('gov.rep.presidential', 1962, '', 'The constitution of 1963; the UPS alone in practice 1966–1974 (S308 D3 a); full multipartism from 1981', '1963年宪法；1966—1974年实际仅有塞内加尔进步联盟（S308 D3 a）；1981年起全面多党制')],
    GMR: [('gov.mon.realm', 1965, 1970, 'Elizabeth II, a governor-general and Jawara\'s government', '伊丽莎白二世、总督与贾瓦拉政府')],
    GMB: [('gov.rep.presidential', 1970, 1994, 'Jawara\'s executive presidency in a multiparty system', '多党制下贾瓦拉之行政总统制'), ('gov.military', 1994, 1996, 'The AFPRC', '武装部队临时执政委员会'),
          ('gov.rep.presidential', 1996, '', 'The constitution of 1997; Jammeh\'s APRC dominant to 2017', '1997年宪法；至2017年贾梅之争取爱国重新定向与建设联盟居主导')],
    GNB: [('gov.party', 1973, 1980, 'The PAIGC, the leading force of state and society', '几佛独立党为国家与社会之领导力量'), ('gov.military', 1980, 1984, 'Vieira\'s Council of the Revolution', '维埃拉之革命委员会'),
          ('gov.party', 1984, 1991, 'The constitution of 1984: the PAIGC the only party', '1984年宪法：几佛独立党为唯一政党'), ('gov.rep.semi_presidential', 1991, 1999, *SEMI),
          ('gov.provisional', 1999, 2000, 'Sanhá\'s interim under Mané\'s military junta', '马内军政府下萨尼亚之临时任期'), ('gov.rep.semi_presidential', 2000, 2003, *SEMI),
          ('gov.provisional', 2003, 2005, *PROV), ('gov.rep.semi_presidential', 2005, 2012, *SEMI), ('gov.provisional', 2012, 2014, *PROV),
          ('gov.rep.semi_presidential', 2014, 2025, *SEMI), ('gov.military', 2025, '', 'The High Military Command for the Restoration of Order', '恢复秩序军事最高指挥部')],
    CPV: [('gov.party', 1975, 1990, 'The PAIGC, from 1981 the PAICV, the leading force (constitution of 1980, art. 4)', '几佛独立党（1981年起佛得角独立党）为领导力量（1980年宪法第4条）'),
          ('gov.rep.semi_presidential', 1990, '', 'Premier-presidential: the government under a prime minister responsible to the assembly, an elected president with a veto (president and head of government, A.3)',
           '总理—总统制：政府由对议会负责之总理领导，民选总统有否决权（列总统与政府首脑，A.3）')],
    GIN: [('gov.party', 1958, 1984, 'The PDG, the only party', '几内亚民主党为唯一政党'), ('gov.military', 1984, 1993, 'The CMRN and from 1991 the transitional committee under Conté', '全国复兴军事委员会及1991年起孔戴治下之过渡委员会'),
          ('gov.rep.presidential', 1993, 2008, *PRES), ('gov.military', 2008, 2010, 'The CNDD', '全国民主和发展委员会'), ('gov.rep.presidential', 2010, 2021, *PRES),
          ('gov.military', 2021, 2026, 'The CNRD and the transition charter', '全国团结发展委员会与过渡宪章'), ('gov.rep.presidential', 2026, '', 'The constitution of 2025', '2025年宪法')]}
for pid_, rows in GOV.items():
    for v, s, e, nen, nzh in rows:
        A(pid_, GT, v, '', s, e, nen, nzh)
ATT = [
    (MRT, 'language', 'lang.classical_arabic', 'official', 1960, '', 'Arabic, official (sole official language under the constitution of 1991)', '阿拉伯语，官方语言（1991年宪法定为唯一官方语言）', C),
    (MRT, 'language', 'lang.french', 'official', 1960, 1991, 'French, official beside Arabic until the constitution of 1991', '法语，与阿拉伯语并为官方语言，至1991年宪法', PR),
    (MRT, 'language', 'lang.hassaniya', 'majority', 1960, '', 'Hassaniya Arabic, the spoken language of the Moors', '哈桑尼亚阿拉伯语，摩尔人之口语', PR),
    (MRT, 'religion', 'rel.sunni_islam', 'official', 1960, '', 'Sunni Islam (Maliki), the religion of the state and of 99% (WorldStatesmen)', '逊尼派伊斯兰教（马立克派），国教，信众占99%（WorldStatesmen）', C),
    (MRT, 'ethnic_group', 'eth.arab', 'ruling', 1960, '', 'The Bidhan (White Moors), about 30%, holding power (WorldStatesmen: Moors 70%)', '比丹人（白摩尔人），约30%，掌握权力（WorldStatesmen：摩尔人70%）', PR),
    (MRT, 'ethnic_group', 'eth.haratin', 'major', 1960, '', 'The Haratin (Black Moors), about 40% (WorldStatesmen, 2003)', '哈拉廷人（黑摩尔人），约40%（WorldStatesmen，2003年）', PR),
    (SEN, 'language', 'lang.french', 'official', 1960, '', 'French, the official language', '法语，官方语言', C),
    (SEN, 'language', 'lang.wolof', 'majority', 1960, '', 'Wolof, the lingua franca spoken by most', '沃洛夫语，多数人所操之通用语', PR),
    (SEN, 'religion', 'rel.sunni_islam', 'predominant', 1960, '', 'Sunni Islam, 97% (2019), mostly in the Sufi brotherhoods (Mouride, Tijaniyya)', '逊尼派伊斯兰教，97%（2019年），多属苏菲教团（穆里德、提加尼）', C),
    (SEN, 'ethnic_group', 'eth.wolof', 'major', 1960, '', 'Wolof 39.7% (2019)', '沃洛夫人39.7%（2019年）', C),
    (SEN, 'ethnic_group', 'eth.fula', 'major', 1960, '', 'Pulaar (Fula and Toucouleur) 27.5% (2019)', '普拉尔人（富拉与图库勒尔）27.5%（2019年）', C),
    (SEN, 'ethnic_group', 'eth.serer', 'minor', 1960, '', 'Serer 16% (2019); Senghor was Serer', '塞雷尔人16%（2019年）；桑戈尔为塞雷尔人', C),
    (GMR, 'language', 'lang.english', 'official', 1965, 1970, 'English, the official language', '英语，官方语言', C),
    (GMR, 'religion', 'rel.sunni_islam', 'predominant', 1965, 1970, 'Sunni Islam, the religion of over 90%', '逊尼派伊斯兰教，九成以上人口之宗教', C),
    (GMR, 'ethnic_group', 'eth.mandinka', 'major', 1965, 1970, 'Mandinka, the largest group and Jawara\'s', '曼丁戈人，最大族群，贾瓦拉所属', C),
    (GMB, 'language', 'lang.english', 'official', 1970, '', 'English, the official language', '英语，官方语言', C),
    (GMB, 'religion', 'rel.sunni_islam', 'predominant', 1970, '', 'Sunni Islam, 96.4% (2019)', '逊尼派伊斯兰教，96.4%（2019年）', C),
    (GMB, 'ethnic_group', 'eth.mandinka', 'major', 1970, '', 'Mandinka and Jahanka 33.3% (2019)', '曼丁戈与贾汉卡人33.3%（2019年）', C),
    (GMB, 'ethnic_group', 'eth.fula', 'minor', 1970, '', 'Fula, Toucouleur and Lorobo 18.2% (2019)', '富拉、图库勒尔与洛罗博人18.2%（2019年）', C),
    (GMB, 'ethnic_group', 'eth.wolof', 'minor', 1970, '', 'Wolof 12.9% (2019)', '沃洛夫人12.9%（2019年）', C),
    (GNB, 'language', 'lang.portuguese', 'official', 1973, '', 'Portuguese, official; Guinea-Bissau Creole the lingua franca', '葡萄牙语，官方语言；几内亚比绍克里奥尔语为通用语', C),
    (GNB, 'religion', 'rel.sunni_islam', 'major', 1973, '', 'Islam 46.1%, folk religions 30.6%, Christianity 18.9% (2020)', '伊斯兰教46.1%，民间宗教30.6%，基督教18.9%（2020年）', PR),
    (GNB, 'ethnic_group', 'eth.balanta', 'major', 1973, '', 'Balanta 30% (2015), the core of the army', '巴兰塔人30%（2015年），军队之骨干', C),
    (GNB, 'ethnic_group', 'eth.fula', 'major', 1973, '', 'Fula 30% (2015)', '富拉人30%（2015年）', C),
    (CPV, 'language', 'lang.portuguese', 'official', 1975, '', 'Portuguese, official; Cape Verdean Creole spoken by all', '葡萄牙语，官方语言；全民操佛得角克里奥尔语', C),
    (CPV, 'religion', 'rel.catholicism', 'majority', 1975, '', 'Catholic Christianity, 72.5% (2021)', '天主教，72.5%（2021年）', C),
    (CPV, 'ethnic_group', 'eth.cape_verdean', 'majority', 1975, '', 'Cape Verdean Creoles, about 70%', '佛得角克里奥尔人，约70%', PR),
    (GIN, 'language', 'lang.french', 'official', 1958, '', 'French, the official language', '法语，官方语言', C),
    (GIN, 'religion', 'rel.sunni_islam', 'predominant', 1958, '', 'Sunni Islam, 85.2% (2018)', '逊尼派伊斯兰教，85.2%（2018年）', C),
    (GIN, 'ethnic_group', 'eth.fula', 'major', 1958, '', 'Fula (Peul) 33.4% (2018)', '富拉人（颇尔人）33.4%（2018年）', C),
    (GIN, 'ethnic_group', 'eth.mandinka', 'major', 1958, '', 'Malinke 29.4% (2018); Touré, Condé and Doumbouya were Malinke', '马林凯人29.4%（2018年）；杜尔、阿尔法·孔戴与敦布亚为马林凯人', C),
    (GIN, 'ethnic_group', 'eth.susu', 'major', 1958, '', 'Susu 21.2% (2018); Conté was Susu', '苏苏人21.2%（2018年）；孔戴为苏苏人', C)]
for row in ATT:
    A(*row)
for pid_, pl, role, s, e, nen, nzh in [
        (MRT, 'place.nouakchott', 'official', 1960, '', 'Nouakchott, built from 1958 (the colony was governed from Saint-Louis)', '努瓦克肖特，1958年起兴建（殖民地由圣路易治理）'),
        (SEN, 'place.dakar', 'official', 1960, '', 'Dakar', '达喀尔'), (GMR, 'place.bathurst', 'official', 1965, 1970, 'Bathurst', '巴瑟斯特'),
        (GMB, 'place.bathurst', 'official', 1970, 1973, 'Bathurst, renamed Banjul on 24 April 1973', '巴瑟斯特，1973年4月24日改名班珠尔'), (GMB, 'place.banjul', 'official', 1973, '', 'Banjul', '班珠尔'),
        (GNB, 'place.madina_do_boe', 'seat', 1973, 1974, 'Madina do Boé, the PAIGC\'s seat in the liberated zones (WorldStatesmen: Boe 1973–1974)', '马迪纳-多博埃，几佛独立党于解放区之驻地（WorldStatesmen：博埃1973—1974年）'),
        (GNB, 'place.bissau', 'official', 1974, '', 'Bissau, from Portugal\'s recognition (1974)', '比绍，自葡萄牙承认（1974年）起'),
        (CPV, 'place.praia', 'official', 1975, '', 'Praia', '普拉亚'), (GIN, 'place.conakry', 'official', 1958, '', 'Conakry', '科纳克里')]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (MRT, 'official', 'Islamic Republic of Mauritania', '毛里塔尼亚伊斯兰共和国', 1960, '', 'Al-Jumhuriyya al-Islamiyya al-Muritaniyya', '阿拉伯语国名'),
        (SEN, 'official', 'Republic of Senegal', '塞内加尔共和国', 1960, '', 'République du Sénégal', '法语国名'),
        (GMR, 'official', 'The Gambia', '冈比亚', 1965, 1970, 'The name of the realm', '王国之名'),
        (GMB, 'official', 'Republic of The Gambia', '冈比亚共和国', 1970, '', 'The name from 24 April 1970', '1970年4月24日起之名'),
        (GMB, 'alternative', 'Islamic Republic of The Gambia', '冈比亚伊斯兰共和国', 2015, 2017, 'Jammeh\'s style, never formalised (WorldStatesmen: 10 December 2015–28 January 2017)', '贾梅所用称号，未正式确立（WorldStatesmen：2015年12月10日—2017年1月28日）'),
        (GNB, 'official', 'State of Guinea-Bissau', '几内亚比绍国', 1973, 1977, 'Estado da Guiné-Bissau, the name declared at Madina do Boé', '马迪纳-多博埃宣言所定之名'),
        (GNB, 'official', 'Republic of Guinea-Bissau', '几内亚比绍共和国', 1977, '', 'República da Guiné-Bissau from 13 March 1977', '1977年3月13日起之名'),
        (CPV, 'official', 'Republic of Cabo Verde', '佛得角共和国', 1975, '', 'República de Cabo Verde; "Cabo Verde" asked of the UN in 2013', '佛得角共和国；2013年请联合国用“Cabo Verde”'),
        (GIN, 'official', 'Republic of Guinea', '几内亚共和国', 1958, 1978, 'République de Guinée', '法语国名'),
        (GIN, 'official', 'People\'s Revolutionary Republic of Guinea', '几内亚人民革命共和国', 1978, 1984, 'The name adopted in 1978 and dropped after the coup', '1978年采用，政变后弃用'),
        (GIN, 'official', 'Republic of Guinea', '几内亚共和国', 1984, '', 'Restored after the coup of 1984', '1984年政变后恢复'),
        (GIN, 'alternative', 'Guinea-Conakry', '几内亚（科纳克里）', 1958, '', 'Used to distinguish it from its neighbours', '用以区别于邻国')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def AR(a, nm, pid_):
    s_ = ';'.join((W, {MRT: MR, SEN: SN, GMR: GM, GMB: GM, GNB: GW, CPV: CV, GIN: GN}[pid_]))
    return lambda y: (a, y, 'published', s_, C, f'enwiki "{nm}": {a:g} thousand km²', f'英文维基“{nm}”：{a:g}千平方公里')
def UN(pid_):
    s_ = ';'.join((W, {MRT: MR, SEN: SN, GMR: GM, GMB: GM, GNB: GW, CPV: CV, GIN: GN}[pid_]))
    return lambda p, y: (p, y, 'estimate', s_, PR, f'UN estimate for {y} (enwiki "Demographics")', f'联合国{y}年估计（英文维基“人口”）')
MA, SA, GA, BA, VA, NA = AR(1030.7, 'Mauritania', MRT), AR(196.7, 'Senegal', SEN), AR(11.3, 'The Gambia', GMB), AR(36.1, 'Guinea-Bissau', GNB), AR(4.0, 'Cape Verde', CPV), AR(245.9, 'Guinea', GIN)
MU, SU, GU, BU, VU, NU = UN(MRT), UN(SEN), UN(GMB), UN(GNB), UN(CPV), UN(GIN)
MEAS = {
    MRT: [(*MA(1970), *MU(1.12, 1970)), (*MA(1985), *MU(1.75, 1985)), (*MA(2000), *MU(2.70, 2000)), (*MA(2006), *MU(3.08, 2006)),
          (*MA(2007), *MU(3.15, 2007)), (*MA(2009), *MU(3.32, 2009)), (*MA(2019), *MU(4.38, 2019))],
    SEN: [(*SA(1961), *SU(3.37, 1961)), (*SA(1970), *SU(4.37, 1970)), (*SA(1990), *SU(7.54, 1990)), (*SA(2005), *SU(10.97, 2005)), (*SA(2020), *SU(16.79, 2020))],
    GMR: [(*GA(1967), *GU(0.485, 1967))],
    GMB: [(*GA(1980), *GU(0.719, 1980)), (*GA(1995), *GU(1.242, 1995)), (*GA(2005), *GU(1.66, 2005)), (*GA(2020), *GU(2.516, 2020))],
    GNB: [(*BA(1975), *BU(0.694, 1975)), (*BA(1982), *BU(0.87, 1982)), (*BA(1988), *BU(0.98, 1988)), (*BA(1995), *BU(1.125, 1995)), (*BA(1999), *BU(1.22, 1999)),
          (*BA(2001), *BU(1.27, 2001)), (*BA(2004), *BU(1.34, 2004)), (*BA(2008), *BU(1.45, 2008)), (*BA(2013), *BU(1.64, 2013)), (*BA(2020), *BU(1.927, 2020)),
          (*BA(2025), 2.18, 2025, 'estimate', ';'.join((W, GW, WGW)), PR, 'WorldStatesmen 2.13 million for 2024, grown', 'WorldStatesmen 2024年213万推算')],
    CPV: [(*VA(1980), 0.296, 1980, 'published', ';'.join((W, CV)), PR, 'census of 1980', '1980年户口普查'),
          (*VA(2010), 0.492, 2010, 'published', ';'.join((W, CV)), PR, 'census of 2010', '2010年户口普查')],
    GIN: [(*NA(1970), *NU(4.22, 1970)), (*NA(1990), *NU(6.35, 1990)), (*NA(2000), *NU(8.34, 2000)), (*NA(2009), *NU(10.02, 2009)), (*NA(2015), *NU(11.63, 2015)),
          (*NA(2023), *NU(14.41, 2023)), (*NA(2026), 15.4, 2026, 'estimate', ';'.join((W, GN, WGN)), PR, 'UN 14.41 million for 2023 grown at about 2.4% a year',
                                         '据联合国2023年1441万按年增约2.4%推算')]}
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
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision='', end_precision='',
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
d.link_event('E05725', GNB, 'party', '', source=SRC[GNB])     # Portuguese Colonial War (1961–1974)
# Mauritania
ev('Independence of Mauritania', '毛里塔尼亚独立', 'evt.independence', 1960, 1960, [(MRT, 'party', ST_), ('P01157', 'party', '')],
   'Mauritania, autonomous since 1958, became independent from France on 28 November 1960, with Ould Daddah as head of government and of state.',
   '1958年起自治之毛里塔尼亚于1960年11月28日脱离法国独立，达达赫为政府与国家首脑。', SRC[MRT])
ev('1978 Mauritanian coup d\'état', '1978年毛里塔尼亚政变', 'evt.coup', 1978, 1978, [(MRT, 'party', PH_)],
   'Officers led by Mustafa Ould Salek deposed Ould Daddah (10 July 1978) amid the costly war in Western Sahara and formed the Military Committee for National Recovery.',
   '穆斯塔法·乌尔德·萨勒克等军官于1978年7月10日推翻达达赫，时值西撒哈拉战争耗费巨大，成立全国复兴军事委员会。', SRC[MRT], wikidata='Q96363593')
ev('Abolition of slavery in Mauritania', '毛里塔尼亚废除奴隶制', 'evt.reform', 1981, 1981, [(MRT, 'party', '')],
   'Haidalla\'s junta abolished slavery by decree (July 1981), the last country to do so; it was made a crime only in 2007.',
   '海达拉军政府于1981年7月以法令废除奴隶制，为最后废除之国家；2007年始入刑。', SRC[MRT])
ev('1984 Mauritanian coup d\'état', '1984年毛里塔尼亚政变', 'evt.coup', 1984, 1984, [(MRT, 'party', '')],
   'Maaouya Ould Taya replaced Haidalla at the head of the CMSN while Haidalla was abroad (12 December 1984).',
   '马阿维亚·乌尔德·塔亚趁海达拉出国，于1984年12月12日取而代之为全国救国军事委员会主席。', SRC[MRT], wikidata='Q63111212')
ev('Mauritania–Senegal Border War', '毛里塔尼亚—塞内加尔边界战争', 'evt.war', 1989, 1991, [(MRT, 'party', ''), (SEN, 'party', '')],
   'A herders\' dispute on the Senegal river (April 1989) led to pogroms in both capitals, the expulsion of tens of thousands of black Mauritanians and a break in relations until 1992.',
   '1989年4月塞内加尔河畔牧民纠纷引发两国首都之屠戮，数万黑人毛里塔尼亚人遭驱逐，两国断交至1992年。', SRC[MRT], wikidata='Q2578207')
ev('Mauritanian constitution of 1991', '1991年毛里塔尼亚宪法', 'evt.constitution', 1991, 1991, [(MRT, 'party', '')],
   'The constitution approved by referendum (12 July 1991) restored a multiparty presidential republic; Taya was elected in January 1992 and the CMSN dissolved in April.',
   '1991年7月12日公投通过之宪法恢复多党总统共和制；塔亚于1992年1月当选，全国救国军事委员会于4月解散。', SRC[MRT])
ev('2005 Mauritanian coup d\'état', '2005年毛里塔尼亚政变', 'evt.coup', 2005, 2005, [(MRT, 'party', PH_)],
   'Colonel Ely Ould Mohamed Vall\'s Military Council for Justice and Democracy deposed Taya while he was abroad (3 August 2005) and promised elections.',
   '埃利·乌尔德·穆罕默德·瓦勒上校之正义与民主军事委员会趁塔亚出国，于2005年8月3日将其推翻，并承诺选举。', SRC[MRT], wikidata='Q3495710')
ev('2007 Mauritanian presidential election', '2007年毛里塔尼亚总统选举', 'evt.election', 2007, 2007, [(MRT, 'party', PH_)],
   'Sidi Ould Cheikh Abdallahi won the run-off (25 March 2007) and took office on 19 April, ending the transition.',
   '西迪·乌尔德·谢赫·阿卜达拉希于2007年3月25日第二轮获胜，4月19日就职，过渡结束。', SRC[MRT])
ev('2008 Mauritanian coup d\'état', '2008年毛里塔尼亚政变', 'evt.coup', 2008, 2008, [(MRT, 'party', PH_)],
   'General Mohamed Ould Abdel Aziz deposed Abdallahi (6 August 2008) after his attempt to dismiss the army chiefs, and set up a High Council of State.',
   '阿卜达拉希欲撤换军队首长，穆罕默德·乌尔德·阿卜杜勒·阿齐兹将军于2008年8月6日将其推翻，设最高国务委员会。', SRC[MRT], wikidata='Q2465567')
ev('Dakar Accord on Mauritania', '关于毛里塔尼亚之达喀尔协议', 'evt.treaty', 2009, 2009, [(MRT, 'party', PH_), (SEN, 'party', '')],
   'Under Senegalese mediation the junta and the opposition agreed (June 2009) on an interim government and elections; Abdel Aziz won on 18 July and took office on 5 August 2009.',
   '经塞内加尔斡旋，军政府与反对派于2009年6月议定过渡政府与选举；阿卜杜勒·阿齐兹7月18日胜选，8月5日就职。', SRC[MRT])
ev('2019 Mauritanian presidential election', '2019年毛里塔尼亚总统选举', 'evt.election', 2019, 2019, [(MRT, 'party', '')],
   'Mohamed Ould Ghazouani won in the first round (22 June 2019): the first transfer of power between two elected presidents.',
   '穆罕默德·乌尔德·加祖阿尼于2019年6月22日首轮胜选：两位民选总统之间首次权力交接。', SRC[MRT])
# Senegal
ev('Break-up of the Mali Federation', '马里联邦解体', 'evt.independence', 1960, 1960, [(SEN, 'party', ST_)],
   'Senegal withdrew from the Mali Federation, independent since 20 June 1960, on the night of 19–20 August 1960 and expelled Modibo Keïta; the Sudanese Republic proclaimed itself Mali on 22 September (X1358).',
   '塞内加尔于1960年8月19—20日夜退出6月20日已独立之马里联邦，并驱逐莫迪博·凯塔；苏丹共和国于9月22日自称马里（X1358）。', SRC[SEN], wikidata='Q216632')
ev('Senegalese political crisis of 1962', '1962年塞内加尔政治危机', 'evt.coup', 1962, 1962, [(SEN, 'party', PH_)],
   'A motion of censure against Prime Minister Mamadou Dia led him to block the assembly with gendarmes (17 December 1962); the army sided with Senghor, Dia was arrested, and the constitution of 1963 abolished the prime ministership.',
   '针对总理马马杜·迪亚之不信任动议使其以宪兵封锁议会（1962年12月17日）；军队站在桑戈尔一边，迪亚被捕，1963年宪法废除总理职。', SRC[SEN])
ev('Resignation of Léopold Sédar Senghor', '桑戈尔辞职', 'evt.reform', 1980, 1981, [(SEN, 'party', PH_)],
   'Senghor resigned on 31 December 1980, the first African president to leave office voluntarily; Prime Minister Abdou Diouf succeeded him on 1 January 1981 and opened full multipartism.',
   '桑戈尔于1980年12月31日辞职，为首位自愿离任之非洲总统；总理阿卜杜·迪乌夫于1981年1月1日继任，开放全面多党制。', SRC[SEN])
ev('Casamance conflict', '卡萨芒斯冲突', 'evt.civil_war', 1982, '', [(SEN, 'party', ''), (GNB, 'affected', '')],
   'The separatist MFDC rose in Casamance (December 1982); a low-level war with refuges in Guinea-Bissau and The Gambia, largely ended by the agreements of 2004 and 2022.',
   '分离主义之卡萨芒斯民主力量运动于1982年12月起事；低强度战争，以几内亚比绍与冈比亚为庇护地，2004与2022年协议后大体平息。', SRC[SEN], wikidata='Q209965')
ev('2000 Senegalese presidential election', '2000年塞内加尔总统选举', 'evt.election', 2000, 2000, [(SEN, 'party', PH_)],
   'Abdoulaye Wade defeated Abdou Diouf in the run-off (19 March 2000), ending forty years of Socialist rule (inaugurated 1 April).',
   '阿卜杜拉耶·瓦德于2000年3月19日第二轮击败阿卜杜·迪乌夫，结束社会党四十年执政（4月1日就职）。', SRC[SEN], wikidata='Q2114991')
ev('2012 Senegalese presidential election', '2012年塞内加尔总统选举', 'evt.election', 2012, 2012, [(SEN, 'party', PH_)],
   'Macky Sall defeated Wade, who had sought a contested third term, in the run-off (25 March 2012).',
   '马基·萨勒于2012年3月25日第二轮击败寻求争议性第三任期之瓦德。', SRC[SEN])
ev('2024 Senegalese presidential election', '2024年塞内加尔总统选举', 'evt.election', 2024, 2024, [(SEN, 'party', '')],
   'After Sall\'s postponement was struck down by the Constitutional Council, Bassirou Diomaye Faye of PASTEF won in the first round (24 March 2024).',
   '萨勒推迟选举之举为宪法委员会否决后，帕斯泰夫党之巴西鲁·迪奥马耶·法耶于2024年3月24日首轮胜选。', SRC[SEN])
ev('Senegambia Confederation', '塞内冈比亚邦联', 'evt.treaty', 1982, 1989, [(SEN, 'party', ''), (GMB, 'party', '')],
   'The confederal pact (signed 12 December 1981, in force 1 February 1982) gave Senegal and The Gambia a confederal president (Diouf), council, assembly and joint forces; Senegal ended it on 30 September 1989 (X1359).',
   '邦联条约（1981年12月12日签订，1982年2月1日生效）为塞内加尔与冈比亚设邦联总统（迪乌夫）、理事会、议会与联合部队；塞内加尔于1989年9月30日终止之（X1359）。', SRC[SEN], wikidata='Q828443')
# The Gambia
ev('Independence of The Gambia', '冈比亚独立', 'evt.independence', 1965, 1965, [(GMR, 'party', ST_), (GBR, 'party', '')],
   'The Gambia became independent within the Commonwealth on 18 February 1965, with Jawara as prime minister; a republic referendum failed in November 1965.',
   '冈比亚于1965年2月18日在英联邦内独立，贾瓦拉任总理；1965年11月共和公投未获通过。', SRC[GMR])
ev('Gambian republic referendum of 1970', '1970年冈比亚共和公投', 'evt.election', 1970, 1970, [(GMR, 'affected', EN_), (GMB, 'party', ST_)],
   'The second referendum (April 1970) approved the republican constitution; The Gambia became a republic with Jawara as president on 24 April 1970.',
   '第二次公投（1970年4月）通过共和宪法；冈比亚于1970年4月24日成为共和国，贾瓦拉任总统。', SRC[GMB])
ev('1981 Gambian coup attempt', '1981年冈比亚政变未遂', 'evt.coup', 1981, 1981, [(GMB, 'party', ''), (SEN, 'party', '')],
   'Kukoi Samba Sanyang\'s National Revolutionary Council seized Banjul while Jawara was in London (30 July 1981); Senegalese troops crushed it within a week.',
   '库科伊·桑巴·桑扬之全国革命委员会趁贾瓦拉在伦敦夺取班珠尔（1981年7月30日）；塞内加尔军队一周内平定之。', SRC[GMB], wikidata='Q60788470')
ev('1994 Gambian coup d\'état', '1994年冈比亚政变', 'evt.coup', 1994, 1994, [(GMB, 'party', PH_)],
   'Lieutenant Yahya Jammeh and junior officers deposed Jawara (22 July 1994) and formed the Armed Forces Provisional Ruling Council.',
   '叶海亚·贾梅中尉与下级军官于1994年7月22日推翻贾瓦拉，成立武装部队临时执政委员会。', SRC[GMB], wikidata='Q4589458')
ev('Gambian presidential election of 1996', '1996年冈比亚总统选举', 'evt.election', 1996, 1996, [(GMB, 'party', PH_)],
   'Jammeh, retired from the army, won the election of 26 September 1996 under the new constitution approved in August, and was inaugurated in November.',
   '已退役之贾梅依8月通过之新宪法赢得1996年9月26日选举，11月就职。', SRC[GMB])
ev('2016–2017 Gambian constitutional crisis', '2016—2017年冈比亚宪政危机', 'evt.succession', 2016, 2017, [(GMB, 'party', PH_), (SEN, 'party', '')],
   'Jammeh conceded defeat to Adama Barrow (December 2016), then rejected the result; Barrow was sworn in at Dakar (19 January 2017) and ECOWAS troops entered until Jammeh left (21 January).',
   '贾梅先认负于阿达马·巴罗（2016年12月），后又拒认结果；巴罗于达喀尔宣誓就职（2017年1月19日），西共体部队进入，至贾梅离境（1月21日）。', SRC[GMB], wikidata='Q28398113')
# Guinea-Bissau
ev('Declaration of independence of Guinea-Bissau', '几内亚比绍宣布独立', 'evt.independence', 1973, 1974, [(GNB, 'party', ST_), (PRP, 'party', '')],
   'The PAIGC\'s People\'s National Assembly proclaimed the state at Madina do Boé (24 September 1973); after the Carnation Revolution Portugal recognised it (10 September 1974).',
   '几佛独立党之全国人民议会于马迪纳-多博埃宣布建国（1973年9月24日）；康乃馨革命后葡萄牙承认之（1974年9月10日）。', SRC[GNB], place_id='place.madina_do_boe')
ev('1980 Guinea-Bissau coup d\'état', '1980年几内亚比绍政变', 'evt.coup', 1980, 1980, [(GNB, 'party', PH_), (CPV, 'affected', '')],
   'Prime Minister João Bernardo Vieira deposed Luís Cabral (14 November 1980) and ended the project of union with Cabo Verde.',
   '总理若昂·贝尔纳多·维埃拉于1980年11月14日推翻路易斯·卡布拉尔，终结与佛得角联合之构想。', SRC[GNB], wikidata='Q60750764')
ev('Guinea-Bissau constitution of 1984', '1984年几内亚比绍宪法', 'evt.constitution', 1984, 1984, [(GNB, 'party', PH_)],
   'The constitution of 16 May 1984 ended the Council of the Revolution and restored the PAIGC as the only party, with Vieira as chairman of the Council of State.',
   '1984年5月16日宪法结束革命委员会，恢复几佛独立党为唯一政党，维埃拉任国务委员会主席。', SRC[GNB])
ev('Multiparty opening in Guinea-Bissau', '几内亚比绍多党开放', 'evt.reform', 1991, 1991, [(GNB, 'party', PH_)],
   'The constitutional revision of May 1991 ended the PAIGC\'s monopoly; a prime minister was appointed in December and the first multiparty elections were held in 1994.',
   '1991年5月修宪终结几佛独立党之垄断；12月任命总理，1994年首次多党选举。', SRC[GNB])
ev('Guinea-Bissau Civil War', '几内亚比绍内战', 'evt.civil_war', 1998, 1999, [(GNB, 'party', PH_), (SEN, 'party', ''), ('P01158', 'party', '')],
   'Ansumane Mané\'s army revolt (7 June 1998) against Vieira, backed by Senegalese and Guinean troops, ended with the junta\'s capture of Bissau and Vieira\'s exile (May 1999).',
   '安苏马内·马内于1998年6月7日起兵反维埃拉，后者得塞内加尔与几内亚军队支持；1999年5月军政府攻占比绍，维埃拉流亡。', SRC[GNB], wikidata='Q1781457')
ev('2003 Guinea-Bissau coup d\'état', '2003年几内亚比绍政变', 'evt.coup', 2003, 2003, [(GNB, 'party', PH_)],
   'General Veríssimo Correia Seabra deposed Kumba Yala (14 September 2003); a transition charter named Henrique Rosa interim president.',
   '韦里西莫·科雷亚·塞亚布拉将军于2003年9月14日推翻孔巴·亚拉；过渡宪章任命恩里克·罗萨为临时总统。', SRC[GNB], wikidata='Q61946226')
ev('Guinea-Bissau presidential election of 2005', '2005年几内亚比绍总统选举', 'evt.election', 2005, 2005, [(GNB, 'party', PH_)],
   'João Bernardo Vieira, back from exile, won the run-off (24 July 2005) and took office on 1 October, ending the transition.',
   '流亡归来之若昂·贝尔纳多·维埃拉于2005年7月24日第二轮获胜，10月1日就职，过渡结束。', SRC[GNB])
ev('Assassination of João Bernardo Vieira', '若昂·贝尔纳多·维埃拉遇刺', 'evt.assassination', 2009, 2009, [(GNB, 'party', '')],
   'Soldiers killed President Vieira (2 March 2009) hours after a bomb killed the chief of staff, Tagme Na Waie.',
   '总参谋长塔格梅·纳瓦伊遭炸弹身亡数小时后，士兵于2009年3月2日杀害维埃拉总统。', SRC[GNB])
ev('2012 Guinea-Bissau coup d\'état', '2012年几内亚比绍政变', 'evt.coup', 2012, 2012, [(GNB, 'party', PH_)],
   'The army seized power between the two rounds of the presidential election (12 April 2012); ECOWAS mediated a transition under Serifo Nhamadjo.',
   '军队于总统选举两轮之间夺权（2012年4月12日）；西共体斡旋，由塞里福·尼扬贾乔主持过渡。', SRC[GNB], wikidata='Q621827')
ev('Guinea-Bissau general election of 2014', '2014年几内亚比绍大选', 'evt.election', 2014, 2014, [(GNB, 'party', PH_)],
   'José Mário Vaz won the presidential run-off (18 May 2014) and took office on 23 June, ending the transition.',
   '若泽·马里奥·瓦斯于2014年5月18日第二轮获胜，6月23日就职，过渡结束。', SRC[GNB])
ev('2025 Guinea-Bissau coup d\'état', '2025年几内亚比绍政变', 'evt.coup', 2025, 2025, [(GNB, 'party', PH_)],
   'Officers announced on 26 November 2025, before the results of the presidential election, that they had deposed Embaló; General Horta N\'Tam was sworn in as transitional president for one year.',
   '军官于2025年11月26日、总统选举结果公布前宣布推翻恩巴洛；奥尔塔·恩塔姆将军宣誓就任为期一年之过渡总统。', SRCN[GNB], wikidata='Q137036104')
# Cabo Verde
ev('Independence of Cabo Verde', '佛得角独立', 'evt.independence', 1975, 1975, [(CPV, 'party', ST_), (PRP, 'party', '')],
   'Cabo Verde became independent from Portugal on 5 July 1975 under the PAIGC, with Aristides Pereira as president and Pedro Pires as prime minister.',
   '佛得角于1975年7月5日在几佛独立党领导下脱离葡萄牙独立，阿里斯蒂德斯·佩雷拉任总统，佩德罗·皮雷斯任总理。', SRC[CPV])
ev('End of the single party in Cabo Verde', '佛得角一党制之终结', 'evt.reform', 1990, 1990, [(CPV, 'party', PH_)],
   'The PAICV renounced its leading role (February 1990) and parties were legalised (September); the MpD won the first multiparty elections in January 1991.',
   '佛得角独立党于1990年2月放弃领导地位，9月政党合法化；争取民主运动于1991年1月首次多党选举中获胜。', SRC[CPV])
ev('2026 Cabo Verdean presidential election', '2026年佛得角总统选举', 'evt.election', 2026, 2026, [(CPV, 'party', '')],
   'José Maria Neves, who had suspended his functions in September, was re-elected in the first round (15 November 2026) with about 64% on a turnout of about a third.',
   '9月起暂停职务之若泽·马里亚·内维斯于2026年11月15日首轮连任，得票约64%，投票率约三分之一。', SRCN[CPV])
# Guinea
ev('1958 Guinean constitutional referendum', '1958年几内亚宪法公投', 'evt.independence', 1958, 1958, [(GIN, 'party', ST_), ('P01157', 'party', '')],
   'French Guinea alone rejected the constitution of the Fifth Republic (28 September 1958); France withdrew at once and Guinea proclaimed its independence on 2 October 1958.',
   '法属几内亚独自否决第五共和国宪法（1958年9月28日）；法国即刻撤出，几内亚于1958年10月2日宣布独立。', SRC[GIN], wikidata='Q5616514')
ev('Operation Green Sea', '绿海行动', 'evt.invasion', 1970, 1970, [(GIN, 'party', ''), (PRP, 'party', '')],
   'Portuguese forces and Guinean exiles raided Conakry (22 November 1970) to free prisoners and strike the PAIGC; the failure was followed by the purges of Camp Boiro.',
   '葡萄牙军队与几内亚流亡者于1970年11月22日突袭科纳克里，以释放俘虏并打击几佛独立党；失败后继以布瓦罗营之清洗。', SRC[GIN], wikidata='Q770372')
ev('1984 Guinean coup d\'état', '1984年几内亚政变', 'evt.coup', 1984, 1984, [(GIN, 'party', PH_)],
   'A week after Sékou Touré\'s death, Colonel Lansana Conté seized power (3 April 1984) and formed the Military Committee for National Recovery.',
   '塞古·杜尔去世一周后，兰萨纳·孔戴上校于1984年4月3日夺权，成立全国复兴军事委员会。', SRC[GIN], wikidata='Q60750351')
ev('1993 Guinean presidential election', '1993年几内亚总统选举', 'evt.election', 1993, 1993, [(GIN, 'party', PH_)],
   'The first multiparty presidential election (19 December 1993) returned Conté under the Fundamental Law of 1990.',
   '首次多党总统选举（1993年12月19日）依1990年根本法选出孔戴。', SRC[GIN])
ev('2008 Guinean coup d\'état', '2008年几内亚政变', 'evt.coup', 2008, 2008, [(GIN, 'party', PH_)],
   'Hours after Conté\'s death, Captain Moussa Dadis Camara announced the National Council for Democracy and Development (23 December 2008).',
   '孔戴去世数小时后，穆萨·达迪斯·卡马拉上尉宣布成立全国民主和发展委员会（2008年12月23日）。', SRC[GIN], wikidata='Q2282672')
ev('28 September 2009 Conakry stadium massacre', '2009年9月28日科纳克里体育场屠杀', 'evt.mass_atrocity', 2009, 2009, [(GIN, 'party', '')],
   'Soldiers fired on an opposition rally in the Conakry stadium (28 September 2009), killing over 150 people and raping scores of women.',
   '士兵向科纳克里体育场之反对派集会开火（2009年9月28日），杀害逾150人，强暴众多妇女。', SRC[GIN])
ev('2010 Guinean presidential election', '2010年几内亚总统选举', 'evt.election', 2010, 2010, [(GIN, 'party', PH_)],
   'Alpha Condé won the run-off (7 November 2010), the first freely contested presidential election, and took office on 21 December.',
   '阿尔法·孔戴于2010年11月7日第二轮获胜，为首次自由竞争之总统选举，12月21日就职。', SRC[GIN])
ev('2021 Guinean coup d\'état', '2021年几内亚政变', 'evt.coup', 2021, 2021, [(GIN, 'party', PH_)],
   'Special forces under Colonel Mamady Doumbouya seized Condé (5 September 2021) and formed the National Committee of Reconciliation and Development.',
   '马马迪·敦布亚上校率特种部队于2021年9月5日扣押孔戴，成立全国团结发展委员会。', SRC[GIN], wikidata='Q108419092')
ev('2025 Guinean presidential election', '2025年几内亚总统选举', 'evt.election', 2025, 2026, [(GIN, 'party', PH_)],
   'After the constitution approved by referendum (21 September 2025), Doumbouya won the presidential election of 28 December 2025 and was inaugurated on 17 January 2026.',
   '2025年9月21日公投通过宪法后，敦布亚赢得2025年12月28日总统选举，于2026年1月17日就职。', SRC[GIN], wikidata='Q106747591')

# ------------------------------------------------------------------ 8. records (exclusions.csv): S297 C075, C080; D1 a, D2 a
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    X_NEW.append(d.add_exclusion(region_id='reg.west_africa', **kw))
X(name_en='Mali Federation (1959–1960)', name_zh='马里联邦（1959—1960年）', start=1959, end=1960, outcome='i3', related_polity_id=SEN, source=SRC[SEN],
  reason_en='Tested (S297 C075; S308 D1 a): Senegal and the Sudanese Republic formed the federation on 4 April 1959, self-governing inside the French Community (I1, '
  'I2 T1: France kept foreign affairs and defence); independent on 20 June 1960, it broke up when Senegal withdrew on 20 August 1960. Two months of independence '
  'fail I3 (a defined territory held for about a year). Senegal starts at the break-up; the Sudanese Republic (Mali, P01175) is treated in S3-G13-B10b',
  reason_zh='检验（S297 C075；S308 D1 a）：塞内加尔与苏丹共和国于1959年4月4日组成联邦，于法兰西共同体内自治（I1、I2 T1：法国保留外交与国防）；1960年6月20日独立，1960年'
  '8月20日塞内加尔退出而解体。独立两月，不符I3（据有明确领土约一年）。塞内加尔自解体起算；苏丹共和国（马里，P01175）于S3-G13-B10b处理')
X(name_en='Senegambia Confederation (1982–1989)', name_zh='塞内冈比亚邦联（1982—1989年）', start=1982, end=1989, outcome='non_polity', related_polity_id=SEN, source=SRC[SEN],
  reason_en='Tested (S297 C080; S308 D2 a) under I5 v1.12: the pact of 1981 set up a confederal president (Diouf) and vice-president (Jawara), a council of ministers, '
  'a confederal assembly and integrated security forces, but each member kept its sovereignty, its own foreign relations, UN membership and treaties, and the '
  'planned economic and monetary union never came; outsiders did not deal with it as a unit. Senegal ended it on 30 September 1989. Recorded as an event (both '
  'members take part)',
  reason_zh='依I5 v1.12检验（S297 C080；S308 D2 a）：1981年条约设邦联总统（迪乌夫）与副总统（贾瓦拉）、部长理事会、邦联议会及整合之安全部队，然各成员保留主权、各自之对外'
  '关系、联合国席位与条约，预定之经济与货币联盟始终未成；外界不将其视为一体。塞内加尔于1989年9月30日终止之。记为事件（两成员均为参与方）')

# ------------------------------------------------------------------ 9. administrations (W10): the colonies before independence
FRS = lambda a, b: ';'.join(p for p, (s, e) in FR.items() if s < b and e > a)
ADM = []
for nm, nz, typ, s_, e_, ids, cc, cert, nen, nzh, q in [
        ('French Senegal (1817–1960)', '法属塞内加尔（1817—1960年）', 'colony', 1817, 1960, FRS(1817, 1960), 'SEN', C,
         'From the French reoccupation of Saint-Louis and Gorée (25 January 1817): the colony grew by Faidherbe\'s conquests and the protectorates over the Wolof and '
         'Serer kingdoms (1859–1891), was the seat of French West Africa (16 June 1895), an overseas territory (1946) and autonomous in the French Community '
         '(1958), until the break-up of the Mali Federation (20 August 1960; X1358).', '自法国重占圣路易与戈雷（1817年1月25日）起：殖民地经费代尔布征服及对沃洛夫与塞雷尔诸王国之'
         '保护（1859—1891年）而扩展，为法属西非之治所（1895年6月16日），1946年为海外领地，1958年于法兰西共同体内自治，至马里联邦解体（1960年8月20日；X1358）止。', ''),
        ('French Mauritania (1903–1960)', '法属毛里塔尼亚（1903—1960年）', 'colony', 1903, 1960, FRS(1903, 1960), 'MRT', C,
         'Coppolani\'s protectorate over the Moorish emirates (12 May 1903), a civil territory of French West Africa (1904) governed from Saint-Louis, a colony (1920), '
         'an overseas territory (1946) and the autonomous Islamic Republic (1958), until independence (28 November 1960). Adrar resisted to 1909 (X1310).',
         '科波拉尼对摩尔诸埃米尔国之保护（1903年5月12日），法属西非之民政领地（1904年），由圣路易治理，1920年为殖民地，1946年为海外领地，1958年为自治之伊斯兰共和国，至独立'
         '（1960年11月28日）止。阿德拉尔抵抗至1909年（X1310）。', 'Q5148343'),
        ('French Guinea (1891–1958)', '法属几内亚（1891—1958年）', 'colony', 1891, 1958, FRS(1891, 1958), 'GIN', C,
         'The colony of the Rivières du Sud (1 August 1891; coastal protectorates from 1849), French Guinea from 10 March 1893, part of French West Africa, extended over '
         'Futa Jallon and Samori\'s lands (1896–1898), an overseas territory (1946), until the referendum and independence (2 October 1958).',
         '南方诸河殖民地（1891年8月1日；1849年起有沿海保护地），1893年3月10日起为法属几内亚，属法属西非，扩展至富塔贾隆与萨莫里之地（1896—1898年），1946年为海外领地，至公投与'
         '独立（1958年10月2日）止。', 'Q797433'),
        ('British Gambia (1816–1965)', '英属冈比亚（1816—1965年）', 'colony', 1816, 1965, GBR, 'GMB', C,
         'From the founding of Bathurst (1816): governed with Sierra Leone for long periods, a separate colony (1888), a protectorate over the river kingdoms (1894) and '
         'the Gambia Colony and Protectorate (1901), self-governing from 1963, until independence (18 February 1965).',
         '自建巴瑟斯特（1816年）起：长期与塞拉利昂合治，1888年为单独殖民地，1894年对沿河诸王国设保护，1901年为冈比亚殖民地与保护地，1963年起自治，至独立（1965年2月18日）止。', 'Q3557236'),
        ('Portuguese Guinea (1879–1974)', '葡属几内亚（1879—1974年）', 'colony', 1879, 1974, ';'.join((POR, PRP)), 'GNB', C,
         'Bissau and Cacheu, separated from Cabo Verde as Portuguese Guinea (18 March 1879), pacified by 1936, an overseas province (1951); the PAIGC\'s war (1963–1974) '
         'and its state of 1973 held most of the countryside while Portugal held Bissau and the towns until 10 September 1974.',
         '比绍与卡谢乌于1879年3月18日自佛得角分出为葡属几内亚，1936年平定，1951年为海外省；几佛独立党之战争（1963—1974年）及其1973年之国家据有大部乡村，葡萄牙据比绍与诸城镇至'
         '1974年9月10日。', 'Q2002279'),
        ('Portuguese Cape Verde (1462–1975)', '葡属佛得角（1462—1975年）', 'colony', 1462, 1975, ';'.join((POR, PRP)), 'CPV', C,
         'The uninhabited islands settled from Ribeira Grande on Santiago (1462), a hub of the Atlantic slave trade, governing the Guinea coast until 1879, an overseas '
         'province (1951), until independence (5 July 1975).', '无人之群岛自圣地亚哥岛里贝拉格兰德开拓（1462年），为大西洋奴隶贸易之枢纽，至1879年兼治几内亚海岸，1951年为海外省，'
         '至独立（1975年7月5日）止。', 'Q3023340')]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh, wikidata=q)
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=SRCX, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-25)
for pid_, name, rel_, q, nen, nzh in [
        (MRT, 'Mauritania', 'same', 'Q1025', 'Snapshots 1961 to 2024 (1044.3 to 1975, 1053.2 from 1976); the data starts in 1960 (date_check)', '快照1961—2024年（至1975年1044.3，1976年起1053.2）；本数据始于1960年（date_check）'),
        (SEN, 'Republic of Senegal', 'same', 'Q1041', 'Snapshots 1961 to 2024 (200.4); the data starts in 1960 (date_check)', '快照1961—2024年（200.4）；本数据始于1960年（date_check）'),
        (GMB, 'Republic of The Gambia', 'same', 'Q1005', 'Snapshots 1967 to 2024 (11.4); the layer also covers the realm years 1967–1970 (date_check)', '快照1967—2024年（11.4）；图层亦涵盖1967—1970年王国时期（date_check）'),
        (GMR, 'Republic of The Gambia', 'part', 'Q1005', 'The realm years 1967–1970 are drawn under the republic\'s layer (date_check)', '1967—1970年王国时期绘于共和国图层之下（date_check）'),
        (GNB, 'Republic of Guinea-Bissau', 'same', 'Q1007', 'Snapshots 1973 to 2024 (33.0)', '快照1973—2024年（33.0）'),
        (CPV, 'Republic of Cabo Verde', 'same', 'Q1011', 'Snapshots 1976 to 2024 (9.2, with territorial waters); the data starts in 1975 (date_check)', '快照1976—2024年（9.2，含领海）；本数据始于1975年（date_check）'),
        (GIN, 'Guinea', 'same', 'Q1006', 'Snapshots 1960 to 2024 (245.4); the data starts in 1958 (date_check)', '快照1960—2024年（245.4）；本数据始于1958年（date_check）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. flags (§7c): the national flags, adopted by law
FLG = [
    (MRT, 1960, 2017, 'Flag of Mauritania (1959–2017).svg', 'Flag of Mauritania', '毛里塔尼亚国旗', 'The green flag with a golden crescent and star, adopted on 1 April 1959 (WorldStatesmen).',
     '绿底金色新月与星旗，1959年4月1日采用（WorldStatesmen）。'),
    (MRT, 2017, '', 'Flag of Mauritania.svg', 'Flag of Mauritania', '毛里塔尼亚国旗', 'Red stripes added for the blood of the martyrs after the referendum of 2017 (adopted 28 November 2017).',
     '2017年公投后加红条以纪念烈士之血（2017年11月28日采用）。'),
    (SEN, 1960, '', 'Flag of Senegal.svg', 'Flag of Senegal', '塞内加尔国旗', 'The green, yellow and red tricolour with a green star, adopted on 20 August 1960 in place of the Mali Federation\'s flag.',
     '绿黄红三色旗，中有绿星，1960年8月20日采用以代马里联邦旗。'),
    (GMR, 1965, 1970, 'Flag of The Gambia.svg', 'Flag of The Gambia', '冈比亚国旗', 'The red, blue and green flag with white fimbriations, adopted at independence (18 February 1965).',
     '红蓝绿三色旗，间以白条，独立时采用（1965年2月18日）。'),
    (GMB, 1970, '', 'Flag of The Gambia.svg', 'Flag of The Gambia', '冈比亚国旗', 'The flag of 1965, kept by the republic.', '共和国沿用1965年国旗。'),
    (GNB, 1973, '', 'Flag of Guinea-Bissau.svg', 'Flag of Guinea-Bissau', '几内亚比绍国旗', 'The PAIGC\'s red, yellow and green flag with a black star, adopted at the declaration of 24 September 1973.',
     '几佛独立党之红黄绿旗，中有黑星，1973年9月24日宣言时采用。'),
    (CPV, 1975, 1992, 'Flag of Cape Verde (1975–1992).svg', 'Flag of Cabo Verde', '佛得角国旗', 'The PAIGC-style flag with a wreath, shell and star, used from independence to 25 September 1992.',
     '几佛独立党式样之旗，有花环、贝壳与星，自独立用至1992年9月25日。'),
    (CPV, 1992, '', 'Flag of Cape Verde.svg', 'Flag of Cabo Verde', '佛得角国旗', 'The blue flag with a red and white band and ten stars for the islands, adopted on 25 September 1992.',
     '蓝底红白横带、十星代表诸岛之旗，1992年9月25日采用。'),
    (GIN, 1958, '', 'Flag of Guinea.svg', 'Flag of Guinea', '几内亚国旗', 'The red, yellow and green tricolour adopted on 2 October 1958.', '1958年10月2日采用之红黄绿三色旗。')]
for pid_, s_, e_, fn, nen_, nzh_, nen, nzh in FLG:
    d.add_flag(pid_, start=s_, end=e_, commons_file=fn, evidence='official', source=SRC[pid_], name_en=nen_, name_zh=nzh_, certainty=C, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the modern states of S296 (Egypt, Libya, the Sudan) and S295 (the Maghrib).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
JUN = g('D', 'Junta rule after a coup.', '政变后之军政府统治。')
RT = {
  MRT: [CC(g('C', 'Iron-ore exports from Zouérat, then drought.', '祖埃拉特铁矿出口，继而旱灾。'), g('D', 'Overstretched by the Polisario war.', '为波利萨里奥战争所拖累。'), OR, OR,
           g('C', 'A new state built under one party.', '一党治下新建国家。'), g('D', 'Slavery persisted; nomads ruined by drought.', '奴隶制犹存；游牧民因旱灾破产。')),
        CC(g('D', 'Debt and drought; structural adjustment.', '债务与旱灾；结构调整。'), g('D', 'Withdrew from Western Sahara.', '撤出西撒哈拉。'), OR, OR,
           g('D', 'Successive juntas and coups.', '军政府与政变相继。'), g('D', 'The expulsions and killings of 1989–1991.', '1989—1991年之驱逐与杀戮。')),
        CC(OR, OR, OR, OR, g('C', 'A dominant-party presidency.', '一党独大之总统制。'), g('D', 'Slavery and ethnic exclusion unresolved.', '奴隶制与族群排斥未解决。')),
        CC(g('C', 'Offshore oil began (2006).', '近海石油开采（2006年）。'), OR, OR, OR, g('C', 'A junta that kept its promise of elections.', '兑现选举承诺之军政府。'), OR),
        CC(OR, OR, OR, OR, g('B', 'The first freely elected president.', '首位自由选举之总统。'), g('B', 'Refugees returned; slavery criminalised.', '难民返回；奴隶制入刑。')),
        CC(g('D', 'Aid suspended after the coup.', '政变后援助中止。'), OR, OR, OR, JUN, OR),
        CC(g('C', 'Mining and gas; poverty persisted.', '采矿与天然气；贫困犹存。'), g('C', 'Held the jihadists off its territory.', '使圣战分子不入其境。'), OR, OR,
           g('C', 'Stable, army-backed presidency.', '军方支持之稳定总统制。'), g('D', 'Slavery descendants still excluded.', '奴隶后裔仍遭排斥。'))],
  SEN: [CC(OR, OR, g('B', 'Négritude and Senghor\'s cultural policy.', '黑人性运动与桑戈尔之文化政策。'), OR, g('C', 'Two-headed executive ending in crisis.', '双头行政以危机告终。'), OR),
        CC(g('C', 'Groundnut economy in long decline.', '花生经济长期衰退。'), OR, g('B', 'Dakar\'s Festival of Negro Arts (1966).', '达喀尔世界黑人艺术节（1966年）。'), OR,
           g('B', 'Stable rule without coups.', '无政变之稳定统治。'), OR),
        CC(g('D', 'Adjustment and the CFA devaluation.', '结构调整与非洲法郎贬值。'), OR, OR, OR, g('B', 'Multiparty rule and a peaceful handover.', '多党统治与和平交权。'),
           g('C', 'Casamance war and the 1989 expulsions.', '卡萨芒斯战争与1989年驱逐事件。')),
        CC(g('C', 'Growth with large public works.', '伴随大型工程之增长。'), OR, OR, OR, g('B', 'Democratic alternation consolidated.', '民主轮替得以巩固。'), OR),
        CC(g('B', 'Steady growth; oil and gas from 2024.', '稳定增长；2024年起产油气。'), OR, OR, OR, g('B', 'Courts blocked the postponed election.', '法院阻止推迟选举。'), OR)],
  GMR: [CC(g('D', 'A groundnut economy dependent on aid.', '依赖援助之花生经济。'), g('D', 'No army of its own.', '无自有军队。'), OR, OR, g('C', 'Orderly parliamentary rule.', '有序之议会统治。'), OR)],
  GMB: [CC(g('C', 'Groundnuts, re-export trade and tourism.', '花生、转口贸易与旅游。'), g('D', 'Rescued by Senegal in 1981.', '1981年赖塞内加尔解围。'), OR, OR,
           g('B', 'Multiparty rule for 24 years.', '二十四年多党统治。'), OR),
        CC(g('D', 'Aid cut after the coup.', '政变后援助被削减。'), OR, OR, OR, JUN, OR),
        CC(OR, OR, OR, OR, g('D', 'Personal rule with disappearances.', '伴随失踪事件之个人统治。'), g('D', 'Torture and witch-hunts.', '酷刑与猎巫。')),
        CC(OR, OR, OR, OR, g('C', 'Restored freedoms, slow reform.', '自由恢复，改革迟缓。'), OR)],
  GNB: [CC(g('D', 'A war-ruined economy.', '战争摧毁之经济。'), g('B', 'Won its war of independence.', '赢得独立战争。'), OR, OR, g('C', 'A party-state built on the liberated zones.', '建于解放区之党国。'), OR),
        CC(g('D', 'Collapse and shortages.', '崩溃与短缺。'), OR, OR, OR, JUN, OR),
        CC(g('D', 'Debt and adjustment.', '债务与结构调整。'), OR, OR, OR, g('D', 'Purges and executions (1986).', '清洗与处决（1986年）。'), OR),
        CC(g('D', 'War destroyed Bissau (1998).', '战争摧毁比绍（1998年）。'), g('D', 'The army split in civil war.', '军队于内战中分裂。'), OR, OR, g('D', 'Civil war ended the regime.', '内战终结政权。'),
           g('D', 'Displacement of most of Bissau.', '比绍大部分居民流离失所。')),
        CC(g('D', 'Ruined economy.', '经济残破。'), OR, OR, OR, JUN, OR),
        CC(g('D', 'Unpaid wages and arrears.', '欠薪与拖欠。'), OR, OR, OR, g('D', 'Erratic rule ended by a coup.', '反复无常之统治以政变告终。'), OR),
        CC(g('D', 'Dependent on donors.', '依赖捐助。'), OR, OR, OR, g('D', 'A fragile transition.', '脆弱之过渡。'), OR),
        CC(g('D', 'Narco-trafficking economy.', '毒品贩运经济。'), g('D', 'Factions killed the president.', '派系杀害总统。'), OR, OR, g('D', 'Assassinations and mutiny.', '暗杀与兵变。'), OR),
        CC(g('D', 'Aid suspended.', '援助中止。'), OR, OR, OR, g('D', 'A junta-backed transition.', '军方支持之过渡。'), OR),
        CC(g('C', 'Cashew exports and aid.', '腰果出口与援助。'), OR, OR, OR, g('D', 'Chronic deadlock and a dissolved assembly.', '长期僵局与解散议会。'), OR),
        CC(g('D', 'Sanctions and frozen aid.', '制裁与冻结援助。'), OR, OR, OR, JUN, OR)],
  CPV: [CC(g('C', 'Aid and remittances amid drought.', '旱灾中赖援助与侨汇。'), OR, OR, OR, g('B', 'Efficient one-party administration.', '高效之一党治理。'), g('B', 'Famine ended; schools spread.', '饥荒终结；学校普及。')),
        CC(g('B', 'Tourism-led growth to middle income.', '旅游带动增长至中等收入。'), OR, g('B', 'Cesária Évora and the morna.', '塞萨莉亚·埃沃拉与莫尔纳音乐。'), OR,
           g('A', 'Among Africa\'s most stable democracies.', '非洲最稳定之民主国家之一。'), g('B', 'High literacy and life expectancy.', '识字率与预期寿命高。'))],
  GIN: [CC(g('D', 'Bauxite revenue, planned economy failing.', '铝土矿收入，计划经济失败。'), g('C', 'Repelled the raid of 1970.', '击退1970年突袭。'), g('B', 'National ballets and authenticité.', '国家芭蕾舞团与本土文化政策。'), OR,
           g('D', 'Terror of Camp Boiro.', '布瓦罗营之恐怖。'), g('D', 'Mass emigration and purges.', '大规模外逃与清洗。')),
        CC(g('C', 'Liberalisation after the socialist years.', '社会主义时期后之自由化。'), OR, OR, OR, JUN, OR),
        CC(g('C', 'Bauxite exports; corruption.', '铝土矿出口；腐败。'), g('D', 'Mutiny and border incursions.', '兵变与边境入侵。'), OR, OR, g('D', 'Ageing personal rule.', '日益老迈之个人统治。'),
           g('D', 'Repression of the strikes of 2007.', '镇压2007年罢工。')),
        CC(OR, OR, OR, OR, g('D', 'Erratic junta rule.', '反复无常之军政府统治。'), g('D', 'The stadium massacre (2009).', '体育场屠杀（2009年）。')),
        CC(g('C', 'Bauxite boom after Ebola.', '埃博拉后之铝土矿繁荣。'), OR, OR, OR, g('D', 'Third term by a new constitution.', '借新宪法谋第三任期。'), g('D', 'The Ebola epidemic.', '埃博拉疫情。')),
        CC(g('B', 'Simandou iron ore developed.', '开发西芒杜铁矿。'), OR, OR, OR, JUN, OR),
        CC(g('B', 'Simandou exports began.', '西芒杜铁矿开始出口。'), OR, OR, OR, g('D', 'An elected ex-junta leader.', '前军政府首脑当选。'), OR)]}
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
