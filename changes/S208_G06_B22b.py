"""S208 — S3-G06-B22b: western Georgia 1259–1810. The Kingdom of Western Georgia (P01412), its restorations of 1387–1401 (P01413) and the Kingdom
of Imereti (P00730) re-phased with dated attributes; the principalities of Guria, Mingrelia and Abkhazia added (C202–C204); the Principality of
Svaneti tested and recorded `defer` (C217).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S208-G06-B22b.md. Template: changes/S207_G06_B22a.py.
B22 split by Xuhui's choice (2026-11-18): B22a east (S207, applied), B22b west (this script).
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); the line holding the capital
continues the realm (S176 R4 a; S207 D1); a restoration after more than 25 years is a new polity unless a dependency gap kept self-government;
genealogical starts begin at the first attested ruler.
Batch size: 6 legacy phases and 53 legacy ruler rows; 23 phases and about 150 ruler rows after the script.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 The three western kingdoms (P01412 1259–1330, P01413 1387–1401, P00730 from 1463): 'a' kept as three polities — between them western Georgia
     was a royal province whose dukes (Bagrat I and Alexander at Shorapani, Demetrius and Bagrat at Samokalako) held appanages, not the western
     realm (57 and 62 years, longer than §3.3 allows) | 'b' one polity with two dependency gaps (the same house through Bagrat VI's mother).
  D2 Imereti 1466–1484 (P00730): 'a' a gap 1466–1484 — Bagrat VI took Tbilisi and reunited Imereti with Kartli as the Kingdom of Georgia (S207,
     P00445), and Constantine II held Kutaisi from 1479 until Alexander II's coronation (1484) | 'b' one span to 1478 with the union "Georgia and
     Imereti under Bagrat VI" (1466–1478), gap 1478–1484.
  D3 Guria and Mingrelia start: 'a' 1463 — Chikhori, after which Bagrat II made each ally a samtavro with its own succession and wars (the Rus
     model) | 'b' 1491 (the settlement with Alexander II: no tax, no royal interference).
  D4 Abkhazia start: 'a' c. 1580 — Putu Sharvashidze, the first prince with dated rule; the earlier princes are known only by name, under nominal
     Mingrelian overlordship | 'b' 1463 (enwiki's foundation year; the span without dated rulers to c. 1580).
  D5 Guria's end: 'a' 1810 — its own treaty with Russia (19 June 1810, Mamia V) | 'b' 1804 (Guria named as Imereti's dependency in the Elaznauri treaty).
  D6 Svaneti (C217): 'a' recorded `defer` — the Dadeshkeliani principality (c. 1720s–1858) has no dated ruler before Constantine (1826) |
     'b' added from 1826 only (Constantine Dadeshkeliani; nominal Russian suzerainty 1833).

Run from the repo root:  python changes/S208_G06_B22b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S208')
WG, WG2, IME = ('P01412', 'P01413', 'P00730')
LEGA = [WG, WG2, IME]
DATE = '2026-11-18'
W = 'enwiki'
RU = 'ruwiki'
WA = 'reg.west_asia'
GEO, ILK, OTT, RUS, SAM, KAK, ABK = ('P00445', 'P00598', 'P00621', 'P00600', 'P01967', 'P00735', 'P00321')
TAG = ('S3-G06-B22b (S208): ', 'S3-G06-B22b（S208）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

EBM, BSU, KUI = ('eb1911_mingrelia', 'bsu_ottoman_sources_2509', 'kavkaz_uzel_imereti')
for args in [
        (EBM, 'Encyclopaedia Britannica (11th ed., 1911), "Mingrelia" (read through a search extract)',
         'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Mingrelia', DATE,
         'Search extract: a former principality of Transcaucasia, subject to Russia in 1804 (the treaty of December 1803), part of the Kutais government from 1867.'),
        (BSU, 'Batumi Shota Rustaveli State University, paper on Ottoman-Turkish sources for Georgia (bsu.edu.ge text file 2509; read through a search extract)',
         'https://bsu.edu.ge/text_files/en_file_2509_2.pdf', DATE,
         'Search extract: the Russian Empire acknowledged Mingrelia in 1803, Imereti and Guria in 1804 and Abkhazia in 1810 under its rule.'),
        (KUI, 'Caucasian Knot (caucasianknot.org), article 328 on Imereti (read through a search extract)', 'https://www.caucasianknot.org/articles/328', DATE,
         'Search extract: the Küçük Kaynarca treaty (1774) cancelled Imereti\'s yearly tribute to Turkey; in 1804 Solomon II accepted Russian protection.'),
        (RU, 'Russian Wikipedia (ru.wikipedia.org), articles read through the API', 'https://ru.wikipedia.org/', DATE, '')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates, QIDs and zh titles from the enwiki API)
for pid_, en, zh, lat, lon, q, nen, nzh in [
        ('place.zugdidi', 'Zugdidi', '祖格迪迪', '42.50833333', '41.86666667', 'Q185336', 'Seat of the Dadiani princes of Mingrelia', '明格列利亚达迪阿尼诸公之驻地'),
        ('place.ozurgeti', 'Ozurgeti', '奥祖尔盖蒂', '41.92694444', '42.00055556', 'Q317145', 'Seat of the Gurieli princes of Guria', '古里亚古里埃利诸公之驻地'),
        ('place.lykhny', 'Lykhny', '利赫内', '43.15', '40.61666667', 'Q931349', 'Seat of the Sharvashidze (Chachba) princes of Abkhazia', '阿布哈兹沙尔瓦希泽（恰奇巴）诸公之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=en, modern_zh=zh, country='GEO', lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W,
               note_en=nen, note_zh=nzh)
d.set_term('places', 'place.sukhumi', lat=f'{float("43.0036"):g}', lon=f'{float("41.0192"):g}', wikidata='Q40811', source=W,
           note_en='Tskhumi, the Ottoman fortress of Sukhum-Kale from the 1570s', note_zh='茨胡米，1570年代起为奥斯曼之苏呼姆堡', reason='coordinates and QID (enwiki API)')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
SRC_WG = 'enwiki;' + RU

# ------------------------------------------------------------------ 1. The Kingdom of Western Georgia (P01412) and its restorations (P01413) (D1 a: three polities)
for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
WG1 = ('The Kingdom of Western Georgia of David VI Narin and his sons, with its capital at Kutaisi and the Black Sea duchies (Guria, Mingrelia, Abkhazia, Svaneti, '
       'Racha) under it. Starts in 1259, when David VI, co-king of all Georgia under the Mongols since 1247, rose against them, fled to Kutaisi and was recognised by the '
       'western nobility as king west of the Likhi range (enwiki "Kingdom of Western Georgia"; the Imereti article and Toumanoff give 1258); he kept the style of king of '
       'Georgia and paid tribute to the Ilkhans only from the 1270s raids onwards, keeping his own succession and wars (the Rus model). Ends in 1330, when George V, '
       'reuniting Georgia, besieged Kutaisi, captured the boy king Bagrat I and annexed the west; Bagrat was given the duchy of Shorapani. '
       + T_A[0] + '1259 (the Georgian chronicles; the embassies to Baybars, 1264 and 1268).')
WG1z = ('大卫六世·纳林及其诸子之西格鲁吉亚王国，都库塔伊西，辖黑海沿岸诸公国（古里亚、明格列利亚、阿布哈兹、斯瓦涅季、拉恰）。1259年为始：1247年起在蒙古下为全格鲁吉亚共治王之大卫六世起兵抗蒙古，'
        '奔库塔伊西，西部贵族奉为利希山以西之王（英文维基“西格鲁吉亚王国”；伊梅雷蒂条与图马诺夫作1258年）；其仍称格鲁吉亚王，1270年代蒙古袭扰后方向伊儿汗纳贡，自有继承与战事（罗斯模式）。'
        '1330年终：乔治五世重统格鲁吉亚，围库塔伊西，擒幼王巴格拉特一世，并西部；巴格拉特受封绍拉帕尼公国。' + T_A[1] + '1259年（格鲁吉亚编年史；1264与1268年遣使拜巴尔斯）。')
SPN(WG, 1, SRC_WG, WG1, WG1z, start=1259, end=1330, start_precision='exact', end_precision='exact')
d.set_polity(WG, name_en='Kingdom of Western Georgia', name_zh='西格鲁吉亚王国', qualifier_en='', qualifier_zh='', enwiki='Kingdom of Western Georgia', wikidata='Q56089236', founder_en='David VI Narin', founder_zh='大卫六世·纳林', source=W)
rp(WG, [P(1259, 1293, 'David VI Narin', '大卫六世·纳林',
          'From the secession (1259): David VII\'s refuge at Kutaisi (1261–1262), Tegüder\'s men repelled (1269), the Mongol raids and the tribute, Racha annexed (1278), the war with Trebizond (1282), until David VI\'s death (1293).',
          '自分离（1259年）起：大卫七世避居库塔伊西（1261—1262年），击退帖古迭儿之众（1269年），蒙古袭扰与纳贡，并拉恰（1278年），与特拉布宗之战（1282年），至大卫六世卒（1293年）止。'),
        P(1293, 1330, 'Constantine I to Bagrat I', '君士坦丁一世至巴格拉特一世',
          'From Constantine I\'s accession (1293): the civil war with his brother Michael, the dukes of Guria, Mingrelia and Svaneti raising their own armies, Michael (1327) and the boy Bagrat I, until George V took Kutaisi (1330).',
          '自君士坦丁一世即位（1293年）起：与其弟米哈伊尔之内战，古里亚、明格列利亚与斯瓦涅季诸公自募军队，米哈伊尔（1327年）与幼主巴格拉特一世，至乔治五世取库塔伊西（1330年）止。')],
   src=SRC_WG)
R1 = ('The kingdom of western Georgia restored by the sons of Bagrat I, the last king of P01412, 57 years after its annexation (longer than §3.3 allows; between the two the '
      'family held only the duchy of Shorapani: D1 a). Starts in 1387, when Alexander, duke of Shorapani, used Timur\'s invasion of eastern Georgia to declare the west\'s '
      'secession and was crowned at Gelati; Kutaisi and the princes of Mingrelia, Svaneti, Abkhazia and Guria held aloof. The first span ends in 1392, when his brother '
      'George I fell fighting Vameq Dadiani of Mingrelia and George VII of Georgia, allied with the western lords, annexed the west.')
R1z = ('巴格拉特一世（P01412末王）诸子于其被并57年后复建之西格鲁吉亚王国（长于§3.3所许；其间该家仅领绍拉帕尼公国：D1 a）。1387年为始：绍拉帕尼公亚历山大乘帖木儿入侵格鲁吉亚东部，宣布西部分离，'
       '于格拉特加冕；库塔伊西与明格列利亚、斯瓦涅季、阿布哈兹及古里亚诸公皆不从。第一段于1392年终：其弟格奥尔基一世征明格列利亚之瓦梅克·达迪阿尼时战死，格鲁吉亚之乔治七世联西部诸领主并西部。')
R2 = ('After a gap (1392–1396: annexed by George VII; the brothers fled to the North Caucasus), Constantine, the youngest son of Bagrat I, returned from Ossetia after '
      'the death of Vameq Dadiani (1396), seized the fortresses of Imereti and was crowned king. Ends in 1401, when he fell at Chaliani fighting Mamia II Dadiani; his '
      'young nephew Demetrius was captured and handed to George VII, and was later restored only as duke (enwiki "Demetrius, Duke of Imereti"; the enwiki list of '
      'monarchs counts him as king 1401–1412).')
R2z = ('经中断（1392—1396年：为乔治七世所并；诸兄弟奔北高加索）后，巴格拉特一世幼子君士坦丁于瓦梅克·达迪阿尼卒后（1396年）自奥塞梯返回，夺伊梅雷蒂诸堡，加冕为王。'
       '1401年终：其征马米亚二世·达迪阿尼，战死于恰利阿尼；其幼侄德米特里被擒送乔治七世，后仅复封为公（英文维基“伊梅雷蒂公德米特里”；英文维基君主列表以其为1401—1412年之王）。')
SPN(WG2, 1, SRC_WG, R1, R1z, start=1387, end=1392, start_precision='exact', end_precision='exact')
SPN(WG2, 2, SRC_WG, R2, R2z, tag=False, start=1396, end=1401, start_precision='exact', end_precision='exact')
d.set_polity(WG2, name_en='Kingdom of Western Georgia', name_zh='西格鲁吉亚王国', qualifier_en='restored', qualifier_zh='复国', enwiki='Kingdom of Western Georgia', founder_en='Alexander I', founder_zh='亚历山大一世', source=W)
rp(WG2, [P(1387, 1392, 'Alexander I and George I', '亚历山大一世与格奥尔基一世',
           'From the coronation at Gelati (1387): the civil war for the Imeretian fortresses, the separate catholicos Arsen (1390), until George I fell against the Dadiani (1392).',
           '自格拉特加冕（1387年）起：争伊梅雷蒂诸堡之内战，另立大公牧首阿尔森（1390年），至格奥尔基一世战死于达迪阿尼之役（1392年）止。'),
         P(1396, 1401, 'Constantine II', '君士坦丁二世',
           'From Constantine\'s return (1396): the fortresses retaken and the demand for the princes\' homage, until his death at Chaliani (1401).',
           '自君士坦丁返回（1396年）起：收复诸堡，要求诸公臣服，至其战死于恰利阿尼（1401年）止。')],
   src=SRC_WG)

# ------------------------------------------------------------------ 1b. The Kingdom of Imereti (P00730; D2 a: a gap 1466–1484; ends 1804)
I1 = ('The Kingdom of Imereti in western Georgia, with its capital at Kutaisi. Starts in 1463, when Bagrat, duke of Samokalako (maternal grandson of Duke Demetrius of '
      'Imereti and grandson of Constantine I of Georgia), defeated George VIII at Chikhori with the western lords, took Kutaisi and was crowned king of Imereti at Gelati, '
      'creating a principality (samtavro) for each of his allies (the Dadiani, Gurieli, Sharvashidze and Gelovani), the fourth western kingdom after 1259, 1387 and 1396 '
      '(a new polity: D1 a). The first span ends in 1466, when he took Tbilisi, was crowned Bagrat VI and reunited Imereti with Kartli as the Kingdom of Georgia (P00445; '
      'the line holding Tbilisi continues the realm, S207 D1). ' + T_A[0] + '1463 (the Georgian chronicles; Michael IV of Antioch\'s "Law of Faith" for the western church).')
I1z = ('格鲁吉亚西部之伊梅雷蒂王国，都库塔伊西。1463年为始：萨莫卡拉科公巴格拉特（伊梅雷蒂公德米特里之外孙、格鲁吉亚君士坦丁一世之孙）偕西部诸领主于奇霍里败乔治八世，取库塔伊西，于格拉特加冕为伊梅雷蒂王，'
       '为诸盟友各立公国（达迪阿尼、古里埃利、沙尔瓦希泽与格洛瓦尼），为继1259、1387与1396年之后第四个西部王国（新政权：D1 a）。第一段于1466年终：其取第比利斯，加冕为巴格拉特六世，'
       '合伊梅雷蒂与卡尔特利为格鲁吉亚王国（P00445；据第比利斯之一系延续王国，S207 D1）。' + T_A[1] + '1463年（格鲁吉亚编年史；安条克之米海尔四世为西部教会所撰“信仰法”）。')
I2 = ('After a gap (1466–1484: Imereti part of Bagrat VI\'s Kingdom of Georgia; after his death (1478) his son Alexander failed to be crowned, and Constantine II took Kutaisi '
      'with the Mingrelian prince and held it from 1479, while Alexander fought on from Racha and Lechkhumi: D2 a), Alexander II retook Kutaisi on the death of Vameq II '
      'Dadiani and was crowned king (1484; the Kingdom of Western Georgia article gives 1483). He beat Constantine at Chikhori (1485), lost Kutaisi in 1487–1488 and secured '
      'it in 1489; the darbazi of 1490 and the treaty of 1491 recognised the kingdom. An Ottoman tributary from 1555 (Amasya) to 1774 (Küçük Kaynarca) under its own '
      'kings (the Rus model, S30), torn by the wars of the princes, who made and unmade kings (1660–1720). Ends in 1804, when Solomon II, under pressure from Tsitsianov, '
      'signed the treaty of Elaznauri (25 April 1804) accepting Russian suzerainty (I2). Nominal end: 1810 (Solomon II deposed by Russia and the kingdom annexed, '
      '20 February 1810).')
I2z = ('经中断（1466—1484年：伊梅雷蒂属巴格拉特六世之格鲁吉亚王国；其卒（1478年）后其子亚历山大未能加冕，君士坦丁二世偕明格列利亚公取库塔伊西，1479年起据之，亚历山大自拉恰与列奇胡米坚持作战：D2 a）后，'
       '瓦梅克二世·达迪阿尼卒，亚历山大二世收复库塔伊西，加冕为王（1484年；“西格鲁吉亚王国”条作1483年）。其于奇霍里败君士坦丁（1485年），1487—1488年失库塔伊西，1489年复据之；1490年御前会议与1491年和约承认其国。'
       '1555年（阿马西亚）至1774年（库楚克开纳吉）为奥斯曼纳贡国，仍由本国国王统治（罗斯模式，S30），为诸公之战所裂，诸公废立国王（1660—1720年）。'
       '1804年终：所罗门二世迫于齐齐阿诺夫签埃拉兹瑙里条约（1804年4月25日），接受俄国宗主权（I2）。名义终止：1810年（所罗门二世为俄国所废，王国被并，1810年2月20日）。')
SPN(IME, 1, 'enwiki;' + RU + ';' + KUI, I1, I1z, start=1463, end=1804, start_precision='exact', end_precision='exact')
d.add_gap(IME, last_year=1466, resume_year=1484, source='enwiki;' + RU, reason_en='D2 a: Imereti reunited with Kartli under Bagrat VI, then held by Constantine II', note_en=I2, note_zh=I2z)
d.set_polity(IME, enwiki='Kingdom of Imereti', wikidata='Q1069959', founder_en='Bagrat II', founder_zh='巴格拉特二世', source=W)
rp(IME, [P(1463, 1466, 'Bagrat II', '巴格拉特二世',
           'From Chikhori (1463): the coronation at Gelati, the principalities created for the allies, the western catholicosate, until Bagrat took Tbilisi (1466).',
           '自奇霍里（1463年）起：格拉特加冕，为诸盟友立公国，西部大公牧首区，至巴格拉特取第比利斯（1466年）止。'),
         P(1484, 1555, 'Alexander II and Bagrat III', '亚历山大二世与巴格拉特三世',
           'From Alexander II\'s coronation (1484): Chikhori (1485), the darbazi of 1490, the settlement with Mingrelia and Guria, the Ottoman sack of Kutaisi (1509), Bagrat III\'s Samtskhe war (1535) and Sokhoista (1545), until Amasya (1555).',
           '自亚历山大二世加冕（1484年）起：奇霍里（1485年），1490年御前会议，与明格列利亚及古里亚之约，奥斯曼劫库塔伊西（1509年），巴格拉特三世之萨姆茨赫之战（1535年）与索霍伊斯塔（1545年），至阿马西亚（1555年）止。'),
         P(1555, 1660, 'Under the Ottomans: George II to Alexander III', '奥斯曼治下：乔治二世至亚历山大三世',
           'From Amasya (1555): the "three Georges", the wars with Mingrelia and Guria, Simon I of Kartli\'s intervention, Levan II Dadiani\'s ascendancy, Alexander III\'s oath to Tsar Alexis (1651) and his mastery of the west, until his death (1660).',
           '自阿马西亚（1555年）起：“三乔治”，与明格列利亚及古里亚之战，卡尔特利西蒙一世之干预，莱万二世·达迪阿尼之强势，亚历山大三世向阿列克谢沙皇宣誓（1651年）并控西部，至其卒（1660年）止。'),
         P(1660, 1720, 'The princes\' kings', '诸公所立之王',
           'From Alexander III\'s death (1660): Nestan-Darejan, Bagrat V the Blind, Archil, the Gurieli kings and Giorgi-Malakia Abashidze, until Alexander V\'s coronation (1720).',
           '自亚历山大三世卒（1660年）起：涅斯坦-达雷詹，盲者巴格拉特五世，阿尔奇尔，古里埃利诸王与吉奥尔吉-马拉基亚·阿巴希泽，至亚历山大五世加冕（1720年）止。'),
         P(1720, 1752, 'Alexander V', '亚历山大五世',
           'From Alexander V\'s coronation (1720): the feuds with the Dadiani and Vakhtang VI, the Ottoman-backed coups of George IX (1741) and Mamuka (1746–1749), until his death (1752).',
           '自亚历山大五世加冕（1720年）起：与达迪阿尼及瓦赫坦格六世之争，奥斯曼所支持之乔治九世（1741年）与马穆卡（1746—1749年）之政变，至其卒（1752年）止。'),
         P(1752, 1784, 'Solomon I', '所罗门一世',
           'From Solomon I\'s accession (1752): Khresili (1757), the ban on the slave trade (1759), Teimuraz\'s Ottoman-backed reign (1766–1768), the Russian alliance and Küçük Kaynarca (1774), until his death (1784).',
           '自所罗门一世即位（1752年）起：赫雷西利（1757年），禁奴隶贸易（1759年），奥斯曼所支持之泰穆拉兹在位（1766—1768年），俄国同盟与库楚克开纳吉（1774年），至其卒（1784年）止。'),
         P(1784, 1804, 'David II and Solomon II', '大卫二世与所罗门二世',
           'From Solomon I\'s death (1784): David II, Solomon II\'s victory at Matkhoji (1789) and the civil war to 1792, the alliance with Kartli-Kakheti (1790), Mingrelia\'s defection to Russia (1803), until Elaznauri (1804).',
           '自所罗门一世卒（1784年）起：大卫二世，所罗门二世马特霍吉之胜（1789年）与至1792年之内战，与卡尔特利-卡赫季结盟（1790年），明格列利亚投俄（1803年），至埃拉兹瑙里（1804年）止。')],
   src='enwiki;' + RU)

# ------------------------------------------------------------------ 2. adds (S184 C202–C204)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'GEO', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]

# --- Principality of Guria (C202; D3 a, D5 a)
GSRC = 'enwiki;' + RU + ';' + BSU
GU = ('S184 C202 (S208 D3 a, D5 a). The Principality of Guria of the Gurieli, a branch of the Vardanidze-Dadiani, in south-western Georgia between the Rioni and the '
      'Chorokhi, with its seat at Ozurgeti and, until the Ottoman conquests of the 1540s and the 18th century, Adjara, Chaneti and Batumi. Starts in 1463, when Mamia '
      'Gurieli, son of Liparit I Dadiani, joined Bagrat at Chikhori and was made prince of Guria (samtavro) in reward: the Gurieli kept their own succession, wars and '
      'bishops under the kings of Imereti (the Rus model), were recognised as sovereign princes in 1491, de facto independent from the mid-16th century, and paid tribute '
      'to the Ottomans from 1614. Ends in 1810, when Mamia V accepted Russian suzerainty by his own treaty (19 June 1810; I2). Nominal end: 1829 (Prince David deposed '
      'and Guria annexed, 2 September 1829). ' + T_A[0] + '1463 (the Georgian chronicles; Shemokmedi charters).')
GUz = ('S184 C202（S208 D3 a、D5 a）。格鲁吉亚西南部里奥尼河与乔罗赫河之间古里埃利家（瓦尔达尼泽-达迪阿尼家之支）之古里亚公国，驻奥祖尔盖蒂，至1540年代与十八世纪奥斯曼诸征服前兼领阿扎尔、恰涅季与巴统。'
       '1463年为始：利帕里特一世·达迪阿尼之子马米亚·古里埃利从巴格拉特战于奇霍里，受封古里亚公国：古里埃利家在伊梅雷蒂诸王之下自有继承、战事与主教（罗斯模式），1491年获承认为主权公侯，'
       '十六世纪中叶起事实独立，1614年起向奥斯曼纳贡。1810年终：马米亚五世以其本国条约接受俄国宗主权（1810年6月19日；I2）。名义终止：1829年（达维特公被废，古里亚被并，1829年9月2日）。'
       + T_A[1] + '1463年（格鲁吉亚编年史；舍莫克梅迪文书）。')
GUR = add('gur', {'name_en': 'Principality of Guria', 'name_zh': '古里亚公国', 'enwiki': 'Principality of Guria', 'wikidata': 'Q2195101', 'present_day_codes': 'GEO;TUR',
                  'founder_en': 'Mamia Gurieli', 'founder_zh': '马米亚·古里埃利'},
          [SP(1463, 1810, GSRC, GU, GUz, cert='probable')],
          [P(1463, 1545, 'Mamia to Rostom', '马米亚至罗斯托姆',
             'From Chikhori (1463): Kakhaber II\'s conquest of Adjara and Chaneti, sovereignty recognised (1491), the Zygian disaster (1533), Murjakheti (1535), until Sokhoista (1545).',
             '自奇霍里（1463年）起：卡哈贝尔二世征阿扎尔与恰涅季，获承认为主权公侯（1491年），齐吉亚之败（1533年），穆尔贾赫季（1535年），至索霍伊斯塔（1545年）止。'),
           P(1545, 1625, 'Rostom to Mamia II', '罗斯托姆至马米亚二世',
             'From Sokhoista (1545): the Ottoman blockade and the loss of Adjara and Chaneti, the Mingrelian invasion (1583–1587), Mamia II\'s reconquest of Adjara (1609) and the tribute (1614), until his murder (1625).',
             '自索霍伊斯塔（1545年）起：奥斯曼封锁与失阿扎尔及恰涅季，明格列利亚入侵（1583—1587年），马米亚二世收复阿扎尔（1609年）与纳贡（1614年），至其遇害（1625年）止。'),
           P(1625, 1726, 'The catholicos-prince and the Gurieli kings', '大公牧首公与古里埃利诸王',
             'From Malakia I\'s accession (1625): Levan II Dadiani\'s clients, the coups of 1658–1689, George III and Mamia III as kings of Imereti, until George IV\'s death (1726).',
             '自马拉基亚一世即位（1625年）起：莱万二世·达迪阿尼所立诸公，1658—1689年之政变，乔治三世与马米亚三世为伊梅雷蒂王，至乔治四世卒（1726年）止。'),
           P(1726, 1810, 'Mamia IV to Mamia V', '马米亚四世至马米亚五世',
             'From Mamia IV\'s accession (1726): Batumi and the coast lost to the Ottomans, the rivalry of Mamia IV and George V, Kobuleti detached (1770s), Kaikhosro IV\'s regency, until the Russian treaty (1810).',
             '自马米亚四世即位（1726年）起：失巴统与沿海于奥斯曼，马米亚四世与乔治五世之争，科布列季被割（1770年代），凯霍斯罗四世摄政，至与俄国订约（1810年）止。')],
          GSRC, TAG[0] + 'S184 C202 (D3 a, D5 a)')

# --- Principality of Mingrelia (C203; D3 a)
MSRC = 'enwiki;' + RU + ';' + EBM
MI = ('S184 C203 (S208 D3 a). The Principality of Mingrelia (Odishi, Samegrelo) of the Dadiani in western Georgia between the Tskhenistskali, the Black Sea and the '
      'Abkhazian marches, with its seat at Zugdidi. Starts in 1463, when Liparit I Dadiani, eristavi since 1414, joined Bagrat at Chikhori and was made prince (samtavro): '
      'the Dadiani kept their own succession and wars under the kings of Imereti, from whom Levan I broke away with Ottoman support (1546; enwiki dates the independent '
      'principality from 1557); Ottoman tributaries from 1568. Ends in 1803, when Grigol Dadiani placed Mingrelia under Russian protection by the treaty of 1 December 1803, '
      'keeping internal autonomy (I2). Nominal end: 1867 (the principality abolished, 4 January 1867). ' + T_A[0] + '1463 (the Georgian chronicles; the Dadiani charters).')
MIz = ('S184 C203（S208 D3 a）。格鲁吉亚西部茨赫尼斯茨卡利河、黑海与阿布哈兹边地之间达迪阿尼家之明格列利亚公国（奥迪希、萨梅格雷洛），驻祖格迪迪。1463年为始：1414年起为埃里斯塔维之利帕里特一世·达迪阿尼从巴格拉特战于奇霍里，'
       '受封公国：达迪阿尼家在伊梅雷蒂诸王之下自有继承与战事，莱万一世借奥斯曼之助脱离之（1546年；英文维基以1557年为独立公国之始）；1568年起向奥斯曼纳贡。'
       '1803年终：格里戈尔·达迪阿尼以1803年12月1日条约置明格列利亚于俄国保护之下，保留内政自治（I2）。名义终止：1867年（公国被废，1867年1月4日）。' + T_A[1] + '1463年（格鲁吉亚编年史；达迪阿尼文书）。')
MIN = add('min', {'name_en': 'Principality of Mingrelia', 'name_zh': '明格列利亚公国', 'enwiki': 'Principality of Mingrelia', 'wikidata': 'Q2907860',
                  'founder_en': 'Liparit I Dadiani', 'founder_zh': '利帕里特一世·达迪阿尼'},
          [SP(1463, 1803, MSRC, MI, MIz, cert='probable')],
          [P(1463, 1546, 'Liparit I to Levan I', '利帕里特一世至莱万一世',
             'From Chikhori (1463): the wars against Bagrat VI and Alexander II on Constantine II\'s side, the settlement of the 1490s, Mamia III\'s death against the Zygians (1533), until Levan I\'s break with Imereti (1546).',
             '自奇霍里（1463年）起：从君士坦丁二世与巴格拉特六世及亚历山大二世之战，1490年代之约，马米亚三世战死于齐吉亚人（1533年），至莱万一世与伊梅雷蒂决裂（1546年）止。'),
           P(1546, 1611, 'Levan I to Manuchar I', '莱万一世至马努查尔一世',
             'From Levan I\'s escape (1546): Ottoman support and tribute (1568), the strife of George III and Mamia IV, the war with Guria and Imereti (1583–1590), Manuchar I against Simon I of Kartli, until his death (1611).',
             '自莱万一世脱逃（1546年）起：奥斯曼之助与纳贡（1568年），乔治三世与马米亚四世之争，与古里亚及伊梅雷蒂之战（1583—1590年），马努查尔一世抗卡尔特利西蒙一世，至其卒（1611年）止。'),
           P(1611, 1657, 'Levan II', '莱万二世',
             'From Levan II\'s accession (1611): his raids and hostage-taking, mastery over Guria, the war with Abkhazia, the struggle with Alexander III, until his death (1657).',
             '自莱万二世即位（1611年）起：其袭掠与劫质，控制古里亚，与阿布哈兹之战，与亚历山大三世之争，至其卒（1657年）止。'),
           P(1657, 1715, 'The end of the first Dadiani house', '第一达迪阿尼家之终',
             'From Levan II\'s death (1657): Bandza (1658), Vameq III and Levan III, Chardin\'s depopulated country, the Chikovani usurpation under George IV (1691), until his deposition (1715).',
             '自莱万二世卒（1657年）起：班扎（1658年），瓦梅克三世与莱万三世，夏尔丹所见之凋敝，奇科瓦尼家之乔治四世篡位（1691年），至其被废（1715年）止。'),
           P(1715, 1803, 'Bezhan to Grigol', '贝然至格里戈尔',
             'From Bezhan\'s coup (1715): his tutelage over Alexander V, Otia\'s wars with Imereti, Katsia II and the Ottoman invasion (1765), Grigol\'s strife with his brothers and Solomon II, until the Russian treaty (1803).',
             '自贝然之政变（1715年）起：其挟制亚历山大五世，奥蒂亚与伊梅雷蒂之战，卡奇亚二世与奥斯曼入侵（1765年），格里戈尔与诸弟及所罗门二世之争，至与俄国订约（1803年）止。')],
          MSRC, TAG[0] + 'S184 C203 (D3 a)')

# --- Principality of Abkhazia (C204; D4 a)
ASRC = 'enwiki;' + RU + ';' + BSU
AB = ('S184 C204 (S208 D4 a). The Principality of Abkhazia of the Sharvashidze (Chachba) on the Black Sea coast between the Enguri and the Bzyb, with its seat at Lykhny. '
      'The Sharvashidze, dukes of Tskhumi since the 12th century, were made princes after Chikhori (1463) but were nominal vassals of the Dadiani of Mingrelia and are '
      'known only by name before Putu. Starts c. 1580 with Putu Sharvashidze, the first prince with dated rule (the genealogical start), after the Ottoman occupation of '
      'Tskhumi (the 1570s); the princes fought Mingrelia on their own account, declared themselves independent about 1615 (ruwiki), pushed their border to the Enguri '
      'and stood between the Ottomans, whose religion they adopted in the later 18th century, and Russia. Ends in 1810, when the Russians stormed Sukhum-Kale (2 July 1810) '
      'and installed Sefer Ali-Bey (George) as prince of an autonomous Abkhazia under the Tsar (I2). Nominal end: 1864 (Prince Michael removed and the principality '
      'abolished, November 1864). Certainty disputed: the reigns before 1757 are approximate. ' + T_A[0] + 'c. 1580 (the Georgian and Italian missionary records).')
ABz = ('S184 C204（S208 D4 a）。黑海沿岸因古里河与布济布河之间沙尔瓦希泽（恰奇巴）家之阿布哈兹公国，驻利赫内。沙尔瓦希泽家自十二世纪为茨胡米公，奇霍里（1463年）后受封为公，然名义上臣属明格列利亚达迪阿尼家，'
       '普图以前诸公仅知其名。约1580年为始：普图·沙尔瓦希泽为首位在位年代可考之公（世系之始），时在奥斯曼占茨胡米（1570年代）之后；诸公自行与明格列利亚交战，约1615年自称独立（俄文维基），推边界至因古里河，'
       '介于奥斯曼（十八世纪后期改从其教）与俄国之间。1810年终：俄军攻克苏呼姆堡（1810年7月2日），立塞费尔·阿里贝伊（格奥尔基）为沙皇治下自治之阿布哈兹之公（I2）。名义终止：1864年（米哈伊尔公被免，公国被废，1864年11月）。'
       '确定性存疑：1757年以前之在位年代皆为约数。' + T_A[1] + '约1580年（格鲁吉亚与意大利传教士记载）。')
ABP = add('abk', {'name_en': 'Principality of Abkhazia', 'name_zh': '阿布哈兹公国', 'enwiki': 'Principality of Abkhazia', 'wikidata': 'Q1760473',
                  'founder_en': 'Putu Sharvashidze', 'founder_zh': '普图·沙尔瓦希泽'},
          [SP(1580, 1810, ASRC, AB, ABz, cert='disputed', sp='circa')],
          [P(1580, 1700, 'Putu to Zegnak', '普图至泽格纳克',
             'From Putu (c. 1580): the alliance and then war with Levan II Dadiani, independence (c. 1615), the advance to the Kodori and the Ghalidzga, Sorek\'s war (to the Enguri, 1680s), until Zegnak\'s death and the partition (c. 1700).',
             '自普图（约1580年）起：与莱万二世·达迪阿尼先盟后战，独立（约1615年），推进至科多里河与加利兹加河，索雷克之战（至因古里河，1680年代），至泽格纳克卒与分封（约1700年）止。'),
           P(1700, 1780, 'Rostom to Zurab', '罗斯托姆至祖拉布',
             'From Rostom (c. 1700): Abkhazia proper at Lykhny with Abjua and Samurzakano under his brothers, the Ottoman sack of Ilori (1733), Manuchar\'s removal by the Ottomans (1757) and Zurab\'s risings, until Kelesh Bey (c. 1780).',
             '自罗斯托姆（约1700年）起：本部阿布哈兹驻利赫内，阿布朱阿与萨穆尔扎卡诺归其诸弟，奥斯曼劫伊洛里（1733年），马努查尔为奥斯曼所免（1757年）与祖拉布之起事，至克列什贝伊（约1780年）止。'),
           P(1780, 1810, 'Kelesh Bey and Aslan Bey', '克列什贝伊与阿斯兰贝伊',
             'From Kelesh Bey (c. 1780): Samurzakano secured, the Ottoman squadron turned back (1806), Kelesh\'s murder (1808), Aslan Bey against Sefer Bey, until the Russian capture of Sukhum-Kale (1810).',
             '自克列什贝伊（约1780年）起：据萨穆尔扎卡诺，退奥斯曼舰队（1806年），克列什遇害（1808年），阿斯兰贝伊与塞费尔贝伊之争，至俄军取苏呼姆堡（1810年）止。')],
          ASRC, TAG[0] + 'S184 C204 (D4 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(WG, 'alternative', 'Kingdom of Imereti', '伊梅雷蒂王国', '', '', 'The later name of the western kingdom, possibly anachronistic before 1463 (enwiki "Kingdom of Western Georgia")', '西部王国之后称，1463年前或属时代错置（英文维基“西格鲁吉亚王国”）'),
         (WG2, 'alternative', 'Kingdom of Imereti', '伊梅雷蒂王国', '', '', 'The later name of the western kingdom (enwiki "Kingdom of Imereti")', '西部王国之后称（英文维基“伊梅雷蒂王国”）'),
         (IME, 'alternative', 'Likht-Imereti', '利赫特-伊梅雷蒂', '', '', '"The land on this side of the Likhi", Alexander II\'s style (1484)', '“利希山此侧之地”，亚历山大二世之称（1484年）'),
         (MIN, 'alternative', 'Odishi', '奥迪希', '', '', 'The principality\'s other name (enwiki)', '公国之另称（英文维基）'),
         (MIN, 'alternative', 'Samegrelo', '萨梅格雷洛', '', '', 'The Georgian name of the region (enwiki)', '该地区之格鲁吉亚语名（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki "List of monarchs of Georgia" (rendered tables) and the rulers' articles, and
#     ruwiki "Цари Грузии" (Imereti) or the principalities' ruwiki lists; disagreements noted, *disputed* where the sources differ by more than a year)
USED = set()
LEG_R = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGA}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基')):
    if e == '' and s != '':
        ep = 'unknown'
    if s == '' and e != '':
        sp = 'unknown'
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:                                    # "George VI (Giorgi-Malakia Abashidze)": the other name goes to alt_name (V20: no brackets in names)
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=ae, alt_name_zh=az,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.king'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title]])"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz, src=src)
MO, RC, RG, EF = 'monarch', 'rival_claimant', 'regent', 'effective_ruler'
X, C_ = 'exact', 'circa'
KNG, QN, REG, MTV = ('title.king', 'title.queen', 'title.regent', 'title.mtavari')
LI = ('enwiki "List of monarchs of Georgia", "Kingdom of Imereti"; ruwiki "Цари Грузии"', '英文维基“格鲁吉亚君主列表”“伊梅雷蒂王国”；俄文维基“格鲁吉亚诸王”')
LW = ('enwiki "List of monarchs of Georgia", "Kingdom of Western Georgia"; ruwiki "Цари Грузии"', '英文维基“格鲁吉亚君主列表”“西格鲁吉亚王国”；俄文维基“格鲁吉亚诸王”')

# --- Kingdom of Western Georgia (P01412) and its restorations (P01413)
RR(WG, LW, [
    ('R023749', 'David VI Narin', '大卫六世·纳林', 1259, 1293, MO, X, X, 'son of Queen Rusudan; co-king of Georgia under the Mongols 1247–1259 (P00445); king in the west from the rising of 1259 (Imereti article 1258)', '鲁苏丹女王之子；1247—1259年为蒙古治下格鲁吉亚之共治王（P00445）；1259年起事后为西部之王（伊梅雷蒂条作1258年）'),
    ('R023750', 'Constantine I', '君士坦丁一世', 1293, 1327, MO, X, X, 'son of David VI; his brother Michael held Argveti, Racha and Lechkhumi as a rival king (enwiki "Kingdom of Western Georgia"; ruwiki 1293–1327; the Imereti list 1326)', '大卫六世之子；其弟米哈伊尔据阿尔格韦季、拉恰与列奇胡米为对立之王（英文维基“西格鲁吉亚王国”；俄文维基1293—1327年；伊梅雷蒂列表作1326年）'),
    ('R023751', 'Michael', '米哈伊尔', 1327, 1329, MO, X, X, 'son of David VI, rival king in the east of the kingdom during his brother\'s reign', '大卫六世之子，其兄在位时为王国东部之对立之王'),
    ('R023752', 'Bagrat I the Little', '小巴格拉特一世', 1329, 1330, MO, X, X, 'son of Michael, a minor under a council of regency; captured by George V (1330) and given the duchy of Shorapani; d. 1372', '米哈伊尔之子，幼年由摄政会议辅政；1330年为乔治五世所擒，受封绍拉帕尼公国；卒于1372年')],
   SRC_WG)
RR(WG2, LW, [
    ('R023753', 'Alexander I', '亚历山大一世', 1387, 1389, MO, X, X, 'son of Bagrat I, duke of Shorapani from 1372; crowned at Gelati (1387)', '巴格拉特一世之子，1372年起为绍拉帕尼公；于格拉特加冕（1387年）'),
    ('R023754', 'George I', '格奥尔基一世', 1389, 1392, MO, X, X, 'brother of Alexander I; fell fighting Vameq Dadiani (1392)', '亚历山大一世之弟；战死于瓦梅克·达迪阿尼之役（1392年）'),
    ('R023755', 'Constantine II', '君士坦丁二世', 1396, 1401, MO, X, X, 'brother of Alexander I and George I; fell at Chaliani against Mamia II Dadiani (1401); his nephew Demetrius was not crowned (the enwiki list counts him as king 1401–1412)', '亚历山大一世与格奥尔基一世之弟；征马米亚二世·达迪阿尼，战死于恰利阿尼（1401年）；其侄德米特里未加冕（英文维基列表以其为1401—1412年之王）')],
   SRC_WG)

# --- Kingdom of Imereti (P00730)
SRC_I = 'enwiki;' + RU
RR(IME, LI, [
    ('R014424', 'Bagrat II', '巴格拉特二世', 1463, 1466, MO, X, X, 'duke of Samokalako from c. 1455; king of Imereti after Chikhori (1463); king of Georgia as Bagrat VI from 1466 (P00445), d. 1478', '约1455年起为萨莫卡拉科公；奇霍里后为伊梅雷蒂王（1463年）；1466年起为格鲁吉亚王巴格拉特六世（P00445），卒于1478年'),
    ('R014425', 'Alexander II', '亚历山大二世', 1484, 1510, MO, X, X, 'son of Bagrat VI; failed to be crowned in 1478 and fought from Racha; crowned at Kutaisi (1484; ruwiki 1483); d. 1 April 1510', '巴格拉特六世之子；1478年未能加冕，据拉恰作战；于库塔伊西加冕（1484年；俄文维基作1483年）；卒于1510年4月1日'),
    ('R014426', 'Bagrat III', '巴格拉特三世', 1510, 1565, MO, X, X, 'son of Alexander II; b. 23 September 1495; the Ottoman invasions of 1512–1549', '亚历山大二世之子；生于1495年9月23日；1512—1549年奥斯曼诸入侵'),
    ('R014427', 'George II', '乔治二世', 1565, 1585, MO, X, X, 'son of Bagrat III (ruwiki from 1564); the "alliance of three Georges" with Guria and Mingrelia', '巴格拉特三世之子（俄文维基作1564年起）；与古里亚及明格列利亚之“三乔治同盟”'),
    ('R014428', 'Levan', '莱万', 1585, 1588, MO, X, X, 'son of George II; captured by Mamia IV Dadiani and died in captivity (ruwiki 1585–1588; enwiki 1585–1590)', '乔治二世之子；为马米亚四世·达迪阿尼所擒，死于囚中（俄文维基1585—1588年；英文维基1585—1590年）', 'disputed'),
    ('R014429', 'Rostom', '罗斯托姆', 1588, 1589, MO, X, X, 'son of Prince Constantine; first reign, raised by Mamia IV Dadiani (ruwiki; enwiki counts his reign from 1590)', '康斯坦丁王子之子；第一次在位，为马米亚四世·达迪阿尼所立（俄文维基；英文维基自1590年计）', 'disputed'),
    ('R014430', 'Bagrat IV', '巴格拉特四世', 1589, 1590, MO, X, X, 'grandson of Bagrat III, set up by George II Gurieli with Ottoman troops; deposed by Simon I of Kartli (enwiki 1590)', '巴格拉特三世之孙，乔治二世·古里埃利借奥斯曼兵所立；为卡尔特利之西蒙一世所废（英文维基作1590年）'),
    ('R014431', 'Rostom', '罗斯托姆', 1590, 1605, MO, X, X, 'second reign, restored with Manuchar I Dadiani\'s help; d. 1605', '第二次在位，借马努查尔一世·达迪阿尼之助复位；卒于1605年'),
    ('R014432', 'George III', '乔治三世', 1605, 1639, MO, X, X, 'son of Prince Constantine; overshadowed by Levan II Dadiani', '康斯坦丁王子之子；为莱万二世·达迪阿尼所掩'),
    ('R014433', 'Alexander III', '亚历山大三世', 1639, 1660, MO, X, X, 'son of George III; oath to Tsar Alexis (1651); won Bandza (1658); d. 1 March 1660', '乔治三世之子；向阿列克谢沙皇宣誓（1651年）；胜于班扎（1658年）；卒于1660年3月1日'),
    (None, 'Nestan-Darejan', '涅斯坦-达雷詹', 1660, 1668, EF, X, X, 'widow of Alexander III, daughter of Teimuraz I of Kakheti; "the core of power", signing before her stepson Bagrat V, whom she had blinded; killed 1668', '亚历山大三世之遗孀，卡赫季泰穆拉兹一世之女；“权力之核心”，署名于其继子巴格拉特五世之前，并令刺瞎之；1668年遇害', '', QN),
    ('R014434', 'Bagrat V the Blind', '盲者巴格拉特五世', 1660, 1661, MO, X, X, 'son of Alexander III, first reign (enwiki "Bagrat IV of Imereti": reigns 1660–61, 1663–68, 1669–78, 1679–81)', '亚历山大三世之子，第一次在位（英文维基作“伊梅雷蒂之巴格拉特四世”：1660—1661、1663—1668、1669—1678、1679—1681年在位）'),
    (None, 'Vameq III Dadiani', '瓦梅克三世·达迪阿尼', 1661, 1661, MO, X, X, 'prince of Mingrelia 1658–1661; briefly king of Imereti (ruwiki 1660–1661)', '1658—1661年为明格列利亚公；短暂为伊梅雷蒂王（俄文维基作1660—1661年）'),
    ('R014435', 'Archil', '阿尔奇尔', 1661, 1663, MO, X, X, 'son of Vakhtang V of Kartli; first reign (later king of Kakheti 1664–1675)', '卡尔特利瓦赫坦格五世之子；第一次在位（后为卡赫季王，1664—1675年）'),
    ('R014436', 'Demetrius Gurieli', '德米特里·古里埃利', 1663, 1664, MO, X, X, 'prince of Guria; deposed and blinded', '古里亚公；被废并被刺瞎'),
    ('R014437', 'Bagrat V the Blind', '盲者巴格拉特五世', 1664, 1668, MO, X, X, 'second reign (his article 1663; the list 1664); ruwiki gives Archil 1668–1669', '第二次在位（本人条作1663年；列表作1664年）；俄文维基作1668—1669年为阿尔奇尔'),
    ('R014438', 'Bagrat V the Blind', '盲者巴格拉特五世', 1669, 1678, MO, X, X, 'third reign', '第三次在位'),
    ('R014439', 'Archil', '阿尔奇尔', 1678, 1679, MO, X, X, 'second reign in Imereti (enwiki)', '于伊梅雷蒂第二次在位（英文维基）'),
    ('R014440', 'Bagrat V the Blind', '盲者巴格拉特五世', 1679, 1681, MO, X, X, 'fourth reign; d. 1681', '第四次在位；卒于1681年'),
    ('R014441', 'George IV (George III Gurieli)', '乔治四世（乔治三世·古里埃利）', 1681, 1683, MO, X, X, 'prince of Guria 1664–1684, married Bagrat V\'s widow Tamar; killed in 1684 trying to recover the throne', '1664—1684年为古里亚公，娶巴格拉特五世之遗孀塔玛尔；1684年谋复位战死'),
    ('R014442', 'Alexander IV', '亚历山大四世', 1683, 1690, MO, X, X, 'natural son of Bagrat V, recognised by the Ottomans; turned to Persia (1689) and was expelled (1690)', '巴格拉特五世之庶子，获奥斯曼承认；1689年转投波斯，1690年被逐'),
    ('R014443', 'Archil', '阿尔奇尔', 1690, 1691, MO, X, X, 'third reign', '第三次在位'),
    ('R014444', 'Alexander IV', '亚历山大四世', 1691, 1695, MO, X, X, 'second reign; d. 1695', '第二次在位；卒于1695年'),
    ('R014445', 'Archil', '阿尔奇尔', 1695, 1696, MO, X, X, 'fourth reign', '第四次在位'),
    ('R014446', 'George V (George IV Gochia)', '乔治五世（乔治四世·戈奇亚）', 1696, 1698, MO, X, X, 'a relative of the Bagrationi married to Tamar Abashidze; ruled under Giorgi-Malakia Abashidze\'s overlordship', '巴格拉季奥尼家之亲属，娶塔玛尔·阿巴希泽；在吉奥尔吉-马拉基亚·阿巴希泽之控制下统治'),
    ('R014447', 'Archil', '阿尔奇尔', 1698, 1698, MO, X, X, 'fifth reign (the list 1698–1699); retired to Russia, d. 1713', '第五次在位（列表作1698—1699年）；退居俄国，卒于1713年'),
    ('R014448', 'Simon', '西蒙', 1698, 1701, MO, X, X, 'natural son of Alexander IV, under Giorgi-Malakia Abashidze\'s overlordship; d. 1701', '亚历山大四世之庶子，在吉奥尔吉-马拉基亚·阿巴希泽控制下；卒于1701年'),
    ('R014449', 'Mamia (Mamia III Gurieli)', '马米亚（马米亚三世·古里埃利）', 1701, 1702, MO, X, X, 'prince of Guria 1689–1714; first reign, abdicated', '1689—1714年为古里亚公；第一次在位，退位'),
    ('R014450', 'George VI (Giorgi-Malakia Abashidze)', '乔治六世（吉奥尔吉-马拉基亚·阿巴希泽）', 1702, 1707, MO, X, X, 'of the house of Abashidze, regent and overlord of the kings since 1696; deposed by a revolt of the nobles (enwiki numbers him George V)', '阿巴希泽家，1696年起为诸王之摄政与主宰；为贵族起事所废（英文维基称乔治五世）'),
    (None, 'George VII', '乔治七世', 1703, 1707, RC, X, X, 'natural son of Alexander IV, proclaimed by the loyal nobles with Ottoman approval (1702–1703) against Giorgi-Malakia (enwiki numbers him George VI)', '亚历山大四世之庶子，忠诚贵族在奥斯曼认可下立之（1702—1703年），以抗吉奥尔吉-马拉基亚（英文维基称乔治六世）'),
    ('R014451', 'George VII', '乔治七世', 1707, 1711, MO, X, X, 'first reign as king in possession', '第一次实际在位'),
    ('R014452', 'Mamia (Mamia III Gurieli)', '马米亚（马米亚三世·古里埃利）', 1711, 1712, MO, X, X, 'second reign', '第二次在位'),
    ('R014453', 'George VII', '乔治七世', 1712, 1713, MO, X, X, 'second reign', '第二次在位'),
    ('R014454', 'Mamia (Mamia III Gurieli)', '马米亚（马米亚三世·古里埃利）', 1713, 1714, MO, X, X, 'third reign; died on the throne (5 January 1714)', '第三次在位；卒于王位（1714年1月5日）'),
    ('R014455', 'George VII', '乔治七世', 1714, 1716, MO, X, X, 'third reign (from 5 January 1714)', '第三次在位（1714年1月5日起）'),
    ('R014456', 'George VIII (George IV Gurieli)', '乔治八世（乔治四世·古里埃利）', 1716, 1716, MO, X, X, 'prince of Guria; seized the crown and abandoned it the same year (enwiki "George IV Gurieli")', '古里亚公；夺王冠，同年弃之（英文维基“乔治四世·古里埃利”）'),
    ('R014457', 'George VII', '乔治七世', 1719, 1720, MO, X, X, 'fourth reign after an interregnum (1716–1719); d. 22 February 1720', '经空位（1716—1719年）后第四次在位；卒于1720年2月22日'),
    (None, 'George VIII (George IV Gurieli)', '乔治八世（乔治四世·古里埃利）', 1720, 1720, MO, X, X, 'second seizure, 27 February to June 1720 (enwiki list; ruwiki)', '第二次夺位，1720年2月27日至6月（英文维基列表；俄文维基）', 'disputed'),
    ('R014458', 'Alexander V', '亚历山大五世', 1720, 1741, MO, X, X, 'son of George VII, crowned with Ottoman auxiliaries (June 1720); ousted in the coup of 1741', '乔治七世之子，借奥斯曼援兵加冕（1720年6月）；1741年政变中被逐'),
    ('R014459', 'George IX', '乔治九世', 1741, 1741, MO, X, X, 'brother of Alexander V, enthroned in the Ottoman-sponsored coup and deposed the same year (enwiki numbers him George VII)', '亚历山大五世之弟，于奥斯曼支持之政变中即位，同年被废（英文维基称乔治七世）'),
    ('R014460', 'Alexander V', '亚历山大五世', 1741, 1746, MO, X, X, 'second reign (the list 1742)', '第二次在位（列表作1742年）'),
    ('R014461', 'Mamuka', '马穆卡', 1746, 1749, MO, X, X, 'brother of Alexander V, installed as a rival king and deposed (1749)', '亚历山大五世之弟，被立为对立之王，1749年被废'),
    ('R014462', 'Alexander V', '亚历山大五世', 1749, 1752, MO, X, X, 'third reign; d. March 1752', '第三次在位；卒于1752年3月'),
    ('R014463', 'Solomon I', '所罗门一世', 1752, 1766, MO, X, X, 'son of Alexander V; Khresili (1757); the ban on the slave trade (1759)', '亚历山大五世之子；赫雷西利（1757年）；禁奴隶贸易（1759年）'),
    ('R014464', 'Teimuraz', '泰穆拉兹', 1766, 1768, MO, X, X, 'son of Mamuka, set up by the Ottomans against his cousin Solomon I', '马穆卡之子，奥斯曼立之以抗其堂兄所罗门一世'),
    ('R014465', 'Solomon I', '所罗门一世', 1768, 1784, MO, X, X, 'second reign; d. 23 April 1784', '第二次在位；卒于1784年4月23日'),
    ('R014466', 'David II', '大卫二世', 1784, 1789, MO, X, X, 'son of George IX, proclaimed king on 4 May 1784 with Katsia II Dadiani\'s support', '乔治九世之子，借卡奇亚二世·达迪阿尼之助于1784年5月4日称王'),
    ('R014467', 'Solomon II', '所罗门二世', 1789, 1790, MO, X, X, 'grandson of Alexander V and of Heraclius II; won at Matkhoji (11 July 1789)', '亚历山大五世与埃雷克勒二世之外孙；胜于马特霍吉（1789年7月11日）'),
    ('R014468', 'David II', '大卫二世', 1790, 1791, MO, X, X, 'second reign with Ottoman and Dagestani forces; final defeat 1792', '借奥斯曼与达吉斯坦兵第二次在位；1792年最终败北'),
    ('R014469', 'Solomon II', '所罗门二世', 1792, 1804, MO, X, X, 'second reign; accepted Russian suzerainty at Elaznauri (1804), king under it until deposed by Russia (1810); d. at Trabzon 7 February 1815', '第二次在位；于埃拉兹瑙里接受俄国宗主权（1804年），其下为王至为俄国所废（1810年）；1815年2月7日卒于特拉布宗')],
   SRC_I)

# --- Principality of Guria (add)
LGU = ('enwiki "Principality of Guria" and the princes\' articles; ruwiki "Гурийское княжество"', '英文维基“古里亚公国”及诸公条；俄文维基“古里亚公国”')
SRC_GU = 'enwiki;' + RU
RR(GUR, LGU, [
    (None, 'Mamia Gurieli', '马米亚·古里埃利', 1463, 1469, MO, X, C_, 'son of Liparit I Dadiani, the first Gurieli; duke from c. 1450 (ruwiki c. 1450–1469); prince after Chikhori', '利帕里特一世·达迪阿尼之子，首位古里埃利；约1450年起为公（俄文维基约1450—1469年）；奇霍里后为执政公'),
    (None, 'Kakhaber II Gurieli', '卡哈贝尔二世·古里埃利', 1469, 1483, MO, C_, X, 'son of Mamia; conquered Adjara and Chaneti; d. 1483', '马米亚之子；征阿扎尔与恰涅季；卒于1483年'),
    (None, 'George I Gurieli', '乔治一世·古里埃利', 1483, 1512, MO, X, X, 'son of Kakhaber II; recognised as sovereign prince (1491)', '卡哈贝尔二世之子；获承认为主权公侯（1491年）'),
    (None, 'Mamia I Gurieli', '马米亚一世·古里埃利', 1512, 1534, MO, X, X, 'son of George I; captured in the Zygian expedition (1533) and ransomed', '乔治一世之子；征齐吉亚时被擒（1533年），赎回'),
    (None, 'Rostom Gurieli', '罗斯托姆·古里埃利', 1534, 1564, MO, X, X, 'son of Mamia I; Murjakheti (1535), Sokhoista (1545)', '马米亚一世之子；穆尔贾赫季（1535年），索霍伊斯塔（1545年）'),
    (None, 'George II Gurieli', '乔治二世·古里埃利', 1564, 1583, MO, X, X, 'son of Rostom; submitted to the Ottomans (1581); driven out by the Mingrelians (1583)', '罗斯托姆之子；臣服奥斯曼（1581年）；为明格列利亚人所逐（1583年）'),
    (None, 'Vakhtang I Gurieli', '瓦赫坦格一世·古里埃利', 1583, 1587, MO, X, X, 'client of Mamia IV Dadiani; sponsor of Shemokmedi', '马米亚四世·达迪阿尼所立；舍莫克梅迪之赞助者'),
    (None, 'George II Gurieli', '乔治二世·古里埃利', 1587, 1600, MO, X, X, 'second reign with Ottoman support; d. 1600', '借奥斯曼之助第二次在位；卒于1600年'),
    (None, 'Mamia II Gurieli', '马米亚二世·古里埃利', 1600, 1625, MO, X, X, 'son of George II; retook Adjara (1609), tributary to the Porte (13 December 1614); murdered by his son (1625)', '乔治二世之子；收复阿扎尔（1609年），向奥斯曼纳贡（1614年12月13日）；为其子所杀（1625年）'),
    (None, 'Simon Gurieli', '西蒙·古里埃利', 1625, 1625, MO, X, X, 'son and murderer of Mamia II; blinded by Levan II Dadiani (enwiki "Simon II Gurieli"; ruwiki Simon I)', '马米亚二世之子与弑父者；为莱万二世·达迪阿尼所刺瞎（英文维基“西蒙二世·古里埃利”；俄文维基作西蒙一世）'),
    (None, 'Malakia I Gurieli', '马拉基亚一世·古里埃利', 1625, 1639, MO, X, X, 'son of George II, Catholicos of Abkhazia (as Malakia II) from 1619 and prince of Guria (ruwiki omits him and gives Kaikhosro I 1625–1658)', '乔治二世之子，1619年起为阿布哈兹大公牧首（称马拉基亚二世）兼古里亚公（俄文维基缺，作凯霍斯罗一世1625—1658年）', 'disputed'),
    (None, 'Vakhtang II Gurieli', '瓦赫坦格二世·古里埃利', 1639, 1640, MO, X, X, 'installed by Levan II Dadiani as his vassal', '莱万二世·达迪阿尼所立之附庸'),
    (None, 'Kaikhosro I Gurieli', '凯霍斯罗一世·古里埃利', 1640, 1658, MO, X, X, 'installed by Levan II Dadiani; expelled by Alexander III after Bandza (1658)', '莱万二世·达迪阿尼所立；班扎（1658年）后为亚历山大三世所逐'),
    (None, 'Demetrius Gurieli', '德米特里·古里埃利', 1658, 1664, MO, X, X, 'king of Imereti 1663–1664 (ruwiki 1659–1668)', '1663—1664年为伊梅雷蒂王（俄文维基1659—1668年）', 'disputed'),
    (None, 'George III Gurieli', '乔治三世·古里埃利', 1664, 1684, MO, X, X, 'son of Kaikhosro I; king of Imereti 1681–1683; killed in battle 1684 (ruwiki from 1669)', '凯霍斯罗一世之子；1681—1683年为伊梅雷蒂王；1684年战死（俄文维基作1669年起）', 'disputed'),
    (None, 'Malakia II Gurieli', '马拉基亚二世·古里埃利', 1684, 1685, MO, X, X, 'brother of George III; overthrown and blinded by his nephew', '乔治三世之弟；为其侄推翻并刺瞎'),
    (None, 'Kaikhosro II Gurieli', '凯霍斯罗二世·古里埃利', 1685, 1689, MO, X, X, 'son of George III; killed by agents of the pasha of Childir', '乔治三世之子；为奇尔德尔帕夏之人所杀'),
    (None, 'Malakia II Gurieli', '马拉基亚二世·古里埃利', 1689, 1689, MO, X, X, 'restored by the Ottomans and deposed by the nobility', '为奥斯曼复立，为贵族所废'),
    (None, 'Mamia III Gurieli', '马米亚三世·古里埃利', 1689, 1714, MO, X, X, 'son of George III; king of Imereti 1701–1702, 1711–1712, 1713–1714; d. 5 January 1714', '乔治三世之子；1701—1702、1711—1712、1713—1714年为伊梅雷蒂王；卒于1714年1月5日'),
    (None, 'George IV Gurieli', '乔治四世·古里埃利', 1712, 1714, RG, X, X, 'installed by his father as regent of Guria while Mamia III reigned in Imereti', '其父于伊梅雷蒂在位时立为古里亚摄政', '', REG),
    (None, 'George IV Gurieli', '乔治四世·古里埃利', 1714, 1726, MO, X, X, 'prince in his own right; king of Imereti in 1716 (and 1720 in the enwiki list); d. 1726', '自立为公；1716年为伊梅雷蒂王（英文维基列表另有1720年）；卒于1726年'),
    (None, 'Kaikhosro III Gurieli', '凯霍斯罗三世·古里埃利', 1716, 1717, RC, X, X, 'brother of George IV, a rival prince; emigrated to Russia (1724)', '乔治四世之弟，对立之公；1724年移居俄国'),
    (None, 'Mamia IV Gurieli', '马米亚四世·古里埃利', 1726, 1756, MO, X, X, 'son of George IV; first reign (ruwiki 1726–1744 under the older chronology)', '乔治四世之子；第一次在位（俄文维基依旧年代学作1726—1744年）', 'disputed'),
    (None, 'George V Gurieli', '乔治五世·古里埃利', 1756, 1758, MO, X, X, 'brother of Mamia IV; first reign', '马米亚四世之弟；第一次在位', 'disputed'),
    (None, 'Mamia IV Gurieli', '马米亚四世·古里埃利', 1758, 1765, MO, X, X, 'second reign', '第二次在位', 'disputed'),
    (None, 'George V Gurieli', '乔治五世·古里埃利', 1765, 1771, MO, X, X, 'second reign', '第二次在位', 'disputed'),
    (None, 'Mamia IV Gurieli', '马米亚四世·古里埃利', 1771, 1776, MO, X, X, 'third reign; d. 1778 or 1784', '第三次在位；卒于1778或1784年', 'disputed'),
    (None, 'George V Gurieli', '乔治五世·古里埃利', 1776, 1788, MO, X, X, 'third reign; d. 1788', '第三次在位；卒于1788年', 'disputed'),
    (None, 'Simon III Gurieli', '西蒙三世·古里埃利', 1788, 1792, MO, X, X, 'son of George V (1788/89–1792; ruwiki "Simon II", 1744–1792 with an interval)', '乔治五世之子（1788/89—1792年；俄文维基作“西蒙二世”，1744—1792年，有中断）', 'disputed'),
    (None, 'Vakhtang III Gurieli', '瓦赫坦格三世·古里埃利', 1792, 1797, MO, X, X, 'brother of Simon III; deposed by Kaikhosro IV (ruwiki to 1803)', '西蒙三世之弟；为凯霍斯罗四世所废（俄文维基作至1803年）', 'disputed'),
    (None, 'Mamia V Gurieli', '马米亚五世·古里埃利', 1797, 1810, MO, X, X, 'son of Simon III, b. 1789; ruling in his own right from 1809; Russian treaty (19 June 1810); prince under Russia until his death (21 November 1826)', '西蒙三世之子，生于1789年；1809年起亲政；与俄国订约（1810年6月19日）；在俄国下为公至其卒（1826年11月21日）'),
    (None, 'Kaikhosro IV Gurieli', '凯霍斯罗四世·古里埃利', 1797, 1809, RG, X, X, 'uncle of Mamia V, de facto ruler as regent', '马米亚五世之叔，以摄政为实际统治者', '', REG)],
   SRC_GU, title=MTV)

# --- Principality of Mingrelia (add)
LMI = ('enwiki "Principality of Mingrelia" and the princes\' articles; ruwiki "Список владетелей Мегрелии" (after Toumanoff 1990)', '英文维基“明格列利亚公国”及诸公条；俄文维基“明格列利亚统治者列表”（据图马诺夫1990年）')
SRC_MI = 'enwiki;' + RU
RR(MIN, LMI, [
    (None, 'Liparit I Dadiani', '利帕里特一世·达迪阿尼', 1463, 1470, MO, X, X, 'eristavi of Odishi from 1414; prince after Chikhori; d. 1470', '1414年起为奥迪希埃里斯塔维；奇霍里后为执政公；卒于1470年'),
    (None, 'Shamadavle Dadiani', '沙马达夫莱·达迪阿尼', 1470, 1474, MO, X, X, 'son of Liparit I', '利帕里特一世之子'),
    (None, 'Vameq II Dadiani', '瓦梅克二世·达迪阿尼', 1474, 1482, MO, X, X, 'raided Imereti (1477); helped Constantine II take Kutaisi (1479)', '袭伊梅雷蒂（1477年）；助君士坦丁二世取库塔伊西（1479年）'),
    (None, 'Liparit II Dadiani', '利帕里特二世·达迪阿尼', 1482, 1512, MO, X, X, 'grandnephew of Vameq II; with Constantine II against Alexander II (1487), later reconciled', '瓦梅克二世之侄孙；从君士坦丁二世攻亚历山大二世（1487年），后和解'),
    (None, 'Mamia III Dadiani', '马米亚三世·达迪阿尼', 1512, 1533, MO, X, X, 'son of Liparit II; killed in the Zygian expedition (31 January 1533; ruwiki 1532)', '利帕里特二世之子；征齐吉亚时战死（1533年1月31日；俄文维基作1532年）'),
    (None, 'Levan I Dadiani', '莱万一世·达迪阿尼', 1533, 1572, MO, X, X, 'son of Mamia III; imprisoned by Bagrat III (1546), escaped and won Ottoman support for independence; d. 1572 (ruwiki 1532–1546 under the traditional chronology)', '马米亚三世之子；为巴格拉特三世所囚（1546年），脱逃后借奥斯曼之助独立；卒于1572年（俄文维基依传统年代学作1532—1546年）', 'disputed'),
    (None, 'George III Dadiani', '乔治三世·达迪阿尼', 1572, 1573, MO, X, X, 'son of Levan I; ousted by his brother (Toumanoff\'s dates; the traditional chronology 1546–1574)', '莱万一世之子；为其弟所逐（图马诺夫年代；传统年代学作1546—1574年）', 'disputed'),
    (None, 'Mamia IV Dadiani', '马米亚四世·达迪阿尼', 1573, 1578, MO, X, X, 'brother of George III; first reign (ruwiki 1574)', '乔治三世之弟；第一次在位（俄文维基作1574年）', 'disputed'),
    (None, 'George III Dadiani', '乔治三世·达迪阿尼', 1578, 1582, MO, X, X, 'second reign, restored through George II of Imereti; d. 1582', '借伊梅雷蒂乔治二世复位，第二次在位；卒于1582年', 'disputed'),
    (None, 'Mamia IV Dadiani', '马米亚四世·达迪阿尼', 1582, 1590, MO, X, X, 'second reign; captured Levan of Imereti; d. 1590', '第二次在位；擒伊梅雷蒂之莱万；卒于1590年'),
    (None, 'Manuchar I Dadiani', '马努查尔一世·达迪阿尼', 1590, 1611, MO, X, X, 'repelled Simon I of Kartli and secured Rostom in Imereti; d. 1611', '击退卡尔特利之西蒙一世，扶罗斯托姆于伊梅雷蒂；卒于1611年'),
    (None, 'Levan II Dadiani', '莱万二世·达迪阿尼', 1611, 1657, MO, X, X, 'son of Manuchar I; the dominant ruler of western Georgia; d. 1657', '马努查尔一世之子；西格鲁吉亚之最强统治者；卒于1657年'),
    (None, 'Liparit III Dadiani', '利帕里特三世·达迪阿尼', 1657, 1658, MO, X, X, 'nephew of Levan II; deposed after Bandza (1658)', '莱万二世之侄；班扎（1658年）后被废'),
    (None, 'Vameq III Dadiani', '瓦梅克三世·达迪阿尼', 1658, 1661, MO, X, X, 'lord of Salipartiano, installed by Alexander III; briefly king of Imereti (1661); deposed and killed', '萨利帕尔蒂阿诺领主，亚历山大三世所立；短暂为伊梅雷蒂王（1661年）；被废遇害'),
    (None, 'Levan III Dadiani', '莱万三世·达迪阿尼', 1661, 1680, MO, X, X, 'born Shamadavle; opponent of Bagrat V; d. 1680', '本名沙马达夫莱；与巴格拉特五世为敌；卒于1680年'),
    (None, 'Levan IV Dadiani', '莱万四世·达迪阿尼', 1681, 1691, MO, X, X, 'natural son of Levan III, the last of the first house; forced to abdicate (1691) (his article 1683–1691; ruwiki 1680–1682)', '莱万三世之庶子，第一达迪阿尼家之末；1691年被迫退位（本人条作1683—1691年；俄文维基1680—1682年）', 'disputed'),
    (None, 'George IV Dadiani', '乔治四世·达迪阿尼', 1691, 1704, MO, X, X, 'of the Chikovani, called Lipartiani, founder of the second Dadiani house; first reign (ruwiki from 1682)', '奇科瓦尼家，号利帕尔蒂阿尼，第二达迪阿尼家之祖；第一次在位（俄文维基作1682年起）', 'disputed'),
    (None, 'Katsia I Dadiani', '卡奇亚一世·达迪阿尼', 1704, 1710, MO, X, X, 'son of George IV; d. 1710', '乔治四世之子；卒于1710年'),
    (None, 'George IV Dadiani', '乔治四世·达迪阿尼', 1710, 1715, MO, X, X, 'second reign; deposed by his son Bezhan', '第二次在位；为其子贝然所废'),
    (None, 'Bezhan Dadiani', '贝然·达迪阿尼', 1715, 1728, MO, X, X, 'tutor of Alexander V of Imereti; murdered by Ottoman agents (1728)', '挟制伊梅雷蒂之亚历山大五世；为奥斯曼之人所杀（1728年）'),
    (None, 'Otia Dadiani', '奥蒂亚·达迪阿尼', 1728, 1757, MO, X, X, 'son of Bezhan; d. 1757', '贝然之子；卒于1757年'),
    (None, 'Katsia II Dadiani', '卡奇亚二世·达迪阿尼', 1758, 1788, MO, X, X, 'son of Otia (ruwiki 1757); joined the Ottoman invasion of 1765; d. 6 December 1788', '奥蒂亚之子（俄文维基作1757年）；1765年从奥斯曼入侵；卒于1788年12月6日'),
    (None, 'Grigol Dadiani', '格里戈尔·达迪阿尼', 1788, 1791, MO, X, X, 'son of Katsia II; first reign', '卡奇亚二世之子；第一次在位'),
    (None, 'Manuchar II Dadiani', '马努查尔二世·达迪阿尼', 1791, 1793, MO, X, X, 'brother of Grigol, ruling as his rival with Imeretian support', '格里戈尔之弟，借伊梅雷蒂之助与其兄对立统治'),
    (None, 'Tariel Dadiani', '塔里埃尔·达迪阿尼', 1793, 1794, MO, X, X, 'brother of Grigol, backed by Solomon II; again briefly in 1802', '格里戈尔之弟，所罗门二世所支持；1802年复短暂在位'),
    (None, 'Grigol Dadiani', '格里戈尔·达迪阿尼', 1794, 1803, MO, X, X, 'second and third reigns (Tariel briefly in 1802); Russian treaty of 1 December 1803; prince under Russia until his death (23 October 1804)', '第二与第三次在位（1802年塔里埃尔短暂在位）；1803年12月1日与俄国订约；在俄国下为公至其卒（1804年10月23日）')],
   SRC_MI, title=MTV)

# --- Principality of Abkhazia (add); the enwiki list (Georgian State Encyclopedia) gives approximate reigns before 1757
LAB = ('enwiki "Principality of Abkhazia" and the princes\' articles; ruwiki "Абхазское княжество"', '英文维基“阿布哈兹公国”及诸公条；俄文维基“阿布哈兹公国”')
SRC_AB = 'enwiki;' + RU
RR(ABP, LAB, [
    (None, 'Putu Sharvashidze', '普图·沙尔瓦希泽', 1580, 1620, MO, C_, C_, 'allied with and then defeated and executed by Levan II Dadiani (ruwiki)', '先与莱万二世·达迪阿尼结盟，后为其所败并处死（俄文维基）', 'disputed'),
    (None, 'Seteman Sharvashidze', '塞特曼·沙尔瓦希泽', 1620, 1640, MO, C_, C_, 'renewed the war with Mingrelia to the Kodori', '再与明格列利亚交战，推进至科多里河', 'disputed'),
    (None, 'Sustar Sharvashidze', '苏斯塔尔·沙尔瓦希泽', 1640, 1665, MO, C_, C_, 'advanced to the Ghalidzga after Levan II\'s death (1657)', '莱万二世卒（1657年）后推进至加利兹加河', 'disputed'),
    (None, 'Zegnak Sharvashidze', '泽格纳克·沙尔瓦希泽', 1665, 1700, MO, C_, C_, 'took power from his nephew Sorek, who had pushed to the Enguri; divided the principality among his sons', '夺其侄索雷克（已推进至因古里河）之权；分公国于诸子', 'disputed'),
    (None, 'Rostom Sharvashidze', '罗斯托姆·沙尔瓦希泽', 1700, 1730, MO, C_, C_, 'eldest son of Zegnak, prince of Abkhazia proper (Bzyb) at Lykhny', '泽格纳克长子，驻利赫内之本部阿布哈兹（布济布）之公', 'disputed'),
    (None, 'Manuchar Sharvashidze', '马努查尔·沙尔瓦希泽', 1730, 1757, MO, C_, X, 'removed and exiled by the Ottomans with his brothers (1757)', '与诸弟为奥斯曼所免并流放（1757年）', 'disputed'),
    (None, 'Zurab Sharvashidze', '祖拉布·沙尔瓦希泽', 1757, 1780, MO, X, C_, 'brother of Manuchar; led risings against the Ottomans and was deposed (enwiki list c. 1750–1780)', '马努查尔之弟；领导反奥斯曼起事，被废（英文维基列表约1750—1780年）', 'disputed'),
    (None, 'Kelesh Ahmed-Bey Sharvashidze', '克列什·艾哈迈德贝伊·沙尔瓦希泽', 1780, 1808, MO, C_, X, 'son of Manuchar; Muslim; took Samurzakano, turned back the Ottoman squadron (1806); murdered 2 May 1808', '马努查尔之子；穆斯林；取萨穆尔扎卡诺，退奥斯曼舰队（1806年）；1808年5月2日遇害'),
    (None, 'Aslan-Bey Sharvashidze', '阿斯兰贝伊·沙尔瓦希泽', 1808, 1810, MO, X, X, 'son of Kelesh Bey, pro-Ottoman; driven out by the Russians (1810)', '克列什贝伊之子，亲奥斯曼；为俄军所逐（1810年）'),
    (None, 'Sefer Ali-Bey Sharvashidze', '塞费尔·阿里贝伊·沙尔瓦希泽', 1808, 1810, RC, X, X, 'brother of Aslan Bey, baptised George; claimed the principality as a Russian vassal and was installed in 1810 (prince under Russia 1810–1821)', '阿斯兰贝伊之弟，受洗名格奥尔基；以俄国附庸自称公，1810年受立（1810—1821年为俄国下之公）')],
   SRC_AB, title=MTV)
assert {r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED} == set(), \
    ('unchecked legacy ruler rows left', sorted(r['ruler_id'] for r in d.t['rulers'] if r['ruler_id'] in LEG_R and r['ruler_id'] not in USED))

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
FEU = 'gov.mon.feudal'
def S(pid, gov, caps, rel, lang, eth, govtype=FEU, gcert='probable'):
    s_, e_ = whole(pid)
    att_rng(pid, 'government_type', govtype, '', s_, e_, 'true', gov[0], gov[1], gcert)
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4], r[5]) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, role, a, b, 'true' if i == 0 else 'false', en, zh, r[3] if len(r) > 3 else 'probable')
EO = ('rel.eastern_orthodoxy', 'Orthodox Christianity under the Catholicos of Abkhazia (western Georgia) at Gelati', '东正教，属格拉特之阿布哈兹大公牧首（西格鲁吉亚）')
KA = ('lang.georgian', 'Georgian, of the court, church and charters', '格鲁吉亚语，宫廷、教会与文书之语言')
ROYAL = ('Royal rule through the great nobles and the princes (mtavars), with the darbazi council', '王室经诸大贵族与诸执政公统治，有御前会议')
PRINCE = ('Hereditary rule of the prince (mtavari) over his nobility, a vassal of the king of Imereti in name', '执政公对其贵族之世袭统治，名义上为伊梅雷蒂王之附庸')
S(WG, ROYAL, [('place.kutaisi', 0, 0, 'Kutaisi', '库塔伊西')], [EO], [KA], [('eth.georgian', 'The Bagrationi house, line of David VI', '巴格拉季奥尼家族，大卫六世一系')])
S(WG2, ROYAL, [('place.kutaisi', 0, 0, 'Kutaisi (held by the loyalists in 1387; the kings held the Imeretian fortresses)', '库塔伊西（1387年为忠于王廷者所据；诸王据伊梅雷蒂诸堡）', 'seat', 'disputed')],
  [EO], [KA], [('eth.georgian', 'The Bagrationi house, line of David VI', '巴格拉季奥尼家族，大卫六世一系')])
S(IME, ROYAL, [('place.kutaisi', 0, 0, 'Kutaisi', '库塔伊西')], [EO], [KA],
  [('eth.georgian', 'The Imeretian Bagrationi; Gurieli, Dadiani and Abashidze kings in 1661–1720', '伊梅雷蒂支巴格拉季奥尼家族；1661—1720年间有古里埃利、达迪阿尼与阿巴希泽家之王')])
S(GUR, PRINCE, [('place.ozurgeti', 0, 0, 'Ozurgeti', '奥祖尔盖蒂')], [EO], [KA], [('eth.georgian', 'The Gurieli, a branch of the Vardanidze-Dadiani', '古里埃利家，瓦尔达尼泽-达迪阿尼家之支')])
S(MIN, PRINCE, [('place.zugdidi', 0, 0, 'Zugdidi', '祖格迪迪')], [EO],
  [('lang.georgian', 'Georgian, of the court, church and charters (Mingrelian the spoken language)', '格鲁吉亚语，宫廷、教会与文书之语言（口语为明格列尔语）')],
  [('eth.georgian', 'The Dadiani; the Chikovani-Dadiani from 1691', '达迪阿尼家；1691年起为奇科瓦尼-达迪阿尼家')])
S(ABP, ('Hereditary rule of the Chachba prince over the Abkhaz nobility and the free communities, a vassal of the Ottomans in name', '恰奇巴公对阿布哈兹贵族与诸自由社群之世袭统治，名义上为奥斯曼之附庸'),
  [('place.lykhny', 0, 0, 'Lykhny (Zupu)', '利赫内（祖普）')],
  [('rel.eastern_orthodoxy', 'Orthodox Christianity of the princely house until the conversion to Islam in the later 18th century', '东正教，公室奉之至十八世纪后期改宗伊斯兰', 'probable', 1580, 1780),
   ('rel.sunni_islam', 'Sunni Islam of the princely house from Kelesh Bey (c. 1780)', '逊尼派伊斯兰教，克列什贝伊（约1780年）起公室奉之', 'probable', 1780, 1810)],
  [('lang.georgian', 'Georgian, the language of government and charters (enwiki)', '格鲁吉亚语，政务与文书之语言（英文维基）'),
   ('lang.abkhaz', 'Abkhaz, the language of the princely house and the people', '阿布哈兹语，公室与民众之语言')],
  [('eth.abkhazian', 'The Sharvashidze (Chachba) house', '沙尔瓦希泽（恰奇巴）家族')], gcert='disputed')

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; Chardin put Mingrelia at 20,000 in the 1670s after 80,000 a generation earlier, Güldenstädt and Reineggs Guria at 5,000–6,000 families in the 1770s; '
        'the slave trade and the wars kept western Georgia thinly peopled).',
        '人口：估计（数量级；夏尔丹谓1670年代明格列利亚仅二万人，一代前八万；居尔登施泰特与赖内格斯谓1770年代古里亚五千至六千户；奴隶贸易与战事使西格鲁吉亚人口稀少）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
IMC = ('Imereti proper; the principalities are counted apart.', '伊梅雷蒂本部；诸公国另计。')
MEAS = {
    WG: [E(41, 1270, 0.5, 'western Georgia west of the Likhi with the Black Sea duchies ' + NOP[0] + ').', '利希山以西之西格鲁吉亚兼黑海诸公国' + NOP[1] + '。'),
         E(38, 1310, 0.45, 'western Georgia, the duchies drifting from royal control ' + NOP[0] + ').', '西格鲁吉亚，诸公国渐脱王权' + NOP[1] + '。')],
    WG2: [E(12.5, 1390, 0.16, 'the Imeretian fortresses, without Kutaisi at first and without the principalities ' + NOP[0] + ').', '伊梅雷蒂诸堡，初无库塔伊西，不含诸公国' + NOP[1] + '。'),
          E(11, 1398, 0.14, 'Imereti without the principalities ' + NOP[0] + ').', '伊梅雷蒂，不含诸公国' + NOP[1] + '。')],
    IME: [E(14, 1465, 0.2, 'Imereti proper with Racha and Lechkhumi ' + NOP[0] + ' before 1468).', '伊梅雷蒂本部兼拉恰与列奇胡米' + NOP[1] + '。'),
          G(11.4, 1520, 0.18, 'Kingdom of Imereti', '1468–1578', IMC[0], IMC[1]),
          G(11.5, 1620, 0.15, 'Kingdom of Imereti', '1612–1699', IMC[0], IMC[1]),
          G(11.47, 1700, 0.1, 'Kingdom of Imereti', '1700–1720', IMC[0], IMC[1]),
          G(11.28, 1735, 0.11, 'Kingdom of Imereti', '1721–1774', IMC[0], IMC[1]),
          G(11.28, 1770, 0.12, 'Kingdom of Imereti', '1721–1774', IMC[0], IMC[1]),
          G(11.18, 1795, 0.13, 'Kingdom of Imereti', '1775–1802', IMC[0], IMC[1])],
    GUR: [G(4.18, 1490, 0.05, 'Principality of Guria', '1468–1506', 'Without the Adjarian and Chaneti conquests; probably small.', '未计阿扎尔与恰涅季之征服；或偏小。', 'disputed'),
          G(4.3, 1560, 0.045, 'Principality of Guria', '1547–1563'),
          G(4.66, 1650, 0.04, 'Principality of Guria', '1612–1726'),
          G(3.82, 1760, 0.03, 'Principality of Guria', '1727–1771')],
    MIN: [G(13.25, 1500, 0.1, 'Principality of Mingrelia', '1468–1571', 'With the Abkhazian marches to the Kodori.', '含至科多里河之阿布哈兹边地。'),
          G(13.2, 1590, 0.09, 'Principality of Mingrelia', '1572–1578'),
          G(13.21, 1640, 0.08, 'Principality of Mingrelia', '1612–1699'),
          G(13.2, 1680, 0.03, 'Principality of Mingrelia', '1612–1699', 'Chardin\'s depopulated country.', '夏尔丹所见之凋敝。'),
          G(5.15, 1750, 0.04, 'Principality of Mingrelia', '1727–1774', 'After the Abkhazian advance to the Enguri.', '阿布哈兹推进至因古里河之后。')],
    ABP: [G(5.83, 1650, 0.05, 'Principality of Abkhazia', '1612–1699'),
          G(8.71, 1740, 0.06, 'Principality of Abkhazia', '1727–1774', 'With Abjua and Samurzakano under the princely house.', '含公室所领之阿布朱阿与萨穆尔扎卡诺。'),
          G(10.23, 1800, 0.07, 'Principality of Abkhazia', '1788–1810')]}
GRADED = LEGA + [GUR, MIN, ABP]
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

# ------------------------------------------------------------------ 6. events (§4a): links to the B22a events, then new events
for eid, pid, role, marks in [('E03376', WG, 'party', 'start'), ('E03379', WG, 'affected', 'end'),
                              ('E03381', IME, 'party', 'start'), ('E03381', GUR, 'party', 'start'), ('E03381', MIN, 'party', 'start'),
                              ('E03384', IME, 'party', ''), ('E03384', GUR, 'affected', ''), ('E03384', MIN, 'affected', ''),
                              ('E03387', IME, 'party', ''), ('E03387', GUR, 'party', ''),
                              ('E03388', IME, 'party', ''), ('E03388', GUR, 'party', 'phase'),
                              ('E03389', IME, 'affected', 'phase'), ('E03389', GUR, 'affected', ''), ('E03389', MIN, 'affected', '')]:
    d.link_event(eid, pid, role, marks, source=W)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
ev('Secession of western Georgia (1387)', '西格鲁吉亚之分离（1387年）', 'evt.independence', 1387, 1387, [(WG2, 'party', 'start'), (GEO, 'affected', '')],
   'Alexander, duke of Shorapani, used Timur\'s invasion of the east to declare the west\'s secession and was crowned at Gelati.', '绍拉帕尼公亚历山大乘帖木儿入侵东部，宣布西部分离，于格拉特加冕。', place_id='place.kutaisi')
ev('George VII annexes western Georgia (1392)', '乔治七世并西格鲁吉亚（1392年）', 'evt.annexation', 1392, 1392, [(WG2, 'affected', 'end'), (GEO, 'party', '')],
   'After George I fell fighting Vameq Dadiani, George VII of Georgia, allied with the western lords, annexed the rebel kingdom.', '格奥尔基一世战死于瓦梅克·达迪阿尼之役后，格鲁吉亚之乔治七世联西部诸领主并此叛立之王国。')
ev('Battle of Chaliani', '恰利阿尼之战', 'evt.battle', 1401, 1401, [(WG2, 'affected', 'end')],
   'Constantine II of western Georgia fell fighting Mamia II Dadiani of Mingrelia; George VII then reannexed the west.', '西格鲁吉亚之君士坦丁二世征明格列利亚之马米亚二世·达迪阿尼，战死；乔治七世旋复并西部。')
ev('Alexander II crowned at Kutaisi (1484)', '亚历山大二世于库塔伊西加冕（1484年）', 'evt.restoration', 1484, 1484, [(IME, 'party', 'start'), (GEO, 'affected', ''), (MIN, 'affected', '')],
   'On the death of Vameq II Dadiani, Alexander II retook Kutaisi from Constantine II\'s garrison and was crowned king of Imereti (1484; other accounts 1483).', '瓦梅克二世·达迪阿尼卒，亚历山大二世自君士坦丁二世之守军收复库塔伊西，加冕为伊梅雷蒂王（1484年；另说1483年）。', place_id='place.kutaisi', certainty='disputed')
ev('Battle of Bandza', '班扎之战', 'evt.battle', 1658, 1658, [(IME, 'party', ''), (MIN, 'party', ''), (GUR, 'party', '')],
   'Alexander III of Imereti and Vameq III Dadiani defeated Liparit III Dadiani and Kaikhosro I Gurieli, backed by the pasha of Childir and Rostom of Kartli (July 1658).', '伊梅雷蒂之亚历山大三世与瓦梅克三世·达迪阿尼败奇尔德尔帕夏与卡尔特利之罗斯托姆所支持之利帕里特三世·达迪阿尼与凯霍斯罗一世·古里埃利（1658年7月）。')
ev('Battle of Khresili', '赫雷西利之战', 'evt.battle', 1757, 1757, [(IME, 'party', ''), (MIN, 'party', ''), (OTT, 'party', '')],
   'Solomon I of Imereti, with Katsia II Dadiani, defeated an Ottoman army at Khresili.', '伊梅雷蒂之所罗门一世偕卡奇亚二世·达迪阿尼于赫雷西利败奥斯曼军。')
ev('Mingrelia under Russian protection (1803)', '明格列利亚受俄国保护（1803年）', 'evt.treaty', 1803, 1803, [(MIN, 'affected', 'end'), (RUS, 'party', '')],
   'Grigol Dadiani placed Mingrelia under Russian protection by the treaty of 1 December 1803, keeping internal autonomy.', '格里戈尔·达迪阿尼以1803年12月1日条约置明格列利亚于俄国保护之下，保留内政自治。', src='enwiki;' + EBM)
ev('Treaty of Elaznauri', '埃拉兹瑙里条约', 'evt.treaty', 1804, 1804, [(IME, 'affected', 'end'), (RUS, 'party', '')],
   'Under pressure from Tsitsianov, Solomon II accepted Russian suzerainty (25 April 1804); Russia deposed him and annexed Imereti in 1810.', '所罗门二世迫于齐齐阿诺夫接受俄国宗主权（1804年4月25日）；1810年俄国废之并伊梅雷蒂。', src='enwiki;' + KUI)
ev('Guria under Russian protection (1810)', '古里亚受俄国保护（1810年）', 'evt.treaty', 1810, 1810, [(GUR, 'affected', 'end'), (RUS, 'party', '')],
   'Mamia V Gurieli accepted Russian suzerainty by the treaty of 19 June 1810, Guria becoming an autonomous principality of the empire.', '马米亚五世·古里埃利以1810年6月19日条约接受俄国宗主权，古里亚成为帝国之自治公国。', src='enwiki;' + BSU)
ev('Russian capture of Sukhum-Kale (1810)', '俄军攻克苏呼姆堡（1810年）', 'evt.siege', 1810, 1810, [(ABP, 'affected', 'end'), (RUS, 'party', '')],
   'Russian marines stormed Sukhum-Kale (2 July 1810), replaced Aslan Bey with his brother Sefer Ali-Bey (George) and made Abkhazia an autonomous principality under the Tsar.', '俄军陆战队攻克苏呼姆堡（1810年7月2日），以阿斯兰贝伊之弟塞费尔·阿里贝伊（格奥尔基）代之，使阿布哈兹为沙皇治下之自治公国。', place_id='place.sukhumi')

# ------------------------------------------------------------------ 7. records (Svaneti: D6 a, defer)
d.add_exclusion(name_en='Principality of Svaneti (Dadeshkeliani)', name_zh='斯瓦涅季公国（达代什克利阿尼家）', start=1720, end=1858, start_precision='circa', end_precision='exact',
                region_id=WA, outcome='defer', related_polity_id=MIN,
                reason_en='Tested (S208 D6, C217): the Gelovani princes of Svaneti (from the 1460s) are known only by name, and Lower Svaneti fell to the Dadiani; the '
                          'Dadeshkeliani won Upper Svaneti west of the Enguri by the 1720s and ruled it until the Russian annexation (1858; nominal suzerainty 1833), '
                          'with Free Svaneti outside any government (enwiki "Principality of Svaneti"); no dated ruler before Constantine (1826–1857) (A.2): decided by '
                          'the Stage 3 close with a dated Dadeshkeliani list (e.g. Toumanoff 1990, Georgian studies of Svaneti)',
                reason_zh='经检验（S208 D6，C217）：斯瓦涅季之格洛瓦尼诸公（1460年代起）仅知其名，下斯瓦涅季归达迪阿尼家；达代什克利阿尼家至1720年代据因古里河以西之上斯瓦涅季，'
                          '统治至俄国吞并（1858年；1833年名义宗主），自由斯瓦涅季无统一政府（英文维基“斯瓦涅季公国”）；康斯坦丁（1826—1857年）之前无在位年代可考之统治者（A.2）：'
                          '以达代什克利阿尼家之纪年表（如图马诺夫1990年、格鲁吉亚之斯瓦涅季研究）于第三阶段收尾前定之',
                source=W)

# ------------------------------------------------------------------ 8. administrations (W10): none — Ottoman Sukhum-Kale, Batumi and Poti were fortresses of the empire on the coast, not
#     separate territories; the Russian protectorates are the polities' ends.

# ------------------------------------------------------------------ 9. relations and unions
REL = [(WG, GEO, 'split_from', 1259, '', 'David VI\'s rising against the Mongols and secession of the west.', '大卫六世抗蒙古起事，西部分离。', 'certain'),
       (WG, ILK, 'vassal_of', 1270, 1293, 'Tribute after the Mongol raids of the 1270s (enwiki).', '1270年代蒙古袭扰后纳贡（英文维基）。', 'disputed'),
       (WG2, GEO, 'split_from', 1387, '', 'Alexander I\'s secession during Timur\'s invasion.', '亚历山大一世乘帖木儿入侵分离。', 'certain'),
       (IME, GEO, 'split_from', 1463, '', 'Bagrat\'s victory at Chikhori.', '巴格拉特于奇霍里获胜。', 'certain'),
       (IME, WG2, 'restoration_of', '', '', 'The fourth western kingdom; Bagrat II was the maternal grandson of Duke Demetrius, nephew of the last king of 1387–1401 (enwiki "Kingdom of Western Georgia").', '第四个西部王国；巴格拉特二世为德米特里公之外孙，德米特里为1387—1401年末王之侄（英文维基“西格鲁吉亚王国”）。', 'probable'),
       (IME, OTT, 'vassal_of', 1555, 1774, 'Ottoman sphere after Amasya; the yearly tribute cancelled at Küçük Kaynarca (1774).', '阿马西亚后属奥斯曼势力范围；库楚克开纳吉（1774年）免其岁贡。', 'probable'),
       (GUR, GEO, 'split_from', 1463, '', 'Made a principality after Chikhori.', '奇霍里后立为公国。', 'probable'),
       (GUR, IME, 'vassal_of', 1484, 1545, 'Vassals of the kings of Imereti, sovereign in their internal affairs from 1491.', '伊梅雷蒂诸王之附庸，1491年起内政自主。', 'probable'),
       (GUR, OTT, 'vassal_of', 1614, 1810, 'Tribute to the Porte from 13 December 1614.', '1614年12月13日起向奥斯曼纳贡。', 'probable'),
       (MIN, GEO, 'split_from', 1463, '', 'Made a principality after Chikhori.', '奇霍里后立为公国。', 'probable'),
       (MIN, IME, 'vassal_of', 1484, 1546, 'Vassals of the kings of Imereti until Levan I\'s break.', '伊梅雷蒂诸王之附庸，至莱万一世决裂。', 'probable'),
       (MIN, OTT, 'vassal_of', 1568, 1803, 'Ottoman tributary (enwiki "Mingrelia").', '奥斯曼纳贡国（英文维基“明格列利亚”）。', 'disputed'),
       (ABP, MIN, 'vassal_of', 1580, 1615, 'Nominal vassalage to the Dadiani until the princes declared themselves independent (ruwiki).', '名义上臣属达迪阿尼家，至诸公自称独立（俄文维基）。', 'disputed'),
       (ABP, OTT, 'vassal_of', 1615, 1810, 'Under Ottoman suzerainty from the Turkish fortress of Sukhum-Kale; Kelesh Bey defied it after 1806.', '以奥斯曼之苏呼姆堡受其宗主；1806年后克列什贝伊抗之。', 'disputed')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)
for nm, nz, mem, nen, nzh in [
        ('Imereti and Guria under Demetrius Gurieli', '德米特里·古里埃利治下之伊梅雷蒂与古里亚', [(IME, 1663, 1664), (GUR, 1663, 1664)],
         'Demetrius, prince of Guria, also held the crown of Imereti until his deposition and blinding; each kept its own crown.', '古里亚公德米特里兼领伊梅雷蒂王冠，至被废刺瞎；二国各保其冠。'),
        ('Imereti and Guria under George III Gurieli', '乔治三世·古里埃利治下之伊梅雷蒂与古里亚', [(IME, 1681, 1683), (GUR, 1681, 1683)],
         'George III Gurieli, prince of Guria, reigned in Imereti as George IV after marrying Bagrat V\'s widow.', '古里亚公乔治三世·古里埃利娶巴格拉特五世之遗孀后，以乔治四世之名在伊梅雷蒂在位。'),
        ('Imereti and Guria under Mamia III Gurieli', '马米亚三世·古里埃利治下之伊梅雷蒂与古里亚', [(IME, 1701, 1702), (GUR, 1701, 1702), (IME, 1711, 1712), (GUR, 1711, 1712), (IME, 1713, 1714), (GUR, 1713, 1714)],
         'Mamia III Gurieli reigned three times in Imereti while ruling Guria (his son George regent there from 1712).', '马米亚三世·古里埃利领古里亚时三度在伊梅雷蒂在位（1712年起其子乔治在古里亚摄政）。')]:
    d.add_union(nm, nz, mem, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none
CW = [(IME, 'Kingdom of Imereti', 'same', 'Q1069959', 'Snapshots 1468–1578, 1612–1810 (11.1–11.5 thousand km², Imereti proper; the principalities are separate polygons) (date_check: the data has 1463–1466 and 1484–1804; no snapshots 1579–1611)',
       '快照1468—1578、1612—1810年（一万一千一百至一万一千五百平方公里，伊梅雷蒂本部；诸公国另有多边形）（date_check：本数据为1463—1466与1484—1804年；1579—1611年无快照）'),
      (GUR, 'Principality of Guria', 'same', 'Q2195101', 'Snapshots 1468–1578, 1612–1829 (3.7–4.8 thousand km²) (date_check: the data ends in 1810)', '快照1468—1578、1612—1829年（三千七百至四千八百平方公里）（date_check：本数据终于1810年）'),
      (MIN, 'Principality of Mingrelia', 'same', 'Q2907860', 'Snapshots 1468–1578, 1612–1810 (5.0–13.3 thousand km²) (date_check: the data ends in 1803)', '快照1468—1578、1612—1810年（五千至一万三千三百平方公里）（date_check：本数据终于1803年）'),
      (ABP, 'Principality of Abkhazia', 'same', 'Q1760473', 'Snapshots 1468–1578, 1612–1829 (5.8–10.3 thousand km²) (date_check: the data has c. 1580–1810)', '快照1468—1578、1612—1829年（五千八百至一万零三百平方公里）（date_check：本数据为约1580—1810年）')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Kingdom of Georgia, Kakheti and Samtskhe (S207).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in regional wars and raids.', '于地区战事与袭掠中自保。')
CU = g('C', 'Ordinary output: churches, monasteries and chronicles.', '一般成就：教堂、修道院与编年史。')
GC = g('C', 'Royal rule through the great noble houses.', '经诸大贵族家族之王室统治。')
PG = g('C', 'Hereditary princely rule over the nobility.', '执政公对贵族之世袭统治。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, wine, herding and the Black Sea trade.', '农业、葡萄酒、畜牧与黑海贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
WEAK = g('D', 'Civil war, coups and short reigns.', '内战、政变与短暂在位。')
SLV = g('D', 'Depopulated by the slave trade and raids.', '为奴隶贸易与袭掠所凋敝。')
SLS = g('D', 'Princes selling their own subjects as slaves.', '诸公贩卖本国臣民为奴。')
RT = {}
RT[WG] = [CC(AGR, g('C', 'Repelled Tegüder\'s men; invaded Trebizond (1282).', '击退帖古迭儿之众；侵特拉布宗（1282年）。'), CU, TC, GC, SC),
          CC(AGR, LOCW, CU, TC, WEAK, SC)]
RT[WG2] = [CC(AGR, LOCW, CU, TC, WEAK, SC), CC(AGR, LOCW, CU, TC, WEAK, SC)]
RT[IME] = [CC(AGR, g('C', 'Beat George VIII at Chikhori.', '于奇霍里败乔治八世。'), CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, VAS, CU, TC, GC, SC),
           CC(SLV, VAS, CU, TC, WEAK, SLS),
           CC(SLV, VAS, CU, TC, WEAK, SLS),
           CC(AGR, g('C', 'Khresili (1757) against the Ottomans.', '赫雷西利（1757年）抗奥斯曼。'), CU, TC,
              g('C', 'Solomon I\'s reforms; the slave trade banned (1759).', '所罗门一世之改革；禁奴隶贸易（1759年）。'), SC),
           CC(AGR, VAS, CU, TC, WEAK, SC)]
RT[GUR] = [CC(AGR, LOCW, CU, TC, PG, SC), CC(AGR, VAS, g('C', 'Shemokmedi and the Gurian bishoprics.', '舍莫克梅迪与古里亚诸主教区。'), TC, PG, SC),
           CC(SLV, VAS, CU, TC, WEAK, SLS), CC(SLV, VAS, CU, TC, WEAK, SC)]
RT[MIN] = [CC(AGR, LOCW, CU, TC, PG, SC), CC(AGR, LOCW, CU, TC, PG, SC),
           CC(g('C', 'Ransom, tribute and the slave trade.', '赎金、贡赋与奴隶贸易。'), g('C', 'Levan II dominates western Georgia.', '莱万二世称雄西格鲁吉亚。'), CU, TC, PG, SLS),
           CC(SLV, VAS, CU, TC, WEAK, SLS), CC(AGR, LOCW, CU, TC, PG, SC)]
RT[ABP] = [CC(AGR, LOCW, g('D', 'Little written output.', '书面成就甚少。'), TC, PG, SLS), CC(AGR, LOCW, g('D', 'Little written output.', '书面成就甚少。'), TC, PG, SLS),
           CC(AGR, g('C', 'Kelesh Bey\'s army and fleet.', '克列什贝伊之陆军与舰队。'), g('D', 'Little written output.', '书面成就甚少。'), TC, PG, SC)]
RSRC = {WG: SRC_WG, WG2: SRC_WG, IME: 'enwiki;' + RU, GUR: GSRC, MIN: MSRC, ABP: ASRC}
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
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
