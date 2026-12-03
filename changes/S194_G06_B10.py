"""S194 — S3-G06-B10: Sasanian Iran and the late antique Caucasus and Arabia (the Sasanians, Iberia, Arsacid Armenia, the Qarinvands, the
Dabuyids, the Ghassanids, the Lakhmids; adds Caucasian Albania and Lazica, and the test of the Mihranid princes of Albania), c. 78 BCE – 839 CE.
PROPOSAL 2026-11-17 (not yet applied). Report notes/sessions/2026-11-17-S194-G06-B10.md. Template: changes/S193_G06_B9.py.
West Asia Rules R1–R8 (standards v1.51). Batch size: 41 phases under the defaults (W1 guide about 45); 154 ruler rows researched (118 legacy, 36 new).

Switches (recommendation first; see the report):
  D1 The Sasanian start: 'a' c. 210 (Shapur son of Pabag and then Ardashir rule Pars as kings, as Persis ends; the title king of kings of 224
     is a phase, v1.19) | 'b' 224 (Hormozgan; legacy).
  D2 Iberia's start: 'a' c. 78 BCE (Artoces, the first king named in a contemporary source, Pompey's war of 65; the Pharnavazid kings of the
     medieval Georgian chronicles are the traditional start, rows deleted) | 'b' c. 302 BCE (Pharnavaz I; legacy; a first phase for the chronicle kings).
  D3 The restored Arsacid kingdom of Armenia: 'a' ends in 428 (the Persarmenian kings 387–428 were princes of the house invested by the
     Sasanians; gap 415–422 under Shapur, an outsider) | 'b' ends with the partition of 387 (legacy; the later kings recorded i5_v1).
  D4 Caucasian Albania (add): 'a' the Arsacid kingdom c. 300–510 (gap 462–485); the kings of the 1st century BCE recorded i4 |
     'b' one polity from c. 66 BCE (Oroezes), the Arsacid line a phase.
  D5 The Mihranid princes of Albania (test S184 C113): 'a' recorded i5_v1 (crowned and deposed by Heraclius and Yazdegerd III; caliphal rule
     from 705) | 'b' added as a polity 628–705.
  D6 Lazica's start (add): 'a' c. 131 (Malassas in Arrian's Periplus) | 'b' c. 456 (Gubazes I, the first king with a recorded policy).
  D7 The Ghassanids' start: 'a' c. 502 (Jabala, the first Jafnid in the Byzantine sources, phylarch by treaty) | 'b' c. 220 (Jafna; legacy).
  D8 The Dabuyids' start: 'a' c. 712 (Farrukhan the Great, the first ruler attested by coins) | 'b' c. 642 (Gil Gavbara; legacy).
  D9 The Qarinvands' start: 'a' c. 765 (Vandad Hormozd, the first ruler named after the Dabuyid fall; the earlier Karin lands were a fief of the
     Sasanians and then of the Dabuyids) | 'b' c. 550 (Karin's grant from Khosrow I; legacy).

Run from the repo root:  python changes/S194_G06_B10.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8', 'D9')
SW = {k: os.environ.get(f'S194_{k}', 'a') for k in KEYS}
assert all(SW[k] in 'ab' for k in KEYS), SW
A1, A2, A3, A4, A5, A6, A7, A8, A9 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S194')
DATE = '2026-11-17'
W = 'enwiki'
WA = 'reg.west_asia'
SAS, IB, AR1, AR2, QAR, DAB, GHA, LAK = 'P00158', 'P00109', 'P01403', 'P01404', 'P00246', 'P00276', 'P00155', 'P00162'
ROMR, ROME, BYZ, RASH, UMAY, ABB, TAH, PAR, PRS, ELY, BAV = 'P00089', 'P00142', 'P00176', 'P00273', 'P00286', 'P00313', 'P00331', 'P00116', 'P01889', 'P01888', 'P00282'
LEG = [SAS, IB, AR1, AR2, QAR, DAB, GHA, LAK]
TAG = ('S3-G06-B10 (S194): ', 'S3-G06-B10（S194）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')
SAS_START = 210 if A1 else 224
IB_START = -78 if A2 else -302
GH_START = 502 if A7 else 220
DB_START = 712 if A8 else 642
QA_START = 765 if A9 else 550

IRSD, IRAR, ANIB, HARL, BRGH, GEDH, IRDB, IRKA, HAKO, IRHI = (
    'iranica_sasanian_dynasty', 'iranica_arsacids_armenia', 'anabasis_iberia_kinglist', 'harland_arrian_periplus', 'britannica_ghassanids',
    'gedsh_hirta', 'iranica_dabuyids', 'iranica_karin', 'hakobyan_vachagan', 'iranica_hira')

# ------------------------------------------------------------------ sources (independent sources read 2026-11-17, through search extracts)
for args in [
        (IRSD, 'Encyclopaedia Iranica, "Sasanian dynasty" (read through search extracts)', 'https://www.iranicaonline.org/articles/sasanian-dynasty', DATE,
         'Read through search extracts: the last Persian lineage of rulers to achieve hegemony over much of Western Asia before Islam, ruled 224 CE–650 CE; the overthrow of '
         'the Arsacid royal house in 224 was the outcome of the decline of the Parthian state; Ardašir, pretending to be the heir of the Achaemenids, laid claim to the eastern '
         'provinces of the Roman empire; he adopted Ērānšahr as the official name of his country.'),
        (IRAR, 'C. Toumanoff, "Arsacids vii. The Arsacid dynasty of Armenia", Encyclopaedia Iranica II/5 (1986) (read through search extracts)', 'https://www.iranicaonline.org/articles/arsacids-vii', DATE,
         'Read through search extracts: none of the first eight Arsacids who reigned in Armenia founded a line of kings; it was left to the ninth, Vologases (Vałarš) II (180–191), '
         'to achieve this: his posterity of thirteen kings formed the Armenian Arsacid dynasty; seven Arsacid princes from Parthia came to the Armenian throne interchangeably with six '
         'candidates of Rome; the princes deposed with Iranian connivance the last king, Artaxias (Artašēs) IV, in 428 and brought about the abolition of the monarchy.'),
        (ANIB, 'F. Schleicher, "Vorarbeiten zu einer Königsliste Kaukasisch-Iberiens. 1. Anfänge der Pharnabaziden", Anabasis (journals.ur.edu.pl; read through a search extract)', 'https://journals.ur.edu.pl/anabasis/article/view/10178', DATE,
         'Read through a search extract: with the decline of the Pontic-Armenian alliance the first name of a king appears in classical sources: in 65 BC Pompey subdued a certain '
         'Artoces; in 36 BC we hear of Pharnabazus (II), very probably Artoces\' son; at the turning point from Hellenism to the Roman Empire Pharnabazid rule was firmly established in Iberia.'),
        (HARL, 'P. A. Harland, "Kolchians, Heniochians, Drillians, and others: Arrian on his journey along the Black Sea coast" (translation of Arrian, Periplus Ponti Euxini; read through a search extract)', 'https://www.philipharland.com/Blog/?p=16020', DATE,
         'Read through a search extract: Arrian\'s letter to Hadrian (ca. 131–132 CE) on the peoples of the eastern Black Sea coast, with the kings of the Lazi, Apsilae, Abasgi and Sanigae.'),
        (BRGH, 'Encyclopaedia Britannica, "Ghassanid dynasty" (read through search extracts)', 'https://www.britannica.com/place/ghassan', DATE,
         'Read through search extracts: Arab dynasty prominent as a Byzantine ally (symmachos) in the 6th century; al-Ḥārith ibn Jabalah (reigned 529–569) was given the title '
         'patricius in 529 by Justinian; Byzantine distrust of their miaphysite creed brought down his successors, al-Mundhir (reigned 569–582) and Nuʿmān.'),
        (GEDH, 'Gorgias Encyclopedic Dictionary of the Syriac Heritage, "Ḥirta (al-Ḥīra)" (read through a search extract)', 'https://dev.gedsh.bethmardutho.org/entry/Hirta.html', DATE,
         'Read through a search extract: the name Ḥirtā is indicative of its origin as a nomadic encampment; ʿAmr b. ʿAdī; Mundhir III (506–54) had a Christian mother and wife; the only '
         'Lakhmid king to become openly Christian and persist in his faith was Nuʿmān III (583 – ca. 602).'),
        (IRDB, 'W. Madelung, "Dabuyids", Encyclopaedia Iranica VI/5 (1993) (read through a search extract)', 'https://www.iranicaonline.org/?p=7875', DATE,
         'Read through a search extract: Gāvbāra\'s son Dābūya continued to reside in Gīlān, but Dābūya\'s son Farroḵān moved to Ṭabarestān and fortified the country; it is certain from '
         'numismatic evidence that an espahbad Farroḵān was ruling Ṭabarestān until at least 110/728; Farroḵān and his successors retained only nominal sovereignty over Gīlān and Deylamān.'),
        (IRKA, 'P. Pourshariati, "Kārin", Encyclopaedia Iranica (2017) (read through a search extract)', 'https://iranicaonline.org/articles/karin', DATE,
         'Read through a search extract: Kārin, one of the seven great families of the Parthian and Sasanian periods; the power of the Kārins during the early Sasanian period is '
         'confirmed by inscriptional evidence.'),
        (HAKO, 'A. Hakobyan, "The Creation of a \'Pious\' Image of King Vačʽagan II (r. c. 485–523) of Caucasian Albania", in Forness et al. (eds), The Good Christian Ruler (De Gruyter 2021) (read through a search extract)', 'https://www.degruyter.com/document/doi/10.1515/9783110725612-012/html', DATE,
         'Read through a search extract: the chapter title dates King Vačʽagan of Caucasian Albania to c. 485–523.'),
        (IRHI, 'C. E. Bosworth, "Ḥira", Encyclopaedia Iranica XII/3 (2003) (read through a search extract)', 'https://www.iranicaonline.org/?p=3484', DATE,
         'Read through a search extract: the fortunes of the Lakhmids and Sasanians were so interlinked that the imperial dynasty did not survive for long the poor judgement of '
         'Ḵosrow II Aparviz in deposing in 602 the last Lakhmid king, Noʿmān III.')]:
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
        ('place.vagharshapat', 'Vagharshapat', '瓦加尔沙帕特', 'Vagharshapat (Ejmiatsin), Armavir', '阿尔马维尔省瓦加尔沙帕特（埃奇米阿津）', 'ARM', '40.173', '44.293', 'Q183394', 'Capital of the Arsacid kings of Armenia from Vologases II', '亚美尼亚阿尔沙克诸王自瓦加尔什二世以来之都'),
        ('place.dvin', 'Dvin', '德温', 'Hnaberd, Ararat', '阿拉拉特省赫纳贝尔德', 'ARM', '40.004', '44.578', 'Q429059', 'The Armenian royal seat from Khosrov III (c. 335)', '霍斯罗夫三世（约335年）以来之亚美尼亚王都'),
        ('place.qabala_ancient', 'Kabalaka (Gabala)', '卡巴拉卡（加巴拉）', 'Chukhur Qabala, Qabala District', '盖贝莱区丘胡尔盖贝莱', 'AZE', '40.93', '47.82', '', 'Capital of the kings of Caucasian Albania (hand point, approximate: the ruins near Chukhur Qabala)', '高加索阿尔巴尼亚诸王之都（手定坐标，约略：丘胡尔盖贝莱附近之遗址）'),
        ('place.partaw', 'Partaw (Perozapat)', '帕尔塔瓦（佩罗扎帕特）', 'Barda', '巴尔达', 'AZE', '40.374', '47.127', 'Q842869', 'Seat of the Sasanian marzbans and of Vachagan III in Albania', '萨珊总督与瓦恰甘三世于阿尔巴尼亚之驻地'),
        ('place.archaeopolis', 'Archaeopolis (Nokalakevi)', '阿尔凯奥波利斯（诺卡拉凯维）', 'Nokalakevi, Samegrelo', '萨梅格列罗诺卡拉凯维', 'GEO', '42.357', '42.194', 'Q2586542', 'The royal fortress-city of the kings of Lazica', '拉齐卡诸王之王城要塞'),
        ('place.sari', 'Sari', '萨里', 'Sari, Mazandaran', '马赞德兰省萨里', 'IRN', '36.561', '53.058', 'Q168843', 'Seat of the later Dabuyid ispahbadhs in Tabaristan', '塔巴里斯坦后期达布亚伊斯帕赫巴德之驻地')]:
    d.add_term('places', id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, wikidata=qid, source=W, note_en=nen, note_zh=nzh)
for pid_, lat, lon, qid in (('place.mtskheta', '41.846', '44.719', 'Q180810'), ('place.tbilisi', '41.723', '44.793', 'Q994'), ('place.al_hira', '31.98', '44.39', 'Q310799'),
                            ('place.jabiyah', '32.919', '35.997', 'Q3607443')):
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=qid, source=W, reason='coordinates and QID from the English Wikipedia API (S194)')
if not A4:
    d.add_term('ethnic_groups', id='eth.caucasian_albanian', en='Caucasian Albanian', zh='高加索阿尔巴尼亚人', parent='', level='people', source=W,
               note_en='The tribes of ancient Albania north of the Kura, united under one king by the 1st century BCE (Strabo); not the Albanians of the Balkans', note_zh='库拉河以北古阿尔巴尼亚诸部，前1世纪已统于一王（斯特拉波）；非巴尔干之阿尔巴尼亚人')
d.add_term('ethnic_groups', id='eth.laz', en='Laz', zh='拉兹人', parent='eth.kartvelian_peoples', level='people', source=W,
           note_en='The Lazi of the Roman and Byzantine sources, the people of Lazica (Egrisi)', note_zh='罗马与拜占庭史料中之拉齐人，拉齐卡（埃格里西）之民')
d.add_term('languages', id='lang.caucasian_albanian', en='Caucasian Albanian', zh='高加索阿尔巴尼亚语', parent='', level='language', iso639_3='xag', source=W,
           note_en='The language of ancient Albania, written in its own alphabet from the 5th century (the Sinai palimpsests); ancestor of Udi', note_zh='古阿尔巴尼亚之语言，5世纪起以其本族字母书写（西奈重写本）；乌迪语之祖')

# ------------------------------------------------------------------ 1. adds (S184 C113, C116; test of the Mihranids under D5)
ADD = {}
def add(key, fields, spans, phases, src, why):
    ADD[key] = d.add_polity(fields={'region_id': WA, **fields}, spans=spans, phases=phases, ratings={}, source=src, reason_en=why)
    return ADD[key]
SV = ('A Sasanian vassal kingdom: it kept its own house, army and wars (I5 V1–V3); the king of kings\' confirmation of a prince of the house is investiture. ',
      '萨珊之附庸王国：保有本家王位继承、军队与战事（I5 V1—V3）；万王之王对王室成员之确认属授封。')

# --- Caucasian Albania (C113; D4)
AL_EN = ('S184 C113. The kingdom of Albania (Aghvank, Arran) in the eastern Caucasus between the Kura and the Caspian. ' + (
         'Starts c. 300 with Vachagan I the Brave, the first of the Arsacid kings, a cadet branch of the Parthian house that gained the kingship at the end of the 3rd century '
         '(Gadjiev; S194 D4 a). The kings of the 1st century BCE (Oroezes, who fought Pompey in 65, and Zober, 36 BCE) are known from single campaigns without a succession and '
         'are recorded i4. ' if A4 else
         'Starts c. 66 BCE with Oroezes, king of the Albanians, who fought Pompey on the Alazan (65); Strabo says one king then ruled all the 26 tribes; Zober is named in 36 BCE. '
         'The Arsacid line, a cadet branch of the Parthian house, took the kingship at the end of the 3rd century and is a phase (S194 D4 b). ')
         + 'Shapur II forced Vache I to acknowledge his suzerainty (330s); Urnayr was baptised and fought at Bagavan (372); the Sasanians gave Albania Artsakh, Utik and the right '
         'bank of the Kura after the partition of Armenia (387). Ends the first span c. 462, when Peroz I put down Vache II\'s revolt and abolished the kingship. Kings whose years '
         'are deduced by Gadjiev are entered with circa dates. ' + SV[0] + T_A[0] + 'Pompey\'s war (Plutarch; Strabo after Theophanes of Mytilene).')
AL_ZH = ('S184 C113。库拉河与里海之间东高加索之阿尔巴尼亚王国（阿格万克，阿兰）。' + (
         '以约300年“勇者”瓦恰甘一世为始，其为阿尔沙克诸王之首，阿尔沙克家为帕提亚王室旁支，3世纪末得王位（加吉耶夫；S194 D4 a）。前1世纪诸王（前65年与庞培交战之奥罗埃泽斯、前36年之佐贝尔）'
         '仅见于单次战役而无相继，记为i4。' if A4 else
         '以约前66年阿尔巴尼亚王奥罗埃泽斯为始，其于阿拉赞河与庞培交战（前65年）；斯特拉波言时一王统辖二十六部；前36年见佐贝尔之名。帕提亚王室旁支阿尔沙克一系于3世纪末得王位，为一阶段（S194 D4 b）。')
         + '沙普尔二世迫瓦切一世奉其为宗主（330年代）；乌尔奈尔受洗并参与巴加万之战（372年）；亚美尼亚瓜分后（387年）萨珊以阿尔查赫、乌提克与库拉河右岸予阿尔巴尼亚。约462年佩罗兹一世平瓦切二世之乱、'
         '废王位，第一存续区间终止。加吉耶夫推定在位年之诸王以约数录入。' + SV[1] + T_A[1] + '庞培之战（普鲁塔克；斯特拉波据米蒂利尼之狄奥法内斯）。')
AL2_EN = ('After a gap (462–485: Sasanian marzbans at Partaw), Balash installed Vachagan III the Pious, of the Arsacid house (485): the same house and kingship after 23 years (§3.3). '
          'He held the council of Aghuen and fought Zoroastrianism and paganism. Ends c. 510 with his death (Gadjiev; other reckonings to c. 523), after which Albania was ruled by '
          'Sasanian marzbans.')
AL2_ZH = ('经中断（462—485年：萨珊总督驻帕尔塔瓦）后，巴拉什立阿尔沙克家之“虔诚者”瓦恰甘三世（485年）：同一王室与王权于23年后恢复（§3.3）。其召开阿古恩会议，禁祆教与异教。'
          '约510年其卒而终（加吉耶夫；他说至约523年），其后阿尔巴尼亚由萨珊总督治理。')
AL_PH = ([] if A4 else [P(-66, 300, 'Early kings of the Albanians', '阿尔巴尼亚早期诸王',
                          'From Oroezes (c. 66 BCE): kings of the united Albanian tribes known only from Roman campaigns (Pompey, Canidius, the Alans), until the Arsacid line (c. 300).',
                          '自奥罗埃泽斯（约前66年）起：统一之阿尔巴尼亚诸部之王，仅见于罗马战役（庞培、卡尼迪乌斯、阿兰人），至阿尔沙克一系（约300年）止。')]) + [
        P(300, 387, 'Vachagan I to Vachagan II', '瓦恰甘一世至瓦恰甘二世',
          'From Vachagan I (c. 300): the Arsacid kings under Roman and then Sasanian suzerainty, Urnayr\'s baptism and Bagavan (372), until the gains of 387.',
          '自瓦恰甘一世（约300年）起：先后奉罗马与萨珊为宗主之阿尔沙克诸王，乌尔奈尔受洗与巴加万之战（372年），至387年得地止。'),
        P(387, 462, 'Albania with Artsakh and Utik', '兼有阿尔查赫与乌提克之阿尔巴尼亚',
          'From the cession of the right bank of the Kura (387): Merkhavan to Vache II, the Albanian alphabet and church, Avarayr (451), until Vache II\'s revolt was crushed (c. 462).',
          '自得库拉河右岸（387年）起：梅尔哈万至瓦切二世，阿尔巴尼亚字母与教会，阿瓦雷尔之战（451年），至瓦切二世之乱被平（约462年）止。'),
        P(485, 510, 'Vachagan III', '瓦恰甘三世',
          'The whole second span: from Vachagan III\'s installation by Balash (485): the council of Aghuen and the Christian kingdom, until his death (c. 510).',
          '第二存续区间全部：自巴拉什立瓦恰甘三世（485年）起：阿古恩会议与基督教王国，至其卒（约510年）止。')]
ALB = add('alb', {'evidence_tier': 'A', 'present_day_codes': 'AZE;GEO;RUS', 'name_en': 'Caucasian Albania', 'name_zh': '高加索阿尔巴尼亚', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Caucasian Albania', 'wikidata': 'Q177076', 'founder_en': 'Vachagan I' if A4 else 'Oroezes', 'founder_zh': '瓦恰甘一世' if A4 else '奥罗埃泽斯'},
          [SP(300 if A4 else -66, 462, 'enwiki;' + HAKO, AL_EN, AL_ZH, cert='disputed'), SP(485, 510, 'enwiki;' + HAKO, AL2_EN, AL2_ZH, tag=False, sp='exact')],
          AL_PH, 'enwiki;' + HAKO, TAG[0] + 'S184 C113 (Gadjiev\'s Arsacid list; D4 the start)')

# --- Lazica (C116; D6)
LZ_EN = ('S184 C116. The kingdom of the Lazi (Lazica, Egrisi) in western Georgia, which rose as Colchis broke up under Roman rule. ' + (
         'Starts c. 131 with Malassas, king of the Lazi, named in Arrian\'s report to Hadrian (S194 D6 a); Pacorus is a contemporary of Antoninus Pius. The kings of the 3rd and 4th '
         'centuries are not named in the sources (the kingdom grew and took in Apsilia, Abasgia and the Svans as dependencies). ' if A6 else
         'Starts c. 456 with Gubazes I, the first king of the Lazi with a recorded policy of his own (Priscus) (S194 D6 b). Traditional (nominal) start: c. 131 (Malassas, named by '
         'Arrian, and Pacorus under Antoninus Pius; no king is named for the next three centuries). ')
         + 'Procopius says the Lazi chose their own kings, and the emperor only sent the regalia; they paid no tribute and owed no service. Gubazes I tried to break with Rome (456); '
         'Damnazes was a Sasanian vassal; his son Tzath I turned to Justin I and was baptised (522). Gubazes II called in Khosrow I (541) and then turned back to Byzantium; the Lazic '
         'War (541–562) was fought in his kingdom; the Byzantine generals murdered him (555) and Justinian confirmed his brother Tzath II (556). Ends c. 562: after the peace that '
         'ended the war no king is named, and the later patricians of Lazica (to 697) were Byzantine dignitaries (recorded i5_v1). ' + T_A[0]
         + ('Arrian\'s Periplus (c. 131).' if A6 else 'Priscus (Gubazes I, 456–466).'))
LZ_ZH = ('S184 C116。格鲁吉亚西部之拉齐王国（拉齐卡，埃格里西），兴于科尔喀斯在罗马统治下解体之际。' + (
         '以约131年阿里安上哈德良之报告所载拉齐王马拉萨斯为始（S194 D6 a）；帕科鲁斯与安东尼·庇护同时。3、4世纪诸王史料不载其名（王国渐强，以阿普西利亚、阿巴斯吉亚与斯万人为附属）。' if A6 else
         '以约456年古巴泽斯一世为始，其为首位有自主政策记载之拉齐王（普里斯库斯）（S194 D6 b）。传统（名义）起始：约131年（阿里安所载之马拉萨斯与安东尼·庇护时之帕科鲁斯；其后三百年无王名）。')
         + '普罗科匹厄斯言拉齐人自择其王，皇帝仅授王徽；其不纳贡、不服役。古巴泽斯一世欲脱离罗马（456年）；达姆纳泽斯为萨珊附庸；其子扎特一世转投查士丁一世并受洗（522年）。古巴泽斯二世引霍斯劳一世入境（541年）后复归拜占庭；'
         '拉齐卡战争（541—562年）战于其国；拜占庭诸将杀之（555年），查士丁尼确认其弟扎特二世（556年）。约562年终止：战争终结之和约后不再见王名，其后拉齐卡之显贵（至697年）为拜占庭爵位者（记为i5_v1）。' + T_A[1]
         + ('阿里安《黑海周航记》（约131年）。' if A6 else '普里斯库斯（古巴泽斯一世，456—466年）。'))
LZ_PH = ([P(131, 456, 'Early kings of the Lazi', '早期拉齐诸王',
            'From Malassas (c. 131): Roman client kings known only from Arrian and the Historia Augusta, the rise of Lazica over its neighbours, until Gubazes I (c. 456).',
            '自马拉萨斯（约131年）起：仅见于阿里安与《罗马君王传》之罗马附庸王，拉齐卡凌驾邻部，至古巴泽斯一世（约456年）止。')] if A6 else []) + [
         P(456, 522, 'Gubazes I to Damnazes', '古巴泽斯一世至达姆纳泽斯',
           'From Gubazes I (c. 456): his break with Marcian and reconciliation with Leo I, and Sasanian suzerainty under Damnazes, until Tzath I\'s baptism (522).',
           '自古巴泽斯一世（约456年）起：其与马尔西安决裂、与利奥一世和解，达姆纳泽斯时奉萨珊为宗主，至扎特一世受洗（522年）止。'),
         P(522, 562, 'Tzath I to Tzath II', '扎特一世至扎特二世',
           'From Tzath I\'s investiture by Justin I (522): Byzantine garrisons and Petra, Gubazes II and the Lazic War, until the peace of 562.',
           '自查士丁一世授扎特一世王徽（522年）起：拜占庭驻军与佩特拉，古巴泽斯二世与拉齐卡战争，至562年和约止。')]
LAZ = add('laz', {'evidence_tier': 'A', 'present_day_codes': 'GEO', 'name_en': 'Lazica', 'name_zh': '拉齐卡', 'qualifier_en': '', 'qualifier_zh': '',
                  'enwiki': 'Lazica', 'wikidata': 'Q136884', 'founder_en': 'Malassas' if A6 else 'Gubazes I', 'founder_zh': '马拉萨斯' if A6 else '古巴泽斯一世'},
          [SP(131 if A6 else 456, 562, 'enwiki;' + HARL, LZ_EN, LZ_ZH, cert='disputed')], LZ_PH, 'enwiki;' + HARL, TAG[0] + 'S184 C116 (D6 the start)')

# --- the Mihranid princes of Albania (test of C113's second part; D5 b only)
if not A5:
    MI_EN = ('S184 C113 (second part, tested; S194 D5 b). The principality of Albania under the Mihranid princes, lords of Gardman of Parthian origin with the title Arranshah. '
             'Starts in 628, when Varaz Grigor was crowned in Albania after the Sasanian marzban left Partaw (Heraclius\' war); his son Javanshir fought at al-Qadisiyya, rebelled '
             'against Yazdegerd III, sided with Constans II and then with the caliph, and kept his own army and wars against the Khazars. Ends in 705, when the caliphate took direct '
             'rule after Varaz-Tiridates I; the later Mihranids (to 821) were local lords under the caliphal governors. ' + T_A[0] + 'Movses Kaghankatvatsi\'s History (Javanshir\'s reign).')
    MI_ZH = ('S184 C113（第二部分，检验；S194 D5 b）。米赫兰家诸亲王治下之阿尔巴尼亚公国，其为帕提亚出身之加尔德曼领主，号阿兰沙。以628年为始：时萨珊总督离帕尔塔瓦（希拉克略之战），瓦拉兹·格里戈尔于阿尔巴尼亚加冕；'
             '其子贾万希尔参与卡迪西亚之战，叛耶兹德加德三世，先附君士坦斯二世，后附哈里发，保有军队并与可萨人交战。705年瓦拉兹-梯里达底一世之后哈里发国直接统治而终；其后米赫兰家（至821年）为哈里发总督下之地方领主。'
             + T_A[1] + '莫夫谢斯·卡甘卡特瓦茨《阿尔巴尼亚史》（贾万希尔之世）。')
    MIH = add('mih', {'evidence_tier': 'A', 'present_day_codes': 'AZE', 'name_en': 'Caucasian Albania', 'name_zh': '高加索阿尔巴尼亚', 'qualifier_en': 'Mihranid principality', 'qualifier_zh': '米赫兰公国',
                      'enwiki': 'Mihranids', 'wikidata': '', 'founder_en': 'Varaz Grigor', 'founder_zh': '瓦拉兹·格里戈尔'},
              [SP(628, 705, W, MI_EN, MI_ZH, cert='disputed', sp='exact')],
              [P(628, 669, 'Varaz Grigor and Javanshir', '瓦拉兹·格里戈尔与贾万希尔',
                 'From Varaz Grigor\'s coronation (628): Javanshir\'s wars against the Arabs and the Khazars and his changes of allegiance, until his murder (669).',
                 '自瓦拉兹·格里戈尔加冕（628年）起：贾万希尔抗阿拉伯人与可萨人之战及其屡易所附，至其遇刺（669年）止。'),
               P(669, 705, 'Varaz-Tiridates I', '瓦拉兹-梯里达底一世',
                 'From Varaz-Tiridates I\'s accession (669): a tributary of the caliphate between the Khazars and Byzantium, until direct caliphal rule (705).',
                 '自瓦拉兹-梯里达底一世即位（669年）起：介于可萨与拜占庭之间之哈里发纳贡国，至哈里发国直接统治（705年）止。')],
              W, TAG[0] + 'S184 C113 Mihranids tested (S194 D5 b)')
else:
    MIH = None

# ------------------------------------------------------------------ 1b. names
NAMES = [(SAS, 'official', 'Ērānšahr', '埃兰沙赫尔', '', '', 'The official name from Ardashir I ("realm of the Iranians"; Iranica)', '阿尔达希尔一世以来之正式名称（“伊朗人之国”；伊朗百科全书）'),
         (IB, 'official', 'Kartli', '卡特利', '', '', 'The native name, after the core province', '本族名称，依其核心地区'),
         (ALB, 'alternative', 'Aghvank', '阿格万克', '', '', 'The Armenian name (Persian Arran)', '亚美尼亚语名称（波斯语阿兰）'),
         (LAZ, 'alternative', 'Egrisi', '埃格里西', '', '', 'The Georgian name', '格鲁吉亚语名称'),
         (LAK, 'historiographic', 'Nasrids', '纳斯尔家', '', '', 'After the ruling house, the name many historians prefer', '依其王室，多数史家所取之名'),
         (GHA, 'historiographic', 'Jafnids', '贾夫纳家', '', '', 'After the ruling house', '依其王室')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. fields, spans and re-phasing of the existing polities
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] if tag else '') + en, note_zh=(TAG[1] if tag else '') + zh, drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

# Sasanian Empire (P00158; D1)
SA_EN = ('The empire of the Sasanian house, the realm of the Iranians (Ērānšahr). ' + (
         'Starts c. 210, when Shapur, son of Pabag, ruled Pars from Istakhr after his father had overthrown Gochihr, the last Bazrangid king (205/6), and his brother Ardashir took '
         'the kingship (211/2) and conquered Kerman, Elymais and Characene as king of Pars (S194 D1 a; Persis ends c. 210, S193). After his victory over Artabanus IV at Hormozgan '
         '(224) Ardashir took the title king of kings of the Iranians: an elevation of title, a phase (v1.19). ' if A1 else
         'Starts in 224, when Ardashir I defeated and killed Artabanus IV at Hormozgan and took the title king of kings (S194 D1 b). Nominal start: c. 210 (Shapur and Ardashir, '
         'sons of Pabag, kings of Pars under the Parthians). ')
         + 'Shapur I captured Valerian (260); Shapur II recovered Nisibis and Armenia (363, 387); Peroz died fighting the Hephthalites (484); Kavad I and Khosrow I reformed the '
         'taxes and the army; Khosrow II took Syria, Egypt and Anatolia (603–622) before Heraclius\' counter-attack. After Khosrow II\'s murder (628) a dozen kings and queens '
         'followed in four years; the Arabs won at al-Qadisiyya (636) and Nahavand (642). Ends in 651, when Yazdegerd III was killed near Merv. Nominal end: 679 (Peroz III, son of '
         'Yazdegerd III, king of Persia in exile under Tang protection). ' + T_A[0] + 'the coins and rock inscriptions of Ardashir I and Shapur I and Cassius Dio.')
SA_ZH = ('萨珊家之帝国，即伊朗人之国（埃兰沙赫尔）。' + (
         '以约210年为始：时帕巴格推翻末代巴兹朗吉德王戈奇赫尔（205/6年）后，其子沙普尔自伊斯塔赫尔统治帕尔斯，其弟阿尔达希尔继为王（211/2年），以帕尔斯王之身份征服克尔曼、埃利迈斯与查拉塞内'
         '（S194 D1 a；波西斯约210年终，S193）。224年于霍尔木兹甘胜阿尔达班四世后，阿尔达希尔称伊朗人之万王之王：称号升格，为一阶段（v1.19）。' if A1 else
         '以224年阿尔达希尔一世于霍尔木兹甘败杀阿尔达班四世、称万王之王为始（S194 D1 b）。名义起始：约210年（帕巴格之子沙普尔与阿尔达希尔，帕提亚治下之帕尔斯王）。')
         + '沙普尔一世俘瓦勒良（260年）；沙普尔二世收复尼西比斯与亚美尼亚（363、387年）；佩罗兹与嚈哒作战阵亡（484年）；卡瓦德一世与霍斯劳一世改革赋税与军队；霍斯劳二世取叙利亚、埃及与安纳托利亚（603—622年），'
         '其后希拉克略反攻。霍斯劳二世遇害（628年）后四年间十余位君主相继；阿拉伯人胜于卡迪西亚（636年）与纳哈万德（642年）。651年耶兹德加德三世于梅尔夫附近被杀而终。名义终止：679年（耶兹德加德三世之子佩罗兹三世，'
         '受唐保护之流亡波斯王）。' + T_A[1] + '阿尔达希尔一世与沙普尔一世之钱币、摩崖铭文及卡西乌斯·狄奥。')
d.set_polity(SAS, enwiki='Sasanian Empire', wikidata='Q83891', founder_en='Shapur' if A1 else 'Ardashir I', founder_zh='沙普尔' if A1 else '阿尔达希尔一世', present_day_codes='IRN;IRQ;AFG;TKM;AZE;ARM;GEO;SYR;KWT;BHR;OMN;ARE', source=W + ';' + IRSD)
SPN(SAS, 1, 'enwiki;' + IRSD, SA_EN, SA_ZH, start=SAS_START, end=651, start_precision='circa' if A1 else 'exact', end_precision='exact', certainty='probable')
SA_PH = ([P(210, 224, 'Kings of Pars', '帕尔斯诸王',
            'From Shapur\'s rule at Istakhr (c. 210): Ardashir\'s kingship of Pars (211/2) and his conquests of Kerman, Elymais and Characene, until Hormozgan (224).',
            '自沙普尔统治伊斯塔赫尔（约210年）起：阿尔达希尔为帕尔斯王（211/2年），征服克尔曼、埃利迈斯与查拉塞内，至霍尔木兹甘之战（224年）止。')] if A1 else []) + [
         P(224, 270, 'Ardashir I and Shapur I', '阿尔达希尔一世与沙普尔一世',
           'From Ardashir I\'s title of king of kings (224): the conquest of the Parthian realm, Hatra and Armenia, and Shapur I\'s victories over Gordian III and Valerian, until his death (270).',
           '自阿尔达希尔一世称万王之王（224年）起：征服帕提亚旧境、哈特拉与亚美尼亚，沙普尔一世胜戈尔迪安三世与瓦勒良，至其卒（270年）止。'),
         P(270, 309, 'Hormizd I to Hormizd II', '霍尔米兹德一世至二世',
           'From Hormizd I\'s accession (270): Kartir\'s church, the execution of Mani, Narseh\'s defeat and the peace of Nisibis (298), until Hormizd II\'s death (309).',
           '自霍尔米兹德一世即位（270年）起：卡尔提尔之教会，处死摩尼，纳尔塞战败与尼西比斯和约（298年），至霍尔米兹德二世卒（309年）止。'),
         P(309, 379, 'Shapur II', '沙普尔二世',
           'From Shapur II\'s accession as an infant (309): the Arabian campaign, Nisibis and Amida, Julian\'s defeat (363) and the subjugation of Armenia, until his death (379).',
           '自沙普尔二世幼年即位（309年）起：阿拉伯之役，尼西比斯与阿米达，朱利安之败（363年）与亚美尼亚之征服，至其卒（379年）止。'),
         P(379, 457, 'Ardashir II to Yazdegerd II', '阿尔达希尔二世至耶兹德加德二世',
           'From Ardashir II\'s accession (379): the partition of Armenia (387), the Church of the East (410), Bahram V and the Hephthalite wars, until Yazdegerd II\'s death (457).',
           '自阿尔达希尔二世即位（379年）起：亚美尼亚之瓜分（387年），东方教会（410年），巴赫拉姆五世与嚈哒之战，至耶兹德加德二世卒（457年）止。'),
         P(457, 531, 'Peroz I to Kavad I', '佩罗兹一世至卡瓦德一世',
           'From the war of Hormizd III and Peroz (457): Hephthalite defeats and tribute, famine, the Mazdakite movement and Kavad I\'s reforms and Roman wars, until his death (531).',
           '自霍尔米兹德三世与佩罗兹之争（457年）起：败于嚈哒并纳贡，饥荒，马兹达克运动与卡瓦德一世之改革及对罗马战争，至其卒（531年）止。'),
         P(531, 590, 'Khosrow I and Hormizd IV', '霍斯劳一世与霍尔米兹德四世',
           'From Khosrow I\'s accession (531): the tax and army reforms, the sack of Antioch (540), the end of the Hephthalites and the conquest of Yemen, until Hormizd IV\'s overthrow (590).',
           '自霍斯劳一世即位（531年）起：赋税与军制改革，劫掠安条克（540年），灭嚈哒，征服也门，至霍尔米兹德四世被推翻（590年）止。'),
         P(590, 628, 'Khosrow II', '霍斯劳二世',
           'From Khosrow II\'s accession (590): Bahram Chobin and Vistahm, the war of 602–628 with the conquest of Syria and Egypt, until his overthrow and murder (628).',
           '自霍斯劳二世即位（590年）起：巴赫拉姆·乔宾与维斯塔赫姆，602—628年之战并征服叙利亚与埃及，至其被推翻遇害（628年）止。'),
         P(628, 651, 'Civil war and the Arab conquest', '内战与阿拉伯征服',
           'From Kavad II\'s coup (628): the rival kings and queens, Yazdegerd III, al-Qadisiyya (636) and Nahavand (642), until Yazdegerd III\'s death (651).',
           '自卡瓦德二世政变（628年）起：诸王与女王相争，耶兹德加德三世，卡迪西亚（636年）与纳哈万德（642年），至耶兹德加德三世卒（651年）止。')]
rp(SAS, SA_PH, src='enwiki;' + IRSD)

# Kingdom of Iberia (P00109; D2)
IB_EN = ('The kingdom of Iberia (Kartli) in eastern Georgia, with its capital at Mtskheta. ' + (
         'Starts c. 78 BCE with Artoces, the first king named in a contemporary source: Pompey subdued him in 65 (Appian, Dio; Schleicher); his son Pharnavaz II joined Canidius\' '
         'campaign against Albania (36). Traditional (nominal) start: c. 302 BCE (Pharnavaz I, founder of the kingship in the medieval Georgian chronicles; the five kings before '
         'Artoces are known only from them; S194 D2 a). ' if A2 else
         'Starts c. 302 BCE with Pharnavaz I, founder of the kingship in the medieval Georgian chronicles, which modern scholarship reads as semi-legendary; the citadel of Armazi '
         'and the Hellenistic finds at Mtskheta support a state in the 3rd century BCE (S194 D2 b). Artoces, whom Pompey subdued (65), is the first king named in a contemporary source. ')
         + 'Pharasmanes I put his brother on the Armenian throne (35 CE); an inscription calls Mihrdat I "friend of the Caesars"; Pharasmanes II visited Antoninus Pius in Rome. '
         'The Arsacid kings (from 189) became Sasanian tributaries under Shapur I; the peace of Nisibis (298) gave Iberia back to Rome; Mirian III, first of the Chosroid house, made '
         'Christianity the state religion (c. 319–326). Vakhtang I Gorgasali founded Tbilisi and rebelled against Persia (482–502). Ends in 580, when Hormizd IV abolished the '
         'kingship after the death of Bakur III and Iberia became a Persian province; the presiding princes from 588 are recorded i5_v1. ' + T_A[0]
         + 'Appian and Cassius Dio (Artoces, 65 BCE).')
IB_ZH = ('格鲁吉亚东部之伊比利亚王国（卡特利），都姆茨赫塔。' + (
         '以约前78年阿尔托凯斯为始，其为同时代史料所载之首王：前65年庞培降服之（阿庇安、狄奥；施莱歇）；其子法尔纳瓦兹二世随卡尼迪乌斯攻阿尔巴尼亚（前36年）。传统（名义）起始：约前302年'
         '（法尔纳瓦兹一世，中世纪格鲁吉亚编年史中之开国之君；阿尔托凯斯以前五王仅见于编年史；S194 D2 a）。' if A2 else
         '以约前302年法尔纳瓦兹一世为始，其为中世纪格鲁吉亚编年史中之开国之君，今人视编年史为半传说；阿尔马兹城堡与姆茨赫塔之希腊化遗物支持前3世纪已有国家（S194 D2 b）。庞培所降服之阿尔托凯斯（前65年）为同时代史料所载之首王。')
         + '法拉斯曼内斯一世立其弟为亚美尼亚王（35年）；铭文称米赫尔达特一世为“诸凯撒之友”；法拉斯曼内斯二世赴罗马觐见安东尼·庇护。阿尔沙克诸王（189年起）于沙普尔一世时为萨珊纳贡国；尼西比斯和约（298年）使伊比利亚归于罗马；'
         '霍斯罗伊家首王米里安三世定基督教为国教（约319—326年）。瓦赫坦格一世“戈尔加萨利”建第比利斯并叛波斯（482—502年）。580年巴库尔三世卒，霍尔米兹德四世废王位，伊比利亚成为波斯行省而终；588年以后之首席亲王记为i5_v1。'
         + T_A[1] + '阿庇安与卡西乌斯·狄奥（阿尔托凯斯，前65年）。')
d.set_polity(IB, enwiki='Kingdom of Iberia', wikidata='Q19083', founder_en='Artoces' if A2 else 'Pharnavaz I', founder_zh='阿尔托凯斯' if A2 else '法尔纳瓦兹一世', present_day_codes='GEO;ARM;AZE', source=W + ';' + ANIB)
SPN(IB, 1, 'enwiki;' + ANIB, IB_EN, IB_ZH, start=IB_START, end=580, start_precision='circa', end_precision='exact', certainty='probable' if A2 else 'disputed')
IB_PH = ([] if A2 else [P(-302, -78, 'Pharnavazid kings of the chronicles', '编年史所载法尔纳瓦兹家诸王',
                          'From Pharnavaz I (c. 302 BCE): the kings of the medieval Georgian chronicles, Pharnavaz to Artaxias I, until Artoces\' accession (c. 78 BCE).',
                          '自法尔纳瓦兹一世（约前302年）起：中世纪格鲁吉亚编年史所载诸王，法尔纳瓦兹至阿尔塔克西亚斯一世，至阿尔托凯斯即位（约前78年）止。')]) + [
         P(-78, 1, 'Artoces to Artaxias II', '阿尔托凯斯至阿尔塔克西亚斯二世',
           'From Artoces\' accession (c. 78 BCE): Pompey\'s war (65), Pharnavaz II with Canidius against Albania (36), Mirian II and Artaxias II, until Pharasmanes I (1 CE).',
           '自阿尔托凯斯即位（约前78年）起：庞培之战（前65年），法尔纳瓦兹二世随卡尼迪乌斯攻阿尔巴尼亚（前36年），米里安二世与阿尔塔克西亚斯二世，至法拉斯曼内斯一世（1年）止。'),
         P(1, 116, 'Pharasmanes I to Amazasp I', '法拉斯曼内斯一世至阿马扎斯普一世',
           'From Pharasmanes I (1 CE): Iberian kings on the Armenian throne, the alliance with Rome and Vespasian\'s walls at Armazi (75), until Pharasmanes II (116).',
           '自法拉斯曼内斯一世（1年）起：伊比利亚王子据亚美尼亚王位，与罗马结盟，韦斯巴芗修筑阿尔马兹城墙（75年），至法拉斯曼内斯二世（116年）止。'),
         P(116, 189, 'Pharasmanes II to Amazasp II', '法拉斯曼内斯二世至阿马扎斯普二世',
           'From Pharasmanes II (116): his quarrel with Hadrian and visit to Antoninus Pius, Ghadam and Pharasmanes III, until the Arsacid Rev I (189).',
           '自法拉斯曼内斯二世（116年）起：其与哈德良不睦并赴罗马觐见安东尼·庇护，加达姆与法拉斯曼内斯三世，至阿尔沙克家之列夫一世（189年）止。'),
         P(189, 284, 'Arsacid kings of Iberia', '伊比利亚阿尔沙克诸王',
           'From Rev I (189): the Arsacid house, tribute to Shapur I and Amazasp III among the Sasanian dignitaries, until Mirian III (284).',
           '自列夫一世（189年）起：阿尔沙克家，向沙普尔一世纳贡，阿马扎斯普三世列于萨珊显贵，至米里安三世（284年）止。'),
         P(284, 363, 'Mirian III and the conversion', '米里安三世与改宗',
           'From Mirian III (284): the peace of Nisibis (298), Saint Nino and Christianity as the state religion, Rev II and Sauromaces II, until Julian\'s death left Iberia to Persia (363).',
           '自米里安三世（284年）起：尼西比斯和约（298年），圣尼诺与基督教定为国教，列夫二世与萨乌罗马塞斯二世，至朱利安死后伊比利亚归波斯（363年）止。'),
         P(363, 447, 'Aspacures II to Mihrdat V', '阿斯帕库雷斯二世至米赫尔达特五世',
           'From Aspacures II (363): Persian suzerainty, the divided kingship of 370–378, the viceroys of Lower Kartli and Pharasmanes IV\'s refusal of tribute, until Vakhtang I (447).',
           '自阿斯帕库雷斯二世（363年）起：奉波斯为宗主，370—378年二王分治，下卡特利副王，法拉斯曼内斯四世拒贡，至瓦赫坦格一世（447年）止。'),
         P(447, 580, 'Vakhtang I to Bakur III', '瓦赫坦格一世至巴库尔三世',
           'From Vakhtang I Gorgasali (447): Tbilisi, the patriarchate of Mtskheta and the revolt of 482–502, then kings with little power after 523, until the abolition of the kingship (580).',
           '自瓦赫坦格一世“戈尔加萨利”（447年）起：第比利斯，姆茨赫塔牧首区，482—502年之叛，523年后诸王权力甚微，至王位被废（580年）止。')]
rp(IB, IB_PH, src='enwiki;' + ANIB)

# Kingdom of Armenia (Arsacid; P01403)
AR1_EN = ('The kingdom of Armenia under the Arsacid line of Vologases (Vagharsh) II, the first Arsacid of Armenia whose descendants held the throne by inheritance (Iranica: '
          'Vologases II, 180–191, founded the line of thirteen kings). Starts c. 186 (enwiki; Toumanoff 180). Before him (52–c. 186) the throne passed between Parthian princes and '
          'Roman candidates, none founding a line. He founded Vagharshapat. Caracalla held Khosrov I captive (c. 214–216); Tiridates II resisted Ardashir I. Ends in 252, when Shapur I '
          'conquered Armenia and made his son Hormizd king. ' + T_A[0] + 'Cassius Dio (Khosrov I) and Shapur I\'s inscription at the Ka\'ba-ye Zartosht.')
AR1_ZH = ('阿尔沙克家瓦加尔什二世一系治下之亚美尼亚王国，其为首位后裔世袭王位之亚美尼亚阿尔沙克王（伊朗百科全书：瓦加尔什二世，180—191年，开十三王之世系）。以约186年为始（英文维基；图马诺夫作180年）。'
          '此前（52—约186年）王位轮流由帕提亚王子与罗马所立者占据，皆未立世系。其建瓦加尔沙帕特。卡拉卡拉囚霍斯罗夫一世（约214—216年）；梯里达底二世抗阿尔达希尔一世。252年沙普尔一世征服亚美尼亚、'
          '立其子霍尔米兹德为王而终。' + T_A[1] + '卡西乌斯·狄奥（霍斯罗夫一世）与沙普尔一世之琐罗亚斯德天房铭文。')
d.set_polity(AR1, enwiki='Arsacid dynasty of Armenia', wikidata='Q704151', source=W + ';' + IRAR)
SPN(AR1, 1, 'enwiki;' + IRAR, AR1_EN, AR1_ZH, start=186, end=252, start_precision='circa', end_precision='exact', certainty='disputed')
rp(AR1, [P(186, 217, 'Vologases II and Khosrov I', '瓦加尔什二世与霍斯罗夫一世',
           'From Vologases II (c. 186): the founding of Vagharshapat and Khosrov I\'s reign, until his capture by Caracalla and Tiridates II\'s accession (217).',
           '自瓦加尔什二世（约186年）起：建瓦加尔沙帕特与霍斯罗夫一世之世，至其为卡拉卡拉所擒、梯里达底二世即位（217年）止。'),
         P(217, 252, 'Tiridates II', '梯里达底二世',
           'From Tiridates II\'s accession (217): the war with Ardashir I and the Arsacid refuge in Armenia, until Shapur I\'s conquest (252).',
           '自梯里达底二世即位（217年）起：与阿尔达希尔一世之战及阿尔沙克家避难亚美尼亚，至沙普尔一世征服（252年）止。')], src='enwiki;' + IRAR)

# Kingdom of Armenia (Arsacid, restored; P01404; D3)
AR2_EN = ('The restored Arsacid kingdom of Armenia. Starts c. 287 (Toumanoff; others 298), when Tiridates III, son of Khosrov II, returned with Roman help after 35 years of Sasanian '
          'rule; the peace of Nisibis (298) confirmed him. He made Christianity the state religion with Gregory the Illuminator (c. 301). Khosrov III moved the court to Dvin; Arshak II '
          'fought Shapur II until his capture (368). Ends the first span in 368, when Shapur II occupied Armenia. ' + T_A[0] + 'Ammianus Marcellinus (Arshak II) and Faustus of Byzantium.')
AR2_ZH = ('复国之亚美尼亚阿尔沙克王国。以约287年为始（图马诺夫；他说298年）：时霍斯罗夫二世之子梯里达底三世于萨珊统治35年后借罗马之助归国；尼西比斯和约（298年）确认之。其与启蒙者格里高利定基督教为国教（约301年）。'
          '霍斯罗夫三世迁宫廷于德温；阿尔沙克二世抗沙普尔二世至被俘（368年）。368年沙普尔二世占领亚美尼亚，第一存续区间终止。' + T_A[1] + '阿米亚努斯·马尔凯利努斯（阿尔沙克二世）与拜占庭的浮士德。')
AR22_EN = ('After a gap (368–370: Shapur II occupied Armenia after capturing Arshak II), Pap, son of Arshak II, was restored by Valens (370): a prince of the house. Varazdat and '
           'Arshak III with Vagharsh III followed. ' + (
           'Rome and Persia partitioned Armenia (387); in the Persian part the nobles asked for an Arsacid king and Shapur III crowned Khosrov IV, then Bahram IV put his brother Vramshapuh '
           'on the throne (389): foreign investiture of princes of the house (handoff rule reading; S194 D3 a). Under Vramshapuh Mesrop Mashtots created the Armenian alphabet (c. 405). '
           'Ends the second span in 415, when Yazdegerd I gave the crown to his own son Shapur instead of an Arsacid (an outsider, V1).' if A3 else
           'Ends in 387, when Rome and Persia partitioned Armenia (S194 D3 b). Nominal end: 428 (the Arsacid kings of the Persian part, Khosrov IV, Vramshapuh and Artaxias IV, '
           'crowned by the Sasanians; recorded i5_v1).'))
AR22_ZH = ('经中断（368—370年：沙普尔二世俘阿尔沙克二世后占领亚美尼亚）后，阿尔沙克二世之子帕普由瓦伦斯扶立复位（370年）：王室成员。其后为瓦拉兹达特，与阿尔沙克三世、瓦加尔什三世。' + (
           '罗马与波斯瓜分亚美尼亚（387年）；波斯部分之贵族请立阿尔沙克家为王，沙普尔三世为霍斯罗夫四世加冕，后巴赫拉姆四世立其弟弗拉姆沙普赫（389年）：外力授封王室成员（交接规则解读；S194 D3 a）。'
           '弗拉姆沙普赫时梅斯罗普·马什托茨创亚美尼亚字母（约405年）。415年耶兹德加德一世以其子沙普尔而非阿尔沙克家为王（外人，V1），第二存续区间终止。' if A3 else
           '387年罗马与波斯瓜分亚美尼亚而终（S194 D3 b）。名义终止：428年（波斯部分之阿尔沙克诸王霍斯罗夫四世、弗拉姆沙普赫与阿尔塔克西亚斯四世，萨珊所立；记为i5_v1）。'))
AR23_EN = ('After a gap (415–422: Shapur, son of Yazdegerd I, king of Armenia 415–420, then an interregnum), the nobles asked Bahram V for an Arsacid king and he crowned Artaxias IV, '
           'son of Vramshapuh (422). Ends in 428, when the princes, with Persian connivance, deposed Artaxias IV and the monarchy was abolished (Iranica); Persian marzbans followed.')
AR23_ZH = ('经中断（415—422年：耶兹德加德一世之子沙普尔于415—420年为亚美尼亚王，其后空位）后，贵族请巴赫拉姆五世立阿尔沙克家为王，其为弗拉姆沙普赫之子阿尔塔克西亚斯四世加冕（422年）。'
           '428年诸侯借波斯之默许废阿尔塔克西亚斯四世、王政废止而终（伊朗百科全书）；其后为波斯总督。')
d.set_polity(AR2, enwiki='Arsacid dynasty of Armenia', source=W + ';' + IRAR)
SPN(AR2, 1, 'enwiki;' + IRAR, AR2_EN, AR2_ZH, start=287, end=368, start_precision='circa', end_precision='exact', certainty='disputed')
SPN(AR2, 2, 'enwiki;' + IRAR, AR22_EN, AR22_ZH, tag=False, start=370, end=415 if A3 else 387, start_precision='exact', end_precision='exact', certainty='probable')
if A3:
    d.add_span(AR2, start=422, end=428, start_precision='exact', end_precision='exact', certainty='probable', source='enwiki;' + IRAR,
               phase=dict(name_en='Artaxias IV', name_zh='阿尔塔克西亚斯四世'), note_en=AR23_EN, note_zh=AR23_ZH)
rp(AR2, [P(287, 330, 'Tiridates III', '梯里达底三世',
           'From Tiridates III\'s restoration (c. 287): the peace of Nisibis (298) and the conversion with Gregory the Illuminator (c. 301), until his death (330).',
           '自梯里达底三世复位（约287年）起：尼西比斯和约（298年）与启蒙者格里高利之改宗（约301年），至其卒（330年）止。'),
         P(330, 368, 'Khosrov III to Arshak II', '霍斯罗夫三世至阿尔沙克二世',
           'From Khosrov III\'s accession (330): the court at Dvin, Tiran and Arshak II between Rome and Persia, until Arshak II\'s capture and the Persian occupation (368).',
           '自霍斯罗夫三世即位（330年）起：宫廷迁德温，蒂兰与阿尔沙克二世周旋于罗马与波斯之间，至阿尔沙克二世被俘、波斯占领（368年）止。'),
         P(370, 387, 'Pap to Arshak III', '帕普至阿尔沙克三世',
           'From Pap\'s restoration by Valens (370): Varazdat, Arshak III and Vagharsh III, until the partition of Armenia (387).',
           '自瓦伦斯复立帕普（370年）起：瓦拉兹达特、阿尔沙克三世与瓦加尔什三世，至亚美尼亚之瓜分（387年）止。')]
    + ([P(387, 415, 'Khosrov IV and Vramshapuh', '霍斯罗夫四世与弗拉姆沙普赫',
          'From the partition (387): the Persian part under Khosrov IV and Vramshapuh, the Armenian alphabet (c. 405), until Yazdegerd I gave the crown to his son Shapur (415).',
          '自瓜分（387年）起：波斯部分之霍斯罗夫四世与弗拉姆沙普赫，亚美尼亚字母（约405年），至耶兹德加德一世以王冠予其子沙普尔（415年）止。'),
        P(422, 428, 'Artaxias IV', '阿尔塔克西亚斯四世',
          'The whole third span: from Artaxias IV\'s coronation by Bahram V (422) until the princes deposed him and the monarchy ended (428).',
          '第三存续区间全部：自巴赫拉姆五世为阿尔塔克西亚斯四世加冕（422年）起，至诸侯废之、王政终结（428年）止。')] if A3 else []), src='enwiki;' + IRAR)

# Qarinvand dynasty (P00246; D9)
QA_EN = ('The Qarinvand ispahbadhs of the mountains of Tabaristan, a branch of the Parthian House of Karen (Iranica "Kārin"). ' + (
         'Starts c. 765 with Vandad Hormozd, the first ruler named after the Abbasids overthrew the Dabuyids (760), who held the highlands with his own army as a tributary of the '
         'caliphs (S194 D9 a). Earlier, Karin\'s lands south of Amol, granted by Khosrow I (550s), were a fief within the Sasanian Empire, and in the 7th century an unnamed '
         'Qarinvand held lands granted by the Dabuyids (recorded i1). ' if A9 else
         'Starts in the 550s, when Khosrow I granted Karin, a descendant of Sukhra, lands south of Amol for his help against the Turks (S194 D9 b). No ruler is named between Karin and '
         'Vandad Hormozd (765). ')
         + 'Vandad Hormozd and the Bavandid Sharwin I led the revolts of 772 and 782–785 against the caliphate and gave hostages to Harun al-Rashid (805). Shahriyar I the Bavandid '
         'drove out Mazyar (817), who returned with Abbasid troops (822/3), united Tabaristan and was recognised by the caliph. Ends in 839, when the Tahirids captured Mazyar; his '
         'brother Quhyar, who had betrayed him, was killed by his Daylamite soldiers. The later Qarinvands (to the 11th century) were minor lords under the Bavandids and the Alids. '
         + T_A[0] + 'al-Tabari\'s annals (the revolts of 782–785; Mazyar).')
QA_ZH = ('塔巴里斯坦山区之卡伦家伊斯帕赫巴德，出自帕提亚卡伦家（伊朗百科全书“卡伦”）。' + (
         '以约765年温达德·霍尔木兹德为始，其为阿拔斯推翻达布亚家（760年）后首见之统治者，以自有军队据山区，为哈里发之纳贡者（S194 D9 a）。此前霍斯劳一世所赐卡伦于阿莫勒以南之领地（550年代）为萨珊帝国境内之封地，'
         '7世纪有一佚名卡伦家领受达布亚家所赐之地（记为i1）。' if A9 else
         '以550年代为始：时霍斯劳一世以苏赫拉之后裔卡伦助战突厥有功，赐以阿莫勒以南之地（S194 D9 b）。卡伦至温达德·霍尔木兹德（765年）之间无统治者名。')
         + '温达德·霍尔木兹德与巴文德家之沙尔温一世领导772年与782—785年之反哈里发起事，并向哈伦·拉希德纳质（805年）。巴文德家沙赫里亚尔一世逐马兹亚尔（817年），马兹亚尔率阿拔斯军归（822/3年），统一塔巴里斯坦并获哈里发承认。'
         '839年塔希尔家擒马兹亚尔而终；出卖其兄之库亚尔为其德莱木士兵所杀。其后卡伦家（至11世纪）为巴文德家与阿里家治下之小领主。' + T_A[1] + '泰伯里编年史（782—785年之起事；马兹亚尔）。')
QA2_EN = ('After a gap (817–822: Shahriyar I the Bavandid held the Qarinvand lands while Mazyar was at al-Ma\'mun\'s court), Mazyar returned with the Abbasid governor Musa ibn Hafs '
          '(822/3): the same ruler (§3.3). He killed the Bavandid Shapur, united the highlands and took Amol. Ends in 839 with his capture by the Tahirids.')
QA2_ZH = ('经中断（817—822年：马兹亚尔居马蒙宫廷期间，巴文德家沙赫里亚尔一世据卡伦家领地）后，马兹亚尔随阿拔斯总督穆萨·本·哈夫斯归（822/3年）：同一统治者（§3.3）。其杀巴文德家之沙普尔，统一山区并取阿莫勒。'
          '839年为塔希尔家所擒而终。')
d.set_polity(QAR, enwiki='Qarinvand dynasty', wikidata='Q17014713', founder_en='Vandad Hormozd' if A9 else 'Karin', founder_zh='温达德·霍尔木兹德' if A9 else '卡伦', source=W + ';' + IRKA)
SPN(QAR, 1, 'enwiki;' + IRKA, QA_EN, QA_ZH, start=QA_START, end=839, start_precision='circa', end_precision='exact', certainty='disputed')
d.add_gap(QAR, last_year=817, resume_year=822, source='enwiki;' + IRKA, reason_en='Shahriyar I held the Qarinvand lands while Mazyar was in exile')
SPN(QAR, 2, 'enwiki;' + IRKA, QA2_EN, QA2_ZH, tag=False, start=822, end=839, start_precision='circa', end_precision='exact', certainty='probable')
rp(QAR, ([] if A9 else [P(550, 651, 'Karin and his heirs under the Sasanians', '萨珊治下之卡伦及其后嗣',
                          'From Khosrow I\'s grant to Karin (550s): a mountain lordship in Tabaristan under the Sasanians, until the fall of the empire (651).',
                          '自霍斯劳一世赐地予卡伦（550年代）起：萨珊治下塔巴里斯坦之山区领地，至帝国覆亡（651年）止。'),
                        P(651, 765, 'Under the Dabuyids', '达布亚家治下',
                          'From the fall of the Sasanians (651): Qarinvand lands held from the Dabuyids, until Vandad Hormozd (765).',
                          '自萨珊覆亡（651年）起：领受达布亚家所赐之卡伦家领地，至温达德·霍尔木兹德（765年）止。')]) + [
         P(765, 817, 'Vandad Hormozd and Qarin', '温达德·霍尔木兹德与卡林',
           'From Vandad Hormozd (c. 765): the revolts against the caliphate (772, 782–785), hostages to Harun al-Rashid and Qarin\'s Byzantine campaign, until Mazyar\'s expulsion (817).',
           '自温达德·霍尔木兹德（约765年）起：反哈里发之起事（772年、782—785年），向哈伦·拉希德纳质与卡林之拜占庭之役，至马兹亚尔被逐（817年）止。'),
         P(822, 839, 'Mazyar', '马兹亚尔',
           'The whole second span: from Mazyar\'s return with Abbasid troops (822/3): Tabaristan united under him, until his capture by the Tahirids (839).',
           '第二存续区间全部：自马兹亚尔率阿拔斯军归（822/3年）起：塔巴里斯坦统一于其下，至为塔希尔家所擒（839年）止。')], src='enwiki;' + IRKA)

# Dabuyid dynasty (P00276; D8)
DB_EN = ('The Dabuyid ispahbadhs of Tabaristan, who claimed descent from Jamasp, brother of Kavad I. ' + (
         'Starts c. 712 with Farrukhan the Great, the first member of the house attested by coins (Iranica: coins of the espahbad Farrukhan to at least 728) (S194 D8 a). Traditional '
         '(nominal) start: c. 642 (Gil Gavbara and his son Dabuya, rulers of Gilan in Ibn Isfandiyar\'s History of Tabaristan, 1216; recorded i4). Farrukhan moved from Gilan to '
         'Tabaristan and fortified it; modern scholars put his rise earlier, in the 670s. ' if A8 else
         'Starts c. 642 with Gil Gavbara, who held Gilan and Tabaristan in the tumults of the Arab conquest, after Ibn Isfandiyar (S194 D8 b); his son Dabuya received titles from '
         'Yazdegerd III. Farrukhan the Great, who moved to Tabaristan, is the first member attested by coins. ')
         + 'Farrukhan defeated the invasion of Yazid ibn al-Muhallab (716–717); Khurshid, a child under the regency of his uncle Farrukhan the Little, later tried to break with the '
         'caliphate and backed Sunbadh\'s revolt. Ends in 760, when al-Mansur\'s armies took Tabaristan and Khurshid fled to Daylam, where he died (761). ' + T_A[0]
         + 'the Arab-Sasanian coins of Farrukhan and Khurshid.')
DB_ZH = ('塔巴里斯坦之达布亚家伊斯帕赫巴德，自称卡瓦德一世之弟贾马斯普之后。' + (
         '以约712年法鲁汉大帝为始，其为本家首位有钱币可证者（伊朗百科全书：伊斯帕赫巴德法鲁汉之钱币至少至728年）（S194 D8 a）。传统（名义）起始：约642年（伊本·伊斯凡迪亚尔《塔巴里斯坦史》（1216年）中之吉兰统治者'
         '吉尔·加夫巴拉及其子达布亚；记为i4）。法鲁汉自吉兰迁塔巴里斯坦并筑防；今人推其兴起于670年代。' if A8 else
         '以约642年吉尔·加夫巴拉为始，其于阿拉伯征服之乱中据吉兰与塔巴里斯坦，依伊本·伊斯凡迪亚尔（S194 D8 b）；其子达布亚受耶兹德加德三世之封号。迁塔巴里斯坦之法鲁汉大帝为本家首位有钱币可证者。')
         + '法鲁汉击退亚齐德·本·穆哈拉布之入侵（716—717年）；幼主霍尔希德由其叔小法鲁汉摄政，后欲脱离哈里发并助孙巴德之乱。760年曼苏尔之军取塔巴里斯坦，霍尔希德逃往德莱木，卒于彼（761年）而终。' + T_A[1]
         + '法鲁汉与霍尔希德之阿拉伯-萨珊式钱币。')
d.set_polity(DAB, enwiki='Dabuyid dynasty', wikidata='Q2816439', founder_en='Farrukhan the Great' if A8 else 'Gil Gavbara', founder_zh='法鲁汉大帝' if A8 else '吉尔·加夫巴拉', source=W + ';' + IRDB)
SPN(DAB, 1, 'enwiki;' + IRDB, DB_EN, DB_ZH, start=DB_START, end=760, start_precision='circa', end_precision='exact', certainty='probable' if A8 else 'disputed')
rp(DAB, ([] if A8 else [P(642, 712, 'Gil Gavbara and Dabuya', '吉尔·加夫巴拉与达布亚',
                          'From Gil Gavbara (c. 642): rulers of Gilan with Tabaristan in Ibn Isfandiyar\'s account, until Farrukhan the Great (c. 712).',
                          '自吉尔·加夫巴拉（约642年）起：伊本·伊斯凡迪亚尔所述据吉兰兼塔巴里斯坦之统治者，至法鲁汉大帝（约712年）止。')]) + [
         P(712, 741, 'Farrukhan the Great and Dadhburzmihr', '法鲁汉大帝与达德布尔兹米赫尔',
           'From Farrukhan the Great (c. 712): the defence of Tabaristan against Yazid ibn al-Muhallab (716–717) and Dadhburzmihr\'s short reign, until Khurshid\'s accession (741).',
           '自法鲁汉大帝（约712年）起：抗亚齐德·本·穆哈拉布保卫塔巴里斯坦（716—717年）与达德布尔兹米赫尔之短暂在位，至霍尔希德即位（741年）止。'),
         P(741, 760, 'Khurshid', '霍尔希德',
           'From Khurshid\'s accession under a regent (741): the Abbasid revolution, Abu Muslim and Sunbadh, until al-Mansur\'s conquest of Tabaristan (760).',
           '自霍尔希德在摄政下即位（741年）起：阿拔斯革命，阿布·穆斯林与孙巴德，至曼苏尔征服塔巴里斯坦（760年）止。')], src='enwiki;' + IRDB)

# Ghassanids (P00155; D7)
GH_EN = ('The Jafnid kings of Ghassan, the Arab allies (foederati) of the Byzantine Empire in Syria and Arabia, with their seat at Jabiyah. ' + (
         'Starts c. 502 with Jabala (Gabalas), the first Jafnid in the Byzantine sources: after raiding Palestine he became a phylarch by treaty (502) (S194 D7 a). Traditional '
         '(nominal) start: c. 220 (Jafna in the Arab genealogies; the kings before Jabala are traditional, with highly uncertain dates; recorded i4). ' if A7 else
         'Starts c. 220 with Jafna, son of Amr, of the Arab genealogical tradition (S194 D7 b); the kings before Jabala (502) have highly uncertain dates; the Ghassanids first '
         'appear in a record in 473 (Amorkesos). ')
         + 'Justinian made al-Harith son of Jabala king and supreme phylarch of all the Arab allies (529); he fought at Callinicum (531) and killed al-Mundhir III of Hira (554). '
         'Al-Mundhir son of al-Harith burned Hira (575) but was arrested for treason (581/2). Ends in 584, when the Byzantines arrested al-Nu\'man and broke the confederation into '
         'its tribes. Nominal end: 638 (the later phylarchs, Jafna 587–591 and Jabala ibn al-Ayham, who led the Arab allies at the Yarmuk and withdrew to Anatolia; recorded i5_v1). '
         + 'Byzantine client kings: they kept their own succession, army and wars (I5 V1–V3); the emperor\'s confirmation of a prince of the house is investiture. ' + T_A[0]
         + 'Procopius and Malalas (al-Harith, 528–569).')
GH_ZH = ('加萨尼贾夫纳家诸王，拜占庭帝国于叙利亚与阿拉伯之阿拉伯同盟者（同盟军），驻贾比耶。' + (
         '以约502年贾巴拉（加巴拉斯）为始，其为拜占庭史料中首见之贾夫纳家人：侵扰巴勒斯坦后依约为部落首领（502年）（S194 D7 a）。传统（名义）起始：约220年（阿拉伯谱系中之贾夫纳；贾巴拉以前诸王属传说，年代极不确定；记为i4）。' if A7 else
         '以约220年阿拉伯谱系传统中阿姆尔之子贾夫纳为始（S194 D7 b）；贾巴拉（502年）以前诸王年代极不确定；加萨尼人首见记载于473年（阿莫尔克索斯）。')
         + '查士丁尼立贾巴拉之子哈里斯为王及全体阿拉伯同盟者之最高首领（529年）；其参与卡利尼库姆之战（531年），杀希拉之蒙齐尔三世（554年）。哈里斯之子蒙齐尔焚希拉（575年），后以叛国罪被捕（581/2年）。'
         '584年拜占庭拘押努阿曼、拆散联盟为诸部而终。名义终止：638年（其后之部落首领，587—591年之贾夫纳与贾巴拉·本·艾亚姆，后者率阿拉伯同盟军战于雅尔穆克并退往安纳托利亚；记为i5_v1）。'
         + '拜占庭附庸王：保有本家王位继承、军队与战事（I5 V1—V3）；皇帝对王室成员之确认属授封。' + T_A[1] + '普罗科匹厄斯与马拉拉斯（哈里斯，528—569年）。')
d.set_polity(GHA, enwiki='Ghassanids', wikidata='Q733668', founder_en='Jabala' if A7 else 'Jafnah ibn Amr', founder_zh='贾巴拉' if A7 else '贾夫纳·本·阿姆尔', present_day_codes='SYR;JOR;ISR;PSE;SAU', source=W + ';' + BRGH)
SPN(GHA, 1, 'enwiki;' + BRGH, GH_EN, GH_ZH, start=GH_START, end=584, start_precision='circa' if A7 else 'century', end_precision='exact', certainty='probable' if A7 else 'disputed')
rp(GHA, ([] if A7 else [P(220, 502, 'Traditional kings', '传说诸王',
                          'From Jafna (c. 220): the kings of the Arab genealogies, the migration into Syria and Amorkesos\' treaty (473), until Jabala\'s treaty (502).',
                          '自贾夫纳（约220年）起：阿拉伯谱系所载诸王，迁入叙利亚与阿莫尔克索斯之约（473年），至贾巴拉之约（502年）止。')]) + [
         P(502, 528, 'Jabala', '贾巴拉',
           'From Jabala\'s treaty with Anastasius (502): a Byzantine phylarch with his own raids and wars, until his death at Thannuris (528).',
           '自贾巴拉与阿纳斯塔修斯订约（502年）起：自有侵掠与战事之拜占庭部落首领，至其战殁于坦努里斯（528年）止。'),
         P(528, 569, 'Al-Harith son of Jabala', '哈里斯·本·贾巴拉',
           'From al-Harith\'s accession (528): king of all the Arab allies (529), Callinicum (531), the Miaphysite church and the victory over al-Mundhir III (554), until his death (569).',
           '自哈里斯即位（528年）起：全体阿拉伯同盟者之王（529年），卡利尼库姆之战（531年），一性论教会，胜蒙齐尔三世（554年），至其卒（569年）止。'),
         P(569, 584, 'Al-Mundhir and al-Nu\'man', '蒙齐尔与努阿曼',
           'From al-Mundhir\'s accession (569): the burning of Hira (575), his arrest (581/2) and al-Nu\'man\'s refusal of Maurice\'s terms, until the confederation was broken up (584).',
           '自蒙齐尔即位（569年）起：焚希拉（575年），其被捕（581/2年）与努阿曼拒莫里斯之条件，至联盟被拆散（584年）止。')], src='enwiki;' + BRGH)

# Lakhmid Kingdom (P00162)
LK_EN = ('The Nasrid kings of al-Hira, the Arab allies of the Sasanian Empire on the Euphrates. Starts c. 293 with Amr son of Adi, "Amr of the Lakhm" among the vassals of Narseh in the '
         'Paikuli inscription (enwiki: traditionally c. 293–302; the Arab lists give 268). His son Imru\' al-Qays, "king of all the Arabs" on his tomb at Namara (328), campaigned '
         'to Najran. Ends the first span in 363, when the Persians gave Hira to Aws ibn Qallam, who was not of the house (V1). ' + SV[0] + 'Little is known of the Lakhmids between '
         'the 4th and the late 5th century; the succession follows al-Tabari. ' + T_A[0] + 'the Paikuli inscription (c. 293) and the Namara inscription (328).')
LK_ZH = ('希拉之纳斯尔家诸王，萨珊帝国于幼发拉底河之阿拉伯同盟者。以约293年阿迪之子阿姆尔为始，派库利铭文列“拉赫姆之阿姆尔”于纳尔塞之附庸（英文维基：传统作约293—302年；阿拉伯王表作268年）。'
         '其子伊姆鲁·盖斯于纳马拉墓志（328年）称“全体阿拉伯人之王”，远征纳季兰。363年波斯以希拉予非王室之奥斯·本·卡拉姆（V1），第一存续区间终止。' + SV[1] + '4世纪至5世纪末之拉赫姆史事所知甚少；相继依泰伯里。'
         + T_A[1] + '派库利铭文（约293年）与纳马拉铭文（328年）。')
LK2_EN = ('After a gap (363–368: Aws ibn Qallam, set up from outside the house), Imru\' al-Qays II son of Amr returned (368). Al-Nu\'man I built the palace of Khawarnaq; al-Mundhir I '
          'put Bahram V on the Persian throne (420). Ends the second span in 503, when Abu Ya\'fur ibn Alqama, not of the house, held Hira (uncertain).')
LK2_ZH = ('经中断（363—368年：王室外所立之奥斯·本·卡拉姆）后，阿姆尔之子伊姆鲁·盖斯二世复位（368年）。努阿曼一世建哈瓦尔纳克宫；蒙齐尔一世扶巴赫拉姆五世登波斯王位（420年）。'
          '503年非王室之阿布·亚富尔·本·阿勒卡迈据希拉（不确），第二存续区间终止。')
LK3_EN = ('After a gap (503–505: Abu Ya\'fur), al-Mundhir III son of al-Nu\'man (505–554) made Hira the strongest Arab power: he raided Syria, fought at Callinicum (531) and the '
          'Romans paid him to keep the peace (561), until the Ghassanids killed him (554). Ends in 602, when Khosrow II deposed and executed al-Nu\'man III, the first Christian '
          'king, and made Hira a province under Iyas ibn Qabisa.')
LK3_ZH = ('经中断（503—505年：阿布·亚富尔）后，努阿曼之子蒙齐尔三世（505—554年）使希拉成为最强之阿拉伯势力：侵掠叙利亚，参与卡利尼库姆之战（531年），罗马纳款求和（561年），至其为加萨尼人所杀（554年）。'
          '602年霍斯劳二世废杀首位基督徒国王努阿曼三世、以希拉为行省由伊亚斯·本·盖比萨治理而终。')
d.set_polity(LAK, enwiki='Lakhmid kingdom', wikidata='Q943191', present_day_codes='IRQ;KWT;SAU;BHR', source=W + ';' + GEDH)
SPN(LAK, 1, 'enwiki;' + GEDH, LK_EN, LK_ZH, start=293, end=602, start_precision='circa', end_precision='exact', certainty='disputed')
d.add_gap(LAK, last_year=363, resume_year=368, source='enwiki;' + GEDH, reason_en='Aws ibn Qallam, not of the house, held Hira')
d.add_gap(LAK, last_year=503, resume_year=505, source='enwiki;' + GEDH, reason_en='Abu Ya\'fur ibn Alqama, not of the house, held Hira (uncertain)')
SPN(LAK, 1, 'enwiki;' + GEDH, LK_EN, LK_ZH, start=293, end=363, start_precision='circa', end_precision='exact', certainty='disputed')
SPN(LAK, 2, 'enwiki;' + GEDH, LK2_EN, LK2_ZH, tag=False, start=368, end=503, start_precision='exact', end_precision='circa', certainty='disputed')
SPN(LAK, 3, 'enwiki;' + GEDH + ';' + IRHI, LK3_EN, LK3_ZH, tag=False, start=505, end=602, start_precision='circa', end_precision='exact', certainty='probable')
rp(LAK, [P(293, 363, 'Amr son of Adi to Amr II', '阿迪之子阿姆尔至阿姆尔二世',
           'From Amr son of Adi (c. 293): a Sasanian vassal at Hira, Imru\' al-Qays I "king of all the Arabs" (died 328) and Amr II, until Aws ibn Qallam (363).',
           '自阿迪之子阿姆尔（约293年）起：驻希拉之萨珊附庸，“全体阿拉伯人之王”伊姆鲁·盖斯一世（卒于328年）与阿姆尔二世，至奥斯·本·卡拉姆（363年）止。'),
         P(368, 418, 'Imru\' al-Qays II and al-Nu\'man I', '伊姆鲁·盖斯二世与努阿曼一世',
           'From Imru\' al-Qays II\'s return (368): al-Nu\'man I, the palace of Khawarnaq and the upbringing of Bahram V at Hira, until al-Mundhir I (418).',
           '自伊姆鲁·盖斯二世复位（368年）起：努阿曼一世，哈瓦尔纳克宫与巴赫拉姆五世于希拉之成长，至蒙齐尔一世（418年）止。'),
         P(418, 503, 'Al-Mundhir I to al-Nu\'man II', '蒙齐尔一世至努阿曼二世',
           'From al-Mundhir I (418): Bahram V placed on the Persian throne (420), al-Aswad, al-Mundhir II and al-Nu\'man II, until Abu Ya\'fur (503).',
           '自蒙齐尔一世（418年）起：扶巴赫拉姆五世登波斯王位（420年），阿斯瓦德、蒙齐尔二世与努阿曼二世，至阿布·亚富尔（503年）止。'),
         P(505, 554, 'Al-Mundhir III', '蒙齐尔三世',
           'From al-Mundhir III\'s return (505): raids into Syria, the Kindite interlude, Callinicum (531) and Roman payments, until his death at the hands of the Ghassanids (554).',
           '自蒙齐尔三世复位（505年）起：侵掠叙利亚，金达插曲，卡利尼库姆之战（531年）与罗马之岁币，至其为加萨尼人所杀（554年）止。'),
         P(554, 602, 'Amr III to al-Nu\'man III', '阿姆尔三世至努阿曼三世',
           'From Amr III\'s accession (554): the poets of Hira, Qabus and al-Mundhir IV, al-Nu\'man III\'s conversion, until his deposition by Khosrow II (602).',
           '自阿姆尔三世即位（554年）起：希拉之诗人，卡布斯与蒙齐尔四世，努阿曼三世改宗，至其为霍斯劳二世所废（602年）止。')], src='enwiki;' + GEDH)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] in LEG}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title='title.king', role='monarch', *, sp='circa', ep='circa', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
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
def FL(pid, en, zh, y, x_en='', x_zh='', cert='disputed', src=W, alt_en='', alt_zh='', rid=None, title='title.king', role='monarch', y2=None, lst=('enwiki', '英文维基')):
    return R(pid, rid, en, zh, y, y if y2 is None else y2, sp='floruit', ep='floruit', cert=cert, x_en=x_en, x_zh=x_zh, src=src, alt_en=alt_en, alt_zh=alt_zh, title=title, role=role, lst=lst)
def DEL(rid, why):
    d.delete_ruler(rid, reason=why, source=W); DROP.add(rid)
EX = dict(sp='exact', ep='exact', cert='certain')
SH, K, RC = 'title.shahanshah', 'title.king', 'rival_claimant'

# --- Sasanians (enwiki "List of monarchs of the Sasanian Empire"; Iranica)
SS = 'enwiki;' + IRSD
LS = ('enwiki "List of monarchs of the Sasanian Empire"', '英文维基“萨珊王朝君主列表”')
if A1:
    R(SAS, None, 'Shapur', '沙普尔', 210, 212, K, ep='circa', cert='probable', src=W, lst=('enwiki "Shapur (son of Pabag)"', '英文维基“沙普尔（帕巴格之子）”'),
      x_en='son of Pabag, king of Pars (from 207–210 to 211/2); Pabag, who took Istakhr in 205/6, died between 207 and 210 and is counted with Persis\' end', x_zh='帕巴格之子，帕尔斯王（207—210年至211/2年）；205/6年取伊斯塔赫尔之帕巴格卒于207—210年间，其年计入波西斯之终')
    R(SAS, None, 'Ardashir I', '阿尔达希尔一世', 212, 224, K, ep='exact', cert='probable', src=SS, lst=LS, x_en='king of Pars from 211/2 until Hormozgan', x_zh='211/2年起为帕尔斯王，至霍尔木兹甘之战')
R(SAS, 'R003353', 'Ardashir I', '阿尔达希尔一世', 224, 242, SH, sp='exact', cert='probable', src=SS, lst=LS, x_en='king of kings from Hormozgan (224); died February 242', x_zh='自霍尔木兹甘之战（224年）称万王之王；242年2月卒')
for rid, en, zh, s, e, kw in [
        ('R003354', 'Shapur I', '沙普尔一世', 240, 270, dict(x_en='co-ruler from 12 April 240; captured Valerian (260)', x_zh='240年4月12日起为共治者；俘瓦勒良（260年）')),
        ('R003355', 'Hormizd I', '霍尔米兹德一世', 270, 271, dict(x_en='earlier king of Armenia (252–270)', x_zh='曾为亚美尼亚王（252—270年）')),
        ('R003356', 'Bahram I', '巴赫拉姆一世', 271, 274, dict(x_en='Mani executed under Kartir\'s influence', x_zh='卡尔提尔影响下处死摩尼')),
        ('R003357', 'Bahram II', '巴赫拉姆二世', 274, 293, {}),
        ('R003358', 'Bahram III', '巴赫拉姆三世', 293, 293, dict(x_en='about four months; abdicated to Narseh', x_zh='约四个月；让位于纳尔塞')),
        ('R003359', 'Narseh', '纳尔塞', 293, 302, dict(x_en='the Paikuli inscription; defeated by Galerius (298)', x_zh='派库利铭文；败于伽列里乌斯（298年）')),
        ('R003360', 'Hormizd II', '霍尔米兹德二世', 302, 309, {}),
        ('R003361', 'Narseh II', '纳尔塞二世', 309, 309, dict(alt_en='Adur Narseh', alt_zh='阿杜尔·纳尔塞', x_en='a few months; murdered by the nobles', x_zh='数月；为贵族所杀')),
        ('R003362', 'Shapur II', '沙普尔二世', 309, 379, dict(x_en='crowned as an infant', x_zh='襁褓中加冕')),
        ('R003363', 'Ardashir II', '阿尔达希尔二世', 379, 383, {}),
        ('R003364', 'Shapur III', '沙普尔三世', 383, 388, dict(x_en='the partition of Armenia (387)', x_zh='瓜分亚美尼亚（387年）')),
        ('R003365', 'Bahram IV', '巴赫拉姆四世', 388, 399, {}),
        ('R003366', 'Yazdegerd I', '耶兹德加德一世', 399, 420, dict(x_en='recognised the Church of the East (410)', x_zh='承认东方教会（410年）')),
        ('R003367', 'Shapur IV', '沙普尔四世', 420, 420, dict(x_en='briefly; earlier king of Armenia (415–420)', x_zh='在位甚短；曾为亚美尼亚王（415—420年）')),
        ('R003368', 'Khosrow', '霍斯劳', 420, 420, dict(x_en='installed by the nobles, removed by Bahram V', x_zh='贵族所立，为巴赫拉姆五世所废')),
        ('R003369', 'Bahram V', '巴赫拉姆五世', 420, 438, dict(x_en='raised at Hira; took the throne with Lakhmid troops', x_zh='成长于希拉；借拉赫姆军得位')),
        ('R003370', 'Yazdegerd II', '耶兹德加德二世', 438, 457, {}),
        ('R003371', 'Hormizd III', '霍尔米兹德三世', 457, 459, dict(x_en='overthrown by his brother Peroz with Hephthalite help', x_zh='其弟佩罗兹借嚈哒之助推翻之')),
        ('R003373', 'Balash', '巴拉什', 484, 488, {}),
        ('R003374', 'Kavad I', '卡瓦德一世', 488, 496, dict(x_en='first reign; deposed by the nobles', x_zh='第一次在位；为贵族所废')),
        ('R003375', 'Jamasp', '贾马斯普', 496, 498, {}),
        ('R003376', 'Kavad I', '卡瓦德一世', 498, 531, dict(x_en='restored with Hephthalite help; died 13 September 531', x_zh='借嚈哒之助复位；531年9月13日卒')),
        ('R003377', 'Khosrow I', '霍斯劳一世', 531, 579, dict(alt_en='Anushirvan', alt_zh='阿努希尔万', x_en='13 September 531 – February 579', x_zh='531年9月13日—579年2月')),
        ('R003378', 'Hormizd IV', '霍尔米兹德四世', 579, 590, {}),
        ('R003379', 'Khosrow II', '霍斯劳二世', 590, 590, dict(x_en='first reign; driven out by Bahram Chobin', x_zh='第一次在位；为巴赫拉姆·乔宾所逐')),
        ('R003381', 'Khosrow II', '霍斯劳二世', 591, 628, dict(alt_en='Parviz', alt_zh='帕尔维兹', x_en='restored with Maurice\'s help; overthrown and killed (628)', x_zh='借莫里斯之助复位；被推翻遇害（628年）')),
        ('R003382', 'Kavad II', '卡瓦德二世', 628, 628, dict(x_en='a few months; killed his brothers', x_zh='数月；尽杀其兄弟')),
        ('R003383', 'Ardashir III', '阿尔达希尔三世', 628, 630, dict(x_en='a child under the regent Mah-Adhur Gushnasp', x_zh='幼主，马赫-阿杜尔·古什纳斯普摄政')),
        ('R003389', 'Yazdegerd III', '耶兹德加德三世', 632, 651, dict(x_en='killed near Merv (651)', x_zh='于梅尔夫附近被杀（651年）'))]:
    R(SAS, rid, en, zh, s, e, SH, sp='exact', ep='exact', cert=kw.pop('cert', 'probable'), src=SS, lst=LS, **kw)
R(SAS, 'R003372', 'Peroz I', '佩罗兹一世', 459, 484, SH, sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='rival king from 457; killed by the Hephthalites (484)', x_zh='457年起为对立之王；为嚈哒所杀（484年）')
R(SAS, None, 'Peroz I', '佩罗兹一世', 457, 459, SH, role=RC, sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='revolted against his brother Hormizd III', x_zh='起兵反其兄霍尔米兹德三世')
R(SAS, 'R003380', 'Bahram Chobin', '巴赫拉姆·乔宾', 590, 591, SH, sp='exact', ep='exact', cert='probable', src=SS, lst=LS, alt_en='Bahram VI', alt_zh='巴赫拉姆六世', x_en='Mihranid general who seized the throne', x_zh='夺取王位之米赫兰家将军')
R(SAS, None, 'Vistahm', '维斯塔赫姆', 591, 595, SH, role=RC, cert='probable', src=W, lst=('enwiki "Vistahm"', '英文维基“维斯塔赫姆”'), x_en='Ispahbudhan uncle of Khosrow II; ruled the Iranian east in revolt', x_zh='霍斯劳二世之舅，伊斯帕赫布丹家；叛据伊朗东部')
R(SAS, 'R003384', 'Shahrbaraz', '沙赫尔巴拉兹', 630, 630, SH, sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='27 April – 17 June 630; Mihranid general', x_zh='630年4月27日—6月17日；米赫兰家将军')
R(SAS, 'R003385', 'Boran', '布兰', 630, 630, 'title.queen', sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='first reign; queen of queens; deposed', x_zh='第一次在位；后中之后；被废')
R(SAS, 'R003386', 'Shapur V', '沙普尔五世', 630, 630, SH, sp='exact', ep='exact', cert='probable', src=SS, lst=LS, alt_en='Shapur-i Shahrvaraz', alt_zh='沙普尔·沙赫尔瓦拉兹', x_en='son of Shahrbaraz; a few days', x_zh='沙赫尔巴拉兹之子；数日')
R(SAS, None, 'Khosrow III', '霍斯劳三世', 630, 630, SH, role=RC, sp='exact', ep='exact', cert='disputed', src=SS, lst=LS, x_en='held parts of Khorasan about three months', x_zh='据呼罗珊一部约三个月')
R(SAS, None, 'Peroz II', '佩罗兹二世', 630, 630, SH, role=RC, sp='exact', ep='exact', cert='disputed', src=SS, lst=LS, x_en='great-grandson of Khosrow I; killed after a few days', x_zh='霍斯劳一世之曾孙；数日后被杀')
R(SAS, 'R003387', 'Azarmidokht', '阿扎尔米多赫特', 630, 631, 'title.queen', sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='daughter of Khosrow II, raised by the Parsig faction', x_zh='霍斯劳二世之女，帕尔西格派所立')
R(SAS, None, 'Hormizd V', '霍尔米兹德五世', 630, 631, SH, role=RC, sp='exact', ep='exact', cert='disputed', src=SS, lst=LS, alt_en='Farrukh Hormizd', alt_zh='法鲁赫·霍尔米兹德', x_en='Ispahbudhan leader of the Pahlav faction; killed on Azarmidokht\'s orders', x_zh='伊斯帕赫布丹家，帕赫拉夫派首领；奉阿扎尔米多赫特之命被杀')
R(SAS, None, 'Hormizd VI', '霍尔米兹德六世', 630, 632, SH, role=RC, sp='exact', ep='exact', cert='disputed', src=SS, lst=LS, x_en='proclaimed by Shahrbaraz\'s troops at Nisibis', x_zh='沙赫尔巴拉兹之军于尼西比斯所立')
R(SAS, None, 'Khosrow V', '霍斯劳五世', 631, 631, SH, role=RC, sp='exact', ep='exact', cert='disputed', src=SS, lst=LS, x_en='crowned at Ctesiphon about a month', x_zh='于泰西封加冕约一月')
R(SAS, 'R003388', 'Boran', '布兰', 631, 632, 'title.queen', sp='exact', ep='exact', cert='probable', src=SS, lst=LS, x_en='second reign, June 631 – June 632, under Rostam Farrokhzad', x_zh='第二次在位，631年6月—632年6月，鲁斯塔姆·法罗赫扎德掌权')
R(SAS, None, 'Khosrow IV', '霍斯劳四世', 632, 642, SH, role=RC, cert='disputed', src=SS, lst=LS, x_en='claimant in some provinces against Yazdegerd III', x_zh='于若干行省与耶兹德加德三世相争')

# --- Iberia (enwiki "List of monarchs of Georgia"; Toumanoff's chronology)
SI = 'enwiki;' + ANIB
LI = ('enwiki "List of monarchs of Georgia" (Toumanoff)', '英文维基“格鲁吉亚君主列表”（图马诺夫）')
CHR = ('known only from the medieval Georgian chronicles', '仅见于中世纪格鲁吉亚编年史')
for rid, en, zh, s, e in [('R002667', 'Pharnavaz I', '法尔纳瓦兹一世', -302, -234), ('R002668', 'Sauromaces I', '萨乌罗马塞斯一世', -234, -159),
                          ('R002669', 'Mirian I', '米里安一世', -159, -109), ('R002670', 'Pharnajom', '法尔纳乔姆', -109, -90), ('R002671', 'Artaxias I', '阿尔塔克西亚斯一世', -90, -78)]:
    if A2:
        DEL(rid, 'known only from the medieval Georgian chronicles; Iberia starts with Artoces, the first king in a contemporary source (S194 D2 a)')
    else:
        R(IB, rid, en, zh, s, e, cert='disputed', src=W, lst=LI, x_en=CHR[0], x_zh=CHR[1])
R(IB, 'R002672', 'Artoces', '阿尔托凯斯', -78, -63, cert='probable', src=SI, lst=LI, x_en='subdued by Pompey (65 BCE)', x_zh='为庞培所降服（前65年）')
for rid, en, zh, s, e, kw in [
        ('R002673', 'Pharnavaz II', '法尔纳瓦兹二世', -63, -30, dict(x_en='joined Canidius against Albania (36 BCE)', x_zh='随卡尼迪乌斯攻阿尔巴尼亚（前36年）')),
        ('R002674', 'Mirian II', '米里安二世', -30, -20, {}), ('R002675', 'Artaxias II', '阿尔塔克西亚斯二世', -20, 1, {}),
        ('R002676', 'Pharasmanes I', '法拉斯曼内斯一世', 1, 58, dict(alt_en='Pharasmanes the Great', alt_zh='法拉斯曼内斯大王', x_en='set his brother Mithridates on the Armenian throne (35)', x_zh='立其弟米特里达梯为亚美尼亚王（35年）')),
        ('R002677', 'Mihrdat I', '米赫尔达特一世', 58, 106, dict(x_en='"friend of the Caesars" in the Mtskheta inscription', x_zh='姆茨赫塔铭文称“诸凯撒之友”')),
        ('R002678', 'Amazasp I', '阿马扎斯普一世', 106, 116, {}),
        ('R002679', 'Pharasmanes II', '法拉斯曼内斯二世', 116, 132, dict(alt_en='Pharasmanes the Valiant', alt_zh='勇者法拉斯曼内斯', x_en='visited Antoninus Pius in Rome', x_zh='赴罗马觐见安东尼·庇护')),
        ('R002680', 'Ghadam', '加达姆', 132, 135, {}), ('R002681', 'Pharasmanes III', '法拉斯曼内斯三世', 135, 185, {}), ('R002682', 'Amazasp II', '阿马扎斯普二世', 185, 189, {}),
        ('R002683', 'Rev I', '列夫一世', 189, 216, dict(alt_en='Rev the Just', alt_zh='公正者列夫', x_en='first of the Arsacid kings of Iberia', x_zh='伊比利亚阿尔沙克诸王之首')),
        ('R002684', 'Vache', '瓦切', 216, 234, {}), ('R002685', 'Bakur I', '巴库尔一世', 234, 249, dict(alt_en='Bacurius I', alt_zh='巴库里乌斯一世')),
        ('R002686', 'Mihrdat II', '米赫尔达特二世', 249, 265, {}), ('R002688', 'Aspacures I', '阿斯帕库雷斯一世', 265, 284, {}),
        ('R002689', 'Mirian III', '米里安三世', 284, 361, dict(x_en='first of the Chosroid house; made Christianity the state religion', x_zh='霍斯罗伊家首王；定基督教为国教')),
        ('R002691', 'Sauromaces II', '萨乌罗马塞斯二世', 361, 363, dict(x_en='first reign; expelled by Shapur II', x_zh='第一次在位；为沙普尔二世所逐')),
        ('R002692', 'Aspacures II', '阿斯帕库雷斯二世', 363, 365, dict(alt_en='Varaz-Bakur I', alt_zh='瓦拉兹-巴库尔一世', x_en='set up by Shapur II', x_zh='沙普尔二世所立')),
        ('R002693', 'Mihrdat III', '米赫尔达特三世', 365, 380, dict(x_en='shared the kingdom with Sauromaces II 370–378', x_zh='370—378年与萨乌罗马塞斯二世分治')),
        ('R002694', 'Aspacures III', '阿斯帕库雷斯三世', 380, 394, {}), ('R002695', 'Trdat', '特尔达特', 394, 406, {}),
        ('R002696', 'Pharasmanes IV', '法拉斯曼内斯四世', 406, 409, dict(x_en='refused tribute to Persia', x_zh='拒向波斯纳贡')),
        ('R002697', 'Mihrdat IV', '米赫尔达特四世', 409, 411, {}), ('R002698', 'Archil', '阿尔奇尔', 411, 435, {}), ('R002699', 'Mihrdat V', '米赫尔达特五世', 435, 447, {}),
        ('R002700', 'Vakhtang I', '瓦赫坦格一世', 447, 522, dict(alt_en='Vakhtang Gorgasali', alt_zh='瓦赫坦格·戈尔加萨利', x_en='founded Tbilisi; revolt of 482–502; enwiki 447–522 (Toumanoff 447–522; other reckonings end 502)', x_zh='建第比利斯；482—502年之叛；英文维基447—522年（他说止于502年）')),
        ('R002701', 'Dachi', '达奇', 522, 534, {}), ('R023686', 'Bakur II', '巴库尔二世', 534, 547, {}), ('R023687', 'Pharasmanes V', '法拉斯曼内斯五世', 547, 561, {})]:
    R(IB, rid, en, zh, s, e, cert='probable', src=W, lst=LI, **kw)
R(IB, 'R002687', 'Amazasp III', '阿马扎斯普三世', 260, 265, role=RC, cert='probable', src=W, lst=LI, x_en='anti-king; listed among the Sasanian dignitaries', x_zh='对立之王；列于萨珊显贵')
R(IB, 'R002690', 'Rev II', '列夫二世', 345, 361, cert='probable', src=W, lst=LI, x_en='co-king with his father Mirian III', x_zh='与其父米里安三世共为王')
R(IB, None, 'Sauromaces II', '萨乌罗马塞斯二世', 370, 378, role=RC, cert='probable', src=W, lst=LI, x_en='restored by Valens in the west of the kingdom (diarchy with Mihrdat III)', x_zh='瓦伦斯复立于王国西部（与米赫尔达特三世分治）')
R(IB, 'R023688', 'Pharasmanes VI', '法拉斯曼内斯六世', 561, '', cert='probable', src=W, lst=LI, x_en='end of reign unknown', x_zh='在位终年不详')
R(IB, 'R023689', 'Bakur III', '巴库尔三世', '', 580, ep='exact', cert='probable', src=W, lst=LI, x_en='start of reign unknown; the last king', x_zh='即位年不详；末代国王')

# --- Arsacid Armenia (enwiki "Arsacid dynasty of Armenia"; Iranica)
SA = 'enwiki;' + IRAR
LA = ('enwiki "Arsacid dynasty of Armenia"', '英文维基“亚美尼亚阿尔沙克王朝”')
R(AR1, 'R023712', 'Vologases II', '瓦加尔什二世', 186, 198, cert='disputed', src=SA, lst=LA, alt_en='Vagharsh II', alt_zh='瓦加尔什二世', x_en='enwiki 186–198; Toumanoff 180–191', x_zh='英文维基186—198年；图马诺夫180—191年')
R(AR1, 'R023713', 'Khosrov I', '霍斯罗夫一世', 198, 217, cert='probable', src=SA, lst=LA, x_en='held captive by Caracalla c. 214–216', x_zh='约214—216年为卡拉卡拉所囚')
R(AR1, 'R023714', 'Tiridates II', '梯里达底二世', 217, 252, ep='exact', cert='probable', src=SA, lst=LA)
R(AR2, 'R023715', 'Tiridates III', '梯里达底三世', 287, 330, cert='disputed', src=SA, lst=LA, x_en='restored c. 287 (Toumanoff) or 298; baptised by Gregory the Illuminator', x_zh='约287年（图马诺夫）或298年复位；受启蒙者格里高利之洗')
R(AR2, 'R023716', 'Khosrov III', '霍斯罗夫三世', 330, 339, cert='probable', src=SA, lst=LA, x_en='moved the court to Dvin', x_zh='迁宫廷于德温')
R(AR2, 'R023717', 'Tiran', '蒂兰', 339, 350, cert='probable', src=SA, lst=LA)
R(AR2, 'R023718', 'Arshak II', '阿尔沙克二世', 350, 368, ep='exact', cert='probable', src=SA, lst=LA, x_en='captured by Shapur II', x_zh='为沙普尔二世所俘')
R(AR2, 'R023719', 'Pap', '帕普', 370, 374, sp='exact', cert='probable', src=SA, lst=LA, x_en='restored by Valens; murdered on Roman orders', x_zh='瓦伦斯复立；奉罗马之命遇害')
R(AR2, 'R023720', 'Varazdat', '瓦拉兹达特', 374, 378, cert='probable', src=SA, lst=LA)
R(AR2, 'R023721', 'Arshak III', '阿尔沙克三世', 378, 387 if not A3 else 389, cert='probable', src=SA, lst=LA, x_en='king in the Roman part after the partition until c. 389', x_zh='瓜分后为罗马部分之王至约389年')
R(AR2, 'R023722', 'Vagharsh III', '瓦加尔什三世', 378, 386, cert='probable', src=SA, lst=LA, x_en='co-king with Arshak III', x_zh='与阿尔沙克三世共为王')
if A3:
    LAp = ('enwiki "Khosrov IV of Armenia", "Vramshapuh", "Artaxias IV"', '英文维基“亚美尼亚霍斯罗夫四世”、“弗拉姆沙普赫”、“阿尔塔克西亚斯四世”')
    R(AR2, None, 'Khosrov IV', '霍斯罗夫四世', 387, 389, cert='probable', src=SA, lst=LAp, x_en='crowned by Shapur III at the nobles\' request (enwiki also 385); deposed by Bahram IV', x_zh='应贵族之请由沙普尔三世加冕（英文维基亦作385年）；为巴赫拉姆四世所废')
    R(AR2, None, 'Vramshapuh', '弗拉姆沙普赫', 389, 414, cert='probable', src=SA, lst=LAp, x_en='brother of Khosrov IV; the Armenian alphabet (c. 405)', x_zh='霍斯罗夫四世之弟；亚美尼亚字母（约405年）')
    R(AR2, None, 'Khosrov IV', '霍斯罗夫四世', 414, 415, cert='disputed', src=SA, lst=LAp, x_en='restored after his release (enwiki: perhaps 417–418)', x_zh='获释后复位（英文维基：或417—418年）')
    R(AR2, None, 'Artaxias IV', '阿尔塔克西亚斯四世', 422, 428, sp='exact', ep='exact', cert='probable', src=SA, lst=LAp, alt_en='Artashir IV', alt_zh='阿尔塔希尔四世', x_en='son of Vramshapuh; deposed at the princes\' request', x_zh='弗拉姆沙普赫之子；应诸侯之请被废')

# --- Qarinvands (enwiki "Qarinvand dynasty", "Wandad Hurmuzd", "Mazyar")
LQ = ('enwiki "Qarinvand dynasty", "Wandad Hurmuzd", "Mazyar"', '英文维基“卡伦王朝”、“温达德·霍尔木兹德”、“马兹亚尔”')
IS = 'title.ispahbad'
if not A9:
    FL(QAR, 'Karin', '卡伦', 555, x_en='granted lands south of Amol by Khosrow I (550s)', x_zh='霍斯劳一世赐以阿莫勒以南之地（550年代）', title=IS, lst=LQ)
R(QAR, 'R004572', 'Vandad Hormozd', '温达德·霍尔木兹德', 765, 809, IS, cert='probable', src=W, lst=LQ, alt_en='Vindadhhurmuzd', alt_zh='温达德霍尔穆兹德', x_en='765–809 (the dynasty article: died 815)', x_zh='765—809年（王朝条目：卒于815年）')
R(QAR, 'R004573', 'Qarin ibn Vandad Hormozd', '卡林·本·温达德·霍尔木兹德', 809, 817, IS, cert='disputed', src=W, lst=LQ, x_en='809 or 815–817; campaigned against Byzantium for al-Ma\'mun', x_zh='809或815—817年；为马蒙征拜占庭')
R(QAR, 'R004574', 'Mazyar', '马兹亚尔', 817, 817, IS, cert='probable', src=W, lst=LQ, x_en='first reign; expelled by Shahriyar I', x_zh='第一次在位；为沙赫里亚尔一世所逐')
R(QAR, None, 'Mazyar', '马兹亚尔', 822, 839, IS, ep='exact', cert='probable', src=W, lst=LQ, x_en='returned with Abbasid troops (822/3); captured by the Tahirids', x_zh='率阿拔斯军归（822/3年）；为塔希尔家所擒')
R(QAR, 'R004575', 'Quhyar', '库亚尔', 839, 839, IS, sp='exact', ep='exact', cert='probable', src=W, lst=LQ, x_en='killed by his Daylamite soldiers', x_zh='为其德莱木士兵所杀')

# --- Dabuyids (enwiki "Dabuyid dynasty"; Iranica)
LD = ('enwiki "Dabuyid dynasty", "Farrukhan the Great", "Khurshid of Tabaristan"', '英文维基“达布亚王朝”、“法鲁汉大帝”、“塔巴里斯坦的霍尔希德”')
ID_ = 'title.ispahbadh'
if A8:
    DEL('R004901', 'known only from Ibn Isfandiyar; the Dabuyids start with Farrukhan, the first ruler attested by coins (S194 D8 a)')
    DEL('R004902', 'known only from Ibn Isfandiyar; the Dabuyids start with Farrukhan, the first ruler attested by coins (S194 D8 a)')
else:
    R(DAB, 'R004901', 'Gil Gavbara', '吉尔·加夫巴拉', 642, 660, ID_, cert='disputed', src=W, lst=LD, x_en='after Ibn Isfandiyar', x_zh='依伊本·伊斯凡迪亚尔')
    R(DAB, 'R004902', 'Dabuya', '达布亚', 660, 712, ID_, cert='disputed', src=W, lst=LD, x_en='after Ibn Isfandiyar; resided in Gilan', x_zh='依伊本·伊斯凡迪亚尔；居吉兰')
R(DAB, 'R004903', 'Farrukhan the Great', '法鲁汉大帝', 712, 728, ID_, cert='probable', src='enwiki;' + IRDB, lst=LD, x_en='coins to at least 728; modern scholars put his rise in the 670s', x_zh='钱币至少至728年；今人推其兴起于670年代')
R(DAB, 'R004904', 'Dadhburzmihr', '达德布尔兹米赫尔', 728, 741, ID_, cert='probable', src=W, lst=LD, alt_en='Dadmihr', alt_zh='达德米赫尔')
R(DAB, 'R004905', 'Farrukhan the Little', '小法鲁汉', 741, 748, ID_, role='regent', cert='probable', src=W, lst=LD, x_en='uncle and regent of Khurshid for seven years', x_zh='霍尔希德之叔，摄政七年')
R(DAB, 'R004906', 'Khurshid', '霍尔希德', 741, 760, ID_, ep='exact', cert='probable', src=W, lst=LD, x_en='fled to Daylam (760) and died there (761)', x_zh='逃往德莱木（760年），卒于彼（761年）')

# --- Ghassanids (enwiki "Ghassanids", "Al-Harith ibn Jabalah"; Britannica)
SG = 'enwiki;' + BRGH
LG = ('enwiki "Ghassanids", "Jabalah IV ibn al-Harith", "Al-Harith ibn Jabalah"', '英文维基“加萨尼王国”、“贾巴拉四世·本·哈里斯”、“哈里斯·本·贾巴拉”')
for rid, en, zh, s, e in [('R003337', 'Jafnah ibn Amr', '贾夫纳·本·阿姆尔', 220, 265), ('R003338', 'Amr ibn Jafnah', '阿姆尔·本·贾夫纳', 265, 270), ('R003339', 'Tha\'laba ibn Amr', '萨阿拉巴·本·阿姆尔', 270, 287)]:
    if A7:
        DEL(rid, 'a traditional king of the Arab genealogies with highly uncertain dates; the Ghassanids start with Jabala (S194 D7 a)')
    else:
        R(GHA, rid, en, zh, s, e, cert='disputed', src=W, lst=LG, x_en='traditional; actual dates highly uncertain', x_zh='传说；实际年代极不确定')
R(GHA, 'R003340', 'Jabala', '贾巴拉', 502, 528, ep='exact', cert='probable', src=SG, lst=LG, alt_en='Jabalah IV ibn al-Harith', alt_zh='贾巴拉四世·本·哈里斯', x_en='Byzantine phylarch from 502 (broke away c. 520–527); died at Thannuris', x_zh='502年起为拜占庭部落首领（约520—527年背离）；战殁于坦努里斯')
R(GHA, 'R003341', 'Al-Harith ibn Jabala', '哈里斯·本·贾巴拉', 528, 569, ep='exact', cert='probable', src=SG, lst=LG, alt_en='Flavius Arethas', alt_zh='弗拉维乌斯·阿雷塔斯', x_en='king and supreme phylarch from 529; his brother Abu Karib was phylarch of Palaestina III', x_zh='529年起为王及最高首领；其弟阿布·卡里布为第三巴勒斯坦之首领')
R(GHA, 'R003342', 'Al-Mundhir ibn al-Harith', '蒙齐尔·本·哈里斯', 569, 582, sp='exact', cert='probable', src=SG, lst=LG, x_en='arrested for treason (581/2) and exiled', x_zh='以叛国罪被捕（581/2年）并流放')
R(GHA, 'R003343', 'Al-Nu\'man ibn al-Mundhir', '努阿曼·本·蒙齐尔', 582, 584, ep='exact', cert='probable', src=SG, lst=LG, x_en='refused Maurice\'s terms; arrested', x_zh='拒莫里斯之条件；被捕')

# --- Lakhmids (enwiki "Lakhmid kingdom"; GEDSH)
SL = 'enwiki;' + GEDH
LL = ('enwiki "Lakhmid kingdom"', '英文维基“拉赫姆王国”')
R(LAK, 'R003441', 'Amr ibn Adi', '阿姆尔·本·阿迪', 293, 302, cert='disputed', src=SL, lst=LL, x_en='"Amr of the Lakhm" at Paikuli; traditionally c. 293–302 (the table: 268–295)', x_zh='派库利铭文之“拉赫姆之阿姆尔”；传统作约293—302年（王表：268—295年）')
R(LAK, 'R003442', 'Imru\' al-Qays I', '伊姆鲁·盖斯一世', 302, 328, ep='exact', cert='probable', src=SL, lst=LL, x_en='"king of all the Arabs" on his tomb at Namara', x_zh='纳马拉墓志称“全体阿拉伯人之王”')
R(LAK, 'R003443', 'Amr II', '阿姆尔二世', 328, 363, ep='exact', cert='disputed', src=SL, lst=LL, alt_en='Amr ibn Imru\' al-Qays', alt_zh='阿姆尔·本·伊姆鲁·盖斯')
DEL('R003444', 'Aws ibn Qallam, not of the house, set up by the Persians: a gap 363–368 (V1)')
R(LAK, 'R003445', 'Imru\' al-Qays II', '伊姆鲁·盖斯二世', 368, 390, sp='exact', cert='disputed', src=SL, lst=LL)
R(LAK, 'R003446', 'Al-Nu\'man I', '努阿曼一世', 390, 418, cert='disputed', src=SL, lst=LL, x_en='built Khawarnaq', x_zh='建哈瓦尔纳克宫')
R(LAK, 'R003447', 'Al-Mundhir I', '蒙齐尔一世', 418, 462, cert='probable', src=SL, lst=LL, x_en='put Bahram V on the throne (420)', x_zh='扶巴赫拉姆五世即位（420年）')
R(LAK, None, 'Al-Aswad ibn al-Mundhir', '阿斯瓦德·本·蒙齐尔', 462, 490, cert='disputed', src=SL, lst=LL)
R(LAK, None, 'Al-Mundhir II', '蒙齐尔二世', 490, 497, cert='disputed', src=SL, lst=LL)
R(LAK, 'R003448', 'Al-Nu\'man II', '努阿曼二世', 497, 503, cert='disputed', src=SL, lst=LL, x_en='killed fighting the Romans', x_zh='与罗马作战阵亡')
DEL('R003449', 'Abu Ya\'fur ibn Alqama, not of the house: a gap 503–505 (uncertain, V1)')
R(LAK, 'R003450', 'Al-Mundhir III', '蒙齐尔三世', 505, 554, ep='exact', cert='probable', src=SL, lst=LL, x_en='GEDSH 506–554; driven out for a time by al-Harith of Kinda; killed by the Ghassanids', x_zh='叙利亚遗产百科506—554年；一度为金达之哈里斯所逐；为加萨尼人所杀')
R(LAK, 'R003451', 'Amr III', '阿姆尔三世', 554, 569, sp='exact', cert='probable', src=SL, lst=LL, alt_en='Amr ibn Hind', alt_zh='阿姆尔·本·欣德', x_en='killed by the poet Amr ibn Kulthum', x_zh='为诗人阿姆尔·本·库勒苏姆所杀')
R(LAK, 'R003452', 'Qabus', '卡布斯', 569, 573, cert='probable', src=SL, lst=LL, x_en='then a Persian governor, Suhrab (573–574)', x_zh='其后波斯总督苏赫拉布（573—574年）')
R(LAK, 'R003453', 'Al-Mundhir IV', '蒙齐尔四世', 574, 580, cert='probable', src=SL, lst=LL)
R(LAK, 'R003454', 'Al-Nu\'man III', '努阿曼三世', 580, 602, ep='exact', cert='probable', src=SL + ';' + IRHI, lst=LL, x_en='the only Lakhmid king openly Christian; deposed and executed by Khosrow II', x_zh='唯一公开奉基督教之拉赫姆王；为霍斯劳二世所废杀')

# --- adds: Albania, Lazica, the Mihranids
LAl = ('enwiki "Arsacid dynasty of Caucasian Albania" (Gadjiev\'s reigns)', '英文维基“高加索阿尔巴尼亚阿尔沙克王朝”（加吉耶夫推定之在位年）')
if not A4:
    FL(ALB, 'Oroezes', '奥罗埃泽斯', -65, x_en='fought Pompey on the Alazan; his brother Cosis fell (Plutarch)', x_zh='于阿拉赞河与庞培交战；其弟科西斯阵亡（普鲁塔克）', lst=('enwiki "Caucasian Albania"', '英文维基“高加索阿尔巴尼亚”'))
    FL(ALB, 'Zober', '佐贝尔', -36, x_en='defeated by Canidius', x_zh='为卡尼迪乌斯所败', lst=('enwiki "Caucasian Albania"', '英文维基“高加索阿尔巴尼亚”'))
for en, zh, s, e, kw in [('Vachagan I', '瓦恰甘一世', 300, 336, dict(alt_en='Vachagan the Brave', alt_zh='勇者瓦恰甘')),
                         ('Vache I', '瓦切一世', 336, 350, dict(x_en='acknowledged Shapur II\'s suzerainty', x_zh='奉沙普尔二世为宗主')),
                         ('Urnayr', '乌尔奈尔', 350, 375, dict(x_en='baptised; fought at Bagavan (372)', x_zh='受洗；参与巴加万之战（372年）')),
                         ('Vachagan II', '瓦恰甘二世', 375, 385, {}), ('Merkhavan', '梅尔哈万', 385, 395, {}), ('Sato', '萨托', 395, 405, {}), ('Asay', '阿赛', 405, 415, {}),
                         ('Aswagen', '阿斯瓦根', 415, 440, {}), ('Vache II', '瓦切二世', 440, 462, dict(x_en='revolted against Peroz I; the kingship was abolished', x_zh='叛佩罗兹一世；王位被废')),
                         ('Vachagan III', '瓦恰甘三世', 485, 510, dict(alt_en='Vachagan the Pious', alt_zh='虔诚者瓦恰甘', x_en='installed by Balash; Hakobyan c. 485–523', x_zh='巴拉什所立；哈科比扬作约485—523年'))]:
    R(ALB, None, en, zh, s, e, cert='disputed', src='enwiki;' + HAKO if en == 'Vachagan III' else W, lst=LAl, **kw)
LLz = ('enwiki "Lazica" and the kings\' articles', '英文维基“拉齐卡”及诸王条目')
if A6:
    FL(LAZ, 'Malassas', '马拉萨斯', 131, x_en='king of the Lazi in Arrian\'s Periplus', x_zh='阿里安《黑海周航记》所载拉齐王', src='enwiki;' + HARL, lst=LLz, cert='probable')
    FL(LAZ, 'Pacorus', '帕科鲁斯', 140, x_en='contemporary of Antoninus Pius (Historia Augusta); year approximate', x_zh='与安东尼·庇护同时（《罗马君王传》）；年份约略', lst=LLz)
FL(LAZ, 'Gubazes I', '古巴泽斯一世', 456, y2=466, cert='probable', x_en='attested c. 456–466 (Priscus); abdicated for his son, then resumed', x_zh='约456—466年有载（普里斯库斯）；让位于其子后复位', lst=LLz)
R(LAZ, None, 'Damnazes', '达姆纳泽斯', '', 522, ep='exact', cert='probable', lst=LLz, x_en='Sasanian vassal; died 522', x_zh='萨珊附庸；卒于522年')
R(LAZ, None, 'Tzath I', '扎特一世', 522, 528, sp='exact', ep='floruit', cert='probable', lst=LLz, x_en='baptised and crowned by Justin I; last attested 527/528', x_zh='受查士丁一世洗礼与加冕；最后见于527/528年')
R(LAZ, None, 'Opsites', '奥普西特斯', '', 541, ep='circa', cert='disputed', lst=LLz, x_en='uncle of Gubazes II; reign undated, before 541; whether he was king is disputed', x_zh='古巴泽斯二世之叔；在位年不详，在541年以前；是否为王有争议')
R(LAZ, None, 'Gubazes II', '古巴泽斯二世', 541, 555, ep='exact', cert='probable', lst=LLz, x_en='murdered by Byzantine generals', x_zh='为拜占庭诸将所杀')
R(LAZ, None, 'Tzath II', '扎特二世', 556, 562, sp='exact', cert='disputed', lst=LLz, x_en='confirmed by Justinian; nothing further is known (the end is the peace of 562)', x_zh='查士丁尼确认；其后无闻（终年取562年和约）')
if MIH:
    LMi = ('enwiki "Mihranids", "Varaz Grigor", "Juansher"', '英文维基“米赫兰家”、“瓦拉兹·格里戈尔”、“贾万希尔”')
    R(MIH, None, 'Varaz Grigor', '瓦拉兹·格里戈尔', 628, 637, 'title.prince', sp='exact', cert='probable', lst=LMi, x_en='crowned in 628; deposed by Yazdegerd III (Toumanoff)', x_zh='628年加冕；为耶兹德加德三世所废（图马诺夫）')
    R(MIH, None, 'Javanshir', '贾万希尔', 637, 669, 'title.prince', ep='exact', cert='probable', lst=LMi, alt_en='Juansher', alt_zh='朱安舍尔', x_en='murdered 14 September 669', x_zh='669年9月14日遇刺')
    R(MIH, None, 'Varaz-Tiridates I', '瓦拉兹-梯里达底一世', 669, 705, 'title.prince', sp='exact', cert='probable', lst=LMi, x_en='nephew of Javanshir (the Mihranid list: 680–705)', x_zh='贾万希尔之侄（米赫兰家王表：680—705年）')

# every legacy ruler row of the batch is checked (or deleted)
assert LEG_RIDS <= USED | DROP, sorted(LEG_RIDS - USED - DROP)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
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
HK = ('Hereditary kingship', '世袭王权')
SVK = ('Hereditary kingship under Sasanian suzerainty', '萨珊宗主下之世袭王权')
BVK = ('Hereditary kingship under Roman and Byzantine suzerainty', '罗马与拜占庭宗主下之世袭王权')
def G_(pid, note, src=W):
    s, e = whole(pid); att_rng(pid, 'government_type', ABS, '', s, e, 'true', *note, src=src)
# Sasanians
s_, e_ = whole(SAS)
G_(SAS, ('King of kings ruling with the great houses, the provincial kings and the Zoroastrian priesthood', '万王之王与诸大家族、行省之王及祆教祭司共治'), src='enwiki;' + IRSD)
if A1:
    att(SAS, 'capital', 'place.istakhr', 'seat', 210, 226, 'true', 'Istakhr, the seat of the kings of Pars', '伊斯塔赫尔，帕尔斯诸王之驻地', src=W)
att(SAS, 'capital', 'place.ctesiphon', 'seat', 226, 637, 'false' if A1 else 'true', 'Ctesiphon, the capital from the 220s until the Arabs took it (637)', '泰西封，220年代起为都，至阿拉伯人攻取（637年）', src=W)
att_rng(SAS, 'religion', 'rel.zoroastrianism', 'official', s_, e_, 'true', 'Zoroastrianism, the state religion with a priestly hierarchy (Kartir)', '祆教，设祭司等级之国教（卡尔提尔）', src=W)
att_rng(SAS, 'religion', 'rel.nestorian_christianity', 'major', 410, e_, 'false', 'The Church of the East, recognised by Yazdegerd I at the synod of 410', '东方教会，410年宗教会议获耶兹德加德一世承认', cert='disputed', src=W)
att_rng(SAS, 'language', 'lang.middle_persian', 'official', s_, e_, 'true', 'Middle Persian, the language of the court, the coins and the inscriptions', '中古波斯语，宫廷、钱币与铭文之语言', src=W)
att_rng(SAS, 'language', 'lang.parthian', 'official', 224, 293, 'false', 'Parthian beside Middle Persian in the royal inscriptions to Narseh (Paikuli)', '至纳尔塞（派库利）之王室铭文与中古波斯语并用帕提亚语', src=W)
att_rng(SAS, 'ethnic_group', 'eth.persian', 'ruling', s_, e_, 'true', 'The Persian house of Sasan from Istakhr', '出自伊斯塔赫尔之萨珊家', src=W)
# Iberia
s_, e_ = whole(IB)
G_(IB, ('Hereditary kingship with the eristavis of the provinces; Roman and then Sasanian suzerainty', '世袭王权与诸省埃里斯塔维；先后奉罗马与萨珊为宗主'), src='enwiki;' + ANIB)
att(IB, 'capital', 'place.mtskheta', 'seat', s_, 500, 'true', 'Mtskheta with the citadel of Armazi', '姆茨赫塔与阿尔马兹城堡', src=W)
att(IB, 'capital', 'place.tbilisi', 'seat', 500, e_, 'false', 'Tbilisi, founded by Vakhtang I, the capital from Dachi (early 6th century)', '第比利斯，瓦赫坦格一世所建，达奇起为都（6世纪初）', cert='disputed', src=W)
att(IB, 'religion', 'rel.ancient_georgian_polytheism', 'official', s_, 326, 'true', 'The cult of Armazi and Iranian (Mithraic, Zoroastrian) cults', '阿尔马兹崇拜与伊朗（密特拉、祆教）崇拜', src=W)
att(IB, 'religion', 'rel.christianity', 'official', 326, e_, 'false', 'Christianity, the state religion under Mirian III (c. 319–326; the year is disputed)', '基督教，米里安三世时定为国教（约319—326年；年份有争议）', cert='disputed', src=W)
att(IB, 'language', 'lang.middle_aramaic', 'official', s_, 430, 'true', 'Armazic, an Aramaic script and language, in the royal inscriptions; Greek beside it', '王室铭文用阿尔马兹体阿拉姆语；兼用希腊语', cert='disputed', src=W)
att(IB, 'language', 'lang.old_georgian', 'official', 430, e_, 'false', 'Old Georgian, written from the 5th century (the Bir el Qutt and Bolnisi inscriptions)', '古格鲁吉亚语，5世纪起有文字（比尔古特与博尔尼西铭文）', src=W)
att_rng(IB, 'ethnic_group', 'eth.georgian', 'ruling', s_, e_, 'true', 'Iberian (Georgian) kings of the Pharnavazid, Arsacid and Chosroid houses', '法尔纳瓦兹、阿尔沙克与霍斯罗伊诸家之伊比利亚（格鲁吉亚）王', src=W)
# Armenia
for pid in (AR1, AR2):
    s_, e_ = whole(pid)
    G_(pid, ('Hereditary Arsacid kingship with the great nakharar houses', '阿尔沙克世袭王权与诸大纳哈拉尔家族'), src='enwiki;' + IRAR)
    att_rng(pid, 'language', 'lang.classical_armenian', 'official', s_, e_, 'true', 'Armenian, the spoken language; written in Mashtots\' alphabet from c. 405, before which Greek, Syriac and Parthian served in writing', '亚美尼亚语为口语；约405年起以马什托茨字母书写，此前书面用希腊、叙利亚与帕提亚语', cert='disputed', src=W)
    att_rng(pid, 'ethnic_group', 'eth.parthian', 'ruling', s_, e_, 'true', 'The Armenian branch of the Arsacid house', '阿尔沙克家亚美尼亚支', src=W)
att(AR1, 'capital', 'place.vagharshapat', 'seat', 186, 252, 'true', 'Vagharshapat, founded by Vologases II; Artaxata remained a royal city', '瓦加尔沙帕特，瓦加尔什二世所建；阿尔塔沙特仍为王城', src=W)
att(AR1, 'religion', 'rel.ancient_iranian_polytheism', 'official', 186, 252, 'true', 'The Armenian gods of the Iranian pantheon (Aramazd, Anahit, Mihr)', '伊朗神系之亚美尼亚诸神（阿拉马兹德、阿娜希特、米赫尔）', src=W)
s_, e_ = whole(AR2)
att(AR2, 'capital', 'place.vagharshapat', 'seat', 287, 335, 'true', 'Vagharshapat', '瓦加尔沙帕特', src=W)
att_rng(AR2, 'capital', 'place.dvin', 'seat', 335, e_, 'false', 'Dvin, the royal seat from Khosrov III (c. 335)', '德温，霍斯罗夫三世（约335年）以来之王都', src=W)
att(AR2, 'religion', 'rel.ancient_iranian_polytheism', 'official', 287, 301, 'true', 'The Armenian gods before the conversion', '改宗前之亚美尼亚诸神', src=W)
att_rng(AR2, 'religion', 'rel.christianity', 'official', 301, e_, 'false', 'Christianity, the state religion from c. 301 (Gregory the Illuminator)', '基督教，约301年起为国教（启蒙者格里高利）', src=W)
# Qarinvands
s_, e_ = whole(QAR)
G_(QAR, ('Hereditary ispahbadhs of the Tabaristan highlands' + (', tributaries of the caliphs' if A9 else ''), '塔巴里斯坦山区之世袭伊斯帕赫巴德' + ('，向哈里发纳贡' if A9 else '')), src='enwiki;' + IRKA)
att_rng(QAR, 'capital', 'place.lafur', 'seat', s_, e_, 'true', 'Lafur in the Qarinvand mountains (the Kuh-i Qarin)', '卡伦山区之拉富尔', cert='disputed', src=W)
att_rng(QAR, 'religion', 'rel.zoroastrianism', 'official', s_, e_, 'true', 'Zoroastrianism; Mazyar became a Muslim at al-Ma\'mun\'s court', '祆教；马兹亚尔于马蒙宫廷改奉伊斯兰教', src=W)
att_rng(QAR, 'language', 'lang.middle_persian', 'official', s_, e_, 'true', 'Middle Persian beside the Caspian (Tabari) speech', '中古波斯语与里海（塔巴里）方言', cert='disputed', src=W)
att_rng(QAR, 'ethnic_group', 'eth.parthian', 'ruling', s_, e_, 'true', 'A branch of the Parthian House of Karen, descended from Sukhra', '帕提亚卡伦家之支，苏赫拉之后', src=W)
# Dabuyids
s_, e_ = whole(DAB)
G_(DAB, ('Hereditary ispahbadhs of Tabaristan', '塔巴里斯坦之世袭伊斯帕赫巴德'), src='enwiki;' + IRDB)
if not A8:
    att(DAB, 'capital', 'place.fuman', 'seat', 642, 712, 'true', 'Fuman in Gilan, the seat of Gil Gavbara and Dabuya', '吉兰之福曼，吉尔·加夫巴拉与达布亚之驻地', cert='disputed', src=W)
att(DAB, 'capital', 'place.sari', 'seat', 712, 760, 'true' if A8 else 'false', 'Sari in Tabaristan, after Farrukhan moved there from Gilan', '法鲁汉自吉兰迁塔巴里斯坦后之萨里', cert='disputed', src='enwiki;' + IRDB)
att_rng(DAB, 'religion', 'rel.zoroastrianism', 'official', s_, e_, 'true', 'Zoroastrianism', '祆教', src=W)
att_rng(DAB, 'language', 'lang.middle_persian', 'official', s_, e_, 'true', 'Middle Persian (Pahlavi) on the coins', '钱币用中古波斯语（巴列维文）', src=W)
att_rng(DAB, 'ethnic_group', 'eth.persian', 'ruling', s_, e_, 'true', 'A house claiming descent from the Sasanian Jamasp', '自称萨珊贾马斯普之后之家族', cert='disputed', src=W)
# Ghassanids
s_, e_ = whole(GHA)
G_(GHA, ('Hereditary kings and phylarchs of the Arab allies under Byzantine suzerainty', '拜占庭宗主下阿拉伯同盟者之世袭王与部落首领'), src='enwiki;' + BRGH)
att_rng(GHA, 'capital', 'place.jabiyah', 'seat', s_, e_, 'true', 'Jabiyah in the Golan, the camp and court of the Jafnids', '戈兰之贾比耶，贾夫纳家之营地与宫廷', cert='disputed', src=W)
att_rng(GHA, 'religion', 'rel.oriental_orthodoxy', 'official', max(s_, 502), e_, 'true', 'Miaphysite Christianity; al-Harith revived the Syrian Miaphysite church', '一性论基督教；哈里斯复兴叙利亚一性论教会', src=W)
if not A7:
    att(GHA, 'religion', 'rel.north_arabian_polytheism', 'official', 220, 502, 'false', 'The tribes\' earlier cults (traditional period)', '诸部早期之崇拜（传说时期）', cert='disputed', src=W)
att_rng(GHA, 'language', 'lang.arabic', 'official', s_, e_, 'true', 'Arabic; Greek and Syriac in the church and the Byzantine dealings', '阿拉伯语；教会与对拜占庭事务用希腊语与叙利亚语', src=W)
att_rng(GHA, 'ethnic_group', 'eth.arab', 'ruling', s_, e_, 'true', 'The Jafnid house of Ghassan', '加萨尼之贾夫纳家', src=W)
# Lakhmids
s_, e_ = whole(LAK)
G_(LAK, SVK, src='enwiki;' + GEDH)
att_rng(LAK, 'capital', 'place.al_hira', 'seat', s_, e_, 'true', 'Al-Hira on the Euphrates', '幼发拉底河畔之希拉', src=W)
att_rng(LAK, 'religion', 'rel.north_arabian_polytheism', 'official', s_, 590, 'true', 'The kings\' Arab cults (al-Uzza) until al-Nu\'man III\'s conversion', '诸王之阿拉伯崇拜（乌扎）至努阿曼三世改宗', src=W)
att_rng(LAK, 'religion', 'rel.nestorian_christianity', 'official', 590, e_, 'false', 'The Church of the East, adopted by al-Nu\'man III (GEDSH)', '东方教会，努阿曼三世所奉（叙利亚遗产百科）', cert='disputed', src='enwiki;' + GEDH)
att_rng(LAK, 'language', 'lang.arabic', 'official', s_, e_, 'true', 'Arabic, the language of the court and its poets; Syriac in the churches of Hira', '阿拉伯语，宫廷与诗人之语言；希拉教会用叙利亚语', src=W)
att_rng(LAK, 'ethnic_group', 'eth.arab', 'ruling', s_, e_, 'true', 'The Nasrid house of Lakhm', '拉赫姆之纳斯尔家', src=W)
# Albania
s_, e_ = whole(ALB)
G_(ALB, SVK, src='enwiki;' + HAKO)
att_rng(ALB, 'capital', 'place.qabala_ancient', 'seat', s_, 462, 'true', 'Kabalaka (Gabala), the old royal city', '卡巴拉卡（加巴拉），旧王城', cert='disputed', src=W)
att_rng(ALB, 'capital', 'place.partaw', 'seat', 485, 510, 'false', 'Partaw (Perozapat), founded by Peroz as the seat of the marzbans', '帕尔塔瓦（佩罗扎帕特），佩罗兹所建之总督驻地', cert='disputed', src=W)
att_rng(ALB, 'religion', 'rel.zoroastrianism' if A4 else 'rel.ancient_iranian_polytheism', 'official', s_, 350, 'true', 'Pre-Christian cults with Zoroastrian influence', '受祆教影响之前基督教崇拜', cert='disputed', src=W)
att_rng(ALB, 'religion', 'rel.christianity', 'official', 350, e_, 'false', 'Christianity from Urnayr\'s baptism (mid-4th century); the Albanian church', '乌尔奈尔受洗（4世纪中叶）以来之基督教；阿尔巴尼亚教会', cert='disputed', src=W)
att_rng(ALB, 'language', 'lang.caucasian_albanian', 'official', s_, e_, 'true', 'Caucasian Albanian, written in its own alphabet from the 5th century; Parthian and Middle Persian at court', '高加索阿尔巴尼亚语，5世纪起有本族字母；宫廷用帕提亚与中古波斯语', cert='disputed', src=W)
if not A4:
    att(ALB, 'ethnic_group', 'eth.caucasian_albanian', 'ruling', -66, 300, 'true', 'Kings of the Albanian tribes with local names (Oroezes, Cosis, Zober)', '取本地名之阿尔巴尼亚诸部之王（奥罗埃泽斯、科西斯、佐贝尔）', src=W)
att_rng(ALB, 'ethnic_group', 'eth.parthian', 'ruling', 300, e_, 'true' if A4 else 'false', 'The Arsacid house of Albania, a cadet branch of the Parthian Arsacids', '阿尔巴尼亚阿尔沙克家，帕提亚阿尔沙克家旁支', src=W)
# Lazica
s_, e_ = whole(LAZ)
G_(LAZ, ('Hereditary kingship; the Lazi chose their king and the emperor sent the regalia (Procopius)', '世袭王权；拉齐人自择其王，皇帝授王徽（普罗科匹厄斯）'), src='enwiki;' + HARL)
att(LAZ, 'capital', 'place.archaeopolis', 'seat', max(s_, 300), e_, 'true', 'Archaeopolis (Nokalakevi), the royal fortress-city', '阿尔凯奥波利斯（诺卡拉凯维），王城要塞', cert='disputed', src=W)
if A6:
    att(LAZ, 'religion', 'rel.ancient_georgian_polytheism', 'official', 131, 456, 'true', 'Local Kartvelian cults; a bishopric at Pityus from the early 4th century', '本地南高加索崇拜；4世纪初皮提乌斯已设主教区', cert='disputed', src=W)
att(LAZ, 'religion', 'rel.christianity', 'official', 456, e_, 'false' if A6 else 'true', 'Christianity; Gubazes I was a Christian, Tzath I was baptised in Constantinople (522)', '基督教；古巴泽斯一世奉基督教，扎特一世于君士坦丁堡受洗（522年）', src=W)
att_rng(LAZ, 'language', 'lang.ancient_greek', 'official', s_, e_, 'true', 'Greek in writing and in the church; the Laz spoke Zan', '书面与教会用希腊语；拉齐人操赞语', src=W)
att_rng(LAZ, 'ethnic_group', 'eth.laz', 'ruling', s_, e_, 'true', 'The royal house of the Lazi', '拉齐王室', src=W)
if MIH:
    G_(MIH, ('Hereditary princes (Arranshah) under Sasanian, Byzantine and caliphal suzerainty', '奉萨珊、拜占庭与哈里发为宗主之世袭亲王（阿兰沙）'))
    att(MIH, 'capital', 'place.partaw', 'seat', 628, 705, 'true', 'Partaw', '帕尔塔瓦', cert='disputed', src=W)
    att(MIH, 'religion', 'rel.christianity', 'official', 628, 705, 'true', 'Christianity (the Albanian church)', '基督教（阿尔巴尼亚教会）', src=W)
    att(MIH, 'language', 'lang.classical_armenian', 'official', 628, 705, 'true', 'Armenian, the written language of the court (Movses Kaghankatvatsi)', '亚美尼亚语，宫廷书面语（莫夫谢斯·卡甘卡特瓦茨）', src=W)
    att(MIH, 'ethnic_group', 'eth.parthian', 'ruling', 628, 705, 'true', 'The Mihranid house of Gardman, of Parthian origin', '帕提亚出身之加尔德曼米赫兰家', src=W)

if A8:
    d.delete_term('places', 'place.fuman', reason='left unused: the Dabuyids now start with Farrukhan in Tabaristan (S194 D8 a; V12)', source=W)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'])))]
EPOP = ('Population: estimate (order of magnitude; no census survives).', '人口：估计（数量级；无户口存世）。')
def M(a, ay, am, asrc, ac, p, py, aen, azh):
    return (a, ay, am, asrc, ac, p, py, 'estimate', W, 'disputed', aen + ' ' + EPOP[0], azh + EPOP[1])
def E(a, ay, p, aen, azh):
    return M(a, ay, 'estimate', W, 'disputed', p, ay, 'Area: estimate (order of magnitude): ' + aen, '面积：估计（数量级）：' + azh)
def G(a, ay, p, name, yrs, aen='', azh='', cert='probable', era='CE'):
    if era == '':
        b, c = [x.strip() for x in yrs.split('–')]
        en_y, zh_y = yrs, '前' + b.replace(' BCE', '') + '—' + c.replace(' CE', '')
    else:
        en_y = f'{yrs} {era}'
        zh_y = ('前' + yrs.replace('–', '—前')) if era == 'BCE' else yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, cert, p, ay, f'Area: Cliopatria polygon "{name}" {en_y}, {a:g} thousand km².' + (' ' + aen if aen else ''),
             f'面积：Cliopatria“{name}”{zh_y}年多边形，{a:g}千平方公里。' + azh)
SE, CI, CA, LZ, LKn, GHn, DBn, KA = 'Sasanian Empire', 'Caucasian Iberia', 'Caucasian Albania', 'Lazica', 'Lakhmid Kingdom', 'Ghassanids', 'Dabuyid Dynasty', 'Kingdom of Armenia'
MEAS = {
    SAS: ([G(52.2, 215, 0.8, SE, '215–223', 'Pars before Hormozgan.', '霍尔木兹甘之战以前之帕尔斯。')] if A1 else [])
         + [G(3148.6, 261, 18.0, SE, '261–262'), G(3252.7, 284, 18.4, SE, '283–286'), G(3399.2, 375, 19.2, SE, '371–386', 'After the recovery of Nisibis and Armenia.', '收复尼西比斯与亚美尼亚之后。'),
            G(3129.3, 445, 19.6, SE, '439–450'), G(3127.5, 525, 18.2, SE, '523–533'), G(3279.2, 542, 20.0, SE, '540–545'),
            G(3047.5, 595, 21.0, SE, '592–601', 'Before the occupation of the Roman provinces (4,998 thousand km² in 623–625, occupied lands not counted, §7b).', '占领罗马行省以前（623—625年为499.8万平方公里，占领地不计，§7b）。'),
            G(3346.6, 631, 16.5, SE, '630–632', 'Before the Arab conquest of Iraq.', '阿拉伯征服伊拉克以前。')],
    IB: ([E(30, -200, 0.25, 'Kartli round Mtskheta (no Cliopatria polygon before 63 BCE).', '姆茨赫塔周围之卡特利（前63年以前无Cliopatria多边形）。')] if not A2 else [])
        + [G(35.9, -40, 0.3, CI, '63 BCE – 67 CE', era=''), G(35.9, 60, 0.33, CI, '63 BCE – 67 CE', era=''), G(35.8, 150, 0.36, CI, '68–259'),
           G(35.8, 230, 0.38, CI, '68–259'), G(35.8, 320, 0.4, CI, '287–396'), G(35.8, 420, 0.42, CI, '402–509'), G(35.8, 515, 0.45, CI, '510–522')],
    AR1: [G(218.4, 200, 2.0, KA, '165–259', 'The Arsacid part of Cliopatria\'s composite.', 'Cliopatria合成条目之阿尔沙克部分。'), G(218.4, 240, 2.1, KA, '165–259')],
    AR2: [G(218.6, 290, 2.2, KA, '287–305'), G(218.4, 340, 2.3, KA, '337–357'), G(218.3, 370, 2.15, KA, '367–370')]
         + ([G(143.6, 400, 1.6, KA, '387–395', 'The Persian part after the partition.', '瓜分后之波斯部分。'), G(143.6, 425, 1.55, KA, '402–438')] if A3 else []),
    QAR: ([E(6, 600, 0.08, 'the Qarinvand mountains south of Amol.', '阿莫勒以南之卡伦山区。'), E(7, 700, 0.09, 'as before.', '同前。')] if not A9 else [])
         + [E(8, 790, 0.12, 'the highlands of Tabaristan.', '塔巴里斯坦山区。'), E(25, 830, 0.34, 'Tabaristan united under Mazyar.', '马兹亚尔统一之塔巴里斯坦。')],
    DAB: ([G(64.8, 680, 0.45, DBn, '647–717')] if not A8 else []) + [G(64.4, 725, 0.5, DBn, '718–749'), G(64.4, 752, 0.55, DBn, '751–754')],
    GHA: ([E(100, 400, 0.2, 'tribal lands of southern Syria (traditional period).', '叙利亚南部之部落地（传说时期）。')] if not A7 else [])
         + [G(265.0, 515, 0.3, GHn, '510–539', 'The steppe ranged over by the Ghassanid tribes.', '加萨尼诸部游牧之草原。'), G(264.5, 542, 0.4, GHn, '540–545'), G(265.0, 575, 0.36, GHn, '546–601')],
    LAK: [G(258.8, 300, 0.4, LKn, '270–401'), G(258.8, 400, 0.45, LKn, '270–401'), G(259.1, 445, 0.5, LKn, '439–450'), G(258.7, 530, 0.6, LKn, '510–601'), G(258.7, 580, 0.55, LKn, '510–601')],
    ALB: ([G(50.1, 1, 0.3, CA, '63 BCE – 59 CE', era='')] if not A4 else [])
         + [G(50.1, 340, 0.35, CA, '287–386'), G(74.8, 420, 0.5, CA, '387–438', 'With Artsakh and Utik.', '兼有阿尔查赫与乌提克。'), G(75.0, 500, 0.52, CA, '500–509')],
    LAZ: ([G(24.5, 350, 0.2, LZ, '306–395')] if A6 else []) + [G(24.5, 480, 0.25, LZ, '402–533'), G(24.7, 540, 0.27, LZ, '540–545')]}
if MIH:
    MEAS[MIH] = [E(40, 650, 0.3, 'Albania between the Kura and the Caucasus with Gardman.', '库拉河与高加索山之间之阿尔巴尼亚及加尔德曼。'), E(35, 690, 0.28, 'as before.', '同前。')]
NEW = [x for x in (ALB, LAZ, MIH) if x]
GRADED = LEG + NEW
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
C = dict(start_precision='circa', end_precision='circa')
if A1:
    d.unlink_event('E02943', SAS, reason='the Sasanian polity starts c. 210 (S194 D1 a); Hormozgan opens the king-of-kings phase', source=W)
    d.link_event('E02943', SAS, 'party', 'phase', note_en='Ardashir took the title king of kings', note_zh='阿尔达希尔称万王之王', source=W)
ev('Pompey\'s Iberian campaign', '庞培之伊比利亚之役', 'evt.invasion', -65, -65, [(IB, 'affected', '')],
   'Pompey crossed the Kura, defeated Artoces and took his sons as hostages.', '庞培渡库拉河，败阿尔托凯斯，以其子为质。', src='enwiki;' + ANIB)
ev('Battle of Misiche', '米西切之战', 'evt.battle', 244, 244, [(SAS, 'party', ''), (ROME, 'party', '')],
   'Shapur I defeated Gordian III, who died, and made Philip the Arab pay for peace.', '沙普尔一世败戈尔迪安三世，后者身死，阿拉伯人菲利普纳款求和。')
ev('Shapur I\'s conquest of Armenia', '沙普尔一世征服亚美尼亚', 'evt.invasion', 252, 252, [(SAS, 'party', ''), (AR1, 'affected', 'end')],
   'Shapur I took Armenia and made his son Hormizd king; the Arsacid Tiridates II fled.', '沙普尔一世取亚美尼亚，立其子霍尔米兹德为王；阿尔沙克家梯里达底二世出亡。', src='enwiki;' + IRAR)
ev('Battle of Edessa (260)', '埃德萨之战（260年）', 'evt.battle', 260, 260, [(SAS, 'party', ''), (ROME, 'party', '')],
   'Shapur I defeated and captured the emperor Valerian.', '沙普尔一世败俘皇帝瓦勒良。')
ev('Peace of Nisibis (299)', '尼西比斯和约（299年）', 'evt.treaty', 299, 299, [(SAS, 'party', ''), (ROME, 'party', ''), (AR2, 'affected', ''), (IB, 'affected', '')],
   'After Galerius\' victory Narseh ceded the lands beyond the Tigris and recognised Roman suzerainty over Armenia and Iberia.', '伽列里乌斯获胜后，纳尔塞割让底格里斯河以东诸地，承认罗马对亚美尼亚与伊比利亚之宗主权。')
ev('Conversion of Armenia', '亚美尼亚改宗', 'evt.conversion', 301, 301, [(AR2, 'party', '')],
   'Tiridates III made Christianity the state religion with Gregory the Illuminator (c. 301; some date it to 314).', '梯里达底三世与启蒙者格里高利定基督教为国教（约301年；或作314年）。', **C)
ev('Conversion of Iberia', '伊比利亚改宗', 'evt.conversion', 326, 326, [(IB, 'party', '')],
   'Mirian III and his nobles adopted Christianity through Saint Nino (c. 319–337; the year is disputed).', '米里安三世与贵族因圣尼诺而改奉基督教（约319—337年；年份有争议）。', certainty='disputed', **C)
ev('Julian\'s Persian campaign', '朱利安之波斯之役', 'evt.war', 363, 363, [(SAS, 'party', ''), (ROME, 'party', ''), (IB, 'affected', 'phase')],
   'Julian reached Ctesiphon but fell in the retreat; Jovian gave up Nisibis and Rome\'s claims to Armenia and Iberia.', '朱利安兵临泰西封，退兵时阵亡；约维安弃尼西比斯及罗马对亚美尼亚与伊比利亚之权利。')
ev('Partition of Armenia (387)', '亚美尼亚之瓜分（387年）', 'evt.partition', 387, 387, [(SAS, 'party', ''), (ROME, 'party', ''), (AR2, 'affected', 'phase' if A3 else 'end'), (ALB, 'affected', 'phase')],
   'Theodosius I and Shapur III divided Armenia: the larger, eastern part went to Persia.', '狄奥多西一世与沙普尔三世瓜分亚美尼亚：较大之东部归波斯。', src='enwiki;' + IRAR)
if A3:
    ev('Deposition of Artaxias IV', '阿尔塔克西亚斯四世被废', 'evt.coup', 428, 428, [(AR2, 'affected', 'end'), (SAS, 'party', '')],
       'The Armenian princes asked Bahram V to depose Artaxias IV; the monarchy was abolished and a marzban appointed.', '亚美尼亚诸侯请巴赫拉姆五世废阿尔塔克西亚斯四世；王政废止，设总督。', src='enwiki;' + IRAR)
ev('Battle of Avarayr', '阿瓦雷尔之战', 'evt.battle', 451, 451, [(SAS, 'party', ''), (ALB, 'party', ''), (IB, 'party', '')],
   'The Persian army defeated the Armenian rebels under Vardan Mamikonian, with Albanian and Iberian support, after Yazdegerd II\'s edict.', '耶兹德加德二世颁令后，波斯军于此败瓦尔丹·马米科尼扬所率亚美尼亚起事者，阿尔巴尼亚与伊比利亚助之。')
ev('Vache II\'s revolt', '瓦切二世之乱', 'evt.revolt', 459, 462, [(ALB, 'party', 'end'), (SAS, 'party', '')],
   'Vache II of Albania rose against Peroz I; Peroz opened the Caucasus passes to the Huns, crushed the revolt and abolished the kingship.', '阿尔巴尼亚之瓦切二世叛佩罗兹一世；佩罗兹开高加索山口纵匈人入境，平乱并废王位。', **C)
ev('Vakhtang I\'s revolt', '瓦赫坦格一世之叛', 'evt.revolt', 482, 502, [(IB, 'party', ''), (SAS, 'party', '')],
   'Vakhtang I Gorgasali led a rising against Persia that lasted about twenty years.', '瓦赫坦格一世“戈尔加萨利”领导反波斯之起事，历时约二十年。', certainty='disputed')
ev('Tzath I\'s baptism and investiture', '扎特一世之受洗与加冕', 'evt.conversion', 522, 522, [(LAZ, 'party', 'phase')],
   'Tzath I rejected Persian suzerainty, was baptised in Constantinople and received the regalia from Justin I.', '扎特一世拒奉波斯，于君士坦丁堡受洗并获查士丁一世授王徽。')
ev('Battle of Callinicum', '卡利尼库姆之战', 'evt.battle', 531, 531, [(SAS, 'party', ''), (LAK, 'party', ''), (GHA, 'party', ''), (BYZ, 'party', '')],
   'A Persian army with al-Mundhir III\'s Arabs defeated Belisarius and al-Harith\'s Ghassanids.', '波斯军与蒙齐尔三世之阿拉伯人败贝利萨留与哈里斯之加萨尼人。')
ev('Sack of Antioch (540)', '劫掠安条克（540年）', 'evt.siege', 540, 540, [(SAS, 'party', ''), (BYZ, 'party', '')],
   'Khosrow I took and sacked Antioch and settled its people in a new city near Ctesiphon.', '霍斯劳一世攻陷并劫掠安条克，徙其民于泰西封附近之新城。')
ev('Lazic War', '拉齐卡战争', 'evt.war', 541, 562, [(LAZ, 'affected', 'end'), (SAS, 'party', ''), (BYZ, 'party', '')],
   'Persia and Byzantium fought over Lazica from Gubazes II\'s call to Khosrow I (541) to the Fifty-Year Peace (562), which left Lazica to Byzantium.', '自古巴泽斯二世引霍斯劳一世入境（541年）至五十年和约（562年），波斯与拜占庭争夺拉齐卡；和约以拉齐卡归拜占庭。')
ev('Battle of Halimah', '哈利马之战', 'evt.battle', 554, 554, [(GHA, 'party', ''), (LAK, 'party', 'phase')],
   'Al-Harith son of Jabala defeated and killed al-Mundhir III of Hira near Chalcis.', '贾巴拉之子哈里斯于哈尔基斯附近败杀希拉之蒙齐尔三世。')
ev('Abolition of the Iberian kingship', '伊比利亚王位之废除', 'evt.annexation', 580, 580, [(IB, 'affected', 'end'), (SAS, 'party', '')],
   'After Bakur III\'s death Hormizd IV abolished the kingship and Iberia was ruled by a marzban.', '巴库尔三世卒后霍尔米兹德四世废王位，伊比利亚由总督治理。')
ev('Arrest of al-Nu\'man the Ghassanid', '加萨尼人努阿曼被捕', 'evt.coup', 584, 584, [(GHA, 'affected', 'end'), (BYZ, 'party', '')],
   'Maurice had al-Nu\'man arrested for refusing his terms; the Ghassanid confederation broke into its tribes.', '莫里斯因努阿曼拒其条件而逮捕之；加萨尼联盟分裂为诸部。', certainty='disputed')
ev('Execution of al-Nu\'man III', '努阿曼三世被处死', 'evt.assassination', 602, 602, [(LAK, 'affected', 'end'), (SAS, 'party', '')],
   'Khosrow II deposed and put to death al-Nu\'man III and made Hira a province under Iyas ibn Qabisa.', '霍斯劳二世废杀努阿曼三世，以希拉为行省由伊亚斯·本·盖比萨治理。', src='enwiki;' + IRHI, **C)
ev('Byzantine–Sasanian War of 602–628', '602—628年拜占庭—萨珊战争', 'evt.war', 602, 628, [(SAS, 'party', ''), (BYZ, 'party', '')],
   'Khosrow II took Mesopotamia, Syria, Palestine and Egypt; Heraclius\' counter-attack from 622 forced a return to the old frontier.', '霍斯劳二世取美索不达米亚、叙利亚、巴勒斯坦与埃及；希拉克略自622年反攻，迫使恢复旧界。')
ev('Battle of al-Qadisiyya', '卡迪西亚之战', 'evt.battle', 636, 636, [(SAS, 'party', ''), (RASH, 'party', '')],
   'The Rashidun army defeated Rostam Farrokhzad; the Arabs took Ctesiphon the next year.', '正统哈里发军败鲁斯塔姆·法罗赫扎德；翌年阿拉伯人取泰西封。', certainty='probable')
ev('Battle of Nahavand', '纳哈万德之战', 'evt.battle', 642, 642, [(SAS, 'party', ''), (RASH, 'party', '')],
   'The Arabs defeated the last great Sasanian army.', '阿拉伯人败萨珊最后一支大军。')
ev('Death of Yazdegerd III', '耶兹德加德三世之死', 'evt.assassination', 651, 651, [(SAS, 'affected', 'end')],
   'Yazdegerd III, fleeing the Arabs, was killed near Merv.', '耶兹德加德三世逃避阿拉伯人，于梅尔夫附近被杀。')
ev('Yazid ibn al-Muhallab\'s invasion of Tabaristan', '亚齐德·本·穆哈拉布入侵塔巴里斯坦', 'evt.invasion', 716, 717, [(DAB, 'party', ''), (UMAY, 'party', '')],
   'Farrukhan the Great defeated the Umayyad army of Yazid ibn al-Muhallab and agreed to pay tribute.', '法鲁汉大帝败倭马亚之亚齐德·本·穆哈拉布之军，并允纳贡。', src='enwiki;' + IRDB)
ev('Abbasid conquest of Tabaristan', '阿拔斯征服塔巴里斯坦', 'evt.invasion', 759, 760, [(DAB, 'affected', 'end'), (ABB, 'party', '')],
   'Al-Mansur\'s armies surprised Khurshid and took Tabaristan; Khurshid fled to Daylam.', '曼苏尔之军突袭霍尔希德、取塔巴里斯坦；霍尔希德逃往德莱木。')
ev('Revolt of Vandad Hormozd and Sharwin', '温达德·霍尔木兹德与沙尔温之起事', 'evt.revolt', 782, 785, [(QAR, 'party', ''), (BAV, 'party', ''), (ABB, 'party', '')],
   'The Qarinvand and Bavandid princes killed the Muslims in Tabaristan until Sa\'id al-Harashi\'s army subdued them.', '卡伦家与巴文德家诸王杀塔巴里斯坦之穆斯林，至赛义德·哈拉希之军平之。')
ev('Mazyar\'s revolt', '马兹亚尔之乱', 'evt.revolt', 839, 839, [(QAR, 'party', 'end'), (ABB, 'party', ''), (TAH, 'party', '')],
   'Mazyar broke with Abdallah ibn Tahir; the caliph\'s armies took Tabaristan and Mazyar was captured and died at Samarra.', '马兹亚尔与阿卜杜拉·本·塔希尔决裂；哈里发之军取塔巴里斯坦，马兹亚尔被擒，死于萨马拉。')

# ------------------------------------------------------------------ 7. records (exclusions.csv)
REC = [dict(name_en='Principality of Iberia (the presiding princes)', name_zh='伊比利亚公国（首席亲王）', start=588, end=786, outcome='i5_v1', related_polity_id=IB, source=W,
            reason_en='Tested (S184 C120): the presiding princes were sent or confirmed by Constantinople (Maurice sent Guaram I, Heraclius replaced Stephen I\'s line with the Chosroid Adarnase I), Tbilisi stayed Persian and then Arab, and the princes could not remove the dukes; the overlords chose between houses (V1) (S194)',
            reason_zh='经检验（S184 C120）：首席亲王由君士坦丁堡派遣或确认（莫里斯遣瓜拉姆一世，希拉克略以霍斯罗伊家阿达尔纳塞一世代斯特凡一世一系），第比利斯先属波斯后属阿拉伯，亲王不能罢免诸公；宗主于诸家之间择立（V1）（S194）'),
       dict(name_en='Patricians of Lazica', name_zh='拉齐卡之显贵', start=562, end=697, outcome='i5_v1', related_polity_id=LAZ, source=W,
            reason_en='After the peace of 562 no king of Lazica is named; the patricians (Grigor c. 670, Sergius 696/7, who went over to the Arabs) held Byzantine dignities as governors (S194)',
            reason_zh='562年和约后不再见拉齐卡王名；显贵（约670年之格里戈尔，696/7年投阿拉伯之塞尔吉乌斯）以拜占庭爵位为总督（S194）'),
       dict(name_en='Lakhmid kings from outside the house (Aws ibn Qallam, Abu Ya\'fur)', name_zh='拉赫姆王室外诸王（奥斯·本·卡拉姆、阿布·亚富尔）', start=363, end=505, outcome='i5_v1', related_polity_id=LAK, source=W,
            reason_en='Aws ibn Qallam (363–368) and Abu Ya\'fur ibn Alqama (503–505, uncertain) held Hira by Persian appointment from outside the Nasrid house: gaps in the Lakhmid spans (V1) (S194)',
            reason_zh='奥斯·本·卡拉姆（363—368年）与阿布·亚富尔·本·阿勒卡迈（503—505年，不确）以波斯之任命自纳斯尔家外据希拉：拉赫姆存续区间之中断（V1）（S194）'),
       dict(name_en='Ghassanid phylarchs after 584 (Jafna, Jabala ibn al-Ayham)', name_zh='584年后之加萨尼部落首领（贾夫纳、贾巴拉·本·艾亚姆）', start=587, end=638, outcome='i5_v1', related_polity_id=GHA, source='enwiki;' + BRGH,
            reason_en='After the confederation was broken up the Byzantines restored phylarchs of their choosing over some of the tribes (Jafna 587–591; Jabala ibn al-Ayham at the Yarmuk, 636): no continuous kingship of the house (S194)',
            reason_zh='联盟拆散后拜占庭于部分部落复立其所择之首领（587—591年之贾夫纳；636年雅尔穆克之贾巴拉·本·艾亚姆）：本家王权不连续（S194）'),
       dict(name_en='Armenia under the Sasanian prince-kings', name_zh='萨珊亲王为王之亚美尼亚', start=252, end=287, outcome='i5_v1', related_polity_id=SAS, source='enwiki;' + IRAR,
            reason_en='After Shapur I\'s conquest the kings of Armenia were Sasanian princes (Hormizd, later Hormizd I; Narseh), appointed by the king of kings from outside the Arsacid house (V1) (S194)',
            reason_zh='沙普尔一世征服后亚美尼亚王为萨珊亲王（霍尔米兹德，即后之霍尔米兹德一世；纳尔塞），由万王之王自阿尔沙克家外任命（V1）（S194）')]
if A2:
    REC.append(dict(name_en='Pharnavazid kingdom of Iberia in the Georgian chronicles', name_zh='格鲁吉亚编年史中之法尔纳瓦兹家伊比利亚王国', start=-302, end=-78, outcome='i4', related_polity_id=IB, source='enwiki;' + ANIB,
                    reason_en='The five kings from Pharnavaz I to Artaxias I are known only from the medieval Georgian chronicles (11th century), read as semi-legendary; the first king named in a contemporary source is Artoces (65 BCE) (S194 D2 a)',
                    reason_zh='法尔纳瓦兹一世至阿尔塔克西亚斯一世五王仅见于中世纪格鲁吉亚编年史（11世纪），今人视为半传说；同时代史料所载首王为阿尔托凯斯（前65年）（S194 D2 a）'))
if not A3:
    REC.append(dict(name_en='Arsacid kings of Persarmenia', name_zh='波斯亚美尼亚之阿尔沙克诸王', start=387, end=428, outcome='i5_v1', related_polity_id=AR2, source='enwiki;' + IRAR,
                    reason_en='Khosrov IV, Vramshapuh and Artaxias IV were crowned and deposed by the Sasanian kings after the partition of 387 (S194 D3 b)',
                    reason_zh='霍斯罗夫四世、弗拉姆沙普赫与阿尔塔克西亚斯四世于387年瓜分后由萨珊诸王加冕与废黜（S194 D3 b）'))
if A4:
    REC.append(dict(name_en='Kings of the Albanians before the Arsacids (Oroezes, Zober)', name_zh='阿尔沙克家以前之阿尔巴尼亚王（奥罗埃泽斯、佐贝尔）', start=-66, end=300, outcome='i4', related_polity_id=ALB, source=W,
                    reason_en='Oroezes (65 BCE) and Zober (36 BCE) are known from single Roman campaigns, with no succession or dates of rule; Strabo says one king ruled all the tribes (S194 D4 a)',
                    reason_zh='奥罗埃泽斯（前65年）与佐贝尔（前36年）仅见于单次罗马战役，无相继与在位年；斯特拉波言一王统辖诸部（S194 D4 a）'))
if A5:
    REC.append(dict(name_en='Mihranid princes of Albania', name_zh='阿尔巴尼亚之米赫兰家亲王', start=628, end=821, outcome='i5_v1', related_polity_id=ALB, source=W,
                    reason_en='Tested (S184 C113): Varaz Grigor was crowned in Heraclius\' war (628) and deposed by Yazdegerd III (638); Javanshir changed overlords three times; after 705 the caliphate ruled Albania directly and the Mihranids were local lords to 821 (V1) (S194 D5 a)',
                    reason_zh='经检验（S184 C113）：瓦拉兹·格里戈尔于希拉克略之战中加冕（628年），为耶兹德加德三世所废（638年）；贾万希尔三易宗主；705年后哈里发国直接统治阿尔巴尼亚，米赫兰家至821年为地方领主（V1）（S194 D5 a）'))
if not A6:
    REC.append(dict(name_en='Early kings of the Lazi (Malassas, Pacorus)', name_zh='早期拉齐王（马拉萨斯、帕科鲁斯）', start=131, end=161, outcome='i4', related_polity_id=LAZ, source='enwiki;' + HARL,
                    reason_en='Malassas (Arrian, c. 131) and Pacorus (under Antoninus Pius) are single mentions, and no king is named for three centuries after them (S194 D6 b)',
                    reason_zh='马拉萨斯（阿里安，约131年）与帕科鲁斯（安东尼·庇护时）仅各一见，其后三百年无王名（S194 D6 b）'))
if A7:
    REC.append(dict(name_en='Ghassanid kings of the Arab genealogies (Jafna to al-Harith son of Hijr)', name_zh='阿拉伯谱系中之加萨尼诸王（贾夫纳至希吉尔之子哈里斯）', start=220, end=502, outcome='i4', related_polity_id=GHA, source='enwiki;' + BRGH,
                    reason_en='The kings before Jabala are known from the early Islamic genealogies with highly uncertain dates; the Ghassanids first appear in a record in 473 (Amorkesos) (S194 D7 a)',
                    reason_zh='贾巴拉以前诸王见于伊斯兰早期谱系，年代极不确定；加萨尼人首见记载于473年（阿莫尔克索斯）（S194 D7 a）'))
if A8:
    REC.append(dict(name_en='Gil Gavbara and Dabuya', name_zh='吉尔·加夫巴拉与达布亚', start=642, end=712, outcome='i4', related_polity_id=DAB, source='enwiki;' + IRDB,
                    reason_en='Known only from Ibn Isfandiyar\'s History of Tabaristan (1216); Farrukhan the Great is the first Dabuyid attested by coins (S194 D8 a)',
                    reason_zh='仅见于伊本·伊斯凡迪亚尔《塔巴里斯坦史》（1216年）；法鲁汉大帝为首位有钱币可证之达布亚家人（S194 D8 a）'))
if A9:
    REC.append(dict(name_en='Qarinvand lands under the Sasanians and the Dabuyids', name_zh='萨珊与达布亚家治下之卡伦家领地', start=550, end=765, outcome='i1', related_polity_id=QAR, source='enwiki;' + IRKA,
                    reason_en='Karin\'s lands south of Amol were granted by Khosrow I (550s) within the empire, and in the 7th century an unnamed Qarinvand held lands granted by the Dabuyids: a fief, not a polity (S194 D9 a)',
                    reason_zh='卡伦于阿莫勒以南之领地为霍斯劳一世于帝国境内所赐（550年代），7世纪有一佚名卡伦家领受达布亚家所赐之地：封地，非政权（S194 D9 a）'))
for r in REC:
    d.add_exclusion(start_precision='circa', end_precision='circa', region_id=WA, **r)

# ------------------------------------------------------------------ 8. administrations (W10): none — Albania, Iberia and Armenia pass to Sasanian marzbans and Lazica to Byzantium, polities in the data

# ------------------------------------------------------------------ 9. relations
REL = [(SAS, RASH, 'merged_into', 651, '', 'The Rashidun caliphate conquered the Sasanian Empire.', '正统哈里发国征服萨珊帝国。', 'certain'),
       (IB, ROMR, 'vassal_of', -65, -63, 'Pompey subdued Artoces.', '庞培降服阿尔托凯斯。', 'probable'),
       (IB, SAS, 'vassal_of', 252, 298, 'A tributary under Shapur I.', '沙普尔一世时之纳贡国。', 'probable'),
       (IB, ROME, 'vassal_of', 298, 363, 'Roman suzerainty from the peace of Nisibis.', '尼西比斯和约以来奉罗马为宗主。', 'probable'),
       (IB, SAS, 'vassal_of', 363, 580, 'Persian suzerainty after Julian\'s death.', '朱利安死后奉波斯为宗主。', 'probable'),
       (IB, SAS, 'merged_into', 580, '', 'Hormizd IV abolished the kingship.', '霍尔米兹德四世废王位。', 'certain'),
       (AR1, SAS, 'merged_into', 252, '', 'Shapur I conquered Armenia.', '沙普尔一世征服亚美尼亚。', 'certain'),
       (AR2, ROME, 'vassal_of', 298, 363, 'Roman suzerainty from the peace of Nisibis.', '尼西比斯和约以来奉罗马为宗主。', 'probable'),
       (AR2, SAS, 'merged_into', 428 if A3 else 387, '', 'The monarchy was abolished and a marzban appointed.' if A3 else 'Rome and Persia partitioned Armenia.', '王政废止，设总督。' if A3 else '罗马与波斯瓜分亚美尼亚。', 'certain'),
       (ALB, SAS, 'vassal_of', 330, 462, 'Shapur II forced Vache I to acknowledge his suzerainty.', '沙普尔二世迫瓦切一世奉其为宗主。', 'probable'),
       (ALB, SAS, 'vassal_of', 485, 510, 'Vachagan III was installed by Balash.', '瓦恰甘三世为巴拉什所立。', 'probable'),
       (ALB, SAS, 'merged_into', 510, '', 'Sasanian marzbans ruled Albania after Vachagan III.', '瓦恰甘三世之后萨珊总督治理阿尔巴尼亚。', 'probable'),
       (LAZ, BYZ, 'vassal_of', 456, 562, 'The emperor sent the regalia to the kings of the Lazi.', '皇帝向拉齐王授王徽。', 'probable'),
       (LAZ, BYZ, 'merged_into', 562, '', 'Lazica passed to Byzantium after the peace of 562.', '562年和约后拉齐卡归拜占庭。', 'probable'),
       (GHA, BYZ, 'vassal_of', 502, 584, 'Phylarchs and kings of Byzantium\'s Arab allies.', '拜占庭阿拉伯同盟者之部落首领与王。', 'certain'),
       (LAK, SAS, 'vassal_of', 293, 602, 'Arab clients of the Sasanians at Hira.', '萨珊于希拉之阿拉伯附庸。', 'certain'),
       (LAK, SAS, 'merged_into', 602, '', 'Khosrow II made Hira a province.', '霍斯劳二世以希拉为行省。', 'certain'),
       (DAB, UMAY, 'vassal_of', 717, 750, 'Farrukhan agreed to pay tribute after defeating Yazid ibn al-Muhallab.', '法鲁汉败亚齐德·本·穆哈拉布后允纳贡。', 'disputed'),
       (DAB, ABB, 'merged_into', 760, '', 'Al-Mansur conquered Tabaristan.', '曼苏尔征服塔巴里斯坦。', 'certain'),
       (QAR, ABB, 'vassal_of', 765, 839, 'Tributary highland princes of the caliphs.', '向哈里发纳贡之山区诸侯。', 'probable'),
       (QAR, TAH, 'merged_into', 839, '', 'The Tahirids took Tabaristan after capturing Mazyar.', '塔希尔家擒马兹亚尔后取塔巴里斯坦。', 'probable')]
if A6:
    REL.append((LAZ, ROME, 'vassal_of', 131, 395, 'Arrian names the kings of the Lazi as holding their kingdoms from Hadrian.', '阿里安言拉齐诸王之王国得自哈德良。', 'probable'))
if not A9:
    REL.append((QAR, DAB, 'vassal_of', 651, 760, 'Qarinvand lands held from the Dabuyids.', '领受达布亚家之卡伦家领地。', 'disputed'))
if MIH:
    REL += [(MIH, UMAY, 'vassal_of', 665, 705, 'Javanshir submitted to the Umayyad caliphate (665).', '贾万希尔归附倭马亚哈里发国（665年）。', 'probable'),
            (MIH, UMAY, 'merged_into', 705, '', 'The caliphate took direct rule.', '哈里发国直接统治。', 'probable')]
if A1:
    d.delete_relation(ELY, SAS, 'merged_into', '', reason='the Sasanian polity now starts c. 210, so the year of the conquest can be given (S194 D1 a)', source=W)
    REL.append((ELY, SAS, 'merged_into', 221, '', 'Ardashir I conquered Elymais (221/222, before his coronation as king of kings).', '阿尔达希尔一世征服埃利迈斯（221/222年，在其加冕为万王之王以前）。', 'probable'))
for f_, t_, typ, s, e, en, zh, cert in REL:
    d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-17); flags: none attested (§7c strict)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(SAS, 'Sasanian Empire', 'same', 'Q1661685', f'Snapshots 215–643 (52–4,998 thousand km²; Cliopatria\'s Wikidata item differs from the enwiki article\'s Q83891); the data has {"c. 210" if A1 else "224"}–651 (date_check: Cliopatria starts at 215 and stops at 643)',
   f'快照215—643年（5.2万至499.8万平方公里；Cliopatria之维基数据条目与英文维基条目Q83891不同）；本数据为{"约210" if A1 else "224"}—651年（date_check：Cliopatria始于215年，止于643年）')
CW(IB, 'Caucasian Iberia', 'same', 'Q19083', f'Snapshots 63 BCE – 533 CE (35.6–35.9 thousand km², none for 260–286); the data has {"c. 78" if A2 else "c. 302"} BCE – 580 CE (date_check: Cliopatria stops at 533)',
   f'快照前63—533年（3.56万至3.59万平方公里，260—286年无）；本数据为{"约前78" if A2 else "约前302"}—580年（date_check：Cliopatria止于533年）')
CW(AR1, 'Kingdom of Armenia', 'part', 'Q208404', 'The Arsacid part (c. 186–252) of Cliopatria\'s composite "Kingdom of Armenia" (326 BCE – 646 CE)', 'Cliopatria合成条目“Kingdom of Armenia”（前326—646年）之阿尔沙克部分（约186—252年）')
CW(AR2, 'Kingdom of Armenia', 'part', 'Q208404', f'The restored Arsacid part (c. 287–{428 if A3 else 387}) of Cliopatria\'s composite "Kingdom of Armenia" (326 BCE – 646 CE; 143.6 thousand km² after 387)', f'Cliopatria合成条目“Kingdom of Armenia”（前326—646年；387年后14.36万平方公里）之阿尔沙克复国部分（约287—{428 if A3 else 387}年）')
CW(ALB, 'Caucasian Albania', 'same', 'Q177076', f'Snapshots 63 BCE – 509 CE (50.1–75.0 thousand km²); the data has {"c. 300" if A4 else "c. 66 BCE"}–510 with a gap 462–485 (date_check: Cliopatria starts at 63 BCE and shows no gap)',
   f'快照前63—509年（5.01万至7.5万平方公里）；本数据为{"约300" if A4 else "约前66"}—510年，462—485年中断（date_check：Cliopatria始于前63年且无中断）')
CW(LAZ, 'Lazica', 'same', 'Q136884', f'Snapshots 63 BCE – 545 CE (17.0–28.5 thousand km²), and "Kingdom of Lazica" 638–777; the data has c. {131 if A6 else 456}–562 (date_check: Cliopatria starts at 63 BCE and stops at 545)',
   f'快照前63—545年（1.70万至2.85万平方公里），另有“Kingdom of Lazica”638—777年；本数据为约{131 if A6 else 456}—562年（date_check：Cliopatria始于前63年，止于545年）')
CW(LAK, 'Lakhmid Kingdom', 'same', 'Q943191', 'Snapshots 270–633 (258.2–259.1 thousand km², the Hira steppe); the data has c. 293–602 with gaps 363–368 and 503–505 (date_check: Cliopatria runs to 633)',
   '快照270—633年（25.82万至25.91万平方公里，希拉草原）；本数据为约293—602年，363—368年与503—505年中断（date_check：Cliopatria延至633年）')
CW(GHA, 'Ghassanids', 'same', 'Q733668', f'Snapshots 510–633 (264.3–265.0 thousand km²); the data has c. {GH_START}–584 (date_check: Cliopatria starts at 510 and runs to 633)',
   f'快照510—633年（26.43万至26.5万平方公里）；本数据为约{GH_START}—584年（date_check：Cliopatria始于510年，延至633年）')
CW(DAB, 'Dabuyid Dynasty', 'same', 'Q2816439', f'Snapshots 644–756 (64.1–64.8 thousand km²); the data has c. {DB_START}–760 (date_check: Cliopatria starts at 644 and stops at 756)',
   f'快照644—756年（6.41万至6.48万平方公里）；本数据为约{DB_START}—760年（date_check：Cliopatria始于644年，止于756年）')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #9 Achaemenid Empire 521–404, #20 Roman Empire,
#     #16 Aksum 301–600, #6 Western Qin (typical small state); small client kingdoms default to C (G5) with B where a record shows more.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def le(grade_, en, zh):
    return g(grade_, 'Limited evidence; ' + en, '证据有限；' + zh)
SCo = g('C', 'Ordinary for the late antique Near East.', '晚期古代近东之一般水平。')
GC = g('C', 'Hereditary kingship with a small court.', '世袭王权，宫廷规模小。')
CU = g('C', 'Ordinary output in the regional tradition.', '地区传统中之一般成就。')
TC = g('C', 'The usual technology of its region.', '本地区通行之技术。')
TRI = g('C', 'A client of a greater power.', '大国之附庸。')
RT = {}
SB = g('B', 'Qanats, dams and bridges (Band-e Kaisar); heavy cavalry.', '坎儿井、水坝与桥梁（凯撒堤坝）；重骑兵。')
SCB = g('B', 'Towns and irrigated core prosper; rigid estates.', '城镇与灌溉核心区繁荣；等级森严。')
RT[SAS] = ([CC(le('C', 'Pars and its plain.', '帕尔斯及其平原。'), g('B', 'Conquered Kerman, Elymais and Characene.', '征服克尔曼、埃利迈斯与查拉塞内。'), CU, TC, GC, SCo)] if A1 else []) + [
    CC(g('A', 'Silk Road trade and new cities (Bishapur, Gundeshapur).', '丝路贸易与新城（比沙普尔、贡德沙普尔）。'), g('A', 'Beat Gordian III, captured Valerian, took Hatra and Armenia.', '败戈尔迪安三世，俘瓦勒良，取哈特拉与亚美尼亚。'),
       g('A', 'Royal reliefs and inscriptions; Mani at court.', '王室浮雕与铭文；摩尼居宫廷。'), SB, g('A', 'King of kings over provinces and vassal kings.', '万王之王统辖诸省与附庸王。'), SCB),
    CC(g('A', 'Irrigated Mesopotamia and the Gulf trade.', '灌溉之美索不达米亚与海湾贸易。'), g('B', 'Narseh lost to Galerius (298).', '纳尔塞败于伽列里乌斯（298年）。'), g('B', 'Kartir\'s Zoroastrian church.', '卡尔提尔之祆教教会。'), SB,
       g('B', 'Short reigns and noble factions.', '在位短促，贵族派系。'), SCB),
    CC(g('A', 'Silk Road and Indian Ocean trade.', '丝路与印度洋贸易。'), g('A', 'Recovered Nisibis and Armenia; defeated Julian.', '收复尼西比斯与亚美尼亚；败朱利安。'), g('A', 'Zoroastrian orthodoxy and Sasanian art spread east and west.', '祆教正统与萨珊艺术东西传播。'), SB,
       g('A', 'A long reign with firm provincial control.', '在位长久，诸省控制稳固。'), SCB),
    CC(g('A', 'Silver drachms used far beyond the empire.', '银币德拉克马流通远超帝国疆域。'), g('B', 'Held the Huns and Rome in balance.', '与匈人及罗马相持。'), g('A', 'The Church of the East (410) and Persian court culture.', '东方教会（410年）与波斯宫廷文化。'), SB,
       g('B', 'Nobles made and unmade kings.', '贵族废立君主。'), SCB),
    CC(g('B', 'Famine and Hephthalite tribute.', '饥荒与向嚈哒纳贡。'), g('C', 'Peroz killed by the Hephthalites (484); tribute paid.', '佩罗兹为嚈哒所杀（484年）；纳贡。'), g('B', 'Persian literature and the Mazdakite movement.', '波斯文学与马兹达克运动。'), SB,
       g('B', 'Kavad I\'s reforms after deposition and restoration.', '卡瓦德一世废而复立后之改革。'), g('C', 'Famine and social upheaval (Mazdakites).', '饥荒与社会动荡（马兹达克派）。')),
    CC(g('A', 'Land tax survey and the Silk Road.', '土地税丈量与丝路。'), g('A', 'Sacked Antioch, destroyed the Hephthalites, took Yemen.', '劫掠安条克，灭嚈哒，取也门。'), g('A', 'Gundeshapur, translations and Persian court literature.', '贡德沙普尔，译书与波斯宫廷文学。'), SB,
       g('A', 'Khosrow I\'s fiscal and military reforms.', '霍斯劳一世之财政与军制改革。'), SCB),
    CC(g('A', 'Wealth of the conquered Roman East.', '所征服罗马东方之财富。'), g('A', 'Took Syria, Egypt and Anatolia; lost to Heraclius.', '取叙利亚、埃及与安纳托利亚；败于希拉克略。'), g('A', 'Taq Kasra and late Sasanian art.', '霍斯劳拱门与萨珊晚期艺术。'), SB,
       g('B', 'Heavy taxation and the fall of the Lakhmids.', '重税与拉赫姆之灭。'), SCB),
    CC(g('C', 'Plague, floods and war.', '瘟疫、洪水与战争。'), g('D', 'Lost Iraq and the plateau to the Arabs.', '伊拉克与高原失于阿拉伯人。'), g('B', 'The court tradition carried into Islam.', '宫廷传统延入伊斯兰。'), TC,
       g('D', 'A dozen rulers in four years.', '四年间十余位君主。'), g('C', 'Plague of Sheroe and war losses.', '舍罗耶瘟疫与战争损失。'))]
IBC = g('C', 'Farming and the Caucasus passes.', '农业与高加索山口。')
RT[IB] = ([CC(le('C', 'Kartli in the chronicles.', '编年史中之卡特利。'), le('C', 'no dated wars.', '无纪年战事。'), g('C', 'The Armazi cult and citadel.', '阿尔马兹崇拜与城堡。'), TC, GC, SCo)] if not A2 else []) + [
    CC(IBC, g('C', 'Resisted Pompey; followed Canidius.', '抗庞培；随卡尼迪乌斯。'), g('C', 'Armazic inscriptions.', '阿尔马兹体铭文。'), TC, GC, SCo),
    CC(IBC, g('B', 'Placed Iberian princes on the Armenian throne.', '立伊比利亚王子为亚美尼亚王。'), g('C', 'The Armazi inscriptions.', '阿尔马兹铭文。'), TC, GC, SCo),
    CC(IBC, g('C', 'Held the passes against the Alans.', '守山口以御阿兰人。'), CU, TC, GC, SCo),
    CC(IBC, TRI, CU, TC, GC, SCo),
    CC(IBC, TRI, g('B', 'The Christian kingdom of Saint Nino.', '圣尼诺之基督教王国。'), TC, GC, SCo),
    CC(IBC, TRI, g('B', 'Early Georgian Christian architecture.', '早期格鲁吉亚基督教建筑。'), TC, GC, SCo),
    CC(g('C', 'Tbilisi on the trade routes.', '商路上之第比利斯。'), g('C', 'Twenty-year revolt against Persia.', '反波斯二十年之叛。'), g('B', 'Georgian script, the patriarchate and Bolnisi.', '格鲁吉亚文字，牧首区与博尔尼西。'), TC, GC, SCo)]
ARE = g('C', 'Farming and the Euphrates–Caspian routes.', '农业与幼发拉底—里海商路。')
RT[AR1] = [CC(ARE, TRI, CU, TC, GC, SCo), CC(ARE, g('C', 'Resisted Ardashir I.', '抗阿尔达希尔一世。'), CU, TC, GC, SCo)]
RT[AR2] = [CC(ARE, TRI, g('B', 'The first Christian kingdom; Etchmiadzin.', '首个基督教王国；埃奇米阿津。'), TC, GC, SCo),
           CC(ARE, g('C', 'Arshak II fought Shapur II for years.', '阿尔沙克二世与沙普尔二世相持多年。'), g('B', 'The Armenian church of Nerses the Great.', '大纳尔塞斯之亚美尼亚教会。'), TC, GC, SCo),
           CC(ARE, TRI, g('B', 'The Armenian church.', '亚美尼亚教会。'), TC, g('C', 'Kings murdered or replaced by Rome.', '诸王为罗马所杀或更换。'), SCo)] + ([
           CC(ARE, TRI, g('A', 'Mashtots\' alphabet, adopted for Armenian and traditionally for Georgian and Albanian.', '马什托茨字母，用于亚美尼亚语，相传亦用于格鲁吉亚与阿尔巴尼亚语。'), TC, GC, SCo),
           CC(ARE, TRI, g('B', 'The Armenian translation of the Bible.', '亚美尼亚文圣经译本。'), TC, g('C', 'Deposed at the princes\' request.', '应诸侯之请被废。'), SCo)] if A3 else [])
RT[QAR] = ([CC(le('C', 'a mountain fief.', '山区封地。'), le('C', 'no wars of its own.', '无自身战争。'), CU, TC, GC, SCo)] * 2 if not A9 else []) + [
    CC(le('C', 'highland farming and forests.', '山区农林。'), g('C', 'Revolts against the caliphate (772, 782–785).', '反哈里发之起事（772、782—785年）。'), CU, TC, GC, SCo),
    CC(g('C', 'Tabaristan\'s farms and silk.', '塔巴里斯坦之农田与丝绸。'), g('C', 'United Tabaristan; fell to the Tahirids.', '统一塔巴里斯坦；亡于塔希尔家。'), CU, TC, GC, SCo)]
DBM = g('C', 'Tabaristan\'s rice, silk and coinage.', '塔巴里斯坦之稻米、丝绸与钱币。')
RT[DAB] = ([CC(le('C', 'Gilan.', '吉兰。'), le('C', 'no dated wars.', '无纪年战事。'), CU, TC, GC, SCo)] if not A8 else []) + [
    CC(DBM, g('B', 'Defeated Yazid ibn al-Muhallab (716–717).', '败亚齐德·本·穆哈拉布（716—717年）。'), g('C', 'Arab-Sasanian coins in Pahlavi.', '巴列维文之阿拉伯-萨珊式钱币。'), TC, GC, SCo),
    CC(DBM, g('C', 'Fell to al-Mansur.', '亡于曼苏尔。'), CU, TC, GC, SCo)]
RT[GHA] = ([CC(le('C', 'tribal pastoralism.', '部落游牧。'), le('C', 'traditional.', '传说时期。'), le('C', 'traditional.', '传说时期。'), TC, GC, SCo)] if not A7 else []) + [
    CC(g('C', 'Pastoral tribes and frontier subsidies.', '游牧部落与边境津贴。'), g('C', 'Raids and frontier wars.', '侵掠与边境战事。'), CU, TC, GC, SCo),
    CC(g('B', 'Subsidies and the caravan routes.', '津贴与商队路线。'), g('B', 'Defeated and killed al-Mundhir III (554).', '败杀蒙齐尔三世（554年）。'), g('B', 'Revived the Miaphysite church; court poets.', '复兴一性论教会；宫廷诗人。'), TC, GC, SCo),
    CC(g('B', 'Subsidies and the caravan routes.', '津贴与商队路线。'), g('B', 'Burned Hira (575).', '焚希拉（575年）。'), g('B', 'Miaphysite patronage and Arabic poetry.', '一性论之庇护与阿拉伯诗歌。'), TC, g('C', 'Kings arrested by Byzantium.', '诸王为拜占庭所捕。'), SCo)]
RT[LAK] = [CC(le('C', 'the Hira steppe.', '希拉草原。'), g('B', 'Imru\' al-Qays campaigned to Najran.', '伊姆鲁·盖斯远征纳季兰。'), g('C', 'The Namara inscription in early Arabic.', '早期阿拉伯语之纳马拉铭文。'), TC, GC, SCo),
           CC(g('B', 'Hira on the Euphrates trade.', '幼发拉底河贸易上之希拉。'), TRI, g('B', 'The palace of Khawarnaq.', '哈瓦尔纳克宫。'), TC, GC, SCo),
           CC(g('B', 'Hira on the Euphrates trade.', '幼发拉底河贸易上之希拉。'), g('B', 'Put Bahram V on the Persian throne (420).', '扶巴赫拉姆五世登波斯王位（420年）。'), CU, TC, GC, SCo),
           CC(g('B', 'Hira\'s markets and Roman payments.', '希拉之市场与罗马岁币。'), g('A', 'Raided Syria for decades; Rome paid for peace.', '数十年侵掠叙利亚；罗马纳款求和。'), g('B', 'Hira\'s court poetry.', '希拉之宫廷诗歌。'), TC, GC, SCo),
           CC(g('B', 'Hira\'s markets and churches.', '希拉之市场与教会。'), g('C', 'Lost to the Ghassanids (575).', '败于加萨尼人（575年）。'), g('B', 'The poets of Hira and its churches.', '希拉之诗人与教会。'), TC, GC, SCo)]
RT[ALB] = ([CC(le('C', 'farming and herding north of the Kura.', '库拉河以北之农牧。'), g('C', 'Fought Pompey and Canidius.', '与庞培及卡尼迪乌斯交战。'), le('C', 'no written record of its own.', '无本族文献。'), TC, GC, SCo)] if not A4 else []) + [
    CC(le('C', 'farming and herding north of the Kura.', '库拉河以北之农牧。'), TRI, CU, TC, GC, SCo),
    CC(g('C', 'The Kura valley and Partaw.', '库拉河谷与帕尔塔瓦。'), TRI, g('B', 'The Albanian alphabet and church.', '阿尔巴尼亚字母与教会。'), TC, GC, SCo),
    CC(g('C', 'The Kura valley and Partaw.', '库拉河谷与帕尔塔瓦。'), TRI, g('B', 'The canons of Aghuen.', '阿古恩教规。'), TC, GC, SCo)]
RT[LAZ] = ([CC(le('C', 'Black Sea coast trade at Phasis.', '法西斯之黑海沿岸贸易。'), TRI, le('C', 'few records.', '记录甚少。'), TC, GC, SCo)] if A6 else []) + [
    CC(g('C', 'Phasis and the Black Sea trade.', '法西斯与黑海贸易。'), TRI, CU, TC, GC, SCo),
    CC(g('C', 'Phasis and the Black Sea trade.', '法西斯与黑海贸易。'), g('B', 'Beat Persian armies at Archaeopolis and the Phasis.', '于阿尔凯奥波利斯与法西斯败波斯军。'), CU, TC, GC, SCo)]
if MIH:
    RT[MIH] = [CC(g('C', 'The Kura valley.', '库拉河谷。'), g('C', 'Javanshir against the Arabs and Khazars.', '贾万希尔抗阿拉伯人与可萨人。'), g('B', 'Movses Kaghankatvatsi and Davtak\'s elegy.', '莫夫谢斯·卡甘卡特瓦茨与达夫塔克之挽歌。'), TC, GC, SCo),
               CC(g('C', 'The Kura valley.', '库拉河谷。'), TRI, CU, TC, GC, SCo)]
RSRC = {SAS: 'enwiki;' + IRSD, IB: 'enwiki;' + ANIB, AR1: 'enwiki;' + IRAR, AR2: 'enwiki;' + IRAR, QAR: 'enwiki;' + IRKA, DAB: 'enwiki;' + IRDB, GHA: 'enwiki;' + BRGH,
        LAK: 'enwiki;' + GEDH, ALB: 'enwiki;' + HAKO, LAZ: 'enwiki;' + HARL}
if MIH:
    RSRC[MIH] = W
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
