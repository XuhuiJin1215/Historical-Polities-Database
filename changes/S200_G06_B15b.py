"""S200 — S3-G06-B15b: the Artuqids, Cilicia, the Latin Empire and Trebizond, 1102–1461 (the Armenian Kingdom of Cilicia, the Latin Empire and
the Empire of Trebizond re-phased; adds the Artuqids of Hasankeyf (C165) and of Mardin (C166, with the V3 test under the Ilkhans), and the Kharput
tests C167: Balak's emirate 1112–1124 and the Kharput line 1185–1234).
PROPOSED 2026-11-17. Report notes/sessions/2026-11-17-S200-G06-B15b.md. Template: changes/S199_G06_B15a.py.
B15 was split by Xuhui's choice (S199): B15a applied in S199; B15b here.
West Asia Rules R1–R8 (standards v1.51). Batch size: 24 phases (W1 guide about 45); about 95 ruler rows researched.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 The Kharput line 1185–1234 (C167): 'a' added (own succession after Kara Arslan's line divided; independent between the Ayyubids and Rum, TDV
     1185–1233) | 'b' recorded i5_v3.
  D2 Balak's emirate at Kharput 1112–1124 (C167): 'a' added (his own wars: Gabras 1120, Joscelin 1122, Baldwin II 1123; Aleppo 1123–1124) |
     'b' recorded defer (one ruler with shifting holdings).
  D3 Mardin under the Ilkhans (C166, V3): 'a' one span 1106–1409, vassalage as relations (own succession and army; relations with the Mamluks of its
     own) | 'b' a dependency gap 1260–1335 (V3 fails while the Ilkhans directed its wars).

Run from the repo root:  python changes/S200_G06_B15b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S200')
CIL, LAT, TRE = 'P00550', 'P00559', 'P00560'
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in (CIL, LAT, TRE)}
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
BYZ, SEL, RUM, ANT, JER, GEO, ZEN, ZMO, ZSY, AYY, MON, ILK, MAM, QQ, TIM, OTT, BUL = (
    'P00176', 'P00471', 'P00493', 'P00500', 'P00501', 'P00445', 'P00518', 'P01911', 'P01912', 'P00541', 'P00561', 'P00598', 'P00590',
    'P00672', 'P00666', 'P00621', 'P00545')
TAG = ('S3-G06-B15b (S200): ', 'S3-G06-B15b（S200）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

TART, TSOK, TILG, TMAR, BART, BIBL, ILIS, BLES, ODB, NCE, EB11T, WHET, ANDR = (
    'tdv_artuklular', 'tdv_sokmen_b_artuk', 'tdv_ilgazi', 'tdv_mardin', 'britannica_artuqid', 'bartin_artuklu_bibliography', 'gordegir_ozbek_mardin',
    'britannica_lesser_armenia', 'odb_latin_empire', 'nce_latin_empire', 'eb1911_trebizond', 'whe_trebizond_timeline', 'androudis_trebizond_eagle')
TDV = 'TDV İslâm Ansiklopedisi (Türkiye Diyanet Vakfı), '
for args in [
        (TART, TDV + '"ARTUKLULAR" (read through search extracts of the Küre Ansiklopedi copy and TDV\'s related-articles list)',
         'https://islamansiklopedisi.org.tr/artuklular', DATE,
         'Read through search extracts: the Artuqids ruled in three branches, Hısnıkeyfâ (Hasankeyf), Mardin and Harput; "1. Hısnıkeyfâ Kolu (1102-1232)", "2. Mardin Kolu '
         '(1106-1409)"; on Sökmen\'s death (October 1104) his son İbrâhim succeeded and had to submit to his uncle İlgazi; on İbrâhim\'s death (1108) his brother Dâvud followed; '
         'İlgazi took Mardin from İbrâhim and founded the Mardin branch; in Melik Mesud\'s time al-Kamil took Amid and then Hısnıkeyfâ, ending that branch (630/1232). The '
         'related-articles list gives Sökmen as founder of the Hısnıkeyfâ branch (1102-1104) and İlgazi as founder and first ruler of the Mardin beylik (1106-1122).'),
        (TSOK, TDV + 'A. Sevim, "SÖKMEN b. ARTUK" (read through search extracts of the Küre Ansiklopedi copy)', 'https://islamansiklopedisi.org.tr/sokmen-b-artuk', DATE,
         'Read through search extracts: founder of the Hısnıkeyfâ branch (1102-1104); Mûsâ of Mosul promised him Hısnıkeyfâ and 10,000 dinars for help against Çökürmüş, and '
         'Sökmen received the fortress from Mûsâ\'s deputies (495/1102), founding the first Artuqid beylik; he then professed allegiance to Sultan Muhammad Tapar.'),
        (TILG, TDV + 'A. Sevim, "İLGAZİ, Necmeddin" (read through search extracts of the Küre Ansiklopedi copy)', 'https://islamansiklopedisi.org.tr/ilgazi-necmeddin', DATE,
         'Read through search extracts: founder and first ruler of the Mardin Artuqid beylik (1106-1122); he went to Mardin, then held by his nephew İbrâhim, took over the '
         'government and founded the Mardin branch ("Tabaka-i İlgāziyye") as a subject of the Seljuk state; he won at Ager Sanguinis (28 June 1119).'),
        (TMAR, TDV + '"MARDİN" (read through a search extract of the Küre Ansiklopedi copy)', 'https://islamansiklopedisi.org.tr/mardin', DATE,
         'Read through a search extract: Mardin passed to the Artuqids from 496 (1103) under the Hısnıkeyfâ branch; on Sökmen\'s death (498/1104) his son İbrâhim held Mardin; '
         'İlgazi later took Mardin from İbrâhim and founded the Mardin Artuqid branch (500/1106), which lasted about three centuries.'),
        (BART, 'Encyclopaedia Britannica, "Artuqid dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Artuqid-dynasty', DATE,
         'Read through a search extract: a Turkmen dynasty that ruled Diyarbakır through two branches, at Hisn Kayfa and Amid (1098-1232) and at Mardin and Mayyafariqin '
         '(1104-1408); Ilghazi won control of all Diyarbakır by 1118; the Mardin branch continued under the Mongols until 1408, when the Kara Koyunlu displaced it.'),
        (BIBL, 'Bartın University repository, "Artuklular Beyliği üzerine Türkiye\'de yapılmış çalışmalar hakkında bir bibliyografya denemesi" (read through a search extract of the abstract)',
         'https://acikerisim.bartin.edu.tr/handle/11772/16212', DATE,
         'Read through a search extract of the abstract: the Artuqids divided into three branches; Mardin Artuqids (1106-1409), Hısn-ı Keyfa Artuqids (1102-1232) and Harput '
         'Artuqids (1112-1124 and 1185-1233); by 1234 only the Mardin branch survived.'),
        (ILIS, 'E. Gördegir and S. Özbek, "The Mongol Siege of Mardin and Ilkhanid-Artuqid Relations from Hulagu to Öljeitü", Journal of History and Future 4/3 (2018), '
               'with L. Ilisch, Geschichte der Artuqidenherrschaft von Mardin zwischen Mamluken und Mongolen, 1260-1410 (Münster dissertation, cited there) (read through search extracts)',
         'https://dergipark.org.tr/tr/download/article-file/596705', DATE,
         'Read through search extracts: after the Mongol siege of Mardin the Artuqids Kara Arslan (1260-1292), Necmeddin Gazi II and Melik Salih (1312-1364) ruled under the '
         'Ilkhans; Ilisch\'s title treats Artuqid rule at Mardin as lying between the Mamluks and the Mongols, 1260-1410; a 2025 article (Avrasya Uluslararası Araştırmalar '
         'Dergisi 13/46) combines the Artuqid-Ilkhanid and Artuqid-Mamluk relations.'),
        (BLES, 'Encyclopaedia Britannica, "Armenia: Lesser Armenia" (read through a search extract)', 'https://www.britannica.com/place/Armenia/Lesser-Armenia', DATE,
         'Read through a search extract: one of Gagik II\'s lieutenants, Ruben, established himself about 1080 at Bardzrberd in the Taurus Mountains; the barons Constantine I '
         '(1092-1100), Thoros I (1100-29) and Levon I (1129-39) enlarged their domains, by 1132 holding Vahka, Sis, Anazarbus, Mamistra, Adana and Tarsus; John II Comnenus '
         'annexed the whole of Cilicia in 1137-38; Thoros II (1145-68) and Mleh (1170-75) restored Armenian rule; Lajazzo fell in 1347, the plain in 1359, and Sis in 1375.'),
        (ODB, 'Oxford Dictionary of Byzantium, "Latin Empire" (read through the Koç University library guide extract)', 'https://libguides.ku.edu.tr/byzantineconstantinople/siege-constantinople1204', DATE,
         'Read through a search extract: the name conventionally applied to the political successor of the Byzantine state founded at Constantinople on 13 April 1204 by the '
         'Latins of the Fourth Crusade, lasting until 25 July 1261; contemporaries called it Romania or Imperium Constantinopolitanum; twelve electors chose Baldwin of Flanders.'),
        (NCE, 'New Catholic Encyclopedia, "Latin Empire of Constantinople" (encyclopedia.com) (read through a search extract)',
         'https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/latin-empire-constantinople', DATE,
         'Read through a search extract: the state created on the ruins of the Byzantine Empire by members of the Fourth Crusade in 1204, lasting until 1261; essentially a '
         'feudal monarchy with Byzantine trappings, uniquely with a form of written constitution; Henry of Hainault (1206-1216) the ablest emperor.'),
        (EB11T, 'Encyclopaedia Britannica (1911), H. F. Tozer, "Trebizond" (en.wikisource; read through a search extract)', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Trebizond', DATE,
         'Read through a search extract: after the Latin capture of Constantinople Alexius Comnenus, with Iberian (Georgian) mercenaries, entered Trebizond, was acknowledged as '
         'sovereign and took the title of Grand Comnenus; the empire he founded lasted until 1461, when Mehmed II took the city.'),
        (WHET, 'World History Encyclopedia, "Empire of Trebizond" timeline (read through a search extract)', 'https://www.worldhistory.org/timeline/Empire_of_Trebizond/', DATE,
         'Read through a search extract: founded in 1204 by Alexios I and his brother David with help from Queen Tamar of Georgia; Nicaea defeated Trebizond and the Seljuks took '
         'Sinope in 1214; Manuel I retook Sinope (1254); in 1282 John II formally renounced the title of Roman emperor.'),
        (ANDR, 'P. Androudis, "Présence de l\'aigle bicéphale en Trebizonde et dans la principauté grecque de Théodoro en Crimée (XIVe-XVe siècles)", Byzantiaka 34 (2017), 179-218 '
               '(cited by enwiki; with S. Topalidis, pontosworld.com, read through search extracts)',
         'http://histsociety.web.auth.gr/7.%CE%91%CE%BD%CE%B4%CF%81%CE%BF%CF%8D%CE%B4%CE%B7%CF%82-2017.pdf', DATE,
         'Read through search extracts: from the mid-14th century double-headed eagles appear on Trapezuntine coins and on Catalan charts, where the eagle marks Trebizond; '
         'portolans of the 14th-15th centuries use the double-headed eagle (silver or gold on red) as the symbol of Trebizond; a 1421 source shows a yellow flag with a red '
         'single-headed eagle.')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    if abs(int(e) - int(s)) + 1 > 150 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Long phase: ' + nen, '长阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SP(s, e, src, en, zh, cert='probable', sp='circa', ep='circa', tag=True):
    return {'start': s, 'end': e, 'start_precision': sp, 'end_precision': ep, 'certainty': cert, 'source': src,
            'note_en': ((TAG[0] if tag else '') + en).strip(), 'note_zh': ((TAG[1] if tag else '') + zh).strip()}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; Harput a hand point)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.hasankeyf', 'Hisn Kayfa', '希斯恩凯法', 'Hasankeyf, Batman', '巴特曼省哈桑凯伊夫', 'TUR', '37.7147', '41.4131', 'Q756957',
         'Fortress town on the Tigris, first seat of the Artuqids of Hasankeyf (1102–1183)', '底格里斯河畔之要塞城镇，哈桑凯伊夫阿尔图格家首个驻地（1102—1183年）'),
        ('place.mardin', 'Mardin', '马尔丁', 'Mardin', '马尔丁', 'TUR', '37.3131', '40.735', 'Q188022', 'Seat of the Artuqids of Mardin (1106–1409)', '马尔丁阿尔图格家之驻地（1106—1409年）'),
        ('place.harput', 'Kharput', '哈尔普特', 'Harput, Elazığ', '埃拉泽省哈尔普特', 'TUR', '38.7067', '39.2556', 'Q8195601',
         'Kharberd (Hisn Ziyad), seat of Balak (1112–1124) and of the Kharput Artuqids (1185–1234) (hand point; the enwiki API has no coordinates)',
         '哈尔贝尔德（希斯恩齐亚德），巴拉克（1112—1124年）与哈尔普特阿尔图格家（1185—1234年）之驻地（手标；英文维基API无坐标）'),
        ('place.vahka', 'Vahka', '瓦赫卡', 'Feke, Adana', '阿达纳省费凯', 'TUR', '37.815', '35.9125', 'Q1430807', 'Taurus fortress, an early seat of the Rubenid princes',
         '托罗斯山区要塞，鲁本家诸亲王之早期驻地'),
        ('place.tarsus', 'Tarsus', '塔尔苏斯', 'Tarsus, Mersin', '梅尔辛省塔尔苏斯', 'TUR', '36.9165', '34.8951', 'Q134287', 'City of the Cilician plain, a Rubenid seat in the 12th century',
         '奇里乞亚平原之城，12世纪鲁本家之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.sis', '37.45', '35.8', 'Q926426'), ('place.trebizond', '41.005', '39.7225', 'Q45301'), ('place.constantinople', '41.0125', '28.98', 'Q16869')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S200)')

# ------------------------------------------------------------------ 1. adds (chronological)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Artuqids of Hasankeyf (S184 C165)
HA_EN = ('S184 C165. The Artuqid emirate of Hisn Kayfa (Hasankeyf) on the Tigris, the line of Sökmen son of Artuq, from 1183 with its seat at Amid. Starts in 1102, when Musa of '
         'Mosul gave Sökmen the fortress for his help against Jokermish and Sökmen took it from Musa\'s deputies (TDV, 495/1102; Britannica counts the branch from 1098, Sökmen\'s '
         'first holding at Saruj); he professed allegiance to Muhammad Tapar and beat the Crusaders at Harran (1104). His sons Ibrahim and Dawud acknowledged their uncle Ilghazi '
         'as head of the house (to 1122), but kept their own succession, troops and wars (Dawud took Kharput in 1124 and Siirt in 1131 and fought Timurtash and Zengi); the Zengid '
         'overlordship under Nur al-Din and the Ayyubid one from 1183 left the succession to the house. Kharput went to a separate line of Kara Arslan\'s son Abu Bakr in 1185 '
         '(P{KHA}). Saladin gave Amid to Nur al-Din Muhammad (1183), and the court of Nasir al-Din Mahmud there produced al-Jazari\'s Book of Ingenious Mechanical Devices (1206). '
         'Ends in 1232, when the Ayyubid al-Kamil took Amid and then Hisn Kayfa from al-Malik al-Mas\'ud Mawdud (TDV). ' + T_A[0] + '1102 (Ibn al-Qalanisi; Ibn al-Athir; '
         'Matthew of Edessa on Harran 1104).')
HA_ZH = ('S184 C165。底格里斯河畔希斯恩凯法（哈桑凯伊夫）之阿尔图格家埃米尔国，阿尔图格之子索克曼一系，1183年起驻阿米德。以1102年为始：时摩苏尔之穆萨酬索克曼助其拒焦克尔米什，以此要塞相许，索克曼自穆萨之副将手中接收之'
         '（土耳其宗教基金会伊斯兰百科全书，495年/1102年；大英百科全书以索克曼最初据有萨鲁季之1098年起算）；其向穆罕默德·塔帕尔称臣，于哈兰败十字军（1104年）。其子易卜拉欣与达乌德奉其叔伊尔加齐为家族之首（至1122年），然自有继承、军队与战事'
         '（达乌德1124年取哈尔普特，1131年取锡尔特，与提木尔塔什及赞吉交战）；努尔丁时之赞吉宗主权与1183年起之阿尤布宗主权皆未夺其家族之继承。1185年哈尔普特归卡拉·阿尔斯兰之子阿布·伯克尔另立之一系（P{KHA}）。'
         '萨拉丁以阿米德授努尔丁·穆罕默德（1183年），纳西尔丁·马哈茂德于彼之宫廷产生贾扎里之《精巧机械装置知识之书》（1206年）。1232年阿尤布家之卡米勒自马利克·马苏德·毛杜德手中先取阿米德、后取希斯恩凯法而终（土耳其宗教基金会伊斯兰百科全书）。'
         + T_A[1] + '1102年（伊本·盖拉尼西；伊本·艾西尔；埃德萨的马太记1104年哈兰之战）。')
HAS = add('has', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Artuqids', 'name_zh': '阿尔图格王朝', 'qualifier_en': 'Hasankeyf', 'qualifier_zh': '哈桑凯伊夫',
                  'enwiki': 'Artuqids', 'wikidata': 'Q1133431', 'founder_en': 'Sökmen', 'founder_zh': '索克曼'},
          [SP(1102, 1232, 'enwiki;' + TART + ';' + TSOK + ';' + BART, HA_EN, HA_ZH, sp='exact', ep='exact')],
          [P(1102, 1144, 'Sökmen and his sons', '索克曼及其诸子',
             'From the taking of Hisn Kayfa (1102): Harran (1104), Ibrahim and Dawud under Ilghazi\'s headship, Kharput (1124), Siirt (1131), the wars with Timurtash and Zengi, until Dawud\'s death (1144).',
             '自取希斯恩凯法（1102年）起：哈兰（1104年），伊尔加齐为家族之首时之易卜拉欣与达乌德，哈尔普特（1124年），锡尔特（1131年），与提木尔塔什及赞吉之战，至达乌德卒（1144年）止。'),
           P(1144, 1183, 'Kara Arslan and Nur al-Din Muhammad', '卡拉·阿尔斯兰与努尔丁·穆罕默德',
             'From Kara Arslan\'s accession (1144): the alliance with Joscelin II, Nur al-Din\'s overlordship, Kara Arslan\'s translation of Dioscorides, until Saladin gave Amid to Nur al-Din Muhammad (1183).',
             '自卡拉·阿尔斯兰即位（1144年）起：与乔斯林二世结盟，努尔丁之宗主权，卡拉·阿尔斯兰主持之迪奥斯科里德斯译本，至萨拉丁以阿米德授努尔丁·穆罕默德（1183年）止。'),
           P(1183, 1232, 'The emirs of Amid', '阿米德诸埃米尔',
             'From the grant of Amid (1183): the Kharput line apart (1185), Sökmen II, Nasir al-Din Mahmud\'s court and al-Jazari (1206), Ayyubid overlordship, until al-Kamil took Amid and Hisn Kayfa (1232).',
             '自授阿米德（1183年）起：哈尔普特一系分立（1185年），索克曼二世，纳西尔丁·马哈茂德之宫廷与贾扎里（1206年），阿尤布宗主权，至卡米勒取阿米德与希斯恩凯法（1232年）止。')],
          'enwiki;' + TART, TAG[0] + 'S184 C165')

# --- Artuqids of Mardin (S184 C166; D3 a)
MA_EN = ('S184 C166. The Artuqid emirate of Mardin, the line of Ilghazi son of Artuq ("Tabaqa-i Ilghaziyya"), with Mayyafariqin from 1118 to 1185. Starts in 1106, when Ilghazi, '
         'dismissed as shihna of Baghdad and head of the house since Sökmen\'s death (1104), took Mardin from his nephew Ibrahim (TDV "İlgazi" and "Mardin": 500/1106; enwiki '
         '"Ilghazi" has 1108, Britannica counts the branch from 1104). Ilghazi took Aleppo at its notables\' call (1118), destroyed the army of Antioch at Ager Sanguinis (1119) and '
         'led the Muslim coalition beaten at Didgori (1121); his son Timurtash lost Aleppo (1125) and accepted Zengi\'s hegemony. Under the Zengids of Mosul and from 1183 the Ayyubids '
         'the emirs kept their succession and troops (Saladin took Mayyafariqin in 1185); Artuq Arslan (1203–1239) took the title al-Malik and built the mosque of Dunaysir. '
         'After an eight-month Mongol siege Qara Arslan submitted to Hülegü (1260): the Mardin kings ruled under the Ilkhans with their own succession and army, between the Ilkhans '
         'and the Mamluks (Ilisch) (S200 D3 a: one span). After the Ilkhanate broke up (1335) al-Salih Mahmud ruled to 1364; Isa submitted to the Qara Qoyunlu (1384) and to '
         'Timur (1394). Ends in 1409, when Qara Yusuf took Mardin and the last king, al-Salih Ahmad, left for Mosul (TDV; Britannica has 1408). ' + T_A[0] + '1106 (Ibn al-Azraq, '
         'Tarikh Mayyafariqin; Ibn al-Qalanisi; coins).')
MA_ZH = ('S184 C166。马尔丁之阿尔图格家埃米尔国，阿尔图格之子伊尔加齐一系（“伊尔加齐之层”），1118至1185年兼有马亚法里金。以1106年为始：时伊尔加齐被免巴格达沙赫纳之职，自索克曼卒（1104年）起为家族之首，自其侄易卜拉欣手中取马尔丁'
         '（土耳其宗教基金会伊斯兰百科全书“伊尔加齐”与“马尔丁”：500年/1106年；英文维基“伊尔加齐”作1108年，大英百科全书以1104年起算）。伊尔加齐应阿勒颇显贵之请取其城（1118年），于血地之战歼安条克军（1119年），统穆斯林联军而败于迪德戈里（1121年）；'
         '其子提木尔塔什失阿勒颇（1125年），受赞吉之霸权。诸埃米尔于摩苏尔赞吉家及1183年起阿尤布家之下保有继承与军队（萨拉丁1185年取马亚法里金）；阿尔图格·阿尔斯兰（1203—1239年）取马利克之号，建杜奈西尔清真寺。'
         '蒙古围城八月后卡拉·阿尔斯兰降于旭烈兀（1260年）：马尔丁诸王于伊利汗下自有继承与军队，周旋于伊利汗国与马穆鲁克之间（伊利施）（S200 D3 a：一个时段）。伊利汗国瓦解（1335年）后萨利赫·马哈茂德治至1364年；'
         '伊萨降于黑羊王朝（1384年）与帖木儿（1394年）。1409年卡拉·优素福取马尔丁、末王萨利赫·艾哈迈德奔摩苏尔而终（土耳其宗教基金会伊斯兰百科全书；大英百科全书作1408年）。' + T_A[1] + '1106年（伊本·阿兹拉克《马亚法里金史》；伊本·盖拉尼西；钱币）。')
MAR = add('mar', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Artuqids', 'name_zh': '阿尔图格王朝', 'qualifier_en': 'Mardin', 'qualifier_zh': '马尔丁',
                  'enwiki': 'Artuqids', 'wikidata': 'Q1133431', 'founder_en': 'Ilghazi', 'founder_zh': '伊尔加齐'},
          [SP(1106, 1409, 'enwiki;' + TART + ';' + TILG + ';' + TMAR + ';' + BART + ';' + ILIS, MA_EN, MA_ZH, sp='exact', ep='exact')],
          [P(1106, 1122, 'Ilghazi', '伊尔加齐',
             'From the taking of Mardin (1106): Mayyafariqin (1118), Aleppo (1118), Ager Sanguinis (1119), Didgori (1121), until Ilghazi\'s death (1122).',
             '自取马尔丁（1106年）起：马亚法里金（1118年），阿勒颇（1118年），血地之战（1119年），迪德戈里（1121年），至伊尔加齐卒（1122年）止。'),
           P(1122, 1176, 'Timurtash and Alpi', '提木尔塔什与阿尔皮',
             'From Ilghazi\'s death (1122): Aleppo held and lost (1124–1125), Zengi\'s hegemony, Hattakh (1137), Nur al-Din\'s and Mosul\'s overlordship, until Alpi\'s death (1176).',
             '自伊尔加齐卒（1122年）起：阿勒颇之得失（1124—1125年），赞吉之霸权，哈塔赫（1137年），努尔丁与摩苏尔之宗主权，至阿尔皮卒（1176年）止。'),
           P(1176, 1239, 'Under the Ayyubids', '阿尤布家之下',
             'From Ilghazi II\'s accession (1176): Saladin\'s overlordship, Mayyafariqin lost (1185), Yuluq Arslan, Artuq Arslan\'s Dunaysir, the Khwarazmians and Rum, until Artuq Arslan\'s death (1239).',
             '自伊尔加齐二世即位（1176年）起：萨拉丁之宗主权，失马亚法里金（1185年），尤卢克·阿尔斯兰，阿尔图格·阿尔斯兰之杜奈西尔，花剌子模与罗姆，至阿尔图格·阿尔斯兰卒（1239年）止。'),
           P(1239, 1260, 'Najm al-Din Ghazi I', '纳吉姆丁·加齐一世',
             'From Ghazi I\'s accession (1239): the end of the Ayyubid order, the Mongol advance, until the siege of Mardin and Ghazi\'s death (1260).',
             '自加齐一世即位（1239年）起：阿尤布秩序之终，蒙古之推进，至马尔丁之围与加齐卒（1260年）止。'),
           P(1260, 1335, 'Under the Ilkhans', '伊利汗国之下',
             'From Qara Arslan\'s submission (1260): the Mardin kings between the Ilkhans and the Mamluks, Ghazi II, al-Salih Mahmud, until the Ilkhanate broke up (1335).',
             '自卡拉·阿尔斯兰降附（1260年）起：周旋于伊利汗国与马穆鲁克之间之马尔丁诸王，加齐二世，萨利赫·马哈茂德，至伊利汗国瓦解（1335年）止。'),
           P(1335, 1409, 'The last kings', '末代诸王',
             'From the Ilkhanate\'s collapse (1335): al-Salih Mahmud\'s long reign, Dawud II, Isa\'s madrasa, the Qara Qoyunlu (1384) and Timur (1394), until Qara Yusuf took Mardin (1409).',
             '自伊利汗国瓦解（1335年）起：萨利赫·马哈茂德之长期统治，达乌德二世，伊萨之经学院，黑羊王朝（1384年）与帖木儿（1394年），至卡拉·优素福取马尔丁（1409年）止。')],
          'enwiki;' + TART, TAG[0] + 'S184 C166 (D3 a)')

# --- Balak's emirate (S184 C167; D2 a)
BA_EN = ('S184 C167 (S200 D2 a). The emirate of Nur al-Dawla Balak, son of Bahram son of Artuq, centred on Kharput. Balak had held Saruj (to 1101); starts in 1112, when he took '
         'Kharput (enwiki; the Bartın bibliography dates the Harput branch 1112–1124; the Çubuk beys had held it as a Seljuk iqta\', X0712). He married the widow of Kilij Arslan I, '
         'with the Danishmendids beat the Mengujekids and Constantine Gabras (1120), and as head of the house after Ilghazi captured Joscelin I (1122) and Baldwin II of Jerusalem '
         '(1123) and held Aleppo (1123–1124). Ends in 1124, when he was killed besieging Manbij (6 May 1124); Kharput passed to Dawud of Hasankeyf. ' + T_A[0] + '1112 (Ibn '
         'al-Qalanisi; Matthew of Edessa; Fulcher of Chartres on Baldwin II\'s capture).')
BA_ZH = ('S184 C167（S200 D2 a）。阿尔图格之孙、巴赫拉姆之子努尔·道拉·巴拉克之埃米尔国，以哈尔普特为中心。巴拉克曾据萨鲁季（至1101年）；以1112年为始：时其取哈尔普特（英文维基；巴尔滕大学书目以哈尔普特一系为1112—1124年；此前丘布克诸贝伊以塞尔柱采邑据之，X0712）。'
         '其娶基利杰·阿尔斯兰一世之遗孀，与达尼什曼德家败门居切克家与君士坦丁·加布拉斯（1120年），伊尔加齐卒后为家族之首，擒乔斯林一世（1122年）与耶路撒冷之鲍德温二世（1123年），据阿勒颇（1123—1124年）。'
         '1124年其围曼比季时阵亡（1124年5月6日）而终；哈尔普特归哈桑凯伊夫之达乌德。' + T_A[1] + '1112年（伊本·盖拉尼西；埃德萨的马太；沙特尔的富尔彻记鲍德温二世被擒）。')
BAL = add('bal', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Artuqids', 'name_zh': '阿尔图格王朝', 'qualifier_en': 'Balak', 'qualifier_zh': '巴拉克',
                  'enwiki': 'Belek Ghazi', 'wikidata': 'Q6099311', 'founder_en': 'Balak', 'founder_zh': '巴拉克'},
          [SP(1112, 1124, 'enwiki;' + BIBL, BA_EN, BA_ZH, sp='exact', ep='exact')],
          [P(1112, 1124, 'Balak', '巴拉克',
             'The whole polity: from the taking of Kharput (1112): the war with Gabras (1120), Joscelin I (1122) and Baldwin II (1123) captured, Aleppo, until Balak fell at Manbij (1124).',
             '整个政权：自取哈尔普特（1112年）起：与加布拉斯之战（1120年），擒乔斯林一世（1122年）与鲍德温二世（1123年），阿勒颇，至巴拉克战死于曼比季（1124年）止。')],
          'enwiki;' + BIBL, TAG[0] + 'S184 C167 (D2 a: Balak)')

# --- Artuqids of Kharput (S184 C167; D1 a)
KH_EN = ('S184 C167 (S200 D1 a). The Artuqid emirate of Kharput, the line of Imad al-Din Abu Bakr son of Kara Arslan. Kharput belonged to the Hasankeyf line from 1124; starts in '
         '1185, when on Nur al-Din Muhammad\'s death Abu Bakr held Kharput against his nephew Sökmen II and founded a line with its own succession (enwiki: independent from 1185; '
         'the Bartın bibliography: 1185–1233), steering between the Ayyubids and the Rum sultans. Ends in 1234, when the Rum sultan Kayqubad I took Kharput from Artuq Shah. '
         + T_A[0] + '1185 (Ibn al-Athir; coins and inscriptions of Kharput).')
KH_ZH = ('S184 C167（S200 D1 a）。哈尔普特之阿尔图格家埃米尔国，卡拉·阿尔斯兰之子伊马德丁·阿布·伯克尔一系。哈尔普特自1124年属哈桑凯伊夫一系；以1185年为始：时努尔丁·穆罕默德卒，阿布·伯克尔据哈尔普特拒其侄索克曼二世，另立自有继承之一系'
         '（英文维基：1185年起独立；巴尔滕大学书目：1185—1233年），周旋于阿尤布家与罗姆苏丹之间。1234年罗姆苏丹凯库巴德一世自阿尔图格沙手中取哈尔普特而终。' + T_A[1] + '1185年（伊本·艾西尔；哈尔普特之钱币与铭文）。')
KHA = add('kha', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Artuqids', 'name_zh': '阿尔图格王朝', 'qualifier_en': 'Kharput', 'qualifier_zh': '哈尔普特',
                  'enwiki': 'Artuqids', 'wikidata': 'Q1133431', 'founder_en': 'Imad al-Din Abu Bakr', 'founder_zh': '伊马德丁·阿布·伯克尔'},
          [SP(1185, 1234, 'enwiki;' + BIBL, KH_EN, KH_ZH, sp='exact', ep='exact')],
          [P(1185, 1234, 'Abu Bakr and his heirs', '阿布·伯克尔及其后嗣',
             'The whole polity: from the division (1185): Abu Bakr, Ibrahim, Ahmad Khidr between the Ayyubids and Rum, until Kayqubad I took Kharput (1234).',
             '整个政权：自分立（1185年）起：阿布·伯克尔，易卜拉欣，周旋于阿尤布家与罗姆之间之艾哈迈德·希德尔，至凯库巴德一世取哈尔普特（1234年）止。')],
          'enwiki;' + BIBL, TAG[0] + 'S184 C167 (D1 a: the Kharput line)')
for pid in (HAS,):
    sp_ = d.spans(pid)[0]
    d.set_span(pid, 1, note_en=sp_['note_en'].replace('{KHA}', KHA[1:]), note_zh=sp_['note_zh'].replace('{KHA}', KHA[1:]), source=sp_['source'])

# ------------------------------------------------------------------ 1b. names
NAMES = [(HAS, 'historiographic', 'Artuqids of Amid', '阿米德阿尔图格家', '1183', '1232', 'After the seat from 1183', '依1183年后之驻地'),
         (HAS, 'alternative', 'Artuqids of Hisn Kayfa', '希斯恩凯法阿尔图格家', '', '', 'After the first seat', '依最初之驻地'),
         (MAR, 'alternative', 'Artuqids of Mardin and Mayyafariqin', '马尔丁与马亚法里金阿尔图格家', '', '', 'Britannica\'s name for the branch', '大英百科全书对此支之称'),
         (MAR, 'historiographic', 'Ilghazids', '伊尔加齐家', '', '', 'After the founder (Tabaqa-i Ilghaziyya)', '依创立者（伊尔加齐之层）'),
         (CIL, 'alternative', 'Lesser Armenia', '小亚美尼亚', '', '', 'Britannica\'s name (Little Armenia, Armenia Minor)', '大英百科全书之称（小亚美尼亚）'),
         (CIL, 'alternative', 'Cilician Armenia', '奇里乞亚亚美尼亚', '', '', 'A common English name', '常见英文名'),
         (LAT, 'official', 'Empire of Romania', '罗马尼亚帝国', '', '', 'Imperium Romaniae, one of the names the emperors used (also Imperium Constantinopolitanum)',
          '罗马尼亚帝国（Imperium Romaniae），诸帝所用名称之一（亦称君士坦丁堡帝国）'),
         (LAT, 'alternative', 'Latin Empire of Constantinople', '君士坦丁堡拉丁帝国', '', '', 'A common English name', '常见英文名'),
         (TRE, 'alternative', 'Trapezuntine Empire', '特拉布宗帝国', '', '', 'A common English name', '常见英文名')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Armenian Kingdom of Cilicia (P00550)
CI_EN = ('The Armenian principality and from 1198 kingdom of Cilicia, of the Rubenid and from 1226 the Hethumid house. Starts c. 1080, when Ruben, a lieutenant of Gagik II, '
         'established himself at Bardzrberd in the Taurus (Britannica; enwiki 1080; the start rests on later Armenian chronicles, so the year is approximate). Constantine I, '
         'Thoros I and Leo I took Vahka, Sis, Anazarbus and the cities of the plain from the Byzantines (by 1132). Ends its first span in 1137, when John II Komnenos annexed '
         'Cilicia and carried Leo I and his sons to Constantinople (Britannica: 1137–38). ' + T_A[0] + 'c. 1100 (Matthew of Edessa; the chroniclers of the First Crusade on '
         'Constantine I).')
CI_ZH = ('鲁本家、1226年起海屯家之奇里乞亚亚美尼亚公国，1198年起为王国。约以1080年为始：时加吉克二世之部将鲁本据托罗斯山中之巴尔兹贝尔德（大英百科全书；英文维基作1080年；此起始据后出之亚美尼亚编年史，年份为约数）。'
         '君士坦丁一世、托罗斯一世与利翁一世自拜占庭手中取瓦赫卡、西斯、阿纳扎尔布斯与平原诸城（至1132年）。第一时段于1137年约翰二世·科穆宁吞并奇里乞亚、掳利翁一世父子至君士坦丁堡而终（大英百科全书：1137—38年）。'
         + T_A[1] + '约1100年（埃德萨的马太；第一次十字军之编年史家记君士坦丁一世）。')
CI2_EN = ('After a gap (1137–1144: John II Komnenos held Cilicia and Leo I died a captive), Thoros II, son of Leo I, escaped from Constantinople and recovered the mountain '
          'fortresses and then the plain (enwiki 1144; Britannica 1145): the same house and title (§3.3). Thoros submitted to Manuel I (1158) and kept his rule; Mleh (1170–1175) '
          'drove out the Byzantines with Nur al-Din\'s help. Leo II was crowned king (6 January 1198) with a crown from the emperor Henry VI and the pope, an elevation of title '
          '(§3.1, v1.19: a phase). Through Leo\'s daughter Isabella the crown passed to her husband Hethum I (1226), son of the regent Constantine of Baberon, after Philip of '
          'Antioch\'s deposition: an internal change (v1.11). Hethum allied with the Mongols (1247, 1254); after the defeat at Mari (1266) the Mamluks pressed the kingdom, took '
          'Ayas (1347) and the plain (1359). The barons\' murder of Leo IV (1341) brought the Lusignans of Cyprus (Constantine II, 1342) and then Constantine III of the house of Neghir '
          '(1344), both chosen by the barons (§3.2). Ends in 1375, when the Mamluks took Sis and captured Leo V (Britannica); Leo V kept the royal title in exile until his death '
          'in Paris (1393).')
CI2_ZH = ('经中断（1137—1144年：约翰二世·科穆宁据奇里乞亚，利翁一世卒于囚中）后，利翁一世之子托罗斯二世逃离君士坦丁堡，先后收复山地要塞与平原（英文维基作1144年；大英百科全书作1145年）：同一王室与称号（§3.3）。托罗斯向曼努埃尔一世称臣（1158年）而保其治；'
          '姆莱赫（1170—1175年）借努尔丁之助逐拜占庭人。利翁二世以亨利六世皇帝与教皇所赐之冠加冕为王（1198年1月6日），属称号之升格（§3.1，v1.19：阶段）。王冠经利翁之女伊莎贝拉传于其夫海屯一世（1226年），后者为摄政巴贝隆的君士坦丁之子，时安条克的腓力已被废：属内部更迭（v1.11）。'
          '海屯与蒙古结盟（1247、1254年）；马里之战（1266年）后马穆鲁克进逼，取阿亚斯（1347年）与平原（1359年）。诸男爵弑利翁四世（1341年），迎塞浦路斯之吕西尼昂家（君士坦丁二世，1342年），后立内吉尔家之君士坦丁三世（1344年），皆由诸男爵推立（§3.2）。'
          '1375年马穆鲁克取西斯、擒利翁五世而终（大英百科全书）；利翁五世流亡中保王号至卒于巴黎（1393年）。')
d.set_polity(CIL, enwiki='Armenian Kingdom of Cilicia', wikidata='Q335088', founder_en='Ruben I', founder_zh='鲁本一世', present_day_codes='TUR', source=W)
SPN(CIL, 1, 'enwiki;' + BLES, CI_EN, CI_ZH, start=1080, end=1137, start_precision='circa', end_precision='exact', certainty='probable')
SPN(CIL, 2, 'enwiki;' + BLES, CI2_EN, CI2_ZH, tag=False, start=1144, end=1375, start_precision='circa', end_precision='exact', certainty='probable')
rp(CIL, [P(1080, 1137, 'The Rubenid barons', '鲁本家诸男爵',
           'From Ruben\'s settlement in the Taurus (c. 1080): Constantine I and the First Crusade, Thoros I\'s conquests in the plain, Leo I, until John II\'s conquest (1137).',
           '自鲁本据托罗斯山（约1080年）起：君士坦丁一世与第一次十字军，托罗斯一世征服平原，利翁一世，至约翰二世之征服（1137年）止。'),
         P(1144, 1198, 'Thoros II to Leo II', '托罗斯二世至利翁二世',
           'From Thoros II\'s return (1144): Manuel I\'s overlordship (1158), Mleh and Nur al-Din, Ruben III, Leo II\'s wars with Antioch, until his coronation (1198).',
           '自托罗斯二世归来（1144年）起：曼努埃尔一世之宗主权（1158年），姆莱赫与努尔丁，鲁本三世，利翁二世与安条克之战，至其加冕（1198年）止。'),
         P(1198, 1226, 'The Rubenid kingdom', '鲁本家王国',
           'From the coronation (1198): King Leo I, Isabella under the regents, Philip of Antioch\'s deposition (1225), until Hethum I\'s marriage to Isabella (1226).',
           '自加冕（1198年）起：利翁一世国王，摄政下之伊莎贝拉，安条克的腓力被废（1225年），至海屯一世娶伊莎贝拉（1226年）止。'),
         P(1226, 1289, 'Hethum I and Leo II', '海屯一世与利翁二世',
           'From Hethum I\'s accession (1226): the Mongol alliance (1247, 1254), Ayas and the Levant trade, Toros Roslin\'s manuscripts, Mari (1266), until Leo II\'s death (1289).',
           '自海屯一世即位（1226年）起：与蒙古结盟（1247、1254年），阿亚斯与黎凡特贸易，托罗斯·罗斯林之抄本，马里（1266年），至利翁二世卒（1289年）止。'),
         P(1289, 1342, 'The later Hethumids', '后期海屯家',
           'From Hethum II\'s accession (1289): the brothers\' wars, Hromkla lost (1292), Mamluk raids, Ayas sacked (1322), until the Lusignan succession after Leo IV\'s murder (1342).',
           '自海屯二世即位（1289年）起：兄弟之争，失赫罗姆克拉（1292年），马穆鲁克之袭掠，阿亚斯遭劫（1322年），至利翁四世遇弑后吕西尼昂家继位（1342年）止。'),
         P(1342, 1375, 'The Lusignan and Neghir kings', '吕西尼昂家与内吉尔家诸王',
           'From Constantine II\'s election (1342): Constantine III, Ayas (1347) and the plain (1359) lost, Constantine IV, Leo V, until the Mamluks took Sis (1375).',
           '自君士坦丁二世被推立（1342年）起：君士坦丁三世，失阿亚斯（1347年）与平原（1359年），君士坦丁四世，利翁五世，至马穆鲁克取西斯（1375年）止。')], src='enwiki;' + BLES)

# Latin Empire (P00559)
LA_EN = ('The Latin Empire of Constantinople (Romania), the feudal empire set up by the Fourth Crusade. Starts in 1204, when the Crusaders and Venice took Constantinople (13 April) '
         'and twelve electors chose Baldwin of Flanders, crowned in Hagia Sophia on 16 May (ODB); the partition treaty gave the emperor a quarter of the empire, with Thessalonica, '
         'Achaea and Athens as his vassal states. Baldwin was captured by the Bulgarians at Adrianople (1205); his brother Henry (regent, emperor 1206–1216) held Thrace and '
         'Bithynia. After Peter of Courtenay\'s capture (1217) Yolanda, Robert and the regents ruled a shrinking realm; John of Brienne was co-emperor and regent for Baldwin II '
         '(1229–1237), who sought help in the West while Nicaea and Bulgaria took the European and Asian provinces (1235). Ends in 1261, when Alexios Strategopoulos took '
         'Constantinople for Michael VIII (25 July 1261). Baldwin II and his heirs kept the imperial title in the West to 1383. ' + T_A[0] + '1204 (Villehardouin; Baldwin I\'s letters; '
         'Niketas Choniates).')
LA_ZH = ('第四次十字军所建之封建帝国，君士坦丁堡拉丁帝国（罗马尼亚）。以1204年为始：时十字军与威尼斯取君士坦丁堡（4月13日），十二选举人选佛兰德的鲍德温，5月16日加冕于圣索菲亚（拜占庭牛津辞典）；分割条约以帝国四分之一归皇帝，塞萨洛尼基、亚该亚与雅典为其附庸国。'
         '鲍德温于阿德里安堡为保加利亚人所擒（1205年）；其弟亨利（摄政，1206—1216年为帝）保色雷斯与比提尼亚。考特尼的彼得被擒（1217年）后，约兰达、罗贝尔与诸摄政治日蹙之国；布列讷的约翰为共治皇帝并为鲍德温二世摄政（1229—1237年），'
         '后者赴西方求援，尼西亚与保加利亚则取其欧亚诸省（1235年）。1261年亚历克塞·斯特拉特戈普洛斯为米海尔八世取君士坦丁堡（1261年7月25日）而终。鲍德温二世及其后嗣于西方保帝号至1383年。' + T_A[1] + '1204年（维尔阿杜安；鲍德温一世之书信；尼基塔斯·乔尼亚特斯）。')
d.set_polity(LAT, enwiki='Latin Empire', wikidata='Q178897', founder_en='Baldwin I', founder_zh='鲍德温一世', present_day_codes='TUR;GRC', source=W)
SPN(LAT, 1, 'enwiki;' + ODB + ';' + NCE, LA_EN, LA_ZH, start=1204, end=1261, start_precision='exact', end_precision='exact', certainty='certain')
rp(LAT, [P(1204, 1216, 'Baldwin I and Henry', '鲍德温一世与亨利',
           'From the capture of Constantinople (1204): the partition, Adrianople (1205), Henry\'s wars with Bulgaria, Nicaea and Epirus, until Henry\'s death (1216).',
           '自取君士坦丁堡（1204年）起：分割，阿德里安堡（1205年），亨利与保加利亚、尼西亚及伊庇鲁斯之战，至亨利卒（1216年）止。'),
         P(1216, 1261, 'The shrinking empire', '日蹙之帝国',
           'From Henry\'s death (1216): Peter\'s capture, Yolanda, Robert, John of Brienne, Baldwin II\'s journeys to the West, until the Nicaean recapture of Constantinople (1261).',
           '自亨利卒（1216年）起：彼得被擒，约兰达，罗贝尔，布列讷的约翰，鲍德温二世西行，至尼西亚收复君士坦丁堡（1261年）止。')], src='enwiki;' + ODB)

# Empire of Trebizond (P00560)
TR_EN = ('The empire of the Grand Komnenoi at Trebizond on the Black Sea. Starts in 1204, when Alexios and David Komnenos, grandsons of Andronikos I, took Trebizond with the help of '
         'their aunt Queen Tamar of Georgia (April 1204, days before the fall of Constantinople) and Alexios was acknowledged as emperor (EB 1911; WHE). David\'s conquests in '
         'Paphlagonia fell to Nicaea and Sinope to the Seljuks (1214), and the empire paid tribute to Rum and from 1243 to the Mongols while keeping its own emperors. In 1282 '
         'John II gave up the title of emperor of the Romans for "emperor of all the East, the Iberians and Perateia". Civil wars (1340–1349) ended with Alexios III (1349–1390), '
         'whose long reign and the silk trade through Trebizond restored it; Manuel III submitted to Timur and the later emperors paid tribute to the Ottomans (from 1456). Ends '
         'in 1461, when Mehmed II took Trebizond and David surrendered (15 August 1461). ' + T_A[0] + '1204 (Niketas Choniates; Georgian chronicles; Michael Panaretos\'s chronicle, '
         'later but from court records).')
TR_ZH = ('黑海特拉比松之大科穆宁家帝国。以1204年为始：时安德罗尼卡一世之孙阿历克塞与大卫·科穆宁得其姑母格鲁吉亚女王塔玛尔之助取特拉比松（1204年4月，君士坦丁堡陷落前数日），阿历克塞被奉为皇帝（1911年版大英百科全书；世界历史百科全书）。'
         '大卫于帕夫拉戈尼亚所得之地失于尼西亚，锡诺普失于塞尔柱（1214年），帝国先后向罗姆与1243年起向蒙古纳贡，而保其自有之皇帝。1282年约翰二世弃“罗马人皇帝”之号，改称“全东方、伊比利亚人与佩拉泰亚之皇帝”。'
         '内战（1340—1349年）以阿历克塞三世（1349—1390年）告终，其长期统治与经特拉比松之丝绸贸易使国复振；曼努埃尔三世降于帖木儿，后来诸帝向奥斯曼纳贡（1456年起）。1461年穆罕默德二世取特拉比松、大卫投降（1461年8月15日）而终。'
         + T_A[1] + '1204年（尼基塔斯·乔尼亚特斯；格鲁吉亚编年史；米海尔·帕纳雷托斯之编年史，晚出而据宫廷档案）。')
d.set_polity(TRE, enwiki='Empire of Trebizond', wikidata='Q178913', founder_en='Alexios I Megas Komnenos', founder_zh='阿历克塞一世·梅加斯·科穆宁', present_day_codes='TUR;GEO;UKR', source=W)
SPN(TRE, 1, 'enwiki;' + EB11T + ';' + WHET, TR_EN, TR_ZH, start=1204, end=1461, start_precision='exact', end_precision='exact', certainty='certain')
rp(TRE, [P(1204, 1214, 'Alexios I and David', '阿历克塞一世与大卫',
           'From the taking of Trebizond (1204): David\'s conquests on the Paphlagonian coast, the war with Nicaea, until Sinope fell to the Seljuks (1214).',
           '自取特拉比松（1204年）起：大卫于帕夫拉戈尼亚沿岸之征服，与尼西亚之战，至锡诺普陷于塞尔柱（1214年）止。'),
         P(1214, 1282, 'Tributary of Rum and the Mongols', '罗姆与蒙古之纳贡国',
           'From the loss of Sinope (1214): Andronikos I Gidos, Manuel I, tribute to the Mongols (1243), Sinope regained and lost (1254–1265), until John II\'s change of title (1282).',
           '自失锡诺普（1214年）起：安德罗尼卡一世·吉多斯，曼努埃尔一世，向蒙古纳贡（1243年），锡诺普之得失（1254—1265年），至约翰二世改号（1282年）止。'),
         P(1282, 1349, 'Emperors of the East', '东方皇帝',
           'From the new title (1282): John II and Theodora, Alexios II\'s long reign and the Genoese, the civil wars (1340–1349), until Alexios III\'s accession (1349).',
           '自新号（1282年）起：约翰二世与狄奥多拉，阿历克塞二世之长期统治与热那亚人，内战（1340—1349年），至阿历克塞三世即位（1349年）止。'),
         P(1349, 1390, 'Alexios III', '阿历克塞三世',
           'From Alexios III\'s accession (1349): the end of the civil wars, the Turkmen emirs held off by marriages, the silk trade and the Sumela chrysobull, until his death (1390).',
           '自阿历克塞三世即位（1349年）起：内战告终，以联姻制土库曼诸埃米尔，丝绸贸易与苏美拉金印诏书，至其卒（1390年）止。'),
         P(1390, 1461, 'Tributary of Timur and the Ottomans', '帖木儿与奥斯曼之纳贡国',
           'From Manuel III\'s accession (1390): submission to Timur, Alexios IV and John IV, tribute to Mehmed II (1456), David, until the Ottoman conquest (1461).',
           '自曼努埃尔三世即位（1390年）起：降于帖木儿，阿历克塞四世与约翰四世，向穆罕默德二世纳贡（1456年），大卫，至奥斯曼征服（1461年）止。')], src='enwiki;' + EB11T)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.emir', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
EM, ML, PR, KG, QN, EMP, EMPF, RG = 'title.emir', 'title.malik', 'title.prince', 'title.king', 'title.queen', 'title.emperor', 'title.empress_nvhuang', 'title.regent_shezheng'

# --- Artuqids of Hasankeyf (enwiki "Artuqids", Hasankeyf branch; TDV)
LH = ('enwiki "Artuqids" (Hasankeyf branch)', '英文维基“阿尔图格王朝”（哈桑凯伊夫支）')
for en, zh, s, e, sp, ep, alt, altz, xe, xz in [
        ('Sökmen', '索克曼', 1102, 1104, 'exact', 'exact', "Mu'in al-Din Sökmen ibn Artuq", '穆因丁·索克曼·本·阿尔图格',
         'took Hisn Kayfa (495/1102, TDV); won at Harran (1104); died at al-Qaryatayn (October 1104)', '取希斯恩凯法（495年/1102年，土耳其宗教基金会伊斯兰百科全书）；胜于哈兰（1104年）；卒于盖尔耶泰因（1104年10月）'),
        ('Ibrahim', '易卜拉欣', 1104, 1108, 'exact', 'circa', '', '', 'son of Sökmen; submitted to his uncle Ilghazi, who took Mardin from him; died 1108 (TDV; enwiki 1109)',
         '索克曼之子；臣服其叔伊尔加齐，后者自其手中取马尔丁；1108年卒（土耳其宗教基金会伊斯兰百科全书；英文维基作1109年）'),
        ('Dawud', '达乌德', 1108, 1144, 'circa', 'exact', "Rukn al-Dawla Da'ud", '鲁克努·道拉·达乌德',
         'son of Sökmen; took Kharput (1124) and Siirt (1131); fought Timurtash and Zengi; died 22 July 1144 (enwiki has 1109 for his accession)', '索克曼之子；取哈尔普特（1124年）与锡尔特（1131年）；与提木尔塔什及赞吉交战；1144年7月22日卒（英文维基以1109年为其即位）'),
        ('Kara Arslan', '卡拉·阿尔斯兰', 1144, 1174, 'exact', 'exact', 'Fakhr al-Din Qara Arslan', '法赫尔丁·卡拉·阿尔斯兰',
         'son of Dawud; ally of Joscelin II, then a vassal of Nur al-Din; commissioned an Arabic Dioscorides', '达乌德之子；乔斯林二世之盟友，后为努尔丁之附庸；主持阿拉伯文迪奥斯科里德斯之翻译'),
        ('Muhammad', '穆罕默德', 1174, 1185, 'exact', 'exact', 'Nur al-Din Muhammad', '努尔丁·穆罕默德',
         'son of Kara Arslan; under Saladin\'s protection; received Amid (1183)', '卡拉·阿尔斯兰之子；受萨拉丁庇护；得阿米德（1183年）'),
        ('Sökmen II', '索克曼二世', 1185, 1201, 'exact', 'exact', 'Qutb al-Din Sökmen', '库特卜丁·索克曼', 'son of Muhammad, a minor at his accession', '穆罕默德之子，即位时年幼'),
        ('Mahmud', '马哈茂德', 1201, 1222, 'exact', 'exact', 'Nasir al-Din Mahmud', '纳西尔丁·马哈茂德',
         'son of Muhammad; patron of al-Jazari\'s Book of Ingenious Mechanical Devices (1206); built the Yedi Kardeş tower at Amid (1208)', '穆罕默德之子；贾扎里《精巧机械装置知识之书》（1206年）之赞助者；于阿米德建七兄弟塔（1208年）'),
        ('Mawdud', '毛杜德', 1222, 1232, 'exact', 'exact', "Rukn al-Din Mawdud al-Mas'ud", '鲁克努丁·毛杜德·马苏德',
         'son of Mahmud; TDV\'s "Melik Mesud"; vassal of al-Kamil and al-Ashraf; deposed and imprisoned when al-Kamil took Amid and Hisn Kayfa (1232)', '马哈茂德之子；即土耳其宗教基金会伊斯兰百科全书之“马利克·马苏德”；卡米勒与阿什拉夫之附庸；卡米勒取阿米德与希斯恩凯法时被废下狱（1232年）')]:
    R(HAS, None, en, zh, s, e, EM, sp=sp, ep=ep, lst=LH, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + TART)

# --- Artuqids of Mardin (enwiki "Artuqids", Mardin branch, and the rulers' articles; TDV)
LM = ('enwiki "Artuqids" (Mardin branch)', '英文维基“阿尔图格王朝”（马尔丁支）')
for en, zh, s, e, sp, ep, tt, alt, altz, xe, xz in [
        ('Ilghazi', '伊尔加齐', 1106, 1122, 'exact', 'exact', EM, 'Najm al-Din Ilghazi ibn Artuq', '纳吉姆丁·伊尔加齐·本·阿尔图格',
         'took Mardin from his nephew Ibrahim (500/1106, TDV; enwiki 1107/1108); lord of Aleppo from 1118; died 8 November 1122', '自其侄易卜拉欣手中取马尔丁（500年/1106年，土耳其宗教基金会伊斯兰百科全书；英文维基作1107/1108年）；1118年起为阿勒颇之主；1122年11月8日卒'),
        ('Timurtash', '提木尔塔什', 1122, 1154, 'exact', 'exact', EM, 'Husam al-Din Timurtash', '侯赛姆丁·提木尔塔什',
         'son of Ilghazi; held Aleppo 1124–1125; his brother Suleiman held Mayyafariqin until his death (1124 or 1130)', '伊尔加齐之子；1124—1125年据阿勒颇；其弟苏莱曼据马亚法里金至卒（1124或1130年）'),
        ('Alpi', '阿尔皮', 1154, 1176, 'exact', 'exact', EM, 'Najm al-Din Alpi', '纳吉姆丁·阿尔皮', 'son of Timurtash', '提木尔塔什之子'),
        ('Ilghazi II', '伊尔加齐二世', 1176, 1184, 'exact', 'exact', EM, 'Qutb al-Din Ilghazi', '库特卜丁·伊尔加齐', 'son of Alpi', '阿尔皮之子'),
        ('Yuluq Arslan', '尤卢克·阿尔斯兰', 1184, 1203, 'exact', 'exact', EM, 'Husam al-Din Yuluq Arslan', '侯赛姆丁·尤卢克·阿尔斯兰',
         'son of Ilghazi II; vassal of Saladin, whose death he marked on his coins; enwiki\'s article has 1184–1204', '伊尔加齐二世之子；萨拉丁之附庸，于钱币上志其丧；英文维基本条作1184—1204年'),
        ('Artuq Arslan', '阿尔图格·阿尔斯兰', 1203, 1239, 'exact', 'exact', ML, "Nasir al-Din Artuq Arslan al-Malik al-Mansur", '纳西尔丁·阿尔图格·阿尔斯兰·马利克·曼苏尔',
         'son of Yuluq Arslan; took the title al-Malik; completed the mosque of Dunaysir (1204)', '尤卢克·阿尔斯兰之子；取马利克之号；建成杜奈西尔清真寺（1204年）'),
        ('Ghazi I', '加齐一世', 1239, 1260, 'exact', 'exact', ML, "Najm al-Din Ghazi al-Malik al-Sa'id", '纳吉姆丁·加齐·马利克·赛义德',
         'son of Yuluq Arslan; died during the Mongol siege of Mardin', '尤卢克·阿尔斯兰之子；卒于蒙古围马尔丁之时'),
        ('Qara Arslan', '卡拉·阿尔斯兰', 1260, 1292, 'exact', 'exact', ML, 'Fakhr al-Din Qara Arslan al-Malik al-Muzaffar', '法赫尔丁·卡拉·阿尔斯兰·马利克·穆扎法尔',
         'son of Ghazi I; surrendered Mardin and submitted to Hülegü (1260)', '加齐一世之子；献马尔丁，降于旭烈兀（1260年）'),
        ('Dawud I', '达乌德一世', 1292, 1294, 'exact', 'exact', ML, "Shams al-Din Dawud al-Malik al-Sa'id", '沙姆斯丁·达乌德·马利克·赛义德', 'son of Qara Arslan', '卡拉·阿尔斯兰之子'),
        ('Ghazi II', '加齐二世', 1294, 1312, 'exact', 'exact', ML, 'Najm al-Din Ghazi al-Malik al-Mansur', '纳吉姆丁·加齐·马利克·曼苏尔', 'son of Qara Arslan', '卡拉·阿尔斯兰之子'),
        ('Ali Alpi', '阿里·阿尔皮', 1312, 1312, 'exact', 'exact', ML, 'Imad al-Din Ali Alpi', '伊马德丁·阿里·阿尔皮', 'son of Ghazi II; reigned briefly in 1312', '加齐二世之子；1312年短暂在位'),
        ('Mahmud', '马哈茂德', 1312, 1364, 'exact', 'exact', ML, 'Shams al-Din Mahmud al-Malik al-Salih', '沙姆斯丁·马哈茂德·马利克·萨利赫',
         'son of Ghazi II; first reign, under the Ilkhans and after their fall', '加齐二世之子；第一次在位，先在伊利汗下，后在其瓦解之后'),
        ('Ahmad', '艾哈迈德', 1364, 1367, 'exact', 'exact', ML, 'Husam al-Din Ahmad al-Malik al-Mansur', '侯赛姆丁·艾哈迈德·马利克·曼苏尔', 'son of Mahmud', '马哈茂德之子'),
        ('Mahmud', '马哈茂德', 1367, 1367, 'exact', 'exact', ML, 'Shams al-Din Mahmud al-Malik al-Salih', '沙姆斯丁·马哈茂德·马利克·萨利赫', 'second reign, briefly in 1367', '第二次在位，1367年短暂'),
        ('Dawud II', '达乌德二世', 1367, 1376, 'exact', 'exact', ML, 'Fakhr al-Din Dawud al-Malik al-Muzaffar', '法赫尔丁·达乌德·马利克·穆扎法尔', 'son of Mahmud', '马哈茂德之子'),
        ('Isa', '伊萨', 1376, 1407, 'exact', 'exact', ML, 'Majd al-Din Isa al-Malik al-Zahir', '马吉德丁·伊萨·马利克·扎希尔',
         'son of Dawud II; submitted to Qara Mehmed (1384) and to Timur (1394); built the Sultan Isa madrasa (1385)', '达乌德二世之子；降于卡拉·穆罕默德（1384年）与帖木儿（1394年）；建苏丹伊萨经学院（1385年）'),
        ('Ahmad', '艾哈迈德', 1407, 1409, 'exact', 'exact', ML, 'Shihab al-Din Ahmad al-Malik al-Salih', '希哈卜丁·艾哈迈德·马利克·萨利赫',
         'son of Isa; deposed by Qara Yusuf, left for Mosul', '伊萨之子；为卡拉·优素福所废，奔摩苏尔')]:
    R(MAR, None, en, zh, s, e, tt, sp=sp, ep=ep, lst=LM, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + TART)

# --- Balak (enwiki "Belek Ghazi")
R(BAL, None, 'Balak', '巴拉克', 1112, 1124, EM, lst=('enwiki "Belek Ghazi"', '英文维基“贝莱克·加齐”'), alt_en='Nur al-Dawla Balak ibn Bahram', alt_zh='努尔·道拉·巴拉克·本·巴赫拉姆',
  x_en='grandson of Artuq; took Kharput (1112); head of the house after Ilghazi; emir of Aleppo 1123–1124; killed at Manbij (6 May 1124)',
  x_zh='阿尔图格之孙；取哈尔普特（1112年）；伊尔加齐之后为家族之首；1123—1124年为阿勒颇埃米尔；战死于曼比季（1124年5月6日）', src='enwiki;' + BIBL)

# --- Artuqids of Kharput (enwiki "Artuqids", Harput branch)
LK = ('enwiki "Artuqids" (Harput branch)', '英文维基“阿尔图格王朝”（哈尔普特支）')
for en, zh, s, e, alt, altz, xe, xz in [
        ('Abu Bakr', '阿布·伯克尔', 1185, 1204, 'Imad al-Din Abu Bakr', '伊马德丁·阿布·伯克尔', 'son of Kara Arslan of Hasankeyf; held Kharput apart from 1185', '哈桑凯伊夫之卡拉·阿尔斯兰之子；1185年起分据哈尔普特'),
        ('Ibrahim', '易卜拉欣', 1204, 1223, 'Nizam al-Din Ibrahim', '尼扎姆丁·易卜拉欣', 'son of Abu Bakr (enwiki gives 1203 for his accession)', '阿布·伯克尔之子（英文维基以1203年为其即位）'),
        ('Ahmad Khidr', '艾哈迈德·希德尔', 1223, 1234, "Izz al-Din Ahmad Khidr", '伊兹丁·艾哈迈德·希德尔', 'son of Ibrahim', '易卜拉欣之子'),
        ('Artuq Shah', '阿尔图格沙', 1234, 1234, 'Nur al-Din Artuq Shah', '努尔丁·阿尔图格沙', 'son of Ahmad Khidr; lost Kharput to Kayqubad I (1234)', '艾哈迈德·希德尔之子；哈尔普特失于凯库巴德一世（1234年）')]:
    R(KHA, None, en, zh, s, e, EM, lst=LK, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BIBL)

# --- Armenian Kingdom of Cilicia (enwiki "List of monarchs of the Armenian Kingdom of Cilicia"; Britannica)
LC = ('enwiki "List of monarchs of the Armenian Kingdom of Cilicia"', '英文维基“奇里乞亚亚美尼亚王国君主列表”')
for rid, en, zh, s, e, tt, sp, ep, cert, alt, altz, xe, xz in [
        ('R023729', 'Ruben I', '鲁本一世', 1080, 1095, PR, 'circa', 'exact', 'disputed', '', '', 'a lieutenant of Gagik II; settled at Bardzrberd c. 1080 (Britannica); known from later chronicles',
         '加吉克二世之部将；约1080年据巴尔兹贝尔德（大英百科全书）；见于后出之编年史'),
        ('R023730', 'Constantine I', '君士坦丁一世', 1095, 1100, PR, 'exact', 'circa', 'probable', '', '', 'son of Ruben; helped the First Crusade; enwiki 1095–1102, Britannica 1092–1100',
         '鲁本之子；援助第一次十字军；英文维基作1095—1102年，大英百科全书作1092—1100年'),
        ('R023731', 'Thoros I', '托罗斯一世', 1100, 1129, PR, 'circa', 'exact', 'probable', '', '', 'son of Constantine I; took Anazarbus and Sis', '君士坦丁一世之子；取阿纳扎尔布斯与西斯'),
        ('R023732', 'Constantine II', '君士坦丁二世', 1129, 1129, PR, 'exact', 'exact', 'probable', '', '', 'son of Thoros I; murdered within the year', '托罗斯一世之子；当年遇害'),
        ('R023733', 'Leo I', '利翁一世', 1129, 1137, PR, 'exact', 'exact', 'probable', 'Levon I', '莱翁一世',
         'brother of Thoros I; captured by John II Komnenos (1137) and died a captive (1140/41)', '托罗斯一世之弟；为约翰二世·科穆宁所擒（1137年），卒于囚中（1140/41年）'),
        ('R023734', 'Thoros II', '托罗斯二世', 1144, 1169, PR, 'circa', 'exact', 'probable', '', '', 'son of Leo I; escaped Constantinople and restored Rubenid rule (enwiki 1144; Britannica 1145)',
         '利翁一世之子；逃离君士坦丁堡，恢复鲁本家之统治（英文维基作1144年；大英百科全书作1145年）'),
        ('R023735', 'Ruben II', '鲁本二世', 1169, 1170, PR, 'exact', 'exact', 'probable', '', '', 'son of Thoros II, a minor; deposed by his uncle Mleh', '托罗斯二世之子，年幼；为其叔姆莱赫所废'),
        ('R023736', 'Mleh', '姆莱赫', 1170, 1175, PR, 'exact', 'exact', 'probable', '', '', 'brother of Thoros II; seized power with Nur al-Din\'s help; murdered by his barons', '托罗斯二世之弟；借努尔丁之助夺权；为其诸男爵所杀'),
        ('R023737', 'Ruben III', '鲁本三世', 1175, 1187, PR, 'exact', 'exact', 'probable', '', '', 'son of Stephen, nephew of Thoros II', '斯特凡之子，托罗斯二世之侄'),
        ('R023738', 'Leo II', '利翁二世', 1187, 1198, PR, 'exact', 'exact', 'probable', '', '', 'brother of Ruben III; prince until his coronation as King Leo I (6 January 1198)', '鲁本三世之弟；为亲王至加冕为利翁一世国王（1198年1月6日）'),
        ('R009209', 'Leo I', '利翁一世', 1198, 1219, KG, 'exact', 'exact', 'probable', 'Leo the Magnificent', '伟大的利翁', 'first king (also numbered Leo II as prince); died 1219', '首位国王（作为亲王称利翁二世）；1219年卒'),
        ('R009210', 'Isabella', '伊莎贝拉', 1219, 1252, QN, 'exact', 'exact', 'probable', 'Zabel', '扎贝尔', 'daughter of Leo I; queen regnant, with Philip and then Hethum I', '利翁一世之女；在位女王，先后与腓力及海屯一世共治'),
        ('R009211', 'Philip', '腓力', 1222, 1225, KG, 'exact', 'exact', 'probable', '', '', 'son of Bohemond IV of Antioch, Isabella\'s first husband; deposed and poisoned (1225)', '安条克之博希蒙德四世之子，伊莎贝拉之首任丈夫；被废并遭毒杀（1225年）'),
        ('R009212', 'Hethum I', '海屯一世', 1226, 1270, KG, 'exact', 'exact', 'probable', '', '', 'son of the regent Constantine of Baberon; married Isabella (1226); went to Möngke (1254)', '摄政巴贝隆的君士坦丁之子；娶伊莎贝拉（1226年）；往谒蒙哥（1254年）'),
        ('R009213', 'Leo II', '利翁二世', 1270, 1289, KG, 'exact', 'exact', 'probable', '', '', 'son of Hethum I; captured at Mari (1266) and ransomed; also numbered Leo III', '海屯一世之子；于马里被擒（1266年）后赎回；亦称利翁三世'),
        ('R009214', 'Hethum II', '海屯二世', 1289, 1293, KG, 'exact', 'exact', 'probable', '', '', 'son of Leo II; first reign; abdicated for his brother Thoros', '利翁二世之子；第一次在位；让位其弟托罗斯'),
        ('R009215', 'Thoros III', '托罗斯三世', 1293, 1298, KG, 'exact', 'exact', 'probable', '', '', 'brother of Hethum II; recalled him as co-ruler (1295); killed by Sempad', '海屯二世之弟；召其共治（1295年）；为森帕德所杀'),
        ('R009216', 'Hethum II', '海屯二世', 1295, 1296, KG, 'exact', 'exact', 'probable', '', '', 'second reign, with Thoros III', '第二次在位，与托罗斯三世共治'),
        ('R009217', 'Sempad', '森帕德', 1296, 1298, KG, 'exact', 'exact', 'probable', '', '', 'brother of Hethum II; usurped the throne', '海屯二世之弟；篡位'),
        ('R009218', 'Constantine I', '君士坦丁一世', 1298, 1299, KG, 'exact', 'exact', 'probable', '', '', 'brother of Hethum II; deposed him in turn; also numbered Constantine III', '海屯二世之弟；继而被废；亦称君士坦丁三世'),
        ('R009219', 'Hethum II', '海屯二世', 1299, 1303, KG, 'exact', 'exact', 'probable', '', '', 'third reign; abdicated for his nephew Leo III and acted as his regent', '第三次在位；让位其侄利翁三世并为其摄政'),
        ('R009220', 'Leo III', '利翁三世', 1303, 1307, KG, 'exact', 'exact', 'probable', '', '', 'son of Thoros III; murdered with Hethum II by the Mongol Bilarghu (1307)', '托罗斯三世之子；与海屯二世同为蒙古人比拉尔古所杀（1307年）'),
        ('R009221', 'Oshin', '奥辛', 1307, 1320, KG, 'exact', 'exact', 'probable', '', '', 'brother of Hethum II', '海屯二世之弟'),
        ('R009222', 'Leo IV', '利翁四世', 1320, 1341, KG, 'exact', 'exact', 'probable', '', '', 'son of Oshin; under the regency of Oshin of Korikos to 1329; murdered by the barons (1341)', '奥辛之子；1329年前由科里科斯的奥辛摄政；为诸男爵所弑（1341年）'),
        ('R009223', 'Constantine II', '君士坦丁二世', 1342, 1344, KG, 'exact', 'exact', 'probable', 'Guy de Lusignan', '居伊·德·吕西尼昂', 'nephew of Leo IV, chosen by the barons; murdered (1344)', '利翁四世之甥，为诸男爵所推立；遇害（1344年）'),
        ('R009224', 'Constantine III', '君士坦丁三世', 1344, 1362, KG, 'exact', 'exact', 'probable', '', '', 'of the house of Neghir, chosen by the barons', '内吉尔家，为诸男爵所推立'),
        ('R009225', 'Constantine IV', '君士坦丁四世', 1362, 1373, KG, 'exact', 'exact', 'probable', '', '', 'of the house of Neghir (or Lusignan); killed (1373)', '内吉尔家（或吕西尼昂家）；被杀（1373年）'),
        ('R009226', 'Leo V', '利翁五世', 1374, 1375, KG, 'exact', 'exact', 'probable', '', '', 'Lusignan; captured at Sis by the Mamluks (1375); ransomed (1382), died in Paris (1393)', '吕西尼昂家；于西斯为马穆鲁克所擒（1375年）；赎回（1382年），卒于巴黎（1393年）')]:
    R(CIL, rid, en, zh, s, e, tt, sp=sp, ep=ep, cert=cert, lst=LC, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BLES)
for en, zh, s, e, xe, xz in (('Adam of Baghras', '巴格拉斯的亚当', 1219, 1220, 'regent for Isabella; murdered by the Assassins', '伊莎贝拉之摄政；为阿萨辛派所杀'),
                             ('Constantine of Baberon', '巴贝隆的君士坦丁', 1221, 1226, 'Hethumid regent for Isabella; deposed Philip and married her to his son Hethum', '海屯家之伊莎贝拉摄政；废腓力，以伊莎贝拉嫁其子海屯'),
                             ('Hethum II', '海屯二世', 1303, 1307, 'former king, regent for his nephew Leo III', '前国王，为其侄利翁三世摄政'),
                             ('Oshin of Korikos', '科里科斯的奥辛', 1320, 1329, 'regent for Leo IV', '利翁四世之摄政')):
    R(CIL, None, en, zh, s, e, RG, role='regent', sp='circa', ep='circa', lst=LC, x_en=xe, x_zh=xz, src='enwiki;' + BLES)

# --- Latin Empire (enwiki "List of Latin emperors")
LL = ('enwiki "List of Latin emperors"', '英文维基“拉丁皇帝列表”')
for rid, en, zh, s, e, tt, xe, xz in [
        ('R009309', 'Baldwin I', '鲍德温一世', 1204, 1205, EMP, 'elected 9 May 1204, crowned 16 May; captured at Adrianople (14 April 1205) and died a captive', '1204年5月9日当选，5月16日加冕；于阿德里安堡被擒（1205年4月14日），卒于囚中'),
        ('R009310', 'Henry', '亨利', 1206, 1216, EMP, 'brother of Baldwin I; emperor from 20 August 1206 after news of Baldwin\'s death; died 11 June 1216', '鲍德温一世之弟；得鲍德温死讯后于1206年8月20日为帝；1216年6月11日卒'),
        ('R009311', 'Peter', '彼得', 1217, 1217, EMP, 'Peter of Courtenay; crowned in Rome (9 April 1217); captured by Theodore of Epirus on his way and died a captive', '考特尼的彼得；于罗马加冕（1217年4月9日）；途中为伊庇鲁斯之狄奥多尔所擒，卒于囚中'),
        ('R009312', 'Yolanda', '约兰达', 1217, 1219, EMPF, 'sister of Baldwin I and Henry, wife of Peter; governed until her death (September 1219)', '鲍德温一世与亨利之妹，彼得之妻；治国至卒（1219年9月）'),
        ('R009313', 'Robert I', '罗贝尔一世', 1221, 1228, EMP, 'son of Peter and Yolanda; crowned 25 May 1221; died in Achaea (1228)', '彼得与约兰达之子；1221年5月25日加冕；卒于亚该亚（1228年）'),
        ('R009314', 'Baldwin II', '鲍德温二世', 1228, 1261, EMP, 'son of Peter and Yolanda; under John of Brienne\'s regency to 1237; fled at the recapture of Constantinople (25 July 1261)', '彼得与约兰达之子；1237年前由布列讷的约翰摄政；君士坦丁堡收复时出逃（1261年7月25日）'),
        ('R009315', 'John of Brienne', '布列讷的约翰', 1229, 1237, EMP, 'senior co-emperor and regent for Baldwin II (crowned 1229); died 23 March 1237', '鲍德温二世之资深共治皇帝与摄政（1229年加冕）；1237年3月23日卒')]:
    R(LAT, rid, en, zh, s, e, tt, lst=LL, x_en=xe, x_zh=xz, src='enwiki;' + ODB)
R(LAT, None, 'Henry', '亨利', 1205, 1206, RG, role='regent', lst=LL, x_en='regent while Baldwin I was a captive, until news of his death', x_zh='鲍德温一世被囚期间之摄政，至得其死讯', src='enwiki;' + ODB)
for en, zh, s, e, xe, xz in (('Conon de Béthune', '贝蒂讷的科农', 1219, 1219, 'regent after Yolanda\'s death; died the same year', '约兰达卒后之摄政；当年卒'),
                             ('Giovanni Colonna', '乔瓦尼·科隆纳', 1220, 1221, 'papal legate, regent until Robert I arrived', '教皇使节，摄政至罗贝尔一世抵达')):
    R(LAT, None, en, zh, s, e, RG, role='regent', sp='exact', ep='exact', lst=LL, x_en=xe, x_zh=xz, src='enwiki;' + ODB)

# --- Empire of Trebizond (enwiki "List of Trapezuntine emperors")
LT = ('enwiki "List of Trapezuntine emperors"', '英文维基“特拉布宗皇帝列表”')
for rid, en, zh, s, e, tt, sp, ep, xe, xz in [
        ('R009316', 'Alexios I Megas Komnenos', '阿历克塞一世·梅加斯·科穆宁', 1204, 1222, EMP, 'exact', 'exact', 'grandson of Andronikos I; took Trebizond with Georgian help (March/April 1204), with his brother David (to 1212); died 1 February 1222',
         '安德罗尼卡一世之孙；借格鲁吉亚之助取特拉比松（1204年3/4月），与其弟大卫（至1212年）同治；1222年2月1日卒'),
        ('R009317', 'Andronikos I Gidos', '安德罗尼卡一世·吉多斯', 1222, 1235, EMP, 'exact', 'exact', 'son-in-law of Alexios I', '阿历克塞一世之婿'),
        ('R009318', 'John I Axouchos', '约翰一世·阿克苏霍斯', 1235, 1238, EMP, 'exact', 'circa', 'son of Alexios I; died playing polo (1237/1238)', '阿历克塞一世之子；打马球时殒命（1237/1238年）'),
        ('R009319', 'Manuel I Megas Komnenos', '曼努埃尔一世·梅加斯·科穆宁', 1238, 1263, EMP, 'circa', 'exact', 'son of Alexios I; retook Sinope (1254); died March 1263', '阿历克塞一世之子；收复锡诺普（1254年）；1263年3月卒'),
        ('R009320', 'Andronikos II Megas Komnenos', '安德罗尼卡二世·梅加斯·科穆宁', 1263, 1266, EMP, 'exact', 'exact', 'son of Manuel I', '曼努埃尔一世之子'),
        ('R009321', 'George Megas Komnenos', '乔治·梅加斯·科穆宁', 1266, 1280, EMP, 'exact', 'exact', 'son of Manuel I; deposed by the nobility (June 1280)', '曼努埃尔一世之子；为贵族所废（1280年6月）'),
        ('R009322', 'John II Megas Komnenos', '约翰二世·梅加斯·科穆宁', 1280, 1297, EMP, 'exact', 'exact', 'son of Manuel I; took the title "emperor of all the East" (1282); died 16 August 1297', '曼努埃尔一世之子；改号“全东方皇帝”（1282年）；1297年8月16日卒'),
        ('R009323', 'Theodora Megale Komnene', '狄奥多拉·梅加莱·科穆宁', 1284, 1285, EMPF, 'exact', 'exact', 'daughter of Manuel I; briefly usurped the throne from John II', '曼努埃尔一世之女；短暂自约翰二世手中篡位'),
        ('R009324', 'Alexios II Megas Komnenos', '阿历克塞二世·梅加斯·科穆宁', 1297, 1330, EMP, 'exact', 'exact', 'son of John II; died of plague (3 May 1330)', '约翰二世之子；死于瘟疫（1330年5月3日）'),
        ('R009325', 'Andronikos III Megas Komnenos', '安德罗尼卡三世·梅加斯·科穆宁', 1330, 1332, EMP, 'exact', 'exact', 'son of Alexios II', '阿历克塞二世之子'),
        ('R009326', 'Manuel II Megas Komnenos', '曼努埃尔二世·梅加斯·科穆宁', 1332, 1332, EMP, 'exact', 'exact', 'son of Andronikos III, a child; deposed by Basil (23 September 1332)', '安德罗尼卡三世之子，年幼；为巴西尔所废（1332年9月23日）'),
        ('R009327', 'Basil Megas Komnenos', '巴西尔·梅加斯·科穆宁', 1332, 1340, EMP, 'exact', 'exact', 'son of Alexios II; died 6 April 1340', '阿历克塞二世之子；1340年4月6日卒'),
        ('R009328', 'Irene Palaiologina', '伊琳娜·帕列奥罗格娜', 1340, 1341, EMPF, 'exact', 'exact', 'widow of Basil; seized the government; deposed (17 July 1341)', '巴西尔之遗孀；夺政；被废（1341年7月17日）'),
        ('R009329', 'Anna Anachoutlou', '安娜·阿纳胡特卢', 1341, 1342, EMPF, 'exact', 'exact', 'daughter of Alexios II; seized the throne with the Laz; strangled (September 1342)', '阿历克塞二世之女；借拉兹人之助夺位；被绞杀（1342年9月）'),
        ('R009330', 'John III Megas Komnenos', '约翰三世·梅加斯·科穆宁', 1342, 1344, EMP, 'exact', 'exact', 'grandson of John II, backed by Genoa; deposed (3 May 1344)', '约翰二世之孙，得热那亚支持；被废（1344年5月3日）'),
        ('R009331', 'Michael Megas Komnenos', '米海尔·梅加斯·科穆宁', 1344, 1349, EMP, 'exact', 'exact', 'son of John II; forced to abdicate (13 December 1349)', '约翰二世之子；被迫退位（1349年12月13日）'),
        ('R009332', 'Alexios III Megas Komnenos', '阿历克塞三世·梅加斯·科穆宁', 1349, 1390, EMP, 'exact', 'exact', 'son of Basil; the longest reign; died 20 March 1390', '巴西尔之子；在位最久；1390年3月20日卒'),
        ('R009333', 'Manuel III Megas Komnenos', '曼努埃尔三世·梅加斯·科穆宁', 1390, 1417, EMP, 'exact', 'exact', 'son of Alexios III; submitted to Timur', '阿历克塞三世之子；降于帖木儿'),
        ('R009334', 'Alexios IV Megas Komnenos', '阿历克塞四世·梅加斯·科穆宁', 1417, 1429, EMP, 'exact', 'exact', 'son of Manuel III; assassinated by his son John (26 April 1429)', '曼努埃尔三世之子；为其子约翰所刺（1429年4月26日）'),
        ('R009335', 'John IV Megas Komnenos', '约翰四世·梅加斯·科穆宁', 1429, 1460, EMP, 'exact', 'exact', 'son of Alexios IV; paid tribute to Mehmed II (1456); his grandson Alexios V was proclaimed very briefly on his death (April 1460)',
         '阿历克塞四世之子；向穆罕默德二世纳贡（1456年）；其卒后其孙阿历克塞五世极短暂受拥立（1460年4月）'),
        ('R009336', 'David Megas Komnenos', '大卫·梅加斯·科穆宁', 1460, 1461, EMP, 'exact', 'exact', 'son of Alexios IV; deposed his nephew; surrendered Trebizond (15 August 1461)', '阿历克塞四世之子；废其侄；献特拉比松（1461年8月15日）')]:
    R(TRE, rid, en, zh, s, e, tt, sp=sp, ep=ep, lst=LT, x_en=xe, x_zh=xz, src='enwiki;' + EB11T)

left = sorted(LEG_R - USED - DROP)
assert not left, left

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [CIL, LAT, TRE]
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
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
SU_ = ('rel.sunni_islam', 'Sunni Islam', '逊尼派伊斯兰教')
ARA = ('lang.classical_arabic', 'Arabic, the language of administration, coins and letters (Canby et al.)', '阿拉伯语，行政、钱币与文学之语言（坎比等）')
OGZ = ('lang.oghuz_turkic', 'Oghuz Turkish, of the house and its troops', '乌古斯突厥语，家族及其部众之语言')
TKM = ('eth.turkoman', 'The Artuqid house of the Döger Oghuz', '多格尔乌古斯部之阿尔图格家')
BB = ('Hereditary emirate of a Turkmen house with its military household', '突厥曼家族之世袭埃米尔制，有军事扈从')
S(HAS, BB, [('place.hasankeyf', 0, 1183, 'Hisn Kayfa', '希斯恩凯法'), ('place.amid', 1183, 0, 'Amid (Diyarbakır)', '阿米德（迪亚巴克尔）'),
            ('place.hasankeyf', 1183, 0, 'Hisn Kayfa, the old seat', '希斯恩凯法，旧驻地', 'secondary')], [SU_], [ARA, OGZ], [TKM])
S(MAR, BB, [('place.mardin', 0, 0, 'Mardin', '马尔丁'), ('place.mayyafariqin', 1118, 1185, 'Mayyafariqin, the second seat', '马亚法里金，第二驻地', 'secondary'),
            ('place.aleppo', 1118, 1122, 'Aleppo under Ilghazi', '伊尔加齐时之阿勒颇', 'secondary')], [SU_], [ARA, OGZ], [TKM])
S(BAL, ('Personal rule of an Artuqid emir', '阿尔图格家埃米尔之个人统治'), [('place.harput', 0, 0, 'Kharput', '哈尔普特'), ('place.aleppo', 1123, 1124, 'Aleppo', '阿勒颇', 'secondary')],
  [SU_], [OGZ], [('eth.turkoman', 'Balak, grandson of Artuq', '阿尔图格之孙巴拉克')])
S(KHA, BB, [('place.harput', 0, 0, 'Kharput', '哈尔普特')], [SU_], [ARA, OGZ], [TKM])
S(CIL, ('Feudal principality, from 1198 kingdom, of Armenian barons', '亚美尼亚男爵之封建公国，1198年起为王国'),
  [('place.vahka', 0, 1137, 'Vahka and the Taurus castles (Bardzrberd)', '瓦赫卡与托罗斯山诸堡（巴尔兹贝尔德）', 'seat', 'disputed'),
   ('place.tarsus', 1144, 1198, 'Tarsus (enwiki infobox); Anazarbus and Sis were also princely seats', '塔尔苏斯（英文维基信息框）；阿纳扎尔布斯与西斯亦为亲王驻地', 'seat', 'disputed'),
   ('place.sis', 1198, 0, 'Sis', '西斯')],
  [('rel.oriental_orthodoxy', 'The Armenian Apostolic Church (the catholicos at Hromkla, then Sis)', '亚美尼亚使徒教会（宗主教座先在赫罗姆克拉，后在西斯）')],
  [('lang.middle_armenian', 'Middle Armenian, of the court and the chronicles', '中古亚美尼亚语，宫廷与编年史之语言'),
   ('lang.latin', 'Latin and French, in the dealings with the Crusaders and the West', '拉丁语与法语，用于与十字军及西方之往来')],
  [('eth.armenian', 'The Rubenid and Hethumid houses', '鲁本家与海屯家')], gov_t=FEU)
S(LAT, ('Feudal empire of Frankish barons and Venice under an elected emperor', '选立皇帝下法兰克诸男爵与威尼斯之封建帝国'), [('place.constantinople', 0, 0, 'Constantinople', '君士坦丁堡')],
  [('rel.catholicism', 'Latin Christianity of the emperors and the Latin patriarch (most subjects Greek Orthodox)', '诸帝与拉丁宗主教之拉丁基督教（多数臣民为希腊正教）')],
  [('lang.french', 'Old French, of the court and the barons', '古法语，宫廷与诸男爵之语言'), ('lang.latin', 'Latin, for charters', '拉丁语，用于特许状')],
  [('eth.frank', 'The Flemish and French emperors and barons', '佛兰德与法兰西之皇帝与诸男爵')], gov_t=FEU)
S(TRE, ('Byzantine-style autocracy of the Grand Komnenoi', '大科穆宁家之拜占庭式专制'), [('place.trebizond', 0, 0, 'Trebizond', '特拉比松')],
  [('rel.eastern_orthodoxy', 'Greek Orthodox Christianity', '希腊正教')],
  [('lang.ancient_greek', 'Medieval Greek, of the court and the chronicle of Panaretos', '中古希腊语，宫廷与帕纳雷托斯编年史之语言')],
  [('eth.romaioi', 'The Grand Komnenoi and their Greek subjects', '大科穆宁家及其希腊臣民')])

d.delete_term('languages', 'lang.pontic_greek', reason='unused after Trebizond\'s language row moved to lang.ancient_greek (medieval Greek, to 1453) (S200)', source=W)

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
AK, LE, ET = 'Armenian Kingdom of Cilicia', 'Latin Empire', 'Empire of Trebizond'
MEAS = {
    HAS: [E(12, 1120, 0.16, 'Hisn Kayfa and the Tigris valley, with Kharput from 1124.', '希斯恩凯法与底格里斯河谷，1124年起兼哈尔普特。'),
          E(16, 1160, 0.2, 'Hisn Kayfa, Kharput and the lands south of Lake Van.', '希斯恩凯法、哈尔普特与凡湖以南诸地。'),
          E(14, 1200, 0.25, 'Amid and Hisn Kayfa.', '阿米德与希斯恩凯法。')],
    MAR: [E(28, 1120, 0.4, 'Mardin, Mayyafariqin, Nisibin and the Aleppo region at the height.', '极盛时之马尔丁、马亚法里金、尼西宾与阿勒颇地区。'),
          E(16, 1150, 0.25, 'Mardin, Mayyafariqin and Dara.', '马尔丁、马亚法里金与达拉。'),
          E(9, 1200, 0.15, 'Mardin, Dunaysir and their district after Mayyafariqin was lost.', '失马亚法里金后之马尔丁、杜奈西尔及其地区。'),
          E(9.5, 1250, 0.16, 'Mardin, Dunaysir and Nisibin.', '马尔丁、杜奈西尔与尼西宾。'),
          E(9, 1300, 0.14, 'Mardin and its district under the Ilkhans.', '伊利汗下之马尔丁及其地区。'),
          E(7, 1380, 0.11, 'Mardin and its district.', '马尔丁及其地区。')],
    BAL: [E(10, 1120, 0.11, 'Kharput, Palu and the upper Euphrates, with Aleppo in 1123–1124.', '哈尔普特、帕卢与幼发拉底河上游，1123—1124年兼阿勒颇。')],
    KHA: [E(8, 1210, 0.11, 'Kharput and its plain.', '哈尔普特及其平原。')],
    CIL: [G(20.7, 1120, 0.25, AK, '1111–1138'), G(34.3, 1170, 0.4, AK, '1152–1187'), G(59.6, 1210, 0.6, AK, '1202–1249'),
          G(59.5, 1255, 0.65, AK, '1250–1259'), G(36.7, 1315, 0.5, AK, '1305–1325'),
          G(29.4, 1365, 0.3, AK, '1363–1374', 'The kingdom after the Mamluks took the plain (1359).', '马穆鲁克取平原（1359年）后之王国。')],
    LAT: [G(89.2, 1212, 1.2, LE, '1210–1219', 'Thrace and Bithynia under the emperor, without the vassal states.', '皇帝直辖之色雷斯与比提尼亚，不含诸附庸国。'),
          G(46.8, 1240, 0.6, LE, '1236–1249', 'The later polygon (1250–1271, 3.0 thousand km²) draws Constantinople alone.', '其后之多边形（1250—1271年，3.0千平方公里）仅绘君士坦丁堡。')],
    TRE: [G(33.1, 1207, 0.5, ET, '1206–1209', 'With David\'s Paphlagonian conquests.', '含大卫于帕夫拉戈尼亚之征服。'), G(14.7, 1260, 0.3, ET, '1250–1293'),
          G(15.0, 1320, 0.33, ET, '1305–1332'), G(26.6, 1370, 0.35, ET, '1344–1384', 'The polygon includes the Laz lands and Perateia.', '多边形含拉兹之地与佩拉泰亚。'),
          G(26.7, 1430, 0.28, ET, '1415–1458')]}
GRADED = LEGA + [HAS, MAR, BAL, KHA]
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
ev('Sökmen takes Hisn Kayfa', '索克曼取希斯恩凯法', 'evt.annexation', 1102, 1102, [(HAS, 'party', 'start')],
   'Musa of Mosul\'s deputies handed the fortress to Sökmen, promised it for his help against Jokermish (TDV, 495/1102).', '摩苏尔之穆萨之副将以要塞交索克曼，此乃酬其助拒焦克尔米什之诺（土耳其宗教基金会伊斯兰百科全书，495年/1102年）。',
   src='enwiki;' + TSOK, place_id='place.hasankeyf')
d.link_event('E03131', HAS, role='party', source=W)
ev('Ilghazi takes Mardin', '伊尔加齐取马尔丁', 'evt.coup', 1106, 1106, [(MAR, 'party', 'start'), (HAS, 'affected', '')],
   'Ilghazi took Mardin from his nephew Ibrahim, son of Sökmen, and founded the Mardin branch (TDV, 500/1106; enwiki 1108).', '伊尔加齐自其侄、索克曼之子易卜拉欣手中取马尔丁，创马尔丁支（土耳其宗教基金会伊斯兰百科全书，500年/1106年；英文维基作1108年）。',
   src='enwiki;' + TMAR, place_id='place.mardin')
ev('Balak takes Kharput', '巴拉克取哈尔普特', 'evt.annexation', 1112, 1112, [(BAL, 'party', 'start')],
   'Balak took Kharput, held until then by the Çubuk beys under the Seljuks, and made it his seat.', '巴拉克取此前由丘布克诸贝伊于塞尔柱下所据之哈尔普特，以为驻地。', place_id='place.harput')
ev('Ilghazi takes Aleppo', '伊尔加齐取阿勒颇', 'evt.annexation', 1118, 1118, [(MAR, 'party', ''), ('P01915', 'affected', '')],
   'Invited by the qadi Ibn al-Khashshab and the notables after the murder of Lu\'lu\', Ilghazi took over Aleppo from the last Seljuk princes.', '卢卢遇害后应法官伊本·哈沙卜与显贵之请，伊尔加齐自末代塞尔柱王子手中接管阿勒颇。',
   place_id='place.aleppo')
ev('Battle of Ager Sanguinis', '血地之战', 'evt.battle', 1119, 1119, [(MAR, 'party', ''), (ANT, 'affected', '')],
   'Ilghazi destroyed the army of Antioch and killed Roger of Salerno (28 June 1119).', '伊尔加齐歼安条克军，杀萨莱诺的罗杰（1119年6月28日）。', src='enwiki;' + TILG)
ev('Battle of Didgori', '迪德戈里之战', 'evt.battle', 1121, 1121, [(GEO, 'party', ''), (MAR, 'affected', '')],
   'David IV of Georgia routed the coalition led by Ilghazi (12 August 1121) and took Tbilisi the next year.', '格鲁吉亚之大卫四世大败伊尔加齐所统之联军（1121年8月12日），翌年取第比利斯。')
ev('Death of Ilghazi', '伊尔加齐之死', 'evt.succession', 1122, 1122, [(MAR, 'affected', 'phase')],
   'Ilghazi died on his way to Mayyafariqin (8 November 1122); Timurtash took Mardin, his brother Suleiman Mayyafariqin, and Balak became head of the house.', '伊尔加齐赴马亚法里金途中卒（1122年11月8日）；提木尔塔什得马尔丁，其弟苏莱曼得马亚法里金，巴拉克为家族之首。')
ev('Capture of Baldwin II by Balak', '巴拉克擒鲍德温二世', 'evt.battle', 1123, 1123, [(BAL, 'party', ''), (JER, 'affected', '')],
   'Balak captured Baldwin II of Jerusalem near Gargar (April 1123), a year after taking Joscelin I of Edessa.', '巴拉克于加尔加尔附近擒耶路撒冷之鲍德温二世（1123年4月），此前一年擒埃德萨之乔斯林一世。')
ev('Death of Balak at Manbij', '巴拉克战死于曼比季', 'evt.siege', 1124, 1124, [(BAL, 'affected', 'end'), (HAS, 'party', '')],
   'Balak was killed by an arrow while besieging Manbij (6 May 1124); Dawud of Hisn Kayfa took Kharput.', '巴拉克围曼比季时中箭身亡（1124年5月6日）；希斯恩凯法之达乌德取哈尔普特。')
d.link_event('E03100', HAS, role='party', marks='phase', source=W)
ev('Division of Kharput from Hisn Kayfa', '哈尔普特自希斯恩凯法分立', 'evt.partition', 1185, 1185, [(KHA, 'party', 'start'), (HAS, 'affected', '')],
   'On Nur al-Din Muhammad\'s death his brother Abu Bakr kept Kharput against the young Sökmen II and founded a separate line.', '努尔丁·穆罕默德卒，其弟阿布·伯克尔据哈尔普特拒年幼之索克曼二世，另立一系。',
   src='enwiki;' + BIBL, place_id='place.harput')
ev('Ayyubid conquest of Amid and Hisn Kayfa', '阿尤布家征服阿米德与希斯恩凯法', 'evt.annexation', 1232, 1232, [(HAS, 'affected', 'end'), (AYY, 'party', '')],
   'Al-Kamil took Amid and then Hisn Kayfa from Mawdud, who was imprisoned in Damascus (TDV, 630/1232).', '卡米勒自毛杜德手中先取阿米德、后取希斯恩凯法，毛杜德被囚于大马士革（土耳其宗教基金会伊斯兰百科全书，630年/1232年）。',
   src='enwiki;' + TART, place_id='place.amid')
ev('Kayqubad I takes Kharput', '凯库巴德一世取哈尔普特', 'evt.annexation', 1234, 1234, [(KHA, 'affected', 'end'), (RUM, 'party', '')],
   'The Rum sultan Kayqubad I took Kharput from Artuq Shah.', '罗姆苏丹凯库巴德一世自阿尔图格沙手中取哈尔普特。', place_id='place.harput')
ev('Mongol siege of Mardin', '蒙古围马尔丁', 'evt.siege', 1259, 1260, [(MAR, 'affected', 'phase'), (MON, 'party', '')],
   'After the fall of Mayyafariqin Hülegü\'s army besieged Mardin for eight months; Ghazi I died and his son Qara Arslan surrendered the city and submitted.', '马亚法里金陷落后旭烈兀之军围马尔丁八月；加齐一世卒，其子卡拉·阿尔斯兰献城降附。',
   src='enwiki;' + ILIS, place_id='place.mardin')
ev('Timur takes Mardin', '帖木儿取马尔丁', 'evt.siege', 1394, 1394, [(MAR, 'affected', ''), (TIM, 'party', '')],
   'Timur took Mardin; Isa submitted to him, but the region stayed contested with the Qara Qoyunlu.', '帖木儿取马尔丁；伊萨降之，然其地仍与黑羊王朝相争。', place_id='place.mardin')
ev('Qara Yusuf takes Mardin', '卡拉·优素福取马尔丁', 'evt.annexation', 1409, 1409, [(MAR, 'affected', 'end'), (QQ, 'party', '')],
   'The Qara Qoyunlu ruler Qara Yusuf took Mardin; the last Artuqid, al-Salih Ahmad, left for Mosul (TDV; Britannica 1408).', '黑羊王朝之卡拉·优素福取马尔丁；末代阿尔图格家萨利赫·艾哈迈德奔摩苏尔（土耳其宗教基金会伊斯兰百科全书；大英百科全书作1408年）。',
   src='enwiki;' + BART, place_id='place.mardin')
ev('Ruben settles at Bardzrberd', '鲁本据巴尔兹贝尔德', 'evt.independence', 1080, 1080, [(CIL, 'party', 'start')],
   'Ruben, a lieutenant of Gagik II, established himself at Bardzrberd in the Taurus, founding the Rubenid lordship (Britannica).', '加吉克二世之部将鲁本据托罗斯山中之巴尔兹贝尔德，创鲁本家之领地（大英百科全书）。',
   src='enwiki;' + BLES, start_precision='circa', end_precision='circa', certainty='disputed')
ev('John II Komnenos conquers Cilicia', '约翰二世·科穆宁征服奇里乞亚', 'evt.invasion', 1137, 1137, [(CIL, 'affected', 'end'), (BYZ, 'party', '')],
   'John II took the Cilician cities and Leo I\'s fortresses and carried Leo and his sons to Constantinople.', '约翰二世取奇里乞亚诸城与利翁一世之要塞，掳利翁父子至君士坦丁堡。', src='enwiki;' + BLES)
ev('Thoros II recovers Cilicia', '托罗斯二世收复奇里乞亚', 'evt.restoration', 1144, 1144, [(CIL, 'party', 'start')],
   'Escaped from Constantinople, Thoros II retook the Rubenid mountain fortresses and then the cities of the plain (enwiki 1144; Britannica 1145).', '托罗斯二世逃离君士坦丁堡，先收复鲁本家之山地要塞，后取平原诸城（英文维基作1144年；大英百科全书作1145年）。',
   src='enwiki;' + BLES, start_precision='circa', end_precision='circa')
ev('Coronation of Leo I of Armenia', '亚美尼亚之利翁一世加冕', 'evt.reform', 1198, 1198, [(CIL, 'party', 'phase')],
   'Prince Leo II was crowned king at Tarsus (6 January 1198) with a crown sent by the emperor Henry VI and the pope.', '利翁二世亲王以亨利六世皇帝与教皇所赐之冠于塔尔苏斯加冕为王（1198年1月6日）。')
ev('Marriage of Hethum I and Isabella', '海屯一世与伊莎贝拉成婚', 'evt.succession', 1226, 1226, [(CIL, 'party', 'phase')],
   'After the regent Constantine of Baberon deposed Philip of Antioch, Queen Isabella was married to his son Hethum, who was crowned king (June 1226).', '摄政巴贝隆的君士坦丁废安条克的腓力后，伊莎贝拉女王嫁其子海屯，海屯加冕为王（1226年6月）。')
ev('Battle of Mari', '马里之战', 'evt.battle', 1266, 1266, [(CIL, 'affected', ''), (MAM, 'party', '')],
   'Baybars\' army routed the Armenians (24 August 1266), captured Prince Leo and sacked Sis, Ayas and Adana.', '拜巴尔斯之军大败亚美尼亚人（1266年8月24日），擒利翁王子，劫西斯、阿亚斯与阿达纳。')
ev('Murder of Leo IV and the Lusignan succession', '利翁四世遇弑与吕西尼昂家继位', 'evt.succession', 1341, 1342, [(CIL, 'affected', 'phase')],
   'The barons murdered Leo IV (1341) and chose his Lusignan nephew Guy, crowned as Constantine II (1342).', '诸男爵弑利翁四世（1341年），推立其吕西尼昂家之甥居伊，加冕为君士坦丁二世（1342年）。')
ev('Mamluk capture of Sis', '马穆鲁克取西斯', 'evt.annexation', 1375, 1375, [(CIL, 'affected', 'end'), (MAM, 'party', '')],
   'The Mamluks took Sis and the last fortresses (April 1375) and carried Leo V to Cairo (Britannica).', '马穆鲁克取西斯及最后之要塞（1375年4月），掳利翁五世至开罗（大英百科全书）。', src='enwiki;' + BLES, place_id='place.sis')
ev('Sack of Constantinople (1204)', '君士坦丁堡之劫（1204年）', 'evt.siege', 1204, 1204, [(LAT, 'party', 'start'), (BYZ, 'affected', '')],
   'The Fourth Crusade and Venice stormed Constantinople (12–13 April 1204) and elected Baldwin of Flanders emperor (ODB).', '第四次十字军与威尼斯攻陷君士坦丁堡（1204年4月12—13日），选佛兰德的鲍德温为帝（拜占庭牛津辞典）。',
   src='enwiki;' + ODB, place_id='place.constantinople')
ev('Battle of Adrianople (1205)', '阿德里安堡之战（1205年）', 'evt.battle', 1205, 1205, [(LAT, 'affected', ''), (BUL, 'party', '')],
   'Kaloyan of Bulgaria routed the Latins (14 April 1205) and captured Baldwin I, who died a captive.', '保加利亚之卡洛扬大败拉丁人（1205年4月14日），擒鲍德温一世，后者卒于囚中。')
ev('Death of Henry of Flanders', '佛兰德的亨利之死', 'evt.succession', 1216, 1216, [(LAT, 'affected', 'phase')],
   'Henry died at Thessalonica (11 June 1216); his successor Peter of Courtenay was captured on the way by Theodore of Epirus.', '亨利卒于塞萨洛尼基（1216年6月11日）；其继者考特尼的彼得途中为伊庇鲁斯之狄奥多尔所擒。')
ev('Reconquest of Constantinople', '收复君士坦丁堡', 'evt.annexation', 1261, 1261, [(LAT, 'affected', 'end'), (BYZ, 'party', '')],
   'Alexios Strategopoulos took Constantinople for Michael VIII (25 July 1261); Baldwin II fled.', '亚历克塞·斯特拉特戈普洛斯为米海尔八世取君士坦丁堡（1261年7月25日）；鲍德温二世出逃。',
   src='enwiki;' + ODB, place_id='place.constantinople')
ev('Foundation of the Empire of Trebizond', '特拉比松帝国之建立', 'evt.independence', 1204, 1204, [(TRE, 'party', 'start'), (GEO, 'party', '')],
   'Alexios and David Komnenos took Trebizond with troops of their aunt Queen Tamar of Georgia (April 1204).', '阿历克塞与大卫·科穆宁借其姑母格鲁吉亚女王塔玛尔之军取特拉比松（1204年4月）。',
   src='enwiki;' + EB11T, place_id='place.trebizond')
ev('Seljuk capture of Sinope (1214)', '塞尔柱取锡诺普（1214年）', 'evt.siege', 1214, 1214, [(TRE, 'affected', 'phase'), (RUM, 'party', '')],
   'Kaykaus I captured Alexios I and took Sinope (1 November 1214); Alexios was released as the sultan\'s tributary.', '凯卡乌斯一世擒阿历克塞一世，取锡诺普（1214年11月1日）；阿历克塞以苏丹纳贡者之身获释。',
   src='enwiki;' + WHET)
ev('John II takes the title of emperor of the East', '约翰二世改称东方皇帝', 'evt.reform', 1282, 1282, [(TRE, 'party', 'phase')],
   'On his marriage to Eudokia Palaiologina John II gave up the title of emperor of the Romans for "emperor of all the East, the Iberians and Perateia".', '约翰二世娶欧多基娅·帕列奥罗格娜之际，弃“罗马人皇帝”之号，改称“全东方、伊比利亚人与佩拉泰亚之皇帝”。',
   src='enwiki;' + WHET)
ev('Trapezuntine civil wars', '特拉布宗内战', 'evt.civil_war', 1340, 1349, [(TRE, 'affected', 'phase')],
   'Irene Palaiologina, Anna Anachoutlou, John III and Michael fought for the throne with the archons and the Laz until Alexios III was crowned (1349).', '伊琳娜·帕列奥罗格娜、安娜·阿纳胡特卢、约翰三世与米海尔与诸执政官及拉兹人相争，至阿历克塞三世加冕（1349年）。')
ev('Ottoman conquest of Trebizond', '奥斯曼征服特拉比松', 'evt.siege', 1461, 1461, [(TRE, 'affected', 'end'), (OTT, 'party', '')],
   'After a month-long siege by land and sea Mehmed II received the surrender of David (15 August 1461).', '穆罕默德二世水陆围城一月后受大卫之降（1461年8月15日）。', src='enwiki;' + EB11T, place_id='place.trebizond')

# ------------------------------------------------------------------ 7. records: none new (C167's two tests are adds under D1–D2 a; C195 moved to B20 in S199)
# ------------------------------------------------------------------ 8. administrations (W10): none — Cilicia's gap (1137–1144) is Byzantine; the lands pass to polities in the data
#     (the Ayyubids, Rum, the Qara Qoyunlu, the Mamluks, Byzantium, the Ottomans).

# ------------------------------------------------------------------ 9. relations
REL = [(HAS, SEL, 'vassal_of', 1102, 1118, 'Sökmen professed allegiance to Muhammad Tapar (TDV).', '索克曼向穆罕默德·塔帕尔称臣（土耳其宗教基金会伊斯兰百科全书）。', 'probable'),
       (HAS, MAR, 'vassal_of', 1106, 1122, 'Ibrahim and Dawud acknowledged their uncle Ilghazi as head of the house (TDV; enwiki).', '易卜拉欣与达乌德奉其叔伊尔加齐为家族之首（土耳其宗教基金会伊斯兰百科全书；英文维基）。', 'probable'),
       (HAS, ZSY, 'vassal_of', 1146, 1174, 'Vassals of Nur al-Din (Bosworth).', '努尔丁之附庸（博斯沃思）。', 'probable'),
       (HAS, AYY, 'vassal_of', 1183, 1232, 'Saladin gave them Amid; vassals of al-Adil, al-Kamil and al-Ashraf.', '萨拉丁授以阿米德；为阿迪勒、卡米勒与阿什拉夫之附庸。', 'probable'),
       (HAS, AYY, 'merged_into', 1232, '', 'Al-Kamil took Amid and Hisn Kayfa.', '卡米勒取阿米德与希斯恩凯法。', 'certain'),
       (MAR, SEL, 'vassal_of', 1106, 1118, 'Ilghazi held Mardin as a subject of the Seljuk state (TDV).', '伊尔加齐以塞尔柱国之臣属据马尔丁（土耳其宗教基金会伊斯兰百科全书）。', 'probable'),
       (MAR, ZEN, 'vassal_of', 1130, 1146, 'Timurtash accepted Zengi\'s hegemony after Saruj (1130).', '萨鲁季之战（1130年）后提木尔塔什受赞吉之霸权。', 'probable'),
       (MAR, ZMO, 'vassal_of', 1146, 1183, 'Under the Zengids of Mosul.', '在摩苏尔赞吉家之下。', 'disputed'),
       (MAR, AYY, 'vassal_of', 1183, 1260, 'Yuluq Arslan and his successors were vassals of Saladin and his heirs.', '尤卢克·阿尔斯兰及其继者为萨拉丁及其后嗣之附庸。', 'probable'),
       (MAR, ILK, 'vassal_of', 1260, 1335, 'Qara Arslan and his successors ruled under the Ilkhans.', '卡拉·阿尔斯兰及其继者在伊利汗下统治。', 'certain'),
       (MAR, QQ, 'vassal_of', 1384, 1394, 'Isa submitted to Qara Mehmed.', '伊萨降于卡拉·穆罕默德。', 'probable'),
       (MAR, TIM, 'vassal_of', 1394, 1405, 'Isa submitted to Timur.', '伊萨降于帖木儿。', 'probable'),
       (MAR, QQ, 'merged_into', 1409, '', 'Qara Yusuf took Mardin.', '卡拉·优素福取马尔丁。', 'certain'),
       (BAL, MAR, 'vassal_of', 1112, 1122, 'Under Ilghazi as head of the house.', '在家族之首伊尔加齐之下。', 'disputed'),
       (BAL, HAS, 'merged_into', 1124, '', 'Dawud took Kharput on Balak\'s death.', '巴拉克卒，达乌德取哈尔普特。', 'probable'),
       (KHA, HAS, 'split_from', 1185, '', 'Abu Bakr kept Kharput against Sökmen II.', '阿布·伯克尔据哈尔普特拒索克曼二世。', 'certain'),
       (KHA, AYY, 'vassal_of', 1185, 1232, 'Between the Ayyubids and the Rum sultans, mostly under Ayyubid overlordship.', '周旋于阿尤布家与罗姆苏丹之间，多在阿尤布宗主权下。', 'disputed'),
       (KHA, RUM, 'merged_into', 1234, '', 'Kayqubad I took Kharput.', '凯库巴德一世取哈尔普特。', 'certain'),
       (CIL, BYZ, 'vassal_of', 1158, 1170, 'Thoros II submitted to Manuel I and kept his rule.', '托罗斯二世向曼努埃尔一世称臣而保其治。', 'probable'),
       (CIL, MON, 'vassal_of', 1247, 1260, 'Sempad\'s and Hethum I\'s missions to the Mongol court (1247, 1254).', '森帕德与海屯一世出使蒙古宫廷（1247、1254年）。', 'probable'),
       (CIL, ILK, 'vassal_of', 1260, 1335, 'Allies and vassals of the Ilkhans.', '伊利汗国之盟友与附庸。', 'probable'),
       (CIL, MAM, 'merged_into', 1375, '', 'The Mamluks took Sis.', '马穆鲁克取西斯。', 'certain'),
       (LAT, BYZ, 'merged_into', 1261, '', 'Michael VIII recovered Constantinople.', '米海尔八世收复君士坦丁堡。', 'certain'),
       (TRE, RUM, 'vassal_of', 1214, 1243, 'Alexios I was released as the sultan\'s tributary after Sinope.', '锡诺普之后阿历克塞一世以苏丹纳贡者之身获释。', 'probable'),
       (TRE, MON, 'vassal_of', 1243, 1260, 'Tribute to the Mongols after Köse Dağ.', '克塞山之战后向蒙古纳贡。', 'probable'),
       (TRE, ILK, 'vassal_of', 1260, 1335, 'Tribute to the Ilkhans.', '向伊利汗国纳贡。', 'disputed'),
       (TRE, TIM, 'vassal_of', 1400, 1405, 'Manuel III submitted to Timur.', '曼努埃尔三世降于帖木儿。', 'probable'),
       (TRE, OTT, 'vassal_of', 1456, 1461, 'Tribute to Mehmed II from 1456.', '1456年起向穆罕默德二世纳贡。', 'probable'),
       (TRE, OTT, 'merged_into', 1461, '', 'Mehmed II took Trebizond.', '穆罕默德二世取特拉比松。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17) and flags (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(CIL, AK, 'same', 'Q335088', 'Snapshots 1099–1374 (20.5–59.7 thousand km²) (date_check: the data has c. 1080–1137 and 1144–1375; the polygons draw no gap)',
   '快照1099—1374年（2.05万至5.97万平方公里）（date_check：本数据为约1080—1137年与1144—1375年；多边形未绘中断）')
CW(LAT, LE, 'same', 'Q178897', 'Snapshots 1206–1278 (3.0–92.6 thousand km²) (date_check: the data has 1204–1261; the 1262–1278 polygon is after the empire\'s end)',
   '快照1206—1278年（0.3万至9.26万平方公里）（date_check：本数据为1204—1261年；1262—1278年多边形在帝国终结之后）')
CW(TRE, ET, 'same', 'Q178913', 'Snapshots 1206–1462 (13.6–33.1 thousand km²)', '快照1206—1462年（1.36万至3.31万平方公里）')
d.add_flag(TRE, start=1385, end=1461, commons_file='Banner of the Empire of Trebizond.svg', evidence='depicted', source='enwiki;' + ANDR, start_precision='circa',
           name_en='Banner with the double-headed eagle', name_zh='双头鹰旗', certainty='disputed',
           note_en=('The double-headed eagle (gold on red) marks Trebizond on Western portolan charts of the 14th and 15th centuries (Androudis 2017); the Commons drawing follows '
                    'a chart of c. 1385. Double-headed eagles appear on the empire\'s coins from the mid-14th century; a 1421 source shows a yellow flag with a red single-headed eagle.'),
           note_zh=('14、15世纪西方波特兰海图以双头鹰（红底金鹰）标特拉比松（安德鲁季斯2017年）；维基共享资源之图据约1385年之海图。14世纪中叶起帝国钱币上见双头鹰；1421年之一资料则绘黄底红色单头鹰旗。'))

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); the S198–S199 amirates, Rum and Edessa for the region and period.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOC = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Islamic tradition of its region.', '本地区伊斯兰传统中之一般成就。')
GC = g('C', 'Rule through the house and its military household.', '经家族与军事扈从统治。')
SC = g('C', 'Ordinary for the medieval Near East.', '中世纪近东之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
CHR = g('C', 'Ordinary output in the Christian tradition of its region.', '本地区基督教传统中之一般成就。')
FEUG = g('C', 'A feudal monarchy over barons with castles of their own.', '统辖自有城堡之诸男爵之封建君主制。')
RT = {}
RT[HAS] = [CC(AGR, g('B', 'Won at Harran (1104); took Kharput and Siirt.', '胜于哈兰（1104年）；取哈尔普特与锡尔特。'), CU, TC, GC, SC),
           CC(AGR, LOC, g('B', 'Kara Arslan\'s Arabic Dioscorides and the Hasankeyf bridge.', '卡拉·阿尔斯兰之阿拉伯文迪奥斯科里德斯与哈桑凯伊夫大桥。'), TC, GC, SC),
           CC(g('C', 'Amid\'s crafts and trade.', '阿米德之手工业与贸易。'), VAS, g('B', 'The Artuqid school of painting and metalwork at Amid.', '阿米德之阿尔图格画派与金属工艺。'),
              g('A', 'Al-Jazari\'s Book of Ingenious Mechanical Devices (1206).', '贾扎里《精巧机械装置知识之书》（1206年）。'), GC, SC)]
RT[MAR] = [CC(AGR, g('B', 'Won at Ager Sanguinis; took Aleppo and Mayyafariqin.', '胜于血地之战；取阿勒颇与马亚法里金。'), CU, TC, GC, SC),
           CC(AGR, LOC, CU, TC, GC, SC),
           CC(AGR, VAS, g('B', 'The mosque of Dunaysir and Mardin\'s buildings.', '杜奈西尔清真寺与马尔丁之建筑。'), TC, GC, SC),
           CC(AGR, g('C', 'Held Mardin for eight months against the Mongols.', '拒蒙古守马尔丁八月。'), CU, TC, GC, SC),
           CC(AGR, VAS, CU, TC, GC, SC),
           CC(AGR, VAS, g('C', 'The Sultan Isa madrasa (1385).', '苏丹伊萨经学院（1385年）。'), TC, GC, SC)]
RT[BAL] = [CC(AGR, g('B', 'Captured Joscelin I and Baldwin II of Jerusalem.', '擒乔斯林一世与耶路撒冷之鲍德温二世。'), CU, TC, g('C', 'An emir\'s personal rule.', '埃米尔之个人统治。'), SC)]
RT[KHA] = [CC(AGR, VAS, CU, TC, GC, SC)]
RT[CIL] = [CC(AGR, g('C', 'Took the Cilician cities from Byzantium.', '自拜占庭取奇里乞亚诸城。'), CHR, TC, FEUG, SC),
           CC(g('C', 'Cilicia\'s farms and the first Italian trade.', '奇里乞亚之农业与最早之意大利贸易。'), g('C', 'Drove out the Byzantines; fought Antioch.', '逐拜占庭人；与安条克交战。'), CHR, TC, FEUG, SC),
           CC(g('B', 'Ayas and the Levant trade; Venetian and Genoese privileges.', '阿亚斯与黎凡特贸易；威尼斯与热那亚之特权。'), g('B', 'Leo I\'s wars for Antioch.', '利翁一世争安条克之战。'),
              g('B', 'Nerses of Lambron and the Cilician church.', '兰布朗的涅尔塞斯与奇里乞亚教会。'), TC, g('B', 'A crowned kingdom with Western law and offices.', '有西方法律与官职之加冕王国。'), SC),
           CC(g('B', 'Ayas a terminus of the Mongol trade routes.', '阿亚斯为蒙古商路之终点。'), g('C', 'Mongol allies; beaten at Mari (1266).', '蒙古之盟友；败于马里（1266年）。'),
              g('A', 'Toros Roslin\'s illuminated manuscripts.', '托罗斯·罗斯林之泥金抄本。'), TC, FEUG, SC),
           CC(g('C', 'Trade at Ayas despite the raids.', '袭掠之下阿亚斯之贸易。'), g('D', 'Mamluk raids; Hromkla and Ayas lost.', '马穆鲁克袭掠；失赫罗姆克拉与阿亚斯。'), CHR, TC,
              g('D', 'Brothers deposing each other; a king murdered.', '兄弟相废；国王遇弑。'), SC),
           CC(g('D', 'The plain and its ports lost.', '失平原及其港口。'), g('D', 'Lost the plain and Sis to the Mamluks.', '平原与西斯失于马穆鲁克。'), CHR, TC,
              g('D', 'Kings chosen and murdered by the barons.', '诸王由男爵推立又遭弑杀。'), SC)]
RT[LAT] = [CC(g('C', 'Constantinople\'s trade in Venetian hands.', '君士坦丁堡之贸易操于威尼斯人之手。'), g('C', 'Beaten at Adrianople; Henry held Thrace.', '败于阿德里安堡；亨利保色雷斯。'), CHR, TC,
              g('C', 'A feudal empire with a written settlement of 1204.', '有1204年成文约定之封建帝国。'), g('D', 'Latin rule over hostile Greek subjects.', '拉丁人统治敌视之希腊臣民。')),
           CC(g('D', 'A capital stripped of its wealth.', '财富被掠空之都城。'), g('D', 'Lost its provinces to Nicaea and Bulgaria.', '诸省失于尼西亚与保加利亚。'), CHR, TC,
              g('D', 'Regents and an emperor begging in the West.', '摄政与赴西方乞援之皇帝。'), g('D', 'Latin rule over hostile Greek subjects.', '拉丁人统治敌视之希腊臣民。'))]
RT[TRE] = [CC(AGR, g('C', 'Took the Pontic and Paphlagonian coast; lost it.', '取本都与帕夫拉戈尼亚沿岸；旋失之。'), g('C', 'Byzantine court culture at Trebizond.', '特拉比松之拜占庭宫廷文化。'), TC,
              g('C', 'A Byzantine-style court with Georgian backing.', '有格鲁吉亚支持之拜占庭式宫廷。'), SC),
           CC(g('B', 'Silk and spice routes from Tabriz to the Black Sea.', '自大不里士至黑海之丝绸与香料之路。'), VAS, g('B', 'Hagia Sophia of Trebizond and its frescoes.', '特拉比松圣索菲亚教堂及其壁画。'), TC,
              g('C', 'Emperors ruling with the archons.', '与诸执政官共治之皇帝。'), SC),
           CC(g('B', 'The Genoese and Venetian trade at Trebizond.', '特拉比松之热那亚与威尼斯贸易。'), LOC, g('B', 'Astronomy and learning under Gregory Chioniades.', '格里高利·齐奥尼亚德斯时之天文与学术。'), TC,
              g('D', 'Civil wars among the archons (1340–1349).', '诸执政官间之内战（1340—1349年）。'), SC),
           CC(g('B', 'Silk trade revived under Alexios III.', '阿历克塞三世时丝绸贸易复兴。'), g('C', 'Held off the Turkmen by arms and marriages.', '以兵与联姻制土库曼人。'),
              g('B', 'Panaretos\'s chronicle and the Sumela chrysobull.', '帕纳雷托斯之编年史与苏美拉金印诏书。'), TC, g('C', 'A restored imperial court.', '复振之帝国宫廷。'), SC),
           CC(g('C', 'Trade shrinking with the Ottoman advance.', '奥斯曼推进下日缩之贸易。'), VAS, g('C', 'Bessarion and the late Trapezuntine scholars.', '贝萨里翁与晚期特拉布宗学者。'), TC, g('C', 'Emperors murdering their fathers.', '弑父之皇帝。'), SC)]
RSRC = {HAS: 'enwiki;' + TART, MAR: 'enwiki;' + TART, BAL: 'enwiki;' + BIBL, KHA: 'enwiki;' + BIBL, CIL: 'enwiki;' + BLES, LAT: 'enwiki;' + ODB, TRE: 'enwiki;' + EB11T}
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
