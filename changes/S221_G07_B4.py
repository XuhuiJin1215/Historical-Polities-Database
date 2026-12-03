"""S221 — S3-G07-B4: Lithuania and Livonia, 1207–1701 (East Europe, fourth batch).
Legacy polity checked, re-phased and sourced: the Grand Duchy of Lithuania (P00584).
Adds (S217 screening, R5 a): the Livonian Order with the Sword Brothers (C040), the Archbishopric of Riga and the Bishopric of Dorpat (C042, D3), the Duchy
of Courland and Semigallia (C076).
Tests: the Livonian bishoprics (C042, D3), the Livonian Confederation (C060, D4), Courland's end (D5).
Recorded: the Bishopric of Ösel–Wiek (i5_v3), the Bishopric of Courland (i5_v3), the Bishopric of Reval (i1), the Livonian Confederation (non_polity),
Courland under Swedish occupation and Russian control 1701–1795 (i2_t2).
PROPOSED 2026-11-19 (S221). Report notes/sessions/2026-11-19-S221-G07-B4.md. Template: changes/S220_G07_B3.py.
East Europe Rules R1–R6 a (standards v1.52): R5 a (the Livonian Order a polity; the bishoprics tested singly; the Confederation tested under I5 v1.12).

W11 (revised S199): this script carries the a outcomes only; a chosen b or c is written and tested at application.
Decisions (see the report):
  D1 Livonian Order's start: 'a' 1207 (the partition that gave the Sword Brothers a third of the conquered land; Nominal start: 1202, the brotherhood's
     foundation) | 'b' 1202 (the year of the v1.52 case note).
  D2 Livonian Order's end: 'a' 1561 (the Pacta subiectionis of 28 November; the protection treaty of 1559 pledged castles for Lithuanian help, a defence
     arrangement under the I2 "limits") | 'b' 1559 (the First Treaty of Vilnius as a protectorate, I2 T1).
  D3 Livonian bishoprics (C042): 'a' the Archbishopric of Riga (1207–1561) and the Bishopric of Dorpat (1224–1558) added; Ösel–Wiek and Courland i5_v3,
     Reval i1 | 'b' Ösel–Wiek added as well (1228–1560) | 'c' all recorded (the Order's military supremacy: territorial sovereignty "only formal").
  D4 Livonian Confederation (C060): 'a' non_polity (no standing common organ; the Landtag met irregularly and decided by the estates' consent; the members made
     separate treaties and submissions) | 'b' a polity 1435–1561 with the members linked member_of.
  D5 Courland's end (C076): 'a' 1701 (Swedish occupation 1701–1709; afterwards Russia's resident ran the duchy (1712–1728), Russia expelled the elected
     Maurice of Saxony (1727) and imposed Biron (1737); Nominal end: 1795) | 'b' 1737 (Biron, Russia's nominee: the S216 D1 reading) | 'c' 1795.
  D6 Courland 1658–1660: 'a' a gap (the Swedes occupied the duchy and held Duke Jacob, his family and court captive until the Peace of Oliva) | 'b' no gap.

Run from the repo root:  python changes/S221_G07_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S221')
DATE = '2026-11-19'
W = 'enwiki'
R_ = 'ruwiki'
WR = 'enwiki;ruwiki'
RW = 'ruwiki;enwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
LIT = 'P00584'
LEG = [LIT]
DEN, POL, SWE, GH, TEU, MOS, PRU, PLC, PLT, NOV, PSK, SMO, HRE = ('P00409', 'P00430', 'P00432', 'P00573', 'P00575', 'P00600', 'P00780', 'P00804', 'P00413',
                                                                  'P00525', 'P00651', 'P00482', 'P00338')
TAG = ('S3-G07-B4 (S221): ', 'S3-G07-B4（S221）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

BRIT_SWO, BRIT_COU, BRIT_LIT, EOU_LIT, TAC_LIT, TAC_LIV, TAC_PB, LTS_1701, WS_LAT, BEL_DOR, SPB_LIV, ZFO_CHP, ADW_RIG = (
    'brit_brothers_sword', 'brit_courland', 'brit_lithuania_history', 'eou_lithuanian_ruthenian_state', 'tacitus_lithuania', 'tacitus_livonia',
    'tacitus_livonian_princebishops', 'lituanistika_courland_1701', 'worldstatesmen_latvia', 'belnauka_dorpat_tribute', 'spbu_livonia_memory',
    'zfo_chapters_courland_riga', 'adw_residenzstaedte_riga')
for args in [
        (BRIT_SWO, 'Encyclopaedia Britannica, "Order of the Brothers of the Sword" (read through search extracts)', 'https://www.britannica.com/topic/Order-of-the-Brothers-of-the-Sword', DATE,
         'Search extracts: founded in 1202 by Albert von Buxhoeveden, the third bishop of Livonia, with the pope\'s permission, as a permanent military body in Livonia; '
         'it conquered and Christianised Livonia between 1202 and 1237; made a branch of the Teutonic Order in 1237 under a Landmeister of Livonia; ruled the region as an '
         'autonomous order again from 1525; Livonia was divided and the order dissolved in 1561.'),
        (BRIT_COU, 'Encyclopaedia Britannica, "Courland" (read through search extracts)', 'https://www.britannica.com/place/Courland', DATE,
         'Search extracts: in 1561 the Livonian Knights dissolved their order and combined Courland and Semigallia (conquered about 1290) into the duchy of Courland, '
         'a Polish fief; Russia\'s influence increased; when the last Kettler duke died (1737) Russia\'s nominee Ernst Johann von Biron was elected; a period of '
         'Russian-sponsored Saxon rule followed (1740–63); in 1795, at the Third Partition of Poland, the duchy was incorporated into the Russian Empire.'),
        (BRIT_LIT, 'Encyclopaedia Britannica, "Lithuania: History" (read through a search extract)', 'https://www.britannica.com/place/Lithuania/History', DATE,
         'Search extract: on 1 July 1569 a common Polish-Lithuanian parliament meeting in Lublin transformed the loose personal union of the two states into a '
         'Commonwealth of Two Peoples; under the union Lithuania officially remained a distinct state.'),
        (EOU_LIT, 'Encyclopedia of Ukraine, "Lithuanian-Ruthenian state" (read through a search extract)', 'https://www.encyclopediaofukraine.com/pages%5CL%5CI%5CLithuanian6Ruthenianstate.htm', DATE,
         'Search extract: Lithuania began to encroach on Ukrainian and Belarusian territories during the reign of its founder, Mindaugas (1236–63); in spite of strong '
         'Lithuanian opposition the union of the two states in the Polish Commonwealth was proclaimed in Lublin (1569).'),
        (TAC_LIT, 'Martinsson, Ö., Tacitus Historical Atlas, "Grand Princes of Lithuania" (tacitus.nu)', 'https://tacitus.nu/historical-atlas/regents/baltic/lithuania.htm', DATE,
         'Ruler list read through the web fetch tool: Mindaugas 1238–1263 (crowned 1253), Treniota 1263–1264, Vaišalgas 1264–1267, Švarnas 1267–1269, Traidenis 1269–1281, '
         'Daumantas 1281–1285, Butigeidis 1285–1291, Butvydas 1291–1295, Vytenis 1295–1316, Gediminas 1316–1341, Jaunutis 1341–1345, Algirdas 1345–1377, Jogaila 1377–1381, '
         'Kęstutis 1381–1382, Jogaila 1382–1392, Skirgaila (regent) 1387–1392, Vytautas 1392–1430, Švitrigaila 1430–1432, Žygimantas Kęstutaitis 1432–1440, Kazimieras '
         '1440–1492, Aleksandras 1492–1506, Žygimantas the Old 1506–1548, Žygimantas Augustas 1544–1572.'),
        (TAC_LIV, 'Martinsson, Ö., Tacitus Historical Atlas, "Livonia" (tacitus.nu)', 'https://www.tacitus.nu/historical-atlas/regents/baltic/livonia.htm', DATE,
         'Master lists read through the web fetch tool: the Sword Brethren (Vinno von Rohrbach 1207–1209, Volkwin 1209–1236) and the 52 masters of the Livonian Order '
         'from Hermann Balk (1237) to Gotthard Kettler (1559–1561), including Georg von Eichstädt (1261), Andreas von Westfalen (1270), Gerhard von Katzenelnbogen '
         '(1279–1280), Mangold von Sternberg (1281–1282) and Johann von Ohle (1388–1389).'),
        (TAC_PB, 'Martinsson, Ö., Tacitus Historical Atlas, "Livonian Prince Bishoprics" (tacitus.nu)', 'https://tacitus.nu/historical-atlas/regents/baltic/princebishops.htm', DATE,
         'Bishop lists read through the web fetch tool for Riga (to Wilhelm von Brandenburg 1539–1562, with Stephan Gruber 1480–1483), Dorpat (Hermann von Buxhövden '
         '1220–1247 to Hermann II Wesel 1554–1558), Ösel-Wiek (Gottfried 1228–1229 to Johann V von Münchhausen 1542–1559) and Courland (Engelbrecht 1234–1249 to '
         'Johann IV von Münchhausen 1540–1560).'),
        (LTS_1701, 'Lituanistika database, article on the Courland–Lithuania border in the Great Northern War, 1701–1703 (read through a search extract)', 'https://www.lituanistika.lt/content/99561', DATE,
         'Search extract: the Swedes occupied Courland in summer 1701; warfare in the border area continued almost uninterruptedly from the summer of 1701 to the end of '
         '1709; the Swedish governor Karl Magnus Stuart left Courland in the spring of 1703.'),
        (WS_LAT, 'WorldStatesmen.org, "Latvia" (read through a search extract)', 'https://worldstatesmen.org/Latvia.htm', DATE,
         'Search extract: Aug 1701 – Sep 1709 Courland and Semigallia occupied by Sweden and Russia.'),
        (BEL_DOR, 'Vesci NAN Belarusi (humanities series), article on the "Dorpat tribute" (vestihum.belnauka.by; read through search extracts)', 'https://vestihum.belnauka.by/jour/article/download/533/510', DATE,
         'Search extracts: the treaty of 1474 between Pskov and the bishop of Dorpat; the Pskov Third Chronicle mentions an earlier treaty of 1463 with a duty owed by the '
         'bishop of Dorpat to the grand princes; in 1554 the offers of the Livonian envoys could be seen as the tribute proposal from the Dorpat territories.'),
        (SPB_LIV, 'Selart, A., "Historical memory as a cause of conflict in medieval Livonia", Vestnik of Saint Petersburg University, History (dspace.spbu.ru; read through a search extract)',
         'https://dspace.spbu.ru/bitstream/11701/16433/1/1014-1030.pdf', DATE,
         'Search extract: the territorial lords of medieval Livonia were the archbishop of Riga, the bishops of Tartu (Dorpat), Osilia and Curonia, and the Livonian branch '
         'of the Teutonic Order; the bishop of Tallinn (Reval) did not possess territorial lordship; the conflict between the Order and the archbishopric gave rise to '
         'judicial proceedings at the curia and alliances with foreign powers.'),
        (ZFO_CHP, '"Die Domkapitel von Kurland und Riga. Ein Beitrag zum Inkorporationsbegriff im Deutschen Orden", Zeitschrift für Ostmitteleuropa-Forschung (read through a search extract)',
         'https://www.zfo-online.de/portal/zfo/article/view/11391', DATE,
         'Search extract: the cathedral chapters of Courland and Riga are called incorporated into the Teutonic Order in the literature, but there were hardly any '
         'institutional connections with the Livonian branch and no duty of obedience of the canons towards the Order\'s superiors.'),
        (ADW_RIG, 'Akademie der Wissenschaften zu Göttingen, Residenzstädte handbook, "Riga" (read through a search extract)', 'https://adw-goe.de/fileadmin/forschungsprojekte/resikom/dokumente/pdfs/HBI/C_5_Riga.pdf', DATE,
         'Search extract: the master of the Order resided in the Order\'s castle at Riga until 1470; Fellin and from 1484 Wenden took over the residence function.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(),
               note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-19)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.kernave', 'Kernavė', '克尔纳韦', 'Kernavė, Lithuania', '立陶宛克尔纳韦', 'LTU', '54.883', '24.85', 'Q215315',
         'The first known residence of the grand dukes (attested 1279)', '大公之最早已知驻地（1279年见于记载）'),
        ('place.trakai', 'Trakai', '特拉凯', 'Trakai, Lithuania', '立陶宛特拉凯', 'LTU', '54.633', '24.933', 'Q191015',
         'Seat of Gediminas before Vilnius and of the Kęstutis line', '格迪米纳斯迁维尔纽斯前之驻地，凯斯图蒂斯一系之驻地'),
        ('place.cesis', 'Wenden', '文登', 'Cēsis, Latvia', '拉脱维亚采西斯', 'LVA', '57.317', '25.267', 'Q107582',
         'Wenden castle, headquarters of the Sword Brothers and residence of the Livonian masters from 1484', '文登城堡，宝剑骑士团总部，1484年起为立窝尼亚团长驻地'),
        ('place.viljandi', 'Fellin', '费林', 'Viljandi, Estonia', '爱沙尼亚维尔扬迪', 'EST', '58.367', '25.6', 'Q44840',
         'Fellin castle, residence of the Livonian masters 1470–1484', '费林城堡，1470—1484年为立窝尼亚团长驻地'),
        ('place.jelgava', 'Mitau', '米陶', 'Jelgava, Latvia', '拉脱维亚叶尔加瓦', 'LVA', '56.648', '23.714', 'Q179830',
         'Capital of the dukes of Courland', '库尔兰诸公爵之都'),
        ('place.kuldiga', 'Goldingen', '戈尔丁根', 'Kuldīga, Latvia', '拉脱维亚库尔迪加', 'LVA', '56.967', '21.967', 'Q155281',
         'Residence of Duke Wilhelm of Courland (1596–1616)', '库尔兰公爵威廉之驻地（1596—1616年）'),
        ('place.tartu', 'Dorpat', '多尔帕特', 'Tartu, Estonia', '爱沙尼亚塔尔图', 'EST', '58.38', '26.723', 'Q13972',
         'Seat of the bishops of Dorpat (1224–1558)', '多尔帕特主教之驻地（1224—1558年）'),
        ('place.koknese', 'Kokenhusen', '科肯胡森', 'Koknese, Latvia', '拉脱维亚科克内塞', 'LVA', '56.638', '25.418', 'Q3744576',
         'Kokenhusen castle, a residence of the archbishops of Riga', '科肯胡森城堡，里加大主教驻地之一'),
        ('place.rauna', 'Ronneburg', '龙内堡', 'Rauna, Latvia', '拉脱维亚劳纳', 'LVA', '57.33', '25.612', 'Q7296224',
         'Ronneburg castle, the archbishops\' capital from 1420', '龙内堡城堡，1420年起为大主教之都')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W,
               note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.vilnius', '54.687', '25.28', 'Q216'), ('place.riga', '56.949', '24.106', 'Q1773')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S221)')
d.add_term('religions', id='rel.baltic_paganism', en='Baltic Paganism', zh='波罗的多神教', parent='rel.european_pre_christian', level='tradition', wikidata='Q838074',
           note_en='The polytheism of the Lithuanians and the other Balts (Perkūnas), the state religion of Lithuania until 1387', note_zh='立陶宛人及其他波罗的人之多神教（佩尔库纳斯），1387年前为立陶宛国教',
           source=W)
d.add_term('languages', id='lang.middle_low_german', en='Middle Low German', zh='中古低地德语', parent='lang.germanic', level='language', iso639_3='gml', glottocode='midd1318',
           wikidata='Q506286', note_en='The language of the Hanseatic towns and of the Livonian administration', note_zh='汉萨诸城与立窝尼亚行政之语言', source=W)
d.add_term('titles', id='title.order_master', en='Master', zh='团长', gender='n', source=W, rank_note='',
           note_en='Master of a military order in a province (the Sword Brothers; the Livonian Landmeister of the Teutonic Order), elected for life by the chapter (an office: A.4)',
           note_zh='骑士团某一省区之团长（宝剑骑士团；条顿骑士团之立窝尼亚区团长），由团员大会终身选任（官职：A.4）')
d.add_term('titles', id='title.prince_archbishop', en='Prince-Archbishop', zh='亲王大主教', gender='m', source=W, rank_note='',
           note_en='An archbishop who was also the temporal ruler of his see\'s territory (Riga)', note_zh='兼为其教区领土世俗统治者之大主教（里加）')

# ------------------------------------------------------------------ 1. adds
# --- Livonian Order with the Sword Brothers (C040; R5 a, D1 a, D2 a)
LO_EN = ('S217 C040 (R5 a). The military order of Livonia: the Brothers of the Sword (Fratres militiae Christi de Livonia), founded at Riga by Bishop Albert in 1202 and '
         'confirmed by Innocent III (1204, 1210), and from 1237 the Livonian branch of the Teutonic Order, whose master was elected by the Livonian chapter and confirmed by the '
         'grand master (investiture: R5 a). Starts in 1207, when Albert granted the brothers a third of the conquered land (confirmed by the bull of 20 October 1210): before that '
         'they garrisoned the bishop\'s castles without land of their own (enwiki; ruwiki; D1 a). Nominal start: 1202 (the brotherhood founded as the bishop\'s militia). The '
         'brothers conquered the Livs, Latgalians and southern Estonia (to 1224) and Courland (1230) but lost at Saule (1236) and were merged into the Teutonic Order (12 May 1237; '
         'Treaty of Stensby 1238). The Livonian Order completed the conquest of Courland and Semigallia (1290), defeated Riga and its archbishop in the civil war of 1297–1330, '
         'bought northern Estonia from Denmark (1346), fought Lithuania, Novgorod and Pskov on its own account, and after the secularisation of Prussia (1525) was an autonomous '
         'order whose master Plettenberg was a prince of the Empire. Ends in 1561: after Ergeme (1560) Gotthard Kettler and the estates submitted to Sigismund II Augustus by the '
         'Pacta subiectionis (Vilnius, 28 November 1561); the Order was dissolved, its southern lands became the Duchy of Courland and the rest the Duchy of Livonia under '
         'Lithuania (D2 a: the protection treaty of 31 August 1559 pledged castles for Lithuanian help, a defence arrangement, I2 "limits"). Nominal end: 1562 (Kettler '
         'surrendered the cross and seals at Riga, 5 March). '
         + T_A[0] + '1207–1210 (the Livonian Chronicle of Henry, written c. 1227, and the bull of 1210).')
LO_ZH = ('S217 C040（R5 a）。立窝尼亚之骑士团：宝剑骑士团（立窝尼亚基督骑士团），1202年由主教阿尔伯特于里加创立，经英诺森三世确认（1204、1210年）；1237年起为条顿骑士团之立窝尼亚分支，'
         '其团长由立窝尼亚团员大会选出，经大团长确认（授职：R5 a）。以1207年为始：是年阿尔伯特授骑士团以所征服土地之三分之一（1210年10月20日教皇诏书确认）；此前骑士团仅为主教戍守城堡而无自有土地'
         '（英文维基；俄文维基；D1 a）。名义起始：1202年（作为主教之民兵创立）。骑士团征服利沃人、拉特加莱人与南爱沙尼亚（至1224年）及库尔兰（1230年），然败于绍莱（1236年），并入条顿骑士团'
         '（1237年5月12日；1238年斯滕斯比条约）。立窝尼亚骑士团完成征服库尔兰与瑟米加利亚（1290年），于1297—1330年内战中击败里加及其大主教，向丹麦购得北爱沙尼亚（1346年），'
         '自行与立陶宛、诺夫哥罗德及普斯科夫交战；普鲁士世俗化（1525年）后为自治之骑士团，团长普莱滕贝格为帝国诸侯。1561年终：埃尔格梅之战（1560年）后，戈特哈德·克特勒与诸等级依'
         '《臣服条约》（维尔纽斯，1561年11月28日）臣服于齐格蒙特二世·奥古斯特；骑士团解散，其南部土地成为库尔兰公国，其余成为立陶宛治下之立窝尼亚公国'
         '（D2 a：1559年8月31日之保护条约以抵押城堡换取立陶宛援助，属防御安排，即I2之“限制”）。名义终止：1562年（3月5日克特勒于里加交出十字与印信）。'
         + T_A[1] + '1207—1210年（约1227年写成之亨利《立窝尼亚编年史》与1210年诏书）。')
ORD = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'LVA;EST', 'name_en': 'Livonian Order', 'name_zh': '立窝尼亚骑士团',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Livonian Order', 'wikidata': 'Q29140',
                           'founder_en': 'Albert of Riga', 'founder_zh': '里加的阿尔伯特'},
                   spans=[SP(1207, 1561, WR + ';' + BRIT_SWO, LO_EN, LO_ZH, sp='exact', ep='exact')],
                   phases=[P(1207, 1237, 'The Sword Brothers', '宝剑骑士团',
                             'From the partition of 1207: the conquest of the Livs, Latgalians and southern Estonia, the seizure of Danish Estonia (1225–1227) and Courland (1230), until Saule (1236) and the merger (1237).',
                             '自1207年分地起：征服利沃人、拉特加莱人与南爱沙尼亚，夺取丹麦之爱沙尼亚（1225—1227年）与库尔兰（1230年），至绍莱之战（1236年）与合并（1237年）止。'),
                           P(1237, 1290, 'Conquest of Courland and Semigallia', '征服库尔兰与瑟米加利亚',
                             'From the merger into the Teutonic Order (1237): the Ice (1242), Durbe (1260) and the Curonian and Semigallian risings, until the conquest of Semigallia (1290).',
                             '自并入条顿骑士团（1237年）起：冰上之战（1242年）、杜尔贝之战（1260年）与库尔人及瑟米加利亚人之起事，至征服瑟米加利亚（1290年）止。'),
                           P(1290, 1346, 'The war with Riga', '与里加之战',
                             'From the end of the conquest (1290): Turaida (1298), the civil war with the city and archbishop of Riga and their Lithuanian allies, Riga\'s surrender (1330), until the purchase of Estonia (1346).',
                             '自征服完成（1290年）起：图拉伊达之战（1298年），与里加城及大主教及其立陶宛盟友之内战，里加投降（1330年），至购得爱沙尼亚（1346年）止。'),
                           P(1346, 1435, 'Order of Livonia and Estonia', '立窝尼亚与爱沙尼亚之骑士团',
                             'From the purchase of northern Estonia (1346): the Lithuanian and Pskov wars, neutrality at Grunwald (1410), the Landtag (1419), until the defeat at Wiłkomierz (1435).',
                             '自购得北爱沙尼亚（1346年）起：立陶宛与普斯科夫诸战，格伦瓦尔德之战中立（1410年），邦议会（1419年），至维尔科梅日之败（1435年）止。'),
                           P(1435, 1525, 'The Confederation era', '联邦时代',
                             'From the Walk agreement (1435): the Muscovite wars (1480–1481, 1501–1503) and Plettenberg\'s victory at Smolino (1502), until the secularisation of Prussia (1525).',
                             '自瓦尔克协定（1435年）起：对莫斯科诸战（1480—1481、1501—1503年）与普莱滕贝格之斯莫利诺大捷（1502年），至普鲁士世俗化（1525年）止。'),
                           P(1525, 1561, 'Autonomous order and the Livonian War', '自治骑士团与立窝尼亚战争',
                             'From the secularisation of Prussia (1525): Plettenberg prince of the Empire, the Reformation, Pozvol (1557), the Livonian War and Ergeme (1560), until the Union of Vilnius (1561).',
                             '自普鲁士世俗化（1525年）起：普莱滕贝格为帝国诸侯，宗教改革，波兹沃尔条约（1557年），立窝尼亚战争与埃尔格梅之战（1560年），至维尔纽斯联合（1561年）止。')],
                   ratings={}, source=WR + ';' + BRIT_SWO, reason_en=TAG[0] + 'S217 C040 (R5 a; D1 a, D2 a)')

# --- Archbishopric of Riga (C042; D3 a)
RI_EN = ('S217 C042 (tested; R5 a, D3 a). The prince-bishopric of the bishops (from 1255 archbishops) of Riga, the largest ecclesiastical state of Livonia (about 18,400 km²), '
         'ruled by the bishop with the cathedral chapter and, from 1432, a council of six canons and six vassals. Starts in 1207, when Philip of Swabia enfeoffed Bishop Albert with '
         'Livonia as a principality of the Empire (2 February 1207) and Albert divided the conquered land with the Sword Brothers. Nominal start: 1186 (Meinhard\'s mission at Üxküll). '
         'Raised to an archbishopric (1255), with Dorpat, Ösel–Wiek and Courland as suffragans. It passes I1 and V1–V3 on its own account (D3 a): its bishops were elected by the '
         'chapter or provided by the pope, it had its own vassals, castles and coinage, and it made war and alliances against the Order (with the city of Riga and Lithuania in '
         '1297–1330, and in 1479–1491) and appealed to the curia and the Empire (Selart). Disputed: after the Order\'s victory (1330) the archbishops lived at Avignon for decades; the '
         'Order had its member Johannes von Wallenrode provided as archbishop (1393) and the chapter bound to its rule (1397–1426, again 1451); the "incorporation" carried no duty of '
         'obedience to the Order (ZfO); the Order held the archbishopric\'s castles during the vacancy of 1479–1484. Ends in 1561: Archbishop Wilhelm of Brandenburg submitted with the '
         'Order to Sigismund II Augustus (Vilnius, 28 November) and the see was secularised. Nominal end: 1563 (Wilhelm\'s death). '
         + T_A[0] + '1207 (Philip\'s enfeoffment; the Livonian Chronicle of Henry).')
RI_ZH = ('S217 C042（经检验；R5 a，D3 a）。里加主教（1255年起为大主教）之亲王主教国，立窝尼亚最大之教会国家（约18,400平方公里），由主教偕主教座堂教士团统治，1432年起另设由六名教士与六名附庸组成之议会。'
         '以1207年为始：是年施瓦本的菲利普以立窝尼亚为帝国公国封授主教阿尔伯特（1207年2月2日），阿尔伯特与宝剑骑士团分割所征服之土地。名义起始：1186年（迈因哈德于于克斯屈尔传教）。'
         '升为大主教区（1255年），以多尔帕特、厄塞尔—维克与库尔兰为属教区。其自身符合I1与V1—V3（D3 a）：其主教由教士团选出或由教皇委任，自有附庸、城堡与铸币，并与骑士团交战结盟'
         '（1297—1330年联合里加城与立陶宛，1479—1491年再战），上诉于教廷与帝国（塞拉特）。有争议：骑士团获胜（1330年）后历任大主教居阿维尼翁数十年；骑士团使其成员约翰内斯·冯·瓦伦罗德受委为大主教（1393年），'
         '并令教士团遵其会规（1397—1426年，1451年再行）；此“并入”并无服从骑士团之义务（《东中欧研究杂志》）；1479—1484年空缺期间骑士团据有大主教区之城堡。1561年终：大主教勃兰登堡的威廉与骑士团同臣服于'
         '齐格蒙特二世·奥古斯特（维尔纽斯，11月28日），教区世俗化。名义终止：1563年（威廉卒）。' + T_A[1] + '1207年（菲利普之封授；亨利《立窝尼亚编年史》）。')
RIG = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'LVA', 'name_en': 'Archbishopric of Riga', 'name_zh': '里加大主教区',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Archbishopric of Riga', 'wikidata': 'Q15471939',
                           'founder_en': 'Albert of Riga', 'founder_zh': '里加的阿尔伯特'},
                   spans=[SP(1207, 1561, WR + ';' + SPB_LIV + ';' + ZFO_CHP, RI_EN, RI_ZH, cert='disputed', sp='exact', ep='exact')],
                   phases=[P(1207, 1255, 'Bishopric of Riga', '里加主教区',
                             'From Albert\'s enfeoffment (1207): the conquest of Livonia with the Sword Brothers, Albert\'s death (1229) and Nikolaus von Nauen, until the archbishopric (1255).',
                             '自阿尔伯特受封（1207年）起：与宝剑骑士团共同征服立窝尼亚，阿尔伯特卒（1229年）与尼古劳斯·冯·瑙恩，至升为大主教区（1255年）止。'),
                           P(1255, 1330, 'Archbishopric and the civil war', '大主教区与内战',
                             'From the elevation (1255): Albert Suerbeer captured by the Order (1269), the war of the city and archbishop with the Order (1297–1330) and their Lithuanian alliance, until Riga\'s surrender (1330).',
                             '自升格（1255年）起：阿尔伯特·苏尔比尔为骑士团所俘（1269年），城市与大主教对骑士团之战（1297—1330年）及其与立陶宛之同盟，至里加投降（1330年）止。'),
                           P(1330, 1393, 'The archbishops at Avignon', '驻阿维尼翁之大主教',
                             'From the Order\'s victory (1330): the archbishops at the papal court, the return of the castles (1332–1335), the papal grant of Riga (1360) and the War of the White Robes (1373), until 1393.',
                             '自骑士团获胜（1330年）起：大主教居于教廷，城堡归还（1332—1335年），教皇授以里加（1360年），白袍之战（1373年），至1393年止。'),
                           P(1393, 1452, 'Archbishops from the Order', '出自骑士团之大主教',
                             'From Wallenrode\'s provision (1393): the chapter under the Order\'s rule, its return to the Augustinian rule (1426), the council of 1432, until the Treaty of Kirchholm (1452).',
                             '自瓦伦罗德受委（1393年）起：教士团遵骑士团会规，复归奥古斯丁会规（1426年），1432年之议会，至基尔希霍尔姆条约（1452年）止。'),
                           P(1452, 1561, 'Condominium, conflict and Reformation', '共治、冲突与宗教改革',
                             'From the Kirchholm condominium over Riga (1452): the Order\'s seizure of the castles (1479–1484), the Reformation in Riga, the coadjutor feud (1556–1557), until the submission to Lithuania (1561).',
                             '自基尔希霍尔姆对里加之共治（1452年）起：骑士团夺取城堡（1479—1484年），里加宗教改革，助理主教之争（1556—1557年），至臣服立陶宛（1561年）止。')],
                   ratings={}, source=WR + ';' + SPB_LIV, reason_en=TAG[0] + 'S217 C042 (D3 a: own wars and alliances against the Order)')

# --- Bishopric of Dorpat (C042; D3 a)
DO_EN = ('S217 C042 (tested; R5 a, D3 a). The prince-bishopric of Dorpat in south-eastern Estonia (about 9,600 km²), founded on the Ugaunian lands. Starts in 1224, when Bishop '
         'Hermann of Leal, Albert\'s brother, took Dorpat (Yuryev) after its siege and made it his seat; Henry (VII) enfeoffed him with the regalia as a prince of the Empire (6 November '
         '1225). Nominal start: 1211 (the Estonian bishopric of Leal). Its bishops were elected by the chapter; it had its own vassals, castles (Odenpäh, Kirrumpäh, Neuhausen) and '
         'coinage, and acted on its own account (D3 a): it fought the Order (Bishop Damerow\'s coalition with Lithuania and the Victual Brothers, and the Order\'s failed invasion of '
         '1379), and it fought and treated with Pskov and Novgorod (the treaties of 1463 and 1474 and the "Dorpat tribute" they named; enwiki; ruwiki; Vesci NAN Belarusi). Ends in '
         '1558, when Russian troops took Dorpat (18 July) after Ivan IV\'s demand for the tribute, and the bishop was carried off to Russia. '
         + T_A[0] + '1225 (Henry (VII)\'s enfeoffment of Bishop Hermann; the Livonian Chronicle of Henry).')
DO_ZH = ('S217 C042（经检验；R5 a，D3 a）。爱沙尼亚东南部之多尔帕特亲王主教国（约9,600平方公里），建于乌甘迪人之地。以1224年为始：是年阿尔伯特之弟、莱亚尔主教赫尔曼围攻后取多尔帕特（尤里耶夫），以为驻地；'
         '德意志国王亨利（七世）授以王权标志，封为帝国诸侯（1225年11月6日）。名义起始：1211年（爱沙尼亚之莱亚尔主教区）。其主教由教士团选出；自有附庸、城堡（奥登佩、基鲁姆佩、诺伊豪森）与铸币，并自主对外行动（D3 a）：'
         '与骑士团交战（达梅罗主教联合立陶宛与食物兄弟海盗，1379年骑士团入侵未果），并与普斯科夫及诺夫哥罗德交战订约（1463与1474年条约及其所载“尤里耶夫贡赋”；英文维基；俄文维基；《白俄罗斯国家科学院通报》）。'
         '1558年终：伊凡四世索贡后俄军攻取多尔帕特（7月18日），主教被押往俄国。' + T_A[1] + '1225年（亨利（七世）之封授主教赫尔曼；亨利《立窝尼亚编年史》）。')
DOR = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'EST', 'name_en': 'Bishopric of Dorpat', 'name_zh': '多尔帕特主教区',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Bishopric of Dorpat', 'wikidata': 'Q389360',
                           'founder_en': 'Hermann of Dorpat', 'founder_zh': '多尔帕特的赫尔曼'},
                   spans=[SP(1224, 1558, WR + ';' + BEL_DOR + ';' + SPB_LIV, DO_EN, DO_ZH, sp='exact', ep='exact')],
                   phases=[P(1224, 1379, 'Bishopric on the Russian frontier', '俄罗斯边境之主教区',
                             'From the taking of Dorpat (1224): the Ice (1242), the Hanseatic trade of Dorpat, the wars and truces with Novgorod and Pskov, until the Order\'s invasion (1379).',
                             '自取多尔帕特（1224年）起：冰上之战（1242年），多尔帕特之汉萨贸易，与诺夫哥罗德及普斯科夫之战与休战，至骑士团入侵（1379年）止。'),
                           P(1379, 1463, 'Damerow and the Pskov wars', '达梅罗与普斯科夫诸战',
                             'From the Order\'s failed invasion (1379): Damerow\'s coalition, the Pskov and Novgorod raids (1417), Vytautas as protector, the war of 1459–1463, until the treaty with Pskov (1463).',
                             '自骑士团入侵未果（1379年）起：达梅罗之联盟，普斯科夫与诺夫哥罗德之劫掠（1417年），维陶塔斯为保护者，1459—1463年之战，至与普斯科夫之条约（1463年）止。'),
                           P(1463, 1558, 'The Dorpat tribute', '尤里耶夫贡赋',
                             'From the treaty of 1463: the Pskov trade treaty (1474), the Muscovite wars (1480–1481, 1501–1503), the Reformation, until the Russian capture of Dorpat (1558).',
                             '自1463年条约起：与普斯科夫之贸易条约（1474年），对莫斯科诸战（1480—1481、1501—1503年），宗教改革，至俄军攻取多尔帕特（1558年）止。')],
                   ratings={}, source=WR + ';' + BEL_DOR, reason_en=TAG[0] + 'S217 C042 (D3 a: own wars and treaties with Pskov and Novgorod)')

# --- Duchy of Courland and Semigallia (C076; D5 a, D6 a)
CO_EN = ('S217 C076. The secular duchy of the Kettlers between the Daugava and the Baltic, a fief of the grand duke of Lithuania (1561) and from 1569 of the Polish crown, with its own '
         'diet (Landtag) at Mitau, four high councillors (Oberräte), army, coinage and diplomacy. Starts in 1561, when Gotthard Kettler, the last master of the Livonian Order, received '
         'Courland and Semigallia as a hereditary duchy by the Pacta subiectionis (28 November 1561; Britannica). The overlord\'s choices within the house are investiture: the Polish '
         'commission deposed Duke Wilhelm (1616) and left the duchy to his brother Friedrich. Under Jacob (1642–1682) Courland had a merchant fleet, ironworks and colonies on the Gambia '
         '(1651) and Tobago (1654). Ends in 1658: the Swedes took Mitau (10 October) and held Jacob, his family and court captive. '
         + T_A[0] + '1561 (the Pacta subiectionis and the Privilegium Sigismundi Augusti).')
CO_ZH = ('S217 C076。克特勒家族于道加瓦河与波罗的海之间之世俗公国，为立陶宛大公（1561年）、1569年起为波兰王室之封地，自有米陶之邦议会、四名高级顾问（上议官）、军队、铸币与外交。以1561年为始：'
         '是年立窝尼亚骑士团末任团长戈特哈德·克特勒依《臣服条约》（1561年11月28日；大英百科）受封库尔兰与瑟米加利亚为世袭公国。宗主于王室内部之择立属授职：波兰委员会废黜威廉公爵（1616年），以公国归其兄弗里德里希。'
         '雅各布（1642—1682年）在位时，库尔兰拥有商船队、铁厂及冈比亚河（1651年）与多巴哥（1654年）之殖民地。1658年终：瑞典人取米陶（10月10日），俘雅各布及其家眷与宫廷。'
         + T_A[1] + '1561年（《臣服条约》与《齐格蒙特·奥古斯特特权状》）。')
CO2_EN = ('After a gap (1658–1660: the Swedes occupied the duchy and held Duke Jacob captive; D6 a), Jacob returned under the Peace of Oliva (1660), which restored the duchy (§3.3: the '
          'same duke). Tobago was regained (held to 1689) and sold by Friedrich Casimir. Ends in 1701, when Charles XII\'s army occupied Courland (summer 1701; Lituanistika; WorldStatesmen: '
          'Swedish and Russian occupation to September 1709) and the regent Ferdinand fled; the duchy\'s own government never recovered: after the Russian occupation (1710) Pyotr '
          'Bestuzhev, attached to the widowed Duchess Anna, ran its government (1712–1728), Russia drove out Maurice of Saxony, whom the diet had elected (1726–1727), and Empress Anna '
          'had her favourite Biron elected (1737) (D5 a: I2 T2, and T3 for the patron\'s nominee). Nominal end: 1795 (the diet\'s submission to Russia at the Third Partition; the '
          'Kettler line ended 1737, Biron and his son Peter ruled 1737–1740 and 1763–1795, Charles of Saxony 1758–1763).')
CO2_ZH = ('经中断（1658—1660年：瑞典人占领公国并俘雅各布公爵；D6 a）后，雅各布依奥利瓦和约（1660年）归国，公国恢复（§3.3：同一公爵）。多巴哥复得（保有至1689年），后由弗里德里希·卡西米尔售出。'
          '1701年终：是年卡尔十二世之军占领库尔兰（1701年夏；立陶宛学数据库；世界政要网：瑞典与俄国占领至1709年9月），摄政斐迪南出奔；公国自身之政府从未恢复：俄军占领（1710年）后，派驻寡居公爵夫人安娜身边之'
          '彼得·别斯图热夫主持其政府（1712—1728年），俄国逐走邦议会所选之萨克森的莫里斯（1726—1727年），女皇安娜令其宠臣比伦当选（1737年）（D5 a：I2 T2，宗主所扶植者属T3）。'
          '名义终止：1795年（第三次瓜分时邦议会臣服俄国；克特勒家族1737年绝嗣，比伦及其子彼得于1737—1740年与1763—1795年在位，萨克森的卡尔于1758—1763年在位）。')
COU = d.add_polity(fields={'region_id': EE, 'evidence_tier': 'A', 'present_day_codes': 'LVA', 'name_en': 'Duchy of Courland and Semigallia', 'name_zh': '库尔兰与瑟米加利亚公国',
                           'qualifier_en': '', 'qualifier_zh': '', 'enwiki': 'Duchy of Courland and Semigallia', 'wikidata': 'Q156038',
                           'founder_en': 'Gotthard Kettler', 'founder_zh': '戈特哈德·克特勒'},
                   spans=[SP(1561, 1658, WR + ';' + BRIT_COU, CO_EN, CO_ZH, sp='exact', ep='exact'),
                          SP(1660, 1701, WR + ';' + BRIT_COU + ';' + LTS_1701 + ';' + WS_LAT, CO2_EN, CO2_ZH, sp='exact', ep='exact', tag=False)],
                   phases=[P(1561, 1596, 'Gotthard Kettler and his sons', '戈特哈德·克特勒及其诸子',
                             'From the duchy\'s creation (1561): the Privilegium Gotthardinum (1570), Gotthard\'s death (1587) and his sons\' joint rule, until the division (1596).',
                             '自公国创立（1561年）起：《戈特哈德特权状》（1570年），戈特哈德卒（1587年）及其诸子共治，至分治（1596年）止。'),
                           P(1596, 1642, 'Friedrich and Wilhelm', '弗里德里希与威廉',
                             'From the division into Semigallia and Courland (1596): Wilhelm\'s deposition (1616), the Formula regiminis (1617), Friedrich alone, until his death (1642).',
                             '自分为瑟米加利亚与库尔兰（1596年）起：威廉被废（1616年），《统治方式条例》（1617年），弗里德里希独治，至其卒（1642年）止。'),
                           P(1642, 1658, 'Duke Jacob', '雅各布公爵',
                             'From Jacob\'s accession (1642): the merchant fleet and ironworks, the colonies on the Gambia (1651) and Tobago (1654), neutrality in the Deluge, until the Swedish invasion (1658).',
                             '自雅各布即位（1642年）起：商船队与铁厂，冈比亚河（1651年）与多巴哥（1654年）殖民地，大洪水期间之中立，至瑞典入侵（1658年）止。'),
                           P(1660, 1682, 'Jacob restored', '雅各布复位',
                             'From the Peace of Oliva (1660): Jacob\'s return, the rebuilding of the fleet and Tobago regained, until his death (1682).',
                             '自奥利瓦和约（1660年）起：雅各布归国，重建船队并复得多巴哥，至其卒（1682年）止。'),
                           P(1682, 1701, 'Friedrich Casimir and the regency', '弗里德里希·卡西米尔与摄政',
                             'From Friedrich Casimir\'s accession (1682): debts and the sale of Tobago, the regency of Ferdinand for Friedrich Wilhelm (1698), until the Swedish occupation (1701).',
                             '自弗里德里希·卡西米尔即位（1682年）起：负债与出售多巴哥，斐迪南为弗里德里希·威廉摄政（1698年），至瑞典占领（1701年）止。')],
                   ratings={}, source=WR + ';' + BRIT_COU, reason_en=TAG[0] + 'S217 C076 (D5 a: to 1701; D6 a: gap 1658–1660)')
ADDS = [ORD, RIG, DOR, COU]

# ------------------------------------------------------------------ 2. legacy polity: fields, span and re-phasing
# --- Grand Duchy of Lithuania (P00584)
d.set_polity(LIT, enwiki='Grand Duchy of Lithuania', wikidata='Q49683', present_day_codes='LTU;BLR;UKR;RUS;POL', founder_en='Mindaugas', founder_zh='明道加斯', source=W)
LI_EN = ('The grand duchy of the Lithuanian dukes, from Aukštaitija over the Ruthenian lands to the Black Sea steppe. Starts c. 1236, when the Livonian Rhymed Chronicle names '
         'Mindaugas, one of the five senior dukes of the treaty of 1219, as ruler of all Lithuania, the year of the Samogitian victory at Saule (enwiki; ruwiki; Encyclopedia of Ukraine). '
         'Mindaugas was baptised and crowned king (1251–1253; v1.19: the kingdom is a name, not a new polity) and murdered in 1263. Under the Gediminids (from c. 1285) Gediminas '
         'made Vilnius his capital (1323) and Algirdas and Kęstutis ruled jointly over most of the Ruthenian lands (Blue Waters, 1362). Jogaila was crowned king of Poland by the Union of '
         'Krewo (1385–1386) and Lithuania was converted (1387): a personal union, with Lithuania under its own grand dukes from Vytautas (1392) and its own council, law and army '
         '(U0009; separate rulers 1440–1447 and 1492–1501). The Muscovite wars cost the Seversk lands (1503) and Smolensk (1514); the Lithuanian Statutes (1529, 1566) codified its law. '
         'Ends in 1569: the Union of Lublin (1 July 1569) made one Commonwealth of the two states with a common elected king and Sejm (Britannica), and Podlachia, Volhynia, Kiev and '
         'Bracław passed to the Polish crown. Nominal end: 1795 (the Grand Duchy kept its own offices, army, treasury and law inside the Commonwealth until the Third Partition). '
         + T_A[0] + '1251 (Innocent IV\'s bulls on Mindaugas\' baptism and coronation).')
LI_ZH = ('立陶宛诸公之大公国，自奥克什泰蒂亚延至罗斯诸地与黑海草原。约1236年为始：是年《立窝尼亚韵文编年史》称1219年条约所列五位长公之一明道加斯为全立陶宛之统治者，适逢萨莫吉希亚人于绍莱获胜（英文维基；俄文维基；《乌克兰百科全书》）。'
         '明道加斯受洗并加冕为王（1251—1253年；v1.19：王国仅为名称，非新政权），1263年遇刺。格迪米纳斯王朝（约1285年起）治下，格迪米纳斯以维尔纽斯为都（1323年），阿尔吉尔达斯与凯斯图蒂斯共治罗斯诸地之大半（蓝水之战，1362年）。'
         '约盖拉依克列沃联合加冕为波兰国王（1385—1386年），立陶宛皈依（1387年）：此为共主邦联，自维陶塔斯（1392年）起立陶宛有其自身之大公、议会、法律与军队（U0009；1440—1447年与1492—1501年君主分立）。'
         '对莫斯科诸战失谢维尔斯克诸地（1503年）与斯摩棱斯克（1514年）；《立陶宛法典》（1529、1566年）编纂其法律。1569年终：卢布林联合（1569年7月1日）使两国合为一联邦，共推一君、共设议会（大英百科），'
         '波德拉谢、沃伦、基辅与布拉茨拉夫归波兰王室。名义终止：1795年（大公国于联邦内保有自身官职、军队、财政与法律，至第三次瓜分）。' + T_A[1] + '1251年（英诺森四世关于明道加斯受洗与加冕之诏书）。')
SPN(LIT, 1, WR + ';' + EOU_LIT + ';' + BRIT_LIT, LI_EN, LI_ZH, start=1236, end=1569, start_precision='circa', end_precision='exact', certainty='probable')
rp(LIT, [P(1236, 1263, 'Mindaugas', '明道加斯',
           'From Mindaugas\' rule over all Lithuania (c. 1236): his baptism and coronation (1251–1253), Durbe (1260), until his murder (1263).',
           '自明道加斯统治全立陶宛（约1236年）起：其受洗与加冕（1251—1253年），杜尔贝之战（1260年），至其遇刺（1263年）止。'),
         P(1263, 1295, 'Succession struggles', '继承之争',
           'From Mindaugas\' murder (1263): Treniota, Vaišvilkas and Shvarn, Traidenis\' wars with the orders, until Vytenis\' accession (1295).',
           '自明道加斯遇刺（1263年）起：特雷尼奥塔、瓦伊什维尔卡斯与什瓦尔恩，特赖德尼斯与骑士团诸战，至维特尼斯即位（1295年）止。'),
         P(1295, 1345, 'Vytenis and Gediminas', '维特尼斯与格迪米纳斯',
           'From Vytenis\' accession (1295): the alliance with Riga, Gediminas\' letters and his new capital at Vilnius (1323), Jaunutis, until Algirdas\' coup (1345).',
           '自维特尼斯即位（1295年）起：与里加之同盟，格迪米纳斯之书信与其新都维尔纽斯（1323年），亚夫努蒂斯，至阿尔吉尔达斯政变（1345年）止。'),
         P(1345, 1381, 'Algirdas and Kęstutis', '阿尔吉尔达斯与凯斯图蒂斯',
           'From Algirdas\' coup (1345): the joint rule with Kęstutis, Blue Waters (1362) and Kiev, the campaigns on Moscow (1368–1372), until the civil war (1381).',
           '自阿尔吉尔达斯政变（1345年）起：与凯斯图蒂斯共治，蓝水之战（1362年）与基辅，进攻莫斯科（1368—1372年），至内战（1381年）止。'),
         P(1381, 1392, 'Civil wars and the Union of Krewo', '内战与克列沃联合',
           'From Kęstutis\' seizure of Vilnius (1381): the civil wars, the Union of Krewo (1385), Jogaila king of Poland and the conversion (1387), until the Ostrów agreement (1392).',
           '自凯斯图蒂斯夺取维尔纽斯（1381年）起：诸内战，克列沃联合（1385年），约盖拉为波兰国王与皈依（1387年），至奥斯特鲁夫协议（1392年）止。'),
         P(1392, 1430, 'Vytautas the Great', '维陶塔斯大公',
           'From the Ostrów agreement (1392): the Vorskla (1399), Grunwald (1410), the Union of Horodło (1413), the Treaty of Melno (1422), until Vytautas\' death (1430).',
           '自奥斯特鲁夫协议（1392年）起：沃尔斯克拉河之战（1399年），格伦瓦尔德之战（1410年），霍罗德沃联合（1413年），梅尔诺条约（1422年），至维陶塔斯卒（1430年）止。'),
         P(1430, 1440, 'Švitrigaila and the civil war', '什维特里盖拉与内战',
           'From Švitrigaila\'s election (1430): his deposition (1432), the civil war with Sigismund Kęstutaitis and Wiłkomierz (1435), until Sigismund\'s murder (1440).',
           '自什维特里盖拉当选（1430年）起：其被废（1432年），与日基蒙塔斯·凯斯图泰蒂斯之内战与维尔科梅日之战（1435年），至日基蒙塔斯遇刺（1440年）止。'),
         P(1440, 1492, 'Casimir Jagiellon', '卡齐米日·雅盖隆',
           'From Casimir\'s election in Vilnius (1440): the union renewed (1447), Casimir\'s code (1468), the loss of Novgorod\'s alliance (1471), until his death (1492).',
           '自卡齐米日于维尔纽斯当选（1440年）起：联合恢复（1447年），《卡齐米日法典》（1468年），失诺夫哥罗德之同盟（1471年），至其卒（1492年）止。'),
         P(1492, 1506, 'Alexander and the Muscovite war', '亚历山大与对莫斯科之战',
           'From Alexander\'s election (1492): the privilege for the Council of Lords (1492), the defeat on the Vedrosha (1500) and the truce of 1503, until his death (1506).',
           '自亚历山大当选（1492年）起：授予贵族院之特权状（1492年），韦德罗沙河之败（1500年）与1503年休战，至其卒（1506年）止。'),
         P(1506, 1569, 'The Sigismunds and the Statutes', '两位齐格蒙特与《立陶宛法典》',
           'From Sigismund I\'s accession (1506): Orsha and the loss of Smolensk (1514), the Statutes (1529, 1566), the Livonian War, until the Union of Lublin (1569).',
           '自齐格蒙特一世即位（1506年）起：奥尔沙之战与失斯摩棱斯克（1514年），《立陶宛法典》（1529、1566年），立窝尼亚战争，至卢布林联合（1569年）止。')],
   src=WR + ';' + TAC_LIT)

# ------------------------------------------------------------------ 2b. names
NAMES = [(LIT, 'alternative', 'Grand Duchy of Lithuania, Ruthenia and Samogitia', '立陶宛、罗斯与萨莫吉希亚大公国', '1413', '1569', W,
          'The full style of the state from the 15th century (enwiki)', '15世纪起该国之全称（英文维基）'),
         (ORD, 'alternative', 'Livonian Brothers of the Sword', '宝剑骑士团', '1207', '1237', W, 'The order before its merger into the Teutonic Order (1237)', '并入条顿骑士团（1237年）前之骑士团'),
         (ORD, 'alternative', 'Teutonic Order in Livonia', '条顿骑士团立窝尼亚分团', '1237', '1561', R_, 'The branch\'s name in its own documents (Sancta Maria domus Theutonicorum in Livonia; ruwiki)', '该分团文书中之自称（俄文维基）'),
         (RIG, 'alternative', 'Bishopric of Riga', '里加主教区', '1207', '1255', W, 'Before its elevation to an archbishopric (1255)', '升为大主教区（1255年）前'),
         (DOR, 'alternative', 'Prince-Bishopric of Dorpat', '多尔帕特亲王主教国', '', '', W, 'The temporal principality of the bishop (enwiki)', '主教之世俗公国（英文维基）'),
         (COU, 'alternative', 'Duchy of Courland', '库尔兰公国', '', '', W, 'The short name (Britannica)', '简称（大英百科）')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src); DROP.add(rid)
EX = dict(sp='exact', ep='exact')
GD, KG, RG, OM, PB, PA, DK = 'title.grand_duke', 'title.king', 'title.regent', 'title.order_master', 'title.prince_bishop', 'title.prince_archbishop', 'title.duke_gongjue'

# --- Lithuania (enwiki "List of Lithuanian monarchs" table; ruwiki "Список правителей Литвы"; Tacitus atlas, checked 2026-11-19)
LL = ('enwiki "List of Lithuanian monarchs"; ruwiki "Список правителей Литвы"; Tacitus atlas', '英文维基“立陶宛君主列表”；俄文维基“立陶宛统治者列表”；塔西佗历史地图集')
LS = WR + ';' + TAC_LIT
R(LIT, 'R009773', 'Mindaugas', '明道加斯', 1236, 1253, GD, sp='circa', ep='exact', src=LS, lst=LL,
  x_en='ruler of all Lithuania as of 1236 (Livonian Rhymed Chronicle); Tacitus from 1238; baptised 1251', x_zh='1236年起为全立陶宛之统治者（《立窝尼亚韵文编年史》）；塔西佗作1238年起；1251年受洗')
R(LIT, 'R009774', 'Mindaugas', '明道加斯', 1253, 1263, KG, **EX, src=LS, lst=LL, x_en='crowned king in 1253 (recognised by the pope 17 July 1251); murdered 12 September 1263', x_zh='1253年加冕为王（1251年7月17日获教皇承认）；1263年9月12日遇刺')
R(LIT, None, 'Treniota', '特雷尼奥塔', 1263, 1264, GD, **EX, src=LS, lst=LL, x_en='Mindaugas\' nephew and murderer; killed by Mindaugas\' servants (1264)', x_zh='明道加斯之甥及弑君者；为明道加斯之仆所杀（1264年）')
for rid, en, zh, s, e, kw, cert, xe, xz in [
        ('R009775', 'Vaišvilkas', '瓦伊什维尔卡斯', 1264, 1267, EX, 'probable', 'son of Mindaugas; ceded the throne to Shvarn and retired to a monastery', '明道加斯之子；让位于什瓦尔恩，入修道院'),
        ('R009776', 'Shvarn', '什瓦尔恩', 1267, 1269, EX, 'probable', 'son of Daniel of Galicia, Vaišvilkas\' brother-in-law', '加利西亚的丹尼尔之子，瓦伊什维尔卡斯之姻亲'),
        ('R009777', 'Traidenis', '特赖德尼斯', 1269, 1282, dict(sp='circa', ep='exact'), 'probable', 'enwiki from 1270; Tacitus to 1281', '英文维基作1270年起；塔西佗作至1281年'),
        ('R009778', 'Daumantas', '道曼塔斯', 1282, 1285, EX, 'disputed', 'killed near Tver (1285); not in ruwiki\'s list, which has Butigeidis from 1282', '战死于特维尔附近（1285年）；俄文维基列表未载，作布蒂盖迪斯1282年起'),
        ('R009779', 'Butigeidis', '布蒂盖迪斯', 1285, 1291, dict(sp='circa', ep='circa'), 'probable', 'the first Gediminid; ruwiki 1282–1290', '格迪米纳斯王朝首位；俄文维基作1282—1290年'),
        ('R009780', 'Butvydas', '布特维达斯', 1291, 1295, dict(sp='circa', ep='circa'), 'probable', 'brother of Butigeidis; ruwiki 1290–1294', '布蒂盖迪斯之弟；俄文维基作1290—1294年'),
        ('R009781', 'Vytenis', '维特尼斯', 1295, 1316, dict(sp='circa', ep='circa'), 'probable', 'son of Butvydas; ruwiki from 1294', '布特维达斯之子；俄文维基作1294年起'),
        ('R009782', 'Gediminas', '格迪米纳斯', 1316, 1341, dict(sp='circa', ep='exact'), 'probable', 'styled King of the Lithuanians and many Ruthenians; died December 1341', '自称“立陶宛人与众多罗斯人之王”；卒于1341年12月'),
        ('R009783', 'Jaunutis', '亚夫努蒂斯', 1341, 1345, EX, 'probable', 'deposed by his brothers Algirdas and Kęstutis (1345)', '为其兄弟阿尔吉尔达斯与凯斯图蒂斯所废（1345年）'),
        ('R009784', 'Algirdas', '阿尔吉尔达斯', 1345, 1377, EX, 'probable', 'ruled jointly with Kęstutis, who held the west from Trakai; died 1377', '与据特拉凯治西部之凯斯图蒂斯共治；卒于1377年'),
        ('R009785', 'Jogaila', '约盖拉', 1377, 1381, EX, 'probable', 'first tenure; deposed by Kęstutis (August 1381)', '第一次在位；为凯斯图蒂斯所废（1381年8月）')]:
    R(LIT, rid, en, zh, s, e, GD, **kw, cert=cert, src=LS, lst=LL, x_en=xe, x_zh=xz)
R(LIT, None, 'Kęstutis', '凯斯图蒂斯', 1381, 1382, GD, **EX, src=LS, lst=LL, x_en='seized Vilnius (1381); captured by Jogaila and died at Kreva (August 1382)', x_zh='夺取维尔纽斯（1381年）；为约盖拉所俘，死于克列瓦（1382年8月）')
R(LIT, None, 'Jogaila', '约盖拉', 1382, 1392, GD, **EX, src=LS, lst=LL, alt_en='Władysław II Jagiełło', alt_zh='瓦迪斯瓦夫二世·雅盖沃',
  x_en='second tenure; king of Poland from 1386; supreme duke after the Ostrów agreement (1392) until 1434', x_zh='第二次在位；1386年起为波兰国王；奥斯特鲁夫协议（1392年）后至1434年为最高公')
R(LIT, 'R009786', 'Skirgaila', '斯基尔盖拉', 1386, 1392, RG, 'regent', **EX, src=W + ';' + TAC_LIT, lst=LL,
  x_en='Jogaila\'s lieutenant in Lithuania while he reigned in Poland (Tacitus: regent 1387–1392); not a grand duke in enwiki\'s or ruwiki\'s list', x_zh='约盖拉治波兰期间其在立陶宛之代理人（塔西佗：1387—1392年摄政）；英文与俄文维基列表皆不列为大公')
for rid, en, zh, s, e, kw, xe, xz in [
        ('R009787', 'Vytautas the Great', '维陶塔斯大公', 1392, 1430, EX, 'ruled by the Ostrów agreement (1392), grand duke by the Pact of Vilnius and Radom (1401); died 27 October 1430', '依奥斯特鲁夫协议（1392年）统治，依维尔纽斯与拉多姆协定（1401年）为大公；卒于1430年10月27日'),
        ('R009789', 'Švitrigaila', '什维特里盖拉', 1430, 1432, EX, 'elected by the Lithuanian lords; deposed (1 September 1432) and held the Ruthenian lands as rival until 1438', '由立陶宛贵族选立；被废（1432年9月1日），据罗斯诸地对立至1438年'),
        ('R009790', 'Sigismund Kęstutaitis', '日基蒙塔斯·凯斯图泰蒂斯', 1432, 1440, EX, 'murdered at Trakai by Švitrigaila\'s supporters (20 March 1440)', '于特拉凯为什维特里盖拉之支持者所杀（1440年3月20日）'),
        ('R009791', 'Casimir IV', '卡齐米日四世', 1440, 1492, EX, 'elected in Vilnius (29 June 1440) against the union\'s terms; king of Poland from 1447; died 7 June 1492', '违联合之约于维尔纽斯当选（1440年6月29日）；1447年起为波兰国王；卒于1492年6月7日'),
        ('R009792', 'Alexander Jagiellon', '亚历山大·雅盖隆', 1492, 1506, EX, 'elected 30 July 1492; king of Poland from 1501; died 19 August 1506', '1492年7月30日当选；1501年起为波兰国王；卒于1506年8月19日'),
        ('R009793', 'Sigismund I the Old', '老齐格蒙特一世', 1506, 1548, EX, 'elected 20 October 1506; supreme duke while his son governed Lithuania (1544–1548); died 1 April 1548', '1506年10月20日当选；其子治立陶宛时为最高公（1544—1548年）；卒于1548年4月1日'),
        ('R009794', 'Sigismund II Augustus', '齐格蒙特二世·奥古斯特', 1544, 1569, dict(sp='exact', ep='exact'), 'elevated grand duke in his father\'s lifetime (1529), governed Lithuania from 1544, sole ruler from 1548 (ruwiki from 1548)', '于其父在世时被立为大公（1529年），1544年起治立陶宛，1548年起独治（俄文维基作1548年起）')]:
    R(LIT, rid, en, zh, s, e, GD, **kw, src=LS, lst=LL, x_en=xe, x_zh=xz)
DEL('R009788', 'Jogaila as grand duke 1430–1432: ruwiki has him for eleven days after Vytautas\' death (27 October – 7 November 1430), under the one-month rule; enwiki and the Tacitus list have Švitrigaila from 1430 (S221)', src=LS)

# --- Livonian Order (ruwiki "Ландмейстеры Тевтонского ордена в Ливонии"; enwiki "Livonian Order"; Tacitus atlas, checked 2026-11-19; D1 a)
LO = ('ruwiki "Ландмейстеры Тевтонского ордена в Ливонии"; enwiki "Livonian Order"; Tacitus atlas', '俄文维基“条顿骑士团立窝尼亚区团长”；英文维基“立窝尼亚骑士团”；塔西佗历史地图集')
OS = RW + ';' + TAC_LIV
R(ORD, None, 'Wenno von Rohrbach', '文诺·冯·罗尔巴赫', 1207, 1209, OM, sp='exact', ep='exact', src=W + ';' + TAC_LIV, lst=('enwiki "Livonian Brothers of the Sword"; Tacitus atlas', '英文维基“宝剑骑士团”；塔西佗历史地图集'),
  x_en='first master of the Sword Brothers from 1202/1204 (enwiki 1204, ruwiki 1202); killed by Wickbert (1209)', x_zh='1202/1204年起为宝剑骑士团首任团长（英文维基作1204年，俄文维基作1202年）；为维克伯特所杀（1209年）')
R(ORD, None, 'Volkwin', '福尔克温', 1209, 1236, OM, **EX, src=W + ';' + TAC_LIV, lst=('enwiki "Livonian Brothers of the Sword"; Tacitus atlas', '英文维基“宝剑骑士团”；塔西佗历史地图集'),
  alt_en='Volkwin von Naumburg zu Winterstätten', alt_zh='福尔克温·冯·瑙姆堡·楚·温特施泰滕', x_en='killed at Saule (22 September 1236)', x_zh='战死于绍莱（1236年9月22日）')
ORDM = [('Hermann Balk', '赫尔曼·巴尔克', 1237, 1238, 'probable', 'also master in Prussia', '兼任普鲁士区团长', ''),
        ('Dietrich von Grüningen', '迪特里希·冯·格吕宁根', 1238, 1241, 'probable', 'first tenure', '第一次在任', ''),
        ('Andreas von Velven', '安德烈亚斯·冯·费尔文', 1241, 1242, 'probable', 'first tenure, vice-master', '第一次在任，副团长', ''),
        ('Dietrich von Grüningen', '迪特里希·冯·格吕宁根', 1242, 1246, 'probable', 'second tenure', '第二次在任', ''),
        ('Heinrich von Heimburg', '海因里希·冯·海姆堡', 1246, 1248, 'probable', '', '', ''),
        ('Andreas von Velven', '安德烈亚斯·冯·费尔文', 1248, 1253, 'probable', 'second tenure', '第二次在任', ''),
        ('Eberhard von Sayn', '埃伯哈德·冯·赛恩', 1253, 1254, 'disputed', 'acting (ruwiki only)', '代理（仅俄文维基）', 'true'),
        ('Anno von Sangershausen', '安诺·冯·桑格斯豪森', 1254, 1257, 'probable', 'enwiki to 1256', '英文维基作至1256年', ''),
        ('Burkhard von Hornhausen', '布克哈德·冯·霍恩豪森', 1257, 1260, 'probable', 'killed at Durbe (1260); enwiki from 1256', '战死于杜尔贝（1260年）；英文维基作1256年起', ''),
        ('Georg von Eichstätt', '格奥尔格·冯·艾希施泰特', 1260, 1262, 'disputed', 'ruwiki 1260–1262, Tacitus 1261; not in enwiki\'s list', '俄文维基作1260—1262年，塔西佗作1261年；英文维基列表未载', ''),
        ('Werner von Breithausen', '维尔纳·冯·布赖特豪森', 1262, 1264, 'probable', 'enwiki 1261–1263', '英文维基作1261—1263年', ''),
        ('Konrad von Mandern', '康拉德·冯·曼德恩', 1264, 1267, 'probable', 'enwiki 1263–1266', '英文维基作1263—1266年', ''),
        ('Otto von Lutterberg', '奥托·冯·卢特贝格', 1267, 1270, 'probable', 'killed at Karuse (1270); enwiki from 1266', '战死于卡鲁塞（1270年）；英文维基作1266年起', ''),
        ('Andreas von Westfalen', '安德烈亚斯·冯·威斯特法伦', 1270, 1270, 'disputed', 'vice-master, killed in 1270 (ruwiki; Tacitus)', '副团长，1270年阵亡（俄文维基；塔西佗）', ''),
        ('Walter von Nordeck', '瓦尔特·冯·诺德克', 1270, 1273, 'probable', '', '', ''),
        ('Ernst von Ratzeburg', '恩斯特·冯·拉策堡', 1273, 1279, 'probable', 'killed by the Lithuanians at Aizkraukle (1279)', '于艾兹克劳克莱为立陶宛人所杀（1279年）', ''),
        ('Gerhard von Katzenelnbogen', '格哈德·冯·卡岑埃尔恩博根', 1279, 1279, 'disputed', 'vice-master (ruwiki; Tacitus to 1280)', '副团长（俄文维基；塔西佗作至1280年）', ''),
        ('Konrad von Feuchtwangen', '康拉德·冯·福伊希特万根', 1279, 1281, 'probable', 'later grand master', '后为大团长', ''),
        ('Mangold von Sternberg', '曼戈尔德·冯·施特恩贝格', 1281, 1283, 'disputed', 'ruwiki; Tacitus 1281–1282; not in enwiki\'s list', '俄文维基；塔西佗作1281—1282年；英文维基列表未载', ''),
        ('Wilhelm von Nindorf', '威廉·冯·宁多夫', 1283, 1287, 'probable', 'Wilken von Endorp in enwiki (1281–1287); killed fighting the Semigallians', '英文维基作威尔肯·冯·恩多普（1281—1287年）；与瑟米加利亚人作战阵亡', ''),
        ('Konrad von Hattstein', '康拉德·冯·哈特施泰因', 1288, 1290, 'probable', 'Konrad von Herzogenstein in enwiki', '英文维基作康拉德·冯·赫尔措根施泰因', ''),
        ('Balthasar Holte', '巴尔塔扎尔·霍尔特', 1290, 1293, 'probable', 'Halt von Hohembach in enwiki', '英文维基作哈尔特·冯·霍恩巴赫', ''),
        ('Heinrich von Dincklage', '海因里希·冯·丁克拉格', 1294, 1295, 'probable', 'enwiki 1295–1296', '英文维基作1295—1296年', ''),
        ('Bruno', '布鲁诺', 1296, 1298, 'probable', 'killed at Turaida (1298)', '战死于图拉伊达（1298年）', ''),
        ('Gottfried von Rogga', '戈特弗里德·冯·罗加', 1298, 1306, 'probable', 'enwiki and Tacitus to 1307', '英文维基与塔西佗作至1307年', ''),
        ('Gerhard von Jork', '格哈德·冯·约克', 1307, 1322, 'probable', 'enwiki and Tacitus from 1309', '英文维基与塔西佗作1309年起', ''),
        ('Konrad Kesselhut', '康拉德·凯塞尔胡特', 1322, 1324, 'probable', 'Johannes Ungenade in enwiki', '英文维基作约翰内斯·翁格纳德', ''),
        ('Reimar Hane', '赖马尔·哈内', 1324, 1328, 'probable', '', '', ''),
        ('Eberhard von Monheim', '埃伯哈德·冯·蒙海姆', 1328, 1340, 'probable', 'took Riga (1330)', '取里加（1330年）', ''),
        ('Burchard von Dreileben', '布尔夏德·冯·德赖莱本', 1340, 1345, 'probable', '', '', ''),
        ('Goswin von Herike', '戈斯温·冯·赫里克', 1345, 1359, 'probable', 'took over northern Estonia (1346–1347)', '接管北爱沙尼亚（1346—1347年）', ''),
        ('Arnold von Vietinghoff', '阿诺尔德·冯·菲廷霍夫', 1360, 1364, 'probable', 'enwiki from 1359', '英文维基作1359年起', ''),
        ('Wilhelm von Friemersheim', '威廉·冯·弗里默斯海姆', 1364, 1385, 'probable', '', '', ''),
        ('Robin von Eltz', '罗宾·冯·埃尔茨', 1385, 1388, 'probable', 'enwiki to 1389', '英文维基作至1389年', ''),
        ('Johann von Ohle', '约翰·冯·奥勒', 1388, 1389, 'disputed', 'ruwiki; Tacitus; not in enwiki\'s list', '俄文维基；塔西佗；英文维基列表未载', ''),
        ('Wennemar von Brüggenei', '韦内马尔·冯·布吕根奈', 1389, 1401, 'probable', 'Wennemar Hasenkamp von Brüggeneye', '韦内马尔·哈森坎普·冯·布吕根奈', ''),
        ('Konrad von Vietinghoff', '康拉德·冯·菲廷霍夫', 1401, 1413, 'probable', '', '', ''),
        ('Dietrich Tork', '迪特里希·托克', 1413, 1415, 'probable', '', '', ''),
        ('Siegfried Lander von Sponheim', '西格弗里德·兰德·冯·施蓬海姆', 1415, 1424, 'probable', '', '', ''),
        ('Cisse von dem Rutenberg', '齐瑟·冯·德姆·鲁滕贝格', 1424, 1433, 'probable', '', '', ''),
        ('Franco Kerskorff', '弗兰科·克斯科夫', 1434, 1435, 'probable', 'killed at Wiłkomierz (1435); enwiki from 1433', '战死于维尔科梅日（1435年）；英文维基作1433年起', ''),
        ('Heinrich von Böckenförde', '海因里希·冯·伯肯弗德', 1435, 1437, 'probable', '', '', ''),
        ('Heinrich Vincke von Overberg', '海因里希·芬克·冯·奥弗贝格', 1438, 1450, 'probable', '', '', ''),
        ('Johann von Mengede', '约翰·冯·门格德', 1450, 1469, 'probable', 'Johann Osthoff von Mengede', '约翰·奥斯特霍夫·冯·门格德', ''),
        ('Johann Wolthuss von Herse', '约翰·沃尔图斯·冯·黑尔泽', 1470, 1471, 'probable', 'deposed by the chapter (1471)', '为团员大会所废（1471年）', ''),
        ('Bernd von der Borch', '贝恩德·冯·德·博尔希', 1471, 1483, 'probable', 'Tacitus from 1472', '塔西佗作1472年起', ''),
        ('Johann Freytag von Loringhoven', '约翰·弗赖塔格·冯·洛林霍芬', 1483, 1494, 'probable', '', '', ''),
        ('Wolter von Plettenberg', '沃尔特·冯·普莱滕贝格', 1494, 1535, 'probable', 'victor at Smolino (1502); prince of the Empire (1526)', '斯莫利诺之胜者（1502年）；帝国诸侯（1526年）', ''),
        ('Hermann von Brüggenei', '赫尔曼·冯·布吕根奈', 1535, 1549, 'probable', 'Hermann Hasenkamp von Brüggeneye', '赫尔曼·哈森坎普·冯·布吕根奈', ''),
        ('Johann von der Recke', '约翰·冯·德·雷克', 1549, 1551, 'probable', '', '', ''),
        ('Heinrich von Galen', '海因里希·冯·加伦', 1551, 1557, 'probable', '', '', ''),
        ('Wilhelm von Fürstenberg', '威廉·冯·菲尔斯滕贝格', 1557, 1559, 'probable', 'Johann Wilhelm von Fürstenberg; captured by the Russians at Fellin (1560)', '约翰·威廉·冯·菲尔斯滕贝格；于费林为俄军所俘（1560年）', ''),
        ('Gotthard Kettler', '戈特哈德·克特勒', 1559, 1561, 'probable', 'became duke of Courland (1561)', '后为库尔兰公爵（1561年）', '')]
for en, zh, s, e, cert, xe, xz, act in ORDM:
    R(ORD, None, en, zh, s, e, OM, **EX, cert=cert, src=OS, lst=LO, x_en=xe, x_zh=xz, acting=act or 'false')

# --- Riga (enwiki "Archbishopric of Riga" table; ruwiki "Рижские архиепископы"; Tacitus atlas, checked 2026-11-19)
LRI = ('enwiki "Archbishopric of Riga"; ruwiki "Рижские архиепископы"; Tacitus atlas', '英文维基“里加大主教区”；俄文维基“里加大主教”；塔西佗历史地图集')
RS = WR + ';' + TAC_PB
for en, zh, s, e, t, cert, xe, xz in [
        ('Albert of Riga', '里加的阿尔伯特', 1207, 1229, PB, 'probable', 'Albert von Buxhoeveden, bishop of Livonia from 1199, at Riga from 1201/1202; died 17 January 1229', '阿尔伯特·冯·布克斯霍夫登，1199年起为立窝尼亚主教，1201/1202年起驻里加；卒于1229年1月17日'),
        ('Nikolaus von Nauen', '尼古劳斯·冯·瑙恩', 1229, 1253, PB, 'probable', 'Tacitus from 1231', '塔西佗作1231年起'),
        ('Albert Suerbeer', '阿尔伯特·苏尔比尔', 1253, 1273, PB, 'probable', 'archbishop for Prussia and Livonia from 1245 (enwiki, ruwiki), at Riga from 1253 (Tacitus 1254); archbishop of Riga from 1255', '1245年起为普鲁士与立窝尼亚大主教（英文与俄文维基），1253年起驻里加（塔西佗作1254年）；1255年起为里加大主教'),
        ('Johannes I von Lune', '约翰内斯一世·冯·吕内', 1273, 1284, PA, 'probable', 'Tacitus to 1285', '塔西佗作至1285年'),
        ('Johannes II von Vechten', '约翰内斯二世·冯·费希滕', 1285, 1294, PA, 'probable', '', ''),
        ('Johannes III von Schwerin', '约翰内斯三世·冯·什未林', 1294, 1300, PA, 'probable', 'war with the Order from 1297', '1297年起与骑士团交战'),
        ('Isarnus Tacconi', '伊萨尔努斯·塔科尼', 1300, 1302, PA, 'probable', '', ''),
        ('Friedrich von Pernstein', '弗里德里希·冯·佩恩施泰因', 1304, 1341, PA, 'probable', 'lived mostly at Avignon after 1325; Jens Grand (1302–1304) never came to Riga', '1325年后多居阿维尼翁；延斯·格兰德（1302—1304年）从未到任里加'),
        ('Engelbert von Dolen', '恩格尔贝特·冯·多伦', 1341, 1347, PA, 'probable', 'previously bishop of Dorpat', '前任多尔帕特主教'),
        ('Fromhold von Vyffhusen', '弗罗姆霍尔德·冯·菲夫胡森', 1348, 1369, PA, 'probable', '', ''),
        ('Siegfried Blomberg', '西格弗里德·布隆贝格', 1370, 1374, PA, 'probable', 'the War of the White Robes (1373)', '白袍之战（1373年）'),
        ('Johannes IV von Sinten', '约翰内斯四世·冯·辛滕', 1374, 1393, PA, 'probable', 'removed by Boniface IX (1393)', '为卜尼法斯九世所免（1393年）'),
        ('Johannes V von Wallenrode', '约翰内斯五世·冯·瓦伦罗德', 1393, 1418, PA, 'disputed', 'a brother of the Teutonic Order, provided at the Order\'s request (Tacitus from 1395)', '条顿骑士团成员，应骑士团之请受委（塔西佗作1395年起）'),
        ('Johannes VI Ambundii', '约翰内斯六世·安本迪', 1418, 1424, PA, 'probable', '', ''),
        ('Henning Scharpenberg', '亨宁·沙彭贝格', 1424, 1448, PA, 'probable', '', ''),
        ('Silvester Stodewescher', '西尔维斯特·施托德韦舍尔', 1448, 1479, PA, 'probable', 'Treaty of Kirchholm (1452); died a prisoner of the Order (1479)', '基尔希霍尔姆条约（1452年）；死于骑士团之囚禁（1479年）'),
        ('Stephan Grube', '斯特凡·格鲁贝', 1480, 1483, PA, 'disputed', 'elected during the Order\'s occupation (ruwiki; Tacitus); enwiki gives a vacancy 1479–1484', '骑士团占领期间当选（俄文维基；塔西佗）；英文维基作1479—1484年空缺'),
        ('Michael Hildebrand', '米夏埃尔·希尔德布兰德', 1484, 1509, PA, 'probable', '', ''),
        ('Jasper Linde', '雅斯珀·林德', 1509, 1524, PA, 'probable', 'the first archbishop elected by the chapter rather than appointed by the pope (ruwiki)', '首位由教士团选出而非教皇任命之大主教（俄文维基）'),
        ('Johannes VII Blankenfeld', '约翰内斯七世·布兰肯费尔德', 1524, 1527, PA, 'probable', 'also bishop of Dorpat', '兼多尔帕特主教'),
        ('Thomas Schöning', '托马斯·舍宁', 1528, 1539, PA, 'probable', 'Tacitus from 1531', '塔西佗作1531年起'),
        ('Wilhelm of Brandenburg', '勃兰登堡的威廉', 1539, 1561, PA, 'probable', 'coadjutor 1529; feud with the Order (1556–1557); archbishop until his death (1563)', '1529年为助理主教；与骑士团之争（1556—1557年）；任大主教至其卒（1563年）')]:
    R(RIG, None, en, zh, s, e, t, **EX, cert=cert, src=RS, lst=LRI, x_en=xe, x_zh=xz)

# --- Dorpat (enwiki "Bishopric of Dorpat" list; Tacitus atlas; ruwiki "Дерптское епископство" has no list, checked 2026-11-19)
LDO = ('enwiki "Bishopric of Dorpat"; Tacitus atlas', '英文维基“多尔帕特主教区”；塔西佗历史地图集')
DS = W + ';' + TAC_PB
for en, zh, s, e, cert, xe, xz in [
        ('Hermann of Dorpat', '多尔帕特的赫尔曼', 1224, 1248, 'probable', 'Hermann von Buxhoeveden, bishop of Leal from 1220; enfeoffed 1225; Tacitus to 1247', '赫尔曼·冯·布克斯霍夫登，1220年起为莱亚尔主教；1225年受封；塔西佗作至1247年'),
        ('Alexander', '亚历山大', 1263, 1268, 'probable', 'killed at Wesenberg (1268); 1248–1263 unknown', '战死于韦森贝格（1268年）；1248—1263年不详'),
        ('Friedrich von Haseldorf', '弗里德里希·冯·哈塞尔多夫', 1268, 1288, 'probable', 'also styled bishop of Karelia', '亦称卡累利阿主教'),
        ('Bernhard I', '伯恩哈德一世', 1289, 1302, 'probable', '', ''),
        ('Dietrich Vyshusen', '迪特里希·菲斯胡森', 1302, 1312, 'probable', 'Tacitus from 1303', '塔西佗作1303年起'),
        ('Nikolaus', '尼古劳斯', 1312, 1323, 'probable', 'Tacitus from 1313', '塔西佗作1313年起'),
        ('Engelbert von Dolen', '恩格尔贝特·冯·多伦', 1323, 1341, 'probable', 'then archbishop of Riga', '其后为里加大主教'),
        ('Wescelus', '韦斯策卢斯', 1342, 1344, 'probable', '', ''),
        ('Johannes I Viffhusen', '约翰内斯一世·菲夫胡森', 1346, 1373, 'probable', '', ''),
        ('Heinrich von Velde', '海因里希·冯·费尔德', 1373, 1378, 'probable', 'Tacitus to 1377', '塔西佗作至1377年'),
        ('Dietrich Damerow', '迪特里希·达梅罗', 1378, 1400, 'probable', 'allied with Lithuania, Mecklenburg and the Victual Brothers against the Order', '联合立陶宛、梅克伦堡与食物兄弟海盗对抗骑士团'),
        ('Heinrich Wrangel', '海因里希·弗兰格尔', 1400, 1410, 'probable', '', ''),
        ('Bernhard Bülow', '伯恩哈德·比洛', 1410, 1413, 'probable', '', ''),
        ('Dietrich Resler', '迪特里希·雷斯勒', 1413, 1441, 'probable', '', ''),
        ('Bartholomäus Savijerwe', '巴托洛梅乌斯·萨维耶尔韦', 1441, 1459, 'probable', '', ''),
        ('Helmich von Mallinckrodt', '赫尔米希·冯·马林克罗特', 1459, 1468, 'probable', 'war with Pskov (1459–1463)', '与普斯科夫之战（1459—1463年）'),
        ('Andreas Pepler', '安德烈亚斯·佩普勒', 1468, 1473, 'probable', '', ''),
        ('Johannes Bertkow', '约翰内斯·贝特科', 1473, 1485, 'probable', 'treaty with Pskov (1474)', '与普斯科夫之条约（1474年）'),
        ('Dietrich Hake', '迪特里希·哈克', 1485, 1498, 'probable', '', ''),
        ('Johannes von der Rope', '约翰内斯·冯·德·罗佩', 1499, 1505, 'probable', '', ''),
        ('Gerhard Schrove', '格哈德·施罗夫', 1505, 1513, 'probable', '', ''),
        ('Johannes Duesborg', '约翰内斯·杜斯堡', 1513, 1514, 'probable', '', ''),
        ('Christian Bomhower', '克里斯蒂安·邦霍沃', 1514, 1518, 'probable', '', ''),
        ('Johannes Blankenfeld', '约翰内斯·布兰肯费尔德', 1518, 1527, 'probable', 'archbishop of Riga from 1524', '1524年起为里加大主教'),
        ('Johannes Bey', '约翰内斯·贝', 1528, 1543, 'probable', 'Tacitus from 1532', '塔西佗作1532年起'),
        ('Jodokus von der Recke', '约多库斯·冯·德·雷克', 1544, 1551, 'probable', 'Tacitus to 1554', '塔西佗作至1554年'),
        ('Hermann Wesel', '赫尔曼·韦塞尔', 1552, 1558, 'probable', 'taken to Russia after the fall of Dorpat (1558); enwiki to 1560', '多尔帕特陷落后被押往俄国（1558年）；英文维基作至1560年')]:
    R(DOR, None, en, zh, s, e, PB, **EX, cert=cert, src=DS, lst=LDO, x_en=xe, x_zh=xz)

# --- Courland (enwiki "Duchy of Courland and Semigallia" table; ruwiki "Курляндия и Семигалия"; D5 a, D6 a)
LCO = ('enwiki "Duchy of Courland and Semigallia"; ruwiki "Курляндия и Семигалия"', '英文维基“库尔兰与瑟米加利亚公国”；俄文维基“库尔兰与瑟米加利亚”')
CS = WR + ';' + BRIT_COU
for en, zh, s, e, t, role, xe, xz in [
        ('Gotthard Kettler', '戈特哈德·克特勒', 1561, 1587, DK, 'monarch', 'duke from 28 November 1561; died 17 May 1587', '1561年11月28日起为公爵；卒于1587年5月17日'),
        ('Friedrich Kettler', '弗里德里希·克特勒', 1587, 1642, DK, 'monarch', 'jointly with Wilhelm; in Semigallia (Mitau) after the division of 1596, sole duke from 1616', '与威廉共治；1596年分治后据瑟米加利亚（米陶），1616年起独治'),
        ('Wilhelm Kettler', '威廉·克特勒', 1587, 1616, DK, 'monarch', 'jointly with Friedrich; in Courland (Goldingen) from 1596; deposed by the Polish commission (1616) (ruwiki; not in enwiki\'s table)', '与弗里德里希共治；1596年起据库尔兰（戈尔丁根）；为波兰委员会所废（1616年）（俄文维基；英文维基表未载）'),
        ('Jacob Kettler', '雅各布·克特勒', 1642, 1658, DK, 'monarch', 'son of Wilhelm; captured by the Swedes (10 October 1658)', '威廉之子；为瑞典人所俘（1658年10月10日）'),
        ('Jacob Kettler', '雅各布·克特勒', 1660, 1682, DK, 'monarch', 'restored by the Peace of Oliva (1660); died 1 January 1682', '依奥利瓦和约复位（1660年）；卒于1682年1月1日'),
        ('Friedrich Casimir Kettler', '弗里德里希·卡西米尔·克特勒', 1682, 1698, DK, 'monarch', 'died 22 January 1698', '卒于1698年1月22日'),
        ('Friedrich Wilhelm Kettler', '弗里德里希·威廉·克特勒', 1698, 1701, DK, 'monarch', 'a minor under his uncle Ferdinand; abroad during the occupation; married Anna Ivanovna (1710), died 21 January 1711', '幼主，由其叔斐迪南摄政；占领期间居国外；娶安娜·伊万诺芙娜（1710年），卒于1711年1月21日'),
        ('Ferdinand Kettler', '斐迪南·克特勒', 1698, 1701, RG, 'regent', 'regent for his nephew, fled to Danzig at the Swedish occupation (1701); nominal duke 1711–1737', '为其侄摄政，瑞典占领时奔但泽（1701年）；1711—1737年为名义公爵')]:
    R(COU, None, en, zh, s, e, t, role, **EX, src=CS, lst=LCO, x_en=xe, x_zh=xz)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)
assert not any(r['title_id'] == 'title.duke_wanggong' for r in d.t['rulers'])
d.delete_term('titles', 'title.duke_wanggong', reason='left unused after Mindaugas\' row moved to title.grand_duke (V12) (S221)', source=W)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
T, F = 'true', 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s or a), min(b, e or b)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else F, nen, nzh, cert, src)
            first = False
# Lithuania
A(LIT, 'government_type', 'gov.mon', '', 0, 0, T, 'Hereditary monarchy of the grand dukes (Gediminids from c. 1285); the Council of Lords from the 15th century (privilege of 1492) and the Seimas from the 1440s',
  '大公之世袭君主制（约1285年起为格迪米纳斯王朝）；15世纪起有贵族院（1492年特权状），1440年代起有议会', src=WR)
A(LIT, 'religion', 'rel.baltic_paganism', 'official', 0, 1387, F, 'Lithuanian polytheism, the state religion until the conversion of 1387 (Mindaugas was a Catholic in 1251–c. 1261)', '立陶宛多神教，1387年皈依前之国教（明道加斯于1251—约1261年为天主教徒）', src=WR)
A(LIT, 'religion', 'rel.catholicism', 'official', 1387, 0, T, 'Catholic Christianity from the conversion of 1387 (Vilnius bishopric)', '1387年皈依起之天主教（维尔纽斯主教区）', src=WR)
A(LIT, 'religion', 'rel.eastern_orthodoxy', 'majority', 1345, 0, F, 'Eastern Orthodoxy of the Ruthenian majority of the population', '人口中占多数之罗斯人之东正教', cert='disputed', src=WR)
A(LIT, 'language', 'lang.ruthenian', 'official', 0, 0, T, 'Ruthenian, the chancery language of the grand dukes (the Lithuanian Metrica, the Statutes)', '鲁塞尼亚语，大公文书院之语言（《立陶宛档册》《立陶宛法典》）', src=WR)
A(LIT, 'language', 'lang.latin', 'official', 0, 0, F, 'Latin, for letters and treaties with the West (Gediminas\' letters, 1323)', '拉丁语，用于对西方之书信与条约（格迪米纳斯书信，1323年）', src=W)
A(LIT, 'ethnic_group', 'eth.lithuanian', 'ruling', 0, 0, T, 'Lithuanians (the grand dukes and the Lithuanian lords)', '立陶宛人（大公与立陶宛贵族）', src=WR)
A(LIT, 'ethnic_group', 'eth.rus', 'majority', 1345, 0, F, 'Ruthenians of the East Slavic lands, the majority of the population', '东斯拉夫诸地之罗斯人，占人口多数', cert='disputed', src=WR)
A(LIT, 'capital', 'place.kernave', 'seat', 0, 1321, F, 'Kernavė, the first known residence of the grand dukes (attested 1279); Mindaugas\' seat (Voruta) is unlocated', '克尔纳韦，大公之最早已知驻地（1279年见于记载）；明道加斯之驻地（沃鲁塔）位置不明', cert='disputed', src=W)
A(LIT, 'capital', 'place.trakai', 'seat', 1321, 1323, F, 'Trakai (c. 1321–1323)', '特拉凯（约1321—1323年）', cert='disputed', src=W)
A(LIT, 'capital', 'place.vilnius', 'seat', 1323, 0, T, 'Vilnius, the capital from Gediminas\' letters of 1323', '维尔纽斯，自格迪米纳斯1323年书信起为都', src=WR)
# Livonian Order
A(ORD, 'government_type', 'gov.theocracy', '', 0, 0, T, 'Military religious order: the master elected for life by the chapter (confirmed by the grand master, 1237–1525) and its commanders and advocates over about 40 districts',
  '宗教骑士团：团长由团员大会终身选任（1237—1525年经大团长确认），其分团长与执行官治理约40个辖区', src=WR)
A(ORD, 'religion', 'rel.catholicism', 'official', 0, 0, T, 'Catholic Christianity (the Reformation spread in Livonia from the 1520s; Kettler turned Lutheran in 1561)', '天主教（宗教改革自1520年代传入立窝尼亚；克特勒于1561年改宗路德宗）', src=WR)
A(ORD, 'language', 'lang.middle_low_german', 'official', 0, 0, T, 'Middle Low German, the language of the Order\'s administration and the towns', '中古低地德语，骑士团行政与城市之语言', src=W)
A(ORD, 'language', 'lang.latin', 'official', 0, 0, F, 'Latin, for charters and diplomacy', '拉丁语，用于特许状与外交', src=W)
A(ORD, 'ethnic_group', 'eth.german', 'ruling', 0, 0, T, 'German knights, mostly from Westphalia and the Rhineland', '德意志骑士，多来自威斯特法伦与莱茵兰', src=WR)
A(ORD, 'ethnic_group', 'eth.latvian', 'major', 1290, 0, F, 'The Latvian-speaking peasantry (Latgalians, Semigallians, Curonians, Livs)', '说拉脱维亚语之农民（拉特加莱人、瑟米加利亚人、库尔人、利沃人）', cert='disputed', src=W)
A(ORD, 'ethnic_group', 'eth.estonian', 'major', 1346, 0, F, 'The Estonian peasantry, from the purchase of northern Estonia (1346)', '爱沙尼亚农民，自购得北爱沙尼亚（1346年）起', cert='disputed', src=W)
A(ORD, 'capital', 'place.cesis', 'seat', 0, 1330, F, 'Wenden, the headquarters of the Sword Brothers (from 1208/1209) and of the early masters', '文登，宝剑骑士团（1208/1209年起）及早期团长之总部', cert='disputed', src=W)
A(ORD, 'capital', 'place.riga', 'seat', 1330, 1470, T, 'The Order\'s castle at Riga, the master\'s residence until 1470', '里加之骑士团城堡，至1470年为团长驻地', src=W + ';' + ADW_RIG)
A(ORD, 'capital', 'place.viljandi', 'seat', 1470, 1484, F, 'Fellin', '费林', src=W + ';' + ADW_RIG)
A(ORD, 'capital', 'place.cesis', 'seat', 1484, 0, F, 'Wenden, the master\'s residence from 1484', '文登，1484年起为团长驻地', src=W + ';' + ADW_RIG)
# Riga
A(RIG, 'government_type', 'gov.theocracy', '', 0, 0, T, 'Prince-bishopric: the (arch)bishop with the cathedral chapter of twelve canons, and from 1432 a council of six canons and six vassals', '亲王主教国：（大）主教偕十二名教士之主教座堂教士团，1432年起有六名教士与六名附庸组成之议会', src=R_)
A(RIG, 'religion', 'rel.catholicism', 'official', 0, 0, T, 'Catholic Christianity (the city of Riga turned Lutheran in the 1520s)', '天主教（里加城于1520年代改宗路德宗）', src=WR)
A(RIG, 'language', 'lang.middle_low_german', 'official', 0, 0, T, 'Middle Low German', '中古低地德语', src=W)
A(RIG, 'language', 'lang.latin', 'official', 0, 0, F, 'Latin', '拉丁语', src=W)
A(RIG, 'ethnic_group', 'eth.german', 'ruling', 0, 0, T, 'German clergy and vassals', '德意志教士与附庸', src=WR)
A(RIG, 'ethnic_group', 'eth.latvian', 'major', 0, 0, F, 'The Latvian-speaking peasantry (Livs, Latgalians)', '说拉脱维亚语之农民（利沃人、拉特加莱人）', cert='disputed', src=W)
A(RIG, 'capital', 'place.riga', 'seat', 0, 1330, F, 'Riga, the bishop\'s court beside the cathedral', '里加，主教座堂旁之主教宫廷', src=R_)
A(RIG, 'capital', 'place.koknese', 'seat', 1330, 1420, F, 'Kokenhusen, Ronneburg and Lemsal as residences after the loss of Riga', '失里加后以科肯胡森、龙内堡与莱姆萨尔为驻地', cert='disputed', src=R_)
A(RIG, 'capital', 'place.rauna', 'seat', 1420, 0, T, 'Ronneburg, the capital from 1420 (the archbishops moved between Ronneburg, Lemsal and Kokenhusen in the year)', '龙内堡，1420年起为都（大主教一年中轮居龙内堡、莱姆萨尔与科肯胡森）', src=R_)
# Dorpat
A(DOR, 'government_type', 'gov.theocracy', '', 0, 0, T, 'Prince-bishopric: the bishop elected by the cathedral chapter, with his vassals (Stiftsritterschaft)', '亲王主教国：主教由主教座堂教士团选出，并有其附庸（教区骑士团）', src=WR)
A(DOR, 'religion', 'rel.catholicism', 'official', 0, 0, T, 'Catholic Christianity (Orthodox Setos in the east)', '天主教（东部有信东正教之塞托人）', src=WR)
A(DOR, 'language', 'lang.middle_low_german', 'official', 0, 0, T, 'Middle Low German', '中古低地德语', src=W)
A(DOR, 'language', 'lang.latin', 'official', 0, 0, F, 'Latin', '拉丁语', src=W)
A(DOR, 'ethnic_group', 'eth.german', 'ruling', 0, 0, T, 'German clergy and vassals', '德意志教士与附庸', src=WR)
A(DOR, 'ethnic_group', 'eth.estonian', 'majority', 0, 0, F, 'The Estonian peasantry of Ugandi', '乌甘迪之爱沙尼亚农民', cert='disputed', src=W)
A(DOR, 'capital', 'place.tartu', 'seat', 0, 0, T, 'Dorpat (Tartu)', '多尔帕特（塔尔图）', src=WR)
# Courland
A(COU, 'government_type', 'gov.mon', '', 0, 0, T, 'Hereditary duchy of the Kettlers under the Polish crown, with the Landtag at Mitau and four high councillors (Oberräte)', '波兰王室治下克特勒家族之世袭公国，有米陶邦议会与四名高级顾问（上议官）', src=WR)
A(COU, 'religion', 'rel.protestantism', 'official', 0, 0, T, 'Lutheranism (church orders of 1570)', '路德宗（1570年教会章程）', src=WR)
A(COU, 'language', 'lang.german', 'official', 0, 0, T, 'German', '德语', src=W)
A(COU, 'ethnic_group', 'eth.german', 'ruling', 0, 0, T, 'Baltic German dukes and nobility', '波罗的德意志公爵与贵族', src=W)
A(COU, 'ethnic_group', 'eth.latvian', 'majority', 0, 0, F, 'The Latvian peasantry, enserfed by the Privilegium Gotthardinum (1570)', '拉脱维亚农民，依《戈特哈德特权状》（1570年）沦为农奴', cert='disputed', src=W)
A(COU, 'capital', 'place.jelgava', 'seat', 0, 0, T, 'Mitau', '米陶', src=WR)
A(COU, 'capital', 'place.kuldiga', 'secondary', 1596, 1616, F, 'Goldingen, Duke Wilhelm\'s residence in the Courland half', '戈尔丁根，威廉公爵于库尔兰半部之驻地', src=R_)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives before the 16th century).', '人口：估计（数量级；16世纪前无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh, psrc=W, pen=EPOP[0], pzh=EPOP[1]):
    return (a, ay, am, asrc, ac, p, py, 'estimate', psrc, 'disputed', aen + ' ' + pen, azh + pzh)
def E(a, ay, p, aen, azh, src=W, **kw):
    return M(a, ay, 'estimate', src, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh, **kw)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', **kw):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里。' + azh, **kw)
LPOP = ('Population: estimate (the enwiki infobox gives 400,000 in 1260 and 2.5 million in 1430, after Lithuanian historiography; interpolated).', '人口：估计（英文维基信息框据立陶宛史学作1260年40万、1430年250万；其间插值）。')
MEAS = {
    LIT: [G(166.5, 1255, 0.4, 'Grand Duchy of Lithuania', '1250–1259', pen=LPOP[0], pzh=LPOP[1]),
          G(91.1, 1280, 0.4, 'Grand Duchy of Lithuania', '1272–1293', 'The enwiki infobox gives 200,000 km² for 1260.', '英文维基信息框作1260年20万平方公里。', pen=LPOP[0], pzh=LPOP[1]),
          G(282.7, 1330, 0.8, 'Grand Duchy of Lithuania', '1326–1351', pen=LPOP[0], pzh=LPOP[1]),
          G(763.8, 1370, 1.8, 'Grand Duchy of Lithuania', '1363–1374', pen=LPOP[0], pzh=LPOP[1]),
          G(811.3, 1388, 2.0, 'Grand Duchy of Lithuania', '1385–1394', pen=LPOP[0], pzh=LPOP[1]),
          G(801.6, 1418, 2.4, 'Grand Duchy of Lithuania', '1415–1421', 'The enwiki infobox gives 930,000 km² for 1430 (with the steppe to the Black Sea).', '英文维基信息框作1430年93万平方公里（含至黑海之草原）。', pen=LPOP[0], pzh=LPOP[1]),
          G(746.4, 1435, 2.5, 'Grand Duchy of Lithuania', '1431–1439', pen=LPOP[0], pzh=LPOP[1]),
          G(746.6, 1445, 2.6, 'Grand Duchy of Lithuania', '1440–1449', 'Cliopatria draws Lithuania with Poland as "House of Jagiellon" from 1450.', 'Cliopatria自1450年起将立陶宛与波兰合绘为“House of Jagiellon”。', pen=LPOP[0], pzh=LPOP[1]),
          E(600, 1500, 2.5, 'the grand duchy before the losses of 1503 (Cliopatria\'s "House of Jagiellon" combines it with Poland).', '1503年失地前之大公国（Cliopatria之“House of Jagiellon”与波兰合绘）。',
            pen='Population: estimate (order of magnitude; the enwiki infobox gives 1.7 million in 1572 after the Ukrainian lands passed to Poland).', pzh='人口：估计（数量级；英文维基信息框作乌克兰诸地归波兰后之1572年170万）。'),
          E(560, 1540, 2.7, 'the grand duchy after the losses of 1503 and 1514 and before the transfers of 1569 (the enwiki infobox gives 320,000 km² in 1572, after them).', '1503与1514年失地后、1569年转让前之大公国（英文维基信息框作转让后之1572年32万平方公里）。',
            pen='Population: estimate (order of magnitude; the enwiki infobox gives 1.7 million in 1572 after the Ukrainian lands passed to Poland).', pzh='人口：估计（数量级；英文维基信息框作乌克兰诸地归波兰后之1572年170万）。')],
    ORD: [E(30, 1230, 0.09, 'the Sword Brothers\' third of the conquered land with Estonia\'s south; Cliopatria\'s "Livonian Brothers of the Sword" (68.1 thousand km², 1227–1235) draws all crusader Livonia.', '宝剑骑士团所得三分之一征服地连同南爱沙尼亚；Cliopatria之“Livonian Brothers of the Sword”（68.1千平方公里，1227—1235年）绘全部十字军立窝尼亚。', src=CLIO),
          E(45, 1265, 0.15, 'the Order\'s Livonian, Estonian and Curonian districts after the division of Courland (1253).', '库尔兰分割（1253年）后骑士团之立窝尼亚、爱沙尼亚与库尔兰诸辖区。'),
          E(54, 1320, 0.2, 'with Semigallia, before northern Estonia.', '含瑟米加利亚，未含北爱沙尼亚。'),
          E(67, 1390, 0.3, 'about 67,000 km² after the purchase of Estonia (enwiki "Terra Mariana"); Cliopatria\'s "Livonian Conference" (116.3 thousand km², 1422–1511) draws all Livonia.', '购得爱沙尼亚后约6.7万平方公里（英文维基“Terra Mariana”）；Cliopatria之“Livonian Conference”（116.3千平方公里，1422—1511年）绘全部立窝尼亚。', src=W + ';' + CLIO),
          E(67, 1480, 0.35, 'about 67,000 km² (enwiki "Terra Mariana").', '约6.7万平方公里（英文维基“Terra Mariana”）。'),
          E(67, 1540, 0.4, 'about 67,000 km² (enwiki "Terra Mariana").', '约6.7万平方公里（英文维基“Terra Mariana”）。')],
    RIG: [E(18.4, 1230, 0.04, 'about 18,400 km² (ruwiki; enwiki 18,000 km²).', '约18,400平方公里（俄文维基；英文维基作18,000平方公里）。', src=R_),
          E(18.4, 1290, 0.06, 'about 18,400 km² (ruwiki).', '约18,400平方公里（俄文维基）。', src=R_),
          E(18.4, 1360, 0.07, 'about 18,400 km² (ruwiki).', '约18,400平方公里（俄文维基）。', src=R_),
          E(18.4, 1420, 0.08, 'about 18,400 km² (ruwiki).', '约18,400平方公里（俄文维基）。', src=R_),
          E(18.4, 1500, 0.1, 'about 18,400 km² (ruwiki).', '约18,400平方公里（俄文维基）。', src=R_)],
    DOR: [E(9.6, 1300, 0.04, 'about 9,600 km² (ruwiki).', '约9,600平方公里（俄文维基）。', src=R_),
          E(9.6, 1420, 0.05, 'about 9,600 km² (ruwiki).', '约9,600平方公里（俄文维基）。', src=R_),
          E(9.6, 1510, 0.065, 'about 9,600 km² (ruwiki).', '约9,600平方公里（俄文维基）。', src=R_)],
    COU: [E(25, 1575, 0.13, 'the duchy without Pilten and Grobiņa.', '不含皮尔滕与格罗宾之公国。'),
          E(27.3, 1620, 0.18, 'with Grobiņa; the enwiki infobox gives 27,290 km².', '含格罗宾；英文维基信息框作27,290平方公里。'),
          E(27.3, 1650, 0.2, 'the enwiki infobox gives 27,290 km² (Cliopatria\'s "Duchy of Courland" polygon, 28.2 thousand km², starts in 1734).', '英文维基信息框作27,290平方公里（Cliopatria之“Duchy of Courland”多边形28.2千平方公里，始于1734年）。'),
          E(27.3, 1670, 0.19, 'the enwiki infobox gives 27,290 km².', '英文维基信息框作27,290平方公里。'),
          E(27.3, 1690, 0.21, 'the enwiki infobox gives 27,290 km² (about 200,000 people in 1794).', '英文维基信息框作27,290平方公里（1794年约20万人）。')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
GRADED = LEG + ADDS
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Enfeoffment of Albert with Livonia and the partition of 1207', '阿尔伯特受封立窝尼亚与1207年分地', 'evt.treaty', 1207, 1207, [(RIG, 'party', 'start'), (ORD, 'party', 'start')],
     'Philip of Swabia enfeoffed Bishop Albert with Livonia as a principality of the Empire (2 February 1207), and Albert granted the Sword Brothers a third of the conquered land (confirmed by Innocent III, 1210).',
     '施瓦本的菲利普以立窝尼亚为帝国公国封授主教阿尔伯特（1207年2月2日），阿尔伯特授宝剑骑士团以所征服土地之三分之一（英诺森三世1210年确认）。', dict(source='enwiki;ruwiki')),
    ('Siege of Tarbatu (1224)', '塔尔巴图之围（1224年）', 'evt.siege', 1224, 1224, [(DOR, 'party', 'start'), (ORD, 'party', '')],
     'The crusaders took the Estonian and Rus\' stronghold of Tarbatu (Yuryev) and killed Prince Vyachko; Bishop Hermann made Dorpat his seat.', '十字军攻取爱沙尼亚人与罗斯人之要塞塔尔巴图（尤里耶夫），杀维亚奇科王公；主教赫尔曼以多尔帕特为驻地。', dict(source='enwiki;ruwiki')),
    ('Battle of Saule', '绍莱之战', 'evt.battle', 1236, 1236, [(ORD, 'party', ''), (LIT, 'party', '')],
     'Samogitians and Semigallians destroyed the army of the Sword Brothers and killed Master Volkwin (22 September 1236); the survivors were merged into the Teutonic Order (1237).', '萨莫吉希亚人与瑟米加利亚人歼灭宝剑骑士团之军，杀团长福尔克温（1236年9月22日）；幸存者并入条顿骑士团（1237年）。', {}),
    ('Merger of the Sword Brothers into the Teutonic Order', '宝剑骑士团并入条顿骑士团', 'evt.unification', 1237, 1237, [(ORD, 'party', 'phase'), (TEU, 'party', '')],
     'Gregory IX incorporated the surviving Sword Brothers into the Teutonic Order (12 May 1237); Hermann Balk became master in Livonia, and Denmark recovered northern Estonia at Stensby (1238).', '格列高利九世将幸存之宝剑骑士团并入条顿骑士团（1237年5月12日）；赫尔曼·巴尔克任立窝尼亚团长，丹麦依斯滕斯比条约（1238年）收回北爱沙尼亚。', dict(source='enwiki;ruwiki;' + BRIT_SWO)),
    ('Coronation of Mindaugas', '明道加斯加冕', 'evt.succession', 1253, 1253, [(LIT, 'party', '')],
     'Mindaugas, baptised in 1251 and recognised by Innocent IV, was crowned king of Lithuania with his wife Morta (1253).', '明道加斯1251年受洗并获英诺森四世承认，1253年与其妻莫尔塔加冕为立陶宛国王。', {}),
    ('Elevation of Riga to an archbishopric', '里加升为大主教区', 'evt.reform', 1255, 1255, [(RIG, 'party', 'phase')],
     'Alexander IV made Riga a metropolitan see under Albert Suerbeer, with the Livonian and Prussian bishoprics as suffragans (1255).', '亚历山大四世以里加为都主教座，由阿尔伯特·苏尔比尔主之，以立窝尼亚与普鲁士诸主教区为属教区（1255年）。', {}),
    ('Battle of Durbe', '杜尔贝之战', 'evt.battle', 1260, 1260, [(ORD, 'party', ''), (LIT, 'party', '')],
     'Samogitians routed the Livonian and Prussian knights at Durbe in Courland (13 July 1260), killing Master Burkhard von Hornhausen; the Curonians, Prussians and Semigallians rose.', '萨莫吉希亚人于库尔兰杜尔贝击溃立窝尼亚与普鲁士骑士（1260年7月13日），杀团长布克哈德·冯·霍恩豪森；库尔人、普鲁士人与瑟米加利亚人起事。', {}),
    ('Assassination of Mindaugas', '明道加斯遇刺', 'evt.assassination', 1263, 1263, [(LIT, 'party', 'phase')],
     'Treniota and Daumantas murdered Mindaugas and two of his sons (12 September 1263).', '特雷尼奥塔与道曼塔斯杀明道加斯及其二子（1263年9月12日）。', {}),
    ('Battle of Turaida (1298)', '图拉伊达之战（1298年）', 'evt.battle', 1298, 1298, [(ORD, 'party', ''), (LIT, 'party', ''), (RIG, 'party', '')],
     'Vytenis\' Lithuanians, allied with the city and archbishop of Riga, defeated the Order at Turaida and killed Master Bruno (1 June 1298).', '维特尼斯之立陶宛人与里加城及大主教结盟，于图拉伊达击败骑士团，杀团长布鲁诺（1298年6月1日）。', {}),
    ('Surrender of Riga to the Order (1330)', '里加向骑士团投降（1330年）', 'evt.siege', 1330, 1330, [(ORD, 'party', ''), (RIG, 'party', 'phase')],
     'After a long siege the city of Riga submitted to Master Eberhard von Monheim (March 1330) and built him a castle; the archbishop withdrew to the papal court.', '经久围，里加城降于团长埃伯哈德·冯·蒙海姆（1330年3月），为之筑城堡；大主教退居教廷。', dict(source='enwiki;ruwiki')),
    ('Sale of the Duchy of Estonia to the Teutonic Order', '爱沙尼亚公国售予条顿骑士团', 'evt.treaty', 1346, 1346, [(ORD, 'party', ''), (DEN, 'party', '')],
     'After the St George\'s Night Uprising (1343) Valdemar IV of Denmark sold northern Estonia to the Teutonic Order (29 August 1346), which passed it to the Livonian branch (1347).', '圣乔治之夜起义（1343年）后，丹麦瓦尔德马四世将北爱沙尼亚售予条顿骑士团（1346年8月29日），后者交予立窝尼亚分支（1347年）。', {}),
    ('Union of Krewo', '克列沃联合', 'evt.treaty', 1385, 1385, [(LIT, 'party', ''), (POL, 'party', '')],
     'Jogaila undertook to accept Catholicism, convert Lithuania and join it to the Polish crown on marrying Jadwiga (14 August 1385); he was crowned king of Poland in 1386.', '约盖拉承诺娶雅德维加时皈依天主教、使立陶宛皈依并与波兰王室联合（1385年8月14日）；1386年加冕为波兰国王。', {}),
    ('Lithuanian Civil War (1381–1384)', '立陶宛内战（1381—1384年）', 'evt.civil_war', 1381, 1384, [(LIT, 'party', 'phase')],
     'Kęstutis seized Vilnius and deposed Jogaila (1381); Jogaila recovered it, and Kęstutis died in captivity at Kreva (1382); Vytautas fought on with the Teutonic Order until 1384.', '凯斯图蒂斯夺取维尔纽斯并废约盖拉（1381年）；约盖拉复夺之，凯斯图蒂斯死于克列瓦囚所（1382年）；维陶塔斯借条顿骑士团之助续战至1384年。', {}),
    ('Ostrów Agreement', '奥斯特鲁夫协议', 'evt.treaty', 1392, 1392, [(LIT, 'party', '')],
     'Jogaila and Vytautas ended the civil war of 1389–1392: Vytautas ruled Lithuania for his cousin (5 August 1392), as grand duke from the Pact of Vilnius and Radom (1401).', '约盖拉与维陶塔斯结束1389—1392年内战：维陶塔斯代其堂兄统治立陶宛（1392年8月5日），依维尔纽斯与拉多姆协定（1401年）为大公。', {}),
    ('Battle of the Vorskla River', '沃尔斯克拉河之战', 'evt.battle', 1399, 1399, [(LIT, 'party', ''), (GH, 'party', '')],
     'Edigu and Temür Qutlugh routed Vytautas and his ally Tokhtamysh on the Vorskla (12 August 1399).', '额迪古与帖木儿·忽都鲁于沃尔斯克拉河击溃维陶塔斯及其盟友脱脱迷失（1399年8月12日）。', {}),
    ('Battle of Grunwald', '格伦瓦尔德之战', 'evt.battle', 1410, 1410, [(LIT, 'party', ''), (POL, 'party', ''), (TEU, 'party', '')],
     'The Polish and Lithuanian armies of Jogaila and Vytautas defeated the Teutonic Order and killed Grand Master Ulrich von Jungingen (15 July 1410); the Livonian branch stayed neutral.', '约盖拉与维陶塔斯之波兰与立陶宛军击败条顿骑士团，杀大团长乌尔里希·冯·容金根（1410年7月15日）；立窝尼亚分支中立。', {}),
    ('Treaty of Melno', '梅尔诺条约', 'evt.treaty', 1422, 1422, [(LIT, 'party', ''), (POL, 'party', ''), (TEU, 'party', '')],
     'The Teutonic Order ceded Samogitia to Lithuania for good (27 September 1422), fixing the border that lasted to 1918.', '条顿骑士团将萨莫吉希亚永久割予立陶宛（1422年9月27日），所定边界延续至1918年。', {}),
    ('Battle of Wiłkomierz', '维尔科梅日之战', 'evt.battle', 1435, 1435, [(LIT, 'party', ''), (ORD, 'party', 'phase')],
     'Sigismund Kęstutaitis\' army defeated Švitrigaila and his Livonian allies at Pabaiskas (1 September 1435), killing Master Franco Kerskorff; the Livonian estates made the Walk agreement (4 December).', '日基蒙塔斯·凯斯图泰蒂斯之军于帕拜斯卡斯击败什维特里盖拉及其立窝尼亚盟友（1435年9月1日），杀团长弗兰科·克斯科夫；立窝尼亚诸等级订瓦尔克协定（12月4日）。', {}),
    ('Treaty of Kirchholm', '基尔希霍尔姆条约', 'evt.treaty', 1452, 1452, [(RIG, 'party', 'phase'), (ORD, 'party', '')],
     'Archbishop Silvester and the Order agreed to share the lordship over the city of Riga (30 November 1452).', '大主教西尔维斯特与骑士团议定共治里加城（1452年11月30日）。', dict(source='enwiki;ruwiki;' + ADW_RIG)),
    ('Treaty of Pskov and Dorpat (1463)', '普斯科夫—多尔帕特条约（1463年）', 'evt.treaty', 1463, 1463, [(DOR, 'party', 'phase'), (PSK, 'party', '')],
     'Pskov and the bishop of Dorpat ended the war of 1459–1463 over a disputed border; the treaty named a duty owed by the bishop to the grand princes, the later "Dorpat tribute".', '普斯科夫与多尔帕特主教结束1459—1463年之边界争端战争；条约载主教对大公所负之税，即后来之“尤里耶夫贡赋”。', dict(source='enwiki;ruwiki;' + BEL_DOR, certainty='disputed')),
    ('Battle of Vedrosha', '韦德罗沙河之战', 'evt.battle', 1500, 1500, [(LIT, 'party', ''), (MOS, 'party', '')],
     'Ivan III\'s army routed the Lithuanians and captured Hetman Konstanty Ostrogski (14 July 1500); the truce of 1503 left Moscow a third of the grand duchy.', '伊凡三世之军击溃立陶宛人，俘统帅康斯坦丁·奥斯特罗格斯基（1500年7月14日）；1503年休战使莫斯科得大公国三分之一。', {}),
    ('Battle of Smolino', '斯莫利诺之战', 'evt.battle', 1502, 1502, [(ORD, 'party', ''), (MOS, 'party', '')],
     'Wolter von Plettenberg defeated a larger Muscovite army near Pskov (13 September 1502); peace followed in 1503.', '沃尔特·冯·普莱滕贝格于普斯科夫附近击败更大之莫斯科军（1502年9月13日）；1503年议和。', {}),
    ('Battle of Orsha', '奥尔沙之战', 'evt.battle', 1514, 1514, [(LIT, 'party', ''), (POL, 'party', ''), (MOS, 'party', '')],
     'Konstanty Ostrogski\'s Polish-Lithuanian army defeated the Muscovites (8 September 1514), but Smolensk, lost that summer, was not recovered.', '康斯坦丁·奥斯特罗格斯基之波兰—立陶宛军击败莫斯科军（1514年9月8日），然是年夏所失之斯摩棱斯克未能收复。', {}),
    ('Treaty of Kraków and the secularisation of Prussia', '克拉科夫条约与普鲁士世俗化', 'evt.treaty', 1525, 1525, [(ORD, 'affected', 'phase'), (TEU, 'party', ''), (POL, 'party', '')],
     'Grand Master Albert of Brandenburg secularised the Order\'s Prussia as a Polish fief (10 April 1525); the Livonian branch went on as an autonomous order under Plettenberg.', '大团长勃兰登堡的阿尔布雷希特将骑士团之普鲁士世俗化为波兰封地（1525年4月10日）；立窝尼亚分支在普莱滕贝格领导下作为自治骑士团延续。', dict(source='enwiki;' + BRIT_SWO)),
    ('First Statute of Lithuania', '第一部《立陶宛法典》', 'evt.constitution', 1529, 1529, [(LIT, 'party', '')],
     'Sigismund I promulgated the first codification of the grand duchy\'s law (1529), followed by the Second Statute (1566).', '齐格蒙特一世颁布大公国法律之第一次编纂（1529年），1566年继以第二部法典。', {}),
    ('Treaty of Pozvol', '波兹沃尔条约', 'evt.treaty', 1557, 1557, [(ORD, 'party', ''), (LIT, 'party', ''), (RIG, 'party', '')],
     'After the coadjutor feud the Order made peace with Sigismund II Augustus and restored Archbishop Wilhelm (14 September 1557), with an alliance against Moscow.', '助理主教之争后，骑士团与齐格蒙特二世·奥古斯特议和，复立大主教威廉（1557年9月14日），并结盟对抗莫斯科。', {}),
    ('Siege of Dorpat (1558)', '多尔帕特之围（1558年）', 'evt.siege', 1558, 1558, [(DOR, 'party', 'end'), (MOS, 'party', '')],
     'Pyotr Shuisky\'s army took Dorpat (18 July 1558) after Ivan IV\'s demand for the tribute; Bishop Hermann Wesel was taken to Russia.', '伊凡四世索贡后，彼得·舒伊斯基之军取多尔帕特（1558年7月18日）；主教赫尔曼·韦塞尔被押往俄国。', {}),
    ('Battle of Ergeme', '埃尔格梅之战', 'evt.battle', 1560, 1560, [(ORD, 'party', ''), (MOS, 'party', '')],
     'The Russians destroyed the last field army of the Livonian Order near Ergeme (2 August 1560) and then took Fellin with the former master Fürstenberg.', '俄军于埃尔格梅附近歼灭立窝尼亚骑士团最后之野战军（1560年8月2日），继取费林，俘前团长菲尔斯滕贝格。', {}),
    ('Union of Vilnius (1561)', '维尔纽斯联合（1561年）', 'evt.treaty', 1561, 1561, [(ORD, 'party', 'end'), (RIG, 'party', 'end'), (COU, 'party', 'start'), (LIT, 'party', '')],
     'By the Pacta subiectionis (28 November 1561) Gotthard Kettler, Archbishop Wilhelm and the Livonian estates submitted to Sigismund II Augustus; the Order was dissolved and Kettler became duke of Courland.', '依《臣服条约》（1561年11月28日），戈特哈德·克特勒、大主教威廉与立窝尼亚诸等级臣服于齐格蒙特二世·奥古斯特；骑士团解散，克特勒成为库尔兰公爵。', dict(source='enwiki;ruwiki;' + BRIT_COU)),
    ('Union of Lublin', '卢布林联合', 'evt.unification', 1569, 1569, [(LIT, 'party', 'end'), (POL, 'party', 'end'), (PLC, 'party', 'start')],
     'The common Sejm at Lublin joined the Kingdom of Poland and the Grand Duchy of Lithuania in one Commonwealth with a common elected king and Sejm (1 July 1569).', '卢布林共同议会将波兰王国与立陶宛大公国合为一联邦，共推一君、共设议会（1569年7月1日）。', dict(source='enwiki;' + BRIT_LIT)),
    ('Division of Courland (1596)', '库尔兰分治（1596年）', 'evt.partition', 1596, 1596, [(COU, 'party', 'phase')],
     'Dukes Friedrich and Wilhelm divided the duchy: Friedrich took Semigallia with Mitau, Wilhelm Courland with Goldingen.', '弗里德里希与威廉二公分治公国：弗里德里希得瑟米加利亚与米陶，威廉得库尔兰与戈尔丁根。', dict(source='enwiki;ruwiki')),
    ('Courland colony on the Gambia', '库尔兰之冈比亚河殖民地', 'evt.annexation', 1651, 1651, [(COU, 'party', '')],
     'Duke Jacob\'s ships founded Fort Jacob on St Andrew\'s Island in the Gambia (1651); Tobago followed (1654).', '雅各布公爵之船队于冈比亚河圣安德鲁岛建雅各布堡（1651年）；继之以多巴哥（1654年）。', {}),
    ('Swedish invasion of Courland (1658)', '瑞典入侵库尔兰（1658年）', 'evt.invasion', 1658, 1658, [(COU, 'party', 'end'), (SWE, 'party', '')],
     'Robert Douglas\' Swedes took Mitau by surprise (10 October 1658) and captured Duke Jacob with his family and court; they held the duchy until the Peace of Oliva.', '罗伯特·道格拉斯之瑞典军突袭取米陶（1658年10月10日），俘雅各布公爵及其家眷与宫廷；据公国至奥利瓦和约。', {}),
    ('Peace of Oliva', '奥利瓦和约', 'evt.treaty', 1660, 1660, [(COU, 'party', 'start'), (SWE, 'party', ''), (PLC, 'party', '')],
     'The peace between Sweden and the Commonwealth (3 May 1660) restored the duchy of Courland and freed Duke Jacob.', '瑞典与联邦之和约（1660年5月3日）恢复库尔兰公国并释放雅各布公爵。', {}),
    ('Swedish occupation of Courland (1701)', '瑞典占领库尔兰（1701年）', 'evt.invasion', 1701, 1701, [(COU, 'party', 'end'), (SWE, 'party', '')],
     'Charles XII\'s army occupied Courland in the summer of 1701 and the regent Ferdinand fled; Swedish and then Russian troops held the duchy until 1709–1710.', '卡尔十二世之军于1701年夏占领库尔兰，摄政斐迪南出奔；瑞典军继以俄军据公国至1709—1710年。', dict(source='enwiki;' + LTS_1701 + ';' + WS_LAT))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
d.link_event('E03719', ORD, 'party', '', source=W)
d.link_event('E03719', DOR, 'party', '', source=W)
d.link_event('E03720', ORD, 'party', '', source=W)
d.link_event('E03720', DOR, 'party', '', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Bishopric of Ösel–Wiek', name_zh='厄塞尔—维克主教区', start=1228, end=1560, outcome='i5_v3', related_polity_id=RIG, source='enwiki;ruwiki;' + SPB_LIV + ';' + TAC_PB,
            reason_en='Tested (S217 C042, R5 a; D3 a): a territorial lordship of western Estonia and the islands (Selart), with an elected bishop and its own vassals, but no war or treaty of its own '
                      'is recorded after it joined the archbishop\'s coalition of 1297–1330: its external action ran through the Order and the Landtag until Bishop Johannes von Münchhausen sold it to '
                      'Frederick II of Denmark (1559/1560), who gave it to his brother Magnus; the double schism of 1439–1457 was internal. Under D3 b it is added for 1228–1560 (S221)',
            reason_zh='经检验（S217 C042，R5 a；D3 a）：爱沙尼亚西部及诸岛之领地领主（塞拉特），主教由选举产生，自有附庸，然自参与1297—1330年大主教联盟后无自身战争或条约之记载：其对外行动经由骑士团与邦议会，'
                      '直至主教约翰内斯·冯·明希豪森将其售予丹麦腓特烈二世（1559/1560年），后者以之授其弟马格努斯；1439—1457年之双主教分裂属内部事务。依D3 b则作为政权增补（1228—1560年）（S221）'),
       dict(name_en='Bishopric of Courland', name_zh='库尔兰主教区', start=1234, end=1560, outcome='i5_v3', related_polity_id=ORD, source='enwiki;' + ZFO_CHP + ';' + TAC_PB,
            reason_en='Tested (S217 C042, R5 a; D3 a): the second smallest ecclesiastical state (about 4,500 km² in three enclaves); after the division of Courland (1253) and the Curonian risings the '
                      'bishops returned only in 1290 under the Order\'s protection, their chapter was bound to the Order\'s rule (1290; without a real duty of obedience, ZfO) and no war or treaty of its '
                      'own is recorded; sold to Denmark with Ösel–Wiek (1559/1560) and to Poland–Lithuania (1585) (S221)',
            reason_zh='经检验（S217 C042，R5 a；D3 a）：面积次小之教会国家（约4,500平方公里，分三块飞地）；库尔兰分割（1253年）与库尔人起事后，历任主教迟至1290年方于骑士团保护下返回，其教士团遵骑士团会规'
                      '（1290年；并无实际服从义务，《东中欧研究杂志》），且无自身战争或条约之记载；与厄塞尔—维克同售予丹麦（1559/1560年），再售予波兰—立陶宛（1585年）（S221）'),
       dict(name_en='Bishopric of Reval', name_zh='雷瓦尔主教区', start=1240, end=1561, outcome='i1', related_polity_id=ORD, source='enwiki;' + SPB_LIV,
            reason_en='Tested (S217 C042; D3 a): the bishop of Reval held no territorial lordship (Selart); the kings of Denmark named the bishops (1240–1346) and the Order inherited the right with northern '
                      'Estonia (1346) (S221)',
            reason_zh='经检验（S217 C042；D3 a）：雷瓦尔主教无领地领主权（塞拉特）；丹麦国王任命主教（1240—1346年），骑士团随北爱沙尼亚承袭其权（1346年）（S221）'),
       dict(name_en='Livonian Confederation', name_zh='立窝尼亚联邦', start=1435, end=1561, outcome='non_polity', related_polity_id=ORD, source='enwiki;ruwiki;' + SPB_LIV,
            reason_en='Tested (S217 C060, I5 v1.12; D4 a): the "friendly agreement" of Walk (4 December 1435) and the Landtag (from 1419) bound the archbishop, the bishops, the Order, the vassals and the '
                      'towns to settle their disputes and defend the land together, but the Landtag met irregularly, decided by the estates\' consent and had no standing executive, treasury or army; the '
                      'members kept their own treaties (Dorpat with Pskov, 1463, 1474) and made separate peace and submission in 1558–1561. Cliopatria\'s "Livonian Conference" (1422–1563) draws all Livonia. '
                      'Under D4 b it is a polity 1435–1561 with the members linked member_of (S221)',
            reason_zh='经检验（S217 C060，I5 v1.12；D4 a）：瓦尔克之“友好协定”（1435年12月4日）与邦议会（1419年起）约束大主教、诸主教、骑士团、附庸与城市共决争端、共卫其土，然邦议会不定期召开，'
                      '以诸等级同意为决，并无常设之行政、财库或军队；诸成员保有自身条约（多尔帕特与普斯科夫，1463、1474年），并于1558—1561年各自议和与臣服。Cliopatria之“Livonian Conference”（1422—1563年）绘全部立窝尼亚。'
                      '依D4 b则为1435—1561年之政权，诸成员以member_of相连（S221）'),
       dict(name_en='Duchy of Courland under Swedish occupation and Russian control', name_zh='瑞典占领与俄国控制下之库尔兰公国', start=1701, end=1795, outcome='i2_t2', related_polity_id=COU,
            source='enwiki;ruwiki;' + BRIT_COU + ';' + LTS_1701,
            reason_en='D5 a: after the Swedish occupation (1701–1709) and the Russian occupation (1710) the duchy\'s government was run by Russia\'s resident Bestuzhev (1712–1728); Russia expelled the '
                      'diet\'s choice Maurice of Saxony (1727) and imposed Biron (1737), whom it exiled (1740) and restored (1763); Charles of Saxony (1758–1763) was the Polish king\'s son. Under D5 b the '
                      'duchy runs to 1737, under D5 c to 1795 (S221)',
            reason_zh='D5 a：瑞典占领（1701—1709年）与俄国占领（1710年）后，公国政府由俄国驻节别斯图热夫主持（1712—1728年）；俄国逐走邦议会所选之萨克森的莫里斯（1727年），扶立比伦（1737年），复流放之（1740年）又复立之（1763年）；'
                      '萨克森的卡尔（1758—1763年）为波兰国王之子。依D5 b公国延至1737年，依D5 c延至1795年（S221）')]
for r in REC:
    d.add_exclusion(region_id=EE, start_precision='circa', end_precision='circa', **r)

# ------------------------------------------------------------------ 8. administrations (W10): Courland's gap and the years after its end
d.add_administration(name_en='Swedish occupation of Courland (1658–1660)', name_zh='瑞典占领库尔兰（1658—1660年）', type='military_occupation', start=1658, end=1660,
                     admin_polity_ids=SWE, native_polity_id=COU, present_day_codes='LVA', certainty='probable', source=W,
                     note_en='Robert Douglas\' army held Mitau, Bauske and Doblen and Duke Jacob captive until the Peace of Oliva (D6 a).', note_zh='罗伯特·道格拉斯之军据米陶、包斯卡与多布伦，俘雅各布公爵，至奥利瓦和约（D6 a）。')
d.add_administration(name_en='Swedish occupation of Courland (1701–1709)', name_zh='瑞典占领库尔兰（1701—1709年）', type='military_occupation', start=1701, end=1709,
                     admin_polity_ids=SWE, present_day_codes='LVA', certainty='probable', source=W + ';' + LTS_1701 + ';' + WS_LAT,
                     note_en='Charles XII\'s governors (Karl Magnus Stuart to 1703, then Lewenhaupt) held Courland, contested by Russian troops in 1705 (D5 a).', note_zh='卡尔十二世之总督（至1703年为卡尔·马格努斯·斯图尔特，继为莱文豪普特）据库尔兰，1705年俄军与之争夺（D5 a）。')
d.add_administration(name_en='Duchy of Courland under Russian control', name_zh='俄国控制下之库尔兰公国', type='client_state', start=1710, end=1795,
                     admin_polity_ids=MOS + ';' + PLC, present_day_codes='LVA', certainty='disputed', source=W + ';' + BRIT_COU,
                     note_en='A Polish fief whose government Russia\'s resident ran (1712–1728) and whose dukes Russia imposed or removed (Biron 1737, 1763); annexed to Russia in 1795 (D5 a).', note_zh='名为波兰封地，其政府由俄国驻节主持（1712—1728年），其公爵由俄国扶立或废黜（比伦，1737、1763年）；1795年并入俄国（D5 a）。')

# ------------------------------------------------------------------ 9. relations
REL = [(ORD, TEU, 'member_of', 1237, 1525, 'The Livonian branch of the Teutonic Order: its master was elected by the Livonian chapter and confirmed by the grand master (investiture, R5 a).', '条顿骑士团之立窝尼亚分支：其团长由立窝尼亚团员大会选出，经大团长确认（授职，R5 a）。', 'probable'),
       (ORD, LIT, 'vassal_of', 1559, 1561, 'The First Treaty of Vilnius placed the Order under Sigismund II Augustus\' protection, with castles pledged to Lithuania (D2 a).', '第一次维尔纽斯条约将骑士团置于齐格蒙特二世·奥古斯特保护之下，并抵押城堡予立陶宛（D2 a）。', 'disputed'),
       (ORD, LIT, 'merged_into', 1561, '', 'The Order\'s lands north of the Daugava became the Duchy of Livonia under Lithuania (Pacta subiectionis).', '骑士团道加瓦河以北之地成为立陶宛治下之立窝尼亚公国（《臣服条约》）。', 'probable'),
       (ORD, COU, 'succeeded_by', 1561, '', 'The last master became the first duke of Courland.', '末任团长成为首任库尔兰公爵。', 'probable'),
       (RIG, LIT, 'merged_into', 1561, '', 'The archbishopric was secularised and joined to the Duchy of Livonia under Lithuania (1561–1562).', '大主教区世俗化，并入立陶宛治下之立窝尼亚公国（1561—1562年）。', 'probable'),
       (COU, LIT, 'vassal_of', 1561, 1569, 'A hereditary fief of the grand duke of Lithuania (Pacta subiectionis).', '立陶宛大公之世袭封地（《臣服条约》）。', 'probable'),
       (COU, PLC, 'vassal_of', 1569, 1701, 'A fief of the Polish crown after the Union of Lublin; the overlord\'s commission deposed Duke Wilhelm (1616).', '卢布林联合后为波兰王室之封地；宗主之委员会废黜威廉公爵（1616年）。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(LIT, 'Grand Duchy of Lithuania', 'same', 'Q49683', 'Snapshots 1220–1449 (60.5–815.4 thousand km²); the data has c. 1236–1569 (date_check: Cliopatria starts in 1220 and ends in 1449, after which it draws "House of Jagiellon")',
   '快照1220—1449年（60.5至815.4千平方公里）；本数据为约1236—1569年（date_check：Cliopatria始于1220年，止于1449年，其后绘为“House of Jagiellon”）')
CW(LIT, '(Polish-Lithuania Kingdom)', 'composite', '', 'Composite of Poland (P00430) and Lithuania, snapshots 1395–1449 (920.4–1040.4 thousand km²)', '波兰（P00430）与立陶宛之组合，快照1395—1449年（920.4至1040.4千平方公里）')
CW(LIT, 'House of Jagiellon', 'part', '', 'Poland and Lithuania drawn together, snapshots 1450–1571 (751.1–1054.0 thousand km²); the S217 screen had matched it to P00656 (wrong)', '波兰与立陶宛合绘，快照1450—1571年（751.1至1054.0千平方公里）；S217筛查曾误配至P00656')
CW(ORD, 'Livonian Brothers of the Sword', 'same', 'Q157605', 'Snapshots 1202–1240 (2.4–68.1 thousand km²: all crusader Livonia with the bishops\' lands); the data has the Order from 1207 to 1561 (date_check)', '快照1202—1240年（2.4至68.1千平方公里：全部十字军立窝尼亚含诸主教之地）；本数据为1207—1561年之骑士团（date_check）')
CW(ORD, 'Livonian Conference', 'part', '', 'All Livonia (the Order, the bishoprics and the towns), snapshots 1422–1563 (116.3–116.5 thousand km²); the Confederation is recorded non_polity (D4 a)', '全部立窝尼亚（骑士团、诸主教区与城市），快照1422—1563年（116.3至116.5千平方公里）；联邦记为非政权（D4 a）')
CW(RIG, 'Livonian Conference', 'part', '', 'All Livonia, snapshots 1422–1563; no separate polygon for the archbishopric', '全部立窝尼亚，快照1422—1563年；大主教区无单独多边形')
CW(DOR, 'Livonian Conference', 'part', '', 'All Livonia, snapshots 1422–1563; no separate polygon for the bishopric', '全部立窝尼亚，快照1422—1563年；主教区无单独多边形')
CW(COU, 'Duchy of Courland', 'same', 'Q156038', 'Snapshots 1734–1793 (28.0–28.2 thousand km²); the data has 1561–1658 and 1660–1701 (D5 a; date_check: Cliopatria starts after the data ends)', '快照1734—1793年（28.0至28.2千平方公里）；本数据为1561—1658年与1660—1701年（D5 a；date_check：Cliopatria始于本数据终止之后）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #20 Roman Empire
#     for the upper bound; Kievan Rus' (S218), the Rus' principalities (S219–S220) and Novgorod for the regional scale.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Church and monastic charity only.', '仅有教会与修道院之慈善。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[LIT] = [CC(g('C', 'Forest farming, furs and amber.', '林地农耕、毛皮与琥珀。'), g('B', 'Held off both orders; took Black Ruthenia.', '抵御两骑士团；取黑罗斯。'), g('C', 'Baptism and coronation; the first cathedral.', '受洗与加冕；首座主教座堂。'), TC,
              g('B', 'Unified the Lithuanian lands; a kingdom recognised by the pope.', '统一立陶宛诸地；获教皇承认之王国。'), g('C', 'No public provision; pagan customs.', '无公共保障；异教习俗。')),
           CC(g('C', 'Forest farming and raiding.', '林地农耕与劫掠。'), g('B', 'Traidenis\' wars against both orders.', '特赖德尼斯对两骑士团之战。'), le('C', 'pagan cult; few records.', '异教祭祀；记载寥寥。'), TC,
              g('C', 'Rulers murdered in turn until the Gediminids.', '格迪米纳斯王朝前诸君相继遇刺。'), g('C', 'No public provision.', '无公共保障。')),
           CC(g('B', 'Vilnius founded; merchants and craftsmen invited.', '建维尔纽斯；招徕商人与工匠。'), g('B', 'Wars with the orders; Ruthenian lands gained.', '与骑士团交战；得罗斯诸地。'), g('B', 'Gediminas\' Latin letters; religious tolerance.', '格迪米纳斯之拉丁文书信；宗教宽容。'), TC,
              g('B', 'Gediminas governed through his sons and Ruthenian princes.', '格迪米纳斯经其诸子与罗斯王公治理。'), g('C', 'No public provision.', '无公共保障。')),
           CC(g('B', 'Ruthenian towns and Dnieper trade.', '罗斯城镇与第聂伯河贸易。'), g('A', 'Blue Waters (1362); Kiev taken; sieges of Moscow; one of Europe\'s largest states.', '蓝水之战（1362年）；取基辅；围莫斯科；欧洲最大国家之一。'), OC, TC,
              g('B', 'Joint rule of two brothers over appanage princes.', '兄弟二人共治诸分封王公。'), g('C', 'No public provision.', '无公共保障。')),
           CC(g('C', 'War damage in the civil wars.', '内战之破坏。'), g('C', 'Civil wars with Teutonic intervention.', '内战与条顿骑士团之干预。'), g('B', 'Conversion (1387) and the Vilnius bishopric.', '皈依（1387年）与维尔纽斯主教区。'), TC,
              g('C', 'Rival grand dukes; union with Poland.', '诸大公相争；与波兰联合。'), SC),
           CC(g('B', 'Towns granted Magdeburg rights; Black Sea trade.', '城镇获马格德堡法；黑海贸易。'), g('A', 'Grunwald (1410) with Poland; defeat on the Vorskla (1399).', '与波兰同胜于格伦瓦尔德（1410年）；败于沃尔斯克拉河（1399年）。'), g('B', 'Churches and the Vilnius cathedral rebuilt.', '修建诸教堂，重建维尔纽斯主教座堂。'), TC,
              g('B', 'Vytautas replaced appanage princes with governors.', '维陶塔斯以总督取代分封王公。'), SC),
           CC(g('C', 'Civil war disrupted trade.', '内战扰乱贸易。'), g('C', 'Wiłkomierz won in a civil war.', '内战中胜于维尔科梅日。'), OC, TC, g('D', 'Rival grand dukes; Sigismund murdered (1440).', '诸大公相争；日基蒙塔斯遇刺（1440年）。'), SC),
           CC(g('B', 'Grain, timber and Vilnius trade.', '谷物、木材与维尔纽斯贸易。'), g('C', 'Lost the Novgorod alliance; Muscovite pressure.', '失诺夫哥罗德之同盟；莫斯科之压力。'), g('B', 'Gothic churches; the Lithuanian Metrica.', '哥特式教堂；《立陶宛档册》。'), TC,
              g('B', 'Casimir\'s code (1468); the lords\' council.', '《卡齐米日法典》（1468年）；贵族议会。'), SC),
           CC(g('B', 'Grain and timber exports via Danzig and Riga.', '谷物与木材经但泽与里加出口。'), g('D', 'Lost a third of the land to Moscow (1503).', '失三分之一土地于莫斯科（1503年）。'), g('B', 'Late Gothic Vilnius.', '晚期哥特式维尔纽斯。'), TC,
              g('B', 'Privilege of 1492 for the Council of Lords.', '1492年授予贵族院之特权状。'), SC),
           CC(g('B', 'Grain trade; the Volok land reform (1557).', '谷物贸易；沃洛克土地改革（1557年）。'), g('B', 'Orsha (1514); Smolensk lost.', '奥尔沙之战（1514年）；失斯摩棱斯克。'), g('A', 'The Statutes; Renaissance Vilnius; Skaryna\'s printing.', '《立陶宛法典》；文艺复兴之维尔纽斯；斯卡雷纳之印刷。'), g('B', 'Printing presses at Vilnius (1522).', '维尔纽斯印刷所（1522年）。'),
              g('B', 'Codified law, Seimas and land courts.', '法律编纂、议会与地方法庭。'), SC)]
RT[ORD] = [CC(g('C', 'Tribute from the conquered peoples.', '向被征服民族征贡。'), g('B', 'Conquered Livonia and southern Estonia.', '征服立窝尼亚与南爱沙尼亚。'), le('C', 'Henry of Livonia\'s chronicle.', '亨利之立窝尼亚编年史。'), TC,
              g('C', 'A small brotherhood quarrelling with the bishop.', '与主教相争之小骑士团。'), SC),
           CC(g('C', 'Tribute and new castle towns.', '贡赋与新建城堡城镇。'), g('B', 'Conquest of Courland and Semigallia despite Durbe.', '虽有杜尔贝之败仍征服库尔兰与瑟米加利亚。'), OC, g('B', 'Stone castles across Livonia.', '遍布立窝尼亚之石砌城堡。'),
              g('B', 'Commanderies and advocacies under the master.', '团长治下之分团辖区与执行官辖区。'), SC),
           CC(g('B', 'Hanseatic grain and fur trade.', '汉萨谷物与毛皮贸易。'), g('B', 'Defeated Riga and its Lithuanian allies.', '击败里加及其立陶宛盟友。'), g('B', 'The Livonian Rhymed Chronicle.', '《立窝尼亚韵文编年史》。'), g('B', 'Stone castles across Livonia.', '遍布立窝尼亚之石砌城堡。'),
              g('B', 'Commanderies and advocacies under the master.', '团长治下之分团辖区与执行官辖区。'), SC),
           CC(g('B', 'Hanseatic trade through Reval, Riga and Pernau.', '经雷瓦尔、里加与佩尔瑙之汉萨贸易。'), g('B', 'Wars with Lithuania and Pskov.', '与立陶宛及普斯科夫之战。'), OC, g('B', 'Castles and firearms.', '城堡与火器。'),
              g('B', 'Master, chapter and the Landtag.', '团长、团员大会与邦议会。'), SC),
           CC(g('B', 'Grain exports and Hanseatic trade.', '谷物出口与汉萨贸易。'), g('B', 'Plettenberg\'s victory at Smolino (1502).', '普莱滕贝格之斯莫利诺大捷（1502年）。'), OC, g('B', 'Artillery and modernised castles.', '火炮与改建之城堡。'),
              g('B', 'The Landtag and the confederation agreements.', '邦议会与联邦协定。'), SC),
           CC(g('B', 'Grain trade; the Narva trade dispute.', '谷物贸易；纳尔瓦贸易之争。'), g('D', 'Collapsed in the Livonian War; Ergeme (1560).', '于立窝尼亚战争中崩溃；埃尔格梅之战（1560年）。'), g('C', 'The Reformation in the towns.', '城市之宗教改革。'), TC,
              g('C', 'Weakened by the Reformation and feuds.', '因宗教改革与纷争而衰弱。'), SC)]
RT[RIG] = [CC(g('B', 'Riga founded as a trading town.', '建里加为商埠。'), g('C', 'Crusades with the Sword Brothers.', '与宝剑骑士团同行十字军。'), g('B', 'Riga Cathedral; Henry\'s chronicle.', '里加主教座堂；亨利之编年史。'), TC,
              g('C', 'Bishop with chapter and vassals.', '主教偕教士团与附庸。'), SC),
           CC(g('B', 'Riga\'s Hanseatic trade.', '里加之汉萨贸易。'), g('C', 'Lost the war with the Order (1330).', '与骑士团之战失利（1330年）。'), g('B', 'Metropolitan see over seven bishoprics.', '统七个主教区之都主教座。'), TC,
              g('C', 'Feuds with the Order; archbishop captured (1269).', '与骑士团之争；大主教被俘（1269年）。'), SC),
           CC(g('C', 'Lands partly held by the Order.', '土地部分为骑士团所据。'), g('C', 'The War of the White Robes lost (1373).', '白袍之战失利（1373年）。'), OC, TC,
              g('C', 'Absentee archbishops at Avignon.', '大主教久居阿维尼翁。'), SC),
           CC(g('C', 'Estates and own coinage from 1418.', '庄园与1418年起之自铸钱币。'), g('C', 'No wars of its own in this phase.', '本阶段无自身战争。'), OC, TC,
              g('C', 'Archbishops from the Order; council of 1432.', '大主教出自骑士团；1432年之议会。'), SC),
           CC(g('C', 'Coinage; estates disrupted by war.', '铸币；庄园因战事受扰。'), g('C', 'Wars with the Order (1479–1491, 1556–1557).', '与骑士团之战（1479—1491、1556—1557年）。'), g('C', 'Reformation in Riga.', '里加宗教改革。'), TC,
              g('C', 'Condominium with the Order; vacancy 1479–1484.', '与骑士团共治；1479—1484年空缺。'), SC)]
RT[DOR] = [CC(g('B', 'Hanseatic trade on the Pskov route.', '普斯科夫商道上之汉萨贸易。'), g('C', 'Defeated on the Ice (1242).', '败于冰上之战（1242年）。'), g('C', 'Dorpat Cathedral begun.', '始建多尔帕特主教座堂。'), TC,
              g('C', 'Bishop with chapter and vassals.', '主教偕教士团与附庸。'), SC),
           CC(g('B', 'Hanseatic town of Dorpat.', '汉萨城市多尔帕特。'), g('C', 'Resisted the Order (1379); Pskov wars.', '抵御骑士团（1379年）；普斯科夫诸战。'), OC, TC,
              g('C', 'Bishops elected by the chapter.', '主教由教士团选出。'), SC),
           CC(g('B', 'Trade treaty with Pskov (1474).', '与普斯科夫之贸易条约（1474年）。'), g('D', 'Fell to Ivan IV (1558).', '为伊凡四世所陷（1558年）。'), OC, TC,
              g('C', 'Treaties with Pskov and Moscow; Reformation strife.', '与普斯科夫及莫斯科之条约；宗教改革之争。'), SC)]
RT[COU] = [CC(g('C', 'Agriculture recovering after the war.', '战后农业恢复。'), g('C', 'A small ducal force.', '小规模公爵军队。'), g('C', 'Lutheran church orders (1570).', '路德宗教会章程（1570年）。'), TC,
              g('B', 'Duke, Landtag and councillors.', '公爵、邦议会与顾问。'), g('C', 'Serfdom fixed by the Privilegium Gotthardinum.', '依《戈特哈德特权状》确立农奴制。')),
           CC(g('C', 'Grain and timber exports.', '谷物与木材出口。'), g('C', 'Neutral in the Polish-Swedish wars.', '于波瑞诸战中中立。'), OC, TC,
              g('C', 'Duke deposed by the overlord (1616).', '公爵为宗主所废（1616年）。'), g('C', 'No public provision; serfdom.', '无公共保障；农奴制。')),
           CC(g('A', 'Mercantilist fleet, ironworks and colonies; a leading small economy.', '重商主义船队、铁厂与殖民地；领先之小经济体。'), g('C', 'A neutrality army of peasants.', '由农民组成之中立军队。'), g('B', 'Mitau court culture.', '米陶宫廷文化。'), g('B', 'Shipyards and gunpowder mills.', '船厂与火药厂。'),
              g('B', 'Jacob\'s efficient ducal administration.', '雅各布高效之公爵行政。'), g('C', 'No public provision; serfdom.', '无公共保障；农奴制。')),
           CC(g('B', 'Fleet and factories rebuilt.', '重建船队与工厂。'), g('C', 'Neutral; small forces.', '中立；兵力微薄。'), OC, g('B', 'Shipyards and ironworks.', '船厂与铁厂。'),
              g('B', 'Jacob\'s administration restored.', '雅各布之行政恢复。'), g('C', 'No public provision; serfdom.', '无公共保障；农奴制。')),
           CC(g('C', 'Debts; Tobago sold.', '负债；出售多巴哥。'), g('C', 'Small forces; neutrality.', '兵力微薄；中立。'), g('C', 'Baroque court at Mitau.', '米陶之巴洛克宫廷。'), TC,
              g('C', 'Regency for a minor duke.', '为幼主摄政。'), g('C', 'No public provision; serfdom.', '无公共保障；农奴制。'))]
RSRC = {LIT: WR + ';' + EOU_LIT, ORD: WR + ';' + BRIT_SWO, RIG: WR + ';' + SPB_LIV, DOR: WR + ';' + BEL_DOR, COU: WR + ';' + BRIT_COU}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
