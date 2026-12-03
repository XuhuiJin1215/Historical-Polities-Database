"""S177 — S3-G05-B1: antiquity to the Hephthalites. PROPOSED and APPLIED 2026-11-16 (D1–D7 a; Xuhui).
Report notes/sessions/2026-11-16-S177-G05-B1.md. Templates: changes/S175_G04_B18.py, changes/S152_G04_B1.py (adds, tier C).
Central and North Asia Rules R1–R7 a (standards v1.50).

Batch (S176 plan): Greco-Bactrian Kingdom (P00114), Kidarite Kingdom (P00174), Hephthalite Empire (P00211). Adds: Gonur Depe
(tier C, R7 a), Yuezhi, Wusun, Kangju, Dayuan, Alchon Huns. Crosswalks: Western Kushans (to P00148), White Huns (to P00211).
Administrations (W10): none, unless D5 b (the Wusun under the Western Han protectorate).

Switches (recommendation first; see the report):
  D1 Kidarite start: 'a' c. 335, Kirada, whose tamga replaces the nandipada on the Balkh coinage of the Kushano-Sasanian Varahran
     (Cribb 2010, Cribb and Donovan 2014; Varahran a Kidarite "puppet") | 'b' c. 360, when Kidara put his own name on the coinage
     (enwiki "a Kidarite kingdom was established 360–370"; Cliopatria 358); Kirada and Peroz deleted, nominal start c. 335.
  D2 Kidarite end: 'a' c. 477, the residual kingdom in Gandhara after the loss of Balkh, last attested by its embassy to the Northern
     Wei (477; Encyclopaedia Iranica) | 'b' 467 (legacy), Peroz I's capture of Balkh.
  D3 Alchon end: 'a' c. 625, the Kashmir line of Pravarasena to Yudhishthira, dethroned by the founder of the Karkota house (the
     Karkota start in the data, P00271) | 'b' c. 540, Mihirakula's death; the Kashmir kings recorded as a deferred record.
  D4 Wusun start: 'a' c. 161, Liejiaomi's conquest of the Ili valley in the reign of the chanyu Junchen (Han shu; zhwiki) | 'b' c. 132
     (enwiki: 133–132 BCE).
  D5 Wusun 53 BCE–23 CE: 'a' no gap: Han seals for the Greater and Lesser kunmi, both princes of the house, are investiture (S134–S136
     reading); the Wusun kept their own army and wars | 'b' a dependency gap (53 BCE–23 CE) under the Western Han protectorate, as the
     Tarim states' gaps under the Eastern Han protectorate (Kucha, Shanshan 91–107).
  D6 Dayuan and the medieval principality of Farghana: 'a' two polities: Dayuan ends at its last record (c. 330); Farghana (Pona/Bahan,
     the ikhshids to 819) becomes a B2 add with the Sogdian kingdoms (R1 a) | 'b' one polity: Farghana is a later span of Dayuan,
     added in B2 to this polity (only the end note differs in this batch).
  D7 Greco-Bactrian end: 'a' c. 130, Heliocles I overpowered by the Yuezhi (Iranica "Heliocles I": c. 145–130) | 'b' c. 120 (legacy,
     enwiki infobox).

Run from the repo root:  python changes/S177_G05_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7')
SW = {k: os.environ.get(f'S177_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5, A6, A7 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S177')
DATE = '2026-11-16'
W = 'enwiki'
CA, SA, EA = 'reg.central_asia', 'reg.south_asia', 'reg.east_asia'
GBK, KID, HEP = 'P00114', 'P00174', 'P00211'
LEGACY3 = (GBK, KID, HEP)
SEL, PAR, XN, WHAN, EHAN, KUSH, SAS, GUP, NWEI, TURK1, KARK, AUL, IGK, ROUR = (
    'P00106', 'P00116', 'P00120', 'P00124', 'P00147', 'P00148', 'P00158', 'P00173', 'P00190', 'P00250', 'P00271', 'P01684', 'P00125', 'P00201')
TAG = ('S3-G05-B1 (S177): ', 'S3-G05-B1（S177）：')
CLIO = 'cliopatria'
IR_KID, IR_HEL, IR_HUN, IR_SOG, UNIVIE, GONUR_S, WHE = ('iranica_kidarites', 'iranica_heliocles', 'iranica_huns', 'iranica_sogdiana',
                                                       'univie_hephthalites', 'ahs_gonur', 'whe_bactria')
KS0 = 335 if A1 else 360          # Kidarite start
KS1 = 477 if A2 else 467          # Kidarite end
AL1 = 625 if A3 else 540          # Alchon end
WS0 = -161 if A4 else -132        # Wusun start
GB1 = -130 if A7 else -120        # Greco-Bactrian end

# ------------------------------------------------------------------ sources
for args in [
        (IR_KID, 'Encyclopaedia Iranica, "Kidarites" (É. de la Vaissière; read through a search extract)', 'https://iranicaonline.org/articles/kidarites/', DATE,
         'Read: the final period is better documented (loss of Tokharistan to the Hephthalites in 467, a residual North Indian kingdom, perhaps in Swat, until 477); a consensus among numismatists (Göbl, Cribb, Alram) places the first king named Kidara in Kāpiśā as early as about 390.'),
        (IR_HEL, 'Encyclopaedia Iranica, "Heliocles I" (O. Bopearachchi; read through a search extract)', 'https://www.iranicaonline.org/?p=3379', DATE,
         'Read: Heliocles I, the last Greek king to reign in Bactria (ca. 145–130 BCE); once completely overpowered by the Yuezhi around 130 BCE, the Greeks had no further control over the provinces north of the Hindu Kush; the Qunduz hoard holds posthumous Yuezhi imitations of Eucratides I and Heliocles I.'),
        (IR_HUN, 'Encyclopaedia Iranica, "Huns" (read through a search extract)', 'https://www.iranicaonline.org/?p=3407', DATE,
         'Read: Mihirakula, released after his defeat, re-established his power in Kashmir, where he survived until about 540 CE; the coin series and the Rājataraṅgiṇī (affected by chronological disarrangement) name later rulers, Lakhana Udayāditya and Khiṅgala Narendrāditya, and a latest king.'),
        (IR_SOG, 'Encyclopaedia Iranica, "Sogdiana iii. History and archaeology" and "Sogdian trade" (read through search extracts)', 'https://www.iranicaonline.org/articles/sogdiana-iii-history-and-archaeology', DATE,
         'Read: beginning in the first century BCE most of Sogdiana was included in a larger nomadic state centred on the middle Syr Darya, namely Kangju; in 29 and 11 BCE ambassadors from Kangju presented themselves at the Chinese court (Han shu ch. 96A).'),
        (UNIVIE, 'University of Vienna, "Das Antlitz des Fremden" (coins of the Iranian Huns), section 10 "Hephthalites in Bactria" (read through a search extract)', 'https://data1.geo.univie.ac.at/projects/dasantlitzdesfremden/node/40%3Flanguage=en.html', DATE,
         'Read: after Peroz had forced the Kidarites out of Bactria in 467 CE he was threatened by the Hephthalites; in 474 the Persian army under Peroz suffered its first defeat, and in 484 the decisive battle in which Peroz perished; Bactria finally fell to the Hephthalites, who struck their own coins in Balkh.'),
        (GONUR_S, 'ancient-history-sites.com, "Gonur Depe" (read through a search extract in S176)', 'https://www.ancient-history-sites.com/', DATE,
         'Read: the "Monumental Palace", temples, fortified enclosure and "Royal Necropolis" of Gonur North (c. 2400–1900 BCE), with seals and sealings; Sarianidi regarded Gonur as the capital of Margiana.'),
        (WHE, 'World History Encyclopedia, "Greco-Bactrian Kingdom" and "Bactria" timeline (read through search extracts)', 'https://www.worldhistory.org/Greco-Bactria', DATE,
         'Read: Greco-Macedonian monarchs ruled over Bactria from 250 to 130 BCE; Diodotus declared independence about 255 BCE; siege of Bactra by Antiochus III 208–206 BCE; murder of Eucratides by his son 145 BCE; c. 130 BCE the Yuezhi took control of Bactria.')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
if not any(s['source_id'] == CLIO for s in d.t['sources']):
    d.add_source(CLIO, 'Cliopatria (Seshat Global History Databank), polities-only release v0.21, CC BY 4.0', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')

T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
T_C = ('Evidence tier C (I4 v1.24): ', '证据等级C（I4 v1.24）：')
CHN_A = ('contemporary Han records (Zhang Qian\'s report in the Shiji, the Han shu), within the first half of its years.',
         '本政权年代前半段已有同时代汉代记载（《史记》所载张骞报告、《汉书》）。')
COIN_A = ('contemporary coins and inscriptions within the first half of its years.', '本政权年代前半段已有同时代钱币与铭文。')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, lat, lon, qid, title in [('place.bactra', '36.75806', '66.89806', 'Q182159', 'Balkh'), ('place.kunduz', '36.72861', '68.86806', 'Q108155', 'Kunduz')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason=f'coordinates and QID from the English Wikipedia API ("{title}", S177)')
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.gonur_depe', 'Gonur Depe', '戈努尔丘', 'Gonur Depe', '戈努尔丘', 'TKM', '38.21', '62.035', 'Q3110595',
         'The chief Bronze Age centre of Margiana in the old Murghab delta, with palace, temples and royal necropolis', '古穆尔加布河三角洲中马尔吉阿纳之青铜时代主要中心，有宫殿、神庙与王家墓地'),
        ('place.ai_khanoum', 'Ai-Khanoum', '阿伊哈努姆', 'Ai-Khanoum', '阿伊哈努姆', 'AFG', '37.16472', '69.40861', 'Q857845',
         'The Greek city at the confluence of the Oxus and the Kokcha, probably Eucratidia, destroyed c. 145 BCE', '阿姆河与科克恰河汇流处之希腊城市，或即欧克拉提底亚，约前145年被毁'),
        ('place.guishan', 'Guishan', '贵山城', 'Kosonsoy (identification disputed)', '卡桑赛（比定有争议）', 'UZB', '41.25', '71.55', 'Q609892',
         'Capital of Dayuan in the Han shu; identified with Kasansay (zhwiki) or with Khujand (enwiki); the point is that of Kosonsoy', '《汉书》所载大宛都城；或比定为卡桑赛（中文维基），或为苦盏（英文维基）；坐标取卡桑赛')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, en, zh, men, mzh, cc, nen, nzh in [
        ('place.chigu', 'Chigu', '赤谷城', 'near Issyk-Kul', '伊塞克湖附近', 'KGZ', 'The walled royal court of the Wusun kunmi in a valley by Issyk-Kul; exact site not established', '乌孙昆弥之王庭，在伊塞克湖畔山谷；确址未定'),
        ('place.beitian', 'Beitian', '卑阗城', 'Syr Darya (site uncertain)', '锡尔河流域（地望未定）', 'KAZ', 'The royal seat of Kangju in the Han shu (Pulleyblank: near Tashkent)', '《汉书》所载康居王治所（蒲立本：近塔什干）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh)
d.add_term('titles', id='title.kunmi', en='Kunmi', zh='昆弥', gender='m', source=W,
           note_en='Title of the Wusun king (also kunmo 昆莫); from 53 BCE a Greater and a Lesser kunmi', note_zh='乌孙王号（亦作昆莫）；前53年起分大昆弥与小昆弥')
for tid, en, zh, nen, nzh in [('eth.wusun', 'Wusun', '乌孙', 'A semi-nomadic people of the Ili valley and Issyk-Kul (2nd century BCE – 5th century CE)', '伊犁河谷与伊塞克湖一带之半游牧民族（前2世纪至5世纪）'),
                              ('eth.kangju', 'Kangju', '康居', 'The Eastern Iranian people of the Kangju state on the middle Syr Darya', '锡尔河中游康居国之东伊朗民族')]:
    d.add_term('ethnic_groups', id=tid, en=en, zh=zh, parent='eth.iranian_peoples' if tid == 'eth.kangju' else '', level='people', note_en=nen, note_zh=nzh, source=W)

# ------------------------------------------------------------------ 1. adds (S176 plan; R7 a for Gonur Depe)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields=fields, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]

# --- Gonur Depe (tier C, R7 a)
GON = add('gonur', {'region_id': CA, 'evidence_tier': 'C', 'present_day_codes': 'TKM', 'name_en': 'Gonur Depe', 'name_zh': '戈努尔丘',
                    'enwiki': 'Gonur Depe', 'wikidata': 'Q3110595'},
          [{'start': -2300, 'end': -1700, 'start_precision': 'century', 'end_precision': 'century', 'certainty': 'disputed', 'source': 'enwiki;' + GONUR_S,
            'note_en': TAG[0] + 'S176 C002 (R7 a, standards v1.50): the centre-state of Gonur Depe in the old Murghab delta, the chief settlement of Margiana in the Bactria–Margiana Archaeological Complex (BMAC; the culture itself is recorded as non_polity, X0545). Counted over the urban phase of Gonur North (c. 2300–1700 BCE; the site is dated 2400–1600 BCE, its monumental phase c. 2400–1900 BCE). Named after the site (T-C2). '
                       + T_C[0] + 'no written record; hierarchy: the largest settlement of Margiana (about 55 ha), above the Togolok and Kelleli groups and villages; monuments: the "Monumental Palace" (about 150 × 140 m), temples with fire altars, the fortified enclosure and the "Royal Necropolis"; administration: stamp and cylinder seals and sealings (Sarianidi: the "capital" of Margiana; Lamberg-Karlovsky doubts a single centre).',
            'note_zh': TAG[1] + 'S176 C002（R7 a，标准v1.50）：古穆尔加布河三角洲之戈努尔丘中心城邦，巴克特里亚-马尔吉阿纳考古文化体（BMAC；该文化本身记为非政权，X0545）中马尔吉阿纳之首要聚落。以戈努尔北区之城市阶段（约前2300—前1700年；遗址年代前2400—前1600年，纪念性建筑期约前2400—前1900年）计。以遗址命名（T-C2）。'
                       + T_C[1] + '无文字记载；聚落层级：马尔吉阿纳最大聚落（约55公顷），居托戈洛克、凯莱利诸遗址群与村落之上；纪念性建筑：“宏伟宫殿”（约150×140米）、有火坛之神庙、设防围墙与“王家墓地”；中央管理：印章、圆筒印与封泥（萨里阿尼迪：马尔吉阿纳之“都城”；兰伯格-卡尔洛夫斯基怀疑存在单一中心）。'}],
          [P(-2300, -1700, 'Gonur Depe centre-state', '戈努尔丘中心城邦',
             'The whole polity (tier C): the walled centre of Gonur North with its palace, temples and necropolis, and the oasis settlements of the Murghab delta, until the urban phase ended (c. 1700 BCE).',
             '政权全期（C级）：戈努尔北区之设防中心及其宫殿、神庙与墓地，与穆尔加布河三角洲诸绿洲聚落，至城市阶段结束（约前1700年）止。')],
          'enwiki;' + GONUR_S, 'S3-G05-B1 (S177): S176 C002 added under R7 a')
d.add_name(GON, 'alternative', 'Margiana (Bronze Age)', '马尔吉阿纳（青铜时代）', source=W, note_en='The region of the centre-state (Sarianidi\'s "country of Margush")', note_zh='该中心城邦所在地区（萨里阿尼迪之“马尔古什国”）')
d.add_name(GON, 'alternative', 'Bactria–Margiana Archaeological Complex', '巴克特里亚-马尔吉阿纳考古文化体', source=W, note_en='The archaeological culture (T-C2), also the Oxus civilisation', note_zh='考古学文化名（T-C2），亦称乌浒河文明')

# --- Yuezhi
YUE = add('yuezhi', {'region_id': CA, 'region2_id': EA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;UZB;TJK;CHN;KAZ;KGZ',
                     'name_en': 'Yuezhi', 'name_zh': '月氏', 'enwiki': 'Yuezhi', 'wikidata': 'Q467985'},
          [{'start': -220, 'end': 30, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + IR_HEL,
            'note_en': TAG[0] + 'S176 C005: the Yuezhi state under its king, first in the Hexi corridor between Dunhuang and the Qilian mountains, where it was the leading power of the western steppe and held Modu, son of the chanyu Touman, as a hostage (before 209 BCE); defeated by the Xiongnu (c. 203, 176 BCE), its king killed by the chanyu Laoshang (c. 162 BCE), when the Greater Yuezhi moved to the Ili valley (the Lesser Yuezhi stayed in the Qilian mountains); driven out by the Wusun, they conquered Daxia (Bactria) and set the king\'s court north of the Oxus, where Zhang Qian found them (128 BCE); the Han shu describes the state ruling Bactria from Jianshi through five xihou. Ends c. 30 CE, when Kujula Kadphises, xihou of Guishuang, destroyed the other four and made himself king of Guishuang (Hou Hanshu): the Kushan Empire (P00148), which historiography treats as a new state (R2 v1.11). Nominal start: the Yuezhi are named as a people (Yuzhi) in pre-Qin texts. '
                       + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C005：月氏国，初居敦煌、祁连间之河西走廊，为西部草原之强国，曾以匈奴头曼单于之子冒顿为质（前209年以前）；为匈奴所败（约前203年、前176年），其王为老上单于所杀（约前162年），大月氏遂西迁伊犁河谷（小月氏留居祁连山）；为乌孙所逐后征服大夏（巴克特里亚），立王庭于妫水北，张骞至其地（前128年）；《汉书》载其治监氏城，统五翕侯。约30年止：贵霜翕侯丘就却攻灭四翕侯，自立为贵霜王（《后汉书》），即贵霜帝国（P00148），史学视为新国（R2 v1.11）。名义起始：先秦典籍已以“禺氏”名其族。'
                       + T_A[1] + CHN_A[1]}],
          [P(-220, -162, 'Yuezhi of the Hexi corridor', '河西月氏',
             'From the first record of the Yuezhi state (c. 220 BCE): the leading power between Dunhuang and the Qilian mountains, Modu\'s escape, the Xiongnu wars (c. 203, 176 BCE) and the defeat of the Wusun (c. 173 BCE), until the chanyu Laoshang killed the Yuezhi king (c. 162 BCE).',
             '自月氏国首见记载（约前220年）起：敦煌、祁连间之强国，冒顿出逃，与匈奴之战（约前203年、前176年）及击破乌孙（约前173年），至老上单于杀月氏王（约前162年）止。'),
           P(-162, -130, 'Migration of the Greater Yuezhi', '大月氏西迁',
             'From the killing of the king and the move west (c. 162 BCE): the Greater Yuezhi in the Ili valley after driving out the Sai, their expulsion by the Wusun and the march through Dayuan and Sogdia, until the conquest of Bactria (c. 130 BCE).',
             '自其王被杀、举族西迁（约前162年）起：大月氏逐塞人居伊犁河谷，为乌孙所逐，经大宛与粟特南下，至征服大夏（约前130年）止。'),
           P(-130, 30, 'Greater Yuezhi in Bactria', '大夏地之大月氏',
             'Long phase: no datable turning point is recorded between the conquest of Bactria and Kujula\'s unification. From the conquest of Bactria (c. 130 BCE): the court north of the Oxus visited by Zhang Qian (128 BCE), rule over Daxia through five xihou from Jianshi (Han shu), the Yuezhi imitation coinage, until Kujula Kadphises united the xihou as king of Guishuang (c. 30 CE).',
             '长阶段：征服大夏至丘就却统一之间无可确定之转折点。自征服大夏（约前130年）起：张骞所至之妫水北王庭（前128年），自监氏城经五翕侯统治大夏（《汉书》），月氏仿制钱币，至丘就却统一诸翕侯为贵霜王（约30年）止。')],
          'enwiki;zhwiki', 'S3-G05-B1 (S177): S176 C005 added')
d.add_name(YUE, 'historiographic', 'Greater Yuezhi', '大月氏', start=-162, end=30, source=W, note_en='The branch that moved west (Han shu)', note_zh='西迁之一支（《汉书》）')
d.add_name(YUE, 'alternative', 'Tocharoi', '吐火罗', source=W, note_en='The name of the conquerors of Bactria in Greek sources (Strabo), often identified with the Yuezhi', note_zh='希腊文献（斯特拉波）中征服巴克特里亚者之名，常被比定为月氏')

# --- Wusun
WUS_NOTE_EN = (TAG[0] + 'S176 C006: the kingdom of the Wusun kunmi in the Ili valley and around Issyk-Kul, with its royal court at Chigu. '
               + ('Start c. 161 BCE (S177 D4 a): Liejiaomi, son of the kunmi Nandoumi whom the Yuezhi had killed (c. 173 BCE), was raised by the Xiongnu and, in the reign of the chanyu Junchen, drove the Greater Yuezhi from the Ili valley and refounded the state there (zhwiki, after the Han shu: 161–160 BCE; enwiki: 133–132 BCE). '
                  if A4 else 'Start c. 132 BCE (S177 D4 b): Liejiaomi drove the Greater Yuezhi from the Ili valley around 133–132 BCE (enwiki; zhwiki, after the Han shu, has 161–160 BCE). ')
               + 'After the death of Junchen (126 BCE) the Wusun "would no longer serve the Xiongnu"; Xiongnu overlordship was nominal (I1). Allied with the Han by the marriages of the princesses Xijun (105 BCE) and Jieyou, with Han help they crushed the Xiongnu (71 BCE) and became the strongest state of the Western Regions (Han shu: 120,000 households, 630,000 people, 188,800 soldiers). In 53 BCE the Han invested Yuanguimi as Greater and Wujiutu as Lesser kunmi, both princes of the house, '
               + ('which is investiture, not a loss of V1 (S134–S136; S177 D5 a): the two kunmi kept their own armies, wars and marriages with the Xiongnu and the Han. ' if A5 else 'and with the Protector-General arbitrating their successions and wars the Wusun were a Han dependency until the protectorate fell (23 CE): a dependency gap (S177 D5 b). ')
               + 'Records thin out after the Eastern Han embassies (74, 80 CE); the Wusun were weakened by Tanshihuai\'s Xianbei (2nd century) and the Rouran, and their king received the Northern Wei envoy Dong Wan (437), after which they moved into the Pamirs and vanish from the records. Ends c. 437 (last record). '
               + T_A[0] + CHN_A[0])
WUS_NOTE_ZH = (TAG[1] + 'S176 C006：乌孙昆弥之国，据伊犁河谷与伊塞克湖一带，王庭在赤谷城。'
               + ('约前161年为始（S177 D4 a）：猎骄靡为月氏所杀之昆弥难兜靡之子（约前173年），为匈奴所养，于军臣单于时逐大月氏出伊犁河谷，复国于其地（中文维基据《汉书》：前161—前160年；英文维基：前133—前132年）。' if A4
                  else '约前132年为始（S177 D4 b）：猎骄靡约于前133—前132年逐大月氏出伊犁河谷（英文维基；中文维基据《汉书》作前161—前160年）。')
               + '军臣单于死（前126年）后，乌孙“不肯复事匈奴”；匈奴之宗主权为名义（I1）。以细君公主（前105年）、解忧公主和亲与汉结盟，得汉援大破匈奴（前71年），为西域最强之国（《汉书》：户十二万，口六十三万，胜兵十八万八千八百人）。前53年汉立元贵靡为大昆弥、乌就屠为小昆弥，二人皆王族，'
               + ('此为册封，非失V1（S134—S136；S177 D5 a）：两昆弥各有军队、战事，并与匈奴及汉联姻。' if A5 else '其后都护裁决其继承与争战，乌孙为汉之依附国，至都护府废（23年）止：依附中断（S177 D5 b）。')
               + '东汉遣使（74、80年）后记载渐少；乌孙为檀石槐之鲜卑（2世纪）与柔然所削弱，其王曾接待北魏使者董琬（437年），此后迁入葱岭，不复见于史。约437年止（最后记载）。'
               + T_A[1] + CHN_A[1])
WUS_PH1 = P(WS0, -53, 'Kingdom of the Wusun kunmi', '乌孙昆弥之国',
            f'From Liejiaomi\'s conquest of the Ili valley (c. {-WS0} BCE): the court at Chigu, the Han marriage alliance (Xijun 105 BCE, Jieyou), the joint victory over the Xiongnu (71 BCE) and the strongest state of the Western Regions, until the Han divided the kingship between a Greater and a Lesser kunmi (53 BCE).',
            f'自猎骄靡取伊犁河谷（约前{-WS0}年）起：王庭赤谷城，与汉和亲（细君前105年、解忧），联汉大破匈奴（前71年），为西域最强之国，至汉分立大小昆弥（前53年）止。')
WUS_PH2 = P(-53, 23, 'Greater and Lesser kunmi', '大小昆弥分治',
            'From the investiture of the Greater and Lesser kunmi (53 BCE): Han seals for both, the households divided (60,000 and 40,000), rivalries and murders between the two lines arbitrated by the Protector-General, until the Western Han protectorate fell (23 CE).',
            '自大小昆弥受封（前53年）起：汉赐两昆弥印绶，分户六万与四万，两系相争相杀，由都护调停，至西汉西域都护府废（23年）止。')
WUS_PH3 = P(23, 437, 'Later Wusun', '后期乌孙',
            ('Long phase: no datable turning point is recorded in more than four centuries of thin records. ' if A5 else 'Long phase: no datable turning point is recorded (after the dependency gap of 53 BCE–23 CE under the Western Han protectorate). ')
            + 'From the fall of the Western Han protectorate (23 CE): the two weak kunmi, the embassies of 74 and 80 to the Eastern Han, Xianbei and Rouran attacks, until the last record (437).',
            ('长阶段：四百余年间记载稀少，无可确定之转折点。' if A5 else '长阶段：无可确定之转折点（经前53—23年西汉都护下之依附中断后）。')
            + '自西汉都护府废（23年）起：两昆弥皆弱，74、80年遣使东汉，鲜卑与柔然来攻，至最后记载（437年）止。')
if A5:
    WUS = add('wusun', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KGZ;KAZ;CHN', 'name_en': 'Wusun', 'name_zh': '乌孙',
                        'founder_en': 'Liejiaomi', 'founder_zh': '猎骄靡', 'enwiki': 'Wusun', 'wikidata': 'Q854062'},
              [{'start': WS0, 'end': 437, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki', 'note_en': WUS_NOTE_EN, 'note_zh': WUS_NOTE_ZH}],
              [WUS_PH1, WUS_PH2, WUS_PH3], 'enwiki;zhwiki', 'S3-G05-B1 (S177): S176 C006 added')
else:
    WUS = add('wusun', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KGZ;KAZ;CHN', 'name_en': 'Wusun', 'name_zh': '乌孙',
                        'founder_en': 'Liejiaomi', 'founder_zh': '猎骄靡', 'enwiki': 'Wusun', 'wikidata': 'Q854062'},
              [{'start': WS0, 'end': -53, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki', 'note_en': WUS_NOTE_EN, 'note_zh': WUS_NOTE_ZH},
               {'start': 23, 'end': 437, 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki',
                'note_en': 'After a dependency gap (53 BCE–23 CE: the Western Han protectorate, S177 D5 b), the Wusun kunmi again ruled on their own account after the protectorate fell; the last record is the Northern Wei embassy of Dong Wan (437).',
                'note_zh': '经依附中断（前53—23年：西汉都护，S177 D5 b）后，都护府废，乌孙昆弥复自主；最后记载为北魏董琬出使（437年）。'}],
              [WUS_PH1, WUS_PH3], 'enwiki;zhwiki', 'S3-G05-B1 (S177): S176 C006 added')
d.add_name(WUS, 'alternative', 'Wusun kingdom', '乌孙国', source=W, note_en='The state named after its people (Shiji, Han shu)', note_zh='以族名为国名（《史记》《汉书》）')

# --- Kangju
KAN = add('kangju', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'KAZ;UZB', 'name_en': 'Kangju', 'name_zh': '康居',
                     'enwiki': 'Kangju', 'wikidata': 'Q915517'},
          [{'start': -130, 'end': 270, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;' + IR_SOG,
            'note_en': TAG[0] + 'S176 C007: the kingdom of Kangju on the middle Syr Darya and the steppe to its north, "second most powerful state in Transoxiana" after the Yuezhi (Shiji), a semi-nomadic state with a summer seat at Beitian and five lesser kings ruling the Sogdian towns (Han shu); from the 1st century BCE most of Sogdiana lay within it (Iranica). Counted from its first record, Zhang Qian\'s journey through it (c. 130 BCE). It received the Xiongnu chanyu Zhizhi (44–36 BCE) and sent its prince as a hostage after his fall, but kept an independent policy and embassies (29, 11 BCE), and struck its own coins in the 2nd and 3rd centuries (enwiki). Ends c. 270, its last record: King Nabi\'s embassy to the Jin in the Taishi era (265–274; Tongdian). The Sogdian city-state of Kang (Samarkand) of the Wei and Tang histories is a separate polity, "descended from Kangju" (Sui shu), screened in B2. '
                       + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C007：锡尔河中游及其北草原之康居国，“大月氏之次”之强国（《史记》），半游牧之国，夏都卑阗城，下辖治粟特诸城之五小王（《汉书》）；前1世纪起粟特大部在其境内（伊朗百科）。自首见记载即张骞过其国（约前130年）起算。曾容留匈奴郅支单于（前44—前36年），郅支败后遣子入侍，然仍自主外交、遣使（前29、前11年），2—3世纪自铸钱币（英文维基）。约270年止，为最后记载：泰始年间（265—274年）康居王那鼻遣使朝晋（《通典》）。魏唐史书所载粟特城邦康国（撒马尔罕）为另一政权，“康居之后也”（《隋书》），于B2检验。'
                       + T_A[1] + CHN_A[1]}],
          [P(-130, -44, 'Kangju between the Han and the Xiongnu', '汉匈之间之康居',
             'From its first record (c. 130 BCE): the 120,000 archers of the Shiji, Kangju\'s promise to help Dayuan against Li Guangli (102 BCE), wars with the Wusun, until the chanyu Zhizhi moved into Kangju (44 BCE).',
             '自首见记载（约前130年）起：《史记》所载控弦八九万，许援大宛抗李广利（前102年），与乌孙相攻，至郅支单于移居康居（前44年）止。'),
           P(-44, 30, 'Kangju from Zhizhi to the Kushans', '郅支以后之康居',
             'From Zhizhi\'s arrival (44 BCE): the fort on the Talas, the Han victory over Zhizhi (36 BCE) and the hostage prince, the embassies of 29 and 11 BCE, 600,000 people and 120,000 soldiers (Han shu), until the rise of the Kushans (c. 30 CE).',
             '自郅支来居（前44年）起：都赖水畔之郅支城，汉破郅支（前36年）与遣子入侍，前29、前11年遣使，口六十万、胜兵十二万（《汉书》），至贵霜兴起（约30年）止。'),
           P(30, 270, 'Later Kangju', '后期康居',
             'Long phase: no datable turning point is recorded. From the rise of the Kushans (c. 30): Kangju\'s help to Shule against Ban Chao (84), its own coinage of the 2nd and 3rd centuries, until King Nabi\'s embassy to the Jin (c. 270), its last record.',
             '长阶段：无可确定之转折点。自贵霜兴起（约30年）起：援疏勒抗班超（84年），2—3世纪自铸钱币，至康居王那鼻遣使朝晋（约270年），为最后记载。')],
          'enwiki;zhwiki;' + IR_SOG, 'S3-G05-B1 (S177): S176 C007 added')

# --- Dayuan
DAY = add('dayuan', {'region_id': CA, 'evidence_tier': 'A', 'present_day_codes': 'UZB;KGZ;TJK', 'name_en': 'Dayuan', 'name_zh': '大宛',
                     'enwiki': 'Dayuan', 'wikidata': 'Q1179260'},
          [{'start': -130, 'end': 330, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki',
            'note_en': TAG[0] + 'S176 C008: the kingdom of Dayuan in the Ferghana valley, with about seventy walled towns, a viceroy and an assistant king, 300,000 people and 60,000 soldiers (Han shu), probably under a Saka ruling class (Trogus has the Sacae entering the region c. 160 BCE). Counted from its first record, Zhang Qian\'s visit (c. 130 BCE). In the War of the Heavenly Horses (104–101 BCE) the nobles killed King Wugua; the Han general installed Meicai, a noble outside the house, who was killed within about a year (no gap: under a year, §3.3a), and the nobles raised Wugua\'s brother Chanfeng, whom the Han accepted (investiture); Dayuan then sent hostages and horses. Xian of Yarkand made King Yanliu submit and set up his own nephew Qiaosaiti (c. 55), driven out within a year with Kangju\'s help, when Yanliu returned. The Jin shu records King Lanyu\'s embassy (285) and his son Mozhi. Ends c. 330, its last record (zhwiki\'s list to 331). '
                       + ('The principality of Farghana (Pona, Bahan) of the 5th–9th centuries, first recorded in 437 after a century without records and under Western Turk, Tang and Arab overlords, with a Turkic house from 739, is treated as a separate polity and screened in B2 with the Sogdian kingdoms (R1 a; S177 D6 a). ' if A6
                          else 'The principality of Farghana (Pona, Bahan; the ikhshids to 819) is to be added in B2 as a later span of this polity after the gap in the records (330–437) (S177 D6 b). ')
                       + T_A[0] + CHN_A[0],
            'note_zh': TAG[1] + 'S176 C008：费尔干纳盆地之大宛国，有大小城七十余，置副王、辅国王，口三十万、胜兵六万（《汉书》），统治阶层或为塞人（特罗古斯载塞克人约前160年入其地）。自首见记载即张骞至其国（约前130年）起算。汉伐大宛之战（前104—前101年）中贵族杀王毋寡；汉将立非王族之贵人昧蔡，约一年后见杀（不足一年，不计中断，§3.3a），贵族立毋寡之弟蝉封，汉承认之（册封）；此后大宛遣质子、贡马。莎车王贤迫王延留降，立其侄桥塞提（约55年），不及一年为康居所逐，延留复位。《晋书》载王蓝庾遣使（285年）及其子摩之。约330年止，为最后记载（中文维基列表至331年）。'
                       + ('5—9世纪之拔汗那（破洛那、跋汗）公国，于百年无载后首见于437年，历西突厥、唐与大食宗主，739年起为突厥王族，视为另一政权，于B2与粟特诸国一并检验（R1 a；S177 D6 a）。' if A6
                          else '拔汗那公国（破洛那、跋汗；伊赫希德至819年）将于B2作为本政权记载中断（330—437年）后之后段加入（S177 D6 b）。')
                       + T_A[1] + CHN_A[1]}],
          [P(-130, -101, 'Dayuan before the Han war', '汉伐之前之大宛',
             'From its first record (c. 130 BCE): Zhang Qian\'s visit and the guides to Kangju, the trade in the "heavenly horses", King Wugua\'s refusal and the killing of the Han envoys, until the Han siege of the capital and the death of Wugua (101 BCE).',
             '自首见记载（约前130年）起：张骞来访，遣导译送至康居，“天马”贸易，王毋寡拒汉并杀汉使，至汉军围城、毋寡被杀（前101年）止。'),
           P(-101, 55, 'Dayuan under Chanfeng\'s house', '蝉封以后之大宛',
             'Long phase: no datable turning point is recorded. From the end of the War of the Heavenly Horses (101 BCE): Meicai\'s brief rule and the accession of Chanfeng, hostages and two horses a year for the Han, Yanliu\'s reign, until Xian of Yarkand conquered Dayuan (c. 55).',
             '长阶段：无可确定之转折点。自汉伐大宛之战结束（前101年）起：昧蔡短暂在位与蝉封即位，遣质子、岁献天马二匹，延留在位，至莎车王贤征服大宛（约55年）止。'),
           P(55, 330, 'Later Dayuan', '后期大宛',
             'Long phase: the records lapse between the 1st and the late 3rd century. From Xian of Yarkand\'s conquest (c. 55): Qiaosaiti\'s brief rule and Yanliu\'s restoration (c. 56), the embassies of Lanyu (285) and Mozhi to the Jin, until the last record (c. 330).',
             '长阶段：1世纪至3世纪末记载中断。自莎车王贤征服（约55年）起：桥塞提短暂在位与延留复位（约56年），蓝庾（285年）与摩之遣使朝晋，至最后记载（约330年）止。')],
          'enwiki;zhwiki', 'S3-G05-B1 (S177): S176 C008 added')
d.add_name(DAY, 'alternative', 'Ferghana', '费尔干纳', source=W, note_en='The region (Dayuan is the Han name)', note_zh='地区名（大宛为汉代之称）')

# --- Alchon Huns
AL_PH = [P(385, 460, 'Alchon kingdom of Kabulistan', '喀布尔斯坦之阿尔洪王国',
           'From the Alchon take-over of the Sasanian mints of Kabulistan (c. 385): anonymous kings striking coins on the dies of Shapur II and III with the legend "alchono", Khingila from c. 430 and the embassy to China (457), until the conquest of Gandhara (c. 460).',
           '自阿尔洪人接管喀布尔斯坦之萨珊铸币场（约385年）起：无名诸王以沙普尔二世、三世之模铸“alchono”铭钱币，约430年起金吉拉在位，遣使中国（457年），至征服犍陀罗（约460年）止。'),
         P(460, 500, 'Alchon kingdom of Gandhara and the Punjab', '犍陀罗与旁遮普之阿尔洪王国',
           'From the conquest of Gandhara and Taxila (c. 460): Khingila, Mehama of Kadag and Javukha, alliance with Peroz against the Kidarites (466), the Talagan copper scroll (492/493), until the invasion of the Gupta lands (c. 500).',
           '自征服犍陀罗与呾叉始罗（约460年）起：金吉拉、卡达格之梅哈马与贾乌卡，联卑路斯攻寄多罗（466年），塔拉甘铜卷（492/493年），至入侵笈多领地（约500年）止。'),
         P(500, 530, 'Alchon empire in northern India', '北印度之阿尔洪帝国',
           'From the invasion of northern India (c. 500): Toramana at Eran and in Malwa (510), Mihirakula at Sagala and Gwalior, the destruction of Buddhist sites, until the defeats by Yashodharman and Narasimhagupta (528) and the retreat to Kashmir (c. 530).',
           '自入侵北印度（约500年）起：头罗曼至埃兰与马尔瓦（510年），摩酰逻矩罗居奢羯罗与瓜廖尔，毁佛教寺塔，至为耶输达曼与那罗僧诃笈多所败（528年）、退往克什米尔（约530年）止。')]
if A3:
    AL_PH.append(P(530, 625, 'Alchon kingdom of Kashmir', '克什米尔之阿尔洪王国',
                   'From the retreat to Kashmir and Gandhara (c. 530): Mihirakula\'s return, Pravarasena\'s new capital Pravarapura (Srinagar), Gokarna, Narendraditya Khinkhila and Yudhishthira, until the founder of the Karkota house dethroned Yudhishthira (c. 625).',
                   '自退往克什米尔与犍陀罗（约530年）起：摩酰逻矩罗复国，钵罗婆罗犀那营新都钵罗婆罗补罗（斯利那加），瞿迦那、那连陀罗迭多·金吉拉与坚战相继，至迦尔柯陀王族之祖废坚战（约625年）止。'))
else:
    AL_PH.append(P(530, 540, 'Mihirakula in Kashmir', '摩酰逻矩罗在克什米尔',
                   'From the retreat to Kashmir and Gandhara (c. 530): Mihirakula\'s return and attack on Gandhara, until his death (c. 540).',
                   '自退往克什米尔与犍陀罗（约530年）起：摩酰逻矩罗复国并攻犍陀罗，至其去世（约540年）止。'))
ALC = add('alchon', {'region_id': CA, 'region2_id': SA, 'evidence_tier': 'A', 'present_day_codes': 'AFG;PAK;IND', 'name_en': 'Alchon Huns', 'name_zh': '阿尔洪匈人',
                     'enwiki': 'Alchon Huns', 'wikidata': 'Q21050766'},
          [{'start': 385, 'end': AL1, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;' + IR_HUN,
            'note_en': TAG[0] + 'S176 C013 (handed over by G04, S151 §8): the kingdom of the Alchon Huns, the second of the four Huna states, known from its coinage (Bactrian legend αλχονο), inscriptions (Talagan copper scroll 492/493, Eran, Gwalior) and Chinese and Indian accounts; long taken for a branch of the Hephthalites, now regarded as a separate entity (enwiki). Start c. 385: the Alchons emerged in Kapisa and took over the Sasanian mints of Kabulistan (380–385; Kabul 388); their earlier anonymous issues in Bactria (from c. 370) fall in the Kidarite realm. Named kings from c. 430 (Khingila). '
                       + ('Ends c. 625 (S177 D3 a): after the defeats in India (528) the kingdom held Gandhara and Kashmir under Mihirakula (to c. 540) and Pravarasena (c. 530–590), who built Pravarapura (Srinagar); his successors Gokarna, Narendraditya Khinkhila and Yudhishthira, attested by coins, ruled until Yudhishthira was dethroned by the Karkota house (Rājataraṅgiṇī; Iranica "Huns"; the Karkota start, P00271). Toramana II\'s branch in Kabulistan merged with the Nezak kings (B2). '
                          if A3 else 'Ends c. 540 (S177 D3 b), at Mihirakula\'s death in Kashmir (Iranica "Huns"); the later kings of Kashmir in the Rājataraṅgiṇī (Pravarasena to Yudhishthira, to c. 625) are recorded as a deferred record because of the chronicle\'s chronology. ')
                       + T_A[0] + COIN_A[0],
            'note_zh': TAG[1] + 'S176 C013（G04移交，S151 §8）：阿尔洪匈人王国，四大匈那政权之二，见于其钱币（巴克特里亚文αλχονο）、铭文（塔拉甘铜卷492/493年、埃兰、瓜廖尔）及中印记载；旧以为嚈哒之一支，今视为独立实体（英文维基）。约385年为始：阿尔洪人出现于迦毕试，接管喀布尔斯坦之萨珊铸币场（380—385年；388年取喀布尔）；其更早在巴克特里亚之无名钱币（约370年起）在寄多罗境内。约430年起有王名（金吉拉）。'
                       + ('约625年止（S177 D3 a）：印度战败（528年）后王国据犍陀罗与克什米尔，摩酰逻矩罗（至约540年）与钵罗婆罗犀那（约530—590年）相继，后者营钵罗婆罗补罗（斯利那加）；其后瞿迦那、那连陀罗迭多·金吉拉与坚战诸王有钱币为证，至坚战为迦尔柯陀王族所废（《王河》；伊朗百科“匈人”；迦尔柯陀之始，P00271）。头罗曼二世一支于喀布尔斯坦与奈扎克诸王合流（B2）。'
                          if A3 else '约540年止（S177 D3 b），即摩酰逻矩罗卒于克什米尔（伊朗百科“匈人”）；《王河》所载其后克什米尔诸王（钵罗婆罗犀那至坚战，至约625年）因其纪年问题记为暂缓记录。')
                       + T_A[1] + COIN_A[1]}],
          AL_PH, 'enwiki;' + IR_HUN, 'S3-G05-B1 (S177): S176 C013 added')
d.add_name(ALC, 'alternative', 'Alkhan', '阿尔汗', source=W, note_en='Bactrian alkhan(n)o, Sanskrit lakhāna (coin legends)', note_zh='巴克特里亚文alkhan(n)o，梵文lakhāna（钱币铭文）')
d.add_name(ALC, 'historiographic', 'Hūṇas', '匈那', source=W, note_en='The name in Indian inscriptions and texts (Toramana "Hūṇarāja")', note_zh='印度铭文与文献中之称（头罗曼“匈那王”）')
NEW = [GON, YUE, WUS, KAN, DAY, ALC]
B1 = list(LEGACY3) + NEW

# ------------------------------------------------------------------ 2. legacy polities: fields and names
d.set_polity(GBK, enwiki='Greco-Bactrian Kingdom', wikidata='Q488880', present_day_codes='AFG;UZB;TJK;TKM', source=W)
d.set_polity(KID, enwiki='Kidarites', wikidata='Q26996', present_day_codes='AFG;UZB;TJK;PAK', source=W,
             founder_en='Kirada' if A1 else 'Kidara', founder_zh='基拉达' if A1 else '寄多罗')
d.set_polity(HEP, enwiki='Hephthalites', wikidata='Q26576', present_day_codes='AFG;UZB;TJK;TKM', founder_en='', founder_zh='', source=W)
for pid, typ, en, zh, nen, nzh in [
        (GBK, 'official', 'Kingdom of Bactria', '巴克特里亚王国', 'Basileia tēs Baktrianēs', 'Βασιλεία τῆς Βακτριανῆς'),
        (GBK, 'historiographic', 'Daxia', '大夏', 'The Chinese name of Bactria (Shiji)', '《史记》对巴克特里亚之称'),
        (KID, 'alternative', 'Kidara Huns', '寄多罗匈人', 'Priscus\' "Huns who are Kidarites"', '普里斯库斯所称“寄多罗匈人”'),
        (KID, 'historiographic', 'Lesser Yuezhi', '小月氏', 'The name in the Wei shu (Kidara\'s kingdom)', '《魏书》对寄多罗王国之称'),
        (HEP, 'alternative', 'White Huns', '白匈奴', 'Sanskrit Śveta Hūṇa, Iranian Spet Xyon', '梵文Śveta Hūṇa，伊朗语Spet Xyon'),
        (HEP, 'alternative', 'Ebodalo', '嚈哒（ηβοδαλο）', 'Their own name in Bactrian inscriptions and coins', '其巴克特里亚文铭文与钱币中之自称')]:
    d.add_name(pid, typ, en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans (D1, D2, D7; notes restated; nominal years in the standard form)
d.set_span(GBK, 1, start=-256, end=GB1, start_precision='circa', end_precision='circa', certainty='probable', source='enwiki;' + IR_HEL + ';' + WHE, drop_phases=True,
           note_en=TAG[0] + 'the Greek kingdom of Bactria, founded when Diodotus I, Seleucid satrap of Bactria, seceded and took the royal title (c. 256 BCE on the high chronology used by enwiki; c. 246 on the low; WHE: about 255). The Euthydemid house took the throne c. 223 BCE and withstood Antiochus III (siege of Bactra 208–206 BCE); Demetrius I invaded India (c. 180 BCE), founding the Indo-Greek kingdom (P00125); Eucratides I seized power (c. 171 BCE) and was killed by his son (c. 145 BCE), when Ai-Khanoum was destroyed. '
           + ('Ends c. 130 BCE (S177 D7 a): the Yuezhi completely overpowered Heliocles I, the last Greek king in Bactria (Iranica "Heliocles I": c. 145–130 BCE; WHE: the Yuezhi took control c. 130 BCE); Zhang Qian (128 BCE) found Daxia without a great king, subject to the Yuezhi. Nominal end: c. 120 BCE (the enwiki infobox and the legacy end). '
              if A7 else 'Ends c. 120 BCE (S177 D7 b; enwiki infobox), though Iranica dates Heliocles I c. 145–130 BCE and the Yuezhi conquest c. 130 BCE. ')
           + T_A[0] + 'contemporary coins, the Ai-Khanoum inscriptions and Polybius\' account of the siege of Bactra within the first half of its years.',
           note_zh=TAG[1] + '巴克特里亚之希腊王国，塞琉古巴克特里亚总督狄奥多特一世自立称王时建（按英文维基所用之高纪年约前256年；低纪年约前246年；世界历史百科：约前255年）。欧西德莫斯王族约前223年取得王位，抵御安条克三世（前208—前206年围巴克特拉）；德米特里一世入侵印度（约前180年），建印度-希腊王国（P00125）；欧克拉提德一世夺位（约前171年），为其子所杀（约前145年），时阿伊哈努姆被毁。'
           + ('约前130年止（S177 D7 a）：月氏完全制服巴克特里亚末代希腊王赫利奥克勒斯一世（伊朗百科“赫利奥克勒斯一世”：约前145—前130年；世界历史百科：约前130年月氏控制巴克特里亚）；张骞（前128年）见大夏无大君长，役属大月氏。名义终止：约前120年（英文维基信息框与旧终年）。'
              if A7 else '约前120年止（S177 D7 b；英文维基信息框），然伊朗百科定赫利奥克勒斯一世约前145—前130年，月氏征服约前130年。')
           + T_A[1] + '本政权年代前半段已有同时代钱币、阿伊哈努姆铭文与波里比阿所记围巴克特拉之事。')
KID_S_EN = ('Start c. 335 (S177 D1 a): Kirada\'s tamga replaced the nandipada on the Balkh coinage of the Kushano-Sasanian Varahran (c. 340–345), then Peroz and Kidara marked it, Varahran being their "puppet" (Cribb 2010; Cribb and Donovan 2014: Yosada and Kirada c. 335); by 365 Kidara struck coins in his own name as Kushanshah. '
            if A1 else 'Start c. 360 (S177 D1 b): when Kidara put his own name on the Bactrian coinage as Kushanshah (by 365; enwiki: "in 360–370 a Kidarite kingdom was established"; Cliopatria 358). Nominal start: c. 335 (Kirada\'s tamga on the Balkh coinage of the Kushano-Sasanian Varahran). ')
KID_S_ZH = ('约335年为始（S177 D1 a）：基拉达之族徽取代贵霜-萨珊王瓦拉赫兰巴尔赫钱币上之南迪足印（约340—345年），其后佩罗兹与寄多罗相继加印，瓦拉赫兰为其“傀儡”（克里布2010年；克里布与多诺万2014年：约萨达与基拉达约335年）；至365年寄多罗以贵霜王之号自铸钱币。'
            if A1 else '约360年为始（S177 D1 b）：寄多罗以贵霜王之号于巴克特里亚钱币上自署其名（至365年；英文维基：“360—370年建立寄多罗王国”；Cliopatria作358年）。名义起始：约335年（基拉达之族徽见于贵霜-萨珊王瓦拉赫兰之巴尔赫钱币）。')
KID_E_EN = ('Ends c. 477 (S177 D2 a): after Peroz I took Balkh (467) a residual kingdom held Gandhara, perhaps in Swat, and sent its last embassy to the Northern Wei in 477 (Iranica "Kidarites"); the Alchons then took over its mints. Small Kidarite successor kings in Kashmir (Vinayaditya, Kandik) are known only from debased coins. '
            if A2 else 'Ends 467 (S177 D2 b): Peroz I took Balkh. Nominal end: 477 (the residual Gandhara kingdom\'s last embassy to the Northern Wei; Iranica). ')
KID_E_ZH = ('约477年止（S177 D2 a）：卑路斯一世取巴尔赫（467年）后，残余王国据犍陀罗（或在斯瓦特），477年最后一次遣使北魏（伊朗百科“寄多罗”）；其后阿尔洪人接管其铸币场。克什米尔之寄多罗后继小王（维那耶迭多、坎迪克）仅见于成色低劣之钱币。'
            if A2 else '467年止（S177 D2 b）：卑路斯一世取巴尔赫。名义终止：477年（犍陀罗残余王国最后一次遣使北魏；伊朗百科）。')
d.set_span(KID, 1, start=KS0, end=KS1, start_precision='circa', end_precision='circa' if A2 else '', certainty='disputed', source='enwiki;' + IR_KID + ';' + UNIVIE, drop_phases=True,
           note_en=TAG[0] + 'the Kidarite kingdom of the Kidara Huns (Chionites), ruling Bactria and, from c. 390–410, Gandhara and the Punjab, the last dynasty to call itself heir of the Kushans ("King of the Huns and Great Kushanshah"). ' + KID_S_EN
           + 'Grumbates, "king of the Chionitae", allied with Shapur II (358) and fought at Amida (359); the Sasanians paid the Kidarites tribute until Yazdegerd II refused it; Skandagupta fought the Hūṇas (c. 455); King Kunkhas lost Balkh to Peroz I, allied with the Hephthalites or the Alchon Mehama (466–467). ' + KID_E_EN
           + 'The legacy start 320 (the Uar migration) is not a date of the kingdom. ' + T_A[0] + COIN_A[0],
           note_zh=TAG[1] + '寄多罗匈人（匈尼特人）之寄多罗王国，据巴克特里亚，约390—410年起兼有犍陀罗与旁遮普，为最后一个自称贵霜继承者之王朝（“匈人之王、大贵霜王”）。' + KID_S_ZH
           + '“匈尼特人之王”格伦巴特斯与沙普尔二世结盟（358年）并参与阿米达之围（359年）；萨珊向寄多罗纳贡，至耶兹德格德二世拒之；塞建陀笈多与匈那作战（约455年）；国王坤卡斯为联合嚈哒或阿尔洪梅哈马之卑路斯一世所败，失巴尔赫（466—467年）。' + KID_E_ZH
           + '旧始年320年（滑国西迁）非王国之年代。' + T_A[1] + COIN_A[1])
d.set_span(HEP, 1, start=440, end=560, start_precision='circa', end_precision='circa', certainty='probable', source='enwiki;' + UNIVIE, drop_phases=True,
           note_en=TAG[0] + 'the empire of the Hephthalites (White Huns), a tribal confederation centred on Tokharistan with its capital probably at Kunduz. Counted from the 440s, when Yazdegerd II fought "tribes of the Hephthalites" (442) and their first embassy reached the Northern Wei (456). King Akhshunwar helped Peroz I to the Sasanian throne (458), defeated him twice and killed him at Herat (484); the Sasanians paid tribute and Bactria fell to the Hephthalites, who struck coins at Balkh (University of Vienna); they took Sogdia (479 or 509) and the Tarim basin (by 493), restored Kavad I (488, 498) and sent embassies to the Liang (516, 520). Ends c. 560: the Sasanians under Khosrow I and the Turks of Istämi destroyed the empire at Gol-Zarriun near Bukhara (c. 557–563); the Turks set up Faghanish of Chaghaniyan as king, and the Hephthalite principalities of Tokharistan, under Turkish or Sasanian suzerainty (I5 V3), are left to B2 (the Tokhara Yabghus from 625). No king-list survives; four rulers are named. '
           + T_A[0] + 'contemporary coins, Bactrian documents (the Rob archive) and Byzantine, Armenian and Chinese reports within the first half of its years.',
           note_zh=TAG[1] + '嚈哒（白匈奴）帝国，以吐火罗斯坦为中心之部落联盟，都城或在昆都士。自440年代起算，时耶兹德格德二世与“嚈哒诸部”作战（442年），其首使至北魏（456年）。阿赫顺瓦尔王助卑路斯一世登萨珊王位（458年），两败之，并于赫拉特杀之（484年）；萨珊纳贡，巴克特里亚归嚈哒，嚈哒于巴尔赫铸币（维也纳大学）；取粟特（479或509年）与塔里木盆地（至493年），两度扶立卡瓦德一世（488、498年），遣使梁朝（516、520年）。约560年止：库思老一世之萨珊与室点密之突厥于布哈拉附近之戈尔-扎里温灭其国（约557—563年）；突厥立赤鄂衍那之法加尼什为王，其后吐火罗斯坦诸嚈哒公国役属突厥或萨珊（I5 V3），留待B2（625年起吐火罗叶护）。无王表传世；已知王名四人。'
           + T_A[1] + '本政权年代前半段已有同时代钱币、巴克特里亚文书（罗布档案）及拜占庭、亚美尼亚、中国记载。')

# ------------------------------------------------------------------ 4. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
GB_PH = [P(-256, -223, 'Diodotid kingdom', '狄奥多特王朝',
           'From Diodotus I\'s secession from the Seleucids (c. 256 BCE): the Diodotid kings at Bactra, the alliance of Diodotus II with Parthia against Seleucus II, until Euthydemus I overthrew the Diodotids (c. 223 BCE).',
           '自狄奥多特一世脱离塞琉古（约前256年）起：巴克特拉之狄奥多特诸王，狄奥多特二世联帕提亚抗塞琉古二世，至欧西德莫斯一世推翻狄奥多特王族（约前223年）止。'),
         P(-223, -171, 'Euthydemid kingdom', '欧西德莫斯王朝',
           'From the accession of Euthydemus I (c. 223 BCE): the siege of Bactra by Antiochus III (208–206 BCE) and the treaty that recognised him, expansion into Sogdia and Ferghana, Demetrius I\'s invasion of India (c. 180 BCE), until Eucratides I seized power (c. 171 BCE).',
           '自欧西德莫斯一世即位（约前223年）起：安条克三世围巴克特拉（前208—前206年）及承认其王位之约，拓地粟特与费尔干纳，德米特里一世入侵印度（约前180年），至欧克拉提德一世夺位（约前171年）止。'),
         P(-171, -145, 'Eucratides the Great', '欧克拉提德大帝',
           'From the coup of Eucratides I (c. 171 BCE): wars with the Euthydemid kings of India, the twenty-stater gold coin, Eucratidia (Ai-Khanoum), losses to Parthia in the west, until his murder by his son (c. 145 BCE).',
           '自欧克拉提德一世政变（约前171年）起：与印度之欧西德莫斯诸王交战，二十斯塔特金币，欧克拉提底亚（阿伊哈努姆），西方失地于帕提亚，至为其子所弑（约前145年）止。'),
         P(-145, GB1, 'Last Greek kings of Bactria', '巴克特里亚末代希腊诸王',
           f'From the murder of Eucratides I (c. 145 BCE): the destruction of Ai-Khanoum, Plato, Eucratides II and Heliocles I in southern Bactria, Saka and Yuezhi invasions, until the Yuezhi overpowered Heliocles I (c. {-GB1} BCE).',
           f'自欧克拉提德一世被弑（约前145年）起：阿伊哈努姆被毁，柏拉图、欧克拉提德二世与赫利奥克勒斯一世据南巴克特里亚，塞人与月氏入侵，至月氏制服赫利奥克勒斯一世（约前{-GB1}年）止。')]
rp(GBK, GB_PH, src='enwiki;' + WHE)
KID_PH = [P(KS0, 390, 'Kidarite Bactria', '寄多罗之巴克特里亚',
            (f'From Kirada\'s mark on the Balkh coinage (c. {KS0})' if A1 else f'From Kidara\'s own coinage as Kushanshah (c. {KS0})')
            + ': the Kidarite kings in Bactria and Sogdia, Grumbates\' alliance with Shapur II and the siege of Amida (359), until Kidara crossed into Kapisa and Gandhara (c. 390).',
            (f'自基拉达之族徽见于巴尔赫钱币（约{KS0}年）起' if A1 else f'自寄多罗以贵霜王之号自铸钱币（约{KS0}年）起')
            + '：寄多罗诸王据巴克特里亚与粟特，格伦巴特斯与沙普尔二世结盟及阿米达之围（359年），至寄多罗越入迦毕试与犍陀罗（约390年）止。'),
          P(390, 467, 'Kidarites in Bactria and Gandhara', '据巴克特里亚与犍陀罗之寄多罗',
            'From the move into Kapisa and Gandhara (c. 390): rule from Bactria to the Punjab, Sasanian tribute until Yazdegerd II, Skandagupta\'s war with the Hūṇas (c. 455), until Peroz I took Balkh from Kunkhas (467).',
            '自进入迦毕试与犍陀罗（约390年）起：自巴克特里亚至旁遮普，萨珊纳贡至耶兹德格德二世，塞建陀笈多与匈那之战（约455年），至卑路斯一世自坤卡斯手中取巴尔赫（467年）止。')]
if A2:
    KID_PH.append(P(467, 477, 'Kidarite kingdom in Gandhara', '犍陀罗之寄多罗王国',
                    'From the loss of Balkh (467): the residual kingdom in Gandhara and Swat, its embassy to the Northern Wei (477), until the Alchons took Gandhara (c. 477).',
                    '自失巴尔赫（467年）起：犍陀罗与斯瓦特之残余王国，遣使北魏（477年），至阿尔洪人取犍陀罗（约477年）止。'))
rp(KID, KID_PH, src='enwiki;' + IR_KID)
rp(HEP, [P(440, 484, 'Rise of the Hephthalites', '嚈哒之兴',
           'From the first records (c. 440): the confederation in Tokharistan, the defeat of the Kidarites, Akhshunwar\'s help to Peroz I (458) and the wars against him, until Peroz fell at Herat (484).',
           '自首见记载（约440年）起：吐火罗斯坦之部落联盟，击败寄多罗，阿赫顺瓦尔助卑路斯一世（458年）及与之交战，至卑路斯败死于赫拉特（484年）止。'),
         P(484, 560, 'Hephthalite hegemony', '嚈哒霸权',
           'From the victory at Herat (484): Sasanian tribute, Bactria and Sogdia under Hephthalite taxes, the Tarim oases, Kavad I restored twice, embassies to the Liang (516, 520), until the Sasanians and Turks destroyed the empire at Gol-Zarriun (c. 560).',
           '自赫拉特之胜（484年）起：萨珊纳贡，巴克特里亚与粟特纳嚈哒之税，塔里木诸绿洲，两度扶立卡瓦德一世，遣使梁朝（516、520年），至萨珊与突厥于戈尔-扎里温灭其国（约560年）止。')], src='enwiki;' + UNIVIE)
for pid in NEW:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; zhwiki cross-check)
LEGACY = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEGACY3}
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert,
             start_precision=sp if s != '' else 'unknown', end_precision=ep if e != '' else ('unknown' if s != '' and sp != 'floruit' else ''),
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if sp == 'floruit' and e == '':
        f['end_precision'] = 'unknown'
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
BAS, KSH, KING, KWANG, MRD, KUN = 'title.basileus', 'title.kushanshah', 'title.king', 'title.king_wang', 'title.maharajadhiraja', 'title.kunmi'

# --- Greco-Bactrian kings (enwiki "List of Greco-Bactrian kings"; Iranica for Heliocles I)
LG = ('enwiki "Greco-Bactrian Kingdom" (List of Greco-Bactrian kings)', '英文维基“希腊-巴克特里亚王国”（王表）')
R(GBK, 'R002730', 'Diodotus I', '狄奥多特一世', -256, -239, BAS, alt_en='Diodotus Soter', alt_zh='救主狄奥多特', lst=LG,
  x_en='Seleucid satrap who seceded and took the royal title; the list gives 255–239 BCE, the infobox 256–235', x_zh='塞琉古总督，自立称王；王表作前255—前239年，信息框作前256—前235年')
R(GBK, 'R002731', 'Diodotus II', '狄奥多特二世', -239, -223, BAS, alt_en='Diodotus Theos', alt_zh='神王狄奥多特', lst=LG, x_en='allied with Arsaces of Parthia; overthrown by Euthydemus (legacy end 224 corrected to the list)', x_zh='与帕提亚之阿尔沙克结盟；为欧西德莫斯所推翻（旧终年224年按王表改正）')
R(GBK, 'R002732', 'Euthydemus I', '欧西德莫斯一世', -223, -200, BAS, alt_en='Euthydemus Theos', alt_zh='神王欧西德莫斯', lst=LG,
  x_en='the list gives 230–200 BCE; reign counted from the fall of Diodotus II (c. 223); withstood Antiochus III at Bactra (208–206)', x_zh='王表作前230—前200年；自狄奥多特二世倒台（约前223年）起算；于巴克特拉抵御安条克三世（前208—前206年）')
R(GBK, 'R002733', 'Demetrius I', '德米特里一世', -200, -180, BAS, alt_en='Demetrius Anicetus', alt_zh='不败者德米特里', lst=LG, x_en='invaded India c. 180 BCE; also an Indo-Greek king (P00125); legacy end 185 corrected', x_zh='约前180年入侵印度；亦为印度-希腊王（P00125）；旧终年185年已改正')
R(GBK, 'R002734', 'Euthydemus II', '欧西德莫斯二世', -185, -180, BAS, lst=LG)
R(GBK, 'R002735', 'Antimachus I', '安提马科斯一世', -180, -170, BAS, alt_en='Antimachus Theos', alt_zh='神王安提马科斯', lst=LG, x_en='ruled in Bactria while Apollodotus I ruled south of the Hindu Kush; probably dethroned by Eucratides (legacy start 185 corrected)', x_zh='据巴克特里亚，时阿波罗多托斯一世据兴都库什以南；或为欧克拉提德所废（旧始年185年已改正）')
R(GBK, 'R002736', 'Eucratides I', '欧克拉提德一世', -171, -145, BAS, alt_en='Eucratides the Great', alt_zh='欧克拉提德大帝', lst=LG, x_en='seized power by a coup; killed by his son', x_zh='政变夺位；为其子所弑')
R(GBK, 'R002738', 'Plato', '柏拉图', -145, -140, BAS, alt_en='Plato Epiphanes', alt_zh='显神柏拉图', lst=LG, x_en='probably a brother of Eucratides I, in southern Bactria', x_zh='或为欧克拉提德一世之弟，据南巴克特里亚')
R(GBK, 'R002737', 'Eucratides II', '欧克拉提德二世', -145, -140, BAS, alt_en='Eucratides Soter', alt_zh='救主欧克拉提德', lst=LG, x_en='in southern Bactria', x_zh='据南巴克特里亚')
R(GBK, 'R002739', 'Heliocles I', '赫利奥克勒斯一世', -145, GB1, BAS, alt_en='Heliocles Dikaios', alt_zh='正义者赫利奥克勒斯', lst=('enwiki "Heliocles I"; Iranica', '英文维基“赫利奥克勒斯一世”；伊朗百科'), src='enwiki;' + IR_HEL,
  x_en=('the last Greek king in Bactria, c. 145–130 BCE (Iranica; the list 140–130); overpowered by the Yuezhi' if A7 else 'the last Greek king in Bactria; end kept at c. 120 BCE with the span (S177 D7 b; Iranica c. 145–130)'),
  x_zh=('巴克特里亚末代希腊王，约前145—前130年（伊朗百科；王表前140—前130年）；为月氏所制服' if A7 else '巴克特里亚末代希腊王；终年随时段定为约前120年（S177 D7 b；伊朗百科约前145—前130年）'))
# Pantaleon, Agathocles, Apollodotus I and Demetrius II of the enwiki list ruled south of the Hindu Kush and are Indo-Greek kings (P00125): not added.

# --- Kidarites (enwiki "Kidarites" table after Cribb and Donovan 2014; Iranica)
LK = ('enwiki "Kidarites" (Main Kidarite rulers, after Cribb and Donovan 2014)', '英文维基“寄多罗”（主要君主，据克里布与多诺万2014年）')
if A1:
    R(KID, None, 'Yosada', '约萨达', 335, '', KSH, sp='floruit', cert='disputed', lst=LK, x_en='earliest name in the Kidarite sequence (coins, c. 335)', x_zh='寄多罗王系中最早之名（钱币，约335年）')
    R(KID, 'R003584', 'Kirada', '基拉达', 335, 345, KSH, cert='disputed', lst=LK, x_en='his tamga on the Balkh coinage of the Kushano-Sasanian Varahran (legacy 320–345 corrected)', x_zh='其族徽见于贵霜-萨珊王瓦拉赫兰之巴尔赫钱币（旧作320—345年，已改正）')
    R(KID, 'R003585', 'Peroz', '佩罗兹', 345, 350, KSH, cert='disputed', alt_en='Piroz', alt_zh='皮罗兹', lst=LK, x_en='ram horns added to Varahran\'s effigy; Gandharan "Gadahara" coins (legacy 345–360 corrected)', x_zh='于瓦拉赫兰像上加羊角；犍陀罗“伽陀诃罗”钱币（旧作345—360年，已改正）')
else:
    DEL('R003584', 'S177 D1 b: Kirada\'s years (c. 335–345) fall before the start (c. 360); he is named in the nominal start')
    DEL('R003585', 'S177 D1 b: Peroz\'s years (c. 345–350) fall before the start (c. 360)')
R(KID, 'R003586', 'Kidara', '寄多罗', 350 if A1 else 360, 390, KSH, cert='disputed', alt_en='Kidara I', alt_zh='寄多罗一世', lst=LK,
  x_en='eponym of the dynasty; struck coins in his own name as Kushanshah by 365; crossed into Kapisa and Gandhara (Wei shu: Jiduoluo)' + ('' if A1 else '; reign counted from the start (enwiki c. 350)'),
  x_zh='王朝以其名；至365年以贵霜王之号自铸钱币；越入迦毕试与犍陀罗（《魏书》：寄多罗）' + ('' if A1 else '；在位自政权之始起算（英文维基作约350年）'))
if A1:   # under D1 b his floruit (359) falls before the start (c. 360)
    R(KID, None, 'Grumbates', '格伦巴特斯', 359, '', 'title.king', sp='floruit', cert='disputed', lst=LK,
      x_en='"king of the Chionitae" with Shapur II at Amida (Ammianus Marcellinus); probably a Kidarite', x_zh='与沙普尔二世同在阿米达之“匈尼特人之王”（阿米阿努斯·马塞利努斯）；或为寄多罗王')
R(KID, None, 'Buddhatala', '佛陀多罗', 370, '', KSH, sp='floruit', cert='disputed', lst=LK, x_en='Brahmi coin legend in Gandhara', x_zh='犍陀罗钱币之婆罗米文铭')
R(KID, None, 'Piro', '皮罗', 390, '', KSH, sp='floruit', cert='disputed', lst=LK, x_en='coins, 388/400', x_zh='钱币，388/400年')
R(KID, 'R003587', 'Varhran', '瓦拉赫兰', 425, '', KSH, sp='floruit', cert='disputed', alt_en='Varhran I', alt_zh='瓦拉赫兰一世', lst=LK, x_en='fl. c. 425 (legacy 420–440 has no source; the table calls him Varhran II)', x_zh='约425年在位（旧作420—440年无出处；王表称瓦拉赫兰二世）')
R(KID, None, 'Goboziko', '戈博齐科', 450, '', KSH, sp='floruit', cert='disputed', lst=LK)
R(KID, None, 'Salanavira', '萨拉纳维拉', 455, '', KSH, sp='floruit', cert='disputed', lst=LK, x_en='"mid 400s" (coins)', x_zh='“5世纪中叶”（钱币）')
R(KID, 'R003588', 'Kunkhas', '坤卡斯', 464, 467, KSH, sp='floruit', ep='exact', cert='disputed', alt_en='Kungas', alt_zh='昆加斯', lst=('enwiki "Kidarites" (Priscus)', '英文维基“寄多罗”（普里斯库斯）'),
  x_en='declared war on Peroz I (c. 464), maimed his military experts and lost Balkh (467); the table\'s undated "Kungas"', x_zh='向卑路斯一世宣战（约464年），残害其军事教官，失巴尔赫（467年）；王表中无年代之“昆加斯”')
# Vinayaditya and Kandik (late 5th – early 6th century) ruled small successor kingdoms in Kashmir: not this polity.

# --- Hephthalites (enwiki "Hephthalites" (Hephthalite rulers); no king-list survives)
LH = ('enwiki "Hephthalites" (Hephthalite rulers)', '英文维基“嚈哒”（君主）')
R(HEP, 'R004148', 'Akhshunwar', '阿赫顺瓦尔', 458, 484, KING, sp='floruit', cert='disputed', alt_en='Khushnavaz', alt_zh='胡什纳瓦兹', lst=LH, src='enwiki;' + UNIVIE,
  x_en='helped Peroz I to the throne (458) and defeated him (474, 484); Khushnavaz in the Shahnameh; the title \'xs\'wnd\'r "power-holder"; legacy 458–496 has no source', x_zh='助卑路斯一世登位（458年）并败之（474、484年）；《列王纪》作胡什纳瓦兹；称号意为“掌权者”；旧作458—496年无出处')
R(HEP, None, 'Kun-khi', '昆基', 484, '', KING, sp='floruit', cert='disputed', lst=LH, x_en='named in enwiki as the king at the battle of Herat (484), whose queen was Peroz\'s captive daughter; other accounts give Akhshunwar', x_zh='英文维基称其为赫拉特之战（484年）时之王，娶卑路斯被俘之女；他说作阿赫顺瓦尔')
R(HEP, None, 'Yandai Yilituo', '厌带夷栗陁', 516, '', KING, sp='floruit', cert='probable', lst=('enwiki "Hephthalites"; Liang Zhigongtu', '英文维基“嚈哒”；《梁职贡图》'), x_en='sent the envoy Puduoda to the Liang (516)', x_zh='遣使蒲多达至梁（516年）')
R(HEP, 'R004149', 'Ghadfar', '加特法尔', '', 560, KING, ep='circa', cert='probable', alt_en='Gatfar', alt_zh='加特法尔', lst=LH,
  x_en='defeated by the Sasanians and Turks at Gol-Zarriun (c. 560) and fled to Persia (legacy start 560 removed: reign start unknown)', x_zh='于戈尔-扎里温为萨珊与突厥所败（约560年），奔波斯（旧始年560年删去：即位年不详）')
# Hwade-gang (Rob documents, undated) and Faghanish (king set up by the Turks after 560) are not stored.

# --- Alchon kings (enwiki "Alchon Huns" (Rulers); Iranica "Huns")
LA = ('enwiki "Alchon Huns" (Rulers)', '英文维基“阿尔洪匈人”（君主）')
R(ALC, None, 'Khingila', '金吉拉', 430, 490, KING, cert='disputed', alt_en='Khingila I', alt_zh='金吉拉一世', lst=LA, x_en='first king named on the coins (χιγγιλο); took the Hindu Kush routes from the Kidarites; Shengil, "King of India", in the Shahnameh', x_zh='首位见于钱币之王（χιγγιλο）；自寄多罗手中夺兴都库什通道；《列王纪》称“印度之王”生吉尔')
R(ALC, None, 'Mehama', '梅哈马', 461, 493, KING, cert='disputed', lst=LA, x_en='"King of the people of Kadag", governor for Peroz I (letter of 462–463), later autonomous', x_zh='“卡达格人之王”，卑路斯一世之总督（462—463年书信），后自主')
R(ALC, None, 'Javukha', '贾乌卡', 492, '', KING, sp='floruit', cert='disputed', alt_en='Zabocho', alt_zh='扎博乔', lst=LA, x_en='donor in the Talagan copper scroll (492/493)', x_zh='塔拉甘铜卷之施主（492/493年）')
R(ALC, None, 'Lakhana Udayaditya', '拉卡纳·乌达亚迭多', 490, '', KING, sp='floruit', cert='disputed', lst=LA, x_en='"c. 490s" (coins)', x_zh='“约490年代”（钱币）')
R(ALC, None, 'Toramana', '头罗曼', 490, 515, MRD, cert='disputed', lst=LA, x_en='"Mahārājādhirāja" in the Eran boar inscription; defeated at Eran by Bhanugupta (510)', x_zh='埃兰野猪像铭文称“大王中王”；于埃兰为婆奴笈多所败（510年）')
R(ALC, None, 'Mihirakula', '摩酰逻矩罗', 515, 540, MRD, cert='disputed', lst=('enwiki "Alchon Huns", "Mihirakula"; Iranica "Huns"', '英文维基“阿尔洪匈人”“摩酰逻矩罗”；伊朗百科“匈人”'), src='enwiki;' + IR_HUN,
  x_en='capital at Sagala; defeated by Yashodharman (528); re-established himself in Kashmir until about 540 (Iranica)', x_zh='都奢羯罗；为耶输达曼所败（528年）；复据克什米尔至约540年（伊朗百科）')
if A3:
    R(ALC, None, 'Toramana II', '头罗曼二世', 530, 570, KING, cert='disputed', lst=LA, x_en='led the Alchons back to Kabulistan, where his coins merge with the Nezak type', x_zh='率阿尔洪人退回喀布尔斯坦，其钱币与奈扎克式合流')
    R(ALC, None, 'Pravarasena', '钵罗婆罗犀那', 530, 590, KING, cert='disputed', alt_en='Sri Pravarasena', alt_zh='室利钵罗婆罗犀那', lst=LA, x_en='thought to be a son of Toramana; founded Pravarapura (Srinagar) (Rājataraṅgiṇī)', x_zh='或为头罗曼之子；营钵罗婆罗补罗（斯利那加）（《王河》）')
    R(ALC, None, 'Gokarna', '瞿迦那', 570, 590, KING, cert='disputed', lst=LA, x_en='a Shaiva king (Rājataraṅgiṇī); the list\'s dates overlap Pravarasena\'s', x_zh='湿婆派国王（《王河》）；王表年代与钵罗婆罗犀那重叠')
    R(ALC, None, 'Narendraditya Khinkhila', '那连陀罗迭多·金吉拉', 590, '', KING, cert='disputed', alt_en='Khingila Narendraditya', alt_zh='金吉拉·那连陀罗迭多', lst=('enwiki "Alchon Huns"; Iranica "Huns"', '英文维基“阿尔洪匈人”；伊朗百科“匈人”'), src='enwiki;' + IR_HUN,
      x_en='son of Gokarna; coins (the list gives 590–630; his son ruled to c. 625 in the text)', x_zh='瞿迦那之子；有钱币（王表作590—630年；正文以其子在位至约625年）')
    R(ALC, None, 'Yudhishthira', '坚战', '', 625, KING, ep='circa', cert='disputed', lst=LA,
      x_en='the last Alchon king; ruled 40 years in the Rājataraṅgiṇī and was dethroned by Pratapaditya of the Karkota house (c. 625; the list\'s 630–670 is not used)', x_zh='末代阿尔洪王；《王河》载其在位四十年，为迦尔柯陀王族之钵罗多波迭多所废（约625年；不取王表之630—670年）')

# --- Wusun kunmi (Han shu ch. 96 via zhwiki "乌孙" and enwiki "Wusun"; enwiki "Princess Xijun")
LW = ('zhwiki "乌孙"; enwiki "Wusun"', '中文维基“乌孙”；英文维基“乌孙”')
R(WUS, None, 'Liejiaomi', '猎骄靡', WS0, -104, KUN, cert='probable', lst=LW, src='enwiki;zhwiki',
  x_en='son of Nandoumi; refounded the state in the Ili valley; married Princess Xijun (105 BCE) and died soon after (enwiki "Princess Xijun")', x_zh='难兜靡之子；复国于伊犁河谷；娶细君公主（前105年），不久卒（英文维基“细君公主”）')
R(WUS, None, 'Junxumi', '军须靡', -104, '', KUN, cert='probable', alt_en='Cenzou', alt_zh='岑陬', lst=LW, src='enwiki;zhwiki', x_en='grandson of Liejiaomi; married Xijun and then Jieyou', x_zh='猎骄靡之孙；先后娶细君、解忧公主')
R(WUS, None, 'Wengguimi', '翁归靡', '', -60, KUN, ep='exact', cert='probable', alt_en='Fei Wang', alt_zh='肥王', lst=LW, src='enwiki;zhwiki', x_en='cousin and successor of Junxumi; led 50,000 horsemen against the Xiongnu (71 BCE); died 60 BCE', x_zh='军须靡之从弟与继位者；率骑五万击匈奴（前71年）；前60年卒')
R(WUS, None, 'Nimi', '泥靡', -60, -53, KUN, sp='exact', ep='exact', cert='probable', alt_en='Kuang Wang', alt_zh='狂王', lst=LW, src='enwiki;zhwiki', x_en='son of Junxumi; killed by Wujiutu (53 BCE)', x_zh='军须靡之子；为乌就屠所杀（前53年）')
if A5:
    R(WUS, None, 'Yuanguimi', '元贵靡', -53, '', KUN, sp='exact', cert='probable', lst=LW, src='enwiki;zhwiki', x_en='Greater kunmi, son of Wengguimi and Princess Jieyou; Han seal (53 BCE)', x_zh='大昆弥，翁归靡与解忧公主之子；受汉印绶（前53年）')
    R(WUS, None, 'Wujiutu', '乌就屠', -53, '', KUN, sp='exact', cert='probable', lst=LW, src='enwiki;zhwiki', x_en='Lesser kunmi, son of Wengguimi by a Xiongnu wife; Han seal (53 BCE)', x_zh='小昆弥，翁归靡与匈奴妻所生；受汉印绶（前53年）')
    R(WUS, None, 'Cilimi', '雌栗靡', '', -17, KUN, cert='probable', lst=LW, src='enwiki;zhwiki', x_en='Greater kunmi, killed by the Lesser kunmi Mozhenjiang (end of the Hongjia era, 17 BCE)', x_zh='大昆弥，为小昆弥末振将所刺杀（鸿嘉末，前17年）')
    R(WUS, None, 'Yizhimi', '伊秩靡', -17, '', KUN, cert='probable', lst=LW, src='enwiki;zhwiki', x_en='Greater kunmi, uncle of Cilimi, installed with Han support', x_zh='大昆弥，雌栗靡之叔父，汉扶立之')
    R(WUS, None, 'Mozhenjiang', '末振将', '', -16, KUN, cert='probable', lst=LW, src='enwiki;zhwiki', x_en='Lesser kunmi; killed by Yizhimi\'s men soon after Cilimi\'s murder', x_zh='小昆弥；刺杀雌栗靡后不久为伊秩靡部下所杀')
# Nandoumi (before the refoundation) and Xingmi (no dated bound) are not stored.

# --- Kangju, Dayuan
R(KAN, None, 'Nabi', '那鼻', 270, '', KWANG, sp='floruit', cert='probable', lst=('zhwiki "康居" (Tongdian)', '中文维基“康居”（《通典》）'), src='zhwiki',
  x_en='sent envoys to the Jin in the Taishi era (265–274)', x_zh='泰始中遣使朝晋（265—274年）')
LD = ('zhwiki "大宛" (list of kings; Shiji, Han shu, Hou Hanshu, Jin shu)', '中文维基“大宛”（国王列表；《史记》《汉书》《后汉书》《晋书》）')
R(DAY, None, 'Wugua', '毋寡', '', -101, KWANG, ep='exact', cert='probable', alt_en='Mugua', alt_zh='母寡', lst=LD, src='zhwiki;enwiki', x_en='refused the Han horses and killed the envoys; killed by his nobles during the siege (101 BCE)', x_zh='拒汉求马并杀汉使；围城时为贵族所杀（前101年）')
R(DAY, None, 'Chanfeng', '蝉封', -100, '', KWANG, cert='probable', lst=LD, src='zhwiki', x_en='brother of Wugua, raised by the nobles after they killed the Han nominee Meicai; sent a hostage son and two horses a year', x_zh='毋寡之弟，贵族杀汉所立之昧蔡后立之；遣子入质，岁献天马二匹')
R(DAY, None, 'Yanliu', '延留', '', 55, KWANG, cert='disputed', lst=LD, src='zhwiki', x_en='submitted to Xian of Yarkand, who replaced him with Qiaosaiti (c. 55)', x_zh='降莎车王贤，贤以桥塞提代之（约55年）')
R(DAY, None, 'Yanliu', '延留', 56, 65, KWANG, cert='disputed', lst=LD, src='zhwiki', x_en='restored after Kangju drove out Qiaosaiti; second reign', x_zh='康居逐桥塞提后复位；第二次在位')
R(DAY, None, 'Lanyu', '蓝庾', 285, 315, KWANG, sp='floruit', cert='disputed', lst=LD, src='zhwiki', x_en='sent blood-sweating horses to Emperor Wu of Jin (285); end from the zhwiki list', x_zh='献汗血马于晋武帝（285年）；终年据中文维基列表')
R(DAY, None, 'Mozhi', '摩之', 315, 330, KWANG, cert='disputed', lst=LD, src='zhwiki', x_en='son of Lanyu; sent envoys to the Jin; dates from the zhwiki list (to 331)', x_zh='蓝庾之子；遣使朝晋；年代据中文维基列表（至331年）')
# Meicai (101–100 BCE, a noble outside the house chosen by the Han army) and Qiaosaiti (c. 55, the nephew of Xian of Yarkand) fail V1 and are not stored.
LEFT = sorted(LEGACY - USED)
assert not LEFT, LEFT

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY3:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='circa', ep='circa'):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=ep).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def span_of(pid):
    s = d.spans(pid)
    return int(s[0]['start']), int(s[-1]['end'])
ABS, TRIB = 'gov.mon.absolute', 'gov.confed.tribal'
# Greco-Bactrian Kingdom
s0, e0 = span_of(GBK)
att(GBK, 'government_type', ABS, '', s0, e0, nen='Hellenistic kingship (basileus) with satrapies and Greek cities', nzh='希腊化王权（巴西琉斯），设行省与希腊城市')
att(GBK, 'capital', 'place.bactra', 'seat', s0, e0, nen='Bactra (Balkh)', nzh='巴克特拉（巴尔赫）')
att(GBK, 'capital', 'place.ai_khanoum', 'secondary', -171, -145, 'false', 'Ai-Khanoum, probably Eucratidia, a royal city of Eucratides I', '阿伊哈努姆，或即欧克拉提底亚，欧克拉提德一世之王城', cert='disputed')
att(GBK, 'religion', 'rel.ancient_greek_polytheism', 'official', s0, e0, nen='Greek cults of the court and cities (Zeus, Heracles on the coins), beside Zoroastrian and Buddhist practice', nzh='宫廷与城市之希腊崇拜（钱币上之宙斯、赫拉克勒斯），与祆教、佛教并存')
att(GBK, 'language', 'lang.ancient_greek', 'official', s0, e0, nen='Greek of the coins and inscriptions (Ai-Khanoum)', nzh='钱币与铭文（阿伊哈努姆）所用希腊语')
att(GBK, 'language', 'lang.bactrian', 'majority', s0, e0, 'false', 'Spoken by the Bactrian population, not yet written', '巴克特里亚居民之口语，尚未书写', cert='disputed')
att(GBK, 'ethnic_group', 'eth.greek', 'ruling', s0, e0, nen='Greek and Macedonian settlers and kings', nzh='希腊与马其顿移民及诸王')
# Kidarites
s0, e0 = span_of(KID)
att(KID, 'government_type', ABS, '', s0, e0, nen='Kings styled Kushanshah with an efficient tax administration (seals, bullae)', nzh='称贵霜王之君主，税政有效（印章、封泥）')
att(KID, 'capital', 'place.bactra', 'seat', s0, 467, nen='Balkh (Balaam of Priscus, probably); Samarkand also named as a seat', nzh='巴尔赫（普里斯库斯之“巴拉姆”，或是）；撒马尔罕亦有称为治所者', cert='disputed', ep='')
if A2:
    att(KID, 'capital', 'place.purushapura', 'seat', 467, 477, 'false', 'Peshawar (Fulousha), where Kidara left his son (Wei shu)', '富楼沙（白沙瓦），寄多罗留其子治之（《魏书》）', cert='disputed', sp='')
att(KID, 'religion', 'rel.zoroastrianism', 'official', s0, e0, nen='Fire altars and attendants on the royal coinage; Buddhism flourished in Gandhara (Faxian, c. 400)', nzh='王家钱币之火坛与侍者；犍陀罗佛教兴盛（法显，约400年）', cert='disputed')
att(KID, 'language', 'lang.bactrian', 'official', s0, e0, nen='Bactrian coin and seal legends; Brahmi in Gandhara', nzh='巴克特里亚文钱币与印章铭文；犍陀罗用婆罗米文')
att(KID, 'ethnic_group', 'eth.huna', 'ruling', s0, e0, nen='The Kidara Huns (Chionites, "Red Huns")', nzh='寄多罗匈人（匈尼特人，“红匈”）')
# Hephthalites
att(HEP, 'government_type', TRIB, '', 440, 560, nen='A tribal confederation of nomads and towns under a king (yabghu of the Hephthalites), with local rulers bound by alliance', nzh='游牧与城镇之部落联盟，奉一王（嚈哒叶护），地方统治者以盟约相属')
att(HEP, 'capital', 'place.kunduz', 'seat', 440, 560, nen='Probably Kunduz (War-Walīz of al-Biruni)', nzh='或在昆都士（比鲁尼之瓦尔瓦利兹）', cert='disputed')
att(HEP, 'capital', 'place.bactra', 'secondary', 484, 560, 'false', 'Balkh, where the Hephthalites struck their coins', '巴尔赫，嚈哒于此铸币', cert='disputed', sp='')
att(HEP, 'religion', 'rel.manichaeism', 'official', 440, 560, nen='The enwiki infobox lists Manichaeism, Zoroastrianism and Nestorian Christianity; the elite\'s cult is uncertain', nzh='英文维基信息框列摩尼教、祆教与景教；上层信仰不明', cert='disputed')
att(HEP, 'language', 'lang.bactrian', 'official', 440, 560, nen='Bactrian of the coins, seals and the Rob documents', nzh='钱币、印章与罗布文书所用巴克特里亚语')
att(HEP, 'ethnic_group', 'eth.hephthalite', 'ruling', 440, 560)
# Alchon Huns
att(ALC, 'government_type', ABS, '', 385, AL1, nen='Kings (šao, later mahārājādhirāja in India) over Huna chiefs', nzh='诸王（沙，后在印度称大王中王）统领匈那诸首领')
att(ALC, 'capital', 'place.kabul', 'seat', 385, 500, nen='Kabulistan and Kapisa, with the old Sasanian mints', nzh='喀布尔斯坦与迦毕试，据旧萨珊铸币场', cert='disputed', ep='')
att(ALC, 'capital', 'place.sagala', 'seat', 500, 530, 'false', 'Sagala (Sialkot), Mihirakula\'s capital', '奢羯罗（锡亚尔科特），摩酰逻矩罗之都', sp='', ep='')
att(ALC, 'capital', 'place.srinagar', 'seat', 530, AL1, 'false', 'Kashmir; Pravarapura (Srinagar) founded by Pravarasena' if A3 else 'Kashmir', '克什米尔；钵罗婆罗犀那营钵罗婆罗补罗（斯利那加）' if A3 else '克什米尔', cert='disputed', sp='')
att(ALC, 'religion', 'rel.buddhism', 'official', 385, 500, nen='Alchon kings donors to a stupa in the Talagan copper scroll (492/493)', nzh='塔拉甘铜卷载阿尔洪诸王施建佛塔（492/493年）', cert='disputed', ep='')
att(ALC, 'religion', 'rel.hinduism', 'official', 500, AL1, 'false', 'Sun cult, Vaishnavism and Shaivism (Mihirakula a Shaiva, persecuting Buddhism)', '太阳崇拜、毗湿奴派与湿婆派（摩酰逻矩罗奉湿婆，迫害佛教）', cert='disputed', sp='')
att(ALC, 'language', 'lang.bactrian', 'official', 385, 500, nen='Bactrian coin legends (αλχονο)', nzh='巴克特里亚文钱币铭文（αλχονο）', ep='')
att(ALC, 'language', 'lang.sanskrit', 'official', 500, AL1, 'false', 'Sanskrit inscriptions (Eran, Gwalior) and Brahmi coin legends', '梵文铭文（埃兰、瓜廖尔）与婆罗米文钱币铭文', sp='')
att(ALC, 'ethnic_group', 'eth.huna', 'ruling', 385, AL1, nen='The Alchon Hūṇas', nzh='阿尔洪匈那')
# Gonur Depe (tier C: seat only, as the other centre-states)
att(GON, 'capital', 'place.gonur_depe', 'seat', -2300, -1700, sp='century', ep='century', src='enwiki;' + GONUR_S)
# Yuezhi
att(YUE, 'government_type', TRIB, '', -220, 30, nen='A king over the Yuezhi tribes; in Bactria five xihou (yabghus) under the king at Jianshi', nzh='月氏诸部奉一王；在大夏设五翕侯，统于监氏城之王')
att(YUE, 'capital', 'place.itinerant', 'seat', -220, -130, nen='The king\'s court moved with the herds (a "moving state", Shiji)', nzh='王庭随畜移徙（“行国”，《史记》）', ep='')
att(YUE, 'capital', 'place.bactra', 'seat', -130, 30, 'false', 'Jianshi (Lanshi in the Hou Hanshu), usually identified with Bactra; first the court north of the Oxus', '监氏城（《后汉书》作蓝氏城），一般比定为巴克特拉；初立王庭于妫水北', cert='disputed', sp='')
att(YUE, 'ethnic_group', 'eth.yuezhi', 'ruling', -220, 30)
# Wusun
for i, (s, e) in enumerate([(WS0, 437)] if A5 else [(WS0, -53), (23, 437)]):
    pr = 'true' if i == 0 else 'false'
    att(WUS, 'government_type', TRIB, '', s, e, pr, 'The kunmi with the great lu (commander), xihou and great officers; from 53 BCE a Greater and a Lesser kunmi', '昆弥之下有大禄、翕侯与大吏；前53年起分大小昆弥')
    att(WUS, 'capital', 'place.chigu', 'seat', s, e, pr, 'Chigu, the walled royal court by Issyk-Kul', '赤谷城，伊塞克湖畔之王庭')
    att(WUS, 'ethnic_group', 'eth.wusun', 'ruling', s, e, pr)
# Kangju
att(KAN, 'government_type', TRIB, '', -130, 270, nen='A king over five lesser kings ruling the Sogdian towns (Han shu)', nzh='国王统五小王，分治粟特诸城（《汉书》）')
att(KAN, 'capital', 'place.beitian', 'seat', -130, 270, nen='Beitian, the summer seat (Han shu); the king wintered by the Syr Darya', nzh='卑阗城，夏都（《汉书》）；冬居锡尔河畔', cert='disputed')
att(KAN, 'language', 'lang.sogdian', 'official', -130, 270, nen='Sogdian inscriptions of Kultobe (Sims-Williams) and Kangju coins', nzh='库尔托别之粟特文铭文（辛威廉）与康居钱币', cert='disputed')
att(KAN, 'ethnic_group', 'eth.kangju', 'ruling', -130, 270)
# Dayuan
att(DAY, 'government_type', ABS, '', -130, 330, nen='A king with a viceroy and an assistant king; noble councils killed and chose kings (101 BCE)', nzh='国王之下置副王、辅国王；贵族会议曾杀王立王（前101年）')
att(DAY, 'capital', 'place.guishan', 'seat', -130, 330, nen='Guishan (Ershi in the Shiji)', nzh='贵山城（《史记》作贰师城）', cert='disputed')
att(DAY, 'ethnic_group', 'eth.saka', 'ruling', -130, 330, nen='Probably a Saka ruling class over the settled Ferghana population', nzh='统治阶层或为塞人，治费尔干纳定居居民', cert='disputed')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
GIS = ('gis', CLIO, 'probable')
def MZ(a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    return (a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh)
EST = ('estimate', W, 'disputed')
MEAS = {
    GBK: [MZ(488.96, -235, *GIS, 2.5, -235, *EST, 'Area: Cliopatria polygon 239–226 BCE. Population: estimate (order of magnitude; the oases of Bactria and Margiana).', '面积：Cliopatria前239—前226年多边形。人口：估计（数量级；巴克特里亚与马尔吉阿纳诸绿洲）。'),
          MZ(685.14, -190, *GIS, 2.6, -190, *EST, 'Area: Cliopatria polygon 203–171 BCE (with Sogdia and Ferghana). Population: estimate (order of magnitude).', '面积：Cliopatria前203—前171年多边形（含粟特与费尔干纳）。人口：估计（数量级）。'),
          MZ(1364.11, -168, *GIS, 4, -168, *EST, 'Area: Cliopatria polygon 170–165 BCE, the peak under Eucratides (the enwiki infobox has 2.5 million km² for 184 BCE). Population: estimate (order of magnitude).', '面积：Cliopatria前170—前165年多边形，欧克拉提德时之极盛（英文维基信息框载前184年250万平方公里）。人口：估计（数量级）。'),
          MZ(1099.13, -140, *GIS, 2.6, -140, *EST, 'Area: Cliopatria polygon 144–127 BCE (larger than the kingdom then held). Population: estimate (order of magnitude).', '面积：Cliopatria前144—前127年多边形（大于当时实控）。人口：估计（数量级）。')],
    KID: [MZ(426.19, 370, *GIS, 1, 370, *EST, 'Area: Cliopatria polygon 358–386. Population: estimate (order of magnitude).', '面积：Cliopatria 358—386年多边形。人口：估计（数量级）。'),
          MZ(961.56, 420, *GIS, 2.5, 420, *EST, 'Area: Cliopatria polygon 402–442 (Bactria to the Punjab). Population: estimate (order of magnitude, with Gandhara).', '面积：Cliopatria 402—442年多边形（巴克特里亚至旁遮普）。人口：估计（数量级，含犍陀罗）。')]
         + ([MZ(60, 470, 'estimate', W, 'disputed', 1.1, 470, *EST, 'Area: estimate for Gandhara and Swat (no polygon after 450). Population: estimate (order of magnitude).', '面积：犍陀罗与斯瓦特之估计（450年后无多边形）。人口：估计（数量级）。')] if A2 else []),
    HEP: [MZ(1097.84, 470, *GIS, 2, 470, *EST, 'Area: Cliopatria polygon 451–489. Population: estimate (order of magnitude).', '面积：Cliopatria 451—489年多边形。人口：估计（数量级）。'),
          MZ(3300.43, 500, *GIS, 5, 500, *EST, 'Area: Cliopatria polygon 490–522 (Tokharistan, Sogdia and the Tarim basin). Population: estimate (order of magnitude).', '面积：Cliopatria 490—522年多边形（吐火罗斯坦、粟特与塔里木盆地）。人口：估计（数量级）。')],
    ALC: [MZ(145, 420, 'estimate', W, 'disputed', 1.4, 420, *EST, 'Area: estimate for Kabulistan and Kapisa (no Cliopatria polygon). Population: estimate (order of magnitude).', '面积：喀布尔斯坦与迦毕试之估计（Cliopatria无多边形）。人口：估计（数量级）。'),
          MZ(300, 480, 'estimate', W, 'disputed', 4, 480, *EST, 'Area: estimate for Kabulistan, Gandhara and the Punjab. Population: estimate (order of magnitude).', '面积：喀布尔斯坦、犍陀罗与旁遮普之估计。人口：估计（数量级）。'),
          MZ(800, 515, 'estimate', W, 'disputed', 8, 515, *EST, 'Area: estimate with the Punjab, Rajasthan and Malwa at the peak (the inscriptions\' find spots). Population: estimate (order of magnitude).', '面积：极盛时含旁遮普、拉贾斯坦与马尔瓦之估计（据铭文出土地）。人口：估计（数量级）。'),
          MZ(120 if A3 else 190, 560 if A3 else 535, 'estimate', W, 'disputed', 1.6 if A3 else 2.5, 560 if A3 else 535, *EST,
             'Area: estimate for Kashmir and Gandhara. Population: estimate (order of magnitude).', '面积：克什米尔与犍陀罗之估计。人口：估计（数量级）。')],
    GON: [MZ(9.5, -2000, 'estimate', W, 'disputed', 0.045, -2000, *EST, 'Area: estimate for the Bronze Age oasis of the Murghab delta (order of magnitude). Population: estimate (order of magnitude; Gonur about 55 ha with satellite villages).', '面积：穆尔加布河三角洲青铜时代绿洲之估计（数量级）。人口：估计（数量级；戈努尔约55公顷，另有卫星村落）。')],
    YUE: [MZ(900.2, -190, *GIS, 0.5, -190, *EST, 'Area: Cliopatria polygon 203–171 BCE (the steppe range of the Hexi Yuezhi). Population: estimate (100,000–200,000 archers in the Shiji).', '面积：Cliopatria前203—前171年多边形（河西月氏之草原范围）。人口：估计（《史记》载控弦一二十万）。'),
          MZ(233.96, -140, *GIS, 0.35, -140, *EST, 'Area: Cliopatria polygon 144–127 BCE. Population: estimate (order of magnitude).', '面积：Cliopatria前144—前127年多边形。人口：估计（数量级）。'),
          MZ(460.8, -100, *GIS, 0.4, -50, 'published', 'zhwiki', 'probable', 'Area: Cliopatria polygon 110–92 BCE (Bactria). Population: 400,000 people in 100,000 households (Han shu ch. 96; the subject Bactrian population not counted).', '面积：Cliopatria前110—前92年多边形（大夏）。人口：户十万、口四十万（《汉书》卷九十六；未计所役属之大夏居民）。')],
    WUS: [MZ(205.7, -60, *GIS, 0.63, -115, 'published', 'zhwiki', 'probable', 'Area: Cliopatria polygon 66–51 BCE. Population: 630,000 people in 120,000 households, 188,800 soldiers (Zhang Qian\'s estimate as given in the Han shu).', '面积：Cliopatria前66—前51年多边形。人口：户十二万、口六十三万、胜兵十八万八千八百（《汉书》所载张骞之估计）。')]
         + ([MZ(194.52, -20, *GIS, 0.63, -20, 'published', 'zhwiki', 'probable', 'Area: Cliopatria polygon 50 BCE–5 CE. Population: the Han shu figure for the two kunmi (60,000 and 40,000 households).', '面积：Cliopatria前50—5年多边形。人口：《汉书》两昆弥之数（户六万与四万）。')] if A5 else [])
         + [MZ(193.93, 50, *GIS, 0.3, 200, *EST, 'Area: Cliopatria polygon 14–59 (Cliopatria shrinks to 40 thousand km² after 91). Population: estimate (order of magnitude; "both kunmi weak").', '面积：Cliopatria 14—59年多边形（91年后缩至4万平方公里）。人口：估计（数量级；“两昆弥皆弱”）。')],
    KAN: [MZ(600, -100, 'estimate', W, 'disputed', 0.45, -100, *EST, 'Area: estimate for the middle Syr Darya and the steppe to the north (no Cliopatria polygon). Population: estimate from the 80,000–90,000 archers of the Shiji.', '面积：锡尔河中游及其北草原之估计（Cliopatria无多边形）。人口：据《史记》控弦八九万估计。'),
          MZ(700, -20, 'estimate', W, 'disputed', 0.6, -20, 'published', 'zhwiki', 'probable', 'Area: estimate with Sogdiana (Iranica). Population: 600,000 people in 120,000 households, 120,000 soldiers (Han shu).', '面积：含粟特之估计（伊朗百科）。人口：户十二万、口六十万、胜兵十二万（《汉书》）。'),
          MZ(500, 150, 'estimate', W, 'disputed', 0.4, 150, *EST, 'Area: estimate after the rise of the Kushans. Population: estimate (order of magnitude).', '面积：贵霜兴起后之估计。人口：估计（数量级）。')],
    DAY: [MZ(50.99, -110, *GIS, 0.3, -105, 'published', 'zhwiki', 'probable', 'Area: Cliopatria polygon 110–64 BCE ("Great Yuan"). Population: 300,000 people in 60,000 households, 60,000 soldiers (Shiji, Han shu).', '面积：Cliopatria前110—前64年多边形（“Great Yuan”）。人口：户六万、口三十万、胜兵六万（《史记》《汉书》）。'),
          MZ(51.35, -20, *GIS, 0.3, -20, 'published', 'zhwiki', 'probable', 'Area: Cliopatria polygon 50 BCE–42 CE. Population: the Han shu figure.', '面积：Cliopatria前50—42年多边形。人口：《汉书》之数。'),
          MZ(48, 200, 'estimate', W, 'disputed', 0.25, 200, *EST, 'Area: estimate (no polygon after 50; the Ferghana valley and its rim). Population: estimate (order of magnitude).', '面积：估计（50年后无多边形；费尔干纳盆地及其周缘）。人口：估计（数量级）。')]}
for pid in B1:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        srcs = ';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x))
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=srcs)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def _links(links, s, e):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    return out
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = _links(links, s, e)
    if not any(p in B1 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'probable')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, links):
    ev_ = d.event(eid)
    s, e = int(ev_['start']), int(ev_['end'] or ev_['start'])
    for pid, role, mark in _links(links, s, e):
        d.link_event(eid, pid, role, mark, source=W)
C = dict(start_precision='circa', end_precision='circa')
EVS = []
EVS.append(ev('Secession of Diodotus I', '狄奥多特一世自立', 'evt.independence', -256, -256, [(GBK, 'party', 'start'), (SEL, 'affected', '')],
              'Diodotus, Seleucid satrap of Bactria, threw off Seleucid rule and took the title of king (about 256 or 246 BCE; Justin after Trogus).',
              '塞琉古巴克特里亚总督狄奥多特摆脱塞琉古统治，称王（约前256或前246年；查士丁据特罗古斯）。', src='enwiki;' + WHE, certainty='disputed', **C))
EVS.append(ev('Siege of Bactra', '巴克特拉之围', 'evt.siege', -208, -206, [(GBK, 'party', ''), (SEL, 'party', '')],
              'Antiochus III defeated Euthydemus I on the Arius and besieged Bactra for three years, then recognised him and promised a daughter to Demetrius (Polybius).',
              '安条克三世于阿里乌斯河败欧西德莫斯一世，围巴克特拉三年，终承认其王位并许以女嫁德米特里（波里比阿）。', src='enwiki;' + WHE, wikidata='Q7509836'))
EVS.append(ev('Usurpation of Eucratides I', '欧克拉提德一世篡位', 'evt.coup', -171, -171, [(GBK, 'party', 'phase')],
              'Eucratides overthrew the Euthydemid kings in Bactria and founded his own dynasty.', '欧克拉提德推翻巴克特里亚之欧西德莫斯诸王，自立王朝。', certainty='disputed', **C))
EVS.append(ev('Yuezhi conquest of Bactria', '月氏征服大夏', 'evt.invasion', -130, -130, [(YUE, 'party', 'phase'), (GBK, 'affected', 'end')],
              'The Greater Yuezhi crossed from Sogdia and overpowered Heliocles I; Zhang Qian (128 BCE) found Daxia without a great king, subject to the Yuezhi court north of the Oxus.',
              '大月氏自粟特南下，制服赫利奥克勒斯一世；张骞（前128年）见大夏无大君长，役属妫水北之月氏王庭。', src='enwiki;' + IR_HEL, certainty='probable', **C))
EVS.append(ev('Death of the Yuezhi king', '月氏王被杀', 'evt.battle', -162, -162, [(YUE, 'affected', 'phase'), (XN, 'party', '')],
              'The chanyu Laoshang killed the Yuezhi king and made a drinking cup of his skull; the Greater Yuezhi moved west to the Ili valley.',
              '老上单于杀月氏王，以其头为饮器；大月氏西迁伊犁河谷。', src='enwiki;zhwiki', certainty='probable', **C))
EVS.append(ev('Wusun conquest of the Ili valley', '乌孙西破大月氏', 'evt.invasion', WS0, WS0, [(WUS, 'party', 'start'), (YUE, 'affected', '')],
              'Liejiaomi, with Xiongnu support, drove the Greater Yuezhi from the Ili valley and refounded the Wusun state there (zhwiki: 161–160 BCE; enwiki: 133–132 BCE).',
              '猎骄靡得匈奴之助，逐大月氏出伊犁河谷，复国于其地（中文维基：前161—前160年；英文维基：前133—前132年）。', src='enwiki;zhwiki', certainty='disputed', **C))
EVS.append(ev('Zhang Qian\'s mission to the Yuezhi', '张骞出使大月氏', 'evt.treaty', -128, -128, [(WHAN, 'party', ''), (DAY, 'party', ''), (KAN, 'party', ''), (YUE, 'party', '')],
              'Sent to win the Yuezhi against the Xiongnu, Zhang Qian passed through Dayuan and Kangju to the Yuezhi court north of the Oxus and Daxia; the Yuezhi declined the alliance.',
              '张骞奉使联月氏击匈奴，经大宛、康居至妫水北之月氏王庭与大夏；月氏无意结盟。', src='enwiki;zhwiki', wikidata='Q197276', **C))
EVS.append(ev('Han–Wusun marriage alliance', '汉乌孙和亲', 'evt.treaty', -105, -105, [(WUS, 'party', ''), (WHAN, 'party', '')],
              'Emperor Wu sent Liu Xijun, Princess of Jiangdu, to marry the kunmi Liejiaomi; after her death (101 BCE) Princess Jieyou followed.',
              '汉武帝以江都公主刘细君嫁乌孙昆弥猎骄靡；其卒（前101年）后，解忧公主继之。', src='enwiki;zhwiki', wikidata='Q10900258'))
EVS.append(ev('Han–Wusun campaign against the Xiongnu', '汉乌孙联击匈奴', 'evt.war', -71, -71, [(WUS, 'party', ''), (WHAN, 'party', ''), (XN, 'party', '')],
              'At Princess Jieyou\'s request five Han armies and 50,000 Wusun horsemen under Wengguimi struck the Xiongnu; the Wusun sacked the Luli king\'s court.',
              '应解忧公主之请，汉五将军与翁归靡所率乌孙骑五万击匈奴；乌孙破右谷蠡王庭。', src='zhwiki;enwiki'))
EVS.append(ev('Division of the Wusun kingship', '乌孙分立大小昆弥', 'evt.partition', -53, -53, [(WUS, 'party', 'phase' if A5 else 'end'), (WHAN, 'party', '')],
              'After Wujiutu killed the kunmi Nimi, the Han invested Yuanguimi as Greater and Wujiutu as Lesser kunmi with seals and divided the households between them.',
              '乌就屠杀昆弥泥靡后，汉立元贵靡为大昆弥、乌就屠为小昆弥，赐印绶，分其户口。', src='zhwiki;enwiki'))
EVS_KUJ = ev('Kujula Kadphises unites the Yuezhi', '丘就却统一月氏', 'evt.unification', 30, 30, [(YUE, 'affected', 'end'), (KUSH, 'party', 'start')],
              'Kujula Kadphises, xihou of Guishuang, destroyed the other four xihou and made himself king of Guishuang (Hou Hanshu).',
              '贵霜翕侯丘就却攻灭四翕侯，自立为贵霜王（《后汉书》）。', src='enwiki', certainty='disputed', **C)
EVS.append(EVS_KUJ)
EVS.append(ev('Zhizhi\'s move to Kangju', '郅支单于西迁康居', 'evt.treaty', -44, -44, [(KAN, 'party', 'phase'), (XN, 'party', '')],
              'The king of Kangju invited the northern chanyu Zhizhi against the Wusun; they exchanged daughters in marriage, and Zhizhi built a fort on the Talas with Kangju labour.',
              '康居王迎北匈奴郅支单于以攻乌孙，互嫁其女；郅支役使康居人于都赖水畔筑城。', src='enwiki;zhwiki'))
EVS.append(ev('Fall of the Western Regions protectorate', '西域都护之亡', 'evt.revolt', 16, 23, [(WUS, 'party', 'phase' if A5 else 'start'), (WHAN, 'affected', '')],
              'After Wang Mang demoted the kings of the Western Regions to marquises, they rose and destroyed the Protector-General Li Chong\'s army (16); with Li Chong\'s death (23) the protectorate ended.',
              '王莽贬西域诸王为侯，诸国叛，破都护李崇之军（16年）；李崇死（23年），都护府遂废。', src='zhwiki', certainty='probable'))
EVS.append(ev('Xian of Yarkand\'s conquest of Dayuan', '莎车王贤征服大宛', 'evt.invasion', 55, 55, [(DAY, 'affected', 'phase')],
              'Xian of Yarkand, angered by falling tribute, led the Western Regions\' armies against Dayuan; King Yanliu surrendered and Xian made his nephew Qiaosaiti king, who was driven out within a year by Kangju.',
              '莎车王贤以大宛贡税减少，亲率诸国兵攻之，王延留降，贤以其侄桥塞提为大宛王，不及一年为康居所逐。', src='zhwiki', certainty='disputed', **C))
EVS.append(ev('Alchon conquest of Gandhara', '阿尔洪征服犍陀罗', 'evt.invasion', 460, 460, [(ALC, 'party', 'phase'), (KID, 'affected', '')],
              'Between 460 and 470 the Alchons took Gandhara and the Punjab from the Kidarites, taking over their mints and Taxila.',
              '460至470年间阿尔洪人自寄多罗手中取犍陀罗与旁遮普，接管其铸币场与呾叉始罗。', src='enwiki', certainty='disputed', **C))
EVS.append(ev('Siege of Amida (359)', '阿米达之围（359年）', 'evt.siege', 359, 359, [(KID, 'party', ''), (SAS, 'party', '')],
              'Grumbates, king of the Chionites, marched with Shapur II against Roman Amida and lost his son before its walls (Ammianus Marcellinus).',
              '匈尼特人之王格伦巴特斯随沙普尔二世攻罗马之阿米达，其子死于城下（阿米阿努斯·马塞利努斯）。', wikidata='Q815110'))
EVS.append(ev('Peroz I\'s war with the Kidarites', '卑路斯一世讨寄多罗', 'evt.war', 464, 467, [(KID, 'affected', '' if A2 else 'end'), (SAS, 'party', ''), (HEP, 'party', ''), (ALC, 'party', '')],
              'After Kunkhas maimed his envoys, Peroz I, helped by the Hephthalites or the Alchon Mehama, defeated the Kidarites and took Balkh (467), announcing the victory at Constantinople.',
              '坤卡斯残害其使者后，卑路斯一世得嚈哒或阿尔洪梅哈马之助击败寄多罗，取巴尔赫（467年），遣使君士坦丁堡告捷。', src='enwiki;' + UNIVIE))
EVS.append(ev('Battle of Herat (484)', '赫拉特之战（484年）', 'evt.battle', 484, 484, [(HEP, 'party', 'phase'), (SAS, 'party', '')],
              'The Hephthalites destroyed the Sasanian army and killed Peroz I; for two years they plundered Khorasan and the Sasanians paid tribute.',
              '嚈哒歼灭萨珊军，杀卑路斯一世；其后两年劫掠呼罗珊，萨珊纳贡。', src='enwiki;' + UNIVIE, wikidata='Q4871211'))
EVS = [x for x in EVS if x]
lk('E00125', [(DAY, 'party', 'phase')])
lk(EVS_KUJ, [(KAN, 'affected', 'phase')])
lk('E00130', [(KAN, 'party', '')])
lk('E00161', [(YUE, 'affected', '')])
lk('E00335', [(HEP, 'affected', 'end'), (SAS, 'party', '')])
lk('E01727', [(GBK, 'party', '')])
lk('E01747', [(ALC, 'party', 'phase')])
lk('E01749', [(ALC, 'affected', '')])

# ------------------------------------------------------------------ 9. records (exclusions.csv)
if not A3:
    d.add_exclusion(name_en='Alchon kings of Kashmir (Pravarasena to Yudhishthira)', name_zh='克什米尔之阿尔洪诸王（钵罗婆罗犀那至坚战）', start=540, end=625,
                    start_precision='circa', end_precision='circa', region_id=SA, outcome='defer', related_polity_id=ALC, source='enwiki;' + IR_HUN,
                    reason_en='The kings after Mihirakula in Kashmir (Pravarasena, Gokarna, Narendraditya Khinkhila, Yudhishthira) are known from coins and the Rājataraṅgiṇī, whose chronology is disarranged; deferred until the line can be dated (S177 D3 b)',
                    reason_zh='摩酰逻矩罗之后之克什米尔诸王（钵罗婆罗犀那、瞿迦那、那连陀罗迭多·金吉拉、坚战）见于钱币与《王河》，然其纪年错乱；俟可定年后再议（S177 D3 b）')

# ------------------------------------------------------------------ 10. administrations (W10): only the Wusun dependency gap (D5 b)
if not A5:
    d.add_administration(name_en='Wusun under the Western Han protectorate', name_zh='西汉都护下之乌孙', type='protectorate', start=-53, end=23,
                         admin_polity_ids=WHAN, native_polity_id=WUS, present_day_codes='KGZ;KAZ;CHN', certainty='disputed', source='zhwiki;enwiki',
                         note_en='The Greater and Lesser kunmi invested by the Han, their lands and successions arbitrated by the Protector-General of the Western Regions, until the protectorate fell (23 CE) (S177 D5 b).',
                         note_zh='汉所立之大小昆弥，其分地与继承由西域都护裁决，至都护府废（23年）止（S177 D5 b）。')

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-16)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(GBK, 'Greco-Bactrian Kingdom', 'same', 'Q488880', f'Snapshots 247–127 BCE (489 thousand to 1.36 million km²); the data has c. 256–{-GB1} BCE', f'快照前247—前127年（48.9万至136万平方公里）；本数据作约前256—前{-GB1}年')
CW(KID, 'Kidarites', 'same', 'Q26996', f'Snapshots 358–450 (426–962 thousand km²); the data has c. {KS0}–{KS1} (date_check)', f'快照358—450年（42.6万至96.2万平方公里）；本数据作约{KS0}—{KS1}年（date_check）')
CW(KID, '(Allegiance of Kidarites to Sasanian Empire)', 'composite', 'Q26996', 'A composite of 390–450 drawn as Kidarite allegiance to the Sasanians; the data treats the tribute as paid by the Sasanians (Priscus)', '390—450年复合实体，绘作寄多罗臣属萨珊；本数据从普里斯库斯，以萨珊向寄多罗纳贡')
CW(HEP, 'White Huns', 'same', 'Q41761342', 'Snapshots 410–560 (488 thousand to 3.30 million km²); the data starts c. 440 (date_check)', '快照410—560年（48.8万至330万平方公里）；本数据始于约440年（date_check）')
CW(HEP, '(Alliance between White Huns and Sasanian Empire)', 'composite', 'Q41761342', 'A composite of 410–489', '410—489年复合实体')
CW(KUSH, 'Western Kushans', 'part', 'Q25979', 'Snapshots 238–259 (685 thousand km²): the western part of the Kushan Empire before the Kushano-Sasanian conquest (S176 C012)', '快照238—259年（68.5万平方公里）：贵霜-萨珊征服前之贵霜帝国西部（S176 C012）')
CW(YUE, 'Yuezhi', 'same', 'Q467985', 'Snapshots 404 BCE–42 CE (900 thousand km² before 171 BCE; 458 thousand in Bactria); the data counts the state from c. 220 BCE (date_check)', '快照前404—42年（前171年以前90万平方公里；在大夏45.8万）；本数据自约前220年计（date_check）')
CW(WUS, 'Wusun', 'same', 'Q854062', f'Snapshots 170 BCE–450 CE (about 195–206 thousand km², 38–40 thousand after 91); the data has c. {-WS0} BCE–437', f'快照前170—450年（约19.5万至20.6万平方公里，91年后3.8万至4万）；本数据作约前{-WS0}—437年')
CW(DAY, 'Great Yuan', 'same', 'Q7313', 'Snapshots 110 BCE–50 CE (about 51 thousand km²); Cliopatria\'s Wikidata item (Q7313) is the Yuan dynasty in error', '快照前110—50年（约5.1万平方公里）；Cliopatria所标维基数据项（Q7313）误为元朝')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #12 Rouran Khaganate (steppe, low),
#     #9 Achaemenid Empire (for Bactria), #7 Maurya Empire (for the Alchon empire in India), #6 Western Qin (typical small state); Liangzhu and Mohenjo-daro (tier C)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
ORD = le('C', 'ordinary for the region and time.', '本地区当时一般水平。')
NOMAD_T = g('C', 'Mounted archery and felt-tent pastoralism of the steppe.', '草原骑射与毡帐游牧。')
NOMAD_S = le('C', 'pastoral society; no welfare measures recorded.', '游牧社会；无民生措施之记载。')
RT = {}
RT[GBK] = [CC(g('B', 'Irrigated oases of Bactria and Greek cities; Attic-standard silver and gold coinage.', '巴克特里亚灌溉绿洲与希腊城市；阿提卡标准金银币。'),
              g('B', 'Held Bactria against the Seleucids and Parthia.', '据巴克特里亚抗塞琉古与帕提亚。'),
              g('B', 'Greek cities with gymnasia and theatre; Greek portrait coinage.', '有体育馆与剧场之希腊城市；希腊肖像钱币。'), g('B', 'Hellenistic fortification, minting and canal irrigation.', '希腊化筑城、铸币与渠灌技术。'),
              g('B', 'Satrapies and Greek city administration under the basileus.', '巴西琉斯之下设行省与希腊城市行政。'), ORD),
           CC(g('B', 'Trade reaching the Tarim; cupro-nickel coins under the Euthydemids.', '贸易远及塔里木；欧西德莫斯诸王之铜镍合金币。'),
              g('A', 'Withstood Antiochus III\'s three-year siege of Bactra; Demetrius I conquered the Paropamisadae and India.', '抵御安条克三世围巴克特拉三年；德米特里一世征服帕罗帕米萨代与印度。'),
              g('B', 'Ai-Khanoum\'s Delphic maxims and Greek-Bactrian synthesis.', '阿伊哈努姆之德尔斐箴言与希腊-巴克特里亚融合。'), g('B', 'Cupro-nickel alloy coinage, a first in the world.', '铜镍合金铸币，为世界首创。'),
              g('B', 'Satrapies extended to Sogdia and Ferghana.', '行省扩至粟特与费尔干纳。'), ORD),
           CC(g('A', 'Peak prosperity: the twenty-stater gold coin and the palace city of Ai-Khanoum.', '极盛之繁荣：二十斯塔特金币与阿伊哈努姆宫城。'),
              g('B', 'Eucratides fought the Indian Greeks and lost western satrapies to Parthia.', '欧克拉提德与印度希腊人交战，西部行省失于帕提亚。'),
              g('A', 'Ai-Khanoum\'s palace, theatre and library: the easternmost Hellenistic city culture.', '阿伊哈努姆之宫殿、剧场与藏书：最东端之希腊化城市文化。'), g('B', 'The largest gold coin of antiquity and monumental city building.', '古代最大金币与大型城市营建。'),
              g('B', 'Royal administration with treasury records (Ai-Khanoum).', '王家行政与府库记录（阿伊哈努姆）。'), ORD),
           CC(g('C', 'Trade disrupted by nomad invasions; Yuezhi imitations of the coinage.', '游牧入侵扰乱贸易；月氏仿制其钱币。'), g('D', 'Lost Sogdia and Ai-Khanoum; overrun by the Saka and Yuezhi.', '失粟特与阿伊哈努姆；为塞人与月氏所陷。'),
              le('C', 'Greek coinage continued in southern Bactria.', '南巴克特里亚仍铸希腊钱币。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('D', 'Divided among rival kings in southern Bactria.', '南巴克特里亚诸王分立。'), ORD)]
RT[KID] = [CC(g('C', 'Gold coinage on the Kushan model, of smaller volume.', '仿贵霜之金币，数量较少。'), g('B', 'Fought Shapur II to an alliance; Grumbates at Amida.', '与沙普尔二世战后结盟；格伦巴特斯随攻阿米达。'),
              le('C', 'Kushano-Sasanian coin imagery adopted.', '沿用贵霜-萨珊钱币图像。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Kings ruled through the old Kushano-Sasanian mints.', '诸王借旧贵霜-萨珊铸币场施治。'), NOMAD_S),
           CC(g('B', 'Taxes efficiently raised; Samarkand trade with the Sogdians.', '税收有效；与粟特人于撒马尔罕通商。'), g('B', 'Exacted tribute from the Sasanians and fought the Guptas.', '迫萨珊纳贡，与笈多交战。'),
              g('B', 'Fire altars in Gandharan Buddhist art; Indian culture carried to Sogdia.', '犍陀罗佛教艺术中之火坛；印度文化传至粟特。'), g('C', 'Fortresses such as Kafir-kala at Samarkand.', '撒马尔罕卡菲尔卡拉等要塞。'),
              g('B', 'An effective tax administration attested by seals and bullae.', '印章与封泥所证之有效税政。'), ORD)]
if A2:
    RT[KID].append(CC(g('C', 'Debased local coinage in Gandhara.', '犍陀罗之劣质地方钱币。'), g('D', 'Lost Balkh and then Gandhara to the Alchons.', '失巴尔赫，继失犍陀罗于阿尔洪人。'), ORD, le('C', 'standard technology of the time.', '当时通行技术。'),
                      le('C', 'a residual kingdom sending envoys to the Wei.', '残余王国，遣使北魏。'), ORD))
RT[HEP] = [CC(g('C', 'Pastoral confederation taking over Bactrian towns.', '游牧联盟据有巴克特里亚城镇。'), g('A', 'Defeated Peroz I twice and killed him at Herat.', '两败卑路斯一世，并于赫拉特杀之。'),
              le('C', 'adopted the Bactrian script.', '采用巴克特里亚文字。'), NOMAD_T, g('C', 'A confederation of nomads and local rulers.', '游牧者与地方统治者之联盟。'), NOMAD_S),
           CC(g('B', 'Sasanian tribute and "Hephthalite tax" in Bactrian contracts; Silk Road control.', '萨珊贡赋与巴克特里亚契约中之“嚈哒税”；控丝路。'),
              g('A', 'Hegemony from Sogdia to the Tarim; made and unmade Sasanian kings.', '自粟特至塔里木之霸权；废立萨珊君主。'),
              g('C', 'Bamiyan-era Buddhist and Iranian art under their rule.', '其统治下之巴米扬时期佛教与伊朗艺术。'), NOMAD_T,
              g('C', 'Local rulers bound by alliance; taxes levied through Bactrian officials.', '地方统治者以盟约相属；经巴克特里亚官吏征税。'), NOMAD_S)]
RT[ALC] = [CC(le('C', 'Sasanian-style coinage from the Kabul mints.', '喀布尔铸币场之萨珊式钱币。'), g('C', 'Took Kabulistan from the Sasanians.', '自萨珊手中取喀布尔斯坦。'),
              le('C', 'coin portraits with deformed skulls.', '钱币上有颅骨变形之肖像。'), NOMAD_T, le('C', 'anonymous kings before Khingila.', '金吉拉以前诸王无名。'), NOMAD_S),
           CC(g('C', 'Took over the Gandharan mints; abundant silver coinage.', '接管犍陀罗铸币场；银币丰富。'), g('B', 'Conquered Gandhara and the Punjab from the Kidarites.', '自寄多罗手中取犍陀罗与旁遮普。'),
              g('B', 'Patrons of Buddhist stupas (Talagan scroll); the "Hephthalite bowl".', '佛塔施主（塔拉甘铜卷）；“嚈哒银碗”。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Joint kings Khingila, Mehama, Javukha and Toramana.', '金吉拉、梅哈马、贾乌卡与头罗曼诸王共治。'), ORD),
           CC(g('C', 'Gold coinage in the Gupta style; disruption of Indo-Roman trade.', '笈多式金币；印罗贸易中断。'), g('A', 'Overran northern India to Eran and Kausambi, weakening the Gupta Empire.', '侵入北印度至埃兰与憍赏弥，削弱笈多帝国。'),
              g('C', 'Shaiva and Sun cults; destruction of Buddhist monasteries.', '湿婆与太阳崇拜；毁佛教寺院。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Local Indian rulers as feudatories (Eran, Gwalior inscriptions).', '印度地方统治者为藩属（埃兰、瓜廖尔铭文）。'), g('D', 'Xuanzang records 1,600 stupas and monasteries destroyed.', '玄奘载毁寺塔一千六百所。')),
           (CC(le('C', 'Kashmir coinage of the later kings.', '后期诸王之克什米尔钱币。'), g('C', 'Held Kashmir and Gandhara after the Indian defeats.', '印度战败后据克什米尔与犍陀罗。'),
               g('C', 'Pravarasena\'s temple Pravaresha and the new capital.', '钵罗婆罗犀那之钵罗婆罗湿婆庙与新都。'), le('C', 'standard technology of the time.', '当时通行技术。'),
               le('C', 'kings known from the Rājataraṅgiṇī and coins.', '诸王见于《王河》与钱币。'), ORD) if A3 else
            CC(ORD, g('C', 'Mihirakula seized Kashmir and attacked Gandhara.', '摩酰逻矩罗夺克什米尔并攻犍陀罗。'), ORD, le('C', 'standard technology of the time.', '当时通行技术。'),
               le('C', 'kingship restored by treachery in Kashmir.', '以诈术于克什米尔复其王位。'), ORD))]
RT[GON] = [CC(g('C', 'Irrigated oasis farming and long-distance trade in ivory and stones.', '绿洲灌溉农业与象牙、石料之远程贸易。'), le('C', 'a walled centre; no campaigns known.', '设防中心；无征伐可考。'),
              g('B', 'Palace, fire temples and mosaics of the Royal Necropolis.', '宫殿、火庙与王家墓地之马赛克。'), g('B', 'Bronze casting, monumental mud-brick building and stamp seals.', '青铜铸造、大型泥砖建筑与印章。'),
              g('C', 'Seals and sealings show administration; no ruler named.', '印章与封泥显示有管理；无王名。'), ORD)]
RT[YUE] = [CC(g('C', 'Jade and horse trade between the steppe and China.', '草原与中原间之玉石与马匹贸易。'), g('B', 'Dominated the western steppe; the Xiongnu gave hostages.', '称雄西部草原；匈奴纳质。'),
              le('C', 'pastoral culture of the Hexi corridor.', '河西走廊游牧文化。'), NOMAD_T, g('C', 'A king over the Yuezhi tribes.', '月氏诸部奉一王。'), NOMAD_S),
           CC(le('C', 'migrating herds.', '迁徙之畜群。'), g('C', 'Drove out the Sai but lost to the Xiongnu and Wusun.', '逐塞人，然败于匈奴与乌孙。'), ORD, NOMAD_T, le('C', 'the widow or heir of the killed king led the migration.', '被杀之王之遗孀或嗣子领众西迁。'), NOMAD_S),
           CC(g('B', 'Ruled the Bactrian cities and trade; imitation Greek coinage.', '统治大夏城市与贸易；仿希腊钱币。'), g('B', '100,000–200,000 archers; overran Greco-Bactria.', '控弦一二十万；攻灭希腊-巴克特里亚。'),
              g('C', 'Adopted Greek coin types; Tillya Tepe gold.', '采用希腊钱币形制；蒂拉丘黄金。'), le('C', 'standard technology of the time.', '当时通行技术。'),
              g('C', 'Five xihou under the king at Jianshi.', '监氏城之王统五翕侯。'), ORD)]
WUS_R1 = CC(g('C', 'Horse trade with the Han; pastoral economy.', '与汉之马匹贸易；游牧经济。'), g('B', '188,800 soldiers; crushed the Xiongnu with the Han (71 BCE).', '胜兵十八万八千八百；联汉大破匈奴（前71年）。'),
            le('C', 'Princess Xijun\'s lament recorded the court\'s life.', '细君公主之《悲愁歌》记其宫廷生活。'), NOMAD_T, g('C', 'Kunmi with great lu and xihou.', '昆弥之下设大禄与翕侯。'), NOMAD_S)
WUS_R2 = CC(le('C', 'pastoral economy.', '游牧经济。'), g('C', 'Feuds between the two kunmi; raids on Kangju.', '两昆弥相攻；袭康居。'), ORD, NOMAD_T, g('D', 'Two rival kunmi, murders arbitrated by the Han.', '两昆弥相争相杀，由汉调停。'), NOMAD_S)
WUS_R3 = CC(le('C', 'pastoral economy.', '游牧经济。'), g('D', 'Weakened by the Xianbei and the Rouran.', '为鲜卑与柔然所削弱。'), ORD, NOMAD_T, le('C', '"both kunmi weak".', '“两昆弥皆弱”。'), NOMAD_S)
RT[WUS] = [WUS_R1, WUS_R2, WUS_R3] if A5 else [WUS_R1, WUS_R3]
RT[KAN] = [CC(le('C', 'semi-nomadic economy with Sogdian towns.', '半游牧经济，兼有粟特城镇。'), g('C', '80,000–90,000 archers; wars with the Wusun.', '控弦八九万；与乌孙相攻。'), ORD, NOMAD_T, g('C', 'A king over five lesser kings.', '国王统五小王。'), NOMAD_S),
           CC(g('B', 'Sogdian commerce; embassies to the Han "for commerce" (29, 11 BCE).', '粟特商贸；为通商遣使汉廷（前29、前11年）。'), g('C', 'Hosted Zhizhi; 120,000 soldiers.', '容留郅支；胜兵十二万。'),
              g('C', 'Sogdian inscriptions of Kultobe.', '库尔托别之粟特文铭文。'), NOMAD_T, g('C', 'Five lesser kings ruling the Sogdian towns.', '五小王分治粟特诸城。'), NOMAD_S),
           CC(g('C', 'Own coinage in the 2nd–3rd centuries.', '2—3世纪自铸钱币。'), le('C', 'support for Shule against Ban Chao.', '援疏勒抗班超。'), ORD, NOMAD_T, ORD, NOMAD_S)]
RT[DAY] = [CC(g('B', 'Seventy walled towns, rice, wheat, wine and the famed horses.', '城郭七十余，稻麦葡萄酒与名马。'), g('C', 'Resisted the first Han expedition (104 BCE).', '击退汉第一次远征（前104年）。'),
              le('C', 'customs like those of Daxia.', '俗与大夏同。'), g('B', 'Walled capital that withstood a forty-day siege; famed horse breeding.', '都城坚固，受围四十余日；以育良马著称。'),
              g('C', 'King with a viceroy and an assistant king.', '国王之下置副王与辅国王。'), ORD),
           CC(g('B', 'Horses, grapes and alfalfa sent to China.', '向中国输送马匹、葡萄与苜蓿。'), le('C', 'no wars recorded.', '无战事之记载。'), ORD, g('C', 'Horse breeding and viticulture.', '养马与葡萄种植。'), g('C', 'Noble councils chose the kings.', '贵族会议择立国王。'), ORD),
           CC(le('C', 'horse tribute to Yarkand and the Jin.', '向莎车与晋献马。'), g('D', 'Submitted to Xian of Yarkand.', '降于莎车王贤。'), ORD, le('C', 'standard technology of the time.', '当时通行技术。'), ORD, ORD)]
RSRC = {GBK: 'enwiki;' + CLIO, KID: 'enwiki;' + IR_KID, HEP: 'enwiki;' + UNIVIE, ALC: 'enwiki;' + IR_HUN, GON: 'enwiki;' + GONUR_S, YUE: 'enwiki;zhwiki', WUS: 'enwiki;zhwiki', KAN: 'enwiki;zhwiki;' + IR_SOG, DAY: 'enwiki;zhwiki'}
for pid in B1:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B1:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B1:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S177 applied with', SW, 'adds:', NEW, 'events:', len(EVS))
