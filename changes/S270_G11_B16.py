"""S270 — S3-G11-B16: Serbia, Bosnia and Bulgaria, 1091–1499; Vidin, Dobruja, Zeta, the Duchy of Saint Sava and Simeon Uroš's realm tested
(standards v1.58; S250 screening, batch plan B16: candidates C086, C089; X1119 deferred from S269). Treats the medieval Kingdom of Serbia
(P00497), Bosnia (P00533), the Second Bulgarian Empire (P00545), Syrmia (P00608), the Lordship of Prilep (P00668), the District of Branković
(P00670) and the Serbian Despotate (P00669); adds, by the tests, the Despotate of Dobruja, the realm of Simeon Uroš, the Tsardom of Vidin, the
Lordship of Zeta of the Balšići, the Duchy of Saint Sava and the Principality of Zeta of the Crnojevići; the other lordships tested are recorded.
Every ruler row against the English Wikipedia lists ("List of Serbian monarchs", "List of rulers of medieval Bosnia", "List of Bulgarian
monarchs", "List of princes of Zeta", the state and rulers' articles) with Britannica and the History Files (after Fine 1994) as independent
sources where they reach; re-phasing, dated attributes, codes, per-phase measures, events, the flag check, relations, administrations (W10),
records, crosswalk (Cliopatria v0.21, cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED 2026-11-23 (S270). Report notes/sessions/2026-11-23-S270-G11-B16.md. Templates: changes/S269_G11_B15.py, changes/S267_G11_B13c.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Bulgaria after 1371: 'a' the Tsardom of Vidin a polity of its own from Ivan Alexander's death (1371; nominal start 1356, the appanage),
     the Tarnovo state (P00545) continuing under Ivan Shishman to 1395 | 'b' Vidin a polity from 1356 (enwiki's start, with the Hungarian
     occupation 1365–1369 as a gap) | 'c' one polity to 1396 as before.
  D2 Bulgaria under Nogai, 1292–1300: 'a' a dependency gap (Smilets installed by Nogai, then Chaka: an outsider installed by the overlord,
     I5 V1; the Terter house returned with Theodore Svetoslav) | 'b' a dependency phase (Ph2 d) with the rows kept.
  D3 Moravian Serbia under Ottoman suzerainty, 1390–1402: 'a' a dependency gap (Milica and Stefan Lazarević served in the sultan's wars
     without external action of their own, I5 V3, the screening's reading) | 'b' a dependency phase (Ph2 d), as in the legacy data.
  D4 The Lordship of Prilep (P00668): 'a' removed (King Marko an Ottoman vassal from 1371 who fought only in the sultan's wars, I5 V3;
     recorded with the Dejanović and Voden lords) | 'b' kept 1371–1395.
  D5 The District of Branković (P00670): 'a' 1389–1396 (Vuk Branković a member of Lazar's realm to Kosovo, on his own until Bayezid took
     his lands; his sons' lordship 1397–1412 recorded i5_v3) | 'b' 1371–1412 as before.
  D6 The Duchy of Saint Sava: 'a' a polity 1448–1482 (from Stjepan Vukčić's break with the crown and ducal title; nominal start 1435) |
     'b' from 1435 (the Kosača lord's own wars and treaties as grand duke of Bosnia).
  D7 Zeta: 'a' the Balšić lordship 1371–1421 and the Crnojević principality 1451–1496 as two polities (Zeta inside the Despotate
     1421–1451; a different house) | 'b' the Balšić lordship from c. 1362 (nominal start in a).
  D8 Simeon Uroš's realm (X1119): 'a' a polity 1356–1373 (self-proclaimed emperor at Kastoria, own wars) with Thessaly under the
     Philanthropenoi 1373–1393 recorded i5_v3 | 'b' recorded i5_v3 throughout (a rebel governor of the Serbian Empire).

Run from the repo root:  python changes/S270_G11_B16.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S270')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
SER, BOS, BUL, SYR, PRI, BRA, DES = 'P00497', 'P00533', 'P00545', 'P00608', 'P00668', 'P00670', 'P00669'
BYZ, OTT, HUN, GH, VEN, RAG, WAL, EPI, BUL1 = 'P00176', 'P00621', 'P00367', 'P00573', 'P00297', 'P00660', 'P00633', 'P02187', 'P00293'
TAG = ('S3-G11-B16 (S270): ', 'S3-G11-B16（S270）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, EFF = 'monarch', 'regent', 'rival_claimant', 'effective_ruler'
GPR, KNG, EMP, TSR, BAN, QUE, PRN, PRS, DES_T, LRD, HER, REGT = (
    'title.grand_prince', 'title.king', 'title.emperor', 'title.tsar', 'title.ban', 'title.queen', 'title.prince', 'title.princess',
    'title.despot', 'title.lord_lingzhu', 'title.herceg', 'title.regent_shezheng')

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_balkans_b16', 'English Wikipedia, "Grand Principality of Serbia", "Kingdom of Serbia (1217–1346)", "Serbian Empire", "List of Serbian monarchs", '
        '"Fall of the Serbian Empire", "Banate of Bosnia", "Kingdom of Bosnia", "List of rulers of medieval Bosnia", "Second Bulgarian Empire", "List of Bulgarian monarchs", '
        '"Tsardom of Vidin", "Despotate of Dobruja", "Despotate of Lovech", "Realm of Stefan Dragutin", "Lordship of Prilep", "District of Branković", "Moravian Serbia", '
        '"Serbian Despotate", "Zeta under the Balšići", "Zeta under the Crnojevići", "List of princes of Zeta", "Duchy of Saint Sava", "Simeon Uroš", "Jovan Uglješa" and '
        'the rulers\' articles (read through the API in the built-in browser, S270)',
        'https://en.wikipedia.org/wiki/List_of_Serbian_monarchs',
        'Serbia: Vukan independent c. 1091; the Vukanović grand princes to 1166; Nemanja 1166–1196; Stefan crowned king 1217, autocephaly 1219; Milutin 1282–1321; '
        'Dušan king 1331, emperor 1346; Uroš V d. 1371. Bosnia: Kulin 1180–1204; the Šubić 1299–1322; Stephen II 1322–1353; Tvrtko I king 1377; Ottoman conquest 1463. '
        'Bulgaria: the revolt of 1185; Smilets (1292–1298) a puppet of Nogai; Chaka 1299–1300; Vidin granted to Ivan Sratsimir 1356, separate from 1371; Tarnovo fell 1393, '
        'Nikopol 1395, Vidin 1396. Dobruja: Balik 1340s–1347, Dobrotitsa 1347–1386, Ivanko 1386–1388. Zeta: the Balšići 1371–1421, the Crnojevići 1451–1496. '
        'Saint Sava: herceg from 1448, Novi fell 1481/1482. Despotate: Ottoman vassal 1390, despot 1402, Smederevo 1439, Szeged 1444, end 1459.'),
    BR=('britannica_b16', 'Encyclopaedia Britannica, "Kotromanić dynasty", "Serbia: Conquest by the Ottoman Turks", "Bulgaria: The second Bulgarian empire", '
        '"Montenegro: History" (read through search extracts, S270)',
        'https://www.britannica.com/place/Bulgaria/The-second-Bulgarian-empire',
        'Kotromanić: Stephen Kotroman a vassal of the Hungarian king ruling a portion of Bosnia 1287–1316; his son Stephen Kotromanić became the independent lord of all '
        'Bosnia in 1322; Tvrtko crowned himself in 1377; the Turks executed Stephen Tomašević (1463). Serbia: Serb despots continued to rule as vassals of the Turks, from '
        'Belgrade and then Smederevo, until 1459. Bulgaria: the Asen revolt of 1185; height under Ivan Asen II (1218–41); a rump kingdom centred at Bdin (Vidin) captured '
        'in 1396. Montenegro: after the Balšić dynasty died out (1421) Stefan Crnojević set up his capital at Žabljak; Ivan Crnojević\'s court.'),
    HF=('historyfiles_balkans_b16', 'The History Files, "Terters & Shishmans of Bulgaria / Second Bulgarian Empire" (compiled after J. V. A. Fine, The Late Medieval Balkans, 1994, '
        'and WorldStatesmen) (read through search extracts, S270)',
        'https://www.historyfiles.co.uk/KingListsEurope/EasternBulgariaTerters.htm',
        'Smilets, a noble and vassal of Nogai Khan (1292–1298); Chaka, son of Nogai (1299–1300); Ivan Alexander created two co-ruling principalities, of which Vidin became '
        'fully independent in 1371; Ivan Shishman ruled central Bulgaria only until he was captured and killed (1395).'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = ';'.join((W, LS, BR))
SRC_B = ';'.join((W, LS, BR, HF))
SRC_W = ';'.join((W, LS))


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2): the span itself is short', '强制分界（Ph2）：时段本身短暂')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def SP(s, e, nen, nzh, sp=X, ep=X, cert=C, src=SRC):
    return dict(start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=nen, note_zh=nzh)


# ------------------------------------------------------------------ 0. vocabulary (QIDs and coordinates from the English Wikipedia API, 2026-11-23)
def g_(x):
    return f'{float(x):g}'
d.add_term('titles', id='title.herceg', en='Herceg', zh='黑塞格', gender='m', source=W,
           note_en='Herzog, duke: the style taken by Stjepan Vukčić Kosača in 1448 ("Herceg of Saint Sava") and kept by his sons; kept untranslated (A.4)',
           note_zh='即德语之Herzog（公爵）：斯捷潘·武克契奇·科萨查于1448年所取之称号（“圣萨瓦黑塞格”），其子沿用；保留原称（A.4）')
d.add_term('religions', id='rel.bosnian_church', en='Bosnian Church', zh='波斯尼亚教会', parent='rel.christianity', level='branch', wikidata='Q894479', source=W,
           note_en='The Christian church of medieval Bosnia, independent of Rome and Constantinople and condemned by both as heretical; its gost Radin served at the court of the herceg',
           note_zh='中世纪波斯尼亚之基督教会，独立于罗马与君士坦丁堡，两者皆斥之为异端；其长老拉丁供职于黑塞格宫廷')
for id_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.vidin', 'Vidin', '维丁', 'Capital of the Tsardom of Vidin (1356–1396)', '维丁沙皇国之首都（1356—1396年）', 'Vidin', '维丁', 'BGR', '43.99305556', '22.87222222', 'Q178531'),
        ('place.kaliakra', 'Kaliakra', '卡利阿克拉', 'Fortress on the cape, seat of Dobrotitsa (hand point)', '海岬上之要塞，多布罗蒂察之驻地（手点）', 'Cape Kaliakra', '卡利阿克拉角', 'BGR', '43.3617', '28.4656', 'Q1648563'),
        ('place.varna', 'Varna', '瓦尔纳', 'Port city, seat of Ivanko of Dobruja from 1386 (hand point)', '港城，1386年起多布罗加之伊万科驻地（手点）', 'Varna', '瓦尔纳', 'BGR', '43.2167', '27.9167', 'Q6506'),
        ('place.ulcinj', 'Ulcinj', '乌尔齐尼', 'Coastal seat of the Balšići after Shkodër passed to Venice', '斯库台归威尼斯后巴尔希奇家族之滨海驻地', 'Ulcinj', '乌尔齐尼', 'MNE', '41.92', '19.2', 'Q189969'),
        ('place.zabljak_crnojevica', 'Žabljak Crnojevića', '日阿布利亚克', 'Fortress on Lake Skadar, seat of Stefan and Ivan Crnojević until 1482 (hand point)', '斯库台湖畔要塞，斯特凡与伊万·茨尔诺耶维奇之驻地至1482年（手点）', 'Žabljak Crnojevića', '日阿布利亚克', 'MNE', '42.3133', '19.1531', 'Q393311'),
        ('place.blagaj', 'Blagaj', '布拉加伊', 'Fortress of Stjepan Vukčić Kosača above the Buna (hand point)', '布纳河上方斯捷潘·武克契奇·科萨查之要塞（手点）', 'Blagaj, Mostar', '莫斯塔尔布拉加伊', 'BIH', '43.2558', '17.8869', 'Q1277723'),
        ('place.herceg_novi', 'Herceg Novi', '黑塞格诺维', 'Novi, founded by Tvrtko I (1382), seat of Vlatko Hercegović until 1482 (hand point)', '诺维，特夫尔特科一世所建（1382年），弗拉特科·黑塞格维奇之驻地至1482年（手点）', 'Herceg Novi', '黑塞格诺维', 'MNE', '42.4531', '18.5375', 'Q193103'),
        ('place.trikala', 'Trikala', '特里卡拉', 'Seat of Simeon Uroš and John Uroš in Thessaly', '西美昂·乌罗什与约翰·乌罗什在色萨利之驻地', 'Trikala', '特里卡拉', 'GRC', '39.55', '21.76666667', 'Q207467'),
        ('place.kastoria', 'Kastoria', '卡斯托里亚', 'Where Simeon Uroš proclaimed himself emperor (1356)', '西美昂·乌罗什自立为皇帝之地（1356年）', 'Kastoria', '卡斯托里亚', 'GRC', '40.51666667', '21.26666667', 'Q206954'),
        ('place.nikopol', 'Nikopol', '尼科波尔', 'Danube fortress, Ivan Shishman\'s last seat (1393–1395) (hand point)', '多瑙河要塞，伊万·希什曼最后之驻地（1393—1395年）（手点）', 'Nikopol', '尼科波尔', 'BGR', '43.7058', '24.8953', '')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
for pl, lat, lon, q, why in [('place.belgrade', '44.81777778', '20.45694444', 'Q3711', 'Belgrade'), ('place.krusevac', '43.58055556', '21.33055556', 'Q201442', 'Kruševac'),
                             ('place.smederevo', '44.66666667', '20.93333333', 'Q190774', 'Smederevo'), ('place.veliko_tarnovo', '43.07777778', '25.61666667', 'Q173474', 'Veliko Tarnovo'),
                             ('place.cetinje', '42.3894', '18.9247', 'Q173338', 'Cetinje')]:
    d.set_term('places', pl, lat=g_(lat), lon=g_(lon), wikidata=q, source=W, reason=f'coordinates and QID from the enwiki API "{why}" (S270)')

# ------------------------------------------------------------------ 1. the legacy polities: spans, gaps and re-phasing
PH = {}
# --- the medieval Kingdom of Serbia (P00497)
assert [(s['start'], s['end']) for s in d.spans(SER)] == [('1091', '1371')]
d.set_polity(SER, source=SRC, enwiki='Kingdom of Serbia (1217–1346)', wikidata='Q2415003', present_day_codes='SRB;MKD;MNE;XKX;ALB;GRC;BIH;BGR')
d.set_span(SER, 1, start_precision=CI, end_precision=X, certainty=PR, source=SRC,
           note_en=TAG[0] + 'The medieval Serbian state: the Grand Principality of Raška, the Kingdom (1217) and the Empire (1346), one polity (changes of title, v1.7, v1.19). From '
           'Vukan\'s independence after the Byzantines captured Bodin (1091 or 1092; enwiki). The Byzantine overlordship of the 12th century kept grand princes of the house, '
           'Manuel I choosing among them (investiture, I5 V1); Stefan Nemanja (1166) came from a cadet branch of the Vukanović house (§3.2). Stefan was crowned king (1217) and '
           'Dušan emperor (1346). Ends with the death of Stefan Uroš V (December 1371) after the Battle of the Maritsa, when the provincial lords ruled on their own: Moravian '
           'Serbia (P00669) and Zeta are polities from 1371; Simeon Uroš\'s realm (1356–1373) split from it (D8 a). The label (Kingdom of Serbia) is kept, with the historiographic '
           'names for the grand principality and the empire.',
           note_zh=TAG[1] + '中世纪塞尔维亚国家：拉什卡大公国、王国（1217年）与帝国（1346年），为同一政体（称号变更，v1.7、v1.19）。自拜占庭俘获博丁后武坎独立（1091或1092年；英文维基）起算。'
           '12世纪之拜占庭宗主权保留该家族之大公，曼努埃尔一世于其中择立（授职，I5 V1）；斯特凡·内马尼亚（1166年）出自弗卡诺维奇家族之旁支（§3.2）。斯特凡加冕称王（1217年），杜尚称帝（1346年）。'
           '马里查河之战后斯特凡·乌罗什五世卒（1371年12月）、诸省领主各自为政而止：摩拉维亚塞尔维亚（P00669）与泽塔自1371年为政体；西美昂·乌罗什之国（1356—1373年）自其分出（D8 a）。'
           '名称（塞尔维亚王国）保留，大公国与帝国用史学名称。')
PH[SER] = d.rephase(SER, [
    P(1091, 1166, 'Vukanović grand princes', '弗卡诺维奇家族诸大公',
      'From Vukan\'s independence (c. 1091): the wars with Alexios I, the Hungarian alliance, the union with Duklja (1148) and the revolt of 1149–1150, Manuel I\'s choice among '
      'the princes of the house (Uroš II, Desa, Beloš, Tihomir), until Stefan Nemanja took power (1166).',
      '自武坎独立（约1091年）起：与阿列克修斯一世之战，匈牙利同盟，并入杜克利亚（1148年）与1149—1150年起事，曼努埃尔一世于家族诸公中择立（乌罗什二世、德萨、贝洛什、蒂霍米尔），至斯特凡·内马尼亚掌权（1166年）止。'),
    P(1166, 1217, 'Stefan Nemanja and his sons', '斯特凡·内马尼亚及其诸子',
      'From Nemanja\'s seizure of power (1166; Ph2 b, the Nemanjić branch): the break with Byzantium (1180–1190), Duklja, Hum and Travunija united, Stefan\'s succession (1196) '
      'and Vukan\'s Hungarian-backed usurpation (1202–1204), until the coronation (1217).',
      '自内马尼亚掌权（1166年；Ph2 b，内马尼亚支系）起：脱离拜占庭（1180—1190年），统一杜克利亚、胡姆与特拉武尼亚，斯特凡继位（1196年）及武坎借匈牙利之力篡位（1202—1204年），至加冕（1217年）止。'),
    P(1217, 1282, 'The early Nemanjić kingdom', '早期内马尼亚王国',
      'From Stefan\'s coronation (1217; Ph3): Sava\'s autocephalous archbishopric (1219), Radoslav and Vladislav, Uroš I, the silver mines and the Ragusan trade, Dragutin\'s '
      'coup (1276), until the abdication at Deževo (1282).',
      '自斯特凡加冕（1217年；Ph3）起：萨瓦之自主大主教区（1219年），拉多斯拉夫与弗拉迪斯拉夫，乌罗什一世，银矿与拉古萨贸易，德拉古廷政变（1276年），至德热沃逊位（1282年）止。'),
    P(1282, 1331, 'Milutin and Dečanski', '米卢廷与德恰尼',
      'From Milutin\'s accession (1282; Ph3: Skopje and northern Macedonia taken, about a third more land): the Byzantine peace and marriage (1299), the war with Dragutin, '
      'Dečanski\'s accession (1322) and Velbazhd (1330), until Dušan\'s coup (1331).',
      '自米卢廷即位（1282年；Ph3：取斯科普里与马其顿北部，增地约三分之一）起：拜占庭和约与联姻（1299年），与德拉古廷之战，德恰尼即位（1322年）与韦尔巴兹德之战（1330年），至杜尚政变（1331年）止。'),
    P(1331, 1355, 'Stefan Dušan', '斯特凡·杜尚',
      'From Dušan\'s accession (1331): the conquest of Macedonia, Albania, Epirus and Thessaly, the imperial coronation and the patriarchate (1346), Dušan\'s Code (1349), '
      'until his death (1355).',
      '自杜尚即位（1331年）起：征服马其顿、阿尔巴尼亚、伊庇鲁斯与色萨利，加冕称帝并设牧首区（1346年），杜尚法典（1349年），至其卒（1355年）止。'),
    P(1355, 1371, 'Uroš V and the great lords', '乌罗什五世与诸大领主',
      'From Uroš V\'s accession (1355): Simeon Uroš\'s secession (1356), the provincial lords\' autonomy, Vukašin crowned co-king (1365), until the Maritsa and Uroš\'s death (1371).',
      '自乌罗什五世即位（1355年）起：西美昂·乌罗什分立（1356年），诸省领主自治，武卡欣加冕为共治国王（1365年），至马里查河之战与乌罗什之卒（1371年）止。')],
    source=SRC, reason='re-phased (§1a)')

# --- Bosnia (P00533): spans kept (gap 1299–1322, the Šubić lordship)
assert [(s['start'], s['end']) for s in d.spans(BOS)] == [('1180', '1299'), ('1322', '1463')]
d.set_polity(BOS, source=SRC, enwiki='Kingdom of Bosnia', wikidata='Q2980623', present_day_codes='BIH;HRV;MNE;SRB')
d.set_span(BOS, 1, start_precision=X, end_precision=X, certainty=C, source=SRC,
           note_en=TAG[0] + 'The Banate of Bosnia, counted from Ban Kulin (1180), who ended the Byzantine overlordship of 1167–1180; Hungarian overlordship was mostly nominal '
           '(I1; enwiki: a de facto independent state). Prijezda I, Ninoslav\'s cousin installed by Béla IV (c. 1250), founded the Kotromanić house (an internal change). '
           'Ends when Paul Šubić of Bribir took the title lord of Bosnia and made his brother Mladen ban (1299); Stephen I Kotroman held only part of the land. '
           'Nominal start: 1154 (Ban Borić, the first known ban, a Hungarian appointee).',
           note_zh=TAG[1] + '波斯尼亚巴纳特国，自巴恩库林（1180年）起算，其结束1167—1180年之拜占庭宗主权；匈牙利宗主权多属名义（I1；英文维基：事实独立之国家）。'
           '贝拉四世所立之尼诺斯拉夫堂亲普里耶兹达一世（约1250年）开创科特罗曼尼奇家族（内部更替）。1299年布里比尔之保罗·舒比奇取波斯尼亚领主称号、立其弟姆拉登为巴恩而止；'
           '斯特凡一世·科特罗曼仅据其部分土地。名义起始：1154年（首位可考之巴恩博里奇，为匈牙利所任）。')
d.set_span(BOS, 2, start_precision=X, end_precision=X, certainty=C, source=SRC,
           note_en='After a gap (1299–1322: the Šubić lordship; Mladen II made Stephen II Kotromanić his vassal ban in 1314), Stephen II became the independent lord of all Bosnia '
           'after Mladen\'s defeat at Bliska (1322; Britannica; §3.3: the same house, 23 years). Tvrtko I was crowned king (1377; a change of the ruler\'s title, v1.7). The '
           'stanak of the nobles elected and deposed kings of the house (1391–1421); tribute to the Ottomans from 1428 left the kings their own wars (I5). Stjepan Vukčić\'s Hum '
           'broke away (1448; the Duchy of Saint Sava). Ends with the Ottoman conquest and Stephen Tomašević\'s execution (1463).',
           note_zh='经中断（1299—1322年：舒比奇家族统治；姆拉登二世于1314年立斯特凡二世·科特罗曼尼奇为其封臣巴恩）后，姆拉登于布利斯卡败后（1322年）斯特凡二世成为全波斯尼亚之独立领主（不列颠百科；§3.3：同一家族，23年）。'
           '特夫尔特科一世加冕称王（1377年；君主称号变更，v1.7）。贵族议会（斯塔纳克）于本家族中选立与废黜诸王（1391—1421年）；1428年起向奥斯曼纳贡，诸王仍自行作战（I5）。'
           '斯捷潘·武克契奇之胡姆分立（1448年；圣萨瓦公国）。1463年奥斯曼征服、斯特凡·托马舍维奇被处决而止。')
PH[BOS] = d.rephase(BOS, [
    P(1180, 1250, 'Kulin and his successors', '库林及其继承者',
      'From Kulin\'s accession (1180): the charter to Ragusa (1189), the abjuration of Bilino Polje (1203), Stephen Kulinić, Matej Ninoslav and the Bosnian Crusade (1235–1241), '
      'until Ninoslav\'s death (c. 1250).',
      '自库林即位（1180年）起：致拉古萨之特许状（1189年），比利诺波列弃绝（1203年），斯特凡·库利尼奇，马泰·尼诺斯拉夫与波斯尼亚十字军（1235—1241年），至尼诺斯拉夫卒（约1250年）止。'),
    P(1250, 1299, 'Prijezda I and the early Kotromanići', '普里耶兹达一世与早期科特罗曼尼奇家族',
      'From Prijezda I\'s installation by Béla IV (c. 1250): Usora and Soli under Hungarian bans and then Dragutin, Prijezda II and Stephen I Kotroman, until the Šubić lordship (1299).',
      '自贝拉四世立普里耶兹达一世（约1250年）起：乌索拉与索利归匈牙利巴恩继归德拉古廷，普里耶兹达二世与斯特凡一世·科特罗曼，至舒比奇家族统治（1299年）止。'),
    P(1322, 1353, 'Stephen II Kotromanić', '斯特凡二世·科特罗曼尼奇',
      'From Bliska (1322; Ph2 c): Usora, Soli and Hum taken (1324–1326), the war with Serbia (1329), the Franciscan vicariate, until his death (1353).',
      '自布利斯卡之战（1322年；Ph2 c）起：取乌索拉、索利与胡姆（1324—1326年），与塞尔维亚之战（1329年），方济各会代牧区，至其卒（1353年）止。'),
    P(1353, 1377, 'Ban Tvrtko I', '巴恩特夫尔特科一世',
      'From Tvrtko\'s accession (1353): the regency of his parents, the war with Louis I (1363), Vuk\'s coup (1366–1367), Altomanović\'s lands (1373), until the coronation (1377).',
      '自特夫尔特科即位（1353年）起：其父母摄政，与路易一世之战（1363年），武克政变（1366—1367年），阿尔托马诺维奇之地（1373年），至加冕（1377年）止。'),
    P(1377, 1391, 'King Tvrtko I', '国王特夫尔特科一世',
      'From the coronation at Mileševa (1377): Kotor and the Adriatic coast, the Croatian and Dalmatian towns (1387–1390), Kosovo (1389), until his death (1391).',
      '自于米莱舍瓦加冕（1377年）起：科托尔与亚得里亚海岸，克罗地亚与达尔马提亚诸城（1387—1390年），科索沃之战（1389年），至其卒（1391年）止。'),
    P(1391, 1421, 'The kingdom of the magnates', '大贵族之王国',
      'From Dabiša\'s accession (1391): Dobor and Sigismund\'s overlordship (1394), Queen Jelena, Ostoja and Tvrtko II made and unmade by the stanak and Hrvoje Vukčić, '
      'Doboj (1415), until Tvrtko II\'s second coronation (1421).',
      '自达比沙即位（1391年）起：多博尔与西吉斯蒙德之宗主权（1394年），耶莱娜女王、奥斯托亚与特夫尔特科二世由斯塔纳克与赫尔沃耶·武克契奇废立，多博伊之战（1415年），至特夫尔特科二世再度加冕（1421年）止。'),
    P(1421, 1448, 'Tvrtko II and Stephen Thomas', '特夫尔特科二世与斯特凡·托马什',
      'From Tvrtko II\'s second reign (1421): the Venetian treaty (1422), Ottoman tribute (1428), Radivoj\'s rival kingship (1432–1435), Stephen Thomas (1443) and the war '
      'with the Kosača, until Stjepan Vukčić\'s secession (1448).',
      '自特夫尔特科二世第二次在位（1421年）起：与威尼斯之条约（1422年），向奥斯曼纳贡（1428年），拉迪沃伊之对立王位（1432—1435年），斯特凡·托马什（1443年）与科萨查家族之战，至斯捷潘·武克契奇分立（1448年）止。'),
    P(1448, 1463, 'The last kings', '末代诸王',
      'From the secession of Hum (1448; Ph3: the south lost): the Srebrenica wars with Serbia, Stephen Tomašević\'s Serbian despotate (1459), until the Ottoman conquest (1463).',
      '自胡姆分立（1448年；Ph3：失南方）起：与塞尔维亚争夺斯雷布雷尼察之战，斯特凡·托马舍维奇之塞尔维亚专制国（1459年），至奥斯曼征服（1463年）止。')],
    source=SRC, reason='re-phased (§1a)')

# --- the Second Bulgarian Empire (P00545): end 1395 (D1 a), dependency gap 1292–1300 (D2 a)
assert [(s['start'], s['end']) for s in d.spans(BUL)] == [('1185', '1396')]
d.set_polity(BUL, source=SRC_B, enwiki='Second Bulgarian Empire', wikidata='Q420759', founder_en='Peter II and Ivan Asen I', founder_zh='彼得二世与伊万·阿森一世',
             present_day_codes='BGR;ROU;MKD;GRC;SRB;TUR;ALB')
d.set_span(BUL, 1, end=1395, start_precision=X, end_precision=X, certainty=C, source=SRC_B)
d.add_gap(BUL, last_year=1292, resume_year=1300, source=SRC_B, reason_en='D2 a: Nogai installed Smilets (1292) and his son Chaka seized the throne (1299)')
d.set_span(BUL, 1, start_precision=X, end_precision=X, certainty=C, source=SRC_B,
           note_en=TAG[0] + 'From the revolt of Peter and Asen (26 October 1185); Isaac II recognised the brothers\' state (1188). Golden Horde tribute from 1242 and the vassalage of '
           'George I Terter to Nogai (1285) kept the Bulgarian rulers in place (I5, Rus reading); the houses changed by boyar election and civil war (Asen, the claimants of '
           '1256–1280, Terter; internal, R2). Ends when Nogai drove George I out and set his associate Smilets, a boyar outside the house, on the throne (1292; D2 a: an outsider '
           'installed by the overlord, I5 V1; enwiki: a puppet ruler; History Files: vassal of Nogai).',
           note_zh=TAG[1] + '自彼得与阿森起事（1185年10月26日）起；伊萨克二世承认兄弟二人之国（1188年）。1242年起向金帐汗国纳贡及格奥尔基一世·特尔特尔臣属那海（1285年）未改保加利亚统治者（I5，罗斯解读）；'
           '王室经贵族推选与内战更替（阿森、1256—1280年诸争位者、特尔特尔；内部更替，R2）。1292年那海逐格奥尔基一世、立其亲信即家族外之贵族斯米列茨为帝而止（D2 a：宗主所立之外人，I5 V1；'
           '英文维基：傀儡统治者；History Files：那海之封臣）。')
d.set_span(BUL, 2, start_precision=X, end_precision=X, certainty=C, source=SRC_B,
           note_en='After a gap (1292–1300: dependency gap; Smilets, his son Ivan II and Nogai\'s son Chaka ruled as the Golden Horde\'s appointees while the boyar government '
           'continued), Theodore Svetoslav, son of George I Terter, killed Chaka and ruled on his own (1300; §3.3a dependency gap; D2 a). The Shishman (1323) and Sratsimir (1331) '
           'houses came in by boyar election and coup (R2 internal). Ivan Alexander gave Vidin to Ivan Sratsimir (1356), who broke away at his death (1371; the Tsardom of Vidin, '
           'D1 a); Ivan Shishman at Tarnovo, the heir with the capital, continued the state as an Ottoman vassal who kept his own wars (Wallachia 1384–1386) and coalitions (I5). '
           'Tarnovo fell on 17 July 1393; Ivan Shishman held Nikopol until Bayezid I took it and he was killed (3 June 1395). Nominal end: 1396 (the fall of Vidin, the '
           'conventional end of the Second Bulgarian Empire; Britannica).',
           note_zh='经中断（1292—1300年：依附中断；斯米列茨、其子伊万二世与那海之子恰卡为金帐汗国所立而统治，贵族政府延续）后，格奥尔基一世·特尔特尔之子特奥多尔·斯韦托斯拉夫杀恰卡而自主统治（1300年；'
           '§3.3a依附中断；D2 a）。希什曼（1323年）与斯拉齐米尔（1331年）家族经贵族推选与政变入主（R2内部）。伊万·亚历山大以维丁授伊万·斯拉齐米尔（1356年），后者于其父卒时分立（1371年；维丁沙皇国，D1 a）；'
           '据有都城之继承人伊万·希什曼于特尔诺沃延续该国，为奥斯曼藩属而仍自行作战（瓦拉几亚1384—1386年）与结盟（I5）。特尔诺沃于1393年7月17日陷落；伊万·希什曼据尼科波尔至巴耶塞特一世取之、其被杀（1395年6月3日）。'
           '名义终止：1396年（维丁陷落，保加利亚第二帝国之通行终年；不列颠百科）。')
PH[BUL] = d.rephase(BUL, [
    P(1185, 1207, 'Peter, Asen and Kaloyan', '彼得、阿森与卡洛扬',
      'From the revolt of 1185: Tryavna (1190), Kaloyan\'s wars with Byzantium, Serbia and Hungary, the union with Rome (1204), Adrianople (1205), until Kaloyan\'s death (1207).',
      '自1185年起事起：特里亚夫纳之战（1190年），卡洛扬与拜占庭、塞尔维亚及匈牙利之战，与罗马合一（1204年），阿德里安堡之战（1205年），至卡洛扬卒（1207年）止。'),
    P(1207, 1241, 'Boril and Ivan Asen II', '博里尔与伊万·阿森二世',
      'From Boril\'s accession (1207): Ivan Asen II\'s seizure of the throne (1218), Klokotnitsa (1230), the restored patriarchate (1235), until his death (1241).',
      '自博里尔即位（1207年）起：伊万·阿森二世夺位（1218年），克罗科特尼察之战（1230年），重建牧首区（1235年），至其卒（1241年）止。'),
    P(1241, 1256, 'The last Asens', '末代阿森诸帝',
      'From Kaliman I\'s accession (1241): the regency and the Mongol tribute, the Nicaean conquests in Thrace and Macedonia, Michael Asen\'s treaty and murder, until '
      'Kaliman II (1256).',
      '自卡利曼一世即位（1241年）起：摄政与向蒙古纳贡，尼西亚夺取色雷斯与马其顿，米哈伊尔·阿森之条约及遇害，至卡利曼二世（1256年）止。'),
    P(1256, 1280, 'Constantine Tikh and Ivaylo', '君士坦丁·提赫与伊瓦伊洛',
      'From the end of the Asen male line (1256; Ph2 b): Mitso Asen and Rostislav, Constantine Tikh\'s victory, the Byzantine and Mongol wars, Ivaylo\'s rising (1277–1280), '
      'until George Terter (1280).',
      '自阿森家族男系断绝（1256年；Ph2 b）起：米措·阿森与罗斯季斯拉夫，君士坦丁·提赫之胜，与拜占庭及蒙古之战，伊瓦伊洛起义（1277—1280年），至格奥尔基·特尔特尔（1280年）止。'),
    P(1280, 1292, 'George I Terter', '格奥尔基一世·特尔特尔',
      'From George Terter\'s election (1280; Ph2 b): the loss of Thrace, Nogai\'s raids and the vassalage of 1285, until his flight (1292).',
      '自格奥尔基·特尔特尔当选（1280年；Ph2 b）起：失色雷斯，那海之劫掠与1285年之臣属，至其出逃（1292年）止。'),
    P(1300, 1323, 'Theodore Svetoslav and George II', '特奥多尔·斯韦托斯拉夫与格奥尔基二世',
      'From Chaka\'s fall (1300; Ph2 c): the nobles and pretenders subdued, Skafida (1304) and the peace of 1307, the grain trade, George II\'s war in Thrace, until the '
      'Shishman election (1323).',
      '自恰卡倒台（1300年；Ph2 c）起：平定诸贵族与觊觎者，斯卡菲达之战（1304年）与1307年和约，谷物贸易，格奥尔基二世之色雷斯战事，至希什曼当选（1323年）止。'),
    P(1323, 1331, 'Michael Asen III', '米哈伊尔·阿森三世',
      'From the election of Michael Shishman, despot of Vidin (1323; Ph2 b): the Byzantine peace and marriage (1324), the war with Serbia and his death at Velbazhd (1330), '
      'Ivan Stephen, until the coup (1331).',
      '自维丁专制君主米哈伊尔·希什曼当选（1323年；Ph2 b）起：与拜占庭和约及联姻（1324年），与塞尔维亚之战及其死于韦尔巴兹德（1330年），伊万·斯特凡，至政变（1331年）止。',
      short=('a change of ruling house (Ph2 b) at each end', '两端皆为统治家族更替（Ph2 b）')),
    P(1331, 1371, 'Ivan Alexander', '伊万·亚历山大',
      'From Ivan Alexander\'s accession (1331; Ph2 b): Rusokastro (1332), the Tarnovo literary school, the Ottoman raids, Vidin given to Ivan Sratsimir (1356), the Hungarian '
      'occupation of Vidin (1365–1369) and the Savoyard crusade (1366), until his death (1371).',
      '自伊万·亚历山大即位（1331年；Ph2 b）起：鲁索卡斯特罗之战（1332年），特尔诺沃文学派，奥斯曼劫掠，以维丁授伊万·斯拉齐米尔（1356年），匈牙利占领维丁（1365—1369年）与萨伏依十字军（1366年），至其卒（1371年）止。'),
    P(1371, 1395, 'Ivan Shishman at Tarnovo', '伊万·希什曼治下之特尔诺沃',
      'From the division at Ivan Alexander\'s death (1371; Ph3: Vidin lost): Ottoman vassalage, the war with Wallachia, Sofia lost (1385), the campaigns of 1388 and the fall '
      'of Tarnovo (1393), until Nikopol (1395).',
      '自伊万·亚历山大卒时之分裂（1371年；Ph3：失维丁）起：臣属奥斯曼，与瓦拉几亚之战，失索非亚（1385年），1388年之战与特尔诺沃陷落（1393年），至尼科波尔（1395年）止。')],
    source=SRC_B, reason='re-phased over both spans (D1 a, D2 a)')

# --- Syrmia (P00608): the realm of Stefan Dragutin, gap 1319–1321
assert [(s['start'], s['end']) for s in d.spans(SYR)] == [('1282', '1325')]
d.set_polity(SYR, source=SRC_W, enwiki='Realm of Stefan Dragutin', wikidata='Q6412664', present_day_codes='SRB;BIH')
d.set_span(SYR, 1, end=1324, source=SRC_W)
d.add_gap(SYR, last_year=1319, resume_year=1321, source=SRC_W, reason_en='Milutin invaded and imprisoned Vladislav II (1319)')
d.set_span(SYR, 1, start_precision=X, end_precision=X, certainty=PR, source=SRC_W,
           note_en=TAG[0] + 'The realm of Stefan Dragutin, who gave the Serbian throne to Milutin at Deževo (1282) and kept Rudnik and the upper Drina; Ladislaus IV gave him the '
           'banates of Mačva with Belgrade, Usora and Soli (1284), held as a Hungarian vassal until royal power in Hungary collapsed (c. 1301). He made war on Milutin '
           '(1301–1312) and took Braničevo (c. 1291) (I1, V3). Ends when Milutin invaded and imprisoned Dragutin\'s son Stefan Vladislav II (1319); the Hungarians took Mačva and Belgrade.',
           note_zh=TAG[1] + '斯特凡·德拉古廷之国，其于德热沃（1282年）将塞尔维亚王位让予米卢廷而保留鲁德尼克与德里纳河上游；拉迪斯拉斯四世授以马奇瓦（连同贝尔格莱德）、乌索拉与索利诸巴纳特（1284年），'
           '以匈牙利封臣据之至匈牙利王权崩溃（约1301年）。其与米卢廷交战（1301—1312年）并取布拉尼切沃（约1291年）（I1，V3）。1319年米卢廷入侵、囚德拉古廷之子斯特凡·弗拉迪斯拉夫二世而止；匈牙利人取马奇瓦与贝尔格莱德。')
d.set_span(SYR, 2, start_precision=X, end_precision=X, certainty=PR, source=SRC_W,
           note_en='After a gap (1319–1321: Serbian and Hungarian occupation), Stefan Vladislav II, freed at Milutin\'s death, recovered his father\'s lands with Hungarian and '
           'Bosnian help and claimed the Serbian throne (1321; §3.3: the same king, two years). Ends when Dečanski\'s supporters defeated him and he withdrew to Hungary (1324).',
           note_zh='经中断（1319—1321年：塞尔维亚与匈牙利占领）后，米卢廷卒后获释之斯特凡·弗拉迪斯拉夫二世借匈牙利与波斯尼亚之助收复其父之地并争夺塞尔维亚王位（1321年；§3.3：同一国王，两年）。'
           '1324年为德恰尼之支持者所败、退往匈牙利而止。')
PH[SYR] = d.rephase(SYR, [
    P(1282, 1319, 'Stefan Dragutin', '斯特凡·德拉古廷',
      'From the abdication at Deževo (1282): the Hungarian banates (1284), Braničevo and Kučevo, the war with Milutin (1301–1312), Vladislav II (1316), until Milutin\'s invasion (1319).',
      '自德热沃逊位（1282年）起：匈牙利诸巴纳特（1284年），布拉尼切沃与库切沃，与米卢廷之战（1301—1312年），弗拉迪斯拉夫二世（1316年），至米卢廷入侵（1319年）止。'),
    P(1321, 1324, 'Stefan Vladislav II restored', '斯特凡·弗拉迪斯拉夫二世复位',
      'From Vladislav\'s return (1321; Ph2 c): his claim to the Serbian throne against Dečanski, until his defeat and flight (1324).',
      '自弗拉迪斯拉夫返回（1321年；Ph2 c）起：与德恰尼争夺塞尔维亚王位，至其战败出逃（1324年）止。')],
    source=SRC_W, reason='re-phased over both spans')

# --- the District of Branković (P00670): 1389–1396 (D5 a)
assert [(s['start'], s['end']) for s in d.spans(BRA)] == [('1371', '1412')]
d.set_polity(BRA, source=SRC, enwiki='District of Branković', wikidata='Q3623202', present_day_codes='SRB;XKX;MKD;MNE', founder_en='Vuk Branković', founder_zh='武克·布兰科维奇')
d.set_span(BRA, 1, start=1389, end=1396, start_precision=X, end_precision=X, certainty=PR, source=SRC, drop_phases=True,
           note_en=TAG[0] + 'The lands of Vuk Branković in Kosovo, Metohija and the Raška region with Skopje and Prizren, which he held from 1371 with the title gospodin under '
           'Prince Lazar, his father-in-law (enwiki; D5 a: a member of Lazar\'s realm, I5 V3). After Kosovo (1389) Vuk was the strongest Serbian lord on his own: he refused '
           'Ottoman vassalage until Skopje fell (1392), then dealt with Hungary and Venice; Bayezid I gave most of his lands to Stefan Lazarević for his part in Sigismund\'s '
           'crusade (1396) and Vuk died in captivity (1397). His sons held part of the lands as Ottoman vassals until Đurađ was reconciled with the Despotate (1412; X record). '
           'Nominal start: 1371 (Vuk\'s lordship under Lazar).',
           note_zh=TAG[1] + '武克·布兰科维奇在科索沃、梅托希亚与拉什卡地区连同斯科普里与普里兹伦之领地，其自1371年以“戈斯波丁”（领主）称号在其岳父拉扎尔公爵之下据有（英文维基；D5 a：拉扎尔国之成员，I5 V3）。'
           '科索沃之战（1389年）后武克为最强之自主塞尔维亚领主：拒绝臣属奥斯曼至斯科普里陷落（1392年），继与匈牙利及威尼斯交通；巴耶塞特一世因其参与西吉斯蒙德之十字军而以其大部领地授斯特凡·拉扎列维奇（1396年），'
           '武克死于囚中（1397年）。其诸子以奥斯曼藩属据部分领地，至久拉吉与专制国和解（1412年；另行记录）。名义起始：1371年（拉扎尔治下之武克领地）。')
PH[BRA] = d.rephase(BRA, [
    P(1389, 1396, 'Vuk Branković after Kosovo', '科索沃之战后之武克·布兰科维奇',
      'From the Battle of Kosovo (1389): resistance to Bayezid, Skopje lost (1392), contacts with Sigismund and Venice, until Bayezid took the lands (1396).',
      '自科索沃之战（1389年）起：抵抗巴耶塞特，失斯科普里（1392年），与西吉斯蒙德及威尼斯交通，至巴耶塞特夺其领地（1396年）止。')],
    source=SRC, reason='re-cut to 1389–1396 (D5 a)')

# --- the Serbian Despotate (P00669): dependency gap 1390–1402 (D3 a); span 2 to 1441
assert [(s['start'], s['end']) for s in d.spans(DES)] == [('1371', '1439'), ('1444', '1459')]
d.set_polity(DES, source=SRC, enwiki='Serbian Despotate', wikidata='Q878319', present_day_codes='SRB;XKX;MNE;BIH')
d.add_gap(DES, last_year=1390, resume_year=1402, source=SRC, reason_en='D3 a: Ottoman suzerainty accepted by Milica (1390)')
d.set_span(DES, 2, end=1441, source=SRC)
d.set_span(DES, 1, start_precision=X, end_precision=X, certainty=PR, source=SRC,
           note_en=TAG[0] + 'Moravian Serbia, the realm of Prince Lazar Hrebeljanović, who left Uroš V\'s court as a regional lord (1363/1365) and ruled on his own from the empire\'s '
           'end (1371): he defeated Nikola Altomanović with Tvrtko I (1373), took Braničevo (1379), held Lazar\'s Hungarian connection and fought the Ottomans (Dubravnica 1381, '
           'Pločnik 1386, Kosovo 1389). Ends when his widow Milica accepted Ottoman suzerainty (1390): Stefan Lazarević then served in the sultan\'s wars (Rovine 1395, Nicopolis 1396, '
           'Ankara 1402) without wars or treaties of his own (I5 V3; D3 a; the screening\'s reading of Ottoman vassals).',
           note_zh=TAG[1] + '摩拉维亚塞尔维亚，拉扎尔·赫雷别利亚诺维奇公爵之国，其以地方领主身份离开乌罗什五世宫廷（1363/1365年），自帝国终结（1371年）起自主统治：与特夫尔特科一世击败尼古拉·阿尔托马诺维奇（1373年），'
           '取布拉尼切沃（1379年），与匈牙利交通并抗击奥斯曼（杜布拉夫尼察1381年、普洛奇尼克1386年、科索沃1389年）。1390年其遗孀米利察接受奥斯曼宗主权而止：此后斯特凡·拉扎列维奇为苏丹作战'
           '（罗维讷1395年、尼科波利斯1396年、安卡拉1402年），无自身之战争或条约（I5 V3；D3 a；筛选对奥斯曼藩属之解读）。')
d.set_span(DES, 2, start_precision=X, end_precision=X, certainty=PR, source=SRC,
           note_en='After a gap (1390–1402: dependency gap under Ottoman suzerainty, the Lazarević government in place), Stefan Lazarević, made despot at Constantinople after Ankara, '
           'acted on his own: he fought his brother Vuk and the Brankovići at Tripolje (1402), became Sigismund\'s vassal with Belgrade (1403/1404) and took sides in the Ottoman '
           'civil war (§3.3a dependency gap; D3 a). Zeta came to him (1421); Đurađ Branković, Lazar\'s grandson through his daughter, succeeded (1427, §3.2). Ends when Novo Brdo '
           'fell to Murad II (27 June 1441); Smederevo had fallen on 18 August 1439, and the last Zetan towns fell in March 1442.',
           note_zh='经中断（1390—1402年：奥斯曼宗主权下之依附中断，拉扎列维奇政府仍在）后，安卡拉之战后于君士坦丁堡受封专制君主之斯特凡·拉扎列维奇自主行事：于特里波列与其弟武克及布兰科维奇家族交战（1402年），'
           '以贝尔格莱德为西吉斯蒙德之封臣（1403/1404年），并于奥斯曼内战中择边（§3.3a依附中断；D3 a）。泽塔归之（1421年）；拉扎尔之外孙久拉吉·布兰科维奇继位（1427年，§3.2）。'
           '1441年6月27日新布尔多陷于穆拉德二世而止；斯梅代雷沃已于1439年8月18日陷落，最后之泽塔诸城于1442年3月陷落。')
d.set_span(DES, 3, start_precision=X, end_precision=X, certainty=C, source=SRC,
           note_en='After a gap (1441–1444: Ottoman rule; Đurađ in Hungary), Đurađ Branković was restored by the Peace of Szeged (August 1444; §3.3: the same despot, three years). '
           'Ends with the surrender of Smederevo to Mehmed II (20 June 1459). The titular despots in Hungary (1471–1537) are X1021.',
           note_zh='经中断（1441—1444年：奥斯曼统治；久拉吉在匈牙利）后，久拉吉·布兰科维奇依塞格德和约复位（1444年8月；§3.3：同一专制君主，三年）。1459年6月20日斯梅代雷沃向穆罕默德二世投降而止。'
           '匈牙利之名义专制君主（1471—1537年）见X1021。')
PH[DES] = d.rephase(DES, [
    P(1371, 1390, 'Prince Lazar\'s Moravian Serbia', '拉扎尔公爵之摩拉维亚塞尔维亚',
      'From Lazar\'s rise after the Maritsa (1371): Altomanović defeated (1373), Braničevo (1379), Dubravnica and Pločnik, Kosovo (1389) and Milica\'s regency, until Ottoman '
      'suzerainty (1390).',
      '自马里查河之战后拉扎尔崛起（1371年）起：击败阿尔托马诺维奇（1373年），布拉尼切沃（1379年），杜布拉夫尼察与普洛奇尼克之战，科索沃之战（1389年）与米利察摄政，至奥斯曼宗主权（1390年）止。'),
    P(1402, 1427, 'Despot Stefan Lazarević', '专制君主斯特凡·拉扎列维奇',
      'From the despot\'s title and Tripolje (1402; Ph2 c): Belgrade the capital (1404), the war with Vuk Lazarević, the Ottoman interregnum (Kosmidion 1410, Çamurlu 1413), '
      'Srebrenica and Zeta (1421), until his death (1427).',
      '自受专制君主称号与特里波列之战（1402年；Ph2 c）起：以贝尔格莱德为都（1404年），与武克·拉扎列维奇之战，奥斯曼空位期（科斯米迪翁1410年、恰穆尔卢1413年），斯雷布雷尼察与泽塔（1421年），至其卒（1427年）止。'),
    P(1427, 1441, 'Đurađ Branković', '久拉吉·布兰科维奇',
      'From Đurađ\'s accession (1427): Belgrade returned to Hungary, Smederevo built (1428–1430), Ottoman invasions (1437–1439), until Novo Brdo fell (1441).',
      '自久拉吉即位（1427年）起：贝尔格莱德归还匈牙利，修建斯梅代雷沃（1428—1430年），奥斯曼入侵（1437—1439年），至新布尔多陷落（1441年）止。'),
    P(1444, 1459, 'The restored despotate', '复位之专制国',
      'From the Peace of Szeged (1444; Ph2 c): the Srebrenica war with Bosnia, Ottoman invasions (1454–1455) and Novo Brdo lost, Lazar Branković and the regency, Stephen '
      'Tomašević, until Smederevo surrendered (1459).',
      '自塞格德和约（1444年；Ph2 c）起：与波斯尼亚之斯雷布雷尼察战争，奥斯曼入侵（1454—1455年）与失新布尔多，拉扎尔·布兰科维奇与摄政，斯特凡·托马舍维奇，至斯梅代雷沃投降（1459年）止。')],
    source=SRC, reason='re-phased over three spans (D3 a)')

# --- the Lordship of Prilep (P00668): removed (D4 a); its capital term is left unused (V12)
d.remove_polity(PRI, source=SRC,
                reason_en='S270 D4 a: King Marko Mrnjavčević held Prilep as an Ottoman vassal from the Maritsa (1371) until he fell at Rovine fighting for Bayezid I (1395); he '
                'lost Ohrid, Kastoria and Prizren to other lords and made no war or treaty of his own (I5 V3). Recorded with the Dejanović and Voden lords (X record).',
                reason_zh='S270 D4 a：国王马尔科·姆尔尼亚夫切维奇自马里查河之战（1371年）起以奥斯曼藩属据普里莱普，至其为巴耶塞特一世作战死于罗维讷（1395年）；'
                '其失奥赫里德、卡斯托里亚与普里兹伦于他人，无自身之战争或条约（I5 V3）。与德扬诺维奇家族及沃登领主一并记录。')
d.delete_term('places', 'place.prilep', reason='unused after the removal of P00668 (V12; D4 a)', source=SRC)

# ------------------------------------------------------------------ 2. adds, in era order (screening C086, C089; X1119)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields=dict(region_id=SE, evidence_tier='A', **fields), spans=spans, phases=phases, ratings={}, source=src, reason_en=why)

DOB = ADD(dict(name_en='Despotate of Dobruja', name_zh='多布罗加专制国', present_day_codes='BGR;ROU', founder_en='Balik', founder_zh='巴利克',
               wikidata='Q542165', enwiki='Despotate of Dobruja'),
          [SP(1346, 1388, TAG[0] + 'Added (screening C086): the Black Sea principality of Karvuna, held by Balik in the 1340s, who sent 1,000 soldiers under his brothers to help '
              'Anna of Savoy in the Byzantine civil war (1346). Dobrotitsa (1347–1386), despot from 1357, took Midia, Emona and Kozyak and was given Varna (1366); his fleet fought '
              'the Genoese (1370s), he tried to set his son-in-law on the throne of Trebizond (1373) and joined the blockade of Constantinople (1379): a nominal subject of Ivan '
              'Alexander who made his own wars (I1, V3). Ivanko made peace with Murad I (1386) and a treaty with Genoa (1387); the Ottoman campaign of 1388 took his lands and he '
              'accepted vassalage (Varna fell in 1389). Nominal end: 1399 (Ivanko, restored with Ottoman help after a Wallachian invasion, held part of Dobruja as an Ottoman '
              'vassal; Mircea of Wallachia held it in 1406–1411; enwiki).',
              TAG[1] + '新增（筛选C086）：黑海之卡尔武纳公国，1340年代由巴利克据有，其于拜占庭内战中遣诸弟率千人援萨伏依的安娜（1346年）。多布罗蒂察（1347—1386年）自1357年为专制君主，取米迪亚、埃莫纳与科扎克，'
              '并获瓦尔纳（1366年）；其舰队与热那亚人交战（1370年代），欲立其婿为特拉布宗皇帝（1373年），并参与封锁君士坦丁堡（1379年）：为伊万·亚历山大名义上之臣属而自行作战（I1，V3）。'
              '伊万科与穆拉德一世媾和（1386年）并与热那亚订约（1387年）；1388年奥斯曼之役夺其地，其接受臣属（瓦尔纳1389年陷落）。名义终止：1399年（伊万科于瓦拉几亚入侵后借奥斯曼之助复位，'
              '以奥斯曼藩属据多布罗加部分；1406—1411年瓦拉几亚之米尔恰据之；英文维基）。', sp=CI, ep=X, cert=PR, src=SRC_W)],
          [P(1346, 1388, 'Balik, Dobrotitsa and Ivanko', '巴利克、多布罗蒂察与伊万科',
             'From Balik\'s part in the Byzantine civil war (c. 1346): Dobrotitsa\'s despotate at Kaliakra, Varna (1366), the wars with Genoa and Trebizond, the blockade of 1379, '
             'Ivanko\'s treaties, until the Ottoman conquest (1388).',
             '自巴利克参与拜占庭内战（约1346年）起：多布罗蒂察于卡利阿克拉之专制国，瓦尔纳（1366年），与热那亚及特拉布宗之战，1379年之封锁，伊万科之条约，至奥斯曼征服（1388年）止。')],
          SRC_W, 'S270: the Despotate of Dobruja (c. 1346–1388), screening C086')
SIM = ADD(dict(name_en='Realm of Simeon Uroš', name_zh='西美昂·乌罗什之国', present_day_codes='GRC;ALB', founder_en='Simeon Uroš', founder_zh='西美昂·乌罗什',
               note_en='No enwiki article on the state (enwiki "Simeon Uroš" is a biography); named in the manner of the enwiki "Realm of Stefan Dragutin".',
               note_zh='英文维基无该国条目（“西美昂·乌罗什”为人物条目）；名称仿英文维基“斯特凡·德拉古廷之国”。'),
          [SP(1356, 1373, TAG[0] + 'Added (X1119 re-tested, D8 a): Simeon Uroš Palaiologos, Dušan\'s half-brother and governor of Epirus and Acarnania (1347/48–1355), driven out by '
              'Nikephoros II, proclaimed himself "Emperor of the Serbs and Greeks" at Kastoria in rivalry with Uroš V (1356), invaded Zeta (1358), took Thessaly and Epirus after '
              'Nikephoros\'s death (1359) and ruled from Trikala. He recognised Radoslav Hlapen\'s conquests, made the Albanian leaders Spata and Losha despots of Arta and '
              'Angelokastron and his son-in-law Thomas Preljubović despot at Ioannina (1366/1367), and endowed the Meteora monasteries (I1, V3). His son John Uroš succeeded (1370) and '
              'abdicated to become a monk (1373); the Caesar Alexios Angelos Philanthropenos then held Thessaly under Byzantine suzerainty (X1119).',
              TAG[1] + '新增（X1119再检验，D8 a）：西美昂·乌罗什·帕列奥罗格斯，杜尚之异母弟、伊庇鲁斯与阿卡纳尼亚总督（1347/1348—1355年），为尼基弗鲁斯二世所逐，于卡斯托里亚自立为“塞尔维亚人与希腊人之皇帝”与乌罗什五世相抗（1356年），'
              '侵泽塔（1358年），尼基弗鲁斯卒（1359年）后取色萨利与伊庇鲁斯，以特里卡拉为治所。其承认拉多斯拉夫·赫拉彭之征服，立阿尔巴尼亚首领什帕塔与洛沙为阿尔塔与安格洛卡斯特隆专制君主，'
              '立其婿托马斯·普雷柳博维奇为约阿尼纳专制君主（1366/1367年），并捐建迈泰奥拉诸修道院（I1，V3）。其子约翰·乌罗什继位（1370年），1373年退位为修士；此后恺撒阿列克修斯·安格洛斯·菲兰特罗佩诺斯在拜占庭宗主权下据有色萨利（X1119）。',
              cert=PR, src=SRC_W)],
          [P(1356, 1373, 'Simeon Uroš and John Uroš', '西美昂·乌罗什与约翰·乌罗什',
             'From the proclamation at Kastoria (1356): the failed invasion of Zeta (1358), Thessaly and Epirus taken (1359), the court at Trikala and the Albanian despots, '
             'John Uroš (1370), until his abdication (1373).',
             '自于卡斯托里亚称帝（1356年）起：侵泽塔失败（1358年），取色萨利与伊庇鲁斯（1359年），特里卡拉之宫廷与阿尔巴尼亚诸专制君主，约翰·乌罗什（1370年），至其退位（1373年）止。')],
          SRC_W, 'S270: the realm of Simeon Uroš (1356–1373), X1119 re-tested, D8 a')
VID = ADD(dict(name_en='Tsardom of Vidin', name_zh='维丁沙皇国', present_day_codes='BGR;SRB;ROU', founder_en='Ivan Sratsimir', founder_zh='伊万·斯拉齐米尔',
               wikidata='Q927154', enwiki='Tsardom of Vidin'),
          [SP(1371, 1396, TAG[0] + 'Added (screening C086, D1 a): Ivan Alexander gave Vidin and its lands to his eldest son Ivan Sratsimir, co-emperor since 1337, when he made Ivan '
              'Shishman his heir (1356); the appanage was occupied by Hungary (1365–1369) and recovered with Wallachian and Dobrujan help. At his father\'s death (17 February 1371) '
              'Sratsimir broke with Tarnovo, fought Ivan Shishman over the succession and Sofia, and put the see of Vidin under Constantinople (History Files: fully independent '
              'in 1371) (I1, V3). An Ottoman tributary from about 1388, he joined Sigismund\'s crusade; after Nicopolis Bayezid I took Vidin (1396) and Sratsimir was taken '
              'prisoner. Nominal start: 1356 (the appanage under Ivan Alexander; D1 b). Nominal end: 1422 (his son Constantine II held part of the land, probably as an Ottoman '
              'vassal; disputed, X record).',
              TAG[1] + '新增（筛选C086，D1 a）：伊万·亚历山大立伊万·希什曼为继承人时（1356年），以维丁及其地授其长子即1337年起为共治皇帝之伊万·斯拉齐米尔；该封地为匈牙利占领（1365—1369年），借瓦拉几亚与多布罗加之助收复。'
              '其父卒（1371年2月17日）时斯拉齐米尔与特尔诺沃决裂，与伊万·希什曼争夺继承与索非亚，并将维丁主教区归君士坦丁堡（History Files：1371年完全独立）（I1，V3）。'
              '约1388年起为奥斯曼纳贡者，其参加西吉斯蒙德之十字军；尼科波利斯之战后巴耶塞特一世取维丁（1396年），斯拉齐米尔被俘。名义起始：1356年（伊万·亚历山大治下之封地；D1 b）。'
              '名义终止：1422年（其子君士坦丁二世或以奥斯曼藩属据部分土地；有争议，另行记录）。', src=SRC_B)],
          [P(1371, 1396, 'Ivan Sratsimir', '伊万·斯拉齐米尔',
             'From the break with Tarnovo (1371): the dispute over Sofia, the Vidin see under Constantinople, Ottoman tribute (c. 1388), until the fall of Vidin after Nicopolis (1396).',
             '自与特尔诺沃决裂（1371年）起：争夺索非亚，维丁主教区归君士坦丁堡，向奥斯曼纳贡（约1388年），至尼科波利斯之战后维丁陷落（1396年）止。')],
          SRC_B, 'S270: the Tsardom of Vidin (1371–1396), screening C086, D1 a')
ZEB = ADD(dict(name_en='Lordship of Zeta', name_zh='泽塔领地', present_day_codes='MNE;ALB', founder_en='Balša I and his sons', founder_zh='巴尔沙一世及其诸子',
               wikidata='Q8069734', enwiki='Zeta under the Balšići'),
          [SP(1371, 1421, TAG[0] + 'Added (screening C089, D7 a): the Balšić lordship of Zeta. Balša I and his sons took Lower Zeta (by 1360) and Upper Zeta (after 1362) as provincial '
              'lords of Uroš V. From the empire\'s end (1371) Đurađ I ruled on his own with his own coinage, joined Lazar and Tvrtko against Altomanović (1373) and fought Bosnia '
              'over Trebinje and Konavle; Balša II took Durazzo and fell at Savra (1385); Đurađ II played Venice against the Ottomans over Shkodër (ceded to Venice, 1396) and fought '
              'at Tripolje (1402); Balša III fought Venice (1405–1413, 1418–1421) (I1, V3). Ends when Balša III, dying, left Zeta to his uncle Despot Stefan Lazarević (1421). '
              'Nominal start: c. 1362 (the Balšići held Zeta as provincial lords under Uroš V; D7 b).',
              TAG[1] + '新增（筛选C089，D7 a）：巴尔希奇家族之泽塔领地。巴尔沙一世及其诸子以乌罗什五世之省级领主身份取下泽塔（1360年前）与上泽塔（1362年后）。自帝国终结（1371年）起久拉吉一世自主统治并自铸钱币，'
              '与拉扎尔及特夫尔特科共击阿尔托马诺维奇（1373年），并与波斯尼亚争夺特雷比涅与科纳夫莱；巴尔沙二世取都拉佐、阵亡于萨夫拉（1385年）；久拉吉二世以斯库台周旋于威尼斯与奥斯曼之间（1396年割予威尼斯），'
              '并参战于特里波列（1402年）；巴尔沙三世与威尼斯交战（1405—1413、1418—1421年）（I1，V3）。1421年巴尔沙三世临终以泽塔传其舅专制君主斯特凡·拉扎列维奇而止。'
              '名义起始：约1362年（巴尔希奇家族以乌罗什五世之省级领主据泽塔；D7 b）。', src=SRC)],
          [P(1371, 1385, 'Đurađ I and Balša II', '久拉吉一世与巴尔沙二世',
             'From the end of the Serbian Empire (1371): the war with Altomanović (1373), the conflict with Tvrtko over Kotor and the coast, Balša II\'s Albanian conquests, until '
             'his death at Savra (1385).',
             '自塞尔维亚帝国终结（1371年）起：与阿尔托马诺维奇之战（1373年），与特夫尔特科争夺科托尔与海岸，巴尔沙二世征服阿尔巴尼亚，至其阵亡于萨夫拉（1385年）止。'),
           P(1385, 1421, 'Đurađ II and Balša III', '久拉吉二世与巴尔沙三世',
             'From Đurađ II\'s accession (1385): the Crnojević and Dukagjini rivals, Shkodër ceded to Venice (1396), Tripolje (1402), Balša III\'s wars with Venice, until he left Zeta '
             'to Stefan Lazarević (1421).',
             '自久拉吉二世即位（1385年）起：茨尔诺耶维奇与杜卡吉尼之对手，斯库台割予威尼斯（1396年），特里波列之战（1402年），巴尔沙三世与威尼斯之战，至其以泽塔传斯特凡·拉扎列维奇（1421年）止。')],
          SRC, 'S270: the Lordship of Zeta of the Balšići (1371–1421), screening C089, D7 a')
SAV = ADD(dict(name_en='Duchy of Saint Sava', name_zh='圣萨瓦公国', present_day_codes='BIH;HRV;MNE;SRB', founder_en='Stjepan Vukčić Kosača', founder_zh='斯捷潘·武克契奇·科萨查',
               wikidata='Q106311455', enwiki='Duchy of Saint Sava'),
          [SP(1448, 1482, TAG[0] + 'Added (screening C089, D6 a): the domain of the Kosača, grand dukes of Bosnia (Sandalj Hranić 1392–1435, Stjepan Vukčić from 1435), from Hum and '
              'Travunija to the Lim and the upper Drina. Stjepan, at war with King Stephen Thomas and the vassal of Alfonso V of Naples (1444), took the title herceg (autumn 1448; '
              '"of Saint Sava" from 1449), allied with Despot Đurađ against the crown (1448–1449), was named with Naples in the peace of 1450 and besieged Ragusa for Konavle '
              '(1451–1454) (I1, V3). The Ottomans took the east (1465); his sons Vladislav and Vlatko divided the rest (1466), Vlatko an Ottoman vassal from 1470 who balanced '
              'Venice, Hungary and Naples. Ends when Novi fell to the Ottomans (December 1481 – January 1482). Nominal start: 1435 (Stjepan Vukčić head of the Kosača; D6 b).',
              TAG[1] + '新增（筛选C089，D6 a）：科萨查家族之领地，其为波斯尼亚大公爵（桑达尔·赫拉尼奇1392—1435年，斯捷潘·武克契奇1435年起），自胡姆与特拉武尼亚至利姆河与德里纳河上游。'
              '斯捷潘与国王斯特凡·托马什交战并为那不勒斯之阿方索五世之封臣（1444年），取黑塞格称号（1448年秋；1449年起称“圣萨瓦”），与专制君主久拉吉结盟反王室（1448—1449年），'
              '于1450年和约中列为那不勒斯一方，并为科纳夫莱围攻拉古萨（1451—1454年）（I1，V3）。奥斯曼取其东部（1465年）；其子弗拉迪斯拉夫与弗拉特科分其余地（1466年），'
              '弗拉特科自1470年为奥斯曼藩属，周旋于威尼斯、匈牙利与那不勒斯之间。诺维陷于奥斯曼（1481年12月—1482年1月）而止。名义起始：1435年（斯捷潘·武克契奇为科萨查家族之首；D6 b）。', cert=PR, src=SRC_W)],
          [P(1448, 1466, 'Herceg Stjepan Vukčić Kosača', '黑塞格斯捷潘·武克契奇·科萨查',
             'From the ducal title (1448): the alliance with Đurađ Branković, the war with Ragusa (1451–1454), the Neapolitan charter (1454), the Ottoman conquest of Bosnia (1463) '
             'and of the east (1465), until his death (1466).',
             '自取公爵称号（1448年）起：与久拉吉·布兰科维奇结盟，与拉古萨之战（1451—1454年），那不勒斯特许状（1454年），奥斯曼征服波斯尼亚（1463年）及其东部（1465年），至其卒（1466年）止。'),
           P(1466, 1482, 'Vlatko Hercegović', '弗拉特科·黑塞格维奇',
             'From the division among the sons (1466): Vladislav\'s departure to Hungary (1467), Vlatko\'s Ottoman vassalage (1470) and the Venetian war, until the fall of Novi (1482).',
             '自诸子分地（1466年）起：弗拉迪斯拉夫赴匈牙利（1467年），弗拉特科臣属奥斯曼（1470年）与威尼斯战争，至诺维陷落（1482年）止。')],
          SRC_W, 'S270: the Duchy of Saint Sava (1448–1482), screening C089, D6 a')
ZEC = ADD(dict(name_en='Principality of Zeta', name_zh='泽塔公国', present_day_codes='MNE;ALB', founder_en='Stefan I Crnojević', founder_zh='斯特凡一世·茨尔诺耶维奇',
               wikidata='Q8069735', enwiki='Zeta under the Crnojevići'),
          [SP(1451, 1496, TAG[0] + 'Added (screening C089, D7 a): Stefan Crnojević, head of his family in Upper Zeta (c. 1451), took Zeta from the weakened Despotate; his agreement with '
              'Venice (1455) recognised a nominal Venetian supremacy and left Zeta independent in practice. Ivan Crnojević (1465) fought Venice for Kotor and then the Ottomans '
              'with Venice (Shkodër 1474, 1478), moved his capital from Žabljak to Cetinje (1482), and his son Đurađ printed the first South Slavic books at Cetinje (1493) (I1, V3; '
              'Britannica). Ends when the Ottomans forced Đurađ to leave (1496). Nominal end: 1499 (his brother Stefan II as an Ottoman vassal until Zeta was put in the sanjak of Scutari).',
              TAG[1] + '新增（筛选C089，D7 a）：上泽塔茨尔诺耶维奇家族之首斯特凡·茨尔诺耶维奇（约1451年）自衰弱之专制国手中取泽塔；其与威尼斯之协定（1455年）承认威尼斯名义上之宗主地位，而泽塔实际独立。'
              '伊万·茨尔诺耶维奇（1465年）与威尼斯争夺科托尔，继与威尼斯共抗奥斯曼（斯库台1474、1478年），自日阿布利亚克迁都采蒂涅（1482年），其子久拉吉于采蒂涅印行南斯拉夫首批书籍（1493年）（I1，V3；不列颠百科）。'
              '1496年奥斯曼迫久拉吉离去而止。名义终止：1499年（其弟斯特凡二世以奥斯曼藩属据之，至泽塔并入斯库台桑贾克）。', src=SRC)],
          [P(1451, 1465, 'Stefan I Crnojević', '斯特凡一世·茨尔诺耶维奇',
             'From Stefan\'s rise in Upper Zeta (1451): the struggle with the Despotate and the herceg, the agreement with Venice (1455), the end of the Despotate (1459), until his '
             'death (1465).',
             '自斯特凡于上泽塔崛起（1451年）起：与专制国及黑塞格之争，与威尼斯之协定（1455年），专制国终结（1459年），至其卒（1465年）止。'),
           P(1465, 1496, 'Ivan and Đurađ Crnojević', '伊万与久拉吉·茨尔诺耶维奇',
             'From Ivan\'s accession (1465): the war with Venice over Kotor, the Ottoman sieges of Shkodër (1474, 1478) and the peace of 1479, Cetinje (1482), Đurađ\'s press (1493), '
             'until his departure (1496).',
             '自伊万即位（1465年）起：与威尼斯争夺科托尔，奥斯曼围攻斯库台（1474、1478年）与1479年和约，采蒂涅（1482年），久拉吉之印刷所（1493年），至其离去（1496年）止。')],
          SRC, 'S270: the Principality of Zeta of the Crnojevići (1451–1496), screening C089, D7 a')
ADDS = (DOB, SIM, VID, ZEB, SAV, ZEC)

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(rid, pid_, name, s, e, nen, nzh, src, sp=X, ep=X, cert=C, **f):
    """Check a legacy row: assert its polity and name, then set years, precision, certainty and notes."""
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'])
    d.set_ruler(rid, source=src, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f); N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src, cert=C, sp=X, ep=X):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh); N_ADD += 1
def rows(pid_, role, title, table, src, cert=C):
    for t_ in table:
        en, zh, s, e, nen, nzh = t_[:6]
        o = t_[6] if len(t_) > 6 else {}
        add(pid_, o.get('role', role), o.get('title', title), en, zh, s, e, nen, nzh, src, cert=o.get('cert', cert), sp=o.get('sp', X), ep=o.get('ep', X))
def dele(rid, name, why, src):
    global N_DEL
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['name_en'] == name, (rid, r['name_en'])
    d.delete_ruler(rid, reason=why, source=src); N_DEL += 1

# --- Serbia (P00497): 22 legacy rows checked against "List of Serbian monarchs" and the reign articles; 3 added
L = ' (enwiki "List of Serbian monarchs")'
Lz = '（英文维基“塞尔维亚君主列表”）'
for rid, name, s, e, nen, nzh, kw in [
        ('R008208', 'Vukan', 1091, 1112, 'Grand prince, independent c. 1091 after Bodin\'s capture; last recorded in 1106, believed to have died c. 1112', '大公，博丁被俘后约1091年独立；最后见于1106年，约1112年卒', dict(sp=CI, ep=CI, cert=PR)),
        ('R008209', 'Uroš I', 1112, 1145, 'Cousin (or son) of Vukan; married his daughter Jelena to Béla II of Hungary (1131)', '武坎之堂弟（或其子）；以女耶莱娜嫁匈牙利贝拉二世（1131年）', dict(sp=CI, ep=CI, cert=PR)),
        ('R008210', 'Uroš II', 1145, 1153, 'Eldest son of Uroš I; swore loyalty to Manuel I (1150); ousted by his brother Desa (1153)', '乌罗什一世长子；向曼努埃尔一世效忠（1150年）；为其弟德萨所逐（1153年）', dict(sp=CI, cert=PR)),
        ('R008211', 'Desa', 1153, 1155, 'Ousted his brother (1153); Manuel I restored Uroš II (1155 or 1156) and gave Desa Dendra', '逐其兄（1153年）；曼努埃尔一世复立乌罗什二世（1155或1156年），以登德拉予德萨', dict(cert=PR)),
        ('R008212', 'Uroš II', 1155, 1162, 'Restored by Manuel I; briefly replaced by Beloš (1161–1162)', '为曼努埃尔一世复立；一度为贝洛什所代（1161—1162年）', dict(cert=PR)),
        ('R008213', 'Beloš', 1162, 1162, 'Count palatine of Hungary, instated by Manuel I and soon returned to Hungary', '匈牙利王宫伯，为曼努埃尔一世所立，旋返匈牙利', dict(cert=PR)),
        ('R008214', 'Desa', 1162, 1166, 'Grand prince again; deposed by Manuel I after his revolt (1165)', '再为大公；起事后为曼努埃尔一世所废（1165年）', dict(cert=PR)),
        ('R008215', 'Tihomir', 1165, 1166, 'Son of Zavida, a relative of Uroš II, put on the throne by Manuel I; overthrown by his brother Nemanja and drowned at Pantina (1166 or 1167)', '扎维达之子，乌罗什二世之亲属，为曼努埃尔一世所立；为其弟内马尼亚所推翻，溺死于潘蒂纳（1166或1167年）', dict(sp=CI, cert=PR)),
        ('R008216', 'Stefan Nemanja', 1166, 1196, 'Founder of the Nemanjić line; broke with Byzantium after 1180; abdicated (1196) and became the monk Symeon', '内马尼亚支系之祖；1180年后脱离拜占庭；逊位（1196年）为修士西美昂', {}),
        ('R008217', 'Stefan Nemanjić', 1196, 1202, 'Grand prince; driven out by his brother Vukan with Hungarian help (1202)', '大公；为其兄武坎借匈牙利之力所逐（1202年）', {}),
        ('R008218', 'Vukan Nemanjić', 1202, 1204, 'Eldest son of Nemanja; ruled as a Hungarian vassal (Emeric styled himself King of Serbia) until Stefan returned (1204)', '内马尼亚长子；以匈牙利封臣统治（埃默里克自称塞尔维亚国王），至斯特凡返回（1204年）', {}),
        ('R008219', 'Stefan Nemanjić', 1204, 1217, 'Grand prince again, with Cuman troops from Kaloyan; crowned king in 1217 (next row)', '借卡洛扬之库曼军再为大公；1217年加冕称王（见下条）', {}),
        ('R009394', 'Stefan Nemanjić', 1217, 1228, 'Stefan the First-Crowned, king from 1217; Sava archbishop of the autocephalous church (1219); abdicated (1227/1228)', '“首位加冕者”斯特凡，1217年起为国王；萨瓦为自主教会大主教（1219年）；逊位（1227/1228年）', {}),
        ('R009395', 'Stefan Radoslav', 1228, 1233, 'Son of Stefan; fled to Ragusa after a revolt (1233)', '斯特凡之子；起事后逃往拉古萨（1233年）', {}),
        ('R009396', 'Stefan Vladislav', 1234, 1243, 'Son of Stefan, king 1234–1243 (enwiki; some lists 1233); overthrown by his brother Uroš I, kept Zeta', '斯特凡之子，1234—1243年为国王（英文维基；或作1233年）；为其弟乌罗什一世所推翻，仍据泽塔', {}),
        ('R009397', 'Stefan Uroš I', 1243, 1276, 'Son of Stefan; the silver mines and Ragusan trade; overthrown by his son Dragutin (1276)', '斯特凡之子；银矿与拉古萨贸易；为其子德拉古廷所推翻（1276年）', {}),
        ('R009398', 'Stefan Dragutin', 1276, 1282, 'Took the throne with Hungarian help after Gacko (1276); gave it to Milutin at Deževo (1282) and kept his own realm (P00608)', '加茨科之战后借匈牙利之力夺位（1276年）；于德热沃让位米卢廷（1282年），另据己国（P00608）', {}),
        ('R009399', 'Stefan Milutin', 1282, 1321, 'Stefan Uroš II Milutin; Skopje and northern Macedonia; died 29 October 1321', '斯特凡·乌罗什二世·米卢廷；斯科普里与马其顿北部；1321年10月29日卒', {}),
        ('R009400', 'Stefan Dečanski', 1322, 1331, 'Stefan Uroš III; crowned January 1322 after defeating Konstantin; victor at Velbazhd (1330); deposed by his son Dušan (1331)', '斯特凡·乌罗什三世；击败康斯坦丁后于1322年1月加冕；韦尔巴兹德之战胜者（1330年）；为其子杜尚所废（1331年）', {}),
        ('R009401', 'Stefan Dušan', 1331, 1346, 'King from September 1331; proclaimed emperor at Serres (1345), crowned at Skopje (16 April 1346; next row)', '1331年9月起为国王；于塞雷斯称帝（1345年），于斯科普里加冕（1346年4月16日；见下条）', {}),
        ('R013253', 'Stefan Dušan', 1346, 1355, 'Emperor of the Serbs and Greeks; Dušan\'s Code (1349); died 20 December 1355', '塞尔维亚人与希腊人之皇帝；杜尚法典（1349年）；1355年12月20日卒', {}),
        ('R013254', 'Stefan Uroš V', 1355, 1371, 'Son of Dušan, crowned king 1346 and emperor at his death; died December 1371, the last Nemanjić ruler', '杜尚之子，1346年加冕为王，父卒继帝位；1371年12月卒，末代内马尼亚君主', {})]:
    chk(rid, SER, name, s, e, nen + L, nzh + Lz, SRC, **kw)
rows(SER, MON, KNG, [
    ('Stefan Konstantin', '斯特凡·康斯坦丁', 1321, 1322, 'Younger son of Milutin, crowned in 1321 and defeated by his brother Stefan Dečanski (1322)' + L, '米卢廷幼子，1321年加冕，为其兄斯特凡·德恰尼所败（1322年）' + Lz, dict(role=RIV)),
    ('Vukašin Mrnjavčević', '武卡欣·姆尔尼亚夫切维奇', 1365, 1371, 'Lord of Prilep, crowned king of the Serbs and Greeks as Uroš V\'s co-ruler (1365); killed at the Maritsa (26 September 1371)' + L, '普里莱普领主，加冕为塞尔维亚人与希腊人之国王，为乌罗什五世之共治者（1365年）；阵亡于马里查河（1371年9月26日）' + Lz),
    ('Simeon Uroš', '西美昂·乌罗什', 1356, 1358, 'Dušan\'s half-brother, proclaimed emperor at Kastoria (1356) against Uroš V; gave up his claim in Serbia after the failed invasion of Zeta (1358) and ruled his own realm (P02199)' + L, '杜尚之异母弟，于卡斯托里亚称帝（1356年）与乌罗什五世相抗；侵泽塔失败（1358年）后放弃塞尔维亚，统治己国（P02199）' + Lz, dict(role=RIV, title=EMP))], SRC)

# --- Bosnia (P00533): 20 legacy rows checked against "List of rulers of medieval Bosnia", Britannica (Kotromanić dynasty); 5 added
LB = ' (enwiki "List of rulers of medieval Bosnia"; Britannica)'
LBz = '（英文维基“中世纪波斯尼亚统治者列表”；不列颠百科）'
for rid, name, s, e, nen, nzh, kw in [
        ('R009011', 'Kulin', 1180, 1204, 'Ban; ended the Byzantine overlordship; charter to Ragusa (1189), Bilino Polje (1203)', '巴恩；结束拜占庭宗主权；致拉古萨特许状（1189年），比利诺波列（1203年）', {}),
        ('R009012', 'Stephen Kulinić', 1204, 1232, 'Son of Kulin; deposed by the Bosnian Church party (1232)', '库林之子；为波斯尼亚教会一派所废（1232年）', {}),
        ('R009013', 'Matej Ninoslav', 1232, 1250, 'Ban; resisted the Bosnian Crusade of Coloman (1235–1241), whose appointee Prijezda held part of Bosnia for two or three years; died after 1249 (list: 1253)', '巴恩；抵御科洛曼之波斯尼亚十字军（1235—1241年），后者所立之普里耶兹达据波斯尼亚部分二三年；1249年后卒（列表作1253年）', dict(ep=CI, cert=PR)),
        ('R009014', 'Prijezda I', 1250, 1287, 'Ninoslav\'s Catholic cousin installed by Béla IV, founder of the Kotromanić house; retired (1287) (list: from 1254)', '尼诺斯拉夫之天主教堂亲，为贝拉四世所立，科特罗曼尼奇家族之祖；退位（1287年）（列表作1254年起）', dict(sp=CI, cert=PR)),
        ('R009015', 'Prijezda II', 1287, 1290, 'Son of Prijezda I, ruling with his brother Stephen I', '普里耶兹达一世之子，与其弟斯特凡一世共治', dict(cert=PR)),
        ('R009016', 'Stephen I', 1287, 1299, 'Stephen Kotroman, a Hungarian vassal ruling part of Bosnia (Britannica 1287–1316); from 1299 at war with the Šubić bans (X gap)', '斯特凡·科特罗曼，统治波斯尼亚部分之匈牙利封臣（不列颠百科1287—1316年）；1299年起与舒比奇家族之巴恩交战（中断）', {}),
        ('R009020', 'Stephen II', 1322, 1353, 'Ban, Mladen II\'s vassal from 1314, independent lord of all Bosnia from 1322; with his brother Vladislav from 1326', '巴恩，1314年起为姆拉登二世之封臣，1322年起为全波斯尼亚之独立领主；1326年起与其弟弗拉迪斯拉夫共治', {}),
        ('R009021', 'Tvrtko I', 1353, 1366, 'Ban from September 1353, nephew of Stephen II; deposed by the magnates (February 1366)', '1353年9月起为巴恩，斯特凡二世之侄；为诸大贵族所废（1366年2月）', {}),
        ('R009022', 'Vuk Kotromanić', 1366, 1367, 'Younger brother of Tvrtko, made ban by the magnates; driven south by Tvrtko', '特夫尔特科之弟，为诸大贵族立为巴恩；为特夫尔特科逐往南方', {}),
        ('R009023', 'Tvrtko I', 1367, 1377, 'Ban again; crowned king (1377; next row)', '再为巴恩；加冕称王（1377年；见下条）', {}),
        ('R013608', 'Tvrtko I', 1377, 1391, 'King of the Serbs, Bosnia and the coast, crowned 1377 (26 October?); died 10 March 1391', '塞尔维亚人、波斯尼亚与沿海之王，1377年加冕（10月26日？）；1391年3月10日卒', {}),
        ('R013609', 'Dabiša', 1391, 1395, 'Stephen Dabiša; submitted to Sigismund after Dobor (1394); died 8 September 1395', '斯特凡·达比沙；多博尔之战后臣服西吉斯蒙德（1394年）；1395年9月8日卒', {}),
        ('R013610', 'Jelena Gruba', 1395, 1398, 'Widow of Dabiša, elected by the stanak; deposed (May 1398)', '达比沙之遗孀，由斯塔纳克推选；被废（1398年5月）', {}),
        ('R013611', 'Ostoja', 1398, 1404, 'Stephen Ostoja, put on the throne by Hrvoje Vukčić; deposed by the nobles (1404)', '斯特凡·奥斯托亚，为赫尔沃耶·武克契奇所立；为诸贵族所废（1404年）', {}),
        ('R013612', 'Tvrtko II', 1404, 1409, 'Illegitimate son of Tvrtko I; displaced when Sigismund restored Ostoja (1409)', '特夫尔特科一世之私生子；西吉斯蒙德复立奥斯托亚时失位（1409年）', {}),
        ('R013613', 'Ostoja', 1409, 1418, 'Restored with Hungarian help; recognised by the Ottomans after Doboj (1415); died September 1418', '借匈牙利之力复位；多博伊之战后获奥斯曼承认（1415年）；1418年9月卒', {}),
        ('R013614', 'Stephen Ostojić', 1418, 1420, 'Son of Ostoja, elected king; ousted by Tvrtko II (1420), claimed the crown until 1421', '奥斯托亚之子，当选为王；为特夫尔特科二世所逐（1420年），争位至1421年', {}),
        ('R013615', 'Tvrtko II', 1420, 1443, 'King again with Ottoman backing, crowned anew (August 1421); Ottoman tributary from 1428; died November 1443', '借奥斯曼之支持再为王，重新加冕（1421年8月）；1428年起向奥斯曼纳贡；1443年11月卒', {}),
        ('R013616', 'Stephen Thomas', 1443, 1461, 'Illegitimate son of Ostoja, Tvrtko II\'s chosen heir; at war with Stjepan Vukčić; died July 1461', '奥斯托亚之私生子，特夫尔特科二世所选之继承人；与斯捷潘·武克契奇交战；1461年7月卒', {}),
        ('R013617', 'Stephen Tomašević', 1461, 1463, 'Son of Stephen Thomas, despot of Serbia (1459); crowned 1461; executed by the Ottomans (1463)', '斯特凡·托马什之子，塞尔维亚专制君主（1459年）；1461年加冕；为奥斯曼所处决（1463年）', {})]:
    chk(rid, BOS, name, s, e, nen + LB, nzh + LBz, SRC, **kw)
rows(BOS, REG, REGT, [
    ('Vladislav Kotromanić', '弗拉迪斯拉夫·科特罗曼尼奇', 1353, 1354, 'Father of the minor Tvrtko I, regent until his death (1354)' + LB, '幼主特夫尔特科一世之父，摄政至其卒（1354年）' + LBz),
    ('Jelena Šubić', '耶莱娜·舒比奇', 1354, 1357, 'Mother of Tvrtko I, regent after Vladislav; obtained Louis I\'s consent and held the stanak at Mile (1354)' + LB, '特夫尔特科一世之母，继弗拉迪斯拉夫摄政；取得路易一世之同意并于米莱召开斯塔纳克（1354年）' + LBz, dict(ep=CI, cert=PR)),
    ('Tvrtko II', '特夫尔特科二世', 1414, 1415, 'Set up as anti-king by the Ottoman army (August 1414) with Pavle Radenović\'s support; the Ottomans recognised Ostoja after Doboj (1415)' + LB, '奥斯曼军立为对立国王（1414年8月），获帕夫莱·拉登诺维奇支持；多博伊之战后奥斯曼承认奥斯托亚（1415年）' + LBz, dict(role=RIV, title=KNG)),
    ('Radivoj', '拉迪沃伊', 1432, 1435, 'Elder illegitimate son of Ostoja, claimed the crown with Ottoman, Serbian and Kosača help and held much of the country until he lost Ottoman support' + LB, '奥斯托亚之长私生子，借奥斯曼、塞尔维亚与科萨查家族之助争位并据国之大半，至失奥斯曼支持' + LBz, dict(role=RIV, title=KNG))], SRC)

# --- the Second Bulgarian Empire (P00545): 23 legacy rows checked against "List of Bulgarian monarchs" (History Files for 1292–1300); 3 deleted (dependency gap, D2 a),
#     Ivan Sratsimir moved to Vidin (D1 a); 4 added
LG = ' (enwiki "List of Bulgarian monarchs")'
LGz = '（英文维基“保加利亚君主列表”）'
d.rename_ruler('R009152', source=SRC_B, reason='current enwiki numbering (Peter II of Bulgaria)', name_en='Peter II', name_zh='彼得二世', alt_name_en='Peter IV', alt_name_zh='彼得四世')
d.rename_ruler('R009170', source=SRC_B, reason='regnal name in the enwiki list', alt_name_en='Michael Asen III', alt_name_zh='米哈伊尔·阿森三世')
for rid, name, s, e, nen, nzh, kw in [
        ('R009152', 'Peter II', 1185, 1197, 'Led the revolt with his brother (1185), proclaimed emperor November 1185; senior co-ruler at Preslav after Ivan Asen took the lead (c. 1190); murdered 1197', '与其弟起事（1185年），1185年11月称帝；伊万·阿森主政（约1190年）后于普雷斯拉夫为共治者；1197年遇害', {}),
        ('R009153', 'Ivan Asen I', 1188, 1196, 'Brother of Peter; senior co-ruler at Tarnovo from between 1187 and 1190; murdered 1196', '彼得之弟；1187至1190年间起于特尔诺沃为主要共治者；1196年遇害', dict(sp=CI)),
        ('R009154', 'Kaloyan', 1196, 1207, 'Youngest brother; union with Rome and royal crown from Innocent III (1204); defeated Baldwin I at Adrianople (1205)', '幼弟；与罗马合一并获英诺森三世授王冠（1204年）；于阿德里安堡击败鲍德温一世（1205年）', {}),
        ('R009155', 'Boril', 1207, 1218, 'Son of a sister of the brothers; deposed and blinded by Ivan Asen II', '三兄弟姊妹之子；为伊万·阿森二世所废并刺瞎', {}),
        ('R009156', 'Ivan Asen II', 1218, 1241, 'Son of Ivan Asen I; Klokotnitsa (1230); the patriarchate restored (1235)', '伊万·阿森一世之子；克罗科特尼察之战（1230年）；重建牧首区（1235年）', {}),
        ('R009157', 'Kaliman I', 1241, 1246, 'Kaliman Asen I, a minor under a regency that paid tribute to the Mongols', '卡利曼·阿森一世，幼主，摄政向蒙古纳贡', {}),
        ('R009158', 'Michael II Asen', 1246, 1256, 'Michael Asen I in the enwiki list; a minor at his accession; killed by nobles after his treaty with Nicaea (1256)', '英文维基列表作米哈伊尔·阿森一世；即位时年幼；与尼西亚订约后为贵族所杀（1256年）', {}),
        ('R009159', 'Kaliman II', 1256, 1256, 'Grandson of Ivan Asen I; died within the year, the last male Asen', '伊万·阿森一世之孙；当年即卒，阿森家族末代男子', {}),
        ('R009160', 'Mitso Asen', 1256, 1257, 'Husband of Ivan Asen II\'s daughter; may have held Tarnovo in 1256–1257, then the Mesembria region until he ceded it to Byzantium (1263)', '伊万·阿森二世之婿；或于1256—1257年据特尔诺沃，继据梅森布里亚一带，至1263年将其割予拜占庭', dict(cert=PR)),
        ('R009161', 'Constantine I Tikh', 1257, 1277, 'Boyar of Skopje elected by the nobility (1257); killed in battle by Ivaylo (1277)', '斯科普里贵族，为诸贵族推选（1257年）；为伊瓦伊洛所杀（1277年）', {}),
        ('R009162', 'Ivaylo', 1278, 1279, 'Leader of the peasant rising, married Constantine\'s widow Maria and was proclaimed emperor; fled to the Mongols (1280)', '农民起义领袖，娶君士坦丁之遗孀玛丽亚并称帝；逃往蒙古（1280年）', {}),
        ('R009163', 'Ivan Asen III', 1279, 1280, 'Son of Mitso Asen, installed with a Byzantine army; fled to Byzantium', '米措·阿森之子，借拜占庭军入主；逃往拜占庭', {}),
        ('R009164', 'George I Terter', 1280, 1292, 'Leading boyar proclaimed emperor (1280); Nogai\'s vassal (1285); driven out by Nogai, fled to Byzantium (1292)', '首要贵族，称帝（1280年）；臣属那海（1285年）；为那海所逐，逃往拜占庭（1292年）', {}),
        ('R009168', 'Theodore Svetoslav', 1300, 1322, 'Son of George I; killed Chaka and ended the Mongol interference (1300)', '格奥尔基一世之子；杀恰卡，结束蒙古之干预（1300年）', {}),
        ('R009169', 'George II Terter', 1322, 1323, 'Son of Theodore Svetoslav; died childless (1323)', '特奥多尔·斯韦托斯拉夫之子；无嗣而卒（1323年）', {}),
        ('R009170', 'Michael Shishman', 1323, 1330, 'Despot of Vidin elected emperor (1323); killed at Velbazhd (28 July 1330)', '维丁专制君主，当选为帝（1323年）；死于韦尔巴兹德之战（1330年7月28日）', {}),
        ('R009171', 'Ivan Stephen', 1330, 1331, 'Son of Michael by his Serbian wife; deposed in a boyar coup (1331)', '米哈伊尔与其塞尔维亚妻所生之子；为贵族政变所废（1331年）', {}),
        ('R009172', 'Ivan Alexander', 1331, 1371, 'Nephew of Michael Asen III, proclaimed after the coup (1331); died 17 February 1371', '米哈伊尔·阿森三世之外甥，政变后称帝（1331年）；1371年2月17日卒', {}),
        ('R009174', 'Ivan Shishman', 1371, 1395, 'Emperor at Tarnovo from 17 February 1371, an Ottoman vassal; lost Tarnovo (1393); killed after the fall of Nikopol (3 June 1395)', '1371年2月17日起于特尔诺沃为帝，臣属奥斯曼；失特尔诺沃（1393年）；尼科波尔陷落后被杀（1395年6月3日）', {})]:
    chk(rid, BUL, name, s, e, nen + LG, nzh + LGz, SRC_B, **kw)
for rid, name in [('R009165', 'Smilets'), ('R009166', 'Ivan IV'), ('R009167', 'Chaka')]:
    dele(rid, name, 'inside the dependency gap 1292–1300 (D2 a): an appointee of Nogai; rulers during a gap are not listed (§3.3a)', SRC_B)
d.move_rulers(['R009173'], VID, reason='Ivan Sratsimir ruled Vidin; a polity of its own from 1371 (D1 a)', source=SRC_B)
chk('R009173', VID, 'Ivan Sratsimir', 1371, 1396, 'Son of Ivan Alexander, co-emperor from 1337, ruler of the Vidin appanage from 1356 (Hungarian captivity 1365–1369); independent from his father\'s death (1371); taken prisoner when Bayezid I took Vidin (1396)' + LG,
    '伊万·亚历山大之子，1337年起为共治皇帝，1356年起领维丁封地（1365—1369年为匈牙利所俘）；自其父卒（1371年）起独立；巴耶塞特一世取维丁时被俘（1396年）' + LGz, SRC_B)
rows(BUL, RIV, TSR, [
    ('Rostislav Mikhailovich', '罗斯季斯拉夫·米哈伊洛维奇', 1257, 1262, 'Father-in-law of Michael Asen; held Vidin as a self-proclaimed emperor with Hungarian support until his death (1262)' + LG, '米哈伊尔·阿森之岳父；借匈牙利之支持据维丁自称皇帝，至其卒（1262年）' + LGz),
    ('Jacob Svetoslav', '雅科夫·斯韦托斯拉夫', 1266, 1273, 'Despot of Russian princely origin, styled Bulgarian emperor in Hungarian documents while holding Vidin as a Hungarian vassal; submitted again to Tarnovo (c. 1273)' + LG, '出自罗斯王公家族之专制君主，以匈牙利封臣据维丁，匈牙利文书称之为保加利亚皇帝；约1273年再臣服特尔诺沃' + LGz, dict(ep=CI, cert=PR)),
    ('Michael Asen II', '米哈伊尔·阿森二世', 1277, 1279, 'Son of Constantine Tikh, emperor under his mother\'s regency, co-ruler with Ivaylo (1278); deposed by Ivan Asen III' + LG, '君士坦丁·提赫之子，在其母摄政下为帝，与伊瓦伊洛共治（1278年）；为伊万·阿森三世所废' + LGz, dict(role=MON)),
    ('Maria Palaiologina Kantakouzene', '玛丽亚·帕列奥罗吉娜·坎塔库泽内', 1277, 1279, 'Niece of Michael VIII, regent for her son Michael Asen II; married Ivaylo (1278)' + LG, '米海尔八世之甥女，为其子米哈伊尔·阿森二世摄政；嫁伊瓦伊洛（1278年）' + LGz, dict(role=REG, title=REGT))], SRC_B)

# --- Syrmia (P00608): 2 legacy rows checked against enwiki "Realm of Stefan Dragutin"; 1 added
LS2 = ' (enwiki "Realm of Stefan Dragutin")'
LS2z = '（英文维基“斯特凡·德拉古廷之国”）'
chk('R010239', SYR, 'Stefan Dragutin', 1282, 1316, 'Former king of Serbia; ruled his northern lands and the Hungarian banates from Debrc and Belgrade; died March 1316' + LS2, '前塞尔维亚国王；自杰布尔茨与贝尔格莱德统治其北方领地与匈牙利诸巴纳特；1316年3月卒' + LS2z, SRC_W)
chk('R010240', SYR, 'Stefan Vladislav II', 1316, 1319, 'Son of Dragutin; invaded, defeated and imprisoned by his uncle Milutin (1319)' + LS2, '德拉古廷之子；为其叔米卢廷入侵、击败并囚禁（1319年）' + LS2z, SRC_W)
rows(SYR, MON, KNG, [('Stefan Vladislav II', '斯特凡·弗拉迪斯拉夫二世', 1321, 1324, 'Freed at Milutin\'s death, recovered his lands and claimed the Serbian throne; defeated by Dečanski\'s supporters, withdrew to Hungary (1324)' + LS2, '米卢廷卒后获释，收复其地并争夺塞尔维亚王位；为德恰尼之支持者所败，退往匈牙利（1324年）' + LS2z)], SRC_W, cert=PR)

# --- Branković (P00670): D5 a
chk('R013586', BRA, 'Vuk Branković', 1389, 1396, 'Lord (gospodin) of Kosovo under Lazar from 1371; on his own after Kosovo (1389); Bayezid I took his lands (1396); died in captivity 6 October 1397 (enwiki "Vuk Branković")',
    '1371年起为拉扎尔治下之科索沃领主（戈斯波丁）；科索沃之战（1389年）后自主；巴耶塞特一世夺其地（1396年）；1397年10月6日死于囚中（英文维基“武克·布兰科维奇”）', SRC)
dele('R013587', 'Đurađ Branković', 'outside the re-cut span (D5 a): his lordship as an Ottoman vassal (1397–1412) is recorded; he is a despot of P00669 from 1427', SRC)

# --- the Serbian Despotate (P00669): 8 legacy rows checked against "Serbian Despotate", "Moravian Serbia" and the reign articles; Britannica (vassals to 1459); 3 added
LD = ' (enwiki "Serbian Despotate", "Moravian Serbia")'
LDz = '（英文维基“塞尔维亚专制国”“摩拉维亚塞尔维亚”）'
for rid, name, s, e, nen, nzh, kw in [
        ('R013584', 'Lazar Hrebeljanović', 1371, 1389, 'Prince (knez) of Moravian Serbia; killed at Kosovo (15 June 1389)', '摩拉维亚塞尔维亚公爵（克内兹）；死于科索沃之战（1389年6月15日）', {}),
        ('R013585', 'Stefan Lazarević', 1389, 1390, 'Prince, a minor under his mother Milica; Ottoman vassal from 1390 (dependency gap to 1402; D3 a)', '公爵，幼年由其母米利察摄政；1390年起臣属奥斯曼（依附中断至1402年；D3 a）', {}),
        ('R013930', 'Stefan Lazarević', 1402, 1427, 'Despot from 1402 (title from Manuel II), Hungarian vassal from 1403 with Belgrade; died 19 July 1427', '1402年起为专制君主（曼努埃尔二世所授），1403年起以贝尔格莱德为匈牙利封臣；1427年7月19日卒', {}),
        ('R013931', 'Đurađ Branković', 1427, 1441, 'Nephew of Stefan, despot from 1427 (confirmed by John VIII, 1429); fled to Hungary (May 1439) while his garrisons held Novo Brdo to 1441', '斯特凡之外甥，1427年起为专制君主（1429年约翰八世确认）；1439年5月逃往匈牙利，其守军守新布尔多至1441年', {}),
        ('R023890', 'Đurađ Branković', 1444, 1456, 'Restored by the Peace of Szeged (1444); died 24 December 1456', '依塞格德和约复位（1444年）；1456年12月24日卒', {}),
        ('R013932', 'Lazar Branković', 1456, 1458, 'Son of Đurađ; died January 1458', '久拉吉之子；1458年1月卒', {}),
        ('R013933', 'Stefan Branković', 1458, 1459, 'Blind son of Đurađ, in the regency council with Helena Palaiologina and Mihailo Anđelović; expelled (April 1459)', '久拉吉之盲子，与海伦娜·帕列奥罗吉娜及米哈伊洛·安杰洛维奇同在摄政会议；被逐（1459年4月）', {}),
        ('R013934', 'Stephen Tomašević', 1459, 1459, 'Son of the Bosnian king, married to Lazar\'s daughter, despot April–June 1459; surrendered Smederevo (20 June 1459)', '波斯尼亚国王之子，娶拉扎尔之女，1459年4月至6月为专制君主；交出斯梅代雷沃（1459年6月20日）', {})]:
    chk(rid, DES, name, s, e, nen + LD, nzh + LDz, SRC, **kw)
rows(DES, REG, REGT, [
    ('Milica', '米利察', 1389, 1390, 'Widow of Lazar, regent for Stefan; accepted Ottoman suzerainty (1390) and married her daughter Olivera to Bayezid I' + LD, '拉扎尔之遗孀，为斯特凡摄政；接受奥斯曼宗主权（1390年），以女奥利维拉嫁巴耶塞特一世' + LDz, dict(title=PRS)),
    ('Vuk Lazarević', '武克·拉扎列维奇', 1409, 1410, 'Younger brother of Stefan; with Ottoman troops forced him to cede the south (1409); executed (1410)' + LD, '斯特凡之弟；借奥斯曼军迫其割让南部（1409年）；被处决（1410年）' + LDz, dict(role=RIV, title=PRN)),
    ('Helena Palaiologina', '海伦娜·帕列奥罗吉娜', 1458, 1459, 'Widow of Lazar Branković, head of the regency council after his death' + LD, '拉扎尔·布兰科维奇之遗孀，其卒后为摄政会议之首' + LDz, dict(title=PRS, cert=PR))], SRC)

# --- the adds
rows(DOB, MON, DES_T, [
    ('Balik', '巴利克', 1346, 1347, 'Lord of Karvuna in the 1340s (perhaps from about 1320); sent troops to Anna of Savoy (1346); died 1347' + ' (enwiki "Despotate of Dobruja", "Balik")', '1340年代卡尔武纳之主（或自约1320年起）；遣军援萨伏依的安娜（1346年）；1347年卒（英文维基“多布罗加专制国”“巴利克”）', dict(title=LRD, sp=CI, cert=PR)),
    ('Dobrotitsa', '多布罗蒂察', 1347, 1386, 'Brother of Balik; despot from 1357; Kaliakra his capital; died 1385 or 1386' + ' (enwiki "Dobrotitsa")', '巴利克之弟；1357年起为专制君主；以卡利阿克拉为都；1385或1386年卒（英文维基“多布罗蒂察”）', dict(cert=PR)),
    ('Ivanko', '伊万科', 1386, 1388, 'Son of Dobrotitsa; peace with Murad I (1386), treaty with Genoa (27 May 1387); an Ottoman vassal after 1388' + ' (enwiki "Ivanko (despot)")', '多布罗蒂察之子；与穆拉德一世媾和（1386年），与热那亚订约（1387年5月27日）；1388年后臣属奥斯曼（英文维基“伊万科（专制君主）”）', dict(cert=PR))], SRC_W)
rows(SIM, MON, EMP, [
    ('Simeon Uroš', '西美昂·乌罗什', 1356, 1370, 'Self-proclaimed Emperor of the Serbs and Greeks (1356), ruling Thessaly and Epirus from Trikala from 1359; died 1370 (enwiki "Simeon Uroš")', '自称塞尔维亚人与希腊人之皇帝（1356年），1359年起以特里卡拉统治色萨利与伊庇鲁斯；1370年卒（英文维基“西美昂·乌罗什”）'),
    ('John Uroš', '约翰·乌罗什', 1370, 1373, 'Son of Simeon; abdicated and became the monk Ioasaph at Meteora (1373) (enwiki "Simeon Uroš", "John Uroš")', '西美昂之子；退位并于迈泰奥拉为修士约阿萨夫（1373年）（英文维基“西美昂·乌罗什”“约翰·乌罗什”）', dict(cert=PR))], SRC_W)
LZ = ' (enwiki "List of princes of Zeta", "Zeta under the Balšići")'
LZz = '（英文维基“泽塔君主列表”“巴尔希奇家族治下之泽塔”）'
rows(ZEB, MON, LRD, [
    ('Đurađ I Balšić', '久拉吉一世·巴尔希奇', 1371, 1378, 'Son of Balša I; ruled Zeta from c. 1362, on his own from 1371; died 1378' + LZ, '巴尔沙一世之子；约1362年起统治泽塔，1371年起自主；1378年卒' + LZz),
    ('Balša II', '巴尔沙二世', 1378, 1385, 'Brother of Đurađ I; took Durazzo; killed at Savra (1385)' + LZ, '久拉吉一世之弟；取都拉佐；阵亡于萨夫拉（1385年）' + LZz),
    ('Đurađ II Balšić', '久拉吉二世·巴尔希奇', 1385, 1403, 'Nephew of Balša II; died of wounds after Tripolje (1403)' + LZ, '巴尔沙二世之侄；特里波列之战后伤重而卒（1403年）' + LZz),
    ('Balša III', '巴尔沙三世', 1403, 1421, 'Son of Đurađ II, at first advised by his mother Jelena Lazarević; left Zeta to Despot Stefan (1421) and died at Belgrade (28 April 1421)' + LZ, '久拉吉二世之子，初由其母耶莱娜·拉扎列维奇辅政；以泽塔传专制君主斯特凡（1421年），卒于贝尔格莱德（1421年4月28日）' + LZz)], SRC)
rows(SAV, MON, HER, [
    ('Stjepan Vukčić Kosača', '斯捷潘·武克契奇·科萨查', 1448, 1466, 'Grand duke of Bosnia from 1435, herceg from 1448; died 22 May 1466 (enwiki "Duchy of Saint Sava", "Stjepan Vukčić Kosača")', '1435年起为波斯尼亚大公爵，1448年起为黑塞格；1466年5月22日卒（英文维基“圣萨瓦公国”“斯捷潘·武克契奇·科萨查”）'),
    ('Vladislav Hercegović', '弗拉迪斯拉夫·黑塞格维奇', 1466, 1467, 'Elder son of Stjepan, ruling the western lands; left for Hungary when Isa Bey took them (1467) (enwiki "Duchy of Saint Sava")', '斯捷潘之长子，治西部领地；伊萨贝伊夺其地后赴匈牙利（1467年）（英文维基“圣萨瓦公国”）', dict(cert=PR)),
    ('Vlatko Hercegović', '弗拉特科·黑塞格维奇', 1466, 1482, 'Younger son of Stjepan, ruling from Novi; Ottoman vassal from 1470; surrendered Novi (1482) (enwiki "Vlatko Hercegović")', '斯捷潘之幼子，治于诺维；1470年起臣属奥斯曼；交出诺维（1482年）（英文维基“弗拉特科·黑塞格维奇”）')], SRC)
rows(ZEC, MON, LRD, [
    ('Stefan I Crnojević', '斯特凡一世·茨尔诺耶维奇', 1451, 1465, 'Head of the Crnojević in Upper Zeta; agreement with Venice (1455)' + LZ + '; Britannica', '上泽塔茨尔诺耶维奇家族之首；与威尼斯之协定（1455年）' + LZz + '；不列颠百科', dict(sp=CI)),
    ('Ivan Crnojević', '伊万·茨尔诺耶维奇', 1465, 1490, 'Son of Stefan; founded Cetinje (1482); died 1490' + LZ + '; Britannica', '斯特凡之子；建采蒂涅（1482年）；1490年卒' + LZz + '；不列颠百科'),
    ('Đurađ Crnojević', '久拉吉·茨尔诺耶维奇', 1490, 1496, 'Son of Ivan; the Cetinje press (1493–1496); forced out by the Ottomans (1496)' + LZ, '伊万之子；采蒂涅印刷所（1493—1496年）；为奥斯曼所逐（1496年）' + LZz)], SRC)

assert (DOB, SIM, VID, ZEB, SAV, ZEC) == ('P02198', 'P02199', 'P02200', 'P02201', 'P02202', 'P02203'), ADDS

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows per span
LEG = (SER, BOS, BUL, SYR, BRA, DES)
for pid_ in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=C, primary=T, src=W):
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def SPANS(pid_):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid_), key=lambda s: int(s['start']))]
def per_span(pid_, attr, val, role, nen, nzh, cert=C, src=W, within=None):
    """One row per span (or per span clipped to `within`), the first primary (V8)."""
    first = not any(r['polity_id'] == pid_ and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    for a_, b_ in SPANS(pid_):
        if within:
            a_, b_ = max(a_, within[0]), min(b_, within[1])
            if a_ >= b_:
                continue
        A(pid_, attr, val, role, a_, b_, nen, nzh, cert=cert, primary=T if first else F, src=src); first = False
FEUD = ('gov.mon.feudal', 'A monarchy of the ruler with his magnates and assembly (sabor or stanak), the nobles holding land for service', '君主与其大贵族及议会（萨博尔或斯塔纳克）共治之君主制，贵族以服役领地')
AUTO = ('gov.mon.absolute', 'A Byzantine-style autocratic monarchy (tsar and autocrat) with a boyar council', '拜占庭式专制君主制（沙皇兼独裁者），设贵族议会')
ORTH = ('rel.eastern_orthodoxy', 'Orthodox Christianity', '东正教')
CS = ('lang.church_slavonic', 'Church Slavonic, the language of the church and the chancery', '教会斯拉夫语，教会与文书院之语言')
for pid_, gov, rel, eth, eth_en, eth_zh, maj, maj_en, maj_zh, lang_maj, src in [
        (SER, FEUD, ORTH, 'eth.serb', 'The Vukanović and Nemanjić houses and the Serbian nobility', '弗卡诺维奇与内马尼亚家族及塞尔维亚贵族', 'eth.serb', 'Serbs; Greeks, Albanians and Vlachs in the conquests of Dušan', '塞尔维亚人；杜尚征服地之希腊人、阿尔巴尼亚人与弗拉赫人', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC),
        (BOS, FEUD, ('rel.catholicism', 'Catholic Christianity of most bans and kings, beside the Bosnian Church and Orthodoxy', '多数巴恩与国王之天主教，与波斯尼亚教会及东正教并存'), 'eth.bosnjani', 'The Kotromanić house and the Bosnian nobility', '科特罗曼尼奇家族与波斯尼亚贵族', 'eth.bosnjani', 'The Bosnians (Bošnjani)', '波斯尼亚人', ('lang.serbo_croatian', 'The Bosnian vernacular, written in Bosnian Cyrillic', '以波斯尼亚西里尔字母书写之波斯尼亚方言'), SRC),
        (BUL, AUTO, ORTH, 'eth.bulgarian', 'The Asen, Terter, Shishman and Sratsimir houses (Asen and Terter of Vlach and Cuman origin) and the boyars', '阿森、特尔特尔、希什曼与斯拉齐米尔家族（阿森与特尔特尔出自弗拉赫与库曼人）及诸贵族', 'eth.bulgarian', 'Bulgarians, with Vlachs, Greeks and Cumans', '保加利亚人，兼有弗拉赫人、希腊人与库曼人', ('lang.bulgarian', 'Middle Bulgarian', '中古保加利亚语'), SRC_B),
        (SYR, FEUD, ORTH, 'eth.serb', 'Stefan Dragutin and his son, Nemanjić kings', '斯特凡·德拉古廷及其子，内马尼亚家族国王', 'eth.serb', 'Serbs', '塞尔维亚人', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC_W),
        (BRA, FEUD, ORTH, 'eth.serb', 'The Branković house', '布兰科维奇家族', 'eth.serb', 'Serbs, with Albanians in Metohija', '塞尔维亚人，梅托希亚有阿尔巴尼亚人', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC),
        (DES, FEUD, ORTH, 'eth.serb', 'The Lazarević and Branković houses', '拉扎列维奇与布兰科维奇家族', 'eth.serb', 'Serbs', '塞尔维亚人', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC),
        (DOB, FEUD, ORTH, 'eth.bulgarian', 'Balik\'s house, perhaps of Cuman origin', '巴利克家族，或出自库曼人', 'eth.bulgarian', 'Bulgarians, with Vlachs, Greeks and Tatars', '保加利亚人，兼有弗拉赫人、希腊人与鞑靼人', ('lang.bulgarian', 'Middle Bulgarian', '中古保加利亚语'), SRC_W),
        (SIM, AUTO, ORTH, 'eth.serb', 'Simeon Uroš and his Serbian, Greek and Albanian court', '西美昂·乌罗什及其塞尔维亚、希腊与阿尔巴尼亚宫廷', 'eth.greek', 'Greeks and Vlachs of Thessaly, Albanians in Epirus', '色萨利之希腊人与弗拉赫人，伊庇鲁斯之阿尔巴尼亚人', ('lang.ancient_greek', 'Medieval Greek', '中古希腊语'), SRC_W),
        (VID, AUTO, ORTH, 'eth.bulgarian', 'Ivan Sratsimir of the Sratsimir house', '斯拉齐米尔家族之伊万·斯拉齐米尔', 'eth.bulgarian', 'Bulgarians and Vlachs', '保加利亚人与弗拉赫人', ('lang.bulgarian', 'Middle Bulgarian', '中古保加利亚语'), SRC_B),
        (ZEB, FEUD, ORTH, 'eth.serb', 'The Balšić house', '巴尔希奇家族', 'eth.serb', 'Serbs, with Albanians and the Latin coastal towns', '塞尔维亚人，兼有阿尔巴尼亚人与拉丁沿海城镇', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC),
        (SAV, FEUD, ('rel.bosnian_church', 'The Bosnian Church of the herceg (gost Radin at his court), beside Orthodoxy (the metropolitan of Mileševa) and Catholicism', '黑塞格之波斯尼亚教会（其宫廷有长老拉丁），与东正教（米莱舍瓦都主教）及天主教并存'), 'eth.bosnjani', 'The Kosača house', '科萨查家族', 'eth.bosnjani', 'Bosnians (Bošnjani) and Vlachs', '波斯尼亚人与弗拉赫人', ('lang.serbo_croatian', 'The vernacular, written in Cyrillic', '以西里尔字母书写之方言'), SRC),
        (ZEC, FEUD, ORTH, 'eth.serb', 'The Crnojević house', '茨尔诺耶维奇家族', 'eth.serb', 'Serbs of Zeta and the highland tribes, with Albanians', '泽塔之塞尔维亚人与高地部落，兼有阿尔巴尼亚人', ('lang.serbo_croatian', 'Old Serbian vernacular', '古塞尔维亚语'), SRC)]:
    per_span(pid_, 'government_type', gov[0], '', gov[1], gov[2], src=src)
    per_span(pid_, 'religion', rel[0], 'official', rel[1], rel[2], cert=PR if rel[0] != 'rel.eastern_orthodoxy' else C, src=src)
    per_span(pid_, 'ethnic_group', eth, 'ruling', eth_en, eth_zh, cert=PR, src=src)
    per_span(pid_, 'ethnic_group', maj, 'majority', maj_en, maj_zh, cert=PR, src=src)
    if pid_ == SIM:
        per_span(pid_, 'language', 'lang.ancient_greek', 'official', 'Medieval Greek of the chancery beside Serbian', '文书院之中古希腊语，兼用塞尔维亚语', cert=PR, src=src)
    elif pid_ in (BOS, SAV):
        per_span(pid_, 'language', 'lang.serbo_croatian', 'official', 'The vernacular in Bosnian Cyrillic in the charters (Kulin 1189)', '特许状以波斯尼亚西里尔字母书写之方言（库林1189年）', cert=PR, src=src)
    else:
        per_span(pid_, 'language', CS[0], 'official', CS[1], CS[2], cert=PR, src=src)
    per_span(pid_, 'language', lang_maj[0], 'majority', lang_maj[1], lang_maj[2], cert=PR, src=src)
# capitals (seats) by span and period
CAPS = {
    SER: [('place.ras', 1091, 1282, 'Ras, the seat of the grand princes and early kings', '拉斯，诸大公与早期国王之驻地'),
          ('place.skopje', 1282, 1371, 'Skopje, Milutin\'s capital and Dušan\'s coronation city', '斯科普里，米卢廷之都与杜尚加冕之城')],
    BOS: [('place.visoko', 1180, 1299, 'Visoko and the court at Mile', '维索科与米莱之宫廷'), ('place.visoko', 1322, 1377, 'Visoko and the court at Mile', '维索科与米莱之宫廷'),
          ('place.bobovac', 1377, 1463, 'Bobovac, the royal fortress', '博博瓦茨，王室要塞')],
    BUL: [('place.veliko_tarnovo', 1185, 1292, 'Tarnovo', '特尔诺沃'), ('place.veliko_tarnovo', 1300, 1393, 'Tarnovo', '特尔诺沃'),
          ('place.nikopol', 1393, 1395, 'Nikopol, Ivan Shishman\'s last seat', '尼科波尔，伊万·希什曼最后之驻地')],
    SYR: [('place.debrc', 1282, 1319, 'Debrc, later Belgrade', '杰布尔茨，后为贝尔格莱德')],
    BRA: [('place.vushtrri', 1389, 1396, 'Vučitrn (Vushtrri) and Priština', '武契特尔恩与普里什蒂纳')],
    DES: [('place.krusevac', 1371, 1390, 'Kruševac, Lazar\'s capital', '克鲁舍瓦茨，拉扎尔之都'), ('place.krusevac', 1402, 1404, 'Kruševac', '克鲁舍瓦茨'),
          ('place.belgrade', 1404, 1427, 'Belgrade, Stefan Lazarević\'s capital', '贝尔格莱德，斯特凡·拉扎列维奇之都'),
          ('place.smederevo', 1427, 1441, 'Smederevo, built 1428–1430', '斯梅代雷沃，建于1428—1430年'), ('place.smederevo', 1444, 1459, 'Smederevo', '斯梅代雷沃')],
    DOB: [('place.kaliakra', 1346, 1386, 'Karvuna, then Kaliakra', '卡尔武纳，继为卡利阿克拉'), ('place.varna', 1386, 1388, 'Varna, Ivanko\'s seat', '瓦尔纳，伊万科之驻地')],
    SIM: [('place.kastoria', 1356, 1359, 'Kastoria', '卡斯托里亚'), ('place.trikala', 1359, 1373, 'Trikala', '特里卡拉')],
    VID: [('place.vidin', 1371, 1396, 'Vidin (Bdin)', '维丁（布丁）')],
    ZEB: [('place.skodra', 1371, 1396, 'Shkodër (Skadar)', '斯库台'), ('place.ulcinj', 1396, 1421, 'Ulcinj', '乌尔齐尼')],
    SAV: [('place.blagaj', 1448, 1466, 'Blagaj', '布拉加伊'), ('place.herceg_novi', 1466, 1482, 'Novi (Herceg Novi), Vlatko\'s seat', '诺维（黑塞格诺维），弗拉特科之驻地')],
    ZEC: [('place.zabljak_crnojevica', 1451, 1482, 'Žabljak', '日阿布利亚克'), ('place.cetinje', 1482, 1496, 'Cetinje, founded 1482', '采蒂涅，建于1482年')]}
SRC_P = {SER: SRC, BOS: SRC, BUL: SRC_B, SYR: SRC_W, BRA: SRC, DES: SRC, DOB: SRC_W, SIM: SRC_W, VID: SRC_B, ZEB: SRC, SAV: SRC_W, ZEC: SRC}
for pid_, caps in CAPS.items():
    for i, (pl, a_, b_, nen, nzh) in enumerate(caps):
        A(pid_, 'capital', pl, 'seat', a_, b_, nen, nzh, primary=T if i == 0 else F, src=SRC_P[pid_])

# ------------------------------------------------------------------ 5. names and relations
for pid_, typ, en, zh, s, e, nen, nzh, src in [
        (SER, 'alternative', 'Rascia', '拉什卡', 1091, 1217, 'Raška, the Latin and Byzantine name of the inland grand principality', '拉什卡，内陆大公国之拉丁与拜占庭称呼', SRC),
        (BUL, 'alternative', 'Tsardom of Tarnovo', '特尔诺沃沙皇国', 1371, 1395, 'The Tarnovo state of Ivan Shishman after the division of 1371', '1371年分裂后伊万·希什曼之特尔诺沃国家', SRC_B),
        (SYR, 'alternative', 'Realm of Stefan Dragutin', '斯特凡·德拉古廷之国', 1282, 1319, 'The enwiki title', '英文维基之标题', SRC_W),
        (BRA, 'alternative', 'Vuk\'s Land', '武克之地', 1389, 1396, 'Vukova zemlja', '武科瓦泽姆利亚', SRC),
        (DOB, 'alternative', 'Principality of Karvuna', '卡尔武纳公国', 1346, 1388, 'After its first capital', '依其首个都城', SRC_W),
        (VID, 'alternative', 'Bulgarian Tsardom of Vidin', '保加利亚维丁沙皇国', 1371, 1396, 'Schiltberger\'s "first Bulgaria", with its capital at Vidin', '席尔特贝格所称之“第一个保加利亚”，都维丁', SRC_B),
        (ZEB, 'alternative', 'Zeta under the Balšići', '巴尔希奇家族治下之泽塔', 1371, 1421, 'The enwiki title', '英文维基之标题', SRC),
        (SAV, 'alternative', 'Herzegovina', '黑塞哥维那', 1448, 1482, 'The land of the herceg, the name the Ottomans gave the region (Hersek)', '黑塞格之地，奥斯曼对该地区之称（赫塞克）', SRC),
        (ZEC, 'alternative', 'Zeta under the Crnojevići', '茨尔诺耶维奇家族治下之泽塔', 1451, 1496, 'The enwiki title; Crna Gora (Montenegro) first used of its highlands', '英文维基之标题；黑山（茨尔纳戈拉）之名首用于其高地', SRC)]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)
nm = next(r for r in d.t['polity_names'] if r['polity_id'] == DES and r['name_en'] == 'Principality of Moravian Serbia')
assert (nm['start'], nm['end']) == ('1371', '1402'), nm
nm['end'], nm['source'] = '1390', SRC
d._touch('polity_names'); d._note('set_name', DES, 'Principality of Moravian Serbia: end 1402 -> 1390 (by hand: the name ends at the dependency gap, V10; D3 a)', SRC)
for a_, b_, t_, st in [(SER, BRA, 'succeeded_by', '1371'), (SYR, HUN, 'vassal_of', '1282'), (DES, OTT, 'vassal_of', '1389'), (DES, HUN, 'vassal_of', '1403')]:
    d.delete_relation(a_, b_, t_, st, reason='re-dated with the new spans (S270)', source=W)
REL = [((SYR, SER, 'split_from'), dict(start='1282', certainty=C, source=SRC_W, note_en='Dragutin kept his own lands at the abdication of Deževo', note_zh='德拉古廷于德热沃逊位时保留己地')),
       ((SYR, HUN, 'vassal_of'), dict(start='1284', end='1301', certainty=PR, source=SRC_W, note_en='The Hungarian banates held from Ladislaus IV until royal power collapsed', note_zh='受封于拉迪斯拉斯四世之匈牙利诸巴纳特，至王权崩溃')),
       ((SYR, SER, 'merged_into'), dict(start='1324', certainty=PR, source=SRC_W, note_en='Dečanski took the Serbian lands; Hungary kept Belgrade and Bosnia took Usora and Soli', note_zh='德恰尼取塞尔维亚诸地；匈牙利保有贝尔格莱德，波斯尼亚取乌索拉与索利')),
       ((BRA, DES, 'split_from'), dict(start='1389', certainty=PR, source=SRC, note_en='Vuk Branković on his own after Lazar\'s death at Kosovo (D5 a)', note_zh='拉扎尔死于科索沃后武克·布兰科维奇自主（D5 a）')),
       ((BRA, OTT, 'merged_into'), dict(start='1396', certainty=C, source=SRC, note_en='Bayezid I took Vuk\'s lands, giving most of them to Stefan Lazarević', note_zh='巴耶塞特一世夺武克之地，以其大部予斯特凡·拉扎列维奇')),
       ((DES, OTT, 'merged_into'), dict(start='1459', certainty=C, source=SRC, note_en='Smederevo surrendered to Mehmed II; the sanjak of Smederevo', note_zh='斯梅代雷沃向穆罕默德二世投降；斯梅代雷沃桑贾克')),
       ((DES, HUN, 'vassal_of'), dict(start='1403', end='1427', certainty=C, source=SRC, note_en='Stefan Lazarević a vassal of Sigismund, with Belgrade and Mačva', note_zh='斯特凡·拉扎列维奇为西吉斯蒙德之封臣，领贝尔格莱德与马奇瓦')),
       ((BOS, OTT, 'merged_into'), dict(start='1463', certainty=C, source=SRC, note_en='Mehmed II conquered Bosnia', note_zh='穆罕默德二世征服波斯尼亚')),
       ((BUL, OTT, 'merged_into'), dict(start='1395', certainty=C, source=SRC_B, note_en='Tarnovo (1393) and Nikopol (1395) taken by Bayezid I', note_zh='巴耶塞特一世取特尔诺沃（1393年）与尼科波尔（1395年）')),
       ((DOB, BUL, 'split_from'), dict(start='1346', certainty=PR, source=SRC_W, note_en='A frontier principality of the Bulgarian empire under Balik', note_zh='巴利克治下之保加利亚帝国边疆公国')),
       ((DOB, OTT, 'merged_into'), dict(start='1388', certainty=PR, source=SRC_W, note_en='The Ottoman campaign of 1388; Varna fell in 1389', note_zh='1388年奥斯曼之役；瓦尔纳1389年陷落')),
       ((SIM, SER, 'split_from'), dict(start='1356', certainty=C, source=SRC_W, note_en='Simeon Uroš proclaimed himself emperor against Uroš V (D8 a)', note_zh='西美昂·乌罗什自立为帝与乌罗什五世相抗（D8 a）')),
       ((VID, BUL, 'split_from'), dict(start='1371', certainty=C, source=SRC_B, note_en='Ivan Sratsimir broke with Tarnovo at Ivan Alexander\'s death (D1 a)', note_zh='伊万·亚历山大卒时伊万·斯拉齐米尔与特尔诺沃决裂（D1 a）')),
       ((VID, OTT, 'merged_into'), dict(start='1396', certainty=C, source=SRC_B, note_en='Bayezid I took Vidin after Nicopolis', note_zh='尼科波利斯之战后巴耶塞特一世取维丁')),
       ((ZEB, SER, 'split_from'), dict(start='1371', certainty=C, source=SRC, note_en='The Balšići ruled Zeta on their own after the empire\'s end (D7 a)', note_zh='帝国终结后巴尔希奇家族自主统治泽塔（D7 a）')),
       ((ZEB, DES, 'merged_into'), dict(start='1421', certainty=C, source=SRC, note_en='Balša III left Zeta to Despot Stefan Lazarević', note_zh='巴尔沙三世以泽塔传专制君主斯特凡·拉扎列维奇')),
       ((SAV, BOS, 'split_from'), dict(start='1448', certainty=C, source=SRC, note_en='Stjepan Vukčić broke with Stephen Thomas and took the ducal title (D6 a)', note_zh='斯捷潘·武克契奇与斯特凡·托马什决裂并取公爵称号（D6 a）')),
       ((SAV, OTT, 'merged_into'), dict(start='1482', certainty=C, source=SRC, note_en='Novi fell; the sanjak of Herzegovina', note_zh='诺维陷落；黑塞哥维那桑贾克')),
       ((ZEC, DES, 'split_from'), dict(start='1451', certainty=PR, source=SRC, note_en='Stefan Crnojević took Zeta from the weakened Despotate', note_zh='斯特凡·茨尔诺耶维奇自衰弱之专制国手中取泽塔')),
       ((ZEC, OTT, 'merged_into'), dict(start='1496', certainty=C, source=SRC, note_en='The Ottomans forced Đurađ Crnojević out; the sanjak of Scutari from 1499', note_zh='奥斯曼逐久拉吉·茨尔诺耶维奇；1499年起属斯库台桑贾克'))]
for args, kw in REL:
    d.add_relation(*args, **kw)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **{**G, **kw})
KS, SBE, BB, KB, SEM = 'Kingdom of Serbia', 'Second Bulgarian Empire', 'Banate of Bosnia', 'Kingdom of Bosnia', 'Serbian Empire'
MEAS = {
  SER: [MG(19.93, 1120, 'Grand Principality of Serbia', '1094–1138', 0.3, 1120, 'Raška and its counties', '拉什卡及其诸县'),
        MG(44.48, 1195, KS, '1192–1201', 0.5, 1195, 'with Duklja, Hum and Travunija', '连同杜克利亚、胡姆与特拉武尼亚'),
        MG(72.75, 1260, KS, '1250–1271', 0.8, 1260, 'the kingdom', '王国'),
        MG(79.36, 1300, KS, '1294–1304', 1.0, 1300, 'with northern Macedonia', '连同马其顿北部'),
        MG(186.88, 1355, SEM, '1352–1362', 2.0, 1355, 'the empire with its Greek and Albanian lands', '帝国连同其希腊与阿尔巴尼亚领地'),
        MG(184.87, 1365, SEM, '1363–1374', 1.6, 1365, 'nominal extent; the provinces held by the great lords', '名义范围；诸省为大领主所据', ac='disputed')],
  BOS: [MG(29.09, 1225, BB, '1216–1235', 0.3, 1225, 'the banate', '巴纳特'),
        MG(19.36, 1290, BB, '1285–1325', 0.25, 1290, 'without Usora and Soli', '不含乌索拉与索利'),
        MG(37.78, 1340, BB, '1333–1374', 0.4, 1340, 'with Usora, Soli and Hum', '连同乌索拉、索利与胡姆'),
        MG(37.78, 1365, BB, '1333–1374', 0.45, 1365, 'the banate of Tvrtko', '特夫尔特科之巴纳特'),
        MG(52.42, 1388, KB, '1385–1394', 0.6, 1388, 'with the coast and western Serbia; the Croatian conquests not drawn', '连同海岸与塞尔维亚西部；未绘克罗地亚征服地'),
        MG(51.33, 1410, KB, '1402–1414', 0.55, 1410, 'the kingdom of the magnates', '大贵族之王国'),
        MG(49.39, 1440, KB, '1429–1452', 0.6, 1440, 'with Hum still drawn in the kingdom', '胡姆仍绘入王国'),
        MG(49.41, 1455, KB, '1453–1462', 0.5, 1455, 'Cliopatria still draws Hum in the kingdom; the royal lands were smaller', 'Cliopatria仍将胡姆绘入王国；王室领地较小', ac='disputed')],
  BUL: [MG(125.69, 1203, SBE, '1202–1205', 1.5, 1203, 'Moesia, Thrace and Macedonia', '默西亚、色雷斯与马其顿'),
        MG(312.3, 1238, SBE, '1236–1240', 2.5, 1238, 'from the Black Sea to the Adriatic under Ivan Asen II', '伊万·阿森二世治下自黑海至亚得里亚海'),
        MG(236.23, 1245, SBE, '1241–1249', 2.0, 1245, 'before the Nicaean conquests', '尼西亚征服以前'),
        MG(99.81, 1265, SBE, '1250–1278', 1.2, 1265, 'after the losses in Thrace and Macedonia', '失色雷斯与马其顿以后'),
        MG(96.59, 1288, SBE, '1285–1293', 1.1, 1288, 'under the Mongol shadow', '蒙古阴影之下'),
        MG(104.39, 1310, SBE, '1305–1313', 1.2, 1310, 'after the peace of 1307', '1307年和约以后'),
        MG(106.12, 1328, SBE, '1326–1343', 1.2, 1328, 'under Michael Asen III', '米哈伊尔·阿森三世治下', pc='probable'),
        MG(116.8, 1355, SBE, '1352–1362', 1.3, 1355, 'with the Rhodope towns of 1344', '连同1344年所得之罗多彼诸城'),
        MG(48.18, 1380, SBE, '1375–1384', 0.6, 1380, 'the Tarnovo state after 1371', '1371年后之特尔诺沃国家')],
  SYR: [MG(24.04, 1300, 'Kingdom of Syrmia', '1294–1313', 0.2, 1300, 'Mačva, Belgrade, Usora, Soli and Braničevo', '马奇瓦、贝尔格莱德、乌索拉、索利与布拉尼切沃'),
        M(10, 1322, 'Rudnik and southern Mačva; estimate', '鲁德尼克与马奇瓦南部；估计', 0.08, 1322, 'the restored lands', '收复之地')],
  BRA: [M(15, 1390, 'Kosovo, Metohija and the Raška region; estimate (no Cliopatria layer)', '科索沃、梅托希亚与拉什卡地区；估计（Cliopatria无图层）', 0.15, 1390, 'the district', '辖地')],
  DES: [MG(46.5, 1380, SEM, '1375–1394', 0.5, 1380, 'Moravian Serbia (drawn as "Serbian Empire")', '摩拉维亚塞尔维亚（绘作“塞尔维亚帝国”）'),
        MG(67.68, 1420, SEM, '1415–1421', 0.6, 1420, 'with Belgrade and Srebrenica', '连同贝尔格莱德与斯雷布雷尼察'),
        MG(73.1, 1435, SEM, '1429–1449', 0.6, 1435, 'with Zeta and the Branković lands', '连同泽塔与布兰科维奇领地', pc='probable'),
        MG(70.13, 1455, SEM, '1453–1458', 0.5, 1455, 'before the losses of 1454–1455', '1454—1455年失地以前')],
  DOB: [MG(21.57, 1380, 'Despotate of Dobruja', '1375–1384', 0.15, 1380, 'the Black Sea coast from Varna to the Danube delta', '自瓦尔纳至多瑙河三角洲之黑海沿岸')],
  SIM: [M(30, 1365, 'Thessaly with Epirus under the Albanian and Ioannina despots; estimate (no Cliopatria layer)', '色萨利连同阿尔巴尼亚与约阿尼纳诸专制君主治下之伊庇鲁斯；估计（Cliopatria无图层）', 0.35, 1365, 'Thessaly and Epirus', '色萨利与伊庇鲁斯')],
  VID: [MG(16.38, 1380, 'Despotate of Vidin', '1375–1394', 0.2, 1380, 'Vidin and its lands', '维丁及其属地')],
  ZEB: [MG(29.47, 1380, 'Serbian Despots', '1375–1394', 0.2, 1380, 'Zeta with Shkodër and the Albanian lands (a layer labelled "Serbian Despots" drawn over Zeta)', '泽塔连同斯库台与阿尔巴尼亚之地（标作“塞尔维亚专制君主”之图层绘于泽塔）'),
        MG(27.34, 1410, 'Serbian Despots', '1402–1414', 0.18, 1410, 'Zeta after Shkodër passed to Venice', '斯库台归威尼斯后之泽塔')],
  SAV: [M(15, 1455, 'the southern half of the Bosnian kingdom; estimate (Cliopatria draws only 2.8)', '波斯尼亚王国之南半部；估计（Cliopatria仅绘2.8）', 0.15, 1455, 'Hum, Travunija and the Drina lands', '胡姆、特拉武尼亚与德里纳诸地'),
        MG(2.78, 1470, 'Duchy of Saint Sava', '1468–1474', 0.03, 1470, 'the region of Novi', '诺维地区')],
  ZEC: [M(3, 1455, 'Upper Zeta and the Lovćen area, 51 municipalities; estimate', '上泽塔与洛夫琴地区，51个村社；估计', 0.03, 1455, 'about 30,000 in Stefan\'s lands (enwiki)', '斯特凡领地约3万（英文维基）', pc='probable'),
        M(4, 1480, 'Zeta between Lake Skadar and Lovćen; estimate', '斯库台湖与洛夫琴之间之泽塔；估计', 0.04, 1480, 'the principality', '公国')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (SER, BOS, BUL, SYR, BRA, DES) + ADDS
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer or estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层或估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, main wars and acts; existing events linked
PH_, ST_, EN_ = 'phase', 'start', 'end'
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', C)
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Serbian revolt of 1149–1150', '1149—1150年塞尔维亚起事', 'evt.revolt', 1149, 1150, [(SER, 'party', ''), (BYZ, 'party', ''), (HUN, 'party', '')],
     'Uroš II and Desa, with Hungarian troops, rose against Manuel I; after the Byzantine victory at the Tara (1150) Uroš II swore loyalty to the emperor.',
     '乌罗什二世与德萨借匈牙利军反曼努埃尔一世；拜占庭于塔拉河获胜（1150年）后乌罗什二世向皇帝效忠。', dict(source=SRC_W, wikidata='Q55632892')),
    ('Battle of Pantina', '潘蒂纳之战', 'evt.battle', 1167, 1167, [(SER, 'party', ''), (BYZ, 'party', '')],
     'Stefan Nemanja defeated the Byzantine-backed army of his deposed brother Tihomir, who drowned in the Sitnica.', '斯特凡·内马尼亚击败拜占庭支持之其被废兄长蒂霍米尔之军，后者溺死于西特尼察河。', dict(source=SRC_W, wikidata='Q4871982')),
    ('Charter of Ban Kulin', '巴恩库林特许状', 'evt.treaty', 1189, 1189, [(BOS, 'party', '')],
     'Kulin granted the merchants of Ragusa free trade in Bosnia (29 August 1189), the oldest Bosnian state document.', '库林准拉古萨商人在波斯尼亚自由贸易（1189年8月29日），为最古之波斯尼亚国家文书。', dict(source=SRC, wikidata='Q1261016')),
    ('Uprising of Asen and Peter', '阿森与彼得起义', 'evt.revolt', 1185, 1186, [(BUL, 'party', ST_), (BYZ, 'party', '')],
     'The brothers Asen and Peter of Tarnovo rose against Isaac II\'s taxes (26 October 1185) and with Cuman help restored a Bulgarian state.', '特尔诺沃之阿森与彼得兄弟因伊萨克二世之赋税起事（1185年10月26日），借库曼人之助重建保加利亚国家。', dict(source=SRC_B, wikidata='Q196176')),
    ('Battle of Tryavna', '特里亚夫纳之战', 'evt.battle', 1190, 1190, [(BUL, 'party', ''), (BYZ, 'party', '')],
     'The Bulgarians ambushed Isaac II\'s army in the Balkan passes and took the imperial treasury; Asen was crowned emperor.', '保加利亚人于巴尔干山口伏击伊萨克二世之军，夺取帝国宝库；阿森加冕为帝。', dict(source=SRC_B, wikidata='Q2880394')),
    ('Coronation of Stefan the First-Crowned', '“首位加冕者”斯特凡之加冕', 'evt.succession', 1217, 1217, [(SER, 'party', '')],
     'Grand Prince Stefan was crowned king with a crown sent by Pope Honorius III; his brother Sava obtained the autocephaly of the Serbian church (1219).', '大公斯特凡以教宗洪诺留三世所赐王冠加冕为王；其弟萨瓦取得塞尔维亚教会之自主（1219年）。', dict(source=SRC)),
    ('Bosnian Crusade', '波斯尼亚十字军', 'evt.war', 1235, 1241, [(BOS, 'affected', ''), (HUN, 'party', '')],
     'Duke Coloman and the Dominicans waged a papal crusade against Ninoslav and the Bosnian Church; it ended with the Mongol invasion of Hungary.', '科洛曼公爵与多明我会对尼诺斯拉夫及波斯尼亚教会发动教宗十字军；以蒙古入侵匈牙利告终。', dict(source=SRC, wikidata='Q20949098')),
    ('Uprising of Ivaylo', '伊瓦伊洛起义', 'evt.revolt', 1277, 1280, [(BUL, 'affected', '')],
     'The swineherd Ivaylo defeated the Mongols and killed Constantine Tikh (1277), married his widow and held Tarnovo until Ivan Asen III\'s Byzantine-backed coup and his flight (1280).', '牧猪人伊瓦伊洛击败蒙古人并杀君士坦丁·提赫（1277年），娶其遗孀并据特尔诺沃，至伊万·阿森三世借拜占庭之力政变、其出逃（1280年）。', dict(source=SRC_B, wikidata='Q3623079')),
    ('Abdication of Deževo', '德热沃逊位', 'evt.succession', 1282, 1282, [(SER, 'party', ''), (SYR, 'party', ST_)],
     'The injured King Dragutin gave the throne to his brother Milutin at the council of Deževo and kept his northern lands.', '负伤之德拉古廷国王于德热沃会议将王位让予其弟米卢廷，保留北方领地。', dict(source=SRC_W)),
    ('Nogai\'s installation of Smilets', '那海立斯米列茨', 'evt.succession', 1292, 1292, [(BUL, 'affected', EN_), (GH, 'party', '')],
     'Nogai drove out George I Terter and set his associate Smilets on the Bulgarian throne (D2 a: the dependency gap 1292–1300).', '那海逐格奥尔基一世·特尔特尔，立其亲信斯米列茨为保加利亚帝（D2 a：1292—1300年依附中断）。', dict(source=SRC_B, certainty=PR)),
    ('Battle of Skafida', '斯卡菲达之战', 'evt.battle', 1304, 1304, [(BUL, 'party', ''), (BYZ, 'party', '')],
     'Theodore Svetoslav defeated Michael IX near Sozopol and kept the towns of north-eastern Thrace (peace of 1307).', '特奥多尔·斯韦托斯拉夫于索佐波尔附近击败米海尔九世，保有色雷斯东北诸城（1307年和约）。', dict(source=SRC_B, wikidata='Q2094999')),
    ('Battle of Bliska', '布利斯卡之战', 'evt.battle', 1322, 1322, [(BOS, 'party', ST_), (HUN, 'party', '')],
     'A coalition of Croatian nobles and Dalmatian towns defeated Mladen II Šubić, whom Charles I took to Hungary; Stephen II Kotromanić ruled Bosnia on his own.', '克罗地亚贵族与达尔马提亚诸城联军击败姆拉登二世·舒比奇，查理一世将其带往匈牙利；斯特凡二世·科特罗曼尼奇自主统治波斯尼亚。', dict(source=SRC, wikidata='Q4870499')),
    ('Battle of Velbazhd', '韦尔巴兹德之战', 'evt.battle', 1330, 1330, [(SER, 'party', ''), (BUL, 'party', '')],
     'Stefan Dečanski and the young Dušan defeated Michael Asen III, who was killed (28 July 1330).', '斯特凡·德恰尼与少年杜尚击败米哈伊尔·阿森三世，后者被杀（1330年7月28日）。', dict(source=SRC_B, wikidata='Q1400440')),
    ('Battle of Rusokastro', '鲁索卡斯特罗之战', 'evt.battle', 1332, 1332, [(BUL, 'party', ''), (BYZ, 'party', '')],
     'Ivan Alexander defeated Andronikos III and recovered the towns lost after Velbazhd.', '伊万·亚历山大击败安德洛尼卡三世，收复韦尔巴兹德之战后所失诸城。', dict(source=SRC_B, wikidata='Q1889668')),
    ('Coronation of Stefan Dušan', '斯特凡·杜尚之加冕', 'evt.succession', 1346, 1346, [(SER, 'party', '')],
     'Dušan was crowned Emperor of the Serbs and Greeks at Skopje (16 April 1346), after the Serbian archbishopric was raised to a patriarchate.', '塞尔维亚大主教区升为牧首区后，杜尚于斯科普里加冕为塞尔维亚人与希腊人之皇帝（1346年4月16日）。', dict(source=SRC)),
    ('Dušan\'s Code', '杜尚法典', 'evt.constitution', 1349, 1349, [(SER, 'party', '')],
     'The law code of the Serbian Empire, adopted by the assembly at Skopje (21 May 1349) and enlarged in 1354.', '塞尔维亚帝国之法典，由斯科普里议会通过（1349年5月21日），1354年增补。', dict(source=SRC, wikidata='Q978404')),
    ('Simeon Uroš\'s proclamation at Kastoria', '西美昂·乌罗什于卡斯托里亚称帝', 'evt.succession', 1356, 1356, [(SIM, 'party', ST_), (SER, 'affected', '')],
     'Driven from Epirus by Nikephoros II, Simeon Uroš proclaimed himself Emperor of the Serbs and Greeks at Kastoria against his nephew Uroš V.', '为尼基弗鲁斯二世逐出伊庇鲁斯后，西美昂·乌罗什于卡斯托里亚自立为塞尔维亚人与希腊人之皇帝，与其侄乌罗什五世相抗。', dict(source=SRC_W)),
    ('Hungarian occupation of Vidin', '匈牙利占领维丁', 'evt.invasion', 1365, 1369, [(BUL, 'affected', ''), (HUN, 'party', '')],
     'Louis I took Vidin and Ivan Sratsimir (1365) and ruled it as the Banate of Bulgaria until Ivan Alexander\'s allies forced its return (1369).', '路易一世取维丁并俘伊万·斯拉齐米尔（1365年），以“保加利亚巴纳特”治之，至伊万·亚历山大之盟友迫其归还（1369年）。', dict(source=SRC_B, wikidata='Q5925761')),
    ('Savoyard crusade', '萨伏依十字军', 'evt.war', 1366, 1367, [(BUL, 'affected', ''), (DOB, 'party', ''), (BYZ, 'party', '')],
     'Amadeus VI of Savoy took the Bulgarian Black Sea towns to force passage for John V; Varna, Emona and Kozyak went to Dobrotitsa for his help.', '萨伏依之阿梅迪奥六世夺取保加利亚黑海诸城以为约翰五世开路；瓦尔纳、埃莫纳与科扎克以多布罗蒂察之助归之。', dict(source=SRC_W, wikidata='Q5925721')),
    ('Battle of the Maritsa', '马里查河之战', 'evt.battle', 1371, 1371, [(SER, 'affected', EN_), (OTT, 'party', ''), (DES, 'affected', ST_), (ZEB, 'affected', ST_)],
     'The Ottomans destroyed the army of King Vukašin and Despot Uglješa at Chernomen (26 September 1371); the provincial lords became Ottoman vassals or ruled on their own.', '奥斯曼于切尔诺门歼灭武卡欣国王与乌格列沙专制君主之军（1371年9月26日）；诸省领主或臣属奥斯曼或自主统治。', dict(source=SRC, wikidata='Q939570')),
    ('Battle of Dubravnica', '杜布拉夫尼察之战', 'evt.battle', 1381, 1381, [(DES, 'party', ''), (OTT, 'party', '')],
     'Lazar\'s nobles Crep and Vitomir routed an Ottoman raiding force near Paraćin (1380 or 1381).', '拉扎尔之贵族茨雷普与维托米尔于帕拉钦附近击溃奥斯曼劫掠军（1380或1381年）。', dict(source=SRC, wikidata='Q700880', certainty=PR)),
    ('Battle of Savra', '萨夫拉之战', 'evt.battle', 1385, 1385, [(ZEB, 'party', ''), (OTT, 'party', '')],
     'The Ottomans called in by Karl Thopia defeated and killed Balša II near Lushnjë (18 September 1385).', '卡尔·托皮亚引入之奥斯曼军于卢什涅附近击败并杀巴尔沙二世（1385年9月18日）。', dict(source=SRC, wikidata='Q2603935')),
    ('Battle of Pločnik', '普洛奇尼克之战', 'evt.battle', 1386, 1386, [(DES, 'party', ''), (OTT, 'party', '')],
     'Lazar repelled Murad I\'s army south-west of Niš after the sultan took the town.', '苏丹取尼什后拉扎尔于其西南击退穆拉德一世之军。', dict(source=SRC, wikidata='Q612288', certainty=PR)),
    ('Siege of Tarnovo', '特尔诺沃之围', 'evt.siege', 1393, 1393, [(BUL, 'affected', ''), (OTT, 'party', '')],
     'Bayezid I\'s son Süleyman took Tarnovo after a three-month siege (17 July 1393); the patriarch Euthymius was exiled.', '巴耶塞特一世之子苏莱曼围攻三月后取特尔诺沃（1393年7月17日）；牧首叶夫蒂米被流放。', dict(source=SRC_B, wikidata='Q3394064')),
    ('Battle of Rovine', '罗维讷之战', 'evt.battle', 1395, 1395, [(WAL, 'party', ''), (OTT, 'party', '')],
     'Mircea of Wallachia fought Bayezid I (17 May 1395); the Ottoman vassals King Marko and Constantine Dejanović fell on the Ottoman side.', '瓦拉几亚之米尔恰与巴耶塞特一世交战（1395年5月17日）；奥斯曼藩属马尔科国王与君士坦丁·德扬诺维奇战死于奥斯曼一方。', dict(source=SRC, wikidata='Q2237751')),
    ('Battle of Tripolje', '特里波列之战', 'evt.battle', 1402, 1402, [(DES, 'party', ST_), (ZEB, 'party', ''), (OTT, 'party', '')],
     'Stefan Lazarević, with Đurađ II Balšić, defeated the Brankovići and their Ottoman allies near Gračanica (November 1402).', '斯特凡·拉扎列维奇与久拉吉二世·巴尔希奇于格拉恰尼察附近击败布兰科维奇家族及其奥斯曼盟军（1402年11月）。', dict(source=SRC, wikidata='Q3395349')),
    ('Battle of Kosmidion', '科斯米迪翁之战', 'evt.battle', 1410, 1410, [(DES, 'party', ''), (OTT, 'party', '')],
     'Stefan Lazarević fought for Musa Çelebi against Süleyman Çelebi outside Constantinople in the Ottoman civil war.', '奥斯曼内战中斯特凡·拉扎列维奇于君士坦丁堡城外助穆萨·切莱比与苏莱曼·切莱比交战。', dict(source=SRC, wikidata='Q4871484')),
    ('Battle of Çamurlu', '恰穆尔卢之战', 'evt.battle', 1413, 1413, [(DES, 'party', ''), (OTT, 'party', '')],
     'Mehmed I, with Serbian and Hungarian troops, defeated and killed Musa near Vitosha (5 July 1413); Stefan gained Koprijan and Znepolje.', '穆罕默德一世借塞尔维亚与匈牙利军于维托沙附近击败并杀穆萨（1413年7月5日）；斯特凡得科普里扬与兹内波列。', dict(source=SRC, wikidata='Q4817327')),
    ('Battle of Doboj', '多博伊之战', 'evt.battle', 1415, 1415, [(BOS, 'party', ''), (HUN, 'party', ''), (OTT, 'party', '')],
     'The Ottomans destroyed Sigismund\'s army in Bosnia (August 1415) and recognised Ostoja; Bosnia turned from Hungarian to Ottoman overlordship.', '奥斯曼于波斯尼亚歼灭西吉斯蒙德之军（1415年8月）并承认奥斯托亚；波斯尼亚由匈牙利宗主转向奥斯曼。', dict(source=SRC)),
    ('Siege of Smederevo (1439)', '斯梅代雷沃之围（1439年）', 'evt.siege', 1439, 1439, [(DES, 'affected', ''), (OTT, 'party', '')],
     'Murad II took Smederevo after three months (18 August 1439); Đurađ Branković had fled to Hungary.', '穆拉德二世围攻三月后取斯梅代雷沃（1439年8月18日）；久拉吉·布兰科维奇已逃往匈牙利。', dict(source=SRC, wikidata='Q12756962')),
    ('Crusade of Varna', '瓦尔纳十字军', 'evt.war', 1443, 1444, [(DES, 'party', ''), (HUN, 'party', ''), (OTT, 'party', '')],
     'Hunyadi\'s Long Campaign with Đurađ\'s Serbian troops (1443) led to the restoration of the Despotate; the crusade ended at Varna (1444).', '匈雅提之长征有久拉吉之塞尔维亚军参与（1443年），促成专制国复位；十字军以瓦尔纳之战告终（1444年）。', dict(source=SRC, wikidata='Q14366850')),
    ('Peace of Szeged', '塞格德和约', 'evt.treaty', 1444, 1444, [(DES, 'party', ST_), (HUN, 'party', ''), (OTT, 'party', '')],
     'The peace between Murad II and Vladislaus of Hungary restored the Serbian Despotate to Đurađ Branković (August 1444).', '穆拉德二世与匈牙利之瓦迪斯瓦夫之和约将塞尔维亚专制国归还久拉吉·布兰科维奇（1444年8月）。', dict(source=SRC, wikidata='Q12809335')),
    ('Stjepan Vukčić\'s war with Ragusa', '斯捷潘·武克契奇与拉古萨之战', 'evt.war', 1451, 1454, [(SAV, 'party', ''), (RAG, 'party', '')],
     'The herceg besieged Dubrovnik to take Konavle; Ragusa put a price on his head; peace in 1454.', '黑塞格为取科纳夫莱围攻杜布罗夫尼克；拉古萨悬赏其首级；1454年媾和。', dict(source=SRC)),
    ('Siege of Novo Brdo (1455)', '新布尔多之围（1455年）', 'evt.siege', 1455, 1455, [(DES, 'affected', ''), (OTT, 'party', '')],
     'Mehmed II took Novo Brdo, the richest mining town of Serbia, with heavy cannon.', '穆罕默德二世以重炮取塞尔维亚最富之矿城新布尔多。', dict(source=SRC, wikidata='Q117374101')),
    ('Siege of Smederevo (1459)', '斯梅代雷沃之围（1459年）', 'evt.siege', 1459, 1459, [(DES, 'affected', EN_), (OTT, 'party', ''), (BOS, 'party', '')],
     'Stephen Tomašević surrendered Smederevo to Mehmed II (20 June 1459), ending the Despotate.', '斯特凡·托马舍维奇向穆罕默德二世交出斯梅代雷沃（1459年6月20日），专制国终结。', dict(source=SRC, wikidata='Q118897977')),
    ('Ottoman conquest of Bosnia', '奥斯曼征服波斯尼亚', 'evt.invasion', 1463, 1463, [(BOS, 'affected', EN_), (SAV, 'affected', ''), (OTT, 'party', '')],
     'Mehmed II overran Bosnia, took Bobovac and Jajce and had Stephen Tomašević executed (May–June 1463).', '穆罕默德二世席卷波斯尼亚，取博博瓦茨与亚伊采并处决斯特凡·托马舍维奇（1463年5—6月）。', dict(source=SRC, wikidata='Q13416014')),
    ('Siege of Shkodra (1478–1479)', '斯库台之围（1478—1479年）', 'evt.siege', 1478, 1479, [(ZEC, 'party', ''), (VEN, 'party', ''), (OTT, 'party', '')],
     'Mehmed II besieged Venetian Shkodër, defended with Zetan help; Žabljak fell, and Venice ceded the town by the Treaty of Constantinople (1479).', '穆罕默德二世围攻威尼斯之斯库台，泽塔人助守；日阿布利亚克陷落，威尼斯依君士坦丁堡条约割让该城（1479年）。', dict(source=SRC, wikidata='Q7510403')),
    ('Fall of Novi', '诺维陷落', 'evt.siege', 1481, 1482, [(SAV, 'affected', EN_), (OTT, 'party', '')],
     'Bayezid II\'s forces besieged Novi, defended by Vlatko with Hungarian help, from autumn 1481 to December 1481 or January 1482.', '巴耶塞特二世之军自1481年秋至1481年12月或1482年1月围攻弗拉特科借匈牙利之助所守之诺维。', dict(source=SRC))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop("source", W), **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E03438', DES, 'party', '', 'Prince Lazar led the Serbian army and was killed', '拉扎尔公爵率塞尔维亚军并战死', SRC),
        ('E03438', BRA, 'party', ST_, 'Vuk Branković fought at Kosovo and was the strongest Serbian lord after it', '武克·布兰科维奇参战，战后为最强之塞尔维亚领主', SRC),
        ('E03438', BOS, 'party', '', 'Tvrtko I sent troops under Vlatko Vuković', '特夫尔特科一世遣弗拉特科·武科维奇率军参战', SRC),
        ('E03439', VID, 'party', EN_, 'Ivan Sratsimir joined Sigismund\'s crusade; Bayezid took Vidin after the battle', '伊万·斯拉齐米尔加入西吉斯蒙德之十字军；战后巴耶塞特取维丁', SRC_B),
        ('E03439', BRA, 'affected', EN_, 'Bayezid took Vuk Branković\'s lands for his part in the crusade', '巴耶塞特因武克·布兰科维奇参与十字军而夺其领地', SRC),
        ('E02608', DES, 'party', ST_, 'Stefan Lazarević fought for Bayezid; he returned as despot', '斯特凡·拉扎列维奇为巴耶塞特作战；返国时为专制君主', SRC),
        ('E04773', DES, 'party', '', 'Stefan Lazarević was a party to the treaty with Süleyman Çelebi', '斯特凡·拉扎列维奇为与苏莱曼·切莱比所订条约之一方', SRC),
        ('E03442', DES, 'party', '', 'Đurađ Branković sent troops to Mehmed II as an Ottoman vassal', '久拉吉·布兰科维奇以奥斯曼藩属遣军助穆罕默德二世', SRC),
        ('E05333', SER, 'party', '', 'Serbian troops fought with Epirus and Achaea against Nicaea', '塞尔维亚军与伊庇鲁斯及亚该亚共抗尼西亚', SRC_W)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 8. flags (§7c, strict): none recorded (notes/scripts/s270_flag_check.py)

# ------------------------------------------------------------------ 9. administrations (W10): gaps and the years after the ends
AD = []
for kw in [
        dict(name_en='Šubić Bosnia (1299–1322)', name_zh='舒比奇家族之波斯尼亚（1299—1322年）', type='client_state', start=1299, end=1322, admin_polity_ids=HUN, native_polity_id=BOS,
             present_day_codes='BIH', certainty=PR, source=SRC, note_en='Bosnia under the Šubić bans of Croatia, lords of Bosnia within the Hungarian crown (Mladen I, Paul, Mladen II), with Stephen II as their vassal ban from 1314, until Bliska (1322).',
             note_zh='匈牙利王冠下克罗地亚之舒比奇家族巴恩为波斯尼亚领主（姆拉登一世、保罗、姆拉登二世）治下之波斯尼亚，1314年起斯特凡二世为其封臣巴恩，至布利斯卡之战（1322年）。'),
        dict(name_en='Bulgaria under Nogai\'s appointees (1292–1300)', name_zh='那海所立者治下之保加利亚（1292—1300年）', type='client_state', start=1292, end=1300, admin_polity_ids=GH, native_polity_id=BUL,
             present_day_codes='BGR', certainty=PR, source=SRC_B, note_en='Smilets, his son Ivan II and Chaka, installed by or through Nogai of the Golden Horde (D2 a: the dependency gap).',
             note_zh='金帐汗国那海所立或借其力入主之斯米列茨、其子伊万二世与恰卡（D2 a：依附中断）。'),
        dict(name_en='Serbian and Hungarian occupation of Syrmia (1319–1321)', name_zh='塞尔维亚与匈牙利占领斯雷姆（1319—1321年）', type='military_occupation', start=1319, end=1321, admin_polity_ids=f'{SER};{HUN}', native_polity_id=SYR,
             present_day_codes='SRB', certainty=PR, source=SRC_W, note_en='Milutin\'s conquest of Dragutin\'s lands and Charles I\'s capture of Mačva and Belgrade, until Vladislav II\'s return (1321).',
             note_zh='米卢廷征服德拉古廷之地，查理一世夺取马奇瓦与贝尔格莱德，至弗拉迪斯拉夫二世返回（1321年）。'),
        dict(name_en='Moravian Serbia under Ottoman suzerainty (1390–1402)', name_zh='奥斯曼宗主权下之摩拉维亚塞尔维亚（1390—1402年）', type='client_state', start=1390, end=1402, admin_polity_ids=OTT, native_polity_id=DES,
             present_day_codes='SRB', certainty=PR, source=SRC, note_en='The Lazarević principality as an Ottoman vassal serving in the sultan\'s wars (D3 a: the dependency gap), until Stefan acted on his own after Ankara.',
             note_zh='拉扎列维奇公国以奥斯曼藩属为苏丹作战（D3 a：依附中断），至安卡拉之战后斯特凡自主行事。'),
        dict(name_en='Ottoman Serbia (1441–1444)', name_zh='奥斯曼之塞尔维亚（1441—1444年）', type='military_occupation', start=1441, end=1444, admin_polity_ids=OTT, native_polity_id=DES,
             present_day_codes='SRB;XKX', certainty=C, source=SRC, note_en='Ottoman governors (Ishak Bey, Isa Bey Isaković) after the conquest of 1439–1441, until the Peace of Szeged.',
             note_zh='1439—1441年征服后之奥斯曼总督（伊沙克贝伊、伊萨贝伊·伊萨科维奇），至塞格德和约。'),
        dict(name_en='Ottoman Serbia: the sanjak of Smederevo (1459–1804)', name_zh='奥斯曼之塞尔维亚：斯梅代雷沃桑贾克（1459—1804年）', type='colony', start=1459, end=1804, admin_polity_ids=OTT, native_polity_id=DES,
             present_day_codes='SRB', certainty=C, source=SRC, note_en='The sanjak (pashalik) of Smederevo, later of Belgrade, with the Habsburg occupations of 1688–1690 and 1718–1739, until the First Serbian Uprising (1804; tested in B24).',
             note_zh='斯梅代雷沃（后为贝尔格莱德）桑贾克（帕夏辖区），含1688—1690与1718—1739年哈布斯堡占领，至第一次塞尔维亚起义（1804年；于B24检验）。'),
        dict(name_en='Ottoman Bosnia (1463–1878)', name_zh='奥斯曼之波斯尼亚（1463—1878年）', type='colony', start=1463, end=1878, admin_polity_ids=OTT, native_polity_id=BOS,
             present_day_codes='BIH', certainty=C, source=SRC, note_en='The sanjak and later eyalet of Bosnia, until the Austro-Hungarian occupation (1878; A0435).', note_zh='波斯尼亚桑贾克及后来之省，至奥匈占领（1878年；A0435）。'),
        dict(name_en='Ottoman Herzegovina (1482–1878)', name_zh='奥斯曼之黑塞哥维那（1482—1878年）', type='colony', start=1482, end=1878, admin_polity_ids=OTT, native_polity_id=SAV,
             present_day_codes='BIH;MNE', certainty=C, source=SRC, note_en='The sanjak of Herzegovina (Hersek), until the Austro-Hungarian occupation (1878).', note_zh='黑塞哥维那（赫塞克）桑贾克，至奥匈占领（1878年）。'),
        dict(name_en='Ottoman Bulgaria (1395–1878)', name_zh='奥斯曼之保加利亚（1395—1878年）', type='colony', start=1395, end=1878, admin_polity_ids=OTT, native_polity_id=BUL,
             present_day_codes='BGR', certainty=C, source=SRC_B, note_en='The Tarnovo and Nikopol lands in the beylerbeylik of Rumelia, later the eyalet of Silistra and the Danube vilayet, until the Principality of Bulgaria (1878; B26).',
             note_zh='特尔诺沃与尼科波尔诸地属鲁米利亚贝勒贝伊辖区，后属锡利斯特拉省与多瑙河行省，至保加利亚公国（1878年；B26）。'),
        dict(name_en='Ottoman Vidin (1396–1878)', name_zh='奥斯曼之维丁（1396—1878年）', type='colony', start=1396, end=1878, admin_polity_ids=OTT, native_polity_id=VID,
             present_day_codes='BGR', certainty=C, source=SRC_B, note_en='The sanjak of Vidin (Constantine II\'s disputed vassal rule to 1422 recorded; Osman Pazvantoğlu\'s rule 1794–1807 tested in B24), until 1878.',
             note_zh='维丁桑贾克（君士坦丁二世至1422年之有争议藩属统治另行记录；奥斯曼·帕兹万特奥卢1794—1807年之统治于B24检验），至1878年。'),
        dict(name_en='Ottoman Dobruja (1388–1878)', name_zh='奥斯曼之多布罗加（1388—1878年）', type='colony', start=1388, end=1878, admin_polity_ids=OTT, native_polity_id=DOB,
             present_day_codes='BGR;ROU', certainty=PR, source=SRC_W, note_en='Ivanko as an Ottoman vassal (to 1399), Mircea of Wallachia\'s rule (1406–1411), then the sanjak of Silistra, until 1878.',
             note_zh='伊万科以奥斯曼藩属据之（至1399年），瓦拉几亚之米尔恰统治（1406—1411年），继为锡利斯特拉桑贾克，至1878年。'),
        dict(name_en='Ottoman Thessaly (1393–1881)', name_zh='奥斯曼之色萨利（1393—1881年）', type='colony', start=1393, end=1881, admin_polity_ids=OTT, native_polity_id=SIM,
             present_day_codes='GRC', certainty=C, source=SRC_W, note_en='The sanjak of Tirhala after Bayezid I\'s conquest, until the cession to Greece (1881).', note_zh='巴耶塞特一世征服后之特里卡拉桑贾克，至割让希腊（1881年）。'),
        dict(name_en='Ottoman Zeta (1496–1516)', name_zh='奥斯曼之泽塔（1496—1516年）', type='colony', start=1496, end=1516, admin_polity_ids=OTT, native_polity_id=ZEC,
             present_day_codes='MNE', certainty=PR, source=SRC, note_en='Stefan II Crnojević as an Ottoman vassal (1496–1499), the sanjak of Scutari (1499) and of Montenegro (1514), until the prince-bishops of Cetinje (1516; tested in B24).',
             note_zh='斯特凡二世·茨尔诺耶维奇以奥斯曼藩属据之（1496—1499年），斯库台桑贾克（1499年）与黑山桑贾克（1514年），至采蒂涅采邑主教（1516年；于B24检验）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
d.set_exclusion('X1119', source=SRC_W, reason='re-tested in S270 (D8 a): Simeon Uroš\'s realm (1356–1373) added as P02199; the record now covers Thessaly after 1373',
                name_en='Thessaly under the Caesars Alexios and Manuel Angelos Philanthropenos (1373–1393)', name_zh='恺撒阿列克修斯与曼努埃尔·安格洛斯·菲兰特罗佩诺斯治下之色萨利（1373—1393年）',
                start='1373', end='1393', outcome='i5_v3', related_polity_id=BYZ,
                reason_en='Re-tested (S270, D8 a; deferred from S269): the realm of Simeon Uroš and John Uroš (1356–1373) is a polity (P02199). After John Uroš\'s abdication (1373) '
                'Alexios Angelos Philanthropenos, a Byzantine magnate with the rank of Caesar, and his brother or son Manuel held Thessaly under Byzantine suzerainty until Bayezid I '
                'took it (1393): lords holding of the emperor, with no war or treaty of their own recorded (I5 V3), as Thessaly in 1318–1333 (X1122).',
                reason_zh='已再检验（S270，D8 a；自S269移来）：西美昂·乌罗什与约翰·乌罗什之国（1356—1373年）为政体（P02199）。约翰·乌罗什退位（1373年）后，拜占庭豪强、恺撒阿列克修斯·安格洛斯·菲兰特罗佩诺斯及其弟或子曼努埃尔'
                '在拜占庭宗主权下据有色萨利，至巴耶塞特一世取之（1393年）：向皇帝效忠之领主，无自身战争或条约之记载（I5 V3），同1318—1333年之色萨利（X1122）。')
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Serbian provincial lords under Uroš V (1355–1371)', '乌罗什五世治下之塞尔维亚诸省领主（1355—1371年）', 1355, 1371, '', '', 'i5_v3', SER, SRC,
         'Tested (S270, screening C089): the great lords of the Serbian Empire under Uroš V, Vukašin Mrnjavčević at Prilep (co-king from 1365, a row of P00497), Jovan Uglješa, despot '
         'at Serres (1365–1371, with his own church agreement with Constantinople, 1368), Nikola Altomanović (1366–1373), the Balšići in Zeta, Lazar, Vuk Branković and the Dejanović, '
         'held their provinces under the emperor and fought his wars or one another (I5 V3). From his death (1371) Moravian Serbia (P00669) and Zeta (P02201) are polities; '
         'Altomanović was crushed by Lazar and Tvrtko in 1373 (about two years on his own; noted, not added). Uglješa and Vukašin fell at the Maritsa (1371).',
         '已检验（S270，筛选C089）：乌罗什五世治下塞尔维亚帝国之大领主，普里莱普之武卡欣·姆尔尼亚夫切维奇（1365年起为共治国王，见P00497之一行）、塞雷斯之专制君主约万·乌格列沙（1365—1371年，'
         '1368年自与君士坦丁堡订教会协定）、尼古拉·阿尔托马诺维奇（1366—1373年）、泽塔之巴尔希奇家族、拉扎尔、武克·布兰科维奇与德扬诺维奇家族，皆在皇帝之下据有其省，为其作战或互相攻伐（I5 V3）。'
         '自其卒（1371年）起摩拉维亚塞尔维亚（P00669）与泽塔（P02201）为政体；阿尔托马诺维奇于1373年为拉扎尔与特夫尔特科所灭（自主约两年；附注，不新增）。乌格列沙与武卡欣阵亡于马里查河（1371年）。'),
        ('Ottoman vassal lordships in Macedonia (1371–1395)', '马其顿之奥斯曼藩属领地（1371—1395年）', 1371, 1395, '', '', 'i5_v3', OTT, SRC,
         'Tested (S270, screening C089; D4 a): after the Maritsa the lords of Macedonia became Ottoman vassals: King Marko at Prilep (P00668, removed in S270), the Dejanović brothers '
         'Jovan and Constantine Dragaš at Velbazhd and Kumanovo, Radoslav Hlapen and Nikola Bagaš at Voden (Edessa; Bagaš to 1385). They paid tribute and served in the sultan\'s '
         'wars (Marko and Constantine fell at Rovine, 1395); no war or treaty of their own against their overlord is recorded (I5 V3, the screening\'s reading).',
         '已检验（S270，筛选C089；D4 a）：马里查河之战后马其顿诸领主臣属奥斯曼：普里莱普之马尔科国王（P00668，S270移除）、韦尔巴兹德与库马诺沃之德扬诺维奇兄弟约万与君士坦丁·德拉加什、'
         '沃登（埃德萨）之拉多斯拉夫·赫拉彭与尼古拉·巴加什（巴加什至1385年）。其纳贡并为苏丹作战（马尔科与君士坦丁战死于罗维讷，1395年）；未见其自行对抗宗主之战争或条约（I5 V3，筛选之解读）。'),
        ('Lands of Vuk Branković\'s sons (1397–1412)', '武克·布兰科维奇诸子之领地（1397—1412年）', 1397, 1412, '', '', 'i5_v3', OTT, SRC,
         'Tested (S270, D5 a): Bayezid I returned part of Vuk Branković\'s lands to his sons Grgur and Đurađ as Ottoman vassals; Đurađ fought Stefan Lazarević at Tripolje (1402) on '
         'the Ottoman side and served the Ottoman princes in the interregnum until he was reconciled with his uncle (1412) and became his heir (I5 V3). The district of 1389–1396 is P00670.',
         '已检验（S270，D5 a）：巴耶塞特一世将武克·布兰科维奇之部分领地归还其子格尔古尔与久拉吉，为奥斯曼藩属；久拉吉站在奥斯曼一方于特里波列与斯特凡·拉扎列维奇交战（1402年），'
         '空位期间为奥斯曼诸王子效力，至与其舅和解（1412年）并成为其继承人（I5 V3）。1389—1396年之辖地见P00670。'),
        ('Lords of Vidin (1257–1323)', '维丁诸领主（1257—1323年）', 1257, 1323, '', '', 'i5_v3', BUL, SRC_B,
         'Tested (S270, screening C086): Rostislav Mikhailovich (1257–1262) and Jacob Svetoslav (c. 1263–1273) held Vidin as Hungarian vassals claiming the Bulgarian crown (rows of '
         'P00545 as rival claimants); the despot Shishman (c. 1280 – before 1313) under Tarnovo and the Tatars, beaten by Milutin after his attack on Serbia (1292) and restored as his '
         'vassal; his son Michael Shishman, despot until he was elected emperor (1323). Each served an overlord\'s wars or claimed the Bulgarian throne itself (I5 V3).',
         '已检验（S270，筛选C086）：罗斯季斯拉夫·米哈伊洛维奇（1257—1262年）与雅科夫·斯韦托斯拉夫（约1263—1273年）以匈牙利封臣据维丁而争保加利亚王位（列为P00545之对立君主）；'
         '专制君主希什曼（约1280年至1313年前）臣属特尔诺沃与鞑靼人，攻塞尔维亚（1292年）后为米卢廷所败并复立为其封臣；其子米哈伊尔·希什曼为专制君主至当选为帝（1323年）。皆为宗主作战或自争保加利亚王位（I5 V3）。'),
        ('Despotate of Lovech (1330–1331)', '洛韦奇专制国（1330—1331年）', 1330, 1331, '', '', 'i5_v3', BUL, SRC_W,
         'Tested (S270, screening C086): the future emperor Ivan Alexander held Lovech as a despot of the Bulgarian ruler until his election (1331): an appanage (S184 R4 a). '
         'The enwiki claim that the despotate lasted until Lovech fell (1446) rests on no cited source and is not entered.',
         '已检验（S270，筛选C086）：未来之皇帝伊万·亚历山大以保加利亚君主之专制君主据洛韦奇至其当选（1331年）：封地（S184 R4 a）。英文维基所谓该专制国延续至洛韦奇陷落（1446年）之说无所引出处，不予采录。'),
        ('Bosnian magnates (Hrvoje Vukčić, the Kosača before 1448, the Pavlović)', '波斯尼亚诸大贵族（赫尔沃耶·武克契奇、1448年前之科萨查家族、帕夫洛维奇家族）', 1391, 1448, '', '', 'i5_v3', BOS, SRC,
         'Tested (S270, screening C089; D6 a): the great nobles of the Bosnian kingdom, Hrvoje Vukčić Hrvatinić (grand duke, duke of Split for Ladislaus of Naples 1403–1413), Sandalj '
         'Hranić Kosača (1392–1435) and Stjepan Vukčić Kosača before his ducal title, Pavle Radenović and his sons, made and unmade kings in the stanak and treated with Ragusa, Venice '
         'and the Ottomans, but as members of the kingdom (I5 V3). Stjepan Vukčić\'s duchy from 1448 is P02202.',
         '已检验（S270，筛选C089；D6 a）：波斯尼亚王国之大贵族，赫尔沃耶·武克契奇·赫尔瓦蒂尼奇（大公爵，1403—1413年为那不勒斯拉迪斯拉斯之斯普利特公爵）、桑达尔·赫拉尼奇·科萨查（1392—1435年）'
         '与取公爵称号前之斯捷潘·武克契奇·科萨查、帕夫莱·拉登诺维奇及其诸子，于斯塔纳克废立诸王并与拉古萨、威尼斯及奥斯曼交涉，然为王国之成员（I5 V3）。1448年起斯捷潘·武克契奇之公国见P02202。'),
        ('Constantine II at Vidin (1397–1422)', '维丁之君士坦丁二世（1397—1422年）', 1397, 1422, CI, '', 'i5_v3', OTT, SRC_B,
         'Tested (S270, D1 a): Ivan Sratsimir\'s son Constantine, junior co-emperor from about 1395, may have held part of his father\'s lands around Vidin, probably as an Ottoman vassal, '
         'until his death (1422) (enwiki, after Pavlov and Tyutyundzhiev; mainstream historians end the state in 1396). Recorded as the nominal end of P02200.',
         '已检验（S270，D1 a）：伊万·斯拉齐米尔之子君士坦丁，约1395年起为少共治皇帝，或以奥斯曼藩属据维丁一带其父之部分土地，至其卒（1422年）（英文维基，据帕夫洛夫与秋秋恩季耶夫；主流史家以1396年为国家终结）。'
         '记为P02200之名义终止。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (SER, 'Grand Principality of Serbia', 'same', 'Q1311990', 'Snapshots 1094–1168 (19.9 to 28.9 thousand km²)', '快照1094—1168年（1.99万至2.89万平方公里）'),
        (SER, 'Kingdom of Serbia', 'same', 'Q241748', 'Snapshots 1188–1351 (38.3 to 102.4 thousand km²); the 1880–1884 layer of the same name is the modern kingdom', '快照1188—1351年（3.83万至10.24万平方公里）；同名之1880—1884年图层为近代王国'),
        (SER, 'Serbian Empire', 'part', 'Q1406298', 'The snapshots 1352–1374 (186.9 and 184.9 thousand km²); those of 1375–1458 are the Despotate (P00669)', '1352—1374年之快照（18.69万与18.49万平方公里）；1375—1458年者属专制国（P00669）'),
        (DES, 'Serbian Empire', 'part', 'Q1406298', 'The snapshots 1375–1458 (46.5 to 73.7 thousand km²; date_check: drawn through the gaps 1390–1402 and 1441–1444)', '1375—1458年之快照（4.65万至7.37万平方公里；date_check：绘过1390—1402与1441—1444年之中断）'),
        (BOS, 'Banate of Bosnia', 'same', 'Q3627069', 'Snapshots 1188–1384 (18.1 to 49.0 thousand km²; date_check: drawn through the gap 1299–1322)', '快照1188—1384年（1.81万至4.90万平方公里；date_check：绘过1299—1322年之中断）'),
        (BOS, 'Kingdom of Bosnia', 'same', 'Q2980623', 'Snapshots 1385–1481 (52.4 to 8.1 thousand km²; date_check: 1463–1481 after the end in 1463, a Hungarian-held remnant)', '快照1385—1481年（5.24万至8100平方公里；date_check：1463年终止后之1463—1481年，匈牙利所据之残部）'),
        (BUL, 'Second Bulgarian Empire', 'same', 'Q420759', 'Snapshots 1188–1394 (96.5 to 312.3 thousand km²; date_check: drawn through the gap 1292–1300)', '快照1188—1394年（9.65万至31.23万平方公里；date_check：绘过1292—1300年之中断）'),
        (SYR, 'Kingdom of Syrmia', 'same', 'Q1309492', 'Snapshots 1285–1325 (23.8 and 24.0 thousand km²; Wikipedia field "Syrmia"; date_check: drawn through the gap 1319–1321 and to 1325)', '快照1285—1325年（2.38万与2.40万平方公里；维基字段“斯雷姆”；date_check：绘过1319—1321年之中断并至1325年）'),
        (DOB, 'Despotate of Dobruja', 'same', 'Q542165', 'Snapshots 1363–1394 (21.7 and 21.6 thousand km²; date_check: 1389–1394 after the end in 1388)', '快照1363—1394年（2.17万与2.16万平方公里；date_check：1388年终止后之1389—1394年）'),
        (VID, 'Despotate of Vidin', 'same', 'Q927154', 'Snapshots 1363–1401 (17.1 and 16.4 thousand km²; date_check: 1363–1370 the appanage, 1397–1401 after the end)', '快照1363—1401年（1.71万与1.64万平方公里；date_check：1363—1370年为封地，1397—1401年在终止后）'),
        (ZEB, 'Serbian Despots', 'same', '', 'Snapshots 1375–1421 (29.5 to 7.0 thousand km²): a layer whose Wikipedia field reads "Serbian Despotate" (Q878319) but drawn over Zeta and northern Albania for the Balšić years', '快照1375—1421年（2.95万至7000平方公里）：维基字段作“塞尔维亚专制国”（Q878319），然所绘为巴尔希奇家族时期之泽塔与阿尔巴尼亚北部'),
        (SAV, 'Duchy of Saint Sava', 'same', 'Q106311455', 'Snapshots 1453–1474 (2.78 thousand km², the Novi region only; date_check: no layer 1448–1452 and 1475–1482)', '快照1453—1474年（2780平方公里，仅诺维地区；date_check：1448—1452与1475—1482年无图层）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Republic of Venice 1205–1508 (no. 21: A B A B A B); Western Qin (no. 6: C C C C C C, a typical small state);
# Kamakura shogunate 1221–1274 (no. 5: C B B C B C).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
NT = g('C', 'Standard techniques of the region.', '本区域通行技术。')
ORD = g('C', 'Ordinary for its time.', '同时代一般水平。')
OC = g('C', 'Ordinary output.', '文化产出一般。')
SMW = g('C', 'Wars of a regional state.', '地区国家之战事。')
FEU = g('C', 'A feudal monarchy of ruler and magnates.', '君主与大贵族之封建君主制。')
AGR = g('C', 'Agrarian and pastoral economy with some trade.', '农牧经济兼有贸易。')
LOSS = g('D', 'Defeat and loss of territory.', '战败失地。')
PLG = g('D', 'Plague and depopulation.', '瘟疫与人口减少。')
TRIB = g('D', 'A tributary of a stronger neighbour.', '强邻之纳贡国。')
MINES = g('B', 'Silver and lead mines and the Ragusan trade.', '银铅矿与拉古萨贸易。')
TSAR = g('C', 'A Byzantine-style court and boyar council.', '拜占庭式宫廷与贵族议会。')
RT = {
  SER: [CC(AGR, g('C', 'Raids and wars with Byzantium.', '与拜占庭之劫掠与战争。'), OC, NT, g('C', 'Grand princes under Byzantine overlordship.', '拜占庭宗主下之大公。'), ORD),
        CC(AGR, g('B', 'Won independence and united the Serb lands.', '赢得独立并统一塞尔维亚诸地。'), g('B', 'Studenica and Sava\'s church.', '斯图德尼察与萨瓦之教会。'), NT, FEU, ORD),
        CC(MINES, SMW, g('B', 'Žiča, Mileševa and Sopoćani.', '日察、米莱舍瓦与索波查尼。'), NT, g('B', 'Royal government and an autocephalous church.', '王室政府与自主教会。'), ORD),
        CC(g('B', 'The mining boom and silver coinage.', '矿业繁荣与银币。'), g('B', 'Conquests in Macedonia; victory at Velbazhd.', '征服马其顿；韦尔巴兹德之胜。'), g('B', 'Gračanica and the royal churches.', '格拉恰尼察与诸王室教堂。'), NT, FEU, ORD),
        CC(g('B', 'Mines, trade and conquered cities.', '矿业、贸易与所征服之城市。'), g('B', 'Doubled the realm by conquest.', '以征服使国土倍增。'), g('B', 'Dečani and the patriarchate.', '德恰尼修道院与牧首区。'), NT, g('B', 'Dušan\'s Code.', '杜尚法典。'), ORD),
        CC(AGR, g('D', 'Defeat at the Maritsa.', '败于马里查河。'), OC, NT, g('D', 'Great lords ruled the provinces.', '诸大领主各据其省。'), ORD)],
  BOS: [CC(AGR, SMW, g('B', 'Kulin\'s charter and the Bosnian Church.', '库林特许状与波斯尼亚教会。'), NT, FEU, ORD),
        CC(AGR, SMW, OC, NT, g('D', 'A reduced core under Hungarian pressure.', '匈牙利压力下缩小之核心。'), ORD),
        CC(MINES, g('B', 'Took Usora, Soli and Hum.', '取乌索拉、索利与胡姆。'), OC, NT, FEU, ORD),
        CC(MINES, SMW, OC, NT, FEU, ORD),
        CC(MINES, g('B', 'Tvrtko took the coast and Dalmatia.', '特夫尔特科取海岸与达尔马提亚。'), OC, NT, FEU, ORD),
        CC(MINES, SMW, OC, NT, g('D', 'Kings made and unmade by magnates.', '诸王由大贵族废立。'), ORD),
        CC(MINES, SMW, OC, NT, FEU, ORD),
        CC(MINES, LOSS, OC, NT, TRIB, ORD)],
  BUL: [CC(AGR, g('B', 'Won independence; victory at Adrianople.', '赢得独立；阿德里安堡之胜。'), OC, NT, TSAR, ORD),
        CC(g('B', 'Trade and coinage under Ivan Asen II.', '伊万·阿森二世治下之贸易与铸币。'), g('B', 'Klokotnitsa and wide conquests.', '克罗科特尼察之战与广大征服。'), g('B', 'Tarnovo\'s churches and the patriarchate.', '特尔诺沃诸教堂与牧首区。'), NT, TSAR, ORD),
        CC(AGR, LOSS, OC, NT, g('C', 'Regencies paying Mongol tribute.', '向蒙古纳贡之摄政。'), ORD),
        CC(AGR, LOSS, OC, NT, g('D', 'Civil wars of rival claimants.', '诸争位者之内战。'), g('D', 'The peasant rising of Ivaylo.', '伊瓦伊洛农民起义。')),
        CC(AGR, TRIB, OC, NT, TSAR, ORD),
        CC(g('B', 'Grain exports and Black Sea trade.', '谷物出口与黑海贸易。'), g('B', 'Recovered Thrace; Skafida.', '收复色雷斯；斯卡菲达之战。'), OC, NT, TSAR, ORD),
        CC(AGR, LOSS, OC, NT, TSAR, ORD),
        CC(g('B', 'Grain and Black Sea trade.', '谷物与黑海贸易。'), SMW, g('B', 'The Tarnovo literary school.', '特尔诺沃文学派。'), NT, TSAR, PLG),
        CC(AGR, LOSS, OC, NT, TRIB, ORD)],
  SYR: [CC(AGR, SMW, OC, NT, FEU, ORD), CC(AGR, LOSS, OC, NT, FEU, ORD)],
  BRA: [CC(g('B', 'The Novo Brdo and Trepča mines.', '新布尔多与特雷普恰诸矿。'), SMW, OC, NT, FEU, ORD)],
  DES: [CC(MINES, g('B', 'Held off the Ottomans until Kosovo.', '抵御奥斯曼至科索沃之战。'), g('B', 'Ravanica and the Morava school.', '拉瓦尼察与摩拉维亚派。'), NT, FEU, ORD),
        CC(g('B', 'Silver of Novo Brdo and Srebrenica.', '新布尔多与斯雷布雷尼察之银。'), SMW, g('B', 'The Resava school and Stefan\'s library.', '雷萨瓦派与斯特凡之藏书。'), NT, FEU, ORD),
        CC(MINES, LOSS, OC, g('B', 'The fortress of Smederevo.', '斯梅代雷沃要塞。'), FEU, ORD),
        CC(AGR, LOSS, OC, NT, TRIB, ORD)],
  DOB: [CC(g('B', 'Black Sea grain ports.', '黑海谷物港口。'), g('B', 'A fleet against Genoa and Trebizond.', '对抗热那亚与特拉布宗之舰队。'), OC, NT, FEU, ORD)],
  SIM: [CC(AGR, SMW, g('B', 'Founded the Meteora monasteries.', '创建迈泰奥拉诸修道院。'), NT, g('C', 'A court of Serbs, Greeks and Albanians.', '塞尔维亚人、希腊人与阿尔巴尼亚人之宫廷。'), ORD)],
  VID: [CC(AGR, SMW, OC, NT, TSAR, ORD)],
  ZEB: [CC(g('B', 'Coastal trade and its own coinage.', '沿海贸易与自铸钱币。'), SMW, OC, NT, FEU, ORD), CC(AGR, SMW, OC, NT, FEU, ORD)],
  SAV: [CC(g('B', 'Salt and caravan trade with Ragusa.', '盐业与对拉古萨之商队贸易。'), SMW, OC, NT, FEU, ORD), CC(AGR, LOSS, OC, NT, TRIB, ORD)],
  ZEC: [CC(AGR, SMW, OC, NT, FEU, ORD),
        CC(AGR, SMW, g('B', 'The first South Slavic printed books.', '南斯拉夫人首批印刷书籍。'), g('B', 'The Cetinje printing press.', '采蒂涅印刷所。'), FEU, ORD)]}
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
        rate(sid, gr, SRC_P[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46); rulers inside spans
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
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1])
