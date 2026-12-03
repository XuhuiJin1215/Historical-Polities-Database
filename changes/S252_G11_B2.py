"""S252 — S3-G11-B2: Macedon, Hellenistic Greece, Thrace, Illyria and Dacia (standards v1.58, R5 b; S250 screening). Ends Macedonia
(P00078) in 294 BCE and re-phases it; re-phases the Odrysian (P00090), Illyrian (P00097) and Dardanian (P00117) kingdoms and Dacia
(P00129); checks every legacy ruler row against the enwiki lists ("List of kings of Macedonia", "List of rulers of Thrace and Dacia",
"List of rulers of Illyria", "Dacia") with an independent source, a source on every row; adds the Antigonid kingdom (306–168), the
Kingdom of Lysimachus, the Kingdom of Epirus, the Aetolian and Achaean leagues (R5 b and the screening adds) and, as the tests
recommend, the Epirote League, Rhodes, Tylis, the kingdoms of Bardylis and of the Taulantii, Seuthes III's Odrysian kingdom and
Andriscus' Macedon; records Paeonia, the Getae under Dromichaetes, the Acarnanian and Euboean leagues, the Hellenistic Boeotian koinon
and the later Arcadian league; dated attributes, per-phase measures, events, flags (none attested), administrations (W10), crosswalk
(Cliopatria v0.21, cloned 2026-11-20) and ratings (rubric v2.1).
PROPOSED 2026-11-20 (S252); APPLIED 2026-11-20 with D1–D8 a (Xuhui: "All approved"). Report notes/sessions/2026-11-20-S252-G11-B2.md. Template: changes/S251_G11_B1.py.

W11 (revised S199): the script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Macedon 281–277: 'a' Ptolemy Keraunos (acclaimed king by Lysimachus' army at Lysimachia) and the kings the Macedonians chose
     during the Gallic invasion are the last phase of the Kingdom of Lysimachus (internal takeover, §3.1), which ends 277 when
     Antigonus II takes Macedon | 'b' the kingdom ends at Corupedium (281); Macedon 281–277 a polity of its own | 'c' ends 281;
     281–277 not counted (record).
  D2 Epirote League (233–167): 'a' added (a federal republic after the Aeacids, §3.1 R1) | 'b' recorded `i5_v3`.
  D3 Achaean strategoi: 'a' the 65 annual strategoi of the enwiki list (from 256/5) as head-of-state rows | 'b' no ruler rows (as the
     Boeotian League).
  D4 Rhodes: 'a' added, 408–357 and 323–43 BCE with a dependency gap (Carian, then Macedonian garrisons) | 'b' `filter`.
  D5 Illyrian kingdoms before the Ardiaei: 'a' the Kingdom of Bardylis (c. 393–358) and the Taulantian kingdom (c. 356–295) added |
     'b' both recorded `i4`.
  D6 Seuthes III: 'a' his Odrysian kingdom added, c. 330–295 (a new polity, S28) | 'b' recorded `i5_v3` (Lysimachus' vassal).
  D7 Andriscus: 'a' his Macedon added, 149–148 (I3: about one year) | 'b' recorded `i3`.
  D8 Hellenistic Boeotian koinon (316–171): 'a' recorded `i5_v3` | 'b' added.

Run from the repo root:  python changes/S252_G11_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S252')
DATE = '2026-11-20'
W = 'enwiki'
SE = 'reg.south_europe'
CLIO = 'cliopatria'
MAC, ODR, ILL, DAR, DAC = 'P00078', 'P00090', 'P00097', 'P00117', 'P00129'
ROM, REM, ACHM, SEL, SPA, BOE = 'P00089', 'P00142', 'P00085', 'P00106', 'P00058', 'P02100'
LEG = [MAC, ODR, ILL, DAR, DAC]
TAG = ('S3-G11-B2 (S252): ', 'S3-G11-B2（S252）：')

# ------------------------------------------------------------------ sources (2026-11-20)
BR_LYS, BR_AET, BR_ACH, LIV_ACH, EPI_S, WH_RHO, RANK, LIV_ILL, HAM_ILL, EBS_THR, LIV_KER, SEU_S, BR_DAC, UU_DYN = (
    'britannica_lysimachus', 'britannica_aetolian_league', 'britannica_achaean_league', 'livius_achaean_league', 'unrv_epirus',
    'worldhistory_rhodes', 'rankin_celts_tylis', 'livius_illyrians', 'hammond_kingdoms_illyria', 'ebsco_thrace', 'livius_ptolemy_keraunos',
    'livius_seuthes_iii', 'britannica_dacia', 'utrecht_hellenistic_dynasties')
for args in [
        (BR_LYS, 'Encyclopaedia Britannica, "Lysimachus" (read through a search extract, S252); with livius.org, "Lysimachus" (chronology)', 'https://www.britannica.com/biography/Lysimachus', DATE,
         'Satrap of Thrace from 323, proclaimed himself king (305/306); drove Demetrius out of Macedonia in 285 (Demetrius had taken it in 294); killed by Seleucus at Corupedium (281).'),
        (BR_AET, 'Encyclopaedia Britannica, "Aetolian League" (read through a search extract, S252)', 'https://www.britannica.com/topic/Aetolian-League', DATE,
         'A federal state of Aetolia, organised enough to negotiate with Athens in 367; Philip V sacked the federal capital Thermum (218); in 189 the Romans restricted the league to Aetolia proper and assumed control of its foreign relations.'),
        (BR_ACH, 'Encyclopaedia Britannica, "Achaean League" (read through a search extract, S252)', 'https://www.britannica.com/topic/Achaean-League', DATE,
         'The ten surviving Achaean cities renewed their alliance in 280; under Aratus of Sicyon the league admitted non-Achaean cities on equal terms; Sparta drafted in 192; Rome dissolved the league in 146.'),
        (LIV_ACH, 'livius.org, "Achaean League" (read through a search extract, S252); with worldhistory.org, "Achaean League" timeline', 'https://www.livius.org/articles/misc/achaean-league', DATE,
         'Aratus was strategos sixteen times between 245 and 213; the single strategos replaced the two in about 255; Mummius sacked Corinth in 146.'),
        (EPI_S, 'UNRV, "Epirus" and ancient-history-sites.com, "Rulers of Epirus" (read through search extracts, S252); with Justin 28.3 and Pausanias 4.35 on Deidamia', 'https://unrv.com/provinces/epirus.php', DATE,
         'The Molossian kings unified Epirus; Neoptolemus I\'s reign gives the earliest evidence of the Molossian koinon (370); after the murder of Deidamia (233/232) the tribes formed the Epirote League as a republic.'),
        (WH_RHO, 'worldhistory.org (M. Cartwright), "Rhodes"; Harvard CHS Research Bulletin, "The New Order of Time and Cult in Synoecized Poleis" (read through search extracts, S252)', 'https://www.worldhistory.org/Rhodes/', DATE,
         'Ialysus, Camirus and Lindus formed one state in 408/7 with the new capital Rhodes; the Carian satrap Mausolus garrisoned the island (357); Alexander installed a Macedonian garrison; Rhodes controlled the Peraea and islands, received Caria and Lycia after Apamea, and ended as a political power when Cassius took it (43).'),
        (RANK, 'D. Rankin, Celts and the Classical World (1996), p. 189, on Polybius 4.46 and 8.24 (read through a search extract, S252)', 'https://en.wikipedia.org/wiki/Cavarus', DATE,
         'Polybius: the Celts under Comontorius founded a kingdom at Tylis and took tribute from Byzantium; the Thracians destroyed it under its last king, Cavarus.'),
        (LIV_ILL, 'livius.org, "Illyrians" (read through a search extract, S252)', 'https://www.livius.org/articles/people/illyrians/', DATE,
         'In 393 Bardylis replaced the Macedonian king Amyntas III with a puppet; Alexander defeated Bardylis\' son Cleitus at Pellion (335); the Taulantian king Glaucias seized Apollonia and Epidamnus; Agron united several Illyrian tribes, his widow Teuta subdued Epirus and Acarnania (230).'),
        (HAM_ILL, 'N. G. L. Hammond, "The Kingdoms in Illyria circa 400–167 B.C.", Annual of the British School at Athens 61 (1966) (read through the Cambridge abstract, S252)', 'https://www.cambridge.org/core/journals/annual-of-the-british-school-at-athens/article/abs/kingdoms-in-illyria-circa-400167-bc/DCB830BC2199839545D261B6F8BE993D', DATE,
         'Separate Illyrian kingdoms rather than one: Bardylis\' kingdom, the Taulantii under Glaucias (who took the title king of the Illyrians), the Ardiaean kingdom of Agron and Teuta.'),
        (EBS_THR, 'EBSCO Research Starters, "Thrace (ancient world)"; Cambridge, "The founding rulers of the Odrysian kingdom – Teres and Sitalces" (read through search extracts, S252)', 'https://www.ebsco.com/research-starters/history/thrace-ancient-world', DATE,
         'The Odrysian kingdom under Teres I and Sitalces was the leading Thracian power; after Cotys I it split into three parts, and Philip II annexed Thrace (342).'),
        (LIV_KER, 'livius.org, "Ptolemy Keraunos" and "Corupedium" (read through search extracts, S252)', 'https://www.livius.org/articles/person/ptolemy-keraunos', DATE,
         'Keraunos murdered Seleucus (Babylonian king list: between 26 August and 24 September 281); the soldiers of Lysimachus and Seleucus accepted him as king of Thrace and Macedonia (281–279); after his death the Macedonians chose Meleager, then Antipater, then the nobleman Sosthenes.'),
        (SEU_S, 'livius.org, "Golyamata Kosmatka" (Seuthes III r. 331–c. 300); S. Lehmann, Seuthopolis. Der hellenisierte Herrscher Seuthes III. (ca. 330–295 v. Chr.) (2016) (read through search extracts, S252)', 'https://livius.org/articles/place/golyamata-kosmatka', DATE,
         'Seuthes III, king of the Odrysians c. 330/331–c. 295/300, founded Seuthopolis as his residence; his tomb at Golyamata Kosmatka.'),
        (BR_DAC, 'Encyclopaedia Britannica, "Dacia" and "Decebalus" (read through search extracts, S252); worldhistory.org, "Dacia"', 'https://www.britannica.com/place/Dacia', DATE,
         'Burebista unified and expanded the kingdom (about 60–50 BCE) and was assassinated soon after 44; the kingdom broke into four or five principalities until Decebalus (85/87–106); Trajan took Sarmizegetusa in 106.'),
        (UU_DYN, 'Utrecht University repository, "The Hellenistic Dynasties: Kings of Macedonia" (dynasty tables); worldhistory.org, "Argead Dynasty" (read through search extracts, S252)', 'https://dspace.library.uu.nl/bitstream/handle/1874/22154/dynasties.pdf', DATE,
         'Dated king lists of the Argead, Antipatrid and Antigonid kings (Archelaos 413–399, Orestes 399–397, Aëropos II 397–394, Amyntas II and Pausanias 394–393 …), used as the independent check of the Macedonian list.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    """A phase; short/long_ = (reason_en, reason_zh) for the Ph5 exceptions (the note opens with it)."""
    n = abs(int(e) - int(s))
    if n < 10:
        r = short or ('a mandatory boundary (Ph2)', '强制分界（Ph2）')
        nen, nzh = f'Short phase: {r[0]}. ' + nen, f'短阶段：{r[1]}。' + nzh
    if n > 150:
        r = long_ or ('no datable turning point in the period', '期间无可确定年代之转折')
        nen, nzh = f'Long phase: {r[0]}. ' + nen, f'长阶段：{r[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, sp, ep, cert, src, en, zh):
    return {'start': str(s), 'end': str(e), 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': TAG[0] + en, 'note_zh': TAG[1] + zh}
def SP2(s, e, sp, ep, cert, src, en, zh):
    return {'start': str(s), 'end': str(e), 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': en + ' (' + TAG[0].strip() + ')', 'note_zh': zh + '（' + TAG[1].rstrip('：') + '）'}
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=TAG[0] + en, note_zh=TAG[1] + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20; hand points where it gives none)
R_API = 'coordinates and QID from the English Wikipedia API (S252)'
R_HAND = 'hand point at the ancient site; QID from the English Wikipedia API (S252)'
d.set_term('places', 'place.aegai', lat='40.4817', lon='22.3194', wikidata='Q16963755', source=W, reason=R_HAND)
d.set_term('places', 'place.odrysa', lat='41.6769', lon='26.5556', source=W, reason='coordinates of Edirne (ancient Uscudama/Odrysa) from the English Wikipedia API; its QID stays on place.edirne (S252)')
d.set_term('places', 'place.skodra', lat='42.0683', lon='19.5126', wikidata='Q131638', source=W, reason=R_HAND)
d.set_term('places', 'place.scupi', lat='42.0166', lon='21.3921', wikidata='Q149203', source=W, reason=R_API)
d.set_term('places', 'place.sarmizegetusa_regia', lat='45.6219', lon='23.3093', wikidata='Q739802', source=W, reason=R_API)
for pid_, en, zh, nen, nzh, men, mzh, cc, lat, lon, q in [
        ('place.pella', 'Pella', '佩拉', 'Capital of Macedon from Archelaus (c. 400 BCE) and of the Antigonids (hand point; the API gives no coordinates)', '马其顿自阿尔凯劳斯（约前400年）起之都城，亦为安提柯王朝都城（手点；API未给坐标）', 'Pella', '佩拉', 'GRC', '40.7597', '22.5247', 'Q213679'),
        ('place.demetrias', 'Demetrias', '德米特里阿斯', 'Royal city founded by Demetrius I on the Gulf of Pagasae (c. 294 BCE), an Antigonid base', '德米特里一世于帕加塞湾所建之王城（约前294年），安提柯王朝据点', 'Volos', '沃洛斯', 'GRC', '39.3477', '22.9109', 'Q1150349'),
        ('place.lysimachia', 'Lysimachia', '利西马其亚', 'Capital founded by Lysimachus on the Thracian Chersonese (309 BCE) (hand point; the API gives no coordinates)', '利西马科斯于色雷斯克森尼索所建之都城（前309年）（手点；API未给坐标）', 'Bolayır', '博拉耶尔', 'TUR', '40.52', '26.77', 'Q517690'),
        ('place.passaron', 'Passaron', '帕萨隆', 'Molossian royal seat and capital of Epirus to 295 BCE (hand point; the API gives no coordinates)', '摩洛西亚王居，前295年以前伊庇鲁斯之都（手点；API未给坐标）', 'Gardiki (Ioannina)', '加尔季基（约阿尼纳）', 'GRC', '39.72', '20.83', 'Q2055889'),
        ('place.ambracia', 'Ambracia', '安布拉基亚', 'Capital of Epirus under Pyrrhus and his successors (295–c. 230 BCE)', '皮洛士及其后继者时伊庇鲁斯之都（前295—约前230年）', 'Arta', '阿尔塔', 'GRC', '39.158', '20.987', 'Q661559'),
        ('place.phoenice', 'Phoenice', '腓尼斯', 'Chief town of the Chaonians and capital of the Epirote League (hand point; the API gives no coordinates)', '卡奥尼亚人之首邑，伊庇鲁斯同盟之都（手点；API未给坐标）', 'Finiq', '菲尼克', 'ALB', '39.913', '20.056', 'Q781463'),
        ('place.thermon', 'Thermon', '忒尔蒙', 'Sanctuary of Apollo and meeting place of the Aetolian League', '阿波罗圣所，埃托利亚同盟集会之地', 'Thermo', '泰尔莫', 'GRC', '38.5594', '21.6681', 'Q38281115'),
        ('place.aegium', 'Aegium', '埃吉翁', 'Meeting place of the Achaean League', '亚该亚同盟集会之地', 'Aigio', '埃伊翁', 'GRC', '38.2506', '22.0811', 'Q212686'),
        ('place.rhodes', 'Rhodes', '罗得城', 'Capital of the synoecised Rhodian state (408/7 BCE) (hand point; the API gives no coordinates)', '罗得统合国家之都（前408/7年）（手点；API未给坐标）', 'Rhodes', '罗得', 'GRC', '36.434', '28.2176', 'Q188731'),
        ('place.tylis', 'Tylis', '提利斯', 'Capital of the Celtic kingdom in Thrace (c. 277–212 BCE)', '色雷斯凯尔特王国之都（约前277—前212年）', 'Tulovo', '图洛沃', 'BGR', '42.5833', '25.55', 'Q1286814'),
        ('place.seuthopolis', 'Seuthopolis', '修斯城', 'Residence founded by Seuthes III (c. 320 BCE), now under the Koprinka reservoir', '修斯三世所建之王居（约前320年），今没于科普林卡水库', 'Kazanlak', '卡赞勒克', 'BGR', '42.6181', '25.3056', 'Q1291235')]:
    d.add_term('places', id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('places', id='place.rhizon', en='Rhizon', zh='里宗', note_en='Residence of Agron and Teuta on the Bay of Kotor (hand point)', note_zh='阿格隆与特乌塔于科托尔湾之王居（手点）',
           modern_en='Risan', modern_zh='里桑', country='MNE', lat='42.5136', lon='18.6964', source=W)
d.add_term('titles', id='title.strategos', en='Strategos', zh='将军（斯特拉特戈斯）', gender='n',
           note_en='General; the annual chief magistrate of the Achaean and Aetolian leagues, also the style of Sosthenes in Macedon (279–277 BCE); kept untranslated (A.4)',
           note_zh='将军；亚该亚与埃托利亚同盟之年任最高长官，亦为索斯忒涅斯于马其顿之称号（前279—前277年）；保留原称（A.4）', source=W)
d.add_term('ethnic_groups', id='eth.balkan_celts', en='Balkan Celts', zh='巴尔干凯尔特人', parent='eth.celtic_peoples',
           note_en='The Celts who invaded the Balkans in 279 BCE and settled in Thrace (Tylis) and on the middle Danube (the Scordisci)', note_zh='前279年侵入巴尔干并定居色雷斯（提利斯）与多瑙河中游（斯科迪斯克人）之凯尔特人',
           level='people', source=W)
STR, BAS, KING, REG = 'title.strategos', 'title.basileus', 'title.king', 'title.regent'
MON, HOS, EFF, RGT = 'monarch', 'head_of_state', 'effective_ruler', 'regent'
C, PR, DI = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ 1. adds (tests in the report, §3; D1–D7 a)
NEWP = []
def ADD(fields, spans, phases, src, why):
    f = {'qualifier_en': '', 'qualifier_zh': '', 'lineage_id': '', 'region_id': SE, 'present_day_codes': 'GRC', 'founder_en': '', 'founder_zh': ''}
    f.update(fields)
    pid = d.add_polity(fields=f, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
    NEWP.append(pid)
    return pid

# ---- Antigonid kingdom (R5 b; screening C029)
W_ANT = W + ';' + UU_DYN + ';' + BR_LYS
ANT = ADD({'name_en': 'Antigonid kingdom', 'name_zh': '安提柯王国', 'evidence_tier': 'A', 'founder_en': 'Antigonus I Monophthalmus', 'founder_zh': '独眼安提柯一世',
           'present_day_codes': 'GRC;MKD;TUR'},
          [SP(-306, -168, 'exact', 'exact', 'certain', W_ANT, (
              'S250 C029; R5 b (standards v1.58). Antigonus I took the royal title with his son Demetrius after the naval victory at Salamis in Cyprus (306 BCE) '
              'and ruled Asia from the Hellespont to Syria until his death at Ipsus (301). Demetrius kept the fleet, Cyprus, Tyre and Sidon and the Greek garrisons, '
              'and in 294 killed Alexander V and was acclaimed king of the Macedonians: an outside king conquering Macedon (§3.1 R2), so Macedonia (P00078) ends there. '
              'Expelled from Macedon by Pyrrhus and Lysimachus (288), he fell into Seleucus\' hands (285) and died in captivity (283); his son Antigonus II held '
              'Corinth, Demetrias, Chalcis and the fleet throughout (no gap), defeated the Gauls at Lysimachia and won Macedon (277). Pyrrhus held the interior '
              '274–272 (phases of Epirus). Ends at Pydna (168): Perseus surrendered, and Rome divided Macedon into four republics (an administration, 167–148).'), (
              'S250 C029；R5 b（标准v1.58）。安提柯一世于其子德米特里在塞浦路斯萨拉米斯海战获胜后（前306年）与之同称王，统治自赫勒斯滂至叙利亚之亚洲，至前301年战死伊普苏斯。'
              '德米特里保有舰队、塞浦路斯、推罗、西顿及希腊诸城驻军，前294年杀亚历山大五世而为马其顿人拥立为王：外国君主征服马其顿（§3.1 R2），故马其顿（P00078）于此终止。'
              '前288年为皮洛士与利西马科斯逐出马其顿，前285年落入塞琉古之手，前283年死于囚中；其子安提柯二世始终据有科林斯、德米特里阿斯、哈尔基斯及舰队（不计中断），'
              '于利西马其亚击败高卢人并取得马其顿（前277年）。前274—前272年皮洛士据内陆（为伊庇鲁斯之阶段）。终于彼得那之役（前168年）：珀尔修斯投降，罗马分马其顿为四共和国（前167—前148年，属非政权领土）。'))],
          [P(-306, -294, 'Antigonus I and Demetrius I', '安提柯一世与德米特里一世',
             'From the royal title after Salamis (306): the Asian kingdom of Antigonus, the siege of Rhodes (305–304), the League of Corinth renewed (302), Ipsus (301), Demetrius\' fleet and Greek garrisons, until he took Macedon (294).',
             '自萨拉米斯海战后称王（前306年）起：安提柯之亚洲王国，围攻罗得（前305—前304年），复兴科林斯同盟（前302年），伊普苏斯之役（前301年），德米特里之舰队与希腊驻军，至其取马其顿（前294年）止。'),
           P(-294, -277, 'Demetrius in Macedon and Antigonus II in Greece', '德米特里据马其顿与安提柯二世据希腊',
             'From Demetrius\' acclamation as king of the Macedonians (294): Demetrias founded, the loss of Macedon (288), Demetrius\' Asian venture and captivity (285–283), Antigonus II holding Corinth and the fleet, until his victory at Lysimachia (277).',
             '自德米特里为马其顿人拥立为王（前294年）起：建德米特里阿斯，失马其顿（前288年），德米特里远征亚洲与被囚（前285—前283年），安提柯二世据科林斯与舰队，至其于利西马其亚获胜（前277年）止。'),
           P(-277, -221, 'Antigonus II to Antigonus III', '安提柯二世至安提柯三世',
             'From the victory at Lysimachia and the recovery of Macedon (277): Pyrrhus\' invasion (274–272), the Chremonidean War (267–261), Aratus\' capture of Acrocorinth (243), Demetrius II, Antigonus III\'s Hellenic alliance (224) and Sellasia (222), until Philip V\'s accession (221).',
             '自利西马其亚之胜与收复马其顿（前277年）起：皮洛士入侵（前274—前272年），克瑞摩尼德斯战争（前267—前261年），阿拉图斯夺取阿克罗科林斯（前243年），德米特里二世，安提柯三世之希腊同盟（前224年）与塞拉西亚之役（前222年），至腓力五世即位（前221年）止。'),
           P(-221, -197, 'Philip V to Cynoscephalae', '腓力五世至库诺斯克法莱',
             'From Philip V\'s accession (221): the Social War (220–217), the alliance with Hannibal and the First Macedonian War (214–205), the Aegean war with Rhodes and Pergamon, until Cynoscephalae (197).',
             '自腓力五世即位（前221年）起：同盟战争（前220—前217年），与汉尼拔结盟及第一次马其顿战争（前214—前205年），与罗得及帕加马之爱琴海战争，至库诺斯克法莱之役（前197年）止。'),
           P(-197, -168, 'From Cynoscephalae to Pydna', '库诺斯克法莱至彼得那',
             'From Cynoscephalae (197): Macedon confined to its own lands by the peace of 196, Philip\'s recovery of the mines and population, Perseus (179) and the Third Macedonian War, until Pydna (168).',
             '自库诺斯克法莱之役（前197年）起：前196年和约将马其顿限于本土，腓力恢复矿业与人口，珀尔修斯（前179年）与第三次马其顿战争，至彼得那之役（前168年）止。')],
          W_ANT, 'Antigonid kingdom 306–168 BCE (R5 b)')

# ---- Kingdom of Lysimachus (screening C030; D1 a)
W_LYS = W + ';' + BR_LYS + ';' + LIV_KER
LYS = ADD({'name_en': 'Kingdom of Lysimachus', 'name_zh': '利西马科斯王国', 'evidence_tier': 'A', 'founder_en': 'Lysimachus', 'founder_zh': '利西马科斯',
           'present_day_codes': 'TUR;BGR;GRC'},
          [SP(-306, -277, 'exact', 'exact', 'probable', W_LYS, (
              'S250 C030 (a polity under any R5 option). Lysimachus, satrap of Thrace from 323 BCE, took the royal title with the other Successors (306/305), '
              'built Lysimachia on the Chersonese (309) as his capital, won western Asia Minor at Ipsus (301), shared Macedon with Pyrrhus (288) and held all of it '
              'from 285, until Seleucus killed him at Corupedium (February 281). D1 a: Seleucus never reached Europe; Ptolemy Keraunos, an officer at Lysimachus\' '
              'court, murdered him near Lysimachia (August/September 281) and was acclaimed king by the army there, holding Thrace and Macedon with the institutions '
              'of the kingdom (an internal takeover, §3.1: a phase). After Keraunos fell to the Gauls (early 279) the Macedonians chose Meleager and Antipater Etesias, '
              'and then the strategos Sosthenes led them until his death. Ends 277: Antigonus II defeated the Gauls at Lysimachia and took Macedon. Under D1 b the '
              'kingdom ends 281 and Macedon 281–277 is a polity of its own; under D1 c those years are recorded only.'), (
              'S250 C030（R5任一选项下均为政权）。利西马科斯自前323年为色雷斯总督，与诸继业者同称王（前306/305年），于克森尼索筑利西马其亚为都（前309年），伊普苏斯之役（前301年）后得小亚细亚西部，'
              '前288年与皮洛士分马其顿，前285年起独据全境，至前281年2月战死于库鲁佩狄昂。D1 a：塞琉古未及欧洲；利西马科斯宫廷之将托勒密·科劳诺斯于利西马其亚附近杀之（前281年8—9月），'
              '为当地军队拥立为王，以王国原有之制度据有色雷斯与马其顿（内部夺权，§3.1：为阶段）。科劳诺斯于前279年初败死于高卢人后，马其顿人先后推墨勒阿格罗斯与安提帕特·埃特西亚斯，'
              '再由将军索斯忒涅斯统领至其卒。前277年终：安提柯二世于利西马其亚击败高卢人并取得马其顿。依D1 b王国止于前281年，前281—前277年之马其顿另为一政权；依D1 c此数年仅作记录。'))],
          [P(-306, -281, 'Reign of Lysimachus', '利西马科斯统治时期',
             'From the royal title (306): Lysimachia founded (309) earlier, the war with Seuthes III and the Getae, Asia Minor won at Ipsus (301), Dromichaetes\' capture of the king (292), Macedon shared (288) and taken (285), until Corupedium (281).',
             '自称王（前306年）起：此前已建利西马其亚（前309年），与修斯三世及盖塔人之战，伊普苏斯之役后得小亚细亚（前301年），德罗米凯特斯俘王（前292年），分得（前288年）并独据马其顿（前285年），至库鲁佩狄昂之役（前281年）止。'),
           P(-281, -277, 'Ptolemy Keraunos and the Gallic invasion', '托勒密·科劳诺斯与高卢入侵',
             'From Keraunos\' acclamation at Lysimachia (281): his war with Antigonus II, the Gallic invasion and his death (279), Meleager, Antipater Etesias and the strategos Sosthenes, until Antigonus II won Macedon at Lysimachia (277).',
             '自科劳诺斯于利西马其亚受拥立（前281年）起：其与安提柯二世之战，高卢入侵与其战死（前279年），墨勒阿格罗斯、安提帕特·埃特西亚斯与将军索斯忒涅斯，至安提柯二世于利西马其亚取得马其顿（前277年）止。',
             short=('a change of ruling house inside the polity (Ph2 b, D1 a)', '政权内部统治家族改变（Ph2 b，D1 a）'))],
          W_LYS, 'Kingdom of Lysimachus 306–277 BCE (D1 a)')

# ---- Kingdom of Epirus (screening C024)
W_EPI = W + ';' + EPI_S
EPI = ADD({'name_en': 'Kingdom of Epirus', 'name_zh': '伊庇鲁斯王国', 'evidence_tier': 'A', 'wikidata': 'Q11266977', 'enwiki': 'Epirus (ancient state)',
           'founder_en': 'Neoptolemus I', 'founder_zh': '涅俄普托勒摩斯一世', 'present_day_codes': 'GRC;ALB'},
          [SP(-370, -233, 'circa', 'exact', 'probable', W_EPI, (
              'S250 C024. Dated from the first centralised state in Epirus: the earliest decrees of the Molossian koinon under King Neoptolemus I (370–368 BCE), '
              'whose house, the Aeacids, extended its rule over the Thesprotians and Chaonians. The earlier Molossian kings (Admetus, 5th century; Tharrhypas, to c. 392; '
              'Alcetas I, c. 390–370) ruled one tribe among several. From the death of Alexander I in Italy (331) the state appears as "Epirus", with a common coinage of '
              'the Epirotes and Passaron, then Ambracia (295), as capital. Cassander backed the Epirotes who expelled Aeacides (317) and sent a governor; the Aeacid '
              'Neoptolemus II reigned meanwhile (not cut: under five years and the line continued). Pyrrhus\' years as king of Macedon (288–284, 274–272) are phases '
              '(R5 b). Ends 233 with the murder of Queen Deidamia, the last Aeacid: the Epirotes set up a federal republic (§3.1 R1; the Epirote League, D2 a).'), (
              'S250 C024。自伊庇鲁斯首个集权国家起算：涅俄普托勒摩斯一世在位时摩洛西亚共同体之最早法令（前370—前368年），其家族埃阿喀得斯家族将统治扩及塞斯普罗提亚人与卡奥尼亚人。'
              '此前之摩洛西亚诸王（5世纪之阿德墨托斯、约前392年以前之塔律帕斯、约前390—前370年之阿尔凯塔斯一世）仅统治诸部之一。自亚历山大一世殁于意大利（前331年）起，国家以“伊庇鲁斯”之名出现，'
              '铸伊庇鲁斯人共同钱币，先以帕萨隆、后以安布拉基亚（前295年）为都。卡山德支持伊庇鲁斯人逐埃阿喀得斯（前317年）并派总督；其间埃阿喀得斯家族之涅俄普托勒摩斯二世在位（不计中断：不足五年且王统延续）。'
              '皮洛士兼为马其顿王之年（前288—前284年、前274—前272年）为阶段（R5 b）。前233年终于末代埃阿喀得斯戴达米亚女王遇害：伊庇鲁斯人建立联邦共和国（§3.1 R1；伊庇鲁斯同盟，D2 a）。'))],
          [P(-370, -307, 'Molossian kings before Pyrrhus', '皮洛士以前之摩洛西亚诸王',
             'From the first Molossian decrees under Neoptolemus I (370): Arybbas, the marriage of Olympias to Philip II (357), Alexander I\'s Italian expedition and death (331), Aeacides and Cassander\'s interventions, until Glaukias placed Pyrrhus on the throne (307).',
             '自涅俄普托勒摩斯一世时之首批摩洛西亚法令（前370年）起：阿里巴斯，奥林匹娅斯嫁腓力二世（前357年），亚历山大一世远征意大利并殁（前331年），埃阿喀得斯与卡山德之干预，至格劳基亚斯立皮洛士为王（前307年）止。'),
           P(-307, -288, 'Pyrrhus and Neoptolemus II', '皮洛士与涅俄普托勒摩斯二世',
             'From Pyrrhus\' first reign (307): his expulsion and Neoptolemus II (302), Ipsus and Pyrrhus at Ptolemy\'s court, his return and the killing of Neoptolemus (297), Ambracia the capital and Corcyra (295), until his invasion of Macedon (288).',
             '自皮洛士首次在位（前307年）起：其被逐与涅俄普托勒摩斯二世（前302年），伊普苏斯之役与皮洛士居托勒密宫廷，其归国并杀涅俄普托勒摩斯（前297年），以安布拉基亚为都并得科西拉（前295年），至其入侵马其顿（前288年）止。'),
           P(-288, -284, 'Pyrrhus king of Macedon', '皮洛士兼马其顿王',
             'From the partition of Macedon with Lysimachus (288): Pyrrhus king of the western half of Macedon and Thessaly, until Lysimachus expelled him (284).',
             '自与利西马科斯分马其顿（前288年）起：皮洛士为马其顿西半部与色萨利之王，至为利西马科斯所逐（前284年）止。',
             short=('Pyrrhus\' years as king of Macedon are a phase by the R5 b decision (v1.58)', '依R5 b之决定（v1.58），皮洛士兼马其顿王之年为阶段')),
           P(-284, -274, 'Pyrrhus in Italy and Sicily', '皮洛士在意大利与西西里',
             'From the loss of Macedon (284): the call of Tarentum, the Pyrrhic War against Rome (280–275) with Heraclea and Asculum, the Sicilian campaign against Carthage (278–276), until his return and invasion of Macedon (274).',
             '自失马其顿（前284年）起：应塔兰托之请，对罗马之皮洛士战争（前280—前275年）与赫拉克利亚及阿斯库路姆之役，对迦太基之西西里战役（前278—前276年），至其归国并入侵马其顿（前274年）止。'),
           P(-274, -272, 'Pyrrhus\' second Macedonian kingship', '皮洛士再兼马其顿王',
             'From his victory over Antigonus II (274): Pyrrhus king in Thessaly and the Macedonian interior, his Gauls plundering the royal tombs at Aegae, the attack on Sparta, until his death at Argos (272).',
             '自击败安提柯二世（前274年）起：皮洛士为色萨利与马其顿内陆之王，其高卢佣兵劫掠艾加伊王陵，进攻斯巴达，至其战死阿尔戈斯（前272年）止。',
             short=('Pyrrhus\' years as king of Macedon are a phase by the R5 b decision (v1.58)', '依R5 b之决定（v1.58），皮洛士兼马其顿王之年为阶段')),
           P(-272, -233, 'Alexander II and the last Aeacids', '亚历山大二世与末代埃阿喀得斯家族',
             'From Pyrrhus\' death (272): Alexander II\'s war in Macedon (262), the regency of Olympias II, Pyrrhus II, Ptolemy and Pyrrhus III, the loss of Ambracia\'s hinterland to the Aetolians, until the murder of Deidamia (233).',
             '自皮洛士之死（前272年）起：亚历山大二世进兵马其顿（前262年），奥林匹娅斯二世摄政，皮洛士二世、托勒密与皮洛士三世，安布拉基亚腹地失于埃托利亚人，至戴达米亚遇害（前233年）止。')],
          W_EPI, 'Kingdom of Epirus c. 370–233 BCE')

# ---- Epirote League (D2 a; screening C024)
EPL = ADD({'name_en': 'Epirote League', 'name_zh': '伊庇鲁斯同盟', 'evidence_tier': 'A', 'wikidata': 'Q3240682', 'enwiki': 'Epirote League', 'present_day_codes': 'ALB;GRC'},
          [SP(-233, -167, 'exact', 'exact', 'probable', W_EPI, (
              'S250 C024; D2 a. After the murder of Deidamia (233 BCE) the Molossians, Thesprotians and Chaonians formed a federal republic, the koinon of the Epirotes, '
              'with a synedrion, strategoi and a common coinage, its capital at Phoenice; western Acarnania broke away and the Aetolians took Ambracia (§3.1 R1, a new '
              'state form). It allied with Teuta after the Illyrians took Phoenice (230), joined Antigonus III\'s Hellenic alliance (224) as a member that kept its own '
              'decisions, hosted the Peace of Phoenice (205) and stayed neutral in the first two Macedonian wars (I5 v1.12: standing institutions acting for the members). '
              'Ends 167: the league split in the Third Macedonian War and Aemilius Paullus sacked seventy Molossian towns and enslaved 150,000 Epirotes. Under D2 b recorded `i5_v3`.'), (
              'S250 C024；D2 a。戴达米亚遇害（前233年）后，摩洛西亚人、塞斯普罗提亚人与卡奥尼亚人组成联邦共和国即伊庇鲁斯人共同体，设议事会、将军与共同钱币，以腓尼斯为都；'
              '阿卡纳尼亚西部脱离，埃托利亚人取安布拉基亚（§3.1 R1，新国体）。伊利里亚人陷腓尼斯后（前230年）与特乌塔结盟，前224年加入安提柯三世之希腊同盟而仍自行决策，'
              '前205年主持腓尼斯和约，于前两次马其顿战争保持中立（I5 v1.12：设有代表成员行事之常设机构）。前167年终：第三次马其顿战争中同盟分裂，埃米利乌斯·保卢斯洗劫摩洛西亚七十城、'
              '掳伊庇鲁斯人十五万为奴。依D2 b录为`i5_v3`。'))],
          [P(-233, -205, 'Republic of the Epirotes', '伊庇鲁斯人共和国',
             'From the end of the monarchy (233): the federal synedrion at Phoenice, the Illyrian capture of Phoenice and the alliance with Teuta (230), the Hellenic alliance (224), the Social War, until the Peace of Phoenice (205).',
             '自君主制终结（前233年）起：腓尼斯之联邦议事会，伊利里亚人陷腓尼斯与同特乌塔结盟（前230年），希腊同盟（前224年），同盟战争，至腓尼斯和约（前205年）止。'),
           P(-205, -167, 'From the Peace of Phoenice', '腓尼斯和约以后',
             'From the Peace of Phoenice (205): neutrality between Rome and Macedon, the split of the Molossians from the Chaonians and Thesprotians in the Third Macedonian War, until the Roman sack of Epirus (167).',
             '自腓尼斯和约（前205年）起：周旋于罗马与马其顿之间而守中立，第三次马其顿战争中摩洛西亚人与卡奥尼亚人、塞斯普罗提亚人分裂，至罗马洗劫伊庇鲁斯（前167年）止。')],
          W_EPI, 'Epirote League 233–167 BCE (D2 a)')

# ---- Aetolian League (screening C031)
W_AET = W + ';' + BR_AET
AET = ADD({'name_en': 'Aetolian League', 'name_zh': '埃托利亚同盟', 'evidence_tier': 'A', 'wikidata': 'Q245273', 'enwiki': 'Aetolian League'},
          [SP(-323, -189, 'exact', 'exact', 'probable', W_AET, (
              'S250 C031; a federal state under I5 v1.12 (the Greek-poleis row of the I6 table). The Aetolian koinon negotiated with Athens as early as 367 BCE and '
              'received Naupactus from Philip II (338), but its foundation date is uncertain and it broke up after 335; dated from its first well-attested war as one '
              'state, the Lamian War against Antipater (323–322, Diodorus 18.9), after which it kept its own war and treaties throughout the Successor wars. It held '
              'Delphi from about 301 to 191, led the defence of Greece against the Gauls (279) and grew by sympoliteia over central Greece, meeting twice a year at '
              'Thermon under an annual strategos. Ends 189: the treaty with Rome confined it to Aetolia, bound it to uphold "the majesty of the Roman people" and to have '
              'Rome\'s friends and enemies (Polybius 21.32; I2 T1). No ruler rows: the strategoi are known only in part.'), (
              'S250 C031；依I5 v1.12为联邦国家（I6表之希腊城邦行）。埃托利亚共同体早于前367年已与雅典交涉，前338年得腓力二世所授之瑙帕克托斯，然其建立年代不明，且于前335年后解体；'
              '兹自其作为一国之首场确凿战争即对安提帕特之拉米亚战争（前323—前322年，狄奥多罗斯18.9）起算，其后于继业者战争中始终自行和战。约前301至前191年据德尔斐，'
              '前279年领导希腊抵御高卢人，以联邦公民权扩及希腊中部，每年两次集会于忒尔蒙，由年任将军统领。前189年终：与罗马之和约将其限于埃托利亚本土，令其“维护罗马人民之尊严”'
              '并以罗马之友敌为友敌（波利比乌斯21.32；I2 T1）。不录统治者：将军名录仅存部分。'))],
          [P(-323, -220, 'From the Lamian War to the Social War', '拉米亚战争至同盟战争',
             'From the Lamian War (323): war against Cassander and Demetrius, Delphi held (c. 301), victory over the Gauls (279), expansion over Phocis, Locris, Doris and Achaia Phthiotis and alliances in Arcadia and Crete, until the Social War (220).',
             '自拉米亚战争（前323年）起：对卡山德与德米特里之战，据德尔斐（约前301年），击败高卢人（前279年），扩及福基斯、洛克里斯、多里斯与弗提奥蒂斯亚该亚并结盟于阿卡迪亚与克里特，至同盟战争（前220年）止。'),
           P(-220, -189, 'Social War and the Roman wars', '同盟战争与罗马诸战',
             'From the Social War against Philip V and the Achaeans (220–217): alliance with Rome in the First and Second Macedonian Wars, Cynoscephalae (197), the call to Antiochus III and the Aetolian War (192–189), until the treaty with Rome (189).',
             '自对腓力五世与亚该亚人之同盟战争（前220—前217年）起：于第一、二次马其顿战争与罗马结盟，库诺斯克法莱之役（前197年），延请安条克三世与埃托利亚战争（前192—前189年），至与罗马之和约（前189年）止。')],
          W_AET, 'Aetolian League 323–189 BCE')

# ---- Achaean League (screening C033; strategoi rows D3 a)
W_ACH = W + ';' + BR_ACH + ';' + LIV_ACH
ACH = ADD({'name_en': 'Achaean League', 'name_zh': '亚该亚同盟', 'evidence_tier': 'A', 'wikidata': 'Q244796', 'enwiki': 'Achaean League'},
          [SP(-280, -146, 'exact', 'exact', 'certain', W_ACH, (
              'S250 C033; a federal state under I5 v1.12. Dyme, Patrae, Pharae and Tritaea renewed the Achaean koinon in 281/0 BCE; Aegium (275) and the other Achaean '
              'cities followed. Two strategoi led it until about 255, then one, elected yearly, with a council, an assembly (synodos) and common coinage, weights and '
              'courts; Polybius describes it as one state making war and treaties for all. Aratus brought in Sicyon (251) and took Acrocorinth (243); Megalopolis (235) '
              'and Argos (229) joined. The first league of the 5th–4th centuries, dormant under Macedonian garrisons and tyrants after about 294, is noted, not counted. '
              'The alliance with Rome (198) was a treaty between equals (a limit, not I2 T1). Ends 146: Rome dissolved the league after Mummius\' victory and sacked Corinth; '
              'a smaller league under Rome is not a polity.'), (
              'S250 C033；依I5 v1.12为联邦国家。前281/0年迪墨、帕特雷、法赖与特里泰亚重建亚该亚共同体；埃吉翁（前275年）及其余亚该亚城市相继加入。约前255年以前由两名将军领导，其后为年选一名，'
              '另设议事会、公民大会与共同钱币、度量衡及法庭；波利比乌斯称其为代全体和战之一国。阿拉图斯引西锡安入盟（前251年）并夺阿克罗科林斯（前243年）；大城（前235年）与阿尔戈斯（前229年）加入。'
              '5—4世纪之第一同盟于约前294年后在马其顿驻军与僭主下沉寂，另注，不计。前198年与罗马之同盟为平等条约（属限制，非I2 T1）。前146年终：穆米乌斯获胜后罗马解散同盟并洗劫科林斯；其后罗马治下之小同盟不收录。'))],
          [P(-280, -251, 'Refounded league of the Achaean cities', '亚该亚诸城重建之同盟',
             'From the refoundation by Dyme, Patrae, Pharae and Tritaea (280): Aegium joins (275), the expulsion of tyrants and garrisons from the Achaean cities, the single strategos (c. 255), until Aratus brought Sicyon into the league (251).',
             '自迪墨、帕特雷、法赖与特里泰亚重建同盟（前280年）起：埃吉翁加入（前275年），驱逐亚该亚诸城之僭主与驻军，设一名将军（约前255年），至阿拉图斯引西锡安入盟（前251年）止。'),
           P(-251, -198, 'The league of Aratus', '阿拉图斯之同盟',
             'From Sicyon\'s entry (251): Acrocorinth taken (243), Megalopolis and Argos joining, the Cleomenean War and the alliance with Antigonus III (224), Sellasia (222), the Social War, until the league joined Rome (198).',
             '自西锡安入盟（前251年）起：夺阿克罗科林斯（前243年），大城与阿尔戈斯加入，克里昂米尼战争与同安提柯三世结盟（前224年），塞拉西亚之役（前222年），同盟战争，至同盟加入罗马一方（前198年）止。'),
           P(-198, -146, 'Roman alliance and the whole Peloponnese', '与罗马结盟及全伯罗奔尼撒',
             'From the alliance with Rome (198): Philopoemen, Sparta (192), Elis and Messenia enrolled, the hostages of 167 with Polybius, until the Achaean War and Corinth (146).',
             '自与罗马结盟（前198年）起：菲洛波门，斯巴达（前192年）、埃利斯与美塞尼亚入盟，前167年之人质含波利比乌斯，至亚该亚战争与科林斯之陷（前146年）止。')],
          W_ACH, 'Achaean League 280–146 BCE')

# ---- Rhodes (D4 a; screening C019)
W_RHO = W + ';' + WH_RHO
RHO = ADD({'name_en': 'Rhodes', 'name_zh': '罗得', 'qualifier_en': 'ancient republic', 'qualifier_zh': '古代共和国', 'evidence_tier': 'A'},
          [SP(-408, -357, 'exact', 'exact', 'probable', W_RHO, (
              'S250 C019; D4 a. Greek poleis count by F3 alone (I6): in 408/7 BCE Ialysus, Camirus and Lindus united in one polis with a new capital, Rhodes, which held '
              'the whole island with its dependent islets and soon a mainland territory in Caria (the Peraea) for well over 25 years. Democracy from 395; a member of the '
              'Second Athenian League (378) and of the revolt against it (357). Ends 357: Mausolus of Caria installed an oligarchy and a garrison. Under D4 b recorded `filter`.'), (
              'S250 C019；D4 a。希腊城邦仅以F3计（I6）：前408/7年伊阿吕索斯、卡米罗斯与林多斯合为一城邦，新建都城罗得，据有全岛及附属小岛，并旋即领有卡里亚大陆之地（佩赖亚）远逾25年。'
              '前395年起行民主；前378年加入第二次雅典同盟，前357年参与反叛该同盟。前357年终：卡里亚之摩索拉斯扶立寡头并驻军。依D4 b录为`filter`。')),
           SP2(-323, -43, 'exact', 'exact', 'probable', W_RHO, (
              'After a dependency gap (357–323: Carian oligarchy and garrison under Mausolus and Artemisia, Persian rule from about 340, a Macedonian garrison from 332), '
              'the Rhodians expelled the Macedonian garrison on Alexander\'s death (323). The city kept its own council and magistrates throughout the gap, so the '
              'republic continues (§3.3a). It withstood Demetrius\' siege (305–304), led the Second Nesiotic League, kept the Peraea and the Dodecanese islands, ruled '
              'Lycia and Caria south of the Maeander from the Peace of Apamea (188) until Rome freed them (167) and made Delos a free port. The alliance of 164, to have '
              'Rome\'s friends and enemies, limited its foreign policy without giving Rome its war and treaties (it fought Crete in 155–153 and Mithridates in 88; I2 '
              'limits, not T1). Ends 43: Cassius took and sacked the city; under Augustus Rhodes was a free city of the empire.'), (
              '经依附中断（前357—前323年：摩索拉斯与阿尔忒弥西亚治下之卡里亚寡头与驻军，约前340年起归波斯，前332年起马其顿驻军）后，罗得人于亚历山大死时（前323年）逐马其顿驻军。'
              '中断期间该城始终保有自身之议事会与官员，故共和国延续（§3.3a）。其抵御德米特里之围（前305—前304年），领导第二次岛屿同盟，据佩赖亚与多德卡尼斯诸岛，'
              '自阿帕米亚和约（前188年）至罗马使之独立（前167年）统治吕基亚与迈安德河以南之卡里亚，罗马并以提洛为自由港。前164年以罗马之友敌为友敌之同盟限制其外交，而未将和战之权交予罗马'
              '（其于前155—前153年与克里特作战，前88年抗米特里达梯；属I2之限制，非T1）。前43年终：卡西乌斯攻陷并洗劫该城；奥古斯都时罗得为帝国之自由城市。'))],
          [P(-408, -357, 'Synoecised Rhodian state', '罗得统合国家',
             'From the synoecism and the founding of the city of Rhodes (408/7): the Hippodamian city, democracy (395), the Second Athenian League and the Social War, until Mausolus\' garrison (357).',
             '自统合与建罗得城（前408/7年）起：希波达莫斯式城市，民主制（前395年），第二次雅典同盟与同盟战争，至摩索拉斯驻军（前357年）止。'),
           P(-323, -188, 'Hellenistic naval republic', '希腊化时代之海上共和国',
             'From the expulsion of the Macedonian garrison (323): the siege by Demetrius and the Colossus (305–280), the grain trade and the anti-piracy fleet, the war with Byzantium (220) and Philip V (201), until the Peace of Apamea (188).',
             '自逐马其顿驻军（前323年）起：德米特里之围与太阳神巨像（前305—前280年），谷物贸易与靖海舰队，与拜占庭（前220年）及腓力五世（前201年）之战，至阿帕米亚和约（前188年）止。'),
           P(-188, -168, 'Rhodes in Lycia and Caria', '罗得统治吕基亚与卡里亚',
             'From the Peace of Apamea (188): Lycia and southern Caria under Rhodes, the Lycian revolts, the neutrality in the Third Macedonian War, until Rome freed Lycia and Caria (168).',
             '自阿帕米亚和约（前188年）起：吕基亚与卡里亚南部归罗得，吕基亚人起事，于第三次马其顿战争中守中立，至罗马使吕基亚与卡里亚独立（前168年）止。'),
           P(-168, -43, 'After the loss of Lycia and Caria', '失吕基亚与卡里亚以后',
             'From the loss of the mainland provinces (168): Delos a free port, the alliance with Rome (164), the Cretan War (155–153), the siege by Mithridates (88), the schools of Posidonius and Molon, until Cassius took the city (43).',
             '自失大陆诸省（前168年）起：提洛成为自由港，与罗马结盟（前164年），克里特战争（前155—前153年），米特里达梯之围（前88年），波西多尼乌斯与莫隆之学校，至卡西乌斯陷城（前43年）止。')],
          W_RHO, 'Rhodes 408–357 and 323–43 BCE (D4 a)')

# ---- Tylis (screening C027; added without a switch: two named kings in Polybius, about 65 years)
W_TYL = W + ';' + RANK
TYL = ADD({'name_en': 'Tylis', 'name_zh': '提利斯', 'qualifier_en': 'Celtic kingdom', 'qualifier_zh': '凯尔特王国', 'evidence_tier': 'A', 'founder_en': 'Comontorius', 'founder_zh': '科蒙托里乌斯',
           'present_day_codes': 'BGR'},
          [SP(-277, -212, 'circa', 'circa', 'probable', W_TYL, (
              'S250 C027. Celts of the invasion of 279 BCE, defeated by Antigonus II at Lysimachia (277), settled in eastern Thrace and founded a kingdom with its capital at '
              'Tylis near the eastern Haemus under Comontorius; it took a yearly tribute from Byzantium (rising to 80 talents, Polybius 4.46) and from the Thracian coast. '
              'Two kings are named by Polybius (Comontorius, Cavarus); Orsoaltius and Cersibaulus are known only from coins, their order uncertain (not entered). Ends '
              'c. 212: the Thracians rose and destroyed the kingdom under Cavarus. Tested and added without a switch: a contemporary historian, two successive kings and '
              'about 65 years.'), (
              'S250 C027。前279年入侵之凯尔特人于利西马其亚为安提柯二世所败（前277年），定居色雷斯东部，在科蒙托里乌斯率领下建国，以哈伊莫斯山东端附近之提利斯为都；向拜占庭年征贡赋'
              '（增至八十塔兰特，波利比乌斯4.46）并及色雷斯沿岸。波利比乌斯载二王（科蒙托里乌斯、卡瓦鲁斯）；奥尔索阿尔提乌斯与刻尔西鲍卢斯仅见于钱币，先后不明（不录）。约前212年终：'
              '色雷斯人起事，于卡瓦鲁斯时灭其国。经检验，无需开关而增：有同时代史家记载、二王相继、约65年。'))],
          [P(-277, -212, 'Celtic kingdom of Tylis', '提利斯凯尔特王国',
             'From the settlement after Lysimachia (277): the tribute of Byzantium, Cavarus\' mediation between Byzantium and Rhodes (220), until the Thracian rising destroyed the kingdom (c. 212).',
             '自利西马其亚之役后定居（前277年）起：拜占庭之贡赋，卡瓦鲁斯调停拜占庭与罗得（前220年），至色雷斯人起事灭国（约前212年）止。')],
          W_TYL, 'Celtic kingdom of Tylis c. 277–212 BCE')

# ---- Illyrian kingdoms before the Ardiaei (D5 a; screening C022)
W_IL = W + ';' + LIV_ILL + ';' + HAM_ILL
BAR = ADD({'name_en': 'Kingdom of Bardylis', 'name_zh': '巴尔迪利斯王国', 'evidence_tier': 'A', 'founder_en': 'Bardylis', 'founder_zh': '巴尔迪利斯', 'present_day_codes': 'ALB;MKD'},
          [SP(-393, -358, 'circa', 'exact', 'probable', W_IL, (
              'S250 C022; D5 a. Bardylis founded the first attested Illyrian dynasty, most likely centred in Dassaretis by Lake Ohrid (a Dardanian location is an older '
              'reading, not supported by the sources). He united the southern Illyrian tribes, defeated the Macedonians in 393, 372 and 359, set up Argaeus II as a puppet '
              'king in Macedon (393), took tribute from Amyntas III, held Upper Macedonia and Lynkestis and raided Epirus with Dionysius of Syracuse. Ends 358: Philip II '
              'defeated and killed him and annexed the land to Lake Ohrid. His son Cleitus ruled a dependency of Macedon from 349 and revolted in 335 (noted). Under D5 b recorded `i4`.'), (
              'S250 C022；D5 a。巴尔迪利斯建立首个可考之伊利里亚王朝，中心多半在奥赫里德湖畔之达萨雷提斯（达达尼亚之说为旧说，无史料支持）。其统一南伊利里亚诸部，于前393、前372与前359年击败马其顿人，'
              '于马其顿立阿尔盖乌斯二世为傀儡王（前393年），向阿敏塔斯三世征贡，据上马其顿与林刻斯提斯，并与叙拉古之狄奥尼修斯同掠伊庇鲁斯。前358年终：腓力二世败而杀之，并吞并至奥赫里德湖之地。'
              '其子克莱图斯自前349年统治马其顿之附庸，前335年反叛（另注）。依D5 b录为`i4`。'))],
          [P(-393, -358, 'Reign of Bardylis', '巴尔迪利斯统治时期',
             'From the victory over Amyntas III (393): Argaeus II set up in Macedon, the raids on Epirus, the defeat and death of Perdiccas III (359), until Philip II\'s victory (358).',
             '自击败阿敏塔斯三世（前393年）起：于马其顿立阿尔盖乌斯二世，掠伊庇鲁斯，佩尔狄卡斯三世败死（前359年），至腓力二世获胜（前358年）止。')],
          W_IL, 'Kingdom of Bardylis c. 393–358 BCE (D5 a)')
TAU = ADD({'name_en': 'Taulantian Kingdom', 'name_zh': '陶兰提王国', 'evidence_tier': 'A', 'founder_en': 'Pleuratus I', 'founder_zh': '普琉拉图斯一世', 'present_day_codes': 'ALB'},
          [SP(-356, -295, 'circa', 'circa', 'disputed', W_IL, (
              'S250 C022; D5 a. The kingdom of the Taulantii on the Adriatic coast round Epidamnus and Apollonia: Pleuratus I fought Philip II (344) and kept the coast; his son '
              'Glaukias aided Cleitus at Pelion (335), sheltered the infant Pyrrhus against Cassander (317), took Apollonia and Epidamnus (312), installed Pyrrhus as king of '
              'Epirus (307) and was still reigning in 302; he took the title "king of the Illyrians" (Hammond). Dates are circa; the end is set at Glaukias\' death, about '
              '295 (Monunius I and Mytilos, who struck coins at Dyrrhachium c. 290–270, are of uncertain kingdom; noted). Under D5 b recorded `i4`.'), (
              'S250 C022；D5 a。陶兰提人位于亚得里亚海岸埃皮达姆诺斯与阿波罗尼亚一带之王国：普琉拉图斯一世与腓力二世交战（前344年）而保有沿海；其子格劳基亚斯于佩利翁助克莱图斯（前335年），'
              '庇护幼年皮洛士以抗卡山德（前317年），取阿波罗尼亚与埃皮达姆诺斯（前312年），立皮洛士为伊庇鲁斯王（前307年），前302年仍在位；其称“伊利里亚人之王”（哈蒙德）。年代皆为约数；'
              '终点定于格劳基亚斯约前295年之卒（约前290—前270年于狄拉希翁铸币之莫努尼乌斯一世与米提洛斯所属王国不明；另注）。依D5 b录为`i4`。'))],
          [P(-356, -295, 'Pleuratus I and Glaukias', '普琉拉图斯一世与格劳基亚斯',
             'From Pleuratus I\'s reign (c. 356): the war with Philip II (344), Glaukias at Pelion (335), Apollonia and Epidamnus taken (312), Pyrrhus made king of Epirus (307), until Glaukias\' death (c. 295).',
             '自普琉拉图斯一世在位（约前356年）起：与腓力二世之战（前344年），格劳基亚斯于佩利翁（前335年），取阿波罗尼亚与埃皮达姆诺斯（前312年），立皮洛士为伊庇鲁斯王（前307年），至格劳基亚斯之卒（约前295年）止。')],
          W_IL, 'Taulantian kingdom c. 356–295 BCE (D5 a)')

# ---- Seuthes III's Odrysian kingdom (D6 a; screening C027)
W_SEU = W + ';' + SEU_S
SEU = ADD({'name_en': 'Odrysian Kingdom', 'name_zh': '奥德里西亚王国', 'qualifier_en': 'Seuthes III', 'qualifier_zh': '塞乌忒斯三世', 'evidence_tier': 'A', 'founder_en': 'Seuthes III', 'founder_zh': '塞乌忒斯三世',
           'present_day_codes': 'BGR'},
          [SP(-330, -295, 'circa', 'circa', 'disputed', W_SEU, (
              'S250 C027; D6 a. After Philip II\'s conquest (342–341) Thrace was ruled through Macedonian strategoi. Seuthes III, of uncertain descent (perhaps a son of Teres '
              'III; S28 did not continue P00090 through him, §3.3), revolted about 330–325 BCE, fought Lysimachus to a draw with 8,000 cavalry and 20,000 infantry (322), '
              'built Seuthopolis as his residence (c. 320), joined the revolt of Callatis (313) and kept his autonomy afterwards under Lysimachus\' overlordship, with his '
              'own army, coinage and succession (I5 V1–V3 met). Coins and the great inscription of Seuthopolis carry him to about 297–295. Under D6 b recorded `i5_v3`.'), (
              'S250 C027；D6 a。腓力二世征服（前342—前341年）后色雷斯由马其顿将军治理。塞乌忒斯三世世系不明（或为忒勒斯三世之子；S28未以其延续P00090，§3.3），约前330—前325年起事，'
              '以骑兵8,000、步兵20,000与利西马科斯战成平手（前322年），建修斯城为王居（约前320年），参与卡拉提斯之叛（前313年），其后于利西马科斯宗主权下保有自治，自有军队、钱币与继承（符合I5 V1—V3）。'
              '钱币与修斯城大铭文载其至约前297—前295年。依D6 b录为`i5_v3`。'))],
          [P(-330, -295, 'Reign of Seuthes III', '塞乌忒斯三世统治时期',
             'From the revolt against Macedon (c. 330): the battle with Lysimachus (322), the founding of Seuthopolis, the revolt of Callatis (313), until the end of his reign (c. 295).',
             '自反抗马其顿（约前330年）起：与利西马科斯之战（前322年），建修斯城，卡拉提斯之叛（前313年），至其统治结束（约前295年）止。')],
          W_SEU, 'Odrysian kingdom of Seuthes III c. 330–295 BCE (D6 a)')

# ---- Andriscus' Macedon (D7 a; screening C034)
AND = ADD({'name_en': 'Macedonia', 'name_zh': '马其顿', 'qualifier_en': 'Andriscus', 'qualifier_zh': '安德里斯库斯', 'evidence_tier': 'A', 'founder_en': 'Andriscus', 'founder_zh': '安德里斯库斯'},
          [SP(-149, -148, 'exact', 'exact', 'probable', W + ';' + UU_DYN, (
              'S250 C034; D7 a. Andriscus, a fuller from Adramyttium who claimed to be Philip, son of Perseus, invaded Macedon from Thrace, defeated the forces of the four '
              'Roman client republics and was acclaimed king as Philip VI (149 BCE); he held Macedon with Thessaly for about a year, defeating the praetor Juventius, '
              'until Metellus defeated him at the second battle of Pydna (148). I3: a proclaimed king holding a defined territory for about one year; not a restoration '
              'of the Antigonid kingdom (a false claimant, 21 years after Pydna; §3.3). Rome then made Macedon a province (146). Under D7 b recorded `i3`.'), (
              'S250 C034；D7 a。安德里斯库斯本为阿德拉米提翁之漂布工，自称珀尔修斯之子腓力，自色雷斯入侵马其顿，击败罗马四附庸共和国之军，受拥立为王，号腓力六世（前149年）；'
              '其据马其顿与色萨利约一年，击败裁判官尤文提乌斯，至前148年于第二次彼得那之役为梅特卢斯所败。I3：称王并据有界定领土约一年；非安提柯王国之复辟（冒称者，距彼得那21年；§3.3）。'
              '罗马其后以马其顿为行省（前146年）。依D7 b录为`i3`。'))],
          [P(-149, -148, 'Reign of Andriscus', '安德里斯库斯统治时期',
             'From his acclamation as Philip VI (149): the conquest of the four republics and Thessaly, the victory over Juventius, until his defeat at Pydna (148).',
             '自受拥立为腓力六世（前149年）起：征服四共和国与色萨利，击败尤文提乌斯，至彼得那之败（前148年）止。',
             short=('the whole polity (Ph5)', '政权全期（Ph5）'))],
          W + ';' + UU_DYN, 'Andriscus\' Macedon 149–148 BCE (D7 a)')

for pid, en, zh, s, e, t, nen, nzh in [
        (ANT, 'Antigonid Macedonia', '安提柯马其顿', -294, -168, 'historiographic', 'The kingdom of Macedon under the Antigonids', '安提柯王朝治下之马其顿王国'),
        (LYS, 'Lysimachian Empire', '利西马科斯帝国', -306, -281, 'historiographic', 'Kingdom of Thrace, Asia Minor and Macedon', '色雷斯、小亚细亚与马其顿王国'),
        (EPI, 'Molossian koinon', '摩洛西亚共同体', -370, -331, 'official', 'Κοινὸν τῶν Μολοσσῶν, the state before the name Epirus', '伊庇鲁斯之名出现以前之国家'),
        (EPI, 'Epirotes', '伊庇鲁斯人', -331, -233, 'official', 'The legend of the common coinage', '共同钱币之铭文'),
        (EPL, 'Koinon of the Epirotes', '伊庇鲁斯人共同体', -233, -167, 'official', 'Κοινὸν τῶν Ἀπειρωτᾶν', '伊庇鲁斯人共同体'),
        (AET, 'Koinon of the Aetolians', '埃托利亚人共同体', -323, -189, 'official', 'Κοινὸν τῶν Αἰτωλῶν', '埃托利亚人共同体'),
        (ACH, 'Koinon of the Achaeans', '亚该亚人共同体', -280, -146, 'official', 'Κοινὸν τῶν Ἀχαιῶν', '亚该亚人共同体'),
        (RHO, 'Rhodians', '罗得人', -408, -357, 'official', 'The state\'s own name (ho dēmos tōn Rhodiōn)', '该国自称（罗得人民）'),
        (RHO, 'Rhodians', '罗得人', -323, -43, 'official', 'The state\'s own name (ho dēmos tōn Rhodiōn)', '该国自称（罗得人民）')]:
    d.add_name(pid, t, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. legacy polities: fields and spans
d.set_polity(MAC, source=W, enwiki='Macedonia (ancient kingdom)', wikidata='Q83958', name_zh='马其顿王国', note_en='', note_zh='')
d.set_polity(ODR, source=W, enwiki='Odrysian kingdom', wikidata='Q870517')
d.set_polity(ILL, source=W, enwiki='Illyrian kingdom', wikidata='Q16084290', present_day_codes='ALB;MNE;HRV')
d.set_polity(DAR, source=W, enwiki='Kingdom of Dardania', wikidata='Q11916620', present_day_codes='MKD;XKX;SRB')
d.set_polity(DAC, source=W, enwiki='Dacia', wikidata='Q173082')
W_MAC = W + ';' + UU_DYN
ST(MAC, 1, (
    'Argead kingdom, dated from Perdiccas I (c. 653 BCE, by Hammond\'s count of thirty years a generation back from Archelaus); the first five kings are names in '
    'Herodotus, and Amyntas I is the first with a reliable record. Traditional (nominal) start: c. 808 BCE (Caranus, founder in the later tradition, rejected as court '
    'propaganda). A Persian vassal c. 512–479 BCE that kept its own kings and army (I5, Rus model). Under Philip II and Alexander it ruled Greece through the League of '
    'Corinth and the Persian Empire to the Indus; after 323 the empire was governed in the names of Philip III and Alexander IV by regents, and from 306 the Successors '
    'took royal titles of their own (the Antigonid kingdom, the Kingdom of Lysimachus, the Seleucids, the Ptolemies). Ends 294 (R5 b, v1.58): Demetrius I, already a '
    'reigning king, killed Alexander V and was acclaimed king of the Macedonians, an outside conquest (§3.1 R2); the kingdom continues as the Antigonid kingdom. '
    'Nominal end: 168 BCE (the Macedonian monarchy ended by Rome at Pydna).'), (
    '阿吉德王朝之国，自佩尔狄卡斯一世（约前653年，哈蒙德以每代三十年自阿尔凯劳斯上推）起算；前五王仅见名于希罗多德，阿敏塔斯一世为首位有可靠记载者。'
    '传统（名义）起始：约前808年（后起传统以卡拉诺斯为始祖，今人视为宫廷宣传而不取）。约前512—前479年为波斯藩属，仍保其王统与军队（I5，罗斯模式）。腓力二世与亚历山大时借科林斯同盟统治希腊，'
    '并据波斯帝国至印度河；前323年后帝国由摄政以腓力三世与亚历山大四世之名治理，前306年起诸继业者各自称王（安提柯王国、利西马科斯王国、塞琉古、托勒密）。前294年终（R5 b，v1.58）：'
    '已在位之德米特里一世杀亚历山大五世而为马其顿人拥立为王，属外来征服（§3.1 R2）；王国由安提柯王国延续。名义终止：前168年（马其顿君主制于彼得那为罗马所终结）。'), W_MAC,
    cert='disputed', sp='circa', ep='exact', end=-294)
W_ODR = W + ';' + EBS_THR
ST(ODR, 1, (
    'Thracian kingdom founded by Teres I, who exploited the Persian retreat from Europe after 479 (dated c. 480; enwiki\'s list gives 480, 450 or 430 for his reign). '
    'Under Sitalces it raised the army of 429 against Macedon and took tribute of 400 talents (Thucydides 2.97). The kingdom always included subordinate kings '
    '(paradynasts) such as Seuthes II and Teres II; after Cotys I\'s murder (360) it was shared among Cersobleptes in the east, Berisades and Cetriporis in the west and '
    'Amadocus II and Teres III in the centre (kept as one polity with concurrent kings, the legacy reading; the partition reading is noted for the Stage 3 close). '
    'Ends 341: Philip II conquered Thrace and deposed Cersobleptes and Teres (Thrace under Macedonian strategoi, an administration). Seuthes III\'s kingdom (c. 330–295) '
    'is a separate polity (S28, §3.3: his descent from the earlier house is uncertain), as are the later Odrysian, Astaean and Sapaean dynasts.'), (
    '忒勒斯一世乘前479年后波斯自欧洲退却而建之色雷斯王国（约前480年；英文维基列表作其在位起于前480、前450或前430年）。西塔尔凯斯时于前429年举兵伐马其顿，岁入贡赋四百塔兰特（修昔底德2.97）。'
    '王国向有附属诸王（副王），如塞乌忒斯二世与忒勒斯二世；前360年科提斯一世遇刺后，凯尔索布勒普忒斯据东部，贝里萨德斯与凯特里波里斯据西部，阿马多库斯二世与忒勒斯三世据中部'
    '（按旧有读法作一政权并录同时诸王；分裂之读法留待第三阶段收尾时讨论）。前341年终：腓力二世征服色雷斯，废凯尔索布勒普忒斯与忒勒斯（色雷斯由马其顿将军治理，属非政权领土）。'
    '塞乌忒斯三世之王国（约前330—前295年）另为政权（S28，§3.3：其与前代王室之血缘不明），其后之奥德里西亚、阿斯泰伊与萨佩伊诸王亦然。'), W_ODR, cert='probable', sp='circa', ep='exact')
W_ILL = W + ';' + LIV_ILL + ';' + HAM_ILL
ST(ILL, 1, (
    'The Ardiaean–Labeatan kingdom, from Pleuratus II (c. 260 BCE); under Agron (c. 250–231) and Teuta it was the leading Illyrian state, with its residence at Rhizon '
    'and later Scodra, a fleet of lembi and rule from the Neretva to the borders of Epirus. After the First Illyrian War (229–228) Rome set Demetrius of Pharos over the '
    'coast; the kingdom of the interior survived and Scerdilaidas, Pleuratus III and Gentius, of the Labeatae, continued the line. Ends 168: the Romans captured Gentius '
    'at Scodra and divided his kingdom into three client districts (an administration; I2); enwiki\'s infobox gives 135, the last Roman campaign against the Ardiaei. '
    'The earlier kingdoms of Bardylis (c. 393–358) and the Taulantii (c. 356–295) are separate polities (S252, D5 a).'), (
    '阿尔迪埃—拉贝阿特王国，自普琉拉图斯二世（约前260年）起算；阿格隆（约前250—前231年）与特乌塔时为伊利里亚最强之国，以里宗、后以斯库台为王居，拥兰波斯快船舰队，统治自内雷特瓦河至伊庇鲁斯边界之地。'
    '第一次伊利里亚战争（前229—前228年）后罗马立法罗斯之德米特里治理沿海；内陆王国得存，拉贝阿特人斯凯尔迪拉伊达斯、普琉拉图斯三世与根提乌斯延续王统。前168年终：罗马于斯库台俘根提乌斯，'
    '分其国为三个附庸区（属非政权领土；I2）；英文维基信息框作前135年，即罗马对阿尔迪埃人之最后战役。此前之巴尔迪利斯王国（约前393—前358年）与陶兰提王国（约前356—前295年）另为政权（S252，D5 a）。'),
    W_ILL, cert='probable', sp='circa', ep='exact')
ST(DAR, 1, (
    'Dardanian kingdom, dated from Longarus (c. 231 BCE), the first king with a datable reign, who invaded the Illyrian kingdom (229) and allied with Rome against Macedon; '
    'Bato fought beside Rome in the Second Macedonian War, Monunius II repelled the Bastarnae (175). The Dardani appear as Macedon\'s enemies from the 4th century, '
    'without a named dynasty before Longarus. No kings are recorded after Monunius II (c. 167 BCE); the Dardani kept their own government outside Roman rule, raiding '
    'Macedonia, until Marcus Licinius Crassus annexed them (28 BCE; Moesia, an administration).'), (
    '达达尼亚王国，自首位在位年可考之隆加鲁斯（约前231年）起算，其于前229年侵伊利里亚王国，并与罗马结盟抗马其顿；巴托于第二次马其顿战争助罗马，莫努尼乌斯二世击退巴斯塔奈人（前175年）。'
    '达达尼人自4世纪起即为马其顿之敌，然隆加鲁斯以前无可考之王统。莫努尼乌斯二世（约前167年）后无王名可考；达达尼人保其自治于罗马统治之外，屡掠马其顿，至前28年为马库斯·李锡尼·克拉苏所并（默西亚，属非政权领土）。'),
    W, cert='probable', sp='circa', ep='exact')
W_DAC = W + ';' + BR_DAC
ST(DAC, 1, (
    'Kingdom formed when Burebista united the Getae and Dacians (c. 82 BCE; Britannica dates his expansion to about 60–50); earlier kings such as Rubobostes and Oroles '
    'ruled smaller tribal realms, and Dromichaetes\' Getae (c. 300) are recorded separately. Burebista ruled from the Black Sea to the Tisza with the high priest '
    'Deceneus. After his assassination (44 BCE) the realm split into four or five kingdoms; the line of Sarmizegetusa continued (Cotiso and Comosicus; enwiki\'s infobox '
    'follows Jordanes: Deceneus 44–27 BCE, Comosicus 27 BCE–29 CE), and Decebalus reunited Dacia (87). Ends with Trajan\'s conquest of Sarmizegetusa and Decebalus\' '
    'suicide (106; the province of Dacia, an administration); the Free Dacians outside the province are not counted.'), (
    '布雷比斯塔统一盖塔人与达契亚人（约前82年；不列颠百科定其扩张于约前60—前50年）而成之王国；此前鲁博博斯特斯、奥罗莱斯等仅治较小部落，德罗米凯特斯之盖塔人（约前300年）另作记录。'
    '布雷比斯塔与大祭司德凯涅乌斯统治自黑海至蒂萨河之地。其遇刺（前44年）后分裂为四五国；萨尔米泽杰图萨一系延续（科蒂索与科莫西库斯；英文维基信息框从约尔达内斯：德凯涅乌斯前44—前27年，'
    '科莫西库斯前27年—29年），德切巴卢斯于87年重归统一。106年图拉真攻陷萨尔米泽杰图萨、德切巴卢斯自杀而止（达契亚行省，属非政权领土）；行省外之自由达契亚人不计。'),
    W_DAC, cert='probable', sp='circa', ep='exact')

# ------------------------------------------------------------------ 3. re-phasing (§1a; Ph7 names without evaluative words)
PH = {}
PH[MAC] = d.rephase(MAC, [
    P(-653, -512, 'Early Argead kings', '早期阿吉德诸王',
      'From Perdiccas I (c. 653): the kings known only by name in Herodotus, the conquest of Pieria and Bottiaea from Aegae, until Amyntas I\'s submission to Persia (c. 512).',
      '自佩尔狄卡斯一世（约前653年）起：仅见名于希罗多德之诸王，以艾加伊为中心征服皮埃里亚与波提埃亚，至阿敏塔斯一世臣服波斯（约前512年）止。'),
    P(-512, -479, 'Persian vassalage', '波斯藩属时期',
      'From Amyntas I\'s submission to Darius I (c. 512): Macedon within the Persian sphere, Mardonius\' campaign (492), Alexander I in Xerxes\' army, until the Persian defeat at Plataea (479).',
      '自阿敏塔斯一世臣服大流士一世（约前512年）起：马其顿处波斯势力之内，马多尼乌斯出征（前492年），亚历山大一世随薛西斯出征，至波斯败于普拉提亚（前479年）止。'),
    P(-479, -359, 'From Alexander I to Perdiccas III', '亚历山大一世至佩尔狄卡斯三世',
      'From the Persian withdrawal (479): Alexander I\'s expansion to the Strymon, Perdiccas II between Athens and Sparta, Archelaus\' roads and the move to Pella, the dynastic strife of 399–393, Illyrian invasions under Bardylis, Theban hostages, until Perdiccas III fell to the Illyrians (359).',
      '自波斯退却（前479年）起：亚历山大一世扩张至斯特里蒙河，佩尔狄卡斯二世周旋于雅典与斯巴达之间，阿尔凯劳斯修路并迁都佩拉，前399—前393年之王位纷争，巴尔迪利斯治下伊利里亚人入侵，底比斯人质，至佩尔狄卡斯三世败死于伊利里亚人（前359年）止。'),
    P(-359, -336, 'Reign of Philip II', '腓力二世统治时期',
      'From Philip II\'s accession (359): the new phalanx, the victory over Bardylis (358), Amphipolis and the Pangaion mines, Olynthus (348), Thessaly and Thrace, Chaeronea (338) and the League of Corinth (337), until his murder at Aegae (336).',
      '自腓力二世即位（前359年）起：新式方阵，击败巴尔迪利斯（前358年），取安菲波利斯与潘盖翁金矿，奥林索斯（前348年），色萨利与色雷斯，喀罗尼亚之役（前338年）与科林斯同盟（前337年），至其于艾加伊遇刺（前336年）止。'),
    P(-336, -323, 'Reign of Alexander the Great', '亚历山大大帝统治时期',
      'From Alexander\'s accession (336): Thebes destroyed (335), the conquest of the Persian Empire at the Granicus, Issus and Gaugamela (334–331), Egypt and Alexandria, Bactria and the Indian campaign (327–325), until his death at Babylon (323).',
      '自亚历山大即位（前336年）起：毁底比斯（前335年），于格拉尼库斯、伊苏斯与高加米拉征服波斯帝国（前334—前331年），埃及与亚历山大里亚，巴克特里亚与印度远征（前327—前325年），至其卒于巴比伦（前323年）止。'),
    P(-323, -294, 'Regents and the Antipatrids', '摄政与安提帕特家族',
      'From Alexander\'s death (323): the regencies of Perdiccas, Antipater and Polyperchon, the Lamian War, the murder of Philip III (317) and Alexander IV (310), Cassander\'s rule and kingship (305), the Successors\' royal titles (306), until Demetrius killed Alexander V (294).',
      '自亚历山大之死（前323年）起：佩尔狄卡斯、安提帕特与波利伯孔之摄政，拉米亚战争，腓力三世（前317年）与亚历山大四世（前310年）遇害，卡山德之统治与称王（前305年），诸继业者称王（前306年），至德米特里杀亚历山大五世（前294年）止。')], source=W_MAC)
PH[ODR] = d.rephase(ODR, [
    P(-480, -424, 'Teres I and Sitalces', '忒勒斯一世与西塔尔凯斯',
      'From Teres I\'s kingdom after the Persian retreat (c. 480): Sparatocus\' coinage, Sitalces\' alliance with Athens and the invasion of Macedon (429), until his death against the Triballi (424).',
      '自波斯退却后忒勒斯一世建国（约前480年）起：斯帕拉托科斯之铸币，西塔尔凯斯与雅典结盟并入侵马其顿（前429年），至其死于对特里巴利人之战（前424年）止。'),
    P(-424, -360, 'From Seuthes I to Cotys I', '塞乌忒斯一世至科提斯一世',
      'From Seuthes I\'s accession (424): the paradynasts Seuthes II and Teres II, Xenophon\'s Ten Thousand in Seuthes\' service (400), Amadocus I and Hebryzelmis, Cotys I\'s wars with Athens over the Chersonese, until his murder (360).',
      '自塞乌忒斯一世即位（前424年）起：副王塞乌忒斯二世与忒勒斯二世，色诺芬之万人军受雇于塞乌忒斯（前400年），阿马多库斯一世与赫布里泽尔米斯，科提斯一世与雅典争克森尼索之战，至其遇刺（前360年）止。'),
    P(-360, -341, 'Three Odrysian kings', '奥德里西亚三王',
      'From Cotys I\'s murder (360): Cersobleptes, Berisades and Amadocus II share the kingdom, Philip II\'s campaigns of 356, 352 and 346, until his conquest of Thrace (342–341).',
      '自科提斯一世遇刺（前360年）起：凯尔索布勒普忒斯、贝里萨德斯与阿马多库斯二世分治王国，腓力二世前356、前352与前346年之征伐，至其征服色雷斯（前342—前341年）止。')], source=W_ODR)
PH[ILL] = d.rephase(ILL, [
    P(-260, -231, 'Pleuratus II and Agron', '普琉拉图斯二世与阿格隆',
      'From Pleuratus II (c. 260): Agron\'s union of the southern Illyrian tribes, the fleet of lembi and the relief of Medion against the Aetolians (231), until Agron\'s death (231).',
      '自普琉拉图斯二世（约前260年）起：阿格隆统一南伊利里亚诸部，兰波斯快船舰队，为解梅迪翁之围击败埃托利亚人（前231年），至阿格隆之死（前231年）止。'),
    P(-231, -219, 'Teuta and Demetrius of Pharos', '特乌塔与法罗斯之德米特里',
      'From Agron\'s death and Teuta\'s regency for Pinnes (231): Phoenice taken (230), the First Illyrian War (229–228) and the coast under Demetrius of Pharos, until the Second Illyrian War (219).',
      '自阿格隆之死与特乌塔为皮内斯摄政（前231年）起：陷腓尼斯（前230年），第一次伊利里亚战争（前229—前228年）与法罗斯之德米特里治沿海，至第二次伊利里亚战争（前219年）止。'),
    P(-219, -168, 'Scerdilaidas, Pleuratus III and Gentius', '斯凯尔迪拉伊达斯、普琉拉图斯三世与根提乌斯',
      'From the Second Illyrian War (219): Scerdilaidas between Macedon and Rome, Pleuratus III rewarded by Rome (196), Gentius\' alliance with Perseus (169), until his capture at Scodra (168).',
      '自第二次伊利里亚战争（前219年）起：斯凯尔迪拉伊达斯周旋于马其顿与罗马之间，普琉拉图斯三世获罗马酬赏（前196年），根提乌斯与珀尔修斯结盟（前169年），至其于斯库台被俘（前168年）止。')], source=W_ILL)
PH[DAR] = d.rephase(DAR, [
    P(-231, -167, 'Longarus, Bato and Monunius', '隆加鲁斯、巴托与莫努尼乌斯',
      'From Longarus (c. 231): the attack on the Illyrian kingdom (229), Bato with Rome against Philip V (200–197), Monunius II against the Bastarnae (175), until the Roman settlement of 167.',
      '自隆加鲁斯（约前231年）起：进攻伊利里亚王国（前229年），巴托随罗马抗腓力五世（前200—前197年），莫努尼乌斯二世抗巴斯塔奈人（前175年），至前167年罗马之安排止。'),
    P(-167, -28, 'Dardani without recorded kings', '无王名可考之达达尼人',
      'From the Roman settlement of 167: the Dardani between Roman Macedonia and the Scordisci, raids into the province, until Crassus annexed them (28).',
      '自前167年罗马之安排起：达达尼人处于罗马马其顿行省与斯科迪斯克人之间，屡掠行省，至克拉苏吞并（前28年）止。')], source=W)
PH[DAC] = d.rephase(DAC, [
    P(-82, -44, 'Reign of Burebista', '布雷比斯塔统治时期',
      'From Burebista\'s union of the Getae and Dacians (c. 82): the conquest of the Boii and Taurisci, the Greek cities from Olbia to Apollonia, the offer of help to Pompey (48), until his assassination (44).',
      '自布雷比斯塔统一盖塔人与达契亚人（约前82年）起：征服波伊人与陶里斯奇人，取自奥尔比亚至阿波罗尼亚之希腊诸城，援助庞培之议（前48年），至其遇刺（前44年）止。'),
    P(-44, 87, 'Kings of Sarmizegetusa', '萨尔米泽杰图萨诸王',
      'From Burebista\'s death (44): the split into four or five kingdoms, Cotiso and Comosicus at Sarmizegetusa, Roman campaigns across the Danube, Scorilo and Duras, until Decebalus\' accession (87).',
      '自布雷比斯塔之死（前44年）起：分裂为四五国，萨尔米泽杰图萨之科蒂索与科莫西库斯，罗马越多瑙河征伐，斯科里洛与杜拉斯，至德切巴卢斯即位（87年）止。'),
    P(87, 106, 'Reign of Decebalus', '德切巴卢斯统治时期',
      'From Decebalus\' accession (87): the war with Domitian and the peace of 89, Roman engineers in Dacia, Trajan\'s Dacian Wars (101–102, 105–106), until the fall of Sarmizegetusa (106).',
      '自德切巴卢斯即位（87年）起：与图密善之战及89年和约，罗马工匠入达契亚，图拉真之达契亚战争（101—102年、105—106年），至萨尔米泽杰图萨陷落（106年）止。')], source=W_DAC)

# ------------------------------------------------------------------ 4. RULERS (every legacy row against the enwiki lists and an independent list; a source on every row)
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else 'unknown'
    if s == '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)

# ---- Macedonia: rows after 294 move to the polities R5 b assigns them to (moved first, then checked like the rest)
d.move_rulers(['R001331', 'R001337', 'R001340', 'R001341', 'R001342', 'R001343'], ANT, reason='R5 b (v1.58): the Antigonid kings belong to the Antigonid kingdom (306–168)', source=W_ANT)
d.move_rulers(['R001333', 'R001334', 'R001335', 'R001336'], LYS, reason='R5 b and D1 a: Lysimachus, Ptolemy Keraunos, Meleager and Sosthenes belong to the Kingdom of Lysimachus', source=W_LYS)
for rid in ('R001331', 'R001337', 'R001340', 'R001341', 'R001342', 'R001343', 'R001333', 'R001334', 'R001335', 'R001336'):
    row(rid)  # still present
d.delete_ruler('R001332', reason='Pyrrhus\' kingship of Macedon (288–284) is a phase of the Kingdom of Epirus (R5 b); his reign is one row there (297–272)', source=W_EPI)
d.delete_ruler('R001338', reason='Pyrrhus\' second kingship of Macedon (274–272) is a phase of the Kingdom of Epirus (R5 b); his reign is one row there (297–272)', source=W_EPI)
d.delete_ruler('R001339', reason='Antigonus II\'s reign is entered as one row in the Antigonid kingdom (283–239); the legacy split around Pyrrhus\' invasion is a phase boundary', source=W_ANT)
LEG_RIDS = {r['ruler_id'] for pid in LEG + [ANT, LYS] for r in d.rulers(pid)}
LM = ('enwiki "List of kings of Macedonia"', '英文维基“马其顿国王列表”')
def M_(rid, en, zh, s, e, cert, sp='exact', ep='exact', xe='', xz='', role=MON, title=BAS, pid=MAC, src=W_MAC, alt=('', '')):
    R(pid, rid, en, zh, s, e, title, role, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=src, lst=LM, alt_en=alt[0], alt_zh=alt[1])
NAMEONLY = ('a name in Herodotus 8.139; dates by Hammond\'s count of thirty years a generation', '仅见名于希罗多德8.139；年代依哈蒙德每代三十年推算')
M_('R001303', 'Perdiccas I', None, -653, -623, DI, 'circa', 'circa', 'conquered Macedonia after settling near Mount Bermion (Herodotus 8.137–138); ' + NAMEONLY[0], '定居贝尔米昂山附近后征服马其顿（希罗多德8.137—138）；' + NAMEONLY[1])
M_('R001304', 'Argaeus I', None, -623, -593, DI, 'circa', 'circa', NAMEONLY[0], NAMEONLY[1])
M_('R001305', 'Philip I', None, -593, -563, DI, 'circa', 'circa', NAMEONLY[0], NAMEONLY[1])
M_('R001306', 'Aeropus I', None, -563, -533, DI, 'circa', 'circa', NAMEONLY[0], NAMEONLY[1])
M_('R001307', 'Alcetas', None, -533, -512, DI, 'circa', 'circa', NAMEONLY[0], NAMEONLY[1])
M_('R001308', 'Amyntas I', None, -512, -497, PR, 'circa', 'exact', 'the first king with a reliable record; vassal of Darius I from about 512; died 498/7', '首位有可靠记载之王；约前512年起为大流士一世之藩属；卒于前498/7年')
M_('R001309', 'Alexander I', None, -497, -454, C, xe='"Philhellene"; 498/7–454', xz='“爱希腊者”；前498/7—前454年')
M_('R001310', 'Perdiccas II', None, -454, -413, C)
M_('R001311', 'Archelaus', None, -413, -399, C, xe='moved the centre of the kingdom from Aegae to Pella', xz='将王国中心自艾加伊迁至佩拉')
M_('R001312', 'Orestes', None, -399, -397, PR, xe='a minor, removed in 398/7, possibly by his guardian Aeropus II', xz='幼主，前398/7年被废，或为其监护人阿伊罗普斯二世所害')
M_('R001313', 'Aeropus II', None, -397, -394, PR, xe='398/7–395/4; called Archelaus in Eusebius and Syncellus', xz='前398/7—前395/4年；尤西比乌斯与辛斯勒作阿尔凯劳斯')
M_('R001314', 'Amyntas II', None, -394, -394, PR, xe='"the Little"; 394/3, probably concurrent with Pausanias', xz='“小”；前394/3年，或与帕萨尼亚斯同时')
M_('R001315', 'Pausanias', None, -394, -393, PR, xe='394/3, probably concurrent with Amyntas II', xz='前394/3年，或与阿明塔斯二世同时')
M_('R001316', 'Amyntas III', None, -393, -393, PR, xe='first reign, less than a year, until Bardylis set up Argaeus II', xz='第一次在位，不足一年，至巴尔迪利斯立阿尔盖乌斯二世止')
M_('R001317', 'Argaeus II', None, -393, -392, DI, xe='pretender installed by the Illyrians under Bardylis; expelled with Thessalian help (Diodorus: two years)', xz='巴尔迪利斯治下伊利里亚人所立之觊觎者；借色萨利人之助被逐（狄奥多罗斯：两年）')
M_('R001318', 'Amyntas III', None, -392, -369, C, xe='second reign; enwiki dates it 393–369', xz='第二次在位；英文维基作前393—前369年')
M_('R001319', 'Alexander II', None, -369, -368, C, xe='assassinated by Ptolemy of Aloros', xz='为阿洛鲁斯之托勒密所杀')
M_('R001320', 'Ptolemy of Aloros', None, -368, -365, DI, xe='king or regent for Perdiccas III (disputed: the coins bear Perdiccas\' name)', xz='国王抑或佩尔狄卡斯三世之摄政（有争议：钱币署佩尔狄卡斯之名）')
M_('R001321', 'Perdiccas III', None, -365, -359, C, ep='circa', xe='killed in battle against the Illyrians of Bardylis (360/59)', xz='战死于对巴尔迪利斯之伊利里亚人之役（前360/59年）')
M_('R001322', 'Amyntas IV', None, -359, -359, DI, xe='a child; never ruled in his own right, set aside by his uncle Philip II; murdered by Alexander III (335)', xz='幼主；从未亲政，为其叔腓力二世所取代；前335年为亚历山大三世所杀')
M_('R001323', 'Philip II', None, -359, -336, C, sp='circa', xe='360/59–336', xz='前360/59—前336年')
M_('R001324', 'Alexander the Great', None, -336, -323, C, alt=('Alexander III', '亚历山大三世'))
M_('R001325', 'Philip III Arrhidaeus', None, -323, -317, C, xe='co-king with Alexander IV under the regents; murdered by Olympias', xz='与亚历山大四世同在摄政下为共治王；为奥林匹娅斯所杀')
M_('R001326', 'Alexander IV', None, -323, -310, C, xe='posthumous son of Alexander III; murdered on Cassander\'s orders', xz='亚历山大三世之遗腹子；奉卡山德之命被杀')
M_(None, 'Perdiccas', '佩尔狄卡斯', -323, -321, C, role=RGT, title=REG, xe='regent (epimeletes) of the kings from the settlement of Babylon; killed by his officers in Egypt (added)', xz='自巴比伦分封起为诸王之摄政（监护）；于埃及为部将所杀（补入）')
M_(None, 'Antipater', '安提帕特', -321, -319, C, role=RGT, title=REG, xe='regent from the settlement of Triparadisus until his death (added)', xz='自特里帕拉迪苏斯分封起为摄政，至其卒（补入）')
M_(None, 'Polyperchon', '波利伯孔', -319, -316, C, role=RGT, title=REG, xe='regent appointed by Antipater; driven from Macedon by Cassander (screening C028: a phase; added)', xz='安提帕特所任之摄政；为卡山德逐出马其顿（筛查C028：为阶段；补入）')
M_(None, 'Cassander', '卡桑德', -316, -310, C, role=RGT, title=REG, xe='ruled Macedon as guardian of Alexander IV after Olympias\' execution (316) (added)', xz='奥林匹娅斯被处死（前316年）后以亚历山大四世监护人身份统治马其顿（补入）')
M_('R001327', 'Cassander', None, -310, -297, C, xe='ruler from the murder of Alexander IV; royal title from about 305', xz='自亚历山大四世遇害起为统治者；约前305年起称王')
M_('R001328', 'Philip IV', None, -297, -297, PR, xe='son of Cassander; four months', xz='卡山德之子；四个月')
M_('R001329', 'Antipater I', None, -297, -294, PR, xe='co-king with Alexander V; expelled, then killed by Lysimachus', xz='与亚历山大五世共治；被逐，后为利西马科斯所杀')
M_('R001330', 'Alexander V', None, -297, -294, PR, xe='assassinated by Demetrius I, which ends the polity (R5 b)', xz='为德米特里一世所杀，政权由此终止（R5 b）')
# ---- Antigonid kingdom (R5 b): rows moved from Macedonia, Antigonus I added
LA_ = ('enwiki "List of kings of Macedonia" and "Antigonid dynasty"', '英文维基“马其顿国王列表”与“安提柯王朝”')
def A_(rid, en, zh, s, e, cert, sp='exact', ep='exact', xe='', xz='', role=MON, title=BAS):
    R(ANT, rid, en, zh, s, e, title, role, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_ANT, lst=LA_)
A_(None, 'Antigonus I Monophthalmus', '独眼安提柯一世', -306, -301, C, xe='took the royal title after Salamis (306); killed at Ipsus (301) (added)', xz='萨拉米斯海战后称王（前306年）；战死伊普苏斯（前301年）（补入）')
A_('R001331', 'Demetrius I', None, -306, -283, C, xe='"Poliorcetes"; co-king with his father from 306, king of Macedon 294–288; captive of Seleucus from 285, died 283 (legacy row 294–288)', xz='“围城者”；前306年起与其父共治，前294—前288年为马其顿王；前285年起为塞琉古所囚，前283年卒（原行作前294—前288年）')
A_('R001337', 'Antigonus II Gonatas', None, -283, -239, C, xe='king from his father\'s death (283), holding Corinth and Demetrias; won Macedon at Lysimachia (277); the legacy rows 277–274 and 272–239 are joined', xz='自其父卒（前283年）起为王，据科林斯与德米特里阿斯；于利西马其亚之役后得马其顿（前277年）；原行前277—前274年与前272—前239年合为一行')
A_('R001340', 'Demetrius II', None, -239, -229, C, xe='defeated by the Dardanians shortly before his death', xz='卒前不久败于达达尼人')
A_('R001341', 'Antigonus III Doson', None, -229, -221, C, xe='chosen by the Macedonians first as guardian of Philip V, then king (227); founded the Hellenic alliance (224)', xz='为马其顿人推为腓力五世之监护人，后称王（前227年）；建希腊同盟（前224年）')
A_('R001342', 'Philip V', None, -221, -179, C)
A_('R001343', 'Perseus', None, -179, -168, C, xe='surrendered after Pydna; died in captivity at Alba Fucens', xz='彼得那之役后投降；卒于阿尔巴富肯斯之囚所')
# ---- Kingdom of Lysimachus (D1 a)
LL = ('enwiki "Lysimachus", "Ptolemy Ceraunus", "Meleager (king)", "Antipater Etesias", "Sosthenes of Macedon"', '英文维基“利西马科斯”“托勒密·科劳诺斯”“墨勒阿格罗斯（国王）”“安提帕特·埃特西亚斯”“索斯忒涅斯”')
R(LYS, 'R001333', 'Lysimachus', None, -306, -281, BAS, MON, cert=C, x_en='king of Thrace from 306/305 (satrap from 323), of Asia Minor from 301 and of Macedon from 288 (all of it from 285); killed at Corupedium (legacy row 287–281)',
  x_zh='前306/305年起为色雷斯王（前323年起为总督），前301年起兼小亚细亚，前288年起兼马其顿（前285年起据全境）；战死库鲁佩狄昂（原行作前287—前281年）', src=W_LYS, lst=LL)
R(LYS, 'R001334', 'Ptolemy Ceraunus', None, -281, -279, BAS, MON, cert=C, x_en='son of Ptolemy I; acclaimed at Lysimachia after murdering Seleucus (August/September 281); killed by the Gauls (January/February 279)',
  x_zh='托勒密一世之子；杀塞琉古后于利西马其亚受拥立（前281年8—9月）；为高卢人所杀（前279年1—2月）', src=W_LYS, lst=LL, alt_en='Ptolemy Keraunos', alt_zh='托勒密·克劳诺斯')
R(LYS, 'R001335', 'Meleager', None, -279, -279, BAS, MON, cert=PR, x_en='brother of Keraunos; deposed by the army after two months', x_zh='科劳诺斯之弟；两个月后为军队所废', src=W_LYS, lst=LL)
R(LYS, None, 'Antipater Etesias', '安提帕特·埃特西亚斯', -279, -279, BAS, MON, cert=PR, x_en='nephew of Cassander; 45 days, deposed by Sosthenes (added)', x_zh='卡山德之侄；在位四十五日，为索斯忒涅斯所废（补入）', src=W_LYS, lst=LL)
R(LYS, 'R001336', 'Sosthenes', None, -279, -277, STR, EFF, cert=PR, x_en='Macedonian noble who led the army against the Gauls as strategos, refusing the royal title (role changed from monarch)',
  x_zh='马其顿贵族，以将军身份率军抗高卢人，拒受王号（身份由君主改为实际统治者）', src=W_LYS, lst=LL)
# ---- Kingdom of Epirus
LE = ('enwiki "List of kings of Epirus"', '英文维基“伊庇鲁斯国王列表”')
for en, zh, s, e, ti, ro, sp, ep, cert, xe, xz in [
        ('Neoptolemus I', '涅俄普托勒摩斯一世', -370, -357, BAS, MON, 'circa', 'circa', PR, 'co-ruler with his brother Arybbas; the first Molossian decrees date from his reign', '与其弟阿里巴斯共治；最早之摩洛西亚法令出于其在位时'),
        ('Arybbas', '阿里巴斯', -370, -343, BAS, MON, 'circa', 'exact', PR, 'co-ruler until 357; deposed by Philip II in favour of Alexander I', '前357年以前为共治王；腓力二世废之而立亚历山大一世'),
        ('Alexander I', '亚历山大一世', -343, -331, BAS, MON, 'exact', 'exact', C, 'the Molossian, brother of Olympias; killed at Pandosia in Italy', '摩洛西亚人，奥林匹娅斯之弟；战死意大利之潘多西亚'),
        ('Aeacides', '埃阿喀得斯', -331, -317, BAS, MON, 'exact', 'exact', PR, 'first reign; expelled by the Epirotes in alliance with Cassander', '第一次在位；为与卡山德结盟之伊庇鲁斯人所逐'),
        ('Neoptolemus II', '涅俄普托勒摩斯二世', -317, -313, BAS, MON, 'exact', 'exact', DI, 'first reign, while Cassander\'s governor Lyciscus held Epirus', '第一次在位，时卡山德之总督吕基斯库斯据伊庇鲁斯'),
        ('Aeacides', '埃阿喀得斯', -313, -313, BAS, MON, 'exact', 'exact', PR, 'second reign, killed in battle', '第二次在位，战死'),
        ('Alcetas II', '阿尔凯塔斯二世', -313, -307, BAS, MON, 'exact', 'exact', PR, 'killed by his subjects (enwiki 306)', '为其臣民所杀（英文维基作前306年）'),
        ('Pyrrhus', '皮洛士', -307, -302, BAS, MON, 'exact', 'exact', C, 'first reign, installed by Glaukias of the Taulantii at twelve', '第一次在位，十二岁时为陶兰提之格劳基亚斯所立'),
        ('Neoptolemus II', '涅俄普托勒摩斯二世', -302, -297, BAS, MON, 'exact', 'exact', PR, 'second reign; killed by Pyrrhus', '第二次在位；为皮洛士所杀'),
        ('Pyrrhus', '皮洛士', -297, -272, BAS, MON, 'exact', 'exact', C, 'second reign; also king of Macedon 288–284 and 274–272 (phases, R5 b); killed at Argos', '第二次在位；前288—前284年与前274—前272年兼马其顿王（阶段，R5 b）；战死阿尔戈斯'),
        ('Alexander II', '亚历山大二世', -272, -255, BAS, MON, 'exact', 'circa', C, 'invaded Macedon (262), driven out and restored by the Acarnanians', '入侵马其顿（前262年），被逐后借阿卡纳尼亚人复位'),
        ('Pyrrhus II', '皮洛士二世', -255, -237, BAS, MON, 'circa', 'circa', PR, 'a minor under his mother\'s regency', '幼主，由其母摄政'),
        ('Olympias II', '奥林匹娅斯二世', -255, -239, 'title.queen_regent', RGT, 'circa', 'floruit', DI, 'widow of Alexander II, regent for Pyrrhus II and Ptolemy; attested until at least 239', '亚历山大二世之遗孀，为皮洛士二世与托勒密摄政；至少至前239年见于记载'),
        ('Ptolemy', '托勒密', -237, -234, BAS, MON, 'circa', 'circa', PR, 'brother of Pyrrhus II', '皮洛士二世之弟'),
        ('Pyrrhus III', '皮洛士三世', -234, -234, BAS, MON, 'circa', 'circa', DI, 'son of Pyrrhus II; reign of months', '皮洛士二世之子；在位数月'),
        ('Deidamia II', '戴达米亚二世', -234, -233, 'title.queen', MON, 'circa', 'exact', PR, 'queen regnant, the last Aeacid; murdered at Ambracia', '女王，末代埃阿喀得斯；于安布拉基亚遇害')]:
    R(EPI, None, en, zh, s, e, ti, ro, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_EPI, lst=LE)
# ---- Achaean strategoi (D3 a): the enwiki list (one-year terms from the spring election; y–y−1 BCE written as start −y, end −(y−1))
LAC = ('enwiki "Achaean League" (list of strategoi)', '英文维基“亚该亚同盟”（将军列表）')
ZH_S = {'Margos of Keryneia': '刻律涅亚之马尔戈斯', 'Aratus of Sicyon': '西锡安之阿拉图斯', 'Aegialeas': '埃吉阿勒阿斯', 'Dioedas': '狄俄伊达斯', 'Lydiadas of Megalopolis': '大城之吕狄阿达斯',
        'Aristomachos of Argos': '阿尔戈斯之阿里斯托马科斯', 'Hyperbatas': '许佩尔巴塔斯', 'Timoxenos': '提摩克塞诺斯', 'Aratus the Younger of Sicyon': '西锡安之小阿拉图斯', 'Epiratos of Pharae': '法赖之厄庇拉托斯',
        'Euryleon of Aegium': '埃吉翁之欧律勒翁', 'Kykliadas of Pharae': '法赖之库克利阿达斯', 'Philopoemen of Megalopolis': '大城之菲洛波门', 'Nikias': '尼基阿斯', 'Lysippos': '吕西波斯',
        'Aristainos of Megalopolis': '大城之阿里斯泰诺斯', 'Nikostratos of Achaia': '亚该亚之尼科斯特拉托斯', 'Theoxenos': '忒奥克塞诺斯', 'Diophanes of Megalopolis': '大城之狄俄法涅斯',
        'Lycortas of Megalopolis': '大城之吕科尔塔斯', 'Archon of Aegeira': '埃盖拉之阿尔孔', 'Hyperbatos': '许佩尔巴托斯', 'Kallikrates of Leontion': '勒翁提翁之卡利克拉忒斯',
        'Apollonidas of Sicyon': '西锡安之阿波罗尼达斯', 'Aenetidas': '埃涅提达斯', 'Xenarchus': '克塞纳尔科斯', 'Menalkidas of Sparta': '斯巴达之墨纳尔基达斯', 'Diaeos of Megalopolis': '大城之狄埃俄斯',
        'Damokritos': '达摩克里托斯', 'Kritolaos of Megalopolis': '大城之克里托劳斯'}
STRAT = ('Margos of Keryneia|256|255|the first sole strategos;Aratus of Sicyon|245|244|;Aratus of Sicyon|243|242|took Acrocorinth;Aegialeas|242|241|?;Aratus of Sicyon|241|240|;'
         'Aratus of Sicyon|239|238|;Aratus of Sicyon|237|236|;Dioedas|236|235|or 244–243;Aratus of Sicyon|235|234|;Lydiadas of Megalopolis|234|233|;Aratus of Sicyon|233|232|;'
         'Lydiadas of Megalopolis|232|231|;Aratus of Sicyon|231|230|;Lydiadas of Megalopolis|230|229|;Aratus of Sicyon|229|228|;Aristomachos of Argos|228|227|;Aratus of Sicyon|227|226|;'
         'Hyperbatas|226|225|;Timoxenos|225|224|Aratus held the exceptional office of strategos autokrator;Aratus of Sicyon|224|223|;Timoxenos|223|222|?;Aratus of Sicyon|222|221|;'
         'Timoxenos|221|220|;Aratus of Sicyon|220|219|;Aratus the Younger of Sicyon|219|218|;Epiratos of Pharae|218|217|;Aratus of Sicyon|217|216|;Timoxenos|216|215|;Aratus of Sicyon|215|214|;'
         'Aratus of Sicyon|213|213|died before the end of his year;Euryleon of Aegium|211|210|;Kykliadas of Pharae|210|209|;Philopoemen of Megalopolis|209|208|;Nikias|208|207|;'
         'Philopoemen of Megalopolis|207|206|;Lysippos|202|201|?;Philopoemen of Megalopolis|201|200|;Kykliadas of Pharae|200|199|;Aristainos of Megalopolis|199|198|;'
         'Nikostratos of Achaia|198|197|;Theoxenos|197|196|?;Aristainos of Megalopolis|195|194|;Philopoemen of Megalopolis|193|192|;Diophanes of Megalopolis|192|191|;'
         'Philopoemen of Megalopolis|191|190|;Philopoemen of Megalopolis|189|188|;Philopoemen of Megalopolis|187|186|;Aristainos of Megalopolis|186|185|;Lycortas of Megalopolis|185|184|;'
         'Archon of Aegeira|184|183|;Philopoemen of Megalopolis|183|182|killed in office by the Messenians;Lycortas of Megalopolis|182|181|;Hyperbatos|181|180|;Kallikrates of Leontion|180|179|;'
         'Apollonidas of Sicyon|178|178|c.;Aenetidas|176|176|c.;Xenarchus|175|174|;Archon of Aegeira|172|171|;Archon of Aegeira|170|169|;Menalkidas of Sparta|151|150|;Diaeos of Megalopolis|150|149|;'
         'Damokritos|149|148|;Diaeos of Megalopolis|148|147|;Kritolaos of Megalopolis|147|146|killed in the Achaean War;Diaeos of Megalopolis|146|146|replaced Kritolaos, killed himself after Corinth')
XZ = {'the first sole strategos': '首位独任将军', 'took Acrocorinth': '夺阿克罗科林斯', '?': '存疑', 'or 244–243': '或作前244—前243年', 'died before the end of his year': '任期未满而卒',
      'Aratus held the exceptional office of strategos autokrator': '阿拉图斯任全权将军之特别职位', 'killed in office by the Messenians': '在任时为美塞尼亚人所杀', 'c.': '约数',
      'killed in the Achaean War': '战死于亚该亚战争', 'replaced Kritolaos, killed himself after Corinth': '继克里托劳斯；科林斯陷落后自杀'}
N_STRAT = 0
for item in STRAT.split(';'):
    en, s, e, x = item.split('|')
    s, e = -int(s), -int(e)
    cert = DI if x in ('?', 'or 244–243', 'c.') else PR if s > -200 or x else C
    R(ACH, None, en, ZH_S[en], s, e, STR, HOS, cert=cert, sp='circa' if x == 'c.' else 'exact', ep='circa' if x == 'c.' else 'exact',
      x_en=('annual term ' + (f'{-s}/{-e}' if s != e else f'{-s}') + ' BCE' + (f'; {x}' if x and x != 'c.' else '')),
      x_zh=('年任期，前' + (f'{-s}/{-e}' if s != e else f'{-s}') + '年' + (f'；{XZ[x]}' if x and x != 'c.' else '')), src=W_ACH, lst=LAC)
    N_STRAT += 1
assert N_STRAT == 65, N_STRAT
# ---- Odrysian kingdom: enwiki "List of rulers of Thrace and Dacia" (Odrysian section) with EBSCO and Archibald
LO = ('enwiki "List of rulers of Thrace and Dacia" (Odrysian kings)', '英文维基“色雷斯与达契亚统治者列表”（奥德里西亚诸王）')
def O_(rid, en, zh, s, e, cert, sp='exact', ep='exact', xe='', xz='', role=MON):
    R(ODR, rid, en, zh, s, e, KING, role, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_ODR, lst=LO)
O_('R002356', 'Teres I', None, -480, -431, DI, 'circa', 'circa', 'founder; his dates are given as 480, 450 or 430 for the start', '开国者；其即位年或作前480、前450或前430年')
O_(None, 'Sparatocus', '斯帕拉托科斯', -465, -431, DI, 'circa', 'circa', 'son of Teres I, the first Odrysian ruler with known coinage, perhaps co-ruler (c. 465?–by 431) (added)', '忒勒斯一世之子，首位有钱币传世之奥德里西亚统治者，或为共治者（约前465?—前431年以前）（补入）')
O_('R002357', 'Sitalces', None, -431, -424, C, 'circa', 'exact', 'by 431–424; killed fighting the Triballi', '前431年以前—前424年；战死于对特里巴利人之役')
O_('R002358', 'Seuthes I', None, -424, -410, PR, 'exact', 'circa', 'nephew of Sitalces; attested to 411 and thought to have abdicated then (the list gives 424–396)', '西塔尔凯斯之侄；见于记载至前411年，或于此时退位（列表作前424—前396年）')
O_('R002359', 'Amadocus I', None, -405, -390, PR, 'circa', 'circa', 'by 405–after 390 (legacy row 410–390)', '前405年以前—前390年以后（原行作前410—前390年）')
O_('R002360', 'Seuthes II', None, -405, -387, PR, 'circa', 'circa', 'son of Maesades, paradynast in eastern Thrace, employer of Xenophon\'s Ten Thousand; by 405–after 387 (legacy row 405–391)', '梅萨德斯之子，色雷斯东部之副王，雇用色诺芬之万人军；前405年以前—前387年以后（原行作前405—前391年）')
O_('R002361', 'Hebryzelmis', None, -386, -384, PR, 'circa', 'exact', 'attested c. 386 (legacy row 390–384)', '约前386年见于记载（原行作前390—前384年）')
O_('R002362', 'Cotys I', None, -384, -360, C, xe='murdered in 360 (legacy row ended 359)', xz='前360年遇刺（原行止于前359年）')
O_('R002365', 'Cersobleptes', None, -360, -341, C, xe='son of Cotys I, king in eastern Thrace; deposed by Philip II (legacy row began 359)', xz='科提斯一世之子，色雷斯东部之王；为腓力二世所废（原行始于前359年）')
O_('R002363', 'Berisades', None, -359, -352, PR, xe='rival of Cersobleptes in western Thrace', xz='色雷斯西部之凯尔索布勒普忒斯对手')
O_('R002364', 'Amadocus II', None, -359, -351, PR, xe='son of Amadocus I, king in central Thrace', xz='阿马多库斯一世之子，色雷斯中部之王')
O_('R002366', 'Cetriporis', None, -358, -347, PR, xe='son of Berisades, king in western Thrace', xz='贝里萨德斯之子，色雷斯西部之王')
R(ODR, 'R002367', 'Teres III', None, -351, -342, KING, MON, cert=PR, x_en='son of Amadocus II, king in central Thrace until Philip II\'s conquest; numbered II in some works', x_zh='阿马多库斯二世之子，色雷斯中部之王，至腓力二世征服；部分著作编为二世', src=W_ODR, lst=LO, alt_en='Teres II', alt_zh='忒勒斯二世')
# ---- Illyrian kingdom (Ardiaean–Labeatan): enwiki "List of rulers of Illyria" with livius and Hammond
LI = ('enwiki "List of rulers of Illyria" (Ardiaean–Labeatan rulers)', '英文维基“伊利里亚统治者列表”（阿尔迪埃—拉贝阿特统治者）')
for rid, s, e, sp, ep, cert, xe, xz in [
        ('R002529', -260, -250, 'circa', 'circa', PR, 'father of Agron; a reign of peace (c. 260–250)', '阿格隆之父；在位期间太平（约前260—前250年）'),
        ('R002530', -250, -231, 'circa', 'exact', C, 'united the southern Illyrian tribes; died 231 after the victory at Medion (legacy row ended 231)', '统一南伊利里亚诸部；前231年梅迪翁之胜后卒'),
        ('R002531', -231, -227, 'exact', 'circa', C, 'widow of Agron, regent for Pinnes; submitted to Rome (228/227)', '阿格隆之遗孀，为皮内斯摄政；向罗马屈服（前228/227年）'),
        ('R002532', -231, -217, 'exact', 'circa', PR, 'son of Agron, a minor under the regencies of Teuta, Demetrius and Scerdilaidas', '阿格隆之子，幼年由特乌塔、德米特里与斯凯尔迪拉伊达斯摄政'),
        ('R002533', -222, -219, 'circa', 'exact', PR, 'Roman client ruler of the coast, then regent for Pinnes; fled to Philip V after the Second Illyrian War', '罗马所立之沿海统治者，后为皮内斯摄政；第二次伊利里亚战争后投奔腓力五世'),
        ('R002534', -218, -206, 'circa', 'circa', PR, 'son of Pleuratus II (enwiki also 212–206); allied with Rome against Macedon', '普琉拉图斯二世之子（英文维基亦作前212—前206年）；与罗马结盟抗马其顿'),
        ('R002535', -205, -181, 'circa', 'circa', C, 'son of Scerdilaidas, associated from 212; rewarded by Rome with Macedonian lands (196)', '斯凯尔迪拉伊达斯之子，前212年起共治；获罗马以马其顿之地酬赏（前196年）'),
        ('R002536', -181, -168, 'circa', 'exact', C, 'of the Labeatae; captured by the Romans at Scodra', '拉贝阿特人；于斯库台为罗马人所俘')]:
    r_ = row(rid)
    R(ILL, rid, r_['name_en'], None, s, e, r_['title_id'], r_['role'], cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_ILL, lst=LI)
# ---- Dardanian kingdom
LD = ('enwiki "List of rulers of Illyria" (Dardanian rulers) and "Kingdom of Dardania"', '英文维基“伊利里亚统治者列表”（达达尼亚统治者）与“达达尼亚王国”')
R(DAR, 'R002770', 'Longarus', None, -231, -206, KING, MON, cert=PR, sp='circa', ep='circa', x_en='invaded the Illyrian kingdom (229); allied with Rome against Macedon', x_zh='入侵伊利里亚王国（前229年）；与罗马结盟抗马其顿', src=W, lst=LD)
R(DAR, 'R002771', 'Bato', None, -206, -176, KING, MON, cert=PR, sp='circa', ep='circa', x_en='fought beside Rome in the Second Macedonian War', x_zh='于第二次马其顿战争中助罗马作战', src=W, lst=LD)
R(DAR, 'R002772', 'Monunius II', None, -176, -167, KING, MON, cert=PR, sp='circa', ep='circa', x_en='repelled the Bastarnae (175); the last recorded Dardanian king', x_zh='击退巴斯塔奈人（前175年）；末位见于记载之达达尼亚王', src=W, lst=LD)
# ---- Dacia
LDC = ('enwiki "Dacia" and "List of rulers of Thrace and Dacia" (Getic and Dacian)', '英文维基“达契亚”与“色雷斯与达契亚统治者列表”（盖塔与达契亚）')
for rid, s, e, sp, ep, cert, xe, xz in [
        ('R002899', -82, -44, 'circa', 'exact', C, 'united the Getae and Dacians; assassinated (44)', '统一盖塔人与达契亚人；遇刺（前44年）'),
        ('R002900', -40, -9, 'circa', 'circa', DI, 'king in the Banat or the Sarmizegetusa line (c. 40–c. 9 BCE); enwiki\'s infobox follows Jordanes and gives Deceneus 44–27 instead', '巴纳特一带之王或萨尔米泽杰图萨一系（约前40—约前9年）；英文维基信息框从约尔达内斯，代之以德凯涅乌斯（前44—前27年）'),
        ('R002901', -9, 30, 'circa', 'circa', DI, 'priest-king (Jordanes; 27 BCE–29 CE in the infobox)', '祭司王（约尔达内斯；信息框作前27年—29年）'),
        ('R002902', 30, 70, 'circa', 'circa', PR, 'c. 30–70 (the infobox gives 29–69)', '约30—70年（信息框作29—69年）'),
        ('R002903', 69, 87, 'circa', 'exact', PR, 'c. 69–87; ceded the throne to Decebalus', '约69—87年；让位于德切巴卢斯'),
        ('R002904', 87, 106, 'exact', 'exact', C, 'reunited Dacia; killed himself as Trajan took Sarmizegetusa (Britannica gives his reign from 85)', '重新统一达契亚；图拉真攻陷萨尔米泽杰图萨时自杀（不列颠百科作85年起在位）')]:
    r_ = row(rid)
    R(DAC, rid, r_['name_en'], None, s, e, KING, MON, cert=cert, sp=sp, ep=ep, x_en=xe, x_zh=xz, src=W_DAC, lst=LDC)
assert USED == LEG_RIDS, sorted(LEG_RIDS - USED)
# ---- new polities' rulers
R(TYL, None, 'Comontorius', '科蒙托里乌斯', -277, '', KING, MON, cert=PR, sp='circa', x_en='led the Celts who settled at Tylis and imposed tribute on Byzantium (Polybius 4.46); end of reign unknown',
  x_zh='率凯尔特人定居提利斯并向拜占庭征贡（波利比乌斯4.46）；在位终年不详', src=W_TYL, lst=('enwiki "Tylis", "Comontorius"', '英文维基“提利斯”“科蒙托里乌斯”'))
R(TYL, None, 'Cavarus', '卡瓦鲁斯', '', -212, KING, MON, cert=PR, ep='circa', x_en='the last king; a man of regal character (Polybius 8.24); his kingdom destroyed by the Thracians; Orsoaltius and Cersibaulus, known from coins, are not entered',
  x_zh='末代国王；具王者风度（波利比乌斯8.24）；其国为色雷斯人所灭；仅见于钱币之奥尔索阿尔提乌斯与刻尔西鲍卢斯不录', src=W_TYL, lst=('enwiki "Tylis", "Cavarus"', '英文维基“提利斯”“卡瓦鲁斯”'))
R(BAR, None, 'Bardylis', '巴尔迪利斯', -393, -358, KING, MON, cert=C, sp='circa', x_en='founder of the first attested Illyrian dynasty; killed by Philip II at over ninety', x_zh='首个可考伊利里亚王朝之建立者；九十余岁时为腓力二世所杀',
  src=W_IL, lst=('enwiki "Bardylis"', '英文维基“巴尔迪利斯”'))
R(TAU, None, 'Pleuratus I', '普琉拉图斯一世', -356, -335, KING, MON, cert=DI, sp='circa', ep='circa', x_en='fought Philip II (344); father of Glaukias', x_zh='与腓力二世交战（前344年）；格劳基亚斯之父',
  src=W_IL, lst=('enwiki "List of rulers of Illyria"', '英文维基“伊利里亚统治者列表”'))
R(TAU, None, 'Glaukias', '格劳基亚斯', -335, -295, KING, MON, cert=PR, sp='circa', ep='circa', x_en='king of the Taulantii; installed Pyrrhus in Epirus (307); still reigning in 302', x_zh='陶兰提人之王；立皮洛士于伊庇鲁斯（前307年）；前302年仍在位',
  src=W_IL, lst=('enwiki "Glaucias of Taulantii"', '英文维基“陶兰提之格劳基亚斯”'), alt_en='Glaucias', alt_zh='格劳基亚斯')
R(SEU, None, 'Seuthes III', '塞乌忒斯三世', -330, -295, KING, MON, cert=PR, sp='circa', ep='circa', x_en='securely attested 324–312; livius gives 331–c. 300, Lehmann c. 330–295; founder of Seuthopolis',
  x_zh='确切见于记载者为前324—前312年；livius作前331—约前300年，莱曼作约前330—前295年；修斯城之建立者', src=W_SEU, lst=('enwiki "Seuthes III"', '英文维基“塞乌忒斯三世”'))
R(AND, None, 'Andriscus', '安德里斯库斯', -149, -148, BAS, MON, cert=C, x_en='styled Philip VI, claiming to be a son of Perseus; captured by Metellus, executed after his triumph (146)',
  x_zh='号腓力六世，自称珀尔修斯之子；为梅特卢斯所俘，凯旋式后被处死（前146年）', src=W + ';' + UU_DYN, lst=('enwiki "Andriscus"', '英文维基“安德里斯库斯”'), alt_en='Philip VI', alt_zh='腓力六世')

# ------------------------------------------------------------------ 5. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, nen='', nzh='', cert='probable', src=W, primary=None):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else int(sps[-1]['end'])
    pieces = [(max(lo, int(x['start'])), min(hi, int(x['end']))) for x in sps if max(lo, int(x['start'])) <= min(hi, int(x['end']))]
    longest = max(pieces, key=lambda p: p[1] - p[0])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    has_primary = any(r['polity_id'] == pid and r['attribute'] == attr and r['is_primary'] == T for r in d.t['polity_attributes'])
    pr = primary if primary is not None else (F if has_primary else T)
    for p in pieces:
        d.add_attribute(pid, attr, val, role, start=p[0], end=p[1], is_primary=pr if p == longest else F, source=src, **kw)
GT, REL, LANG, ETH, CAP, OFF = 'government_type', 'religion', 'language', 'ethnic_group', 'capital', 'official'
GRK, AGR, GRR = 'eth.greek', 'lang.ancient_greek', 'rel.ancient_greek_polytheism'
for pid, (en, zh) in {MAC: ('Macedonians, a Greek people with their own dialect', '马其顿人，操自身方言之希腊民族'), ANT: ('Macedonian and Greek ruling class', '马其顿与希腊统治阶层'),
                      LYS: ('Macedonian and Greek ruling class over Thracians and Anatolians', '马其顿与希腊统治阶层，治色雷斯人与安纳托利亚人'), EPI: ('Epirote Greeks (Molossians, Thesprotians, Chaonians)', '伊庇鲁斯希腊人（摩洛西亚人、塞斯普罗提亚人、卡奥尼亚人）'),
                      EPL: ('Epirote Greeks', '伊庇鲁斯希腊人'), AET: ('Aetolians', '埃托利亚人'), ACH: ('Achaeans and the other Peloponnesian Greeks of the league', '亚该亚人及同盟中其他伯罗奔尼撒希腊人'),
                      RHO: ('Rhodian Greeks (Dorians)', '罗得希腊人（多利斯人）'), AND: ('Macedonians', '马其顿人')}.items():
    A(pid, ETH, GRK, 'ruling', N_, N_, en, zh, cert='certain' if pid != MAC else 'probable')
    A(pid, REL, GRR, OFF, N_, N_, 'The cults of the Greek gods' + (' (Zeus of Dodona)' if pid in (EPI, EPL) else ' (Helios)' if pid == RHO else ' (Apollo of Thermon)' if pid == AET else ' (Zeus Homarios)' if pid == ACH else ''),
      '希腊诸神之祭祀' + ('（多多纳之宙斯）' if pid in (EPI, EPL) else '（赫利俄斯）' if pid == RHO else '（忒尔蒙之阿波罗）' if pid == AET else '（宙斯·霍马里奥斯）' if pid == ACH else ''), cert='certain')
for pid, (en, zh) in {MAC: ('Macedonian Greek; Attic and Koine Greek at court from the 5th century', '马其顿希腊语；5世纪起宫廷用阿提卡与通用希腊语'), ANT: ('Koine Greek', '通用希腊语'), LYS: ('Koine Greek', '通用希腊语'),
                      EPI: ('Epirote (Northwest) Greek; Koine in the decrees later', '伊庇鲁斯（西北）希腊语；后期法令用通用希腊语'), EPL: ('Epirote (Northwest) Greek and Koine', '伊庇鲁斯（西北）希腊语与通用希腊语'),
                      AET: ('Northwest Doric and the Northwest Doric Koine', '西北多利斯语与西北多利斯通用语'), ACH: ('Achaean Doric Koine', '亚该亚多利斯通用语'), RHO: ('Rhodian Doric Greek', '罗得多利斯希腊语'),
                      AND: ('Koine Greek', '通用希腊语')}.items():
    A(pid, LANG, AGR, OFF, N_, N_, en, zh, cert='certain')
for pid in (ODR, SEU):
    A(pid, ETH, 'eth.thracian', 'ruling', N_, N_, 'Odrysian Thracians', '奥德里西亚色雷斯人', cert='certain', src=W_ODR if pid == ODR else W_SEU)
    A(pid, LANG, 'lang.thracian', OFF, N_, N_, 'Thracian; Greek used in inscriptions and on coins', '色雷斯语；铭文与钱币用希腊文', cert='probable', src=W_ODR if pid == ODR else W_SEU)
    A(pid, REL, 'rel.thracian_polytheism', OFF, N_, N_, 'Thracian religion (the royal cult and Orphic rites)', '色雷斯宗教（王室祭祀与俄耳甫斯秘仪）', cert='probable', src=W_ODR if pid == ODR else W_SEU)
for pid in (ILL, BAR, TAU):
    A(pid, ETH, 'eth.illyrian', 'ruling', N_, N_, {ILL: 'Ardiaei and Labeatae', BAR: 'Southern Illyrian tribes (Dassaretae, Enchele)', TAU: 'Taulantii'}[pid], {ILL: '阿尔迪埃人与拉贝阿特人', BAR: '南伊利里亚诸部（达萨雷泰人、恩凯莱人）', TAU: '陶兰提人'}[pid], cert='certain' if pid != BAR else 'probable', src=W_ILL)
    A(pid, LANG, 'lang.illyrian', OFF, N_, N_, 'Illyrian (Greek on coins and inscriptions)', '伊利里亚语（钱币与铭文用希腊文）', cert='probable', src=W_ILL)
    A(pid, REL, 'rel.illyrian_polytheism', OFF, N_, N_, 'Illyrian religion', '伊利里亚宗教', cert='probable', src=W_ILL)
A(DAR, ETH, 'eth.dardani', 'ruling', N_, N_, 'Dardani', '达达尼人', cert='certain')
A(DAR, LANG, 'lang.dardanian', OFF, N_, N_, 'The Dardanian language (unattested; Illyrian and Thracian names)', '达达尼亚语（无文献存世；人名兼有伊利里亚与色雷斯成分）', cert='disputed')
A(DAR, REL, 'rel.illyrian_polytheism', OFF, N_, N_, 'Palaeo-Balkan religion', '古巴尔干宗教', cert='disputed')
A(DAC, ETH, 'eth.dacian', 'ruling', N_, N_, 'Dacians and Getae', '达契亚人与盖塔人', cert='certain', src=W_DAC)
A(DAC, LANG, 'lang.dacian', OFF, N_, N_, 'Dacian (Greek and Latin letters on coins and vessels)', '达契亚语（钱币与器物用希腊与拉丁字母）', cert='probable', src=W_DAC)
A(DAC, REL, 'rel.thracian_polytheism', OFF, N_, N_, 'Getic and Dacian religion (Zalmoxis), led by the high priest', '盖塔与达契亚宗教（扎尔莫克西斯），由大祭司主持', cert='probable', src=W_DAC)
A(TYL, ETH, 'eth.balkan_celts', 'ruling', N_, N_, 'Celts settled in Thrace', '定居色雷斯之凯尔特人', cert='certain', src=W_TYL)
A(TYL, LANG, 'lang.gaulish', OFF, N_, N_, 'Continental Celtic of the Gaulish type (the kings\' names); Greek on the coins', '高卢型大陆凯尔特语（据王名）；钱币用希腊文', cert='disputed', src=W_TYL)
A(TYL, REL, 'rel.celtic_polytheism', OFF, N_, N_, 'Celtic religion', '凯尔特宗教', cert='probable', src=W_TYL)
# capitals
A(MAC, CAP, 'place.aegai', 'seat', -653, -400, 'Aegae, the old royal seat (royal burials continued there)', '艾加伊，旧王都（其后王陵仍在此）', cert='probable', src=W_MAC)
A(MAC, CAP, 'place.pella', 'seat', -400, -294, 'Pella, from Archelaus (c. 400)', '佩拉，自阿尔凯劳斯（约前400年）起', cert='certain', src=W_MAC)
A(ANT, CAP, 'place.pella', 'seat', -294, -168, 'Pella; Demetrias the royal base on the Gulf of Pagasae', '佩拉；德米特里阿斯为帕加塞湾之王家据点', cert='certain', src=W_ANT)
A(ANT, CAP, 'place.demetrias', 'secondary', -294, -197, 'Demetrias, founded by Demetrius (c. 294), until the Romans garrisoned it (196)', '德米特里阿斯，德米特里所建（约前294年），至罗马驻军（前196年）', cert='probable', src=W_ANT)
A(LYS, CAP, 'place.lysimachia', 'seat', -306, -277, 'Lysimachia, founded 309 on the Chersonese', '利西马其亚，前309年建于克森尼索', cert='certain', src=W_LYS)
A(EPI, CAP, 'place.passaron', 'seat', -370, -295, 'Passaron, the Molossian royal seat', '帕萨隆，摩洛西亚王居', cert='probable', src=W_EPI)
A(EPI, CAP, 'place.ambracia', 'seat', -295, -233, 'Ambracia, Pyrrhus\' capital from 295', '安布拉基亚，自前295年起为皮洛士之都', cert='certain', src=W_EPI)
A(EPL, CAP, 'place.phoenice', 'seat', N_, N_, 'Phoenice, the chief town of the Chaonians', '腓尼斯，卡奥尼亚人之首邑', cert='probable', src=W_EPI)
A(AET, CAP, 'place.thermon', 'seat', N_, N_, 'Thermon, the federal sanctuary and meeting place', '忒尔蒙，联邦圣所与集会之地', cert='certain', src=W_AET)
A(ACH, CAP, 'place.aegium', 'seat', N_, N_, 'Aegium, the federal meeting place (synods moved among the cities from 188)', '埃吉翁，联邦集会之地（前188年起集会轮于诸城）', cert='certain', src=W_ACH)
A(RHO, CAP, 'place.rhodes', 'seat', N_, N_, 'Rhodes, the city founded at the synoecism', '罗得城，统合时所建', cert='certain', src=W_RHO)
A(TYL, CAP, 'place.tylis', 'seat', N_, N_, 'Tylis near the eastern Haemus', '哈伊莫斯山东端附近之提利斯', cert='probable', src=W_TYL)
A(SEU, CAP, 'place.seuthopolis', 'seat', -320, -295, 'Seuthopolis, built about 320', '修斯城，约前320年建', cert='certain', src=W_SEU)
A(AND, CAP, 'place.pella', 'seat', N_, N_, 'Pella', '佩拉', cert='probable', src=W)
A(ODR, CAP, 'place.odrysa', 'seat', N_, N_, 'Uscudama (Odrysa, later Adrianople); the kings moved among residences', '乌斯库达马（奥德里萨，后之阿德里安堡）；诸王巡居多处王居', cert='disputed', src=W_ODR)
A(ILL, CAP, 'place.rhizon', 'seat', -260, -219, 'Rhizon on the Bay of Kotor, residence of Agron and Teuta', '科托尔湾之里宗，阿格隆与特乌塔之王居', cert='probable', src=W_ILL)
A(ILL, CAP, 'place.skodra', 'seat', -219, -168, 'Scodra, Gentius\' capital', '斯库台，根提乌斯之都', cert='certain', src=W_ILL)
A(DAR, CAP, 'place.scupi', 'seat', N_, N_, 'Scupi, the chief Dardanian town (the royal seat is not recorded)', '斯库皮，达达尼人之主要城镇（王居未见记载）', cert='disputed', src=W)
A(DAC, CAP, 'place.sarmizegetusa_regia', 'seat', N_, N_, 'Sarmizegetusa Regia (Burebista\'s seat may have been Argedava)', '萨尔米泽杰图萨（布雷比斯塔之王居或在阿尔盖达瓦）', cert='probable', src=W_DAC)
# government types (V24: changes only at phase starts)
for pid, src in [(MAC, W_MAC), (ANT, W_ANT), (LYS, W_LYS), (EPI, W_EPI), (ODR, W_ODR), (ILL, W_ILL), (DAR, W), (DAC, W_DAC), (TYL, W_TYL), (BAR, W_IL), (TAU, W_IL), (SEU, W_SEU), (AND, W)]:
    en, zh = {MAC: ('Hereditary kingship of the Argeads with the Macedonian army assembly acclaiming kings; regents for minors', '阿吉德家族世袭王权，马其顿军队大会拥立国王；幼主由摄政'),
              ANT: ('Hellenistic monarchy of the Antigonids with the Macedonian assembly and royal Friends', '安提柯王朝之希腊化君主制，设马其顿大会与王之朋友'),
              LYS: ('Hellenistic monarchy; from 281 kings acclaimed by the army', '希腊化君主制；前281年起国王由军队拥立'), EPI: ('Molossian kingship limited by oath to the Epirote assembly', '摩洛西亚王权，以誓约受伊庇鲁斯人大会约束'),
              ODR: ('Odrysian kingship over paradynasts and tribal chiefs', '奥德里西亚王权，统辖副王与部落首领'), ILL: ('Illyrian kingship over tribes and koina', '伊利里亚王权，统辖诸部落与共同体'),
              DAR: ('Tribal kingship; no kings recorded after 167', '部落王权；前167年后无王名可考'), DAC: ('Kingship with the high priest beside the king', '王权，大祭司辅佐国王'),
              TYL: ('Celtic kingship', '凯尔特王权'), BAR: ('Illyrian kingship', '伊利里亚王权'), TAU: ('Illyrian kingship', '伊利里亚王权'), SEU: ('Odrysian kingship on the Hellenistic model', '仿希腊化模式之奥德里西亚王权'),
              AND: ('Monarchy proclaimed by a claimant', '冒称者所建之君主制')}[pid]
    A(pid, GT, 'gov.mon', '', N_, N_, en, zh, cert='probable', src=src)
A(EPL, GT, 'gov.rep', '', N_, N_, 'Federal republic: assembly and synedrion of the Epirotes, strategoi', '联邦共和国：伊庇鲁斯人大会与议事会，将军', cert='probable', src=W_EPI)
A(AET, GT, 'gov.rep', '', N_, N_, 'Federal state: the Aetolian assembly twice a year, the council (synedrion), the annual strategos', '联邦国家：每年两次之埃托利亚大会、议事会与年任将军', cert='certain', src=W_AET)
A(ACH, GT, 'gov.rep', '', N_, N_, 'Federal state: synodos and council, ten damiourgoi, the annual strategos (one from c. 255)', '联邦国家：大会与议事会，十名德米乌尔戈伊，年任将军（约前255年起一名）', cert='certain', src=W_ACH)
A(RHO, GT, 'gov.rep', '', N_, N_, 'Republic of the Rhodians: assembly, council and prytaneis; democracy from 395 with a leading naval aristocracy', '罗得人之共和国：公民大会、议事会与主席团；前395年起民主，海军贵族居主导', cert='probable', src=W_RHO)

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase
for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(a, ay, aen, azh, p, py, pen, pzh, am='estimate', ac='disputed', asrc=W, pm='estimate', pc='disputed', psrc=W):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}); rough estimate.',
            f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）；粗略估计。')
G = dict(am='gis', ac='probable', asrc=CLIO)
MEAS = {
    MAC: [M(19, -520, 'Cliopatria "Macedonian Empire" 550–501 BCE: Lower Macedonia from Aegae', 'Cliopatria“Macedonian Empire”前550—前501年：以艾加伊为中心之下马其顿', 0.25, -520, 'Lower Macedonia', '下马其顿', **G),
          M(28.5, -490, 'Cliopatria 500–481 BCE: Macedonia to the Axios under Persia', 'Cliopatria前500—前481年：波斯治下至阿克西奥斯河之马其顿', 0.35, -490, 'Macedonia', '马其顿', **G),
          M(29.4, -430, 'Cliopatria 450–405 BCE: Macedonia to the Strymon', 'Cliopatria前450—前405年：至斯特里蒙河之马其顿', 0.5, -430, 'Macedonia', '马其顿', **G),
          M(218, -337, 'Cliopatria 337–334 BCE: Macedonia with Thessaly, Thrace, Chalcidice and Paeonia; the League of Corinth allies not counted', 'Cliopatria前337—前334年：马其顿连同色萨利、色雷斯、卡尔基狄克与派奥尼亚；科林斯同盟盟邦不计', 2.5, -337, 'Macedonia, Thessaly and Thrace', '马其顿、色萨利与色雷斯', **G),
          M(5200, -323, 'Taagepera 1979: the empire from Macedon to the Indus at Alexander\'s death', '塔格佩拉1979：亚历山大死时自马其顿至印度河之帝国', 25, -323, 'estimates of 20–30 million for the empire', '帝国人口估计2,000万—3,000万', am='published', ac='probable'),
          M(4700, -320, 'Cliopatria "Macedonian Empire" 323–319 BCE: the empire under the regents and satraps', 'Cliopatria“Macedonian Empire”前323—前319年：摄政与总督治下之帝国', 24, -320, 'the empire', '帝国', **G)],
    ANT: [M(800, -305, 'Antigonus I\'s Asia: Asia Minor, Syria, Phoenicia and Cyprus (Babylonia lost to Seleucus by 308)', '安提柯一世之亚洲：小亚细亚、叙利亚、腓尼基与塞浦路斯（巴比伦尼亚前308年已失于塞琉古）', 9, -305, 'Asia Minor and Syria', '小亚细亚与叙利亚'),
          M(128, -290, 'Cliopatria "Antigonid Dynasty" 291–285 BCE: Macedon, Thessaly and much of Greece under Demetrius', 'Cliopatria“Antigonid Dynasty”前291—前285年：德米特里治下之马其顿、色萨利与希腊大部', 2.2, -290, 'Macedon and Greece', '马其顿与希腊', **G),
          M(138, -275, 'Cliopatria "Antigonid Macedonia" 277–273 BCE', 'Cliopatria“Antigonid Macedonia”前277—前273年', 2.5, -275, 'Macedon, Thessaly and the garrisoned cities', '马其顿、色萨利及驻军诸城', **G),
          M(114, -200, 'Cliopatria 202–198 BCE: Macedon with Thessaly, Euboea and Aegean and Thracian holdings', 'Cliopatria前202—前198年：马其顿连同色萨利、优卑亚及爱琴海与色雷斯属地', 2.3, -200, 'Macedon and its holdings', '马其顿及属地', **G),
          M(50.1, -180, 'Cliopatria 197–171 BCE: Macedon confined to its own lands', 'Cliopatria前197—前171年：限于本土之马其顿', 1.2, -180, 'Macedonia proper', '马其顿本土', **G)],
    LYS: [M(489, -283, 'Cliopatria "Kingdom of Lysimachus" 283–282 BCE: Thrace, Macedon and western Asia Minor', 'Cliopatria“Kingdom of Lysimachus”前283—前282年：色雷斯、马其顿与小亚细亚西部', 7, -283, 'Thrace, Macedon and western Asia Minor', '色雷斯、马其顿与小亚细亚西部', **G),
          M(180, -280, 'Macedon and the Thracian coast under Keraunos (the Asian lands to the Seleucids)', '科劳诺斯治下之马其顿与色雷斯沿海（亚洲之地归塞琉古）', 2.4, -280, 'Macedon and Thrace', '马其顿与色雷斯')],
    EPI: [M(18, -330, 'Epirus: Molossia, Thesprotia and Chaonia', '伊庇鲁斯：摩洛西亚、塞斯普罗提亚与卡奥尼亚', 0.2, -330, 'Epirus', '伊庇鲁斯'),
          M(30, -295, 'Epirus with Ambracia, Amphilochia, Acarnania, Parauaea, Tymphaea and Corcyra', '伊庇鲁斯连同安布拉基亚、安菲洛基亚、阿卡纳尼亚、帕拉瓦埃亚、廷法埃亚与科西拉', 0.35, -295, 'enlarged Epirus', '扩大之伊庇鲁斯'),
          M(65, -286, 'Epirus with western Macedonia and Thessaly', '伊庇鲁斯连同马其顿西部与色萨利', 0.9, -286, 'Epirus and western Macedonia', '伊庇鲁斯与马其顿西部'),
          M(45, -277, 'Epirus with the Greek cities of Sicily under Pyrrhus (the Italian allies not counted)', '伊庇鲁斯连同皮洛士治下之西西里希腊诸城（意大利盟邦不计）', 0.8, -277, 'Epirus and Greek Sicily', '伊庇鲁斯与西西里希腊城市'),
          M(94, -273, 'Epirus with Thessaly and the Macedonian interior', '伊庇鲁斯连同色萨利与马其顿内陆', 1.4, -273, 'Epirus, Thessaly and inner Macedon', '伊庇鲁斯、色萨利与马其顿内陆'),
          M(29, -260, 'Epirus with Ambracia and Acarnania', '伊庇鲁斯连同安布拉基亚与阿卡纳尼亚', 0.33, -260, 'Epirus', '伊庇鲁斯')],
    EPL: [M(15, -225, 'Epirus without Ambracia and western Acarnania', '伊庇鲁斯，不含安布拉基亚与阿卡纳尼亚西部', 0.18, -225, 'Epirus', '伊庇鲁斯', asrc=W_EPI, psrc=W_EPI),
          M(16, -180, 'Epirus with Atintania (205)', '伊庇鲁斯连同阿廷塔尼亚（前205年）', 0.2, -180, 'Epirus; 150,000 enslaved in 167', '伊庇鲁斯；前167年十五万人被掳为奴', asrc=W_EPI, psrc=W_EPI)],
    AET: [M(10.3, -225, 'Cliopatria "Aetolian League" 225–211 BCE: Aetolia, Locris, Phocis, Doris, Malis and Achaia Phthiotis', 'Cliopatria“Aetolian League”前225—前211年：埃托利亚、洛克里斯、福基斯、多里斯、马利斯与弗提奥蒂斯亚该亚', 0.3, -225, 'central Greece', '希腊中部', **G),
          M(11.8, -208, 'Cliopatria 208–207 BCE', 'Cliopatria前208—前207年', 0.34, -208, 'central Greece', '希腊中部', **G)],
    ACH: [M(2.7, -260, 'Cliopatria "Achaean League" 264–257 BCE: the Achaean cities', 'Cliopatria“Achaean League”前264—前257年：亚该亚诸城', 0.1, -260, 'Achaea', '亚该亚', **G),
          M(11.8, -220, 'Cliopatria 225–211 BCE: Achaea, Sicyon, Corinth, Megalopolis, Argos and Arcadian cities', 'Cliopatria前225—前211年：亚该亚、西锡安、科林斯、大城、阿尔戈斯与阿卡迪亚诸城', 0.5, -220, 'the league\'s cities', '同盟诸城', **G),
          M(21.4, -190, 'the whole Peloponnese (21,400 km²) after Sparta, Elis and Messenia joined (Cliopatria keeps 11.8)', 'Sparta、埃利斯与美塞尼亚入盟后之全伯罗奔尼撒（21,400平方公里；Cliopatria仍作11.8）', 0.8, -190, 'the Peloponnese', '伯罗奔尼撒', am='derived', ac='probable')],
    RHO: [M(1.6, -380, 'the island of Rhodes (1,400 km²) with islets and a small Peraea', '罗得岛（1,400平方公里）连同小岛与小块佩赖亚', 0.07, -380, 'the Rhodian citizens, metics and slaves', '罗得公民、外邦人与奴隶', asrc=W_RHO, psrc=W_RHO),
          M(3.5, -200, 'Rhodes, the Peraea and the Dodecanese islands (Karpathos, Nisyros, Telos, Syme, Chalke)', '罗得、佩赖亚与多德卡尼斯诸岛（卡尔帕索斯、尼西罗斯、蒂洛斯、锡米、哈尔基）', 0.15, -200, 'Rhodes and its dependencies', '罗得及属地', asrc=W_RHO, psrc=W_RHO),
          M(25.8, -180, 'Cliopatria "Rhodes" 188–171 BCE: with Lycia and Caria south of the Maeander', 'Cliopatria“Rhodes”前188—前171年：连同吕基亚与迈安德河以南之卡里亚', 0.6, -180, 'with Lycia and southern Caria', '连同吕基亚与卡里亚南部', **G),
          M(3.3, -100, 'Rhodes, the incorporated Peraea and the islands', '罗得、并入之佩赖亚与诸岛', 0.13, -100, 'Rhodes and its dependencies', '罗得及属地', asrc=W_RHO, psrc=W_RHO)],
    TYL: [M(8, -250, 'eastern Thrace round Tylis (tributaries not counted)', '提利斯一带之色雷斯东部（纳贡者不计）', 0.1, -250, 'Celts and subject Thracians', '凯尔特人与臣属之色雷斯人', asrc=W_TYL, psrc=W_TYL)],
    BAR: [M(15, -370, 'Dassaretis with Upper Macedonia and Lynkestis', '达萨雷提斯连同上马其顿与林刻斯提斯', 0.2, -370, 'southern Illyria and Upper Macedonia', '南伊利里亚与上马其顿', asrc=W_IL, psrc=W_IL)],
    TAU: [M(6, -312, 'the Taulantian coast with Epidamnus and Apollonia (312)', '陶兰提沿海连同埃皮达姆诺斯与阿波罗尼亚（前312年）', 0.1, -312, 'the Taulantii and the two cities', '陶兰提人与二城', asrc=W_IL, psrc=W_IL)],
    SEU: [M(20, -320, 'the upper Thracian plain round Seuthopolis', '修斯城周围之上色雷斯平原', 0.2, -320, 'Odrysian Thrace', '奥德里西亚色雷斯', asrc=W_SEU, psrc=W_SEU)],
    AND: [M(48, -149, 'Macedonia (the four republics) with Thessaly', '马其顿（四共和国）连同色萨利', 1.0, -149, 'Macedonia', '马其顿')],
    ODR: [M(105, -430, 'Cliopatria "Odrysian Kingdom" 450–405 BCE: Thrace from the Strymon to the Danube and the Black Sea', 'Cliopatria“Odrysian Kingdom”前450—前405年：自斯特里蒙河至多瑙河与黑海之色雷斯', 1.0, -430, 'Thrace', '色雷斯', **G),
          M(106, -380, 'Cliopatria 404–367 BCE', 'Cliopatria前404—前367年', 0.9, -380, 'Thrace', '色雷斯', **G),
          M(102, -355, 'Cliopatria 366–351 BCE: the three Odrysian kingdoms together', 'Cliopatria前366—前351年：三奥德里西亚王国合计', 0.85, -355, 'Thrace', '色雷斯', **G)],
    ILL: [M(50, -235, 'Cliopatria "Illyrian Kingdom" 239–231 BCE: from the Neretva to Epirus', 'Cliopatria“Illyrian Kingdom”前239—前231年：自内雷特瓦河至伊庇鲁斯', 0.4, -235, 'the Illyrian tribes and cities', '伊利里亚诸部与城市', **G),
          M(46, -230, 'Cliopatria 230–226 BCE', 'Cliopatria前230—前226年', 0.38, -230, 'the Illyrian kingdom', '伊利里亚王国', **G),
          M(30, -190, 'the inner kingdom with Lissus and Scodra after the Roman protectorate over the coast', '罗马保护沿海后之内陆王国，连同利苏斯与斯库台', 0.3, -190, 'the Labeatae and Ardiaei', '拉贝阿特人与阿尔迪埃人', asrc=W_ILL, psrc=W_ILL)],
    DAR: [M(30, -200, 'Dardania: Kosovo with the Skopje basin and the upper Morava', '达达尼亚：科索沃连同斯科普里盆地与上摩拉瓦河', 0.1, -200, 'the Dardani', '达达尼人'),
          M(28, -100, 'Dardania without the Skopje basin', '达达尼亚，不含斯科普里盆地', 0.09, -100, 'the Dardani', '达达尼人')],
    DAC: [M(250, -50, 'Burebista\'s realm from the middle Danube to the Black Sea (the Greek cities included)', '布雷比斯塔自多瑙河中游至黑海之疆域（含希腊诸城）', 1.75, -50, 'enwiki 1.5–2.0 million', '英文维基150万—200万', asrc=W_DAC, psrc=W_DAC),
          M(60, 1, 'the kingdom of Sarmizegetusa in the Orăștie Mountains and Transylvania', '奥勒什蒂耶山与特兰西瓦尼亚之萨尔米泽杰图萨王国', 0.6, 1, 'one of four or five Dacian kingdoms', '四五个达契亚王国之一', asrc=W_DAC, psrc=W_DAC),
          M(150, 100, 'Decebalus\' reunited Dacia', '德切巴卢斯重新统一之达契亚', 1.0, 100, 'enwiki 0.65–1.2 million in 106', '英文维基106年为65万—120万', asrc=W_DAC, psrc=W_DAC)]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in NEWP + LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
OURS = {sid for pid in NEWP + LEG for sid, _, _ in ph_rows(pid)}
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] not in OURS and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (independent rough estimates that coincide).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（独立之粗略估计恰巧相同）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. relations
d.add_relation(MAC, ANT, 'merged_into', start=-294, certainty='certain', source=W_ANT, note_en='Demetrius I killed Alexander V and was acclaimed king of the Macedonians (R5 b)', note_zh='德米特里一世杀亚历山大五世而为马其顿人拥立为王（R5 b）')
d.add_relation(ANT, MAC, 'split_from', start=-306, certainty='probable', source=W_ANT, note_en='Antigonus I took the royal title over his part of Alexander\'s empire', note_zh='安提柯一世于其所据之亚历山大帝国部分称王')
d.add_relation(LYS, MAC, 'split_from', start=-306, certainty='probable', source=W_LYS, note_en='Lysimachus, satrap of Thrace, took the royal title', note_zh='色雷斯总督利西马科斯称王')
d.add_relation(LYS, ANT, 'merged_into', start=-277, certainty='probable', source=W_LYS, note_en='Antigonus II took Macedon after the battle of Lysimachia (D1 a)', note_zh='利西马其亚之役后安提柯二世取得马其顿（D1 a）')
d.add_relation(EPI, EPL, 'succeeded_by', start=-233, certainty='certain', source=W_EPI, note_en='The Epirotes set up a federal republic after the last Aeacid was murdered', note_zh='末代埃阿喀得斯遇害后伊庇鲁斯人建立联邦共和国')
d.add_relation(ODR, MAC, 'merged_into', start=-341, certainty='certain', source=W_ODR, note_en='Philip II conquered Thrace and deposed Cersobleptes', note_zh='腓力二世征服色雷斯并废凯尔索布勒普忒斯')
d.add_relation(SEU, LYS, 'vassal_of', start=-306, end=-295, certainty='disputed', source=W_SEU, note_en='Seuthes acknowledged Lysimachus\' overlordship after 313 while keeping his own army and coinage', note_zh='塞乌忒斯于前313年后承认利西马科斯之宗主权，而保有自身之军队与钱币')
d.add_relation(ACH, ROM, 'merged_into', start=-146, certainty='certain', source=W_ACH, note_en='Rome dissolved the league after the Achaean War', note_zh='亚该亚战争后罗马解散同盟')
d.add_relation(AND, ROM, 'merged_into', start=-148, certainty='certain', source=W, note_en='Metellus defeated Andriscus; Macedonia became a Roman province', note_zh='梅特卢斯击败安德里斯库斯；马其顿成为罗马行省')
d.add_relation(DAC, REM, 'merged_into', start=106, certainty='certain', source=W_DAC, note_en='Trajan conquered Dacia', note_zh='图拉真征服达契亚')
d.add_relation(DAR, ROM, 'merged_into', start=-28, certainty='probable', source=W, note_en='Marcus Licinius Crassus annexed Dardania', note_zh='马库斯·李锡尼·克拉苏吞并达达尼亚')

# ------------------------------------------------------------------ 8. events (§4a): starts, ends and phase boundaries; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
def mark(eid, pid, marks, role='party'):
    rows = [x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid]
    if rows:
        if rows[0]['marks'] != marks:
            d._note('set_event_polity', f'{eid};{pid}', f'marks {rows[0]["marks"] or "∅"} -> {marks}', W)
            rows[0]['marks'] = marks; d._touch('event_polities')
    else:
        d.link_event(eid, pid, role, marks, source=W)
PH_, ST_, EN_ = 'phase', 'start', 'end'
# existing events: Sellasia moves from Macedonia to the Antigonid kingdom; Ipsus, Corupedium, Apamea, the Lamian War and Rome's freeing of Lycia linked
d.unlink_event('E04652', MAC, reason='Sellasia (222) falls after Macedonia\'s end (294, R5 b); linked to the Antigonid kingdom', source=W_ANT)
mark('E04652', ANT, '')
mark('E04652', ACH, '')
mark('E02893', ANT, '')
mark('E02893', LYS, '')
mark('E02894', LYS, PH_)
mark('E04650', AET, ST_)
mark('E02899', RHO, PH_)
mark('E02901', RHO, PH_, role='affected')
EVS = [
    ('Proclamation of the Diadochi kings', '诸继业者称王', 'evt.succession', -306, -305, [(ANT, 'party', ST_), (LYS, 'party', ST_), (MAC, 'affected', '')],
     'After Demetrius\' naval victory at Salamis in Cyprus (306 BCE) Antigonus I and Demetrius took the royal title; Ptolemy, Seleucus, Lysimachus and Cassander followed (306–305).', '德米特里于塞浦路斯萨拉米斯海战获胜（前306年）后，安提柯一世与德米特里称王；托勒密、塞琉古、利西马科斯与卡山德相继称王（前306—前305年）。', {'source': W_ANT}),
    ('Demetrius I seizes Macedon', '德米特里一世夺取马其顿', 'evt.coup', -294, -294, [(MAC, 'affected', EN_), (ANT, 'party', PH_)],
     'Called in by Alexander V, Demetrius had him killed at Larissa and was acclaimed king by the Macedonian army (294 BCE).', '德米特里应亚历山大五世之召而来，于拉里萨杀之，为马其顿军队拥立为王（前294年）。', {'source': W_ANT}),
    ('Partition of Macedon (288 BC)', '马其顿之瓜分（前288年）', 'evt.partition', -288, -288, [(EPI, 'party', PH_), (LYS, 'party', ''), (ANT, 'affected', '')],
     'Pyrrhus and Lysimachus invaded Macedon from west and east; Demetrius\' army deserted and the two kings divided the kingdom (288 BCE).', '皮洛士与利西马科斯自东西两面入侵马其顿；德米特里之军倒戈，二王瓜分其国（前288年）。', {'source': W_LYS}),
    ('Lysimachus expels Pyrrhus from Macedon', '利西马科斯逐皮洛士出马其顿', 'evt.war', -284, -284, [(EPI, 'affected', PH_), (LYS, 'party', '')],
     'Lysimachus drove Pyrrhus out of his half of Macedon and Thessaly (285/284 BCE) and held the whole kingdom.', '利西马科斯将皮洛士逐出其所据之马其顿半部与色萨利（前285/284年），独据全国。', {'source': W_LYS, 'certainty': 'probable'}),
    ('Gallic invasion of the Balkans', '高卢人入侵巴尔干', 'evt.invasion', -279, -278, [(LYS, 'affected', ''), (AET, 'party', ''), (ANT, 'party', '')],
     'Celts under Bolgios killed Ptolemy Keraunos (early 279 BCE); Brennus\' host was turned back from Delphi by the Aetolians and Phocians (279–278).', '博尔吉奥斯所率凯尔特人杀托勒密·科劳诺斯（前279年初）；布伦努斯之众于德尔斐为埃托利亚人与福基斯人击退（前279—前278年）。', {'source': W_LYS}),
    ('Battle of Lysimachia', '利西马其亚之役', 'evt.battle', -277, -277, [(ANT, 'party', PH_), (LYS, 'affected', EN_), (TYL, 'party', ST_)],
     'Antigonus II ambushed and destroyed a Celtic army near Lysimachia (277 BCE) and was then acknowledged king of Macedon; Celts who survived the defeat founded the kingdom of Tylis.', '安提柯二世于利西马其亚附近伏击并歼灭凯尔特军（前277年），遂被承认为马其顿王；败余之凯尔特人建立提利斯王国。', {'source': W_ANT}),
    ('Pyrrhic War', '皮洛士战争', 'evt.war', -280, -275, [(EPI, 'party', ''), (ROM, 'party', '')],
     'Pyrrhus fought Rome for Tarentum (Heraclea 280, Asculum 279), campaigned against Carthage in Sicily (278–276) and withdrew after Beneventum (275 BCE).', '皮洛士为塔兰托与罗马作战（赫拉克利亚前280年、阿斯库路姆前279年），于西西里征讨迦太基（前278—前276年），贝内文图姆之役（前275年）后撤回。', {'source': W_EPI}),
    ('Pyrrhus\' invasion of Macedon (274 BC)', '皮洛士入侵马其顿（前274年）', 'evt.invasion', -274, -274, [(EPI, 'party', PH_), (ANT, 'affected', '')],
     'Returning from Italy, Pyrrhus defeated Antigonus II at the Aous and was acclaimed king in Thessaly and inner Macedon (274 BCE).', '皮洛士自意大利归来，于奥奥斯河击败安提柯二世，于色萨利与马其顿内陆受拥立为王（前274年）。', {'source': W_EPI}),
    ('Death of Pyrrhus at Argos', '皮洛士殁于阿尔戈斯', 'evt.battle', -272, -272, [(EPI, 'party', PH_), (ANT, 'party', '')],
     'Pyrrhus was killed in street fighting at Argos against Antigonus II and the Argives (272 BCE).', '皮洛士于阿尔戈斯巷战中对抗安提柯二世与阿尔戈斯人时殒命（前272年）。', {'source': W_EPI}),
    ('Murder of Deidamia II', '戴达米亚二世遇害', 'evt.assassination', -233, -233, [(EPI, 'party', EN_), (EPL, 'party', ST_)],
     'Queen Deidamia, the last Aeacid, was murdered at Ambracia (233 BCE); the Epirotes abolished the monarchy and formed a federal republic.', '末代埃阿喀得斯戴达米亚女王于安布拉基亚遇害（前233年）；伊庇鲁斯人废君主制，建立联邦共和国。', {'source': W_EPI, 'certainty': 'probable'}),
    ('Peace of Phoenice', '腓尼斯和约', 'evt.treaty', -205, -205, [(EPL, 'party', PH_), (ANT, 'party', ''), (ROM, 'party', '')],
     'Concluded at Phoenice in Epirus, the peace ended the First Macedonian War between Philip V and Rome (205 BCE).', '于伊庇鲁斯之腓尼斯缔结，结束腓力五世与罗马之第一次马其顿战争（前205年）。', {'source': W_EPI}),
    ('Social War (220–217 BC)', '同盟战争（前220—前217年）', 'evt.war', -220, -217, [(AET, 'party', PH_), (ACH, 'party', ''), (ANT, 'party', ''), (EPL, 'party', '')],
     'Philip V and the Hellenic alliance, with the Achaeans, fought the Aetolian League and its allies; Philip sacked Thermon (218); the Peace of Naupactus ended it (217 BCE).', '腓力五世与希腊同盟连同亚该亚人对埃托利亚同盟及其盟邦作战；腓力洗劫忒尔蒙（前218年）；瑙帕克托斯和约结束战争（前217年）。', {'source': W_AET}),
    ('Treaty of Rome and the Aetolian League', '罗马与埃托利亚同盟之和约', 'evt.treaty', -189, -189, [(AET, 'party', EN_), (ROM, 'party', '')],
     'After the Aetolian War Rome confined the league to Aetolia and bound it to uphold the majesty of the Roman people and to have Rome\'s friends and enemies (189 BCE).', '埃托利亚战争后，罗马将同盟限于埃托利亚本土，令其维护罗马人民之尊严并以罗马之友敌为友敌（前189年）。', {'source': W_AET}),
    ('Refoundation of the Achaean League', '亚该亚同盟之重建', 'evt.unification', -280, -280, [(ACH, 'party', ST_)],
     'Dyme, Patrae, Pharae and Tritaea renewed their league (281/0 BCE), joined by Aegium (275) and the other Achaean cities.', '迪墨、帕特雷、法赖与特里泰亚重建同盟（前281/0年），埃吉翁（前275年）及其余亚该亚城市相继加入。', {'source': W_ACH}),
    ('Aratus brings Sicyon into the Achaean League', '阿拉图斯引西锡安入亚该亚同盟', 'evt.revolt', -251, -251, [(ACH, 'party', PH_)],
     'Aratus overthrew the tyrant Nicocles of Sicyon and brought the city into the Achaean League (251 BCE), the first non-Achaean member.', '阿拉图斯推翻西锡安僭主尼科克勒斯，引该城入亚该亚同盟（前251年），为首个非亚该亚成员。', {'source': W_ACH}),
    ('Achaean alliance with Rome', '亚该亚与罗马结盟', 'evt.treaty', -198, -198, [(ACH, 'party', PH_), (ROM, 'party', ''), (ANT, 'affected', '')],
     'The Achaean League left Philip V and joined Rome in the Second Macedonian War (198 BCE).', '亚该亚同盟弃腓力五世，于第二次马其顿战争中加入罗马一方（前198年）。', {'source': W_ACH}),
    ('Battle of Corinth (146 BC)', '科林斯之役（前146年）', 'evt.battle', -146, -146, [(ACH, 'party', EN_), (ROM, 'party', '')],
     'Lucius Mummius defeated the Achaean army under Diaeus at Leucopetra and sacked Corinth (146 BCE); Rome dissolved the league.', '卢基乌斯·穆米乌斯于琉科佩特拉击败狄埃俄斯所率亚该亚军，并洗劫科林斯（前146年）；罗马解散同盟。', {'source': W_ACH}),
    ('Battle of Cynoscephalae', '库诺斯克法莱之役', 'evt.battle', -197, -197, [(ANT, 'party', PH_), (ROM, 'party', ''), (AET, 'party', '')],
     'Titus Quinctius Flamininus with the Aetolians defeated Philip V in Thessaly (197 BCE), ending the Second Macedonian War.', '提图斯·昆克提乌斯·弗拉米尼努斯与埃托利亚人于色萨利击败腓力五世（前197年），结束第二次马其顿战争。', {'source': W_ANT}),
    ('Battle of Pydna', '彼得那之役', 'evt.battle', -168, -168, [(ANT, 'party', EN_), (ROM, 'party', ''), (DAR, 'affected', '')],
     'Lucius Aemilius Paullus defeated Perseus at Pydna (22 June 168 BCE), ending the Third Macedonian War and the Antigonid kingdom.', '卢基乌斯·埃米利乌斯·保卢斯于彼得那击败珀尔修斯（前168年6月22日），结束第三次马其顿战争与安提柯王国。', {'source': W_ANT}),
    ('Roman settlement of Macedonia, Illyria and Epirus', '罗马对马其顿、伊利里亚与伊庇鲁斯之安排', 'evt.partition', -167, -167, [(EPL, 'affected', EN_), (DAR, 'affected', PH_), (ROM, 'party', '')],
     'After Pydna and the capture of Gentius the Senate divided Macedon into four republics and Illyria into three districts, and Aemilius Paullus sacked seventy towns of Epirus (167 BCE).', '彼得那之役与俘获根提乌斯后，元老院分马其顿为四共和国、伊利里亚为三区，埃米利乌斯·保卢斯洗劫伊庇鲁斯七十城（前167年）。', {'source': W_EPI}),
    ('Fourth Macedonian War', '第四次马其顿战争', 'evt.war', -149, -148, [(AND, 'party', EN_), (ROM, 'party', '')],
     'Andriscus, claiming to be Philip son of Perseus, took Macedon (149 BCE) and defeated the praetor Juventius; Metellus defeated him at Pydna (148).', '自称珀尔修斯之子腓力之安德里斯库斯取马其顿（前149年），击败裁判官尤文提乌斯；梅特卢斯于彼得那击败之（前148年）。', {'source': W}),
    ('Synoecism of Rhodes', '罗得之统合', 'evt.unification', -408, -408, [(RHO, 'party', ST_)],
     'Ialysus, Camirus and Lindus united as one polis with a new capital at the northern tip of the island (408/7 BCE).', '伊阿吕索斯、卡米罗斯与林多斯合为一城邦，于岛之北端建新都（前408/7年）。', {'source': W_RHO}),
    ('Mausolus garrisons Rhodes', '摩索拉斯驻军罗得', 'evt.annexation', -357, -357, [(RHO, 'affected', EN_)],
     'After the Social War against Athens the Carian satrap Mausolus set up an oligarchy in Rhodes backed by a garrison (357 BCE).', '对雅典之同盟战争后，卡里亚总督摩索拉斯于罗得扶立以驻军为后盾之寡头政权（前357年）。', {'source': W_RHO, 'certainty': 'probable'}),
    ('Rhodes expels the Macedonian garrison', '罗得逐马其顿驻军', 'evt.independence', -323, -323, [(RHO, 'party', ST_)],
     'On the news of Alexander\'s death the Rhodians drove out the Macedonian garrison (323 BCE).', '闻亚历山大死讯，罗得人逐马其顿驻军（前323年）。', {'source': W_RHO, 'certainty': 'probable'}),
    ('Siege of Rhodes (305–304 BC)', '罗得之围（前305—前304年）', 'evt.siege', -305, -304, [(RHO, 'party', ''), (ANT, 'party', '')],
     'Demetrius besieged Rhodes for a year with the Helepolis; he made peace (304 BCE) and the Rhodians built the Colossus from his abandoned engines.', '德米特里以破城塔围攻罗得一年；前304年议和，罗得人以其遗弃之器械铸太阳神巨像。', {'source': W_RHO}),
    ('Cassius takes Rhodes', '卡西乌斯攻取罗得', 'evt.siege', -43, -43, [(RHO, 'affected', EN_), (ROM, 'party', '')],
     'Gaius Cassius Longinus defeated the Rhodian fleet, took the city and seized its treasures (43 BCE).', '盖乌斯·卡西乌斯·朗基努斯击败罗得舰队，攻陷该城并夺其财宝（前43年）。', {'source': W_RHO}),
    ('Thracian destruction of Tylis', '色雷斯人毁提利斯', 'evt.revolt', -212, -212, [(TYL, 'affected', EN_)],
     'The Thracians rose against the Celtic kingdom and destroyed Tylis under its last king, Cavarus (c. 212 BCE).', '色雷斯人起而反抗凯尔特王国，于末代国王卡瓦鲁斯时毁提利斯（约前212年）。', {'source': W_TYL, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable'}),
    ('Battle of the Erigon Valley', '埃里贡河谷之役', 'evt.battle', -358, -358, [(BAR, 'party', EN_), (MAC, 'party', '')],
     'Philip II defeated and killed Bardylis, with 7,000 Illyrians, and annexed the land as far as Lake Ohrid (358 BCE).', '腓力二世击败并杀巴尔迪利斯及伊利里亚人七千，吞并至奥赫里德湖之地（前358年）。', {'source': W_IL}),
    ('Philip II\'s conquest of Thrace', '腓力二世征服色雷斯', 'evt.war', -342, -341, [(ODR, 'affected', EN_), (MAC, 'party', '')],
     'Philip II campaigned in Thrace (342–341 BCE), deposed Cersobleptes and Teres and founded Philippopolis; Thrace was governed by Macedonian strategoi.', '腓力二世征伐色雷斯（前342—前341年），废凯尔索布勒普忒斯与忒勒斯并建腓力波利斯；色雷斯由马其顿将军治理。', {'source': W_ODR}),
    ('Revolt of Callatis', '卡拉提斯之叛', 'evt.revolt', -313, -309, [(SEU, 'party', '')],
     'Callatis and the West Pontic cities rose against Lysimachus with Seuthes III and Antigonus\' support (313 BCE); Callatis held out until 310/309.', '卡拉提斯与西黑海诸城在塞乌忒斯三世与安提柯支持下反抗利西马科斯（前313年）；卡拉提斯坚守至前310/309年。', {'source': W_SEU}),
    ('First Illyrian War', '第一次伊利里亚战争', 'evt.war', -229, -228, [(ILL, 'party', ''), (ROM, 'party', '')],
     'Rome sent a fleet and army against Teuta (229 BCE); she submitted in 228, giving up the coast south of Lissus to Roman protection under Demetrius of Pharos.', '罗马遣舰队与陆军讨特乌塔（前229年）；前228年其屈服，将利苏斯以南沿海交由法罗斯之德米特里在罗马保护下治理。', {'source': W_ILL}),
    ('Second Illyrian War', '第二次伊利里亚战争', 'evt.war', -219, -219, [(ILL, 'party', PH_), (ROM, 'party', '')],
     'Rome defeated Demetrius of Pharos, who fled to Philip V (219 BCE).', '罗马击败法罗斯之德米特里，其逃往腓力五世处（前219年）。', {'source': W_ILL}),
    ('Third Illyrian War', '第三次伊利里亚战争', 'evt.war', -168, -168, [(ILL, 'party', EN_), (ROM, 'party', '')],
     'Lucius Anicius Gallus defeated Gentius, ally of Perseus, and captured him at Scodra (168 BCE).', '卢基乌斯·阿尼基乌斯·加卢斯击败珀尔修斯之盟友根提乌斯，于斯库台俘之（前168年）。', {'source': W_ILL}),
    ('Crassus\' annexation of Dardania', '克拉苏吞并达达尼亚', 'evt.annexation', -28, -28, [(DAR, 'affected', EN_), (ROM, 'party', '')],
     'Marcus Licinius Crassus, campaigning against the Bastarnae and Dacians, annexed Dardania (28 BCE); it later formed part of Moesia.', '马库斯·李锡尼·克拉苏征讨巴斯塔奈人与达契亚人时吞并达达尼亚（前28年）；后并入默西亚。', {'source': W}),
    ('Assassination of Burebista', '布雷比斯塔遇刺', 'evt.assassination', -44, -44, [(DAC, 'party', PH_)],
     'Burebista was killed in a conspiracy of the nobles (44 BCE), the year Caesar planned an expedition against Dacia; his kingdom split into four or five parts.', '布雷比斯塔为贵族阴谋所杀（前44年），是年凯撒正谋远征达契亚；其国分为四五部。', {'source': W_DAC, 'certainty': 'probable'}),
    ('Domitian\'s Dacian War', '图密善之达契亚战争', 'evt.war', 86, 89, [(DAC, 'party', ''), (REM, 'party', '')],
     'Decebalus defeated Cornelius Fuscus (86); Tettius Julianus won at Tapae (88) and peace was made with subsidies and Roman engineers for Dacia (89).', '德切巴卢斯击败科尔涅利乌斯·富斯库斯（86年）；特提乌斯·尤利亚努斯胜于塔派（88年），89年以津贴与罗马工匠入达契亚为条件议和。', {'source': W_DAC}),
    ('Trajan\'s Dacian Wars', '图拉真之达契亚战争', 'evt.war', 101, 106, [(DAC, 'party', EN_), (REM, 'party', '')],
     'Trajan invaded Dacia (101–102), then conquered it after Decebalus broke the peace, taking Sarmizegetusa (106).', '图拉真入侵达契亚（101—102年），德切巴卢斯毁约后再征而灭之，攻陷萨尔米泽杰图萨（106年）。', {'source': W_DAC})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    kw = {k: v for k, v in kw.items() if v != ''}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested for these polities (notes in s252_flag_check.py)

# ------------------------------------------------------------------ 10. administrations (W10)
AD = []
def ADM(**kw):
    AD.append(d.add_administration(source=kw.pop('source', W), **kw))
ADM(name_en='Thrace under Macedonian strategoi (341–c. 323 BCE)', name_zh='马其顿将军治下之色雷斯（前341—约前323年）', type='colony', start=-341, end=-323, end_precision='circa',
    admin_polity_ids=MAC, native_polity_id=ODR, present_day_codes='BGR;GRC;TUR', certainty='probable', source=W_ODR,
    note_en='After Philip II\'s conquest Thrace was governed by Macedonian strategoi (Alexander son of Aeropus, Memnon, Zopyrion) until Lysimachus\' satrapy (323), from which the Kingdom of Lysimachus grew.',
    note_zh='腓力二世征服后色雷斯由马其顿将军（埃罗普斯之子亚历山大、门农、佐皮里翁）治理，至利西马科斯任总督（前323年），利西马科斯王国由此而起。')
ADM(name_en='Rhodes under the Hecatomnids and Macedon (357–323 BCE)', name_zh='赫卡托姆努斯家族与马其顿治下之罗得（前357—前323年）', type='client_state', start=-357, end=-323,
    admin_polity_ids=f'{ACHM};{MAC}', native_polity_id=RHO, present_day_codes='GRC', certainty='probable', source=W_RHO,
    note_en='The dependency gap of Rhodes: an oligarchy under a Carian garrison of the satraps Mausolus and Artemisia (from 357), Persian rule (from about 340) and a Macedonian garrison (332–323); counted to nobody (§7b).',
    note_zh='罗得之依附中断：卡里亚总督摩索拉斯与阿尔忒弥西亚驻军下之寡头政权（前357年起）、波斯统治（约前340年起）与马其顿驻军（前332—前323年）；不计入任何政权（§7b）。')
ADM(name_en='Four Macedonian republics (167–148 BCE)', name_zh='马其顿四共和国（前167—前148年）', type='client_state', start=-167, end=-149,
    admin_polity_ids=ROM, native_polity_id=ANT, present_day_codes='GRC;MKD;BGR', certainty='certain', source=W_ANT,
    note_en='After Pydna the Senate divided Macedon into four republics (merides) paying half the former royal tribute to Rome, barred from trade and marriage with one another, until Andriscus overran them (149); counted to nobody (§7b).',
    note_zh='彼得那之役后元老院分马其顿为四共和国，向罗马缴纳旧王国贡赋之半，彼此禁止通商通婚，至安德里斯库斯征服之（前149年）；不计入任何政权（§7b）。')
ADM(name_en='Roman province of Macedonia (146 BCE – 4th century)', name_zh='罗马马其顿行省（前146年—4世纪）', type='colony', start=-146, end=395,
    admin_polity_ids=f'{ROM};{REM}', native_polity_id=AND, present_day_codes='GRC;MKD;ALB;BGR', certainty='probable', source=W,
    note_en='Organised after Andriscus\' defeat, with Epirus and, until 27 BCE, Achaea under its governor; divided in the late empire (end set at the division of the empire, 395).',
    note_zh='击败安德里斯库斯后设置，辖伊庇鲁斯，前27年以前并辖亚该亚；帝国晚期分割（终点定于帝国分治之395年）。')
ADM(name_en='Achaea under the governor of Macedonia (146–27 BCE)', name_zh='马其顿总督治下之亚该亚（前146—前27年）', type='colony', start=-146, end=-27,
    admin_polity_ids=ROM, native_polity_id=ACH, present_day_codes='GRC', certainty='probable', source=W_ACH,
    note_en='After the Achaean War the cities of the dissolved league paid tribute under the supervision of the governor of Macedonia; Augustus made Achaea a province (27 BCE).',
    note_zh='亚该亚战争后已解散同盟之诸城在马其顿总督监督下纳贡；奥古斯都于前27年设亚该亚行省。')
ADM(name_en='Aetolia under the Roman treaty (189–167 BCE)', name_zh='罗马和约下之埃托利亚（前189—前167年）', type='client_state', start=-189, end=-167,
    admin_polity_ids=ROM, native_polity_id=AET, present_day_codes='GRC', certainty='probable', source=W_AET,
    note_en='The Aetolian koinon survived within Aetolia with its foreign relations bound to Rome (I2 T1); in 167 Rome purged its leaders; counted to nobody.',
    note_zh='埃托利亚共同体存续于埃托利亚本土，其外交受制于罗马（I2 T1）；前167年罗马清洗其领袖；不计入任何政权。')
ADM(name_en='Illyrian client districts (168 BCE – c. 59 BCE)', name_zh='伊利里亚附庸区（前168—约前59年）', type='client_state', start=-168, end=-59, end_precision='circa',
    admin_polity_ids=ROM, native_polity_id=ILL, present_day_codes='ALB;MNE', certainty='probable', source=W_ILL,
    note_en='After Gentius\' capture the Senate divided his kingdom into three districts declared free and paying half the royal tribute; Illyricum was later governed with Cisalpine Gaul (Caesar, 59) and made a province.',
    note_zh='俘根提乌斯后元老院分其国为三区，宣布其自由而缴纳旧王贡赋之半；伊利里库姆后与山南高卢合治（凯撒，前59年）并设为行省。')
ADM(name_en='Roman province of Dacia (106–271)', name_zh='罗马达契亚行省（106—271年）', type='colony', start=106, end=271,
    admin_polity_ids=REM, native_polity_id=DAC, present_day_codes='ROU', certainty='certain', source=W_DAC,
    note_en='Organised by Trajan after the conquest, with Ulpia Traiana Sarmizegetusa as capital; abandoned under Aurelian (271–275).',
    note_zh='图拉真征服后设置，以乌尔比亚·图拉真·萨尔米泽杰图萨为首府；奥勒良时放弃（271—275年）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(MAC, 'Macedonian Empire', 'same', 'Q83958', 'Snapshots 675–292 BCE (2.7 to 4,940 thousand km²; date_check: Macedonia ends 294, R5 b; the 307–292 snapshots follow Cassander\'s and Antigonus\' realms)', '快照前675—前292年（2.7至4,940千平方公里；date_check：马其顿止于前294年，R5 b；前307—前292年之快照系卡山德与安提柯之疆域）')
CW(MAC, '(Macedonian Empire)', 'composite', 'Q83958', 'The bracketed Cliopatria entry for the same polygons (Alexander\'s empire 323–319 at 4,940 thousand km²)', 'Cliopatria带括号之同一多边形条目（亚历山大帝国前323—前319年为4,940千平方公里）')
CW(MAC, 'Polyperchon', 'part', 'Q312008', 'Snapshot 318–316 BCE (69.9 thousand km²): the regent\'s Peloponnesian holdings, a phase of Macedonia (screening C028)', '快照前318—前316年（69.9千平方公里）：摄政之伯罗奔尼撒属地，为马其顿之阶段（筛查C028）')
CW(ANT, 'Antigonid Dynasty', 'same', 'Q237325', 'Snapshots 291–278 BCE (23.2 to 127.9 thousand km²; date_check: the kingdom begins 306)', '快照前291—前278年（23.2至127.9千平方公里；date_check：王国始于前306年）')
CW(ANT, 'Antigonid Macedonia', 'same', 'Q237325', 'Snapshots 277–165 BCE (43.4 to 137.6 thousand km²; date_check: ends at Pydna, 168)', '快照前277—前165年（43.4至137.6千平方公里；date_check：止于彼得那之役，前168年）')
CW(LYS, 'Kingdom of Lysimachus', 'same', 'Q32133', 'Snapshots 323–282 BCE (151.4 to 489.0 thousand km²; date_check: the kingdom begins 306; the Wikidata item is Lysimachus)', '快照前323—前282年（151.4至489.0千平方公里；date_check：王国始于前306年；Wikidata条目为利西马科斯本人）')
CW(EPL, 'Molossians', 'part', 'Q827399', 'Snapshot 170–165 BCE (4.7 thousand km²): the Molossian part of the Epirote League in the Third Macedonian War', '快照前170—前165年（4.7千平方公里）：第三次马其顿战争中伊庇鲁斯同盟之摩洛西亚部分')
CW(AET, 'Aetolian League', 'same', 'Q245273', 'Snapshots 284–189 BCE (7.5 to 11.8 thousand km²; date_check: the league begins 323)', '快照前284—前189年（7.5至11.8千平方公里；date_check：同盟始于前323年）')
CW(ACH, 'Achaean League', 'same', 'Q244796', 'Snapshots 279–145 BCE (2.6 to 11.8 thousand km²; the whole Peloponnese after 192 is not drawn)', '快照前279—前145年（2.6至11.8千平方公里；前192年后之全伯罗奔尼撒未绘入）')
CW(RHO, 'Rhodes', 'same', 'Q43048', 'Snapshots 188–165 BCE (25.8 thousand km², with Lycia and Caria; date_check: Rhodes 408–357 and 323–43)', '快照前188—前165年（25.8千平方公里，含吕基亚与卡里亚；date_check：罗得前408—前357年与前323—前43年）')
CW(ODR, 'Odrysian Kingdom', 'same', 'Q870517', 'Snapshots 450–338 BCE (102.2 to 105.8 thousand km²; date_check: the kingdom c. 480–341)', '快照前450—前338年（102.2至105.8千平方公里；date_check：王国约前480—前341年）')
CW(ILL, 'Illyrian Kingdom', 'same', 'Q16084290', 'Snapshots 256–226 BCE (29.6 to 49.7 thousand km²; date_check: the kingdom c. 260–168)', '快照前256—前226年（29.6至49.7千平方公里；date_check：王国约前260—前168年）')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
def X(**kw):
    kw.setdefault('region_id', SE)
    XR.append(d.add_exclusion(**kw))
X(name_en='Kingdom of Paeonia (c. 359–c. 230 BCE)', name_zh='派奥尼亚王国（约前359—约前230年）', start=-359, end=-230, start_precision='circa', end_precision='circa', outcome='i5_v3', related_polity_id=MAC, source=W,
  reason_en='Tested (S252, screening C025): after Philip II defeated Lyppeius (358) Paeonia swore allegiance and from 356 was subject to Macedon, keeping its kings (Lyppeius, Patraus, Audoleon, Leon) and its coinage but owing tribute and troops for Macedonian campaigns, without diplomacy of its own; Lysimachus annexed it (c. 286) and Leon\'s kingdom after the Gallic invasion fell to the Dardanians (c. 230). Before 358 Agis is the only attested king (I5 V3; I4).',
  reason_zh='经检验（S252，筛查C025）：腓力二世败吕佩伊乌斯（前358年）后派奥尼亚宣誓效忠，前356年起臣属马其顿，保有其王（吕佩伊乌斯、帕特劳斯、奥多勒翁、勒翁）与钱币，然须纳贡并为马其顿出兵，无自身之外交；利西马科斯约前286年并之，高卢入侵后勒翁之王国约前230年亡于达达尼人。前358年以前仅阿吉斯一王可考（I5 V3；I4）。')
X(name_en='Getae under Dromichaetes (c. 300–280 BCE)', name_zh='德罗米凯特斯治下之盖塔人（约前300—前280年）', start=-300, end=-280, start_precision='circa', end_precision='circa', outcome='i4', related_polity_id=DAC, source=W,
  reason_en='Tested (S252, screening C027): Dromichaetes, king of the Getae on both banks of the lower Danube, captured Lysimachus (292) and released him for the Transdanubian territories; he is known from two fragments of Diodorus coloured by literary motifs, with no predecessor or successor and his residence Helis unlocated (I4).',
  reason_zh='经检验（S252，筛查C027）：德罗米凯特斯为多瑙河下游两岸之盖塔人之王，俘利西马科斯（前292年），以多瑙河彼岸之地换其获释；其事仅见于狄奥多罗斯两则带文学色彩之残篇，无前后继者，王居赫利斯地点不明（I4）。')
X(name_en='Acarnanian League (5th century – 167 BCE)', name_zh='阿卡纳尼亚同盟（前5世纪—前167年）', start=-450, end=-167, start_precision='century', end_precision='exact', outcome='i5_v3', related_polity_id=EPI, source=W,
  reason_en='Tested (S252, screening C020): a loose confederation at Stratos without federal officials or a common foreign policy in the classical period (its cities acted separately); later a koinon, but a member of the League of Corinth, divided with the Aetolians (c. 263), under the Epirote kings and from 231 an ally of Macedon, its war and treaties made within others\' alliances (I5 v1.12, V3).',
  reason_zh='经检验（S252，筛查C020）：古典时代为以斯特拉托斯为中心之松散联盟，无联邦官员与共同外交（其诸城各自行事）；后为共同体，然先为科林斯同盟成员，约前263年为埃托利亚人所分，属伊庇鲁斯诸王，前231年起为马其顿盟邦，其和战皆在他国同盟之内（I5 v1.12，V3）。')
X(name_en='Euboean League (c. 290 BCE; 194 BCE onwards)', name_zh='优卑亚同盟（约前290年；前194年以后）', start=-290, end=-146, start_precision='circa', end_precision='exact', outcome='i5_v3', related_polity_id=ANT, source=W,
  reason_en='Tested (S252, screening C020): a sympoliteia of the Euboean cities attested under Demetrius I (c. 294–288), whose garrisons held Chalcis, and re-formed in 194 under the Roman settlement of Flamininus; never acting outside its patrons\' alliances (I5 V3).',
  reason_zh='经检验（S252，筛查C020）：优卑亚诸城之联邦，见于德米特里一世时（约前294—前288年），其时哈尔基斯由其驻军据守；前194年于弗拉米尼努斯之罗马安排下重组；从未于庇护者同盟之外行事（I5 V3）。')
X(name_en='Boeotian koinon (316–171 BCE)', name_zh='彼奥提亚共同体（前316—前171年）', start=-316, end=-171, start_precision='exact', end_precision='exact', outcome='i5_v3', related_polity_id=BOE, source=W,
  reason_en='Tested (S252, from S251 C016; D8 a): re-formed when Cassander rebuilt Thebes (316); Demetrius took Thebes and garrisoned it (293–291); defeated by the Aetolians at Chaeronea (245) it became their ally, from 224 a member of Antigonus III\'s Hellenic alliance and later an ally of Perseus, until Rome dissolved it (171). Its wars were fought within its patrons\' alliances (I5 V3). Under D8 b it is added as a polity 316–171.',
  reason_zh='经检验（S252，承S251 C016；D8 a）：卡山德重建底比斯（前316年）时重组；德米特里取底比斯并驻军（前293—前291年）；前245年于喀罗尼亚败于埃托利亚人后为其盟邦，前224年起为安提柯三世希腊同盟成员，后为珀尔修斯盟友，至罗马解散之（前171年）。其战事皆在庇护者同盟之内（I5 V3）。依D8 b则增为前316—前171年之政权。')
X(name_en='Arcadian league of Megalopolis (362–c. 235 BCE)', name_zh='大城之阿卡迪亚同盟（前362—约前235年）', start=-362, end=-235, start_precision='exact', end_precision='circa', outcome='filter', related_polity_id='P02102', source=W,
  reason_en='Tested (S252, from S251 C023): after the split of 362 the Megalopolitan faction kept a federal Arcadian koinon of a few cities, allied with Philip II and later with Macedon, while Mantinea and others left it; it held nothing beyond southern Arcadia for about 25 years, and Megalopolis under tyrants joined the Achaean League (235). Below F3 (I6).',
  reason_zh='经检验（S252，承S251 C023）：前362年分裂后，大城一派维持数城之阿卡迪亚联邦共同体，与腓力二世及其后之马其顿结盟，曼丁尼亚等城则离去；其未曾据有阿卡迪亚南部以外之地约25年，僭主治下之大城于前235年加入亚该亚同盟。未达F3（I6）。')

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: Athens 479–404 BCE (rubric §5 no. 19, P00041-02), the Achaemenid Empire 521–404 BCE (no. 9), Western Qin (no. 6, a typical small state).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The ordinary bronze and iron technology of the region.', '本地区一般之青铜与铁器技术。')
TB = g('B', 'Hellenistic siege engines, warships and city building.', '希腊化之攻城器械、战船与城市建设。')
RT = {}
RT[MAC] = [
    CC(g('C', 'Timber and farming of the Macedonian plain.', '马其顿平原之木材与农业。'), g('C', 'Local wars with neighbouring tribes.', '与邻近部落之地方战争。'), g('C', 'Royal tombs at Aegae; little else known.', '艾加伊王陵；余所知甚少。'), TC,
       g('C', 'Hereditary kingship known only by names.', '世袭王权仅知王名。'), g('C', 'Little known.', '所知甚少。')),
    CC(g('C', 'Timber and tribute to Persia.', '木材与向波斯之贡赋。'), g('C', 'Served in Xerxes\' army as a vassal.', '以藩属身份随薛西斯出征。'), g('C', 'Alexander I admitted to the Olympic games.', '亚历山大一世获准参加奥林匹亚竞技。'), TC,
       g('C', 'Kingship under Persian overlordship.', '波斯宗主权下之王权。'), g('C', 'Little known.', '所知甚少。')),
    CC(g('B', 'Timber exports and silver from the Strymon mines.', '木材出口与斯特里蒙河银矿。'), g('C', 'Repeatedly defeated by Illyrians and Thracians.', '屡败于伊利里亚人与色雷斯人。'), g('B', 'Euripides and Zeuxis at Archelaus\' court.', '欧里庇得斯与宙克西斯在阿尔凯劳斯宫廷。'),
       g('C', 'Archelaus\' roads and forts.', '阿尔凯劳斯之道路与要塞。'), g('C', 'Frequent dynastic murders and usurpations.', '王室屡有弑杀与篡位。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('A', 'Pangaion gold made Philip\'s coinage a leading currency.', '潘盖翁金矿使腓力钱币成为主要通货。'), g('A', 'The new phalanx won Chaeronea and mastery of Greece.', '新式方阵赢得喀罗尼亚之役并称霸希腊。'), g('B', 'Aristotle tutors Alexander; Vergina tombs.', '亚里士多德教授亚历山大；韦尔吉纳王陵。'),
       g('A', 'Torsion artillery and siege engineering.', '扭力投射器与攻城工程。'), g('B', 'Centralised kingship; League of Corinth.', '集权王权；科林斯同盟。'), g('C', 'Royal pages and new towns for settlers.', '王室侍从与安置移民之新城。')),
    CC(g('A', 'Persian treasures coined; Alexander\'s coinage across the empire.', '波斯财宝铸币；亚历山大钱币通行帝国。'), g('S', 'Conquered the Persian Empire to the Indus.', '征服波斯帝国至印度河。'), g('S', 'Spread Greek culture from Egypt to India; Alexandria founded.', '希腊文化传至埃及与印度；建亚历山大里亚。'),
       g('A', 'Siege of Tyre; logistics across Asia.', '推罗之围；横跨亚洲之后勤。'), g('B', 'Satrapies kept; no lasting central system.', '沿用行省；无持久中央体制。'), g('B', 'Mass marriages at Susa; Greek cities in Asia.', '苏萨集体婚礼；亚洲之希腊城市。')),
    CC(g('B', 'Royal treasuries spent on the Successors\' armies.', '王室金库耗于继业者之军。'), g('B', 'Won the Lamian War; regents fought each other.', '赢得拉米亚战争；诸摄政互战。'), g('B', 'Theophrastus and the Peripatetics.', '泰奥弗拉斯托斯与逍遥学派。'), TB,
       g('D', 'Both kings murdered; regents at war.', '二王遇害；诸摄政交战。'), g('C', 'Greek cities under garrisons and oligarchies.', '希腊诸城受驻军与寡头统治。'))]
RT[ANT] = [
    CC(g('B', 'The revenues of Asia Minor and Syria.', '小亚细亚与叙利亚之岁入。'), g('A', 'Won Salamis; lost Ipsus.', '胜萨拉米斯；败伊普苏斯。'), g('B', 'Antigoneia founded; League of Corinth renewed.', '建安提柯尼亚；复兴科林斯同盟。'),
       g('A', 'Helepolis and the largest warships of the age.', '破城塔与当时最大之战船。'), g('C', 'Personal rule of father and son in war.', '父子于战争中之个人统治。'), g('C', 'Ordinary for Hellenistic kingdoms.', '与希腊化诸王国相当。')),
    CC(g('C', 'Macedon exhausted by Demetrius\' levies.', '马其顿为德米特里之征发所竭。'), g('B', 'Fleets held the Aegean; Macedon lost.', '舰队据爱琴海；失马其顿。'), g('B', 'Demetrias founded; Zeno\'s influence on Antigonus.', '建德米特里阿斯；芝诺影响安提柯。'), TB,
       g('D', 'King deposed, captured and replaced.', '国王被废、被俘而易人。'), g('C', 'Greek cities under garrisons.', '希腊诸城处驻军之下。')),
    CC(g('B', 'Royal mines and estates restored after the Gauls.', '高卢人后恢复王室矿山与庄园。'), g('B', 'Won the Chremonidean War and at Cos.', '赢得克瑞摩尼德斯战争与科斯海战。'), g('B', 'Stoic court of Gonatas; Aratus of Soli.', '戈纳塔斯之斯多葛宫廷；索利之阿拉图斯。'), TB,
       g('B', 'Stable dynasty with the Macedonian assembly.', '稳定之王朝，设马其顿大会。'), g('C', 'Ordinary for Hellenistic kingdoms.', '与希腊化诸王国相当。')),
    CC(g('B', 'Mines and Aegean booty.', '矿业与爱琴海战利品。'), g('B', 'Won the Social War; lost Cynoscephalae.', '赢得同盟战争；败于库诺斯克法莱。'), g('C', 'Little cultural output.', '文化产出甚少。'), TB,
       g('B', 'Strong royal administration.', '强有力之王室行政。'), g('C', 'Harsh treatment of rebel cities.', '严惩叛城。')),
    CC(g('B', 'Mines reopened and population rebuilt.', '重开矿山，恢复人口。'), g('C', 'Lost the Third Macedonian War at Pydna.', '于彼得那输掉第三次马其顿战争。'), g('C', 'Little cultural output.', '文化产出甚少。'), TB,
       g('B', 'Effective administration within Macedon.', '马其顿境内行政有效。'), g('C', 'Debt relief by Perseus; settlers moved.', '珀尔修斯免债；迁徙移民。'))]
RT[LYS] = [
    CC(g('B', 'Widely circulated coinage; a large treasury at Pergamon.', '钱币广泛流通；帕加马存巨额国库。'), g('B', 'Shared Ipsus; captured by the Getae.', '参与伊普苏斯之役；为盖塔人所俘。'), g('C', 'Lysimachia and Ephesus refounded.', '建利西马其亚并重建以弗所。'), TB,
       g('C', 'Heavy taxation; family purge of Agathocles.', '重税；清洗其子阿加托克利斯。'), g('C', 'Ordinary for Hellenistic kingdoms.', '与希腊化诸王国相当。')),
    CC(g('D', 'Plundered by the Gauls.', '为高卢人所劫掠。'), g('D', 'Keraunos killed; army destroyed.', '科劳诺斯战死；军队覆没。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('D', 'Kings deposed within weeks.', '国王数周内即被废。'), g('D', 'Anarchy and invasion.', '无政府与入侵。'))]
RT[EPI] = [
    CC(g('C', 'Herding and farming of the Epirote valleys.', '伊庇鲁斯谷地之畜牧与农耕。'), g('B', 'Alexander I campaigned in Italy.', '亚历山大一世远征意大利。'), g('C', 'The oracle of Dodona.', '多多纳神谕。'), TC,
       g('B', 'Decrees of the Molossian koinon.', '摩洛西亚共同体之法令。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Herding; Ambracia\'s trade.', '畜牧；安布拉基亚之贸易。'), g('B', 'Pyrrhus\' wars in Greece.', '皮洛士于希腊之战争。'), g('C', 'Ambracia adorned as capital.', '安布拉基亚作为都城而得营建。'), TC,
       g('C', 'Rival kings and expulsions.', '对立诸王与驱逐。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Macedonian revenues briefly added.', '短期增入马其顿岁入。'), g('B', 'Pyrrhus held half of Macedon.', '皮洛士据马其顿之半。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('C', 'Personal rule over two kingdoms.', '一人统治二国。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Campaigns paid by Tarentum and Sicily.', '战费由塔兰托与西西里承担。'), g('A', 'Beat Rome at Heraclea and Asculum.', '于赫拉克利亚与阿斯库路姆击败罗马。'), g('B', 'Pyrrhus\' memoirs and military treatise.', '皮洛士之回忆录与兵书。'),
       g('B', 'War elephants brought to Italy.', '将战象带入意大利。'), g('C', 'Absent king; despotic in Sicily.', '国王在外；于西西里专断。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Booty from Macedon.', '马其顿之战利品。'), g('B', 'Beat Antigonus II; killed at Argos.', '击败安提柯二世；殁于阿尔戈斯。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('C', 'Personal rule over two kingdoms.', '一人统治二国。'), g('D', 'His Gauls plundered the royal tombs at Aegae.', '其高卢佣兵劫掠艾加伊王陵。')),
    CC(g('C', 'Herding and farming.', '畜牧与农耕。'), g('C', 'Lost lands to the Aetolians.', '失地于埃托利亚人。'), g('C', 'Dodona\'s theatre built.', '建多多纳剧场。'), TC,
       g('C', 'Regencies and short reigns.', '摄政与短促之统治。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[EPL] = [
    CC(g('C', 'Herding; federal coinage.', '畜牧；联邦钱币。'), g('C', 'Lost Phoenice to the Illyrians.', '腓尼斯陷于伊利里亚人。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('B', 'Federal synedrion and strategoi.', '联邦议事会与将军。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Herding and farming.', '畜牧与农耕。'), g('C', 'Neutral; split in the last war.', '守中立；末战中分裂。'), g('C', 'The Peace of Phoenice signed there.', '腓尼斯和约于此缔结。'), TC,
       g('B', 'Federal institutions kept until 170.', '联邦制度维持至前170年。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[AET] = [
    CC(g('C', 'Plunder and piracy fed the league.', '劫掠与海盗供养同盟。'), g('B', 'Repelled the Gauls from Delphi.', '自德尔斐击退高卢人。'), g('C', 'Soteria festival at Delphi.', '德尔斐之救主节。'), TC,
       g('B', 'Federal state with an elected strategos.', '设民选将军之联邦国家。'), g('C', 'Ordinary for Greek states.', '与希腊诸国相当。')),
    CC(g('C', 'War losses; Thermon sacked.', '战争损失；忒尔蒙被劫。'), g('B', 'Rome\'s ally at Cynoscephalae.', '于库诺斯克法莱为罗马盟友。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('B', 'Federal institutions under strain.', '联邦制度承受压力。'), g('C', 'Debt crises and civil strife.', '债务危机与内乱。'))]
RT[ACH] = [
    CC(g('C', 'Small Achaean towns.', '亚该亚诸小城。'), g('C', 'Expelled garrisons and tyrants.', '驱逐驻军与僭主。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('B', 'Federal council, assembly and strategoi.', '联邦议事会、大会与将军。'), g('C', 'Ordinary for Greek states.', '与希腊诸国相当。')),
    CC(g('B', 'Corinth\'s trade and Ptolemaic subsidies.', '科林斯之贸易与托勒密之资助。'), g('B', 'Took Acrocorinth; lost to Cleomenes.', '夺阿克罗科林斯；败于克里昂米尼。'), g('B', 'Aratus\' memoirs.', '阿拉图斯之回忆录。'), TC,
       g('A', 'A federation admitting cities on equal terms.', '诸城平等加入之联邦。'), g('C', 'Ordinary for Greek states.', '与希腊诸国相当。')),
    CC(g('B', 'Common coinage across the Peloponnese.', '通行伯罗奔尼撒之共同钱币。'), g('B', 'Philopoemen united the Peloponnese.', '菲洛波门统一伯罗奔尼撒。'), g('A', 'Polybius\' Histories.', '波利比乌斯之《历史》。'), TC,
       g('A', 'The model federal constitution described by Polybius.', '波利比乌斯所述之典范联邦宪制。'), g('C', 'Social conflict in Sparta and Messene.', '斯巴达与美塞尼之社会冲突。'))]
RT[RHO] = [
    CC(g('B', 'Trade from the new harbour city.', '新建港城之贸易。'), g('C', 'A modest fleet.', '规模有限之舰队。'), g('B', 'A planned Hippodamian city.', '希波达莫斯式规划城市。'), g('B', 'Harbours and city planning.', '港口与城市规划。'),
       g('B', 'Democracy from 395.', '前395年起行民主。'), g('C', 'Ordinary for Greek states.', '与希腊诸国相当。')),
    CC(g('A', 'Hub of the Aegean grain and transit trade.', '爱琴海谷物与转口贸易之枢纽。'), g('A', 'The leading navy against pirates and Philip V.', '首要海军，靖海并抗腓力五世。'), g('A', 'The Colossus; schools of rhetoric and sculpture.', '太阳神巨像；修辞与雕塑学派。'),
       g('A', 'Naval engineering and the defence of 305–304.', '海军工程与前305—前304年之守城。'), g('B', 'Stable republic led by naval families.', '由海军世家主导之稳定共和国。'), g('B', 'Grain doles for the poor (Strabo).', '向贫民发放口粮（斯特拉波）。')),
    CC(g('A', 'Trade with Lycian and Carian revenues.', '贸易加吕基亚与卡里亚之岁入。'), g('B', 'Fought Lycian revolts.', '镇压吕基亚人起事。'), g('A', 'Leading school of Hellenistic sculpture.', '希腊化雕塑之首要学派。'), g('A', 'Naval engineering.', '海军工程。'),
       g('B', 'Republic ruling subject provinces.', '统治属省之共和国。'), g('C', 'Harsh rule over the Lycians.', '对吕基亚人统治严苛。')),
    CC(g('B', 'Trade halved by the free port of Delos.', '提洛自由港使贸易减半。'), g('C', 'Fought Crete; withstood Mithridates.', '与克里特作战；抵御米特里达梯。'), g('A', 'Posidonius and Molon taught Romans.', '波西多尼乌斯与莫隆教授罗马人。'), g('A', 'Astronomy and gearing (the Antikythera tradition).', '天文与齿轮机械（安提基西拉传统）。'),
       g('B', 'Stable republic under Roman alliance.', '罗马同盟下之稳定共和国。'), g('B', 'Grain doles for the poor (Strabo).', '向贫民发放口粮（斯特拉波）。'))]
RT[TYL] = [CC(g('C', 'Tribute from Byzantium.', '拜占庭之贡赋。'), g('C', 'Raided the Thracian coast.', '劫掠色雷斯沿岸。'), g('C', 'Royal coinage with Greek legends.', '带希腊铭文之王室钱币。'), TC,
              g('C', 'Celtic kingship.', '凯尔特王权。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[BAR] = [CC(g('C', 'Tribute from Macedon.', '马其顿之贡赋。'), g('B', 'Defeated Macedon in 393, 372 and 359.', '前393、前372与前359年击败马其顿。'), g('D', 'No notable culture.', '无显著文化。'), TC,
              g('C', 'Personal kingship over tribes.', '统辖诸部之个人王权。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[TAU] = [CC(g('C', 'Coastal trade with Epidamnus.', '与埃皮达姆诺斯之沿海贸易。'), g('C', 'Took Apollonia and Epidamnus.', '取阿波罗尼亚与埃皮达姆诺斯。'), g('D', 'No notable culture.', '无显著文化。'), TC,
              g('C', 'Kingship over the Taulantii.', '统辖陶兰提人之王权。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[SEU] = [CC(g('B', 'Trade through Seuthopolis with the Greek cities.', '经修斯城与希腊诸城之贸易。'), g('C', 'Fought Lysimachus to a draw.', '与利西马科斯战成平手。'), g('B', 'Hellenised capital and the Golyamata Kosmatka tomb.', '希腊化都城与大科斯马特卡墓。'), TC,
              g('C', 'Kingship under Lysimachus\' overlordship.', '利西马科斯宗主权下之王权。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[AND] = [CC(g('D', 'War-torn Macedon.', '饱受战乱之马其顿。'), g('C', 'Beat a praetor; lost at Pydna.', '击败裁判官；败于彼得那。'), g('D', 'No notable culture.', '无显著文化。'), TC,
              g('D', 'A pretender\'s brief rule.', '冒称者之短暂统治。'), g('D', 'Reprisals against opponents.', '报复反对者。'))]
RT[ODR] = [
    CC(g('B', 'Tribute of 400 talents from cities and tribes.', '诸城与部落岁贡四百塔兰特。'), g('B', 'Sitalces\' great army against Macedon.', '西塔尔凯斯伐马其顿之大军。'), g('B', 'Thracian gold and silver work.', '色雷斯金银工艺。'), TC,
       g('C', 'King over paradynasts and tribes.', '统辖副王与诸部之王。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('B', 'Royal treasures and Greek trade.', '王室宝藏与希腊贸易。'), g('C', 'Wars with Athens over the Chersonese.', '与雅典争克森尼索之战。'), g('B', 'Royal tombs and treasures (Borovo).', '王陵与宝藏（博罗沃）。'), TC,
       g('C', 'Paradynasts and rival kings.', '副王与对立诸王。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Revenues divided among three kings.', '岁入分于三王。'), g('D', 'Defeated piecemeal by Philip II.', '为腓力二世各个击破。'), g('C', 'Little cultural output.', '文化产出甚少。'), TC,
       g('D', 'Kingdom split among rivals.', '王国分于对立诸王。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[ILL] = [
    CC(g('C', 'Piracy and coastal trade.', '海盗与沿海贸易。'), g('B', 'A strong fleet and army; won at Medion.', '强大之舰队与陆军；胜于梅迪翁。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('C', 'Kingship over tribes and koina.', '统辖诸部落与共同体之王权。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Plunder of Epirus and the coast.', '劫掠伊庇鲁斯与沿海。'), g('B', 'Took Phoenice; lost to Rome.', '陷腓尼斯；败于罗马。'), g('D', 'No notable culture.', '无显著文化。'), g('C', 'Lembi, fast warships.', '兰波斯快船。'),
       g('C', 'Regencies for a minor king.', '幼主之摄政。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Coinage of Scodra and Lissus.', '斯库台与利苏斯之钱币。'), g('C', 'Small wars between Rome and Macedon.', '周旋于罗马与马其顿间之小战。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('C', 'Labeatan kings at Scodra.', '斯库台之拉贝阿特诸王。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[DAR] = [
    CC(g('C', 'Herding and mining.', '畜牧与矿业。'), g('C', 'Raids on Macedon and Illyria.', '劫掠马其顿与伊利里亚。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('C', 'Tribal kingship.', '部落王权。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('C', 'Herding and mining.', '畜牧与矿业。'), g('C', 'Raids into Roman Macedonia.', '劫掠罗马马其顿。'), g('D', 'No notable culture.', '无显著文化。'), TC,
       g('D', 'No recorded central authority.', '无可考之中央权力。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RT[DAC] = [
    CC(g('B', 'Gold, salt and Greek coastal trade.', '黄金、盐与希腊沿海贸易。'), g('A', 'Burebista conquered from the Tisza to the Black Sea.', '布雷比斯塔征服自蒂萨河至黑海之地。'), g('B', 'Deceneus\' religious reform.', '德凯涅乌斯之宗教改革。'),
       g('B', 'Murus Dacicus hill forts.', '达契亚墙式山堡。'), g('B', 'United kingdom with priest-adviser.', '有祭司辅佐之统一王国。'), g('C', 'Vineyards uprooted by decree.', '奉令拔除葡萄园。')),
    CC(g('C', 'Mountain economy and Roman trade.', '山地经济与对罗马贸易。'), g('C', 'Raids across the Danube.', '越多瑙河劫掠。'), g('B', 'Sanctuaries at Sarmizegetusa.', '萨尔米泽杰图萨之圣所。'), g('B', 'Fortresses of the Orăștie Mountains.', '奥勒什蒂耶山之要塞。'),
       g('C', 'Divided kingdoms.', '分裂之诸国。'), g('C', 'Ordinary for the region.', '与本地区相当。')),
    CC(g('B', 'Gold mines and Roman subsidies.', '金矿与罗马之津贴。'), g('A', 'Beat Fuscus; resisted Trajan for years.', '击败富斯库斯；抵御图拉真多年。'), g('B', 'Sanctuaries and Dacian art.', '圣所与达契亚艺术。'),
       g('A', 'Fortress system with Roman engineers.', '借罗马工匠建成之要塞体系。'), g('B', 'Reunited kingdom under Decebalus.', '德切巴卢斯重新统一之王国。'), g('C', 'Ordinary for the region.', '与本地区相当。'))]
RSRC = {MAC: W_MAC, ANT: W_ANT, LYS: W_LYS, EPI: W_EPI, EPL: W_EPI, AET: W_AET, ACH: W_ACH, RHO: W_RHO, TYL: W_TYL, BAR: W_IL, TAU: W_IL, SEU: W_SEU, AND: W + ';' + UU_DYN,
        ODR: W_ODR, ILL: W_ILL, DAR: W, DAC: W_DAC}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in NEWP + LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in NEWP + LEG:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('new polities:', NEWP)
print('phases:', {p: [x['phase_id'] for x in sorted(d.phases(p), key=lambda q: int(q['start']))] for p in NEWP + LEG})
print('records:', XR, 'administrations:', AD, 'events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS))
