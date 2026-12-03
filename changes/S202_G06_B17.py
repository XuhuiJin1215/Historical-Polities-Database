"""S202 — S3-G06-B17: Iran under the atabegs and the Ilkhanate; Sistan (1030–1597). The Nizari state of Alamut, the Nasrid and Mihrabanid maliks of
Sistan, the Hazaraspids and Khorshidis of Lorestan, the Eldiguzids, the atabegs of Yazd, the Salghurids of Fars, the Qutlugh-Khanids of Kerman, the third
Bavandid line and the Ilkhanate re-phased; the Ahmadilis of Maragha (S184 C169) and the Shabankara (C147) added; the Sistan maliks after 1537 (C210) tested.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S202-G06-B17.md. Template: changes/S201_G06_B16.py.
West Asia Rules R1–R8 (standards v1.51; R4 a family confederations; R5 a Kurdish emirates). Mongol-era vassals: S30 / v1.21 (the Rus model).
Batch size: 43 phases (W1 guide about 45); about 170 ruler rows researched.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Start of the Ilkhanate (P00598): 'a' 1260 (Möngke's death and the Toluid civil war; nominal start 1256) | 'b' 1256 (Hülegü's arrival and Alamut).
  D2 Start of the Eldiguzids (P00524): 'a' c. 1146 (Eldiguz "virtually independent" in Azerbaijan; nominal start 1136) | 'b' 1136 (the grant of Arran).
  D3 Start of the Hazaraspids (P00508): 'a' c. 1155 (Iranica: Abu Tahir independent of the Salghurid Sonqor) | 'b' 1115 (enwiki, the legacy year).
  D4 End of the atabegs of Yazd (P00529): 'a' 1297 (Ghazan expelled Yusuf Shah; nominal end 1319) | 'b' a gap 1297–1315 and a second span 1315–1319.
  D5 The Ahmadilis of Maragha (C169): 'a' added c. 1122–1225 (Ru'in Dez after 1209) | 'b' added c. 1122–1209 (Ru'in Dez in the note).
  D6 The Shabankara (C147): 'a' added 1062–1355 (one span; disputed) | 'b' recorded i5_v1 (chiefs under the governors of Fars; Fadluya's Fars in the note).

Run from the repo root:  python changes/S202_G06_B17.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S202')
HAZ, ELD, YAZ, SAL, NIZ, KHO, QKH, BAV2, ILK, NAS, MIH = (
    'P00508', 'P00524', 'P00529', 'P00531', 'P00496', 'P00543', 'P00571', 'P01406', 'P00598', 'P00468', 'P00583')
LEGA = [NIZ, NAS, HAZ, ELD, YAZ, SAL, KHO, QKH, MIH, BAV2, ILK]
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
SEL, KHW, MON, MUZ, INJ, JAL, TIM, SAF, GHU, GHA, ABB, BAV, KSEL, KART, GEO, SHI, MAM, GH, BUY, AFR, OTT, QK, SAFF = (
    'P00471', 'P00492', 'P00561', 'P00629', 'P00635', 'P00638', 'P00666', 'P00761', 'P00323', 'P00433', 'P01402', 'P00282', 'P01924', 'P00586',
    'P00445', 'P00353', 'P00590', 'P00573', 'P00406', 'P00652', 'P00621', 'P00515', 'P00350')
TAG = ('S3-G06-B17 (S202): ', 'S3-G06-B17（S202）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

IADH, ILOR, IFAR, IABK, IMAR, IYAZ, BNYZ, IILK, BILK, IHUL, IFAZ, ISIS, IABF, BSAF, BELD, BSAL, BNIZ, BBAV, KLUR = (
    'iranica_atabakan_adarbayjan', 'iranica_atabakan_lorestan', 'iranica_atabakan_fars', 'iranica_abes_khatun', 'iranica_atabakan_maraga',
    'iranica_atabakan_yazd', 'bosworth_nid_yazd', 'iranica_ilkhanids', 'britannica_ilkhanid', 'iranica_hulagu', 'iranica_fazluya', 'iranica_sistan',
    'iranica_abul_fazl_taj_al_din', 'bosworth_saffarids_maliks', 'britannica_eldeguzid', 'britannica_salghurid', 'britannica_nizari', 'britannica_bavand',
    'kure_lur_kucek')
for args in [
        (IADH, 'K. A. Luther, "Atābakān-e Āḏarbāyjān", Encyclopaedia Iranica II/8 (1987), online edition (read through a summary of the page)', 'https://www.iranicaonline.org/?p=6136', DATE,
         'Read through a summary of the page: the Ildegozids ruled parts of Arran and Azarbaijan from about 530/1135-36 to 622/1225; local rulers in the first and third '
         'phases and "Great Atabaks" of the Saljuq sultans of Persian Iraq in the middle phase (555/1160 to 587/1191); Ildegoz struck coins only in the name of Sanjar; '
         'after Solaymanshah\'s death (555/1160) the amirs invited him to install Arslanshah at Hamadan; relations with neighbours "probably quite loose"; Maragha never '
         'under his control; Abu Bakr took Maragha in 604/1207-08; Uzbek accepted Khwarazmian overlordship in 614/1217-18; Jalal al-Din seized the lands in 622/1225.'),
        (ILOR, 'B. Spuler, "Atābakān-e Lorestān", Encyclopaedia Iranica II/8 (1987), online edition (read through a summary of the page)', 'https://www.iranicaonline.org/?p=6138', DATE,
         'Read through a summary of the page: the atabaks of Great Lorestan ruled from about 550/1155 until 827/1424 with their seat at Idaj; Abu Taher b. Mohammad, given '
         'Kuhgiluya by the Salghurid Sonqor, became independent of him around 550/1155; Malek Hazarasp succeeded in 600/1203-04; Yusofshah I was confirmed by Abaqa; '
         'Ghazan executed Afrasiab I (26 October 1296); Malek Pir Ahmad was taken to Samarkand (1395-96) and restored; Shahrokh ended the dynasty (1424). The atabaks '
         'of Little Lorestan (Khorshidi, Jangrui tribe) ruled from about 580/1184 to 1006/1597 at Khorramabad; Abaqa installed and executed Taj al-Din (677/1278-79); '
         'Gaykhatu deposed the co-rulers (692/1293); Timur invaded (788/1386); Shahverdi was executed in 1006/1597-98.'),
        (IFAR, 'B. Spuler, "Atābakān-e Fārs", Encyclopaedia Iranica II/8 (1987) (read through search extracts)', 'https://www.iranicaonline.org/?p=6137', DATE,
         'Read through search extracts: princes of the Salghurid dynasty who ruled Fars in the 6th/12th and 7th/13th centuries, initially with the status of atabak; '
         'Sa\'d conquered part of Kerman province; the throne of Fars was given to the princess Abesh Khatun (12 Safar 663/4 December 1264), married in 671/1272.'),
        (IABK, 'B. Spuler, "Ābeš Ḵātūn", Encyclopaedia Iranica I/2 (1982) (read through search extracts)', 'https://www.iranicaonline.org/?p=4605', DATE,
         'Read through search extracts: Salghurid ruler of Fars (663-85/1263-84); Möngke Temür, fourth son of Hülegü, ruled Fars in her name from then on; her name was '
         'mentioned in the khutba and on coins; in late 1284 efforts were made in Fars towards separation from the Il-khans.'),
        (IMAR, 'K. A. Luther, "Atābakān-e Marāḡa", Encyclopaedia Iranica II/8 (1987) (read through search extracts)', 'https://iranicaonline.org/articles/atabakan-e-maraga', DATE,
         'Read through search extracts: a family of local rulers of Maragha who ruled from the early 6th/12th century until 605/1208-09 in Maragha itself and in Ru\'in '
         'Dez for some years after the Mongol conquest; Aq Sonqor Ahmadili (ca. 516/1122-1123 to 528/1133-1134) the first who can be called an atabak of Maragha and '
         'the clear founder of the line; murdered by Assassins at Hamadan (1134).'),
        (IYAZ, 'S. C. Fairbanks, "Atābakān-e Yazd", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/articles/atabakan-e-yazd', DATE,
         'Read through search extracts: a dynasty which governed Yazd in the 6th/12th century, most of them tributaries to the Saljuqs and the Il-khans; the local '
         'historians name Yusof Shah as the last atabak and narrate his disobedience against Ghazan; he fled to Sistan before Mohammad Idaji\'s army.'),
        (BNYZ, 'C. E. Bosworth, The New Islamic Dynasties (1996), no. 104 "The Atabegs of Yazd" (read through a search extract of a copy)',
         'https://erenow.org/postclassical/new-islamic-dynasties-chronological-genealogical-manual/105.php', DATE,
         'Read through a search extract: c. 536-696/c. 1141-1297; Sam b. Wardanruz c. 1141, Langar 1188 (in his father\'s lifetime), Wardanruz 1207, Isfahsalar 1219, '
         'Mahmud Shah 1229, Salghur Shah 1241, Togha(n) Shah 1252, Ala al-Dawla 1272, Yusuf Shah 1275, Mongol conquest 1297; Hajji Shah c. 1315-18, overthrown by local '
         'rivals; Muzaffarid governor 1319; Sanjar appointed Sam atabeg to the daughters of the last Kakuyid, Garshasp II.'),
        (IILK, 'R. Amitai, "Il-khanids i. Dynastic history", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/?p=9313', DATE,
         'Read through search extracts: "Il-khanids, the Mongol dynasty in Persia and the surrounding countries, from about 1260 until about 1335"; by 1256 Hülegü had '
         'all but eliminated the Ismailis as an independent force and moved to Azarbaijan, which became the centre of the Il-khanid state; the title il-khan was applied '
         'to Hülegü around 1260.'),
        (BILK, 'Encyclopaedia Britannica, "Il-Khanid dynasty" (read through search extracts)', 'https://www.britannica.com/topic/Il-Khanid-dynasty', DATE,
         'Read through search extracts: a Mongol dynasty that ruled in Iran from 1256 to 1335; il-khan is Persian for "subordinate khan".'),
        (IHUL, 'Encyclopaedia Iranica, "Hulagu Khan" (read through a search extract)', 'https://iranicaonline.org/articles/hulagu-khan', DATE,
         'Read through a search extract: in the first months of 1256 Hülegü subdued most of the Ismaili fortresses in Kuhestan and south of the Caspian, culminating in '
         'the capture of Alamut on 29 Shawwal 654/19 November 1256.'),
        (IFAZ, 'A. Mardukh, "Fażlūya, Amir Abu\'l-ʿAbbās Fażl", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/?p=9422', DATE,
         'Read through search extracts: chief of the Shabankara Kurds in Fars, founder of the line of Shabankara rulers in Fars, which lasted intermittently from '
         '421/1030 to 756/1355; Alp Arslan left the government of Fars to him for a tribute; by 447/1055 he had brought all Fars under his control; after his death '
         '(470/1078) Malekshah gained full control of Fars.'),
        (ISIS, 'C. E. Bosworth, "Sistān ii. In the Islamic period", Encyclopaedia Iranica (read through search extracts)', 'https://www.iranicaonline.org/articles/sistan', DATE,
         'Read through search extracts: the maliks\' authority in Sistan was frequently squeezed by stronger outside powers like the Karts of Herat, the Timurids and '
         'the Shaybanids, but survived into the Safavid period, after which the province came under the rule of wakils for the Shahs.'),
        (IABF, 'C. E. Bosworth, "Abu\'l-Fażl Tāj-al-dīn", Encyclopaedia Iranica I/3 (1983) (read through a search extract)', 'https://www.iranicaonline.org/?p=4719', DATE,
         'Read through a search extract: amir of the later Saffarids, called by Juzjani the maleks of Nimruz and Sejestan; Sistan had passed under Saljuq suzerainty in '
         'the middle of the 5th/11th century, and the amir was a loyal tributary of Sanjar, sending contingents for the Saljuq campaigns.'),
        (BSAF, 'C. E. Bosworth, The History of the Saffarids of Sistan and the Maliks of Nimruz (247/861 to 949/1542-3) (1994) (contents and reviews read)',
         'https://www.mazdapublishers.com/book/the-history-of-the-saffarids-of-sistan-and-the-maliks-of-nimruz-247-861-to-949-1542-3', DATE,
         'Read: the table of contents (chapter VIII, "Sistan under outside domination, and the emergence of the third line of rulers in Sistan, or the Nasrids '
         '(421-622/1030-1225)") and R. M. Savory\'s review (independent and sometimes vassal rulers of Sistan until its incorporation into the Safavid empire after 1510).'),
        (BELD, 'Encyclopaedia Britannica, "Eldegüzid dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Eldeguzid-dynasty', DATE,
         'Read through a search extract: Eldegüzid dynasty (1137-1225), Iranian atabeg dynasty of Turkish origin in Azerbaijan and Arran; in 1137 Mas\'ud I appointed '
         'Eldegüz ruler of Arran and Azerbaijan; in 1161 he was made atabeg of his stepson Arslan; the Eldegüzids held Azerbaijan until 1225, when Jalal al-Din took over.'),
        (BSAL, 'Encyclopaedia Britannica, "Salghurid dynasty" (read through search extracts)', 'https://www.britannica.com/topic/Salghurid-dynasty', DATE,
         'Read through search extracts: founded by Muzaffar al-Din Sonqur (reigned 1148-61), who expelled the local atabeg Boz-Aba; Zangi (1161-c. 1175) confirmed by '
         'Arslan b. Toghril; with the decline of Seljuq power the Salghurids enjoyed virtual autonomy; after Mengü Temür\'s death (1282) the Il-Khanids assumed direct '
         'control of Fars; Abish Khatun died in captivity at Tabriz (1286).'),
        (BNIZ, 'Encyclopaedia Britannica, "Nizārī Ismāʿīliyyah" (read through search extracts)', 'https://www.britannica.com/topic/Nizari-Ismailiyyah', DATE,
         'Read through search extracts: Nizari power came to an end as the Mongols under Hülegü captured the Nizari castles in Iran one by one until in 1256 Alamut itself '
         'fell; the Syrian branch was destroyed by Baybars in 1271-73.'),
        (BBAV, 'Encyclopaedia Britannica, "Bāvand dynasty" (read through a search extract)', 'https://www.britannica.com/topic/Bavand-dynasty', DATE,
         'Read through a search extract: three lines, the Ka\'usiyeh (665-c. 1006), the Espahbadiyeh (1074-1210) and the Kinkhvariyeh (c. 1238-1349); sometimes '
         'independent and at other times vassals.'),
        (KLUR, 'R. Kurtuluş, "Lur-ı Küçek", KÜRE Ansiklopedi (İslam Ansiklopedisi category board, 2024) (read through a summary of the page)',
         'https://kureansiklopedi.com/tr/detay/lur-i-kucek', DATE,
         'Read through a summary of the page: the emirate ruled 580/1184 to 1006/1597; Shuja al-Din Khurshid took full control in 1184 and died 621/1224; Badr al-Din '
         'Mas\'ud 1242-1258; Abaqa appointed and executed Taj al-Din (1278-79); Dawlat Khatun the first woman to lead it (716/1316 or 720/1320); Izz al-Din Husayn ruled '
         'fourteen years under Abu Sa\'id\'s decree; Shuja al-Din Mahmud killed 750/1349; Izz al-Din killed 806/1403-04; Sidi Ahmad took power after Timur\'s death '
         '(807/1405); the emirs of the Safavid period acted as Safavid governors of Luristan; Shah Abbas killed Shahverdi (1006/1597-98).')]:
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
        ('place.nakhchivan', 'Nakhchivan', '纳希切万', 'Nakhchivan', '纳希切万', 'AZE', '39.21611111', '45.41055556', 'Q230104',
         'Seat of Eldiguz and burial place of the Eldiguzid atabegs (mausoleum of Momine Khatun, 1186)', '埃尔迪居兹之驻地与埃尔迪居兹诸阿塔贝格之葬地（莫米内可敦陵，1186年）'),
        ('place.soltaniyeh', 'Soltaniyeh', '苏丹尼耶', 'Soltaniyeh', '苏丹尼耶', 'IRN', '36.43416667', '48.79444444', 'Q4531',
         'Capital of the Ilkhanate from Öljaitü (1306–1335)', '完者都起伊儿汗国之都（1306—1335年）'),
        ('place.ij', 'Ij', '伊杰', 'Ij', '伊杰', 'IRN', '29.01944444', '54.24722222', 'Q2614282',
         'Fortress town of the Shabankara chiefs in eastern Fars (Īg), destroyed by Hülegü (1260)', '法尔斯东部沙班卡拉诸首领之堡城（伊格），为旭烈兀所毁（1260年）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.izeh', '31.82916667', '49.86861111', 'Q430308'), ('place.khorramabad', '33.4875', '48.35611111', 'Q502212')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S202)')

# ------------------------------------------------------------------ 1. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Nizari Ismaili state (P00496)
NI_EN = ('The Nizari Ismaili state of Alamut, a network of mountain castles in Daylam, Rudbar, Qumis and Quhistan (with the Syrian castles, recorded X0719), ruled by '
         'the chief da\'is and from 1164 by the Nizari imams. Starts in 1090, when Hasan-i Sabbah took Alamut (4 September 1090) and the Nizaris broke with the Fatimid '
         'line over Nizar\'s claim (1094); they held off the Seljuks by fortresses and assassination (Nizam al-Mulk, 1092). Hasan II proclaimed the qiyama (1164); his '
         'grandson Hasan III returned to the Sunni sharia and the caliph\'s favour (1210). Ends in 1256, when the imam Rukn al-Din Khurshah surrendered to Hülegü and '
         'Alamut capitulated (Iranica: 19 November 1256; Britannica); Gerdkuh held out until 1270, and the Mongols killed Khurshah (1257). '
         + T_A[0] + '1090 (Ibn al-Athir; the Nizari coins of Alamut, "kursi ad-Daylam").')
NI_ZH = ('阿拉穆特之尼扎里伊斯玛仪国，德莱木、鲁德巴尔、库米斯与库希斯坦诸山堡之网（叙利亚诸堡另作记录X0719），由首席宣教师统治，1164年起由尼扎里诸伊玛目统治。'
         '以1090年为始：时哈桑·萨巴赫取阿拉穆特（1090年9月4日），尼扎里派因尼扎尔继位之争与法蒂玛一系决裂（1094年）；以堡垒与刺杀抵御塞尔柱人（尼扎姆·穆尔克，1092年）。'
         '哈桑二世宣布“复活”（1164年）；其孙哈桑三世重归逊尼教法并得哈里发青睐（1210年）。1256年伊玛目鲁克丁·呼尔沙降于旭烈兀、阿拉穆特投降而终（伊朗百科全书：1256年11月19日；大英百科全书）；'
         '吉尔德库赫坚守至1270年，蒙古人杀呼尔沙（1257年）。' + T_A[1] + '1090年（伊本·艾西尔；阿拉穆特之尼扎里钱币，“德莱木之座”）。')
d.set_polity(NIZ, enwiki='Nizari Ismaili state', wikidata='Q6563843', present_day_codes='IRN', founder_en='Hasan-i Sabbah', founder_zh='哈桑·萨巴赫', source=W)
SPN(NIZ, 1, 'enwiki;' + IHUL + ';' + BNIZ, NI_EN, NI_ZH, start=1090, end=1256, start_precision='exact', end_precision='exact', certainty='certain')
rp(NIZ, [P(1090, 1124, 'Hasan-i Sabbah', '哈桑·萨巴赫',
           'From the taking of Alamut (1090): the Nizari schism (1094), the castles of Rudbar, Quhistan and Shahdiz, the murder of Nizam al-Mulk, the Seljuk sieges, until Hasan\'s death (1124).',
           '自取阿拉穆特（1090年）起：尼扎里分裂（1094年），鲁德巴尔、库希斯坦与沙赫迪兹诸堡，尼扎姆·穆尔克遇刺，塞尔柱之围攻，至哈桑卒（1124年）止。'),
         P(1124, 1162, 'Buzurg-Ummid and his son', '布祖尔格-乌米德及其子',
           'From Buzurg-Ummid\'s succession (1124): Lamasar, the war with Sanjar\'s and Mas\'ud\'s amirs, the murder of the caliph al-Mustarshid (1135), Muhammad b. Buzurg-Ummid, until his death (1162).',
           '自布祖尔格-乌米德继位（1124年）起：拉马萨尔，与桑贾尔及马苏德诸埃米尔之战，哈里发穆斯塔尔希德遇刺（1135年），穆罕默德·本·布祖尔格-乌米德，至其卒（1162年）止。'),
         P(1162, 1210, 'The imams of the qiyama', '“复活”时期之伊玛目',
           'From Hasan II\'s accession (1162): the proclamation of the qiyama (1164), Nur al-Din Muhammad II, the Khwarazmian advance, until Muhammad II\'s death (1210).',
           '自哈桑二世即位（1162年）起：宣布“复活”（1164年），努尔丁·穆罕默德二世，花剌子模之推进，至穆罕默德二世卒（1210年）止。'),
         P(1210, 1256, 'Hasan III and his successors', '哈桑三世及其继者',
           'From Hasan III\'s accession (1210): the return to the sharia and the alliance with the caliph, Muhammad III, the embassies against the Mongols, until Khurshah\'s surrender (1256).',
           '自哈桑三世即位（1210年）起：重归教法与哈里发结盟，穆罕默德三世，抗蒙古之遣使，至呼尔沙投降（1256年）止。')], src='enwiki;' + BNIZ)

# Nasrid maliks of Sistan (P00468)
NA_EN = ('The Nasrid maliks of Sistan (Nimruz), the "third line" of Saffarid descent (Bosworth: 421-622/1030-1225), with their capital at Zaranj. Starts in 1030, when '
         'after Mahmud of Ghazni\'s death Abu\'l-Fadl Nasr emerged as hereditary amir of Sistan under the Ghaznavids (the legacy year 1029 is replaced by Bosworth\'s). '
         'Sistan passed under Seljuk suzerainty in the mid-11th century; the maliks kept their own succession and troops as tributaries of Sanjar (Iranica, Bosworth) and '
         'from 1175 of the Ghurids, then of the Khwarazmshahs: vassals keeping their own house and wars (the Rus model, S30 / v1.21). Taj al-Din Harb (1169–1213) ruled '
         'longest. Ends in 1225, after the Mongol invasion and the succession struggles of Harb\'s sons and grandsons (1221–1225), when the Khwarazmian commander Inaltigin '
         'took Sistan and killed Uthman Shah (Bosworth). Rulers of 1221–1225 overlap in the sources (*disputed*). ' + T_A[0] + '1030 (the Tarikh-i Sistan; Bayhaqi).')
NA_ZH = ('锡斯坦（尼姆鲁兹）之纳斯尔朝马利克，萨法尔家后裔之“第三系”（博斯沃思：伊历421—622年／1030—1225年），都扎兰季。以1030年为始：时伽色尼之马哈茂德卒，'
         '阿布·法德勒·纳斯尔成为伽色尼治下锡斯坦之世袭埃米尔（以博斯沃思之年代代旧数据之1029年）。11世纪中叶锡斯坦归塞尔柱宗主；诸马利克作为桑贾尔之纳贡者保有自身继承与军队（伊朗百科全书，博斯沃思），'
         '1175年起附古尔王朝，继而附花剌子模沙：保有本家与战事之附庸（罗斯模式，S30／v1.21）。塔吉丁·哈尔布（1169—1213年）在位最久。'
         '蒙古入侵与哈尔布诸子孙之继承之争（1221—1225年）后，1225年花剌子模将领伊纳尔提金取锡斯坦、杀奥斯曼沙而终（博斯沃思）。1221—1225年诸统治者于史料中相互重叠（存疑）。'
         + T_A[1] + '1030年（《锡斯坦史》；贝哈基）。')
d.set_polity(NAS, enwiki='Nasrid dynasty (Sistan)', wikidata='Q28169758', present_day_codes='AFG;IRN', founder_en="Abu'l-Fadl Nasr", founder_zh='阿布·法德勒·纳斯尔', source=W)
SPN(NAS, 1, 'enwiki;' + BSAF + ';' + IABF, NA_EN, NA_ZH, start=1030, end=1225, start_precision='circa', end_precision='exact', certainty='probable')
rp(NAS, [P(1030, 1106, 'Nasr I and his sons', '纳斯尔一世及其诸子',
           'From Nasr\'s rise under the Ghaznavids (1030): the Seljuk conquest and suzerainty, Tahir, Abu\'l-Abbas and Khalaf, until Khalaf\'s death (1106).',
           '自纳斯尔于伽色尼治下崛起（1030年）起：塞尔柱之征服与宗主权，塔希尔、阿布·阿巴斯与哈拉夫，至哈拉夫卒（1106年）止。'),
         P(1106, 1169, 'Taj al-Din Nasr II', '塔吉丁·纳斯尔二世',
           'From Nasr II\'s accession (1106): contingents for Sanjar\'s wars, the battle of Saveh (1119), Qatwan (1141), until his death (1169).',
           '自纳斯尔二世即位（1106年）起：为桑贾尔之战事出兵，萨韦之战（1119年），卡特万（1141年），至其卒（1169年）止。'),
         P(1169, 1225, 'Taj al-Din Harb and his heirs', '塔吉丁·哈尔布及其后嗣',
           'From Harb\'s accession (1169): the Ghuzz bands, Ghurid suzerainty (1175), the Khwarazmshahs, the Mongol invasion and the struggles of 1221–1225, until Inaltigin took Sistan (1225).',
           '自哈尔布即位（1169年）起：古兹诸部，古尔宗主权（1175年），花剌子模沙，蒙古入侵与1221—1225年之争，至伊纳尔提金取锡斯坦（1225年）止。')], src='enwiki;' + BSAF)

# Hazaraspids (P00508; D3 a)
HZ_EN = ('The Hazaraspids (Fadluyids), atabegs of Great Lorestan, a Kurdish house with its seat at Idaj (Izeh). Abu Tahir b. Muhammad, a commander of the Salghurid '
         'Sonqor, was given the Kuhgiluya district; starts c. 1155, when he became independent of Sonqor and took the title atabeg (Iranica: about 550/1155; S202 D3 a; '
         'the legacy year 1115 has no support). Malik Hazarasp (from 1203/04) fought the Salghurids, was granted the title by the caliph al-Nasir and helped Jalal al-Din '
         'against the Mongols. Under the Ilkhans the house kept its own succession and wars (Yusuf Shah I added Khuzestan and Golpayegan; Afrasiyab I marched towards the '
         'Gulf, was beaten at Kuhrud and was executed by Ghazan in 1296): vassals on the Rus model (S30 / v1.21). The Sharafnama counts the Fadluyids among the royal '
         'houses (S184 R5). After 1335 they fought the Muzaffarids, who held Idaj for a time; Timur restored Malik Pir Ahmad (1393), held him at Samarkand (1395/96 and '
         '1405–1408/09) and restored him again. Ends in 1424, when Shahrukh expelled Ghiyath al-Din, who had murdered Shah Husayn (Iranica). The ruler dates before '
         '1260 vary between the sources (*disputed*). ' + T_A[0] + 'c. 1155 (Ibn al-Athir; later the Tarikh-i guzida and the Sharafnama).')
HZ_ZH = ('哈扎拉斯普朝（法德卢亚家），大卢尔斯坦之阿塔贝格，库尔德家族，驻伊扎季（伊泽）。阿布·塔希尔·本·穆罕默德为萨鲁尔家松库尔之将，受封库吉卢亚地区；'
         '约1155年脱离松库尔独立并称阿塔贝格，以此为始（伊朗百科全书：约伊历550年／1155年；S202 D3 a；旧数据之1115年无据）。马利克·哈扎拉斯普（1203/04年起）与萨鲁尔家交战，'
         '得哈里发纳西尔授予称号，并助扎兰丁抗蒙古。伊儿汗治下，此家保有自身继承与战事（优素福沙一世增领胡齐斯坦与戈尔帕耶甘；阿弗拉西亚卜一世向海湾进兵，败于库赫鲁德，1296年为合赞所杀）：'
         '罗斯模式之附庸（S30／v1.21）。《谢雷夫书》列法德卢亚家于王族之中（S184 R5）。1335年后与穆扎法尔家交战，后者一度据伊扎季；帖木儿复立马利克·皮尔·艾哈迈德（1393年），'
         '又拘之于撒马尔罕（1395/96年与1405—1408/09年）后再复立之。1424年沙哈鲁逐弑沙·侯赛因之吉亚斯丁而终（伊朗百科全书）。1260年前之统治者年代诸史料互异（存疑）。'
         + T_A[1] + '约1155年（伊本·艾西尔；其后之《选史》与《谢雷夫书》）。')
d.set_polity(HAZ, enwiki='Hazaraspids', wikidata='Q1592066', present_day_codes='IRN', founder_en='Abu Tahir ibn Muhammad', founder_zh='阿布·塔希尔·本·穆罕默德', source=W)
SPN(HAZ, 1, 'enwiki;' + ILOR, HZ_EN, HZ_ZH, start=1155, end=1424, start_precision='circa', end_precision='exact', certainty='probable')
rp(HAZ, [P(1155, 1257, 'The early atabegs', '早期诸阿塔贝格',
           'From Abu Tahir\'s independence (c. 1155): the wars with the Salghurids, the caliph\'s grant of the title, Malik Hazarasp and the Khwarazmians, until Takla\'s accession (1257).',
           '自阿布·塔希尔独立（约1155年）起：与萨鲁尔家之战，哈里发授予称号，马利克·哈扎拉斯普与花剌子模人，至塔克拉即位（1257年）止。'),
         P(1257, 1335, 'Under the Ilkhans', '伊儿汗治下',
           'From Takla\'s accession (1257): Baghdad and Takla\'s execution, Yusuf Shah I\'s gains, Afrasiyab I\'s revolt (1291–1296), Nusrat al-Din Ahmad\'s peace, until Abu Sa\'id\'s death (1335).',
           '自塔克拉即位（1257年）起：巴格达与塔克拉被杀，优素福沙一世之扩张，阿弗拉西亚卜一世之叛（1291—1296年），努斯拉特丁·艾哈迈德之安定，至不赛因卒（1335年）止。'),
         P(1335, 1393, 'Between the Muzaffarids and the Jalayirids', '穆扎法尔家与札剌亦儿家之间',
           'From the end of the Ilkhanate (1335): Shushtar and Basra under Yusuf Shah II, the Muzaffarid wars and the loss of Idaj, Pashang and Pir Ahmad, until Timur restored Pir Ahmad (1393).',
           '自伊儿汗国终结（1335年）起：优素福沙二世治下之舒什塔尔与巴士拉，穆扎法尔之战与失伊扎季，帕尚与皮尔·艾哈迈德，至帖木儿复立皮尔·艾哈迈德（1393年）止。'),
         P(1393, 1424, 'Under the Timurids', '帖木儿治下',
           'From Pir Ahmad\'s restoration (1393): his captivity at Samarkand, Abu Sa\'id and Shah Husayn, until Shahrukh expelled Ghiyath al-Din (1424).',
           '自皮尔·艾哈迈德复位（1393年）起：其被拘于撒马尔罕，阿布·赛义德与沙·侯赛因，至沙哈鲁逐吉亚斯丁（1424年）止。')], src='enwiki;' + ILOR)

# Eldiguzids (P00524; D2 a)
EL_EN = ('The Eldiguzids (Ildegozids), atabegs of Azerbaijan, a house of Qipchaq military-slave origin with its seats at Barda, Nakhchivan, Hamadan and Tabriz. Sultan '
         'Mas\'ud gave Eldiguz Arran as an iqta\' and made him atabeg of the young Arslan-Shah (1136/37). Nominal start: 1136 (the grant of Arran). Starts c. 1146, when '
         'Eldiguz had made himself "virtually independent" ruler of Azerbaijan (Minorsky, enwiki), striking coins only in Sanjar\'s name (Iranica) and intervening in the '
         'succession wars on his own account (S202 D2 a). From 1160 he installed his stepson Arslan-Shah as sultan at Hamadan and ruled the sultanate of Iraq in his name '
         'as "Great Atabak"; that sultanate is the last phase of the Seljuk Empire (P00471), the house\'s hereditary lands this polity. He fought the Georgians (Ani, '
         '1161–1166) and kept loose control of Fars, Kerman and the Shah-Armens (Iranica). Muhammad Jahan Pahlavan (1175–1186) and Qizil Arslan (1186–1191), who killed '
         'or deposed sultans and proclaimed himself sultan, followed; after Toghrul III\'s death (1194) Abu Bakr ruled Azerbaijan and Arran, lost Shamkor to the '
         'Georgians (1195) and took Maragha (1208). Uzbek accepted Khwarazmian overlordship (1217). Ends in 1225, when Jalal al-Din Khwarazmshah took Tabriz (25 July 1225) '
         '(Iranica; Britannica: 1137–1225). ' + T_A[0] + 'c. 1146 (Ibn al-Athir; al-Husayni, Akhbar al-dawla al-saljuqiyya; coins).')
EL_ZH = ('埃尔迪居兹朝（伊尔德古兹家），阿塞拜疆之阿塔贝格，钦察军奴出身之家族，先后驻巴尔达、纳希切万、哈马丹与大不里士。苏丹马苏德以阿兰授埃尔迪居兹为伊克塔，并命其为幼主阿尔斯兰沙之阿塔贝格（1136/37年）。'
         '名义起始：1136年（受封阿兰）。约1146年埃尔迪居兹已成阿塞拜疆“实际独立”之主（米诺尔斯基，英文维基），钱币仅铸桑贾尔之名（伊朗百科全书），并自主介入继承之战，以此为始（S202 D2 a）。'
         '1160年起其立继子阿尔斯兰沙为哈马丹之苏丹，以“大阿塔贝格”之名代治伊拉克苏丹国；该苏丹国为塞尔柱帝国（P00471）之末阶段，此家之世袭领地则为本政权。'
         '其与格鲁吉亚人交战（阿尼，1161—1166年），对法尔斯、克尔曼与沙赫-阿尔门之控制松散（伊朗百科全书）。继之者为穆罕默德·贾汉·帕拉万（1175—1186年）与克孜勒·阿尔斯兰（1186—1191年），后者废杀苏丹并自称苏丹；'
         '图格里勒三世卒（1194年）后，阿布·伯克尔治阿塞拜疆与阿兰，失沙姆科尔于格鲁吉亚人（1195年），取马拉盖（1208年）。乌兹别克奉花剌子模为宗主（1217年）。'
         '1225年花剌子模沙扎兰丁取大不里士（1225年7月25日）而终（伊朗百科全书；大英百科全书：1137—1225年）。' + T_A[1] + '约1146年（伊本·艾西尔；侯赛尼《塞尔柱国史》；钱币）。')
d.set_polity(ELD, enwiki='Eldiguzids', wikidata='Q428400', present_day_codes='IRN;AZE;ARM', founder_en='Shams al-Din Eldiguz', founder_zh='沙姆斯丁·埃尔迪居兹', source=W)
SPN(ELD, 1, 'enwiki;' + IADH + ';' + BELD, EL_EN, EL_ZH, start=1146, end=1225, start_precision='circa', end_precision='exact', certainty='probable')
rp(ELD, [P(1146, 1160, 'Eldiguz in Arran and Azerbaijan', '阿兰与阿塞拜疆之埃尔迪居兹',
           'From Eldiguz\'s independence (c. 1146): Barda and Nakhchivan, the succession wars after Mas\'ud\'s death (1152), the peace with Muhammad (1154), until he installed Arslan-Shah (1160).',
           '自埃尔迪居兹独立（约1146年）起：巴尔达与纳希切万，马苏德卒后之继承之战（1152年），与穆罕默德议和（1154年），至其立阿尔斯兰沙（1160年）止。'),
         P(1160, 1191, 'The Great Atabaks', '大阿塔贝格',
           'From Arslan-Shah\'s installation (1160): the Georgian wars and Ani, Jahan Pahlavan at Hamadan, Qizil Arslan and Tabriz, until Qizil Arslan\'s murder (1191).',
           '自立阿尔斯兰沙（1160年）起：格鲁吉亚之战与阿尼，哈马丹之贾汉·帕拉万，克孜勒·阿尔斯兰与大不里士，至克孜勒·阿尔斯兰遇刺（1191年）止。'),
         P(1191, 1225, 'Abu Bakr and Uzbek', '阿布·伯克尔与乌兹别克',
           'From Qizil Arslan\'s murder (1191): the brothers\' war, Shamkor (1195), Maragha (1208), Uzbek under the Khwarazmshahs and the Mongol raids, until Jalal al-Din took Tabriz (1225).',
           '自克孜勒·阿尔斯兰遇刺（1191年）起：兄弟之争，沙姆科尔（1195年），马拉盖（1208年），花剌子模宗主下之乌兹别克与蒙古劫掠，至扎兰丁取大不里士（1225年）止。')], src='enwiki;' + IADH)

# Atabegs of Yazd (P00529; D4 a)
YA_EN = ('The atabegs of Yazd, a Persian house that succeeded the Kakuyids of Yazd by marriage. Starts c. 1141, when Sanjar appointed Rukn al-Din Sam b. Wardanruz atabeg '
         'to the daughters of the last Kakuyid, Garshasp II (Bosworth; Iranica credits the appointment to Arslan b. Toghrul), and the line kept Yazd by inheritance as '
         'tributaries of the Seljuks, the Khwarazmshahs and the Mongols (Iranica): vassals keeping their own house (the Rus model, S30 / v1.21). Marco Polo found Yazd a '
         'silk-weaving "noble city" (1272). Ends in 1297, when Yusuf Shah defied Ghazan and fled to Sistan before Muhammad Idaji\'s army (S202 D4 a; Bosworth: c. '
         '1141–1297). Nominal end: 1319 (Hajji Shah, son of Yusuf Shah, held Yazd c. 1315–1318 and was overthrown by local rivals; Mubariz al-Din Muhammad became the '
         'Ilkhanid governor). ' + T_A[0] + 'c. 1141 (the local histories of Yazd: Ja\'fari, Ahmad b. Husayn, Bafqi).')
YA_ZH = ('亚兹德之阿塔贝格，以婚姻承亚兹德卡库伊家之波斯家族。约1141年桑贾尔命鲁克丁·萨姆·本·瓦尔丹鲁兹为末代卡库伊人加尔沙斯普二世诸女之阿塔贝格（博斯沃思；伊朗百科全书归此任命于阿尔斯兰·本·图格里勒），'
         '此系世袭亚兹德，先后为塞尔柱、花剌子模沙与蒙古之纳贡者（伊朗百科全书）：保有本家之附庸（罗斯模式，S30／v1.21），以此为始。马可·波罗称亚兹德为织丝之“高贵之城”（1272年）。'
         '1297年优素福沙抗命合赞，于穆罕默德·伊达吉之军前逃往锡斯坦而终（S202 D4 a；博斯沃思：约1141—1297年）。'
         '名义终止：1319年（优素福沙之子哈吉沙约1315—1318年据亚兹德，为当地对手所推翻；穆巴里兹丁·穆罕默德任伊儿汗之总督）。' + T_A[1] + '约1141年（亚兹德地方史：贾法里、艾哈迈德·本·侯赛因、巴夫吉）。')
d.set_polity(YAZ, enwiki='Atabegs of Yazd', wikidata='Q753051', present_day_codes='IRN', founder_en='Sam ibn Wardanruz', founder_zh='萨姆·本·瓦尔丹鲁兹', source=W)
SPN(YAZ, 1, 'enwiki;' + BNYZ + ';' + IYAZ, YA_EN, YA_ZH, start=1141, end=1297, start_precision='circa', end_precision='exact', certainty='probable')
rp(YAZ, [P(1141, 1229, 'Sam and the sons of Langar', '萨姆与兰加尔诸子',
           'From Sam\'s appointment (c. 1141): Langar, Wardanruz and Isfahsalar under the Seljuks and the Khwarazmshahs, until Isfahsalar\'s death (1229).',
           '自萨姆受命（约1141年）起：塞尔柱与花剌子模沙治下之兰加尔、瓦尔丹鲁兹与伊斯法萨拉尔，至伊斯法萨拉尔卒（1229年）止。'),
         P(1229, 1297, 'Under the Mongols', '蒙古治下',
           'From Mahmud Shah\'s accession (1229): tribute to the Mongols and the Ilkhans, Toghan Shah and Marco Polo\'s visit (1272), Yusuf Shah\'s revolt, until his flight (1297).',
           '自马哈茂德沙即位（1229年）起：向蒙古与伊儿汗纳贡，托干沙与马可·波罗来访（1272年），优素福沙之叛，至其出奔（1297年）止。')], src='enwiki;' + BNYZ)

# Salghurids (P00531)
SA_EN = ('The Salghurids, atabegs of Fars, a house of the Salur Oghuz tribe with its capital at Shiraz. Starts in 1148, when Muzaffar al-Din Sonqur expelled the '
         'atabeg Boz-Aba and took Fars amid the revolts against Sultan Mas\'ud (Britannica: reigned 1148–61); Zangi was confirmed by Arslan-Shah and submitted formally to '
         'the Great Atabak (1165; Iranica), and with the decline of the Seljuks the house enjoyed virtual autonomy (Britannica), fighting Kerman, the Hazaraspids and the '
         'Shabankara. Sa\'d I took part of Kerman and acknowledged the Khwarazmshahs; Abu Bakr submitted to the Mongols, kept Fars from invasion, took Bahrain (1235) and '
         'was patron of Sa\'di. Under the Ilkhans the house kept its own succession (the Rus model, S30 / v1.21) until Abish Khatun was set on the throne (1264); her husband '
         'Möngke Temür, son of Hülegü, ruled Fars in her name from 1273 (Iranica). Ends in 1282, when on Möngke Temür\'s death the Ilkhans took direct control of Fars '
         '(Britannica). Nominal end: 1286 (Abish Khatun, still named in the khutba and on coins, died in captivity at Tabriz). ' + T_A[0] + '1148 (Ibn al-Athir; coins).')
SA_ZH = ('萨鲁尔朝，法尔斯之阿塔贝格，萨鲁尔乌古斯部之家族，都设拉子。1148年穆扎法尔丁·松库尔于反苏丹马苏德诸叛乱中逐阿塔贝格博兹-阿巴而取法尔斯，以此为始（大英百科全书：1148—61年在位）；'
         '赞吉得阿尔斯兰沙确认，并正式向大阿塔贝格称臣（1165年；伊朗百科全书），随塞尔柱之衰，此家实际自治（大英百科全书），与克尔曼、哈扎拉斯普家及沙班卡拉交战。'
         '萨德一世取克尔曼之一部并奉花剌子模沙；阿布·伯克尔降附蒙古，保法尔斯免于入侵，取巴林（1235年），为萨迪之赞助人。伊儿汗治下此家保有自身继承（罗斯模式，S30／v1.21），'
         '至阿比什可敦被立（1264年）；其夫旭烈兀之子忙哥帖木儿自1273年以其名义治法尔斯（伊朗百科全书）。1282年忙哥帖木儿卒、伊儿汗直接控制法尔斯而终（大英百科全书）。'
         '名义终止：1286年（呼图白与钱币仍载其名之阿比什可敦卒于大不里士囚中）。' + T_A[1] + '1148年（伊本·艾西尔；钱币）。')
d.set_polity(SAL, enwiki='Salghurids', wikidata='Q1889679', present_day_codes='IRN;BHR', founder_en='Muzaffar al-Din Sonqur', founder_zh='穆扎法尔丁·松库尔', source=W)
SPN(SAL, 1, 'enwiki;' + BSAL + ';' + IFAR + ';' + IABK, SA_EN, SA_ZH, start=1148, end=1282, start_precision='exact', end_precision='exact', certainty='probable')
rp(SAL, [P(1148, 1198, 'Sonqur, Zangi and Tekele', '松库尔、赞吉与泰克勒',
           'From the taking of Fars (1148): the submission to the Great Atabak (1165), Jahan Pahlavan\'s attacks (1179–1180), Toghrul b. Sonqur\'s revolt, until Tekele\'s death (1198).',
           '自取法尔斯（1148年）起：向大阿塔贝格称臣（1165年），贾汉·帕拉万之进攻（1179—1180年），松库尔之子图格里勒之叛，至泰克勒卒（1198年）止。'),
         P(1198, 1260, 'Sa\'d I and Abu Bakr', '萨德一世与阿布·伯克尔',
           'From Sa\'d I\'s accession (1198): Kerman and Sirjan, Isfahan (1203–1204), the Khwarazmshahs, Abu Bakr\'s submission to the Mongols, Bahrain (1235) and Sa\'di, until Abu Bakr\'s death (1260).',
           '自萨德一世即位（1198年）起：克尔曼与锡尔詹，伊斯法罕（1203—1204年），花剌子模沙，阿布·伯克尔降附蒙古，巴林（1235年）与萨迪，至阿布·伯克尔卒（1260年）止。'),
         P(1260, 1282, 'The last Salghurids', '末代萨鲁尔诸主',
           'From Abu Bakr\'s death (1260): the short reigns of 1260–1264, Saljuq Shah\'s revolt, Abish Khatun and Möngke Temür, until Möngke Temür\'s death (1282).',
           '自阿布·伯克尔卒（1260年）起：1260—1264年之短祚诸主，塞尔柱沙之叛，阿比什可敦与忙哥帖木儿，至忙哥帖木儿卒（1282年）止。')], src='enwiki;' + IFAR)

# Khorshidi dynasty (P00543)
KH_EN = ('The Khorshidi dynasty, atabegs of Little Lorestan (Lur-e Kuchek), of the Jangrui tribe, with their seat at Khorramabad. Starts c. 1184, when Shuja al-Din '
         'Khurshid, a shihna of the Turkish lord Husam al-Din Shuhli, made himself independent on Shuhli\'s death and took the title atabeg (Iranica: about 580/1184-85; '
         'KÜRE). Under the Ilkhans the khans chose and executed rulers from the house (Abaqa, 1278; Gaykhatu, 1293; Ghazan, 1296): investiture among the house (S30 / '
         'v1.21). Timur devastated Luristan (1386, 1393) and killed Izz al-Din (1404); his son Sidi Ahmad recovered the lands after Timur\'s death (1405), and Shah Husayn '
         'raided Hamadan and Isfahan. The Sharafnama counts the princes of Little Lur among the royal houses, and under the Safavids the shahs invested members of the house '
         'as governors (valis) of Luristan while the emirs made their own wars and changed sides (Muhammadi\'s submission to Murad III, 1578): S184 R5 a. Ends in 1597, when '
         'Shah Abbas I executed Shahverdi (Iranica 1006/1597-98) and gave Luristan to a governor; the later walis of Pusht-i Kuh claimed descent from the house. Reign '
         'dates between 1224 and 1260 and after 1467 are not given in the sources read. ' + T_A[0] + 'c. 1184 (Ibn al-Athir; the Tarikh-i guzida; the Sharafnama).')
KH_ZH = ('霍尔希德朝，小卢尔斯坦之阿塔贝格，出自詹格鲁伊部，驻霍拉马巴德。约1184年舒贾丁·霍尔希德原为突厥领主侯萨姆丁·舒赫利之执政，于舒赫利卒后自立并称阿塔贝格，以此为始'
         '（伊朗百科全书：约伊历580年／1184—85年；KÜRE百科）。伊儿汗治下诸汗于此家中择立并处死统治者（阿八哈，1278年；海合都，1293年；合赞，1296年）：家族内之册封（S30／v1.21）。'
         '帖木儿蹂躏卢尔斯坦（1386、1393年）并杀伊兹丁（1404年）；其子西迪·艾哈迈德于帖木儿卒后（1405年）收复其地，沙·侯赛因劫掠哈马丹与伊斯法罕。'
         '《谢雷夫书》列小卢尔诸王公于王族之中，萨法维时代诸沙册封此家成员为卢尔斯坦总督（瓦利），而诸埃米尔自行征战、改换阵营（穆罕默迪降于穆拉德三世，1578年）：S184 R5 a。'
         '1597年沙阿拔斯一世处死沙赫韦尔迪（伊朗百科全书：伊历1006年／1597—98年）并以卢尔斯坦授总督而终；后来普什蒂库赫诸瓦利自称此家后裔。1224—1260年间及1467年后之在位年代，所读史料未载。'
         + T_A[1] + '约1184年（伊本·艾西尔；《选史》；《谢雷夫书》）。')
d.set_polity(KHO, enwiki='Khorshidi dynasty', wikidata='Q3674966', present_day_codes='IRN', founder_en='Shuja al-Din Khurshid', founder_zh='舒贾丁·霍尔希德', source=W)
SPN(KHO, 1, 'enwiki;' + ILOR + ';' + KLUR, KH_EN, KH_ZH, start=1184, end=1597, start_precision='circa', end_precision='exact', certainty='probable')
rp(KHO, [P(1184, 1260, 'Khurshid and his heirs', '霍尔希德及其后嗣',
           'From Khurshid\'s independence (c. 1184): the Bayat Turks, the quarrels of his nephews, Husam al-Din Khalil\'s war with Sulayman Shah (1242), Badr al-Din Mas\'ud, until his death (1260).',
           '自霍尔希德独立（约1184年）起：巴亚特突厥人，其诸侄之争，侯萨姆丁·哈利勒与苏莱曼沙之战（1242年），巴德尔丁·马苏德，至其卒（1260年）止。'),
         P(1260, 1350, 'Under the Ilkhans', '伊儿汗治下',
           'From Badr al-Din\'s death (1260): Taj al-Din, the co-rulers, Gaykhatu\'s and Ghazan\'s interventions, Dawlat Khatun and Izz al-Din Husayn, until Shuja al-Din Mahmud\'s murder (1350).',
           '自巴德尔丁卒（1260年）起：塔吉丁，共治诸主，海合都与合赞之干预，道拉特可敦与伊兹丁·侯赛因，至舒贾丁·马哈茂德遇害（1350年）止。'),
         P(1350, 1405, 'Malik Izz al-Din and Timur', '马利克·伊兹丁与帖木儿',
           'From Izz al-Din\'s accession (1350): the Muzaffarid and Jalayirid marriages, Timur\'s invasions (1386, 1393), Izz al-Din\'s exile and execution (1404), until Timur\'s death (1405).',
           '自伊兹丁即位（1350年）起：与穆扎法尔家及札剌亦儿家联姻，帖木儿之入侵（1386、1393年），伊兹丁之流放与被杀（1404年），至帖木儿卒（1405年）止。'),
         P(1405, 1503, 'Sidi Ahmad and Shah Husayn', '西迪·艾哈迈德与沙·侯赛因',
           'From Sidi Ahmad\'s return (1405): Shah Husayn\'s raids on Hamadan and Isfahan and his death at Shahrizor, Shah Rostam, until the Safavid conquest of western Iran (1503).',
           '自西迪·艾哈迈德归来（1405年）起：沙·侯赛因劫掠哈马丹与伊斯法罕并战死于沙赫里佐尔，沙·鲁斯塔姆，至萨法维征服伊朗西部（1503年）止。'),
         P(1503, 1597, 'The valis of Luristan', '卢尔斯坦诸瓦利',
           'From the Safavid conquest (1503): Shah Rostam and Oghur under Ismail I and Tahmasp, Jahangir and Rostam Shah, Muhammadi and the Ottomans, Shahverdi, until his execution (1597).',
           '自萨法维征服（1503年）起：伊斯玛仪一世与塔赫玛斯普治下之沙·鲁斯塔姆与奥古尔，贾汉吉尔与鲁斯塔姆沙，穆罕默迪与奥斯曼，沙赫韦尔迪，至其被杀（1597年）止。')], src='enwiki;' + ILOR)

# Qutlugh-Khanids (P00571)
QK_EN = ('The Qutlugh-Khanids of Kerman, a house of Khitan origin from the Qara Khitai, with its capital at Kerman (Bardasir). Starts in 1222, when Buraq Hajib, a Qara '
         'Khitai officer in Khwarazmian service, seized Kerman on his own account; Jalal al-Din recognised him with the title Qutlugh Khan (1224), and he and his heirs '
         'were vassals of the Khwarazmshahs, the Great Khans and the Ilkhans, who chose among the house (Kutlugh Turkan, widow of Qutb al-Din, ruled 1257–1282 and married '
         'her daughter Padishah Khatun to Abaqa): the Rus model (S30 / v1.21). Ends in 1306, when Öljaitü removed Qutb al-Din Shah Jahan for failing to pay his dues and '
         'appointed a governor of Kerman (enwiki after Minorsky, EI2). Rebels of 1295 and 1301–1302 are in the notes. '
         + T_A[0] + '1222 (Nasawi, Sirat Jalal al-Din; Juvayni; the anonymous Simt al-ula).')
QK_ZH = ('克尔曼之忽都鲁汗朝，出自西辽之契丹家族，都克尔曼（巴尔达西尔）。1222年西辽军官、服事花剌子模之八剌·哈只卜自行夺取克尔曼，以此为始；扎兰丁授其“忽都鲁汗”之号（1224年），'
         '其与后嗣先后为花剌子模沙、大汗与伊儿汗之附庸，后者于此家中择立（忽都不丁之孀忽都鲁·秃儿罕1257—1282年在位，并以其女帕迪沙可敦嫁阿八哈）：罗斯模式（S30／v1.21）。'
         '1306年完者都以忽都不丁·沙贾汗拖欠贡赋废之并任克尔曼总督而终（英文维基，据米诺尔斯基，伊斯兰百科第二版）。1295年与1301—1302年之叛者见注。'
         + T_A[1] + '1222年（纳萨维《扎兰丁传》；志费尼；佚名《至高之链》）。')
d.set_polity(QKH, enwiki='Qutlugh-Khanids', wikidata='Q6404540', present_day_codes='IRN', founder_en='Buraq Hajib', founder_zh='八剌·哈只卜', source=W)
SPN(QKH, 1, 'enwiki', QK_EN, QK_ZH, start=1222, end=1306, start_precision='exact', end_precision='exact', certainty='probable')
rp(QKH, [P(1222, 1257, 'Buraq Hajib and his nephews', '八剌·哈只卜及其侄',
           'From the seizure of Kerman (1222): Jalal al-Din\'s recognition (1224), the embassies to Ögedei, Rukn al-Din and Qutb al-Din, until Qutb al-Din\'s death (1257).',
           '自夺取克尔曼（1222年）起：扎兰丁之承认（1224年），遣使窝阔台，鲁克丁与忽都不丁，至忽都不丁卒（1257年）止。'),
         P(1257, 1306, 'Kutlugh Turkan and her heirs', '忽都鲁·秃儿罕及其后嗣',
           'From Kutlugh Turkan\'s accession (1257): Hajjaj\'s revolt, the Abaqa marriage, Suyurghatmish, Padishah Khatun, the rebels of 1295 and 1301, until Öljaitü removed Shah Jahan (1306).',
           '自忽都鲁·秃儿罕即位（1257年）起：哈贾吉之叛，与阿八哈之联姻，苏尤尔加特米什，帕迪沙可敦，1295与1301年之叛者，至完者都废沙贾汗（1306年）止。')], src=W)

# Mihrabanids (P00583)
MI_EN = ('The Mihrabanid maliks of Sistan (Nimruz), the third Muslim dynasty of Sistan, with their capital at Shahr-i Sistan (Zaranj). Starts in 1236, when Shams al-Din '
         'Ali b. Mas\'ud took control of Sistan in the wake of the Mongol subjugation. A malik could inherit or be chosen by the nobles and commanders; the maliks '
         'recognised the Ilkhans, fought the Kartids of Herat and took Quhistan (by 1289), and were independent for almost half a century after the Ilkhanate\'s collapse '
         '(enwiki after Bosworth). Timur sacked Shahr-i Sistan (1383) and named the Mihrabanid Shah-i Shahan malik (a choice among the house: investiture, S30 / v1.21); '
         'the maliks served the Timurids. Nizam al-Din Yahya lost most of Sistan when Husayn Bayqara gave it to Badi al-Zaman (c. 1478) and held only the southern '
         'fortresses; his sons retook the capital and Sultan Mahmud drove out the Uzbeks (1510) and became a vassal of Ismail I. Ends c. 1537, when Shah Tahmasp sent a '
         'wakil with direct control of four districts and Sultan Mahmud left for India; Sistan was henceforth ruled by Safavid wakils (Iranica; the later maliks recorded, '
         'S184 C210). ' + T_A[0] + '1236 (the Tarikh-i Sistan; the Ihya al-muluk is later, 17th century).')
MI_ZH = ('锡斯坦（尼姆鲁兹）之米赫拉班朝马利克，锡斯坦第三个穆斯林王朝，都锡斯坦城（扎兰季）。1236年沙姆斯丁·阿里·本·马苏德于蒙古征服之后掌控锡斯坦，以此为始。马利克可世袭，亦可由贵族与将领推立；'
         '诸马利克奉伊儿汗，与赫拉特之卡尔特家交战，取库希斯坦（1289年前），伊儿汗国瓦解后独立近半世纪（英文维基，据博斯沃思）。帖木儿屠锡斯坦城（1383年），立米赫拉班家之沙希沙汉为马利克（家族内之择立：册封，S30／v1.21）；'
         '诸马利克事帖木儿家。约1478年侯赛因·拜哈拉以锡斯坦授巴迪·扎曼，尼扎姆丁·叶海亚失锡斯坦大部，仅保南部诸堡；其子收复都城，苏丹·马哈茂德逐乌兹别克人（1510年）并为伊斯玛仪一世之附庸。'
         '约1537年沙塔赫玛斯普遣代理人直辖四区、苏丹·马哈茂德出奔印度而终；此后锡斯坦由萨法维代理人统治（伊朗百科全书；后来之诸马利克另作记录，S184 C210）。'
         + T_A[1] + '1236年（《锡斯坦史》；《列王复兴》较晚，17世纪）。')
d.set_polity(MIH, enwiki='Mihrabanids', wikidata='Q6845343', present_day_codes='AFG;IRN', founder_en="Shams al-Din Ali ibn Mas'ud", founder_zh='沙姆斯丁·阿里·本·马苏德', source=W)
SPN(MIH, 1, 'enwiki;' + ISIS + ';' + BSAF, MI_EN, MI_ZH, start=1236, end=1537, start_precision='exact', end_precision='circa', certainty='probable')
rp(MIH, [P(1236, 1335, 'Under the Mongols and the Ilkhans', '蒙古与伊儿汗治下',
           'From Shams al-Din Ali\'s rise (1236): Nasir al-Din Muhammad\'s long reign, the wars with the Kartids, Quhistan (by 1289), until Abu Sa\'id\'s death (1335).',
           '自沙姆斯丁·阿里崛起（1236年）起：纳西尔丁·穆罕默德之长期在位，与卡尔特家之战，库希斯坦（1289年前），至不赛因卒（1335年）止。'),
         P(1335, 1383, 'The independent maliks', '独立诸马利克',
           'From the end of the Ilkhanate (1335): Qutb al-Din and his successors, the quarrels of the house, Izz al-Din\'s long reign, until Timur took Shahr-i Sistan (1383).',
           '自伊儿汗国终结（1335年）起：忽都不丁及其继者，家族之争，伊兹丁之长期在位，至帖木儿取锡斯坦城（1383年）止。'),
         P(1383, 1478, 'Under the Timurids', '帖木儿家治下',
           'From Timur\'s sack (1383): Shah-i Shahan\'s rebuilding, Qutb al-Din Muhammad, Shams al-Din Ali, Nizam al-Din Yahya at Herat and his captivity (1468), until he lost Sistan (c. 1478).',
           '自帖木儿屠城（1383年）起：沙希沙汉之重建，忽都不丁·穆罕默德，沙姆斯丁·阿里，尼扎姆丁·叶海亚在赫拉特及被囚（1468年），至其失锡斯坦（约1478年）止。'),
         P(1478, 1537, 'Exile, return and the Safavids', '流亡、复归与萨法维',
           'From the loss of Sistan (c. 1478): the southern fortresses, the return to Shahr-i Sistan, the Uzbeks (1507–1510), the Safavid wakil, until Sultan Mahmud left Sistan (c. 1537).',
           '自失锡斯坦（约1478年）起：南部诸堡，重返锡斯坦城，乌兹别克人（1507—1510年），萨法维代理人，至苏丹·马哈茂德离开锡斯坦（约1537年）止。')], src='enwiki;' + BSAF)

# Bavandids, Kinkhwariyya line (P01406)
BV_EN = ('The third line of the Bavandid ispahbadhs of Tabaristan (the Kinkhwariyya), with its capital at Amol. The second line ended in 1210; starts c. 1238, when '
         'Ardashir II, of a collateral branch, restored Bavandid rule in the chaos after the Mongol invasions (Britannica: c. 1238–1349; enwiki 1237/1238): a restoration '
         'after more than 25 years, a new polity (§3.3). The ispahbadhs were vassals of the Mongols and the Ilkhans, keeping their own succession (the Rus model, S30 / '
         'v1.21), and contended with the Paduspanids and the local lords of Mazandaran. Ends in 1349, when Hasan II, who had executed his vizier Jalal b. Ahmad Jal, was '
         'murdered in his bath by the sons of his sipahsalar Kiya Afrasiyab Chalavi, who took Amol (Iranica, Madelung; the Afrasiyab dynasty, P00652). '
         + T_A[0] + 'c. 1238 (Ibn Isfandiyar\'s continuation; Awliya Allah Amuli, Tarikh-i Ruyan).')
BV_ZH = ('塔巴里斯坦巴旺德朝伊斯帕赫巴德之第三系（金赫瓦里亚系），都阿莫勒。第二系终于1210年；约1238年旁支之阿尔达希尔二世于蒙古入侵后之乱局中恢复巴旺德之治，以此为始'
         '（大英百科全书：约1238—1349年；英文维基1237/1238年）：逾25年之复兴，为新政权（§3.3）。诸伊斯帕赫巴德为蒙古与伊儿汗之附庸，保有自身继承（罗斯模式，S30／v1.21），并与帕杜斯潘家及马赞德兰诸地方领主相争。'
         '1349年哈桑二世处死其维齐尔贾拉勒·本·艾哈迈德·贾勒后，于浴中为其军统帅基亚·阿弗拉西亚卜·查拉维之子所杀，后者取阿莫勒而终（伊朗百科全书，马德隆；阿弗拉西亚卜朝，P00652）。'
         + T_A[1] + '约1238年（伊本·伊斯凡迪亚尔之续编；奥利亚·阿拉·阿穆利《鲁扬史》）。')
d.set_polity(BAV2, enwiki='Bavand dynasty', wikidata='Q2472640', present_day_codes='IRN', source=W)
SPN(BAV2, 1, 'enwiki;' + BBAV, BV_EN, BV_ZH, start=1238, end=1349, start_precision='circa', end_precision='exact', certainty='probable')
rp(BAV2, [P(1238, 1271, 'Ardashir II and Muhammad', '阿尔达希尔二世与穆罕默德',
            'From the restoration (c. 1238): Ardashir II, Muhammad under Hülegü and Abaqa, until Muhammad\'s death and the brief reign of Ali II (1271).',
            '自复兴（约1238年）起：阿尔达希尔二世，旭烈兀与阿八哈治下之穆罕默德，至穆罕默德卒及阿里二世之短祚（1271年）止。'),
          P(1271, 1349, 'Yazdagird and his successors', '亚兹德吉尔德及其继者',
            'From Yazdagird\'s accession (1271): Shahriyar V, Shah-Kaykhusraw, Sharaf al-Muluk and Hasan II, until Hasan II\'s murder (1349).',
            '自亚兹德吉尔德即位（1271年）起：沙赫里亚尔五世，沙赫·凯霍斯劳，沙拉夫·穆鲁克与哈桑二世，至哈桑二世遇害（1349年）止。')], src='enwiki;' + BBAV)

# Ilkhanate (P00598; D1 a: 1260)
IL_EN = ('The Ilkhanate (Hülegü Ulus), the Mongol khanate of the house of Hülegü in Iran, with its capitals at Maragha, Tabriz and Soltaniyeh. Hülegü, sent west by his '
         'brother Möngke, destroyed the Nizari castles (1256) and took Baghdad (1258) as a commander of the Mongol Empire. Nominal start: 1256 (Hülegü\'s arrival and Alamut, '
         'the enwiki and Britannica date). Starts in 1260, when on Möngke\'s death the Toluid civil war broke the empire into khanates (P00561 ends then) and Hülegü ruled '
         'his ulus on his own as il-khan (S202 D1 a; Iranica, Amitai: "from about 1260 until about 1335"). The Ilkhans fought the Mamluks (Ain Jalut, 1260; Marj al-Saffar, '
         '1303) and the Golden Horde, coined in the name of the Great Khan until Ghazan, who turned to Islam (1295) and with Rashid al-Din reformed the fisc; Öljaitü built '
         'Soltaniyeh; Abu Sa\'id made peace with the Mamluks (1323). Ends in 1335, when Abu Sa\'id died without an heir and the amirs raised rival khans. Nominal end: 1357 '
         '(Arpa Ke\'ün and the puppet khans of the Jalayirids and Chobanids, the last ended by Jani Beg\'s capture of Tabriz). ' + T_A[0] + '1260 (Juvayni; Rashid al-Din; coins).')
IL_ZH = ('伊儿汗国（旭烈兀兀鲁思），伊朗之旭烈兀家蒙古汗国，先后都马拉盖、大不里士与苏丹尼耶。旭烈兀受其兄蒙哥西遣，以蒙古帝国统帅之身毁尼扎里诸堡（1256年）、取巴格达（1258年）。'
         '名义起始：1256年（旭烈兀之到来与阿拉穆特，英文维基与大英百科全书之年代）。1260年蒙哥卒、阿里不哥之乱使帝国裂为诸汗国（P00561于此终），旭烈兀以伊儿汗之号自主统治其兀鲁思，以此为始'
         '（S202 D1 a；伊朗百科全书，阿米泰：“约1260年至约1335年”）。伊儿汗与马穆鲁克（艾因贾鲁特，1260年；马吉·萨法尔，1303年）及金帐汗国交战，以大汗之名铸币至合赞；合赞皈依伊斯兰（1295年），'
         '与拉施德丁改革财政；完者都建苏丹尼耶；不赛因与马穆鲁克议和（1323年）。1335年不赛因无嗣而卒、诸埃米尔各立对立之汗而终。'
         '名义终止：1357年（阿儿巴·克温与札剌亦儿家及出班家所立之傀儡诸汗，最后者因札尼别取大不里士而终）。' + T_A[1] + '1260年（志费尼；拉施德丁；钱币）。')
d.set_polity(ILK, enwiki='Ilkhanate', wikidata='Q178084', present_day_codes='IRN;IRQ;AZE;ARM;GEO;TUR;TKM;AFG;SYR', founder_en='Hülegü', founder_zh='旭烈兀', source=W)
SPN(ILK, 1, 'enwiki;' + IILK + ';' + BILK, IL_EN, IL_ZH, start=1260, end=1335, start_precision='exact', end_precision='exact', certainty='certain')
rp(ILK, [P(1260, 1282, 'Hülegü and Abaqa', '旭烈兀与阿八哈',
           'From the Toluid civil war (1260): Ain Jalut, the war with Berke, Maragha and its observatory, Abaqa\'s victory over Baraq (1270), Elbistan and Homs, until Abaqa\'s death (1282).',
           '自阿里不哥之乱（1260年）起：艾因贾鲁特，与别儿哥之战，马拉盖及其天文台，阿八哈败八剌（1270年），埃尔比斯坦与霍姆斯，至阿八哈卒（1282年）止。'),
         P(1282, 1295, 'Tekuder, Arghun and Gaykhatu', '贴古迭儿、阿鲁浑与海合都',
           'From Abaqa\'s death (1282): Ahmad Tekuder\'s overtures to Cairo, Arghun\'s embassies to Europe, Gaykhatu\'s paper money (1294), Baydu, until Ghazan\'s accession (1295).',
           '自阿八哈卒（1282年）起：贴古迭儿通好开罗，阿鲁浑遣使欧洲，海合都之纸币（1294年），拜都，至合赞即位（1295年）止。'),
         P(1295, 1316, 'Ghazan and Öljaitü', '合赞与完者都',
           'From Ghazan\'s accession (1295): his conversion and reforms, Wadi al-Khazandar and Marj al-Saffar, Rashid al-Din, Soltaniyeh (1306), until Öljaitü\'s death (1316).',
           '自合赞即位（1295年）起：其皈依与改革，瓦迪·哈赞达尔与马吉·萨法尔，拉施德丁，苏丹尼耶（1306年），至完者都卒（1316年）止。'),
         P(1316, 1335, 'Abu Sa\'id', '不赛因',
           'From Abu Sa\'id\'s accession (1316): Chupan\'s regency and fall, the peace with the Mamluks (1323), the Black Death, until Abu Sa\'id\'s death (1335).',
           '自不赛因即位（1316年）起：出班之摄政与倒台，与马穆鲁克议和（1323年），黑死病，至不赛因卒（1335年）止。')], src='enwiki;' + IILK)

# ------------------------------------------------------------------ 2. adds (S184 C169 Ahmadilis, C147 Shabankara; chronological)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Shabankara (S184 C147; D6 a)
SB_EN = ('S184 C147 (S202 D6 a). The Shabankara, a Kurdish (Iranian) tribal principality of eastern Fars, of the Ramani clan, with its seats at Ij (Ig) and later '
         'Darabgird. Nominal start: 1030 (Fadluya\'s father and Fadluya rose as chiefs in the service of the Buyids of Fars; Iranica: the line "lasted intermittently from '
         '421/1030 to 756/1355"). Starts in 1062, when Fadluya killed the last Buyid of Fars, Fulad Sutun, and ruled Fars as Alp Arslan\'s tributary, making war on '
         'Qavurt of Kerman (Iranica: all Fars by 1055; enwiki: 1062). Nizam al-Mulk took him (1071; Iranica gives his death as 1078), and the Seljuk governors of Fars ruled '
         'the province, but the Shabankara chiefs kept their districts and fortresses with their own succession, refusing homage and coming to terms (Khusraw, 1116) and '
         'warring on Kerman (1200) and the Salghurids: a dependency with its own house and wars (the Rus model, S30 / v1.21). Hülegü sacked Ij and killed Muzaffar al-Din '
         'Muhammad (1260); under the Ilkhans the chiefs held the province of Shabankara (rebellion of 1312). Ends in 1355, when the Muzaffarid Mubariz al-Din sent his son '
         'against Ardashir, who had refused his orders, and took the country (enwiki; Iranica: Mubariz al-Din was making himself master of Shabankara after 1350). The '
         'ruler list before 1260 is uncertain (*disputed*). ' + T_A[0] + '1062 (Ibn al-Athir; later Wassaf and Shabankara\'i, Majma\' al-ansab).')
SB_ZH = ('S184 C147（S202 D6 a）。沙班卡拉，法尔斯东部之库尔德（伊朗）部落公国，出自拉马尼氏，驻伊杰（伊格），后驻达拉卜吉尔德。'
         '名义起始：1030年（法德卢亚之父与法德卢亚为法尔斯白益家所用而崛起为首领；伊朗百科全书：此系“自伊历421年／1030年至756年／1355年断续延续”）。'
         '1062年法德卢亚杀法尔斯末代白益君主富拉德·苏屯，以阿尔普·阿尔斯兰之纳贡者统治法尔斯，并与克尔曼之卡乌尔德交战，以此为始（伊朗百科全书：1055年已据全法尔斯；英文维基：1062年）。'
         '尼扎姆·穆尔克擒之（1071年；伊朗百科全书记其卒于1078年），其后塞尔柱法尔斯总督治理该省，而沙班卡拉诸首领保其地区与堡垒，自有继承，或拒不称臣、或议和（胡斯劳，1116年），'
         '并进攻克尔曼（1200年）与萨鲁尔家：保有本家与战事之附属（罗斯模式，S30／v1.21）。旭烈兀屠伊杰并杀穆扎法尔丁·穆罕默德（1260年）；伊儿汗治下诸首领领沙班卡拉省（1312年之叛）。'
         '1355年穆扎法尔家穆巴里兹丁遣其子讨抗命之阿尔达希尔并取其地而终（英文维基；伊朗百科全书：1350年后穆巴里兹丁渐成沙班卡拉之主）。1260年前之统治者名单不确（存疑）。'
         + T_A[1] + '1062年（伊本·艾西尔；后来之瓦萨夫与沙班卡赖《世系汇编》）。')
SHA = add('sha', {'name_en': 'Shabankara', 'name_zh': '沙班卡拉', 'present_day_codes': 'IRN', 'enwiki': 'Shabankara', 'wikidata': 'Q1248004',
                  'founder_en': 'Fadluya', 'founder_zh': '法德卢亚'},
          [SP(1062, 1355, 'enwiki;' + IFAZ, SB_EN, SB_ZH, cert='disputed', ep='exact')],
          [P(1062, 1071, 'Fadluya\'s Fars', '法德卢亚之法尔斯',
             'From the death of Fulad Sutun (1062): Fadluya\'s rule over Fars, the war with Qavurt and the tribute to Alp Arslan, until Nizam al-Mulk took him (1071).',
             '自富拉德·苏屯之死（1062年）起：法德卢亚统治法尔斯，与卡乌尔德之战及向阿尔普·阿尔斯兰纳贡，至尼扎姆·穆尔克擒之（1071年）止。'),
           P(1071, 1160, 'The chiefs under the Seljuk governors', '塞尔柱总督治下之诸首领',
             'From Fadluya\'s capture (1071): the chiefs in their districts, the revolt of 1099, Khusraw\'s defiance (1116), the troubles under Mahmud II, until Mubariz al-Din I (c. 1160).',
             '自法德卢亚被擒（1071年）起：诸首领据其地区，1099年之叛，胡斯劳之抗命（1116年），马哈茂德二世时之动乱，至穆巴里兹丁一世（约1160年）止。'),
           P(1160, 1260, 'The princes of Ij', '伊杰诸王公',
             'From Mubariz al-Din I (c. 1160): Ij as capital after the Seljuk collapse, the conquest and loss of Kerman (1200), the wars with the Salghurids, until Hülegü sacked Ij (1260).',
             '自穆巴里兹丁一世（约1160年）起：塞尔柱崩溃后以伊杰为都，取而复失克尔曼（1200年），与萨鲁尔家之战，至旭烈兀屠伊杰（1260年）止。'),
           P(1260, 1355, 'The province of Shabankara', '沙班卡拉省',
             'From the sack of Ij (1260): the chiefs under the Ilkhans, the rebellion of 1312, Ardashir after the Ilkhanate, until the Muzaffarid conquest (1355).',
             '自屠伊杰（1260年）起：伊儿汗治下之诸首领，1312年之叛，伊儿汗国后之阿尔达希尔，至穆扎法尔家征服（1355年）止。')],
          'enwiki;' + IFAZ, TAG[0] + 'S184 C147 (D6 a)')

# --- Ahmadilis of Maragha (S184 C169; D5 a)
AH_EN = ('S184 C169 (S202 D5 a). The Ahmadilis, atabegs of Maragha, a Turkish house named after its link with Ahmadil b. Ibrahim, lord of Maragha from 1111/12. Starts '
         'c. 1122, when Aq Sonqur Ahmadili held Maragha and used it to back the Seljuk prince Dawud as his atabeg (Iranica: "the first person who can be called an atabak of '
         'Maragha and the clear founder of the line"); as with Zengi (S198) the atabeg ruling with his own army counts from his seat. Aq Sonqur II made peace with Sultan '
         'Muhammad on his own account (1154/55), backed a rival sultan against the Eldiguzids (1160) and twice beat Eldiguz\'s son (Iranica: Maragha was never under '
         'Eldiguz\'s control). The Eldiguzid Abu Bakr took Maragha (1208/09) after Ala al-Din Korpe Arslan\'s death; the family held the castle of Ru\'in Dez under Sulafa '
         'Khatun for some years after the Mongol conquest (Iranica). Ends in 1225, when Jalal al-Din Khwarazmshah married Sulafa Khatun, took over her lands and put his '
         'own governor in Ru\'in Dez. No coins are known and the chronology is sporadic (*disputed*). ' + T_A[0] + 'c. 1122 (Ibn al-Athir; al-Husayni; al-Bundari).')
AH_ZH = ('S184 C169（S202 D5 a）。艾哈迈迪勒朝，马拉盖之阿塔贝格，突厥家族，因与1111/12年起为马拉盖之主之艾哈迈迪勒·本·易卜拉欣有渊源而得名。约1122年阿克·松库尔·艾哈迈迪利据马拉盖，'
         '并以之为塞尔柱王子达乌德之阿塔贝格而支持之，以此为始（伊朗百科全书：“首位可称马拉盖阿塔贝格者，此系之明确开创者”）；如赞吉（S198），自有军队之阿塔贝格自其据地之年起算。'
         '阿克·松库尔二世自行与苏丹穆罕默德议和（1154/55年），支持一对立苏丹以抗埃尔迪居兹家（1160年），并两败埃尔迪居兹之子（伊朗百科全书：马拉盖从未归埃尔迪居兹控制）。'
         '阿拉丁·科尔佩·阿尔斯兰卒后，埃尔迪居兹家之阿布·伯克尔取马拉盖（1208/09年）；蒙古征服后此家在苏拉法可敦之下据鲁因堡数年（伊朗百科全书）。'
         '1225年花剌子模沙扎兰丁娶苏拉法可敦、接管其地并以己之总督守鲁因堡而终。未见其钱币，年代零散（存疑）。' + T_A[1] + '约1122年（伊本·艾西尔；侯赛尼；本达里）。')
AHM = add('ahm', {'name_en': 'Ahmadilis', 'name_zh': '艾哈迈迪勒朝', 'present_day_codes': 'IRN', 'enwiki': 'Ahmadilis', 'wikidata': 'Q3499734',
                  'founder_en': 'Aq Sonqur Ahmadili', 'founder_zh': '阿克·松库尔·艾哈迈迪利'},
          [SP(1122, 1225, 'enwiki;' + IMAR, AH_EN, AH_ZH, cert='disputed', sp='circa', ep='exact')],
          [P(1122, 1160, 'Aq Sonqur I and II', '阿克·松库尔一世与二世',
             'From Aq Sonqur\'s tenure of Maragha (c. 1122): Dawud\'s cause, Aq Sonqur\'s murder at Hamadan (1134), Aq Sonqur II\'s peace with Muhammad, until the contest with Eldiguz (1160).',
             '自阿克·松库尔据马拉盖（约1122年）起：拥立达乌德，阿克·松库尔于哈马丹遇害（1134年），阿克·松库尔二世与穆罕默德议和，至与埃尔迪居兹相争（1160年）止。'),
           P(1160, 1209, 'The rivals of the Eldiguzids', '埃尔迪居兹家之对手',
             'From the succession contest of 1160: Aq Sonqur II\'s victories, Falak al-Din and Ala al-Din Korpe Arslan, Tabriz, until Abu Bakr took Maragha (1209).',
             '自1160年之继承之争起：阿克·松库尔二世之胜，法拉克丁与阿拉丁·科尔佩·阿尔斯兰，大不里士，至阿布·伯克尔取马拉盖（1209年）止。'),
           P(1209, 1225, 'Ru\'in Dez', '鲁因堡',
             'From the loss of Maragha (1209): Sulafa Khatun at Ru\'in Dez, the Mongol sack of Maragha (1221), until Jalal al-Din took over her lands (1225).',
             '自失马拉盖（1209年）起：鲁因堡之苏拉法可敦，蒙古屠马拉盖（1221年），至扎兰丁接管其地（1225年）止。')],
          'enwiki;' + IMAR, TAG[0] + 'S184 C169 (D5 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(NIZ, 'alternative', 'Alamut state', '阿拉穆特国', '', '', 'After the chief castle (enwiki)', '依主堡（英文维基）'),
         (NIZ, 'historiographic', 'Assassins', '阿萨辛派', '', '', 'The Crusaders\' name, from hashishi (a hostile term)', '十字军之称，源自“哈希什”（敌意之称）'),
         (NAS, 'alternative', 'Maliks of Nimruz', '尼姆鲁兹诸马利克', '', '', 'Juzjani\'s name (Iranica)', '朱兹贾尼之称（伊朗百科全书）'),
         (HAZ, 'alternative', 'Atabegs of Great Lorestan', '大卢尔斯坦阿塔贝格', '', '', 'Atābakān-e Lor-e Bozorg', '大卢尔阿塔贝格'),
         (HAZ, 'alternative', 'Fadluyids', '法德卢亚家', '', '', 'After the family surname Fażlūya (Iranica)', '依家姓法德卢亚（伊朗百科全书）'),
         (KHO, 'alternative', 'Atabegs of Little Lorestan', '小卢尔斯坦阿塔贝格', '', '', 'Lor-e Kuchek', '小卢尔'),
         (ELD, 'alternative', 'Atabegs of Azerbaijan', '阿塞拜疆阿塔贝格', '', '', 'Atābakān-e Āḏarbāyjān (Iranica)', '阿塞拜疆阿塔贝格（伊朗百科全书）'),
         (ELD, 'alternative', 'Ildegozids', '伊尔德古兹家', '', '', 'Iranica\'s form of the name', '伊朗百科全书之写法'),
         (SAL, 'alternative', 'Atabegs of Fars', '法尔斯阿塔贝格', '', '', 'Atābakān-e Fārs (Iranica)', '法尔斯阿塔贝格（伊朗百科全书）'),
         (QKH, 'alternative', 'Kirmanid dynasty', '克尔曼王朝', '', '', 'An alternative English name (enwiki)', '英文别称（英文维基）'),
         (BAV2, 'alternative', 'Kinkhwariyya', '金赫瓦里亚系', '', '', 'The name of the third line', '第三系之称'),
         (ILK, 'official', 'Iranzamin', '伊朗之地', '', '', 'The realm\'s official name, "Land of Iran" (enwiki)', '国之正式名称“伊朗之地”（英文维基）'),
         (ILK, 'alternative', 'Hülegü Ulus', '旭烈兀兀鲁思', '', '', 'The Mongol name', '蒙古称谓'),
         (AHM, 'alternative', 'Atabegs of Maragha', '马拉盖阿塔贝格', '', '', 'Atābakān-e Marāḡa (Iranica)', '马拉盖阿塔贝格（伊朗百科全书）')]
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
AT, IM, DA, ML, KH, KT, IL, ISP, SU, PR = ('title.atabeg', 'title.imam', 'title.dai', 'title.malik', 'title.khan', 'title.khatun', 'title.ilkhan',
                                           'title.ispahbadh', 'title.sultan', 'title.prince')

# --- Nizari state (enwiki "Nizari Ismaili state", rulers and imams; Daftary through enwiki)
LN = ('enwiki "Nizari Ismaili state" (rulers and imams)', '英文维基“尼扎里伊斯玛仪国”（统治者与伊玛目）')
for rid, en, zh, s, e, tt, alt, altz, xe, xz in [
        ('R008200', 'Hasan-i Sabbah', '哈桑·萨巴赫', 1090, 1124, DA, 'Hasan I', '哈桑一世',
         'chief da\'i at Alamut, acting for the hidden Nizari imam; took Alamut (1090); died 1124', '阿拉穆特之首席宣教师，代隐遁之尼扎里伊玛目行事；取阿拉穆特（1090年）；1124年卒'),
        ('R008201', 'Kiya Buzurg-Ummid', '基亚·布祖尔格-乌米德', 1124, 1138, DA, '', '', 'chief da\'i, formerly commander of Lamasar; died 1138', '首席宣教师，原拉马萨尔守将；1138年卒'),
        ('R008202', 'Muhammad ibn Buzurg-Ummid', '穆罕默德·本·布祖尔格-乌米德', 1138, 1162, DA, 'Muhammad I', '穆罕默德一世', 'chief da\'i, son of Buzurg-Ummid', '首席宣教师，布祖尔格-乌米德之子'),
        ('R008203', 'Hasan II', '哈桑二世', 1162, 1166, IM, "Hasan 'Ala Dhikrihi's-Salam", '哈桑·阿拉·齐克里希·萨拉姆',
         'proclaimed the qiyama (1164) and was acknowledged as imam; murdered 1166', '宣布“复活”（1164年）并被奉为伊玛目；1166年遇害'),
        ('R008204', 'Muhammad II', '穆罕默德二世', 1166, 1210, IM, "Nur al-Din A'la Muhammad", '努尔丁·阿拉·穆罕默德', 'son of Hasan II', '哈桑二世之子'),
        ('R008205', 'Hasan III', '哈桑三世', 1210, 1221, IM, 'Jalal al-Din Hasan', '贾拉勒丁·哈桑', 'returned to the Sunni sharia and allied with the caliph al-Nasir', '重归逊尼教法并与哈里发纳西尔结盟'),
        ('R008206', 'Muhammad III', '穆罕默德三世', 1221, 1255, IM, "'Ala al-Din Muhammad", '阿拉丁·穆罕默德', 'succeeded as a child; murdered 1255', '幼年继位；1255年遇害'),
        ('R008207', 'Khurshah', '呼尔沙', 1255, 1256, IM, 'Rukn al-Din Khurshah', '鲁克丁·呼尔沙',
         'surrendered to Hülegü (November 1256); killed by the Mongols on his way back from Möngke\'s court (1257)', '降于旭烈兀（1256年11月）；自蒙哥宫廷返回途中为蒙古人所杀（1257年）')]:
    R(NIZ, rid, en, zh, s, e, tt, lst=LN, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + BNIZ)

# --- Nasrids of Sistan (enwiki "Nasrid dynasty (Sistan)"; Bosworth)
LS = ('enwiki "Nasrid dynasty (Sistan)"', '英文维基“纳斯尔王朝（锡斯坦）”')
for rid, en, zh, s, e, sp, ep, cert, xe, xz in [
        ('R007874', "Taj al-Din I Abu'l-Fadl Nasr", '塔吉丁一世·阿布·法德勒·纳斯尔', 1030, 1073, 'circa', 'exact', 'probable', 'malik of Sistan under the Ghaznavids and then the Seljuks; the enwiki list has 1029', '伽色尼继而塞尔柱治下之锡斯坦马利克；英文维基列表作1029年'),
        ('R007875', 'Baha al-Dawla Tahir', '巴哈·道莱·塔希尔', 1073, 1088, 'exact', 'exact', 'probable', 'son of Nasr I', '纳斯尔一世之子'),
        ('R007876', "Badr al-Dawla Abu'l-Abbas", '巴德尔·道莱·阿布·阿巴斯', 1088, 1090, 'exact', 'exact', 'probable', 'son of Nasr I', '纳斯尔一世之子'),
        ('R007877', 'Baha al-Dawla Khalaf', '巴哈·道莱·哈拉夫', 1090, 1106, 'exact', 'exact', 'probable', 'son of Nasr I', '纳斯尔一世之子'),
        ('R007878', 'Taj al-Din II Nasr', '塔吉丁二世·纳斯尔', 1106, 1169, 'exact', 'exact', 'probable', 'son of Khalaf; a tributary of Sanjar (Iranica); the enwiki infobox ends his reign in 1164', '哈拉夫之子；桑贾尔之纳贡者（伊朗百科全书）；英文维基信息框记其在位止于1164年'),
        ('R007879', 'Taj al-Din III Harb', '塔吉丁三世·哈尔布', 1169, 1213, 'exact', 'exact', 'probable', 'grandson of Nasr II; Ghurid vassal from 1175', '纳斯尔二世之孙；1175年起为古尔附庸'),
        ('R007880', 'Yamin al-Din Bahram Shah', '亚明丁·巴赫拉姆沙', 1213, 1221, 'exact', 'exact', 'probable', 'son of Harb; murdered (1221)', '哈尔布之子；遇害（1221年）'),
        ('R007881', 'Taj al-Din Nasr III', '塔吉丁·纳斯尔三世', 1221, 1221, 'exact', 'exact', 'disputed', 'son of Bahram Shah', '巴赫拉姆沙之子'),
        ('R007882', 'Rukn al-Din Mahmud II', '鲁克丁·马哈茂德二世', 1221, 1222, 'exact', 'exact', 'disputed', 'son of Bahram Shah', '巴赫拉姆沙之子'),
        ('R007883', 'Shihab al-Din Mahmud I', '希哈布丁·马哈茂德一世', 1221, 1225, 'exact', 'exact', 'disputed', 'son of Harb; contested the throne with his nephews', '哈尔布之子；与其诸侄争位'),
        ('R007884', "Abu'l-Muzaffar Ali", '阿布·穆扎法尔·阿里', 1222, 1222, 'exact', 'exact', 'disputed', 'son of Harb', '哈尔布之子'),
        ('R007885', 'Ala al-Din Ahmad', '阿拉丁·艾哈迈德', 1223, 1223, 'exact', 'exact', 'disputed', 'son of Uthman b. Harb', '奥斯曼·本·哈尔布之子'),
        ('R007886', 'Uthman Shah', '奥斯曼沙', 1225, 1225, 'exact', 'exact', 'disputed', 'son of Uthman b. Harb; killed when Inaltigin took Sistan', '奥斯曼·本·哈尔布之子；伊纳尔提金取锡斯坦时被杀')]:
    R(NAS, rid, en, zh, s, e, ML, sp=sp, ep=ep, cert=cert, lst=LS, x_en=xe, x_zh=xz, src='enwiki;' + BSAF)

# --- Hazaraspids (Iranica "Atābakān-e Lorestān"; enwiki list)
LH = ('enwiki "Hazaraspids"; Iranica "Atābakān-e Lorestān"', '英文维基“哈扎拉斯普朝”；伊朗百科全书“卢尔斯坦阿塔贝格”')
for rid, en, zh, s, e, sp, ep, cert, xe, xz in [
        ('R008477', 'Abu Tahir ibn Muhammad', '阿布·塔希尔·本·穆罕默德', 1155, 1203, 'circa', 'circa', 'disputed', 'independent of the Salghurid Sonqor about 1155 (Iranica); the enwiki list has 1115–1153', '约1155年脱离萨鲁尔家松库尔（伊朗百科全书）；英文维基列表作1115—1153年'),
        ('R008478', 'Malik Hazarasp', '马利克·哈扎拉斯普', 1203, 1248, 'circa', 'circa', 'disputed', 'succeeded 600/1203-04; end given as 626/1229 or 650/1252-53 (Iranica)', '伊历600年／1203—04年继位；终年作626年／1229年或650年／1252—53年（伊朗百科全书）'),
        ('R008479', 'Imad al-Din', '伊玛德丁', 1248, 1251, 'circa', 'circa', 'disputed', 'son of Hazarasp; 646/1248-49 (Iranica)', '哈扎拉斯普之子；伊历646年／1248—49年（伊朗百科全书）'),
        ('R008480', 'Nusrat al-Din', '努斯拉特丁', 1251, 1257, 'circa', 'circa', 'disputed', '649/1251-52 (Iranica); the order before Takla is uncertain', '伊历649年／1251—52年（伊朗百科全书）；塔克拉之前之次序不确'),
        ('R008481', 'Takla', '塔克拉', 1257, 1259, 'circa', 'circa', 'probable', 'joined Hülegü\'s march on Baghdad, deserted and was executed on Hülegü\'s order', '从旭烈兀进军巴格达，中途逃离，被旭烈兀下令处死'),
        ('R008482', 'Shams al-Din Alp Arghun', '沙姆斯丁·阿尔普·阿尔贡', 1259, 1274, 'circa', 'circa', 'probable', 'brother of Takla; repaired the Mongol devastation', '塔克拉之弟；修复蒙古之破坏'),
        ('R008483', 'Yusuf Shah I', '优素福沙一世', 1274, 1288, 'circa', 'circa', 'probable', 'confirmed by Abaqa, who added Khuzestan, Kuhgiluya, Firuzan and Golpayegan', '得阿八哈确认，增领胡齐斯坦、库吉卢亚、菲鲁赞与戈尔帕耶甘'),
        ('R008484', 'Afrasiyab I', '阿弗拉西亚卜一世', 1288, 1296, 'circa', 'exact', 'probable', 'beaten at Kuhrud, pardoned by Gaykhatu, executed by Ghazan (26 October 1296)', '败于库赫鲁德，得海合都赦免，为合赞所杀（1296年10月26日）'),
        ('R008485', 'Nusrat al-Din Ahmad', '努斯拉特丁·艾哈迈德', 1296, 1330, 'exact', 'circa', 'probable', 'died 730/1329-30 or 733/1332-33 (Iranica)', '卒于伊历730年／1329—30年或733年／1332—33年（伊朗百科全书）'),
        ('R008486', 'Rukn al-Din Yusuf Shah II', '鲁克丁·优素福沙二世', 1330, 1340, 'circa', 'circa', 'probable', 'took Shushtar, Hoveyzeh and Basra; died at Shushtar 740/1339-40', '取舒什塔尔、霍韦伊泽与巴士拉；伊历740年／1339—40年卒于舒什塔尔'),
        ('R008487', 'Muzaffar al-Din Afrasiyab II', '穆扎法尔丁·阿弗拉西亚卜二世', 1340, 1355, 'circa', 'circa', 'disputed', 'Iranica names a Nawr al-ward, reportedly blinded by the Muzaffarid Mubariz al-Din in 756/1355', '伊朗百科全书另载努尔·瓦尔德，据称伊历756年／1355年为穆扎法尔家穆巴里兹丁所刺瞎'),
        ('R008488', 'Shams al-Din Pashang', '沙姆斯丁·帕尚', 1355, 1378, 'circa', 'circa', 'probable', 'fought the Muzaffarids, who briefly held Idaj; died 780/1378-79', '与穆扎法尔家交战，后者一度据伊扎季；伊历780年／1378—79年卒'),
        ('R008489', 'Malik Pir Ahmad', '马利克·皮尔·艾哈迈德', 1378, 1408, 'circa', 'circa', 'probable', 'ousted by Shah Mansur, restored by Timur (1393), held at Samarkand and restored again; killed in a rising', '为沙·曼苏尔所逐，帖木儿复立之（1393年），被拘于撒马尔罕后再复位；死于民变'),
        ('R008490', "Abu Sa'id", '阿布·赛义德', 1408, 1417, 'circa', 'circa', 'probable', 'to about 820/1417', '至约伊历820年／1417年'),
        ('R008491', 'Shah Husayn', '沙·侯赛因', 1417, 1424, 'circa', 'exact', 'probable', 'murdered by Ghiyath al-Din (1424)', '为吉亚斯丁所弑（1424年）')]:
    R(HAZ, rid, en, zh, s, e, AT, sp=sp, ep=ep, cert=cert, lst=LH, x_en=xe, x_zh=xz, src='enwiki;' + ILOR)
R(HAZ, None, 'Ghiyath al-Din', '吉亚斯丁', 1424, 1424, AT, lst=LH, x_en='murdered Shah Husayn and was expelled by Shahrukh the same year', x_zh='弑沙·侯赛因，同年为沙哈鲁所逐', src='enwiki;' + ILOR)

# --- Eldiguzids (enwiki "Eldiguzids"; Iranica "Atābakān-e Āḏarbāyjān")
LE = ('enwiki "Eldiguzids"; Iranica "Atābakān-e Āḏarbāyjān"', '英文维基“埃尔迪居兹朝”；伊朗百科全书“阿塞拜疆阿塔贝格”')
for rid, en, zh, s, e, sp, ep, alt, altz, xe, xz in [
        ('R008743', 'Eldiguz', '埃尔迪居兹', 1146, 1175, 'circa', 'exact', 'Shams al-Din Ildegoz', '沙姆斯丁·伊尔德古兹',
         'held Arran from 1136/37 (Iranica c. 1135/36; Britannica 1137); counted from his independence (c. 1146); Great Atabak from 1160; died at Nakhchivan (1175)', '1136/37年起领阿兰（伊朗百科全书约1135/36年；大英百科全书1137年）；自其独立（约1146年）起算；1160年起为大阿塔贝格；卒于纳希切万（1175年）'),
        ('R008744', 'Muhammad Jahan Pahlavan', '穆罕默德·贾汉·帕拉万', 1175, 1186, 'exact', 'exact', 'Nusrat al-Din Muhammad', '努斯拉特丁·穆罕默德', 'son of Eldiguz; ruled from Hamadan', '埃尔迪居兹之子；驻哈马丹'),
        ('R008745', 'Qizil Arslan', '克孜勒·阿尔斯兰', 1186, 1191, 'exact', 'exact', 'Muzaffar al-Din Uthman', '穆扎法尔丁·奥斯曼', 'son of Eldiguz; deposed Toghrul III and proclaimed himself sultan; assassinated (1191)', '埃尔迪居兹之子；废图格里勒三世并自称苏丹；遇刺（1191年）'),
        ('R008746', 'Nusrat al-Din Abu Bakr', '努斯拉特丁·阿布·伯克尔', 1191, 1210, 'exact', 'exact', '', '', 'son of Jahan Pahlavan; beaten at Shamkor (1195); took Maragha (1208)', '贾汉·帕拉万之子；败于沙姆科尔（1195年）；取马拉盖（1208年）'),
        ('R008747', 'Muzaffar al-Din Uzbek', '穆扎法尔丁·乌兹别克', 1210, 1225, 'exact', 'exact', '', '', 'son of Jahan Pahlavan; Khwarazmian vassal from 1217; lost Tabriz to Jalal al-Din (1225)', '贾汉·帕拉万之子；1217年起为花剌子模附庸；失大不里士于扎兰丁（1225年）')]:
    R(ELD, rid, en, zh, s, e, AT, sp=sp, ep=ep, lst=LE, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + IADH)
R(ELD, None, 'Qutluq Inanch', '忽都鲁·伊南奇', 1191, 1193, AT, role='rival_claimant', sp='exact', ep='circa', cert='disputed', lst=LE,
  x_en='stepson of Jahan Pahlavan; contested the inheritance with Abu Bakr and was killed', x_zh='贾汉·帕拉万之继子；与阿布·伯克尔争继承而被杀', src=W)

# --- Atabegs of Yazd (Bosworth, New Islamic Dynasties no. 104)
LY = ('Bosworth, New Islamic Dynasties no. 104; enwiki "Atabegs of Yazd"', '博斯沃思《新伊斯兰王朝》第104号；英文维基“亚兹德阿塔贝格”')
for rid, en, zh, s, e, sp, xe, xz in [
        ('R008874', 'Rukn al-Din Sam ibn Wardanruz', '鲁克丁·萨姆·本·瓦尔丹鲁兹', 1141, 1188, 'circa', 'appointed by Sanjar c. 1141; died 590/1194 after Langar had succeeded', '约1141年为桑贾尔所任命；兰加尔继位后于伊历590年／1194年卒'),
        ('R008875', "Izz al-Din Langar ibn Wardanruz", '伊兹丁·兰加尔·本·瓦尔丹鲁兹', 1188, 1207, 'circa', 'succeeded in his father\'s lifetime and reigned nearly twenty years', '于其父生前继位，在位近二十年'),
        ('R008876', "Muhyi al-Din Wardanruz ibn Langar", '穆赫伊丁·瓦尔丹鲁兹·本·兰加尔', 1207, 1219, 'exact', '', ''),
        ('R008877', 'Qutb al-Din Isfahsalar ibn Langar', '忽都不丁·伊斯法萨拉尔·本·兰加尔', 1219, 1229, 'exact', '', ''),
        ('R008878', 'Mahmud Shah ibn Isfahsalar', '马哈茂德沙·本·伊斯法萨拉尔', 1229, 1241, 'exact', '', ''),
        ('R008879', 'Salghur Shah ibn Mahmud Shah', '萨鲁尔沙·本·马哈茂德沙', 1241, 1252, 'exact', '', ''),
        ('R008880', 'Toghan Shah ibn Salghur Shah', '托干沙·本·萨鲁尔沙', 1252, 1272, 'exact', '', ''),
        ('R008881', "Ala al-Dawla ibn Toghan Shah", '阿拉·道莱·本·托干沙', 1272, 1275, 'exact', '', ''),
        ('R008882', 'Yusuf Shah ibn Toghan Shah', '优素福沙·本·托干沙', 1275, 1297, 'exact', 'defied Ghazan and fled to Sistan (1297); his son Hajji Shah held Yazd c. 1315–1318 (the nominal end)', '抗命合赞，逃往锡斯坦（1297年）；其子哈吉沙约1315—1318年据亚兹德（名义终止）')]:
    R(YAZ, rid, en, zh, s, e, AT, sp=sp, lst=LY, x_en=xe, x_zh=xz, src='enwiki;' + BNYZ)
d.delete_ruler('R008883', reason='Hajji Shah (c. 1315–1319) falls after the polity\'s end in 1297 (S202 D4 a); named in the span note and in Yusuf Shah\'s row', source=BNYZ)
DROP.add('R008883')

# --- Salghurids (enwiki "Salghurids"; Iranica "Atābakān-e Fārs", "Ābeš Ḵātūn"; Britannica)
LF = ('enwiki "Salghurids"; Iranica "Atābakān-e Fārs"', '英文维基“萨鲁尔朝”；伊朗百科全书“法尔斯阿塔贝格”')
for rid, en, zh, s, e, ep, cert, xe, xz in [
        ('R008913', 'Muzaffar al-Din Sonqur', '穆扎法尔丁·松库尔', 1148, 1161, 'exact', 'probable', 'expelled Boz-Aba and took Fars (Britannica: reigned 1148–61)', '逐博兹-阿巴而取法尔斯（大英百科全书：1148—61年在位）'),
        ('R008914', 'Muzaffar al-Din Zangi', '穆扎法尔丁·赞吉', 1161, 1178, 'circa', 'probable', 'brother of Sonqur; Britannica: to c. 1175', '松库尔之弟；大英百科全书：至约1175年'),
        ('R008915', 'Tekele ibn Zangi', '泰克勒·本·赞吉', 1178, 1198, 'exact', 'probable', 'succeeded after eliminating Sonqur\'s son Toghrul', '除松库尔之子图格里勒后继位'),
        ('R008916', "Sa'd I ibn Zangi", '萨德一世·本·赞吉', 1198, 1226, 'exact', 'probable', 'took part of Kerman; acknowledged the Khwarazmshahs; patron of Sa\'di', '取克尔曼之一部；奉花剌子模沙；萨迪之赞助人'),
        ('R008917', "Abu Bakr ibn Sa'd", '阿布·伯克尔·本·萨德', 1226, 1260, 'exact', 'probable', 'submitted to the Mongols (title Qutlugh Khan); took Bahrain (1235)', '降附蒙古（号忽都鲁汗）；取巴林（1235年）'),
        ('R008918', "Muhammad I ibn Sa'd", '穆罕默德一世·本·萨德', 1260, 1262, 'exact', 'probable', 'son of Sa\'d II, a child under his mother Terken Khatun', '萨德二世之子，在其母秃儿罕可敦之下之幼主'),
        ('R008919', 'Muhammad Shah ibn Salghur', '穆罕默德沙·本·萨鲁尔', 1262, 1263, 'exact', 'probable', 'deposed', '被废'),
        ('R008920', 'Saljuq Shah ibn Salghur', '塞尔柱沙·本·萨鲁尔', 1263, 1264, 'exact', 'probable', 'killed Terken Khatun and attacked the Mongol envoys; killed by the Mongols (1264)', '杀秃儿罕可敦并攻蒙古使团；为蒙古人所杀（1264年）'),
        ('R008921', 'Abish Khatun', '阿比什可敦', 1264, 1282, 'exact', 'probable', 'daughter of Sa\'d II, enthroned as a child (4 December 1264); married Möngke Temür (1272/73); named in the khutba and on coins; died in captivity at Tabriz (1286)', '萨德二世之女，幼年被立（1264年12月4日）；嫁忙哥帖木儿（1272/73年）；呼图白与钱币载其名；卒于大不里士囚中（1286年）')]:
    R(SAL, rid, en, zh, s, e, AT, ep=ep, cert=cert, lst=LF, x_en=xe, x_zh=xz, src='enwiki;' + IFAR)
R(SAL, None, "Sa'd II", '萨德二世', 1260, 1260, AT, lst=LF, x_en='son of Abu Bakr; died on his way back from Hülegü\'s court within weeks of his father', x_zh='阿布·伯克尔之子；自旭烈兀宫廷返回途中卒，距其父之死仅数周', src='enwiki;' + IFAR)
R(SAL, None, 'Möngke Temür', '忙哥帖木儿', 1273, 1282, PR, role='effective_ruler', sp='circa', lst=LF,
  x_en='son of Hülegü, husband of Abish Khatun; ruled Fars in her name (Iranica); died 1282', x_zh='旭烈兀之子，阿比什可敦之夫；以其名义治法尔斯（伊朗百科全书）；1282年卒', src='enwiki;' + IABK)

# --- Khorshidi dynasty (Iranica "Atābakān-e Lorestān"; KÜRE "Lur-ı Küçek"; enwiki)
LK = ('Iranica "Atābakān-e Lorestān"; KÜRE "Lur-ı Küçek"; enwiki "Khorshidi dynasty"', '伊朗百科全书“卢尔斯坦阿塔贝格”；KÜRE“小卢尔”；英文维基“霍尔希德朝”')
R(KHO, 'R009109', 'Shuja al-Din Khurshid', '舒贾丁·霍尔希德', 1184, 1224, AT, sp='circa', lst=LK, x_en='independent on Husam al-Din Shuhli\'s death; died 621/1224', x_zh='侯萨姆丁·舒赫利卒后独立；伊历621年／1224年卒', src='enwiki;' + ILOR)
for en, zh, s, e, sp, ep, cert, xe, xz in [
        ('Sayf al-Din Rostam', '赛夫丁·鲁斯塔姆', 1224, '', 'circa', '', 'probable', 'nephew of Khurshid, who killed Khurshid\'s son Badr; followed by his brothers Sharaf al-Din Abu Bakr and Izz al-Din Garshasp (no dates in the sources read)', '霍尔希德之侄，杀霍尔希德之子巴德尔；其弟谢雷夫丁·阿布·伯克尔与伊兹丁·加尔沙斯普相继（所读史料无年代）'),
        ('Husam al-Din Khalil', '侯萨姆丁·哈利勒', '', 1242, '', 'exact', 'probable', 'killed Garshasp; defeated by Sulayman Shah near Khorramabad and killed (640/1242; KÜRE also 643/1245-46)', '杀加尔沙斯普；于霍拉马巴德附近为苏莱曼沙所败而死（伊历640年／1242年；KÜRE亦作643年／1245—46年）'),
        ('Badr al-Din Mas\'ud', '巴德尔丁·马苏德', 1242, 1260, 'exact', 'exact', 'probable', 'brother of Khalil; came back with Hülegü; died 658/1260 (KÜRE 1242–1258)', '哈利勒之弟；随旭烈兀归来；伊历658年／1260年卒（KÜRE作1242—1258年）'),
        ('Taj al-Din Shah ibn Khalil', '塔吉丁·沙·本·哈利勒', 1260, 1278, 'exact', 'exact', 'probable', 'installed by Abaqa and executed on his order (677/1278-79)', '为阿八哈所立并依其命被处死（伊历677年／1278—79年）'),
        ('Falak al-Din Hasan', '法拉克丁·哈桑', 1278, 1293, 'exact', 'exact', 'probable', 'son of Badr al-Din Mas\'ud; ruled part of Luristan with his brother; deposed by Gaykhatu (692/1293)', '巴德尔丁·马苏德之子；与其弟分治卢尔斯坦；为海合都所废（伊历692年／1293年）'),
        ('Izz al-Din Husayn', '伊兹丁·侯赛因', 1278, 1293, 'exact', 'exact', 'probable', 'son of Badr al-Din Mas\'ud; ruled the crown domains; deposed by Gaykhatu', '巴德尔丁·马苏德之子；治王室领地；为海合都所废'),
        ('Jamal al-Din Khidr', '贾马勒丁·希德尔', 1293, 1294, 'exact', 'circa', 'disputed', 'son of Taj al-Din, appointed by Gaykhatu; killed near Khorramabad', '塔吉丁之子，为海合都所任；被杀于霍拉马巴德附近'),
        ('Husam al-Din Umar', '侯萨姆丁·欧麦尔', 1294, 1294, 'circa', 'circa', 'disputed', 'relied on the Mongol tribes; seen as a usurper and gave way', '倚蒙古诸部；被视为篡位者而让位'),
        ('Samsam al-Din Mahmud', '萨姆萨姆丁·马哈茂德', 1294, 1296, 'circa', 'exact', 'disputed', 'executed by Ghazan (695/1296)', '为合赞所杀（伊历695年／1296年）'),
        ('Izz al-Din Muhammad', '伊兹丁·穆罕默德', 1296, 1316, 'exact', 'circa', 'disputed', 'a minor; Öljaitü named his cousin Badr al-Din Mas\'ud atabeg over part of Luristan; to 716/1316-17 or 720/1320', '幼主；完者都命其堂兄巴德尔丁·马苏德为卢尔斯坦一部之阿塔贝格；至伊历716年／1316—17年或720年／1320年'),
        ('Dawlat Khatun', '道拉特可敦', 1316, 1320, 'circa', 'circa', 'disputed', 'widow of Izz al-Din Muhammad, the first woman to lead the emirate; handed power to her brother', '伊兹丁·穆罕默德之孀，首位主政之女性；交权于其弟'),
        ('Izz al-Din Husayn II', '伊兹丁·侯赛因二世', 1320, 1334, 'circa', 'circa', 'disputed', 'ruled fourteen years under Abu Sa\'id\'s decree (KÜRE, enwiki); Iranica has an Izz al-Din Mahmud to 730/1330', '依不赛因之诏统治十四年（KÜRE，英文维基）；伊朗百科全书作伊兹丁·马哈茂德至伊历730年／1330年'),
        ('Shuja al-Din Mahmud', '舒贾丁·马哈茂德', 1334, 1350, 'circa', 'exact', 'probable', 'killed by his own men (750/1349-50)', '为其部下所杀（伊历750年／1349—50年）'),
        ('Malik Izz al-Din', '马利克·伊兹丁', 1350, 1404, 'exact', 'exact', 'probable', 'aged twelve at accession; married daughters to Shah Shuja and Ahmad Jalayir; deported by Timur and released; executed on Timur\'s order (806/1403-04)', '即位时年十二；以女嫁沙·舒贾与艾哈迈德·札剌亦儿；为帖木儿所迁后获释；依帖木儿之命被杀（伊历806年／1403—04年）'),
        ('Sidi Ahmad', '西迪·艾哈迈德', 1405, 1413, 'exact', 'circa', 'probable', 'recovered the lands after Timur\'s death; to 815/1412-13 or 825/1422', '帖木儿卒后收复其地；至伊历815年／1412—13年或825年／1422年'),
        ('Shah Husayn Abbasi', '沙·侯赛因·阿巴斯', 1413, 1467, 'circa', 'circa', 'probable', 'brother of Sidi Ahmad; raided Hamadan, Golpayegan and Isfahan; killed at Shahrizor (871/1466-67 or 873/1468-69)', '西迪·艾哈迈德之弟；劫掠哈马丹、戈尔帕耶甘与伊斯法罕；战死于沙赫里佐尔（伊历871年／1466—67年或873年／1468—69年）'),
        ('Shah Rostam', '沙·鲁斯塔姆', 1467, '', 'circa', '', 'probable', 'son of Shah Husayn; supported Ismail I', '沙·侯赛因之子；支持伊斯玛仪一世'),
        ('Oghur', '奥古尔', '', 1534, '', 'circa', 'probable', 'son of Shah Rostam; while he campaigned with Tahmasp against Ubaydullah Khan (1533–1534) his brother Jahangir seized power', '沙·鲁斯塔姆之子；其随塔赫玛斯普征乌拜杜拉汗时（1533—1534年）其弟贾汉吉尔夺权'),
        ('Jahangir', '贾汉吉尔', 1534, 1543, 'circa', 'circa', 'probable', 'executed 949/1542-43', '伊历949年／1542—43年被处死'),
        ('Rostam Shah', '鲁斯塔姆沙', 1543, '', 'circa', '', 'disputed', 'son of Jahangir; imprisoned at Alamut by Tahmasp, released, and later shared the country with Muhammadi before taking refuge at the Safavid court', '贾汉吉尔之子；为塔赫玛斯普囚于阿拉穆特，获释后与穆罕默迪分治，后避居萨法维宫廷'),
        ('Muhammadi', '穆罕默迪', '', '', '', '', 'disputed', 'son of Jahangir; escaped from Alamut and conquered Luristan; submitted to Murad III after 1577 for Mandali, Badra, Jassan and Tursaq, then returned to Safavid allegiance; died before 1587 (Shahverdi was invested by Mohammad Khodabanda)', '贾汉吉尔之子；自阿拉穆特逃出并征服卢尔斯坦；1577年后降穆拉德三世以得曼达利、巴德拉、贾桑与图尔萨克，复归萨法维；卒于1587年前（沙赫韦尔迪受穆罕默德·胡达班达册封）'),
        ]:
    if s == '' and e == '':
        R(KHO, None, en, zh, 1578, '', AT, sp='floruit', cert=cert, lst=LK, x_en=xe, x_zh=xz, src='enwiki;' + ILOR)
    else:
        R(KHO, None, en, zh, s, e, AT, sp=sp or 'exact', ep=ep or 'exact', cert=cert, lst=LK, x_en=xe, x_zh=xz, src='enwiki;' + ILOR)
R(KHO, 'R009110', 'Shahverdi', '沙赫韦尔迪', '', 1597, AT, ep='exact', lst=LK,
  x_en='son of Muhammadi, invested by Mohammad Khodabanda (r. 1578–1587); married to a Safavid princess; fled to Baghdad, pardoned (1594/95), rebelled again and was executed by Abbas I (1006/1597-98)',
  x_zh='穆罕默迪之子，受穆罕默德·胡达班达（1578—1587年在位）册封；娶萨法维公主；逃往巴格达，获赦（1594/95年），再叛，为阿拔斯一世所杀（伊历1006年／1597—98年）', src='enwiki;' + ILOR)

# --- Qutlugh-Khanids (enwiki "Qutlugh-Khanids", after Minorsky)
LQ = ('enwiki "Qutlugh-Khanids"', '英文维基“忽都鲁汗朝”')
for rid, en, zh, s, e, tt, ep, cert, xe, xz in [
        ('R009416', 'Buraq Hajib', '八剌·哈只卜', 1222, 1235, SU, 'circa', 'probable', 'Qara Khitai officer; took Kerman (1222); titled Qutlugh Khan by Jalal al-Din; died 1234/35', '西辽军官；取克尔曼（1222年）；扎兰丁授忽都鲁汗之号；1234/35年卒'),
        ('R009417', 'Qutb al-Din Muhammad', '忽都不丁·穆罕默德', 1235, 1235, KH, 'exact', 'probable', 'nephew of Buraq Hajib; first reign', '八剌·哈只卜之侄；第一次在位'),
        ('R009418', 'Rukn al-Din Mubarak Khwaja', '鲁克丁·穆巴拉克·霍贾', 1235, 1252, KH, 'exact', 'probable', 'son of Buraq Hajib, confirmed by Ögedei', '八剌·哈只卜之子，得窝阔台确认'),
        ('R009419', 'Qutb al-Din Muhammad', '忽都不丁·穆罕默德', 1252, 1257, KH, 'exact', 'probable', 'second reign, by Möngke\'s decision', '第二次在位，出自蒙哥之决定'),
        ('R009420', 'Muzaffar al-Din Hajjaj', '穆扎法尔丁·哈贾吉', 1257, 1267, SU, 'circa', 'probable', 'son of Qutb al-Din, nominal co-ruler with his mother Kutlugh Turkan; fled to Delhi', '忽都不丁之子，与其母忽都鲁·秃儿罕名义共治；出奔德里'),
        ('R009421', 'Kutlugh Turkan', '忽都鲁·秃儿罕', 1257, 1282, KT, 'exact', 'probable', 'widow of Qutb al-Din; married her daughter Padishah Khatun to Abaqa', '忽都不丁之孀；以其女帕迪沙可敦嫁阿八哈'),
        ('R009422', 'Jalal al-Din Suyurghatmish', '贾拉勒丁·苏尤尔加特米什', 1282, 1292, SU, 'exact', 'probable', 'son of Qutb al-Din', '忽都不丁之子'),
        ('R009423', 'Safwat al-Din Padishah Khatun', '萨夫瓦特丁·帕迪沙可敦', 1292, 1295, KT, 'exact', 'probable', 'daughter of Qutb al-Din and Kutlugh Turkan, widow of Abaqa and wife of Gaykhatu', '忽都不丁与忽都鲁·秃儿罕之女，阿八哈之孀、海合都之妻'),
        ('R009424', 'Kurdujin Khatun', '库尔杜津可敦', 1295, 1295, KT, 'exact', 'probable', 'daughter of Möngke Temür and Abish Khatun', '忙哥帖木儿与阿比什可敦之女'),
        ('R009425', 'Muzaffar al-Din Muhammad Shah', '穆扎法尔丁·穆罕默德沙', 1295, 1304, SU, 'exact', 'probable', 'son of Hajjaj; his coins name Ghazan as overlord; rebels Yuluk Shah (1295) and Suyuk Shah (1301–1302)', '哈贾吉之子；其钱币以合赞为宗主；叛者尤卢克沙（1295年）与苏尤克沙（1301—1302年）'),
        ('R009426', 'Qutb al-Din Shah Jahan', '忽都不丁·沙贾汗', 1304, 1306, SU, 'exact', 'probable', 'removed by Öljaitü for unpaid dues; escaped to Shiraz', '因欠贡为完者都所废；逃往设拉子')]:
    R(QKH, rid, en, zh, s, e, tt, ep=ep, cert=cert, lst=LQ, x_en=xe, x_zh=xz, src=W)

# --- Mihrabanids (enwiki "Mihrabanids" and the maliks' articles, after Bosworth 1994)
LM = ('enwiki "Mihrabanids" (after Bosworth 1994)', '英文维基“米赫拉班朝”（据博斯沃思1994年）')
for rid, en, zh, s, e, sp, ep, xe, xz in [
        ('R009759', "Shams al-Din Ali ibn Mas'ud", '沙姆斯丁·阿里·本·马苏德', 1236, 1255, 'exact', 'exact', 'took control of Sistan after the Mongol subjugation; killed 1255', '蒙古征服后掌控锡斯坦；1255年被杀'),
        ('R009760', 'Nasir al-Din Muhammad', '纳西尔丁·穆罕默德', 1261, 1318, 'exact', 'exact', 'son of Mas\'ud\'s line (Abu\'l-Fath); the genealogy has 1255; took Quhistan by 1289', '马苏德一系（阿布·法特赫）；世系表作1255年；1289年前取库希斯坦'),
        ('R009761', 'Nusrat al-Din Muhammad', '努斯拉特丁·穆罕默德', 1318, 1330, 'exact', 'exact', 'the Tarikh-i Sistan ends in his reign (Iranica: 718–31/1318–31)', '《锡斯坦史》止于其在位期间（伊朗百科全书：伊历718—31年／1318—31年）'),
        ('R009762', 'Qutb al-Din Muhammad', '忽都不丁·穆罕默德', 1330, 1346, 'exact', 'exact', '', ''),
        ('R009763', 'Taj al-Din ibn Qutb al-Din', '塔吉丁·本·忽都不丁', 1346, 1350, 'exact', 'exact', '', ''),
        ('R009764', 'Jalal al-Din Mahmud', '贾拉勒丁·马哈茂德', 1350, 1352, 'exact', 'exact', '', ''),
        ('R009765', "Izz al-Din ibn Rukn al-Din Mahmud", '伊兹丁·本·鲁克丁·马哈茂德', 1352, 1380, 'exact', 'exact', '', ''),
        ('R009766', "Qutb al-Din ibn Izz al-Din", '忽都不丁·本·伊兹丁', 1380, 1383, 'exact', 'exact', 'submitted to Timur and sent Shah-i Shahan as hostage; imprisoned when Timur took Shahr-i Sistan (1383)', '降于帖木儿并遣沙希沙汉为质；帖木儿取锡斯坦城时被囚（1383年）'),
        ('R009767', "Taj al-Din Shah-i Shahan Abu'l Fath", '塔吉丁·沙希沙汉·阿布·法特赫', 1383, 1403, 'exact', 'exact', 'named governor by Timur; rebuilt the province and served on Timur\'s campaigns; died 1403', '为帖木儿任为总督；重建本省并从帖木儿出征；1403年卒'),
        ('R009768', "Qutb al-Din Muhammad ibn Shams al-Din Shah Ali", '忽都不丁·穆罕默德·本·沙姆斯丁·沙·阿里', 1403, 1419, 'exact', 'exact', 'appointed successor by Timur', '为帖木儿任为继承人'),
        ('R009769', "Shams al-Din Ali ibn Qutb al-Din", '沙姆斯丁·阿里·本·忽都不丁', 1419, 1439, 'exact', 'circa', 'died 1438 or 1439', '卒于1438或1439年'),
        ('R009770', 'Nizam al-Din Yahya', '尼扎姆丁·叶海亚', 1439, 1480, 'circa', 'exact', 'Timurid vassal; captured with Abu Sa\'id (1468); lost most of Sistan to Badi al-Zaman (c. 1478); died October 1480', '帖木儿家之附庸；与卜撒因同被擒（1468年）；约1478年失锡斯坦大部于巴迪·扎曼；1480年10月卒'),
        ('R009771', 'Shams al-Din Muhammad', '沙姆斯丁·穆罕默德', 1480, 1495, 'exact', 'circa', 'elected by the commanders; deposed', '由诸将推立；被废'),
        ('R009772', 'Sultan Mahmud ibn Nizam al-Din Yahya', '苏丹·马哈茂德·本·尼扎姆丁·叶海亚', 1495, 1537, 'circa', 'circa', 'drove out the Uzbeks (1510) and became a Safavid vassal; left Sistan for India when Tahmasp sent a wakil (c. 1537); died at Qazvin (c. 1543)', '逐乌兹别克人（1510年）并为萨法维附庸；塔赫玛斯普遣代理人后离锡斯坦赴印度（约1537年）；卒于加兹温（约1543年）')]:
    R(MIH, rid, en, zh, s, e, ML, sp=sp, ep=ep, lst=LM, x_en=xe, x_zh=xz, src='enwiki;' + BSAF)

# --- Bavandids, third line (enwiki "Bavand dynasty", Kinkhwariyya list; Madelung)
LB = ('enwiki "Bavand dynasty" (Kinkhwariyya)', '英文维基“巴旺德王朝”（金赫瓦里亚系）')
for rid, en, zh, s, e, sp, ep, xe, xz in [
        ('R004977', 'Ardashir II', '阿尔达希尔二世', 1238, 1249, 'circa', 'exact', 'restored the line after the Mongol invasion (1237/38)', '蒙古入侵后恢复此系（1237/38年）'),
        ('R004978', 'Muhammad', '穆罕默德', 1249, 1271, 'exact', 'exact', '', ''),
        ('R004979', 'Ali II', '阿里二世', 1271, 1271, 'exact', 'exact', '', ''),
        ('R004980', 'Yazdagird', '亚兹德吉尔德', 1271, 1300, 'exact', 'exact', 'the enwiki list now has 1271–1300 (the legacy row 1298)', '英文维基列表现作1271—1300年（旧数据作1298年）'),
        ('R004981', 'Shahriyar V', '沙赫里亚尔五世', 1300, 1310, 'exact', 'exact', '', ''),
        ('R004982', 'Shah-Kaykhusraw', '沙赫·凯霍斯劳', 1310, 1328, 'exact', 'exact', '', ''),
        ('R004983', 'Sharaf al-Muluk', '沙拉夫·穆鲁克', 1328, 1334, 'exact', 'exact', '', ''),
        ('R004984', 'Hasan II', '哈桑二世', 1334, 1349, 'exact', 'exact', 'murdered in his bath by the sons of Kiya Afrasiyab (1349)', '于浴中为基亚·阿弗拉西亚卜之子所杀（1349年）')]:
    R(BAV2, rid, en, zh, s, e, ISP, sp=sp, ep=ep, lst=LB, x_en=xe, x_zh=xz, src='enwiki;' + BBAV)

# --- Ilkhanate (enwiki "Ilkhanate"; Iranica, Britannica)
LI = ('enwiki "Ilkhanate"', '英文维基“伊儿汗国”')
for rid, en, zh, s, e, alt, altz, xe, xz in [
        ('R009939', 'Hülegü', '旭烈兀', 1260, 1265, 'Hulagu Khan', '旭烈兀汗', 'in Iran from 1256 as Möngke\'s commander; il-khan from 1260 (the polity\'s start); died 8 February 1265', '1256年起以蒙哥之统帅在伊朗；1260年起为伊儿汗（本政权之始）；1265年2月8日卒'),
        ('R009940', 'Abaqa', '阿八哈', 1265, 1282, 'Abaqa Khan', '阿八哈汗', 'son of Hülegü; beat Baraq at Herat (1270); died April 1282', '旭烈兀之子；于赫拉特败八剌（1270年）；1282年4月卒'),
        ('R009941', 'Ahmad Tekuder', '贴古迭儿', 1282, 1284, 'Tekuder', '帖古迭儿', 'son of Hülegü, a Muslim convert; overthrown and executed by Arghun (1284)', '旭烈兀之子，皈依伊斯兰；为阿鲁浑推翻并处死（1284年）'),
        ('R009942', 'Arghun', '阿鲁浑', 1284, 1291, '', '', 'son of Abaqa; sent embassies to Rome and the Western courts', '阿八哈之子；遣使罗马与西方诸宫廷'),
        ('R009943', 'Gaykhatu', '海合都', 1291, 1295, '', '', 'son of Abaqa; issued paper money at Tabriz (1294); murdered', '阿八哈之子；于大不里士发行纸币（1294年）；遇害'),
        ('R009944', 'Baydu', '拜都', 1295, 1295, '', '', 'grandson of Hülegü; overthrown by Ghazan', '旭烈兀之孙；为合赞推翻'),
        ('R009945', 'Ghazan', '合赞', 1295, 1304, 'Mahmud Ghazan', '马哈茂德·合赞', 'son of Arghun; converted to Islam (1295); reformed the fisc with Rashid al-Din', '阿鲁浑之子；皈依伊斯兰（1295年）；与拉施德丁改革财政'),
        ('R009946', 'Öljaitü', '完者都', 1304, 1316, 'Muhammad Khodabandeh', '穆罕默德·胡达班达', 'brother of Ghazan; built Soltaniyeh', '合赞之弟；建苏丹尼耶'),
        ('R009947', "Abu Sa'id", '不赛因', 1316, 1335, "Abu Sa'id Bahadur Khan", '不赛因·巴哈杜尔汗', 'son of Öljaitü; made peace with the Mamluks (1323); died without an heir (30 November 1335); Arpa Ke\'ün and the puppet khans after him are in the span note', '完者都之子；与马穆鲁克议和（1323年）；无嗣而卒（1335年11月30日）；其后之阿儿巴·克温与傀儡诸汗见时段注')]:
    R(ILK, rid, en, zh, s, e, IL, lst=LI, alt_en=alt, alt_zh=altz, x_en=xe, x_zh=xz, src='enwiki;' + IILK, cert='certain')

# --- Ahmadilis (Iranica "Atābakān-e Marāḡa"; enwiki "Ahmadilis")
LA = ('enwiki "Ahmadilis"; Iranica "Atābakān-e Marāḡa"', '英文维基“艾哈迈迪勒朝”；伊朗百科全书“马拉盖阿塔贝格”')
for en, zh, s, e, sp, ep, xe, xz in [
        ('Aq Sonqur Ahmadili', '阿克·松库尔·艾哈迈迪利', 1122, 1134, 'circa', 'exact', 'held Maragha by 516/1122-23; atabeg of the Seljuk prince Dawud; murdered by Assassins at Hamadan (1134)', '伊历516年／1122—23年已据马拉盖；塞尔柱王子达乌德之阿塔贝格；于哈马丹为阿萨辛派所杀（1134年）'),
        ('Nusrat al-Din Aq Sonqur II', '努斯拉特丁·阿克·松库尔二世', 1134, 1170, 'exact', 'circa', 'atabeg of a son of Muhammad b. Mas\'ud (1159); backed him against Arslan-Shah (1160); twice beat Eldiguz\'s son; the enwiki list ends 1169', '穆罕默德·本·马苏德之子之阿塔贝格（1159年）；拥之以抗阿尔斯兰沙（1160年）；两败埃尔迪居兹之子；英文维基列表止于1169年'),
        ('Falak al-Din', '法拉克丁', 1170, 1189, 'circa', 'circa', 'the enwiki list has 1173–1189', '英文维基列表作1173—1189年'),
        ('Ala al-Din Korpe Arslan', '阿拉丁·科尔佩·阿尔斯兰', 1189, 1208, 'circa', 'exact', 'died 604/1207-08', '伊历604年／1207—08年卒'),
        ('Arslan-Aba II', '阿尔斯兰-阿巴二世', 1208, 1209, 'exact', 'exact', 'a child; Maragha taken by Abu Bakr', '幼主；马拉盖为阿布·伯克尔所取'),
        ('Sulafa Khatun', '苏拉法可敦', 1209, 1225, 'exact', 'exact', 'held Ru\'in Dez; married Jalal al-Din, who administered her lands (1225)', '据鲁因堡；嫁扎兰丁，后者接管其地（1225年）')]:
    R(AHM, None, en, zh, s, e, AT, sp=sp, ep=ep, cert='disputed', lst=LA, x_en=xe, x_zh=xz, src='enwiki;' + IMAR)

# --- Shabankara (enwiki "Shabankara" list; Iranica "Fażlūya")
LSB = ('enwiki "Shabankara" (list of rulers)', '英文维基“沙班卡拉”（统治者列表）')
for en, zh, s, e, sp, ep, xe, xz in [
        ('Fadluya', '法德卢亚', 1062, 1071, 'exact', 'exact', 'Nizam al-Din Fadl Allah; ruled Fars from Jushnabad; taken by Nizam al-Mulk (1071; Iranica: died 470/1078); the enwiki list has 1030–1078', '尼扎姆丁·法德勒·阿拉；自朱什纳巴德治法尔斯；为尼扎姆·穆尔克所擒（1071年；伊朗百科全书：伊历470年／1078年卒）；英文维基列表作1030—1078年'),
        ('Nizam al-Din Mahmud', '尼扎姆丁·马哈茂德', 1071, 1080, 'circa', 'circa', 'the enwiki list has 1068–1080', '英文维基列表作1068—1080年'),
        ('Mubariz al-Din Hazarasp', '穆巴里兹丁·哈扎拉斯普', 1080, 1110, 'circa', 'circa', '', ''),
        ('Hasanwayh I', '哈桑瓦伊一世', 1110, 1160, 'circa', 'circa', 'the chief Abu\'l-Hasan Khusraw who refused homage (1116) belongs to these years', '拒不称臣之首领阿布·哈桑·胡斯劳（1116年）属此期间'),
        ('Mubariz al-Din I', '穆巴里兹丁一世', 1160, 1190, 'circa', 'circa', '', ''),
        ('Muzaffar al-Din Muhammad', '穆扎法尔丁·穆罕默德', 1190, 1260, 'circa', 'exact', 'killed when Hülegü destroyed Ij (1260); his brothers Qutb al-Din Mubariz and Nizam al-Din Mahmud took Kerman (1200)', '旭烈兀毁伊杰时被杀（1260年）；其兄弟忽都不丁·穆巴里兹与尼扎姆丁·马哈茂德取克尔曼（1200年）'),
        ('Qutb al-Din Mubariz II', '忽都不丁·穆巴里兹二世', 1260, 1261, 'exact', 'exact', '', ''),
        ('Nizam al-Din Hasanwayh II', '尼扎姆丁·哈桑瓦伊二世', 1261, 1264, 'exact', 'exact', '', ''),
        ('Nusrat al-Din Ibrahim', '努斯拉特丁·易卜拉欣', 1264, 1266, 'exact', 'exact', '', ''),
        ('Tayyibshah', '塔伊卜沙', 1266, 1282, 'circa', 'exact', 'the enwiki list has 1264–1282', '英文维基列表作1264—1282年'),
        ('Baha al-Din Ismail', '巴哈丁·伊斯玛仪', 1282, 1290, 'exact', 'exact', '', ''),
        ('Nizam al-Din', '尼扎姆丁', 1290, 1310, 'exact', 'circa', '', ''),
        ('Ardashir', '阿尔达希尔', 1310, 1355, 'circa', 'exact', 'refused the Muzaffarid Mubariz al-Din\'s orders and lost his country (1355)', '抗穆扎法尔家穆巴里兹丁之命而失其国（1355年）')]:
    R(SHA, None, en, zh, s, e, ML, sp=sp, ep=ep, cert='disputed', lst=LSB, x_en=xe, x_zh=xz, src='enwiki;' + IFAZ)

left = sorted(LEG_R - USED - DROP)
assert not left, left

# ------------------------------------------------------------------ 4. attributes (§7)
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
ABS, THEO = 'gov.mon.absolute', 'gov.theocracy'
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
PER = ('lang.persian', 'Persian, of the chancery, the court and the chronicles', '波斯语，文书、宫廷与史书之语言')
ARA = ('lang.classical_arabic', 'Arabic, of religion, law and some inscriptions', '阿拉伯语，宗教、律法与部分铭文之语言')
HOUSE = ('Hereditary atabegate (princely house) with its military household', '有军事扈从之世袭阿塔贝格政权（王公家族）')
MALIK = ('Hereditary rule of the maliks of Sistan with the nobles and commanders', '锡斯坦马利克与贵族、将领之世袭统治')
S(NIZ, ('Rule of the chief da\'is and from 1164 of the Nizari imams over a network of castles', '首席宣教师、1164年起尼扎里伊玛目对诸堡网络之统治'),
  [('place.alamut_castle', 0, 0, 'Alamut', '阿拉穆特')], [('rel.ismaili_islam', 'Nizari Ismaili Shia Islam', '什叶派伊斯玛仪派（尼扎里派）')], [PER],
  [('eth.persian', 'The Persian and Daylamite leadership of the da\'wa', '宣教之波斯与德莱木领导层'), ('eth.daylamite', 'The Daylamite highlanders of Rudbar', '鲁德巴尔之德莱木山民')], gov_t=THEO)
S(NAS, MALIK, [('place.zaranj', 0, 0, 'Zaranj (Shahr-i Sistan)', '扎兰季（锡斯坦城）')], [SU_], [PER], [('eth.persian', 'The Nasrid house, of Saffarid descent', '萨法尔家后裔之纳斯尔家')])
S(HAZ, HOUSE, [('place.izeh', 0, 0, 'Idaj (Izeh, later Malamir)', '伊扎季（伊泽，后称马拉米尔）')], [SU_], [PER, ('lang.luri', 'Luri, of the tribes', '卢尔语，诸部落之语言')],
  [('eth.kurdish', 'The Fadluyid house, of Kurdish origin (Iranica)', '库尔德出身之法德卢亚家（伊朗百科全书）'), ('eth.lur', 'The Lur tribes (Bakhtiari)', '卢尔诸部（巴赫蒂亚里）')])
S(ELD, HOUSE, [('place.nakhchivan', 0, 1175, 'Nakhchivan (with Barda)', '纳希切万（兼巴尔达）'), ('place.hamadan', 1175, 1191, 'Hamadan, seat of the Great Atabak', '哈马丹，大阿塔贝格之驻地'),
               ('place.tabriz', 1191, 0, 'Tabriz', '大不里士'), ('place.tabriz', 1175, 1191, 'Tabriz under Qizil Arslan', '克孜勒·阿尔斯兰时之大不里士', 'secondary')],
  [SU_], [PER, ARA], [('eth.turkic', 'The house of Qipchaq military-slave origin and its Turkish amirs', '钦察军奴出身之家族及其突厥诸埃米尔')])
S(YAZ, HOUSE, [('place.yazd', 0, 0, 'Yazd', '亚兹德')], [SU_], [PER], [('eth.persian', 'The Persian house of Wardanruz', '瓦尔丹鲁兹之波斯家族')])
S(SAL, HOUSE, [('place.shiraz', 0, 0, 'Shiraz', '设拉子')], [SU_], [PER, ARA], [('eth.turkmen', 'The Salghurid house, of the Salur Turkmen tribe', '萨鲁尔土库曼部出身之萨鲁尔家')])
S(KHO, HOUSE, [('place.khorramabad', 0, 0, 'Khorramabad', '霍拉马巴德')], [SU_, ('rel.shia_islam', 'Shia Islam professed by the later rulers (Shahverdi)', '后期统治者所奉之什叶派（沙赫韦尔迪）', 'disputed')],
  [PER, ('lang.luri', 'Luri, of the tribes', '卢尔语，诸部落之语言')], [('eth.lur', 'The Khorshidi house of the Jangrui Lurs', '詹格鲁伊卢尔人之霍尔希德家')])
S(QKH, ('Hereditary sultanate of the Qutlugh Khans under Khwarazmian and Mongol overlordship', '花剌子模与蒙古宗主下之忽都鲁汗世袭苏丹政权'), [('place.kerman', 0, 0, 'Kerman (Bardasir)', '克尔曼（巴尔达西尔）')],
  [SU_], [PER], [('eth.khitan', 'The house of Buraq Hajib, of Qara Khitai origin', '出自西辽之八剌·哈只卜家')])
S(MIH, MALIK, [('place.zaranj', 0, 0, 'Shahr-i Sistan (Zaranj)', '锡斯坦城（扎兰季）')], [SU_], [PER], [('eth.persian', 'The Mihrabanid house, of Saffarid descent', '萨法尔家后裔之米赫拉班家')])
S(BAV2, ('Hereditary rule of the Bavandid ispahbadhs', '巴旺德伊斯帕赫巴德之世袭统治'), [('place.amol', 0, 0, 'Amol', '阿莫勒')],
  [('rel.shia_islam', 'Twelver Shia Islam of the later Bavandids (enwiki)', '后期巴旺德家之十二伊玛目派（英文维基）')], [PER, ('lang.mazanderani', 'Mazanderani, of Tabaristan', '马赞德兰语，塔巴里斯坦之语言')],
  [('eth.persian', 'The Bavandid house, claiming Sasanian descent', '自称萨珊后裔之巴旺德家')])
S(ILK, ('Mongol khanate of the house of Hülegü with Persian viziers', '旭烈兀家之蒙古汗国，用波斯维齐尔'),
  [('place.maragheh', 0, 1265, 'Maragha', '马拉盖'), ('place.tabriz', 1265, 1306, 'Tabriz', '大不里士'), ('place.soltaniyeh', 1306, 0, 'Soltaniyeh', '苏丹尼耶')],
  [], [PER, ('lang.middle_mongol', 'Middle Mongol, of the khans and the army', '中古蒙古语，诸汗与军队之语言')], [('eth.mongol', 'The house of Hülegü and the Mongol amirs', '旭烈兀家与蒙古诸埃米尔')])
att(ILK, 'religion', 'rel.sunni_islam', 'official', 1295, 1335, 'true', 'Islam of the khans from Ghazan\'s conversion (1295); Öljaitü turned to Twelver Shiism for a time',
    '合赞皈依（1295年）后诸汗之伊斯兰教；完者都一度转奉十二伊玛目派', sp='exact', ep='exact')
att(ILK, 'religion', 'rel.buddhism', 'official', 1260, 1295, 'false', 'Buddhism and the shamanist tradition of the early khans', '早期诸汗之佛教与萨满传统', sp='exact', ep='exact')
S(SHA, ('Hereditary rule of the Shabankara chiefs over their tribal districts', '沙班卡拉首领对其部落地区之世袭统治'), [('place.ij', 0, 0, 'Ij (Ig)', '伊杰（伊格）')], [SU_], [PER],
  [('eth.kurdish', 'The Ramani clan of the Shabankara Kurds', '沙班卡拉库尔德人之拉马尼氏')], )
S(AHM, HOUSE, [('place.maragheh', 0, 1209, 'Maragha', '马拉盖')], [SU_], [PER], [('eth.turkic', 'The Ahmadili house of Turkish military-slave origin', '突厥军奴出身之艾哈迈迪勒家')])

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
MEAS = {
    NIZ: [E(25, 1110, 0.17, 'the castles of Rudbar, Qumis and Quhistan with their valleys.', '鲁德巴尔、库米斯与库希斯坦诸堡及其谷地。'),
          E(28, 1140, 0.19, 'the castles of Rudbar, Lamasar, Qumis and Quhistan.', '鲁德巴尔、拉马萨尔、库米斯与库希斯坦诸堡。'),
          E(32, 1190, 0.23, 'the castles and the Quhistan towns.', '诸堡与库希斯坦诸城。'), E(30, 1230, 0.215, 'the castles and the Quhistan towns.', '诸堡与库希斯坦诸城。')],
    NAS: [E(60, 1060, 0.36, 'Sistan and the lower Helmand.', '锡斯坦与赫尔曼德河下游。'), E(65, 1140, 0.38, 'Sistan with Bust and Zamindawar at times.', '锡斯坦，时兼布斯特与扎敏达瓦尔。'),
          E(70, 1190, 0.41, 'Sistan and the Helmand valley.', '锡斯坦与赫尔曼德河谷。')],
    HAZ: [E(50, 1200, 0.31, 'Great Lorestan and Kuhgiluya.', '大卢尔斯坦与库吉卢亚。'), E(90, 1290, 0.47, 'Great Lorestan with Khuzestan and Golpayegan.', '大卢尔斯坦兼胡齐斯坦与戈尔帕耶甘。'),
          E(80, 1340, 0.45, 'Great Lorestan with Shushtar.', '大卢尔斯坦兼舒什塔尔。'), E(45, 1410, 0.27, 'Great Lorestan.', '大卢尔斯坦。')],
    ELD: [E(120, 1150, 1.2, 'Arran and Azerbaijan.', '阿兰与阿塞拜疆。'),
          E(450, 1170, 4.0, 'Arran, Azerbaijan, Jibal and Ray, with the sultan\'s realm they governed.', '阿兰、阿塞拜疆、吉巴勒与雷伊，含其代治之苏丹领地。'),
          E(200, 1205, 1.8, 'Azerbaijan, Arran and part of Jibal.', '阿塞拜疆、阿兰与吉巴勒之一部。')],
    YAZ: [E(40, 1180, 0.2, 'Yazd and its oases.', '亚兹德及其绿洲。'), E(42, 1270, 0.21, 'Yazd and its oases.', '亚兹德及其绿洲。')],
    SAL: [E(150, 1170, 1.45, 'Fars.', '法尔斯。'), E(210, 1240, 2.0, 'Fars, with Sirjan and the Gulf coast and islands.', '法尔斯，兼锡尔詹与海湾沿岸诸岛。'),
          E(160, 1270, 1.6, 'Fars.', '法尔斯。')],
    KHO: [E(30, 1220, 0.19, 'Little Lorestan.', '小卢尔斯坦。'), E(35, 1300, 0.22, 'Little Lorestan, between Hamadan and Shushtar at times.', '小卢尔斯坦，时达哈马丹与舒什塔尔之间。'),
          E(28, 1370, 0.18, 'Little Lorestan.', '小卢尔斯坦。'), E(33, 1450, 0.21, 'Little Lorestan.', '小卢尔斯坦。'),
          E(36, 1580, 0.235, 'Luristan with Mandali and Badra for a time.', '卢尔斯坦，一度兼曼达利与巴德拉。')],
    QKH: [E(170, 1240, 0.5, 'Kerman.', '克尔曼。'), E(180, 1280, 0.55, 'Kerman.', '克尔曼。')],
    MIH: [E(75, 1300, 0.4, 'Sistan with Quhistan.', '锡斯坦兼库希斯坦。'), E(65, 1360, 0.35, 'Sistan.', '锡斯坦。'), E(55, 1420, 0.28, 'Sistan under the Timurids.', '帖木儿治下之锡斯坦。'),
          E(40, 1500, 0.22, 'Sistan and the southern fortresses.', '锡斯坦与南部诸堡。')],
    BAV2: [E(15, 1250, 0.19, 'eastern Mazandaran around Amol.', '阿莫勒周边之东马赞德兰。'), E(18, 1310, 0.23, 'Mazandaran around Amol and Sari.', '阿莫勒与萨里周边之马赞德兰。')],
    ILK: [E(3500, 1270, 14, 'Iran, Iraq, Azerbaijan, the Caucasus and eastern Anatolia (no Cliopatria polygon before 1294).', '伊朗、伊拉克、阿塞拜疆、高加索与安纳托利亚东部（1294年前无Cliopatria多边形）。'),
          E(3600, 1290, 14.5, 'Iran, Iraq, the Caucasus and Anatolia.', '伊朗、伊拉克、高加索与安纳托利亚。'),
          G(3941, 1300, 15, 'Ilkhanate', '1294–1304'), G(3710, 1320, 15.5, 'Ilkhanate', '1314–1332')],
    SHA: [E(150, 1065, 1.13, 'Fars under Fadluya.', '法德卢亚治下之法尔斯。'), E(20, 1120, 0.115, 'the Shabankara districts of eastern Fars.', '法尔斯东部之沙班卡拉诸区。'),
          E(25, 1200, 0.145, 'Ij, Darabgird and the districts of eastern Fars.', '伊杰、达拉卜吉尔德与法尔斯东部诸区。'), E(24, 1300, 0.14, 'the Ilkhanid province of Shabankara.', '伊儿汗国之沙班卡拉省。')],
    AHM: [E(12, 1140, 0.095, 'Maragha and its district.', '马拉盖及其地区。'), E(15, 1180, 0.108, 'Maragha with Tabriz for a time.', '马拉盖，一度兼大不里士。'),
          E(1.5, 1215, 0.012, 'the castle of Ru\'in Dez and its district.', '鲁因堡及其地区。')]}
GRADED = LEGA + [SHA, AHM]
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
# Nizaris
ev('Seizure of Alamut', '夺取阿拉穆特', 'evt.revolt', 1090, 1090, [(NIZ, 'party', 'start'), (SEL, 'affected', '')],
   'Hasan-i Sabbah took the castle of Alamut from its Zaydi lord (4 September 1090), beginning the Nizari state.', '哈桑·萨巴赫自其栽德派堡主手中取阿拉穆特堡（1090年9月4日），尼扎里国由此而始。',
   place_id='place.alamut_castle', certainty='certain')
ev('Assassination of Nizam al-Mulk', '尼扎姆·穆尔克遇刺', 'evt.assassination', 1092, 1092, [(SEL, 'affected', ''), (NIZ, 'party', '')],
   'The Seljuk vizier Nizam al-Mulk was murdered near Nihavand (14 October 1092), an act attributed to a Nizari fida\'i.', '塞尔柱维齐尔尼扎姆·穆尔克于尼哈万德附近遇刺（1092年10月14日），归于一名尼扎里刺客。')
ev('Proclamation of the qiyama', '宣布“复活”', 'evt.religious', 1164, 1164, [(NIZ, 'party', '')],
   'Hasan II proclaimed the qiyama (resurrection) at Alamut (8 August 1164), abrogating the sharia for the Nizaris.', '哈桑二世于阿拉穆特宣布“复活”（1164年8月8日），为尼扎里派废除教法。')
ev('Return of the Nizaris to the sharia', '尼扎里派重归教法', 'evt.religious', 1210, 1210, [(NIZ, 'party', 'phase')],
   'Hasan III repudiated the qiyama, ordered the Sunni sharia and was recognised by the caliph al-Nasir.', '哈桑三世摒弃“复活”，令行逊尼教法，并得哈里发纳西尔承认。')
ev('Mongol conquest of the Nizari castles', '蒙古征服尼扎里诸堡', 'evt.siege', 1256, 1256, [(NIZ, 'affected', 'end'), (MON, 'party', '')],
   'Hülegü took the castles of Quhistan and Rudbar; Khurshah surrendered and Alamut capitulated (19 November 1256, Iranica); Gerdkuh held out until 1270.', '旭烈兀取库希斯坦与鲁德巴尔诸堡；呼尔沙投降，阿拉穆特开城（1256年11月19日，伊朗百科全书）；吉尔德库赫坚守至1270年。',
   src='enwiki;' + IHUL, place_id='place.alamut_castle', certainty='certain')
# Eldiguzids, Ahmadilis
ev('Installation of Arslan-Shah', '拥立阿尔斯兰沙', 'evt.succession', 1160, 1160, [(ELD, 'party', 'phase'), (SEL, 'affected', ''), (AHM, 'affected', 'phase')],
   'After Sulayman-Shah\'s death the amirs invited Eldiguz to install his stepson Arslan-Shah at Hamadan; Aq Sonqur II of Maragha backed a rival prince.', '苏莱曼沙卒后，诸埃米尔请埃尔迪居兹于哈马丹拥立其继子阿尔斯兰沙；马拉盖之阿克·松库尔二世拥立对立王子。', src='enwiki;' + IADH)
ev('Murder of Qizil Arslan', '克孜勒·阿尔斯兰遇刺', 'evt.assassination', 1191, 1191, [(ELD, 'affected', 'phase'), (SEL, 'affected', '')],
   'Qizil Arslan, who had deposed Toghrul III and proclaimed himself sultan, was assassinated; his nephews divided the inheritance.', '废图格里勒三世并自称苏丹之克孜勒·阿尔斯兰遇刺；其诸侄瓜分遗产。', src='enwiki;' + IADH)
ev('Battle of Shamkor', '沙姆科尔之战', 'evt.battle', 1195, 1195, [(GEO, 'party', ''), (SHI, 'party', ''), (ELD, 'affected', '')],
   'David Soslan\'s Georgian army defeated the atabeg Abu Bakr at Shamkor and installed a protégé at Ganja for a year.', '大卫·索斯兰之格鲁吉亚军于沙姆科尔败阿塔贝格阿布·伯克尔，并于占贾立一傀儡一年。')
ev('Eldiguzid capture of Maragha', '埃尔迪居兹家取马拉盖', 'evt.siege', 1209, 1209, [(ELD, 'party', ''), (AHM, 'affected', 'phase')],
   'After Ala al-Din Korpe Arslan\'s death Abu Bakr took Maragha (604/1207-08 or 605/1208-09); the Ahmadilis kept Ru\'in Dez.', '阿拉丁·科尔佩·阿尔斯兰卒后阿布·伯克尔取马拉盖（伊历604年／1207—08年或605年／1208—09年）；艾哈迈迪勒家保鲁因堡。', src='enwiki;' + IMAR,
   place_id='place.maragheh', certainty='disputed')
ev('Khwarazmian conquest of Azerbaijan', '花剌子模征服阿塞拜疆', 'evt.invasion', 1225, 1225, [(KHW, 'party', ''), (ELD, 'affected', 'end'), (AHM, 'affected', 'end')],
   'Jalal al-Din took Tabriz (25 July 1225), ending the Eldiguzids, and married Sulafa Khatun, taking over Ru\'in Dez.', '扎兰丁取大不里士（1225年7月25日），埃尔迪居兹家告终；又娶苏拉法可敦，接管鲁因堡。', src='enwiki;' + IADH, place_id='place.tabriz')
# Fars, Yazd, Kerman, Shabankara
ev('Fadluya\'s seizure of Fars', '法德卢亚夺取法尔斯', 'evt.revolt', 1062, 1062, [(SHA, 'party', 'start'), (BUY, 'affected', 'end')],
   'Fadluya rebelled against the last Buyid of Fars, Abu Mansur Fulad Sutun, and killed him with his mother (1062).', '法德卢亚叛法尔斯末代白益君主阿布·曼苏尔·富拉德·苏屯，并杀之及其母（1062年）。', src='enwiki;' + IFAZ, certainty='disputed')
ev('Capture of Fadluya', '法德卢亚被擒', 'evt.siege', 1071, 1071, [(SHA, 'affected', 'phase'), (SEL, 'party', '')],
   'Nizam al-Mulk besieged and captured Fadluya; Seljuk governors took over Fars (Iranica gives his death as 1078).', '尼扎姆·穆尔克围擒法德卢亚；塞尔柱总督接管法尔斯（伊朗百科全书记其卒于1078年）。', src='enwiki;' + IFAZ, certainty='disputed')
ev('Sonqur\'s seizure of Fars', '松库尔夺取法尔斯', 'evt.revolt', 1148, 1148, [(SAL, 'party', 'start'), (SEL, 'affected', '')],
   'Muzaffar al-Din Sonqur expelled the atabeg Boz-Aba\'s line and took Fars amid the revolts against Sultan Mas\'ud.', '穆扎法尔丁·松库尔于反苏丹马苏德诸叛乱中逐阿塔贝格博兹-阿巴一系而取法尔斯。', src='enwiki;' + BSAL)
ev('Sack of Ij', '屠伊杰', 'evt.siege', 1260, 1260, [(SHA, 'affected', 'phase'), (ILK, 'party', '')],
   'Hülegü\'s army destroyed Ij and killed the Shabankara chief Muzaffar al-Din Muhammad.', '旭烈兀之军毁伊杰，杀沙班卡拉首领穆扎法尔丁·穆罕默德。', src='enwiki', place_id='place.ij', certainty='disputed')
ev('Buraq Hajib\'s seizure of Kerman', '八剌·哈只卜夺取克尔曼', 'evt.revolt', 1222, 1222, [(QKH, 'party', 'start'), (KHW, 'affected', '')],
   'Buraq Hajib, a Qara Khitai officer in Khwarazmian service, seized Kerman from Ghiyath al-Din Pir-Shah\'s governor and held it on his own account.', '服事花剌子模之西辽军官八剌·哈只卜自吉亚斯丁·皮尔沙之总督手中夺取克尔曼，自行据之。', place_id='place.kerman')
ev('Accession of Kutlugh Turkan', '忽都鲁·秃儿罕即位', 'evt.succession', 1257, 1257, [(QKH, 'party', 'phase')],
   'On Qutb al-Din\'s death his widow Kutlugh Turkan took power in Kerman with the Mongols\' approval.', '忽都不丁卒，其孀忽都鲁·秃儿罕经蒙古认可掌克尔曼之权。')
ev('Deposition of Qutb al-Din Shah Jahan', '忽都不丁·沙贾汗被废', 'evt.annexation', 1306, 1306, [(QKH, 'affected', 'end'), (ILK, 'party', '')],
   'Öljaitü removed the last Qutlugh Khan for unpaid dues and appointed Nasir al-Din Muhammad b. Burhan governor of Kerman.', '完者都以欠贡废末代忽都鲁汗，并任纳西尔丁·穆罕默德·本·布尔汗为克尔曼总督。', place_id='place.kerman')
ev('Revolt of Yusuf Shah of Yazd', '亚兹德优素福沙之叛', 'evt.revolt', 1297, 1297, [(YAZ, 'affected', 'end'), (ILK, 'party', '')],
   'Yusuf Shah defied Ghazan; Muhammad Idaji\'s army of 30,000 took Yazd and the atabeg fled to Sistan.', '优素福沙抗命合赞；穆罕默德·伊达吉三万骑取亚兹德，阿塔贝格出奔锡斯坦。', src='enwiki;' + IYAZ, place_id='place.yazd')
ev('Death of Möngke Temür', '忙哥帖木儿之死', 'evt.annexation', 1282, 1282, [(SAL, 'affected', 'end'), (ILK, 'party', '')],
   'On the death of Abish Khatun\'s husband Möngke Temür the Ilkhans took direct control of Fars.', '阿比什可敦之夫忙哥帖木儿卒，伊儿汗直接控制法尔斯。', src='enwiki;' + BSAL, place_id='place.shiraz')
ev('Muzaffarid conquest of Shabankara', '穆扎法尔家征服沙班卡拉', 'evt.invasion', 1355, 1355, [(MUZ, 'party', ''), (SHA, 'affected', 'end')],
   'Mubariz al-Din sent his son Mahmud against the chief Ardashir, who had refused his orders, and annexed Shabankara.', '穆巴里兹丁遣其子马哈茂德讨抗命之首领阿尔达希尔，并吞沙班卡拉。', certainty='disputed')
# Lorestan
ev('Execution of Afrasiyab I', '阿弗拉西亚卜一世被杀', 'evt.assassination', 1296, 1296, [(HAZ, 'affected', ''), (ILK, 'party', '')],
   'Ghazan had the Hazaraspid atabeg Afrasiyab I executed (26 October 1296) after his revolt.', '合赞于其叛后处死哈扎拉斯普阿塔贝格阿弗拉西亚卜一世（1296年10月26日）。', src='enwiki;' + ILOR)
ev('Timur\'s invasion of Luristan', '帖木儿入侵卢尔斯坦', 'evt.invasion', 1386, 1386, [(TIM, 'party', ''), (KHO, 'affected', '')],
   'Timur marched on the raiding Lurs, laid waste Borujerd and razed the fortress of Khorramabad.', '帖木儿进讨劫掠之卢尔人，蹂躏博鲁杰尔德并夷平霍拉马巴德要塞。', src='enwiki;' + ILOR, place_id='place.khorramabad')
ev('End of the Hazaraspids', '哈扎拉斯普朝之终', 'evt.annexation', 1424, 1424, [(HAZ, 'affected', 'end'), (TIM, 'party', '')],
   'Ghiyath al-Din murdered Shah Husayn; Shahrukh expelled him the same year and took Great Lorestan.', '吉亚斯丁弑沙·侯赛因；沙哈鲁同年逐之并取大卢尔斯坦。', src='enwiki;' + ILOR, place_id='place.izeh')
ev('Execution of Shahverdi', '沙赫韦尔迪被杀', 'evt.annexation', 1597, 1597, [(KHO, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Abbas I executed the last Khorshidi atabeg Shahverdi after his second revolt and gave Luristan to a governor.', '沙阿拔斯一世于末代霍尔希德阿塔贝格沙赫韦尔迪再叛后杀之，并以卢尔斯坦授总督。', src='enwiki;' + ILOR, place_id='place.khorramabad')
# Sistan
ev('Timur\'s conquest of Sistan', '帖木儿征服锡斯坦', 'evt.siege', 1383, 1383, [(TIM, 'party', ''), (MIH, 'affected', 'phase')],
   'Timur besieged Shahr-i Sistan, imprisoned the malik Qutb al-Din, massacred the city and destroyed the dams; he named Shah-i Shahan governor.', '帖木儿围锡斯坦城，囚马利克忽都不丁，屠城并毁堤坝；立沙希沙汉为总督。', place_id='place.zaranj')
ev('Loss of Sistan to Badi al-Zaman', '锡斯坦失于巴迪·扎曼', 'evt.annexation', 1478, 1478, [(MIH, 'affected', 'phase'), (TIM, 'party', '')],
   'Husayn Bayqara revoked Nizam al-Din Yahya\'s grant of Sistan and gave it to his son Badi al-Zaman; the malik withdrew to the southern fortresses and was repulsed at Zirih.',
   '侯赛因·拜哈拉撤销尼扎姆丁·叶海亚之锡斯坦封授，转授其子巴迪·扎曼；马利克退守南部诸堡，于齐里赫被击退。', start_precision='circa', end_precision='circa')
ev('Mihrabanid submission to Ismail I', '米赫拉班家降附伊斯玛仪一世', 'evt.treaty', 1510, 1510, [(MIH, 'party', ''), (SAF, 'party', '')],
   'After beating the Uzbeks Sultan Mahmud went to Ismail I at Herat and became his vassal, accepting a wakil, a Qizilbash army and Shi\'i rites.', '败乌兹别克人后苏丹·马哈茂德赴赫拉特见伊斯玛仪一世而为其附庸，接受代理人、红头军与什叶派礼仪。')
ev('Safavid takeover of Sistan', '萨法维接管锡斯坦', 'evt.annexation', 1537, 1537, [(MIH, 'affected', 'end'), (SAF, 'party', '')],
   'Shah Tahmasp sent a wakil with direct control of four districts; Sultan Mahmud left for India and Sistan was ruled by Safavid wakils.', '沙塔赫玛斯普遣代理人直辖四区；苏丹·马哈茂德赴印度，锡斯坦由萨法维代理人统治。', src='enwiki;' + ISIS, start_precision='circa', end_precision='circa')
ev('Inaltigin\'s capture of Sistan', '伊纳尔提金取锡斯坦', 'evt.invasion', 1225, 1225, [(NAS, 'affected', 'end'), (KHW, 'party', '')],
   'The Khwarazmian commander Inaltigin took Sistan after the struggles among Harb\'s heirs and killed Uthman Shah.', '花剌子模将领伊纳尔提金于哈尔布诸后嗣相争之后取锡斯坦并杀奥斯曼沙。', src='enwiki;' + BSAF, certainty='disputed')
# Bavandids
ev('Murder of Hasan II of Tabaristan', '塔巴里斯坦哈桑二世遇害', 'evt.assassination', 1349, 1349, [(BAV2, 'affected', 'end'), (AFR, 'party', '')],
   'After executing his vizier Jalal b. Ahmad Jal, the ispahbadh Hasan II was murdered in his bath by the sons of Kiya Afrasiyab, who took Amol.', '伊斯帕赫巴德哈桑二世处死其维齐尔贾拉勒·本·艾哈迈德·贾勒后，于浴中为基亚·阿弗拉西亚卜之子所杀，后者取阿莫勒。', place_id='place.amol')
# Ilkhanate
d.link_event('E00578', ILK, role='party', marks='start', source=W)
ev('Battle of Ain Jalut', '艾因贾鲁特之战', 'evt.battle', 1260, 1260, [(MAM, 'party', ''), (ILK, 'affected', '')],
   'Qutuz\'s Mamluks defeated Kitbuqa\'s Mongol army in Galilee (3 September 1260), stopping the Ilkhanid advance into Syria and Egypt.', '忽秃斯之马穆鲁克军于加利利败怯的不花之蒙古军（1260年9月3日），阻伊儿汗进入叙利亚与埃及。', certainty='certain')
ev('Berke–Hülegü war', '别儿哥—旭烈兀之战', 'evt.war', 1262, 1266, [(GH, 'party', ''), (ILK, 'party', '')],
   'The Golden Horde and the Ilkhanate fought over Azerbaijan and the Caucasus; Hülegü was beaten on the Terek (1263).', '金帐汗国与伊儿汗国争阿塞拜疆与高加索；旭烈兀败于捷列克河（1263年）。')
ev('Gaykhatu\'s paper money', '海合都之纸币', 'evt.economic_crisis', 1294, 1294, [(ILK, 'affected', '')],
   'Gaykhatu issued Chinese-style paper money (chao) at Tabriz; trade stopped and the issue was withdrawn within months.', '海合都于大不里士发行中国式纸币（钞）；商业停滞，数月内收回。')
ev('Conversion of Ghazan', '合赞皈依', 'evt.conversion', 1295, 1295, [(ILK, 'party', 'phase')],
   'Ghazan professed Islam before taking the throne (June 1295); the Ilkhans were Muslim thereafter.', '合赞于即位前宣奉伊斯兰（1295年6月）；此后诸伊儿汗皆为穆斯林。', certainty='certain')
ev('Battle of Marj al-Saffar (1303)', '马吉·萨法尔之战（1303年）', 'evt.battle', 1303, 1303, [(MAM, 'party', ''), (ILK, 'affected', '')],
   'The Mamluks defeated Qutlughshah\'s Ilkhanid army south of Damascus (April 1303), ending Ghazan\'s Syrian campaigns.', '马穆鲁克于大马士革以南败忽都鲁沙之伊儿汗军（1303年4月），合赞之叙利亚征战告终。')
ev('Treaty of Aleppo (1323)', '阿勒颇和约（1323年）', 'evt.treaty', 1323, 1323, [(ILK, 'party', ''), (MAM, 'party', '')],
   'Abu Sa\'id and al-Nasir Muhammad made peace, ending sixty years of war between the Ilkhans and the Mamluks.', '不赛因与纳西尔·穆罕默德议和，结束伊儿汗与马穆鲁克六十年之战。')
ev('Death of Abu Sa\'id', '不赛因之死', 'evt.succession', 1335, 1335, [(ILK, 'affected', 'end'), (JAL, 'party', ''), (MUZ, 'party', ''), (INJ, 'party', '')],
   'Abu Sa\'id died without an heir (30 November 1335); the amirs raised rival khans and the realm broke into successor states.', '不赛因无嗣而卒（1335年11月30日）；诸埃米尔各立对立之汗，国裂为诸继承国。', certainty='certain')

# ------------------------------------------------------------------ 7. records (S184 C210: the Sistan maliks after 1537)
d.add_exclusion(name_en='Sistan maliks under the Safavids, Afghans and Qajars (the Kayani maliks)', name_zh='萨法维、阿富汗与恺加治下之锡斯坦马利克（凯扬马利克）',
                start=1537, end=1865, start_precision='circa', end_precision='circa', region_id=WA, outcome='i5_v1', related_polity_id=MIH,
                reason_en='Tested (S184 C210, handed over from G05 in S176): after c. 1537 Sistan was ruled by wakils for the shahs (Iranica, "Sistan"); the Kayani maliks, '
                          'descendants of the old line, served as Safavid governors (Malik Shah Husayn, author of the Ihya al-muluk) and later under the Afghan and Qajar '
                          'rulers, who appointed and removed them: governors of an overlord (V1); the Mihrabanids end c. 1537 (S202)',
                reason_zh='经检验（S184 C210，S176由G05移交）：约1537年后锡斯坦由诸沙之代理人统治（伊朗百科全书“锡斯坦”）；凯扬马利克为旧系之后裔，任萨法维总督（《列王复兴》作者马利克·沙·侯赛因），'
                          '其后又在阿富汗与恺加统治者之下，由其任免：宗主之总督（V1）；米赫拉班朝终于约1537年（S202）', source='enwiki;' + ISIS)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands passed to polities in the data (the Mongol Empire,
#     the Ilkhanate, the Khwarazmshahs, the Timurids, the Safavids, the Muzaffarids, the Afrasiyabs); Yazd 1297–1319 and Kerman after 1306 were Ilkhanid provinces.

# ------------------------------------------------------------------ 9. relations
REL = [(NIZ, MON, 'merged_into', 1256, '', 'Hülegü took the Nizari castles.', '旭烈兀取尼扎里诸堡。', 'certain'),
       (NAS, SEL, 'vassal_of', 1050, 1157, 'Tributaries of the Seljuks and of Sanjar.', '塞尔柱与桑贾尔之纳贡者。', 'probable'),
       (NAS, GHU, 'vassal_of', 1175, 1215, 'Under Ghurid suzerainty.', '在古尔宗主权之下。', 'probable'),
       (NAS, KHW, 'merged_into', 1225, '', 'The Khwarazmian commander Inaltigin took Sistan.', '花剌子模将领伊纳尔提金取锡斯坦。', 'disputed'),
       (HAZ, SAL, 'split_from', 1155, '', 'Abu Tahir, Sonqur\'s commander in Kuhgiluya, became independent.', '松库尔于库吉卢亚之将阿布·塔希尔自立。', 'probable'),
       (HAZ, ILK, 'vassal_of', 1260, 1335, 'Confirmed and at times punished by the Ilkhans.', '受伊儿汗确认，时受其惩处。', 'probable'),
       (HAZ, TIM, 'vassal_of', 1393, 1424, 'Restored and held hostage by Timur.', '为帖木儿所复立并扣为人质。', 'probable'),
       (HAZ, TIM, 'merged_into', 1424, '', 'Shahrukh took Great Lorestan.', '沙哈鲁取大卢尔斯坦。', 'probable'),
       (ELD, SEL, 'vassal_of', 1146, 1194, 'Atabegs who acknowledged the sultans on their coins (Iranica: in Sanjar\'s name).', '于钱币上承认诸苏丹之阿塔贝格（伊朗百科全书：以桑贾尔之名）。', 'probable'),
       (ELD, KHW, 'vassal_of', 1217, 1225, 'Uzbek accepted Khwarazmian overlordship.', '乌兹别克奉花剌子模为宗主。', 'probable'),
       (ELD, KHW, 'merged_into', 1225, '', 'Jalal al-Din took Tabriz.', '扎兰丁取大不里士。', 'certain'),
       (YAZ, SEL, 'vassal_of', 1141, 1194, 'Tributaries of the Seljuks.', '塞尔柱之纳贡者。', 'probable'),
       (YAZ, ILK, 'vassal_of', 1260, 1297, 'Tributaries of the Ilkhans.', '伊儿汗之纳贡者。', 'probable'),
       (YAZ, ILK, 'merged_into', 1297, '', 'Ghazan\'s army took Yazd.', '合赞之军取亚兹德。', 'probable'),
       (SAL, SEL, 'vassal_of', 1148, 1194, 'Confirmed by the Seljuk sultans of Iraq.', '受伊拉克塞尔柱苏丹确认。', 'probable'),
       (SAL, KHW, 'vassal_of', 1217, 1225, 'Sa\'d I acknowledged the Khwarazmshahs.', '萨德一世奉花剌子模沙。', 'probable'),
       (SAL, ILK, 'vassal_of', 1260, 1282, 'Under the Ilkhans.', '在伊儿汗之下。', 'certain'),
       (SAL, ILK, 'merged_into', 1282, '', 'The Ilkhans took direct control of Fars.', '伊儿汗直接控制法尔斯。', 'probable'),
       (KHO, ILK, 'vassal_of', 1260, 1335, 'Rulers installed and executed by the Ilkhans.', '统治者由伊儿汗所立所杀。', 'certain'),
       (KHO, TIM, 'vassal_of', 1386, 1405, 'Under Timur, who invaded twice and executed Izz al-Din.', '在帖木儿之下，其两度入侵并杀伊兹丁。', 'probable'),
       (KHO, SAF, 'vassal_of', 1503, 1597, 'Valis of Luristan invested by the shahs (the Ottoman interlude after 1578 included).', '诸沙册封之卢尔斯坦瓦利（含1578年后之奥斯曼插曲）。', 'probable'),
       (KHO, SAF, 'merged_into', 1597, '', 'Abbas I executed Shahverdi.', '阿拔斯一世杀沙赫韦尔迪。', 'certain'),
       (QKH, KHW, 'vassal_of', 1224, 1231, 'Titled Qutlugh Khan by Jalal al-Din.', '扎兰丁授忽都鲁汗之号。', 'probable'),
       (QKH, MON, 'vassal_of', 1235, 1260, 'Confirmed by Ögedei and Möngke.', '得窝阔台与蒙哥确认。', 'certain'),
       (QKH, ILK, 'vassal_of', 1260, 1306, 'Under the Ilkhans, whose khans married into the house.', '在伊儿汗之下，诸汗与此家联姻。', 'certain'),
       (QKH, ILK, 'merged_into', 1306, '', 'Öljaitü appointed a governor of Kerman.', '完者都任克尔曼总督。', 'certain'),
       (MIH, ILK, 'vassal_of', 1260, 1335, 'The maliks recognised the Ilkhans.', '诸马利克奉伊儿汗。', 'probable'),
       (MIH, TIM, 'vassal_of', 1383, 1507, 'Timurid vassals.', '帖木儿家之附庸。', 'probable'),
       (MIH, SAF, 'vassal_of', 1510, 1537, 'Sultan Mahmud\'s submission to Ismail I.', '苏丹·马哈茂德降附伊斯玛仪一世。', 'certain'),
       (MIH, SAF, 'merged_into', 1537, '', 'Sistan under Safavid wakils.', '锡斯坦归萨法维代理人统治。', 'probable'),
       (BAV2, ILK, 'vassal_of', 1260, 1335, 'Vassals of the Mongols and the Ilkhans.', '蒙古与伊儿汗之附庸。', 'probable'),
       (BAV2, AFR, 'succeeded_by', 1349, '', 'Kiya Afrasiyab took Amol.', '基亚·阿弗拉西亚卜取阿莫勒。', 'certain'),
       (ILK, MON, 'split_from', 1260, '', 'Hülegü ruled his ulus on his own after Möngke\'s death.', '蒙哥卒后旭烈兀自主统治其兀鲁思。', 'certain'),
       (ILK, JAL, 'succeeded_by', 1335, '', 'The Jalayirids, ruling through puppet khans, held Iraq and later Azerbaijan.', '以傀儡诸汗统治之札剌亦儿家据伊拉克，后据阿塞拜疆。', 'probable'),
       (SHA, SEL, 'vassal_of', 1062, 1157, 'Fadluya\'s tribute to Alp Arslan; the chiefs under the Seljuk governors of Fars.', '法德卢亚向阿尔普·阿尔斯兰纳贡；诸首领在塞尔柱法尔斯总督之下。', 'disputed'),
       (SHA, ILK, 'vassal_of', 1260, 1335, 'The Ilkhanid province of Shabankara.', '伊儿汗国之沙班卡拉省。', 'probable'),
       (SHA, MUZ, 'merged_into', 1355, '', 'Mubariz al-Din took Shabankara.', '穆巴里兹丁取沙班卡拉。', 'probable'),
       (AHM, SEL, 'vassal_of', 1122, 1194, 'Atabegs of Seljuk princes.', '塞尔柱王子之阿塔贝格。', 'probable'),
       (AHM, KHW, 'merged_into', 1225, '', 'Jalal al-Din took over Sulafa Khatun\'s lands.', '扎兰丁接管苏拉法可敦之地。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none recorded
d.set_crosswalk(ILK, 'Ilkhanate', relation='same', wikidata='Q178084', source=CLIO,
                note_en='Snapshots 1294–1343 (3.58–3.94 million km²) (date_check: the data has 1260–1335)', note_zh='快照1294—1343年（358万至394万平方公里）（date_check：本数据为1260—1335年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region and period the Seljuks of Kerman (S199), the Zengids (S198), the Ayyubids and their branches (S201).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in local wars.', '于地方战事中自保。')
CU = g('C', 'Ordinary output in the Persianate Islamic tradition.', '波斯化伊斯兰传统中之一般成就。')
GC = g('C', 'Rule through the house and its military household.', '经家族与军事扈从统治。')
SC = g('C', 'Ordinary for medieval Iran.', '中世纪伊朗之一般水平。')
AGR = g('C', 'Farming, herding and local trade.', '农业、畜牧与地方贸易。')
VAS = g('D', 'Survives by tribute and a stronger patron.', '依纳贡与强援存续。')
TRB = g('D', 'Tribal pastoralism in poor highlands.', '贫瘠高地之部落游牧。')
WEAK = g('D', 'Rival claimants and an overlord\'s interventions.', '对立继承者与宗主之干预。')
RT = {}
RT[NIZ] = [CC(g('D', 'Castle valleys living on irrigation and levies.', '依灌溉与征课为生之堡寨谷地。'), g('B', 'Held its castles against the Seljuk armies.', '守诸堡以拒塞尔柱大军。'),
              g('B', 'Hasan-i Sabbah\'s doctrine of ta\'lim and the Alamut library.', '哈桑·萨巴赫之“教谕”学说与阿拉穆特藏书。'), g('B', 'Fortress building and water works at Alamut and Lamasar.', '阿拉穆特与拉马萨尔之筑堡与水利。'),
              g('B', 'A disciplined da\'wa ruling scattered castles.', '纪律严明之宣教统辖分散诸堡。'), SC),
           CC(g('D', 'Castle valleys living on irrigation and levies.', '依灌溉与征课为生之堡寨谷地。'), g('B', 'Held its castles and killed a caliph and sultans\' amirs.', '守诸堡并刺杀哈里发与苏丹诸埃米尔。'), CU, TC,
              g('C', 'Succession of chief da\'is at Alamut.', '阿拉穆特首席宣教师之相继。'), SC),
           CC(AGR, LOCW, g('B', 'The qiyama doctrine and Nizari learning.', '“复活”学说与尼扎里学术。'), TC, g('C', 'Imams ruling the castles directly.', '伊玛目直辖诸堡。'), SC),
           CC(AGR, g('D', 'Surrendered to the Mongols.', '降于蒙古。'), g('B', 'Nasir al-Din Tusi wrote at the Nizari castles.', '纳西尔丁·图西于尼扎里诸堡著述。'), TC, g('C', 'Imams ruling the castles directly.', '伊玛目直辖诸堡。'), SC)]
RT[NAS] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, WEAK, SC)]
RT[HAZ] = [CC(TRB, LOCW, CU, TC, GC, SC), CC(AGR, g('C', 'Expanded to Khuzestan; beaten at Kuhrud.', '扩至胡齐斯坦；败于库赫鲁德。'), g('C', 'Persian literature at the court of Idaj.', '伊扎季宫廷之波斯文学。'), TC, GC, SC),
           CC(AGR, LOCW, CU, TC, GC, SC), CC(TRB, VAS, CU, TC, WEAK, SC)]
RT[ELD] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(g('B', 'Azerbaijan, Arran and Jibal on the routes to Anatolia and the Caucasus.', '阿塞拜疆、阿兰与吉巴勒居通安纳托利亚与高加索之商路。'), g('B', 'Held off the Georgians and governed the sultanate.', '拒格鲁吉亚并代治苏丹国。'),
              g('B', 'Patrons of Nizami Ganjavi and Khaqani.', '尼扎米·甘贾维与哈卡尼之赞助人。'), TC, g('B', 'Great Atabaks ruling the sultan\'s realm.', '代治苏丹领地之大阿塔贝格。'), SC),
           CC(AGR, g('D', 'Beaten by the Georgians and the Khwarazmians.', '为格鲁吉亚人与花剌子模人所败。'), CU, TC, WEAK, SC)]
RT[YAZ] = [CC(g('C', 'Oasis farming and the caravan trade.', '绿洲农业与商队贸易。'), VAS, CU, TC, GC, SC), CC(g('C', 'Yazd\'s silk weaving (Marco Polo).', '亚兹德之丝织（马可·波罗）。'), VAS, CU, TC, GC, SC)]
RT[SAL] = [CC(g('C', 'Fars and its towns.', '法尔斯及其诸城。'), LOCW, CU, TC, GC, SC),
           CC(g('B', 'Fars with the Gulf trade and Bahrain.', '法尔斯兼海湾贸易与巴林。'), g('C', 'Took Kerman lands and Bahrain.', '取克尔曼之地与巴林。'), g('B', 'Sa\'di\'s Bustan and Gulistan.', '萨迪之《果园》与《蔷薇园》。'), TC, GC, SC),
           CC(g('C', 'Fars under Mongol tribute.', '纳蒙古贡之法尔斯。'), VAS, CU, TC, WEAK, SC)]
RT[KHO] = [CC(TRB, LOCW, CU, TC, GC, SC), CC(TRB, VAS, CU, TC, WEAK, SC), CC(TRB, g('D', 'Laid waste by Timur.', '为帖木儿所蹂躏。'), CU, TC, GC, SC),
           CC(TRB, g('C', 'Shah Husayn\'s raids on Hamadan and Isfahan.', '沙·侯赛因劫掠哈马丹与伊斯法罕。'), CU, TC, GC, SC), CC(TRB, VAS, CU, TC, WEAK, SC)]
RT[QKH] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(g('C', 'Kerman\'s farming and the routes to Hormuz.', '克尔曼之农业与通霍尔木兹之商路。'), VAS, g('C', 'Madrasas and mosques of Kutlugh Turkan.', '忽都鲁·秃儿罕之经学院与清真寺。'), TC, GC, SC)]
RT[MIH] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, WEAK, SC), CC(g('D', 'Sistan\'s dams and canals destroyed by Timur.', '锡斯坦之堤坝与渠道为帖木儿所毁。'), VAS, CU, TC, GC, SC),
           CC(g('D', 'Sistan wasted by wars.', '锡斯坦为战事所毁。'), VAS, CU, TC, WEAK, SC)]
RT[BAV2] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC)]
RT[ILK] = [CC(g('B', 'Tabriz on the routes between China and the Mediterranean.', '大不里士居中国与地中海之间商路。'), g('B', 'Fought the Mamluks and the Golden Horde; beat Baraq.', '与马穆鲁克及金帐汗国交战；败八剌。'),
              g('B', 'Juvayni\'s history and the Maragha observatory.', '志费尼之史书与马拉盖天文台。'), g('B', 'Nasir al-Din Tusi\'s observatory and the Ilkhanic tables.', '纳西尔丁·图西之天文台与《伊儿汗历表》。'),
              g('B', 'A Mongol khanate with Persian viziers and the yasa.', '用波斯维齐尔与札撒之蒙古汗国。'), SC),
           CC(g('C', 'The fisc exhausted; Gaykhatu\'s paper money.', '财政枯竭；海合都之纸币。'), g('C', 'Holds its frontiers.', '保其边境。'), g('B', 'Persian historiography and art at Tabriz.', '大不里士之波斯史学与艺术。'), TC,
              g('D', 'Four khans in thirteen years, two murdered.', '十三年四汗，二汗遇害。'), SC),
           CC(g('B', 'Ghazan\'s tax and coinage reforms.', '合赞之税制与币制改革。'), g('B', 'Won at Wadi al-Khazandar; beaten at Marj al-Saffar.', '胜于瓦迪·哈赞达尔；败于马吉·萨法尔。'),
              g('A', 'Rashid al-Din\'s Jami al-tawarikh and the Soltaniyeh dome.', '拉施德丁《史集》与苏丹尼耶圆顶。'), g('B', 'The Soltaniyeh dome and Rab-i Rashidi.', '苏丹尼耶圆顶与拉希德区。'),
              g('B', 'Ghazan\'s reforms of the fisc, army and courts.', '合赞之财政、军队与法庭改革。'), SC),
           CC(g('B', 'Tabriz\'s trade and peace with the Mamluks.', '大不里士之贸易与马穆鲁克之和平。'), LOCW, g('B', 'The Great Mongol Shahnameh and Persian poetry.', '《大蒙古列王纪》与波斯诗歌。'), TC,
              g('C', 'Amirs\' regencies (Chupan) under a young khan.', '幼汗之下诸埃米尔摄政（出班）。'), g('D', 'The Black Death in the 1330s.', '1330年代之黑死病。'))]
RT[SHA] = [CC(g('C', 'Fars under Fadluya.', '法德卢亚治下之法尔斯。'), LOCW, CU, TC, g('C', 'A tribal chief ruling a province.', '统治一省之部落首领。'), SC),
           CC(TRB, LOCW, CU, TC, GC, SC), CC(TRB, LOCW, CU, TC, GC, SC), CC(TRB, VAS, g('C', 'The chronicler Shabankara\'i and the jurist Iji.', '史家沙班卡赖与法学家伊吉。'), TC, GC, SC)]
RT[AHM] = [CC(AGR, LOCW, CU, TC, GC, SC), CC(AGR, LOCW, CU, TC, GC, SC), CC(g('D', 'A single castle district.', '仅一堡区。'), VAS, CU, TC, GC, SC)]
RSRC = {NIZ: 'enwiki;' + BNIZ, NAS: 'enwiki;' + BSAF, HAZ: 'enwiki;' + ILOR, ELD: 'enwiki;' + IADH, YAZ: 'enwiki;' + BNYZ, SAL: 'enwiki;' + IFAR, KHO: 'enwiki;' + ILOR,
        QKH: 'enwiki', MIH: 'enwiki;' + BSAF, BAV2: 'enwiki;' + BBAV, ILK: 'enwiki;' + IILK, SHA: 'enwiki;' + IFAZ, AHM: 'enwiki;' + IMAR}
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
