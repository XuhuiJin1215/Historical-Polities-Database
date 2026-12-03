"""S207 — S3-G06-B22a: eastern Georgia 1008–1783. The Kingdom of Georgia re-phased with the Kingdom of Kartli folded into it as its continuation
(D1), the two Kakheti polities and Kartli-Kakheti re-phased; Samtskhe-Saatabago added (C184); the Jaqeli pashas of Akhaltsikhe recorded `defer`.
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S207-G06-B22a.md. Template: changes/S206_G06_B21.py.
B22 split by Xuhui's choice (2026-11-18): B22a east (this script), B22b west (the three Imereti polities, Guria, Mingrelia, Abkhazia).
West Asia Rules R1–R8 (standards v1.51). Vassals keeping their own succession and wars: S30 / v1.21 (the Rus model); an overlord's choice of a
prince of the house is investiture (S128, S176 R5); the line holding the capital continues the realm when provinces break away (S176 R4 a, the
Timurid divisions; §3.2 territorial loss); a restoration after more than 25 years is a new polity unless a dependency gap kept self-government.
Batch size: 15 legacy phases (B22a polities) and 75 legacy ruler rows; 25 phases and about 105 ruler rows after the script.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 Kingdom of Georgia and Kartli (P00445, P00742): 'a' one polity — Kartli is the realm's continuation under the line holding Tbilisi (the darbazi
     of 1490 accepted the loss of Imereti, Kakheti and Samtskhe); P00742 folded into P00445: 1008–1723, 1744–1762 | 'b' Kartli a polity of its own
     from 1490 (Georgia 1008–1490).
  D2 End of the first span (1723): 'a' 1723 — Vakhtang VI expelled from Tbilisi by the Persian-backed Constantine II of Kakheti, then the Ottoman
     occupation; Bakar (1723–1724) and Jesse (1724–1727) Ottoman nominees with a Turkish commander governing (V1) | 'b' 1727 (Jesse's death, when the
     Ottomans abolished the kingdom).
  D3 Kakheti's second span (P00735): 'a' 1518–1616 — Levan proclaimed in 1518; Isa Khan (1614–1615) a prince of the house chosen by the shah
     (investiture); ends with Abbas I's devastation and his governor (1616) | 'b' the legacy 1520–1614.
  D4 Restored Kakheti (P01411): 'a' a gap 1732–1738 (Ottoman occupation after Constantine II's death; Teimuraz detained by Nader; Ali Mirza's nominal
     government) | 'b' one span 1703–1762 (legacy).
  D5 Samtskhe's start (C184): 'a' one polity c. 1266–1334, 1465–1535, 1545–1578, with a dependency gap 1334–1465 (the Jaqeli governed Samtskhe as
     the crown's hereditary atabegs) | 'b' from 1465 only (the Ilkhanid-era principality not counted).
  D6 Samtskhe's end: 'a' 1578 — the battle of Çıldır, the Childir eyalet and its sanjaks; pashas from outside the house 1582–1614 (V1); nominal end
     1625 | 'b' 1625 (Manuchar III, the last Christian atabeg). Either way the Jaqeli pashas of 1625–1759 are recorded `defer` (R6).

Run from the repo root:  python changes/S207_G06_B22a.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S207')
GEO, KAR, KAK, KAK2, KK = ('P00445', 'P00742', 'P00735', 'P01411', 'P00890')
LEGA = [GEO, KAK, KAK2, KK]                 # P00742 is folded into P00445 (D1 a)
DATE = '2026-11-18'
W = 'enwiki'
RU = 'ruwiki'
WA = 'reg.west_asia'
MON, ILK, TIM, SAF, AFS, OTT, RUS, QQ, AQ, ABK = ('P00561', 'P00598', 'P00666', 'P00761', 'P00879', 'P00621', 'P00600', 'P00672', 'P00674', 'P00321')
TAG = ('S3-G06-B22a (S207): ', 'S3-G06-B22a（S207）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

IRA = 'https://www.iranicaonline.org/articles/'
IGEO, IKAK, IKAR, OSAM = ('iranica_georgia_ii', 'iranica_kakheti', 'iranica_kartli', 'nag_samtskhe_2020')
for args in [
        (IGEO, 'K. Hitchins, "Georgia ii. History of Iranian-Georgian relations", Encyclopaedia Iranica (2001, updated 2012; read in full)', IRA + 'georgia-ii-history/', DATE,
         'Read in full: Bagrat III 1008–14; David II [IV] 1089–1125; Tamara 1184–1213; the three kingdoms and Samtskhe at the end of the 15th century; Amasya 1555 '
         '(Kartli, Kakheti and eastern Samtskhe Persian, Imereti and western Samtskhe Ottoman); Luarsab I 1534–57; Simon 1557–69, 1578–99; Dawud Khan 1569–78; '
         'Giorgi X 1599–1605; Teimuraz I 1605–63; Luarsab II 1605–14; Simon II wali 1619–29; Rostam Khan wali of Kartli 1632–58, Kakheti under direct rule; Vakhtang V 1659–75; '
         'Archil in Kakheti 1664–75; Vakhtang VI wali 1711–14, 1719–23; Teimuraz II wali of Kakheti 1729–44; Kartli and Kakheti to Teimuraz and Erekle 1744; Georgievsk 1783.'),
        (IKAK, 'G. Sanikidze, "Kakheti", Encyclopaedia Iranica (2012; read in full)', 'https://iranicaonline.org/articles/kakheti', DATE,
         'Read in full: from 1465 Kakheti a kingdom; Alexander I (1476–1511) recognised the shah; Qizilbash expeditions 1613–17; 1648 nominal rule of the wali of Kartli, '
         'Persian officials governing; 1677–1703 the Bagrationi lost the throne; Nader drove the Ottomans out (1734–35) and reinstated Teimuraz II; tribute remitted 1742; 1744; 1762.'),
        (IKAR, 'G. Sanikidze, "Kartli", Encyclopaedia Iranica (2011; read in full)', 'https://www.iranicaonline.org/?p=10188', DATE,
         'Read in full: from 1484 to 1762 Kartli a distinct political entity mostly dominated by Persia; the compromise of the 1630s (the Bagratids on the throne as Muslims '
         'subordinate to the shah); Teimuraz crowned king of Kartli with Nader\'s permission (1745); practically independent from 1748; union with Kakheti 1762.'),
        (OSAM, 'National Archives of Georgia, "Samtskhe Saatabago in the chain of interests of Safavid Iran and the Moslem kings of Kartli" (2020; read through the abstract)',
         'https://openscience.ge/handle/1/8289', DATE,
         'Abstract read: after Amasya (1555) Samtskhe-Saatabago contested by the Ottomans and Persians; after 1578 the Ottomans held the leading positions there.'),
        (RU, 'Russian Wikipedia (ru.wikipedia.org), articles read through the API', 'https://ru.wikipedia.org/', DATE,
         'Read (S207): Цари Грузии (the kings of united Georgia, Kartli, Kakheti and Imereti with years), Самцхе-Саатабаго.')]:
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
d.add_term('places', id='place.akhaltsikhe', en='Akhaltsikhe', zh='阿哈尔齐赫', modern_en='Akhaltsikhe', modern_zh='阿哈尔齐赫', country='GEO',
           lat=f'{float("41.63888889"):g}', lon=f'{float("42.98611111"):g}', wikidata='Q212546', source=W,
           note_en='Seat of the Jaqeli princes and atabegs of Samtskhe (Sapara monastery nearby), later of the pashas of Childir', note_zh='萨姆茨赫贾克利家诸公与阿塔贝格之驻地（附近有萨帕拉修道院），后为奇尔德尔帕夏之驻地')
d.set_term('places', 'place.gremi', lat=f'{float("42.002047"):g}', lon=f'{float("45.660031"):g}', wikidata='Q1783374',
           note_en='Capital of the Kingdom of Kakheti until its ruin by Abbas I (1616); Telavi later', note_zh='卡赫季王国之都，至阿拔斯一世毁之（1616年）；其后为泰拉维',
           source=W, reason='coordinates and QID (enwiki API)')
d.add_term('titles', id='title.mtavari', en='Mtavari', zh='姆塔瓦里', gender='m', source=W,
           note_en='Georgian "ruling prince", the style of the princes of Samtskhe before the atabeg title (1334) and of the western princes; kept untranslated (A.4)',
           note_zh='格鲁吉亚语“执政公”，萨姆茨赫诸公在阿塔贝格称号（1334年）之前及西部诸公之称；保留原称（A.4）')

def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# ------------------------------------------------------------------ 1. Kingdom of Georgia and Kartli (D1 a: P00742 folded into P00445; D2 a: first span ends 1723)
for pid in (GEO, KAR):
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1 after the merge (D1 a)', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
d.delete_ruler('R014601', reason='duplicate of R007564 (Constantine II, one reign 1478–1505 once Kartli continues the kingdom, D1 a)', source=W)
SPN(KAR, 1, 'enwiki;' + IKAR, 'Kartli from the darbazi of 1490 (D1 a: folded into the Kingdom of Georgia).', '1490年御前会议起之卡尔特利（D1 a：并入格鲁吉亚王国）。', start=1490)
d.merge(GEO, KAR, reason_en='D1 a (S207): Kartli is the Kingdom of Georgia continued by the line holding Tbilisi after Imereti, Kakheti and Samtskhe broke away '
                            '(the darbazi of 1490 accepted the loss; enwiki "List of monarchs of Georgia": the kings "retained the largest portion ... which reverted to '
                            'its old name of Kartli"); territorial loss does not start a polity (§3.2; S176 R4 a, the Timurid divisions)',
        reason_zh='D1 a（S207）：伊梅雷蒂、卡赫季与萨姆茨赫分离后，据第比利斯之一系延续格鲁吉亚王国，即卡尔特利（1490年御前会议承认其失地；英文维基“格鲁吉亚君主列表”：诸王“保有分裂王国之最大部分……复称其旧名卡尔特利”）；'
                  '领土丧失不另起政权（§3.2；S176 R4 a，帖木儿诸分支）', source='enwiki;' + IKAR)
d.join_spans(GEO, source=W, reason='Kartli continues the kingdom without a break (D1 a)')
G1 = ('The Kingdom of Georgia (Sakartvelo) of the Bagrationi, from 1490 reduced to Kartli (the name it kept until 1762), with its capitals at Kutaisi and, from '
      'David IV\'s conquest (1122), Tbilisi. Starts in 1008, when Bagrat III, king of Abkhazia since 978, inherited Iberia from his father Gurgen and united the two crowns. '
      'The kings were vassals of the Mongols and the Ilkhans (1243–1335), of the Safavids (from 1555, with Ottoman suzerainty 1578–1612) and of their successors, keeping '
      'their own succession, administration and wars (the Rus model); the shahs\' choice of Bagrationi princes who had turned Muslim (David XI, Rostom, Vakhtang V, '
      'Jesse) is investiture. Imereti (1463), Kakheti (1466) and Samtskhe (1465) broke away in the civil war, and the darbazi of 1490 accepted the division; the line '
      'holding Tbilisi continues the realm (D1 a). The first span ends in 1723, when the Persian-backed Constantine II of Kakheti expelled Vakhtang VI from Tbilisi '
      'and the Ottomans occupied the country; their nominees Bakar (1723–1724) and Jesse (Mustafa Pasha, 1724–1727) reigned while a Turkish commander governed (V1; D2 a). '
      + T_A[0] + '1008 (Bagrat III\'s inscriptions and charters; the Byzantine and Armenian chroniclers).')
G1z = ('巴格拉季奥尼家之格鲁吉亚王国（萨卡尔特韦洛），1490年后缩为卡尔特利（至1762年用此名），都库塔伊西，大卫四世取第比利斯（1122年）后都第比利斯。'
       '1008年为始：自978年为阿布哈兹王之巴格拉特三世承其父古尔根之伊比利亚，合二王冠。诸王先后为蒙古与伊儿汗（1243—1335年）、萨法维（1555年起，1578—1612年奥斯曼宗主）及其后继者之附庸，'
       '自有继承、行政与战事（罗斯模式）；诸沙选立已改宗伊斯兰之巴格拉季奥尼王子（大卫十一世、罗斯托姆、瓦赫坦格五世、杰西）属册封。内战中伊梅雷蒂（1463年）、卡赫季（1466年）与萨姆茨赫（1465年）分离，'
       '1490年御前会议承认分裂；据第比利斯之一系延续王国（D1 a）。第一段于1723年终：波斯所支持之卡赫季君士坦丁二世逐瓦赫坦格六世出第比利斯，奥斯曼占其国；其所立之巴卡尔（1723—1724年）'
       '与杰西（穆斯塔法帕夏，1724—1727年）在位而由土耳其将领施政（V1；D2 a）。' + T_A[1] + '1008年（巴格拉特三世之铭文与文书；拜占庭与亚美尼亚编年史）。')
G2 = ('After a gap (1723–1744: Ottoman occupation and the Childir and Tiflis eyalets, the kingdom abolished on Jesse\'s death in 1727; then direct rule by Nader '
      'after he drove out the Ottomans in 1735), Nader Shah gave Kartli to Teimuraz II, a Bagrationi of the Kakhetian branch, and his wife Tamar, daughter of '
      'Vakhtang VI (1744; investiture). Both were crowned as Christian kings at Mtskheta (1 October 1745), and after Nader\'s murder (1747) they expelled the Persian '
      'garrisons and made the khanates of Yerevan, Ganja and Nakhchivan tributary. Ends in 1762, when Teimuraz II died at St Petersburg and his son Heraclius II, '
      'king of Kakheti, inherited Kartli and united the two kingdoms.')
G2z = ('经中断（1723—1744年：奥斯曼占领，置奇尔德尔与梯弗里斯省，1727年杰西卒后废王国；1735年纳迪尔逐奥斯曼后由其直辖）后，纳迪尔沙以卡尔特利授卡赫季支巴格拉季奥尼家之泰穆拉兹二世'
       '及其妻、瓦赫坦格六世之女塔玛尔（1744年；属册封）。二人于姆茨赫塔以基督徒国王加冕（1745年10月1日）；纳迪尔遇刺（1747年）后逐波斯驻军，令埃里温、甘贾与纳希切万诸汗国纳贡。'
       '1762年终：泰穆拉兹二世卒于圣彼得堡，其子卡赫季王埃雷克勒二世承卡尔特利，合二国。')
SPN(GEO, 1, 'enwiki;' + IGEO + ';' + IKAR, G1, G1z, start=1008, end=1723, start_precision='exact', end_precision='exact')
SPN(GEO, 2, 'enwiki;' + IGEO + ';' + IKAR, G2, G2z, tag=False, start=1744, end=1762, start_precision='exact', end_precision='exact')
d.set_polity(GEO, enwiki='Kingdom of Georgia', wikidata='Q154667', founder_en='Bagrat III', founder_zh='巴格拉特三世', source=W)
rp(GEO, [P(1008, 1089, 'Bagrat III to George II', '巴格拉特三世至乔治二世',
           'From the union of Abkhazia and Iberia (1008): Kakheti and Hereti taken (1010), Bagrat IV\'s wars with Byzantium and Liparit, the Seljuk invasions and the Great Turkish Troubles, until David IV\'s accession (1089).',
           '自阿布哈兹与伊比利亚合一（1008年）起：取卡赫季与赫雷季（1010年），巴格拉特四世与拜占庭及利帕里特之战，塞尔柱入侵与“突厥大扰乱”，至大卫四世即位（1089年）止。'),
         P(1089, 1184, 'David IV to George III', '大卫四世至乔治三世',
           'From David IV\'s accession (1089): the end of tribute to the Seljuks, Didgori (1121), Tbilisi (1122), Shirvan (1123), Demetrius I and George III\'s campaigns to Ani, until Tamar\'s accession (1184).',
           '自大卫四世即位（1089年）起：止向塞尔柱纳贡，迪德戈里（1121年），第比利斯（1122年），希尔万（1123年），迪米特里一世与乔治三世征阿尼，至塔玛尔即位（1184年）止。'),
         P(1184, 1236, 'Tamar to Rusudan', '塔玛尔至鲁苏丹',
           'From Tamar\'s accession (1184): Shamkor (1195), Basiani (1202), the Empire of Trebizond (1204), Rustaveli, George IV and Rusudan, the Khwarazmian invasion (1225), until the Mongol conquest (1236).',
           '自塔玛尔即位（1184年）起：沙姆霍尔（1195年），巴西亚尼（1202年），特拉布宗帝国（1204年），鲁斯塔韦利，乔治四世与鲁苏丹，花剌子模入侵（1225年），至蒙古征服（1236年）止。'),
         P(1236, 1259, 'Under the Mongols', '蒙古治下',
           'From the Mongol conquest of the east (1236): Rusudan at Kutaisi, submission (1243), the two Davids as co-kings under the Great Khan (1247), until David VI broke away in the west (1259).',
           '自蒙古征服东部（1236年）起：鲁苏丹驻库塔伊西，臣服（1243年），二大卫为大汗治下之共治王（1247年），至大卫六世据西部自立（1259年）止。'),
         P(1259, 1330, 'The eastern kingdom under the Ilkhans', '伊儿汗治下之东部王国',
           'From the division (1259): David VII, Samtskhe\'s secession (1266), Demetrius II\'s execution (1289), kings installed and deposed by the Ilkhans, until George V reunited the west (1330).',
           '自分裂（1259年）起：大卫七世，萨姆茨赫分离（1266年），迪米特里二世被杀（1289年），伊儿汗所立所废之诸王，至乔治五世重并西部（1330年）止。'),
         P(1330, 1386, 'George V to Bagrat V', '乔治五世至巴格拉特五世',
           'From the reunion with the west (1330): Samtskhe brought back (1334), freedom from the Ilkhans, the Black Death, David IX and Bagrat V, until Timur took Tbilisi (1386).',
           '自重并西部（1330年）起：收回萨姆茨赫（1334年），脱离伊儿汗，黑死病，大卫九世与巴格拉特五世，至帖木儿取第比利斯（1386年）止。'),
         P(1386, 1446, 'Timur and Alexander I', '帖木儿与亚历山大一世',
           'From Timur\'s first invasion (1386): his eight campaigns, George VII and Constantine I against the Qara Qoyunlu, Alexander I\'s rebuilding and his co-kings (1433), until George VIII\'s accession (1446).',
           '自帖木儿初侵（1386年）起：其八次征伐，乔治七世与君士坦丁一世抗黑羊王朝，亚历山大一世之重建与共治诸王（1433年），至乔治八世即位（1446年）止。'),
         P(1446, 1490, 'The civil war and the division', '内战与分裂',
           'From George VIII\'s accession (1446): Samtskhe\'s revolt, Chikhori (1463), Paravani (1465), Bagrat VI at Tbilisi (1466), Constantine II, until the darbazi accepted the division (1490).',
           '自乔治八世即位（1446年）起：萨姆茨赫之叛，奇霍里（1463年），帕拉瓦尼（1465年），巴格拉特六世据第比利斯（1466年），君士坦丁二世，至御前会议承认分裂（1490年）止。'),
         P(1490, 1555, 'The Kingdom of Kartli', '卡尔特利王国',
           'From the division (1490): David X, Kakheti held (1513–1518), the Safavid invasions of 1518 and 1522, Luarsab I against Tahmasp, until the Peace of Amasya (1555).',
           '自分裂（1490年）起：大卫十世，据卡赫季（1513—1518年），萨法维1518与1522年之入侵，卢阿尔萨布一世抗塔赫玛斯普，至阿马西亚和约（1555年）止。'),
         P(1555, 1633, 'Between the shahs and the sultans', '诸沙与苏丹之间',
           'From Amasya (1555): Garisi (1556), Daud Khan (1569), Simon I against the Ottomans (1578–1599), Abbas I\'s kings, Saakadze\'s revolt (1625) and Teimuraz I, until Rostom\'s accession (1633).',
           '自阿马西亚（1555年）起：加里西（1556年），达乌德汗（1569年），西蒙一世抗奥斯曼（1578—1599年），阿拔斯一世所立诸王，萨阿卡泽之叛（1625年）与泰穆拉兹一世，至罗斯托姆即位（1633年）止。'),
         P(1633, 1723, 'The Muslim walis of the Mukhrani line', '穆赫拉尼支之穆斯林瓦利',
           'From Rostom\'s accession (1633): Vakhtang V, George XI and Heraclius I, Vakhtang VI\'s regency, code and printing press, until the invasions of 1723.',
           '自罗斯托姆即位（1633年）起：瓦赫坦格五世，乔治十一世与伊拉克利一世，瓦赫坦格六世之摄政、法典与印刷所，至1723年之入侵止。'),
         P(1744, 1762, 'Teimuraz II', '泰穆拉兹二世',
           'From Nader\'s grant of Kartli (1744): the coronation at Mtskheta (1745), independence after Nader\'s murder (1747), the tributary khanates, until Teimuraz\'s death (1762).',
           '自纳迪尔授卡尔特利（1744年）起：姆茨赫塔加冕（1745年），纳迪尔遇刺后独立（1747年），诸纳贡汗国，至泰穆拉兹卒（1762年）止。')],
   src='enwiki;' + IGEO)

# ------------------------------------------------------------------ 1b. Kakheti (P00735; D3 a) and restored Kakheti (P01411; D4 a)
K1 = ('The Kingdom of Kakheti in eastern Georgia, with its capital at Gremi and, from Archil\'s reign, Telavi. Starts in 1466, when George VIII, deposed as king of '
      'Georgia after his capture at Paravani, made himself king in his former appanage of Kakheti (Iranica: 1465); Constantine II recognised his son in 1490. '
      'The first span ends in 1513, when George II was captured in Kartli and David X annexed Kakheti.')
K1z = ('格鲁吉亚东部之卡赫季王国，都格雷米，自阿尔奇尔时都泰拉维。1466年为始：乔治八世于帕拉瓦尼被擒后失格鲁吉亚王位，据其旧封地卡赫季称王（《伊朗百科全书》：1465年）；君士坦丁二世于1490年承认其子。'
       '第一段于1513年终：乔治二世于卡尔特利被擒，大卫十世并卡赫季。')
K2 = ('After a gap (1513–1518: annexed by David X of Kartli), the nobles who had hidden George II\'s son Levan in the mountains proclaimed him king during Shah Ismail\'s '
      'invasion of Kartli (1518; ruwiki: 1520, the peace with David X); he accepted Safavid suzerainty and prospered on the Shemakha–Astrakhan silk route. Abbas I\'s '
      'choice of Isa Khan, a Muslim grandson of Alexander II, in place of Teimuraz I (1614) is investiture; the revolt of September 1615 restored Teimuraz (D3 a). '
      'The second span ends in 1616, when Abbas I crushed the revolt, deported over a hundred thousand Kakhetians and put Kakheti under his governor Paykar Khan.')
K2z = ('经中断（1513—1518年：为卡尔特利之大卫十世所并）后，藏乔治二世之子莱万于山中之贵族乘伊斯玛仪沙入侵卡尔特利之机立其为王（1518年；俄文维基：1520年，与大卫十世和）；其奉萨法维宗主，'
       '借舍马哈—阿斯特拉罕丝路致富。阿拔斯一世以亚历山大二世之穆斯林孙伊萨汗代泰穆拉兹一世（1614年）属册封；1615年9月之起义复立泰穆拉兹（D3 a）。'
       '第二段于1616年终：阿拔斯一世平叛，徙卡赫季人逾十万，以其总督派卡尔汗治卡赫季。')
K3 = ('After a gap (1616–1625: direct Safavid rule under Paykar Khan), the rising led by Giorgi Saakadze won at Martqopi (25 March 1625) and restored Teimuraz I, '
      'who held Kartli as well (1630–1633) and fought on after Marabda. The third span ends in 1648, when Rostom of Kartli and the Persian army drove Teimuraz out and '
      'Kakheti came under Persian governors (Rostom\'s rule there was nominal).')
K3z = ('经中断（1616—1625年：派卡尔汗治下之萨法维直辖）后，吉奥尔吉·萨阿卡泽所领之起义于马尔特科皮获胜（1625年3月25日），复立泰穆拉兹一世，其兼据卡尔特利（1630—1633年），马拉布达战后仍坚持作战。'
       '第三段于1648年终：卡尔特利之罗斯托姆与波斯军逐泰穆拉兹，卡赫季归波斯总督（罗斯托姆之统治属名义）。')
K4 = ('After a gap (1648–1664: Persian governors and the settlement of Turkic nomads, the revolt of 1659), the shah installed Archil, son of Vakhtang V of Kartli, '
      'as king with Ketevan, granddaughter of Teimuraz I, as his queen (1664; the heiress\'s husband, a Bagrationi of the Mukhrani branch: Rus model, S30). Archil '
      'defected to the Ottomans in 1675 and Heraclius I, grandson of Teimuraz I, briefly succeeded. Ends in 1676, when the shah removed Heraclius and Kakheti came under '
      'direct Safavid rule (Iranica: 1677–1703, longer than §3.3 allows; the restoration of 1703 is P01411).')
K4z = ('经中断（1648—1664年：波斯总督与突厥游牧民之移殖，1659年起义）后，沙立卡尔特利瓦赫坦格五世之子阿尔奇尔为王，以泰穆拉兹一世之孙女克特万为后（1664年；继承女之夫，穆赫拉尼支巴格拉季奥尼家：罗斯模式，S30）。'
       '阿尔奇尔于1675年投奥斯曼，泰穆拉兹一世之孙伊拉克利一世短暂继位。1676年终：沙废伊拉克利，卡赫季归萨法维直辖（《伊朗百科全书》：1677—1703年，长于§3.3所许；1703年之复国为P01411）。')
SPN(KAK, 1, 'enwiki;' + IKAK, K1, K1z, start=1466, end=1513, start_precision='exact', end_precision='exact')
SPN(KAK, 2, 'enwiki;' + IKAK, K2, K2z, tag=False, start=1518, end=1616, start_precision='exact', end_precision='exact')
SPN(KAK, 3, 'enwiki;' + IKAK, K3, K3z, tag=False, start=1625, end=1648, start_precision='exact', end_precision='exact')
SPN(KAK, 4, 'enwiki;' + IKAK, K4, K4z, tag=False, start=1664, end=1676, start_precision='exact', end_precision='exact')
d.set_polity(KAK, enwiki='Kingdom of Kakheti', wikidata='Q1209822', founder_en='George VIII', founder_zh='乔治八世', source=W)
rp(KAK, [P(1466, 1513, 'George I and Alexander I', '乔治一世与亚历山大一世',
           'From George VIII\'s kingship in Kakheti (1466): Alexander I\'s embassies to Moscow and acceptance of the shah, George II\'s raids, until his capture (1513).',
           '自乔治八世于卡赫季称王（1466年）起：亚历山大一世遣使莫斯科并奉沙，乔治二世之袭扰，至其被擒（1513年）止。'),
         P(1518, 1574, 'Levan', '莱万',
           'From Levan\'s proclamation (1518): peace with Kartli (1520), Shaki taken (1521), Safavid suzerainty and the silk trade, until his death (1574).',
           '自莱万受立（1518年）起：与卡尔特利和（1520年），取舍基（1521年），萨法维宗主与丝绸贸易，至其卒（1574年）止。'),
         P(1574, 1616, 'Alexander II to Teimuraz I', '亚历山大二世至泰穆拉兹一世',
           'From Alexander II\'s accession (1574): the oath to Tsar Feodor (1589), the coups of David I and Constantine I, Teimuraz I under Ketevan\'s regency, Isa Khan, until Abbas I\'s devastation (1616).',
           '自亚历山大二世即位（1574年）起：向费奥多尔沙皇宣誓（1589年），大卫一世与君士坦丁一世之政变，克特万摄政下之泰穆拉兹一世，伊萨汗，至阿拔斯一世之蹂躏（1616年）止。'),
         P(1625, 1648, 'Teimuraz I restored', '泰穆拉兹一世复位',
           'From Martqopi (1625): Marabda, Teimuraz I in Kartli (1630–1633), his struggle with Rostom, until his expulsion (1648).',
           '自马尔特科皮（1625年）起：马拉布达，泰穆拉兹一世据卡尔特利（1630—1633年），与罗斯托姆之争，至其被逐（1648年）止。'),
         P(1664, 1676, 'Archil and Heraclius I', '阿尔奇尔与伊拉克利一世',
           'From Archil\'s installation (1664): Telavi rebuilt, the defeat of Heraclius\'s attempt, Archil\'s defection (1675), until Heraclius I\'s removal (1676).',
           '自阿尔奇尔受立（1664年）起：重建泰拉维，挫伊拉克利之图，阿尔奇尔出走（1675年），至伊拉克利一世被废（1676年）止。')],
   src='enwiki;' + IKAK)
R1 = ('The Kingdom of Kakheti restored under the Kakhetian Bagrationi after direct Safavid rule (1676–1703, longer than §3.3 allows). Starts in 1703, when the shah '
      'reappointed Heraclius I (Nazar Ali Khan), grandson of Teimuraz I and king 1675–1676; he stayed at Isfahan and his son David II (Imam Quli Khan) governed '
      'Kakheti, then reigned in his own right (1709). The first span ends in 1732, when the Ottomans, occupying eastern Georgia since 1723, killed Constantine II '
      '(Mahmad Quli Khan) and took control of Kakheti.')
R1z = ('萨法维直辖（1676—1703年，长于§3.3所许）之后由卡赫季支巴格拉季奥尼家复建之卡赫季王国。1703年为始：沙复任泰穆拉兹一世之孙、1675—1676年在位之伊拉克利一世（纳扎尔·阿里汗）；'
       '其留伊斯法罕，其子大卫二世（伊玛目·库利汗）治卡赫季，1709年自立为王。第一段于1732年终：1723年起占领格鲁吉亚东部之奥斯曼杀君士坦丁二世（马赫马德·库利汗），控制卡赫季。')
R2 = ('After a gap (1732–1738: Ottoman control while Teimuraz II fought from the Pshavi mountains; after Nader drove out the Ottomans (1735) he detained Teimuraz and '
      'Kakheti was under the nominal government of Teimuraz\'s Muslim nephew Ali Mirza; D4 a), Nader released Teimuraz II and made him governor of Kakheti (1738; '
      'Iranica dates him as wali 1729–1744). Nader remitted Kakheti\'s tribute (1742) and gave Kakheti to Heraclius II (1744), who expelled the Persian garrisons after '
      'Nader\'s murder (1747). Ends in 1762, when Heraclius inherited Kartli and united the two kingdoms.')
R2z = ('经中断（1732—1738年：奥斯曼控制，泰穆拉兹二世据普沙维山中作战；纳迪尔逐奥斯曼（1735年）后拘泰穆拉兹，卡赫季在其穆斯林侄阿里·米尔扎名义治下；D4 a）后，纳迪尔释泰穆拉兹二世，任为卡赫季总督（1738年；'
       '《伊朗百科全书》作1729—1744年为瓦利）。纳迪尔免卡赫季之贡（1742年），以卡赫季授埃雷克勒二世（1744年），纳迪尔遇刺（1747年）后其逐波斯驻军。1762年终：埃雷克勒承卡尔特利，合二国。')
SPN(KAK2, 1, 'enwiki;' + IKAK, R1, R1z, start=1703, end=1762, start_precision='exact', end_precision='exact')
d.add_gap(KAK2, last_year=1732, resume_year=1738, source='enwiki;' + IKAK, reason_en='D4 a: Ottoman occupation, then Nader\'s detention of Teimuraz II',
          note_en=R2, note_zh=R2z)
d.set_polity(KAK2, enwiki='Kingdom of Kakheti', founder_en='Heraclius I', founder_zh='伊拉克利一世', source=W)
rp(KAK2, [P(1703, 1722, 'Heraclius I and David II', '伊拉克利一世与大卫二世',
            'From Heraclius I\'s reappointment (1703): David II governing for him, Teimuraz\'s regency (1709–1715), the Dagestani raids, until David II\'s death (1722).',
            '自伊拉克利一世复任（1703年）起：大卫二世代其施政，泰穆拉兹摄政（1709—1715年），达吉斯坦人之袭扰，至大卫二世卒（1722年）止。'),
          P(1722, 1732, 'Constantine II', '君士坦丁二世',
            'From Constantine II\'s accession (1722): his seizure of Tbilisi for the shah (1723), the Ottoman occupation and his resistance, until his death (1732).',
            '自君士坦丁二世即位（1722年）起：为沙取第比利斯（1723年），奥斯曼占领与其抵抗，至其遇害（1732年）止。'),
          P(1738, 1747, 'Teimuraz II under Nader', '纳迪尔治下之泰穆拉兹二世',
            'From Teimuraz II\'s release (1738): the civil war with Givi Amilakhvari, the tribute remitted (1742), Heraclius II king (1744), until Nader\'s murder (1747).',
            '自泰穆拉兹二世获释（1738年）起：与吉维·阿米拉赫瓦里之内战，免贡（1742年），埃雷克勒二世为王（1744年），至纳迪尔遇刺（1747年）止。'),
          P(1747, 1762, 'Heraclius II', '埃雷克勒二世',
            'From Nader\'s murder (1747): the Persian garrisons expelled, the khanates of Yerevan and Ganja tributary (1749–1751), until the union with Kartli (1762).',
            '自纳迪尔遇刺（1747年）起：逐波斯驻军，埃里温与甘贾诸汗国纳贡（1749—1751年），至与卡尔特利合一（1762年）止。')],
   src='enwiki;' + IKAK)

# ------------------------------------------------------------------ 1c. Kartli-Kakheti (P00890): span kept 1762–1783; the retired "Nominally continued" wording replaced
KK1 = ('The Kingdom of Kartli-Kakheti of Heraclius II, with its capital at Tbilisi. Starts in 1762, when Heraclius II, king of Kakheti, inherited Kartli from his '
       'father Teimuraz II and united the two crowns in one kingdom (Iranica: "uniting eastern Georgia as one state for the first time in nearly three centuries"). '
       'He fought the Ottomans with Russian help (Aspindza, 1770), kept the khanates of Yerevan and Ganja tributary and checked the Dagestani raids. Ends in 1783, when '
       'the Treaty of Georgievsk made the kingdom a Russian protectorate with its foreign relations under Russia (I2). Nominal end: 1801 (Tsar Paul\'s manifesto '
       'incorporating Kartli and Kakheti into the Russian Empire, after Agha Mohammad Khan\'s sack of Tbilisi in 1795 and George XII\'s death in 1800).')
KK1z = ('埃雷克勒二世之卡尔特利-卡赫季王国，都第比利斯。1762年为始：卡赫季王埃雷克勒二世承其父泰穆拉兹二世之卡尔特利，合二王冠为一国（《伊朗百科全书》：“近三百年来首次统一东格鲁吉亚为一国”）。'
        '其借俄国之助抗奥斯曼（阿斯平扎，1770年），令埃里温与甘贾诸汗国纳贡，遏达吉斯坦人之袭扰。1783年终：格奥尔吉耶夫斯克条约使王国为俄国保护国，外交归俄国（I2）。'
        '名义终止：1801年（阿迦·穆罕默德汗1795年屠第比利斯、乔治十二世1800年卒后，保罗沙皇诏并卡尔特利与卡赫季入俄罗斯帝国）。')
SPN(KK, 1, 'enwiki;' + IGEO, KK1, KK1z, start=1762, end=1783, start_precision='exact', end_precision='exact')
d.set_polity(KK, enwiki='Kingdom of Kartli-Kakheti', wikidata='Q282475', source=W)
rp(KK, [P(1762, 1783, 'Heraclius II', '埃雷克勒二世',
          'From the union of the crowns (1762): the Ottoman war and Aspindza (1770), the tributary khanates, the Dagestani raids, until the Treaty of Georgievsk (1783).',
          '自二王冠合一（1762年）起：对奥斯曼之战与阿斯平扎（1770年），诸纳贡汗国，达吉斯坦人之袭扰，至格奥尔吉耶夫斯克条约（1783年）止。')],
   src='enwiki;' + IGEO)

# ------------------------------------------------------------------ 2. adds (S184 C184)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, 'evidence_tier': 'A', 'present_day_codes': 'GEO', **fields}, spans=spans, phases=phases, ratings={},
                            source=src, reason_en=why)
    return ADD[key]

# --- Samtskhe-Saatabago (S184 C184; D5 a, D6 a)
SSRC = 'enwiki;' + OSAM + ';' + IGEO
SA_EN = ('S184 C184 (S207 D5 a, D6 a). The principality of Samtskhe (Samtskhe-Saatabago) of the Jaqeli house in south-western Georgia, with Javakheti, Adjara and the '
         'marches of Tao and Klarjeti, its seat at Akhaltsikhe. Starts c. 1266, when Sargis I, after a dispute with the royal court over Hulegu\'s grant of Erzurum, '
         'seceded and submitted directly to the Ilkhan (enwiki "Samtskhe-Saatabago"; the house article and Sargis\'s own article date it 1268): the princes kept their own '
         'succession and fought the Turks on their own account (the Rus model). The first span ends in 1334, when George V brought Samtskhe back under the crown and made '
         'the Jaqeli hereditary atabegs. ' + T_A[0] + 'c. 1266 (the Georgian chronicles; the Sapara inscriptions).')
SA_ZH = ('S184 C184（S207 D5 a、D6 a）。格鲁吉亚西南部贾克利家之萨姆茨赫公国（萨姆茨赫-萨阿塔巴戈），兼领贾瓦赫季、阿扎尔与陶、克拉尔杰季边地，驻阿哈尔齐赫。约1266年为始：萨尔吉斯一世因旭烈兀所赐埃尔祖鲁姆事与王廷不和，'
         '脱离王国，直接臣属伊儿汗（英文维基“萨姆茨赫-萨阿塔巴戈”；家族条与萨尔吉斯本人条作1268年）：诸公自有继承，自行抗击突厥人（罗斯模式）。第一段于1334年终：乔治五世收萨姆茨赫归王国，以贾克利家为世袭阿塔贝格。'
         + T_A[1] + '约1266年（格鲁吉亚编年史；萨帕拉铭文）。')
SA2 = ('After a dependency gap (1334–1465: the Jaqeli governed Samtskhe as the crown\'s hereditary atabegs, with their own administration; Qvarqvare II, atabeg from 1451, '
       'claimed a church of his own and allied with Uzun Hasan), Qvarqvare II defeated and captured George VIII at Lake Paravani (1465), forced him to recognise '
       'Samtskhe\'s independence, coined in his own name and took the title of king (D5 a). The second span ends in 1535, when Bagrat III of Imereti, with Luarsab I '
       'of Kartli and Rostom Gurieli, captured Qvarqvare III at Murjakheti and annexed Samtskhe.')
SA2z = ('经依附中断（1334—1465年：贾克利家以王国之世袭阿塔贝格治萨姆茨赫，自有行政；1451年起为阿塔贝格之克瓦尔克瓦雷二世谋自立教会，联乌宗·哈桑）后，克瓦尔克瓦雷二世于帕拉瓦尼湖败擒乔治八世（1465年），'
        '迫其承认萨姆茨赫独立，以己名铸币，称王（D5 a）。第二段于1535年终：伊梅雷蒂之巴格拉特三世偕卡尔特利之卢阿尔萨布一世与罗斯托姆·古里埃利于穆尔贾赫季擒克瓦尔克瓦雷三世，并萨姆茨赫。')
SA3 = ('After a gap (1535–1545: Samtskhe annexed by Imereti and Kartli, Adjara given to Guria), the Ottomans restored Qvarqvare III\'s son Kaikhosro II after their '
       'victory at Sokhoista (1545; a prince of the house chosen by the overlord: investiture); Amasya (1555) left eastern Samtskhe in the Persian sphere and the west in the '
       'Ottoman. Ends in 1578, when the Ottomans destroyed the Safavid and Georgian army at Çıldır, took the castles of Samtskhe from the regent Manuchar and divided it into '
       'sanjaks of the Childir eyalet, whose pashas from 1582 to 1614 came from outside the house (V1; D6 a). Nominal end: 1625 (Manuchar III, the last Christian atabeg, '
       'confirmed by Abbas I in 1607 and by the Ottomans in 1625, was poisoned by his uncle Beka, Safar Pasha; the Jaqeli then held the eyalet as Muslim pashas, '
       'recorded `defer`).')
SA3z = ('经中断（1535—1545年：萨姆茨赫为伊梅雷蒂与卡尔特利所并，阿扎尔归古里亚）后，奥斯曼于索霍伊斯塔获胜（1545年），复立克瓦尔克瓦雷三世之子凯霍斯罗二世（宗主选立本家王子：属册封）；阿马西亚（1555年）'
        '以萨姆茨赫东部归波斯势力范围、西部归奥斯曼。1578年终：奥斯曼于奇尔德尔大破萨法维与格鲁吉亚军，自摄政马努查尔取萨姆茨赫诸堡，分为奇尔德尔省诸桑贾克，1582至1614年之帕夏出自本家之外（V1；D6 a）。'
        '名义终止：1625年（末代基督徒阿塔贝格马努查尔三世，1607年受阿拔斯一世、1625年受奥斯曼确认，为其叔贝卡（萨法尔帕夏）所毒杀；其后贾克利家以穆斯林帕夏领该省，记为defer）。')
SAM = add('sam', {'name_en': 'Samtskhe-Saatabago', 'name_zh': '萨姆茨赫-萨阿塔巴戈', 'enwiki': 'Samtskhe-Saatabago', 'wikidata': 'Q2029317', 'present_day_codes': 'GEO;TUR;ARM',
                  'founder_en': 'Sargis I Jaqeli', 'founder_zh': '萨尔吉斯一世·贾克利'},
          [SP(1266, 1334, SSRC, SA_EN, SA_ZH, cert='probable', sp='circa', ep='exact'),
           SP(1465, 1535, SSRC, SA2, SA2z, cert='disputed', tag=False),
           SP(1545, 1578, SSRC, SA3, SA3z, cert='probable', tag=False)],
          [P(1266, 1334, 'Sargis I to Sargis II', '萨尔吉斯一世至萨尔吉斯二世',
             'From the secession (c. 1266): Sargis I, Beka I against the Turks of Rum and his ties with Trebizond, Sargis II\'s victory over the Turkmens (c. 1303), until George V\'s restoration (1334).',
             '自脱离（约1266年）起：萨尔吉斯一世，贝卡一世抗罗姆突厥人并与特拉布宗结好，萨尔吉斯二世败突厥曼人（约1303年），至乔治五世收回（1334年）止。'),
           P(1465, 1535, 'Qvarqvare II to Qvarqvare III', '克瓦尔克瓦雷二世至克瓦尔克瓦雷三世',
             'From Paravani (1465): Qvarqvare II\'s wars with the Aq Qoyunlu and the Ottomans, Mzetchabuk, the strife of Manuchar I and Qvarqvare III, until Murjakheti (1535).',
             '自帕拉瓦尼（1465年）起：克瓦尔克瓦雷二世与白羊王朝及奥斯曼之战，姆泽查布克，马努查尔一世与克瓦尔克瓦雷三世之争，至穆尔贾赫季（1535年）止。'),
           P(1545, 1578, 'Kaikhosro II and Qvarqvare IV', '凯霍斯罗二世与克瓦尔克瓦雷四世',
             'From Sokhoista (1545): Kaikhosro II under the Ottomans, Amasya (1555), Qvarqvare IV under his mother and Manuchar\'s regency, until Çıldır (1578).',
             '自索霍伊斯塔（1545年）起：奥斯曼治下之凯霍斯罗二世，阿马西亚（1555年），其母与马努查尔摄政下之克瓦尔克瓦雷四世，至奇尔德尔（1578年）止。')],
          SSRC, TAG[0] + 'S184 C184 (D5 a, D6 a)')

# ------------------------------------------------------------------ 2b. names
NAMES = [(GEO, 'official', 'Kingdom of Kartli', '卡尔特利王国', 1490, 1723, 'The reduced kingdom after the division of 1490 (enwiki "Kingdom of Kartli"; D1 a)', '1490年分裂后之缩小王国（英文维基“卡尔特利王国”；D1 a）'),
         (GEO, 'official', 'Kingdom of Kartli', '卡尔特利王国', 1744, 1762, 'The name under Teimuraz II (D1 a)', '泰穆拉兹二世时之名（D1 a）'),
         (GEO, 'alternative', 'Sakartvelo', '萨卡尔特韦洛', '', '', 'The Georgian name of the united kingdom', '统一王国之格鲁吉亚语名'),
         (KK, 'alternative', 'Kingdom of Georgia', '格鲁吉亚王国', '', '', 'The name in Russian and Western usage at the time (Georgievsk treaty: "Kartli-Kakheti, or Georgia")', '当时俄国与西方之称（格奥尔吉耶夫斯克条约：“卡尔特利-卡赫季，即格鲁吉亚”）'),
         (SAM, 'alternative', 'Principality of Samtskhe', '萨姆茨赫公国', '', '', 'The principality\'s other name (enwiki)', '公国之另称（英文维基）'),
         (SAM, 'alternative', 'Meskheti', '梅斯赫季', '', '', 'The historical region (the princes are listed as "princes of Meskheti")', '历史地区名（诸公列为“梅斯赫季诸公”）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS (every row against enwiki "List of monarchs of Georgia" and ruwiki "Цари Грузии"; Iranica where it dates reigns)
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
    if m:                                    # "Rostom (Rustam Khan)": the Persian or other name goes to alt_name (V20: no brackets in names)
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
KNG, QN, REG, QRG, ATB, MTV = ('title.king', 'title.queen', 'title.regent', 'title.queen_regent', 'title.atabeg', 'title.mtavari')
LG = ('enwiki "List of monarchs of Georgia"; ruwiki "Цари Грузии"', '英文维基“格鲁吉亚君主列表”；俄文维基“格鲁吉亚诸王”')
LGI = ('enwiki "List of monarchs of Georgia"; ruwiki "Цари Грузии"; Iranica "Georgia ii"', '英文维基“格鲁吉亚君主列表”；俄文维基“格鲁吉亚诸王”；《伊朗百科全书》“格鲁吉亚之二”')
SRC_G = 'enwiki;' + RU
SRC_GI = 'enwiki;' + RU + ';' + IGEO

# --- Kingdom of Georgia, 1008–1490
RR(GEO, LG, [
    ('R007536', 'Bagrat III', '巴格拉特三世', 1008, 1014, MO, X, X, 'king of Abkhazia from 978; inherited Iberia from his father Gurgen (1008); d. 7 May 1014', '978年起为阿布哈兹王；1008年承其父古尔根之伊比利亚；卒于1014年5月7日'),
    ('R007537', 'George I', '乔治一世', 1014, 1027, MO, X, X, 'son of Bagrat III; d. 16 August 1027', '巴格拉特三世之子；卒于1027年8月16日'),
    (None, 'Mariam of Vaspurakan', '瓦斯普拉坎之玛丽亚姆', 1027, 1037, RG, X, C_, 'mother of Bagrat IV, regent during his minority; negotiated peace with Byzantium', '巴格拉特四世之母，其幼年摄政；与拜占庭议和', '', QRG),
    ('R007538', 'Bagrat IV', '巴格拉特四世', 1027, 1072, MO, X, X, 'son of George I; d. 24 November 1072', '乔治一世之子；卒于1072年11月24日'),
    ('R007539', 'George II', '乔治二世', 1072, 1089, MO, X, X, 'son of Bagrat IV; abdicated in favour of his son David (1089), nominal co-king until 1112', '巴格拉特四世之子；1089年让位于其子大卫，名义共治至1112年'),
    ('R007540', 'David IV the Builder', '建设者大卫四世', 1089, 1125, MO, X, X, 'son of George II; Didgori (1121), Tbilisi (1122); d. 24 January 1125 (Iranica numbers him David II)', '乔治二世之子；迪德戈里（1121年），第比利斯（1122年）；卒于1125年1月24日（《伊朗百科全书》作大卫二世）'),
    ('R007541', 'Demetrius I', '迪米特里一世', 1125, 1154, MO, X, X, 'son of David IV; first reign, forced to abdicate by his son David', '大卫四世之子；第一次在位，为其子大卫所迫退位'),
    ('R007542', 'David V', '大卫五世', 1154, 1155, MO, X, X, 'son of Demetrius I; died a few months after taking the throne', '迪米特里一世之子；即位数月而卒'),
    ('R007543', 'Demetrius I', '迪米特里一世', 1155, 1156, MO, X, X, 'second reign; d. 1156 at Mtskheta', '第二次在位；1156年卒于姆茨赫塔'),
    ('R007544', 'George III', '乔治三世', 1156, 1184, MO, X, X, 'son of Demetrius I (enwiki 1155); crowned his daughter Tamar co-ruler (1178); d. 27 March 1184', '迪米特里一世之子（英文维基作1155年）；1178年立其女塔玛尔为共治；卒于1184年3月27日'),
    ('R007545', 'Tamar', '塔玛尔', 1184, 1213, MO, X, X, 'daughter of George III, queen regnant (mepe); d. 18 January 1213', '乔治三世之女，女王（mepe）；卒于1213年1月18日', '', QN),
    ('R007546', 'George IV Lasha', '乔治四世·拉沙', 1213, 1223, MO, X, X, 'son of Tamar, co-ruler from 1207; d. 18 January 1223', '塔玛尔之子，1207年起共治；卒于1223年1月18日'),
    ('R007547', 'Rusudan', '鲁苏丹', 1223, 1245, MO, X, X, 'daughter of Tamar, queen regnant; withdrew to Kutaisi before the Mongols (1236); d. 1245', '塔玛尔之女，女王；蒙古来时退驻库塔伊西（1236年）；卒于1245年', '', QN),
    (None, 'David VI Narin', '大卫六世·纳林', 1245, 1259, MO, X, X, 'son of Rusudan, crowned at Kutaisi; co-king of all Georgia with David VII under the Mongols from 1247; king in the west from 1259 (P01412)', '鲁苏丹之子，于库塔伊西加冕；1247年起蒙古治下与大卫七世共为全格鲁吉亚之王；1259年起为西部之王（P01412）'),
    ('R007548', 'David VII Ulu', '大卫七世·乌卢', 1247, 1270, MO, X, X, 'illegitimate son of George IV; proclaimed co-king by the Mongols (enwiki 1248, ruwiki 1247); king of the east after 1259', '乔治四世之庶子；蒙古立为共治王（英文维基作1248年，俄文维基作1247年）；1259年后为东部之王'),
    ('R007549', 'Demetrius II the Devoted', '献身者迪米特里二世', 1270, 1289, MO, X, X, 'son of David VII; executed by the Ilkhan Arghun (12 March 1289)', '大卫七世之子；为伊儿汗阿鲁浑所杀（1289年3月12日）'),
    ('R007550', 'Vakhtang II', '瓦赫坦格二世', 1289, 1292, MO, X, X, 'son of David VI, installed in the east with the Mongols\' consent', '大卫六世之子，经蒙古同意于东部即位'),
    ('R007551', 'David VIII', '大卫八世', 1292, 1299, MO, X, X, 'son of Demetrius II; refused to serve the Ilkhans and was replaced by his brothers (ruwiki 1293–1298)', '迪米特里二世之子；拒为伊儿汗效力，为其弟所代（俄文维基作1293—1298年）'),
    ('R007552', 'George V the Brilliant', '辉煌者乔治五世', 1299, 1302, MO, X, X, 'first reign, installed by Ghazan against his brother David VIII', '第一次在位，合赞立之以对抗其兄大卫八世'),
    (None, 'David VIII', '大卫八世', 1299, 1308, RC, X, X, 'held out in the mountains of Mtiuleti against the kings the Ilkhans installed', '据姆蒂乌列季山中，抗伊儿汗所立诸王', 'disputed'),
    ('R007553', 'Vakhtang III', '瓦赫坦格三世', 1302, 1308, MO, X, X, 'son of Demetrius II, installed by the Ilkhan', '迪米特里二世之子，伊儿汗所立'),
    (None, 'David VIII', '大卫八世', 1308, 1311, MO, X, X, 'restored after Vakhtang III\'s death; d. 1311', '瓦赫坦格三世卒后复位；卒于1311年'),
    (None, 'George (V)', '乔治（五世）', 1311, 1313, RG, X, X, 'uncle of George VI, regent; later king as George V', '乔治六世之叔，摄政；后为乔治五世', '', REG),
    ('R007554', 'George VI the Minor', '幼主乔治六世', 1311, 1318, MO, X, X, 'son of David VIII; died a minor', '大卫八世之子；未成年而卒'),
    ('R007555', 'George V the Brilliant', '辉煌者乔治五世', 1318, 1346, MO, X, X, 'second reign; reunited the west (1330) and Samtskhe (1334), threw off Ilkhanid rule; d. 1346', '第二次在位；重并西部（1330年）与萨姆茨赫（1334年），摆脱伊儿汗统治；卒于1346年'),
    ('R007556', 'David IX', '大卫九世', 1346, 1360, MO, X, X, 'son of George V', '乔治五世之子'),
    ('R007557', 'Bagrat V the Great', '大巴格拉特五世', 1360, 1393, MO, X, X, 'son of David IX; captured by Timur at Tbilisi (1386) and forced to convert, freed by his son (1387); d. 1393 (legacy 1395)', '大卫九世之子；1386年于第比利斯为帖木儿所擒并被迫改宗，1387年为其子所救；卒于1393年（旧数据作1395年）'),
    ('R007558', 'George VII', '乔治七世', 1393, 1407, MO, X, X, 'son of Bagrat V, co-ruler before his accession; killed fighting the Turkmens (1407)', '巴格拉特五世之子，即位前共治；与突厥曼人交战被杀（1407年）'),
    ('R007559', 'Constantine I', '君士坦丁一世', 1407, 1412, MO, X, X, 'son of Bagrat V; executed after his defeat at Chalagan (1412)', '巴格拉特五世之子；查拉甘战败后被杀（1412年）'),
    ('R007560', 'Alexander I the Great', '大亚历山大一世', 1412, 1442, MO, X, X, 'son of Constantine I; made his sons co-kings (1433); abdicated (1442)', '君士坦丁一世之子；1433年立诸子为共治王；1442年退位'),
    ('R007561', 'Vakhtang IV', '瓦赫坦格四世', 1442, 1446, MO, X, X, 'son of Alexander I; d. December 1446', '亚历山大一世之子；卒于1446年12月'),
    (None, 'Demetrius III', '迪米特里三世', 1442, 1446, MO, X, X, 'son of Alexander I, co-king from 1433; abdicated after Vakhtang\'s death (1446); d. 1453', '亚历山大一世之子，1433年起共治；瓦赫坦格卒后退位（1446年）；卒于1453年'),
    ('R007562', 'George VIII', '乔治八世', 1446, 1466, MO, X, X, 'son of Alexander I; lost Imereti (1463), captured at Paravani (1465), deposed when Bagrat took Tbilisi (1466); king of Kakheti 1466–1476 (P00735)', '亚历山大一世之子；失伊梅雷蒂（1463年），于帕拉瓦尼被擒（1465年），巴格拉特取第比利斯时被废（1466年）；1466—1476年为卡赫季王（P00735）'),
    ('R007563', 'Bagrat VI', '巴格拉特六世', 1466, 1478, MO, X, X, 'grandson of Constantine I; king of Imereti from 1463, crowned king of all Georgia on taking Tbilisi (1466); d. 1478', '君士坦丁一世之孙；1463年起为伊梅雷蒂王，取第比利斯后加冕为全格鲁吉亚王（1466年）；卒于1478年'),
    (None, 'Constantine II', '君士坦丁二世', 1469, 1478, RC, X, X, 'son of Demetrius III; proclaimed himself king and held part of Kartli against Bagrat VI', '迪米特里三世之子；自立为王，据卡尔特利一部以抗巴格拉特六世', 'disputed'),
    ('R007564', 'Constantine II', '君士坦丁二世', 1478, 1505, MO, X, X, 'king of Georgia, then of Kartli after the darbazi of 1490 accepted the division; held Imereti 1478–1484; d. 1505 (one reign, D1 a)', '格鲁吉亚王，1490年御前会议承认分裂后为卡尔特利王；1478—1484年据伊梅雷蒂；卒于1505年（一次在位，D1 a）')],
   SRC_G)

# --- Kartli, 1505–1762 (the former P00742 rows, now P00445; D1 a)
RR(GEO, LGI, [
    ('R014602', 'David X', '大卫十世', 1505, 1525, MO, X, X, 'son of Constantine II; annexed Kakheti (1513); abdicated (1525), d. 1526', '君士坦丁二世之子；并卡赫季（1513年）；1525年退位，卒于1526年'),
    ('R014603', 'George IX', '乔治九世', 1525, 1527, MO, X, X, 'son of Constantine II; abdicated to his nephew (ruwiki 1526–1534)', '君士坦丁二世之子；让位于其侄（俄文维基作1526—1534年）', 'disputed'),
    ('R014604', 'Luarsab I', '卢阿尔萨布一世', 1527, 1556, MO, X, X, 'son of David X; resisted Tahmasp; killed at Garisi (1556; Iranica 1534–57)', '大卫十世之子；抗塔赫玛斯普；于加里西战死（1556年；《伊朗百科全书》作1534—1557年）', 'disputed'),
    ('R014605', 'Simon I', '西蒙一世', 1556, 1569, MO, X, X, 'son of Luarsab I; first reign, captured at Partskhisi (1569) and held in Persia', '卢阿尔萨布一世之子；第一次在位，于帕尔茨希西被擒（1569年），囚于波斯'),
    ('R014606', 'David XI (Daud Khan)', '大卫十一世（达乌德汗）', 1569, 1578, MO, X, X, 'son of Luarsab I, a convert to Islam appointed by Tahmasp (Iranica 1569–78)', '卢阿尔萨布一世之子，改宗伊斯兰，塔赫玛斯普所立（《伊朗百科全书》作1569—1578年）'),
    ('R014607', 'Simon I', '西蒙一世', 1578, 1600, MO, X, X, 'second reign, sent back by the shah against the Ottomans; captured by them (Iranica 1599); d. 1611 at Constantinople', '第二次在位，沙遣之归国以抗奥斯曼；为其所擒（《伊朗百科全书》作1599年）；1611年卒于君士坦丁堡'),
    ('R014608', 'George X', '乔治十世', 1600, 1606, MO, X, X, 'son of Simon I; d. 7 September 1606 (Iranica 1599–1605)', '西蒙一世之子；卒于1606年9月7日（《伊朗百科全书》作1599—1605年）'),
    ('R014609', 'Luarsab II', '卢阿尔萨布二世', 1606, 1615, MO, X, X, 'son of George X; driven out by Abbas I, refused to convert, strangled at Shiraz (1622) (Iranica 1605–14)', '乔治十世之子；为阿拔斯一世所逐，拒改宗，1622年于设拉子被缢（《伊朗百科全书》作1605—1614年）'),
    (None, 'Shadiman Baratashvili', '沙迪曼·巴拉塔什维利', 1606, 1610, RG, X, X, 'regent for the young Luarsab II', '幼主卢阿尔萨布二世之摄政', '', REG),
    ('R014610', 'Bagrat VII (Bagrat Khan)', '巴格拉特七世（巴格拉特汗）', 1616, 1619, MO, X, X, 'son of David XI, a Muslim installed by Abbas I; his power confined to Lower Kartli (ruwiki 1615)', '大卫十一世之子，阿拔斯一世所立之穆斯林；其权限于下卡尔特利（俄文维基作1615年）'),
    ('R014611', 'Simon II (Semayun Khan)', '西蒙二世（塞马云汗）', 1619, 1631, MO, X, X, 'son of Bagrat VII, Persian wali in Tbilisi (Iranica 1619–29); Giorgi Saakadze regent 1619–1625', '巴格拉特七世之子，驻第比利斯之波斯瓦利（《伊朗百科全书》作1619—1629年）；1619—1625年吉奥尔吉·萨阿卡泽摄政', 'disputed'),
    (None, 'Teimuraz I', '泰穆拉兹一世', 1625, 1631, RC, X, X, 'king of Kakheti, proclaimed king of Kartli by Saakadze\'s rising (1625) against the Persian wali', '卡赫季王，萨阿卡泽之起义立为卡尔特利王（1625年），以抗波斯瓦利'),
    ('R014612', 'Teimuraz I', '泰穆拉兹一世', 1631, 1633, MO, X, X, 'king of Kakheti, held Kartli after Simon II\'s death until Rostom\'s invasion (legacy 1629)', '卡赫季王，西蒙二世卒后据卡尔特利，至罗斯托姆入侵（旧数据作1629年）', 'disputed'),
    ('R014613', 'Rostom (Rustam Khan)', '罗斯托姆（鲁斯塔姆汗）', 1633, 1658, MO, X, X, 'illegitimate son of David XI, raised at Isfahan, appointed wali (Iranica 1632); d. 17 November 1658', '大卫十一世之庶子，长于伊斯法罕，受任为瓦利（《伊朗百科全书》作1632年）；卒于1658年11月17日'),
    ('R014614', 'Vakhtang V (Shah-Navaz Khan)', '瓦赫坦格五世（沙-纳瓦兹汗）', 1658, 1676, MO, X, X, 'of the Mukhrani branch, adopted by Rostom (Iranica 1659–75)', '穆赫拉尼支，罗斯托姆之养子（《伊朗百科全书》作1659—1675年）'),
    ('R014615', 'George XI (Gurgin Khan)', '乔治十一世（古尔金汗）', 1676, 1688, MO, X, X, 'son of Vakhtang V; first reign, deposed for plotting against the shah', '瓦赫坦格五世之子；第一次在位，以谋叛沙被废'),
    ('R014616', 'Heraclius I (Nazar Ali Khan)', '伊拉克利一世（纳扎尔·阿里汗）', 1688, 1703, MO, X, X, 'grandson of Teimuraz I, installed in Kartli by the shah (ruwiki: George XI back 1692–1695)', '泰穆拉兹一世之孙，沙立之于卡尔特利（俄文维基：乔治十一世1692—1695年复位）', 'disputed'),
    ('R014617', 'George XI (Gurgin Khan)', '乔治十一世（古尔金汗）', 1703, 1709, MO, X, X, 'second reign, absent as the shah\'s commander in Kandahar; killed there (21 April 1709)', '第二次在位，以沙之统帅身在坎大哈；1709年4月21日死于该地'),
    ('R023747', 'Vakhtang VI', '瓦赫坦格六世', 1703, 1712, RG, X, X, 'regent (janishin) for his uncle George XI and his brother Kaikhosro; his code (1707–1709) and press (1709)', '为其叔乔治十一世与其兄凯霍斯罗摄政（贾尼申）；其法典（1707—1709年）与印刷所（1709年）', '', REG),
    ('R014618', 'Kaikhosro', '凯霍斯罗', 1709, 1711, MO, X, X, 'brother of Vakhtang VI, absent as the shah\'s commander; killed at Kandahar (27 September 1711)', '瓦赫坦格六世之兄，以沙之统帅身在外；1711年9月27日死于坎大哈'),
    ('R023748', 'Simon', '西蒙', 1712, 1714, RG, X, X, 'regent while Vakhtang VI was held in Persia', '瓦赫坦格六世被扣于波斯时之摄政', '', REG),
    ('R014619', 'Jesse (Ali Quli Khan)', '杰西（阿里·库利汗）', 1714, 1716, MO, X, X, 'brother of Vakhtang VI, appointed when Vakhtang refused to convert; replaced (June 1716)', '瓦赫坦格六世之弟，瓦赫坦格拒改宗时受任；1716年6月被替'),
    (None, 'Bakar', '巴卡尔', 1716, 1719, RG, X, X, 'son of Vakhtang VI, governed Kartli in his father\'s absence (as king Shah Navaz Khan III 1717–1719)', '瓦赫坦格六世之子，其父不在时治卡尔特利（1717—1719年以沙·纳瓦兹汗三世为王）', '', REG),
    ('R014620', 'Vakhtang VI (Husayn Quli Khan)', '瓦赫坦格六世（侯赛因·库利汗）', 1716, 1723, MO, X, X, 'appointed after converting (1716), in Kartli from 1719; expelled from Tbilisi (May 1723), left for Russia (July 1724); d. 1737 (Iranica wali 1711–14, 1719–23)', '改宗后受任（1716年），1719年起在卡尔特利；1723年5月被逐出第比利斯，1724年7月赴俄；卒于1737年（《伊朗百科全书》作1711—1714、1719—1723年为瓦利）'),
    ('R014622', 'Tamar II', '塔玛尔二世', 1744, 1746, MO, X, X, 'daughter of Vakhtang VI, queen regnant with her husband Teimuraz II; d. 12 April 1746', '瓦赫坦格六世之女，与其夫泰穆拉兹二世同为国君；卒于1746年4月12日', '', QN),
    ('R014623', 'Teimuraz II', '泰穆拉兹二世', 1744, 1762, MO, X, X, 'king of Kakheti 1732–1744, given Kartli by Nader (1744), crowned 1745; d. 8 January 1762 at St Petersburg', '1732—1744年为卡赫季王，纳迪尔授以卡尔特利（1744年），1745年加冕；1762年1月8日卒于圣彼得堡')],
   SRC_GI)

# --- Kakheti (P00735)
LK = ('enwiki "List of monarchs of Georgia", "Kingdom of Kakheti"; ruwiki "Цари Грузии"; Iranica "Kakheti"', '英文维基“格鲁吉亚君主列表”“卡赫季王国”；俄文维基“格鲁吉亚诸王”；《伊朗百科全书》“卡赫季”')
SRC_K = 'enwiki;' + RU + ';' + IKAK
RR(KAK, LK, [
    ('R014529', 'George I (George VIII of Georgia)', '乔治一世（格鲁吉亚之乔治八世）', 1466, 1476, MO, X, X, 'the deposed king of Georgia, king in Kakheti; d. 1476', '被废之格鲁吉亚王，于卡赫季称王；卒于1476年'),
    ('R014530', 'Alexander I', '亚历山大一世', 1476, 1511, MO, X, X, 'son of George I; recognised by Constantine II (1490); d. 27 April 1511', '乔治一世之子；君士坦丁二世承认之（1490年）；卒于1511年4月27日'),
    ('R014531', 'George II', '乔治二世', 1511, 1513, MO, X, X, 'son of Alexander I; captured in Kartli and killed in prison (1513)', '亚历山大一世之子；于卡尔特利被擒，死于狱中（1513年）'),
    ('R014532', 'Levan', '莱万', 1518, 1574, MO, X, X, 'son of George II, proclaimed in 1518 (ruwiki 1520); d. 1574', '乔治二世之子，1518年受立（俄文维基作1520年）；卒于1574年'),
    ('R014533', 'Alexander II', '亚历山大二世', 1574, 1601, MO, X, X, 'son of Levan; first reign, deposed by his son David (October 1601)', '莱万之子；第一次在位，1601年10月为其子大卫所废'),
    ('R014534', 'David I', '大卫一世', 1601, 1602, MO, X, X, 'son of Alexander II; d. 21 October 1602', '亚历山大二世之子；卒于1602年10月21日'),
    ('R014535', 'Alexander II', '亚历山大二世', 1602, 1605, MO, X, X, 'second reign; murdered by his son Constantine (12 March 1605)', '第二次在位；为其子君士坦丁所杀（1605年3月12日）'),
    ('R014536', 'Constantine I (Kustandil Khan)', '君士坦丁一世（库斯坦迪勒汗）', 1605, 1605, MO, X, X, 'son of Alexander II, a convert sent by Abbas I; killed by the rebels (22 October 1605)', '亚历山大二世之子，阿拔斯一世所遣之改宗者；为叛众所杀（1605年10月22日）'),
    ('R014537', 'Teimuraz I', '泰穆拉兹一世', 1606, 1614, MO, X, X, 'grandson of Alexander II, crowned after the revolt and confirmed by Abbas I (Iranica 1605, confirmed 1606); driven out (1614)', '亚历山大二世之孙，起义后加冕，阿拔斯一世确认（《伊朗百科全书》：1605年，1606年确认）；1614年被逐'),
    (None, 'Ketevan', '克特万', 1605, 1614, RG, C_, X, 'mother of Teimuraz I, regent during his minority; martyred at Shiraz (1624)', '泰穆拉兹一世之母，其幼年摄政；1624年于设拉子殉难', '', QRG),
    (None, 'Isa Khan (Jesse)', '伊萨汗（杰西）', 1614, 1615, MO, X, X, 'grandson of Alexander II, a Muslim installed by Abbas I; overthrown by the revolt of 15 September 1615 (ruwiki 1614–1615)', '亚历山大二世之孙，阿拔斯一世所立之穆斯林；为1615年9月15日之起义所推翻（俄文维基作1614—1615年）', 'disputed'),
    (None, 'Teimuraz I', '泰穆拉兹一世', 1615, 1616, MO, X, X, 'restored by the revolt, defeated by Abbas I (1616) and fled to Imereti', '起义复立，为阿拔斯一世所败（1616年），奔伊梅雷蒂'),
    ('R014539', 'Teimuraz I', '泰穆拉兹一世', 1625, 1633, MO, X, X, 'restored by Saakadze\'s rising (Martqopi, 1625); also held Kartli 1631–1633', '萨阿卡泽之起义复立之（马尔特科皮，1625年）；1631—1633年兼据卡尔特利'),
    ('R014540', 'Teimuraz I', '泰穆拉兹一世', 1634, 1648, MO, X, X, 'back after Rostom\'s invasion; expelled (1648), d. 1663 as the shah\'s prisoner at Astarabad', '罗斯托姆入侵后复归；1648年被逐，1663年作为沙之囚卒于阿斯特拉巴德'),
    ('R014541', 'Archil (Shah-Nazar Khan)', '阿尔奇尔（沙-纳扎尔汗）', 1664, 1675, MO, X, X, 'son of Vakhtang V of Kartli, installed by the shah after a nominal conversion; defected to the Ottomans (1675); d. 1713 in Moscow', '卡尔特利瓦赫坦格五世之子，名义改宗后沙立之；1675年投奥斯曼；1713年卒于莫斯科'),
    (None, 'Ketevan', '克特万', 1664, 1675, MO, X, X, 'granddaughter of Teimuraz I, queen with her husband Archil (enwiki lists her as co-monarch)', '泰穆拉兹一世之孙女，与其夫阿尔奇尔同为国君（英文维基列为共治君主）', '', QN),
    ('R014542', 'Heraclius I (Nazar Ali Khan)', '伊拉克利一世（纳扎尔·阿里汗）', 1675, 1676, MO, X, X, 'grandson of Teimuraz I; removed and taken to Persia (1676)', '泰穆拉兹一世之孙；被废，携往波斯（1676年）')],
   SRC_K)

# --- Restored Kakheti (P01411)
RR(KAK2, LK, [
    ('R014543', 'Heraclius I (Nazar Ali Khan)', '伊拉克利一世（纳扎尔·阿里汗）', 1703, 1709, MO, X, X, 'reappointed by the shah, staying at Isfahan; d. 1709', '沙复任之，留伊斯法罕；卒于1709年'),
    (None, 'David II (Imam Quli Khan)', '大卫二世（伊玛目·库利汗）', 1703, 1709, EF, X, X, 'son of Heraclius I, governed Kakheti for his absent father (enwiki dates his reign from 1703)', '伊拉克利一世之子，代其父治卡赫季（英文维基自1703年计其在位）'),
    ('R014544', 'David II (Imam Quli Khan)', '大卫二世（伊玛目·库利汗）', 1709, 1722, MO, X, X, 'king in his own right; d. 2 November 1722', '自立为王；卒于1722年11月2日'),
    (None, 'Teimuraz', '泰穆拉兹', 1709, 1715, RG, X, X, 'brother of David II, regent with their mother Anna while David was in Persia (later Teimuraz II)', '大卫二世之弟，大卫在波斯时与其母安娜摄政（后为泰穆拉兹二世）', '', REG),
    ('R014545', 'Constantine II (Mahmad Quli Khan)', '君士坦丁二世（马赫马德·库利汗）', 1722, 1732, MO, X, X, 'son of Heraclius I; took Tbilisi for the shah (1723); killed by the Ottomans (28 December 1732)', '伊拉克利一世之子；为沙取第比利斯（1723年）；为奥斯曼所杀（1732年12月28日）'),
    ('R014546', 'Teimuraz II', '泰穆拉兹二世', 1738, 1744, MO, X, X, 'brother of Constantine II; fought the Ottomans from 1732, detained by Nader (1735–1738), governor of Kakheti from 1738 (Iranica wali 1729–44); king of Kartli from 1744', '君士坦丁二世之弟；1732年起抗奥斯曼，1735—1738年为纳迪尔所拘，1738年起为卡赫季总督（《伊朗百科全书》作1729—1744年为瓦利）；1744年起为卡尔特利王', 'disputed'),
    ('R014547', 'Heraclius II', '埃雷克勒二世', 1744, 1762, MO, X, X, 'son of Teimuraz II, given Kakheti by Nader (1744), crowned 1745; king of Kartli-Kakheti from 1762 (P00890)', '泰穆拉兹二世之子，纳迪尔授以卡赫季（1744年），1745年加冕；1762年起为卡尔特利-卡赫季王（P00890）')],
   SRC_K)

# --- Kartli-Kakheti (P00890)
RR(KK, LGI, [
    ('R016446', 'Heraclius II', '埃雷克勒二世', 1762, 1783, MO, X, X, 'king of Kakheti from 1744; Georgievsk (1783), then king under the Russian protectorate until his death (11 January 1798)', '1744年起为卡赫季王；格奥尔吉耶夫斯克条约（1783年），其后在俄国保护下为王至其卒（1798年1月11日）')],
   SRC_GI)

# --- Samtskhe-Saatabago (add)
LS = ('enwiki "Samtskhe-Saatabago" and the rulers\' articles', '英文维基“萨姆茨赫-萨阿塔巴戈”及诸统治者条')
RR(SAM, LS, [
    (None, 'Sargis I Jaqeli', '萨尔吉斯一世·贾克利', 1266, 1285, MO, C_, X, 'spasalar of Samtskhe, seceded to the Ilkhan (1266; his article 1268); retired to Sapara as the monk Saba; d. 1285', '萨姆茨赫之斯帕萨拉尔，脱离王国直属伊儿汗（1266年；本人条作1268年）；退隐萨帕拉为僧萨巴；卒于1285年', '', MTV),
    (None, 'Beka I Jaqeli', '贝卡一世·贾克利', 1285, 1306, MO, X, X, 'son of Sargis I; Ilkhanid vassal, made mandaturtukhutsesi by the king of Georgia; d. 1306 (his article 1308)', '萨尔吉斯一世之子；伊儿汗附庸，格鲁吉亚王授以曼达图尔图胡采西；卒于1306年（本人条作1308年）', 'disputed', MTV),
    (None, 'Sargis II Jaqeli', '萨尔吉斯二世·贾克利', 1306, 1334, MO, X, X, 'son of Beka I; beat the Turkmens (c. 1303); made atabeg and amirspasalar by George V (1334); d. 1334', '贝卡一世之子；败突厥曼人（约1303年）；乔治五世授以阿塔贝格与阿米尔斯帕萨拉尔（1334年）；卒于1334年', '', MTV),
    (None, 'Qvarqvare II Jaqeli', '克瓦尔克瓦雷二世·贾克利', 1465, 1498, MO, X, X, 'atabeg from 1451; independent after Paravani (1465), coined in his own name and styled himself king; d. 1498', '1451年起为阿塔贝格；帕拉瓦尼后独立（1465年），以己名铸币，自称为王；卒于1498年', '', ATB),
    (None, 'Kaikhosro I Jaqeli', '凯霍斯罗一世·贾克利', 1498, 1500, MO, X, X, 'son of Qvarqvare II', '克瓦尔克瓦雷二世之子', '', ATB),
    (None, 'Mzetchabuk Jaqeli', '姆泽查布克·贾克利', 1500, 1515, MO, X, X, 'brother of Kaikhosro I; took Adjara with Selim I\'s help; abdicated as the monk Jacob (1515)', '凯霍斯罗一世之弟；借塞利姆一世之助取阿扎尔；1515年退位为僧雅各', '', ATB),
    (None, 'Manuchar I Jaqeli', '马努查尔一世·贾克利', 1515, 1518, MO, X, X, 'brother of Mzetchabuk, seized power against his nephew; overthrown with Safavid help (1518)', '姆泽查布克之弟，夺其侄之位；1518年为萨法维之助所推翻', '', ATB),
    (None, 'Qvarqvare III Jaqeli', '克瓦尔克瓦雷三世·贾克利', 1518, 1535, MO, X, X, 'son of Kaikhosro I; captured at Murjakheti (1535), died in prison', '凯霍斯罗一世之子；于穆尔贾赫季被擒（1535年），死于狱中', '', ATB),
    (None, 'Kaikhosro II Jaqeli', '凯霍斯罗二世·贾克利', 1545, 1573, MO, X, X, 'son of Qvarqvare III, restored by the Ottomans after Sokhoista (1545); d. 1573', '克瓦尔克瓦雷三世之子，索霍伊斯塔后为奥斯曼复立（1545年）；卒于1573年', '', ATB),
    (None, 'Qvarqvare IV Jaqeli', '克瓦尔克瓦雷四世·贾克利', 1573, 1578, MO, X, X, 'son of Kaikhosro II, under his mother Dedisimedi; driven out by his brother Manuchar (1581)', '凯霍斯罗二世之子，在其母德迪西梅迪控制下；1581年为其弟马努查尔所逐', '', ATB),
    (None, 'Manuchar II Jaqeli', '马努查尔二世·贾克利', 1576, 1578, RG, X, X, 'brother of Qvarqvare IV, regent; surrendered the castles after Çıldır (1578), later Mustafa Pasha of Childir (1579/1581–1587)', '克瓦尔克瓦雷四世之弟，摄政；奇尔德尔战后献诸堡（1578年），后为奇尔德尔之穆斯塔法帕夏（1579/1581—1587年）', '', REG)],
   SSRC)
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
EO = ('rel.eastern_orthodoxy', 'Orthodox Christianity of the Georgian church', '格鲁吉亚教会之东正教')
KA = ('lang.georgian', 'Georgian, of the court, church and charters', '格鲁吉亚语，宫廷、教会与文书之语言')
PRS = ('lang.persian', 'Persian, in the bilingual firmans and coins under Safavid suzerainty', '波斯语，萨法维宗主下双语敕令与钱币之语言')
BAG = ('eth.georgian', 'The Bagrationi house', '巴格拉季奥尼家族')
ROYAL = ('Royal rule through the great nobles (eristavis and tavadis), with the darbazi council', '王室经诸大贵族（埃里斯塔维与塔瓦迪）统治，有御前会议')
S(GEO, ROYAL, [('place.kutaisi', 1008, 1122, 'Kutaisi', '库塔伊西'), ('place.tbilisi', 1122, 0, 'Tbilisi (from David IV\'s conquest, 1122)', '第比利斯（大卫四世征服后，1122年）')],
  [EO], [KA, ('lang.persian', 'Persian, in the bilingual firmans and coins under Safavid suzerainty', '波斯语，萨法维宗主下双语敕令与钱币之语言', 'probable', 1555, 1723)],
  [('eth.georgian', 'The Bagrationi house (the Mukhrani branch from 1658, the Kakhetian from 1744); several kings of 1569–1723 were converts to Islam', '巴格拉季奥尼家族（1658年起穆赫拉尼支，1744年起卡赫季支）；1569—1723年诸王数人改宗伊斯兰')])
S(KAK, ROYAL, [('place.gremi', 0, 1616, 'Gremi', '格雷米'), ('place.telavi', 1664, 0, 'Telavi (from Archil\'s reign)', '泰拉维（阿尔奇尔时起）')],
  [EO], [KA, ('lang.persian', 'Persian, in the bilingual firmans and coins under Safavid suzerainty', '波斯语，萨法维宗主下双语敕令与钱币之语言', 'probable', 1555, 1676)],
  [('eth.georgian', 'The Kakhetian Bagrationi; Archil of the Mukhrani branch (1664–1675)', '卡赫季支巴格拉季奥尼家族；阿尔奇尔属穆赫拉尼支（1664—1675年）')])
S(KAK2, ROYAL, [('place.telavi', 0, 0, 'Telavi', '泰拉维')], [EO], [KA, ('lang.persian', 'Persian, of the walis\' dealings with the shah', '波斯语，瓦利与沙往来之语言', 'probable', 1703, 1747)],
  [('eth.georgian', 'The Kakhetian Bagrationi, Muslim walis until 1744', '卡赫季支巴格拉季奥尼家族，1744年前为穆斯林瓦利')])
S(KK, ROYAL, [('place.tbilisi', 0, 0, 'Tbilisi', '第比利斯')], [EO], [KA], [('eth.georgian', 'The Kakhetian Bagrationi', '卡赫季支巴格拉季奥尼家族')])
S(SAM, ('Hereditary rule of the Jaqeli princes (atabegs from 1334) over the Meskhetian nobility', '贾克利家诸公（1334年起为阿塔贝格）对梅斯赫季贵族之世袭统治'),
  [('place.akhaltsikhe', 0, 0, 'Akhaltsikhe (with Sapara and Akhaltsikhe\'s Rabati)', '阿哈尔齐赫（兼萨帕拉与阿哈尔齐赫之拉巴蒂）')],
  [('rel.eastern_orthodoxy', 'Orthodox Christianity; Qvarqvare II and Mzetchabuk sought a Meskhetian church apart from the Georgian catholicos', '东正教；克瓦尔克瓦雷二世与姆泽查布克谋自格鲁吉亚大公牧首分立梅斯赫季教会')],
  [KA], [('eth.georgian', 'The Jaqeli house, an offshoot of the Chorchaneli', '贾克利家族，乔尔查内利家之分支')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; about 10–15 people per km² in medieval Georgia, fewer after the invasions of the 13th–17th centuries).', '人口：估计（数量级；中世纪格鲁吉亚约每平方公里十至十五人，十三至十七世纪诸入侵后较少）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable'):
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{yrs.replace("–", "—")}年多边形，{a:g}千平方公里。' + azh)
NOP = ('(no Cliopatria polygon)', '（Cliopatria无多边形）')
MEAS = {
    GEO: [G(89.6, 1030, 1.1, 'Kingdom of Georgia', '1010–1045'),
          G(144.6, 1160, 1.9, 'Kingdom of Georgia', '1147–1168', 'With Tbilisi and the Armenian marches.', '含第比利斯与亚美尼亚边地。'),
          G(191.2, 1220, 2.3, 'Kingdom of Georgia', '1216–1226', 'With the Armenian and Shirvan dependencies at the height of the Golden Age.', '黄金时代鼎盛时含亚美尼亚与希尔万诸属地。'),
          G(61.1, 1240, 1.4, 'Kingdom of Georgia', '1236–1240', 'Probably too small (the lands under the Mongol commanders left out).', '或偏小（蒙古诸将所据之地未计）。', 'disputed'),
          E(60, 1290, 0.78, 'Kartli and Kakheti under the Ilkhans, without the west and Samtskhe ' + NOP[0] + ' for 1241–1332).', '伊儿汗治下之卡尔特利与卡赫季，无西部与萨姆茨赫' + NOP[1] + '。'),
          G(175.2, 1350, 1.5, 'Kingdom of Georgia', '1344–1374', 'With Samtskhe and the western principalities; probably generous.', '含萨姆茨赫与西部诸公国；或偏大。', 'disputed'),
          G(127.8, 1430, 1.05, 'Kingdom of Georgia', '1422–1462'),
          E(46, 1475, 0.62, 'Kartli, with Imereti under Bagrat VI (1466–1478); Cliopatria\'s "Kingdom of Kartli" 1463–1467 (130 thousand km²) is the undivided realm.', '卡尔特利，巴格拉特六世时（1466—1478年）兼伊梅雷蒂；Cliopatria之“Kingdom of Kartli”1463—1467年（十三万平方公里）为未分之全境。'),
          G(27.6, 1520, 0.4, 'Kingdom of Georgia', '1516–1539', 'Cliopatria keeps the name for Kartli.', 'Cliopatria仍以此名称卡尔特利。'),
          G(27.8, 1560, 0.37, 'Kingdom of Georgia', '1552–1578'),
          G(14.9, 1650, 0.27, 'Kingdom of Kartli', '1612–1701', 'Probably too small (Lower Kartli and the duchies of Aragvi and Ksani outside the polygon).', '或偏小（下卡尔特利与阿拉格维、克萨尼二公国在多边形外）。', 'disputed'),
          G(31.5, 1750, 0.29, 'Kingdom of Georgia', '1744–1762')],
    KAK: [G(23.4, 1490, 0.3, 'Kingdom of Kakheti', '1468–1578'), G(23.4, 1540, 0.36, 'Kingdom of Kakheti', '1468–1578'), G(23.4, 1590, 0.34, 'Kingdom of Kakheti', '1468–1578'),
          E(16, 1635, 0.12, 'Kakheti after the deportations of 1616, without the lowlands settled by Turkic nomads ' + NOP[0] + ' for 1579–1705).', '1616年迁徙后之卡赫季，无突厥游牧民所居之低地' + NOP[1] + '。'),
          E(18, 1670, 0.135, 'Kakheti under Archil.', '阿尔奇尔治下之卡赫季。')],
    KAK2: [G(23.4, 1715, 0.14, 'Kingdom of Kakheti', '1706–1737'), G(23.4, 1727, 0.125, 'Kingdom of Kakheti', '1706–1737'),
           E(21, 1742, 0.15, 'Kakheti under Teimuraz II, the Dagestani-held marches left out.', '泰穆拉兹二世治下之卡赫季，达吉斯坦人所据边地未计。'),
           G(23.4, 1755, 0.175, 'Kingdom of Kakheti', '1744–1761')],
    KK: [G(55.3, 1770, 0.45, 'Kingdom of Georgia', '1763–1774', 'Cliopatria names Kartli-Kakheti "Kingdom of Georgia".', 'Cliopatria称卡尔特利-卡赫季为“Kingdom of Georgia”。')],
    SAM: [E(22, 1290, 0.24, 'Samtskhe and Javakheti with the marches of Tao and Klarjeti ' + NOP[0] + ').', '萨姆茨赫与贾瓦赫季兼陶与克拉尔杰季边地' + NOP[1] + '。'),
          G(42.7, 1480, 0.31, 'Samtskhe-Saatabago', '1468–1501', 'With Adjara, Tao and Klarjeti; probably generous.', '含阿扎尔、陶与克拉尔杰季；或偏大。', 'disputed'),
          E(24, 1560, 0.21, 'Samtskhe and Javakheti; Adjara and the southern districts lost to the Ottomans.', '萨姆茨赫与贾瓦赫季；阿扎尔与南部诸区已失于奥斯曼。')]}
GRADED = LEGA + [SAM]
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
ev('Battle of Basiani', '巴西亚尼之战', 'evt.battle', 1202, 1202, [(GEO, 'party', '')],
   'Tamar\'s army under David Soslan routed the coalition of the Seljuk sultan of Rum Süleymanshah II at Basiani (1202 or 1203).', '塔玛尔之军由大卫·索斯兰统率，于巴西亚尼大破罗姆塞尔柱苏丹苏莱曼沙二世之联军（1202或1203年）。')
ev('Mongol conquest of eastern Georgia', '蒙古征服格鲁吉亚东部', 'evt.invasion', 1236, 1243, [(GEO, 'affected', 'phase'), (MON, 'party', '')],
   'Chormaqan\'s army overran eastern Georgia (1236); Rusudan withdrew to Kutaisi and submitted to the Mongols (1243), who later made the two Davids co-kings.', '绰儿马罕之军席卷格鲁吉亚东部（1236年）；鲁苏丹退驻库塔伊西，1243年臣服蒙古，后者旋立二大卫为共治王。', place_id='place.tbilisi')
ev('Division of Georgia (1259)', '格鲁吉亚之分裂（1259年）', 'evt.partition', 1259, 1259, [(GEO, 'affected', 'phase')],
   'After the failed revolt against the Mongols, David VI Narin held the west from Kutaisi as an independent kingdom, while David VII ruled the east under the Ilkhans.', '抗蒙古之叛失败后，大卫六世·纳林据库塔伊西以西部独立为王，大卫七世在伊儿汗下治东部。', place_id='place.kutaisi')
ev('Secession of Samtskhe (1266)', '萨姆茨赫之分离（1266年）', 'evt.independence', 1266, 1266, [(SAM, 'party', 'start'), (GEO, 'affected', '')],
   'After a dispute with David VII over Hulegu\'s grant of Erzurum, Sargis Jaqeli submitted directly to the Ilkhan (1266; other accounts 1268).', '萨尔吉斯·贾克利因旭烈兀所赐埃尔祖鲁姆事与大卫七世不和，直接臣属伊儿汗（1266年；另说1268年）。', place_id='place.akhaltsikhe', certainty='disputed')
ev('George V brings Samtskhe back under the crown', '乔治五世收萨姆茨赫归王国', 'evt.annexation', 1334, 1334, [(SAM, 'affected', 'end'), (GEO, 'party', '')],
   'George V reasserted royal authority over Samtskhe and gave the Jaqeli the hereditary title of atabeg.', '乔治五世重申对萨姆茨赫之王权，授贾克利家世袭阿塔贝格称号。')
ev('George V reunites western Georgia', '乔治五世重并西格鲁吉亚', 'evt.unification', 1330, 1330, [(GEO, 'party', 'phase')],
   'On the death of Michael of Imereti, George V took Kutaisi, deposed the boy Bagrat and reunited the western kingdom with the east (1329–1330).', '伊梅雷蒂之米哈伊尔卒，乔治五世取库塔伊西，废幼主巴格拉特，重并西部王国于东部（1329—1330年）。', place_id='place.kutaisi')
ev('Timur\'s capture of Tbilisi (1386)', '帖木儿取第比利斯（1386年）', 'evt.siege', 1386, 1386, [(GEO, 'affected', 'phase'), (TIM, 'party', '')],
   'Timur stormed Tbilisi (21 November 1386) and captured Bagrat V, the first of his eight campaigns in Georgia (1386–1403).', '帖木儿攻陷第比利斯（1386年11月21日），擒巴格拉特五世，为其八征格鲁吉亚（1386—1403年）之始。', place_id='place.tbilisi')
ev('Battle of Chikhori', '奇霍里之战', 'evt.battle', 1463, 1463, [(GEO, 'affected', '')],
   'Bagrat, duke of Imereti, with Samtskhe and the western lords, defeated George VIII near Chikhori and was crowned king of Imereti at Gelati.', '伊梅雷蒂公巴格拉特偕萨姆茨赫与西部诸领主于奇霍里附近败乔治八世，于格拉特加冕为伊梅雷蒂王。', place_id='place.kutaisi')
ev('Battle of Paravani', '帕拉瓦尼之战', 'evt.battle', 1465, 1465, [(SAM, 'party', 'start'), (GEO, 'affected', '')],
   'Qvarqvare II\'s guards defeated the royal army at Lake Paravani and took George VIII prisoner; the king had to recognise Samtskhe\'s independence.', '克瓦尔克瓦雷二世之卫队于帕拉瓦尼湖败王军，俘乔治八世；国王被迫承认萨姆茨赫独立。')
ev('Kakheti breaks away under George VIII', '乔治八世据卡赫季自立', 'evt.independence', 1466, 1466, [(KAK, 'party', 'start'), (GEO, 'affected', '')],
   'Released by Qvarqvare after Bagrat took Tbilisi, the deposed George VIII made himself king in Kakheti (1466; Iranica 1465; the collapse article 1467).', '巴格拉特取第比利斯后，被废之乔治八世为克瓦尔克瓦雷所释，于卡赫季称王（1466年；《伊朗百科全书》作1465年；“分裂”条作1467年）。', certainty='disputed', place_id='place.gremi')
ev('Darbazi of 1490', '1490年御前会议', 'evt.partition', 1490, 1491, [(GEO, 'party', 'phase'), (KAK, 'party', ''), (SAM, 'party', '')],
   'Constantine II\'s royal council accepted the division of the kingdom into Kartli, Kakheti, Imereti and Samtskhe; peace treaties followed in 1491.', '君士坦丁二世之御前会议承认王国分为卡尔特利、卡赫季、伊梅雷蒂与萨姆茨赫；1491年订和约。', place_id='place.tbilisi')
ev('Kartli annexes Kakheti (1513)', '卡尔特利并卡赫季（1513年）', 'evt.annexation', 1513, 1513, [(KAK, 'affected', 'end'), (GEO, 'party', '')],
   'George II of Kakheti was ambushed during a raid on Kartli and died in prison; David X annexed Kakheti.', '卡赫季之乔治二世袭卡尔特利时中伏，死于狱中；大卫十世并卡赫季。')
ev('Restoration of Kakheti under Levan', '莱万复卡赫季', 'evt.restoration', 1518, 1520, [(KAK, 'party', 'start'), (GEO, 'affected', '')],
   'The Kakhetian nobles proclaimed Levan king during Shah Ismail\'s invasion of Kartli (1518); after two years\' war David X made peace (1520).', '卡赫季贵族乘伊斯玛仪沙入侵卡尔特利之机立莱万为王（1518年）；二年战后大卫十世与之和（1520年）。', place_id='place.gremi')
ev('Battle of Murjakheti', '穆尔贾赫季之战', 'evt.battle', 1535, 1535, [(SAM, 'affected', 'end'), (GEO, 'party', '')],
   'Bagrat III of Imereti, with Rostom Gurieli and the Kartlian king, captured Qvarqvare III near Akhalkalaki and annexed Samtskhe.', '伊梅雷蒂之巴格拉特三世偕罗斯托姆·古里埃利与卡尔特利王于阿哈尔卡拉基附近擒克瓦尔克瓦雷三世，并萨姆茨赫。')
ev('Battle of Sokhoista', '索霍伊斯塔之战', 'evt.battle', 1545, 1545, [(SAM, 'party', 'start'), (OTT, 'party', '')],
   'The Ottomans decisively defeated Bagrat III and Rostom Gurieli; Samtskhe became an Ottoman vassal under Kaikhosro II.', '奥斯曼大败巴格拉特三世与罗斯托姆·古里埃利；萨姆茨赫在凯霍斯罗二世下为奥斯曼附庸。')
ev('Peace of Amasya', '阿马西亚和约', 'evt.treaty', 1555, 1555, [(GEO, 'affected', 'phase'), (KAK, 'affected', ''), (SAM, 'affected', ''), (SAF, 'party', ''), (OTT, 'party', '')],
   'The Ottoman–Safavid peace left Kartli, Kakheti and eastern Samtskhe in the Persian sphere and Imereti and western Samtskhe in the Ottoman.', '奥斯曼与萨法维之和约以卡尔特利、卡赫季与萨姆茨赫东部归波斯势力范围，伊梅雷蒂与萨姆茨赫西部归奥斯曼。', src='enwiki;' + IGEO)
ev('Battle of Garisi', '加里西之战', 'evt.battle', 1556, 1556, [(GEO, 'party', ''), (SAF, 'party', '')],
   'Luarsab I defeated the Persian army at Garisi but fell in the battle.', '卢阿尔萨布一世于加里西败波斯军而战死。', src='enwiki;' + IGEO)
ev('Battle of Çıldır', '奇尔德尔之战', 'evt.battle', 1578, 1578, [(SAM, 'affected', 'end'), (OTT, 'party', ''), (SAF, 'party', '')],
   'Lala Mustafa Pasha destroyed the Safavid and Georgian army near Çıldır (August 1578); the regent Manuchar handed over the castles and Samtskhe was divided into sanjaks of the Childir eyalet.', '拉拉·穆斯塔法帕夏于奇尔德尔附近歼萨法维与格鲁吉亚军（1578年8月）；摄政马努查尔献诸堡，萨姆茨赫分为奇尔德尔省诸桑贾克。', src='enwiki;' + OSAM)
ev('Abbas I\'s invasions of Kakheti', '阿拔斯一世之征卡赫季', 'evt.invasion', 1614, 1616, [(KAK, 'affected', 'end'), (SAF, 'party', '')],
   'Abbas I drove Teimuraz I out (1614), crushed the revolt of 1615 in person (1616) and deported over a hundred thousand Kakhetians to Persia.', '阿拔斯一世逐泰穆拉兹一世（1614年），亲平1615年之起义（1616年），徙卡赫季人逾十万于波斯。', src='enwiki;' + IKAK)
ev('Battle of Martqopi', '马尔特科皮之战', 'evt.battle', 1625, 1625, [(KAK, 'party', 'start'), (GEO, 'party', ''), (SAF, 'party', '')],
   'Giorgi Saakadze\'s Georgians routed Qarachaqay Khan\'s army (25 March 1625) and restored Teimuraz I as king of Kartli and Kakheti.', '吉奥尔吉·萨阿卡泽之格鲁吉亚军大破卡拉恰卡伊汗之军（1625年3月25日），复立泰穆拉兹一世为卡尔特利与卡赫季王。', src='enwiki')
ev('Battle of Marabda', '马拉布达之战', 'evt.battle', 1625, 1625, [(GEO, 'party', ''), (KAK, 'party', ''), (SAF, 'party', '')],
   'The Persian army won a costly victory over the Georgian rebels (1 July 1625) but failed to crush the rising.', '波斯军以重大代价胜格鲁吉亚起义者（1625年7月1日），然未能平叛。')
ev('Persian conquest of Kakheti (1648)', '波斯征卡赫季（1648年）', 'evt.invasion', 1648, 1648, [(KAK, 'affected', 'end'), (GEO, 'party', ''), (SAF, 'party', '')],
   'Rostom of Kartli and the Persian army defeated Teimuraz I and drove him from Kakheti, which came under Persian governors.', '卡尔特利之罗斯托姆与波斯军败泰穆拉兹一世，逐之出卡赫季，卡赫季归波斯总督。', src='enwiki;' + IKAK)
ev('Ottoman occupation of Tbilisi (1723)', '奥斯曼占第比利斯（1723年）', 'evt.invasion', 1723, 1723, [(GEO, 'affected', 'end'), (KAK2, 'party', ''), (OTT, 'party', '')],
   'Constantine II of Kakheti, sanctioned by the shah, expelled Vakhtang VI from Tbilisi (May 1723); the Ottoman army then occupied the city (June 1723).', '卡赫季之君士坦丁二世奉沙命逐瓦赫坦格六世出第比利斯（1723年5月）；奥斯曼军随即占该城（1723年6月）。', place_id='place.tbilisi')
ev('Death of Constantine II of Kakheti', '卡赫季君士坦丁二世遇害', 'evt.assassination', 1732, 1732, [(KAK2, 'affected', 'end'), (OTT, 'party', '')],
   'The Ottomans killed Constantine II (28 December 1732) and took control of Kakheti; Teimuraz fled to the mountains.', '奥斯曼杀君士坦丁二世（1732年12月28日），控制卡赫季；泰穆拉兹奔山中。')
ev('Nader\'s grant of Kartli and Kakheti', '纳迪尔授卡尔特利与卡赫季', 'evt.succession', 1744, 1745, [(GEO, 'party', 'start'), (KAK2, 'party', ''), (AFS, 'party', '')],
   'Nader Shah gave Kartli to Teimuraz II and Kakheti to Heraclius II (1744); both were crowned as Christian kings at Mtskheta (1 October 1745).', '纳迪尔沙以卡尔特利授泰穆拉兹二世、卡赫季授埃雷克勒二世（1744年）；二人于姆茨赫塔以基督徒国王加冕（1745年10月1日）。', src='enwiki;' + IKAK, place_id='place.mtskheta')
ev('Treaty of Georgievsk', '格奥尔吉耶夫斯克条约', 'evt.treaty', 1783, 1783, [(KK, 'affected', 'end'), (RUS, 'party', '')],
   'Heraclius II accepted a Russian protectorate (24 July 1783): Russia guaranteed his throne and took charge of his foreign relations.', '埃雷克勒二世接受俄国保护（1783年7月24日）：俄国保其王位并掌其外交。', src='enwiki;' + IGEO)

# ------------------------------------------------------------------ 7. records (the Jaqeli pashas, R6 test deferred)
d.add_exclusion(name_en='Jaqeli pashas of Akhaltsikhe (Childir eyalet)', name_zh='阿哈尔齐赫之贾克利家帕夏（奇尔德尔省）', start=1625, end=1759, start_precision='exact', end_precision='exact',
                region_id=WA, outcome='defer', related_polity_id=SAM,
                reason_en='Tested (S207 D6): from 1625 the Childir eyalet was held by the Muslim Jaqeli as hereditary pashas, father to son, for over a century (Beka/Safar '
                          'Pasha 1625–1635, Yusuf, Rüstem, Arslan Mehmed, Yusuf II, Selim, Ishak 1701–1722, 1725–1732, 1744–1748, Yusuf III, Haji Ahmed to 1759; enwiki '
                          '"Childir Eyalet"), and after 1639 they were charged with checking the kings of Imereti: R6 (standards v1.51) needs their own army and revenue '
                          'and wars made in practice on their own account, which the sources read do not show; decided by the Stage 3 close with an Ottoman-period study '
                          '(e.g. the Childir defter, Peacock on the atabegs)',
                reason_zh='经检验（S207 D6）：1625年起奇尔德尔省由改宗伊斯兰之贾克利家世袭为帕夏，父子相承逾百年（贝卡／萨法尔帕夏1625—1635年、优素福、鲁斯泰姆、阿尔斯兰·穆罕默德、优素福二世、塞利姆、'
                          '伊斯哈克1701—1722、1725—1732、1744—1748年、优素福三世、哈吉·艾哈迈德至1759年；英文维基“奇尔德尔省”），1639年后受命制伊梅雷蒂诸王：R6（标准v1.51）须有自有军队与财政及实际上自行之战事，'
                          '所读史料未见；以奥斯曼时期之研究（如奇尔德尔簿册、皮科克论阿塔贝格）于第三阶段收尾前定之',
                source=W)

# ------------------------------------------------------------------ 8. administrations (W10): none — Ottoman Tiflis and Persian Kartli (1723–1744), Persian Kakheti (1616–1625,
#     1648–1664, 1676–1703) and the Childir eyalet were provinces of the empires, not separate territories outside them.

# ------------------------------------------------------------------ 9. relations and union
REL = [(GEO, MON, 'vassal_of', 1243, 1260, 'Rusudan\'s submission; the Davids as co-kings under the Great Khan.', '鲁苏丹臣服；二大卫为大汗治下之共治王。', 'certain'),
       (GEO, ILK, 'vassal_of', 1260, 1335, 'Kings installed and deposed by the Ilkhans until George V threw off their rule.', '伊儿汗立废诸王，至乔治五世摆脱其统治。', 'probable'),
       (GEO, TIM, 'vassal_of', 1401, 1405, 'George VII sued for peace and supplied troops (Cliopatria: vassalage 1395–1406).', '乔治七世求和并出兵（Cliopatria：1395—1406年为藩属）。', 'disputed'),
       (GEO, SAF, 'vassal_of', 1555, 1578, 'Kartli in the Persian sphere after Amasya.', '阿马西亚后卡尔特利属波斯势力范围。', 'probable'),
       (GEO, OTT, 'vassal_of', 1578, 1612, 'Ottoman suzerainty over Kartli (enwiki "Kingdom of Kartli").', '奥斯曼对卡尔特利之宗主权（英文维基“卡尔特利王国”）。', 'disputed'),
       (GEO, SAF, 'vassal_of', 1612, 1723, 'The walis of Kartli under the shahs.', '诸沙之下之卡尔特利瓦利。', 'certain'),
       (GEO, AFS, 'vassal_of', 1744, 1747, 'Teimuraz II as Nader\'s grantee until the shah\'s murder.', '泰穆拉兹二世为纳迪尔之受封者，至沙遇刺。', 'certain'),
       (KAK, GEO, 'split_from', 1466, '', 'George VIII, deposed as king of Georgia, made himself king in Kakheti.', '被废之格鲁吉亚王乔治八世据卡赫季称王。', 'certain'),
       (KAK, SAF, 'vassal_of', 1521, 1614, 'Levan accepted the shah\'s suzerainty and paid tribute.', '莱万奉沙为宗主并纳贡。', 'probable'),
       (KAK, SAF, 'vassal_of', 1664, 1676, 'Archil as the shah\'s appointee.', '阿尔奇尔为沙所立。', 'certain'),
       (KAK2, SAF, 'vassal_of', 1703, 1722, 'The Muslim walis of Kakheti.', '卡赫季之穆斯林瓦利。', 'certain'),
       (KAK2, AFS, 'vassal_of', 1738, 1747, 'Teimuraz II and Heraclius II under Nader.', '纳迪尔治下之泰穆拉兹二世与埃雷克勒二世。', 'certain'),
       (SAM, GEO, 'split_from', 1266, '', 'Sargis I submitted directly to the Ilkhan.', '萨尔吉斯一世直接臣属伊儿汗。', 'probable'),
       (SAM, ILK, 'vassal_of', 1266, 1334, 'Tribute and service in the Ilkhans\' campaigns.', '纳贡并从伊儿汗征伐。', 'probable'),
       (SAM, OTT, 'vassal_of', 1545, 1578, 'Kaikhosro II restored as an Ottoman vassal.', '凯霍斯罗二世以奥斯曼附庸复立。', 'probable'),
       (SAM, OTT, 'merged_into', 1578, '', 'The Childir eyalet.', '奇尔德尔省。', 'certain')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)
U = d.add_union('Kartli and Kakheti under Teimuraz I', '泰穆拉兹一世治下之卡尔特利与卡赫季',
                [(GEO, 1631, 1633), (KAK, 1631, 1633)], source=W,
                note_en='Teimuraz I, king of Kakheti, also held Kartli after Simon II\'s death until Rostom\'s invasion; each kingdom kept its own crown.',
                note_zh='卡赫季王泰穆拉兹一世于西蒙二世卒后兼据卡尔特利，至罗斯托姆入侵；二国各保其王冠。')

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-18); flags (§7c strict): none
CW = [(GEO, 'Kingdom of Georgia', 'same', 'Q154667', 'Snapshots 1010–1578 and 1706–1762 (14.9–191 thousand km²; after 1468 the name is kept for Kartli, as here, D1 a); the later snapshots 1763–1802 are Kartli-Kakheti (P00890) (date_check: no snapshots 1241–1332, 1463–1467, 1579–1705)',
       '快照1010—1578与1706—1762年（一万四千九百至十九万一千平方公里；1468年后此名用于卡尔特利，与本数据同，D1 a）；1763—1802年之快照为卡尔特利-卡赫季（P00890）（date_check：1241—1332、1463—1467、1579—1705年无快照）'),
      (GEO, 'Kingdom of Kartli', 'same', 'Q195972', 'Snapshots 1463–1467 (130 thousand km², the undivided realm) and 1612–1705 (14.9 thousand km²): the same kingdom (D1 a)',
       '快照1463—1467年（十三万平方公里，未分之全境）与1612—1705年（一万四千九百平方公里）：同一王国（D1 a）'),
      (KK, 'Kingdom of Georgia', 'part', 'Q154667', 'Cliopatria continues "Kingdom of Georgia" for Kartli-Kakheti, snapshots 1763–1802 (54.8–55.3 thousand km²) (date_check: the data ends in 1783)',
       'Cliopatria以“Kingdom of Georgia”延称卡尔特利-卡赫季，快照1763—1802年（五万四千八百至五万五千三百平方公里）（date_check：本数据终于1783年）'),
      (KAK, 'Kingdom of Kakheti', 'same', 'Q1209822', 'Snapshots 1468–1578 (23.4 thousand km²) (date_check: the data has 1466–1676 with gaps)', '快照1468—1578年（二万三千四百平方公里）（date_check：本数据为1466—1676年，有中断）'),
      (KAK2, 'Kingdom of Kakheti', 'same', 'Q1209822', 'Snapshots 1706–1762 (23.4 thousand km²) (date_check: the data has 1703–1762 with a gap 1732–1738)', '快照1706—1762年（二万三千四百平方公里）（date_check：本数据为1703—1762年，1732—1738年中断）'),
      (SAM, 'Samtskhe-Saatabago', 'same', 'Q2029317', 'Snapshots 1468–1506 (42.6–42.7 thousand km²) (date_check: the data has c. 1266–1578 with gaps)', '快照1468—1506年（四万二千六百至四万二千七百平方公里）（date_check：本数据为约1266—1578年，有中断）')]
for pid, nm, rel_, q, en, zh in CW:
    d.set_crosswalk(pid, nm, relation=rel_, wikidata=q, source=CLIO, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); for the region the Kingdom of the Iberians and Abkhazia (S197), the Seljuks (S199), the Ilkhanate (S202), the Safavids (B23).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOCW = g('C', 'Holds its own in regional wars and raids.', '于地区战事与袭掠中自保。')
CU = g('C', 'Ordinary output: churches, monasteries and chronicles.', '一般成就：教堂、修道院与编年史。')
GC = g('C', 'Royal rule through the great noble houses.', '经诸大贵族家族之王室统治。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
AGR = g('C', 'Farming, wine, herding and the transit trade.', '农业、葡萄酒、畜牧与过境贸易。')
VAS = g('D', 'Survives under stronger neighbours.', '依附强邻存续。')
WEAK = g('D', 'Civil war, coups and short reigns.', '内战、政变与短暂在位。')
RAV = g('D', 'Ravaged by invasions and deportations.', '为入侵与迁徙所蹂躏。')
RT = {}
RT[GEO] = [CC(AGR, LOCW, g('B', 'Bagrati (1003) and Svetitskhoveli (1029) cathedrals.', '巴格拉蒂大教堂（1003年）与斯韦蒂茨霍韦利大教堂（1029年）。'), TC, GC, SC),
           CC(g('B', 'Tbilisi taken; caravan trade and royal coinage flourish.', '取第比利斯；商队贸易与王室钱币兴盛。'),
              g('A', 'Didgori (1121); the Seljuks expelled, Shirvan and Ani taken.', '迪德戈里（1121年）；逐塞尔柱，取希尔万与阿尼。'),
              g('B', 'Gelati and its academy; Ikalto.', '格拉特及其学园；伊卡尔托。'), TC,
              g('B', 'David IV\'s reforms: the chancellor-archbishop and a standing army.', '大卫四世之改革：大法官兼大主教与常备军。'), SC),
           CC(g('B', 'The height of trade and tribute from the Muslim neighbours.', '贸易与穆斯林邻国贡赋之极盛。'),
              g('A', 'Shamkor (1195) and Basiani (1202); protectorates from Trebizond to Shirvan.', '沙姆霍尔（1195年）与巴西亚尼（1202年）；自特拉布宗至希尔万之保护国。'),
              g('A', 'Rustaveli\'s Knight in the Panther\'s Skin; Vardzia.', '鲁斯塔韦利之《虎皮武士》；瓦尔贾。'), TC,
              g('B', 'A strong crown with the council and the great offices.', '有御前会议与大官职之强王权。'), SC),
           CC(g('D', 'Mongol tribute and census; trade disrupted.', '蒙古之贡赋与括户；贸易中断。'), VAS, CU, TC, g('C', 'Co-kings under Mongol overlordship.', '蒙古宗主下之共治王。'), SC),
           CC(AGR, VAS, CU, TC, g('D', 'Kings installed and deposed by the Ilkhans.', '伊儿汗立废诸王。'), SC),
           CC(AGR, LOCW, CU, TC, g('B', 'George V\'s law codes and royal recovery.', '乔治五世之法典与王权复兴。'), SC),
           CC(RAV, g('C', 'Long resistance to Timur and the Turkmens.', '长期抵抗帖木儿与突厥曼人。'), CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, WEAK, SC),
           CC(AGR, LOCW, CU, TC, GC, SC),
           CC(AGR, g('C', 'Simon I\'s wars with the Ottomans; Garisi (1556).', '西蒙一世与奥斯曼之战；加里西（1556年）。'), CU, TC, g('D', 'Kings appointed and removed by the shahs.', '诸沙任免诸王。'), SC),
           CC(g('C', 'Rostom\'s recovery and the Tbilisi trade.', '罗斯托姆之复苏与第比利斯贸易。'), VAS,
              g('B', 'Vakhtang VI\'s code, press (1709) and edition of the chronicles.', '瓦赫坦格六世之法典、印刷所（1709年）与编年史之编订。'), TC, GC, SC),
           CC(AGR, g('C', 'Persian garrisons expelled; tributary khanates won.', '逐波斯驻军；得诸纳贡汗国。'), CU, TC, GC, SC)]
RT[KAK] = [CC(AGR, LOCW, CU, TC, GC, SC),
           CC(g('B', 'Prosperity on the silk route; Gremi and Zagemi thrive.', '丝路上之繁荣；格雷米与扎格米兴盛。'), LOCW, CU, TC, GC, SC),
           CC(AGR, LOCW, CU, TC, WEAK, SC),
           CC(RAV, g('C', 'Martqopi (1625) against the Persian army.', '马尔特科皮（1625年）抗波斯军。'), g('C', 'Teimuraz I\'s poetry.', '泰穆拉兹一世之诗。'), TC, GC, SC),
           CC(AGR, VAS, CU, TC, GC, SC)]
RT[KAK2] = [CC(AGR, VAS, CU, TC, GC, SC), CC(RAV, LOCW, CU, TC, GC, SC), CC(AGR, VAS, CU, TC, GC, SC),
            CC(AGR, g('C', 'Persian garrisons expelled; Persian pretenders beaten (1749–1751).', '逐波斯驻军；败波斯争位者（1749—1751年）。'), CU, TC, GC, SC)]
RT[KK] = [CC(AGR, g('B', 'Heraclius II\'s campaigns; the khanates tributary.', '埃雷克勒二世之征伐；诸汗国纳贡。'), g('C', 'The Telavi and Tbilisi seminaries.', '泰拉维与第比利斯神学院。'), TC,
             g('C', 'Heraclius II\'s reforms of the army and the courts.', '埃雷克勒二世对军队与法庭之改革。'), SC)]
RT[SAM] = [CC(AGR, g('C', 'Held the Turkish marches on its own.', '自守突厥边地。'), g('C', 'The Sapara monastery.', '萨帕拉修道院。'), TC, GC, SC),
           CC(AGR, g('C', 'Beat George VIII; wars with the Aq Qoyunlu and Ottomans.', '败乔治八世；与白羊王朝及奥斯曼交战。'), CU, TC, GC, SC),
           CC(AGR, VAS, CU, TC, GC, SC)]
RSRC = {GEO: 'enwiki;' + IGEO, KAK: 'enwiki;' + IKAK, KAK2: 'enwiki;' + IKAK, KK: 'enwiki;' + IGEO, SAM: SSRC}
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
