"""S197 — S3-G06-B13: Armenia, Georgia and Arminiya, 778–1170 (the Kingdom of Abkhazia, the Shirvanshahs, Bagratid Armenia, the Kingdom of the Iberians,
Hereti, Vaspurakan, Kars (Vanand), Tashir-Dzoraget (Lori) and Kakheti-Hereti; adds the Emirate of Tbilisi and the Kingdom of Syunik; tests the Bagratid
presiding princes of Iberia (S194 §3), the chorepiscopi of Kakheti (C128), the Kaysites of Manzikert (C133), Ishaq ibn Isma'il's Tbilisi and the
Armenian principalities (C130)). PROPOSED 2026-11-17. Report notes/sessions/2026-11-17-S197-G06-B13.md. Template: changes/S196_G06_B12.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: about 38 phases under the defaults (W1 guide about 45); about 125 ruler rows researched.

Switches (recommendation first; see the report):
  D1 The Kingdom of the Iberians (P00360): 'a' from 813 (Ashot I's Bagratid principality in Tao and Iberia; the royal title of 888 a phase; Cliopatria
     starts at 814) | 'b' 888 (legacy; the presiding princes in the note).
  D2 The chorepiscopi of Kakheti (C128): 'a' the start of P00454, c. 787, with gaps 1010–1014 and 1037–1039 (the same principality; the royal title a
     phase) | 'b' the Principality of Kakheti added (787–1010); P00454 from 1014.
  D3 The end of Hereti (P00364): 'a' c. 1010 (Bagrat III's conquest; Toumanoff's chronology, Ishkhanik alive in 962, Queen Dinar in Rayfield) |
     'b' 959 (John Senekerim's death without heir; the chronology of Papuashvili).
  D4 The Bagratid vassal kingdoms (Kars, Lori, Syunik): 'a' counted from their foundation (own succession and revenue; own wars within the region) |
     'b' counted from 1045, when the overlordship of Ani ended (earlier years as nominal starts).
  D5 Shirvan 1123–1125: 'a' one span (Manuchihr III kept eastern Shirvan as a Georgian protectorate; Cliopatria keeps a small Shirvan 1126–1138) |
     'b' a gap (David IV annexed Shirvan in 1123; Manuchihr restored on David's death, 1125).
  D6 Ishaq ibn Isma'il's Tbilisi (833–853): 'a' recorded i1 (a caliphal emir whose break with Baghdad is not dated) | 'b' added 833–853.
  D7 The Kaysites of Manzikert (C133): 'a' added c. 860–964 (own succession and wars; suzerainties mostly nominal) | 'b' recorded i5_v3.
  D8 The end of Tashir-Dzoraget (P00434): 'a' 1113 (Lori lost to the Seljuks; the Kiurikians of Tavush recorded i5_v3) | 'b' c. 1145 (Tavush and
     Matsnaberd as the same kingdom).

Run from the repo root:  python changes/S197_G06_B13.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')
SW = {k: os.environ.get(f'S197_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S197')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
ABK, SHI, ARM, IBE, HER, VAS, KAR, LOR, KAK = ('P00321', 'P00353', 'P00359', 'P00360', 'P00364', 'P00383', 'P01407', 'P00434', 'P00454')
BYZ, KHZ, ABB, SAJ, SAL, SHA, SEL, GEO, ELD, MON, ILK, TIM, SAF, HMD = ('P00176', 'P00280', 'P00313', 'P00361', 'P00393', 'P01905', 'P00471', 'P00445', 'P00524',
                                                                     'P00561', 'P00598', 'P00666', 'P00761', 'P01405')
TAG = ('S3-G06-B13 (S197): ', 'S3-G06-B13（S197）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

IRSV, BRBG, KNAB, GENT, ILKA, MNHS = ('iranica_servanshahs', 'britannica_bagratids', 'kavkaz_uzel_abkhazia', 'georgianencyclopedia_tbilisi', 'iliauni_kakheti_1104',
                                      'cambridge_minorsky_mayyafariqin')
for args in [
        (IRSV, 'C. E. Bosworth, "Šervānšāhs" and "Šervān", Encyclopaedia Iranica (2011) (read with the web-fetch tool and search extracts)', 'https://iranicaonline.org/articles/servansahs', DATE,
         'Read with the web-fetch tool: the Yazidi line began with Yazid b. Mazyad\'s governorship (183/799); Yazid b. Ahmad r. 381–418/991–1028; Šervān a virtual Georgian protectorate in '
         'the mid-12th century; Jalal al-Din demanded tribute from Garšasp (I) in 622/1225; the Mongols took Šervān and the Kasranids remained tributaries (last Hušang, 1370s); Ebrahim b. Mohammad '
         'of Darband (780–821/1378–1418) founded a second line, first as Timur\'s tributary; Esma\'il I killed Farroḵ-siar (r. 867–905/1463–1500) in 906/1500 and reduced Šervān to dependent status; '
         'the shahs remained tributaries minting their own coins until Tahmasp\'s troops toppled Šahroḵ in 945/1538.'),
        (BRBG, 'Encyclopaedia Britannica, "Bagratid dynasty" (read through search extracts)', 'https://britannica.com/topic/Bagratid-dynasty-Armenian-dynasty', DATE,
         'Read through search extracts: the Bagratid kings kept Armenia independent of both the Byzantine Empire and the Abbasid Caliphate; Ashot I, accepted as "prince of princes" by the Arabs in '
         '862, was elected king of Armenia in 885, recognised by both the caliph and the emperor; Ashot II received the title shahanshah from the caliph (922); Ashot III moved the capital to Ani; in '
         '961 Mushegh founded the Bagratid kingdom of Kars.'),
        (KNAB, 'Caucasian Knot (kavkaz-uzel.eu), "The Abkhazian empire" (read through a search extract)', 'https://amp.eng.kavkaz-uzel.eu/articles/308', DATE,
         'Read through a search extract: in the 780s the Abkhazian prince Leon II headed the struggle of western Georgia against Byzantium and achieved complete independence, with its centre at '
         'Kutaisi; from the 9th century it struggled with Tao-Klarjeti and Kakheti for domination in Georgia; feudal conflicts under Demetrius (967–975) gave the superiority to Tao-Klarjeti.'),
        (GENT, 'Georgian Encyclopedia (georgianencyclopedia.ge), "Emirate of Tbilisi" (read through a search extract)', 'https://georgianencyclopedia.ge/en/form_eng/834', DATE,
         'Read through a search extract: caliphs sent punitive expeditions against rebellious emirs (Bugha the Turk, 853); the House of Shuab held the emirate from the early 9th century until 853; '
         'after the extinction of the Jaffarid line in the 1080s power in Tbilisi passed to a local self-government, the Elders of Tbilisi.'),
        (ILKA, 'Ilia State University, ENKA corpus, Georgian history text on Kakheti (read through a search extract)', 'https://enkacorpus.iliauni.edu.ge/en/text_blocks/search?page=2409', DATE,
         'Read through a search extract: after Gagik\'s death his son Aghsartan I ascended the throne, then Kvirike IV, and in 1104 Aghsartan II; in the same year of 1104 Kakheti was joined to '
         'the united Georgia.'),
        (MNHS, 'V. Minorsky, "Caucasica in the History of Mayyafariqin", BSOAS (read through a search extract of the Cambridge abstract page)',
         'https://cambridge.org/core/journals/bulletin-of-the-school-of-oriental-and-african-studies/article/abs/caucasica-in-the-history-of-mayyafariqin/8F633E7E2EC78DD00566CA3E797D5BB2', DATE,
         'Read through a search extract: under 429/1037–8 Ibn al-Athir says the Abkhaz king besieged Tiflis but had to abandon the siege for fear of the Ghuz; David\'s siege of Tiflis lasted '
         'till 515/1121–2.')]:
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

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API)
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in [
        ('place.kars', 'Kars', '卡尔斯', 'Kars, Kars Province', '卡尔斯省卡尔斯', 'TUR', '40.608', '43.096', 'Q127063', 'Bagratid capital 929–961; capital of the kingdom of Vanand', '巴格拉图尼家929—961年之都；瓦南德王国之都'),
        ('place.kapan', 'Kapan', '卡潘', 'Kapan, Syunik', '休尼克省卡潘', 'ARM', '39.201', '46.415', 'Q31583', 'Capital of the kingdom of Syunik (Baghk)', '休尼克（巴赫克）王国之都'),
        ('place.lori_berd', 'Lori Berd', '洛里贝尔德', 'Lori Berd, Lori', '洛里省洛里贝尔德', 'ARM', '41.013', '44.413', 'Q2222849', 'Fortress of Lori, seat of the Kiurikians', '洛里堡，基乌里克家之驻地'),
        ('place.manzikert', 'Manzikert', '曼齐刻尔特', 'Malazgirt, Muş', '穆什省马拉兹吉尔特', 'TUR', '39.148', '42.544', 'Q746811', 'Seat of the Kaysite emirs', '凯斯家埃米尔之驻地'),
        ('place.bagaran', 'Bagaran', '巴加兰', 'near Kilittaşı, Kars', '卡尔斯省基利塔希附近', 'TUR', '40.202', '43.655', 'Q19817341', 'Fortress-city where Ashot I was crowned (884/885)', '阿绍特一世加冕之要塞城（884/885年）'),
        ('place.shaki', 'Shaki', '舍基', 'Shaki, Shaki', '舍基区舍基', 'AZE', '41.192', '47.171', 'Q234783', 'Shakki, the chief seat of Hereti (approximate identification)', '沙基，赫雷季之主要驻地（约略比定）'),
        ('place.tianeti', 'Tianeti', '蒂阿内蒂', 'Tianeti, Mtskheta-Mtianeti', '姆茨赫塔-姆季阿涅季州蒂阿内蒂', 'GEO', '42.108', '44.965', 'Q2090524', 'Seat of the chorepiscopi of Kakheti in the mountains', '卡赫季主教公于山区之驻地'),
        ('place.anacopia', 'Anacopia', '阿纳科皮亚', 'New Athos, Abkhazia', '阿布哈兹新阿索斯', 'GEO', '43.084', '40.817', 'Q42194', 'First seat of the Abkhazian kings (778–786)', '阿布哈兹诸王最初之驻地（778—786年）')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.kutaisi', '42.250', '42.700', 'Q172415'), ('place.artanuji', '41.129', '42.059', 'Q638539'), ('place.shamakhi', '40.630', '48.641', 'Q388224'),
                            ('place.van', '38.494', '43.380', 'Q83061'), ('place.telavi', '41.917', '45.483', 'Q209009'), ('place.baku', '40.376', '49.833', 'Q9248')):
    d.set_term('places', pid_, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S197)')
d.add_term('titles', id='title.chorepiscopus', en='Chorepiscopus', zh='主教公', parent='', gender='m', rank_note='',
           note_en='Prince-bishop of Kakheti (Georgian kʻorepiskʻopʻosi), the title of the elected and then hereditary rulers of the principality (A.4)',
           note_zh='卡赫季之主教公（格鲁吉亚语korepiskoposi），该公国先选举、后世袭之统治者之称号（A.4）', source=W)

# ------------------------------------------------------------------ 1. adds
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
TBI = SYU = ISH = KAY = PKA = None
# Emirate of Tbilisi (Ja'farids; S184 C127; D6)
TB_EN = ('S184 C127. The Arab emirate of Tbilisi under the Ja\'farid emirs. The city had been the seat of emirs confirmed by the caliph or the ostikan of Arminiya since the conquest of 735–736; '
         'Bugha\'s army burnt it and killed Ishaq ibn Isma\'il (853), and caliphal governors of the Shaybani house followed. Starts c. 880, when Ja\'far ibn Ali founded the line that held the '
         'emirate by inheritance and in practice independent of the caliphate, between the Sajids, the Bagratids and the kings of Abkhazia. Liparit and Ivane Abazasdze captured Ja\'far III (1032), '
         'and Bagrat IV besieged the city (1038–1040) but confirmed the emir. Ends in 1062, when Abu\'l-Hayja\'s rule ended and Bagrat IV briefly held the city; Alp Arslan gave Tbilisi to the '
         'Shaddadid Fadlun (1068), and from c. 1080 the elders of Tbilisi governed under Seljuk overlordship until David IV took the city (1122) (records). Nominal start: 736 (the Arab emirate). '
         'Precision circa. ' + T_A[0] + '880s (the dirhams of the Ja\'farids and the Arabic geographers).')
TB_ZH = ('S184 C127。贾法尔家埃米尔治下之第比利斯阿拉伯埃米尔国。自735—736年征服以来，该城为由哈里发或阿尔米尼亚总督确认之埃米尔之驻地；布哈之军焚城、杀伊斯哈格·本·伊斯玛仪（853年），其后为谢班家之哈里发总督。'
         '以约880年为始：时贾法尔·本·阿里创立世袭该埃米尔国、实际独立于哈里发之一系，周旋于萨吉家、巴格拉特家与阿布哈兹诸王之间。利帕里特与伊万·阿巴扎斯泽擒贾法尔三世（1032年），巴格拉特四世围城（1038—1040年）而仍确认其埃米尔。'
         '1062年阿布勒·海加之统治告终、巴格拉特四世短暂据城而终；阿尔斯兰以第比利斯予沙达德家之法德伦（1068年），约1080年起第比利斯长老于塞尔柱宗主下治城，至大卫四世取城（1122年）（记录）。名义起始：736年（阿拉伯埃米尔国）。'
         '精度约数。' + T_A[1] + '880年代（贾法尔家迪尔汗与阿拉伯地理学家）。')
TBI = add('tbi', {'evidence_tier': 'A', 'present_day_codes': 'GEO', 'name_en': 'Emirate of Tbilisi', 'name_zh': '第比利斯埃米尔国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Emirate of Tbilisi', 'wikidata': 'Q1337828', 'founder_en': 'Ja\'far ibn Ali', 'founder_zh': '贾法尔·本·阿里'},
          [SP(880, 1062, 'enwiki;' + GENT, TB_EN, TB_ZH, ep='circa')],
          [P(880, 952, 'Ja\'far I and Mansur I', '贾法尔一世与曼苏尔一世',
             'From Ja\'far ibn Ali (c. 880): the emirate between the Sajids, the Bagratids and Abkhazia, Yusuf ibn Abi\'l-Saj at Tbilisi (914), until Mansur\'s death (952).',
             '自贾法尔·本·阿里（约880年）起：周旋于萨吉家、巴格拉特家与阿布哈兹之间之埃米尔国，优素福·本·阿比·萨吉据第比利斯（914年），至曼苏尔卒（952年）止。'),
           P(952, 1032, 'Ja\'far II and Ali II', '贾法尔二世与阿里二世',
             'From Ja\'far II\'s accession (952): the wars with Kakheti, Abkhazia and the Bagratids of Tao, until Ali II\'s death (1032).',
             '自贾法尔二世即位（952年）起：与卡赫季、阿布哈兹及陶之巴格拉特家之战，至阿里二世卒（1032年）止。'),
           P(1032, 1062, 'Ja\'far III to Abu\'l-Hayja', '贾法尔三世至阿布勒·海加',
             'From Ja\'far III\'s accession (1032): his capture by Liparit, the siege of 1038–1040, Mansur II and Abu\'l-Hayja, until the end of Ja\'farid rule (1062).',
             '自贾法尔三世即位（1032年）起：为利帕里特所擒，1038—1040年之围，曼苏尔二世与阿布勒·海加，至贾法尔家统治之终（1062年）止。')],
          'enwiki;' + GENT, TAG[0] + 'S184 C127 (Ja\'farid emirate)')
# Ishaq ibn Isma'il's Tbilisi (D6 b)
if not A6:
    IS_EN = ('S197 D6 b. The emirate of Tbilisi under Ishaq ibn Isma\'il of the Shuabid house. Starts in 833, when Ishaq succeeded his uncle Ali; he suppressed the Georgian princes, withheld '
             'the tribute to Baghdad and declared his independence from the caliph. Ends in 853, when al-Mutawakkil\'s general Bugha al-Kabir, helped by the Bagratids, burnt Tbilisi and beheaded '
             'Ishaq; caliphal governors of the Shaybani house followed. Precision exact. ' + T_A[0] + '853 (the Ateni Sioni inscription and al-Tabari).')
    IS_ZH = ('S197 D6 b。舒阿卜家伊斯哈格·本·伊斯玛仪治下之第比利斯埃米尔国。以833年伊斯哈格继其叔阿里为始；其压制格鲁吉亚诸王公，扣留对巴格达之贡赋，宣布独立于哈里发。853年穆塔瓦基勒之将布哈·卡比尔在巴格拉特家协助下焚第比利斯、斩伊斯哈格而终；'
             '其后为谢班家之哈里发总督。精度精确。' + T_A[1] + '853年（阿特尼锡安教堂铭文与塔巴里）。')
    ISH = add('ish', {'evidence_tier': 'A', 'present_day_codes': 'GEO', 'name_en': 'Emirate of Tbilisi', 'name_zh': '第比利斯埃米尔国', 'qualifier_en': 'Ishaq ibn Isma\'il',
                      'qualifier_zh': '伊斯哈格·本·伊斯玛仪', 'enwiki': 'Ishaq ibn Isma\'il', 'wikidata': '', 'founder_en': 'Ishaq ibn Isma\'il', 'founder_zh': '伊斯哈格·本·伊斯玛仪'},
              [SP(833, 853, 'enwiki;' + GENT, IS_EN, IS_ZH, cert='disputed', sp='exact', ep='exact')],
              [P(833, 853, 'Ishaq ibn Isma\'il', '伊斯哈格·本·伊斯玛仪',
                 'The whole polity: from Ishaq\'s succession (833): the Georgian princes subdued and the tribute withheld, until Bugha\'s sack of Tbilisi (853).',
                 '整个政权：自伊斯哈格继位（833年）起：压制格鲁吉亚诸王公、扣留贡赋，至布哈洗劫第比利斯（853年）止。')],
              'enwiki;' + GENT, TAG[0] + 'S197 D6 b')
# Kingdom of Syunik (S184 C144; D4)
SY_EN = ('S184 C144. The Armenian kingdom of Syunik (Baghk), with its capital at Kapan. ' + (
         'Starts in 987, when Prince Smbat, son of Sahak of Baghk, took the royal crown with the support of the Rawwadid Abu\'l-Hayja during a weakening of Ani; after Abu\'l-Hayja\'s death (988) he '
         'recognised Smbat II of Armenia as overlord and served in his army. Gagik I took Vayots Dzor and other districts from his vassal; Vasak (998–1040) and Smbat II (1040–1044) kept their own '
         'succession, revenue and wars (troops for Lori against the Shaddadids, 1040) (S197 D4 a). ' if A4 else
         'The kingdom of Smbat, son of Sahak of Baghk, crowned in 987, was a vassal of Ani that served in the Bagratid army; the count starts in 1045, when the overlordship of Ani ended '
         '(S197 D4 b). Nominal start: 987 (Smbat I\'s coronation). ')
         + 'After 1045 the kings ruled on their own; Malik-Shah\'s army took border districts (1064) and stood behind Senekerim (1072–1094). The Seljuks took Kapan (1103), Vorotn (1104) and Bghen '
         '(1105); Grigor II, without a male heir, married his daughter Kata to a neighbouring prince. Ends in 1170, when the Eldiguzid amirs took Baghaberd, the last stronghold of the kingdom. '
         'Precision circa. ' + T_A[0] + '987 (Stephen Orbelian\'s history from the Tatev archives; inscriptions of the 990s).')
SY_ZH = ('S184 C144。休尼克（巴赫克）亚美尼亚王国，都卡潘。' + (
         '以987年为始：时巴赫克之萨哈克之子斯姆巴特王子于阿尼衰弱之际、借拉瓦德家阿布勒·海加之助称王；阿布勒·海加卒（988年）后其奉亚美尼亚斯姆巴特二世为宗主，从其出征。加吉克一世夺其附庸之瓦约茨佐尔等地；'
         '瓦萨克（998—1040年）与斯姆巴特二世（1040—1044年）保有自身之继承、税收与征战（1040年遣兵助洛里抗沙达德家）（S197 D4 a）。' if A4 else
         '巴赫克之萨哈克之子斯姆巴特987年加冕之王国为阿尼之附庸，从巴格拉特家之军；计数始于1045年，时阿尼之宗主权终结（S197 D4 b）。名义起始：987年（斯姆巴特一世加冕）。')
         + '1045年后诸王自主；马利克沙之军取其边地（1064年），并为塞内凯里姆（1072—1094年）之后盾。塞尔柱人取卡潘（1103年）、沃罗特恩（1104年）与布根（1105年）；格里戈尔二世无男嗣，以其女卡塔嫁邻近王公。'
         '1170年埃尔迪居兹家诸埃米尔取该国末一要塞巴哈贝尔德而终。精度约数。' + T_A[1] + '987年（斯捷潘诺斯·奥尔贝良据塔特夫档案所撰之史与990年代之铭文）。')
SY_PH = ([P(987, 1045, 'Smbat I, Vasak and Smbat II', '斯姆巴特一世、瓦萨克与斯姆巴特二世',
            'From Smbat I\'s coronation (987): vassalage to Ani, the losses to Gagik I, Tatev and the troops for Lori, Smbat II, until the fall of Ani (1045).',
            '自斯姆巴特一世加冕（987年）起：附庸于阿尼，失地于加吉克一世，塔特夫与援洛里之兵，斯姆巴特二世，至阿尼之陷（1045年）止。'),
          P(1045, 1103, 'Grigor I and Senekerim', '格里戈尔一世与塞内凯里姆',
            'From the fall of Ani (1045): Grigor I, the Seljuk raids (1064), Senekerim under Malik-Shah, until the fall of Kapan (1103).',
            '自阿尼之陷（1045年）起：格里戈尔一世，塞尔柱之侵（1064年），马利克沙下之塞内凯里姆，至卡潘陷落（1103年）止。')] if A4 else
         [P(1045, 1103, 'Grigor I and Senekerim', '格里戈尔一世与塞内凯里姆',
            'From the end of Ani\'s overlordship (1045): the Seljuk raids (1064), Senekerim under Malik-Shah, until the fall of Kapan (1103).',
            '自阿尼宗主权之终（1045年）起：塞尔柱之侵（1064年），马利克沙下之塞内凯里姆，至卡潘陷落（1103年）止。')]) + [
         P(1103, 1170, 'Grigor II and the fall of Baghaberd', '格里戈尔二世与巴哈贝尔德之陷',
           'From the fall of Kapan (1103): Grigor II at Baghaberd between the Georgians and the Seljuk amirs, until the Eldiguzid capture of Baghaberd (1170).',
           '自卡潘陷落（1103年）起：格里戈尔二世据巴哈贝尔德，周旋于格鲁吉亚与塞尔柱诸埃米尔之间，至埃尔迪居兹家取巴哈贝尔德（1170年）止。')]
SYU = add('syu', {'evidence_tier': 'A', 'present_day_codes': 'ARM;AZE', 'name_en': 'Kingdom of Syunik', 'name_zh': '休尼克王国', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Kingdom of Syunik', 'wikidata': 'Q3653113', 'founder_en': 'Smbat I of Syunik', 'founder_zh': '休尼克之斯姆巴特一世'},
          [SP(987 if A4 else 1045, 1170, W, SY_EN, SY_ZH, sp='circa' if A4 else 'exact')], SY_PH, W, TAG[0] + 'S184 C144 (D4 start)')
# Kaysites of Manzikert (D7 a)
if A7:
    KY_EN = ('S184 C133 (tested; S197 D7 a). The Arab Kaysite emirs of the Banu Sulaym at Manzikert in Apahunik. Starts c. 860, when Abu\'l-Ward took Manzikert after Bugha\'s campaign had '
             'broken the Armenian princes; he took Ahlat from the prince of Taron and led the Arab coalition against the Bagratids (late 870s). His grandsons held the emirate jointly, rebelled '
             'against Smbat I and paid him tribute, took Berkri from the Uthmanids and paid tribute to Byzantium; from 940 they were vassals of Sayf al-Dawla with their own succession. Abu\'l-Ward II '
             'reunited the lands before 952. Ends in 964, when he was murdered by Sayf al-Dawla\'s ghulam Nadja, whose brothers the Hamdanid then captured (966). Precision circa, certainty disputed. '
             + T_A[0] + 'the 870s (Armenian historians; Constantine Porphyrogenitus later).')
    KY_ZH = ('S184 C133（检验；S197 D7 a）。苏莱姆部之阿拉伯凯斯家埃米尔，据阿帕胡尼克之曼齐刻尔特。以约860年为始：时布哈之役削弱亚美尼亚诸王公后，阿布勒·瓦尔德取曼齐刻尔特；其自塔隆王公手中取阿赫拉特，并率阿拉伯联盟抗巴格拉特家（870年代末）。'
             '其诸孙共治该埃米尔国，叛斯姆巴特一世而后向其纳贡，自奥斯曼家手中取贝尔克里，并向拜占庭纳贡；940年起为赛义夫·道拉之附庸而自主继承。阿布勒·瓦尔德二世于952年前重新统一其地。'
             '964年其为赛义夫·道拉之古拉姆纳贾所杀而终，后哈姆丹家擒纳贾诸弟（966年）。精度约数，确定性有争议。' + T_A[1] + '870年代（亚美尼亚史家；后有君士坦丁七世）。')
    KAY = add('kay', {'evidence_tier': 'A', 'present_day_codes': 'TUR', 'name_en': 'Kaysite emirate', 'name_zh': '凯斯家埃米尔国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Kaysites', 'wikidata': 'Q3194420', 'founder_en': 'Abu\'l-Ward', 'founder_zh': '阿布勒·瓦尔德'},
              [SP(860, 964, W, KY_EN, KY_ZH, cert='disputed')],
              [P(860, 940, 'Abu\'l-Ward and his grandsons', '阿布勒·瓦尔德及其诸孙',
                 'From Abu\'l-Ward at Manzikert (c. 860): the Arab coalition, tribute to Smbat I, Berkri and tribute to Byzantium, until Sayf al-Dawla at Ahlat (940).',
                 '自阿布勒·瓦尔德据曼齐刻尔特（约860年）起：阿拉伯联盟，向斯姆巴特一世纳贡，贝尔克里与向拜占庭纳贡，至赛义夫·道拉至阿赫拉特（940年）止。'),
               P(940, 964, 'Under the Hamdanids', '哈姆丹家治下',
                 'From the homage to Sayf al-Dawla (940): Abu Salim, Ahmad and Abu\'l-Ward II, until Abu\'l-Ward\'s murder (964).',
                 '自向赛义夫·道拉称臣（940年）起：阿布·萨利姆、艾哈迈德与阿布勒·瓦尔德二世，至阿布勒·瓦尔德遇害（964年）止。')],
              W, TAG[0] + 'S184 C133 (D7 a)')
# Principality of Kakheti (D2 b)
PK_EN = ('S184 C128. The principality (chorepiscopate) of Kakheti in eastern Georgia, formed by the highland Tsanars and the princes of Kakheti and Gardabani against the Arabs. Starts c. 787, '
         'when Grigol, the first chorepiscopus, separated from the Principality of Iberia after the death of Juansher and took Shida Kartli up to the Ksani. The chorepiscopi were elected by the '
         'nobles (Vache Kvabulidze, the Donauri) until Padla I of the Arevmaneli (881) and Kvirike I (893) made the office hereditary; they fought the Arabs of Tbilisi, Abkhazia, Hereti and the '
         'Bagratids, and Kvirike II and David took Hereti and fortresses in Kartli. ')
PK_ZH = ('S184 C128。格鲁吉亚东部之卡赫季公国（主教公国），由山地查纳尔人与卡赫季、加尔达巴尼诸王公抗阿拉伯人而成。以约787年为始：时首任主教公格里戈尔于朱安舍尔卒后脱离伊比利亚公国，取至克萨尼河之内卡尔特利。'
         '主教公由贵族选举（瓦切·克瓦布利泽、多瑙里家），至阿雷夫马内利家之帕德拉一世（881年）与克维里克一世（893年）始世袭；其与第比利斯之阿拉伯人、阿布哈兹、赫雷季及巴格拉特家交战，克维里克二世与大卫取赫雷季及卡尔特利诸堡。')
PK_PH = [P(787, 893, 'Elected chorepiscopi', '选举之主教公',
           'From Grigol (c. 787): Shida Kartli, the wars with the Arabs of Tbilisi and the elected chorepiscopi Vache, Samuel and Gabriel, until Kvirike I (893).',
           '自格里戈尔（约787年）起：内卡尔特利，与第比利斯阿拉伯人之战，选举之主教公瓦切、萨穆埃尔与加布里埃尔，至克维里克一世（893年）止。'),
         P(893, 1010, 'Kvirike I to David', '克维里克一世至大卫',
           'From Kvirike I (893): the alliance with Abkhazia against Hereti (915), Yusuf\'s invasion (914), Kvirike II and David, until Bagrat III\'s conquest (1010).',
           '自克维里克一世（893年）起：与阿布哈兹结盟攻赫雷季（915年），优素福之入侵（914年），克维里克二世与大卫，至巴格拉特三世之征服（1010年）止。')]
if not A2:
    PKA = add('pka', {'evidence_tier': 'A', 'present_day_codes': 'GEO', 'name_en': 'Principality of Kakheti', 'name_zh': '卡赫季公国', 'qualifier_en': '', 'qualifier_zh': '',
                      'enwiki': 'Principality of Kakheti', 'wikidata': 'Q12865680', 'founder_en': 'Grigol of Kakheti', 'founder_zh': '卡赫季之格里戈尔'},
              [SP(787, 1010, 'enwiki;' + ILKA, PK_EN + 'Ends in 1010, when Bagrat III conquered Kakheti and captured Kvirike III; the kingdom of Kakheti-Hereti that Kvirike restored in '
                  '1014 is P00454 (S197 D2 b). Precision circa. ' + T_A[0] + 'the 9th century (Armenian and Arabic sources; the Georgian annals compiled later).',
                  PK_ZH + '1010年巴格拉特三世征服卡赫季、擒克维里克三世而终；克维里克1014年复兴之卡赫季-赫雷季王国为P00454（S197 D2 b）。精度约数。' + T_A[1] + '9世纪（亚美尼亚与阿拉伯史料；格鲁吉亚编年史成书较晚）。',
                  ep='exact')], PK_PH, 'enwiki;' + ILKA, TAG[0] + 'S184 C128 (D2 b)')

# ------------------------------------------------------------------ 1b. names
NAMES = [(SHI, 'historiographic', 'Shirvanshahs', '希尔万沙王朝', '', '', 'The dynasties of the Shirvanshahs (Yazidids, Kasranids, Darbandids)', '希尔万沙诸王朝（亚兹德家、卡斯兰家、杰尔宾特家）'),
         (ARM, 'conventional', 'Kingdom of Ani', '阿尼王国', '961', '1045', 'After the capital from 961', '依其961年起之都城'),
         (KAR, 'conventional', 'Kingdom of Kars', '卡尔斯王国', '', '', 'After the capital', '依其都城'),
         (LOR, 'conventional', 'Kingdom of Lori', '洛里王国', '', '', 'After the fortress of Lori; also the Kiurikian kingdom', '依洛里堡；亦称基乌里克王国'),
         (SYU, 'conventional', 'Kingdom of Kapan', '卡潘王国', '', '', 'After the capital', '依其都城'),
         (IBE, 'historiographic', 'Tao-Klarjeti', '陶-克拉尔杰蒂', '', '', 'After the core lands of the Bagratids of Iberia', '依伊比利亚巴格拉特家之核心地区')]
if A2:
    NAMES.append((KAK, 'conventional', 'Principality of Kakheti', '卡赫季公国', '787', '1010', 'The chorepiscopate before the royal title (S197 D2 a)', '称王以前之主教公国（S197 D2 a）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Kingdom of Abkhazia (P00321)
AB_EN = ('The Kingdom of the Abkhazians in western Georgia, with its capital at Anacopia and from 786 at Kutaisi. Starts c. 778, when Leon II, hereditary archon of Abasgia under Byzantium since '
         '767 and grandson of a Khazar khagan, won full independence with Khazar help after acquiring Lazica, took the title of king and divided the realm into eight duchies. Byzantium still gave its '
         'kings the court title exousiastes, a formality. George I and the Shavliani usurpers (871–887) were followed by Bagrat I; Constantine III annexed much of Kartli (c. 908) and held Kakheti and '
         'Hereti for a time; George II (923–957) Christianised Alania. Civil war under Demetrius III and Theodosius III the Blind ended when the Bagratid Bagrat, Theodosius\'s nephew, took the throne '
         '(978). Ends in 1008, when Bagrat inherited the Kingdom of the Iberians from his father Gurgen and the two crowns formed the Kingdom of Georgia (P00445). Nominal start: c. 550 (the archons '
         'of Abasgia under Lazica and Byzantium; S184 C119). Reign dates follow enwiki\'s articles; Toumanoff\'s chronology differs by a few years after 871. ' + T_A[0] + 'the 9th century (Byzantine '
         'sources; the Divan of the Abkhazian Kings is later).')
AB_ZH = ('格鲁吉亚西部之阿布哈兹王国，都阿纳科皮亚，786年起都库塔伊西。以约778年为始：时自767年起为拜占庭下阿巴斯吉亚世袭执政官、可萨可汗之外孙利昂二世，于取拉齐卡后借可萨之助获完全独立，称王，分国为八公国。'
         '拜占庭仍授其王宫廷称号“统治者”（exousiastes），仅为形式。乔治一世与沙夫利阿尼家篡位者（871—887年）之后为巴格拉特一世；君士坦丁三世吞并卡尔特利大部（约908年），一度据卡赫季与赫雷季；乔治二世（923—957年）使阿兰人基督教化。'
         '德米特里三世与盲者狄奥多西三世时之内战，以狄奥多西之甥、巴格拉特家之巴格拉特即位（978年）告终。1008年巴格拉特继其父古尔根之伊比利亚人王国、二冠合为格鲁吉亚王国（P00445）而终。'
         '名义起始：约550年（拉齐卡与拜占庭下之阿巴斯吉亚执政官；S184 C119）。在位年份依英文维基各条目；图马诺夫之年表于871年后相差数年。' + T_A[1] + '9世纪（拜占庭史料；《阿布哈兹诸王名录》较晚）。')
d.set_polity(ABK, enwiki='Kingdom of Abkhazia', wikidata='Q325493', founder_en='Leon II', founder_zh='利昂二世', present_day_codes='GEO;RUS', source=W + ';' + KNAB)
SPN(ABK, 1, 'enwiki;' + KNAB, AB_EN, AB_ZH, start=778, end=1008, start_precision='circa', end_precision='exact', certainty='probable')
rp(ABK, [P(778, 864, 'Leon II to Demetrius II', '利昂二世至德米特里二世',
           'From Leon II\'s independence (c. 778): the eight duchies, Kutaisi (786), Theodosius II and Demetrius II, until George I (864).',
           '自利昂二世独立（约778年）起：八公国，库塔伊西（786年），狄奥多西二世与德米特里二世，至乔治一世（864年）止。'),
         P(864, 923, 'George I to Constantine III', '乔治一世至君士坦丁三世',
           'From George I (864): the Shavliani usurpers, Bagrat I, Constantine III\'s annexation of Kartli and his hold on Kakheti and Hereti, until his death (923).',
           '自乔治一世（864年）起：沙夫利阿尼家篡位者，巴格拉特一世，君士坦丁三世吞并卡尔特利并控制卡赫季与赫雷季，至其卒（923年）止。'),
         P(923, 975, 'George II to Demetrius III', '乔治二世至德米特里三世',
           'From George II\'s accession (923): the conversion of Alania, the loss of Kakheti and Hereti under Leon III, the revolts under Demetrius III, until his death (975).',
           '自乔治二世即位（923年）起：阿兰人改宗，利昂三世时失卡赫季与赫雷季，德米特里三世时之叛乱，至其卒（975年）止。'),
         P(975, 1008, 'Theodosius III and Bagrat', '狄奥多西三世与巴格拉特',
           'From Theodosius III (975): civil war, Bagrat\'s accession with David III of Tao (978), until the union with Iberia (1008).',
           '自狄奥多西三世（975年）起：内战，巴格拉特借陶之大卫三世即位（978年），至与伊比利亚合并（1008年）止。')], src='enwiki;' + KNAB)

# Kingdom of the Iberians (P00360; D1)
IB_EN = ('The Bagratid realm of Tao-Klarjeti and Iberia (Kartli), with its seat at Artanuji. ' + (
         'Starts in 813, when Ashot I the Great, lord of Tao since 786, made himself presiding prince of Iberia; the caliphate and Byzantium recognised him, and the emperor made him kouropalates, '
         'which was investiture, while the house ruled its patrimony by inheritance and fought the Arabs of Tbilisi, the Kakhetians and Abkhazia on its own (S197 D1 a). His sons divided the '
         'patrimony (830): the line of Bagrat I in Lower Tao kept the presiding princedom, and Adarnase IV, prince of Lower Tao from 881, defeated Nasra and took the title King of the Iberians '
         '(888), a phase (labels never decide a split; Cliopatria starts the kingdom at 814). Nominal start: 786 (Ashot I in Tao). ' if A1 else
         'Starts in 888, when Adarnase IV, prince of Lower Tao, defeated Nasra and took the title King of the Iberians, restoring the Iberian kingship (S197 D1 b). Nominal start: 813 (Ashot I '
         'the Great, presiding prince of Iberia, recognised by the caliphate and Byzantium; his line held Lower Tao and the presiding princedom 830–888). ')
         + 'David II, Sumbat I and Bagrat II reigned in Kartli and Lower Tao while the dukes of Upper Tao and Klarjeti held their own lands; David III of Tao made Gurgen king of kings (994) and '
         'his son Bagrat heir of Abkhazia. Ends in 1008, when Gurgen died and Bagrat united the Kingdom of the Iberians with Abkhazia as the Kingdom of Georgia (P00445). ' + T_A[0] +
         ('813 (Byzantine and Arabic sources; the Georgian annals of Sumbat Davitis-dze are of the 11th century).' if A1 else '888 (Byzantine sources and inscriptions).'))
IB_ZH = ('陶-克拉尔杰蒂与伊比利亚（卡尔特利）之巴格拉特家国家，驻阿尔达努吉。' + (
         '以813年为始：时自786年起为陶之领主之大阿绍特一世自立为伊比利亚首席亲王；哈里发国与拜占庭承认之，皇帝授以宫廷总管（kouropalates）之衔，此为册封，而其家世袭领有祖产，自主与第比利斯阿拉伯人、卡赫季人及阿布哈兹交战（S197 D1 a）。'
         '其诸子分祖产（830年）：下陶之巴格拉特一世一系保有首席亲王之位，881年起为下陶亲王之阿达纳塞四世败纳斯拉，称伊比利亚人之王（888年），此为一阶段（称号从不决定分合；Cliopatria以814年为该国之始）。名义起始：786年（阿绍特一世据陶）。' if A1 else
         '以888年为始：时下陶亲王阿达纳塞四世败纳斯拉，称伊比利亚人之王，复兴伊比利亚王权（S197 D1 b）。名义起始：813年（大阿绍特一世为伊比利亚首席亲王，受哈里发国与拜占庭承认；其一系于830—888年保有下陶与首席亲王之位）。')
         + '大卫二世、苏姆巴特一世与巴格拉特二世治卡尔特利与下陶，上陶与克拉尔杰蒂之公爵自有其地；陶之大卫三世立古尔根为众王之王（994年），并立其子巴格拉特为阿布哈兹之继承人。1008年古尔根卒、巴格拉特合伊比利亚人王国与阿布哈兹为格鲁吉亚王国（P00445）而终。' + T_A[1] +
         ('813年（拜占庭与阿拉伯史料；苏姆巴特·达维蒂斯泽之格鲁吉亚编年史为11世纪）。' if A1 else '888年（拜占庭史料与铭文）。'))
d.set_polity(IBE, enwiki='Kingdom of the Iberians', wikidata='Q154816', founder_en='Ashot I of Iberia' if A1 else 'Adarnase IV of Iberia', founder_zh='伊比利亚之阿绍特一世' if A1 else '伊比利亚之阿达纳塞四世',
             present_day_codes='TUR;GEO', source=W + ';' + KNAB)
SPN(IBE, 1, W, IB_EN, IB_ZH, start=813 if A1 else 888, end=1008, start_precision='exact', end_precision='exact', certainty='probable')
rp(IBE, ([P(813, 830, 'Ashot I the Great', '大阿绍特一世',
            'From Ashot I\'s presiding princedom (813): the wars with the Arabs of Tbilisi and Kakheti, the kouropalates title, until his death and the division of the patrimony (830).',
            '自阿绍特一世为首席亲王（813年）起：与第比利斯阿拉伯人及卡赫季之战，宫廷总管之衔，至其卒及分祖产（830年）止。'),
          P(830, 888, 'Bagrat I, David I and Adarnase IV as princes', '巴格拉特一世、大卫一世与阿达纳塞四世为亲王',
            'From the division of 830: Lower Tao with the presiding princedom, Bugha\'s campaign (853), the struggles with Abkhazia and Kakheti, until Adarnase IV\'s royal title (888).',
            '自830年分产起：下陶与首席亲王之位，布哈之役（853年），与阿布哈兹及卡赫季之争，至阿达纳塞四世称王（888年）止。')] if A1 else []) + [
         P(888, 937, 'Adarnase IV and David II', '阿达纳塞四世与大卫二世',
           ('From the royal title (888): ' if A1 else 'From the restoration of the kingship (888): ') + 'the Sajid invasion (914), Abkhazian pressure on Kartli, until David II\'s death (937).',
           ('自称王（888年）起：' if A1 else '自王权复兴（888年）起：') + '萨吉家之入侵（914年），阿布哈兹对卡尔特利之压力，至大卫二世卒（937年）止。'),
         P(937, 994, 'Sumbat I and Bagrat II', '苏姆巴特一世与巴格拉特二世',
           'From Sumbat I\'s accession (937): Lower Tao regained (954), Bagrat II beside David III of Tao, until Gurgen\'s elevation (994).',
           '自苏姆巴特一世即位（937年）起：收复下陶（954年），巴格拉特二世辅陶之大卫三世，至古尔根受立（994年）止。'),
         P(994, 1008, 'Gurgen king of kings', '众王之王古尔根',
           'From Gurgen\'s elevation (994): David III\'s Byzantine bequest (1000–1001), Bagrat in Abkhazia and Kartli, until Gurgen\'s death and the union (1008).',
           '自古尔根受立（994年）起：大卫三世遗赠拜占庭（1000—1001年），巴格拉特据阿布哈兹与卡尔特利，至古尔根卒与合并（1008年）止。')])

# Kingdom of Hereti (P00364; D3)
HE_EN = ('The kingdom of Hereti on the Iberian–Albanian frontier, with its seat at Shakki. Starts in 893, when Prince Grigol Hamam, grandson of Sahl Smbatean, was crowned king; before then the '
         'princes held Hereti under the caliph (Sahl was arrested and sent to Baghdad). Adarnase Patrikios recovered the towns Kakheti and Abkhazia took in 915; under Ishkhanik Hereti paid tribute '
         'to the Sallarids until c. 950, and Queen Dinar led its conversion to the Georgian church. John Senekerim annexed the right bank of Albania and styled himself King of the Tsanars. ' + (
         'Ends c. 1010, when Bagrat III conquered Hereti after the Heretian nobles had invited David of Kakheti; Queen Dinar submitted to Bagrat (Rayfield) and Kvirike III of Kakheti absorbed Hereti '
         'after 1014. The chronology after 951 follows Toumanoff (Ishkhanik to c. 965, alive in 962; John c. 965–995) (S197 D3 a). ' if A3 else
         'Ends in 959, when John Senekerim died without an heir and Kvirike II of Kakheti annexed his lands (Papuashvili; S197 D3 b); the Queen Dinar of the 1010s in later lists is not counted. ')
         + 'Nominal start: 822 (Sahl Smbatean declared himself Shah of Arran under the caliph). ' + T_A[0] + 'the 10th century (Movses Kaghankatvatsi, Hovhannes Draskhanakerttsi).')
HE_ZH = ('伊比利亚—阿尔巴尼亚边境之赫雷季王国，驻沙基。以893年萨赫尔·斯姆巴蒂扬之孙格里戈尔·哈马姆王子加冕为始；此前诸王公于哈里发下领有赫雷季（萨赫尔被捕、解往巴格达）。'
         '阿达纳塞·帕特里基奥斯收复915年为卡赫季与阿布哈兹所夺之城；伊什哈尼克时赫雷季向萨拉里家纳贡至约950年，迪纳尔王后主导其改宗格鲁吉亚教会。约翰·塞内凯里姆吞并阿尔巴尼亚右岸，自称查纳尔人之王。' + (
         '约1010年赫雷季贵族招卡赫季之大卫后、巴格拉特三世征服赫雷季而终；迪纳尔王后臣服巴格拉特（雷菲尔德），1014年后卡赫季之克维里克三世并赫雷季。951年后之年表依图马诺夫（伊什哈尼克至约965年，962年尚在；约翰约965—995年）（S197 D3 a）。' if A3 else
         '959年约翰·塞内凯里姆无嗣而卒、卡赫季之克维里克二世吞并其地而终（帕普阿什维利；S197 D3 b）；后出名录中1010年代之迪纳尔王后不计。')
         + '名义起始：822年（萨赫尔·斯姆巴蒂扬于哈里发下自称阿兰沙）。' + T_A[1] + '10世纪（莫夫谢斯·卡甘卡特瓦齐、霍万内斯·德拉斯哈纳克尔特齐）。')
d.set_polity(HER, enwiki='Kingdom of Hereti', wikidata='Q187461', founder_en='Grigol Hamam', founder_zh='格里戈尔·哈马姆', present_day_codes='AZE;GEO', source=W)
SPN(HER, 1, W, HE_EN, HE_ZH, start=893, end=1010 if A3 else 959, start_precision='exact', end_precision='circa' if A3 else 'exact', certainty='disputed')
rp(HER, [P(893, 943, 'Grigol Hamam and Adarnase', '格里戈尔·哈马姆与阿达纳塞',
           'From Grigol Hamam\'s coronation (893): the wars with Kakheti and Abkhazia (915) and the loss of Albania to the Sallarids, until Adarnase\'s death (943).',
           '自格里戈尔·哈马姆加冕（893年）起：与卡赫季及阿布哈兹之战（915年），阿尔巴尼亚失于萨拉里家，至阿达纳塞卒（943年）止。')] + (
         [P(943, 995, 'Ishkhanik and John Senekerim', '伊什哈尼克与约翰·塞内凯里姆',
            'From Ishkhanik\'s accession (943): Sallarid tribute until c. 950, Queen Dinar\'s conversion of Hereti, John Senekerim King of the Tsanars, until his death (c. 995).',
            '自伊什哈尼克即位（943年）起：向萨拉里家纳贡至约950年，迪纳尔王后使赫雷季改宗，查纳尔人之王约翰·塞内凯里姆，至其卒（约995年）止。'),
          P(995, 1010, 'Queen Dinar and the Kakhetian claim', '迪纳尔王后与卡赫季之争',
            'From John Senekerim\'s death (c. 995): the brief Kakhetian occupation, Queen Dinar, until Bagrat III\'s conquest (c. 1010).',
            '自约翰·塞内凯里姆卒（约995年）起：卡赫季短暂占领，迪纳尔王后，至巴格拉特三世之征服（约1010年）止。')] if A3 else
         [P(943, 959, 'Ishkhanik and John Senekerim', '伊什哈尼克与约翰·塞内凯里姆',
            'From Ishkhanik\'s accession (943): Sallarid tribute until c. 950, Queen Dinar\'s conversion of Hereti, John Senekerim, until his death without heir (959).',
            '自伊什哈尼克即位（943年）起：向萨拉里家纳贡至约950年，迪纳尔王后使赫雷季改宗，约翰·塞内凯里姆，至其无嗣而卒（959年）止。')]))

# Bagratid Armenia (P00359)
AR_EN = ('The Bagratid kingdom of Armenia, with its capital at Bagaran, Shirakavan (890), Kars (929) and Ani (961). Starts in 885, when Ashot I, recognised by the caliph as prince of princes '
         'in 862, was crowned king with a crown sent by al-Mu\'tamid and was recognised by the emperor. Smbat I was captured and put to death by the Sajid Yusuf (914); Ashot II the Iron restored the '
         'kingdom and received the title shahanshah (922); Ashot III moved the capital to Ani and gave Kars to his brother Mushegh (961–963). Under Gagik I (989–1020) the kingdom reached its height; '
         'his sons Hovhannes-Smbat (at Ani) and Ashot IV (in the east) divided it (1021), and Hovhannes-Smbat willed Ani to Byzantium. Ends in 1045, when Gagik II, crowned in 1042, was summoned to '
         'Constantinople and Ani was surrendered to the Byzantines. Nominal start: 862 (Ashot prince of princes). ' + T_A[0] + '885 (Hovhannes Draskhanakerttsi; Byzantine and Arabic sources).')
AR_ZH = ('亚美尼亚巴格拉特王国，都巴加兰、希拉卡万（890年）、卡尔斯（929年）与阿尼（961年）。以885年为始：时862年受哈里发承认为众亲王之亲王之阿绍特一世，以穆阿台米德所送之冠加冕称王，并受皇帝承认。'
         '斯姆巴特一世为萨吉家优素福所擒杀（914年）；铁腕阿绍特二世复国，受“沙汉沙”之衔（922年）；阿绍特三世迁都阿尼，以卡尔斯予其弟穆舍赫（961—963年）。加吉克一世时（989—1020年）国势臻于极盛；'
         '其子霍万内斯-斯姆巴特（据阿尼）与阿绍特四世（据东部）分国（1021年），霍万内斯-斯姆巴特遗赠阿尼于拜占庭。1045年1042年加冕之加吉克二世被召至君士坦丁堡、阿尼交予拜占庭而终。'
         '名义起始：862年（阿绍特为众亲王之亲王）。' + T_A[1] + '885年（霍万内斯·德拉斯哈纳克尔特齐；拜占庭与阿拉伯史料）。')
d.set_polity(ARM, enwiki='Bagratid Armenia', wikidata='Q2622868', founder_en='Ashot I', founder_zh='阿绍特一世', present_day_codes='TUR;ARM;GEO', source=W + ';' + BRBG)
SPN(ARM, 1, 'enwiki;' + BRBG, AR_EN, AR_ZH, start=885, end=1045, start_precision='circa', end_precision='exact', certainty='probable')
rp(ARM, [P(885, 914, 'Ashot I and Smbat I', '阿绍特一世与斯姆巴特一世',
           'From Ashot I\'s coronation (885): Shirakavan, the wars with the Sajids and the Kaysites, until Smbat I\'s death at Yusuf\'s hands (914).',
           '自阿绍特一世加冕（885年）起：希拉卡万，与萨吉家及凯斯家之战，至斯姆巴特一世死于优素福之手（914年）止。'),
         P(914, 953, 'Ashot II and Abas I', '阿绍特二世与阿巴斯一世',
           'From Ashot II\'s restoration (914): the title shahanshah (922), the rival kings, Abas at Kars, until his death (953).',
           '自阿绍特二世复国（914年）起：“沙汉沙”之衔（922年），诸僭王，阿巴斯据卡尔斯，至其卒（953年）止。'),
         P(953, 1020, 'Ashot III to Gagik I', '阿绍特三世至加吉克一世',
           'From Ashot III\'s accession (953): Ani (961), the appanages of Kars and Lori, Smbat II, Gagik I\'s height, until his death (1020).',
           '自阿绍特三世即位（953年）起：阿尼（961年），卡尔斯与洛里之封国，斯姆巴特二世，加吉克一世之极盛，至其卒（1020年）止。'),
         P(1020, 1045, 'Division and the fall of Ani', '分国与阿尼之陷',
           'From Gagik I\'s death (1020): Hovhannes-Smbat and Ashot IV, the will in favour of Byzantium, Gagik II (1042), until the surrender of Ani (1045).',
           '自加吉克一世卒（1020年）起：霍万内斯-斯姆巴特与阿绍特四世，遗赠拜占庭，加吉克二世（1042年），至阿尼交出（1045年）止。')], src='enwiki;' + BRBG)

# Kingdom of Vaspurakan (P00383)
VA_EN = ('The Artsruni kingdom of Vaspurakan round Lake Van, with its seats at Van and on Aghtamar. Starts in 908, when Gagik Artsruni, prince of north-western Vaspurakan since 904, was crowned '
         'king by the Sajid Yusuf ibn Abi\'l-Saj, a Muslim overlord\'s investiture of a prince of the house that freed Vaspurakan from the Bagratid king; Gagik later broke with Yusuf and built the '
         'church of the Holy Cross on Aghtamar. The kingdom was shared among Abusahl-Hamazasp\'s three sons from 968/969, the eldest holding the crown. Ends in 1021, when Senekerim-Hovhannes, '
         'pressed by Turkic raids, ceded Vaspurakan to Basil II in exchange for Sebasteia. Nominal start: the 9th century (the Artsruni princes under the ostikans). ' + T_A[0] +
         '908 (Tovma Artsruni\'s continuator; Hovhannes Draskhanakerttsi).')
VA_ZH = ('凡湖周围之阿尔茨鲁尼家瓦斯普拉坎王国，驻凡城与阿赫塔马尔岛。以908年为始：时自904年起为瓦斯普拉坎西北部亲王之加吉克·阿尔茨鲁尼，由萨吉家优素福·本·阿比·萨吉加冕为王，此为穆斯林宗主对本家王子之册封，使瓦斯普拉坎脱离巴格拉特王；'
         '加吉克后与优素福决裂，于阿赫塔马尔建圣十字教堂。968/969年起该国由阿布萨赫尔-哈马扎斯普三子分领，长子保有王冠。1021年塞内凯里姆-霍瓦内斯迫于突厥人之侵，以瓦斯普拉坎换塞巴斯蒂亚而割予巴西尔二世而终。'
         '名义起始：9世纪（总督下之阿尔茨鲁尼诸亲王）。' + T_A[1] + '908年（托夫马·阿尔茨鲁尼之续作者；霍万内斯·德拉斯哈纳克尔特齐）。')
d.set_polity(VAS, enwiki='Kingdom of Vaspurakan', wikidata='Q5228183', founder_en='Gagik I Artsruni', founder_zh='加吉克一世·阿尔茨鲁尼', present_day_codes='TUR;IRN', source=W)
SPN(VAS, 1, W, VA_EN, VA_ZH, start=908, end=1021, start_precision='exact', end_precision='exact', certainty='probable')
rp(VAS, [P(908, 943, 'Gagik I Artsruni', '加吉克一世·阿尔茨鲁尼',
           'From Gagik\'s coronation (908): the break with Yusuf, Aghtamar and the rivalry with Ashot II, until his death (943).',
           '自加吉克加冕（908年）起：与优素福决裂，阿赫塔马尔，与阿绍特二世之争，至其卒（943年）止。'),
         P(943, 969, 'Derenik-Ashot and Abusahl-Hamazasp', '德列尼克-阿绍特与阿布萨赫尔-哈马扎斯普',
           'From Derenik-Ashot\'s accession (943): the reigns of Gagik\'s sons, until Abusahl-Hamazasp\'s death (968/969).',
           '自德列尼克-阿绍特即位（943年）起：加吉克诸子之统治，至阿布萨赫尔-哈马扎斯普卒（968/969年）止。'),
         P(969, 1003, 'Ashot-Sahak and Gurgen-Khachik', '阿绍特-萨哈克与古尔根-哈奇克',
           'From the division among the three brothers (969): Ashot-Sahak and Gurgen-Khachik, until Gurgen-Khachik\'s death (1003).',
           '自三兄弟分国（969年）起：阿绍特-萨哈克与古尔根-哈奇克，至古尔根-哈奇克卒（1003年）止。'),
         P(1003, 1021, 'Senekerim-Hovhannes', '塞内凯里姆-霍瓦内斯',
           'From Senekerim\'s accession (1003): the Turkic raids, until the cession to Basil II (1021).',
           '自塞内凯里姆即位（1003年）起：突厥人之侵，至割让于巴西尔二世（1021年）止。')])

# Kingdom of Vanand / Kars (P01407; D4)
KA_EN = ('The Bagratid kingdom of Kars (Vanand). ' + (
         'Starts in 963, when Ashot III gave Kars and Vanand to his brother Mushegh with the royal title (Britannica: 961); the kings of Kars were always kinsmen of the kings of Ani and acknowledged '
         'them as overlords, but kept their own succession, revenue and wars (S197 D4 a). ' if A4 else
         'Mushegh, brother of Ashot III, received Kars and Vanand with the royal title in 963 as a vassal of Ani; the count starts in 1045, when Ani fell to Byzantium and the title king of kings passed '
         'to Kars (S197 D4 b). Nominal start: 963 (Mushegh\'s appanage kingdom). ')
         + 'After 1045 Gagik-Abas held Kars alone; when Alp Arslan took Ani (1064) he paid homage to the sultan. Ends in 1065, when Gagik-Abas ceded Kars to Byzantium in exchange for lands in '
         'Cappadocia. ' + T_A[0] + '963 (Armenian historians; Matthew of Edessa).')
KA_ZH = ('巴格拉特家之卡尔斯（瓦南德）王国。' + (
         '以963年为始：时阿绍特三世以卡尔斯与瓦南德予其弟穆舍赫并授王号（不列颠百科：961年）；卡尔斯诸王皆阿尼诸王之亲属，奉之为宗主，然保有自身之继承、税收与征战（S197 D4 a）。' if A4 else
         '阿绍特三世之弟穆舍赫963年以阿尼附庸身份受卡尔斯与瓦南德及王号；计数始于1045年，时阿尼陷于拜占庭、众王之王之号转归卡尔斯（S197 D4 b）。名义起始：963年（穆舍赫之封国）。')
         + '1045年后加吉克-阿巴斯独据卡尔斯；阿尔斯兰取阿尼（1064年）时其向苏丹称臣。1065年加吉克-阿巴斯以卡尔斯换卡帕多细亚之地而割予拜占庭而终。' + T_A[1] + '963年（亚美尼亚史家；埃德萨的马修）。')
d.set_polity(KAR, enwiki='Kingdom of Vanand', wikidata='Q4216094', founder_en='Mushegh of Kars', founder_zh='卡尔斯之穆舍赫', present_day_codes='TUR', source=W + ';' + BRBG)
SPN(KAR, 1, 'enwiki;' + BRBG, KA_EN, KA_ZH, start=963 if A4 else 1045, end=1065, start_precision='exact', end_precision='exact', certainty='probable')
rp(KAR, ([P(963, 1029, 'Mushegh and Abas', '穆舍赫与阿巴斯',
            'From Mushegh\'s kingdom (963): Kars beside Ani, Abas\'s long reign, until his death (1029).',
            '自穆舍赫立国（963年）起：卡尔斯与阿尼并立，阿巴斯之长久在位，至其卒（1029年）止。'),
          P(1029, 1065, 'Gagik-Abas', '加吉克-阿巴斯',
            'From Gagik-Abas\'s accession (1029): the fall of Ani (1045), the homage to Alp Arslan (1064), until the cession to Byzantium (1065).',
            '自加吉克-阿巴斯即位（1029年）起：阿尼之陷（1045年），向阿尔斯兰称臣（1064年），至割予拜占庭（1065年）止。')] if A4 else
         [P(1045, 1065, 'Gagik-Abas king of kings', '众王之王加吉克-阿巴斯',
            'The whole polity: from the fall of Ani (1045): Gagik-Abas alone at Kars, the homage to Alp Arslan (1064), until the cession to Byzantium (1065).',
            '整个政权：自阿尼之陷（1045年）起：加吉克-阿巴斯独据卡尔斯，向阿尔斯兰称臣（1064年），至割予拜占庭（1065年）止。')]))

# Kingdom of Tashir-Dzoraget / Lori (P00434; D4, D8)
LO_EN = ('The Kiurikian kingdom of Tashir-Dzoraget (Lori), a branch of the Bagratids, with its seats at Matsnaberd and the fortress of Lori. ' + (
         'Starts c. 979, when Gurgen (Kiurike I), son of Ashot III, was made king of Tashir and Dzoraget (dates from 966 to 988 are given; enwiki 979). David Anhoghin rebelled against his uncle '
         'Gagik I, lost and regained lands, and fought the Shaddadids of Ganja on his own (S197 D4 a). ' if A4 else
         'The kingdom of Gurgen (Kiurike I), son of Ashot III, made king c. 979 as a vassal of Ani; the count starts in 1045, when Ani fell (S197 D4 b). Nominal start: c. 979. ')
         + 'Kiurike II became a tributary of Alp Arslan (1065) but kept his kingdom. ' + (
         'Ends in 1113, when the Seljuks had conquered Lori over two years and David II and Abas left for Tavush and Matsnaberd; the Kiurikian princes there acknowledged David IV (S197 D8 a). '
         if A8 else
         'The Seljuks conquered Lori (1111–1113) and David II and Abas moved to Tavush and Matsnaberd, where the same house fought the emirs of Ganja. Ends c. 1145, when the principality of Tavush '
         'came to an end (S197 D8 b). ')
         + T_A[0] + 'the 10th century (Stephen of Taron; inscriptions).')
LO_ZH = ('巴格拉特家旁支基乌里克家之塔希尔-佐拉盖特（洛里）王国，驻马茨纳贝尔德与洛里堡。' + (
         '以约979年为始：时阿绍特三世之子古尔根（基乌里克一世）受立为塔希尔与佐拉盖特之王（所载年份自966至988年不等；英文维基作979年）。大卫·安霍金叛其叔加吉克一世，失地复得，并自主与占贾沙达德家交战（S197 D4 a）。' if A4 else
         '阿绍特三世之子古尔根（基乌里克一世）约979年以阿尼附庸身份受立为王；计数始于1045年，时阿尼陷落（S197 D4 b）。名义起始：约979年。')
         + '基乌里克二世向阿尔斯兰纳贡（1065年）而保其国。' + (
         '1113年塞尔柱人经两年征服洛里、大卫二世与阿巴斯迁往塔武什与马茨纳贝尔德而终；其地之基乌里克诸王公奉大卫四世（S197 D8 a）。' if A8 else
         '塞尔柱人征服洛里（1111—1113年），大卫二世与阿巴斯迁往塔武什与马茨纳贝尔德，同一家族于该地与占贾诸埃米尔交战。约1145年塔武什公国告终而终（S197 D8 b）。')
         + T_A[1] + '10世纪（塔隆的斯捷潘诺斯；铭文）。')
d.set_polity(LOR, enwiki='Kingdom of Tashir-Dzoraget', wikidata='Q112745', founder_en='Kiurike I', founder_zh='基乌里克一世', present_day_codes='ARM;AZE;GEO', source=W)
SPN(LOR, 1, W, LO_EN, LO_ZH, start=979 if A4 else 1045, end=1113 if A8 else 1145, start_precision='circa' if A4 else 'exact', end_precision='exact' if A8 else 'circa', certainty='probable' if A8 else 'disputed')
LO_PH = ([P(979, 1048, 'Kiurike I and David Anhoghin', '基乌里克一世与大卫·安霍金',
            'From Kiurike I\'s kingdom (c. 979): David Anhoghin\'s revolt against Gagik I and his wars with the Shaddadids, until his death (1048).',
            '自基乌里克一世立国（约979年）起：大卫·安霍金叛加吉克一世及其与沙达德家之战，至其卒（1048年）止。'),
          P(1048, 1113, 'Kiurike II, David II and Abas', '基乌里克二世、大卫二世与阿巴斯',
            'From Kiurike II\'s accession (1048): tribute to Alp Arslan, the joint rule of David II and Abas (1089), until the loss of Lori (1113).',
            '自基乌里克二世即位（1048年）起：向阿尔斯兰纳贡，大卫二世与阿巴斯共治（1089年），至失洛里（1113年）止。')] if A4 else
         [P(1045, 1113, 'Kiurike II, David II and Abas', '基乌里克二世、大卫二世与阿巴斯',
            'From the fall of Ani (1045): David Anhoghin\'s last years, Kiurike II\'s tribute to Alp Arslan, David II and Abas, until the loss of Lori (1113).',
            '自阿尼之陷（1045年）起：大卫·安霍金之晚年，基乌里克二世向阿尔斯兰纳贡，大卫二世与阿巴斯，至失洛里（1113年）止。')])
if not A8:
    LO_PH.append(P(1113, 1145, 'Tavush and Matsnaberd', '塔武什与马茨纳贝尔德',
                   'From the loss of Lori (1113): the Kiurikians at Tavush and Matsnaberd, the wars with Ganja, until the end of the principality (c. 1145).',
                   '自失洛里（1113年）起：基乌里克家据塔武什与马茨纳贝尔德，与占贾之战，至该公国之终（约1145年）止。'))
rp(LOR, LO_PH)

# Kakheti (P00454; D2)
KK2_EN = ('After a gap (1010–1014: Bagrat III held Kakheti and Hereti), the nobles of Kakheti and Hereti restored Kvirike III, who took the title King of Kakheti and Hereti and absorbed Hereti; '
          'he defeated the Alan king Urdure (c. 1029). The span ends with his murder (1037).')
KK2_ZH = ('经中断（1010—1014年：巴格拉特三世据卡赫季与赫雷季）后，卡赫季与赫雷季贵族复立克维里克三世，其称卡赫季与赫雷季之王并吞赫雷季；败阿兰王乌尔杜雷（约1029年）。本存续区间以其遇害（1037年）止。')
KK3_EN = ('After a gap (1037–1039: Bagrat IV annexed Kakheti), the Kakhetian nobles raised Gagik, Kvirike III\'s sister\'s son, as king; Aghsartan I accepted Alp Arslan\'s suzerainty and Islam '
          '(1068) and kept his throne. Ends in 1104, when David IV took Kakheti and Hereti and captured Aghsartan II.')
KK3_ZH = ('经中断（1037—1039年：巴格拉特四世吞并卡赫季）后，卡赫季贵族立克维里克三世之外甥加吉克为王；阿赫萨尔坦一世接受阿尔斯兰之宗主权并改奉伊斯兰教（1068年）而保其位。1104年大卫四世取卡赫季与赫雷季、擒阿赫萨尔坦二世而终。')
if A2:
    KK1_EN = (PK_EN + 'The principality continued as the kingdom of Kakheti-Hereti under the same house (Kvirike III was David\'s son), the royal title of 1014 a phase (labels never decide '
              'a split; S197 D2 a). The first span ends in 1010, when Bagrat III conquered Kakheti and captured Kvirike III. Precision circa. ' + T_A[0] + 'the 9th century (Armenian and Arabic '
              'sources; the Georgian annals compiled later).')
    KK1_ZH = (PK_ZH + '该公国在同一家族下延续为卡赫季-赫雷季王国（克维里克三世为大卫之子），1014年之王号为一阶段（称号从不决定分合；S197 D2 a）。第一存续区间止于1010年：时巴格拉特三世征服卡赫季、擒克维里克三世。精度约数。'
              + T_A[1] + '9世纪（亚美尼亚与阿拉伯史料；格鲁吉亚编年史成书较晚）。')
    d.set_polity(KAK, enwiki='Kingdom of Kakheti-Hereti', wikidata='Q7216494', founder_en='Grigol of Kakheti', founder_zh='卡赫季之格里戈尔', present_day_codes='GEO;AZE;RUS', source=W + ';' + ILKA)
    SPN(KAK, 1, 'enwiki;' + ILKA, KK1_EN, KK1_ZH, start=787, end=1104, start_precision='circa', end_precision='exact', certainty='probable')
else:
    d.set_polity(KAK, enwiki='Kingdom of Kakheti-Hereti', wikidata='Q7216494', founder_en='Kvirike III', founder_zh='克维里克三世', present_day_codes='GEO;AZE;RUS', source=W + ';' + ILKA)
    SPN(KAK, 1, 'enwiki;' + ILKA, 'The kingdom of Kakheti and Hereti, with its capital at Telavi. Starts in 1014, when the nobles of Kakheti and Hereti restored Kvirike III, son of the last '
        'chorepiscopus David, after Bagrat III\'s death; the earlier principality is P' + PKA[1:] + ' (S197 D2 b). ' + T_A[0] + '1014 (coins of Kvirike III; Armenian historians).',
        '卡赫季与赫雷季王国，都泰拉维。以1014年为始：时巴格拉特三世卒后，卡赫季与赫雷季贵族复立末代主教公大卫之子克维里克三世；此前之公国为P' + PKA[1:] + '（S197 D2 b）。' + T_A[1] + '1014年（克维里克三世之钱币；亚美尼亚史家）。',
        start=1014, end=1104, start_precision='exact', end_precision='exact', certainty='probable')
if A2:
    d.add_gap(KAK, last_year=1010, resume_year=1014, source='enwiki;' + ILKA, reason_en='S197 D2 a: Bagrat III held Kakheti 1010–1014')
d.add_gap(KAK, last_year=1037, resume_year=1039, source='enwiki;' + ILKA, reason_en='S197: Bagrat IV annexed Kakheti on Kvirike III\'s death (1037–1039)')
if A2:
    d.set_span(KAK, 1, end_precision='exact', source='enwiki;' + ILKA)
    SPN(KAK, 2, 'enwiki;' + ILKA, KK2_EN, KK2_ZH, tag=False, start=1014, end=1037, start_precision='exact', end_precision='circa', certainty='probable')
    SPN(KAK, 3, 'enwiki;' + ILKA, KK3_EN, KK3_ZH, tag=False, start=1039, end=1104, start_precision='exact', end_precision='exact', certainty='probable')
else:
    SPN(KAK, 2, 'enwiki;' + ILKA, KK3_EN, KK3_ZH, tag=False, start=1039, end=1104, start_precision='exact', end_precision='exact', certainty='probable')
KK_PH = (PK_PH if A2 else []) + [
    P(1014, 1037, 'Kvirike III the Great', '大克维里克三世',
      'The whole second span: from Kvirike III\'s restoration (1014): the royal title, Hereti absorbed, the Alan war (c. 1029), until his murder (1037).' if A2 else
      'The whole first span: from Kvirike III\'s restoration (1014): the royal title, Hereti absorbed, the Alan war (c. 1029), until his murder (1037).',
      '第二存续区间全部：自克维里克三世复位（1014年）起：王号，并赫雷季，与阿兰之战（约1029年），至其遇害（1037年）止。' if A2 else
      '第一存续区间全部：自克维里克三世复位（1014年）起：王号，并赫雷季，与阿兰之战（约1029年），至其遇害（1037年）止。'),
    P(1039, 1104, 'Gagik to Aghsartan II', '加吉克至阿赫萨尔坦二世',
      'From Gagik\'s accession (1039): the revolt of 1046–1047 with Liparit, Aghsartan I under the Seljuks (1068), Kvirike IV, until David IV\'s annexation (1104).',
      '自加吉克即位（1039年）起：1046—1047年与利帕里特共叛，塞尔柱下之阿赫萨尔坦一世（1068年），克维里克四世，至大卫四世吞并（1104年）止。')]
rp(KAK, KK_PH, src='enwiki;' + ILKA)

# Shirvanshahs (P00353; D5)
SH1_EN = ('The Shirvanshahs of Shirvan, with their capital at Shamakhi (Yazidiya) and later also Baku: the Yazidid (Mazyadid) line of the Banu Shayban until 1027, the Kasranids (the same house, '
          'Persianised) to 1382 and the Darbandids, distant kin, to 1538. Starts in 861, when after the murder of al-Mutawakkil Haytham ibn Khalid, of the Shaybani family that had governed Arminiya, '
          'made himself independent in Shirvan as Shirvanshah; his son Muhammad and grandson Haytham II followed (dates unknown), and Abu Tahir Yazid of Layzan took Shirvan from Ali ibn Haytham (917). '
          'The Shirvanshahs fought the Hashimids of Darband, the Alans, Sarir and the Rus (1030); Fariburz I paid tribute to the Seljuks from 1066/67; David IV of Georgia placed his son-in-law '
          'Manuchihr III, son of Afridun I, on the throne (1120), a foreign backing of a prince of the house. ' + (
          'David annexed western Shirvan in 1123 and left the east to Manuchihr as a Georgian protectorate; Shirvan was a virtual Georgian protectorate in the mid-12th century (Iranica) (S197 D5 a). '
          if A5 else 'The first span ends in 1123, when David IV invaded Shirvan, took Gulistan and Shamakhi, deposed Manuchihr and annexed the country (S197 D5 b). ')
          + T_A[0] + '861 (the Ta\'rikh Bab al-abwab of the 11th century in Münejjim Bashi; al-Mas\'udi).')
SH1_ZH = ('希尔万之希尔万沙，都沙马基（亚兹迪亚），后亦都巴库：谢班部之亚兹德（马兹亚德）家至1027年，卡斯兰家（同一家族，波斯化）至1382年，远亲杰尔宾特家至1538年。以861年为始：时穆塔瓦基勒遇害后，曾任阿尔米尼亚总督之谢班家之海萨姆·本·哈立德于希尔万自立为希尔万沙；'
          '其子穆罕默德与孙海萨姆二世继之（年份不详），莱赞之阿布·塔希尔·亚兹德自阿里·本·海萨姆手中取希尔万（917年）。希尔万沙与杰尔宾特之哈希姆家、阿兰人、萨里尔与罗斯人（1030年）交战；法里布尔兹一世自1066/67年起向塞尔柱纳贡；'
          '格鲁吉亚大卫四世立其婿、阿夫里敦一世之子马努切赫尔三世即位（1120年），此为外力扶立本家王子。' + (
          '大卫1123年吞并希尔万西部，以东部留予马努切赫尔为格鲁吉亚之保护国；12世纪中叶希尔万实为格鲁吉亚之保护国（伊朗百科全书）（S197 D5 a）。' if A5 else
          '第一存续区间止于1123年：时大卫四世侵希尔万，取古利斯坦与沙马基，废马努切赫尔并吞其国（S197 D5 b）。')
          + T_A[1] + '861年（明哲姆巴什所引11世纪之《打耳班史》；马苏第）。')
SHT_EN = ('Manuchihr III and Akhsitan I made Shamakhi a centre of Persian poetry (Khaqani, Falaki, Nizami\'s Layla and Majnun); after a "period of total confusion" in the records, Garshasp I paid '
          'tribute to Jalal al-Din (1225) and the Shirvanshahs became tributaries of the Mongols, the Ilkhans and at times the Golden Horde, keeping their own succession. In 1382 Ibrahim I of the '
          'Darbandid line took the throne; first Timur\'s tributary, he became independent after Timur\'s death. Khalilullah I and Farrukh Yasar built at Baku and Shamakhi. The Safavid Isma\'il I killed '
          'Farrukh Yasar (1500) and reduced Shirvan to a tributary; his sons and Ibrahim II kept their own succession and coins. Ends in 1538, when Tahmasp I\'s army deposed Shahrukh and made Shirvan '
          'a Safavid province; later pretenders (1544–1602) are not counted.')
SHT_ZH = ('马努切赫尔三世与阿赫西坦一世使沙马基成为波斯诗歌之中心（哈卡尼、法拉基、内扎米之《蕾莉与马杰农》）；史料“一片混乱”之期后，加尔沙斯普一世向札兰丁纳贡（1225年），希尔万沙成为蒙古、伊儿汗及一度金帐汗国之纳贡者，保有自身之继承。'
          '1382年杰尔宾特家之易卜拉欣一世即位；初为帖木儿之纳贡者，帖木儿死后独立。哈利卢拉一世与法鲁赫·亚萨尔于巴库与沙马基营建。萨法维之伊斯玛仪一世杀法鲁赫·亚萨尔（1500年），使希尔万沦为纳贡国；其诸子与易卜拉欣二世保有自身之继承与钱币。'
          '1538年塔赫马斯普一世之军废沙赫鲁赫、以希尔万为萨法维行省而终；其后之僭称者（1544—1602年）不计。')
d.set_polity(SHI, enwiki='Shirvanshahs', wikidata='Q17526620', founder_en='Haytham ibn Khalid', founder_zh='海萨姆·本·哈立德', present_day_codes='AZE;RUS', source=W + ';' + IRSV)
if A5:
    SPN(SHI, 1, 'enwiki;' + IRSV, SH1_EN + ' ' + SHT_EN, SH1_ZH + SHT_ZH, start=861, end=1538, start_precision='exact', end_precision='exact', certainty='probable')
else:
    SPN(SHI, 1, 'enwiki;' + IRSV, SH1_EN, SH1_ZH, start=861, end=1538, start_precision='exact', end_precision='exact', certainty='probable')
    d.add_gap(SHI, last_year=1123, resume_year=1125, source='enwiki;' + IRSV, reason_en='S197 D5 b: David IV annexed Shirvan (1123–1125)')
    d.set_span(SHI, 1, end_precision='exact', source='enwiki;' + IRSV)
    SPN(SHI, 2, 'enwiki;' + IRSV, 'After a gap (1123–1125: David IV held Shirvan), Manuchihr III recovered his throne on David\'s death (1125). ' + SHT_EN,
        '经中断（1123—1125年：大卫四世据希尔万）后，马努切赫尔三世于大卫卒后复位（1125年）。' + SHT_ZH, tag=False, start=1125, end=1538, start_precision='exact', end_precision='exact', certainty='probable')
rp(SHI, [P(861, 1027, 'Yazidids', '亚兹德家',
           'From Haytham\'s independence (861): Layzan united with Shirvan (917), the wars with Darband and the Alans, Yazid ibn Ahmad, until his death (1027).',
           '自海萨姆独立（861年）起：莱赞与希尔万合一（917年），与杰尔宾特及阿兰人之战，亚兹德·本·艾哈迈德，至其卒（1027年）止。'),
         P(1027, 1120 if A5 else 1123, 'Early Kasranids', '早期卡斯兰家',
           'From Manuchihr I (1027): Persian names, the Rus (1030), Seljuk tribute under Fariburz I (1066/67), until Afridun I\'s death ' + ('(1120).' if A5 else 'and the Georgian annexation (1123).'),
           '自马努切赫尔一世（1027年）起：波斯名号，罗斯人（1030年），法里布尔兹一世时向塞尔柱纳贡（1066/67年），至' + ('阿夫里敦一世卒（1120年）止。' if A5 else '阿夫里敦一世卒及格鲁吉亚吞并（1123年）止。')),
         P(1120 if A5 else 1125, 1225, 'Georgian protectorate and the poets', '格鲁吉亚保护国与诗人',
           ('From Manuchihr III\'s accession (1120): the Georgian campaigns (1123), ' if A5 else 'From Manuchihr III\'s restoration (1125): ') + 'Khaqani and Akhsitan I, the period of confusion, until Jalal al-Din\'s tribute (1225).',
           ('自马努切赫尔三世即位（1120年）起：格鲁吉亚之役（1123年），' if A5 else '自马努切赫尔三世复位（1125年）起：') + '哈卡尼与阿赫西坦一世，混乱之期，至向札兰丁纳贡（1225年）止。'),
         P(1225, 1382, 'Mongol and Ilkhanid tributaries', '蒙古与伊儿汗之纳贡者',
           'From Jalal al-Din\'s tribute (1225): the Mongol conquest, the Ilkhans and the Golden Horde, Kayqubad and Kavus, until Hushang\'s murder (1382).',
           '自向札兰丁纳贡（1225年）起：蒙古征服，伊儿汗与金帐汗国，凯库巴德与卡乌斯，至胡尚遇害（1382年）止。'),
         P(1382, 1500, 'Darbandids', '杰尔宾特家',
           'From Ibrahim I\'s accession (1382): Timur\'s tributary, independence after 1405, Khalilullah I and Farrukh Yasar, until Farrukh Yasar\'s death at Jabani (1500).',
           '自易卜拉欣一世即位（1382年）起：帖木儿之纳贡者，1405年后独立，哈利卢拉一世与法鲁赫·亚萨尔，至法鲁赫·亚萨尔战死于贾巴尼（1500年）止。'),
         P(1500, 1538, 'Safavid tributaries', '萨法维之纳贡者',
           'From Isma\'il I\'s invasion (1500): Bahram, Ghazi Beg and Ibrahim II, Khalilullah II married to a Safavid princess, until Tahmasp I deposed Shahrukh (1538).',
           '自伊斯玛仪一世入侵（1500年）起：巴赫拉姆、加齐·贝格与易卜拉欣二世，娶萨法维公主之哈利卢拉二世，至塔赫马斯普一世废沙赫鲁赫（1538年）止。')], src='enwiki;' + IRSV)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
KG, PR, EM, SS, CH = 'title.king', 'title.prince', 'title.emir', 'title.shirvanshah', 'title.chorepiscopus'

# --- Abkhazia (enwiki ruler articles; Toumanoff's chronology in the notes)
LA = ('enwiki "Kingdom of Abkhazia"', '英文维基“阿布哈兹王国”')
for rid, en, zh, s, e, sp, ep, cert, xe, xz in [
        ('R005928', 'Leon II', '利昂二世', 778, 828, 'circa', 'exact', 'probable', 'archon from 767; king from c. 778 (Toumanoff: 767–811)', '767年起为执政官；约778年起为王（图马诺夫：767—811年）'),
        ('R005929', 'Theodosius II', '狄奥多西二世', 828, 855, 'circa', 'circa', 'probable', '', ''),
        ('R005930', 'Demetrius II', '德米特里二世', 855, 864, 'circa', 'circa', 'probable', '', ''),
        ('R005931', 'George I', '乔治一世', 864, 871, 'circa', 'circa', 'probable', 'called Aghts\'epeli', '号“阿赫采佩利”'),
        ('R005932', 'John Shavliani', '约翰·沙夫利阿尼', 871, 873, 'circa', 'circa', 'disputed', 'usurper of the Shavliani house', '沙夫利阿尼家之篡位者'),
        ('R005933', 'Adarnase Shavliani', '阿达纳塞·沙夫利阿尼', 873, 887, 'circa', 'exact', 'disputed', 'son of John; enwiki 880–887; deposed and killed by Bagrat I', '约翰之子；英文维基作880—887年；为巴格拉特一世所废杀'),
        ('R005934', 'Bagrat I', '巴格拉特一世', 887, 894, 'exact', 'circa', 'disputed', 'son of Demetrius II; enwiki gives 882–894 (a claim from exile)', '德米特里二世之子；英文维基作882—894年（流亡中之称王）'),
        ('R005935', 'Constantine III', '君士坦丁三世', 894, 923, 'circa', 'exact', 'probable', 'annexed much of Kartli (c. 908)', '吞并卡尔特利大部（约908年）'),
        ('R005936', 'George II', '乔治二世', 923, 957, 'exact', 'exact', 'probable', 'Toumanoff 916/7–960', '图马诺夫作916/7—960年'),
        ('R005937', 'Leon III', '利昂三世', 957, 967, 'exact', 'exact', 'probable', 'Toumanoff 960–969', '图马诺夫作960—969年'),
        ('R005938', 'Demetrius III', '德米特里三世', 967, 975, 'exact', 'exact', 'probable', 'Toumanoff 969–976', '图马诺夫作969—976年'),
        ('R005939', 'Theodosius III the Blind', '盲者狄奥多西三世', 975, 978, 'circa', 'exact', 'probable', 'deposed in favour of his nephew Bagrat (978)', '被废，让位于其甥巴格拉特（978年）'),
        ('R005940', 'Bagrat II', '巴格拉特二世', 978, 1008, 'exact', 'exact', 'probable', 'Bagrat III of Georgia from 1008', '1008年起为格鲁吉亚之巴格拉特三世')]:
    R(ABK, rid, en, zh, s, e, KG, sp=sp, ep=ep, cert=cert, src='enwiki;' + KNAB, lst=LA, x_en=xe, x_zh=xz)

# --- Kingdom of the Iberians (enwiki "List of monarchs of Georgia", "Kingdom of the Iberians")
LI = ('enwiki "List of monarchs of Georgia"', '英文维基“格鲁吉亚君主列表”')
if A1:
    R(IBE, None, 'Ashot I the Great', '大阿绍特一世', 813, 830, PR, ep='circa', lst=LI, x_en='presiding prince of Iberia from 813; lord of Tao from 786; kouropalates', x_zh='813年起为伊比利亚首席亲王；786年起为陶之领主；宫廷总管')
    R(IBE, None, 'Bagrat I', '巴格拉特一世', 830, 876, PR, sp='circa', lst=LI, x_en='prince of Lower Tao and presiding prince of Iberia; kouropalates', x_zh='下陶亲王、伊比利亚首席亲王；宫廷总管')
    R(IBE, None, 'David I', '大卫一世', 876, 881, PR, lst=LI, x_en='prince of Lower Tao; killed by his kinsman Nasra (881)', x_zh='下陶亲王；为其族人纳斯拉所杀（881年）')
R(IBE, 'R006647', 'Adarnase IV', '阿达纳塞四世', 881 if A1 else 888, 923, KG, lst=LI, x_en=('prince of Lower Tao from 881; ' if A1 else '') + 'King of the Iberians from 888; kouropalates 891', x_zh=('881年起为下陶亲王；' if A1 else '') + '888年起为伊比利亚人之王；891年为宫廷总管')
for rid, en, zh, s, e, xe, xz in [('R006648', 'David II', '大卫二世', 923, 937, '', ''), ('R006649', 'Sumbat I', '苏姆巴特一世', 937, 958, 'Lower Tao re-merged (954)', '下陶复并（954年）'),
                                  ('R006650', 'Bagrat II the Simple', '朴者巴格拉特二世', 958, 994, '', ''),
                                  ('R006651', 'Gurgen', '古尔根', 994, 1008, 'king of kings from 994; father of Bagrat III', '994年起为众王之王；巴格拉特三世之父')]:
    R(IBE, rid, en, zh, s, e, KG, lst=LI, x_en=xe, x_zh=xz)

# --- Hereti (enwiki "Kingdom of Hereti" and the rulers' articles)
LH = ('enwiki "Kingdom of Hereti"', '英文维基“赫雷季王国”')
R(HER, 'R006667', 'Grigol Hamam', '格里戈尔·哈马姆', 893, 897, KG, cert='probable', lst=LH, x_en='prince from c. 865; crowned king 893', x_zh='约865年起为亲王；893年加冕为王')
R(HER, 'R006668', 'Adarnase Patrikios', '阿达纳塞·帕特里基奥斯', 897, 943, KG, lst=LH, x_en='husband of Queen Dinar', x_zh='迪纳尔王后之夫')
if A3:
    R(HER, 'R006669', 'Ishkhanik', '伊什哈尼克', 943, 965, KG, ep='circa', cert='disputed', lst=LH, x_en='with his mother Queen Dinar; alive in 962 (Kaghankatvatsi); Papuashvili: died 951', x_zh='与其母迪纳尔王后共治；962年尚在（卡甘卡特瓦齐）；帕普阿什维利：951年卒')
    R(HER, 'R006670', 'John Senekerim', '约翰·塞内凯里姆', 965, 995, KG, sp='circa', ep='circa', cert='disputed', lst=LH, x_en='King of the Tsanars; Toumanoff c. 965–995 (Papuashvili 951–959)', x_zh='查纳尔人之王；图马诺夫作约965—995年（帕普阿什维利作951—959年）')
    R(HER, 'R006671', 'Dinar', '迪纳尔', 995, 1010, 'title.queen', sp='circa', ep='circa', cert='disputed', lst=LH, x_en='the queen who submitted to Bagrat III (Rayfield); her place in the house is not known', x_zh='臣服巴格拉特三世之王后（雷菲尔德）；其于家族中之位置不详')
else:
    R(HER, 'R006669', 'Ishkhanik', '伊什哈尼克', 943, 951, KG, cert='disputed', lst=LH, x_en='with his mother Queen Dinar; Toumanoff: to c. 965', x_zh='与其母迪纳尔王后共治；图马诺夫：至约965年')
    R(HER, 'R006670', 'John Senekerim', '约翰·塞内凯里姆', 951, 959, KG, cert='disputed', lst=LH, x_en='King of the Tsanars; died without an heir (Papuashvili)', x_zh='查纳尔人之王；无嗣而卒（帕普阿什维利）')
    DEL('R006671', 'The Queen Dinar of the 1010s is outside the kingdom\'s years under S197 D3 b (end 959); named in the span note')

# --- Bagratid Armenia (enwiki rulers' articles; Britannica)
LR = ('enwiki "Bagratid Armenia"', '英文维基“亚美尼亚巴格拉特王国”')
for rid, en, zh, s, e, sp, ep, xe, xz in [
        ('R006637', 'Ashot I', '阿绍特一世', 885, 890, 'circa', 'exact', 'prince of princes from 862; crowned 884 or 885', '862年起为众亲王之亲王；884或885年加冕'),
        ('R006638', 'Smbat I', '斯姆巴特一世', 890, 914, 'exact', 'exact', 'captured and put to death by Yusuf ibn Abi\'l-Saj (912/914)', '为优素福·本·阿比·萨吉所擒杀（912/914年）'),
        ('R006639', 'Ashot II the Iron', '铁腕阿绍特二世', 914, 929, 'exact', 'exact', 'shahanshah from 922 (Britannica)', '922年起称沙汉沙（不列颠百科）'),
        ('R006640', 'Abas I', '阿巴斯一世', 929, 953, 'exact', 'exact', 'capital at Kars', '都卡尔斯'),
        ('R006641', 'Ashot III the Merciful', '仁慈者阿绍特三世', 953, 977, 'exact', 'exact', 'moved the capital to Ani (961)', '迁都阿尼（961年）'),
        ('R006642', 'Smbat II', '斯姆巴特二世', 977, 989, 'exact', 'exact', '', ''),
        ('R006643', 'Gagik I', '加吉克一世', 989, 1020, 'exact', 'exact', '', ''),
        ('R006644', 'Hovhannes-Smbat III', '霍万内斯-斯姆巴特三世', 1020, 1041, 'exact', 'circa', 'king at Ani; willed Ani to Byzantium', '据阿尼为王；遗赠阿尼于拜占庭'),
        ('R006645', 'Ashot IV the Brave', '勇者阿绍特四世', 1021, 1040, 'circa', 'circa', 'co-king in the east by the agreement of 1021; died c. 1040–1041', '依1021年之约为东部共治王；约1040—1041年卒'),
        ('R006646', 'Gagik II', '加吉克二世', 1042, 1045, 'exact', 'exact', 'surrendered Ani to Byzantium (1045)', '交阿尼予拜占庭（1045年）')]:
    R(ARM, rid, en, zh, s, e, KG, sp=sp, ep=ep, src='enwiki;' + BRBG, lst=LR, x_en=xe, x_zh=xz)

# --- Vaspurakan (enwiki rulers' articles)
LV = ('enwiki "Kingdom of Vaspurakan"', '英文维基“瓦斯普拉坎王国”')
for rid, en, zh, s, e, xe, xz in [('R006744', 'Gagik I Artsruni', '加吉克一世·阿尔茨鲁尼', 908, 943, 'prince from 904; crowned by Yusuf ibn Abi\'l-Saj (908)', '904年起为亲王；由优素福·本·阿比·萨吉加冕（908年）'),
                                  ('R006745', 'Derenik-Ashot', '德列尼克-阿绍特', 943, 959, 'died 958/959', '958/959年卒'),
                                  ('R006746', 'Abusahl-Hamazasp', '阿布萨赫尔-哈马扎斯普', 959, 969, 'died 968/969', '968/969年卒'),
                                  ('R006747', 'Ashot-Sahak', '阿绍特-萨哈克', 969, 991, 'the eldest of three sons, holding the crown', '三子之长，保有王冠'),
                                  ('R006748', 'Gurgen-Khachik', '古尔根-哈奇克', 991, 1003, '', ''),
                                  ('R006749', 'Senekerim-Hovhannes', '塞内凯里姆-霍瓦内斯', 1003, 1021, 'ceded Vaspurakan to Basil II (1021)', '割瓦斯普拉坎予巴西尔二世（1021年）')]:
    R(VAS, rid, en, zh, s, e, KG, lst=LV, x_en=xe, x_zh=xz)

# --- Kars (enwiki "Kingdom of Vanand")
LK = ('enwiki "Kingdom of Vanand"', '英文维基“瓦南德王国”')
if A4:
    R(KAR, 'R023726', 'Mushegh', '穆舍赫', 963, 984, KG, lst=LK, x_en='brother of Ashot III (Britannica: kingdom from 961)', x_zh='阿绍特三世之弟（不列颠百科：961年立国）', src='enwiki;' + BRBG)
    R(KAR, 'R023727', 'Abas', '阿巴斯', 984, 1029, KG, lst=LK)
else:
    DEL('R023726', 'Mushegh reigned before 1045, outside the kingdom\'s count under S197 D4 b; named in the span note')
    DEL('R023727', 'Abas reigned before 1045, outside the kingdom\'s count under S197 D4 b')
R(KAR, 'R023728', 'Gagik-Abas', '加吉克-阿巴斯', 1029, 1065, KG, lst=LK, x_en='king of kings after 1045; ceded Kars to Byzantium (1065)', x_zh='1045年后为众王之王；割卡尔斯予拜占庭（1065年）')

# --- Lori (enwiki "Kingdom of Tashir-Dzoraget" and the rulers' articles)
LL = ('enwiki "Kingdom of Tashir-Dzoraget"', '英文维基“塔希尔-佐拉盖特王国”')
if A4:
    R(LOR, 'R007375', 'Kiurike I', '基乌里克一世', 979, 989, KG, sp='circa', cert='disputed', lst=LL, alt_en='Gurgen I', alt_zh='古尔根一世', x_en='son of Ashot III; enwiki c. 970–989', x_zh='阿绍特三世之子；英文维基作约970—989年')
else:
    DEL('R007375', 'Kiurike I reigned before 1045, outside the kingdom\'s count under S197 D4 b; named in the span note')
R(LOR, 'R007376', 'David I Anhoghin', '大卫一世·安霍金', 989, 1048, KG, lst=LL, x_en='the Landless; 989/990–1048/1050', x_zh='无地者；989/990—1048/1050年')
R(LOR, 'R007377', 'Kiurike II', '基乌里克二世', 1048, 1089, KG, lst=LL, x_en='tributary of Alp Arslan', x_zh='阿尔斯兰之纳贡者')
R(LOR, 'R007378', 'David II', '大卫二世', 1089, 1113, KG, lst=LL, x_en='with his brother Abas; moved to Matsnaberd (1111)', x_zh='与其弟阿巴斯共治；迁马茨纳贝尔德（1111年）')
R(LOR, None, 'Abas I', '阿巴斯一世', 1089, 1113, KG, lst=LL, x_en='co-king with his brother David II', x_zh='与其兄大卫二世共治')

# --- Kakheti (enwiki "List of monarchs of Kakheti and Hereti"; the rulers' articles)
LKK = ('enwiki "List of monarchs of Kakheti and Hereti"', '英文维基“卡赫季与赫雷季君主列表”')
CHOR = [('Grigol', '格里戈尔', 787, 827, 'circa', 'first chorepiscopus', '首任主教公'), ('Vache Kvabulidze', '瓦切·克瓦布利泽', 827, 839, 'exact', 'elected by the nobles of Gardabani', '由加尔达巴尼贵族选立'),
        ('Samuel Donauri', '萨穆埃尔·多瑙里', 839, 861, 'exact', '', ''), ('Gabriel Donauri', '加布里埃尔·多瑙里', 861, 881, 'exact', '', ''),
        ('Padla I Arevmaneli', '帕德拉一世·阿雷夫马内利', 881, 893, 'exact', '', ''), ('Kvirike I', '克维里克一世', 893, 918, 'exact', 'allied with Constantine III of Abkhazia against Hereti (915)', '与阿布哈兹君士坦丁三世结盟攻赫雷季（915年）'),
        ('Padla II', '帕德拉二世', 918, 929, 'exact', '', ''), ('Kvirike II', '克维里克二世', 929, 976, 'exact', '', ''),
        ('David', '大卫', 976, 1010, 'exact', 'defeated by Bagrat III (1008); died 1010', '为巴格拉特三世所败（1008年）；1010年卒')]
for en, zh, s, e, sp, xe, xz in CHOR:
    R(KAK if A2 else PKA, None, en, zh, s, e, CH, sp=sp, cert='probable', src='enwiki;' + ILKA, lst=LKK, x_en=xe, x_zh=xz)
R(KAK, 'R007660', 'Kvirike III the Great', '大克维里克三世', 1014, 1037, KG, ep='circa', lst=LKK, x_en='chorepiscopus 1010, captured by Bagrat III; restored 1014; murdered 1037/1039 (the list: 1029)', x_zh='1010年为主教公，为巴格拉特三世所擒；1014年复位；1037/1039年遇害（列表作1029年）')
for rid, en, zh, s, e, xe, xz in [('R007661', 'Gagik', '加吉克', 1039, 1058, 'sister\'s son of Kvirike III; raised by the nobles', '克维里克三世之外甥；由贵族拥立'),
                                  ('R007662', 'Aghsartan I', '阿赫萨尔坦一世', 1058, 1084, 'accepted Alp Arslan\'s suzerainty and Islam (1068)', '接受阿尔斯兰之宗主权并改奉伊斯兰教（1068年）'),
                                  ('R007663', 'Kvirike IV', '克维里克四世', 1084, 1102, '', ''),
                                  ('R007664', 'Aghsartan II', '阿赫萨尔坦二世', 1102, 1104, 'captured by David IV (1104)', '为大卫四世所擒（1104年）')]:
    R(KAK, rid, en, zh, s, e, KG, src='enwiki;' + ILKA, lst=LKK, x_en=xe, x_zh=xz)

# --- Shirvanshahs (enwiki "Shirvanshahs" and the rulers' articles; Iranica)
LS = ('enwiki "Shirvanshahs"', '英文维基“希尔万沙王朝”')
R(SHI, None, 'Haytham I', '海萨姆一世', 861, '', SS, src='enwiki;' + IRSV, lst=LS, alt_en='Haytham ibn Khalid', alt_zh='海萨姆·本·哈立德',
  x_en='independent after the murder of al-Mutawakkil (861); succeeded by Muhammad I and Haytham II (dates unknown)', x_zh='穆塔瓦基勒遇害后独立（861年）；穆罕默德一世与海萨姆二世继之（年份不详）')
SH_ROWS = [
    ('R006445', 'Ali I', '阿里一世', 909, 917, 'circa', 'exact', 'disputed', 'Ali ibn Haytham; Shirvan taken from him by Abu Tahir Yazid (917)', '阿里·本·海萨姆；希尔万为阿布·塔希尔·亚兹德所夺（917年）'),
    ('R006446', 'Abu Tahir Yazid', '阿布·塔希尔·亚兹德', 917, 948, 'exact', 'exact', 'probable', 'Layzanshah; united Layzan and Shirvan', '莱赞沙；合莱赞与希尔万'),
    ('R006447', 'Muhammad II', '穆罕默德二世', 948, 956, 'exact', 'exact', 'probable', 'poisoned by his vizier (956)', '为其维齐尔毒杀（956年）'),
    ('R006448', 'Ahmad', '艾哈迈德', 956, 981, 'exact', 'exact', 'probable', '', ''),
    ('R006449', 'Muhammad III', '穆罕默德三世', 981, 991, 'exact', 'exact', 'probable', '', ''),
    ('R006450', 'Yazid II', '亚兹德二世', 991, 1027, 'exact', 'exact', 'probable', 'Yazid ibn Ahmad (Iranica 991–1028)', '亚兹德·本·艾哈迈德（伊朗百科全书作991—1028年）'),
    ('R006451', 'Manuchihr I', '马努切赫尔一世', 1027, 1034, 'exact', 'exact', 'probable', 'murdered by his brother', '为其弟所杀'),
    ('R006452', 'Ali II', '阿里二世', 1034, 1043, 'exact', 'exact', 'probable', '', ''),
    ('R006453', 'Qubad', '库巴德', 1043, 1049, 'exact', 'exact', 'probable', 'walled Shamakhi (1045)', '筑沙马基城墙（1045年）'),
    ('R006454', 'Bukhtnassar', '布赫特纳萨尔', 1049, 1050, 'exact', 'exact', 'probable', '', ''),
    ('R006455', 'Sallar', '萨拉尔', 1050, 1063, 'exact', 'exact', 'probable', '', ''),
    ('R006456', 'Fariburz I', '法里布尔兹一世', 1063, 1094, 'exact', 'exact', 'probable', 'tributary of the Seljuks from 1066/67; died 1094 (enwiki; the list: 1096)', '1066/67年起向塞尔柱纳贡；1094年卒（英文维基；列表作1096年）'),
    ('R006457', 'Manuchihr II', '马努切赫尔二世', 1096, 1106, 'circa', 'circa', 'disputed', 'after the strife over the throne (1094–1096)', '继位争夺（1094—1096年）之后'),
    ('R006458', 'Afridun I', '阿夫里敦一世', 1106, 1120, 'circa', 'exact', 'probable', 'killed by the Darbandis (November 1120)', '为杰尔宾特人所杀（1120年11月）'),
    ('R006459', 'Manuchihr III', '马努切赫尔三世', 1120, 1160, 'exact', 'circa', 'probable', 'son-in-law of David IV; Khaqan-e Kabir; to after 1160', '大卫四世之婿；号“大可汗”；至1160年后'),
    ('R006460', 'Akhsitan I', '阿赫西坦一世', 1160, 1203, 'circa', 'circa', 'disputed', 'patron of Khaqani and Nizami; to 1197–1203/04', '哈卡尼与内扎米之庇护者；至1197—1203/04年'),
    ('R006461', 'Shahanshah', '沙汉沙', 1180, 1203, 'circa', 'circa', 'disputed', 'coins in the "period of total confusion"; perhaps a co-ruler of Akhsitan I', '“一片混乱”之期之钱币；或为阿赫西坦一世之共治者'),
    ('R006462', 'Farrukhzad I', '法鲁赫扎德一世', 1203, 1225, 'circa', 'circa', 'disputed', 'between 1187–1203 and before 1225', '自1187—1203年间至1225年前'),
    ('R006463', 'Garshasp I', '加尔沙斯普一世', 1203, 1233, 'circa', 'circa', 'disputed', 'paid tribute to Jalal al-Din (1225); to 1233/34', '向札兰丁纳贡（1225年）；至1233/34年'),
    ('R006464', 'Fariburz III', '法里布尔兹三世', 1225, 1255, 'circa', 'exact', 'probable', 'under the Mongols', '蒙古治下'),
    ('R006465', 'Akhsitan II', '阿赫西坦二世', 1255, 1260, 'exact', 'exact', 'probable', '', ''),
    ('R006466', 'Farrukhzad II', '法鲁赫扎德二世', 1260, 1282, 'exact', 'exact', 'probable', '', ''),
    ('R006467', 'Akhsitan III', '阿赫西坦三世', 1282, 1294, 'exact', 'exact', 'probable', '', ''),
    ('R006468', 'Keykavus', '凯卡乌斯', 1294, 1317, 'exact', 'exact', 'probable', '', ''),
    ('R006469', 'Kayqubad I', '凯库巴德一世', 1317, 1348, 'exact', 'exact', 'probable', '', ''),
    ('R006470', 'Kavus I', '卡乌斯一世', 1348, 1372, 'exact', 'exact', 'probable', '', ''),
    ('R006471', 'Hushang', '胡尚', 1372, 1382, 'exact', 'exact', 'probable', 'murdered (1382); the last Kasranid', '遇害（1382年）；末代卡斯兰家'),
    ('R006472', 'Ibrahim I', '易卜拉欣一世', 1382, 1417, 'exact', 'exact', 'probable', 'first of the Darbandids; Iranica 1378–1418', '杰尔宾特家之首；伊朗百科全书作1378—1418年'),
    ('R006473', 'Khalilullah I', '哈利卢拉一世', 1417, 1463, 'exact', 'exact', 'probable', 'enwiki 1417–1463 (the list: 1465)', '英文维基作1417—1463年（列表作1465年）'),
    ('R006474', 'Farrukh Yasar', '法鲁赫·亚萨尔', 1463, 1500, 'exact', 'exact', 'probable', 'killed by Isma\'il I\'s army (1500)', '为伊斯玛仪一世之军所杀（1500年）'),
    ('R006475', 'Bahram Beg', '巴赫拉姆·贝格', 1500, 1501, 'exact', 'exact', 'probable', '', ''),
    ('R006476', 'Ghazi Beg', '加齐·贝格', 1501, 1501, 'exact', 'exact', 'probable', '', ''),
    ('R006477', 'Sultan Mahmud', '苏丹·马哈茂德', 1501, 1502, 'exact', 'exact', 'probable', '', ''),
    ('R006478', 'Ibrahim II', '易卜拉欣二世', 1502, 1524, 'exact', 'exact', 'probable', 'Shaykh Shah', '谢赫沙'),
    ('R006479', 'Khalilullah II', '哈利卢拉二世', 1524, 1527, 'exact', 'exact', 'probable', 'first tenure; married to a daughter of Isma\'il I', '第一任；娶伊斯玛仪一世之女'),
    ('R006480', 'Farrukh Yasar II', '法鲁赫·亚萨尔二世', 1527, 1527, 'exact', 'exact', 'probable', '', ''),
    ('R006481', 'Khalilullah II', '哈利卢拉二世', 1527, 1535, 'exact', 'exact', 'probable', 'second tenure', '第二任'),
    ('R006482', 'Shahrukh', '沙赫鲁赫', 1535, 1538, 'exact', 'exact', 'probable', 'deposed by Tahmasp I (1538)', '为塔赫马斯普一世所废（1538年）')]
for rid, en, zh, s, e, sp, ep, cert, xe, xz in SH_ROWS:
    if not A5 and rid == 'R006459':
        R(SHI, rid, en, zh, 1120, 1123, SS, sp='exact', ep='exact', cert=cert, src='enwiki;' + IRSV, lst=LS, x_en='first tenure; deposed by David IV (1123)', x_zh='第一任；为大卫四世所废（1123年）')
        R(SHI, None, en, zh, 1125, 1160, SS, sp='exact', ep='circa', cert=cert, src='enwiki;' + IRSV, lst=LS, x_en='second tenure, restored on David IV\'s death (1125); to after 1160', x_zh='第二任，大卫四世卒后复位（1125年）；至1160年后')
        continue
    R(SHI, rid, en, zh, s, e, SS, sp=sp, ep=ep, cert=cert, src='enwiki;' + IRSV, lst=LS, x_en=xe, x_zh=xz)

# --- Emirate of Tbilisi (enwiki "Emirate of Tbilisi")
LT = ('enwiki "Emirate of Tbilisi"', '英文维基“第比利斯埃米尔国”')
for en, zh, s, e, sp, xe, xz in [('Ja\'far I ibn Ali', '贾法尔一世·本·阿里', 880, 914, 'circa', 'founder of the Ja\'farid line', '贾法尔家之创立者'), ('Mansur I ibn Ja\'far', '曼苏尔一世·本·贾法尔', 914, 952, 'exact', '', ''),
                                 ('Ja\'far II ibn Mansur', '贾法尔二世·本·曼苏尔', 952, 981, 'exact', '', ''), ('Ali II ibn Ja\'far', '阿里二世·本·贾法尔', 981, 1032, 'exact', '', ''),
                                 ('Ja\'far III ibn Ali', '贾法尔三世·本·阿里', 1032, 1046, 'exact', 'captured by Liparit and Ivane Abazasdze (1032) and later restored', '为利帕里特与伊万·阿巴扎斯泽所擒（1032年），后复位'),
                                 ('Mansur II ibn Ja\'far', '曼苏尔二世·本·贾法尔', 1046, 1054, 'exact', '', ''), ('Abu\'l-Hayja ibn Ja\'far', '阿布勒·海加·本·贾法尔', 1054, 1062, 'exact', 'the last known Ja\'farid emir', '已知之末代贾法尔家埃米尔')]:
    R(TBI, None, en, zh, s, e, EM, sp=sp, cert='probable', src='enwiki;' + GENT, lst=LT, x_en=xe, x_zh=xz)
if not A6:
    R(ISH, None, 'Ishaq ibn Isma\'il', '伊斯哈格·本·伊斯玛仪', 833, 853, EM, src='enwiki;' + GENT, lst=('enwiki "Ishaq ibn Isma\'il"', '英文维基“伊斯哈格·本·伊斯玛仪”'),
      alt_en='Sahak', alt_zh='萨哈克', x_en='killed by Bugha al-Kabir (853)', x_zh='为布哈·卡比尔所杀（853年）')

# --- Syunik (enwiki "Kingdom of Syunik")
LY = ('enwiki "Kingdom of Syunik"', '英文维基“休尼克王国”')
SYR = [('Smbat I', '斯姆巴特一世', 987, 998, 'exact', 'exact', 'probable', 'son of Sahak of Baghk; buried at Tatev', '巴赫克之萨哈克之子；葬于塔特夫'),
       ('Vasak', '瓦萨克', 998, 1040, 'exact', 'exact', 'probable', '', ''), ('Smbat II', '斯姆巴特二世', 1040, 1044, 'exact', 'exact', 'probable', '', ''),
       ('Grigor I', '格里戈尔一世', 1051, 1072, 'exact', 'exact', 'disputed', 'the years 1044–1051 are not covered in enwiki', '英文维基未涵盖1044—1051年'),
       ('Senekerim', '塞内凯里姆', 1072, 1094, 'exact', 'exact', 'disputed', 'his rule established with Malik-Shah\'s backing', '其统治得马利克沙之支持而立'),
       ('Grigor II', '格里戈尔二世', 1096, 1166, 'circa', 'exact', 'disputed', 'from 1096 or 1103; no male heir', '自1096或1103年起；无男嗣')]
for en, zh, s, e, sp, ep, cert, xe, xz in SYR:
    if not A4 and e < 1045:
        continue
    R(SYU, None, en, zh, s, e, KG, sp=sp, ep=ep, cert=cert, lst=LY, x_en=xe, x_zh=xz)

# --- Kaysites (D7 a; enwiki "Kaysites")
if A7:
    LY2 = ('enwiki "Kaysites"', '英文维基“凯斯家”')
    R(KAY, None, 'Abu\'l-Ward', '阿布勒·瓦尔德', 860, 890, EM, sp='circa', ep='circa', cert='disputed', lst=LY2, x_en='from c. 860 until probably the 890s', x_zh='约860年起至或为890年代')
    R(KAY, None, 'Abu Sawada', '阿布·萨瓦达', 900, 900, EM, sp='floruit', ep='floruit', cert='disputed', lst=LY2, x_en='eldest grandson; at Manzikert, with his brothers Abu\'l-Aswad (Ahlat) and Abu Salim', x_zh='长孙；据曼齐刻尔特，与其弟阿布勒·阿斯瓦德（阿赫拉特）及阿布·萨利姆共治')
    R(KAY, None, 'Abu\'l-Ward II', '阿布勒·瓦尔德二世', 952, 964, EM, sp='floruit', ep='exact', cert='disputed', lst=LY2, x_en='son of Abu Salim; reunited the lands before 952; murdered 964', x_zh='阿布·萨利姆之子；952年前重新统一其地；964年遇害')

# ------------------------------------------------------------------ 4. attributes (§7)
LEGA = [ABK, SHI, ARM, IBE, HER, VAS, KAR, LOR, KAK]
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
FEU, ABS, ELE = 'gov.mon.feudal', 'gov.mon.absolute', 'gov.mon.elective'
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
FM = ('Feudal monarchy with dukes (eristavis) and princes holding their lands by inheritance', '公爵（埃里斯塔维）与王公世袭领地之封建君主制')
FA = ('Feudal monarchy of the Armenian princely houses (nakharars)', '亚美尼亚王公家族（纳哈拉尔）之封建君主制')
OG = ('lang.old_georgian', 'Old Georgian, the language of the church and the charters', '古格鲁吉亚语，教会与文书之语言')
CA = ('lang.classical_armenian', 'Classical Armenian (Grabar)', '古典亚美尼亚语（格拉巴尔）')
EO = ('rel.eastern_orthodoxy', 'Orthodox Christianity of the Georgian church', '格鲁吉亚教会之东正教')
OO = ('rel.oriental_orthodoxy', 'The Armenian Apostolic Church', '亚美尼亚使徒教会')
s_, e_ = whole(ABK)
std(ABK, [(FEU, s_, e_) + FM], [('place.anacopia', s_, 786, 'Anacopia', '阿纳科皮亚'), ('place.kutaisi', 786, e_, 'Kutaisi from 786', '786年起为库塔伊西')],
    [(EO[0], s_, e_, 'Orthodox Christianity; the church left Constantinople for the Georgian church in the early 10th century', '东正教；10世纪初教会脱离君士坦丁堡归格鲁吉亚教会')],
    [(OG[0], s_, e_, 'Old Georgian, replacing Greek as the language of literacy', '古格鲁吉亚语，取代希腊语为书面语', 'disputed')],
    [('eth.abkhazian', s_, 978, 'The Leonid (Anchabadze) house, of Abasgian origin', '阿巴斯吉亚出身之利昂家（安查巴泽）', 'disputed'), ('eth.georgian', 978, e_, 'The Bagratid Bagrat from 978', '978年起巴格拉特家之巴格拉特')])
s_, e_ = whole(IBE)
std(IBE, [(FEU, s_, e_) + FM], [('place.artanuji', s_, e_, 'Artanuji in Klarjeti', '克拉尔杰蒂之阿尔达努吉')], [(EO[0], s_, e_, EO[1], EO[2])], [(OG[0], s_, e_, OG[1], OG[2])],
    [('eth.georgian', s_, e_, 'The Georgian Bagratids (Bagrationi)', '格鲁吉亚巴格拉特家')])
s_, e_ = whole(HER)
std(HER, [(FEU, s_, e_) + FM], [('place.shaki', s_, e_, 'Shakki (identification approximate)', '沙基（比定约略）')],
    [(OO[0], s_, 950, 'The Albanian (miaphysite) church until Queen Dinar\'s conversion', '至迪纳尔王后改宗前奉阿尔巴尼亚（一性论）教会'), (EO[0], 950, e_, 'Orthodoxy after Queen Dinar\'s conversion (c. 950)', '迪纳尔王后改宗后奉东正教（约950年）', 'disputed')],
    [(OG[0], s_, e_, 'Old Georgian and Armenian in the sources', '史料中之古格鲁吉亚语与亚美尼亚语', 'disputed')],
    [('eth.armenian', s_, e_, 'The house of Sahl Smbatean, of Armenian-Albanian origin', '萨赫尔·斯姆巴蒂扬家，亚美尼亚-阿尔巴尼亚出身', 'disputed')])
std(ARM, [(FEU, 885, 1045) + FA],
    [('place.bagaran', 885, 890, 'Bagaran', '巴加兰'), ('place.kars', 929, 961, 'Kars, 929–961', '卡尔斯，929—961年'), ('place.ani', 961, 1045, 'Ani from 961', '961年起为阿尼')],
    [(OO[0], 885, 1045, OO[1], OO[2])], [(CA[0], 885, 1045, CA[1], CA[2])], [('eth.armenian', 885, 1045, 'The Bagratuni house', '巴格拉图尼家')])
std(VAS, [(FEU, 908, 1021) + FA], [('place.van', 908, 1021, 'Van, with the royal residence on Aghtamar', '凡城，王宫在阿赫塔马尔岛')], [(OO[0], 908, 1021, OO[1], OO[2])], [(CA[0], 908, 1021, CA[1], CA[2])],
    [('eth.armenian', 908, 1021, 'The Artsruni house', '阿尔茨鲁尼家')])
s_, e_ = whole(KAR)
std(KAR, [(FEU, s_, e_) + FA], [('place.kars', s_, e_, 'Kars', '卡尔斯')], [(OO[0], s_, e_, OO[1], OO[2])], [(CA[0], s_, e_, CA[1], CA[2])], [('eth.armenian', s_, e_, 'A Bagratuni branch', '巴格拉图尼家之一支')])
s_, e_ = whole(LOR)
std(LOR, [(FEU, s_, e_) + FA], [('place.lori_berd', s_, min(e_, 1111), 'The fortress of Lori', '洛里堡'), ('place.matsnaberd', 1111, e_, 'Matsnaberd from 1111', '1111年起为马茨纳贝尔德')],
    [(OO[0], s_, e_, OO[1], OO[2])], [(CA[0], s_, e_, CA[1], CA[2])], [('eth.armenian', s_, e_, 'The Kiurikians, a Bagratuni branch', '基乌里克家，巴格拉图尼家之一支')])
s_, e_ = whole(SYU)
std(SYU, [(FEU, s_, e_) + FA], [('place.kapan', s_, e_, 'Kapan (Baghaberd in the last years)', '卡潘（末年为巴哈贝尔德）')], [(OO[0], s_, e_, OO[1], OO[2])], [(CA[0], s_, e_, CA[1], CA[2])],
    [('eth.armenian', s_, e_, 'The Siunid princes of Baghk', '巴赫克之休尼克王公家')])
s_, e_ = whole(KAK)
if A2:
    std(KAK, [(ELE, 787, 893, 'Elected chorepiscopi of Kakheti', '卡赫季之选举主教公'), (FEU, 893, e_) + FM],
        [('place.tianeti', 787, 1010, 'Tianeti in the mountains (Ujarma at first)', '山区之蒂阿内蒂（初在乌贾尔马）'), ('place.telavi', 1014, e_, 'Telavi', '泰拉维')],
        [(EO[0], 787, e_, EO[1], EO[2])],
        [(OG[0], 787, e_, OG[1], OG[2])], [('eth.georgian', 787, e_, 'Georgian houses (the Arevmaneli from 881, the Kvirikids from 1039)', '格鲁吉亚家族（881年起阿雷夫马内利家，1039年起克维里克家）')])
else:
    std(PKA, [(ELE, 787, 893, 'Elected chorepiscopi of Kakheti', '卡赫季之选举主教公'), (FEU, 893, 1010) + FM], [('place.tianeti', 787, 1010, 'Tianeti in the mountains (Ujarma at first)', '山区之蒂阿内蒂（初在乌贾尔马）')],
        [(EO[0], 787, 1010, EO[1], EO[2])], [(OG[0], 787, 1010, OG[1], OG[2])], [('eth.georgian', 787, 1010, 'Georgian houses (the Arevmaneli from 881)', '格鲁吉亚家族（881年起阿雷夫马内利家）')])
    std(KAK, [(FEU, 1014, 1104) + FM], [('place.telavi', 1014, 1104, 'Telavi', '泰拉维')],
        [(EO[0], 1014, 1104, EO[1], EO[2])],
        [(OG[0], 1014, 1104, OG[1], OG[2])], [('eth.georgian', 1014, 1104, 'Georgian houses (the Arevmaneli, the Kvirikids from 1039)', '格鲁吉亚家族（阿雷夫马内利家，1039年起克维里克家）')])
std(SHI, [(ABS, 861, 1538, 'Hereditary kingship of the Shirvanshahs', '希尔万沙之世袭王权')],
    [('place.shamakhi', 861, 1538, 'Shamakhi (Yazidiya)', '沙马基（亚兹迪亚）'), ('place.baku', 1191, 1538, 'Baku, a royal residence from the late 12th century', '巴库，12世纪末起为王居', 'secondary')],
    [('rel.sunni_islam', 861, 1538, 'Sunni Islam', '逊尼派伊斯兰教')],
    [('lang.classical_arabic', 861, 1027, 'Arabic, the language of the coins and the court', '阿拉伯语，钱币与宫廷之语言'), ('lang.persian', 1027, 1538, 'Persian, the language of the court poetry', '波斯语，宫廷诗歌之语言')],
    [('eth.arab', 861, 1027, 'The Shaybani house of Arab origin', '阿拉伯出身之谢班家'), ('eth.persian', 1027, 1538, 'The same house Persianised, claiming Sasanian descent', '同一家族波斯化，自称萨珊后裔', 'disputed')])
s_, e_ = whole(TBI)
std(TBI, [(ABS, s_, e_, 'Hereditary emirate', '世袭埃米尔制')], [('place.tbilisi', s_, e_, 'Tbilisi (al-Tefelis)', '第比利斯（塔菲利斯）')], [('rel.sunni_islam', s_, e_, 'Sunni Islam (the city\'s Muslims)', '逊尼派伊斯兰教（城中穆斯林）')],
    [('lang.classical_arabic', s_, e_, 'Arabic, the language of the coins', '阿拉伯语，钱币之语言')], [('eth.arab', s_, e_, 'The Ja\'farid house', '贾法尔家')])
if not A6:
    std(ISH, [(ABS, 833, 853, 'Emirate held by the Shuabid house', '舒阿卜家所据之埃米尔制')], [('place.tbilisi', 833, 853, 'Tbilisi', '第比利斯')], [('rel.sunni_islam', 833, 853, 'Sunni Islam', '逊尼派伊斯兰教')],
        [('lang.classical_arabic', 833, 853, 'Arabic', '阿拉伯语')], [('eth.arab', 833, 853, 'The Shuabid house', '舒阿卜家')])
if A7:
    std(KAY, [(ABS, 860, 964, 'Hereditary emirate shared among brothers', '兄弟分领之世袭埃米尔制')], [('place.manzikert', 860, 964, 'Manzikert (Ahlat for one branch)', '曼齐刻尔特（一支据阿赫拉特）')],
        [('rel.sunni_islam', 860, 964, 'Sunni Islam', '逊尼派伊斯兰教')], [('lang.classical_arabic', 860, 964, 'Arabic', '阿拉伯语')], [('eth.arab', 860, 964, 'The Banu Sulaym', '苏莱姆部')])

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
GA = ('Cliopatria names this polygon "Georgia"; its years and extent match the Kingdom of Abkhazia.', 'Cliopatria称此多边形为“Georgia”；其年份与范围合于阿布哈兹王国。')
MEAS = {
    ABK: [G(24.4, 800, 0.4, 'Georgia', '783–874', GA[0], GA[1]), G(86.6, 900, 0.9, 'Georgia', '888–910', GA[0], GA[1]), G(71.0, 950, 0.8, 'Georgia', '947–959', GA[0], GA[1]),
          G(61.4, 990, 0.7, 'Georgia', '980–1009', GA[0], GA[1])],
    IBE: ([G(24.4, 820, 0.25, 'Kingdom of the Iberians', '814–824'), G(24.2, 870, 0.26, 'Kingdom of the Iberians', '866–885')] if A1 else [])
         + [G(24.6, 910, 0.3, 'Kingdom of the Iberians', '886–989'), G(24.6, 960, 0.32, 'Kingdom of the Iberians', '886–989'),
            E(42, 1000, 0.5, 'Tao, Klarjeti and Kartli under Gurgen and Bagrat (Cliopatria 990–999 shows only Tao-Klarjeti).', '古尔根与巴格拉特下之陶、克拉尔杰蒂与卡尔特利（Cliopatria 990—999年仅示陶-克拉尔杰蒂）。')],
    HER: [E(14, 920, 0.15, 'Hereti between the Alazani and the Kura (no Cliopatria polygon).', '阿拉扎尼河与库拉河之间之赫雷季（无Cliopatria多边形）。')]
         + ([E(18, 970, 0.21, 'Hereti with the right bank of Albania.', '赫雷季及阿尔巴尼亚右岸。'), E(11, 1000, 0.12, 'Hereti under pressure from Kakheti and Georgia.', '受卡赫季与格鲁吉亚压迫之赫雷季。')] if A3 else
            [E(18, 950, 0.19, 'Hereti with the right bank of Albania.', '赫雷季及阿尔巴尼亚右岸。')]),
    ARM: [G(98.1, 900, 1.5, 'Bagratid Armenia', '898–910'), G(56.7, 925, 1.0, 'Bagratid Armenia', '911–935'), G(58.9, 980, 1.2, 'Bagratid Armenia', '947–999'),
          G(39.2, 1035, 0.8, 'Bagratid Armenia', '1034–1039')],
    VAS: [G(41.5, 920, 0.6, 'Kingdom of Vaspurakan', '911–935'), G(41.6, 945, 0.55, 'Kingdom of Vaspurakan', '936–946'), G(41.8, 975, 0.5, 'Kingdom of Vaspurakan', '947–979'),
          G(41.0, 1010, 0.45, 'Kingdom of Vaspurakan', '990–1017')],
    KAR: ([E(7, 1000, 0.1, 'Kars and Vanand (no Cliopatria polygon).', '卡尔斯与瓦南德（无Cliopatria多边形）。')] if A4 else [])
         + [E(7.5, 1050, 0.09, 'Kars and Vanand.', '卡尔斯与瓦南德。')],
    LOR: ([E(6.5, 1000, 0.08, 'Tashir and Dzoraget with Gardman (no Cliopatria polygon).', '塔希尔与佐拉盖特及加尔德曼（无Cliopatria多边形）。')] if A4 else [])
         + [E(5.5, 1080, 0.07, 'Tashir and Dzoraget.', '塔希尔与佐拉盖特。')] + ([] if A8 else [E(3, 1130, 0.03, 'Tavush and Matsnaberd.', '塔武什与马茨纳贝尔德。')]),
    SYU: ([E(5.6, 1000, 0.11, 'Syunik and Baghk without Vayots Dzor (no Cliopatria polygon; enwiki about 5,500 km² at the end of the 11th century).', '不含瓦约茨佐尔之休尼克与巴赫克（无Cliopatria多边形；英文维基：11世纪末约5,500平方公里）。')] if A4 else [])
         + [E(5.5, 1080, 0.095, 'Syunik and Baghk (enwiki about 5,500 km²).', '休尼克与巴赫克（英文维基约5,500平方公里）。'), E(3, 1140, 0.045, 'Baghaberd and the remaining districts.', '巴哈贝尔德及余地。')],
    KAK: ([E(9, 850, 0.12, 'Kakheti, Kukheti and Gardabani (no Cliopatria polygon).', '卡赫季、库赫季与加尔达巴尼（无Cliopatria多边形）。'), E(13, 950, 0.15, 'Kakheti with fortresses in Kartli.', '卡赫季及卡尔特利诸堡。')] if A2 else [])
         + [E(24, 1025, 0.3, 'Kakheti and Hereti.', '卡赫季与赫雷季。'), E(22, 1070, 0.25, 'Kakheti and Hereti.', '卡赫季与赫雷季。')],
    SHI: [G(41.6, 900, 0.3, 'Shirvan', '886–946'), G(42.2, 1050, 0.35, 'Shirvan', '1046–1071'), G(42.0, 1150, 0.4, 'Shirvan', '1139–1226'), G(44.2, 1350, 0.4, 'Shirvan', '1344–1384'),
          G(47.5, 1450, 0.5, 'Shirvan', '1415–1467'), G(47.5, 1520, 0.45, 'Shirvan', '1468–1533')],
    TBI: [E(6, 900, 0.085, 'Tbilisi and its district (no Cliopatria polygon).', '第比利斯及其地区（无Cliopatria多边形）。'), E(5, 1000, 0.075, 'Tbilisi and its district.', '第比利斯及其地区。'),
          E(4, 1050, 0.06, 'Tbilisi.', '第比利斯。')]}
if not A6:
    MEAS[ISH] = [E(15, 845, 0.12, 'Tbilisi with the lands of Kartli Ishaq held (no Cliopatria polygon).', '第比利斯及伊斯哈格所据之卡尔特利诸地（无Cliopatria多边形）。')]
if A7:
    MEAS[KAY] = [E(16, 900, 0.15, 'Apahunik with Manzikert, Ahlat and Arjesh (no Cliopatria polygon).', '阿帕胡尼克及曼齐刻尔特、阿赫拉特与阿尔杰什（无Cliopatria多边形）。'),
                 E(13, 950, 0.12, 'Manzikert, Ahlat and Berkri.', '曼齐刻尔特、阿赫拉特与贝尔克里。')]
if not A2:
    MEAS[PKA] = [E(9, 850, 0.12, 'Kakheti, Kukheti and Gardabani (no Cliopatria polygon).', '卡赫季、库赫季与加尔达巴尼（无Cliopatria多边形）。'), E(13, 950, 0.15, 'Kakheti with fortresses in Kartli.', '卡赫季及卡尔特利诸堡。')]
NEW = [x for x in (TBI, SYU, ISH, KAY, PKA) if x]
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
ev('Independence of Abkhazia', '阿布哈兹独立', 'evt.independence', 778, 778, [(ABK, 'party', 'start'), (BYZ, 'affected', ''), (KHZ, 'party', '')],
   'Leon II, archon of Abasgia, won full independence from Byzantium with Khazar help and took the title King of the Abkhazians.', '阿巴斯吉亚执政官利昂二世借可萨之助脱离拜占庭完全独立，称阿布哈兹人之王。', src='enwiki;' + KNAB, start_precision='circa', end_precision='circa')
ev('Bugha al-Kabir\'s campaign in the Caucasus', '布哈·卡比尔之高加索之役', 'evt.invasion', 852, 855, [(ABB, 'party', ''), (IBE if A1 else None, 'party', ''), (ISH, 'affected', 'end'), (KAK if A2 else PKA, 'affected', '')],
   'The caliph\'s general captured the leading Armenian princes, burnt Tbilisi and beheaded its emir Ishaq ibn Isma\'il (853), helped by the Bagratids of Tao.', '哈里发之将擒亚美尼亚诸主要王公，焚第比利斯、斩其埃米尔伊斯哈格·本·伊斯玛仪（853年），陶之巴格拉特家助之。', src='enwiki;' + GENT)
ev('Coronation of Ashot I', '阿绍特一世加冕', 'evt.restoration', 885, 885, [(ARM, 'party', 'start'), (ABB, 'party', '')],
   'With a crown sent by the caliph al-Mu\'tamid, Ashot I was crowned at Bagaran, restoring the Armenian monarchy; the emperor recognised him.', '阿绍特一世以哈里发穆阿台米德所送之冠于巴加兰加冕，复兴亚美尼亚君主制；皇帝承认之。', src='enwiki;' + BRBG, start_precision='circa', end_precision='circa', place_id='place.bagaran')
ev('Adarnase IV takes the royal title', '阿达纳塞四世称王', 'evt.restoration', 888, 888, [(IBE, 'party', 'phase' if A1 else 'start')],
   'After defeating Nasra, Adarnase IV of Lower Tao took the title King of the Iberians, restoring the Iberian kingship abolished in 580.', '败纳斯拉后，下陶之阿达纳塞四世称伊比利亚人之王，复兴580年被废之伊比利亚王权。')
ev('Coronation of Gagik Artsruni', '加吉克·阿尔茨鲁尼加冕', 'evt.independence', 908, 908, [(VAS, 'party', 'start'), (SAJ, 'party', ''), (ARM, 'affected', '')],
   'Yusuf ibn Abi\'l-Saj crowned Gagik Artsruni king of Vaspurakan, freeing him from the Bagratid king Smbat I.', '优素福·本·阿比·萨吉加冕加吉克·阿尔茨鲁尼为瓦斯普拉坎王，使其脱离巴格拉特王斯姆巴特一世。')
ev('Sajid invasion of Armenia', '萨吉王朝侵亚美尼亚', 'evt.invasion', 909, 914, [(SAJ, 'party', ''), (ARM, 'affected', 'phase'), (KAY, 'party', '')],
   'Yusuf ibn Abi\'l-Saj overran Armenia; Smbat I surrendered and was put to death (912/914); Ashot II restored the kingdom.', '优素福·本·阿比·萨吉蹂躏亚美尼亚；斯姆巴特一世投降被杀（912/914年）；阿绍特二世复国。')
d.link_event('E03025', KAK if A2 else PKA, role='affected', source=W)
if A7:
    ev('Sayf al-Dawla at Ahlat', '赛义夫·道拉至阿赫拉特', 'evt.treaty', 940, 940, [(KAY, 'party', 'phase')],
       'The Hamdanid Sayf al-Dawla came to Ahlat, where the Kaysite emirs pledged allegiance to him.', '哈姆丹家之赛义夫·道拉至阿赫拉特，凯斯家诸埃米尔向其效忠。')
ev('Murder of Abu\'l-Ward II', '阿布勒·瓦尔德二世遇害', 'evt.assassination', 964, 964, [(KAY, 'affected', 'end'), (HMD, 'party', '')] if A7 else [],
   'The Kaysite emir was murdered by Sayf al-Dawla\'s ghulam Nadja, who took his lands until the Hamdanid suppressed him (966).', '凯斯家埃米尔为赛义夫·道拉之古拉姆纳贾所杀，后者据其地，至哈姆丹家平之（966年）。') if A7 else None
ev('Bagrat III\'s conquest of Kakheti and Hereti', '巴格拉特三世征服卡赫季与赫雷季', 'evt.annexation', 1010, 1010, [(KAK if A2 else PKA, 'affected', '' if A2 else 'end'), (HER if A3 else None, 'affected', 'end'), (GEO, 'party', '')],
   'Bagrat III invaded Kakheti and Hereti and captured Kvirike III; after Bagrat\'s death (1014) the nobles restored Kvirike as king.', '巴格拉特三世侵卡赫季与赫雷季、擒克维里克三世；巴格拉特卒（1014年）后贵族复立克维里克为王。', src='enwiki;' + ILKA)
ev('Cession of Vaspurakan', '瓦斯普拉坎之割让', 'evt.annexation', 1021, 1021, [(VAS, 'affected', 'end'), (BYZ, 'party', '')],
   'Senekerim-Hovhannes ceded Vaspurakan to Basil II in exchange for Sebasteia and other lands in Cappadocia.', '塞内凯里姆-霍瓦内斯以瓦斯普拉坎换塞巴斯蒂亚等卡帕多细亚之地而割予巴西尔二世。')
ev('Byzantine annexation of Ani', '拜占庭吞并阿尼', 'evt.annexation', 1045, 1045, [(ARM, 'affected', 'end'), (BYZ, 'party', ''), (KAR, 'affected', '' if A4 else 'start'),
                                                                                  (LOR, 'affected', '' if A4 else 'start'), (SYU, 'affected', 'phase' if A4 else 'start')],
   'Gagik II was summoned to Constantinople and Ani surrendered to the Byzantines; the title king of kings passed to Kars.', '加吉克二世被召至君士坦丁堡，阿尼降于拜占庭；众王之王之号转归卡尔斯。', src='enwiki;' + BRBG)
ev('Cession of Kars', '卡尔斯之割让', 'evt.annexation', 1065, 1065, [(KAR, 'affected', 'end'), (BYZ, 'party', '')],
   'After Alp Arslan\'s capture of Ani (1064), Gagik-Abas ceded Kars to Byzantium in exchange for lands in Cappadocia.', '阿尔斯兰取阿尼（1064年）后，加吉克-阿巴斯以卡尔斯换卡帕多细亚之地而割予拜占庭。', start_precision='circa', end_precision='circa')
ev('Annexation of Kakheti-Hereti', '卡赫季-赫雷季被吞并', 'evt.annexation', 1104, 1104, [(KAK, 'affected', 'end'), (GEO, 'party', '')],
   'David IV took Kakheti and Hereti and captured Aghsartan II, adding the kingdom to united Georgia.', '大卫四世取卡赫季与赫雷季、擒阿赫萨尔坦二世，并其国于统一之格鲁吉亚。', src='enwiki;' + ILKA)
ev('Seljuk conquest of Lori', '塞尔柱征服洛里', 'evt.invasion', 1111, 1113, [(LOR, 'affected', 'end' if A8 else 'phase'), (SEL, 'party', '')],
   'A Seljuk army invaded Lori and in two years took the kingdom; David II and Abas withdrew to Tavush and Matsnaberd.', '塞尔柱军侵洛里，两年间取其国；大卫二世与阿巴斯退往塔武什与马茨纳贝尔德。')
ev('Georgian conquest of Shirvan', '格鲁吉亚征服希尔万', 'evt.invasion', 1123, 1123, [(SHI, 'affected', '' if A5 else 'end'), (GEO, 'party', '')],
   'After Sultan Mahmud II captured Manuchihr III, David IV took Gulistan and Shamakhi, deposed his son-in-law and annexed Shirvan or its western part.', '苏丹马哈茂德二世擒马努切赫尔三世后，大卫四世取古利斯坦与沙马基，废其婿并吞希尔万或其西部。', src='enwiki;' + IRSV)
ev('Fall of Baghaberd', '巴哈贝尔德陷落', 'evt.siege', 1170, 1170, [(SYU, 'affected', 'end'), (ELD, 'party', '')],
   'The Seljuk amirs under the Eldiguzids took Baghaberd, the last stronghold of the kingdom of Syunik.', '埃尔迪居兹家下之塞尔柱诸埃米尔取休尼克王国末一要塞巴哈贝尔德。', start_precision='circa', end_precision='circa')
ev('Safavid invasion of Shirvan', '萨法维侵希尔万', 'evt.invasion', 1500, 1500, [(SHI, 'affected', 'phase')],
   'Isma\'il I defeated and killed Farrukh Yasar near Jabani and reduced Shirvan to a tributary state.', '伊斯玛仪一世于贾巴尼附近败杀法鲁赫·亚萨尔，使希尔万沦为纳贡国。', src='enwiki;' + IRSV)
ev('Safavid annexation of Shirvan', '萨法维吞并希尔万', 'evt.annexation', 1538, 1538, [(SHI, 'affected', 'end'), (SAF, 'party', '')],
   'Tahmasp I\'s army deposed Shahrukh and made Shirvan a Safavid province under Alqas Mirza.', '塔赫马斯普一世之军废沙赫鲁赫，以希尔万为萨法维行省，由阿尔卡斯·米尔扎治之。', src='enwiki;' + IRSV)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Armenian principalities under the Bagratids (Taron, Khachen, Gugark and others)', name_zh='巴格拉特家下之亚美尼亚诸公国（塔隆、哈琴、古加尔克等）', start=850, end=1250,
            outcome='i5_v3', related_polity_id=ARM, source='enwiki;' + BRBG,
            reason_en='Tested (S184 C130): the Bagratid princes of Taron (to 966), the princes of Khachen and the other houses held their lands under the Bagratid kings, Byzantium or later Georgia '
                      'and served in their overlords\' wars; none conducted lasting war and treaties on its own account (I5 V3) (S197). Syunik (from 987) and the Kiurikians are counted separately',
            reason_zh='经检验（S184 C130）：塔隆之巴格拉特王公（至966年）、哈琴诸王公及其他家族于巴格拉特王、拜占庭或后来之格鲁吉亚下领有其地，并于宗主之战中效力；无一自主进行持久之战争与条约（I5 V3）（S197）。休尼克（987年起）与基乌里克家另计'),
       dict(name_en='Tbilisi under appointed emirs and the elders', name_zh='委任埃米尔与长老治下之第比利斯', start=1062, end=1122, outcome='i5_v1', related_polity_id=TBI, source='enwiki;' + GENT,
            reason_en='After 1062 Bagrat IV briefly held Tbilisi, Alp Arslan gave it to the Shaddadid Fadlun (1068), Bagrat reinstated a local emir as his vassal, and from c. 1080 the elders '
                      '(berebi) governed under Seljuk overlordship until David IV took the city (1122): rulers placed by outside powers or a municipal council under them (V1) (S197)',
            reason_zh='1062年后巴格拉特四世短暂据第比利斯，阿尔斯兰以之予沙达德家之法德伦（1068年），巴格拉特复立一地方埃米尔为其附庸，约1080年起长老（贝雷比）于塞尔柱宗主下治城，至大卫四世取城（1122年）：由外力所立之统治者或其下之市议会（V1）（S197）')]
if A6:
    REC.append(dict(name_en='Emirate of Tbilisi under Ishaq ibn Isma\'il', name_zh='伊斯哈格·本·伊斯玛仪治下之第比利斯埃米尔国', start=833, end=853, outcome='i1', related_polity_id=ABB, source='enwiki;' + GENT,
                    reason_en='Tested (S197 D6): Ishaq succeeded his uncle as emir of a caliphal city (833) and later withheld the tribute and declared independence, but the date of the break is not '
                              'recorded and Bugha\'s campaign (853) ended it; a caliphal emir until a dated break (I1, the S195 D4 reading) (S197 D6 a)',
                    reason_zh='经检验（S197 D6）：伊斯哈格继其叔为哈里发城市之埃米尔（833年），后扣留贡赋、宣布独立，然决裂之年份无载，且布哈之役（853年）终之；在有确切年份之决裂以前为哈里发之埃米尔（I1，S195 D4之读法）（S197 D6 a）'))
if not A7:
    REC.append(dict(name_en='Kaysite emirate of Manzikert', name_zh='曼齐刻尔特之凯斯家埃米尔国', start=860, end=964, outcome='i5_v3', related_polity_id=ARM, source=W,
                    reason_en='Tested (S184 C133): the Kaysite emirs were subject to the ostikans, then tributaries of the Bagratid kings (with hostages), tributaries of Byzantium and from 940 '
                              'vassals of Sayf al-Dawla; their rulers are poorly dated (S197 D7 b)',
                    reason_zh='经检验（S184 C133）：凯斯家埃米尔先属总督，后为巴格拉特王之纳贡者（并质子），为拜占庭之纳贡者，940年起为赛义夫·道拉之附庸；其统治者年份多不明（S197 D7 b）'))
if A8:
    REC.append(dict(name_en='Kiurikians of Tavush and Matsnaberd', name_zh='塔武什与马茨纳贝尔德之基乌里克家', start=1113, end=1145, outcome='i5_v3', related_polity_id=LOR, source=W,
                    reason_en='After the loss of Lori (1113) the Kiurikians held Tavush and Matsnaberd and fought the emirs of Ganja, but formally surrendered their domains to David IV and held them '
                              'under Georgian overlordship (S197 D8 a)',
                    reason_zh='失洛里（1113年）后基乌里克家据塔武什与马茨纳贝尔德，与占贾诸埃米尔交战，然正式将其领地交予大卫四世，于格鲁吉亚宗主下领有之（S197 D8 a）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — the lands pass to polities in the data (Byzantium, Georgia, the Seljuks, the Safavids)

# ------------------------------------------------------------------ 9. relations
d.delete_relation(KAR, ARM, 'vassal_of', '963', reason='replaced by a dated row with a note (S197)', source=W)
REL = [(ABK, BYZ, 'vassal_of', 778, 1008, 'The kings bore the Byzantine court title exousiastes (Obolensky: a client state).', '诸王持拜占庭宫廷称号“统治者”（奥博连斯基：附庸国）。', 'disputed'),
       (ABK, GEO, 'merged_into', 1008, '', 'Bagrat united Abkhazia and Iberia as the Kingdom of Georgia.', '巴格拉特合阿布哈兹与伊比利亚为格鲁吉亚王国。', 'certain'),
       (IBE, BYZ, 'vassal_of', 813 if A1 else 888, 1008, 'The rulers held the Byzantine title kouropalates (investiture).', '诸统治者持拜占庭宫廷总管之衔（册封）。', 'disputed'),
       (IBE, GEO, 'merged_into', 1008, '', 'Bagrat inherited the kingdom and united it with Abkhazia.', '巴格拉特继承其国并与阿布哈兹合并。', 'certain'),
       (HER, SAL, 'vassal_of', 943, 950, 'Ishkhanik paid tribute to the Sallarids.', '伊什哈尼克向萨拉里家纳贡。', 'probable'),
       (HER, GEO, 'merged_into', 1010, '', 'Bagrat III conquered Hereti.', '巴格拉特三世征服赫雷季。', 'probable') if A3 else
       (HER, KAK if A2 else PKA, 'merged_into', 959, '', 'Kvirike II of Kakheti annexed Hereti.', '卡赫季之克维里克二世吞并赫雷季。', 'disputed'),
       (ARM, ABB, 'vassal_of', 885, 945, 'Crowned with the caliph\'s crown; the title shahanshah from the caliph (922).', '以哈里发之冠加冕；“沙汉沙”之衔受自哈里发（922年）。', 'disputed'),
       (ARM, BYZ, 'merged_into', 1045, '', 'Ani surrendered to Byzantium.', '阿尼降于拜占庭。', 'certain'),
       (VAS, SAJ, 'vassal_of', 908, 929, 'Gagik was crowned by Yusuf ibn Abi\'l-Saj.', '加吉克由优素福·本·阿比·萨吉加冕。', 'probable'),
       (VAS, BYZ, 'merged_into', 1021, '', 'Senekerim ceded Vaspurakan to Basil II.', '塞内凯里姆割瓦斯普拉坎予巴西尔二世。', 'certain'),
       (KAR, SEL, 'vassal_of', 1064, 1065, 'Gagik-Abas paid homage to Alp Arslan.', '加吉克-阿巴斯向阿尔斯兰称臣。', 'probable'),
       (KAR, BYZ, 'merged_into', 1065, '', 'Gagik-Abas ceded Kars to Byzantium.', '加吉克-阿巴斯割卡尔斯予拜占庭。', 'probable'),
       (LOR, SEL, 'vassal_of', 1065, 1113, 'Kiurike II paid tribute to Alp Arslan.', '基乌里克二世向阿尔斯兰纳贡。', 'probable'),
       (LOR, GEO, 'merged_into', 1113 if A8 else 1145, '', 'The Kiurikians surrendered their domains to the kings of Georgia.', '基乌里克家将其领地交予格鲁吉亚诸王。', 'disputed'),
       (SYU, SEL, 'vassal_of', 1072, 1103, 'Senekerim ruled with Malik-Shah\'s backing.', '塞内凯里姆得马利克沙之支持而统治。', 'disputed'),
       (SYU, ELD, 'merged_into', 1170, '', 'The Eldiguzid amirs took Baghaberd.', '埃尔迪居兹家诸埃米尔取巴哈贝尔德。', 'probable'),
       (KAK, SEL, 'vassal_of', 1068, 1104, 'Aghsartan I accepted Alp Arslan\'s suzerainty.', '阿赫萨尔坦一世接受阿尔斯兰之宗主权。', 'probable'),
       (KAK, GEO, 'merged_into', 1104, '', 'David IV annexed Kakheti and Hereti.', '大卫四世吞并卡赫季与赫雷季。', 'certain'),
       (SHI, SEL, 'vassal_of', 1066, 1120, 'Fariburz I paid tribute and named the Seljuk sultan on his coins.', '法里布尔兹一世纳贡，钱币上奉塞尔柱苏丹之名。', 'probable'),
       (SHI, GEO, 'vassal_of', 1120 if A5 else 1125, 1225, 'A virtual Georgian protectorate (Iranica).', '实为格鲁吉亚之保护国（伊朗百科全书）。', 'disputed'),
       (SHI, MON, 'vassal_of', 1239, 1260, 'Tributaries of the Mongols, naming the Great Khans on their coins.', '蒙古之纳贡者，钱币上奉大汗之名。', 'probable'),
       (SHI, ILK, 'vassal_of', 1260, 1335, 'Tributaries of the Ilkhans.', '伊儿汗之纳贡者。', 'probable'),
       (SHI, TIM, 'vassal_of', 1386, 1405, 'Ibrahim I was Timur\'s tributary.', '易卜拉欣一世为帖木儿之纳贡者。', 'probable'),
       (SHI, SAF, 'vassal_of', 1501, 1538, 'Tributaries of the Safavids minting their own coins.', '萨法维之纳贡者，自铸钱币。', 'probable'),
       (SHI, SAF, 'merged_into', 1538, '', 'Tahmasp I made Shirvan a Safavid province.', '塔赫马斯普一世以希尔万为萨法维行省。', 'certain'),
       (TBI, GEO, 'merged_into', 1062, '', 'Bagrat IV briefly held Tbilisi at the end of Ja\'farid rule.', '贾法尔家统治告终时巴格拉特四世短暂据第比利斯。', 'disputed')]
if A4:
    REL += [(KAR, ARM, 'vassal_of', 963, 1045, 'The kings of Kars acknowledged their kinsmen at Ani.', '卡尔斯诸王奉阿尼之亲属为宗主。', 'probable'),
            (LOR, ARM, 'vassal_of', 979, 1045, 'Vassal kings of the Bagratids of Ani.', '阿尼巴格拉特家之附庸王。', 'probable'),
            (SYU, ARM, 'vassal_of', 988, 1045, 'Smbat I recognised Smbat II after Abu\'l-Hayja\'s death.', '阿布勒·海加卒后斯姆巴特一世奉斯姆巴特二世。', 'probable')]
if not A2:
    REL += [(PKA, GEO, 'merged_into', 1010, '', 'Bagrat III conquered Kakheti.', '巴格拉特三世征服卡赫季。', 'probable'),
            (KAK, PKA, 'restoration_of', '', '', 'Kvirike III, son of the last chorepiscopus, restored as king (1014).', '末代主教公之子克维里克三世复位称王（1014年）。', 'probable')]
if not A6:
    REL.append((ISH, ABB, 'merged_into', 853, '', 'Bugha al-Kabir restored caliphal rule in Tbilisi.', '布哈·卡比尔于第比利斯恢复哈里发统治。', 'certain'))
if A7:
    REL += [(KAY, ARM, 'vassal_of', 885, 912, 'Tribute and hostages to Ashot I and Smbat I.', '向阿绍特一世与斯姆巴特一世纳贡并质子。', 'probable'),
            (KAY, HMD, 'vassal_of', 945, 964, 'Vassals of Sayf al-Dawla.', '赛义夫·道拉之附庸。', 'probable'),
            (KAY, HMD, 'merged_into', 964, '', 'Sayf al-Dawla took the Kaysite lands.', '赛义夫·道拉取凯斯家之地。', 'probable')]
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(ABK, 'Georgia', 'same', 'Q4962', 'Snapshots 724–1009 (7.1–86.6 thousand km²) named "Georgia" (Wikipedia "Georgia"); those of 778–1009 match the Kingdom of Abkhazia; the data has 778–1008 '
   '(date_check: Cliopatria\'s Wikidata item is not the kingdom\'s, Q325493; its years before 778 are the archons of Abasgia)',
   '快照724—1009年（0.71万至8.66万平方公里），名为“Georgia”（维基“Georgia”）；778—1009年者合于阿布哈兹王国；本数据为778—1008年（date_check：Cliopatria之Wikidata条目非该国之Q325493；778年前者为阿巴斯吉亚执政官）')
CW(IBE, 'Kingdom of the Iberians', 'same', 'Q154816', 'Snapshots 814–999 (24.2–24.6 thousand km²); the data has ' + ('813–1008' if A1 else '888–1008') + ' (date_check: Cliopatria stops at 999)',
   '快照814—999年（2.42万至2.46万平方公里）；本数据为' + ('813—1008年' if A1 else '888—1008年') + '（date_check：Cliopatria止于999年）')
CW(SHI, 'Shirvan', 'same', 'Q638064', 'Snapshots 825–1539 with none for 840–865, 1085–1125 and 1236–1343 (5.7–113.1 thousand km²); Cliopatria\'s item is the region (enwiki Q17526620); the data has '
   + ('861–1538' if A5 else '861–1123 and 1125–1538') + ' (date_check: Cliopatria\'s 825–839 snapshot precedes Haytham\'s independence)',
   '快照825—1539年，840—865年、1085—1125年与1236—1343年无（0.57万至11.31万平方公里）；Cliopatria之条目为地区（英文维基Q17526620）；本数据为' + ('861—1538年' if A5 else '861—1123年与1125—1538年') + '（date_check：Cliopatria 825—839年之快照早于海萨姆独立）')
CW(ARM, 'Bagratid Armenia', 'same', 'Q2622868', 'Snapshots 886–1045 (39.0–99.2 thousand km²); the data has 885–1045', '快照886—1045年（3.90万至9.92万平方公里）；本数据为885—1045年')
CW(VAS, 'Kingdom of Vaspurakan', 'same', 'Q5228183', 'Snapshots 911–1027 (41.0–41.8 thousand km²); the data has 908–1021 (date_check: Cliopatria runs to 1027)', '快照911—1027年（4.10万至4.18万平方公里）；本数据为908—1021年（date_check：Cliopatria延至1027年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #10 Abbasid Caliphate 810–861 (P00313-02),
#     #6 Western Qin (typical small state); the S196 small amirates and the S194 Iberia grades for Caucasian kingdoms.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
LOC = g('C', 'Local wars only.', '仅有地方战事。')
CU = g('C', 'Ordinary output in the regional tradition.', '地区传统中之一般成就。')
GC = g('C', 'Hereditary rule with princes holding their lands.', '世袭统治，王公领有其地。')
SC = g('C', 'Ordinary for the medieval Caucasus.', '中世纪高加索之一般水平。')
MTN = g('C', 'Mountain farming, vines and herds.', '山地农业、葡萄与畜群。')
TRD = g('C', 'Farming and a share of the transit trade.', '农业与部分过境贸易。')
CHU = g('C', 'Churches and monasteries in the regional style.', '地区风格之教堂与修道院。')
VAS_ = g('C', 'A vassal force in its overlords\' wars.', '于宗主战事中为附庸之兵。')
RT = {}
RT[ABK] = [CC(TRD, g('C', 'Won independence with Khazar help; held the Arabs off.', '借可萨之助独立；拒阿拉伯人。'), CU, TC, GC, SC),
           CC(g('B', 'Black Sea ports and the lands of Kartli.', '黑海港口与卡尔特利之地。'), g('B', 'Annexed much of Kartli; held Kakheti and Hereti.', '吞并卡尔特利大部；控制卡赫季与赫雷季。'), CHU, TC, GC, SC),
           CC(g('B', 'Black Sea ports and the lands of Kartli.', '黑海港口与卡尔特利之地。'), g('C', 'Lost Kakheti and Hereti; revolts under Demetrius III.', '失卡赫季与赫雷季；德米特里三世时之叛乱。'),
              g('B', 'Georgian literacy and churches; Alania converted.', '格鲁吉亚文字与教堂；阿兰人改宗。'), TC, GC, SC),
           CC(TRD, g('D', 'Civil war; the throne decided by Tao\'s intervention.', '内战；王位由陶之干预决定。'), CHU, TC, g('D', 'Anarchy under Theodosius III.', '狄奥多西三世时之无政府。'), SC)]
RT[IBE] = ([CC(MTN, g('C', 'Wars with the Arabs of Tbilisi and Kakheti.', '与第比利斯阿拉伯人及卡赫季之战。'), g('C', 'Monasteries of Tao-Klarjeti (Grigol of Khandzta).', '陶-克拉尔杰蒂之修道院（汉兹塔之格里戈尔）。'), TC, GC, SC),
            CC(MTN, LOC, CHU, TC, g('D', 'The patrimony divided among branches.', '祖产分于诸支。'), SC)] if A1 else []) + [
           CC(MTN, g('C', 'Defeated Nasra; pressed by Abkhazia and the Sajids.', '败纳斯拉；受阿布哈兹与萨吉家之压。'), CHU, TC, GC, SC),
           CC(MTN, LOC, g('B', 'Oshki and Khakhuli built in Tao.', '陶建奥什基与哈胡利。'), TC, GC, SC),
           CC(TRD, g('C', 'Gurgen and Bagrat took Kartli with Tao\'s help.', '古尔根与巴格拉特借陶之助取卡尔特利。'), CHU, TC, GC, SC)]
RT[HER] = [CC(MTN, LOC, CU, TC, GC, SC)] + ([CC(MTN, g('C', 'John Senekerim took the right bank of Albania.', '约翰·塞内凯里姆取阿尔巴尼亚右岸。'), g('C', 'Conversion to the Georgian church.', '改宗格鲁吉亚教会。'), TC, GC, SC),
                                             CC(MTN, g('D', 'Occupied by Kakheti; conquered by Bagrat III.', '为卡赫季所占；为巴格拉特三世所征服。'), CU, TC, le('D', 'the succession is unclear.', '继承不明。'), SC)] if A3 else
                                            [CC(MTN, g('C', 'John Senekerim took the right bank of Albania.', '约翰·塞内凯里姆取阿尔巴尼亚右岸。'), g('C', 'Conversion to the Georgian church.', '改宗格鲁吉亚教会。'), TC, GC, SC)])
RT[ARM] = [CC(g('B', 'Revival of farming and trade after Arab rule.', '阿拉伯统治后农业与贸易之复兴。'), g('B', 'Fought the Sajids and the Arab emirs.', '与萨吉家及阿拉伯诸埃米尔交战。'), CHU, TC, g('C', 'A king above the princely houses.', '凌驾王公家族之王。'), SC),
           CC(g('C', 'Recovery after the Sajid devastation.', '萨吉家破坏后之恢复。'), g('B', 'Ashot II the Iron reconquered the kingdom.', '铁腕阿绍特二世收复国土。'), CHU, TC, g('C', 'Rival kings and rebellious vassals.', '诸僭王与叛乱之附庸。'), SC),
           CC(g('B', 'Ani on the trade routes; a large city.', '阿尼位于商路；大城。'), g('B', 'Gagik I kept the peace and the vassal kings.', '加吉克一世保持和平与诸附庸王。'), g('B', 'Ani\'s cathedral and churches (Trdat the architect).', '阿尼大教堂与诸教堂（建筑师特尔达特）。'), g('B', 'Ani\'s walls and masonry vaults.', '阿尼城墙与砖石穹顶。'), g('C', 'Appanage kingdoms of the royal house.', '王室之封国。'), SC),
           CC(g('B', 'Ani still a trading city.', '阿尼仍为商城。'), g('C', 'Divided kingdom; Byzantine pressure.', '分裂之国；拜占庭之压。'), CHU, TC, g('D', 'Division and the will to Byzantium.', '分国与遗赠拜占庭。'), SC)]
RT[VAS] = [CC(TRD, g('C', 'Gagik balanced the Sajids and the Bagratids.', '加吉克周旋于萨吉家与巴格拉特家之间。'), g('B', 'The church of the Holy Cross on Aghtamar.', '阿赫塔马尔之圣十字教堂。'), TC, GC, SC),
           CC(TRD, LOC, CHU, TC, GC, SC), CC(TRD, LOC, CHU, TC, g('D', 'The kingdom shared among three brothers.', '其国由三兄弟分领。'), SC),
           CC(TRD, g('D', 'Turkic raids; ceded to Byzantium.', '突厥人之侵；割予拜占庭。'), CU, TC, GC, SC)]
RT[KAR] = ([CC(TRD, VAS_, CU, TC, GC, SC)] if A4 else []) + [CC(TRD, g('D', 'Homage to Alp Arslan; ceded to Byzantium.', '向阿尔斯兰称臣；割予拜占庭。'), CHU, TC, GC, SC)]
RT[LOR] = ([CC(MTN, g('C', 'David Anhoghin fought Gagik I and the Shaddadids.', '大卫·安霍金与加吉克一世及沙达德家交战。'), CHU, TC, GC, SC)] if A4 else []) + [
           CC(MTN, g('D', 'Tributary to the Seljuks; Lori lost.', '向塞尔柱纳贡；失洛里。'), g('C', 'Haghpat and Sanahin monasteries flourished.', '哈格帕特与萨纳欣修道院繁盛。'), TC, GC, SC)] + (
           [] if A8 else [CC(MTN, LOC, CU, TC, le('C', 'a small princely house.', '小王公家族。'), SC)])
RT[SYU] = ([CC(MTN, VAS_, g('B', 'Tatev monastery and its school.', '塔特夫修道院及其学校。'), TC, GC, SC)] if A4 else []) + [
           CC(MTN, g('C', 'Lost border districts to the Seljuks (1064).', '边地失于塞尔柱（1064年）。'), CHU, TC, GC, SC),
           CC(g('D', 'Kapan and the fortresses lost.', '失卡潘与诸要塞。'), g('D', 'Lost fortress after fortress to the Seljuk amirs.', '要塞相继失于塞尔柱诸埃米尔。'), CU, TC, GC, SC)]
RT[KAK] = ([CC(MTN, g('C', 'Mountain resistance to the Arabs; took Shida Kartli.', '山区抗阿拉伯人；取内卡尔特利。'), CU, TC, g('C', 'Chorepiscopi elected by the nobles.', '主教公由贵族选举。'), SC),
            CC(MTN, LOC, CHU, TC, GC, SC)] if A2 else []) + [
           CC(TRD, g('B', 'Kvirike III defeated the Alans and the Shaddadids.', '克维里克三世败阿兰人与沙达德家。'), CHU, TC, GC, SC),
           CC(TRD, g('C', 'Seljuk vassalage; annexed by David IV.', '塞尔柱附庸；为大卫四世所吞并。'), CHU, TC, GC, SC)]
RT[SHI] = [CC(g('C', 'Farming, silk and the Caspian trade at Baku.', '农业、丝绸与巴库之里海贸易。'), LOC, CU, TC, GC, SC),
           CC(g('C', 'Silk and oil; heavy Seljuk tribute.', '丝绸与石油；塞尔柱重贡。'), g('C', 'Wars with Darband, the Rus and the Oghuz.', '与杰尔宾特、罗斯人及乌古斯人之战。'), CU, TC, GC, SC),
           CC(g('C', 'Silk and oil; the Caspian trade.', '丝绸与石油；里海贸易。'), VAS_, g('B', 'Khaqani and Falaki at court; Nizami\'s dedication.', '哈卡尼与法拉基在廷；内扎米之献诗。'), TC, GC, SC),
           CC(g('C', 'Silk and oil under Mongol tribute.', '蒙古贡赋下之丝绸与石油。'), VAS_, CU, TC, GC, SC),
           CC(g('B', 'Silk exports and Baku\'s trade.', '丝绸出口与巴库贸易。'), g('C', 'Wars with the Qara Qoyunlu and the Safavid sheikhs.', '与黑羊王朝及萨法维谢赫之战。'), g('B', 'The Palace of the Shirvanshahs at Baku.', '巴库之希尔万沙宫。'), TC, GC, SC),
           CC(g('C', 'Silk under Safavid tribute.', '萨法维贡赋下之丝绸。'), VAS_, CU, TC, g('C', 'Succession in the house under Safavid oversight.', '萨法维监视下之家族继承。'), SC)]
RT[TBI] = [CC(g('C', 'A trading city with thermal baths and mills.', '有温泉与水磨之商城。'), LOC, CU, TC, GC, SC), CC(g('C', 'A trading city.', '商城。'), LOC, CU, TC, GC, SC),
           CC(g('C', 'A shrinking trading city.', '日渐萎缩之商城。'), g('D', 'Besieged by the Georgians; emir captured.', '为格鲁吉亚人所围；埃米尔被擒。'), CU, TC, GC, SC)]
if not A6:
    RT[ISH] = [CC(g('C', 'A trading city and its tribute.', '商城及其贡赋。'), g('C', 'Subdued the Georgian princes until Bugha.', '压制格鲁吉亚诸王公至布哈至。'), CU, TC, GC, SC)]
if A7:
    RT[KAY] = [CC(TRD, g('C', 'Led the Arab coalition; rebelled against Smbat I.', '率阿拉伯联盟；叛斯姆巴特一世。'), CU, TC, le('C', 'brothers sharing an emirate.', '兄弟分领埃米尔国。'), SC),
               CC(TRD, VAS_, CU, TC, GC, SC)]
if not A2:
    RT[PKA] = [CC(MTN, g('C', 'Mountain resistance to the Arabs; took Shida Kartli.', '山区抗阿拉伯人；取内卡尔特利。'), CU, TC, g('C', 'Chorepiscopi elected by the nobles.', '主教公由贵族选举。'), SC),
               CC(MTN, LOC, CHU, TC, GC, SC)]
RSRC = {ABK: 'enwiki;' + KNAB, SHI: 'enwiki;' + IRSV, ARM: 'enwiki;' + BRBG, IBE: W, HER: W, VAS: W, KAR: 'enwiki;' + BRBG, LOR: W, KAK: 'enwiki;' + ILKA, TBI: 'enwiki;' + GENT, SYU: W}
for k_, v_ in ((ISH, 'enwiki;' + GENT), (KAY, W), (PKA, 'enwiki;' + ILKA)):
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
