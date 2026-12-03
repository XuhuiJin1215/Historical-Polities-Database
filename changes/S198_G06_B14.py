"""S198 — S3-G06-B14: Jazira, Syria and Iraq, 935–1262 (the Hamdanid emirates of Mosul and Aleppo, the Marwanids, the Uqaylids, the Mirdasids, the Burids
and the Zengids; adds the Mazyadids, the Numayrids, the Banu Munqidh, the Banu Ammar, the Syrian Seljuks, the Begteginids, the Lu'lu'ids and the Inalids;
re-cuts the Zengid partition of 1146 under R4 (C173); tests the Jarrahids (C143) and the "Hamdanid Emirates" crosswalk (C137)).
PROPOSED 2026-11-17. Report notes/sessions/2026-11-17-S198-G06-B14.md. Template: changes/S197_G06_B13.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: 45 phases under the defaults (W1 guide about 45); about 120 ruler rows researched.

Switches (recommendation first; see the report):
  D1 Hamdanid Mosul (P00362), start: 'a' 935 (Nasir al-Dawla took Mosul by force and the caliph recognised him for a fixed tribute; nominal start 905) |
     'b' 929 (legacy; Nasir al-Dawla's first succession to his father's power base).
  D2 Hamdanid Aleppo (P01405), 968–977: 'a' one span (Sa'd al-Dawla held Homs and his father's lands while the ghulam Qarghuya held Aleppo as a Byzantine
     protectorate, recorded i5_v1) | 'b' a gap 968–977 (the emirate's capital under emirs the emperor named).
  D3 Hamdanid Aleppo after 1002: 'a' to 1016 (Lu'lu' and Mansur as a phase: an internal takeover with no state article of its own) |
     'b' end 1004 (legacy), the Lu'lu' regime added as its own polity 1004–1016.
  D4 The Mirdasids (P00462), spans: 'a' from c. 1014 (Salih's Euphrates emirate at al-Rahba), one span to 1057 (Thimal kept al-Rahba 1038–1042), a gap
     1057–1060 | 'b' legacy spans 1024–1038, 1048–1058 and 1060–1080.
  D5 The Zengid branches of Sinjar and Jazirat ibn Umar (R4): 'a' added (Sinjar 1174–1220, Jazira 1183–1251: own succession, coins and wars, Ayyubid vassals)
     | 'b' recorded i5_v3 (appanages of the house that served their overlords).
  D6 The Syrian Seljuks (C154, R4): 'a' two polities (Tutush's realm continued at Aleppo by Ridwan, 1092–1118; Duqaq's breakaway Damascus 1095–1104) |
     'b' one polity 1092–1118 with Duqaq as a co-monarch.
  D7 The Begteginids of Erbil: 'a' from 1190 (Gökböri's Erbil; earlier lords held it as a Zengid fief) | 'b' from 1144 (Ali Küçük, Yusuf and Gökböri).
  D8 The Jarrahids of Palestine (C143): 'a' recorded i1 (Fatimid iqta'-holders whose revolts made no lasting state) | 'b' added (1011–1013, 1024–1029).

Run from the repo root:  python changes/S198_G06_B14.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S198_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S198')
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in ('P00362', 'P01405', 'P00436', 'P00439', 'P00462', 'P01408', 'P00518')}
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
MOS, ALE, MAR, UQA, MIR, BUR, ZEN = ('P00362', 'P01405', 'P00436', 'P00439', 'P00462', 'P01408', 'P00518')
BYZ, ABB, ABR, FAT, BUY, IKH, SEL, AYY, MON, ILK, ANT, TRI, RUM = ('P00176', 'P00313', 'P01402', 'P00385', 'P00406', 'P00407', 'P00471', 'P00541', 'P00561',
                                                                  'P00598', 'P00500', 'P00506', 'P00493')
TAG = ('S3-G06-B14 (S198): ', 'S3-G06-B14（S198）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

TNAS, THAM, BZAN, BMAZ, TRID, TDUK, TBEG, TKOK, TKAY, TINA, TUKA, TMIR, TAMM, TMUN, TZEN, TTUG, TCER = (
    'tdv_nasiruddevle', 'tdv_hamdaniler', 'britannica_zangids', 'britannica_mazyadids', 'tdv_ridvan', 'tdv_dukak', 'tdv_begteginliler', 'tdv_kokbori',
    'tdv_kaymaz', 'tdv_inalogullari', 'tdv_ukayliler', 'tdv_mirdasiler', 'tdv_ammarogullari', 'tdv_munkiz', 'tdv_zengiler', 'tdv_tugtegin', 'tdv_cerrahiler')
TDV = 'TDV İslâm Ansiklopedisi (Türkiye Diyanet Vakfı), '
for args in [
        (TNAS, TDV + '"NÂSIRÜDDEVLE" (read through a search extract)', 'https://islamansiklopedisi.org.tr/nasiruddevle', DATE,
         'Read through a search extract: Nasir al-Dawla seized Mosul and its region without the caliph al-Radi\'s permission (323/935); al-Radi reacted by appointing his '
         'uncle Abu\'l-Ala Sa\'id ibn Hamdan governor.'),
        (THAM, TDV + '"HAMDÂNÎLER" (read through a search extract)', 'https://islamansiklopedisi.org.tr/hamdaniler', DATE,
         'Read through a search extract: after Abu\'l-Hayja\'s death the caliph al-Muqtadir gave Mosul to his brothers Nasr and Abu\'l-Ala Sa\'id, leaving Hasan the west of '
         'Diyar Rabi\'a; later Hasan retook Mosul and had his uncle Sa\'id killed (323/935).'),
        (BZAN, 'Encyclopaedia Britannica, "Zangid dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Zangid-dynasty', DATE,
         'Read through a search extract: the Zangids ruled northern Iraq and Syria 1127–1222; after Zangi\'s death (1146) his sons divided the state, Syria falling to Nur al-Din '
         '(1146–74) and al-Jazira to Sayf al-Din Ghazi I (1146–49); Badr al-Din Lu\'lu\' rose as regent for the last Zangid Nasir al-Din Mahmud (r. 1219–22) and ruled Mosul '
         'as atabeg 1222–1259.'),
        (BMAZ, 'Encyclopaedia Britannica, "Mazyadid Dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Mazyadid-dynasty', DATE,
         'Read through a search extract: Arab dynasty that ruled central Iraq from its capital at al-Hillah from about 961 to 1150; after Dubays\' death the brothers fought '
         'one another; the dynasty submitted to the Seljuq sultan Mas\'ud in 1150 and al-Hillah was given to one of the sultan\'s generals.'),
        (TRID, TDV + 'A. Sevim, "RIDVÂN b. TUTUŞ" (read through a search extract)', 'https://islamansiklopedisi.org.tr/ridvan-b-tutus', DATE,
         'Read through a search extract: on hearing of Tutush\'s death (26 February 1095) Ridwan returned to Aleppo and took over the Syrian Seljuk state without opposition; '
         'his brother Duqaq went secretly to Damascus and founded the Seljuk melikate there; Ridwan besieged Damascus without success, and the Syrian Seljuk state was split '
         'into the melikates of Aleppo and Damascus (488/1095).'),
        (TDUK, TDV + 'A. Özaydın, "DUKAK b. TUTUŞ" (read through search extracts)', 'https://islamansiklopedisi.org.tr/dukak-b-tutus', DATE,
         'Read through search extracts: Duqaq, Seljuk melik of Damascus 1095–1104; Ridwan did not recognise the Damascus melikate and saw himself as the only legitimate ruler of '
         'the Syrian Seljuks; on Duqaq\'s death his infant son Tutush was raised and the government left wholly to the atabeg Toghtekin, founding the Damascus atabegate (1104).'),
        (TBEG, TDV + 'C. Alptekin, "BEGTEGİNLİLER" (read through a search extract)', 'https://islamansiklopedisi.org.tr/begteginliler', DATE,
         'Read through a search extract: the dynasty is named after Begtegin, father of the founder Zayn al-Din Ali Küçük, and is also called the Atabegate of Erbil; Ali Küçük served '
         'Zangi (Mosul revolt suppressed 1145; Fenek 1146).'),
        (TKOK, TDV + 'G. Öğün Bezer, "KÖKBÖRİ" (read through search extracts and the PDF page)', 'https://islamansiklopedisi.org.tr/kokbori', DATE,
         'Read through search extracts: last ruler of the Begteginids (1190–1233); Erbil was granted to his father Ali Küçük by Zangi as an iqta\' in 526 (1132); on Ali Küçük\'s '
         'death (1168) the atabeg Mujahid al-Din Kaymaz imprisoned Kökböri and raised his brother Yusuf Yinal Tegin; Saladin granted Kökböri Erbil with Shahrazur.'),
        (TKAY, TDV + 'S. al-Sakkar, "MÜCÂHİDÜDDİN KAYMAZ" (read through a search extract)', 'https://islamansiklopedisi.org.tr/mucahiduddin-kaymaz', DATE,
         'Read through a search extract: after Ali Küçük\'s death (563/1168) Kaymaz imprisoned Kökböri and raised Yusuf Yinal Tegin; Kökböri entered the service of the atabeg of '
         'Mosul Sayf al-Din Ghazi II and received Harran; Erbil thereby became subject to Mosul, Yusuf governing under Kaymaz\'s tutelage.'),
        (TINA, TDV + 'A. Sevim, "İNALOĞULLARI" (read through search extracts)', 'https://islamansiklopedisi.org.tr/inalogullari', DATE,
         'Read through search extracts: Sadr ruled Amid after Tutush\'s campaign; after Sadr\'s death his brother (or son) Inal, the real founder, succeeded (491/1098) but died soon '
         'and his son Ibrahim followed; the vizier Mu\'ayyad al-Din ibn Nisan held power in fact; after his death (551/1156) his son Abu\'l-Qasim Ali governed the beylik as vizier.'),
        (TUKA, TDV + 'G. Öğün Bezer, "UKAYLÎLER" (read through search extracts)', 'https://islamansiklopedisi.org.tr/ukayliler', DATE,
         'Read through search extracts: Abu\'l-Zawwad Muhammad ibn al-Musayyab killed Abu Tahir Ibrahim and his son and took Mosul (380/990), founding the Uqaylid house at Mosul '
         'under the Buyids; his brother Husam al-Dawla Muqallad (from 386/996) promised Baha al-Dawla 2 million dirhams a year for confirmation; Arab dynasty 990–1096.'),
        (TMIR, TDV + 'E. Merçil, "MİRDÂSÎLER", and A. Özaydın, "SÂLİH b. MİRDÂS" (read through search extracts)', 'https://islamansiklopedisi.org.tr/mirdasiler', DATE,
         'Read through search extracts: Salih took al-Rahba and had the khutba read for the Fatimid caliph (399/1008–09), planning a new state there; escaping in 405 (1014–15) '
         'he defeated and captured Mansur (12 August 1014) and gained the lands from Aleppo to Ana; he took Aleppo in 415 (1024) and its citadel in July 1025; Anushtakin took Aleppo '
         'in 1038 and on his death (1042) the townspeople opened the gates to Thimal; dynasty 1024–1080.'),
        (TAMM, TDV + 'A. Özaydın, "AMMÂROĞULLARI" and "İBN AMMÂR, Fahrülmülk" (read through search extracts)', 'https://islamansiklopedisi.org.tr/ammarogullari--trablussam', DATE,
         'Read through search extracts: a family that ruled Tripoli and its region 1070–1109; Fakhr al-Mulk succeeded his brother Jalal al-Mulk in Sha\'ban 492 (June–July 1099), '
         'resisted the Crusaders, who besieged Tripoli continuously from 1104, and learnt in Damascus that the city had passed to the Fatimids.'),
        (TMUN, TDV + 'A. Özaydın, "MÜNKIZ (Benî Münkız)", and G. Öğün Bezer, "ŞEYZER" (read through search extracts)', 'https://islamansiklopedisi.org.tr/munkiz-beni-munkiz', DATE,
         'Read through search extracts: Salih ibn Mirdas granted Shaizar to Muqallad ibn Nasr ibn Munqidh as an iqta\' (1024–25); his son Sadid al-Mulk Ali, the real founder, took '
         'Shaizar from the bishop of al-Bara, a Byzantine subject, and founded a local emirate (Rajab 474 / December 1081); Nasr\'s homage to Malik-Shah brought Shaizar under '
         'Seljuk rule (1086); Sultan ibn Ali accepted Zangi\'s protection (522/1128); Arab dynasty 1081–1157.'),
        (TZEN, TDV + 'G. Öğün Bezer, "ZENGÎLER" (read through a search extract)', 'https://islamansiklopedisi.org.tr/zengiler', DATE,
         'Read through a search extract: on Zangi\'s death his son Nur al-Din Mahmud took Aleppo and the eldest son Sayf al-Din Ghazi I Mosul, the Khabur river being accepted as '
         'the border between them.'),
        (TTUG, TDV + 'G. Öğün Bezer, "TUĞTEGİNLİLER" (read through search extracts)', 'https://islamansiklopedisi.org.tr/boriler', DATE,
         'Read through search extracts: a Turkish dynasty ruling from Damascus 1104–1154 (also Börîler, the Damascus atabegate), founded by Toghtekin; after Tutush II\'s death '
         'Toghtekin set up a polity in his own name (498/1104).'),
        (TCER, TDV + 'M. A. Hureysat, "CERRÂHÎLER" (read through a search extract)', 'https://islamansiklopedisi.org.tr/cerrahiler', DATE,
         'Read through a search extract: the Fatimids paid Hassan ibn al-Jarrah 100,000 dinars to leave the Qarmatians (974); after Mufarrij\'s death disorder continued until the '
         'Fatimids mastered the region; Hassan helped the Fatimids at Aleppo (1016) and rebelled in 411 (1020–21), overrunning a large area of southern Syria with the Kilab and Kalb.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API; al-Rahba a hand point)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.hillah', 'Hilla', '希拉', 'Hillah, Babil', '巴比伦省希拉', 'IRQ', '32.4775', '44.4314', 'Q243846', 'Al-Hilla, founded by the Mazyadids (1012) and their capital', '马兹亚德家所建（1012年）之希拉，其都城'),
        ('place.shaizar', 'Shaizar', '谢扎尔', 'Shaizar, Hama', '哈马省谢扎尔', 'SYR', '35.2678', '36.5667', 'Q1030058', 'Fortress on the Orontes, seat of the Banu Munqidh (1081–1157)', '奥龙特斯河畔要塞，蒙齐德家之驻地（1081—1157年）'),
        ('place.amid', 'Amid', '阿米德', 'Diyarbakır', '迪亚巴克尔', 'TUR', '37.91', '40.24', 'Q83387', 'Amid, seat of the Inalids (c. 1096–1183) and a Marwanid city', '阿米德，伊纳勒家之驻地（约1096—1183年），亦为马尔万家之城'),
        ('place.sinjar', 'Sinjar', '辛贾尔', 'Sinjar, Nineveh', '尼尼微省辛贾尔', 'IRQ', '36.3225', '41.8642', 'Q955690', 'Seat of the Zengid emirs of Sinjar (1171–1220)', '辛贾尔赞吉家埃米尔之驻地（1171—1220年）'),
        ('place.jazirat_ibn_umar', 'Jazirat ibn Umar', '伊本·欧麦尔岛', 'Cizre, Şırnak', '舍尔纳克省吉兹雷', 'TUR', '37.332', '42.187', 'Q821363', 'Seat of the Zengid emirs of al-Jazira (1180–1251)', '杰济拉赞吉家埃米尔之驻地（1180—1251年）'),
        ('place.rahba', 'al-Rahba', '拉赫巴', 'near al-Mayadin, Deir ez-Zor', '代尔祖尔省马亚丁附近', 'SYR', '34.995', '40.428', 'Q1309261', 'Euphrates fortress, first seat of Salih ibn Mirdas (hand point at the Rahba castle; the enwiki API has no coordinates)', '幼发拉底河要塞，萨利赫·本·米尔达斯最初之驻地（据拉赫巴城堡手标；英文维基API无坐标）'),
        ('place.raqqa', 'Raqqa', '拉卡', 'Raqqa', '拉卡', 'SYR', '35.95', '39.01', 'Q283368', 'Euphrates city held by the Numayrids and Mirdasids', '努迈尔家与米尔达斯家所据之幼发拉底河城市')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.mosul', '36.3417', '43.1292', 'Q83317'), ('place.mayyafariqin', '38.1422', '41.0014', 'Q945404'), ('place.tripoli', '34.4367', '35.8344', 'Q168954')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S198)')

# ------------------------------------------------------------------ 1. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
ZMO = ZSY = ZSI = ZJA = SSY = SDA = MAZ = NUM = MUN = AMM = BEG = LUL = INA = LUA = JAR = None

# --- The Zengid partition of 1146 (S184 C173; R4 a: no head of the house, so the S170 partition reading ends P00518)
ZM_EN = ('S184 C173 (R4 a). The Zengid emirate of Mosul and al-Jazira, the share of Zangi\'s eldest son. Starts in 1146, when Zangi was murdered at Qal\'at Ja\'bar and his sons divided '
         'his realm with no head of the house, Sayf al-Din Ghazi I taking Mosul and the Jaziran lands and Nur al-Din Aleppo, the Khabur river as the border (TDV; Britannica); the '
         'Seljuk prince Alp Arslan, Zangi\'s nominal ward, was set aside. Qutb al-Din Mawdud took Mosul first on Ghazi\'s death (1149) and held it against Nur al-Din. The first span ends '
         'in 1170, when Nur al-Din, after Mawdud\'s death, took Sinjar, besieged Mosul (surrendered January 1171), installed his officer Gümüshtekin as governor and left Sayf al-Din '
         'Ghazi II only the title of emir (V1, V2: the head of the house took the emirate into his own realm). ' + T_A[0] + '1146 (coins of Mosul; Ibn al-Athir, al-Bahir).')
ZM_ZH = ('S184 C173（R4 a）。赞吉长子所得之摩苏尔与杰济拉赞吉家埃米尔国。以1146年为始：时赞吉于贾巴尔堡遇害，诸子无家长而分其国，赛义夫丁·加齐一世得摩苏尔与杰济拉诸地，努尔丁得阿勒颇，以哈布尔河为界（土耳其宗教基金会伊斯兰百科全书；大英百科全书）；'
         '赞吉名义上所辅之塞尔柱王子阿尔普·阿尔斯兰被弃。加齐卒（1149年）后库特卜丁·毛杜德先入摩苏尔，拒努尔丁。第一存续区间止于1170年：时毛杜德卒后努尔丁取辛贾尔、围摩苏尔（1171年1月降），以其部将居米什特金为总督，仅予赛义夫丁·加齐二世埃米尔之名'
         '（V1、V2：家长将该埃米尔国纳入己国）。' + T_A[1] + '1146年（摩苏尔钱币；伊本·艾西尔《卓越之史》）。')
ZM2_EN = ('After a gap (1170–1174: Nur al-Din\'s governor ruled Mosul), Sayf al-Din Ghazi II rejected Gümüshtekin\'s tutelage on Nur al-Din\'s death (1174) and restored his independence; '
          'he and Izz al-Din Mas\'ud fought Saladin (the Horns of Hama, 1175; Tell al-Sultan, 1176) and held Mosul through Saladin\'s sieges (1182, 1185). By the treaty of March 1186 '
          'Mosul kept its own rulers and owed Saladin troops, a vassal that still made its own wars (Arslan Shah I against Sinjar, 1204); Arslan Shah I put Ayyubid suzerainty on his '
          'coins (1209). From 1211 Badr al-Din Lu\'lu\', atabeg of the child emirs, governed. Ends in 1234, when Lu\'lu\' took the title for good after the death of Nasir al-Din '
          'Mahmud; the Lu\'lu\'id state is P' + '{LUL}' + ' (the title rule, v1.10). Britannica dates Mahmud\'s reign 1219–1222 and Lu\'lu\'\'s rule as atabeg from 1222.')
ZM2_ZH = ('经中断（1170—1174年：努尔丁之总督治摩苏尔）后，努尔丁卒（1174年）时赛义夫丁·加齐二世拒居米什特金之监护，恢复自主；其与伊兹丁·马苏德与萨拉丁交战（哈马角之战，1175年；苏尔坦丘，1176年），历萨拉丁之围（1182、1185年）而保摩苏尔。'
          '1186年3月之约使摩苏尔保有自身之统治者而须为萨拉丁出兵，为仍自主征战之附庸（阿尔斯兰沙一世攻辛贾尔，1204年）；阿尔斯兰沙一世于钱币上奉阿尤布宗主（1209年）。1211年起幼主之阿塔伯克拜德尔丁·卢卢执政。'
          '1234年纳赛尔丁·马哈茂德死后卢卢正式称主而终；卢卢家国家为P' + '{LUL}' + '（称号规则，v1.10）。大英百科全书作马哈茂德在位1219—1222年，卢卢1222年起为阿塔伯克。')
ZMO = add('zmo', {'evidence_tier': 'A', 'present_day_codes': 'IRQ;TUR;SYR', 'name_en': 'Zengid dynasty', 'name_zh': '赞吉王朝', 'qualifier_en': 'Mosul', 'qualifier_zh': '摩苏尔',
                  'enwiki': 'Sayf al-Din Ghazi I', 'wikidata': 'Q983411', 'founder_en': 'Sayf al-Din Ghazi I', 'founder_zh': '赛义夫丁·加齐一世'},
          [SP(1146, 1170, 'enwiki;' + BZAN + ';' + TZEN, ZM_EN, ZM_ZH, sp='exact', ep='exact')],
          [P(1146, 1170, 'Sayf al-Din Ghazi I and Qutb al-Din Mawdud', '赛义夫丁·加齐一世与库特卜丁·毛杜德',
             'The whole first span: from the partition (1146): Ghazi I, Mawdud\'s hold on Mosul against Nur al-Din (1149), the siege of Baghdad (1157), until Mawdud\'s death and Nur al-Din\'s seizure (1170).',
             '第一存续区间全部：自分国（1146年）起：加齐一世，毛杜德拒努尔丁而保摩苏尔（1149年），围巴格达（1157年），至毛杜德卒及努尔丁夺取（1170年）止。')],
          'enwiki;' + BZAN, TAG[0] + 'S184 C173 (R4 a: the Mosul line)')
ZS_EN = ('S184 C173 (R4 a). The Zengid state of Nur al-Din in Syria, with its capital at Aleppo and from 1154 at Damascus. Starts in 1146, when Nur al-Din took Aleppo in the partition of '
         'Zangi\'s realm (TDV; Britannica: "Syria falling to Nureddin"). He retook Edessa (1146), won at Inab (1149), took Damascus from the Burids (1154) and Shaizar after the earthquake '
         '(1157); his general Shirkuh seized Egypt (1169) and the Artuqids and Mosul (1171–1174) were brought under him. On his death (1174) his son al-Salih Isma\'il lost Damascus (1174) '
         'and the south to Saladin and kept Aleppo under the regent Gümüshtekin; dying childless, he left Aleppo to his cousin Izz al-Din Mas\'ud of Mosul (December 1181), who exchanged it '
         'with his brother Imad al-Din Zengi II for Sinjar (1182). Ends in 1183, when Zengi II handed Aleppo to Saladin for Sinjar, Nisibis and Raqqa. Egypt under Saladin (1169–1174) is '
         'counted with the Ayyubids. ' + T_A[0] + '1146 (coins and inscriptions of Nur al-Din; Ibn al-Qalanisi).')
ZS_ZH = ('S184 C173（R4 a）。努尔丁之叙利亚赞吉家国家，都阿勒颇，1154年起都大马士革。以1146年为始：时努尔丁于赞吉之国分割中得阿勒颇（土耳其宗教基金会伊斯兰百科全书；大英百科全书：“叙利亚归努尔丁”）。其复取埃德萨（1146年），胜于伊纳卜（1149年），'
         '自布里家取大马士革（1154年），地震后取谢扎尔（1157年）；其将希尔库赫取埃及（1169年），阿尔图格家与摩苏尔（1171—1174年）归其下。其卒（1174年）后其子萨利赫·伊斯玛仪失大马士革（1174年）及南部于萨拉丁，在摄政居米什特金下保阿勒颇；'
         '其无嗣而卒，以阿勒颇遗其堂兄摩苏尔之伊兹丁·马苏德（1181年12月），后者以之与其弟伊马德丁·赞吉二世换辛贾尔（1182年）。1183年赞吉二世以阿勒颇予萨拉丁、换辛贾尔、努赛宾与拉卡而终。萨拉丁治下之埃及（1169—1174年）归阿尤布家计。'
         + T_A[1] + '1146年（努尔丁之钱币与铭文；伊本·盖拉尼西）。')
ZSY = add('zsy', {'evidence_tier': 'A', 'present_day_codes': 'SYR;TUR;LBN', 'name_en': 'Zengid dynasty', 'name_zh': '赞吉王朝', 'qualifier_en': 'Syria', 'qualifier_zh': '叙利亚',
                  'enwiki': 'Nur al-Din Zengi', 'wikidata': 'Q312973', 'founder_en': 'Nur al-Din Zengi', 'founder_zh': '努尔丁·赞吉'},
          [SP(1146, 1183, 'enwiki;' + BZAN + ';' + TZEN, ZS_EN, ZS_ZH, sp='exact', ep='exact')],
          [P(1146, 1154, 'Nur al-Din at Aleppo', '努尔丁据阿勒颇',
             'From the partition (1146): Edessa retaken, the victory at Inab (1149), the rest of the County of Edessa (1150), until the capture of Damascus (1154).',
             '自分国（1146年）起：复取埃德萨，伊纳卜之胜（1149年），埃德萨伯国余地（1150年），至取大马士革（1154年）止。'),
           P(1154, 1174, 'Nur al-Din at Damascus', '努尔丁据大马士革',
             'From the capture of Damascus (1154): Shaizar, Harim and Banias, the Egyptian campaigns and Shirkuh\'s seizure of Egypt (1169), Mosul (1171), until Nur al-Din\'s death (1174).',
             '自取大马士革（1154年）起：谢扎尔、哈里姆与巴尼亚斯，埃及之役与希尔库赫取埃及（1169年），摩苏尔（1171年），至努尔丁卒（1174年）止。'),
           P(1174, 1183, 'Al-Salih Isma\'il and the loss of Aleppo', '萨利赫·伊斯玛仪与失阿勒颇',
             'From Nur al-Din\'s death (1174): Damascus lost to Saladin, Gümüshtekin\'s regency, Izz al-Din and Zengi II at Aleppo, until the surrender to Saladin (1183).',
             '自努尔丁卒（1174年）起：大马士革失于萨拉丁，居米什特金摄政，伊兹丁与赞吉二世据阿勒颇，至降于萨拉丁（1183年）止。')],
          'enwiki;' + BZAN, TAG[0] + 'S184 C173 (R4 a: the Syrian line)')
if A5:
    ZI_EN = ('S198 D5 a (R4 a). The Zengid emirate of Sinjar, held by the line of Qutb al-Din Mawdud\'s eldest son. Nur al-Din gave Sinjar to Imad al-Din Zengi II in compensation for Mosul '
             '(1171), an appanage the head of the house assigned. Starts in 1174, when Nur al-Din died and Zengi II, with his own succession, revenue and army, dealt with Saladin and '
             'his brothers on his own account; in 1182 he exchanged Sinjar for Aleppo, and in June 1183 he gave Aleppo to Saladin for Sinjar, Nisibis, the Khabur, Raqqa and Saruj, '
             'held as Saladin\'s vassal (an interruption of about a year at Sinjar). He and Izz al-Din tried to shake off Ayyubid tutelage after Saladin\'s death (1193); his son Qutb '
             'al-Din Muhammad fought Arslan Shah I of Mosul with al-Adil\'s help (1204). Ends in 1220, when al-Ashraf Musa took Sinjar from Qutb al-Din\'s sons. Nominal start: 1171 '
             '(the grant of Sinjar). ' + T_A[0] + '1171 (Ibn al-Athir; coins of Sinjar).')
    ZI_ZH = ('S198 D5 a（R4 a）。库特卜丁·毛杜德长子一系所据之辛贾尔赞吉家埃米尔国。努尔丁以辛贾尔予伊马德丁·赞吉二世以抵摩苏尔（1171年），为家长所授之封地。以1174年为始：时努尔丁卒，赞吉二世自有继承、税收与军队，自主与萨拉丁及其诸兄弟交涉；'
             '1182年其以辛贾尔换阿勒颇，1183年6月以阿勒颇予萨拉丁、换辛贾尔、努赛宾、哈布尔、拉卡与萨鲁吉，为萨拉丁之附庸（辛贾尔约一年之中断）。萨拉丁卒（1193年）后其与伊兹丁欲摆脱阿尤布监护；其子库特卜丁·穆罕默德得阿迪勒之助攻摩苏尔之阿尔斯兰沙一世（1204年）。'
             '1220年阿什拉夫·穆萨自库特卜丁诸子手中取辛贾尔而终。名义起始：1171年（授辛贾尔）。' + T_A[1] + '1171年（伊本·艾西尔；辛贾尔钱币）。')
    ZSI = add('zsi', {'evidence_tier': 'A', 'present_day_codes': 'IRQ;SYR', 'name_en': 'Zengid dynasty', 'name_zh': '赞吉王朝', 'qualifier_en': 'Sinjar', 'qualifier_zh': '辛贾尔',
                      'enwiki': 'Imad ad-Din Zengi II', 'wikidata': 'Q3148862', 'founder_en': 'Imad al-Din Zengi II', 'founder_zh': '伊马德丁·赞吉二世'},
              [SP(1174, 1220, W, ZI_EN, ZI_ZH, sp='exact', ep='exact')],
              [P(1174, 1183, 'Imad al-Din Zengi II', '伊马德丁·赞吉二世',
                 'From Nur al-Din\'s death (1174): Zengi II between Mosul and Saladin, the exchange for Aleppo (1182), until his return to Sinjar as Saladin\'s vassal (1183).',
                 '自努尔丁卒（1174年）起：赞吉二世周旋于摩苏尔与萨拉丁之间，换得阿勒颇（1182年），至以萨拉丁附庸身份返辛贾尔（1183年）止。'),
               P(1183, 1220, 'Ayyubid vassals', '阿尤布家之附庸',
                 'From the exchange of 1183: Sinjar, Nisibis and Raqqa under Saladin, Qutb al-Din Muhammad\'s war with Mosul (1204), al-Adil\'s siege (1209), until al-Ashraf took Sinjar (1220).',
                 '自1183年之交换起：萨拉丁下之辛贾尔、努赛宾与拉卡，库特卜丁·穆罕默德与摩苏尔之战（1204年），阿迪勒之围（1209年），至阿什拉夫取辛贾尔（1220年）止。')],
              W, TAG[0] + 'S198 D5 a (Sinjar)')
    ZJ_EN = ('S198 D5 a (R4 a). The Zengid emirate of Jazirat ibn Umar (Cizre) on the Tigris, held by the sons of Sayf al-Din Ghazi II. On Ghazi\'s death (1180) the town was granted to his '
             'son Mu\'izz al-Din Sanjar Shah as an iqta\' within the emirate of Mosul. Starts in 1183, when Sanjar Shah recognised Saladin as his suzerain and, with his own succession, '
             'coins (copper dirhams of 1203/04) and army, formed an autonomous principality (enwiki "Cizre"). Mu\'izz al-Din Mahmud (1208–1250) kept it by alliances with the caliph, the '
             'Ayyubids and Badr al-Din Lu\'lu\'. Ends in 1251, when Lu\'lu\' had Mahmud\'s son al-Mas\'ud Shahanshah drowned and annexed the town. Nominal start: 1180 (the iqta\' within '
             'Mosul). The Zengid article gives a last emir Mahmud al-Malik al-Zahir (1241–1250); the Jazira articles give Mahmud to 1250/51 and his son after him. ' + T_A[0] +
             '1183 (coins; Ibn al-Athir).')
    ZJ_ZH = ('S198 D5 a（R4 a）。底格里斯河畔伊本·欧麦尔岛（吉兹雷）之赞吉家埃米尔国，由赛义夫丁·加齐二世诸子据有。加齐卒（1180年）后该城为摩苏尔埃米尔国内之采邑授其子穆伊兹丁·桑贾尔沙。以1183年为始：时桑贾尔沙奉萨拉丁为宗主，'
             '自有继承、钱币（1203/04年之铜迪尔汗）与军队，成为自治公国（英文维基“吉兹雷”）。穆伊兹丁·马哈茂德（1208—1250年）借与哈里发、阿尤布家及拜德尔丁·卢卢之联盟保其国。1251年卢卢溺杀马哈茂德之子马苏德·沙汉沙并吞其城而终。'
             '名义起始：1180年（摩苏尔内之采邑）。赞吉王朝条目载末代埃米尔马哈茂德·马利克·扎希尔（1241—1250年）；杰济拉诸条目则作马哈茂德至1250/51年，其子继之。' + T_A[1] + '1183年（钱币；伊本·艾西尔）。')
    ZJA = add('zja', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Zengid dynasty', 'name_zh': '赞吉王朝', 'qualifier_en': 'Jazirat ibn Umar', 'qualifier_zh': '伊本·欧麦尔岛',
                      'enwiki': "Mu'izz al-Din Mahmud", 'wikidata': 'Q11937861', 'founder_en': "Mu'izz al-Din Sanjar Shah", 'founder_zh': '穆伊兹丁·桑贾尔沙'},
              [SP(1183, 1251, W, ZJ_EN, ZJ_ZH, cert='probable')],
              [P(1183, 1208, 'Mu\'izz al-Din Sanjar Shah', '穆伊兹丁·桑贾尔沙',
                 'From the homage to Saladin (1183): Sanjar Shah\'s principality and coins, until his murder by his son Ghazi (1208).',
                 '自向萨拉丁称臣（1183年）起：桑贾尔沙之公国及其钱币，至为其子加齐所弑（1208年）止。'),
               P(1208, 1251, 'Mu\'izz al-Din Mahmud', '穆伊兹丁·马哈茂德',
                 'From Mahmud\'s accession (1208): alliances with the caliph, the Ayyubids and Lu\'lu\', the mosque doors, until Lu\'lu\'\'s annexation (1251).',
                 '自马哈茂德即位（1208年）起：与哈里发、阿尤布家及卢卢之联盟，清真寺之门，至卢卢吞并（1251年）止。')],
              W, TAG[0] + 'S198 D5 a (Jazirat ibn Umar)')

# --- The Syrian Seljuks (S184 C154; R4 a; D6)
SS_EN = ('S184 C154 (R4 a). The Seljuk state of Syria founded by Tutush, brother of Malik-Shah. Malik-Shah sent Tutush to conquer Syria as an appanage (1077); he installed himself at '
         'Damascus by killing Atsiz (1078/79), but the sultan took Aleppo himself (1086) and appointed its governor, so the appanage years count with the Seljuk Empire (P00471). Starts in '
         '1092, when on Malik-Shah\'s death Tutush named himself sultan, took Aleppo, Mosul and Diyar Bakr and fought Barkiyaruq on his own account; he fell near Ray (February 1095). '
         + ('Ridwan returned to Aleppo and took over the Syrian Seljuk throne without opposition; his brother Duqaq slipped away to Damascus and founded a separate melikate that Ridwan '
            'never recognised (TDV), counted separately (S198 D6 a). ' if A6 else
            'Ridwan took over the Syrian Seljuk throne at Aleppo and his brother Duqaq ruled Damascus, counted here as a co-monarch of the one house (S198 D6 b). ')
         + 'Ridwan fought Duqaq, the Crusaders of Antioch and Edessa and paid them tribute, and sheltered the Nizaris; after him the atabeg Lu\'lu\' al-Yaya ruled for Alp Arslan al-Akhras and '
         'Sultan Shah. Ends in 1118, when Aleppo\'s notables under Ibn al-Khashshab gave the city to the Artuqid Ilghazi. Nominal start: 1079 (Tutush at Damascus). ' + T_A[0] +
         '1092 (coins of Tutush; Ibn al-Qalanisi).')
SS_ZH = ('S184 C154（R4 a）。马利克沙之弟突突什所建之叙利亚塞尔柱国家。马利克沙遣突突什征服叙利亚为封地（1077年）；其杀阿特西兹而据大马士革（1078/79年），然苏丹亲取阿勒颇（1086年）并委其总督，故封地之年归塞尔柱帝国（P00471）计。'
         '以1092年为始：时马利克沙卒，突突什自称苏丹，取阿勒颇、摩苏尔与迪亚巴克尔，自主与巴尔基雅鲁克交战；其战死于雷伊附近（1095年2月）。'
         + ('里德万返阿勒颇，无人反对而继叙利亚塞尔柱之位；其弟杜卡克潜往大马士革另建里德万始终不承认之王国（土耳其宗教基金会伊斯兰百科全书），另计（S198 D6 a）。' if A6 else
            '里德万于阿勒颇继叙利亚塞尔柱之位，其弟杜卡克治大马士革，此处计为同一家族之共治君主（S198 D6 b）。')
         + '里德万与杜卡克、安条克与埃德萨之十字军交战并向其纳贡，庇护尼扎里派；其后阿塔伯克卢卢·亚亚为哑者阿尔普·阿尔斯兰与苏尔坦沙执政。1118年阿勒颇显贵在伊本·哈沙卜率领下以城予阿尔图格家之伊尔加齐而终。'
         '名义起始：1079年（突突什据大马士革）。' + T_A[1] + '1092年（突突什之钱币；伊本·盖拉尼西）。')
SSY = add('ssy', {'evidence_tier': 'A', 'present_day_codes': 'SYR;TUR;IRQ', 'name_en': 'Syrian Seljuks', 'name_zh': '叙利亚塞尔柱王朝', 'qualifier_en': 'Aleppo' if A6 else '',
                  'qualifier_zh': '阿勒颇' if A6 else '', 'enwiki': 'Tutush I', 'wikidata': 'Q512593', 'founder_en': 'Tutush I', 'founder_zh': '突突什一世'},
          [SP(1092, 1118, 'enwiki;' + TRID, SS_EN, SS_ZH, sp='exact', ep='exact')],
          [P(1092, 1095, 'Tutush\'s sultanate', '突突什之苏丹国',
             'From Malik-Shah\'s death (1092): Tutush\'s bid for the sultanate, Mosul and Diyar Bakr, Tell al-Sultan (1094), until his death near Ray (1095).',
             '自马利克沙卒（1092年）起：突突什争苏丹之位，摩苏尔与迪亚巴克尔，苏尔坦丘（1094年），至其战死于雷伊附近（1095年）止。'),
           P(1095, 1118, 'Ridwan and his sons at Aleppo', '里德万及其诸子据阿勒颇',
             'From Ridwan\'s accession (1095): the war with ' + ('Damascus' if A6 else 'Duqaq') + ', the Crusaders and tribute to Antioch, the Nizaris, Lu\'lu\' al-Yaya\'s regency, until Ilghazi took Aleppo (1118).',
             '自里德万即位（1095年）起：与' + ('大马士革' if A6 else '杜卡克') + '之战，十字军与向安条克纳贡，尼扎里派，卢卢·亚亚摄政，至伊尔加齐取阿勒颇（1118年）止。')],
          'enwiki;' + TRID, TAG[0] + 'S184 C154 (R4 a; D6)')
if A6:
    SD_EN = ('S198 D6 a. The Seljuk melikate of Damascus. Starts in 1095, when on Tutush\'s death Duqaq, invited by the commander of Damascus, slipped away from Aleppo and took the throne '
             'at Damascus; Ridwan did not recognise him and besieged Damascus twice (1096), and the brothers fought (Qinnasrin, 1097) (TDV). Duqaq left the government to his atabeg '
             'Toghtekin, fought the Crusaders (Nahr al-Kalb, 1100) and took Homs (1103). Ends in 1104, when Duqaq died; Toghtekin raised his infant son Tutush II and then his brother '
             'Irtash and, on Tutush II\'s death, ruled in his own name, founding the Burid atabegate (P01408). ' + T_A[0] + '1095 (Ibn al-Qalanisi, a Damascene witness).')
    SD_ZH = ('S198 D6 a。大马士革塞尔柱王国。以1095年为始：时突突什卒，杜卡克应大马士革守将之邀潜离阿勒颇，于大马士革即位；里德万不承认之，两度围大马士革（1096年），兄弟交战（肯奈斯林，1097年）（土耳其宗教基金会伊斯兰百科全书）。'
             '杜卡克以国事委其阿塔伯克图格特金，与十字军交战（狗河，1100年），取霍姆斯（1103年）。1104年杜卡克卒而终；图格特金先立其幼子突突什二世，后立其弟伊尔塔什，突突什二世死后以己名治国，建布里家阿塔伯克国（P01408）。'
             + T_A[1] + '1095年（大马士革人伊本·盖拉尼西）。')
    SDA = add('sda', {'evidence_tier': 'A', 'present_day_codes': 'SYR;LBN', 'name_en': 'Syrian Seljuks', 'name_zh': '叙利亚塞尔柱王朝', 'qualifier_en': 'Damascus', 'qualifier_zh': '大马士革',
                      'enwiki': 'Shams al-Muluk Duqaq', 'wikidata': 'Q261366', 'founder_en': 'Duqaq', 'founder_zh': '杜卡克'},
              [SP(1095, 1104, 'enwiki;' + TDUK, SD_EN, SD_ZH, sp='exact', ep='exact')],
              [P(1095, 1104, 'Duqaq', '杜卡克',
                 'The whole polity: from Duqaq\'s accession at Damascus (1095): the war with Ridwan, Antioch and the Crusade, Homs (1103), until his death (1104).',
                 '整个政权：自杜卡克于大马士革即位（1095年）起：与里德万之战，安条克与十字军，霍姆斯（1103年），至其卒（1104年）止。')],
              'enwiki;' + TDUK, TAG[0] + 'S198 D6 a (Damascus)')

# --- Mazyadids (S184 C141)
MZ_EN = ('S184 C141. The Mazyadid emirate of the Banu Asad in central Iraq, with its capital at Hilla from 1012. Starts c. 961, when Ali ibn Mazyad received titles, subsidies and the '
         'lands between Kufa and Hit from the Buyid Mu\'izz al-Dawla for military service (Bosworth: older sources date the start to the early 11th century). The emirs fought the '
         'Uqaylids and the Khafaja, Dubays I backed al-Basasiri and the Fatimids, and Sadaqa I, "king of the Arabs" to the Crusaders, walled Hilla and fell fighting the sultan Muhammad '
         'Tapar (1108); Dubays II warred with the caliphs and sultans and allied with Ilghazi, Zangi and Baldwin II. Ends in 1150, when after quarrels among Dubays II\'s sons the dynasty '
         'submitted to the sultan Mas\'ud and Hilla was given to one of his generals (Britannica). Nominal end: 1163 (Muhalhil, whose reign is unknown, until the Abbasid occupation of '
         'Hilla). Precision circa, certainty disputed. ' + T_A[0] + 'the 960s (Miskawayh; Ibn al-Athir).')
MZ_ZH = ('S184 C141。伊拉克中部阿萨德部之马兹亚德家埃米尔国，1012年起都希拉。以约961年为始：时阿里·本·马兹亚德因从军而受布韦希家穆伊兹·道拉之称号、津贴及库法与希特之间诸地（博斯沃斯：旧说将其始定于11世纪初）。'
         '诸埃米尔与乌凯勒家及哈法贾部交战，杜巴伊斯一世支持巴萨西里与法蒂玛王朝，萨达卡一世（十字军称之为“阿拉伯人之王”）筑希拉城墙，战死于与苏丹穆罕默德·塔帕尔之战（1108年）；杜巴伊斯二世与哈里发及苏丹交战，与伊尔加齐、赞吉及鲍德温二世结盟。'
         '1150年杜巴伊斯二世诸子相争后该王朝降于苏丹马苏德、希拉授其一将而终（大英百科全书）。名义终止：1163年（在位年数不详之穆哈勒希勒，至阿拔斯军占希拉）。精度约数，确定性有争议。' + T_A[1] + '960年代（米斯卡韦；伊本·艾西尔）。')
MAZ = add('maz', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Mazyadid dynasty', 'name_zh': '马兹亚德王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Banu Mazyad', 'wikidata': 'Q3303168', 'founder_en': 'Ali ibn Mazyad', 'founder_zh': '阿里·本·马兹亚德'},
          [SP(961, 1150, 'enwiki;' + BMAZ, MZ_EN, MZ_ZH, cert='disputed', ep='exact')],
          [P(961, 1086, 'Ali I, Dubays I and Mansur', '阿里一世、杜巴伊斯一世与曼苏尔',
             'From Ali ibn Mazyad\'s grant (c. 961): the wars with the Uqaylids, Hilla founded (1012), Dubays I and al-Basasiri, until Mansur\'s death (1086).',
             '自阿里·本·马兹亚德受地（约961年）起：与乌凯勒家之战，建希拉（1012年），杜巴伊斯一世与巴萨西里，至曼苏尔卒（1086年）止。'),
           P(1086, 1150, 'Sadaqa I and Dubays II', '萨达卡一世与杜巴伊斯二世',
             'From Sadaqa I\'s accession (1086): Hilla walled, his fall (1108), Dubays II\'s wars with caliphs and sultans, until the submission to Mas\'ud (1150).',
             '自萨达卡一世即位（1086年）起：筑希拉城墙，其败亡（1108年），杜巴伊斯二世与哈里发及苏丹之战，至降于马苏德（1150年）止。')],
          'enwiki;' + BMAZ, TAG[0] + 'S184 C141')

# --- Numayrids (S184 C146)
NM_EN = ('S184 C146. The Numayrid emirate of the Banu Numayr in Diyar Mudar, ruling Harran, Saruj and Raqqa from their tribal encampments through ghilman. Starts in 990, when '
         'Waththab ibn Sabiq, the Hamdanid governor of Harran, rebelled and declared an independent emirate; he took Saruj (990), Raqqa (1007) and Edessa. Edessa passed to Byzantium '
         '(1032), to whom Shabib paid tribute; the emirs recognised the Fatimids from 1038 and the Seljuks under Mani\', who built a palace-citadel at Harran and held al-Rahba (1059). On '
         'Shabib\'s death (1039/40) the lands were shared among his brothers and a son, Hasan holding Saruj to 1081 (kin holdings under the senior line, not counted). Ends in 1081, when '
         'the Uqaylid Muslim ibn Quraysh, backed by the Seljuks, took Harran and Saruj; Numayrid emirs kept isolated fortresses to about 1120. ' + T_A[0] + '990 (Ibn al-Athir; Ibn al-Adim).')
NM_ZH = ('S184 C146。迪亚尔·穆达尔之努迈尔部努迈尔家埃米尔国，自部落营地经古拉姆治哈兰、萨鲁吉与拉卡。以990年为始：时哈姆丹家之哈兰总督瓦萨卜·本·萨比克叛立，建独立埃米尔国；其取萨鲁吉（990年）、拉卡（1007年）与埃德萨。'
         '埃德萨归拜占庭（1032年），沙比卜向其纳贡；诸埃米尔1038年起奉法蒂玛王朝，马尼时奉塞尔柱，马尼于哈兰筑宫堡、据拉赫巴（1059年）。沙比卜卒（1039/40年）后其地分于诸弟与一子，哈桑据萨鲁吉至1081年（长支下之宗亲领地，不另计）。'
         '1081年乌凯勒家之穆斯林·本·古莱什得塞尔柱之助取哈兰与萨鲁吉而终；努迈尔家埃米尔据孤立诸堡至约1120年。' + T_A[1] + '990年（伊本·艾西尔；伊本·阿迪姆）。')
NUM = add('num', {'evidence_tier': 'A', 'present_day_codes': 'TUR;SYR', 'name_en': 'Numayrid dynasty', 'name_zh': '努迈尔王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Numayrid dynasty', 'wikidata': 'Q27628132', 'founder_en': 'Waththab ibn Sabiq', 'founder_zh': '瓦萨卜·本·萨比克'},
          [SP(990, 1081, W, NM_EN, NM_ZH, sp='exact', ep='exact')],
          [P(990, 1040, 'Waththab and Shabib', '瓦萨卜与沙比卜',
             'From Waththab\'s revolt (990): Saruj, Raqqa and Edessa, Edessa lost to Byzantium (1032), the Fatimid allegiance, until Shabib\'s death (1039/40).',
             '自瓦萨卜叛立（990年）起：萨鲁吉、拉卡与埃德萨，埃德萨失于拜占庭（1032年），奉法蒂玛王朝，至沙比卜卒（1039/40年）止。'),
           P(1040, 1081, 'The shared emirate and Mani\'', '分领之埃米尔国与马尼',
             'From Shabib\'s death (1040): the brothers\' shares, the struggle for Raqqa with the Mirdasids, Mani\'\'s zenith (1058–1060), until the loss of Harran (1081).',
             '自沙比卜卒（1040年）起：诸弟分领，与米尔达斯家争拉卡，马尼之鼎盛（1058—1060年），至失哈兰（1081年）止。')],
          W, TAG[0] + 'S184 C146')

# --- Banu Munqidh (S184 C155)
MU_EN = ('S184 C155. The Munqidhite emirate of Shaizar on the Orontes, held by an Arab family of the Kinana. Salih ibn Mirdas granted the lands of Shaizar to Muqallad ibn Nasr as an '
         'iqta\' (1024/25), but Shaizar itself was Byzantine and the family lived at Kafartab; Ali ibn Muqallad carved out a lordship over the middle Orontes from 1059. Starts in 1081, when '
         'Ali took Shaizar from the bishop of al-Bara, a Byzantine subject (TDV: Rajab 474 / December 1081), and made it the seat of an emirate reaching Latakia and Apamea. Nasr accepted '
         'Malik-Shah\'s overlordship (1086); Sultan fought Tancred (1111) while paying tribute to Antioch, repelled the Nizaris (1114) and the Byzantine–Crusader siege (1138), and put '
         'the family under Zangi\'s protection (1127/28). Ends in 1157, when the earthquake destroyed the citadel and killed the family assembled there; Nur al-Din took Shaizar. '
         'Nominal start: 1025 (the iqta\'). ' + T_A[0] + '1081 (Usama ibn Munqidh; Ibn al-Qalanisi).')
MU_ZH = ('S184 C155。基纳纳部阿拉伯家族所据之奥龙特斯河畔谢扎尔蒙齐德家埃米尔国。萨利赫·本·米尔达斯以谢扎尔诸地为采邑授穆卡拉德·本·纳斯尔（1024/25年），然谢扎尔城属拜占庭，其家居凯法尔塔卜；阿里·本·穆卡拉德自1059年起于奥龙特斯河中游自建领地。'
         '以1081年为始：时阿里自拜占庭治下之巴拉主教手中取谢扎尔（土耳其宗教基金会伊斯兰百科全书：474年7月／1081年12月），以之为远及拉塔基亚与阿帕米亚之埃米尔国之驻地。纳斯尔奉马利克沙为宗主（1086年）；苏尔坦一面向安条克纳贡，一面与坦克雷德交战（1111年），'
         '击退尼扎里派（1114年）及拜占庭—十字军之围（1138年），并使其家受赞吉保护（1127/28年）。1157年地震毁其内城、聚于其中之家族尽亡而终；努尔丁取谢扎尔。名义起始：1025年（采邑）。' + T_A[1] + '1081年（乌萨马·本·蒙齐德；伊本·盖拉尼西）。')
MUN = add('mun', {'evidence_tier': 'A', 'present_day_codes': 'SYR', 'name_en': 'Banu Munqidh', 'name_zh': '蒙齐德家族', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Banu Munqidh', 'wikidata': 'Q3867218', 'founder_en': 'Ali ibn Muqallad ibn Munqidh', 'founder_zh': '阿里·本·穆卡拉德·本·蒙齐德'},
          [SP(1081, 1157, 'enwiki;' + TMUN, MU_EN, MU_ZH, sp='exact', ep='exact')],
          [P(1081, 1127, 'Ali, Nasr and Sultan', '阿里、纳斯尔与苏尔坦',
             'From the capture of Shaizar (1081): Seljuk overlordship (1086), the loss of Apamea, tribute to Antioch and the siege of 1111, until Zangi\'s protection (1127).',
             '自取谢扎尔（1081年）起：塞尔柱宗主（1086年），失阿帕米亚，向安条克纳贡与1111年之围，至受赞吉保护（1127年）止。'),
           P(1127, 1157, 'Under the Zengids', '赞吉家治下',
             'From Zangi\'s protection (1127): the siege of 1138, the quarrel with Usama, Muhammad ibn Sultan, until the earthquake (1157).',
             '自受赞吉保护（1127年）起：1138年之围，与乌萨马之争，穆罕默德·本·苏尔坦，至地震（1157年）止。')],
          'enwiki;' + TMUN, TAG[0] + 'S184 C155')

# --- Banu Ammar (S184 C150)
AM_EN = ('S184 C150. The emirate of the Banu Ammar, Shi\'i qadis of Kutama Berber descent, at Tripoli (Syria). Starts c. 1070 (TDV; enwiki c. 1065), when the qadi Amin al-Dawla Abu '
         'Talib al-Hasan ibn Ammar declared himself independent of the Fatimids on the death of their governor, ruling from Akkar to Jubayl. Jalal al-Mulk (1072–1099) balanced the '
         'Fatimids and the Seljuks, took Jableh (1081) and founded the House of Knowledge with its great library; Fakhr al-Mulk bought off Raymond of Saint-Gilles (1099) and held Tripoli '
         'through the long Crusader siege (from 1103/04). Ends in 1109: while Fakhr al-Mulk sought help in Baghdad (1108) the townspeople handed Tripoli to a Fatimid governor, the '
         'Crusaders took it (July 1109), and Tancred took Jableh. Precision circa, certainty disputed for the start. ' + T_A[0] + 'the 1070s (Ibn al-Qalanisi).')
AM_ZH = ('S184 C150。库塔马柏柏尔裔什叶派法官世家阿马尔家于（叙利亚之）的黎波里之埃米尔国。以约1070年为始（土耳其宗教基金会伊斯兰百科全书；英文维基作约1065年）：时法官阿明·道拉·阿布·塔利卜·哈桑·本·阿马尔于法蒂玛总督卒后宣布独立，治阿卡尔至朱拜勒。'
         '贾拉勒·穆勒克（1072—1099年）周旋于法蒂玛王朝与塞尔柱之间，取杰卜莱（1081年），建知识之家及其大图书馆；法赫尔·穆勒克贿退圣吉勒之雷蒙（1099年），历十字军长围（1103/04年起）而守的黎波里。'
         '1109年终：时法赫尔·穆勒克赴巴格达求援（1108年），城民以的黎波里交法蒂玛总督，十字军取之（1109年7月），坦克雷德取杰卜莱。精度约数，起始确定性有争议。' + T_A[1] + '1070年代（伊本·盖拉尼西）。')
AMM = add('amm', {'evidence_tier': 'A', 'present_day_codes': 'LBN;SYR', 'name_en': 'Banu Ammar', 'name_zh': '阿马尔家族', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Banu Ammar', 'wikidata': 'Q2883591', 'founder_en': 'Amin al-Dawla Abu Talib al-Hasan ibn Ammar', 'founder_zh': '阿明·道拉·阿布·塔利卜·哈桑·本·阿马尔'},
          [SP(1070, 1109, 'enwiki;' + TAMM, AM_EN, AM_ZH, cert='disputed', ep='exact')],
          [P(1070, 1099, 'Amin al-Dawla and Jalal al-Mulk', '阿明·道拉与贾拉勒·穆勒克',
             'From the declaration of independence (c. 1070): Jalal al-Mulk between the Fatimids and the Seljuks, Jableh (1081), the House of Knowledge, until his death (1099).',
             '自宣布独立（约1070年）起：贾拉勒·穆勒克周旋于法蒂玛王朝与塞尔柱之间，杰卜莱（1081年），知识之家，至其卒（1099年）止。'),
           P(1099, 1109, 'Fakhr al-Mulk and the Crusader siege', '法赫尔·穆勒克与十字军之围',
             'From Fakhr al-Mulk\'s accession (1099): the First Crusade, the siege from Mount Pilgrim, the journey to Baghdad, until the fall of Tripoli and Jableh (1109).',
             '自法赫尔·穆勒克即位（1099年）起：第一次十字军，朝圣山之围，赴巴格达，至的黎波里与杰卜莱陷落（1109年）止。')],
          'enwiki;' + TAMM, TAG[0] + 'S184 C150')

# --- Begteginids of Erbil (S184 C172; D7)
BG_EN = ('S184 C172. The Begteginid atabegate of Erbil, named after Begtegin, father of the founder Zayn al-Din Ali Küçük. ' + (
         'Zangi granted Erbil to Ali Küçük as an iqta\' (1132); he served the Zengids as governor and deputy of Mosul, and after his death (1168) the atabeg Kaymaz imprisoned his elder son '
         'Gökböri and raised Yusuf, Erbil becoming subject to Mosul (TDV). Starts in 1190, when on Yusuf\'s death at Acre Saladin gave Gökböri his paternal Erbil with Shahrazur; he entered '
         'the city in January 1191 and after Saladin\'s death (1193) acknowledged no superior but the caliph (S198 D7 a). Nominal start: 1132 (the iqta\'). ' if A7 else
         'Starts in 1144, when Ali Küçük, holding Erbil as Zangi\'s iqta\' since 1132, became the house\'s base with Sinjar, Harran and Hakkari; Yusuf (1168–1190) ruled under the atabeg '
         'Kaymaz, and Saladin gave Erbil to Gökböri (1190), who after Saladin\'s death acknowledged no superior but the caliph (S198 D7 b). ')
         + 'Gökböri made Erbil a centre of Sunni learning, held the first public Mawlid and balanced the Ayyubids, the Zengids of Mosul and Lu\'lu\'. Ends in 1233, when he died without a '
         'male heir and willed Erbil to the caliph al-Mustansir. ' + T_A[0] + ('1190 (Ibn al-Mustawfi; Ibn Khallikan).' if A7 else '1144 (Ibn al-Athir; Ibn al-Mustawfi).'))
BG_ZH = ('S184 C172。埃尔比勒之贝格特金家阿塔伯克国，名取自创立者宰因丁·阿里·屈恰克之父贝格特金。' + (
         '赞吉以埃尔比勒为采邑授阿里·屈恰克（1132年）；其事赞吉家为总督与摩苏尔副职，其卒（1168年）后阿塔伯克卡伊马兹囚其长子格克伯里而立优素福，埃尔比勒遂属摩苏尔（土耳其宗教基金会伊斯兰百科全书）。'
         '以1190年为始：时优素福卒于阿卡，萨拉丁以其祖业埃尔比勒及沙赫拉祖尔授格克伯里；其于1191年1月入城，萨拉丁卒（1193年）后除哈里发外不奉任何宗主（S198 D7 a）。名义起始：1132年（采邑）。' if A7 else
         '以1144年为始：时自1132年起领赞吉之采邑埃尔比勒之阿里·屈恰克以之为其家根据地，并有辛贾尔、哈兰与哈卡里；优素福（1168—1190年）于阿塔伯克卡伊马兹下治国，萨拉丁以埃尔比勒授格克伯里（1190年），萨拉丁卒后其除哈里发外不奉任何宗主（S198 D7 b）。')
         + '格克伯里使埃尔比勒成为逊尼派学术中心，首行公开之圣纪庆典，周旋于阿尤布家、摩苏尔赞吉家与卢卢之间。1233年其无男嗣而卒、以埃尔比勒遗哈里发穆斯坦绥尔而终。' + T_A[1] +
         ('1190年（伊本·穆斯塔菲；伊本·赫里康）。' if A7 else '1144年（伊本·艾西尔；伊本·穆斯塔菲）。'))
BG_PH = ([P(1190, 1233, 'Muzaffar al-Din Gökböri', '穆扎法尔丁·格克伯里',
            'The whole polity: from Gökböri\'s grant (1190): Saladin\'s vassal, independence after 1193, the Mawlid and the Dar al-Hadith, until his death (1233).',
            '整个政权：自格克伯里受封（1190年）起：萨拉丁之附庸，1193年后自主，圣纪庆典与圣训学院，至其卒（1233年）止。')] if A7 else
         [P(1144, 1168, 'Zayn al-Din Ali Küçük', '宰因丁·阿里·屈恰克',
            'From Ali Küçük\'s lordship (1144): Zengid service, the deputyship of Mosul, until his death (1168).', '自阿里·屈恰克为领主（1144年）起：事赞吉家，摩苏尔副职，至其卒（1168年）止。'),
          P(1168, 1190, 'Yusuf under Kaymaz', '卡伊马兹下之优素福',
            'From Ali Küçük\'s death (1168): Kaymaz\'s regency, Erbil subject to Mosul, until Yusuf\'s death at Acre (1190).', '自阿里·屈恰克卒（1168年）起：卡伊马兹摄政，埃尔比勒属摩苏尔，至优素福卒于阿卡（1190年）止。'),
          P(1190, 1233, 'Muzaffar al-Din Gökböri', '穆扎法尔丁·格克伯里',
            'From Gökböri\'s grant (1190): Saladin\'s vassal, independence after 1193, the Mawlid, until his death (1233).', '自格克伯里受封（1190年）起：萨拉丁之附庸，1193年后自主，圣纪庆典，至其卒（1233年）止。')])
BEG = add('beg', {'evidence_tier': 'A', 'present_day_codes': 'IRQ', 'name_en': 'Begteginid dynasty', 'name_zh': '贝格特金王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Gökböri', 'wikidata': 'Q18639250', 'founder_en': 'Gökböri' if A7 else 'Zayn al-Din Ali Küçük', 'founder_zh': '格克伯里' if A7 else '宰因丁·阿里·屈恰克'},
          [SP(1190 if A7 else 1144, 1233, 'enwiki;' + TKOK + ';' + TBEG, BG_EN, BG_ZH, sp='exact' if A7 else 'circa', ep='exact')], BG_PH,
          'enwiki;' + TKOK, TAG[0] + 'S184 C172 (D7)')

# --- Lu'lu'ids (S184 C181)
LU_EN = ('S184 C181. The state of Badr al-Din Lu\'lu\' and his sons at Mosul. Lu\'lu\', a freedman of Arslan Shah I, governed Mosul as atabeg of the child Zengid emirs from 1211. Starts in '
         '1234, when after the death of the last Zengid Nasir al-Din Mahmud he minted coins in his own name (naming the caliph and his Ayyubid overlords) and the caliph styled him al-Malik '
         'al-Rahim; a new house taking the title for good (v1.10). He sided with the Ayyubids, accepted Mongol overlordship after Köse Dağ (1243), named Möngke on his coins (1254), helped '
         'Hülegü against Baghdad (1258) and took Jazirat ibn Umar (1251). On his death (1259) his realm was shared among his sons (al-Salih Isma\'il at Mosul, Ishaq at Jazira, Ali at Sinjar) '
         'under Mongol overlordship, not counted separately. Ends in 1262, when Isma\'il, who had joined the Mamluks after Ain Jalut, lost Mosul to Hülegü\'s army after a siege of about a '
         'year. ' + T_A[0] + '1234 (coins; Ibn al-Athir).')
LU_ZH = ('S184 C181。拜德尔丁·卢卢及其诸子于摩苏尔之国家。卢卢为阿尔斯兰沙一世之释奴，1211年起为赞吉家幼主之阿塔伯克治摩苏尔。以1234年为始：时末代赞吉家纳赛尔丁·马哈茂德死后，其以己名铸币（奉哈里发及其阿尤布宗主），哈里发赐号“仁慈之王”；'
         '此为新家族正式称主（v1.10）。其附阿尤布家，克塞山之战（1243年）后奉蒙古为宗主，于钱币上奉蒙哥（1254年），助旭烈兀攻巴格达（1258年），取伊本·欧麦尔岛（1251年）。其卒（1259年）后其国在蒙古宗主下分于诸子（萨利赫·伊斯玛仪据摩苏尔、伊斯哈格据杰济拉、阿里据辛贾尔），不另计。'
         '1262年艾因·贾鲁特之战后投奔马穆鲁克之伊斯玛仪经约一年之围失摩苏尔于旭烈兀之军而终。' + T_A[1] + '1234年（钱币；伊本·艾西尔）。')
LUL = add('lul', {'evidence_tier': 'A', 'present_day_codes': 'IRQ;TUR;SYR', 'name_en': "Lu'lu'id dynasty", 'name_zh': '卢卢王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': "Badr al-Din Lu'lu'", 'wikidata': 'Q4841102', 'founder_en': "Badr al-Din Lu'lu'", 'founder_zh': '拜德尔丁·卢卢'},
          [SP(1234, 1262, W, LU_EN, LU_ZH, sp='exact', ep='exact')],
          [P(1234, 1243, 'Lu\'lu\' under the Ayyubids', '阿尤布家宗主下之卢卢',
             'From Lu\'lu\'\'s rule in his own name (1234): the Ayyubid alliance, the Khwarazmian defeat (1237), until the submission to the Mongols (1243).',
             '自卢卢以己名统治（1234年）起：与阿尤布家结盟，败于花剌子模人（1237年），至降于蒙古（1243年）止。'),
           P(1243, 1262, 'Mongol vassals', '蒙古之附庸',
             'From the submission after Köse Dağ (1243): Jazira annexed (1251), Baghdad (1258), the sons\' shares, until the Mongol sack of Mosul (1262).',
             '自克塞山之战后称臣（1243年）起：并杰济拉（1251年），巴格达（1258年），诸子分领，至蒙古洗劫摩苏尔（1262年）止。')],
          W, TAG[0] + 'S184 C181')

# --- Inalids of Amid (S184 C159)
IN_EN = ('S184 C159. The Turkmen beylik of the Inalids at Amid (Diyarbakır). Sadr, a Turkmen lord, held Amid after Tutush\'s campaign (1093–1095). Starts c. 1096, when after Sadr\'s death '
         'Inal declared independence (enwiki; TDV dates Inal\'s accession 1098). Ibrahim accepted in turn the suzerainty of the Syrian Seljuks, the sultan, Kilij Arslan I (1105) and the '
         'Shah-Armens (1109); Ilaldı recovered territory, fought the Nizaris (1124) and held Amid against Zangi (1133–1134). After his death (1142) the Artuqids took most of the land and '
         'the viziers of the Nisan family ruled in fact (Mu\'ayyad al-Din to 1156, then Abu\'l-Qasim Ali) under Artuqid suzerainty. Ends in 1183, when Saladin took Amid (9 May) and gave it '
         'to the Artuqid Nur al-Din Muhammad. Nominal start: 1095 (Sadr at Amid). Precision circa, certainty disputed for the start. ' + T_A[0] + 'the 1090s (Ibn al-Azraq al-Fariqi).')
IN_ZH = ('S184 C159。阿米德（迪亚巴克尔）之伊纳勒家土库曼贝伊国。土库曼领主萨德尔于突突什出征（1093—1095年）后据阿米德。以约1096年为始：时萨德尔卒，伊纳勒宣布独立（英文维基；土耳其宗教基金会伊斯兰百科全书作伊纳勒1098年继位）。'
         '易卜拉欣先后奉叙利亚塞尔柱、苏丹、基利杰·阿尔斯兰一世（1105年）及沙阿尔曼家（1109年）为宗主；伊拉尔德收复失地，与尼扎里派交战（1124年），拒赞吉而保阿米德（1133—1134年）。其卒（1142年）后阿尔图格家取其大部，尼桑家之维齐尔实掌国政（穆阿亚德丁至1156年，后为阿布勒·卡西姆·阿里），'
         '奉阿尔图格家为宗主。1183年萨拉丁取阿米德（5月9日）、授阿尔图格家之努尔丁·穆罕默德而终。名义起始：1095年（萨德尔据阿米德）。精度约数，起始确定性有争议。' + T_A[1] + '1090年代（伊本·阿兹拉克·法里基）。')
INA = add('ina', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Inalid dynasty', 'name_zh': '伊纳勒王朝', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Inalids', 'wikidata': 'Q2060041', 'founder_en': 'Inal', 'founder_zh': '伊纳勒'},
          [SP(1096, 1183, 'enwiki;' + TINA, IN_EN, IN_ZH, cert='disputed', ep='exact')],
          [P(1096, 1142, 'Inal, Ibrahim and Ilaldı', '伊纳勒、易卜拉欣与伊拉尔德',
             'From Inal\'s independence (c. 1096): changing suzerains, Ilaldı\'s recovery, the defence against Zangi (1133–1134), until Ilaldı\'s death (1142).',
             '自伊纳勒独立（约1096年）起：宗主屡易，伊拉尔德之收复，拒赞吉（1133—1134年），至伊拉尔德卒（1142年）止。'),
           P(1142, 1183, 'Mahmud and the Nisanid viziers', '马哈茂德与尼桑家维齐尔',
             'From Ilaldı\'s death (1142): Artuqid suzerainty, the viziers Mu\'ayyad al-Din and Abu\'l-Qasim Ali, until Saladin took Amid (1183).',
             '自伊拉尔德卒（1142年）起：奉阿尔图格家，维齐尔穆阿亚德丁与阿布勒·卡西姆·阿里，至萨拉丁取阿米德（1183年）止。')],
          'enwiki;' + TINA, TAG[0] + 'S184 C159')

# --- Lu'lu' regime of Aleppo (D3 b)
if not A3:
    LA_EN = ('S198 D3 b. The emirate of Aleppo under the ghulam Lu\'lu\' al-Kabir and his son Mansur. Starts in 1004, when Lu\'lu\', guardian of Sa\'id al-Dawla\'s sons since 1002, exiled '
             'them to Egypt and ruled in his own name, recognising the Fatimids and paying tribute to Byzantium; Mansur (from 1008/09) beat off a Hamdanid restoration and the Kilab but '
             'fell under Fatimid influence. Ends in 1016, when a revolt in Aleppo deposed Mansur and the citadel\'s commander handed the city to the Fatimids. ' + T_A[0] + '1004 (Ibn al-Adim).')
    LA_ZH = ('S198 D3 b。古拉姆大卢卢及其子曼苏尔治下之阿勒颇埃米尔国。以1004年为始：时自1002年起为赛义德·道拉诸子监护人之卢卢将诸子流放埃及，以己名统治，奉法蒂玛王朝而向拜占庭纳贡；曼苏尔（1008/09年起）击退哈姆丹家复辟与基拉卜部，然渐受法蒂玛王朝左右。'
             '1016年阿勒颇起事废曼苏尔、内城守将以城交法蒂玛王朝而终。' + T_A[1] + '1004年（伊本·阿迪姆）。')
    LUA = add('lua', {'evidence_tier': 'A', 'present_day_codes': 'SYR;TUR', 'name_en': 'Emirate of Aleppo', 'name_zh': '阿勒颇埃米尔国', 'qualifier_en': "Lu'lu'", 'qualifier_zh': '卢卢',
                      'enwiki': "Lu'lu' al-Kabir", 'wikidata': 'Q15136078', 'founder_en': "Lu'lu' al-Kabir", 'founder_zh': '大卢卢'},
              [SP(1004, 1016, W, LA_EN, LA_ZH, sp='circa', ep='exact')],
              [P(1004, 1016, 'Lu\'lu\' and Mansur', '卢卢与曼苏尔',
                 'The whole polity: from Lu\'lu\'\'s rule in his own name (1004): the balance of Byzantium and the Fatimids, Mansur\'s struggles, until his deposition (1016).',
                 '整个政权：自卢卢以己名统治（1004年）起：周旋于拜占庭与法蒂玛王朝之间，曼苏尔之争斗，至其被废（1016年）止。')],
              W, TAG[0] + 'S198 D3 b')

# --- Jarrahids (S184 C143; D8 b)
if not A8:
    JR_EN = ('S198 D8 b. The Jarrahid emirate of the Tayy in Palestine. The Jarrahids held Ramla as Fatimid governors (977–981) and Palestine intermittently. Starts in 1011, when '
             'Mufarrij ibn Daghfal and his son Hassan seized Ramla, killed the caliph\'s governor of Damascus and proclaimed the Sharif of Mecca al-Hasan ibn Ja\'far caliph; al-Hakim bought '
             'them off, and the first span ends in 1013, when a Fatimid army drove them out and Mufarrij was poisoned. ' + T_A[0] + '1011 (Yahya of Antioch; al-Maqrizi).')
    JR_ZH = ('S198 D8 b。巴勒斯坦塔伊部之贾拉赫家埃米尔国。贾拉赫家曾为法蒂玛之拉姆拉总督（977—981年），并间断据有巴勒斯坦。以1011年为始：时穆法里杰·本·达格法勒及其子哈桑据拉姆拉，杀哈里发之大马士革总督，立麦加谢里夫哈桑·本·贾法尔为哈里发；'
             '哈基姆以金收买之，第一存续区间止于1013年：时法蒂玛军逐之，穆法里杰被毒死。' + T_A[1] + '1011年（安条克之叶海亚；马克里齐）。')
    JAR = add('jar', {'evidence_tier': 'A', 'present_day_codes': 'ISR;PSE;JOR', 'name_en': 'Jarrahid dynasty', 'name_zh': '贾拉赫王朝', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Jarrahids', 'wikidata': 'Q24911995', 'founder_en': 'Mufarrij ibn Daghfal', 'founder_zh': '穆法里杰·本·达格法勒'},
              [SP(1011, 1013, W, JR_EN, JR_ZH, cert='disputed', sp='exact', ep='exact'),
               SP(1024, 1029, W, 'After a gap (1013–1024: the Fatimids restored their rule; Hassan held his iqta\' as a pardoned vassal), Hassan rose against the governor Anushtakin, '
                  'took Ramla and ruled Palestine in the alliance with the Kalb and the Mirdasids. Ends in 1029, when Anushtakin defeated the Tayy and the Mirdasids at al-Uqhuwana.',
                  '经中断（1013—1024年：法蒂玛王朝复其统治；哈桑以受赦附庸身份领其采邑）后，哈桑起兵反总督阿努什特金，取拉姆拉，与凯勒卜部及米尔达斯家结盟治巴勒斯坦。1029年阿努什特金于乌胡瓦纳败塔伊部与米尔达斯家而终。',
                  cert='disputed', sp='exact', ep='exact', tag=False)],
              [P(1011, 1013, 'Mufarrij\'s revolt', '穆法里杰之叛',
                 'The whole first span: from the seizure of Ramla (1011): the counter-caliph al-Hasan ibn Ja\'far, until the Fatimid expedition (1013).',
                 '第一存续区间全部：自据拉姆拉（1011年）起：对立哈里发哈桑·本·贾法尔，至法蒂玛之征（1013年）止。'),
               P(1024, 1029, 'Hassan\'s revolt', '哈桑之叛',
                 'The whole second span: from the rising against Anushtakin (1024): the tribal alliance, until the defeat at al-Uqhuwana (1029).',
                 '第二存续区间全部：自起兵反阿努什特金（1024年）起：部落联盟，至败于乌胡瓦纳（1029年）止。')],
              W, TAG[0] + 'S198 D8 b')

# ------------------------------------------------------------------ 1b. names
NAMES = [(MAR, 'alternative', 'Dustakids', '杜斯塔克家', '', '', 'After Badh ibn Dustak, the founder', '依创立者巴德·本·杜斯塔克'),
         (MIR, 'alternative', 'Banu Mirdas', '米尔达斯家族', '', '', 'The family of the Banu Kilab', '基拉卜部之家族'),
         (UQA, 'alternative', 'Uqaylid emirate of Mosul', '摩苏尔乌凯勒埃米尔国', '', '', 'After the main seat', '依其主要驻地'),
         (BUR, 'alternative', 'Atabegate of Damascus', '大马士革阿塔伯克国', '', '', 'After the seat and the office of Toghtekin', '依图格特金之驻地与职衔'),
         (ZMO, 'alternative', 'Atabegate of Mosul', '摩苏尔阿塔伯克国', '', '', 'After the seat and the office', '依其驻地与职衔'),
         (MAZ, 'historiographic', 'Banu Mazyad', '马兹亚德家族', '', '', 'The family of the Banu Asad', '阿萨德部之家族'),
         (NUM, 'historiographic', 'Banu Numayr', '努迈尔家族', '', '', 'After the tribe', '依其部落'),
         (BEG, 'alternative', 'Atabegate of Erbil', '埃尔比勒阿塔伯克国', '', '', 'After the seat', '依其驻地'),
         (INA, 'alternative', 'Beylik of Amid', '阿米德贝伊国', '', '', 'After the seat', '依其驻地'),
         (SSY, 'alternative', 'Seljuk Sultanate of Syria', '叙利亚塞尔柱苏丹国', '1092', '1095', 'Tutush\'s title of sultan', '突突什之苏丹称号')]
if A3:
    NAMES.append((ALE, 'historiographic', "Lu'lu'id Aleppo", '卢卢家阿勒颇', '1002', '1016', 'The years of Lu\'lu\' and Mansur (S198 D3 a)', '卢卢与曼苏尔之年（S198 D3 a）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Hamdanid emirate of Mosul (P00362; D1)
MO_EN = ('The Hamdanid emirate of Mosul and the Jazira, of the Taghlibi Arab house of Hamdan ibn Hamdun. ' + (
         'Abdallah ibn Hamdan was the caliph\'s governor of Mosul (905–913, 914–916, 925–929), repeatedly dismissed; after his death (929) the caliph gave Mosul to an outside governor '
         'and then to Hasan\'s uncles. Starts in 935, when Hasan retook Mosul without the caliph al-Radi\'s leave and had his uncle Sa\'id killed (TDV); after defeating the vizier Ibn '
         'Muqla al-Radi recognised him as governor of Mosul and the whole Jazira for a fixed tribute of 70,000 dinars, own army and revenue (I1, a tributary, not a revocable governor; '
         'S198 D1 a). Nominal start: 905 (Abdallah\'s governorship). ' if A1 else
         'Starts in 929, when Hasan succeeded his father Abdallah, governor of Mosul, in the family\'s power base; he lost and regained Mosul against the caliph\'s governors and his uncles '
         'until 935, when al-Radi recognised him as governor of the Jazira for a fixed tribute (S198 D1 b). Nominal start: 905 (Abdallah\'s governorship). ')
         + 'Nasir al-Dawla was amir al-umara at Baghdad (942–943), then fought the Buyids, who took Mosul twice (958, 964) but could not hold it, and paid them tribute when he chose to. Abu '
         'Taghlib deposed his father (967), united the Jazira by 971 and was freed from tribute (975). Ends in 979: Adud al-Dawla took Mosul (June 978) and the rest of the Jazira, and Abu '
         'Taghlib, holding only Diyar Mudar, fled to Syria and was killed (August 979). His brothers, installed as Buyid governors (989–990), were overthrown by the Uqaylids (not counted). '
         'Cliopatria\'s "Hamdanid Emirates" draws both emirates in one polygon. ' + T_A[0] + '935 (Miskawayh; coins of Nasir al-Dawla).')
MO_ZH = ('塔格利卜部阿拉伯人哈姆丹·本·哈姆敦家之摩苏尔与杰济拉哈姆丹家埃米尔国。' + (
         '阿卜杜拉·本·哈姆丹为哈里发之摩苏尔总督（905—913、914—916、925—929年），屡遭罢免；其卒（929年）后哈里发以摩苏尔授外人，后授哈桑之诸叔。以935年为始：时哈桑未得哈里发拉迪之许可复取摩苏尔、杀其叔赛义德（土耳其宗教基金会伊斯兰百科全书）；'
         '败维齐尔伊本·穆格莱后，拉迪以年贡7万第纳尔之定额承认其为摩苏尔及整个杰济拉之总督，自有军队与税收（I1，纳贡者而非可罢免之总督；S198 D1 a）。名义起始：905年（阿卜杜拉任总督）。' if A1 else
         '以929年为始：时哈桑继其父摩苏尔总督阿卜杜拉之家族根据地；至935年其与哈里发之总督及诸叔数失数复摩苏尔，是年拉迪以定额贡赋承认其为杰济拉总督（S198 D1 b）。名义起始：905年（阿卜杜拉任总督）。')
         + '纳赛尔·道拉曾于巴格达为大埃米尔（942—943年），后与布韦希家交战，后者两取摩苏尔（958、964年）而不能守，其贡赋时纳时绝。阿布·塔格利卜废其父（967年），971年前统一杰济拉，获免贡赋（975年）。'
         '979年终：阿杜德·道拉取摩苏尔（978年6月）及杰济拉余地，仅据迪亚尔·穆达尔之阿布·塔格利卜逃往叙利亚被杀（979年8月）。其诸弟为布韦希家总督（989—990年），为乌凯勒家所逐（不计）。Cliopatria之“Hamdanid Emirates”以一多边形绘两埃米尔国。'
         + T_A[1] + '935年（米斯卡韦；纳赛尔·道拉之钱币）。')
d.set_polity(MOS, enwiki='Hamdanid dynasty', wikidata='Q837187', founder_en='Nasir al-Dawla', founder_zh='纳赛尔·道拉', present_day_codes='IRQ;SYR;TUR', source=W + ';' + TNAS)
SPN(MOS, 1, 'enwiki;' + TNAS + ';' + THAM, MO_EN, MO_ZH, start=935 if A1 else 929, end=979, start_precision='exact', end_precision='exact', certainty='probable')
rp(MOS, [P(935 if A1 else 929, 945, 'Nasir al-Dawla and the caliphate', '纳赛尔·道拉与哈里发国',
           ('From the seizure of Mosul (935): ' if A1 else 'From Hasan\'s succession (929): the struggle with his uncles, ') + 'the Jazira subdued, amir al-umara at Baghdad (942–943), until the Buyid takeover of Baghdad (945).',
           ('自取摩苏尔（935年）起：' if A1 else '自哈桑继承（929年）起：与诸叔之争，') + '平定杰济拉，于巴格达为大埃米尔（942—943年），至布韦希家据巴格达（945年）止。'),
         P(945, 967, 'Wars with the Buyids', '与布韦希家之战',
           'From the Buyid takeover of Baghdad (945): tribute and war, Mosul taken in 958 and 964, the rise of Abu Taghlib, until Nasir al-Dawla\'s deposition (967).',
           '自布韦希家据巴格达（945年）起：纳贡与战争，摩苏尔于958与964年失陷，阿布·塔格利卜之崛起，至纳赛尔·道拉被废（967年）止。'),
         P(967, 979, 'Abu Taghlib', '阿布·塔格利卜',
           'From Nasir al-Dawla\'s deposition (967): the Jazira united, the Byzantine raids, the alliance with Bakhtiyar, until Adud al-Dawla\'s conquest (978–979).',
           '自纳赛尔·道拉被废（967年）起：统一杰济拉，拜占庭之侵，与巴赫蒂亚尔结盟，至阿杜德·道拉之征服（978—979年）止。')], src='enwiki;' + TNAS)

# Hamdanid emirate of Aleppo (P01405; D2, D3)
AL_EN = ('The Hamdanid emirate of Aleppo in northern Syria and the western Jazira, with Mayyafariqin as a second capital. Starts in 944, when Sayf al-Dawla, with money and troops from '
         'his brother Nasir al-Dawla and the support of the Banu Kilab, entered Aleppo (29 October 944); beaten by the Ikhshidids (spring 945) he withdrew to Raqqa for a few months, and '
         'the treaty of October 945 recognised his rule of northern Syria. He fought the Byzantines in yearly raids and kept al-Mutanabbi, Abu Firas and al-Farabi at his court, but lost '
         'Cilicia and his capital was sacked (962). ' + (
         'Sa\'d al-Dawla (from 967) left Aleppo on Qarghuya\'s advice (968) and was shut out of it by his father\'s ghulams; he held Homs and the lands that stayed loyal and accepted Abu '
         'Taghlib\'s suzerainty, while Qarghuya and his deputy Bakjur held Aleppo as a Byzantine protectorate under the Treaty of Safar (969/70), the emperor naming its emirs (recorded '
         'i5_v1). Sa\'d retook Aleppo with the Banu Kilab in 977 (S198 D2 a). ' if A2 else
         'The first span ends in 968, when Sa\'d al-Dawla left Aleppo on Qarghuya\'s advice and the ghulams took the capital; under the Treaty of Safar (969/70) Aleppo became a Byzantine '
         'protectorate whose emirs the emperor named (S198 D2 b). '))
AL_ZH = ('北叙利亚与杰济拉西部之阿勒颇哈姆丹家埃米尔国，以马亚法里金为第二都城。以944年为始：时赛义夫·道拉得其兄纳赛尔·道拉之钱兵与基拉卜部之助入阿勒颇（944年10月29日）；为伊赫什德家所败（945年春），退居拉卡数月，'
         '945年10月之约承认其统治北叙利亚。其年年攻拜占庭，廷中有穆太奈比、阿布·菲拉斯与法拉比，然失奇里乞亚，都城遭劫（962年）。' + (
         '赛阿德·道拉（967年起）从卡尔古亚之议离阿勒颇（968年），遂为其父之古拉姆拒于城外；其据霍姆斯及仍效忠之地，奉阿布·塔格利卜为宗主，而卡尔古亚及其副手巴克朱尔依萨法尔条约（969/70年）以阿勒颇为拜占庭保护国，由皇帝任命其埃米尔（记为i5_v1）。'
         '赛阿德于977年得基拉卜部之助复取阿勒颇（S198 D2 a）。' if A2 else
         '第一存续区间止于968年：时赛阿德·道拉从卡尔古亚之议离阿勒颇，古拉姆据都城；依萨法尔条约（969/70年），阿勒颇成为由皇帝任命埃米尔之拜占庭保护国（S198 D2 b）。'))
AL_TAIL = ('Sa\'d al-Dawla, a Byzantine tributary, fought the Fatimid-backed Bakjur (983, 991); Sa\'id al-Dawla (991–1002) ruled through his chamberlain Lu\'lu\', and Basil II saved Aleppo '
           'from the Fatimids (995) and freed it from tribute. ' + (
           'On Sa\'id\'s death (1002) Lu\'lu\' governed as guardian of his sons, exiled them (1004) and ruled in his own name, recognising the Fatimids and paying Byzantium; his son Mansur '
           'followed (1008/09). Ends in 1016, when a revolt deposed Mansur and the citadel\'s commander handed Aleppo to the Fatimids. Lu\'lu\'\'s takeover is internal (the regent of the '
           'house took the state with its capital and institutions) and has no state article of its own, so it is a phase (v1.11; S198 D3 a). ' if A3 else
           'Ends in 1004, when Lu\'lu\', guardian of Sa\'id\'s sons since 1002, exiled them and ruled in his own name; his regime (1004–1016) is P' + (LUA[1:] if LUA else '') + ' (S198 D3 b). ')
           + T_A[0] + '944 (al-Mutanabbi\'s odes; Ibn al-Adim).')
AL_TAIL_ZH = ('赛阿德·道拉为拜占庭纳贡者，与法蒂玛王朝所支持之巴克朱尔交战（983、991年）；赛义德·道拉（991—1002年）经其侍从长卢卢统治，巴西尔二世救阿勒颇于法蒂玛之围（995年）并免其贡。' + (
              '赛义德卒（1002年）后卢卢以其诸子之监护人执政，流放诸子（1004年），以己名统治，奉法蒂玛王朝而向拜占庭纳贡；其子曼苏尔继之（1008/09年）。1016年起事废曼苏尔、内城守将以阿勒颇交法蒂玛王朝而终。'
              '卢卢之夺权属内部（本家摄政携都城与机构接掌国家），且无独立之国家条目，故为一阶段（v1.11；S198 D3 a）。' if A3 else
              '1004年终：时自1002年起为赛义德诸子监护人之卢卢流放诸子、以己名统治；其政权（1004—1016年）为P' + (LUA[1:] if LUA else '') + '（S198 D3 b）。')
              + T_A[1] + '944年（穆太奈比之颂诗；伊本·阿迪姆）。')
d.set_polity(ALE, enwiki='Sayf al-Dawla', wikidata='Q2544585', founder_en='Sayf al-Dawla', founder_zh='赛义夫·道拉', present_day_codes='SYR;TUR', source=W)
if A2:
    SPN(ALE, 1, W, AL_EN + AL_TAIL, AL_ZH + AL_TAIL_ZH, start=944, end=1016 if A3 else 1004, start_precision='exact', end_precision='exact', certainty='probable')
else:
    SPN(ALE, 1, W, AL_EN, AL_ZH, start=944, end=1016 if A3 else 1004, start_precision='exact', end_precision='exact', certainty='probable')
    d.add_gap(ALE, last_year=968, resume_year=977, source=W, reason_en='S198 D2 b: Aleppo a Byzantine protectorate under emirs the emperor named (968–977)')
    d.set_span(ALE, 1, end_precision='exact', source=W)
    SPN(ALE, 2, W, 'After a gap (968–977: Qarghuya and Bakjur held Aleppo as a Byzantine protectorate), Sa\'d al-Dawla retook Aleppo with the Banu Kilab (977). ' + AL_TAIL,
        '经中断（968—977年：卡尔古亚与巴克朱尔以阿勒颇为拜占庭保护国）后，赛阿德·道拉得基拉卜部之助复取阿勒颇（977年）。' + AL_TAIL_ZH, tag=False, start=977, end=1016 if A3 else 1004,
        start_precision='exact', end_precision='exact', certainty='probable')
AL_PH = [P(944, 967, 'Sayf al-Dawla', '赛义夫·道拉',
           'From the entry into Aleppo (944): the Ikhshidid wars, the tribal revolts, the Byzantine raids and the court of al-Mutanabbi, the sack of Aleppo (962), until his death (967).',
           '自入阿勒颇（944年）起：与伊赫什德家之战，部落叛乱，攻拜占庭与穆太奈比之宫廷，阿勒颇遭劫（962年），至其卒（967年）止。')]
if A2:
    AL_PH.append(P(967, 977, 'Sa\'d al-Dawla outside his capital', '都城外之赛阿德·道拉',
                   'From Sa\'d al-Dawla\'s accession (967): the revolt of Abu Firas, Aleppo held by Qarghuya under the Treaty of Safar, Sa\'d at Homs, until his return (977).',
                   '自赛阿德·道拉即位（967年）起：阿布·菲拉斯之叛，卡尔古亚依萨法尔条约据阿勒颇，赛阿德据霍姆斯，至其返都（977年）止。'))
else:
    AL_PH[0] = P(944, 968, 'Sayf al-Dawla', '赛义夫·道拉',
                 'The whole first span: from the entry into Aleppo (944): the Ikhshidid wars, the Byzantine raids, the sack of Aleppo (962), Sa\'d al-Dawla\'s accession (967), until the loss of the capital (968).',
                 '第一存续区间全部：自入阿勒颇（944年）起：与伊赫什德家之战，攻拜占庭，阿勒颇遭劫（962年），赛阿德·道拉即位（967年），至失都城（968年）止。')
AL_PH.append(P(977, 1002 if A3 else 1004, 'Sa\'d al-Dawla and Sa\'id al-Dawla', '赛阿德·道拉与赛义德·道拉',
               'From the recovery of Aleppo (977): Byzantine tribute, Bakjur\'s attacks, the Fatimid sieges and Basil II (995), until Sa\'id al-Dawla\'s death (1002).' if A3 else
               'From the recovery of Aleppo (977): Byzantine tribute, Bakjur\'s attacks, the Fatimid sieges and Basil II (995), Lu\'lu\'\'s guardianship (1002), until the exile of Sa\'id\'s sons (1004).',
               '自复取阿勒颇（977年）起：向拜占庭纳贡，巴克朱尔之攻，法蒂玛之围与巴西尔二世（995年），至赛义德·道拉卒（1002年）止。' if A3 else
               '自复取阿勒颇（977年）起：向拜占庭纳贡，巴克朱尔之攻，法蒂玛之围与巴西尔二世（995年），卢卢监护（1002年），至流放赛义德诸子（1004年）止。'))
if A3:
    AL_PH.append(P(1002, 1016, 'Lu\'lu\' and Mansur', '卢卢与曼苏尔',
                   'From Sa\'id al-Dawla\'s death (1002): Lu\'lu\'\'s guardianship and rule in his own name (1004), Mansur, the failed Hamdanid restoration, until Mansur\'s deposition (1016).',
                   '自赛义德·道拉卒（1002年）起：卢卢之监护及以己名统治（1004年），曼苏尔，哈姆丹家复辟未成，至曼苏尔被废（1016年）止。'))
rp(ALE, AL_PH)

# Marwanids (P00436)
MA_EN = ('The Kurdish Marwanid (Dustakid) emirate of Diyar Bakr, with its capital at Mayyafariqin and later Amid. Starts in 983, when on the Buyid Adud al-Dawla\'s death the Humaydi '
         'chief Badh ibn Dustak took Mayyafariqin, then Amid, Nisibis and the towns north of Lake Van; he fell fighting the last Hamdanids near Mosul (990). His nephews ruled after him: '
         'al-Hasan made peace with Basil II (992), Mumahhid al-Dawla received the rank of magistros (1000) and was murdered by his ghulam Sharwin (1010), who briefly held power. Nasr '
         'al-Dawla (1011–1061) balanced the Buyids, the Fatimids and Byzantium, took Edessa (1026–1031), built at Mayyafariqin and Amid and kept poets and scholars at court; he '
         'acknowledged Tughril (1054/1056). Ends in 1085, when Ibn Jahir, sent by Malik-Shah, took Mayyafariqin and Amid; Nasir al-Dawla Mansur kept only Jazirat ibn Umar under the Seljuks '
         'until his death (1096). ' + T_A[0] + '983 (Elias of Nisibis; Ibn al-Azraq al-Fariqi).')
MA_ZH = ('迪亚尔·巴克尔之库尔德马尔万（杜斯塔克）家埃米尔国，都马亚法里金，后都阿米德。以983年为始：时布韦希家阿杜德·道拉卒，胡迈迪部首领巴德·本·杜斯塔克取马亚法里金，继取阿米德、努赛宾及凡湖以北诸城；其战死于摩苏尔附近与末代哈姆丹家之战（990年）。'
         '其诸甥继之：哈桑与巴西尔二世议和（992年），穆迈希德·道拉受“马吉斯特罗斯”之衔（1000年），为其古拉姆沙尔温所弑（1010年），后者短暂掌权。纳斯尔·道拉（1011—1061年）周旋于布韦希家、法蒂玛王朝与拜占庭之间，取埃德萨（1026—1031年），'
         '营建马亚法里金与阿米德，廷中聚诗人学者；其奉图格鲁勒为宗主（1054/1056年）。1085年马利克沙所遣之伊本·贾希尔取马亚法里金与阿米德而终；纳赛尔·道拉·曼苏尔仅于塞尔柱下保伊本·欧麦尔岛至其卒（1096年）。' + T_A[1] + '983年（努赛宾之埃利亚斯；伊本·阿兹拉克·法里基）。')
d.set_polity(MAR, enwiki='Marwanid dynasty (Diyar Bakr)', wikidata='Q646434', founder_en='Badh ibn Dustak', founder_zh='巴德·本·杜斯塔克', present_day_codes='TUR;IRQ', source=W)
SPN(MAR, 1, W, MA_EN, MA_ZH, start=983, end=1085, start_precision='exact', end_precision='exact', certainty='probable')
rp(MAR, [P(983, 1011, 'Badh and the sons of Marwan', '巴德与马尔万诸子',
           'From Badh\'s seizure of Mayyafariqin (983): Badh\'s death (990), al-Hasan and Mumahhid al-Dawla, peace with Basil II, Sharwin\'s coup, until Nasr al-Dawla\'s accession (1011).',
           '自巴德取马亚法里金（983年）起：巴德之死（990年），哈桑与穆迈希德·道拉，与巴西尔二世议和，沙尔温之变，至纳斯尔·道拉即位（1011年）止。'),
         P(1011, 1085, 'Nasr al-Dawla and his sons', '纳斯尔·道拉及其诸子',
           'From Nasr al-Dawla\'s accession (1011): Edessa (1026–1031), the building and the court, Seljuk suzerainty (1054), Nizam and Mansur, until Ibn Jahir\'s conquest (1085).',
           '自纳斯尔·道拉即位（1011年）起：埃德萨（1026—1031年），营建与宫廷，塞尔柱宗主（1054年），尼扎姆与曼苏尔，至伊本·贾希尔之征服（1085年）止。')])

# Uqaylids (P00439)
UQ_EN = ('The Arab Uqaylid emirate of Mosul, of the Banu Uqayl. Starts in 990, when Muhammad ibn al-Musayyab, called in by the Hamdanid governors against Badh, killed Abu Tahir Ibrahim '
         'and took the Hamdanid lands and half of Mosul\'s dependencies (TDV: Mosul taken in 380/990); al-Muqallad drove the Buyid governor out of Mosul (996) and was invested by the '
         'caliph for a promised tribute that he did not pay. Qirwash (1001–1050) fought the Buyids, briefly recognised the Fatimids (1010) and expelled the Oghuz (1044); Quraysh accepted '
         'Seljuk supremacy and joined al-Basasiri (1058); Muslim ibn Quraysh took Aleppo (1080) and Harran (1081) and was killed fighting Sulayman ibn Qutalmish (1085). The first span ends '
         'in 1089, when Malik-Shah summoned and detained Ibrahim and his governor Ibn Jahir administered Mosul (V1, V2).')
UQ_ZH = ('乌凯勒部阿拉伯人之摩苏尔乌凯勒家埃米尔国。以990年为始：时哈姆丹家总督召穆罕默德·本·穆赛耶卜以御巴德，其杀阿布·塔希尔·易卜拉欣，取哈姆丹家诸地及摩苏尔属地之半（土耳其宗教基金会伊斯兰百科全书：380年／990年取摩苏尔）；'
         '穆卡拉德逐布韦希家总督出摩苏尔（996年），以许诺之贡赋受哈里发册封而不纳。基尔瓦什（1001—1050年）与布韦希家交战，一度奉法蒂玛王朝（1010年），逐乌古斯人（1044年）；古莱什奉塞尔柱为宗主而附巴萨西里（1058年）；'
         '穆斯林·本·古莱什取阿勒颇（1080年）与哈兰（1081年），战死于与苏莱曼·本·库塔尔米什之战（1085年）。第一存续区间止于1089年：时马利克沙召扣易卜拉欣，其总督伊本·贾希尔治摩苏尔（V1、V2）。')
d.set_polity(UQA, enwiki='Uqaylid dynasty', wikidata='Q1760404', founder_en='Muhammad ibn al-Musayyab', founder_zh='穆罕默德·本·穆赛耶卜', present_day_codes='IRQ;SYR;TUR', source=W + ';' + TUKA)
SPN(UQA, 1, 'enwiki;' + TUKA, UQ_EN + ' ' + T_A[0] + '990 (Ibn al-Athir; coins of Mosul).', UQ_ZH + T_A[1] + '990年（伊本·艾西尔；摩苏尔钱币）。', start=990, end=1096,
    start_precision='exact', end_precision='exact', certainty='probable')
d.add_gap(UQA, last_year=1089, resume_year=1092, source='enwiki;' + TUKA, reason_en='S198: Malik-Shah detained Ibrahim and his governor Ibn Jahir ran Mosul (1089–1092)')
d.set_span(UQA, 1, end_precision='circa', source='enwiki;' + TUKA)
SPN(UQA, 2, 'enwiki;' + TUKA, 'After a gap (1089–1092: Malik-Shah\'s governor Ibn Jahir administered Mosul while Ibrahim was held at court; enwiki\'s list gives Ali 1089/90–1092, its text '
    'the governor), on Malik-Shah\'s death Ali ibn Muslim and then Ibrahim, released, recovered Mosul (1092). Tutush killed Ibrahim outside Mosul (April 1093) and installed Ali and his '
    'mother Safiyya, a prince of the house. Ends in 1096, when Kerbogha took Mosul after a long siege and Ali fled to the Mazyadids. Other Uqaylid lines held Takrit, Hit, Raqqa and Qal\'at '
    'Ja\'bar into the 12th century (not counted).',
    '经中断（1089—1092年：易卜拉欣被扣于宫廷，马利克沙之总督伊本·贾希尔治摩苏尔；英文维基之列表作阿里1089/90—1092年，正文则言总督）后，马利克沙卒，阿里·本·穆斯林及获释之易卜拉欣复取摩苏尔（1092年）。'
    '突突什于摩苏尔城外杀易卜拉欣（1093年4月），立本家王子阿里及其母萨菲娅。1096年克尔博加经长围取摩苏尔、阿里逃奔马兹亚德家而终。乌凯勒家他支据提克里特、希特、拉卡与贾巴尔堡至12世纪（不计）。',
    tag=False, start=1092, end=1096, start_precision='exact', end_precision='exact', certainty='disputed')
rp(UQA, [P(990, 1050, 'Muhammad, al-Muqallad and Qirwash', '穆罕默德、穆卡拉德与基尔瓦什',
           'From the seizure of the Hamdanid lands (990): Mosul (996), Qirwash\'s wars with the Buyids, the Fatimid allegiance (1010), the Oghuz (1044), until his deposition (1050).',
           '自取哈姆丹家诸地（990年）起：摩苏尔（996年），基尔瓦什与布韦希家之战，奉法蒂玛（1010年），乌古斯人（1044年），至其被废（1050年）止。'),
         P(1050, 1089, 'Quraysh and Muslim', '古莱什与穆斯林',
           'From Baraka\'s coup (1050): Quraysh and al-Basasiri, Muslim ibn Quraysh\'s zenith, Aleppo and Harran, his death (1085), until Ibrahim\'s detention (1089).',
           '自巴拉卡之变（1050年）起：古莱什与巴萨西里，穆斯林·本·古莱什之鼎盛，阿勒颇与哈兰，其死（1085年），至易卜拉欣被扣（1089年）止。'),
         P(1092, 1096, 'Ibrahim and Ali', '易卜拉欣与阿里',
           'The whole second span: from the recovery of Mosul (1092): Tutush\'s victory (1093), Ali under Tutush, until Kerbogha\'s conquest (1096).',
           '第二存续区间全部：自复取摩苏尔（1092年）起：突突什之胜（1093年），突突什下之阿里，至克尔博加之征服（1096年）止。')], src='enwiki;' + TUKA)

# Mirdasids (P00462; D4)
MI_EN = ('The Mirdasid emirate of the Banu Kilab in northern Syria and the western Jazira. ' + (
         'Salih ibn Mirdas took al-Rahba (1008/09), naming the Fatimid caliph, and planned a state there; imprisoned by Mansur ibn Lu\'lu\', he escaped (1014). Starts in 1014, when Salih '
         'captured Mansur (12 August 1014) and gained the lands from Aleppo to Ana, half of Aleppo\'s revenues and the paramountcy of the Kilab; from al-Rahba he ruled a Euphrates emirate '
         'with its own administration and court, adding Manbij, Balis and Raqqa (S198 D4 a). He took Aleppo (1024, citadel 1025) and towns as far as Sidon. ' if A4 else
         'Starts in 1024, when Salih ibn Mirdas, paramount emir of the Kilab and lord of al-Rahba, took Aleppo from the Fatimids (citadel 1025) (S198 D4 b). ')
         + 'Salih fell at al-Uqhuwana (1029); Nasr routed Romanos III at Azaz (1030) and was killed by Anushtakin (1038). ' + (
         'Thimal kept al-Rahba when Anushtakin took Aleppo (1038), gained Raqqa through his Numayrid wife, retook Aleppo by force (1042), became a Byzantine vassal and beat off two Fatimid '
         'campaigns (1048–1050). The first span ends in 1057, when Thimal gave Aleppo to the Fatimids for coastal governorships and al-Rahba passed to al-Basasiri. ' if A4 else
         'The first span ends in 1038, when Anushtakin took Aleppo; Thimal withdrew to al-Rahba. ') + T_A[0] + ('1014 (Ibn al-Adim; Yahya of Antioch).' if A4 else '1024 (Ibn al-Adim; coins of Salih).'))
MI_ZH = ('北叙利亚与杰济拉西部之基拉卜部米尔达斯家埃米尔国。' + (
         '萨利赫·本·米尔达斯取拉赫巴（1008/09年），奉法蒂玛哈里发，图于其地立国；其为曼苏尔·本·卢卢所囚，后逃出（1014年）。以1014年为始：时萨利赫擒曼苏尔（1014年8月12日），得阿勒颇至阿纳之地、阿勒颇税收之半及基拉卜部之首领地位；'
         '其自拉赫巴治一自有行政与法庭之幼发拉底河埃米尔国，增曼比季、巴利斯与拉卡（S198 D4 a）。其取阿勒颇（1024年，内城1025年）及远至西顿诸城。' if A4 else
         '以1024年为始：时基拉卜部首领、拉赫巴之主萨利赫·本·米尔达斯自法蒂玛王朝手中取阿勒颇（内城1025年）（S198 D4 b）。')
         + '萨利赫战死于乌胡瓦纳（1029年）；纳斯尔于阿扎兹败罗曼努斯三世（1030年），为阿努什特金所杀（1038年）。' + (
         '阿努什特金取阿勒颇（1038年）时希马勒保拉赫巴，借其努迈尔家之妻得拉卡，以武力复取阿勒颇（1042年），为拜占庭附庸，击退法蒂玛两次征讨（1048—1050年）。第一存续区间止于1057年：时希马勒以阿勒颇换法蒂玛之沿海总督职，拉赫巴归巴萨西里。' if A4 else
         '第一存续区间止于1038年：时阿努什特金取阿勒颇；希马勒退往拉赫巴。') + T_A[1] + ('1014年（伊本·阿迪姆；安条克之叶海亚）。' if A4 else '1024年（伊本·阿迪姆；萨利赫之钱币）。'))
MI_LAST_EN = ('Mahmud ibn Nasr took Aleppo with the Kilab (1060); Thimal returned by agreement (1061) and named Atiyya his heir; Mahmud and Atiyya divided the emirate (1063), and after '
              'Mahmud took Aleppo (1065) Atiyya kept the eastern lands with al-Rahba until 1070 (a rival branch after a succession war, not counted). Mahmud became a Seljuk vassal and a '
              'Sunni (1070). Ends in 1080, when Sabiq ceded Aleppo to the Uqaylid Muslim ibn Quraysh.')
MI_LAST_ZH = ('马哈茂德·本·纳斯尔借基拉卜部取阿勒颇（1060年）；希马勒依约复位（1061年），立阿提亚为嗣；马哈茂德与阿提亚分其国（1063年），马哈茂德取阿勒颇（1065年）后阿提亚据东部及拉赫巴至1070年（继位之争后之对立支系，不计）。'
              '马哈茂德为塞尔柱附庸并改奉逊尼派（1070年）。1080年萨比克以阿勒颇让与乌凯勒家之穆斯林·本·古莱什而终。')
d.set_polity(MIR, enwiki='Mirdasid dynasty', wikidata='Q3175929', founder_en='Salih ibn Mirdas', founder_zh='萨利赫·本·米尔达斯', present_day_codes='SYR;TUR;LBN', source=W + ';' + TMIR)
if A4:
    d.set_span(MIR, 2, start=1038, source=W + ';' + TMIR)
    d.join_spans(MIR, source=W + ';' + TMIR, reason='S198 D4 a: Thimal kept al-Rahba 1038–1042; no gap')
    SPN(MIR, 1, 'enwiki;' + TMIR, MI_EN, MI_ZH, start=1014, end=1057, start_precision='exact', end_precision='exact', certainty='probable')
    SPN(MIR, 2, 'enwiki;' + TMIR, 'After a gap (1057–1060: a Fatimid governor held Aleppo and al-Basasiri al-Rahba; Thimal was a Fatimid governor on the coast), ' + MI_LAST_EN,
        '经中断（1057—1060年：法蒂玛总督据阿勒颇，巴萨西里据拉赫巴；希马勒为法蒂玛之沿海总督）后，' + MI_LAST_ZH, tag=False, start=1060, end=1080, start_precision='exact', end_precision='exact',
        certainty='probable')
    rp(MIR, [P(1014, 1025, 'Salih at al-Rahba', '萨利赫据拉赫巴',
               'From the capture of Mansur (1014): the Euphrates emirate, Manbij, Balis and Raqqa, the tribal alliance (1023), until the capture of Aleppo\'s citadel (1025).',
               '自擒曼苏尔（1014年）起：幼发拉底河埃米尔国，曼比季、巴利斯与拉卡，部落联盟（1023年），至取阿勒颇内城（1025年）止。'),
             P(1025, 1038, 'Salih and Nasr at Aleppo', '萨利赫与纳斯尔据阿勒颇',
               'From the capture of Aleppo (1025): al-Uqhuwana (1029), the victory at Azaz (1030), Nasr under Byzantine protection, until his death (1038).',
               '自取阿勒颇（1025年）起：乌胡瓦纳（1029年），阿扎兹之胜（1030年），拜占庭保护下之纳斯尔，至其卒（1038年）止。'),
             P(1038, 1057, 'Thimal', '希马勒',
               'From Nasr\'s death (1038): Thimal at al-Rahba and Raqqa, Aleppo retaken (1042), the Fatimid campaigns, the building boom, until the cession of Aleppo (1057).',
               '自纳斯尔卒（1038年）起：希马勒据拉赫巴与拉卡，复取阿勒颇（1042年），法蒂玛之征，营建之盛，至让出阿勒颇（1057年）止。'),
             P(1060, 1080, 'Mahmud, Atiyya and Sabiq', '马哈茂德、阿提亚与萨比克',
               'The whole second span: from Mahmud\'s capture of Aleppo (1060): Thimal\'s return, the division with Atiyya, Seljuk vassalage, until the cession to the Uqaylids (1080).',
               '第二存续区间全部：自马哈茂德取阿勒颇（1060年）起：希马勒复位，与阿提亚分国，塞尔柱附庸，至让与乌凯勒家（1080年）止。')], src='enwiki;' + TMIR)
else:
    SPN(MIR, 1, 'enwiki;' + TMIR, MI_EN, MI_ZH, start=1024, end=1038, start_precision='exact', end_precision='exact', certainty='probable')
    SPN(MIR, 2, 'enwiki;' + TMIR, 'After a gap (1038–1048: Anushtakin and then the Fatimids held Aleppo; from 1042 Thimal was a Fatimid-appointed governor), Thimal ruled in his own right after '
        'repelling the Fatimids (1048). The span ends in 1058, when he exchanged Aleppo for Fatimid governorships.',
        '经中断（1038—1048年：阿努什特金及法蒂玛王朝据阿勒颇；1042年起希马勒为法蒂玛所任之总督）后，希马勒击退法蒂玛军而以己权统治（1048年）。本存续区间止于1058年：时其以阿勒颇换法蒂玛之总督职。',
        tag=False, start=1048, end=1058, start_precision='exact', end_precision='exact', certainty='probable')
    SPN(MIR, 3, 'enwiki;' + TMIR, 'After a gap (1058–1060: a Fatimid governor held Aleppo), ' + MI_LAST_EN, '经中断（1058—1060年：法蒂玛总督据阿勒颇）后，' + MI_LAST_ZH, tag=False,
        start=1060, end=1080, start_precision='exact', end_precision='exact', certainty='probable')
    rp(MIR, [P(1024, 1038, 'Salih and Nasr', '萨利赫与纳斯尔',
               'The whole first span: from the capture of Aleppo (1024): al-Uqhuwana (1029), Azaz (1030), until Nasr\'s death (1038).', '第一存续区间全部：自取阿勒颇（1024年）起：乌胡瓦纳（1029年），阿扎兹（1030年），至纳斯尔卒（1038年）止。'),
             P(1048, 1058, 'Thimal', '希马勒',
               'The whole second span: from Thimal\'s victory over the Fatimids (1048): peace with Cairo, the building boom, until the exchange of Aleppo (1058).',
               '第二存续区间全部：自希马勒胜法蒂玛军（1048年）起：与开罗议和，营建之盛，至交换阿勒颇（1058年）止。'),
             P(1060, 1080, 'Mahmud, Atiyya and Sabiq', '马哈茂德、阿提亚与萨比克',
               'The whole third span: from Mahmud\'s capture of Aleppo (1060): the division with Atiyya, Seljuk vassalage, until the cession to the Uqaylids (1080).',
               '第三存续区间全部：自马哈茂德取阿勒颇（1060年）起：与阿提亚分国，塞尔柱附庸，至让与乌凯勒家（1080年）止。')], src='enwiki;' + TMIR)

# Burids (P01408)
BU_EN = ('The Burid atabegate of Damascus, founded by Toghtekin, atabeg of the Seljuk Duqaq. ' + (
         'Starts in 1104, when on Duqaq\'s death Toghtekin raised his infant son Tutush II and then his brother Irtash and, on Tutush II\'s death, ruled in his own name (TDV); the earlier '
         'Seljuk melikate of Damascus is P' + (SDA[1:] if SDA else '') + ' (S198 D6 a). ' if A6 else
         'Starts in 1104, when on Duqaq\'s death Toghtekin raised his infant son Tutush II and then his brother Irtash and, on Tutush II\'s death, ruled in his own name (TDV). ')
         + 'Toghtekin fought and treated with the Crusaders (Tiberias, the Hauran) and joined Ilghazi; his son Buri fought the Nizaris (1129) and was murdered (1132). Isma\'il and Mahmud '
         'were murdered in turn (1135, 1139); Mu\'in al-Din Unur governed for Muhammad and Abaq, allied with Jerusalem against Zangi and repulsed the Second Crusade at Damascus (1148). Ends '
         'in 1154, when Nur al-Din took Damascus and Abaq withdrew to Homs. ' + T_A[0] + '1104 (Ibn al-Qalanisi, a Damascene witness).')
BU_ZH = ('塞尔柱杜卡克之阿塔伯克图格特金所建之大马士革布里家阿塔伯克国。' + (
         '以1104年为始：时杜卡克卒，图格特金先立其幼子突突什二世，后立其弟伊尔塔什，突突什二世死后以己名统治（土耳其宗教基金会伊斯兰百科全书）；此前之大马士革塞尔柱王国为P' + (SDA[1:] if SDA else '') + '（S198 D6 a）。' if A6 else
         '以1104年为始：时杜卡克卒，图格特金先立其幼子突突什二世，后立其弟伊尔塔什，突突什二世死后以己名统治（土耳其宗教基金会伊斯兰百科全书）。')
         + '图格特金与十字军时战时和（太巴列、豪兰），并联伊尔加齐；其子布里与尼扎里派交战（1129年）而遇刺（1132年）。伊斯玛仪与马哈茂德相继被杀（1135、1139年）；穆因丁·乌努尔为穆罕默德与阿巴克执政，联耶路撒冷以抗赞吉，'
         '于大马士革击退第二次十字军（1148年）。1154年努尔丁取大马士革、阿巴克退往霍姆斯而终。' + T_A[1] + '1104年（大马士革人伊本·盖拉尼西）。')
d.set_polity(BUR, enwiki='Burid dynasty', wikidata='Q2294218', founder_en='Toghtekin', founder_zh='图格特金', present_day_codes='SYR;ISR;JOR', source=W + ';' + TTUG)
SPN(BUR, 1, 'enwiki;' + TTUG + ';' + TDUK, BU_EN, BU_ZH, start=1104, end=1154, start_precision='exact', end_precision='exact', certainty='probable')
rp(BUR, [P(1104, 1128, 'Toghtekin', '图格特金',
           'From Toghtekin\'s rule (1104): the Crusader wars and truces, the alliance with Ilghazi, the Nizaris in Damascus, until his death (1128).',
           '自图格特金执政（1104年）起：与十字军之战与和，与伊尔加齐结盟，大马士革之尼扎里派，至其卒（1128年）止。'),
         P(1128, 1154, 'Buri\'s successors and Unur', '布里之后继者与乌努尔',
           'From Buri\'s accession (1128): the murders of Buri, Isma\'il and Mahmud, Zangi\'s sieges, Unur and the Second Crusade (1148), until Nur al-Din took Damascus (1154).',
           '自布里即位（1128年）起：布里、伊斯玛仪与马哈茂德相继被杀，赞吉之围，乌努尔与第二次十字军（1148年），至努尔丁取大马士革（1154年）止。')], src='enwiki;' + TTUG)

# Zengid dynasty (P00518): Zangi's realm, ended by the partition of 1146 (R4 a)
ZE_EN = ('The Zengid atabegate of Imad al-Din Zangi, son of Aq Sunqur al-Hajib. Starts in 1127, when the sultan Mahmud II appointed Zangi atabeg of Mosul for his son Alp Arslan; Zangi '
         'took Mosul and Jazirat ibn Umar by force and Aleppo (1128), Hama (1130), Homs and Baalbek, fought the Artuqids and the Burids and took Edessa (1144), ruling with his own army '
         'and revenue under nominal Seljuk suzerainty (I1). Ends in 1146, when he was murdered at Qal\'at Ja\'bar and his sons divided his realm with no head of the house, the Khabur as '
         'the border (R4 a: the S170 partition reading): Mosul to Sayf al-Din Ghazi I (P' + ZMO[1:] + ') and Syria to Nur al-Din (P' + ZSY[1:] + '). ' + T_A[0] + '1127 (Ibn al-Qalanisi; '
         'Ibn al-Athir).')
ZE_ZH = ('阿克松古尔·哈吉卜之子伊马德丁·赞吉之赞吉家阿塔伯克国。以1127年为始：时苏丹马哈茂德二世任赞吉为其子阿尔普·阿尔斯兰之摩苏尔阿塔伯克；赞吉以武力取摩苏尔与伊本·欧麦尔岛，取阿勒颇（1128年）、哈马（1130年）、霍姆斯与巴勒贝克，'
         '与阿尔图格家及布里家交战，取埃德萨（1144年），在塞尔柱名义宗主下自有军队与税收（I1）。1146年其于贾巴尔堡遇害、诸子无家长而以哈布尔河为界分其国而终（R4 a：S170之分割读法）：摩苏尔归赛义夫丁·加齐一世（P' + ZMO[1:] + '），'
         '叙利亚归努尔丁（P' + ZSY[1:] + '）。' + T_A[1] + '1127年（伊本·盖拉尼西；伊本·艾西尔）。')
d.set_polity(ZEN, qualifier_en='Imad al-Din Zengi', qualifier_zh='伊马德丁·赞吉', enwiki='Zengid dynasty', wikidata='Q189545', founder_en='Imad al-Din Zengi', founder_zh='伊马德丁·赞吉',
             present_day_codes='IRQ;SYR;TUR', source=W + ';' + BZAN)
d.move_rulers(['R008627', 'R008629', 'R008630', 'R008632', 'R008633', 'R008635', 'R008636'], ZMO, reason='S198 R4 a: the Mosul line after the partition of 1146', source=W)
d.move_rulers(['R008628', 'R008631'], ZSY, reason='S198 R4 a: the Syrian line after the partition of 1146', source=W)
if A5:
    d.move_rulers(['R008634'], ZJA, reason='S198 D5 a: Mu\'izz al-Din Mahmud of Jazirat ibn Umar', source=W)
SPN(ZEN, 1, 'enwiki;' + BZAN + ';' + TZEN, ZE_EN, ZE_ZH, start=1127, end=1146, start_precision='exact', end_precision='exact', certainty='probable')
rp(ZEN, [P(1127, 1146, 'Imad al-Din Zangi', '伊马德丁·赞吉',
           'The whole polity: from Zangi\'s appointment at Mosul (1127): Aleppo (1128), the wars with the Artuqids, the Burids and the Crusaders, Edessa (1144), until his murder (1146).',
           '整个政权：自赞吉受任摩苏尔（1127年）起：阿勒颇（1128年），与阿尔图格家、布里家及十字军之战，埃德萨（1144年），至其遇刺（1146年）止。')], src='enwiki;' + BZAN)

# Zengid Mosul, second span (after the Lu'lu'ids were added)
d.add_span(ZMO, start=1174, end=1234, start_precision='exact', end_precision='exact', certainty='probable', source='enwiki;' + BZAN,
           note_en=ZM2_EN.replace('{LUL}', LUL[1:]), note_zh=ZM2_ZH.replace('{LUL}', LUL[1:]),
           phase={'name_en': 'Ghazi II, Izz al-Din and Arslan Shah I', 'start': 1174, 'end': 1211})
rp(ZMO, [P(1146, 1170, 'Sayf al-Din Ghazi I and Qutb al-Din Mawdud', '赛义夫丁·加齐一世与库特卜丁·毛杜德',
           'The whole first span: from the partition (1146): Ghazi I, Mawdud\'s hold on Mosul against Nur al-Din (1149), the siege of Baghdad (1157), until Mawdud\'s death and Nur al-Din\'s seizure (1170).',
           '第一存续区间全部：自分国（1146年）起：加齐一世，毛杜德拒努尔丁而保摩苏尔（1149年），围巴格达（1157年），至毛杜德卒及努尔丁夺取（1170年）止。'),
         P(1174, 1211, 'Ghazi II, Izz al-Din and Arslan Shah I', '加齐二世、伊兹丁与阿尔斯兰沙一世',
           'From Nur al-Din\'s death (1174): the wars with Saladin, the sieges of 1182 and 1185, vassalage (1186), Arslan Shah I and the war with Sinjar, until his death (1211).',
           '自努尔丁卒（1174年）起：与萨拉丁之战，1182与1185年之围，称臣（1186年），阿尔斯兰沙一世与辛贾尔之战，至其卒（1211年）止。'),
         P(1211, 1234, 'The child emirs under Lu\'lu\'', '卢卢辅政下之幼主',
           'From Arslan Shah I\'s death (1211): Badr al-Din Lu\'lu\' as atabeg, the war with Gökböri (1226), the Mosul school of metalwork, until Lu\'lu\' took the title (1234).',
           '自阿尔斯兰沙一世卒（1211年）起：拜德尔丁·卢卢为阿塔伯克，与格克伯里之战（1226年），摩苏尔金属工艺，至卢卢称主（1234年）止。')], src='enwiki;' + BZAN)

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
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
EM, EMM, EMA, AM, ATB, SUL, MLK = 'title.emir', 'title.emir_of_mosul', 'title.emir_of_aleppo', 'title.amir_aimier', 'title.atabeg', 'title.sultan', 'title.malik'

# --- Hamdanid Mosul (enwiki "Nasir al-Dawla", "Abu Taghlib")
LM = ('enwiki "Nasir al-Dawla", "Abu Taghlib"', '英文维基“纳赛尔·道拉”“阿布·塔格利卜”')
R(MOS, 'R006658', 'Nasir al-Dawla', '纳赛尔·道拉', 935 if A1 else 929, 967, EMM, cert='probable', lst=LM, alt_en='al-Hasan ibn Abdallah', alt_zh='哈桑·本·阿卜杜拉',
  x_en='took Mosul and was recognised for a tribute (935); amir al-umara 942–943; deposed by his son (May 967)',
  x_zh='取摩苏尔并以贡赋受承认（935年）；942—943年为大埃米尔；为其子所废（967年5月）', src='enwiki;' + TNAS)
R(MOS, 'R006660', 'Abu Taghlib', '阿布·塔格利卜', 967, 979, EMM, lst=LM, alt_en='Fadl Allah al-Ghadanfar', alt_zh='法德勒·安拉·加丹法尔',
  x_en='lost Mosul to Adud al-Dawla (June 978); killed at Ramla (29 August 979)', x_zh='失摩苏尔于阿杜德·道拉（978年6月）；被杀于拉姆拉（979年8月29日）')

# --- Hamdanid Aleppo (enwiki rulers' articles; "List of monarchs of Aleppo")
LA = ('enwiki "List of monarchs of Aleppo"', '英文维基“阿勒颇君主列表”')
R(ALE, 'R006659', 'Sayf al-Dawla', '赛义夫·道拉', 944, 967, EMA, lst=LA, alt_en='Ali ibn Abdallah ibn Hamdan', alt_zh='阿里·本·阿卜杜拉·本·哈姆丹',
  x_en='entered Aleppo 29 October 944; the list gives 945, after the treaty with the Ikhshidids', x_zh='944年10月29日入阿勒颇；列表依与伊赫什德家之约作945年')
R(ALE, 'R006661', 'Sa\'d al-Dawla', '赛阿德·道拉', 967, 991, EMA, lst=LA, alt_en='Abu\'l-Ma\'ali Sharif', alt_zh='阿布勒·马阿里·谢里夫',
  x_en='shut out of Aleppo by Qarghuya and Bakjur 968–977; died December 991', x_zh='968—977年为卡尔古亚与巴克朱尔拒于阿勒颇城外；991年12月卒')
R(ALE, 'R006664', 'Sa\'id al-Dawla', '赛义德·道拉', 991, 1002, EMA, lst=LA, alt_en='Abu\'l-Fada\'il', alt_zh='阿布勒·法达伊勒',
  x_en='ruled through his chamberlain Lu\'lu\'; died January 1002, perhaps poisoned', x_zh='经其侍从长卢卢统治；1002年1月卒，或遭毒杀')
for en, zh, xe, xz in (('Abu\'l-Hasan Ali', '阿布勒·哈桑·阿里', 'son of Sa\'id al-Dawla, under Lu\'lu\'\'s guardianship; exiled to Egypt (1003/04)', '赛义德·道拉之子，在卢卢监护下；被流放埃及（1003/04年）'),
                       ('Abu\'l-Ma\'ali Sharif', '阿布勒·马阿里·谢里夫', 'son of Sa\'id al-Dawla, under Lu\'lu\'\'s guardianship; exiled to Egypt (1003/04)', '赛义德·道拉之子，在卢卢监护下；被流放埃及（1003/04年）')):
    R(ALE, None, en, zh, 1002, 1004, EMA, ep='circa', lst=LA, x_en=xe, x_zh=xz)
R(ALE, None, 'Lu\'lu\' al-Kabir', '大卢卢', 1002, 1004, EMA, role='regent', ep='circa', lst=('enwiki "Lu\'lu\' al-Kabir"', '英文维基“大卢卢”'),
  x_en='guardian of Sa\'id al-Dawla\'s sons', x_zh='赛义德·道拉诸子之监护人')
if A3:
    R(ALE, None, 'Lu\'lu\' al-Kabir', '大卢卢', 1004, 1008, EMA, sp='circa', ep='circa', lst=('enwiki "Lu\'lu\' al-Kabir"', '英文维基“大卢卢”'), alt_en='Abu Muhammad Lu\'lu\' al-Sayfi', alt_zh='阿布·穆罕默德·卢卢·赛菲',
      x_en='ghulam and chamberlain of the Hamdanids; ruled in his own name from 1004; died 1008/09', x_zh='哈姆丹家之古拉姆与侍从长；1004年起以己名统治；1008/09年卒')
    R(ALE, None, 'Mansur ibn Lu\'lu\'', '曼苏尔·本·卢卢', 1008, 1016, EMA, sp='circa', lst=('enwiki "Mansur ibn Lu\'lu\'"', '英文维基“曼苏尔·本·卢卢”'), alt_en='Murtada al-Dawla', alt_zh='穆尔塔达·道拉',
      x_en='deposed by a revolt (1016); fled to Byzantium', x_zh='为起事所废（1016年）；逃往拜占庭')
else:
    R(LUA, None, 'Lu\'lu\' al-Kabir', '大卢卢', 1004, 1008, EMA, sp='circa', ep='circa', lst=('enwiki "Lu\'lu\' al-Kabir"', '英文维基“大卢卢”'), alt_en='Abu Muhammad Lu\'lu\' al-Sayfi', alt_zh='阿布·穆罕默德·卢卢·赛菲',
      x_en='ghulam and chamberlain of the Hamdanids; ruled in his own name from 1004; died 1008/09', x_zh='哈姆丹家之古拉姆与侍从长；1004年起以己名统治；1008/09年卒')
    R(LUA, None, 'Mansur ibn Lu\'lu\'', '曼苏尔·本·卢卢', 1008, 1016, EMA, sp='circa', lst=('enwiki "Mansur ibn Lu\'lu\'"', '英文维基“曼苏尔·本·卢卢”'), alt_en='Murtada al-Dawla', alt_zh='穆尔塔达·道拉',
      x_en='deposed by a revolt (1016); fled to Byzantium', x_zh='为起事所废（1016年）；逃往拜占庭')

# --- Marwanids (enwiki "Marwanid dynasty (Diyar Bakr)")
LW = ('enwiki "Marwanid dynasty (Diyar Bakr)"', '英文维基“马尔万王朝（迪亚尔·巴克尔）”')
for rid, en, zh, s, e, xe, xz, cert in [
        ('R007382', 'Badh ibn Dustak', '巴德·本·杜斯塔克', 983, 990, 'took Mayyafariqin on Adud al-Dawla\'s death; killed fighting the Hamdanids near Mosul; the list gives 983/990–991', '阿杜德·道拉卒后取马亚法里金；战死于摩苏尔附近与哈姆丹家之战；列表作983/990—991年', 'probable'),
        ('R007383', 'Al-Hasan ibn Marwan', '哈桑·本·马尔万', 990, 997, 'Badh\'s nephew; killed by the people of Amid', '巴德之甥；为阿米德人所杀', 'probable'),
        ('R007384', 'Mumahhid al-Dawla Sa\'id', '穆迈希德·道拉·赛义德', 997, 1010, 'magistros and doux of the East (1000); murdered by his ghulam', '“马吉斯特罗斯”与东方都督（1000年）；为其古拉姆所弑', 'probable'),
        ('R007385', 'Sharwin ibn Muhammad', '沙尔温·本·穆罕默德', 1010, 1011, 'the ghulam who killed Mumahhid al-Dawla; coins known; soon overthrown', '弑穆迈希德·道拉之古拉姆；有钱币存世；旋被推翻', 'probable'),
        ('R007386', 'Nasr al-Dawla Ahmad ibn Marwan', '纳斯尔·道拉·艾哈迈德·本·马尔万', 1011, 1061, 'the apogee of the dynasty; acknowledged Tughril (1054/1056)', '王朝之鼎盛；奉图格鲁勒（1054/1056年）', 'probable'),
        ('R007387', 'Nizam al-Dawla Nasr', '尼扎姆·道拉·纳斯尔', 1061, 1079, '', '', 'probable'),
        ('R007388', 'Nasir al-Dawla Mansur', '纳赛尔·道拉·曼苏尔', 1079, 1085, 'kept Jazirat ibn Umar under the Seljuks until his death (1096)', '于塞尔柱下保伊本·欧麦尔岛至其卒（1096年）', 'probable')]:
    R(MAR, rid, en, zh, s, e, AM, cert=cert, lst=LW, x_en=xe, x_zh=xz)

# --- Uqaylids (enwiki "Uqaylid dynasty", "Qirwash ibn al-Muqallad", "Muslim ibn Quraysh"; TDV)
LU = ('enwiki "Uqaylid dynasty"', '英文维基“乌凯勒王朝”')
for rid, en, zh, s, e, sp, ep, xe, xz, alt in [
        ('R023725', 'Muhammad ibn al-Musayyab', '穆罕默德·本·穆赛耶卜', 990, 996, 'circa', 'exact', 'Abu\'l-Zawwad; took Mosul (TDV)', '阿布勒·扎瓦德；取摩苏尔（土耳其宗教基金会伊斯兰百科全书）', ''),
        ('R007436', 'Al-Muqallad ibn al-Musayyab', '穆卡拉德·本·穆赛耶卜', 996, 1001, 'exact', 'exact', 'Husam al-Dawla; murdered by a Turkish slave', '侯萨姆·道拉；为突厥奴所弑', ''),
        ('R007437', 'Qirwash ibn al-Muqallad', '基尔瓦什·本·穆卡拉德', 1001, 1050, 'exact', 'exact', 'Mu\'tamid al-Dawla; deposed by his brother Baraka', '穆阿塔米德·道拉；为其弟巴拉卡所废', ''),
        ('R007438', 'Baraka ibn al-Muqallad', '巴拉卡·本·穆卡拉德', 1050, 1052, 'exact', 'exact', 'Za\'im al-Dawla', '扎伊姆·道拉', ''),
        ('R007439', 'Quraysh ibn Badran', '古莱什·本·巴德兰', 1052, 1061, 'exact', 'exact', 'Alam al-Din; joined al-Basasiri (1058)', '阿拉姆丁；附巴萨西里（1058年）', ''),
        ('R007440', 'Muslim ibn Quraysh', '穆斯林·本·古莱什', 1061, 1085, 'exact', 'exact', 'Sharaf al-Dawla; took Aleppo (1080); killed June 1085', '谢拉夫·道拉；取阿勒颇（1080年）；1085年6月战死', ''),
        ('R007441', 'Ibrahim ibn Quraysh', '易卜拉欣·本·古莱什', 1085, 1089, 'exact', 'circa', 'detained by Malik-Shah (1089 or 1090)', '为马利克沙所扣（1089或1090年）', ''),
        ('R007442', 'Ali ibn Muslim', '阿里·本·穆斯林', 1092, 1092, 'exact', 'exact', 'brought to Mosul by his mother Safiyya on Malik-Shah\'s death; the list gives 1089/90–1092', '马利克沙卒时由其母萨菲娅携至摩苏尔；列表作1089/90—1092年', ''),
        ('R007443', 'Ibrahim ibn Quraysh', '易卜拉欣·本·古莱什', 1092, 1093, 'exact', 'exact', 'restored; killed by Tutush outside Mosul (April 1093)', '复位；为突突什杀于摩苏尔城外（1093年4月）', ''),
        ('R007444', 'Ali ibn Muslim', '阿里·本·穆斯林', 1093, 1096, 'exact', 'exact', 'installed by Tutush with his mother; fled when Kerbogha took Mosul', '突突什立之并其母；克尔博加取摩苏尔时出逃', '')]:
    R(UQA, rid, en, zh, s, e, AM, sp=sp, ep=ep, cert='disputed' if rid == 'R007442' else 'probable', lst=LU, x_en=xe, x_zh=xz, src='enwiki;' + TUKA)

# --- Mirdasids (enwiki "List of monarchs of Aleppo" and the rulers' articles; TDV)
LR = ('enwiki "List of monarchs of Aleppo"', '英文维基“阿勒颇君主列表”')
R(MIR, 'R007724', 'Salih ibn Mirdas', '萨利赫·本·米尔达斯', 1014 if A4 else 1024, 1029, EM, lst=LR, alt_en='Asad al-Dawla', alt_zh='阿萨德·道拉', src='enwiki;' + TMIR,
  x_en=('paramount emir of the Kilab from 1014; ' if A4 else '') + 'emir of Aleppo 1025–1029; killed at al-Uqhuwana', x_zh=('1014年起为基拉卜部首领；' if A4 else '') + '1025—1029年为阿勒颇埃米尔；战死于乌胡瓦纳')
R(MIR, 'R007725', 'Shibl al-Dawla Nasr', '希卜勒·道拉·纳斯尔', 1029, 1038, EM, lst=LR, x_en='jointly with Thimal until 1030; killed by Anushtakin (22 May 1038)', x_zh='1030年前与希马勒共治；为阿努什特金所杀（1038年5月22日）')
if A4:
    R(MIR, 'R007726', 'Mu\'izz al-Dawla Thimal', '穆伊兹·道拉·希马勒', 1029, 1030, EM, lst=LR, x_en='joint ruler with Nasr; then lord of al-Rahba', x_zh='与纳斯尔共治；后为拉赫巴之主')
    R(MIR, 'R007727', 'Mu\'izz al-Dawla Thimal', '穆伊兹·道拉·希马勒', 1038, 1057, EM, lst=LR, x_en='at al-Rahba and Raqqa 1038–1042; retook Aleppo 1042; gave it to the Fatimids (1057)', x_zh='1038—1042年据拉赫巴与拉卡；1042年复取阿勒颇；以之予法蒂玛王朝（1057年）')
else:
    R(MIR, 'R007726', 'Mu\'izz al-Dawla Thimal', '穆伊兹·道拉·希马勒', 1038, 1038, EM, lst=LR, x_en='held Aleppo briefly after Nasr\'s death', x_zh='纳斯尔死后短暂据阿勒颇')
    R(MIR, 'R007727', 'Mu\'izz al-Dawla Thimal', '穆伊兹·道拉·希马勒', 1048, 1058, EM, lst=LR, x_en='ruled in his own right after repelling the Fatimids (1048)', x_zh='击退法蒂玛军后以己权统治（1048年）')
R(MIR, 'R007728', 'Rashid al-Dawla Mahmud', '拉希德·道拉·马哈茂德', 1060, 1061, EM, lst=LR, alt_en='Mahmud ibn Nasr', alt_zh='马哈茂德·本·纳斯尔', x_en='took Aleppo with the Kilab (1060); Atiyya held the citadel for two days', x_zh='借基拉卜部取阿勒颇（1060年）；阿提亚据内城两日')
R(MIR, 'R007729', 'Mu\'izz al-Dawla Thimal', '穆伊兹·道拉·希马勒', 1061, 1062, EM, lst=LR, x_en='restored by agreement; named Atiyya heir', x_zh='依约复位；立阿提亚为嗣')
R(MIR, 'R007730', 'Asad al-Dawla Atiyya', '阿萨德·道拉·阿提亚', 1062, 1065, EM, lst=LR, x_en='kept the eastern lands with al-Rahba to 1070', x_zh='据东部及拉赫巴至1070年')
R(MIR, 'R007731', 'Rashid al-Dawla Mahmud', '拉希德·道拉·马哈茂德', 1065, 1075, EM, lst=LR, alt_en='Mahmud ibn Nasr', alt_zh='马哈茂德·本·纳斯尔', x_en='Seljuk vassal and Sunni from 1070', x_zh='1070年起为塞尔柱附庸并奉逊尼派')
R(MIR, 'R007732', 'Jalal al-Dawla Nasr', '贾拉勒·道拉·纳斯尔', 1075, 1076, EM, lst=LR, alt_en='Nasr ibn Mahmud', alt_zh='纳斯尔·本·马哈茂德')
R(MIR, 'R007733', 'Sabiq ibn Mahmud', '萨比克·本·马哈茂德', 1076, 1080, EM, lst=LR, x_en='ceded Aleppo to Muslim ibn Quraysh (1080)', x_zh='以阿勒颇让与穆斯林·本·古莱什（1080年）')

# --- Burids (enwiki "Burid dynasty"; TDV)
LB = ('enwiki "Burid dynasty"', '英文维基“布里王朝”')
for rid, en, zh, s, e, xe, xz in [('R023739', 'Toghtekin', '图格特金', 1104, 1128, 'Zahir al-Din; atabeg of Duqaq, ruling for Tutush II and Irtash before ruling in his own name', '扎希尔丁；杜卡克之阿塔伯克，先为突突什二世与伊尔塔什执政，后以己名统治'),
                                  ('R023740', 'Taj al-Muluk Buri', '塔吉·穆卢克·布里', 1128, 1132, 'wounded by Nizari assassins (1131), died 1132', '为尼扎里刺客所伤（1131年），1132年卒'),
                                  ('R023741', 'Shams al-Muluk Isma\'il', '沙姆斯·穆卢克·伊斯玛仪', 1132, 1135, 'murdered at his mother\'s order', '奉其母之命被杀'),
                                  ('R023742', 'Shihab al-Din Mahmud', '希哈卜丁·马哈茂德', 1135, 1139, 'murdered', '被杀'),
                                  ('R023743', 'Jamal al-Din Muhammad', '贾马勒丁·穆罕默德', 1139, 1140, '', ''),
                                  ('R023744', 'Mujir al-Din Abaq', '穆吉尔丁·阿巴克', 1140, 1154, 'ceded Damascus to Nur al-Din for Homs (1154)', '以大马士革让与努尔丁，换霍姆斯（1154年）')]:
    R(BUR, rid, en, zh, s, e, EM if rid != 'R023739' else ATB, lst=LB, x_en=xe, x_zh=xz, src='enwiki;' + TTUG)
R(BUR, None, 'Mu\'in al-Din Unur', '穆因丁·乌努尔', 1140, 1149, ATB, role='regent', lst=('enwiki "Mu\'in ad-Din Unur"', '英文维基“穆因丁·乌努尔”'),
  x_en='atabeg of Damascus from 1138; regent for Abaq from 1140; died 28 August 1149', x_zh='1138年起为大马士革阿塔伯克；1140年起为阿巴克摄政；1149年8月28日卒')

# --- Zengids (enwiki "Zengid dynasty" and the rulers' articles; Britannica)
LZ = ('enwiki "Zengid dynasty"', '英文维基“赞吉王朝”')
R(ZEN, 'R008626', 'Imad al-Din Zengi', '伊马德丁·赞吉', 1127, 1146, ATB, lst=LZ, x_en='atabeg of Mosul (1127) and Aleppo (1128); murdered 14 September 1146', x_zh='摩苏尔（1127年）与阿勒颇（1128年）之阿塔伯克；1146年9月14日遇刺', src='enwiki;' + BZAN)
for rid, en, zh, s, e, xe, xz in [('R008627', 'Sayf al-Din Ghazi I', '赛义夫丁·加齐一世', 1146, 1149, 'eldest son of Zangi', '赞吉长子'),
                                  ('R008629', 'Qutb al-Din Mawdud', '库特卜丁·毛杜德', 1149, 1170, 'emir of Homs from 1146; took Mosul first on his brother\'s death', '1146年起为霍姆斯埃米尔；其兄卒后先入摩苏尔'),
                                  ('R008630', 'Sayf al-Din Ghazi II', '赛义夫丁·加齐二世', 1170, 1180, 'emir in name only under Nur al-Din\'s governor 1171–1174', '1171—1174年于努尔丁之总督下仅有虚名'),
                                  ('R008632', 'Izz al-Din Mas\'ud', '伊兹丁·马苏德', 1180, 1193, 'also held Aleppo 1181–1182; Saladin\'s vassal from 1186', '1181—1182年亦据阿勒颇；1186年起为萨拉丁之附庸'),
                                  ('R008633', 'Nur al-Din Arslan Shah I', '努尔丁·阿尔斯兰沙一世', 1193, 1211, 'put Ayyubid suzerainty on his coins (1209)', '于钱币上奉阿尤布宗主（1209年）'),
                                  ('R008635', 'Izz al-Din Mas\'ud II', '伊兹丁·马苏德二世', 1211, 1218, 'under Lu\'lu\'\'s regency', '卢卢摄政'),
                                  ('R008636', 'Nur al-Din Arslan Shah II', '努尔丁·阿尔斯兰沙二世', 1218, 1219, 'a child, under Lu\'lu\'\'s regency', '幼主，卢卢摄政')]:
    R(ZMO, rid, en, zh, s, e, ATB, lst=LZ, x_en=xe, x_zh=xz, src='enwiki;' + BZAN)
R(ZMO, None, 'Nasir al-Din Mahmud', '纳赛尔丁·马哈茂德', 1219, 1234, ATB, ep='circa', cert='disputed', lst=LZ, src='enwiki;' + BZAN,
  x_en='a child under Lu\'lu\'\'s regency, killed by him; Britannica 1219–1222', x_zh='卢卢摄政下之幼主，为其所杀；大英百科全书作1219—1222年')
R(ZMO, None, 'Badr al-Din Lu\'lu\'', '拜德尔丁·卢卢', 1211, 1234, ATB, role='regent', lst=LZ, src='enwiki;' + BZAN,
  x_en='atabeg of the child emirs; ruled in his own name from 1234 (Britannica: atabeg from 1222)', x_zh='幼主之阿塔伯克；1234年起以己名统治（大英百科全书：1222年起为阿塔伯克）')
R(ZSY, 'R008628', 'Nur al-Din', '努尔丁', 1146, 1174, ATB, lst=LZ, alt_en='Nur al-Din Mahmud ibn Zengi', alt_zh='努尔丁·马哈茂德·本·赞吉', src='enwiki;' + BZAN,
  x_en='at Aleppo, from 1154 at Damascus; died 15 May 1174', x_zh='据阿勒颇，1154年起据大马士革；1174年5月15日卒')
R(ZSY, 'R008631', 'As-Salih Ismail al-Malik', '萨利赫·伊斯玛仪', 1174, 1181, ATB, lst=LZ, x_en='under the regent Gümüshtekin at Aleppo; died 4 December 1181', x_zh='于阿勒颇在摄政居米什特金下；1181年12月4日卒', src='enwiki;' + BZAN)
R(ZSY, None, 'Izz al-Din Mas\'ud', '伊兹丁·马苏德', 1181, 1182, ATB, lst=LZ, x_en='heir of al-Salih; exchanged Aleppo for Sinjar', x_zh='萨利赫之继承人；以阿勒颇换辛贾尔', src='enwiki;' + BZAN)
R(ZSY, None, 'Imad al-Din Zengi II', '伊马德丁·赞吉二世', 1182, 1183, ATB, lst=LZ, x_en='gave Aleppo to Saladin (12 June 1183)', x_zh='以阿勒颇予萨拉丁（1183年6月12日）', src='enwiki;' + BZAN)
if A5:
    R(ZSI, None, 'Imad al-Din Zengi II', '伊马德丁·赞吉二世', 1174, 1197, ATB, lst=('enwiki "Imad ad-Din Zengi II"', '英文维基“伊马德丁·赞吉二世”'),
      x_en='lord of Sinjar from 1171; in Aleppo 1182–1183; died November/December 1197', x_zh='1171年起为辛贾尔之主；1182—1183年据阿勒颇；1197年11/12月卒')
    R(ZSI, None, 'Qutb al-Din Muhammad', '库特卜丁·穆罕默德', 1197, 1219, ATB, lst=LZ, x_en='fought Arslan Shah I with al-Adil\'s help (1204)', x_zh='得阿迪勒之助攻阿尔斯兰沙一世（1204年）')
    R(ZSI, None, 'Imad al-Din Shahanshah', '伊马德丁·沙汉沙', 1219, 1220, ATB, lst=LZ, x_en='with his brothers Jalal al-Din Mahmud and Fath al-Din Umar; Sinjar lost to al-Ashraf', x_zh='与其弟贾拉勒丁·马哈茂德及法特丁·欧麦尔共治；辛贾尔失于阿什拉夫')
    R(ZJA, None, 'Mu\'izz al-Din Sanjar Shah', '穆伊兹丁·桑贾尔沙', 1183, 1208, ATB, lst=('enwiki "Cizre"', '英文维基“吉兹雷”'),
      x_en='held Jazirat ibn Umar from 1180 as an iqta\' within Mosul; murdered by his son Ghazi', x_zh='1180年起以摩苏尔内之采邑领伊本·欧麦尔岛；为其子加齐所弑')
    R(ZJA, 'R008634', 'Mu\'izz al-Din Mahmud', '穆伊兹丁·马哈茂德', 1208, 1250, ATB, cert='disputed', lst=('enwiki "Mu\'izz al-Din Mahmud"', '英文维基“穆伊兹丁·马哈茂德”'),
      x_en='died 1250/51; enwiki "Zengid dynasty" gives 1208–1241 and a son Mahmud al-Malik al-Zahir 1241–1250', x_zh='1250/51年卒；英文维基“赞吉王朝”作1208—1241年，其子马哈茂德·马利克·扎希尔1241—1250年')
    R(ZJA, None, 'Al-Mas\'ud Shahanshah', '马苏德·沙汉沙', 1250, 1251, ATB, sp='circa', lst=('enwiki "Mu\'izz al-Din Mahmud"', '英文维基“穆伊兹丁·马哈茂德”'),
      x_en='son-in-law of Lu\'lu\', who had him drowned', x_zh='卢卢之婿，为其所溺杀')
else:
    DEL('R008634', 'S198 D5 b: Jazirat ibn Umar recorded i5_v3; its emir is not counted')

# --- Syrian Seljuks (enwiki "List of monarchs of Aleppo", rulers' articles; TDV)
LS = ('enwiki "List of monarchs of Aleppo"', '英文维基“阿勒颇君主列表”')
R(SSY, None, 'Tutush I', '突突什一世', 1092, 1095, SUL, lst=('enwiki "Tutush I"', '英文维基“突突什一世”'), alt_en='Taj al-Dawla', alt_zh='塔吉·道拉',
  x_en='emir of Damascus for Malik-Shah from 1078/79; sultan from 1092; killed near Ray (25 February 1095)', x_zh='1078/79年起为马利克沙之大马士革埃米尔；1092年起称苏丹；战死于雷伊附近（1095年2月25日）')
R(SSY, None, 'Ridwan', '里德万', 1095, 1113, MLK, lst=LS, alt_en='Fakhr al-Mulk', alt_zh='法赫尔·穆勒克', src='enwiki;' + TRID, x_en='died 10 December 1113', x_zh='1113年12月10日卒')
R(SSY, None, 'Alp Arslan al-Akhras', '哑者阿尔普·阿尔斯兰', 1113, 1114, MLK, lst=LS, x_en='murdered by Lu\'lu\' al-Yaya', x_zh='为卢卢·亚亚所杀')
R(SSY, None, 'Sultan Shah ibn Ridwan', '苏尔坦沙·本·里德万', 1114, 1118, MLK, lst=LS, x_en='a child; Aleppo given to Ilghazi (1118)', x_zh='幼主；阿勒颇授伊尔加齐（1118年）')
R(SSY, None, 'Lu\'lu\' al-Yaya', '卢卢·亚亚', 1113, 1117, ATB, role='regent', lst=LS, x_en='eunuch atabeg; killed 1117', x_zh='宦官阿塔伯克；1117年被杀')
if A6:
    R(SDA, None, 'Duqaq', '杜卡克', 1095, 1104, MLK, lst=('enwiki "Shams al-Muluk Duqaq"', '英文维基“杜卡克”'), alt_en='Shams al-Muluk', alt_zh='沙姆斯·穆卢克', src='enwiki;' + TDUK,
      x_en='died 8 June 1104', x_zh='1104年6月8日卒')
    R(SDA, None, 'Tutush II', '突突什二世', 1104, 1104, MLK, lst=('TDV "Dukak b. Tutuş"', '土耳其宗教基金会伊斯兰百科全书“杜卡克”'), src=TDUK,
      x_en='Duqaq\'s infant son, raised by Toghtekin; died within the year', x_zh='杜卡克之幼子，图格特金立之；当年卒')
    R(SDA, None, 'Irtash', '伊尔塔什', 1104, 1104, MLK, lst=('TDV "Tuğtegin"', '土耳其宗教基金会伊斯兰百科全书“图格特金”'), src=TTUG,
      x_en='Duqaq\'s brother, made melik by Toghtekin; fled', x_zh='杜卡克之弟，图格特金立为王；出逃')
else:
    R(SSY, None, 'Duqaq', '杜卡克', 1095, 1104, MLK, lst=('enwiki "Shams al-Muluk Duqaq"', '英文维基“杜卡克”'), alt_en='Shams al-Muluk', alt_zh='沙姆斯·穆卢克', src='enwiki;' + TDUK,
      x_en='co-monarch at Damascus (S198 D6 b); died 8 June 1104', x_zh='于大马士革为共治君主（S198 D6 b）；1104年6月8日卒')

# --- Mazyadids (enwiki "Banu Mazyad"; Britannica)
LZM = ('enwiki "Banu Mazyad"', '英文维基“马兹亚德家族”')
for en, zh, s, e, sp, alt_en, alt_zh, xe, xz, cert in [
        ('Ali ibn Mazyad', '阿里·本·马兹亚德', 961, 1017, 'circa', 'Sana al-Dawla', '萨纳·道拉', 'older sources date him 1012–1017', '旧说作1012—1017年', 'disputed'),
        ('Dubays ibn Ali', '杜巴伊斯·本·阿里', 1017, 1082, 'exact', 'Nur al-Dawla', '努尔·道拉', 'Dubays I; backed al-Basasiri', '杜巴伊斯一世；支持巴萨西里', 'probable'),
        ('Mansur ibn Dubays', '曼苏尔·本·杜巴伊斯', 1082, 1086, 'exact', 'Baha al-Dawla', '巴哈·道拉', '', '', 'probable'),
        ('Sadaqa ibn Mansur', '萨达卡·本·曼苏尔', 1086, 1108, 'exact', 'Sayf al-Dawla', '赛义夫·道拉', 'Sadaqa I, "king of the Arabs"; killed fighting Muhammad Tapar', '萨达卡一世，“阿拉伯人之王”；战死于与穆罕默德·塔帕尔之战', 'probable'),
        ('Dubays ibn Sadaqa', '杜巴伊斯·本·萨达卡', 1108, 1135, 'exact', 'Nur al-Dawla', '努尔·道拉', 'Dubays II; murdered by the Nizaris (29 August 1135)', '杜巴伊斯二世；为尼扎里派所刺（1135年8月29日）', 'probable'),
        ('Sadaqa ibn Dubays', '萨达卡·本·杜巴伊斯', 1135, 1138, 'exact', 'Sayf al-Dawla', '赛义夫·道拉', 'Sadaqa II', '萨达卡二世', 'probable'),
        ('Muhammad ibn Dubays', '穆罕默德·本·杜巴伊斯', 1138, 1145, 'exact', '', '', '', '', 'probable'),
        ('Ali ibn Dubays', '阿里·本·杜巴伊斯', 1145, 1150, 'exact', '', '', 'Ali II; Muhalhil followed (dates unknown)', '阿里二世；其后为穆哈勒希勒（年份不详）', 'probable')]:
    R(MAZ, None, en, zh, s, e, EM, sp=sp, cert=cert, lst=LZM, alt_en=alt_en, alt_zh=alt_zh, x_en=xe, x_zh=xz, src='enwiki;' + BMAZ)

# --- Numayrids (enwiki "Numayrid dynasty")
LN = ('enwiki "Numayrid dynasty"', '英文维基“努迈尔王朝”')
R(NUM, None, 'Waththab ibn Sabiq', '瓦萨卜·本·萨比克', 990, 1019, EM, ep='circa', lst=LN, x_en='Hamdanid governor of Harran who declared independence; died 1019/20', x_zh='宣布独立之哈姆丹家哈兰总督；1019/20年卒')
R(NUM, None, 'Shabib ibn Waththab', '沙比卜·本·瓦萨卜', 1019, 1039, EM, sp='circa', ep='circa', lst=LN, x_en='died 1039/40 without an adult heir', x_zh='1039/40年卒，无成年子嗣')
for en, zh in (('Muta\'in ibn Waththab', '穆塔因·本·瓦萨卜'), ('Qawam ibn Waththab', '卡瓦姆·本·瓦萨卜')):
    R(NUM, None, en, zh, 1039, 1056, EM, sp='circa', ep='circa', cert='disputed', lst=LN, x_en='jointly with his brother at Harran and Raqqa; Hasan held Saruj', x_zh='与其兄弟共据哈兰与拉卡；哈桑据萨鲁吉')
R(NUM, None, 'Mani\' ibn Shabib', '马尼·本·沙比卜', 1044, 1063, EM, sp='circa', ep='circa', cert='disputed', lst=LN,
  x_en='took charge of the tribe between 1044 and 1056 and seized Harran; died 1062 or 1063; his successors are not named in the sources', x_zh='于1044至1056年间统领其部并取哈兰；1062或1063年卒；其后继者史料无名')

# --- Banu Munqidh (enwiki "Banu Munqidh"; TDV)
LMQ = ('enwiki "Banu Munqidh"', '英文维基“蒙齐德家族”')
R(MUN, None, 'Ali ibn Muqallad', '阿里·本·穆卡拉德', 1081, 1082, EM, lst=LMQ, alt_en='Sadid al-Mulk', alt_zh='萨迪德·穆勒克', src='enwiki;' + TMUN,
  x_en='lord of Kafartab and the middle Orontes from 1059; took Shaizar (December 1081)', x_zh='1059年起为凯法尔塔卜及奥龙特斯河中游之主；取谢扎尔（1081年12月）')
R(MUN, None, 'Nasr ibn Ali', '纳斯尔·本·阿里', 1082, 1098, EM, lst=LMQ, alt_en='Izz al-Dawla', alt_zh='伊兹·道拉', src='enwiki;' + TMUN)
R(MUN, None, 'Sultan ibn Ali', '苏尔坦·本·阿里', 1098, 1154, EM, lst=LMQ, alt_en='Abu\'l-Asakir', alt_zh='阿布勒·阿萨基尔', src='enwiki;' + TMUN, x_en='his brother Murshid stood aside', x_zh='其兄穆尔希德让位')
R(MUN, None, 'Muhammad ibn Sultan', '穆罕默德·本·苏尔坦', 1154, 1157, EM, lst=LMQ, alt_en='Taj al-Mulk', alt_zh='塔吉·穆勒克', src='enwiki;' + TMUN, x_en='died in the earthquake of 1157', x_zh='死于1157年地震')

# --- Banu Ammar (enwiki "Banu Ammar" and the rulers' articles; TDV)
LAM = ('enwiki "Banu Ammar"', '英文维基“阿马尔家族”')
R(AMM, None, 'Amin al-Dawla Abu Talib al-Hasan ibn Ammar', '阿明·道拉·阿布·塔利卜·哈桑·本·阿马尔', 1070, 1072, EM, sp='circa', cert='disputed', lst=LAM, src='enwiki;' + TAMM,
  x_en='Fatimid qadi of Tripoli; enwiki c. 1065–1067, "Jalal al-Mulk" gives his death in 1072', x_zh='法蒂玛王朝之的黎波里法官；英文维基作约1065—1067年，“贾拉勒·穆勒克”条目作其卒于1072年')
R(AMM, None, 'Jalal al-Mulk Ali ibn Muhammad', '贾拉勒·穆勒克·阿里·本·穆罕默德', 1072, 1099, EM, lst=('enwiki "Jalal al-Mulk Ali ibn Muhammad"', '英文维基“贾拉勒·穆勒克”'), src='enwiki;' + TAMM,
  x_en='nephew of Amin al-Dawla; took Jableh (1081)', x_zh='阿明·道拉之侄；取杰卜莱（1081年）')
R(AMM, None, 'Fakhr al-Mulk ibn Ammar', '法赫尔·穆勒克·本·阿马尔', 1099, 1109, EM, lst=('enwiki "Fakhr al-Mulk ibn Ammar"', '英文维基“法赫尔·穆勒克”'), src='enwiki;' + TAMM,
  x_en='deposed at Tripoli in his absence (1108); held Jableh to July 1109; died 1118/19', x_zh='离城时于的黎波里被废（1108年）；据杰卜莱至1109年7月；1118/19年卒')

# --- Begteginids (enwiki "Gökböri"; TDV)
LG = ('enwiki "Gökböri"', '英文维基“格克伯里”')
if not A7:
    R(BEG, None, 'Zayn al-Din Ali Küçük', '宰因丁·阿里·屈恰克', 1144, 1168, EM, sp='circa', lst=('TDV "Begteginliler"', '土耳其宗教基金会伊斯兰百科全书“贝格特金家”'), src=TBEG,
      x_en='Zengid commander; Erbil his iqta\' from 1132; died August 1168', x_zh='赞吉家将领；1132年起以埃尔比勒为采邑；1168年8月卒')
    R(BEG, None, 'Zayn al-Din Yusuf', '宰因丁·优素福', 1168, 1190, EM, lst=('TDV "Kökböri"', '土耳其宗教基金会伊斯兰百科全书“格克伯里”'), src=TKOK,
      alt_en='Yinal Tegin', alt_zh='伊纳勒·特金', x_en='raised by the atabeg Kaymaz; died at Acre', x_zh='阿塔伯克卡伊马兹立之；卒于阿卡')
R(BEG, None, 'Muzaffar al-Din Gökböri', '穆扎法尔丁·格克伯里', 1190, 1233, EM, lst=LG, src='enwiki;' + TKOK, alt_en='Kökböri', alt_zh='克克伯里',
  x_en='entered Erbil January 1191; died 28 June 1233', x_zh='1191年1月入埃尔比勒；1233年6月28日卒')

# --- Lu'lu'ids (enwiki "Badr al-Din Lu'lu'")
LL = ('enwiki "Badr al-Din Lu\'lu\'"', '英文维基“拜德尔丁·卢卢”')
R(LUL, None, 'Badr al-Din Lu\'lu\'', '拜德尔丁·卢卢', 1234, 1259, MLK, lst=LL, alt_en='al-Malik al-Rahim', alt_zh='仁慈之王',
  x_en='atabeg from 1211; ruled in his own name from 1234; died July/August 1259', x_zh='1211年起为阿塔伯克；1234年起以己名统治；1259年7/8月卒')
R(LUL, None, 'Al-Salih Isma\'il', '萨利赫·伊斯玛仪', 1259, 1262, MLK, lst=LL, x_en='at Mosul; his brothers held Jazira and Sinjar; killed after the Mongol siege', x_zh='据摩苏尔；其诸弟据杰济拉与辛贾尔；蒙古围城后被杀')

# --- Inalids (enwiki "Inalids"; TDV)
LI = ('enwiki "Inalids"', '英文维基“伊纳勒王朝”')
R(INA, None, 'Inal', '伊纳勒', 1096, 1098, 'title.bey', sp='circa', cert='disputed', lst=LI, src='enwiki;' + TINA, x_en='TDV dates his accession 491/1098', x_zh='土耳其宗教基金会伊斯兰百科全书作其491年／1098年继位')
R(INA, None, 'Ibrahim', '易卜拉欣', 1098, 1110, 'title.bey', lst=LI, src='enwiki;' + TINA)
R(INA, None, 'Ilaldı', '伊拉尔德', 1110, 1142, 'title.bey', lst=LI, src='enwiki;' + TINA)
R(INA, None, 'Mahmud', '马哈茂德', 1142, 1183, 'title.bey', lst=LI, src='enwiki;' + TINA, x_en='under Artuqid suzerainty; the viziers ruled in fact', x_zh='奉阿尔图格家为宗主；维齐尔实掌国政')
R(INA, None, 'Mu\'ayyad al-Din ibn Nisan', '穆阿亚德丁·伊本·尼桑', 1142, 1156, 'title.bey', role='effective_ruler', sp='circa', lst=('TDV "İnaloğulları"', '土耳其宗教基金会伊斯兰百科全书“伊纳勒家”'), src=TINA,
  x_en='vizier who held power in fact; died 551/1156', x_zh='实掌国政之维齐尔；551年／1156年卒')
R(INA, None, 'Abu\'l-Qasim Ali ibn Nisan', '阿布勒·卡西姆·阿里·伊本·尼桑', 1156, 1183, 'title.bey', role='effective_ruler', lst=('TDV "İnaloğulları"', '土耳其宗教基金会伊斯兰百科全书“伊纳勒家”'), src=TINA,
  x_en='vizier governing the beylik', x_zh='治理该贝伊国之维齐尔')

# --- Jarrahids (D8 b; enwiki "Jarrahids")
if not A8:
    R(JAR, None, 'Mufarrij ibn Daghfal', '穆法里杰·本·达格法勒', 1011, 1013, EM, lst=('enwiki "Jarrahids"', '英文维基“贾拉赫家族”'), x_en='poisoned on al-Hakim\'s order (1013)', x_zh='奉哈基姆之命被毒死（1013年）')
    R(JAR, None, 'Hassan ibn Mufarrij', '哈桑·本·穆法里杰', 1024, 1029, EM, lst=('enwiki "Jarrahids"', '英文维基“贾拉赫家族”'), x_en='leader of the Tayy from 1013; fled to Byzantine territory after 1029', x_zh='1013年起为塔伊部首领；1029年后逃入拜占庭境内')

left = sorted(LEG_R - USED - DROP)
assert not left, left

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [MOS, ALE, MAR, UQA, MIR, BUR, ZEN]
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
ABS = 'gov.mon.absolute'
def std(pid, gov, cap, rel, lang, eth):
    """gov: list of (type, s, e, en, zh); cap: list of (place, s, e, en, zh[, role]); rel/lang/eth: list of (value, s, e, en, zh[, cert])"""
    for i, (g_, a, b, en, zh) in enumerate(gov):
        att_rng(pid, 'government_type', g_, '', a, b, 'true' if i == 0 else 'false', en, zh)
    for i, c in enumerate(cap):
        p_, a, b, en, zh = c[:5]
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', en, zh)
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, a, b, en, zh = r[:5]
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[5] if len(r) > 5 else 'probable')
HE = ('Hereditary emirate', '世袭埃米尔制')
TE = ('Hereditary emirate of a Bedouin tribe, ruled with the tribal chiefs', '贝都因部落之世袭埃米尔制，与诸部落首领共治')
AT = ('Hereditary atabegate with a Turkish military household', '有突厥军事扈从之世袭阿塔伯克制')
CAR = ('lang.classical_arabic', 'Arabic, the language of the court, the coins and the chancery', '阿拉伯语，宫廷、钱币与文书之语言')
SU = ('rel.sunni_islam', 'Sunni Islam', '逊尼派伊斯兰教')
SH = ('rel.shia_islam', 'Twelver Shi\'ism of the ruling house', '统治家族之十二伊玛目派什叶派')
def S(pid, gov, caps, rel, eth):
    s_, e_ = whole(pid)
    std(pid, [(ABS, s_, e_) + gov], [(c[0], c[1] if c[1] else s_, c[2] if c[2] else e_) + tuple(c[3:]) for c in caps],
        [(rel[0], s_, e_) + tuple(rel[1:])], [(CAR[0], s_, e_, CAR[1], CAR[2])], [(eth[0], s_, e_) + tuple(eth[1:])])
S(MOS, HE, [('place.mosul', 0, 0, 'Mosul', '摩苏尔')], SH, ('eth.arab', 'The Hamdanids of the Banu Taghlib', '塔格利卜部之哈姆丹家'))
S(ALE, HE, [('place.aleppo', 0, 0, 'Aleppo (Homs while Sa\'d was shut out, 968–977)', '阿勒颇（赛阿德被拒于外时为霍姆斯，968—977年）'), ('place.mayyafariqin', 944, 967, 'Mayyafariqin, Sayf al-Dawla\'s Jaziran capital', '马亚法里金，赛义夫·道拉之杰济拉都城', 'secondary')],
  SH, ('eth.arab', 'The Hamdanids (Lu\'lu\' and Mansur, ghulams, from 1002)' if A3 else 'The Hamdanids of the Banu Taghlib', '哈姆丹家（1002年起为古拉姆卢卢与曼苏尔）' if A3 else '塔格利卜部之哈姆丹家'))
S(MAR, HE, [('place.mayyafariqin', 0, 0, 'Mayyafariqin (Silvan)', '马亚法里金（锡尔万）'), ('place.amid', 0, 0, 'Amid, the other chief city', '阿米德，另一主要城市', 'secondary')],
  SU, ('eth.kurdish', 'The Humaydi Kurdish house of Badh and Marwan', '巴德与马尔万之胡迈迪部库尔德家族'))
S(UQA, TE, [('place.mosul', 0, 0, 'Mosul (Nisibis and the tribal camps before 996)', '摩苏尔（996年前为努赛宾与部落营地）')], SH, ('eth.arab', 'The Banu Uqayl', '乌凯勒部'))
S(MIR, TE, [('place.rahba' if A4 else 'place.aleppo', 0, 1025 if A4 else 0, 'al-Rahba' if A4 else 'Aleppo', '拉赫巴' if A4 else '阿勒颇')] + ([('place.aleppo', 1025, 0, 'Aleppo', '阿勒颇')] if A4 else []),
  SH, ('eth.arab', 'The Mirdasids of the Banu Kilab', '基拉卜部之米尔达斯家'))
S(BUR, AT, [('place.damascus', 0, 0, 'Damascus', '大马士革')], SU, ('eth.turkic', 'Toghtekin\'s Turkish house', '图格特金之突厥家族'))
S(ZEN, AT, [('place.mosul', 0, 0, 'Mosul', '摩苏尔'), ('place.aleppo', 1128, 0, 'Aleppo from 1128', '1128年起为阿勒颇', 'secondary')], SU, ('eth.turkoman', 'Zangi\'s Turkoman house', '赞吉之土库曼家族'))
att_rng(ZEN, 'language', 'lang.oghuz_turkic', 'official', 1127, 1146, 'false', 'Turkic, spoken by Zangi\'s house and its troops (kept from the legacy row)', '突厥语，赞吉家及其部众所用（沿用旧行）')
S(ZMO, AT, [('place.mosul', 0, 0, 'Mosul', '摩苏尔')], SU, ('eth.turkoman', 'The Zengid house', '赞吉家'))
S(ZSY, AT, [('place.aleppo', 0, 1154, 'Aleppo', '阿勒颇'), ('place.damascus', 1154, 1174, 'Damascus under Nur al-Din', '努尔丁时为大马士革'), ('place.aleppo', 1174, 0, 'Aleppo again', '复为阿勒颇')],
  SU, ('eth.turkoman', 'The Zengid house', '赞吉家'))
if A5:
    S(ZSI, AT, [('place.sinjar', 0, 0, 'Sinjar', '辛贾尔')], SU, ('eth.turkoman', 'The line of Imad al-Din Zengi II', '伊马德丁·赞吉二世一系'))
    S(ZJA, AT, [('place.jazirat_ibn_umar', 0, 0, 'Jazirat ibn Umar (Cizre)', '伊本·欧麦尔岛（吉兹雷）')], SU, ('eth.turkoman', 'The line of Sayf al-Din Ghazi II', '赛义夫丁·加齐二世一系'))
S(SSY, ('Seljuk melikate of the house of Tutush, ruled through atabegs', '突突什家之塞尔柱王国，经阿塔伯克治理'), [('place.aleppo', 1095, 0, 'Aleppo', '阿勒颇'), ('place.damascus', 0, 1095, 'Damascus under Tutush', '突突什时为大马士革')]
  if A6 else [('place.aleppo', 1095, 0, 'Aleppo', '阿勒颇'), ('place.damascus', 0, 1104, 'Damascus (Tutush; Duqaq\'s seat 1095–1104)', '大马士革（突突什；1095—1104年为杜卡克之驻地）', 'secondary')],
  SU, ('eth.oghuz_turk', 'The Seljuk house', '塞尔柱家'))
if A6:
    S(SDA, ('Seljuk melikate ruled through the atabeg Toghtekin', '经阿塔伯克图格特金治理之塞尔柱王国'), [('place.damascus', 0, 0, 'Damascus', '大马士革')], SU, ('eth.oghuz_turk', 'The Seljuk house', '塞尔柱家'))
S(MAZ, TE, [('place.kufa', 0, 1012, 'The lands between Kufa and Hit (tribal camps)', '库法与希特之间诸地（部落营地）'), ('place.hillah', 1012, 0, 'Hilla from 1012', '1012年起为希拉')],
  SH, ('eth.arab', 'The Mazyadids of the Banu Asad', '阿萨德部之马兹亚德家'))
S(NUM, TE, [('place.harran', 0, 0, 'Harran (the emirs lived in the tribal camps)', '哈兰（诸埃米尔居部落营地）'), ('place.raqqa', 1007, 1062, 'Raqqa, 1007–1062 with breaks', '拉卡，1007—1062年，时有中断', 'secondary')],
  SH, ('eth.arab', 'The Numayrids of the Banu Numayr', '努迈尔部之努迈尔家'))
S(MUN, HE, [('place.shaizar', 0, 0, 'Shaizar', '谢扎尔')], ('rel.sunni_islam', 'Sunni Islam (the family\'s allegiance is debated)', '逊尼派伊斯兰教（其家族之宗派有争议）', 'disputed'),
  ('eth.arab', 'The Banu Munqidh of the Kinana (Banu Kalb)', '凯勒卜部基纳纳支之蒙齐德家'))
S(AMM, ('Hereditary rule of a family of qadis', '法官世家之世袭统治'), [('place.tripoli', 0, 0, 'Tripoli', '的黎波里')], SH, ('eth.berber', 'The Banu Ammar, of Kutama Berber descent', '库塔马柏柏尔裔之阿马尔家', 'disputed'))
S(BEG, AT, [('place.arbela', 0, 0, 'Erbil', '埃尔比勒')], SU, ('eth.turkoman', 'The Begteginid house', '贝格特金家'))
S(LUL, HE, [('place.mosul', 0, 0, 'Mosul', '摩苏尔')], SU, ('eth.armenian', 'Lu\'lu\', a freedman of Armenian (or Kurdish) origin', '卢卢，亚美尼亚（或库尔德）出身之释奴', 'disputed'))
S(INA, ('Hereditary beylik, from 1142 ruled by the Nisanid viziers', '世袭贝伊国，1142年起由尼桑家维齐尔执政'), [('place.amid', 0, 0, 'Amid', '阿米德')], SU, ('eth.turkoman', 'The Inalid house', '伊纳勒家'))
if not A3:
    S(LUA, HE, [('place.aleppo', 0, 0, 'Aleppo', '阿勒颇')], SH, ('eth.arab', 'Lu\'lu\', a ghulam of the Hamdanids, and his son', '哈姆丹家之古拉姆卢卢及其子', 'disputed'))
if not A8:
    d.add_term('places', id='place.ramla', en='Ramla', zh='拉姆拉', modern_en='Ramla', modern_zh='拉姆拉', country='ISR', lat='31.9275', lon='34.8625', wikidata='Q221447', source=W,
               note_en='Capital of the Fatimid province of Palestine', note_zh='法蒂玛王朝巴勒斯坦省之首府')
    S(JAR, TE, [('place.ramla', 0, 0, 'Ramla', '拉姆拉')], ('rel.shia_islam', 'Shi\'ism (the Tayy chiefs)', '什叶派（塔伊部首领）', 'disputed'), ('eth.arab', 'The Jarrahids of the Tayy', '塔伊部之贾拉赫家'))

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
KW = ('The part west of 40.6° E (the Khabur border of 1146) of the Zengid polygon, computed in an equal-area projection.', 'Zengid多边形中东经40.6°以西部分（1146年之哈布尔河界），以等积投影计算。')
KE = ('The part east of 40.6° E (the Khabur border of 1146) of the Zengid polygon, computed in an equal-area projection.', 'Zengid多边形中东经40.6°以东部分（1146年之哈布尔河界），以等积投影计算。')
HP = ('Cliopatria\'s "Hamdanid Emirates" 947–959 draws both emirates together (482.2 thousand km²).', 'Cliopatria“Hamdanid Emirates”947—959年将两埃米尔国合绘（48.22万平方公里）。')
MEAS = {
    MOS: [G(211.4, 940, 1.3, 'Hamdanid Emirates', '936–946', 'Before Sayf al-Dawla\'s Aleppo; the Jazira under Nasir al-Dawla.', '赛义夫·道拉取阿勒颇以前；纳赛尔·道拉治下之杰济拉。', cert='disputed'),
          E(110, 955, 1.05, 'Mosul and Diyar Rabi\'a; Diyar Bakr and Diyar Mudar were Sayf al-Dawla\'s. ' + HP[0], '摩苏尔与迪亚尔·拉比阿；迪亚尔·巴克尔与迪亚尔·穆达尔属赛义夫·道拉。' + HP[1]),
          E(185, 972, 1.35, 'The whole Jazira united under Abu Taghlib (971).', '阿布·塔格利卜统一之整个杰济拉（971年）。')],
    ALE: [E(230, 955, 1.45, 'Northern Syria, the Thughur and Diyar Bakr and Mudar (the polygon west of the Khabur about 190 thousand km², without Mayyafariqin). ' + HP[0],
            '北叙利亚、边塞及迪亚尔·巴克尔与穆达尔（多边形哈布尔河以西约19万平方公里，不含马亚法里金）。' + HP[1])]
         + ([E(55, 972, 0.42, 'Homs and the lands loyal to Sa\'d al-Dawla; Aleppo under Qarghuya.', '霍姆斯及效忠赛阿德·道拉之地；阿勒颇在卡尔古亚手中。')] if A2 else [])
         + [E(48, 990, 0.36, 'The region of Aleppo with Homs at times.', '阿勒颇地区，时有霍姆斯。')]
         + ([E(43, 1008, 0.34, 'Aleppo and its region under Lu\'lu\'.', '卢卢治下之阿勒颇及其地区。')] if A3 else []),
    MAR: [E(42, 1000, 0.46, 'Diyar Bakr with Mayyafariqin, Amid and the towns north of Lake Van.', '迪亚尔·巴克尔，及马亚法里金、阿米德与凡湖以北诸城。'),
          E(56, 1030, 0.62, 'Diyar Bakr, Akhlat and Manzikert, with Edessa 1026–1031.', '迪亚尔·巴克尔、阿赫拉特与曼齐刻尔特，1026—1031年有埃德萨。')],
    UQA: [E(92, 1020, 0.82, 'Mosul and Diyar Rabi\'a with Anbar, Kufa and the towns of the middle Tigris and Euphrates.', '摩苏尔与迪亚尔·拉比阿，及安巴尔、库法与底格里斯、幼发拉底河中游诸城。'),
          E(138, 1081, 1.12, 'Mosul, Diyar Rabi\'a, Aleppo (1080) and Harran (1081).', '摩苏尔、迪亚尔·拉比阿、阿勒颇（1080年）与哈兰（1081年）。'),
          E(26, 1094, 0.31, 'Mosul and its district.', '摩苏尔及其地区。')],
    MIR: ([E(32, 1020, 0.16, 'Al-Rahba, Manbij, Balis and Raqqa on the Euphrates.', '幼发拉底河上之拉赫巴、曼比季、巴利斯与拉卡。'),
           E(62, 1027, 0.47, 'Aleppo with the Euphrates towns, Homs, Baalbek and Sidon (briefly).', '阿勒颇及幼发拉底河诸城、霍姆斯、巴勒贝克与西顿（短暂）。'),
           E(47, 1050, 0.41, 'Aleppo with al-Rahba and Raqqa.', '阿勒颇及拉赫巴与拉卡。')] if A4 else
          [E(62, 1027, 0.47, 'Aleppo with the Euphrates towns, Homs, Baalbek and Sidon (briefly).', '阿勒颇及幼发拉底河诸城、霍姆斯、巴勒贝克与西顿（短暂）。'),
           E(46, 1050, 0.405, 'Aleppo with Raqqa.', '阿勒颇及拉卡。')])
         + [E(36, 1070, 0.31, 'Aleppo and the western emirate; Atiyya held the east to 1070.', '阿勒颇与西部；阿提亚据东部至1070年。')],
    BUR: [E(46, 1115, 0.52, 'Damascus, the Hauran, Baalbek and Homs at times.', '大马士革、豪兰、巴勒贝克，时有霍姆斯。'),
          E(37, 1140, 0.46, 'Damascus and the Hauran.', '大马士革与豪兰。')],
    ZEN: [G(345.9, 1142, 2.3, 'Zengid dynasty', '1139–1146')],
    ZMO: [G(189.0, 1150, 1.55, 'Zengid dynasty', '1147–1151', KE[0], KE[1], cert='disputed'), G(179.2, 1190, 1.4, 'Zengid dynasty', '1188–1191', KE[0], KE[1], cert='disputed'),
          G(108.2, 1220, 0.95, 'Zengid dynasty', '1202–1235', KE[0], KE[1], cert='disputed')],
    ZSY: [G(174.6, 1150, 1.25, 'Zengid dynasty', '1147–1151', KW[0], KW[1], cert='disputed'), G(197.3, 1160, 1.65, 'Zengid dynasty', '1152–1168', KW[0], KW[1], cert='disputed'),
          G(111.4, 1180, 0.88, 'Zengid dynasty', '1177–1187', KW[0], KW[1], cert='disputed')],
    SSY: [E(320, 1094, 2.2, 'Syria with the Jazira and Diyar Bakr under Tutush.', '突突什治下之叙利亚及杰济拉与迪亚尔·巴克尔。'),
          E(42, 1100, 0.47, 'Aleppo and northern Syria under Ridwan.', '里德万治下之阿勒颇与北叙利亚。')],
    MAZ: [E(21, 1050, 0.31, 'The lands between Kufa and Hit and the Hilla district.', '库法与希特之间诸地及希拉地区。'),
          E(34, 1100, 0.44, 'Hilla, Kufa, Wasit and the middle Euphrates under Sadaqa I.', '萨达卡一世治下之希拉、库法、瓦西特与幼发拉底河中游。')],
    NUM: [E(15.5, 1010, 0.14, 'Harran, Saruj, Raqqa and Edessa.', '哈兰、萨鲁吉、拉卡与埃德萨。'), E(17.5, 1059, 0.155, 'Harran, Saruj, Raqqa and al-Rahba under Mani\'.', '马尼治下之哈兰、萨鲁吉、拉卡与拉赫巴。')],
    MUN: [E(3.6, 1082, 0.052, 'Shaizar, Kafartab, Apamea and Latakia under Ali (1082).', '阿里治下之谢扎尔、凯法尔塔卜、阿帕米亚与拉塔基亚（1082年）。'),
          E(1.4, 1140, 0.028, 'Shaizar and its environs.', '谢扎尔及其周边。')],
    AMM: [E(4.4, 1090, 0.115, 'Tripoli from Akkar to Jubayl, with Jableh from 1081.', '阿卡尔至朱拜勒之的黎波里，1081年起有杰卜莱。'), E(3.1, 1100, 0.095, 'Tripoli, Jubayl, Jableh and Arqa.', '的黎波里、朱拜勒、杰卜莱与阿尔卡。')],
    BEG: ([E(14.5, 1210, 0.21, 'Erbil and Shahrazur.', '埃尔比勒与沙赫拉祖尔。')] if A7 else
          [E(13, 1150, 0.16, 'Erbil with Sinjar, Harran and Hakkari.', '埃尔比勒及辛贾尔、哈兰与哈卡里。'), E(7, 1180, 0.12, 'Erbil.', '埃尔比勒。'), E(14.5, 1210, 0.21, 'Erbil and Shahrazur.', '埃尔比勒与沙赫拉祖尔。')]),
    LUL: [E(98, 1240, 0.88, 'Mosul and the Jazira east of the Khabur.', '摩苏尔及哈布尔河以东之杰济拉。'), E(117, 1251, 1.02, 'Mosul with Sinjar, Jazirat ibn Umar and the Khabur (the maximum of 1251).', '摩苏尔及辛贾尔、伊本·欧麦尔岛与哈布尔（1251年之极盛）。')],
    INA: [E(8.5, 1120, 0.125, 'Amid and its district.', '阿米德及其地区。'), E(4.5, 1160, 0.085, 'Amid after the Artuqid gains.', '阿尔图格家扩张后之阿米德。')]}
if A5:
    MEAS[ZSI] = [E(12.5, 1178, 0.125, 'Sinjar and its district.', '辛贾尔及其地区。'), E(18.5, 1200, 0.165, 'Sinjar, Nisibis, the Khabur, Raqqa and Saruj.', '辛贾尔、努赛宾、哈布尔、拉卡与萨鲁吉。')]
    MEAS[ZJA] = [E(6.2, 1200, 0.072, 'Jazirat ibn Umar and its district.', '伊本·欧麦尔岛及其地区。'), E(5.6, 1230, 0.066, 'Jazirat ibn Umar.', '伊本·欧麦尔岛。')]
if A6:
    MEAS[SDA] = [E(68, 1100, 0.52, 'Damascus, Homs (1103) and southern Syria.', '大马士革、霍姆斯（1103年）与南叙利亚。')]
if not A3:
    MEAS[LUA] = [E(43, 1008, 0.34, 'Aleppo and its region under Lu\'lu\'.', '卢卢治下之阿勒颇及其地区。')]
if not A8:
    MEAS[JAR] = [E(9, 1012, 0.21, 'Interior Palestine from the Egyptian border to Tiberias.', '自埃及边境至太巴列之巴勒斯坦内陆。'), E(8, 1026, 0.2, 'Interior Palestine with Ramla.', '巴勒斯坦内陆及拉姆拉。')]
NEW = [x for x in (ZMO, ZSY, ZSI, ZJA, SSY, SDA, MAZ, NUM, MUN, AMM, BEG, LUL, INA, LUA, JAR) if x]
GRADED = LEGA + NEW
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
ev('Nasir al-Dawla takes Mosul', '纳赛尔·道拉取摩苏尔', 'evt.revolt', 935, 935, [(MOS, 'party', 'start' if A1 else ''), (ABB, 'affected', '')],
   'Hasan ibn Abdallah retook Mosul without the caliph\'s leave and had his uncle Sa\'id killed; after defeating the vizier Ibn Muqla he was recognised as governor of the Jazira for a fixed tribute.',
   '哈桑·本·阿卜杜拉未得哈里发许可复取摩苏尔并杀其叔赛义德；败维齐尔伊本·穆格莱后以定额贡赋受承认为杰济拉总督。', src='enwiki;' + TNAS, place_id='place.mosul')
ev('Nasir al-Dawla becomes amir al-umara', '纳赛尔·道拉为大埃米尔', 'evt.coup', 942, 943, [(MOS, 'party', ''), (ABB, 'affected', '')],
   'Nasir al-Dawla had Ibn Ra\'iq killed and took the regency of the caliphate at Baghdad until a mutiny of his troops drove the Hamdanids back to Mosul (943).',
   '纳赛尔·道拉杀伊本·拉伊格，于巴格达执哈里发国之摄政，至其军哗变使哈姆丹家退回摩苏尔（943年）。', src='enwiki;' + TNAS)
d.link_event('E03008', MOS, role='affected', marks='phase', source=W)
ev('Sayf al-Dawla enters Aleppo', '赛义夫·道拉入阿勒颇', 'evt.invasion', 944, 944, [(ALE, 'party', 'start'), (IKH, 'affected', '')],
   'With money and troops from his brother and the support of the Banu Kilab, Sayf al-Dawla entered Aleppo unopposed (29 October 944); the treaty of October 945 with the Ikhshidids confirmed his rule of northern Syria.',
   '赛义夫·道拉得其兄之钱兵与基拉卜部之助，无抵抗入阿勒颇（944年10月29日）；945年10月与伊赫什德家之约确认其统治北叙利亚。', place_id='place.aleppo')
ev('Byzantine sack of Aleppo', '拜占庭洗劫阿勒颇', 'evt.siege', 962, 962, [(ALE, 'affected', ''), (BYZ, 'party', '')],
   'Nikephoros Phokas took and sacked Aleppo, except the citadel, while Sayf al-Dawla\'s army was beaten.', '尼基弗鲁斯·福卡斯攻取并洗劫阿勒颇（内城除外），赛义夫·道拉之军败。', place_id='place.aleppo')
ev('Treaty of Safar', '萨法尔条约', 'evt.treaty', 970, 970, [(ALE if A2 else None, 'affected', ''), (BYZ, 'party', '')],
   'After taking Antioch the Byzantine generals forced Qarghuya, holding Aleppo, to make it a tributary protectorate whose emirs the emperor would name (Safar 359 / December 969–January 970).',
   '取安条克后拜占庭将领迫据阿勒颇之卡尔古亚以之为纳贡保护国，由皇帝任命其埃米尔（359年萨法尔月／969年12月至970年1月）。', start_precision='circa', end_precision='circa')
ev('Sa\'d al-Dawla recovers Aleppo', '赛阿德·道拉复取阿勒颇', 'evt.restoration', 977, 977, [(ALE, 'party', 'phase' if A2 else '')],
   'With the Banu Kilab Sa\'d al-Dawla besieged and took Aleppo from Bakjur, who had deposed Qarghuya (975); Qarghuya was restored as his minister.',
   '赛阿德·道拉借基拉卜部围取废黜卡尔古亚（975年）之巴克朱尔所据之阿勒颇；卡尔古亚复为其大臣。', place_id='place.aleppo')
ev('Adud al-Dawla\'s conquest of the Jazira', '阿杜德·道拉征服杰济拉', 'evt.invasion', 978, 979, [(MOS, 'affected', 'end'), (BUY, 'party', '')],
   'The Buyid Adud al-Dawla defeated Abu Taghlib near Samarra, took Mosul (June 978) and the Jazira; Abu Taghlib fled to Syria and was killed at Ramla (August 979).',
   '布韦希家之阿杜德·道拉于萨迈拉附近败阿布·塔格利卜，取摩苏尔（978年6月）及杰济拉；阿布·塔格利卜逃往叙利亚，被杀于拉姆拉（979年8月）。', src='enwiki;' + TNAS)
ev('Badh takes Mayyafariqin', '巴德取马亚法里金', 'evt.independence', 983, 983, [(MAR, 'party', 'start'), (BUY, 'affected', '')],
   'On Adud al-Dawla\'s death the Kurdish chief Badh ibn Dustak seized Mayyafariqin and then Amid and the towns of Lake Van.', '阿杜德·道拉卒，库尔德首领巴德·本·杜斯塔克取马亚法里金，继取阿米德与凡湖诸城。', place_id='place.mayyafariqin')
ev('Uqaylid seizure of Mosul', '乌凯勒家取摩苏尔', 'evt.coup', 990, 990, [(UQA, 'party', 'start'), (BUY, 'affected', '')],
   'Called in against Badh, Muhammad ibn al-Musayyab killed the Hamdanid Abu Tahir Ibrahim and took his lands and Mosul (TDV).', '受召以御巴德之穆罕默德·本·穆赛耶卜杀哈姆丹家之阿布·塔希尔·易卜拉欣，取其地与摩苏尔（土耳其宗教基金会伊斯兰百科全书）。',
   src='enwiki;' + TUKA, place_id='place.mosul')
ev('Waththab\'s revolt at Harran', '瓦萨卜于哈兰叛立', 'evt.independence', 990, 990, [(NUM, 'party', 'start'), (ALE, 'affected', '')],
   'The Hamdanid governor of Harran, Waththab ibn Sabiq of the Banu Numayr, rebelled and declared an independent emirate.', '哈姆丹家之哈兰总督、努迈尔部之瓦萨卜·本·萨比克叛立，建独立埃米尔国。', place_id='place.harran')
ev('Lu\'lu\' takes Aleppo in his own name', '卢卢以己名据阿勒颇', 'evt.coup', 1004, 1004, [(ALE, 'party', '') if A3 else (ALE, 'affected', 'end'), (LUA, 'party', 'start')],
   'Lu\'lu\', guardian of Sa\'id al-Dawla\'s sons since 1002, exiled them to Egypt and ruled Aleppo in his own name, ending Hamdanid rule.', '自1002年起为赛义德·道拉诸子监护人之卢卢将诸子流放埃及，以己名统治阿勒颇，哈姆丹家统治告终。',
   start_precision='circa', end_precision='circa')
ev('Salih ibn Mirdas captures Mansur', '萨利赫·本·米尔达斯擒曼苏尔', 'evt.battle', 1014, 1014, [(MIR if A4 else None, 'party', 'start'), (ALE if A3 else LUA, 'affected', '')],
   'Escaped from Aleppo\'s citadel, Salih defeated and captured Mansur ibn Lu\'lu\' (12 August 1014) and released him for half of Aleppo\'s revenues and the lands to Ana.',
   '萨利赫逃出阿勒颇内城，败擒曼苏尔·本·卢卢（1014年8月12日），以阿勒颇税收之半及至阿纳之地为条件释之。', src='enwiki;' + TMIR)
ev('Deposition of Mansur ibn Lu\'lu\'', '曼苏尔·本·卢卢被废', 'evt.revolt', 1016, 1016, [(ALE if A3 else LUA, 'affected', 'end'), (FAT, 'party', '')],
   'A revolt in Aleppo drove out Mansur; the citadel\'s commander Fath al-Qal\'i accepted the Fatimid caliph and ceded the city to him.', '阿勒颇起事逐曼苏尔；内城守将法特·卡拉伊奉法蒂玛哈里发并以城让之。', place_id='place.aleppo')
ev('Mirdasid capture of Aleppo', '米尔达斯家取阿勒颇', 'evt.siege', 1024, 1025, [(MIR, 'party', 'phase' if A4 else 'start'), (FAT, 'affected', '')],
   'Salih ibn Mirdas besieged Aleppo late in 1024 and took the city and its citadel from the Fatimids (1025).', '萨利赫·本·米尔达斯于1024年末围阿勒颇，自法蒂玛王朝手中取其城与内城（1025年）。', src='enwiki;' + TMIR, place_id='place.aleppo')
ev('Battle of al-Uqhuwana', '乌胡瓦纳之战', 'evt.battle', 1029, 1029, [(MIR, 'affected', ''), (FAT, 'party', ''), (JAR, 'affected', 'end')],
   'Anushtakin al-Dizbari defeated the Tayy and the Kilab near Lake Tiberias; Salih ibn Mirdas was killed.', '阿努什特金·迪兹巴里于太巴列湖附近败塔伊部与基拉卜部；萨利赫·本·米尔达斯战死。')
ev('Battle of Azaz', '阿扎兹之战', 'evt.battle', 1030, 1030, [(MIR, 'party', ''), (BYZ, 'party', '')],
   'Nasr ibn Salih and his Bedouin routed the army of the emperor Romanos III near Azaz.', '纳斯尔·本·萨利赫及其贝都因骑兵于阿扎兹附近击溃皇帝罗曼努斯三世之军。')
ev('Anushtakin takes Aleppo', '阿努什特金取阿勒颇', 'evt.invasion', 1038, 1038, [(MIR, 'affected', 'phase' if A4 else ''), (FAT, 'party', '')],
   'The Fatimid governor of Syria killed Nasr and took Aleppo, Balis and Manbij; Thimal kept al-Rahba.', '法蒂玛王朝之叙利亚总督杀纳斯尔，取阿勒颇、巴利斯与曼比季；希马勒保拉赫巴。', src='enwiki;' + TMIR)
ev('Thimal cedes Aleppo to the Fatimids', '希马勒以阿勒颇让与法蒂玛王朝', 'evt.annexation', 1057 if A4 else 1058, 1057 if A4 else 1058, [(MIR, 'affected', ''), (FAT, 'party', '')],
   'Unable to satisfy the Kilab and at odds with his brother Atiyya, Thimal handed Aleppo to a Fatimid governor for Acre, Byblos and Beirut.', '希马勒无力满足基拉卜部且与其弟阿提亚不和，以阿勒颇交法蒂玛总督，换阿卡、比布鲁斯与贝鲁特。')
ev('Uqaylid acquisition of Aleppo', '乌凯勒家得阿勒颇', 'evt.annexation', 1080, 1080, [(MIR, 'affected', 'end'), (UQA, 'party', '')],
   'Pressed by Tutush, Sabiq and the people of Aleppo handed the city to Muslim ibn Quraysh of Mosul.', '在突突什压迫下，萨比克与阿勒颇人以城交摩苏尔之穆斯林·本·古莱什。', place_id='place.aleppo')
ev('Uqaylid conquest of Harran', '乌凯勒家征服哈兰', 'evt.invasion', 1081, 1081, [(NUM, 'affected', 'end'), (UQA, 'party', ''), (SEL, 'party', '')],
   'Muslim ibn Quraysh, backed by the Seljuks, took Harran from Mani\'\'s successors and Saruj from Hasan.', '穆斯林·本·古莱什得塞尔柱之助，自马尼之后继者手中取哈兰，自哈桑手中取萨鲁吉。', place_id='place.harran')
ev('Seljuk conquest of Diyar Bakr', '塞尔柱征服迪亚尔·巴克尔', 'evt.invasion', 1084, 1085, [(MAR, 'affected', 'end'), (SEL, 'party', '')],
   'Ibn Jahir, the former Marwanid vizier, led Malik-Shah\'s army against Amid and Mayyafariqin and took the Marwanid treasure.', '前马尔万家维齐尔伊本·贾希尔率马利克沙之军攻阿米德与马亚法里金，取马尔万家之财宝。')
ev('Tutush claims the sultanate', '突突什争苏丹之位', 'evt.independence', 1092, 1092, [(SSY, 'party', 'start'), (SEL, 'affected', '')],
   'On Malik-Shah\'s death Tutush named himself sultan and took Aleppo, Mosul and Diyar Bakr.', '马利克沙卒，突突什自称苏丹，取阿勒颇、摩苏尔与迪亚巴克尔。', src='enwiki;' + TRID)
ev('Battle of Mosul (1093)', '摩苏尔之战（1093年）', 'evt.battle', 1093, 1093, [(UQA, 'affected', ''), (SSY, 'party', '')],
   'Tutush defeated and killed Ibrahim ibn Quraysh outside Mosul and installed Ali ibn Muslim and his mother.', '突突什于摩苏尔城外败杀易卜拉欣·本·古莱什，立阿里·本·穆斯林及其母。', place_id='place.mosul')
ev('Death of Tutush and division of Syria', '突突什之死与叙利亚之分裂', 'evt.partition' if A6 else 'evt.succession', 1095, 1095, [(SSY, 'party', 'phase'), (SDA, 'party', 'start')],
   'Tutush fell near Ray; Ridwan took the throne at Aleppo and Duqaq slipped away to Damascus and founded a melikate Ridwan never recognised (TDV).', '突突什战死于雷伊附近；里德万于阿勒颇即位，杜卡克潜往大马士革另建里德万始终不承认之王国（土耳其宗教基金会伊斯兰百科全书）。', src='enwiki;' + TRID)
ev('Kerbogha takes Mosul', '克尔博加取摩苏尔', 'evt.siege', 1096, 1096, [(UQA, 'affected', 'end'), (SEL, 'party', '')],
   'After a long siege the Turkish commander Kerbogha took Mosul and became its amir; Ali ibn Muslim fled to the Mazyadids.', '经长围后突厥将领克尔博加取摩苏尔为其埃米尔；阿里·本·穆斯林逃奔马兹亚德家。', src='enwiki;' + TUKA, place_id='place.mosul')
ev('Toghtekin takes power at Damascus', '图格特金于大马士革掌权', 'evt.coup', 1104, 1104, [(BUR, 'party', 'start'), (SDA if A6 else SSY, 'affected', 'end' if A6 else '')],
   'On Duqaq\'s death his atabeg Toghtekin ruled for the infant Tutush II and then Irtash, and on Tutush II\'s death in his own name.', '杜卡克卒，其阿塔伯克图格特金先为幼主突突什二世、后为伊尔塔什执政，突突什二世死后以己名统治。', src='enwiki;' + TTUG, place_id='place.damascus')
ev('Death of Sadaqa I', '萨达卡一世之死', 'evt.battle', 1108, 1108, [(MAZ, 'affected', ''), (SEL, 'party', '')],
   'The sultan Muhammad Tapar marched against his over-mighty vassal; Sadaqa ibn Mansur was defeated and killed.', '苏丹穆罕默德·塔帕尔征讨其强横之附庸；萨达卡·本·曼苏尔兵败被杀。')
ev('Fall of Tripoli (1109)', '的黎波里陷落（1109年）', 'evt.siege', 1109, 1109, [(AMM, 'affected', 'end'), (TRI, 'party', '')],
   'After a siege of years the Crusaders took Tripoli (July 1109), which the townspeople had handed to a Fatimid governor; Tancred took Jableh.', '经数年之围十字军取的黎波里（1109年7月），城民先已以之交法蒂玛总督；坦克雷德取杰卜莱。', src='enwiki;' + TAMM, place_id='place.tripoli')
ev('Zangi appointed atabeg of Mosul', '赞吉受任摩苏尔阿塔伯克', 'evt.succession', 1127, 1127, [(ZEN, 'party', 'start'), (SEL, 'party', '')],
   'The sultan Mahmud II named Zangi atabeg of Mosul for his son Alp Arslan; Zangi took Mosul and Jazirat ibn Umar by force.', '苏丹马哈茂德二世任赞吉为其子阿尔普·阿尔斯兰之摩苏尔阿塔伯克；赞吉以武力取摩苏尔与伊本·欧麦尔岛。', src='enwiki;' + BZAN, place_id='place.mosul')
ev('Siege of Edessa (1144)', '埃德萨之围（1144年）', 'evt.siege', 1144, 1144, [(ZEN, 'party', ''), ('P00499', 'affected', '')],
   'Zangi took Edessa from the Crusaders (24 December 1144), the first Crusader state to fall.', '赞吉自十字军手中取埃德萨（1144年12月24日），为首个陷落之十字军国家。', place_id='place.edessa')
ev('Murder of Zangi and partition of his realm', '赞吉遇刺与其国之分割', 'evt.partition', 1146, 1146, [(ZEN, 'affected', 'end'), (ZMO, 'party', 'start'), (ZSY, 'party', 'start')],
   'Zangi was murdered at Qal\'at Ja\'bar; Sayf al-Din Ghazi I took Mosul and Nur al-Din Aleppo, the Khabur river as the border (TDV).', '赞吉于贾巴尔堡遇刺；赛义夫丁·加齐一世得摩苏尔，努尔丁得阿勒颇，以哈布尔河为界（土耳其宗教基金会伊斯兰百科全书）。', src='enwiki;' + BZAN + ';' + TZEN)
ev('Siege of Damascus (1148)', '大马士革之围（1148年）', 'evt.siege', 1148, 1148, [(BUR, 'party', ''), ('P00501', 'party', ''), (ZSY, 'party', '')],
   'The Second Crusade besieged Damascus for four days and withdrew as Unur held the city and Nur al-Din\'s army approached.', '第二次十字军围大马士革四日，乌努尔守城、努尔丁之军将至，遂退。', place_id='place.damascus')
ev('Nur al-Din takes Damascus', '努尔丁取大马士革', 'evt.annexation', 1154, 1154, [(BUR, 'affected', 'end'), (ZSY, 'party', 'phase')],
   'Nur al-Din took Damascus with the help of its militia; Mujir al-Din Abaq received Homs.', '努尔丁借城中民兵之助取大马士革；穆吉尔丁·阿巴克得霍姆斯。', place_id='place.damascus')
ev('Shaizar earthquake (1157)', '谢扎尔地震（1157年）', 'evt.natural_disaster', 1157, 1157, [(MUN, 'affected', 'end'), (ZSY, 'party', '')],
   'An earthquake brought down the citadel of Shaizar during a family gathering, killing nearly all the Banu Munqidh; Nur al-Din took the town.', '地震时谢扎尔内城于家族聚会中倒塌，蒙齐德家几乎尽亡；努尔丁取其城。', src='enwiki;' + TMUN, place_id='place.shaizar')
ev('Nur al-Din takes Mosul', '努尔丁取摩苏尔', 'evt.annexation', 1170, 1171, [(ZMO, 'affected', ''), (ZSY, 'party', '')],
   'After Qutb al-Din Mawdud\'s death Nur al-Din took Sinjar and Mosul (January 1171), made Gümüshtekin governor and left Ghazi II the title of emir; Sinjar went to Zengi II.',
   '库特卜丁·毛杜德卒后努尔丁取辛贾尔与摩苏尔（1171年1月），以居米什特金为总督，仅予加齐二世埃米尔之名；辛贾尔归赞吉二世。')
ev('Death of Nur al-Din', '努尔丁之死', 'evt.succession', 1174, 1174, [(ZSY, 'affected', 'phase'), (ZMO, 'party', ''), (ZSI, 'party', 'start')],
   'Nur al-Din died at Damascus (15 May 1174); Ghazi II restored his independence at Mosul, and Saladin took Damascus.', '努尔丁卒于大马士革（1174年5月15日）；加齐二世于摩苏尔恢复自主，萨拉丁取大马士革。')
ev('Saladin takes Aleppo', '萨拉丁取阿勒颇', 'evt.annexation', 1183, 1183, [(ZSY, 'affected', 'end'), (AYY, 'party', ''), (ZSI, 'party', 'phase'), (ZJA, 'party', 'start')],
   'Imad al-Din Zengi II handed Aleppo to Saladin (12 June 1183) for Sinjar, Nisibis, Raqqa and Saruj; Sanjar Shah of Jazirat ibn Umar recognised Saladin.',
   '伊马德丁·赞吉二世以阿勒颇予萨拉丁（1183年6月12日），换辛贾尔、努赛宾、拉卡与萨鲁吉；伊本·欧麦尔岛之桑贾尔沙奉萨拉丁。', place_id='place.aleppo')
ev('Saladin takes Amid', '萨拉丁取阿米德', 'evt.siege', 1183, 1183, [(INA, 'affected', 'end'), (AYY, 'party', '')],
   'Saladin took Amid (9 May 1183) and gave it to the Artuqid Nur al-Din Muhammad, ending the Inalid beylik.', '萨拉丁取阿米德（1183年5月9日），授阿尔图格家之努尔丁·穆罕默德，伊纳勒贝伊国告终。', src='enwiki;' + TINA, place_id='place.amid')
ev('Treaty of Saladin and Mosul', '萨拉丁与摩苏尔之约', 'evt.treaty', 1186, 1186, [(ZMO, 'party', ''), (AYY, 'party', '')],
   'After Saladin\'s second failed siege Izz al-Din Mas\'ud kept Mosul and undertook to send him troops when asked (March 1186).', '萨拉丁再围不克后，伊兹丁·马苏德保摩苏尔，许应召出兵（1186年3月）。')
ev('Saladin grants Erbil to Gökböri', '萨拉丁以埃尔比勒授格克伯里', 'evt.succession', 1190, 1190, [(BEG, 'party', 'start' if A7 else 'phase'), (AYY, 'party', '')],
   'On Zayn al-Din Yusuf\'s death at Acre Saladin gave Erbil and Shahrazur to his brother Gökböri, who entered Erbil in January 1191.', '宰因丁·优素福卒于阿卡，萨拉丁以埃尔比勒与沙赫拉祖尔授其兄格克伯里，后者于1191年1月入埃尔比勒。', src='enwiki;' + TKOK)
ev('Al-Ashraf takes Sinjar', '阿什拉夫取辛贾尔', 'evt.annexation', 1220, 1220, [(ZSI, 'affected', 'end'), (AYY, 'party', '')] if A5 else [(AYY, 'party', '')],
   'The Ayyubid al-Ashraf Musa took Sinjar from the sons of Qutb al-Din Muhammad.', '阿尤布家之阿什拉夫·穆萨自库特卜丁·穆罕默德诸子手中取辛贾尔。', place_id='place.sinjar') if A5 else None
ev('Bequest of Erbil to the caliph', '埃尔比勒遗赠哈里发', 'evt.annexation', 1233, 1233, [(BEG, 'affected', 'end'), (ABR, 'party', '')],
   'Gökböri died without a male heir and willed Erbil to the caliph al-Mustansir, whose officials took it over.', '格克伯里无男嗣而卒，以埃尔比勒遗哈里发穆斯坦绥尔，其官吏接管之。', src='enwiki;' + TKOK, place_id='place.arbela')
ev('Lu\'lu\' takes the title at Mosul', '卢卢于摩苏尔称主', 'evt.coup', 1234, 1234, [(ZMO, 'affected', 'end'), (LUL, 'party', 'start')],
   'After the death of the last Zengid Nasir al-Din Mahmud, whom he probably killed, Badr al-Din Lu\'lu\' minted coins in his own name and was styled al-Malik al-Rahim by the caliph.',
   '末代赞吉家纳赛尔丁·马哈茂德死后（或为其所杀），拜德尔丁·卢卢以己名铸币，哈里发赐号“仁慈之王”。', place_id='place.mosul')
ev('Lu\'lu\' submits to the Mongols', '卢卢降于蒙古', 'evt.treaty', 1243, 1243, [(LUL, 'party', 'phase'), (MON, 'party', '')],
   'After the Mongol victory at Köse Dağ Lu\'lu\' recognised Mongol authority, sparing Mosul; he named Möngke on his coins from 1254.', '蒙古于克塞山获胜后卢卢承认蒙古之权威，摩苏尔得免；1254年起钱币上奉蒙哥。')
ev('Lu\'lu\' annexes Jazirat ibn Umar', '卢卢吞并伊本·欧麦尔岛', 'evt.annexation', 1251, 1251, [(ZJA, 'affected', 'end'), (LUL, 'party', '')],
   'After Mu\'izz al-Din Mahmud\'s death Lu\'lu\' had his son al-Mas\'ud Shahanshah drowned and took Jazirat ibn Umar.', '穆伊兹丁·马哈茂德死后卢卢溺杀其子马苏德·沙汉沙，取伊本·欧麦尔岛。', place_id='place.jazirat_ibn_umar') if A5 else None
d.link_event('E03015', LUL, role='party', source=W)
ev('Siege of Mosul (1261–1262)', '摩苏尔之围（1261—1262年）', 'evt.siege', 1261, 1262, [(LUL, 'affected', 'end'), (ILK, 'party', '')],
   'Al-Salih Isma\'il, who had joined the Mamluks after Ain Jalut, held Mosul for about nine months; Hülegü\'s army took and sacked it and killed him.', '艾因·贾鲁特之战后投奔马穆鲁克之萨利赫·伊斯玛仪守摩苏尔约九月；旭烈兀之军攻破洗劫之并杀之。', place_id='place.mosul')
ev('Submission of the Mazyadids', '马兹亚德家降服', 'evt.annexation', 1150, 1150, [(MAZ, 'affected', 'end'), (SEL, 'party', '')],
   'After quarrels among Dubays II\'s sons the Mazyadids submitted to the sultan Mas\'ud, who gave Hilla to one of his generals (Britannica).', '杜巴伊斯二世诸子相争后马兹亚德家降于苏丹马苏德，后者以希拉授其一将（大英百科全书）。', src=BMAZ, place_id='place.hillah')
if not A8:
    ev('Jarrahid revolt (1011)', '贾拉赫家之叛（1011年）', 'evt.revolt', 1011, 1013, [(JAR, 'party', 'start'), (FAT, 'affected', '')],
       'Mufarrij and Hassan seized Ramla, killed the governor Yarukh and proclaimed the Sharif of Mecca caliph; a Fatimid army drove them out (1013).', '穆法里杰与哈桑据拉姆拉，杀总督亚鲁赫，立麦加谢里夫为哈里发；法蒂玛军逐之（1013年）。', place_id='place.ramla')

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Aleppo under Qarghuya and Bakjur', name_zh='卡尔古亚与巴克朱尔治下之阿勒颇', start=968, end=977, outcome='i5_v1', related_polity_id=ALE, source=W,
            reason_en='Sayf al-Dawla\'s ghulam Qarghuya took Aleppo when Sa\'d al-Dawla left it (968); by the Treaty of Safar (969/70) Aleppo became a Byzantine tributary protectorate '
                      'whose future emirs the emperor would name, Bakjur designated as successor (he deposed Qarghuya in 975); Sa\'d al-Dawla retook the city in 977 (V1) (S198)',
            reason_zh='赛阿德·道拉离阿勒颇时（968年）赛义夫·道拉之古拉姆卡尔古亚据之；依萨法尔条约（969/70年）阿勒颇成为拜占庭之纳贡保护国，其后之埃米尔由皇帝任命，巴克朱尔被定为继承者（975年其废卡尔古亚）；赛阿德·道拉于977年复取其城（V1）（S198）')]
if A8:
    REC.append(dict(name_en='Jarrahid emirate of Palestine', name_zh='巴勒斯坦之贾拉赫家埃米尔国', start=977, end=1041, outcome='i1', related_polity_id=FAT, source=W + ';' + TCER,
                    reason_en='Tested (S184 C143; S198 D8): the Jarrahid chiefs of the Tayy held Ramla as Fatimid governors (977–981) and Palestine as Fatimid iqta\' (pardoned and '
                              'restored by al-Hakim, 1013); their revolts of 1011–1013, with a counter-caliph proclaimed at Ramla, and of 1024–1029 made no lasting state, and they '
                              'moved between the Fatimids and Byzantium (I1) (S198 D8 a)',
                    reason_zh='经检验（S184 C143；S198 D8）：塔伊部之贾拉赫家首领为法蒂玛之拉姆拉总督（977—981年），以法蒂玛采邑领巴勒斯坦（1013年受哈基姆赦免复领）；其1011—1013年之叛（于拉姆拉立对立哈里发）及1024—1029年之叛未成持久之国，'
                              '且往来于法蒂玛王朝与拜占庭之间（I1）（S198 D8 a）'))
if not A5:
    REC += [dict(name_en='Zengid emirate of Sinjar', name_zh='辛贾尔之赞吉家埃米尔国', start=1171, end=1220, outcome='i5_v3', related_polity_id=ZMO, source=W,
                 reason_en='Tested (S198 D5 b): Nur al-Din\'s grant to Imad al-Din Zengi II (1171), an appanage of the house; from 1183 held as Saladin\'s vassal owing military service (S198 D5 b)',
                 reason_zh='经检验（S198 D5 b）：努尔丁授伊马德丁·赞吉二世之封地（1171年），为本家之分封；1183年起为须服兵役之萨拉丁附庸（S198 D5 b）'),
            dict(name_en='Zengid emirate of Jazirat ibn Umar', name_zh='伊本·欧麦尔岛之赞吉家埃米尔国', start=1180, end=1251, outcome='i5_v3', related_polity_id=ZMO, source=W,
                 reason_en='Tested (S198 D5 b): an iqta\' within the emirate of Mosul (1180) that passed to Saladin\'s suzerainty (1183) and later depended on Lu\'lu\'\'s alliance (S198 D5 b)',
                 reason_zh='经检验（S198 D5 b）：摩苏尔埃米尔国内之采邑（1180年），转奉萨拉丁为宗主（1183年），后依卢卢之联盟（S198 D5 b）')]
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to polities in the data (the Buyids, the Fatimids, the Seljuks,
#     the Ayyubids, the Crusader states, the restored caliphate, the Ilkhans); the Artuqid successors of Aleppo (1118) and Amid (1183) are added in B15.

# ------------------------------------------------------------------ 9. relations
d.delete_relation(BUR, ZEN, 'merged_into', '1154', reason='Damascus passed to Nur al-Din\'s Syrian state after the Zengid partition (S198 R4 a)', source=W)
REL = [(MOS, ABB, 'vassal_of', 935 if A1 else 929, 945, 'Recognised for a fixed tribute of 70,000 dinars (935), withheld at times.', '以年贡7万第纳尔受承认（935年），时有扣留。', 'probable'),
       (MOS, BUY, 'vassal_of', 945, 975, 'Tributary to the Buyids when compelled; freed from tribute (975).', '受迫时向布韦希家纳贡；获免贡赋（975年）。', 'probable'),
       (MOS, BUY, 'merged_into', 979, '', 'Adud al-Dawla conquered the Jazira.', '阿杜德·道拉征服杰济拉。', 'certain'),
       (ALE, IKH, 'vassal_of', 945, 946, 'The treaty of 945 recognised Sayf al-Dawla\'s rule of northern Syria.', '945年之约承认赛义夫·道拉统治北叙利亚。', 'disputed'),
       (ALE, BYZ, 'vassal_of', 977, 995, 'Tributary to Byzantium until Basil II released the emirate (995).', '向拜占庭纳贡，至巴西尔二世免之（995年）。', 'probable'),
       (ALE if A3 else LUA, FAT, 'vassal_of', 1004, 1016, 'Lu\'lu\' and Mansur recognised Fatimid suzerainty.', '卢卢与曼苏尔奉法蒂玛为宗主。', 'probable'),
       (ALE if A3 else LUA, FAT, 'merged_into', 1016, '', 'The citadel\'s commander ceded Aleppo to the Fatimids.', '内城守将以阿勒颇让与法蒂玛王朝。', 'certain'),
       (MAR, BYZ, 'vassal_of', 1000, 1025, 'Mumahhid al-Dawla received the rank of magistros and doux from Basil II.', '穆迈希德·道拉受巴西尔二世之“马吉斯特罗斯”与都督之衔。', 'disputed'),
       (MAR, SEL, 'vassal_of', 1056, 1085, 'Nasr al-Dawla acknowledged Tughril.', '纳斯尔·道拉奉图格鲁勒为宗主。', 'probable'),
       (MAR, SEL, 'merged_into', 1085, '', 'Ibn Jahir took Diyar Bakr for Malik-Shah.', '伊本·贾希尔为马利克沙取迪亚尔·巴克尔。', 'certain'),
       (UQA, BUY, 'vassal_of', 996, 1055, 'Invested through the caliph for a tribute rarely paid.', '经哈里发册封，贡赋少纳。', 'disputed'),
       (UQA, SEL, 'vassal_of', 1056, 1089, 'Quraysh and Muslim acknowledged the Seljuk sultans.', '古莱什与穆斯林奉塞尔柱苏丹为宗主。', 'probable'),
       (UQA, SEL, 'merged_into', 1096, '', 'Kerbogha took Mosul as a Seljuk amir.', '克尔博加以塞尔柱埃米尔身份取摩苏尔。', 'probable'),
       (MIR, FAT, 'vassal_of', 1025, 1038, 'Salih paid formal allegiance and was recognised as emir of Aleppo.', '萨利赫名义效忠并受承认为阿勒颇埃米尔。', 'probable'),
       (MIR, BYZ, 'vassal_of', 1042 if A4 else 1048, 1057 if A4 else 1058, 'Thimal requested Byzantine protection and became a vassal of the empire.', '希马勒求拜占庭保护，为帝国之附庸。', 'probable'),
       (MIR, SEL, 'vassal_of', 1070, 1080, 'Mahmud became a Seljuk vassal.', '马哈茂德为塞尔柱附庸。', 'probable'),
       (MIR, UQA, 'merged_into', 1080, '', 'Sabiq ceded Aleppo to Muslim ibn Quraysh.', '萨比克以阿勒颇让与穆斯林·本·古莱什。', 'certain'),
       (BUR, ZSY, 'merged_into', 1154, '', 'Nur al-Din took Damascus.', '努尔丁取大马士革。', 'certain'),
       (ZEN, SEL, 'vassal_of', 1127, 1146, 'Atabeg in the sultan\'s name (nominal suzerainty).', '以苏丹之名为阿塔伯克（名义宗主）。', 'probable'),
       (ZMO, ZEN, 'split_from', 1146, '', 'The partition of Zangi\'s realm.', '赞吉之国之分割。', 'certain'),
       (ZSY, ZEN, 'split_from', 1146, '', 'The partition of Zangi\'s realm.', '赞吉之国之分割。', 'certain'),
       (ZMO, AYY, 'vassal_of', 1186, 1234, 'The treaty of 1186; Ayyubid suzerainty on the coins (1209).', '1186年之约；钱币上奉阿尤布宗主（1209年）。', 'probable'),
       (ZMO, LUL, 'succeeded_by', 1234, '', 'Badr al-Din Lu\'lu\', atabeg of the last Zengids, took the title.', '末代赞吉家之阿塔伯克拜德尔丁·卢卢称主。', 'certain'),
       (ZSY, AYY, 'merged_into', 1183, '', 'Zengi II gave Aleppo to Saladin.', '赞吉二世以阿勒颇予萨拉丁。', 'certain'),
       (SSY, SEL, 'vassal_of', 1097, 1118, 'The khutba for the Seljuk sultan (nominal).', '为塞尔柱苏丹诵呼图白（名义）。', 'disputed'),
       (SSY, ANT, 'vassal_of', 1111, 1113, 'Ridwan paid tribute to Tancred of Antioch.', '里德万向安条克之坦克雷德纳贡。', 'disputed'),
       (MAZ, BUY, 'vassal_of', 961, 1055, 'Military clients of the Buyids with titles and subsidies.', '受称号与津贴之布韦希家军事附庸。', 'probable'),
       (MAZ, SEL, 'vassal_of', 1056, 1150, 'Vassals of the Seljuk sultans, often in revolt.', '塞尔柱苏丹之附庸，屡叛。', 'probable'),
       (MAZ, SEL, 'merged_into', 1150, '', 'The sultan Mas\'ud gave Hilla to one of his generals.', '苏丹马苏德以希拉授其一将。', 'probable'),
       (NUM, BYZ, 'vassal_of', 1032, 1037, 'Shabib paid tribute to the Byzantines.', '沙比卜向拜占庭纳贡。', 'probable'),
       (NUM, FAT, 'vassal_of', 1038, 1060, 'The Fatimid caliph named in the Friday prayer.', '主麻日祈祷奉法蒂玛哈里发之名。', 'probable'),
       (NUM, UQA, 'merged_into', 1081, '', 'Muslim ibn Quraysh took Harran and Saruj.', '穆斯林·本·古莱什取哈兰与萨鲁吉。', 'certain'),
       (MUN, SEL, 'vassal_of', 1086, 1118, 'Nasr\'s homage to Malik-Shah (TDV).', '纳斯尔向马利克沙称臣（土耳其宗教基金会伊斯兰百科全书）。', 'probable'),
       (MUN, ZEN, 'vassal_of', 1127, 1146, 'Sultan ibn Ali accepted Zangi\'s protection.', '苏尔坦·本·阿里受赞吉保护。', 'probable'),
       (MUN, ZSY, 'vassal_of', 1146, 1157, 'Under Nur al-Din\'s authority.', '奉努尔丁之权威。', 'probable'),
       (MUN, ZSY, 'merged_into', 1157, '', 'Nur al-Din took Shaizar after the earthquake.', '地震后努尔丁取谢扎尔。', 'certain'),
       (AMM, TRI, 'merged_into', 1109, '', 'The Crusaders took Tripoli.', '十字军取的黎波里。', 'certain'),
       (BEG, AYY, 'vassal_of', 1190, 1193, 'Saladin\'s grant of Erbil.', '萨拉丁授埃尔比勒。', 'probable'),
       (BEG, ABR, 'merged_into', 1233, '', 'Gökböri willed Erbil to the caliph.', '格克伯里以埃尔比勒遗哈里发。', 'certain'),
       (LUL, AYY, 'vassal_of', 1234, 1243, 'Lu\'lu\' named his Ayyubid overlords on his coins.', '卢卢于钱币上奉其阿尤布宗主。', 'probable'),
       (LUL, MON, 'vassal_of', 1243, 1260, 'Mongol overlordship after Köse Dağ; Möngke on the coins (1254).', '克塞山之战后奉蒙古为宗主；钱币上奉蒙哥（1254年）。', 'probable'),
       (LUL, ILK, 'vassal_of', 1260, 1261, 'Vassals of Hülegü until Isma\'il\'s revolt.', '至伊斯玛仪起兵前为旭烈兀之附庸。', 'probable'),
       (LUL, ILK, 'merged_into', 1262, '', 'Hülegü\'s army took Mosul.', '旭烈兀之军取摩苏尔。', 'certain')]
if A5:
    REL += [(ZSI, ZMO, 'split_from', 1174, '', 'The appanage of Zengi II, Mawdud\'s eldest son.', '毛杜德长子赞吉二世之封地。', 'probable'),
            (ZSI, AYY, 'vassal_of', 1183, 1220, 'Held as Saladin\'s vassal owing military service.', '为须服兵役之萨拉丁附庸。', 'probable'),
            (ZSI, AYY, 'merged_into', 1220, '', 'Al-Ashraf took Sinjar.', '阿什拉夫取辛贾尔。', 'certain'),
            (ZJA, ZMO, 'split_from', 1183, '', 'The iqta\' of Ghazi II\'s sons became an autonomous principality.', '加齐二世诸子之采邑成为自治公国。', 'probable'),
            (ZJA, AYY, 'vassal_of', 1183, 1250, 'Sanjar Shah recognised Saladin.', '桑贾尔沙奉萨拉丁。', 'probable'),
            (ZJA, LUL, 'merged_into', 1251, '', 'Lu\'lu\' annexed Jazirat ibn Umar.', '卢卢吞并伊本·欧麦尔岛。', 'probable')]
if A6:
    REL += [(SDA, SSY, 'split_from', 1095, '', 'Duqaq\'s breakaway from Ridwan.', '杜卡克脱离里德万。', 'certain'),
            (SDA, BUR, 'succeeded_by', 1104, '', 'Toghtekin took power at Damascus.', '图格特金于大马士革掌权。', 'certain')]
else:
    REL.append((SSY, BUR, 'succeeded_by', 1104, '', 'Toghtekin took power at Damascus.', '图格特金于大马士革掌权。', 'certain'))
if not A3:
    REL.append((LUA, ALE, 'succeeded_by', '', '', 'Lu\'lu\', the Hamdanid regent, took Aleppo in his own name (1004).', '哈姆丹家之摄政卢卢以己名据阿勒颇（1004年）。', 'certain'))
    REL[-1] = (ALE, LUA, 'succeeded_by', 1004, '', 'Lu\'lu\', the Hamdanid regent, took Aleppo in his own name.', '哈姆丹家之摄政卢卢以己名据阿勒颇。', 'certain')
if not A8:
    REL.append((JAR, FAT, 'vassal_of', 1024, 1029, 'Hassan held his lands as Fatimid iqta\' while in revolt.', '哈桑于叛乱期间仍以法蒂玛采邑领其地。', 'disputed'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
HN = ('Snapshots 936–1259 (0.8–1,101.5 thousand km²) named "Hamdanid Emirates" (Wikipedia "Hamdanid dynasty"), one polygon for both emirates; only the snapshots to 1004 are Hamdanid, '
      'the later ones a different entity under the same name (S184 C137) ', '快照936—1259年（0.08万至110.15万平方公里），名为“Hamdanid Emirates”（维基“Hamdanid dynasty”），两埃米尔国合一多边形；仅1004年以前之快照属哈姆丹家，此后为同名之他实体（S184 C137）')
CW(MOS, 'Hamdanid Emirates', 'part', 'Q837187', HN[0] + '(date_check: the data has the Mosul emirate ' + ('935–979' if A1 else '929–979') + ')', HN[1] + '（date_check：本数据之摩苏尔埃米尔国为' + ('935—979年' if A1 else '929—979年') + '）')
CW(ALE, 'Hamdanid Emirates', 'part', 'Q837187', HN[0] + '(date_check: the data has the Aleppo emirate 944–' + ('1016' if A3 else '1004') + ')', HN[1] + '（date_check：本数据之阿勒颇埃米尔国为944—' + ('1016' if A3 else '1004') + '年）')
ZN = ('Snapshots 1139–1259 (108.7–1,162.9 thousand km²) named "Zengid dynasty", one entity for the whole house (Egypt included 1169–1176; the 1202–1259 polygon is Mosul, the Lu\'lu\'ids '
      'after 1234) ', '快照1139—1259年（10.87万至116.29万平方公里），名为“Zengid dynasty”，全家族为一实体（1169—1176年含埃及；1202—1259年之多边形为摩苏尔，1234年后属卢卢家）')
CW(ZEN, 'Zengid dynasty', 'part', 'Q189545', ZN[0] + '(date_check: Cliopatria starts at 1139; the data has Zangi\'s realm 1127–1146)', ZN[1] + '（date_check：Cliopatria始于1139年；本数据之赞吉之国为1127—1146年）')
CW(ZMO, 'Zengid dynasty', 'part', 'Q189545', ZN[0] + '(the part east of the Khabur; the data has the Mosul line 1146–1170 and 1174–1234)', ZN[1] + '（哈布尔河以东部分；本数据之摩苏尔一系为1146—1170与1174—1234年）')
CW(ZSY, 'Zengid dynasty', 'part', 'Q189545', ZN[0] + '(the part west of the Khabur; the data has the Syrian line 1146–1183)', ZN[1] + '（哈布尔河以西部分；本数据之叙利亚一系为1146—1183年）')
CW(LUL, 'Zengid dynasty', 'part', 'Q189545', ZN[0] + '(date_check: the snapshots 1236–1259 are Lu\'lu\'\'s Mosul, 1234–1262 in the data)', ZN[1] + '（date_check：1236—1259年之快照为卢卢之摩苏尔，本数据为1234—1262年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); the S196 amirates (Shaddadids, Annazids), the Buyids and the Tahirids for regional dynasties of the period.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOC = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Arabic-Islamic tradition.', '阿拉伯伊斯兰传统中之一般成就。')
GC = g('C', 'Rule through the house, its household troops and tribal allies.', '经家族、扈从与部落盟友统治。')
GT = g('C', 'Tribal rule with little regular administration.', '部落统治，常规行政薄弱。')
SC = g('C', 'Ordinary for the medieval Near East.', '中世纪近东之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
JAZ = g('B', 'The grain lands of the Jazira and Mosul\'s trade.', '杰济拉之粮田与摩苏尔之贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
MOSUL_ART = g('B', 'Mosul\'s inlaid metalwork and book painting.', '摩苏尔之错金银器与书籍绘画。')
RT = {}
RT[MOS] = [CC(JAZ, g('B', 'Took Baghdad and the regency (942); subdued the Jazira.', '取巴格达与摄政（942年）；平定杰济拉。'), CU, TC,
              g('C', 'Rudimentary administration; family rivalries.', '行政粗陋；家族争衡。'), SC),
           CC(JAZ, g('C', 'Lost Mosul to the Buyids twice but always returned.', '两失摩苏尔于布韦希家而终复归。'), CU, TC, GC,
              g('C', 'Heavy taxation and land seizures (Ibn Hawqal).', '重税与夺田（伊本·豪卡勒）。')),
           CC(g('B', 'Among the richest rulers of the region; great cash reserves.', '本地区最富之统治者之一；储金甚巨。'), g('C', 'United the Jazira; beat a Byzantine army (973); fell to Adud al-Dawla.', '统一杰济拉；败拜占庭军（973年）；亡于阿杜德·道拉。'), CU, TC, GC, SC)]
RT[ALE] = [CC(g('B', 'Northern Syria\'s trade and the Jaziran lands.', '北叙利亚之贸易与杰济拉诸地。'), g('B', 'The chief opponent of Byzantium, raiding yearly into Anatolia.', '拜占庭之主要对手，年年攻入安纳托利亚。'),
              g('A', 'Al-Mutanabbi, Abu Firas and al-Farabi at court shaped Arabic letters.', '穆太奈比、阿布·菲拉斯与法拉比在廷，影响阿拉伯文学。'), TC,
              g('C', 'Personal rule; revolts of governors and tribes.', '个人统治；总督与部落屡叛。'), SC)]
if A2:
    RT[ALE].append(CC(AGR, g('D', 'Shut out of his capital; lost the western lands to Byzantium.', '被拒于都城外；西部失于拜占庭。'), CU, TC, g('D', 'Rebel ghulams held the capital.', '叛乱古拉姆据都城。'), SC))
RT[ALE].append(CC(AGR, VAS, CU, TC, GC, SC))
if A3:
    RT[ALE].append(CC(AGR, g('C', 'Lu\'lu\' balanced Byzantium and the Fatimids.', '卢卢周旋于拜占庭与法蒂玛王朝之间。'), CU, TC, GC, SC))
RT[MAR] = [CC(AGR, g('C', 'Badh\'s conquests; peace with Basil II.', '巴德之征服；与巴西尔二世议和。'), CU, TC, GC, SC),
           CC(g('B', 'Prosperous towns, trade and bridges in Diyar Bakr.', '迪亚尔·巴克尔城市繁荣，有贸易与桥梁。'), LOC,
              g('B', 'Court poetry, libraries and monuments at Mayyafariqin and Amid.', '马亚法里金与阿米德之宫廷诗歌、图书馆与建筑。'), TC,
              g('C', 'A long stable reign, personal rule.', '长期稳定之个人统治。'), SC)]
RT[UQA] = [CC(AGR, g('C', 'Raids into Iraq; wars with the Buyids and the Khafaja.', '侵入伊拉克；与布韦希家及哈法贾部交战。'), CU, TC, GT, SC),
           CC(AGR, g('B', 'Muslim ibn Quraysh took Aleppo and Harran and pressed his neighbours.', '穆斯林·本·古莱什取阿勒颇与哈兰，压制邻邦。'), CU, TC, GT, SC),
           CC(AGR, g('D', 'Beaten by Tutush; lost Mosul to Kerbogha.', '败于突突什；失摩苏尔于克尔博加。'), CU, TC, g('D', 'Rival princes under Seljuk patrons.', '塞尔柱庇护下之诸王子相争。'), SC)]
RT[MIR] = ([CC(AGR, LOC, CU, TC, GT, SC)] if A4 else []) + [
           CC(g('C', 'Aleppo\'s coinage and trade under the Kilab.', '基拉卜部下阿勒颇之铸币与贸易。'), g('B', 'Routed Romanos III at Azaz (1030).', '于阿扎兹击溃罗曼努斯三世（1030年）。'), CU, TC,
              g('C', 'A vizier, the urban militia and a qadi under a tribal emir.', '部落埃米尔下有维齐尔、城市民兵与法官。'), SC),
           CC(g('B', 'Stability and a building boom in Aleppo (1050s).', '阿勒颇之安定与营建之盛（1050年代）。'), g('C', 'Beat off two Fatimid campaigns.', '击退法蒂玛两次征讨。'), CU, TC, GT, SC),
           CC(AGR, g('D', 'Turkmen bands and family wars; ceded Aleppo.', '土库曼人与家族战争；让出阿勒颇。'), CU, TC, g('D', 'Succession wars and a divided emirate.', '继位之争与分裂之国。'), SC)]
RT[BUR] = [CC(g('B', 'Damascus, a rich trading city.', '大马士革，富庶之商城。'), g('C', 'Fought and treated with the Crusaders.', '与十字军时战时和。'), CU, TC, GC, SC),
           CC(g('B', 'Damascus, a rich trading city.', '大马士革，富庶之商城。'), g('C', 'Held off Zangi and the Second Crusade.', '拒赞吉与第二次十字军。'), CU, TC,
              g('D', 'Three rulers murdered; a regent governed.', '三君被杀；摄政执政。'), SC)]
RT[ZEN] = [CC(JAZ, g('B', 'Took Aleppo, Hama and Edessa (1144); the leading power of the region.', '取阿勒颇、哈马与埃德萨（1144年）；本地区首强。'), CU, TC,
              g('C', 'A military household and appointed governors.', '军事扈从与委任之总督。'), SC)]
RT[ZMO] = [CC(JAZ, LOC, CU, TC, GC, SC),
           CC(JAZ, g('C', 'Held Mosul against Saladin, then his vassal.', '拒萨拉丁而保摩苏尔，后为其附庸。'), MOSUL_ART, TC, GC, SC),
           CC(g('B', 'Mosul a centre of luxury crafts.', '摩苏尔为奢侈工艺中心。'), LOC, MOSUL_ART, TC, g('C', 'A strong regent for child emirs.', '强势摄政辅幼主。'), SC)]
RT[ZSY] = [CC(g('B', 'Aleppo and northern Syria\'s trade.', '阿勒颇与北叙利亚之贸易。'), g('B', 'Defeated Antioch at Inab (1149); took Edessa\'s lands.', '于伊纳卜败安条克（1149年）；取埃德萨诸地。'),
              g('B', 'Madrasas and the Sunni revival.', '经学院与逊尼派复兴。'), TC, g('B', 'Regular taxation and courts of justice under a strong ruler.', '强主下之常规税收与司法院。'), SC),
           CC(g('B', 'Syria united; trade and waqf foundations.', '统一叙利亚；贸易与宗教基金。'), g('A', 'Dominated Syria; campaigns to Egypt and Anatolia.', '称霸叙利亚；远征埃及与安纳托利亚。'),
              g('B', 'Madrasas, the Aqsa minbar and jihad literature.', '经学院、阿克萨讲坛与圣战文献。'), TC, g('B', 'Dar al-adl and a standing administration; personal power.', '公正院与常设行政；依赖个人权威。'),
              g('B', 'Hospitals, madrasas and public works in Damascus and Aleppo.', '大马士革与阿勒颇之医院、经学院与公共工程。')),
           CC(g('C', 'Aleppo alone.', '仅余阿勒颇。'), g('D', 'Lost Damascus and Syria to Saladin.', '失大马士革与叙利亚于萨拉丁。'), CU, TC, g('D', 'Regents and the transfer of Aleppo among cousins.', '摄政与阿勒颇在堂兄弟间转手。'), SC)]
if A5:
    RT[ZSI] = [CC(AGR, LOC, CU, TC, GC, SC), CC(AGR, g('C', 'Saladin\'s vassal; war with Mosul (1204).', '萨拉丁之附庸；与摩苏尔之战（1204年）。'), CU, TC, GC, SC)]
    RT[ZJA] = [CC(AGR, LOC, CU, TC, GC, SC), CC(AGR, LOC, g('C', 'Mosul-style metalwork and the mosque doors.', '摩苏尔风格金属器与清真寺之门。'), TC, GC, SC)]
RT[SSY] = [CC(AGR, g('B', 'Tutush took Mosul and Diyar Bakr and reached Ray.', '突突什取摩苏尔与迪亚巴克尔，进至雷伊。'), CU, TC, GC, SC),
           CC(AGR, g('D', 'Lost lands to the Crusaders and paid them tribute.', '失地于十字军并向其纳贡。'), CU, TC, g('D', 'Fratricide, regents and the Nizaris.', '兄弟相残、摄政与尼扎里派。'), SC)]
if A6:
    RT[SDA] = [CC(g('C', 'Damascus and southern Syria.', '大马士革与南叙利亚。'), LOC, CU, TC, GC, SC)]
RT[MAZ] = [CC(AGR, LOC, CU, TC, GT, SC),
           CC(AGR, g('B', 'Sadaqa and Dubays II fought caliphs and sultans across Iraq.', '萨达卡与杜巴伊斯二世于伊拉克各地与哈里发及苏丹交战。'), g('C', 'Hilla and Dubays II\'s patronage of Arabic poetry.', '希拉与杜巴伊斯二世之阿拉伯诗歌赞助。'), TC, GT, SC)]
RT[NUM] = [CC(AGR, LOC, CU, TC, GT, SC), CC(AGR, LOC, CU, TC, GT, SC)]
RT[MUN] = [CC(AGR, g('C', 'Held Shaizar against the Crusaders (1111).', '拒十字军而保谢扎尔（1111年）。'), CU, TC, GC, SC),
           CC(AGR, LOC, CU, TC, GC, SC)]
RT[AMM] = [CC(g('B', 'Tripoli\'s port, trade and fleet.', '的黎波里之港口、贸易与船队。'), LOC, g('B', 'The House of Knowledge and its great library.', '知识之家及其大图书馆。'), TC,
              g('C', 'A family of qadis ruling a city.', '法官世家治一城。'), SC),
           CC(g('B', 'Trade by sea through the siege.', '围城中之海上贸易。'), g('C', 'Held Tripoli for years against the Crusaders.', '拒十字军守的黎波里数年。'),
              g('B', 'The House of Knowledge until the fall.', '知识之家至陷落。'), TC, g('C', 'A family of qadis ruling a city.', '法官世家治一城。'), SC)]
RT[BEG] = ([] if A7 else [CC(AGR, LOC, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, g('C', 'An atabeg ruled for Yusuf.', '阿塔伯克为优素福执政。'), SC)]) + [
           CC(g('B', 'Erbil a thriving centre with inns and markets.', '埃尔比勒为繁荣中心，有旅店与市集。'), LOC,
              g('B', 'Sunni learning, the public Mawlid and court historians.', '逊尼派学术、公开圣纪与宫廷史家。'), TC, GC,
              g('B', 'Houses for the blind, orphans and widows; hospices.', '盲人、孤儿与寡妇之所；客栈。'))]
RT[LUL] = [CC(g('B', 'Mosul a centre of luxury crafts.', '摩苏尔为奢侈工艺中心。'), LOC, MOSUL_ART, TC, GC, SC),
           CC(g('B', 'Mosul\'s crafts under Mongol tribute.', '蒙古贡赋下之摩苏尔工艺。'), g('D', 'Mongol vassal; destroyed in 1262.', '蒙古附庸；1262年覆灭。'), MOSUL_ART, TC, GC, SC)]
RT[INA] = [CC(AGR, LOC, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, g('C', 'Viziers ruled for the bey.', '维齐尔为贝伊执政。'), SC)]
if not A3:
    RT[LUA] = [CC(AGR, g('C', 'Lu\'lu\' balanced Byzantium and the Fatimids.', '卢卢周旋于拜占庭与法蒂玛王朝之间。'), CU, TC, GC, SC)]
if not A8:
    RT[JAR] = [CC(AGR, g('C', 'Seized Palestine; bought off by the caliph.', '据巴勒斯坦；为哈里发收买。'), CU, TC, GT, SC),
               CC(AGR, g('C', 'The tribal alliance held Palestine until al-Uqhuwana.', '部落联盟据巴勒斯坦至乌胡瓦纳之战。'), CU, TC, GT, SC)]
RSRC = {MOS: 'enwiki;' + TNAS, ALE: W, MAR: W, UQA: 'enwiki;' + TUKA, MIR: 'enwiki;' + TMIR, BUR: 'enwiki;' + TTUG, ZEN: 'enwiki;' + BZAN, ZMO: 'enwiki;' + BZAN, ZSY: 'enwiki;' + BZAN,
        SSY: 'enwiki;' + TRID, MAZ: 'enwiki;' + BMAZ, NUM: W, MUN: 'enwiki;' + TMUN, AMM: 'enwiki;' + TAMM, BEG: 'enwiki;' + TKOK, LUL: W, INA: 'enwiki;' + TINA}
for k_, v_ in ((ZSI, W), (ZJA, W), (SDA, 'enwiki;' + TDUK), (LUA, W), (JAR, W)):
    if k_:
        RSRC[k_] = v_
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
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
