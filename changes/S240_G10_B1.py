"""S240 — S3-G10-B1: antiquity and the early Middle Ages in Gaul and Britain, Francia, Middle Francia, Lotharingia, the Frisian
kingdom, the Kingdom of Arles and Imperial Burgundy (standards v1.56, R3 b). Re-phases the First Kingdom of Burgundy (P00206), the
Kingdom of Soissons (P00218), Francia (P00225), the Frisian Kingdom (P00278), Middle Francia (P00337), Lotharingia (P00348) and the
Kingdom of Arles (P00404); checks every legacy ruler row against the enwiki lists and Tacitus Historical Atlas; adds the screened
polities (the Catuvellauni, the Atrebates, the County of Provence, the Dauphiné) and the tests that pass (D2–D6); records the tests
that fail; dated attributes, per-phase measures, events, administrations (W10), crosswalk and ratings.
PROPOSED 2026-11-20 (S240). Report notes/sessions/2026-11-20-S240-G10-B1.md. Template: changes/S238_G09_B6.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Burgundians 436–443: 'a' a gap (the Worms kingdom destroyed by Aetius and the Huns in 436; the remnant settled in Sapaudia
     in 443 under Gundioc, whose descent from Gundahar is uncertain) | 'b' one span 411–534 as in the legacy data.
  D2 Francia's start (S239 C011): 'a' kept at Clovis I (c. 481), Childeric I's years (c. 457–481) as the nominal start: his recorded
     acts are those of a federate commander beside Aegidius and Count Paul | 'b' start c. 457 with Childeric I.
  D3 The kingdoms of Provence (S50: "Provence (879–933) stays on the list"; S239 C050): 'a' Charles of Provence's kingdom (855–863)
     and the Bosonid Kingdom of Lower Burgundy (879–933) added, each a polity of its own (a partition among heirs; a different house
     from the Welf kings of P00404) | 'b' neither added (Boso and Louis in P00404's note).
  D4 The Gallic peoples (S239 C002–C004): 'a' the Kingdom of the Arverni (c. 150–121 BCE) and the Kingdom of the Suessiones
     (c. 80–57 BCE) added (two successive kings each, the S227 R1 reading); the Aedui recorded (i1) | 'b' all three recorded.
  D5 Aquitaine under Odo, Hunald and Waiofar (S239 C040): 'a' added 715–768 (the Agilolfing Bavaria reading, S231) | 'b' recorded
     (i5_v3).
  D6 Imperial Burgundy tests (R3 b; S239 C063, C069, C072): 'a' the Free County under the Ivrean counts (982–1156) and the County of
     Forcalquier (1129–1209) added; the Principality of Orange and the later counts of Burgundy recorded (i5_v3) | 'b' all recorded.

Run from the repo root:  python changes/S240_G10_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S240')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
BUR, SOI, FRA, FRI, MFR, LOT, ARL = 'P00206', 'P00218', 'P00225', 'P00278', 'P00337', 'P00348', 'P00404'
ROMR, ROME, WROM, HRE, KFR, NAP = 'P00089', 'P00142', 'P00191', 'P00338', 'P00339', 'P00609'
TAG = ('S3-G10-B1 (S240): ', 'S3-G10-B1（S240）：')

# ------------------------------------------------------------------ sources
TFR, TBU, TPR, BCUN, WCAT, HFA, SMB, BCM, BDAU = ('tacitus_franks', 'tacitus_burgundy', 'tacitus_provence', 'britannica_cunobelinus',
                                                  'warwick_catuvellauni', 'historyfiles_atrebates', 'smith_dgrbm_bituitus',
                                                  'britannica_charles_martel', 'britannica_dauphine')
for args in [
        (TFR, 'Ö. Martinsson, Tacitus Historical Atlas, "Frankish Kingdom" (tacitus.nu; read with the web fetch tool, S240)',
         'https://tacitus.nu/historical-atlas/regents/france/franks.htm', DATE,
         'The Merovingian kings of the whole kingdom and of Reims/Austrasia, Orléans, Paris, Soissons/Neustria and Burgundy with years (Chlodio, Merovech, Childeric I 457–482 before Clovis; Chlothar IV in Austrasia 717–719; the interregnum 737–743), and the Carolingians to 843.'),
        (TBU, 'Ö. Martinsson, Tacitus Historical Atlas, "Burgundy" (tacitus.nu; read with the web fetch tool, S240)',
         'https://tacitus.nu/historical-atlas/regents/france/burgundy.htm', DATE,
         'The Burgundian kings (Gundahar c. 413–436; Gundioc 443–473; Gundobad, Chilperic, Gundomar and Godegisel from 473; Sigismund; Godomar to 534), Charles of Provence 855–863, Boso, Louis the Blind and Hugh of Arles in Provence, the Juran kings Rudolph I – Rudolph III (888–1032) and the counts of the Free County from 1027.'),
        (TPR, 'Ö. Martinsson, Tacitus Historical Atlas, "Provence" (tacitus.nu; read with the web fetch tool, S240)',
         'https://tacitus.nu/historical-atlas/regents/france/provence.htm', DATE,
         'The kings of Provence (Lower Burgundy) to 933 and the counts and marquises of Provence from Boso II (948) to Charles III (1481), with the Toulouse marquises after the partition of 1125.'),
        (BCUN, 'Encyclopaedia Britannica, "Cunobelinus" (read through a search extract, S240)', 'https://www.britannica.com/biography/Cunobelinus', DATE,
         'Search extract: Cunobelinus succeeded his father Tasciovanus as chief of the Catuvellauni, whose capital was Verlamio; he conquered the Trinovantes and made Camulodunum his capital and the seat of his mint.'),
        (WCAT, 'University of Warwick, Classics Network, "Caratacus" (warwick.ac.uk; read through a search extract, S240)',
         'https://warwick.ac.uk/fac/arts/classics/warwickclassicsnetwork/romancoventry/resources/interactions/rebellion/caratacus', DATE,
         'Search extract: Tasciovanus king of the Catuvellauni c. 20 BC, coins inscribed TASCI RICON minted at Verlamion; coins from Camulodunum c. 15–10 BC.'),
        (HFA, 'History Files, "Celtic Tribes of Britain: Atrebates" (historyfiles.co.uk; read through a search extract, S240)',
         'https://historyfiles.co.uk/KingListsBritain/BritainAtrebates.htm', DATE,
         'Search extract: Commius fled the Gaulish Atrebates in 51 BC and founded a dynasty in Britain (51–35 BC); capital Calleva Atrebatum.'),
        (SMB, 'W. Smith (ed.), Dictionary of Greek and Roman Biography and Mythology (1849), "Bituitus" (Perseus/Perseids; read through a search extract, S240)',
         'https://fgh.perseids.org/read/pdlrefwk/viaf88890045/003/perseus-eng1/B.bituitus_1', DATE,
         'Search extract: Bituitus (Betultus in inscriptions), king of the Arverni, defeated with the Allobroges near Vindalium by Cn. Domitius Ahenobarbus (121 BC); Livy Epit. 61, Florus 3.2, Velleius 2.10, Valerius Maximus 9.6.3.'),
        (BCM, 'Encyclopaedia Britannica, "Charles Martel" and "Eudes, duke of Aquitaine" (read through a search extract, S240)', 'https://www.britannica.com/biography/Eudes-duke-of-Aquitaine', DATE,
         'Search extract: Charles attacked Aquitaine, whose ruler Eudes (Odo) had been an ally of Ragenfrid, but did not gain effective control of southern France until late in his reign; Eudes allied with the Berber chieftain Munusa.'),
        (BDAU, 'Encyclopaedia Britannica, "Dauphiné" (read through a search extract, S240)', 'https://www.britannica.com/place/Dauphine', DATE,
         'Search extract: the dauphins of the house of La Tour du Pin extended their domain and developed governmental and judiciary institutions; Humbert II sold Dauphiné to the future Charles V of France in 1349.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}
def ADD(fields, spans, phases, src, why):
    return d.add_polity(fields={'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', **fields}, spans=spans,
                        phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the English Wikipedia API, 2026-11-20)
for pl, lat, lon, qid in [('place.lugdunum', '45.7675', '4.835', 'Q456'), ('place.noviodunum', '49.3817', '3.3236', 'Q167152'),
                          ('place.paris', '48.8567', '2.3522', 'Q90'), ('place.traiectum', '52.0908', '5.1217', 'Q803'),
                          ('place.arles', '43.6767', '4.6278', 'Q48292')]:
    d.set_term('places', pl, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S240)')
for tid, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.borbetomagus', 'Borbetomagus', '博尔贝托马古斯', 'Worms', '沃尔姆斯', 'DEU', '49.6319', '8.3653', 'Q3852', 'Roman city on the Rhine, traditionally the seat of the Burgundian kingdom of Gundahar (411–436)', '莱茵河畔罗马城市，相传为贡达哈尔之勃艮第王国驻地（411—436年）'),
        ('place.verlamion', 'Verlamion', '维拉米昂', 'St Albans', '圣奥尔本斯', 'GBR', '51.75', '-0.3539', 'Q19861', 'Seat and mint of the Catuvellaunian kings (Roman Verulamium)', '卡图维劳尼诸王之驻地与铸币所（罗马之维鲁拉米恩）'),
        ('place.camulodunum', 'Camulodunum', '卡穆洛杜努姆', 'Colchester', '科尔切斯特', 'GBR', '51.8919', '0.8981', 'Q630604', 'Seat of Cunobelinus, taken by Claudius in 43', '库诺贝林之驻地，43年为克劳狄攻取'),
        ('place.calleva', 'Calleva Atrebatum', '卡莱瓦', 'Silchester', '锡尔切斯特', 'GBR', '51.3572', '-1.0825', 'Q1027253', 'Oppidum and mint of the Atrebatic kings', '阿特雷巴特诸王之城寨与铸币所'),
        ('place.noviomagus_reginorum', 'Noviomagus Reginorum', '诺维奥马古斯', 'Chichester', '奇切斯特', 'GBR', '50.837', '-0.78', 'Q734511', 'Southern seat of Eppillus and Verica', '埃皮卢斯与韦里卡之南方驻地'),
        ('place.gergovia', 'Gergovia', '日尔戈维亚', 'Gergovie', '日尔戈维', 'FRA', '45.7083', '3.125', 'Q55950714', 'Chief oppidum of the Arverni', '阿维尔尼人之主要城寨'),
        ('place.toulouse', 'Toulouse', '图卢兹', 'Toulouse', '图卢兹', 'FRA', '43.6045', '1.444', 'Q7880', 'Seat of Odo the Great, duke of Aquitaine', '阿基坦公爵大奥多之驻地'),
        ('place.vienne', 'Vienne', '维埃纳', 'Vienne', '维埃纳', 'FRA', '45.5242', '4.8781', 'Q26849', 'Seat of Charles of Provence and of Boso (879)', '普罗旺斯的查理与博索（879年）之驻地'),
        ('place.aix_en_provence', 'Aix-en-Provence', '艾克斯', 'Aix-en-Provence', '普罗旺斯地区艾克斯', 'FRA', '43.5263', '5.4454', 'Q47465', 'Capital of the counts of Provence from the 12th century', '12世纪起普罗旺斯伯爵之首府'),
        ('place.grenoble', 'Grenoble', '格勒诺布尔', 'Grenoble', '格勒诺布尔', 'FRA', '45.1715', '5.7224', 'Q1289', 'Chief seat of the counts of Albon and dauphins of Viennois', '阿尔邦伯爵与维埃诺瓦多菲之主要驻地'),
        ('place.dole', 'Dole', '多勒', 'Dole', '多勒', 'FRA', '47.0931', '5.4906', 'Q205586', 'Seat of the counts of Burgundy (the Free County)', '勃艮第伯爵（自由伯国）之驻地'),
        ('place.forcalquier', 'Forcalquier', '福卡尔基耶', 'Forcalquier', '福卡尔基耶', 'FRA', '43.96', '5.7806', 'Q104431', 'Seat of the counts of Forcalquier', '福卡尔基耶伯爵之驻地'),
        ('place.tournai', 'Tournai', '图尔奈', 'Tournai', '图尔奈', 'BEL', '50.6056', '3.3881', 'Q173219', 'Seat of Childeric I, king of the Salian Franks (d. c. 481)', '萨利安法兰克国王希尔德里克一世之驻地（约481年卒）')]:
    d.add_term('places', id=tid, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, note_en=nen, note_zh=nzh, source=W)
for tid, en, zh, g, nen, nzh in [
        ('title.mayor_of_the_palace', 'Mayor of the Palace', '宫相', 'm', 'Maior domus: the chief officer of the Merovingian court, effective ruler of the Frankish kingdom under the Pippinids (687–751)', '墨洛温宫廷之首席官员，丕平家族时期（687—751年）为法兰克王国之实际统治者'),
        ('title.dauphin', 'Dauphin', '多菲', 'm', 'Dauphin of Viennois: the title taken by the counts of Albon from Guigues V (1142); not the later style of the heir of France', '维埃诺瓦之多菲：阿尔邦伯爵自吉格五世（1142年）起所用之称号；非后世法国王储之称'),
        ('title.dauphine', 'Dauphine', '女多菲', 'f', 'Female holder of the Dauphiné of Viennois', '维埃诺瓦多菲领之女性领有者')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, source=W, note_en=nen, note_zh=nzh)
for tid, en, zh, par, lev, iso, glot, nen, nzh in [
        ('lang.gaulish', 'Gaulish', '高卢语', 'lang.celtic', 'language', 'xtg', 'tran1289', 'The Continental Celtic language of Gaul, written in Greek and Latin letters', '高卢之大陆凯尔特语，以希腊及拉丁字母书写'),
        ('lang.common_brittonic', 'Common Brittonic', '共同布立吞语', 'lang.celtic', 'language', '', 'brit1243', 'The Celtic language of Britain before the 6th century, ancestor of Welsh, Cornish and Breton', '6世纪前不列颠之凯尔特语，威尔士语、康沃尔语与布列塔尼语之祖语'),
        ('lang.old_occitan', 'Old Occitan', '古奥克语', 'lang.romance', 'language', 'pro', 'oldp1253', 'Old Provençal, the language of the troubadours and of charters in Provence from the 12th century', '古普罗旺斯语，行吟诗人之语言，12世纪起见于普罗旺斯之文书'),
        ('lang.frankish', 'Frankish', '法兰克语', 'lang.germanic', 'language', 'frk', 'fran1264', 'The West Germanic language of the Franks', '法兰克人之西日耳曼语')]:
    d.add_term('languages', id=tid, en=en, zh=zh, parent=par, level=lev, iso639_3=iso, glottocode=glot, note_en=nen, note_zh=nzh, source=W)
for tid, en, zh, par, nen, nzh in [
        ('eth.gaul', 'Gaul', '高卢', 'eth.celtic_peoples', 'The Celtic peoples of Gaul before the Roman conquest, the Belgae included', '罗马征服前高卢之凯尔特诸民族，含比利其人'),
        ('eth.gallo_roman', 'Gallo-Roman', '高卢-罗马', 'eth.romance_peoples', 'The Latin-speaking population of Roman and post-Roman Gaul', '罗马及后罗马时代高卢之说拉丁语人口'),
        ('eth.occitan', 'Occitan', '奥克', 'eth.romance_peoples', 'The Romance-speaking people of southern France (Provençals included)', '法国南部说罗曼语之民族（含普罗旺斯人）'),
        ('eth.arpitan', 'Arpitan', '阿尔皮坦', 'eth.romance_peoples', 'Speakers of Franco-Provençal in the Free County, the Lyonnais, the Dauphiné and Savoy', '自由伯国、里昂地区、多菲内与萨伏依之法兰克-普罗旺斯语使用者')]:
    d.add_term('ethnic_groups', id=tid, en=en, zh=zh, parent=par, level='people', note_en=nen, note_zh=nzh, source=W)
KING, QUEEN, EMP, RUL, REGT, DUKE, COUNT, COUNTESS, DAUPH, DAUPHF, MAYOR = (
    'title.king', 'title.queen', 'title.emperor', 'title.ruler', 'title.regent', 'title.duke_gongjue', 'title.count_bojue', 'title.countess',
    'title.dauphin', 'title.dauphine', 'title.mayor_of_the_palace')

# ------------------------------------------------------------------ 1. legacy polity fields and spans (QIDs and titles from the English Wikipedia API, 2026-11-20)
for pid, art, qid in [(BUR, 'Kingdom of the Burgundians', 'Q13590051'), (SOI, 'Kingdom of Soissons', 'Q1247508'), (FRA, 'Francia', 'Q146246'),
                      (FRI, 'Frisian Kingdom', 'Q87791'), (MFR, 'Middle Francia', 'Q468902'), (LOT, 'Lotharingia', 'Q6673921'),
                      (ARL, 'Kingdom of Arles', 'Q3271735')]:
    d.set_polity(pid, source=W, enwiki=art, wikidata=qid)
d.set_polity(BUR, source=W + ';' + TBU, founder_en='Gundahar', founder_zh='贡达哈尔', present_day_codes='FRA;CHE;DEU')
d.set_polity(ARL, source=W, founder_en='Rudolph I', founder_zh='鲁道夫一世')
d.set_span(BUR, 1, start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + TBU, note_en=TAG[0] + (
    'D1 a. Gundahar\'s Burgundians crossed the Rhine before 409 and were accepted as Roman federates on its left bank (411/413), '
    'traditionally at Worms. Nominal start: 407 (the crossing of the Rhine; Tacitus Historical Atlas). The kingdom was destroyed by Aetius '
    'and his Hun allies (436) after Gundahar\'s raids into Belgica. Evidence tier A (I4 v1.24): first contemporary record 413 (Prosper and '
    'the Gallic Chronicle of 452 on the settlement on the Rhine).'), note_zh=TAG[1] + (
    'D1 a。贡达哈尔之勃艮第人于409年前渡过莱茵河，411/413年被接纳为莱茵河左岸之罗马同盟者，相传驻沃尔姆斯。名义起始：407年（渡过莱茵河；塔西佗历史地图集）。'
    '贡达哈尔侵入比利时高卢后，王国为埃提乌斯及其匈人盟军所灭（436年）。证据等级A（I4 v1.24）：最早同时代记载为413年（普罗斯珀与452年高卢编年史所记莱茵河畔之定居）。'))
d.add_gap(BUR, last_year=436, resume_year=443, source=W + ';' + TBU, reason_en='D1 a: the Worms kingdom destroyed (436); the remnant settled in Sapaudia (443).',
          note_en=('After a gap (436–443: the destruction of the Rhine kingdom by Aetius and the Huns), the Romans settled "the remainders of the '
                   'Burgundians" in Sapaudia around Lake Geneva (443, Gallic Chronicle of 452) under Gundioc, whose descent from Gundahar is uncertain; '
                   'Gundobad\'s law code counts Gundahar among his royal predecessors, so the references treat the two as one kingdom (§3.3: within 25 '
                   'years). Gundioc and Chilperic I were kings and Roman magistri militum; under Gundobad (from 474) the kingdom no longer rested on a '
                   'Roman office. Ends 534: the sons of Clovis defeated Godomar II near Autun (532) and partitioned the kingdom.'),
          note_zh=('经中断（436—443年：莱茵河王国为埃提乌斯与匈人所灭）后，罗马将“勃艮第人之余部”安置于日内瓦湖畔之萨保迪亚（443年，452年高卢编年史），由贡迪奥克统领，其与贡达哈尔之世系不明；'
                   '贡多巴德之法典列贡达哈尔为先王之一，故参考文献视二者为同一王国（§3.3：25年以内）。贡迪奥克与希尔佩里克一世为国王兼罗马军事长官；贡多巴德（474年起）时王国已不倚罗马官职。'
                   '止于534年：克洛维诸子于欧坦附近击败戈多马尔二世（532年）并瓜分其国。'))
d.set_span(SOI, 1, start_precision='exact', end_precision='exact', certainty='disputed', source=W, note_en=TAG[0] + (
    'Aegidius, magister militum of Gaul under Majorian, refused to recognise Libius Severus after Majorian\'s murder (461) and ruled northern '
    'Gaul on his own account, fighting the Visigoths (Orléans, 463) and treating with the Vandals (465); his son Syagrius held Soissons, '
    'called "king of the Romans" by Gregory of Tours. Its extent and its standing as a kingdom are disputed (Edward James: little more than a '
    'count of Soissons), hence certainty disputed. Ends 486: Clovis I won at Soissons; Syagrius fled to Alaric II and was handed over. Evidence '
    'tier A (I4 v1.24): first contemporary record 463 (Hydatius on Aegidius).'), note_zh=TAG[1] + (
    '马约里安所任高卢军事长官埃吉迪乌斯于马约里安遇害后（461年）拒认利比乌斯·塞维鲁，自主统治北高卢，与西哥特人交战（463年奥尔良之役），并与汪达尔人通使（465年）；其子西阿格里乌斯据苏瓦松，'
    '图尔的格雷戈里称之为“罗马人之王”。其疆域及是否为王国皆有争议（爱德华·詹姆斯：不过苏瓦松伯爵而已），故确定性为有争议。止于486年：克洛维一世胜于苏瓦松；西阿格里乌斯奔阿拉里克二世，被交出。'
    '证据等级A（I4 v1.24）：最早同时代记载为463年（伊达提乌斯记埃吉迪乌斯）。'))
d.set_span(FRA, 1, start_precision='circa', end_precision='exact', certainty='probable', source=W + ';' + TFR, note_en=TAG[0] + (
    'D2 a. Clovis I succeeded his father Childeric I as king of the Salian Franks at Tournai (c. 481), defeated Syagrius (486), the Alamanni '
    'and the Visigoths (Vouillé, 507) and killed the other Frankish kings. Nominal start: 457 (Childeric I, attested by his seal ring "CHILDIRICI '
    'REGIS" and by Gregory of Tours, whose recorded acts are those of a federate commander beside Aegidius and Count Paul; S239 C011, D2 a). '
    'One kingdom under several kings: the Merovingian partitions (Austrasia, Neustria, Burgundy) are phases (S12; §3.2). The Pippinid mayors '
    'of the palace ruled from Tertry (687) and Pepin the Short took the royal title (751) as an internal takeover (R2 v1.11); Charlemagne '
    'was crowned emperor (800). Ends 843: the Treaty of Verdun divided the empire among Louis the Pious\'s sons. Evidence tier A (I4 v1.24): '
    'first contemporary record c. 481 (the letter of Remigius of Reims to Clovis).'), note_zh=TAG[1] + (
    'D2 a。克洛维一世于图尔奈继其父希尔德里克一世为萨利安法兰克国王（约481年），击败西阿格里乌斯（486年）、阿勒曼尼人与西哥特人（507年武耶之役），并诛杀其余法兰克诸王。'
    '名义起始：457年（希尔德里克一世，有其印戒铭文“CHILDIRICI REGIS”及图尔的格雷戈里为证，所记事迹为与埃吉迪乌斯及保罗伯爵并肩之同盟军统帅；S239 C011，D2 a）。'
    '一国多王：墨洛温诸分国（奥斯特拉西亚、纽斯特里亚、勃艮第）为其阶段（S12；§3.2）。丕平家族宫相自泰尔特里之役（687年）起执政，矮子丕平取王号（751年）属内部夺权（R2 v1.11）；'
    '查理曼加冕称帝（800年）。止于843年：凡尔登条约将帝国分予虔诚者路易诸子。证据等级A（I4 v1.24）：最早同时代记载约为481年（兰斯主教雷米致克洛维书）。'))
d.set_span(FRI, 1, start_precision='circa', end_precision='exact', certainty='disputed', source=W, note_en=TAG[0] + (
    'The Frisian kingship centred on Dorestad and Utrecht in the second half of the 7th century. Its first ruler named in a contemporary or '
    'near-contemporary source is Aldgisl, who received Wilfrid (678–679) and defied the mayor Ebroin; c. 650 is the conventional start (an '
    'earlier figure, Audulf, is known only from coins). Redbad lost Frisia Citerior to Pepin of Herstal at Dorestad (689/690), regained it '
    '(714–719) and defeated Charles Martel near Cologne (716). Whether one central kingship or several petty kingdoms is disputed. Ends 734: '
    'Charles Martel won at the Boarn, where Poppo was killed, and annexed the lands to the Lauwers; the Frisians east of the Lauwers, '
    'without a known king, were conquered by Charlemagne (772–785; the risings were part of the Saxon wars, S239 C039). Evidence tier A '
    '(I4 v1.24): first contemporary record 678 (Wilfrid\'s visit to Aldgisl, in Stephen of Ripon\'s Life of Wilfrid).'), note_zh=TAG[1] + (
    '7世纪下半叶弗里西亚王权以多雷斯塔德与乌得勒支为中心。同时代或近同时代史料所载之首位统治者为阿尔德吉斯尔，其接待威尔弗里德（678—679年）并拒宫相埃布罗因之要求；约650年为惯用起始'
    '（更早之奥杜尔夫仅见于钱币）。拉德博德于多雷斯塔德之役（689/690年）失近弗里西亚于赫斯塔尔的丕平，后收复（714—719年）并于科隆附近击败查理·马特（716年）。究为统一王权抑或数个小王国，尚有争议。'
    '止于734年：查理·马特胜于博恩河，波波战死，法兰克并吞至劳沃斯河之地；劳沃斯河以东无已知国王之弗里西亚人为查理曼所征服（772—785年；诸起事属萨克森战争，S239 C039）。'
    '证据等级A（I4 v1.24）：最早同时代记载为678年（里彭的斯蒂芬《威尔弗里德传》记其访阿尔德吉斯尔）。'))
d.set_span(MFR, 1, start_precision='exact', end_precision='exact', certainty='probable', source=W, note_en=TAG[0] + (
    'Lothair I\'s share of the Treaty of Verdun (August 843), with the imperial title: Frisia, Lotharingia, Burgundy, Provence and Italy, '
    'about 300,000–350,000 km². Ends 855: by the Treaty of Prüm Lothair divided it among his sons (Italy to Louis II, Lotharingia to '
    'Lothair II, Provence to Charles) and died on 29 September 855. Evidence tier A (I4 v1.24): first contemporary record 843 (the Annals '
    'of Saint-Bertin).'), note_zh=TAG[1] + (
    '洛泰尔一世依凡尔登条约（843年8月）所得之份地，兼帝号：弗里西亚、洛塔林吉亚、勃艮第、普罗旺斯与意大利，约30万至35万平方公里。止于855年：洛泰尔依普吕姆条约分国予诸子'
    '（意大利归路易二世，洛塔林吉亚归洛泰尔二世，普罗旺斯归查理），并于855年9月29日卒。证据等级A（I4 v1.24）：最早同时代记载为843年（《圣贝尔坦年代记》）。'))
d.set_span(LOT, 1, start_precision='exact', end_precision='exact', certainty='probable', source=W, note_en=TAG[0] + (
    'Lothair II\'s kingdom from the Treaty of Prüm (855), from Frisia to the Jura, ruled from Aachen; it gained the northern part of '
    'Charles of Provence\'s kingdom (Lyon, Vienne, 863). Ends 869: Lothair II died on 8 August 869 without legitimate heirs and his uncles '
    'partitioned the kingdom at Meerssen (870). Zwentibold (895–900) was a sub-king appointed by his father Arnulf and the later dukes '
    'were royal appointees (S49 D10). Evidence tier A (I4 v1.24): first contemporary record 855 (the Annals of Saint-Bertin and of Fulda).'), note_zh=TAG[1] + (
    '洛泰尔二世自普吕姆条约（855年）所得之王国，自弗里西亚至汝拉山，治于亚琛；863年取普罗旺斯的查理王国北部（里昂、维埃纳）。止于869年：洛泰尔二世于869年8月8日卒，无合法继承人，'
    '其叔父于墨尔森瓜分王国（870年）。兹文提博尔德（895—900年）为其父阿努尔夫所立之附属国王，其后诸公爵皆由国王任命（S49 D10）。证据等级A（I4 v1.24）：最早同时代记载为855年（《圣贝尔坦年代记》与《富尔达年代记》）。'))
d.set_span(ARL, 1, start_precision='exact', end_precision='exact', certainty='probable', source=W + ';' + TBU, note_en=TAG[0] + (
    'Rudolph I of the Elder House of Welf was crowned king of Upper Burgundy at Saint-Maurice (January 888); his son Rudolph II received '
    'Lower Burgundy (Provence) from Hugh of Arles (933) in exchange for his Italian claims: one kingdom under the same house (§3.2, as '
    'Wessex–England), the Kingdom of Burgundy, called the Kingdom of Arles from the 12th century. The Bosonid kingdom of Lower Burgundy '
    '(879–933) is a polity of its own (D3 a: another house). Under Conrad (937–993) Otto I protected the kingdom; its king kept his own '
    'succession and wars (the Saracens of Fraxinetum, 972–973). Ends 1032: Rudolph III died without heirs (6 September 1032) and the kingdom '
    'passed to Emperor Conrad II under the agreements of 1006–1018. Nominal end: 1378 (the imperial vicariate granted to the Dauphin; one of '
    'the Empire\'s three kingdoms without a royal government of its own; S239 R3 b). Evidence tier A (I4 v1.24): first contemporary record '
    '888 (the Annals of Saint-Vaast and Regino).'), note_zh=TAG[1] + (
    '韦尔夫老家族之鲁道夫一世于圣莫里斯加冕为上勃艮第国王（888年1月）；其子鲁道夫二世以放弃意大利王位为条件，自阿尔勒的于格处获下勃艮第（普罗旺斯）（933年）：同一王室下之同一王国'
    '（§3.2，同威塞克斯—英格兰），即勃艮第王国，12世纪起称阿尔勒王国。博索家族之下勃艮第王国（879—933年）另为一政权（D3 a：另一王室）。康拉德在位时（937—993年）奥托一世保护该国；'
    '国王自主继承与征战（972—973年驱逐弗拉克西内图姆之撒拉森人）。止于1032年：鲁道夫三世无嗣而卒（1032年9月6日），王国依1006—1018年之约归皇帝康拉德二世。名义终止：1378年'
    '（帝国代理权授予多菲；为帝国三王国之一而无本国王室政府；S239 R3 b）。证据等级A（I4 v1.24）：最早同时代记载为888年（《圣瓦斯特年代记》与雷吉诺）。'))
for pid, typ, en, zh, s, e, nen, nzh in [
        (FRA, 'historiographic', 'Merovingian kingdom', '墨洛温王国', '481', '751', 'Under the Merovingian kings', '墨洛温诸王时期'),
        (FRI, 'alternative', 'Magna Frisia', '大弗里西亚', '', '', 'The modern name for the realm at its widest', '指其最大疆域之近代称谓'),
        (MFR, 'alternative', 'Francia Media', '中法兰克', '', '', 'Latin name', '拉丁语称谓'),
        (ARL, 'historiographic', 'Kingdom of Burgundy-Arles', '勃艮第-阿尔勒王国', '933', '1032', 'The united kingdom after 933', '933年后之统一王国')]:
    if not any(n['polity_id'] == pid and n['name_en'] == en for n in d.t['polity_names']):
        d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. adds (S239 screening adds; D3–D6 a)
CAT = ADD({'evidence_tier': 'A', 'present_day_codes': 'GBR', 'name_en': 'Kingdom of the Catuvellauni', 'name_zh': '卡图维劳尼王国',
           'enwiki': 'Catuvellauni', 'wikidata': 'Q1051384', 'founder_en': 'Tasciovanus', 'founder_zh': '塔西奥瓦努斯'},
          [SP(-20, 43, W + ';' + BCUN + ';' + WCAT, (
              'S239 C006. Tasciovanus was the first king to mint at Verlamion (c. 20 BCE), with the legend RICON ("king"); for a time (c. 15–10 BCE) he '
              'minted at Camulodunum, the capital of the Trinovantes. His son Cunobelinus (c. 9 – c. 40) took Camulodunum for good and made it his seat and '
              'mint; Suetonius calls him "king of the Britons" and the Dobunni were tributary to him (Dio). His sons Togodumnus and Caratacus led the resistance '
              'to the Claudian invasion. Traditional (nominal) start: 54 BCE (Cassivellaunus, whose tribe Caesar does not name; S49 rule 3). Ends 43: Aulus '
              'Plautius defeated the brothers on the Medway and the Thames and Claudius took Camulodunum; Caratacus fought on in Wales to 51. Coins name '
              'successive rulers (the S151 R4 reading). Evidence tier A (I4 v1.24): first contemporary record c. 20 BCE (Tasciovanus\'s coins).'), (
              'S239 C006。塔西奥瓦努斯为首位于维拉米昂铸币之王（约前20年），钱文RICON（“王”）；一度（约前15—前10年）于特里诺文特人之都卡穆洛杜努姆铸币。其子库诺贝林（约9—约40年）'
              '永久取得卡穆洛杜努姆，以为驻地与铸币所；苏埃托尼乌斯称之为“不列颠人之王”，多布尼人向其纳贡（狄奥）。其子托戈杜姆努斯与卡拉塔克斯领导抵抗克劳狄入侵。'
              '传统（名义）起始：前54年（卡西维劳努斯，恺撒未记其部族；S49第3条）。止于43年：奥卢斯·普劳提乌斯于梅德韦河与泰晤士河击败兄弟二人，克劳狄攻取卡穆洛杜努姆；卡拉塔克斯转战威尔士至51年。'
              '钱币载相继之统治者（S151 R4解读）。证据等级A（I4 v1.24）：最早同时代记载约为前20年（塔西奥瓦努斯之钱币）。'), sp='circa')],
          [P(-20, 9, 'Tasciovanus at Verlamion', '维拉米昂之塔西奥瓦努斯',
             'From the first royal coinage at Verlamion (c. 20 BCE): Tasciovanus\'s expansion against the Trinovantes and his brief hold on Camulodunum, until his death (c. 9).',
             '自维拉米昂首铸王钱（约前20年）起：塔西奥瓦努斯向特里诺文特人扩张，一度据有卡穆洛杜努姆，至其卒（约9年）止。'),
           P(9, 43, 'Cunobelinus and his sons', '库诺贝林及其诸子',
             'From Cunobelinus\'s accession (c. 9): Camulodunum as royal seat, hegemony over south-eastern Britain and trade with Rome, until the Claudian conquest (43).',
             '自库诺贝林即位（约9年）起：以卡穆洛杜努姆为王都，称霸不列颠东南，与罗马通商，至克劳狄征服（43年）止。')],
          W + ';' + BCUN, 'S239 C006 add')
ATR = ADD({'evidence_tier': 'A', 'present_day_codes': 'GBR', 'name_en': 'Kingdom of the Atrebates', 'name_zh': '阿特雷巴特王国',
           'enwiki': 'Atrebates', 'wikidata': 'Q164811', 'founder_en': 'Commius', 'founder_zh': '科密乌斯'},
          [SP(-50, 42, W + ';' + HFA, (
              'S239 C005. Commius, king of the Gaulish Atrebates and Caesar\'s ally, then a leader of the revolt of 52 BCE, crossed to Britain (c. 51–50 BCE) '
              'and by about 30 BCE ruled the British Atrebates from Calleva, issuing coins in his name. Three kings who styled themselves his sons followed: '
              'Tincomarus at Calleva (c. 25 BCE – c. 8 CE), expelled and a suppliant to Augustus (Res Gestae 32); Eppillus at Noviomagus, sole king from '
              'c. 8 with the title rex on his coins, recognised by Augustus; and Verica (c. 15 – c. 42), pressed by the Catuvellauni (Calleva lost c. 25). '
              'A king recognised by Rome kept his own succession and wars (I2 T3: not installed by the patron). Ends c. 42: Caratacus conquered the kingdom '
              'and Verica fled to Claudius, the pretext for the invasion of 43; the client kingdom of Togidubnus is recorded separately (X0958). Evidence '
              'tier A (I4 v1.24): first contemporary record c. 45–30 BCE (the coins of Commius).'), (
              'S239 C005。高卢阿特雷巴特人之王、恺撒之盟友科密乌斯，后为前52年起事之领袖，渡海至不列颠（约前51—前50年），约前30年已于卡莱瓦统治不列颠阿特雷巴特人，以己名铸币。'
              '其后三王皆自称其子：卡莱瓦之廷科马鲁斯（约前25—约8年），被逐而求助于奥古斯都（《神圣奥古斯都功业录》第32节）；诺维奥马古斯之埃皮卢斯，约8年起为唯一之王，钱文称rex，'
              '获奥古斯都承认；以及韦里卡（约15—约42年），受卡图维劳尼人进逼（约25年失卡莱瓦）。获罗马承认之王仍自主继承与征战（I2 T3：非宗主所立）。止于约42年：卡拉塔克斯征服该国，'
              '韦里卡投奔克劳狄，成为43年入侵之借口；托吉杜布努斯之附庸王国另行记录（X0958）。证据等级A（I4 v1.24）：最早同时代记载约为前45—前30年（科密乌斯之钱币）。'),
              sp='circa', ep='circa')],
          [P(-50, 8, 'Commius and Tincomarus', '科密乌斯与廷科马鲁斯',
             'From Commius\'s arrival in Britain (c. 50 BCE): Calleva as royal seat and mint, Tincomarus\'s Roman-style coinage and the division with Eppillus, until Tincomarus\'s expulsion (c. 8).',
             '自科密乌斯抵不列颠（约前50年）起：卡莱瓦为王都与铸币所，廷科马鲁斯之罗马式钱币，与埃皮卢斯分治，至廷科马鲁斯被逐（约8年）止。'),
           P(8, 42, 'Eppillus and Verica', '埃皮卢斯与韦里卡',
             'From Tincomarus\'s expulsion (c. 8): Eppillus and Verica as kings recognised by Rome at Noviomagus, the loss of Calleva to the Catuvellauni, until Verica\'s flight (c. 42).',
             '自廷科马鲁斯被逐（约8年）起：埃皮卢斯与韦里卡为罗马承认之王，治于诺维奥马古斯，卡莱瓦失于卡图维劳尼人，至韦里卡出奔（约42年）止。')],
          W + ';' + HFA, 'S239 C005 add')
ARV = ADD({'evidence_tier': 'B', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of the Arverni', 'name_zh': '阿维尔尼王国',
           'enwiki': 'Arverni', 'wikidata': 'Q382553', 'founder_en': 'Luernius', 'founder_zh': '卢埃尔尼乌斯'},
          [SP(-150, -121, W + ';' + SMB, (
              'S239 C002; D4 a. The Arverni of the Massif Central, who treated with Hasdrubal in 207 BCE, were ruled in the 2nd century BCE by kings: '
              'Posidonius (in Athenaeus 4.37; Strabo 4.2.3) describes the largesse of Luernius, whose power reached from the Rhine to the Pyrenees, and his '
              'son Bituitus led the Arverni and the Allobroges against Rome. Two successive kings named by an early record (the S227 R1 reading); modern '
              'scholars see their "empire" as a hierarchical confederation of client peoples (Vellavii, Gabali, Cadurci), not the nationalist construction '
              'of the 19th century. Luernius\'s reign is not dated: the start is conventional (c. 150 BCE, certainty disputed). Ends 121 BCE: Fabius Maximus '
              'defeated Bituitus at the confluence of the Isère and the Rhône; Bituitus was taken to Rome and held at Alba Fucens. The Arverni kept their '
              'independence under an aristocratic government until 52 BCE (Celtillus was killed for seeking the kingship): recorded with the Aedui (D4 a). '
              'Evidence tier B (I4 v1.24): first contemporary record 121 BCE (the Roman annals of the war, through Livy\'s epitome and the Fasti), in the '
              'second half; borderline (within 25 years of the midpoint), decided by the tradition behind Luernius (Posidonius, early 1st century BCE).'), (
              'S239 C002；D4 a。中央高原之阿维尔尼人前207年曾与哈斯德鲁巴通使，前2世纪由国王统治：波西多尼乌斯（见阿忒纳乌斯4.37；斯特拉波4.2.3）记卢埃尔尼乌斯之慷慨，其势力自莱茵河及于比利牛斯山，'
              '其子比图伊图斯率阿维尔尼人与阿洛布罗基人抗罗马。早期记载所称相继之二王（S227 R1解读）；今之学者视其“帝国”为附属诸族（韦拉维人、加巴利人、卡杜尔奇人）之层级联盟，非19世纪民族主义之建构。'
              '卢埃尔尼乌斯在位无确切年代：起始为惯用（约前150年，确定性为有争议）。止于前121年：法比乌斯·马克西穆斯于伊泽尔河与罗讷河汇流处击败比图伊图斯；比图伊图斯被押往罗马，羁于阿尔巴富肯斯。'
              '阿维尔尼人此后于贵族政府下保持独立至前52年（凯尔蒂卢斯因图谋王位被杀）：与埃杜依人一并记录（D4 a）。证据等级B（I4 v1.24）：最早同时代记载为前121年（罗马战事年代记，经李维摘要与执政官年表传世），'
              '在后半段；属临界（距中点25年内），依卢埃尔尼乌斯之传说来源（波西多尼乌斯，前1世纪初）判定。'), cert='disputed', sp='circa')],
          [P(-150, -121, 'Arvernian hegemony', '阿维尔尼霸权',
             'From the conventional start (c. 150 BCE): the kings Luernius and Bituitus over a confederation of client peoples, until Fabius Maximus\'s victory at the Isère.',
             '自惯用起始（约前150年）起：卢埃尔尼乌斯与比图伊图斯二王统领附属诸族之联盟，至法比乌斯·马克西穆斯于伊泽尔河之胜止。')],
          W + ';' + SMB, 'S239 C002 add (D4 a)')
SUE = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of the Suessiones', 'name_zh': '苏埃西翁王国',
           'enwiki': 'Suessiones', 'wikidata': 'Q1196925', 'founder_en': 'Diviciacus', 'founder_zh': '迪维奇亚库斯'},
          [SP(-80, -57, W, (
              'S239 C004; D4 a. The Remi told Caesar (Bellum Gallicum 2.4) that within living memory Diviciacus, king of the Suessiones, had been "the most '
              'powerful man in all Gaul", ruling much of Belgica and part of Britain; his successor Galba was chosen in 57 BCE to command the Belgic league '
              'of some 300,000 men. Two successive kings in a contemporary record (the S227 R1 reading); the Suessiones shared laws and magistrates with the '
              'Remi and held twelve towns. Diviciacus\'s reign is not dated (c. 80 BCE, certainty disputed). Ends 57 BCE: after the defeat on the Axona Caesar '
              'besieged Noviodunum and Galba surrendered, giving hostages. Evidence tier A (I4 v1.24): first contemporary record 57 BCE (Caesar), borderline '
              '(within 25 years of the midpoint), decided by the bronze coins that may name Diviciacus (DEIOVIGIIACOS).'), (
              'S239 C004；D4 a。雷米人告恺撒（《高卢战记》2.4）：苏埃西翁国王迪维奇亚库斯在世人记忆中为“全高卢最有权势之人”，统治比利时高卢大部及不列颠之一部；其继承者加尔巴于前57年被推为'
              '约30万人之比利其联军统帅。同时代记载所称相继之二王（S227 R1解读）；苏埃西翁人与雷米人共法律与长官，领十二城。迪维奇亚库斯在位无确切年代（约前80年，确定性为有争议）。'
              '止于前57年：阿克索纳河之败后恺撒围诺维奥杜努姆，加尔巴投降并交出人质。证据等级A（I4 v1.24）：最早同时代记载为前57年（恺撒），属临界（距中点25年内），依或载迪维奇亚库斯之名之铜币（DEIOVIGIIACOS）判定。'),
              cert='disputed', sp='circa')],
          [P(-80, -57, 'Diviciacus and Galba', '迪维奇亚库斯与加尔巴',
             'From the conventional start of Diviciacus\'s reign (c. 80 BCE): hegemony over Belgica and part of Britain, Galba\'s command of the Belgic league, until the surrender to Caesar (57 BCE).',
             '自迪维奇亚库斯在位之惯用起始（约前80年）起：称霸比利时高卢及不列颠之一部，加尔巴统率比利其联军，至向恺撒投降（前57年）止。')],
          W, 'S239 C004 add (D4 a)')
AQU = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Duchy of Aquitaine', 'name_zh': '阿基坦公国',
           'qualifier_en': 'Merovingian era', 'qualifier_zh': '墨洛温时代', 'enwiki': '', 'wikidata': '', 'founder_en': 'Odo the Great', 'founder_zh': '大奥多'},
          [SP(715, 768, W + ';' + BCM, (
              'S239 C040; D5 a. Odo (Eudes), duke of Aquitaine and Vasconia by 700, declared himself independent during the Frankish civil war of 715 and '
              'ruled from the Loire to the Pyrenees from Toulouse; he allied with Chilperic II and Ragenfrid (718), defeated the Umayyads at Toulouse (721), '
              'married his daughter to the Berber rebel Munuza, and fought Charles Martel (731) before seeking his alliance at Tours (732). Nominal start: '
              '700 (Odo duke under the Merovingian kings). Charles Martel made Hunald give a promise of faith and taxes (735), but Hunald rebelled in 736, '
              '742 and 745 and kept the duchy undiminished; Waiofar sheltered Grifo and fought Pepin the Short for eight years. Like Agilolfing Bavaria '
              '(P02035, S231) the dukes passed V1–V3: their own succession, army and wars. Ends 768: Pepin conquered Aquitaine in the Aquitanian War '
              '(760–768) and Waiofar was killed (2 June 768); Hunald II\'s revolt (768–769) was put down by Charlemagne. Evidence tier A (I4 v1.24): first '
              'contemporary record 718 (the continuations of Fredegar).'), (
              'S239 C040；D5 a。阿基坦与瓦斯科尼亚公爵奥多（厄德）至迟700年已在位，于715年法兰克内战中宣布独立，以图卢兹为治所统治自卢瓦尔河至比利牛斯山之地；与希尔佩里克二世及拉根弗里德结盟（718年），'
              '于图卢兹击败倭马亚军（721年），以女嫁柏柏尔叛将穆努扎，与查理·马特交战（731年），后于图尔之役求其结盟（732年）。名义起始：700年（奥多为墨洛温诸王治下之公爵）。'
              '查理·马特迫于纳尔德立信誓并纳税（735年），然于纳尔德于736、742与745年三度反叛而保全公国；韦法尔收容格里福，与矮子丕平交战八年。与阿吉洛尔芬家族之巴伐利亚（P02035，S231）同，'
              '诸公爵合于V1—V3：自主继承、军队与战争。止于768年：丕平于阿基坦战争（760—768年）中征服阿基坦，韦法尔被杀（768年6月2日）；于纳尔二世之叛（768—769年）为查理曼所平。'
              '证据等级A（I4 v1.24）：最早同时代记载为718年（弗雷德加续编）。'))],
          [P(715, 735, 'Odo the Great', '大奥多',
             'From Odo\'s independence in the Frankish civil war (715): the alliance with Neustria, the victory over the Umayyads at Toulouse (721), the wars with Charles Martel and Tours (732), until Odo\'s death (735).',
             '自奥多于法兰克内战中独立（715年）起：与纽斯特里亚结盟，图卢兹之役胜倭马亚军（721年），与查理·马特之战及图尔之役（732年），至奥多卒（735年）止。'),
           P(735, 768, 'Hunald and Waiofar', '于纳尔与韦法尔',
             'From Charles Martel\'s expedition to Aquitaine (735): Hunald\'s promise of faith and his revolts, Waiofar\'s war with Pepin the Short, until the Frankish conquest (768).',
             '自查理·马特远征阿基坦（735年）起：于纳尔之信誓与历次反叛，韦法尔与矮子丕平之战，至法兰克征服（768年）止。')],
          W + ';' + BCM, 'S239 C040 add (D5 a)')
PRV = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Kingdom of Provence', 'name_zh': '普罗旺斯王国',
           'qualifier_en': 'Carolingian', 'qualifier_zh': '加洛林', 'enwiki': '', 'wikidata': '', 'founder_en': 'Charles of Provence', 'founder_zh': '普罗旺斯的查理'},
          [SP(855, 863, W + ';' + TBU, (
              'D3 a (S239 C050; S50: Provence on the list). By the Treaty of Prüm (855) Lothair I left his youngest son Charles the kingdom of Provence and '
              'Lower Burgundy, with Vienne and Lyon: one of the three kingdoms of the partition of Middle Francia among heirs, as Lotharingia (P00348) and '
              'Louis II\'s Italy. The epileptic boy king ruled through his regent Girart of Vienne, who repelled the Vikings and, in 861, Charles the Bald\'s '
              'invasion as far as Mâcon. Ends 863: Charles died on 25 January 863 and his brothers divided the kingdom (Lothair II the north, Louis II '
              'Provence). Evidence tier A (I4 v1.24): first contemporary record 855 (the Annals of Saint-Bertin).'), (
              'D3 a（S239 C050；S50：普罗旺斯在候选名单）。洛泰尔一世依普吕姆条约（855年）将普罗旺斯与下勃艮第王国（含维埃纳与里昂）遗予幼子查理：为中法兰克诸子分国所成三国之一，'
              '与洛塔林吉亚（P00348）及路易二世之意大利同。患癫痫之少年国王由摄政维埃纳的吉拉尔理政，吉拉尔击退维京人，并于861年挡住秃头查理远至马孔之入侵。止于863年：查理于863年1月25日卒，'
              '其兄长瓜分其国（洛泰尔二世得北部，路易二世得普罗旺斯）。证据等级A（I4 v1.24）：最早同时代记载为855年（《圣贝尔坦年代记》）。'))],
          [P(855, 863, 'Charles of Provence and Girart', '普罗旺斯的查理与吉拉尔',
             'From the Treaty of Prüm (855): the boy king under the regent Girart of Vienne, the Viking raids up the Rhône, until the partition at Charles\'s death (863).',
             '自普吕姆条约（855年）起：少年国王与摄政维埃纳的吉拉尔，维京人沿罗讷河之劫掠，至查理卒后之分割（863年）止。')],
          W + ';' + TBU, 'D3 a add')
LBU = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA;CHE', 'name_en': 'Kingdom of Lower Burgundy', 'name_zh': '下勃艮第王国',
           'enwiki': 'Lower Burgundy', 'wikidata': 'Q33242', 'founder_en': 'Boso', 'founder_zh': '博索'},
          [SP(879, 933, W + ';' + TBU, (
              'D3 a (S239 C050; S50: Provence on the list). After the death of Louis the Stammerer, the bishops and nobles of the Rhône and Saône assembled '
              'at Mantaille elected Count Boso of Vienne king (15 October 879), the first non-Carolingian king in the West for more than a century, over the '
              'provinces of Arles, Aix, Vienne, Lyon and Besançon. The Carolingian kings took the north and Vienne (882) and Boso kept Provence. His son '
              'Louis was proclaimed king at Valence (890), was crowned emperor in Italy (901), and after Berengar blinded him (905) Hugh of Arles governed as '
              'regent and, from 928, as ruler without the royal title. A house of its own (the Bosonids), not the Welf kings of Upper Burgundy (P00404). '
              'Ends 933: Hugh, king of Italy, gave Lower Burgundy to Rudolph II in exchange for his Italian claims. Evidence tier A (I4 v1.24): first '
              'contemporary record 879 (the acts of the Synod of Mantaille).'), (
              'D3 a（S239 C050；S50：普罗旺斯在候选名单）。口吃者路易卒后，罗讷河与索恩河之主教与贵族集会于芒塔耶，推维埃纳伯爵博索为王（879年10月15日），为西方逾百年来首位非加洛林国王，'
              '辖阿尔勒、艾克斯、维埃纳、里昂与贝桑松诸省。加洛林诸王取北部与维埃纳（882年），博索保有普罗旺斯。其子路易于瓦朗斯被拥立为王（890年），于意大利加冕称帝（901年），'
              '为贝伦加尔刺瞎后（905年）由阿尔勒的于格摄政，928年起以统治者身份理政而不称王。另一王室（博索家族），非上勃艮第之韦尔夫诸王（P00404）。止于933年：意大利国王于格以下勃艮第'
              '换取鲁道夫二世放弃意大利王位。证据等级A（I4 v1.24）：最早同时代记载为879年（芒塔耶会议文书）。'))],
          [P(879, 905, 'Boso and Louis the Blind', '博索与瞎子路易',
             'From the election at Mantaille (879): the loss of the north and Vienne (882), Louis\'s proclamation at Valence (890) and his Italian adventure, until his blinding (905).',
             '自芒塔耶推举（879年）起：失北部与维埃纳（882年），路易于瓦朗斯被拥立（890年）及其意大利之役，至其被刺瞎（905年）止。'),
           P(905, 933, 'Regency of Hugh of Arles', '阿尔勒的于格摄政',
             'From Louis\'s blinding (905): Hugh of Arles as regent and, from 928, ruler; his kingship of Italy (926), until he ceded the kingdom to Rudolph II (933).',
             '自路易被刺瞎（905年）起：阿尔勒的于格摄政，928年起为统治者；其兼任意大利国王（926年），至将王国让予鲁道夫二世（933年）止。')],
          W + ';' + TBU, 'D3 a add')
PRC = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA;MCO', 'name_en': 'County of Provence', 'name_zh': '普罗旺斯伯国',
           'enwiki': 'County of Provence', 'wikidata': 'Q2991382', 'founder_en': 'William I', 'founder_zh': '纪尧姆一世'},
          [SP(961, 1481, W + ';' + TPR, (
              'S239 C061 (R3 b). The brothers William I and Rotbold I, counts of Arles and Avignon, took the title count of Provence (c. 961) and expelled '
              'the Saracens of Fraxinetum (973); vassals in name of the kings of Burgundy and, from 1032, of the Empire, the counts were "in practice largely '
              'independent" and made their own wars and treaties (the Baussenque wars, 1144–1162; the alliance of 1184). Nominal start: 948 (Boso II, count '
              'of Arles; Tacitus Historical Atlas). The house of Barcelona held it from Douce I\'s marriage to Ramon Berenguer III (1112), the march north of '
              'the Durance going to Toulouse (1125); with Beatrice\'s marriage to Charles of Anjou (1246) and his conquest of Sicily (1266) it was held in '
              'personal union with the Angevin kingdom of Naples (P00609, §3.2) and from 1382 by the second house of Anjou. Under R3 b each unit of Imperial '
              'Burgundy is tested singly. Ends 1481: Charles of Maine bequeathed Provence to Louis XI (11 December 1481); united with France in 1486–1487. '
              'Evidence tier A (I4 v1.24): first contemporary record 961 (charters of the counts).'), (
              'S239 C061（R3 b）。阿尔勒与阿维尼翁伯爵纪尧姆一世与罗特博尔德一世兄弟取普罗旺斯伯爵之号（约961年），并逐弗拉克西内图姆之撒拉森人（973年）；名义上为勃艮第国王之封臣，1032年起为帝国之封臣，'
              '诸伯爵“实际上基本独立”，自主征战缔约（1144—1162年博氏战争；1184年之盟）。名义起始：948年（阿尔勒伯爵博索二世；塔西佗历史地图集）。自杜塞一世嫁拉蒙·贝伦格尔三世（1112年）起由巴塞罗那家族领有，'
              '迪朗斯河以北之边区归图卢兹（1125年）；贝阿特丽斯嫁安茹的查理（1246年）及其征服西西里（1266年）后，与安茹之那不勒斯王国为共主邦联（P00609，§3.2），1382年起由第二安茹家族领有。'
              '依R3 b，帝国勃艮第诸单位逐一检验。止于1481年：曼恩的查理将普罗旺斯遗赠路易十一（1481年12月11日）；1486—1487年与法国合并。证据等级A（I4 v1.24）：最早同时代记载为961年（伯爵之特许状）。'),
              sp='circa')],
          [P(961, 1032, 'First counts of Provence', '最早之普罗旺斯伯爵',
             'From William I and Rotbold I (c. 961): the expulsion of the Saracens of Fraxinetum (973), the joint rule of the Bosonid lines under the kings of Burgundy, until the kingdom passed to the Empire (1032).',
             '自纪尧姆一世与罗特博尔德一世（约961年）起：逐弗拉克西内图姆之撒拉森人（973年），博索家族诸支在勃艮第国王治下共治，至王国归于帝国（1032年）止。'),
           P(1032, 1112, 'Provence in the Empire', '帝国中之普罗旺斯',
             'From the passing of the Kingdom of Burgundy to Conrad II (1032): the joint counts, the Toulouse claim to the marquisate, Gerberga\'s rule, until Douce I\'s marriage to Ramon Berenguer III (1112).',
             '自勃艮第王国归康拉德二世（1032年）起：诸伯爵共治，图卢兹对边区侯爵之要求，热尔贝加之统治，至杜塞一世嫁拉蒙·贝伦格尔三世（1112年）止。'),
           P(1112, 1246, 'House of Barcelona', '巴塞罗那家族',
             'From the Catalan marriage (1112): the partition with Toulouse (1125), the Baussenque wars (1144–1162), Alfonso II and Ramon Berenguer IV at Aix, until Beatrice\'s marriage to Charles of Anjou (1246).',
             '自加泰罗尼亚联姻（1112年）起：与图卢兹分割（1125年），博氏战争（1144—1162年），阿方索二世与拉蒙·贝伦格尔四世治于艾克斯，至贝阿特丽斯嫁安茹的查理（1246年）止。'),
           P(1246, 1382, 'First house of Anjou', '第一安茹家族',
             'From Charles of Anjou\'s marriage (1246): the union with the kingdom of Naples (1266), the papacy at Avignon, the Black Death, until Joanna I\'s death (1382).',
             '自安茹的查理成婚（1246年）起：与那不勒斯王国联合（1266年），教廷居阿维尼翁，黑死病，至乔万娜一世卒（1382年）止。'),
           P(1382, 1481, 'Second house of Anjou', '第二安茹家族',
             'From Louis I of Anjou\'s succession (1382): the war of the Union of Aix (1382–1387), the loss of Nice to Savoy (1388), King René at Aix, until the bequest to Louis XI (1481).',
             '自安茹的路易一世继承（1382年）起：艾克斯联盟之战（1382—1387年），尼斯失于萨伏依（1388年），好国王勒内治于艾克斯，至遗赠路易十一（1481年）止。')],
          W + ';' + TPR, 'S239 C061 add (R3 b)')
FCB = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Free County of Burgundy', 'name_zh': '勃艮第自由伯国',
           'enwiki': 'County of Burgundy', 'wikidata': 'Q642314', 'founder_en': 'Otto-William', 'founder_zh': '奥托-纪尧姆'},
          [SP(982, 1156, W + ';' + TBU, (
              'S239 C063; D6 a (R3 b). Otto-William, son of King Adalbert of Italy, married Ermentrude of Roucy (982) and organised her lands around '
              'Besançon and Dole as the County of Burgundy within the Kingdom of Burgundy; he fought Robert II of France for the duchy of Burgundy '
              '(1002–1005). The Ivrean counts kept their own succession and wars inside the Empire after 1032: Renaud III refused homage to Lothair III '
              '(1127) and won after about ten years of war, whence the name Free County. Ends 1156: Frederick I married the heiress Beatrice I (9 June '
              '1156) and held the county as emperor; his son Otto I, the Andechs and Chalon counts, French administration from 1295 and the Valois dukes '
              'from 1384 are recorded (D6 a, i5_v3). Evidence tier A (I4 v1.24): first contemporary record 982 (charters of Otto-William).'), (
              'S239 C063；D6 a（R3 b）。意大利国王阿达尔贝特之子奥托-纪尧姆娶鲁西的埃芒特吕德（982年），将其在贝桑松与多勒一带之领地组成勃艮第王国内之勃艮第伯国；其与法王罗贝尔二世争夺勃艮第公国（1002—1005年）。'
              '1032年后伊夫雷亚家族诸伯爵在帝国内仍自主继承与征战：雷诺三世拒向洛泰尔三世称臣（1127年），经约十年战争而胜，遂有“自由伯国”之称。止于1156年：腓特烈一世娶女继承人贝阿特丽斯一世（1156年6月9日），'
              '以皇帝身份领有该伯国；其子奥托一世、安德克斯与沙隆家族诸伯爵、1295年起之法国管治及1384年起之瓦卢瓦诸公爵另行记录（D6 a，i5_v3）。证据等级A（I4 v1.24）：最早同时代记载为982年（奥托-纪尧姆之特许状）。'))],
          [P(982, 1127, 'Otto-William and the Ivrean counts', '奥托-纪尧姆与伊夫雷亚家族诸伯爵',
             'From Otto-William\'s marriage (982): the war for the duchy (1002–1005), the county within the Kingdom of Burgundy and from 1032 the Empire, the salt of Salins and the Jura routes, until Renaud III\'s accession (1127).',
             '自奥托-纪尧姆成婚（982年）起：争夺公国之战（1002—1005年），伯国先属勃艮第王国、1032年起属帝国，萨兰之盐与汝拉商路，至雷诺三世即位（1127年）止。'),
           P(1127, 1156, 'Renaud III and the Free County', '雷诺三世与自由伯国',
             'From Renaud III\'s refusal of homage to Lothair III (1127) and his war against the emperor, through Beatrice I\'s minority under her uncle\'s regency, until her marriage to Frederick I (1156).',
             '自雷诺三世拒向洛泰尔三世称臣（1127年）及其对皇帝之战起，经贝阿特丽斯一世于其叔父摄政下之幼年，至其嫁腓特烈一世（1156年）止。')],
          W + ';' + TBU, 'S239 C063 add (D6 a, R3 b)')
DAU = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'Dauphiné of Viennois', 'name_zh': '维埃诺瓦多菲内',
           'enwiki': 'Dauphiné', 'wikidata': 'Q151999', 'founder_en': 'Guigues I', 'founder_zh': '吉格一世'},
          [SP(1030, 1349, W + ';' + BDAU, (
              'S239 C065 (R3 b). Guigues I of Albon, count in Oisans, Grésivaudan and Briançonnais (from about 1030), and his heirs gathered the southern '
              'county of Vienne in the Kingdom of Burgundy; Guigues III was the first count of Albon (1079). Guigues IV\'s byname le Dauphin became the '
              'title dauphin of Viennois from Guigues V (1142), and the counts made their own wars and treaties within the Empire (with Savoy, 1282–1334). '
              'The house of Burgundy (1228) and the house of La Tour du Pin (1282) inherited it in turn; the dauphins of La Tour du Pin "extended their '
              'domain and developed governmental and judiciary institutions" (Britannica). Ends 1349: Humbert II, indebted and childless, sold the Dauphiné '
              'to the future Charles V by the Treaty of Romans (16 July 1349), on condition that it remain distinct from the kingdom. Evidence tier A '
              '(I4 v1.24): first contemporary record c. 1030 (charters of Guigues I).'), (
              'S239 C065（R3 b）。阿尔邦的吉格一世，奥伊桑、格雷西沃当与布里扬松内之伯爵（约1030年起），与其后嗣聚合勃艮第王国内维埃纳伯国之南部；吉格三世为首位阿尔邦伯爵（1079年）。'
              '吉格四世之绰号“多菲”自吉格五世（1142年）起成为维埃诺瓦多菲之称号，诸伯爵在帝国内自主征战缔约（与萨伏依，1282—1334年）。勃艮第家族（1228年）与拉图尔迪潘家族（1282年）相继继承；'
              '拉图尔迪潘家族诸多菲“扩展其领地，发展政府与司法机构”（不列颠百科全书）。止于1349年：负债无嗣之安贝尔二世依罗芒条约（1349年7月16日）将多菲内售予后来之查理五世，条件为不并入王国。'
              '证据等级A（I4 v1.24）：最早同时代记载约为1030年（吉格一世之特许状）。'), sp='circa')],
          [P(1030, 1142, 'Counts of Albon', '阿尔邦伯爵',
             'From Guigues I\'s counties in the Alps (c. 1030): the gathering of the southern Viennois, Guigues III\'s title count of Albon (1079), until Guigues V took the style dauphin (1142).',
             '自吉格一世之阿尔卑斯诸伯领（约1030年）起：聚合维埃诺瓦南部，吉格三世称阿尔邦伯爵（1079年），至吉格五世取“多菲”之号（1142年）止。'),
           P(1142, 1228, 'Guigues V and Beatrice', '吉格五世与贝阿特丽斯',
             'From Guigues V\'s accession as dauphin (1142): Beatrice of Albon\'s long rule with her husbands, among them Hugh III of Burgundy, until her death (1228).',
             '自吉格五世以多菲即位（1142年）起：阿尔邦的贝阿特丽斯与其诸夫（含勃艮第的于格三世）之长期统治，至其卒（1228年）止。'),
           P(1228, 1282, 'House of Burgundy', '勃艮第家族',
             'From Guigues VI\'s accession (1228): Embrun and Gap gained, the wars with Savoy begun, until the line ended with John I (1282).',
             '自吉格六世即位（1228年）起：取得昂布兰与加普，与萨伏依之战开始，至让一世绝嗣（1282年）止。'),
           P(1282, 1349, 'House of La Tour du Pin', '拉图尔迪潘家族',
             'From Humbert I\'s accession through Anne of Viennois (1282): the Delphinal council and chambre des comptes, the war with Savoy, Humbert II\'s debts, until the sale to France (1349).',
             '自安贝尔一世借维埃诺瓦的安娜即位（1282年）起：多菲御前会议与审计院，与萨伏依之战，安贝尔二世之债务，至售予法国（1349年）止。')],
          W + ';' + BDAU, 'S239 C065 add (R3 b)')
FOR = ADD({'evidence_tier': 'A', 'present_day_codes': 'FRA', 'name_en': 'County of Forcalquier', 'name_zh': '福卡尔基耶伯国',
           'enwiki': 'County of Forcalquier', 'wikidata': 'Q448712', 'founder_en': 'William III', 'founder_zh': '纪尧姆三世'},
          [SP(1129, 1209, W, (
              'S239 C069; D6 a (R3 b). The lands of the counts of Provence north of the Durance, with Forcalquier, Embrun and Gap, passed to Adelaide, the '
              'first to be styled countess of Forcalquier (c. 1110), and to her son William III of the Urgell branch of the house of Barcelona, who died on '
              '7 October 1129. Nominal start: 1110 (Adelaide). His sons and grandsons ruled jointly, made their own alliances (with Sancho of Provence, '
              'Toulouse and Genoa, 1184) and fought Alfonso II of Provence until the Treaty of Aix (1193) married the heiress Garsenda to him. Ends 1209: '
              'William IV died and Garsenda\'s inheritance united Forcalquier with Provence under her son Ramon Berenguer IV. Evidence tier A (I4 v1.24): '
              'first contemporary record 1129 (charters of the counts).'), (
              'S239 C069；D6 a（R3 b）。普罗旺斯伯爵在迪朗斯河以北之领地，连同福卡尔基耶、昂布兰与加普，传予首位称福卡尔基耶女伯爵之阿德莱德（约1110年），再传其子、巴塞罗那家族乌赫尔支系之纪尧姆三世，'
              '其卒于1129年10月7日。名义起始：1110年（阿德莱德）。其子孙共治，自主结盟（1184年与普罗旺斯的桑乔、图卢兹及热那亚），并与普罗旺斯的阿方索二世交战，至艾克斯条约（1193年）以女继承人加尔桑达嫁之。'
              '止于1209年：纪尧姆四世卒，加尔桑达之继承使福卡尔基耶于其子拉蒙·贝伦格尔四世治下与普罗旺斯合一。证据等级A（I4 v1.24）：最早同时代记载为1129年（伯爵之特许状）。'), cert='disputed')],
          [P(1129, 1209, 'Urgell counts of Forcalquier', '乌赫尔支系之福卡尔基耶伯爵',
             'From William III\'s death and the joint rule of his sons (1129): the counties north of the Durance, the alliance of 1184 and the war with Alfonso II, until the union with Provence (1209).',
             '自纪尧姆三世卒、其子共治（1129年）起：迪朗斯河以北诸伯领，1184年之盟与对阿方索二世之战，至与普罗旺斯合一（1209年）止。')],
          W, 'S239 C069 add (D6 a, R3 b)')
ADDS = [CAT, ATR, ARV, SUE, AQU, PRV, LBU, PRC, FCB, DAU, FOR]
assert ADDS == [f'P0{n}' for n in range(2061, 2072)], ADDS
for pid, typ, en, zh, s, e, nen, nzh in [
        (CAT, 'historiographic', 'Catuvellauni', '卡图维劳尼人', '', '', 'The people and civitas', '族名及部族邦'),
        (ATR, 'historiographic', 'Atrebates in Britain', '不列颠之阿特雷巴特人', '', '', 'The Belgic people in Britain', '不列颠之比利其人'),
        (ARV, 'historiographic', 'Arverni', '阿维尔尼人', '', '', 'The people', '族名'),
        (SUE, 'historiographic', 'Suessiones', '苏埃西翁人', '', '', 'The Belgic people', '比利其族名'),
        (AQU, 'historiographic', 'Duchy of Vasconia and Aquitaine', '瓦斯科尼亚与阿基坦公国', '', '', 'Odo ruled Vasconia (Gascony) and Aquitaine', '奥多兼领瓦斯科尼亚（加斯科涅）与阿基坦'),
        (LBU, 'historiographic', 'Kingdom of Provence', '普罗旺斯王国', '', '', 'Also Cisjurane Burgundy; distinct from Charles of Provence\'s kingdom (855–863)', '亦称汝拉山内勃艮第；有别于普罗旺斯的查理之王国（855—863年）'),
        (FCB, 'historiographic', 'Franche-Comté', '弗朗什-孔泰', '', '', 'The later name of the county', '伯国后来之名称'),
        (DAU, 'historiographic', 'County of Albon', '阿尔邦伯国', '1030', '1142', 'Before the style dauphin', '称多菲之前')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for a, b, typ, s, e, cert, nen, nzh in [
        (ATR, CAT, 'merged_into', 42, '', 'probable', 'Caratacus conquered the Atrebatic kingdom (c. 40–42) and Verica fled to Rome', '卡拉塔克斯征服阿特雷巴特王国（约40—42年），韦里卡奔罗马'),
        (AQU, FRA, 'merged_into', 768, '', 'certain', 'Conquered by Pepin the Short in the Aquitanian War (760–768)', '矮子丕平于阿基坦战争（760—768年）中征服'),
        (PRV, MFR, 'split_from', 855, '', 'certain', 'Treaty of Prüm', '普吕姆条约'),
        (PRV, LOT, 'merged_into', 863, '', 'certain', 'At Charles\'s death the north went to Lothair II (and Provence to Louis II\'s Italy)', '查理卒后北部归洛泰尔二世（普罗旺斯归路易二世之意大利）'),
        (LBU, ARL, 'merged_into', 933, '', 'certain', 'Hugh of Arles ceded Lower Burgundy to Rudolph II', '阿尔勒的于格将下勃艮第让予鲁道夫二世'),
        (PRC, KFR, 'merged_into', 1481, '', 'certain', 'Bequeathed to Louis XI by Charles of Maine', '曼恩的查理遗赠路易十一'),
        (DAU, KFR, 'merged_into', 1349, '', 'certain', 'Sold to the future Charles V (Treaty of Romans); kept distinct from the kingdom under the dauphins', '售予后来之查理五世（罗芒条约）；于诸多菲治下与王国分立'),
        (FOR, PRC, 'merged_into', 1209, '', 'certain', 'United with Provence through Garsenda\'s inheritance', '因加尔桑达之继承与普罗旺斯合一'),
        (FCB, HRE, 'merged_into', 1156, '', 'probable', 'Held by Frederick I through his marriage to Beatrice I', '腓特烈一世因娶贝阿特丽斯一世而领有'),
        (FRA, SOI, 'merged_into', 486, '', 'certain', '', '')][:-1]:
    d.add_relation(a, b, typ, start=s, end=e, certainty=cert, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
rp(BUR, [P(411, 436, 'Kingdom on the Rhine', '莱茵河畔之王国',
           'From the settlement as federates on the left bank of the Rhine under Gundahar (411/413): the raids into Belgica, until the destruction of the kingdom by Aetius and the Huns (436).',
           '自贡达哈尔率众为莱茵河左岸之同盟者（411/413年）起：侵入比利时高卢，至王国为埃提乌斯与匈人所灭（436年）止。'),
         P(443, 474, 'Sapaudia and the Rhône valley', '萨保迪亚与罗讷河谷',
           'From the settlement in Sapaudia (443): Gundioc and Chilperic I as kings and Roman generals, the Catalaunian Plains (451), the expansion to Lyon and the Rhône, until Gundobad\'s return from Italy (474).',
           '自定居萨保迪亚（443年）起：贡迪奥克与希尔佩里克一世兼国王与罗马将领，卡塔隆平原之战（451年），扩展至里昂与罗讷河，至贡多巴德自意大利返回（474年）止。'),
         P(474, 534, 'Gundobad to the Frankish conquest', '自贡多巴德至法兰克征服',
           'From Gundobad\'s return (474): the shared kingship of his brothers, the Lex Burgundionum, the war with Godegisel and Clovis (500–501), Sigismund\'s conversion and Vézeronce (524), until the Frankish conquest (534).',
           '自贡多巴德返回（474年）起：诸兄弟共王，《勃艮第法典》，与戈德吉塞尔及克洛维之战（500—501年），西吉斯蒙德改宗与韦泽龙斯之役（524年），至法兰克征服（534年）止。')], W + ';' + TBU)
rp(SOI, [P(461, 486, 'Aegidius and Syagrius', '埃吉迪乌斯与西阿格里乌斯',
           'From Aegidius\'s refusal to recognise Libius Severus (461): the war with the Visigoths, Syagrius\'s rule from Soissons, until Clovis\'s victory at Soissons (486).',
           '自埃吉迪乌斯拒认利比乌斯·塞维鲁（461年）起：与西哥特人之战，西阿格里乌斯治于苏瓦松，至克洛维于苏瓦松之胜（486年）止。')])
rp(FRA, [P(481, 511, 'Clovis I', '克洛维一世',
           'From Clovis\'s accession as king of the Salian Franks (c. 481): Soissons (486), the conquest of the Alamanni and of Visigothic Aquitaine at Vouillé (507), his baptism and the Frankish council of Orléans, until his death (511).',
           '自克洛维即萨利安法兰克王位（约481年）起：苏瓦松之役（486年），征服阿勒曼尼人及于武耶之役（507年）取西哥特之阿基坦，受洗与奥尔良宗教会议，至其卒（511年）止。'),
         P(511, 613, 'Partitioned Merovingian kingdoms', '墨洛温诸分国',
           'From the partition among Clovis\'s sons (511): the conquest of Burgundy, Thuringia and Provence, the kingdoms of Austrasia, Neustria and Burgundy, the wars of Brunhilda and Fredegund, until Chlothar II reunited the realm (613).',
           '自克洛维诸子分国（511年）起：征服勃艮第、图林根与普罗旺斯，奥斯特拉西亚、纽斯特里亚与勃艮第诸国，布伦希尔德与弗蕾德贡德之争，至克洛塔尔二世重新统一（613年）止。'),
         P(613, 687, 'Chlothar II to Tertry', '自克洛塔尔二世至泰尔特里',
           'From Chlothar II\'s reunion of the realm (613) and the Edict of Paris (614): Dagobert I, then child kings under the mayors Grimoald and Ebroin, until Pepin of Herstal\'s victory at Tertry (687).',
           '自克洛塔尔二世重新统一（613年）及巴黎敕令（614年）起：达戈贝尔特一世，继以宫相格里莫尔德与埃布罗因治下之幼主，至赫斯塔尔的丕平胜于泰尔特里（687年）止。'),
         P(687, 751, 'Pippinid mayors of the palace', '丕平家族宫相',
           'From Tertry (687): Pepin of Herstal and Charles Martel as effective rulers beside the Merovingian kings, the victory near Tours (732) and the interregnum (737–743), until Pepin the Short took the crown (751).',
           '自泰尔特里之役（687年）起：赫斯塔尔的丕平与查理·马特在墨洛温国王之侧为实际统治者，图尔附近之胜（732年）与空位期（737—743年），至矮子丕平称王（751年）止。'),
         P(751, 800, 'Pepin the Short and Charlemagne', '矮子丕平与查理曼',
           'From Pepin\'s coronation (751): the Donation of Pepin, the conquest of Aquitaine (768) and of the Lombard kingdom (774), the Saxon wars and the Avar wars, until Charlemagne\'s imperial coronation (800).',
           '自丕平加冕（751年）起：丕平献土，征服阿基坦（768年）与伦巴第王国（774年），萨克森战争与阿瓦尔战争，至查理曼加冕称帝（800年）止。'),
         P(800, 843, 'Carolingian Empire', '加洛林帝国',
           'From the imperial coronation (800): Charlemagne\'s last years, Louis the Pious\'s Ordinatio imperii (817), the revolts and civil wars of his sons and Fontenoy (841), until the Treaty of Verdun (843).',
           '自加冕称帝（800年）起：查理曼晚年，虔诚者路易之《帝国诏令》（817年），其诸子之叛乱与内战及丰特努瓦之役（841年），至凡尔登条约（843年）止。')], W + ';' + TFR)
rp(FRI, [P(650, 689, 'Aldgisl and Redbad', '阿尔德吉斯尔与拉德博德',
           'From the conventional start of the kingship (c. 650): Aldgisl\'s defiance of Ebroin and Wilfrid\'s mission (678), Redbad\'s accession (680), until the defeat at Dorestad (689).',
           '自王权之惯用起始（约650年）起：阿尔德吉斯尔拒埃布罗因与威尔弗里德传教（678年），拉德博德即位（680年），至多雷斯塔德之败（689年）止。'),
         P(689, 734, 'From Dorestad to the Boarn', '自多雷斯塔德至博恩河',
           'From the loss of Frisia Citerior at Dorestad (689): Willibrord\'s mission at Utrecht, Redbad\'s reconquest and victory near Cologne (716), until Poppo\'s defeat on the Boarn (734).',
           '自多雷斯塔德之役失近弗里西亚（689年）起：威利布罗德于乌得勒支传教，拉德博德收复失地并胜于科隆附近（716年），至波波败于博恩河（734年）止。')])
rp(MFR, [P(843, 855, 'Kingdom of Lothair I', '洛泰尔一世之王国',
           'From the Treaty of Verdun (843): the emperor\'s middle kingdom from Frisia to Italy, Viking raids on Frisia and Saracen raids on Italy, until the Treaty of Prüm (855).',
           '自凡尔登条约（843年）起：皇帝自弗里西亚至意大利之中间王国，维京人侵扰弗里西亚，撒拉森人侵扰意大利，至普吕姆条约（855年）止。')])
rp(LOT, [P(855, 869, 'Kingdom of Lothair II', '洛泰尔二世之王国',
           'From the Treaty of Prüm (855): Lothair II at Aachen, the gain of Lyon and Vienne (863), the divorce dispute with Teutberga, until his death (869).',
           '自普吕姆条约（855年）起：洛泰尔二世治于亚琛，取里昂与维埃纳（863年），与特乌特贝加之离婚之争，至其卒（869年）止。')])
rp(ARL, [P(888, 933, 'Kingdom of Upper Burgundy', '上勃艮第王国',
           'From Rudolph I\'s coronation at Saint-Maurice (888): the Transjurane kingdom around Lake Geneva and Besançon, Rudolph II\'s Italian kingship (922–926), until the union with Lower Burgundy (933).',
           '自鲁道夫一世于圣莫里斯加冕（888年）起：日内瓦湖与贝桑松周边之汝拉山外王国，鲁道夫二世兼意大利王位（922—926年），至与下勃艮第合并（933年）止。'),
         P(933, 1032, 'United Kingdom of Burgundy', '统一之勃艮第王国',
           'From the union with Lower Burgundy (933): Conrad under Otto I\'s protection, the expulsion of the Saracens of Fraxinetum (972–973), Rudolph III and the agreements with the emperors, until his death (1032).',
           '自与下勃艮第合并（933年）起：康拉德受奥托一世保护，逐弗拉克西内图姆之撒拉森人（972—973年），鲁道夫三世与历代皇帝之约，至其卒（1032年）止。')], W + ';' + TBU)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked; enwiki lists with an independent list)
ALL_LEG = [BUR, SOI, FRA, FRI, MFR, LOT, ARL]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in ALL_LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, REG, EFF, RIV = 'monarch', 'regent', 'effective_ruler', 'rival_claimant'
def RUN(pid, rows, src, lst):
    for x in rows:
        rid, en, zh, s, e, ti, ro, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        src_ = kw.pop('src', src)
        R(pid, rid, en, zh, s, e, ti, ro, cert=cert, x_en=xe, x_zh=xz, src=src_, lst=lst, alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C_ = {'sp': 'circa'}
CC_ = {'sp': 'circa', 'ep': 'circa'}
E_ = {'ep': 'circa'}
U_ = {'sp': 'circa', 'ep': 'unknown'}
FL_ = {'sp': 'floruit', 'ep': 'floruit'}

LBUR = ('enwiki "Kingdom of the Burgundians" (list of kings)', '英文维基“勃艮第人王国”（国王列表）')
RUN(BUR, [
    ('R004059', 'Gundahar', '贡达哈尔', 411, 436, KING, MON, 'probable', 'federate king on the Rhine c. 411/413 – 436, killed by Aetius\'s Huns; Tacitus Historical Atlas c. 413–436', '约411/413—436年为莱茵河畔同盟者之王，为埃提乌斯之匈人所杀；塔西佗历史地图集作约413—436年', 'Gunther', '龚特尔', C_),
    ('R004060', 'Gundioc', '贡迪奥克', 443, 470, KING, MON, 'probable', 'c. 443 – c. 470; first named as king with Chilperic in 456; magister militum of Gaul; Tacitus Historical Atlas 443–473', '约443—约470年；456年始与希尔佩里克同见于记载为王；高卢军事长官；塔西佗历史地图集作443—473年', 'Gundowech', '贡多韦克', CC_),
    ('R004061', 'Chilperic I', None, 456, 480, KING, MON, 'probable', 'named as king with his brother Gundioc in 456; senior king from c. 470; dead by 480; magister militum', '456年与其兄贡迪奥克同见于记载为王；约470年起为长王；480年前已卒；军事长官', CC_),
    ('R004065', 'Gundobad', None, 474, 516, KING, MON, 'probable', 'king at Lyon from his return from Italy (c. 474), principal king from c. 480 and sole king from 501, d. 516; author of the Lex Burgundionum', '自意大利返回（约474年）起为里昂之王，约480年起为主王，501年起独王，516年卒；《勃艮第法典》之制定者', C_),
    ('R004064', 'Godegisel', None, 474, 501, KING, MON, 'probable', 'king at Geneva from c. 474; allied with Clovis against Gundobad (500), killed at Vienne (501)', '约474年起为日内瓦之王；与克洛维结盟攻贡多巴德（500年），于维埃纳被杀（501年）', C_),
    ('R004063', 'Chilperic II', None, 474, '', KING, MON, 'disputed', 'c. 474, at Vienne or Valence; existence and fate uncertain (perhaps killed by Gundobad), father of Clotilde in Gregory of Tours', '约474年，治维埃纳或瓦朗斯；其存在与结局不明（或为贡多巴德所杀），图尔的格雷戈里称其为克洛蒂尔德之父', U_),
    ('R004062', 'Godomar I', None, 474, '', KING, MON, 'disputed', 'c. 474, at Valence or Vienne; fate uncertain; Tacitus Historical Atlas places him at Besançon to 486', '约474年，治瓦朗斯或维埃纳；结局不明；塔西佗历史地图集作治贝桑松至486年', 'Gundomar I', '贡多马尔一世', U_),
    ('R004066', 'Sigismund', None, 516, 524, KING, MON, 'probable', 'king at Geneva under his father from c. 501; sole king 516 – 524, captured by the Franks and killed', '约501年起于其父治下为日内瓦之王；516—524年为独王，为法兰克人所俘杀'),
    ('R004067', 'Godomar II', None, 524, 534, KING, MON, 'probable', '524 – 534; victor at Vézeronce (524), defeated near Autun (532); the kingdom partitioned by the Franks (534)', '524—534年；韦泽龙斯之役获胜（524年），欧坦附近战败（532年）；王国为法兰克人瓜分（534年）', 'Gundomar II', '贡多马尔二世')],
    W + ';' + TBU, LBUR)
LSOI = ('enwiki "Kingdom of Soissons"', '英文维基“苏瓦松王国”')
RUN(SOI, [
    ('R004253', 'Aegidius', None, 461, 465, RUL, MON, 'probable', 'magister militum of Gaul; ruled on his own account from his refusal of Libius Severus (461) until his death in autumn 465', '高卢军事长官；自拒认利比乌斯·塞维鲁（461年）起自主统治，至465年秋卒'),
    ('R004254', 'Syagrius', None, 465, 486, RUL, MON, 'probable', 'son of Aegidius, "king of the Romans" in Gregory of Tours; defeated at Soissons (486), handed over by Alaric II and executed (486/487)', '埃吉迪乌斯之子，图尔的格雷戈里称“罗马人之王”；苏瓦松之败（486年），为阿拉里克二世交出并被处死（486/487年）', C_)],
    W, LSOI)
LFRA = ('enwiki "List of Frankish kings"', '英文维基“法兰克国王列表”')
RUN(FRA, [
    ('R004317', 'Clovis I', None, 481, 511, KING, MON, 'probable', 'king of the Salian Franks from c. 481, king of all the Franks by 509; d. 27 November 511', '约481年起为萨利安法兰克国王，509年前为全体法兰克人之王；511年11月27日卒', C_),
    ('R004319', 'Theuderic I', None, 511, 534, KING, MON, 'probable', 'King of Austrasia (Reims), December 511 – 534', '奥斯特拉西亚（兰斯）国王，511年12月—534年'),
    ('R004318', 'Chlodomer', None, 511, 524, KING, MON, 'probable', 'King of Orléans, December 511 – 21 June 524, killed in Burgundy', '奥尔良国王，511年12月—524年6月21日，战死于勃艮第'),
    ('R004320', 'Childebert I', None, 511, 558, KING, MON, 'probable', 'King of Paris, December 511 – 23 December 558; also Orléans from 524', '巴黎国王，511年12月—558年12月23日；524年起兼奥尔良'),
    ('R004321', 'Chlothar I', None, 511, 561, KING, MON, 'probable', 'King of Soissons from December 511, of all the Franks 558 – December 561', '511年12月起为苏瓦松国王，558年—561年12月为全体法兰克人之王'),
    ('R004322', 'Theudebert I', None, 534, 548, KING, MON, 'probable', 'King of Austrasia 534 – 548; first Frankish king to mint gold coins in his own name', '奥斯特拉西亚国王，534—548年；首位以己名铸金币之法兰克国王'),
    ('R004323', 'Theudebald', None, 548, 555, KING, MON, 'probable', 'King of Austrasia 548 – late 555', '奥斯特拉西亚国王，548年—555年末'),
    ('R004324', 'Charibert I', None, 561, 567, KING, MON, 'probable', 'King of Paris, December 561 – December 567', '巴黎国王，561年12月—567年12月'),
    ('R004326', 'Chilperic I', None, 561, 584, KING, MON, 'probable', 'King of Neustria (Soissons), December 561 – September 584, assassinated', '纽斯特里亚（苏瓦松）国王，561年12月—584年9月，遇刺'),
    ('R004327', 'Guntram', None, 561, 592, KING, MON, 'probable', 'King of Orléans and Burgundy, December 561 – 28 March 592', '奥尔良与勃艮第国王，561年12月—592年3月28日'),
    ('R004325', 'Sigebert I', None, 561, 575, KING, MON, 'probable', 'King of Austrasia, December 561 – December 575, assassinated', '奥斯特拉西亚国王，561年12月—575年12月，遇刺'),
    ('R004328', 'Childebert II', None, 575, 595, KING, MON, 'probable', 'King of Austrasia from December 575, also Burgundy from 592; d. November 595 (or 596)', '575年12月起为奥斯特拉西亚国王，592年起兼勃艮第；595年（或596年）11月卒'),
    ('R004329', 'Chlothar II', None, 584, 629, KING, MON, 'probable', 'King of Neustria from September 584, of all the Franks 613 – 629', '584年9月起为纽斯特里亚国王，613—629年为全体法兰克人之王'),
    ('R004330', 'Theudebert II', None, 596, 612, KING, MON, 'probable', 'King of Austrasia 596 – 612, deposed and killed', '奥斯特拉西亚国王，596—612年，被废黜并遇害'),
    ('R004331', 'Theuderic II', None, 596, 613, KING, MON, 'probable', 'King of Burgundy 596 – 613, also Austrasia 612–613', '勃艮第国王，596—613年，612—613年兼奥斯特拉西亚'),
    ('R004332', 'Sigebert II', None, 613, 613, KING, MON, 'probable', 'King of Austrasia and Burgundy for a few months in 613 under Brunhilda; killed by Chlothar II', '613年于布伦希尔德治下为奥斯特拉西亚与勃艮第国王数月；为克洛塔尔二世所杀'),
    ('R004333', 'Dagobert I', None, 623, 639, KING, MON, 'probable', 'King of Austrasia from February/March 623, of Neustria and Burgundy from 629 and of all the Franks to 19 January 639 (one tenure; the 629 row merged)', '623年2/3月起为奥斯特拉西亚国王，629年起兼纽斯特里亚与勃艮第，统治全体法兰克人至639年1月19日（一次在位；629年一行合并）'),
    ('R004334', 'Charibert II', None, 629, 632, KING, MON, 'probable', 'King of Aquitaine at Toulouse, 629 – 632', '图卢兹之阿基坦国王，629—632年'),
    ('R004336', 'Sigebert III', None, 633, 656, KING, MON, 'probable', 'King of Austrasia 633 – 1 February 656, under the mayor Grimoald', '奥斯特拉西亚国王，633年—656年2月1日，宫相格里莫尔德当政'),
    ('R004337', 'Clovis II', None, 639, 657, KING, MON, 'probable', 'King of Neustria and Burgundy, 19 January 639 – October 657', '纽斯特里亚与勃艮第国王，639年1月19日—657年10月'),
    ('R004338', 'Childebert the Adopted', None, 656, 662, KING, MON, 'disputed', 'King of Austrasia 656 – 662 (?), son of the mayor Grimoald; chronology disputed (Tacitus Historical Atlas gives Dagobert II 656–661)', '奥斯特拉西亚国王，656—662年（？），宫相格里莫尔德之子；年代有争议（塔西佗历史地图集作达戈贝尔特二世656—661年）'),
    ('R004339', 'Chlothar III', None, 657, 673, KING, MON, 'probable', 'King of Neustria and Burgundy, October 657 – spring 673', '纽斯特里亚与勃艮第国王，657年10月—673年春'),
    ('R004340', 'Childeric II', None, 662, 675, KING, MON, 'probable', 'King of Austrasia from 662, of all the Franks 673 – October 675, assassinated', '662年起为奥斯特拉西亚国王，673年—675年10月为全体法兰克人之王，遇刺'),
    ('R004341', 'Theuderic III', None, 673, 673, KING, MON, 'probable', 'first reign in Neustria, 673, set aside by Childeric II', '第一次在位于纽斯特里亚，673年，为希尔德里克二世所废'),
    ('R004342', 'Clovis III', None, 675, 676, KING, MON, 'disputed', 'King of Austrasia 675 – 676, installed by the mayor Ebroin; often left out of regnal lists', '奥斯特拉西亚国王，675—676年，宫相埃布罗因所立；常不列入王表'),
    ('R004343', 'Theuderic III', None, 675, 691, KING, MON, 'probable', 'second reign, late 675 – early 691; King of all the Franks from 679; defeated at Tertry (687)', '第二次在位，675年末—691年初；679年起为全体法兰克人之王；泰尔特里之败（687年）'),
    ('R004344', 'Dagobert II', None, 676, 679, KING, MON, 'probable', 'King of Austrasia, May 676 – 23 December 679, assassinated', '奥斯特拉西亚国王，676年5月—679年12月23日，遇刺'),
    ('R004345', 'Clovis IV', None, 691, 695, KING, MON, 'probable', 'King of all the Franks 691 – 695 under Pepin of Herstal', '全体法兰克人之王，691—695年，赫斯塔尔的丕平当政'),
    ('R004346', 'Childebert III', None, 695, 711, KING, MON, 'probable', 'King of all the Franks 695 – 14 April 711 (numbered IV in the enwiki list)', '全体法兰克人之王，695年—711年4月14日（英文维基列表作第四）', 'Childebert IV', '希尔德贝尔特四世'),
    ('R004347', 'Dagobert III', None, 711, 715, KING, MON, 'probable', 'King of all the Franks, 14 April 711 – late 715', '全体法兰克人之王，711年4月14日—715年末'),
    ('R004348', 'Chilperic II', None, 715, 721, KING, MON, 'probable', 'King of Neustria from late 715 under the mayor Ragenfrid, of all the Franks from 719; d. 13 February 721', '715年末起于宫相拉根弗里德治下为纽斯特里亚国王，719年起为全体法兰克人之王；721年2月13日卒'),
    ('R004349', 'Theuderic IV', None, 721, 737, KING, MON, 'probable', 'King of all the Franks, 13 February 721 – March/April 737, under Charles Martel; then interregnum (737–743)', '全体法兰克人之王，721年2月13日—737年3/4月，查理·马特当政；其后空位（737—743年）'),
    ('R004350', 'Childeric III', None, 743, 751, KING, MON, 'probable', 'installed by Carloman and Pepin, February 743 – November 751, deposed', '卡洛曼与丕平所立，743年2月—751年11月，被废黜'),
    ('R004351', 'Pepin the Short', None, 751, 768, KING, MON, 'probable', 'King of the Franks, November 751 – 24 September 768', '法兰克国王，751年11月—768年9月24日'),
    ('R004352', 'Carloman I', None, 768, 771, KING, MON, 'probable', 'king of his share, 24 September 768 – 4 December 771', '其份地之王，768年9月24日—771年12月4日'),
    ('R004353', 'Charlemagne', None, 768, 800, KING, MON, 'probable', 'king from 24 September 768, of all the Franks from 771, King of the Lombards from 774; crowned emperor 25 December 800 (next row)', '768年9月24日起为国王，771年起统治全体法兰克人，774年起兼伦巴第国王；800年12月25日加冕称帝（见下一行）', 'Charles the Great', '查理大帝'),
    (None, 'Charlemagne', '查理曼', 800, 814, EMP, MON, 'probable', 'emperor from his coronation at Rome, 25 December 800 – 28 January 814', '自罗马加冕（800年12月25日）至814年1月28日为皇帝', 'Charles the Great', '查理大帝'),
    ('R004354', 'Louis the Pious', None, 814, 840, EMP, MON, 'probable', 'co-emperor from 11 September 813; emperor 28 January 814 – 20 June 840 (deposed October 833 – March 834)', '813年9月11日起为共治皇帝；814年1月28日—840年6月20日为皇帝（833年10月—834年3月被废）'),
    ('R004355', 'Lothair I', None, 840, 843, EMP, MON, 'probable', 'emperor (co-emperor since 817/818), 20 June 840 – August 843, at war with his brothers (Fontenoy, 841)', '皇帝（817/818年起为共治皇帝），840年6月20日—843年8月，与其弟交战（841年丰特努瓦之役）'),
    ('R004356', 'Louis the German', None, 840, 843, KING, MON, 'probable', 'King of Bavaria under his father from 817/826; held his share against Lothair 840 – August 843', '817/826年起于其父治下为巴伐利亚国王；840年—843年8月据其份地与洛泰尔对抗'),
    ('R004357', 'Charles the Bald', None, 840, 843, KING, MON, 'probable', 'designated heir of the west (838); held his share against Lothair 840 – August 843', '受封为西部之继承人（838年）；840年—843年8月据其份地与洛泰尔对抗'),
    (None, 'Gundoald', '贡多瓦尔德', 584, 585, KING, RIV, 'probable', 'claimed to be a son of Chlothar I; proclaimed king in Aquitaine with Byzantine support (584), killed at Comminges (585)', '自称克洛塔尔一世之子；在拜占庭支持下于阿基坦称王（584年），于科曼热被杀（585年）'),
    (None, 'Chlothar IV', '克洛塔尔四世', 717, 719, KING, MON, 'disputed', 'installed by Charles Martel as King of Austrasia against Chilperic II (717/718 – 719); genealogy uncertain', '查理·马特所立之奥斯特拉西亚国王，与希尔佩里克二世对立（717/718—719年）；世系不明'),
    (None, 'Pepin of Herstal', '赫斯塔尔的丕平', 687, 714, MAYOR, EFF, 'probable', 'Mayor of the Palace of Austrasia, duke and prince of the Franks from Tertry (687) to his death (16 December 714)', '奥斯特拉西亚宫相，自泰尔特里之役（687年）起为法兰克公爵与亲王，至其卒（714年12月16日）'),
    (None, 'Charles Martel', '查理·马特', 718, 741, MAYOR, EFF, 'probable', 'Mayor of the Palace of Austrasia from 715/717; duke and prince of the Franks from 718 to his death (22 October 741); ruled without a king 737–741', '715/717年起为奥斯特拉西亚宫相；718年起为法兰克公爵与亲王，至其卒（741年10月22日）；737—741年无王而治'),
    (None, 'Carloman', '卡洛曼', 741, 747, MAYOR, EFF, 'probable', 'Mayor of the Palace of Austrasia, 741 – 747, then became a monk', '奥斯特拉西亚宫相，741—747年，后出家为修士'),
    (None, 'Pepin the Short', '矮子丕平', 741, 751, MAYOR, EFF, 'probable', 'Mayor of the Palace of Neustria from 741 and of the whole kingdom from 747, until he took the crown (751)', '741年起为纽斯特里亚宫相，747年起为全国宫相，至称王（751年）')],
    W + ';' + TFR, LFRA)
d.delete_ruler('R004335', reason='Dagobert I 629–639: the same continuous tenure as R004333 (623–639; A.2 one row per tenure), merged', source=W + ';' + TFR)
LFRI = ('enwiki "Frisian Kingdom"', '英文维基“弗里西亚王国”')
RUN(FRI, [
    ('R004920', 'Aldgisl', None, '', 680, KING, MON, 'probable', 'reign c. 650 – c. 680 by convention; attested in 678–679 (Wilfrid\'s visit), d. c. 680', '惯例作约650—约680年；见于678—679年（威尔弗里德来访），约680年卒', {'sp': 'unknown', 'ep': 'circa'}),
    ('R004921', 'Redbad', '拉德博德', 680, 719, KING, MON, 'probable', 'c. 680 – 719; called duke in Frankish sources; lost Frisia Citerior at Dorestad (689/690), regained it 714–719', '约680—719年；法兰克史料称公爵；多雷斯塔德之役（689/690年）失近弗里西亚，714—719年收复', 'Radbod', '拉德博德', C_),
    ('R004922', 'Poppo', None, 734, 734, KING, MON, 'probable', 'attested only in 733–734, killed at the Boarn (734); succession after Redbad unknown', '仅见于733—734年，战死于博恩河（734年）；拉德博德之后继承不明', 'Bubo', '布博', FL_)],
    W, LFRI)
RUN(MFR, [('R006181', 'Lothair I', None, 843, 855, EMP, MON, 'probable', 'emperor and King of Middle Francia, c. 10 August 843 – 29 September 855', '皇帝兼中法兰克国王，约843年8月10日—855年9月29日')], W, LFRA)
RUN(LOT, [('R006363', 'Lothair II', None, 855, 869, KING, MON, 'probable', 'King of Lotharingia, 29 September 855 – 8 August 869', '洛塔林吉亚国王，855年9月29日—869年8月8日')], W, LFRA)
LARL = ('enwiki "Kingdom of Burgundy" and "Rudolph I of Burgundy"', '英文维基“勃艮第王国”与“鲁道夫一世 (勃艮第)”')
RUN(ARL, [
    ('R023933', 'Rudolph I', '鲁道夫一世', 888, 912, KING, MON, 'probable', 'crowned King of Upper Burgundy at Saint-Maurice, January 888 – 25 October 912', '于圣莫里斯加冕为上勃艮第国王，888年1月—912年10月25日'),
    ('R007007', 'Rudolph II', '鲁道夫二世', 912, 937, KING, MON, 'probable', '912 – 11 July 937; King of Italy 922–926; received Lower Burgundy (933)', '912年—937年7月11日；922—926年兼意大利国王；获下勃艮第（933年）'),
    ('R007008', 'Conrad', '康拉德', 937, 993, KING, MON, 'probable', '937 – 19 October 993, under Otto I\'s protection in his early years', '937年—993年10月19日，早年受奥托一世保护', 'Conrad the Peaceful', '和平者康拉德'),
    ('R007009', 'Rudolph III', '鲁道夫三世', 993, 1032, KING, MON, 'probable', '19 October 993 – 6 September 1032; the kingdom passed to Conrad II', '993年10月19日—1032年9月6日；王国归康拉德二世', 'Rudolph the Idle', '懒王鲁道夫')],
    W + ';' + TBU, LARL)
assert USED | {'R004335'} == LEG_RIDS, LEG_RIDS - USED

# adds
RUN(CAT, [
    (None, 'Tasciovanus', '塔西奥瓦努斯', -20, 9, KING, MON, 'probable', 'c. 20 BCE – c. 9 CE, known from coins (TASCI RICON) minted at Verlamion and, c. 15–10 BCE, Camulodunum', '约前20—约9年，见于维拉米昂及（约前15—前10年）卡穆洛杜努姆所铸钱币（TASCI RICON）', CC_),
    (None, 'Cunobelinus', '库诺贝林', 9, 40, KING, MON, 'probable', 'c. 9 – c. 40; coins as son of Tasciovanus; "king of the Britons" (Suetonius)', '约9—约40年；钱币自称塔西奥瓦努斯之子；“不列颠人之王”（苏埃托尼乌斯）', 'Cymbeline', '辛白林', CC_),
    (None, 'Togodumnus', '托戈杜姆努斯', 40, 43, KING, MON, 'probable', 'son of Cunobelinus, from c. 40; led the resistance with Caratacus and fell after the battle on the Thames (Dio)', '库诺贝林之子，约40年起；与卡拉塔克斯共同抵抗，泰晤士河之役后阵亡（狄奥）', C_),
    (None, 'Caratacus', '卡拉塔克斯', 40, 43, KING, MON, 'probable', 'son of Cunobelinus, from c. 40 (coins); conquered the Atrebates; led the resistance from 43 and was handed over by Cartimandua (51)', '库诺贝林之子，约40年起（钱币）；征服阿特雷巴特人；43年起领导抵抗，51年为卡蒂曼杜亚交出', C_)],
    W + ';' + BCUN, ('enwiki "Catuvellauni", "Tasciovanus", "Cunobelinus", "Togodumnus"', '英文维基“卡图维劳尼人”“塔西奥瓦努斯”“库诺贝林”“托戈杜姆努斯”'))
RUN(ATR, [
    (None, 'Commius', '科密乌斯', -50, -20, KING, MON, 'probable', 'king in Britain from his flight (c. 51–50 BCE); coins at Calleva c. 30–20 BCE; perhaps two kings of the name', '自出奔（约前51—前50年）起为不列颠之王；约前30—前20年于卡莱瓦铸币；或有同名二王', CC_),
    (None, 'Tincomarus', '廷科马鲁斯', -25, 8, KING, MON, 'probable', 'son of Commius, at Calleva c. 25 BCE – c. 8 CE; expelled, a suppliant to Augustus', '科密乌斯之子，约前25—约8年治卡莱瓦；被逐，求助于奥古斯都', 'Tincommius', '廷科米乌斯', CC_),
    (None, 'Eppillus', '埃皮卢斯', -20, 15, KING, MON, 'probable', 'son of Commius, at Noviomagus from c. 20 BCE, sole king from c. 8 (rex on his coins), to c. 15', '科密乌斯之子，约前20年起治诺维奥马古斯，约8年起为唯一之王（钱文rex），至约15年', CC_),
    (None, 'Verica', '韦里卡', 15, 42, KING, MON, 'probable', 'c. 15 – c. 42, recognised as rex by Rome; expelled by Caratacus and fled to Claudius', '约15—约42年，罗马承认之rex；为卡拉塔克斯所逐，投奔克劳狄', 'Berikos', '贝里科斯', CC_)],
    W + ';' + HFA, ('enwiki "Atrebates", "Commius", "Tincomarus", "Eppillus", "Verica"', '英文维基“阿特雷巴特人”“科密乌斯”“廷科马鲁斯”“埃皮卢斯”“韦里卡”'))
RUN(ARV, [(None, 'Bituitus', '比图伊图斯', -121, -121, KING, MON, 'probable', 'son of Luernius (whose reign is undated); defeated at the Isère and led in Fabius\'s triumph (121 BCE)', '卢埃尔尼乌斯之子（其父在位无确切年代）；伊泽尔河之败，被押于法比乌斯之凯旋式（前121年）', 'Betultus', '贝图尔图斯', FL_)],
    W + ';' + SMB, ('enwiki "Arverni" and "Bituitus"', '英文维基“阿维尔尼人”与“比图伊图斯”'))
RUN(SUE, [
    (None, 'Diviciacus', '迪维奇亚库斯', -80, '', KING, MON, 'disputed', 'king within living memory in 57 BCE (c. 80 BCE); ruled much of Belgica and part of Britain (Caesar 2.4)', '前57年时人所记忆之王（约前80年）；统治比利时高卢大部及不列颠之一部（恺撒2.4）', U_),
    (None, 'Galba', '加尔巴', -57, -57, KING, MON, 'probable', 'king in 57 BCE, commander of the Belgic league; surrendered to Caesar at Noviodunum', '前57年在位，比利其联军统帅；于诺维奥杜努姆向恺撒投降', FL_)],
    W, ('enwiki "Diviciacus (Suessiones)" and "Galba (Suessiones)"', '英文维基“迪维奇亚库斯 (苏埃西翁人)”与“加尔巴 (苏埃西翁人)”'))
RUN(AQU, [
    (None, 'Odo', '奥多', 715, 735, DUKE, MON, 'probable', 'duke by 700 (perhaps from 679 or 688); independent from 715; d. 735 (or as late as 740)', '至迟700年已为公爵（或始于679或688年）；715年起独立；735年卒（或迟至740年）', 'Odo the Great', '大奥多'),
    (None, 'Hunald I', '于纳尔一世', 735, 745, DUKE, MON, 'probable', 'son of Odo, 735 – 745; rebelled against Charles Martel and his sons (736, 742, 745); retired to a monastery', '奥多之子，735—745年；反叛查理·马特及其诸子（736、742、745年）；退隐修道院'),
    (None, 'Waiofar', '韦法尔', 745, 768, DUKE, MON, 'probable', 'son of Hunald, 745 – 2 June 768; fought Pepin the Short in the Aquitanian War, killed', '于纳尔之子，745年—768年6月2日；于阿基坦战争中与矮子丕平交战，被杀', 'Waifer', '瓦费尔')],
    W + ';' + BCM, ('enwiki "Odo the Great", "Hunald I", "Waiofar"', '英文维基“大奥多”“于纳尔一世”“韦法尔”'))
RUN(PRV, [
    (None, 'Charles of Provence', '普罗旺斯的查理', 855, 863, KING, MON, 'probable', 'youngest son of Lothair I, 29 September 855 – 25 January 863', '洛泰尔一世之幼子，855年9月29日—863年1月25日'),
    (None, 'Girart of Vienne', '维埃纳的吉拉尔', 855, 863, REGT, REG, 'probable', 'count of Vienne, regent for the boy king throughout his reign', '维埃纳伯爵，少年国王在位期间始终摄政', 'Gerard of Roussillon', '鲁西永的吉拉尔')],
    W + ';' + TBU, ('enwiki "Kingdom of Burgundy" and "Charles of Provence"', '英文维基“勃艮第王国”与“普罗旺斯的查理”'))
RUN(LBU, [
    (None, 'Boso', '博索', 879, 887, KING, MON, 'probable', 'elected at Mantaille, 15 October 879 – 11 January 887; restricted to Provence and the Viennois after 882', '芒塔耶推举，879年10月15日—887年1月11日；882年后仅保有普罗旺斯与维埃诺瓦'),
    (None, 'Louis the Blind', '瞎子路易', 887, 928, KING, MON, 'probable', 'son of Boso, heir from 887 under his mother\'s guardianship, proclaimed king at Valence (890); emperor in Italy 901–905; blinded 905; d. 5 June 928', '博索之子，887年起于其母监护下继承，890年于瓦朗斯被拥立为王；901—905年于意大利称帝；905年被刺瞎；928年6月5日卒', 'Louis III', '路易三世'),
    (None, 'Hugh of Arles', '阿尔勒的于格', 905, 928, REGT, REG, 'probable', 'count of Arles and duke of Provence, regent for the blind king 905 – 928', '阿尔勒伯爵兼普罗旺斯公爵，905—928年为盲王摄政'),
    (None, 'Hugh of Arles', '阿尔勒的于格', 928, 933, RUL, MON, 'probable', 'ruler of Provence 928 – 933 without the royal title; King of Italy from 926', '928—933年为普罗旺斯之统治者而不称王；926年起为意大利国王')],
    W + ';' + TBU, ('enwiki "Lower Burgundy", "Boso of Provence", "List of rulers of Provence"', '英文维基“下勃艮第”“普罗旺斯的博索”“普罗旺斯统治者列表”'))
LPRO = ('enwiki "List of rulers of Provence"', '英文维基“普罗旺斯统治者列表”')
RUN(PRC, [
    (None, 'William I', '纪尧姆一世', 961, 993, COUNT, MON, 'probable', 'count with his brother Rotbold from c. 961, margrave from 975; expelled the Saracens of Fraxinetum (973); abdicated 993', '约961年起与其弟罗特博尔德共为伯爵，975年起为边区侯爵；逐弗拉克西内图姆之撒拉森人（973年）；993年退位', 'William the Liberator', '解放者纪尧姆', C_),
    (None, 'Rotbold I', '罗特博尔德一世', 961, 1008, COUNT, MON, 'probable', 'count from c. 961, margrave from 993; d. 1008', '约961年起为伯爵，993年起为边区侯爵；1008年卒', C_),
    (None, 'William II', '纪尧姆二世', 993, 1019, COUNT, MON, 'probable', 'son of William I, 993 – 4 March 1019; under his mother\'s regency to 999 and his uncle Rotbold\'s tutelage to 1008', '纪尧姆一世之子，993年—1019年3月4日；999年前其母摄政，1008年前受其叔罗特博尔德监护', 'William the Pious', '虔诚者纪尧姆'),
    (None, 'Rotbold II', '罗特博尔德二世', 1008, 1014, COUNT, MON, 'probable', '1008 – 1014', '1008—1014年'),
    (None, 'William III', '纪尧姆三世', 1014, 1037, COUNT, MON, 'probable', 'son of Rotbold II, 1014 – 1037; his sister Emma carried the margravial claim to Toulouse', '罗特博尔德二世之子，1014—1037年；其妹艾玛将边区侯爵之权利传予图卢兹'),
    (None, 'William IV', '纪尧姆四世', 1019, 1030, COUNT, MON, 'probable', 'son of William II, 1019 – 1030', '纪尧姆二世之子，1019—1030年'),
    (None, 'Fulk Bertrand', '富尔克·贝特朗', 1030, 1051, COUNT, MON, 'probable', 'son of William II, jointly with his brother Geoffrey I, 1030 – 27 April 1051', '纪尧姆二世之子，与其弟若弗鲁瓦一世共治，1030年—1051年4月27日'),
    (None, 'Geoffrey I', '若弗鲁瓦一世', 1030, 1062, COUNT, MON, 'probable', 'son of William II, 1030 – February 1062', '纪尧姆二世之子，1030年—1062年2月'),
    (None, 'William Bertrand', '纪尧姆·贝特朗', 1062, 1094, COUNT, MON, 'probable', 'son of Fulk Bertrand, 1062 – 28 July 1094; his daughter Adelaide held Forcalquier', '富尔克·贝特朗之子，1062年—1094年7月28日；其女阿德莱德领福卡尔基耶'),
    (None, 'Geoffrey II', '若弗鲁瓦二世', 1062, 1067, COUNT, MON, 'probable', 'son of Fulk Bertrand, 1062 – 13 February 1067', '富尔克·贝特朗之子，1062年—1067年2月13日'),
    (None, 'Bertrand II', '贝特朗二世', 1063, 1093, COUNT, MON, 'probable', 'son of Geoffrey I, 1063 – 1093 (William Bertrand II in the enwiki list)', '若弗鲁瓦一世之子，1063—1093年（英文维基列表作纪尧姆·贝特朗二世）'),
    (None, 'Gerberga', '热尔贝加', 1094, 1112, COUNTESS, MON, 'probable', 'daughter of Geoffrey I, 1094 – 1112; abdicated to her daughter Douce', '若弗鲁瓦一世之女，1094—1112年；让位于其女杜塞'),
    (None, 'Douce I', '杜塞一世', 1112, 1127, COUNTESS, MON, 'probable', 'married Ramon Berenguer III of Barcelona (3 February 1112); ruled with him to her death (1127)', '嫁巴塞罗那的拉蒙·贝伦格尔三世（1112年2月3日）；与之共治至其卒（1127年）'),
    (None, 'Raymond Berengar I', '拉蒙·贝伦格尔一世', 1112, 1131, COUNT, MON, 'probable', 'Ramon Berenguer III of Barcelona, count of Provence by marriage, 1112 – 19 July 1131', '巴塞罗那的拉蒙·贝伦格尔三世，因婚姻为普罗旺斯伯爵，1112年—1131年7月19日', 'Ramon Berenguer III of Barcelona', '巴塞罗那的拉蒙·贝伦格尔三世'),
    (None, 'Berenguer Ramon I', '贝伦格尔·拉蒙一世', 1131, 1144, COUNT, MON, 'probable', '1131 – March 1144; the Baussenque wars began (1144)', '1131年—1144年3月；博氏战争始（1144年）'),
    (None, 'Raymond Berengar II', '拉蒙·贝伦格尔二世', 1144, 1166, COUNT, MON, 'probable', 'March 1144 – March 1166, under the regency of Ramon Berenguer IV of Barcelona to 1157; killed at Nice', '1144年3月—1166年3月，1157年前由巴塞罗那的拉蒙·贝伦格尔四世摄政；死于尼斯'),
    (None, 'Douce II', '杜塞二世', 1166, 1167, COUNTESS, MON, 'probable', 'March 1166 – 1167, a child under her mother\'s regency, displaced by Alfonso of Aragon', '1166年3月—1167年，幼年由其母摄政，为阿拉贡的阿方索所取代'),
    (None, 'Alfonso I', '阿方索一世', 1167, 1173, COUNT, MON, 'probable', 'Alfonso II of Aragon, count of Provence 1167 – 1173, then gave it to his brother (keeping the title)', '阿拉贡的阿方索二世，1167—1173年为普罗旺斯伯爵，后让予其弟（保留称号）', 'Alfonso II of Aragon', '阿拉贡的阿方索二世'),
    (None, 'Raymond Berengar III', '拉蒙·贝伦格尔三世', 1173, 1181, COUNT, MON, 'probable', 'born Peter, 1173 – 5 April 1181, assassinated', '原名佩德罗，1173年—1181年4月5日，遇刺'),
    (None, 'Sancho', '桑乔', 1181, 1185, COUNT, MON, 'probable', '5 April 1181 – 1185; allied with Forcalquier, Toulouse and Genoa against Aragon (1184)', '1181年4月5日—1185年；与福卡尔基耶、图卢兹及热那亚结盟对抗阿拉贡（1184年）'),
    (None, 'Alfonso II', '阿方索二世', 1185, 1209, COUNT, MON, 'probable', 'son of Alfonso I, 1185 – 2 February 1209; married Garsenda of Forcalquier (1193)', '阿方索一世之子，1185年—1209年2月2日；娶福卡尔基耶的加尔桑达（1193年）'),
    (None, 'Raymond Berengar IV', '拉蒙·贝伦格尔四世', 1209, 1245, COUNT, MON, 'probable', 'February 1209 – 19 August 1245, under his mother Garsenda\'s regency to 1220; Aix the capital (Raymond Berengar V in Tacitus Historical Atlas)', '1209年2月—1245年8月19日，1220年前由其母加尔桑达摄政；以艾克斯为首府（塔西佗历史地图集作拉蒙·贝伦格尔五世）'),
    (None, 'Beatrice', '贝阿特丽斯', 1245, 1267, COUNTESS, MON, 'probable', '19 August 1245 – 23 September 1267; married Charles of Anjou (31 January 1246)', '1245年8月19日—1267年9月23日；嫁安茹的查理（1246年1月31日）'),
    (None, 'Charles I', '查理一世', 1246, 1285, COUNT, MON, 'probable', 'count by marriage from 1246, King of Sicily (Naples) from 1266; d. 7 January 1285', '1246年起因婚姻为伯爵，1266年起为西西里（那不勒斯）国王；1285年1月7日卒', 'Charles of Anjou', '安茹的查理'),
    (None, 'Charles II', '查理二世', 1285, 1309, COUNT, MON, 'probable', 'King of Naples, 1285 – 1309', '那不勒斯国王，1285—1309年', 'Charles the Lame', '跛子查理'),
    (None, 'Robert', '罗贝尔', 1309, 1343, COUNT, MON, 'probable', 'King of Naples, 1309 – 1343', '那不勒斯国王，1309—1343年', 'Robert the Wise', '智者罗贝尔'),
    (None, 'Joanna I', '乔万娜一世', 1343, 1382, COUNTESS, MON, 'probable', 'Queen of Naples, 1343 – 1382; sold Avignon to the pope (1348)', '那不勒斯女王，1343—1382年；将阿维尼翁售予教宗（1348年）'),
    (None, 'Louis of Taranto', '塔兰托的路易', 1348, 1362, COUNT, MON, 'probable', 'husband of Joanna I, co-ruler 1348 – 1362', '乔万娜一世之夫，1348—1362年共治'),
    (None, 'Louis I', '路易一世', 1382, 1384, COUNT, MON, 'probable', 'Louis I of Anjou, adopted heir of Joanna I, 1382 – 1384; the Union of Aix opposed him', '安茹的路易一世，乔万娜一世之养子继承人，1382—1384年；艾克斯联盟与之对抗', 'Louis I of Anjou', '安茹的路易一世'),
    (None, 'Louis II', '路易二世', 1384, 1417, COUNT, MON, 'probable', '1384 – 1417; lost Nice to Savoy (1388)', '1384—1417年；尼斯失于萨伏依（1388年）'),
    (None, 'Louis III', '路易三世', 1417, 1434, COUNT, MON, 'probable', '1417 – 1434', '1417—1434年'),
    (None, 'René', '勒内', 1434, 1480, COUNT, MON, 'probable', '1434 – 10 July 1480; King of Naples 1435–1442, Duke of Lorraine and Anjou', '1434年—1480年7月10日；1435—1442年为那不勒斯国王，兼洛林与安茹公爵', 'Good King René', '好国王勒内'),
    (None, 'Charles III', '查理三世', 1480, 1481, COUNT, MON, 'probable', 'nephew of René, 1480 – 11 December 1481; bequeathed Provence to Louis XI', '勒内之侄，1480年—1481年12月11日；将普罗旺斯遗赠路易十一', 'Charles of Maine', '曼恩的查理')],
    W + ';' + TPR, LPRO)
LFCB = ('enwiki "List of counts of Burgundy"', '英文维基“勃艮第伯爵列表”')
RUN(FCB, [
    (None, 'Otto-William', '奥托-纪尧姆', 982, 1026, COUNT, MON, 'probable', 'count from his marriage (982) to 21 September 1026; claimant to the duchy of Burgundy (1002–1005)', '自成婚（982年）至1026年9月21日为伯爵；勃艮第公国之争夺者（1002—1005年）'),
    (None, 'Renaud I', '雷诺一世', 1026, 1057, COUNT, MON, 'probable', '21 September 1026 – 3 September 1057', '1026年9月21日—1057年9月3日', 'Reginald I', '雷金纳德一世'),
    (None, 'William I', '纪尧姆一世', 1057, 1087, COUNT, MON, 'probable', '3 September 1057 – 12 November 1087', '1057年9月3日—1087年11月12日', 'William the Great', '伟大的纪尧姆'),
    (None, 'Renaud II', '雷诺二世', 1087, 1097, COUNT, MON, 'probable', '12 November 1087 – 1097, died on crusade', '1087年11月12日—1097年，死于十字军', 'Reginald II', '雷金纳德二世'),
    (None, 'William II', '纪尧姆二世', 1097, 1125, COUNT, MON, 'probable', '1097 – January 1125 (his great-uncle Stephen I held part of the county to 1102)', '1097年—1125年1月（其叔祖斯特凡一世据伯国之一部至1102年）', 'William the German', '日耳曼人纪尧姆'),
    (None, 'William III', '纪尧姆三世', 1125, 1127, COUNT, MON, 'probable', 'January 1125 – 1 March 1127, a child, murdered', '1125年1月—1127年3月1日，幼主，遇害', 'William the Child', '孩童纪尧姆'),
    (None, 'Renaud III', '雷诺三世', 1127, 1148, COUNT, MON, 'probable', 'count in the eastern county from 1102, of the whole from 1127 to 22 January 1148; refused homage to Lothair III', '1102年起领东部伯国，1127年起至1148年1月22日领全境；拒向洛泰尔三世称臣', 'Reginald III', '雷金纳德三世'),
    (None, 'Beatrice I', '贝阿特丽斯一世', 1148, 1156, COUNTESS, MON, 'probable', '22 January 1148 – her marriage to Frederick I (9 June 1156), under the regency of her uncle William of Mâcon; countess to 1184', '1148年1月22日至嫁腓特烈一世（1156年6月9日），由其叔马孔的纪尧姆摄政；女伯爵至1184年')],
    W + ';' + TBU, LFCB)
LDAU = ('enwiki "List of counts of Albon and dauphins of Viennois"', '英文维基“阿尔邦伯爵与维埃诺瓦多菲列表”')
RUN(DAU, [
    (None, 'Guigues I', '吉格一世', 1030, 1070, COUNT, MON, 'probable', 'count in Oisans, Grésivaudan and Briançonnais, lord of Albon, from c. 1030 to 1070', '奥伊桑、格雷西沃当与布里扬松内之伯爵、阿尔邦领主，约1030—1070年', 'Guigues the Old', '老吉格', C_),
    (None, 'Guigues II', '吉格二世', 1070, 1079, COUNT, MON, 'probable', '1070 – 1079', '1070—1079年', 'Guigues the Fat', '胖子吉格'),
    (None, 'Guigues III', '吉格三世', 1079, 1133, COUNT, MON, 'probable', 'first count of Albon, 1079 – 1133', '首位阿尔邦伯爵，1079—1133年'),
    (None, 'Guigues IV', '吉格四世', 1133, 1142, COUNT, MON, 'probable', '1133 – 1142, nicknamed le Dauphin', '1133—1142年，绰号“多菲”'),
    (None, 'Guigues V', '吉格五世', 1142, 1162, DAUPH, MON, 'probable', 'first to bear the title dauphin of Viennois, 1142 – 1162', '首位称维埃诺瓦多菲者，1142—1162年'),
    (None, 'Beatrice', '贝阿特丽斯', 1162, 1228, DAUPHF, MON, 'probable', 'Beatrice of Albon, 1162 – 1228, with her husbands (Albéric Taillefer, Hugh III of Burgundy, Hugh of Coligny)', '阿尔邦的贝阿特丽斯，1162—1228年，与其诸夫（阿尔贝里克·塔耶费尔、勃艮第的于格三世、科利尼的于格）', 'Beatrice of Albon', '阿尔邦的贝阿特丽斯'),
    (None, 'Guigues VI', '吉格六世', 1228, 1237, DAUPH, MON, 'probable', 'son of Hugh III of Burgundy and Beatrice, 1228 – 1237', '勃艮第的于格三世与贝阿特丽斯之子，1228—1237年'),
    (None, 'Guigues VII', '吉格七世', 1237, 1269, DAUPH, MON, 'probable', '1237 – 1269; gained Embrun and Gap', '1237—1269年；取得昂布兰与加普'),
    (None, 'John I', '让一世', 1269, 1282, DAUPH, MON, 'probable', '1269 – 1282, the last of the house of Burgundy', '1269—1282年，勃艮第家族之末代'),
    (None, 'Anne', '安娜', 1282, 1298, DAUPHF, MON, 'probable', 'sister of John I, 1282 – 1298, with her husband Humbert of La Tour du Pin', '让一世之姊，1282—1298年，与其夫拉图尔迪潘的安贝尔共治', 'Anne of Viennois', '维埃诺瓦的安娜'),
    (None, 'Humbert I', '安贝尔一世', 1282, 1307, DAUPH, MON, 'probable', 'baron of La Tour du Pin, dauphin by marriage 1282 – 1307', '拉图尔迪潘男爵，因婚姻为多菲，1282—1307年'),
    (None, 'John II', '让二世', 1307, 1318, DAUPH, MON, 'probable', '1307 – 1318', '1307—1318年'),
    (None, 'Guigues VIII', '吉格八世', 1318, 1333, DAUPH, MON, 'probable', '1318 – 1333, killed at the siege of La Perrière in the war with Savoy', '1318—1333年，于对萨伏依战争中拉佩里埃尔之围阵亡'),
    (None, 'Humbert II', '安贝尔二世', 1333, 1349, DAUPH, MON, 'probable', '1333 – 16 July 1349, sold the Dauphiné to the house of Valois', '1333年—1349年7月16日，将多菲内售予瓦卢瓦家族')],
    W + ';' + BDAU, LDAU)
LFOR = ('enwiki "County of Forcalquier" and "List of rulers of Provence"', '英文维基“福卡尔基耶伯国”与“普罗旺斯统治者列表”')
RUN(FOR, [
    (None, 'William III', '纪尧姆三世', 1129, 1129, COUNT, MON, 'probable', 'son of Ermengol IV of Urgell and Adelaide of Forcalquier; d. 7 October 1129', '乌赫尔的埃尔门戈尔四世与福卡尔基耶的阿德莱德之子；1129年10月7日卒'),
    (None, 'Guigues', '吉格', 1129, 1149, COUNT, MON, 'probable', 'son of William III, 7 October 1129 – 1149', '纪尧姆三世之子，1129年10月7日—1149年'),
    (None, 'Bertrand I', '贝特朗一世', 1149, 1151, COUNT, MON, 'probable', 'son of William III, 1149 – 1151 (co-count with Guigues from 1129 in the county article)', '纪尧姆三世之子，1149—1151年（伯国条目作1129年起与吉格共治）'),
    (None, 'Bertrand II', '贝特朗二世', 1151, 1207, COUNT, MON, 'probable', 'son of Bertrand I, 1151 – 13 May 1207, jointly with his brother William IV', '贝特朗一世之子，1151年—1207年5月13日，与其弟纪尧姆四世共治'),
    (None, 'William IV', '纪尧姆四世', 1151, 1209, COUNT, MON, 'probable', 'son of Bertrand I, co-count from c. 1151, sole count 1207 – 7 October 1209; made the Treaty of Aix (1193)', '贝特朗一世之子，约1151年起共治，1207年至1209年10月7日为唯一之伯爵；订立艾克斯条约（1193年）')],
    W, LFOR)

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
ALL = ALL_LEG + ADDS
for pid in ALL_LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else (int(sps[-1]['end']) if sps[-1]['end'] else 9999)
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    parts = []
    for x in sps:
        a_, b_ = max(lo, int(x['start'])), min(hi, int(x['end']) if x['end'] else 9999)
        if a_ < b_ or (a_ == b_ and lo == hi):
            parts.append((a_, b_))
    best = max(parts, key=lambda q: q[1] - q[0])
    for a_, b_ in parts:
        d.add_attribute(pid, attr, val, role, start=a_, end='' if b_ == 9999 else b_, is_primary=primary if (a_, b_) == best else F, source=src, **kw)
CATH, ARIAN, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'rel.arianism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
GMON, GDUAL, GFEU = 'gov.mon', 'gov.mon.dual', 'gov.mon.feudal'
LAT = 'lang.latin'
# First Kingdom of Burgundy
A(BUR, GT, GMON, '', N_, N_, T, 'Kings of the Gibichung line, sharing the kingdom among brothers; Roman magistri militum to 474', '吉比宗家族诸王，兄弟分治；474年前兼罗马军事长官')
A(BUR, REL, ARIAN, OFF, N_, 516, T, 'Arian kings over a Catholic Gallo-Roman population (Gundobad held disputations with Avitus of Vienne)', '阿利乌斯派国王统治天主教高卢-罗马居民（贡多巴德与维埃纳的阿维图斯辩论）')
A(BUR, REL, CATH, OFF, 516, N_, F, 'Sigismund, a Catholic convert, king from 516; the abbey of Saint-Maurice d\'Agaune (515)', '西吉斯蒙德改宗天主教，516年起为王；阿高纳圣莫里斯修道院（515年）')
A(BUR, LANG, LAT, OFF, N_, N_, T, 'Latin, the language of the Lex Burgundionum and the Lex Romana Burgundionum', '拉丁语，《勃艮第法典》与《勃艮第罗马法》之语言')
A(BUR, ETH, 'eth.burgundian', 'ruling', N_, N_, T, 'Burgundian kings and warriors over a Gallo-Roman majority', '勃艮第国王与武士统治高卢-罗马多数居民')
A(BUR, CAP, 'place.borbetomagus', 'seat', N_, 436, F, 'Worms, by tradition the seat of Gundahar', '沃尔姆斯，相传为贡达哈尔之驻地', cert='disputed')
A(BUR, CAP, 'place.geneva', 'seat', 443, 470, F, 'Geneva, the first seat in Sapaudia', '日内瓦，萨保迪亚之首个驻地')
A(BUR, CAP, 'place.lugdunum', 'seat', 470, N_, T, 'Lyon, the royal seat from the 460s–470s (Gundobad); Geneva and Vienne were seats of the brother kings', '里昂，460—470年代起为王都（贡多巴德）；日内瓦与维埃纳为诸弟之驻地')
# Kingdom of Soissons
A(SOI, GT, GMON, '', N_, N_, T, 'A Roman general and his son ruling as kings in all but name ("king of the Romans")', '罗马将领及其子名虽非王而实为君（“罗马人之王”）', cert='disputed')
A(SOI, REL, CATH, OFF, N_, N_, T, 'Catholic Gallo-Roman population and bishops (Remigius of Reims)', '天主教高卢-罗马居民与主教（兰斯的雷米）')
A(SOI, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(SOI, ETH, 'eth.gallo_roman', 'ruling', N_, N_, T, 'Gallo-Roman rulers and population', '高卢-罗马统治者与居民')
A(SOI, CAP, 'place.noviodunum', 'seat', N_, N_, T, 'Soissons (Augusta Suessionum)', '苏瓦松（奥古斯塔苏埃西奥努姆）')
# Francia
A(FRA, GT, GMON, '', N_, 687, T, 'Merovingian kingship shared among the king\'s sons (Austrasia, Neustria, Burgundy)', '墨洛温王权由国王诸子分享（奥斯特拉西亚、纽斯特里亚、勃艮第）')
A(FRA, GT, GDUAL, '', 687, 751, F, 'Pippinid mayors of the palace ruling beside Merovingian kings (and without one, 737–743)', '丕平家族宫相在墨洛温国王之侧执政（737—743年无王）')
A(FRA, GT, GMON, '', 751, N_, F, 'Carolingian kingship and from 800 the empire, governed through counts, missi dominici and capitularies', '加洛林王权及800年起之帝国，经由伯爵、钦差与法令治理')
A(FRA, REL, 'rel.germanic_paganism', OFF, N_, 496, F, 'Frankish paganism before Clovis\'s baptism (496–508; Gregory of Tours dates it c. 496)', '克洛维受洗前之法兰克多神教（496—508年；图尔的格雷戈里作约496年）', cert='disputed')
A(FRA, REL, CATH, OFF, 496, N_, T, 'Catholic from Clovis\'s baptism at Reims', '自克洛维于兰斯受洗起为天主教')
A(FRA, LANG, LAT, OFF, N_, N_, T, 'Latin, the language of law and administration (Lex Salica, capitularies)', '拉丁语，法律与行政之语言（《萨利克法典》、法令集）')
A(FRA, LANG, 'lang.frankish', 'minor', N_, N_, F, 'Frankish, spoken by the ruling people in the north-east', '法兰克语，东北部统治民族所操', cert='disputed')
A(FRA, ETH, 'eth.frank', 'ruling', N_, N_, T, 'Frankish kings and nobility over Gallo-Romans, Alamanni, Burgundians, Saxons and others', '法兰克国王与贵族统治高卢-罗马人、阿勒曼尼人、勃艮第人、萨克森人等')
A(FRA, CAP, 'place.tournai', 'seat', N_, 486, F, 'Tournai, the seat of Childeric and the young Clovis', '图尔奈，希尔德里克与少年克洛维之驻地')
A(FRA, CAP, 'place.noviodunum', 'seat', 486, 508, F, 'Soissons after the victory of 486', '486年胜后之苏瓦松')
A(FRA, CAP, 'place.paris', 'seat', 508, 768, T, 'Paris, Clovis\'s seat from 508, with Soissons, Reims, Metz and Orléans as seats of the partition kings', '巴黎，508年起为克洛维之驻地，苏瓦松、兰斯、梅斯与奥尔良为诸分国国王之驻地')
A(FRA, CAP, 'place.aachen', 'seat', 768, N_, F, 'Aachen, Charlemagne\'s palace (residence from the 790s)', '亚琛，查理曼之宫殿（790年代起常居）')
# Frisian Kingdom
A(FRI, GT, GMON, '', N_, N_, T, 'Kings (dukes in Frankish sources) over a society of nobles, freemen and laten without a feudal system', '国王（法兰克史料称公爵）统治贵族、自由民与半自由民之社会，无封建制度')
A(FRI, REL, 'rel.germanic_paganism', OFF, N_, N_, T, 'Pagan kings who resisted the missions of Wilfrid, Willibrord and Boniface', '抵制威尔弗里德、威利布罗德与卜尼法斯传教之多神教国王')
A(FRI, LANG, 'lang.old_frisian', 'predominant', N_, N_, T, 'Frisian (pre-literary)', '弗里斯兰语（文字产生之前）')
A(FRI, ETH, 'eth.frisii', 'ruling', N_, N_, T, 'Frisians', '弗里斯兰人')
A(FRI, CAP, 'place.traiectum', 'seat', N_, 689, T, 'Utrecht and Dorestad, the centres of the kingship until Pepin took them (689/690)', '乌得勒支与多雷斯塔德，丕平攻取（689/690年）前之王权中心')
# Middle Francia and Lotharingia
for pid, cap_note in [(MFR, ('Aachen, with Pavia and Rome in Italy', '亚琛，意大利有帕维亚与罗马')), (LOT, ('Aachen', '亚琛'))]:
    A(pid, GT, GMON, '', N_, N_, T, 'Carolingian kingship (Lothair I also emperor)' if pid == MFR else 'Carolingian kingship', '加洛林王权（洛泰尔一世兼皇帝）' if pid == MFR else '加洛林王权')
    A(pid, REL, CATH, OFF, N_, N_, T, 'Catholic', '天主教')
    A(pid, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
    A(pid, ETH, 'eth.frank', 'ruling', N_, N_, T, 'Carolingian Franks over Frisians, Franks, Burgundians, Provençals and Italians' if pid == MFR else 'Carolingian Franks over a Frankish and Frisian population', '加洛林法兰克人统治弗里斯兰人、法兰克人、勃艮第人、普罗旺斯人与意大利人' if pid == MFR else '加洛林法兰克人统治法兰克与弗里斯兰居民')
    A(pid, CAP, 'place.aachen', 'seat', N_, N_, T, *cap_note)
# Kingdom of Arles
A(ARL, GT, GMON, '', N_, N_, T, 'Welf kings elected at Saint-Maurice (888) and succeeding by heredity; weak royal power beyond the Lake Geneva region', '于圣莫里斯推举（888年）、此后世袭之韦尔夫诸王；日内瓦湖地区以外王权薄弱')
A(ARL, REL, CATH, OFF, N_, N_, T, 'Catholic; the abbeys of Saint-Maurice and Cluny\'s patrons', '天主教；圣莫里斯修道院与克吕尼之赞助者')
A(ARL, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(ARL, ETH, 'eth.frank', 'ruling', N_, N_, T, 'Welf (Frankish) kings over Burgundian and Provençal Romance speakers', '韦尔夫（法兰克）诸王统治勃艮第与普罗旺斯之罗曼语居民')
A(ARL, CAP, 'place.geneva', 'seat', N_, 933, F, 'The kings itinerant around Lake Geneva (Saint-Maurice, Lausanne, Geneva, Payerne)', '国王巡行于日内瓦湖周边（圣莫里斯、洛桑、日内瓦、帕耶讷）', cert='disputed')
A(ARL, CAP, 'place.arles', 'seat', 933, N_, T, 'Arles, the chief city of the united kingdom, which gave it its later name', '阿尔勒，统一王国之首要城市，王国后来以之为名')
# adds
A(CAT, GT, GMON, '', N_, N_, T, 'Kings with co-rulers or sub-kings named on coins (Tasciovanus\'s DIAS, SEGO, ANDOCO)', '国王与钱币所载之共治者或附属王（塔西奥瓦努斯钱币之DIAS、SEGO、ANDOCO）')
A(CAT, REL, 'rel.celtic_polytheism', OFF, N_, N_, T, 'Celtic religion; the "Druid of Colchester" burial', '凯尔特宗教；“科尔切斯特德鲁伊”墓葬')
A(CAT, LANG, 'lang.common_brittonic', 'predominant', N_, N_, T, 'Brittonic; Latin legends on the coins', '布立吞语；钱币用拉丁文铭文')
A(CAT, ETH, 'eth.celtic_briton', 'ruling', N_, N_, T, 'Britons of the Catuvellauni and the conquered Trinovantes', '卡图维劳尼人及被征服之特里诺文特人等布立吞人')
A(CAT, CAP, 'place.verlamion', 'seat', N_, 9, F, 'Verlamion (St Albans)', '维拉米昂（圣奥尔本斯）')
A(CAT, CAP, 'place.camulodunum', 'seat', 9, N_, T, 'Camulodunum (Colchester), Cunobelinus\'s seat and mint', '卡穆洛杜努姆（科尔切斯特），库诺贝林之驻地与铸币所')
A(ATR, GT, GMON, '', N_, N_, T, 'Kings of Commius\'s line, at times two at once (Calleva and Noviomagus)', '科密乌斯一系之王，时有二王并立（卡莱瓦与诺维奥马古斯）')
A(ATR, REL, 'rel.celtic_polytheism', OFF, N_, N_, T, 'Celtic religion (the Hayling Island temple)', '凯尔特宗教（海灵岛神庙）')
A(ATR, LANG, 'lang.common_brittonic', 'predominant', N_, N_, T, 'Brittonic; Latin legends on the coins', '布立吞语；钱币用拉丁文铭文')
A(ATR, ETH, 'eth.celtic_briton', 'ruling', N_, N_, T, 'Belgic Atrebates and other Britons', '比利其阿特雷巴特人及其他布立吞人')
A(ATR, CAP, 'place.calleva', 'seat', N_, 8, T, 'Calleva Atrebatum (Silchester)', '卡莱瓦（锡尔切斯特）')
A(ATR, CAP, 'place.noviomagus_reginorum', 'seat', 8, N_, F, 'Noviomagus (Chichester), the southern seat', '诺维奥马古斯（奇切斯特），南方驻地')
A(ARV, GT, GMON, '', N_, N_, T, 'Kings at the head of a confederation of client peoples', '统领附属诸族联盟之国王')
A(ARV, REL, 'rel.celtic_polytheism', OFF, N_, N_, T, 'Celtic religion', '凯尔特宗教')
A(ARV, LANG, 'lang.gaulish', 'predominant', N_, N_, T, 'Gaulish', '高卢语')
A(ARV, ETH, 'eth.gaul', 'ruling', N_, N_, T, 'Arverni with the Vellavii, Gabali and Cadurci as clients', '阿维尔尼人，附属有韦拉维人、加巴利人与卡杜尔奇人')
A(ARV, CAP, 'place.gergovia', 'seat', N_, N_, T, 'The Clermont basin (Corent, later Gergovia)', '克莱蒙盆地（科朗，后为日尔戈维亚）', cert='disputed')
A(SUE, GT, GMON, '', N_, N_, T, 'Kings; laws and magistrates shared with the Remi', '国王；与雷米人共法律与长官')
A(SUE, REL, 'rel.celtic_polytheism', OFF, N_, N_, T, 'Celtic religion', '凯尔特宗教')
A(SUE, LANG, 'lang.gaulish', 'predominant', N_, N_, T, 'Gaulish', '高卢语')
A(SUE, ETH, 'eth.gaul', 'ruling', N_, N_, T, 'Belgic Suessiones', '比利其苏埃西翁人')
A(SUE, CAP, 'place.noviodunum', 'seat', N_, N_, T, 'Noviodunum, near Soissons', '诺维奥杜努姆，近苏瓦松')
A(AQU, GT, GMON, '', N_, N_, T, 'Hereditary dukes styled princeps, over counts of Bourges, Poitiers and the Auvergne and the Basques of Vasconia', '世袭公爵，称“元首”，统辖布尔日、普瓦捷与奥弗涅诸伯爵及瓦斯科尼亚之巴斯克人')
A(AQU, REL, CATH, OFF, N_, N_, T, 'Catholic (Pope Gregory II\'s gifts to Odo after Toulouse, 721)', '天主教（721年图卢兹之役后教宗格列高利二世赠礼予奥多）')
A(AQU, LANG, LAT, OFF, N_, N_, T, 'Latin (the Aquitanians lived under Roman law, the Breviary of Alaric)', '拉丁语（阿基坦人依罗马法《阿拉里克法摘要》生活）')
A(AQU, ETH, 'eth.gallo_roman', 'ruling', N_, N_, T, 'Aquitanian "Romans" with Basques (Vascones) in the south', '阿基坦之“罗马人”，南部有巴斯克人')
A(AQU, CAP, 'place.toulouse', 'seat', N_, N_, T, 'Toulouse', '图卢兹')
A(PRV, GT, GMON, '', N_, N_, T, 'Carolingian kingship exercised by a regent for the boy king', '摄政代少年国王行使之加洛林王权')
A(PRV, REL, CATH, OFF, N_, N_, T, 'Catholic', '天主教')
A(PRV, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(PRV, ETH, 'eth.frank', 'ruling', N_, N_, T, 'Carolingian king over a Romance population', '加洛林国王统治罗曼语居民')
A(PRV, CAP, 'place.vienne', 'seat', N_, N_, T, 'Vienne, Girart\'s city', '维埃纳，吉拉尔之城')
A(LBU, GT, GMON, '', N_, N_, T, 'Kings elected by the bishops and nobles (Mantaille 879, Valence 890), then the regent Hugh', '由主教与贵族推举之国王（879年芒塔耶、890年瓦朗斯），继以摄政于格')
A(LBU, REL, CATH, OFF, N_, N_, T, 'Catholic; the bishops of Vienne, Lyon and Arles electors of the kings', '天主教；维埃纳、里昂与阿尔勒主教为国王之推举者')
A(LBU, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(LBU, ETH, 'eth.frank', 'ruling', N_, N_, T, 'Bosonid (Frankish) kings over a Romance population', '博索家族（法兰克）诸王统治罗曼语居民')
A(LBU, CAP, 'place.vienne', 'seat', N_, 905, T, 'Vienne, Boso\'s and Louis\'s chief city', '维埃纳，博索与路易之主要城市')
A(LBU, CAP, 'place.arles', 'seat', 905, N_, F, 'Arles, Hugh\'s seat', '阿尔勒，于格之驻地')
A(PRC, GT, GFEU, '', N_, N_, T, 'Counts over a lordly society (the Baux, the viscounts of Marseille), with consular towns from the 12th century and the Angevin seneschals from 1246', '伯爵统治领主社会（博家族、马赛子爵），12世纪起有执政官城镇，1246年起有安茹之总管')
A(PRC, REL, CATH, OFF, N_, N_, T, 'Catholic; Saint-Victor of Marseille; the papacy at Avignon (1309–1377)', '天主教；马赛圣维克多修道院；教廷居阿维尼翁（1309—1377年）')
A(PRC, LANG, LAT, OFF, N_, 1150, T, 'Latin', '拉丁语')
A(PRC, LANG, 'lang.old_occitan', OFF, 1150, N_, F, 'Occitan in charters and the troubadours\' lyric from the 12th century, with Latin', '12世纪起奥克语见于文书与行吟诗人之抒情诗，与拉丁语并用')
A(PRC, ETH, 'eth.occitan', 'ruling', N_, N_, T, 'Provençals; Catalan counts 1112–1245 and French Angevins from 1246', '普罗旺斯人；1112—1245年为加泰罗尼亚伯爵，1246年起为法兰西安茹家族')
A(PRC, CAP, 'place.arles', 'seat', N_, 1186, F, 'Arles (and Avignon) under the first counts', '早期诸伯爵治于阿尔勒（及阿维尼翁）')
A(PRC, CAP, 'place.aix_en_provence', 'seat', 1186, N_, T, 'Aix-en-Provence, the counts\' capital from Alfonso II', '普罗旺斯地区艾克斯，自阿方索二世起为伯爵首府')
A(FCB, GT, GFEU, '', N_, N_, T, 'Counts over great vassal families (the Chalon), within the Kingdom of Burgundy and the Empire', '伯爵统辖大封臣家族（沙隆家族），属勃艮第王国与帝国')
A(FCB, REL, CATH, OFF, N_, N_, T, 'Catholic; the archbishopric of Besançon', '天主教；贝桑松大主教区')
A(FCB, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(FCB, ETH, 'eth.arpitan', 'ruling', N_, N_, T, 'Romance-speaking population of the later Franche-Comté', '后来弗朗什-孔泰之罗曼语居民')
A(FCB, CAP, 'place.dole', 'seat', N_, N_, T, 'Dole (Besançon was the archbishop\'s city)', '多勒（贝桑松为大主教之城）', cert='disputed')
A(DAU, GT, GFEU, '', N_, N_, T, 'Counts of Albon and dauphins over Alpine counties, with a Delphinal council and chambre des comptes from the 14th century', '阿尔邦伯爵与多菲统辖阿尔卑斯诸伯领，14世纪起设多菲御前会议与审计院')
A(DAU, REL, CATH, OFF, N_, N_, T, 'Catholic; the Grande Chartreuse (1084)', '天主教；大沙特勒斯修道院（1084年）')
A(DAU, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语')
A(DAU, ETH, 'eth.arpitan', 'ruling', N_, N_, T, 'Franco-Provençal speakers in the north, Occitan in the south', '北部操法兰克-普罗旺斯语，南部操奥克语')
A(DAU, CAP, 'place.grenoble', 'seat', N_, N_, T, 'Grenoble', '格勒诺布尔')
A(FOR, GT, GFEU, '', N_, N_, T, 'Joint counts of the Urgell branch', '乌赫尔支系之共治伯爵')
A(FOR, REL, CATH, OFF, N_, N_, T, 'Catholic', '天主教')
A(FOR, LANG, LAT, OFF, N_, N_, T, 'Latin, with Occitan in the troubadour courts', '拉丁语，行吟诗人宫廷用奥克语')
A(FOR, ETH, 'eth.occitan', 'ruling', N_, N_, T, 'Provençals', '普罗旺斯人')
A(FOR, CAP, 'place.forcalquier', 'seat', N_, N_, T, 'Forcalquier', '福卡尔基耶')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in ALL_LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, aen + ' ' + pen, azh + pzh)
GA = lambda name, yrs, a: (f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。')
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh='', psrc=W):
    e_, z_ = GA(name, yrs, a)
    return MS(a, ay, 'gis', CLIO, 'probable', e_ + (' ' + aen if aen else ''), z_ + azh, p, py, pm, psrc, pc, pen, pzh)
def E(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return MS(a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh)
EST = lambda yr, v, b_en, b_zh: (f'Population: estimate for {yr}, about {v} million ({b_en}).', f'人口：{yr}年估计，约{v}百万（{b_zh}）。')
AE_ = lambda yr, v, b_en, b_zh: (float(v), yr, f'Area: estimate for {yr}, about {v} thousand km² ({b_en}).', f'面积：{yr}年估计，约{v}千平方公里（{b_zh}）。')
RO = ('rough order of magnitude', '粗略量级')
MEAS = {
    BUR: [G(6.9, 420, 'Burgundian Kingdom', '414–438', 0.1, 420, 'estimate', 'disputed', *EST(420, '0.1', 'a federate people on the Rhine; ' + RO[0], '莱茵河畔之同盟者民族；' + RO[1]), aen='The polygon is a small area around Worms.', azh='该多边形仅为沃尔姆斯一带。'),
          G(119.6, 465, 'Burgundian Kingdom', '462–468', 0.5, 465, 'estimate', 'disputed', *EST(465, '0.5', RO[0], RO[1])),
          G(120.3, 515, 'Burgundian Kingdom', '510–522', 0.6, 515, 'estimate', 'disputed', *EST(515, '0.6', RO[0], RO[1]))],
    SOI: [G(159.0, 478, 'Kingdom of Soissons', '476–479', 1.0, 478, 'estimate', 'disputed', *EST(478, '1.0', 'the maximalist extent; ' + RO[0], '最大化之疆域；' + RO[1]), aen='Many historians think the realm far smaller.', azh='许多史家认为其疆域远小于此。')],
    FRA: [G(277.8, 505, 'Salian Franks', '500–509', 2.5, 505, 'estimate', 'disputed', *EST(505, '2.5', RO[0], RO[1])),
          G(733.0, 543, 'Kingdom of the Franks', '540–545', 6.0, 543, 'estimate', 'disputed', *EST(543, '6', RO[0], RO[1])),
          G(721.3, 635, 'Kingdom of the Franks', '634–637', 6.5, 635, 'estimate', 'disputed', *EST(635, '6.5', RO[0], RO[1])),
          G(760.6, 745, 'Kingdom of the Franks', '741–749', 7.0, 745, 'estimate', 'disputed', *EST(745, '7', RO[0], RO[1])),
          G(1217.7, 796, 'Kingdom of the Franks', '793–799', 9.0, 796, 'estimate', 'disputed', *EST(796, '9', RO[0], RO[1])),
          G(1317.4, 810, 'Kingdom of the Franks', '806–813', 12.0, 810, 'estimate', 'disputed', *EST(810, '12', 'the empire with Italy; ' + RO[0], '含意大利之帝国；' + RO[1]))],
    FRI: [G(57.1, 670, 'Frisia Kingdom', '666–673', 0.15, 670, 'estimate', 'disputed', *EST(670, '0.15', RO[0], RO[1]), aen='Cliopatria\'s "Magna Frisia" (21.8) draws a smaller core.', azh='Cliopatria之“Magna Frisia”（21.8）所绘核心较小。'),
          E(*AE_(700, '34', 'Frisia beyond the Rhine after the loss of Frisia Citerior; Cliopatria keeps 57.2 to 717', '失近弗里西亚后之莱茵河以北弗里西亚；Cliopatria至717年仍作57.2'), 0.1, 700, *EST(700, '0.1', RO[0], RO[1]))],
    MFR: [G(384.7, 850, 'Middle Franks', '850–859', 5.0, 850, 'estimate', 'disputed', *EST(850, '5', 'with Italy; ' + RO[0], '含意大利；' + RO[1]))],
    LOT: [E(*AE_(860, '160', 'Lothair II\'s kingdom from Frisia to the Jura; no separate Cliopatria polygon', '洛泰尔二世自弗里西亚至汝拉山之王国；Cliopatria无单独多边形'), 2.5, 860, *EST(860, '2.5', RO[0], RO[1]))],
    ARL: [G(41.5, 905, 'Upper Burgundy', '900–910', 0.4, 905, 'estimate', 'disputed', *EST(905, '0.4', RO[0], RO[1])),
          G(117.0, 975, 'Kingdom of Arles', '961–989', 1.5, 975, 'estimate', 'disputed', *EST(975, '1.5', RO[0], RO[1]))],
    CAT: [E(*AE_(-1, '10.8', 'Hertfordshire and the neighbouring districts north of the Thames; no Cliopatria polygon', '赫特福德郡及泰晤士河以北邻近地区；Cliopatria无图'), 0.11, -1, *EST(-1, '0.11', RO[0], RO[1])),
          E(*AE_(35, '23.5', 'with the Trinovantes and the lands of the Atrebates, under the hegemony of Cunobelinus', '含特里诺文特人与阿特雷巴特人之地，库诺贝林称霸时'), 0.25, 35, *EST(35, '0.25', RO[0], RO[1]))],
    ATR: [E(*AE_(-10, '9.5', 'Berkshire, Hampshire and Sussex around Calleva and Noviomagus; no Cliopatria polygon', '卡莱瓦与诺维奥马古斯周边之伯克郡、汉普郡与苏塞克斯；Cliopatria无图'), 0.07, -10, *EST(-10, '0.07', RO[0], RO[1])),
          E(*AE_(30, '5.5', 'Sussex and east Hampshire after the loss of Calleva', '失卡莱瓦后之苏塞克斯与汉普郡东部'), 0.05, 30, *EST(30, '0.05', RO[0], RO[1]))],
    ARV: [E(*AE_(-125, '31', 'the Auvergne (about 26) with the nearest clients; the hegemony reached far wider; no Cliopatria polygon', '奥弗涅（约26）连同最近之附属；霸权所及更广；Cliopatria无图'), 0.4, -125, *EST(-125, '0.4', RO[0], RO[1]))],
    SUE: [E(*AE_(-60, '9.2', 'the Soissonnais between the Oise and the Marne; no Cliopatria polygon', '瓦兹河与马恩河间之苏瓦松地区；Cliopatria无图'), 0.25, -57, *EST(-57, '0.25', 'Caesar\'s 50,000 fighting men; ' + RO[0], '恺撒所记五万战士；' + RO[1]))],
    AQU: [G(204.5, 720, 'Aquitaine', '718–723', 2.0, 720, 'estimate', 'disputed', *EST(720, '2', RO[0], RO[1])),
          G(205.0, 752, 'Aquitaine', '750–754', 1.8, 752, 'estimate', 'disputed', *EST(752, '1.8', 'war losses; ' + RO[0], '战争损失；' + RO[1]))],
    PRV: [G(209.0, 860, 'Lower Burgundy', '860–865', 1.4, 860, 'estimate', 'disputed', *EST(860, '1.4', RO[0], RO[1]))],
    LBU: [G(71.2, 890, 'Lower Burgundy', '888–895', 0.8, 890, 'estimate', 'disputed', *EST(890, '0.8', RO[0], RO[1])),
          G(71.4, 915, 'Lower Burgundy', '911–921', 0.9, 915, 'estimate', 'disputed', *EST(915, '0.9', RO[0], RO[1]), aen='Cliopatria\'s "Kingdom of Lower Burgundy" layer (243.5) also includes the Lyonnais and Viennois.', azh='Cliopatria之“Kingdom of Lower Burgundy”图层（243.5）另含里昂地区与维埃诺瓦。')],
    PRC: [E(*AE_(975, '23.8', 'Provence between the Rhône, the Alps and the sea; no Cliopatria polygon before 1034', '罗讷河、阿尔卑斯山与海之间之普罗旺斯；1034年前Cliopatria无图'), 0.3, 975, *EST(975, '0.3', RO[0], RO[1])),
          G(18.2, 1100, 'Kingdom of Arles', '1056–1146', 0.35, 1100, 'estimate', 'disputed', *EST(1100, '0.35', RO[0], RO[1]), aen='Cliopatria\'s "Kingdom of Arles" after 1034 draws Provence.', azh='Cliopatria 1034年后之“Kingdom of Arles”所绘为普罗旺斯。'),
          G(20.9, 1200, 'Kingdom of Arles', '1188–1205', 0.45, 1200, 'estimate', 'disputed', *EST(1200, '0.45', RO[0], RO[1])),
          G(20.8, 1300, 'Kingdom of Arles', '1285–1332', 0.5, 1300, 'estimate', 'disputed', *EST(1300, '0.5', 'before the Black Death; ' + RO[0], '黑死病之前；' + RO[1])),
          G(21.0, 1383, 'Kingdom of Arles', '1375–1384', 0.3, 1383, 'estimate', 'disputed', *EST(1383, '0.3', 'after the plagues; ' + RO[0], '瘟疫之后；' + RO[1]))],
    FCB: [E(*AE_(1050, '14.6', 'about the later Franche-Comté; Cliopatria draws the county only from 1333', '约当后来之弗朗什-孔泰；Cliopatria自1333年始绘该伯国'), 0.18, 1050, *EST(1050, '0.18', RO[0], RO[1])),
          E(*AE_(1140, '15.5', 'as before, with the eastern county reunited', '同前，东部伯国重归'), 0.25, 1140, *EST(1140, '0.25', RO[0], RO[1]))],
    DAU: [E(*AE_(1100, '6.2', 'Grésivaudan, Oisans, Briançonnais and the southern Viennois', '格雷西沃当、奥伊桑、布里扬松内与维埃诺瓦南部'), 0.1, 1100, *EST(1100, '0.1', RO[0], RO[1])),
          E(*AE_(1200, '8.5', 'with Grenoble and the Viennois counties', '含格勒诺布尔与维埃诺瓦诸伯领'), 0.15, 1200, *EST(1200, '0.15', RO[0], RO[1])),
          G(9.1, 1265, 'Dauphiné', '1260–1271', 0.2, 1265, 'estimate', 'disputed', *EST(1265, '0.2', RO[0], RO[1]), aen='The polygon appears smaller than the historical province (about 20).', azh='该多边形似小于历史上之省份（约20）。'),
          G(9.0, 1320, 'Dauphiné', '1314–1332', 0.25, 1320, 'estimate', 'disputed', *EST(1320, '0.25', RO[0], RO[1]))],
    FOR: [E(*AE_(1180, '4.6', 'the counties north of the Durance with Embrun and Gap; no Cliopatria polygon', '迪朗斯河以北诸伯领，含昂布兰与加普；Cliopatria无图'), 0.05, 1180, *EST(1180, '0.05', RO[0], RO[1]))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= (e if e < 9000 else 2026), (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. events (§4a): phase boundaries explained (V35); existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        for x in rows:
            if x['marks'] != marks:
                d._note('set_event_link', f'{eid};{pid}', f'marks {x["marks"] or "∅"} -> {marks}', W); x['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_ = 'phase'
mark('E04091', BUR, '')                                          # Battle of the Catalaunian Plains (451)
mark('E04105', FRA, 'end'); mark('E04105', MFR, 'start')         # Treaty of Verdun (843), already linked
EVS = [
    ('Destruction of the Burgundian kingdom on the Rhine', '莱茵河畔勃艮第王国之覆灭', 'evt.war', 436, 436, [(BUR, 'party', 'end')],
     'Aetius and his Hun allies destroyed Gundahar\'s Burgundians after their raids into Belgica; Gundahar was killed (436).',
     '勃艮第人侵入比利时高卢后，埃提乌斯及其匈人盟军灭贡达哈尔之勃艮第人；贡达哈尔被杀（436年）。'),
    ('Settlement of the Burgundians in Sapaudia', '勃艮第人定居萨保迪亚', 'evt.treaty', 443, 443, [(BUR, 'party', 'start')],
     'The Romans gave Sapaudia, around Lake Geneva, to "the remainders of the Burgundians" to share with the native inhabitants (Gallic Chronicle of 452).',
     '罗马将日内瓦湖周边之萨保迪亚予“勃艮第人之余部”，与当地居民分享（452年高卢编年史）。'),
    ('Gundobad\'s return from Italy', '贡多巴德自意大利返回', 'evt.succession', 474, 474, [(BUR, 'party', PH_)],
     'After Julius Nepos replaced Glycerius, the patrician Gundobad returned to Burgundy (474) and shared the kingdom with his brothers; the kingdom no longer rested on a Roman office.',
     '尤利乌斯·尼波斯取代格利凯里乌斯后，贵族贡多巴德返回勃艮第（474年），与诸弟分治；王国不复倚赖罗马官职。'),
    ('Frankish conquest of Burgundy', '法兰克征服勃艮第', 'evt.annexation', 532, 534, [(BUR, 'party', 'end'), (FRA, 'party', '')],
     'The sons of Clovis defeated Godomar II near Autun (532) and partitioned the Burgundian kingdom among themselves (534).',
     '克洛维诸子于欧坦附近击败戈多马尔二世（532年），并瓜分勃艮第王国（534年）。'),
    ('Battle of Soissons (486)', '苏瓦松之役（486年）', 'evt.battle', 486, 486, [(SOI, 'party', 'end'), (FRA, 'party', '')],
     'Clovis I defeated Syagrius at Soissons; Syagrius fled to Alaric II, who handed him over to be executed.',
     '克洛维一世于苏瓦松击败西阿格里乌斯；西阿格里乌斯奔阿拉里克二世，后被交出处死。'),
    ('Battle of Vouillé', '武耶之役', 'evt.battle', 507, 507, [(FRA, 'party', '')],
     'Clovis I defeated and killed the Visigothic king Alaric II and took Aquitaine to the Pyrenees, apart from Septimania.',
     '克洛维一世击败并杀死西哥特国王阿拉里克二世，取得除塞普提曼尼亚外直至比利牛斯山之阿基坦。'),
    ('Partition of the Frankish kingdom (511)', '法兰克王国之分割（511年）', 'evt.partition', 511, 511, [(FRA, 'party', PH_)],
     'At Clovis\'s death (27 November 511) his four sons divided the kingdom, each with a share of the old Frankish lands and of Aquitaine, with seats at Reims, Orléans, Paris and Soissons.',
     '克洛维卒（511年11月27日）后其四子分国，各得旧法兰克之地与阿基坦之一部，分驻兰斯、奥尔良、巴黎与苏瓦松。'),
    ('Reunification under Chlothar II', '克洛塔尔二世之重新统一', 'evt.unification', 613, 614, [(FRA, 'party', PH_)],
     'Chlothar II defeated Brunhilda and her great-grandsons and became king of all the Franks (613); the Edict of Paris (614) confirmed the nobles\' and bishops\' rights.',
     '克洛塔尔二世击败布伦希尔德及其曾孙，成为全体法兰克人之王（613年）；巴黎敕令（614年）确认贵族与主教之权利。'),
    ('Battle of Tertry', '泰尔特里之役', 'evt.battle', 687, 687, [(FRA, 'party', PH_)],
     'Pepin of Herstal, mayor of Austrasia, defeated the Neustrian mayor Berchar and King Theuderic III and became duke and prince of the Franks.',
     '奥斯特拉西亚宫相赫斯塔尔的丕平击败纽斯特里亚宫相贝尔沙尔与国王提乌德里克三世，成为法兰克公爵与亲王。'),
    ('Battle of Tours', '图尔之役', 'evt.battle', 732, 732, [(FRA, 'party', ''), (None, 'party', '')],
     'Charles Martel, joined by Odo of Aquitaine, defeated the Umayyad army of Abd al-Rahman al-Ghafiqi between Tours and Poitiers.',
     '查理·马特会同阿基坦的奥多，于图尔与普瓦捷之间击败阿卜杜·拉赫曼·加菲基之倭马亚军。'),
    ('Coronation of Pepin the Short', '矮子丕平加冕', 'evt.succession', 751, 751, [(FRA, 'party', PH_)],
     'With papal approval Pepin the Short deposed Childeric III and was elected and anointed king of the Franks at Soissons (November 751).',
     '经教宗认可，矮子丕平废黜希尔德里克三世，于苏瓦松被推举并涂油为法兰克国王（751年11月）。'),
    ('Imperial coronation of Charlemagne', '查理曼加冕称帝', 'evt.succession', 800, 800, [(FRA, 'party', PH_)],
     'Pope Leo III crowned Charlemagne emperor in St Peter\'s at Rome on 25 December 800.',
     '教宗利奥三世于800年12月25日在罗马圣彼得大殿为查理曼加冕称帝。'),
    ('Battle of Fontenoy (841)', '丰特努瓦之役（841年）', 'evt.battle', 841, 841, [(FRA, 'party', '')],
     'Louis the German and Charles the Bald defeated their brother Lothair I in the civil war that ended at Verdun (25 June 841).',
     '日耳曼人路易与秃头查理于终结于凡尔登之内战中击败其兄洛泰尔一世（841年6月25日）。'),
    ('Battle of Dorestad', '多雷斯塔德之役', 'evt.battle', 689, 690, [(FRI, 'party', PH_), (FRA, 'party', '')],
     'Pepin of Herstal defeated Redbad near Dorestad and took Frisia Citerior with Dorestad and Utrecht.',
     '赫斯塔尔的丕平于多雷斯塔德附近击败拉德博德，取得近弗里西亚及多雷斯塔德与乌得勒支。'),
    ('Battle of the Boarn', '博恩河之役', 'evt.battle', 734, 734, [(FRI, 'party', 'end'), (FRA, 'party', '')],
     'Charles Martel ferried an army across the Almere and defeated the Frisians on the Boarn; King Poppo was killed and the Franks annexed the lands to the Lauwers.',
     '查理·马特渡阿尔米尔湖，于博恩河击败弗里斯兰人；国王波波战死，法兰克并吞至劳沃斯河之地。'),
    ('Treaty of Prüm', '普吕姆条约', 'evt.partition', 855, 855, [(MFR, 'party', 'end'), (LOT, 'party', 'start'), (PRV, 'party', 'start')],
     'On his deathbed at Prüm Lothair I divided Middle Francia among his sons: Italy to Louis II, Lotharingia to Lothair II, Provence to Charles (September 855).',
     '洛泰尔一世临终于普吕姆将中法兰克分予诸子：意大利归路易二世，洛塔林吉亚归洛泰尔二世，普罗旺斯归查理（855年9月）。'),
    ('Partition of the Kingdom of Provence (863)', '普罗旺斯王国之分割（863年）', 'evt.partition', 863, 863, [(PRV, 'party', 'end'), (LOT, 'party', '')],
     'At Charles of Provence\'s death his brothers divided his kingdom: Lothair II took the bishoprics of Lyon, Vienne and Grenoble, Louis II Arles, Aix and Embrun.',
     '普罗旺斯的查理卒后其兄长瓜分其国：洛泰尔二世取里昂、维埃纳与格勒诺布尔主教区，路易二世取阿尔勒、艾克斯与昂布兰。'),
    ('Death of Lothair II and the partition of Lotharingia', '洛泰尔二世之死与洛塔林吉亚之瓜分', 'evt.partition', 869, 870, [(LOT, 'party', 'end')],
     'Lothair II died without legitimate heirs (8 August 869); his uncles Charles the Bald and Louis the German divided his kingdom by the Treaty of Meerssen (870).',
     '洛泰尔二世卒而无合法继承人（869年8月8日）；其叔父秃头查理与日耳曼人路易依墨尔森条约（870年）瓜分其国。'),
    ('Synod of Mantaille', '芒塔耶会议', 'evt.election', 879, 879, [(LBU, 'party', 'start')],
     'The bishops and nobles of the Rhône and Saône elected Count Boso of Vienne king of Burgundy and Provence (15 October 879).',
     '罗讷河与索恩河之主教与贵族推举维埃纳伯爵博索为勃艮第与普罗旺斯国王（879年10月15日）。'),
    ('Election of Rudolph I at Saint-Maurice', '鲁道夫一世于圣莫里斯当选', 'evt.election', 888, 888, [(ARL, 'party', 'start')],
     'After the deposition of Charles the Fat the nobles and bishops of Upper Burgundy elected Count Rudolph king; he was crowned at the abbey of Saint-Maurice (January 888).',
     '胖子查理被废后，上勃艮第贵族与主教推举鲁道夫伯爵为王；其于圣莫里斯修道院加冕（888年1月）。'),
    ('Blinding of Louis the Blind', '瞎子路易被刺瞎', 'evt.succession', 905, 905, [(LBU, 'party', PH_)],
     'Berengar of Friuli captured Louis at Verona and blinded him (905); Hugh of Arles governed Lower Burgundy as regent.',
     '弗留利的贝伦加尔于维罗纳擒获路易并刺瞎其双目（905年）；阿尔勒的于格以摄政身份治理下勃艮第。'),
    ('Union of the Kingdoms of Burgundy', '勃艮第诸王国之合并', 'evt.unification', 933, 933, [(ARL, 'party', PH_), (LBU, 'party', 'end')],
     'Hugh of Arles, king of Italy, ceded Lower Burgundy to Rudolph II of Upper Burgundy in exchange for his claims to Italy (932–933).',
     '意大利国王阿尔勒的于格以下勃艮第让予上勃艮第的鲁道夫二世，换取其放弃意大利王位（932—933年）。'),
    ('Expulsion of the Saracens from Fraxinetum', '逐出弗拉克西内图姆之撒拉森人', 'evt.battle', 972, 973, [(ARL, 'party', ''), (PRC, 'party', '')],
     'After the Saracens of Fraxinetum captured Abbot Majolus of Cluny (972), Count William of Provence defeated them at Tourtour and destroyed their base (973).',
     '弗拉克西内图姆之撒拉森人掳克吕尼修道院长马约卢斯（972年）后，普罗旺斯伯爵纪尧姆于图尔图尔击败之并摧毁其据点（973年）。'),
    ('Death of Rudolph III and the succession of Conrad II', '鲁道夫三世之死与康拉德二世之继承', 'evt.succession', 1032, 1033, [(ARL, 'party', 'end'), (PRC, 'party', PH_), (HRE, 'party', '')],
     'Rudolph III died without heirs (6 September 1032) and Emperor Conrad II, his designated heir, was crowned king of Burgundy at Payerne (2 February 1033).',
     '鲁道夫三世无嗣而卒（1032年9月6日），其指定继承人皇帝康拉德二世于帕耶讷加冕为勃艮第国王（1033年2月2日）。'),
    ('Roman conquest of Britain (43)', '罗马征服不列颠（43年）', 'evt.invasion', 43, 43, [(CAT, 'party', 'end'), (ROME, 'party', '')],
     'Aulus Plautius landed with four legions, defeated Togodumnus and Caratacus on the Medway and the Thames, and Claudius took Camulodunum.',
     '奥卢斯·普劳提乌斯率四军团登陆，于梅德韦河与泰晤士河击败托戈杜姆努斯与卡拉塔克斯，克劳狄攻取卡穆洛杜努姆。'),
    ('Expulsion of Tincomarus', '廷科马鲁斯被逐', 'evt.revolt', 8, 8, [(ATR, 'party', PH_)],
     'Tincomarus was expelled by his subjects and fled to Augustus as a suppliant (Res Gestae 32); Augustus recognised his brother Eppillus as rex.',
     '廷科马鲁斯为其臣民所逐，以乞援者身份投奔奥古斯都（《神圣奥古斯都功业录》第32节）；奥古斯都承认其弟埃皮卢斯为rex。', {'certainty': 'disputed', 'start_precision': 'circa'}),
    ('Catuvellaunian conquest of the Atrebates', '卡图维劳尼人征服阿特雷巴特人', 'evt.war', 40, 42, [(ATR, 'party', 'end'), (CAT, 'party', '')],
     'Caratacus completed the conquest of the Atrebatic kingdom begun by Epaticcus, and Verica fled to Claudius, giving him a pretext for the invasion.',
     '卡拉塔克斯完成伊帕提库斯所始之征服阿特雷巴特王国，韦里卡投奔克劳狄，予其入侵之借口。', {'certainty': 'disputed', 'start_precision': 'circa', 'end_precision': 'circa'}),
    ('Battle of the Isère River', '伊泽尔河之役', 'evt.battle', -121, -121, [(ARV, 'party', 'end'), (ROMR, 'party', '')],
     'Quintus Fabius Maximus defeated the Arverni and Allobroges under Bituitus at the confluence of the Isère and the Rhône (8 August 121 BCE).',
     '昆图斯·法比乌斯·马克西穆斯于伊泽尔河与罗讷河汇流处击败比图伊图斯所率之阿维尔尼人与阿洛布罗基人（前121年8月8日）。'),
    ('Caesar\'s Belgic campaign', '恺撒之比利其战役', 'evt.war', -57, -57, [(SUE, 'party', 'end'), (ROMR, 'party', '')],
     'Caesar repulsed the Belgic league under Galba on the Axona, besieged Noviodunum and received the surrender of the Suessiones (57 BCE).',
     '恺撒于阿克索纳河击退加尔巴所率之比利其联军，围诺维奥杜努姆，受苏埃西翁人投降（前57年）。'),
    ('Charles Martel\'s expedition to Aquitaine', '查理·马特远征阿基坦', 'evt.invasion', 735, 735, [(AQU, 'party', PH_), (FRA, 'party', '')],
     'After Odo\'s death Charles Martel occupied Bordeaux and made Hunald and Hatto promise faith and taxes to him and his sons (Annales Mettenses priores).',
     '奥多卒后查理·马特占波尔多，令于纳尔与哈托向其父子立信誓并纳税（《梅斯早期年代记》）。'),
    ('Aquitanian War', '阿基坦战争', 'evt.war', 760, 768, [(AQU, 'party', 'end'), (FRA, 'party', '')],
     'Pepin the Short conquered Aquitaine in yearly campaigns (Bourbon, Clermont, Bourges, Toulouse); Waiofar was killed by his own men (2 June 768).',
     '矮子丕平逐年征战（波旁、克莱蒙、布尔日、图卢兹）征服阿基坦；韦法尔为其部下所杀（768年6月2日）。'),
    ('Marriage of Douce of Provence and Ramon Berenguer III', '普罗旺斯的杜塞与拉蒙·贝伦格尔三世之婚姻', 'evt.succession', 1112, 1112, [(PRC, 'party', PH_)],
     'The heiress Douce married Count Ramon Berenguer III of Barcelona at Arles (3 February 1112), bringing Provence to the house of Barcelona.',
     '女继承人杜塞于阿尔勒嫁巴塞罗那伯爵拉蒙·贝伦格尔三世（1112年2月3日），普罗旺斯归于巴塞罗那家族。'),
    ('Marriage of Beatrice of Provence and Charles of Anjou', '普罗旺斯的贝阿特丽斯与安茹的查理之婚姻', 'evt.succession', 1246, 1246, [(PRC, 'party', PH_)],
     'The heiress Beatrice married Charles of Anjou, brother of Louis IX, at Aix (31 January 1246); he conquered the kingdom of Sicily in 1266.',
     '女继承人贝阿特丽斯于艾克斯嫁路易九世之弟安茹的查理（1246年1月31日）；其于1266年征服西西里王国。'),
    ('Death of Joanna I and the Angevin succession in Provence', '乔万娜一世之死与普罗旺斯之安茹继承', 'evt.succession', 1382, 1388, [(PRC, 'party', PH_)],
     'Joanna I was killed (1382) and her adopted heir Louis I of Anjou won Provence against the Union of Aix (1382–1387); Nice went over to Savoy (1388).',
     '乔万娜一世遇害（1382年），其养子继承人安茹的路易一世击败艾克斯联盟而得普罗旺斯（1382—1387年）；尼斯转归萨伏依（1388年）。'),
    ('Bequest of Provence to Louis XI', '普罗旺斯遗赠路易十一', 'evt.annexation', 1481, 1481, [(PRC, 'party', 'end'), (KFR, 'party', '')],
     'Charles of Maine, the last Angevin count, bequeathed Provence to Louis XI of France (11 December 1481); the estates accepted union with France (1486–1487).',
     '末代安茹伯爵曼恩的查理将普罗旺斯遗赠法王路易十一（1481年12月11日）；等级会议接受与法国合并（1486—1487年）。'),
    ('Renaud III\'s war with Lothair III', '雷诺三世对洛泰尔三世之战', 'evt.war', 1127, 1137, [(FCB, 'party', PH_), (HRE, 'party', '')],
     'Renaud III refused homage to Lothair III (1127), who gave the county to Conrad of Zähringen; after about ten years of war Renaud kept it, and the county became known as the Free County.',
     '雷诺三世拒向洛泰尔三世称臣（1127年），洛泰尔将伯国授予策林根的康拉德；经约十年战争雷诺保有之，伯国遂称自由伯国。', {'certainty': 'disputed'}),
    ('Marriage of Frederick I and Beatrice of Burgundy', '腓特烈一世与勃艮第的贝阿特丽斯之婚姻', 'evt.succession', 1156, 1156, [(FCB, 'party', 'end'), (HRE, 'party', '')],
     'Frederick Barbarossa married Beatrice I, heiress of the County of Burgundy, at Würzburg (9 June 1156) and ruled it as emperor.',
     '腓特烈·巴巴罗萨于维尔茨堡娶勃艮第伯国女继承人贝阿特丽斯一世（1156年6月9日），以皇帝身份统治该伯国。'),
    ('Treaty of Romans', '罗芒条约', 'evt.treaty', 1349, 1349, [(DAU, 'party', 'end'), (KFR, 'party', '')],
     'Humbert II ceded the Dauphiné to Charles, grandson of Philip VI, on condition that it be held by the heir of France and not incorporated into the kingdom (16 July 1349).',
     '安贝尔二世将多菲内让予腓力六世之孙查理，条件为由法国王储领有而不并入王国（1349年7月16日）。', {'source': W + ';' + BDAU}),
    ('Union of Forcalquier with Provence', '福卡尔基耶与普罗旺斯之合一', 'evt.succession', 1209, 1209, [(FOR, 'party', 'end'), (PRC, 'party', '')],
     'William IV of Forcalquier died (7 October 1209) and his granddaughter Garsenda, widow of Alfonso II of Provence, held the county for her son Ramon Berenguer IV, uniting the two counties.',
     '福卡尔基耶的纪尧姆四世卒（1209年10月7日），其孙女、普罗旺斯的阿方索二世之遗孀加尔桑达为其子拉蒙·贝伦格尔四世领有该伯国，两伯国遂合一。')]
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    links = [(p, r or 'affected', m) for p, r, m in links]
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
tours = next(r['event_id'] for r in d.t['events'] if r['name_en'] == 'Battle of Tours')
d.link_event(tours, AQU, 'party', '', source=W)

# ------------------------------------------------------------------ 8. administrations (W10)
for kw in [
        dict(name_en='Roman Gaul (57 BC – AD 476)', name_zh='罗马高卢（前57年—476年）', type='colony', start=-57, end=476, admin_polity_ids=f'{ROMR};{ROME};{WROM}', native_polity_id='',
             present_day_codes='FRA;BEL;LUX;CHE;DEU;NLD', wikidata='', source=W,
             note_en='The Three Gauls (Aquitania, Lugdunensis, Belgica) conquered by Caesar (58–50 BC), with the Germanies, under Roman governors; the land of the Suessiones (to 57 BC) and, from 51 BC, of the Arverni and Aedui (recorded, S240). The Burgundians (411–436, 443–534), Soissons (461–486), the Visigoths and the Franks took it over in the 5th century.',
             note_zh='恺撒所征服之三高卢（阿基坦尼亚、卢格杜嫩西斯、比利时高卢，前58—前50年）连同日耳曼尼亚诸省，由罗马总督治理；含苏埃西翁人之地（至前57年）及前51年起之阿维尔尼人与埃杜依人之地（已记录，S240）。5世纪勃艮第人（411—436、443—534年）、苏瓦松（461—486年）、西哥特人与法兰克人相继取之。'),
        dict(name_en='Roman Britain (43–410)', name_zh='罗马不列颠（43—410年）', type='colony', start=43, end=410, admin_polity_ids=f'{ROME};{WROM}', native_polity_id='',
             present_day_codes='GBR', wikidata='', source=W,
             note_en='The province of Britannia from the Claudian conquest of the Catuvellauni (43), with the client kingdoms of Togidubnus, the Iceni (to 60) and the Brigantes (to 69) recorded (S239, S240), until Honorius\'s rescript (410).',
             note_zh='自克劳狄征服卡图维劳尼人（43年）起之不列颠尼亚行省，托吉杜布努斯、爱西尼人（至60年）与布里甘特人（至69年）之附庸王国另行记录（S239、S240），至霍诺留之敕复（410年）止。')]:
    d.add_administration(certainty='probable', **kw)

# ------------------------------------------------------------------ 9. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(BUR, 'Burgundian Kingdom', 'same', 'Q13590051', 'Snapshots 414–533 (6.9 to 120.4 thousand km²); the 602–660 rows (352.7 to 583.7) are the Merovingian kingdom of Burgundy (date_check: ours ends 534)', '快照414—533年（6.9至120.4千平方公里）；602—660年各行（352.7至583.7）为墨洛温之勃艮第王国（date_check：本库止于534年）')
CW(SOI, 'Kingdom of Soissons', 'same', 'Q1247508', 'Snapshots 476–489 (159.0 and 125.3 thousand km²)', '快照476—489年（159.0与125.3千平方公里）')
CW(FRA, 'Kingdom of the Franks', 'same', 'Q146246', 'Snapshots 462–849 (28.6 to 1,317.4 thousand km²); the 462–509 rows are a small part only (date_check: ours starts c. 481, ends 843)', '快照462—849年（28.6至1,317.4千平方公里）；462—509年各行仅为一小部分（date_check：本库约始于481年，止于843年）')
CW(FRA, 'Salian Franks', 'part', 'Q939852', 'Snapshots 358–509 (7.1 to 277.8 thousand km²); the 490–509 rows are Clovis\'s kingdom', '快照358—509年（7.1至277.8千平方公里）；490—509年各行为克洛维之王国')
CW(FRA, '(Merovingian Empire)', 'composite', 'Q146246', 'Composite of the Merovingian kingdoms, 462–717', '墨洛温诸王国之合成实体，462—717年')
CW(FRA, '(Carolingian Empire)', 'composite', 'Q146246', 'Composite of the Carolingian realm, 718–989; to 843 this polity', '加洛林王国之合成实体，718—989年；843年前即本政权')
CW(FRI, 'Frisia Kingdom', 'same', 'Q4492881', 'Snapshots 612–717 (57.1 to 63.7 thousand km²)', '快照612—717年（57.1至63.7千平方公里）')
CW(FRI, 'Magna Frisia', 'same', 'Q87791', 'Snapshots 602–771 (21.7 to 8.8 thousand km²), with the enwiki article\'s Wikidata item (date_check: ours 650–734)', '快照602—771年（21.7至8.8千平方公里），用英文维基条目之维基数据项（date_check：本库为650—734年）')
CW(MFR, 'Middle Franks', 'same', 'Q6673921', 'Snapshot 850–859 (384.7 thousand km²), with Lotharingia\'s Wikidata item; the 899 row is Zwentibold\'s Lotharingia', '快照850—859年（384.7千平方公里），用洛塔林吉亚之维基数据项；899年一行为兹文提博尔德之洛塔林吉亚')
CW(LOT, 'Middle Franks', 'part', 'Q6673921', 'No snapshot of its own: Cliopatria keeps Middle Francia to 859 and draws Zwentibold\'s kingdom in 899 (date_check: ours 855–869)', '无单独快照：Cliopatria将中法兰克延至859年，并绘899年兹文提博尔德之王国（date_check：本库为855—869年）')
CW(ARL, 'Upper Burgundy', 'same', 'Q33235', 'Snapshots 887–959 (31.8 to 45.8 thousand km²; date_check: Cliopatria keeps Upper Burgundy beside Arles to 959)', '快照887—959年（31.8至45.8千平方公里；date_check：Cliopatria将上勃艮第与阿尔勒并列至959年）')
CW(ARL, 'Kingdom of Arles', 'same', 'Q3271735', 'Snapshots 936–1033 (117.0 to 117.2 thousand km²); the 1034–1384 rows (18.2 to 21.0) draw Provence (date_check: ours ends 1032)', '快照936—1033年（117.0至117.2千平方公里）；1034—1384年各行（18.2至21.0）所绘为普罗旺斯（date_check：本库止于1032年）')
CW(PRC, 'Kingdom of Arles', 'part', 'Q3271735', 'The 1034–1384 rows (18.2 to 21.0 thousand km²) draw the County of Provence under the kingdom\'s name; none for 961–1033 or 1385–1481', '1034—1384年各行（18.2至21.0千平方公里）以王国之名绘普罗旺斯伯国；961—1033年与1385—1481年无图')
CW(PRV, 'Lower Burgundy', 'part', 'Q33242', 'The 860–865 snapshot (209.0 thousand km²) is Charles of Provence\'s kingdom', '860—865年快照（209.0千平方公里）为普罗旺斯的查理之王国')
CW(LBU, 'Lower Burgundy', 'same', 'Q33242', 'Snapshots 866–925 (4.3 to 157.8 thousand km²); the 866–879 rows are Louis II\'s and Charles the Bald\'s Provence (date_check: ours starts 879)', '快照866—925年（4.3至157.8千平方公里）；866—879年各行为路易二世与秃头查理之普罗旺斯（date_check：本库始于879年）')
CW(LBU, 'Kingdom of Lower Burgundy', 'same', 'Q33242', 'Snapshots 900–910 and 926–935 (243.0 and 243.5 thousand km²), with the Lyonnais and Viennois', '快照900—910年与926—935年（243.0与243.5千平方公里），含里昂地区与维埃诺瓦')
CW(AQU, 'Aquitaine', 'same', 'Q1179', 'Snapshots 629–895 (82.7 to 649.4 thousand km²); ours is 715–768 (date_check: Cliopatria runs the duchy from 629 and continues it under the Carolingians)', '快照629—895年（82.7至649.4千平方公里）；本库为715—768年（date_check：Cliopatria自629年起绘该公国，并延至加洛林时期）')
CW(FCB, 'Free County of Burgundy', 'same', 'Q642314', 'Snapshots 1333–1384 (21.9 to 22.6 thousand km²), after ours (date_check: ours 982–1156)', '快照1333—1384年（21.9至22.6千平方公里），在本库之后（date_check：本库为982—1156年）')
CW(DAU, 'Dauphiné', 'same', 'Q151999', 'Snapshots 1260–1351 (9.0 to 9.3 thousand km²)', '快照1260—1351年（9.0至9.3千平方公里）')

# ------------------------------------------------------------------ 10. flags (§7c): none recorded (banners and arms of rulers only; the flag check lists each polity)

# ------------------------------------------------------------------ 11. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, **kw))
X(name_en='Iceni under Antedios and Prasutagus', name_zh='安特迪奥斯与普拉苏塔古斯治下之爱西尼人', start=-10, end=60, start_precision='circa', end_precision='exact', outcome='i4', related_polity_id=ROME, source=W,
  reason_en='Tested (S239 C007): before 43 the Icenian coin legends (ANTED, AESU, SAEMU, ECEN, SCAVO) are abbreviations whose reading as successive kings and whose order and dates are disputed (Antedios c. 10 BCE in one account, from 25 CE in another), and no narrative source names an Icenian king before 47 (I4); after the revolt of 47 Prasutagus held a disarmed allied kingdom, probably installed by Rome, and left it to Nero and his daughters (I2 T3), until Boudica\'s revolt (60–61) (S240).',
  reason_zh='经检验（S239 C007）：43年前爱西尼钱文（ANTED、AESU、SAEMU、ECEN、SCAVO）皆为缩写，能否读作相继之王及其次序与年代皆有争议（安特迪奥斯一说约前10年，一说25年起），47年前无叙事史料载爱西尼国王（I4）；47年起事后普拉苏塔古斯领有被解除武装之盟国，或为罗马所立，并遗国于尼禄及其女（I2 T3），至布狄卡起义（60—61年）止（S240）。')
X(name_en='Brigantes under Cartimandua and Venutius', name_zh='卡蒂曼杜亚与韦努提乌斯治下之布里甘特人', start=43, end=69, start_precision='circa', end_precision='exact', outcome='i2_t3', related_polity_id=ROME, source=W,
  reason_en='Tested (S239 C008): no ruler before Cartimandua is known; Tacitus calls her and Venutius loyal to Rome and "defended by our arms": Roman cohorts and the Ninth Legion kept her in power against Venutius (c. 57) and rescued her when he took the throne (69), after which Rome conquered the Brigantes (71–74). A client queen maintained by the patron\'s army fails I2 T3 (S240).',
  reason_zh='经检验（S239 C008）：卡蒂曼杜亚之前无已知统治者；塔西佗称其与韦努提乌斯忠于罗马，“受我军保护”：罗马步兵大队与第九军团助其抗韦努提乌斯（约57年）而保王位，韦努提乌斯夺位时（69年）又救其出险，其后罗马征服布里甘特人（71—74年）。依宗主军队维持之附庸女王不合I2 T3（S240）。')
X(name_en='Aedui (vergobret and senate) and the Arverni after 121 BCE', name_zh='埃杜依人（执政官与元老院）及前121年后之阿维尔尼人', start=-121, end=-52, start_precision='circa', end_precision='exact', outcome='i1', related_polity_id=ROMR, source=W,
  reason_en='Tested (S239 C003; D4 a): the Aedui had an annual chief magistrate and a senate and led one faction of Gaul, but their government is recorded only for 58–52 BCE, when they acted as Caesar\'s allies under his arbitration (he decided their disputed election, 52); from c. 61 they had given hostages to the Sequani and Ariovistus (Caesar 1.31), and before that they are known only as Rome\'s allies (the foedus; the appeal of 122/121), not as a government acting for itself for about 25 years (I1 on the S227 R2 reading). The Arverni after Bituitus (121) were ruled by an aristocracy (Celtillus killed for seeking the kingship) and are known only from Caesar\'s war: recorded together (S240).',
  reason_zh='经检验（S239 C003；D4 a）：埃杜依人设年任首席长官与元老院，为高卢一派之首，然其政府仅见于前58—前52年，彼时为恺撒之盟友并受其裁断（前52年恺撒裁定其有争议之选举）；约前61年起已向塞夸尼人与阿里奥维斯图斯交出人质（恺撒1.31），此前仅以罗马盟友见称（盟约；前122/121年之求援），未见约25年自主行事之政府（依S227 R2解读之I1）。比图伊图斯之后（前121年）阿维尔尼人由贵族统治（凯尔蒂卢斯因图谋王位被杀），仅见于恺撒之战事：一并记录（S240）。')
X(name_en='Breton kingdoms before Nominoe (Domnonée, Cornouaille, Bro Waroch)', name_zh='诺米诺埃以前之布列塔尼诸王国（多姆诺内、科努阿耶、瓦罗赫地）', start=490, end=818, start_precision='circa', end_precision='exact', outcome='i5_v3', related_polity_id=FRA, source=W,
  reason_en='Tested (S239 C024): Gregory of Tours writes that after Clovis\'s death the Bretons were always under Frankish domination and their rulers were called counts; the counts of Vannes (Macliau, Waroch) and of Domnonée raided and revolted (578–590), but each war ended in tribute and oaths, Judicael of Domnonée submitted to Dagobert I (636), and the later risings to 818 were revolts inside the Carolingian realm; most earlier kings are known only from saints\' lives and genealogies. The Breton realm counts from Nominoe (845/851, G10 B7) (S240).',
  reason_zh='经检验（S239 C024）：图尔的格雷戈里记克洛维卒后布列塔尼人恒处法兰克统治之下，其统治者称伯爵；瓦讷伯爵（马克利奥、瓦罗赫）与多姆诺内伯爵屡有劫掠与反叛（578—590年），然每战皆以纳贡与立誓告终，多姆诺内的朱迪卡埃尔臣服于达戈贝尔特一世（636年），至818年之起事皆为加洛林王国内之叛乱；更早诸王多仅见于圣徒传与世系。布列塔尼王国自诺米诺埃（845/851年，G10 B7）起算（S240）。')
X(name_en='Principality of Orange', name_zh='奥兰治亲王国', start=1163, end=1713, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=HRE, source=W,
  reason_en='Tested (S239 C072; R3 b, D6 a): a principality of about 180 km² raised by Frederick I (1163); the Baux princes owed tribute to the seneschal of Provence (1256) and fought as Provençal lords, the Chalon princes (1393–1530) as vassals of Burgundy and the Empire, and the Nassau princes (1544–1702) held it through governors as an enclave France occupied at will (1660, 1672, 1682) until Utrecht (1713): no war or treaty of its own for about 25 years (S240).',
  reason_zh='经检验（S239 C072；R3 b，D6 a）：约180平方公里之亲王国，由腓特烈一世升格（1163年）；博家族亲王向普罗旺斯总管纳贡（1256年），以普罗旺斯领主身份作战，沙隆家族亲王（1393—1530年）为勃艮第与帝国之封臣，拿骚家族亲王（1544—1702年）经总督遥领，为法国可随时占领之飞地（1660、1672、1682年），至乌得勒支和约（1713年）止：无约25年自主之战争或条约（S240）。')
X(name_en='County of Burgundy after 1156 (the Hohenstaufen, Andechs and Chalon counts)', name_zh='1156年后之勃艮第伯国（霍亨施陶芬、安德克斯与沙隆诸伯爵）', start=1156, end=1384, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=HRE, source=W + ';' + TBU,
  reason_en='Tested with the Free County (S239 C063; R3 b, D6 a): Frederick I held the county as emperor (1156–1190) and his son Otto I as archcount; the Andechs and Chalon counts shared power with great vassals inside the Empire without wars of their own; Otto IV gave its administration to Philip IV of France (Treaty of Vincennes, 1295), and from 1330 it was held by the dukes of Burgundy and the Capetians, from 1384 by the Valois dukes (the Burgundian State, B8) (S240).',
  reason_zh='随自由伯国一并检验（S239 C063；R3 b，D6 a）：腓特烈一世以皇帝身份领有该伯国（1156—1190年），其子奥托一世称大伯爵；安德克斯与沙隆诸伯爵于帝国内与大封臣分权，无自主之战争；奥托四世将其治权交予法王腓力四世（1295年万塞讷条约），1330年起由勃艮第公爵与卡佩王室领有，1384年起由瓦卢瓦诸公爵领有（勃艮第国家，B8）（S240）。')
assert XR == ['X0977', 'X0978', 'X0979', 'X0980', 'X0981', 'X0982'], XR

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the Roman Empire Principate (rubric §5 no. 20), Western Qin (no. 6, typical small state), Kamakura (no. 5);
# the HRE phases of S231 and Agilolfing Bavaria (P02035, S231).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
LEC = g('C', 'Limited evidence; known mainly from coins and Roman writers.', '证据有限；主要见于钱币与罗马作者。')
RT = {}
RT[BUR] = [
    CC(g('C', 'Limited evidence; federates supplied by Rome.', '证据有限；由罗马供给之同盟者。'), g('C', 'Raided Belgica but was destroyed by Aetius\'s Huns (436).', '侵入比利时高卢，后为埃提乌斯之匈人所灭（436年）。'), OC, TC,
       g('C', 'Limited evidence; a warband kingship under Roman command.', '证据有限；罗马统辖下之亲兵王权。'), OC),
    CC(g('C', 'Land shared with Gallo-Roman landowners (hospitalitas).', '与高卢-罗马地主分地（寄居制）。'), g('B', 'Fought at the Catalaunian Plains (451) and in Spain (456); took Lyon.', '参与卡塔隆平原之战（451年）及西班牙之役（456年）；取里昂。'), OC, TC,
       g('C', 'Kings ruling as Roman magistri militum.', '国王以罗马军事长官身份统治。'), OC),
    CC(g('C', 'Rhône trade and Roman estates continued.', '罗讷河贸易与罗马庄园延续。'), g('C', 'Held off Clovis (500) but lost to the Franks (532).', '抵挡克洛维（500年），终败于法兰克人（532年）。'), g('B', 'Avitus of Vienne; Saint-Maurice d\'Agaune with its perpetual chant (515).', '维埃纳的阿维图斯；圣莫里斯修道院之永续圣咏（515年）。'), TC,
       g('B', 'Lex Burgundionum and Lex Romana Burgundionum for both peoples.', '《勃艮第法典》与《勃艮第罗马法》兼治两族。'), OC)]
RT[SOI] = [CC(g('C', 'Late Roman estates of northern Gaul.', '北高卢之晚期罗马庄园。'), g('B', 'Aegidius beat the Visigoths at Orléans (463).', '埃吉迪乌斯于奥尔良击败西哥特人（463年）。'), OC, TC,
              g('C', 'Remnant Roman military administration; extent disputed.', '罗马军政之残余；疆域有争议。'), OC)]
RT[FRA] = [
    CC(g('C', 'Post-Roman estates; little coinage of its own.', '后罗马庄园；本国铸币甚少。'), g('A', 'Beat Syagrius (486), the Alamanni and the Visigoths at Vouillé (507).', '击败西阿格里乌斯（486年）、阿勒曼尼人及武耶之西哥特人（507年）。'), g('B', 'Clovis\'s Catholic baptism; the council of Orléans (511).', '克洛维受天主教洗礼；奥尔良宗教会议（511年）。'), TC,
       g('B', 'Lex Salica issued; Roman cities and bishops kept.', '颁布《萨利克法典》；保留罗马城市与主教。'), OC),
    CC(g('C', 'Theudebert I\'s gold coinage; Mediterranean trade fading.', '提乌德贝尔特一世之金币；地中海贸易渐衰。'), g('B', 'Conquered Burgundy, Thuringia and Provence; raided Italy.', '征服勃艮第、图林根与普罗旺斯；侵掠意大利。'), g('B', 'Gregory of Tours\' Histories; Venantius Fortunatus.', '图尔的格雷戈里《法兰克人史》；韦南提乌斯·福图纳图斯。'), TC,
       g('C', 'Partitions and civil wars of Brunhilda and Fredegund.', '分国与布伦希尔德、弗蕾德贡德之内战。'), OC),
    CC(g('C', 'Northern emporia (Quentovic, Dorestad); silver deniers begin.', '北方商埠（康托维克、多雷斯塔德）；银币初兴。'), g('C', 'Lost to Samo at Wogastisburg (631); wars among mayors.', '沃加斯蒂斯堡败于萨莫（631年）；诸宫相相争。'), g('B', 'Irish monasticism (Luxeuil); Dagobert\'s Saint-Denis.', '爱尔兰修道传统（吕克瑟伊）；达戈贝尔特之圣德尼。'), TC,
       g('C', 'Edict of Paris (614); then child kings under mayors.', '巴黎敕令（614年）；其后幼主由宫相掌政。'), OC),
    CC(g('C', 'Silver denier economy; Frisian trade through Dorestad.', '银币经济；经多雷斯塔德之弗里西亚贸易。'), g('A', 'Tertry (687), Tours (732); Frisia, Alamannia and Provence subdued.', '泰尔特里（687年）、图尔（732年）；征服弗里西亚、阿勒曼尼亚与普罗旺斯。'), g('C', 'Boniface\'s missions; little learning at court.', '卜尼法斯传教；宫廷少有学术。'), TC,
       g('B', 'Mayors rewarded vassals with church lands (precaria).', '宫相以教会土地（暂借地）封赏附庸。'), OC),
    CC(g('B', 'Pepin\'s denier reform; markets and royal estates (capitulare de villis).', '丕平之银币改革；市集与王室庄园（《庄园敕令》）。'), g('A', 'Conquered Lombardy, Saxony, Bavaria and the Avars: Europe\'s strongest army.', '征服伦巴第、萨克森、巴伐利亚与阿瓦尔：欧洲最强之军。'), g('A', 'Carolingian Renaissance: Alcuin, the palace school, Caroline minuscule.', '加洛林文艺复兴：阿尔昆、宫廷学校、加洛林小写体。'), g('B', 'Caroline minuscule and the Aachen chapel.', '加洛林小写体与亚琛礼拜堂。'),
       g('A', 'Counts, missi dominici and capitularies across the realm.', '伯爵、钦差与法令遍行全境。'), g('C', 'Famine relief decrees; serfdom spreading.', '赈饥法令；农奴制扩展。')),
    CC(g('B', 'Silver denier currency; Dorestad at its height.', '银币通行；多雷斯塔德臻于鼎盛。'), g('B', 'Held the frontiers; civil wars from 830 and Viking raids.', '守住边疆；830年起内战与维京侵扰。'), g('A', 'Renaissance continued: Einhard, Hrabanus Maurus, the Utrecht Psalter.', '复兴延续：艾因哈德、赫拉巴努斯·毛鲁斯、《乌得勒支诗篇》。'), g('B', 'Monastic plans (Saint Gall plan); water mills.', '修道院规划（圣加仑平面图）；水磨。'),
       g('B', 'Ordinatio imperii (817), then civil wars of Louis\'s sons.', '《帝国诏令》（817年），继以路易诸子之内战。'), OC)]
RT[FRI] = [
    CC(g('B', 'Frisian traders and sceattas along the North Sea.', '弗里西亚商人与银币遍及北海。'), g('C', 'Kept the Franks at a distance under Aldgisl.', '阿尔德吉斯尔时与法兰克人相持。'), OC, TC, g('C', 'Limited evidence; perhaps several petty kingdoms.', '证据有限；或为数个小王国。'), OC),
    CC(g('C', 'Lost Dorestad and Utrecht to the Franks.', '多雷斯塔德与乌得勒支失于法兰克人。'), g('B', 'Redbad beat Charles Martel near Cologne (716).', '拉德博德于科隆附近击败查理·马特（716年）。'), OC, TC, g('C', 'Limited evidence; no known central administration.', '证据有限；无已知中央行政。'), OC)]
RT[MFR] = [CC(g('C', 'Frisian and Italian trade; Rhineland estates.', '弗里西亚与意大利贸易；莱茵兰庄园。'), g('C', 'Could not stop Vikings in Frisia or Saracens in Italy.', '无力阻止维京人侵弗里西亚与撒拉森人侵意大利。'), g('B', 'Carolingian schools (Prüm, Lyon); Lothair Gospels.', '加洛林学校（普吕姆、里昂）；《洛泰尔福音书》。'), TC,
              g('C', 'Imperial title over a divided realm.', '分裂之国上之帝号。'), OC)]
RT[LOT] = [CC(g('C', 'Rhineland and Meuse estates and trade.', '莱茵兰与默兹河庄园及贸易。'), g('C', 'Vikings raided Frisia unchecked.', '维京人侵扰弗里西亚而无阻。'), g('C', 'Monastic learning at Prüm and Metz.', '普吕姆与梅斯之修道院学术。'), TC,
              g('C', 'Royal power absorbed by the divorce dispute.', '王权为离婚之争所耗。'), OC)]
RT[ARL] = [
    CC(OC, g('C', 'Rudolph II won Italy (922) but lost it to Hugh.', '鲁道夫二世取意大利（922年），后失于于格。'), g('C', 'Saint-Maurice abbey; Romanesque beginnings.', '圣莫里斯修道院；罗马式建筑萌芽。'), TC, g('C', 'Royal power around Lake Geneva only.', '王权仅及日内瓦湖周边。'), OC),
    CC(OC, g('C', 'Expelled the Saracens of Fraxinetum (973) with Provence\'s counts.', '与普罗旺斯伯爵共逐弗拉克西内图姆之撒拉森人（973年）。'), g('B', 'Cluny\'s patrons; Queen Adelaide and Bertha.', '克吕尼之赞助者；阿德莱德王后与贝尔塔。'), TC,
       g('D', 'Counts and bishops ruled; Rudolph III gave counties away.', '伯爵与主教自治；鲁道夫三世分授伯领。'), OC)]
RT[CAT] = [
    CC(g('B', 'Inscribed gold staters; trade with Roman Gaul.', '铭文金币；与罗马高卢通商。'), g('C', 'Took Camulodunum from the Trinovantes for a time.', '一度自特里诺文特人取卡穆洛杜努姆。'), LEC, TC, g('C', 'Kings with co-rulers named on coins.', '钱币载有国王与共治者。'), OC),
    CC(g('B', 'Camulodunum mint and imports of wine, oil and tableware.', '卡穆洛杜努姆铸币，输入酒、油与餐具。'), g('B', 'Hegemony over south-east Britain; resisted Claudius (43).', '称霸不列颠东南；抵抗克劳狄（43年）。'), LEC, TC, g('C', 'A dynastic kingdom with tributaries (the Dobunni).', '有附庸（多布尼人）之世袭王国。'), OC)]
RT[ATR] = [
    CC(g('C', 'Coinage at Calleva in Roman style.', '卡莱瓦铸罗马式钱币。'), OC, LEC, TC, g('C', 'Kings of one house, at times two at once.', '同一家族之王，时有二王并立。'), OC),
    CC(g('C', 'Roman imports at Noviomagus; Calleva lost.', '诺维奥马古斯输入罗马商品；失卡莱瓦。'), g('D', 'Lost Calleva (c. 25) and the kingdom to the Catuvellauni.', '失卡莱瓦（约25年）并亡于卡图维劳尼人。'), LEC, TC, g('C', 'Kings recognised as rex by Rome.', '国王获罗马承认为rex。'), OC)]
RT[ARV] = [CC(g('C', 'Limited evidence; early coinage and the Limagne plain.', '证据有限；早期铸币与利马涅平原。'), g('B', 'Hegemony over client peoples; fielded a large army in 121 BCE.', '统领附属诸族；前121年集结大军。'), LEC, TC, g('C', 'Kings over a hierarchical confederation.', '国王统领层级联盟。'), OC)]
RT[SUE] = [CC(g('C', 'Twelve towns; limited evidence.', '十二城；证据有限。'), g('B', 'Galba led the Belgic league of 57 BCE.', '加尔巴统率前57年之比利其联军。'), LEC, TC, g('C', 'Kings sharing laws with the Remi.', '国王与雷米人共法律。'), OC)]
RT[AQU] = [
    CC(g('C', 'Roman estates and Toulouse; limited evidence.', '罗马庄园与图卢兹；证据有限。'), g('A', 'Beat the Umayyads at Toulouse (721), the first decisive check.', '于图卢兹击败倭马亚军（721年），首次决定性遏阻。'), OC, TC, g('C', 'Dukes over counts and Basques; Roman law kept.', '公爵统辖诸伯爵与巴斯克人；沿用罗马法。'), OC),
    CC(OC, g('B', 'Waiofar fought Pepin for eight years.', '韦法尔与丕平交战八年。'), OC, TC, g('C', 'Dukes kept the duchy through revolts and promises.', '公爵借反叛与信誓保全公国。'), g('D', 'War devastated Aquitaine (760–768).', '战争蹂躏阿基坦（760—768年）。'))]
RT[PRV] = [CC(OC, g('C', 'Girart repelled the Vikings and Charles the Bald (861).', '吉拉尔击退维京人与秃头查理（861年）。'), OC, TC, g('C', 'Rule by a regent for a sick boy king.', '摄政代患病之少年国王理政。'), OC)]
RT[LBU] = [
    CC(OC, g('D', 'Lost the north and Vienne (882).', '失北部与维埃纳（882年）。'), OC, TC, g('C', 'Kings elected by bishops and nobles.', '国王由主教与贵族推举。'), OC),
    CC(OC, g('C', 'Hugh fought for Italy; Saracens held Fraxinetum.', '于格争夺意大利；撒拉森人据弗拉克西内图姆。'), OC, TC, g('C', 'A regent ruling for a blind king.', '摄政代盲王理政。'), OC)]
RT[PRC] = [
    CC(OC, g('B', 'Expelled the Saracens of Fraxinetum (973).', '逐出弗拉克西内图姆之撒拉森人（973年）。'), OC, TC, g('C', 'Joint counts of the Bosonid lines.', '博索家族诸支共治。'), OC),
    CC(g('C', 'Marseille and Arles trade reviving.', '马赛与阿尔勒贸易复苏。'), OC, g('B', 'Saint-Victor of Marseille; Romanesque churches.', '马赛圣维克多修道院；罗马式教堂。'), TC, g('D', 'Shared counts and Toulouse\'s rival claim.', '诸伯爵分权，图卢兹争立。'), OC),
    CC(g('B', 'Marseille in the crusading and Levant trade.', '马赛参与十字军与黎凡特贸易。'), g('C', 'Baussenque wars won; Nice taken (1176).', '博氏战争获胜；取尼斯（1176年）。'), g('A', 'Troubadour lyric at the comital courts.', '伯爵宫廷之行吟诗人抒情诗。'), TC, g('B', 'Ramon Berenguer IV\'s bailiffs and Aix capital.', '拉蒙·贝伦格尔四世之执政官与艾克斯首府。'), OC),
    CC(g('B', 'Marseille and Avignon under the papacy.', '马赛与教廷治下之阿维尼翁。'), g('B', 'Base of Charles of Anjou\'s conquest of Sicily (1266).', '安茹的查理征服西西里（1266年）之基地。'), g('B', 'Papal Avignon\'s palace and Petrarch.', '教廷阿维尼翁之宫殿与彼特拉克。'), TC, g('B', 'Seneschal, inquests and comital accounts.', '总管、调查与伯爵账簿。'), g('D', 'Black Death (1348) killed perhaps half.', '黑死病（1348年）或致半数死亡。')),
    CC(g('C', 'Recovery after war and plague.', '战争与瘟疫后之恢复。'), g('D', 'Civil war of the Union of Aix; Nice lost (1388).', '艾克斯联盟之内战；失尼斯（1388年）。'), g('B', 'King René\'s court at Aix; Froment\'s Burning Bush.', '勒内宫廷于艾克斯；弗罗芒《燃烧的荆棘》。'), TC, g('C', 'Estates of Provence and absentee Angevin counts.', '普罗旺斯等级会议与远居之安茹伯爵。'), OC)]
RT[FCB] = [
    CC(g('C', 'Salins salt and Jura trade routes.', '萨兰盐业与汝拉商路。'), g('C', 'Lost the war for the duchy (1002–1005).', '争夺公国之战失利（1002—1005年）。'), OC, TC, g('C', 'Counts sharing power with great vassals.', '伯爵与大封臣分权。'), OC),
    CC(g('C', 'Salt of Salins.', '萨兰之盐。'), g('B', 'Renaud III held the county against Lothair III.', '雷诺三世抗洛泰尔三世保有伯国。'), OC, TC, g('C', 'Regency for the heiress Beatrice.', '为女继承人贝阿特丽斯摄政。'), OC)]
RT[DAU] = [
    CC(g('C', 'Alpine passes and pastoral valleys.', '阿尔卑斯山口与牧业河谷。'), OC, g('B', 'The Grande Chartreuse founded (1084).', '大沙特勒斯修道院创立（1084年）。'), TC, g('C', 'Counts gathering scattered counties.', '伯爵聚合分散之伯领。'), OC),
    CC(OC, OC, OC, TC, g('C', 'Beatrice ruled with three husbands.', '贝阿特丽斯与三任丈夫共治。'), OC),
    CC(g('C', 'Alpine silver and transit tolls.', '阿尔卑斯白银与过境税。'), g('C', 'Gained Embrun and Gap; war with Savoy began.', '取昂布兰与加普；与萨伏依之战开始。'), OC, TC, g('C', 'Limited evidence; comital household government.', '证据有限；伯爵家政式政府。'), OC),
    CC(g('C', 'Mines and fairs; Humbert II\'s debts.', '矿业与市集；安贝尔二世之债务。'), g('C', 'Long war with Savoy (1282–1334).', '与萨伏依之长期战争（1282—1334年）。'), g('B', 'University of Grenoble founded (1339).', '格勒诺布尔大学创立（1339年）。'), TC, g('B', 'Delphinal council and chambre des comptes.', '多菲御前会议与审计院。'), OC)]
RT[FOR] = [CC(OC, g('C', 'Small wars with Provence (c. 1190–1193).', '与普罗旺斯之小规模战争（约1190—1193年）。'), g('C', 'Troubadours at the court of Forcalquier.', '福卡尔基耶宫廷之行吟诗人。'), TC, g('C', 'Joint counts of one house.', '同一家族之共治伯爵。'), OC)]
RSRC = {BUR: W + ';' + TBU, SOI: W, FRA: W + ';' + TFR, FRI: W, MFR: W, LOT: W, ARL: W + ';' + TBU, CAT: W + ';' + BCUN, ATR: W + ';' + HFA,
        ARV: W + ';' + SMB, SUE: W, AQU: W + ';' + BCM, PRV: W + ';' + TBU, LBU: W + ';' + TBU, PRC: W + ';' + TPR, FCB: W + ';' + TBU, DAU: W + ';' + BDAU, FOR: W}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('phases:', {p: PH.get(p) for p in ALL_LEG})
print('adds:', ADDS, 'records:', XR)
