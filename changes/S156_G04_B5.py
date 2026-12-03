"""S156 — S3-G04-B5: north, northwest and Kamarupa, 350–1026. PROPOSED 2026-11-15.
Report notes/sessions/2026-11-15-S156-G04-B5.md. Template: changes/S155_G04_B4.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the three Kamarupa dynasties (Varman P00181, Mlechchha P00279, Pala P00371), the Rai dynasty (P00227), the Chach dynasty
(P00275), the Kalachuris of Mahishmati (P00244), the Karkota (P00271) and Utpala (P00349) dynasties of Kashmir, the Hindu Shahis
(P00332), the Lawik dynasty (P00310), the Emirate of Multan (P00351) and the Licchavis of Nepal (P00213); adds (S151 screen): the
Varman dynasty of Kannauj and the Habbari emirate, with switches for the Ayudhas (D2) and Takka (D3). Records: the client kingdom of
Chakrayudha (i5_v1), the Mahanids of Sindan (i4) and the Ma'danids of Makran (i5_v3). Administrations (W10): none (the caliphal
province of Sind and the Ghaznavid conquests fall outside the polities' years or belong to G05/G06 polities).

Switches (recommendation first; see the report):
  D1 Varman (Kamarupa) start: 'a' c. 350 kept (Kamarupa named as a frontier kingdom outside Samudragupta's empire in the Allahabad
                  pillar; the genealogy's kings from Pushyavarman kept with estimated reigns) | 'b' c. 470 (Mahendravarman, the first
                  king in a contemporary record, the Umachal inscription of Surendravarman; v1.16), "Traditional (nominal) start: c. 350".
  D2 The Ayudhas of Kannauj: 'a' a polity of their own, c. 770–790 (they took Kannauj from the Varmans; ends when Dharmapala installed
                  Chakrayudha, I5 V1) | 'b' a phase of one Kingdom of Kannauj, c. 725–790 (v1.11: a new house on the same throne).
  D3 Takka (Taank kingdom): 'a' added c. 630–982 (named in dated records of Xuanzang, Hyecho, Sulaiman and the Hudud al-Alam; v1.42
                  R4 a test) | 'b' recorded i4 (a regional name; one ruler named; the continuity of one state is not shown).
  D4 Rai dynasty: 'a' kept c. 489–632, evidence tier B (the Chachnama tradition, supported by Xuanzang's Sindh and the coin series) |
                  'b' removed and recorded i4 (known only from a 13th-century text; no epigraphic, archaeological or numismatic record).
  D5 Licchavi start: 'a' c. 400 kept (Mānadeva I's inscription of 464 names three predecessors; LOC: the dynasty began in the late
                  4th century) | 'b' 464 (the first dated inscription), "Traditional (nominal) start: c. 400".

Run from the repo root:  python changes/S156_G04_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S156_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S156')
DATE = '2026-11-15'
W = 'enwiki'
SA = 'reg.south_asia'
VAR, MLE, PAK, RAI, CHA, KAL, KAR, UTP, HSH, LAW, MUL, LIC = ('P00181', 'P00279', 'P00371', 'P00227', 'P00275', 'P00244', 'P00271',
                                                                 'P00349', 'P00332', 'P00310', 'P00351', 'P00213')
LEGACY = [VAR, MLE, PAK, RAI, CHA, KAL, KAR, UTP, HSH, LAW, MUL, LIC]
if not A4:
    LEGACY.remove(RAI)
PUS, TSH, LOH, LGU = 'P00231', 'P00288', 'P01376', 'P00228'
TAG = ('S3-G04-B5 (S156): ', 'S3-G04-B5（S156）：')

# ------------------------------------------------------------------ sources
for args in [
        ('ei27_badaganga', 'Epigraphia Indica vol. 27 (N. K. Bhattasali, "Badaganga rock inscription of Bhutivarman"; read at jainqq.org and whatisindia.com)', 'https://jainqq.org/explore/032581/44', DATE,
         'Read (extracts): the inscription of Mahārājādhirāja Bhūtivarman is dated Gupta year 234 (553–554); Samataṭa, Ḍavāka and Kāmarūpa are named separately in the Allahabad pillar, Kāmarūpa a pratyanta (frontier) kingdom outside the regular boundary of Samudragupta\'s empire; Bhāskaravarman was fifth in descent from Bhūtivarman'),
        ('ei31_umachal', 'Epigraphia Indica vol. 31 (D. C. Sircar, "Umachal rock inscription of Surendravarman"; read at jainqq.org)', 'https://jainqq.org/explore/032585/107', DATE,
         'Read (extracts): the dynasty was founded by Pushyavarman (c. 350–74), followed by Samudravarman (c. 374–98), Balavarman (c. 398–422), Kalyāṇavarman (c. 422–46), Gaṇapativarman (c. 446–70), Mahendravarman (c. 470–94), Nārāyaṇavarman (c. 494–518) and Bhūtivarman (c. 518–42); Mahārājādhirāja Surendravarman of the inscription may be Mahendravarman'),
        ('ei32_salastambha', 'Epigraphia Indica vols. 29 and 32 (D. C. Sircar on the Sālastambha family and the Tezpur and Parbatiya records; read at whatisindia.com)', 'https://whatisindia.com/inscriptions/epigraphica_indica/vol32_1957-1958/sircar136.html', DATE,
         'Read (parts): Ratnapāla\'s charters ascribe 21 kings to the family of Sālastambha, whose accession cannot be dated; Harjaravarman\'s Hayunthal grant (second quarter of the 9th century) names Vijaya, Pālaka, Kumāra, Vajradeva, Harṣavarman and Balavarman as successors; the Tezpur rock inscription of Harjaravarman is dated Gupta year 510 (829); Tyāgasiṃha, the last, died without an heir and the subjects made Brahmapāla king'),
        ('ei32_yasovarman', 'Epigraphia Indica vol. 32, p. 108 (D. C. Sircar on the Nalanda inscription of Yaśovarman; read at jainqq.org)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_32/032586/153', DATE,
         'Read (extract): Yaśovarman sent an embassy to the Chinese emperor in 731, was defeated by Lalitāditya Muktāpīḍa of Kashmir (c. 726–60) about 733 and died in or shortly before 754; his reign c. 725–754 (Tripathi, History of Kanauj)'),
        ('loc_nepal', 'A. M. Savada (ed.), Nepal: A Country Study (Library of Congress, 1991), "The Early Kingdom of the Licchavis" (read at countrystudies.us)', 'https://countrystudies.us/nepal/5.htm', DATE,
         'Read (extract): the earliest Licchavi record, an inscription of Mānadeva I, dates from 464 and mentions three preceding rulers, suggesting that the dynasty began in the late fourth century; the last Licchavi inscription is of 733'),
        ('rehman_zalamkot', 'A. Rehman, "Date of the overthrow of Lagaturman, the last Turki Shahi ruler of Kabul" (on the Zalamkot bilingual inscription; read through a search extract of a review article)', '', DATE,
         'Read (extract): the Shahi era begins in 821–822 on the Zalamkot bilingual inscription, which revises the first Hindu Shahi ruler Kallar from 843–850 to 821–828'),
        ('baladhuri_futuh', 'al-Balādhurī, Futūḥ al-buldān (9th century), the chapter on Sind (trans. F. C. Murgotten 1924 and Elliot and Dowson; read in extracts)', '', DATE,
         'Read (extracts): ʿUmar ibn ʿAbd al-ʿAzīz al-Habbārī killed the governor ʿImrān ibn Mūsā during the strife between the Nizārī and Yamanī Arabs; al-Faḍl ibn Māhān, a freedman of the Banū Sāma, took Sindān, sent an elephant to al-Maʾmūn and prayed for him in his mosque; his son Muḥammad led seventy ships against the Meds; Māhān ibn al-Faḍl wrote to al-Muʿtaṣim and was killed by the Indians, who took Sindān'),
        ('cliopatria', 'Cliopatria v0.21 (Seshat Global History Databank)', 'https://github.com/Seshat-Global-History-Databank/cliopatria', DATE, '')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
def TIER(t, en, zh):
    return (f'Evidence tier {t} (I4 v1.24): {en}', f'证据等级{t}（I4 v1.24）：{zh}')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('religions', id='rel.ismaili_islam', en='Ismaili Islam', zh='伊斯兰教（伊斯玛仪派）', parent='rel.shia_islam', level='branch', source=W,
           note_en='The Ismaili school of Shia Islam (Fatimid daʿwa)', note_zh='什叶派之伊斯玛仪派（法蒂玛王朝之宣教）')
d.add_term('ethnic_groups', id='eth.kashmiri', en='Kashmiri', zh='克什米尔（印度-雅利安）', parent='eth.indo_aryan', level='people', source=W)
d.add_term('ethnic_groups', id='eth.bodo', en='Bodo-Kachari', zh='博多-卡恰里', parent='eth.sino_tibetan_peoples', level='people', source=W,
           note_en='Bodo, Mech, Dimasa and related peoples of the Brahmaputra valley', note_zh='布拉马普特拉河谷之博多、梅奇、迪马萨等族')
d.add_term('languages', id='lang.kashmiri', en='Kashmiri', zh='克什米尔语', parent='lang.indo_aryan', level='language', iso639_3='kas', glottocode='kash1277', source=W)
d.add_term('titles', id='title.mahasamanta', en='Mahāsāmanta', zh='大藩臣', gender='m', source=W,
           note_en='"Great feudatory": a high noble or chief minister ruling for a king (Amśuvarman of Nepal before he took the throne)', note_zh='“大封臣”：代君主执政之大贵族或首席大臣（尼泊尔之鸯输伐摩称王前）')
d.add_term('titles', id='title.dai', en='Dāʿī', zh='达伊（宣教师）', gender='m', source=W,
           note_en='Ismaili missionary-governor acting for the Fatimid imam', note_zh='代表法蒂玛伊玛目之伊斯玛仪派宣教长官')
for pid_, lat, lon, q, why in [('place.alor', '27.65', '68.983', 'Q4795587', 'Aror'), ('place.awantipora', '33.923', '75.013', 'Q584971', 'Awantipora'),
                              ('place.ghazni', '33.549', '68.423', 'Q173731', 'Ghazni'), ('place.kabul', '34.525', '69.178', 'Q5838', 'Kabul'),
                              ('place.lahore', '31.55', '74.344', 'Q11739', 'Lahore'), ('place.multan', '30.198', '71.47', 'Q185453', 'Multan'),
                              ('place.kathmandu', '27.71', '85.32', 'Q3037', 'Kathmandu'), ('place.parihaspore', '34.133', '74.633', 'Q17047837', 'Parihaspore')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason=f'coordinates and QID from the English Wikipedia API ({why}; S156)')
for pid_, lat, lon, why in [('place.harruppesvar', '26.628', '92.8', 'hand point at Tezpur (Dah Parbatiya)'), ('place.pragjyotishpura', '26.172', '91.746', 'hand point at Guwahati'),
                           ('place.mahishmati', '22.11', '75.35', 'hand point at Maheshwar, one of the proposed sites'), ('place.kamarupanagara', '26.2', '91.72', 'hand point at North Guwahati')]:
    d.set_term('places', pid_, lat=lat, lon=lon, source=W, reason=f'{why} (S156; Wikidata not requested)')
NEWPLACES = [('place.srinagar', 'Srinagara', '室利那揭罗', 'Srinagar', '斯利那加', 'IND', '34.09', '74.79', 'Q170115', 'Pravarapura-Srinagara, seat of the Karkota kings before Parihāsapura', '卡尔科塔诸王迁都波利诃娑补罗前之驻地钵罗婆罗补罗—室利那揭罗'),
             ('place.udabhandapura', 'Udabhāṇḍapura', '乌陀槃荼补罗', 'Hund', '洪德', 'PAK', '34.017', '72.431', 'Q3695597', 'Capital of the Hindu Shahis on the Indus after the loss of Kabul', '印度沙希失喀布尔后于印度河畔之都'),
             ('place.nandana', 'Nandana', '难陀那', 'Nandana fort (Salt Range)', '难达纳堡（盐岭）', 'PAK', '32.728', '73.236', 'Q6963180', 'Hindu Shahi capital after 1001', '1001年后印度沙希之都'),
             ('place.nagarkot', 'Nagarkot', '那揭罗科特', 'Kangra Fort', '康格拉堡', 'IND', '32.088', '76.258', 'Q6362859', 'Last refuge of the Hindu Shahis (1021–1026)', '印度沙希最后之据点（1021—1026年）'),
             ('place.gardez', 'Gardez', '加德兹', 'Gardez', '加德兹', 'AFG', '33.6', '69.217', 'Q467632', 'Seat of a Lawik branch, held to c. 977', '拉维克一支之驻地，守至约977年'),
             ('place.mansura', 'al-Manṣūra', '曼苏拉', 'Mansura (near Brahmanabad)', '曼苏拉（婆罗门纳巴德附近）', 'PAK', '25.881', '68.777', 'Q6751906', 'Capital of the Habbari emirs of Sindh', '信德哈巴里埃米尔之都'),
             ('place.durjaya', 'Durjayā', '难胜城', 'North Guwahati', '北古瓦哈提', 'IND', '26.19', '91.74', '', 'Capital founded by Ratnapāla of the Kamarupa Palas (hand point; Wikidata not requested)', '迦摩缕波波罗王朝之罗怛那波罗所建之都（手定坐标；未请求维基数据）')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, source=W, note_en=nen, note_zh=nzh)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields of the legacy polities
FIELDS = [(VAR, 'Varman dynasty', 'Q1109008', 'IND;BGD'), (MLE, 'Mlechchha dynasty', 'Q1144811', 'IND'), (PAK, 'Pala dynasty (Kamarupa)', 'Q1108420', 'IND'),
          (CHA, 'Chach dynasty', 'Q15156207', 'PAK'), (KAL, 'Kalachuris of Mahishmati', 'Q28062492', 'IND'),
          (KAR, 'Karkota dynasty', 'Q466433', 'IND;PAK'), (UTP, 'Utpala dynasty', 'Q1617123', 'IND'), (HSH, 'Hindu Shahis', 'Q4955540', 'PAK;AFG;IND'),
          (LAW, 'Lawik dynasty', 'Q96387084', 'AFG'), (MUL, 'Emirate of Multan', 'Q110442854', 'PAK'), (LIC, 'Licchavis of Nepal', 'Q3242360', 'NPL')]
if A4:
    FIELDS.append((RAI, 'Rai dynasty', 'Q16931424', 'PAK'))
for pid, en_, q, cc in FIELDS:
    d.set_polity(pid, enwiki=en_, wikidata=q, present_day_codes=cc, source=W)
d.set_polity(VAR, qualifier_en='Kamarupa', qualifier_zh='迦摩缕波', name_zh='跋摩王朝', source=W)
d.set_polity(MLE, qualifier_en='Kamarupa', qualifier_zh='迦摩缕波', name_zh='蔑戾车王朝', founder_en='Sālastambha', founder_zh='娑罗悉檀婆', source=W)
d.set_polity(PAK, qualifier_en='Kamarupa', qualifier_zh='迦摩缕波', name_zh='波罗王朝', founder_en='Brahmapāla', founder_zh='梵天波罗', source=W)
d.set_polity(KAL, name_en='Kalachuris of Mahishmati', name_zh='摩酰湿摩蒂迦罗朱利王朝', founder_en='Kṛṣṇarāja', founder_zh='黑天王', source=W)
d.set_polity(HSH, founder_en='Kallar (Kalarapāla)', founder_zh='迦罗（迦罗罗波罗）', source=W)
d.set_polity(LAW, evidence_tier='B', source=W)
d.set_polity(MUL, founder_en='Muḥammad ibn al-Qāsim ibn Munabbih', founder_zh='穆罕默德·本·卡西姆·本·穆纳比赫', source=W)
d.set_polity(LIC, founder_en='Vṛṣadeva' if A5 else 'Mānadeva I', founder_zh='毗利沙提婆' if A5 else '摩那提婆一世', name_zh='尼泊尔李查维王朝', source=W)
if A4:
    d.set_polity(RAI, evidence_tier='B', source=W)
NAMES = [(VAR, 'Bhauma-Naraka dynasty', '跋摩—那罗迦王朝', 'The dynasty\'s own genealogy from Naraka and Bhagadatta', '王朝自述出自那罗迦与福授之世系'),
         (MLE, 'Salastambha dynasty', '娑罗悉檀婆王朝', 'After the founder (Sircar\'s "family of Sālastambha")', '因始祖得名（瑟卡尔之“娑罗悉檀婆家族”）'),
         (PAK, 'Brahmapala dynasty', '梵天波罗王朝', 'After the founder; the third Kamarupa dynasty', '因始祖得名；迦摩缕波第三王朝'),
         (CHA, 'Brahmin dynasty of Sindh', '信德婆罗门王朝', 'After the founder Chach\'s caste', '因始祖查赤之种姓得名'),
         (KAL, 'Early Kalachuris', '前迦罗朱利', 'To distinguish them from the Kalachuris of Tripuri and Kalyani', '用以区别特里普里与卡利亚尼之迦罗朱利'),
         (KAR, 'Karkoṭa Empire', '卡尔科塔帝国', 'Cliopatria and some histories', 'Cliopatria及部分史书之称'),
         (HSH, 'Kabul Shahis', '喀布尔沙希', 'Al-Biruni\'s "Shahi of Kabul"; also Odi Shahis', '比鲁尼所称“喀布尔沙希”；亦称奥迪沙希'),
         (LAW, 'Anuk dynasty', '阿努克王朝', 'Variant reading of the name', '王朝名之异读'),
         (MUL, 'Banu Munabbih', '穆纳比赫家族', 'The house that ruled Multan to 959', '统治木尔坦至959年之家族'),
         (LIC, 'Licchavi kingdom', '李查维王国', 'Conventional name of the kingdom', '王国之通称')]
for pid, en, zh, nen, nzh in NAMES:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='disputed', sp='circa', ep='circa'):
    d.set_span(pid, 1, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
VARN = ('Traditional (nominal) start: c. 350 (Pushyavarman, known with his four successors only from the Dubi and Nidhanpur genealogy of Bhāskaravarman).',
        '传统（名义）起始：约350年（富沙跋摩，与其后四王仅见于婆什迦罗跋摩之杜比与尼丹普尔世系）。')
VT = TIER('A', 'first contemporary record c. 350 (the Allahabad pillar of Samudragupta names the king of Kāmarūpa among the frontier rulers); first dated record of the dynasty 553–554 (Badaganga inscription of Bhūtivarman).',
          '最早同时代记载约350年（沙摩陀罗笈多之阿拉哈巴德石柱列迦摩缕波王于边境诸王之中）；王朝最早有纪年之记载为553—554年（菩提跋摩之巴达甘加铭文）。')
VEND = ('Ends with Avantivarman, probably Bhāskaravarman\'s successor, overthrown by Sālastambha (c. 655; Kamarupa).', '终于疑为婆什迦罗跋摩继承者之阿槃底跋摩，为娑罗悉檀婆所推翻（约655年；英文维基“迦摩缕波”）。')
if A1:
    sspan(VAR, 350, 655, 'enwiki;ei27_badaganga;ei31_umachal',
          'the kingdom of Kāmarūpa (Prāgjyotiṣa) under the Varman house, from Pushyavarman (c. 350; S156 D1 a): the Allahabad pillar names Kāmarūpa, with Ḍavāka and Samataṭa, as a frontier (pratyanta) kingdom outside the regular boundary of Samudragupta\'s empire, a tributary but not a feudatory (R1 does not apply). The reigns of the first kings are Sircar\'s estimates of about 24 years a generation from the Dubi and Nidhanpur genealogy. ' + VEND[0] + ' ' + VT[0],
          '跋摩王族统治之迦摩缕波（东光国）王国，自富沙跋摩（约350年；S156 D1 a）起：阿拉哈巴德石柱列迦摩缕波与达婆迦、三摩呾吒为沙摩陀罗笈多帝国正式疆界外之边境王国，纳贡而非藩属（不适用R1）。早期诸王在位年为瑟卡尔据杜比与尼丹普尔世系按每代约24年所估。' + VEND[1] + VT[1])
else:
    sspan(VAR, 470, 655, 'enwiki;ei27_badaganga;ei31_umachal',
          'the kingdom of Kāmarūpa (Prāgjyotiṣa) under the Varman house, counted from Mahendravarman (c. 470; S156 D1 b), the first king in a contemporary record (the Umachal inscription of Mahārājādhirāja Surendravarman, identified with him by Sircar), who performed two horse sacrifices; his predecessors are known only from the 7th-century genealogy (v1.16). ' + VARN[0] + ' ' + VEND[0] + ' ' + VT[0],
          '跋摩王族统治之迦摩缕波（东光国）王国，自摩醯因陀罗跋摩（约470年；S156 D1 b）起计：首位见于同时代记载之王（王中之王苏连陀罗跋摩之乌玛查尔铭文，瑟卡尔比定为其人），曾两行马祭；其前诸王仅见于7世纪之世系（v1.16）。' + VARN[1] + VEND[1] + VT[1])
sspan(MLE, 655, 900, 'enwiki;ei32_salastambha',
      'the kingdom of Kāmarūpa under the family of Sālastambha, from his seizure of the throne after the Varmans (c. 655; the circumstances "cannot be determined", Sircar; the legacy start 650 overlapped Avantivarman\'s reign) to Tyāgasiṃha, the twenty-first king, who died without an heir (c. 900). Capital Hāruppeśvara (Tezpur). Only ten kings are known by name; the line between Sālastambha and Harjaravarman is obscure. ' + TIER('A', 'first contemporary record c. 733–759 (the Pashupati inscription of Jayadeva II of Nepal names his father-in-law Harṣadeva of the line of Bhagadatta, lord of Gauḍa, Oḍra, Kaliṅga and Kosala, identified with the Mlechchha king Harṣavarman); the dynasty\'s own records from 829 (Tezpur rock inscription of Harjaravarman, Gupta year 510).', '最早同时代记载约733—759年（尼泊尔阇耶提婆二世之帕舒帕蒂铭文载其岳父、福授一系之高达、乌荼、羯陵伽与憍萨罗之主曷利沙提婆，比定为蔑戾车王曷利沙跋摩）；本朝自身之记载始于829年（诃遮罗跋摩之提斯浦尔岩刻，笈多纪元510年）。')[0],
      '娑罗悉檀婆家族统治之迦摩缕波王国，自其于跋摩王朝后夺取王位（约655年；瑟卡尔：其情形“无从确定”；旧数据起于650年，与阿槃底跋摩在位重叠）起，至第二十一王底耶伽僧诃无嗣而终（约900年）止。都诃噜佩湿伐罗（提斯浦尔）。可知名之王仅十位；娑罗悉檀婆至诃遮罗跋摩间世系不明。' + TIER('A', '', '最早同时代记载约733—759年（尼泊尔阇耶提婆二世之帕舒帕蒂铭文载其岳父、福授一系之高达、乌荼、羯陵伽与憍萨罗之主曷利沙提婆，比定为蔑戾车王曷利沙跋摩）；本朝自身之记载始于829年（诃遮罗跋摩之提斯浦尔岩刻，笈多纪元510年）。')[1])
sspan(PAK, 900, 1100, 'enwiki;ei32_salastambha',
      'the kingdom of Kāmarūpa (Prāgjyotiṣa) under the Pāla house, from the election of Brahmapāla by the subjects after Tyāgasiṃha died without an heir (c. 900) to the invasion of Rāmapāla of the Bengal Palas (c. 1100), who made Timgyadeva governor; the later independent rule of Timgyadeva and Vaidyadeva (c. 1110–1140) is not counted here (see the report). Capitals Hāruppeśvara, then Durjayā and Kāmarūpanagara (North Guwahati). ' + TIER('A', 'first contemporary record c. 920–960 (copper plates of Ratnapāla, Bargaon and Sualkuchi).', '最早同时代记载约920—960年（罗怛那波罗之巴尔冈与苏阿尔库奇铜版）。')[0],
      '波罗王族统治之迦摩缕波（东光国）王国，自底耶伽僧诃无嗣而终后臣民推举梵天波罗（约900年）起，至孟加拉波罗之罗摩波罗入侵（约1100年）止，罗摩波罗以丁耶提婆为总督；其后丁耶提婆与毗底耶提婆之自立（约1110—1140年）不计于此（见报告）。先都诃噜佩湿伐罗，后都难胜城与迦摩缕波城（北古瓦哈提）。' + TIER('A', '', '最早同时代记载约920—960年（罗怛那波罗之巴尔冈与苏阿尔库奇铜版）。')[1])
if A4:
    sspan(RAI, 489, 632, 'enwiki',
          'the Rai kingdom of Sindh with its seat at Aror, as told in the Chachnama (a 13th-century Persian work from an earlier Arabic text): five kings in 144 years, the first three known only by name, Rai Sahiras II killed fighting an army of the Sasanian governor of Nimruz, and Rai Sahasi II, after whose death his secretary Chach took the throne (S156 D4 a). The start c. 489 is the Chachnama\'s count, set by the references after the Sasanian collapse in the east (484; the last Sasanian-type coins of Sindh bear the name Ranaditya Satya). Cunningham dated the kingdom to after 641, and Xuanzang\'s account of Sindh with its Śūdra king (c. 641) fits the Rais better than the Brahmin Chach, so the end is disputed. ' + TIER('B', 'no contemporary record within the first half; the Chachnama tradition, with support from Xuanzang\'s Sindh and the coin series of its last period.', '前半期无同时代记载；以《查赤纪》之传说为主，并有玄奘所记信度国及其末期钱币为佐证。')[0],
          '以阿洛尔为驻地之信德莱伊王国，据《查赤纪》（13世纪据更早阿拉伯文本之波斯文著作）：144年间五王，前三王仅知其名，莱伊·萨希拉斯二世战死于萨珊尼姆鲁兹总督之军，莱伊·萨哈西二世死后其书记查赤登位（S156 D4 a）。约489年之始年为《查赤纪》之计算，学者置于萨珊东方崩溃（484年；信德最后之萨珊式钱币铸有罗那迭多·萨蒂耶之名）之后。坎宁安定此国于641年之后，玄奘所记信度国之首陀罗王（约641年）亦更合于莱伊而非婆罗门查赤，故终年有争议。' + TIER('B', '', '前半期无同时代记载；以《查赤纪》之传说为主，并有玄奘所记信度国及其末期钱币为佐证。')[1])
sspan(CHA, 632, 712, 'enwiki',
      'the Brahmin dynasty of Sindh with its seat at Aror, from Chach\'s accession after the death of Rai Sahasi II (c. 632; the Chachnama) to the Umayyad conquest by Muḥammad ibn al-Qāsim and Dāhir\'s death at Aror (712). Members of the house (Jaisiṃha, Hullishāh) held parts of Sindh under the caliphate after 712; Jaisiṃha\'s recovery of Brahmanabad (c. 715–724) is not a span of its own (under a year of independent rule is not shown). ' + TIER('A', 'first contemporary record c. 641 (Xuanzang describes the kingdom of Sindh, Xindu, with its capital and its king).', '最早同时代记载约641年（玄奘记信度国及其都城与国王）。')[0],
      '以阿洛尔为驻地之信德婆罗门王朝，自莱伊·萨哈西二世死后查赤即位（约632年；《查赤纪》）起，至倭马亚之穆罕默德·本·卡西姆征服及达希尔战死于阿洛尔（712年）止。712年后王族成员（阇耶僧诃、胡利沙）于哈里发治下据有信德部分地区；阇耶僧诃收复婆罗门纳巴德（约715—724年）不另计跨度（其独立统治未见达一年）。' + TIER('A', '', '最早同时代记载约641年（玄奘记信度国及其都城与国王）。')[1], sp='circa', ep='')
sspan(KAL, 550, 625, 'enwiki',
      'the kingdom of the early Kalachuris with its seat at Mahiṣmatī, from Kṛṣṇarāja, the first known king (c. 550, after Yaśodharman\'s death and the end of the Vākāṭakas), to the loss of sovereignty to the Badami Chalukyas (Maṅgaleśa\'s invasion c. 600–610 and Pulakeśin II\'s conquest of "the three Mahārāṣṭras"; by 630 the Nashik country was Chalukya; end c. 625). Only three kings are known. ' + TIER('A', 'first contemporary record c. 550–575 (the silver coins of Kṛṣṇarāja with his name); first inscription 597 (Abhona plates of Śaṅkaragaṇa, Kalachuri year 347).', '最早同时代记载约550—575年（铸有黑天王之名之银币）；最早铭文为597年（商羯罗伽那之阿波那铜版，迦罗朱利纪元347年）。')[0],
      '以摩酰湿摩蒂为驻地之前迦罗朱利王国，自首位可知之王黑天王（约550年，耶输达曼死后、伐迦陀迦告终后）起，至失主权于巴达米遮娄其（摩诃迦黎舍约600—610年之入侵，补罗稽舍二世征服“三摩诃剌侘”；630年时纳西克一带已属遮娄其；约625年终）止。可知之王仅三位。' + TIER('A', '', '最早同时代记载约550—575年（铸有黑天王之名之银币）；最早铭文为597年（商羯罗伽那之阿波那铜版，迦罗朱利纪元347年）。')[1])
sspan(KAR, 625, 855, 'enwiki',
      'the kingdom of Kashmir under the Karkota house, from Durlabhavardhana (c. 625, Kalhana\'s chronology; Witzel corrects the dynasty\'s dates by about 25 years) to Avantivarman\'s deposition of the last puppet king Utpalāpīḍa (c. 855). From Cippaṭajayāpīḍa\'s death (c. 844) the brothers of his mother (Utpala and his kin) held power through Karkota puppet kings; the house kept the throne, so the polity runs to 855 (v1.10). Lalitāditya\'s conquests are known chiefly from Kalhana and are disputed. ' + TIER('A', 'first contemporary record 631–633 (Xuanzang in Kashmir); embassies to the Tang from 713 (Tang shu).', '最早同时代记载631—633年（玄奘在迦湿弥罗）；713年起遣使唐朝（《唐书》）。')[0],
      '卡尔科塔王族统治之克什米尔王国，自陀罗婆伐弹那（约625年，迦尔诃那之年代；维策尔以约25年修正其年代）起，至阿槃底跋摩废黜末代傀儡王优钵罗毕陀（约855年）止。自质波吒阇耶毕陀死（约844年）后，其母之兄弟（优钵罗等）借卡尔科塔傀儡王掌权；王位仍在王族，故政权延至855年（v1.10）。罗利多迭多之征服主要见于迦尔诃那，有争议。' + TIER('A', '', '最早同时代记载631—633年（玄奘在迦湿弥罗）；713年起遣使唐朝（《唐书》）。')[1])
sspan(UTP, 855, 1003, 'enwiki',
      'the kingdom of Kashmir from Avantivarman\'s accession (c. 855) to the death of Queen Diddā (1003), when her nephew Saṅgrāmarāja of Lohara began a new dynasty. The throne passed through several houses (Avantivarman\'s family to 939, the Brahmin Yaśaskara elected in 939, Parvagupta\'s family from 949) by internal takeover, so they are phases (v1.11). Kalhana\'s Rajatarangini (book 5–6) gives the chronology. ' + TIER('A', 'first contemporary record 855–883 (coins of Avantivarman; the works of Ānandavardhana at his court).', '最早同时代记载855—883年（阿槃底跋摩之钱币；其宫廷欢增之著作）。')[0],
      '克什米尔王国，自阿槃底跋摩即位（约855年）起，至王后狄达去世（1003年）、其侄罗诃罗之僧伽罗摩罗阇开创新王朝止。王位经数个家族（阿槃底跋摩家族至939年，939年推举之婆罗门耶舍什迦罗，949年起钵罗婆笈多家族）以内部更替相传，故为阶段（v1.11）。迦尔诃那《王河》（第5—6卷）载其年代。' + TIER('A', '', '最早同时代记载855—883年（阿槃底跋摩之钱币；其宫廷欢增之著作）。')[1], sp='circa', ep='')
sspan(HSH, 822, 1026, 'enwiki;rehman_zalamkot',
      'the kingdom of the Hindu (Kabul, Odi) Shahis, from Kallar\'s overthrow of Lagaturman, the last Turk Shahi (c. 822, the epoch of the Shahi era of the Zalamkot inscription; Rehman), to the death of Bhīmapāla and the end of resistance to Mahmud of Ghazni (1026). Kabul was lost to the Saffarids (870–c. 880) and finally c. 964; the capital moved to Udabhāṇḍapura (Hund), then Nandana (1002), Lahore (1015) and Nagarkot (1021). Kamalavarman (Toramāṇa), a son of Lalliya, was installed by Gopālavarman of Kashmir (903): a prince of the house, so investiture, not a gap. ' + TIER('A', 'first contemporary record 822 (the Shahi era of the Zalamkot bilingual inscription); al-Biruni\'s list (c. 1030) for the order of kings.', '最早同时代记载822年（扎拉姆科特双语铭文之沙希纪元）；王序据比鲁尼之王表（约1030年）。')[0],
      '印度（喀布尔、奥迪）沙希王国，自迦罗推翻末代突厥沙希拉伽图尔曼（约822年，扎拉姆科特铭文沙希纪元之元年；雷曼）起，至毗摩波罗之死及抗击伽色尼之马哈茂德告终（1026年）止。喀布尔先失于萨法尔（870—约880年），约964年终失；都城先后迁至乌陀槃荼补罗（洪德）、难陀那（1002年）、拉合尔（1015年）与那揭罗科特（1021年）。罗利耶之子迦摩罗跋摩（头罗曼）由克什米尔之牛护跋摩扶立（903年）：属王族之受封，不计为中断。' + TIER('A', '', '最早同时代记载822年（扎拉姆科特双语铭文之沙希纪元）；王序据比鲁尼之王表（约1030年）。')[1], cert='probable', sp='circa', ep='')
sspan(LAW, 750, 977, 'enwiki',
      'the Lawik (Anuk) rulers of Ghazni and Gardez, from Wujwir Lawik (c. 750) to the end of the line at Gardez (c. 977), when Sabuktigin took Ghazni and the last Lawik fell at Charkh. Khanan Lawik converted to Islam c. 782 and apostatised; Abu Mansur Aflah was made tributary by Ya\'qub ibn al-Layth (877), and thereafter the house is thought to have ruled under Hindu Shahi suzerainty, but it fought its own wars against Alp-Tegin and Böritigin with Shahi help (962–977), so this is not a dependency gap (I5 V3). Ghazni was lost in 962 and briefly recovered (c. 965); Gardez was held to c. 977. ' + TIER('B', 'no contemporary record within the first half; known from later works (Gardizi\'s Zayn al-akhbar, Juzjani, Nizam al-Mulk, Shabankara\'i).', '前半期无同时代记载；见于后世著作（加尔迪齐《消息的装饰》、朱兹贾尼、尼扎姆·穆尔克、沙班卡拉伊）。')[0],
      '加兹尼与加德兹之拉维克（阿努克）统治者，自乌吉维尔·拉维克（约750年）起，至加德兹一系告终（约977年）止，其时萨布克提金取加兹尼，末代拉维克战死于恰尔赫。哈南·拉维克约782年皈依伊斯兰教后又叛教；阿布·曼苏尔·阿夫拉赫877年为叶尔孤卜·本·莱斯降为纳贡者，此后王族据信奉印度沙希为宗主，然仍在沙希援助下与阿尔普特勤及博里特勤自行交战（962—977年），故不计为依附中断（I5 V3）。962年失加兹尼，约965年一度收复；加德兹守至约977年。' + TIER('B', '', '前半期无同时代记载；见于后世著作（加尔迪齐《消息的装饰》、朱兹贾尼、尼扎姆·穆尔克、沙班卡拉伊）。')[1])
sspan(MUL, 861, 1010, 'enwiki',
      'the emirate of Multan, independent of the Abbasid governors from the anarchy at Samarra (861) under the Banū Munabbih (Banū Sāma), who kept the caliph\'s name in the prayer (I1, nominal suzerainty, v1.49), then (959) under the Fatimid dāʿī Jalam ibn Shayban and (c. 985) under Ḥamīd and his grandson Abu\'l-Fatḥ Dāʾūd, pledged to the Fatimids; internal takeovers, so phases (v1.11). Ends with Mahmud of Ghazni\'s capture of Multan and Dāʾūd\'s imprisonment (1010); from 1006 Dāʾūd held the city as Mahmud\'s tributary, not stored as a gap (under five years, and he rebelled in 1010). Nominal start: 855 (Munabbih\'s rise under the Abbasid caliphate). ' + TIER('A', 'first contemporary record c. 903 (Ibn Rusta reports a well-established emirate at Multan); al-Masudi (after 912) and the coins of Muḥammad ibn al-Qāsim ibn Munabbih (Mihiradeva) name the rulers.', '最早同时代记载约903年（伊本·鲁斯塔记木尔坦有稳固之埃米尔国）；麦斯欧迪（912年后）与穆罕默德·本·卡西姆·本·穆纳比赫之钱币（“密希罗天”）载其统治者。')[0],
      '木尔坦埃米尔国，自萨迈拉之乱（861年）起脱离阿拔斯总督而独立，先由穆纳比赫（萨马）家族统治，祈祷中仍诵哈里发之名（I1，名义宗主权，v1.49），959年后由法蒂玛之达伊贾拉姆·本·谢班、约985年后由哈米德及其孙阿布·法特赫·达乌德统治，奉法蒂玛为宗；均属内部更替，故为阶段（v1.11）。终于伽色尼之马哈茂德攻取木尔坦并囚达乌德（1010年）；自1006年起达乌德以马哈茂德纳贡者身份据城，不计为中断（不足五年，且于1010年反叛）。名义起始：855年（穆纳比赫于阿拔斯哈里发治下兴起）。' + TIER('A', '', '最早同时代记载约903年（伊本·鲁斯塔记木尔坦有稳固之埃米尔国）；麦斯欧迪（912年后）与穆罕默德·本·卡西姆·本·穆纳比赫之钱币（“密希罗天”）载其统治者。')[1])
LT = TIER('A', 'first contemporary record 464 (the Changu Narayan pillar inscription of Mānadeva I, which names his three predecessors).', '最早同时代记载464年（摩那提婆一世之昌古那拉扬石柱铭文，载其前三王）。')
LEND = ('The last inscription is of 733 (Jayadeva II); the kings to Mānadeva IV (879) are known from colophons and later chronicles; the Nepal era begins in 879, and the Thakuri kings follow.',
        '末件铭文为733年（阇耶提婆二世）；至摩那提婆四世（879年）诸王见于写本题记与后世编年；尼泊尔纪元始于879年，其后为塔库里诸王。')
LTIB = ('Tibetan backing of Narendradeva\'s restoration (643) is investiture of a prince of the house, and the kings kept their own embassies to the Tang (647, 651), so there is no dependency gap.',
        '吐蕃支持那连陀罗提婆复位（643年）属王族之受封，且诸王自行遣使唐朝（647、651年），故无依附中断。')
if A5:
    sspan(LIC, 400, 879, 'enwiki;loc_nepal',
          'the Licchavi kingdom of the Kathmandu Valley, from Vṛṣadeva (c. 400; S156 D5 a): Mānadeva I\'s inscription of 464 names his father Dharmadeva, grandfather Śaṅkaradeva and great-grandfather Vṛṣadeva and their deeds, so the dynasty began in the late 4th century (LOC). Between c. 605 and 643 the mahāsāmanta Aṃśuvarman and then the Ābhīra Guptas held power, Aṃśuvarman taking the royal style (internal takeovers, phases). ' + LTIB[0] + ' ' + LEND[0] + ' Traditional (nominal) start: 185 (Jayavarmā, of a Kushan-period inscription; his Licchavi descent is disputed). ' + LT[0],
          '加德满都谷地之李查维王国，自毗利沙提婆（约400年；S156 D5 a）起：摩那提婆一世464年铭文载其父达磨提婆、祖父商羯罗提婆与曾祖毗利沙提婆及其事迹，故王朝始于4世纪末（美国国会图书馆）。约605至643年间大藩臣鸯输伐摩及阿毗罗笈多先后掌权，鸯输伐摩并称王号（内部更替，为阶段）。' + LTIB[1] + LEND[1] + '传统（名义）起始：185年（贵霜时期铭文之阇耶跋摩；其是否李查维有争议）。' + LT[1])
else:
    sspan(LIC, 464, 879, 'enwiki;loc_nepal',
          'the Licchavi kingdom of the Kathmandu Valley, counted from Mānadeva I\'s first dated inscription (464; S156 D5 b): his three predecessors are known only from his genealogy (v1.16). Between c. 605 and 643 the mahāsāmanta Aṃśuvarman and then the Ābhīra Guptas held power, Aṃśuvarman taking the royal style (internal takeovers, phases). ' + LTIB[0] + ' ' + LEND[0] + ' Traditional (nominal) start: c. 400 (Vṛṣadeva, Mānadeva I\'s great-grandfather). ' + LT[0],
          '加德满都谷地之李查维王国，自摩那提婆一世首件有纪年之铭文（464年；S156 D5 b）起计：其前三王仅见于其世系（v1.16）。约605至643年间大藩臣鸯输伐摩及阿毗罗笈多先后掌权，鸯输伐摩并称王号（内部更替，为阶段）。' + LTIB[1] + LEND[1] + '传统（名义）起始：约400年（毗利沙提婆，摩那提婆一世之曾祖）。' + LT[1], sp='')

# ------------------------------------------------------------------ 3. adds (S151 screen and batch tests; spans circa and disputed)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', ''), tier='A', reason='added (S151 screen)'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': tier, 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B5 (S156): ' + reason)
    ADDS[key] = pid
    return pid
def one(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'The whole polity: ' + nen, '政权全期：' + nzh)]

VK_T = TIER('A', 'first contemporary record 731 (Yaśovarman\'s embassy to the Tang court); the Gauḍavaho of his court poet Vākpati and the Nalanda inscription of his reign.', '最早同时代记载731年（耶输跋摩遣使唐廷）；其宫廷诗人婆迦波提之《高达之死》及其在位时之那烂陀铭文。')
VK_P = [P(725, 752, 'Reign of Yaśovarman', '耶输跋摩时期',
          'From Yaśovarman\'s rise at Kanyakubja (c. 725): his embassy to the Tang (731), the campaign of the Gauḍavaho against the king of Gauḍa and Magadha, the alliance and then war with Lalitāditya of Kashmir (c. 733–740), Bhavabhūti and Vākpati at his court, until his death (c. 752).',
          '自耶输跋摩崛起于曲女城（约725年）起：遣使唐朝（731年），《高达之死》所记征伐高达与摩揭陀王，与克什米尔之罗利多迭多先盟后战（约733—740年），薄婆菩提与婆迦波提在其宫廷，至其去世（约752年）止。'),
        P(752, 770, 'Āma, Dunduka and Bhoja', '阿摩、顿杜迦与菩阇',
          'From Yaśovarman\'s death (c. 752): the weak reigns of Āma, Dunduka and Bhoja known from Jain chronicles, until the Ayudhas took Kannauj (c. 770).',
          '自耶输跋摩去世（约752年）起：见于耆那教编年之阿摩、顿杜迦与菩阇诸弱主，至阿瑜陀王朝夺取曲女城（约770年）止。')]
AY_P = P(770, 790, 'Ayudha kings of Kannauj', '曲女城阿瑜陀诸王',
         'From Vajrāyudha\'s seizure of Kannauj from the Varmans (c. 770): Vajrāyudha and Indrāyudha, Jayāpīḍa of Kashmir\'s raid, Vatsarāja\'s and Dhruva\'s invasions of the Doab, until Dharmapāla of the Palas deposed Indrāyudha and installed Cakrāyudha as his vassal (c. 790).',
         '自金刚阿瑜陀自跋摩王朝手中夺取曲女城（约770年）起：金刚阿瑜陀与因陀罗阿瑜陀，克什米尔阇耶毕陀之袭扰，筏蹉罗阇与陀鲁婆入侵河间地，至波罗之达摩波罗废因陀罗阿瑜陀并立斫羯罗阿瑜陀为其附庸（约790年）止。')
if A2:
    VKA = ADD('VKA', 'Varman dynasty', '跋摩王朝', 725, 770, 'IND', 'enwiki;ei32_yasovarman', 'Varman dynasty (Kannauj)', 'Q104880990', ('Yaśovarman', '耶输跋摩'),
              'the kingdom of Kannauj under Yaśovarman (c. 725–752; EI 32: c. 725–754) and his successors Āma, Dunduka and Bhoja, after about eighty years in which no king of Kannauj is known since Harsha\'s death (647). Yaśovarman\'s conquests in the Gauḍavaho are exaggerated, and after his defeat by Lalitāditya (c. 733–740) he may have kept his throne after a nominal acknowledgement (Tripathi), not stored as a gap. Ends when the Ayudhas took Kannauj (c. 770; S156 D2 a). ' + VK_T[0],
              '耶输跋摩（约725—752年；《印度碑铭集》第32卷：约725—754年）及其后继者阿摩、顿杜迦与菩阇统治之曲女城王国；此前自戒日王死（647年）后约八十年间不知曲女城有王。《高达之死》所记耶输跋摩之征服有所夸大；其为罗利多迭多所败（约733—740年）后或仅名义称臣而保有王位（特里帕蒂），不计为中断。终于阿瑜陀王朝夺取曲女城（约770年；S156 D2 a）。' + VK_T[1],
              VK_P, qual=('Kannauj', '曲女城'))
    AYU = ADD('AYU', 'Ayudha dynasty', '阿瑜陀王朝', 770, 790, 'IND', 'enwiki', 'Ayudha dynasty', 'Q104878269', ('Vajrāyudha', '金刚阿瑜陀'),
              'the kingdom of Kannauj under Vajrāyudha (c. 770–783) and Indrāyudha (from 783), who took the city from the Varman Bhoja (S156 D2 a: a new house from outside, as enwiki has it, so a new polity). The Jain Harivaṃśa of 783 names Indrāyudha as ruling the north. Vatsarāja of the Pratiharas made Indrāyudha acknowledge him (c. 785), and Dharmapāla of the Palas deposed him and installed his brother Cakrāyudha as a vassal at a durbar in Kannauj (c. 790): the end (I5 V1). Cakrāyudha\'s client kingdom (c. 790–816, to Nāgabhaṭa II\'s conquest) is recorded i5_v1. ' + TIER('A', 'first contemporary record 783 (the Jain Harivaṃśa of Jinasena names Indrāyudha), within 25 years of the midpoint (780): borderline, decided A because the record is contemporary and the polity is short.', '最早同时代记载783年（耆那犀那之耆那教《诃利世系》载因陀罗阿瑜陀），距中点（780年）在25年以内：属边界情形，因记载属同时代且政权短暂，定为A。')[0],
              '金刚阿瑜陀（约770—783年）与因陀罗阿瑜陀（783年起）统治之曲女城王国，二人自跋摩王朝之菩阇手中夺取该城（S156 D2 a：依英文维基为外来新王族，故为新政权）。783年之耆那教《诃利世系》载因陀罗阿瑜陀统治北方。普拉蒂哈拉之筏蹉罗阇使因陀罗阿瑜陀称臣（约785年），波罗之达摩波罗废之，并于曲女城朝会立其弟斫羯罗阿瑜陀为附庸（约790年）：政权终结（I5 V1）。斫羯罗阿瑜陀之附庸王国（约790—816年，至那伽跋吒二世征服）记为i5_v1。' + TIER('A', '', '最早同时代记载783年（耆那犀那之耆那教《诃利世系》载因陀罗阿瑜陀），距中点（780年）在25年以内：属边界情形，因记载属同时代且政权短暂，定为A。')[1],
              one(770, 790, AY_P['name_en'], AY_P['name_zh'], AY_P['note_en'], AY_P['note_zh']), reason='added (S151 C069 test, S156 D2 a)')
else:
    VKA = ADD('VKA', 'Kingdom of Kannauj', '曲女城王国', 725, 790, 'IND', 'enwiki;ei32_yasovarman', 'Varman dynasty (Kannauj)', 'Q104880990', ('Yaśovarman', '耶输跋摩'),
              'the kingdom of Kannauj from Yaśovarman\'s rise (c. 725; EI 32: c. 725–754) through his successors Āma, Dunduka and Bhoja and the Ayudha kings Vajrāyudha and Indrāyudha, who took the throne c. 770 (S156 D2 b: a new house on the same throne, v1.11), until Dharmapāla of the Palas deposed Indrāyudha and installed Cakrāyudha as his vassal (c. 790; I5 V1). Cakrāyudha\'s client kingdom (c. 790–816) is recorded i5_v1. ' + VK_T[0],
              '曲女城王国，自耶输跋摩崛起（约725年；《印度碑铭集》第32卷：约725—754年）起，经其后继者阿摩、顿杜迦与菩阇，及约770年即位之阿瑜陀诸王金刚阿瑜陀与因陀罗阿瑜陀（S156 D2 b：同一王位上之新王族，v1.11），至波罗之达摩波罗废因陀罗阿瑜陀并立斫羯罗阿瑜陀为附庸（约790年；I5 V1）止。斫羯罗阿瑜陀之附庸王国（约790—816年）记为i5_v1。' + VK_T[1],
              VK_P + [AY_P])
    AYU = None
HB_T = TIER('A', 'first contemporary record c. 861–884 (coins of ʿUmar ibn ʿAbd al-ʿAzīz from Mansura; al-Yaʿqubi and al-Baladhuri in the 9th century).', '最早同时代记载约861—884年（曼苏拉所出欧麦尔·本·阿卜杜勒-阿齐兹之钱币；9世纪之叶尔孤比与拜拉祖里）。')
HAB = ADD('HAB', 'Habbari emirate', '哈巴里埃米尔国', 861, 1026, 'PAK', 'enwiki;baladhuri_futuh', 'Habbari dynasty', 'Q5636647', ('ʿUmar ibn ʿAbd al-ʿAzīz al-Habbārī', '欧麦尔·本·阿卜杜勒-阿齐兹·哈巴里'),
          'the Arab emirate of Sindh with its capital at al-Manṣūra (from 883), from ʿUmar ibn ʿAbd al-ʿAzīz al-Habbārī\'s independence after al-Mutawakkil\'s death (861), keeping the caliph\'s name in the Friday prayer (I1, nominal Abbasid suzerainty, v1.49), to Mahmud of Ghazni\'s sack of Mansura on his return from Somnath (1026). The emirate ruled from the sea to Aror, with a subordinate Hindu raja at Aror; Turan (Khuzdar) broke away at the end of the 9th century. The statement that it passed under the Saffarids and Samanids is not supported by the sources read. Nominal start: 854 (ʿUmar appointed governor of Sind by al-Mutawakkil, after holding the province de facto from 842). ' + HB_T[0],
          '以曼苏拉（883年起）为都之信德阿拉伯埃米尔国，自穆塔瓦基勒死后欧麦尔·本·阿卜杜勒-阿齐兹·哈巴里独立（861年）起——聚礼祈祷仍诵哈里发之名（I1，名义上之阿拔斯宗主权，v1.49）——至伽色尼之马哈茂德自索姆纳特返程洗劫曼苏拉（1026年）止。埃米尔国自海滨辖至阿洛尔，阿洛尔有臣属之印度王公；图兰（胡兹达尔）于9世纪末分离。其曾归萨法尔与萨曼之说未见于所读史料。名义起始：854年（欧麦尔于842年起实际据有该省后，经穆塔瓦基勒任命为信德总督）。' + HB_T[1],
          [P(861, 943, 'ʿUmar, ʿAbdallāh and ʿUmar II', '欧麦尔、阿卜杜拉与欧麦尔二世',
             'From ʿUmar ibn ʿAbd al-ʿAzīz\'s independence (861): the capital at al-Manṣūra (883), the caravan trade from Persia through the city, the coinage of the emirs, al-Masudi\'s visit under ʿUmar II, until the accession of Muḥammad ibn ʿAbdallāh (c. 943).',
             '自欧麦尔·本·阿卜杜勒-阿齐兹独立（861年）起：都曼苏拉（883年），波斯商队经此城，诸埃米尔之钱币，欧麦尔二世时麦斯欧迪来访，至穆罕默德·本·阿卜杜拉即位（约943年）止。'),
           P(943, 1026, 'Later Habbari emirs', '后期哈巴里诸埃米尔',
             'From the accession of Muḥammad ibn ʿAbdallāh (c. 943): the Zahiri school at Mansura (al-Maqdisi, 985), Ismaili missionaries in Sindh, the refugees from Multan after 1005, until Mahmud of Ghazni\'s sack of Mansura (1026).',
             '自穆罕默德·本·阿卜杜拉即位（约943年）起：曼苏拉之扎希里派（穆卡达西，985年），伊斯玛仪派宣教士入信德，1005年后木尔坦难民南来，至伽色尼之马哈茂德洗劫曼苏拉（1026年）止。')])
TAK = None
if A3:
    TAK = ADD('TAK', 'Taank kingdom', '磔迦国', 630, 982, 'PAK;IND', 'enwiki', 'Taank Kingdom', 'Q110442770', ('', ''),
              'the kingdom of Takka (Ṭakkadeśa) in the Punjab between the Beas and the Indus, with its capital at Sāgala (Sialkot), included under the v1.42 test for polities known from foreign records (S156 D3 a): Xuanzang describes it with its vassals Multan and Parvata (c. 631–633; 磔迦), Hyecho visits it (c. 725; 吒社), the Akhbār al-Ṣīn wa\'l-Hind reports its king at peace with the Arabs and the Rashtrakutas (851), al-Masudi (915) and the Hudud al-Alam (982) name it. Span from the first to the last dated record (floruit). Kalhana\'s Alakhāna, a Gurjara king attacked by Śaṅkaravarman of Kashmir (c. 902), is taken by enwiki as a prince of Ṭakkadeśa; Goetz\'s view of it as a Pratihara buffer vassal is not supported by a dated record, so no gap is stored. ' + TIER('A', 'first contemporary record c. 631–633 (Xuanzang\'s Da Tang Xiyu ji).', '最早同时代记载约631—633年（玄奘《大唐西域记》）。')[0],
              '旁遮普毗湿河与印度河间之磔迦国（吒迦地），都奢羯罗（锡亚尔科特），依v1.42外国记载所见政权之标准列入（S156 D3 a）：玄奘记其国及属国木尔坦与钵伐多（约631—633年；磔迦），慧超至其地（约725年；吒社），《中国印度见闻录》记其王与阿拉伯人及罗湿陀罗拘陀和睦（851年），麦斯欧迪（915年）与《世界境域志》（982年）亦载其名。跨度自首件至末件有纪年之记载（在位可考）。迦尔诃那所记为克什米尔商羯罗跋摩所攻之瞿折罗王阿罗迦那（约902年），英文维基以为吒迦地之王；戈茨以其为普拉蒂哈拉之缓冲附庸，无有纪年之记载为据，不记中断。' + TIER('A', '', '最早同时代记载约631—633年（玄奘《大唐西域记》）。')[1],
              [P(630, 982, 'Kingdom of Ṭakkadeśa', '吒迦地王国',
                 'Long phase: the kingdom is known only from the notices of travellers and geographers, with no datable turning point inside the span (§1a Ph5). The whole polity: Xuanzang\'s Takka with its vassals, Hyecho\'s Buddhist king, the Arab accounts of a peaceful kingdom, Alakhāna\'s war with Kashmir (c. 902), until the last notice in the Hudud al-Alam (982).',
                 '长阶段：此国仅见于行旅与地理家之记载，跨度内无可确定年代之转折（§1a Ph5）。政权全期：玄奘所记磔迦及其属国，慧超所记信佛之王，阿拉伯记载之和平王国，阿罗迦那与克什米尔之战（约902年），至《世界境域志》之末次记载（982年）止。')],
              reason='added (S151 C074 test, S156 D3 a)')
    for sp_ in d.t['spans']:
        if sp_['polity_id'] == TAK:
            sp_['start_precision'] = 'circa'; sp_['end_precision'] = 'circa'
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
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p, ent='Cliopatria'):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: {ent} polygon {snap}, {a} thousand km². ' + POPN[0], f'面积：{ent} {snap}多边形，{a}千平方公里。' + POPN[1])
SPEC = {}
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Varman dynasty of Kamarupa (P00181)
VR = []
if A1:
    VR.append(X3(350, 470, 'Pushyavarman to Gaṇapativarman', '富沙跋摩至伽那钵底跋摩',
                 'From Pushyavarman (c. 350): a frontier kingdom named in Samudragupta\'s Allahabad pillar, Samudravarman accepted as overlord by local chiefs, Kalyāṇavarman\'s annexation of Ḍavāka, until the accession of Mahendravarman (c. 470).',
                 '自富沙跋摩（约350年）起：沙摩陀罗笈多阿拉哈巴德石柱所载之边境王国，沙摩陀罗跋摩为地方首领奉为宗主，迦利耶那跋摩并吞达婆迦，至摩醯因陀罗跋摩即位（约470年）止。',
                 G(131, 400, '353–450 CE (Kamarupa Kingdom)', 0.55),
                 CC(AGR, le('C', 'the annexation of Ḍavāka (Kalyāṇavarman).', '并吞达婆迦（迦利耶那跋摩）。'), LEC, T_LE, KG, ORD)))
VR.append(X3(470, 600, 'Mahendravarman to Supratiṣṭhitavarman', '摩醯因陀罗跋摩至苏钵罗底悉底多跋摩',
             'From Mahendravarman (c. 470): the imperial title and the horse sacrifices of Mahendravarman, Nārāyaṇavarman and Bhūtivarman, Bhūtivarman\'s grants in Chandrapurī (Sylhet) and his Badaganga inscription (553–554), Sthitavarman\'s victories over Gauḍa, Mahāsenagupta\'s victory on the Lauhitya, until the accession of Bhāskaravarman (c. 600).',
             '自摩醯因陀罗跋摩（约470年）起：摩醯因陀罗跋摩、那罗延那跋摩与菩提跋摩之帝号与马祭，菩提跋摩于旃陀罗补利（锡尔赫特）之赐地及其巴达甘加铭文（553—554年），悉底多跋摩胜高达，摩诃犀那笈多于罗希底耶河之胜利，至婆什迦罗跋摩即位（约600年）止。',
             G(130, 520, '451–554 CE (Kamarupa Kingdom)', 0.6),
             CC(AGR, g('B', 'Expansion to Sylhet and wars with Gauḍa; defeated by Mahāsenagupta.', '扩至锡尔赫特并与高达交战；败于摩诃犀那笈多。'),
                g('B', 'Horse sacrifices, Sanskrit inscriptions and the Brahmin settlement of Bhūtivarman.', '马祭、梵语铭文与菩提跋摩之婆罗门移居。'), T_LE,
                le('C', 'kings with the imperial title over local chiefs.', '以帝号统辖地方首领之王。'), ORD)))
VR.append(X3(600, 655, 'Reign of Bhāskaravarman and Avantivarman', '婆什迦罗跋摩与阿槃底跋摩时期',
             'From Bhāskaravarman\'s accession (c. 600): his alliance with Harsha (606), Xuanzang\'s visit and the Tang embassies, the Nidhanpur grant issued from the camp at Karṇasuvarṇa, until Avantivarman was overthrown by Sālastambha (c. 655).',
             '自婆什迦罗跋摩即位（约600年）起：与戒日王结盟（606年），玄奘来访与唐朝遣使，自羯罗拏苏伐剌那军营颁发之尼丹普尔赐地，至阿槃底跋摩为娑罗悉檀婆所推翻（约655年）止。',
             G(134, 640, '555–655 CE (Kamarupa Kingdom)', 0.65),
             CC(le('C', 'agrarian kingdom with trade to China and Southeast Asia.', '有通中国与东南亚贸易之农业王国。'),
                g('B', 'Bhāskaravarman\'s conquest of Karṇasuvarṇa in alliance with Harsha.', '婆什迦罗跋摩与戒日王结盟攻取羯罗拏苏伐剌那。'),
                g('B', 'Brahmanical learning praised by Xuanzang; the Nidhanpur and Dubi plates.', '玄奘称道之婆罗门学术；尼丹普尔与杜比铜版。'), T_LE,
                g('B', 'A strong kingship with grants and envoys to the Tang.', '有赐地并遣使唐朝之强固王权。'), ORD)))
SPEC[VAR] = VR

# --- Mlechchha dynasty (P00279)
SPEC[MLE] = [
    X3(655, 725, 'Sālastambha and his successors', '娑罗悉檀婆及其后继者',
       'From Sālastambha\'s seizure of the throne (c. 655): the new capital at Hāruppeśvara and the obscure reigns of Vijaya, Pālaka, Kumāra and Vajradeva, until the accession of Harṣavarman (c. 725).',
       '自娑罗悉檀婆夺取王位（约655年）起：新都诃噜佩湿伐罗及毗阇耶、波罗迦、鸠摩罗与伐阇罗提婆诸王之不明时期，至曷利沙跋摩即位（约725年）止。',
       G(106, 700, '656–750 CE (Kamarupa Kingdom)', 0.45), CC(AGR, NOC, LEC, T_LE, KG, ORD)),
    X3(725, 815, 'Harṣavarman to Pralambha', '曷利沙跋摩至钵罗兰婆',
       'From Harṣavarman (c. 725): his overlordship over Gauḍa, Oḍra, Kaliṅga and Kosala claimed in the Nepalese Pashupati inscription, his defeat (probably by Yaśovarman), then Balavarman II, Jīvarāja, Digleśvaravarman and Pralambha, until the accession of Harjaravarman (c. 815).',
       '自曷利沙跋摩（约725年）起：尼泊尔帕舒帕蒂铭文所称其对高达、乌荼、羯陵伽与憍萨罗之宗主权，其失败（疑败于耶输跋摩），其后为跋罗跋摩二世、耆婆罗阇、迪格勒湿伐罗跋摩与钵罗兰婆，至诃遮罗跋摩即位（约815年）止。',
       G(91, 780, '751–824 CE (Kamarupa Kingdom)', 0.4),
       CC(AGR, g('C', 'Wide claims under Harṣavarman, soon lost.', '曷利沙跋摩时之广大宗主权，旋即丧失。'), LEC, T_LE, KG, ORD)),
    X3(815, 900, 'Harjaravarman to Tyāgasiṃha', '诃遮罗跋摩至底耶伽僧诃',
       'From Harjaravarman (c. 815): the Tezpur rock inscription (829) and the Hayunthal grant, Vanamālavarman\'s Tezpur and Parbatiya plates, then Jayamāla, Balavarman III and Tyāgasiṃha, who died without an heir (c. 900).',
       '自诃遮罗跋摩（约815年）起：提斯浦尔岩刻（829年）与哈云塔尔赐地，婆那摩罗跋摩之提斯浦尔与帕尔巴蒂亚铜版，其后为阇耶摩罗、跋罗跋摩三世与底耶伽僧诃，后者无嗣而终（约900年）。',
       G(92, 850, '825–859 CE (Kamarupa Kingdom)', 0.42),
       CC(AGR, NOC, g('B', 'Sanskrit grants and the Tezpur rock inscription; Śaiva and Śākta temples.', '梵语赐地与提斯浦尔岩刻；湿婆派与性力派神庙。'), T_LE, KG, ORD))]

# --- Pala dynasty of Kamarupa (P00371)
SPEC[PAK] = [
    X3(900, 990, 'Brahmapāla to Indrapāla', '梵天波罗至因陀罗波罗',
       'From the election of Brahmapāla (c. 900): Ratnapāla\'s new capital Durjayā and his grants, Indrapāla\'s reign, until the accession of Gopāla (c. 990).',
       '自梵天波罗被推举（约900年）起：罗怛那波罗之新都难胜城及其赐地，因陀罗波罗之治，至瞿波罗即位（约990年）止。',
       G(231, 980, '960–999 CE (Kamarupa Kingdom)', 1.0),
       CC(AGR, NOC, g('B', 'Sanskrit grants of Ratnapāla; a centre of Śākta worship.', '罗怛那波罗之梵语赐地；性力派信仰中心。'), T_LE, KG, ORD)),
    X3(990, 1100, 'Gopāla to Jayapāla', '瞿波罗至阇耶波罗',
       'From Gopāla\'s accession (c. 990): Harṣapāla, Dharmapāla\'s grants from Kāmarūpanagara, Jayapāla, until Rāmapāla of the Bengal Palas invaded Kāmarūpa and set up Timgyadeva as governor (c. 1100).',
       '自瞿波罗即位（约990年）起：曷利沙波罗，达磨波罗自迦摩缕波城颁发之赐地，阇耶波罗，至孟加拉波罗之罗摩波罗入侵迦摩缕波并立丁耶提婆为总督（约1100年）止。',
       G(230, 1030, '1000–1055 CE (Kamarupa Kingdom)', 1.05),
       CC(AGR, le('C', 'defeated by the Bengal Palas at the end.', '末期败于孟加拉波罗。'), g('B', 'Madan Kamdev sculpture; Dharmapāla\'s Sanskrit poetry in his grants.', '马丹·卡姆德夫雕刻；达磨波罗赐地中之梵语诗文。'), T_LE, KG, ORD))]

# --- Rai dynasty (P00227)
if A4:
    SPEC[RAI] = [X3(489, 632, 'Rai kingdom of Sindh', '信德莱伊王国',
                    'The whole polity: the five Rai kings of the Chachnama at Aror, Sahiras II\'s four provinces from Debal to Multan and his death fighting the army of Nimruz, until Chach took the throne after Sahasi II (c. 632).',
                    '政权全期：《查赤纪》所载阿洛尔之五位莱伊王，萨希拉斯二世自提巴勒至木尔坦之四省及其战死于尼姆鲁兹之军，至萨哈西二世之后查赤登位（约632年）止。',
                    J(140, 600, 'the Indus valley from the sea to the Multan country (Chachnama)', '自海滨至木尔坦一带之印度河谷（《查赤纪》）', 1.4),
                    CC(le('C', 'the Indus valley and the port of Debal.', '印度河谷与提巴勒港。'), le('C', 'the war with the army of Nimruz.', '与尼姆鲁兹之军之战。'), le('C', 'Buddhist and Śaiva foundations (Xuanzang).', '佛教与湿婆派建置（玄奘）。'), T_LE,
                       le('C', 'four provinces under governors (Chachnama).', '四省各设总督（《查赤纪》）。'), ORD))]

# --- Chach dynasty (P00275)
SPEC[CHA] = [
    X3(632, 671, 'Reign of Chach', '查赤时期',
       'From Chach\'s accession (c. 632): his victory over Rai Mahrit, his campaigns to the Kashmir border, to Makran and against the provinces, the boundary trees, until his death (c. 671).',
       '自查赤即位（约632年）起：胜莱伊·马赫里特，征伐至克什米尔边境、莫克兰及诸省，植树为界，至其去世（约671年）止。',
       J(300, 650, 'Sindh with Multan and Makran (Chachnama; Lambrick\'s map)', '信德及木尔坦与莫克兰（《查赤纪》；兰布里克地图）', 2.1),
       CC(le('C', 'the Indus valley economy.', '印度河谷经济。'), g('B', 'Chach\'s campaigns from Kashmir\'s border to Makran.', '查赤自克什米尔边境至莫克兰之征伐。'), LEC, T_LE,
          g('B', 'Provinces under governors, kept by campaigns (Chachnama).', '诸省设总督，以征伐维系（《查赤纪》）。'), ORD)),
    X3(671, 712, 'Chandar and Dāhir', '旃达尔与达希尔',
       'From Chach\'s death (c. 671): Chandar\'s reign, the division between Dāhir at Aror and Dahirsiya at Brahmanabad, the piracy incident at Debal, until the Umayyad conquest and Dāhir\'s death (712).',
       '自查赤去世（约671年）起：旃达尔之治，达希尔据阿洛尔与达希尔西亚据婆罗门纳巴德之分治，提巴勒之海盗事件，至倭马亚征服及达希尔之死（712年）止。',
       J(280, 690, 'Sindh with Multan (Makran lost to the Arabs)', '信德及木尔坦（莫克兰失于阿拉伯人）', 2.0),
       CC(le('C', 'the Indus valley economy.', '印度河谷经济。'), g('C', 'Repelled early Arab raids; defeated in 712.', '击退早期阿拉伯袭扰；712年战败。'), LEC, T_LE,
          g('C', 'A divided kingdom under two brothers.', '兄弟二人分治之王国。'), ORD))]

# --- Kalachuris of Mahishmati (P00244)
SPEC[KAL] = [
    X3(550, 575, 'Reign of Kṛṣṇarāja', '黑天王时期',
       'From Kṛṣṇarāja, the first known king (c. 550): his silver coins from Rajasthan to Satara, the Śaiva cave monuments at Elephanta and the earliest at Ellora, until the accession of Śaṅkaragaṇa (c. 575).',
       '自首位可知之王黑天王（约550年）起：其银币自拉贾斯坦至萨塔拉，埃勒凡塔与最早之埃洛拉湿婆派石窟，至商羯罗伽那即位（约575年）止。',
       J(150, 570, 'Mahiṣmatī with the Narmada valley, northern Maharashtra and the north Konkan', '摩酰湿摩蒂及讷尔默达河谷、马哈拉施特拉北部与北康坎', 2.4),
       CC(g('B', 'Silver coinage that circulated for a century and a half.', '流通一个半世纪之银币。'), NOC,
          g('B', 'Elephanta and the earliest Brahmanical caves at Ellora.', '埃勒凡塔与埃洛拉最早之婆罗门教石窟。'), T_LE, KG, ORD)),
    X3(575, 625, 'Śaṅkaragaṇa and Buddharāja', '商羯罗伽那与佛陀王',
       'From Śaṅkaragaṇa\'s accession (c. 575): the capture of Ujjayinī from Mahāsenagupta (c. 597) and the imperial titles, Buddharāja\'s camps at Vidiśā and Ānandapura (609–610), the Chalukya invasions of Maṅgaleśa and Pulakeśin II, until the loss of sovereignty (c. 625).',
       '自商羯罗伽那即位（约575年）起：自摩诃犀那笈多手中夺取邬阇衍那（约597年）并称帝号，佛陀王驻军毗地沙与阿难陀补罗（609—610年），遮娄其之摩诃迦黎舍与补罗稽舍二世入侵，至失去主权（约625年）止。',
       J(250, 600, 'from Gujarat and Malwa (Ujjayinī, Vidiśā) to northern Maharashtra', '自古吉拉特与摩腊婆（邬阇衍那、毗地沙）至马哈拉施特拉北部', 3.6),
       CC(g('B', 'Silver coinage and grants over a wide realm.', '广大疆域内之银币与赐地。'), g('B', 'Conquest of Ujjayinī and Vidiśā; defeated by the Chalukyas.', '攻取邬阇衍那与毗地沙；败于遮娄其。'),
          g('B', 'Pāśupata Śaiva patronage (Elephanta, Ellora).', '兽主派湿婆护持（埃勒凡塔、埃洛拉）。'), T_LE, g('C', 'Kings with imperial titles and feudatories.', '称帝号并有藩属之王。'), ORD))]

# --- Karkota dynasty (P00271)
SPEC[KAR] = [
    X3(625, 724, 'Durlabhavardhana to Tārāpīḍa', '陀罗婆伐弹那至多罗毕陀',
       'From Durlabhavardhana (c. 625): Xuanzang in Kashmir (631–633) and the Punjab dependencies, Durlabhaka\'s long reign, Candrāpīḍa\'s embassy to the Tang against the Arabs (713) and his Tang title (720), Tārāpīḍa, until the accession of Lalitāditya (c. 724).',
       '自陀罗婆伐弹那（约625年）起：玄奘在迦湿弥罗（631—633年）及旁遮普属国，陀罗婆迦长期在位，旃陀罗毕陀遣使唐朝请援抗阿拉伯（713年）并受唐册封（720年），多罗毕陀，至罗利多迭多即位（约724年）止。',
       G(209, 640, '626–655 CE (Karkota Dynasty)', 1.5),
       CC(g('B', 'Trade with neighbours; coinage in the Kidāra tradition.', '与邻邦贸易；基达拉传统之钱币。'), g('B', 'Held the Punjab dependencies; resisted Arab advances.', '据有旁遮普属国；抵御阿拉伯进逼。'),
          g('B', 'The Nīlamata Purāṇa; the Classical Karkota style of sculpture.', '《青龙往世书》；卡尔科塔古典雕刻风格。'), T_LE, g('B', 'Agrahāra grants and ministers; envoys to the Tang.', '婆罗门村赐地与大臣；遣使唐朝。'), ORD)),
    X3(724, 760, 'Reign of Lalitāditya Muktāpīḍa', '罗利多迭多·目多毕陀时期',
       'From Lalitāditya\'s accession (c. 724): the war with Yaśovarman of Kannauj and the Tibetans, the embassy of 736 to the Tang, the new capital Parihāsapura and the Mārtaṇḍa sun temple, until his death (c. 760).',
       '自罗利多迭多即位（约724年）起：与曲女城之耶输跋摩及吐蕃交战，736年遣使唐朝，新都波利诃娑补罗与摩尔丹太阳神庙，至其去世（约760年）止。',
       G(119, 740, '732–750 CE (Karkota Dynasty)', 1.25),
       CC(g('B', 'Prosperous valley; large endowments in gold and silver.', '繁荣之谷地；金银之巨额供养。'), g('B', 'Victory over Yaśovarman and wars with Tibet; wider conquests disputed (Stein).', '胜耶输跋摩并与吐蕃交战；更广之征服有争议（斯坦因）。'),
          g('A', 'Mārtaṇḍa temple and the zenith of Kashmiri sculpture; immigrant scholars.', '摩尔丹神庙与克什米尔雕刻之巅峰；外来学者。'), g('B', 'Large stone temple architecture at Mārtaṇḍa and Parihāsapura.', '摩尔丹与波利诃娑补罗之大型石构神庙建筑。'),
          g('B', 'A strong king with a new capital and ministers.', '有新都与大臣之强君。'), ORD)),
    X3(760, 813, 'Lalitāditya\'s sons and Jayāpīḍa', '罗利多迭多诸子与阇耶毕陀',
       'From Lalitāditya\'s death (c. 760): the short reigns of Kuvalayāpīḍa, Vajrāditya, Pṛthivyāpīḍa I and Saṃgrāmāpīḍa I, the raid of the governor of Sindh, then Jayāpīḍa\'s long reign with Udbhaṭa, Vāmana and Dāmodaragupta at his court, until his death (c. 813).',
       '自罗利多迭多去世（约760年）起：鸠缚罗耶毕陀、伐折罗迭多、钵栗他毗耶毕陀一世与僧伽罗摩毕陀一世之短暂统治，信德总督之袭扰，其后阇耶毕陀长期在位，宫廷有乌德跋吒、伐摩那与达摩陀罗笈多，至其去世（约813年）止。',
       G(123, 780, '772–849 CE (Karkota Dynasty)', 1.2),
       CC(g('C', 'Heavy taxation on the Brahmins under Jayāpīḍa.', '阇耶毕陀时对婆罗门之重税。'), g('B', 'Jayāpīḍa\'s campaigns (exaggerated in Kalhana).', '阇耶毕陀之征伐（迦尔诃那所记有夸大）。'),
          g('A', 'The Kashmiri school of poetics (Udbhaṭa, Vāmana); the Kuṭṭanīmata.', '克什米尔诗学派（乌德跋吒、伐摩那）；《鸨母教诫》。'), T_LE, g('C', 'Succession struggles and a tyrannical last decade.', '继承之争与暴虐之末十年。'), ORD)),
    X3(813, 855, 'Late Karkotas and the Utpala brothers', '晚期卡尔科塔与优钵罗兄弟',
       'From Lalitāpīḍa\'s accession (c. 813): Lalitāpīḍa, Saṃgrāmāpīḍa II and the child Cippaṭajayāpīḍa ruled by his mother\'s brothers, then the puppet kings Ajitāpīḍa, Anaṅgāpīḍa and Utpalāpīḍa, until Avantivarman deposed the last of them (c. 855).',
       '自罗利多毕陀即位（约813年）起：罗利多毕陀、僧伽罗摩毕陀二世及由其舅父辈执政之幼主质波吒阇耶毕陀，其后为傀儡王阿耆多毕陀、阿难伽毕陀与优钵罗毕陀，至阿槃底跋摩废黜末王（约855年）止。',
       G(123, 830, '772–849 CE (Karkota Dynasty)', 1.15),
       CC(le('C', 'agrarian valley.', '农业谷地。'), le('C', 'no campaigns of note recorded.', '无重要征战之记载。'), g('B', 'Ratnākara\'s Haravijaya under Cippaṭajayāpīḍa.', '质波吒阇耶毕陀时罗怛那迦罗之《诃罗胜利》。'), T_LE,
          g('C', 'Regents and puppet kings; outposts broke away.', '摄政与傀儡王；边地脱离。'), ORD))]

# --- Utpala dynasty (P00349)
SPEC[UTP] = [
    X3(855, 902, 'Avantivarman and Śaṅkaravarman', '阿槃底跋摩与商羯罗跋摩',
       'From Avantivarman\'s accession (c. 855): Suyya\'s flood control and irrigation, the temples of Avantipura, Ānandavardhana at court, then Śaṅkaravarman\'s campaigns against the Gurjaras and the Shahis and his new revenue offices, until his death on campaign (902).',
       '自阿槃底跋摩即位（约855年）起：苏耶之治水与灌溉，阿槃底补罗诸神庙，欢增在宫廷，其后商羯罗跋摩征伐瞿折罗与沙希并新设税务机构，至其死于征途（902年）止。',
       G(150, 880, '875–959 CE (Kashmir)', 1.55),
       CC(g('B', 'Suyya\'s works lowered the price of rice; new fiscal system.', '苏耶之工程使米价下降；新财政制度。'), g('B', 'Śaṅkaravarman\'s campaigns against the Gurjaras and Shahis.', '商羯罗跋摩征伐瞿折罗与沙希。'),
          g('A', 'Ānandavardhana\'s Dhvanyāloka and the Avantipura temples.', '欢增之《韵光》与阿槃底补罗诸神庙。'), g('B', 'Suyya\'s river engineering and drainage of the valley.', '苏耶之河道工程与谷地排水。'),
          g('B', 'Revenue offices staffed by kāyasthas; forced labour regulated.', '由书吏任职之税务机构；规范之徭役。'), g('B', 'Flood control relieved famine (Kalhana).', '治水缓解饥荒（迦尔诃那）。'))),
    X3(902, 939, 'Child kings and the Tantrins', '幼主与坦特林卫队',
       'From Śaṅkaravarman\'s death (902): Gopālavarman\'s expedition against the Shahis, Queen Sugandhā, Pārtha and Nirjitavarman, Cakravarman\'s three reigns, the Tantrin and Ekāṅga guards selling the throne, the flood and famine of 917, until the extinction of Avantivarman\'s house (939).',
       '自商羯罗跋摩去世（902年）起：牛护跋摩征伐沙希，王后苏乾陀，波利他与尼耆多跋摩，斫羯罗跋摩三度在位，坦特林与一支卫队卖弄王位，917年之洪水与饥荒，至阿槃底跋摩家族绝嗣（939年）止。',
       G(150, 920, '875–959 CE (Kashmir)', 1.4),
       CC(g('C', 'Plunder of the treasury and the famine of 917.', '国库遭掠与917年之饥荒。'), le('C', 'no campaigns of note after 903.', '903年后无重要征战。'), g('B', 'Court poetry continued (Ratnākara\'s school).', '宫廷诗歌延续（罗怛那迦罗一派）。'), T_LE,
          g('C', 'Throne sold by palace guards; child rulers.', '王位为宫廷卫队所卖；幼主当政。'), g('C', 'Famine after the flood of 917.', '917年洪水后之饥荒。'))),
    X3(939, 949, 'Yaśaskara and Saṃgrāmadeva', '耶舍什迦罗与僧伽罗摩提婆',
       'Short phase: a change of ruling house (§1a Ph2b). From the election of the Brahmin Yaśaskara by an assembly (939): his orderly rule, Varṇaṭa and the child Saṃgrāmadeva, until Parvagupta killed Saṃgrāmadeva and took the throne (949).',
       '短阶段：统治家族更替（§1a Ph2b）。自婆罗门耶舍什迦罗经集会推举（939年）起：其有序之治，伐罗那吒与幼主僧伽罗摩提婆，至钵罗婆笈多杀僧伽罗摩提婆而登位（949年）止。',
       G(150, 945, '875–959 CE (Kashmir)', 1.42),
       CC(le('C', 'agrarian valley.', '农业谷地。'), NOC, le('C', 'little recorded.', '记载甚少。'), T_LE, g('B', 'Yaśaskara\'s just administration (Kalhana).', '耶舍什迦罗之公正治理（迦尔诃那）。'), ORD)),
    X3(949, 1003, 'Parvagupta\'s house and Queen Diddā', '钵罗婆笈多家族与王后狄达',
       'From Parvagupta\'s seizure of the throne (949): Kṣemagupta, Diddā\'s regency for Abhimanyu II, Nandigupta, Tribhuvanagupta and Bhīmagupta, and her own reign (980), the work of Abhinavagupta, until her death (1003).',
       '自钵罗婆笈多夺位（949年）起：叉摩笈多，狄达为阿毗曼尼由二世、难提笈多、三界笈多与毗摩笈多摄政，其亲政（980年），新护之著作，至其去世（1003年）止。',
       G(175, 980, '962–999 CE (Utpala Dynasty)', 1.6),
       CC(le('C', 'agrarian valley.', '农业谷地。'), g('B', 'Diddā\'s generals crushed the Ḍāmara revolts.', '狄达之将领平定达摩罗之乱。'),
          g('A', 'Abhinavagupta\'s philosophy and aesthetics.', '新护之哲学与美学。'), T_LE, g('B', 'Diddā\'s firm rule through ministers.', '狄达借大臣之强力统治。'), ORD))]

# --- Hindu Shahis (P00332)
SPEC[HSH] = [
    X3(822, 870, 'Kallar and Sāmantadeva at Kabul', '迦罗与萨曼多提婆据喀布尔',
       'From Kallar\'s overthrow of Lagaturman (c. 822): the Shahi era, Sāmantadeva\'s bull-and-horseman coinage, until Ya\'qub ibn al-Layth took Kabul and its king (870).',
       '自迦罗推翻拉伽图尔曼（约822年）起：沙希纪元，萨曼多提婆之牛与骑士钱币，至叶尔孤卜·本·莱斯攻取喀布尔并俘其王（870年）止。',
       J(200, 850, 'the Kabul valley, Lamghan and Gandhara', '喀布尔河谷、拉姆甘与犍陀罗', 1.5),
       CC(g('B', 'Silver jitals of the Sāmantadeva type, widely circulated.', '广泛流通之萨曼多提婆式银币。'), le('C', 'no wars of note before 870.', '870年前无重要战事。'), le('C', 'few records survive.', '存世记载甚少。'), T_LE, KG, ORD)),
    X3(870, 964, 'Udabhāṇḍapura: Lalliya to Bhīmadeva', '乌陀槃荼补罗：罗利耶至毗摩提婆',
       'From the loss of Kabul (870): the capital at Udabhāṇḍapura, Lalliya\'s recovery of Kabul and the raid on Ghazni (900), the wars with Kashmir and Kamalavarman installed by Gopālavarman (903), Bhīmadeva\'s gold coins and the capture of Ghazni with the Lawiks (963), until his death (c. 964).',
       '自失喀布尔（870年）起：都乌陀槃荼补罗，罗利耶收复喀布尔并袭加兹尼（900年），与克什米尔之战及牛护跋摩扶立迦摩罗跋摩（903年），毗摩提婆之金币及与拉维克共取加兹尼（963年），至其去世（约964年）止。',
       J(180, 950, 'Gandhara and the western Punjab, with Kabul after c. 880', '犍陀罗与旁遮普西部，约880年后并有喀布尔', 1.8),
       CC(g('B', 'Jitals traded from Sindh to northeastern Europe.', '银币自信德流通至东北欧。'), g('B', 'Recovered Kabul; held off the Saffarids and Samanids.', '收复喀布尔；抵御萨法尔与萨曼。'),
          g('B', 'Śaiva temples of the Salt Range and Gandhara.', '盐岭与犍陀罗之湿婆神庙。'), T_LE, g('C', 'Kings dependent on noble houses; a Kashmiri-installed king.', '依赖贵族之诸王；克什米尔扶立之王。'), ORD)),
    X3(964, 1001, 'Reign of Jayapāla', '阇耶波罗时期',
       'From Jayapāla\'s accession (c. 964): the loss of Kabul, the Lawik alliance defeated at Charkh (977), the wars with Sabuktigin (986–991), the annexation of Lahore (c. 999), until his defeat at Peshawar (1001).',
       '自阇耶波罗即位（约964年）起：失喀布尔，拉维克联军败于恰尔赫（977年），与萨布克提金之战（986—991年），并吞拉合尔（约999年），至其败于白沙瓦（1001年）止。',
       J(220, 990, 'from Lamghan to the Chenab, with Lahore from c. 999', '自拉姆甘至杰纳布河，约999年起并有拉合尔', 2.2),
       CC(le('C', 'jital economy of the Punjab.', '旁遮普之银币经济。'), g('B', 'Repeated wars with Sabuktigin; large coalition armies.', '与萨布克提金屡战；大型联军。'), g('B', 'The Hund slab and Barikot inscriptions; Śaiva patronage.', '洪德石板与巴里科特铭文；湿婆护持。'), T_LE,
          g('C', 'Feudatory rajas of Lahore and the hills.', '拉合尔与山地之藩属王公。'), ORD)),
    X3(1001, 1026, 'Ānandapāla to Bhīmapāla', '阿难陀波罗至毗摩波罗',
       'From the defeat at Peshawar and Jayapāla\'s death (1001–1002): the capital at Nandana, the battles of Chach (1008) and Nandana (1014), Trilocanapāla\'s stand on the Tausi with Kashmiri help, until the death of Bhīmapāla (1026).',
       '自白沙瓦之败与阇耶波罗之死（1001—1002年）起：都难陀那，恰赫之战（1008年）与难陀那之战（1014年），三眼波罗得克什米尔援助于陶西河坚守，至毗摩波罗之死（1026年）止。',
       J(120, 1010, 'the cis-Indus Punjab and the Salt Range, then the hills', '印度河以东之旁遮普与盐岭，后退入山地', 1.4),
       CC(le('C', 'war economy of a shrinking kingdom.', '日蹙之国之战时经济。'), g('B', 'Two decades of resistance to Mahmud of Ghazni.', '抵抗伽色尼之马哈茂德二十余年。'), le('C', 'little recorded.', '记载甚少。'), T_LE,
          g('C', 'Moving capitals; allies from Kashmir and the hills.', '都城屡迁；援军来自克什米尔与山地。'), ORD))]

# --- Lawik dynasty (P00310)
SPEC[LAW] = [
    X3(750, 877, 'Lawik rulers of Ghazni', '加兹尼之拉维克统治者',
       'From Wujwir Lawik (c. 750): the idol temple at Ghazni, Khanan\'s conversion and apostasy (c. 782–784), until Ya\'qub ibn al-Layth made Abu Mansur Aflah tributary at Gardez (877).',
       '自乌吉维尔·拉维克（约750年）起：加兹尼之偶像神庙，哈南之皈依与叛教（约782—784年），至叶尔孤卜·本·莱斯于加德兹使阿布·曼苏尔·阿夫拉赫纳贡（877年）止。',
       J(30, 800, 'Ghazni and Gardez with part of Zabulistan', '加兹尼与加德兹及扎布尔斯坦一部', 0.26), CC(AGR, NOC, LEC, T_LE, KG, ORD)),
    X3(877, 977, 'Lawiks under Shahi suzerainty', '沙希宗主权下之拉维克',
       'From the Saffarid tribute (877): Lawik rule under Hindu Shahi suzerainty, Alp-Tegin\'s capture of Ghazni (962) and its brief recovery (c. 963–965), the siege of Gardez (975), until the defeat at Charkh and the end of the line (c. 977).',
       '自向萨法尔纳贡（877年）起：拉维克于印度沙希宗主权下之统治，阿尔普特勤攻取加兹尼（962年）及其一度收复（约963—965年），加德兹之围（975年），至恰尔赫之败及该系告终（约977年）止。',
       J(25, 950, 'Ghazni (to 962) and Gardez', '加兹尼（至962年）与加德兹', 0.22),
       CC(AGR, le('C', 'wars with Alp-Tegin\'s successors, with Shahi help.', '在沙希援助下与阿尔普特勤之继承者交战。'), LEC, T_LE, KG, ORD))]

# --- Emirate of Multan (P00351)
SPEC[MUL] = [
    X3(861, 959, 'Banū Munabbih', '穆纳比赫家族',
       'From the Banū Munabbih\'s independence at the anarchy at Samarra (861): the coins of Muḥammad ibn al-Qāsim ibn Munabbih, the revenue of the Multan sun temple, Ibn Rusta and al-Masudi on the emirate, until the Ismaili takeover (959).',
       '自穆纳比赫家族于萨迈拉之乱时独立（861年）起：穆罕默德·本·卡西姆·本·穆纳比赫之钱币，木尔坦太阳神庙之税收，伊本·鲁斯塔与麦斯欧迪之记载，至伊斯玛仪派夺权（959年）止。',
       J(30, 900, 'Multan and the middle Indus (Ibn Rusta, al-Masudi)', '木尔坦与印度河中游（伊本·鲁斯塔、麦斯欧迪）', 0.32),
       CC(g('B', 'Caravan centre and the sun-temple revenue ("Frontier House of Gold").', '商队中心与太阳神庙税收（“黄金边房”）。'), NOC, g('B', 'Arab learning and the sun temple side by side.', '阿拉伯学术与太阳神庙并存。'), T_LE,
          g('C', 'A small emirate under nominal Abbasid allegiance.', '名义奉阿拔斯之小埃米尔国。'), ORD)),
    X3(959, 985, 'The Fatimid dāʿī Jalam ibn Shayban', '法蒂玛之达伊贾拉姆·本·谢班',
       'From the Ismaili takeover (959): the khuṭba for the Fatimid caliph, Jalam ibn Shayban\'s destruction of the sun temple and its replacement by a mosque, al-Maqdisi\'s praise of the just government (985), until Ḥamīd succeeded (c. 985).',
       '自伊斯玛仪派夺权（959年）起：聚礼为法蒂玛哈里发诵名，贾拉姆·本·谢班毁太阳神庙而建清真寺，穆卡达西称其政公正（985年），至哈米德继位（约985年）止。',
       J(32, 970, 'Multan and the middle Indus', '木尔坦与印度河中游', 0.34),
       CC(g('B', 'Prosperous trade city with Fatimid-style coin (al-Maqdisi).', '繁荣之商城，铸法蒂玛式钱币（穆卡达西）。'), NOC, g('B', 'Ismaili daʿwa; Persian understood (al-Maqdisi).', '伊斯玛仪派宣教；通波斯语（穆卡达西）。'), T_LE,
          g('B', 'Just government praised by al-Maqdisi.', '穆卡达西所称之公正政府。'), ORD)),
    X3(985, 1010, 'Ḥamīd and Abu\'l-Fatḥ Dāʾūd', '哈米德与阿布·法特赫·达乌德',
       'From Ḥamīd\'s succession (c. 985): the alliance with Jayapāla and the truce with Sabuktigin, Dāʾūd\'s alliance with Ānandapāla, Mahmud\'s sieges of Multan (1006) and Dāʾūd\'s tribute, until Mahmud took the city and imprisoned Dāʾūd (1010).',
       '自哈米德继位（约985年）起：与阇耶波罗结盟并与萨布克提金休战，达乌德与阿难陀波罗结盟，马哈茂德围木尔坦（1006年）及达乌德纳贡，至马哈茂德取城并囚达乌德（1010年）止。',
       J(35, 1000, 'Multan with Lamghan claims (Firishta)', '木尔坦并拉姆甘之主张（菲里什塔）', 0.36),
       CC(g('C', 'Trade disrupted by the Ghaznavid wars.', '贸易为伽色尼战争所扰。'), g('C', 'Alliances with the Shahis; defeated by Mahmud.', '与沙希结盟；败于马哈茂德。'), g('C', 'Ismaili community under pressure.', '受压之伊斯玛仪派社群。'), T_LE,
          g('C', 'A buffer emirate between Ghazni and the Hindu kings.', '加兹尼与印度诸王间之缓冲埃米尔国。'), ORD))]

# --- Licchavis of Nepal (P00213)
LI = []
if A5:
    LI.append(X3(400, 464, 'Vṛṣadeva to Dharmadeva', '毗利沙提婆至达磨提婆',
                 'From Vṛṣadeva (c. 400): the kings named in Mānadeva I\'s genealogy, Śaṅkaradeva I and Dharmadeva, until Dharmadeva\'s death and Mānadeva\'s accession (c. 464).',
                 '自毗利沙提婆（约400年）起：摩那提婆一世世系所载之诸王商羯罗提婆一世与达磨提婆，至达磨提婆去世及摩那提婆即位（约464年）止。',
                 J(5, 450, 'the Kathmandu Valley and neighbouring valleys', '加德满都谷地及邻近谷地', 0.2), CC(AGR, NOC, LEC, T_LE, KG, ORD)))
LI.append(X3(464, 605, 'Mānadeva I to Śivadeva I', '摩那提婆一世至湿婆提婆一世',
             'From Mānadeva I (464): his Changu Narayan pillar and campaigns east and west, Vasantadeva, the kings of the 6th century and the Ābhīra Gupta Bhaumagupta\'s power, until Aṃśuvarman took the throne (c. 605).',
             '自摩那提婆一世（464年）起：其昌古那拉扬石柱与东西征伐，婆珊多提婆，6世纪诸王与阿毗罗笈多之普摩笈多掌权，至鸯输伐摩登位（约605年）止。',
             J(25, 500, 'from the Gandaki to the Kosi under Mānadeva I', '摩那提婆一世时自甘达基河至戈西河', 0.42),
             CC(g('B', 'Trade between India and Tibet through the valley; customs.', '经谷地之印藏贸易；关税。'), g('B', 'Mānadeva I\'s campaigns against eastern and western chiefs.', '摩那提婆一世征伐东西首领。'),
                g('B', 'Sanskrit inscriptions and Vaishnava sculpture (Changu Narayan).', '梵语铭文与毗湿奴派雕刻（昌古那拉扬）。'), T_LE, g('B', 'Royal officials, village councils and land grants.', '王室官员、村社会议与土地赐予。'), g('B', 'Irrigation channels and water conduits in the inscriptions.', '铭文所见之灌溉渠道与引水设施。'))))
LI.append(X3(605, 643, 'Aṃśuvarman and the Ābhīra Guptas', '鸯输伐摩与阿毗罗笈多',
             'From Aṃśuvarman\'s accession (c. 605): the mahāsāmanta who took the royal style, his coins and the Kailāsakūṭa palace, Udayadeva and Dhruvadeva, then the Ābhīra Guptas Jiṣṇugupta and Viṣṇugupta ruling through the Licchavi Bhīmārjunadeva, until Narendradeva\'s restoration (643).',
             '自鸯输伐摩即位（约605年）起：称王号之大藩臣，其钱币与凯拉沙库塔宫，优陀耶提婆与陀鲁婆提婆，其后阿毗罗笈多之胜笈多与毗湿奴笈多借李查维之毗摩阿周那提婆执政，至那连陀罗提婆复位（643年）止。',
             J(15, 620, 'the Kathmandu Valley and the middle hills', '加德满都谷地与中部山地', 0.35),
             CC(g('B', 'Coinage of Aṃśuvarman; trans-Himalayan trade.', '鸯输伐摩之钱币；跨喜马拉雅贸易。'), NOC, g('B', 'Kailāsakūṭa palace; Sanskrit learning noted by the Tang.', '凯拉沙库塔宫；唐人所记之梵学。'), T_LE,
                g('B', 'Aṃśuvarman\'s administration through edicts.', '鸯输伐摩以诏令施政。'), g('B', 'Water works and endowments in the edicts.', '诏令中之水利与施舍。'))))
LI.append(X3(643, 748, 'Narendradeva to Jayadeva II', '那连陀罗提婆至阇耶提婆二世',
             'From Narendradeva\'s restoration with Tibetan help (643): the embassies to the Tang (647, 651) and Wang Xuance\'s campaign, Śivadeva II, Jayadeva II\'s marriage with the daughter of Harṣadeva of Kāmarūpa and the last inscription (733), until the accession of Śaṅkaradeva II (748).',
             '自那连陀罗提婆借吐蕃之助复位（643年）起：遣使唐朝（647、651年）及王玄策之役，湿婆提婆二世，阇耶提婆二世娶迦摩缕波曷利沙提婆之女及末件铭文（733年），至商羯罗提婆二世即位（748年）止。',
             J(15, 700, 'the Kathmandu Valley and the middle hills', '加德满都谷地与中部山地', 0.38),
             CC(g('B', 'Trade route between Tibet and India through Nepal.', '经尼泊尔之吐蕃—印度商道。'), le('C', 'troops sent with Wang Xuance (648).', '随王玄策出兵（648年）。'), g('B', 'Pashupati inscription of Jayadeva II; Buddhist and Śaiva shrines.', '阇耶提婆二世之帕舒帕蒂铭文；佛教与湿婆神殿。'), T_LE,
                g('B', 'Royal edicts and envoys to the Tang.', '王家诏令与遣使唐朝。'), g('B', 'Water conduits (hiti) endowed by kings.', '诸王捐建之引水设施（希提）。'))))
LI.append(X3(748, 879, 'Late Licchavis', '晚期李查维',
             'From the accession of Śaṅkaradeva II (748), with no inscriptions after 733: Mānadeva III, Balirāja and Baladeva known from colophons, until Mānadeva IV and the start of the Nepal era (879).',
             '自商羯罗提婆二世即位（748年）起，733年后已无铭文：见于写本题记之摩那提婆三世、跋利罗阇与跋罗提婆，至摩那提婆四世及尼泊尔纪元之始（879年）止。',
             J(8, 800, 'the Kathmandu Valley', '加德满都谷地', 0.3), CC(le('C', 'valley economy, little recorded.', '谷地经济，记载甚少。'), NOC, le('C', 'manuscript colophons only.', '仅有写本题记。'), T_LE, LEC, ORD)))
SPEC[LIC] = LI

PH = {}
for pid in LEGACY:
    PH[pid] = d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# --- adds: measures and grades
ADDSPEC = {}
VKS = [(G(559, 735, '732–740 CE (Kannauj-Varman Dynasty)', 8.0),
        CC(g('B', 'The Gangetic heartland; possible Kidāra-type coins.', '恒河核心地区；或有基达拉式钱币。'), g('B', 'Campaigns of the Gauḍavaho; defeated by Lalitāditya.', '《高达之死》之征伐；败于罗利多迭多。'),
           g('A', 'Bhavabhūti\'s plays and Vākpati\'s Gauḍavaho at court.', '宫廷之薄婆菩提剧作与婆迦波提《高达之死》。'), T_LE, g('B', 'A large kingdom; envoys to the Tang.', '大王国；遣使唐朝。'), ORD)),
       (G(570, 760, '751–767 CE (Kannauj-Varman Dynasty)', 7.5),
        CC(le('C', 'the Gangetic heartland.', '恒河核心地区。'), NOC, g('B', 'Jain patronage under Āma (Bappabhaṭṭi).', '阿摩时之耆那教护持（巴帕跋提）。'), T_LE, le('C', 'weak kings (Jain chronicles).', '弱主（耆那教编年）。'), ORD))]
AYS = (J(300, 780, 'the Kannauj kingdom in the Ganges–Yamunā Doab', '恒河—亚穆纳河间地之曲女城王国', 4.5),
       CC(le('C', 'the Gangetic heartland.', '恒河核心地区。'), le('C', 'defeated by the Pratiharas and the Palas.', '败于普拉蒂哈拉与波罗。'), LEC, T_LE, KG, ORD))
ADDSPEC[VKA] = VKS + ([] if A2 else [AYS])
if A2:
    ADDSPEC[AYU] = [AYS]
ADDSPEC[HAB] = [(G(230, 900, '860–935 CE (Sind-Habbari Dynasty)', 1.5),
                 CC(g('B', 'Mansura a wealthy caravan and river-trade city (Istakhri, Ibn Hawqal).', '曼苏拉为富庶之商队与河运城市（伊斯塔赫里、伊本·豪卡勒）。'), NOC, g('B', 'Arabic learning and coinage at Mansura.', '曼苏拉之阿拉伯学术与钱币。'), T_LE,
                    g('B', 'Hereditary emirs continuing the caliphal administration.', '延续哈里发行政之世袭埃米尔。'), ORD)),
                (G(229, 980, '936–979 CE (Sind-Habbari Dynasty)', 1.6),
                 CC(g('B', 'Prosperous Mansura (al-Maqdisi, 985).', '繁荣之曼苏拉（穆卡达西，985年）。'), le('C', 'no campaigns of note; overrun by Mahmud.', '无重要征战；为马哈茂德所破。'), g('B', 'Zahiri scholarship; Ismaili daʿwa in Sindh.', '扎希里派学术；信德之伊斯玛仪派宣教。'), T_LE,
                    le('C', 'hereditary emirs.', '世袭埃米尔。'), ORD))]
if A3:
    ADDSPEC[TAK] = [(J(90, 640, 'from the Beas to the Indus (Xuanzang)', '自毗湿河至印度河（玄奘）', 1.5),
                     CC(le('C', 'rice, wheat and metals (Xuanzang).', '稻、麦与金属（玄奘）。'), le('C', 'Alakhāna\'s war with Kashmir (c. 902).', '阿罗迦那与克什米尔之战（约902年）。'), le('C', 'Hindu shrines and some Buddhist monasteries.', '印度教神殿与少数佛寺。'), T_LE, KG, ORD))]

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
            d.move_rulers([rid], pid, reason='belongs to this polity (S156)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
FL = dict(sp='floruit', ep='')
MAHA, MAD, RAJA, KING, EMIR, REG = 'title.maharaja', 'title.maharajadhiraja', 'title.raja', 'title.king', 'title.emir', 'title.regent'

# Varman dynasty of Kamarupa (enwiki "Varman dynasty"; Sircar, EI 31, for the same estimates)
LV = ('enwiki "Varman dynasty"; Sircar (EI 31)', '英文维基“跋摩王朝”；瑟卡尔（《印度碑铭集》第31卷）')
GEN = ('reign estimated at about 24 years a generation from the Dubi and Nidhanpur genealogy', '在位年按杜比与尼丹普尔世系每代约24年估算')
VLIST = [('R003728', 'Pushyavarman', '富沙跋摩', 350, 374, 'founder; a contemporary of Samudragupta', '始祖；与沙摩陀罗笈多同时'),
         ('R003729', 'Samudravarman', '沙摩陀罗跋摩', 374, 398, 'named after Samudragupta; accepted as overlord by local rulers', '以沙摩陀罗笈多为名；为地方统治者奉为宗主'),
         ('R003730', 'Balavarman', '跋罗跋摩', 398, 422, '', ''), ('R003731', 'Kalyāṇavarman', '迦利耶那跋摩', 422, 446, 'occupied Ḍavāka', '占领达婆迦'),
         ('R003732', 'Gaṇapativarman', '伽那钵底跋摩', 446, 470, '', '')]
for rid, en, zh, s, e, xe, xz in VLIST:
    if A1:
        R(VAR, rid, en, zh, s, e, MAD, lst=LV, x_en=(xe + '; ' if xe else '') + GEN[0], x_zh=(xz + '；' if xz else '') + GEN[1])
    else:
        DEL(rid, 'known only from the 7th-century genealogy, before the counted start (S156 D1 b, v1.16)')
R(VAR, 'R003733', 'Mahendravarman', '摩醯因陀罗跋摩', 470, 494, MAD, lst=LV, x_en='two horse sacrifices; probably the Mahārājādhirāja Surendravarman of the Umachal inscription (Sircar)', x_zh='两行马祭；疑即乌玛查尔铭文之王中之王苏连陀罗跋摩（瑟卡尔）', alt_en='Surendravarman', alt_zh='苏连陀罗跋摩')
R(VAR, 'R003734', 'Nārāyaṇavarman', '那罗延那跋摩', 494, 518, MAD, lst=LV, x_en='performed the horse sacrifice', x_zh='行马祭', alt_en='Narayanavarman', alt_zh='那罗延跋摩')
R(VAR, 'R003735', 'Bhūtivarman', '菩提跋摩', 518, 542, MAD, lst=LV, x_en='Mahābhūtavarman; horse sacrifice; the Badaganga inscription of Gupta year 234 (553–554) falls after the estimated reign', x_zh='即摩诃菩提跋摩；马祭；笈多纪元234年（553—554年）之巴达甘加铭文晚于所估在位年', alt_en='Mahabhutavarman', alt_zh='摩诃菩提跋摩')
R(VAR, 'R003736', 'Candramukhavarman', '旃陀罗目佉跋摩', 542, 566, MAD, lst=LV, alt_en='Chandramukhavarman', alt_zh='旃陀罗目佉跋摩')
R(VAR, 'R003737', 'Sthitavarman', '悉底多跋摩', 566, 590, MAD, lst=LV, x_en='victories over Gauḍa; two horse sacrifices; moved the capital', x_zh='胜高达；两行马祭；迁都')
R(VAR, 'R003738', 'Susthitavarman', '苏悉底多跋摩', 590, 595, MAD, lst=LV, x_en='defeated by Mahāsenagupta on the Lauhitya (Aphsad inscription)', x_zh='于罗希底耶河败于摩诃犀那笈多（阿普萨德铭文）')
R(VAR, 'R003739', 'Supratiṣṭhitavarman', '苏钵罗底悉底多跋摩', 595, 600, MAD, lst=LV, x_en='died without an heir', x_zh='无嗣而终', alt_en='Supratisthitavarman', alt_zh='苏钵罗底悉底多跋摩')
R(VAR, 'R003740', 'Bhāskaravarman', '婆什迦罗跋摩', 600, 650, MAD, lst=LV, x_en='Kumāra; ally of Harsha; host of Xuanzang; Nidhanpur grant from Karṇasuvarṇa', x_zh='即鸠摩罗王；戒日王之盟友；接待玄奘；自羯罗拏苏伐剌那颁发尼丹普尔赐地', alt_en='Bhaskaravarman', alt_zh='拘摩罗王')
R(VAR, 'R003741', 'Avantivarman', '阿槃底跋摩', 650, 655, MAD, lst=('enwiki "Mlechchha dynasty" and "Kamarupa"', '英文维基“蔑戾车王朝”与“迦摩缕波”'), x_en='patron named in the last verse of the Mudrārākṣasa (conjectural); overthrown by Sālastambha', x_zh='《指环印》末颂所称之护主（推测）；为娑罗悉檀婆所推翻')

# Mlechchha dynasty (enwiki; Sircar EI 29/32)
LMl = ('enwiki "Mlechchha dynasty"; Sircar (EI 29, 32)', '英文维基“蔑戾车王朝”；瑟卡尔（《印度碑铭集》第29、32卷）')
R(MLE, 'R004923', 'Sālastambha', '娑罗悉檀婆', 655, 670, MAD, lst=LMl, x_en='founder, "lord of the Mlecchas"; legacy start 650 moved to 655 after Avantivarman', x_zh='始祖，“蔑戾车之主”；旧数据650年起，依阿槃底跋摩之后改为655年', alt_en='Salastambha', alt_zh='萨罗悉檀婆')
R(MLE, 'R004924', 'Harṣavarman', '曷利沙跋摩', 725, 745, MAD, lst=LMl, x_en='Harṣadeva; father-in-law of Jayadeva II of Nepal (Pashupati inscription)', x_zh='即曷利沙提婆；尼泊尔阇耶提婆二世之岳父（帕舒帕蒂铭文）', alt_en='Harshadeva', alt_zh='曷利沙提婆')
R(MLE, 'R004925', 'Harjaravarman', '诃遮罗跋摩', 815, 832, MAD, lst=LMl, x_en='Tezpur rock inscription of Gupta year 510 (829); Hayunthal grant', x_zh='笈多纪元510年（829年）之提斯浦尔岩刻；哈云塔尔赐地', alt_en='Harjjaravarman', alt_zh='诃遮罗跋摩')
R(MLE, 'R004926', 'Vanamālavarman', '婆那摩罗跋摩', 832, 855, MAD, lst=LMl, x_en='Tezpur and Parbatiya plates', x_zh='提斯浦尔与帕尔巴蒂亚铜版', alt_en='Vanamalavarmadeva', alt_zh='婆那摩罗跋摩提婆')
R(MLE, 'R004927', 'Jayamāla', '阇耶摩罗', 855, 860, MAD, lst=LMl, alt_en='Virabahu', alt_zh='毗罗婆睺')
R(MLE, 'R004928', 'Balavarman III', '跋罗跋摩三世', 860, 880, MAD, lst=LMl, x_en='Sircar assigns a Balavarman c. 885–910', x_zh='瑟卡尔定一跋罗跋摩约885—910年')
R(MLE, 'R004929', 'Tyāgasiṃha', '底耶伽僧诃', 890, 900, MAD, lst=LMl, x_en='the twenty-first and last king; died without an heir', x_zh='第二十一王，末王；无嗣而终', alt_en='Tyagasimha', alt_zh='底耶伽僧诃')

# Pala dynasty of Kamarupa
LPk = ('enwiki "Pala dynasty (Kamarupa)"', '英文维基“波罗王朝（迦摩缕波）”')
for rid, en, zh, s, e, xe, xz, ae, az in [
        ('R006701', 'Brahmapāla', '梵天波罗', 900, 920, 'elected by the subjects after Tyāgasiṃha', '底耶伽僧诃之后由臣民推举', 'Brahma Pala', '梵天波罗'),
        ('R006702', 'Ratnapāla', '罗怛那波罗', 920, 960, 'founded Durjayā; the Bargaon and Sualkuchi grants', '建难胜城；巴尔冈与苏阿尔库奇赐地', 'Ratna Pala', '宝护'),
        ('R006703', 'Indrapāla', '因陀罗波罗', 960, 990, '', '', 'Indra Pala', '帝护'),
        ('R006704', 'Gopāla', '瞿波罗', 990, 1015, 'also Gopālavarman', '亦称瞿波罗跋摩', 'Gopalavarman', '瞿波罗跋摩'),
        ('R006705', 'Harṣapāla', '曷利沙波罗', 1015, 1035, '', '', 'Harsha Pala', '喜护'),
        ('R006706', 'Dharmapāla', '达磨波罗', 1035, 1060, 'grants from Kāmarūpanagara', '自迦摩缕波城颁发之赐地', 'Dharma Pala', '法护'),
        ('R006707', 'Jayapāla', '阇耶波罗', 1075, 1100, 'the last king; Kāmarūpa invaded by Rāmapāla', '末王；迦摩缕波为罗摩波罗所侵', 'Jaya Pala', '胜护')]:
    R(PAK, rid, en, zh, s, e, MAD, lst=LPk, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)

# Rai dynasty (Chachnama, through enwiki)
LR = ('enwiki "Rai dynasty" (the Chachnama)', '英文维基“莱伊王朝”（《查赤纪》）')
if A4:
    R(RAI, None, 'Rai Diwaji', '莱伊·迪瓦吉', 489, '', RAJA, lst=LR, x_en='first king; known only by name, as are Rai Sahiras I and Rai Sahasi I (not listed: no dated bound); Rai Sahiras II, killed fighting the army of Nimruz, is undated', x_zh='首王；与莱伊·萨希拉斯一世、莱伊·萨哈西一世同仅知其名（后二者无可系之年，不列）；战死于尼姆鲁兹之军之莱伊·萨希拉斯二世年代不详', alt_en='Rai Dewaji', alt_zh='莱伊·德瓦吉')
    R(RAI, None, 'Rai Sahasi II', '莱伊·萨哈西二世', '', 632, RAJA, lst=LR, x_en='the last king; died childless, and his secretary Chach married his widow and took the throne (N. A. Baloch dates him 626–652)', x_zh='末王；无子而终，其书记查赤娶其遗孀而登位（巴洛奇定其为626—652年）')

# Chach dynasty
LC = ('enwiki "Chach dynasty" (the Chachnama)', '英文维基“查赤王朝”（《查赤纪》）')
R(CHA, 'R004898', 'Chach', '查赤', 632, 671, MAHA, lst=LC, x_en='a Brahmin, secretary of Rai Sahasi II; married his widow', x_zh='婆罗门，莱伊·萨哈西二世之书记；娶其遗孀', alt_en='Chach of Aror', alt_zh='阿洛尔之查赤')
R(CHA, 'R004899', 'Chandar', '旃达尔', 671, 679, MAHA, lst=LC, x_en='brother of Chach', x_zh='查赤之弟')
R(CHA, None, 'Dahirsiya', '达希尔西亚', 671, 701, MAHA, lst=LC, x_en='son of Chach, ruled from Brahmanabad beside Chandar and then Dāhir', x_zh='查赤之子，与旃达尔及其后之达希尔并立，据婆罗门纳巴德')
R(CHA, 'R004900', 'Dāhir', '达希尔', 679, 712, MAHA, ep='', lst=LC, x_en='son of Chach, from Aror (enwiki infobox 695–712); killed fighting Muḥammad ibn al-Qāsim', x_zh='查赤之子，据阿洛尔（英文维基信息框作695—712年）；战死于对穆罕默德·本·卡西姆之役', alt_en='Raja Dahir', alt_zh='达希尔王')

# Kalachuris of Mahishmati
LK = ('enwiki "Kalachuris of Mahishmati"', '英文维基“摩酰湿摩蒂迦罗朱利王朝”')
R(KAL, 'R004557', 'Kṛṣṇarāja', '黑天王', 550, 575, MAHA, lst=LK, x_en='first known king; silver coins (Krishnaraja-rupaka)', x_zh='首位可知之王；银币（“黑天王银币”）', alt_en='Krishnaraja', alt_zh='克里什那罗阇')
R(KAL, 'R004558', 'Śaṅkaragaṇa', '商羯罗伽那', 575, 600, MAD, lst=LK, x_en='Abhona plates of 597 from the camp at Ujjayinī; took the titles of Skandagupta', x_zh='自邬阇衍那军营颁发之597年阿波那铜版；袭塞建陀笈多之称号', alt_en='Shankaragana', alt_zh='商羯罗伽那')
R(KAL, 'R004559', 'Buddharāja', '佛陀王', 600, 625, MAD, lst=LK, x_en='Vadner and Sarsavani grants (609–610) from Vidiśā and Ānandapura; lost sovereignty to the Chalukyas', x_zh='自毗地沙与阿难陀补罗颁发之瓦德内尔与萨尔萨瓦尼赐地（609—610年）；失主权于遮娄其', alt_en='Buddharaja', alt_zh='佛陀罗阇')

# Karkota dynasty (enwiki table, Kalhana via Stein; Witzel adds about 25 years)
LKr = ('enwiki "Karkota dynasty" (Kalhana\'s chronology)', '英文维基“卡尔科塔王朝”（迦尔诃那年代）')
for rid, en, zh, s, e, xe, xz, ae, az in [
        ('R004877', 'Durlabhavardhana', '陀罗婆伐弹那', 625, 662, 'Prajñāditya; founder', '即般若迭多；始祖', 'Prajnaditya', '般若迭多'),
        ('R004878', 'Durlabhaka', '陀罗婆迦', 662, 712, 'Pratāpāditya', '即钵罗多波迭多', 'Pratapaditya', '钵罗多波迭多'),
        ('R004879', 'Candrāpīḍa', '旃陀罗毕陀', 712, 720, 'Vajrāditya; the Zhentuoluobili of the Tang shu; embassy to the Tang (713), Tang title "King of Kashmir" (720)', '即伐折罗迭多；《唐书》之真陀罗秘利；遣使唐朝（713年），受唐封“个失蜜国王”（720年）', 'Chandrapida', '真陀罗秘利'),
        ('R004880', 'Tārāpīḍa', '多罗毕陀', 720, 724, 'Udayāditya', '即优陀耶迭多', 'Tarapida', '天木'),
        ('R004881', 'Lalitāditya Muktāpīḍa', '罗利多迭多·目多毕陀', 724, 760, 'the Muduobi of the Tang shu; founder of Parihāsapura and the Mārtaṇḍa temple', '即《唐书》之木多笔；建波利诃娑补罗与摩尔丹神庙', 'Lalitaditya', '木多笔'),
        ('R004882', 'Kuvalayāpīḍa', '鸠缚罗耶毕陀', 760, 761, 'abdicated after a year (legacy name "Kuvalayaditya")', '在位一年后退位（旧数据名“鸠缚罗耶迭多”）', 'Kuvalayaditya', '鸠缚罗耶迭多'),
        ('R004883', 'Vajrāditya', '伐折罗迭多', 761, 768, 'Bappiyaka; the governor of Sindh raided Kashmir', '即跋比耶迦；信德总督侵扰克什米尔', 'Bappiyaka', '跋比耶迦'),
        ('R004884', 'Pṛthivyāpīḍa I', '钵栗他毗耶毕陀一世', 768, 772, '', '', 'Prithivyapida I', '钵栗他毗耶毕陀一世'),
        ('R004885', 'Saṃgrāmāpīḍa I', '僧伽罗摩毕陀一世', 772, 779, 'Kalhana gives him seven days; the enwiki table 772–779', '迦尔诃那称其在位七日；英文维基表作772—779年', 'Sangramapida', '僧伽罗摩毕陀'),
        ('R004886', 'Jayāpīḍa', '阇耶毕陀', 779, 813, 'Vinayāditya; Udbhaṭa and Vāmana at his court', '即毗那耶迭多；宫廷有乌德跋吒与伐摩那', 'Vinayaditya', '毗那耶迭多'),
        ('R004887', 'Lalitāpīḍa', '罗利多毕陀', 813, 825, '', '', 'Lalitapida', '罗利多毕陀'),
        ('R004888', 'Saṃgrāmāpīḍa II', '僧伽罗摩毕陀二世', 825, 832, 'Pṛthivyāpīḍa II', '即钵栗他毗耶毕陀二世', 'Prithivyapida II', '钵栗他毗耶毕陀二世'),
        ('R004889', 'Cippaṭajayāpīḍa', '质波吒阇耶毕陀', 832, 844, 'Bṛhaspati; a child ruled by his mother\'s five brothers; legacy end 855 corrected to his death (enwiki text: crowned 837/838, murdered c. 840; the end follows the 12 years of Kalhana)', '即毗诃波提；由其母之五兄弟执政之幼主；旧数据终于855年，改为其死年（英文维基正文：837/838年加冕，约840年遇害；终年依迦尔诃那所记12年）', 'Chippata-Jayapida', '质波吒阇耶毕陀')]:
    R(KAR, rid, en, zh, s, e, MAD, lst=LKr, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)
R(KAR, None, 'Ajitāpīḍa', '阿耆多毕陀', 844, '', MAD, ep='', lst=LKr, x_en='son of Tribhuvanāpīḍa; puppet king installed by Utpala', x_zh='三界毕陀之子；优钵罗所立之傀儡王', alt_en='Ajitapida', alt_zh='阿耆多毕陀')
R(KAR, None, 'Anaṅgāpīḍa', '阿难伽毕陀', 850, '', MAD, **FL, lst=LKr, x_en='puppet king installed by Mamma (year approximate)', x_zh='摩摩所立之傀儡王（年份为约数）', alt_en='Anangapida', alt_zh='阿难伽毕陀')
R(KAR, None, 'Utpalāpīḍa', '优钵罗毕陀', '', 855, MAD, lst=LKr, x_en='son of Ajitāpīḍa; puppet king installed by Sukhavarman; deposed by Avantivarman', x_zh='阿耆多毕陀之子；苏伽跋摩所立之傀儡王；为阿槃底跋摩所废', alt_en='Utpalapida', alt_zh='优钵罗毕陀')

# Utpala dynasty (enwiki table, Kalhana)
LU = ('enwiki "Utpala dynasty" (Kalhana\'s chronology)', '英文维基“乌特帕拉王朝”（迦尔诃那年代）')
ULIST = [('R006372', 'Avantivarman', '阿槃底跋摩', 855, 883, MAD, 'founder; his minister Suyya', '始祖；其大臣苏耶', ''),
         ('R006373', 'Śaṅkaravarman', '商羯罗跋摩', 883, 902, MAD, 'enwiki infobox 885–902 (a civil war followed Avantivarman\'s death); killed by an arrow on campaign', '英文维基信息框作885—902年（阿槃底跋摩死后有内战）；征途中中箭而亡', 'Shankaravarman'),
         ('R006374', 'Gopālavarman', '牛护跋摩', 902, 904, MAD, 'under the regency of his mother Sugandhā', '由其母苏乾陀摄政', 'Gopalavarman'),
         ('R006375', 'Saṅkaṭa', '僧迦吒', 904, 904, MAD, 'reigned ten days', '在位十日', 'Sankata'),
         ('R006376', 'Sugandhā', '苏乾陀', 904, 906, 'title.maharani', 'queen regnant', '女王', 'Sugandha'),
         ('R006377', 'Pārtha', '波利他', 906, 921, MAD, 'crowned at ten, under his father Nirjitavarman as regent', '十岁即位，由其父尼耆多跋摩摄政', 'Partha'),
         ('R006378', 'Nirjitavarman', '尼耆多跋摩', 921, 922, MAD, '', '', ''),
         ('R006379', 'Cakravarman', '斫羯罗跋摩', 922, 933, MAD, 'first reign', '第一次在位', 'Chakravarman'),
         ('R006380', 'Śūravarman I', '输罗跋摩一世', 933, 934, MAD, '', '', 'Shuravarman I'),
         ('R006381', 'Pārtha', '波利他', 934, 935, MAD, 'second reign', '第二次在位', 'Partha'),
         ('R006382', 'Cakravarman', '斫羯罗跋摩', 935, 935, MAD, 'second reign', '第二次在位', 'Chakravarman'),
         ('R006383', 'Śaṅkaravardhana', '商羯罗伐弹那', 935, 936, MAD, 'or Śambhuvardhana; bought the throne from the Tantrins', '或作商菩伐弹那；自坦特林购得王位', 'Shankaravardhana'),
         ('R006384', 'Cakravarman', '斫羯罗跋摩', 936, 937, MAD, 'third reign, restored with the Ḍāmaras', '第三次在位，借达摩罗复位', 'Chakravarman'),
         ('R006385', 'Unmattāvanti', '狂阿槃底', 937, 939, MAD, '"the mad Avanti"', '“狂阿槃底”', 'Unmattavanti'),
         ('R006386', 'Śūravarman II', '输罗跋摩二世', 939, 939, MAD, 'last of Avantivarman\'s house', '阿槃底跋摩家族之末', 'Shuravarman II'),
         ('R006387', 'Yaśaskara', '耶舍什迦罗', 939, 948, MAD, 'a Brahmin elected by an assembly; legacy 939–939 corrected to enwiki 939–948', '经集会推举之婆罗门；旧数据939—939年依英文维基改为939—948年', 'Yashaskara-deva'),
         ('R006388', 'Varṇaṭa', '伐罗那吒', 948, 948, MAD, '', '', 'Varnata'),
         ('R006389', 'Saṃgrāmadeva', '僧伽罗摩提婆', 948, 949, MAD, 'a child, killed by Parvagupta', '幼主，为钵罗婆笈多所杀', 'Sangramadeva'),
         ('R006390', 'Parvagupta', '钵罗婆笈多', 949, 950, MAD, 'usurper; legacy start 948', '篡位者；旧数据起于948年', ''),
         ('R006391', 'Kṣemagupta', '叉摩笈多', 950, 958, MAD, 'husband of Diddā (legacy name "Khemgupta")', '狄达之夫（旧数据名“Khemgupta”）', 'Khemgupta'),
         ('R006392', 'Abhimanyu II', '阿毗曼尼由二世', 958, 972, MAD, 'under Diddā\'s regency', '由狄达摄政', ''),
         ('R006393', 'Nandigupta', '难提笈多', 972, 973, MAD, 'under Diddā\'s regency', '由狄达摄政', ''),
         ('R006394', 'Tribhuvanagupta', '三界笈多', 973, 975, MAD, 'under Diddā\'s regency', '由狄达摄政', ''),
         ('R006395', 'Bhīmagupta', '毗摩笈多', 975, 980, MAD, 'under Diddā\'s regency; deposed by her', '由狄达摄政；为其所废', 'Bhimagupta'),
         ('R006396', 'Diddā', '狄达', 980, 1003, 'title.maharani', 'queen regnant to her death (enwiki table "980 to 1009/1012"; the infobox and Kalhana 1003)', '女王，至其去世（英文维基表作“980至1009/1012年”；信息框与迦尔诃那作1003年）', 'Didda')]
for rid, en, zh, s, e, t, xe, xz, ae in ULIST:
    R(UTP, rid, en, zh, s, e, t, lst=LU, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=(zh if ae else ''))
R(UTP, None, 'Diddā', '狄达', 958, 980, REG, role='regent', lst=LU, x_en='queen mother, regent for her son and grandsons', x_zh='太后，为其子与诸孙摄政', alt_en='Didda', alt_zh='狄达')

# Hindu Shahis (enwiki; al-Biruni's list; Rehman for the start)
LH = ('enwiki "Hindu Shahis" (al-Biruni\'s list; Verdon and Rahman)', '英文维基“印度沙希”（比鲁尼王表；韦尔东与拉赫曼）')
for rid, en, zh, s, e, xe, xz, ae, az, ep in [
        ('R006084', 'Kallar', '迦罗', 822, 850, 'Kalarapāla; a Brahmin vazir who deposed Lagaturman; Verdon dates him c. 822–870', '即迦罗罗波罗；废黜拉伽图尔曼之婆罗门大臣；韦尔东定为约822—870年', 'Kalarapala', '迦罗罗波罗', 'circa'),
        ('R006085', 'Sāmantadeva', '萨曼多提婆', 850, 870, 'Sāmand of al-Biruni; captured at Kabul by Ya\'qub (870)', '即比鲁尼之萨曼德；870年于喀布尔为叶尔孤卜所俘', 'Samanta', '萨曼多', 'circa'),
        ('R006086', 'Lalliya', '罗利耶', 870, 902, 'known from Kalhana; recovered Kabul; legacy end 903', '见于迦尔诃那；收复喀布尔；旧数据终于903年', '', '', 'circa'),
        ('R006087', 'Kamalavarman', '迦摩罗跋摩', 902, 921, 'Toramāṇa (Kamaluka), son of Lalliya, installed by Gopālavarman of Kashmir (903); legacy start 903', '即头罗曼（迦摩卢迦），罗利耶之子，由克什米尔之牛护跋摩扶立（903年）；旧数据起于903年', 'Toramana', '头罗曼', 'circa'),
        ('R006088', 'Bhīmadeva', '毗摩提婆', 921, 964, 'paramabhaṭṭāraka mahārājādhirāja (Dewai inscription); took Ghazni with the Lawiks (c. 963)', '至尊王中之王（德瓦伊铭文）；与拉维克共取加兹尼（约963年）', 'Bhimadeva', '毗摩提婆', 'circa'),
        ('R006089', 'Jayapāla', '阇耶波罗', 964, 1001, 'defeated at Peshawar (1001); died 1002', '败于白沙瓦（1001年）；1002年卒', 'Jayapala', '阇耶波罗', ''),
        ('R006090', 'Ānandapāla', '阿难陀波罗', 1001, 1010, '', '', 'Anandapala', '阿难陀波罗', 'circa'),
        ('R006091', 'Trilocanapāla', '三眼波罗', 1010, 1021, 'killed by mutinous troops (AH 412)', '为叛兵所杀（伊斯兰历412年）', 'Trilochanapala', '三眼波罗', 'circa'),
        ('R006092', 'Bhīmapāla', '毗摩波罗', 1021, 1026, 'the last; died 1026', '末王；1026年卒', 'Bhimapala', '毗摩波罗', '')]:
    R(HSH, rid, en, zh, s, e, MAD, ep=ep, lst=LH, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=az)

# Lawik dynasty
LL = ('enwiki "Lawik dynasty"', '英文维基“拉维克王朝”')
R(LAW, None, 'Wujwir Lawik', '乌吉维尔·拉维克', 750, '', KING, lst=LL, x_en='built an idol temple at Ghazni; dates unknown (start of the span)', x_zh='于加兹尼建偶像神庙；年代不详（跨度之始）')
R(LAW, None, 'Khanan Lawik', '哈南·拉维克', 782, '', KING, **FL, lst=LL, x_en='son of Wujwir; converted to Islam c. 782 and apostatised (c. 784)', x_zh='乌吉维尔之子；约782年皈依伊斯兰教，后叛教（约784年）', alt_en='Khaqan', alt_zh='可汗')
R(LAW, None, 'Abu Mansur Aflah Lawik', '阿布·曼苏尔·阿夫拉赫·拉维克', 877, '', KING, **FL, lst=LL, x_en='made tributary at Gardez by Ya\'qub ibn al-Layth (877)', x_zh='877年于加德兹为叶尔孤卜·本·莱斯降为纳贡者')
R(LAW, None, 'Abu Bakr Lawik', '阿布·伯克尔·拉维克', 962, '', KING, **FL, lst=LL, x_en='lost Ghazni to Alp-Tegin (962) and recovered it with Bhīmadeva\'s help (c. 965); died before 977', x_zh='962年失加兹尼于阿尔普特勤，约965年借毗摩提婆之助收复；977年前卒')
R(LAW, None, 'Abu Ali Lawik', '阿布·阿里·拉维克', '', 977, KING, lst=LL, x_en='son of Abu Bakr; invited back by the people of Ghazni, killed at Charkh fighting Sabuktigin (977)', x_zh='阿布·伯克尔之子；应加兹尼民众之邀回归，977年于恰尔赫战死于对萨布克提金之役')

# Emirate of Multan
LMu = ('enwiki "Emirate of Multan"', '英文维基“木尔坦埃米尔国”')
R(MUL, None, 'Muḥammad ibn al-Qāsim ibn Munabbih', '穆罕默德·本·卡西姆·本·穆纳比赫', 861, '', EMIR, lst=LMu, x_en='first of the Banū Munabbih at Multan (al-Biruni); silver dammas with the epithet Mihiradeva; dates unknown (start of the span)', x_zh='木尔坦穆纳比赫家族之首（比鲁尼）；铸有“密希罗天”称号之银币；年代不详（跨度之始）')
R(MUL, None, 'Abu Lahab al-Munabbih ibn Asad', '阿布·拉哈卜·穆纳比赫·本·阿萨德', 915, '', EMIR, **FL, lst=LMu, x_en='ruler at al-Masudi\'s visit (after 912)', x_zh='麦斯欧迪来访时（912年后）之统治者')
R(MUL, None, 'Jalam ibn Shayban', '贾拉姆·本·谢班', 959, 985, 'title.dai', lst=LMu, x_en='Fatimid dāʿī; destroyed the sun temple', x_zh='法蒂玛之达伊；毁太阳神庙')
R(MUL, None, 'Ḥamīd', '哈米德', 985, 997, EMIR, lst=LMu, x_en='Sheikh Hamid; origin disputed (Lodi or Lawi in Firishta)', x_zh='谢赫·哈米德；出身有争议（菲里什塔作洛迪或拉维）', alt_en='Sheikh Hamid', alt_zh='谢赫·哈米德')
R(MUL, None, 'Abu\'l-Fatḥ Dāʾūd', '阿布·法特赫·达乌德', 997, 1010, EMIR, ep='', lst=LMu, x_en='grandson of Ḥamīd; tributary to Mahmud from 1006; imprisoned at Ghurak (1010)', x_zh='哈米德之孙；1006年起向马哈茂德纳贡；1010年被囚于古拉克', alt_en='Fateh Daud', alt_zh='法塔赫·达乌德')

# Licchavis of Nepal (enwiki list after Tamot and Alsop)
LLi = ('enwiki "Licchavis of Nepal" (Tamot and Alsop)', '英文维基“尼泊尔李查维王朝”（塔莫特与阿尔索普）')
if A5:
    R(LIC, None, 'Vṛṣadeva', '毗利沙提婆', 400, '', MAHA, lst=LLi, x_en='great-grandfather of Mānadeva I (Changu Narayan inscription)', x_zh='摩那提婆一世之曾祖（昌古那拉扬铭文）', alt_en='Vishvadeva', alt_zh='毗湿婆提婆')
    R(LIC, None, 'Śaṅkaradeva I', '商羯罗提婆一世', 425, '', MAHA, **FL, lst=LLi, x_en='grandfather of Mānadeva I', x_zh='摩那提婆一世之祖父', alt_en='Shankaradeva I', alt_zh='商羯罗提婆一世')
    R(LIC, None, 'Dharmadeva', '达磨提婆', 450, 464, MAHA, lst=LLi, x_en='father of Mānadeva I', x_zh='摩那提婆一世之父')
LIS = [('R023559', 'Mānadeva I', '摩那提婆一世', 464, 505, MAHA, 'Changu Narayan pillar (464); campaigns east and west', '昌古那拉扬石柱（464年）；东西征伐', 'Manadeva I', '', 'circa'),
       (None, 'Mahīdeva', '摩醯提婆', 505, 506, MAHA, 'few sources', '史料甚少', 'Mahideva', '', 'circa'),
       ('R023560', 'Vasantadeva', '婆珊多提婆', 506, 532, MAHA, '', '', '', '', 'circa'),
       (None, 'Vāmanadeva', '筏摩那提婆', 538, '', MAHA, 'Śaka year 460; also Vardhamānadeva', '塞种纪元460年；亦作伐驮摩那提婆', 'Vardhamanadeva', 'fl', ''),
       (None, 'Rāmadeva', '罗摩提婆', 545, '', MAHA, 'Śaka year 467', '塞种纪元467年', 'Ramadeva', 'fl', ''),
       (None, 'Gaṇadeva', '伽那提婆', 560, 565, MAHA, '', '', 'Ganadeva', '', 'circa'),
       (None, 'Gaṅgādeva', '恒伽提婆', 567, 573, MAHA, '', '', 'Gangadeva', '', 'circa'),
       (None, 'Mānadeva II', '摩那提婆二世', 575, '', MAHA, 'few sources', '史料甚少', 'Manadeva II', 'fl', ''),
       ('R023561', 'Śivadeva I', '湿婆提婆一世', 590, 604, MAHA, 'Aṃśuvarman his mahāsāmanta', '鸯输伐摩为其大藩臣', 'Shivadeva I', '', 'circa'),
       ('R023562', 'Aṃśuvarman', '鸯输伐摩', 605, 621, MAHA, 'mahāsāmanta who took the royal style; coins "Śrī Aṃśuvarmā"; not a Licchavi (Thakuri)', '称王号之大藩臣；钱币铭“吉祥鸯输伐摩”；非李查维（塔库里）', 'Amshuverma', '', 'circa'),
       ('R023563', 'Udayadeva', '优陀耶提婆', 621, 624, MAHA, 'father of Narendradeva; deposed', '那连陀罗提婆之父；被废', '', '', 'circa'),
       (None, 'Dhruvadeva', '陀鲁婆提婆', 624, 625, MAHA, 'with Jiṣṇugupta as effective ruler', '以胜笈多为实际统治者', '', '', 'circa'),
       (None, 'Bhīmārjunadeva', '毗摩阿周那提婆', 631, 641, MAHA, 'Licchavi king under the Ābhīra Guptas', '阿毗罗笈多掌权下之李查维王', 'Bhimarjunadeva', '', 'circa'),
       ('R023564', 'Narendradeva', '那连陀罗提婆', 643, 679, MAHA, 'restored with Tibetan help; envoys to the Tang (647, 651)', '借吐蕃之助复位；遣使唐朝（647、651年）', 'Narendra Deva', '', 'circa'),
       ('R023565', 'Śivadeva II', '湿婆提婆二世', 694, 705, MAHA, '', '', 'Shivadeva II', '', 'circa'),
       ('R023566', 'Jayadeva II', '阇耶提婆二世', 713, 733, MAHA, 'Pashupati inscription (733); married the daughter of Harṣadeva of Kāmarūpa', '帕舒帕蒂铭文（733年）；娶迦摩缕波曷利沙提婆之女', '', '', 'circa'),
       ('R023567', 'Śaṅkaradeva II', '商羯罗提婆二世', 748, 749, MAHA, '', '', 'Shankaradeva II', '', 'circa'),
       (None, 'Mānadeva III', '摩那提婆三世', 756, '', MAHA, 'colophon', '写本题记', 'Manadeva III', 'fl', ''),
       (None, 'Balirāja', '跋利罗阇', 826, '', MAHA, 'colophon', '写本题记', 'Baliraja', 'fl', ''),
       (None, 'Baladeva', '跋罗提婆', 847, '', MAHA, 'colophon', '写本题记', '', 'fl', ''),
       ('R023568', 'Mānadeva IV', '摩那提婆四世', 875, 879, MAHA, 'the last Licchavi king named', '可知之末代李查维王', 'Manadeva IV', '', 'circa')]
for rid, en, zh, s, e, t, xe, xz, ae, fl, ep in LIS:
    kw = dict(FL) if fl else dict(ep=ep)
    R(LIC, rid, en, zh, s, e, t, lst=LLi, x_en=xe, x_zh=xz, alt_en=ae, alt_zh=(zh if ae else ''), **kw)
R(LIC, None, 'Bhaumagupta', '普摩笈多', 567, 590, 'title.mahasamanta', role='effective_ruler', lst=LLi, x_en='Ābhīra Gupta noble holding power under Gaṅgādeva and his successors ("probably not a king")', x_zh='恒伽提婆及其后继者时掌权之阿毗罗笈多贵族（“疑非国王”）', alt_en='Bhumigupta', alt_zh='普弥笈多')
R(LIC, None, 'Jiṣṇugupta', '胜笈多', 624, 635, 'title.mahasamanta', role='effective_ruler', lst=LLi, x_en='Ābhīra Gupta ruling through Dhruvadeva and Bhīmārjunadeva', x_zh='借陀鲁婆提婆与毗摩阿周那提婆执政之阿毗罗笈多', alt_en='Jishnugupta', alt_zh='吉湿努笈多')
R(LIC, None, 'Viṣṇugupta', '毗湿奴笈多', 635, 641, 'title.mahasamanta', role='effective_ruler', lst=LLi, x_en='son of Jiṣṇugupta', x_zh='胜笈多之子', alt_en='Vishnugupta', alt_zh='毗湿奴笈多')

# Adds
LVK = ('enwiki "Varman dynasty (Kannauj)" and "Yashovarman"; Sircar (EI 32)', '英文维基“跋摩王朝（曲女城）”与“耶输跋摩”；瑟卡尔（《印度碑铭集》第32卷）')
R(VKA, None, 'Yaśovarman', '耶输跋摩', 725, 752, MAD, src='enwiki;ei32_yasovarman', lst=LVK, x_en='Tripathi 725–752, Sircar 725–754; embassy to the Tang (731); defeated by Lalitāditya', x_zh='特里帕蒂725—752年，瑟卡尔725—754年；遣使唐朝（731年）；败于罗利多迭多', alt_en='Yashovarman', alt_zh='伊舍伏摩')
R(VKA, None, 'Āma', '阿摩', 752, '', MAD, lst=LVK, x_en='son of Yaśovarman in the Jain chronicles (accession given as 749–753); "Nāgāvaloka"', x_zh='耆那教编年所载耶输跋摩之子（即位年作749—753年）；“那伽婆卢迦”', alt_en='Ama', alt_zh='阿摩')
R(VKA, None, 'Bhoja', '菩阇', '', 770, MAD, lst=LVK, x_en='son of Dunduka (Dunduka, undated, not listed); the last Varman king', x_zh='顿杜迦之子（顿杜迦年代不详，不列）；跋摩王朝末王')
AYP = AYU if A2 else VKA
LAy = ('enwiki "Ayudha dynasty"', '英文维基“阿瑜陀王朝”')
R(AYP, None, 'Vajrāyudha', '金刚阿瑜陀', 770, 783, MAD, lst=LAy, x_en='took Kannauj from the Varmans; perhaps the king defeated by Jayāpīḍa of Kashmir', x_zh='自跋摩王朝手中夺取曲女城；或即为克什米尔阇耶毕陀所败之王', alt_en='Vajrayudha', alt_zh='金刚阿瑜陀')
R(AYP, None, 'Indrāyudha', '因陀罗阿瑜陀', 783, 790, MAD, lst=LAy, x_en='named in the Jain Harivaṃśa (783); acknowledged Vatsarāja (c. 785); deposed by Dharmapāla', x_zh='见于耆那教《诃利世系》（783年）；向筏蹉罗阇称臣（约785年）；为达摩波罗所废', alt_en='Indrayudha', alt_zh='因陀罗阿瑜陀')
LHb = ('enwiki "Habbari dynasty" ("the dates below are only approximate")', '英文维基“哈巴里王朝”（“下列年代仅为约数”）')
for en, zh, s, e, xe, xz, ep in [
        ('ʿUmar ibn ʿAbd al-ʿAzīz al-Habbārī', '欧麦尔·本·阿卜杜勒-阿齐兹·哈巴里', 861, 884, 'de facto governor from 842, appointed 854, independent from 861 (al-Yaʿqubi)', '842年起为事实上之总督，854年受任命，861年起独立（叶尔孤比）', 'circa'),
        ('ʿAbdallāh ibn ʿUmar', '阿卜杜拉·本·欧麦尔', 884, 913, '', '', 'circa'), ('ʿUmar ibn ʿAbdallāh', '欧麦尔·本·阿卜杜拉', 913, 943, 'ruler at al-Masudi\'s visit', '麦斯欧迪来访时之统治者', 'circa'),
        ('Muḥammad ibn ʿAbdallāh', '穆罕默德·本·阿卜杜拉', 943, 973, '', '', 'circa'), ('ʿAlī ibn ʿUmar', '阿里·本·欧麦尔', 973, 987, 'followed by ʿĪsā ibn ʿAlī (undated, not listed)', '其后为伊萨·本·阿里（年代不详，不列）', 'circa'),
        ('Manbī ibn ʿAlī', '曼比·本·阿里', 987, 1010, '', '', 'circa')]:
    R(HAB, None, en, zh, s, e, EMIR, ep=ep, lst=LHb, x_en=xe, x_zh=xz)
R(HAB, None, 'Khafīf', '哈菲夫', 1025, 1026, EMIR, **{'sp': 'floruit', 'ep': ''}, lst=LHb, x_en='the last emir, perhaps an Ismaili (listed as of the Soomra line in some versions); fled Mahmud (1026)', x_zh='末代埃米尔，或为伊斯玛仪派（部分版本列为苏姆拉一系）；1026年逃避马哈茂德')
if A3:
    R(TAK, None, 'Alakhāna', '阿罗迦那', 885, '', RAJA, **FL, lst=('enwiki "Taank Kingdom" and "Utpala dynasty" (Kalhana)', '英文维基“磔迦国”与“乌特帕拉王朝”（迦尔诃那）'),
      x_en='Gurjara prince of Ṭakkadeśa (Goetz: title from Turkic Il-khān); attacked by Śaṅkaravarman, ally of Lalliya (c. 885–902)', x_zh='吒迦地之瞿折罗王（戈茨：称号源自突厥“伊利汗”）；为商羯罗跋摩所攻，罗利耶之盟友（约885—902年）', alt_en='Alakhana', alt_zh='阿罗迦那')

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
HIN, BUD, SUN, ISM = 'rel.hinduism', 'rel.buddhism', 'rel.sunni_islam', 'rel.ismaili_islam'
SKT, ARA, PER = 'lang.sanskrit', 'lang.classical_arabic', 'lang.persian'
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
EM = ('Hereditary emirs under nominal caliphal allegiance', '名义奉哈里发之世袭埃米尔')
SKTL = [(SKT, None, None, 'Sanskrit inscriptions and grants', '梵语铭文与赐地', 'probable')]
basic(VAR, MON, [('place.pragjyotishpura', None, 566, 'Prāgjyotiṣapura (Guwahati)', '东光城（古瓦哈提）'), ('place.kamarupanagara', 566, None, 'a new capital near Guwahati under Sthitavarman (site uncertain)', '悉底多跋摩所迁之古瓦哈提附近新都（地点未定）')],
      [(HIN, None, None, 'Brahmanical royal religion (horse sacrifices; Vaishnava and Śaiva cults)', '婆罗门教王家宗教（马祭；毗湿奴派与湿婆派崇拜）', 'probable')], SKTL, IA,
      ('Sanskritised house of disputed origin (probably indigenous, non-Indo-Aryan: Chatterji, Urban)', '起源有争议之梵化王族（疑为非印度-雅利安之土著：查特吉、厄本）'), 'disputed')
basic(MLE, MON, [('place.harruppesvar', None, None, 'Hāruppeśvara (Dah Parbatiya, Tezpur)', '诃噜佩湿伐罗（提斯浦尔之达帕尔巴蒂亚）')],
      [(HIN, None, None, 'Śaiva and Śākta (tantric) royal religion', '湿婆派与性力派（密教）王家宗教', 'probable')], SKTL, 'eth.bodo',
      ('"Lord of the Mlecchas": probably of Mech (Bodo-Kachari) origin (Chatterji, Sircar)', '“蔑戾车之主”：疑出自梅奇（博多-卡恰里）族（查特吉、瑟卡尔）'), 'disputed')
basic(PAK, MON, [('place.harruppesvar', None, 920, 'Hāruppeśvara (Tezpur)', '诃噜佩湿伐罗（提斯浦尔）'), ('place.durjaya', 920, 1030, 'Durjayā, founded by Ratnapāla (North Guwahati)', '罗怛那波罗所建之难胜城（北古瓦哈提）'),
                 ('place.kamarupanagara', 1030, None, 'Kāmarūpanagara (North Guwahati)', '迦摩缕波城（北古瓦哈提）')],
      [(HIN, None, None, 'Śaiva and Śākta royal religion', '湿婆派与性力派王家宗教', 'probable')], SKTL, IA,
      ('house claiming Naraka descent; origin unknown', '自称那罗迦后裔之王族；起源不详'), 'disputed')
if A4:
    basic(RAI, MON, [('place.alor', None, None, 'Aror (Alor)', '阿洛尔')],
          [(BUD, None, None, 'Buddhist rulers in modern accounts; a Śiva temple at Aror (Chachnama, Xuanzang)', '现代记述称其为佛教统治者；阿洛尔有湿婆神庙（《查赤纪》、玄奘）', 'disputed')],
          [(SKT, None, None, 'Sanskrit (assumed language of administration)', '梵语（推定之行政语言）', 'disputed')], 'eth.sindhi', ('', ''), 'disputed')
basic(CHA, MON, [('place.alor', None, None, 'Aror (Alor)', '阿洛尔')],
      [(HIN, None, None, 'Brahmin dynasty; Buddhist communities in the south (Arab accounts)', '婆罗门王朝；南部有佛教社群（阿拉伯记载）', 'probable')],
      [(SKT, None, None, 'Sanskrit (assumed language of administration)', '梵语（推定之行政语言）', 'disputed')], 'eth.sindhi', ('Brahmin house of Sindh', '信德之婆罗门王族'), 'probable')
basic(KAL, MON, [('place.mahishmati', None, None, 'Mahiṣmatī (literary references; site disputed)', '摩酰湿摩蒂（据文献；地点有争议）')],
      [(HIN, None, None, 'Pāśupata Śaiva royal religion (parama-māheśvara)', '兽主派湿婆王家宗教（至尊大自在天信徒）', 'probable')], SKTL, IA)
basic(KAR, MON, [('place.srinagar', None, 725, 'Pravarapura-Srīnagara', '钵罗婆罗补罗—室利那揭罗'), ('place.parihaspore', 725, None, 'Parihāsapura, founded by Lalitāditya', '罗利多迭多所建之波利诃娑补罗')],
      [(HIN, None, None, 'Vaishnava and solar royal religion; Buddhism tolerated', '毗湿奴派与太阳神王家宗教；容许佛教', 'probable')], SKTL + [('lang.kashmiri', None, None, 'Kashmiri vernacular', '克什米尔语方言', 'disputed')], 'eth.kashmiri')
basic(UTP, MON, [('place.awantipora', None, None, 'Avantipura, founded by Avantivarman (Srinagara remained the main city)', '阿槃底跋摩所建之阿槃底补罗（室利那揭罗仍为主要城市）')],
      [(HIN, None, None, 'Śaiva and Vaishnava royal religion', '湿婆派与毗湿奴派王家宗教', 'probable')], SKTL + [('lang.kashmiri', None, None, 'Kashmiri vernacular', '克什米尔语方言', 'disputed')], 'eth.kashmiri')
basic(HSH, MON, [('place.kabul', None, 870, 'Kabul', '喀布尔'), ('place.udabhandapura', 870, 1001, 'Udabhāṇḍapura (Hund)', '乌陀槃荼补罗（洪德）'), ('place.nandana', 1002, 1014, 'Nandana', '难陀那'),
                 ('place.lahore', 1015, 1021, 'Lahore', '拉合尔'), ('place.nagarkot', 1021, None, 'Nagarkot (Kangra)', '那揭罗科特（康格拉）')],
      [(HIN, None, None, 'Śaiva royal religion (brāhmaṇa śāhi on Bhīmadeva\'s coins)', '湿婆派王家宗教（毗摩提婆钱币铭“婆罗门沙希”）', 'probable')], SKTL, IA,
      ('Brahmin (al-Biruni) or Kshatriya (Kalhana) house; Odi origin proposed (Rahman)', '婆罗门（比鲁尼）或刹帝利（迦尔诃那）王族；拉赫曼主张出自奥迪'), 'disputed')
basic(LAW, MON, [('place.ghazni', None, 962, 'Ghazni', '加兹尼'), ('place.gardez', 962, None, 'Gardez, after the loss of Ghazni', '失加兹尼后之加德兹')],
      [(BUD, None, 782, 'Buddhist or Hindu rulers before Khanan\'s conversion', '哈南皈依前之佛教或印度教统治者', 'disputed'), (SUN, 782, None, 'Islam from Khanan (c. 782), not kept by all his successors', '哈南（约782年）起奉伊斯兰教，其后继者未必皆然', 'disputed')],
      [(PER, None, None, 'Persian (assumed; no records of the court survive)', '波斯语（推定；宫廷无记载存世）', 'disputed')], IA, ('ethnic origin uncertain, with strong Indian ties (Bosworth)', '族源不详，与印度关系密切（博斯沃思）'), 'disputed')
basic(MUL, EM, [('place.multan', None, None, 'Multan', '木尔坦')],
      [(SUN, None, 959, 'Sunni emirs under nominal Abbasid allegiance', '名义奉阿拔斯之逊尼派埃米尔', 'probable'), (ISM, 959, None, 'Ismaili, pledged to the Fatimids', '伊斯玛仪派，奉法蒂玛', 'probable')],
      [(ARA, None, None, 'Arabic; Persian understood (al-Maqdisi)', '阿拉伯语；亦通波斯语（穆卡达西）', 'probable')], 'eth.arab', ('Arab houses (Quraysh claim)', '阿拉伯家族（自称古莱什）'), 'probable')
basic(LIC, MON, [('place.kathmandu', None, None, 'the Kathmandu Valley (Mānagṛha, Kailāsakūṭa)', '加德满都谷地（摩那宫、凯拉沙库塔）')],
      [(HIN, None, None, 'Vaishnava and Śaiva royal religion with Buddhist patronage', '毗湿奴派与湿婆派王家宗教，兼护佛教', 'probable')],
      SKTL + [('lang.newar', None, None, 'Newar vernacular (place names in the inscriptions)', '尼瓦尔语方言（铭文中之地名）', 'disputed')], IA, ('Licchavi clan from Vaiśālī (tradition)', '出自吠舍离之李查维氏族（传说）'), 'probable')
basic(VKA, MON, [('place.kanyakubja', None, None, 'Kanyakubja (Kannauj)', '曲女城（卡瑙季）')],
      [(HIN, None, None, 'Hindu royal religion; Jain ties under Āma', '印度教王家宗教；阿摩时与耆那教关系密切', 'probable')], SKTL, IA)
if A2:
    basic(AYU, MON, [('place.kanyakubja', None, None, 'Kanyakubja (Kannauj)', '曲女城（卡瑙季）')], [(HIN, None, None, 'Hindu royal religion', '印度教王家宗教', 'probable')], SKTL, IA)
basic(HAB, EM, [('place.mansura', None, None, 'al-Manṣūra (capital from 883)', '曼苏拉（883年起为都）')],
      [(SUN, None, None, 'Sunni (Zahiri school at Mansura, al-Maqdisi); the last emir perhaps Ismaili', '逊尼派（曼苏拉之扎希里派，穆卡达西）；末代埃米尔或为伊斯玛仪派', 'probable')],
      [(ARA, None, None, 'Arabic', '阿拉伯语', 'probable')], 'eth.arab', ('Quraysh house settled in Sindh', '定居信德之古莱什家族'), 'probable')
if A3:
    basic(TAK, MON, [('place.sagala', None, None, 'Sāgala (Sialkot), after Xuanzang', '奢羯罗（锡亚尔科特），据玄奘')],
          [(HIN, None, None, 'Hindu shrines (Xuanzang); a Buddhist king in Hyecho\'s time', '印度教神殿（玄奘）；慧超时有信佛之王', 'disputed')], SKTL, IA, ('', ''), 'disputed')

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
E(ev('Mahāsenagupta\'s victory on the Lauhitya', '摩诃犀那笈多罗希底耶河之胜', 'evt.battle', 595, 595, [(VAR, 'affected', ''), (LGU, 'party', '')],
     'The Later Gupta Mahāsenagupta defeated Susthitavarman of Kāmarūpa on the banks of the Lauhitya (Brahmaputra), as the Aphsad inscription of Ādityasena records.',
     '后笈多之摩诃犀那笈多于罗希底耶河（布拉马普特拉河）畔击败迦摩缕波之苏悉底多跋摩，见于阿迭多犀那之阿普萨德铭文。'))
E(ev('Alliance of Bhāskaravarman and Harsha', '婆什迦罗跋摩与戒日王结盟', 'evt.treaty', 606, 606, [(VAR, 'party', ''), (PUS, 'party', '')],
     'Bhāskaravarman of Kāmarūpa offered his alliance to Harsha of Thānesar on his accession, against Śaśāṅka of Gauḍa (Harṣacarita).',
     '迦摩缕波之婆什迦罗跋摩于戒日王即位时与之结盟，共抗高达之设赏迦（《戒日王传》）。'))
E(ev('Bhāskaravarman\'s conquest of Karṇasuvarṇa', '婆什迦罗跋摩攻取羯罗拏苏伐剌那', 'evt.invasion', 645, 650, [(VAR, 'party', '')],
     'After Śaśāṅka\'s death Bhāskaravarman occupied Karṇasuvarṇa, the Gauḍa capital, and issued the Nidhanpur grant from his victorious camp there.',
     '设赏迦死后，婆什迦罗跋摩占领高达之都羯罗拏苏伐剌那，并自其地之胜利军营颁发尼丹普尔赐地。'))
E(ev('Sālastambha\'s seizure of Kāmarūpa', '娑罗悉檀婆夺取迦摩缕波', 'evt.coup', 655, 655, [(VAR, 'party', 'end'), (MLE, 'party', 'start')],
     'After Bhāskaravarman died without an heir and a period of turmoil, Sālastambha, probably a former local governor of Mech origin, overthrew Avantivarman and took the throne.',
     '婆什迦罗跋摩无嗣而终并经一段动乱后，疑为梅奇族出身之前地方总督娑罗悉檀婆推翻阿槃底跋摩而登位。', src='enwiki;ei32_salastambha'))
E(ev('Election of Brahmapāla', '推举梵天波罗', 'evt.succession', 900, 900, [(MLE, 'party', 'end'), (PAK, 'party', 'start')],
     'Tyāgasiṃha, the last of Sālastambha\'s line, died without an heir, and the subjects made Brahmapāla, held to be of the Bhauma-Naraka line, king (Ratnapāla\'s charters).',
     '娑罗悉檀婆一系之末王底耶伽僧诃无嗣而终，臣民推举被视为跋摩—那罗迦后裔之梵天波罗为王（罗怛那波罗之特许状）。', src='enwiki;ei32_salastambha'))
E(ev('Rāmapāla\'s conquest of Kāmarūpa', '罗摩波罗征服迦摩缕波', 'evt.invasion', 1100, 1100, [(PAK, 'party', 'end')],
     'Rāmapāla of the Bengal Palas invaded Kāmarūpa and made Timgyadeva its governor, ending the Pāla line of Kāmarūpa.',
     '孟加拉波罗之罗摩波罗入侵迦摩缕波并以丁耶提婆为总督，迦摩缕波波罗王朝告终。'))
E(ev('Chach\'s usurpation of the Sindh throne', '查赤篡夺信德王位', 'evt.coup', 632, 632, [(RAI, 'party', 'end'), (CHA, 'party', 'start')],
     'On the death of Rai Sahasi II, his widow and his secretary Chach concealed his death, eliminated the claimants and defeated Rai Mahrit of Chittor; Chach married the widow and took the throne (Chachnama).',
     '莱伊·萨哈西二世死后，其遗孀与书记查赤秘不发丧，除去诸王位觊觎者并击败吉陀之莱伊·马赫里特；查赤娶遗孀而登位（《查赤纪》）。'))
E(ev('Umayyad conquest of Sindh', '倭马亚征服信德', 'evt.invasion', 711, 712, [(CHA, 'party', 'end')],
     'Muḥammad ibn al-Qāsim, sent by al-Ḥajjāj after Sindhi pirates seized gifts from Serendib, took Debal and defeated and killed Dāhir at Aror; Sindh became a caliphal province.',
     '因信德海盗劫夺锡兰之礼物，哈贾吉遣穆罕默德·本·卡西姆攻取提巴勒，并于阿洛尔击杀达希尔；信德成为哈里发之行省。'))
E(ev('Maṅgaleśa\'s invasion of the Kalachuri kingdom', '摩诃迦黎舍入侵迦罗朱利王国', 'evt.invasion', 600, 610, [(KAL, 'affected', '')],
     'The Chalukya Maṅgaleśa defeated Buddharāja (Mahakuta and Nerur inscriptions), but the Kalachuri still issued grants from Vidiśā and Ānandapura in 609–610.',
     '遮娄其之摩诃迦黎舍击败佛陀王（摩诃库塔与内鲁尔铭文），然迦罗朱利于609—610年仍自毗地沙与阿难陀补罗颁发赐地。'))
E(ev('Pulakeśin II\'s conquest of the three Mahārāṣṭras', '补罗稽舍二世征服三摩诃剌侘', 'evt.invasion', 620, 625, [(KAL, 'party', 'end')],
     'Pulakeśin II conquered the Konkan and "the three Mahārāṣṭras" (Aihole inscription), probably the lands of the Kalachuris and their feudatories; by 630 the Nashik country was under Chalukya rule.',
     '补罗稽舍二世征服康坎与“三摩诃剌侘”（艾霍莱铭文），疑即迦罗朱利及其藩属之地；630年时纳西克一带已归遮娄其。'))
E(ev('Kashmiri embassies to the Tang', '迦湿弥罗遣使唐朝', 'evt.treaty', 713, 720, [(KAR, 'party', '')],
     'Candrāpīḍa sent an embassy to Emperor Xuanzong asking for help against the Arabs (713); in 720 the Tang invested him as King of Kashmir, and Kashmir later supplied the Tang troops in Gilgit.',
     '旃陀罗毕陀遣使唐玄宗请援抗阿拉伯（713年）；720年唐册封其为个失蜜国王，其后迦湿弥罗为驻吉尔吉特之唐军供粮。'))
E(ev('War between Lalitāditya and Yaśovarman', '罗利多迭多与耶输跋摩之战', 'evt.war', 733, 740, [(KAR, 'party', ''), (VKA, 'party', '')],
     'After an alliance against the Tibetans, Lalitāditya of Kashmir turned on Yaśovarman of Kannauj and defeated him (c. 733–740); Kalhana says Yaśovarman was uprooted, but he may have kept his throne after a nominal submission.',
     '与耶输跋摩共抗吐蕃后，克什米尔之罗利多迭多转而攻击曲女城之耶输跋摩并败之（约733—740年）；迦尔诃那称耶输跋摩被铲除，然其或于名义称臣后保有王位。', src='enwiki;ei32_yasovarman'))
E(ev('Avantivarman\'s accession in Kashmir', '阿槃底跋摩即位克什米尔', 'evt.coup', 855, 855, [(KAR, 'party', 'end'), (UTP, 'party', 'start')],
     'Avantivarman, son of Sukhavarman of the Utpala family, deposed the puppet king Utpalāpīḍa with the help of the minister Śūra and took the throne himself.',
     '优钵罗家族苏伽跋摩之子阿槃底跋摩，借大臣输罗之助废黜傀儡王优钵罗毕陀而自立。'))
E(ev('Śaṅkaravarman\'s western campaign', '商羯罗跋摩西征', 'evt.war', 900, 902, [(UTP, 'party', ''), (HSH, 'party', ''), (TAK, 'party', '')],
     'Śaṅkaravarman of Kashmir invaded the lands of the Gurjara Alakhāna, who ceded territory, and of the Shahi Lalliya; he was killed by an arrow at Urasā on his return (902).',
     '克什米尔之商羯罗跋摩进攻瞿折罗王阿罗迦那之地（后者割地）与沙希王罗利耶之地，归途于乌罗娑中箭而亡（902年）。'))
E(ev('Gopālavarman\'s expedition against the Shahis', '牛护跋摩征沙希', 'evt.war', 903, 903, [(UTP, 'party', ''), (HSH, 'party', '')],
     'Gopālavarman of Kashmir marched against a rebel Shahi king of Udabhāṇḍapura and installed Lalliya\'s son Toramāṇa as king under the name Kamalavarman (Kamaluka).',
     '克什米尔之牛护跋摩进讨乌陀槃荼补罗之叛沙希王，立罗利耶之子头罗曼为王，号迦摩罗跋摩（迦摩卢迦）。'))
E(ev('Flood and famine in Kashmir', '克什米尔之洪水与饥荒', 'evt.famine', 917, 918, [(UTP, 'affected', '')],
     'A flood in 917 was followed by a great famine, in which the ministers and the Tantrin guards profited by selling hoarded rice (Kalhana).',
     '917年洪水之后继以大饥荒，大臣与坦特林卫队囤米高价出售而获利（迦尔诃那）。'))
E(ev('Accession of Saṃgrāmarāja of Lohara', '罗诃罗之僧伽罗摩罗阇即位', 'evt.succession', 1003, 1003, [(UTP, 'party', 'end'), (LOH, 'party', 'start')],
     'On Queen Diddā\'s death her nephew Saṃgrāmarāja, of the Lohara family, succeeded to the throne of Kashmir, founding the Lohara dynasty.',
     '王后狄达死后，其侄罗诃罗家族之僧伽罗摩罗阇继承克什米尔王位，开创罗诃罗王朝。'))
E(ev('Kallar\'s overthrow of Lagaturman', '迦罗推翻拉伽图尔曼', 'evt.coup', 822, 822, [(HSH, 'party', 'start'), (TSH, 'party', 'end')],
     'The Brahmin vazir Kallar imprisoned the last Turk Shahi ruler Lagaturman and took the throne (al-Biruni); the Shahi era of the Zalamkot inscription begins in 822.',
     '婆罗门大臣迦罗囚禁末代突厥沙希统治者拉伽图尔曼而登位（比鲁尼）；扎拉姆科特铭文之沙希纪元始于822年。', src='enwiki;rehman_zalamkot'))
E(ev('Saffarid capture of Kabul', '萨法尔攻取喀布尔', 'evt.invasion', 870, 870, [(HSH, 'party', 'phase')],
     'Ya\'qub ibn al-Layth marched on Kabul, took its ruler prisoner and sent idols and elephants to the caliph; Kabul stayed under a Saffarid governor until about 880.',
     '叶尔孤卜·本·莱斯进军喀布尔，俘其统治者并以偶像与象献于哈里发；喀布尔由萨法尔总督统治至约880年。'))
E(ev('Ya\'qub ibn al-Layth\'s campaign against Gardez', '叶尔孤卜·本·莱斯征加德兹', 'evt.invasion', 877, 877, [(LAW, 'party', 'phase')],
     'Ya\'qub ibn al-Layth reduced Abu Mansur Aflah Lawik of Gardez to tributary status (Gardizi).',
     '叶尔孤卜·本·莱斯使加德兹之阿布·曼苏尔·阿夫拉赫·拉维克降为纳贡者（加尔迪齐）。'))
E(ev('War for Ghazni', '加兹尼之战', 'evt.war', 962, 965, [(LAW, 'party', ''), (HSH, 'party', '')],
     'Alp-Tegin besieged Ghazni for four months and took it from Abu Bakr Lawik (962); with Bhīmadeva\'s help the Lawiks recaptured it (c. 963), but Abu Ishaq Ibrahim retook it with Samanid aid (c. 965).',
     '阿尔普特勤围加兹尼四月，自阿布·伯克尔·拉维克手中取之（962年）；拉维克借毗摩提婆之助收复（约963年），然阿布·伊斯哈格·易卜拉欣借萨曼援兵复取之（约965年）。'))
E(ev('Battle of Charkh', '恰尔赫之战', 'evt.battle', 977, 977, [(LAW, 'party', 'end'), (HSH, 'party', '')],
     'Abu Ali Lawik, invited back by the people of Ghazni, and a son of the Shahi king were defeated and killed by Sabuktigin near Charkh on the Logar; Sabuktigin became master of Ghazni and Gardez fell to him.',
     '应加兹尼民众之邀回归之阿布·阿里·拉维克与沙希王之子，于洛加尔河畔恰尔赫附近为萨布克提金所败杀；萨布克提金遂主加兹尼，加德兹亦归之。'))
E(ev('Battle of Peshawar', '白沙瓦之战', 'evt.battle', 1001, 1001, [(HSH, 'party', 'phase')], 
     'Mahmud of Ghazni defeated and captured Jayapāla near Peshawar (27 November 1001); the Shahis lost their lands west of the Indus, and Jayapāla died soon after (1002).',
     '伽色尼之马哈茂德于白沙瓦附近击败并俘获阇耶波罗（1001年11月27日）；沙希失印度河以西之地，阇耶波罗不久去世（1002年）。', start_month=11, start_day=27, start_precision='exact', end_precision='exact', certainty='probable'))
E(ev('Battle of Nandana', '难陀那之战', 'evt.battle', 1014, 1014, [(HSH, 'party', '')],
     'Mahmud took the Shahi capital Nandana in the Salt Range; Trilocanapāla, with a Kashmiri army under Tuṅga, was defeated on the Tausi.',
     '马哈茂德攻取盐岭之沙希都城难陀那；三眼波罗与通伽统率之克什米尔援军于陶西河战败。'))
E(ev('End of the Hindu Shahis', '印度沙希之覆亡', 'evt.invasion', 1026, 1026, [(HSH, 'party', 'end')],
     'Bhīmapāla, the last Shahi, died in 1026 after continuing the war from the hills; the Ghaznavids held the Punjab.',
     '末代沙希毗摩波罗于山地坚持作战后，1026年去世；伽色尼据有旁遮普。'))
E(ev('Ismaili takeover of Multan', '伊斯玛仪派夺取木尔坦', 'evt.coup', 959, 959, [(MUL, 'party', 'phase')],
     'The Ismaili dāʿī Jalam ibn Shayban took Multan from the pro-Abbasid Banū Munabbih and read the khuṭba for the Fatimid caliph al-Muʿizz.',
     '伊斯玛仪派之达伊贾拉姆·本·谢班自亲阿拔斯之穆纳比赫家族手中夺取木尔坦，聚礼为法蒂玛哈里发穆伊兹诵名。'))
E(ev('Mahmud\'s siege of Multan', '马哈茂德围木尔坦', 'evt.siege', 1006, 1006, [(MUL, 'party', ''), (HSH, 'party', '')],
     'Mahmud of Ghazni defeated Ānandapāla, who tried to block his march, and besieged Multan for a week; Dāʾūd submitted, paid a yearly tribute and renounced Ismailism.',
     '伽色尼之马哈茂德击败欲阻其行军之阿难陀波罗，围木尔坦一周；达乌德降服，岁贡并弃伊斯玛仪派。'))
E(ev('Ghaznavid conquest of Multan', '伽色尼征服木尔坦', 'evt.invasion', 1010, 1010, [(MUL, 'party', 'end')],
     'Dāʾūd rebelled again, and Mahmud took Multan and imprisoned him at Ghurak for the rest of his life.',
     '达乌德再叛，马哈茂德攻取木尔坦并终身囚之于古拉克。'))
E(ev('Independence of the Habbari emirate', '哈巴里埃米尔国之独立', 'evt.independence', 861, 861, [(HAB, 'party', 'start')],
     'After the death of the caliph al-Mutawakkil, ʿUmar ibn ʿAbd al-ʿAzīz al-Habbārī, governor of Sind since 854, ruled independently while keeping the caliph\'s name in the Friday prayer.',
     '哈里发穆塔瓦基勒死后，854年起任信德总督之欧麦尔·本·阿卜杜勒-阿齐兹·哈巴里独立统治，聚礼仍诵哈里发之名。', src='enwiki;baladhuri_futuh'))
E(ev('Mahmud\'s sack of Mansura', '马哈茂德洗劫曼苏拉', 'evt.invasion', 1026, 1026, [(HAB, 'party', 'end')],
     'Returning from Somnath through Sindh, Mahmud of Ghazni attacked Mansura; the emir Khafīf fled, the city was destroyed and Sindh was annexed.',
     '伽色尼之马哈茂德自索姆纳特经信德返程时进攻曼苏拉；埃米尔哈菲夫出逃，城毁，信德被并。'))
E(ev('Mānadeva I\'s campaigns', '摩那提婆一世之征伐', 'evt.war', 464, 464, [(LIC, 'party', '')],
     'Mānadeva I subdued the chiefs of the east and west and crossed the Gandaki against Mallapurī, as his Changu Narayan pillar inscription of 464 records.',
     '摩那提婆一世征服东西诸首领，并渡甘达基河进攻末罗城，见于其464年之昌古那拉扬石柱铭文。', src='enwiki;loc_nepal'))
E(ev('Narendradeva\'s restoration', '那连陀罗提婆复位', 'evt.restoration', 643, 643, [(LIC, 'party', 'phase')],
     'Narendradeva, son of the deposed Udayadeva, regained the throne with Tibetan support, ending the rule of the Ābhīra Guptas.',
     '被废之优陀耶提婆之子那连陀罗提婆借吐蕃之支持复位，阿毗罗笈多之统治告终。'))
E(ev('Wang Xuance\'s campaign in India', '王玄策之役', 'evt.war', 648, 648, [(LIC, 'party', '')],
     'After his embassy was attacked at Harsha\'s former court, the Tang envoy Wang Xuance raised troops from Tibet and Nepal and defeated the usurper Arunāśva (Aluonashun).',
     '唐使王玄策于戒日王旧廷遇袭后，自吐蕃与尼泊尔征兵，击败篡位者阿罗那顺。'))
E(ev('Vajrāyudha\'s seizure of Kannauj', '金刚阿瑜陀夺取曲女城', 'evt.invasion', 770, 770, [(VKA, 'party', 'end' if A2 else 'phase'), (AYU, 'party', 'start')],
     'Vajrāyudha deposed the Varman king Bhoja and took Kannauj, founding the Ayudha line.',
     '金刚阿瑜陀废跋摩王菩阇而取曲女城，开创阿瑜陀一系。'))
E(ev('Dharmapāla\'s durbar at Kannauj', '达摩波罗之曲女城朝会', 'evt.invasion', 790, 790, [(AYU, 'party', 'end'), (VKA, 'party', '' if A2 else 'end')],
     'Dharmapāla of the Palas defeated Indrāyudha, deposed him and installed his brother Cakrāyudha as his vassal at an imperial court at Kannauj attended by the kings of the north (Khalimpur plate).',
     '波罗之达摩波罗击败因陀罗阿瑜陀，废之，并于北方诸王出席之曲女城朝会立其弟斫羯罗阿瑜陀为附庸（卡里姆普尔铜版）。'))
EVS = [x for x in EVS if x]
d.link_event('E01766', VKA, 'party', '', source=W)

# ------------------------------------------------------------------ 8. exclusions (§2a; the batch tests)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Client kingdom of Cakrāyudha (Kannauj)', '斫羯罗阿瑜陀之附庸王国（曲女城）', 790, 816, 'i5_v1', AYU if A2 else VKA,
   'Cakrāyudha was installed at Kannauj by Dharmapāla of the Palas, "as a vassal", with the approval of the neighbouring kings (Khalimpur plate), submitted to Govinda III, and was overthrown by Nāgabhaṭa II, who made Kannauj the Pratihara capital (c. 816): a ruler chosen by an overlord (I5 V1) (S151 C069, recorded in S156)',
   '斫羯罗阿瑜陀由波罗之达摩波罗立于曲女城，“为其附庸”，并得邻邦诸王认可（卡里姆普尔铜版），后臣服牟尼陀三世，终为那伽跋吒二世所推翻，后者以曲女城为普拉蒂哈拉之都（约816年）：由宗主选立之统治者（I5 V1）（S151 C069，S156记录）')
XC('Mahanids of Sindan (Kutch)', '信丹之马哈尼家族（卡奇）', 815, 841, 'i4', MUL,
   'Al-Faḍl ibn Māhān, a freedman of the Banū Sāma, took the port of Sindān in Kutch under al-Maʾmūn, sent him an elephant and prayed for him; his sons Muḥammad (who led seventy ships against the Meds) and Māhān (who wrote to al-Muʿtaṣim and was killed by the Indians) followed. Known from one narrative (al-Baladhuri) without a dated year, and Sindān fell to its Indian population: no record in two dated years (v1.42 test), so no polity can be established (I4) (S151 C076, recorded in S156)',
   '巴努·萨马之释奴法德勒·本·马汉于马蒙时取卡奇之信丹港，献象并为之祈祷；其子穆罕默德（率七十艘船攻米德人）与马汉（致书穆阿台绥姆，为印度人所杀）相继。仅见于一种叙事（拜拉祖里），无确切年份，信丹终为当地印度人所取：无两个有纪年年份之记载（v1.42标准），无法确立为政权（I4）（S151 C076，S156记录）', src='enwiki;baladhuri_futuh')
XC('Maʿdanid dynasty (Makran)', '马丹王朝（莫克兰）', 900, 1080, 'i5_v3', 'P00433',
   'The Banū Maʿdān ruled Makran from Kīz with the title mahrāj, but were tributary to the Saffarids (three years\' tribute exacted in 907–908), recognised Buyid suzerainty (971) and then gave allegiance to the Ghaznavids for nearly a century, Masʿūd installing Abu\'l-ʿAskar Ḥusayn after killing ʿĪsā (1031); no war or treaty of their own is recorded (I5 V3), and the installed ruler fails V1 (S151 C077, recorded in S156)',
   '马丹家族以“大王”之号据基兹统治莫克兰，然先向萨法尔纳贡（907—908年被追缴三年之贡），后承认布韦希宗主权（971年），继而效忠伽色尼近一世纪，马苏德杀伊萨后立阿布·阿斯卡尔·侯赛因（1031年）；未见其自主之战争或条约（I5 V3），被扶立之统治者亦不符V1（S151 C077，S156记录）')
if not A3:
    XC('Taank kingdom (Takka)', '磔迦国（吒迦）', 630, 982, 'i4', None,
       'Takka (Ṭakkadeśa) between the Beas and the Indus is named by Xuanzang (c. 631–633), Hyecho (c. 725), the Akhbār al-Ṣīn wa\'l-Hind (851), al-Masudi (915) and the Hudud al-Alam (982), but only one ruler (Alakhāna, c. 902) is named and the notices may describe a region rather than one continuing state; continuity of a polity is not shown (I4) (S156 D3 b; S151 C074)',
       '毗湿河与印度河间之磔迦（吒迦地）见于玄奘（约631—633年）、慧超（约725年）、《中国印度见闻录》（851年）、麦斯欧迪（915年）与《世界境域志》（982年），然仅一位统治者（阿罗迦那，约902年）有名，诸记载或仅指一地区而非一延续之国家；未能证明政权之延续（I4）（S156 D3 b；S151 C074）')
if not A4:
    d.remove_polity(RAI, reason_en='known only from the Chachnama, a 13th-century work; no epigraphic, archaeological or numismatic record of the dynasty (I4; S156 D4 b)',
                    reason_zh='仅见于13世纪之《查赤纪》；无此王朝之铭文、考古或钱币记录（I4；S156 D4 b）', source=W)
    XC('Rai dynasty (Sindh)', '莱伊王朝（信德）', 489, 632, 'i4', CHA,
       'The Rai dynasty of Aror is known only from the Chachnama, a 13th-century Persian work whose accuracy is questioned; no epigraphic, archaeological or numismatic evidence exists for it, and the first three kings are known only by name, so neither rulers nor span can be established (I4) (S156 D4 b; the legacy polity P00227 is removed)',
       '阿洛尔之莱伊王朝仅见于13世纪之波斯文著作《查赤纪》，其可靠性受质疑；此王朝无铭文、考古或钱币证据，前三王仅知其名，统治者与跨度均无法确立（I4）（S156 D4 b；旧政权P00227删除）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 10. administrations (W10): none

# ------------------------------------------------------------------ 11. Cliopatria crosswalk (v0.21, checked 2026-11-15)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
KAM = ('Snapshots 353–1138 (91–231 thousand km²): one entity for the three Kamarupa dynasties; this polity is ', '快照353—1138年（9.1万至23.1万平方公里）：三个迦摩缕波王朝合为一实体；本政权为')
CW(VAR, 'Kamarupa Kingdom', 'part', 'Q1194765', KAM[0] + ('the Varman house, c. 350–655' if A1 else 'the Varman house from c. 470 to 655') + ' (date_check)', KAM[1] + ('约350—655年之跋摩王族' if A1 else '约470—655年之跋摩王族') + '（date_check）')
CW(MLE, 'Kamarupa Kingdom', 'part', 'Q1194765', KAM[0] + 'the house of Sālastambha, c. 655–900 (date_check)', KAM[1] + '约655—900年之娑罗悉檀婆王族（date_check）')
CW(PAK, 'Kamarupa Kingdom', 'part', 'Q1194765', KAM[0] + 'the Pāla house, c. 900–1100 (date_check: Cliopatria runs to 1138)', KAM[1] + '约900—1100年之波罗王族（date_check：Cliopatria延至1138年）')
CW(KAR, 'Karkota Dynasty', 'same', 'Q466433', 'Snapshots 592–859 (118–209 thousand km²); this polity is c. 625–855 (date_check)', '快照592—859年（11.8万至20.9万平方公里）；本政权为约625—855年（date_check）')
CW(KAR, 'Kashmir', 'part', '', 'Snapshots 626–1151 (46–158 thousand km²): Kashmir across the Karkota, Utpala and Lohara dynasties; this polity is c. 625–855 (date_check)', '快照626—1151年（4.6万至15.8万平方公里）：横跨卡尔科塔、乌特帕拉与罗诃罗三朝之克什米尔；本政权为约625—855年（date_check）')
CW(UTP, 'Utpala Dynasty', 'same', 'Q1617123', 'Snapshots 960–1002 only (174–175 thousand km²); this polity is c. 855–1003 (date_check)', '快照仅960—1002年（17.4万至17.5万平方公里）；本政权为约855—1003年（date_check）')
CW(UTP, 'Kashmir', 'part', '', 'Snapshots 626–1151: Kashmir across three dynasties; the 860–959 snapshots (150 thousand km²) fall in this polity', '快照626—1151年：横跨三朝之克什米尔；860—959年之快照（15万平方公里）属本政权')
CW(VKA, 'Kannauj-Varman Dynasty', 'same', 'Q104880990', 'Snapshots 732–771 (559–573 thousand km²); this polity is c. 725–' + ('770' if A2 else '790 with the Ayudha phase') + (' (date_check)' if not A2 else ''), '快照732—771年（55.9万至57.3万平方公里）；本政权为约725—' + ('770年' if A2 else '790年，含阿瑜陀阶段（date_check）'))
CW(HAB, 'Sind-Habbari Dynasty', 'same', 'Q5636647', 'Snapshots 860–1201 (225–230 thousand km²); this polity is 861–1026 (date_check: Cliopatria continues the polygon to 1201)', '快照860—1201年（22.5万至23万平方公里）；本政权为861—1026年（date_check：Cliopatria将多边形延至1201年）')

# ------------------------------------------------------------------ 12. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
DATE_R = DATE
RSRC = {VAR: 'enwiki;ei27_badaganga;ei31_umachal', MLE: 'enwiki;ei32_salastambha', PAK: 'enwiki;ei32_salastambha', VKA: 'enwiki;ei32_yasovarman',
        HSH: 'enwiki;rehman_zalamkot', LIC: 'enwiki;loc_nepal', HAB: 'enwiki;baladhuri_futuh'}
for pid in BATCH:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE_R, **f)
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
print('S156 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
