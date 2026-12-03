"""S269 — S3-G11-B15: the Byzantine successor states and the Frankokratia, 1204–1479, and the Hospitallers from Rhodes to Malta
(standards v1.58; S250 screening, batch plan B15: candidates C075, C077, C078, C080, C088). Treats Hospitaller Malta (P00787), extended to Rhodes;
adds the Despotate of Epirus, the Principality of Achaea and the Duchy of Athens (screening adds), and by the tests the Kingdom of Thessalonica,
the Lordship of Rhodes of the Gabalas, the Duchy of the Archipelago, the Empire of Thessalonica, Thessaly, the Catalan and the Acciaioli duchies
of Athens, the Tocco County Palatine of Cephalonia, the Despotate of Epirus at Ioannina and the Despotate of the Morea after 1453; the other
lordships tested are recorded.
Every ruler row against the English Wikipedia lists ("List of grand masters of the Knights Hospitaller", "Prince of Achaea", "Duchy of Athens",
"Duchy of the Archipelago", "County Palatine of Cephalonia and Zakynthos", the rulers' articles) with Britannica, Setton's History of the Crusades,
the Foundation of the Hellenic World and the Gran Enciclopèdia Catalana as independent sources where they reach; re-phasing, dated attributes,
codes, per-phase measures, events, the flag check, relations, personal unions, administrations (W10), records, crosswalk (Cliopatria v0.21,
cloned 2026-11-23) and ratings (rubric v2.1).
PROPOSED and APPLIED 2026-11-23 (S269; Xuhui approved D1–D8 all a). Report notes/sessions/2026-11-23-S269-G11-B15.md. Templates: changes/S267_G11_B13c.py, changes/S262_G11_B10b.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Hospitallers: 'a' one polity from the conquest of Rhodes (1310) to Napoleon (1798), P00787 extended, with a gap 1522–1530 (the same
     order and grand master returned after eight years; §3.3) | 'b' Hospitaller Rhodes (1310–1522) a polity of its own, P00787 unchanged.
  D2 Epirus and Thessalonica after Klokotnitsa (1230): 'a' the Despotate of Epirus continues under Michael II and the Empire of Thessalonica
     (1230–1246) is a polity that split from it | 'b' the Komnenodoukas state continues at Thessalonica to 1246 and Michael II's Epirus is a
     new polity from 1230.
  D3 Ioannina, 1367–1449: 'a' a polity of its own (Thomas Preljubović, Esau de' Buondelmonti, the Tocco) | 'b' a third span of the Despotate
     of Epirus (Maria Angelina, granddaughter of John Orsini, as heir; §3.3).
  D4 The division of 1268: 'a' not an equal partition: Epirus continues under Nikephoros I and Thessaly (1268–1318) is a polity that split
     from it | 'b' the S170 partition reading: Epirus ends in 1268 and both halves are new polities.
  D5 The Duchy of Athens: 'a' three polities by §3.1 R2 (the de la Roche and Brienne duchy 1205–1311; the Catalan duchy 1311–1388; the
     Acciaioli duchy 1388–1458) | 'b' one polity 1205–1458 with the conquests as phases (the screening's reading).
  D6 The Kingdom of Thessalonica: 'a' a polity 1204–1209, recorded i5_v1 for 1209–1224 under the imperial regency | 'b' recorded i5_v3
     for 1204–1224.
  D7 The Aegean lordships: 'a' the Gabalas' Rhodes added (c. 1204–1248); the Gattilusi (i5_v3) and the Zaccaria of Chios (i5_v1) recorded |
     'b' the Gattilusi of Lesbos also added (1355–1462).
  D8 The Morea after 1453: 'a' the Despotate of the Morea a polity 1453–1460 | 'b' recorded i5_v3 (an Ottoman tributary appanage).

Run from the repo root:  python changes/S269_G11_B15.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S269')
DATE = '2026-11-23'
W, CLIO = 'enwiki', 'cliopatria'
SE = 'reg.south_europe'
HOS = 'P00787'
BYZ, LAT, VEN, GEN, NAP, SIC, ARA, OTT, BUL, SER, PAP = 'P00176', 'P00559', 'P00297', 'P00502', 'P00609', 'P00521', 'P00539', 'P00621', 'P00545', 'P00497', 'P00317'
HRE, NAP2, FR1, GBR, MAM = 'P00338', 'P00729', 'P00904', 'P00859', 'P00590'
TAG = ('S3-G11-B15 (S269): ', 'S3-G11-B15（S269）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
X, CI = 'exact', 'circa'
MON, REG, RIV, EFF, GG = 'monarch', 'regent', 'rival_claimant', 'effective_ruler', 'governor_general'
GM, DES, PRN, PRS, DUK, DCS, CNT, LRD, KNG, EMP, BSA, SEB, REGT = (
    'title.grand_master', 'title.despot', 'title.prince', 'title.princess', 'title.duke_gongjue', 'title.duchess', 'title.count_bojue',
    'title.lord_lingzhu', 'title.king', 'title.emperor', 'title.basilissa', 'title.sebastokrator', 'title.regent_shezheng')

# ------------------------------------------------------------------ sources (2026-11-23)
S = dict(
    LS=('enwiki_frankokratia_b15', 'English Wikipedia, "Despotate of Epirus", "Empire of Thessalonica", "Kingdom of Thessalonica", "Principality of Achaea", '
        '"Prince of Achaea", "Duchy of Athens", "Catalan Company", "Navarrese Company", "Duchy of the Archipelago", "County Palatine of Cephalonia and Zakynthos", '
        '"Great Vlachia", "Despotate of the Morea", "Gattilusio", "Lordship of Chios", "Leo Gabalas", "Hospitaller Rhodes", "Hospitaller Malta", "Knights Hospitaller", '
        '"List of grand masters of the Knights Hospitaller" and the rulers\' articles (read through the API in the built-in browser, S269)',
        'https://en.wikipedia.org/wiki/Despotate_of_Epirus',
        'Epirus founded 1205 by Michael I (d. 1214/15); Theodore took Thessalonica 1224 and was crowned emperor; Klokotnitsa 1230; Michael II 1230–1266/68; '
        'Nikephoros I 1267/8 – 1296/98; Thomas I c. 1297–1318; Nicholas Orsini 1318–1323; John Orsini 1323–1335; Nikephoros II 1335–1338 and 1356–1359; '
        'Thomas Preljubović at Ioannina 1367–1384, Esau 1385–1411, Carlo I Tocco 1411–1429, Carlo II 1429–1448, Leonardo III 1448–1479 (Ioannina fell 1430, '
        'Arta 24 March 1449). Thessalonica: Manuel 1230–1237, John 1237–1244, Demetrios 1244–1246 (Nicaean vassals from 1242). Achaea: the princes 1205–1432 '
        'with days (Prince of Achaea). Athens: dukes 1205–1458, the Catalan vicars-general, Venetian control 1395–1402. Archipelago: dukes 1207–1566, '
        'interregna 1494–1500 and 1511–1517, Ottoman suzerainty 1537, Joseph Nasi 1566–1579. Cephalonia: Orsini 1195–1325, Angevins 1325–1357, Tocco 1357–1479. '
        'Hospitallers: Rhodes surrendered 15 August 1310; the masters and grand masters 1310–1798.'),
    BR=('britannica_b15', 'Encyclopaedia Britannica, "despotate of Epirus", "Michael Angelus Ducas Comnenus", "Hospitallers", "Greece: Athens, Thebes, and Corinth", '
        '"John I Doukas" (read through search extracts, S269)',
        'https://www.britannica.com/place/despotate-of-Epirus',
        'Epirus: a Byzantine principality, 1204–1337, founded by Michael Comnenus Ducas with his capital at Arta; Theodore extended it to Thessalonica in 1224 and '
        'claimed the imperial title. Hospitallers: the Order of the Knights of Rhodes (1309–1522), the Sovereign and Military Order of the Knights of Malta (1530–1798). '
        'Athens: in 1311 the Catalan Grand Company established its power over Athens and Thebes; the Florentine Acciajuoli took Athens in 1388 and ruled until the '
        'Ottoman conquest in the 1450s. John I Doukas: about 1267 established himself as an independent ruler at Neopatras with the title sebastokrator.'),
    SE_=('setton_crusades_b15', 'Kenneth M. Setton (ed.), A History of the Crusades, vol. 2, ch. VII (J. Longnon, "The Frankish States in Greece, 1204–1311") and vol. 3, '
         'ch. IX (A. Luttrell, "The Hospitallers at Rhodes, 1421–1523"), University of Wisconsin Digital Collections (read through search extracts, S269)',
         'https://search.library.wisc.edu/digital/A6YRA3XHH2ASDG8R',
         'Longnon: Geoffrey of Villehardouin and William of Champlitte took Patras and Andravida (winter 1204–1205), the Morea submitting except Arcadia (to about '
         'February 1205). Luttrell: Villiers de L\'Isle-Adam met Hadrian VI in August 1523 and treated with Charles V for Malta and Gozo; the act of cession was signed '
         'at Castelfranco on 24 March 1530 and the grand master took up residence at Malta on 26 October 1530.'),
    FHW=('fhw_frankokratia_b15', 'Foundation of the Hellenic World, "Frankokratia" project, "Rule of the Florentines (1388–1456)" (read through search extracts, S269)',
         'https://www.fhw.gr/chronos/projects/fragokratia/en/webpages/ath_flo_gen.html',
         'Nerio I Acciaiuoli became lord of the duchy of Athens and of Neopatras (1388); Venice held Athens after his death; Antonio I ousted the Venetians in 1402 '
         'and ruled 1402–1435, tributary first to Venice and then to the Turks.'),
    GEC=('gec_atenes_b15', 'Gran Enciclopèdia Catalana, "ducat d\'Atenes" (read through search extracts, S269)', 'https://www.enciclopedia.cat/EC-GEC-0005920',
         'Peter III of Catalonia-Aragon accepted the sovereignty of the duchies and united them to the crown (1380); in 1388 the Florentine Nerio Acciaiuoli besieged '
         'and took Athens; the Acciaiuoli ruled the duchy until the Turks occupied it in 1456.'),
    WHE=('whe_frankokratia_b15', 'World History Encyclopedia (M. Goodyear), "Thessaly and the Duchy of Neopatras", "Duchy of Athens", "Despotate of Epirus" (read through '
         'search extracts, S269)', 'https://www.worldhistory.org/Thessaly_and_the_Duchy_of_Neopatras/',
         'Thessaly an independent state from 1267 or 1268, John I Doukas ruling from Neopatras, technically under Byzantine suzerainty; dissolved at John II\'s death '
         '(1318). Athens: the Catalans recognised Frederick III of Sicily; Neopatras 1319–1394 under the duchy; the last Acciaioli dukes ruled at the Ottomans\' pleasure.'),
    COH=('cohen_malta_b15', 'R. Cohen, Knights of Malta, 1523–1798 (London, 1920; Project Gutenberg 12034) (read through search extracts, S269)',
         'https://www.gutenberg.org/ebooks/12034',
         'From their seizure of Rhodes in 1310 the Hospitallers became predominantly seamen; after the departure from Rhodes (1523) and years in Italy they settled '
         'at Malta in 1530 by cession from Charles V.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRC = ';'.join((W, LS, BR))
SRC_H = ';'.join((W, LS, BR, SE_, COH))
SRC_EP = ';'.join((W, LS, BR, WHE))
SRC_AC = ';'.join((W, LS, BR, SE_))
SRC_AT = ';'.join((W, LS, BR, WHE))
SRC_CA = ';'.join((W, LS, BR, GEC, WHE))
SRC_AI = ';'.join((W, LS, BR, FHW, GEC))
SRC_AR = ';'.join((W, LS))
SRC_TO = ';'.join((W, LS))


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
for id_, en, zh, nen, nzh, gen in [
        ('title.sebastokrator', 'Sebastokrator', '至尊者', 'Byzantine court title below despot, borne by the rulers of Thessaly (1268–1318) by imperial grant', '拜占庭宫廷头衔，次于专制君主，色萨利统治者（1268—1318年）经皇帝授予而用之', 'm'),
        ('title.duchess', 'Duchess', '女公爵', 'A woman holding a duchy in her own right', '以本人名义领有公国之女性', 'f'),
        ('title.vicar_general', 'Vicar-General', '总代理', 'The governor of the Catalan duchies of Athens and Neopatras for their absent dukes, the kings and princes of Sicily and Aragon (1312–1388)',
         '加泰罗尼亚雅典与新帕特拉公国之总督，代缺席之公爵即西西里与阿拉贡之国王与亲王治理（1312—1388年）', 'n'),
        ('title.bailli', 'Bailli', '执事', 'The lieutenant governing the Principality of Achaea for an absent prince, and the commanders of the Navarrese Company in that office (1383–1396)',
         '为缺席之亲王治理亚该亚亲王国之代理官，及以此职治理之纳瓦拉佣兵团首领（1383—1396年）', 'n')]:
    d.add_term('titles', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=gen, source=W)
for id_, en, zh, nen, nzh, men, mzh, lat, lon, q in [
        ('place.birgu', 'Birgu', '比尔古', 'Seat of the Hospitaller convent on Malta (1530–1571)', '医院骑士团马耳他修道院所在（1530—1571年）', 'Birgu (Vittoriosa)', '比尔古（维多利奥萨）', '35.88805556', '14.5225', 'Q752346'),
        ('place.arta', 'Arta', '阿尔塔', 'Capital of the Despotate of Epirus (1205–1338) and of the Tocco (1430–1449)', '伊庇鲁斯专制国（1205—1338年）及托科家族（1430—1449年）之首府', 'Arta', '阿尔塔', '39.165', '20.9875', 'Q208573'),
        ('place.ioannina', 'Ioannina', '约阿尼纳', 'Seat of the despots of Ioannina (1367–1430)', '约阿尼纳诸专制君主之驻地（1367—1430年）', 'Ioannina', '约阿尼纳', '39.66361111', '20.85222222', 'Q183199'),
        ('place.thessalonica', 'Thessalonica', '塞萨洛尼基', 'Capital of the Kingdom (1204–1224) and the Empire of Thessalonica (1224–1246)', '塞萨洛尼基王国（1204—1224年）与帝国（1224—1246年）之首都', 'Thessaloniki', '塞萨洛尼基', '40.6403', '22.9356', 'Q17151'),
        ('place.neopatras', 'Neopatras', '新帕特拉', 'Seat of the rulers of Thessaly (1268–1318) and of the Catalan duchy of Neopatras', '色萨利统治者（1268—1318年）及加泰罗尼亚新帕特拉公国之驻地', 'Ypati', '伊帕蒂', '38.86666667', '22.23333333', 'Q1231790'),
        ('place.andravida', 'Andravida', '安德拉维达', 'Seat of the princes of Achaea', '亚该亚亲王之驻地', 'Andravida', '安德拉维达', '37.9', '21.26666667', 'Q493019'),
        ('place.glarentza', 'Glarentza', '格拉伦察', 'Port and mint of the Principality of Achaea', '亚该亚亲王国之港口与铸币所', 'Kyllini', '基利尼', '37.940005', '21.137137', 'Q3676713'),
        ('place.naxos', 'Naxos', '纳克索斯', 'Capital of the Duchy of the Archipelago (1207–1566)', '爱琴群岛公国之首都（1207—1566年）', 'Naxos (Chora)', '纳克索斯（霍拉）', '37.1', '25.36666667', 'Q530644'),
        ('place.mystras', 'Mystras', '米斯特拉斯', 'Capital of the Despotate of the Morea (1349–1460)', '摩里亚专制国之首都（1349—1460年）', 'Mystras', '米斯特拉斯', '37.06666667', '22.38333333', 'Q19053'),
        ('place.cephalonia_castle', 'Castle of Saint George (Cephalonia)', '圣乔治城堡（凯法利尼亚）', 'Seat of the counts palatine of Cephalonia and Zakynthos', '凯法利尼亚与扎金索斯宫廷伯爵之驻地', 'Peratata, Cephalonia', '凯法利尼亚佩拉塔塔', '38.13861111', '20.5525', 'Q12878516')]:
    d.add_term('places', id=id_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country='GRC' if id_ != 'place.birgu' else 'MLT',
               lat=g_(lat), lon=g_(lon), wikidata=q, source=W)
d.set_term('places', 'place.rhodes', lat=g_('36.43333333'), lon=g_('28.21666667'), wikidata='Q188731', source=W,
           note_en='Capital of the synoecised Rhodian state (408/7 BCE), of the Gabalas lords (c. 1204–1248) and of the Hospitallers (1310–1522)',
           note_zh='罗得统合国家之首都（前408/前407年）、加巴拉斯家族领主（约1204—1248年）及医院骑士团（1310—1522年）之驻地',
           reason='coordinates and QID from the enwiki API "Rhodes (city)" (S269)')
d.set_term('places', 'place.valletta', lat=g_('35.89777778'), lon=g_('14.5125'), wikidata='Q23800', source=W, reason='coordinates and QID from the enwiki API (S269)')

# ------------------------------------------------------------------ 1. the Hospitallers (D1 a): P00787 from the conquest of Rhodes (1310), gap 1522–1530
assert [(s['start'], s['end']) for s in d.spans(HOS)] == [('1530', '1798')]
d.set_polity(HOS, source=SRC_H, name_en='State of the Knights Hospitaller', name_zh='医院骑士团国', enwiki='Knights Hospitaller', wikidata='Q187549',
             founder_en='Foulques de Villaret', founder_zh='富尔克·德维拉雷', present_day_codes='MLT;GRC;LBY;TUR',
             note_en='The territorial state of the Order of Saint John (the Knights Hospitaller) at Rhodes and Malta, labelled as the State of the Teutonic Order (P00575); '
             'enwiki has separate articles for Hospitaller Rhodes and Hospitaller Malta, and "Knights Hospitaller" is the article on the order itself.',
             note_zh='圣约翰骑士团（医院骑士团）在罗得岛与马耳他之领土国家，命名同条顿骑士团国（P00575）；英文维基分设“医院骑士团时期的罗得岛”与“医院骑士团时期的马耳他”两条目，“医院骑士团”为修会本身之条目。')
d.add_span(HOS, start=1310, end=1522, start_precision=X, end_precision=X, certainty=C, source=SRC_H,
           note_en=TAG[0] + 'The Hospitallers\' state on Rhodes (D1 a; screening C075): Foulques de Villaret, master since 1305, campaigned from 1306 and the city of Rhodes '
           'surrendered on 15 August 1310 (enwiki; Britannica: the Order of the Knights of Rhodes, 1309–1522). The order held Rhodes, Kos and the Dodecanese, Kastellorizo, '
           'Smyrna (1344/1374–1402) and Bodrum (from 1402) as a sovereign religious order under its elected masters, coined money and made its own wars and treaties (I1). '
           'In Cyprus (1291–1310) it had held no temporal power. Ends when Villiers de L\'Isle-Adam surrendered Rhodes to Suleiman I after the six-month siege '
           '(20 December 1522; the knights left on 1 January 1523).',
           note_zh=TAG[1] + '医院骑士团之罗得岛国家（D1 a；筛选C075）：1305年起任团长之富尔克·德维拉雷自1306年起用兵，罗得城于1310年8月15日投降（英文维基；不列颠百科：罗得骑士团，1309—1522年）。'
           '修会据有罗得岛、科斯岛与多德卡尼斯群岛、卡斯特洛里佐、士麦那（1344/1374—1402年）及博德鲁姆（1402年起），为由选举团长统治之主权宗教修会，自行铸币、作战与订约（I1）。'
           '在塞浦路斯时期（1291—1310年）修会无世俗统治权。1522年12月20日维利耶·德利勒-亚当经六个月围城后向苏莱曼一世交出罗得岛（骑士于1523年1月1日离去）而止。',
           phase=P(1310, 1346, 'The conquest and the convent at Rhodes', '征服与罗得岛修道院',
                   'From the fall of Rhodes (1310): the Templar properties granted to the order (1312), the convent\'s deposition of Villaret and Maurice de Pagnac\'s election (1317–1319), '
                   'Hélion de Villeneuve\'s repayment of the debts, the naval league and the capture of Smyrna (1344), until his death (1346).',
                   '自罗得岛陷落（1310年）起：圣殿骑士团财产转予修会（1312年），修道院废黜维拉雷并选出莫里斯·德帕尼亚克（1317—1319年），埃利翁·德维尔讷夫清偿债务，海上同盟与攻取士麦那（1344年），至其卒（1346年）止。'))
d.set_span(HOS, 2, start_precision=X, end_precision=X, certainty=C, source=SRC_H,
           note_en='After a gap (1522–1530: the order without territory at Candia, Messina, Civitavecchia, Viterbo and Nice), Charles V as king of Sicily granted Malta, Gozo '
           'and Tripoli to the order in fief for the yearly falcon (act of Castelfranco, 24 March 1530); Villiers de L\'Isle-Adam, the grand master who had surrendered '
           'Rhodes, took up residence on Malta on 26 October 1530 (Setton/Luttrell; §3.3: the same order, its constitution and its elected head, eight years; D1 a). '
           'A formal fief of Sicily, de facto a sovereign state with its own fleet, laws and diplomacy (I1; Grand Master Pinto proclaimed its sovereignty in 1753). '
           'Tripoli was lost in 1551. Ends when Napoleon took Malta and Grand Master Hompesch surrendered (12 June 1798).',
           note_zh='经中断（1522—1530年：修会无领土，先后驻坎迪亚、墨西拿、奇维塔韦基亚、维泰博与尼斯）后，查理五世以西西里国王身份将马耳他、戈佐与的黎波里封予修会，岁贡一鹰'
           '（卡斯泰尔弗兰科法令，1530年3月24日）；交出罗得岛之团长维利耶·德利勒-亚当于1530年10月26日驻马耳他（塞顿编/勒特雷尔；§3.3：同一修会、其章程及选举之首领，八年；D1 a）。'
           '名义上为西西里之封地，事实上为拥有自身舰队、法律与外交之主权国家（I1；1753年团长平托宣布其主权）。1551年失的黎波里。1798年6月12日拿破仑取马耳他、团长霍姆佩施投降而止。')
PH = {}
PH[HOS] = d.rephase(HOS, [
    P(1310, 1346, 'The conquest and the convent at Rhodes', '征服与罗得岛修道院',
      'From the fall of Rhodes (1310): the Templar properties granted to the order (1312), the convent\'s deposition of Villaret and Maurice de Pagnac\'s election (1317–1319), '
      'Hélion de Villeneuve\'s repayment of the debts, the naval league and the capture of Smyrna (1344), until his death (1346).',
      '自罗得岛陷落（1310年）起：圣殿骑士团财产转予修会（1312年），修道院废黜维拉雷并选出莫里斯·德帕尼亚克（1317—1319年），埃利翁·德维尔讷夫清偿债务，海上同盟与攻取士麦那（1344年），至其卒（1346年）止。'),
    P(1346, 1421, 'Smyrna, the Schism and Bodrum', '士麦那、教会分裂与博德鲁姆',
      'From Dieudonné de Gozon (1346; Ph3): the defence of Smyrna (held by the order from 1374), the lease of Achaea (1377–1381), Heredia\'s Clementine mastership in the '
      'Western Schism, Nicopolis (1396), Timur\'s capture of Smyrna (1402) and the castle of Bodrum, until Naillac\'s death (1421).',
      '自迪厄多内·德戈宗（1346年；Ph3）起：守卫士麦那（1374年起由修会据有），租领亚该亚（1377—1381年），西方教会分裂中埃雷迪亚之克雷芒派团长职，尼科波利斯（1396年），帖木儿攻取士麦那（1402年）与博德鲁姆城堡，至纳亚克卒（1421年）止。'),
    P(1421, 1522, 'The sieges of Rhodes', '罗得岛诸围城',
      'From Antoni de Fluvià (1421; Ph3): the Mamluk siege (1444), the first grand masters, Pierre d\'Aubusson\'s defence against Mehmed II (1480) and the custody of Prince '
      'Cem, the new bastions, until Suleiman\'s siege and the surrender (1522).',
      '自安东尼·德弗卢维亚（1421年；Ph3）起：马穆鲁克之围（1444年），最初之“大团长”，皮埃尔·德奥比松抵御穆罕默德二世（1480年）并羁押杰姆王子，新建棱堡，至苏莱曼之围与投降（1522年）止。'),
    P(1530, 1565, 'Birgu and the Great Siege', '比尔古与大围攻',
      'From the arrival on Malta (1530; Ph2 c): the convent at Birgu, the loss of Tripoli (1551) and Gozo\'s sack, the forts of Saint Elmo and Saint Michael, until Valette\'s '
      'victory in the Great Siege (1565).',
      '自抵达马耳他（1530年；Ph2 c）起：比尔古之修道院，失的黎波里（1551年）与戈佐遭掠，圣埃尔莫堡与圣米迦勒堡，至瓦莱特于大围攻中获胜（1565年）止。'),
    P(1565, 1697, 'Valletta and the galleys', '瓦莱塔与桨帆舰队',
      'From the Great Siege (1565; Ph3): Valletta founded (1566) and made the seat (1571), Lepanto (1571), Wignacourt\'s towers and aqueduct, the Cottonera lines and the '
      'war of Candia (1645–1669), until Perellós\'s election (1697).',
      '自大围攻（1565年；Ph3）起：建瓦莱塔（1566年）并迁驻（1571年），勒班陀（1571年），维尼亚库尔之塔楼与引水道，科托内拉防线与坎迪亚战争（1645—1669年），至佩雷约斯当选（1697年）止。'),
    P(1697, 1798, 'The baroque Order and its fall', '巴洛克时代之修会及其覆灭',
      'From Ramon Perellós (1697; Ph3): the Consulate of the Sea, Vilhena\'s and Pinto\'s building, the claim of sovereignty (1753), the Rising of the Priests (1775), the loss '
      'of the French revenues (1792), until Napoleon\'s capture of Malta (1798).',
      '自拉蒙·佩雷约斯（1697年；Ph3）起：海事法庭，维列纳与平托之营建，宣布主权（1753年），教士起事（1775年），失去法国收入（1792年），至拿破仑攻取马耳他（1798年）止。')],
    source=SRC_H, reason='re-phased over both spans (D1 a)')

# ------------------------------------------------------------------ 2. adds, in era order (screening C075, C077, C078, C080, C088)
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields=dict(region_id=SE, evidence_tier='A', **fields), spans=spans, phases=phases, ratings={}, source=src, reason_en=why)

KTH = ADD(dict(name_en='Kingdom of Thessalonica', name_zh='塞萨洛尼基王国', present_day_codes='GRC;MKD;BGR', founder_en='Boniface of Montferrat', founder_zh='蒙费拉托的博尼法斯',
               wikidata='Q325461', enwiki='Kingdom of Thessalonica'),
          [SP(1204, 1209, TAG[0] + 'Added (screening C077, D6 a): the kingdom of Boniface of Montferrat, who received Thessalonica after his quarrel with Emperor Baldwin '
              '(summer 1204), did homage to the Latin Empire and conquered Thessaly, Boeotia, Attica and Euboea with his own army, granting the southern lordships (Athens, '
              'Bodonitsa, Salona, Negroponte) as his own vassals (enwiki): a vassal kingdom that made its own wars (I1, V3 by the Rus reading, I5 v1.21). Boniface was killed '
              'by Kaloyan (4 September 1207) and the Lombard regency of Oberto of Biandrate for the infant Demetrius rebelled; Emperor Henry forced its submission (1209), made '
              'his brother Eustace regent and took the southern vassals under his own suzerainty: from then the kingdom was governed by the emperor\'s appointee (I5 V1; X record '
              'for 1209–1224). Nominal end: 1224 (Theodore Komnenos Doukas took Thessalonica).',
              TAG[1] + '新增（筛选C077，D6 a）：蒙费拉托的博尼法斯之王国，其与皇帝鲍德温争执后得塞萨洛尼基（1204年夏），向拉丁帝国称臣，以自身军队征服色萨利、彼奥提亚、阿提卡与优卑亚，'
              '并以南方诸领地（雅典、博多尼察、萨洛纳、内格罗蓬特）封为自身之封臣（英文维基）：自行作战之藩属王国（I1；依罗斯解读之V3，I5 v1.21）。博尼法斯为卡洛扬所杀（1207年9月4日），'
              '比安德拉泰的奥贝托为幼主德米特里乌斯所设之伦巴第摄政叛乱；皇帝亨利迫其屈服（1209年），以其弟厄斯塔斯为摄政，并将南方诸封臣收归己之宗主权：此后王国由皇帝所派者治理'
              '（I5 V1；1209—1224年另行记录）。名义终止：1224年（狄奥多尔·科穆宁·杜卡斯攻取塞萨洛尼基）。', cert=PR, src=SRC)],
          [P(1204, 1209, 'Boniface and the Lombard regency', '博尼法斯与伦巴第摄政',
             'From Boniface\'s entry into Thessalonica (1204): the conquest of Thessaly and central Greece, his death in the Bulgarian war (1207), the regency for Demetrius and '
             'the Lombard rebellion, until Henry\'s submission of the barons (1209).',
             '自博尼法斯进入塞萨洛尼基（1204年）起：征服色萨利与希腊中部，死于保加利亚战争（1207年），为德米特里乌斯所设之摄政与伦巴第叛乱，至亨利迫使诸男爵屈服（1209年）止。',
             short=('the span itself is short (D6 a)', '时段本身短暂（D6 a）'))],
          SRC, 'S269: the Kingdom of Thessalonica (1204–1209), screening C077, D6 a')
GAB = ADD(dict(name_en='Lordship of Rhodes', name_zh='罗得岛领地', present_day_codes='GRC', founder_en='Leo Gabalas', founder_zh='利奥·加巴拉斯',
               note_en='No enwiki article on the lordship (enwiki "Leo Gabalas" is a biography); Cliopatria "Domain of Rhodes".', note_zh='英文维基无该领地条目（“利奥·加巴拉斯”为人物条目）；Cliopatria作“罗得领地”。'),
          [SP(1204, 1248, TAG[0] + 'Added (screening C078, D7 a): the Gabalas lords of Rhodes and nearby islands. Rhodes had slipped out of imperial control at the time of the Fourth '
              'Crusade (1203–1204) under an independent ruler usually identified with Leo Gabalas, first securely attested in 1232/3 (enwiki). Leo, "Caesar", acknowledged some '
              'Nicaean suzerainty but acted independently: John III Vatatzes ravaged the island (1232/3), and in August 1234 Leo made his own treaty of alliance with Venice as '
              '"Lord of Rhodes and the Cyclades"; the brothers coined in their own name (I1, V3). His brother John held Rhodes until the Genoese seized it (1248); after their '
              'expulsion (1250) the island became a Nicaean province.',
              TAG[1] + '新增（筛选C078，D7 a）：加巴拉斯家族之罗得岛及邻近诸岛领主。第四次十字军时（1203—1204年）罗得岛已脱离帝国控制，由一位通常被认作利奥·加巴拉斯之独立统治者据有，'
              '其确切初见于1232/1233年（英文维基）。“恺撒”利奥承认某种尼西亚宗主权，然独立行事：约翰三世·瓦塔泽斯蹂躏该岛（1232/1233年），1234年8月利奥以“罗得岛与基克拉泽斯领主”名义自与威尼斯订立同盟条约；'
              '兄弟二人以己名铸币（I1，V3）。其弟约翰据有罗得岛，至热那亚人夺取之（1248年）；热那亚人被逐（1250年）后该岛成为尼西亚之一省。', sp=CI, ep=X, cert=PR, src=SRC)],
          [P(1204, 1248, 'The Gabalas lords', '加巴拉斯家族领主',
             'From the island\'s break with the empire (c. 1204): Leo Gabalas, the Nicaean expedition (1232/3), the Venetian treaty (1234) and the joint attack on Constantinople '
             '(1235/6), John Gabalas, until the Genoese seizure (1248).',
             '自该岛脱离帝国（约1204年）起：利奥·加巴拉斯，尼西亚远征（1232/1233年），威尼斯条约（1234年）与联合进攻君士坦丁堡（1235/1236年），约翰·加巴拉斯，至热那亚人夺岛（1248年）止。')],
          SRC, 'S269: the Lordship of Rhodes of the Gabalas (c. 1204–1248), screening C078, D7 a')
EP = ADD(dict(name_en='Despotate of Epirus', name_zh='伊庇鲁斯专制国', qualifier_en='Komnenodoukas and Orsini', qualifier_zh='科穆宁·杜卡斯与奥尔西尼',
              present_day_codes='GRC;ALB;MKD;BGR', founder_en='Michael I Komnenos Doukas', founder_zh='米海尔一世·科穆宁·杜卡斯', wikidata='Q187684', enwiki='Despotate of Epirus'),
         [SP(1205, 1338, TAG[0] + 'Added (screening C080): the Epirote state founded in 1205 by Michael Komnenos Doukas, a cousin of the Angeloi, who broke with Boniface and '
             'made Arta his capital (enwiki; Britannica: a Byzantine principality, 1204–1337). "Despotate" is the historians\' name: Michael I and Theodore never bore the title, '
             'Theodore was crowned emperor at Thessalonica (1224–1230, a phase: the "Empire of Thessalonica" of the historians in its first years). After Klokotnitsa (1230) the '
             'Epirote state continued under Michael I\'s son Michael II, who seized Epirus and was soon independent of Thessalonica (D2 a); the Thessalonian rump is a polity of '
             'its own (1230–1246). The division of 1268 left Epirus to the legitimate heir Nikephoros I with the capital and Thessaly to the bastard John I (D4 a: not an equal '
             'partition). Nicholas Orsini, count of Cephalonia, murdered Thomas I and took Arta (1318; an internal takeover by a nephew of the house, Ph2 b). Ends when Anna '
             'Palaiologina surrendered the despotate to Andronikos III (1338; Britannica 1337).',
             TAG[1] + '新增（筛选C080）：1205年由安格洛斯家族之堂亲米海尔·科穆宁·杜卡斯所建之伊庇鲁斯国家，其与博尼法斯决裂并以阿尔塔为都（英文维基；不列颠百科：拜占庭公国，1204—1337年）。'
             '“专制国”为史家之称：米海尔一世与狄奥多尔从未用此头衔，狄奥多尔于塞萨洛尼基加冕称帝（1224—1230年，为一阶段：即史家所称“塞萨洛尼基帝国”之最初数年）。克罗科特尼察之战（1230年）后，'
             '伊庇鲁斯国家由米海尔一世之子米海尔二世延续，其据伊庇鲁斯，旋即独立于塞萨洛尼基（D2 a）；塞萨洛尼基残余另为一政体（1230—1246年）。1268年之分割以伊庇鲁斯及都城予嫡子尼基弗鲁斯一世，'
             '以色萨利予庶子约翰一世（D4 a：非平分）。凯法利尼亚伯爵尼科洛·奥尔西尼杀托马斯一世并取阿尔塔（1318年；家族外甥之内部夺权，Ph2 b）。1338年安娜·帕列奥罗吉娜将专制国交予安德洛尼卡三世而止'
             '（不列颠百科作1337年）。', src=SRC_EP),
          SP(1356, 1359, 'After a gap (1338–1356: Byzantine governors, then the Serbian conquest under Stefan Dušan, 1348), Nikephoros II Orsini, the last despot, returned after '
             'Dušan\'s death and held Epirus and Thessaly (1356; §3.3: the same despot, eighteen years). Ends when he was killed fighting the Albanians at the Achelous (1359); '
             'Simeon Uroš, husband of his sister Thomais, took the land (X record).',
             '经中断（1338—1356年：拜占庭总督，继以斯特凡·杜尚之塞尔维亚征服，1348年）后，末代专制君主尼基弗鲁斯二世·奥尔西尼于杜尚死后返回并据有伊庇鲁斯与色萨利（1356年；§3.3：同一专制君主，十八年）。'
             '1359年其于阿谢洛奥斯河与阿尔巴尼亚人作战阵亡而止；其姊妹托迈斯之夫西美昂·乌罗什取其地（另行记录）。', cert=PR, src=SRC_EP)],
         [P(1205, 1215, 'Michael I', '米海尔一世',
            'From the foundation at Arta (1205): the refugees from Constantinople, the nominal alliances with Henry of Flanders (1209–1210), Larissa, Durazzo and Corfu taken, until '
            'Michael\'s murder (1214/15).', '自于阿尔塔立国（1205年）起：君士坦丁堡难民，与佛兰德的亨利之名义同盟（1209—1210年），取拉里萨、都拉佐与科孚，至米海尔遇害（1214/1215年）止。'),
          P(1215, 1230, 'Theodore and the empire at Thessalonica', '狄奥多尔与塞萨洛尼基帝国',
            'From Theodore\'s accession (1215; Ph3): Peter of Courtenay captured (1217), Thessalonica taken (1224) and the imperial coronation, Adrianople and Thrace, until the '
            'defeat at Klokotnitsa (1230).', '自狄奥多尔即位（1215年；Ph3）起：俘考特尼的彼得（1217年），取塞萨洛尼基（1224年）并加冕称帝，阿德里安堡与色雷斯，至克罗科特尼察之败（1230年）止。'),
          P(1230, 1268, 'Michael II', '米海尔二世',
            'From Michael II\'s seizure of Epirus (1230; Ph3: a loss of territory): the despot title, Corfu (c. 1236), the Nicaean recognition (1248), Pelagonia (1259) and the '
            'recovery of Arta, until his death (1266/68).', '自米海尔二世据伊庇鲁斯（1230年；Ph3：失地）起：专制君主头衔，科孚（约1236年），尼西亚之承认（1248年），佩拉戈尼亚（1259年）与收复阿尔塔，至其卒（1266/1268年）止。'),
          P(1268, 1318, 'Nikephoros I and Thomas I', '尼基弗鲁斯一世与托马斯一世',
            'From the division of 1268 (Ph3: Thessaly lost): Nikephoros I between Charles of Anjou and the restored empire, the Angevin marriage (1294), Anna Palaiologina\'s '
            'regency and revolt (1306), until Thomas I\'s murder (1318).', '自1268年之分割（Ph3：失色萨利）起：尼基弗鲁斯一世周旋于安茹的查理与复兴之帝国之间，与安茹联姻（1294年），安娜·帕列奥罗吉娜之摄政及起事（1306年），至托马斯一世遇害（1318年）止。'),
          P(1318, 1338, 'The Orsini', '奥尔西尼家族',
            'From Nicholas Orsini\'s usurpation (1318; Ph2 b): Ioannina lost to Byzantium, John Orsini between Constantinople and the Angevins, Anna\'s regency for Nikephoros II, '
            'until the surrender to Andronikos III (1338).', '自尼科洛·奥尔西尼篡位（1318年；Ph2 b）起：约阿尼纳失于拜占庭，乔瓦尼·奥尔西尼周旋于君士坦丁堡与安茹家族之间，安娜为尼基弗鲁斯二世摄政，至向安德洛尼卡三世投降（1338年）止。'),
          P(1356, 1359, 'Nikephoros II restored', '尼基弗鲁斯二世复位',
            'From Nikephoros II\'s return (1356; Ph2 c): Epirus and Thessaly recovered from the Serbs, the Albanian revolts, until his death at the Achelous (1359).',
            '自尼基弗鲁斯二世返回（1356年；Ph2 c）起：自塞尔维亚人手中收复伊庇鲁斯与色萨利，阿尔巴尼亚人之叛乱，至其阵亡于阿谢洛奥斯河（1359年）止。')],
         SRC_EP, 'S269: the Despotate of Epirus (1205–1338, 1356–1359), screening C080, D2 a, D4 a')
ACH = ADD(dict(name_en='Principality of Achaea', name_zh='亚该亚亲王国', present_day_codes='GRC', founder_en='William of Champlitte', founder_zh='尚普利特的威廉',
               wikidata='Q332005', enwiki='Principality of Achaea'),
          [SP(1205, 1430, TAG[0] + 'Added (screening C077): the Frankish principality of the Morea, conquered from late 1204 by William of Champlitte and Geoffrey of Villehardouin '
              'for Boniface of Montferrat (Patras, Andravida; the Greeks defeated at Koundouros, 1205; Setton/Longnon). A vassal of Thessalonica, then of the Latin emperors and, '
              'by the Treaty of Viterbo (1267), of the Angevin kings of Naples, it made its own wars and treaties (Pelagonia 1259, Manolada 1316, the wars with the Byzantine '
              'Morea) (I1, V3). The Angevin kings held it themselves 1278–1289 and 1373–1381 (personal unions) and otherwise named its princes; after James of Baux\'s death (1383) '
              'the Navarrese Company governed it, and Pedro Bordo de San Superano was made hereditary prince (1396); Centurione II Zaccaria bought the princely rights (1404). '
              'Ends when Thomas Palaiologos took Chlemoutsi and the last lands by marriage to Centurione\'s heiress (1430). Nominal end: 1432 (Centurione II died; Thomas '
              'inherited the remnant).',
              TAG[1] + '新增（筛选C077）：摩里亚之法兰克亲王国，自1204年末由尚普利特的威廉与维拉杜安的若弗鲁瓦为蒙费拉托的博尼法斯征服（帕特雷、安德拉维达；1205年于昆杜罗斯击败希腊人；塞顿编/隆农）。'
              '先后为塞萨洛尼基、拉丁皇帝之封臣，依维泰博条约（1267年）为那不勒斯安茹诸王之封臣，然自行作战与订约（佩拉戈尼亚1259年、马诺拉达1316年、与拜占庭摩里亚之战）（I1，V3）。'
              '安茹诸王于1278—1289与1373—1381年自领之（共主邦联），其余时期任命亲王；巴奥的雅克卒（1383年）后由纳瓦拉佣兵团治理，圣苏佩拉诺的佩德罗·博尔多受封世袭亲王（1396年）；'
              '琴图廖内二世·扎卡里亚购得亲王权利（1404年）。1430年托马斯·帕列奥罗格斯取克莱穆齐并因娶琴图廖内之女继承人得其余地而止。名义终止：1432年（琴图廖内二世卒；托马斯继承残余之地）。', src=SRC_AC)],
          [P(1205, 1209, 'William of Champlitte', '尚普利特的威廉',
             'From the conquest of the Morea (1205): Koundouros, the castles of the Peloponnese, Champlitte\'s departure for France and death (1209).',
             '自征服摩里亚（1205年）起：昆杜罗斯，伯罗奔尼撒诸城堡，尚普利特返法并卒（1209年）止。', short=('a mandatory boundary (Ph2 b): the Villehardouin took the principality', '强制分界（Ph2 b）：维拉杜安家族取得亲王国')),
           P(1209, 1259, 'The Villehardouin', '维拉杜安家族',
             'From Geoffrey I\'s seizure of power (1209; Ph2 b): the baronies and the parliament, Geoffrey II, William II\'s conquest of Monemvasia (1248), Mystras and Maina, the '
             'War of the Euboeote Succession, until the defeat at Pelagonia (1259).',
             '自若弗鲁瓦一世掌权（1209年；Ph2 b）起：诸男爵领与议会，若弗鲁瓦二世，威廉二世攻取莫奈姆瓦夏（1248年），米斯特拉斯与马伊纳，优卑亚继承战争，至佩拉戈尼亚之败（1259年）止。'),
           P(1259, 1278, 'William II after Pelagonia', '佩拉戈尼亚后之威廉二世',
             'From Pelagonia (1259; Ph3: a loss of territory followed): Mystras, Monemvasia and Maina ceded (1262), the wars with the Byzantine Morea, the Treaty of Viterbo '
             '(1267), until William\'s death (1278).', '自佩拉戈尼亚（1259年；Ph3：继而失地）起：割让米斯特拉斯、莫奈姆瓦夏与马伊纳（1262年），与拜占庭摩里亚之战，维泰博条约（1267年），至威廉卒（1278年）止。'),
           P(1278, 1289, 'Charles I and Charles II of Anjou', '安茹的查理一世与查理二世',
             'From William II\'s death (1278; Ph2 b): the Angevin kings of Naples as princes through their baillis, the Sicilian Vespers (1282), until Charles II gave the '
             'principality to Isabella and Florent (1289).', '自威廉二世卒（1278年；Ph2 b）起：那不勒斯安茹诸王以执事治理为亲王，西西里晚祷（1282年），至查理二世以亲王国授伊莎贝拉与弗洛朗（1289年）止。'),
           P(1289, 1318, 'Isabella, her husbands and the Angevin claimants', '伊莎贝拉、其夫与安茹系诸主张者',
             'From Isabella and Florent of Hainaut (1289; Ph2 b at enwiki\'s dynasty groupings, the S255 practice): Philip of Savoy, Philip of Taranto (1307), Ferdinand of '
             'Majorca\'s war and Manolada (1315–1316), Matilda of Hainaut, until John of Gravina was made prince (1318).',
             '自伊莎贝拉与埃诺的弗洛朗（1289年；Ph2 b依英文维基之王朝分组，S255之做法）起：萨伏依的菲利普，塔兰托的菲利普（1307年），马略卡的费尔南多之战与马诺拉达（1315—1316年），埃诺的玛蒂尔达，至格拉维纳的约翰受封亲王（1318年）止。'),
           P(1318, 1383, 'The Angevin princes and their baillis', '安茹系诸亲王及其执事',
             'From John of Gravina (1318; Ph2 b): absent princes of the house of Taranto, Catherine of Valois\'s court (1338–1341), Joanna I and the Hospitaller lease '
             '(1377–1381), James of Baux and the Navarrese Company, until his death (1383).',
             '自格拉维纳的约翰（1318年；Ph2 b）起：塔兰托家族之缺席诸亲王，瓦卢瓦的卡特琳之宫廷（1338—1341年），乔万娜一世与医院骑士团之租领（1377—1381年），巴奥的雅克与纳瓦拉佣兵团，至其卒（1383年）止。'),
           P(1383, 1396, 'The Navarrese Company', '纳瓦拉佣兵团',
             'From James of Baux\'s death (1383; Ph2 b: the company\'s commanders governed in the name of the kings of Naples): Mahiot de Coquerel and Pedro Bordo de San Superano '
             'as baillis, until Ladislaus made San Superano hereditary prince (1396).',
             '自巴奥的雅克卒（1383年；Ph2 b：佣兵团首领以那不勒斯国王名义治理）起：马约·德科克雷尔与圣苏佩拉诺的佩德罗·博尔多任执事，至拉迪斯劳封圣苏佩拉诺为世袭亲王（1396年）止。'),
           P(1396, 1430, 'San Superano and the Zaccaria', '圣苏佩拉诺与扎卡里亚家族',
             'From Pedro Bordo\'s princely title (1396; Ph2 b): Maria Zaccaria\'s regency, Centurione II Zaccaria (1404), the wars with Carlo Tocco and the Byzantine despots, '
             'until Thomas Palaiologos took the last fortresses (1430).',
             '自佩德罗·博尔多获亲王头衔（1396年；Ph2 b）起：玛丽亚·扎卡里亚之摄政，琴图廖内二世·扎卡里亚（1404年），与卡洛·托科及拜占庭诸专制君主之战，至托马斯·帕列奥罗格斯取最后诸要塞（1430年）止。')],
          SRC_AC, 'S269: the Principality of Achaea (1205–1430), screening C077')
ATH = ADD(dict(name_en='Duchy of Athens', name_zh='雅典公国', present_day_codes='GRC', founder_en='Otto de la Roche', founder_zh='奥托·德拉罗什', wikidata='Q334714', enwiki='Duchy of Athens'),
          [SP(1205, 1311, TAG[0] + 'Added (screening C077, D5 a): the Burgundian lordship of Athens and Thebes, granted by Boniface of Montferrat to Otto de la Roche (1205); '
              'a vassal of Thessalonica, of the Latin emperors (1209) and of Achaea for Argos and Nauplia, it made its own wars (the War of the Euboeote Succession against '
              'William II, 1256–1258) (I1, V3). Guy I was styled duke from 1260; Walter V of Brienne inherited from his cousin Guy II (1308; §3.2). Ends when the Catalan Company '
              'killed Walter and most of the Frankish knights at Halmyros (15 March 1311) and took the duchy (§3.1 R2: an outside force installed a new regime and house; D5 a).',
              TAG[1] + '新增（筛选C077，D5 a）：勃艮第人之雅典与底比斯领地，蒙费拉托的博尼法斯授予奥托·德拉罗什（1205年）；先后为塞萨洛尼基、拉丁皇帝（1209年）之封臣，并因阿尔戈斯与纳夫普利翁为亚该亚之封臣，'
              '然自行作战（1256—1258年对威廉二世之优卑亚继承战争）（I1，V3）。居伊一世自1260年称公爵；布列讷的戈蒂耶五世承其堂亲居伊二世之位（1308年；§3.2）。1311年3月15日加泰罗尼亚佣兵团于哈尔米罗斯'
              '杀戈蒂耶及多数法兰克骑士并取公国而止（§3.1 R2：外来势力建立新政权与新家族；D5 a）。', src=SRC_AT)],
          [P(1205, 1263, 'Otto and Guy I de la Roche', '奥托与居伊一世·德拉罗什',
             'From Boniface\'s grant (1205): Otto\'s lordship of Athens and Thebes, Guy I, the War of the Euboeote Succession (1256–1258) and the ducal title (1260), until his '
             'death (1263).', '自博尼法斯之授予（1205年）起：奥托之雅典与底比斯领地，居伊一世，优卑亚继承战争（1256—1258年）与公爵头衔（1260年），至其卒（1263年）止。'),
           P(1263, 1311, 'The later dukes and Walter of Brienne', '后期诸公爵与布列讷的戈蒂耶',
             'From John I (1263; Ph3): the defeat of the Byzantines at Neopatras, William I and Guy II, the protectorate over Thessaly (1303–1308), Walter of Brienne and the '
             'Catalan Company, until Halmyros (1311).', '自约翰一世（1263年；Ph3）起：于新帕特拉击败拜占庭人，威廉一世与居伊二世，对色萨利之保护（1303—1308年），布列讷的戈蒂耶与加泰罗尼亚佣兵团，至哈尔米罗斯（1311年）止。')],
          SRC_AT, 'S269: the Duchy of Athens of the de la Roche and Brienne (1205–1311), screening C077, D5 a')
ARC = ADD(dict(name_en='Duchy of the Archipelago', name_zh='爱琴群岛公国', present_day_codes='GRC', founder_en='Marco I Sanudo', founder_zh='马尔科一世·萨努多', wikidata='Q777981',
               enwiki='Duchy of the Archipelago'),
          [SP(1207, 1494, TAG[0] + 'Added (screening C075): the Venetian Marco Sanudo, nephew of Doge Enrico Dandolo, took Naxos and the Cyclades with his own ships (1207) and did '
              'homage to Emperor Henry (1210); his house held the duchy as vassals of the Latin emperors, of Achaea (1248) and later of Venice, but made its own wars and '
              'treaties (Marco I\'s attack on Venetian Crete, 1212–1213; the Turkish wars) (I1, V3). The Crispo seized the duchy (1383; an internal takeover by a lord of the duchy '
              'married to a Sanudo, Ph2 b). The span breaks when the Naxiots killed Giovanni III and Venice took over the government (1494).',
              TAG[1] + '新增（筛选C075）：威尼斯人马尔科·萨努多为总督恩里科·丹多洛之外甥，以自有船只取纳克索斯与基克拉泽斯群岛（1207年）并向皇帝亨利称臣（1210年）；其家族先后为拉丁皇帝、亚该亚（1248年）'
              '及后来威尼斯之封臣而据有公国，然自行作战与订约（马尔科一世进攻威尼斯之克里特，1212—1213年；对突厥之战）（I1，V3）。克里斯波家族夺取公国（1383年；娶萨努多家女之公国领主内部夺权，Ph2 b）。'
              '1494年纳克索斯人杀乔瓦尼三世、威尼斯接管政府时中断。', src=SRC_AR),
           SP(1500, 1511, 'After a gap (1494–1500: Venetian governors), Venice restored Giovanni III\'s son Francesco III (1500; §3.3: the same house, six years). The span breaks at '
              'his death (1511), when Venice again governed during Giovanni IV\'s minority.',
              '经中断（1494—1500年：威尼斯总督）后，威尼斯扶立乔瓦尼三世之子弗朗切斯科三世（1500年；§3.3：同一家族，六年）。1511年其卒、威尼斯于乔瓦尼四世幼年再度治理时中断。', cert=PR, src=SRC_AR),
           SP(1517, 1566, 'After a gap (1511–1517: Venetian governors for the minor heir), Giovanni IV Crispo took the government (1517; §3.3). From Barbarossa\'s attack (1537) the '
              'duchy paid tribute to the sultan, who confirmed its dukes (a dependency phase: the house kept its government, the Rus reading). Ends when Selim II deposed Giacomo IV '
              '(1566) and gave the duchy to Joseph Nasi (I5 V1; X record). Nominal end: 1579 (Nasi died and the islands became the sanjak of Naxos).',
              '经中断（1511—1517年：威尼斯总督为幼年继承人治理）后，乔瓦尼四世·克里斯波亲政（1517年；§3.3）。自巴巴罗萨来袭（1537年）起公国向苏丹纳贡，苏丹确认其公爵（依附阶段：家族保有政府，依罗斯解读）。'
              '1566年塞利姆二世废贾科莫四世并以公国授约瑟夫·纳西而止（I5 V1；另行记录）。名义终止：1579年（纳西卒，诸岛成为纳克索斯桑贾克）。', src=SRC_AR)],
          [P(1207, 1262, 'Marco I and Angelo Sanudo', '马尔科一世与安杰洛·萨努多',
             'From the conquest of Naxos (1207): the castle and the fiefs, the war with Venice over Crete, Angelo and the suzerainty of Achaea (1248), until his death (1262).',
             '自征服纳克索斯（1207年）起：城堡与诸封地，为克里特与威尼斯之战，安杰洛与亚该亚之宗主权（1248年），至其卒（1262年）止。'),
           P(1262, 1383, 'The later Sanudo', '后期萨努多家族',
             'From Marco II (1262; Ph3: Byzantine reconquest of most islands followed): Guglielmo I, Niccolò I and Giovanni I, the Turkish raids, Fiorenza and the dalle Carceri, '
             'until the Crispo coup (1383).', '自马尔科二世（1262年；Ph3：拜占庭随即收复多数岛屿）起：古列尔莫一世、尼科洛一世与乔瓦尼一世，突厥人之袭扰，菲奥伦扎与达莱卡尔切里家族，至克里斯波政变（1383年）止。'),
           P(1383, 1494, 'The Crispo dukes', '克里斯波家族诸公爵',
             'From Francesco I Crispo\'s seizure (1383; Ph2 b): the treaties with the Ottomans and Venice, the Turkish wars, until Giovanni III\'s murder (1494).',
             '自弗朗切斯科一世·克里斯波夺位（1383年；Ph2 b）起：与奥斯曼及威尼斯之条约，对突厥之战，至乔瓦尼三世遇害（1494年）止。'),
           P(1500, 1511, 'Francesco III', '弗朗切斯科三世',
             'From Venice\'s restoration of Francesco III (1500; Ph2 c): his reign and madness, until his death (1511).', '自威尼斯扶立弗朗切斯科三世（1500年；Ph2 c）起：其统治与疯病，至其卒（1511年）止。'),
           P(1517, 1537, 'Giovanni IV before Barbarossa', '巴巴罗萨来袭前之乔瓦尼四世',
             'From Giovanni IV\'s government (1517; Ph2 c): until Barbarossa\'s fleet forced the duke to pay tribute (1537).', '自乔瓦尼四世亲政（1517年；Ph2 c）起：至巴巴罗萨舰队迫公爵纳贡（1537年）止。'),
           P(1537, 1566, 'An Ottoman tributary', '奥斯曼纳贡国',
             'From the tribute imposed by Barbarossa (1537; Ph2 d): Giovanni IV and Giacomo IV as tributaries of the sultan, until Giacomo\'s deposition (1566).',
             '自巴巴罗萨强加贡赋（1537年；Ph2 d）起：乔瓦尼四世与贾科莫四世为苏丹之纳贡者，至贾科莫被废（1566年）止。')],
          SRC_AR, 'S269: the Duchy of the Archipelago (1207–1566), screening C075')
THS = ADD(dict(name_en='Empire of Thessalonica', name_zh='塞萨洛尼基帝国', present_day_codes='GRC', founder_en='Manuel Komnenos Doukas', founder_zh='曼努埃尔·科穆宁·杜卡斯',
               wikidata='Q623151', enwiki='Empire of Thessalonica'),
          [SP(1230, 1246, TAG[0] + 'Added (screening C080, D2 a): the Thessalonian rump of Theodore Komnenos Doukas\'s empire after his capture at Klokotnitsa (1230). His brother '
              'Manuel held Thessalonica as a vassal of Ivan Asen II but treated with Nicaea and the pope on his own (I1, V3 by the Rus reading); Epirus broke away under Michael '
              'II (D2 a; D2 b: this would continue the Epirote state). Theodore, released in 1237, deposed Manuel and set up his son John; in 1242 John III Vatatzes forced John '
              'to renounce the imperial title and accept the rank of despot under Nicaea (a dependency phase). Ends when Vatatzes took Thessalonica from Demetrios (December '
              '1246). The historians\' "Empire of Thessalonica" (1224–1246) includes Theodore\'s years 1224–1230, a phase of the Despotate of Epirus here.',
              TAG[1] + '新增（筛选C080，D2 a）：狄奥多尔·科穆宁·杜卡斯于克罗科特尼察被俘（1230年）后其帝国之塞萨洛尼基残余。其弟曼努埃尔以伊凡·亚森二世之藩属据有塞萨洛尼基，然自与尼西亚及教宗交涉'
              '（I1；依罗斯解读之V3）；伊庇鲁斯在米海尔二世下分离（D2 a；依D2 b则本政体延续伊庇鲁斯国家）。1237年获释之狄奥多尔废曼努埃尔，立其子约翰；1242年约翰三世·瓦塔泽斯迫约翰放弃皇帝称号，'
              '受尼西亚所授专制君主之衔（依附阶段）。1246年12月瓦塔泽斯自德米特里奥斯手中取塞萨洛尼基而止。史家所称“塞萨洛尼基帝国”（1224—1246年）含狄奥多尔之1224—1230年，此处为伊庇鲁斯专制国之一阶段。',
              cert=PR, src=SRC_EP)],
          [P(1230, 1242, 'Manuel and John: the imperial title', '曼努埃尔与约翰：皇帝称号',
             'From Klokotnitsa (1230): Manuel as a Bulgarian vassal, Theodore\'s return and John\'s accession (1237), Manuel in Thessaly (1239–1241), until John\'s submission to '
             'Vatatzes (1242).', '自克罗科特尼察（1230年）起：曼努埃尔为保加利亚之藩属，狄奥多尔返回与约翰即位（1237年），曼努埃尔据色萨利（1239—1241年），至约翰臣服瓦塔泽斯（1242年）止。'),
           P(1242, 1246, 'Despots under Nicaea', '尼西亚治下之专制君主',
             'From the submission of 1242 (Ph2 d): John and Demetrios as despots under Nicaean suzerainty, until Vatatzes took the city (1246).',
             '自1242年臣服（Ph2 d）起：约翰与德米特里奥斯为尼西亚宗主权下之专制君主，至瓦塔泽斯取该城（1246年）止。')],
          SRC_EP, 'S269: the Empire of Thessalonica (1230–1246), screening C080, D2 a')
TSY = ADD(dict(name_en='Principality of Thessaly', name_zh='色萨利公国', present_day_codes='GRC', founder_en='John I Doukas', founder_zh='约翰一世·杜卡斯',
               note_en='No enwiki article on the state ("Great Vlachia" is the regional name, "John I Doukas of Thessaly" a biography); "Principality of Thessaly" follows enwiki '
               '"Battle of Neopatras"; Cliopatria "Thessaly".', note_zh='英文维基无该国条目（“大弗拉基亚”为地区名，“色萨利的约翰一世·杜卡斯”为人物条目）；“色萨利公国”依英文维基“新帕特拉之战”；Cliopatria作“色萨利”。'),
          [SP(1268, 1318, TAG[0] + 'Added (screening C078, D4 a): at Michael II\'s death (1266/68) his bastard son John Doukas took the Epirote lands in Thessaly and central Greece '
              'with his seat at Neopatras (enwiki; Britannica: about 1267 an independent ruler with the Byzantine title sebastokrator). He repelled Michael VIII\'s armies (Neopatras, '
              'early 1270s) with Athenian help; his sons and grandson held Thessaly under nominal Byzantine suzerainty (I1, V3). The legitimate heir Nikephoros I kept Epirus with the '
              'capital Arta, so the division was not an equal partition: Epirus continues and Thessaly split from it (D4 a; D4 b: the S170 partition reading). Ends at John II\'s '
              'death (1318), when the Catalans took the south and Byzantium and local magnates the north.',
              TAG[1] + '新增（筛选C078，D4 a）：米海尔二世卒（1266/1268年）时其庶子约翰·杜卡斯取伊庇鲁斯在色萨利与希腊中部之领地，以新帕特拉为驻地（英文维基；不列颠百科：约1267年成为持拜占庭至尊者'
              '头衔之独立统治者）。其得雅典之助击退米海尔八世之军（新帕特拉，1270年代初）；其子与孙在名义上之拜占庭宗主权下据有色萨利（I1，V3）。嫡子尼基弗鲁斯一世保有伊庇鲁斯及都城阿尔塔，故此分割非平分：'
              '伊庇鲁斯延续，色萨利自其分出（D4 a；D4 b：S170之分割解读）。1318年约翰二世卒、加泰罗尼亚人取南部、拜占庭与地方豪强取北部而止。', sp=CI, cert=PR, src=SRC_EP)],
          [P(1268, 1289, 'John I Doukas', '约翰一世·杜卡斯',
             'From the division of Epirus (1268): Neopatras, the sebastokrator title (1272), the Byzantine invasions and the alliance with Athens and Achaea, until his death (1289).',
             '自伊庇鲁斯之分割（1268年）起：新帕特拉，至尊者头衔（1272年），拜占庭之入侵及与雅典、亚该亚之同盟，至其卒（1289年）止。'),
           P(1289, 1318, 'Constantine and John II Doukas', '君士坦丁与约翰二世·杜卡斯',
             'From Constantine and Theodore (1289; Ph3): the regency of Anna Palaiologina, the protectorate of Guy II of Athens (1303–1308), the Catalan Company in Thessaly '
             '(1309–1310), until John II\'s death (1318).', '自君士坦丁与狄奥多尔（1289年；Ph3）起：安娜·帕列奥罗吉娜之摄政，雅典之居伊二世之保护（1303—1308年），加泰罗尼亚佣兵团入色萨利（1309—1310年），至约翰二世卒（1318年）止。')],
          SRC_EP, 'S269: the Principality of Thessaly (1268–1318), screening C078, D4 a')
CAT = ADD(dict(name_en='Duchy of Athens', name_zh='雅典公国', qualifier_en='Catalan', qualifier_zh='加泰罗尼亚', present_day_codes='GRC', founder_en='Catalan Company',
               founder_zh='加泰罗尼亚佣兵团', note_en='enwiki "Catalan Company" (the mercenary company); the Catalan duchy is covered in "Duchy of Athens" (P02189).',
               note_zh='英文维基“加泰罗尼亚佣兵团”（佣兵团本身）；加泰罗尼亚公国见于“雅典公国”条目（P02189）。'),
          [SP(1311, 1390, TAG[0] + 'Added (D5 a): the duchies of Athens and Neopatras of the Catalan Company, which destroyed the Frankish chivalry at Halmyros (15 March 1311), '
              'chose Roger Deslaur as leader and in 1312 recognised Frederick III of Sicily, whose sons and grandsons were dukes, governed by vicars-general under the Customs of '
              'Barcelona and the company\'s own council (Britannica; enwiki). The company was an outside force that killed the duke and the nobility and installed a foreign house '
              '(§3.1 R2): a polity of its own (D5 a; D5 b: a phase of one duchy 1205–1458). Neopatras from 1319. In personal union with Sicily under Frederick III and Maria '
              '(1355–1379) and with the Crown of Aragon under Peter IV and John I (1379–1390; GEC). Ends when Nerio Acciaioli took Neopatras (1390), two years after the Acropolis '
              'of Athens (1388).',
              TAG[1] + '新增（D5 a）：加泰罗尼亚佣兵团之雅典与新帕特拉公国。佣兵团于哈尔米罗斯摧毁法兰克骑士（1311年3月15日），推罗杰·德斯劳尔为首领，1312年承认西西里之腓特烈三世，其子孙为公爵，'
              '依巴塞罗那惯例与佣兵团自身议会由总代理治理（不列颠百科；英文维基）。佣兵团为杀公爵与贵族、建立外国家族之外来势力（§3.1 R2）：另为一政体（D5 a；D5 b：1205—1458年同一公国之一阶段）。'
              '1319年起据新帕特拉。腓特烈三世与玛丽亚时与西西里为共主邦联（1355—1379年），彼得四世与胡安一世时与阿拉贡王冠为共主邦联（1379—1390年；加泰罗尼亚大百科）。'
              '1390年内里奥·阿恰约利取新帕特拉而止，距其取雅典卫城（1388年）两年。', src=SRC_CA)],
          [P(1311, 1355, 'The Company and the Sicilian dukes', '佣兵团与西西里系诸公爵',
             'From Halmyros (1311): Roger Deslaur, Manfred, William II and the vicars-general Estañol and Alfonso Fadrique, Neopatras (1319), the Brienne crusade (1331), the dukes of '
             'Randazzo, until Frederick III of Sicily became duke (1355).', '自哈尔米罗斯（1311年）起：罗杰·德斯劳尔、曼弗雷德、威廉二世及总代理埃斯塔尼奥尔与阿方索·法德里克，新帕特拉（1319年），布列讷十字军（1331年），兰达佐诸公爵，至西西里之腓特烈三世为公爵（1355年）止。'),
           P(1355, 1390, 'Under the kings of Sicily and Aragon', '西西里与阿拉贡诸王治下',
             'From Frederick III of Sicily (1355; Ph3: a personal union): the vicars-general Moncada, Lluria and Fadrique, the Navarrese sack of Thebes (1379), Peter IV and the '
             'Acropolis privilege (1380), until Nerio Acciaioli\'s conquest (1388–1390).', '自西西里之腓特烈三世（1355年；Ph3：共主邦联）起：总代理蒙卡达、卢里亚与法德里克，纳瓦拉人洗劫底比斯（1379年），彼得四世与卫城特许状（1380年），至内里奥·阿恰约利征服（1388—1390年）止。')],
          SRC_CA, 'S269: the Catalan duchy of Athens and Neopatras (1311–1390), D5 a')
CEF = ADD(dict(name_en='County Palatine of Cephalonia and Zakynthos', name_zh='凯法利尼亚与扎金索斯宫廷伯国', present_day_codes='GRC', founder_en='Leonardo I Tocco',
               founder_zh='莱昂纳多一世·托科', wikidata='Q149846', enwiki='County Palatine of Cephalonia and Zakynthos'),
          [SP(1357, 1479, TAG[0] + 'Added (screening C075): the Tocco county palatine of the Ionian islands. Robert of Taranto granted Cephalonia, Zakynthos and Ithaca to his '
              'follower Leonardo I Tocco (1357), who added Leucas and Vonitsa (by c. 1362) and whose son Carlo I conquered Acarnania and Aetolia from the Albanians (1400–1408) and '
              'inherited Ioannina (1411): nominal vassals of the Angevins who made their own wars and treaties (I1, V3). Ioannina was a separate despotate in personal union with '
              'the county (1411–1460; D3 a). Ends when the Ottomans took Cephalonia, Leucas and Ithaca and Leonardo III fled to Italy (1479). Nominal start: 1185 (Margaritus of '
              'Brindisi; the Orsini counts 1195–1325 and the Angevin counts 1325–1357 held the islands as vassals of Sicily, Achaea and Naples, X record).',
              TAG[1] + '新增（筛选C075）：托科家族之伊奥尼亚群岛宫廷伯国。塔兰托的罗贝尔以凯法利尼亚、扎金索斯与伊萨基授其追随者莱昂纳多一世·托科（1357年），其增得莱夫卡斯与沃尼察（约1362年前），'
              '其子卡洛一世自阿尔巴尼亚人手中征服阿卡纳尼亚与埃托利亚（1400—1408年）并继承约阿尼纳（1411年）：名义上为安茹家族之封臣，然自行作战与订约（I1，V3）。约阿尼纳为与伯国共主邦联之另一专制国'
              '（1411—1460年；D3 a）。1479年奥斯曼取凯法利尼亚、莱夫卡斯与伊萨基，莱昂纳多三世逃往意大利而止。名义起始：1185年（布林迪西的马加里图斯；奥尔西尼家族伯爵1195—1325年及安茹家族伯爵1325—1357年'
              '以西西里、亚该亚与那不勒斯封臣身份据有诸岛，另行记录）。', cert=PR, src=SRC_TO)],
          [P(1357, 1376, 'Leonardo I Tocco', '莱昂纳多一世·托科',
             'From Robert of Taranto\'s grant (1357): Ithaca, Leucas and Vonitsa added, until Leonardo\'s death (1376).', '自塔兰托的罗贝尔之授予（1357年）起：增得伊萨基、莱夫卡斯与沃尼察，至莱昂纳多卒（1376年）止。'),
           P(1376, 1429, 'Carlo I Tocco', '卡洛一世·托科',
             'From Carlo I (1376; Ph3: a reign historiography treats as an era): his mother\'s regency, the conquest of Acarnania and Aetolia, Ioannina (1411) and Arta (1416), '
             'the war for Achaea (1421–1426), until his death (1429).', '自卡洛一世（1376年；Ph3：史学视为一时代之统治）起：其母之摄政，征服阿卡纳尼亚与埃托利亚，约阿尼纳（1411年）与阿尔塔（1416年），争夺亚该亚之战（1421—1426年），至其卒（1429年）止。'),
           P(1429, 1479, 'Carlo II and Leonardo III', '卡洛二世与莱昂纳多三世',
             'From Carlo II (1429; Ph3: the mainland lost to the Ottomans in the following years): the islands as the Tocco\'s last refuge, Leonardo III\'s Venetian and Neapolitan '
             'alliances, until the Ottoman conquest (1479).', '自卡洛二世（1429年；Ph3：其后数年大陆领土失于奥斯曼）起：诸岛为托科家族最后之庇护所，莱昂纳多三世与威尼斯及那不勒斯之同盟，至奥斯曼征服（1479年）止。')],
          SRC_TO, 'S269: the Tocco County Palatine of Cephalonia and Zakynthos (1357–1479), screening C075')
IOA = ADD(dict(name_en='Despotate of Epirus', name_zh='伊庇鲁斯专制国', qualifier_en='Ioannina and the Tocco', qualifier_zh='约阿尼纳与托科家族', present_day_codes='GRC;ALB',
               founder_en='Thomas Preljubović', founder_zh='托马斯·普雷柳博维奇',
               note_en='enwiki covers these rulers in "Despotate of Epirus" (P02187, Q187684); no separate article.', note_zh='英文维基于“伊庇鲁斯专制国”（P02187，Q187684）中叙述诸统治者；无单独条目。'),
          [SP(1367, 1460, TAG[0] + 'Added (screening C080, D3 a): the despotate at Ioannina. The citizens of Ioannina asked Simeon Uroš for a ruler and he sent his son-in-law Thomas '
              'Preljubović (1367), who after Simeon\'s death (1370) ruled alone, took the despot title (c. 1382) and fought the Albanians with Ottoman help (I1, V3). His widow '
              'Maria Angelina, granddaughter of John Orsini, married Esau de\' Buondelmonti (1385), and Esau\'s nephew Carlo I Tocco was invited to Ioannina (1411), took Arta (1416) '
              'and was recognised as despot by Manuel II (1415). Thomas came by appointment, not as heir of the Orsini, and eight years after Nikephoros II\'s death: a polity of '
              'its own (§3.3 criterion 1; D3 a; D3 b: a third span of P02187). In personal union with the County Palatine of Cephalonia from 1411. Ioannina surrendered to Sinan '
              'Pasha (1430) and the Tocco ruled Arta as Ottoman vassals until it fell (24 March 1449) and then Angelokastron. Ends when Angelokastron fell (1460). Nominal end: 1479 '
              '(Vonitsa and the islands taken; the Tocco kept the despot title in exile).',
              TAG[1] + '新增（筛选C080，D3 a）：约阿尼纳之专制国。约阿尼纳市民请西美昂·乌罗什派遣统治者，其遣女婿托马斯·普雷柳博维奇（1367年）；西美昂卒（1370年）后托马斯独治，取专制君主头衔（约1382年），'
              '借奥斯曼之助与阿尔巴尼亚人作战（I1，V3）。其遗孀、乔瓦尼·奥尔西尼之孙女玛丽亚·安格丽娜嫁埃绍·德布翁德尔蒙蒂（1385年），埃绍之外甥卡洛一世·托科受邀入约阿尼纳（1411年），取阿尔塔（1416年），'
              '并获曼努埃尔二世承认为专制君主（1415年）。托马斯因任命而来，非奥尔西尼之继承人，且距尼基弗鲁斯二世之死八年：另为一政体（§3.3第一条；D3 a；D3 b：为P02187之第三时段）。1411年起与凯法利尼亚宫廷伯国'
              '为共主邦联。约阿尼纳向锡南帕夏投降（1430年），托科家族以奥斯曼藩属据阿尔塔，至其陷落（1449年3月24日），继据安格洛卡斯特隆。1460年安格洛卡斯特隆陷落而止。名义终止：1479年'
              '（沃尼察与诸岛被取；托科家族流亡中保有专制君主头衔）。', cert=PR, src=SRC_TO)],
          [P(1367, 1384, 'Thomas Preljubović', '托马斯·普雷柳博维奇',
             'From Thomas\'s arrival at Ioannina (1367): the wars with the Albanian clans, the despot title, the Ottoman alliance, until his murder (1384).',
             '自托马斯抵约阿尼纳（1367年）起：与阿尔巴尼亚诸氏族之战，专制君主头衔，与奥斯曼之同盟，至其遇害（1384年）止。'),
           P(1384, 1411, 'Maria Angelina and Esau de\' Buondelmonti', '玛丽亚·安格丽娜与埃绍·德布翁德尔蒙蒂',
             'From Thomas\'s murder (1384; Ph2 b): Maria Angelina\'s rule and her marriage to Esau (1385), the Ottoman alliance, Esau\'s captivity among the Albanians (1399–1400), '
             'until his death (1411).', '自托马斯遇害（1384年；Ph2 b）起：玛丽亚·安格丽娜之统治及其嫁埃绍（1385年），与奥斯曼之同盟，埃绍为阿尔巴尼亚人所俘（1399—1400年），至其卒（1411年）止。'),
           P(1411, 1430, 'Carlo I Tocco at Ioannina and Arta', '卡洛一世·托科于约阿尼纳与阿尔塔',
             'From Carlo I\'s accession at Ioannina (1411; Ph2 b): Kranea (1412), Arta taken (1416) and the despot title, Carlo II and the war of Carlo I\'s sons, until the surrender '
             'of Ioannina (1430).', '自卡洛一世于约阿尼纳即位（1411年；Ph2 b）起：克拉内亚（1412年），取阿尔塔（1416年）与专制君主头衔，卡洛二世及卡洛一世诸子之战，至约阿尼纳投降（1430年）止。'),
           P(1430, 1460, 'The Tocco at Arta, Ottoman vassals', '据阿尔塔之托科家族，奥斯曼藩属',
             'From the surrender of Ioannina (1430; Ph2 d): Carlo II at Arta as an Ottoman vassal, Leonardo III, the fall of Arta (1449), until Angelokastron fell (1460).',
             '自约阿尼纳投降（1430年；Ph2 d）起：卡洛二世以奥斯曼藩属据阿尔塔，莱昂纳多三世，阿尔塔陷落（1449年），至安格洛卡斯特隆陷落（1460年）止。')],
          SRC_TO, 'S269: the Despotate of Epirus at Ioannina (1367–1460), screening C080, D3 a')
ACC = ADD(dict(name_en='Duchy of Athens', name_zh='雅典公国', qualifier_en='Acciaioli', qualifier_zh='阿恰约利家族', present_day_codes='GRC', founder_en='Nerio I Acciaioli',
               founder_zh='内里奥一世·阿恰约利', note_en='enwiki covers the Acciaioli dukes in "Duchy of Athens" (P02189).', note_zh='英文维基于“雅典公国”（P02189）中叙述阿恰约利家族诸公爵。'),
          [SP(1388, 1395, TAG[0] + 'Added (D5 a): the Florentine Nerio Acciaioli, lord of Corinth, took Athens from the Catalans with the Navarrese Company (the city 1385, the '
              'Acropolis on 2 May 1388) and Neopatras (1390): an outside lord conquering the duchy (§3.1 R2; D5 a; D5 b: a phase of one duchy). The span breaks when Venice, to '
              'which Nerio had willed Athens, installed its podestà (1395).',
              TAG[1] + '新增（D5 a）：科林斯领主、佛罗伦萨人内里奥·阿恰约利借纳瓦拉佣兵团自加泰罗尼亚人手中取雅典（城1385年，卫城1388年5月2日）及新帕特拉（1390年）：外来领主征服公国（§3.1 R2；D5 a；'
              'D5 b：同一公国之一阶段）。1395年内里奥遗赠雅典之威尼斯派驻其行政官时中断。', src=SRC_AI),
           SP(1402, 1458, 'After a gap (1395–1402: Venetian podestàs), Nerio\'s son Antonio I ousted the Venetians (1402; FHW; Venice recognised him in 1405; §3.3: the same house, '
              'seven years). Tributary to Venice and then to the Ottomans, and from 1444 to the Byzantine despot of the Morea, the dukes kept their own wars and alliances '
              '(the Rus reading). Ends when the Ottomans took the Acropolis from Francesco II (June 1458; the city in 1456). Nominal end: 1460 (Francesco II, lord of Thebes, '
              'killed on Mehmed II\'s orders).',
              '经中断（1395—1402年：威尼斯行政官）后，内里奥之子安东尼奥一世逐威尼斯人（1402年；希腊世界基金会；1405年威尼斯承认之；§3.3：同一家族，七年）。公爵先后向威尼斯、奥斯曼及自1444年起'
              '向拜占庭摩里亚专制君主纳贡，然保有自身战争与同盟（依罗斯解读）。1458年6月奥斯曼自弗朗切斯科二世手中取卫城（城于1456年）而止。名义终止：1460年（底比斯领主弗朗切斯科二世奉穆罕默德二世之命被杀）。', src=SRC_AI)],
          [P(1388, 1395, 'Nerio I Acciaioli', '内里奥一世·阿恰约利',
             'From the capture of the Acropolis (1388): Neopatras (1390), Nerio\'s captivity by the Navarrese (1389), his will leaving Athens to Venice, until the Venetian podestà '
             '(1395).', '自攻取卫城（1388年）起：新帕特拉（1390年），内里奥为纳瓦拉人所俘（1389年），其遗嘱以雅典赠威尼斯，至威尼斯行政官到任（1395年）止。'),
           P(1402, 1435, 'Antonio I', '安东尼奥一世',
             'From Antonio I\'s capture of Athens (1402; Ph2 c): the peace with Venice (1405), Ottoman tribute, a Greek court at Athens and Thebes, until his death (1435).',
             '自安东尼奥一世攻取雅典（1402年；Ph2 c）起：与威尼斯议和（1405年），向奥斯曼纳贡，雅典与底比斯之希腊式宫廷，至其卒（1435年）止。'),
           P(1435, 1458, 'The last Acciaioli dukes', '阿恰约利家族末代诸公爵',
             'From Nerio II (1435; Ph3): Antonio II\'s usurpation, tribute to Constantine Palaiologos (1444) and to the sultan, Chiara Zorzi\'s regency and Francesco II, until the '
             'Ottoman conquest (1456–1458).', '自内里奥二世（1435年；Ph3）起：安东尼奥二世篡位，向君士坦丁·帕列奥罗格斯（1444年）及苏丹纳贡，基娅拉·佐尔齐之摄政与弗朗切斯科二世，至奥斯曼征服（1456—1458年）止。')],
          SRC_AI, 'S269: the Acciaioli duchy of Athens (1388–1395, 1402–1458), D5 a')
MOR = ADD(dict(name_en='Despotate of the Morea', name_zh='摩里亚专制国', present_day_codes='GRC', founder_en='Thomas Palaiologos', founder_zh='托马斯·帕列奥罗格斯', wikidata='Q604593',
               enwiki='Despotate of the Morea'),
          [SP(1453, 1460, TAG[0] + 'Added (screening C088, D8 a): the Byzantine appanage of the Morea (from 1349; a member of the crown until 1453, S184 R4 a) under the late '
              'emperor\'s brothers Thomas and Demetrios Palaiologos, who after the fall of Constantinople (29 May 1453) ruled it as tributaries of Mehmed II, put down the '
              'Albanian-Greek revolt (1453–1454), fought each other and appealed to the pope and Venice; Thomas rose against the sultan (1459) (I1, V3 by the Rus reading; D8 b: '
              'recorded i5_v3). No emperor was proclaimed, so the Byzantine Empire ends in 1453 (§3.1 R3). Ends when Mehmed II conquered the Morea and Demetrios surrendered Mystras '
              '(29 May 1460).',
              TAG[1] + '新增（筛选C088，D8 a）：拜占庭之摩里亚封地（1349年起；至1453年为帝国之成员，S184 R4 a），由已故皇帝之弟托马斯与德米特里奥斯·帕列奥罗格斯统治；君士坦丁堡陷落（1453年5月29日）后，'
              '二人以穆罕默德二世之纳贡者统治之，平定阿尔巴尼亚—希腊人叛乱（1453—1454年），彼此交战并求援于教宗与威尼斯；托马斯起兵反苏丹（1459年）（I1；依罗斯解读之V3；D8 b：记录为i5_v3）。'
              '未有皇帝被拥立，故拜占庭帝国止于1453年（§3.1 R3）。1460年5月29日穆罕默德二世征服摩里亚、德米特里奥斯交出米斯特拉斯而止。', src=SRC)],
          [P(1453, 1460, 'Thomas and Demetrios after Constantinople', '君士坦丁堡陷落后之托马斯与德米特里奥斯',
             'From the fall of Constantinople (1453): the revolt of 1453–1454, the brothers\' quarrels, Mehmed II\'s campaign of 1458 and Thomas\'s revolt (1459), until the Ottoman '
             'conquest (1460).', '自君士坦丁堡陷落（1453年）起：1453—1454年之叛乱，兄弟之争，穆罕默德二世1458年之征讨与托马斯之起兵（1459年），至奥斯曼征服（1460年）止。',
             short=('the span itself is short (D8 a)', '时段本身短暂（D8 a）'))],
          SRC, 'S269: the Despotate of the Morea (1453–1460), screening C088, D8 a')
assert (KTH, GAB, EP, ACH, ATH, ARC, THS, TSY, CAT, CEF, IOA, ACC, MOR) == tuple(f'P0{2185 + i}' for i in range(13)), (KTH, MOR)
for pid_ in (KTH, GAB, EP, ACH, ATH, ARC, THS, TSY, CAT, CEF, IOA, ACC, MOR):
    PH[pid_] = [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = 0
def chk(rid, pid_, name, **f):
    """Check a legacy row: assert its name, then set the checked fields."""
    global N_SET
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == pid_ and r['name_en'] == name, (rid, r['polity_id'], r['name_en'])
    src = f.pop('src')
    f.setdefault('start_precision', X); f.setdefault('end_precision', X); f.setdefault('is_acting', F); f.setdefault('certainty', C)
    d.set_ruler(rid, source=src, **f); N_SET += 1
def add(pid_, role, title, en, zh, s, e, nen, nzh, src, cert=C, sp=X, ep=X):
    global N_ADD
    d.add_ruler(pid_, source=src, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep,
                is_acting=F, certainty=cert, note_en=nen, note_zh=nzh); N_ADD += 1
def rows(pid_, role, title, table, src, cert=C):
    for t_ in table:
        en, zh, s, e, nen, nzh = t_[:6]
        o = t_[6] if len(t_) > 6 else {}
        add(pid_, o.get('role', role), o.get('title', title), en, zh, s, e, nen, nzh, src, cert=o.get('cert', cert), sp=o.get('sp', X), ep=o.get('ep', X))

# --- the Hospitallers (P00787): the masters at Rhodes added; the 28 legacy grand masters of Malta checked against the enwiki list (Setton/Luttrell for 1530)
assert len(d.rulers(HOS)) == 28, len(d.rulers(HOS))
rows(HOS, MON, GM, [
    ('Foulques de Villaret', '富尔克·德维拉雷', 1310, 1319, 'Master from 1305; led the conquest of Rhodes (1306–1310); deposed by the convent in 1317 (Maurice de Pagnac elected), restored by John XXII and made to resign (1319); died 1327',
     '1305年起为团长；率军征服罗得岛（1306—1310年）；1317年为修道院所废（选出莫里斯·德帕尼亚克），经约翰二十二世复位后被迫辞职（1319年）；1327年卒'),
    ('Hélion de Villeneuve', '埃利翁·德维尔讷夫', 1319, 1346, 'Master 1319–1346; repaid the debts of the conquest and joined the naval league that took Smyrna (1344)', '1319—1346年为团长；清偿征服之债务，并加入攻取士麦那之海上同盟（1344年）'),
    ('Dieudonné de Gozon', '迪厄多内·德戈宗', 1346, 1353, 'Master 1346–1353', '1346—1353年为团长'),
    ('Pierre de Corneillan', '皮埃尔·德科尔内扬', 1353, 1355, 'Master 1353–1355', '1353—1355年为团长'),
    ('Roger de Pins', '罗歇·德潘', 1355, 1365, 'Master 1355–1365', '1355—1365年为团长'),
    ('Raymond Bérenger', '雷蒙·贝朗热', 1365, 1374, 'Master 1365–1374; the order took part in the sack of Alexandria (1365)', '1365—1374年为团长；修会参与洗劫亚历山大港（1365年）'),
    ('Robert de Juilly', '罗贝尔·德瑞伊', 1374, 1376, 'Master 1374–1376; the order took over the defence of Smyrna (1374)', '1374—1376年为团长；修会接管士麦那之防务（1374年）'),
    ('Juan Fernández de Heredia', '胡安·费尔南德斯·德埃雷迪亚', 1376, 1396, 'Appointed by Gregory XI (1376); captured in Epirus (1378); recognised at Rhodes as master of the Avignon obedience, deposed by Urban VI (1382), whose candidate Riccardo Caracciolo (1383–1395) never held Rhodes; died 1396',
     '格列高利十一世任命（1376年）；于伊庇鲁斯被俘（1378年）；在罗得岛被承认为阿维尼翁派之团长，为乌尔班六世所废（1382年），后者所立之里卡尔多·卡拉乔洛（1383—1395年）从未据有罗得岛；1396年卒'),
    ('Philibert de Naillac', '菲利贝尔·德纳亚克', 1396, 1421, 'Master 1396–1421; fought at Nicopolis (1396) and built the castle of Bodrum after Timur took Smyrna (1402)', '1396—1421年为团长；参与尼科波利斯之战（1396年），帖木儿取士麦那（1402年）后建博德鲁姆城堡'),
    ('Antoni de Fluvià', '安东尼·德弗卢维亚', 1421, 1437, 'Master 1421–1437 (Anton Flavian de Ripa in the enwiki list)', '1421—1437年为团长（英文维基列表作安东·弗拉维安·德里帕）'),
    ('Jean de Lastic', '让·德拉斯蒂克', 1437, 1454, 'The first to style himself grand master (grandis magister); repelled the Mamluk siege of Rhodes (1444)', '首位自称大团长者；击退马穆鲁克之罗得岛围城（1444年）'),
    ('Jacques de Milly', '雅克·德米伊', 1454, 1461, 'Grand master 1454–1461', '1454—1461年为大团长'),
    ('Piero Raimondo Zacosta', '皮耶罗·雷蒙多·萨科斯塔', 1461, 1467, 'Grand master 1461–1467', '1461—1467年为大团长'),
    ('Giovanni Battista Orsini', '乔瓦尼·巴蒂斯塔·奥尔西尼', 1467, 1476, 'Grand master 1467–1476', '1467—1476年为大团长'),
    ('Pierre d\'Aubusson', '皮埃尔·德奥比松', 1476, 1503, 'Grand master 1476–1503; defended Rhodes against Mehmed II (1480) and held Prince Cem; a cardinal from 1489', '1476—1503年为大团长；抵御穆罕默德二世保卫罗得岛（1480年）并羁押杰姆王子；1489年起为枢机'),
    ('Emery d\'Amboise', '埃默里·德昂布瓦斯', 1503, 1512, 'Grand master 1503–1512', '1503—1512年为大团长'),
    ('Guy de Blanchefort', '居伊·德布朗什福尔', 1512, 1513, 'Grand master 1512–1513, died on the way to Rhodes', '1512—1513年为大团长，赴罗得岛途中卒'),
    ('Fabrizio del Carretto', '法布里齐奥·德尔卡雷托', 1513, 1521, 'Grand master 1513–1521', '1513—1521年为大团长'),
    ('Philippe Villiers de L\'Isle-Adam', '菲利普·德维利耶·德利尔-亚当', 1521, 1522, 'Elected 1521; surrendered Rhodes to Suleiman I (20 December 1522) and led the order to Malta (row 1530–1534)', '1521年当选；向苏莱曼一世交出罗得岛（1522年12月20日），后率修会迁马耳他（见1530—1534年条）')], SRC_H)
MALTA = [('R015330', 'Philippe Villiers de L\'Isle-Adam', 1530, 1534, 'Took up residence on Malta on 26 October 1530 (Setton/Luttrell); died 21 August 1534', '1530年10月26日驻马耳他（塞顿编/勒特雷尔）；1534年8月21日卒'),
         ('R015331', 'Piero de Ponte', 1534, 1535, '1534–1535', '1534—1535年'), ('R015332', 'Didier de Saint-Jaille', 1535, 1536, '1535–1536, died before reaching Malta', '1535—1536年，未抵马耳他而卒'),
         ('R015333', 'Juan de Homedes', 1536, 1553, 'Tripoli lost and Gozo sacked by the Ottomans (1551)', '奥斯曼人取的黎波里并洗劫戈佐（1551年）'),
         ('R015334', 'Claude de la Sengle', 1553, 1557, '1553–1557; Fort Saint Michael and Senglea', '1553—1557年；圣米迦勒堡与森格莱阿'),
         ('R015335', 'Jean Parisot de Valette', 1557, 1568, 'Commanded the defence in the Great Siege (1565) and founded Valletta (1566)', '于大围攻中主持防御（1565年）并建瓦莱塔（1566年）'),
         ('R015336', 'Pierre de Monte', 1568, 1572, 'The order\'s galleys at Lepanto (1571)', '修会桨帆舰参与勒班陀之战（1571年）'),
         ('R015337', 'Jean de la Cassière', 1572, 1581, 'Seat moved to Valletta (1571 decision); deposed for some months in 1581 by knights who chose Mathurin Romegas, then restored by the pope; died 1581', '驻地迁瓦莱塔（1571年决定）；1581年为另立马蒂兰·罗梅加斯之骑士所废数月，经教宗复位；1581年卒'),
         ('R015338', 'Hugues Loubenx de Verdalle', 1581, 1595, 'A cardinal from 1587', '1587年起为枢机'), ('R015339', 'Martín Garzés', 1595, 1601, '1595–1601', '1595—1601年'),
         ('R015340', 'Alof de Wignacourt', 1601, 1622, 'Made a prince of the Empire (1607); towers and aqueduct', '受封帝国诸侯（1607年）；塔楼与引水道'),
         ('R015341', 'Luís Mendes de Vasconcellos', 1622, 1623, '1622–1623', '1622—1623年'), ('R015342', 'Antoine de Paule', 1623, 1636, '1623–1636', '1623—1636年'),
         ('R015343', 'Giovanni Paolo Lascaris', 1636, 1657, 'The order\'s Caribbean colonies (1651–1665)', '修会之加勒比殖民地（1651—1665年）'),
         ('R015344', 'Martin de Redin', 1657, 1660, '1657–1660', '1657—1660年'), ('R015345', 'Annet de Clermont-Gessant', 1660, 1660, 'Died on 2 June 1660, under four months after his election', '1660年6月2日卒，当选不足四个月'),
         ('R015346', 'Rafael Cotoner', 1660, 1663, '1660–1663', '1660—1663年'), ('R015347', 'Nicolás Cotoner', 1663, 1680, 'The Cottonera lines; the siege of Candia', '科托内拉防线；坎迪亚之围'),
         ('R015348', 'Gregorio Carafa', 1680, 1690, '1680–1690', '1680—1690年'), ('R015349', 'Adrien de Wignacourt', 1690, 1697, '1690–1697', '1690—1697年'),
         ('R015350', 'Ramon Perellós', 1697, 1720, 'The Consulate of the Sea; relations with Russia', '海事法庭；与俄国之关系'), ('R015351', 'Marc\'Antonio Zondadari', 1720, 1722, '1720–1722', '1720—1722年'),
         ('R015352', 'António Manoel de Vilhena', 1722, 1736, 'Fort Manoel, the Manoel Theatre (1731)', '马诺埃尔堡，马诺埃尔剧院（1731年）'), ('R015353', 'Ramón Despuig', 1736, 1741, '1736–1741', '1736—1741年'),
         ('R015354', 'Manuel Pinto da Fonseca', 1741, 1773, 'Proclaimed the order\'s sovereignty over Malta (1753); expelled the Jesuits', '宣布修会对马耳他之主权（1753年）；驱逐耶稣会'),
         ('R015355', 'Francisco Ximénez de Tejada', 1773, 1775, 'The Rising of the Priests (1775)', '教士起事（1775年）'), ('R015356', 'Emmanuel de Rohan-Polduc', 1775, 1797, 'The Code de Rohan (1784); the Anglo-Bavarian langue', '罗昂法典（1784年）；英国-巴伐利亚语区'),
         ('R015357', 'Ferdinand von Hompesch zu Bolheim', 1797, 1798, 'Surrendered Malta to Napoleon (12 June 1798); abdicated 6 July 1799', '向拿破仑交出马耳他（1798年6月12日）；1799年7月6日退位')]
for rid, name, s, e, nen, nzh in MALTA:
    chk(rid, HOS, name, start=str(s), end=str(e), src=SRC_H, note_en=nen + ' (enwiki list of grand masters)', note_zh=nzh + '（英文维基大团长列表）')

# --- the Kingdom of Thessalonica (added, D6 a)
rows(KTH, MON, KNG, [
    ('Boniface of Montferrat', '蒙费拉托的博尼法斯', 1204, 1207, 'King of Thessalonica from the summer of 1204; killed by Kaloyan\'s Bulgarians on 4 September 1207', '1204年夏起为塞萨洛尼基国王；1207年9月4日为卡洛扬之保加利亚人所杀', dict(sp=CI)),
    ('Demetrius of Montferrat', '蒙费拉托的德米特里乌斯', 1207, 1209, 'Infant son of Boniface, king 1207–1224; from 1209 under Emperor Henry\'s brother Eustace as regent (X record); left for Italy (1222), died 1230', '博尼法斯之幼子，1207—1224年为国王；1209年起由皇帝亨利之弟厄斯塔斯摄政（另行记录）；1222年赴意大利，1230年卒'),
    ('Oberto II of Biandrate', '比安德拉泰的奥贝托二世', 1207, 1209, 'Count, regent for Demetrius with the queen mother Margaret of Hungary; led the Lombard barons\' rebellion against Henry until his submission (1209)', '伯爵，与太后匈牙利的玛格丽特共为德米特里乌斯摄政；率伦巴第诸男爵反亨利，至其屈服（1209年）', dict(role=REG, title=REGT, cert=PR))], SRC, cert=PR)
# --- the Lordship of Rhodes (added, D7 a)
rows(GAB, MON, LRD, [
    ('Leo Gabalas', '利奥·加巴拉斯', 1204, 1240, '"Caesar" and "Lord of Rhodes and the Cyclades"; probably the ruler who held Rhodes from about 1204, first securely attested 1232/3, treaty with Venice August 1234; dead by 1248, probably in the early 1240s',
     '“恺撒”与“罗得岛与基克拉泽斯领主”；或即自约1204年据有罗得岛者，确切初见于1232/1233年，1234年8月与威尼斯订约；1248年前已卒，或在1240年代初', dict(sp=CI, ep=CI, cert=DI)),
    ('John Gabalas', '约翰·加巴拉斯', 1240, 1248, 'Brother of Leo, "Master of Rhodes"; called on Nicaea against the Genoese, who seized the island (1248)', '利奥之弟，“罗得岛之主”；求援于尼西亚以抗热那亚人，后者夺岛（1248年）', dict(sp=CI, cert=PR))], SRC, cert=PR)
# --- the Despotate of Epirus (added)
rows(EP, MON, DES, [
    ('Michael I Komnenos Doukas', '米海尔一世·科穆宁·杜卡斯', 1205, 1215, 'Founder, c. 1205 until his murder in 1214/15; never bore the despot title', '开国者，约1205年至1214/1215年遇害；从未用专制君主头衔', dict(sp=CI, ep=CI)),
    ('Theodore Komnenos Doukas', '狄奥多尔·科穆宁·杜卡斯', 1215, 1230, 'Half-brother of Michael I; took Thessalonica (1224) and was crowned emperor; captured and blinded at Klokotnitsa (1230); power behind his sons at Thessalonica 1237–1241', '米海尔一世之异母弟；取塞萨洛尼基（1224年）并加冕称帝；于克罗科特尼察被俘并遭刺瞎（1230年）；1237—1241年为其子在塞萨洛尼基之幕后掌权者', dict(title=EMP)),
    ('Michael II Komnenos Doukas', '米海尔二世·科穆宁·杜卡斯', 1230, 1268, 'Son of Michael I; seized Epirus after Klokotnitsa (1230); despot by Manuel\'s grant and again by Vatatzes (1248); died 1266/68', '米海尔一世之子；克罗科特尼察后据伊庇鲁斯（1230年）；经曼努埃尔所授、又经瓦塔泽斯所授（1248年）为专制君主；1266/1268年卒', dict(ep=CI)),
    ('Nikephoros I Komnenos Doukas', '尼基弗鲁斯一世·科穆宁·杜卡斯', 1268, 1297, 'Eldest legitimate son of Michael II; ruler of Epirus from 1267/8 to his death in 1296/98', '米海尔二世之嫡长子；1267/1268年起统治伊庇鲁斯，至1296/1298年卒', dict(sp=CI, ep=CI)),
    ('Thomas I Komnenos Doukas', '托马斯一世·科穆宁·杜卡斯', 1297, 1318, 'Son of Nikephoros I; despot from 1290; murdered by his nephew Nicholas Orsini (1318)', '尼基弗鲁斯一世之子；1290年起为专制君主；为其外甥尼科洛·奥尔西尼所杀（1318年）', dict(sp=CI)),
    ('Anna Palaiologina Kantakouzene', '安娜·帕列奥罗吉娜·坎塔库泽内', 1297, 1306, 'Widow of Nikephoros I, regent for Thomas I; led the revolt against Philip of Taranto (1306)', '尼基弗鲁斯一世之遗孀，为托马斯一世摄政；领导反塔兰托的菲利普之起事（1306年）', dict(role=REG, title=REGT, sp=CI, ep=CI, cert=PR)),
    ('Nicholas Orsini', '尼科洛·奥尔西尼', 1318, 1323, 'Count palatine of Cephalonia (1317); murdered his uncle Thomas I and ruled southern Epirus from Arta; killed by his brother John (1323)', '凯法利尼亚宫廷伯爵（1317年）；杀其舅托马斯一世，以阿尔塔统治伊庇鲁斯南部；为其弟乔瓦尼所杀（1323年）'),
    ('John Orsini', '乔瓦尼·奥尔西尼', 1323, 1335, 'John II Orsini (Doukas), despot 1323–1335; poisoned, allegedly by his wife Anna Palaiologina', '乔瓦尼二世·奥尔西尼（杜卡斯），1323—1335年为专制君主；被毒杀，传为其妻安娜·帕列奥罗吉娜所为'),
    ('Nikephoros II Orsini', '尼基弗鲁斯二世·奥尔西尼', 1335, 1338, 'Succeeded as a child (1335); his mother surrendered Epirus to Andronikos III (1338); fled to Taranto, returned in the revolt of 1339–1340', '幼年继位（1335年）；其母将伊庇鲁斯交予安德洛尼卡三世（1338年）；逃往塔兰托，于1339—1340年起事中返回'),
    ('Anna Palaiologina', '安娜·帕列奥罗吉娜', 1335, 1338, 'Widow of John Orsini, regent for Nikephoros II', '乔瓦尼·奥尔西尼之遗孀，为尼基弗鲁斯二世摄政', dict(role=REG, title=REGT, cert=PR)),
    ('Nikephoros II Orsini', '尼基弗鲁斯二世·奥尔西尼', 1356, 1359, 'Second rule after Stefan Dušan\'s death, over Epirus and Thessaly; killed fighting the Albanians at the Achelous (1359)', '斯特凡·杜尚死后再度统治伊庇鲁斯与色萨利；于阿谢洛奥斯河与阿尔巴尼亚人作战阵亡（1359年）', dict(cert=PR))], SRC_EP)
# --- the Principality of Achaea (added; the enwiki list "Prince of Achaea", with days)
rows(ACH, MON, PRN, [
    ('William of Champlitte', '尚普利特的威廉', 1205, 1209, 'Prince 1205–1209; left for France and died on the way (1209)', '1205—1209年为亲王；返法途中卒（1209年）'),
    ('Geoffrey I of Villehardouin', '维拉杜安的若弗鲁瓦一世', 1209, 1229, 'Bailli under William; proclaimed prince after Robert of Champlitte\'s claim lapsed (1209/10); died c. 1229', '威廉之执事；尚普利特的罗贝尔之主张失效后被拥为亲王（1209/1210年）；约1229年卒', dict(ep=CI)),
    ('Geoffrey II of Villehardouin', '维拉杜安的若弗鲁瓦二世', 1229, 1246, 'Son of Geoffrey I', '若弗鲁瓦一世之子', dict(sp=CI)),
    ('William II of Villehardouin', '维拉杜安的威廉二世', 1246, 1278, 'Son of Geoffrey I; captured at Pelagonia (1259) and ransomed with Mystras, Monemvasia and Maina (1262); died 1 May 1278', '若弗鲁瓦一世之子；于佩拉戈尼亚被俘（1259年），以米斯特拉斯、莫奈姆瓦夏与马伊纳赎身（1262年）；1278年5月1日卒'),
    ('Charles I of Anjou', '安茹的查理一世', 1278, 1285, 'King of Sicily and Naples, prince by the Treaty of Viterbo (1 May 1278 – 7 January 1285), through baillis', '西西里与那不勒斯国王，依维泰博条约为亲王（1278年5月1日—1285年1月7日），以执事治理', dict(title=KNG)),
    ('Charles II of Naples', '那不勒斯的查理二世', 1285, 1289, 'King of Naples, prince 7 January 1285 – 16 September 1289, when he granted Achaea to Isabella and Florent', '那不勒斯国王，1285年1月7日—1289年9月16日为亲王，是年以亚该亚授伊莎贝拉与弗洛朗', dict(title=KNG)),
    ('Isabella of Villehardouin', '维拉杜安的伊莎贝拉', 1289, 1307, 'Daughter of William II, princess from 16 September 1289 with her husbands; deprived by Charles II (1307)', '威廉二世之女，1289年9月16日起与其夫共为女亲王；为查理二世所褫夺（1307年）', dict(title=PRS)),
    ('Florent of Hainaut', '埃诺的弗洛朗', 1289, 1297, 'Prince jure uxoris, 16 September 1289 – 23 January 1297', '依妻之权为亲王，1289年9月16日—1297年1月23日'),
    ('Philip of Savoy', '萨伏依的菲利普', 1301, 1307, 'Prince jure uxoris after marrying Isabella (February 1301; enwiki gives 1300); deprived by Charles II (1307)', '娶伊莎贝拉（1301年2月；英文维基作1300年）后依妻之权为亲王；为查理二世所褫夺（1307年）'),
    ('Philip I of Taranto', '塔兰托的菲利普一世', 1307, 1313, 'Son of Charles II, invested by his father (1307 – July 1313)', '查理二世之子，由其父授封（1307年—1313年7月）'),
    ('Matilda of Hainaut', '埃诺的玛蒂尔达', 1313, 1318, 'Daughter of Isabella, granted Achaea (1313), in control from 5 July 1316; deprived by Robert of Naples (1318)', '伊莎贝拉之女，受授亚该亚（1313年），1316年7月5日起掌权；为那不勒斯的罗贝尔所褫夺（1318年）', dict(title=PRS)),
    ('Louis of Burgundy', '勃艮第的路易', 1313, 1316, 'Prince jure uxoris; defeated Ferdinand of Majorca at Manolada (5 July 1316) and died on 2 August 1316', '依妻之权为亲王；于马诺拉达击败马略卡的费尔南多（1316年7月5日），1316年8月2日卒'),
    ('Ferdinand of Majorca', '马略卡的费尔南多', 1315, 1316, 'Claimed Achaea for his son by Isabella of Sabran, granddaughter of William II; held the principality with mercenaries from June/July 1315 until killed at Manolada (5 July 1316)', '为其与威廉二世外孙女萨布朗的伊莎贝拉所生之子主张亚该亚；1315年6/7月起以佣兵据有亲王国，至马诺拉达阵亡（1316年7月5日）', dict(role=RIV)),
    ('John of Gravina', '格拉维纳的约翰', 1318, 1333, 'Brother of Robert of Naples, prince March 1318 – 1333; in Greece only 1324–1326', '那不勒斯的罗贝尔之弟，1318年3月—1333年为亲王；仅1324—1326年在希腊'),
    ('Catherine of Valois', '瓦卢瓦的卡特琳', 1333, 1346, 'Titular Latin empress; exchanged Epirus and Albania for Achaea with her son Robert (1333); held court in the Morea 1338–1341; died October 1346', '名义上之拉丁女皇；与其子罗贝尔以伊庇鲁斯与阿尔巴尼亚换得亚该亚（1333年）；1338—1341年于摩里亚设宫廷；1346年10月卒', dict(title=PRS)),
    ('Robert of Taranto', '塔兰托的罗贝尔', 1333, 1364, 'Son of Catherine; sole prince after 1346 until his death (10 September 1364)', '卡特琳之子；1346年后独为亲王，至其卒（1364年9月10日）'),
    ('Marie of Bourbon', '波旁的玛丽', 1364, 1370, 'Robert\'s widow; claimed Achaea for her son Hugh of Lusignan against Philip of Taranto until she sold her rights (1370)', '罗贝尔之遗孀；为其子吕西尼昂的于格与塔兰托的菲利普争亚该亚，至出售其权利（1370年）', dict(role=RIV, title=PRS, cert=PR)),
    ('Philip II of Taranto', '塔兰托的菲利普二世', 1364, 1373, 'Brother and heir of Robert (10 September 1364 – 25 November 1373); never visited Greece', '罗贝尔之弟与继承人（1364年9月10日—1373年11月25日）；从未到希腊'),
    ('Joanna I of Naples', '那不勒斯的乔万娜一世', 1373, 1381, 'Queen of Naples, proclaimed princess by the barons (1373); leased Achaea to the Hospitallers (1377–1381); James of Baux took the principality (1381); strangled 1382', '那不勒斯女王，经诸男爵拥立为女亲王（1373年）；以亚该亚租予医院骑士团（1377—1381年）；巴奥的雅克取亲王国（1381年）；1382年被缢杀', dict(title='title.queen')),
    ('Juan Fernández de Heredia', '胡安·费尔南德斯·德埃雷迪亚', 1377, 1381, 'Grand master of the Hospitallers, who held Achaea under Joanna\'s lease (1377–1381)', '医院骑士团团长，依乔万娜之租约据有亚该亚（1377—1381年）', dict(role=EFF, title=GM, cert=PR)),
    ('James of Baux', '巴奥的雅克', 1381, 1383, 'Nephew of Philip II, titular Latin emperor; invaded with the Navarrese Company (1380); died 17 July 1383', '菲利普二世之甥，名义上之拉丁皇帝；借纳瓦拉佣兵团入侵（1380年）；1383年7月17日卒'),
    ('Charles III of Naples', '那不勒斯的查理三世', 1383, 1386, 'King of Naples, recognised by the Navarrese Company as prince (17 July 1383 – 24 February 1386); nominal', '那不勒斯国王，为纳瓦拉佣兵团承认为亲王（1383年7月17日—1386年2月24日）；名义上', dict(title=KNG, cert=PR)),
    ('Ladislaus of Naples', '那不勒斯的拉迪斯劳', 1386, 1396, 'King of Naples, nominal prince (1386–1396); made Pedro Bordo de San Superano hereditary prince (1396)', '那不勒斯国王，名义上之亲王（1386—1396年）；封圣苏佩拉诺的佩德罗·博尔多为世袭亲王（1396年）', dict(title=KNG, cert=PR)),
    ('Mahiot de Coquerel', '马约·德科克雷尔', 1383, 1386, 'Commander of the Navarrese Company, bailli and ruler in fact (1383–1386)', '纳瓦拉佣兵团首领，执事与实际统治者（1383—1386年）', dict(role=EFF, title='title.bailli', cert=PR)),
    ('Pedro Bordo de San Superano', '圣苏佩拉诺的佩德罗·博尔多', 1386, 1396, 'Commander of the Navarrese Company, bailli and ruler in fact (1386–1396)', '纳瓦拉佣兵团首领，执事与实际统治者（1386—1396年）', dict(role=EFF, title='title.bailli', cert=PR)),
    ('Pedro Bordo de San Superano', '圣苏佩拉诺的佩德罗·博尔多', 1396, 1402, 'Hereditary prince by Ladislaus\'s grant (1396); died 1402', '经拉迪斯劳授封为世袭亲王（1396年）；1402年卒'),
    ('Maria II Zaccaria', '玛丽亚二世·扎卡里亚', 1402, 1404, 'Widow of Pedro Bordo, princess and regent for their infant son (1402–1404)', '佩德罗·博尔多之遗孀，为其幼子之女亲王与摄政（1402—1404年）', dict(title=PRS, cert=PR)),
    ('Centurione II Zaccaria', '琴图廖内二世·扎卡里亚', 1404, 1430, 'Nephew of Maria, bought the princely rights from Ladislaus (1404); lost his last fortresses to Thomas Palaiologos, who married his daughter (1430); died 1432', '玛丽亚之侄，向拉迪斯劳购得亲王权利（1404年）；最后诸要塞失于娶其女之托马斯·帕列奥罗格斯（1430年）；1432年卒')], SRC_AC)
# --- Athens of the de la Roche and Brienne (added, D5 a)
rows(ATH, MON, DUK, [
    ('Otto de la Roche', '奥托·德拉罗什', 1205, 1225, 'Lord (megaskyr) of Athens and Thebes by Boniface\'s grant (1205); returned to Burgundy (c. 1225)', '经博尼法斯授予为雅典与底比斯领主（大领主）（1205年）；约1225年返勃艮第', dict(title=LRD, ep=CI)),
    ('Guy I de la Roche', '居伊一世·德拉罗什', 1225, 1263, 'Nephew of Otto; lord, styled duke from 1260; died 1263', '奥托之侄；领主，1260年起称公爵；1263年卒', dict(sp=CI)),
    ('John I de la Roche', '约翰一世·德拉罗什', 1263, 1280, 'Duke 1263–1280; defeated the Byzantines at Neopatras', '1263—1280年为公爵；于新帕特拉击败拜占庭人'),
    ('William I de la Roche', '威廉一世·德拉罗什', 1280, 1287, 'Duke 1280–1287; also bailli of Achaea', '1280—1287年为公爵；兼亚该亚执事'),
    ('Guy II de la Roche', '居伊二世·德拉罗什', 1287, 1308, 'Duke 1287–1308, a minor under his mother Helena Angelina Komnene to 1294; guardian of John II of Thessaly (1303)', '1287—1308年为公爵，至1294年由其母海伦娜·安格丽娜·科穆宁娜辅佐；为色萨利之约翰二世之监护人（1303年）'),
    ('Helena Angelina Komnene', '海伦娜·安格丽娜·科穆宁娜', 1287, 1294, 'Daughter of John I Doukas of Thessaly, regent for her son Guy II', '色萨利之约翰一世·杜卡斯之女，为其子居伊二世摄政', dict(role=REG, title=REGT, cert=PR)),
    ('Walter V of Brienne', '布列讷的戈蒂耶五世', 1308, 1311, 'Cousin and heir of Guy II, chosen by the Athenian parliament (1308); hired the Catalan Company and was killed by it at Halmyros (15 March 1311)', '居伊二世之堂亲与继承人，由雅典议会推举（1308年）；雇用加泰罗尼亚佣兵团，于哈尔米罗斯为其所杀（1311年3月15日）')], SRC_AT)
# --- the Duchy of the Archipelago (added; enwiki list of dukes)
rows(ARC, MON, DUK, [
    ('Marco I Sanudo', '马尔科一世·萨努多', 1207, 1227, '1207–1227', '1207—1227年'), ('Angelo Sanudo', '安杰洛·萨努多', 1227, 1262, '1227–1262', '1227—1262年'),
    ('Marco II Sanudo', '马尔科二世·萨努多', 1262, 1303, '1262–1303; lost most islands to the Byzantines', '1262—1303年；多数岛屿失于拜占庭'), ('Guglielmo I Sanudo', '古列尔莫一世·萨努多', 1303, 1323, '1303–1323', '1303—1323年'),
    ('Niccolò I Sanudo', '尼科洛一世·萨努多', 1323, 1341, '1323–1341', '1323—1341年'), ('Giovanni I Sanudo', '乔瓦尼一世·萨努多', 1341, 1362, '1341–1362', '1341—1362年'),
    ('Fiorenza Sanudo', '菲奥伦扎·萨努多', 1362, 1371, 'Duchess 1362–1371, with her second husband Niccolò Sanudo from 1364', '1362—1371年为女公爵，1364年起与其第二任丈夫尼科洛·萨努多共治', dict(title=DCS)),
    ('Niccolò II Sanudo', '尼科洛二世·萨努多', 1364, 1371, '"Spezzabanda", duke jure uxoris 1364–1371', '“破阵者”，1364—1371年依妻之权为公爵'),
    ('Niccolò III dalle Carceri', '尼科洛三世·达莱卡尔切里', 1371, 1383, 'Son of Fiorenza by her first marriage; murdered by Francesco Crispo (1383)', '菲奥伦扎前婚之子；为弗朗切斯科·克里斯波所杀（1383年）'),
    ('Francesco I Crispo', '弗朗切斯科一世·克里斯波', 1383, 1397, 'Lord of Milos, married to a Sanudo; seized the duchy (1383)', '米洛斯领主，娶萨努多家女；夺取公国（1383年）'), ('Giacomo I Crispo', '贾科莫一世·克里斯波', 1397, 1418, '1397–1418', '1397—1418年'),
    ('Giovanni II Crispo', '乔瓦尼二世·克里斯波', 1418, 1433, '1418–1433', '1418—1433年'), ('Giacomo II Crispo', '贾科莫二世·克里斯波', 1433, 1447, '1433–1447', '1433—1447年'),
    ('Gian Giacomo Crispo', '詹贾科莫·克里斯波', 1447, 1453, '1447–1453, a minor', '1447—1453年，幼主'), ('Guglielmo II Crispo', '古列尔莫二世·克里斯波', 1453, 1463, '1453–1463', '1453—1463年'),
    ('Francesco II Crispo', '弗朗切斯科二世·克里斯波', 1463, 1463, '1463, a few months', '1463年，数月'), ('Giacomo III Crispo', '贾科莫三世·克里斯波', 1463, 1480, '1463–1480', '1463—1480年'),
    ('Giovanni III Crispo', '乔瓦尼三世·克里斯波', 1480, 1494, '1480–1494; killed by the Naxiots (1494)', '1480—1494年；为纳克索斯人所杀（1494年）'), ('Francesco III Crispo', '弗朗切斯科三世·克里斯波', 1500, 1511, 'Restored by Venice (1500); went mad and died 1511', '由威尼斯扶立（1500年）；发狂，1511年卒'),
    ('Giovanni IV Crispo', '乔瓦尼四世·克里斯波', 1517, 1564, 'Ruled from 1517 after a Venetian regency; tributary to the sultan from 1537', '威尼斯摄政后自1517年亲政；1537年起向苏丹纳贡'),
    ('Giacomo IV Crispo', '贾科莫四世·克里斯波', 1564, 1566, 'Deposed by Selim II (1566)', '为塞利姆二世所废（1566年）')], SRC_AR)
# --- the Empire of Thessalonica (added, D2 a)
rows(THS, MON, EMP, [
    ('Manuel Komnenos Doukas', '曼努埃尔·科穆宁·杜卡斯', 1230, 1237, 'Brother of Theodore; emperor at Thessalonica as Ivan Asen II\'s vassal (1230–1237); later ruled Thessaly (1239–1241)', '狄奥多尔之弟；以伊凡·亚森二世之藩属在塞萨洛尼基称帝（1230—1237年）；后统治色萨利（1239—1241年）'),
    ('John Komnenos Doukas', '约翰·科穆宁·杜卡斯', 1237, 1244, 'Son of Theodore, set up by his blinded father (1237); renounced the imperial title for that of despot under Nicaea (1242); died 1244', '狄奥多尔之子，由失明之父所立（1237年）；1242年放弃皇帝称号而受尼西亚所授专制君主之衔；1244年卒'),
    ('Theodore Komnenos Doukas', '狄奥多尔·科穆宁·杜卡斯', 1237, 1241, 'Released by Ivan Asen II (1237), the power behind his son John until Vatatzes detained him (1241)', '为伊凡·亚森二世所释（1237年），为其子约翰之幕后掌权者，至被瓦塔泽斯扣留（1241年）', dict(role=EFF, cert=PR)),
    ('Demetrios Angelos Doukas', '德米特里奥斯·安格洛斯·杜卡斯', 1244, 1246, 'Younger son of Theodore, despot under Nicaean suzerainty; deposed by Vatatzes (December 1246)', '狄奥多尔之幼子，尼西亚宗主权下之专制君主；为瓦塔泽斯所废（1246年12月）', dict(title=DES))], SRC_EP, cert=PR)
# --- the Principality of Thessaly (added, D4 a)
rows(TSY, MON, SEB, [
    ('John I Doukas', '约翰一世·杜卡斯', 1268, 1289, 'Bastard son of Michael II; ruler of Thessaly from c. 1268 at Neopatras, sebastokrator by Michael VIII (c. 1272); died 1289', '米海尔二世之庶子；约1268年起以新帕特拉为驻地统治色萨利，经米海尔八世授至尊者（约1272年）；1289年卒', dict(sp=CI)),
    ('Constantine Doukas', '君士坦丁·杜卡斯', 1289, 1303, 'Son of John I, at first under his mother\'s and Anna Palaiologina\'s influence; sebastokrator from c. 1295; died 1303', '约翰一世之子，初受其母及安娜·帕列奥罗吉娜影响；约1295年起为至尊者；1303年卒', dict(sp=CI)),
    ('Theodore Angelos', '狄奥多尔·安格洛斯', 1289, 1299, 'Brother and co-ruler of Constantine until his death (c. 1299)', '君士坦丁之弟与共治者，至其卒（约1299年）', dict(sp=CI, ep=CI, cert=PR)),
    ('John II Doukas', '约翰二世·杜卡斯', 1303, 1318, 'Son of Constantine, a child at his accession; died 1318', '君士坦丁之子，即位时年幼；1318年卒'),
    ('Guy II de la Roche', '居伊二世·德拉罗什', 1303, 1308, 'Duke of Athens, chosen by the Thessalian magnates as regent for his cousin John II; ruled through his bailli Anthony le Flamenc', '雅典公爵，经色萨利豪强推为其表亲约翰二世之摄政；经其执事安托万·勒弗拉芒治理', dict(role=REG, title=REGT, cert=PR))], SRC_EP)
# --- the Catalan duchy (added, D5 a; enwiki dukes and vicars-general; GEC)
rows(CAT, MON, DUK, [
    ('Roger Deslaur', '罗杰·德斯劳尔', 1311, 1312, 'A knight of Roussillon whom the Company chose as its leader after Halmyros (1311–1312)', '鲁西永骑士，哈尔米罗斯后佣兵团推为首领（1311—1312年）', dict(role=EFF, title=LRD, cert=PR)),
    ('Manfred of Athens', '雅典的曼弗雷德', 1312, 1317, 'Son of Frederick III of Sicily, duke 1312–1317', '西西里之腓特烈三世之子，1312—1317年为公爵'),
    ('William of Randazzo', '兰达佐的威廉', 1317, 1338, 'William II of Athens, son of Frederick III; duke of Neopatras from 1319', '雅典之威廉二世，腓特烈三世之子；1319年起兼新帕特拉公爵'),
    ('John of Randazzo', '兰达佐的约翰', 1338, 1348, 'John II of Athens, son of Frederick III', '雅典之约翰二世，腓特烈三世之子'),
    ('Frederick of Randazzo', '兰达佐的腓特烈', 1348, 1355, 'Frederick I of Athens, son of John', '雅典之腓特烈一世，约翰之子'),
    ('Frederick III of Sicily', '西西里的腓特烈三世', 1355, 1377, 'Frederick the Simple, king of Sicily, duke of Athens and Neopatras', '“单纯者”腓特烈，西西里国王，兼雅典与新帕特拉公爵', dict(title=KNG)),
    ('Maria of Sicily', '西西里的玛丽亚', 1377, 1379, 'Queen of Sicily, duchess until the Company offered the duchies to Peter IV (1379)', '西西里女王，为女公爵，至佣兵团将诸公国献予彼得四世（1379年）', dict(title='title.queen', cert=PR)),
    ('Peter IV of Aragon', '阿拉贡的彼得四世', 1379, 1387, 'Peter the Ceremonious, accepted the duchies and united them to the Crown of Aragon (1380; GEC)', '“礼仪者”彼得，接受诸公国并将之并入阿拉贡王冠（1380年；加泰罗尼亚大百科）', dict(title=KNG)),
    ('John I of Aragon', '阿拉贡的胡安一世', 1387, 1390, 'King of Aragon; Athens lost to Nerio Acciaioli (1388) and Neopatras (1390)', '阿拉贡国王；雅典失于内里奥·阿恰约利（1388年），新帕特拉亦失（1390年）', dict(title=KNG, cert=PR))], SRC_CA)
rows(CAT, GG, 'title.vicar_general', [
    ('Berenguer Estañol', '贝伦格尔·埃斯塔尼奥尔', 1312, 1316, 'Vicar-general for Manfred, 1312–1316', '为曼弗雷德任总代理，1312—1316年'),
    ('Alfonso Fadrique', '阿方索·法德里克', 1317, 1330, 'Natural son of Frederick III, vicar-general 1317 – c. 1330; took Neopatras and much of Thessaly', '腓特烈三世之庶子，1317年至约1330年为总代理；取新帕特拉及色萨利大部', dict(ep=CI)),
    ('Nicholas Lancia', '尼科洛·兰恰', 1331, 1335, 'Vicar-general c. 1331–1335', '约1331—1335年为总代理', dict(sp=CI, cert=PR)),
    ('Raymond Bernardi', '雷蒙·贝尔纳迪', 1354, 1356, 'Vicar-general 1354–1356', '1354—1356年为总代理', dict(cert=PR)),
    ('Matthew of Moncada', '蒙卡达的马特乌', 1359, 1361, 'Vicar-general 1359–1361 (again de jure 1363–1366)', '1359—1361年为总代理（1363—1366年再为名义上之总代理）', dict(cert=PR)),
    ('Roger de Llúria', '罗赫尔·德卢里亚', 1362, 1369, 'Vicar-general 1362–1369/70, in fact and recognised only from 1366', '1362—1369/1370年为总代理，实际掌权，1366年起始获承认', dict(ep=CI, cert=PR)),
    ('Matthew of Peralta', '佩拉尔塔的马特乌', 1370, 1374, 'Vicar-general 1370–1374', '1370—1374年为总代理', dict(cert=PR)),
    ('Louis Fadrique', '路易斯·法德里克', 1375, 1382, 'Vicar-general 1375–1382; count of Salona', '1375—1382年为总代理；萨洛纳伯爵', dict(cert=PR)),
    ('Philip Dalmau of Rocaberti', '罗卡贝蒂的菲利普·达尔马乌', 1379, 1388, 'Viscount of Rocaberti, Peter IV\'s vicar-general (1379–1386, 1387–1388), in Greece 1381–1382; Raymond de Vilanova and Peter de Pau his deputies', '罗卡贝蒂子爵，彼得四世之总代理（1379—1386、1387—1388年），1381—1382年在希腊；拉蒙·德维拉诺瓦与彼得·德保为其代理', dict(cert=PR))], SRC_CA)
# --- the Tocco County Palatine of Cephalonia (added)
rows(CEF, MON, CNT, [
    ('Leonardo I Tocco', '莱昂纳多一世·托科', 1357, 1376, 'Count palatine by Robert of Taranto\'s grant (1357); added Ithaca, Leucas and Vonitsa; died 1375/1377', '经塔兰托的罗贝尔授封为宫廷伯爵（1357年）；增得伊萨基、莱夫卡斯与沃尼察；1375/1377年卒', dict(ep=CI)),
    ('Carlo I Tocco', '卡洛一世·托科', 1376, 1429, 'Count palatine 1376 – 4 July 1429, under his mother Maddalena de\' Buondelmonti\'s regency at first; despot at Ioannina from 1411', '1376年至1429年7月4日为宫廷伯爵，初由其母马达莱娜·德布翁德尔蒙蒂摄政；1411年起为约阿尼纳专制君主', dict(sp=CI)),
    ('Carlo II Tocco', '卡洛二世·托科', 1429, 1448, 'Nephew and adopted son of Carlo I; died 30 September 1448', '卡洛一世之侄与养子；1448年9月30日卒'),
    ('Leonardo III Tocco', '莱昂纳多三世·托科', 1448, 1479, 'Son of Carlo II; fled to Italy at the Ottoman conquest (1479), died before 1503', '卡洛二世之子；奥斯曼征服时逃往意大利（1479年），1503年前卒')], SRC_TO)
# --- the Despotate of Epirus at Ioannina (added, D3 a)
rows(IOA, MON, DES, [
    ('Thomas Preljubović', '托马斯·普雷柳博维奇', 1367, 1384, 'Son-in-law of Simeon Uroš, sent to Ioannina (1367); despot from c. 1382; murdered by his guards (23 December 1384)', '西美昂·乌罗什之女婿，被遣至约阿尼纳（1367年）；约1382年起为专制君主；为其卫士所杀（1384年12月23日）'),
    ('Maria Angelina Doukaina Palaiologina', '玛丽亚·安格丽娜·杜凯娜·帕列奥罗吉娜', 1384, 1385, 'Widow of Thomas, basilissa of Ioannina (1384–1385); married Esau (1385); died 28 December 1394', '托马斯之遗孀，约阿尼纳之女皇（1384—1385年）；嫁埃绍（1385年）；1394年12月28日卒', dict(title=BSA)),
    ('Esau de\' Buondelmonti', '埃绍·德布翁德尔蒙蒂', 1385, 1411, 'Despot of Ioannina (1385–1411); captured by Gjon Zenebishi (1399) and ransomed after 15 months; his son Giorgio, proclaimed in February 1411, was deposed within three weeks', '约阿尼纳专制君主（1385—1411年）；为约安·泽内比希所俘（1399年），十五个月后赎回；其子焦尔焦于1411年2月被拥立，不足三周即被废'),
    ('Carlo I Tocco', '卡洛一世·托科', 1411, 1429, 'Invited to Ioannina after Esau\'s death (1411); took Arta (1416); despot by Manuel II\'s grant (1415); died 4 July 1429', '埃绍死后受邀入约阿尼纳（1411年）；取阿尔塔（1416年）；经曼努埃尔二世授封为专制君主（1415年）；1429年7月4日卒'),
    ('Carlo II Tocco', '卡洛二世·托科', 1429, 1448, 'Lost Ioannina to the Ottomans (1430) and ruled Arta as an Ottoman vassal; died 30 September 1448', '失约阿尼纳于奥斯曼（1430年），以奥斯曼藩属统治阿尔塔；1448年9月30日卒'),
    ('Leonardo III Tocco', '莱昂纳多三世·托科', 1448, 1460, 'Lost Arta (24 March 1449) and Angelokastron (1460); kept the islands to 1479', '失阿尔塔（1449年3月24日）与安格洛卡斯特隆（1460年）；据诸岛至1479年')], SRC_TO)
# --- the Acciaioli duchy (added, D5 a)
rows(ACC, MON, DUK, [
    ('Nerio I Acciaioli', '内里奥一世·阿恰约利', 1388, 1394, 'Lord of Corinth; took the Acropolis (2 May 1388) and Neopatras (1390); made duke by Ladislaus of Naples (1394); died 1394', '科林斯领主；取卫城（1388年5月2日）与新帕特拉（1390年）；经那不勒斯的拉迪斯劳封为公爵（1394年）；1394年卒', dict(title=LRD)),
    ('Antonio I Acciaioli', '安东尼奥一世·阿恰约利', 1394, 1395, 'Natural son of Nerio, held Thebes and Livadeia; Athens passed to Venice (1395)', '内里奥之庶子，据底比斯与利瓦迪亚；雅典归威尼斯（1395年）', dict(cert=PR)),
    ('Antonio I Acciaioli', '安东尼奥一世·阿恰约利', 1402, 1435, 'Ousted the Venetians (1402; FHW); recognised by Venice (1405); died 1435', '逐威尼斯人（1402年；希腊世界基金会）；获威尼斯承认（1405年）；1435年卒'),
    ('Nerio II Acciaioli', '内里奥二世·阿恰约利', 1435, 1439, 'Grandson of Donato, Nerio I\'s brother; ousted by his brother Antonio II (1439)', '内里奥一世之弟多纳托之孙；为其弟安东尼奥二世所逐（1439年）'),
    ('Antonio II Acciaioli', '安东尼奥二世·阿恰约利', 1439, 1441, 'Brother of Nerio II, 1439–1441', '内里奥二世之弟，1439—1441年'),
    ('Nerio II Acciaioli', '内里奥二世·阿恰约利', 1441, 1451, 'Restored on Antonio II\'s death; tributary to Constantine Palaiologos (1444) and then to Murad II', '安东尼奥二世卒后复位；向君士坦丁·帕列奥罗格斯（1444年）及其后向穆拉德二世纳贡'),
    ('Francesco I Acciaioli', '弗朗切斯科一世·阿恰约利', 1451, 1454, 'Infant son of Nerio II, under his mother Chiara Zorzi; deposed by Mehmed II, who gave the duchy to Francesco II', '内里奥二世之幼子，由其母基娅拉·佐尔齐辅佐；为穆罕默德二世所废，后者以公国授弗朗切斯科二世'),
    ('Chiara Zorzi', '基娅拉·佐尔齐', 1451, 1454, 'Widow of Nerio II, regent; married Bartolomeo Contarini, who shared her power', '内里奥二世之遗孀，摄政；嫁巴尔托洛梅奥·孔塔里尼，后者与之分享权力', dict(role=REG, title=REGT, cert=PR)),
    ('Francesco II Acciaioli', '弗朗切斯科二世·阿恰约利', 1455, 1458, 'Son of Antonio II, made duke by Mehmed II (1455); lost Athens (1456) and the Acropolis (1458); killed 1460', '安东尼奥二世之子，经穆罕默德二世封为公爵（1455年）；失雅典（1456年）与卫城（1458年）；1460年被杀')], SRC_AI)
# --- the Despotate of the Morea after 1453 (added, D8 a)
rows(MOR, MON, DES, [
    ('Thomas Palaiologos', '托马斯·帕列奥罗格斯', 1453, 1460, 'Despot of the Morea from 1428, at Patras and Leontari; rose against the sultan (1459); fled to Corfu and Rome (1460)', '1428年起为摩里亚专制君主，驻帕特雷与莱翁塔里；起兵反苏丹（1459年）；逃往科孚与罗马（1460年）'),
    ('Demetrios Palaiologos', '德米特里奥斯·帕列奥罗格斯', 1453, 1460, 'Despot of the Morea from March 1449 at Mystras; surrendered to Mehmed II (29 May 1460)', '1449年3月起为摩里亚专制君主，驻米斯特拉斯；向穆罕默德二世投降（1460年5月29日）')], SRC)

# ------------------------------------------------------------------ 4. attributes (§7): the legacy undated rows replaced by dated rows per span
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == HOS]:
    d.delete_attribute(HOS, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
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
# the Hospitallers
per_span(HOS, 'government_type', 'gov.theocracy', '', 'Military religious order: the master (grand master) elected for life by the chapter general, ruling with the council and the langues',
         '军事修会：团长（大团长）由总会终身选举，与议事会及各语区共治', src=SRC_H)
per_span(HOS, 'religion', 'rel.catholicism', 'official', 'Latin Christianity; the order under the pope', '拉丁基督教；修会直属教宗', src=SRC_H)
per_span(HOS, 'religion', 'rel.eastern_orthodoxy', 'majority', 'The Greek Orthodox population of Rhodes and the Dodecanese', '罗得岛与多德卡尼斯群岛之希腊东正教居民', cert=PR, src=SRC_H, within=(1310, 1522))
per_span(HOS, 'ethnic_group', 'eth.french', 'ruling', 'The knights of the langues, the French ones (Provence, Auvergne, France) the most numerous; grand masters also Spanish, Italian, Portuguese and German',
         '各语区之骑士，以法兰西诸语区（普罗旺斯、奥弗涅、法兰西）最众；大团长亦有西班牙、意大利、葡萄牙与德意志人', cert=PR, src=SRC_H)
per_span(HOS, 'ethnic_group', 'eth.greek', 'majority', 'The Greek islanders', '希腊岛民', cert=PR, src=SRC_H, within=(1310, 1522))
per_span(HOS, 'ethnic_group', 'eth.maltese', 'majority', 'The Maltese population', '马耳他居民', cert=PR, src=SRC_H, within=(1530, 1798))
per_span(HOS, 'language', 'lang.latin', 'official', 'Latin, the language of the order\'s statutes and bulls; Italian and French in its administration', '拉丁语，修会章程与诏令之语言；行政亦用意大利语与法语', cert=PR, src=SRC_H)
per_span(HOS, 'language', 'lang.ancient_greek', 'majority', 'Medieval Greek of the islanders', '岛民之中古希腊语', cert=PR, src=SRC_H, within=(1310, 1453))
per_span(HOS, 'language', 'lang.greek', 'majority', 'Greek of the islanders', '岛民之希腊语', cert=PR, src=SRC_H, within=(1453, 1522))
per_span(HOS, 'language', 'lang.maltese', 'majority', 'Maltese', '马耳他语', cert=PR, src=SRC_H, within=(1530, 1798))
per_span(HOS, 'capital', 'place.rhodes', 'seat', 'Rhodes, the convent and the grand master\'s palace', '罗得城，修道院与大团长宫', src=SRC_H, within=(1310, 1522))
per_span(HOS, 'capital', 'place.birgu', 'seat', 'Birgu, the convent\'s first seat on Malta', '比尔古，修道院在马耳他之首个驻地', src=SRC_H, within=(1530, 1571))
per_span(HOS, 'capital', 'place.valletta', 'seat', 'Valletta, the seat from 1571', '瓦莱塔，1571年起为驻地', src=SRC_H, within=(1571, 1798))
# the Greek successor states and the Frankish states (one table: polity, government type, ruling group, capitals, sources)
LANG_GR = ('lang.ancient_greek', 'Medieval Greek', '中古希腊语')
FRANK = dict(gov=('gov.mon.feudal', 'A feudal principality: the prince or duke with his barons, the high court and the Assizes of Romania', '封建君主国：亲王或公爵与其男爵、高等法院及罗马尼亚法典'),
             rel=('rel.catholicism', 'Latin Christianity of the rulers; the Greek majority Orthodox', '统治者之拉丁基督教；希腊多数为东正教'))
GREEK = dict(gov=('gov.mon.absolute', 'A Byzantine-style autocratic monarchy of the ruler and his court, with Byzantine titles and administration', '拜占庭式专制君主制，统治者与其宫廷，用拜占庭头衔与行政'),
             rel=('rel.eastern_orthodoxy', 'Orthodox Christianity', '东正教'))
for pid_, kind, eth, eth_en, eth_zh, lang_off, caps, src in [
        (KTH, FRANK, 'eth.italian', 'The Lombard and Montferrat barons of Boniface', '博尼法斯之伦巴第与蒙费拉托男爵', ('lang.french', 'French of the crusader court', '十字军宫廷之法语'), [('place.thessalonica', 1204, 1209, 'Thessalonica')], SRC),
        (GAB, GREEK, 'eth.romaioi', 'The Gabalas, a Byzantine aristocratic family', '加巴拉斯家族，拜占庭贵族世家', LANG_GR, [('place.rhodes', 1204, 1248, 'Rhodes')], SRC),
        (EP, GREEK, 'eth.romaioi', 'The Komnenodoukai and the Epirote archons; from 1318 the Orsini, Hellenised counts of Cephalonia', '科穆宁·杜卡斯家族与伊庇鲁斯贵族；1318年起为希腊化之凯法利尼亚伯爵奥尔西尼家族', LANG_GR,
         [('place.arta', 1205, 1224, 'Arta'), ('place.thessalonica', 1224, 1230, 'Thessalonica, Theodore\'s imperial seat'), ('place.arta', 1230, 1338, 'Arta'), ('place.arta', 1356, 1359, 'Arta')], SRC_EP),
        (ACH, FRANK, 'eth.french', 'The Champenois and Burgundian barons, later Angevin officials, Navarrese captains and the Genoese Zaccaria', '香槟与勃艮第男爵，后为安茹官员、纳瓦拉首领与热那亚之扎卡里亚家族', ('lang.french', 'French of the court and the Chronicle of the Morea; Italian later', '宫廷与《摩里亚编年史》之法语；后用意大利语'),
         [('place.andravida', 1205, 1430, 'Andravida, the princes\' seat; Glarentza the port and mint')], SRC_AC),
        (ATH, FRANK, 'eth.french', 'The Burgundian de la Roche and their knights', '勃艮第之德拉罗什家族及其骑士', ('lang.french', 'French of the ducal court', '公爵宫廷之法语'), [('place.thebes_boeotia', 1205, 1311, 'Thebes, the dukes\' usual residence; Athens the second city')], SRC_AT),
        (ARC, FRANK, 'eth.italian', 'Venetian lords: the Sanudo, then the Veronese Crispo', '威尼斯领主：萨努多家族，继为维罗纳之克里斯波家族', ('lang.venetian', 'Venetian of the ducal court', '公爵宫廷之威尼斯语'), [('place.naxos', 1207, 1494, 'Naxos'), ('place.naxos', 1500, 1511, 'Naxos'), ('place.naxos', 1517, 1566, 'Naxos')], SRC_AR),
        (THS, GREEK, 'eth.romaioi', 'The Komnenodoukai and the archons of Thessalonica', '科穆宁·杜卡斯家族与塞萨洛尼基贵族', LANG_GR, [('place.thessalonica', 1230, 1246, 'Thessalonica')], SRC_EP),
        (TSY, GREEK, 'eth.romaioi', 'The Komnenodoukai of Thessaly and the Greek and Vlach magnates', '色萨利之科穆宁·杜卡斯家族与希腊及弗拉赫豪强', LANG_GR, [('place.neopatras', 1268, 1318, 'Neopatras')], SRC_EP),
        (CAT, FRANK, 'eth.catalan', 'The Catalan and Aragonese company and its Sicilian dukes', '加泰罗尼亚与阿拉贡之佣兵团及其西西里系公爵', ('lang.catalan', 'Catalan, the language of the administration', '加泰罗尼亚语，行政语言'), [('place.thebes_boeotia', 1311, 1390, 'Thebes; the Acropolis of Athens the chief fortress')], SRC_CA),
        (CEF, FRANK, 'eth.italian', 'The Tocco and their Italian and Greek followers', '托科家族及其意大利与希腊追随者', ('lang.italian', 'Italian of the Tocco court; Greek in the Chronicle of the Tocco', '托科宫廷之意大利语；《托科编年史》用希腊语'), [('place.cephalonia_castle', 1357, 1479, 'The castle of Saint George on Cephalonia')], SRC_TO),
        (IOA, GREEK, 'eth.serb', 'Thomas Preljubović and his Serbian followers; from 1385 the Florentine Buondelmonti and from 1411 the Tocco', '托马斯·普雷柳博维奇及其塞尔维亚追随者；1385年起为佛罗伦萨之布翁德尔蒙蒂家族，1411年起为托科家族', LANG_GR,
         [('place.ioannina', 1367, 1430, 'Ioannina'), ('place.arta', 1430, 1449, 'Arta, until it fell; then Angelokastron')], SRC_TO),
        (ACC, FRANK, 'eth.italian', 'The Florentine Acciaioli', '佛罗伦萨之阿恰约利家族', ('lang.greek', 'Greek, used in the Acciaioli chancery beside Italian', '阿恰约利文书院与意大利语并用之希腊语'), [('place.athens', 1388, 1395, 'Athens, the Acropolis'), ('place.athens', 1402, 1458, 'Athens, the Acropolis')], SRC_AI),
        (MOR, GREEK, 'eth.romaioi', 'The Palaiologan despots and the Moreote archons', '帕列奥罗格斯家族专制君主与摩里亚贵族', ('lang.greek', 'Greek', '希腊语'), [('place.mystras', 1453, 1460, 'Mystras')], SRC)]:
    g0, r0 = kind['gov'], kind['rel']
    if pid_ in (IOA, ACC, CEF):
        g0 = ('gov.mon.feudal', 'A lordship of the Italian or Serbian dynasts over Greek, Albanian and Vlach subjects, with Byzantine titles', '意大利或塞尔维亚统治家族对希腊、阿尔巴尼亚与弗拉赫臣民之领主统治，用拜占庭头衔') if pid_ != CEF else g0
    if pid_ in (IOA,):
        r0 = ('rel.eastern_orthodoxy', 'Orthodox Christianity of the subjects and of Thomas and Esau; the Tocco Catholic', '臣民及托马斯与埃绍之东正教；托科家族为天主教徒')
    per_span(pid_, 'government_type', g0[0], '', g0[1], g0[2], src=src)
    per_span(pid_, 'religion', r0[0], 'official', r0[1], r0[2], cert=PR, src=src)
    per_span(pid_, 'ethnic_group', eth, 'ruling', eth_en, eth_zh, cert=PR, src=src)
    if eth not in ('eth.romaioi',):
        per_span(pid_, 'ethnic_group', 'eth.greek', 'majority', 'The Greek population', '希腊居民', cert=PR, src=src)
    per_span(pid_, 'language', lang_off[0], 'official', lang_off[1], lang_off[2], cert=PR, src=src)
    if lang_off[0] not in ('lang.ancient_greek', 'lang.greek'):
        per_span(pid_, 'language', 'lang.ancient_greek' if int(SPANS(pid_)[0][0]) < 1453 else 'lang.greek', 'majority', 'Greek of the population', '居民之希腊语', cert=PR, src=src)
    first = True
    for pl, a_, b_, nen in caps:
        A(pid_, 'capital', pl, 'seat', a_, b_, nen, {'Thessalonica': '塞萨洛尼基', 'Rhodes': '罗得城', 'Arta': '阿尔塔', 'Naxos': '纳克索斯', 'Neopatras': '新帕特拉', 'Ioannina': '约阿尼纳',
          'Mystras': '米斯特拉斯', 'Athens, the Acropolis': '雅典，卫城',
          'Thessalonica, Theodore\'s imperial seat': '塞萨洛尼基，狄奥多尔之帝都', 'Andravida, the princes\' seat; Glarentza the port and mint': '安德拉维达，亲王驻地；格拉伦察为港口与铸币所',
          'Thebes, the dukes\' usual residence; Athens the second city': '底比斯，公爵常驻之地；雅典为第二城', 'Thebes; the Acropolis of Athens the chief fortress': '底比斯；雅典卫城为主要要塞',
          'The castle of Saint George on Cephalonia': '凯法利尼亚之圣乔治城堡', 'Arta, until it fell; then Angelokastron': '阿尔塔，至其陷落；继为安格洛卡斯特隆'}[nen],
          primary=T if first else F, src=src); first = False
A(ACH, 'capital', 'place.glarentza', 'secondary', 1205, 1430, 'Glarentza, the port and mint', '格拉伦察，港口与铸币所', primary=F, src=SRC_AC)

# ------------------------------------------------------------------ 5. names, relations, personal unions
for pid_, en, zh, s, e, nen, nzh, src in [
        (HOS, 'Hospitaller Rhodes', '罗得岛医院骑士团国', 1310, 1522, 'The order\'s state on Rhodes (enwiki "Hospitaller Rhodes"; Britannica: the Order of the Knights of Rhodes)', '修会之罗得岛国家（英文维基“医院骑士团时期的罗得岛”；不列颠百科：罗得骑士团）', SRC_H),
        (HOS, 'Hospitaller Malta', '马耳他医院骑士团国', 1530, 1798, 'The order\'s state on Malta (enwiki "Hospitaller Malta"; the label of P00787 before S269)', '修会之马耳他国家（英文维基“医院骑士团时期的马耳他”；S269以前P00787之名称）', SRC_H),
        (EP, 'Despotate of Arta', '阿尔塔专制国', 1205, 1338, 'After its capital; "despot of Arta" in contemporary documents', '依其都城；同时代文献称“阿尔塔专制君主”', SRC_EP),
        (ACH, 'Principality of the Morea', '摩里亚亲王国', 1205, 1430, 'Principatus Moreae, after the medieval name of the Peloponnese', '“摩里亚亲王国”，依伯罗奔尼撒之中世纪名称', SRC_AC),
        (ATH, 'Lordship of Athens', '雅典领地', 1205, 1260, 'Before Guy I\'s ducal style (1260)', '居伊一世称公爵（1260年）以前', SRC_AT),
        (CAT, 'Duchies of Athens and Neopatras', '雅典与新帕特拉公国', 1319, 1390, 'The Catalan dukes\' style after the conquest of southern Thessaly (1319)', '征服色萨利南部（1319年）后加泰罗尼亚公爵之称号', SRC_CA),
        (TSY, 'Great Vlachia', '大弗拉基亚', 1268, 1318, 'Vlachia, the medieval name of Thessaly in Greek and Western sources', '弗拉基亚，希腊与西方文献对色萨利之中世纪称呼', SRC_EP),
        (IOA, 'Despotate of Ioannina', '约阿尼纳专制国', 1367, 1430, '"Despot of Ioannina" in contemporary documents', '同时代文献称“约阿尼纳专制君主”', SRC_TO),
        (GAB, 'Domain of Rhodes', '罗得领地', 1204, 1248, 'Cliopatria\'s name', 'Cliopatria之名称', CLIO),
        (MOR, 'Despotate of Mystras', '米斯特拉斯专制国', 1453, 1460, 'After its capital', '依其都城', SRC)]:
    d.add_name(pid_, 'alternative', en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)
d.add_name(ARC, 'alternative', 'Duchy of Naxos', '纳克索斯公国', source=SRC_AR, note_en='After its capital; years left empty because the name runs across the gaps (V10)', note_zh='依其都城；名称跨越中断，故不填年份（V10）')
REL = [((KTH, LAT, 'vassal_of'), dict(start='1204', end='1209', certainty=C, source=SRC, note_en='Boniface did homage to Emperor Baldwin; Henry imposed his brother as regent (1209)', note_zh='博尼法斯向皇帝鲍德温称臣；亨利强立其弟为摄政（1209年）')),
       ((GAB, BYZ, 'split_from'), dict(start='1204', certainty=PR, source=SRC, note_en='Rhodes slipped out of imperial control in 1203–1204', note_zh='罗得岛于1203—1204年脱离帝国控制')),
       ((GAB, BYZ, 'merged_into'), dict(start='1248', certainty=PR, source=SRC, note_en='After the Genoese seizure (1248) the Nicaeans recovered Rhodes (1250) as a province', note_zh='热那亚人夺岛（1248年）后尼西亚收复罗得岛（1250年）为一省')),
       ((EP, BYZ, 'split_from'), dict(start='1205', certainty=C, source=SRC_EP, note_en='A Byzantine successor state after the Fourth Crusade', note_zh='第四次十字军后之拜占庭继承国')),
       ((EP, BYZ, 'merged_into'), dict(start='1338', certainty=C, source=SRC_EP, note_en='Surrendered to Andronikos III; Theodore Synadenos governor', note_zh='交予安德洛尼卡三世；狄奥多尔·西纳德诺斯为总督')),
       ((THS, EP, 'split_from'), dict(start='1230', certainty=PR, source=SRC_EP, note_en='The Thessalonian rump after Klokotnitsa (D2 a)', note_zh='克罗科特尼察后之塞萨洛尼基残余（D2 a）')),
       ((THS, BYZ, 'vassal_of'), dict(start='1242', end='1246', certainty=C, source=SRC_EP, note_en='John and Demetrios as despots under the Nicaean emperor (Ph2 d)', note_zh='约翰与德米特里奥斯为尼西亚皇帝治下之专制君主（Ph2 d）')),
       ((THS, BYZ, 'merged_into'), dict(start='1246', certainty=C, source=SRC_EP, note_en='John III Vatatzes took Thessalonica (December 1246)', note_zh='约翰三世·瓦塔泽斯取塞萨洛尼基（1246年12月）')),
       ((TSY, EP, 'split_from'), dict(start='1268', certainty=PR, source=SRC_EP, note_en='Thessaly taken by Michael II\'s bastard son John at his death (D4 a)', note_zh='米海尔二世卒时其庶子约翰取色萨利（D4 a）')),
       ((ACH, BYZ, 'merged_into'), dict(start='1430', certainty=C, source=SRC_AC, note_en='The last lands passed to Thomas Palaiologos, despot of the Morea', note_zh='最后诸地归摩里亚专制君主托马斯·帕列奥罗格斯')),
       ((ATH, CAT, 'succeeded_by'), dict(start='1311', certainty=C, source=SRC_AT, note_en='Conquered by the Catalan Company at Halmyros (D5 a)', note_zh='于哈尔米罗斯为加泰罗尼亚佣兵团所征服（D5 a）')),
       ((CAT, ACC, 'succeeded_by'), dict(start='1388', certainty=C, source=SRC_AI, note_en='Nerio Acciaioli took the Acropolis (1388) and Neopatras (1390) (D5 a)', note_zh='内里奥·阿恰约利取卫城（1388年）与新帕特拉（1390年）（D5 a）')),
       ((ACC, OTT, 'merged_into'), dict(start='1458', certainty=C, source=SRC_AI, note_en='The Ottomans took the Acropolis (1458)', note_zh='奥斯曼取卫城（1458年）')),
       ((ARC, OTT, 'vassal_of'), dict(start='1537', end='1566', certainty=C, source=SRC_AR, note_en='Tributary to the sultan after Barbarossa\'s attack (Ph2 d)', note_zh='巴巴罗萨来袭后向苏丹纳贡（Ph2 d）')),
       ((ARC, OTT, 'merged_into'), dict(start='1566', certainty=C, source=SRC_AR, note_en='Selim II deposed the last Crispo duke and appointed Joseph Nasi (1566); sanjak of Naxos from 1579', note_zh='塞利姆二世废末代克里斯波公爵并任命约瑟夫·纳西（1566年）；1579年起为纳克索斯桑贾克')),
       ((IOA, EP, 'claims_succession_of'), dict(certainty=PR, source=SRC_TO, note_en='The despots of Ioannina and the Tocco claimed the Epirote despotate', note_zh='约阿尼纳诸专制君主及托科家族自称继承伊庇鲁斯专制国')),
       ((IOA, OTT, 'vassal_of'), dict(start='1430', end='1460', certainty=C, source=SRC_TO, note_en='Carlo II and Leonardo III at Arta as Ottoman vassals (Ph2 d)', note_zh='卡洛二世与莱昂纳多三世以奥斯曼藩属据阿尔塔（Ph2 d）')),
       ((IOA, OTT, 'merged_into'), dict(start='1460', certainty=C, source=SRC_TO, note_en='Angelokastron, the last mainland stronghold, fell (1460)', note_zh='最后之大陆据点安格洛卡斯特隆陷落（1460年）')),
       ((CEF, OTT, 'merged_into'), dict(start='1479', certainty=C, source=SRC_TO, note_en='Cephalonia, Leucas and Ithaca taken by the Ottomans (1479); Zakynthos Venetian from 1485', note_zh='凯法利尼亚、莱夫卡斯与伊萨基为奥斯曼所取（1479年）；扎金索斯1485年起属威尼斯')),
       ((MOR, BYZ, 'split_from'), dict(start='1453', certainty=PR, source=SRC, note_en='The despots\' appanage survived the empire\'s fall (D8 a)', note_zh='专制君主之封地于帝国灭亡后存续（D8 a）')),
       ((MOR, OTT, 'merged_into'), dict(start='1460', certainty=C, source=SRC, note_en='Mehmed II conquered the Morea (1460)', note_zh='穆罕默德二世征服摩里亚（1460年）'))]
for args, kw in REL:
    d.add_relation(*args, **kw)
U_ACH = d.add_union('Naples and Achaea (1278–1289, 1373–1381)', '那不勒斯与亚该亚（1278—1289、1373—1381年）',
                    [(NAP, 1278, 1289), (ACH, 1278, 1289), (NAP, 1373, 1381), (ACH, 1373, 1381)], source=SRC_AC,
                    note_en='Charles I and Charles II of Anjou, then Joanna I, kings of Naples, held the Principality of Achaea themselves, governing it through baillis while it kept its own high court and barons.',
                    note_zh='安茹的查理一世与查理二世及后来之乔万娜一世以那不勒斯国王身份自领亚该亚亲王国，经执事治理，亲王国保有自身之高等法院与男爵。')
U_SIC = d.add_union('Sicily and the Catalan duchies (1355–1379)', '西西里与加泰罗尼亚诸公国（1355—1379年）', [(SIC, 1355, 1379), (CAT, 1355, 1379)], source=SRC_CA,
                    note_en='Frederick III and Maria of Sicily as dukes of Athens and Neopatras, through vicars-general.', note_zh='西西里之腓特烈三世与玛丽亚为雅典与新帕特拉公爵，经总代理治理。')
U_ARA = d.add_union('Aragon and the Catalan duchies (1379–1390)', '阿拉贡与加泰罗尼亚诸公国（1379—1390年）', [(ARA, 1379, 1390), (CAT, 1379, 1390)], source=SRC_CA,
                    note_en='Peter IV and John I of Aragon as dukes of Athens and Neopatras (united to the crown, 1380), through vicars-general.', note_zh='阿拉贡之彼得四世与胡安一世为雅典与新帕特拉公爵（1380年并入王冠），经总代理治理。')
U_TOC = d.add_union('Cephalonia and Ioannina (1411–1460)', '凯法利尼亚与约阿尼纳（1411—1460年）', [(CEF, 1411, 1460), (IOA, 1411, 1460)], source=SRC_TO,
                    note_en='The Tocco counts palatine of Cephalonia and Zakynthos as despots of Ioannina and Arta (D3 a).', note_zh='托科家族凯法利尼亚与扎金索斯宫廷伯爵兼约阿尼纳与阿尔塔专制君主（D3 a）。')

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
G = dict(am='gis', ac='probable', asrc=CLIO)
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
def MG(a, ay, name, yrs_, p, py, pen, pzh, **kw):
    return M(a, ay, f'Cliopatria "{name}" {yrs_}', f'Cliopatria“{name}”{yrs_}年', p, py, pen, pzh, **G, **kw)
DE, PA = 'Despotate of Epirus', 'Principality of Achaea'
MEAS = {
  HOS: [M(1.9, 1330, 'Rhodes, Kos, the smaller Dodecanese and Kastellorizo; estimate (Cliopatria draws no Hospitaller layer)', '罗得、科斯、多德卡尼斯小岛与卡斯特洛里佐；估计（Cliopatria无医院骑士团图层）', 0.05, 1330, 'the islanders', '岛民'),
        M(2, 1380, 'the islands with Smyrna (1374–1402) and then Bodrum; estimate', '诸岛连同士麦那（1374—1402年）及其后之博德鲁姆；估计', 0.06, 1380, 'the islanders and Smyrna', '岛民与士麦那'),
        M(2.1, 1480, 'the islands and Bodrum; estimate', '诸岛与博德鲁姆；估计', 0.07, 1480, 'the islanders', '岛民'),
        M(0.55, 1540, 'Malta and Gozo (0.32) with Tripoli to 1551; estimate', '马耳他与戈佐（0.32）连同至1551年之的黎波里；估计', 0.03, 1540, 'Malta about 20,000–25,000 in 1530 and Tripoli', '1530年马耳他约2万至2.5万连同的黎波里'),
        M(0.32, 1630, 'Malta and Gozo', '马耳他与戈佐', 0.05, 1630, 'about 51,000 in 1632', '1632年约5.1万', ac='probable'),
        M(0.32, 1760, 'Malta and Gozo', '马耳他与戈佐', 0.09, 1760, 'about 100,000 by 1798', '1798年约10万', ac='probable')],
  KTH: [MG(33.02, 1207, 'Kingdom of Thessalonica', '1206–1209', 0.4, 1207, 'Macedonia and Thessaly', '马其顿与色萨利')],
  GAB: [MG(2.17, 1230, 'Domain of Rhodes', '1206–1249', 0.04, 1230, 'Rhodes and nearby islands', '罗得岛及邻近诸岛')],
  EP: [MG(47.96, 1210, DE, '1206–1215', 0.5, 1210, 'Epirus, Aetolia and Acarnania', '伊庇鲁斯、埃托利亚与阿卡纳尼亚'),
       MG(108.52, 1228, DE, '1227–1235', 1.2, 1228, 'with Thessalonica, Macedonia and Thrace', '连同塞萨洛尼基、马其顿与色雷斯'),
       MG(61.42, 1255, DE, '1250–1271', 0.6, 1255, 'Epirus, Thessaly and western Macedonia', '伊庇鲁斯、色萨利与马其顿西部'),
       MG(20.65, 1300, DE, '1294–1325', 0.25, 1300, 'Epirus after the loss of Thessaly', '失色萨利后之伊庇鲁斯'),
       MG(18.47, 1330, DE, '1326–1343', 0.2, 1330, 'southern Epirus', '伊庇鲁斯南部'),
       M(35, 1357, 'Epirus and Thessaly recovered; estimate (Cliopatria draws the Serbian Empire there)', '收复之伊庇鲁斯与色萨利；估计（Cliopatria于此绘塞尔维亚帝国）', 0.35, 1357, 'after the Black Death', '黑死病以后')],
  ACH: [MG(19.84, 1207, PA, '1206–1209', 0.25, 1207, 'the Morea', '摩里亚'),
        MG(19.03, 1245, PA, '1236–1259', 0.3, 1245, 'the whole Morea', '全摩里亚'),
        MG(14.59, 1265, PA, '1260–1278', 0.25, 1265, 'after the cessions of 1262', '1262年割让以后'),
        M(14.6, 1285, 'the principality under the Angevin kings; estimate (no Cliopatria layer 1279–1293)', '安茹诸王治下之亲王国；估计（Cliopatria 1279—1293年无图层）', 0.24, 1285, 'the principality', '亲王国'),
        MG(14.69, 1300, PA, '1294–1313', 0.25, 1300, 'the principality', '亲王国'),
        MG(15.89, 1320, PA, '1314–1325', 0.22, 1320, 'before the Black Death', '黑死病以前'),
        MG(14.14, 1390, PA, '1385–1394', 0.18, 1390, 'under the Navarrese', '纳瓦拉人治下'),
        MG(13.72, 1410, PA, '1395–1430', 0.15, 1410, 'the reduced principality', '缩小之亲王国')],
  ATH: [MG(8.69, 1230, 'Duchy of Athens', '1216–1235', 0.15, 1230, 'Attica and Boeotia', '阿提卡与彼奥提亚'),
        MG(8.24, 1290, 'Duchy of Athens', '1279–1304', 0.16, 1290, 'Attica and Boeotia', '阿提卡与彼奥提亚')],
  ARC: [MG(1.23, 1230, 'Duchy of the Archipelago', '1210–1304', 0.05, 1230, 'Naxos, Paros, Milos and the Cyclades', '纳克索斯、帕罗斯、米洛斯与基克拉泽斯'),
        MG(0.66, 1310, 'Duchy of the Archipelago', '1305–1313', 0.03, 1310, 'Naxos and Paros after the Byzantine reconquest', '拜占庭收复后之纳克索斯与帕罗斯'),
        M(0.9, 1430, 'Naxos, Paros, Milos, Santorini and the Crispo islands; estimate', '纳克索斯、帕罗斯、米洛斯、圣托里尼与克里斯波诸岛；估计', 0.035, 1430, 'the islanders', '岛民'),
        M(0.85, 1505, 'the duchy; estimate', '公国；估计', 0.03, 1505, 'the islanders', '岛民'),
        M(0.8, 1525, 'the duchy; estimate', '公国；估计', 0.03, 1525, 'the islanders', '岛民'),
        M(0.75, 1550, 'Naxos and the islands left after 1537; estimate', '1537年后余下之纳克索斯与诸岛；估计', 0.03, 1550, 'the islanders', '岛民')],
  THS: [MG(22.05, 1238, 'Empire of Thessalonica', '1236–1240', 0.3, 1238, 'Thessalonica and Macedonia', '塞萨洛尼基与马其顿'),
        MG(7.59, 1244, 'Empire of Thessalonica', '1241–1249', 0.15, 1244, 'Thessalonica and its hinterland', '塞萨洛尼基及其腹地')],
  TSY: [MG(14.41, 1280, 'Thessaly', '1272–1325', 0.2, 1280, 'Thessaly', '色萨利'),
        MG(14.41, 1305, 'Thessaly', '1272–1325', 0.22, 1305, 'Thessaly', '色萨利')],
  CAT: [MG(10.17, 1330, 'Catalan Company', '1326–1343', 0.15, 1330, 'Attica, Boeotia and southern Thessaly', '阿提卡、彼奥提亚与色萨利南部'),
        MG(10.27, 1360, 'Catalan Company', '1352–1362', 0.12, 1360, 'after the Black Death', '黑死病以后')],
  CEF: [MG(1.82, 1365, 'House of Tocco', '1363–1374', 0.04, 1365, 'Cephalonia, Zakynthos, Ithaca and Leucas', '凯法利尼亚、扎金索斯、伊萨基与莱夫卡斯'),
        MG(2.21, 1400, 'House of Tocco', '1375–1406', 0.05, 1400, 'the islands and Vonitsa', '诸岛与沃尼察'),
        M(2.5, 1440, 'the islands with Acarnania and Aetolia; estimate', '诸岛连同阿卡纳尼亚与埃托利亚；估计', 0.06, 1440, 'the islands and the mainland', '诸岛与大陆')],
  IOA: [M(6, 1375, 'Ioannina and its region; estimate', '约阿尼纳及其地区；估计', 0.08, 1375, 'Ioannina and its villages', '约阿尼纳及其村落'),
        MG(12.11, 1390, DE, '1385–1394', 0.12, 1390, 'Ioannina and northern Epirus', '约阿尼纳与伊庇鲁斯北部'),
        M(15, 1420, 'Ioannina, Arta and southern Epirus; estimate', '约阿尼纳、阿尔塔与伊庇鲁斯南部；估计', 0.15, 1420, 'Epirus', '伊庇鲁斯'),
        M(3, 1440, 'Arta and its district; estimate', '阿尔塔及其地区；估计', 0.05, 1440, 'Arta and its district', '阿尔塔及其地区')],
  ACC: [M(10, 1390, 'Attica, Boeotia, Corinth and Neopatras; estimate', '阿提卡、彼奥提亚、科林斯与新帕特拉；估计', 0.1, 1390, 'the duchy', '公国'),
        M(8, 1420, 'Attica and Boeotia; estimate', '阿提卡与彼奥提亚；估计', 0.1, 1420, 'the duchy', '公国'),
        M(7, 1445, 'Attica and Boeotia; estimate', '阿提卡与彼奥提亚；估计', 0.09, 1445, 'the duchy', '公国')],
  MOR: [M(20, 1455, 'the Peloponnese without the Venetian ports; estimate (Cliopatria draws no Morea layer)', '除威尼斯诸港外之伯罗奔尼撒；估计（Cliopatria无摩里亚图层）', 0.2, 1455, 'Greeks and Albanian settlers', '希腊人与阿尔巴尼亚移民')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = (HOS, KTH, GAB, EP, ACH, ATH, ARC, THS, TSY, CAT, CEF, IOA, ACC, MOR)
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
    ('Conquest of Attica and Boeotia by Boniface of Montferrat', '蒙费拉托的博尼法斯征服阿提卡与彼奥提亚', 'evt.invasion', 1204, 1205, [(KTH, 'party', ''), (ATH, 'party', ST_)],
     'Boniface marched through Thessaly into Boeotia and Attica and granted Athens and Thebes to Otto de la Roche (1205).', '博尼法斯经色萨利进入彼奥提亚与阿提卡，以雅典与底比斯授奥托·德拉罗什（1205年）。', dict(source=SRC_AT)),
    ('Battle of the Olive Grove of Koundouros', '昆杜罗斯橄榄林之战', 'evt.battle', 1205, 1205, [(ACH, 'party', ST_), (EP, 'party', ST_)],
     'William of Champlitte and Geoffrey of Villehardouin defeated the Greeks of the Morea, among them Michael Komnenos Doukas, who then went to Epirus and founded his state (1205).',
     '尚普利特的威廉与维拉杜安的若弗鲁瓦击败摩里亚希腊人，其中有米海尔·科穆宁·杜卡斯，后者遂往伊庇鲁斯立国（1205年）。', dict(source=SRC_AC, wikidata='Q3499822')),
    ('Marco Sanudo\'s conquest of Naxos', '马尔科·萨努多征服纳克索斯', 'evt.invasion', 1207, 1207, [(ARC, 'party', ST_), (VEN, 'party', '')],
     'Marco Sanudo landed on Naxos with eight galleys and took the island and the Cyclades (1207).', '马尔科·萨努多率八艘桨帆船登陆纳克索斯，取该岛与基克拉泽斯群岛（1207年）。', dict(source=SRC_AR)),
    ('Lombard rebellion in Thessalonica', '塞萨洛尼基之伦巴第叛乱', 'evt.revolt', 1208, 1209, [(KTH, 'affected', EN_), (LAT, 'party', '')],
     'The Lombard regents of Demetrius tried to put William VI of Montferrat on the throne; Emperor Henry forced their submission and made his brother Eustace regent (1209).',
     '德米特里乌斯之伦巴第摄政欲立蒙费拉托的威廉六世；皇帝亨利迫其屈服，以其弟厄斯塔斯为摄政（1209年）。', dict(source=SRC)),
    ('Capture of Thessalonica by Theodore Komnenos Doukas', '狄奥多尔·科穆宁·杜卡斯攻取塞萨洛尼基', 'evt.siege', 1224, 1224, [(EP, 'party', '')],
     'Theodore took Thessalonica (December 1224), ending the Latin kingdom, and was crowned emperor by Demetrios Chomatenos.', '狄奥多尔取塞萨洛尼基（1224年12月），终结拉丁王国，由德米特里奥斯·霍马特诺斯加冕称帝。', dict(source=SRC_EP)),
    ('Battle of Klokotnitsa', '克罗科特尼察之战', 'evt.battle', 1230, 1230, [(EP, 'party', PH_), (THS, 'party', ST_), (BUL, 'party', '')],
     'Ivan Asen II of Bulgaria destroyed Theodore\'s army and captured him (March 1230); Manuel held Thessalonica and Michael II seized Epirus.', '保加利亚之伊凡·亚森二世摧毁狄奥多尔之军并俘之（1230年3月）；曼努埃尔据塞萨洛尼基，米海尔二世夺伊庇鲁斯。', dict(source=SRC_EP, wikidata='Q1459494')),
    ('Leo Gabalas\'s treaty with Venice', '利奥·加巴拉斯与威尼斯之条约', 'evt.treaty', 1234, 1234, [(GAB, 'party', ''), (VEN, 'party', '')],
     'Leo Gabalas, "Caesar" and "Lord of Rhodes and the Cyclades", recognised the doge as his lord and agreed on mutual help against John III Vatatzes (August 1234).', '“恺撒”与“罗得岛与基克拉泽斯领主”利奥·加巴拉斯承认总督为其主，约定互助以抗约翰三世·瓦塔泽斯（1234年8月）。', dict(source=SRC, certainty=PR)),
    ('Submission of Thessalonica to Nicaea', '塞萨洛尼基臣服尼西亚', 'evt.treaty', 1242, 1242, [(THS, 'party', PH_), (BYZ, 'party', '')],
     'John III Vatatzes made John Komnenos Doukas renounce the imperial title and accept the rank of despot (1242).', '约翰三世·瓦塔泽斯迫约翰·科穆宁·杜卡斯放弃皇帝称号，受专制君主之衔（1242年）。', dict(source=SRC_EP)),
    ('Nicaean annexation of Thessalonica', '尼西亚吞并塞萨洛尼基', 'evt.annexation', 1246, 1246, [(THS, 'affected', EN_), (BYZ, 'party', '')],
     'John III Vatatzes took Thessalonica from Demetrios Angelos Doukas (December 1246).', '约翰三世·瓦塔泽斯自德米特里奥斯·安格洛斯·杜卡斯手中取塞萨洛尼基（1246年12月）。', dict(source=SRC_EP)),
    ('Genoese seizure of Rhodes', '热那亚人夺取罗得岛', 'evt.invasion', 1248, 1248, [(GAB, 'affected', EN_), (GEN, 'party', '')],
     'A Genoese force seized Rhodes from John Gabalas (1248); the Nicaeans expelled them in 1250.', '热那亚军自约翰·加巴拉斯手中夺取罗得岛（1248年）；尼西亚人于1250年逐之。', dict(source=SRC, certainty=PR)),
    ('War of the Euboeote Succession', '优卑亚继承战争', 'evt.war', 1256, 1258, [(ACH, 'party', ''), (ATH, 'party', ''), (VEN, 'party', '')],
     'William II of Achaea fought the triarchs of Negroponte, Venice and Guy I of Athens; Guy submitted at Nikli (1259).', '亚该亚之威廉二世与内格罗蓬特三分领主、威尼斯及雅典之居伊一世交战；居伊于尼克利服罪（1259年）。', dict(source=SRC_AC, wikidata='Q7968681')),
    ('Battle of Pelagonia', '佩拉戈尼亚之战', 'evt.battle', 1259, 1259, [(ACH, 'party', PH_), (EP, 'party', ''), (BYZ, 'party', '')],
     'Michael VIII\'s army defeated William II of Achaea and Michael II of Epirus; William was captured and ransomed with Mystras, Monemvasia and Maina (1262).', '米海尔八世之军击败亚该亚之威廉二世与伊庇鲁斯之米海尔二世；威廉被俘，以米斯特拉斯、莫奈姆瓦夏与马伊纳赎身（1262年）。', dict(source=SRC_AC, wikidata='Q763428')),
    ('Treaty of Viterbo (1267)', '维泰博条约（1267年）', 'evt.treaty', 1267, 1267, [(ACH, 'party', ''), (NAP, 'party', '')],
     'Baldwin II ceded the suzerainty of Achaea to Charles of Anjou, and William II made Charles\'s line his heirs through his daughter Isabella\'s marriage.', '鲍德温二世以亚该亚之宗主权让予安茹的查理，威廉二世经其女伊莎贝拉之婚姻以查理一系为继承人。', dict(source=SRC_AC)),
    ('Division of Epirus at Michael II\'s death', '米海尔二世卒后伊庇鲁斯之分割', 'evt.partition', 1268, 1268, [(EP, 'party', PH_), (TSY, 'party', ST_)],
     'Michael II died (1266/68); Nikephoros I kept Epirus with Arta and John Doukas took Thessaly (D4 a).', '米海尔二世卒（1266/1268年）；尼基弗鲁斯一世保有伊庇鲁斯与阿尔塔，约翰·杜卡斯取色萨利（D4 a）。', dict(source=SRC_EP, start_precision=CI, end_precision=CI)),
    ('Death of William II of Villehardouin', '维拉杜安的威廉二世之死', 'evt.succession', 1278, 1278, [(ACH, 'party', PH_), (NAP, 'party', '')],
     'William II died (1 May 1278) and Charles of Anjou became prince under the Treaty of Viterbo.', '威廉二世卒（1278年5月1日），安茹的查理依维泰博条约为亲王。', dict(source=SRC_AC)),
    ('Hospitaller conquest of Rhodes', '医院骑士团征服罗得岛', 'evt.siege', 1306, 1310, [(HOS, 'party', ST_), (BYZ, 'affected', '')],
     'Foulques de Villaret\'s knights, with Genoese help, campaigned on Rhodes from 1306; the city surrendered on 15 August 1310.', '富尔克·德维拉雷之骑士借热那亚之助自1306年起攻略罗得岛；该城于1310年8月15日投降。', dict(source=SRC_H, wikidata='Q28746090')),
    ('Battle of Halmyros', '哈尔米罗斯之战', 'evt.battle', 1311, 1311, [(ATH, 'affected', EN_), (CAT, 'party', ST_)],
     'The Catalan Company destroyed the army of Walter V of Brienne and the Frankish knights of Greece (15 March 1311) and took the duchy of Athens.', '加泰罗尼亚佣兵团摧毁布列讷的戈蒂耶五世之军与希腊法兰克骑士（1311年3月15日），取雅典公国。', dict(source=SRC_CA, wikidata='Q2064142', start_month=3, start_day=15)),
    ('Battle of Manolada', '马诺拉达之战', 'evt.battle', 1316, 1316, [(ACH, 'party', '')],
     'Louis of Burgundy defeated and killed Ferdinand of Majorca, who had seized Achaea (5 July 1316).', '勃艮第的路易击败并杀死夺取亚该亚之马略卡的费尔南多（1316年7月5日）。', dict(source=SRC_AC, start_month=7, start_day=5, wikidata='Q3817235')),
    ('Murder of Thomas I Komnenos Doukas', '托马斯一世·科穆宁·杜卡斯遇害', 'evt.assassination', 1318, 1318, [(EP, 'party', PH_)],
     'Nicholas Orsini, count of Cephalonia, murdered his uncle Thomas I and took Arta (1318).', '凯法利尼亚伯爵尼科洛·奥尔西尼杀其舅托马斯一世并取阿尔塔（1318年）。', dict(source=SRC_EP)),
    ('Death of John II Doukas of Thessaly', '色萨利之约翰二世·杜卡斯之死', 'evt.succession', 1318, 1318, [(TSY, 'affected', EN_), (CAT, 'party', '')],
     'John II died without heirs (1318); the Catalans took southern Thessaly with Neopatras (1319) and Byzantium and local magnates the north.', '约翰二世无嗣而卒（1318年）；加泰罗尼亚人取色萨利南部与新帕特拉（1319年），拜占庭与地方豪强取北部。', dict(source=SRC_EP)),
    ('Byzantine annexation of Epirus', '拜占庭吞并伊庇鲁斯', 'evt.annexation', 1338, 1338, [(EP, 'affected', EN_), (BYZ, 'party', '')],
     'Anna Palaiologina surrendered the despotate to Andronikos III, who made Theodore Synadenos governor (1338; Britannica 1337).', '安娜·帕列奥罗吉娜将专制国交予安德洛尼卡三世，后者以狄奥多尔·西纳德诺斯为总督（1338年；不列颠百科作1337年）。', dict(source=SRC_EP, certainty=PR)),
    ('Return of Nikephoros II to Epirus', '尼基弗鲁斯二世返回伊庇鲁斯', 'evt.restoration', 1356, 1356, [(EP, 'party', ST_), (SER, 'affected', '')],
     'After Stefan Dušan\'s death Nikephoros II recovered Epirus and Thessaly from the Serbian governors (1356).', '斯特凡·杜尚死后尼基弗鲁斯二世自塞尔维亚总督手中收复伊庇鲁斯与色萨利（1356年）。', dict(source=SRC_EP, certainty=PR)),
    ('Robert of Taranto\'s grant of Cephalonia to Leonardo Tocco', '塔兰托的罗贝尔以凯法利尼亚授莱昂纳多·托科', 'evt.annexation', 1357, 1357, [(CEF, 'party', ST_)],
     'Robert of Taranto granted Cephalonia, Zakynthos and Ithaca to Leonardo I Tocco as count palatine (1357).', '塔兰托的罗贝尔以凯法利尼亚、扎金索斯与伊萨基授莱昂纳多一世·托科为宫廷伯爵（1357年）。', dict(source=SRC_TO)),
    ('Battle of the Achelous (1359)', '阿谢洛奥斯河之战（1359年）', 'evt.battle', 1359, 1359, [(EP, 'affected', EN_)],
     'Nikephoros II was killed fighting the Albanians at the Achelous (1359).', '尼基弗鲁斯二世于阿谢洛奥斯河与阿尔巴尼亚人作战阵亡（1359年）。', dict(source=SRC_EP)),
    ('Thomas Preljubović at Ioannina', '托马斯·普雷柳博维奇入约阿尼纳', 'evt.succession', 1367, 1367, [(IOA, 'party', ST_)],
     'At the citizens\' request Simeon Uroš sent his son-in-law Thomas Preljubović to rule Ioannina (1367).', '应市民之请，西美昂·乌罗什遣其女婿托马斯·普雷柳博维奇统治约阿尼纳（1367年）。', dict(source=SRC_TO)),
    ('Death of James of Baux', '巴奥的雅克之死', 'evt.succession', 1383, 1383, [(ACH, 'party', PH_)],
     'James of Baux died (17 July 1383), leaving the Navarrese Company as the authority in Achaea.', '巴奥的雅克卒（1383年7月17日），纳瓦拉佣兵团遂为亚该亚之执政者。', dict(source=SRC_AC)),
    ('Nerio Acciaioli\'s conquest of Athens', '内里奥·阿恰约利征服雅典', 'evt.siege', 1385, 1388, [(CAT, 'affected', ''), (ACC, 'party', ST_)],
     'Nerio Acciaioli took the city of Athens (1385) and, after a long siege, the Acropolis (2 May 1388).', '内里奥·阿恰约利取雅典城（1385年），经长围取卫城（1388年5月2日）。', dict(source=SRC_AI)),
    ('Fall of Neopatras (1390)', '新帕特拉陷落（1390年）', 'evt.siege', 1390, 1390, [(CAT, 'affected', EN_), (ACC, 'party', '')],
     'Nerio Acciaioli took Neopatras, the last Catalan stronghold (1390).', '内里奥·阿恰约利取加泰罗尼亚人最后之据点新帕特拉（1390年）。', dict(source=SRC_AI, certainty=PR)),
    ('Venetian takeover of Athens', '威尼斯接管雅典', 'evt.annexation', 1395, 1395, [(ACC, 'affected', EN_), (VEN, 'party', '')],
     'Under Nerio I\'s will Venice took over Athens and sent podestàs (1395).', '依内里奥一世遗嘱威尼斯接管雅典并派驻行政官（1395年）。', dict(source=SRC_AI)),
    ('Antonio Acciaioli\'s capture of Athens', '安东尼奥·阿恰约利攻取雅典', 'evt.siege', 1402, 1403, [(ACC, 'party', ST_), (VEN, 'affected', '')],
     'Antonio I besieged Athens and ousted the Venetians (1402–1403); Venice recognised him in 1405.', '安东尼奥一世围攻雅典并逐威尼斯人（1402—1403年）；1405年威尼斯承认之。', dict(source=SRC_AI)),
    ('Carlo Tocco\'s accession at Ioannina', '卡洛·托科于约阿尼纳即位', 'evt.succession', 1411, 1411, [(IOA, 'party', PH_), (CEF, 'party', '')],
     'After Esau\'s death and his son\'s brief rule the Ioanniots invited Carlo I Tocco, count of Cephalonia (1411).', '埃绍卒、其子短暂统治后，约阿尼纳人邀凯法利尼亚伯爵卡洛一世·托科入主（1411年）。', dict(source=SRC_TO)),
    ('Surrender of Ioannina (1430)', '约阿尼纳投降（1430年）', 'evt.annexation', 1430, 1430, [(IOA, 'affected', PH_), (OTT, 'party', '')],
     'Ioannina surrendered to Sinan Pasha (9 October 1430); Carlo II kept Arta as an Ottoman vassal.', '约阿尼纳向锡南帕夏投降（1430年10月9日）；卡洛二世以奥斯曼藩属保有阿尔塔。', dict(source=SRC_TO)),
    ('End of the Principality of Achaea', '亚该亚亲王国之终结', 'evt.annexation', 1430, 1432, [(ACH, 'affected', EN_), (BYZ, 'party', '')],
     'Thomas Palaiologos took Chlemoutsi and married Catherine Zaccaria (1430); at Centurione II\'s death (1432) he inherited the remnant.', '托马斯·帕列奥罗格斯取克莱穆齐并娶卡特琳娜·扎卡里亚（1430年）；琴图廖内二世卒（1432年）时继承残余之地。', dict(source=SRC_AC)),
    ('Mamluk siege of Rhodes (1444)', '马穆鲁克围攻罗得岛（1444年）', 'evt.siege', 1444, 1444, [(HOS, 'party', ''), (MAM, 'party', '')],
     'Sultan Jaqmaq\'s fleet besieged Rhodes for forty days and withdrew (1444).', '苏丹贾克马克之舰队围攻罗得岛四十日后撤退（1444年）。', dict(source=SRC_H, wikidata='Q48790246')),
    ('Ottoman conquest of Athens', '奥斯曼征服雅典', 'evt.siege', 1456, 1458, [(ACC, 'affected', EN_), (OTT, 'party', '')],
     'Turahanoğlu Ömer Bey took Athens (June 1456); the Acropolis held out under Francesco II until June 1458.', '图拉汗奥卢·奥梅尔贝伊取雅典（1456年6月）；卫城由弗朗切斯科二世坚守至1458年6月。', dict(source=SRC_AI)),
    ('Ottoman conquest of the Morea', '奥斯曼征服摩里亚', 'evt.invasion', 1458, 1460, [(MOR, 'affected', EN_), (OTT, 'party', '')],
     'Mehmed II invaded the Morea (1458) and, after Thomas\'s revolt, conquered it; Demetrios surrendered Mystras (29 May 1460).', '穆罕默德二世入侵摩里亚（1458年），托马斯起兵后征服之；德米特里奥斯交出米斯特拉斯（1460年5月29日）。', dict(source=SRC, wikidata='Q122842001')),
    ('Fall of Angelokastron (1460)', '安格洛卡斯特隆陷落（1460年）', 'evt.siege', 1460, 1460, [(IOA, 'affected', EN_), (OTT, 'party', '')],
     'The Ottomans took Angelokastron, the Tocco\'s last mainland stronghold in Aetolia (1460).', '奥斯曼取托科家族在埃托利亚最后之大陆据点安格洛卡斯特隆（1460年）。', dict(source=SRC_TO, certainty=PR)),
    ('Ottoman conquest of the Ionian islands (1479)', '奥斯曼征服伊奥尼亚群岛（1479年）', 'evt.invasion', 1479, 1479, [(CEF, 'affected', EN_), (OTT, 'party', '')],
     'Gedik Ahmed Pasha took Cephalonia, Leucas, Ithaca and Vonitsa; Leonardo III fled to Italy (1479).', '盖迪克·艾哈迈德帕夏取凯法利尼亚、莱夫卡斯、伊萨基与沃尼察；莱昂纳多三世逃往意大利（1479年）。', dict(source=SRC_TO)),
    ('Siege of Rhodes (1480)', '罗得之围（1480年）', 'evt.siege', 1480, 1480, [(HOS, 'party', ''), (OTT, 'party', '')],
     'Pierre d\'Aubusson\'s knights repelled Mesih Pasha\'s Ottoman army after three months (May–August 1480).', '皮埃尔·德奥比松之骑士历三月击退梅西赫帕夏之奥斯曼军（1480年5—8月）。', dict(source=SRC_H, wikidata='Q701067')),
    ('Murder of Giovanni III Crispo', '乔瓦尼三世·克里斯波遇害', 'evt.revolt', 1494, 1494, [(ARC, 'affected', EN_), (VEN, 'party', '')],
     'The Naxiots killed Duke Giovanni III and asked for Venetian rule; Venice governed the duchy until 1500.', '纳克索斯人杀公爵乔瓦尼三世并请威尼斯统治；威尼斯治理公国至1500年。', dict(source=SRC_AR, certainty=PR)),
    ('Siege of Rhodes (1522)', '罗得之围（1522年）', 'evt.siege', 1522, 1522, [(HOS, 'affected', EN_), (OTT, 'party', '')],
     'Suleiman I besieged Rhodes for six months; Villiers de L\'Isle-Adam surrendered (20 December 1522) and the knights left for Crete and Italy (1 January 1523).',
     '苏莱曼一世围攻罗得岛六个月；维利耶·德利勒-亚当投降（1522年12月20日），骑士前往克里特与意大利（1523年1月1日）。', dict(source=SRC_H, wikidata='Q767935')),
    ('Cession of Malta to the Hospitallers', '马耳他割予医院骑士团', 'evt.treaty', 1530, 1530, [(HOS, 'party', ST_), (SIC, 'party', '')],
     'Charles V as king of Sicily granted Malta, Gozo and Tripoli to the order in perpetual fief (act of Castelfranco, 24 March 1530); the grand master landed on 26 October 1530.',
     '查理五世以西西里国王身份将马耳他、戈佐与的黎波里永久封予修会（卡斯泰尔弗兰科法令，1530年3月24日）；大团长于1530年10月26日登陆。', dict(source=SRC_H)),
    ('Barbarossa\'s campaign in the Aegean (1537)', '巴巴罗萨之爱琴海征战（1537年）', 'evt.invasion', 1537, 1538, [(ARC, 'affected', PH_), (OTT, 'party', ''), (VEN, 'affected', '')],
     'Hayreddin Barbarossa took Paros and the Venetian islands and forced Duke Giovanni IV of Naxos to pay tribute (1537–1538).', '海雷丁·巴巴罗萨取帕罗斯与威尼斯诸岛，迫纳克索斯公爵乔瓦尼四世纳贡（1537—1538年）。', dict(source=SRC_AR)),
    ('Great Siege of Malta', '马耳他大围攻', 'evt.siege', 1565, 1565, [(HOS, 'party', PH_), (OTT, 'party', '')],
     'Jean de Valette\'s knights held Birgu and Senglea against Suleiman\'s army and fleet from May to September 1565.', '让·德瓦莱特之骑士自1565年5月至9月据守比尔古与森格莱阿，抵御苏莱曼之陆军与舰队。', dict(source=SRC_H, wikidata='Q58732')),
    ('Deposition of Giacomo IV Crispo', '贾科莫四世·克里斯波被废', 'evt.annexation', 1566, 1566, [(ARC, 'affected', EN_), (OTT, 'party', '')],
     'Selim II deposed the last Crispo duke and gave the duchy to Joseph Nasi, who governed it through a deputy until his death (1579).', '塞利姆二世废末代克里斯波公爵，以公国授约瑟夫·纳西，后者经代理人治理至其卒（1579年）。', dict(source=SRC_AR)),
    ('French invasion of Malta', '法国入侵马耳他', 'evt.invasion', 1798, 1798, [(HOS, 'affected', EN_), (FR1, 'party', '')],
     'Napoleon\'s fleet on its way to Egypt took Malta; Grand Master Hompesch surrendered (12 June 1798).', '拿破仑赴埃及之舰队取马耳他；大团长霍姆佩施投降（1798年6月12日）。', dict(source=SRC_H, wikidata='Q16630286'))]
EV_IDS = []
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=kw.pop("source", W), **kw))
for eid, pid_, role, mk, nen, nzh, src in [
        ('E03165', KTH, 'party', ST_, 'Boniface of Montferrat took Thessalonica as his kingdom after the conquest of Constantinople', '攻陷君士坦丁堡后蒙费拉托的博尼法斯取塞萨洛尼基为其王国', SRC),
        ('E03165', GAB, 'affected', ST_, 'Rhodes held by an independent ruler at the time of the crusade', '十字军时罗得岛为独立统治者所据', SRC),
        ('E03442', MOR, 'affected', ST_, 'The despots of the Morea survived the empire as Ottoman tributaries', '摩里亚专制君主以奥斯曼纳贡者身份于帝国灭亡后存续', SRC),
        ('E03306', HOS, 'party', '', 'The Hospitallers joined the naval league that took Smyrna (1344)', '医院骑士团加入攻取士麦那之海上同盟（1344年）', SRC_H),
        ('E03439', HOS, 'party', '', 'Grand Master Philibert de Naillac fought in the crusade', '大团长菲利贝尔·德纳亚克参加十字军', SRC_H),
        ('E04773', HOS, 'party', '', 'The Knights of Rhodes were a party to the treaty with Süleyman Çelebi', '罗得骑士团为与苏莱曼·切莱比所订条约之一方', SRC_H),
        ('E04773', ARC, 'party', '', 'The duke of Naxos was a party to the treaty', '纳克索斯公爵为条约之一方', SRC_AR),
        ('E03445', HOS, 'party', '', 'The order\'s galleys fought in the Holy League\'s fleet', '修会桨帆舰参加神圣同盟舰队作战', SRC_H),
        ('E05043', HOS, 'party', '', 'The order\'s galleys and knights helped defend Candia', '修会之桨帆舰与骑士助守坎迪亚', SRC_H),
        ('E05044', HOS, 'party', '', 'The order\'s galleys served with the Venetian fleet in the Morea', '修会桨帆舰随威尼斯舰队征战摩里亚', SRC_H)]:
    d.link_event(eid, pid_, role, mk, note_en=nen, note_zh=nzh, source=src)

# ------------------------------------------------------------------ 8. flags (§7c, strict): the order's banner (notes/scripts/s269_flag_check.py)
for s_, e_ in ((1310, 1522), (1530, 1798)):
    d.add_flag(HOS, start=str(s_), end=str(e_), start_precision=X, end_precision=X, commons_file='Flag of the Order of St. John (various).svg',
               name_en='Banner of the Order of Saint John', name_zh='圣约翰骑士团旗', evidence='attested', certainty=PR, source=SRC_H,
               note_en='The red banner with a white cross, the order\'s war flag from the 13th century, flown on its galleys and fortresses at Rhodes and Malta (the enwiki infobox of '
               '"Hospitaller Rhodes"); one row per span. Commons file public domain.',
               note_zh='红底白十字旗，13世纪起为修会战旗，悬于其在罗得岛与马耳他之桨帆舰与要塞（英文维基“医院骑士团时期的罗得岛”信息框）；每时段一行。共享资源文件为公有领域。')

# ------------------------------------------------------------------ 9. administrations (W10): gaps and the years after the ends
AD = []
for kw in [
        dict(name_en='Latin regency of Thessalonica (1209–1224)', name_zh='拉丁摄政下之塞萨洛尼基（1209—1224年）', type='client_state', start=1209, end=1224, admin_polity_ids=LAT, native_polity_id=KTH,
             present_day_codes='GRC', certainty=PR, source=SRC, note_en='The kingdom under regents appointed by the Latin emperor (Eustace of Flanders from 1209) for the absent Demetrius, until Theodore Komnenos Doukas took the city (1224); X record (D6 a).',
             note_zh='为缺席之德米特里乌斯，由拉丁皇帝所派摄政（1209年起为佛兰德的厄斯塔斯）治理之王国，至狄奥多尔·科穆宁·杜卡斯取该城（1224年）；另行记录（D6 a）。'),
        dict(name_en='Genoese Rhodes (1248–1250)', name_zh='热那亚之罗得岛（1248—1250年）', type='military_occupation', start=1248, end=1250, admin_polity_ids=GEN, native_polity_id=GAB, present_day_codes='GRC',
             certainty=PR, source=SRC, note_en='Genoese occupation after the seizure from John Gabalas, ended by the Nicaean reconquest (1250).', note_zh='自约翰·加巴拉斯手中夺岛后之热那亚占领，止于尼西亚收复（1250年）。'),
        dict(name_en='Byzantine Epirus (1338–1348)', name_zh='拜占庭之伊庇鲁斯（1338—1348年）', type='colony', start=1338, end=1348, admin_polity_ids=BYZ, native_polity_id=EP, present_day_codes='GRC;ALB',
             certainty=C, source=SRC_EP, note_en='Imperial governors (Theodore Synadenos, John Angelos) after the surrender of 1338; the revolt of 1339–1340 suppressed.', note_zh='1338年投降后之帝国总督（狄奥多尔·西纳德诺斯、约翰·安格洛斯）；1339—1340年之起事被平定。'),
        dict(name_en='Serbian Epirus (1348–1356)', name_zh='塞尔维亚之伊庇鲁斯（1348—1356年）', type='colony', start=1348, end=1356, admin_polity_ids=SER, native_polity_id=EP, present_day_codes='GRC;ALB',
             certainty=C, source=SRC_EP, note_en='Stefan Dušan\'s conquest; his half-brother Simeon Uroš governed Epirus until Nikephoros II returned (1356).', note_zh='斯特凡·杜尚之征服；其异母弟西美昂·乌罗什治理伊庇鲁斯，至尼基弗鲁斯二世返回（1356年）。'),
        dict(name_en='Venetian Athens (1395–1402)', name_zh='威尼斯之雅典（1395—1402年）', type='colony', start=1395, end=1402, admin_polity_ids=VEN, native_polity_id=ACC, present_day_codes='GRC',
             certainty=C, source=SRC_AI, note_en='Venetian podestàs at Athens under Nerio I\'s will (Albano Contarini to Nicolò Vitturi), until Antonio I took the city.', note_zh='依内里奥一世遗嘱驻雅典之威尼斯行政官（阿尔巴诺·孔塔里尼至尼科洛·维图里），至安东尼奥一世取城。'),
        dict(name_en='Venetian Naxos (1494–1500)', name_zh='威尼斯之纳克索斯（1494—1500年）', type='colony', start=1494, end=1500, admin_polity_ids=VEN, native_polity_id=ARC, present_day_codes='GRC',
             certainty=PR, source=SRC_AR, note_en='Venetian governors after the murder of Giovanni III, until Francesco III\'s restoration.', note_zh='乔瓦尼三世遇害后之威尼斯总督，至弗朗切斯科三世复位。'),
        dict(name_en='Venetian Naxos (1511–1517)', name_zh='威尼斯之纳克索斯（1511—1517年）', type='colony', start=1511, end=1517, admin_polity_ids=VEN, native_polity_id=ARC, present_day_codes='GRC',
             certainty=PR, source=SRC_AR, note_en='Venetian governors during Giovanni IV\'s minority.', note_zh='乔瓦尼四世幼年期间之威尼斯总督。'),
        dict(name_en='Ottoman Epirus (1430–1913)', name_zh='奥斯曼之伊庇鲁斯（1430—1913年）', type='colony', start=1430, end=1913, admin_polity_ids=OTT, native_polity_id=IOA, present_day_codes='GRC;ALB',
             certainty=C, source=SRC_TO, note_en='Ioannina under Ottoman rule from 1430, the sanjak and later vilayet of Ioannina (Ali Pasha\'s pashalik 1788–1822, tested in B24), until the Greek conquest (1913).',
             note_zh='1430年起奥斯曼统治下之约阿尼纳，为约阿尼纳桑贾克及后来之行省（阿里帕夏之帕夏辖区1788—1822年，于B24检验），至希腊征服（1913年）。'),
        dict(name_en='Ottoman Athens (1458–1821)', name_zh='奥斯曼之雅典（1458—1821年）', type='colony', start=1458, end=1821, admin_polity_ids=OTT, native_polity_id=ACC, present_day_codes='GRC',
             certainty=C, source=SRC_AI, note_en='Athens in the sanjak of Eğriboz (Negroponte), with the Venetian occupation of 1687–1688, until the Greek revolution (1821).', note_zh='雅典属埃格里博兹（内格罗蓬特）桑贾克，含1687—1688年威尼斯占领，至希腊革命（1821年）。'),
        dict(name_en='Ottoman Morea (1460–1685)', name_zh='奥斯曼之摩里亚（1460—1685年）', type='colony', start=1460, end=1685, admin_polity_ids=OTT, native_polity_id=MOR, present_day_codes='GRC',
             certainty=C, source=SRC, note_en='The sanjak and later eyalet of the Morea, until the Venetian conquest (1685–1687; the Venetian Kingdom of the Morea, A0496).', note_zh='摩里亚桑贾克及后来之省，至威尼斯征服（1685—1687年；威尼斯之摩里亚王国，A0496）。'),
        dict(name_en='Ottoman Naxos (1566–1821)', name_zh='奥斯曼之纳克索斯（1566—1821年）', type='colony', start=1566, end=1821, admin_polity_ids=OTT, native_polity_id=ARC, present_day_codes='GRC',
             certainty=C, source=SRC_AR, note_en='Joseph Nasi\'s duchy through a deputy (1566–1579, X record), then the sanjak of Nakşa Berre, with the Russian occupation of 1770–1774, until the Greek revolution (1821).',
             note_zh='约瑟夫·纳西经代理人治理之公国（1566—1579年，另行记录），继为纳克萨贝雷桑贾克，含1770—1774年俄国占领，至希腊革命（1821年）。'),
        dict(name_en='Ottoman Cephalonia (1479–1500)', name_zh='奥斯曼之凯法利尼亚（1479—1500年）', type='colony', start=1479, end=1500, admin_polity_ids=OTT, native_polity_id=CEF, present_day_codes='GRC',
             certainty=C, source=SRC_TO, note_en='Ottoman rule after the conquest of 1479 (Zakynthos Venetian from 1485), until Venice took Cephalonia (1500; the Venetian Ionian Islands, A0495).', note_zh='1479年征服后之奥斯曼统治（扎金索斯1485年起属威尼斯），至威尼斯取凯法利尼亚（1500年；威尼斯之伊奥尼亚群岛，A0495）。'),
        dict(name_en='Ottoman Rhodes (1522–1912)', name_zh='奥斯曼之罗得岛（1522—1912年）', type='colony', start=1522, end=1912, admin_polity_ids=OTT, native_polity_id=HOS, present_day_codes='GRC',
             certainty=C, source=SRC_H, note_en='The sanjak of Rhodes after the siege of 1522, until the Italian occupation of the Dodecanese (1912; treated with Greece in B23).', note_zh='1522年围城后之罗得桑贾克，至意大利占领多德卡尼斯群岛（1912年；于B23与希腊一并处理）。'),
        dict(name_en='French Malta (1798–1800)', name_zh='法国之马耳他（1798—1800年）', type='military_occupation', start=1798, end=1800, admin_polity_ids=FR1, native_polity_id=HOS, present_day_codes='MLT',
             certainty=C, source=SRC_H, note_en='The French occupation after June 1798, besieged by the Maltese insurgents and the British from September 1798, until the French capitulated (5 September 1800).', note_zh='1798年6月后之法国占领，1798年9月起为马耳他起义者与英军所围，至法军投降（1800年9月5日）。'),
        dict(name_en='British Malta (1800–1964)', name_zh='英国之马耳他（1800—1964年）', type='colony', start=1800, end=1964, admin_polity_ids=GBR, native_polity_id=HOS, present_day_codes='MLT',
             certainty=C, source=SRC_H, note_en='A British protectorate (1800) and crown colony (1813; Treaty of Paris 1814), until independence as the State of Malta (21 September 1964, P01199).', note_zh='英国保护国（1800年）与王室殖民地（1813年；1814年巴黎条约），至以马耳他国独立（1964年9月21日，P01199）。')]:
    AD.append(d.add_administration(**kw))

# ------------------------------------------------------------------ 10. records (exclusions.csv)
XS = []
for name_en, name_zh, s, e, sp, ep, outcome, rel, src, ren, rzh in [
        ('Kingdom of Thessalonica under the Latin regency (1209–1224)', '拉丁摄政下之塞萨洛尼基王国（1209—1224年）', 1209, 1224, '', '', 'i5_v1', LAT, SRC,
         'Tested (S269, screening C077; D6 a): after the Lombard rebellion Emperor Henry made his brother Eustace regent for King Demetrius (1209) and took the southern lordships under his own '
         'suzerainty; the kingdom was then governed by the emperor\'s appointees until Theodore Komnenos Doukas took Thessalonica (1224): an overlord\'s appointee outside the house (I5 V1). '
         'The kingdom of Boniface (1204–1209) is a polity (P02185). Under D6 b this record covers 1204–1224 (i5_v3).',
         '已检验（S269，筛选C077；D6 a）：伦巴第叛乱后皇帝亨利以其弟厄斯塔斯为德米特里乌斯国王之摄政（1209年），并将南方诸领地收归己之宗主权；此后王国由皇帝所派之人治理，至狄奥多尔·科穆宁·杜卡斯取塞萨洛尼基（1224年）：'
         '宗主自家族外所派（I5 V1）。博尼法斯之王国（1204—1209年）为一政体（P02185）。依D6 b本记录涵盖1204—1224年（i5_v3）。'),
        ('Orsini and Angevin counts palatine of Cephalonia and Zakynthos (1185–1357)', '凯法利尼亚与扎金索斯之奥尔西尼家族及安茹家族宫廷伯爵（1185—1357年）', 1185, 1357, CI, '', 'i5_v3', NAP, SRC_TO,
         'Tested (S269, screening C075): Margaritus of Brindisi (1185–1195), the Orsini counts (Matthew 1195 – after 1238 to John II, 1325) and the Angevin princes John of Gravina and Robert of '
         'Taranto (1325–1357) held the islands as vassals of the Sicilian kings, of Venice (1209) and of Achaea (1236), fighting in their overlords\' wars and as pirates; Nicholas and John '
         'Orsini were counts and despots of Epirus at once (1318–1325) (I5 V3). The Tocco county from 1357 is a polity (P02194).',
         '已检验（S269，筛选C075）：布林迪西的马加里图斯（1185—1195年）、奥尔西尼家族伯爵（马泰奥1195年至1238年后，至乔瓦尼二世1325年）及安茹亲王格拉维纳的约翰与塔兰托的罗贝尔（1325—1357年）以西西里诸王、'
         '威尼斯（1209年）与亚该亚（1236年）之封臣身份据有诸岛，参与宗主之战争并为海盗；尼科洛与乔瓦尼·奥尔西尼同时为伯爵与伊庇鲁斯专制君主（1318—1325年）（I5 V3）。1357年起之托科伯国为一政体（P02194）。'),
        ('Lordship of Chios of the Zaccaria (1304–1329)', '扎卡里亚家族之希俄斯领地（1304—1329年）', 1304, 1329, '', '', 'i5_v1', BYZ, SRC,
         'Tested (S269, screening C078; D7 a): Benedetto I Zaccaria took Chios (1304) and Andronikos II granted it to him as a fief for ten years, renewed at five-year intervals (1324 the last); '
         'Martino Zaccaria fought the Turks and was styled "King and Despot of Asia Minor" by the titular Latin emperor (1325), but when he built a fortress without leave Andronikos III '
         'retook the island (1329): an imperial grant held at the emperor\'s renewal (I5 V1). The Genoese Maona from 1346 is X1018.',
         '已检验（S269，筛选C078；D7 a）：贝内代托一世·扎卡里亚取希俄斯（1304年），安德洛尼卡二世以之为十年封地授之，每五年续期（1324年为最后一次）；马蒂诺·扎卡里亚与突厥人作战，名义上之拉丁皇帝称其为'
         '“小亚细亚国王与专制君主”（1325年），然其擅建要塞后安德洛尼卡三世收复该岛（1329年）：依皇帝续期而持有之帝国封授（I5 V1）。1346年起之热那亚马奥纳公司见X1018。'),
        ('Gattilusio lordships of Lesbos, Ainos, Thasos and Lemnos (1355–1462)', '加蒂卢西奥家族之莱斯沃斯、埃诺斯、萨索斯与利姆诺斯领地（1355—1462年）', 1355, 1462, '', '', 'i5_v3', BYZ, SRC,
         'Tested (S269, screening C078; D7 a): John V granted Lesbos to Francesco I Gattilusio as the dowry of his sister Maria (1355); the family, married four times into the Palaiologoi, styled '
         'itself only "lords", put imperial emblems on its coins and served the emperors as their intermediaries in the Aegean, then paid tribute to the sultans; its branches at Ainos '
         '(1376–1456) and on Thasos and Lemnos held of the same overlords. No war or treaty of the lords\' own against their overlords is recorded (I5 V3). Under D7 b Lesbos is a polity 1355–1462.',
         '已检验（S269，筛选C078；D7 a）：约翰五世以莱斯沃斯为其妹玛丽亚之嫁妆授弗朗切斯科一世·加蒂卢西奥（1355年）；该家族四度与帕列奥罗格斯家族联姻，仅自称“领主”，钱币上用帝国徽记，'
         '为皇帝在爱琴海之中间人，后向苏丹纳贡；其埃诺斯支（1376—1456年）及萨索斯、利姆诺斯支亦臣属同一宗主。未见诸领主自行对抗宗主之战争或条约（I5 V3）。依D7 b莱斯沃斯为1355—1462年之政体。'),
        ('Duchy of the Archipelago under Joseph Nasi (1566–1579)', '约瑟夫·纳西治下之爱琴群岛公国（1566—1579年）', 1566, 1579, '', '', 'i5_v1', OTT, SRC_AR,
         'Tested (S269, screening C075): Selim II deposed Giacomo IV Crispo and gave the duchy to his Portuguese Jewish favourite Joseph Nasi, who never visited it and governed through a Spanish '
         'deputy, Francesco Coronello; at his death (1579) the islands became the sanjak of Naxos: a ruler from outside the house appointed by the sultan (I5 V1).',
         '已检验（S269，筛选C075）：塞利姆二世废贾科莫四世·克里斯波，以公国授其葡萄牙犹太宠臣约瑟夫·纳西，后者从未亲临，经西班牙代理人弗朗切斯科·科罗内洛治理；其卒（1579年）时诸岛成为纳克索斯桑贾克：'
         '苏丹自家族外所派之统治者（I5 V1）。'),
        ('Realm of Simeon Uroš in Thessaly and Epirus (1359–1373) and Thessaly to 1393', '西美昂·乌罗什在色萨利与伊庇鲁斯之国（1359—1373年）及至1393年之色萨利', 1359, 1393, '', '', 'defer', SER, SRC_EP,
         'Deferred to S3-G11-B16 (S269): Simeon Uroš, Stefan Dušan\'s half-brother, proclaimed himself emperor (1356) and ruled Thessaly and Epirus from Trikala after Nikephoros II\'s death (1359); '
         'his son John Uroš abdicated (1373) and Alexios Angelos Philanthropenos held Thessaly under Byzantine suzerainty until the Ottoman conquest (1393). Tested with the Serbian successor '
         'lordships in B16.',
         '移至S3-G11-B16（S269）：斯特凡·杜尚之异母弟西美昂·乌罗什自立为皇帝（1356年），尼基弗鲁斯二世卒（1359年）后以特里卡拉统治色萨利与伊庇鲁斯；其子约翰·乌罗什退位（1373年），'
         '阿列克修斯·安格洛斯·菲兰特罗佩诺斯在拜占庭宗主权下据有色萨利，至奥斯曼征服（1393年）。与塞尔维亚继承诸领地一并于B16检验。'),
        ('Albanian lordships of Arta and Angelokastron (1358–1416)', '阿尔塔与安格洛卡斯特隆之阿尔巴尼亚领地（1358—1416年）', 1358, 1416, CI, '', 'defer', EP, SRC_EP,
         'Deferred to S3-G11-B17 (S269): the clans of Pjetër Losha at Arta and Gjin Bua Shpata at Angelokastron, later the Despotate of Arta of the Shpata, held southern Epirus under Simeon Uroš\'s '
         'nominal overlordship until Carlo Tocco took Arta (1416). Tested with the Albanian principalities in B17.',
         '移至S3-G11-B17（S269）：佩特·洛沙氏族据阿尔塔、金·布阿·什帕塔氏族据安格洛卡斯特隆，后为什帕塔家族之阿尔塔专制国，在西美昂·乌罗什名义宗主权下据有伊庇鲁斯南部，至卡洛·托科取阿尔塔（1416年）。'
         '与阿尔巴尼亚诸公国一并于B17检验。'),
        ('Thessaly under the Byzantine sebastokrators (1318–1333)', '拜占庭至尊者治下之色萨利（1318—1333年）', 1318, 1333, '', '', 'i5_v3', BYZ, SRC_EP,
         'Tested (S269, screening C078): after John II Doukas\'s death the magnate Stephen Gabrielopoulos ruled western Thessaly as sebastokrator under Byzantine suzerainty (c. 1318–1332/3), '
         'and other magnates held the north under the emperor until Andronikos III annexed the region (1333): lords pledged to the emperor (I5 V3).',
         '已检验（S269，筛选C078）：约翰二世·杜卡斯卒后，豪强斯特凡·加布里埃洛普洛斯以至尊者身份在拜占庭宗主权下统治色萨利西部（约1318—1332/1333年），其他豪强在皇帝治下据有北部，至安德洛尼卡三世吞并该地区（1333年）：'
         '向皇帝效忠之领主（I5 V3）。'),
        ('John Asen Zaccaria\'s revival of Achaea (1453–1454)', '约翰·亚森·扎卡里亚之亚该亚复兴（1453—1454年）', 1453, 1454, '', '', 'i3', MOR, SRC_AC,
         'Tested (S269): Centurione II\'s son John Asen Zaccaria took the princely title in the Albanian-Greek revolt against the despots Thomas and Demetrios (1453), was recognised by Naples and '
         'Venice and fled when the Ottomans helped the despots crush the revolt (1454): under a year of contested control (I3).',
         '已检验（S269）：琴图廖内二世之子约翰·亚森·扎卡里亚于反专制君主托马斯与德米特里奥斯之阿尔巴尼亚—希腊人叛乱中取亲王头衔（1453年），获那不勒斯与威尼斯承认，奥斯曼助专制君主平叛后出逃（1454年）：'
         '不足一年且有争议之控制（I3）。')]:
    kw = dict(name_en=name_en, name_zh=name_zh, start=str(s), end=str(e), start_precision=sp, end_precision=ep, region_id=SE, outcome=outcome, source=src, reason_en=ren, reason_zh=rzh)
    if rel:
        kw['related_polity_id'] = rel
    XS.append(d.add_exclusion(**kw))

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-23)
for pid_, name, rel_, q, nen, nzh in [
        (KTH, 'Kingdom of Thessalonica', 'same', 'Q325461', 'Snapshots 1206–1226 (33.0 to 16.4 thousand km²; date_check: after 1209 the kingdom is recorded X)', '快照1206—1226年（3.30万至1.64万平方公里；date_check：1209年后王国另行记录）'),
        (GAB, 'Domain of Rhodes', 'same', '', 'Snapshots 1206–1249 (2.17 thousand km²)', '快照1206—1249年（2170平方公里）'),
        (EP, 'Despotate of Epirus', 'same', 'Q187684', 'Snapshots 1206–1343 (108.5 to 18.5 thousand km²); the 1385–1394 snapshot belongs to the Ioannina despotate (P02195)', '快照1206—1343年（10.85万至1.85万平方公里）；1385—1394年之快照属约阿尼纳专制国（P02195）'),
        (IOA, 'Despotate of Epirus', 'part', '', 'The snapshot of 1385–1394 (12.1 thousand km²); the earlier ones are P02187', '1385—1394年之快照（1.21万平方公里）；此前诸快照属P02187'),
        (ACH, 'Principality of Achaea', 'same', 'Q332005', 'Snapshots 1206–1439 (19.8 to 0.25 thousand km²; date_check: the 1431–1439 remnant after the end of 1430, no layer 1279–1293 and 1326–1384)',
         '快照1206—1439年（1.98万至250平方公里；date_check：1430年终止后之1431—1439年残余，1279—1293与1326—1384年无图层）'),
        (ATH, 'Duchy of Athens', 'same', 'Q334714', 'Snapshots 1206–1313 (8.2 to 8.8 thousand km²; date_check: 1311–1313 belongs to the Catalan duchy, P02193)', '快照1206—1313年（8200至8800平方公里；date_check：1311—1313年属加泰罗尼亚公国，P02193）'),
        (CAT, 'Catalan Company', 'same', '', 'Snapshots 1314–1362 (8.2 to 10.3 thousand km²; date_check: no layer 1363–1390)', '快照1314—1362年（8200至1.03万平方公里；date_check：1363—1390年无图层）'),
        (ARC, 'Duchy of the Archipelago', 'same', 'Q777981', 'Snapshots 1210–1313 (1.23 and 0.66 thousand km²; date_check: no layer after 1313)', '快照1210—1313年（1230与660平方公里；date_check：1313年后无图层）'),
        (THS, 'Empire of Thessalonica', 'same', 'Q623151', 'Snapshots 1236–1249 (22.1 and 7.6 thousand km²; date_check: the 1247–1249 years after the Nicaean conquest)', '快照1236—1249年（2.21万与7600平方公里；date_check：尼西亚征服后之1247—1249年）'),
        (TSY, 'Thessaly', 'same', '', 'Snapshots 1272–1332 (14.4 and 14.2 thousand km²; date_check: 1319–1332 after the end in 1318)', '快照1272—1332年（1.44万与1.42万平方公里；date_check：1318年终止后之1319—1332年）'),
        (CEF, 'House of Tocco', 'same', '', 'Snapshots 1363–1414 (1.8 to 2.2 thousand km²; date_check: no layer after 1414)', '快照1363—1414年（1800至2200平方公里；date_check：1414年后无图层）')]:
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
SMW = g('C', 'Local wars of a small state.', '小国之地方战事。')
FEU = g('C', 'A feudal principality with a small court.', '小宫廷之封建君主国。')
AGR = g('C', 'Agrarian economy with some trade.', '农业经济兼有贸易。')
ISL = g('C', 'Island farming, trade and piracy.', '岛屿农业、贸易与海盗。')
LOSS = g('D', 'Defeat and loss of territory.', '战败失地。')
PLG = g('D', 'Plague and depopulation.', '瘟疫与人口减少。')
TRIB = g('D', 'A tributary of a stronger neighbour.', '强邻之纳贡国。')
BYZG = g('C', 'Byzantine court and administration on a small scale.', '小规模之拜占庭式宫廷与行政。')
ORDER = g('B', 'An elected order with chapters, langues and statutes.', '设有总会、语区与章程之选举制修会。')
FORT = g('B', 'Leading fortification of its age.', '同时代领先之筑城术。')
NAVAL = g('B', 'The order\'s galleys against the Turks and corsairs.', '修会桨帆舰对抗突厥与海盗。')
RT = {
  HOS: [CC(g('B', 'Templar estates and Rhodian trade.', '圣殿骑士团地产与罗得岛贸易。'), g('B', 'Conquered Rhodes and joined the capture of Smyrna.', '征服罗得岛并参与攻取士麦那。'), OC, NT, ORDER, ORD),
        CC(g('B', 'Commanderies across Europe and Levant trade.', '遍布欧洲之骑士团分团与黎凡特贸易。'), NAVAL, OC, g('B', 'The castle of Bodrum.', '博德鲁姆城堡。'), g('C', 'Divided by the Western Schism.', '为西方教会分裂所分化。'), PLG),
        CC(g('B', 'Commanderies across Europe and Levant trade.', '遍布欧洲之骑士团分团与黎凡特贸易。'), g('B', 'Repelled the Mamluks (1444) and Mehmed II (1480).', '击退马穆鲁克（1444年）与穆罕默德二世（1480年）。'),
           g('B', 'The Street of the Knights and the grand master\'s palace.', '骑士街与大团长宫。'), FORT, ORDER, ORD),
        CC(g('C', 'A poor island economy at first.', '初期岛屿经济贫弱。'), g('B', 'Held Malta in the Great Siege.', '大围攻中守住马耳他。'), OC, FORT, ORDER, ORD),
        CC(g('B', 'Corsairing, the galleys and Valletta\'s building.', '海上劫掠、桨帆舰与瓦莱塔之营建。'), NAVAL, g('B', 'Caravaggio, Mattia Preti and Saint John\'s.', '卡拉瓦乔、马蒂亚·普雷蒂与圣约翰大教堂。'), FORT, ORDER, ORD),
        CC(g('B', 'Harbour trade and a growing population.', '港口贸易与人口增长。'), g('C', 'Few engagements after 1700.', '1700年后战事稀少。'), g('B', 'Baroque Valletta and the Manoel Theatre.', '巴洛克之瓦莱塔与马诺埃尔剧院。'), NT,
           g('C', 'An absolutist grand master and a declining order.', '专制之大团长与衰落之修会。'), g('C', 'Tensions with the Maltese clergy and nobility.', '与马耳他教士及贵族之紧张。'))],
  KTH: [CC(AGR, g('B', 'Boniface conquered Thessaly and central Greece.', '博尼法斯征服色萨利与希腊中部。'), OC, NT, g('D', 'A regency in revolt against the emperor.', '叛离皇帝之摄政。'), ORD)],
  GAB: [CC(ISL, SMW, OC, NT, g('C', 'A family lordship with its own coins.', '自铸钱币之家族领地。'), ORD)],
  EP: [CC(AGR, g('B', 'Michael I took Thessaly, Durazzo and Corfu.', '米海尔一世取色萨利、都拉佐与科孚。'), OC, NT, BYZG, g('C', 'Refugees from Constantinople.', '君士坦丁堡难民。')),
       CC(AGR, g('B', 'Theodore took Thessalonica and Thrace.', '狄奥多尔取塞萨洛尼基与色雷斯。'), g('B', 'Chomatenos and the Epirote churches.', '霍马特诺斯与伊庇鲁斯诸教堂。'), NT, g('B', 'An imperial court rivalling Nicaea.', '与尼西亚抗衡之帝国宫廷。'), ORD),
       CC(AGR, g('C', 'Defeated at Pelagonia (1259).', '败于佩拉戈尼亚（1259年）。'), g('B', 'The churches of Arta (Parigoritissa).', '阿尔塔诸教堂（帕里戈里蒂萨）。'), NT, BYZG, ORD),
       CC(AGR, SMW, OC, NT, BYZG, ORD), CC(AGR, LOSS, OC, NT, g('C', 'Usurpers balancing Constantinople and Naples.', '周旋于君士坦丁堡与那不勒斯之篡位者。'), ORD),
       CC(AGR, SMW, OC, NT, BYZG, PLG)],
  ACH: [CC(AGR, g('B', 'A small force conquered the Morea.', '少量兵力征服摩里亚。'), OC, NT, FEU, ORD),
        CC(g('B', 'Glarentza\'s trade and mint.', '格拉伦察之贸易与铸币。'), g('B', 'Completed the conquest of the Morea.', '完成征服摩里亚。'), g('B', 'A famous chivalric court.', '著名之骑士宫廷。'), g('B', 'The castles of Chlemoutsi and Mystras.', '克莱穆齐与米斯特拉斯诸城堡。'),
           g('B', 'The Assizes of Romania and a strong parliament.', '罗马尼亚法典与强大之议会。'), ORD),
        CC(AGR, LOSS, OC, NT, FEU, ORD), CC(AGR, SMW, OC, NT, g('C', 'Governed by baillis of absent kings.', '由缺席国王之执事治理。'), ORD),
        CC(AGR, SMW, OC, NT, g('C', 'Princes made and unmade by Naples.', '亲王由那不勒斯废立。'), ORD),
        CC(AGR, SMW, g('B', 'The Chronicle of the Morea.', '《摩里亚编年史》。'), NT, g('C', 'Absent princes and baillis.', '缺席之亲王与执事。'), PLG),
        CC(AGR, SMW, OC, NT, g('D', 'Rule by a mercenary company.', '佣兵团统治。'), ORD),
        CC(AGR, LOSS, OC, NT, FEU, ORD)],
  ATH: [CC(g('B', 'Theban silk.', '底比斯丝绸。'), SMW, OC, NT, FEU, ORD), CC(g('B', 'Theban silk.', '底比斯丝绸。'), g('B', 'Defeated the Byzantines at Neopatras.', '于新帕特拉击败拜占庭人。'), OC, NT, FEU, ORD)],
  ARC: [CC(ISL, SMW, OC, NT, FEU, ORD), CC(ISL, LOSS, OC, NT, FEU, ORD), CC(ISL, SMW, OC, NT, FEU, ORD), CC(ISL, SMW, OC, NT, FEU, ORD), CC(ISL, SMW, OC, NT, FEU, ORD), CC(ISL, TRIB, OC, NT, FEU, ORD)],
  THS: [CC(g('B', 'Thessalonica, the second city of the Greek world.', '塞萨洛尼基，希腊世界之第二城。'), LOSS, OC, NT, g('C', 'A rump empire under a Bulgarian overlord.', '保加利亚宗主下之残余帝国。'), ORD),
        CC(g('B', 'Thessalonica\'s trade.', '塞萨洛尼基之贸易。'), TRIB, OC, NT, BYZG, ORD)],
  TSY: [CC(AGR, g('B', 'Repelled the Byzantine armies.', '击退拜占庭军队。'), OC, NT, BYZG, ORD), CC(AGR, SMW, OC, NT, g('C', 'Regencies and an Athenian protectorate.', '摄政与雅典之保护。'), ORD)],
  CAT: [CC(AGR, g('B', 'The Company that crushed the Frankish chivalry.', '摧毁法兰克骑士之佣兵团。'), OC, NT, g('C', 'Vicars-general and the Company\'s council.', '总代理与佣兵团议会。'), ORD),
        CC(AGR, SMW, OC, NT, g('C', 'Vicars-general of absent kings.', '缺席国王之总代理。'), PLG)],
  CEF: [CC(ISL, SMW, OC, NT, FEU, ORD), CC(ISL, g('B', 'Carlo I conquered Acarnania, Aetolia and Epirus.', '卡洛一世征服阿卡纳尼亚、埃托利亚与伊庇鲁斯。'), g('B', 'The Chronicle of the Tocco.', '《托科编年史》。'), NT, FEU, ORD), CC(ISL, LOSS, OC, NT, FEU, ORD)],
  IOA: [CC(AGR, SMW, g('B', 'Icons and patronage of Thomas and Maria.', '托马斯与玛丽亚之圣像与赞助。'), NT, g('C', 'A lord at war with the Albanian clans.', '与阿尔巴尼亚氏族交战之领主。'), g('D', 'Repression in Ioannina.', '约阿尼纳之镇压。')),
        CC(AGR, SMW, OC, NT, BYZG, ORD), CC(AGR, g('B', 'Carlo I took Arta and reunited Epirus.', '卡洛一世取阿尔塔并重新统一伊庇鲁斯。'), OC, NT, BYZG, ORD), CC(AGR, LOSS, OC, NT, TRIB, ORD)],
  ACC: [CC(AGR, SMW, OC, NT, FEU, ORD), CC(AGR, SMW, OC, NT, g('C', 'A Florentine lordship paying tribute.', '纳贡之佛罗伦萨领主统治。'), ORD), CC(AGR, LOSS, OC, NT, TRIB, ORD)],
  MOR: [CC(AGR, LOSS, g('B', 'Mystras, a centre of the late Byzantine learning.', '米斯特拉斯，晚期拜占庭学术中心。'), NT, g('D', 'Rival despots and revolt.', '对立之专制君主与叛乱。'), ORD)]}
SRC_RT = {HOS: SRC_H, KTH: SRC, GAB: SRC, EP: SRC_EP, ACH: SRC_AC, ATH: SRC_AT, ARC: SRC_AR, THS: SRC_EP, TSY: SRC_EP, CAT: SRC_CA, CEF: SRC_TO, IOA: SRC_TO, ACC: SRC_AI, MOR: SRC}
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
        rate(sid, gr, SRC_RT[pid_])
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
print('rulers: checked', N_SET, 'added', N_ADD, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD[0], '…', AD[-1], '| unions', U_ACH, U_SIC, U_ARA, U_TOC)
