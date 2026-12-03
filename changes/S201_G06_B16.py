"""S201 — S3-G06-B16: the Crusader states, Cyprus and the Ayyubids (1098–1524). The Principality of Antioch, the Kingdom of Jerusalem, the County of
Tripoli, the Kingdom of Cyprus and the Ayyubid sultanate re-phased; the Ayyubid appanages tested under R4 (S184 C175–C177, C180): Aleppo, Hama,
Homs, the line of al-Mu'azzam (Damascus and Kerak), Kerak under al-Mughith, Mayyafariqin and Hisn Kayfa added; the Syrian Nizaris (C170) tested.
PROPOSED 2026-11-17. Report notes/sessions/2026-11-17-S201-G06-B16.md. Template: changes/S200_G06_B15b.py.
West Asia Rules R1–R8 (standards v1.51; R4 a: family confederations). Batch size: 41 phases (W1 guide about 45); about 140 ruler rows researched, 134 in the batch.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 End of the Ayyubid sultanate (P00541): 'a' 1250 (the head of the house was the sultan at Cairo; an-Nasir Yusuf's Syrian sultanate 1250–1260
     is the last phase of Ayyubid Aleppo) | 'b' 1260 (an-Nasir Yusuf as head continues P00541 in Syria; Aleppo ends 1250, merged into it).
  D2 Ayyubid Hama after 1260: 'a' ends 1260 (a Mamluk vassal without wars or treaties of its own, V3; nominal end 1341) | 'b' one span 1193–1299 and
     1310–1341 after a gap of Mamluk governors.
  D3 Ayyubid Homs (C177): 'a' added 1193–1248 | 'b' recorded i5_v3.
  D4 The line of al-Mu'azzam at Damascus and Kerak (C177): 'a' added 1218–1249 | 'b' recorded i5_v3.
  D5 Kerak under al-Mughith (1250–1263) and Mayyafariqin under al-Kamil Muhammad (1250–1260) (C177): 'a' both added | 'b' both recorded i5_v3.
  D6 Hisn Kayfa after the Aq Qoyunlu (C180): 'a' a gap 1462–1482 and a second span 1482–1524 | 'b' ends 1462, the restoration in the note.
  D7 The Syrian Nizaris (C170): 'a' recorded i5_v1 (chief da'is appointed and replaced from Alamut) | 'b' added c. 1162–1193 (Sinan's autonomy).

Run from the repo root:  python changes/S201_G06_B16.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S201')
ANT, JER, TRI, AYY, CYP = 'P00500', 'P00501', 'P00506', 'P00541', 'P00548'
LEGA = [ANT, JER, TRI, AYY, CYP]
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
BYZ, SEL, RUM, GEO, ZSY, ZMO, FAT, MAM, MON, ILK, CIL, EDE, NIZ, KHW, QQ, AQ, OTT, SAF, TIM, VEN, GEN, HRE, ARS, HAS_A, MAR_A, BUR, AMM, SIC, DUL = (
    'P00176', 'P00471', 'P00493', 'P00445', 'P01912', 'P01911', 'P00385', 'P00590', 'P00561', 'P00598', 'P00550', 'P00499', 'P00496', 'P00492',
    'P00672', 'P00674', 'P00621', 'P00761', 'P00666', 'P00297', 'P00502', 'P00338', 'P01915', 'P01932', 'P01933', 'P01408', 'P01920', 'P00521', 'P00641')
TAG = ('S3-G06-B16 (S201): ', 'S3-G06-B16（S201）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

IAYY, BAYY, BCRU, BANT, BJER, LUS, LOC, BABF, ISIN, BNID = (
    'iranica_ayyubids', 'britannica_ayyubid', 'britannica_crusader_states', 'britannica_antioch', 'britannica_jerusalem_kingdom', 'columbia_lusignan',
    'loc_cyprus_lusignan', 'britannica_abu_al_fida', 'iranica_sinan', 'bosworth_nid_nizaris')
for args in [
        (IAYY, 'R. S. Humphreys, "Ayyubids", Encyclopaedia Iranica III/2 (1987), online edition (read through search extracts)', 'https://iranicaonline.org/articles/ayyubids', DATE,
         'Read through search extracts: a Kurdish family prominent in the Zangid military establishment; seizing power in Egypt in 564/1168 they extended their dominion to the '
         'Yemen, Syria and much of the Jazira, lost the bulk of their lands in the crises of the mid-7th/13th century, and continued to hold two minor principalities for some '
         'time thereafter (Hama until 740/1341, Hisn Kayfa until 866/1462); the political system "may be called the family confederation", modelled on Saljuq and Zangid '
         'practice; control within it was achieved only if the senior ruler commanded a preponderance of force or enjoyed natural familial authority over the other princes. '
         'Humphreys, From Saladin to the Mongols: the Ayyubids of Damascus, 1193-1260 (1977), chapter titles: the origins of the Ayyubid confederation; the rise of al-Adil '
         '(589/1193-598/1201); al-Mu\'azzam Isa.'),
        (BAYY, 'Encyclopaedia Britannica, "Ayyubid dynasty" (read through search extracts)', 'https://www.britannica.com/topic/Ayyubid-dynasty', DATE,
         'Read through search extracts: a Sunni dynasty founded by Saladin that ruled in the late 12th and early 13th centuries over Egypt, Upper Iraq, most of Syria and Yemen, '
         'a decentralized semifeudal family federation; the decline in Egypt was completed with the Mamluk accession after al-Mansurah (1250), but the dynasty persisted in '
         'some areas of Syria until 1260; in Hama Ayyubid governance was in place, at least nominally, in the first half of the 14th century; Egypt: the Ayyubid dynasty (1171-1250).'),
        (BCRU, 'Encyclopaedia Britannica, "Crusades: The Crusader states" (read through a search extract)', 'https://www.britannica.com/event/Crusades/The-Crusader-states', DATE,
         'Read through a search extract: in 1102 Raymond of Saint-Gilles returned to Syria, took Tortosa (Tartus) and began the siege of Tripoli; he died in 1105, and it '
         'remained for his descendants to finish the task in 1109.'),
        (BANT, 'Encyclopaedia Britannica, "Antioch" (medieval principality) (read through a search extract)', 'https://www.britannica.com/place/Antioch-medieval-principality-Turkey', DATE,
         'Read through a search extract: its first prince Bohemond I (reigned 1098-1111) and the regents Tancred (1104-12) and Roger (regent 1112-1119) expanded the state; in '
         '1187 Bohemond III (1163-1201) obtained guarantees from Saladin; by 1268 Antioch\'s territory had been severely diminished and the city surrendered to Baybars I.'),
        (BJER, 'Encyclopaedia Britannica, "kingdom of Jerusalem" (read through search extracts)', 'https://www.britannica.com/place/kingdom-of-Jerusalem', DATE,
         'Read through search extracts: a state formed in 1099 from territory in Palestine taken during the First Crusade and lasting until 1291, when the two surviving cities '
         'of the kingdom succumbed; driven from the mainland in 1291, the house of Lusignan retreated to Cyprus, which it ruled until the late 15th century, still claiming the '
         'title king of Jerusalem.'),
        (LUS, 'Columbia Encyclopedia, "Lusignan" (encyclopedia.com) (read through a search extract)', 'https://www.encyclopedia.com/reference/encyclopedias-almanacs-transcripts-and-maps/lusignan', DATE,
         'Read through a search extract: Cyprus flourished under Lusignan rule until about 1370, then declined, became dependent on Venice and paid tribute to Egypt; the usurper '
         'James II recovered Famagusta (1464) and married Caterina Cornaro; their son James III died in 1474 and with him the dynasty ended; in 1489 Venice took complete control.'),
        (LOC, 'Library of Congress, Cyprus: A Country Study (1991), "The Lusignan and Venetian Eras" (read through a search extract)', 'https://countrystudies.us/cyprus/6.htm', DATE,
         'Read through a search extract: Guy de Lusignan assumed control in 1192; James II married Caterina Cornaro (1468); James died in 1473 and the island came under Venetian '
         'control; Caterina reigned as a figurehead until 1489, when Venice formally annexed Cyprus.'),
        (BABF, 'Encyclopaedia Britannica, "Abū al-Fidāʾ" (read through a search extract)', 'https://www.britannica.com/biography/Abu-al-Fida', DATE,
         'Read through a search extract: sultan of Hamah (1320-1331); in 1320, after a pilgrimage with the Mamluk sultan al-Nasir Muhammad, he became al-Malik al-Mu\'ayyad with '
         'the rank of sultan and ruled Hamah until his death; his son Muhammad succeeded him.'),
        (ISIN, 'F. Daftary, "Senān, Rāšed-al-Din", Encyclopaedia Iranica (read through a search extract)', 'https://www.iranicaonline.org/?p=11022', DATE,
         'Read through a search extract: Sinan enjoyed an unprecedented popularity within the Syrian Nizari community, which enabled him to act somewhat independently of Alamut '
         'during the reign of Nur al-Din Muhammad II, the fifth lord of Alamut.'),
        (BNID, 'C. E. Bosworth, The New Islamic Dynasties (1996), "The Nizari Isma\'ilis" (read through a search extract of a copy)',
         'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/30.php', DATE,
         'Read through a search extract: under their greatest head, the Iraqi da\'i Rashid al-Din Sinan, the Syrian Nizaris achieved in effect independence from the Persian '
         'Isma\'ili leadership which normally controlled the Syrian movement.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='exact', ep='exact', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.acre', 'Acre', '阿卡', 'Akko', '阿卡', 'ISR', '32.92777778', '35.08166667', 'Q126084', 'Port city, capital of the Kingdom of Jerusalem 1191–1291 (with Jerusalem 1229–1244)',
         '港城，1191—1291年耶路撒冷王国之都（1229—1244年与耶路撒冷并为都城）'),
        ('place.kerak', 'Kerak', '卡拉克', 'Al-Karak', '卡拉克', 'JOR', '31.18333333', '35.7', 'Q31572', 'Castle town east of the Dead Sea, seat of an-Nasir Dawud (1229–1249) and al-Mughith Umar (1250–1263)',
         '死海以东之城堡城镇，纳西尔·达乌德（1229—1249年）与穆吉斯·欧麦尔（1250—1263年）之驻地'),
        ('place.famagusta', 'Famagusta', '法马古斯塔', 'Famagusta', '法马古斯塔', 'CYP', '35.125', '33.94166667', 'Q193190', 'Port of Lusignan Cyprus; held by Genoa 1373–1464',
         '吕西尼昂家塞浦路斯之港口；1373—1464年为热那亚所据')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.cairo', '30.04444444', '31.23583333', 'Q85'), ('place.nicosia', '35.1725', '33.365', 'Q3856')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S201)')

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Principality of Antioch (P00500)
AN_EN = ('The Norman principality of Antioch, a Crusader state of the First Crusade. Starts in 1098, when the Crusaders took Antioch (3 June) and Bohemond of Taranto kept '
         'the city after the defeat of Kerbogha (Britannica: Bohemond I reigned 1098–1111). Tancred (regent 1100–1103 and 1104–1112) and Roger of Salerno (regent 1112–1119) '
         'enlarged it; after Roger fell at Ager Sanguinis (1119) the kings of Jerusalem were regents for Bohemond II and his daughter Constance. Constance\'s husbands Raymond of '
         'Poitiers (1136–1149) and Raynald of Châtillon (1153–1160) ruled with her; John II (1137–1138) and Manuel I (1159) made the princes swear fealty, and Antioch was a '
         'Byzantine vassal until 1180 while keeping its own princes and wars (Harim, 1164): the vassalage is a relation. Bohemond III (1163–1201) obtained guarantees from Saladin '
         '(1187). The War of the Antiochene Succession (1201–1219) between Bohemond IV of Tripoli and the Armenian-backed Raymond-Roupen ended with the two Crusader states under '
         'one prince (a personal union, §3.2). Bohemond VI submitted to Hülegü (1260). Ends in 1268, when Baybars took Antioch (18 May 1268) (Britannica); Bohemond VI kept the '
         'title at Tripoli. ' + T_A[0] + '1098 (the Gesta Francorum; Fulcher of Chartres; Ibn al-Qalanisi).')
AN_ZH = ('诺曼人之安条克公国，第一次十字军所建之十字军国家。以1098年为始：时十字军取安条克（6月3日），塔兰托的博希蒙德于击败凯尔布加后保有此城（大英百科全书：博希蒙德一世1098—1111年在位）。'
         '坦克雷德（1100—1103、1104—1112年摄政）与萨莱诺的罗杰（1112—1119年摄政）拓其疆土；罗杰战死于血地之战（1119年）后，耶路撒冷诸王为博希蒙德二世及其女康斯坦斯摄政。'
         '康斯坦斯之夫普瓦捷的雷蒙（1136—1149年）与沙蒂永的雷诺（1153—1160年）与之共治；约翰二世（1137—1138年）与曼努埃尔一世（1159年）令诸亲王宣誓效忠，安条克至1180年为拜占庭附庸，'
         '而保其自有亲王与战事（哈里姆，1164年）：附庸关系作关系处理。博希蒙德三世（1163—1201年）自萨拉丁处得保全之约（1187年）。安条克继承战争（1201—1219年）中，的黎波里之博希蒙德四世与亚美尼亚所支持之雷蒙-鲁本相争，'
         '终使两个十字军国家归于一亲王（君合国，§3.2）。博希蒙德六世降于旭烈兀（1260年）。1268年拜巴尔斯取安条克（1268年5月18日）而终（大英百科全书）；博希蒙德六世于的黎波里保其称号。'
         + T_A[1] + '1098年（《法兰克人事迹》；沙特尔的富尔彻；伊本·盖拉尼西）。')
d.set_polity(ANT, enwiki='Principality of Antioch', wikidata='Q235030', present_day_codes='TUR;SYR', source=W)
SPN(ANT, 1, 'enwiki;' + BANT + ';' + BCRU, AN_EN, AN_ZH, start=1098, end=1268, start_precision='exact', end_precision='exact', certainty='certain')
rp(ANT, [P(1098, 1119, 'The Norman princes', '诺曼诸亲王',
           'From the taking of Antioch (1098): Bohemond I\'s captivity and Tancred\'s regencies, Cilicia and Latakia, Harran (1104), Roger\'s regency, until Ager Sanguinis (1119).',
           '自取安条克（1098年）起：博希蒙德一世被囚与坦克雷德摄政，奇里乞亚与拉塔基亚，哈兰（1104年），罗杰摄政，至血地之战（1119年）止。'),
         P(1119, 1136, 'Regencies of the kings of Jerusalem', '耶路撒冷诸王摄政',
           'From Ager Sanguinis (1119): Baldwin II\'s regency, Bohemond II (1126–1130), Constance under Baldwin II and Fulk, until her marriage to Raymond of Poitiers (1136).',
           '自血地之战（1119年）起：鲍德温二世摄政，博希蒙德二世（1126—1130年），鲍德温二世与富尔克摄政下之康斯坦斯，至其嫁普瓦捷的雷蒙（1136年）止。'),
         P(1136, 1163, 'Constance and her husbands', '康斯坦斯及其丈夫',
           'From Raymond\'s marriage (1136): John II\'s overlordship (1138), Inab (1149), Raynald of Châtillon, Manuel I at Antioch (1159), until Constance was deposed (1163).',
           '自雷蒙成婚（1136年）起：约翰二世之宗主权（1138年），伊纳卜（1149年），沙蒂永的雷诺，曼努埃尔一世驾临安条克（1159年），至康斯坦斯被废（1163年）止。'),
         P(1163, 1201, 'Bohemond III', '博希蒙德三世',
           'From Bohemond III\'s accession (1163): Harim (1164), the Byzantine alliance to 1180, Saladin\'s guarantees (1187), the Armenian wars, until his death (1201).',
           '自博希蒙德三世即位（1163年）起：哈里姆（1164年），至1180年之拜占庭同盟，萨拉丁之保全约（1187年），与亚美尼亚之战，至其卒（1201年）止。'),
         P(1201, 1268, 'Antioch and Tripoli under one prince', '一亲王兼领安条克与的黎波里',
           'From Bohemond III\'s death (1201): the War of the Antiochene Succession, Raymond-Roupen (1216–1219), Bohemond V and VI, the Mongol submission (1260), until Baybars took Antioch (1268).',
           '自博希蒙德三世卒（1201年）起：安条克继承战争，雷蒙-鲁本（1216—1219年），博希蒙德五世与六世，降附蒙古（1260年），至拜巴尔斯取安条克（1268年）止。')], src='enwiki;' + BANT)

# Kingdom of Jerusalem (P00501)
JE_EN = ('The Latin kingdom of Jerusalem, chief of the Crusader states. Starts in 1099, when the First Crusade took Jerusalem (15 July) and Godfrey of Bouillon was elected its '
         'ruler with the title Advocate of the Holy Sepulchre; his brother Baldwin I was crowned king (1100) (Britannica: 1099–1291). The crown was partly elective and partly '
         'hereditary, through the Boulogne, Rethel and Anjou houses and then through the queens Sibylla, Isabella I, Maria and Isabella II and their husbands; the counts of '
         'Tripoli (from 1109) and for a time the counts of Edessa were its vassals. After Hattin (4 July 1187) Saladin took Jerusalem (2 October 1187) and almost the whole '
         'kingdom; Tyre held out, and the Third Crusade retook Acre (1191), which was the capital until 1291 apart from the treaty years in Jerusalem (1229–1244); losing the '
         'capital while holding territory is not a gap (§3.3a). The Hohenstaufen kings (1225–1268) ruled through regents; from 1268 the kings of Cyprus held the crown (a '
         'personal union, §3.2), contested by Charles of Anjou\'s bailli at Acre (1277–1286). Ends in 1291, when the Mamluks took Acre (28 May) and Tyre (Britannica). '
         + T_A[0] + '1099 (Fulcher of Chartres; the Gesta Francorum; Ibn al-Qalanisi).')
JE_ZH = ('耶路撒冷拉丁王国，十字军国家之首。以1099年为始：时第一次十字军取耶路撒冷（7月15日），布永的戈弗雷被推为其主，号圣墓守护者；其弟鲍德温一世加冕为王（1100年）（大英百科全书：1099—1291年）。'
         '王位半选立半世袭，历布洛涅、勒泰勒与安茹诸家，继而经女王西比拉、伊莎贝拉一世、玛丽亚与伊莎贝拉二世及其丈夫相传；的黎波里诸伯爵（1109年起）与一度之埃德萨诸伯爵为其附庸。'
         '哈丁之战（1187年7月4日）后萨拉丁取耶路撒冷（1187年10月2日）及几乎整个王国；提尔坚守，第三次十字军收复阿卡（1191年），阿卡遂为都城至1291年，唯条约时期（1229—1244年）都于耶路撒冷；'
         '失都城而仍保有领土不构成中断（§3.3a）。霍亨施陶芬诸王（1225—1268年）经摄政统治；1268年起塞浦路斯诸王兼有其王冠（君合国，§3.2），安茹的查理之执政官曾于阿卡与之相争（1277—1286年）。'
         '1291年马穆鲁克取阿卡（5月28日）与提尔而终（大英百科全书）。' + T_A[1] + '1099年（沙特尔的富尔彻；《法兰克人事迹》；伊本·盖拉尼西）。')
d.set_polity(JER, enwiki='Kingdom of Jerusalem', wikidata='Q55502', present_day_codes='ISR;PSE;LBN;JOR', source=W)
SPN(JER, 1, 'enwiki;' + BJER, JE_EN, JE_ZH, start=1099, end=1291, start_precision='exact', end_precision='exact', certainty='certain')
rp(JER, [P(1099, 1131, 'Godfrey and the Baldwins', '戈弗雷与诸鲍德温',
           'From the taking of Jerusalem (1099): Godfrey, Baldwin I\'s conquest of the coast (Acre 1104, Beirut and Sidon 1110), Baldwin II\'s captivity (1123–1124), Tyre (1124), until his death (1131).',
           '自取耶路撒冷（1099年）起：戈弗雷，鲍德温一世征服沿海（阿卡1104年，贝鲁特与西顿1110年），鲍德温二世被囚（1123—1124年），提尔（1124年），至其卒（1131年）止。'),
         P(1131, 1187, 'The house of Anjou', '安茹家',
           'From Fulk and Melisende\'s accession (1131): the Second Crusade, Ascalon (1153), Amalric\'s Egyptian campaigns, Baldwin IV and Montgisard (1177), Guy and Sibylla, until Hattin (1187).',
           '自富尔克与梅利桑德即位（1131年）起：第二次十字军，阿什凯隆（1153年），阿马尔里克之埃及战役，鲍德温四世与蒙吉萨（1177年），居伊与西比拉，至哈丁之战（1187年）止。'),
         P(1187, 1192, 'Tyre and the Third Crusade', '提尔与第三次十字军',
           'From Hattin (1187): the loss of Jerusalem, Tyre under Conrad, the siege of Acre (1189–1191), until the Treaty of Jaffa (1192).',
           '自哈丁之战（1187年）起：失耶路撒冷，康拉德守提尔，围阿卡（1189—1191年），至雅法条约（1192年）止。'),
         P(1192, 1225, 'The kingdom of Acre', '阿卡王国',
           'From the Treaty of Jaffa (1192): Isabella I and her husbands, Maria and John of Brienne, the Fifth Crusade, until Isabella II\'s marriage to Frederick II (1225).',
           '自雅法条约（1192年）起：伊莎贝拉一世及其丈夫，玛丽亚与布列讷的约翰，第五次十字军，至伊莎贝拉二世嫁腓特烈二世（1225年）止。'),
         P(1225, 1268, 'The Hohenstaufen kings', '霍亨施陶芬诸王',
           'From Frederick II\'s marriage (1225): Jerusalem by treaty (1229–1244), the War of the Lombards, La Forbie (1244), the regencies for Conrad II and Conrad III, until Hugh III\'s accession (1268).',
           '自腓特烈二世成婚（1225年）起：依约复得耶路撒冷（1229—1244年），伦巴第人之战，拉佛比之战（1244年），康拉德二世与三世之摄政，至于格三世即位（1268年）止。'),
         P(1268, 1291, 'The kings of Cyprus at Acre', '阿卡之塞浦路斯诸王',
           'From Hugh III\'s accession (1268): Baybars\'s conquests, Charles of Anjou\'s bailli (1277–1286), Henry II, until the fall of Acre (1291).',
           '自于格三世即位（1268年）起：拜巴尔斯之征服，安茹的查理之执政官（1277—1286年），亨利二世，至阿卡陷落（1291年）止。')], src='enwiki;' + BJER)

# County of Tripoli (P00506)
TR_EN = ('The Crusader county of Tripoli, of the house of Toulouse and from 1187 of the princes of Antioch. Starts in 1102, when Raymond of Saint-Gilles (Raymond IV of '
         'Toulouse) took Tortosa and began the siege of Tripoli from his castle of Mount Pilgrim (Britannica). After his death (1105) William Jordan carried on the siege as regent '
         'for the infant Alfonso Jordan; Raymond\'s son Bertrand arrived and, with Baldwin I of Jerusalem\'s mediation, took Tripoli (12 July 1109), becoming the king\'s vassal. '
         'Raymond III (1152–1187) was twice regent of Jerusalem; on his death the county passed to Bohemond, son of Bohemond III of Antioch, and from 1201 it was in personal union '
         'with Antioch (§3.2) except 1216–1219. After Antioch fell (1268) Tripoli was the house\'s last state; on Bohemond VII\'s death (1287) the commune and Genoa disputed the '
         'succession with Lucia. Ends in 1289, when Qalawun took Tripoli (26 April 1289). ' + T_A[0] + '1102 (Ibn al-Qalanisi; Albert of Aachen; Fulcher of Chartres).')
TR_ZH = ('十字军之的黎波里伯国，图卢兹家所建，1187年起归安条克诸亲王。以1102年为始：时圣吉勒的雷蒙（图卢兹的雷蒙四世）取托尔托萨，自朝圣者山城堡始围的黎波里（大英百科全书）。'
         '其卒（1105年）后，威廉·乔丹为年幼之阿方索·乔丹摄政而续围；雷蒙之子贝特朗东来，经耶路撒冷之鲍德温一世调停，取的黎波里（1109年7月12日），为国王之附庸。'
         '雷蒙三世（1152—1187年）两度为耶路撒冷摄政；其卒后伯国归安条克博希蒙德三世之子博希蒙德，1201年起除1216—1219年外与安条克为君合国（§3.2）。安条克陷落（1268年）后的黎波里为其家族最后之国；'
         '博希蒙德七世卒（1287年），公社与热那亚与露西亚争继承。1289年嘉拉温取的黎波里（1289年4月26日）而终。' + T_A[1] + '1102年（伊本·盖拉尼西；亚琛的阿尔伯特；沙特尔的富尔彻）。')
d.set_polity(TRI, enwiki='County of Tripoli', wikidata='Q272033', founder_en='Raymond I', founder_zh='雷蒙一世', present_day_codes='LBN;SYR', source=W)
SPN(TRI, 1, 'enwiki;' + BCRU, TR_EN, TR_ZH, start=1102, end=1289, start_precision='exact', end_precision='exact', certainty='certain')
rp(TRI, [P(1102, 1109, 'The siege of Tripoli', '围的黎波里',
           'From the taking of Tortosa (1102): Mount Pilgrim, Raymond\'s death (1105), William Jordan\'s regency, until the fall of Tripoli (1109).',
           '自取托尔托萨（1102年）起：朝圣者山，雷蒙卒（1105年），威廉·乔丹摄政，至的黎波里陷落（1109年）止。'),
         P(1109, 1187, 'The counts of the house of Toulouse', '图卢兹家诸伯爵',
           'From the fall of Tripoli (1109): Bertrand, Pons, Raymond II and the Assassins (1152), Raymond III\'s regencies in Jerusalem, until his death after Hattin (1187).',
           '自的黎波里陷落（1109年）起：贝特朗，庞斯，雷蒙二世与阿萨辛派（1152年），雷蒙三世于耶路撒冷之摄政，至其于哈丁之战后卒（1187年）止。'),
         P(1187, 1268, 'The Antiochene counts', '安条克家诸伯爵',
           'From the Antiochene succession (1187): Bohemond IV, the War of the Antiochene Succession, the union with Antioch from 1219, Bohemond V and VI, until Antioch fell (1268).',
           '自安条克家继承（1187年）起：博希蒙德四世，安条克继承战争，1219年起与安条克之联合，博希蒙德五世与六世，至安条克陷落（1268年）止。'),
         P(1268, 1289, 'The last counts', '末代诸伯爵',
           'From the fall of Antioch (1268): Bohemond VI and VII, the commune and Genoa, Lucia, until Qalawun took Tripoli (1289).',
           '自安条克陷落（1268年）起：博希蒙德六世与七世，公社与热那亚，露西亚，至嘉拉温取的黎波里（1289年）止。')], src='enwiki;' + BCRU)

# Kingdom of Cyprus (P00548)
CY_EN = ('The Lusignan kingdom of Cyprus. Richard I took the island from Isaac Komnenos (1191) and sold it to the Templars; starts in 1192, when Guy of Lusignan, displaced as '
         'king of Jerusalem, acquired it (Library of Congress). His brother Aimery received a crown from the emperor Henry VI and was crowned king (1197), an elevation of title '
         '(§3.1, v1.19: a phase). The Ibelin regents beat Frederick II\'s party in the War of the Lombards (Agridi, 1232). Hugh III of Antioch-Lusignan (1267) also took the crown of '
         'Jerusalem (1269), a personal union (§3.2) that left the kings the title after 1291. Famagusta became the chief port of the Levant trade; Peter I sacked Alexandria (1365). '
         'Genoa took Famagusta (1373–1464) and exacted tribute; after the defeat at Khirokitia (1426) the kings paid tribute to the Mamluks, who backed James II against Charlotte '
         '(1460–1464). Ends in 1474: after James II (1473) and the infant James III (1474) died, Venice governed the island through its provveditori and councillors in the name of '
         'Queen Catherine Cornaro (Columbia Encyclopedia; Library of Congress). Nominal end: 1489 (Catherine ceded the island to Venice on 26 February 1489). '
         + T_A[0] + '1192 (Ernoul; Neophytos the Recluse; the Lusignan charters).')
CY_ZH = ('吕西尼昂家之塞浦路斯王国。理查一世自伊萨克·科穆宁手中取此岛（1191年）并售予圣殿骑士团；以1192年为始：时失耶路撒冷王位之吕西尼昂的居伊得之（美国国会图书馆）。'
         '其弟阿马里克得亨利六世皇帝所赐王冠，加冕为王（1197年），属称号之升格（§3.1，v1.19：阶段）。伊贝林家诸摄政于伦巴第人之战中败腓特烈二世一派（阿格里迪，1232年）。'
         '安条克-吕西尼昂家之于格三世（1267年）兼取耶路撒冷王冠（1269年），为君合国（§3.2），1291年后诸王仍保此号。法马古斯塔成为黎凡特贸易之首要港口；彼得一世劫亚历山大（1365年）。'
         '热那亚据法马古斯塔（1373—1464年）并索贡；希罗基蒂亚之败（1426年）后诸王向马穆鲁克纳贡，马穆鲁克支持雅克二世对抗夏洛特（1460—1464年）。'
         '以1474年为终：雅克二世（1473年）与幼主雅克三世（1474年）相继卒后，威尼斯以凯瑟琳·科纳罗女王之名经其总督与顾问治岛（哥伦比亚百科全书；美国国会图书馆）。'
         '名义终止：1489年（凯瑟琳于1489年2月26日将岛让予威尼斯）。' + T_A[1] + '1192年（埃尔努尔；隐修士尼奥菲托斯；吕西尼昂家之特许状）。')
d.set_polity(CYP, enwiki='Kingdom of Cyprus', wikidata='Q213638', founder_zh='吕西尼昂的居伊', founder_en='Guy of Lusignan', present_day_codes='CYP', source=W)
SPN(CYP, 1, 'enwiki;' + LOC + ';' + LUS, CY_EN, CY_ZH, start=1192, end=1474, start_precision='exact', end_precision='exact', certainty='probable')
rp(CYP, [P(1192, 1197, 'The lordship of Guy and Aimery', '居伊与阿马里克之领地',
           'From Guy\'s acquisition (1192): the settlement of Frankish knights, Aimery\'s succession (1194), until his coronation as king (1197).',
           '自居伊得岛（1192年）起：法兰克骑士之安置，阿马里克继位（1194年），至其加冕为王（1197年）止。'),
         P(1197, 1267, 'The Lusignan kings and the Ibelin regents', '吕西尼昂诸王与伊贝林摄政',
           'From the coronation (1197): Hugh I, Henry I under the Ibelins, the War of the Lombards (1229–1233), Louis IX in Cyprus (1248), Hugh II, until Hugh III\'s accession (1267).',
           '自加冕（1197年）起：于格一世，伊贝林家摄政下之亨利一世，伦巴第人之战（1229—1233年），路易九世驻塞浦路斯（1248年），于格二世，至于格三世即位（1267年）止。'),
         P(1267, 1324, 'Kings of Cyprus and Jerusalem', '塞浦路斯与耶路撒冷诸王',
           'From Hugh III\'s accession (1267): the crown of Jerusalem (1269), the fall of Acre (1291), Henry II, Amalric of Tyre\'s usurpation (1306–1310), until Henry II\'s death (1324).',
           '自于格三世即位（1267年）起：耶路撒冷王冠（1269年），阿卡陷落（1291年），亨利二世，提尔的阿马里克篡政（1306—1310年），至亨利二世卒（1324年）止。'),
         P(1324, 1373, 'Hugh IV and Peter I', '于格四世与彼得一世',
           'From Hugh IV\'s accession (1324): Famagusta\'s trade, Corycus and Antalya (1361), Peter I\'s sack of Alexandria (1365), until the Genoese invasion (1373).',
           '自于格四世即位（1324年）起：法马古斯塔之贸易，科里科斯与安塔利亚（1361年），彼得一世劫亚历山大（1365年），至热那亚入侵（1373年）止。'),
         P(1373, 1426, 'Genoese Famagusta', '热那亚之法马古斯塔',
           'From the Genoese invasion (1373): Famagusta held by Genoa, tribute, James I and Janus, until the defeat at Khirokitia (1426).',
           '自热那亚入侵（1373年）起：法马古斯塔为热那亚所据，纳贡，雅克一世与雅努斯，至希罗基蒂亚之败（1426年）止。'),
         P(1426, 1474, 'Tributary of the Mamluks', '马穆鲁克之纳贡国',
           'From Khirokitia (1426): Janus\'s captivity, John II, Charlotte and Louis, James II\'s war (1460–1464) and Famagusta regained, until Venetian control (1474).',
           '自希罗基蒂亚（1426年）起：雅努斯被囚，约翰二世，夏洛特与路易，雅克二世之战（1460—1464年）与收复法马古斯塔，至威尼斯控制（1474年）止。')], src='enwiki;' + LOC)

# Ayyubid sultanate (P00541; D1 a: ends 1250)
AY_EN = ('The Ayyubid sultanate, the realm of the head of the Ayyubid family confederation (S184 R4 a: the sultan at Cairo). Starts in 1171, when Saladin, vizier of Egypt since '
         '1169, ended the Fatimid caliphate (Britannica: Egypt 1171–1250); the Abbasids proclaimed him sultan after Nur al-Din\'s death (1174). Saladin took Damascus (1174) and '
         'Aleppo (1183), destroyed the Crusader army at Hattin and took Jerusalem (1187), and gave appanages to his kin: the "family confederation" in which the senior ruler '
         'needed a preponderance of force (Iranica). After his death (1193) his sons divided the realm; the princes of Aleppo, Hama and Homs kept their own succession and wars and '
         'are polities of their own from 1193 (R4 a). Al-Aziz at Cairo, then al-Afdal for the child al-Mansur, were sultans until al-Adil took Cairo (1200); his line held the '
         'sultanate: al-Kamil (1218–1238), who ceded Jerusalem to Frederick II (1229), al-Adil II and as-Salih Ayyub, who reunited Syria south of Homs (1247). Ends in 1250, when '
         'the Bahri mamluks murdered Turanshah (2 May 1250) and took the sultanate (S201 D1 a; Britannica: the decline in Egypt was completed with the Mamluk accession). '
         'An-Nasir Yusuf\'s Syrian sultanate of 1250–1260 is the last phase of Ayyubid Aleppo. ' + T_A[0] + '1171 (Ibn Shaddad; Imad al-Din al-Isfahani; Ibn al-Athir).')
AY_ZH = ('阿尤布苏丹国，阿尤布家族联合体之首之国（S184 R4 a：开罗之苏丹）。以1171年为始：时1169年起任埃及维齐尔之萨拉丁终结法蒂玛哈里发国（大英百科全书：埃及1171—1250年）；努尔丁卒后（1174年）阿拔斯家册其为苏丹。'
         '萨拉丁取大马士革（1174年）与阿勒颇（1183年），于哈丁歼十字军并取耶路撒冷（1187年），以封地授其亲族：即“家族联合体”，其中长者须握压倒之兵力（伊朗百科全书）。'
         '其卒（1193年）后诸子分国；阿勒颇、哈马与霍姆斯诸王公自有继承与战事，1193年起各为独立政权（R4 a）。开罗之阿齐兹及其后为幼主曼苏尔摄政之阿夫达勒为苏丹，至阿迪勒取开罗（1200年）；'
         '此后其一系执苏丹之位：卡米勒（1218—1238年）以耶路撒冷让与腓特烈二世（1229年），阿迪勒二世与萨利赫·阿尤布，后者重统霍姆斯以南之叙利亚（1247年）。'
         '1250年伯海里马穆鲁克弑图兰沙（1250年5月2日）而夺苏丹之位，至此而终（S201 D1 a；大英百科全书：埃及之衰落以马穆鲁克即位告终）。纳西尔·优素福1250—1260年之叙利亚苏丹国为阿勒颇阿尤布家之末阶段。'
         + T_A[1] + '1171年（伊本·沙达德；伊马德丁·伊斯法哈尼；伊本·艾西尔）。')
d.set_polity(AYY, enwiki='Ayyubid dynasty', wikidata='Q180114', present_day_codes='EGY;SYR;ISR;PSE;JOR;LBN;YEM;SAU;IRQ;TUR', source=W)
SPN(AYY, 1, 'enwiki;' + BAYY + ';' + IAYY, AY_EN, AY_ZH, start=1171, end=1250, start_precision='exact', end_precision='exact', certainty='probable')
rp(AYY, [P(1171, 1193, 'Saladin', '萨拉丁',
           'From the end of the Fatimid caliphate (1171): the sultanate (1174), Damascus and Aleppo, Yemen, Hattin and Jerusalem (1187), the Third Crusade, until Saladin\'s death (1193).',
           '自法蒂玛哈里发国终结（1171年）起：苏丹之位（1174年），大马士革与阿勒颇，也门，哈丁与耶路撒冷（1187年），第三次十字军，至萨拉丁卒（1193年）止。'),
         P(1193, 1200, 'Saladin\'s sons', '萨拉丁诸子',
           'From Saladin\'s death (1193): al-Aziz at Cairo against al-Afdal at Damascus (1196), al-Afdal\'s regency for al-Mansur (1198), until al-Adil took Cairo (1200).',
           '自萨拉丁卒（1193年）起：开罗之阿齐兹对大马士革之阿夫达勒（1196年），阿夫达勒为曼苏尔摄政（1198年），至阿迪勒取开罗（1200年）止。'),
         P(1200, 1218, 'Al-Adil', '阿迪勒',
           'From al-Adil\'s accession (1200): his sons\' appanages, the Shah-Armen lands (1207), the truce with Georgia, the Fifth Crusade, until his death at Damietta (1218).',
           '自阿迪勒即位（1200年）起：其诸子之封地，沙赫-阿尔门之地（1207年），与格鲁吉亚之休战，第五次十字军，至其卒于达米埃塔（1218年）止。'),
         P(1218, 1238, 'Al-Kamil', '卡米勒',
           'From al-Kamil\'s accession (1218): Damietta and Mansura (1221), the war with al-Mu\'azzam, Jerusalem ceded to Frederick II (1229), Amid (1232), until al-Kamil\'s death (1238).',
           '自卡米勒即位（1218年）起：达米埃塔与曼苏拉（1221年），与穆阿扎姆之战，以耶路撒冷让与腓特烈二世（1229年），阿米德（1232年），至卡米勒卒（1238年）止。'),
         P(1238, 1250, 'Al-Adil II and as-Salih Ayyub', '阿迪勒二世与萨利赫·阿尤布',
           'From al-Kamil\'s death (1238): the civil war, as-Salih Ayyub and the Khwarazmians, La Forbie (1244), Syria reunited (1247), the Seventh Crusade, until Turanshah\'s murder (1250).',
           '自卡米勒卒（1238年）起：内战，萨利赫·阿尤布与花剌子模人，拉佛比（1244年），重统叙利亚（1247年），第七次十字军，至图兰沙遇弑（1250年）止。')], src='enwiki;' + BAYY)

# ------------------------------------------------------------------ 2. adds (S184 R4 a: Ayyubid branches acting on their own account; chronological)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'name_en': 'Ayyubids', 'name_zh': '阿尤布王朝', **fields},
                            spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
LST = 'List of Ayyubid rulers'

# --- Ayyubid Aleppo (S184 C176)
AL_EN = ('S184 C176 (R4 a). The Ayyubid principality of Aleppo, the line of Saladin\'s son az-Zahir Ghazi. Nominal start: 1186 (Saladin gave Aleppo to az-Zahir as his '
         'appanage). Starts in 1193, when on Saladin\'s death az-Zahir kept Aleppo with its own succession and army and joined al-Afdal against al-Aziz and al-Adil, besieged '
         'Hama (1201) and made his own treaties with Antioch and Rum (R4 a: a member acting on its own, with or against the head). Under al-Aziz Muhammad (1216–1236, with the '
         'atabeg Tughril as regent) and an-Nasir Yusuf (from 1236, with his grandmother Dayfa Khatun as regent to 1242) Aleppo stayed outside as-Salih Ayyub\'s reunion of Syria '
         '(1247) and took Homs (1248). After the Mamluks took Egypt (1250) an-Nasir Yusuf took Damascus with the backing of the Syrian Ayyubid princes, invaded Egypt (al-Kura, '
         '1251) and was confirmed as ruler of Muslim Syria by the treaty of 1253 (S201 D1 a: his Syrian sultanate is this polity\'s last phase). Ends in 1260, when Hülegü sacked '
         'Aleppo (January 1260); an-Nasir Yusuf fled, was captured and was killed in captivity (Britannica: the dynasty persisted in some areas of Syria until 1260). '
         + T_A[0] + '1193 (Ibn Shaddad; Ibn al-Athir; Ibn al-Adim, Zubdat al-halab).')
AL_ZH = ('S184 C176（R4 a）。阿勒颇之阿尤布公国，萨拉丁之子扎希尔·加齐一系。名义起始：1186年（萨拉丁以阿勒颇授扎希尔为封地）。以1193年为始：时萨拉丁卒，扎希尔保阿勒颇，自有继承与军队，'
         '附阿夫达勒以抗阿齐兹与阿迪勒，围哈马（1201年），并自与安条克及罗姆订约（R4 a：成员自主行事，无论附从抑或对抗家族之首）。在阿齐兹·穆罕默德（1216—1236年，阿塔伯克图格里勒摄政）'
         '与纳西尔·优素福（1236年起，其祖母戴法可敦摄政至1242年）之下，阿勒颇未入萨利赫·阿尤布重统之叙利亚（1247年），并取霍姆斯（1248年）。马穆鲁克取埃及（1250年）后，纳西尔·优素福得叙利亚阿尤布诸王公之拥戴取大马士革，'
         '进攻埃及（库拉，1251年），1253年之约确认其为穆斯林叙利亚之主（S201 D1 a：其叙利亚苏丹国为本政权之末阶段）。1260年旭烈兀屠阿勒颇（1260年1月）而终；纳西尔·优素福出奔，被擒，死于囚中'
         '（大英百科全书：王朝在叙利亚部分地区延续至1260年）。' + T_A[1] + '1193年（伊本·沙达德；伊本·艾西尔；伊本·阿迪姆《阿勒颇史精华》）。')
ALE = add('ale', {'qualifier_en': 'Aleppo', 'qualifier_zh': '阿勒颇', 'present_day_codes': 'SYR;TUR', 'enwiki': LST, 'wikidata': 'Q6563085',
                  'founder_en': 'az-Zahir Ghazi', 'founder_zh': '扎希尔·加齐'},
          [SP(1193, 1260, 'enwiki;' + IAYY + ';' + BAYY, AL_EN, AL_ZH)],
          [P(1193, 1216, 'Az-Zahir Ghazi', '扎希尔·加齐',
             'From Saladin\'s death (1193): the wars of succession, the siege of Hama (1201), the treaties with Antioch and Rum, until az-Zahir\'s death (1216).',
             '自萨拉丁卒（1193年）起：继承之战，围哈马（1201年），与安条克及罗姆之约，至扎希尔卒（1216年）止。'),
           P(1216, 1236, 'Al-Aziz Muhammad', '阿齐兹·穆罕默德',
             'From az-Zahir\'s death (1216): the regency of Tughril, al-Aziz\'s own rule from 1231, the alliance against al-Kamil (1236), until al-Aziz\'s death (1236).',
             '自扎希尔卒（1216年）起：图格里勒摄政，1231年起阿齐兹亲政，抗卡米勒之同盟（1236年），至阿齐兹卒（1236年）止。'),
           P(1236, 1250, 'An-Nasir Yusuf at Aleppo', '阿勒颇之纳西尔·优素福',
             'From an-Nasir Yusuf\'s accession (1236): Dayfa Khatun\'s regency, the Khwarazmian wars, Homs taken (1248), until he took Damascus (1250).',
             '自纳西尔·优素福即位（1236年）起：戴法可敦摄政，花剌子模之战，取霍姆斯（1248年），至其取大马士革（1250年）止。'),
           P(1250, 1260, 'The Syrian sultanate of an-Nasir Yusuf', '纳西尔·优素福之叙利亚苏丹国',
             'From the taking of Damascus (1250): al-Kura (1251), the treaty of 1253, Kerak\'s break (1257), until the Mongols sacked Aleppo (1260).',
             '自取大马士革（1250年）起：库拉（1251年），1253年之约，卡拉克分离（1257年），至蒙古屠阿勒颇（1260年）止。')],
          'enwiki;' + IAYY, TAG[0] + 'S184 C176 (R4 a)')

# --- Ayyubid Hama (S184 C175; D2 a)
HA_EN = ('S184 C175 (R4 a; S201 D2 a). The Ayyubid principality of Hama, the line of Taqi al-Din Umar, son of Saladin\'s brother Shahanshah. Nominal start: 1178 (Saladin '
         'gave Hama to Taqi al-Din). Taqi al-Din\'s son al-Mansur Muhammad was confirmed by Saladin (1191); starts in 1193, when on Saladin\'s death the line kept its own '
         'succession and army and acted on its own: al-Mansur took Baarin (1199), changed sides to al-Adil, withstood az-Zahir\'s siege (1201) and with Homs and Baalbek beat '
         'the Hospitallers of Krak (1203). An-Nasir Qilij Arslan seized the throne from his brother (1221); al-Kamil restored al-Muzaffar Mahmud (1229), a choice among the house '
         '(investiture), and Hama fought Homs over Salamiyah. Ends in 1260, when al-Mansur Muhammad II submitted to Hülegü, who sent a Persian viceregent to Hama (S201 D2 a). '
         'Qutuz restored al-Mansur after Ain Jalut, and his line ruled Hama as Mamluk vassals without wars or treaties of their own (V3): al-Mansur to 1284, al-Muzaffar Mahmud III '
         'to 1299, then Mamluk governors, and from 1310 Abu\'l-Fida, whom al-Nasir Muhammad made sultan of Hama (1320) (Britannica), and his son al-Afdal Muhammad. Nominal end: '
         '1341 (al-Afdal Muhammad was deposed and Hama placed under Mamluk governors). ' + T_A[0] + '1193 (Ibn Shaddad; Ibn al-Athir; Abu\'l-Fida, al-Mukhtasar).')
HA_ZH = ('S184 C175（R4 a；S201 D2 a）。哈马之阿尤布公国，萨拉丁之兄沙汗沙之子塔基丁·欧麦尔一系。名义起始：1178年（萨拉丁以哈马授塔基丁）。塔基丁之子曼苏尔·穆罕默德得萨拉丁确认（1191年）；'
         '以1193年为始：时萨拉丁卒，此系自有继承与军队并自主行事：曼苏尔取巴林（1199年），转附阿迪勒，抵御扎希尔之围（1201年），并与霍姆斯及巴勒贝克共败骑士堡之医院骑士团（1203年）。'
         '纳西尔·基利杰·阿尔斯兰自其兄手中夺位（1221年）；卡米勒复立穆扎法尔·马哈茂德（1229年），属于家族中择立（册封），哈马与霍姆斯争萨拉米耶。'
         '1260年曼苏尔·穆罕默德二世降于旭烈兀，后者遣一波斯副王至哈马，至此而终（S201 D2 a）。艾因贾鲁特之战后忽秃斯复立曼苏尔，其一系作为马穆鲁克附庸治哈马，无自主之战事与条约（V3）：'
         '曼苏尔至1284年，穆扎法尔·马哈茂德三世至1299年，继而马穆鲁克总督，1310年起阿布·菲达，纳西尔·穆罕默德封其为哈马苏丹（1320年）（大英百科全书），及其子阿夫达勒·穆罕默德。'
         '名义终止：1341年（阿夫达勒·穆罕默德被废，哈马改由马穆鲁克总督治理）。' + T_A[1] + '1193年（伊本·沙达德；伊本·艾西尔；阿布·菲达《人类史纲》）。')
HAM = add('ham', {'qualifier_en': 'Hama', 'qualifier_zh': '哈马', 'present_day_codes': 'SYR', 'enwiki': LST, 'wikidata': 'Q6563085',
                  'founder_en': 'Taqi al-Din Umar', 'founder_zh': '塔基丁·欧麦尔'},
          [SP(1193, 1260, 'enwiki;' + IAYY + ';' + BAYY + ';' + BABF, HA_EN, HA_ZH)],
          [P(1193, 1229, 'Al-Mansur Muhammad and Qilij Arslan', '曼苏尔·穆罕默德与基利杰·阿尔斯兰',
             'From Saladin\'s death (1193): Baarin (1199), az-Zahir\'s siege (1201), the Hospitaller wars (1203), Qilij Arslan\'s seizure (1221), until al-Kamil\'s siege of Hama (1229).',
             '自萨拉丁卒（1193年）起：巴林（1199年），扎希尔之围（1201年），与医院骑士团之战（1203年），基利杰·阿尔斯兰夺位（1221年），至卡米勒围哈马（1229年）止。'),
           P(1229, 1260, 'Al-Muzaffar Mahmud II and al-Mansur Muhammad II', '穆扎法尔·马哈茂德二世与曼苏尔·穆罕默德二世',
             'From al-Muzaffar\'s restoration (1229): the quarrel with Homs over Salamiyah, the boy al-Mansur II (1244), the war with the Mamluks (1250–1253), until the submission to Hülegü (1260).',
             '自穆扎法尔复位（1229年）起：与霍姆斯争萨拉米耶，幼主曼苏尔二世（1244年），与马穆鲁克之战（1250—1253年），至降于旭烈兀（1260年）止。')],
          'enwiki;' + IAYY, TAG[0] + 'S184 C175 (R4 a; D2 a)')

# --- Ayyubid Homs (S184 C177; D3 a)
HO_EN = ('S184 C177 (R4 a; S201 D3 a). The Ayyubid principality of Homs, the line of Shirkuh, Saladin\'s uncle, with Palmyra and al-Rahba. Nominal start: 1179 (Saladin gave '
         'Homs to Shirkuh\'s son Nasir al-Din Muhammad). Al-Mujahid Shirkuh II succeeded his father as a boy (1186); starts in 1193, when on Saladin\'s death the line kept its own '
         'succession and army and made war on its own account: with Hama and Baalbek against Tripoli and the Hospitallers (1197, 1203, the victory at Afnun 1229/30), against Hama '
         'over Salamiyah, and in the coalitions for and against Cairo. Al-Mansur Ibrahim (1240–1246) commanded the allied Ayyubid and Seljuk army against the Khwarazmians (Edessa '
         '1241), fought at La Forbie with Damascus and the Franks (1244) and destroyed the Khwarazmians near Homs (1246). Ends in 1248, when an-Nasir Yusuf of Aleppo took Homs '
         'from the young al-Ashraf Musa, who kept Palmyra and Tell Bashir. Nominal end: 1263 (al-Ashraf Musa held Homs again under Hülegü and then as a Mamluk vassal, 1260–1262/63, '
         'until Baybars annexed it). ' + T_A[0] + '1193 (Ibn al-Athir; Abu Shama; Ibn Wasil).')
HO_ZH = ('S184 C177（R4 a；S201 D3 a）。霍姆斯之阿尤布公国，萨拉丁之叔谢尔库赫一系，兼有巴尔米拉与拉赫巴。名义起始：1179年（萨拉丁以霍姆斯授谢尔库赫之子纳西尔丁·穆罕默德）。'
         '穆贾希德·谢尔库赫二世幼年继父位（1186年）；以1193年为始：时萨拉丁卒，此系自有继承与军队并自主作战：与哈马及巴勒贝克攻的黎波里与医院骑士团（1197、1203年，1229/30年阿夫农之捷），'
         '与哈马争萨拉米耶，并参与附从或对抗开罗之联盟。曼苏尔·易卜拉欣（1240—1246年）统阿尤布与塞尔柱联军抗花剌子模人（埃德萨，1241年），与大马士革及法兰克人同战于拉佛比（1244年），'
         '并于霍姆斯附近歼花剌子模人（1246年）。1248年阿勒颇之纳西尔·优素福自幼主阿什拉夫·穆萨手中取霍姆斯而终，后者保巴尔米拉与泰勒巴希尔。'
         '名义终止：1263年（阿什拉夫·穆萨于1260—1262/63年先在旭烈兀下、后作为马穆鲁克附庸复据霍姆斯，至拜巴尔斯吞并之）。' + T_A[1] + '1193年（伊本·艾西尔；阿布·沙马；伊本·瓦绥勒）。')
HOM = add('hom', {'qualifier_en': 'Homs', 'qualifier_zh': '霍姆斯', 'present_day_codes': 'SYR', 'enwiki': LST, 'wikidata': 'Q6563085',
                  'founder_en': 'Nasir al-Din Muhammad', 'founder_zh': '纳西尔丁·穆罕默德'},
          [SP(1193, 1248, 'enwiki;' + IAYY, HO_EN, HO_ZH)],
          [P(1193, 1240, 'Al-Mujahid Shirkuh II', '穆贾希德·谢尔库赫二世',
             'From Saladin\'s death (1193): the wars with Tripoli and the Hospitallers, Salamiyah and the quarrel with Hama, the Tell al-Ajul settlement (1229), until al-Mujahid\'s death (1240).',
             '自萨拉丁卒（1193年）起：与的黎波里及医院骑士团之战，萨拉米耶与哈马之争，泰勒阿朱勒之议（1229年），至穆贾希德卒（1240年）止。'),
           P(1240, 1248, 'Al-Mansur Ibrahim and al-Ashraf Musa', '曼苏尔·易卜拉欣与阿什拉夫·穆萨',
             'From al-Mansur Ibrahim\'s accession (1240): the Khwarazmian wars, La Forbie (1244), the victory near Homs (1246), al-Ashraf Musa, until Aleppo took Homs (1248).',
             '自曼苏尔·易卜拉欣即位（1240年）起：花剌子模之战，拉佛比（1244年），霍姆斯附近之捷（1246年），阿什拉夫·穆萨，至阿勒颇取霍姆斯（1248年）止。')],
          'enwiki;' + IAYY, TAG[0] + 'S184 C177 (R4 a; D3 a)')

# --- The line of al-Mu'azzam at Damascus and Kerak (S184 C177; D4 a)
DK_EN = ('S184 C177 (R4 a; S201 D4 a). The Ayyubid principality of al-Mu\'azzam Isa, son of al-Adil, and his son an-Nasir Dawud, at Damascus and then at Kerak. Nominal start: '
         '1200 (al-Adil installed al-Mu\'azzam as governor of Damascus; enwiki 1198 or 1200). Starts in 1218, when on al-Adil\'s death al-Mu\'azzam ruled Syria in his own name; '
         'he besieged Hama (1223), allied with Gökböri of Erbil and the Khwarazmshah Jalal al-Din against al-Kamil and al-Ashraf, attacked Homs (1226) and dismantled the walls '
         'of Jerusalem (Humphreys). His son an-Nasir Dawud succeeded (1227) but lost Damascus to al-Kamil and al-Ashraf after a siege (June 1229) and kept Kerak and Transjordan; '
         'from Kerak he took Jerusalem from the Franks (1239), held as-Salih Ayyub prisoner and made him sultan (1240), and allied in turn with Damascus and the Franks. Ends in '
         '1249, when, during his absence at Aleppo, his brothers handed Kerak to as-Salih Ayyub, who installed a governor. ' + T_A[0] + '1218 (Ibn al-Athir; Sibt ibn al-Jawzi; Ibn Wasil).')
DK_ZH = ('S184 C177（R4 a；S201 D4 a）。阿迪勒之子穆阿扎姆·伊萨及其子纳西尔·达乌德之阿尤布公国，先都大马士革，后都卡拉克。名义起始：1200年（阿迪勒任穆阿扎姆为大马士革总督；英文维基作1198或1200年）。'
         '以1218年为始：时阿迪勒卒，穆阿扎姆以己名统治叙利亚；其围哈马（1223年），联埃尔比勒之格克伯里与花剌子模沙扎兰丁以抗卡米勒与阿什拉夫，攻霍姆斯（1226年），并拆耶路撒冷城墙（汉弗莱斯）。'
         '其子纳西尔·达乌德继位（1227年），然经围城（1229年6月）失大马士革于卡米勒与阿什拉夫，保卡拉克与外约旦；其自卡拉克取耶路撒冷于法兰克人（1239年），囚萨利赫·阿尤布并立之为苏丹（1240年），'
         '又先后与大马士革及法兰克人结盟。1249年其往阿勒颇时，诸弟以卡拉克献萨利赫·阿尤布，后者置总督，至此而终。' + T_A[1] + '1218年（伊本·艾西尔；西卜特·伊本·焦齐；伊本·瓦绥勒）。')
DKR = add('dkr', {'qualifier_en': 'Damascus and Kerak', 'qualifier_zh': '大马士革与卡拉克', 'present_day_codes': 'SYR;JOR;ISR;PSE', 'enwiki': "Al-Mu'azzam Isa", 'wikidata': 'Q286553',
                  'founder_en': "al-Mu'azzam Isa", 'founder_zh': '穆阿扎姆·伊萨'},
          [SP(1218, 1249, 'enwiki;' + IAYY, DK_EN, DK_ZH)],
          [P(1218, 1229, 'Al-Mu\'azzam Isa at Damascus', '大马士革之穆阿扎姆·伊萨',
             'From al-Adil\'s death (1218): the Fifth Crusade, the siege of Hama (1223), the alliance with Jalal al-Din, an-Nasir Dawud (1227), until Damascus fell (1229).',
             '自阿迪勒卒（1218年）起：第五次十字军，围哈马（1223年），与扎兰丁之盟，纳西尔·达乌德（1227年），至大马士革陷落（1229年）止。'),
           P(1229, 1249, 'An-Nasir Dawud at Kerak', '卡拉克之纳西尔·达乌德',
             'From the loss of Damascus (1229): Jerusalem taken (1239), as-Salih Ayyub\'s captivity and release (1240), the alliances with Damascus and the Franks, the siege of Kerak (1246), until Kerak was handed over (1249).',
             '自失大马士革（1229年）起：取耶路撒冷（1239年），萨利赫·阿尤布之囚与释（1240年），与大马士革及法兰克人之盟，卡拉克之围（1246年），至卡拉克被献（1249年）止。')],
          'enwiki;' + IAYY, TAG[0] + 'S184 C177 (R4 a; D4 a)')

# --- Ayyubids of Hisn Kayfa (S184 C180; D6 a)
HK_EN = ('S184 C180 (R4 a, R5; S201 D6 a). The Ayyubid principality of Hisn Kayfa on the Tigris, the line of as-Salih Ayyub\'s son Turanshah, remembered as the last remnant '
         'of the Ayyubid state and listed in the second part of the Sharafnama. Nominal start: 1232 (al-Kamil installed as-Salih Ayyub at Hisn Kayfa and Amid). Turanshah held '
         'it for his father from 1239; starts in 1250, when Turanshah\'s son al-Muwahhid Abd Allah, who succeeded on his father\'s departure for Egypt (1249), ruled on his own '
         'after Turanshah\'s murder ended the sultanate. Al-Muwahhid submitted to Hülegü about 1260 and was banished to the Ilkhanid court after dealing with Baybars (1267–c. 1274); '
         'Hisn Kayfa stayed a vassal state with its own succession, as Artuqid Mardin did (enwiki "Hasankeyf"): the overlordships of the Ilkhans, the Qara Qoyunlu, Timur and the '
         'Aq Qoyunlu are relations. After the Ilkhanate broke up the emirs beat the Artuqids (1334) and took Siirt and Mayyafariqin. Ends its first span in 1462, when Uzun Hasan '
         'took Hisn Kayfa after a six-month siege (Iranica: Hisn Kayfa until 866/1462). The 14th- and 15th-century reigns differ between the lists (Lane-Poole, Meinecke and the '
         'Sharafnama), so those rows are disputed. ' + T_A[0] + '1250 (Ibn Shaddad, al-A\'laq al-khatira; coins of al-Muwahhid).')
HK_ZH = ('S184 C180（R4 a，R5；S201 D6 a）。底格里斯河畔希斯恩凯法之阿尤布公国，萨利赫·阿尤布之子图兰沙一系，被视为阿尤布国之最后遗存，列于《谢雷夫书》第二部。'
         '名义起始：1232年（卡米勒以萨利赫·阿尤布镇希斯恩凯法与阿米德）。图兰沙自1239年为其父据之；以1250年为始：时图兰沙之子穆瓦希德·阿卜杜拉于其父赴埃及时（1249年）继位，图兰沙遇弑、苏丹国终结后自主统治。'
         '穆瓦希德约1260年降于旭烈兀，因与拜巴尔斯往来被流放至伊利汗宫廷（1267—约1274年）；希斯恩凯法如阿尔图格家之马尔丁，仍为自有继承之附庸国（英文维基“哈桑凯伊夫”）：'
         '伊利汗、黑羊王朝、帖木儿与白羊王朝之宗主权作关系处理。伊利汗国瓦解后诸埃米尔败阿尔图格家（1334年），取锡尔特与马亚法里金。'
         '第一时段于1462年乌宗·哈桑围城六月取希斯恩凯法而终（伊朗百科全书：希斯恩凯法至866年/1462年）。14、15世纪诸王之在位年代各表（莱恩-普尔、迈内克与《谢雷夫书》）不一，故此类记录标为有争议。'
         + T_A[1] + '1250年（伊本·沙达德《要事珍闻》；穆瓦希德之钱币）。')
HK2_EN = ('After a gap (1462–1482: Uzun Hasan held Hisn Kayfa and gave it to his son Zeynel), Khalil, brother of the last emir, returned from Syria with the Shirwi and other '
          'tribes, took Hisn Kayfa and Siirt from the Aq Qoyunlu and ruled with full independence (enwiki "Emirate of Hasankeyf", after the Sharafnama): the same house within '
          '25 years (§3.3). Shah Ismail I imprisoned Khalil and the Qizilbash held the emirate for some years (dates uncertain); Khalil escaped at Chaldiran (1514) and recovered '
          'it, and the house struck coins and had the khutba read in its name (the Sharafnama, part two). Ends in 1524, when after Khalil\'s death the quarrels of his sons led to '
          'the surrender of Hisn Kayfa to Husrev Pasha, the Ottoman governor of Diyarbakır.')
HK2_ZH = ('经中断（1462—1482年：乌宗·哈桑据希斯恩凯法，授其子泽内尔）后，末代埃米尔之弟哈利勒自叙利亚携希尔维等部落归来，自白羊王朝手中取希斯恩凯法与锡尔特，完全自主统治'
          '（英文维基“哈桑凯伊夫酋长国”，据《谢雷夫书》）：二十五年内之同一王室（§3.3）。沙阿伊斯玛仪一世囚哈利勒，红头军据其国数年（年代不详）；哈利勒于查尔迪兰之役（1514年）脱逃并收复之，'
          '其家以己名铸币、诵呼图白（《谢雷夫书》第二部）。1524年哈利勒卒后诸子相争，希斯恩凯法降于奥斯曼迪亚巴克尔总督胡斯雷夫帕夏，至此而终。')
HKF = add('hkf', {'qualifier_en': 'Hisn Kayfa', 'qualifier_zh': '希斯恩凯法', 'present_day_codes': 'TUR', 'enwiki': 'Emirate of Hasankeyf', 'wikidata': 'Q95158820',
                  'founder_en': "al-Muwahhid Abd Allah", 'founder_zh': '穆瓦希德·阿卜杜拉'},
          [SP(1250, 1462, 'enwiki;' + IAYY, HK_EN, HK_ZH, cert='probable'),
           SP(1482, 1524, 'enwiki', HK2_EN, HK2_ZH, cert='disputed', sp='circa', ep='exact', tag=False)],
          [P(1250, 1335, 'Al-Muwahhid and the Ilkhanid vassals', '穆瓦希德与伊利汗之附庸',
             'From al-Muwahhid\'s own rule (1250): the Mongol submission, his banishment (1267–c. 1274), al-Kamil Ahmad I, until the Ilkhanate broke up (1335).',
             '自穆瓦希德自主统治（1250年）起：降附蒙古，其被流放（1267—约1274年），卡米勒·艾哈迈德一世，至伊利汗国瓦解（1335年）止。'),
           P(1335, 1462, 'The emirs of Hisn Kayfa and Siirt', '希斯恩凯法与锡尔特诸埃米尔',
             'From the Ilkhanate\'s collapse (1335): the victory over the Artuqids, Siirt and Mayyafariqin, the Qara Qoyunlu and Timur, Sulayman\'s long reign, until Uzun Hasan took Hisn Kayfa (1462).',
             '自伊利汗国瓦解（1335年）起：胜阿尔图格家，锡尔特与马亚法里金，黑羊王朝与帖木儿，苏莱曼之长期统治，至乌宗·哈桑取希斯恩凯法（1462年）止。'),
           P(1482, 1524, 'The restored emirate', '复国之酋长国',
             'From Khalil\'s return (c. 1482): independence from the Aq Qoyunlu, the Safavid captivity, Chaldiran (1514), until the surrender to the Ottomans (1524).',
             '自哈利勒归来（约1482年）起：脱离白羊王朝而自立，萨法维之囚，查尔迪兰（1514年），至降于奥斯曼（1524年）止。')],
          'enwiki;' + IAYY, TAG[0] + 'S184 C180 (R4 a; D6 a)')

# --- Kerak under al-Mughith (S184 C177; D5 a)
KE_EN = ('S184 C177 (R4 a; S201 D5 a). The Ayyubid principality of Kerak under al-Mughith Umar, son of al-Adil II. Kerak had passed to as-Salih Ayyub\'s governor (1249); starts '
         'in 1250, when after the Mamluk coup in Cairo the governor released al-Mughith, held prisoner at Kerak, and proclaimed him lord of Kerak and Shawbak, independent of both '
         'Cairo and an-Nasir Yusuf\'s Syria. Al-Mughith sheltered dissidents from Cairo and Damascus, took the Bahri mamluks under Baybars into his service, had himself named in '
         'the khutba at Jerusalem (1257), shared out Palestine and Transjordan among them and twice invaded Egypt (1257, 1258), both times beaten. Ends in 1263, when Baybars lured '
         'him to his camp, seized Kerak and had him executed for having sided with the Mongols. ' + T_A[0] + '1250 (Ibn Wasil; al-Maqrizi; Ibn Abd al-Zahir).')
KE_ZH = ('S184 C177（R4 a；S201 D5 a）。阿迪勒二世之子穆吉斯·欧麦尔治下之卡拉克阿尤布公国。卡拉克已归萨利赫·阿尤布之总督（1249年）；以1250年为始：时开罗马穆鲁克政变后，总督释被囚于卡拉克之穆吉斯，'
         '奉为卡拉克与绍巴克之主，既不从开罗，亦不从纳西尔·优素福之叙利亚。穆吉斯庇护开罗与大马士革之异见者，收拜巴尔斯所率之伯海里马穆鲁克，于耶路撒冷之呼图白中称其名（1257年），以巴勒斯坦与外约旦分予之，'
         '两度进攻埃及（1257、1258年），皆败。1263年拜巴尔斯诱其至营，取卡拉克，以其曾附蒙古而处死之，至此而终。' + T_A[1] + '1250年（伊本·瓦绥勒；麦格里齐；伊本·阿卜杜·扎希尔）。')
KER = add('ker', {'qualifier_en': 'Kerak', 'qualifier_zh': '卡拉克', 'present_day_codes': 'JOR', 'enwiki': LST, 'wikidata': 'Q6563085',
                  'founder_en': 'al-Mughith Umar', 'founder_zh': '穆吉斯·欧麦尔'},
          [SP(1250, 1263, 'enwiki', KE_EN, KE_ZH)],
          [P(1250, 1263, 'Al-Mughith Umar', '穆吉斯·欧麦尔',
             'The whole polity: from al-Mughith\'s proclamation (1250): the haven for dissidents, the Bahri mamluks, the invasions of Egypt (1257–1258), until Baybars took Kerak (1263).',
             '整个政权：自穆吉斯被拥立（1250年）起：异见者之庇护所，伯海里马穆鲁克，进攻埃及（1257—1258年），至拜巴尔斯取卡拉克（1263年）止。')],
          'enwiki', TAG[0] + 'S184 C177 (R4 a; D5 a: Kerak)')

# --- Ayyubid Mayyafariqin (S184 C177; D5 a)
MY_EN = ('S184 C177 (R4 a; S201 D5 a). The Ayyubid principality of Mayyafariqin, the line of al-Muzaffar Ghazi, son of al-Adil. Nominal start: 1220 (al-Ashraf exchanged '
         'Mayyafariqin and Ahlat for Ghazi\'s Edessa and Saruj; Ghazi then served the heads of the house in their campaigns). His son al-Kamil Muhammad succeeded him (1247); starts '
         'in 1250, when with the sultanate gone al-Kamil Muhammad conducted his own diplomacy: he sent his brother to Batu and went himself to Möngke at Karakorum (1253) to keep '
         'his autonomy, and sent troops to help the caliph at Baghdad (1258). Ends in 1260, when Mayyafariqin fell to Hülegü\'s army after a siege of nearly two years (7 April 1260) '
         'and al-Kamil Muhammad was killed. ' + T_A[0] + '1250 (Ibn Shaddad; Rashid al-Din; Bar Hebraeus).')
MY_ZH = ('S184 C177（R4 a；S201 D5 a）。马亚法里金之阿尤布公国，阿迪勒之子穆扎法尔·加齐一系。名义起始：1220年（阿什拉夫以马亚法里金与阿赫拉特易加齐之埃德萨与萨鲁季；加齐其后从家族之首出征）。'
         '其子卡米勒·穆罕默德继之（1247年）；以1250年为始：时苏丹国已亡，卡米勒·穆罕默德自主外交：遣其弟谒拔都，并亲赴哈拉和林谒蒙哥（1253年）以保自治，又遣兵援巴格达之哈里发（1258年）。'
         '1260年马亚法里金经近两年之围陷于旭烈兀之军（1260年4月7日），卡米勒·穆罕默德被杀，至此而终。' + T_A[1] + '1250年（伊本·沙达德；拉施特；巴尔·希伯来）。')
MAY = add('may', {'qualifier_en': 'Mayyafariqin', 'qualifier_zh': '马亚法里金', 'present_day_codes': 'TUR', 'enwiki': 'Al-Kamil Muhammad', 'wikidata': 'Q12191626',
                  'founder_en': 'al-Muzaffar Ghazi', 'founder_zh': '穆扎法尔·加齐'},
          [SP(1250, 1260, 'enwiki', MY_EN, MY_ZH)],
          [P(1250, 1260, 'Al-Kamil Muhammad', '卡米勒·穆罕默德',
             'The whole polity: from the end of the sultanate (1250): the embassies to Batu and Möngke (1252–1253), the troops for Baghdad (1258), until Mayyafariqin fell (1260).',
             '整个政权：自苏丹国终结（1250年）起：遣使拔都与蒙哥（1252—1253年），援巴格达之兵（1258年），至马亚法里金陷落（1260年）止。')],
          'enwiki', TAG[0] + 'S184 C177 (R4 a; D5 a: Mayyafariqin)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(ANT, 'official', 'Principatus Antiochenus', '安条克公国（拉丁名）', '', '', 'The Latin name', '拉丁文名'),
         (JER, 'alternative', 'Latin Kingdom of Jerusalem', '耶路撒冷拉丁王国', '', '', 'A common English name (Britannica)', '常见英文名（大英百科全书）'),
         (JER, 'historiographic', 'Kingdom of Acre', '阿卡王国', '1191', '1291', 'After the capital from 1191', '依1191年后之都城'),
         (CYP, 'alternative', 'Lusignan Cyprus', '吕西尼昂塞浦路斯', '', '', 'After the ruling house', '依统治王室'),
         (AYY, 'alternative', 'Ayyubid Sultanate', '阿尤布苏丹国', '', '', 'A common English name', '常见英文名'),
         (HKF, 'alternative', 'Emirate of Hasankeyf', '哈桑凯伊夫酋长国', '', '', 'The enwiki title', '英文维基条目名'),
         (DKR, 'alternative', "Ayyubids of Kerak", '卡拉克阿尤布家', '1229', '1249', 'After the seat from 1229', '依1229年后之驻地')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.malik', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
EM, ML, SU, PR, PRS, CT, CTS, KG, QN, LD, ADV, RG = ('title.emir', 'title.malik', 'title.sultan', 'title.prince', 'title.princess', 'title.count_bojue', 'title.countess',
                                                    'title.king', 'title.queen', 'title.lord_lingzhu', 'title.advocate_of_the_holy_sepulchre', 'title.regent_shezheng')

# --- Principality of Antioch (enwiki "Prince of Antioch"; Britannica)
LA = ('enwiki "Prince of Antioch"', '英文维基“安条克亲王”')
for rid, en, zh, s, e, tt, role, sp, ep, alt, altz, xe, xz in [
        ('R008230', 'Bohemond I', '博希蒙德一世', 1098, 1111, PR, 'monarch', 'exact', 'exact', 'Bohemond of Taranto', '塔兰托的博希蒙德',
         'son of Robert Guiscard; held Antioch from June 1098; a Danishmendid captive 1100–1103; in the West from 1104; died at Bari (3 March 1111)', '罗贝尔·吉斯卡尔之子；1098年6月起据安条克；1100—1103年为达尼什曼德家所囚；1104年起在西方；卒于巴里（1111年3月3日）'),
        ('R008231', 'Tancred', '坦克雷德', 1100, 1112, RG, 'regent', 'exact', 'exact', 'Tancred of Hauteville', '欧特维尔的坦克雷德',
         'nephew of Bohemond I; regent 1100–1103 and 1104–1112 (Britannica: 1104–12), with a break while Bohemond was free in the East', '博希蒙德一世之甥；1100—1103与1104—1112年摄政（大英百科全书：1104—12年），博希蒙德获释留东方期间中断'),
        ('R008232', 'Roger of Salerno', '萨莱诺的罗杰', 1112, 1119, RG, 'regent', 'exact', 'exact', '', '',
         'nephew of Tancred; regent for Bohemond II; killed at Ager Sanguinis (28 June 1119)', '坦克雷德之甥；为博希蒙德二世摄政；战死于血地之战（1119年6月28日）'),
        ('R008233', 'Bohemond II', '博希蒙德二世', 1111, 1130, PR, 'monarch', 'exact', 'exact', '', '',
         'son of Bohemond I; prince from 1111 under regents, in Antioch from 1126; killed in Cilicia (February 1130)', '博希蒙德一世之子；1111年起在摄政下为亲王，1126年抵安条克；战死于奇里乞亚（1130年2月）'),
        ('R008234', 'Constance', '康斯坦斯', 1130, 1163, PRS, 'monarch', 'exact', 'exact', '', '',
         'daughter of Bohemond II; ruled with her husbands Raymond (1136–1149) and Raynald (1153–1160); deposed in favour of her son (1163)', '博希蒙德二世之女；与其夫雷蒙（1136—1149年）与雷诺（1153—1160年）共治；被废，传位其子（1163年）'),
        ('R008235', 'Raymond of Poitiers', '普瓦捷的雷蒙', 1136, 1149, PR, 'monarch', 'exact', 'exact', '', '',
         'son of William IX of Aquitaine; prince by marriage to Constance; killed at Inab (29 June 1149)', '阿基坦之威廉九世之子；以娶康斯坦斯为亲王；战死于伊纳卜（1149年6月29日）'),
        ('R008236', 'Raynald of Châtillon', '沙蒂永的雷诺', 1153, 1160, PR, 'monarch', 'exact', 'exact', '', '',
         'prince by marriage to Constance; captured by Nur al-Din\'s men (1160) and held until 1176; killed after Hattin (1187)', '以娶康斯坦斯为亲王；为努尔丁之部所擒（1160年），囚至1176年；哈丁之战后被杀（1187年）'),
        ('R008237', 'Bohemond III', '博希蒙德三世', 1163, 1201, PR, 'monarch', 'exact', 'exact', '', '',
         'son of Raymond and Constance; captured at Harim (1164) and ransomed (1165); obtained guarantees from Saladin (1187)', '雷蒙与康斯坦斯之子；于哈里姆被擒（1164年），赎回（1165年）；自萨拉丁处得保全之约（1187年）'),
        ('R008238', 'Bohemond IV', '博希蒙德四世', 1201, 1216, PR, 'monarch', 'exact', 'exact', '', '',
         'son of Bohemond III and count of Tripoli; first reign, contested by Raymond-Roupen; also numbered Bohemond I as count of Tripoli', '博希蒙德三世之子，的黎波里伯爵；第一次在位，与雷蒙-鲁本相争；作为的黎波里伯爵亦称博希蒙德一世'),
        ('R008239', 'Raymond-Roupen', '雷蒙-鲁本', 1216, 1219, PR, 'monarch', 'exact', 'exact', '', '',
         'grandson of Bohemond III, backed by his great-uncle Leo of Armenia; expelled (1219)', '博希蒙德三世之孙，得其叔祖亚美尼亚之利翁支持；被逐（1219年）'),
        ('R008240', 'Bohemond IV', '博希蒙德四世', 1219, 1233, PR, 'monarch', 'exact', 'exact', '', '', 'second reign; died March 1233', '第二次在位；1233年3月卒'),
        ('R008241', 'Bohemond V', '博希蒙德五世', 1233, 1252, PR, 'monarch', 'exact', 'exact', '', '', 'son of Bohemond IV; also count of Tripoli (Bohemond II)', '博希蒙德四世之子；兼的黎波里伯爵（博希蒙德二世）'),
        ('R008242', 'Bohemond VI', '博希蒙德六世', 1252, 1268, PR, 'monarch', 'exact', 'exact', '', '',
         'son of Bohemond V; submitted to Hülegü (1260); lost Antioch to Baybars (1268) and kept the title at Tripoli until his death (1275)', '博希蒙德五世之子；降于旭烈兀（1260年）；安条克失于拜巴尔斯（1268年），于的黎波里保其称号至卒（1275年）')]:
    R(ANT, rid, en, zh, s, e, tt, role, sp=sp, ep=ep, lst=LA, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BANT)
for en, zh, s, e, xe, xz in (('Baldwin II of Jerusalem', '耶路撒冷之鲍德温二世', 1119, 1126, 'regent after Ager Sanguinis until Bohemond II arrived (and again 1130–1131)', '血地之战后摄政至博希蒙德二世抵达（1130—1131年再摄政）'),
                             ('Baldwin II of Jerusalem', '耶路撒冷之鲍德温二世', 1130, 1131, 'regent for Constance until his death', '为康斯坦斯摄政至卒'),
                             ('Fulk of Jerusalem', '耶路撒冷之富尔克', 1131, 1136, 'regent for Constance until her marriage', '为康斯坦斯摄政至其成婚'),
                             ('Baldwin III of Jerusalem', '耶路撒冷之鲍德温三世', 1149, 1153, 'regent for the widowed Constance', '为孀居之康斯坦斯摄政'),
                             ('Aimery of Limoges', '利摩日的艾默里', 1160, 1163, 'Latin patriarch, regent after Raynald\'s capture', '拉丁宗主教，雷诺被擒后摄政'),
                             ('Raymond IV of Tripoli', '的黎波里之雷蒙四世', 1193, 1194, 'eldest son of Bohemond III, regent while his father was a captive of Leo of Armenia', '博希蒙德三世之长子，其父为亚美尼亚之利翁所囚期间摄政')):
    R(ANT, None, en, zh, s, e, RG, role='regent', lst=LA, x_en=xe, x_zh=xz, src='enwiki;' + BANT)

# --- Kingdom of Jerusalem (enwiki "Monarch of Jerusalem"; Britannica)
LJ = ('enwiki "Monarch of Jerusalem"', '英文维基“耶路撒冷君主”')
for rid, en, zh, s, e, tt, sp, ep, cert, alt, altz, xe, xz in [
        ('R008243', 'Godfrey of Bouillon', '布永的戈弗雷', 1099, 1100, ADV, 'exact', 'exact', 'certain', '', '',
         'elected ruler (22 July 1099) with the title Advocate of the Holy Sepulchre; died 18 July 1100', '被推为主（1099年7月22日），号圣墓守护者；1100年7月18日卒'),
        ('R008244', 'Baldwin I', '鲍德温一世', 1100, 1118, KG, 'exact', 'exact', 'certain', '', '', 'brother of Godfrey, formerly count of Edessa; the first crowned king (25 December 1100); died 2 April 1118',
         '戈弗雷之弟，前埃德萨伯爵；首位加冕之王（1100年12月25日）；1118年4月2日卒'),
        ('R008245', 'Baldwin II', '鲍德温二世', 1118, 1131, KG, 'exact', 'exact', 'certain', '', '', 'cousin of Baldwin I, of the house of Rethel; captured by Balak (1123–1124); died 21 August 1131',
         '鲍德温一世之堂亲，勒泰勒家；为巴拉克所擒（1123—1124年）；1131年8月21日卒'),
        ('R008246', 'Fulk', '富尔克', 1131, 1143, KG, 'exact', 'exact', 'certain', 'Fulk of Anjou', '安茹的富尔克', 'count of Anjou, king with his wife Melisende; died 13 November 1143', '安茹伯爵，与其妻梅利桑德共为君主；1143年11月13日卒'),
        ('R008247', 'Melisende', '梅利桑德', 1131, 1152, QN, 'exact', 'exact', 'certain', '', '', 'daughter of Baldwin II; queen with Fulk and then with her son Baldwin III until he took the government (1152)',
         '鲍德温二世之女；先与富尔克、后与其子鲍德温三世共治，至后者亲政（1152年）'),
        ('R008248', 'Baldwin III', '鲍德温三世', 1143, 1163, KG, 'exact', 'exact', 'certain', '', '', 'son of Fulk and Melisende; took Ascalon (1153); died 10 February 1163', '富尔克与梅利桑德之子；取阿什凯隆（1153年）；1163年2月10日卒'),
        ('R008249', 'Amalric I', '阿马尔里克一世', 1163, 1174, KG, 'exact', 'exact', 'certain', '', '', 'brother of Baldwin III; four invasions of Egypt (1163–1169); died 11 July 1174', '鲍德温三世之弟；四攻埃及（1163—1169年）；1174年7月11日卒'),
        ('R008250', 'Baldwin IV', '鲍德温四世', 1174, 1185, KG, 'exact', 'exact', 'certain', 'Baldwin the Leper', '麻风王鲍德温', 'son of Amalric; won at Montgisard (1177); died 16 March 1185', '阿马尔里克之子；胜于蒙吉萨（1177年）；1185年3月16日卒'),
        ('R008251', 'Baldwin V', '鲍德温五世', 1183, 1186, KG, 'exact', 'exact', 'certain', '', '', 'son of Sibylla; crowned co-king (1183), sole king from 1185 under Raymond III\'s regency; died August 1186',
         '西比拉之子；加冕为共治王（1183年），1185年起在雷蒙三世摄政下独为王；1186年8月卒'),
        ('R008252', 'Sibylla', '西比拉', 1186, 1190, QN, 'exact', 'exact', 'certain', '', '', 'daughter of Amalric; crowned 1186 and crowned her husband Guy; died at the siege of Acre (1190)', '阿马尔里克之女；1186年加冕，并为其夫居伊加冕；卒于阿卡之围（1190年）'),
        ('R008253', 'Guy of Lusignan', '吕西尼昂的居伊', 1186, 1192, KG, 'exact', 'exact', 'certain', '', '', 'king by marriage to Sibylla; captured at Hattin (1187); his claim set aside in 1192, when he acquired Cyprus',
         '以娶西比拉为王；于哈丁被擒（1187年）；1192年其王位之请被搁置，遂得塞浦路斯'),
        ('R008254', 'Conrad of Montferrat', '蒙费拉托的康拉德', 1192, 1192, KG, 'exact', 'exact', 'probable', '', '', 'husband of Isabella I (1190); chosen king in April 1192 and murdered by the Assassins (28 April 1192)',
         '伊莎贝拉一世之夫（1190年）；1192年4月被推为王，旋为阿萨辛派所刺（1192年4月28日）'),
        ('R008255', 'Henry of Champagne', '香槟的亨利', 1192, 1197, LD, 'exact', 'exact', 'certain', 'Henry II of Champagne', '香槟的亨利二世', 'husband of Isabella I; ruled without being crowned; died 10 September 1197', '伊莎贝拉一世之夫；未加冕而统治；1197年9月10日卒'),
        ('R008256', 'Isabella I', '伊莎贝拉一世', 1192, 1205, QN, 'exact', 'exact', 'certain', '', '', 'daughter of Amalric I; heiress from 1190, queen with Conrad, Henry and Aimery; died 1205',
         '阿马尔里克一世之女；1190年起为女继承人，先后与康拉德、亨利与阿马里克共治；1205年卒'),
        ('R008257', 'Aimery of Lusignan', '吕西尼昂的阿马里克', 1198, 1205, KG, 'exact', 'exact', 'certain', '', '', 'king of Cyprus, king of Jerusalem by marriage to Isabella I (January 1198); died 1 April 1205',
         '塞浦路斯王，以娶伊莎贝拉一世（1198年1月）为耶路撒冷王；1205年4月1日卒'),
        ('R008258', 'Maria of Montferrat', '蒙费拉托的玛丽亚', 1205, 1212, QN, 'exact', 'exact', 'certain', '', '', 'daughter of Conrad and Isabella I; under John of Ibelin\'s regency to 1210', '康拉德与伊莎贝拉一世之女；1210年前由伊贝林的约翰摄政'),
        ('R008259', 'John of Brienne', '布列讷的约翰', 1210, 1225, KG, 'exact', 'exact', 'certain', '', '', 'king by marriage to Maria (1210), then regent for his daughter Isabella II; later Latin co-emperor',
         '以娶玛丽亚为王（1210年），继为其女伊莎贝拉二世摄政；后为拉丁共治皇帝'),
        ('R008260', 'Isabella II', '伊莎贝拉二世', 1212, 1228, QN, 'exact', 'exact', 'certain', 'Yolande', '约兰德', 'daughter of John and Maria; married Frederick II (1225); died after Conrad II\'s birth (1228)', '约翰与玛丽亚之女；嫁腓特烈二世（1225年）；生康拉德二世后卒（1228年）'),
        ('R008261', 'Frederick II', '腓特烈二世', 1225, 1243, KG, 'exact', 'exact', 'certain', '', '', 'Holy Roman Emperor; king by marriage, then regent for his son Conrad; recovered Jerusalem by treaty (1229)',
         '神圣罗马皇帝；以婚姻为王，继为其子康拉德摄政；依约收复耶路撒冷（1229年）'),
        ('R008262', 'Conrad II', '康拉德二世', 1228, 1254, KG, 'exact', 'exact', 'certain', 'Conrad IV of Germany', '德意志之康拉德四世', 'son of Frederick II and Isabella II; never came to the East', '腓特烈二世与伊莎贝拉二世之子；从未东来'),
        ('R008263', 'Conrad III', '康拉德三世', 1254, 1268, KG, 'exact', 'exact', 'certain', 'Conradin', '康拉丁', 'son of Conrad II; executed by Charles of Anjou at Naples (1268)', '康拉德二世之子；为安茹的查理处死于那不勒斯（1268年）'),
        ('R008264', 'Hugh', '于格', 1268, 1284, KG, 'exact', 'exact', 'certain', 'Hugh III of Cyprus', '塞浦路斯之于格三世',
         'king of Cyprus, crowned king of Jerusalem at Tyre (1269); Charles of Anjou bought a rival claim (1277) and his bailli held Acre', '塞浦路斯王，于提尔加冕为耶路撒冷王（1269年）；安茹的查理购得另一继承权（1277年），其执政官据阿卡'),
        ('R008265', 'John II', '约翰二世', 1284, 1285, KG, 'exact', 'exact', 'certain', 'John I of Cyprus', '塞浦路斯之约翰一世', 'son of Hugh; died 20 May 1285', '于格之子；1285年5月20日卒'),
        ('R008266', 'Henry II', '亨利二世', 1285, 1291, KG, 'exact', 'exact', 'certain', 'Henry II of Cyprus', '塞浦路斯之亨利二世', 'son of Hugh; expelled Charles of Anjou\'s bailli (1286); king in title only after the fall of Acre (1291)',
         '于格之子；逐安茹的查理之执政官（1286年）；阿卡陷落（1291年）后仅存王号')]:
    R(JER, rid, en, zh, s, e, tt, sp=sp, ep=ep, cert=cert, lst=LJ, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BJER)
for en, zh, s, e, xe, xz in (('Eustace Grenier', '尤斯塔斯·格勒尼耶', 1123, 1123, 'constable, regent while Baldwin II was Balak\'s captive; died June 1123', '王室统帅，鲍德温二世为巴拉克所囚期间摄政；1123年6月卒'),
                             ('William of Bures', '比尔的威廉', 1123, 1124, 'prince of Galilee, regent until Baldwin II\'s release', '加利利亲王，摄政至鲍德温二世获释'),
                             ('Raymond III of Tripoli', '的黎波里之雷蒙三世', 1174, 1176, 'regent during Baldwin IV\'s minority', '鲍德温四世年幼时摄政'),
                             ('Guy of Lusignan', '吕西尼昂的居伊', 1182, 1184, 'bailli appointed by the sick Baldwin IV, removed by him', '患病之鲍德温四世所任之执政官，后为其所黜'),
                             ('Raymond III of Tripoli', '的黎波里之雷蒙三世', 1185, 1186, 'regent for Baldwin V', '为鲍德温五世摄政'),
                             ('John of Ibelin', '伊贝林的约翰', 1205, 1210, 'the Old Lord of Beirut, regent for Maria', '贝鲁特老领主，为玛丽亚摄政'),
                             ('Alice of Champagne', '香槟的阿利克斯', 1243, 1246, 'queen dowager of Cyprus, regent in Conrad II\'s absence', '塞浦路斯太后，康拉德二世不在时摄政'),
                             ('Henry I of Cyprus', '塞浦路斯之亨利一世', 1246, 1253, 'regent in Conrad II\'s absence', '康拉德二世不在时摄政'),
                             ('Plaisance of Antioch', '安条克的普莱桑斯', 1253, 1261, 'dowager queen of Cyprus, regent in Conrad III\'s absence', '塞浦路斯太后，康拉德三世不在时摄政'),
                             ('Isabella of Lusignan', '吕西尼昂的伊莎贝拉', 1261, 1264, 'daughter of Alice, regent', '阿利克斯之女，摄政'),
                             ('Hugh of Antioch', '安条克的于格', 1264, 1268, 'son of Isabella, regent until he took the crown himself', '伊莎贝拉之子，摄政至亲取王冠')):
    R(JER, None, en, zh, s, e, RG, role='regent', lst=LJ, x_en=xe, x_zh=xz, src='enwiki;' + BJER)

# --- County of Tripoli (enwiki "Count of Tripoli")
LT = ('enwiki "Count of Tripoli"', '英文维基“的黎波里伯爵”')
for rid, en, zh, s, e, tt, role, alt, altz, xe, xz in [
        ('R008455', 'Raymond I', '雷蒙一世', 1102, 1105, CT, 'monarch', 'Raymond IV of Toulouse', '图卢兹的雷蒙四世', 'Raymond of Saint-Gilles; took Tortosa (1102) and built Mount Pilgrim; died 28 February 1105',
         '圣吉勒的雷蒙；取托尔托萨（1102年），建朝圣者山城堡；1105年2月28日卒'),
        ('R008456', 'William Jordan', '威廉·乔丹', 1105, 1109, RG, 'regent', 'William II Jordan of Cerdanya', '塞尔达尼亚的威廉·乔丹二世',
         'cousin of Raymond, regent for Alfonso Jordan and leader of the siege; agreed a division with Bertrand (1109) and was killed soon after', '雷蒙之堂亲，为阿方索·乔丹摄政并统围城；与贝特朗议分其地（1109年），旋被杀'),
        ('R008457', 'Bertrand', '贝特朗', 1109, 1112, CT, 'monarch', '', '', 'son of Raymond; took Tripoli (12 July 1109) as Baldwin I\'s vassal', '雷蒙之子；以鲍德温一世附庸之身取的黎波里（1109年7月12日）'),
        ('R008458', 'Pons', '庞斯', 1112, 1137, CT, 'monarch', '', '', 'son of Bertrand; killed by the Damascenes (1137)', '贝特朗之子；为大马士革人所杀（1137年）'),
        ('R008459', 'Raymond II', '雷蒙二世', 1137, 1152, CT, 'monarch', '', '', 'son of Pons; the first Christian ruler killed by the Assassins (1152)', '庞斯之子；首位为阿萨辛派所刺之基督教君主（1152年）'),
        ('R008460', 'Raymond III', '雷蒙三世', 1152, 1187, CT, 'monarch', '', '', 'son of Raymond II; a captive in Aleppo 1164–1174; twice regent of Jerusalem; died after Hattin (1187)', '雷蒙二世之子；1164—1174年囚于阿勒颇；两度为耶路撒冷摄政；哈丁之战后卒（1187年）'),
        ('R008461', 'Raymond IV', '雷蒙四世', 1187, 1189, CT, 'monarch', '', '', 'eldest son of Bohemond III of Antioch, named heir by Raymond III', '安条克博希蒙德三世之长子，雷蒙三世立为继承人'),
        ('R008462', 'Bohemond I', '博希蒙德一世', 1189, 1233, CT, 'monarch', 'Bohemond IV of Antioch', '安条克之博希蒙德四世', 'son of Bohemond III; also prince of Antioch 1201–1216 and 1219–1233', '博希蒙德三世之子；1201—1216与1219—1233年兼安条克亲王'),
        ('R008463', 'Bohemond II', '博希蒙德二世', 1233, 1252, CT, 'monarch', 'Bohemond V of Antioch', '安条克之博希蒙德五世', 'son of Bohemond IV', '博希蒙德四世之子'),
        ('R008464', 'Bohemond III', '博希蒙德三世', 1252, 1275, CT, 'monarch', 'Bohemond VI of Antioch', '安条克之博希蒙德六世', 'son of Bohemond V; prince of Antioch until 1268', '博希蒙德五世之子；至1268年为安条克亲王'),
        ('R008465', 'Bohemond IV', '博希蒙德四世', 1275, 1287, CT, 'monarch', 'Bohemond VII of Antioch', '安条克之博希蒙德七世', 'son of Bohemond VI; under his mother Sibylla\'s regency at first; died 19 October 1287',
         '博希蒙德六世之子；初由其母西比拉摄政；1287年10月19日卒'),
        ('R008466', 'Lucia', '露西亚', 1287, 1289, CTS, 'monarch', '', '', 'sister of Bohemond VII; recognised by the commune and Genoa after a dispute (1288); Qalawun took Tripoli (1289)', '博希蒙德七世之妹；经争执后为公社与热那亚承认（1288年）；嘉拉温取的黎波里（1289年）')]:
    R(TRI, rid, en, zh, s, e, tt, role, lst=LT, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BCRU)
R(TRI, None, 'Alfonso Jordan', '阿方索·乔丹', 1105, 1109, CT, lst=LT, x_en='infant son of Raymond, count under William Jordan\'s regency; taken to Toulouse in 1109',
  x_zh='雷蒙之幼子，在威廉·乔丹摄政下为伯爵；1109年被携回图卢兹', src='enwiki;' + BCRU)

# --- Kingdom of Cyprus (enwiki "Kingdom of Cyprus", list of monarchs)
LC = ('enwiki "Kingdom of Cyprus" (list of monarchs)', '英文维基“塞浦路斯王国”（君主列表）')
for rid, en, zh, s, e, tt, sp, ep, xe, xz in [
        ('R009188', 'Guy of Lusignan', '吕西尼昂的居伊', 1192, 1194, LD, 'exact', 'exact', 'former king of Jerusalem; lord of Cyprus, never crowned there; died 18 July 1194', '前耶路撒冷王；塞浦路斯领主，未于此加冕；1194年7月18日卒'),
        ('R009189', 'Aimery', '阿马里克', 1197, 1205, KG, 'exact', 'exact', 'brother of Guy; crowned king with Henry VI\'s crown (1197); also king of Jerusalem from 1198; died 1 April 1205',
         '居伊之兄；以亨利六世所赐之冠加冕为王（1197年）；1198年起兼耶路撒冷王；1205年4月1日卒'),
        ('R009190', 'Hugh I', '于格一世', 1205, 1218, KG, 'exact', 'exact', 'son of Aimery; under Walter of Montbéliard\'s regency to 1210', '阿马里克之子；1210年前由蒙贝利亚尔的瓦尔特摄政'),
        ('R009191', 'Henry I', '亨利一世', 1218, 1253, KG, 'exact', 'exact', 'son of Hugh I, king as an infant under the Ibelin regents', '于格一世之子，幼年即位，伊贝林家摄政'),
        ('R009192', 'Hugh II', '于格二世', 1253, 1267, KG, 'exact', 'exact', 'son of Henry I; a minor under Plaisance and Hugh of Antioch; died December 1267', '亨利一世之子；年幼，由普莱桑斯与安条克的于格摄政；1267年12月卒'),
        ('R009193', 'Hugh III', '于格三世', 1267, 1284, KG, 'exact', 'exact', 'son of Henry of Antioch and Isabella of Cyprus; king of Jerusalem from 1268/69; died 24 March 1284', '安条克的亨利与塞浦路斯的伊莎贝拉之子；1268/69年起兼耶路撒冷王；1284年3月24日卒'),
        ('R009194', 'John I', '约翰一世', 1284, 1285, KG, 'exact', 'exact', 'son of Hugh III; died 20 May 1285', '于格三世之子；1285年5月20日卒'),
        ('R009195', 'Henry II', '亨利二世', 1285, 1306, KG, 'exact', 'exact', 'son of Hugh III; first reign, until his brother Amalric took the government (1306)', '于格三世之子；第一次在位，至其弟阿马里克夺政（1306年）'),
        ('R009196', 'Amalric of Tyre', '提尔的阿马里克', 1306, 1310, 'title.governor', 'exact', 'exact', 'brother of Henry II; ruled as governor after the barons deposed Henry; murdered (1310)', '亨利二世之弟；诸男爵废亨利后以总督之名统治；遇害（1310年）'),
        ('R009197', 'Henry II', '亨利二世', 1310, 1324, KG, 'exact', 'exact', 'restored after Amalric\'s murder; died 31 March 1324', '阿马里克遇害后复位；1324年3月31日卒'),
        ('R009198', 'Hugh IV', '于格四世', 1324, 1358, KG, 'exact', 'exact', 'nephew of Henry II; abdicated and died 1359', '亨利二世之侄；退位，1359年卒'),
        ('R009199', 'Peter I', '彼得一世', 1358, 1369, KG, 'exact', 'exact', 'son of Hugh IV; took Corycus and Antalya (1361), sacked Alexandria (1365); murdered 17 January 1369', '于格四世之子；取科里科斯与安塔利亚（1361年），劫亚历山大（1365年）；1369年1月17日遇害'),
        ('R009200', 'Peter II', '彼得二世', 1369, 1382, KG, 'exact', 'exact', 'son of Peter I; lost Famagusta to Genoa (1373)', '彼得一世之子；法马古斯塔失于热那亚（1373年）'),
        ('R009201', 'James I', '雅克一世', 1382, 1398, KG, 'exact', 'exact', 'son of Hugh IV; held captive in Genoa until 1385', '于格四世之子；1385年前被囚于热那亚'),
        ('R009202', 'Janus', '雅努斯', 1398, 1432, KG, 'exact', 'exact', 'son of James I; captured at Khirokitia (1426) and ransomed as a Mamluk tributary', '雅克一世之子；于希罗基蒂亚被擒（1426年），以向马穆鲁克纳贡赎回'),
        ('R009203', 'John II', '约翰二世', 1432, 1458, KG, 'exact', 'exact', 'son of Janus; died 28 July 1458', '雅努斯之子；1458年7月28日卒'),
        ('R009204', 'Charlotte', '夏洛特', 1458, 1464, QN, 'exact', 'exact', 'daughter of John II; lost the island to James II, holding Kyrenia until 1464', '约翰二世之女；岛失于雅克二世，保凯里尼亚至1464年'),
        ('R009205', 'Louis of Savoy', '萨伏依的路易', 1459, 1464, KG, 'exact', 'exact', 'husband of Charlotte, king from 7 October 1459', '夏洛特之夫，1459年10月7日起为王'),
        ('R009206', 'James II', '雅克二世', 1460, 1473, KG, 'exact', 'exact', 'illegitimate son of John II; seized Nicosia with Mamluk troops (1460), sole king from 1464; recovered Famagusta (1464); died 10 July 1473',
         '约翰二世之庶子；借马穆鲁克军取尼科西亚（1460年），1464年起独为王；收复法马古斯塔（1464年）；1473年7月10日卒'),
        ('R009207', 'James III', '雅克三世', 1473, 1474, KG, 'exact', 'exact', 'posthumous son of James II and Catherine Cornaro; died 26 August 1474', '雅克二世与凯瑟琳·科纳罗之遗腹子；1474年8月26日卒'),
        ('R009208', 'Catherine Cornaro', '凯瑟琳·科纳罗', 1474, 1474, QN, 'exact', 'exact', 'queen from 26 August 1474 under Venetian control; ceded the island to Venice (26 February 1489)',
         '1474年8月26日起在威尼斯控制下为女王；将岛让予威尼斯（1489年2月26日）')]:
    R(CYP, rid, en, zh, s, e, tt, sp=sp, ep=ep, lst=LC, x_en=xe, x_zh=xz, src='enwiki;' + LOC)
R(CYP, None, 'Aimery', '阿马里克', 1194, 1197, LD, lst=LC, x_en='lord of Cyprus until his coronation (1197)', x_zh='塞浦路斯领主，至其加冕（1197年）', src='enwiki;' + LOC)
for en, zh, s, e, xe, xz in (('Walter of Montbéliard', '蒙贝利亚尔的瓦尔特', 1205, 1210, 'regent for Hugh I', '为于格一世摄政'),
                             ('Plaisance of Antioch', '安条克的普莱桑斯', 1253, 1261, 'regent for her son Hugh II', '为其子于格二世摄政'),
                             ('Hugh of Antioch', '安条克的于格', 1261, 1267, 'regent for Hugh II, then king as Hugh III', '为于格二世摄政，后即位为于格三世'),
                             ('Catherine Cornaro', '凯瑟琳·科纳罗', 1473, 1474, 'regent for her son James III', '为其子雅克三世摄政')):
    R(CYP, None, en, zh, s, e, RG, role='regent', lst=LC, x_en=xe, x_zh=xz, src='enwiki;' + LOC)

# --- Ayyubid sultanate (enwiki "Ayyubid dynasty" and "List of Ayyubid rulers"; Britannica, Iranica)
LY = ('enwiki "List of Ayyubid rulers"', '英文维基“阿尤布王朝君主列表”')
for rid, en, zh, s, e, tt, role, alt, altz, xe, xz in [
        ('R009063', 'Saladin', '萨拉丁', 1171, 1193, SU, 'monarch', 'Salah al-Din Yusuf ibn Ayyub', '萨拉赫丁·优素福·本·阿尤布',
         'vizier of Egypt from 1169; ended the Fatimid caliphate (1171); proclaimed sultan after Nur al-Din\'s death (1174); died at Damascus (4 March 1193)', '1169年起任埃及维齐尔；终结法蒂玛哈里发国（1171年）；努尔丁卒后被奉为苏丹（1174年）；卒于大马士革（1193年3月4日）'),
        ('R009064', 'Al-Aziz Uthman', '阿齐兹·奥斯曼', 1193, 1198, SU, 'monarch', '', '', 'son of Saladin, at Cairo; claimed the sultanate against his brother al-Afdal of Damascus (1194–1196); died in a hunting accident (1198)',
         '萨拉丁之子，据开罗；与大马士革之兄阿夫达勒争苏丹之位（1194—1196年）；狩猎坠马而卒（1198年）'),
        ('R009065', 'Al-Mansur Muhammad', '曼苏尔·穆罕默德', 1198, 1200, SU, 'monarch', '', '', 'son of al-Aziz, a child, nominal sultan under al-Afdal; deposed by al-Adil (1200)', '阿齐兹之子，年幼，在阿夫达勒下为名义苏丹；为阿迪勒所废（1200年）'),
        ('R009066', 'Al-Adil I', '阿迪勒一世', 1200, 1218, SU, 'monarch', 'Sayf al-Din Abu Bakr', '赛福丁·阿布·伯克尔', 'brother of Saladin; took Cairo (1200); recognised by the caliph (1207); died after the fall of Damietta\'s tower (1218)',
         '萨拉丁之弟；取开罗（1200年）；得哈里发承认（1207年）；达米埃塔塔楼失陷后卒（1218年）'),
        ('R009067', 'Al-Kamil', '卡米勒', 1218, 1238, SU, 'monarch', 'Nasir al-Din Muhammad', '纳西尔丁·穆罕默德', 'son of al-Adil; beat the Fifth Crusade (1221); ceded Jerusalem to Frederick II (1229); died 6 March 1238',
         '阿迪勒之子；败第五次十字军（1221年）；以耶路撒冷让与腓特烈二世（1229年）；1238年3月6日卒'),
        ('R009068', 'Al-Adil II', '阿迪勒二世', 1238, 1240, SU, 'monarch', '', '', 'son of al-Kamil; deposed by his own troops in favour of as-Salih Ayyub (1240)', '卡米勒之子；为其部众所废，改奉萨利赫·阿尤布（1240年）'),
        ('R009069', 'As-Salih Ayyub', '萨利赫·阿尤布', 1240, 1249, SU, 'monarch', 'Najm al-Din Ayyub', '纳吉姆丁·阿尤布', 'son of al-Kamil; won at La Forbie (1244); reunited Syria south of Homs (1247); died at Mansura (22 November 1249)',
         '卡米勒之子；胜于拉佛比（1244年）；重统霍姆斯以南之叙利亚（1247年）；卒于曼苏拉（1249年11月22日）'),
        ('R009070', 'Shajar al-Durr', '沙扎尔·杜尔', 1249, 1250, RG, 'regent', '', '', 'widow of as-Salih Ayyub; concealed his death and directed the war until Turanshah arrived (February 1250)', '萨利赫·阿尤布之遗孀；秘不发丧，主持战事至图兰沙抵达（1250年2月）'),
        ('R009071', 'Turanshah', '图兰沙', 1250, 1250, SU, 'monarch', 'Al-Mu\'azzam Turanshah', '穆阿扎姆·图兰沙', 'son of as-Salih Ayyub, formerly prince of Hisn Kayfa; beat Louis IX at Fariskur; murdered by the Bahri mamluks (2 May 1250)',
         '萨利赫·阿尤布之子，原希斯恩凯法王公；于法里斯库尔败路易九世；为伯海里马穆鲁克所弑（1250年5月2日）')]:
    R(AYY, rid, en, zh, s, e, tt, role, lst=LY, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BAYY)
R(AYY, None, 'Al-Afdal Ali', '阿夫达勒·阿里', 1198, 1200, RG, role='regent', lst=LY, x_en='eldest son of Saladin, formerly at Damascus; regent and effective sultan for al-Mansur until al-Adil took Cairo',
  x_zh='萨拉丁之长子，原据大马士革；为曼苏尔摄政并实为苏丹，至阿迪勒取开罗', src='enwiki;' + BAYY)
d.delete_ruler('R009072', reason='Shajar al-Durr\'s reign as sultana (May–July 1250) followed the end of the Ayyubid sultanate (D1 a); her row is already in the Mamluk Sultanate (R009852)', source=W)
DROP.add('R009072')
d.move_rulers({'R009073'}, ALE, reason='an-Nasir Yusuf ruled Aleppo from 1236 and Damascus from 1250; under D1 a his Syrian sultanate is the last phase of Ayyubid Aleppo', source=W)
LEG_R.discard('R009073')

# --- Ayyubid Aleppo
for en, zh, s, e, alt, altz, xe, xz in [
        ('Az-Zahir Ghazi', '扎希尔·加齐', 1193, 1216, 'Ghiyath al-Din Ghazi', '吉亚斯丁·加齐', 'son of Saladin; held Aleppo from 1186; on his own from Saladin\'s death (1193); died October 1216', '萨拉丁之子；1186年起据阿勒颇；萨拉丁卒（1193年）后自主；1216年10月卒'),
        ('Al-Aziz Muhammad', '阿齐兹·穆罕默德', 1216, 1236, '', '', 'son of az-Zahir, a child at his accession; ruled himself from 1231; died 1236', '扎希尔之子，即位时年幼；1231年起亲政；1236年卒')]:
    R(ALE, None, en, zh, s, e, ML, lst=LY, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)
R(ALE, 'R009073', 'An-Nasir Yusuf', '纳西尔·优素福', 1236, 1260, ML, lst=LY, alt_en='Salah al-Din Yusuf ibn al-Aziz', alt_zh='萨拉赫丁·优素福·本·阿齐兹',
  x_en='son of al-Aziz; under Dayfa Khatun\'s regency to 1242; took Damascus (1250) and sought the title of sultan; captured by the Mongols and killed (1260)',
  x_zh='阿齐兹之子；1242年前由戴法可敦摄政；取大马士革（1250年）并求苏丹之号；为蒙古所擒而被杀（1260年）', src='enwiki;' + IAYY)
for en, zh, s, e, xe, xz in (('Tughril', '图格里勒', 1216, 1231, 'Shihab al-Din Tughril, atabeg and regent for al-Aziz Muhammad', '希哈布丁·图格里勒，阿塔伯克，为阿齐兹·穆罕默德摄政'),
                             ('Dayfa Khatun', '戴法可敦', 1236, 1242, 'daughter of al-Adil, widow of az-Zahir, regent for her grandson an-Nasir Yusuf until her death', '阿迪勒之女，扎希尔之遗孀，为其孙纳西尔·优素福摄政至卒')):
    R(ALE, None, en, zh, s, e, RG, role='regent', sp='circa', ep='exact', lst=LY, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)

# --- Ayyubid Hama
for en, zh, s, e, alt, altz, xe, xz in [
        ('Al-Mansur Muhammad I', '曼苏尔·穆罕默德一世', 1193, 1221, '', '', 'son of Taqi al-Din Umar, confirmed by Saladin (1191); died January 1221 (enwiki article: ruled to 1219)', '塔基丁·欧麦尔之子，得萨拉丁确认（1191年）；1221年1月卒（英文维基本条：在位至1219年）'),
        ('An-Nasir Qilij Arslan', '纳西尔·基利杰·阿尔斯兰', 1221, 1229, '', '', 'younger son of al-Mansur, put on the throne by the emirs; removed by al-Kamil\'s siege (1229)', '曼苏尔之幼子，为诸埃米尔拥立；为卡米勒之围所废（1229年）'),
        ('Al-Muzaffar Mahmud II', '穆扎法尔·马哈茂德二世', 1229, 1244, '', '', 'eldest son of al-Mansur, restored by al-Kamil (1229); died 1244', '曼苏尔之长子，为卡米勒复立（1229年）；1244年卒'),
        ('Al-Mansur Muhammad II', '曼苏尔·穆罕默德二世', 1244, 1260, '', '', 'son of al-Muzaffar, aged about twelve at his accession; submitted to Hülegü (1260), restored by Qutuz and ruled as a Mamluk vassal to 1284',
         '穆扎法尔之子，即位时约十二岁；降于旭烈兀（1260年），为忽秃斯复立，作为马穆鲁克附庸治至1284年')]:
    R(HAM, None, en, zh, s, e, ML, lst=LY, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)

# --- Ayyubid Homs
for en, zh, s, e, xe, xz in [
        ('Al-Mujahid Shirkuh II', '穆贾希德·谢尔库赫二世', 1193, 1240, 'grandson of Shirkuh; emir from 1186 at thirteen; died 1240', '谢尔库赫之孙；1186年十三岁为埃米尔；1240年卒'),
        ('Al-Mansur Ibrahim', '曼苏尔·易卜拉欣', 1240, 1246, 'son of al-Mujahid; beat the Khwarazmians (1241, 1242, 1246); died 28 June 1246', '穆贾希德之子；败花剌子模人（1241、1242、1246年）；1246年6月28日卒'),
        ('Al-Ashraf Musa', '阿什拉夫·穆萨', 1246, 1248, 'son of al-Mansur Ibrahim; surrendered Homs to an-Nasir Yusuf (1248); held it again 1260–1262/63 under Hülegü and the Mamluks', '曼苏尔·易卜拉欣之子；以霍姆斯降纳西尔·优素福（1248年）；1260—1262/63年在旭烈兀与马穆鲁克下复据之')]:
    R(HOM, None, en, zh, s, e, ML, lst=LY, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)

# --- Damascus and Kerak
for en, zh, s, e, xe, xz in [
        ("Al-Mu'azzam Isa", '穆阿扎姆·伊萨', 1218, 1227, 'son of al-Adil; ruled Syria in his own name from 1218; died 12 November 1227', '阿迪勒之子；1218年起以己名统治叙利亚；1227年11月12日卒'),
        ('An-Nasir Dawud', '纳西尔·达乌德', 1227, 1249, 'son of al-Mu\'azzam; at Damascus to 1229, then at Kerak; his brothers gave Kerak to as-Salih Ayyub (1249)', '穆阿扎姆之子；1229年前据大马士革，后据卡拉克；其诸弟以卡拉克献萨利赫·阿尤布（1249年）')]:
    R(DKR, None, en, zh, s, e, ML, lst=LY, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)

# --- Hisn Kayfa (List of Ayyubid rulers, after Lane-Poole, with Meinecke's and the Emirate of Hasankeyf article's variants)
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ("Al-Muwahhid Abd Allah", '穆瓦希德·阿卜杜拉', 1250, 1294, 'exact', 'circa', 'probable', 'son of Turanshah; succeeded in 1249; banished to the Ilkhanid court about 1267–1274; died 682/1283 or 693/1294', '图兰沙之子；1249年继位；约1267—1274年被流放至伊利汗宫廷；卒于682年/1283年或693年/1294年'),
        ('Al-Kamil Ahmad I', '卡米勒·艾哈迈德一世', 1294, 1325, 'circa', 'circa', 'disputed', 'the Emirate of Hasankeyf article has al-Kamil Abu Bakr and as-Salih Ayyub II here', '“哈桑凯伊夫酋长国”条目此处作卡米勒·阿布·伯克尔与萨利赫·阿尤布二世'),
        ('Al-Adil Mujir al-Din Muhammad', '阿迪勒·穆吉尔丁·穆罕默德', 1325, 1328, 'circa', 'circa', 'disputed', '', ''),
        ('Al-Adil Ghazi', '阿迪勒·加齐', 1328, 1349, 'circa', 'circa', 'disputed', 'Shihab al-Din; Meinecke gives 1341–1367; beat the Artuqids (1334) and took Mayyafariqin', '希哈布丁；迈内克作1341—1367年；败阿尔图格家（1334年），取马亚法里金'),
        ('As-Salih Abu Bakr Khalil I', '萨利赫·阿布·伯克尔·哈利勒一世', 1349, 1378, 'circa', 'circa', 'disputed', '', ''),
        ('Al-Adil Sulayman I', '阿迪勒·苏莱曼一世', 1378, 1432, 'circa', 'circa', 'disputed', 'Fakhr al-Din; Meinecke 1377–1424; submitted to Timur', '法赫尔丁；迈内克作1377—1424年；降于帖木儿'),
        ('Al-Ashraf Ahmad', '阿什拉夫·艾哈迈德', 1432, 1433, 'circa', 'circa', 'disputed', 'Sharaf al-Din; the Emirate article has 1424–1432', '谢雷夫丁；“酋长国”条目作1424—1432年'),
        ('As-Salih Khalil', '萨利赫·哈利勒', 1433, 1452, 'circa', 'circa', 'disputed', 'Salah al-Din; paid homage to Shah Rukh', '萨拉赫丁；向沙哈鲁称臣'),
        ('Al-Kamil Ahmad II', '卡米勒·艾哈迈德二世', 1452, 1455, 'circa', 'circa', 'disputed', '', ''),
        ('Al-Adil Khalaf', '阿迪勒·哈拉夫', 1455, 1462, 'circa', 'exact', 'disputed', 'acknowledged Uzun Hasan (1455) and rebelled (1460); murdered by a nephew during the siege (the Emirate article: to 1461, then Ayyub III to 1462)', '奉乌宗·哈桑为宗主（1455年）后叛（1460年）；围城中为其侄所弑（“酋长国”条目：至1461年，继以阿尤布三世至1462年）'),
        ('As-Salih Khalil II', '萨利赫·哈利勒二世', 1482, 1511, 'circa', 'circa', 'disputed', 'brother of Khalaf; retook Hisn Kayfa and Siirt from the Aq Qoyunlu; imprisoned by Shah Ismail I', '哈拉夫之弟；自白羊王朝手中收复希斯恩凯法与锡尔特；为沙阿伊斯玛仪一世所囚'),
        ('Al-Adil Sulayman II', '阿迪勒·苏莱曼二世', 1511, 1514, 'circa', 'circa', 'disputed', 'first reign (Lane-Poole); the Emirate article has the Qizilbash in control in these years', '第一次在位（莱恩-普尔）；“酋长国”条目以此数年为红头军所控'),
        ('As-Salih Khalil II', '萨利赫·哈利勒二世', 1514, 1520, 'exact', 'circa', 'disputed', 'second reign, after his escape at Chaldiran', '第二次在位，于查尔迪兰之役脱逃后'),
        ('Al-Malik Husayn', '马利克·侯赛因', 1520, 1521, 'circa', 'circa', 'disputed', '', ''),
        ('Al-Adil Sulayman II', '阿迪勒·苏莱曼二世', 1521, 1524, 'circa', 'exact', 'disputed', 'second reign; Hisn Kayfa surrendered to the Ottoman governor of Diyarbakır (1524)', '第二次在位；希斯恩凯法降于奥斯曼迪亚巴克尔总督（1524年）')]:
    R(HKF, None, en, zh, s, e, ML, sp=sp, ep=ep, cert=cert, lst=LY, x_en=xe, x_zh=xz, src='enwiki;' + IAYY)

# --- Kerak and Mayyafariqin
R(KER, None, 'Al-Mughith Umar', '穆吉斯·欧麦尔', 1250, 1263, ML, lst=LY, x_en='son of al-Adil II; proclaimed at Kerak (1250); executed by Baybars (1263)', x_zh='阿迪勒二世之子；于卡拉克被拥立（1250年）；为拜巴尔斯所杀（1263年）', src='enwiki')
R(MAY, None, 'Al-Kamil Muhammad', '卡米勒·穆罕默德', 1250, 1260, ML, lst=('enwiki "Al-Kamil Muhammad"', '英文维基“卡米勒·穆罕默德”'),
  x_en='son of al-Muzaffar Ghazi; succeeded 1247; killed when Mayyafariqin fell (7 April 1260)', x_zh='穆扎法尔·加齐之子；1247年继位；马亚法里金陷落时被杀（1260年4月7日）', src='enwiki')

left = sorted(LEG_R - USED - DROP)
assert not left, left

# ------------------------------------------------------------------ 4. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
d.delete_term('places', 'place.antoich', reason='misspelt duplicate of place.antioch, unused after Antioch\'s capital row was rewritten (S201)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
ABS, FEU = 'gov.mon.absolute', 'gov.mon.feudal'
def S(pid, gov, caps, rel, lang, eth, gov_t=ABS):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', gov_t, '', s_, e_, 'true', gov[0], gov[1])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            att_rng(pid, attr, v, role, s_, e_, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
CAT = ('rel.catholicism', 'Latin Christianity of the rulers and the Latin church (most subjects Eastern Christians or Muslims)', '统治者与拉丁教会之拉丁基督教（多数臣民为东方基督徒或穆斯林）')
FR = ('lang.french', 'Old French, of the court, the barons and the law books', '古法语，宫廷、诸男爵与法典之语言')
LAT_ = ('lang.latin', 'Latin, for charters and the church', '拉丁语，用于特许状与教会')
FRK = ('eth.frank', 'The Frankish (Latin) nobility', '法兰克（拉丁）贵族')
FEUD = ('Feudal monarchy of Frankish barons with a High Court', '有高等法院之法兰克诸男爵封建君主制')
S(ANT, ('Feudal principality of Norman and then Poitevin princes', '诺曼继而普瓦图诸亲王之封建公国'), [('place.antioch', 0, 0, 'Antioch', '安条克')], [CAT], [FR, LAT_],
  [('eth.frank', 'The Frankish nobility; the first princes Normans of southern Italy', '法兰克贵族；最初诸亲王为南意大利之诺曼人')], gov_t=FEU)
S(JER, FEUD, [('place.acre', 1191, 0, 'Acre, the capital after the Third Crusade (Jerusalem again 1229–1244)', '阿卡，第三次十字军后之都城（1229—1244年复都耶路撒冷）'),
              ('place.jerusalem', 0, 1187, 'Jerusalem', '耶路撒冷'), ('place.tyre', 1187, 1191, 'Tyre, held against Saladin', '提尔，坚守以拒萨拉丁'),
              ('place.jerusalem', 1229, 1244, 'Jerusalem under the treaty of 1229', '1229年条约下之耶路撒冷', 'secondary')], [CAT], [FR, LAT_], [FRK], gov_t=FEU)
S(TRI, ('Feudal county of the houses of Toulouse and Antioch, vassal of Jerusalem', '图卢兹与安条克诸家之封建伯国，耶路撒冷之附庸'),
  [('place.tripoli', 0, 0, 'Tripoli (Mount Pilgrim before 1109)', '的黎波里（1109年前为朝圣者山）')], [CAT], [FR, LAT_], [FRK], gov_t=FEU)
S(CYP, ('Feudal monarchy of the Lusignans with a High Court', '有高等法院之吕西尼昂家封建君主制'), [('place.nicosia', 0, 0, 'Nicosia', '尼科西亚'),
       ('place.famagusta', 1291, 1373, 'Famagusta, coronation city of the kings of Jerusalem and chief port', '法马古斯塔，耶路撒冷诸王之加冕城与首要港口', 'secondary')],
  [CAT, ('rel.eastern_orthodoxy', 'The Greek Orthodox church of most Cypriots, subordinated to the Latin hierarchy', '多数塞浦路斯人之希腊正教，从属于拉丁教阶')],
  [FR, LAT_, ('lang.greek', 'Greek, of most subjects and of royal documents in the 15th century', '希腊语，多数臣民之语言，15世纪亦见于王室文书')],
  [('eth.frank', 'The Lusignans and the Frankish nobility', '吕西尼昂家与法兰克贵族')], gov_t=FEU)
SU_ = ('rel.sunni_islam', 'Sunni Islam (Shafi\'i)', '逊尼派伊斯兰教（沙斐仪派）')
ARA = ('lang.classical_arabic', 'Arabic, of the administration, the chancery and learning', '阿拉伯语，行政、文书与学术之语言')
KUR = ('eth.kurdish', 'The Ayyubid house, of Kurdish origin from Dvin', '源出德温之库尔德族阿尤布家')
FAM = ('Hereditary principality of an Ayyubid prince with his military household', '阿尤布王公之世袭公国，有军事扈从')
S(AYY, ('Sultanate of the head of the Ayyubid family confederation, with appanages for the princes', '阿尤布家族联合体之首之苏丹国，诸王公有封地'),
  [('place.cairo', 0, 0, 'Cairo', '开罗'), ('place.damascus', 1174, 1193, 'Damascus, Saladin\'s base in Syria', '大马士革，萨拉丁于叙利亚之根据地', 'secondary')], [SU_], [ARA], [KUR])
S(ALE, FAM, [('place.aleppo', 0, 0, 'Aleppo', '阿勒颇'), ('place.damascus', 1250, 0, 'Damascus under an-Nasir Yusuf', '纳西尔·优素福时之大马士革', 'secondary')], [SU_], [ARA], [KUR])
S(HAM, FAM, [('place.hamath', 0, 0, 'Hama', '哈马')], [SU_], [ARA], [KUR])
S(HOM, FAM, [('place.emesa', 0, 0, 'Homs', '霍姆斯')], [SU_], [ARA], [KUR])
S(DKR, FAM, [('place.kerak', 1229, 0, 'Kerak', '卡拉克'), ('place.damascus', 0, 1229, 'Damascus', '大马士革')], [SU_], [ARA], [KUR])
S(HKF, FAM, [('place.hasankeyf', 0, 0, 'Hisn Kayfa', '希斯恩凯法')], [SU_], [ARA, ('lang.kurdish', 'Kurdish, of the tribes and the later court', '库尔德语，诸部落与后期宫廷之语言')], [KUR])
S(KER, FAM, [('place.kerak', 0, 0, 'Kerak', '卡拉克')], [SU_], [ARA], [KUR])
S(MAY, FAM, [('place.mayyafariqin', 0, 0, 'Mayyafariqin', '马亚法里金')], [SU_], [ARA], [KUR])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
PA, KJ, CT_, KC, AS = 'Principality of Antioch', 'Kingdom of Jerusalem', 'County of Tripoli', 'Kingdom of Cyprus', 'Ayyubid Sultanate'
APP = ('It includes the appanages counted here as polities of their own (a few per cent of the area).', '含本数据另立为政权之诸封地（约占面积百分之几）。')
MEAS = {
    ANT: [G(15.4, 1115, 0.3, PA, '1111–1138'), G(15.4, 1125, 0.32, PA, '1111–1138'), G(15.6, 1145, 0.3, PA, '1139–1151'), G(7.89, 1180, 0.2, PA, '1177–1187'),
          G(5.46, 1230, 0.15, PA, '1188–1259')],
    JER: [G(36.9, 1115, 0.3, KJ, '1111–1125'), G(53.9, 1150, 0.5, KJ, '1126–1168'), G(2.57, 1190, 0.05, KJ, '1188–1191', 'Tyre and the camp before Acre.', '提尔与阿卡城下之营。'),
          G(8.91, 1210, 0.15, KJ, '1192–1235'), G(8.86, 1240, 0.14, KJ, '1236–1259'), G(2.11, 1280, 0.08, KJ, '1272–1284')],
    TRI: [E(1.5, 1105, 0.035, 'Tortosa, Mount Pilgrim and the coast around Tripoli.', '托尔托萨、朝圣者山与的黎波里周边沿海。'), G(5.96, 1150, 0.12, CT_, '1139–1187'),
          G(3.18, 1230, 0.1, CT_, '1188–1271'), G(0.454, 1280, 0.05, CT_, '1272–1284')],
    CYP: [G(11.4, 1195, 0.1, KC, '1192–1362'), G(11.4, 1230, 0.12, KC, '1192–1362'), G(11.4, 1300, 0.15, KC, '1192–1362'),
          G(12.7, 1365, 0.2, KC, '1363–1486', 'With Corycus and Antalya on the mainland.', '含大陆之科里科斯与安塔利亚。'), G(12.7, 1400, 0.15, KC, '1363–1486'), G(12.7, 1450, 0.13, KC, '1363–1486')],
    AYY: [G(1717, 1180, 6.5, AS, '1177–1187'), G(2035, 1195, 7.0, AS, '1192–1201', *APP), G(1818, 1210, 7.2, AS, '1202–1219', *APP),
          G(1818, 1230, 7.0, AS, '1227–1235', *APP), G(1230, 1245, 6.0, AS, '1241–1249', *APP)],
    ALE: [E(40, 1200, 0.33, 'Aleppo and northern Syria from the Euphrates to the Orontes.', '阿勒颇与幼发拉底河至奥龙特斯河之北叙利亚。'),
          E(38, 1225, 0.27, 'Aleppo and northern Syria.', '阿勒颇与北叙利亚。'), E(45, 1245, 0.36, 'Aleppo with the Khabur lands, Homs from 1248.', '阿勒颇兼哈布尔诸地，1248年起兼霍姆斯。'),
          E(150, 1255, 1.15, 'Aleppo and Damascus: Muslim Syria from the Khabur to Sinai, without Hama and Kerak.', '阿勒颇与大马士革：自哈布尔至西奈之穆斯林叙利亚，不含哈马与卡拉克。')],
    HAM: [E(6, 1210, 0.09, 'Hama, Maarrat al-Numan, Baarin and Salamiyah.', '哈马、迈阿赖努阿曼、巴林与萨拉米耶。'), E(5, 1240, 0.062, 'Hama and Baarin, without Salamiyah.', '哈马与巴林，不含萨拉米耶。')],
    HOM: [E(15, 1215, 0.105, 'Homs, Palmyra and al-Rahba.', '霍姆斯、巴尔米拉与拉赫巴。'), E(16, 1244, 0.11, 'Homs, Palmyra, al-Rahba and Qarqisiya.', '霍姆斯、巴尔米拉、拉赫巴与卡尔基西亚。')],
    DKR: [E(55, 1222, 0.5, 'Damascus, Palestine and Transjordan.', '大马士革、巴勒斯坦与外约旦。'), E(15, 1235, 0.12, 'Kerak and Transjordan.', '卡拉克与外约旦。')],
    HKF: [E(6, 1290, 0.055, 'Hisn Kayfa and its district.', '希斯恩凯法及其地区。'), E(11, 1380, 0.087, 'Hisn Kayfa, Siirt and the Tur Abdin.', '希斯恩凯法、锡尔特与图尔阿卜丁。'),
          E(6.5, 1500, 0.048, 'Hisn Kayfa and Siirt.', '希斯恩凯法与锡尔特。')],
    KER: [E(12, 1255, 0.07, 'Kerak, Shawbak and Transjordan.', '卡拉克、绍巴克与外约旦。')],
    MAY: [E(10, 1255, 0.095, 'Mayyafariqin and its district.', '马亚法里金及其地区。')]}
GRADED = LEGA + [ALE, HAM, HOM, DKR, HKF, KER, MAY]
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
# Antioch
ev('Siege of Antioch (1097–1098)', '安条克之围（1097—1098年）', 'evt.siege', 1097, 1098, [(ANT, 'party', 'start')],
   'The First Crusade took Antioch (3 June 1098) and beat Kerbogha\'s relief army (28 June); Bohemond kept the city.', '第一次十字军取安条克（1098年6月3日），败凯尔布加之援军（6月28日）；博希蒙德保有此城。',
   src='enwiki;' + BANT, place_id='place.antioch', certainty='certain')
d.link_event('E03146', ANT, role='affected', marks='phase', source=W)
ev('Marriage of Constance and Raymond of Poitiers', '康斯坦斯与普瓦捷的雷蒙成婚', 'evt.succession', 1136, 1136, [(ANT, 'party', 'phase')],
   'Constance, aged eight, was married to Raymond of Poitiers, who ruled as prince.', '年方八岁之康斯坦斯嫁普瓦捷的雷蒙，后者以亲王之身统治。')
ev('Battle of Inab', '伊纳卜之战', 'evt.battle', 1149, 1149, [(ANT, 'affected', ''), (ZSY, 'party', '')],
   'Nur al-Din destroyed the army of Antioch and killed Raymond of Poitiers (29 June 1149); much of the eastern principality was lost.', '努尔丁歼安条克军，杀普瓦捷的雷蒙（1149年6月29日）；公国东部多失。')
ev('Manuel I at Antioch', '曼努埃尔一世驾临安条克', 'evt.treaty', 1159, 1159, [(ANT, 'affected', ''), (BYZ, 'party', '')],
   'Manuel I entered Antioch in state after Raynald\'s submission (1158); the principality was a Byzantine vassal until 1180.', '雷诺称臣（1158年）后曼努埃尔一世隆重入安条克；公国至1180年为拜占庭附庸。')
ev('Deposition of Constance of Antioch', '安条克之康斯坦斯被废', 'evt.succession', 1163, 1163, [(ANT, 'affected', 'phase')],
   'Constance was deposed and replaced by her son Bohemond III.', '康斯坦斯被废，其子博希蒙德三世代之。')
ev('Battle of Harim', '哈里姆之战', 'evt.battle', 1164, 1164, [(ANT, 'affected', ''), (TRI, 'affected', ''), (ZSY, 'party', '')],
   'Nur al-Din captured Bohemond III and Raymond III of Tripoli (August 1164); the Orontes became the frontier with Aleppo.', '努尔丁擒博希蒙德三世与的黎波里之雷蒙三世（1164年8月）；奥龙特斯河遂为与阿勒颇之界。')
ev('War of the Antiochene Succession', '安条克继承战争', 'evt.succession', 1201, 1219, [(ANT, 'affected', 'phase'), (CIL, 'party', ''), (TRI, 'party', '')],
   'Bohemond of Tripoli fought Raymond-Roupen and his great-uncle Leo of Armenia for Antioch; Bohemond IV held it from 1219.', '的黎波里之博希蒙德与雷蒙-鲁本及其叔祖亚美尼亚之利翁争安条克；1219年起博希蒙德四世据之。')
ev('Fall of Antioch (1268)', '安条克陷落（1268年）', 'evt.siege', 1268, 1268, [(ANT, 'affected', 'end'), (TRI, 'affected', 'phase'), (MAM, 'party', '')],
   'Baybars took Antioch (18 May 1268) and sacked it; the principality was not restored.', '拜巴尔斯取安条克（1268年5月18日）并劫掠之；公国未再恢复。', src='enwiki;' + BANT, place_id='place.antioch', certainty='certain')
# Jerusalem
ev('Siege of Jerusalem (1099)', '耶路撒冷之围（1099年）', 'evt.siege', 1099, 1099, [(JER, 'party', 'start'), (FAT, 'affected', '')],
   'The First Crusade stormed Jerusalem (15 July 1099) and elected Godfrey of Bouillon its ruler.', '第一次十字军攻陷耶路撒冷（1099年7月15日），推布永的戈弗雷为其主。', src='enwiki;' + BJER, place_id='place.jerusalem', certainty='certain')
ev('Accession of Fulk and Melisende', '富尔克与梅利桑德即位', 'evt.succession', 1131, 1131, [(JER, 'party', 'phase')],
   'Baldwin II died (21 August 1131) and his daughter Melisende and her husband Fulk of Anjou were crowned joint rulers.', '鲍德温二世卒（1131年8月21日），其女梅利桑德与其夫安茹的富尔克共同加冕。')
ev('Siege of Ascalon (1153)', '阿什凯隆之围（1153年）', 'evt.siege', 1153, 1153, [(JER, 'party', ''), (FAT, 'affected', '')],
   'Baldwin III took Ascalon, the last Fatimid stronghold in Palestine (August 1153).', '鲍德温三世取阿什凯隆，法蒂玛于巴勒斯坦之最后据点（1153年8月）。')
ev('Battle of Montgisard', '蒙吉萨之战', 'evt.battle', 1177, 1177, [(JER, 'party', ''), (AYY, 'affected', '')],
   'Baldwin IV and Raynald of Châtillon routed Saladin\'s army near Ramla (25 November 1177).', '鲍德温四世与沙蒂永的雷诺于拉姆拉附近大败萨拉丁之军（1177年11月25日）。')
ev('Battle of Hattin', '哈丁之战', 'evt.battle', 1187, 1187, [(AYY, 'party', ''), (JER, 'affected', 'phase'), (TRI, 'affected', '')],
   'Saladin destroyed the army of Jerusalem near Tiberias (4 July 1187), captured King Guy and took Jerusalem (2 October) and most of the kingdom.', '萨拉丁于太巴列附近歼耶路撒冷军（1187年7月4日），擒居伊王，继取耶路撒冷（10月2日）及王国大部。',
   src='enwiki;' + BJER, certainty='certain')
ev('Treaty of Jaffa (1192)', '雅法条约（1192年）', 'evt.treaty', 1192, 1192, [(JER, 'party', 'phase'), (AYY, 'party', '')],
   'Richard I and Saladin agreed a three-year truce (2 September 1192): the coast from Tyre to Jaffa stayed with the kingdom, Jerusalem with Saladin.', '理查一世与萨拉丁议定三年休战（1192年9月2日）：自提尔至雅法之沿海归王国，耶路撒冷归萨拉丁。', certainty='certain')
ev('Marriage of Frederick II and Isabella II', '腓特烈二世与伊莎贝拉二世成婚', 'evt.succession', 1225, 1225, [(JER, 'party', 'phase')],
   'Frederick II married Queen Isabella II at Brindisi (9 November 1225) and claimed the crown from John of Brienne.', '腓特烈二世于布林迪西娶伊莎贝拉二世女王（1225年11月9日），自布列讷的约翰手中索王冠。')
ev('Treaty of Jaffa (1229)', '雅法条约（1229年）', 'evt.treaty', 1229, 1229, [(JER, 'party', ''), (AYY, 'party', '')],
   'Al-Kamil ceded an unfortified Jerusalem to Frederick II for ten years (February 1229), keeping the Muslim holy places.', '卡米勒将不设防之耶路撒冷让与腓特烈二世十年（1229年2月），保留穆斯林圣地。', certainty='certain')
ev('Battle of La Forbie', '拉佛比之战', 'evt.battle', 1244, 1244, [(AYY, 'party', ''), (JER, 'affected', ''), (HOM, 'affected', ''), (DKR, 'affected', '')],
   'As-Salih Ayyub\'s army and the Khwarazmians crushed the Franks with Homs, Damascus and Kerak near Gaza (17–18 October 1244), after the Khwarazmians had sacked Jerusalem.', '萨利赫·阿尤布之军与花剌子模人于加沙附近大败法兰克人及霍姆斯、大马士革与卡拉克联军（1244年10月17—18日），此前花剌子模人已劫耶路撒冷。')
ev('Accession of Hugh III to the crown of Jerusalem', '于格三世即耶路撒冷王位', 'evt.succession', 1268, 1268, [(JER, 'party', 'phase'), (CYP, 'party', '')],
   'After Conrad III\'s execution the High Court accepted Hugh of Cyprus, crowned at Tyre (1269).', '康拉德三世被处死后，高等法院接受塞浦路斯之于格，其于提尔加冕（1269年）。')
ev('Siege of Acre (1291)', '阿卡之围（1291年）', 'evt.siege', 1291, 1291, [(JER, 'affected', 'end'), (MAM, 'party', '')],
   'Al-Ashraf Khalil took Acre (28 May 1291); Tyre, Sidon and Beirut were surrendered in the following weeks.', '阿什拉夫·哈利勒取阿卡（1291年5月28日）；其后数周提尔、西顿与贝鲁特相继投降。', src='enwiki;' + BJER, place_id='place.acre', certainty='certain')
# Tripoli
ev('Raymond of Saint-Gilles takes Tortosa', '圣吉勒的雷蒙取托尔托萨', 'evt.invasion', 1102, 1102, [(TRI, 'party', 'start'), (AMM, 'affected', '')],
   'Raymond took Tortosa (February 1102) and began the siege of Tripoli, building Mount Pilgrim (1103).', '雷蒙取托尔托萨（1102年2月），始围的黎波里，建朝圣者山城堡（1103年）。', src='enwiki;' + BCRU)
d.link_event('E03090', TRI, role='party', marks='phase', source=W)
ev('Antiochene succession in Tripoli', '安条克家继承的黎波里', 'evt.succession', 1187, 1187, [(TRI, 'affected', 'phase')],
   'Raymond III died childless after Hattin and left Tripoli to Raymond, eldest son of Bohemond III of Antioch.', '雷蒙三世于哈丁之战后无嗣而卒，以的黎波里遗安条克博希蒙德三世之长子雷蒙。')
ev('Fall of Tripoli (1289)', '的黎波里陷落（1289年）', 'evt.siege', 1289, 1289, [(TRI, 'affected', 'end'), (MAM, 'party', '')],
   'Qalawun took Tripoli after a month\'s siege (26 April 1289) and razed it.', '嘉拉温围城一月后取的黎波里（1289年4月26日）并夷之。', place_id='place.tripoli', certainty='certain')
# Cyprus
ev('Guy of Lusignan acquires Cyprus', '吕西尼昂的居伊得塞浦路斯', 'evt.treaty', 1192, 1192, [(CYP, 'party', 'start'), (JER, 'party', '')],
   'Displaced as king of Jerusalem, Guy acquired Cyprus from the Templars and Richard I (May 1192).', '失耶路撒冷王位之居伊自圣殿骑士团与理查一世处得塞浦路斯（1192年5月）。', src='enwiki;' + LOC)
ev('Coronation of Aimery of Cyprus', '塞浦路斯之阿马里克加冕', 'evt.reform', 1197, 1197, [(CYP, 'party', 'phase'), (HRE, 'party', '')],
   'Aimery was crowned king at Nicosia (September 1197) with a crown sent by Henry VI.', '阿马里克以亨利六世所赐之冠于尼科西亚加冕为王（1197年9月）。')
ev('Battle of Agridi', '阿格里迪之战', 'evt.battle', 1232, 1232, [(CYP, 'affected', ''), (HRE, 'party', '')],
   'John of Ibelin\'s party defeated Frederick II\'s imperial army in Cyprus (15 June 1232), ending the War of the Lombards on the island.', '伊贝林的约翰一派于塞浦路斯败腓特烈二世之帝国军（1232年6月15日），岛上之伦巴第人之战告终。')
ev('Accession of Hugh III of Cyprus', '塞浦路斯之于格三世即位', 'evt.succession', 1267, 1267, [(CYP, 'affected', 'phase')],
   'Hugh II died young (December 1267) and his cousin and regent Hugh of Antioch became king.', '于格二世早卒（1267年12月），其堂兄兼摄政安条克的于格即位。')
ev('Alexandrian Crusade', '亚历山大十字军', 'evt.invasion', 1365, 1365, [(CYP, 'party', ''), (MAM, 'affected', '')],
   'Peter I sacked Alexandria (October 1365) and withdrew after a few days.', '彼得一世劫亚历山大（1365年10月），数日后撤离。')
ev('Genoese invasion of Cyprus', '热那亚入侵塞浦路斯', 'evt.invasion', 1373, 1374, [(CYP, 'affected', 'phase'), (GEN, 'party', '')],
   'After riots at Peter II\'s coronation Genoa invaded, took Famagusta and imposed tribute (1373–1374).', '彼得二世加冕时之骚乱后热那亚入侵，取法马古斯塔并索贡（1373—1374年）。', place_id='place.famagusta')
ev('Battle of Khirokitia', '希罗基蒂亚之战', 'evt.battle', 1426, 1426, [(CYP, 'affected', 'phase'), (MAM, 'party', '')],
   'A Mamluk army routed the Cypriots and captured King Janus (7 July 1426); Cyprus became a Mamluk tributary.', '马穆鲁克军大败塞浦路斯人，擒雅努斯王（1426年7月7日）；塞浦路斯遂为马穆鲁克之纳贡国。', certainty='certain')
ev('Cypriot civil war (1460–1464)', '塞浦路斯内战（1460—1464年）', 'evt.civil_war', 1460, 1464, [(CYP, 'affected', '')],
   'James the Bastard, backed by Mamluk troops, took Nicosia (1460) and besieged Charlotte in Kyrenia until 1464, when he also recovered Famagusta from Genoa.', '庶子雅克借马穆鲁克军取尼科西亚（1460年），围夏洛特于凯里尼亚至1464年，同年自热那亚收复法马古斯塔。')
ev('Venetian control of Cyprus', '威尼斯控制塞浦路斯', 'evt.annexation', 1474, 1474, [(CYP, 'affected', 'end'), (VEN, 'party', '')],
   'On James III\'s death (August 1474) Venice governed the island through its officials in Queen Catherine\'s name; she ceded it formally in 1489.', '雅克三世卒（1474年8月）后威尼斯以凯瑟琳女王之名经其官员治岛；1489年女王正式让出。', src='enwiki;' + LUS + ';' + LOC)
# Ayyubids
ev('Saladin ends the Fatimid caliphate', '萨拉丁终结法蒂玛哈里发国', 'evt.coup', 1171, 1171, [(AYY, 'party', 'start'), (FAT, 'affected', 'end')],
   'Saladin had the khutba read for the Abbasid caliph (September 1171); the last Fatimid caliph al-Adid died days later.', '萨拉丁令为阿拔斯哈里发诵呼图白（1171年9月）；末代法蒂玛哈里发阿迪德数日后卒。', src='enwiki;' + BAYY, place_id='place.cairo', certainty='certain')
ev('Saladin takes Damascus', '萨拉丁取大马士革', 'evt.annexation', 1174, 1174, [(AYY, 'party', ''), (ZSY, 'affected', '')],
   'After Nur al-Din\'s death Saladin entered Damascus (November 1174) and was proclaimed sultan.', '努尔丁卒后萨拉丁入大马士革（1174年11月），被奉为苏丹。', place_id='place.damascus')
ev('Death of Saladin and division of his realm', '萨拉丁之死与分国', 'evt.partition', 1193, 1193, [(AYY, 'affected', 'phase'), (ALE, 'party', 'start'), (HAM, 'party', 'start'), (HOM, 'party', 'start')],
   'Saladin died at Damascus (4 March 1193); al-Afdal held Damascus, al-Aziz Cairo and az-Zahir Aleppo, while the princes of Hama and Homs kept their appanages.', '萨拉丁卒于大马士革（1193年3月4日）；阿夫达勒据大马士革，阿齐兹据开罗，扎希尔据阿勒颇，哈马与霍姆斯诸王公保其封地。',
   src='enwiki;' + IAYY, place_id='place.damascus', certainty='certain')
ev('Al-Adil takes Cairo', '阿迪勒取开罗', 'evt.coup', 1200, 1200, [(AYY, 'affected', 'phase')],
   'Al-Adil, backed by the Salahiyya mamluks, took Cairo, set aside al-Mansur and proclaimed himself sultan.', '阿迪勒得萨拉希耶马穆鲁克之助取开罗，废曼苏尔而自立为苏丹。', place_id='place.cairo')
ev('Siege of Hama (1201)', '哈马之围（1201年）', 'evt.siege', 1201, 1201, [(ALE, 'party', ''), (HAM, 'affected', '')],
   'Az-Zahir of Aleppo besieged Hama for a month after al-Mansur went over to al-Adil; al-Mansur paid 30,000 dinars for peace.', '曼苏尔转附阿迪勒后，阿勒颇之扎希尔围哈马一月；曼苏尔纳三万第纳尔求和。')
ev('Fifth Crusade in Egypt', '第五次十字军于埃及', 'evt.invasion', 1218, 1221, [(AYY, 'affected', 'phase'), (JER, 'party', ''), (DKR, 'party', 'start')],
   'The Crusaders took Damietta (1219); al-Kamil, helped by al-Mu\'azzam, forced their surrender near Mansura (1221).', '十字军取达米埃塔（1219年）；卡米勒得穆阿扎姆之助，于曼苏拉附近迫其投降（1221年）。')
ev('Siege of Damascus (1229)', '大马士革之围（1229年）', 'evt.siege', 1229, 1229, [(DKR, 'affected', 'phase'), (AYY, 'party', '')],
   'Al-Kamil and al-Ashraf besieged an-Nasir Dawud in Damascus; he surrendered the city (June 1229) and kept Kerak.', '卡米勒与阿什拉夫围纳西尔·达乌德于大马士革；其献城（1229年6月）而保卡拉克。', place_id='place.damascus')
ev('Al-Kamil restores al-Muzaffar at Hama', '卡米勒复立穆扎法尔于哈马', 'evt.siege', 1229, 1229, [(HAM, 'affected', 'phase'), (AYY, 'party', '')],
   'Al-Kamil and al-Mujahid of Homs besieged Hama; Qilij Arslan gave it up and his brother al-Muzaffar Mahmud was restored (July 1229).', '卡米勒与霍姆斯之穆贾希德围哈马；基利杰·阿尔斯兰让城，其兄穆扎法尔·马哈茂德复位（1229年7月）。', place_id='place.hamath')
ev('Death of al-Kamil', '卡米勒之死', 'evt.succession', 1238, 1240, [(AYY, 'affected', 'phase')],
   'Al-Kamil died (March 1238); his sons al-Adil II and as-Salih Ayyub fought for the sultanate until al-Adil II\'s troops deposed him (1240).', '卡米勒卒（1238年3月）；其子阿迪勒二世与萨利赫·阿尤布争苏丹之位，至阿迪勒二世为部众所废（1240年）。')
ev('An-Nasir Dawud takes Jerusalem', '纳西尔·达乌德取耶路撒冷', 'evt.siege', 1239, 1239, [(DKR, 'party', ''), (JER, 'affected', '')],
   'An-Nasir Dawud occupied Jerusalem, took the citadel (7 December 1239), destroyed its fortifications and withdrew.', '纳西尔·达乌德占耶路撒冷，取其城堡（1239年12月7日），毁其城防而退。', place_id='place.jerusalem')
ev('Battle of Homs (1246)', '霍姆斯之战（1246年）', 'evt.battle', 1246, 1246, [(HOM, 'party', ''), (ALE, 'party', '')],
   'Al-Mansur Ibrahim of Homs, with the army of Aleppo, destroyed the Khwarazmian remnant near Lake Homs (October 1246).', '霍姆斯之曼苏尔·易卜拉欣与阿勒颇军于霍姆斯湖附近歼花剌子模余部（1246年10月）。', place_id='place.emesa')
ev('Aleppo annexes Homs', '阿勒颇吞并霍姆斯', 'evt.annexation', 1248, 1248, [(HOM, 'affected', 'end'), (ALE, 'party', '')],
   'An-Nasir Yusuf of Aleppo took Homs from al-Ashraf Musa (August 1248), leaving him Palmyra and Tell Bashir.', '阿勒颇之纳西尔·优素福自阿什拉夫·穆萨手中取霍姆斯（1248年8月），留之以巴尔米拉与泰勒巴希尔。', place_id='place.emesa')
ev('Surrender of Kerak to as-Salih Ayyub', '卡拉克降于萨利赫·阿尤布', 'evt.annexation', 1249, 1249, [(DKR, 'affected', 'end'), (AYY, 'party', '')],
   'While an-Nasir Dawud was at Aleppo his brothers detained his heir and gave Kerak to as-Salih Ayyub for estates in Egypt.', '纳西尔·达乌德在阿勒颇时，其诸弟拘其继承人，以卡拉克献萨利赫·阿尤布，换取埃及之田产。', place_id='place.kerak')
ev('Murder of Turanshah', '图兰沙遇弑', 'evt.coup', 1250, 1250, [(AYY, 'affected', 'end'), (MAM, 'party', 'start'), (HKF, 'affected', 'start'), (KER, 'party', 'start'), (MAY, 'affected', 'start')],
   'The Bahri mamluks killed Turanshah at Fariskur (2 May 1250) and took the sultanate; the Ayyubid princes in Syria and the Jazira were left without a sultan at Cairo.', '伯海里马穆鲁克于法里斯库尔弑图兰沙（1250年5月2日）而夺苏丹之位；叙利亚与杰济拉之阿尤布诸王公自此失开罗之苏丹。',
   src='enwiki;' + BAYY, certainty='certain')
ev('An-Nasir Yusuf takes Damascus', '纳西尔·优素福取大马士革', 'evt.annexation', 1250, 1250, [(ALE, 'party', 'phase')],
   'With the backing of the Syrian Ayyubid princes an-Nasir Yusuf took Damascus (July 1250).', '纳西尔·优素福得叙利亚阿尤布诸王公之拥戴取大马士革（1250年7月）。', place_id='place.damascus')
ev('Battle of al-Kura', '库拉之战', 'evt.battle', 1251, 1251, [(ALE, 'affected', ''), (HAM, 'affected', ''), (MAM, 'party', '')],
   'Aybak\'s army defeated an-Nasir Yusuf\'s invasion of Egypt near al-Abbasa (February 1251).', '艾伊贝克之军于阿拔萨附近败纳西尔·优素福对埃及之进攻（1251年2月）。')
ev('Al-Mughith\'s invasions of Egypt', '穆吉斯进攻埃及', 'evt.invasion', 1257, 1258, [(KER, 'party', ''), (MAM, 'affected', '')],
   'Al-Mughith Umar of Kerak and the Bahri mamluks under Baybars twice invaded Egypt and were beaten.', '卡拉克之穆吉斯·欧麦尔与拜巴尔斯所率之伯海里马穆鲁克两度进攻埃及，皆败。')
ev('Siege of Mayyafariqin (1259–1260)', '马亚法里金之围（1259—1260年）', 'evt.siege', 1259, 1260, [(MAY, 'affected', 'end'), (MON, 'party', '')],
   'Hülegü\'s army besieged Mayyafariqin for nearly two years; it fell on 7 April 1260 and al-Kamil Muhammad was killed.', '旭烈兀之军围马亚法里金近两年；城于1260年4月7日陷落，卡米勒·穆罕默德被杀。', place_id='place.mayyafariqin')
ev('Mongol conquest of Aleppo (1260)', '蒙古征服阿勒颇（1260年）', 'evt.siege', 1260, 1260, [(ALE, 'affected', 'end'), (HAM, 'affected', 'end'), (MON, 'party', '')],
   'Hülegü stormed and sacked Aleppo (January 1260); Hama submitted and received a Mongol viceregent, and an-Nasir Yusuf fled from Damascus.', '旭烈兀攻陷并屠阿勒颇（1260年1月）；哈马降附，受蒙古副王，纳西尔·优素福自大马士革出奔。',
   src='enwiki;' + BAYY, place_id='place.aleppo', certainty='certain')
ev('Baybars takes Kerak', '拜巴尔斯取卡拉克', 'evt.annexation', 1263, 1263, [(KER, 'affected', 'end'), (MAM, 'party', '')],
   'Baybars lured al-Mughith Umar to his camp, took Kerak and had him executed.', '拜巴尔斯诱穆吉斯·欧麦尔至营，取卡拉克并处死之。', place_id='place.kerak')
ev('Battle of Hisn Kayfa (1334)', '希斯恩凯法之战（1334年）', 'evt.battle', 1334, 1334, [(HKF, 'party', ''), (MAR_A, 'affected', '')],
   'After the Ilkhanate\'s collapse the Artuqids of Mardin attacked Hisn Kayfa and were decisively beaten; the Ayyubids took their lands on the left bank of the Tigris.', '伊利汗国瓦解后马尔丁阿尔图格家攻希斯恩凯法，大败；阿尤布家取其底格里斯河左岸之地。', place_id='place.hasankeyf')
ev('Uzun Hasan takes Hisn Kayfa', '乌宗·哈桑取希斯恩凯法', 'evt.siege', 1461, 1462, [(HKF, 'affected', 'end'), (AQ, 'party', '')],
   'After the emir rebelled (1460), Uzun Hasan besieged Hisn Kayfa and took it after six months (1462).', '埃米尔叛（1460年）后，乌宗·哈桑围希斯恩凯法，六月后取之（1462年）。', place_id='place.hasankeyf')
ev('Khalil recovers Hisn Kayfa', '哈利勒收复希斯恩凯法', 'evt.restoration', 1482, 1482, [(HKF, 'party', 'start'), (AQ, 'affected', '')],
   'Khalil returned from Syria with the Shirwi and other tribes and took Hisn Kayfa and Siirt from the Aq Qoyunlu (date approximate).', '哈利勒携希尔维等部落自叙利亚归来，自白羊王朝手中取希斯恩凯法与锡尔特（年代为约数）。',
   place_id='place.hasankeyf', start_precision='circa', end_precision='circa', certainty='disputed')
ev('Ottoman annexation of Hisn Kayfa', '奥斯曼吞并希斯恩凯法', 'evt.annexation', 1524, 1524, [(HKF, 'affected', 'end'), (OTT, 'party', '')],
   'After Khalil\'s death his sons\' quarrels led to the surrender of Hisn Kayfa to the Ottoman governor of Diyarbakır.', '哈利勒卒后诸子相争，希斯恩凯法降于奥斯曼迪亚巴克尔总督。', place_id='place.hasankeyf')

# ------------------------------------------------------------------ 7. records (S184 C170, C177: the appanages that fail R4 and the Syrian Nizaris)
for name_en, name_zh, s, e, oc, rel, ren, rzh, src in [
        ('Ayyubid Baalbek (Farrukh Shah\'s line)', '阿尤布家巴勒贝克（法鲁赫沙一系）', 1179, 1230, 'i5_v1', AYY,
         'Tested (S184 C177, R4): Saladin gave Baalbek to Farrukh Shah (1179) and his son al-Amjad Bahram Shah held it from 1182, joining the Syrian princes\' campaigns; al-Ashraf took it '
         'from him by order of the head of the house (1230) and Baalbek passed with Damascus thereafter: an appanage the head assigned and reassigned (V1) (S201)',
         '经检验（S184 C177，R4）：萨拉丁以巴勒贝克授法鲁赫沙（1179年），其子阿姆贾德·巴赫拉姆沙自1182年据之，从叙利亚诸王公出征；阿什拉夫奉家族之首之命夺之（1230年），其后巴勒贝克随大马士革易手：'
         '家族之首所授所夺之封地（V1）（S201）', 'enwiki;' + IAYY),
        ('Ayyubid Banias', '阿尤布家巴尼亚斯', 1218, 1247, 'i5_v1', AYY,
         'Tested (S184 C177, R4): al-Aziz Uthman, son of al-Adil, and his sons held Banias and Subayba (1218–1247) as a fief of the Damascus princes, without wars of their own; as-Salih '
         'Ayyub took it (1247) (S201)', '经检验（S184 C177，R4）：阿迪勒之子阿齐兹·奥斯曼及其子以巴尼亚斯与苏贝巴为大马士革王公之采邑（1218—1247年），无自主战事；萨利赫·阿尤布取之（1247年）（S201）', 'enwiki'),
        ('Ayyubid Yemen', '阿尤布家也门', 1174, 1229, 'i5_v1', AYY,
         'Tested (S184 C177, R4): Turanshah conquered Yemen for Saladin (1174), and the later rulers (Tughtakin, his sons, al-Mas\'ud Yusuf) were appointed from Cairo and paid tribute; '
         'the Rasulid deputy Nur al-Din Umar declared independence on al-Mas\'ud\'s death (1229) (the Rasulids, P00577): governors appointed and replaced by the sultan (V1) (S201)',
         '经检验（S184 C177，R4）：图兰沙为萨拉丁征服也门（1174年），其后诸统治者（图格塔金及其诸子、马苏德·优素福）皆由开罗任命并纳贡；马苏德卒时（1229年）拉苏勒家之副手努尔丁·欧麦尔宣布独立'
         '（拉苏勒王朝，P00577）：苏丹任免之总督（V1）（S201）', 'enwiki;' + IAYY),
        ('Ayyubid Damascus under al-Ashraf Musa and as-Salih Ismail', '阿什拉夫·穆萨与萨利赫·伊斯玛仪治下之阿尤布家大马士革', 1229, 1245, 'i5_v1', AYY,
         'Tested (S184 C177, R4): al-Ashraf Musa held the Jazira (from 1201) and Khilat by his father\'s grant and received Damascus from al-Kamil (1229); his brother as-Salih Ismail '
         'succeeded him (1237), lost Damascus to al-Kamil (1238), retook it (1239) and claimed the sultanate against as-Salih Ayyub, who took it (1245): appanages the heads of the '
         'house assigned and reassigned, and Ismail\'s seizure a claim to the sultanate in the civil war of P00541 (V1) (S201)',
         '经检验（S184 C177，R4）：阿什拉夫·穆萨以其父所授据杰济拉（1201年起）与希拉特，并自卡米勒处得大马士革（1229年）；其弟萨利赫·伊斯玛仪继之（1237年），失大马士革于卡米勒（1238年），'
         '复取之（1239年）并与萨利赫·阿尤布争苏丹之位，后者取之（1245年）：家族之首所授所夺之封地，伊斯玛仪之夺取则为P00541内战中对苏丹之位之争（V1）（S201）', 'enwiki;' + IAYY),
        ('Syrian Nizaris (the castles of Masyaf and Qadmus)', '叙利亚尼扎里派（马斯亚夫与卡德穆斯诸堡）', 1132, 1273, 'i5_v1', NIZ,
         'Tested (S184 C170, S201 D7 a): the Syrian Nizari castles were governed by chief da\'is sent from Alamut; Rashid al-Din Sinan (c. 1162–1193) acted somewhat independently of '
         'Alamut (Iranica, Daftary) and in effect independently (Bosworth), dealing with Saladin and the Crusaders, but Alamut appointed his successor and resumed close control; '
         'after Alamut fell (1256) the castles paid tribute to Baybars, who took them by 1273: chiefs appointed and replaced by Alamut (V1); Sinan\'s autonomy in the Nizari state\'s note (S201)',
         '经检验（S184 C170，S201 D7 a）：叙利亚尼扎里诸堡由阿拉穆特所遣之首席宣教师治理；拉希德丁·锡南（约1162—1193年）行事颇独立于阿拉穆特（伊朗百科全书，达夫塔里），实际上自主（博斯沃思），'
         '与萨拉丁及十字军往来，然阿拉穆特任命其继任者并恢复严密控制；阿拉穆特陷落（1256年）后诸堡向拜巴尔斯纳贡，后者于1273年前尽取之：阿拉穆特任免之首领（V1）（S201）', 'enwiki;' + ISIN + ';' + BNID)]:
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, region_id=WA, outcome=oc, related_polity_id=rel, reason_en=ren, reason_zh=rzh, source=src)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands passed to polities in the data (the Mamluks, the Mongols,
#     the Aq Qoyunlu, Venice); Cyprus before 1192 (Richard I and the Templars) is outside the polity's span.

# ------------------------------------------------------------------ 9. personal unions (§3.2) and relations
d.add_union('Antioch and Tripoli', '安条克—的黎波里联合', [(ANT, 1201, 1216), (TRI, 1201, 1216)], source=W,
            note_en='Bohemond IV, count of Tripoli from 1189, took Antioch on his father\'s death; broken by Raymond-Roupen (1216–1219).', note_zh='1189年起为的黎波里伯爵之博希蒙德四世于其父卒后取安条克；为雷蒙-鲁本所断（1216—1219年）。')
d.add_union('Antioch and Tripoli (restored)', '安条克—的黎波里联合（恢复）', [(ANT, 1219, 1268), (TRI, 1219, 1268)], source=W,
            note_en='Bohemond IV recovered Antioch (1219); his heirs held both until Baybars took Antioch (1268).', note_zh='博希蒙德四世收复安条克（1219年）；其后嗣兼领二国至拜巴尔斯取安条克（1268年）。')
d.add_union('Cyprus and Jerusalem (Aimery)', '塞浦路斯—耶路撒冷联合（阿马里克）', [(CYP, 1198, 1205), (JER, 1198, 1205)], source=W,
            note_en='Aimery of Cyprus was king of Jerusalem by marriage to Isabella I; the crowns parted at his death.', note_zh='塞浦路斯之阿马里克以娶伊莎贝拉一世为耶路撒冷王；其卒后两冠分离。')
d.add_union('Cyprus and Jerusalem (Lusignan)', '塞浦路斯—耶路撒冷联合（吕西尼昂）', [(CYP, 1268, 1291), (JER, 1268, 1291)], source=W,
            note_en='Hugh III and his sons held both crowns until the fall of Acre; the kings of Cyprus kept the title of Jerusalem afterwards.', note_zh='于格三世及其子兼领两冠至阿卡陷落；其后塞浦路斯诸王保耶路撒冷之号。')
for f_, t_, typ, s_, e_ in ((MAR_A, AYY, 'vassal_of', '1183', '1260'),):
    d.delete_relation(f_, t_, typ, s_, reason='the Ayyubid sultanate ends in 1250 (D1 a); re-entered to 1250, with Aleppo for 1250–1260', source=W)
REL = [(MAR_A, AYY, 'vassal_of', 1183, 1250, 'Yuluq Arslan and his successors were vassals of Saladin and his heirs.', '尤卢克·阿尔斯兰及其继者为萨拉丁及其后嗣之附庸。', 'probable'),
       (MAR_A, ALE, 'vassal_of', 1250, 1260, 'Under an-Nasir Yusuf\'s Syrian sultanate.', '在纳西尔·优素福之叙利亚苏丹国之下。', 'disputed'),
       (ANT, BYZ, 'vassal_of', 1138, 1143, 'Raymond swore fealty to John II (1138).', '雷蒙向约翰二世宣誓效忠（1138年）。', 'probable'),
       (ANT, BYZ, 'vassal_of', 1159, 1180, 'Manuel I\'s overlordship until his death; Antioch sent troops to his wars.', '曼努埃尔一世之宗主权至其卒；安条克遣兵从其征战。', 'probable'),
       (ANT, CIL, 'vassal_of', 1254, 1260, 'Bohemond VI under the influence of his father-in-law Hethum I.', '博希蒙德六世受其岳父海屯一世之左右。', 'disputed'),
       (ANT, ILK, 'vassal_of', 1260, 1268, 'Bohemond VI submitted to Hülegü.', '博希蒙德六世降于旭烈兀。', 'probable'),
       (ANT, MAM, 'merged_into', 1268, '', 'Baybars took Antioch.', '拜巴尔斯取安条克。', 'certain'),
       (JER, MAM, 'merged_into', 1291, '', 'The Mamluks took Acre and the last coastal towns.', '马穆鲁克取阿卡及最后之沿海诸城。', 'certain'),
       (TRI, JER, 'vassal_of', 1109, 1187, 'Bertrand became Baldwin I\'s vassal (1109).', '贝特朗成为鲍德温一世之附庸（1109年）。', 'probable'),
       (TRI, MAM, 'merged_into', 1289, '', 'Qalawun took Tripoli.', '嘉拉温取的黎波里。', 'certain'),
       (CYP, HRE, 'vassal_of', 1197, 1247, 'Aimery did homage to Henry VI for his crown; Frederick II claimed the overlordship until Innocent IV released the king (1247).', '阿马里克为其王冠向亨利六世行臣礼；腓特烈二世主张宗主权，至英诺森四世解除国王之臣属（1247年）。', 'disputed'),
       (CYP, GEN, 'vassal_of', 1374, 1464, 'Tribute to Genoa, which held Famagusta.', '向据有法马古斯塔之热那亚纳贡。', 'disputed'),
       (CYP, MAM, 'vassal_of', 1426, 1474, 'Tribute to the Mamluks after Khirokitia.', '希罗基蒂亚之后向马穆鲁克纳贡。', 'certain'),
       (CYP, VEN, 'merged_into', 1474, '', 'Venice governed the island from 1474 and annexed it formally in 1489.', '威尼斯自1474年治岛，1489年正式吞并。', 'probable'),
       (AYY, ZSY, 'vassal_of', 1171, 1174, 'Saladin governed Egypt in Nur al-Din\'s name until Nur al-Din\'s death.', '萨拉丁以努尔丁之名治埃及至努尔丁卒。', 'probable'),
       (AYY, MAM, 'succeeded_by', 1250, '', 'The Bahri mamluks took the sultanate after Turanshah\'s murder.', '图兰沙遇弑后伯海里马穆鲁克夺苏丹之位。', 'certain'),
       (ALE, AYY, 'split_from', 1193, '', 'Az-Zahir kept Aleppo on Saladin\'s death.', '萨拉丁卒，扎希尔保阿勒颇。', 'certain'),
       (ALE, AYY, 'vassal_of', 1201, 1250, 'The khutba for the sultans at Cairo for most of the period, while Aleppo made its own wars and treaties.', '其间多为开罗之苏丹诵呼图白，而阿勒颇自有战事与条约。', 'disputed'),
       (ALE, MON, 'merged_into', 1260, '', 'Hülegü took Aleppo.', '旭烈兀取阿勒颇。', 'certain'),
       (HAM, AYY, 'split_from', 1193, '', 'Al-Mansur kept Hama on Saladin\'s death.', '萨拉丁卒，曼苏尔保哈马。', 'certain'),
       (HAM, AYY, 'vassal_of', 1201, 1250, 'Under al-Adil and his successors.', '在阿迪勒及其继者之下。', 'probable'),
       (HAM, ALE, 'vassal_of', 1250, 1260, 'Under an-Nasir Yusuf\'s Syrian sultanate.', '在纳西尔·优素福之叙利亚苏丹国之下。', 'disputed'),
       (HAM, MAM, 'merged_into', 1260, '', 'A Mamluk vassal principality from 1260 (nominal end 1341).', '1260年起为马穆鲁克之附庸公国（名义终止于1341年）。', 'probable'),
       (HOM, AYY, 'split_from', 1193, '', 'Al-Mujahid kept Homs on Saladin\'s death.', '萨拉丁卒，穆贾希德保霍姆斯。', 'certain'),
       (HOM, AYY, 'vassal_of', 1201, 1248, 'Under al-Adil and his successors, with breaks in the civil wars.', '在阿迪勒及其继者之下，内战时有中断。', 'probable'),
       (HOM, ALE, 'merged_into', 1248, '', 'An-Nasir Yusuf took Homs.', '纳西尔·优素福取霍姆斯。', 'certain'),
       (DKR, AYY, 'split_from', 1218, '', 'Al-Mu\'azzam ruled Syria in his own name on al-Adil\'s death.', '阿迪勒卒，穆阿扎姆以己名统治叙利亚。', 'certain'),
       (DKR, AYY, 'merged_into', 1249, '', 'Kerak was handed to as-Salih Ayyub.', '卡拉克被献萨利赫·阿尤布。', 'certain'),
       (HKF, AYY, 'split_from', 1250, '', 'Al-Muwahhid ruled on his own after Turanshah\'s murder.', '图兰沙遇弑后穆瓦希德自主统治。', 'probable'),
       (HKF, ILK, 'vassal_of', 1260, 1335, 'A Mongol vassal state, like Artuqid Mardin.', '如阿尔图格家之马尔丁，为蒙古之附庸国。', 'probable'),
       (HKF, QQ, 'vassal_of', 1374, 1400, 'Tribute to the Qara Qoyunlu.', '向黑羊王朝纳贡。', 'disputed'),
       (HKF, TIM, 'vassal_of', 1400, 1447, 'Submission to Timur and homage to Shah Rukh.', '降于帖木儿，向沙哈鲁称臣。', 'probable'),
       (HKF, AQ, 'vassal_of', 1455, 1460, 'Acknowledged Uzun Hasan by treaty (1455).', '依约奉乌宗·哈桑为宗主（1455年）。', 'probable'),
       (HKF, AQ, 'merged_into', 1462, '', 'Uzun Hasan took Hisn Kayfa.', '乌宗·哈桑取希斯恩凯法。', 'certain'),
       (HKF, OTT, 'merged_into', 1524, '', 'Surrendered to the Ottoman governor of Diyarbakır.', '降于奥斯曼迪亚巴克尔总督。', 'probable'),
       (KER, AYY, 'split_from', 1250, '', 'Kerak\'s governor proclaimed al-Mughith after the Mamluk coup.', '马穆鲁克政变后卡拉克总督拥立穆吉斯。', 'probable'),
       (KER, MAM, 'merged_into', 1263, '', 'Baybars took Kerak.', '拜巴尔斯取卡拉克。', 'certain'),
       (MAY, AYY, 'split_from', 1250, '', 'Al-Kamil Muhammad ruled on his own after the end of the sultanate.', '苏丹国终结后卡米勒·穆罕默德自主统治。', 'probable'),
       (MAY, MON, 'vassal_of', 1253, 1260, 'Al-Kamil Muhammad submitted to Möngke at Karakorum.', '卡米勒·穆罕默德于哈拉和林降于蒙哥。', 'probable'),
       (MAY, MON, 'merged_into', 1260, '', 'Hülegü\'s army took Mayyafariqin.', '旭烈兀之军取马亚法里金。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags (§7c strict): none recorded
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ANT, PA, 'same', 'Q235030', 'Snapshots 1099–1271 (5.5–15.6 thousand km²) (date_check: the data has 1098–1268)', '快照1099—1271年（0.55万至1.56万平方公里）（date_check：本数据为1098—1268年）')
CW(JER, KJ, 'same', 'Q55502', 'Snapshots 1099–1293 (2.1–53.9 thousand km²) (date_check: the data ends in 1291)', '快照1099—1293年（0.21万至5.39万平方公里）（date_check：本数据止于1291年）')
CW(TRI, CT_, 'same', 'Q272033', 'Snapshots 1111–1293 (0.45–6.2 thousand km²) (date_check: the data has 1102–1289)', '快照1111—1293年（0.045万至0.62万平方公里）（date_check：本数据为1102—1289年）')
CW(CYP, KC, 'same', 'Q213638', 'Snapshots 1192–1491 (11.4–12.7 thousand km²) (date_check: the data ends in 1474, the nominal end 1489)', '快照1192—1491年（1.14万至1.27万平方公里）（date_check：本数据止于1474年，名义终止1489年）')
CW(AYY, AS, 'same', 'Q180114', 'Snapshots 1177–1249 (1.23–2.03 million km², with the appanages) (date_check: the data has 1171–1250)', '快照1177—1249年（123万至203万平方公里，含诸封地）（date_check：本数据为1171—1250年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region and period the Zengids (S198), Rum and Edessa (S199), Cilicia and the Artuqids (S200).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Islamic tradition of its region.', '本地区伊斯兰传统中之一般成就。')
CHR = g('C', 'Ordinary output in the Latin tradition of the East.', '东方拉丁传统中之一般成就。')
GC = g('C', 'Rule through the house and its military household.', '经家族与军事扈从统治。')
FEUG = g('C', 'A feudal monarchy over barons with castles of their own.', '统辖自有城堡之诸男爵之封建君主制。')
SC = g('C', 'Ordinary for the medieval Near East.', '中世纪近东之一般水平。')
FRS = g('D', 'A Latin minority ruling Eastern Christians and Muslims.', '拉丁少数统治东方基督徒与穆斯林。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
PORT = g('C', 'Coastal trade through the Italian merchants.', '经意大利商人之沿海贸易。')
RT = {}
RT[ANT] = [CC(g('B', 'Antioch and St Symeon on the Levant trade routes.', '安条克与圣西缅港居黎凡特商路之上。'), g('B', 'Took Cilicia, Latakia and the Aleppo marches.', '取奇里乞亚、拉塔基亚与阿勒颇边地。'), CHR, TC, FEUG, FRS),
           CC(PORT, g('D', 'Lost its army at Ager Sanguinis; ruled by regents.', '血地之战丧其军；由摄政统治。'), CHR, TC, g('D', 'Regencies of the kings of Jerusalem.', '耶路撒冷诸王之摄政。'), FRS),
           CC(PORT, g('C', 'Lost the east at Inab (1149).', '伊纳卜之战失东部（1149年）。'), CHR, TC, FEUG, FRS),
           CC(PORT, g('C', 'Beaten at Harim; held the city under Byzantine protection.', '败于哈里姆；在拜占庭保护下保城。'), CHR, TC, FEUG, FRS),
           CC(PORT, VAS, CHR, TC, g('D', 'A succession war and a shared prince with Tripoli.', '继承战争与同的黎波里共一亲王。'), FRS)]
RT[JER] = [CC(PORT, g('B', 'Took Jerusalem and the whole coast from Beirut to Ascalon.', '取耶路撒冷及自贝鲁特至阿什凯隆之全部沿海。'), g('B', 'The Holy Sepulchre and the pilgrim traffic.', '圣墓与朝圣往来。'), TC,
              g('C', 'An elective feudal kingship with the High Court.', '有高等法院之选立封建王权。'), FRS),
           CC(g('B', 'Acre and Tyre as ports of the Levant trade.', '阿卡与提尔为黎凡特贸易之港口。'), g('B', 'Took Ascalon; invaded Egypt; won at Montgisard.', '取阿什凯隆；攻埃及；胜于蒙吉萨。'),
              g('B', 'William of Tyre; the rebuilt Holy Sepulchre; Crusader art.', '提尔的威廉；重建之圣墓；十字军艺术。'), TC, g('B', 'The Assizes and a royal court of record.', '法典与王室法庭。'), FRS),
           CC(g('D', 'The kingdom reduced to Tyre.', '王国仅余提尔。'), g('C', 'Held Tyre; besieged and took Acre with the Third Crusade.', '保提尔；与第三次十字军围取阿卡。'), CHR, TC, g('D', 'Rival kings Guy and Conrad.', '居伊与康拉德二王相争。'), FRS),
           CC(g('B', 'Acre the chief Levantine port of the Italian trade.', '阿卡为意大利贸易之首要黎凡特港口。'), LOCW, CHR, TC, FEUG, FRS),
           CC(g('B', 'Acre\'s trade and the Italian communes.', '阿卡之贸易与意大利诸公社。'), g('D', 'Destroyed at La Forbie (1244).', '于拉佛比被歼（1244年）。'), CHR, TC,
              g('D', 'Absentee kings, regents and the War of the Lombards.', '不在位之君主、摄政与伦巴第人之战。'), FRS),
           CC(g('C', 'Acre\'s trade shrinking.', '阿卡之贸易日缩。'), VAS, CHR, TC, g('D', 'A disputed crown and Charles of Anjou\'s bailli.', '王冠之争与安茹的查理之执政官。'), FRS)]
RT[TRI] = [CC(AGR, g('C', 'Took Tortosa and blockaded Tripoli for seven years.', '取托尔托萨并封锁的黎波里七年。'), CHR, TC, FEUG, FRS),
           CC(g('C', 'Tripoli\'s silk and sugar and the coastal trade.', '的黎波里之丝绸、蔗糖与沿海贸易。'), LOCW, CHR, TC, FEUG, FRS),
           CC(PORT, LOCW, CHR, TC, g('C', 'Ruled with Antioch by one prince.', '与安条克由一亲王兼治。'), FRS),
           CC(PORT, VAS, CHR, TC, g('D', 'Commune, Genoa and the heiress at odds.', '公社、热那亚与女继承人相争。'), FRS)]
RT[CYP] = [CC(AGR, LOCW, CHR, TC, FEUG, FRS),
           CC(g('C', 'Sugar, wine and the ports of Famagusta and Limassol.', '蔗糖、葡萄酒与法马古斯塔及利马索尔诸港。'), LOCW, g('B', 'The Gothic cathedrals of Nicosia and Famagusta.', '尼科西亚与法马古斯塔之哥特式大教堂。'), TC, FEUG, FRS),
           CC(g('B', 'Famagusta the Levant entrepot after the fall of Acre.', '阿卡陷落后法马古斯塔为黎凡特之转口港。'), LOCW, g('B', 'Bellapais Abbey and the Frankish court.', '贝拉佩斯修道院与法兰克宫廷。'), TC,
              g('D', 'Amalric of Tyre\'s usurpation.', '提尔的阿马里克之篡政。'), FRS),
           CC(g('B', 'Famagusta among the richest ports of the Mediterranean.', '法马古斯塔跻身地中海最富之港。'), g('B', 'Took Corycus and Antalya; sacked Alexandria.', '取科里科斯与安塔利亚；劫亚历山大。'),
              g('B', 'The court of Hugh IV and Peter I; Gothic building.', '于格四世与彼得一世之宫廷；哥特式建筑。'), TC, FEUG, FRS),
           CC(g('C', 'Famagusta lost to Genoa.', '法马古斯塔失于热那亚。'), g('D', 'Beaten by Genoa; its king a hostage.', '败于热那亚；国王为人质。'), CHR, TC, FEUG, FRS),
           CC(g('C', 'Sugar estates; tribute to Cairo.', '蔗糖庄园；向开罗纳贡。'), VAS, CHR, TC, g('D', 'A civil war decided by Mamluk troops.', '由马穆鲁克军决定之内战。'), FRS)]
RT[AYY] = [CC(g('B', 'Egypt\'s revenue, the Red Sea and Indian trade.', '埃及之岁入，红海与印度贸易。'), g('A', 'Hattin and the reconquest of Jerusalem (1187).', '哈丁与收复耶路撒冷（1187年）。'),
              g('B', 'Madrasas and the Cairo Citadel.', '诸经学院与开罗城堡。'), TC, g('B', 'Sultan over a family confederation and the iqta\' system.', '统辖家族联合体与伊克塔制之苏丹。'), SC),
           CC(g('B', 'Egypt\'s revenue.', '埃及之岁入。'), LOCW, CU, TC, g('D', 'Saladin\'s sons at war over the sultanate.', '萨拉丁诸子争苏丹之位。'), SC),
           CC(g('B', 'Egypt\'s revenue and the Karimi trade.', '埃及之岁入与卡里米贸易。'), g('B', 'Took the Shah-Armen lands; held off Georgia.', '取沙赫-阿尔门之地；拒格鲁吉亚。'), g('B', 'Madrasas and the Citadel completed.', '诸经学院与城堡告成。'), TC,
              g('B', 'Al-Adil\'s sons in the main appanages.', '阿迪勒诸子据主要封地。'), SC),
           CC(g('B', 'Egypt\'s revenue and Red Sea trade.', '埃及之岁入与红海贸易。'), g('B', 'Beat the Fifth Crusade at Mansura (1221).', '于曼苏拉败第五次十字军（1221年）。'),
              g('B', 'The Kamiliyya and the scholars of Cairo.', '卡米利耶学院与开罗学者。'), TC, g('C', 'The head contending with the Syrian princes.', '家族之首与叙利亚诸王公相争。'), SC),
           CC(g('B', 'Egypt\'s revenue.', '埃及之岁入。'), g('B', 'Won at La Forbie; beat the Seventh Crusade.', '胜于拉佛比；败第七次十字军。'), CU, TC,
              g('C', 'Mamluk regiments in place of the princes.', '以马穆鲁克兵团代诸王公。'), SC)]
RT[ALE] = [CC(g('B', 'Aleppo on the routes to Iraq and Anatolia.', '阿勒颇居通伊拉克与安纳托利亚之商路。'), LOCW, g('B', 'The citadel of Aleppo and its madrasas.', '阿勒颇城堡及其诸经学院。'), TC, GC, SC),
           CC(g('B', 'Aleppo\'s trade.', '阿勒颇之贸易。'), LOCW, CU, TC, g('C', 'An atabeg\'s regency.', '阿塔伯克之摄政。'), SC),
           CC(g('B', 'Aleppo\'s trade.', '阿勒颇之贸易。'), LOCW, CU, TC, GC, SC),
           CC(g('B', 'Aleppo and Damascus.', '阿勒颇与大马士革。'), g('D', 'Beaten at al-Kura; fled the Mongols.', '败于库拉；逃避蒙古。'), CU, TC, g('C', 'A sultan over the Syrian princes.', '统辖叙利亚诸王公之苏丹。'), SC)]
RT[HAM] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC)]
RT[HOM] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, g('B', 'Beat the Khwarazmians three times (1241–1246).', '三败花剌子模人（1241—1246年）。'), CU, TC, GC, SC)]
RT[DKR] = [CC(g('B', 'Damascus and the Palestine trade.', '大马士革与巴勒斯坦之贸易。'), LOCW, g('B', 'Al-Mu\'azzam\'s scholarship and Jerusalem\'s buildings.', '穆阿扎姆之学术与耶路撒冷之建筑。'), TC, GC, SC),
           CC(AGR, LOCW, CU, TC, GC, SC)]
RT[HKF] = [CC(AGR, VAS, CU, TC, GC, SC), CC(g('C', 'The Siirt–Hisn Kayfa–Mardin route.', '锡尔特—希斯恩凯法—马尔丁商路。'), LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC)]
RT[KER] = [CC(AGR, LOCW, CU, TC, g('C', 'A prince with a Mamluk regiment.', '有马穆鲁克兵团之王公。'), SC)]
RT[MAY] = [CC(AGR, g('C', 'Held Mayyafariqin for two years against the Mongols.', '拒蒙古守马亚法里金两年。'), CU, TC, GC, SC)]
RSRC = {ANT: 'enwiki;' + BANT, JER: 'enwiki;' + BJER, TRI: 'enwiki;' + BCRU, CYP: 'enwiki;' + LOC, AYY: 'enwiki;' + BAYY, ALE: 'enwiki;' + IAYY, HAM: 'enwiki;' + IAYY,
        HOM: 'enwiki;' + IAYY, DKR: 'enwiki;' + IAYY, HKF: 'enwiki;' + IAYY, KER: 'enwiki', MAY: 'enwiki'}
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
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
