"""S246 — S3-G10-B7a: the Kingdom of France 843–1792 and the western great fiefs (standards v1.57; S239 R1 a). Re-phases the
Kingdom of France (P00339) and checks its 44 ruler rows against enwiki "List of French monarchs" (regents and rival kings added);
adds the Duchy of Normandy, the Duchy of Aquitaine (the Poitevin dukes and Guyenne), the Duchy of Brittany (with the Breton kingdom)
and, by F3, the County of Anjou (D2 a); records the Duchy of Gascony (D3 a) and the dukes of Aquitaine before 927 (D1 a); writes the
Anglo-Norman, Angevin, English-Aquitanian, French-Aquitanian and French-Breton personal unions (S243 left them for B7); dated
attributes, per-phase measures (Cliopatria v0.21, cloned 2026-11-20), events, flags, crosswalk and ratings.
B7 was split at Xuhui's choice (S246, 2026-11-20): B7b (S247) takes Flanders, Champagne, Burgundy, Toulouse and the Béarn, Lorraine
and Sedan tests.
PROPOSED 2026-11-20 (S246). Report notes/sessions/2026-11-20-S246-G10-B7a.md. Template: changes/S245_G10_B6.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Aquitaine's start: 'a' 927 (Ebalus Manzer, the Ramnulfid count of Poitou, holds the ducal title; his line keeps Poitou and the
     duchy to 1137; the appointed dukes of 852–927 recorded, X1002) | 'b' 852 (Ramnulf I's appointment; the Auvergne dukes 893–927 a phase).
  D2 County of Anjou (S239 C059, F3 test): 'a' added c. 930–1204 (Fulk Nerra held the counts of Maine (c. 991–1015) and Nantes (from 992)
     as dependants and the Vendômois under his regency, about 25 years; the Angevin union from 1144) | 'b' recorded `filter`.
  D3 Duchy of Gascony (S239 C048, F3 test): 'a' recorded `filter` (García Sánchez partitioned the duchy among his sons, c. 926: the
     Gascon counts were appanages of the ducal kin, and the dukes held no other princes as dependants for 25 years; Sancho III of
     Navarre's overlordship to 1035; united with Aquitaine 1052/1063) | 'b' added c. 864–1032.
  D4 Brittany's start: 'a' 845 (Nominoe's victory at Ballon; Charles the Bald recognised Breton independence in 846) | 'b' 851
     (Erispoe's royal title and the Treaty of Angers).
  D5 Peter Mauclerc (1213–1237): 'a' no gap (married the heiress Alix; the ducal succession and institutions continued and their son
     John I succeeded) | 'b' a V1 gap 1213–1221 (a husband chosen by Philip II, as the R1 reading treats Simon de Montfort).
  D6 France's government type: 'a' feudal monarchy to 1453, autocratic from 1453 (the permanent taille of 1439 and the standing army of
     1445 left the princes no share in the king's power) | 'b' feudal to 1643, autocratic from Louis XIV.

Run from the repo root:  python changes/S246_G10_B7a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S246')
DATE = '2026-11-20'
W = 'enwiki'
WE = 'reg.west_europe'
CLIO = 'cliopatria'
FRA, ENG, NAV, REP1, FRANCIA = 'P00339', 'P00487', 'P00333', 'P00904', 'P00225'
TAG = ('S3-G10-B7a (S246): ', 'S3-G10-B7a（S246）：')

# ------------------------------------------------------------------ sources (search extracts read 2026-11-20)
B_SCE, UC_NOR, B_FULK, BACH, LOC_AQ, B_POIT, EB_NOM, B_BRIT, EB_BRIT, B_GASC, EB_GASC, EC_GASC = (
    'britannica_saint_clair', 'unicaen_rollo', 'britannica_fulk_nerra', 'bachrach_fulk_nerra', 'loc_plantagenet_aquitaine',
    'britannica_house_poitiers', 'eb1911_nomenoe', 'britannica_brittany', 'eb1911_brittany', 'britannica_gascony',
    'eb1911_gascony', 'enciclopedia_cat_gascony')
B_VER, B_CONV = 'britannica_verdun', 'britannica_national_convention'
for args in [
        (B_SCE, 'Encyclopaedia Britannica, "Treaty of Saint-Clair-sur-Epte" and "Charles III" (read through a search extract, S246)',
         'https://britannica.com/topic/Treaty-of-Saint-Clair-sur-Epte', DATE,
         'Charles III the Simple ceded Rollo the land around the mouth of the Seine and Rouen (911); Rollo became a Christian and Charles\'s vassal.'),
        (UC_NOR, 'Université de Caen Normandie, Mondes normands, "The making of the Duchy of Normandy: Rollo, Count of Rouen (911–933)" (read through a search extract, S246)',
         'https://mondes-normands.caen.fr/angleterre/histoires/1/histoireNorm1_3.htm', DATE,
         'The accord of Saint-Clair-sur-Epte (911) is attested only by an act of Charles the Simple of 918 mentioning the lands granted to the Seine Normans.'),
        (B_FULK, 'Encyclopaedia Britannica, "Fulk III Nerra" and "Anjou" (read through search extracts, S246)',
         'https://www.britannica.com/biography/Fulk-III-Nerra', DATE,
         'Fulk III Nerra, count of Anjou 987–1040, the most powerful of the early Angevin rulers; Geoffrey II Martel (1040–60) annexed the Vendômois and part of Maine; Geoffrey Plantagenet left Anjou to his son Henry in 1151.'),
        (BACH, 'B. S. Bachrach, "Angevin campaign forces in the reign of Fulk Nerra, count of the Angevins (987–1040)", Francia 16/1 (1989) (read through a search extract, S246)',
         'https://journals.ub.uni-heidelberg.de/index.php/fr/article/download/53418/47068/166150', DATE,
         'Opens: "The Angevin state in the reign of Fulk Nerra, 987–1040, was one of the best [organised]"; cites Bachrach\'s studies of Fulk\'s castle building and enforcement of fidelity.'),
        (LOC_AQ, 'Library of Congress, Insights blog, "Reminders of Plantagenet Power in Today\'s Nouvelle-Aquitaine, France" (December 2020; read through a search extract, S246)',
         'https://blogs.loc.gov/international-collections/2020/12/reminders-of-plantagenet-power-in-todays-nouvelle-aquitaine-france/', DATE,
         'Between the 10th and 12th centuries Aquitaine was ruled by the House of Poitiers, the dukes of Aquitaine also being counts of Poitou; Eleanor inherited the duchy from William X in 1137.'),
        (B_POIT, 'Encyclopaedia Britannica, "House of Poitiers" (read through a search extract, S246)', 'https://britannica.com/topic/House-of-Poitiers', DATE,
         'The counts of Poitiers retained Aquitaine during the 10th and 11th centuries.'),
        (EB_NOM, 'Encyclopaedia Britannica (11th edition, 1911), "Nomenoë" (wehd.com transcription; read through a search extract, S246)',
         'https://www.wehd.com/bios/Nominoe.html', DATE,
         'In 843 Charles made a vain attempt to subdue Brittany; in 845 he was completely defeated at Ballon; in the following year Charles recognised the independence of Brittany.'),
        (B_BRIT, 'Encyclopaedia Britannica, "Brittany: History" (read through a search extract, S246)', 'https://www.britannica.com/place/Brittany-region-France/History', DATE,
         'Brittany became part of France when Anne married Charles VIII and Louis XII; by the treaty of incorporation of 1532 the province was guaranteed local privileges.'),
        (EB_BRIT, 'Encyclopaedia Britannica (11th edition, 1911), "Brittany" (Wikisource; read through a search extract, S246)',
         'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Brittany', DATE,
         'Francis I, husband of Claude, settled the definitive annexation of the duchy by the contract of 1532, guaranteeing the privileges and liberties of Brittany.'),
        (B_GASC, 'Encyclopaedia Britannica, "Gascony" (read through search extracts, S246)', 'https://www.britannica.com/place/Gascony', DATE,
         'By the later 10th century the Gascon dukes controlled all Gascony with Bordeaux, Bazadais and Agenais; in 1032 a war of succession broke out and Gascony was won in 1052 by Guy-Geoffrey (from 1058 William VIII of Aquitaine).'),
        (EB_GASC, 'Encyclopaedia Britannica (11th edition, 1911), "Gascony" (Wikisource mirror; read through a search extract, S246)',
         'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Gascony', DATE,
         'The 10th-century lists of dukes rest on hypotheses and spurious documents; the duchy passed to the house of Poitiers (1073), the ducal title merged in that of Aquitaine.'),
        (EC_GASC, 'Enciclopèdia Catalana, "Gascunya" (enciclopedia.cat EC-GEC-0029322; read through a search extract, S246)', 'https://www.enciclopedia.cat/EC-GEC-0029322', DATE,
         'Sancho V (d. 1032) died childless; the war of succession lasted until 1052, when Bernard I Tumapaler of Armagnac sold his rights to the victor, Guy-Geoffrey.'),
        (B_VER, 'Encyclopaedia Britannica, "Treaty of Verdun" and "France: The partitioning of the Carolingian empire" (read through search extracts, S246)',
         'https://www.britannica.com/event/Treaty-of-Verdun', DATE,
         'The treaty (August 843) partitioned the Carolingian empire among the three surviving sons of Louis the Pious; Charles the Bald received the west.'),
        (B_CONV, 'Encyclopaedia Britannica, "National Convention" (read through a search extract, S246)', 'https://www.britannica.com/topic/National-Convention', DATE,
         'Elected after the overthrow of the monarchy (10 August 1792); among its early acts were the formal abolition of the monarchy (21 September) and the establishment of the republic (22 September).')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    n = abs((int(e) if e != '' else 2026) - int(s))
    if n < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if n > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
def ST(pid, no, en, zh, src, cert='probable', sp='exact', ep='exact', **kw):
    gap = en.startswith(('After a gap', 'After a dependency gap'))
    d.set_span(pid, no, start_precision=sp, end_precision=ep, certainty=cert, source=src, note_en=('' if gap else TAG[0]) + en,
               note_zh=('' if gap else TAG[1]) + zh, **kw)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the English Wikipedia API, 2026-11-20)
d.set_term('places', 'place.laon', lat='49.5644', lon='3.6206', wikidata='Q167141', source=W, reason='coordinates and QID from the English Wikipedia API (S246)')
for pid, en, zh, nen, nzh, men, mzh, c, lat, lon, q in [
        ('place.rouen', 'Rouen', '鲁昂', 'Seat of the counts and dukes of Normandy', '诺曼底伯爵与公爵之驻地', 'Rouen', '鲁昂', 'FRA', '49.4428', '1.0886', 'Q30974'),
        ('place.poitiers', 'Poitiers', '普瓦捷', 'Seat of the counts of Poitou, dukes of Aquitaine', '普瓦图伯爵兼阿基坦公爵之驻地', 'Poitiers', '普瓦捷', 'FRA', '46.58', '0.34', 'Q6616'),
        ('place.bordeaux', 'Bordeaux', '波尔多', 'Seat of the English seneschals of Gascony and Guyenne', '英格兰之加斯科涅与吉耶讷总管之驻地', 'Bordeaux', '波尔多', 'FRA', '44.84', '-0.58', 'Q1479'),
        ('place.nantes', 'Nantes', '南特', 'Seat of the counts of Nantes and dukes of Brittany', '南特伯爵与布列塔尼公爵之驻地', 'Nantes', '南特', 'FRA', '47.2181', '-1.5528', 'Q12191'),
        ('place.angers', 'Angers', '昂热', 'Seat of the counts of Anjou', '安茹伯爵之驻地', 'Angers', '昂热', 'FRA', '47.4711', '-0.5519', 'Q38380'),
        ('place.versailles', 'Versailles', '凡尔赛', 'The palace of Louis XIV, seat of the court and government 1682–1789', '路易十四之宫殿，1682—1789年为宫廷与政府驻地',
         'Palace of Versailles', '凡尔赛宫', 'FRA', '48.8047', '2.1203', 'Q2946')]:
    d.add_term('places', id=pid, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=c, lat=lat, lon=lon, wikidata=q, source=W)
d.add_term('places', id='place.vannes', en='Vannes', zh='瓦讷', note_en='Seat of Nominoe and the first Breton kings', note_zh='诺米诺埃与早期布列塔尼诸王之驻地',
           modern_en='Vannes', modern_zh='瓦讷', country='FRA', lat='47.656', lon='-2.76', wikidata='Q6593', source=W)
d.add_term('ethnic_groups', id='eth.breton', en='Breton', zh='布列塔尼', parent='eth.celtic_peoples', level='people', source=W,
           note_en='The Brittonic people of Armorica (Brittany)', note_zh='阿莫里卡（布列塔尼）之布立吞系民族')
KING, QUEEN, DUKE, DUCHESS, COUNT, COUNTESS = 'title.king', 'title.queen', 'title.duke_gongjue', 'title.duchess', 'title.count_bojue', 'title.countess'
REGENT, REGENT_N, QREGENT, PRINCE = 'title.regent', 'title.regent_shezheng', 'title.queen_regent', 'title.prince'

# ------------------------------------------------------------------ 1. France: fields, names, span (QID and title from the English Wikipedia API, 2026-11-20)
d.set_polity(FRA, source=W, enwiki='Kingdom of France', wikidata='Q70972')
ST(FRA, 1, (
    'Charles the Bald\'s share of the Treaty of Verdun (843), the Kingdom of the West Franks. Its magnates elected Odo (888), Robert I (922) '
    'and Hugh Capet (987): one kingdom across the change of house (§3.2); "King of France" from Philip II. The great fiefs that held most of '
    'the kingdom from the 10th century are polities of their own where they pass (S239 R1 a: Normandy, Aquitaine, Brittany and, by F3, Anjou '
    'in B7a; Flanders, Champagne, Burgundy and Toulouse in B7b); the minor counties and the royal appanages are members of the kingdom '
    '(X0963, X0968). The English kings\' claim (Treaty of Troyes, 1420; Henry VI crowned in Paris, 1431) did not interrupt the Valois kingdom, '
    'which kept its own king and government. Ends 1792: the monarchy was abolished and the First Republic proclaimed (21 September). Evidence tier A.'), (
    '秃头查理依凡尔登条约（843年）所得之西法兰克王国。其权贵先后选立厄德（888年）、罗贝尔一世（922年）与于格·卡佩（987年）：王朝更替前后为同一王国（§3.2）；腓力二世起称'
    '“法兰西国王”。10世纪起据有王国大部之大封国凡通过者另为政权（S239 R1 a：诺曼底、阿基坦、布列塔尼及依F3之安茹于B7a；佛兰德、香槟、勃艮第与图卢兹于B7b）；小伯国与'
    '王室采邑为王国之成员（X0963、X0968）。英格兰国王之王位主张（1420年特鲁瓦条约；1431年亨利六世于巴黎加冕）未中断瓦卢瓦王国，其仍有本国国王与政府。1792年终：君主制'
    '废除，第一共和国成立（9月21日）。证据等级A。'), W + ';' + B_VER + ';' + B_CONV, cert='certain')

# ------------------------------------------------------------------ 2. adds (S239 R1 a; D2 a)
def ADD(fields, spans, phases, src, why, codes='FRA'):
    base = {'region_id': WE, 'lineage_id': '', 'qualifier_en': '', 'qualifier_zh': '', 'present_day_codes': codes, 'evidence_tier': 'A'}
    base.update(fields)
    return d.add_polity(fields=base, spans=spans, phases=phases, ratings={}, source=src, reason_en=TAG[0] + why)
def SP(s, e, sp, ep, cert, src, en, zh, tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': (TAG[0] if tag else '') + en, 'note_zh': (TAG[1] if tag else '') + zh}

# ---- Duchy of Normandy 911–1204
NOR_PH = [
    P(911, 942, 'Rollo and William Longsword', '罗洛与长剑威廉',
      'From the Treaty of Saint-Clair-sur-Epte (911): Rollo\'s Normans settled the lower Seine around Rouen; the grants of 924 and 933 added the Bessin, the Cotentin and the Avranchin; William Longsword, until his murder (942).',
      '自圣克莱尔-埃普特条约（911年）起：罗洛之诺曼人定居鲁昂周围之塞纳河下游；924年与933年之授地增入贝桑、科唐坦与阿夫朗舍；长剑威廉，至其遇刺（942年）止。'),
    P(942, 1035, 'Richard I to Robert I', '自理查一世至罗贝尔一世',
      'From Richard I (942), a minor whose land Louis IV briefly seized (943–945): the counts became dukes (Richard II\'s charter of 1006), restored Fécamp and Mont-Saint-Michel and married into the Breton and English houses, until Robert I\'s death on pilgrimage (1035).',
      '自幼年继位、其地一度为路易四世所据（943—945年）之理查一世（942年）起：伯爵成为公爵（理查二世1006年之特许状），重建费康与圣米歇尔山并与布列塔尼及英格兰王室联姻，至罗贝尔一世朝圣途中卒（1035年）止。'),
    P(1035, 1087, 'William the Conqueror', '征服者威廉',
      'From William II (1035), a minor amid baronial wars (Val-ès-Dunes, 1047): he took Maine (1063) and conquered England (1066), ruling both as a personal union, until his death (1087).',
      '自于诸侯混战中幼年继位之威廉二世（1035年；瓦莱迪讷之役，1047年）起：取曼恩（1063年）并征服英格兰（1066年），以君合国统治二地，至其卒（1087年）止。'),
    P(1087, 1144, 'Robert Curthose, Henry I and Stephen', '短袜罗贝尔、亨利一世与斯蒂芬',
      'From Robert Curthose (1087), who pawned the duchy to William Rufus for the crusade (1096–1100): Henry I took it at Tinchebray (1106) and William Clito contested it; Stephen held it in the Anarchy until Geoffrey of Anjou\'s conquest (1144).',
      '自为十字军而将公国典押予红脸威廉（1096—1100年）之短袜罗贝尔（1087年）起：亨利一世于坦什布赖取之（1106年），克利托威廉与之相争；无政府时期斯蒂芬据之，至安茹之若弗鲁瓦征服（1144年）止。'),
    P(1144, 1204, 'Angevin dukes', '安茹系公爵',
      'From Geoffrey of Anjou (1144): Henry II, Richard I and John held Normandy with Anjou, Aquitaine and England; Richard built Château Gaillard (1196–1198), until Philip II\'s conquest (1204).',
      '自安茹之若弗鲁瓦（1144年）起：亨利二世、理查一世与约翰兼领诺曼底、安茹、阿基坦与英格兰；理查建盖亚尔城堡（1196—1198年），至腓力二世征服（1204年）止。')]
NOR = ADD({'name_en': 'Duchy of Normandy', 'name_zh': '诺曼底公国', 'enwiki': 'Duchy of Normandy', 'wikidata': 'Q842091', 'founder_en': 'Rollo', 'founder_zh': '罗洛'},
          [SP(911, 1204, 'exact', 'exact', 'certain', W + ';' + B_SCE + ';' + UC_NOR, (
              'S239 C056; R1 a (the lay peerage records a standing the great fiefs held from their formation). From the Treaty of Saint-Clair-sur-Epte '
              '(911), by which Charles the Simple granted Rollo the lower Seine and Rouen for his homage and baptism; the counts (dukes from Richard II) '
              'ruled with their own counts, coinage, courts and wars and did homage to the king only intermittently. Its dukes were kings of England from '
              '1066 (personal unions, §3.2: the Anglo-Norman realm 1066–1087 and 1106–1144; the Angevin realms 1144–1204). Ends 1204: Philip II, who had '
              'declared the duchy forfeit (1202), took Château Gaillard and Rouen; the Channel Islands stayed with the English crown (administration '
              'A0448). Nominal end: 1259 (Henry III renounced the duchy by the Treaty of Paris). Evidence tier A.'), (
              'S239 C056；R1 a（世俗贵族院所记者为大封国自形成以来之地位）。始于圣克莱尔-埃普特条约（911年）：天真汉查理以塞纳河下游与鲁昂授罗洛，换取其效忠与受洗；伯爵（自理查二世'
              '起称公爵）自有伯爵、铸币、法庭与战争，仅间或向国王效忠。1066年起其公爵兼为英格兰国王（君合国，§3.2：盎格鲁-诺曼王国1066—1087年与1106—1144年；安茹诸领1144—1204年）。'
              '1204年终：曾宣布没收公国（1202年）之腓力二世攻取盖亚尔城堡与鲁昂；海峡群岛仍归英格兰王室（属地A0448）。名义终止：1259年（亨利三世依巴黎条约放弃公国）。证据等级A。'))],
          NOR_PH, W + ';' + B_SCE, 'Duchy of Normandy 911–1204 (R1 a)')

# ---- Duchy of Aquitaine 927–1453 (D1 a)
AQU_PH = [
    P(927, 1030, 'Counts of Poitou from Ebalus to William V', '自埃巴卢斯至威廉五世之普瓦图伯爵',
      'From Ebalus Manzer (927): the counts of Poitou held the ducal title (lost to the counts of Toulouse 932–955 and to Hugh the Great 955–962) and Limousin; councils of the Peace of God at Charroux (989); William V the Great, until his death (1030).',
      '自埃巴卢斯·曼泽（927年）起：普瓦图伯爵持公爵称号（932—955年失于图卢兹伯爵，955—962年失于大于格）并领利穆赞；沙鲁之上帝和平会议（989年）；大威廉五世，至其卒（1030年）止。'),
    P(1030, 1137, 'Later Poitevin dukes and Gascony', '晚期普瓦图系公爵与加斯科涅',
      'From William VI (1030): Guy-Geoffrey won Gascony (1052) and ruled it with Aquitaine as William VIII; William IX the Troubadour and William X, until his death on pilgrimage (1137).',
      '自威廉六世（1030年）起：居伊-若弗鲁瓦取加斯科涅（1052年）并以威廉八世之名合治于阿基坦；游吟诗人威廉九世与威廉十世，至其朝圣途中卒（1137年）止。'),
    P(1137, 1204, 'Eleanor of Aquitaine', '阿基坦的埃莉诺',
      'From Eleanor (1137): duchess in her own right, she married Louis VII (1137–1152) and Henry of Anjou (1152), joining the duchy to France and then to the Angevin realms; Richard I ruled it from 1172, until her death (1204).',
      '自埃莉诺（1137年）起：以本身权利为女公爵，先后嫁路易七世（1137—1152年）与安茹之亨利（1152年），使公国先与法国、后与安茹诸领共主；理查一世自1172年起统治之，至其卒（1204年）止。'),
    P(1204, 1259, 'John and Henry III before the Treaty of Paris', '巴黎条约前之约翰与亨利三世',
      'From Eleanor\'s death (1204): King John and Henry III held the duchy from England; Louis VIII took Poitou (1224) and Henry\'s expedition failed at Taillebourg (1242), until the Treaty of Paris (1259).',
      '自埃莉诺卒（1204年）起：约翰王与亨利三世自英格兰领有公国；路易八世取普瓦图（1224年），亨利之远征败于塔耶堡（1242年），至巴黎条约（1259年）止。'),
    P(1259, 1337, 'Guyenne under the Treaty of Paris', '巴黎条约下之吉耶讷',
      'From the Treaty of Paris (1259): the kings of England held Guyenne and Gascony as peers of France; bastides were founded and Bordeaux\'s wine trade grew; French confiscations (1294, 1324) and the War of Saint-Sardos, until Philip VI\'s confiscation (1337).',
      '自巴黎条约（1259年）起：英格兰国王以法国贵族身份领有吉耶讷与加斯科涅；建设新城（bastide），波尔多葡萄酒贸易兴盛；法国两度没收（1294、1324年）及圣萨尔多战争，至腓力六世没收（1337年）止。'),
    P(1337, 1453, 'Guyenne in the Hundred Years\' War', '百年战争中之吉耶讷',
      'From Philip VI\'s confiscation (1337): the Black Prince won at Poitiers (1356) and ruled the enlarged Principality of Aquitaine after Brétigny (1360–1372); the duchy shrank to Bordeaux and the coast, until Castillon and the fall of Bordeaux (1453).',
      '自腓力六世没收（1337年）起：黑太子胜于普瓦捷（1356年），布雷蒂尼和约后统治扩大之阿基坦公国（1360—1372年）；公国缩至波尔多与沿海，至卡斯蒂永之役与波尔多陷落（1453年）止。')]
AQU = ADD({'name_en': 'Duchy of Aquitaine', 'name_zh': '阿基坦公国', 'qualifier_en': 'Poitevin dukes and Guyenne', 'qualifier_zh': '普瓦图系公爵与吉耶讷',
           'enwiki': 'Duchy of Aquitaine', 'wikidata': 'Q7703611', 'founder_en': 'Ebalus Manzer', 'founder_zh': '埃巴卢斯·曼泽'},
          [SP(927, 1453, 'exact', 'exact', 'probable', W + ';' + LOC_AQ + ';' + B_POIT, (
              'S239 C058; R1 a; D1 a. The duchy of the Ramnulfid counts of Poitou: from Ebalus Manzer (927), whose line held Poitou, Limousin and the '
              'ducal title (contested 932–962) to Eleanor (1137), with Gascony from 1052. The ducal title of 852–927 was a royal appointment held by '
              'different houses over different counties (recorded, X1002). Eleanor\'s marriages joined it to France (1137–1152) and to the Angevin realms; '
              'from 1154 it was in personal union with England (§3.2), the English kings holding Guyenne by the Treaty of Paris (1259) and in sovereignty '
              'by Brétigny (1360–1369). Ends 1453: the French victory at Castillon and the surrender of Bordeaux (19 October). Evidence tier A.'), (
              'S239 C058；R1 a；D1 a。拉姆努尔夫家族普瓦图伯爵之公国：始于埃巴卢斯·曼泽（927年），其世系据普瓦图、利穆赞与公爵称号（932—962年有争）至埃莉诺（1137年），1052年起兼领'
              '加斯科涅。852—927年之公爵称号为王室任命，由不同家族领不同伯国（另录，X1002）。埃莉诺之婚姻使之先与法国（1137—1152年）、后与安茹诸领共主；1154年起与英格兰为君合国'
              '（§3.2），英格兰国王依巴黎条约（1259年）领有吉耶讷，依布雷蒂尼和约（1360—1369年）享有主权。1453年终：法军胜于卡斯蒂永，波尔多投降（10月19日）。证据等级A。'))],
          AQU_PH, W + ';' + LOC_AQ, 'Duchy of Aquitaine 927–1453 (R1 a; D1 a)')
d.add_name(AQU, 'alternative', 'Duchy of Guyenne', '吉耶讷公国', start=1259, end=1453, source=W,
           note_en='Guyenne, a form of "Aquitaine", the usual name of the English-held duchy after 1259', note_zh='吉耶讷（Guyenne）为“阿基坦”之异形，1259年后英属公国之通称')

# ---- Duchy of Brittany 845–913, 936–1532 (D4 a)
BRI_PH = [
    P(845, 913, 'Breton kingdom', '布列塔尼王国',
      'From Nominoe\'s victory at Ballon (845): Erispoe defeated Charles the Bald at Jengland and took the royal title (851); Salomon gained the Cotentin and Avranchin (867); Alan I the Great, until the Norse killed Gourmaëlon (913).',
      '自诺米诺埃于巴隆获胜（845年）起：埃里斯波于让格朗败秃头查理并称王（851年）；所罗门得科唐坦与阿夫朗舍（867年）；大阿兰一世，至北欧人杀古美隆（913年）止。'),
    P(936, 1066, 'Houses of Nantes and Rennes', '南特家族与雷恩家族',
      'From Alan II\'s return from England (936), who drove the Norse out (Trans, 939): the counts of Nantes, then the counts of Rennes from Conan I (990), fought over the ducal title; Alan III and Conan II, until Conan\'s death (1066).',
      '自阿兰二世自英格兰返回（936年）并逐北欧人（特朗之役，939年）起：南特伯爵、继以自孔南一世（990年）起之雷恩伯爵争夺公爵称号；阿兰三世与孔南二世，至孔南卒（1066年）止。'),
    P(1066, 1166, 'House of Cornouaille', '科努瓦耶家族',
      'From Hawise and Hoël II (1066): the counts of Cornouaille held the duchy; Alan IV went on the First Crusade and Conan III ruled long, until Henry II forced Conan IV to abdicate (1166).',
      '自哈瓦丝与奥埃尔二世（1066年）起：科努瓦耶伯爵领有公国；阿兰四世参加第一次十字军，孔南三世久任，至亨利二世迫孔南四世退位（1166年）止。'),
    P(1166, 1213, 'Constance and the Plantagenets', '康斯坦丝与金雀花家族',
      'From Constance (1166), a child under Henry II\'s guardianship: Geoffrey II\'s Assize on succession (1185), Arthur I, murdered in John\'s captivity (1203), and Guy of Thouars as regent, until Peter of Dreux\'s marriage to Alix (1213).',
      '自处亨利二世监护下之幼女康斯坦丝（1166年）起：若弗鲁瓦二世之继承法令（1185年），阿蒂尔一世为约翰所囚而遇害（1203年），图阿尔之居伊摄政，至德勒之皮埃尔娶阿丽丝（1213年）止。'),
    P(1213, 1341, 'House of Dreux', '德勒家族',
      'From Peter Mauclerc (1213): the Capetian house of Dreux ruled the duchy, made a peerage of France (1297); John I, John II, Arthur II and John III, until John III died without an heir (1341).',
      '自皮埃尔·莫克莱尔（1213年）起：卡佩系德勒家族统治公国，1297年列为法国贵族爵领；约翰一世、约翰二世、阿蒂尔二世与约翰三世，至约翰三世无嗣而卒（1341年）止。'),
    P(1341, 1364, 'War of the Breton Succession', '布列塔尼继承战争',
      'From John III\'s death (1341): Charles of Blois and Joan of Penthièvre, backed by France, fought the Montforts, backed by England (the Combat of the Thirty, 1351), until Charles fell at Auray (1364).',
      '自约翰三世卒（1341年）起：法国支持之布卢瓦的夏尔与庞蒂耶夫勒的让娜与英格兰支持之蒙福尔家族交战（三十人之战，1351年），至夏尔战殁于欧赖（1364年）止。'),
    P(1364, 1488, 'Montfort dukes', '蒙福尔系公爵',
      'From John IV (1364, Treaty of Guérande 1365): the dukes kept their own chancery, Parlement, Estates and coinage between France and England; John V, Francis I, Peter II, Arthur III and Francis II, until Francis\'s defeat at Saint-Aubin-du-Cormier and death (1488).',
      '自约翰四世（1364年；1365年盖朗德条约）起：诸公于法、英之间自有文书院、高等法院、三级会议与铸币；约翰五世、弗朗索瓦一世、皮埃尔二世、阿蒂尔三世与弗朗索瓦二世，至弗朗索瓦败于圣欧班迪科尔米耶并卒（1488年）止。'),
    P(1488, 1532, 'Anne and the union with France', '安妮与并入法国',
      'From Duchess Anne (1488): her marriages to Charles VIII (1491) and Louis XII (1499) joined the duchy to the crown; Claude and Francis I, until the Edict of Union (1532).',
      '自女公爵安妮（1488年）起：其先后嫁查理八世（1491年）与路易十二（1499年），使公国与王室共主；克洛德与弗朗索瓦一世，至合并敕令（1532年）止。')]
BRI = ADD({'name_en': 'Duchy of Brittany', 'name_zh': '布列塔尼公国', 'enwiki': 'Duchy of Brittany', 'wikidata': 'Q71747', 'founder_en': 'Nominoe', 'founder_zh': '诺米诺埃'},
          [SP(845, 913, 'exact', 'circa', 'probable', W + ';' + EB_NOM, (
              'S239 C045; R1 a (the royal title of 851 and the great fief later made a peerage, 1297, count from formation); D4 a. From Nominoe\'s victory '
              'over Charles the Bald at Ballon (22 November 845); Charles recognised Breton independence (846) and Erispoe took the royal title by the Treaty '
              'of Angers (851). The earlier Breton kingdoms are recorded (X0980). Interrupted when the Norse defeated and killed Gourmaëlon (913/914) and '
              'occupied the peninsula. Evidence tier A.'), (
              'S239 C045；R1 a（851年之王号与1297年列为贵族爵领之大封国皆自形成起计）；D4 a。始于诺米诺埃于巴隆败秃头查理（845年11月22日）；查理承认布列塔尼独立（846年），埃里斯波依'
              '昂热条约称王（851年）。更早之布列塔尼诸王国另录（X0980）。北欧人败杀古美隆（913/914年）并占据半岛，政权中断。证据等级A。')),
           SP(936, 1532, 'exact', 'exact', 'certain', W + ';' + B_BRIT + ';' + EB_BRIT, (
              'After a gap (913–936: the Norse occupation of Brittany, 22 years), Alan II Barbetorte, grandson of Alan I, returned from England (936), drove '
              'the Norse out (Trans, 939) and restored the duchy, which kept its own succession, wars and alliances (the War of the Breton Succession, '
              'the Montfort dukes\' treaties with England). Duchess Anne\'s marriages to Charles VIII (1491) and Louis XII (1499) made personal unions with '
              'France (§3.2). Ends 1532: the Estates of Brittany asked for union, and the Edict of Union (13 August) incorporated the duchy into the crown '
              'with its privileges guaranteed. Nominal end: 1547 (the last duke, Henry, became Henry II of France).'), (
              '经中断（913—936年：北欧人占据布列塔尼，22年）后，阿兰一世之孙大胡子阿兰二世自英格兰返回（936年），逐北欧人（特朗之役，939年）并复兴公国，其自有继承、战争与同盟（布列塔尼继承战争，'
              '蒙福尔诸公与英格兰之条约）。女公爵安妮先后嫁查理八世（1491年）与路易十二（1499年），与法国成君合国（§3.2）。1532年终：布列塔尼三级会议请求合并，合并敕令（8月13日）将公国并入王室'
              '并保障其特权。名义终止：1547年（末代公爵亨利即位为法王亨利二世）。'), tag=False)],
          BRI_PH, W + ';' + EB_NOM + ';' + B_BRIT, 'Duchy of Brittany 845–913, 936–1532 (R1 a; D4 a)')
d.add_name(BRI, 'historiographic', 'Kingdom of Brittany', '布列塔尼王国', start=851, end=913, source=W,
           note_en='Erispoe, Salomon and Alan I bore the royal title', note_zh='埃里斯波、所罗门与阿兰一世称王')

# ---- County of Anjou c. 930–1204 (D2 a)
ANJ_PH = [
    P(930, 987, 'Fulk the Red to Geoffrey Greymantle', '自红发富尔克至灰斗篷若弗鲁瓦',
      'From Fulk the Red\'s comital title (c. 930): the counts of Angers under the Robertian dukes of the Franks; Fulk the Good and Geoffrey Greymantle, who made the count of Nantes his vassal and took Loudun in fief from Aquitaine, until his death (987).',
      '自红发富尔克称伯爵（约930年）起：法兰克公爵罗贝尔家族下之昂热伯爵；好人富尔克与灰斗篷若弗鲁瓦，后者使南特伯爵称臣并自阿基坦受封卢丹，至其卒（987年）止。'),
    P(987, 1060, 'Fulk Nerra and Geoffrey Martel', '黑富尔克与铁锤若弗鲁瓦',
      'From Fulk Nerra (987): victory over Brittany at Conquereuil (992), a ring of stone castles (Langeais, Loches), the counts of Maine and Nantes as dependants; Geoffrey Martel took Touraine at Nouy (1044) and occupied Maine (1051), until his death (1060).',
      '自黑富尔克（987年）起：于孔克勒伊败布列塔尼（992年），筑石堡环（朗热、洛什），以曼恩与南特伯爵为属；铁锤若弗鲁瓦于努伊取图赖讷（1044年）并占曼恩（1051年），至其卒（1060年）止。'),
    P(1060, 1129, 'Geoffrey the Bearded to Fulk V', '自大胡子若弗鲁瓦至富尔克五世',
      'From Geoffrey the Bearded (1060), deposed by his brother Fulk IV (1067): Maine lost to Normandy (1063), Fulk IV\'s chronicle of the counts; Fulk V gained Maine by marriage (1110), until he left for Jerusalem (1129).',
      '自大胡子若弗鲁瓦（1060年；1067年为其弟富尔克四世所废）起：曼恩失于诺曼底（1063年），富尔克四世撰伯爵家史；富尔克五世以婚姻得曼恩（1110年），至其赴耶路撒冷（1129年）止。'),
    P(1129, 1204, 'Plantagenet counts', '金雀花系伯爵',
      'From Geoffrey Plantagenet (1129), husband of the Empress Matilda: conquest of Normandy (1144); Henry II, Richard I and John held Anjou with Normandy, Aquitaine and England, until Philip II\'s conquest (1204).',
      '自玛蒂尔达皇后之夫若弗鲁瓦·金雀花（1129年）起：征服诺曼底（1144年）；亨利二世、理查一世与约翰兼领安茹、诺曼底、阿基坦与英格兰，至腓力二世征服（1204年）止。')]
ANJ = ADD({'name_en': 'County of Anjou', 'name_zh': '安茹伯国', 'enwiki': 'County of Anjou', 'wikidata': 'Q2991084', 'founder_en': 'Fulk the Red', 'founder_zh': '红发富尔克'},
          [SP(930, 1204, 'circa', 'exact', 'probable', W + ';' + B_FULK + ';' + BACH, (
              'S239 C059; R1 a with F3; D2 a. Not a peerage before the royal appanage (1297), but its counts held other princes as dependants for about '
              '25 years (F3): Hugh III of Maine was forced to recognise Fulk Nerra as overlord (c. 991–1015), the counts of Nantes were Angevin vassals from '
              'Geoffrey Greymantle and again after Conquereuil (992), and Fulk ruled the Vendômois as regent (1023–1027) before Geoffrey Martel took it '
              '(1032–1056). Counted from Fulk the Red, viscount after 898 and count by the second quarter of the 10th century (c. 930). From 1144 in personal '
              'union with Normandy and from 1154 with England (§3.2). Ends 1204: Philip II took Angers and the Loire castles (Chinon fell in 1205); '
              'the later counts and dukes of Anjou held an appanage (X0968). Evidence tier A.'), (
              'S239 C059；R1 a并F3；D2 a。1297年王室采邑之前非贵族爵领，然其伯爵以他侯为属约25年（F3）：曼恩之于格三世被迫承认黑富尔克为宗主（约991—1015年），南特伯爵自灰斗篷若弗鲁瓦'
              '起及孔克勒伊之役（992年）后复为安茹之臣属，富尔克以摄政统治旺多姆（1023—1027年），其后铁锤若弗鲁瓦取之（1032—1056年）。自红发富尔克起计：898年后为子爵，10世纪二十至四十年代'
              '称伯爵（约930年）。1144年起与诺曼底、1154年起与英格兰为君合国（§3.2）。1204年终：腓力二世取昂热与卢瓦尔河诸堡（希农1205年陷落）；后来之安茹伯爵与公爵领有王室采邑（X0968）。证据等级A。'))],
          ANJ_PH, W + ';' + B_FULK, 'County of Anjou c. 930–1204 (R1 a, F3; D2 a)')
NEWP = [NOR, AQU, BRI, ANJ]
assert NEWP == ['P02083', 'P02084', 'P02085', 'P02086'], NEWP

# ------------------------------------------------------------------ 3. France re-phased (§1a; Ph7 names without evaluative words)
rp(FRA, [
    P(843, 888, 'Carolingian kings of West Francia', '西法兰克之加洛林诸王',
      'From the Treaty of Verdun (843): Charles the Bald fought Bretons, Vikings and his brothers, took western Lotharingia at Meerssen (870) and was crowned emperor (875); Louis the Stammerer, Louis III, Carloman II and Charles the Fat, until the magnates elected Odo (888).',
      '自凡尔登条约（843年）起：秃头查理与布列塔尼人、维京人及其兄弟交战，依墨尔森条约取洛林西部（870年）并加冕为皇帝（875年）；口吃路易、路易三世、卡洛曼二世与胖子查理，至权贵选立厄德（888年）止。'),
    P(888, 987, 'Robertian and late Carolingian kings', '罗贝尔家族与晚期加洛林诸王',
      'From Odo\'s election (888), the defender of Paris against the Norse: the crown alternated between the Carolingians (Charles the Simple, Louis IV, Lothair, Louis V) and the Robertians (Robert I) and Rudolph of Burgundy while Normandy, Aquitaine and Anjou took shape, until Hugh Capet\'s election (987).',
      '自抗北欧人而守巴黎之厄德当选（888年）起：王位于加洛林家族（天真汉查理、路易四世、洛泰尔、路易五世）与罗贝尔家族（罗贝尔一世）及勃艮第之鲁道夫间更替，其间诺曼底、阿基坦与安茹成形，至于格·卡佩当选（987年）止。'),
    P(987, 1108, 'Early Capetian kings', '早期卡佩诸王',
      'From Hugh Capet (987): the kings had their sons crowned in their lifetime and held the Île-de-France and the Orléanais among the great fiefs; Robert II took the duchy of Burgundy for his house, Henry I and Philip I, until Louis VI (1108).',
      '自于格·卡佩（987年）起：国王生前为其子加冕，于诸大封国间据法兰西岛与奥尔良地区；罗贝尔二世为其家族取勃艮第公国，亨利一世与腓力一世，至路易六世（1108年）止。'),
    P(1108, 1180, 'Louis VI and Louis VII', '路易六世与路易七世',
      'From Louis VI (1108), who subdued the castellans of the demesne with Suger\'s counsel: Louis VII held Aquitaine by marriage (1137–1152) and led the Second Crusade; Gothic building began at Saint-Denis (1140s), until Philip II (1180).',
      '自借叙热之辅佐平定王领城堡主之路易六世（1108年）起：路易七世以婚姻领阿基坦（1137—1152年）并率第二次十字军；圣但尼开哥特式建筑之端（1140年代），至腓力二世（1180年）止。'),
    P(1180, 1226, 'Philip II and Louis VIII', '腓力二世与路易八世',
      'From Philip II Augustus (1180), the first "king of France": conquest of Normandy, Anjou and Poitou (1204–1205), victory at Bouvines (1214), baillis and a royal archive; Louis VIII took the Languedoc of the Albigensian Crusade, until his death (1226).',
      '自首位称“法兰西国王”之腓力二世·奥古斯都（1180年）起：征服诺曼底、安茹与普瓦图（1204—1205年），胜于布汶（1214年），设巴伊与王室档案；路易八世取阿尔比十字军所征之朗格多克，至其卒（1226年）止。'),
    P(1226, 1328, 'Louis IX and the last direct Capetians', '路易九世与末代卡佩直系诸王',
      'From Louis IX (1226), under Blanche of Castile\'s regency: crusades to Egypt and Tunis, the Treaty of Paris (1259), Toulouse inherited (1271); Philip IV\'s Estates General (1302) and the suppression of the Templars, Louis X, Philip V and Charles IV, until the direct line failed (1328).',
      '自布兰卡摄政下之路易九世（1226年）起：远征埃及与突尼斯，巴黎条约（1259年），继承图卢兹（1271年）；腓力四世之三级会议（1302年）与取缔圣殿骑士团，路易十世、腓力五世与查理四世，至直系断绝（1328年）止。'),
    P(1328, 1453, 'Valois kings and the Hundred Years\' War', '瓦卢瓦诸王与百年战争',
      'From Philip VI of Valois (1328): defeats at Crécy (1346) and Poitiers (1356), the Black Death and the Jacquerie; Charles V\'s recovery, the civil war of Armagnacs and Burgundians, the Treaty of Troyes (1420), Joan of Arc and Charles VII\'s reconquest, until Castillon (1453).',
      '自瓦卢瓦之腓力六世（1328年）起：败于克雷西（1346年）与普瓦捷（1356年），黑死病与扎克雷起义；查理五世之恢复，阿马尼亚克派与勃艮第派之内战，特鲁瓦条约（1420年），贞德与查理七世之收复，至卡斯蒂永之役（1453年）止。'),
    P(1453, 1562, 'Valois kings after the Hundred Years\' War', '百年战争后之瓦卢瓦诸王',
      'From the end of the Hundred Years\' War (1453): Louis XI took Burgundy (1477), Provence and Anjou (1481); Charles VIII and Louis XII married the heiress of Brittany; the Italian Wars, the French Renaissance of Francis I and Henry II, until the Massacre of Vassy began the Wars of Religion (1562).',
      '自百年战争结束（1453年）起：路易十一取勃艮第（1477年）、普罗旺斯与安茹（1481年）；查理八世与路易十二娶布列塔尼女继承人；意大利战争，弗朗索瓦一世与亨利二世之法国文艺复兴，至瓦西屠杀开宗教战争之端（1562年）止。'),
    P(1562, 1643, 'Wars of Religion, Henry IV and Louis XIII', '宗教战争、亨利四世与路易十三',
      'From the Massacre of Vassy (1562): eight wars between Catholics and Huguenots under Catherine de\' Medici\'s sons; Henry IV, the first Bourbon, and the Edict of Nantes (1598); Louis XIII and Richelieu entered the Thirty Years\' War (1635), until Louis XIII\'s death (1643).',
      '自瓦西屠杀（1562年）起：凯瑟琳·德·美第奇诸子治下天主教徒与胡格诺派八次战争；首位波旁国王亨利四世与南特敕令（1598年）；路易十三与黎塞留参加三十年战争（1635年），至路易十三卒（1643年）止。'),
    P(1643, 1715, 'Louis XIV', '路易十四',
      'From Louis XIV\'s accession (1643), under Anne of Austria and Mazarin: the Fronde, Westphalia (1648) and the Pyrenees (1659); personal rule from 1661, Colbert, Versailles (1682), the revocation of the Edict of Nantes (1685) and the wars of the League of Augsburg and the Spanish Succession, until his death (1715).',
      '自路易十四即位（1643年，奥地利的安妮与马扎然辅政）起：投石党运动，威斯特伐利亚和约（1648年）与比利牛斯条约（1659年）；1661年起亲政，柯尔贝尔，凡尔赛（1682年），撤销南特敕令（1685年）及奥格斯堡同盟战争与西班牙王位继承战争，至其卒（1715年）止。'),
    P(1715, 1792, 'Louis XV and Louis XVI', '路易十五与路易十六',
      'From Louis XV\'s accession (1715), under the Regency of Philippe d\'Orléans: Lorraine (1766) and Corsica (1768) gained, Canada lost in the Seven Years\' War (1763); the Enlightenment; Louis XVI aided the American Revolution, the fiscal crisis led to the Estates General and the Revolution (1789), until the abolition of the monarchy (1792).',
      '自路易十五即位（1715年，奥尔良公爵腓力摄政）起：得洛林（1766年）与科西嘉（1768年），七年战争失加拿大（1763年）；启蒙运动；路易十六援助美国革命，财政危机引致三级会议与大革命（1789年），至君主制废除（1792年）止。')],
   W)

# ------------------------------------------------------------------ 4. RULERS (every legacy row checked against enwiki "List of French monarchs")
LEGACY = [FRA]
USED = set()
LEG_RIDS = {r['ruler_id'] for pid in LEGACY for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, cert='certain', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基'),
      acting='false', sp='exact', ep=None):
    if rid and zh is None:
        zh = row(rid)['name_zh']
    if rid and en is None:
        en = row(rid)['name_en']
    if ep is None:
        ep = 'exact' if e != '' else ''
    if s == '':
        sp = ''
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp,
             end_precision=ep, is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED and rid in LEG_RIDS and row(rid)['polity_id'] == pid, rid
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MON, RIV, REG = 'monarch', 'rival_claimant', 'regent'
def RUN(pid, rows, src, lst, title=KING):
    for x in rows:
        rid, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON)
        R(pid, rid, kw.pop('en', None), kw.pop('zh', None), s, e, kw.pop('title', title), ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
def NEW(pid, rows, src, lst, title):
    for x in rows:
        en, zh, s, e, cert, xe, xz, *rest = x
        kw = dict(next((a for a in rest if isinstance(a, dict)), {}))
        alt = [a for a in rest if not isinstance(a, dict)]
        ro = kw.pop('role', MON)
        R(pid, None, en, zh, s, e, kw.pop('title', title), ro, cert=cert, x_en=xe, x_zh=xz, src=kw.pop('src', src), lst=lst,
          alt_en=alt[0] if alt else '', alt_zh=alt[1] if alt else '', **kw)
C, PR, DI = 'certain', 'probable', 'disputed'
CI = {'sp': 'circa'}

# ---- France: all 44 legacy rows match "List of French monarchs"; John I added; regents and rival kings added
LFR = ('enwiki "List of French monarchs"', '英文维基“法国君主列表”')
RUN(FRA, [
    ('R006191', 843, 877, C, 'Carolingian; king of West Francia by the Treaty of Verdun; emperor from 875', '加洛林家族；依凡尔登条约为西法兰克国王；875年起为皇帝', 'Charles II', '查理二世'),
    ('R006192', 877, 879, C, 'son of Charles the Bald', '秃头查理之子', 'Louis II', '路易二世'),
    ('R006193', 879, 882, C, 'jointly with his brother Carloman II', '与其弟卡洛曼二世共治'),
    ('R006194', 879, 884, C, 'jointly with Louis III until 882', '882年前与路易三世共治'),
    ('R006195', 884, 888, C, 'emperor; deposed 887', '皇帝；887年被废', 'Charles III the Fat', '查理三世'),
    ('R006196', 888, 898, C, 'Robertian; elected by the magnates (888)', '罗贝尔家族；为权贵所选立（888年）'),
    ('R006197', 898, 922, C, 'Carolingian; crowned as a rival king in 893, sole king from Odo\'s death (898); deposed 922, died in captivity 929', '加洛林家族；893年加冕为对立国王，厄德卒（898年）后独为国王；922年被废，929年死于囚禁', 'Charles III', '糊涂查理'),
    ('R006198', 922, 923, C, 'Robertian; elected against Charles the Simple, killed at Soissons', '罗贝尔家族；为对抗天真汉查理而被选立，战死于苏瓦松'),
    ('R006199', 923, 936, C, 'Bosonid, duke of Burgundy; son-in-law of Robert I', '博索家族，勃艮第公爵；罗贝尔一世之婿', 'Rudolph of Burgundy', '勃艮第的鲁道夫'),
    ('R006200', 936, 954, C, 'Carolingian; recalled from England (Outremer)', '加洛林家族；自英格兰召回（海外归来者）', 'Louis d\'Outremer', '海外归来者路易'),
    ('R006201', 954, 986, C, 'son of Louis IV', '路易四世之子'),
    ('R006202', 986, 987, C, 'the last Carolingian king', '末代加洛林国王', 'Louis the Do-Nothing', '懒王路易'),
    ('R007404', 987, 996, C, 'Capetian; elected at Senlis (987)', '卡佩家族；于桑利斯被选立（987年）'),
    ('R007405', 996, 1031, C, 'crowned in his father\'s lifetime (987)', '于其父在世时加冕（987年）', 'Robert the Pious', '虔诚者罗贝尔'),
    ('R007406', 1031, 1060, C, '', ''),
    ('R007407', 1060, 1108, C, 'under the regency of Baldwin V of Flanders to 1067', '1067年前由佛兰德之鲍德温五世摄政'),
    ('R007408', 1108, 1137, C, '', '', 'Louis the Fat', '胖子路易'),
    ('R007409', 1137, 1180, C, 'duke of Aquitaine by his marriage to Eleanor (1137–1152)', '以娶埃莉诺为阿基坦公爵（1137—1152年）', 'Louis the Young', '少年路易'),
    ('R007410', 1180, 1223, C, 'the first to style himself King of France (rex Franciae)', '首位自称“法兰西国王”（rex Franciae）者', 'Philip Augustus', '腓力·奥古斯都'),
    ('R007411', 1223, 1226, C, '', '', 'Louis the Lion', '狮子路易'),
    ('R007412', 1226, 1270, C, 'under Blanche of Castile\'s regency to 1234; died at Tunis', '1234年前由卡斯蒂利亚的布兰卡摄政；卒于突尼斯', 'Saint Louis', '圣路易'),
    ('R007413', 1270, 1285, C, '', '', 'Philip the Bold', '勇敢者腓力'),
    ('R007414', 1285, 1314, C, 'king of Navarre by his marriage to Joan I (U0002)', '以娶胡安娜一世为纳瓦拉国王（U0002）', 'Philip the Fair', '美男子腓力'),
    ('R007415', 1314, 1316, C, '', '', 'Louis the Quarreller', '倔强者路易'),
    ('R007416', 1316, 1322, C, 'regent for his posthumous nephew John I, then king (November 1316)', '先为其遗腹侄约翰一世摄政，后为国王（1316年11月）', 'Philip the Tall', '高个子腓力'),
    ('R007417', 1322, 1328, C, 'the last direct Capetian', '末代卡佩直系国王', 'Charles the Fair', '美男子查理'),
    ('R007418', 1328, 1350, C, 'Valois; chosen as the nearest male heir (1328)', '瓦卢瓦家族；以最近之男系继承人被选立（1328年）'),
    ('R007419', 1350, 1364, C, 'captured at Poitiers (1356), released 1360; died a prisoner in London', '于普瓦捷被俘（1356年），1360年获释；卒于伦敦囚所', 'John the Good', '好人约翰'),
    ('R007420', 1364, 1380, C, '', '', 'Charles the Wise', '智者查理'),
    ('R007421', 1380, 1422, C, 'under his uncles\' regency to 1388; recurrent insanity from 1392', '1388年前由诸叔摄政；1392年起屡发精神病', 'Charles the Mad', '疯王查理'),
    ('R007422', 1422, 1461, C, 'disinherited by the Treaty of Troyes; crowned at Reims (1429)', '为特鲁瓦条约剥夺继承权；于兰斯加冕（1429年）', 'Charles the Victorious', '胜利者查理'),
    ('R007423', 1461, 1483, C, '', '', 'Louis the Prudent', '谨慎者路易'),
    ('R007424', 1483, 1498, C, 'duke of Brittany by his marriage to Anne (1491)', '以娶安妮为布列塔尼公爵（1491年）', 'Charles the Affable', '和蔼者查理'),
    ('R007425', 1498, 1515, C, 'Valois-Orléans; duke of Brittany by his marriage to Anne (1499)', '瓦卢瓦-奥尔良家族；以娶安妮为布列塔尼公爵（1499年）', 'Father of the People', '人民之父'),
    ('R007426', 1515, 1547, C, 'Valois-Angoulême; captured at Pavia (1525)', '瓦卢瓦-昂古莱姆家族；于帕维亚被俘（1525年）'),
    ('R007427', 1547, 1559, C, '', ''),
    ('R007428', 1559, 1560, C, 'king of Scots by his marriage to Mary', '以娶玛丽为苏格兰国王'),
    ('R007429', 1560, 1574, C, 'under Catherine de\' Medici\'s regency to 1563', '1563年前由凯瑟琳·德·美第奇摄政'),
    ('R007430', 1574, 1589, C, 'king of Poland 1573–1575 (U0033); assassinated', '1573—1575年为波兰国王（U0033）；遇刺'),
    ('R007431', 1589, 1610, C, 'Bourbon; king of Navarre (U0003); recognised in Paris from 1594; assassinated', '波旁家族；纳瓦拉国王（U0003）；1594年起为巴黎所承认；遇刺', 'Henry the Great', '亨利大帝'),
    ('R007432', 1610, 1643, C, 'under Marie de\' Medici\'s regency to 1614', '1614年前由玛丽·德·美第奇摄政', 'Louis the Just', '正义者路易'),
    ('R007433', 1643, 1715, C, 'under Anne of Austria\'s regency to 1651; personal rule from 1661', '1651年前由奥地利的安妮摄政；1661年起亲政', 'the Sun King', '太阳王'),
    ('R007434', 1715, 1774, C, 'under the regency of Philippe d\'Orléans to 1723', '1723年前由奥尔良公爵腓力摄政', 'Louis the Beloved', '被喜爱者路易'),
    ('R007435', 1774, 1792, C, 'King of the French from 1791; suspended 10 August 1792, deposed with the abolition of the monarchy (21 September)', '1791年起称法国人的国王；1792年8月10日被停职，随君主制废除而被废黜（9月21日）')],
    W, LFR)
NEW(FRA, [
    ('John I', '约翰一世', 1316, 1316, C, 'posthumous son of Louis X, king from his birth (15 November 1316) to his death five days later', '路易十世之遗腹子，自出生（1316年11月15日）至五日后夭折为国王', 'John the Posthumous', '遗腹子约翰'),
    ('Charles the Simple', '查理三世', 893, 898, C, 'crowned at Reims (28 January 893) against Odo; recognised as his heir (897)', '于兰斯加冕（893年1月28日）以对抗厄德；897年被承认为其继承人', 'Charles III', '糊涂查理', {'role': RIV}),
    ('Henry VI of England', '英格兰的亨利六世', 1422, 1453, C, 'king of France under the Treaty of Troyes in the Lancastrian north, crowned at Notre-Dame (1431); his rule ended with the loss of Normandy (1450) and Guyenne (1453)', '依特鲁瓦条约于兰开斯特所据北部为法国国王，于巴黎圣母院加冕（1431年）；其统治随失诺曼底（1450年）与吉耶讷（1453年）而终', {'role': RIV}),
    ('Charles X', '查理十世', 1589, 1590, C, 'Charles, Cardinal de Bourbon, proclaimed king by the Catholic League while Henry IV\'s prisoner; died 9 May 1590', '波旁枢机主教查理，为亨利四世所囚时被天主教联盟拥立为王；1590年5月9日卒', 'Cardinal de Bourbon', '波旁枢机主教', {'role': RIV}),
    ('Blanche of Castile', '卡斯蒂利亚的布兰卡', 1226, 1234, C, 'queen mother; regent for Louis IX', '王太后；为路易九世摄政', {'role': REG, 'title': QREGENT}),
    ('Blanche of Castile', '卡斯蒂利亚的布兰卡', 1248, 1252, C, 'regent again during Louis IX\'s crusade, until her death (27 November 1252)', '路易九世十字军期间再度摄政，至其卒（1252年11月27日）', {'role': REG, 'title': QREGENT}),
    ('Philip of Poitiers', '普瓦捷的腓力', 1316, 1316, C, 'regent after Louis X\'s death (June 1316) until he took the crown as Philip V (November)', '路易十世卒（1316年6月）后摄政，至其即位为腓力五世（11月）', {'role': REG, 'title': REGENT}),
    ('Charles, Dauphin of France', '法国王太子查理', 1356, 1360, C, 'lieutenant and from 1358 regent during John II\'s captivity; later Charles V', '约翰二世被俘期间为王国代理官，1358年起为摄政；后为查理五世', {'role': REG, 'title': REGENT}),
    ('Anne of France', '法兰西的安妮', 1483, 1491, PR, 'Anne of Beaujeu, governed for her brother Charles VIII with her husband Peter of Bourbon', '博热的安妮，与其夫波旁的皮埃尔为其弟查理八世执政', 'Anne of Beaujeu', '博热的安妮', {'role': REG, 'title': REGENT_N}),
    ('Louise of Savoy', '萨伏依的路易丝', 1525, 1526, C, 'regent during Francis I\'s captivity after Pavia (February 1525 – March 1526)', '弗朗索瓦一世于帕维亚被俘期间摄政（1525年2月—1526年3月）', {'role': REG, 'title': REGENT_N}),
    ('Catherine de\' Medici', '凯瑟琳·德·美第奇', 1560, 1563, C, 'queen mother; governor of the realm for Charles IX until his majority (August 1563)', '王太后；为查理九世摄政至其成年（1563年8月）', {'role': REG, 'title': QREGENT}),
    ('Marie de\' Medici', '玛丽·德·美第奇', 1610, 1614, C, 'queen mother; regent for Louis XIII (May 1610 – October 1614)', '王太后；为路易十三摄政（1610年5月—1614年10月）', {'role': REG, 'title': QREGENT}),
    ('Anne of Austria', '奥地利的安妮', 1643, 1651, C, 'queen mother; regent for Louis XIV with Cardinal Mazarin as chief minister (May 1643 – September 1651)', '王太后；以马扎然枢机主教为首席大臣为路易十四摄政（1643年5月—1651年9月）', {'role': REG, 'title': QREGENT}),
    ('Philippe II, Duke of Orléans', '奥尔良公爵腓力二世', 1715, 1723, C, 'regent for Louis XV (September 1715 – February 1723)', '为路易十五摄政（1715年9月—1723年2月）', 'the Regent', '摄政王', {'role': REG, 'title': REGENT})],
    W, LFR, KING)

# ---- Normandy: enwiki "Duke of Normandy" (list 911–1204), zhwiki "诺曼底公爵"
LNO = ('enwiki "Duke of Normandy" (list of dukes 911–1204)', '英文维基“诺曼底公爵”（911—1204年公爵列表）')
NEW(NOR, [
    ('Rollo', '罗洛', 911, 927, PR, 'count of Rouen by the Treaty of Saint-Clair-sur-Epte; no title is recorded in his own lifetime; withdrew in favour of his son c. 927 and died 928/933', '依圣克莱尔-埃普特条约为鲁昂伯爵；生前无称号记载；约927年让位于其子，卒于928/933年', 'Robert of Normandy', '诺曼底的罗贝尔', {'title': COUNT, 'ep': 'circa'}),
    ('William I', '纪尧姆一世', 927, 942, C, 'count; murdered at Picquigny (17 December 942)', '伯爵；于皮基尼遇刺（942年12月17日）', 'William Longsword', '长剑威廉', {'title': COUNT}),
    ('Richard I', '理查一世', 942, 996, C, 'count (marquis in a diploma of 966); a minor, whose land Louis IV held 943–945', '伯爵（966年文书称侯）；幼年继位，其地943—945年为路易四世所据', 'Richard the Fearless', '无畏者理查', {'title': COUNT}),
    ('Richard II', '理查二世', 996, 1026, C, 'the first to style himself duke (charter for Fécamp, 1006)', '首位自称公爵者（1006年致费康之特许状）', 'Richard the Good', '好人理查', {'title': DUKE}),
    ('Richard III', '理查三世', 1026, 1027, C, '', '', {'title': DUKE}),
    ('Robert I', '罗贝尔一世', 1027, 1035, C, 'died at Nicaea returning from Jerusalem', '自耶路撒冷返回途中卒于尼西亚', 'Robert the Magnificent', '豪华者罗贝尔', {'title': DUKE}),
    ('William II', '纪尧姆二世', 1035, 1087, C, 'king of England from 1066 (personal union)', '1066年起为英格兰国王（君合国）', 'William the Conqueror', '征服者威廉', {'title': DUKE}),
    ('Robert II', '罗贝尔二世', 1087, 1106, C, 'pawned the duchy to William Rufus for the First Crusade (1096–1100); defeated and captured at Tinchebray', '为第一次十字军将公国典押予红脸威廉（1096—1100年）；于坦什布赖战败被俘', 'Robert Curthose', '短袜罗贝尔', {'title': DUKE}),
    ('Henry I', '亨利一世', 1106, 1135, C, 'king of England', '英格兰国王', 'Henry Beauclerc', '儒雅者亨利', {'title': DUKE}),
    ('William Clito', '克利托威廉', 1106, 1128, C, 'son of Robert Curthose; claimant backed by Louis VI, count of Flanders 1127–1128', '短袜罗贝尔之子；路易六世支持之主张者，1127—1128年为佛兰德伯爵', {'title': DUKE, 'role': RIV}),
    ('Stephen', '艾蒂安', 1135, 1144, C, 'king of England; lost the duchy to Geoffrey of Anjou in the Anarchy', '英格兰国王；无政府时期失公国于安茹之若弗鲁瓦', 'Stephen of Blois', '布卢瓦的斯蒂芬', {'title': DUKE}),
    ('Geoffrey', '若弗鲁瓦', 1144, 1150, C, 'count of Anjou; conquered Normandy and resigned it to his son', '安茹伯爵；征服诺曼底并让予其子', 'Geoffrey Plantagenet', '若弗鲁瓦·金雀花', {'title': DUKE}),
    ('Henry II', '亨利二世', 1150, 1189, C, 'king of England from 1154; his son Henry the Young King was associated but never ruled alone', '1154年起为英格兰国王；其子幼王亨利为共治名号而未尝独治', {'title': DUKE}),
    ('Richard IV', '理查四世', 1189, 1199, C, 'king of England (Richard I)', '英格兰国王（理查一世）', 'Richard the Lionheart', '狮心王理查', {'title': DUKE}),
    ('John', '让', 1199, 1204, C, 'king of England; lost mainland Normandy to Philip II', '英格兰国王；大陆诺曼底失于腓力二世', 'John Lackland', '无地王约翰', {'title': DUKE})],
    W, LNO, DUKE)

# ---- Aquitaine: enwiki "Duke of Aquitaine", zhwiki "阿基坦公爵"
LAQ = ('enwiki "Duke of Aquitaine"', '英文维基“阿基坦公爵”')
SAQ = W + ';' + LOC_AQ
NEW(AQU, [
    ('Ebalus', '埃巴卢斯', 927, 935, PR, 'count of Poitou from 902; duke 927–932, when the counts of Toulouse took the title', '902年起为普瓦图伯爵；927—932年为公爵，其后公爵称号为图卢兹伯爵所取', 'Ebalus Manzer', '私生子埃巴卢斯'),
    ('William III', '纪尧姆三世', 935, 963, PR, 'count of Poitou from 935; "count of the duchy" from 959 and duke from 962, after Hugh the Great\'s death', '935年起为普瓦图伯爵；959年起称“公国伯爵”，大于格卒后962年起称公爵', 'William Towhead', '淡黄发威廉'),
    ('William IV', '纪尧姆四世', 963, 995, C, '', '', 'William Iron Arm', '铁臂威廉'),
    ('William V', '纪尧姆五世', 995, 1030, C, '', '', 'William the Great', '伟大的威廉'),
    ('William VI', '纪尧姆六世', 1030, 1038, C, '', '', 'William the Fat', '胖子威廉'),
    ('Odo', '厄德', 1038, 1039, C, 'also duke of Gascony (from 1032)', '兼为加斯科涅公爵（1032年起）', 'Odo of Gascony', '加斯科涅的厄德'),
    ('William VII', '纪尧姆七世', 1039, 1058, C, '', '', 'William the Eagle', '鹰威廉'),
    ('William VIII', '纪尧姆八世', 1058, 1086, C, 'born Guy-Geoffrey; won Gascony (1052)', '原名居伊-若弗鲁瓦；取加斯科涅（1052年）', 'Guy-Geoffrey', '居伊-若弗鲁瓦'),
    ('William IX', '纪尧姆九世', 1086, 1127, C, 'the first troubadour whose songs survive; the list gives 1127 (other sources 1126)', '其诗歌传世之首位游吟诗人；列表作1127年（他源作1126年）', 'William the Troubadour', '游吟诗人威廉'),
    ('William X', '纪尧姆十世', 1127, 1137, C, 'died on pilgrimage to Compostela', '朝圣孔波斯特拉途中卒', 'William the Saint', '圣徒威廉'),
    ('Eleanor', '埃莉诺', 1137, 1204, C, 'duchess in her own right; queen of France (1137–1152) and of England (1154–1189)', '以本身权利为女公爵；法国王后（1137—1152年）与英格兰王后（1154—1189年）', 'Eleanor of Aquitaine', '阿基坦的埃莉诺', {'title': DUCHESS}),
    ('Louis', '路易', 1137, 1152, C, 'Louis VII of France, duke by marriage; the marriage annulled (March 1152)', '法王路易七世，以婚姻为公爵；婚姻宣告无效（1152年3月）', 'Louis VII of France', '法王路易七世'),
    ('Henry', '亨利', 1152, 1172, C, 'Henry II of England, duke by marriage (18 May 1152), until Richard\'s investiture', '英王亨利二世，以婚姻为公爵（1152年5月18日），至理查受封', 'Henry II of England', '英王亨利二世'),
    ('Richard', '理查', 1172, 1199, C, 'invested at Limoges (June 1172); king of England from 1189', '于利摩日受封（1172年6月）；1189年起为英格兰国王', 'Richard I of England', '英王理查一世'),
    ('John', '约翰', 1199, 1216, C, 'King John of England; duke beside his mother until 1204', '英格兰约翰王；1204年前与其母并为公爵', 'John of England', '英王约翰'),
    ('Henry III', '亨利三世', 1216, 1272, C, 'king of England; renounced Poitou and Normandy by the Treaty of Paris (1259), holding Guyenne as a peer of France', '英格兰国王；依巴黎条约（1259年）放弃普瓦图与诺曼底，以法国贵族身份领吉耶讷', 'Henry III of England', '英王亨利三世'),
    ('Edward I', '爱德华一世', 1272, 1307, C, 'king of England; lord of Gascony under his father from 1254', '英格兰国王；1254年起于其父治下为加斯科涅领主', 'Edward I of England', '英王爱德华一世'),
    ('Edward II', '爱德华二世', 1307, 1325, C, 'king of England; resigned the duchy to his son (1325)', '英格兰国王；1325年将公国让予其子', 'Edward II of England', '英王爱德华二世'),
    ('Edward III', '爱德华三世', 1325, 1362, C, 'duke from 1325, king of England from 1327; sovereign lord of Aquitaine by the Treaty of Brétigny (1360)', '1325年起为公爵，1327年起为英格兰国王；依布雷蒂尼和约为阿基坦之主权领主（1360年）', 'Edward III of England', '英王爱德华三世'),
    ('Edward of Woodstock', '伍德斯托克的爱德华', 1362, 1372, C, 'the Black Prince, prince of Aquitaine and Gascony by his father\'s grant (19 July 1362); resigned 6 October 1372', '黑太子，依其父之授予为阿基坦与加斯科涅亲王（1362年7月19日）；1372年10月6日辞去', 'the Black Prince', '黑太子', {'title': PRINCE}),
    ('Edward III', '爱德华三世', 1372, 1377, C, 'resumed the duchy', '复领公国', 'Edward III of England', '英王爱德华三世'),
    ('Richard II', '理查二世', 1377, 1390, C, 'king of England', '英格兰国王', 'Richard II of England', '英王理查二世'),
    ('John of Gaunt', '冈特的约翰', 1390, 1399, C, 'duke by his nephew Richard II\'s grant for life; died 3 February 1399', '依其侄理查二世之授予终身为公爵；1399年2月3日卒'),
    ('Richard II', '理查二世', 1399, 1399, C, 'resumed the duchy (February – September 1399) until his deposition', '复领公国（1399年2月—9月），至其被废', 'Richard II of England', '英王理查二世'),
    ('Henry IV', '亨利四世', 1399, 1400, PR, 'king of England; granted the duchy to his son (c. 1400)', '英格兰国王；约1400年将公国授予其子', 'Henry IV of England', '英王亨利四世', {'ep': 'circa'}),
    ('Henry V', '亨利五世', 1400, 1422, PR, 'Henry of Monmouth, duke from c. 1400; king of England from 1413', '蒙茅斯的亨利，约1400年起为公爵；1413年起为英格兰国王', 'Henry V of England', '英王亨利五世', {'sp': 'circa'}),
    ('Henry VI', '亨利六世', 1422, 1453, C, 'king of England; lost the duchy at Castillon (1453)', '英格兰国王；于卡斯蒂永失公国（1453年）', 'Henry VI of England', '英王亨利六世')],
    SAQ, LAQ, DUKE)

# ---- Brittany: enwiki "Duke of Brittany" (list of rulers), zhwiki "布列塔尼统治者列表"
LBR = ('enwiki "Duke of Brittany" (list of rulers of Brittany)', '英文维基“布列塔尼公爵”（布列塔尼统治者列表）')
SBR = W + ';' + EB_NOM
NEW(BRI, [
    ('Nominoe', '诺米诺埃', 845, 851, C, 'count of Vannes and missus of Louis the Pious from 831; independent from Ballon (845); died 7 March 851', '831年起为瓦讷伯爵与虔诚者路易之钦差；巴隆之役（845年）后独立；851年3月7日卒', {'title': DUKE}),
    ('Erispoe', '埃里斯波', 851, 857, C, 'son of Nominoe; king by the Treaty of Angers (851); murdered by Salomon (November 857)', '诺米诺埃之子；依昂热条约称王（851年）；为所罗门所弑（857年11月）'),
    ('Salomon', '所罗门', 857, 874, C, 'king; gained the Cotentin and Avranchin (867); murdered (874)', '国王；得科唐坦与阿夫朗舍（867年）；遇弑（874年）'),
    ('Pascweten', '帕斯基坦', 874, 877, PR, 'count of Vannes; ruled the south jointly with Gurvand', '瓦讷伯爵；与古尔万分治南部', {'title': DUKE}),
    ('Gurvand', '古尔万', 874, 877, PR, 'count of Rennes; ruled the north', '雷恩伯爵；统治北部', {'title': DUKE}),
    ('Judicael', '朱迪卡埃尔', 877, 888, PR, 'ruled the north beside Alan; killed at Questembert (888 or 889)', '与阿兰并治北部；战死于凯斯唐贝尔（888或889年）', {'title': DUKE}),
    ('Alan I', '阿兰一世', 877, 907, C, 'count of Vannes; sole ruler from 888/889 and king from c. 890', '瓦讷伯爵；888/889年起独治，约890年起称王', 'Alan the Great', '大阿兰'),
    ('Gourmaëlon', '古美隆', 908, 913, PR, 'count of Cornouaille, ruled as guardian of the kingdom; killed by the Norse (913/914)', '科努瓦耶伯爵，以王国监护者身份统治；为北欧人所杀（913/914年）', {'title': COUNT, 'ep': 'circa'}),
    ('Alan II', '阿兰二世', 936, 952, C, 'grandson of Alan I; returned from England (936), defeated the Norse at Trans (939); paid homage to Louis IV (942)', '阿兰一世之孙；自英格兰返回（936年），于特朗败北欧人（939年）；向路易四世效忠（942年）', 'Alan Barbetorte', '大胡子阿兰', {'title': DUKE}),
    ('Drogo', '德罗贡', 952, 958, PR, 'a child, under the guardianship of Fulk II of Anjou', '幼童，由安茹之富尔克二世监护', {'title': DUKE}),
    ('Hoël I', '奥埃尔一世', 958, 981, PR, 'illegitimate son of Alan II; count of Nantes', '阿兰二世之私生子；南特伯爵', {'title': DUKE}),
    ('Guerech', '盖雷克', 981, 988, PR, 'brother of Hoël I', '奥埃尔一世之弟', {'title': DUKE}),
    ('Alan', '阿兰', 988, 990, PR, 'son of Guerech, count of Nantes', '盖雷克之子，南特伯爵', 'Alan of Nantes', '南特的阿兰', {'title': DUKE}),
    ('Conan I', '孔南一世', 990, 992, C, 'count of Rennes; killed at Conquereuil (27 June 992)', '雷恩伯爵；战死于孔克勒伊（992年6月27日）', {'title': DUKE}),
    ('Geoffrey I', '若弗鲁瓦一世', 992, 1008, C, '', '', {'title': DUKE}),
    ('Alan III', '阿兰三世', 1008, 1040, C, 'with his brother Odo as regent, then co-ruler, to 1034', '1034年前其弟厄德先为摄政后为共治者', {'title': DUKE}),
    ('Odo I', '厄德一世', 1040, 1057, PR, 'count of Penthièvre; regent for his nephew Conan II', '庞蒂耶夫勒伯爵；为其侄孔南二世摄政', {'title': REGENT, 'role': REG}),
    ('Conan II', '孔南二世', 1040, 1066, C, '', '', {'title': DUKE}),
    ('Hawise', '哈瓦丝', 1066, 1072, C, 'daughter of Alan III; ruled with her husband Hoël II', '阿兰三世之女；与其夫奥埃尔二世共治', {'title': DUCHESS}),
    ('Hoël II', '奥埃尔二世', 1066, 1072, C, 'count of Cornouaille, duke by marriage', '科努瓦耶伯爵，以婚姻为公爵', {'title': DUKE}),
    ('Hoël II', '奥埃尔二世', 1072, 1084, C, 'regent for his son Alan IV', '为其子阿兰四世摄政', {'title': REGENT, 'role': REG}),
    ('Alan IV', '阿兰四世', 1072, 1112, C, 'went on the First Crusade; abdicated (1112)', '参加第一次十字军；1112年退位', 'Alan Fergant', '阿兰·费尔冈', {'title': DUKE}),
    ('Conan III', '孔南三世', 1112, 1148, C, '', '', 'Conan the Fat', '胖子孔南', {'title': DUKE}),
    ('Bertha', '贝尔特', 1148, 1156, C, 'daughter of Conan III; ruled with her second husband Odo II', '孔南三世之女；与其第二任丈夫厄德二世共治', {'title': DUCHESS}),
    ('Odo II', '厄德二世', 1148, 1156, C, 'viscount of Porhoët, duke by marriage', '波尔霍埃子爵，以婚姻为公爵', {'title': DUKE}),
    ('Conan IV', '孔南四世', 1156, 1166, C, 'forced by Henry II to abdicate for his daughter (1166)', '为亨利二世所迫让位于其女（1166年）', {'title': DUKE}),
    ('Constance', '康斯坦丝', 1166, 1201, C, 'a child under Henry II\'s guardianship to 1181; ruled with Geoffrey II (1181–1186), Arthur (from 1196) and Guy of Thouars (from 1199)', '1181年前处亨利二世监护下之幼女；与若弗鲁瓦二世（1181—1186年）、阿蒂尔（1196年起）及图阿尔之居伊（1199年起）共治', {'title': DUCHESS}),
    ('Geoffrey II', '若弗鲁瓦二世', 1181, 1186, C, 'son of Henry II, duke by marriage; issued the Assize of Count Geoffrey (1185)', '亨利二世之子，以婚姻为公爵；颁布若弗鲁瓦伯爵法令（1185年）', {'title': DUKE}),
    ('Arthur I', '阿蒂尔一世', 1196, 1203, C, 'son of Geoffrey II and Constance; disappeared in King John\'s captivity (1203)', '若弗鲁瓦二世与康斯坦丝之子；于约翰王囚禁中失踪（1203年）', {'title': DUKE}),
    ('Guy of Thouars', '图阿尔的居伊', 1199, 1201, C, 'third husband of Constance, duke by marriage', '康斯坦丝之第三任丈夫，以婚姻为公爵', {'title': DUKE}),
    ('Guy of Thouars', '图阿尔的居伊', 1203, 1213, C, 'regent for his daughter Alix', '为其女阿丽丝摄政', {'title': REGENT, 'role': REG}),
    ('Alix', '阿丽丝', 1203, 1221, C, 'daughter of Constance and Guy; married Peter of Dreux at Philip II\'s choice (1213)', '康斯坦丝与居伊之女；依腓力二世之选择嫁德勒的皮埃尔（1213年）', {'title': DUCHESS}),
    ('Peter I', '皮埃尔一世', 1213, 1221, C, 'Peter Mauclerc of Dreux, duke by marriage (D5 a: no gap)', '德勒的皮埃尔·莫克莱尔，以婚姻为公爵（D5 a：不设中断）', 'Peter Mauclerc', '皮埃尔·莫克莱尔', {'title': DUKE}),
    ('Peter I', '皮埃尔一世', 1221, 1237, C, 'regent for his son John I', '为其子约翰一世摄政', 'Peter Mauclerc', '皮埃尔·莫克莱尔', {'title': REGENT, 'role': REG}),
    ('John I', '约翰一世', 1221, 1286, C, 'of age 1237', '1237年成年', 'John the Red', '红发约翰', {'title': DUKE}),
    ('John II', '约翰二世', 1286, 1305, C, 'duke and peer of France (1297)', '公爵兼法国贵族（1297年）', {'title': DUKE}),
    ('Arthur II', '阿蒂尔二世', 1305, 1312, C, '', '', {'title': DUKE}),
    ('John III', '约翰三世', 1312, 1341, C, 'died without an heir (30 April 1341)', '无嗣而卒（1341年4月30日）', 'John the Good', '好人约翰', {'title': DUKE}),
    ('Joan of Penthièvre', '庞蒂耶夫勒的让娜', 1341, 1364, C, 'niece of John III; duchess recognised by Philip VI (Conflans, 1341); kept the title after Guérande (1365)', '约翰三世之侄女；为腓力六世所承认之女公爵（孔夫兰，1341年）；盖朗德条约后保留称号（1365年）', 'Joan the Lame', '跛足让娜', {'title': DUCHESS}),
    ('Charles of Blois', '布卢瓦的夏尔', 1341, 1364, C, 'husband of Joan, duke by marriage; killed at Auray (29 September 1364)', '让娜之夫，以婚姻为公爵；战死于欧赖（1364年9月29日）', {'title': DUKE}),
    ('John of Montfort', '蒙福尔的约翰', 1341, 1345, C, 'half-brother of John III; claimant backed by Edward III', '约翰三世之异母弟；爱德华三世支持之主张者', {'title': DUKE, 'role': RIV}),
    ('John IV', '约翰四世', 1345, 1364, C, 'son of John of Montfort; claimant until Auray', '蒙福尔的约翰之子；欧赖之役前为主张者', 'John of Montfort', '蒙福尔的约翰', {'title': DUKE, 'role': RIV}),
    ('John IV', '约翰四世', 1364, 1399, C, 'duke by the victory of Auray and the Treaty of Guérande (1365)', '以欧赖之胜与盖朗德条约（1365年）为公爵', 'John the Conqueror', '征服者约翰', {'title': DUKE}),
    ('John V', '约翰五世', 1399, 1442, C, '', '', 'John the Wise', '智者约翰', {'title': DUKE}),
    ('Francis I', '弗朗索瓦一世', 1442, 1450, C, '', '', {'title': DUKE}),
    ('Peter II', '皮埃尔二世', 1450, 1457, C, '', '', {'title': DUKE}),
    ('Arthur III', '阿蒂尔三世', 1457, 1458, C, 'constable of France (Arthur de Richemont)', '法国陆军统帅（里什蒙的阿蒂尔）', 'Arthur de Richemont', '里什蒙的阿蒂尔', {'title': DUKE}),
    ('Francis II', '弗朗索瓦二世', 1458, 1488, C, 'defeated at Saint-Aubin-du-Cormier (July 1488); died 9 September 1488', '败于圣欧班迪科尔米耶（1488年7月）；1488年9月9日卒', {'title': DUKE}),
    ('Anne', '安妮', 1488, 1514, C, 'duchess; queen of France by her marriages to Charles VIII and Louis XII', '女公爵；先后嫁查理八世与路易十二为法国王后', 'Anne of Brittany', '布列塔尼的安妮', {'title': DUCHESS}),
    ('Charles', '夏尔', 1491, 1498, C, 'Charles VIII of France, duke by marriage (6 December 1491)', '法王查理八世，以婚姻为公爵（1491年12月6日）', 'Charles VIII of France', '法王查理八世', {'title': DUKE}),
    ('Louis', '路易', 1499, 1514, C, 'Louis XII of France, duke by marriage (8 January 1499)', '法王路易十二，以婚姻为公爵（1499年1月8日）', 'Louis XII of France', '法王路易十二', {'title': DUKE}),
    ('Claude', '克洛德', 1514, 1524, C, 'daughter of Anne and Louis XII; queen of Francis I, who governed the duchy for her', '安妮与路易十二之女；弗朗索瓦一世之王后，弗朗索瓦代其治理公国', 'Claude of France', '法兰西的克洛德', {'title': DUCHESS}),
    ('Francis', '弗朗索瓦', 1514, 1515, C, 'husband of Claude, duke by marriage until he became Francis I of France (1 January 1515)', '克洛德之夫，以婚姻为公爵，至即位为法王弗朗索瓦一世（1515年1月1日）', 'Francis I of France', '法王弗朗索瓦一世', {'title': DUKE}),
    ('Francis III', '弗朗索瓦三世', 1524, 1532, C, 'the dauphin, under his father\'s administration; crowned at Rennes (1532), titular duke until his death (1536)', '王太子，处其父治理之下；于雷恩加冕（1532年），至其卒（1536年）为名义公爵', {'title': DUKE})],
    SBR, LBR, DUKE)

# ---- Anjou: enwiki "Count of Anjou", zhwiki "安茹伯爵"
LAN = ('enwiki "Count of Anjou"', '英文维基“安茹伯爵”')
SAN = W + ';' + B_FULK
NEW(ANJ, [
    ('Fulk I', '富尔克一世', 930, 942, PR, 'son of the viscount Ingelger; viscount after 898, count by the second quarter of the 10th century (the list gives 929)', '子爵英格尔格尔之子；898年后为子爵，10世纪二十至四十年代称伯爵（列表作929年）', 'Fulk the Red', '红发富尔克', CI),
    ('Fulk II', '富尔克二世', 942, 960, PR, 'the list gives 942–958; he died 11 November 960', '列表作942—958年；卒于960年11月11日', 'Fulk the Good', '好人富尔克'),
    ('Geoffrey I', '若弗鲁瓦一世', 960, 987, C, 'made the count of Nantes his vassal', '使南特伯爵称臣', 'Geoffrey Greymantle', '灰斗篷若弗鲁瓦'),
    ('Fulk III', '富尔克三世', 987, 1040, C, 'victor at Conquereuil (992) and Pontlevoy (1016); overlord of Maine and Nantes', '孔克勒伊（992年）与蓬勒瓦（1016年）之胜者；曼恩与南特之宗主', 'Fulk Nerra', '黑富尔克', {'src': SAN + ';' + BACH}),
    ('Geoffrey II', '若弗鲁瓦二世', 1040, 1060, C, 'took Touraine (1044) and the Vendômois; held Maine 1051–1060', '取图赖讷（1044年）与旺多姆地区；1051—1060年据曼恩', 'Geoffrey Martel', '铁锤若弗鲁瓦'),
    ('Geoffrey III', '若弗鲁瓦三世', 1060, 1067, C, 'nephew of Geoffrey II; deposed and imprisoned by his brother', '若弗鲁瓦二世之甥；为其弟所废并囚禁', 'Geoffrey the Bearded', '大胡子若弗鲁瓦'),
    ('Fulk IV', '富尔克四世', 1067, 1109, C, 'wrote a history of the counts', '撰伯爵家史', 'Fulk le Réchin', '暴躁者富尔克'),
    ('Geoffrey IV', '若弗鲁瓦四世', 1103, 1106, C, 'co-count with his father; killed at Candé (1106)', '与其父共为伯爵；战死于康代（1106年）', 'Geoffrey Martel the Younger', '小铁锤若弗鲁瓦'),
    ('Fulk V', '富尔克五世', 1106, 1129, C, 'co-count from 1106, sole count from 1109; gained Maine by marriage (1110); king of Jerusalem from 1131', '1106年起共为伯爵，1109年起独为伯爵；以婚姻得曼恩（1110年）；1131年起为耶路撒冷国王', 'Fulk the Young', '少年富尔克'),
    ('Geoffrey V', '若弗鲁瓦五世', 1129, 1151, C, 'duke of Normandy 1144–1150', '1144—1150年为诺曼底公爵', 'Geoffrey Plantagenet', '若弗鲁瓦·金雀花'),
    ('Henry', '亨利', 1151, 1189, C, 'Henry II of England (king from 1154)', '英王亨利二世（1154年起为国王）', 'Henry II of England', '英王亨利二世'),
    ('Richard', '理查', 1189, 1199, C, 'Richard I of England', '英王理查一世', 'Richard I of England', '英王理查一世'),
    ('John', '约翰', 1199, 1204, C, 'King John of England; lost Anjou to Philip II', '英格兰约翰王；安茹失于腓力二世', 'John of England', '英王约翰'),
    ('Arthur', '阿蒂尔', 1199, 1203, C, 'Arthur of Brittany, recognised by the Angevin barons and Philip II (1199); captured at Mirebeau (1202), disappeared 1203', '布列塔尼的阿蒂尔，为安茹诸侯与腓力二世所承认（1199年）；于米勒博被俘（1202年），1203年失踪', 'Arthur I of Brittany', '布列塔尼的阿蒂尔一世', {'role': RIV})],
    SAN, LAN, COUNT)

# ------------------------------------------------------------------ 5. attributes (§7): France's legacy undated rows replaced by dated rows
for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == FRA]:
    d.delete_attribute(FRA, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
F, T, N_ = 'false', 'true', None
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    sps = sorted(d.spans(pid), key=lambda x: int(x['start']))
    lo = s if s is not None else int(sps[0]['start'])
    hi = e if e is not None else int(sps[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=lo, end=hi, is_primary=primary, source=src, **kw)
CATH, OFF, GT, REL, LANG, ETH, CAP = 'rel.catholicism', 'official', 'government_type', 'religion', 'language', 'ethnic_group', 'capital'
FEUD, ABS = 'gov.mon.feudal', 'gov.mon.absolute'
LAT, FRE, OCC = 'lang.latin', 'lang.french', 'lang.old_occitan'
# France
A(FRA, GT, FEUD, '', N_, 1453, T, 'Feudal monarchy: the king ruled the demesne directly and the kingdom through princes with their own courts, coinage and armies (D6 a)',
  '封建君主制：国王直辖王领，经由自有法庭、铸币与军队之诸侯统治王国（D6 a）', cert='certain')
A(FRA, GT, ABS, '', 1453, N_, F, 'Autocratic monarchy: the permanent taille (1439) and the standing army (1445); the Estates General not summoned 1614–1789 (D6 a)',
  '君主专制：常设人头税（1439年）与常备军（1445年）；1614—1789年未召开三级会议（D6 a）')
A(FRA, REL, CATH, OFF, N_, N_, T, 'Catholic; the Gallican church (Pragmatic Sanction of Bourges 1438, Concordat of Bologna 1516); Huguenots tolerated under the Edict of Nantes (1598–1685)',
  '天主教；高卢教会（1438年布尔日国事诏书、1516年博洛尼亚政教协定）；南特敕令下容忍胡格诺派（1598—1685年）', cert='certain')
A(FRA, ETH, 'eth.frank', 'ruling', N_, 987, T, 'The Carolingians and the Robertians, Frankish houses', '加洛林家族与罗贝尔家族，法兰克世家', cert='certain')
A(FRA, ETH, 'eth.french', 'ruling', 987, N_, F, 'The Capetians and their Valois and Bourbon branches', '卡佩家族及其瓦卢瓦、波旁支系', cert='certain')
A(FRA, LANG, LAT, OFF, N_, 1539, T, 'Latin, the language of royal acts until the Ordinance of Villers-Cotterêts (1539)', '拉丁语，王室文书之语言，至维莱科特雷敕令（1539年）', cert='certain')
A(FRA, LANG, FRE, OFF, 1254, N_, F, 'French in royal acts from the mid-13th century; the sole language of law and administration from Villers-Cotterêts (1539)',
  '13世纪中叶起王室文书用法语；维莱科特雷敕令（1539年）起为唯一之法律与行政语言')
A(FRA, CAP, 'place.laon', 'seat', N_, 987, F, 'Laon, residence of the later Carolingians; Charles the Bald\'s court moved between palaces (Compiègne, Soissons)', '拉昂，晚期加洛林诸王之驻地；秃头查理之宫廷巡行诸宫（贡比涅、苏瓦松）')
A(FRA, CAP, 'place.paris', 'seat', 987, 1682, T, 'Paris, seat of the Capetian kings and of the Parlement', '巴黎，卡佩诸王与高等法院之驻地', cert='certain')
A(FRA, CAP, 'place.versailles', 'seat', 1682, 1789, F, 'Versailles, seat of the court and the councils from 1682', '凡尔赛，1682年起为宫廷与御前会议驻地', cert='certain')
A(FRA, CAP, 'place.paris', 'official', 1682, 1789, F, 'Paris remained the capital and the seat of the Parlement', '巴黎仍为首都与高等法院所在', cert='certain')
A(FRA, CAP, 'place.paris', 'seat', 1789, N_, F, 'The king brought back to Paris (October 1789)', '国王被迫迁回巴黎（1789年10月）', cert='certain')
def FIEF(pid, gt_en, gt_zh, rel_en, rel_zh):
    A(pid, GT, FEUD, '', N_, N_, T, gt_en, gt_zh, cert='certain')
    A(pid, REL, CATH, OFF, N_, N_, T, rel_en, rel_zh, cert='certain')
FIEF(NOR, 'Ducal rule over counts of the ducal kin and a feudal baronage; ducal coinage, courts and peace', '公爵统治公族伯爵与封建诸侯；公爵铸币、法庭与治安',
     'Catholic; the archbishopric of Rouen; Fécamp, Jumièges, Bec and the Caen abbeys', '天主教；鲁昂大主教区；费康、瑞米耶日、贝克与卡昂诸修道院')
A(NOR, ETH, 'eth.norse', 'ruling', N_, 1135, T, 'The house of Rollo, Norse by origin', '罗洛家族，诺斯人出身', cert='certain')
A(NOR, ETH, 'eth.french', 'ruling', 1135, N_, F, 'Stephen of Blois and the Angevin dukes', '布卢瓦的斯蒂芬与安茹系公爵', cert='certain')
A(NOR, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语', cert='certain')
A(NOR, CAP, 'place.rouen', 'seat', N_, N_, T, 'Rouen; Caen and Fécamp were ducal residences', '鲁昂；卡昂与费康为公爵行宫', cert='certain')
FIEF(AQU, 'Ducal rule over counts and castellans of Poitou, Limousin and Gascony; under the English kings a seneschal at Bordeaux', '公爵统治普瓦图、利穆赞与加斯科涅之伯爵与城堡主；英格兰国王治下设波尔多总管',
     'Catholic; Poitiers, Bordeaux and Limoges (Saint-Martial)', '天主教；普瓦捷、波尔多与利摩日（圣马夏尔）')
A(AQU, ETH, 'eth.french', 'ruling', N_, 1152, T, 'The Ramnulfid counts of Poitou (House of Poitiers)', '拉姆努尔夫家族普瓦图伯爵（普瓦捷家族）', cert='certain')
A(AQU, ETH, 'eth.english', 'ruling', 1152, N_, F, 'The Plantagenet kings of England, Angevin by origin', '英格兰金雀花诸王，安茹出身', cert='certain')
A(AQU, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语', cert='certain')
A(AQU, LANG, OCC, OFF, 1100, N_, F, 'Occitan (Poitevin and Gascon) in charters from the 12th century and in the Bordeaux administration', '12世纪起特许状及波尔多行政用奥克语（普瓦图方言与加斯科涅方言）')
A(AQU, CAP, 'place.poitiers', 'seat', N_, 1204, T, 'Poitiers, palace of the counts of Poitou', '普瓦捷，普瓦图伯爵之宫殿', cert='certain')
A(AQU, CAP, 'place.bordeaux', 'seat', 1204, N_, F, 'Bordeaux, seat of the seneschal of Gascony', '波尔多，加斯科涅总管之驻地', cert='certain')
BG = ((845, 913), (936, 1532))      # Brittany's spans: no attribute row across the gap (V10)
for i, (a_, b_) in enumerate(BG):
    pr = T if i == 1 else F
    A(BRI, GT, FEUD, '', a_, b_, pr, 'Kings, then dukes over the Breton counts; from the 14th century a ducal chancery, council, Parlement and Estates', '国王继以公爵统治布列塔尼诸伯爵；14世纪起有公爵文书院、御前会议、高等法院与三级会议', cert='certain')
    A(BRI, REL, CATH, OFF, a_, b_, pr, 'Catholic; the nine Breton dioceses, Dol\'s claim to metropolitan rank (848–1199)', '天主教；布列塔尼九教区，多勒之都主教地位主张（848—1199年）', cert='certain')
A(BRI, ETH, 'eth.breton', 'ruling', 845, 913, F, 'Breton houses of Vannes and Cornouaille', '瓦讷与科努瓦耶之布列塔尼家族', cert='certain')
A(BRI, ETH, 'eth.breton', 'ruling', 936, 1213, T, 'Breton houses of Nantes, Rennes and Cornouaille', '南特、雷恩与科努瓦耶之布列塔尼家族', cert='certain')
A(BRI, ETH, 'eth.french', 'ruling', 1213, N_, F, 'The Capetian house of Dreux and its Montfort line', '卡佩系德勒家族及其蒙福尔支系', cert='certain')
A(BRI, LANG, LAT, OFF, 845, 913, F, 'Latin', '拉丁语', cert='certain')
A(BRI, LANG, LAT, OFF, 936, 1250, T, 'Latin', '拉丁语', cert='certain')
A(BRI, LANG, FRE, OFF, 1250, N_, F, 'French in ducal acts from the mid-13th century; Breton spoken in the west', '13世纪中叶起公爵文书用法语；西部操布列塔尼语')
A(BRI, CAP, 'place.vannes', 'seat', N_, 913, F, 'Vannes, seat of Nominoe and Erispoe', '瓦讷，诺米诺埃与埃里斯波之驻地')
A(BRI, CAP, 'place.nantes', 'seat', 936, N_, T, 'Nantes, the dukes\' chief seat (castle of the dukes); Rennes for coronations, Vannes a residence', '南特，公爵之主要驻地（公爵城堡）；雷恩为加冕地，瓦讷为行宫')
FIEF(ANJ, 'Comital rule through castellans holding the counts\' fortresses; a seneschal from the 12th century', '伯爵经由驻守伯爵城堡之城堡主统治；12世纪起设总管',
     'Catholic; Angers, Saint-Aubin and Fontevraud', '天主教；昂热、圣奥班与丰特夫罗')
A(ANJ, ETH, 'eth.french', 'ruling', N_, N_, T, 'The house of Ingelger and its Gâtinais–Plantagenet line', '英格尔格尔家族及其加蒂内—金雀花支系', cert='certain')
A(ANJ, LANG, LAT, OFF, N_, N_, T, 'Latin', '拉丁语', cert='certain')
A(ANJ, CAP, 'place.angers', 'seat', N_, N_, T, 'Angers; Loches, Chinon and Le Mans were comital residences', '昂热；洛什、希农与勒芒为伯爵行宫', cert='certain')

# ------------------------------------------------------------------ 6. measures (§7b): one row per graded phase (Cliopatria v0.21, cloned 2026-11-20)
ALL = [FRA, NOR, AQU, BRI, ANJ]
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row (8,000 thousand km², 28 million) replaced by per-phase rows (§7b)', source=W)
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
GAP = lambda name, yrs, a: (f'Area: Cliopatria "{name}" {yrs}, {a:g} thousand km².', f'面积：Cliopatria“{name}”{yrs}年，{a:g}千平方公里。')
def M(a, ay, am, asrc, acert, aen, azh, p, py, pen, pzh, pcert='disputed', psrc=W):
    return (a, ay, am, asrc, acert, p, py, 'estimate', psrc, pcert,
            aen + f' Population: about {p:g} million in {py} ({pen}); rough estimate.', azh + f'人口：{py}年约{p:g}百万（{pzh}）；粗略估计。')
CF = '(Kingdom of France)'
FRN = ('the kingdom without the great fiefs', '不含大封国之王国')
MEAS = {
    FRA: [M(669, 870, 'derived', CLIO, 'disputed', 'Area: Cliopatria "West Franks" 870–874 (709.1 thousand km², after Meerssen) less Flanders and Toulouse, not drawn apart before 990 (about 40); Brittany is drawn apart.',
            '面积：Cliopatria“West Franks”870—874年（709.1千平方公里，墨尔森条约后）减去990年前未单独绘出之佛兰德与图卢兹（约40）；布列塔尼另绘。', 5, 870, 'West Francia without Brittany', '不含布列塔尼之西法兰克'),
          M(459, 922, 'derived', CLIO, 'disputed', 'Area: Cliopatria "West Franks" 922–925 (498.7) less Flanders and Toulouse (about 40); Normandy is drawn apart.',
            '面积：Cliopatria“West Franks”922—925年（498.7）减去佛兰德与图卢兹（约40）；诺曼底另绘。', 4, 920, 'West Francia without the Norman, Breton, Flemish and Toulousain lands', '不含诺曼、布列塔尼、佛兰德与图卢兹诸地之西法兰克'),
          M(162, 1018, 'derived', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1018–1027 (418.8) less Normandy (37.9), Aquitaine (105.6), Brittany (37.2), Anjou (9.8), Toulouse (21.4), Flanders (17.6) and Champagne (27.5); the duchy of Burgundy before 1032 and the minor counties count to the kingdom.',
            f'面积：Cliopatria“{CF}”合成实体1018—1027年（418.8）减去诺曼底（37.9）、阿基坦（105.6）、布列塔尼（37.2）、安茹（9.8）、图卢兹（21.4）、佛兰德（17.6）与香槟（27.5）；1032年前之勃艮第公国与小伯国计入王国。', 2, 1018, *FRN),
          M(61.6, 1111, 'derived', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1111–1138 (381.0, Normandy drawn with England) less Aquitaine (141.6), Brittany (37.2), Anjou (26.7), Toulouse (52.9), Flanders (17.6), Champagne (25.2) and Provence (18.2): the royal demesne with Blois, Vermandois and Nevers.',
            f'面积：Cliopatria“{CF}”合成实体1111—1138年（381.0，诺曼底与英格兰合绘）减去阿基坦（141.6）、布列塔尼（37.2）、安茹（26.7）、图卢兹（52.9）、佛兰德（17.6）、香槟（25.2）与普罗旺斯（18.2）：王领连同布卢瓦、韦尔芒杜瓦与讷韦尔。', 1, 1111, 'the demesne and the minor counties', '王领与小伯国'),
          M(293.6, 1216, 'derived', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1216–1219 (419.6) less Aquitaine (9.6), Poitou (23.6), Brittany (37.3), Flanders (9.3), Champagne (25.2) and Provence (21.0); Normandy, Anjou and Montfort\'s Toulouse count to the kingdom.',
            f'面积：Cliopatria“{CF}”合成实体1216—1219年（419.6）减去阿基坦（9.6）、普瓦图（23.6）、布列塔尼（37.3）、佛兰德（9.3）、香槟（25.2）与普罗旺斯（21.0）；诺曼底、安茹与蒙福尔之图卢兹计入王国。', 6, 1216, *FRN),
          M(373.4, 1314, 'derived', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1314–1325 (461.8) less Guyenne (9.8), Brittany (37.4), Flanders (11.5), Provence (20.8) and the Dauphiné (9.0).',
            f'面积：Cliopatria“{CF}”合成实体1314—1325年（461.8）减去吉耶讷（9.8）、布列塔尼（37.4）、佛兰德（11.5）、普罗旺斯（20.8）与多菲内（9.0）。', 14, 1328, 'from the hearth census of 1328 (État des paroisses et des feux) less the great fiefs', '据1328年户口册（《教区与户数状》）减去大封国'),
          M(398.2, 1453, 'derived', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1453–1458 (532.9) less Brittany (37.4) and the Burgundian lands (97.3; the Burgundian State, B8).',
            f'面积：Cliopatria“{CF}”合成实体1453—1458年（532.9）减去布列塔尼（37.4）与勃艮第诸领（97.3；勃艮第国家，B8）。', 9, 1450, 'after the Black Death and the war', '黑死病与战争之后'),
          M(465, 1556, 'derived', CLIO, 'disputed', f'Area: Cliopatria\'s "{CF}" composite of 1556–1563 (514.6) less occupied Savoy and Piedmont (1536–1559, about 50).',
            f'面积：Cliopatria“{CF}”合成实体1556—1563年（514.6）减去被占之萨伏依与皮埃蒙特（1536—1559年，约50）。', 17, 1560, 'France before the Wars of Religion', '宗教战争前之法国'),
          M(483.8, 1620, 'gis', CLIO, 'probable', *GAP(CF, '1612–1621', 483.8), 18.5, 1620, 'France with Béarn and Navarre', '法国连同贝阿恩与纳瓦拉'),
          M(683, 1715, 'gis', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1713–1717, 683.0 thousand km², with New France (147.1) and French India (17.8).',
            f'面积：Cliopatria“{CF}”合成实体1713—1717年，683.0千平方公里，含新法兰西（147.1）与法属印度（17.8）。', 21.5, 1715, 'France at Louis XIV\'s death', '路易十四卒时之法国'),
          M(783.3, 1755, 'gis', CLIO, 'probable', f'Area: Cliopatria\'s "{CF}" composite of 1752–1756, 783.3 thousand km², with New France (244.4) and French India.',
            f'面积：Cliopatria“{CF}”合成实体1752—1756年，783.3千平方公里，含新法兰西（244.4）与法属印度。', 28.7, 1789, 'about 28 million in France and 0.7 million in the colonies', '法国约2800万，殖民地约70万', 'probable')],
    NOR: [M(35.4, 936, 'gis', CLIO, 'probable', *GAP('Duchy of Normandy', '936–989', 35.4), 0.35, 940, 'Normandy after the grants of 924 and 933', '924年与933年授地后之诺曼底'),
          M(37.9, 1000, 'gis', CLIO, 'probable', *GAP('Duchy of Normandy', '990–1065', 37.9), 0.6, 1030, 'Normandy', '诺曼底'),
          M(39.3, 1066, 'gis', CLIO, 'probable', *GAP('Duchy of Normandy', '1066–1071', 39.3), 0.8, 1080, 'Normandy; England is a separate realm in personal union', '诺曼底；英格兰为君合国中另一王国'),
          M(38, 1100, 'estimate', W, 'probable', *('Area: about 38 thousand km² (Normandy within its 11th-century bounds; Cliopatria draws it with England after 1071); estimate.', '面积：约38千平方公里（11世纪界内之诺曼底；Cliopatria 1071年后与英格兰合绘）；估计。'), 0.9, 1130, 'Normandy', '诺曼底'),
          M(38, 1180, 'estimate', W, 'probable', *('Area: about 38 thousand km² (Normandy; drawn inside the Angevin Empire by Cliopatria); estimate.', '面积：约38千平方公里（诺曼底；Cliopatria绘入安茹帝国）；估计。'), 1.2, 1200, 'Normandy', '诺曼底')],
    AQU: [M(106.3, 990, 'gis', CLIO, 'probable', *GAP('Duchy of Aquitaine', '990–1002', 106.3), 0.9, 1000, 'Poitou, Limousin and Saintonge', '普瓦图、利穆赞与圣通日'),
          M(141.6, 1066, 'gis', CLIO, 'probable', *GAP('Duchy of Aquitaine', '1066–1138', 141.6), 1.6, 1100, 'Aquitaine with Gascony', '阿基坦连同加斯科涅'),
          M(141.6, 1150, 'estimate', CLIO, 'probable', *('Area: about 141.6 thousand km², the extent drawn by Cliopatria for 1066–1138 (no layer 1139–1205); estimate.', '面积：约141.6千平方公里，即Cliopatria 1066—1138年所绘范围（1139—1205年无图层）；估计。'), 2, 1180, 'Aquitaine with Gascony', '阿基坦连同加斯科涅'),
          M(33.2, 1206, 'derived', CLIO, 'probable', *('Area: Cliopatria "Duchy of Aquitaine" 1206–1304 (9.6) with "County of Poitou" 1206–1240 (23.6): 33.2 thousand km².', '面积：Cliopatria“Duchy of Aquitaine”1206—1304年（9.6）连同“County of Poitou”1206—1240年（23.6）：33.2千平方公里。'), 0.7, 1210, 'Poitou, Saintonge and Gascony', '普瓦图、圣通日与加斯科涅'),
          M(25, 1300, 'estimate', W, 'disputed', *('Area: about 25 thousand km² (Gascony and the Bordelais with the Agenais, 1279–1324; Cliopatria draws 9.8 for 1305–1332); estimate.', '面积：约25千平方公里（加斯科涅与波尔多地区连同阿让地区，1279—1324年；Cliopatria 1305—1332年绘9.8）；估计。'), 0.52, 1300, 'Gascony and the Bordelais', '加斯科涅与波尔多地区'),
          M(110, 1362, 'estimate', W, 'disputed', *('Area: about 110 thousand km² (the Principality of Aquitaine of the Treaty of Brétigny, 1360–1369: Poitou, Saintonge, Angoumois, Limousin, Périgord, Quercy, Rouergue, Agenais, Bigorre and Gascony); Cliopatria draws England\'s composite with it; estimate.',
             '面积：约110千平方公里（布雷蒂尼和约之阿基坦公国，1360—1369年：普瓦图、圣通日、昂古穆瓦、利穆赞、佩里戈尔、凯尔西、鲁埃格、阿让、比戈尔与加斯科涅）；Cliopatria将其与英格兰合绘；估计。'), 1.6, 1362, 'the Principality of Aquitaine', '阿基坦公国')],
    BRI: [M(47.4, 870, 'gis', CLIO, 'probable', *GAP('Kingdom of Brittany', '870–879', 47.4), 0.35, 870, 'Brittany with the Cotentin and Avranchin', '布列塔尼连同科唐坦与阿夫朗舍'),
          M(37.2, 990, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '990–1146', 37.2), 0.45, 1000, 'Brittany', '布列塔尼'),
          M(37.4, 1147, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1147–1151', 37.4), 0.6, 1150, 'Brittany', '布列塔尼'),
          M(37.3, 1169, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1169–1187', 37.3), 0.75, 1200, 'Brittany', '布列塔尼'),
          M(37.4, 1300, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1294–1332', 37.4), 1, 1330, 'Brittany before the Black Death', '黑死病前之布列塔尼'),
          M(37.4, 1341, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1333–1343', 37.4), 0.85, 1350, 'after the Black Death and in the war', '黑死病之后与战争中'),
          M(37.4, 1402, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1402–1421', 37.4), 1.1, 1480, 'Brittany', '布列塔尼'),
          M(37.4, 1488, 'gis', CLIO, 'probable', *GAP('Duchy of Brittany', '1487–1491', 37.4), 1.25, 1500, 'Brittany', '布列塔尼')],
    ANJ: [M(10, 980, 'estimate', CLIO, 'probable', *('Area: about 10 thousand km² (the county of Angers; Cliopatria draws 9.8 from 990); estimate.', '面积：约10千平方公里（昂热伯国；Cliopatria自990年绘9.8）；估计。'), 0.15, 980, 'Anjou', '安茹'),
          M(26.7, 1056, 'gis', CLIO, 'probable', *('Area: Cliopatria "County of Anjou" 1056–1065, 26.7 thousand km² (with Touraine and occupied Maine).', '面积：Cliopatria“County of Anjou”1056—1065年，26.7千平方公里（连同图赖讷与被占之曼恩）。'), 0.4, 1050, 'Anjou, Touraine and Maine', '安茹、图赖讷与曼恩'),
          M(26.7, 1111, 'gis', CLIO, 'probable', *('Area: Cliopatria "County of Anjou" 1111–1125, 26.7 thousand km² (with Touraine and Maine, gained by marriage in 1110).', '面积：Cliopatria“County of Anjou”1111—1125年，26.7千平方公里（连同图赖讷与1110年以婚姻所得之曼恩）。'), 0.45, 1110, 'Anjou, Touraine and Maine', '安茹、图赖讷与曼恩'),
          M(26.7, 1140, 'gis', CLIO, 'probable', *('Area: Cliopatria "Angevins" 1139–1146, 26.7 thousand km² (Normandy, Aquitaine and England are separate polities).', '面积：Cliopatria“Angevins”1139—1146年，26.7千平方公里（诺曼底、阿基坦与英格兰为另外之政权）。'), 0.5, 1200, 'Anjou, Touraine and Maine', '安茹、图赖讷与曼恩')]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for y in (v[3], v[8]) for x in y.split(';') if x)))
for pid in ALL:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[6]) <= e and s <= int(v[1]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 7. personal unions (§3.2 v1.15, v1.23; S243 left them for B7)
U_AN = d.add_union('Anglo-Norman realm', '盎格鲁-诺曼王国',
                   [(ENG, 1066, 1087), (NOR, 1066, 1087), (ENG, 1106, 1144), (NOR, 1106, 1144)], source=W,
                   note_en='William the Conqueror held Normandy and England (1066–1087); after the division between his sons, Henry I took Normandy at Tinchebray (1106) and Stephen held both until Geoffrey of Anjou\'s conquest of Normandy (1144).',
                   note_zh='征服者威廉兼领诺曼底与英格兰（1066—1087年）；其诸子分领之后，亨利一世于坦什布赖取诺曼底（1106年），斯蒂芬兼领二地，至安茹之若弗鲁瓦征服诺曼底（1144年）。')
U_AG = d.add_union('Angevin realms (Angevin Empire)', '安茹诸领（安茹帝国）',
                   [(ANJ, 1144, 1204), (NOR, 1144, 1204), (AQU, 1152, 1172), (AQU, 1189, 1204), (ENG, 1154, 1204)], source=W,
                   note_en='Geoffrey Plantagenet held Anjou and Normandy (1144); his son Henry added Aquitaine by marriage (1152) and England (1154); Aquitaine was Richard\'s apart from his father from 1172 to 1189; Philip II took Normandy and Anjou (1204).',
                   note_zh='若弗鲁瓦·金雀花兼领安茹与诺曼底（1144年）；其子亨利以婚姻增阿基坦（1152年）并得英格兰（1154年）；1172—1189年阿基坦归理查而与其父分立；腓力二世取诺曼底与安茹（1204年）。')
U_EA = d.add_union('England and Aquitaine (Guyenne)', '英格兰与阿基坦（吉耶讷）',
                   [(ENG, 1204, 1325), (AQU, 1204, 1325), (ENG, 1327, 1362), (AQU, 1327, 1362), (ENG, 1372, 1390), (AQU, 1372, 1390),
                    (ENG, 1399, 1400), (AQU, 1399, 1400), (ENG, 1413, 1453), (AQU, 1413, 1453)], source=W,
                   note_en='The kings of England held the duchy after the loss of Normandy and Anjou (1204) until Castillon (1453), except when it was granted apart: to Edward III before his accession (1325–1327), to the Black Prince (1362–1372), to John of Gaunt (1390–1399) and to Henry of Monmouth before his accession (1400–1413).',
                   note_zh='失诺曼底与安茹（1204年）后英格兰国王领有公国，至卡斯蒂永之役（1453年），唯分授他人之时除外：爱德华三世即位前（1325—1327年）、黑太子（1362—1372年）、冈特的约翰（1390—1399年）与蒙茅斯的亨利即位前（1400—1413年）。')
U_FA = d.add_union('France and Aquitaine (Louis VII)', '法兰西与阿基坦（路易七世）', [(FRA, 1137, 1152), (AQU, 1137, 1152)], source=W,
                   note_en='Louis VII held Aquitaine by his marriage to Eleanor from William X\'s death (1137) until the annulment (March 1152).',
                   note_zh='路易七世自威廉十世卒（1137年）起以娶埃莉诺领有阿基坦，至婚姻宣告无效（1152年3月）。')
U_FB = d.add_union('France and Brittany (Anne of Brittany)', '法兰西与布列塔尼（布列塔尼的安妮）',
                   [(FRA, 1491, 1498), (BRI, 1491, 1498), (FRA, 1499, 1514), (BRI, 1499, 1514)], source=W + ';' + B_BRIT,
                   note_en='Charles VIII (1491–1498) and Louis XII (1499–1514) were dukes of Brittany by their marriages to Duchess Anne; after her death Francis I governed the duchy as husband of Duchess Claude and father of Duke Francis III until the Edict of Union (1532).',
                   note_zh='查理八世（1491—1498年）与路易十二（1499—1514年）以娶女公爵安妮为布列塔尼公爵；安妮卒后，弗朗索瓦一世以女公爵克洛德之夫与弗朗索瓦三世公爵之父治理公国，至合并敕令（1532年）。')

# ------------------------------------------------------------------ 8. relations
for pid, y, en, zh in [(NOR, 1204, 'Conquered by Philip II; the Channel Islands stayed with England', '为腓力二世所征服；海峡群岛仍归英格兰'),
                       (ANJ, 1204, 'Conquered by Philip II', '为腓力二世所征服'),
                       (AQU, 1453, 'Conquered after Castillon', '卡斯蒂永之役后被征服'),
                       (BRI, 1532, 'Edict of Union', '合并敕令')]:
    d.add_relation(pid, FRA, 'merged_into', start=y, certainty='certain', source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 9. events (§4a): starts, ends and phase boundaries; existing events linked, not duplicated
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'certain')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
PH_ = 'phase'
d.link_event('E04105', FRA, 'party', 'start', source=W)          # Treaty of Verdun (843)
d.link_event('E00001', NOR, 'party', '', source=W)               # Battle of Hastings (1066)
d.link_event('E04433', NOR, 'party', '', source=W)               # The Anarchy (1138–1153)
d.link_event('E04435', NOR, 'affected', 'end', source=W)         # Loss of Normandy (1204)
d.link_event('E04435', ANJ, 'affected', 'end', source=W)
d.link_event('E04435', FRA, 'party', '', source=W)
d.link_event('E00003', AQU, 'party', PH_, source=W)              # Hundred Years' War (1337–1453)
d.link_event('E00003', BRI, 'party', '', source=W)
d.link_event('E04047', FRA, 'party', '', source=W)               # Thirty Years' War
d.link_event('E04049', FRA, 'party', '', source=W)               # Peace of Westphalia
d.link_event('E04221', FRA, 'party', '', source=W)               # Seven Years' War
EVS = [
    ('Battle of Ballon', '巴隆之役', 'evt.battle', 845, 845, [(BRI, 'party', 'start'), (FRA, 'party', '')],
     'Nominoe defeated Charles the Bald at Ballon near Bains-sur-Oust (22 November 845); Charles recognised Breton independence the next year.',
     '诺米诺埃于乌斯特河畔班附近之巴隆败秃头查理（845年11月22日）；查理次年承认布列塔尼独立。', {'source': W + ';' + EB_NOM, 'start_month': '11', 'start_day': '22'}),
    ('Election of Odo', '厄德当选', 'evt.election', 888, 888, [(FRA, 'party', PH_)],
     'After the deposition and death of Charles the Fat the West Frankish magnates elected Odo, count of Paris and defender of the city against the Norse (885–886), the first non-Carolingian king.',
     '胖子查理被废并卒后，西法兰克权贵选立巴黎伯爵、抗北欧人守城（885—886年）之厄德，为首位非加洛林国王。'),
    ('Treaty of Saint-Clair-sur-Epte', '圣克莱尔-埃普特条约', 'evt.treaty', 911, 911, [(NOR, 'party', 'start'), (FRA, 'party', '')],
     'Charles the Simple granted Rollo and his Norsemen the land between the Epte and the sea around Rouen for his homage and baptism.',
     '天真汉查理以埃普特河至海之鲁昂周围土地授予罗洛及其北欧人，换取其效忠与受洗。', {'source': W + ';' + B_SCE + ';' + UC_NOR}),
    ('Norse conquest of Brittany', '北欧人征服布列塔尼', 'evt.invasion', 913, 913, [(BRI, 'affected', 'end')],
     'The Norse killed Gourmaëlon, count of Cornouaille (913/914), and occupied Brittany; the abbeys and much of the Breton nobility fled to Francia and England.',
     '北欧人杀科努瓦耶伯爵古美隆（913/914年）并占据布列塔尼；诸修道院与大部分布列塔尼贵族逃往法兰克与英格兰。', {'end_precision': 'circa'}),
    ('Return of Alan Barbetorte', '大胡子阿兰返回', 'evt.restoration', 936, 936, [(BRI, 'party', 'start')],
     'Alan, grandson of Alan I, landed at Dol from Æthelstan\'s England (936), took Nantes (937) and destroyed the Norse at Trans-la-Forêt (1 August 939).',
     '阿兰一世之孙阿兰自埃塞尔斯坦之英格兰于多勒登陆（936年），取南特（937年），于特朗森林歼灭北欧人（939年8月1日）。'),
    ('Election of Hugh Capet', '于格·卡佩当选', 'evt.election', 987, 987, [(FRA, 'party', PH_)],
     'On the death of Louis V the magnates assembled at Senlis elected Hugh Capet, duke of the Franks; he was crowned at Noyon (3 July 987).',
     '路易五世卒后，聚于桑利斯之权贵选立法兰克公爵于格·卡佩；其于努瓦永加冕（987年7月3日）。', {'start_month': '7', 'start_day': '3'}),
    ('Battle of Conquereuil', '孔克勒伊之役', 'evt.battle', 992, 992, [(ANJ, 'party', ''), (BRI, 'party', '')],
     'Fulk Nerra of Anjou defeated and killed Conan I of Rennes (27 June 992) and restored his suzerainty over Nantes.',
     '安茹之黑富尔克败杀雷恩之孔南一世（992年6月27日），恢复其对南特之宗主权。', {'source': W + ';' + B_FULK, 'start_month': '6', 'start_day': '27'}),
    ('Battle of Nouy', '努伊之役', 'evt.battle', 1044, 1044, [(ANJ, 'party', '')],
     'Geoffrey Martel defeated and captured Theobald III of Blois (21 August 1044), who ceded Touraine to Anjou.',
     '铁锤若弗鲁瓦败俘布卢瓦之蒂博三世（1044年8月21日），后者将图赖讷割予安茹。', {'start_month': '8', 'start_day': '21'}),
    ('Geoffrey of Anjou\'s conquest of Normandy', '安茹之若弗鲁瓦征服诺曼底', 'evt.invasion', 1141, 1144, [(NOR, 'affected', PH_), (ANJ, 'party', '')],
     'During the Anarchy Geoffrey Plantagenet, husband of the Empress Matilda, took the Norman towns from 1141 and entered Rouen (January 1144); Louis VII invested him as duke.',
     '无政府时期，玛蒂尔达皇后之夫若弗鲁瓦·金雀花自1141年起攻取诺曼诸城，并入鲁昂（1144年1月）；路易七世授予其公爵之位。'),
    ('Marriage of Eleanor of Aquitaine and Louis VII', '阿基坦的埃莉诺与路易七世之婚姻', 'evt.succession', 1137, 1137, [(AQU, 'party', PH_), (FRA, 'party', '')],
     'Eleanor, heiress of William X, married Louis, son of Louis VI, at Bordeaux (25 July 1137); he became king a week later and duke of Aquitaine by the marriage.',
     '威廉十世之女继承人埃莉诺于波尔多嫁路易六世之子路易（1137年7月25日）；一周后其即位为王，并以婚姻为阿基坦公爵。', {'start_month': '7', 'start_day': '25'}),
    ('Marriage of Eleanor of Aquitaine and Henry of Anjou', '阿基坦的埃莉诺与安茹之亨利之婚姻', 'evt.succession', 1152, 1152, [(AQU, 'party', ''), (ANJ, 'party', ''), (NOR, 'party', '')],
     'Eight weeks after the annulment of her marriage to Louis VII, Eleanor married Henry, duke of Normandy and count of Anjou, at Poitiers (18 May 1152).',
     '与路易七世之婚姻宣告无效八周后，埃莉诺于普瓦捷嫁诺曼底公爵兼安茹伯爵亨利（1152年5月18日）。', {'start_month': '5', 'start_day': '18'}),
    ('Battle of Bouvines', '布汶之役', 'evt.battle', 1214, 1214, [(FRA, 'party', '')],
     'Philip II defeated Otto IV, Ferrand of Flanders and Renaud of Boulogne, allies of King John (27 July 1214), securing his conquests of 1204–1205.',
     '腓力二世击败约翰王之盟友奥托四世、佛兰德之费朗与布洛涅之勒诺（1214年7月27日），确保其1204—1205年之征服。', {'start_month': '7', 'start_day': '27'}),
    ('Treaty of Paris (1259)', '巴黎条约（1259年）', 'evt.treaty', 1259, 1259, [(AQU, 'party', PH_), (FRA, 'party', ''), (ENG, 'party', '')],
     'Henry III renounced Normandy, Anjou, Maine, Touraine and Poitou and did homage to Louis IX for Guyenne and Gascony as a peer of France (4 December 1259).',
     '亨利三世放弃诺曼底、安茹、曼恩、图赖讷与普瓦图，以法国贵族身份就吉耶讷与加斯科涅向路易九世效忠（1259年12月4日）。', {'start_month': '12', 'start_day': '4'}),
    ('War of the Breton Succession', '布列塔尼继承战争', 'evt.civil_war', 1341, 1364, [(BRI, 'party', PH_), (FRA, 'party', ''), (ENG, 'party', '')],
     'Charles of Blois and Joan of Penthièvre, backed by France, fought John of Montfort and his son, backed by England, for the duchy; Charles fell at Auray (29 September 1364) and the Treaty of Guérande (1365) recognised John IV.',
     '法国支持之布卢瓦的夏尔与庞蒂耶夫勒的让娜与英格兰支持之蒙福尔的约翰父子争夺公国；夏尔战殁于欧赖（1364年9月29日），盖朗德条约（1365年）承认约翰四世。'),
    ('Treaty of Brétigny', '布雷蒂尼和约', 'evt.treaty', 1360, 1360, [(AQU, 'party', ''), (FRA, 'party', ''), (ENG, 'party', '')],
     'Edward III renounced the French crown for an enlarged Aquitaine held in full sovereignty, Calais and Ponthieu; John II was ransomed (8 May 1360, ratified at Calais 24 October).',
     '爱德华三世放弃法国王位，换取以完全主权领有之扩大阿基坦、加来与蓬蒂厄；约翰二世被赎回（1360年5月8日，10月24日于加来批准）。', {'start_month': '5', 'start_day': '8'}),
    ('Treaty of Troyes', '特鲁瓦条约', 'evt.treaty', 1420, 1420, [(FRA, 'party', ''), (ENG, 'party', '')],
     'Charles VI disinherited the dauphin Charles and recognised Henry V of England as regent and heir of France (21 May 1420).',
     '查理六世剥夺王太子查理之继承权，承认英格兰亨利五世为法国摄政与继承人（1420年5月21日）。', {'start_month': '5', 'start_day': '21'}),
    ('Battle of Castillon', '卡斯蒂永之役', 'evt.battle', 1453, 1453, [(AQU, 'affected', 'end'), (FRA, 'party', PH_), (ENG, 'party', '')],
     'The French artillery of the Bureau brothers destroyed John Talbot\'s army (17 July 1453); Bordeaux surrendered on 19 October, ending the Hundred Years\' War and English Guyenne.',
     '比罗兄弟之法军炮兵歼灭约翰·塔尔博特之军（1453年7月17日）；波尔多于10月19日投降，百年战争与英属吉耶讷随之告终。', {'start_month': '7', 'start_day': '17'}),
    ('Battle of Saint-Aubin-du-Cormier', '圣欧班迪科尔米耶之役', 'evt.battle', 1488, 1488, [(BRI, 'party', PH_), (FRA, 'party', '')],
     'The royal army defeated Francis II of Brittany and his allies in the Mad War (28 July 1488); by the Treaty of Sablé the duke agreed not to marry his daughters without the king\'s consent.',
     '王军于狂人战争中败布列塔尼之弗朗索瓦二世及其盟军（1488年7月28日）；依萨布莱条约公爵承诺未经国王同意不嫁其女。', {'start_month': '7', 'start_day': '28'}),
    ('Edict of Union of Brittany and France', '布列塔尼与法国合并敕令', 'evt.unification', 1532, 1532, [(BRI, 'affected', 'end'), (FRA, 'party', '')],
     'At the request of the Estates of Brittany at Vannes, Francis I united the duchy to the crown by the Edict of Plessis-Macé (13 August 1532), guaranteeing its privileges.',
     '应瓦讷之布列塔尼三级会议之请，弗朗索瓦一世以普莱西-马塞敕令（1532年8月13日）将公国并入王室，并保障其特权。', {'source': W + ';' + B_BRIT + ';' + EB_BRIT, 'start_month': '8', 'start_day': '13'}),
    ('French Wars of Religion', '法国宗教战争', 'evt.civil_war', 1562, 1598, [(FRA, 'party', PH_)],
     'Eight wars between Catholics and Huguenots, from the Massacre of Vassy (1 March 1562) through the St Bartholomew\'s Day Massacre (1572) and the war of the Catholic League, to the Edict of Nantes (1598).',
     '天主教徒与胡格诺派间之八次战争，自瓦西屠杀（1562年3月1日）经圣巴托洛缪大屠杀（1572年）与天主教联盟之战，至南特敕令（1598年）。', {'start_month': '3', 'start_day': '1'}),
    ('Edict of Nantes', '南特敕令', 'evt.religious', 1598, 1598, [(FRA, 'party', '')],
     'Henry IV granted the Huguenots freedom of worship in named places, civil equality and fortified towns (13 April 1598).',
     '亨利四世准许胡格诺派于指定地点自由礼拜、享有公民平等与设防城镇（1598年4月13日）。', {'start_month': '4', 'start_day': '13'}),
    ('Revocation of the Edict of Nantes', '撤销南特敕令', 'evt.religious', 1685, 1685, [(FRA, 'party', '')],
     'Louis XIV\'s Edict of Fontainebleau (22 October 1685) outlawed Protestant worship; some 200,000 Huguenots emigrated.',
     '路易十四之枫丹白露敕令（1685年10月22日）禁止新教礼拜；约20万胡格诺派移居国外。', {'start_month': '10', 'start_day': '22'}),
    ('Storming of the Bastille', '攻占巴士底狱', 'evt.revolt', 1789, 1789, [(FRA, 'party', '')],
     'Parisian crowds took the royal fortress of the Bastille (14 July 1789) after the Estates General had declared itself the National Assembly.',
     '三级会议宣布自身为国民议会之后，巴黎群众攻占王家要塞巴士底狱（1789年7月14日）。', {'start_month': '7', 'start_day': '14'}),
    ('Abolition of the French monarchy', '法国君主制之废除', 'evt.revolution', 1792, 1792, [(FRA, 'affected', 'end'), (REP1, 'party', 'start')],
     'After the insurrection of 10 August 1792 suspended Louis XVI, the National Convention at its first sitting abolished the monarchy (21 September 1792).',
     '1792年8月10日起义停止路易十六职权之后，国民公会于首次会议废除君主制（1792年9月21日）。', {'source': W + ';' + B_CONV, 'start_month': '9', 'start_day': '21'})]
EV_IDS = []
for x in EVS:
    en, zh, typ, s, e, links, nen, nzh, *kw = x
    kw = dict(kw[0]) if kw else {}
    src = kw.pop('source', W)
    EV_IDS.append(ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw))

# ------------------------------------------------------------------ 10. flags (§7c, strict): France's royal banner; none for the fiefs (notes in s246_flag_check.py)
d.add_flag(FRA, start=1180, end=1376, commons_file='Flag of France (XII-XIII).svg', evidence='depicted', source=W, certainty='disputed',
           name_en='Royal banner of France (France Ancient)', name_zh='法兰西王旗（古法兰西纹）',
           note_en='The banner of the royal arms, azure semé of gold fleurs-de-lis, shown on seals and in manuscripts from the reign of Philip II (the Oriflamme of Saint-Denis was the war banner); start disputed.',
           note_zh='王室纹章旗，蓝底满布金色百合花，自腓力二世朝见于印章与手稿（圣但尼之金焰旗为战旗）；起始年代存疑。')
d.add_flag(FRA, start=1376, end=1792, commons_file='Royal Standard of the King of France.svg', evidence='attested', source=W, certainty='probable',
           name_en='Royal banner of France (France Modern)', name_zh='法兰西王旗（今法兰西纹）',
           note_en='Charles V reduced the fleurs-de-lis to three about 1376; the blue banner with three gold lilies remained the king\'s banner (drawing of the enwiki infobox, 1643 design). The plain white ensign of the navy (from 1689) is a maritime flag and not recorded.',
           note_zh='约1376年查理五世将百合花减为三朵；蓝底三金百合之旗此后为国王之旗（采英文维基信息框之1643年图样）。海军之纯白旗（1689年起）为海上旗帜，不予录入。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, cloned 2026-11-20)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(FRA, 'West Franks', 'part', 'Q46370', 'Snapshots 850–989 (176 to 1,188 thousand km²): the kingdom with Flanders and Toulouse and, 882–886, Charles the Fat\'s empire; Brittany and Normandy are drawn apart',
   '快照850—989年（176至1,188千平方公里）：王国连同佛兰德与图卢兹，882—886年含胖子查理之帝国；布列塔尼与诺曼底另绘')
CW(FRA, 'Kingdom of France', 'part', 'Q207162', 'Snapshots 990–1791 (15 to 582 thousand km²): the royal demesne; the minor counties, which count to the kingdom, are drawn as layers of the composite',
   '快照990—1791年（15至582千平方公里）：王领；计入王国之小伯国作为合成实体之图层另绘')
CW(FRA, CF, 'composite', 'Q207162', 'Composite 990–1791 (186 to 802 thousand km²): the demesne, the counties, the great fiefs (Normandy, Aquitaine, Brittany, Anjou, Toulouse, Flanders, Champagne: separate polities, B7), Provence, the Dauphiné, the Burgundian lands and, 1609–1791, New France and French India',
   '合成实体990—1791年（186至802千平方公里）：王领、诸伯国、大封国（诺曼底、阿基坦、布列塔尼、安茹、图卢兹、佛兰德、香槟：另为政权，B7）、普罗旺斯、多菲内、勃艮第诸领，1609—1791年含新法兰西与法属印度')
CW(NOR, 'Duchy of Normandy', 'same', 'Q842091', 'Snapshots 922–1071 (9.0 to 39.3 thousand km²); after 1071 Normandy is drawn inside "Norman England" and the "Angevin Empire"',
   '快照922—1071年（9.0至39.3千平方公里）；1071年后诺曼底绘入“Norman England”与“Angevin Empire”')
CW(AQU, 'Duchy of Aquitaine', 'same', 'Q7703611', 'Snapshots 990–1439 (9.5 to 141.6 thousand km²; no layer 1139–1205 or 1363–1374, when the duchy is drawn with France and England)',
   '快照990—1439年（9.5至141.6千平方公里；1139—1205年与1363—1374年无图层，其时公国与法国、英格兰合绘）')
CW(AQU, 'County of Poitou', 'part', 'Q2991374', 'Snapshots 1206–1249 (23.6 thousand km²): Poitou, the duchy\'s until Louis VIII took it (1224), then Alphonse of Poitiers\' appanage',
   '快照1206—1249年（23.6千平方公里）：普瓦图，1224年路易八世取之前属公国，其后为普瓦捷的阿方斯之采邑')
CW(BRI, 'Kingdom of Brittany', 'part', 'Q771193', 'Snapshots 825–921 (24.2 to 47.4 thousand km²; date_check: Cliopatria starts with Nominoe\'s rule in 825 and continues through the Norse occupation to 921; ours is 845–913)',
   '快照825—921年（24.2至47.4千平方公里；date_check：Cliopatria自诺米诺埃825年统治起计，经北欧人占据期至921年；本库为845—913年）')
CW(BRI, 'Duchy of Brittany', 'same', 'Q71747', 'Snapshots 947–1491 (30.2 to 37.4 thousand km²; date_check: Cliopatria ends with the royal marriage of 1491, ours with the Edict of Union, 1532)',
   '快照947—1491年（30.2至37.4千平方公里；date_check：Cliopatria止于1491年王室婚姻，本库止于1532年合并敕令）')
CW(ANJ, 'County of Anjou', 'part', 'Q2991084', 'Snapshots 990–1125 (9.8 to 26.7 thousand km²); the 1294–1332 rows are the royal appanage (X0968); the screen matched P00609 (wrong)',
   '快照990—1125年（9.8至26.7千平方公里）；1294—1332年各行为王室采邑（X0968）；筛查误配至P00609')
CW(ANJ, 'Angevins', 'same', 'Q81133615', 'Snapshots 1126–1146 (26.7 thousand km²): Anjou, Maine and Touraine under Geoffrey Plantagenet',
   '快照1126—1146年（26.7千平方公里）：若弗鲁瓦·金雀花治下之安茹、曼恩与图赖讷')

# ------------------------------------------------------------------ 12. records (exclusions.csv)
XR = []
def X(**kw):
    XR.append(d.add_exclusion(region_id=WE, source=kw.pop('source', W), **kw))
X(name_en='Duchy of Gascony under its own dukes (Sancho Mitarra\'s house)', name_zh='自有公爵治下之加斯科涅公国（桑乔·米塔拉家族）', start=864, end=1032,
  start_precision='circa', end_precision='exact', outcome='filter', related_polity_id=AQU, source=W + ';' + B_GASC + ';' + EB_GASC + ';' + EC_GASC,
  reason_en=('Tested (S239 C048; D3 a): not a peerage, so it passes only by F3 (other princes as dependants for about 25 years). The dukes of the house of '
             'Sancho Mitarra held Gascony from about 864, with Bordeaux and the Agenais by the later 10th century, but García Sánchez divided the duchy '
             'among his sons (c. 926: Fézensac with Armagnac, Astarac) and the counties of Bigorre and others were likewise appanages of the ducal kin, '
             'members of the house rather than dependent princes; the 10th-century lists rest on hypotheses and spurious charters, and Sancho III of '
             'Navarre was overlord to 1035. After Sancho VI William (d. 1032) a war of succession ended with Guy-Geoffrey of Aquitaine (1052). `filter`.'),
  reason_zh=('经检验（S239 C048；D3 a）：非贵族爵领，仅能以F3入选（以他侯为属约25年）。桑乔·米塔拉家族之公爵自约864年起领加斯科涅，10世纪后期兼有波尔多与阿让地区，然加西亚·桑切斯'
             '将公国分予诸子（约926年：费藏萨克连同阿马尼亚克、阿斯塔拉克），比戈尔等伯国亦为公族之采邑，属家族成员而非附庸诸侯；10世纪之公爵世系依推测与伪造特许状而成，纳瓦拉之桑乔三世'
             '为宗主至1035年。桑乔六世·纪尧姆（1032年卒）后之继承战争以阿基坦之居伊-若弗鲁瓦告终（1052年）。`filter`。'))
X(name_en='Dukes of Aquitaine before 927 (Ramnulf I, Ranulf II, the Auvergne dukes William the Pious, William the Younger and Acfred)', name_zh='927年前之阿基坦公爵（拉姆努尔夫一世、拉努尔夫二世及奥弗涅系之虔诚者威廉、小威廉与阿克弗雷德）',
  start=852, end=927, start_precision='exact', end_precision='exact', outcome='i1', related_polity_id=AQU, source=W,
  reason_en=('Recorded (D1 a): the Carolingian kings appointed dukes of Aquitaine in 852 and from 866 (Ramnulf I, then Bernard Plantevelue\'s line); '
             'Ranulf II of Poitou styled himself king (888–890) and the counts of Auvergne held the title 893–927. The title passed between houses '
             'and counties at the king\'s grant, and no principality held it by its own succession until the counts of Poitou from Ebalus (927), '
             'where the duchy is counted (P02084). `i1`.'),
  reason_zh=('记录（D1 a）：加洛林诸王于852年及866年起任命阿基坦公爵（拉姆努尔夫一世，继以伯纳德·普朗特韦吕一系）；普瓦图之拉努尔夫二世自称国王（888—890年），奥弗涅伯爵893—927年'
             '持此称号。称号依王命于不同家族与伯国间转移，至埃巴卢斯起之普瓦图伯爵（927年）始有以自身继承持之之封国，公国自此计起（P02084）。`i1`。'))
assert XR == ['X1001', 'X1002'], XR

# ------------------------------------------------------------------ 13. phase ratings (rubric v2.1, standards §9)
# Anchors compared: the Republic of Venice (rubric §5 no. 21), Kamakura (no. 5); for consistency the Kingdom of England (S243: the Norman
# and Angevin kings B B B C B/A C; Tudor B B A B A B; 1689–1707 A A A A A C) and the Holy Roman Empire (S231–S238).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of medieval Western Europe.', '中世纪西欧通行之技术。')
SC = g('C', 'Ordinary for its time: manorial farming, recurrent dearth and war.', '同时代一般水平：庄园农业，时有饥荒与战争。')
EM = g('C', 'Manorial agriculture with local markets and little coin.', '庄园农业，地方市场，少有货币。')
GF = g('C', 'Princely rule through counts and castellans with their own courts.', '经由自有法庭之伯爵与城堡主实行诸侯统治。')
RT = {}
RT[FRA] = [
    CC(EM, g('C', 'Lost repeatedly to the Bretons (Ballon 845, Jengland 851); Vikings sacked Paris (845).', '屡败于布列塔尼人（巴隆845年、让格朗851年）；维京人劫巴黎（845年）。'),
       g('B', 'Charles the Bald\'s court: John Scotus Eriugena, Hincmar of Reims, Carolingian minuscule books.', '秃头查理之宫廷：约翰·司各脱·爱留根纳、兰斯之安克马尔、加洛林小写体抄本。'), TC,
       g('C', 'Capitularies (Edict of Pîtres 864); Quierzy (877) made counties hereditary in practice.', '敕令（864年皮特尔敕令）；基耶尔齐法令（877年）使伯爵领实际世袭。'), SC),
    CC(EM, g('C', 'Paris held against the Norse (885–886); Normandy ceded (911).', '守巴黎抗北欧人（885—886年）；割让诺曼底（911年）。'),
       g('B', 'Cluny founded (910) in Burgundy, centre of monastic reform.', '克吕尼修道院于勃艮第创立（910年），为修院改革之中心。'), TC,
       g('D', 'Rival kings elected by the magnates; royal power reduced to a few domains.', '权贵选立对立国王；王权缩至数处领地。'), SC),
    CC(EM, g('C', 'Royal wars confined to the demesne and its neighbours.', '王室战争局限于王领及其邻近。'),
       g('B', 'Fulbert\'s cathedral school at Chartres; Fleury abbey.', '沙特尔之富尔贝尔主教座堂学校；弗勒里修道院。'), TC,
       g('D', 'The king was obeyed in the Île-de-France alone; the great fiefs ruled themselves.', '国王仅于法兰西岛令行；诸大封国自治。'), SC),
    CC(g('C', 'Paris grew as a market; the Lendit fair at Saint-Denis.', '巴黎作为市场兴起；圣但尼之朗迪集市。'),
       g('C', 'Louis VI pacified the demesne; the Second Crusade failed (1148).', '路易六世平定王领；第二次十字军失败（1148年）。'),
       g('A', 'Gothic architecture began at Saint-Denis (1140s); Abelard and the Paris schools.', '哥特式建筑始于圣但尼（1140年代）；阿贝拉尔与巴黎诸学校。'),
       g('B', 'Rib vaults and flying buttresses of the first Gothic choirs.', '早期哥特式唱诗堂之肋拱与飞扶壁。'),
       g('C', 'Suger\'s administration of the demesne; prévôts as royal agents.', '叙热治理王领；以王室管事为代理。'), SC),
    CC(g('B', 'Royal revenue roughly doubled; Paris walled and its Halles built.', '王室收入约增一倍；巴黎筑城墙并建中央市场。'),
       g('A', 'Took Normandy, Anjou and Poitou (1204–1205); victory at Bouvines (1214).', '取诺曼底、安茹与普瓦图（1204—1205年）；布汶之胜（1214年）。'),
       g('A', 'University of Paris chartered (1200, 1215); Chartres and Notre-Dame cathedrals.', '巴黎大学获特许（1200、1215年）；沙特尔与巴黎圣母院大教堂。'),
       g('B', 'High Gothic cathedral building at Chartres and Bourges.', '沙特尔与布尔日之盛期哥特式教堂建筑。'),
       g('A', 'Baillis and a permanent royal archive governed the conquered provinces.', '以巴伊与常设王室档案治理新征服诸省。'), SC),
    CC(g('A', 'Paris the largest city of Latin Europe; the gros tournois (1266) a standard coin.', '巴黎为拉丁欧洲最大城市；大图尔银币（1266年）为通行货币。'),
       g('B', 'Crusades to Egypt (1250) and Tunis (1270) failed; defeat at Courtrai (1302).', '远征埃及（1250年）与突尼斯（1270年）失败；败于科特赖克（1302年）。'),
       g('A', 'The Sorbonne (1257), the Sainte-Chapelle; Rayonnant Gothic spread across Europe.', '索邦学院（1257年），圣礼拜堂；辐射式哥特风格传遍欧洲。'),
       g('B', 'Rayonnant tracery and stained glass; water mills and windmills multiplied.', '辐射式窗花格与彩色玻璃；水磨与风车倍增。'),
       g('A', 'Parlement of Paris, Chambre des comptes, the Estates General of 1302.', '巴黎高等法院、审计院、1302年三级会议。'),
       g('C', 'Louis IX\'s hospitals (Quinze-Vingts) amid famine (1315–1317).', '路易九世之医院（十五廿院），然有1315—1317年饥荒。')),
    CC(g('C', 'The Black Death and the war ruined the countryside; recovery after 1440.', '黑死病与战争摧残乡村；1440年后恢复。'),
       g('B', 'Defeated at Crécy and Poitiers; won at Formigny and Castillon with field artillery.', '败于克雷西与普瓦捷；以野战炮兵胜于福尔米尼与卡斯蒂永。'),
       g('B', 'Froissart, Christine de Pizan, the Très Riches Heures of the duc de Berry.', '弗鲁瓦萨尔、克里斯蒂娜·德·皮桑、贝里公爵之《豪华时祷书》。'),
       g('B', 'The Bureau brothers\' siege and field artillery.', '比罗兄弟之攻城与野战火炮。'),
       g('B', 'Permanent taille (1439) and the first standing army (compagnies d\'ordonnance, 1445).', '常设人头税（1439年）与首支常备军（敕令骑士团，1445年）。'),
       g('D', 'Plague, the Jacquerie (1358) and the routiers\' pillage.', '瘟疫、扎克雷起义（1358年）与雇佣兵劫掠。')),
    CC(g('B', 'Lyon\'s fairs and silk industry; recovery of the countryside.', '里昂之集市与丝织业；乡村复苏。'),
       g('A', 'Italian Wars: Marignano (1515); took Calais (1558); Europe\'s largest army.', '意大利战争：马里尼亚诺（1515年）；收复加来（1558年）；欧洲最大之军队。'),
       g('A', 'French Renaissance: Chambord, Fontainebleau, Rabelais, the Collège royal (1530).', '法国文艺复兴：香波堡、枫丹白露、拉伯雷、王家学院（1530年）。'),
       g('B', 'Artillery train and the first bastioned fortifications.', '炮兵辎重与早期棱堡工事。'),
       g('A', 'Villers-Cotterêts (1539); secretaries of state and royal control of the church (1516).', '维莱科特雷敕令（1539年）；国务秘书与王室控制教会（1516年）。'), SC),
    CC(g('B', 'Henry IV and Sully restored the finances; the Briare canal begun (1604).', '亨利四世与叙利整顿财政；开凿布里亚尔运河（1604年）。'),
       g('B', 'Civil wars, then war with Spain from 1635; Rocroi (1643).', '内战，继以1635年起对西班牙之战；罗克鲁瓦之役（1643年）。'),
       g('A', 'Montaigne, Descartes\' Discourse (1637), the Académie française (1635).', '蒙田、笛卡尔之《方法论》（1637年）、法兰西学术院（1635年）。'),
       g('B', 'Descartes\' analytic geometry; Champlain\'s Quebec (1608).', '笛卡尔之解析几何；尚普兰之魁北克（1608年）。'),
       g('B', 'Edict of Nantes (1598); Richelieu\'s intendants.', '南特敕令（1598年）；黎塞留之监察官。'),
       g('C', 'Massacres and sieges of the religious wars; peasant revolts (Croquants).', '宗教战争之屠杀与围城；农民起义（克罗堪起义）。')),
    CC(g('A', 'Colbert\'s royal manufactures, trading companies and the Canal du Midi (1681).', '柯尔贝尔之王家工场、贸易公司与南方运河（1681年）。'),
       g('A', 'Europe\'s largest army and Vauban\'s fortresses; fought Europe to a draw (1688–1714).', '欧洲最大之军队与沃邦要塞；与全欧战至僵持（1688—1714年）。'),
       g('A', 'Versailles, Molière and Racine; French became the language of European courts.', '凡尔赛、莫里哀与拉辛；法语成为欧洲宫廷语言。'),
       g('A', 'Académie des sciences (1666), Paris Observatory (1667), Cassini\'s survey.', '科学院（1666年）、巴黎天文台（1667年）、卡西尼测量。'),
       g('A', 'Intendants, the Ordinance of 1667 and a centralised royal administration.', '监察官、1667年民事法令与中央集权之王室行政。'),
       g('D', 'Famines of 1693–1694 and 1709 killed some two million.', '1693—1694年与1709年饥荒约死二百万人。')),
    CC(g('A', 'Atlantic trade and Saint-Domingue\'s sugar made France the leading colonial trader by 1780.', '大西洋贸易与圣多明各之糖使法国于1780年前后为首要殖民贸易国。'),
       g('B', 'Lost Canada and India (1763); won the American war with Spain (1778–1783).', '失加拿大与印度（1763年）；与西班牙联合赢得美洲战争（1778—1783年）。'),
       g('A', 'The Enlightenment: Montesquieu, Voltaire, Rousseau and the Encyclopédie.', '启蒙运动：孟德斯鸠、伏尔泰、卢梭与《百科全书》。'),
       g('A', 'Lavoisier\'s chemistry; the Montgolfier balloon (1783); the Ponts et Chaussées school.', '拉瓦锡之化学；孟格菲气球（1783年）；路桥学校。'),
       g('C', 'Failed fiscal reforms; royal bankruptcy led to the Estates General (1789).', '财政改革失败；王室破产导致三级会议（1789年）。'), SC)]
RT[NOR] = [
    CC(EM, g('C', 'Took the Bessin, Cotentin and Avranchin (924, 933).', '取贝桑、科唐坦与阿夫朗舍（924、933年）。'),
       g('C', 'Limited evidence; the Norse settlers converted.', '证据有限；北欧定居者皈依。'), TC, GF, SC),
    CC(g('C', 'Rouen\'s river trade; ducal coinage.', '鲁昂之河运贸易；公爵铸币。'), g('C', 'Defended the duchy against Louis IV and Brittany.', '抵御路易四世与布列塔尼以保公国。'),
       g('B', 'Restored Fécamp and Mont-Saint-Michel (966); Dudo of Saint-Quentin\'s history.', '重建费康与圣米歇尔山（966年）；圣康坦的杜东之史书。'), TC,
       g('B', 'Strong ducal authority; counts drawn from the ducal kin.', '公爵权威强固；伯爵出自公族。'), SC),
    CC(g('B', 'Revenues of England added to the duke\'s.', '英格兰之收入归于公爵。'),
       g('A', 'Conquered England (Hastings, 1066) and took Maine (1063).', '征服英格兰（黑斯廷斯，1066年）并取曼恩（1063年）。'),
       g('A', 'The abbeys of Caen and Bec (Lanfranc, Anselm); Norman Romanesque.', '卡昂与贝克诸修道院（兰弗朗、安塞姆）；诺曼罗马式建筑。'),
       g('B', 'Motte-and-bailey and stone castles; the knights of the Bayeux Tapestry.', '土丘城寨与石堡；贝叶挂毯之骑士。'),
       g('A', 'The Truce of God enforced by the duke (1047); ducal control of castles.', '公爵推行上帝休战（1047年）；公爵控制城堡。'), SC),
    CC(g('B', 'Rouen and Caen prospered under the Anglo-Norman kings.', '盎格鲁-诺曼诸王治下鲁昂与卡昂繁荣。'), g('B', 'Henry I won at Tinchebray (1106) and Brémule (1119).', '亨利一世胜于坦什布赖（1106年）与布雷米勒（1119年）。'),
       g('B', 'Orderic Vitalis\' Ecclesiastical History.', '奥德里克·维塔利斯之《教会史》。'), TC,
       g('C', 'Succession wars between the Conqueror\'s sons and in the Anarchy.', '征服者诸子间及无政府时期之继承战争。'), SC),
    CC(g('B', 'Rouen\'s wine and cloth trade within the Angevin realms.', '安茹诸领内鲁昂之葡萄酒与布匹贸易。'), g('C', 'Lost the duchy to Philip II despite Château Gaillard (1204).', '虽有盖亚尔城堡仍失公国于腓力二世（1204年）。'),
       g('B', 'Norman Gothic at Rouen and Lisieux.', '鲁昂与利雪之诺曼哥特式建筑。'),
       g('B', 'Château Gaillard (1196–1198), an advanced concentric fortress.', '盖亚尔城堡（1196—1198年），先进之同心圆要塞。'),
       g('B', 'The exchequer of Normandy and its pipe rolls.', '诺曼底财政署及其账卷。'), SC)]
RT[AQU] = [
    CC(EM, g('C', 'Lost the ducal title to Toulouse and Hugh the Great (932–962).', '公爵称号失于图卢兹与大于格（932—962年）。'),
       g('B', 'Peace of God councils (Charroux, 989); Saint-Martial of Limoges.', '上帝和平会议（沙鲁，989年）；利摩日圣马夏尔修道院。'), TC,
       g('C', 'Counts and castellans of Poitou and Limousin largely autonomous.', '普瓦图与利穆赞之伯爵与城堡主多自主。'), SC),
    CC(g('B', 'The Bordeaux wine trade began; the pilgrim road to Compostela.', '波尔多葡萄酒贸易兴起；孔波斯特拉朝圣之路。'), g('C', 'Won Gascony (1052); William IX\'s crusade army destroyed (1101).', '取加斯科涅（1052年）；威廉九世之十字军覆没（1101年）。'),
       g('A', 'William IX, the first troubadour; Poitevin Romanesque churches.', '首位游吟诗人威廉九世；普瓦图罗马式教堂。'), TC, GF, SC),
    CC(g('B', 'Bordeaux wine shipped to England.', '波尔多葡萄酒输往英格兰。'), g('C', 'Richard I subdued the rebel barons of Aquitaine.', '理查一世平定阿基坦叛乱诸侯。'),
       g('A', 'Eleanor\'s courts at Poitiers, centre of troubadour poetry.', '埃莉诺之普瓦捷宫廷，游吟诗歌之中心。'), TC,
       g('B', 'Angevin seneschals and the Rôles d\'Oléron maritime law.', '安茹系总管与奥莱龙海事法。'), SC),
    CC(g('B', 'La Rochelle and Bordeaux\'s wine exports to England.', '拉罗谢尔与波尔多向英格兰出口葡萄酒。'), g('C', 'Lost Poitou (1224); defeated at Taillebourg (1242).', '失普瓦图（1224年）；败于塔耶堡（1242年）。'),
       g('C', 'Limited evidence; Gascon troubadours.', '证据有限；加斯科涅游吟诗人。'), TC, GF, SC),
    CC(g('B', 'Bordeaux exported about 100,000 tuns of wine in 1308.', '1308年波尔多出口葡萄酒约十万桶。'), g('C', 'Lost Guyenne in the wars of 1294 and Saint-Sardos (1324).', '于1294年战争与圣萨尔多战争（1324年）中失吉耶讷。'),
       g('B', 'Gothic churches; the Gascon pope Clement V, archbishop of Bordeaux.', '哥特式教堂；加斯科涅籍教皇克雷芒五世，原波尔多大主教。'), TC,
       g('B', 'Dozens of bastides founded; the Gascon Rolls of the English administration.', '建立数十座新城；英格兰行政之加斯科涅卷宗。'), SC),
    CC(g('C', 'Wine trade continued amid war; the hearth tax (fouage).', '战乱中葡萄酒贸易延续；征灶税。'), g('A', 'The Black Prince won Poitiers (1356) and Nájera (1367).', '黑太子胜于普瓦捷（1356年）与纳赫拉（1367年）。'),
       g('B', 'The Black Prince\'s court at Bordeaux.', '黑太子之波尔多宫廷。'), TC,
       g('C', 'Lost most of the duchy after 1369; Bordeaux kept to 1453.', '1369年后失公国大部；波尔多守至1453年。'),
       g('D', 'Chevauchées and routiers ravaged the country.', '骑兵劫掠与雇佣兵蹂躏乡土。'))]
RT[BRI] = [
    CC(EM, g('B', 'Defeated Charles the Bald at Ballon (845) and Jengland (851); took Rennes, Nantes and the Cotentin.', '于巴隆（845年）与让格朗（851年）败秃头查理；取雷恩、南特与科唐坦。'),
       g('C', 'Redon abbey (832) and its cartulary.', '雷东修道院（832年）及其契据集。'), TC, g('C', 'Kings over the Breton counts; murders in the ruling kin.', '国王统领布列塔尼诸伯；王族中屡有弑杀。'), SC),
    CC(EM, g('C', 'Expelled the Norse (939); defeated by Anjou at Conquereuil (992).', '逐北欧人（939年）；于孔克勒伊为安茹所败（992年）。'), g('C', 'Limited evidence; monasteries rebuilt after the Norse.', '证据有限；北欧人之后重建修道院。'), TC,
       g('D', 'The counts of Nantes and Rennes fought over the duchy.', '南特伯爵与雷恩伯爵争夺公国。'), SC),
    CC(EM, g('C', 'Alan IV on the First Crusade; little warfare at home.', '阿兰四世参加第一次十字军；境内少战事。'), g('B', 'Peter Abelard, born at Le Pallet; the Breton lais.', '生于勒帕莱之皮埃尔·阿贝拉尔；布列塔尼叙事诗。'), TC, GF, SC),
    CC(EM, g('C', 'Subject to Henry II\'s campaigns and garrisons.', '受亨利二世之征伐与驻军所制。'), g('C', 'Limited evidence; Arthurian matter of Brittany.', '证据有限；布列塔尼之亚瑟王题材。'), TC,
       g('B', 'The Assize of Count Geoffrey (1185) fixed baronial succession.', '若弗鲁瓦伯爵法令（1185年）规定诸侯继承。'), SC),
    CC(g('B', 'Salt, cloth and the sea trade of Nantes and Saint-Malo.', '南特与圣马洛之盐、布匹与海上贸易。'), g('C', 'Peter Mauclerc\'s revolts against the regency failed.', '皮埃尔·莫克莱尔反摄政之叛乱失败。'), g('C', 'Limited evidence; Gothic cathedrals of Quimper and Tréguier.', '证据有限；坎佩尔与特雷吉耶之哥特式大教堂。'), TC,
       g('B', 'Ducal administration and the Très ancienne coutume of Brittany.', '公爵行政与《布列塔尼古老习惯法》。'), SC),
    CC(g('D', 'War devastated the duchy for two decades.', '战争蹂躏公国二十年。'), g('C', 'The Combat of the Thirty (1351); decided at Auray (1364).', '三十人之战（1351年）；决战于欧赖（1364年）。'),
       g('C', 'Limited evidence; war chronicles.', '证据有限；战争编年史。'), TC, g('D', 'Two rival dukes backed by France and England.', '法、英各自支持之二对立公爵。'),
       g('D', 'War and the Black Death.', '战争与黑死病。')),
    CC(g('B', 'Breton salt, wine and linen carried by a large merchant fleet.', '庞大商船队运载布列塔尼之盐、葡萄酒与亚麻布。'), g('C', 'Neutral between France and England; defeated in the Mad War.', '于法英之间中立；于狂人战争中战败。'),
       g('B', 'University of Nantes (1460); the ducal chronicles.', '南特大学（1460年）；公爵编年史。'), TC,
       g('A', 'Ducal chancery, Parlement, Estates and coinage: a late medieval sovereign state.', '公爵文书院、高等法院、三级会议与铸币：中世纪晚期之主权国家。'), SC),
    CC(g('B', 'Nantes and Saint-Malo\'s Atlantic trade.', '南特与圣马洛之大西洋贸易。'), g('D', 'Defeated at Saint-Aubin-du-Cormier (1488); the duchy occupied (1491).', '败于圣欧班迪科尔米耶（1488年）；公国被占（1491年）。'),
       g('B', 'Duchess Anne\'s patronage; her Grandes Heures.', '女公爵安妮之赞助；其《大时祷书》。'), TC,
       g('B', 'The Estates and Parlement kept, with privileges confirmed in 1532.', '保留三级会议与高等法院，1532年确认特权。'), SC)]
RT[ANJ] = [
    CC(EM, g('C', 'Wars with the Bretons and the Norse on the Loire.', '于卢瓦尔河与布列塔尼人及北欧人交战。'), g('C', 'Limited evidence; Saint-Aubin of Angers.', '证据有限；昂热圣奥班修道院。'), TC, GF, SC),
    CC(EM, g('B', 'Fulk Nerra won Conquereuil (992) and Pontlevoy (1016); Geoffrey Martel took Touraine.', '黑富尔克胜于孔克勒伊（992年）与蓬勒瓦（1016年）；铁锤若弗鲁瓦取图赖讷。'),
       g('C', 'Beaulieu-lès-Loches and the Ronceray abbeys.', '博利厄莱洛什与龙瑟雷诸修道院。'),
       g('B', 'Stone keeps at Langeais and Loches, among the earliest in Europe.', '朗热与洛什之石砌主堡，属欧洲最早者之列。'),
       g('B', 'Castellans held the count\'s fortresses as his agents.', '城堡主作为伯爵代理驻守其要塞。'), SC),
    CC(EM, g('C', 'Lost Maine to Normandy (1063); civil war between the brothers.', '曼恩失于诺曼底（1063年）；兄弟间内战。'),
       g('C', 'Fulk IV\'s fragmentary history of his house.', '富尔克四世残存之家族史。'), TC,
       g('C', 'Geoffrey III deposed by Fulk IV; castellans rebelled.', '若弗鲁瓦三世为富尔克四世所废；城堡主叛乱。'), SC),
    CC(g('B', 'Revenues of the Angevin realms; Loire wine trade.', '安茹诸领之收入；卢瓦尔河葡萄酒贸易。'), g('B', 'Geoffrey conquered Normandy (1141–1144).', '若弗鲁瓦征服诺曼底（1141—1144年）。'),
       g('B', 'Fontevraud abbey, the Plantagenet necropolis; Angevin Gothic vaults.', '丰特夫罗修道院，金雀花家族陵墓；安茹式哥特拱顶。'),
       g('B', 'Angevin (Plantagenet) Gothic domed vaults.', '安茹（金雀花）式哥特穹顶拱。'),
       g('B', 'The seneschal of Anjou administered for absent counts.', '安茹总管为不在之伯爵执政。'), SC)]
RSRC = {FRA: W, NOR: W + ';' + B_SCE, AQU: W + ';' + LOC_AQ, BRI: W + ';' + B_BRIT, ANJ: W + ';' + B_FULK}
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

# ------------------------------------------------------------------ 14. nominal years asserted (standards v1.44, V46); rulers inside spans
import nominal_labels
for pid in ALL:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
print('adds:', NEWP)
print('phases:', {k: v for k, v in PH.items()}, {p: [x['phase_id'] for x in d.phases(p)] for p in NEWP})
print('unions:', U_AN, U_AG, U_EA, U_FA, U_FB, 'records:', XR, 'events:', EV_IDS)
