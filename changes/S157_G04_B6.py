"""S157 — S3-G04-B6: east India and Bengal, 350–1294. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S157-G04-B6.md. Template: changes/S156_G04_B5.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Kingdom of Gauda (P00251), the Khadga dynasty (P00269), the Pala Empire (P00312), the Somavamshi dynasty (P00357),
the Sena dynasty (P00488) and the Pithipatis of Magadha (P00512); adds (S151 screen and the B6 tests): the 6th-century Vanga
kingdom, the Sharabhapuriyas, the Panduvamshis of Dakshina Kosala and of Mekala, the Nalas, the Shailodbhavas, the Bhauma-Karas,
the Deva dynasty of Samatata, the Chandra dynasty, the Varman dynasty of Bengal and the 13th-century Deva dynasty, with switches
for the Kamboja-Palas (D4) and the Kalinga houses (D5). Records: the Bhadra dynasty (i4), Kantideva of Harikela (i4), the later
Nalas of Rajim (i4), the Amararya and Rajarshitulya houses of Kosala (i4), the Vasishthas (i4). Administrations (W10): none.

Switches (recommendation first; see the report):
  D1 Gauda start: 'a' c. 590 (Jayanaga, whose Vappaghoshavata grant is of the end of the 6th century, EI 32; "Nominal start: 554")
                  | 'b' 554 kept (the infobox start; Jayanaga 554–593).
  D2 Sena start:  'a' c. 1095 (Hemantasena takes the royal style and Vijayasena gains an independent position in Radha, R1 a;
                  "Nominal start: c. 1070", Samantasena a Pala samanta) | 'b' 1070 kept (Samantasena).
  D3 Bhauma-Kara era: 'a' 736 (Panigrahi; the enwiki lists; the Somavamshi chronology from 882 kept) | 'b' 831 (Sircar, EI 29,
                  from the astronomical data of the Daspalla plates; Salomon "most convincing"): Bhauma-Kara dates +95 years and
                  the early Somavamshis re-dated (Janmejaya I c. 935).
  D4 Kamboja-Pala dynasty: 'a' added c. 965–1021 (three or four kings in their own Irda plate and Dinajpur pillar, Mahipala I's
                  Bangar grant and the Tirumalai inscription) | 'b' recorded i4 (undated, sequence and extent uncertain).
  D5 Kalinga houses: 'a' the Matharas (c. 375–475) and the Pitrbhaktas (c. 425–510) added (three kings each with own plates),
                  the Vasishthas recorded i4 (one issuing king) | 'b' all three recorded i4 (regnal years only, rival claims).

Run from the repo root:  python changes/S157_G04_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S157_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S157')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
GAU, KHA, PAL, SOM, SEN, PIT = 'P00251', 'P00269', 'P00312', 'P00357', 'P00488', 'P00512'
LEGACY = [GAU, KHA, PAL, SOM, SEN, PIT]
PUS, LGU, MAU, VAR, MLE, PAK = 'P00231', 'P00228', 'P01685', 'P00181', 'P00279', 'P00371'
RAS, PRA, CHO, KLC, EGA, KHB, DEL, VAK, CHL = 'P00314', 'P00305', 'P00342', 'P00291', 'P00494', 'P00557', 'P00562', 'P00159', 'P00240'
TAG = ('S3-G04-B6 (S157): ', 'S3-G04-B6（S157）：')
SH = 0 if A3 else 95      # Bhauma-Kara era shift (D3)

# ------------------------------------------------------------------ sources
for args in [
        ('ei32_sircar_bengal', 'Epigraphia Indica vol. 32 (D. C. Sircar on early Bengal plates; read at jainqq.org and whatisindia.com)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_32/032586/149', DATE,
         'Read (extracts): the Faridpur plates of Dharmāditya and Gopachandra flourished in the 6th century; the Vappaghoshavata grant of Jayanāga is of the end of the 6th century and the Midnapur plates of Śaśāṅka of the first quarter of the 7th century'),
        ('ei23_vanga', 'Epigraphia Indica vol. 23 (the Mallasarul plate of the time of Gopachandra and the Ghugrahati plate; read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_23/032577/217', DATE,
         'Read (extracts): Mahārājādhirāja Gopachandra of the Mallasarul plate (year 33) is the king of the Faridpur plate; Samācāradeva of the Ghugrahati plate is later than Dharmāditya and Gopachandra, at the end of the 6th or the beginning of the 7th century'),
        ('banglapedia', 'Banglapedia: National Encyclopedia of Bangladesh (Asiatic Society of Bangladesh, 2nd ed. 2012), articles Gopachandra, Chandra Dynasty, Trailokyachandra, Varman Dynasty, Sena Dynasty, Vijayasena, Deva Dynasty, Devaparvata, Khadga Dynasty (read through search extracts)', 'https://en.banglapedia.org/', DATE,
         'Read (extracts): Gopachandra the first independent king of Vanga, flourishing not later than the second quarter of the 6th century, followed by Dharmāditya and Samācāradeva; the Chandras ruled Vanga and Samatata for about 150 years from c. 900 (Trailokyachandra c. 900–930, Śrīcandra c. 930–975, Kalyāṇacandra c. 975–1000, Laḍahacandra c. 1000–1020, Govindacandra c. 1020–1050); the Varmans ruled south-eastern Bengal towards the end of the 11th and in the first half of the 12th century, Harivarman for 46 years; Vijayasena (c. 1097–1160) gained an independent position in Rāḍha and established independent power in Bengal after Rāmapāla\'s death; the Deva kings Śāntideva, Vīradeva, Ānandadeva (39th regnal year) and Bhavadeva ruled from Devaparvata'),
        ('ei29_sircar_orissa', 'Epigraphia Indica vols. 29–31 (D. C. Sircar on the Śailodbhava, Bhauma-Kara and Śarabhapura records; read at jainqq.org and whatisindia.com)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_29/032583/81', DATE,
         'Read (extracts): Sainyabhīta Mādhavavarman II (c. 610–665) was a feudatory of Śaśāṅka in the Gupta year 300 (619) and issued his later charters without an overlord after the defeat of the Gauḍa king; the Baud plates of Pṛthvīmahādevī are dated in Bhauma-Kara year 158 and the Daspalla plates in year 198, which the astronomical details fix at 23 March 1029, so the era began in 831; Mahāśivagupta I Yayāti c. 970–1000; Narendra\'s Kurud plates (year 24) re-grant a gift of his father Śarabha, the maternal grandfather of Goparāja who died at Eran in 510'),
        ('ei28_kalinga', 'Epigraphia Indica vols. 28 and 30 (the Tekkali plates of Umavarman and notes on the Māṭhara, Pitṛbhakta and Vāsiṣṭha houses; read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_28/032582/424', DATE,
         'Read (extracts): Umavarman, Caṇḍavarman and Nandaprabhañjanavarman, called Pitṛbhakta on their seals and lords of Kaliṅga, issued charters from Siṃhapura, Sunagara, Vardhamānapura and Sārapallikā in the 5th century; the Māṭharas Śaktivarman and Anantaśaktivarman were their contemporaries; the Vāsiṣṭha Anantavarman acquired the kingdom by his own prowess; the Gaṅgas established themselves at Kaliṅganagara about the close of the 5th century'),
        ('ei_mirashi_nala', 'V. V. Mirashi on the Nala dynasty (Epigraphia Indica, the Podagadh and Rithapur records; read at jainqq.org)', 'https://jainqq.org/explore/032580/69', DATE,
         'Read (extract): a hoard at Edenga contained gold coins of Varāha, Bhavadatta and Arthapati; Arthapati and Skandavarman were sons of Bhavadattavarman, contemporaries of the Vākāṭakas Narendrasena and Pṛthivīṣeṇa II, ruling in the south-east of Mahākosala in the second half of the 5th century'),
        ('ei27_deva', 'Epigraphia Indica vols. 27 and 30 (the Mehar, Sobharampur and Chittagong plates of Dāmodaradeva; read at jainqq.org and whatisindia.com)', 'https://whatisindia.com/inscriptions/epigraphica_indica/vol27_1947-1948/baruachakravarti2.html', DATE,
         'Read (extracts): the Mehar plate is dated in the 4th year of Dāmodara, Śaka 1156 (1234), the Chittagong plate Śaka 1165 (1243); Puruṣottama was only a grāmaṇī of the Deva family, his son Madhumathana "lord of the earth"; Daśarathadeva was probably a descendant of Dāmodara'),
        ('ei12_chandra', 'Epigraphia Indica vols. 12 and 28 (the Rampal and Dhulla plates of Śrīcandra; read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_28/032582/99', DATE,
         'Read (extracts): Śrīcandra, Paramasaugata Mahārājādhirāja, issued his charters from the royal camp at Vikramapura; Trailokyacandra was the first independent king of the line; Govindacandra of Vaṅgāladeśa fled before Rājendra Cola about 1023–24'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.maharajadhiraja_f', en='Mahārājādhirāja', zh='摩诃罗阇地罗阇（女王）', gender='f', source=W,
           note_en='The imperial title borne by a queen regnant (the Bhauma-Kara queens: Parameśvarī, Mahārājādhirāja)', note_zh='女王所称之帝号（鲍玛-卡拉诸女王：至尊女主、王中之王）')
for pid_, lat, lon, q, why in [('place.bikrampur', '23.55', '90.55', 'Q3350679', 'Bikrampur'), ('place.bodh_gaya', '24.695', '84.993', 'Q176767', 'Bodh Gaya'),
                              ('place.karnasuvarna', '24.03', '88.191', 'Q3350691', 'Karnasuvarna'), ('place.monghyr', '25.381', '86.465', 'Q36796', 'Munger'),
                              ('place.yayatinagara', '21.03', '83.8', 'Q860226', 'Binika'), ('place.lakhnauti', '24.867', '88.133', 'Q1496277', 'Gauḍa (city)')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=f'coordinates and QID from the English Wikipedia API ({why}; S157)')
d.set_term('places', 'place.karmanta_vasaka', lat='23.6', lon='90.992', source=W, reason='hand point at Debidwar (Barakamta), Comilla (S157; Wikidata not requested)')
NEWPLACES = [('place.kotalipara', 'Koṭālipāḍā', '戈塔利帕拉', 'Kotalipara', '戈塔利帕拉', 'BGD', '22.983', '89.992', 'Q3345149', 'Find-spot of the Faridpur plates; probable seat of the 6th-century kings of Vaṅga', '法里德布尔铜版出土地；六世纪梵伽诸王之可能驻地'),
             ('place.sharabhapura', 'Śarabhapura', '舍罗婆补罗', 'unidentified (Raipur–Bilaspur area)', '未比定（赖布尔—比拉斯布尔一带）', 'IND', '', '', '', 'First capital of the Śarabhapurīya kings; site not identified', '舍罗婆补罗王朝之初都；地点未比定'),
             ('place.sirpur', 'Śrīpura', '室利补罗', 'Sirpur', '锡尔布尔', 'IND', '21.345', '82.185', 'Q7530598', 'Capital of the later Śarabhapurīyas and the Pāṇḍuvaṃśīs of Dakṣiṇa Kosala', '后期舍罗婆补罗王朝与南憍萨罗般度王朝之都'),
             ('place.pushkari', 'Puṣkarī', '布什卡里', 'Garhdhanora (Kondagaon)', '加尔达诺拉（贡达冈）', 'IND', '19.59', '81.65', '', 'Capital of the Nalas, identified with Garhdhanora (hand point at Kondagaon district; Wikidata not requested)', '那罗王朝之都，比定为加尔达诺拉（手定坐标于贡达冈县；未请求维基数据）'),
             ('place.pishtapura', 'Piṣṭapura', '毕湿吒补罗', 'Pithapuram', '皮塔普拉姆', 'IND', '17.117', '82.267', 'Q2563530', 'Seat of Śaktivarman of the Māṭharas, earlier of the kings of Piṣṭapura', '摩吒罗之沙克提跋摩所驻之地，更早为毕湿吒补罗王之都'),
             ('place.simhapura_kalinga', 'Siṃhapura', '僧伽补罗', 'Singupuram', '辛古普拉姆', 'IND', '18.357', '83.972', 'Q16339588', 'Capital of the Pitṛbhaktas and the later Māṭharas in Kaliṅga (not the Champa city of the same name)', '羯陵伽毕特里跋克塔与后期摩吒罗之都（非占婆同名之城）'),
             ('place.kongoda', 'Koṅgoda', '恭御陀', 'Banapur', '巴纳布尔', 'IND', '19.78', '85.18', 'Q632773', 'Capital of the Śailodbhavas on the Salima (Salia) river (Xuanzang\'s 恭御陀)', '沙伊洛德跋婆王朝之都，在萨利马河（萨利亚河）畔（玄奘之恭御陀）'),
             ('place.guhadevapataka', 'Guhadevapāṭaka', '古诃提婆巴塔卡', 'Jajpur', '贾杰布尔', 'IND', '20.85', '86.33', 'Q2008623', 'Capital of the Bhauma-Karas near ancient Virajā, later Abhinava-Yayātinagara of the Somavaṃśīs', '鲍玛-卡拉王朝之都，近古毗罗阇，后为苏摩王朝之新耶耶底城'),
             ('place.devaparvata', 'Devaparvata', '提婆钵伐多', 'Mainamati', '迈纳马蒂', 'BGD', '23.426', '91.138', 'Q6736254', 'Capital of Samataṭa on the Mainamati ridge (Khadgas, Devas, Chandras)', '迈纳马蒂山脊上之三摩呾吒都城（佉陀伽、提婆、旃陀罗诸王朝）'),
             ('place.priyangu', 'Priyaṅgu', '毕利央古', 'unidentified (perhaps Garbeta, Paschim Medinipur)', '未比定（或为西梅迪尼普尔之加尔贝塔）', 'IND', '', '', '', 'Capital of the Kamboja-Pāla kings named in the Irda plate; site not identified', '伊尔达铜版所载甘蒲阇-波罗诸王之都；地点未比定'),
             ('place.nabadwip', 'Navadvīpa', '那婆提波', 'Nabadwip (Nadia)', '纳巴德维普（纳迪亚）', 'IND', '23.42', '88.37', 'Q1006330', 'Seat of Lakṣmaṇasena taken by Bakhtiyār Khaljī (1204)', '罗乞什摩那犀那之驻地，为巴赫蒂亚尔·卡尔吉所取（1204年）')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, source=W, note_en=nen, note_zh=nzh)
    if lat:
        kw.update(lat=lat, lon=lon)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields of the legacy polities
for pid, en_, q, cc in [(GAU, 'Kingdom of Gauda', 'Q17076645', 'IND;BGD'), (KHA, 'Khadga dynasty', 'Q6398879', 'BGD'), (PAL, 'Pala Empire', 'Q668412', 'IND;BGD'),
                        (SOM, 'Somavamshi dynasty', 'Q48726517', 'IND'), (SEN, 'Sena dynasty', 'Q2428714', 'BGD;IND'), (PIT, 'Pithipatis of Magadha', 'Q108782274', 'IND')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, present_day_codes=cc, source=W)
d.set_polity(GAU, name_en='Kingdom of Gauda', name_zh='高达王国', founder_en='Jayanāga', founder_zh='阇耶那伽', source=W)
d.set_polity(KHA, name_zh='佉陀伽王朝', founder_en='Khaḍgodyama', founder_zh='佉陀伽优提摩', source=W)
d.set_polity(PAL, founder_en='Gopāla I', founder_zh='瞿波罗一世', source=W)
d.set_polity(SOM, name_zh='苏摩王朝', founder_en='Janamejaya I (Mahābhavagupta I)', founder_zh='阇那弭阇耶一世（摩诃婆婆笈多一世）', source=W)
d.set_polity(SEN, founder_en='Hemantasena' if A2 else 'Sāmantasena', founder_zh='诃曼多犀那' if A2 else '萨曼多犀那', source=W)
d.set_polity(PIT, founder_en='Vallabharāja (Devarakṣita)', founder_zh='伐罗婆罗阇（天护）', source=W)
for pid, en, zh, nen, nzh in [(GAU, 'Karṇasuvarṇa', '羯罗拏苏伐剌那国', 'Xuanzang\'s name of the kingdom after its capital (金耳国)', '玄奘以其都城称其国（金耳国）'),
                              (PAL, 'Pala dynasty', '波罗王朝', 'The ruling house', '统治家族之称'),
                              (SOM, 'Keshari dynasty', '吉舍利王朝', 'The Kesarī names of the later kings in Odia tradition', '奥里亚传统中后期诸王之吉舍利名号'),
                              (PIT, 'Chikkora dynasty', '吉科拉王朝', 'The family name in Kumāradevī\'s Sarnath inscription (also Chinda)', '鸠摩罗提毗萨尔纳特铭文所载家族名（亦称金达）')]:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='disputed', sp='circa', ep='circa'):
    d.set_span(pid, 1, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
GEND = ('Ends with the death of Śaśāṅka (c. 636) and the eight-month reign of his son Mānava, after which Gauḍa was divided between Harsha and Bhāskaravarman of Kāmarūpa.',
        '终于设赏迦之死（约636年）及其子摩那婆八个月之统治，此后高达为戒日王与迦摩缕波之婆什迦罗跋摩所分。')
GT = TIER('A', 'first contemporary record the Vappaghoshavata grant of Mahārājādhirāja Jayanāga from Karṇasuvarṇa (end of the 6th century, Sircar), then Śaśāṅka\'s Rohtasgarh seal, Midnapur plates and coins and the Ganjam plates of his feudatory (619).',
          '最早同时代记载为王中之王阇耶那伽自羯罗拏苏伐剌那颁发之伐帕戈沙伐塔赐地（六世纪末，瑟卡尔），其后有设赏迦之罗塔斯加尔印、米德纳普尔铜版与钱币及其藩属之甘贾姆铜版（619年）。')
if A1:
    sspan(GAU, 590, 636, 'enwiki;ei32_sircar_bengal',
          'the kingdom of Gauḍa with its capital at Karṇasuvarṇa, from Jayanāga (c. 590; S157 D1 a), whose Vappaghoshavata grant Sircar places at the end of the 6th century, through Śaśāṅka, who served first as a mahāsāmanta (Rohtasgarh seal) and had taken the imperial titles by 605, ruling from Vaṅga to Kaliṅga. ' + GEND[0] + ' Nominal start: 554 (the infobox start, from Īśānavarman\'s claim in the Haraha inscription that he confined the Gauḍas to their coast). ' + GT[0],
          '以羯罗拏苏伐剌那为都之高达王国，自阇耶那伽（约590年；S157 D1 a）起——瑟卡尔定其伐帕戈沙伐塔赐地于六世纪末——经设赏迦，设赏迦初为大藩臣（罗塔斯加尔印），605年前已称帝号，辖自梵伽至羯陵伽。' + GEND[1] + '名义起始：554年（信息框之起始，出自伊奢那跋摩于哈拉哈铭文自称迫高达人守其海滨）。' + GT[1])
else:
    sspan(GAU, 554, 636, 'enwiki;ei32_sircar_bengal',
          'the kingdom of Gauḍa with its capital at Karṇasuvarṇa, counted from 554 (S157 D1 b: the infobox start, when Īśānavarman\'s Haraha inscription names the Gauḍas as a power on the coast), with Jayanāga (554–593 in enwiki) before Śaśāṅka, who served first as a mahāsāmanta (Rohtasgarh seal) and had taken the imperial titles by 605. ' + GEND[0] + ' ' + GT[0],
          '以羯罗拏苏伐剌那为都之高达王国，自554年起计（S157 D1 b：信息框之起始，时伊奢那跋摩之哈拉哈铭文称高达人为海滨一强），设赏迦之前为阇耶那伽（英文维基作554—593年），设赏迦初为大藩臣（罗塔斯加尔印），605年前已称帝号。' + GEND[1] + GT[1])
sspan(KHA, 625, 716, 'enwiki;banglapedia',
      'the Buddhist Khaḍga kingdom of Vaṅga and then Samataṭa, from Khaḍgodyama (c. 625) after the fall of Śaśāṅka\'s kingdom, with capitals at Karmāntavāsaka and later Devaparvata, to the last known king Udīrṇakhaḍga (c. 716); the Khaḍgas did not take imperial titles but acknowledged no overlord. ' + TIER('A', 'first contemporary record the Ashrafpur plates of Devakhaḍga and the Mainamati plate of Balabhaṭa (second half of the 7th century); Yijing names Rājabhaṭa of Samataṭa.', '最早同时代记载为提婆佉陀伽之阿什拉夫布尔铜版与婆罗跋吒之迈纳马蒂铜版（七世纪下半叶）；义净记三摩呾吒王罗阇跋吒。')[0],
      '佉陀伽王族统治之梵伽、后及三摩呾吒之佛教王国，自设赏迦王国覆亡后之佉陀伽优提摩（约625年）起，先都迦尔曼多婆娑迦，后都提婆钵伐多，至末代可知之王优底尔那佉陀伽（约716年）止；佉陀伽诸王未称帝号，然不奉宗主。' + TIER('A', '', '最早同时代记载为提婆佉陀伽之阿什拉夫布尔铜版与婆罗跋吒之迈纳马蒂铜版（七世纪下半叶）；义净记三摩呾吒王罗阇跋吒。')[1])
sspan(PAL, 750, 1161, 'enwiki;banglapedia',
      'the Pāla kingdom of Bengal and Bihar, from the election of Gopāla by the chiefs of Gauḍa after a period of anarchy (c. 750; Khalimpur plate) to the defeat of Madanapāla by Vijayasena (c. 1161). The usurpation of Gauḍa by the Kambojas (c. 965–980) and the Kaivarta revolt in Varendra (1071–c. 1082) did not end the Pāla state, which kept Magadha and Aṅga. Govindapāla and Palapāla of Gaya (c. 1161–1200) are not shown to be of the house and are not counted. Reigns follow D. K. Ganguly (1994). ' + TIER('A', 'first contemporary record the Khalimpur plate of Dharmapāla (c. 780), which names Gopāla\'s election.', '最早同时代记载为达摩波罗之卡里姆普尔铜版（约780年），载瞿波罗之受推举。')[0],
      '孟加拉与比哈尔之波罗王国，自混乱之后高达诸首领推举瞿波罗（约750年；卡里姆普尔铜版）起，至摩陀那波罗为毗阇耶犀那所败（约1161年）止。甘蒲阇人篡据高达（约965—980年）与伐楞陀罗之卡伊瓦尔塔起事（1071—约1082年）均未终结波罗国家，其仍保有摩揭陀与鸯伽。伽耶之瞿频陀波罗与波罗波罗（约1161—1200年）未证为其王族，不计。在位年依D. K. 甘古利（1994年）。' + TIER('A', '', '最早同时代记载为达摩波罗之卡里姆普尔铜版（约780年），载瞿波罗之受推举。')[1])
SOMEND = ('Ends with the conquest of the last king Karṇadeva\'s coastal remnant by the Eastern Gaṅga Anantavarman Coḍagaṅga (c. 1110; by 1114).', '终于东恒伽之阿南多跋摩·乔达甘加征服末王迦尔那提婆所余之海滨（约1110年；至迟1114年）。')
ST = TIER('A', 'first contemporary record the copper plates of Janamejaya I issued from his victorious camps and from Kaṭaka in his 31st year.', '最早同时代记载为阇那弭阇耶一世自诸胜利军营及于其第三十一年自克塔克所颁之铜版。')
if A3:
    sspan(SOM, 882, 1110, 'enwiki',
          'the Somavaṃśī kingdom of Kosala and Utkala, from Janamejaya I Mahābhavagupta (c. 882, Panigrahi; S157 D3 a), lord of Kosala, whose daughter took the Bhauma-Kara throne, through Yayāti I\'s capital at Yayātinagara and the unification of Kosala, Utkala and Kaliṅga under Yayāti II after the Chola invasion (1021). ' + SOMEND[0] + ' ' + ST[0],
          '憍萨罗与乌荼之苏摩王国，自阇那弭阇耶一世摩诃婆婆笈多（约882年，帕尼格拉希；S157 D3 a）起——其为憍萨罗之主，其女登鲍玛-卡拉王位——经耶耶底一世都耶耶底城，及朱罗入侵（1021年）后耶耶底二世统一憍萨罗、乌荼与羯陵伽。' + SOMEND[1] + ST[1])
else:
    sspan(SOM, 935, 1110, 'enwiki;ei29_sircar_orissa',
          'the Somavaṃśī kingdom of Kosala and Utkala, from Janamejaya I Mahābhavagupta (c. 935; S157 D3 b: Sircar\'s chronology, tied to the Bhauma-Kara era of 831, places Yayāti I at c. 970–1000), lord of Kosala, whose daughter took the Bhauma-Kara throne, through the unification of Kosala, Utkala and Kaliṅga under Yayāti II after the Chola invasion (1021). Panigrahi\'s chronology starts the line in 882. ' + SOMEND[0] + ' ' + ST[0],
          '憍萨罗与乌荼之苏摩王国，自阇那弭阇耶一世摩诃婆婆笈多（约935年；S157 D3 b：瑟卡尔之年代系于831年起之鲍玛-卡拉纪元，定耶耶底一世于约970—1000年）起——其为憍萨罗之主，其女登鲍玛-卡拉王位——经朱罗入侵（1021年）后耶耶底二世统一憍萨罗、乌荼与羯陵伽。帕尼格拉希之年代以此系始于882年。' + SOMEND[1] + ST[1])
SENE = ('After Bakhtiyār Khaljī took Navadvīpa (1204) Lakṣmaṇasena and his sons Viśvarūpasena and Keśavasena ruled in east Bengal from Vikramapura; the end is set at the last records of Keśavasena (c. 1230), although the Ṭabaqāt-i Nāṣirī has descendants in Vaṅga to 1245 or later.',
        '巴赫蒂亚尔·卡尔吉取那婆提波（1204年）后，罗乞什摩那犀那及其子毗湿婆卢波犀那与吉湿婆犀那以毗伽罗摩补罗为中心统治东孟加拉；终年定于吉湿婆犀那之末次记载（约1230年），然《纳西尔史话》称其后裔在梵伽至1245年或更晚。')
SENT = TIER('A', 'first contemporary record the Barrackpur plate of Vijayasena (year 32) and his Deopara praśasti.', '最早同时代记载为毗阇耶犀那之巴拉克布尔铜版（第三十二年）及其德奥帕拉颂铭。')
if A2:
    sspan(SEN, 1095, 1230, 'enwiki;banglapedia',
          'the Sena kingdom of Bengal, counted from c. 1095 (S157 D2 a, R1 a), when Hemantasena took the style of Mahārājādhirāja and his son Vijayasena (c. 1096–1159) gained an independent position in Rāḍha after helping Rāmapāla against the Kaivartas, through Vijayasena\'s conquests of the Varmans and the Pālas and the rule of Ballālasena and Lakṣmaṇasena over the whole of Bengal. ' + SENE[0] + ' Nominal start: c. 1070 (Sāmantasena, a sāmanta of the Pālas in Rāḍha, the conventional founder). ' + SENT[0],
          '孟加拉之犀那王国，自约1095年起计（S157 D2 a，R1 a），时诃曼多犀那称王中之王，其子毗阇耶犀那（约1096—1159年）助罗摩波罗平定卡伊瓦尔塔后于罗茶得独立地位，经毗阇耶犀那征服跋摩与波罗，及婆罗罗犀那与罗乞什摩那犀那统治全孟加拉。' + SENE[1] + '名义起始：约1070年（萨曼多犀那，波罗在罗茶之藩臣，传统所称之始祖）。' + SENT[1])
else:
    sspan(SEN, 1070, 1230, 'enwiki;banglapedia',
          'the Sena kingdom of Bengal, counted from Sāmantasena (c. 1070; S157 D2 b, the conventional founder), a sāmanta of the Pālas in Rāḍha, through Hemantasena\'s royal style (c. 1095), Vijayasena\'s conquests of the Varmans and the Pālas and the rule of Ballālasena and Lakṣmaṇasena over the whole of Bengal. ' + SENE[0] + ' ' + SENT[0],
          '孟加拉之犀那王国，自萨曼多犀那（约1070年；S157 D2 b，传统所称之始祖）起计——其为波罗在罗茶之藩臣——经诃曼多犀那称王（约1095年）、毗阇耶犀那征服跋摩与波罗，及婆罗罗犀那与罗乞什摩那犀那统治全孟加拉。' + SENE[1] + SENT[1])
sspan(PIT, 1120, 1290, 'enwiki',
      'the Pīṭhīpatis ("lords of the diamond throne") of Bodh Gaya and Magadha, from Vallabharāja of the Chikkora house, who fought Rāmapāla, took Bodh Gaya and made peace by a marriage with the Pālas (c. 1120), with only a nominal nod to the Pālas (Rāmacarita), through Buddhasena, who took to the forest before the Turkic raids (Dharmasvāmin, 1234–1235), to the last known kings after Jayasena (c. 1290). ' + TIER('A', 'first contemporary record the Sarnath inscription of Kumāradevī, daughter of Devarakṣita, queen of the Gāhaḍavāla Govindacandra (first half of the 12th century).', '最早同时代记载为天护之女、伽哈达瓦拉王瞿频陀旃陀罗之后鸠摩罗提毗之萨尔纳特铭文（12世纪上半叶）。')[0],
      '菩提伽耶与摩揭陀之毗提帕提（“金刚座之主”），自吉科拉家族之伐罗婆罗阇攻罗摩波罗、取菩提伽耶并与波罗联姻而和（约1120年）起——对波罗仅名义称臣（《罗摩传》）——经佛陀犀那于突厥人袭扰前退入森林（法主，1234—1235年），至阇耶犀那之后末代可知诸王（约1290年）止。' + TIER('A', '', '最早同时代记载为天护之女、伽哈达瓦拉王瞿频陀旃陀罗之后鸠摩罗提毗之萨尔纳特铭文（12世纪上半叶）。')[1])

# ------------------------------------------------------------------ 3. adds (S151 screen and the B6 tests; spans circa and disputed)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', ''), tier='A', reason='added (S151 screen)'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B6 (S157): ' + reason)
    ADDS[key] = pid
    return pid
def one(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'The whole polity: ' + nen, '政权全期：' + nzh)]

VAN = ADD('VAN', 'Vanga kingdom', '梵伽王国', 525, 600, 'BGD;IND', 'enwiki;ei23_vanga;banglapedia', '', '', ('Gopacandra', '瞿波旃陀罗'),
          'the kingdom of Vaṅga that arose on the ruins of the Gupta empire in eastern and southern Bengal and the south of western Bengal, under the Mahārājādhirājas Gopacandra (at least 33 years), Dharmāditya and Samācāradeva, who dated their charters in their own regnal years instead of the Gupta era; its seat was probably at Koṭālipāḍā (Faridpur). Vardhamānabhukti was held by the vassal Mahārāja Vijayasena (Mallasarul plate). Gopacandra was driven back east of the Bhāgīrathī by the Maukhari Īśānavarman and the Later Gupta Jīvitagupta I (c. 554). It ends with Samācāradeva, the last known king, at the end of the 6th century (c. 600), before Śaśāṅka held Vaṅga. ' + TIER('A', 'first contemporary record the Jayrampur plate of Gopacandra (year 1) and the Faridpur plates (second quarter of the 6th century).', '最早同时代记载为瞿波旃陀罗之贾伊拉姆布尔铜版（第一年）与法里德布尔铜版（六世纪第二个二十五年）。')[0],
          '笈多帝国废墟上兴起于孟加拉东部与南部及西孟加拉南部之梵伽王国，王中之王瞿波旃陀罗（至少33年）、达磨阿迭多与娑摩遮罗提婆相继，以本王纪年而不用笈多纪元；其驻地疑在戈塔利帕拉（法里德布尔）。伐弹摩那省由附庸大王毗阇耶犀那掌管（马拉萨鲁尔铜版）。瞿波旃陀罗为穆克里之伊奢那跋摩与后笈多之耆毗多笈多一世逐至跋吉罗提河以东（约554年）。终于末代可知之王娑摩遮罗提婆，在六世纪末（约600年），其后设赏迦据有梵伽。' + TIER('A', '', '最早同时代记载为瞿波旃陀罗之贾伊拉姆布尔铜版（第一年）与法里德布尔铜版（六世纪第二个二十五年）。')[1],
          one(525, 600, 'Kings of Vaṅga', '梵伽诸王', 'Gopacandra\'s kingdom with its vassal in Vardhamānabhukti, his defeat by Īśānavarman and Jīvitagupta (c. 554), the reigns of Dharmāditya and Samācāradeva with their gold coins, until the end of the line (c. 600).',
              '瞿波旃陀罗之王国及其伐弹摩那附庸，其为伊奢那跋摩与耆毗多笈多所败（约554年），达磨阿迭多与娑摩遮罗提婆之统治及其金币，至此系终结（约600年）止。'),
          qual=('6th century', '六世纪'), reason='added (S151 C058)')
SHA = ADD('SHA', 'Sharabhapuriya dynasty', '舍罗婆补罗王朝', 500, 590, 'IND', 'enwiki;ei29_sircar_orissa', 'Sharabhapuriya dynasty', 'Q28320003', ('Narendra', '那连陀罗'),
          'the kingdom of Dakṣiṇa Kosala with its capitals at Śarabhapura and from Sudevarāja Śrīpura (Sirpur), counted from Narendra (c. 500; R1 a), whose Kurud plates (year 24) renew a grant of an unnamed Paramabhaṭṭāraka, so that Gupta suzerainty was at most nominal, through Prasanna, who issued gold coins, to Pravararāja, the last known king (c. 590). Sircar reads the Paramabhaṭṭāraka as Narendra\'s father Śarabha himself, which would make the family independent from the end of the 5th century. Nominal start: c. 475 (Śarabha, founder of Śarabhapura, maternal grandfather of Goparāja who fell at Eran in 510; perhaps a Gupta vassal). ' + TIER('A', 'first contemporary record the Pipardula and Kurud plates of Narendra and the gold coins of Prasannamātra.', '最早同时代记载为那连陀罗之皮帕杜拉与库鲁德铜版及钵罗散那摩怛罗之金币。')[0],
          '以舍罗婆补罗、自须提婆罗阇起以室利补罗（锡尔布尔）为都之南憍萨罗王国，自那连陀罗（约500年；R1 a）起计——其库鲁德铜版（第二十四年）重颁一位未具名之至尊主之赐地，故笈多宗主权至多为名义——经铸金币之钵罗散那，至末代可知之王钵罗婆罗罗阇（约590年）止。瑟卡尔读此至尊主为那连陀罗之父舍罗婆本人，则此家族自五世纪末已独立。名义起始：约475年（舍罗婆，舍罗婆补罗之建立者，510年阵亡于埃兰之瞿波罗阇之外祖父；或为笈多之附庸）。' + TIER('A', '', '最早同时代记载为那连陀罗之皮帕杜拉与库鲁德铜版及钵罗散那摩怛罗之金币。')[1],
          one(500, 590, 'Kings of Śarabhapura', '舍罗婆补罗诸王', 'Narendra\'s renewed grants, Prasanna\'s gold coins found from Chhattisgarh to Kalahandi and Chanda, Sudevarāja\'s second capital at Śrīpura, until Pravararāja moved the capital there and the line ends (c. 590).',
              '那连陀罗之重颁赐地，钵罗散那之金币出土自恰蒂斯加尔至卡拉汉迪与昌达，须提婆罗阇以室利补罗为第二都，至钵罗婆罗罗阇迁都于此而此系终结（约590年）止。'),
          reason='added (S151 C060, R1 a)')
PDK = ADD('PDK', 'Panduvamshi dynasty', '般度王朝', 620, 760, 'IND', 'enwiki', 'Panduvamshis of Dakshina Kosala', 'Q55628516', ('Indrabala', '因陀罗婆罗'),
          'the kingdom of Dakṣiṇa Kosala with its capital at Śrīpura (Sirpur) under the Pāṇḍuvaṃśīs (Somavaṃśīs) of the lunar race, from Indrabala, a former mahāsāmanta of the Śarabhapurīya Sudevarāja who founded a kingdom after their fall (c. 620), through Tīvaradeva, lord of all Kosala and for a time of Utkala, to the long reign of Mahāśivagupta Bālārjuna (at least 57 years) and the end of the line in the 8th century (c. 760). The chronology is A. M. Shastri\'s, from the Śailodbhava Dharmarāja\'s war with "Trivara" and the Arang inscription of Bhīmasena II (601); Mirashi and Sircar placed Tīvaradeva in the 6th century and Bālārjuna c. 595–655. ' + TIER('A', 'first contemporary record the Kharod inscription of Indrabala and the Arang stone inscription of Nannarāja I (first half of the 7th century).', '最早同时代记载为因陀罗婆罗之卡罗德铭文与南那罗阇一世之阿朗石刻（七世纪上半叶）。')[0],
          '月种般度王族（苏摩王族）统治之南憍萨罗王国，以室利补罗（锡尔布尔）为都，自曾为舍罗婆补罗王须提婆罗阇大藩臣、于其亡后立国之因陀罗婆罗（约620年）起，经全憍萨罗之主、一度兼领乌荼之底婆罗提婆，至摩诃湿婆笈多·婆罗阿周那之长期统治（至少57年）及此系于八世纪之终结（约760年）止。年代依A. M. 夏斯特里，据沙伊洛德跋婆王达磨罗阇与“底婆罗”之战及毗摩犀那二世之阿朗铭文（601年）；米拉希与瑟卡尔定底婆罗提婆于六世纪、婆罗阿周那于约595—655年。' + TIER('A', '', '最早同时代记载为因陀罗婆罗之卡罗德铭文与南那罗阇一世之阿朗石刻（七世纪上半叶）。')[1],
          [P(620, 700, 'Indrabala to Harṣagupta', '因陀罗婆罗至曷利沙笈多',
             'From Indrabala\'s kingdom in Dakṣiṇa Kosala (c. 620): Nannarāja I, Tīvaradeva\'s overlordship of Kosala and Utkala and his war with the Śailodbhavas, Nannarāja II\'s grant of the Vindhyan land to the Varadā, Candragupta and Harṣagupta, until the accession of Bālārjuna (c. 700).',
             '自因陀罗婆罗于南憍萨罗立国（约620年）起：南那罗阇一世，底婆罗提婆统辖憍萨罗与乌荼及其与沙伊洛德跋婆之战，南那罗阇二世以至瓦尔达河之文迪亚地封臣，旃陀罗笈多与曷利沙笈多，至婆罗阿周那即位（约700年）止。'),
           P(700, 760, 'Reign of Mahāśivagupta Bālārjuna', '摩诃湿婆笈多·婆罗阿周那时期',
             'From Bālārjuna\'s accession (c. 700): the Lakṣmaṇa temple of his mother Vāsaṭā at Sirpur, grants to Buddhist monasteries, his reign of at least 57 years, until the end of the line (c. 760).',
             '自婆罗阿周那即位（约700年）起：其母婆娑多于锡尔布尔所建之罗什曼那神庙，赐地佛寺，在位至少57年，至此系终结（约760年）止。')],
          qual=('Dakshina Kosala', '南憍萨罗'), reason='added (S151 C061)')
MEK = ADD('MEK', 'Panduvamshi dynasty', '般度王朝', 550, 620, 'IND', 'enwiki', 'Panduvamshis of Mekala', 'Q55628518', ('Nāgabala', '那伽婆罗'),
          'the kingdom of Mekala (Maikal hills; Mandla, Shahdol and Bilaspur) under the Pāṇḍavas of the lunar race, counted from Nāgabala (c. 550; R1 a), the first of the line with the title Mahārāja, through Bharatabala, whose queen came from Kosala, to Śūrabala Udīrṇavaira, at whose feet feudal chiefs bowed (Bamhani and Malhar plates), and the decline under the sāmanta Indrarāja (c. 620). The relation to the Pāṇḍuvaṃśīs of Dakṣiṇa Kosala is not shown, and the S151 test keeps the two houses apart. The dates are Shastri\'s; Chhabra placed the line in the 5th century. Nominal start: c. 500 (Jayabala and Vatsarāja, probably Gupta feudatories). ' + TIER('A', 'first contemporary record the Bamhani and Malhar plates of Udīrṇavaira, which give the succession from Jayabala.', '最早同时代记载为优底尔那毗罗之班哈尼与马尔哈尔铜版，载自阇耶婆罗以来之世系。')[0],
          '月种般度王族统治之梅卡拉（迈卡尔山；曼德拉、沙赫多尔与比拉斯布尔）王国，自首称大王之那伽婆罗（约550年；R1 a）起计，经王后出自憍萨罗之婆罗多婆罗，至诸封臣拜伏于其足下之首罗婆罗·优底尔那毗罗（班哈尼与马尔哈尔铜版），及藩臣因陀罗罗阇时之衰落（约620年）止。其与南憍萨罗般度王族之关系未得证明，S151之检验将两家分立。年代依夏斯特里；查布拉定此系于五世纪。名义起始：约500年（阇耶婆罗与筏蹉罗阇，疑为笈多之藩属）。' + TIER('A', '', '最早同时代记载为优底尔那毗罗之班哈尼与马尔哈尔铜版，载自阇耶婆罗以来之世系。')[1],
          one(550, 620, 'Kings of Mekala', '梅卡拉诸王', 'Nāgabala\'s royal title, Bharatabala\'s marriage into a Kosala family, Udīrṇavaira\'s claims of paramountcy, until the decline under the sāmanta Indrarāja (c. 620).',
              '那伽婆罗之王号，婆罗多婆罗与憍萨罗家族联姻，优底尔那毗罗之宗主自称，至藩臣因陀罗罗阇时衰落（约620年）止。'),
          qual=('Mekala', '梅卡拉'), reason='added (S151 C061 test: own polity)')
NAL = ADD('NAL', 'Nala dynasty', '那罗王朝', 450, 575, 'IND', 'enwiki;ei_mirashi_nala', 'Nala dynasty', 'Q28171929', ('Varāharāja', '伐罗诃罗阇'),
          'the Nala kingdom of Bastar and Koraput with its capital at Puṣkarī, from Varāharāja (c. 450), whose gold coins were found with those of Bhavadatta and Arthapati, through Bhavadattavarman, who held Nandivardhana in Vidarbha, and his sons Arthapati and Skandavarman, who restored the deserted Puṣkarī after the Vākāṭaka Pṛthivīṣeṇa II, to the destruction of the Nalas claimed by the Chalukya Kīrtivarman I (r. 566–597; c. 575). The order of the kings is Mirashi\'s (Bhavadatta before Arthapati); enwiki puts Arthapati first. The S151 test is met: four kings in coins and three in their own inscriptions. ' + TIER('A', 'first contemporary record the gold coins of Varāha, Bhavadatta and Arthapati (Edenga hoard) and the Rithapur plates of Bhavadattavarman (second half of the 5th century).', '最早同时代记载为伐罗诃、婆婆达多与阿罗陀钵底之金币（埃登加窖藏）及婆婆达多跋摩之里塔布尔铜版（五世纪下半叶）。')[0],
          '以布什卡里为都之巴斯塔尔与科拉布特那罗王国，自伐罗诃罗阇（约450年）起——其金币与婆婆达多、阿罗陀钵底之币同出——经据有维达巴之南提伐弹那之婆婆达多跋摩，及其子阿罗陀钵底与在伐迦陀迦之波哩提毗犀那二世之后重建荒废之布什卡里之室建陀跋摩，至遮娄其之吉尔提跋摩一世（566—597年在位）自称摧毁那罗人（约575年）止。诸王次序依米拉希（婆婆达多在阿罗陀钵底之前）；英文维基以阿罗陀钵底为先。符合S151之检验：钱币见四王，自身铭文见三王。' + TIER('A', '', '最早同时代记载为伐罗诃、婆婆达多与阿罗陀钵底之金币（埃登加窖藏）及婆婆达多跋摩之里塔布尔铜版（五世纪下半叶）。')[1],
          one(450, 575, 'Nalas of Puṣkarī', '布什卡里之那罗诸王', 'Varāharāja\'s gold coins, Bhavadatta\'s conquest of Nandivardhana, the loss and restoration of Puṣkarī under Arthapati and Skandavarman, until the destruction claimed by Kīrtivarman I (c. 575).',
              '伐罗诃罗阇之金币，婆婆达多攻取南提伐弹那，阿罗陀钵底与室建陀跋摩时布什卡里之失与复，至吉尔提跋摩一世自称摧毁之（约575年）止。'),
          reason='added (S151 C062 test)')
MAT = PTB = None
if A5:
    MAT = ADD('MAT', 'Mathara dynasty', '摩吒罗王朝', 375, 475, 'IND', 'enwiki;ei28_kalinga', 'Mathara dynasty', 'Q28171871', ('Śaktivarman', '沙克提跋摩'),
              'the Māṭhara kingdom of Kaliṅga between the Ganjam Mahānadī and the Godāvarī, from Śaktivarman, son of Śaṅkaravarman, Kaliṅgādhipati at Piṣṭapura (c. 375), after Samudragupta\'s forces withdrew, through Prabhañjanavarman, lord of all Kaliṅga at Siṃhapura, to Anantaśaktivarman (at least 28 years), overthrown by the Pitṛbhakta Umavarman, whose officer Mātṛvara had served him (c. 475; S157 D5 a). The dates are by palaeography and regnal years only. ' + TIER('A', 'first contemporary record the Ragolu plates of Śaktivarman (year 13), from Piṣṭapura.', '最早同时代记载为沙克提跋摩自毕湿吒补罗颁发之拉戈卢铜版（第十三年）。')[0],
              '甘贾姆大河与戈达瓦里河之间之摩吒罗羯陵伽王国，自沙摩陀罗笈多之军撤离后，商羯罗跋摩之子、于毕湿吒补罗称羯陵伽之主之沙克提跋摩（约375年）起，经于僧伽补罗称全羯陵伽之主之钵罗槃阇那跋摩，至阿难多沙克提跋摩（至少28年），为毕特里跋克塔之乌摩跋摩所推翻，其臣摩怛利伐罗曾事之（约475年；S157 D5 a）止。年代仅凭字体与在位纪年。' + TIER('A', '', '最早同时代记载为沙克提跋摩自毕湿吒补罗颁发之拉戈卢铜版（第十三年）。')[1],
              one(375, 475, 'Māṭhara kings of Kaliṅga', '羯陵伽之摩吒罗诸王', 'Śaktivarman at Piṣṭapura, Prabhañjanavarman at Siṃhapura, Anantaśaktivarman\'s long reign, until his overthrow by the Pitṛbhaktas (c. 475).',
                  '沙克提跋摩在毕湿吒补罗，钵罗槃阇那跋摩在僧伽补罗，阿难多沙克提跋摩之长期统治，至其为毕特里跋克塔所推翻（约475年）止。'),
              reason='added (S151 C063 test, S157 D5 a)')
    PTB = ADD('PTB', 'Pitrbhakta dynasty', '毕特里跋克塔王朝', 425, 510, 'IND', 'enwiki;ei28_kalinga', 'Pitrbhakta dynasty', 'Q28171884', ('Umavarman', '乌摩跋摩'),
              'the Pitṛbhakta kingdom of Kaliṅga with its capital at Siṃhapura (Singupuram), from Umavarman (c. 425), who issued grants from Sunagara and Vardhamānapura and, in his 30th and 40th years, from Siṃhapura as lord of Kaliṅga after overthrowing the Māṭhara Anantaśaktivarman, through Nandaprabhañjanavarman, lord of all Kaliṅga, and Caṇḍavarman, to the rise of the Eastern Gaṅgas at Kaliṅganagara about the close of the 5th century (c. 510; S157 D5 a). The order of the kings is disputed (the Tekkali editor puts Caṇḍavarman before an Umavarman). ' + TIER('A', 'first contemporary record the Baranga and Tekkali plates of Umavarman (years 6 and 9; first half of the 5th century).', '最早同时代记载为乌摩跋摩之巴兰加与特卡利铜版（第六与第九年；五世纪上半叶）。')[0],
              '以僧伽补罗（辛古普拉姆）为都之毕特里跋克塔羯陵伽王国，自乌摩跋摩（约425年）起——其自苏那揭罗与伐弹摩那补罗颁赐，推翻摩吒罗之阿难多沙克提跋摩后于第三十、四十年以羯陵伽之主自僧伽补罗颁赐——经全羯陵伽之主难陀钵罗槃阇那跋摩与旃荼跋摩，至五世纪末东恒伽兴起于羯陵伽城（约510年；S157 D5 a）止。诸王次序有争议（特卡利铜版之编者以旃荼跋摩在一乌摩跋摩之前）。' + TIER('A', '', '最早同时代记载为乌摩跋摩之巴兰加与特卡利铜版（第六与第九年；五世纪上半叶）。')[1],
              one(425, 510, 'Pitṛbhakta kings of Kaliṅga', '羯陵伽之毕特里跋克塔诸王', 'Umavarman\'s grants and his capture of Siṃhapura, Nandaprabhañjanavarman and Caṇḍavarman as lords of Kaliṅga, until the rise of the Eastern Gaṅgas (c. 510).',
                  '乌摩跋摩之赐地及其取僧伽补罗，难陀钵罗槃阇那跋摩与旃荼跋摩为羯陵伽之主，至东恒伽兴起（约510年）止。'),
              reason='added (S151 C063 test, S157 D5 a)')
SHL = ADD('SHL', 'Shailodbhava dynasty', '沙伊洛德跋婆王朝', 636, 750, 'IND', 'enwiki;ei29_sircar_orissa', 'Shailodbhava dynasty', 'Q48726306', ('Mādhavarāja II (Sainyabhīta)', '摩陀婆罗阇二世（军畏）'),
          'the Śailodbhava kingdom of Koṅgoda (Ganjam, Khurda and Puri) with its capital at Koṅgoda (Banapur), counted from c. 636 (R1 a), when Mādhavarāja II Sainyabhīta, a mahāsāmanta of Śaśāṅka in 619, issued his Khurda plates without an overlord as lord of all Kaliṅga after the defeat of the Gauḍa king, performed the horse sacrifice and received Xuanzang (c. 638), through Madhyamarāja I and Dharmarāja II Mānabhīta, who took the imperial titles and defeated his brother Mādhava and the Kosala king Tīvara, to the last known king Madhyamarāja III (c. 750), after whom Koṅgoda became a province of the Bhauma-Karas. Nominal start: 619 (the Ganjam plates of Mādhavarāja II, Gupta year 300, as a feudatory of Śaśāṅka; the line from Raṇabhīta served the Vigrahas, Mudgalas and Śaśāṅka). ' + TIER('A', 'first contemporary record the Khurda plates of Mādhavarāja II and Xuanzang\'s Kong-yu-tuo (c. 638).', '最早同时代记载为摩陀婆罗阇二世之库尔达铜版及玄奘之恭御陀国（约638年）。')[0],
          '以恭御陀（巴纳布尔）为都之沙伊洛德跋婆恭御陀（甘贾姆、库尔达与普里）王国，自约636年起计（R1 a），时619年尚为设赏迦大藩臣之摩陀婆罗阇二世军畏于高达王败后以全羯陵伽之主颁发不书宗主之库尔达铜版，行马祭并接待玄奘（约638年），经中王一世与称帝号、败其弟摩陀婆及憍萨罗王底婆罗之达磨罗阇二世慢畏，至末代可知之王中王三世（约750年）止，其后恭御陀成为鲍玛-卡拉之一省。名义起始：619年（摩陀婆罗阇二世以设赏迦藩属之身颁发之甘贾姆铜版，笈多纪元300年；罗那畏以来此系先后事毗揭罗诃、牟陀伽罗与设赏迦）。' + TIER('A', '', '最早同时代记载为摩陀婆罗阇二世之库尔达铜版及玄奘之恭御陀国（约638年）。')[1],
          one(636, 750, 'Śailodbhava kings of Koṅgoda', '恭御陀之沙伊洛德跋婆诸王', 'Mādhavarāja II\'s independence and horse sacrifices, Xuanzang\'s visit (c. 638), Dharmarāja II\'s imperial titles and his war with Mādhava and Tīvara, until the last known king (c. 750).',
              '摩陀婆罗阇二世之独立与马祭，玄奘来访（约638年），达磨罗阇二世之帝号及其与摩陀婆、底婆罗之战，至末代可知之王（约750年）止。'),
          reason='added (S151 C064, R1 a)')
BKS, BKE, BKM = 736 + SH, 940 + SH, 846 + SH
BKA = ('S157 D3 a: the era taken from 736 with Panigrahi and the enwiki list', 'S157 D3 a：依帕尼格拉希与英文维基列表以纪元始于736年')
BKB = ('S157 D3 b: the era taken from 831 with Sircar, whose reading of the Daspalla plates of year 198 gives 23 March 1029 and which Salomon calls the most convincing; every date is 95 years later than under Panigrahi\'s 736', 'S157 D3 b：依瑟卡尔以纪元始于831年——其据198年达斯帕拉铜版推得1029年3月23日，萨洛蒙称之最具说服力；各年较帕尼格拉希之736年晚95年')
BKX = BKA if A3 else BKB
BKR = ADD('BKR', 'Bhauma-Kara dynasty', '鲍玛-卡拉王朝', BKS, BKE, 'IND', 'enwiki' if A3 else 'enwiki;ei29_sircar_orissa', 'Bhauma-Kara dynasty', 'Q48726514', ('Kṣemaṅkaradeva', '安作提婆'),
          f'the Bhauma-Kara kingdom of Toṣala (coastal Odisha and Midnapore) with its capital at Guhadevapāṭaka near Jajpur, dated in its own era ({BKX[0]}), from Kṣemaṅkaradeva (c. {BKS}) through Śivakara I, who took Koṅgoda and defeated the king of Rāḍha, the Pāla and Rāṣṭrakūṭa invasions, the reunification under Tribhuvana-Mahādevī I (c. {BKM}), and the contested succession of queens after Janamejaya I of the Somavaṃśīs put his daughter on the throne, to Dharma-Mahādevī, after whom the land passed to the Somavaṃśīs (c. {BKE}). Seven of the rulers were women. ' + TIER('A', 'first contemporary record the Neulpur plate of Śubhākara I and the Chaurasi plate of Śivakara, dated in the Bhauma-Kara era.', '最早同时代记载为善作一世之纽尔布尔铜版与吉作之乔拉西铜版，以鲍玛-卡拉纪元纪年。')[0],
          f'以贾杰布尔附近古诃提婆巴塔卡为都之鲍玛-卡拉托沙罗（奥里萨沿海与米德纳普尔）王国，以本朝纪元纪年（{BKX[1]}），自安作提婆（约{BKS}年）起，经取恭御陀并败罗茶王之吉作一世、波罗与罗湿陀罗拘陀之入侵、三界大天后一世之重新统一（约{BKM}年），及苏摩王朝阇那弭阇耶一世立其女后诸女王之争位，至达磨大天后止，其后其地归苏摩王朝（约{BKE}年）。统治者中七位为女性。' + TIER('A', '', '最早同时代记载为善作一世之纽尔布尔铜版与吉作之乔拉西铜版，以鲍玛-卡拉纪元纪年。')[1],
          [P(BKS, BKM, 'Kṣemaṅkara to Śubhākara III', '安作至善作三世',
             f'From Kṣemaṅkaradeva (c. {BKS}): Śivakara I\'s conquest of Koṅgoda and northern Kaliṅga, Buddhist monasteries at Ratnagiri and Lalitagiri, the Pāla and Rāṣṭrakūṭa invasions under Śubhākara I and Śivakara II, until Tribhuvana-Mahādevī I took the throne (c. {BKM}).',
             f'自安作提婆（约{BKS}年）起：吉作一世征服恭御陀与北羯陵伽，拉特纳吉里与拉利塔吉里之佛寺，善作一世与吉作二世时波罗与罗湿陀罗拘陀之入侵，至三界大天后一世登位（约{BKM}年）止。'),
           P(BKM, BKE, 'From Tribhuvana-Mahādevī I', '自三界大天后一世起',
             f'From Tribhuvana-Mahādevī I\'s accession (c. {BKM}): the reunification of the kingdom, the first Śaiva kings, the succession disputes and the rule of queens backed by the Somavaṃśīs and Bhañjas, until the land passed to the Somavaṃśīs (c. {BKE}).',
             f'自三界大天后一世登位（约{BKM}年）起：王国重新统一，首批湿婆派国王，继承之争及苏摩王朝与般阇王族所支持之女王统治，至其地归苏摩王朝（约{BKE}年）止。')],
          reason='added (S151 C065)')
DVS = ADD('DVS', 'Deva dynasty', '提婆王朝', 720, 800, 'BGD', 'banglapedia', '', '', ('Śāntideva', '寂天'),
          'the Buddhist Deva kingdom of Samataṭa with its capital at Devaparvata on the Mainamati ridge, after the Khaḍgas, under Śāntideva, Vīradeva, Ānandadeva (at least 39 years, who moved the capital for a time to Vasantapura) and Bhavadeva, the builders of the Ānanda and Śālban vihāras, with over 500 coins from the Deva levels at Mainamati (c. 720–800, Banglapedia; the S151 test is met by four successive kings in their own copper plates). There is no enwiki article. ' + TIER('A', 'first contemporary record the Mainamati plate of Ānandadeva (year 39) with Bhavadeva\'s endorsement and the Asiatic Society plate of Bhavadeva.', '最早同时代记载为阿难陀提婆之迈纳马蒂铜版（第三十九年）连同婆婆提婆之背书及婆婆提婆之亚洲学会铜版。')[0],
          '佉陀伽之后以迈纳马蒂山脊上提婆钵伐多为都之三摩呾吒提婆佛教王国，寂天、勇天、阿难陀提婆（至少39年，曾一度迁都伐散多补罗）与婆婆提婆相继，阿难陀寺与沙尔班寺为其所建，迈纳马蒂提婆时期地层出钱币五百余枚（约720—800年，孟加拉百科；四王自身铜版相继，符合S151之检验）。英文维基无此条目。' + TIER('A', '', '最早同时代记载为阿难陀提婆之迈纳马蒂铜版（第三十九年）连同婆婆提婆之背书及婆婆提婆之亚洲学会铜版。')[1],
          one(720, 800, 'Deva kings of Devaparvata', '提婆钵伐多之提婆诸王', 'the Buddhist kings of Samataṭa from Śāntideva, Ānandadeva\'s new capital at Vasantapura and the recovery of Devaparvata, the great vihāras of Mainamati, until the last known king Bhavadeva (c. 800).',
              '自寂天起之三摩呾吒佛教诸王，阿难陀提婆之新都伐散多补罗及提婆钵伐多之收复，迈纳马蒂之大寺，至末代可知之王婆婆提婆（约800年）止。'),
          qual=('Samatata', '三摩呾吒'), reason='added (S151 C071 test)')
KMB = None
if A4:
    KMB = ADD('KMB', 'Kamboja-Pala dynasty', '甘蒲阇-波罗王朝', 965, 1021, 'IND', 'enwiki', 'Kamboja Pala dynasty', 'Q12957820', ('Rājyapāla', '罗阇波罗'),
              'the kingdom of the Kamboja line (Kambojavaṃśatilaka) that seized Gauḍa, Rāḍha, Vardhamānabhukti and Daṇḍabhukti from the Pālas under Gopāla III or Vigrahapāla II (c. 965; S157 D4 a), with its capital at Priyaṅgu: Rājyapāla, Nārāyaṇapāla and Nayapāla, Paramasaugata or Śaiva kings with the imperial titles (Irda plate), and the Kambojānvaya Gauḍapati of the Dinajpur pillar. Mahīpāla I recovered Gauḍa from the "usurpers" (Bangar grant, c. 980); Dharmapāla, the last known king, kept Daṇḍabhukti until Rājendra Cola defeated him (Tirumalai inscription, c. 1021). Majumdar rejects a Kamboja invasion; the house may descend from a Pāla official. ' + TIER('A', 'first contemporary record the Irda plate of Nayapāla (year 13) and the Dinajpur pillar inscription (second half of the 10th century).', '最早同时代记载为那耶波罗之伊尔达铜版（第十三年）与迪纳杰布尔石柱铭文（10世纪下半叶）。')[0],
              '甘蒲阇一系（甘蒲阇族之饰）之王国，于瞿波罗三世或毗揭罗诃波罗二世时自波罗夺取高达、罗茶、伐弹摩那省与丹达省（约965年；S157 D4 a），都毕利央古：罗阇波罗、那罗延波罗与那耶波罗，或为佛教徒或为湿婆派而皆称帝号（伊尔达铜版），及迪纳杰布尔石柱之甘蒲阇系高达之主。摩诃波罗一世自“篡位者”手中收复高达（班加尔赐地，约980年）；末代可知之王达磨波罗保有丹达省，至罗贞陀罗·朱罗败之（蒂鲁马莱铭文，约1021年）。马宗达否认甘蒲阇人入侵之说；此家族或出自一位波罗官员。' + TIER('A', '', '最早同时代记载为那耶波罗之伊尔达铜版（第十三年）与迪纳杰布尔石柱铭文（10世纪下半叶）。')[1],
              one(965, 1021, 'Kamboja kings of Gauḍa and Daṇḍabhukti', '高达与丹达省之甘蒲阇诸王', 'the seizure of Gauḍa from the Pālas, the Irda grants in Vardhamānabhukti and Daṇḍabhukti, the loss of Gauḍa to Mahīpāla I (c. 980), until Rājendra Cola defeated Dharmapāla of Daṇḍabhukti (c. 1021).',
                  '自波罗夺取高达，伐弹摩那省与丹达省之伊尔达赐地，高达为摩诃波罗一世所复（约980年），至罗贞陀罗·朱罗败丹达省之达磨波罗（约1021年）止。'),
              reason='added (S151 C072 test, S157 D4 a)')
CHA = ADD('CHA', 'Chandra dynasty', '旃陀罗王朝', 900, 1050, 'BGD', 'enwiki;banglapedia;ei12_chandra', 'Chandra dynasty', 'Q5032034', ('Trailokyacandra', '三界月'),
          'the Buddhist Candra kingdom of Harikela, Vaṅga and Samataṭa, from Trailokyacandra, son of a vassal of the Harikela kings at Rohitagiri and the first independent king (c. 900), through Śrīcandra (c. 930–975), who set the capital at Vikramapura, campaigned in Kāmarūpa and endowed the Candrapura mathas (Paschimbhag plate), to Govindacandra of Vaṅgāladeśa, who fled before Rājendra Cola (c. 1023), and the fall of the line, probably after the invasion of the Kalachuri Karṇa (c. 1050). The enwiki article mixes this line with the Candras of Arakan (Waithali, P01590). ' + TIER('A', 'first contemporary record the copper plates of Śrīcandra (about a dozen, from c. 930) issued from Vikramapura.', '最早同时代记载为三界月之子吉祥月自毗伽罗摩补罗所颁铜版（约十二件，约930年起）。')[0],
          '诃利鸡罗、梵伽与三摩呾吒之佛教旃陀罗王国，自罗希多山诃利鸡罗诸王附庸之子、首位独立之王三界月（约900年）起，经吉祥月（约930—975年）——其定都毗伽罗摩补罗，征讨迦摩缕波，捐建旃陀罗补罗诸寺（帕希姆巴格铜版）——至于罗贞陀罗·朱罗前出奔之梵伽罗国瞿频陀月（约1023年），及此系之覆亡，疑在迦罗朱利之迦尔那入侵之后（约1050年）止。英文维基条目将此系与阿拉干之旃陀罗（韦沙里，P01590）混为一谈。' + TIER('A', '', '最早同时代记载为三界月之子吉祥月自毗伽罗摩补罗所颁铜版（约十二件，约930年起）。')[1],
          [P(900, 930, 'Reign of Trailokyacandra', '三界月时期',
             'From Trailokyacandra\'s independence (c. 900): the conquest of Samataṭa from his base near Devaparvata and his victory over a king of Gauḍa, until the accession of Śrīcandra (c. 930).',
             '自三界月独立（约900年）起：自提婆钵伐多附近之根据地征服三摩呾吒并胜高达之王，至吉祥月即位（约930年）止。'),
           P(930, 1050, 'From Śrīcandra', '自吉祥月起',
             'From Śrīcandra\'s accession (c. 930): the capital at Vikramapura, the Kāmarūpa campaign and the Candrapura mathas, Kalyāṇacandra and Laḍahacandra, the Cola raid on Govindacandra (c. 1023), until the end of the line (c. 1050).',
             '自吉祥月即位（约930年）起：都毗伽罗摩补罗，征讨迦摩缕波与旃陀罗补罗诸寺，吉祥月之子吉祥喜月与拉达诃月，朱罗袭击瞿频陀月（约1023年），至此系终结（约1050年）止。')],
          qual=('Bengal', '孟加拉'), reason='added (S151 C070, carried item)')
VRB = ADD('VRB', 'Varman dynasty', '跋摩王朝', 1070, 1150, 'BGD', 'enwiki;banglapedia', 'Varman dynasty (Bengal)', 'Q108241921', ('Jātavarman', '阇多跋摩'),
          'the Varman kingdom of south-eastern Bengal with its capital at Vikramapura, a Yādava house from Siṃhapura in Kaliṅga, from Jātavarman, son-in-law of the Kalachuri Karṇa, who carved out an independent position during the turmoil of Mahīpāla II\'s reign (c. 1070; Chowdhury), attacked Aṅga and Varendra and fought Kāmarūpa, through Harivarman (46 years, whose minister Bhaṭṭa Bhavadeva wrote the Bhuvaneśvara praśasti and who propitiated Rāmapāla) and Sāmalavarman, to Bhojavarman, overthrown by Vijayasena (c. 1150). ' + TIER('A', 'first contemporary record two Buddhist manuscripts copied in Harivarman\'s 19th and 39th years and the Bhuvaneśvara inscription of Bhaṭṭa Bhavadeva.', '最早同时代记载为诃利跋摩第十九与第三十九年所抄之两部佛经写本及跋吒·婆婆提婆之布巴内斯瓦尔铭文。')[0],
          '以毗伽罗摩补罗为都之东南孟加拉跋摩王国，出自羯陵伽僧伽补罗之雅度家族，自迦罗朱利迦尔那之婿阇多跋摩于摩诃波罗二世时之动乱中自立（约1070年；乔杜里）起——其攻鸯伽与伐楞陀罗并与迦摩缕波交战——经诃利跋摩（46年，其臣跋吒·婆婆提婆撰布巴内斯瓦尔颂铭，曾安抚罗摩波罗）与娑摩罗跋摩，至为毗阇耶犀那所推翻之菩阇跋摩（约1150年）止。' + TIER('A', '', '最早同时代记载为诃利跋摩第十九与第三十九年所抄之两部佛经写本及跋吒·婆婆提婆之布巴内斯瓦尔铭文。')[1],
          one(1070, 1150, 'Varman kings of Vikramapura', '毗伽罗摩补罗之跋摩诸王', 'Jātavarman\'s rise and his wars in Aṅga, Varendra and Kāmarūpa, Harivarman\'s long reign under Rāmapāla\'s shadow, Sāmalavarman\'s Vajrayoginī plate, until Vijayasena overthrew Bhojavarman (c. 1150).',
              '阇多跋摩之崛起及其在鸯伽、伐楞陀罗与迦摩缕波之战，诃利跋摩在罗摩波罗阴影下之长期统治，娑摩罗跋摩之金刚瑜伽女铜版，至毗阇耶犀那推翻菩阇跋摩（约1150年）止。'),
          qual=('Bengal', '孟加拉'), reason='added (S151 C097)')
DVB = ADD('DVB', 'Deva dynasty', '提婆王朝', 1200, 1294, 'BGD', 'enwiki;ei27_deva', 'Deva dynasty', 'Q4156330', ('Madhumathana (Madhusūdanadeva)', '摩杜摩他那（摩杜苏陀那提婆）'),
          'the Vaiṣṇava Deva kingdom of eastern Bengal (Comilla, Noakhali and Chittagong, later Vikramapura), from Madhumathana, son of the grāmaṇī Puruṣottama and the first independent king of the family (c. 1200, two reigns before Dāmodara), through Dāmodaradeva (1231–1243), "overlord of all kings" of the Mehar (1234), Sobharampur (1236) and Chittagong (1243) plates, to Daśarathadeva Arirāja-Danuja-Mādhava, who moved to Vikramapura and is the Danuj Rāy of Sonargaon allied with Balban (1281), and the last record of the house (c. 1294; S151 C098 test: a polity of its own after the Senas). ' + TIER('A', 'first contemporary record the Mehar plate of Dāmodaradeva, Śaka 1156 (1234).', '最早同时代记载为达摩陀罗提婆之梅哈尔铜版，塞种纪元1156年（1234年）。')[0],
          '东孟加拉（库米拉、诺阿卡利与吉大港，后及毗伽罗摩补罗）之毗湿奴派提婆王国，自村长补卢沙多摩之子、家族首位独立之王摩杜摩他那（约1200年，在达摩陀罗之前两代）起，经梅哈尔（1234年）、索巴兰布尔（1236年）与吉大港（1243年）铜版所称“诸王之主”达摩陀罗提婆（1231—1243年），至迁都毗伽罗摩补罗、即与巴尔班结盟之索纳尔冈之达努杰·罗伊（1281年）之达沙罗陀提婆，及此家族之末次记载（约1294年；S151 C098之检验：犀那之后自成一政权）止。' + TIER('A', '', '最早同时代记载为达摩陀罗提婆之梅哈尔铜版，塞种纪元1156年（1234年）。')[1],
          one(1200, 1294, 'Deva kings of eastern Bengal', '东孟加拉之提婆诸王', 'Madhumathana\'s independence, Dāmodaradeva\'s dated plates (1234–1243), Daśarathadeva\'s move to Vikramapura and his alliance with Balban (1281), until the last record (c. 1294).',
              '摩杜摩他那之独立，达摩陀罗提婆之有纪年铜版（1234—1243年），达沙罗陀提婆迁都毗伽罗摩补罗及其与巴尔班结盟（1281年），至末次记载（约1294年）止。'),
          qual=('Bengal', '孟加拉'), reason='added (S151 C098 test)')
ADD_IDS = [v for v in ADDS.values() if v]
BATCH = LEGACY + ADD_IDS

# ------------------------------------------------------------------ 4. re-phasing, measures and grades (§1a, §7b, rubric v2.1)
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
AGR = le('C', 'agrarian kingdom.', '农业王国。')
NOC = le('C', 'no campaigns of note recorded.', '无重要征战之记载。')
KG = le('C', 'hereditary kings with royal grants.', '有王家赐地之世袭国王。')
LEC = le('C', 'little recorded.', '记载甚少。')
GRA = le('C', 'Brahmanical grants and temples.', '婆罗门赐地与神庙。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p, ent='Cliopatria'):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: {ent} polygon {snap}, {a} thousand km². ' + POPN[0], f'面积：{ent} {snap}多边形，{a}千平方公里。' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Kingdom of Gauda (P00251)
G0 = 590 if A1 else 554
SPEC[GAU] = [
    X3(G0, 606, 'Jayanāga and the rise of Śaśāṅka', '阇耶那伽与设赏迦之崛起',
       f'From Jayanāga\'s kingdom at Karṇasuvarṇa (c. {G0}): his grant to Brahmins, Gauḍa\'s campaigns against Kāmarūpa, Śaśāṅka\'s service as a mahāsāmanta and his assumption of the imperial titles, until his war against Kannauj and Thānesar (606).',
       f'自阇耶那伽之羯罗拏苏伐剌那王国（约{G0}年）起：其赐地婆罗门，高达征讨迦摩缕波，设赏迦任大藩臣并自称帝号，至其攻曲女城与萨他泥湿伐罗之战（606年）止。',
       J(70, G0 + 5, 'Gauḍa and Rāḍha (western and northern Bengal)', '高达与罗茶（西孟加拉与北孟加拉）', 2.1),
       CC(AGR, le('C', 'campaigns against Kāmarūpa (Dubi plates).', '征讨迦摩缕波（杜比铜版）。'), le('C', 'Brahmin grants (Vappaghoshavata).', '赐地婆罗门（伐帕戈沙伐塔）。'), T_LE, KG, ORD)),
    X3(606, 636, 'Śaśāṅka\'s wars with Harsha', '设赏迦与戒日王之争',
       'From Śaśāṅka\'s war against the Maukharis and Pushyabhutis and the death of Rājyavardhana (606): his rule from Vaṅga to Kaliṅga with Koṅgoda as a province, gold coins and the Midnapur plates, the long war with Harsha and Bhāskaravarman, until his death (c. 636).',
       '自设赏迦攻穆克里与普西亚布蒂、曷逻阇伐弹那之死（606年）起：其辖自梵伽至羯陵伽并以恭御陀为一省，金币与米德纳普尔铜版，与戒日王及婆什迦罗跋摩之长期战争，至其去世（约636年）止。',
       G(90.6, 610, '602–611 CE (Gauda Kingdom)', 2.6),
       CC(g('B', 'Gold and silver dinars of Śaśāṅka.', '设赏迦之金银第纳尔。'), g('B', 'Campaign to Kannauj; held Harsha and Bhāskaravarman off for thirty years.', '远征曲女城；抵御戒日王与婆什迦罗跋摩三十年。'),
          g('B', 'Śaiva patronage, Brahmin settlement and the Gauḍa style of composition.', '湿婆派护持、婆罗门移居与高达文体。'), T_LE,
          g('B', 'Imperial titles over provinces such as Koṅgoda and Daṇḍabhukti.', '以帝号统辖恭御陀与丹达省等省。'), ORD))]
# --- Khadga dynasty (P00269)
SPEC[KHA] = [X3(625, 716, 'Khaḍga kings of Vaṅga and Samataṭa', '梵伽与三摩呾吒之佉陀伽诸王',
                'The whole polity: Khaḍgodyama\'s rise after the fall of Śaśāṅka\'s kingdom (c. 625), the conquest of Samataṭa, Devakhaḍga\'s Ashrafpur plates and Rājabhaṭa\'s patronage of the Buddhist saṅgha noted by Yijing, Balabhaṭa\'s palace at Devaparvata, until the last known king Udīrṇakhaḍga (c. 716).',
                '政权全期：设赏迦王国覆亡后佉陀伽优提摩崛起（约625年），征服三摩呾吒，提婆佉陀伽之阿什拉夫布尔铜版及义净所记罗阇跋吒护持僧团，婆罗跋吒之提婆钵伐多王宫，至末代可知之王优底尔那佉陀伽（约716年）止。',
                G(90.4, 680, '656–691 CE (Khadga Dynasty)', 2.3),
                CC(AGR, NOC, g('B', 'Buddhist patronage (Yijing\'s account of Rājabhaṭa).', '护持佛教（义净所记罗阇跋吒）。'), T_LE, le('C', 'kings without imperial titles.', '不称帝号之王。'), ORD))]
# --- Pala Empire (P00312)
SPEC[PAL] = [
    X3(750, 774, 'Reign of Gopāla I', '瞿波罗一世时期',
       'From the election of Gopāla by the chiefs after the "law of the fishes" (c. 750): the recognition of his authority over Gauḍa, Varendra and Vaṅga and parts of Magadha, until the accession of Dharmapāla (c. 774).',
       '自“鱼法”乱局之后诸首领推举瞿波罗（约750年）起：其于高达、伐楞陀罗、梵伽及部分摩揭陀之权威得到承认，至达摩波罗即位（约774年）止。',
       G(132.3, 760, '751–777 CE (Pala Empire)', 5.3),
       CC(g('B', 'The rich Bengal delta and its river trade.', '富庶之孟加拉三角洲及其河运贸易。'), le('C', 'consolidation without major wars recorded.', '巩固统治，无重大战争之记载。'), g('B', 'Buddhist patronage; Odantapurī ascribed to Gopāla.', '护持佛教；欧丹多补梨寺归于瞿波罗。'), T_LE,
          g('B', 'A king chosen by the chiefs who ended a period of anarchy.', '诸首领所推举、终结混乱之国王。'), ORD)),
    X3(774, 845, 'Dharmapāla and Devapāla', '达摩波罗与提婆波罗',
       'From Dharmapāla\'s accession (c. 774): the wars with Vatsarāja, Dhruva and Nāgabhaṭa II, the Kannauj durbar, Vikramaśilā and Somapura, Devapāla\'s campaigns in Utkala and Prāgjyotiṣa and his gifts to Nālandā, until his death (c. 845).',
       '自达摩波罗即位（约774年）起：与筏蹉罗阇、陀鲁婆及那伽跋吒二世之战，曲女城朝会，超戒寺与苏摩补罗寺，提婆波罗征讨乌荼与东光国及其捐赠那烂陀，至其去世（约845年）止。',
       G(483.8, 820, '814–824 CE (Pala Empire)', 14.5),
       CC(g('B', 'Bengal and Bihar under one rule; trade with the Abbasids and Śrīvijaya.', '孟加拉与比哈尔统一；与阿拔斯及室利佛逝通商。'), g('A', 'The leading power of northern India; Kannauj durbar with the northern kings.', '北印度之首强；曲女城朝会北方诸王。'),
          g('A', 'Vikramaśilā and Somapura founded; Nālandā endowed; the Pāla school of art.', '建超戒寺与苏摩补罗寺；捐赠那烂陀；波罗艺术流派。'), le('C', 'bronze casting of the Pāla school, ordinary otherwise.', '波罗流派之青铜铸造，余为一般。'),
          g('B', 'Imperial kingship with feudatory samantas and a chancery of copper plates.', '有藩臣与铜版文书之帝王政体。'), g('B', 'Royal patronage of Buddhist and Brahmanical institutions.', '王室兼护佛教与婆罗门机构。'))),
    X3(845, 977, 'Mahendrapāla to Vigrahapāla II', '摩诃因陀罗波罗至毗揭罗诃波罗二世',
       'From Mahendrapāla\'s accession (c. 845): Śūrapāla I\'s Mirzapur grant, the end of Dharmapāla\'s line, Nārāyaṇapāla\'s long reign and his defeat by Mihira Bhoja, Rājyapāla\'s works, the loss of Gauḍa to the Kambojas (c. 965), until the accession of Mahīpāla I (c. 977).',
       '自摩诃因陀罗波罗即位（约845年）起：输罗波罗一世之米尔扎布尔赐地，达摩波罗一系之终结，那罗延波罗之长期统治及其败于弥希罗·菩阇，罗阇波罗之营建，高达失于甘蒲阇人（约965年），至摩诃波罗一世即位（约977年）止。',
       G(334.7, 880, '860–899 CE (Pala Empire)', 11.5),
       CC(g('B', 'Bengal and Bihar; Abbasid coins at Pāla sites.', '孟加拉与比哈尔；波罗遗址出阿拔斯钱币。'), le('C', 'defeats by the Pratiharas, Chandelas and Kalachuris.', '败于普拉蒂哈拉、昌德拉与迦罗朱利。'), g('B', 'Nālandā and Vikramaśilā continue under royal patronage.', '那烂陀与超戒寺在王室护持下延续。'), T_LE,
          le('C', 'weaker kings; Harikela and Gauḍa break away.', '王权转弱；诃利鸡罗与高达分离。'), ORD)),
    X3(977, 1072, 'Mahīpāla I to Śūrapāla II', '摩诃波罗一世至输罗波罗二世',
       'From Mahīpāla I\'s accession (c. 977): the recovery of Gauḍa and northern Bengal, Rājendra Cola\'s raid (1021–1023), the wars and peace with the Kalachuri Karṇa mediated by Atiśa, the Kaivarta revolt that killed Mahīpāla II, until Rāmapāla came to the throne (c. 1072).',
       '自摩诃波罗一世即位（约977年）起：收复高达与北孟加拉，罗贞陀罗·朱罗之袭击（1021—1023年），与迦罗朱利迦尔那之战争及由阿底峡斡旋之和约，杀摩诃波罗二世之卡伊瓦尔塔起事，至罗摩波罗即位（约1072年）止。',
       G(249.0, 1030, '1000–1055 CE (Pala Empire)', 8.7),
       CC(g('B', 'Bengal and Bihar recovered; cowrie and silver currency.', '收复孟加拉与比哈尔；贝币与银币。'), g('B', 'Mahīpāla\'s reconquest; wars with Cholas and Kalachuris.', '摩诃波罗之收复；与朱罗及迦罗朱利交战。'),
          g('A', 'Vikramaśilā at its height; Atiśa goes to Tibet; Pāla art.', '超戒寺鼎盛；阿底峡赴吐蕃；波罗艺术。'), T_LE,
          g('B', 'Restored royal authority over the samantas until 1070.', '1070年前恢复对诸藩臣之王权。'), ORD)),
    X3(1072, 1126, 'Reign of Rāmapāla', '罗摩波罗时期',
       'From Rāmapāla\'s accession in Magadha (c. 1072): the recovery of Varendra from Bhīma with the help of the samantas, the new capital at Rāmāvatī, the subjection of Kāmarūpa and the Varman king, the war with the Gaṅgas, until his death (c. 1126).',
       '自罗摩波罗于摩揭陀即位（约1072年）起：借诸藩臣之力自毗摩手中收复伐楞陀罗，新都罗摩伐底，臣服迦摩缕波与跋摩王，与恒伽之战，至其去世（约1126年）止。',
       G(92.2, 1100, '1085–1110 CE (Pala Empire)', 3.7),
       CC(g('B', 'Tax reductions and new cultivation (Rāmacarita).', '减税与垦殖（《罗摩传》）。'), g('B', 'Recovery of Varendra; Kāmarūpa subdued.', '收复伐楞陀罗；征服迦摩缕波。'), g('B', 'Sandhyākara Nandī\'s Rāmacarita.', '僧陀耶迦罗·难提之《罗摩传》。'), T_LE,
          le('C', 'dependent on the samantas who restored him.', '仰赖助其复位之诸藩臣。'), ORD)),
    X3(1126, 1161, 'Kumārapāla to Madanapāla', '鸠摩罗波罗至摩陀那波罗',
       'From Kumārapāla\'s accession (c. 1126): Vaidyadeva\'s war in Kāmarūpa and his independence, Gopāla IV under the regency of Madanapāla, the Varmans\' independence and the Gaṅga wars, until Madanapāla was defeated by Vijayasena (c. 1161).',
       '自鸠摩罗波罗即位（约1126年）起：毗底耶提婆之迦摩缕波之战及其自立，摄政摩陀那波罗下之瞿波罗四世，跋摩独立与恒伽之战，至摩陀那波罗为毗阇耶犀那所败（约1161年）止。',
       G(106.9, 1140, '1111–1146 CE (Pala Empire)', 4.3),
       CC(AGR, le('C', 'losses to the Gaṅgas and the Senas.', '败于恒伽与犀那。'), g('B', 'Buddhist monasteries still endowed.', '佛寺仍获捐赠。'), T_LE, le('C', 'provinces lost to feudatories.', '诸省失于藩臣。'), ORD))]
# --- Somavamshi dynasty (P00357)
S0, S1 = (882, 922) if A3 else (935, 970)
SPEC[SOM] = [
    X3(S0, S1, 'Reign of Janamejaya I', '阇那弭阇耶一世时期',
       f'From Janamejaya I Mahābhavagupta (c. {S0}): the lord of Kosala moving between victorious camps, his daughter on the Bhauma-Kara throne, his grants from Kaṭaka in his 31st year, until the accession of Yayāti I (c. {S1}).',
       f'自阇那弭阇耶一世摩诃婆婆笈多（约{S0}年）起：憍萨罗之主辗转于诸胜利军营，其女登鲍玛-卡拉王位，第三十一年自克塔克颁赐，至耶耶底一世即位（约{S1}年）止。',
       J(60, S0 + 20, 'western Odisha (eastern Dakṣiṇa Kosala)', '奥里萨西部（南憍萨罗东部）', 1.5),
       CC(AGR, le('C', 'wars against Bhañja rebels and the Bhauma-Karas.', '征讨般阇叛臣与鲍玛-卡拉。'), GRA, T_LE, KG, ORD)),
    X3(S1, 1021, 'Yayāti I to Nahuṣa', '耶耶底一世至那呼沙',
       f'From Yayāti I\'s accession (c. {S1}): the capital at Yayātinagara and later Guhadevapāṭaka, the conquest of the Bhauma-Kara lands, the new temple at Puri, Bhīmaratha, Dharmaratha and Nahuṣa, until the Chola invasion and the election of Yayāti II (1021).',
       f'自耶耶底一世即位（约{S1}年）起：都耶耶底城，后都古诃提婆巴塔卡，征服鲍玛-卡拉之地，普里新庙，毗摩罗陀、达磨罗陀与那呼沙，至朱罗入侵与耶耶底二世之受推举（1021年）止。',
       J(115, 990, 'Kosala and Utkala', '憍萨罗与乌荼', 3.5),
       CC(AGR, g('B', 'Conquest of the Bhauma-Kara kingdom.', '征服鲍玛-卡拉王国。'), g('B', 'Yayāti I\'s Puri temple; the Somavaṃśī temple style.', '耶耶底一世之普里神庙；苏摩王朝神庙风格。'), T_LE, KG, ORD)),
    X3(1021, 1110, 'Yayāti II to Karṇadeva', '耶耶底二世至迦尔那提婆',
       'From the election of Yayāti II Caṇḍihara by the ministers after the Chola invasion (1021): Kosala, Utkala and Kaliṅga reunited, Uddyotakesarī, the Brahmeśvara and Liṅgarāja temples at Bhubaneswar, the losses to the Kalachuris of Ratnapura and the Gaṅgas, until Karṇadeva\'s fall (c. 1110).',
       '自朱罗入侵后诸大臣推举耶耶底二世旃底诃罗（1021年）起：憍萨罗、乌荼与羯陵伽重归统一，郁提耶多吉湿里，布巴内斯瓦尔之梵天自在天庙与林伽罗阇庙，失地于罗多那补罗之迦罗朱利与恒伽，至迦尔那提婆覆亡（约1110年）止。',
       J(88, 1050, 'Kosala, Utkala and Kaliṅga, reduced at the end to the coast', '憍萨罗、乌荼与羯陵伽，末期缩至海滨', 2.6),
       CC(g('B', 'Coastal Odisha and Kosala united; temple economy.', '奥里萨沿海与憍萨罗统一；神庙经济。'), le('C', 'losses to the Kalachuris and Gaṅgas.', '失地于迦罗朱利与恒伽。'),
          g('A', 'The Liṅgarāja and Brahmeśvara temples, the mature Kaliṅga style.', '林伽罗阇庙与梵天自在天庙，成熟之羯陵伽风格。'), le('C', 'temple masonry within the regional norm.', '神庙石作属本地区一般水平。'), KG, ORD))]
# --- Sena dynasty (P00488)
E0 = 1095 if A2 else 1070
SPEC[SEN] = [
    X3(E0, 1159, 'Hemantasena and Vijayasena' if A2 else 'Sāmantasena to Vijayasena', '诃曼多犀那与毗阇耶犀那' if A2 else '萨曼多犀那至毗阇耶犀那',
       f'From c. {E0}: ' + ('Hemantasena\'s royal style, ' if A2 else 'Sāmantasena\'s settlement in Rāḍha as a Pāla sāmanta, Hemantasena\'s royal style (c. 1095), ') + 'Vijayasena\'s independent position in Rāḍha, his victories over Nānyadeva, the Varmans and the Pālas and his capitals at Vijayapurī and Vikramapura, until his death (c. 1159).',
       f'自约{E0}年起：' + ('诃曼多犀那称王，' if A2 else '萨曼多犀那以波罗藩臣之身定居罗茶，诃曼多犀那称王（约1095年），') + '毗阇耶犀那于罗茶之独立地位，其胜那尼耶提婆、跋摩与波罗，都毗阇耶补利与毗伽罗摩补罗，至其去世（约1159年）止。',
       J(150, 1140, 'Rāḍha, Vaṅga and part of Varendra', '罗茶、梵伽与部分伐楞陀罗', 5.2),
       CC(AGR, g('B', 'Vijayasena\'s conquests of the Varmans, the Pālas and Mithilā.', '毗阇耶犀那征服跋摩、波罗与弥提罗。'), g('B', 'Śrīharṣa\'s Vijayapraśasti; the Deopara praśasti.', '室利曷利沙之《胜利颂》；德奥帕拉颂铭。'), T_LE,
          g('B', 'Imperial titles and two capitals.', '帝号与两都。'), ORD)),
    X3(1159, 1204, 'Ballālasena and Lakṣmaṇasena', '婆罗罗犀那与罗乞什摩那犀那',
       'From Ballālasena\'s accession (c. 1159): the conquest of Gauḍa and the whole of Bengal, the Dānasāgara and Adbhutasāgara, Kulinism, Lakṣmaṇasena\'s campaigns and the poets Jayadeva and Dhoyī at his court, until Bakhtiyār Khaljī took Navadvīpa (1204).',
       '自婆罗罗犀那即位（约1159年）起：征服高达与全孟加拉，《施海》与《奇海》，库林制度，罗乞什摩那犀那之征伐及宫廷诗人胜天与陀伊，至巴赫蒂亚尔·卡尔吉攻取那婆提波（1204年）止。',
       G(254.3, 1165, '1152–1168 CE (Sena Dynasty)', 9.0),
       CC(g('B', 'All Bengal; cowrie and silver purāṇa currency.', '全孟加拉；贝币与银币。'), g('B', 'Campaigns to Kaliṅga and towards Varanasi.', '征伐羯陵伽并进向瓦拉纳西。'),
          g('A', 'Jayadeva\'s Gītagovinda and Ballālasena\'s treatises at court.', '宫廷之胜天《牧童歌》与婆罗罗犀那之论著。'), T_LE, g('B', 'Imperial kingship over all Bengal.', '统治全孟加拉之帝王政体。'), le('C', 'Kulinism reshaping caste ranks.', '库林制度重塑种姓等级。'))),
    X3(1204, 1230, 'Sena rule in east Bengal', '犀那于东孟加拉之统治',
       'From the loss of Navadvīpa (1204): Lakṣmaṇasena\'s retreat to Vikramapura, Viśvarūpasena and Keśavasena with their victories claimed over the "Garga-Yavanas", until the last records (c. 1230).',
       '自失那婆提波（1204年）起：罗乞什摩那犀那退守毗伽罗摩补罗，毗湿婆卢波犀那与吉湿婆犀那自称胜“伽尔伽-耶槃那”，至末次记载（约1230年）止。',
       J(80, 1215, 'Vaṅga and Samataṭa (east Bengal)', '梵伽与三摩呾吒（东孟加拉）', 2.6),
       CC(AGR, le('C', 'river warfare against Lakhnauti.', '对拉赫纳乌提之河上作战。'), g('B', 'Sanskrit grants and court literature continue.', '梵语赐地与宫廷文学延续。'), T_LE, KG, ORD))]
# --- Pithipatis of Magadha (P00512)
SPEC[PIT] = [
    X3(1120, 1200, 'Devarakṣita to Devasthira', '天护至提婆悉提罗',
       'From Vallabharāja\'s seizure of Bodh Gaya and his conversion as Devarakṣita (c. 1120): the peace with the Pālas, the Gāhaḍavāla alliance through Kumāradevī, Malladeva\'s raid, Deśarāja and Devasthira, until the accession of Buddhasena (c. 1200).',
       '自伐罗婆罗阇取菩提伽耶并皈依为天护（约1120年）起：与波罗媾和，经鸠摩罗提毗与伽哈达瓦拉结盟，摩罗提婆之袭击，提奢罗阇与提婆悉提罗，至佛陀犀那即位（约1200年）止。',
       J(16, 1150, 'Gaya and southern Magadha', '伽耶与南摩揭陀', 0.62),
       CC(AGR, NOC, g('B', 'Patrons of Bodh Gaya and the Sinhalese monks.', '菩提伽耶与僧伽罗僧之护持者。'), T_LE, le('C', 'small Buddhist principality under Pāla nominal overlordship.', '名义奉波罗之小佛教公国。'), ORD)),
    X3(1200, 1290, 'Buddhasena and his successors', '佛陀犀那及其后继者',
       'From Buddhasena\'s accession (c. 1200): the Turkic raids on Magadha, Buddhasena\'s retreat to the forest during Dharmasvāmin\'s visit (1234–1235), grants to the Mahābodhi, Pūrṇabhadra and Jayasena, until the last known kings (c. 1290).',
       '自佛陀犀那即位（约1200年）起：突厥人袭扰摩揭陀，法主来访时（1234—1235年）佛陀犀那退入森林，捐赠摩诃菩提寺，补尔那跋陀罗与阇耶犀那，至末代可知诸王（约1290年）止。',
       J(12, 1240, 'Gaya and parts of Munger', '伽耶与部分蒙格埃尔', 0.5),
       CC(AGR, le('D', 'took to the forest before Turkic raiders.', '于突厥袭掠前退入森林。'), le('C', 'patronage of the Mahābodhi and Nālandā monks.', '护持摩诃菩提寺与那烂陀僧众。'), T_LE, le('C', 'fealty to the Turks at times.', '时向突厥人效忠。'), ORD))]

PH = {}
for pid in LEGACY:
    PH[pid] = d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {}
ADDSPEC[VAN] = [(J(62, 560, 'Vaṅga, Vardhamānabhukti and the Faridpur area', '梵伽、伐弹摩那省与法里德布尔一带', 1.9),
                 CC(g('B', 'Gold coins of Samācāradeva; sale of land by copper charter.', '娑摩遮罗提婆之金币；以铜版买卖土地。'), le('C', 'driven back by Īśānavarman and Jīvitagupta.', '为伊奢那跋摩与耆毗多笈多所逐。'), le('C', 'Sanskrit charters in the Gupta manner.', '笈多式梵语文书。'), T_LE,
                    g('B', 'Provinces, districts and vīthīs with officials (Faridpur plates).', '省、县与街区设官（法里德布尔铜版）。'), ORD))]
ADDSPEC[SHA] = [(J(70, 550, 'Dakṣiṇa Kosala (Raipur–Bilaspur) with Kalahandi', '南憍萨罗（赖布尔—比拉斯布尔）及卡拉汉迪', 1.1),
                 CC(g('B', 'Gold coins of Prasanna found over a wide area.', '钵罗散那之金币广布。'), NOC, g('B', 'Vaiṣṇava patronage (parama-bhāgavata).', '护持毗湿奴派（至尊薄伽梵信徒）。'), T_LE, KG, ORD))]
ADDSPEC[PDK] = [(J(80, 660, 'Dakṣiṇa Kosala, for a time Utkala', '南憍萨罗，一度兼领乌荼', 1.3),
                 CC(AGR, g('B', 'Tīvaradeva\'s overlordship of Kosala and Utkala.', '底婆罗提婆统辖憍萨罗与乌荼。'), GRA, T_LE, KG, ORD)),
                (J(75, 730, 'Dakṣiṇa Kosala', '南憍萨罗', 1.25),
                 CC(AGR, NOC, g('B', 'The brick Lakṣmaṇa temple at Sirpur; Buddhist monasteries.', '锡尔布尔砖砌罗什曼那神庙；佛寺。'), le('C', 'fine brick temple building, otherwise ordinary.', '精良之砖砌神庙，余为一般。'), KG, ORD))]
ADDSPEC[MEK] = [(J(42, 590, 'Mekala (Mandla, Shahdol, Bilaspur)', '梅卡拉（曼德拉、沙赫多尔、比拉斯布尔）', 0.52),
                 CC(AGR, NOC, le('C', 'Śaiva grants.', '湿婆派赐地。'), T_LE, KG, ORD))]
ADDSPEC[NAL] = [(J(50, 500, 'Bastar and Koraput, for a time Vidarbha', '巴斯塔尔与科拉布特，一度兼有维达巴', 0.6),
                 CC(le('C', 'gold coins of the Nala kings.', '那罗诸王之金币。'), le('C', 'won and lost Nandivardhana and Puṣkarī.', '南提伐弹那与布什卡里之得失。'), LEC, T_LE, KG, ORD))]
if A5:
    ADDSPEC[MAT] = [(J(25, 430, 'south Kaliṅga between the Ganjam rivers and the Godāvarī', '甘贾姆诸河与戈达瓦里河间之南羯陵伽', 0.7),
                     CC(AGR, le('C', 'rivalry with the Vāsiṣṭhas and Pitṛbhaktas.', '与婆悉吒及毕特里跋克塔争衡。'), GRA, T_LE, KG, ORD))]
    ADDSPEC[PTB] = [(J(22, 470, 'central Kaliṅga (Srikakulam and south Ganjam)', '中羯陵伽（斯里卡古拉姆与南甘贾姆）', 0.65),
                     CC(AGR, le('C', 'Umavarman\'s capture of Siṃhapura.', '乌摩跋摩攻取僧伽补罗。'), GRA, T_LE, KG, ORD))]
ADDSPEC[SHL] = [(J(31, 680, 'Koṅgoda (Ganjam, Khurda and Puri)', '恭御陀（甘贾姆、库尔达与普里）', 0.95),
                 CC(g('B', 'Coastal trade in cowries and pearls (Xuanzang).', '以贝与珍珠交易之海滨贸易（玄奘）。'), g('B', 'Strong cities and brave soldiers ruling by force (Xuanzang).', '城坚兵勇，以力服邻（玄奘）。'),
                    g('B', 'Horse sacrifices; the Paraśurāmeśvara temple at Bhubaneswar.', '马祭；布巴内斯瓦尔之波罗输罗摩自在天庙。'), T_LE, KG, ORD))]
ADDSPEC[BKR] = [(J(65, BKS + 50, 'coastal Odisha and Midnapore', '奥里萨沿海与米德纳普尔', 1.95),
                 CC(g('B', 'Toṣala with feudatory maṇḍalas and coastal trade.', '有藩属曼荼罗与海滨贸易之托沙罗。'), le('C', 'invaded by the Pālas and Rāṣṭrakūṭas.', '为波罗与罗湿陀罗拘陀所侵。'),
                    g('B', 'Ratnagiri, Lalitagiri and Udayagiri monasteries; Vajrayāna.', '拉特纳吉里、拉利塔吉里与乌达耶吉里诸寺；金刚乘。'), T_LE, g('B', 'Maṇḍalas, viṣayas and own era in the records.', '曼荼罗、县制及本朝纪元。'), ORD)),
                (J(45, BKM + 40, 'coastal Odisha, reduced by feudatories', '奥里萨沿海，为藩属所削', 1.4),
                 CC(AGR, NOC, g('B', 'Early Kaliṅga temples; the Hirapur yoginī temple.', '早期羯陵伽神庙；希拉布尔瑜伽女神庙。'), T_LE, le('C', 'disputed succession of queens.', '女王继承之争。'), ORD))]
ADDSPEC[DVS] = [(J(36, 760, 'Samataṭa (Comilla and Noakhali)', '三摩呾吒（库米拉与诺阿卡利）', 1.05),
                 CC(g('B', 'Over 500 gold, silver and copper coins at Mainamati.', '迈纳马蒂出金银铜币五百余枚。'), NOC, g('B', 'The Śālban and Ānanda vihāras.', '沙尔班寺与阿难陀寺。'), T_LE, KG, ORD))]
if A4:
    ADDSPEC[KMB] = [(J(50, 990, 'Gauḍa, Rāḍha and Daṇḍabhukti, then Daṇḍabhukti alone', '高达、罗茶与丹达省，后仅余丹达省', 1.6),
                     CC(AGR, le('C', 'lost Gauḍa to Mahīpāla I; defeated by Rājendra Cola.', '高达为摩诃波罗一世所夺；败于罗贞陀罗·朱罗。'), le('C', 'a Śiva temple (Dinajpur pillar).', '湿婆神庙（迪纳杰布尔石柱）。'), T_LE, KG, ORD))]
ADDSPEC[CHA] = [(G(77.2, 915, '900–946 CE (Chandra Dynasty)', 2.3),
                 CC(AGR, le('C', 'conquest of Samataṭa.', '征服三摩呾吒。'), le('C', 'Buddhist kings (eulogies in later plates).', '佛教诸王（后世铜版之颂辞）。'), T_LE, KG, ORD)),
                (G(76.4, 990, '947–1045 CE (Chandra Dynasty)', 2.4),
                 CC(g('B', 'Maritime trade with Southeast Asia; Sylhet settlement.', '与东南亚海上贸易；锡尔赫特拓殖。'), g('B', 'Śrīcandra\'s campaign in Kāmarūpa.', '吉祥月征讨迦摩缕波。'),
                    g('B', 'The Candrapura mathas and Buddhist bronzes.', '旃陀罗补罗诸寺与佛教青铜像。'), T_LE, g('B', 'Imperial titles; Vikramapura capital.', '帝号；都毗伽罗摩补罗。'), ORD))]
ADDSPEC[VRB] = [(J(40, 1110, 'south-eastern Bengal (Vikramapura)', '东南孟加拉（毗伽罗摩补罗）', 1.5),
                 CC(AGR, le('C', 'Jātavarman\'s raids; tribute to Rāmapāla.', '阇多跋摩之袭掠；向罗摩波罗纳贡。'), g('B', 'Bhaṭṭa Bhavadeva\'s learning and Buddhist manuscripts.', '跋吒·婆婆提婆之学问与佛经写本。'), T_LE, KG, ORD))]
ADDSPEC[DVB] = [(J(30, 1240, 'Comilla, Noakhali and Chittagong, later Vikramapura', '库米拉、诺阿卡利与吉大港，后及毗伽罗摩补罗', 1.1),
                 CC(AGR, le('C', 'claimed victories over neighbouring kings.', '自称胜邻邦诸王。'), le('C', 'Vaiṣṇava grants.', '毗湿奴派赐地。'), T_LE, KG, ORD))]

def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; dates disputed throughout)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='disputed', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp if s != '' else 'unknown',
             end_precision=ep if e != '' else 'unknown', is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S157)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
FL = dict(sp='floruit', ep='')
MAHA, MAD, RAJA, KING, MADF, QREG = 'title.maharaja', 'title.maharajadhiraja', 'title.raja', 'title.king', 'title.maharajadhiraja_f', 'title.queen_regent'

# Kingdom of Gauda
LG = ('enwiki "Kingdom of Gauda", "Shashanka"; Sircar (EI 32)', '英文维基“高达王国”“设赏迦”；瑟卡尔（《印度碑铭集》第32卷）')
if A1:
    R(GAU, 'R004631', 'Jayanāga', '阇耶那伽', 590, 600, MAD, lst=LG, x_en='Vappaghoshavata grant from Karṇasuvarṇa, end of the 6th century (Sircar); enwiki gives 554–593', x_zh='自羯罗拏苏伐剌那颁伐帕戈沙伐塔赐地，六世纪末（瑟卡尔）；英文维基作554—593年', alt_en='Jayanaga', alt_zh='阇耶那迦')
    R(GAU, 'R004632', 'Śaśāṅka', '设赏迦', 600, 636, MAD, lst=LG, x_en='mahāsāmanta (Rohtasgarh seal), Mahārājādhirāja by 605; enwiki infobox 593–636', x_zh='大藩臣（罗塔斯加尔印），605年前称王中之王；英文维基信息框作593—636年', alt_en='Shashanka', alt_zh='设赏伽')
else:
    R(GAU, 'R004631', 'Jayanāga', '阇耶那伽', 554, 593, MAD, lst=LG, x_en='Vappaghoshavata grant from Karṇasuvarṇa (Sircar: end of the 6th century)', x_zh='自羯罗拏苏伐剌那颁伐帕戈沙伐塔赐地（瑟卡尔：六世纪末）', alt_en='Jayanaga', alt_zh='阇耶那迦')
    R(GAU, 'R004632', 'Śaśāṅka', '设赏迦', 593, 636, MAD, lst=LG, x_en='mahāsāmanta (Rohtasgarh seal), Mahārājādhirāja by 605', x_zh='大藩臣（罗塔斯加尔印），605年前称王中之王', alt_en='Shashanka', alt_zh='设赏伽')
R(GAU, 'R004633', 'Mānava', '摩那婆', 636, 636, MAD, lst=LG, x_en='son of Śaśāṅka; reigned eight months', x_zh='设赏迦之子；在位八个月', alt_en='Manava', alt_zh='摩那瓦')
# Khadga dynasty
LK = ('enwiki "Khadga dynasty"; Banglapedia', '英文维基“佉陀伽王朝”；孟加拉百科')
for rid, en, zh, s, e, xe, xz, ae in [('R004865', 'Khaḍgodyama', '佉陀伽优提摩', 625, 640, 'father of Jātakhaḍga', '阇多佉陀伽之父', 'Khadgodyama'),
                                    ('R004866', 'Jātakhaḍga', '阇多佉陀伽', 640, 658, 'father of Devakhaḍga', '提婆佉陀伽之父', 'Jatakhadga'),
                                    ('R004867', 'Devakhaḍga', '提婆佉陀伽', 658, 673, 'Ashrafpur plates; queen Prabhāvatī', '阿什拉夫布尔铜版；王后钵罗婆伐底', 'Devakhadga'),
                                    ('R004868', 'Rājabhaṭa', '罗阇跋吒', 673, 707, 'son of Devakhaḍga; the king of Samataṭa in Yijing\'s account', '提婆佉陀伽之子；义净所记三摩呾吒王', 'Rajabhatta'),
                                    ('R004869', 'Balabhaṭa', '婆罗跋吒', 707, 716, 'son of Devakhaḍga; Mainamati plate issued from Devaparvata', '提婆佉陀伽之子；自提婆钵伐多颁迈纳马蒂铜版', 'Balabhatta')]:
    R(KHA, rid, en, zh, s, e, RAJA, lst=LK, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
R(KHA, 'R004870', 'Udīrṇakhaḍga', '优底尔那佉陀伽', '', 716, RAJA, lst=LK, x_en='last known king; reign not dated', x_zh='末代可知之王；在位年不详', alt_en='Udirnakhadga', alt_zh='优底尔那佉陀伽')
# Pala Empire (D. K. Ganguly 1994; Sircar 1975–76 in notes)
LP = ('enwiki "Pala Empire" (chronology table: D. K. Ganguly 1994)', '英文维基“波罗王朝”（年表：D. K. 甘古利1994年）')
PL = [('R005645', 'Gopāla I', '瞿波罗一世', 750, 774, 'elected by the chiefs (Khalimpur plate); Sircar 750–775', '为诸首领所推举（卡里姆普尔铜版）；瑟卡尔作750—775年', 'Gopala I'),
      ('R005646', 'Dharmapāla', '达摩波罗', 774, 806, 'Kannauj durbar; founder of Vikramaśilā; Sircar 775–812', '曲女城朝会；超戒寺之建立者；瑟卡尔作775—812年', 'Dharmapala'),
      ('R005647', 'Devapāla', '提婆波罗', 806, 845, 'campaigns in Utkala and Prāgjyotiṣa; Sircar 812–850', '征讨乌荼与东光国；瑟卡尔作812—850年', 'Devapala'),
      ('R005648', 'Mahendrapāla', '摩诃因陀罗波罗', 845, 860, 'known from the Jagjivanpur plate', '见于贾吉万布尔铜版', 'Mahendrapala'),
      ('R005649', 'Śūrapāla I', '输罗波罗一世', 860, 872, 'brother of Mahendrapāla; Mirzapur plate; Sircar 850–858', '摩诃因陀罗波罗之弟；米尔扎布尔铜版；瑟卡尔作850—858年', 'Shurapala I'),
      ('R005650', 'Gopāla II', '瞿波罗二世', 872, 872, 'son of Śūrapāla I; reign not dated (plate published 2009)', '输罗波罗一世之子；在位年不详（铜版2009年刊布）', 'Gopala II'),
      ('R005651', 'Vigrahapāla I', '毗揭罗诃波罗一世', 872, 873, 'grandson of Vākpāla; abdicated as an ascetic; Sircar 858–860', '婆迦波罗之孙；退位修行；瑟卡尔作858—860年', 'Vigrahapala I'),
      ('R005652', 'Nārāyaṇapāla', '那罗延波罗', 873, 927, 'reigned 54 years; defeated by Mihira Bhoja; Sircar 860–917', '在位54年；败于弥希罗·菩阇；瑟卡尔作860—917年', 'Narayanapala'),
      ('R005653', 'Rājyapāla', '罗阇波罗', 927, 959, 'at least 32 years; Sircar 917–952', '至少32年；瑟卡尔作917—952年', 'Rajyapala'),
      ('R005654', 'Gopāla III', '瞿波罗三世', 959, 976, 'Bhagalpur grant in Puṇḍravardhana; Sircar 952–972', '于奔那伐弹那颁巴加尔布尔赐地；瑟卡尔作952—972年', 'Gopala III'),
      ('R005655', 'Vigrahapāla II', '毗揭罗诃波罗二世', 976, 977, 'Chandela and Kalachuri invasions; Sircar 972–977', '昌德拉与迦罗朱利入侵；瑟卡尔作972—977年', 'Vigrahapala II'),
      ('R005656', 'Mahīpāla I', '摩诃波罗一世', 977, 1027, 'recovered Gauḍa; Rājendra Cola\'s raid; Sircar 977–1027', '收复高达；罗贞陀罗·朱罗袭击；瑟卡尔作977—1027年', 'Mahipala I'),
      ('R005657', 'Nayapāla', '那耶波罗', 1027, 1043, 'war and peace with the Kalachuri Karṇa', '与迦罗朱利迦尔那之战与和', 'Nayapala'),
      ('R005658', 'Vigrahapāla III', '毗揭罗诃波罗三世', 1043, 1070, 'married Karṇa\'s daughter Yauvanaśrī', '娶迦尔那之女青春吉祥', 'Vigrahapala III'),
      ('R005659', 'Mahīpāla II', '摩诃波罗二世', 1070, 1071, 'killed by the Kaivarta Divya', '为卡伊瓦尔塔人迪毗耶所杀', 'Mahipala II'),
      ('R005660', 'Śūrapāla II', '输罗波罗二世', 1071, 1072, 'escaped to Magadha; short reign', '逃往摩揭陀；在位短暂', 'Shurapala II'),
      ('R005661', 'Rāmapāla', '罗摩波罗', 1072, 1126, 'recovered Varendra; capital Rāmāvatī; Sircar 1072–1126', '收复伐楞陀罗；都罗摩伐底；瑟卡尔作1072—1126年', 'Ramapala'),
      ('R005662', 'Kumārapāla', '鸠摩罗波罗', 1126, 1128, 'Vaidyadeva his minister in Kāmarūpa', '其臣毗底耶提婆在迦摩缕波', 'Kumarapala'),
      ('R005663', 'Gopāla IV', '瞿波罗四世', 1128, 1143, 'a child under his uncle Madanapāla\'s regency (Rajibpur plate)', '幼主，其叔摩陀那波罗摄政（拉吉布尔铜版）', 'Gopala IV'),
      ('R005664', 'Madanapāla', '摩陀那波罗', 1143, 1161, 'defeated by Vijayasena', '为毗阇耶犀那所败', 'Madanapala')]
for rid, en, zh, s, e, xe, xz, ae in PL:
    R(PAL, rid, en, zh, s, e, MAD, lst=LP, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Somavamshi dynasty (Panigrahi; Sircar under D3 b)
LS = ('enwiki "Somavamshi dynasty" (Panigrahi)', '英文维基“苏摩王朝”（帕尼格拉希）')
LSB = ('enwiki "Somavamshi dynasty"; Sircar (EI 29) for the early kings', '英文维基“苏摩王朝”；早期诸王依瑟卡尔（《印度碑铭集》第29卷）')
SOMR = [('R006569', 'Janamejaya I', '阇那弭阇耶一世', (882, 922), (935, 970), 'Mahābhavagupta I; lord of Kosala', '摩诃婆婆笈多一世；憍萨罗之主', 'Mahabhavagupta I', '摩诃婆婆笈多一世'),
        ('R006570', 'Yayāti I', '耶耶底一世', (922, 955), (970, 1000), 'Mahāśivagupta I; Yayātinagara', '摩诃湿婆笈多一世；耶耶底城', 'Mahashivagupta I', '摩诃湿婆笈多一世'),
        ('R006571', 'Bhīmaratha', '毗摩罗陀', (955, 980), (1000, 1010), 'Mahābhavagupta II', '摩诃婆婆笈多二世', 'Mahabhavagupta II', '摩诃婆婆笈多二世'),
        ('R006572', 'Dharmaratha', '达摩罗陀', (980, 1005), (1010, 1015), 'Mahāśivagupta II; died without an heir', '摩诃湿婆笈多二世；无嗣而终', 'Mahashivagupta II', '摩诃湿婆笈多二世'),
        ('R006573', 'Nahuṣa', '那呼沙', (1005, 1021), (1015, 1021), 'Mahābhavagupta III; brother of Dharmaratha', '摩诃婆婆笈多三世；达摩罗陀之弟', 'Mahabhavagupta III', '摩诃婆婆笈多三世'),
        ('R006574', 'Yayāti II', '耶耶底二世', (1021, 1040), (1021, 1040), 'Caṇḍihara Mahāśivagupta III; made king by the ministers', '旃底诃罗·摩诃湿婆笈多三世；为诸大臣所立', 'Chandihara', '旃底诃罗'),
        ('R006575', 'Uddyotakesarī', '郁提耶多吉湿里', (1040, 1065), (1040, 1065), 'Mahābhavagupta IV; Brahmeśvara temple', '摩诃婆婆笈多四世；梵天自在天庙', 'Mahabhavagupta IV', '摩诃婆婆笈多四世'),
        ('R006576', 'Janamejaya II', '阇那弭阇耶二世', (1065, 1085), (1065, 1085), 'Mahāśivagupta IV; Liṅgarāja temple completed', '摩诃湿婆笈多四世；林伽罗阇庙落成', 'Mahashivagupta IV', '摩诃湿婆笈多四世'),
        ('R006577', 'Purañjaya', '补罗阇耶', (1085, 1100), (1085, 1100), 'Mahābhavagupta V', '摩诃婆婆笈多五世', 'Mahabhavagupta V', '摩诃婆婆笈多五世'),
        ('R006578', 'Karṇadeva', '迦尔那提婆', (1100, 1110), (1100, 1110), 'Mahāśivagupta V; confined to the coast and conquered by Anantavarman Coḍagaṅga', '摩诃湿婆笈多五世；退守海滨，为阿南多跋摩·乔达甘加所灭', 'Mahashivagupta V', '摩诃湿婆笈多五世')]
for rid, en, zh, ya, yb, xe, xz, ae, az in SOMR:
    s, e = ya if A3 else yb
    R(SOM, rid, en, zh, s, e, MAD, lst=LS if A3 else LSB, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)
# Sena dynasty
LSE = ('enwiki "Sena dynasty"; Banglapedia', '英文维基“犀那王朝”；孟加拉百科')
if A2:
    DEL('R008129', 'Sāmantasena was a sāmanta of the Pālas, before the counted start (S157 D2 a, R1 a; recorded in the span note as the nominal start)')
else:
    R(SEN, 'R008129', 'Sāmantasena', '萨曼多犀那', 1070, 1095, RAJA, lst=LSE, x_en='Brahma-kṣatriya from Karṇāṭa settled in Rāḍha as a Pāla sāmanta', x_zh='出自羯那吒之梵刹帝利，以波罗藩臣之身定居罗茶', alt_en='Samanta Sena', alt_zh='萨曼多犀那')
for rid, en, zh, s, e, t, xe, xz, ae in [('R008130', 'Hemantasena', '诃曼多犀那', 1095, 1096, MAD, 'styled Mahārājādhirāja in a Sena record', '一份犀那记载称其王中之王', 'Hemanta Sena'),
                                        ('R008131', 'Vijayasena', '毗阇耶犀那', 1096, 1159, MAD, 'defeated the Varmans and Madanapāla; Banglapedia c. 1097–1160', '败跋摩与摩陀那波罗；孟加拉百科作约1097—1160年', 'Vijaya Sena'),
                                        ('R008132', 'Ballālasena', '婆罗罗犀那', 1159, 1179, MAD, 'conquered Gauḍa; Dānasāgara', '征服高达；《施海》', 'Ballala Sena'),
                                        ('R008133', 'Lakṣmaṇasena', '罗乞什摩那犀那', 1179, 1206, MAD, 'lost Navadvīpa to Bakhtiyār Khaljī (1204)', '那婆提波失于巴赫蒂亚尔·卡尔吉（1204年）', 'Lakshmana Sena'),
                                        ('R008134', 'Viśvarūpasena', '毗湿婆卢波犀那', 1206, 1225, MAD, 'Madanpara and Edilpur plates in Vikramapura', '毗伽罗摩补罗之马丹帕拉与埃迪尔布尔铜版', 'Vishvarupa Sena'),
                                        ('R008135', 'Keśavasena', '吉湿婆犀那', 1225, 1230, MAD, 'Edilpur plate (year 3)', '埃迪尔布尔铜版（第三年）', 'Keshava Sena')]:
    R(SEN, rid, en, zh, s, e, t, lst=LSE, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Pithipatis
LPI = ('enwiki "Pithipatis of Magadha"', '英文维基“摩揭陀之毗提帕提”')
for rid, en, zh, s, e, xe, xz, ae, az in [('R008556', 'Devarakṣita', '天护', 1120, 1160, 'born Vallabharāja; took Bodh Gaya and converted to Buddhism', '本名伐罗婆罗阇；取菩提伽耶并皈依佛教', 'Vallabharaja', '伐罗婆罗阇'),
                                         ('R008557', 'Deśarāja', '提奢罗阇', 1160, 1180, 'restored by the Gāhaḍavālas after Malladeva\'s raid (Vidyāpati)', '摩罗提婆袭击后为伽哈达瓦拉所复立（维迪亚帕蒂）', 'Desaraja', '提奢罗阇'),
                                         ('R008558', 'Devasthira', '提婆悉提罗', 1180, 1200, '', '', 'Devasthira', '提婆悉提罗'),
                                         ('R008559', 'Buddhasena', '佛陀犀那', 1200, 1240, 'lord of Magadha; retreated to the forest (Dharmasvāmin)', '摩揭陀之主；退入森林（法主）', 'Buddhasena', '佛陀犀那'),
                                         ('R008560', 'Pūrṇabhadra', '补尔那跋陀罗', 1240, 1255, '', '', 'Purnabhadra', '补尔那跋陀罗'),
                                         ('R008561', 'Jayasena', '阇耶犀那', 1255, 1280, 'calls his ancestors Chinda', '称其先祖为金达', 'Jayasena', '阇耶犀那')]:
    R(PIT, rid, en, zh, s, e, 'title.pithipati', lst=LPI, x_en=('Ācārya; ' + xe) if xe else 'Ācārya', x_zh=('阿阇梨；' + xz) if xz else '阿阇梨', alt_en=ae, alt_zh=az)
# Vanga kingdom
LV = ('Banglapedia "Gopachandra"; EI 23; enwiki "Gauda–Gupta War"', '孟加拉百科“瞿波旃陀罗”；《印度碑铭集》第23卷；英文维基“高达—笈多战争”')
R(VAN, None, 'Gopacandra', '瞿波旃陀罗', 525, 560, MAD, lst=LV, x_en='Jayrampur (year 1), Faridpur (year 18) and Mallasarul (year 33) plates; driven back by Īśānavarman (c. 554)', x_zh='贾伊拉姆布尔（第一年）、法里德布尔（第十八年）与马拉萨鲁尔（第三十三年）铜版；为伊奢那跋摩所逐（约554年）', alt_en='Gopachandra', alt_zh='瞿波旃陀罗')
R(VAN, None, 'Dharmāditya', '达磨阿迭多', 560, 575, MAD, lst=LV, x_en='two Faridpur plates (year 3); Pargiter places him before Gopacandra', x_zh='两件法里德布尔铜版（第三年）；帕吉特以其在瞿波旃陀罗之前', alt_en='Dharmaditya', alt_zh='法日')
R(VAN, None, 'Samācāradeva', '娑摩遮罗提婆', 575, 600, MAD, lst=LV, x_en='Ghugrahati plate (year 14) and gold coins; the last known king', x_zh='古格拉哈蒂铜版（第十四年）与金币；末代可知之王', alt_en='Samacharadeva', alt_zh='娑摩遮罗提婆')
# Sharabhapuriyas (A. M. Shastri's estimates)
LSH = ('enwiki "Sharabhapuriya dynasty" (A. M. Shastri\'s estimates); EI 31 and 34', '英文维基“舍罗婆补罗王朝”（A. M. 夏斯特里之估算）；《印度碑铭集》第31、34卷')
for en, zh, s, e, t, xe, xz, ae in [('Narendra', '那连陀罗', 500, 525, MAHA, 'son of Śarabha; Kurud plates (year 24)', '舍罗婆之子；库鲁德铜版（第二十四年）', 'Narendra'),
                                    ('Prasanna', '钵罗散那', 525, 550, MAHA, 'gold coins as Prasannamātra', '金币铭钵罗散那摩怛罗', 'Prasannamatra'),
                                    ('Jayarāja', '阇耶罗阇', 550, 560, MAHA, 'son of Prasanna; first with the prefix Mahā-; Arang plates (year 5)', '钵罗散那之子；首冠“摩诃”；阿朗铜版（第五年）', 'Maha-Jayaraja'),
                                    ('Mānamātra', '摩那摩怛罗', 560, 570, MAHA, 'Durgarāja; son of Prasanna', '突伽罗阇；钵罗散那之子', 'Durgaraja'),
                                    ('Sudevarāja', '须提婆罗阇', 570, 580, MAHA, 'son of Mānamātra; grants from Śarabhapura and Śrīpura', '摩那摩怛罗之子；自舍罗婆补罗与室利补罗颁赐', 'Maha-Sudevaraja'),
                                    ('Pravararāja', '钵罗婆罗罗阇', 580, 590, MAHA, 'son of Mānamātra; moved the capital to Śrīpura', '摩那摩怛罗之子；迁都室利补罗', 'Maha-Pravararaja')]:
    R(SHA, None, en, zh, s, e, t, lst=LSH, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Panduvamshis of Dakshina Kosala (Shastri)
LPD = ('enwiki "Panduvamshis of Dakshina Kosala" (A. M. Shastri\'s chronology)', '英文维基“南憍萨罗般度王朝”（A. M. 夏斯特里之年代）')
for en, zh, s, e, t, xe, xz, ae in [('Indrabala', '因陀罗婆罗', 620, 640, RAJA, 'son of Udayana; former mahāsāmanta of Sudevarāja; Kharod inscription', '优填那之子；曾为须提婆罗阇之大藩臣；卡罗德铭文', 'Indrabala'),
                                    ('Nannarāja I', '南那罗阇一世', 640, 660, RAJA, 'son of Indrabala; Rājādhirāja (Arang inscription); Bhavadeva and Īśānadeva may have ruled parts of the kingdom', '因陀罗婆罗之子；王中之王（阿朗铭文）；婆婆提婆与伊奢那提婆或分治王国之一部', 'Nannaraja I'),
                                    ('Tīvaradeva', '底婆罗提婆', 660, 680, MAHA, 'Mahāśiva Tīvara, lord of all Kosala and of Utkala; Trivara of the Śailodbhava records', '摩诃湿婆·底婆罗，全憍萨罗与乌荼之主；沙伊洛德跋婆记载之“底婆罗”', 'Mahashiva Tivara'),
                                    ('Nannarāja II', '南那罗阇二世', 680, 690, MAHA, 'Adbhar plates; died without an heir', '阿德巴尔铜版；无嗣而终', 'Maha-Nannaraja'),
                                    ('Candragupta', '旃陀罗笈多', 690, 695, MAHA, 'son of Nannarāja I, succeeded his nephew in old age', '南那罗阇一世之子，晚年继其侄', 'Chandragupta'),
                                    ('Harṣagupta', '曷利沙笈多', 695, 700, MAHA, 'married Vāsaṭā, daughter of Sūryavarman', '娶苏利耶跋摩之女婆娑多', 'Harshadeva'),
                                    ('Mahāśivagupta Bālārjuna', '摩诃湿婆笈多·婆罗阿周那', 700, 757, MAHA, 'inscription of his 57th year; Mirashi and Sircar date him c. 595–655', '有其第五十七年之铭文；米拉希与瑟卡尔定其于约595—655年', 'Balarjuna')]:
    R(PDK, None, en, zh, s, e, t, lst=LPD, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Panduvamshis of Mekala
LME = ('enwiki "Panduvamshis of Mekala" (A. M. Shastri)', '英文维基“梅卡拉般度王朝”（A. M. 夏斯特里）')
for en, zh, s, e, xe, xz, ae in [('Nāgabala', '那伽婆罗', 550, 575, 'son of Vatsarāja; first of the line with the title Mahārāja', '筏蹉罗阇之子；此系首称大王者', 'Nagabala'),
                                 ('Bharatabala', '婆罗多婆罗', 575, 600, 'also Indra; queen Lokaprakāśā from Kosala', '亦称因陀罗；王后路迦钵罗迦舍出自憍萨罗', 'Bharatabala'),
                                 ('Śūrabala', '首罗婆罗', 600, 620, 'Udīrṇavaira; Bamhani and Malhar plates', '优底尔那毗罗；班哈尼与马尔哈尔铜版', 'Udirnavaira')]:
    R(MEK, None, en, zh, s, e, MAHA, lst=LME, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Nalas (Mirashi's order)
LNA = ('enwiki "Nala dynasty"; Mirashi', '英文维基“那罗王朝”；米拉希')
R(NAL, None, 'Varāharāja', '伐罗诃罗阇', 450, '', MAHA, **FL, lst=LNA, x_en='known from gold coins (Edenga hoard)', x_zh='见于金币（埃登加窖藏）', alt_en='Varaharaja', alt_zh='伐罗诃王')
R(NAL, None, 'Bhavadattavarman', '婆婆达多跋摩', 460, 480, MAHA, lst=LNA, x_en='Rithapur plates issued from Nandivardhana (year 11)', x_zh='自南提伐弹那颁里塔布尔铜版（第十一年）', alt_en='Bhavadatta', alt_zh='婆婆达多')
R(NAL, None, 'Arthapati', '阿罗陀钵底', 480, 490, MAHA, lst=LNA, x_en='Kesaribeda plates issued from Puṣkarī (year 7); enwiki puts him before Bhavadatta', x_zh='自布什卡里颁凯萨里贝达铜版（第七年）；英文维基以其在婆婆达多之前', alt_en='Arthapati Bhattaraka', alt_zh='阿罗陀钵底尊者')
R(NAL, None, 'Skandavarman', '室建陀跋摩', 490, 515, MAHA, lst=LNA, x_en='son of Bhavadattavarman; restored Puṣkarī (Podagadh inscription, year 12)', x_zh='婆婆达多跋摩之子；重建布什卡里（波达加尔铭文，第十二年）', alt_en='Skanda-varman', alt_zh='塞建陀跋摩')
# Kalinga houses (D5 a)
if A5:
    LMA = ('enwiki "Mathara dynasty"; EI 28 and 30', '英文维基“摩吒罗王朝”；《印度碑铭集》第28、30卷')
    R(MAT, None, 'Śaktivarman', '沙克提跋摩', 400, '', MAHA, **FL, lst=LMA, x_en='Kaliṅgādhipati; Ragolu plates from Piṣṭapura (year 13)', x_zh='羯陵伽之主；自毕湿吒补罗颁拉戈卢铜版（第十三年）', alt_en='Shaktivarman', alt_zh='沙克提跋摩')
    R(MAT, None, 'Prabhañjanavarman', '钵罗槃阇那跋摩', 425, '', MAHA, **FL, lst=LMA, x_en='lord of all Kaliṅga at Siṃhapura', x_zh='于僧伽补罗称全羯陵伽之主', alt_en='Prabhanjanavarman', alt_zh='钵罗槃阇那跋摩')
    R(MAT, None, 'Anantaśaktivarman', '阿难多沙克提跋摩', 445, 475, MAHA, lst=LMA, x_en='plates of years 14 and 28; overthrown by Umavarman', x_zh='第十四与第二十八年铜版；为乌摩跋摩所推翻', alt_en='Anantashaktivarman', alt_zh='阿难多沙克提跋摩')
    LPB = ('enwiki "Pitrbhakta dynasty"; EI 28', '英文维基“毕特里跋克塔王朝”；《印度碑铭集》第28卷')
    R(PTB, None, 'Umavarman', '乌摩跋摩', 425, 465, MAHA, lst=LPB, x_en='grants of years 6 to 40; lord of Kaliṅga at Siṃhapura from year 30', x_zh='第六至第四十年之赐地；自第三十年于僧伽补罗称羯陵伽之主', alt_en='Umavarman', alt_zh='乌摩跋摩')
    R(PTB, None, 'Nandaprabhañjanavarman', '难陀钵罗槃阇那跋摩', 480, '', MAHA, **FL, lst=LPB, x_en='lord of all Kaliṅga (plates of years 15 and 24)', x_zh='全羯陵伽之主（第十五与第二十四年铜版）', alt_en='Nandaprabhanjanavarman', alt_zh='难陀钵罗槃阇那跋摩')
    R(PTB, None, 'Caṇḍavarman', '旃荼跋摩', 500, '', MAHA, **FL, lst=LPB, x_en='Bobbili and Komarti plates (years 4 and 6); order disputed', x_zh='博比利与科马尔蒂铜版（第四与第六年）；次序有争议', alt_en='Chandavarman', alt_zh='旃荼跋摩')
# Shailodbhavas
LSL = ('enwiki "Shailodbhava dynasty"; Sircar (EI 29)', '英文维基“沙伊洛德跋婆王朝”；瑟卡尔（《印度碑铭集》第29卷）')
R(SHL, None, 'Mādhavarāja II', '摩陀婆罗阇二世', 636, 665, MAHA, lst=LSL, x_en='Sainyabhīta II Mādhavavarman Śrīnivāsa; reigned from c. 610 (Sircar), a feudatory of Śaśāṅka in 619; regnal year 50', x_zh='军畏二世·摩陀婆跋摩·室利尼伐娑；约610年即位（瑟卡尔），619年为设赏迦之藩属；有第五十年之铜版', alt_en='Sainyabhita II', alt_zh='军畏二世')
R(SHL, None, 'Madhyamarāja I', '中王一世', 665, 695, MAHA, lst=LSL, x_en='Ayaśobhīta II; at least 26 years; horse sacrifices', x_zh='无畏二世；至少26年；马祭', alt_en='Ayashobhita II', alt_zh='无畏二世')
R(SHL, None, 'Mādhavavarman III', '摩陀婆跋摩三世', 695, '', MAHA, 'rival_claimant', **FL, lst=LSL, x_en='elder brother of Dharmarāja, defeated at Phasika and killed with Tīvara', x_zh='达磨罗阇之兄，败于帕西卡，与底婆罗同被杀', alt_en='Madhava', alt_zh='摩陀婆')
R(SHL, None, 'Dharmarāja II', '达磨罗阇二世', 695, 727, MAD, lst=LSL, x_en='Mānabhīta; Paramabhaṭṭāraka Mahārājādhirāja Parameśvara (Nivina plates)', x_zh='慢畏；至尊主、王中之王、至尊王（尼维纳铜版）', alt_en='Manabhita', alt_zh='慢畏')
R(SHL, None, 'Madhyamarāja II', '中王二世', 727, 740, MAHA, lst=LSL, x_en='Ayaśobhīta III Raṇakṣobha; no heir', x_zh='无畏三世·战动；无嗣', alt_en='Ayashobhita III', alt_zh='无畏三世')
R(SHL, None, 'Madhyamarāja III', '中王三世', 740, '', MAHA, **FL, lst=LSL, x_en='probably a son of the yuvarāja Tailapanibha; the last known king', x_zh='疑为储君泰罗波尼婆之子；末代可知之王', alt_en='Madhyamaraja III', alt_zh='中王三世')
# Bhauma-Karas (era 736 or 831)
LBK = ('enwiki "Bhauma-Kara dynasty" (list assuming the era of 736)' if A3 else 'enwiki "Bhauma-Kara dynasty", dates moved to the era of 831 (Sircar)', '英文维基“鲍玛-卡拉王朝”（列表以纪元始于736年）' if A3 else '英文维基“鲍玛-卡拉王朝”，年份改依831年纪元（瑟卡尔）')
BKL = [('Kṣemaṅkaradeva', '安作提婆', 736, 756, MAD, 'monarch', 'Lakṣmīkara; queen Vatsādevī', '吉祥作；王后筏蹉提毗', 'Kshemankaradeva'),
       ('Śivakaradeva I', '吉作提婆一世', 756, 790, MAD, 'monarch', 'Unmattasiṃha; took Koṅgoda and married a princess of Rāḍha', '狂狮；取恭御陀并娶罗茶公主', 'Unmattakeshari'),
       ('Śubhākaradeva I', '善作提婆一世', 790, 809, MAD, 'monarch', 'Neulpur plate; crushed a revolt of his kinsmen', '纽尔布尔铜版；平定宗亲叛乱', 'Shubhakara I'),
       ('Śivakaradeva II', '吉作提婆二世', 809, 810, MAD, 'monarch', 'elder son of Śubhākara I', '善作一世之长子', 'Shivakara II'),
       ('Śāntikaradeva I', '寂作提婆一世', 810, 835, MAD, 'monarch', 'Lalitahāra; married Tribhuvana-Mahādevī', '美饰；娶三界大天后', 'Lalitahara I'),
       ('Śubhākaradeva II', '善作提婆二世', 835, 838, MAD, 'monarch', 'son of Śivakara II', '吉作二世之子', 'Shubhakara II'),
       ('Śubhākaradeva III', '善作提婆三世', 838, 846, MAD, 'monarch', 'Kusumahāra; son of Śāntikara I', '花饰；寂作一世之子', 'Simhaketu'),
       ('Tribhuvana-Mahādevī I', '三界大天后一世', 846, 860, MADF, 'monarch', 'daughter of the Western Gaṅga Rājamalla; reunified the kingdom and abdicated for her grandson', '西恒伽王罗阇摩罗之女；重新统一王国，后为其孙退位', 'Tribhuvana Mahadevi I'),
       ('Śāntikaradeva II', '寂作提婆二世', 860, 881, MAD, 'monarch', 'Lavaṇabhāra; grandson of Tribhuvana-Mahādevī I', '盐饰；三界大天后一世之孙', 'Lonabhara I'),
       ('Śubhākaradeva IV', '善作提婆四世', 881, 884, MAD, 'monarch', 'the first Śaiva king; less than five years', '首位湿婆派国王；不足五年', 'Kusumahara II'),
       ('Śivakaradeva III', '吉作提婆三世', 884, 893, MAD, 'monarch', 'Lalitahāra II; brother of Śubhākara IV', '美饰二世；善作四世之弟', 'Lalitahara II'),
       ('Tribhuvana-Mahādevī II', '三界大天后二世', 893, 896, MADF, 'monarch', 'Pṛthvī-Mahādevī, widow of Śubhākara IV and daughter of the Somavaṃśī Janamejaya I; Baud plates of year 158', '大地大天后，善作四世之遗孀、苏摩王阇那弭阇耶一世之女；158年之鲍德铜版', 'Prithvi Mahadevi'),
       ('Śāntikaradeva III', '寂作提婆三世', 896, 905, MAD, 'monarch', 'son of Śivakara III', '吉作三世之子', 'Lonabhara II'),
       ('Śubhākaradeva V', '善作提婆五世', 905, 912, MAD, 'monarch', 'son of Śivakara III', '吉作三世之子', 'Shubhakara V'),
       ('Gaurī-Mahādevī', '高利大天后', 912, 916, QREG, 'regent', 'queen of Śubhākara V, probably regent for her daughter Daṇḍī', '善作五世之后，疑为其女丹荻摄政', 'Gauri Mahadevi'),
       ('Daṇḍī-Mahādevī', '丹荻大天后', 916, 923, MADF, 'monarch', 'daughter of Śubhākara V and Gaurī (c. 916 or 923)', '善作五世与高利之女（约916或923年）', 'Dandi Mahadevi'),
       ('Vakula-Mahādevī', '婆俱罗大天后', 923, 930, MADF, 'monarch', 'Bhañja princess, stepmother of Daṇḍī', '般阇公主，丹荻之继母', 'Vakula Mahadevi'),
       ('Dharma-Mahādevī', '达磨大天后', 930, 940, MADF, 'monarch', 'queen of Śāntikara III; the last ruler', '寂作三世之后；末代统治者', 'Dharma Mahadevi')]
for en, zh, s, e, t, role, xe, xz, ae in BKL:
    R(BKR, None, en, zh, s + SH, e + SH, t, role, lst=LBK, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Deva dynasty of Samatata
LDS = ('Banglapedia "Deva Dynasty"', '孟加拉百科“提婆王朝”')
R(DVS, None, 'Śāntideva', '寂天', 720, '', MAHA, **FL, lst=LDS, x_en='founder', x_zh='始祖', alt_en='Shantideva', alt_zh='寂天')
R(DVS, None, 'Vīradeva', '勇天', 735, '', MAHA, **FL, lst=LDS, x_en='son of Śāntideva', x_zh='寂天之子', alt_en='Viradeva', alt_zh='勇天')
R(DVS, None, 'Ānandadeva', '阿难陀提婆', 750, 789, MAHA, lst=LDS, x_en='son of Vīradeva and Somadevī; grant of his 39th year from Vasantapura', x_zh='勇天与苏摩提毗之子；第三十九年自伐散多补罗颁赐', alt_en='Anandadeva', alt_zh='欢喜天')
R(DVS, None, 'Bhavadeva', '婆婆提婆', 789, 800, MAHA, lst=LDS, x_en='son of Ānandadeva; the last known king', x_zh='阿难陀提婆之子；末代可知之王', alt_en='Bhavadeva', alt_zh='有天')
# Kamboja-Palas (D4 a)
if A4:
    LKM = ('enwiki "Kamboja Pala dynasty"', '英文维基“甘蒲阇-波罗王朝”')
    R(KMB, None, 'Rājyapāla', '罗阇波罗', 965, '', MAD, **FL, lst=LKM, x_en='Kambojavaṃśatilaka Paramasaugata (Irda plate)', x_zh='甘蒲阇族之饰、至尊善逝信徒（伊尔达铜版）', alt_en='Rajyapala', alt_zh='罗阇波罗')
    R(KMB, None, 'Nārāyaṇapāla', '那罗延波罗', 975, '', MAD, **FL, lst=LKM, x_en='son of Rājyapāla; Vaiṣṇava', x_zh='罗阇波罗之子；毗湿奴派', alt_en='Narayanapala', alt_zh='那罗延波罗')
    R(KMB, None, 'Nayapāla', '那耶波罗', 985, '', MAD, **FL, lst=LKM, x_en='younger brother of Nārāyaṇapāla; Irda plate (year 13); perhaps the Kambojānvaya Gauḍapati', x_zh='那罗延波罗之弟；伊尔达铜版（第十三年）；或即甘蒲阇系高达之主', alt_en='Nayapala', alt_zh='那耶波罗')
    R(KMB, None, 'Dharmapāla', '达磨波罗', 1021, '', MAD, **FL, lst=LKM, x_en='ruler of Daṇḍabhukti defeated by Rājendra Cola (Tirumalai inscription)', x_zh='丹达省之主，为罗贞陀罗·朱罗所败（蒂鲁马莱铭文）', alt_en='Dharmapala of Dandabhukti', alt_zh='丹达省之达磨波罗')
# Chandra dynasty (Banglapedia)
LCH = ('Banglapedia "Chandra Dynasty"; enwiki "Chandra dynasty"', '孟加拉百科“旃陀罗王朝”；英文维基“旃陀罗王朝”')
for en, zh, s, e, xe, xz, ae in [('Trailokyacandra', '三界月', 900, 930, 'son of Suvarṇacandra; first independent king', '金月之子；首位独立之王', 'Traillokyachandra'),
                                 ('Śrīcandra', '吉祥月', 930, 975, 'capital Vikramapura; Paschimbhag plate; Majumdar 905–955', '都毗伽罗摩补罗；帕希姆巴格铜版；马宗达作905—955年', 'Srichandra'),
                                 ('Kalyāṇacandra', '吉祥喜月', 975, 1000, 'Dhaka plate; campaigns in Gauḍa and Kāmarūpa', '达卡铜版；征伐高达与迦摩缕波', 'Kalyanachandra'),
                                 ('Laḍahacandra', '拉达诃月', 1000, 1020, 'Mainamati plates; Vaiṣṇava leanings', '迈纳马蒂铜版；倾向毗湿奴派', 'Ladahachandra'),
                                 ('Govindacandra', '瞿频陀月', 1020, 1050, 'fled before Rājendra Cola (Tirumalai inscription)', '于罗贞陀罗·朱罗前出奔（蒂鲁马莱铭文）', 'Govindachandra')]:
    R(CHA, None, en, zh, s, e, MAD, lst=LCH, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Varman dynasty of Bengal
LVR = ('enwiki "Varman dynasty (Bengal)"; Banglapedia', '英文维基“跋摩王朝（孟加拉）”；孟加拉百科')
for en, zh, s, e, sp, xe, xz, ae in [('Jātavarman', '阇多跋摩', 1070, 1080, 'circa', 'son of Vajravarman; married Vīraśrī, daughter of Karṇa', '金刚跋摩之子；娶迦尔那之女勇吉祥', 'Jatavarman'),
                                     ('Harivarman', '诃利跋摩', 1080, 1126, 'circa', 'reigned 46 years; minister Bhaṭṭa Bhavadeva', '在位46年；其臣跋吒·婆婆提婆', 'Harivarmadeva'),
                                     ('Sāmalavarman', '娑摩罗跋摩', 1126, 1140, 'circa', 'son of Jātavarman; Vajrayoginī plate', '阇多跋摩之子；金刚瑜伽女铜版', 'Samalavarman'),
                                     ('Bhojavarman', '菩阇跋摩', 1140, 1150, 'circa', 'Belava plate (year 5); overthrown by Vijayasena', '贝拉瓦铜版（第五年）；为毗阇耶犀那所推翻', 'Bhojavarman')]:
    R(VRB, None, en, zh, s, e, MAD, lst=LVR, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=zh)
# Deva dynasty of Bengal
LDB = ('enwiki "Deva dynasty"; EI 27 and 30', '英文维基“提婆王朝”；《印度碑铭集》第27、30卷')
R(DVB, None, 'Madhumathana', '摩杜摩他那', 1200, 1215, KING, lst=LDB, x_en='Madhusūdanadeva; son of the grāmaṇī Puruṣottama; "lord of the earth"', x_zh='摩杜苏陀那提婆；村长补卢沙多摩之子；“大地之主”', alt_en='Madhusudanadeva', alt_zh='摩杜苏陀那提婆')
R(DVB, None, 'Vāsudeva', '婆苏提婆', 1215, 1231, KING, lst=LDB, x_en='son of Madhumathana', x_zh='摩杜摩他那之子', alt_en='Vasudeva', alt_zh='婆苏提婆')
R(DVB, None, 'Dāmodaradeva', '达摩陀罗提婆', 1231, 1243, MAD, sp='exact', ep='circa', cert='probable', lst=LDB, x_en='Mehar plate of his 4th year dated Śaka 1156 (1234); Chittagong plate Śaka 1165 (1243)', x_zh='其第四年之梅哈尔铜版纪塞种1156年（1234年）；吉大港铜版塞种1165年（1243年）', alt_en='Damodaradeva', alt_zh='达摩陀罗提婆')
R(DVB, None, 'Daśarathadeva', '达沙罗陀提婆', 1281, '', MAD, sp='floruit', ep='', lst=LDB, x_en='Arirāja-Danuja-Mādhava; Danuj Rāy of Sonargaon, allied with Balban in 1281', x_zh='敌王—达努阇—摩陀婆；索纳尔冈之达努杰·罗伊，1281年与巴尔班结盟', alt_en='Danuj Rai', alt_zh='达努杰·罗伊')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows
for pid in LEGACY:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS = 'gov.mon.absolute'
HIN, BUD, MAH, VAJ = 'rel.hinduism', 'rel.buddhism', 'rel.mahayana_buddhism', 'rel.vajrayana_buddhism'
SKT = 'lang.sanskrit'
IA = 'eth.indo_aryan'
def basic(pid, gnote, seats, rels, langs, eth, enote=('', ''), ecert='probable'):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1], cert=ecert)
MON = ('Hereditary kings', '世袭国王')
SKTL = [(SKT, None, None, 'Sanskrit inscriptions and grants', '梵语铭文与赐地', 'probable')]
HINR = lambda en, zh: [(HIN, None, None, en, zh, 'probable')]
basic(GAU, MON, [('place.karnasuvarna', None, None, 'Karṇasuvarṇa (Rajbadidanga near Berhampore)', '羯罗拏苏伐剌那（伯汉布尔附近之拉杰巴迪当加）')],
      HINR('Śaiva royal religion (Śiva and Nandi on Śaśāṅka\'s coins)', '湿婆派王家宗教（设赏迦钱币上之湿婆与南迪）'), SKTL, IA)
basic(KHA, MON, [('place.karmanta_vasaka', None, 690, 'Karmāntavāsaka (Barakamta, Comilla)', '迦尔曼多婆娑迦（库米拉之巴拉卡姆塔）'), ('place.devaparvata', 690, None, 'Devaparvata (Mainamati), under Balabhaṭa', '婆罗跋吒时之提婆钵伐多（迈纳马蒂）')],
      [(MAH, None, None, 'Buddhist kings (Yijing; the Ashrafpur plates)', '佛教诸王（义净；阿什拉夫布尔铜版）', 'probable')], SKTL, IA)
basic(PAL, MON, [('place.lakhnauti', None, 1072, 'Gauḍa and camps at Pāṭaliputra and Mudgagiri (Monghyr)', '高达及巴连弗邑与穆陀伽山（蒙格埃尔）诸军营'), ('place.monghyr', 750, 1072, 'Mudgagiri (Monghyr), a main royal camp', '穆陀伽山（蒙格埃尔），主要王营'),
                 ('place.pataliputra', 800, 1000, 'Pāṭaliputra, a royal camp', '巴连弗邑，王营')],
      [(MAH, None, None, 'Mahāyāna and Vajrayāna Buddhism of the kings (Paramasaugata), with patronage of Brahmins', '诸王奉大乘与金刚乘佛教（至尊善逝信徒），兼护婆罗门', 'probable')], SKTL, 'eth.bengali',
      ('house from Varendra (Rāmacarita) of humble origin', '出自伐楞陀罗（《罗摩传》）、出身寒微之王族'), 'disputed')
basic(SOM, MON, [('place.yayatinagara', None, 1000, 'Yayātinagara (Binka), formerly Vinītapura', '耶耶底城（宾卡），旧称毗尼多补罗'), ('place.guhadevapataka', 1000, None, 'Abhinava-Yayātinagara (Jajpur), the former Bhauma-Kara capital', '新耶耶底城（贾杰布尔），旧鲍玛-卡拉之都')],
      HINR('Śaiva royal religion (Pāśupata and Mattamayūra schools)', '湿婆派王家宗教（兽主派与醉孔雀派）'), SKTL, IA, ('lunar house from Kosala', '出自憍萨罗之月种王族'), 'probable')
basic(SEN, MON, [('place.bikrampur', None, 1159, 'Vikramapura and Vijayapurī', '毗伽罗摩补罗与毗阇耶补利'), ('place.nabadwip', 1159, 1204, 'Navadvīpa (Nadia), a royal seat', '那婆提波（纳迪亚），王之驻地'), ('place.bikrampur', 1204, None, 'Vikramapura, after the loss of Navadvīpa', '失那婆提波后之毗伽罗摩补罗')],
      HINR('Śaiva and Vaiṣṇava royal religion', '湿婆派与毗湿奴派王家宗教'), SKTL, 'eth.kannadiga', ('Brahma-kṣatriya house from Karṇāṭa (Deopara praśasti)', '出自羯那吒之梵刹帝利王族（德奥帕拉颂铭）'), 'disputed')
basic(PIT, MON, [('place.bodh_gaya', None, None, 'Bodh Gaya', '菩提伽耶')],
      [(BUD, None, None, 'Buddhist (Devarakṣita\'s conversion; patrons of the Mahābodhi)', '佛教（天护之皈依；摩诃菩提寺之护持者）', 'probable')], SKTL, IA, ('Chikkora (Chinda) house from Ratanpur, of Nāga descent', '出自拉坦布尔之吉科拉（金达）家族，那伽后裔'), 'disputed')
basic(VAN, MON, [('place.kotalipara', None, None, 'Koṭālipāḍā (probable seat)', '戈塔利帕拉（可能之驻地）')], HINR('Brahmanical grants', '婆罗门赐地'), SKTL, IA)
basic(SHA, MON, [('place.sharabhapura', None, 580, 'Śarabhapura (unidentified)', '舍罗婆补罗（未比定）'), ('place.sirpur', 580, None, 'Śrīpura (Sirpur), from Pravararāja', '自钵罗婆罗罗阇起之室利补罗（锡尔布尔）')],
      HINR('Vaiṣṇava royal religion (parama-bhāgavata)', '毗湿奴派王家宗教（至尊薄伽梵信徒）'), SKTL, IA)
basic(PDK, MON, [('place.sirpur', None, None, 'Śrīpura (Sirpur)', '室利补罗（锡尔布尔）')], HINR('Vaiṣṇava and later Śaiva royal religion; Buddhist monasteries endowed', '毗湿奴派、后为湿婆派王家宗教；捐赠佛寺'), SKTL, IA)
basic(MEK, MON, [], HINR('Śaiva royal religion', '湿婆派王家宗教'), SKTL, IA)
basic(NAL, MON, [('place.pushkari', None, None, 'Puṣkarī (Garhdhanora)', '布什卡里（加尔达诺拉）')], HINR('Śaiva (Maheśvara and Mahāsena) and Vaiṣṇava royal religion', '湿婆派（大自在天与大军神）与毗湿奴派王家宗教'), SKTL, IA, ('', ''), 'disputed')
if A5:
    basic(MAT, MON, [('place.pishtapura', None, 425, 'Piṣṭapura (Pithapuram)', '毕湿吒补罗（皮塔普拉姆）'), ('place.simhapura_kalinga', 425, None, 'Siṃhapura (Singupuram)', '僧伽补罗（辛古普拉姆）')], HINR('Vaiṣṇava royal religion (devotees of Nārāyaṇa)', '毗湿奴派王家宗教（那罗延信徒）'), SKTL, IA)
    basic(PTB, MON, [('place.simhapura_kalinga', None, None, 'Siṃhapura (Singupuram)', '僧伽补罗（辛古普拉姆）')], HINR('Vaiṣṇava royal religion', '毗湿奴派王家宗教'), SKTL, IA)
basic(SHL, MON, [('place.kongoda', None, None, 'Koṅgoda (Banapur)', '恭御陀（巴纳布尔）')], HINR('Śaiva royal religion (bull seal; parama-māheśvara)', '湿婆派王家宗教（牛印；至尊大自在天信徒）'), SKTL, IA, ('tribal origin suggested by the myth of birth from a rock (Pulinda)', '石生神话暗示其部落起源（布林陀）'), 'disputed')
basic(BKR, MON, [('place.guhadevapataka', None, None, 'Guhadevapāṭaka (Jajpur)', '古诃提婆巴塔卡（贾杰布尔）')],
      [(VAJ, None, BKM, 'Buddhist kings (Paramasaugata) of the early line', '早期诸王为佛教徒（至尊善逝信徒）', 'probable'), (HIN, BKM, None, 'Śaiva and Vaiṣṇava rulers from the later 9th century', '9世纪后期起之湿婆派与毗湿奴派统治者', 'probable')], SKTL, 'eth.odia', ('origin uncertain (Bhauma of the Utkala family)', '起源不详（乌荼家族之鲍玛）'), 'disputed')
basic(DVS, MON, [('place.devaparvata', None, None, 'Devaparvata (Mainamati); Vasantapura for a time', '提婆钵伐多（迈纳马蒂）；一度在伐散多补罗')], [(MAH, None, None, 'Buddhist kings (Paramasaugata)', '佛教诸王（至尊善逝信徒）', 'probable')], SKTL, 'eth.bengali')
if A4:
    basic(KMB, MON, [('place.priyangu', None, None, 'Priyaṅgu (unidentified)', '毕利央古（未比定）')], [(HIN, None, None, 'Śaiva and Vaiṣṇava kings; Rājyapāla a Buddhist', '湿婆派与毗湿奴派诸王；罗阇波罗为佛教徒', 'probable')], SKTL, IA, ('Kamboja lineage of uncertain origin', '起源不明之甘蒲阇一系'), 'disputed')
basic(CHA, MON, [('place.devaparvata', None, 930, 'Devaparvata (Mainamati) and Rohitagiri (Lalmai)', '提婆钵伐多（迈纳马蒂）与罗希多山（拉尔迈）'), ('place.bikrampur', 930, None, 'Vikramapura', '毗伽罗摩补罗')],
      [(VAJ, None, None, 'Buddhist kings (Paramasaugata), tantric Buddhism; the last kings Vaiṣṇava in leaning', '佛教诸王（至尊善逝信徒），密教；末二王倾向毗湿奴派', 'probable')], SKTL, 'eth.bengali')
basic(VRB, MON, [('place.bikrampur', None, None, 'Vikramapura', '毗伽罗摩补罗')], HINR('Vaiṣṇava royal religion (Yādava descent); Buddhist manuscripts copied', '毗湿奴派王家宗教（雅度后裔）；抄写佛经', ), SKTL, IA, ('Yādava house from Siṃhapura in Kaliṅga', '出自羯陵伽僧伽补罗之雅度家族'), 'probable')
basic(DVB, MON, [('place.bikrampur', 1280, None, 'Vikramapura, under Daśarathadeva', '达沙罗陀提婆时之毗伽罗摩补罗')], HINR('Vaiṣṇava royal religion', '毗湿奴派王家宗教'), SKTL, 'eth.bengali')

# ------------------------------------------------------------------ 7. events (§4a)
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
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not any(p['polity_id'] == pid for p in d.t['polities']) or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in BATCH for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'disputed'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
E = EVS.append
E(ev('Īśānavarman\'s war with the Gauḍas', '伊奢那跋摩与高达人之战', 'evt.war', 554, 554, [(VAN, 'affected', ''), (MAU, 'party', ''), (LGU, 'party', '')],
     'The Maukhari Īśānavarman claims in his Haraha inscription (554) to have confined the Gauḍas "living on the sea-shore" to their own realm; the Later Gupta Jīvitagupta I also fought them. Gopacandra of Vaṅga was driven east of the Bhāgīrathī.',
     '穆克里之伊奢那跋摩于其哈拉哈铭文（554年）自称迫“居于海滨之高达人”守其本土；后笈多之耆毗多笈多一世亦与之交战。梵伽之瞿波旃陀罗被逐至跋吉罗提河以东。'))
E(ev('Gauḍa\'s war with Kāmarūpa', '高达与迦摩缕波之战', 'evt.war', 595, 600, [(GAU, 'party', ''), (VAR, 'affected', '')],
     'A Gauḍa army defeated Susthitavarman of Kāmarūpa and took his sons Supratiṣṭhitavarman and Bhāskaravarman captive after a battle against an elephant force (Dubi plates); they were released and returned to their kingdom.',
     '高达军击败迦摩缕波之苏悉底多跋摩，于与象军之战后俘其子苏钵罗底悉底多跋摩与婆什迦罗跋摩（杜比铜版）；二人获释返国。'))
E(ev('Śaśāṅka\'s war against Kannauj and Thānesar', '设赏迦攻曲女城与萨他泥湿伐罗之战', 'evt.war', 606, 606, [(GAU, 'party', 'phase'), (PUS, 'party', ''), (MAU, 'affected', '')],
     'Allied with Devagupta of Malwa, who had killed the Maukhari Grahavarman and seized Kannauj, Śaśāṅka met and killed Rājyavardhana of Thānesar (Harṣacarita); Harsha succeeded his brother and began a long war against him.',
     '设赏迦与杀穆克里王摄铠、夺取曲女城之摩腊婆王提婆笈多结盟，遇萨他泥湿伐罗之曷逻阇伐弹那而杀之（《戒日王传》）；戒日王继其兄位，与之长期交战。'))
E(ev('Death of Śaśāṅka and the partition of Gauḍa', '设赏迦之死与高达之分割', 'evt.partition', 636, 637, [(GAU, 'party', 'end'), (PUS, 'party', ''), (VAR, 'party', ''), (SHL, 'affected', 'start')],
     'After Śaśāṅka\'s death and the eight-month reign of Mānava, Gauḍa was divided between Harsha and Bhāskaravarman of Kāmarūpa, and the Śailodbhava Mādhavarāja II ruled Koṅgoda without an overlord.',
     '设赏迦死后，摩那婆在位八个月，高达为戒日王与迦摩缕波之婆什迦罗跋摩所分，沙伊洛德跋婆之摩陀婆罗阇二世不奉宗主而统治恭御陀。'))
E(ev('Dharmarāja II\'s war of succession', '达磨罗阇二世之继位战争', 'evt.succession', 695, 700, [(SHL, 'party', ''), (PDK, 'party', '')],
     'Dharmarāja Mānabhīta defeated his elder brother Mādhava at Phasika; Mādhava allied with King Trivara of Kosala (the Pāṇḍuvaṃśī Tīvaradeva in Shastri\'s reading), and Dharmarāja defeated and killed both at the foot of the Vindhyas.',
     '达磨罗阇慢畏于帕西卡败其兄摩陀婆；摩陀婆与憍萨罗王底婆罗（夏斯特里读为般度王底婆罗提婆）结盟，达磨罗阇于文迪亚山麓败而杀之。'))
E(ev('Election of Gopāla', '瞿波罗之受推举', 'evt.election', 750, 750, [(PAL, 'party', 'start')],
     'After a period of anarchy (mātsya-nyāya) the chiefs (prakṛti) of Gauḍa made Gopāla king, as the Khalimpur plate records; Taranatha later told the story as a popular election.',
     '一段混乱（鱼法）之后，高达诸首领（众臣）立瞿波罗为王，见于卡里姆普尔铜版；多罗那他后来将其讲述为民众推举。'))
E(ev('Dhruva\'s northern campaign', '陀鲁婆之北征', 'evt.invasion', 786, 790, [(RAS, 'party', ''), (PRA, 'affected', ''), (PAL, 'affected', '')],
     'The Rāṣṭrakūṭa Dhruva defeated the Pratihāra Vatsarāja and then Dharmapāla in the Ganges–Yamunā Doab before returning to the Deccan.',
     '罗湿陀罗拘陀之陀鲁婆于恒河—亚穆纳河间地先败普拉蒂哈拉之筏蹉罗阇，再败达摩波罗，然后返回德干。'))
E(ev('Nāgabhaṭa II\'s victory at Mudgagiri', '那伽跋吒二世于穆陀伽山之胜', 'evt.battle', 810, 810, [(PRA, 'party', ''), (PAL, 'affected', '')],
     'The Pratihāra Nāgabhaṭa II drove Cakrāyudha from Kannauj, advanced to Mudgagiri (Monghyr) and defeated Dharmapāla in a pitched battle; Dharmapāla sought the help of the Rāṣṭrakūṭa Govinda III.',
     '普拉蒂哈拉之那伽跋吒二世逐斫羯罗阿瑜陀出曲女城，进至穆陀伽山（蒙格埃尔），于会战中击败达摩波罗；达摩波罗求援于罗湿陀罗拘陀之牟尼陀三世。'))
E(ev('Devapāla\'s campaigns in Utkala and Prāgjyotiṣa', '提婆波罗征讨乌荼与东光国', 'evt.invasion', 820, 840, [(PAL, 'party', ''), (MLE, 'affected', '')],
     'Devapāla\'s armies invaded Prāgjyotiṣa, whose king submitted without a fight, and Utkala, whose king fled his capital; the claims of his successors\' inscriptions go further.',
     '提婆波罗之军入侵东光国，其王不战而降，又侵乌荼，其王弃都而逃；其后继者铭文之所称更甚。'))
E(ev('Mihira Bhoja\'s defeat of the Pālas', '弥希罗·菩阇败波罗', 'evt.war', 860, 890, [(PRA, 'party', ''), (PAL, 'affected', '')],
     'The Pratihāra Mihira Bhoja defeated Nārāyaṇapāla and took part of Magadha; Harjaravarman of Kāmarūpa took the imperial titles during the Pāla decline.',
     '普拉蒂哈拉之弥希罗·菩阇击败那罗延波罗并取摩揭陀之一部；迦摩缕波之诃遮罗跋摩趁波罗之衰自称帝号。'))
E(ev('Kamboja seizure of Gauḍa', '甘蒲阇人夺取高达', 'evt.invasion', 965, 970, [(KMB, 'party', 'start'), (PAL, 'affected', '')],
     'A house of the Kamboja line seized Gauḍa and the west of Bengal from the Pālas under Gopāla III or Vigrahapāla II; Mahīpāla I\'s Bangar grant speaks of the "usurpers" of his ancestral kingdom.',
     '甘蒲阇一系之家族于瞿波罗三世或毗揭罗诃波罗二世时自波罗手中夺取高达与孟加拉西部；摩诃波罗一世之班加尔赐地称之为其祖业之“篡位者”。'))
E(ev('Mahīpāla I\'s recovery of Bengal', '摩诃波罗一世收复孟加拉', 'evt.war', 978, 981, [(PAL, 'party', ''), (KMB, 'affected', '')],
     'Within three years of his accession Mahīpāla I recovered northern and eastern Bengal and his capital Gauḍa from the usurpers (Bangar grant).',
     '摩诃波罗一世即位三年内自篡位者手中收复北孟加拉、东孟加拉及都城高达（班加尔赐地）。'))
E(ev('Rājendra Cola\'s Gangetic expedition', '罗贞陀罗·朱罗之恒河远征', 'evt.invasion', 1021, 1023, [(CHO, 'party', ''), (SOM, 'affected', 'phase'), (KMB, 'affected', 'end'), (PAL, 'affected', ''), (CHA, 'affected', '')],
     'The armies of Rājendra Cola I marched through Odisha, sacked the Somavaṃśī capital, defeated Dharmapāla of Daṇḍabhukti, Raṇaśūra of southern Rāḍha, Govindacandra of Vaṅgāladeśa and Mahīpāla, and brought Ganges water to the south (Tirumalai inscription).',
     '罗贞陀罗·朱罗一世之军穿越奥里萨，劫掠苏摩王朝之都，击败丹达省之达磨波罗、南罗茶之罗那首罗、梵伽罗国之瞿频陀月及摩诃波罗，并携恒河之水南归（蒂鲁马莱铭文）。'))
E(ev('Śrīcandra\'s invasion of Kāmarūpa', '吉祥月入侵迦摩缕波', 'evt.invasion', 940, 960, [(CHA, 'party', ''), (PAK, 'affected', '')],
     'The Paschimbhag plate records Śrīcandra\'s conquest of Kāmarūpa, his army crossing the Lauhitya to the Puṣpabhadrā north of Guwahati.',
     '帕希姆巴格铜版载吉祥月征服迦摩缕波，其军渡罗希底耶河至古瓦哈提以北之花贤河。'))
E(ev('Karṇa\'s wars with the Pālas and the treaty mediated by Atiśa', '迦尔那与波罗之战及阿底峡斡旋之和约', 'evt.treaty', 1035, 1050, [(KLC, 'party', ''), (PAL, 'party', '')],
     'The Kalachuri Karṇa fought Nayapāla and later Vigrahapāla III; the first war ended in a treaty mediated by Atiśa, the second with Vigrahapāla III\'s marriage to Karṇa\'s daughter Yauvanaśrī.',
     '迦罗朱利之迦尔那先后与那耶波罗及毗揭罗诃波罗三世交战；第一次战争以阿底峡斡旋之和约告终，第二次以毗揭罗诃波罗三世娶迦尔那之女青春吉祥告终。'))
E(ev('Karṇa\'s invasion of Vaṅga', '迦尔那入侵梵伽', 'evt.invasion', 1048, 1050, [(KLC, 'party', ''), (CHA, 'affected', 'end')],
     'The Kalachuri Karṇa invaded Vaṅga before 1048–1049, probably ending the Candra dynasty; the Varmans who followed came in the train of his invasion.',
     '迦罗朱利之迦尔那于1048—1049年前入侵梵伽，或由此终结旃陀罗王朝；其后之跋摩随其入侵而来。'))
E(ev('Kaivarta revolt in Varendra', '伐楞陀罗之卡伊瓦尔塔起事', 'evt.revolt', 1070, 1082, [(PAL, 'affected', '')],
     'The samantas led by the Kaivarta Divya rose against Mahīpāla II, killed him and held Varendra under Divya, Rudok and Bhīma until Rāmapāla, helped by his feudatories, defeated and killed Bhīma.',
     '以卡伊瓦尔塔人迪毗耶为首之诸藩臣起而反摩诃波罗二世，杀之，并在迪毗耶、鲁多克与毗摩统治下据有伐楞陀罗，至罗摩波罗借诸藩臣之力败而杀毗摩止。'))
d.link_event('E01772', PAL, 'party', '', source=W)
d.link_event('E01801', PAL, 'party', '', source=W)
E(ev('Vijayasena\'s conquest of the Varman kingdom', '毗阇耶犀那征服跋摩王国', 'evt.invasion', 1145, 1150, [(SEN, 'party', ''), (VRB, 'affected', 'end')],
     'Vijayasena attacked Kauśāmbī and its king Govardhana and then overthrew Bhojavarman, taking Vikramapura.',
     '毗阇耶犀那攻憍赏弥及其王瞿伐弹那，继而推翻菩阇跋摩，取毗伽罗摩补罗。'))
E(ev('Vijayasena\'s defeat of Madanapāla', '毗阇耶犀那败摩陀那波罗', 'evt.invasion', 1155, 1161, [(SEN, 'party', ''), (PAL, 'affected', 'end')],
     'Vijayasena defeated Madanapāla and took Gauḍa and Varendra; the Pāla territory was annexed in full soon after.',
     '毗阇耶犀那败摩陀那波罗并取高达与伐楞陀罗；其后不久波罗之地尽为所并。'))
E(ev('Bakhtiyār Khaljī\'s capture of Navadvīpa', '巴赫蒂亚尔·卡尔吉攻取那婆提波', 'evt.invasion', 1204, 1204, [(SEN, 'affected', 'phase'), (KHB, 'party', 'start'), (PIT, 'affected', '')],
     'Muḥammad Bakhtiyār Khaljī surprised Lakṣmaṇasena at Navadvīpa (Ṭabaqāt-i Nāṣirī); the king fled to east Bengal and Bakhtiyār set up his seat at Lakhnauti.',
     '穆罕默德·巴赫蒂亚尔·卡尔吉于那婆提波突袭罗乞什摩那犀那（《纳西尔史话》）；国王逃往东孟加拉，巴赫蒂亚尔以拉赫纳乌提为驻地。'))
E(ev('Danuj Rāy\'s alliance with Balban', '达努杰·罗伊与巴尔班结盟', 'evt.treaty', 1281, 1281, [(DVB, 'party', ''), (DEL, 'party', '')],
     'Danuj Rāy of Sonargaon, identified with Daśarathadeva, undertook to guard the river route against Tughril Khan for the Delhi sultan Balban (Tārīkh-i Mubārak Shāhī).',
     '索纳尔冈之达努杰·罗伊（比定为达沙罗陀提婆）为德里苏丹巴尔班承担扼守河道以防图格里勒汗之责（《穆巴拉克沙史》）。'))
E(ev('Janamejaya I\'s intervention in the Bhauma-Kara succession', '阇那弭阇耶一世干预鲍玛-卡拉之继承', 'evt.succession', 893 + SH, 896 + SH, [(SOM, 'party', ''), (BKR, 'affected', '')],
     'With the help of her father, the Somavaṃśī Janamejaya I, Tribhuvana-Mahādevī II (Pṛthvī-Mahādevī) took the Bhauma-Kara throne against the claims of her husband\'s nephews, who set up rival courts.',
     '三界大天后二世（大地大天后）在其父苏摩王阇那弭阇耶一世之助下登鲍玛-卡拉王位，与其夫之侄争位，诸侄另立朝廷。'))
E(ev('Anantavarman Coḍagaṅga\'s conquest of Utkala', '阿南多跋摩·乔达甘加征服乌荼', 'evt.invasion', 1110, 1114, [(EGA, 'party', ''), (SOM, 'affected', 'end')],
     'The Eastern Gaṅga Anantavarman Coḍagaṅga conquered the coastal remnant of the last Somavaṃśī king Karṇadeva between Balasore and Puri.',
     '东恒伽之阿南多跋摩·乔达甘加征服苏摩末王迦尔那提婆在巴拉索尔与普里之间所余之海滨。'))
E(ev('Kīrtivarman I\'s destruction of the Nalas', '吉尔提跋摩一世摧毁那罗人', 'evt.invasion', 570, 575, [(CHL, 'party', ''), (NAL, 'affected', 'end')],
     'The Aihole inscription credits the Chalukya Kīrtivarman I with the destruction of the Nalas, the north-eastern neighbours of the Chalukyas.',
     '艾霍莱铭文将摧毁那罗人——遮娄其东北之邻——归功于遮娄其之吉尔提跋摩一世。'))
E(ev('Pṛthivīṣeṇa II\'s war with the Nalas', '波哩提毗犀那二世与那罗人之战', 'evt.war', 470, 480, [(VAK, 'party', ''), (NAL, 'affected', '')],
     'The Vākāṭaka Pṛthivīṣeṇa II restored the fortunes of his house by defeating the Nalas, who had taken Nandivardhana; Skandavarman later re-peopled the deserted Puṣkarī.',
     '伐迦陀迦之波哩提毗犀那二世击败曾取南提伐弹那之那罗人而重振家业；室建陀跋摩其后重新充实荒废之布什卡里。'))
E(ev('Umavarman\'s capture of Siṃhapura', '乌摩跋摩攻取僧伽补罗', 'evt.invasion', 455, 475, [(PTB, 'party', ''), (MAT, 'affected', 'end')],
     'The Pitṛbhakta Umavarman overthrew the Māṭhara Anantaśaktivarman and issued his later grants from Siṃhapura as lord of Kaliṅga, keeping the Māṭhara officer Mātṛvara.',
     '毕特里跋克塔之乌摩跋摩推翻摩吒罗之阿难多沙克提跋摩，以羯陵伽之主自僧伽补罗颁其后期赐地，留用摩吒罗之臣摩怛利伐罗。'))
EVS = [x for x in EVS if x]

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch tests)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Bhadra dynasty (Samataṭa)', '跋陀罗王朝（三摩呾吒）', 600, 650, 'i4', KHA,
   'A Brahmin house of Samataṭa in the first half of the 7th century of which "little is known": no king of its own record is known, the name rests on the "-bhadra" names of vassals and of the Nalanda scholar Śīlabhadra, and Paul identifies it with the Khaḍgas (I4) (S151 C059, recorded in S157)',
   '七世纪上半叶三摩呾吒之婆罗门家族，“所知甚少”：无一王见于自身之记载，其名仅凭附庸及那烂陀学者戒贤之“跋陀罗”名，保罗以之即佉陀伽（I4）（S151 C059，S157记录）')
XC('Kantideva of Harikela', '诃利鸡罗之甘底提婆', 850, 900, 'i4', CHA,
   'Mahārājādhirāja Kāntideva of Harikela is known from one copper plate (Chittagong, 9th century) naming his father and grandfather without royal titles; a single issuing ruler with no succession shown (as T-C7 and v1.49 R4) (S151 C071 test, recorded in S157)',
   '诃利鸡罗之王中之王甘底提婆仅见于一件铜版（吉大港，九世纪），所载其父与祖父无王号；仅一位颁赐之统治者，未见承续（同T-C7与v1.49 R4）（S151 C071之检验，S157记录）')
XC('Later Nalas of Rajim', '拉吉姆之后期那罗', 650, 750, 'i4', NAL,
   'Pṛthvīrāja, Virūparāja and Vilāsatuṅga of a family claiming descent from Nala are named in one undated Rajim inscription (7th or 8th century) recording a Viṣṇu temple; one record with no dated year and no territory shown (I4) (S151 C062 test, recorded in S157)',
   '自称那罗后裔之家族之波哩提毗罗阇、毗卢波罗阇与毗罗娑通伽仅见于一件无纪年之拉吉姆铭文（七或八世纪），记建毗湿奴庙；仅一件记载，无纪年亦未见其疆域（I4）（S151 C062之检验，S157记录）')
XC('Amarārya-kula and Rājarṣitulya-kula of Kosala', '憍萨罗之阿摩罗利耶家族与王仙等家族', 590, 620, 'i4', PDK,
   'The houses that held parts of Dakṣiṇa Kosala between the Śarabhapurīyas and the Pāṇḍuvaṃśīs are each known from one issuing ruler: Vyāghrarāja of the Amarārya-kula (Malhar plates) and Bhīmasena II of the Rājarṣitulya-kula, whose Arang plates (Gupta year 282, 601) give his genealogy (I4; v1.16) (recorded in S157)',
   '在舍罗婆补罗王朝与般度王朝之间据有南憍萨罗部分地区之诸家族各仅见一位颁赐之统治者：阿摩罗利耶家族之毗耶伽罗罗阇（马尔哈尔铜版）与王仙等家族之毗摩犀那二世，其阿朗铜版（笈多纪元282年，601年）载其世系（I4；v1.16）（S157记录）')
XC('Vāsiṣṭha dynasty (Kaliṅga)', '婆悉吒王朝（羯陵伽）', 450, 500, 'i4', PTB if A5 else None,
   'Anantavarman of Devapura and Piṣṭapura, who "acquired the kingdom by his own prowess", is the only Vāsiṣṭha king known from his own plates (Siripuram, Srungavarapukota); his father Prabhañjanavarman and grandfather Guṇavarman are named only there: a single issuing ruler (I4) (S151 C063 test, recorded in S157)',
   '提婆补罗与毕湿吒补罗之阿难多跋摩“以己之勇得国”，为唯一见于自身铜版（锡里普拉姆、斯伦加瓦拉普科塔）之婆悉吒王；其父钵罗槃阇那跋摩与祖父求那跋摩仅见于此：仅一位颁赐之统治者（I4）（S151 C063之检验，S157记录）')
if not A5:
    XC('Māṭhara dynasty (Kaliṅga)', '摩吒罗王朝（羯陵伽）', 375, 475, 'i4', None,
       'Śaktivarman, Prabhañjanavarman and Anantaśaktivarman issued plates dated only in regnal years, as lords of a Kaliṅga contested with the Vāsiṣṭhas and Pitṛbhaktas; with no dated year and overlapping claims, a span and a continuing state cannot be set (I4) (S157 D5 b; S151 C063)',
       '沙克提跋摩、钵罗槃阇那跋摩与阿难多沙克提跋摩所颁铜版仅以在位纪年，以与婆悉吒及毕特里跋克塔相争之羯陵伽之主自称；无纪年且所称重叠，无法确立跨度与延续之国家（I4）（S157 D5 b；S151 C063）')
    XC('Pitṛbhakta dynasty (Kaliṅga)', '毕特里跋克塔王朝（羯陵伽）', 425, 510, 'i4', None,
       'Umavarman, Nandaprabhañjanavarman and Caṇḍavarman issued plates dated only in regnal years from Siṃhapura and other seats, and their order is disputed; no span can be set (I4) (S157 D5 b; S151 C063)',
       '乌摩跋摩、难陀钵罗槃阇那跋摩与旃荼跋摩自僧伽补罗等地所颁铜版仅以在位纪年，其次序有争议；无法确立跨度（I4）（S157 D5 b；S151 C063）')
if not A4:
    XC('Kamboja-Pāla dynasty', '甘蒲阇-波罗王朝', 965, 1021, 'i4', PAL,
       'Rājyapāla, Nārāyaṇapāla and Nayapāla of the Kamboja line (Irda plate) and the Kambojānvaya Gauḍapati of the Dinajpur pillar held Gauḍa and Daṇḍabhukti for a time, but their records are undated, their sequence and extent uncertain and their origin unknown; the episode is kept in the Pāla span note (I4) (S157 D4 b; S151 C072)',
       '甘蒲阇一系之罗阇波罗、那罗延波罗与那耶波罗（伊尔达铜版）及迪纳杰布尔石柱之甘蒲阇系高达之主一度据有高达与丹达省，然其记载无纪年，次序与疆域不明，起源不详；此事记于波罗之跨度说明（I4）（S157 D4 b；S151 C072）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 10. administrations (W10): none

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(GAU, 'Gauda Kingdom', 'same', 'Q17076645', f'One snapshot 602–611 (90.6 thousand km²); this polity is c. {G0}–636 (date_check)', f'仅一快照602—611年（9.06万平方公里）；本政权为约{G0}—636年（date_check）')
CW(KHA, 'Khadga Dynasty', 'same', 'Q6398879', 'Snapshots 656–704 (90.4 thousand km²); this polity is c. 625–716 (date_check)', '快照656—704年（9.04万平方公里）；本政权为约625—716年（date_check）')
CW(PAL, 'Pala Empire', 'same', 'Q668412', 'Snapshots 750–1168 (77–1,362 thousand km²; the 825–839 polygons include claimed conquests); this polity is c. 750–1161 (date_check: Cliopatria runs to 1168)', '快照750—1168年（7.7万至136.2万平方公里；825—839年多边形含所称之征服）；本政权为约750—1161年（date_check：Cliopatria延至1168年）')
CW(SEN, 'Sena Dynasty', 'same', 'Q2428714', f'Snapshots 1072–1235 (254–258 thousand km² throughout, the whole of Bengal from the start); this polity is c. {1095 if A2 else 1070}–1230 (date_check)', f'快照1072—1235年（始终为25.4万至25.8万平方公里，自始即为全孟加拉）；本政权为约{1095 if A2 else 1070}—1230年（date_check）')
CW(CHA, 'Chandra Dynasty', 'same', 'Q5032034', 'Snapshots 900–1055 (76–77 thousand km²); this polity is c. 900–1050 (date_check: Cliopatria runs to 1055)', '快照900—1055年（7.6万至7.7万平方公里）；本政权为约900—1050年（date_check：Cliopatria延至1055年）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
RSRC = {GAU: 'enwiki;ei32_sircar_bengal', KHA: 'enwiki;banglapedia', PAL: 'enwiki;banglapedia', SEN: 'enwiki;banglapedia', VAN: 'ei23_vanga;banglapedia',
        SHA: 'enwiki;ei29_sircar_orissa', SHL: 'enwiki;ei29_sircar_orissa', NAL: 'enwiki;ei_mirashi_nala', DVS: 'banglapedia', CHA: 'enwiki;banglapedia',
        VRB: 'enwiki;banglapedia', DVB: 'enwiki;ei27_deva'}
if A5:
    RSRC[MAT] = RSRC[PTB] = 'enwiki;ei28_kalinga'
if not A3:
    RSRC[BKR] = 'enwiki;ei29_sircar_orissa'
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE, **f)
for pid in BATCH:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in BATCH:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S157 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
