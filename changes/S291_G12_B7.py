"""S291 — S3-G12-B7: the Maghreb 1050–1574 — the Almoravids (P00478), the Almohads (P00513), the Marinids (P00587), the Hafsids (P00578),
the Kingdom of Tlemcen (P00581) and the Wattasids (P00740); the Zenata emirates moved from B5 (S289 §4), the Banu Ghaniya in Ifriqiya, Ceuta,
the Hafsids of Béjaïa (R3), Debdou, the Hintata, Chefchaouen and Tetouan tested (S284 C045, C049, C053, C056, C060); the Idrisid sharifs of Fez
(1465–1472), found in the batch, tested. Standards v1.59.
Every ruler row checked against English Wikipedia (the dynasty articles and their lists, read in the built-in browser through the API,
2026-11-24) and against Bosworth, *The New Islamic Dynasties* nos 5 and 14–19 (erenow, built-in browser). The added houses have no list in
Bosworth except the Hafsids of Béjaïa: their rows rest on enwiki and the independent extracts named in the sources (§10), probable at most.
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, five added polities, relations, administrations (W10:
Marinid Tlemcen 1337–1348 and 1352–1359; Ottoman Tunis 1569–1573; Portuguese North Africa; the Spanish presidios), crosswalk (Cliopatria
v0.21, cloned 2026-11-24) and ratings (rubric v2.1). No flag is attested (§7c strict).
PROPOSED 2026-11-24 (S291). Report notes/sessions/2026-11-24-S291-G12-B7.md. Template: changes/S290_G12_B6.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Marinids' start: 'a' kept at 1244 (Abu Yahya's emirate and Meknes; the Banu Marin chiefs of 1215–1244 recorded non_polity, the C037
     reading of tribal leadership) | 'b' from 1215 (Abd al-Haqq I; enwiki's "Emirs of Taza", Bosworth from 1217).
  D2 The Hafsids of Béjaïa (C056, R3 a): 'a' the branch of 1285–1309 added (its own line for 24 years, an emir who did not claim Tunis after
     1285); the later divisions are claimants' years or short appanages inside P00578 | 'b' no polity: the branch years a phase of P00578.
  D3 The Idrisid sharifs of Fez (1465–1472): 'a' added (the proclaimed sultan held Fez for six years between the Marinids and the
     Wattasids) | 'b' recorded i3 (a city regime), the interval a gap.
  D4 The Wattasids' end: 'a' 1549 (the Saadian capture of Fez); Abu Hassun's Ottoman-backed return of 1554 (eight months) recorded i3 |
     'b' a second span in 1554.
  D5 The Taifa of Ceuta (C049): 'a' added, c. 1061–1084 (Saqut al-Barghawati and his son, coins from 1071) | 'b' recorded i1 (a Hammudid
     governorship that kept its overlord's forms).
  D6 The Azafids of Ceuta (C049): 'a' added, 1257–1306 (the city-state to the Nasrid capture; the governorship of 1311–1327 recorded i1) |
     'b' recorded defer (two dated rulers only).
  D7 The Maghrawa of Fez (C045): 'a' added from c. 1010 (the end of Cordoban control in the Fitna); the governorship of 988–1010 recorded i1
     (the Zirid reading of S290 D1 a) | 'b' from 988 (Ziri ibn Atiyya's appointment).
  D8 The Banu Ghaniya in Ifriqiya (C053): 'a' recorded i3 (a war of reconquest whose hold moved with the campaigns) | 'b' added as a polity
     1184–c. 1236.
  D9 Debdou, Chefchaouen and Tetouan (C060): 'a' recorded i1 (hereditary governors who kept the sultan of Fez in the khutba; the
     hereditary-governor close item) | 'b' Debdou (1430–1563) and Chefchaouen (1471–1561) added.
Run from the repo root:  python changes/S291_G12_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S291')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
ALM, ALH, MAR, HAF, TLE, WAT = 'P00478', 'P00513', 'P00587', 'P00578', 'P00581', 'P00740'
SAA, OTT, CAS, POR, GRA, BGH, NEK, HAM, ZIR, ARA, SIC = 'P00766', 'P00621', 'P00579', 'P00528', 'P00580', 'P01421', 'P00302', 'P00455', 'P00477', 'P00539', 'P00521'
TAG = ('S3-G12-B7 (S291): ', 'S3-G12-B7（S291）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI = 'circa'
EM, CA, SU, MH, WZ, RG, HJ = 'title.emir', 'title.caliph', 'title.sultan', 'title.mahdi', 'title.wazir', 'title.regent', 'title.hajib'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    AM=('enwiki_maghreb_dynasties_g12b7', 'English Wikipedia, "Almoravid dynasty", "Yusuf ibn Tashfin", "Almohad Caliphate", "Marinid dynasty", '
        '"Hafsid dynasty", "Zayyanid dynasty", "Kingdom of Tlemcen", "Wattasid dynasty", "Ali Abu Hassun" (read through the API in the built-in '
        'browser, S291)', 'https://en.wikipedia.org/wiki/Marinid_dynasty',
        'Lists: Almoravids (Yahya ibn Umar d. 1055/56, Abu Bakr ibn Umar d. 1087, Yusuf ibn Tashfin 1061–1106, Ali 1106–1143, Tashfin 1143–1145, '
        'Ibrahim 1145, Ishaq 1145–1147); Almohads (Ibn Tumart 1121–1130 … Abu Dabbus 1266–1269); Marinids (emirs of Taza 1215–1244, of Fez '
        '1244–1269, sultans 1269–1465; Abu al-Hasan 1331–1351, Abu Inan 1348–1358 …); the Wattasid viziers 1420–1459 and sultans 1472–1554; the '
        'Hafsid table (Abu Zakariya 1229–1249 … Ibn Abi Umara 1283–1284 … Ahmad III 1543–1569, Muhammad VI 1573–1574); the Zayyanid table after '
        'Stewart, African States and Rulers (1236 … al-Hasan 1550–1557); Abd al-Haqq II killed in the Fez revolt of 1465, Muhammad ibn Ali '
        'Amrani-Joutey proclaimed sultan, overthrown 1471/72; Abu Hassun regent 1545–1547 and 1549, sultan of Fez with Ottoman help 1554, killed '
        'at Tadla (September 1554). Infobox years: Almoravids 1050s–1147, Almohads 1121–1269, Marinids 1244–1465, Hafsids 1229–1574, Tlemcen '
        '1235–1556, Wattasids 1472–1554.'),
    BM=('bosworth_nid_maghreb', 'C. E. Bosworth, The New Islamic Dynasties (Edinburgh 1996), nos 5 and 14–19: the Taifas (the Hammudids of '
        'Ceuta), the Almoravids, the Almohads, the Marinids, the Abd al-Wadids, the Hafsids and the Wattasids (erenow.org, read in the built-in '
        'browser, S291)', 'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/17.php',
        'Independent lists: Almoravids 1062–1147 (Yusuf 1061, Ibrahim b. Abi Bakr in Sijilmasa 1070–1075, Ali 1107, Tashfin 1142, Ibrahim 1146, '
        'Ishaq 1146–1147); Almohads 1130–1269 (Yahya al-Mu\'tasim 1227–1235 with al-Ma\'mun 1227–1232 and al-Rashid from 1232 disputing Morocco); '
        'Marinids 1217–1465 (Abd al-Haqq II under the Wattasid regency, then nominal ruler under their control; Abd al-Rahman b. Abi Ifallusin ruler '
        'in Marrakesh 1374–1382); Abd al-Wadids 1236–1555 (first and second Marinid conquests 1337–1348 and 1352–1359; Muhammad VII a vassal of '
        'Ferdinand II after 1512; Spanish occupation 1543; Ahmad II an Ottoman vassal from 1544; conquest by Salah Re\'is 1555); Hafsids 1229–1574 '
        '(Yahya III in Bougie and Constantine from 1285; Marinid occupations 1348 and 1357; al-Hasan a vassal of Charles V 1535; Turkish conquests '
        '1534, 1569, 1574); Wattasids 1428–1549 (rule of the Idrisid shorfa in Fez 1465–1471; Saadians 1549; Ali\'s temporary occupation of Fez '
        '1554); the Hammudids of Ceuta, "by 1061 governors for the Hammudids and then independent rulers from the Barghawata".'),
    ZE=('enwiki_maghreb_houses_g12b7', 'English Wikipedia, "Maghrawa (tribe)", "Ziri ibn Atiyya", "Banu Ifran", "Sijilmasa", "Emirate of Nekor", '
        '"Taifa of Ceuta", "Ceuta", "Banu al-Azafi", "Banu Ghaniya", "Yahya ibn Ghaniya", "Hafsids of Béjaïa", "Principality of Debdou", "Hintata", '
        '"Chefchaouen", "Ali ibn Rashid al-Alami", "Ali al-Mandri", "Sayyida al Hurra"; Spanish Wikipedia "Taifa de Ceuta" (read through the API in '
        'the built-in browser, S291)', 'https://en.wikipedia.org/wiki/Hafsids_of_B%C3%A9ja%C3%AFa',
        'Maghrawa of Fez: Ziri 988–1001 (appointed amir of the Maghreb by al-Mansur, 987), al-Mu\'izz 1001–1026, Hamama 1026–1039 (Banu Ifran in '
        'Fez 1033–1038), Dunas 1039–1059, Futuh 1059–1062, Mu\'annasir 1062–1067, Tamim 1067–1069; Saqqut took Ceuta from the Hammudids shortly '
        'before 1061, conquered by the Almoravids 1078–79 (enwiki) or 1084 (Ceuta, eswiki); Azafids: Abu al-Qasim ruler 1256/57 (1249 in eswiki) '
        'to 1279, Abu Hatim Ahmad 1279–1305, Nasrid capture 1306, Yahya governor 1311 (independent 1315 in eswiki) to 1322/23, Abu al-Qasim '
        'Muhammad to 1327/28; Banu Ghaniya in the eastern Maghreb 1184–1237 (Ali to 1187/88, Yahya to 1235/36, driven from Ifriqiya 1226); '
        'Hafsids of Béjaïa: Abu Zakariya 1285–1301 (emir, not caliph), Khalid 1301–1311 (Tunis 1309), Abu Bakr 1311–1318, later periods 1352–1370, '
        '1436–1452, c. 1500–1510; Debdou 1430–1563 (an "autonomous hereditary viceroyalty"); the Hintata "kings of Marrakesh" to 1525; Ali ibn '
        'Rashid founded Chefchaouen 1471; al-Mandri at Tetouan from 1491, Sayyida al-Hurra governor 1515/1540–1542.'),
    ZX=('maghreb_houses_independent', 'Independent extracts on the Maghreb houses: Tonegawa collection, Coins of al-Andalus (CSIC, tonegawa.eea.csic.es: '
        'Saqqut al-Barghawati 453–470/1061–1077, al-Izz ibn Saqqut 470–471/1077–1078); Shedet (Fayoum University journal, ekb.eg) on the coinage of '
        'al-Hajib Saqut; historyatlas.com on the Maghrawa (al-Mu\'izz 1001–1026, Hamama 1026–1039, Dunas 1039); Britannica, "The Maghrib under the '
        'Almoravids and the Almohads" (search extracts, S291)', 'https://tonegawa.eea.csic.es/T-def/Sabta.html',
        'Secondary confirmation of the Ceuta and Fez houses and their dates; the Ceuta coin dates (464–468 AH) are contemporary records.'),
    CP=('maghreb_population_note_g12b7', 'Population literature for the medieval Maghreb: English Wikipedia "Demographics of Morocco" and '
        '"History of Tunisia" (search extracts and reading, S291)', 'https://en.wikipedia.org/wiki/Demographics_of_Morocco',
        'No census exists; modern estimates put medieval Morocco at roughly 3–5 million, Ifriqiya at 1–2 million and the central Maghreb at under '
        '1 million, with losses in the Black Death (1348–1349). Basis for the statement that these populations are rough estimates.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCA = ';'.join((W, AM, BM))
SRCH = ';'.join((W, ZE, BM))
SRCX = ';'.join((W, ZE, ZX))
POPS = ';'.join((W, CP))

# ------------------------------------------------------------------ vocabulary: places
for pid_, f_, cc in [
        ('place.tinmel', dict(en='Tinmel', zh='廷迈勒', note_en='Mountain village in the High Atlas, Ibn Tumart\'s base from 1124 and the Almohad holy city',
                              note_zh='上阿特拉斯山之村落，1124年起为伊本·图马特之根据地，穆瓦希德之圣城', modern_en='Tinmel', modern_zh='廷迈勒', lat='30.98', lon='-8.23'), 'MAR'),
        ('place.aghmat', dict(en='Aghmat', zh='阿格马特', note_en='Town at the foot of the High Atlas south of Marrakesh, the Almoravid seat from 1058 to the founding of Marrakesh',
                              note_zh='马拉喀什以南上阿特拉斯山麓之城镇，1058年起至营建马拉喀什为穆拉比特之驻地', modern_en='Aghmat', modern_zh='阿格马特', lat='31.42', lon='-7.8'), 'MAR'),
        ('place.ceuta', dict(en='Ceuta', zh='休达', note_en='Port on the African side of the Strait of Gibraltar (Sabta), seat of the Barghawata and Azafid lords',
                             note_zh='直布罗陀海峡非洲一侧之港口（萨卜塔），巴尔加瓦塔与阿扎菲家族领主之驻地', modern_en='Ceuta', modern_zh='休达', lat='35.89', lon='-5.32'), 'ESP'),
        ('place.meknes', dict(en='Meknes', zh='梅克内斯', note_en='City of northern Morocco, the first Marinid seat (1244–1248)',
                              note_zh='摩洛哥北部城市，马林王朝最早之驻地（1244—1248年）', modern_en='Meknes', modern_zh='梅克内斯', lat='33.9', lon='-5.55'), 'MAR')]:
    d.add_term('places', id=pid_, country=cc, source=W, **f_)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        r = short
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
WHOLE = ('the whole polity', '政权之全部')
MAND = ('a mandatory boundary (Ph2)', '强制分界（Ph2）')

# ------------------------------------------------------------------ 1. labels, spans, fields
EXP = {ALM: [('1050', '1147')], ALH: [('1121', '1269')], MAR: [('1244', '1465')], HAF: [('1229', '1569'), ('1573', '1574')],
       TLE: [('1235', '1337'), ('1348', '1352'), ('1359', '1556')], WAT: [('1472', '1554')]}
for p_, se in EXP.items():
    assert [(s['start'], s['end']) for s in d.spans(p_)] == se, (p_, d.spans(p_))

d.set_polity(ALM, source=SRCA, enwiki='Almoravid dynasty', wikidata='Q75613', present_day_codes='MAR;ESP;PRT;DZA;MRT;ESH;SEN;MLI;GIB')
d.set_span(ALM, 1, start_precision=CI, end_precision='', certainty=PR, source=SRCA,
           note_en=TAG[0] + 'The Almoravid emirate (al-Murabitun) of the Sanhaja. The Lamtuna chiefs Yahya and Abu Bakr ibn Umar, with the Maliki '
           'preacher Abdallah ibn Yasin as spiritual guide, made the movement a state in the western Sahara about 1050: they took Sijilmasa and '
           'Aoudaghost (1054–1055) and Aghmat (1058). Abu Bakr left the north to his cousin Yusuf ibn Tashfin (1061), who founded Marrakesh, took '
           'Fez, Tlemcen and Ceuta, won at Sagrajas (1086) and annexed the taifas of al-Andalus (1090–1094); the emirs took the title amir '
           'al-muslimin and recognised the Abbasid caliph (nominal, I1). The Almohad war that began with Ibn Tumart (1121) ended with the capture '
           'of Marrakesh and the death of Ishaq ibn Ali (1147); the Banu Ghaniya held the Balearics (P01421). Evidence tier A (I4 v1.24): first '
           'contemporary record 1058 (the Sijilmasa dinars), before the midpoint (1098). Start probable (the 1050s).',
           note_zh=TAG[1] + '桑哈贾部之穆拉比特埃米尔国。拉姆图纳部首领叶海亚与阿布·伯克尔·伊本·欧麦尔以马利基派宣教者阿卜杜拉·伊本·亚辛为精神导师，约1050年于西'
           '撒哈拉使运动成为国家：取西吉勒马萨与奥达戈斯特（1054—1055年）及阿格马特（1058年）。阿布·伯克尔以北方委其堂弟优素福·伊本·塔什芬（1061年），后者营建'
           '马拉喀什，取非斯、特莱姆森与休达，胜于萨格拉哈斯（1086年），并吞安达卢斯诸泰法（1090—1094年）；诸埃米尔称“穆斯林之长”，承认阿拔斯哈里发（名义，I1）。'
           '伊本·图马特（1121年）所启之穆瓦希德战争以攻取马拉喀什与伊斯哈格·伊本·阿里之死（1147年）告终；加尼亚家族据巴利阿里群岛（P01421）。证据等级A（I4 '
           'v1.24）：最早同时代记载为1058年（西吉勒马萨第纳尔），在中点（1098年）之前。起年为可能（1050年代）。')

d.set_polity(ALH, source=SRCA, enwiki='Almohad Caliphate', wikidata='Q199688', present_day_codes='MAR;ESP;PRT;DZA;TUN;LBY;GIB;ESH')
d.set_span(ALH, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Almohad caliphate (al-Muwahhidun) of the Masmuda. Ibn Tumart was proclaimed Mahdi among the Masmuda of the '
           'High Atlas (1121) and made Tinmel his base (1124); his successor Abd al-Mu\'min took the caliphal title, conquered Morocco from the '
           'Almoravids (Marrakesh 1147), al-Andalus and Ifriqiya (1159–1160) and founded the Mu\'minid line. Yusuf I, al-Mansur (Alarcos 1195) and '
           'al-Nasir ruled from the Atlantic to Tripolitania; after Las Navas de Tolosa (1212) the succession wars, the loss of al-Andalus, the '
           'Hafsid (1229) and Zayyanid (1235) secessions and al-Ma\'mun\'s repudiation of the Mahdist doctrine (1229–1230) left the caliphs Marrakesh '
           'and its region. Ends when the Marinids took Marrakesh and Abu Dabbus was killed (1269). Evidence tier A (I4 v1.24): first contemporary '
           'record in the 1130s (Ibn Tumart\'s works and Almohad coins), before the midpoint (1195).',
           note_zh=TAG[1] + '马斯穆达部之穆瓦希德哈里发国。伊本·图马特于上阿特拉斯之马斯穆达部中被拥为马赫迪（1121年），以廷迈勒为根据地（1124年）；继承者阿卜杜勒-'
           '穆敏称哈里发，自穆拉比特手中征服摩洛哥（1147年取马拉喀什）、安达卢斯与伊夫里基亚（1159—1160年），开创穆敏系。优素福一世、曼苏尔（1195年阿拉尔科斯）与'
           '纳西尔自大西洋统治至的黎波里塔尼亚；1212年拉斯纳瓦斯德托洛萨之后，继承之战、丧失安达卢斯、哈夫斯（1229年）与扎亚尼（1235年）之分立及马蒙废弃马赫迪教义'
           '（1229—1230年）使诸哈里发仅余马拉喀什及其周边。以马林王朝攻取马拉喀什、阿布·达布斯被杀（1269年）终。证据等级A（I4 v1.24）：最早同时代记载为1130年代'
           '（伊本·图马特之著作与穆瓦希德钱币），在中点（1195年）之前。')

d.set_polity(MAR, source=SRCA, enwiki='Marinid dynasty', wikidata='Q582861', present_day_codes='MAR;DZA;TUN;ESP;GIB;ESH')
d.set_span(MAR, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Marinid sultanate of Fez. The Banu Marin, Zenata nomads, raided and taxed the Almohad north from 1215; under Abu Yahya '
           'they took Meknes (1244) and Fez (1248), and the polity starts with that emirate (S291 D1 a: the earlier chiefs are a tribal leadership, '
           'recorded non_polity). Abu Yusuf took Marrakesh (1269) and Sijilmasa (1274) and fought in al-Andalus; Abu al-Hasan and Abu Inan conquered '
           'Tlemcen (1337, 1352) and twice Ifriqiya (1347, 1357) before defeat at Río Salado (1340) and Kairouan (1348). After 1358 the viziers made '
           'and unmade sultans; the Wattasid viziers held the government for the child Abd al-Haqq II (1420–1459, effective rulers), who massacred '
           'them (1459) and was killed in the Fez revolt of 1465, which ends the polity (the Idrisid sharifs, S291 D3 a). Evidence tier A (I4 v1.24): '
           'first contemporary record in the 1250s (Marinid dinars and the treaties with Aragon), before the midpoint (1354).',
           note_zh=TAG[1] + '非斯之马林苏丹国。泽纳塔游牧之马林部自1215年起劫掠并征税于穆瓦希德北部；阿布·叶海亚时取梅克内斯（1244年）与非斯（1248年），政权自此'
           '埃米尔国始（S291 D1 a：此前之首领为部落领导，记为非政权）。阿布·优素福取马拉喀什（1269年）与西吉勒马萨（1274年），并征战于安达卢斯；阿布·哈桑与阿布·'
           '伊南征服特莱姆森（1337、1352年）并两度征服伊夫里基亚（1347、1357年），然败于萨拉多河（1340年）与凯鲁万（1348年）。1358年后维齐尔废立苏丹；瓦塔斯维齐尔为幼主'
           '阿卜杜勒-哈克二世执政（1420—1459年，实际统治者），后者屠戮之（1459年），并于1465年非斯起义中被杀，政权以此终（伊德里斯谢里夫，S291 D3 a）。证据等级A'
           '（I4 v1.24）：最早同时代记载为1250年代（马林第纳尔与对阿拉贡之条约），在中点（1354年）之前。')

d.set_polity(HAF, source=SRCA, enwiki='Hafsid dynasty', wikidata='Q752662', present_day_codes='TUN;DZA;LBY')
d.set_span(HAF, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Hafsid sultanate of Tunis, a house of the Hintata (Masmuda) descended from Ibn Tumart\'s companion Abu Hafs Umar. '
           'Abu Zakariya, the Almohad governor of Ifriqiya, broke with Marrakesh (1229) and took Constantine, Béjaïa and Algiers; his son al-Mustansir '
           'took the caliphal title (1253) and withstood the crusade of Louis IX (1270). The house divided between Tunis and Béjaïa (1285–1309, S291 '
           'D2 a; the later claimants\' years are phases), lost Tunis to the Marinids twice (1347–1350, 1357) and recovered under Abu al-Abbas, Abu '
           'Faris and Uthman (1370–1488). Barbarossa held Tunis for under a year (1534–1535; not a gap); Charles V restored al-Hasan as a Spanish '
           'vassal (1535; tribute, garrison at La Goulette); the house kept its throne and administration (the Rus model, S30). Span ends when Uluj '
           'Ali took Tunis and Ahmad III fled to La Goulette (1569). Evidence tier A (I4 v1.24): first contemporary record 1230s (Hafsid coins and '
           'the treaties with Genoa, Pisa and Aragon), before the midpoint (1399).',
           note_zh=TAG[1] + '突尼斯之哈夫斯苏丹国，出自欣塔塔（马斯穆达）部、伊本·图马特之伙伴阿布·哈夫斯·欧麦尔之后裔。穆瓦希德之伊夫里基亚总督阿布·扎卡里亚'
           '与马拉喀什决裂（1229年），取君士坦丁、贝贾亚与阿尔及尔；其子穆斯坦绥尔称哈里发（1253年），抵御路易九世之十字军（1270年）。王室分立于突尼斯与贝贾亚'
           '（1285—1309年，S291 D2 a；其后诸争位者之年代为阶段），两度失突尼斯于马林王朝（1347—1350、1357年），于阿布·阿拔斯、阿布·法里斯与奥斯曼时复兴（1370—1488'
           '年）。巴巴罗萨据突尼斯不足一年（1534—1535年；不计为中断）；查理五世复立哈桑为西班牙附庸（1535年；纳贡，拉古莱特驻军）；王室保有王位与行政（罗斯模式，S30）。'
           '区间止于乌卢吉·阿里取突尼斯、艾哈迈德三世奔拉古莱特（1569年）。证据等级A（I4 v1.24）：最早同时代记载为1230年代（哈夫斯钱币及与热那亚、比萨与阿拉贡之'
           '条约），在中点（1399年）之前。')

d.set_polity(TLE, source=SRCA, enwiki='Kingdom of Tlemcen', wikidata='Q17030701', present_day_codes='DZA;MAR')
d.set_span(TLE, 1, start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Zayyanid (Abd al-Wadid) kingdom of Tlemcen, a Zenata house. Yaghmurasen ibn Zayyan, chief of the Abd al-Wad and '
           'Almohad governor of Tlemcen, made himself independent (1235; 633 AH, 1236 in the lists) and held off the Almohads, Hafsids and Marinids; '
           'his successors withstood the Marinid siege of 1299–1307. Ends when Abu al-Hasan took Tlemcen after a two-year siege and Abu Tashufin I '
           'was killed (1337).',
           note_zh=TAG[1] + '泽纳塔部之扎亚尼（阿卜杜勒-瓦德）特莱姆森王国。阿卜杜勒-瓦德部首领、穆瓦希德之特莱姆森总督雅格穆拉森·伊本·扎扬自立（1235年；回历633年，'
           '诸列表作1236年），抵御穆瓦希德、哈夫斯与马林；其继承者顶住马林1299—1307年之围城。以阿布·哈桑围城两年后取特莱姆森、阿布·塔舒芬一世被杀（1337年）终。')
d.set_span(TLE, 3, source=SRCA,
           note_en='After a gap (1352–1359: second Marinid conquest under Abu Inan), Abu Hammu II, nephew of Abu Sa\'id, restored the kingdom (1359; '
           '§3.3). He reigned to 1389 against the claims of his cousin Abu Zayyan, whom the Marinids and Hafsids put into Tlemcen four times (rival '
           'claimant\'s years, S284 R3 a). Hafsid suzerainty in the 15th century; Spanish vassalage after the fall of Oran (1512) and Aruj Barbarossa\'s '
           'months in Tlemcen (1517–1518); Ottoman vassalage from 1544. Annexed by the Ottomans of Algiers (1556; 1555 in Bosworth). Evidence tier A '
           '(I4 v1.24): first contemporary record 1236 onwards (Zayyanid coins and the Aragonese treaties), before the midpoint (1395).',
           note_zh='经中断（1352—1359年：阿布·伊南第二次马林征服）后，阿布·赛义德之侄阿布·哈姆二世复国（1359年；§3.3）。其在位至1389年，对抗其堂兄阿布·扎扬之争位，'
           '后者四度由马林与哈夫斯扶入特莱姆森（争位者之年代，S284 R3 a）。15世纪奉哈夫斯宗主权；奥兰陷落后（1512年）为西班牙附庸，阿鲁杰·巴巴罗萨据特莱姆森数月'
           '（1517—1518年）；1544年起为奥斯曼附庸。为阿尔及尔之奥斯曼人所并（1556年；博斯沃思作1555年）。证据等级A（I4 v1.24）：最早同时代记载为1236年以降（扎亚尼'
           '钱币与阿拉贡条约），在中点（1395年）之前。')

d.set_polity(WAT, source=SRCA, enwiki='Wattasid dynasty', wikidata='Q970799', present_day_codes='MAR')
d.set_span(WAT, 1, end='1549', start_precision='', end_precision='', certainty=C, source=SRCA,
           note_en=TAG[0] + 'The Wattasid sultanate of Fez. The Banu Wattas, Zenata kin of the Marinids and governors of the eastern Rif, held the '
           'Marinid government as viziers (1420–1459, in P00587); Muhammad al-Shaykh, a survivor of the massacre of 1459, took Fez from the Idrisid '
           'sharifs and the sultan\'s title (1472): R2 by the title rule (v1.10). The sultans held northern Morocco while the Portuguese took the '
           'Atlantic ports and the Saadians the south (Marrakesh 1524). Ends when Mohammed al-Shaykh the Saadian took Fez (January 1549; S291 D4 a). '
           'Abu Hassun\'s return to Fez with Ottoman troops (January–September 1554, killed at Tadla) is recorded i3. Evidence tier A (I4 v1.24): '
           'first contemporary record 1472 onwards (Wattasid coins and the Portuguese treaties), before the midpoint (1510).',
           note_zh=TAG[1] + '非斯之瓦塔斯苏丹国。马林王朝之泽纳塔族亲、东里夫总督瓦塔斯家族以维齐尔身份执掌马林政府（1420—1459年，见P00587）；1459年屠戮之幸存者'
           '穆罕默德·谢赫自伊德里斯谢里夫手中取非斯并称苏丹（1472年）：依称号规则适用R2（v1.10）。诸苏丹据摩洛哥北部，葡萄牙取大西洋诸港，萨阿德取南部（1524年'
           '马拉喀什）。以萨阿德之穆罕默德·谢赫取非斯（1549年1月；S291 D4 a）终。阿布·哈松率奥斯曼军重返非斯（1554年1—9月，战死于塔德拉）记为i3。证据等级A'
           '（I4 v1.24）：最早同时代记载为1472年以降（瓦塔斯钱币与葡萄牙条约），在中点（1510年）之前。')

# ------------------------------------------------------------------ 1b. added polities (D2, D3, D5, D6, D7 a)
MFZ = d.add_polity(
    fields=dict(name_en='Maghrawa emirate of Fez', name_zh='非斯马格拉瓦埃米尔国', region_id='reg.north_africa', present_day_codes='MAR;DZA',
                founder_en='al-Mu\'izz ibn Ziri ibn Atiyya', founder_zh='穆伊兹·伊本·齐里·伊本·阿蒂亚', evidence_tier='B', enwiki='Maghrawa (tribe)'),
    spans=[dict(start=1010, end=1069, start_precision=CI, end_precision=CI, certainty=PR, source=SRCX,
                note_en=TAG[0] + 'The emirate of the Maghrawa (Zenata) house of Atiyya at Fez (S291 D7 a). Ziri ibn Atiyya was appointed amir of the '
                'Maghreb by al-Mansur, the regent of Córdoba (987), took Fez and ruled for the caliphate, rebelled and was restored; his son al-Mu\'izz '
                'was confirmed by the Amirids (1002–1006). The polity starts when Cordoban control ended in the Fitna of al-Andalus (c. 1010): the '
                'house ruled Fez, the Moroccan north and, through kinsmen, Tlemcen with its own succession and wars; the governorship of 988–1010 is '
                'recorded i1 (the Zirid reading, S290 D1 a; the hereditary-governor close item). Hamama lost Fez to the Banu Ifran of Salé (1033–1038) '
                'but kept the eastern lands and retook it (not a gap: territory held); his son Dunas and Dunas\'s sons and kinsmen ruled until the '
                'Almoravids took Fez (c. 1069; 1069–1070 or 1075 in other accounts). Evidence tier B (I4 v1.24): first contemporary record 1068 '
                '(al-Bakri), after the midpoint (1039). Dates probable.',
                note_zh=TAG[1] + '马格拉瓦（泽纳塔）部阿蒂亚家族于非斯之埃米尔国（S291 D7 a）。齐里·伊本·阿蒂亚受科尔多瓦摄政曼苏尔任命为马格里布埃米尔（987年），取'
                '非斯为哈里发国统治，后起事又复位；其子穆伊兹获阿米尔家族确认（1002—1006年）。政权始于安达卢斯内乱中科尔多瓦控制之终结（约1010年）：家族以自身继承与战争'
                '统治非斯、摩洛哥北部，并经族人统治特莱姆森；988—1010年之总督时期记为i1（齐里读法，S290 D1 a；世袭总督收尾事项）。哈马马失非斯于萨累之伊夫兰部（1033—1038'
                '年），然保有东部而复取之（非中断：仍据有领土）；其子杜纳斯及杜纳斯之诸子与族人统治至穆拉比特取非斯（约1069年；他说1069—1070或1075年）。证据等级B（I4 '
                'v1.24）：最早同时代记载为1068年（白克里），在中点（1039年）之后。年代为可能。')],
    phases=[P(1010, 1069, 'Al-Mu\'izz to Tamim', '穆伊兹至塔米姆',
              'From the end of Cordoban control in the Fitna (c. 1010): al-Mu\'izz, Hamama and the Banu Ifran war, Dunas\'s long reign and the building of '
              'Fez, his sons\' quarrels, until the Almoravid conquest (c. 1069).', '自内乱中科尔多瓦控制之终结（约1010年）起：穆伊兹，哈马马与伊夫兰部之战，杜纳斯之长期'
              '统治与非斯之营建，其诸子之争，至穆拉比特征服（约1069年）止。')],
    ratings={}, source=SRCX, reason_en='D7 a (S291): S284 C045 tested; the Maghrawa house at Fez with its own succession and wars after Cordoban control ended')

CEU = d.add_polity(
    fields=dict(name_en='Taifa of Ceuta', name_zh='休达泰法', region_id='reg.north_africa', present_day_codes='ESP;MAR',
                founder_en='Saqut al-Barghawati', founder_zh='萨古特·巴尔加瓦提', evidence_tier='A', enwiki='Taifa of Ceuta', wikidata='Q5947557'),
    spans=[dict(start=1061, end=1084, start_precision=CI, end_precision='', certainty=DI, source=SRCX,
                note_en=TAG[0] + 'The taifa of Ceuta and Tangier under Saqut al-Barghawati (S291 D5 a). Saqut, a freedman of the Barghawata tribe, '
                'governed Ceuta for the Hammudids of Málaga and took power for himself shortly before 1061 (Bosworth: "independent rulers from the '
                'Barghawata"); he struck his own dirhams at Ceuta (464–468 AH, 1071–1076), took the title al-Mansur and fielded a large cavalry army. '
                'He fell fighting the Almoravids at Tangier (1078/79); his son al-Izz held Ceuta until Yusuf ibn Tashfin took it (1084; 1078 in the coin '
                'catalogue). Evidence tier A (I4 v1.24): first contemporary record 1071/72 (dirhams of 464 AH), before the midpoint (1072). End disputed.',
                note_zh=TAG[1] + '萨古特·巴尔加瓦提治下之休达与丹吉尔泰法（S291 D5 a）。巴尔加瓦塔部释奴萨古特为马拉加之哈穆德家族治理休达，于1061年前不久自立'
                '（博斯沃思：“巴尔加瓦塔部之独立统治者”）；其于休达自铸迪尔汗（回历464—468年，1071—1076年），号“曼苏尔”，拥大批骑兵。其于丹吉尔与穆拉比特作战阵亡'
                '（1078/79年）；其子伊兹守休达至优素福·伊本·塔什芬取之（1084年；钱币目录作1078年）。证据等级A（I4 v1.24）：最早同时代记载为1071/72年（回历464年之迪尔汗），'
                '在中点（1072年）之前。终年有争议。')],
    phases=[P(1061, 1084, 'Saqut and al-Izz', '萨古特与伊兹',
              'From Saqut\'s rule in his own name (c. 1061): Ceuta and Tangier, the coinage and the war with the Almoravids, al-Izz\'s defence of Ceuta, '
              'until the Almoravid conquest (1084).', '自萨古特以己名统治（约1061年）起：休达与丹吉尔，钱币与对穆拉比特之战，伊兹守休达，至穆拉比特征服（1084年）止。')],
    ratings={}, source=SRCX, reason_en='D5 a (S291): S284 C049 tested; a Barghawata lord of Ceuta with his own coinage, army and succession')

AZA = d.add_polity(
    fields=dict(name_en='Azafid emirate of Ceuta', name_zh='休达阿扎菲埃米尔国', region_id='reg.north_africa', present_day_codes='ESP',
                founder_en='Abu al-Qasim al-Azafi', founder_zh='阿布·卡西姆·阿扎菲', evidence_tier='B', enwiki='Banu al-Azafi', wikidata='Q75857375'),
    spans=[dict(start=1257, end=1306, start_precision=CI, end_precision='', certainty=PR, source=SRCX,
                note_en=TAG[0] + 'The city-state of Ceuta under the Banu al-Azafi, a family of scholars (S291 D6 a). After the people of Ceuta expelled '
                'the Hafsid governor (1249), the faqih Abu al-Qasim al-Azafi expelled the governor of the Almohad caliph al-Murtada and ruled the city '
                '(1256/57; 1249 in the Spanish account), with its fleet and the Strait trade; his son Abu Hatim Ahmad succeeded (1279). The Azafids '
                'later acknowledged the Marinids as sovereign (nominal, I1), rebelled (1304) and lost the city when a Nasrid fleet took it (May 1306). '
                'The Marinids made Yahya al-Azafi governor (1311) and the family held Ceuta to 1327/28: recorded i1. Evidence tier B (I4 v1.24): no '
                'contemporary record of the house found before the midpoint (1281); the chronicles. Dates probable.',
                note_zh=TAG[1] + '学者家族阿扎菲家族治下之休达城邦（S291 D6 a）。休达民众驱逐哈夫斯总督（1249年）后，法学家阿布·卡西姆·阿扎菲逐穆瓦希德哈里发'
                '穆尔塔达之总督而治城（1256/57年；西班牙文记载作1249年），掌舰队与海峡贸易；其子阿布·哈提姆·艾哈迈德继之（1279年）。阿扎菲家族后承认马林为宗主（名义，'
                'I1），1304年起事，1306年5月纳斯尔舰队取城而失之。马林以叶海亚·阿扎菲为总督（1311年），家族据休达至1327/28年：记为i1。证据等级B（I4 v1.24）：中点'
                '（1281年）之前未见本家族之同时代记载；史料为编年史。年代为可能。')],
    phases=[P(1257, 1306, 'Abu al-Qasim and Abu Hatim', '阿布·卡西姆与阿布·哈提姆',
              'From Abu al-Qasim al-Azafi\'s rule (1256/57): the Strait trade and fleet, the Marinid sieges and acknowledgement, the rising of 1304, until '
              'the Nasrid capture (1306).', '自阿布·卡西姆·阿扎菲执政（1256/57年）起：海峡贸易与舰队，马林之围城与承认其宗主权，1304年起事，至纳斯尔攻取（1306年）止。')],
    ratings={}, source=SRCX, reason_en='D6 a (S291): S284 C049 tested; an urban house ruling Ceuta for two generations with its own fleet and wars')

BEJ = d.add_polity(
    fields=dict(name_en='Hafsid emirate of Béjaïa', name_zh='贝贾亚哈夫斯埃米尔国', region_id='reg.north_africa', present_day_codes='DZA',
                founder_en='Abu Zakariya Yahya ibn Ibrahim', founder_zh='阿布·扎卡里亚·叶海亚·伊本·易卜拉欣', evidence_tier='B',
                enwiki='Hafsids of Béjaïa', wikidata='Q28499348'),
    spans=[dict(start=1285, end=1309, start_precision='', end_precision='', certainty=PR, source=SRCH,
                note_en=TAG[0] + 'The Hafsid branch at Béjaïa (S291 D2 a; S284 R3 a). Abu Zakariya, a son of Abu Ishaq Ibrahim I who escaped the usurper '
                'Ibn Abi Umara, was recognised at Béjaïa, Constantine, Algiers and Dellys (1285) while his uncle Abu Hafs Umar held Tunis. He styled '
                'himself emir, not caliph, and after one advance on Tunis (stopped by Tlemcen) ruled his part as a realm of its own, adding Biskra, '
                'Ouargla and the Aurès and fighting the Marinids at Algiers; his son Khalid succeeded (1301) and made a succession pact with Tunis. A '
                'branch with its own line for 24 years that did not pursue the whole is a polity under R3 a. Ends when Khalid took Tunis on Abu Asida\'s '
                'death (1309) and reunited the realm; the later breaks at Béjaïa and Constantine (Abu Bakr 1311–1318, the cousins of 1352–1370, Abu '
                'al-Hasan 1436–1452, the emirs of c. 1500–1510) are claimants\' years or appanages of P00578. Evidence tier B (I4 v1.24): first contemporary '
                'record 1307 (Ramon Llull\'s account), after the midpoint (1297).',
                note_zh=TAG[1] + '贝贾亚之哈夫斯支系（S291 D2 a；S284 R3 a）。阿布·伊斯哈格·易卜拉欣一世之子阿布·扎卡里亚逃脱篡位者伊本·阿比·欧马拉，于贝贾亚、君士坦丁、'
                '阿尔及尔与德利斯被承认（1285年），其叔阿布·哈夫斯·欧麦尔据突尼斯。其自称埃米尔而非哈里发，一度进兵突尼斯（为特莱姆森所阻）后即以所据为自身之国，增有比斯'
                '克拉、瓦尔格拉与奥雷斯，并于阿尔及尔与马林作战；其子哈立德继之（1301年），与突尼斯订继承之约。一支系以自身世系统治二十四年而不争全国，依R3 a为政权。'
                '以哈立德于阿布·阿西达卒后取突尼斯（1309年）、重归统一终；其后贝贾亚与君士坦丁之分立（阿布·伯克尔1311—1318年，1352—1370年之诸堂兄弟，阿布·哈桑1436—1452年，'
                '约1500—1510年之诸埃米尔）为P00578之争位者年代或封地。证据等级B（I4 v1.24）：最早同时代记载为1307年（拉蒙·柳利之记述），在中点（1297年）之后。')],
    phases=[P(1285, 1309, 'Abu Zakariya and Khalid', '阿布·扎卡里亚与哈立德',
              'From Abu Zakariya\'s recognition at Béjaïa (1285): the realm of Béjaïa, Constantine and Algiers, the wars with Tlemcen and the Marinids, '
              'Khalid\'s pact with Tunis, until he took Tunis (1309).', '自阿布·扎卡里亚于贝贾亚被承认（1285年）起：贝贾亚、君士坦丁与阿尔及尔之国，与特莱姆森及马林之战，'
              '哈立德与突尼斯之约，至其取突尼斯（1309年）止。')],
    ratings={}, source=SRCH, reason_en='D2 a (S291): S284 C056 tested under R3 a; a branch ruling its part with its own line for 24 years')

SHF = d.add_polity(
    fields=dict(name_en='Idrisid sharifate of Fez', name_zh='非斯伊德里斯谢里夫政权', region_id='reg.north_africa', present_day_codes='MAR',
                founder_en='Muhammad ibn Ali al-Juti', founder_zh='穆罕默德·伊本·阿里·朱提', evidence_tier='B'),
    spans=[dict(start=1465, end=1472, start_precision='', end_precision='', certainty=PR, source=SRCA,
                note_en=TAG[0] + 'The rule of the Idrisid sharifs at Fez (S291 D3 a; no enwiki article). When the people of Fez rose against Abd '
                'al-Haqq II and his Jewish vizier Harun and killed the sultan (May 1465), they proclaimed the naqib of the sharifs, Muhammad ibn Ali '
                'al-Juti (Amrani-Joutey), as sultan; he governed Fez and its region for six years with the sharifian notables against the Wattasid '
                'Muhammad al-Shaykh, who held Asilah and the north. Bosworth lists "the rule of the Idrisid shorfa in Fez, 1465–71" between the Marinids '
                'and the Wattasids. Ends when Muhammad al-Shaykh took Fez and the sharif fled (1471/72). Evidence tier B (I4 v1.24): no contemporary '
                'record found; the Fez chronicles through the article and Bosworth.',
                note_zh=TAG[1] + '非斯伊德里斯谢里夫之统治（S291 D3 a；英文维基无条目）。非斯民众起而反抗阿卜杜勒-哈克二世及其犹太维齐尔哈伦并杀苏丹（1465年5月），'
                '拥谢里夫首领穆罕默德·伊本·阿里·朱提（阿姆拉尼-朱提）为苏丹；其与谢里夫显贵统治非斯及其周边六年，对抗据有阿西拉与北部之瓦塔斯家族穆罕默德·谢赫。'
                '博斯沃思于马林与瓦塔斯之间列“1465—71年伊德里斯谢里夫统治非斯”。以穆罕默德·谢赫取非斯、谢里夫出奔（1471/72年）终。证据等级B（I4 v1.24）：未见同时代'
                '记载；经条目与博斯沃思转引之非斯编年史。')],
    phases=[P(1465, 1472, 'Muhammad ibn Ali al-Juti', '穆罕默德·伊本·阿里·朱提',
              'From the Fez revolt and the proclamation of the naqib of the sharifs (1465): the sharifian government of Fez and the war with the Wattasids, '
              'until Muhammad al-Shaykh took the city (1472).', '自非斯起义与谢里夫首领之拥立（1465年）起：非斯之谢里夫政府及与瓦塔斯之战，至穆罕默德·谢赫取城（1472年）止。',
              short=WHOLE)],
    ratings={}, source=SRCA, reason_en='D3 a (S291): found in the batch; a proclaimed sultan holding Fez for six years between two dynasties')
NEW = (MFZ, CEU, AZA, BEJ, SHF)
OLD = (ALM, ALH, MAR, HAF, TLE, WAT)
ALL = OLD + NEW
SRC = {ALM: SRCA, ALH: SRCA, MAR: SRCA, HAF: SRCA, TLE: SRCA, WAT: SRCA, MFZ: SRCX, CEU: SRCX, AZA: SRCX, BEJ: SRCH, SHF: SRCA}

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PHS = {}
PHS[ALM] = d.rephase(ALM, [
    P(1050, 1061, 'The Saharan movement', '撒哈拉之运动',
      'From the Lamtuna leadership under Abdallah ibn Yasin (c. 1050): Sijilmasa and Aoudaghost (1054–1055), Aghmat (1058), the Barghawata war, until '
      'Abu Bakr left the north to Yusuf ibn Tashfin (1061).', '自阿卜杜拉·伊本·亚辛指导下之拉姆图纳部领导（约1050年）起：西吉勒马萨与奥达戈斯特（1054—1055年），阿格马特'
      '（1058年），对巴尔加瓦塔之战，至阿布·伯克尔以北方委于优素福·伊本·塔什芬（1061年）止。'),
    P(1061, 1086, 'Yusuf ibn Tashfin in the Maghreb', '优素福·伊本·塔什芬据马格里布',
      'From Yusuf ibn Tashfin\'s command in the north (1061): Marrakesh, Fez (c. 1069), Tlemcen and the central Maghreb to Algiers, Ceuta (1084), until '
      'the crossing to al-Andalus and Sagrajas (1086).', '自优素福·伊本·塔什芬统领北方（1061年）起：马拉喀什，非斯（约1069年），特莱姆森与中马格里布至阿尔及尔，休达'
      '（1084年），至渡海入安达卢斯与萨格拉哈斯之战（1086年）止。'),
    P(1086, 1106, 'Yusuf in al-Andalus', '优素福据安达卢斯',
      'From the Battle of Sagrajas (1086; Ph3: a gain of more than a third of the population): the annexation of the taifas (1090–1094) and Valencia '
      '(1102), until Yusuf\'s death (1106).', '自萨格拉哈斯之战（1086年；Ph3：人口增加三分之一以上）起：并吞诸泰法（1090—1094年）与瓦伦西亚（1102年），至优素福卒（1106年）止。'),
    P(1106, 1147, 'Ali ibn Yusuf to Ishaq', '阿里·伊本·优素福至伊斯哈格',
      'From Ali ibn Yusuf\'s accession (1106): Uclés (1108) and Zaragoza lost (1118), the Almohad rising (1121), the revolts in al-Andalus (1144), '
      'until the fall of Marrakesh (1147).', '自阿里·伊本·优素福即位（1106年）起：乌克莱斯之战（1108年）与失萨拉戈萨（1118年），穆瓦希德起事（1121年），安达卢斯之叛'
      '（1144年），至马拉喀什陷落（1147年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[ALH] = d.rephase(ALH, [
    P(1121, 1147, 'Ibn Tumart and the war with the Almoravids', '伊本·图马特与对穆拉比特之战',
      'From Ibn Tumart\'s proclamation as Mahdi (1121): Tinmel (1124), the defeat at al-Buhayra (1130), Abd al-Mu\'min\'s campaigns in the Atlas and '
      'the north, until the capture of Marrakesh (1147).', '自伊本·图马特被拥为马赫迪（1121年）起：廷迈勒（1124年），布海拉之败（1130年），阿卜杜勒-穆敏于阿特拉斯与北方之'
      '征战，至攻取马拉喀什（1147年）止。'),
    P(1147, 1163, 'Abd al-Mu\'min\'s caliphate', '阿卜杜勒-穆敏之哈里发国',
      'From the capture of Marrakesh (1147; Ph3: a gain of more than a third of the territory and a new capital): al-Andalus, the Hammadids (1152), '
      'Ifriqiya and Mahdia (1159–1160), until Abd al-Mu\'min\'s death (1163).', '自攻取马拉喀什（1147年；Ph3：领土增加三分之一以上并迁新都）起：安达卢斯，哈马德王朝'
      '（1152年），伊夫里基亚与马赫迪耶（1159—1160年），至阿卜杜勒-穆敏卒（1163年）止。'),
    P(1163, 1213, 'Yusuf I, al-Mansur and al-Nasir', '优素福一世、曼苏尔与纳西尔',
      'From Abu Ya\'qub Yusuf\'s accession (1163): Seville the Andalusian capital, the Banu Ghaniya war (from 1184), Alarcos (1195), Majorca (1203), '
      'Las Navas de Tolosa (1212), until al-Nasir\'s death (1213).', '自阿布·叶尔孤白·优素福即位（1163年）起：塞维利亚为安达卢斯之都，对加尼亚家族之战（1184年起），'
      '阿拉尔科斯（1195年），马略卡（1203年），拉斯纳瓦斯德托洛萨（1212年），至纳西尔卒（1213年）止。'),
    P(1213, 1229, 'Al-Mustansir to al-Mu\'tasim', '穆斯坦绥尔至穆阿台绥姆',
      'From Yusuf II\'s accession as a boy (1213): the Marinid raids (from 1215), the succession wars of 1224–1229 and the loss of al-Andalus, until '
      'the Hafsid secession (1229).', '自优素福二世幼年即位（1213年）起：马林部之劫掠（1215年起），1224—1229年之继承战争与丧失安达卢斯，至哈夫斯分立（1229年）止。'),
    P(1229, 1248, 'Al-Ma\'mun and his sons', '马蒙及其诸子',
      'From the Hafsid secession and al-Ma\'mun\'s repudiation of the Mahdist doctrine (1229–1230): the rival caliphs, the Zayyanid secession (1235), '
      'al-Rashid and al-Sa\'id, until al-Sa\'id\'s death before Tlemcen (1248).', '自哈夫斯分立与马蒙废弃马赫迪教义（1229—1230年）起：对立之哈里发，扎亚尼分立'
      '（1235年），拉希德与赛义德，至赛义德死于特莱姆森城下（1248年）止。'),
    P(1248, 1269, 'Al-Murtada and Abu Dabbus', '穆尔塔达与阿布·达布斯',
      'From al-Murtada\'s accession (1248): the caliphate reduced to Marrakesh and the south, the Marinid advance, Abu Dabbus\'s seizure (1266), until '
      'the Marinid capture of Marrakesh (1269).', '自穆尔塔达即位（1248年）起：哈里发国退缩至马拉喀什与南部，马林之进逼，阿布·达布斯夺位（1266年），至马林攻取马拉喀什'
      '（1269年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[MAR] = d.rephase(MAR, [
    P(1244, 1269, 'Emirs of Fez', '非斯之埃米尔',
      'From Abu Yahya\'s emirate and the capture of Meknes (1244): Fez (1248), Abu Yusuf\'s wars with the Almohads and Tlemcen, until the capture of '
      'Marrakesh (1269).', '自阿布·叶海亚之埃米尔位与攻取梅克内斯（1244年）起：非斯（1248年），阿布·优素福与穆瓦希德及特莱姆森之战，至攻取马拉喀什（1269年）止。'),
    P(1269, 1307, 'Abu Yusuf and Abu Ya\'qub', '阿布·优素福与阿布·叶尔孤白',
      'From the capture of Marrakesh (1269; Ph3: a gain of more than a third of the territory): Sijilmasa (1274), the Spanish campaigns (Écija 1275), '
      'Fes el-Jdid, the siege of Tlemcen (1299–1307), until Abu Ya\'qub\'s murder (1307).', '自攻取马拉喀什（1269年；Ph3：领土增加三分之一以上）起：西吉勒马萨（1274年），'
      '西班牙之役（1275年埃西哈），新非斯，围特莱姆森（1299—1307年），至阿布·叶尔孤白遇刺（1307年）止。'),
    P(1307, 1331, 'Abu Thabit to Abu Sa\'id', '阿布·萨比特至阿布·赛义德',
      'From Abu Thabit\'s accession and the lifting of the siege of Tlemcen (1307): Ceuta retaken (1309), Abu Sa\'id\'s peace and madrasas, until his '
      'death (1331).', '自阿布·萨比特即位与解特莱姆森之围（1307年）起：收复休达（1309年），阿布·赛义德之和平与诸经学院，至其卒（1331年）止。'),
    P(1331, 1358, 'Abu al-Hasan and Abu Inan', '阿布·哈桑与阿布·伊南',
      'From Abu al-Hasan\'s accession (1331): Tlemcen (1337), Río Salado (1340), Tunis and Kairouan (1347–1348), Abu Inan\'s coup and second conquests '
      '(1352, 1357), until Abu Inan\'s murder (1358).', '自阿布·哈桑即位（1331年）起：特莱姆森（1337年），萨拉多河（1340年），突尼斯与凯鲁万（1347—1348年），阿布·伊南'
      '之政变与再度征服（1352、1357年），至阿布·伊南遇刺（1358年）止。'),
    P(1358, 1420, 'The viziers\' sultans', '维齐尔所立之苏丹',
      'From Abu Inan\'s death (1358): sultans raised and deposed by the viziers and the Nasrids, the division with Marrakesh (1374–1382), the Castilian '
      'sack of Tetouan (1399), the loss of Ceuta (1415), until Abu Sa\'id Uthman III\'s murder (1420).', '自阿布·伊南卒（1358年）起：维齐尔与纳斯尔所废立之苏丹，与马拉喀什之'
      '分立（1374—1382年），卡斯蒂利亚劫掠得土安（1399年），失休达（1415年），至阿布·赛义德·奥斯曼三世遇刺（1420年）止。'),
    P(1420, 1459, 'The Wattasid regency', '瓦塔斯摄政',
      'From the accession of the infant Abd al-Haqq II (1420; Ph2: the Wattasid viziers hold the government): the Portuguese at Tangier (1437) and '
      'Ksar es-Seghir (1458), until Abd al-Haqq\'s massacre of the Wattasids (1459).', '自婴儿阿卜杜勒-哈克二世即位（1420年；Ph2：瓦塔斯维齐尔执政）起：葡萄牙人于丹吉尔'
      '（1437年）与小堡（1458年），至阿卜杜勒-哈克屠戮瓦塔斯家族（1459年）止。'),
    P(1459, 1465, 'Abd al-Haqq II\'s personal rule', '阿卜杜勒-哈克二世亲政',
      'From the massacre of the Wattasids (1459; Ph2: the sultan rules in person): the Jewish vizier Harun, until the Fez revolt and the sultan\'s death '
      '(1465).', '自屠戮瓦塔斯家族（1459年；Ph2：苏丹亲政）起：犹太维齐尔哈伦，至非斯起义与苏丹之死（1465年）止。', short=MAND)],
    source=SRCA, reason='re-phased (§1a)')
PHS[HAF] = d.rephase(HAF, [
    P(1229, 1277, 'Abu Zakariya and al-Mustansir', '阿布·扎卡里亚与穆斯坦绥尔',
      'From Abu Zakariya\'s break with Marrakesh (1229): Constantine, Béjaïa and Algiers, Tlemcen\'s submission, al-Mustansir\'s caliphate (1253) and '
      'the crusade of 1270, until his death (1277).', '自阿布·扎卡里亚与马拉喀什决裂（1229年）起：君士坦丁、贝贾亚与阿尔及尔，特莱姆森之臣服，穆斯坦绥尔称哈里发（1253年）'
      '与1270年之十字军，至其卒（1277年）止。'),
    P(1277, 1318, 'The divided house', '分立之王室',
      'From al-Wathiq\'s accession (1277): Abu Ishaq\'s seizure (1279), the usurper Ibn Abi Umara (1283–1284), the Béjaïa branch (1285–1309), al-Lihyani '
      'in Tunis and Abu Bakr\'s claim from Constantine, until Abu Bakr entered Tunis (1318).', '自瓦西格即位（1277年）起：阿布·伊斯哈格夺位（1279年），篡位者伊本·阿比·'
      '欧马拉（1283—1284年），贝贾亚支系（1285—1309年），突尼斯之利哈亚尼与阿布·伯克尔自君士坦丁之争位，至阿布·伯克尔入突尼斯（1318年）止。'),
    P(1318, 1347, 'Abu Bakr II', '阿布·伯克尔二世',
      'From Abu Bakr II\'s entry into Tunis (1318): the wars with Tlemcen, the Marinid alliance and marriage, until his death and the Marinid conquest '
      '(1346–1347).', '自阿布·伯克尔二世入突尼斯（1318年）起：与特莱姆森之战，与马林之同盟及联姻，至其卒与马林征服（1346—1347年）止。'),
    P(1347, 1370, 'The Marinid occupations and Abu Ishaq II', '马林占领与阿布·伊斯哈格二世',
      'From the Marinid conquest of Tunis (1347; Ph3: a foreign occupation suspending the government): the Black Death, al-Fadl\'s restoration (1348–1350), '
      'Abu Ishaq II under the chamberlain Ibn Tafragin, Abu Inan\'s second occupation (1357), until Abu al-Abbas reunited the realm (1370).',
      '自马林征服突尼斯（1347年；Ph3：外国占领中止政府）起：黑死病，法德勒复国（1348—1350年），侍从长伊本·塔夫拉金辅政下之阿布·伊斯哈格二世，阿布·伊南再度占领'
      '（1357年），至阿布·阿拔斯统一全国（1370年）止。'),
    P(1370, 1488, 'Abu al-Abbas, Abu Faris and Uthman', '阿布·阿拔斯、阿布·法里斯与奥斯曼',
      'From Abu al-Abbas\'s entry into Tunis (1370): the Mahdia crusade (1390), Abu Faris\'s hegemony over Tlemcen and the west, Uthman\'s long reign, '
      'until his death (1488).', '自阿布·阿拔斯入突尼斯（1370年）起：马赫迪耶十字军（1390年），阿布·法里斯对特莱姆森与西部之霸权，奥斯曼之长期统治，至其卒（1488年）止。'),
    P(1488, 1535, 'The later sultans', '后期诸苏丹',
      'From Uthman\'s death (1488): the short reigns, Muhammad IV, the Spanish presidios (Béjaïa and Tripoli 1510), al-Hasan and Barbarossa\'s seizure of '
      'Tunis (1534), until Charles V\'s conquest (1535).', '自奥斯曼卒（1488年）起：短暂诸王，穆罕默德四世，西班牙要塞（1510年贝贾亚与的黎波里），哈桑与巴巴罗萨夺取突尼斯'
      '（1534年），至查理五世征服（1535年）止。'),
    P(1535, 1569, 'Under Spanish overlordship', '西班牙宗主权下',
      'From Charles V\'s conquest of Tunis and al-Hasan\'s restoration as a vassal (1535; Ph3: a new orientation): the garrison of La Goulette, Ahmad III, '
      'the Ottoman advance, until Uluj Ali took Tunis (1569).', '自查理五世征服突尼斯、复立哈桑为附庸（1535年；Ph3：新取向）起：拉古莱特驻军，艾哈迈德三世，奥斯曼进逼，'
      '至乌卢吉·阿里取突尼斯（1569年）止。'),
    P(1573, 1574, 'Muhammad VI', '穆罕默德六世',
      'From Don John of Austria\'s capture of Tunis and the installation of Muhammad VI (1573; Ph2: a span after a gap), until the Ottoman conquest '
      '(September 1574).', '自奥地利的唐·胡安攻取突尼斯、扶立穆罕默德六世（1573年；Ph2：中断后之区间）起，至奥斯曼征服（1574年9月）止。', short=MAND)],
    source=SRCA, reason='re-phased (§1a)')
PHS[TLE] = d.rephase(TLE, [
    P(1235, 1283, 'Yaghmurasen', '雅格穆拉森',
      'From Yaghmurasen\'s independence (1235): the wars with the Almohads, the Hafsids and the Marinids, al-Sa\'id\'s death before Tlemcen (1248), '
      'until his death (1283).', '自雅格穆拉森自立（1235年）起：与穆瓦希德、哈夫斯与马林之战，赛义德死于特莱姆森城下（1248年），至其卒（1283年）止。'),
    P(1283, 1337, 'Abu Sa\'id Uthman I to Abu Tashufin I', '阿布·赛义德·奥斯曼一世至阿布·塔舒芬一世',
      'From Abu Sa\'id Uthman I\'s accession (1283): the Marinid siege (1299–1307), Abu Hammu I and Abu Tashufin I\'s eastern wars, until the Marinid '
      'conquest (1337).', '自阿布·赛义德·奥斯曼一世即位（1283年）起：马林之围城（1299—1307年），阿布·哈姆一世与阿布·塔舒芬一世之东征，至马林征服（1337年）止。'),
    P(1348, 1352, 'Abu Sa\'id Uthman II and Abu Thabit', '阿布·赛义德·奥斯曼二世与阿布·萨比特',
      'From the restoration after Kairouan (1348; Ph2: a span after a gap): the two brothers\' joint rule, until Abu Inan\'s conquest (1352).',
      '自凯鲁万之战后复国（1348年；Ph2：中断后之区间）起：兄弟二人共治，至阿布·伊南征服（1352年）止。', short=MAND),
    P(1359, 1389, 'Abu Hammu II', '阿布·哈姆二世',
      'From Abu Hammu II\'s restoration (1359; Ph2: a span after a gap): his wars with the Marinids and the Hafsids, Abu Zayyan\'s rival reigns, '
      'Yahya Ibn Khaldun\'s chancery, until his death (1389).', '自阿布·哈姆二世复国（1359年；Ph2：中断后之区间）起：与马林及哈夫斯之战，阿布·扎扬之争位，叶海亚·伊本·'
      '赫勒敦之文书院，至其卒（1389年）止。'),
    P(1389, 1430, 'Abu Tashufin II to Abu Malik', '阿布·塔舒芬二世至阿布·马立克',
      'From Abu Tashufin II\'s accession (1389): Marinid tutelage, the short reigns and the civil war of 1427–1429, until Abu al-Abbas Ahmad\'s '
      'accession (1430).', '自阿布·塔舒芬二世即位（1389年）起：马林之监护，短暂诸王与1427—1429年之内战，至阿布·阿拔斯·艾哈迈德即位（1430年）止。'),
    P(1430, 1512, 'Abu al-Abbas Ahmad to Muhammad V', '阿布·阿拔斯·艾哈迈德至穆罕默德五世',
      'From Abu al-Abbas Ahmad\'s accession (1430): Hafsid suzerainty, the trade of Hunayn, the fall of Granada and the Spanish capture of Oran (1509), '
      'until the vassal treaty with Ferdinand (1512).', '自阿布·阿拔斯·艾哈迈德即位（1430年）起：奉哈夫斯宗主权，胡奈因之贸易，格拉纳达陷落与西班牙取奥兰（1509年），'
      '至与斐迪南订附庸之约（1512年）止。'),
    P(1512, 1556, 'Spanish and Ottoman overlordship', '西班牙与奥斯曼之宗主权',
      'From the vassal treaty with Ferdinand (1512; Ph3: a new orientation): Aruj Barbarossa\'s months in Tlemcen (1517–1518), the rival princes backed '
      'by Oran and Algiers, the Spanish expedition (1543), Ottoman vassalage (1544), until the Ottoman annexation (1556).', '自与斐迪南订附庸之约（1512年；'
      'Ph3：新取向）起：阿鲁杰·巴巴罗萨据特莱姆森数月（1517—1518年），奥兰与阿尔及尔各自扶持之诸王子，西班牙之远征（1543年），奥斯曼附庸（1544年），至奥斯曼兼并（1556年）止。')],
    source=SRCA, reason='re-phased (§1a)')
PHS[WAT] = d.rephase(WAT, [
    P(1472, 1504, 'Muhammad al-Shaykh', '穆罕默德·谢赫',
      'From Muhammad al-Shaykh\'s capture of Fez (1472): the treaty with Portugal over Asilah and Tangier, the Granadan refugees (1492), Melilla (1497), '
      'until his death (1504).', '自穆罕默德·谢赫取非斯（1472年）起：就阿西拉与丹吉尔与葡萄牙之约，格拉纳达之难民（1492年），梅利利亚（1497年），至其卒（1504年）止。'),
    P(1504, 1526, 'Muhammad al-Burtuqali', '穆罕默德·布尔图加利',
      'From al-Burtuqali\'s accession (1504): the sieges of Asilah and Tangier (1508–1515), the Portuguese ports, the Saadian rise in the Sous and '
      'Marrakesh (1524), until his death (1526).', '自布尔图加利即位（1504年）起：围阿西拉与丹吉尔（1508—1515年），葡萄牙诸港，萨阿德于苏斯与马拉喀什之兴起（1524年），'
      '至其卒（1526年）止。'),
    P(1526, 1549, 'Ahmad and the Saadian war', '艾哈迈德与对萨阿德之战',
      'From Ahmad\'s accession (1526): the wars with the Saadians (Bu Aqba 1536), the regency of Abu Hassun during Ahmad\'s captivity (1545–1547), '
      'until the Saadian capture of Fez (1549).', '自艾哈迈德即位（1526年）起：与萨阿德之战（1536年布阿克巴），艾哈迈德被俘期间阿布·哈松之摄政（1545—1547年），至萨阿德取非斯'
      '（1549年）止。')],
    source=SRCA, reason='re-phased (§1a)')
for p_ in NEW:
    PHS[p_] = [x['phase_id'] for x in sorted(d.phases(p_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def R(pid_, rid, name, zh, s, e, cert, lst, ind, x=('', ''), title=EM, alt=None, role='monarch', sp='', ep='', src=None):
    """rid None = add; e None = floruit row (end unknown). lst, ind, x: (en, zh) pairs for the enwiki list, the independent list, a remark."""
    global N_SET, N_ADD
    nen = f'enwiki: {lst[0]}; {ind[0]}' + (f'. {x[0]}' if x[0] else '')
    nzh = f'英文维基：{lst[1]}；{ind[1]}' + (f'。{x[1]}' if x[1] else '')
    if e is None:
        sp_, ep_, e_ = (sp or 'floruit'), (ep or 'unknown'), ''
    else:
        sp_, ep_, e_ = sp, ep, str(e)
    f = dict(start=str(s), end=e_, start_precision=sp_, end_precision=ep_, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh,
             alt_name_en=(alt or ('', ''))[0], alt_name_zh=(alt or ('', ''))[1])
    if rid:
        r_ = next(x_ for x_ in d.t['rulers'] if x_['ruler_id'] == rid)
        assert r_['polity_id'] == pid_, (rid, pid_)
        d.set_ruler(rid, source=src or SRC[pid_], name_en=name, name_zh=zh, title_id=title, role=role, **f)
        N_SET += 1
    else:
        d.add_ruler(pid_, source=src or SRC[pid_], role=role, title_id=title, name_en=name, name_zh=zh, **f)
        N_ADD += 1
def DEL(rid, why_en):
    global N_DEL
    d.delete_ruler(rid, reason=why_en, source=SRCA)
    N_DEL += 1
BW = lambda en, zh: (f'Bosworth: {en}', f'博斯沃思：{zh}')
NB = ('Bosworth: not listed', '博斯沃思：未列')
SAME = lambda y: (y, y.replace('–', '—') + '年')

# --- the Almoravids: 7 legacy rows checked
assert len(d.rulers(ALM)) == 7
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, sp in [
        ('R007960', 'Yahya ibn Umar al-Lamtuni', '叶海亚·伊本·欧麦尔·拉姆图尼', 1050, 1056, PR, 'Lamtuna leader under Abdallah ibn Yasin, died 1055 or 1056',
         '阿卜杜拉·伊本·亚辛指导下之拉姆图纳部首领，卒于1055或1056年', 'not listed (the list starts with Yusuf, 1061)', '未列（列表始于优素福，1061年）',
         'Row from the span start (c. 1050)', '自区间起年（约1050年）计', CI),
        ('R007961', 'Abu Bakr ibn Umar', '阿布·伯克尔·伊本·欧麦尔', 1056, 1087, PR, 'died 1087', '1087年卒', 'not listed', '未列',
         'Supreme leader; left the north to Yusuf (1061) and led the Sahara campaigns to his death', '最高首领；以北方委于优素福（1061年），率撒哈拉之征战至其卒', ''),
        ('R007962', 'Yusuf ibn Tashfin', '优素福·伊本·塔什芬', 1061, 1106, C, '1061–1106, at first as Abu Bakr\'s lieutenant in the north', '1061—1106年，初为阿布·伯克尔于北方之副手',
         '1061', '1061年', 'Amir al-muslimin; Ibrahim ibn Abi Bakr ruled Sijilmasa 1070–1075 (Bosworth)', '称“穆斯林之长”；阿布·伯克尔之子易卜拉欣治西吉勒马萨（1070—1075年，博斯沃思）', ''),
        ('R007963', 'Ali ibn Yusuf', '阿里·伊本·优素福', 1106, 1143, C, '1106–1143', '1106—1143年', '1107 (500 AH)', '1107年（回历500年）', '', '', ''),
        ('R007964', 'Tashfin ibn Ali', '塔什芬·伊本·阿里', 1143, 1145, C, '1143–1145', '1143—1145年', '1142 (537 AH)', '1142年（回历537年）',
         'Killed at Oran (1145)', '死于奥兰（1145年）', ''),
        ('R007965', 'Ibrahim ibn Tashfin', '易卜拉欣·伊本·塔什芬', 1145, 1146, PR, '1145, dethroned quickly (legacy 1146–1147)', '1145年，旋即被废（旧数据作1146—1147年）',
         '1146 (540 AH)', '1146年（回历540年）', '', '', ''),
        ('R007966', 'Ishaq ibn Ali', '伊斯哈格·伊本·阿里', 1146, 1147, PR, '1145–1147 (legacy 1147)', '1145—1147年（旧数据作1147年）', '1146–1147', '1146—1147年',
         'Killed when the Almohads took Marrakesh', '穆瓦希德取马拉喀什时被杀', '')]:
    R(ALM, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), sp=sp)

# --- the Almohads: 14 legacy rows checked
assert len(d.rulers(ALH)) == 14
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title in [
        ('R008562', 'Ibn Tumart', '伊本·图马特', 1121, 1130, C, '1121–1130', '1121—1130年', 'died 1130 (the Mahdi, before the dynasty)', '1130年卒（马赫迪，在王朝之前）',
         'Proclaimed Mahdi 1121; not a caliph', '1121年被拥为马赫迪；非哈里发', MH),
        ('R008563', 'Abd al-Mu\'min', '阿卜杜勒-穆敏', 1130, 1163, C, '1130–1163', '1130—1163年', '1130', '1130年', 'Took the caliphal title', '称哈里发', CA),
        ('R008564', 'Abu Ya\'qub Yusuf I', '阿布·叶尔孤白·优素福一世', 1163, 1184, C, '1163–1184', '1163—1184年', '1163', '1163年', 'Died after the siege of Santarém', '围圣塔伦后卒', CA),
        ('R008565', 'Abu Yusuf Ya\'qub al-Mansur', '阿布·优素福·叶尔孤白·曼苏尔', 1184, 1199, C, '1184–1199', '1184—1199年', '1184', '1184年', '', '', CA),
        ('R008566', 'Muhammad al-Nasir', '穆罕默德·纳西尔', 1199, 1213, C, '1199–1213', '1199—1213年', '1199', '1199年', '', '', CA),
        ('R008567', 'Abu Ya\'qub Yusuf II al-Mustansir', '阿布·叶尔孤白·优素福二世·穆斯坦绥尔', 1213, 1224, C, '1213–1224', '1213—1224年', '1213', '1213年', '', '', CA),
        ('R008568', 'Abd al-Wahid I al-Makhlu', '阿卜杜勒-瓦希德一世·马赫卢', 1224, 1224, C, '1224', '1224年', '1224', '1224年', 'Deposed and strangled', '被废并被缢杀', CA),
        ('R008569', 'Abdallah al-Adil', '阿卜杜拉·阿迪勒', 1224, 1227, C, '1224–1227', '1224—1227年', '1224', '1224年', 'Proclaimed at Murcia', '于穆尔西亚称位', CA),
        ('R008570', 'Yahya al-Mu\'tasim', '叶海亚·穆阿台绥姆', 1227, 1229, DI, '1227–1229', '1227—1229年', '1227–1235, disputing Morocco with al-Ma\'mun and al-Rashid',
         '1227—1235年，与马蒙及拉希德争夺摩洛哥', 'A claimant in the Atlas and the south to his death (1235/36)', '至其卒（1235/36年）为阿特拉斯与南部之争位者', CA),
        ('R008571', 'Idris I al-Ma\'mun', '伊德里斯一世·马蒙', 1229, 1232, PR, '1229–1232', '1229—1232年', '1227–1232 (proclaimed at Seville 1227)', '1227—1232年（1227年于塞维利亚称位）',
         'Took Marrakesh with Castilian troops and repudiated the Mahdist doctrine (1229–1230)', '借卡斯蒂利亚军取马拉喀什，并废弃马赫迪教义（1229—1230年）', CA),
        ('R008572', 'Abd al-Wahid II al-Rashid', '阿卜杜勒-瓦希德二世·拉希德', 1232, 1242, C, '1232–1242', '1232—1242年', '1232, alone from 1235', '1232年，1235年起独治', '', '', CA),
        ('R008573', 'Ali al-Sa\'id', '阿里·赛义德', 1242, 1248, C, '1242–1248', '1242—1248年', '1242', '1242年', 'Killed before Tlemcen', '死于特莱姆森城下', CA),
        ('R008574', 'Umar al-Murtada', '欧麦尔·穆尔塔达', 1248, 1266, C, '1248–1266', '1248—1266年', '1248', '1248年', '', '', CA),
        ('R008575', 'Idris II al-Wathiq Abu Dabbus', '伊德里斯二世·瓦西格·阿布·达布斯', 1266, 1269, C, '1266–1269', '1266—1269年', '1266–1269', '1266—1269年',
         'Killed fighting the Marinids', '与马林作战阵亡', CA)]:
    R(ALH, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title)

# --- the Marinids: 24 legacy rows checked; 1 split, 3 Wattasid viziers added
assert len(d.rulers(MAR)) == 24
MR = [
    ('R009811', 'Abu Ma\'ruf Muhammad I ibn Abd al-Haqq', '阿布·马鲁夫·穆罕默德一世·伊本·阿卜杜勒-哈克', 1244, 1244, C, '1240–1244 (emir of Taza)', '1240—1244年（塔扎埃米尔）',
     '1240', '1240年', 'Row from the span start (D1 a); killed fighting the Almohads', '自区间起年计（D1 a）；与穆瓦希德作战阵亡', EM),
    ('R009812', 'Abu Yahya Abu Bakr', '阿布·叶海亚·阿布·伯克尔', 1244, 1258, C, '1244–1258 (emir of Fez)', '1244—1258年（非斯埃米尔）', '1244', '1244年', '', '', EM),
    ('R009813', 'Abu Yusuf Ya\'qub', '阿布·优素福·叶尔孤白', 1258, 1286, C, '1258–1286 (emir to 1269, then sultan)', '1258—1286年（至1269年为埃米尔，后为苏丹）', '1258', '1258年', '', '', SU),
    ('R009814', 'Abu Ya\'qub Yusuf al-Nasir', '阿布·叶尔孤白·优素福·纳西尔', 1286, 1307, C, '1286–1307', '1286—1307年', '1286', '1286年', 'Murdered at the siege of Tlemcen', '于特莱姆森围城中遇刺', SU),
    ('R009815', 'Abu Thabit Amir', '阿布·萨比特·阿米尔', 1307, 1308, C, '1307–1308', '1307—1308年', '1307', '1307年', '', '', SU),
    ('R009816', 'Abu al-Rabi Sulayman', '阿布·拉比·苏莱曼', 1308, 1310, C, '1308–1310', '1308—1310年', '1308', '1308年', '', '', SU),
    ('R009817', 'Abu Sa\'id Uthman II', '阿布·赛义德·奥斯曼二世', 1310, 1331, C, '1310–1331', '1310—1331年', '1310', '1310年', '', '', SU),
    ('R009818', 'Abu al-Hasan Ali', '阿布·哈桑·阿里', 1331, 1348, C, '1331–1351', '1331—1351年', '1331', '1331年',
     'Deposed by his son Abu Inan (1348); a claimant from Ifriqiya and the Hintata mountain to his death (1351)', '为其子阿布·伊南所废（1348年）；至其卒（1351年）自伊夫里基亚与欣塔塔山争位', SU),
    ('R009819', 'Abu Inan Faris', '阿布·伊南·法里斯', 1348, 1358, C, '1348–1358', '1348—1358年', '1348', '1348年', 'Strangled by his vizier', '为其维齐尔所缢杀', SU),
    ('R009820', 'Abu Zayyan Muhammad II', '阿布·扎扬·穆罕默德二世', 1358, 1358, C, '1358', '1358年', '1358, first reign', '1358年，首次在位', '', '', SU),
    ('R009821', 'Abu Yahya Abu Bakr ibn Faris', '阿布·叶海亚·阿布·伯克尔·伊本·法里斯', 1358, 1359, C, '1358–1359', '1358—1359年', '1358', '1358年', '', '', SU),
    ('R009822', 'Abu Salim Ibrahim', '阿布·萨利姆·易卜拉欣', 1359, 1361, C, '1359–1361', '1359—1361年', '1359', '1359年', '', '', SU),
    ('R009823', 'Abu Amr Tashfin', '阿布·阿姆尔·塔什芬', 1361, 1361, C, '1361', '1361年', '1361–1362', '1361—1362年', '', '', SU),
    ('R009824', 'Abu Zayyan Muhammad II', '阿布·扎扬·穆罕默德二世', 1362, 1366, PR, '1361–1365', '1361—1365年', '1362–1366, second reign', '1362—1366年，第二次在位',
     'Abd al-Halim and Abd al-Mu\'min held Sijilmasa only (1362–1364)', '阿卜杜勒-哈利姆与阿卜杜勒-穆敏仅据西吉勒马萨（1362—1364年）', SU),
    ('R009825', 'Abu Faris Abd al-Aziz I', '阿布·法里斯·阿卜杜勒-阿齐兹一世', 1366, 1372, C, '1365–1372', '1365—1372年', '1366', '1366年', '', '', SU),
    ('R009826', 'Abu Zayyan Muhammad III', '阿布·扎扬·穆罕默德三世', 1372, 1373, PR, '1372–1374', '1372—1374年', '1372–1373', '1372—1373年', '', '', SU),
    ('R009827', 'Abu al-Abbas Ahmad al-Mustansir', '阿布·阿拔斯·艾哈迈德·穆斯坦绥尔', 1373, 1384, C, '1373–1384 (legacy start 1374)', '1373—1384年（旧数据起年作1374年）', '1373, first reign',
     '1373年，首次在位', 'Abd al-Rahman ibn Abi Ifallusin ruled Marrakesh by agreement (1374–1382)', '阿卜杜勒-拉赫曼·伊本·阿比·伊法卢辛依约治马拉喀什（1374—1382年）', SU),
    ('R009828', 'Abu Faris Musa', '阿布·法里斯·穆萨', 1384, 1386, C, '1384–1386', '1384—1386年', '1384', '1384年', '', '', SU),
    ('R009829', 'Abu Zayyan Muhammad IV al-Muntasir', '阿布·扎扬·穆罕默德四世·蒙塔西尔', 1386, 1386, PR, '1386–1387 (son of Ahmad)', '1386—1387年（艾哈迈德之子）',
     '1386 (Muhammad IV b. Ahmad I)', '1386年（艾哈迈德一世之子穆罕默德四世）', 'The legacy row "Muhammad ibn Ahmad al-Wathiq" conflated two sultans', '旧数据“穆罕默德·伊本·艾哈迈德·瓦西格”混二苏丹为一', SU),
    (None, 'Abu Zayyan Muhammad V al-Wathiq', '阿布·扎扬·穆罕默德五世·瓦西格', 1386, 1387, PR, 'not listed separately', '未单列', '1386–1387 (Muhammad V b. Ali)',
     '1386—1387年（阿里之子穆罕默德五世）', 'A son of Abu al-Hasan raised by the vizier', '维齐尔所立之阿布·哈桑之子', SU),
    ('R009830', 'Abu al-Abbas Ahmad al-Mustansir', '阿布·阿拔斯·艾哈迈德·穆斯坦绥尔', 1387, 1393, C, '1387–1393', '1387—1393年', '1387, second reign', '1387年，第二次在位', '', '', SU),
    ('R009831', 'Abu Faris Abd al-Aziz II', '阿布·法里斯·阿卜杜勒-阿齐兹二世', 1393, 1396, PR, '1393–1396', '1393—1396年', '1393–1397', '1393—1397年', '', '', SU),
    ('R009832', 'Abu Amir Abdallah', '阿布·阿米尔·阿卜杜拉', 1396, 1398, PR, '1396–1397', '1396—1397年', '1397–1398', '1397—1398年', '', '', SU),
    ('R009833', 'Abu Sa\'id Uthman III', '阿布·赛义德·奥斯曼三世', 1398, 1420, C, '1398–1420', '1398—1420年', '1398', '1398年', 'Murdered (1420)', '遇刺（1420年）', SU),
    ('R009834', 'Abd al-Haqq II', '阿卜杜勒-哈克二世', 1420, 1465, C, '1420–1465', '1420—1465年', '1420–1465, under the Wattasid regency, then nominal ruler under their control',
     '1420—1465年，先在瓦塔斯摄政下，后为其控制之名义统治者', 'Killed in the Fez revolt (1465)', '于非斯起义中被杀（1465年）', SU)]
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title in MR:
    R(MAR, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title)
for nm, zh, s, e, le, lz, be, bz in [
        ('Abu Zakariya Yahya ibn Ziyan al-Wattasi', '阿布·扎卡里亚·叶海亚·伊本·齐扬·瓦塔西', 1420, 1448, '1420–1448 (vizier)', '1420—1448年（维齐尔）',
         '1428, at first regent for the Marinids and then de facto ruler for them', '1428年，初为马林之摄政，后为其实际统治者'),
        ('Ali ibn Yusuf al-Wattasi', '阿里·伊本·优素福·瓦塔西', 1448, 1458, '1448–1458 (vizier)', '1448—1458年（维齐尔）', 'the Wattasid regency (no separate row)', '瓦塔斯摄政（未单列）'),
        ('Yahya ibn Yahya al-Wattasi', '叶海亚·伊本·叶海亚·瓦塔西', 1458, 1459, '1458–1459 (vizier)', '1458—1459年（维齐尔）', 'direct rule of Abd al-Haqq II from 1459', '1459年起阿卜杜勒-哈克二世直接统治')]:
    R(MAR, None, nm, zh, s, e, PR, (le, lz), BW(be, bz), x=('Vizier holding the government for Abd al-Haqq II', '为阿卜杜勒-哈克二世执政之维齐尔'), title=WZ, role='effective_ruler')

# --- the Hafsids: 25 legacy rows checked; 4 added, Abu Bakr II's claim as an effective_ruler row (R3 a)
assert len(d.rulers(HAF)) == 25
HR = [
    ('R009627', 'Abu Zakariya Yahya I', '阿布·扎卡里亚·叶海亚一世', 1229, 1249, C, '1229–1249', '1229—1249年', '1229', '1229年', 'Emir; independent of Marrakesh from 1229', '埃米尔；1229年起脱离马拉喀什', EM),
    ('R009628', 'Muhammad I al-Mustansir', '穆罕默德一世·穆斯坦绥尔', 1249, 1277, C, '1249–1277', '1249—1277年', '1249', '1249年', 'Took the caliphal title (1253)', '称哈里发（1253年）', CA),
    ('R009629', 'Yahya II al-Wathiq', '叶海亚二世·瓦西格', 1277, 1279, C, '1277–1279', '1277—1279年', '1277', '1277年', '', '', CA),
    ('R009630', 'Abu Ishaq Ibrahim I', '阿布·伊斯哈格·易卜拉欣一世', 1279, 1283, C, '1279–1283', '1279—1283年', '1279; killed 1283', '1279年；1283年被杀', '', '', CA),
    (None, 'Abu Faris Abd al-Aziz al-Mu\'tamid', '阿布·法里斯·阿卜杜勒-阿齐兹·穆阿台米德', 1283, 1283, PR, '1283 (Abd al-Aziz I)', '1283年（阿卜杜勒-阿齐兹一世）', 'not listed', '未列',
     'Made his father abdicate at Béjaïa; killed by Ibn Abi Umara\'s army (June 1283)', '于贝贾亚迫其父退位；为伊本·阿比·欧马拉之军所杀（1283年6月）', CA),
    (None, 'Ahmad ibn Abi Umara', '艾哈迈德·伊本·阿比·欧马拉', 1283, 1284, PR, '1283–1284', '1283—1284年', '1282/83, usurpation', '1282/83年，篡位',
     'An impostor claiming to be al-Wathiq\'s son al-Fadl; held Tunis about a year (an internal usurpation inside the phase)', '冒称瓦西格之子法德勒之冒充者；据突尼斯约一年（阶段内之内部篡位）', CA),
    ('R009631', 'Abu Hafs Umar I', '阿布·哈夫斯·欧麦尔一世', 1284, 1295, C, '1284–1295', '1284—1295年', '1284 (in Tunis only after 1285)', '1284年（1285年后仅据突尼斯）', '', '', CA),
    ('R009632', 'Abu Asida Muhammad II', '阿布·阿西达·穆罕默德二世', 1295, 1309, C, '1295–1309', '1295—1309年', '1295', '1295年', '', '', CA),
    (None, 'Abu Yahya Abu Bakr al-Shahid', '阿布·叶海亚·阿布·伯克尔·沙希德', 1309, 1309, PR, '1309 (seventeen days)', '1309年（十七日）', '1309', '1309年',
     'Proclaimed by the shaykhs of Tunis and killed by Khalid', '为突尼斯诸谢赫所立，为哈立德所杀', CA),
    ('R009633', 'Abu al-Baqa Khalid I', '阿布·巴卡·哈立德一世', 1309, 1311, C, '1309–1311 (from Béjaïa)', '1309—1311年（自贝贾亚）', '1309', '1309年',
     'Emir of Béjaïa from 1301 (P02247)', '1301年起为贝贾亚埃米尔（P02247）', CA),
    ('R009634', 'Abu Yahya Zakariya al-Lihyani', '阿布·叶海亚·扎卡里亚·利哈亚尼', 1311, 1317, C, '1311–1317', '1311—1317年', '1311 (in Tunis)', '1311年（据突尼斯）', '', '', CA),
    ('R009635', 'Abu Darba Muhammad al-Mustansir', '阿布·达尔巴·穆罕默德·穆斯坦绥尔', 1317, 1318, C, '1317–1318 (the legacy row read "Abu al-Abbas Ahmad I")',
     '1317—1318年（旧数据作“阿布·阿拔斯·艾哈迈德一世”）', '1317 (Muhammad III Abu Darba, in Tunis)', '1317年（穆罕默德三世·阿布·达尔巴，据突尼斯）', 'Al-Lihyani\'s son', '利哈亚尼之子', CA),
    ('R009636', 'Abu Yahya Abu Bakr II', '阿布·叶海亚·阿布·伯克尔二世', 1318, 1346, C, '1318–1346', '1318—1346年', '1318', '1318年', '', '', CA),
    (None, 'Abu Yahya Abu Bakr II', '阿布·叶海亚·阿布·伯克尔二世', 1311, 1318, PR, 'Emir of Béjaïa 1311–1318, attacking Tunis from 1315', '1311—1318年为贝贾亚埃米尔，1315年起进攻突尼斯',
     'after 1309 in Constantine and after 1312 in Bougie', '1309年后据君士坦丁，1312年后据布吉', 'A claimant to the whole realm from Constantine and Béjaïa (S284 R3 a)', '自君士坦丁与贝贾亚争全国之位者（S284 R3 a）', CA),
    (None, 'Abu al-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 1346, 1346, PR, '1346 (14th)', '1346年（第十四位）', 'not listed', '未列', 'Killed by his brother Umar', '为其弟欧麦尔所杀', CA),
    ('R009637', 'Abu Hafs Umar II', '阿布·哈夫斯·欧麦尔二世', 1346, 1347, C, '1346–1347', '1346—1347年', '1346', '1346年', 'Killed by the Marinids', '为马林所杀', CA),
    ('R009638', 'Abu al-Abbas Ahmad al-Fadl al-Mutawakkil', '阿布·阿拔斯·艾哈迈德·法德勒·穆塔瓦基勒', 1348, 1350, PR, '1347–1350 (legacy start 1349)', '1347—1350年（旧数据起年作1349年）',
     '1350', '1350年', 'Proclaimed at Bône after the Marinid defeat at Kairouan (1348)', '马林于凯鲁万败后于博纳称位（1348年）', CA),
    ('R009639', 'Abu Ishaq Ibrahim II', '阿布·伊斯哈格·易卜拉欣二世', 1350, 1369, C, '1350–1369', '1350—1369年', '1350; again 1357–1369 after the second Marinid occupation',
     '1350年；第二次马林占领后1357—1369年再位', 'Under the chamberlain Ibn Tafragin', '侍从长伊本·塔夫拉金辅政', CA),
    ('R009640', 'Abu al-Baqa Khalid II', '阿布·巴卡·哈立德二世', 1369, 1370, C, '1369–1370', '1369—1370年', '1369 (in Tunis)', '1369年（据突尼斯）', '', '', CA),
    ('R009641', 'Abu al-Abbas Ahmad II', '阿布·阿拔斯·艾哈迈德二世', 1370, 1394, C, '1370–1394', '1370—1394年', '1370 (previously in Bougie and Constantine)', '1370年（此前据布吉与君士坦丁）', '', '', CA),
    ('R009642', 'Abu Faris Abd al-Aziz II', '阿布·法里斯·阿卜杜勒-阿齐兹二世', 1394, 1434, C, '1394–1434', '1394—1434年', '1394', '1394年', '', '', CA),
    ('R009643', 'Abu Abdallah Muhammad al-Muntasir', '阿布·阿卜杜拉·穆罕默德·蒙塔西尔', 1434, 1435, C, '1434–1435', '1434—1435年', '1434 (Muhammad IV)', '1434年（穆罕默德四世）', '', '', CA),
    ('R009644', 'Abu Amr Uthman', '阿布·阿姆尔·奥斯曼', 1435, 1488, C, '1435–1488', '1435—1488年', '1435', '1435年', '', '', CA),
    ('R009645', 'Abu Zakariya Yahya II', '阿布·扎卡里亚·叶海亚二世', 1488, 1489, C, '1488–1489', '1488—1489年', '1488 (Yahya IV)', '1488年（叶海亚四世）', '', '', CA),
    ('R009646', 'Abd al-Mu\'min ibn Ibrahim', '阿卜杜勒-穆敏·伊本·易卜拉欣', 1489, 1490, C, '1489–1490', '1489—1490年', '1489', '1489年', '', '', CA),
    ('R009647', 'Abu Yahya Zakariya', '阿布·叶海亚·扎卡里亚', 1490, 1494, C, '1490–1494', '1490—1494年', '1490 (Zakariya II)', '1490年（扎卡里亚二世）', '', '', CA),
    ('R009648', 'Abu Abdallah Muhammad IV al-Mutawakkil', '阿布·阿卜杜拉·穆罕默德四世·穆塔瓦基勒', 1494, 1526, C, '1494–1526', '1494—1526年', '1494 (Muhammad V)', '1494年（穆罕默德五世）', '', '', CA),
    ('R009649', 'Muhammad V al-Hasan', '穆罕默德五世·哈桑', 1526, 1543, C, '1526–1543', '1526—1543年', '1526; driven out by Barbarossa 1534; again 1535 as a vassal of Charles V',
     '1526年；1534年为巴巴罗萨所逐；1535年复位为查理五世之附庸', 'Deposed and blinded by his son', '为其子所废并刺瞎', CA),
    ('R009650', 'Ahmad III', '艾哈迈德三世', 1543, 1569, C, '1543–1569', '1543—1569年', '1543', '1543年', 'Fled to La Goulette (1569)', '奔拉古莱特（1569年）', CA),
    ('R009651', 'Muhammad VI', '穆罕默德六世', 1573, 1574, C, '1573–1574', '1573—1574年', '1573–1574, as a vassal of Spain', '1573—1574年，为西班牙之附庸', 'Carried to Istanbul (1574)', '被押往伊斯坦布尔（1574年）', CA)]
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title in HR:
    role = 'effective_ruler' if (rid is None and s == 1311) else 'monarch'
    R(HAF, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title, role=role)

# --- Tlemcen: 37 legacy rows checked; Abu Hammu II's five rows joined (Bosworth), Abu Zayyan's four as claimant rows (R3 a); 2 added
assert len(d.rulers(TLE)) == 37
for rid in ('R009710', 'R009712', 'R009714', 'R009716'):
    DEL(rid, 'Abu Hammu II reigned 1359–1389 (Bosworth); his "reigns" between the rival Abu Zayyan\'s seizures of Tlemcen are joined into one row (R009708); '
        'Abu Zayyan\'s years are claimant rows (S284 R3 a)')
TR = [
    ('R009701', 'Yaghmurasen ibn Zayyan', '雅格穆拉森·伊本·扎扬', 1235, 1283, C, '1236–1283 (the infobox 1235)', '1236—1283年（信息框作1235年）', '1236 (633 AH)', '1236年（回历633年）', '', '', SU, 'monarch'),
    ('R009702', 'Abu Sa\'id Uthman I', '阿布·赛义德·奥斯曼一世', 1283, 1304, C, '1283–1304', '1283—1304年', '1283', '1283年', '', '', SU, 'monarch'),
    ('R009703', 'Abu Zayyan Muhammad I', '阿布·扎扬·穆罕默德一世', 1304, 1308, C, '1304–1308', '1304—1308年', '1304', '1304年', '', '', SU, 'monarch'),
    ('R009704', 'Abu Hammu Musa I', '阿布·哈姆·穆萨一世', 1308, 1318, C, '1308–1318', '1308—1318年', '1308', '1308年', 'Assassinated by his son', '为其子所弑', SU, 'monarch'),
    ('R009705', 'Abu Tashufin Abd al-Rahman I', '阿布·塔舒芬·阿卜杜勒-拉赫曼一世', 1318, 1337, C, '1318–1336 (legacy end 1336)', '1318—1336年（旧数据止年作1336年）', '1318; Marinid conquest 1337',
     '1318年；1337年马林征服', 'Killed when the Marinids took Tlemcen (1 May 1337)', '马林取特莱姆森时被杀（1337年5月1日）', SU, 'monarch'),
    ('R009706', 'Abu Sa\'id Uthman II', '阿布·赛义德·奥斯曼二世', 1348, 1352, C, '1348–1352, co-ruler with Abu Thabit', '1348—1352年，与阿布·萨比特共治', '1348', '1348年', '', '', SU, 'monarch'),
    ('R009707', 'Abu Thabit I', '阿布·萨比特一世', 1348, 1352, C, '1348–1352, co-ruler with Abu Sa\'id', '1348—1352年，与阿布·赛义德共治', '1348 (not separately listed)', '1348年（未单列）', '', '', SU, 'monarch'),
    ('R009708', 'Abu Hammu Musa II', '阿布·哈姆·穆萨二世', 1359, 1389, C, 'five reigns 1359–1389, interrupted by Abu Zayyan', '1359—1389年五度在位，为阿布·扎扬所间断', '1359–1389',
     '1359—1389年', 'Abu Zayyan held Tlemcen in 1360, 1370–1372, 1383–1384 and 1387 (claimant rows)', '阿布·扎扬于1360、1370—1372、1383—1384与1387年据特莱姆森（争位者行）', SU, 'monarch'),
    ('R009709', 'Abu Zayyan Muhammad ibn Uthman', '阿布·扎扬·穆罕默德·伊本·奥斯曼', 1360, 1360, PR, '1360 (as "Abu Zayyan II")', '1360年（作“阿布·扎扬二世”）', 'not listed', '未列', 'Son of Abu Sa\'id Uthman II; put in by the Marinids', '阿布·赛义德·奥斯曼二世之子；为马林所扶立', SU, 'effective_ruler'),
    ('R009711', 'Abu Zayyan Muhammad ibn Uthman', '阿布·扎扬·穆罕默德·伊本·奥斯曼', 1370, 1372, PR, '1370–1372', '1370—1372年', 'not listed', '未列', 'Second seizure', '第二次据城', SU, 'effective_ruler'),
    ('R009713', 'Abu Zayyan Muhammad ibn Uthman', '阿布·扎扬·穆罕默德·伊本·奥斯曼', 1383, 1384, PR, '1383–1384', '1383—1384年', 'not listed', '未列', 'Third seizure', '第三次据城', SU, 'effective_ruler'),
    ('R009715', 'Abu Zayyan Muhammad ibn Uthman', '阿布·扎扬·穆罕默德·伊本·奥斯曼', 1387, 1387, PR, '1387', '1387年', 'not listed', '未列', 'Fourth seizure', '第四次据城', SU, 'effective_ruler'),
    ('R009717', 'Abu Tashufin Abd al-Rahman II', '阿布·塔舒芬·阿卜杜勒-拉赫曼二世', 1389, 1393, PR, '1389–1393', '1389—1393年', '1389–1394', '1389—1394年', 'Under Marinid tutelage', '受马林监护', SU, 'monarch'),
    ('R009718', 'Abu Thabit Yusuf II', '阿布·萨比特·优素福二世', 1393, 1393, PR, '1393', '1393年', '1394', '1394年', '', '', SU, 'monarch'),
    ('R009719', 'Abu al-Hajjaj Yusuf', '阿布·哈贾吉·优素福', 1393, 1393, PR, '1393 (as "Abul Hadjdjadj I")', '1393年（作“阿布勒·哈贾吉一世”）', '1394–1395', '1394—1395年', '', '', SU, 'monarch'),
    ('R009720', 'Abu Zayyan Muhammad II', '阿布·扎扬·穆罕默德二世', 1393, 1397, PR, '1393–1397', '1393—1397年', '1395–1400', '1395—1400年', 'Son of Abu Hammu II', '阿布·哈姆二世之子', SU, 'monarch'),
    ('R009721', 'Abu Muhammad Abdallah I', '阿布·穆罕默德·阿卜杜拉一世', 1397, 1400, PR, '1397–1400', '1397—1400年', '1400–1402', '1400—1402年', '', '', SU, 'monarch'),
    ('R009722', 'Abu Abdallah Muhammad I al-Wathiq', '阿布·阿卜杜拉·穆罕默德一世·瓦西格', 1400, 1411, PR, '1400–1411', '1400—1411年', '1402–1411 (Muhammad III)', '1402—1411年（穆罕默德三世）', '', '', SU, 'monarch'),
    (None, 'Abu Tashufin Abd al-Rahman III', '阿布·塔舒芬·阿卜杜勒-拉赫曼三世', 1411, 1411, PR, '1411 (Abd al-Rahman I)', '1411年（阿卜杜勒-拉赫曼一世）', '1411', '1411年', '', '', SU, 'monarch'),
    ('R009723', 'Sa\'id ibn Musa', '赛义德·伊本·穆萨', 1411, 1412, PR, '1411–1412', '1411—1412年', '1411', '1411年', '', '', SU, 'monarch'),
    ('R009724', 'Abu Malik Abd al-Wahid', '阿布·马立克·阿卜杜勒-瓦希德', 1412, 1424, C, '1412–1424', '1412—1424年', '1411, first reign', '1411年，首次在位', 'Put in by the Marinids; deposed by the Hafsid Abu Faris', '由马林扶立；为哈夫斯阿布·法里斯所废', SU, 'monarch'),
    ('R009725', 'Abu Abdallah Muhammad II', '阿布·阿卜杜拉·穆罕默德二世', 1424, 1427, PR, '1424–1427', '1424—1427年', '1424–1428 (Muhammad IV)', '1424—1428年（穆罕默德四世）', 'Put in by Abu Faris', '由阿布·法里斯扶立', SU, 'monarch'),
    ('R009726', 'Abu Malik Abd al-Wahid', '阿布·马立克·阿卜杜勒-瓦希德', 1429, 1430, PR, '1429–1430', '1429—1430年', '1428, second reign', '1428年，第二次在位', '', '', SU, 'monarch'),
    ('R009727', 'Abu Abdallah Muhammad II', '阿布·阿卜杜拉·穆罕默德二世', 1430, 1430, PR, '1430', '1430年', 'not listed', '未列', '', '', SU, 'monarch'),
    ('R009728', 'Abu al-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 1430, 1462, C, '1430–1462', '1430—1462年', '1430', '1430年', '', '', SU, 'monarch'),
    ('R009729', 'Abu Abdallah Muhammad III al-Mutawakkil', '阿布·阿卜杜拉·穆罕默德三世·穆塔瓦基勒', 1462, 1468, PR, '1462–1468', '1462—1468年', '1462–1469 (Muhammad V)', '1462—1469年（穆罕默德五世）', '', '', SU, 'monarch'),
    (None, 'Abu Tashufin ibn Muhammad', '阿布·塔舒芬·伊本·穆罕默德', 1468, 1468, PR, '1468 (as "Abu Tashufin III")', '1468年（作“阿布·塔舒芬三世”）', '1469 (Abu Tashufin b. Muhammad V)', '1469年（穆罕默德五世之子阿布·塔舒芬）', '', '', SU, 'monarch'),
    ('R009730', 'Abu Abdallah Muhammad IV al-Thabiti', '阿布·阿卜杜拉·穆罕默德四世·萨比提', 1468, 1504, C, '1468–1504', '1468—1504年', '1469–1504 (Muhammad VI)', '1469—1504年（穆罕默德六世）', '', '', SU, 'monarch'),
    ('R009731', 'Abu Abdallah Muhammad V', '阿布·阿卜杜拉·穆罕默德五世', 1504, 1517, C, '1504–1517', '1504—1517年', '1504–1517, after 1512 a vassal of Ferdinand II', '1504—1517年，1512年后为斐迪南二世之附庸', '', '', SU, 'monarch'),
    ('R009732', 'Abu Hammu Musa III', '阿布·哈姆·穆萨三世', 1517, 1527, PR, '1517–1527', '1517—1527年', '1517–1528', '1517—1528年', 'Restored by the Spanish after Aruj Barbarossa (1518)', '阿鲁杰·巴巴罗萨之后由西班牙人复立（1518年）', SU, 'monarch'),
    ('R009733', 'Abu Muhammad Abdallah II', '阿布·穆罕默德·阿卜杜拉二世', 1527, 1541, PR, '1527–1541', '1527—1541年', '1528–1540', '1528—1540年', '', '', SU, 'monarch'),
    ('R009734', 'Abu Zayyan Ahmad', '阿布·扎扬·艾哈迈德', 1541, 1543, C, '1541–1543, first reign', '1541—1543年，首次在位', '1541, first reign', '1541年，首次在位', '', '', SU, 'monarch'),
    ('R009735', 'Abu Abdallah Muhammad VI', '阿布·阿卜杜拉·穆罕默德六世', 1543, 1543, PR, '1543 (March–June)', '1543年（3—6月）', 'not listed (Spanish occupation 1543)', '未列（1543年西班牙占领）', 'Put in by the Spanish expedition from Oran', '由奥兰之西班牙远征军扶立', SU, 'monarch'),
    ('R009736', 'Abu Zayyan Ahmad', '阿布·扎扬·艾哈迈德', 1543, 1550, PR, '1543–1550, second reign', '1543—1550年，第二次在位', '1544–1550, as an Ottoman vassal', '1544—1550年，为奥斯曼附庸', '', '', SU, 'monarch'),
    ('R009737', 'Al-Hasan ibn Abdallah', '哈桑·伊本·阿卜杜拉', 1550, 1556, PR, '1550–1557', '1550—1557年', '1550–1555', '1550—1555年', 'Deposed by the Ottomans of Algiers; his son became a Christian', '为阿尔及尔之奥斯曼人所废；其子改宗基督教', SU, 'monarch')]
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title, role in TR:
    R(TLE, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title, role=role)

# --- the Wattasids: 5 legacy rows checked; Abu Hassun as regent (D4 a), Ahmad's second reign added
assert len(d.rulers(WAT)) == 5
for rid, nm, zh, s, e, cert, le, lz, be, bz, xe, xz, title, role in [
        ('R014591', 'Muhammad al-Shaykh', '穆罕默德·谢赫', 1472, 1504, C, '1472–1504', '1472—1504年', '1472', '1472年', '', '', SU, 'monarch'),
        ('R014592', 'Muhammad al-Burtuqali', '穆罕默德·布尔图加利', 1504, 1526, C, '1504–1526', '1504—1526年', '1504', '1504年', '', '', SU, 'monarch'),
        ('R014593', 'Abu al-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 1526, 1545, C, '1526–1545, first reign', '1526—1545年，首次在位', '1526, first reign', '1526年，首次在位',
         'Captured by the Saadians (1545)', '为萨阿德所俘（1545年）', SU, 'monarch'),
        ('R014594', 'Nasir al-Din Muhammad al-Qasri', '纳西尔丁·穆罕默德·卡斯里', 1545, 1547, C, '1545–1547', '1545—1547年', '1545', '1545年', 'A child, under Abu Hassun\'s regency', '幼主，由阿布·哈松摄政', SU, 'monarch'),
        (None, 'Abu al-Abbas Ahmad', '阿布·阿拔斯·艾哈迈德', 1547, 1549, C, '1547–1549, second reign', '1547—1549年，第二次在位', '1547–1549, second reign', '1547—1549年，第二次在位',
         'Released by the Saadians; lost Fez (1549)', '为萨阿德所释；失非斯（1549年）', SU, 'monarch'),
        ('R014595', 'Ali Abu Hassun', '阿里·阿布·哈松', 1545, 1547, PR, 'regent 1545–1547 (the list has 1549–1554)', '1545—1547年为摄政（列表作1549—1554年）',
         '1526 rival ruler; 1554 temporary occupation of Fez', '1526年为对立统治者；1554年暂据非斯', 'Regent for al-Qasri; his Ottoman-backed rule at Fez in 1554 is recorded i3 (D4 a)',
         '为卡斯里摄政；其1554年借奥斯曼之力据非斯记为i3（D4 a）', RG, 'effective_ruler')]:
    R(WAT, rid, nm, zh, s, e, cert, (le, lz), BW(be, bz), x=(xe, xz), title=title, role=role)

# --- the added polities (D2, D3, D5, D6, D7 a): 13 rows
XB = lambda en, zh: (f'independent: {en}', f'独立来源：{zh}')
for pid_, nm, zh, s, e, cert, le, lz, ie, iz, xe, xz, title, sp, ep, src in [
        (MFZ, 'Al-Mu\'izz ibn Ziri', '穆伊兹·伊本·齐里', 1010, 1026, PR, '1001–1026 (or to 1030)', '1001—1026年（或至1030年）', 'historyatlas: 1001–1026', 'historyatlas：1001—1026年',
         'Row from the span start (D7 a); amir under the Amirids from 1001', '自区间起年计（D7 a）；1001年起为阿米尔家族治下之埃米尔', EM, CI, '', SRCX),
        (MFZ, 'Hamama ibn al-Mu\'izz ibn Atiyya', '哈马马·伊本·穆伊兹·伊本·阿蒂亚', 1026, 1039, PR, '1026–1039 (or to 1042)', '1026—1039年（或至1042年）', 'historyatlas: 1026–1039', 'historyatlas：1026—1039年',
         'Lost Fez to the Banu Ifran 1033–1038', '1033—1038年失非斯于伊夫兰部', EM, '', '', SRCX),
        (MFZ, 'Abu al-Attaf Dunas ibn Hamama', '阿布·阿塔夫·杜纳斯·伊本·哈马马', 1039, 1059, PR, '1039–1059', '1039—1059年', 'historyatlas: from 1039', 'historyatlas：1039年起',
         'Challenged by Hammad ibn al-Mu\'izz (died 1043)', '受哈马德·伊本·穆伊兹挑战（1043年卒）', EM, '', '', SRCX),
        (MFZ, 'Futuh ibn Dunas', '富图赫·伊本·杜纳斯', 1059, 1062, PR, '1059–1062', '1059—1062年', 'no independent list found', '未见独立列表',
         'His brother Ajisa held part of Fez until Futuh killed him (1061)', '其弟阿吉萨据非斯之一部，至富图赫杀之（1061年）', EM, '', '', SRCX),
        (MFZ, 'Mu\'annasir ibn Hammad', '穆安纳西尔·伊本·哈马德', 1062, 1067, PR, '1062–1067', '1062—1067年', 'no independent list found', '未见独立列表', 'Of Ziri\'s line', '出自齐里一系', EM, '', '', SRCX),
        (MFZ, 'Tamim ibn Mu\'annasir', '塔米姆·伊本·穆安纳西尔', 1067, 1069, DI, '1067–1069', '1067—1069年', 'no independent list found', '未见独立列表',
         'The last before the Almoravid capture of Fez (dates vary to 1075)', '穆拉比特取非斯前之末主（年代说法至1075年不等）', EM, '', CI, SRCX),
        (CEU, 'Saqut al-Barghawati', '萨古特·巴尔加瓦提', 1061, 1078, PR, 'took power shortly before 1061; Almoravid conquest 1078–79', '1061年前不久掌权；1078—79年穆拉比特征服',
         'coins 453–470/1061–1077 (Tonegawa); Bosworth: Barghawata rulers by 1061', '钱币453—470/1061—1077年（Tonegawa）；博斯沃思：1061年前为巴尔加瓦塔统治者',
         'Al-Hajib, laqab al-Mansur; fell at Tangier', '号哈吉卜，称曼苏尔；战死于丹吉尔', HJ, CI, CI, SRCX),
        (CEU, 'Al-Izz ibn Saqut', '伊兹·伊本·萨古特', 1078, 1084, DI, 'not named (Ceuta held to 1084 in "Ceuta")', '未具名（“休达”条作守至1084年）',
         'coins 470–471/1077–1078 (Tonegawa); Album\'s checklist', '钱币470—471/1077—1078年（Tonegawa）；阿尔伯姆清单', 'His end and the fall of Ceuta are dated 1078 to 1084', '其终与休达陷落之年说法自1078至1084年不等', EM, CI, CI, SRCX),
        (AZA, 'Abu al-Qasim al-Azafi', '阿布·卡西姆·阿扎菲', 1257, 1279, PR, '1256/57 (Banu al-Azafi); 1249–1279 (eswiki)', '1256/57年（阿扎菲家族条）；1249—1279年（西文维基）',
         'no independent list found', '未见独立列表', 'A faqih who expelled the Almohad governor', '逐穆瓦希德总督之法学家', EM, CI, '', SRCX),
        (AZA, 'Abu Hatim Ahmad al-Azafi', '阿布·哈提姆·艾哈迈德·阿扎菲', 1279, 1306, PR, '1279–1305 (eswiki)', '1279—1305年（西文维基）', 'no independent list found', '未见独立列表',
         'Lost Ceuta to the Nasrid fleet (May 1306); died 1315', '失休达于纳斯尔舰队（1306年5月）；1315年卒', EM, '', '', SRCX),
        (BEJ, 'Abu Zakariya Yahya al-Muntakhab', '阿布·扎卡里亚·叶海亚·蒙塔赫卜', 1285, 1301, PR, '1285–1301', '1285—1301年', 'Bosworth: Yahya III b. Ibrahim I, 1285, in Bougie and Constantine',
         '博斯沃思：易卜拉欣一世之子叶海亚三世，1285年，据布吉与君士坦丁', 'Emir, not caliph', '埃米尔，非哈里发', EM, '', '', SRCH),
        (BEJ, 'Abu al-Baqa Khalid', '阿布·巴卡·哈立德', 1301, 1309, PR, '1301–1311 (Tunis from 1309)', '1301—1311年（1309年起据突尼斯）', 'Bosworth: Khalid I b. Yahya III, Tunis 1309',
         '博斯沃思：叶海亚三世之子哈立德一世，1309年据突尼斯', 'Continues as sultan at Tunis in P00578', '于P00578中续为突尼斯苏丹', EM, '', '', SRCH),
        (SHF, 'Muhammad ibn Ali al-Juti', '穆罕默德·伊本·阿里·朱提', 1465, 1472, PR, 'proclaimed sultan at Fez 1465, overthrown 1471 (Marinid dynasty); Amrani-Joutey',
         '1465年于非斯称苏丹，1471年被推翻（马林王朝条）；阿姆拉尼-朱提', 'Bosworth: rule of the Idrisid shorfa in Fez 1465–1471', '博斯沃思：1465—1471年伊德里斯谢里夫统治非斯',
         'Naqib of the sharifs of Fez', '非斯谢里夫之首领', SU, '', '', SRCA)]:
    R(pid_, None, nm, zh, s, e, cert, (le, lz), XB(ie, iz) if not ie.startswith('Bosworth') else (ie, iz.replace('博斯沃思：', '博斯沃思：')), x=(xe, xz), title=title, sp=sp, ep=ep, src=src)

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
AR = ('Arabic, the language of the court, coinage and administration', '阿拉伯语，宫廷、钱币与行政之语言')
BE_ = ('Berber, the language of the ruling tribes and the countryside', '柏柏尔语，统治部落与乡村之语言')
MAL = ('Maliki Sunni Islam', '马利基派逊尼派伊斯兰教')
GOV = ('Hereditary sultans', '世袭苏丹')
ATT = []
def STD(pid_, spans_, gov, gnen, gnzh, rel_en, rel_zh, eth, een, ezh, berber=True, ecert=C):
    for s, e in spans_:
        ATT.append((pid_, 'government_type', gov, '', s, e, gnen, gnzh, C if pid_ in OLD else PR))
        ATT.append((pid_, 'language', 'lang.classical_arabic', 'official', s, e, AR[0], AR[1], C))
        if berber:
            ATT.append((pid_, 'language', 'lang.berber', 'major', s, e, BE_[0], BE_[1], PR))
        ATT.append((pid_, 'religion', 'rel.sunni_islam', 'official', s, e, rel_en, rel_zh, C))
        ATT.append((pid_, 'ethnic_group', eth, 'ruling', s, e, een, ezh, ecert))
STD(ALM, [(1050, 1147)], 'gov.mon.absolute', 'Hereditary emirs (amir al-muslimin) of the Lamtuna, recognising the Abbasid caliph', '承认阿拔斯哈里发之拉姆图纳部世袭埃米尔（穆斯林之长）',
    'Maliki Sunni Islam, enforced by the jurists', '由法学家推行之马利基派逊尼派伊斯兰教', 'eth.berber', 'The Sanhaja (Lamtuna and Massufa) of the Sahara', '撒哈拉之桑哈贾部（拉姆图纳与马苏法）')
ATT.append((ALM, 'language', 'lang.mozarabic', 'minor', 1086, 1147, 'Romance of the Andalusian towns', '安达卢斯诸城之罗曼语', PR))
STD(ALH, [(1121, 1269)], 'gov.mon.absolute', 'The Mahdi, then caliphs of the Mu\'minid line with the council of the Almohad shaykhs', '马赫迪，后为穆敏系哈里发，与穆瓦希德谢赫议事会共治',
    'Sunni Islam in Ibn Tumart\'s Almohad doctrine (tawhid and the Mahdi), repudiated by al-Ma\'mun (1229–1230) and later restored', '伊本·图马特之穆瓦希德教义（认主独一与马赫迪）下之逊尼派伊斯兰教，马蒙废之（1229—1230年），其后恢复',
    'eth.berber', 'The Masmuda of the High Atlas; the Mu\'minids of the Kumiya (Zenata)', '上阿特拉斯之马斯穆达部；穆敏系出自库米亚部（泽纳塔）')
ATT.append((ALH, 'language', 'lang.mozarabic', 'minor', 1147, 1229, 'Romance of the Andalusian towns', '安达卢斯诸城之罗曼语', PR))
for s, e, g, n1, n2 in [(1244, 1420, 'gov.mon.absolute', 'Hereditary emirs, then sultans of the Banu Marin', '马林部世袭埃米尔，后为苏丹'),
                        (1420, 1459, 'gov.mon.dual', 'The sultan beside the Wattasid vizier, who held the government (effective rulers)', '苏丹与执政之瓦塔斯维齐尔并存（实际统治者）'),
                        (1459, 1465, 'gov.mon.absolute', 'The sultan ruling in person', '苏丹亲政')]:
    ATT.append((MAR, 'government_type', g, '', s, e, n1, n2, C))
for a_ in [('language', 'lang.classical_arabic', 'official', AR[0], AR[1], C), ('language', 'lang.berber', 'major', BE_[0], BE_[1], PR),
           ('religion', 'rel.sunni_islam', 'official', MAL[0] + ', taught in the Marinid madrasas', MAL[1] + '，于马林诸经学院中讲授', C),
           ('ethnic_group', 'eth.berber', 'ruling', 'The Banu Marin of the Zenata', '泽纳塔之马林部', C)]:
    ATT.append((MAR, a_[0], a_[1], a_[2], 1244, 1465, a_[3], a_[4], a_[5]))
STD(HAF, [(1229, 1569), (1573, 1574)], 'gov.mon.absolute', 'Hereditary emirs, from 1253 caliphs, with the Almohad shaykhs and later the chamberlains',
    '世袭埃米尔，1253年起为哈里发，与穆瓦希德谢赫及后来之侍从长共治', MAL[0] + ' (Almohad forms at court)', MAL[1] + '（宫廷保留穆瓦希德之仪制）', 'eth.berber',
    'The Hintata house of Abu Hafs Umar (Masmuda)', '阿布·哈夫斯·欧麦尔之欣塔塔家族（马斯穆达）')
for s, e in [(1229, 1569), (1573, 1574)]:
    ATT.append((HAF, 'ethnic_group', 'eth.arab', 'major', s, e, 'The Arab tribes (Banu Hilal, Banu Sulaym) and the towns', '阿拉伯部落（希拉勒、苏莱姆）与诸城', PR))
STD(TLE, [(1235, 1337), (1348, 1352), (1359, 1556)], 'gov.mon.absolute', 'Hereditary sultans of the Abd al-Wad', '阿卜杜勒-瓦德部之世袭苏丹', MAL[0], MAL[1], 'eth.berber',
    'The Abd al-Wad (Banu Zayyan) of the Zenata', '泽纳塔之阿卜杜勒-瓦德部（扎扬家族）')
STD(WAT, [(1472, 1549)], 'gov.mon.absolute', 'Hereditary sultans of the Banu Wattas', '瓦塔斯家族之世袭苏丹', MAL[0], MAL[1], 'eth.berber', 'The Banu Wattas of the Zenata', '泽纳塔之瓦塔斯家族')
STD(MFZ, [(1010, 1069)], 'gov.mon', 'Hereditary emirs of the Maghrawa', '马格拉瓦部之世袭埃米尔', MAL[0], MAL[1], 'eth.berber', 'The Maghrawa (Zenata) house of Atiyya', '马格拉瓦（泽纳塔）部阿蒂亚家族')
STD(CEU, [(1061, 1084)], 'gov.mon', 'A lord and his son ruling with the title of hajib', '以哈吉卜之号统治之领主及其子', MAL[0], MAL[1], 'eth.berber', 'A Barghawata freedman\'s house', '巴尔加瓦塔部释奴之家族', ecert=PR)
STD(AZA, [(1257, 1306)], 'gov.mon', 'Hereditary heads of a family of jurists ruling the city', '统治城市之法学家家族之世袭首领', MAL[0], MAL[1], 'eth.arab', 'The Azafids, of Arab (Lakhmid) descent', '阿扎菲家族，阿拉伯（莱赫米）裔', berber=False, ecert=PR)
STD(BEJ, [(1285, 1309)], 'gov.mon', 'Hereditary emirs of the Hafsid branch', '哈夫斯支系之世袭埃米尔', MAL[0], MAL[1], 'eth.berber', 'The Hafsid house (Hintata)', '哈夫斯家族（欣塔塔）')
STD(SHF, [(1465, 1472)], 'gov.mon', 'A sultan proclaimed by the people of Fez, ruling with the sharifian notables', '非斯民众所拥立、与谢里夫显贵共治之苏丹', MAL[0], MAL[1], 'eth.arab',
    'The Idrisid sharifs (Arab descent claimed from Idris I)', '伊德里斯谢里夫（自称伊德里斯一世之阿拉伯后裔）', berber=False, ecert=PR)
for pid_, attr, val, role, s, e, nen, nzh, cert in ATT:
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert)
CAP = [(ALM, 'place.aghmat', 'seat', 1058, 1070, 'Aghmat, taken in 1058', '阿格马特，1058年所取', PR),
       (ALM, 'place.marrakesh', 'seat', 1070, 1147, 'Marrakesh, founded by Abu Bakr and Yusuf (1062–1070)', '马拉喀什，阿布·伯克尔与优素福所建（1062—1070年）', C),
       (ALH, 'place.tinmel', 'seat', 1124, 1147, 'Tinmel in the High Atlas', '上阿特拉斯之廷迈勒', C),
       (ALH, 'place.marrakesh', 'seat', 1147, 1269, 'Marrakesh (Seville the seat in al-Andalus)', '马拉喀什（安达卢斯以塞维利亚为驻地）', C),
       (MAR, 'place.meknes', 'seat', 1244, 1248, 'Meknes', '梅克内斯', PR),
       (MAR, 'place.fez', 'seat', 1248, 1465, 'Fez, with the royal city of Fes el-Jdid from 1276', '非斯，1276年起有新非斯王城', C),
       (HAF, 'place.tunis', 'seat', 1229, 1569, 'Tunis', '突尼斯', C),
       (HAF, 'place.tunis', 'seat', 1573, 1574, 'Tunis', '突尼斯', C),
       (TLE, 'place.tlemcen', 'seat', 1235, 1337, 'Tlemcen', '特莱姆森', C),
       (TLE, 'place.tlemcen', 'seat', 1348, 1352, 'Tlemcen', '特莱姆森', C),
       (TLE, 'place.tlemcen', 'seat', 1359, 1556, 'Tlemcen', '特莱姆森', C),
       (WAT, 'place.fez', 'seat', 1472, 1549, 'Fez', '非斯', C),
       (MFZ, 'place.fez', 'seat', 1010, 1069, 'Fez', '非斯', C),
       (CEU, 'place.ceuta', 'seat', 1061, 1084, 'Ceuta', '休达', C),
       (AZA, 'place.ceuta', 'seat', 1257, 1306, 'Ceuta', '休达', C),
       (BEJ, 'place.bejaia', 'seat', 1285, 1309, 'Béjaïa', '贝贾亚', C),
       (SHF, 'place.fez', 'seat', 1465, 1472, 'Fez', '非斯', C)]
for pid_, pl, role, s, e, nen, nzh, cert in CAP:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (ALM, 'historiographic', 'al-Murabitun', '穆拉比通', 1050, 1147, 'The movement\'s own name ("those of the ribat")', '运动之自称（“修道堡之人”）'),
        (ALM, 'alternative', 'al-Mulaththamun', '蒙面者', 1050, 1147, '"The veiled ones", from the Sanhaja litham', '“蒙面者”，因桑哈贾人之面纱而名'),
        (ALH, 'historiographic', 'al-Muwahhidun', '穆瓦希敦', 1121, 1269, 'The movement\'s own name ("those who affirm God\'s unity")', '运动之自称（“认主独一者”）'),
        (ALH, 'historiographic', 'Mu\'minids', '穆敏系', 1130, 1269, 'The ruling house of Abd al-Mu\'min', '阿卜杜勒-穆敏之统治家族'),
        (MAR, 'historiographic', 'Banu Marin', '马林部', 1244, 1465, 'The ruling tribe', '统治部落'),
        (HAF, 'historiographic', 'Banu Hafs', '哈夫斯家族', 1229, 1569, 'After Abu Hafs Umar al-Hintati', '因阿布·哈夫斯·欧麦尔·欣塔提而名'),
        (TLE, 'historiographic', 'Zayyanid dynasty', '扎亚尼王朝', 1235, 1337, 'After Yaghmurasen ibn Zayyan; the enwiki dynasty article', '因雅格穆拉森·伊本·扎扬而名；英文维基王朝条目'),
        (TLE, 'alternative', 'Abd al-Wadids', '阿卜杜勒-瓦德王朝', 1235, 1337, 'After the Abd al-Wad tribe (Bosworth)', '因阿卜杜勒-瓦德部而名（博斯沃思）'),
        (TLE, 'historiographic', 'Zayyanid dynasty', '扎亚尼王朝', 1348, 1352, 'The house restored', '家族复国'),
        (TLE, 'historiographic', 'Zayyanid dynasty', '扎亚尼王朝', 1359, 1556, 'The house restored', '家族复国'),
        (WAT, 'historiographic', 'Banu Wattas', '瓦塔斯家族', 1472, 1549, 'The ruling house', '统治家族'),
        (MFZ, 'historiographic', 'Maghrawid dynasty', '马格拉瓦王朝', 1010, 1069, 'The enwiki redirect title', '英文维基重定向标题'),
        (AZA, 'historiographic', 'Banu al-Azafi', '阿扎菲家族', 1257, 1306, 'The ruling family; the enwiki title', '统治家族；英文维基标题'),
        (BEJ, 'historiographic', 'Hafsids of Béjaïa', '贝贾亚哈夫斯家族', 1285, 1309, 'The enwiki title', '英文维基标题')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
NP = ('no census exists; modern estimates (S291)', '无户口数据；据今人估计（S291）')
cg = lambda en, zh: (f'Cliopatria "{en}"', f'Cliopatria“{zh}”')
G = lambda name, frm, to, a, y: (a, y, 'gis', CLIO, PR, *cg(f'{name}" {frm} to {to}', f'{name}”{frm}—{to}年'))
EA = lambda pid, a, y, en, zh: (a, y, 'estimate', SRC[pid], DI, en, zh)
EST = lambda p, y, en='', zh='': (p, y, 'estimate', POPS, DI, NP[0] + en, NP[1] + zh)
MO = ('; Morocco', '；摩洛哥')
IF = ('; Ifriqiya and the eastern Maghreb', '；伊夫里基亚与东马格里布')
CM = ('; the central Maghreb', '；中马格里布')
MEAS = {}
MEAS[ALM] = [(*G('Almoravid Dynasty', 1056, 1065, 1397.2, 1060), *EST(1.5, 1060, '; the western Sahara, the Sous and the Tafilalt', '；西撒哈拉、苏斯与塔菲拉勒特')),
             (*G('Almoravid Dynasty', 1072, 1084, 1635.8, 1080), *EST(4.0, 1080, '; Morocco, the central Maghreb and the Sahara', '；摩洛哥、中马格里布与撒哈拉')),
             (*G('Almoravid Dynasty', 1094, 1098, 1871.8, 1095), *EST(6.5, 1095, '; with al-Andalus', '；含安达卢斯')),
             (*G('Almoravid Dynasty', 1111, 1125, 1923.8, 1120), *EST(7.0, 1120, '; with al-Andalus to Zaragoza', '；含安达卢斯至萨拉戈萨'))]
MEAS[ALH] = [(*G('Almohad Caliphate', 1139, 1146, 264.9, 1140), *EST(1.5, 1140, '; the Atlas and southern Morocco', '；阿特拉斯与摩洛哥南部')),
             (*G('Almohad Caliphate', 1152, 1168, 664.9, 1160), *EST(6.0, 1160, '; the Maghreb and al-Andalus', '；马格里布与安达卢斯')),
             (*G('Almohad Caliphate', 1169, 1176, 866.0, 1170), *EST(8.0, 1170, '; from the Atlantic to Tripolitania with al-Andalus', '；自大西洋至的黎波里塔尼亚，含安达卢斯')),
             (*G('Almohad Caliphate', 1216, 1219, 887.8, 1218), *EST(7.0, 1218)),
             (*G('Almohad Caliphate', 1236, 1240, 466.8, 1238), *EST(3.5, 1238, MO[0] + ' and the western Maghreb', MO[1] + '与西马格里布')),
             (*EA(ALH, 60, 1255, 'Marrakesh and the south (the Cliopatria layer has 1.2 for 1250–1259 and draws Marinid Morocco under the Almohad name for 1260–1343)',
                  '马拉喀什与南部（Cliopatria图层1250—1259年作0.12万，1260—1343年以穆瓦希德之名绘马林之摩洛哥）'), *EST(1.0, 1255))]
MEAS[MAR] = [(*G('Marinid Sultanate', 1250, 1259, 388.7, 1255), *EST(2.0, 1255, '; northern Morocco', '；摩洛哥北部')),
             (*EA(MAR, 390, 1290, 'Morocco; Cliopatria draws it under the Almohad name for 1260–1343 (388.5)', '摩洛哥；Cliopatria于1260—1343年以穆瓦希德之名绘之（38.85万）'), *EST(3.5, 1290, *MO)),
             (*EA(MAR, 390, 1320, 'Morocco, as in the previous phase', '摩洛哥，同上一阶段'), *EST(3.6, 1320, *MO)),
             (*G('Marinid Sultanate', 1344, 1351, 514.8, 1345), *EST(4.0, 1345, '; Morocco and the central Maghreb before the Black Death', '；黑死病前之摩洛哥与中马格里布')),
             (*G('Marinid Sultanate', 1363, 1414, 388.5, 1390), *EST(2.5, 1390, '; after the plague', '；瘟疫之后')),
             (*G('Marinid Sultanate', 1415, 1462, 388.4, 1440), *EST(2.4, 1440, *MO)),
             (*G('Marinid Sultanate', 1463, 1467, 388.4, 1463), *EST(2.3, 1463, *MO))]
MEAS[HAF] = [(*G('Hafsid Dynasty', 1236, 1293, 224.0, 1250), *EST(2.0, 1250, *IF)),
             (*G('Hafsid Dynasty', 1294, 1343, 224.2, 1300), *EST(1.9, 1300, '; with the Béjaïa branch\'s lands', '；含贝贾亚支系之地')),
             (*G('Hafsid Dynasty', 1294, 1343, 224.2, 1330), *EST(2.1, 1330, *IF)),
             (*G('Hafsid Dynasty', 1344, 1351, 224.3, 1348), *EST(1.6, 1350, '; after the Black Death', '；黑死病之后')),
             (*G('Hafsid Dynasty', 1363, 1452, 224.2, 1400), *EST(1.8, 1400, *IF)),
             (*G('Hafsid Dynasty', 1512, 1520, 222.4, 1515), *EST(1.7, 1515, *IF)),
             (*G('Hafsid Dynasty', 1540, 1551, 222.3, 1545), *EST(1.5, 1545, '; Tunis and the coast under Spanish overlordship', '；西班牙宗主权下之突尼斯与沿海')),
             (*EA(HAF, 30, 1573, 'Tunis and its hinterland', '突尼斯及其腹地'), *EST(0.4, 1573, '; Tunis', '；突尼斯'))]
MEAS[TLE] = [(*G('Zayyanid dynasty', 1236, 1284, 125.8, 1260), *EST(0.8, 1260, *CM)),
             (*G('Zayyanid dynasty', 1285, 1343, 126.2, 1300), *EST(0.9, 1300, *CM)),
             (*EA(TLE, 120, 1350, 'Tlemcen and its hinterland; Cliopatria has no Zayyanid layer for 1344–1362', '特莱姆森及其腹地；Cliopatria于1344—1362年无扎亚尼图层'), *EST(0.6, 1350, '; after the Black Death', '；黑死病之后')),
             (*G('Zayyanid dynasty', 1363, 1506, 126.2, 1370), *EST(0.7, 1370, *CM)),
             (*G('Zayyanid dynasty', 1363, 1506, 126.2, 1410), *EST(0.75, 1410, *CM)),
             (*G('Zayyanid dynasty', 1363, 1506, 126.2, 1470), *EST(0.85, 1470, *CM)),
             (*G('Zayyanid dynasty', 1521, 1551, 125.1, 1530), *EST(0.8, 1530, *CM))]
MEAS[WAT] = [(*G('Wattasid dynasty', 1475, 1491, 386.4, 1480), *EST(2.0, 1480, '; northern and central Morocco', '；摩洛哥北部与中部')),
             (*G('Wattasid dynasty', 1502, 1546, 380.2, 1515), *EST(2.0, 1515, '; the south passing to the Saadians and local lords', '；南部渐归萨阿德与地方领主')),
             (*EA(WAT, 200, 1535, 'northern Morocco after the Saadian conquest of the south (Cliopatria 380.2 draws all Morocco)', '萨阿德征服南部后之摩洛哥北部（Cliopatria 38.02万绘全摩洛哥）'),
              *EST(1.5, 1535, '; northern Morocco', '；摩洛哥北部'))]
MEAS[MFZ] = [(*EA(MFZ, 150, 1040, 'Fez and northern Morocco between the Banu Ifran and the Rif; no Cliopatria layer', '伊夫兰部与里夫之间之非斯与摩洛哥北部；Cliopatria无图层'), *EST(0.8, 1040))]
MEAS[CEU] = [(*G('Taifa of Ceuta', 1072, 1084, 1.4, 1075), *EST(0.03, 1075, '; Ceuta and Tangier', '；休达与丹吉尔'))]
MEAS[AZA] = [(*EA(AZA, 0.5, 1280, 'the city of Ceuta and its peninsula; no Cliopatria layer', '休达城及其半岛；Cliopatria无图层'), *EST(0.025, 1280, '; Ceuta', '；休达'))]
MEAS[BEJ] = [(*EA(BEJ, 60, 1295, 'Béjaïa, Constantine, Algiers and the Zab; no Cliopatria layer', '贝贾亚、君士坦丁、阿尔及尔与扎卜；Cliopatria无图层'), *EST(0.5, 1295))]
MEAS[SHF] = [(*EA(SHF, 30, 1468, 'Fez and its region; no Cliopatria layer', '非斯及其周边；Cliopatria无图层'), *EST(0.3, 1468, '; Fez and its region', '；非斯及其周边'))]
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OURS = set()
for pid_ in ALL:
    for m_ in [r for r in d.t['measures'] if r['scope_id'] == pid_]:
        d.delete_measure(m_['scope_id'], reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, start_precision=kw.pop('sp', ''), end_precision=kw.pop('ep', ''),
                              note_en=nen, note_zh=nzh, source=src, links=links, **kw))
# existing events: Sagrajas marks the Almoravid phase of 1086; the capture of Marrakesh marks the Almohad phase of 1147
d.link_event('E04908', ALM, 'party', PH_, source=SRCA)
d.link_event('E05006', ALH, 'party', PH_, source=SRCA)
d.link_event('E04976', MFZ, 'affected', ST_, source=SRCX)
# the Almoravids
ev('Almoravid conquest of Sijilmasa', '穆拉比特攻取西吉勒马萨', 'evt.invasion', 1055, 1055, [(ALM, 'party', '')],
   'At the call of the town\'s notables Abdallah ibn Yasin\'s army took Sijilmasa and killed the Maghrawa emir Mas\'ud ibn Wanudin; the Almoravids\' first conquest and mint.',
   '应城中长老之请，阿卜杜拉·伊本·亚辛之军取西吉勒马萨，杀马格拉瓦埃米尔马斯乌德·伊本·瓦努丁；穆拉比特之首次征服与首个造币厂。', SRCH, certainty=C)
ev('Almoravid conquest of Fez', '穆拉比特攻取非斯', 'evt.invasion', 1069, 1070, [(ALM, 'party', ''), (MFZ, 'affected', EN_)],
   'Yusuf ibn Tashfin took Fez from the Maghrawa (1069–1070; 1075 in other accounts) after earlier attempts.', '优素福·伊本·塔什芬屡攻之后自马格拉瓦取非斯（1069—1070年；他说1075年）。', SRCX, sp=CI, ep=CI)
ev('Almoravid conquest of Ceuta', '穆拉比特攻取休达', 'evt.invasion', 1078, 1084, [(ALM, 'party', ''), (CEU, 'affected', EN_)],
   'The Almoravids took Tangier and killed Saqut (1078/79); his son al-Izz held Ceuta until it fell (1084).', '穆拉比特取丹吉尔，杀萨古特（1078/79年）；其子伊兹守休达至城陷（1084年）。', SRCX, certainty=DI)
# the Almohads
ev('Proclamation of Ibn Tumart as Mahdi', '伊本·图马特被拥为马赫迪', 'evt.religious', 1121, 1121, [(ALH, 'party', ST_), (ALM, 'affected', '')],
   'Ibn Tumart\'s followers among the Masmuda of the High Atlas recognised him as the Mahdi and rose against the Almoravids.', '上阿特拉斯马斯穆达部之追随者奉伊本·图马特为马赫迪，起而反抗穆拉比特。', SRCA, certainty=C)
ev('Al-Ma\'mun\'s repudiation of the Almohad doctrine', '马蒙废弃穆瓦希德教义', 'evt.religious', 1229, 1230, [(ALH, 'party', PH_)],
   'Having taken Marrakesh with Castilian help, al-Ma\'mun executed the Almohad shaykhs and publicly denied that Ibn Tumart was the Mahdi.', '马蒙借卡斯蒂利亚之助取马拉喀什后，处决穆瓦希德诸谢赫，并公开否认伊本·图马特为马赫迪。', SRCA, certainty=C)
ev('Marinid capture of Marrakesh', '马林攻取马拉喀什', 'evt.siege', 1269, 1269, [(MAR, 'party', PH_), (ALH, 'affected', EN_)],
   'Abu Yusuf Ya\'qub defeated and killed Abu Dabbus and entered Marrakesh (September 1269), ending the Almohad caliphate.', '阿布·优素福·叶尔孤白败杀阿布·达布斯，入马拉喀什（1269年9月），穆瓦希德哈里发国亡。', SRCA, certainty=C)
# the Marinids
ev('Marinid capture of Meknes and Fez', '马林攻取梅克内斯与非斯', 'evt.invasion', 1244, 1248, [(MAR, 'party', ST_), (ALH, 'affected', '')],
   'Abu Yahya took Meknes (1244) and, after the Almohad caliph al-Sa\'id\'s death, Fez (1248), which became the Marinid capital.', '阿布·叶海亚取梅克内斯（1244年），并于穆瓦希德哈里发赛义德死后取非斯（1248年），以为马林之都。', SRCA)
ev('Siege of Tlemcen (1299–1307)', '特莱姆森之围（1299—1307年）', 'evt.siege', 1299, 1307, [(MAR, 'party', ''), (TLE, 'affected', '')],
   'Abu Ya\'qub besieged Tlemcen for eight years from the camp-city of al-Mansura until he was murdered (1307) and his successor withdrew.', '阿布·叶尔孤白自营城曼苏拉围特莱姆森八年，至其遇刺（1307年），继承者撤军。', SRCA, certainty=C)
ev('Marinid conquest of Tlemcen (1337)', '马林征服特莱姆森（1337年）', 'evt.siege', 1335, 1337, [(MAR, 'party', ''), (TLE, 'affected', EN_)],
   'Abu al-Hasan took Tlemcen after a two-year siege (May 1337); Abu Tashufin I and his sons were killed.', '阿布·哈桑围城两年后取特莱姆森（1337年5月）；阿布·塔舒芬一世及其诸子被杀。', SRCA, certainty=C)
ev('Marinid conquest of Ifriqiya (1347)', '马林征服伊夫里基亚（1347年）', 'evt.invasion', 1347, 1350, [(MAR, 'party', ''), (HAF, 'affected', PH_), (TLE, 'party', ST_)],
   'Abu al-Hasan took Tunis (September 1347); the Arab tribes routed him near Kairouan (April 1348), the Zayyanid princes retook Tlemcen and the Hafsids recovered Tunis by 1350.',
   '阿布·哈桑取突尼斯（1347年9月）；阿拉伯部落于凯鲁万附近击溃之（1348年4月），扎亚尼诸王子收复特莱姆森，哈夫斯于1350年前收复突尼斯。', SRCA, certainty=C)
ev('Abu Inan\'s conquest of Tlemcen (1352)', '阿布·伊南征服特莱姆森（1352年）', 'evt.invasion', 1352, 1352, [(MAR, 'party', ''), (TLE, 'affected', EN_)],
   'Abu Inan defeated and killed Abu Sa\'id Uthman II and Abu Thabit and annexed Tlemcen again.', '阿布·伊南败杀阿布·赛义德·奥斯曼二世与阿布·萨比特，再并特莱姆森。', SRCA, certainty=C)
ev('Restoration of Abu Hammu II', '阿布·哈姆二世复国', 'evt.restoration', 1359, 1359, [(TLE, 'party', ST_), (MAR, 'affected', '')],
   'After Abu Inan\'s death Abu Hammu II, with Hafsid and Arab support, entered Tlemcen (February 1359).', '阿布·伊南死后，阿布·哈姆二世得哈夫斯与阿拉伯部落之助入特莱姆森（1359年2月）。', SRCA, certainty=C)
ev('Massacre of the Wattasids (1459)', '屠戮瓦塔斯家族（1459年）', 'evt.coup', 1459, 1459, [(MAR, 'party', PH_)],
   'Abd al-Haqq II threw off the regency and had the Wattasid family killed; Muhammad al-Shaykh and a brother escaped.', '阿卜杜勒-哈克二世摆脱摄政，诛杀瓦塔斯家族；穆罕默德·谢赫与一弟逃脱。', SRCA, certainty=C)
ev('Fez revolt of 1465', '1465年非斯起义', 'evt.revolt', 1465, 1465, [(MAR, 'affected', EN_), (SHF, 'party', ST_)],
   'The people of Fez rose against Abd al-Haqq II and his Jewish vizier Harun ibn Battash, killed the sultan and proclaimed the naqib of the sharifs.', '非斯民众起而反抗阿卜杜勒-哈克二世及其犹太维齐尔哈伦·伊本·巴塔什，杀苏丹，拥谢里夫首领。', SRCA, certainty=C)
ev('Wattasid capture of Fez (1472)', '瓦塔斯攻取非斯（1472年）', 'evt.invasion', 1471, 1472, [(WAT, 'party', ST_), (SHF, 'affected', EN_)],
   'Muhammad al-Shaykh, after a truce with Portugal over Asilah and Tangier (1471), took Fez from the sharif and proclaimed himself sultan.', '穆罕默德·谢赫与葡萄牙就阿西拉与丹吉尔休战（1471年）后，自谢里夫手中取非斯并称苏丹。', SRCA)
# the Hafsids and Béjaïa
ev('Hafsid break with Marrakesh', '哈夫斯与马拉喀什决裂', 'evt.independence', 1229, 1229, [(HAF, 'party', ST_), (ALH, 'affected', '')],
   'Abu Zakariya, governor of Ifriqiya, refused to recognise al-Ma\'mun, who had renounced the Mahdi, and ruled as an independent emir.', '伊夫里基亚总督阿布·扎卡里亚拒绝承认废弃马赫迪之马蒙，以独立埃米尔统治。', SRCA, certainty=C)
ev('Eighth Crusade', '第八次十字军', 'evt.invasion', 1270, 1270, [(HAF, 'affected', ''), ('P00339', 'party', ''), ('P00609', 'party', '')],
   'Louis IX besieged Tunis and died of disease (August 1270); Charles of Anjou made a treaty with al-Mustansir for tribute and trade.', '路易九世围突尼斯，病殁（1270年8月）；安茹的查理与穆斯坦绥尔订纳贡与通商之约。', SRCA, certainty=C)
ev('Usurpation of Ibn Abi Umara', '伊本·阿比·欧马拉篡位', 'evt.coup', 1282, 1284, [(HAF, 'affected', '')],
   'A man claiming to be al-Wathiq\'s son raised the tribes of the south, took Tunis (1283) and killed Abu Ishaq and Abu Faris before Abu Hafs Umar overthrew him (1284).',
   '一自称瓦西格之子者鼓动南方部落，取突尼斯（1283年），杀阿布·伊斯哈格与阿布·法里斯，后为阿布·哈夫斯·欧麦尔所推翻（1284年）。', SRCA)
ev('Secession of Béjaïa (1285)', '贝贾亚分立（1285年）', 'evt.independence', 1285, 1285, [(BEJ, 'party', ST_), (HAF, 'affected', '')],
   'Abu Zakariya, son of Abu Ishaq, was recognised at Béjaïa, Constantine and Algiers while his uncle held Tunis.', '阿布·伊斯哈格之子阿布·扎卡里亚于贝贾亚、君士坦丁与阿尔及尔被承认，其叔据突尼斯。', SRCH, certainty=C)
ev('Reunion of the Hafsid realm (1309)', '哈夫斯国家重归统一（1309年）', 'evt.unification', 1309, 1309, [(BEJ, 'affected', EN_), (HAF, 'party', '')],
   'On Abu Asida\'s death Khalid of Béjaïa defeated the candidate of the Tunis shaykhs and took the throne at Tunis.', '阿布·阿西达卒，贝贾亚之哈立德击败突尼斯诸谢赫之候选人，登突尼斯之位。', SRCH, certainty=C)
ev('Conquest of Tunis (1535)', '攻取突尼斯（1535年）', 'evt.invasion', 1534, 1535, [(HAF, 'affected', PH_), (CAS, 'party', ''), (OTT, 'party', '')],
   'Barbarossa drove al-Hasan from Tunis (August 1534); Charles V took La Goulette and Tunis (July 1535) and restored al-Hasan as his tributary vassal.',
   '巴巴罗萨逐哈桑出突尼斯（1534年8月）；查理五世取拉古莱特与突尼斯（1535年7月），复立哈桑为其纳贡附庸。', SRCA, certainty=C)
ev('Ottoman capture of Tunis (1569)', '奥斯曼攻取突尼斯（1569年）', 'evt.invasion', 1569, 1569, [(HAF, 'affected', EN_), (OTT, 'party', '')],
   'Uluj Ali, beylerbey of Algiers, took Tunis; Ahmad III fled to the Spanish garrison at La Goulette.', '阿尔及尔贝伊勒贝伊乌卢吉·阿里取突尼斯；艾哈迈德三世奔拉古莱特之西班牙驻军。', SRCA, certainty=C)
ev('Conquest of Tunis (1573)', '攻取突尼斯（1573年）', 'evt.invasion', 1573, 1573, [(HAF, 'party', ST_), (CAS, 'party', '')],
   'Don John of Austria retook Tunis and installed Muhammad VI as a Spanish vassal.', '奥地利的唐·胡安收复突尼斯，立穆罕默德六世为西班牙附庸。', SRCA, certainty=C)
ev('Conquest of Tunis (1574)', '攻取突尼斯（1574年）', 'evt.invasion', 1574, 1574, [(HAF, 'affected', EN_), (OTT, 'party', '')],
   'Sinan Pasha and Uluj Ali took La Goulette and Tunis (September 1574) and carried Muhammad VI to Istanbul.', '锡南帕夏与乌卢吉·阿里取拉古莱特与突尼斯（1574年9月），押穆罕默德六世至伊斯坦布尔。', SRCA, certainty=C)
# Tlemcen
ev('Independence of Tlemcen', '特莱姆森自立', 'evt.independence', 1235, 1236, [(TLE, 'party', ST_), (ALH, 'affected', '')],
   'Yaghmurasen ibn Zayyan, chief of the Abd al-Wad and Almohad governor of Tlemcen, ruled in his own right.', '阿卜杜勒-瓦德部首领、穆瓦希德之特莱姆森总督雅格穆拉森·伊本·扎扬自主统治。', SRCA, certainty=C)
ev('Spanish conquest of Oran', '西班牙攻取奥兰', 'evt.invasion', 1509, 1509, [(TLE, 'affected', ''), (CAS, 'party', '')],
   'Cardinal Cisneros\'s expedition took Oran (May 1509); Tlemcen became a tributary of Spain (1512).', '西斯内罗斯枢机之远征取奥兰（1509年5月）；特莱姆森成为西班牙之纳贡者（1512年）。', SRCA, certainty=C)
ev('Ottoman annexation of Tlemcen', '奥斯曼兼并特莱姆森', 'evt.annexation', 1554, 1556, [(TLE, 'affected', EN_), (OTT, 'party', '')],
   'The beylerbeys of Algiers deposed al-Hasan and annexed Tlemcen (1555–1556; Salah Re\'is and Hasan Pasha).', '阿尔及尔之贝伊勒贝伊废哈桑，兼并特莱姆森（1555—1556年；萨利赫·雷斯与哈桑帕夏）。', SRCA)
# the Wattasids
ev('Saadian capture of Fez (1549)', '萨阿德攻取非斯（1549年）', 'evt.invasion', 1549, 1549, [(WAT, 'affected', EN_), (SAA, 'party', '')],
   'Mohammed al-Shaykh the Saadian took Fez after a long siege (January 1549); Ahmad and his family were taken to Marrakesh.', '萨阿德之穆罕默德·谢赫久围后取非斯（1549年1月）；艾哈迈德及其家族被押往马拉喀什。', SRCA, certainty=C)
ev('Battle of Tadla', '塔德拉之战', 'evt.battle', 1554, 1554, [(SAA, 'party', ''), (OTT, 'party', '')],
   'Mohammed al-Shaykh defeated and killed Abu Hassun, whom the Ottomans of Algiers had restored at Fez (September 1554).', '穆罕默德·谢赫击败并杀死阿尔及尔奥斯曼人于非斯所复立之阿布·哈松（1554年9月）。', SRCA, certainty=C)
# Fez, Ceuta
ev('Banu Ifran occupation of Fez', '伊夫兰部占领非斯', 'evt.invasion', 1033, 1038, [(MFZ, 'affected', '')],
   'Abu al-Kamal Tamim of the Banu Ifran took Fez from Hamama, who held the east and retook the city (1037–1038).', '伊夫兰部之阿布·卡马勒·塔米姆自哈马马手中取非斯，后者据东部而收复该城（1037—1038年）。', SRCX)
ev('Saqut\'s seizure of Ceuta', '萨古特夺取休达', 'evt.independence', 1061, 1061, [(CEU, 'party', ST_)],
   'Saqut al-Barghawati, the Hammudid governor, took power in Ceuta and Tangier in his own name.', '哈穆德家族之总督萨古特·巴尔加瓦提以己名掌休达与丹吉尔之权。', SRCX, sp=CI, ep=CI)
ev('Azafid seizure of Ceuta', '阿扎菲夺取休达', 'evt.independence', 1256, 1257, [(AZA, 'party', ST_), (ALH, 'affected', '')],
   'The faqih Abu al-Qasim al-Azafi expelled the governor of the Almohad caliph al-Murtada and ruled the city.', '法学家阿布·卡西姆·阿扎菲逐穆瓦希德哈里发穆尔塔达之总督而治城。', SRCX)
ev('Nasrid capture of Ceuta (1306)', '纳斯尔攻取休达（1306年）', 'evt.invasion', 1306, 1306, [(AZA, 'affected', EN_), (GRA, 'party', '')],
   'A fleet of Muhammad III of Granada took Ceuta and sent the Azafids to Granada (May 1306); Granada handed the city to the Marinids in 1309.',
   '格拉纳达穆罕默德三世之舰队取休达，送阿扎菲家族至格拉纳达（1306年5月）；1309年格拉纳达以城交予马林。', SRCX, certainty=C)

# ------------------------------------------------------------------ 8. records (exclusions.csv)
X_NEW = []
def X(**kw):
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    X_NEW.append(d.add_exclusion(region_id='reg.north_africa', **kw))
X(name_en='Banu Marin chiefs before the emirate of Fez (1215–1244)', name_zh='非斯埃米尔国之前之马林部首领（1215—1244年）', start=1215, end=1244, outcome='non_polity',
  related_polity_id=MAR, source=SRCA,
  reason_en='Tested (S291 D1 a): Abd al-Haqq I, Uthman I and Muhammad I led the Banu Marin, nomads who taxed and raided the farming districts of the '
  'Almohad north from 1215; they were driven out in 1217 and held no town until Meknes (1244). Enwiki lists them as "emirs of Taza" and Bosworth '
  'starts the Marinids in 1217, but a tribal leadership without a fixed seat or government is the C037 reading (X1170); P00587 starts in 1244',
  reason_zh='检验（S291 D1 a）：阿卜杜勒-哈克一世、奥斯曼一世与穆罕默德一世统领马林部，此游牧部族自1215年起向穆瓦希德北部农耕地区征税并劫掠；1217年被逐，至梅克内斯（1244年）前未据一城。'
  '英文维基列为“塔扎埃米尔”，博斯沃思以1217年为马林之始，然无固定驻地与政府之部落领导属C037读法（X1170）；P00587始于1244年')
X(name_en='Maghrawa governorship of Fez for Córdoba (988–1010)', name_zh='马格拉瓦家族为科尔多瓦统治非斯之总督时期（988—1010年）', start=988, end=1010, outcome='i1',
  related_polity_id=MFZ, source=SRCX,
  reason_en='Tested (S291 D7 a): al-Mansur appointed Ziri ibn Atiyya amir of the Maghreb (987), deposed him after his revolt (997–998) and confirmed his '
  'son al-Mu\'izz (1002–1006); the khutba was read for the Umayyad caliph. Kept as a Cordoban governorship under the reading applied to the Zirids '
  '(S290 D1 a); the case joins the Stage 3 close item on hereditary governors (S196 D1)',
  reason_zh='检验（S291 D7 a）：曼苏尔任齐里·伊本·阿蒂亚为马格里布埃米尔（987年），其起事（997—998年）后废之，并确认其子穆伊兹（1002—1006年）；呼图白为倭马亚哈里发而诵。'
  '依适用于齐里王朝之读法（S290 D1 a）视为科尔多瓦之总督时期；本案列入第三阶段收尾之世袭总督事项（S196 D1）')
X(name_en='Banu Ifran emirates of Tlemcen, Salé and Tadla (c. 955–1066)', name_zh='特莱姆森、萨累与塔德拉之伊夫兰部埃米尔国（约955—1066年）', start=955, end=1066, outcome='defer',
  source=SRCX,
  reason_en='Tested (S284 C045, moved to B7 by S289 §4): after Ya\'la ibn Muhammad was killed (954), branches of the Banu Ifran ruled Tlemcen, Tadla and '
  'Salé, took Fez in 993 and 1033–1038 and fought the Barghawata; Abu Soda was killed by the Hammadids (1058) and the Almoravids took Tlemcen (1066). '
  'They would likely pass I1–I3 for their Salé branch, but no dated ruler list exists (Yaddu, Tamim and Abu Soda are named without reigns): deferred '
  'to the Stage 3 close for a list',
  reason_zh='检验（S284 C045，S289 §4移至B7）：叶阿拉·伊本·穆罕默德被杀（954年）后，伊夫兰部诸支统治特莱姆森、塔德拉与萨累，于993年及1033—1038年取非斯，并与巴尔加瓦塔作战；'
  '阿布·索达为哈马德所杀（1058年），穆拉比特取特莱姆森（1066年）。其萨累一支或可通过I1—I3，然无纪年统治者列表（亚杜、塔米姆与阿布·索达有名无纪年）：暂缓至第三阶段收尾时觅列表')
X(name_en='Maghrawa emirate of Sijilmasa (976–1055)', name_zh='西吉勒马萨之马格拉瓦埃米尔国（976—1055年）', start=976, end=1055, outcome='defer', source=SRCX,
  reason_en='Tested (S284 C040 and C045): Khazrun ibn Fulful took Sijilmasa from the Midrarids (976–77) under Cordoban appointment, and his descendants '
  'ruled it, later declaring independence, until the Almoravids killed Mas\'ud ibn Wanudin (1055). The house probably passes I1 after the Fitna, but '
  'only the founder and the last emir are named: deferred to the Stage 3 close for a dated list; P02239 ends in 976',
  reason_zh='检验（S284 C040与C045）：哈兹伦·伊本·富勒富勒受科尔多瓦任命自米德拉尔家族手中取西吉勒马萨（976—77年），其后裔统治之，后宣布独立，至穆拉比特杀马斯乌德·伊本·'
  '瓦努丁（1055年）。该家族于内乱后或可通过I1，然仅创立者与末代埃米尔有名：暂缓至第三阶段收尾时觅纪年列表；P02239止于976年')
X(name_en='Nekor after the Banu Salih (c. 1015–1080)', name_zh='萨利赫家族之后之内库尔（约1015—1080年）', start=1015, end=1080, outcome='i4', related_polity_id=NEK, source=SRCX,
  reason_en='Tested (S284 C045): after the Banu Salih (to c. 1015) the Rif town of Nekor passed to the Azdaja and other Zenata lords until Yusuf ibn '
  'Tashfin destroyed it (1080); no ruler or succession is recorded for these years (I4; the S227 reading). P00302 ends c. 1015',
  reason_zh='检验（S284 C045）：萨利赫家族（至约1015年）之后，里夫之内库尔城归阿兹达贾部及其他泽纳塔领主，至优素福·伊本·塔什芬毁之（1080年）；此期间无统治者或继承之记载'
  '（I4；S227读法）。P00302止于约1015年')
X(name_en='Banu Ghaniya in Ifriqiya (1184–1237)', name_zh='伊夫里基亚之加尼亚家族（1184—1237年）', start=1184, end=1237, outcome='i3', related_polity_id=BGH, source=SRCH,
  reason_en='Tested (S291 D8 a; S284 C053): Ali ibn Ishaq left Majorca (1184), took Béjaïa, Algiers and Constantine and fought with the Arab tribes and '
  'Saladin\'s Turkmen in the Jarid and Tripolitania; his brother Yahya held Tunis and Mahdia (1203–1205) until al-Nasir\'s campaign, was beaten by the '
  'Hafsid governors (1209) and driven from Ifriqiya (1226), raiding until his death (1235–1237). A war of reconquest in the Almoravid name whose hold '
  'on towns changed with each campaign, without a capital or administration of its own: i3 (the Abu Yazid reading, S289). The Balearic emirate '
  '(P01421) is a polity to 1203',
  reason_zh='检验（S291 D8 a；S284 C053）：阿里·伊本·伊斯哈格离马略卡（1184年），取贝贾亚、阿尔及尔与君士坦丁，与阿拉伯部落及萨拉丁之土库曼人战于杰里德与的黎波里塔尼亚；'
  '其弟叶海亚据突尼斯与马赫迪耶（1203—1205年）至纳西尔出征，为哈夫斯总督所败（1209年），逐出伊夫里基亚（1226年），劫掠至其卒（1235—1237年）。以穆拉比特之名之复国战争，'
  '据城随战事而变，无自有都城与行政：i3（阿布·叶齐德读法，S289）。巴利阿里埃米尔国（P01421）至1203年为政权')
X(name_en='Later Azafid Ceuta under the Marinids (1311–1327)', name_zh='马林治下之后期阿扎菲休达（1311—1327年）', start=1311, end=1327, outcome='i1', related_polity_id=AZA, source=SRCX,
  reason_en='Tested (S291 D6 a): Granada returned Ceuta to the Marinids (1309), who made Yahya al-Azafi governor (1311); he and his son Abu al-Qasim '
  'Muhammad held it to 1327/28, when the Marinids took direct rule. Spanish Wikipedia counts an independence from 1315 (Yahya allied with Granada and '
  'besieged Gibraltar, 1316); enwiki calls him the Marinid governor. A governorship granted by Fez: i1; P02246 ends in 1306',
  reason_zh='检验（S291 D6 a）：格拉纳达以休达归马林（1309年），马林以叶海亚·阿扎菲为总督（1311年）；其与其子阿布·卡西姆·穆罕默德据之至1327/28年马林直辖。西文维基以1315年起'
  '为独立（叶海亚联格拉纳达围直布罗陀，1316年）；英文维基称其为马林总督。非斯所授之总督职：i1；P02246止于1306年')
X(name_en='Later Hafsid emirs of Béjaïa and Constantine (c. 1500–1510)', name_zh='后期贝贾亚与君士坦丁之哈夫斯埃米尔（约1500—1510年）', start=1500, end=1510, outcome='i4',
  related_polity_id=BEJ, source=SRCH,
  reason_en='Tested (S291 D2 a): Leo Africanus and al-Marini report emirs of Béjaïa, Constantine and Annaba independent of Tunis on the eve of the Spanish '
  'capture of Béjaïa (1510); one emir is named (Abu al-Abbas Abd al-Aziz) and no succession or dates are recorded (I4). The earlier breaks (1309–1318, '
  '1352–1370, 1436–1452) are claimants\' years or appanages inside P00578 (S284 R3 a)',
  reason_zh='检验（S291 D2 a）：利奥·阿非利加努斯与马里尼记西班牙攻取贝贾亚（1510年）前夕贝贾亚、君士坦丁与安纳巴之埃米尔独立于突尼斯；仅一埃米尔有名（阿布·阿拔斯·'
  '阿卜杜勒-阿齐兹），无继承与年代之记载（I4）。此前之分立（1309—1318、1352—1370、1436—1452年）为P00578中之争位者年代或封地（S284 R3 a）')
for nm, nz, s_, e_, en, zh in [
        ('Principality of Debdou (1430–1563)', '代布杜公国（1430—1563年）', 1430, 1563,
         'Tested (S291 D9 a; S284 C060): the Wartajin house, kin of the Marinids, governed Debdou as a march against Tlemcen from 1430; Muhammad ibn Ahmad, '
         'besieged by the Wattasid Muhammad al-Shaykh, was confirmed as viceroy (c. 1485) and the house became a Saadian tributary before Abdallah '
         'al-Ghalib annexed it (1563). Enwiki calls it "an autonomous hereditary viceroyalty"; the emirs kept the sultan of Fez in the khutba and took '
         'office by his appointment: hereditary governors (I1), joining the Stage 3 close item (S196 D1)',
         '检验（S291 D9 a；S284 C060）：马林族亲瓦尔塔津家族自1430年起治代布杜，为对特莱姆森之边区；穆罕默德·伊本·艾哈迈德为瓦塔斯穆罕默德·谢赫所围后受确认为总督'
         '（约1485年），家族后为萨阿德之纳贡者，至阿卜杜拉·加利卜兼并之（1563年）。英文维基称其为“自治之世袭总督辖区”；诸埃米尔于呼图白中奉非斯苏丹并由其任命：世袭总督'
         '（I1），列入第三阶段收尾事项（S196 D1）'),
        ('Chefchaouen under the Banu Rashid (1471–1561)', '拉希德家族治下之舍夫沙万（1471—1561年）', 1471, 1561,
         'Tested (S291 D9 a; S284 C060): the sharif Ali ibn Rashid founded Chefchaouen as a jihad fortress against the Portuguese (1471) and led the '
         'mujahideen of the north-west; his sons held it, one of them a Wattasid vizier, until the Saadians took it (1561). Lords who recognised the '
         'Wattasid sultans and married into their house: hereditary governors (I1), joining the Stage 3 close item (S196 D1)',
         '检验（S291 D9 a；S284 C060）：谢里夫阿里·伊本·拉希德建舍夫沙万为抗葡萄牙之圣战堡垒（1471年），统领西北之圣战者；其诸子据之，其一为瓦塔斯维齐尔，至萨阿德取之'
         '（1561年）。承认瓦塔斯苏丹并与其家族联姻之领主：世袭总督（I1），列入第三阶段收尾事项（S196 D1）'),
        ('Tetouan under the Mandari and Sayyida al-Hurra (c. 1490–1542)', '曼达里家族与赛义达·胡拉治下之得土安（约1490—1542年）', 1490, 1542,
         'Tested (S291 D9 a; S284 C060): the Granadan captain Ali al-Mandri refounded Tetouan with refugees (c. 1491) and put himself at the service of '
         'Ali ibn Rashid; his successor al-Mandri II and then his widow Sayyida al-Hurra (1515 or 1540–1542) governed it and raided the Strait. She married '
         'the Wattasid sultan Ahmad (1541) and was removed (1542). A governorship under the lords of Chefchaouen and the sultans of Fez (I1)',
         '检验（S291 D9 a；S284 C060）：格拉纳达将领阿里·曼达里率难民重建得土安（约1491年），并投效阿里·伊本·拉希德；其继承者曼达里二世及其遗孀赛义达·胡拉（1515或1540—1542年）'
         '治之并劫掠海峡。其嫁瓦塔斯苏丹艾哈迈德（1541年），后被废（1542年）。舍夫沙万领主与非斯苏丹治下之总督职（I1）')]:
    X(name_en=nm, name_zh=nz, start=s_, end=e_, outcome='i1', related_polity_id=WAT, source=SRCH, reason_en=en, reason_zh=zh)
X(name_en='Hintata emirs of Marrakesh (c. 1450–1525)', name_zh='马拉喀什之欣塔塔埃米尔（约1450—1525年）', start=1450, end=1525, outcome='defer', related_polity_id=WAT, source=SRCH,
  reason_en='Tested (S284 C060): the Awlad Yunus of the Hintata, governors of the south for the Marinids from 1360, became "kings of Marrakesh" as Fez '
  'declined, dealt with the Portuguese of Safi and Azemmour and held the city until the Saadians killed Muhammad ibn al-Nasir Bu-Shantuf (1525). They '
  'probably pass I1 in the later 15th century, but only the last emir is named with a date: deferred to the Stage 3 close for a dated list',
  reason_zh='检验（S284 C060）：欣塔塔部之优努斯家族自1360年起为马林治理南方，非斯衰落后成为“马拉喀什之王”，与萨菲及阿宰穆尔之葡萄牙人交涉，据城至萨阿德杀穆罕默德·伊本·'
  '纳西尔·布尚图夫（1525年）。其于15世纪后期或可通过I1，然仅末代埃米尔有名有年：暂缓至第三阶段收尾时觅纪年列表')
X(name_en='Abu Hassun\'s restoration at Fez (1554)', name_zh='阿布·哈松于非斯之复辟（1554年）', start=1554, end=1554, outcome='i3', related_polity_id=WAT, source=SRCA,
  start_precision='', end_precision='',
  reason_en='Tested (S291 D4 a): Ali Abu Hassun, the Wattasid regent in exile, took Fez with the Ottoman troops of Salah Re\'is (January 1554) as an '
  'Ottoman vassal and was killed by the Saadians at Tadla (September 1554). A restoration held for eight months: i3; P00740 ends in 1549',
  reason_zh='检验（S291 D4 a）：流亡之瓦塔斯摄政阿里·阿布·哈松借萨利赫·雷斯之奥斯曼军取非斯（1554年1月），为奥斯曼附庸，同年9月于塔德拉为萨阿德所杀。据城八个月之复辟：'
  'i3；P00740止于1549年')

# ------------------------------------------------------------------ 9. relations; administrations (W10)
d.delete_relation(MAR, WAT, 'succeeded_by', '', reason='S291 D3 a: the Idrisid sharifs of Fez (1465–1472) lie between the two houses', source=SRCA)
d.delete_relation(WAT, SAA, 'succeeded_by', '1554', reason='S291 D4 a: the Wattasids end with the Saadian capture of Fez (1549); re-added with that year', source=SRCA)
for f_, t_, typ, s_, e_, cert, nen, nzh in [
        (MFZ, ALM, 'merged_into', 1069, '', PR, 'The Almoravids took Fez', '穆拉比特取非斯'),
        (CEU, ALM, 'merged_into', 1084, '', DI, 'The Almoravids took Ceuta', '穆拉比特取休达'),
        (HAF, ALH, 'split_from', 1229, '', C, 'Abu Zakariya broke with Marrakesh', '阿布·扎卡里亚与马拉喀什决裂'),
        (TLE, ALH, 'split_from', 1235, '', C, 'Yaghmurasen ruled Tlemcen in his own right', '雅格穆拉森自主统治特莱姆森'),
        (AZA, ALH, 'split_from', 1257, '', PR, 'The Azafids expelled the Almohad governor', '阿扎菲家族逐穆瓦希德总督'),
        (AZA, GRA, 'merged_into', 1306, '', C, 'A Nasrid fleet took Ceuta', '纳斯尔舰队取休达'),
        (BEJ, HAF, 'split_from', 1285, '', C, 'The branch of Abu Ishaq\'s son held Béjaïa beside Tunis', '阿布·伊斯哈格之子一支于突尼斯之外据贝贾亚'),
        (BEJ, HAF, 'merged_into', 1309, '', C, 'Khalid took the throne at Tunis and reunited the realm', '哈立德登突尼斯之位，重归统一'),
        (MAR, SHF, 'succeeded_by', 1465, '', C, 'The Fez revolt proclaimed the naqib of the sharifs', '非斯起义拥谢里夫首领'),
        (SHF, WAT, 'succeeded_by', 1472, '', C, 'Muhammad al-Shaykh took Fez', '穆罕默德·谢赫取非斯'),
        (WAT, SAA, 'succeeded_by', 1549, '', C, 'The Saadians took Fez', '萨阿德取非斯'),
        (HAF, CAS, 'vassal_of', 1535, 1569, C, 'Tribute and the Spanish garrison at La Goulette (the Rus model: throne and administration kept)', '纳贡与拉古莱特之西班牙驻军（罗斯模式：保有王位与行政）'),
        (HAF, CAS, 'vassal_of', 1573, 1574, C, 'Muhammad VI installed by Don John of Austria', '穆罕默德六世为奥地利的唐·胡安所立'),
        (HAF, OTT, 'merged_into', 1574, '', C, 'Sinan Pasha took Tunis', '锡南帕夏取突尼斯'),
        (TLE, CAS, 'vassal_of', 1512, 1543, PR, 'Tribute to Ferdinand II and his successors after the fall of Oran', '奥兰陷落后向斐迪南二世及其继承者纳贡'),
        (TLE, OTT, 'vassal_of', 1544, 1556, PR, 'Abu Zayyan Ahmad and al-Hasan as vassals of the Ottomans of Algiers', '阿布·扎扬·艾哈迈德与哈桑为阿尔及尔奥斯曼人之附庸'),
        (TLE, OTT, 'merged_into', 1556, '', C, 'The beylerbeys of Algiers annexed Tlemcen', '阿尔及尔之贝伊勒贝伊兼并特莱姆森')]:
    d.add_relation(f_, t_, typ, start=s_, end=e_, certainty=cert, source=SRC[f_], note_en=nen, note_zh=nzh)
ADM = []
for nm, nz, typ, s_, e_, ids, nat, cc, cert, nen, nzh, src in [
        ('Marinid Tlemcen (1337–1348)', '马林治下之特莱姆森（1337—1348年）', 'military_occupation', 1337, 1348, MAR, TLE, 'DZA', C,
         'Tlemcen and the central Maghreb under Abu al-Hasan\'s governors from the conquest of May 1337 until the Zayyanid princes retook the city after Kairouan (1348).',
         '自1337年5月征服至凯鲁万之战后扎亚尼诸王子收复该城（1348年），阿布·哈桑之总督治下之特莱姆森与中马格里布。', SRCA),
        ('Marinid Tlemcen (1352–1359)', '马林治下之特莱姆森（1352—1359年）', 'military_occupation', 1352, 1359, MAR, TLE, 'DZA', C,
         'Tlemcen under Abu Inan\'s governors from the second conquest until Abu Hammu II\'s restoration (1359).', '自第二次征服至阿布·哈姆二世复国（1359年），阿布·伊南之总督治下之特莱姆森。', SRCA),
        ('Ottoman Tunis (1569–1573)', '奥斯曼治下之突尼斯（1569—1573年）', 'military_occupation', 1569, 1573, OTT, HAF, 'TUN', C,
         'Tunis under a garrison and governor left by Uluj Ali, beylerbey of Algiers, while the Spanish held La Goulette, until Don John retook the city (1573).',
         '阿尔及尔贝伊勒贝伊乌卢吉·阿里所留驻军与总督治下之突尼斯，西班牙人据拉古莱特，至唐·胡安收复该城（1573年）。', SRCA),
        ('Portuguese North Africa (1415–1769)', '葡属北非（1415—1769年）', 'colony', 1415, 1769, POR, '', 'ESP;MAR', C,
         'Ceuta (1415, to Spain in 1640/1668), Ksar es-Seghir (1458), Asilah and Tangier (1471), Safi, Azemmour, Agadir and Mazagan under captains appointed by the Portuguese crown, '
         'most abandoned by 1550; Tangier passed to England (1661) and Mazagan was evacuated (1769) (X1173).',
         '休达（1415年，1640/1668年归西班牙）、小堡（1458年）、阿西拉与丹吉尔（1471年）、萨菲、阿宰穆尔、阿加迪尔与马扎甘，由葡萄牙王室任命之长官治理，多于1550年前放弃；'
         '丹吉尔归英格兰（1661年），马扎甘撤离（1769年）（X1173）。', SRCA),
        ('Spanish presidios of the Maghreb (1497–1792)', '西班牙之马格里布要塞（1497—1792年）', 'colony', 1497, 1792, CAS, '', 'ESP;MAR;DZA;LBY;TUN', C,
         'Melilla (1497), Mers el-Kébir (1505), the Peñón de Vélez (1508–1522), Oran (1509–1708, 1732–1792), Béjaïa (1510–1555), Tripoli (1510–1530), the Peñón of Algiers '
         '(1510–1529) and La Goulette (1535–1574) under governors appointed by the Spanish crown (X1173).',
         '梅利利亚（1497年）、凯比尔港（1505年）、贝莱斯礁堡（1508—1522年）、奥兰（1509—1708年、1732—1792年）、贝贾亚（1510—1555年）、的黎波里（1510—1530年）、阿尔及尔礁堡'
         '（1510—1529年）与拉古莱特（1535—1574年），由西班牙王室任命之总督治理（X1173）。', SRCA)]:
    kw = dict(name_zh=nz, end=e_, start_precision='', certainty=cert, present_day_codes=cc, note_en=nen, note_zh=nzh)
    if nat:
        kw['native_polity_id'] = nat
    ADM.append(d.add_administration(name_en=nm, type=typ, start=s_, admin_polity_ids=ids, source=src, **kw))

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags (§7c): none attested
for pid_, name, rel_, q, nen, nzh in [
        (ALM, 'Almoravid Dynasty', 'same', 'Q75613', 'Snapshots 1056 to 1205 (1,397.2 to 1,923.8 thousand km²; 421.3 for 1139–1151; 6.9 for 1152–1205, the Balearics of the Banu Ghaniya); the data has c. 1050–1147 (date_check)',
         '快照1056—1205年（139.72万至192.38万平方公里；1139—1151年作42.13万；1152—1205年作0.69万，即加尼亚家族之巴利阿里）；本数据为约1050—1147年（date_check）'),
        (ALH, 'Almohad Caliphate', 'same', 'Q199688', 'Snapshots 1139 to 1343 (264.9 to 949.0 thousand km²); the 1260–1343 snapshots (388.5) draw Marinid Morocco under the Almohad name; the data has 1121–1269 (date_check)',
         '快照1139—1343年（26.49万至94.90万平方公里）；1260—1343年之快照（38.85万）以穆瓦希德之名绘马林之摩洛哥；本数据为1121—1269年（date_check）'),
        (MAR, 'Marinid Sultanate', 'same', 'Q582861', 'Snapshots 1250–1259 and 1344–1467 (388.4 to 737.9 thousand km²); the data has 1244–1465 (date_check)',
         '快照1250—1259年与1344—1467年（38.84万至73.79万平方公里）；本数据为1244—1465年（date_check）'),
        (HAF, 'Hafsid Dynasty', 'same', 'Q752662', 'Snapshots 1236 to 1571 (224.0 to 88.1 thousand km², no snapshot for 1352–1362); the data has 1229–1569 and 1573–1574 (date_check)',
         '快照1236—1571年（22.40万至8.81万平方公里，1352—1362年无快照）；本数据为1229—1569年与1573—1574年（date_check）'),
        (TLE, 'Zayyanid dynasty', 'same', 'Q307697', 'Snapshots 1236–1343 and 1363–1555 (124.1 to 126.2 thousand km²); the data has 1235–1337, 1348–1352 and 1359–1556 (date_check)',
         '快照1236—1343年与1363—1555年（12.41万至12.62万平方公里）；本数据为1235—1337年、1348—1352年与1359—1556年（date_check）'),
        (WAT, 'Wattasid dynasty', 'same', 'Q970799', 'Snapshots 1468 to 1555 (380.2 to 388.3 thousand km², all Morocco); the data has 1472–1549 (date_check)',
         '快照1468—1555年（38.02万至38.83万平方公里，全摩洛哥）；本数据为1472—1549年（date_check）'),
        (CEU, 'Taifa of Ceuta', 'same', 'Q5947557', 'Snapshots 1066 to 1084 (1.5 and 1.4 thousand km²); the data has c. 1061–1084 (date_check). The A7 sheet matched this layer to Dénia (P00449), wrongly',
         '快照1066—1084年（0.15万与0.14万平方公里）；本数据为约1061—1084年（date_check）。A7表误将此图层配至德尼亚（P00449）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# No anchor in the batch; compared with the Fatimid, Zirid and Hammadid phases graded in S290 and the Nasrid and taifa phases graded in G11.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
IT = g('C', 'Medieval Maghrebi farming, irrigation and building.', '中世纪马格里布之农耕、灌溉与营建。')
AT = g('B', 'Andalusi-Maghrebi building, paper and craft production.', '安达卢斯—马格里布之营建、造纸与手工业。')
RT = {
  ALM: [CC(g('B', 'Control of the Saharan gold road through Sijilmasa.', '经西吉勒马萨掌控撒哈拉黄金之路。'), g('B', 'Took Sijilmasa, Aoudaghost and Aghmat.', '取西吉勒马萨、奥达戈斯特与阿格马特。'),
           L('a reform movement.', '一改革运动。'), IT, g('C', 'Tribal chiefs under a preacher.', '宣教者指导下之部落首领。'), g('C', 'Wars with the Barghawata.', '与巴尔加瓦塔之战。')),
        CC(g('A', 'Almoravid gold dinars and the trans-Saharan trade.', '穆拉比特金第纳尔与跨撒哈拉贸易。'), g('A', 'Conquered Morocco and the central Maghreb.', '征服摩洛哥与中马格里布。'),
           g('B', 'Marrakesh founded.', '营建马拉喀什。'), IT, g('B', 'A unified emirate under Yusuf.', '优素福治下之统一埃米尔国。'), OR),
        CC(g('A', 'Gold coinage across the western Mediterranean.', '金币流通于西地中海。'), g('S', 'Sagrajas; the taifas annexed.', '萨格拉哈斯之战；并吞诸泰法。'),
           g('A', 'Andalusi culture spread to the Maghreb.', '安达卢斯文化传入马格里布。'), AT, g('B', 'Governors and Maliki jurists over two continents.', '两大洲之总督与马利基法学家。'), g('B', 'Order restored in al-Andalus.', '安达卢斯恢复秩序。')),
        CC(g('A', 'Prosperous cities of the Maghreb and al-Andalus.', '马格里布与安达卢斯之繁荣城市。'), g('B', 'Uclés won; Zaragoza and the Almohad war lost.', '胜于乌克莱斯；失萨拉戈萨并败于穆瓦希德。'),
           g('A', 'The Qubba Ba\'adiyyin and the Qarawiyyin enlarged.', '巴迪因穹顶与卡鲁因清真寺之扩建。'), AT, g('C', 'Revolts in al-Andalus and the south.', '安达卢斯与南方之叛乱。'), g('C', 'War and rebellion after 1121.', '1121年后之战争与叛乱。'))],
  ALH: [CC(L('a mountain movement.', '一山地运动。'), g('B', 'Held the Atlas against the Almoravids.', '于阿特拉斯抵御穆拉比特。'), g('B', 'Ibn Tumart\'s doctrine in Berber and Arabic.', '伊本·图马特以柏柏尔语与阿拉伯语所述之教义。'),
           IT, g('B', 'The Mahdi\'s councils and hierarchy.', '马赫迪之议事会与等级。'), g('C', 'War and purges of the tribes.', '战争与部落之清洗。')),
        CC(g('B', 'Revenue from three regions.', '三区之财赋。'), g('A', 'Conquered Morocco, al-Andalus and Ifriqiya.', '征服摩洛哥、安达卢斯与伊夫里基亚。'), g('B', 'Kutubiyya mosque begun.', '始建库图比亚清真寺。'),
           AT, g('A', 'A land survey and a trained Almohad elite.', '土地清丈与受训之穆瓦希德精英。'), g('C', 'Massacres in the conquered towns.', '被征服诸城之屠戮。')),
        CC(g('A', 'Mediterranean trade with Genoa and Pisa.', '与热那亚及比萨之地中海贸易。'), g('A', 'Alarcos won; Las Navas lost.', '胜于阿拉尔科斯；败于拉斯纳瓦斯。'),
           g('S', 'Ibn Rushd, Ibn Tufayl and the Giralda.', '伊本·鲁世德、伊本·图斐利与吉拉尔达塔。'), g('A', 'Monumental building and astronomy at Seville and Marrakesh.', '塞维利亚与马拉喀什之宏伟营建与天文学。'),
           g('A', 'An empire from the Atlantic to Tripolitania.', '自大西洋至的黎波里塔尼亚之帝国。'), g('B', 'Order in the core lands.', '核心地区之秩序。')),
        CC(g('C', 'Revenue lost with al-Andalus.', '随安达卢斯而失财赋。'), g('C', 'Marinid raids and civil war.', '马林劫掠与内战。'), g('B', 'Almohad learning continued.', '穆瓦希德学术延续。'), AT,
           g('D', 'Boy caliphs and rival claimants.', '幼主与对立之争位者。'), g('C', 'Succession wars.', '继承之战。')),
        CC(g('C', 'A reduced Moroccan revenue.', '缩小之摩洛哥财赋。'), g('C', 'Rival caliphs; Castilian mercenaries.', '对立之哈里发；卡斯蒂利亚雇佣兵。'), g('C', 'The doctrine repudiated.', '教义被废弃。'), IT,
           g('D', 'Secessions of Tunis and Tlemcen.', '突尼斯与特莱姆森之分立。'), g('C', 'Purges of the shaykhs.', '对诸谢赫之清洗。')),
        CC(L('a regional remnant.', '一地区残余。'), g('D', 'Lost to the Marinids.', '败于马林。'), L('few records.', '记载甚少。'), IT, g('D', 'Marrakesh and its region only.', '仅余马拉喀什及其周边。'), OR)],
  MAR: [CC(g('C', 'Taxes on the northern plains.', '北部平原之赋税。'), g('B', 'Took Meknes, Fez and the north.', '取梅克内斯、非斯与北部。'), L('a tribal emirate.', '一部落埃米尔国。'), IT,
           g('C', 'Tribal emirs.', '部落埃米尔。'), g('C', 'War with the Almohads.', '与穆瓦希德之战。')),
        CC(g('B', 'Merino wool and Fez\'s crafts.', '美利奴羊毛与非斯之手工业。'), g('A', 'Marrakesh, Sijilmasa and campaigns in al-Andalus.', '马拉喀什、西吉勒马萨与安达卢斯之役。'),
           g('B', 'Fes el-Jdid founded.', '营建新非斯。'), IT, g('B', 'A sultanate on the Almohad model.', '仿穆瓦希德之苏丹国。'), OR),
        CC(g('B', 'Peace and trade with Aragon and Genoa.', '与阿拉贡及热那亚之和平与贸易。'), g('C', 'Defensive wars; Ceuta retaken.', '守御之战；收复休达。'), g('A', 'The first great madrasas of Fez.', '非斯最早之大经学院。'),
           AT, g('B', 'Stable succession.', '稳定之继承。'), OR),
        CC(g('B', 'Revenue of Morocco and the central Maghreb.', '摩洛哥与中马格里布之财赋。'), g('B', 'Conquered Tlemcen and Tunis; lost Río Salado and Kairouan.', '征服特莱姆森与突尼斯；败于萨拉多河与凯鲁万。'),
           g('A', 'Bou Inania madrasa; Ibn Battuta\'s Rihla.', '布伊纳尼亚经学院；伊本·白图泰之《游记》。'), AT, g('B', 'Large empire; Abu Inan\'s coup.', '广大之帝国；阿布·伊南之政变。'), g('C', 'The Black Death of 1348–1349.', '1348—1349年之黑死病。')),
        CC(g('C', 'Decline after the plague.', '瘟疫后之衰退。'), g('C', 'Lost Ceuta to Portugal.', '失休达于葡萄牙。'), g('A', 'Ibn Khaldun at the Fez court.', '伊本·赫勒敦在非斯宫廷。'), IT,
           g('D', 'Viziers and Granada made the sultans.', '维齐尔与格拉纳达废立苏丹。'), g('C', 'Faction and Arab tribal raids.', '派系之争与阿拉伯部落之袭扰。')),
        CC(g('C', 'Coastal trade lost to the Portuguese.', '沿海贸易为葡萄牙人所夺。'), g('C', 'Held Tangier in 1437.', '1437年守住丹吉尔。'), OR, IT, g('C', 'Vizier regency.', '维齐尔摄政。'), OR),
        CC(L('a short reign.', '短暂之统治。'), g('D', 'No field successes.', '无战绩。'), L('a short reign.', '短暂之统治。'), IT, g('D', 'Massacre and revolt.', '屠戮与起义。'), g('D', 'The Fez revolt.', '非斯起义。'))],
  HAF: [CC(g('A', 'Tunis the hub of Mediterranean trade.', '突尼斯为地中海贸易之枢纽。'), g('B', 'Held the eastern Maghreb; resisted the crusade.', '据东马格里布；抵御十字军。'),
           g('A', 'Zaytuna learning and Andalusi refugees.', '宰图纳之学术与安达卢斯难民。'), AT, g('A', 'Caliphal administration on the Almohad model.', '仿穆瓦希德之哈里发行政。'), g('B', 'Order in Ifriqiya.', '伊夫里基亚之秩序。')),
        CC(g('B', 'Trade continued.', '贸易延续。'), g('C', 'Usurpation and civil wars.', '篡位与内战。'), g('B', 'Hazim al-Qartajanni\'s poetics.', '哈齐姆·卡尔塔贾尼之诗学。'), AT,
           g('D', 'Divided between Tunis and Béjaïa.', '分立于突尼斯与贝贾亚。'), g('C', 'Arab tribal disorder.', '阿拉伯部落之乱。')),
        CC(g('B', 'Trade treaties renewed.', '通商条约续订。'), g('C', 'Wars with Tlemcen; reliance on Fez.', '与特莱姆森之战；倚赖非斯。'), g('B', 'Zaytuna scholarship.', '宰图纳之学术。'), AT,
           g('B', 'A long, stable reign.', '长期稳定之统治。'), OR),
        CC(g('C', 'Plague and occupation.', '瘟疫与占领。'), g('D', 'Tunis lost to the Marinids twice.', '两度失突尼斯于马林。'), g('A', 'Ibn Khaldun\'s youth at Tunis.', '伊本·赫勒敦于突尼斯之少年时期。'), AT,
           g('C', 'Rule by the chamberlain.', '侍从长当政。'), g('D', 'The Black Death.', '黑死病。')),
        CC(g('A', 'Corsairing and trade revenue.', '海盗与贸易之收入。'), g('B', 'Repelled the Mahdia crusade; dominated Tlemcen.', '击退马赫迪耶十字军；称霸特莱姆森。'),
           g('A', 'Ibn Khaldun\'s Muqaddima completed in Tunis.', '伊本·赫勒敦于突尼斯完成《历史绪论》。'), AT, g('A', 'Centralised under Abu Faris.', '阿布·法里斯之集权。'), g('B', 'Order and building.', '秩序与营建。')),
        CC(g('C', 'Trade lost to corsair wars.', '贸易受海盗战争所损。'), g('D', 'Lost the coast to Spain and Barbarossa.', '失沿海于西班牙与巴巴罗萨。'), OR, IT, g('C', 'Weak sultans.', '诸苏丹衰弱。'), g('C', 'Tribal disorder.', '部落之乱。')),
        CC(g('C', 'Tribute to Spain.', '向西班牙纳贡。'), g('D', 'Dependent on the Spanish garrison.', '依赖西班牙驻军。'), OR, IT, g('D', 'A vassal throne; father deposed by son.', '附庸之王位；子废其父。'), g('C', 'Revolt of Kairouan.', '凯鲁万之叛。')),
        CC(L('a brief restoration.', '短暂之复国。'), g('D', 'Fell to the Ottomans.', '亡于奥斯曼。'), L('a brief restoration.', '短暂之复国。'), IT, g('D', 'A Spanish client.', '西班牙之附庸。'), OR)],
  TLE: [CC(g('B', 'The trade of Tlemcen and Hunayn.', '特莱姆森与胡奈因之贸易。'), g('B', 'Held off three neighbours.', '抵御三方邻国。'), g('B', 'Learning at Tlemcen.', '特莱姆森之学术。'), IT, g('B', 'A founder\'s long reign.', '开国者之长期统治。'), OR),
        CC(g('B', 'Trade with Aragon.', '与阿拉贡之贸易。'), g('B', 'Survived the eight-year siege.', '挺过八年之围。'), g('B', 'Madrasas and mosques of Tlemcen.', '特莱姆森之经学院与清真寺。'), IT, g('C', 'Murder within the house.', '家族内之弑杀。'), g('C', 'Siege famine.', '围城饥荒。')),
        CC(L('a short restoration.', '短暂之复国。'), g('D', 'Fell to Abu Inan.', '亡于阿布·伊南。'), L('a short restoration.', '短暂之复国。'), IT, g('C', 'Two brothers sharing rule.', '兄弟共治。'), g('C', 'After the plague.', '瘟疫之后。')),
        CC(g('C', 'Trade revived.', '贸易复苏。'), g('C', 'Constant wars and lost capital.', '连年战争，屡失都城。'), g('A', 'Abu Hammu II\'s mirror for princes; Yahya Ibn Khaldun.', '阿布·哈姆二世之《君王之鉴》；叶海亚·伊本·赫勒敦。'), IT,
           g('C', 'A rival claimant installed four times.', '争位者四度被扶立。'), OR),
        CC(g('C', 'Trade continued.', '贸易延续。'), g('D', 'Puppet of Fez and Tunis.', '非斯与突尼斯之傀儡。'), OR, IT, g('D', 'Short reigns and civil war.', '短暂诸王与内战。'), OR),
        CC(g('B', 'Hunayn and the Saharan trade.', '胡奈因与撒哈拉贸易。'), g('C', 'Under Hafsid suzerainty.', '奉哈夫斯宗主权。'), g('B', 'Al-Sanusi and the Tlemcen scholars.', '萨努西与特莱姆森学者。'), IT, g('B', 'Long reigns.', '长期之统治。'), OR),
        CC(g('C', 'Tribute to Spain and Algiers.', '向西班牙与阿尔及尔纳贡。'), g('D', 'Dependent on Oran and Algiers.', '依附于奥兰与阿尔及尔。'), OR, IT, g('D', 'Princes installed by foreign powers.', '外国所立之诸王子。'), g('C', 'War between the patrons.', '诸庇护者之间之战争。'))],
  WAT: [CC(g('C', 'Fez\'s crafts; ports lost.', '非斯之手工业；诸港丧失。'), g('C', 'Truce with Portugal.', '与葡萄牙休战。'), g('B', 'Granadan refugees in Fez.', '非斯之格拉纳达难民。'), IT, g('C', 'Northern Morocco only.', '仅据摩洛哥北部。'), OR),
        CC(g('C', 'Trade lost to the Portuguese ports.', '贸易为葡萄牙诸港所夺。'), g('C', 'Failed sieges of Asilah and Tangier.', '围阿西拉与丹吉尔未果。'), g('B', 'Leo Africanus\'s Fez.', '利奥·阿非利加努斯笔下之非斯。'), IT, g('C', 'Lords of the north and south autonomous.', '南北领主自主。'), OR),
        CC(g('D', 'War economy.', '战争经济。'), g('D', 'Defeated by the Saadians.', '败于萨阿德。'), OR, IT, g('D', 'A captive sultan and regencies.', '被俘之苏丹与摄政。'), g('C', 'Civil war.', '内战。'))],
  MFZ: [CC(g('C', 'Fez\'s markets.', '非斯之市场。'), g('C', 'Wars with the Banu Ifran.', '与伊夫兰部之战。'), g('C', 'Mosques and walls of Fez.', '非斯之清真寺与城墙。'), IT, g('C', 'A tribal house with disputed successions.', '继承多争之部落家族。'), g('C', 'Peace under Dunas.', '杜纳斯治下之和平。'))],
  CEU: [CC(g('B', 'The Strait trade and a mint.', '海峡贸易与造币厂。'), g('C', 'A cavalry army; fell to the Almoravids.', '骑兵之军；亡于穆拉比特。'), L('few records.', '记载甚少。'), IT, g('C', 'A lord and his son.', '领主及其子。'), OR)],
  AZA: [CC(g('B', 'The Strait trade.', '海峡贸易。'), g('C', 'A fleet; lost to Granada.', '舰队；失于格拉纳达。'), g('B', 'A family of jurists and the mawlid.', '法学家族与圣纪节。'), IT, g('C', 'An urban patriciate.', '城市显贵统治。'), OR)],
  BEJ: [CC(g('B', 'Béjaïa\'s port.', '贝贾亚之港。'), g('C', 'Wars with Tlemcen and the Marinids.', '与特莱姆森及马林之战。'), g('B', 'Béjaïa\'s scholars.', '贝贾亚之学者。'), IT, g('C', 'A branch line.', '一支系。'), OR)],
  SHF: [CC(L('a city regime.', '一城市政权。'), g('C', 'Held Fez for six years.', '据非斯六年。'), L('few records.', '记载甚少。'), IT, g('C', 'A proclaimed sultan with the notables.', '与显贵共治之拥立苏丹。'), g('C', 'Revolt and siege.', '起义与围城。'))]}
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

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', X_NEW, '| administrations', ADM)
