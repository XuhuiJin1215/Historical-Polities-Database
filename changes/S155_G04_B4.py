"""S155 — S3-G04-B4: the Gupta age and the Deccan, 250–650. PROPOSED 2026-11-14.
Report notes/sessions/2026-11-14-S155-G04-B4.md. Template: changes/S154_G04_B3.py. South Asia Rules R1–R7 a (standards v1.49).

Batch: the Vakataka dynasty (P00159), the Gupta Empire (P00173), the Kadamba dynasty (P00178), the Pallava dynasty (P00163),
the Western Ganga dynasty (P00182), the Later Gupta dynasty (P00228) and the Pushyabhuti dynasty (P00231); adds (S151 screen):
the Andhra Ikshvakus, the Śālaṅkāyanas, the Vishnukundinas, the Abhiras, the Traikūṭakas, the Aulikaras of Daśapura and the
Maukharis of Kannauj, with switches for the Vākāṭakas of Vatsagulma (D1) and the Chuṭus (D5). Records: Bṛhatphalāyanas and
Ānanda-gotrikas (i4), Parivrājakas and Ucchakalpas, the Maukharis of Gayā, the first Aulikara house and the Triparvata Kadambas
(i5_v3). Administrations (W10): none (the land passes between polities in the data).

Switches (recommendation first; see the report):
  D1 Vākāṭaka branches: 'a' the Vatsagulma branch is a polity of its own (c. 330–510: Sarvasena to Harishena's successors);
                  P00159 is the Nandivardhana–Pravarapura branch, c. 250–480 | 'b' one polity c. 250–510: the main line to
                  Prithivishena II (480), then Harishena of Vatsagulma; the Vatsagulma kings before 480 are not listed.
  D2 Gupta start: 'a' 319 (Chandragupta I; the Gupta era), with "Traditional (nominal) start: c. 240" for Gupta and Ghatotkacha |
                  'b' c. 240, Gupta and Ghatotkacha listed as maharajas.
  D3 Later Guptas under Harsha: 'a' dependency gap 606–647 (Mādhavagupta served Harsha; no war of his own, I5 V3; the house and its
                  government stayed, §3.3a) | 'b' continuous (Harsha's overlordship read as an alliance).
  D4 R1 starts (feudatory years, v1.49 R1 a): 'a' Later Guptas from c. 550 (Kumāragupta's war with Īśānavarman, the end of the
                  imperial Guptas), Pushyabhutis from c. 580 (Prabhākaravardhana's imperial title and wars) | 'b' Later Guptas from
                  c. 525 (Jīvitagupta I's campaigns), Pushyabhutis from c. 500 (Naravardhana, the first attested king).
  D5 Chuṭus of Banavasi: 'a' added c. 225–345 (independent after the Satavahana collapse until the Kadamba conquest; kings in
                  inscriptions and on coins) | 'b' recorded `i4` (two kings, dates unsettled; enwiki also ends them c. 250–275).

Run from the repo root:  python changes/S155_G04_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5')
SW = {k: os.environ.get(f'S155_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S155')
DATE = '2026-11-14'
W = 'enwiki'
SA = 'reg.south_asia'
VAK, GUP, KAD, PAL, WGA, LGU, PUS = 'P00159', 'P00173', 'P00178', 'P00163', 'P00182', 'P00228', 'P00231'
LEGACY7 = (VAK, GUP, KAD, PAL, WGA, LGU, PUS)
SAT, WS, NAG, SATRAPS = 'P00134', 'P00149', 'P01674', 'P00149'
TAG = ('S3-G04-B4 (S155): ', 'S3-G04-B4（S155）：')

# ------------------------------------------------------------------ sources
for args in [
        ('mirashi_cii5', 'V. V. Mirashi, Inscriptions of the Vākāṭakas (Corpus Inscriptionum Indicarum vol. 5, Archaeological Survey of India, 1963), chapters "Vākāṭaka chronology", "The main branch" and "The Vatsagulma branch" (read at whatisindia.com)', 'https://whatisindia.com/inscriptions/vakataka/vakatakachronology.html', DATE,
         'Read (parts): Vindhyaśakti I c. 250–270, Pravarasena I c. 270–330, Rudrasena I c. 330–350; the main (senior) branch c. 330–490, its last known king Pṛithivīṣeṇa II, whose kingdom was "probably annexed by Harishēṇa of the Vatsagulma branch"; Sarvasena founded the Vatsagulma (Bāsim) branch with its own capital and kept the title dharmamahārāja'),
        ('ei33_vakataka', 'Epigraphia Indica vol. 33, p. 260 (on the two Vākāṭaka branches; read at jainqq.org through a search extract)', 'https://jainqq.org/explore/032587/365', DATE,
         'Read (extract): both branches sprang from Pravarasena I; in the Vatsagulma branch Sarvasena was followed by Vindhyaśakti II, Pṛithivīṣeṇa, Pravarasena II, a son whose name is lost, Devasena and Harishēṇa; Narendrasena of the other branch was a contemporary of Devasena'),
        ('raychaudhuri_guptas', 'H. Raychaudhuri, Political History of Ancient India (University of Calcutta, 1950 ed., read at jainqq.org): the later Guptas, the Maukharis and the decline of the Gupta empire (pp. 583, 599–608, 623–631)', 'https://jainqq.org/pagetext/Political_History_Of_Ancient_India/032292/660', DATE,
         'Read (extracts): the feudatory titles of the early Maukharis show a subordinate position in the first decades of the 6th century; c. 554 Īśānavarman "ventured to measure swords with the Guptas" and took the title mahārājādhirāja; Jinasena dates the collapse of Gupta power to 551; Kumāragupta III of the Aphsad list fought Īśānavarman and Dāmodaragupta fell fighting the Maukharis; the later Guptas recovered only after Harsha\'s death, Mādhavagupta having waited upon the princes of Thānesar; Ādityasena is "king of Magadha" in Nepalese inscriptions'),
        ('ei5_6_ganga', 'Epigraphia Indica vols. 5 and 6 (J. F. Fleet on the Ganga records; read at jainqq.org through search extracts)', 'https://jainqq.org/pagetext/Epigraphia_Indica_Vol_06/032560/88', DATE,
         'Read (extracts): the Ganga prince imprisoned by Dhruva was released from long captivity by Govinda III and sent back to his own country, and imprisoned again after no long time (Śivamāra II)')]:
    if not any(s['source_id'] == args[0] for s in d.t['sources']):
        d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): ', '证据等级A（I4 v1.24）：')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary (places; coordinates and QIDs from the enwiki API, 2026-11-14)
for pid_, lat, lon, q in [('place.kanchipuram', '12.832', '79.704', 'Q212332'), ('place.kanyakubja', '27.051', '79.914', 'Q614890'),
                          ('place.talakad', '12.22', '77.03', 'Q3536427'), ('place.vaijayantipura', '14.534', '75.018', 'Q2427885'),
                          ('place.vatsagulma', '20.1', '77.15', 'Q2299018'), ('place.vengi', '16.771', '81.104', 'Q7159019')]:
    d.set_term('places', pid_, lat=lat, lon=lon, wikidata=q, source=W, reason='coordinates and QID from the English Wikipedia API (S155)')
NEWPLACES = [('place.nandivardhana', 'Nandivardhana', '难提伐弹那', 'Nagardhan (Ramtek, Nagpur)', '纳加尔丹（拉姆泰克，那格浦尔）', 'IND', '21.36', '79.3', '', 'First capital of the senior Vākāṭaka branch near Ramtek (hand point; Wikidata not requested)', '伐迦陀迦主系最初之都，近拉姆泰克（手定坐标；未请求维基数据）'),
             ('place.pravarapura', 'Pravarapura', '钵罗婆罗补罗', 'Paunar (Wardha)', '保纳尔（瓦尔达）', 'IND', '20.79', '78.68', '', 'Capital founded by Pravarasena II on the Dham river (hand point at Paunar; Wikidata not requested)', '钵罗婆罗犀那二世于达姆河畔所建之都（手定坐标于保纳尔；未请求维基数据）'),
             ('place.sthanvishvara', 'Sthāṇvīśvara', '萨他泥湿伐罗', 'Thanesar', '塔内瑟尔', 'IND', '29.967', '76.817', 'Q2088448', 'Seat of the Pushyabhuti kings before Harsha moved to Kanyakubja', '戒日王迁都曲女城前普西亚布蒂诸王之驻地'),
             ('place.vijayapuri', 'Vijayapurī', '维阇耶补利', 'Nagarjunakonda', '龙树山', 'IND', '16.52', '79.24', 'Q749108', 'Capital of the Andhra Ikshvakus in the Krishna valley (hand point; the site is now under the Nagarjuna Sagar reservoir)', '安得拉甘蔗王朝于克里希纳河谷之都（手定坐标；遗址今没于龙树水库）'),
             ('place.dashapura', 'Daśapura', '十城', 'Mandsaur', '曼德索尔', 'IND', '24.072', '75.069', 'Q1922275', 'Seat of the Aulikaras (Yaśodharman\'s victory pillars at Sondani)', '奥利卡拉王朝之驻地（耶输达曼于松达尼之胜利柱）'),
             ('place.kolar', 'Kolāla', '戈拉罗', 'Kolar', '戈拉尔', 'IND', '13.133', '78.133', 'Q727181', 'First capital of the Western Gangas', '西恒伽王朝最初之都'),
             ('place.nasika', 'Nāsika', '那西迦', 'Nashik', '纳西克', 'IND', '19.998', '73.79', 'Q200235', 'Centre of the Abhira kingdom (Īśvarasena\'s cave inscription)', '阿毗罗王国之中心（伊湿伐罗犀那石窟铭文）')]
for pid_, en, zh, men, mzh, cc, lat, lon, qid, nen, nzh in NEWPLACES:
    kw = dict(id=pid_, en=en, zh=zh, modern_en=men, modern_zh=mzh, country=cc, lat=lat, lon=lon, source=W, note_en=nen, note_zh=nzh)
    if qid:
        kw['wikidata'] = qid
    d.add_term('places', **kw)

# ------------------------------------------------------------------ 1. names and polity fields of the legacy polities
for pid, en_, q in [(VAK, 'Vakataka dynasty', 'Q1501306'), (GUP, 'Gupta Empire', 'Q11774'), (KAD, 'Kadamba dynasty', 'Q1479952'),
                    (PAL, 'Pallava dynasty', 'Q466803'), (WGA, 'Western Ganga dynasty', 'Q2018662'), (LGU, 'Later Gupta dynasty', 'Q28116147'),
                    (PUS, 'Pushyabhuti dynasty', 'Q28109312')]:
    d.set_polity(pid, enwiki=en_, wikidata=q, source=W)
d.set_polity(GUP, name_zh='笈多帝国', present_day_codes='IND;BGD', source=W)
if A1:
    d.set_polity(VAK, qualifier_en='Nandivardhana–Pravarapura', qualifier_zh='难提伐弹那—钵罗婆罗补罗', source=W)
d.set_polity(PUS, founder_en='Naravardhana', founder_zh='那罗伐弹那', source=W)
NAMES = [(GUP, 'Imperial Guptas', '帝国笈多', 'Name used to distinguish the dynasty from the Later Guptas', '用以区别于后笈多之称'),
         (KAD, 'Kadambas of Banavasi', '巴纳瓦西卡达姆巴王朝', 'After the capital Vaijayantī (Banavasi)', '因都城毗阇延蒂（巴纳瓦西）得名'),
         (WGA, 'Gangas of Talakad', '塔拉卡德恒伽王朝', 'After the capital Talakad', '因都城塔拉卡德得名'),
         (LGU, 'Later Guptas of Magadha', '摩揭陀后笈多', 'The "Guptas" of the Aphsad inscription', '阿普萨德铭文之“笈多”'),
         (PUS, 'Vardhana dynasty', '伐弹那王朝', 'After the name ending of its kings', '因诸王名之词尾得名')]
for pid, en, zh, nen, nzh in NAMES:
    d.add_name(pid, 'alternative', en, zh, source=W, note_en=nen, note_zh=nzh)
d.add_name(PUS, 'alternative', 'Harsha\'s Empire', '戒日帝国', source=W, start='606', end='647',
           note_en='Common name of the realm under Harsha (Cliopatria "Harsha\'s Empire")', note_zh='戒日王时期疆域之通称（Cliopatria“Harsha\'s Empire”）')

# ------------------------------------------------------------------ 2. spans of the legacy polities
def sspan(pid, s, e, src, en, zh, cert='disputed', sp='circa', ep='circa'):
    d.set_span(pid, 1, start=s, end=e, certainty=cert, start_precision=sp, end_precision=ep, source=src,
               note_en=TAG[0] + en, note_zh=TAG[1] + zh, drop_phases=True)
if A1:
    sspan(VAK, 250, 480, 'enwiki;mirashi_cii5',
          'the Vākāṭaka kingdom founded by Vindhyaśakti (c. 250) and enlarged by Pravarasena I (c. 270–330), continued by its senior (Nandivardhana–Pravarapura) branch; after Pravarasena I the house divided, and the Vatsagulma branch is a polity of its own (S155 D1 a). Ends with Pṛithivīṣeṇa II (enwiki c. 480; Mirashi c. 490), whose kingdom was probably annexed by Harishena of Vatsagulma. Reigns follow enwiki; Mirashi dates Rudrasena II c. 400–405 on a later Gupta reading.',
          '频陀耶湿吉所建（约250年）、钵罗婆罗犀那一世（约270—330年）所扩之伐迦陀迦王国，由其主系（难提伐弹那—钵罗婆罗补罗系）延续；钵罗婆罗犀那一世后王族分立，跋沙古拉姆系另为政权（S155 D1 a）。终于波栗湿缚犀那二世（英文维基约480年；米拉希约490年），其国疑为跋沙古拉姆之诃梨犀那所并。在位年依英文维基；米拉希依另一笈多年代将鲁陀罗犀那二世定为约400—405年。')
else:
    sspan(VAK, 250, 510, 'enwiki;mirashi_cii5',
          'the Vākāṭaka kingdom from Vindhyaśakti (c. 250) and Pravarasena I (c. 270–330); after Pravarasena I it is counted through the senior (Nandivardhana–Pravarapura) line, and from Pṛithivīṣeṇa II\'s death (c. 480) through Harishena of the Vatsagulma branch, who probably annexed the senior kingdom, to the end of his successors (c. 510; S155 D1 b). The Vatsagulma kings before 480 ruled a collateral kingdom and are not listed.',
          '伐迦陀迦王国，自频陀耶湿吉（约250年）与钵罗婆罗犀那一世（约270—330年）起；钵罗婆罗犀那一世后以主系（难提伐弹那—钵罗婆罗补罗系）计，自波栗湿缚犀那二世去世（约480年）起以疑并主系之跋沙古拉姆系诃梨犀那计，至其后继者告终（约510年；S155 D1 b）。480年前之跋沙古拉姆诸王统治旁支王国，不列。')
GUPN = ('Traditional (nominal) start: c. 240 (Gupta, called mahārāja in the dynasty\'s genealogy and probably the Śrīgupta of Yijing, and his son Ghaṭotkacha; known only from later records).',
        '传统（名义）起始：约240年（笈多，家谱称大王，疑即义净所记之室利笈多，及其子瓶首；仅见于后世记载）。')
if A2:
    sspan(GUP, 319, 550, 'enwiki;raychaudhuri_guptas',
          'the empire of the Guptas from Chandragupta I\'s accession and the Gupta era (319/320), when he took the title mahārājādhirāja, to the last recognised emperor Viṣṇugupta (last grant 542/543 at Kotivarsha; end c. 550; Jinasena: Gupta power collapsed in 551). Reigns after Skandagupta follow Altekar\'s coin chronology as tabulated in enwiki. ' + GUPN[0] + ' The enwiki infobox runs c. 240–c. 579 (Goyal).',
          '笈多帝国，自旃陀罗笈多一世即位及笈多纪元（319/320年）其称王中之王起，至最后公认之皇帝毗湿奴笈多（542/543年于俱胝伐沙之最后赐地文书；约550年终；耆那犀那：笈多政权亡于551年）止。塞建陀笈多以后之在位年依英文维基所列阿尔特卡尔钱币年代。' + GUPN[1] + '英文维基信息框作约240—约579年（戈亚尔）。', sp='')
else:
    sspan(GUP, 240, 550, 'enwiki;raychaudhuri_guptas',
          'the Gupta kingdom from its founder Gupta (c. 240; S155 D2 b) and his son Ghaṭotkacha, both mahārājas, through the empire of Chandragupta I (from 319/320, mahārājādhirāja) to the last recognised emperor Viṣṇugupta (last grant 542/543; end c. 550; Jinasena: Gupta power collapsed in 551). The first two kings are known from the dynasty\'s genealogy and Yijing; whether they were Kushan or Murunda vassals is unknown. The enwiki infobox runs c. 240–c. 579 (Goyal).',
          '笈多王国，自始祖笈多（约240年；S155 D2 b）及其子瓶首（皆称大王）起，经旃陀罗笈多一世之帝国（319/320年起称王中之王），至最后公认之皇帝毗湿奴笈多（542/543年最后赐地文书；约550年终；耆那犀那：笈多政权亡于551年）止。前二王见于家谱与义净；其是否为贵霜或穆伦达之附庸不详。英文维基信息框作约240—约579年（戈亚尔）。')
sspan(KAD, 345, 540, 'enwiki',
      'the kingdom of the Kadambas of Banavasi, from Mayūraśarman\'s war on the Pallavas and their recognition of his rule (c. 345; Talagunda inscription) to the Chalukya conquest of the kingdom (c. 540), after which the Kadambas served the Chalukyas as feudatories. The Triparvata branch of Kṛṣṇavarman I (c. 455–530), set up by Śāntivarman over the southern part and later under Pallava suzerainty, is not a polity of its own (recorded i5_v3); Kṛṣṇavarman II of that branch reunited the kingdom c. 530. ' + T_A[0] + 'the Talagunda, Halmidi and Halasi inscriptions fall in the first half.',
      '巴纳瓦西卡达姆巴王国，自摩由罗沙摩与帕拉瓦交战并获其承认（约345年；塔拉贡达铭文）起，至遮娄其征服该国（约540年）止，此后卡达姆巴为遮娄其之藩属。商底跋摩分封南部之黑天跋摩一世三山支系（约455—530年，后从属帕拉瓦）不另为政权（记为i5_v3）；该支之黑天跋摩二世约530年重新统一王国。' + T_A[1] + '塔拉贡达、哈尔米迪与哈拉西铭文均在前半期。')
sspan(PAL, 275, 897, 'enwiki',
      'the Pallava kingdom of Kāñcī, from the Prakrit charters of Śivaskandavarman (the Hirahadagalli plates of his 8th year, c. 283), after the Satavahana collapse in which the Pallavas had been feudatories, to Aparājitavarman\'s defeat and death at the hands of the Chola Āditya I (c. 897). The loss of Kāñcī to the Cholas (mid-4th century) and to the Kalabhras (5th–6th centuries) is not a gap: the kings held the Andhra and Nellore country (§3.3a). Reigns follow Nilakanta Sastri as tabulated in enwiki. ' + T_A[0] + 'the Prakrit charters fall in the first half.',
      '建志补罗帕拉瓦王国，自湿婆塞建陀跋摩之俗语铜版（其在位第8年之希拉哈达加利铜版，约283年）起——百乘王朝崩溃前帕拉瓦为其藩属——至阿波罗阇多跋摩为朱罗之阿迭多一世所败杀（约897年）止。建志于4世纪中叶失于朱罗、5—6世纪失于迦拉布拉，均不计为中断：诸王仍据安得拉与内洛尔一带（§3.3a）。在位年依英文维基所列尼拉坎塔·萨斯特里年表。' + T_A[1] + '俗语铜版在前半期。')
sspan(WGA, 350, 1004, 'enwiki;ei5_6_ganga',
      'the kingdom of the Western Gangas of Gangavāḍi, from Koṅgaṇivarman Mādhava at Kolar (c. 350) to the Chola conquest of Talakad (c. 1004; enwiki lead and infobox; the king list ends 999). The Gangas were subordinate allies of the Badami Chalukyas (c. 610–753) and later of the Rashtrakutas (from the 9th century), but kept wars and treaties of their own (the Pallavas, the Pandyas over Koṅgu, the Nolambas), so these periods are not dependency gaps (I5 V3 as clarified in v1.21). Dhruva\'s capture of Śivamāra II (c. 788) and Rashtrakuta rule over Gangavāḍi are not stored as a gap: Śivamāra was released and imprisoned more than once and fought on until 816, so no dated year without Ganga authority can be fixed (Epigraphia Indica 5–6). No independent source was read for the end year (certainty probable).',
      '恒伽瓦迪西恒伽王国，自康伽尼跋摩·摩德诃伐都戈拉尔（约350年）起，至朱罗攻取塔拉卡德（约1004年；英文维基导言与信息框；王表止于999年）止。恒伽先后为巴达米遮娄其（约610—753年）与罗湿陀罗拘陀（9世纪起）之从属盟友，然仍有自主之战争与盟约（对帕拉瓦、为孔古与潘地亚相争、对诺兰巴），故不计为依附中断（I5 V3，依v1.21之澄清）。陀鲁婆俘湿婆摩罗二世（约788年）及罗湿陀罗拘陀统治恒伽瓦迪未记为中断：湿婆摩罗数次获释又被囚，并战至816年，无法确定无恒伽政权之年份（《印度碑铭集》第5—6卷）。终年未读到独立史料（确定性为probable）。', cert='probable')
LGN = ('Nominal start: c. 490 (Kṛṣṇagupta, the first king of the Aphsad genealogy, a feudatory of the imperial Guptas; R1 a).',
       '名义起始：约490年（阿普萨德家谱之首王黑天笈多，为帝国笈多之藩属；R1 a）。')
LG_S = 550 if A4 else 525
if A4:
    lg_en = ('the kingdom of the Later Guptas of Magadha and eastern Malwa, counted from c. 550 (S155 D4 a, R1 a): the end of the imperial Guptas and the first dated war of its own, Kumāragupta\'s defeat of the Maukhari Īśānavarman (c. 554, Aphsad and Haraha; Raychaudhuri). ' + LGN[0] + ' Jīvitagupta I (c. 525–550) is called the first to claim independence only in later eulogies.')
    lg_zh = ('摩揭陀与东摩腊婆之后笈多王国，自约550年起计（S155 D4 a，R1 a）：帝国笈多告终及其首次有年代可考之自主战争，即鸠摩罗笈多击败穆克里之伊奢那跋摩（约554年，阿普萨德与哈拉哈铭文；乔度里）。' + LGN[1] + '耆毗多笈多一世（约525—550年）之自立仅见于后世颂文。')
else:
    lg_en = ('the kingdom of the Later Guptas of Magadha and eastern Malwa, counted from c. 525 (S155 D4 b): Jīvitagupta I\'s campaigns against the Himalayan and Bengal powers and his authority over the Maukharis of Gayā, read as the first acts of its own. ' + LGN[0])
    lg_zh = ('摩揭陀与东摩腊婆之后笈多王国，自约525年起计（S155 D4 b）：耆毗多笈多一世征伐喜马拉雅与孟加拉诸国并统辖伽耶之穆克里，视为其首次自主之举。' + LGN[1])
LG_END = (' Ends with Jīvitagupta II\'s defeat by Yaśovarman of Kannauj (c. 750; the Gauḍavaho; enwiki); the legacy end 700 cut off Viṣṇugupta and Jīvitagupta II. The Guptas of Jayapura (11th–12th centuries) are not counted.',
          '终于耆毗多笈多二世为曲女城之耶输跋摩所败（约750年；《高达之死》；英文维基）；旧数据之终年700年遗漏毗湿奴笈多与耆毗多笈多二世。阇耶补罗之笈多（11—12世纪）不计。')
if A3:
    sspan(LGU, LG_S, 750, 'enwiki;raychaudhuri_guptas', lg_en + ' Dependency gap 606–647: under Harsha the house served the Pushyabhuti emperor (S155 D3 a).' + LG_END[0],
          lg_zh + '依附中断606—647年：戒日王时其王族奉事普西亚布蒂皇帝（S155 D3 a）。' + LG_END[1])
    d.add_gap(LGU, last_year=606, resume_year=647, source='enwiki;raychaudhuri_guptas',
              reason_en='dependency under Harsha (S155 D3 a)', reason_zh='戒日王时期之依附',
              note_en='After a dependency gap (606–647: Devagupta of Malwa killed by Rājyavardhana (606), and the house, restored in Magadha by Harsha, served him; Mādhavagupta waited upon the princes of Thānesar and fought no war of his own, I5 V3), Mādhavagupta re-declared the kingdom\'s independence after Harsha\'s death (647); the same house and government continue it (§3.3a). Ādityasena took the imperial titles; Jīvitagupta II, the last king, was defeated by Yaśovarman of Kannauj (c. 750; the Gauḍavaho; enwiki). (S3-G04-B4, S155)',
              note_zh='经依附中断（606—647年：摩腊婆之提婆笈多为罗阇伐弹那所杀（606年），其王族由戒日王复立于摩揭陀并奉事之；摩陀婆笈多侍奉塔内瑟尔诸王子，无自主之战争，I5 V3）后，摩陀婆笈多于戒日王死后（647年）重新宣布独立；同一王族与政府延续之（§3.3a）。阿迭多犀那称帝号；末王耆毗多笈多二世为曲女城之耶输跋摩所败（约750年；《高达之死》；英文维基）。（S3-G04-B4，S155）')
    d.set_span(LGU, 2, end_precision='circa', certainty='disputed', start_precision='circa', source='enwiki;raychaudhuri_guptas')
    d.set_span(LGU, 1, end_precision='circa', source='enwiki;raychaudhuri_guptas')
else:
    sspan(LGU, LG_S, 750, 'enwiki;raychaudhuri_guptas', lg_en + ' Harsha\'s overlordship (606–647) is read as an alliance and not stored as a gap (S155 D3 b).' + LG_END[0],
          lg_zh + '戒日王之宗主权（606—647年）视为同盟，未记为中断（S155 D3 b）。' + LG_END[1])
PUN = ('Nominal start: c. 500 (Naravardhana, the first king in the dynasty\'s seals, styled mahārāja like his two successors and probably a feudatory of the Hūṇas, Later Guptas or Maukharis; R1 a). Traditional (nominal) start: c. 500 (Puṣyabhūti, the legendary founder of the Harṣacarita).',
       '名义起始：约500年（那罗伐弹那，该朝印章所载首王，与其后二王皆称大王，疑为匈奴、后笈多或穆克里之藩属；R1 a）。传统（名义）起始：约500年（《戒日王传》所载传说始祖普西亚布蒂）。')
if A4:
    sspan(PUS, 580, 647, 'enwiki;raychaudhuri_guptas',
          'the kingdom of Thānesar and then Harsha\'s empire, counted from c. 580 (S155 D4 a, R1 a), when Prabhākaravardhana took the sovereign title paramabhaṭṭāraka mahārājādhirāja and fought the Hūṇas, Sindh, Gujarat and Malwa on his own account (Harṣacarita), to Harsha\'s death without an heir (647). ' + PUN[0],
          '塔内瑟尔王国及其后之戒日帝国，自约580年起计（S155 D4 a，R1 a）：时钵罗羯罗伐弹那称“至尊王中之王”，并自行征伐匈奴、信德、古吉拉特与摩腊婆（《戒日王传》），至戒日王无嗣而终（647年）止。' + PUN[1], sp='circa', ep='')
else:
    sspan(PUS, 500, 647, 'enwiki',
          'the kingdom of Thānesar from Naravardhana, the first king named in the dynasty\'s seals (c. 500; S155 D4 b), through Prabhākaravardhana\'s imperial title (c. 580) and Harsha\'s empire to Harsha\'s death without an heir (647). The early kings were styled mahārāja and may have been feudatories (Hūṇas, Later Guptas or Maukharis); their titles alone are not read as dependence. Traditional (nominal) start: c. 500 (Puṣyabhūti, the legendary founder of the Harṣacarita).',
          '塔内瑟尔王国，自该朝印章所载首王那罗伐弹那（约500年；S155 D4 b）起，经钵罗羯罗伐弹那称帝号（约580年）及戒日帝国，至戒日王无嗣而终（647年）止。早期诸王称大王，或为（匈奴、后笈多或穆克里之）藩属；仅凭称号不视为依附。传统（名义）起始：约500年（《戒日王传》所载传说始祖普西亚布蒂）。', sp='circa', ep='')

# ------------------------------------------------------------------ 3. adds (S151 screen; tier A, spans circa and disputed)
ADDS = {}
def ADD(key, en, zh, s, e, cc, src, wiki, qid, founder, nen, nzh, phases, qual=('', ''), reason='added (S151 screen)'):
    pid = d.add_polity(fields={'region_id': SA, 'evidence_tier': 'A', 'present_day_codes': cc, 'name_en': en, 'name_zh': zh,
                               'qualifier_en': qual[0], 'qualifier_zh': qual[1], 'enwiki': wiki, 'wikidata': qid,
                               'founder_en': founder[0], 'founder_zh': founder[1]},
                       spans=[{'start': s, 'end': e, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': src,
                               'note_en': TAG[0] + nen, 'note_zh': TAG[1] + nzh}],
                       phases=phases, ratings={}, source=src, reason_en='S3-G04-B4 (S155): ' + reason)
    ADDS[key] = pid
    return pid
def one(s, e, en, zh, nen, nzh):
    return [P(s, e, en, zh, 'The whole polity: ' + nen, '政权全期：' + nzh)]

VAT = None
if A1:
    VAT = ADD('VAT', 'Vakataka dynasty', '伐迦陀迦王朝', 330, 510, 'IND', 'enwiki;mirashi_cii5;ei33_vakataka', 'Vakataka dynasty', '', ('Sarvasena', '萨婆犀那'),
              'the junior Vākāṭaka kingdom founded by Sarvasena, the second son of Pravarasena I, at Vatsagulma (Washim) after his father\'s death (c. 330), with its own capital, grants and wars (Vindhyasena\'s Washim plates and victory over Kuntala; Devasena\'s minister Hastibhoja), between the Sahyadri and the Godavari (S155 D1 a). Harishena (c. 475–500) conquered Avanti, Kosala, Kalinga, Andhra, Lāṭa, Trikūṭa and Kuntala (Ajanta cave XVI inscription) and probably annexed the senior kingdom after Pṛithivīṣeṇa II (c. 480; Mirashi). Ends with Harishena\'s two unnamed successors (c. 510), probably overthrown by the Kadambas or the Kalachuris of Mahiṣmatī. ' + T_A[0] + 'the Washim plates of Vindhyasena fall in the first half.',
              '萨婆犀那（钵罗婆罗犀那一世次子）于其父死后（约330年）于跋沙古拉姆（瓦希姆）所建之伐迦陀迦旁支王国，有自己之都城、赐地文书与战争（频陀耶犀那之瓦希姆铜版及其胜古腊拉；提婆犀那之大臣诃悉底菩阇），居萨希亚德里山与哥达瓦里河之间（S155 D1 a）。诃梨犀那（约475—500年）征服阿槃提、憍萨罗、羯陵伽、安得拉、罗吒、三峰与古腊拉（阿旃陀第16窟铭文），并于波栗湿缚犀那二世后（约480年）疑并主系王国（米拉希）。终于诃梨犀那之二位佚名继承者（约510年），疑为卡达姆巴或摩酰湿摩蒂之迦罗朱利所灭。' + T_A[1] + '频陀耶犀那之瓦希姆铜版在前半期。',
              [P(330, 475, 'Vatsagulma kingdom', '跋沙古拉姆王国', 'From the partition after Pravarasena I\'s death (c. 330): Sarvasena, Vindhyasena, Pravarasena, an unnamed minor king and Devasena with his minister Hastibhoja, until the accession of Harishena (c. 475).',
                 '自钵罗婆罗犀那一世死后之分立（约330年）起：萨婆犀那、频陀耶犀那、钵罗婆罗犀那、一位佚名幼主与提婆犀那及其大臣诃悉底菩阇，至诃梨犀那即位（约475年）止。'),
               P(475, 510, 'Reign of Harishena and his successors', '诃梨犀那及其后继者时期', 'From the accession of Harishena (c. 475): his conquests in all directions, the union with the senior kingdom after Pṛithivīṣeṇa II (c. 480), the Ajanta caves XVI, XVII and XIX, until the end of his two unnamed successors (c. 510).',
                 '自诃梨犀那即位（约475年）起：四方征伐，波栗湿缚犀那二世后与主系王国合一（约480年），阿旃陀第16、17、19窟，至其二位佚名继承者告终（约510年）止。')],
              qual=('Vatsagulma', '跋沙古拉姆'))
IKS = ADD('IKS', 'Andhra Ikshvaku', '安得拉甘蔗王朝', 225, 325, 'IND', 'enwiki', 'Andhra Ikshvaku', 'Q16154186', ('Vāsiṣṭhīputra Cāṃtamūla', '婆私吒子·詹多牟罗'),
          'the Ikshvakus of Vijayapurī (Nagarjunakonda) in the lower Krishna valley, founded by Vāsiṣṭhīputra Cāṃtamūla after the Satavahana collapse (c. 225; Krishna Murthy dates him from 227, Upinder Singh from 210), with his aśvamedha coins and Vedic altars; four kings are known from regnal-year inscriptions (the Rentala, Kesanapalli, Jaggayyapeta and Gurazala records and the Patagandigudem copper plate, the oldest in India). Ends after Rudrapuruṣadatta (last record in his 11th year; c. 309 or 325): an Abhira inscription of Vasusena at Nagarjunakonda and the Pallava advance into the Krishna valley follow. ' + T_A[0] + 'the regnal-year inscriptions name the kings throughout.',
          '下克里希纳河谷维阇耶补利（龙树山）之甘蔗王朝，百乘王朝崩溃后由婆私吒子·詹多牟罗所建（约225年；克里希纳·穆尔蒂定其自227年，乌平德·辛格自210年），有其马祭钱币与吠陀祭坛；四王见于在位纪年铭文（伦塔拉、凯萨纳帕利、贾加亚佩塔与古拉扎拉铭文及印度最古之帕塔甘迪古德姆铜版）。终于鲁陀罗补卢沙达多之后（最后记录为其在位第11年；约309或325年）：其后龙树山有阿毗罗王婆苏犀那之铭文，帕拉瓦亦进入克里希纳河谷。' + T_A[1] + '在位纪年铭文贯穿始终。',
          one(225, 325, 'Ikshvaku kingdom of Vijayapurī', '维阇耶补利甘蔗王国', 'Cāṃtamūla\'s Vedic sacrifices, the Buddhist foundations of the royal women at Nagarjunakonda, marriages with the Western Satraps and the Chuṭus of Vanavāsa, until the end of Rudrapuruṣadatta\'s reign (c. 325).',
              '詹多牟罗之吠陀祭祀，王室女性于龙树山之佛教供养，与西萨特拉普及婆那婆私楚图联姻，至鲁陀罗补卢沙达多在位结束（约325年）止。'))
SAL = ADD('SAL', 'Śālaṅkāyana dynasty', '沙兰迦耶那王朝', 300, 440, 'IND', 'enwiki', 'Salankayana dynasty', 'Q7403631', ('', ''),
          'the Śālaṅkāyanas of Veṅgī (Pedavegi near Eluru) in the Krishna–Godavari doab, known from ten inscriptions (nine copper-plate grants, the earliest four in Prakrit with Sanskrit portions, c. 300–350/400, the later ones in Sanskrit). Hastivarman of Veṅgī was captured and released by Samudragupta (Allahabad pillar, c. 350), a passing submission not stored as a gap. Ends with the Vishnukundina conquest of Veṅgī by Mādhava Varma II (mid-5th century; enwiki gives 300–440). ' + T_A[0] + 'the Prakrit grants and the Allahabad pillar name the kings in the first half.',
          '克里希纳河与哥达瓦里河间地文耆（埃卢鲁附近佩达韦吉）之沙兰迦耶那王朝，见于十件铭文（九件铜版赐地文书，最早四件为夹梵语之俗语，约300—350/400年，其后为梵语）。文耆之象跋摩为沙摩陀罗笈多所俘而复释（阿拉哈巴德石柱，约350年），一时之臣服不计为中断。终于毗湿奴昆迪纳之摩陀婆跋摩二世攻取文耆（5世纪中叶；英文维基作300—440年）。' + T_A[1] + '俗语文书与阿拉哈巴德石柱于前半期载其王名。',
          one(300, 440, 'Śālaṅkāyana kingdom of Veṅgī', '文耆沙兰迦耶那王国', 'the bull-seal kings of the Krishna–Godavari doab, the change from Prakrit to Sanskrit grants, Hastivarman\'s submission to Samudragupta (c. 350), until the Vishnukundina conquest (c. 440).',
              '克里希纳河与哥达瓦里河间地之牛印诸王，赐地文书由俗语转为梵语，象跋摩臣服沙摩陀罗笈多（约350年），至毗湿奴昆迪纳征服（约440年）止。'))
VIS = ADD('VIS', 'Vishnukundina dynasty', '毗湿奴昆迪纳王朝', 420, 624, 'IND', 'enwiki', 'Vishnukundina dynasty', 'Q3765100', ('Madhava Varma I', '摩陀婆跋摩一世'),
          'the Vishnukundinas of the eastern Deccan, independent from Mādhava Varma I (c. 420; earlier, under Govinda Varma I, possibly Vākāṭaka feudatories), who took coastal Andhra from the Śālaṅkāyanas; capitals at Indrapālanagara, Amarapura (Amaravati), Bezwada and Denduluru. Ends with the Chalukya conquest of Veṅgī by Pulakeśin II and Kubja Viṣṇuvardhana (c. 616–624), Mādhava Varma IV falling in battle (621) and his son Mañcana Bhaṭṭāraka expelled. Nominal start: c. 400 (Govinda Varma I, styled mahārāja, possibly a Vākāṭaka feudatory). ' + T_A[0] + 'copper plates of a dozen kings, from Mādhava Varma I on.',
          '东德干之毗湿奴昆迪纳王朝，自摩陀婆跋摩一世（约420年；此前牛主跋摩一世时或为伐迦陀迦之藩属）起独立，自沙兰迦耶那手中夺取沿海安得拉；先后都因陀罗波罗城、阿摩罗补罗（阿默拉沃蒂）、贝兹瓦达与登杜卢鲁。终于遮娄其补罗稽舍二世与驼背毗湿奴伐弹那攻取文耆（约616—624年），摩陀婆跋摩四世战死（621年），其子曼查那·跋吒罗迦被逐。名义起始：约400年（牛主跋摩一世，称大王，或为伐迦陀迦之藩属）。' + T_A[1] + '自摩陀婆跋摩一世起有十余王之铜版。',
          [P(420, 555, 'Vishnukundina kingdom to Indra Bhaṭṭāraka', '至因陀罗·跋吒罗迦之毗湿奴昆迪纳王国', 'From Mādhava Varma I\'s independence (c. 420): Mādhava Varma II\'s conquests of the Ānanda-gotrika country and of Veṅgī and his Vākāṭaka marriage, then the troubled reigns of Vikramendra Varma I and Indra Bhaṭṭāraka Varma and the loss of the Kalinga lands, until the accession of Vikramendra Varma II (c. 555).',
             '自摩陀婆跋摩一世独立（约420年）起：摩陀婆跋摩二世征服阿难陀氏之地与文耆并与伐迦陀迦联姻，其后超日因陀罗跋摩一世与因陀罗·跋吒罗迦跋摩时之多事及羯陵伽诸地之丧失，至超日因陀罗跋摩二世即位（约555年）止。'),
           P(555, 624, 'Vishnukundina kingdom at Denduluru', '登杜卢鲁之毗湿奴昆迪纳王国', 'From the accession of Vikramendra Varma II (c. 555): the capital moved to Denduluru, the repulse of the Pallava Simhavarman, Janāśraya Mādhava Varma IV\'s long reign, until the Chalukya conquest of Veṅgī (c. 616–624).',
             '自超日因陀罗跋摩二世即位（约555年）起：迁都登杜卢鲁，击退帕拉瓦之僧诃跋摩，阇那室罗耶·摩陀婆跋摩四世长期在位，至遮娄其攻取文耆（约616—624年）止。')])
ABH = ADD('ABH', 'Abhira dynasty', '阿毗罗王朝', 249, 315, 'IND', 'enwiki', 'Abhira dynasty', 'Q104830201', ('Ishvarasena', '伊湿伐罗犀那'),
          'the Abhira kingdom of the western Deccan centred on Nāsika, founded by Īśvarasena, son of Śivadatta and the first independent Abhira king, who succeeded the Satavahanas there with the consent of the Western Satraps; his accession is usually taken as the epoch of the Kalachuri–Chedi era (249). Vasusena\'s inscription of his 30th year stands at Nagarjunakonda; an Abhira king sent an embassy to the Sasanian Narseh. Ends c. 315, after Vasusena, when the Abhiras lost their sovereign status to the Vākāṭakas, the Kadambas and their own feudatories the Traikūṭakas (enwiki: "from 203 to roughly 270 or 370"; petty Abhira chiefs to c. 370 without sovereignty). ' + T_A[0] + 'Īśvarasena\'s Nasik cave inscription and coins.',
          '西德干以那西迦为中心之阿毗罗王国，由湿婆达多之子、首位独立阿毗罗王伊湿伐罗犀那所建，经西萨特拉普同意继百乘王朝统治该地；其即位通常视为迦罗朱利—车底纪元之元年（249年）。婆苏犀那在位第30年之铭文立于龙树山；一位阿毗罗王曾遣使萨珊之纳塞赫。约315年婆苏犀那之后终，阿毗罗失其主权于伐迦陀迦、卡达姆巴及其藩属三峰王朝（英文维基：“自203年至约270或370年”；小阿毗罗首领无主权延至约370年）。' + T_A[1] + '伊湿伐罗犀那之纳西克石窟铭文与钱币。',
          one(249, 315, 'Abhira kingdom of the western Deccan', '西德干阿毗罗王国', 'Īśvarasena\'s era and his successors in Nasik, Aparānta, Lāṭa and Khandesh, the embassy to Narseh, Vasusena\'s record at Nagarjunakonda, until the loss of sovereignty (c. 315).',
              '伊湿伐罗犀那之纪元及其后继者统治纳西克、阿波兰多、罗吒与坎德什，遣使纳塞赫，婆苏犀那于龙树山之记录，至失去主权（约315年）止。'))
TRA = ADD('TRA', 'Traikutaka dynasty', '三峰王朝', 415, 550, 'IND', 'enwiki', 'Traikutaka dynasty', 'Q7832705', ('Indradatta', '因陀罗达多'),
          'the Traikūṭakas of northern Konkan, Aparānta and southern Gujarat, known from coins on the Western Satrap model and from dated copper plates of Dahrasena (year 207) and Vyāghrasena (year 241), read in the Kalachuri era as 456 and 490 (enwiki\'s 388–456 counts those years; the era is disputed); Dahrasena performed the aśvamedha; the Vākāṭakas Narendrasena and Harishena attacked them. Ends with Vikramasena, the last known king (c. 533; end c. 550). Count from Indradatta (enwiki c. 415–440, known from his son\'s coins). ' + T_A[0] + 'dated plates and coins of Dahrasena.',
          '北康坎、阿波兰多与南古吉拉特之三峰王朝，见于仿西萨特拉普之钱币及达诃罗犀那（207年）与毗耶伽罗犀那（241年）有纪年之铜版，以迦罗朱利纪元解为456与490年（英文维基之388—456年即据此；纪元有争议）；达诃罗犀那行马祭；伐迦陀迦之那连陀犀那与诃梨犀那曾攻之。终于已知末王超日犀那（约533年；约550年终）。自因陀罗达多起计（英文维基约415—440年，见于其子之钱币）。' + T_A[1] + '达诃罗犀那有纪年之铜版与钱币。',
          one(415, 550, 'Traikūṭaka kingdom', '三峰王国', 'Indradatta, Dahrasena\'s aśvamedha and dated grants, Vyāghrasena, Madhyamasena and Vikramasena, the Vākāṭaka invasions, until the end of the line (c. 550).',
              '因陀罗达多，达诃罗犀那之马祭与有纪年之赐地，毗耶伽罗犀那、中犀那与超日犀那，伐迦陀迦之入侵，至该系告终（约550年）止。'))
AUL = ADD('AUL', 'Aulikara dynasty', '奥利卡拉王朝', 490, 545, 'IND', 'enwiki', 'Second Aulikara dynasty', 'Q104871384', ('Drapavardhana', '德罗波伐弹那'),
          'the second Aulikara house of Daśapura (Mandsaur), which "was never a Gupta feudatory" (enwiki): descended from the senāpati Drapavardhana, it is counted from the first dated sign of its own suzerainty, the Chhoti Sadri inscription of Mālava year 547 (490 CE) naming the suzerain Ādityavardhana over the Mānavāyani Mahārāja Gauri. Prakāśadharman (fl. 515–516; Risthal inscription) defeated the Hūṇa Toramāṇa, and Yaśodharman Viṣṇuvardhana defeated Mihirakula (c. 528) and claimed homage from the Brahmaputra to the western ocean (Sondani pillars; Mandsaur inscription of 532). Ends after Yaśodharman, whose empire broke up c. 530–540 (end c. 545; Malwa later taken by the Kalachuris of Mahiṣmatī). The first Aulikara house (Naravarman to Prabhākara, Gupta feudatories) is recorded i5_v3. ' + T_A[0] + 'the Chhoti Sadri and Risthal inscriptions.',
          '十城（曼德索尔）之第二奥利卡拉王族，“从未为笈多之藩属”（英文维基）：出自将军德罗波伐弹那，自其宗主地位首次有年代可考之迹象起计，即摩腊婆纪元547年（公元490年）之乔蒂萨德里铭文，载宗主阿迭多伐弹那统辖摩那婆耶尼族之大王高利。光法（约515—516年在位；里斯塔尔铭文）击败匈奴之头罗曼，耶输达曼·毗湿奴伐弹那击败摩酰逻矩罗（约528年），并称自布拉马普特拉河至西海皆来朝（松达尼石柱；532年曼德索尔铭文）。耶输达曼之后终，其帝国约530—540年瓦解（约545年终；摩腊婆后为摩酰湿摩蒂之迦罗朱利所取）。第一奥利卡拉王族（那罗跋摩至光作，笈多藩属）记为i5_v3。' + T_A[1] + '乔蒂萨德里与里斯塔尔铭文。',
          one(490, 545, 'Aulikara kingdom of Daśapura', '十城奥利卡拉王国', 'from the Chhoti Sadri record (490): Prakāśadharman\'s victory over Toramāṇa, Yaśodharman\'s defeat of Mihirakula and his short-lived claims over northern India, until the break-up after him (c. 545).',
              '自乔蒂萨德里铭文（490年）起：光法击败头罗曼，耶输达曼击败摩酰逻矩罗及其对北印度短暂之宗主权，至其身后瓦解（约545年）止。'),
          qual=('Daśapura', '十城'))
MAU = ADD('MAU', 'Maukharis of Kannauj', '曲女城穆克里王朝', 550, 606, 'IND', 'enwiki;raychaudhuri_guptas', 'Maukharis of Kannauj', 'Q12448145', ('Harivarman', '诃利跋摩'),
          'the Maukhari kingdom of the Ganges–Yamunā plain with its seat at Kanyakubja, counted from Īśānavarman, the first of the line to take the title mahārājādhirāja, who fought the Hūṇas, the Gauḍas, the Andhras and the Śūlikas (Haraha inscription of 554) and the Later Guptas (R1 a; Raychaudhuri: the feudatory titles of the earlier princes show a subordinate position until c. 554). Ends with Grahavarman, killed by Devagupta of Malwa (c. 606), after which Harsha took over the Maukhari lands and Kanyakubja. Nominal start: c. 487 (Harivarman, a chief under the Gupta Budhagupta; Sidhi inscription). ' + T_A[0] + 'the Haraha inscription and the coins of Īśānavarman.',
          '恒河—亚穆纳河平原之穆克里王国，驻曲女城，自伊奢那跋摩起计：该系首位称王中之王者，曾战匈奴、高达、安得拉与苏利卡（554年哈拉哈铭文）及后笈多（R1 a；乔度里：早期诸王之藩属称号表明其至约554年仍居从属地位）。终于诃梨跋摩被摩腊婆之提婆笈多所杀（约606年），此后戒日王接管穆克里诸地与曲女城。名义起始：约487年（诃利跋摩，笈多佛陀笈多之首领；锡迪铭文）。' + T_A[1] + '哈拉哈铭文与伊奢那跋摩之钱币。',
          one(550, 606, 'Maukhari kingdom of Kanyakubja', '曲女城穆克里王国', 'Īśānavarman\'s imperial title and wars, the struggle with the Later Guptas for the Ganges valley, Śarvavarman\'s invasion of Magadha and Avantivarman\'s realm from Thānesar to Nalanda, until Grahavarman\'s death (c. 606).',
              '伊奢那跋摩之帝号与征战，与后笈多争夺恒河流域，舍婆跋摩入侵摩揭陀，阿槃底跋摩之疆域自塔内瑟尔至那烂陀，至诃梨跋摩之死（约606年）止。'))
CHU = None
if A5:
    CHU = ADD('CHU', 'Chutu dynasty', '楚图王朝', 225, 345, 'IND', 'enwiki', 'Chutu dynasty', 'Q5118391', ('', ''),
              'the Chuṭus of Vanavāsa (Banavasi), feudatories of the Satavahanas who "assumed sovereignty after the decline of Satavahana power" and alone among the Satavahana feudatories kept their authority at Banavasi (S155 D5 a, R1 a); attested by at least four inscriptions of the 260s–340s, Sivalananda by an Abhira record of 278, Hāritīputra Śivaskandavarman as ruler of Vaijayantī before the Kadambas, and the lead coins of Mūlānanda; a king of Vanavāsa married the daughter of the Ikshvaku Vīrapuruṣadatta. Ends with the Kadamba Mayūraśarman\'s rise at Banavasi (c. 345); enwiki also offers an end c. 250–275. Nominal start: c. 125 (the first Chuṭu coins and the Banavasi and Malavalli inscriptions of Chuṭukulānanda Sātakarṇi, as Satavahana feudatories). ' + T_A[0] + 'the inscriptions of the 260s–340s.',
              '婆那婆私（巴纳瓦西）之楚图王朝，原为百乘王朝藩属，“于百乘王朝衰落后自立”，诸藩属中唯其保有巴纳瓦西（S155 D5 a，R1 a）；见于260—340年代至少四件铭文，湿婆罗难陀见于278年之阿毗罗记录，诃利帝子·湿婆塞建陀跋摩为卡达姆巴之前毗阇延蒂之主，并有牟罗难陀之铅币；一位婆那婆私王娶甘蔗王毗罗补卢沙达多之女。终于卡达姆巴之摩由罗沙摩兴起于巴纳瓦西（约345年）；英文维基亦有约250—275年终之说。名义起始：约125年（首批楚图钱币及楚图族喜·娑多迦尼之巴纳瓦西与马拉瓦利铭文，时为百乘王朝藩属）。' + T_A[1] + '260—340年代之铭文。',
              one(225, 345, 'Chuṭu kingdom of Vanavāsa', '婆那婆私楚图王国', 'from the Satavahana collapse (c. 225): the Chuṭu kings at Banavasi and in the Konkan, their marriage alliances with the Ikshvakus, until the Kadamba conquest (c. 345).',
                  '自百乘王朝崩溃（约225年）起：楚图诸王据巴纳瓦西与康坎，与甘蔗王朝联姻，至卡达姆巴征服（约345年）止。'))
B4 = list(LEGACY7) + [v for v in ADDS.values()]

# ------------------------------------------------------------------ 4. re-phasing, measures and grades of the legacy polities (§1a, §7b, rubric v2.1)
# Each legacy phase carries (phase dict, measures tuple, grades dict) so that the three steps stay aligned under every switch.
def g(grade_, en, zh):
    return (grade_, en, zh)
LE = ('Limited evidence; ', '证据有限；')
def le(grade_, en, zh):
    return g(grade_, LE[0] + en, LE[1] + zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
ORD = le('C', 'ordinary for the region.', '本地区一般水平。')
T_LE = le('C', 'standard technology of the time.', '当时通行技术。')
POPN = ('Population: estimate from an assumed density (order of magnitude; every credible value gives the same grade, D11).', '人口：按假定密度估计（数量级；一切可信数值所得等级相同，D11）。')
def J(a, y, nen, nzh, p):
    return (a, y, 'derived', W, 'disputed', p, y, 'estimate', W, 'disputed', 'Area: ' + nen + ' (derived; order of magnitude). ' + POPN[0], '面积：' + nzh + '（推算；数量级）。' + POPN[1])
def G(a, y, snap, p):
    return (a, y, 'gis', 'cliopatria', 'disputed', p, y, 'estimate', W, 'disputed', f'Area: Cliopatria polygon {snap}, {a} thousand km². ' + POPN[0], f'面积：Cliopatria {snap}多边形，{a}千平方公里。' + POPN[1])
SPEC = {}   # pid -> list of (phase, measure, grades)
def X3(s, e, en, zh, nen, nzh, m, r):
    return (P(s, e, en, zh, nen, nzh), m, r)

# --- Vakataka (P00159)
VK = []
VK.append(X3(250, 330, 'Vindhyaśakti and Pravarasena I', '频陀耶湿吉与钵罗婆罗犀那一世',
             'From Vindhyaśakti (c. 250): the founder\'s wars and Pravarasena I\'s expansion from Bundelkhand to the Krishna, his title samrāṭ and four aśvamedhas, the Bhāraśiva marriage, until his death and the division of the kingdom among his heirs (c. 330).',
             '自频陀耶湿吉（约250年）起：始祖之征战，钵罗婆罗犀那一世自本德尔坎德扩至克里希纳河，其“转轮王”称号与四次马祭，与婆罗湿婆联姻，至其死及王国为诸子所分（约330年）止。',
             G(575, 290, '260–305 CE', 6.0),
             CC(g('B', 'Agrarian Deccan kingdom with grants and guilds; no coinage of its own.', '有赐地与行会之德干农业王国；无自铸钱币。'),
                g('B', 'Pravarasena I\'s conquests from the Narmada region to the Krishna.', '钵罗婆罗犀那一世自讷尔默达一带至克里希纳河之征服。'),
                g('B', 'Vedic sacrifices on a large scale; Brahmanical revival.', '大规模吠陀祭祀；婆罗门教复兴。'), T_LE,
                g('B', 'A large kingdom held by the founder\'s house and its vassals.', '由始祖家族及其附庸维系之大王国。'), ORD)))
VK.append(X3(330, 385, 'Rudrasena I to Rudrasena II', '鲁陀罗犀那一世至鲁陀罗犀那二世',
             'From the division of the kingdom (c. 330): the senior branch at Nandivardhana under Rudrasena I, Pṛithivīṣeṇa I and Rudrasena II, who married Prabhāvatīguptā, daughter of Chandragupta II, until his early death (c. 385).',
             '自王国分立（约330年）起：难提伐弹那主系之鲁陀罗犀那一世、波栗湿缚犀那一世与鲁陀罗犀那二世，后者娶旃陀罗笈多二世之女波罗婆蒂笈多，至其早逝（约385年）止。',
             J(250, 360, 'the senior branch\'s kingdom of Vidarbha after the division', '分立后主系之维达尔巴王国', 3.5),
             CC(le('C', 'agrarian kingdom; little recorded.', '农业王国；记载甚少。'), le('C', 'no major campaigns recorded.', '无重大征战之记载。'),
                g('B', 'Śaiva royal religion; the Deotek inscription.', '湿婆派王家宗教；德奥特克铭文。'), T_LE,
                g('C', 'One branch of a divided house.', '分立王族之一支。'), ORD)))
VK.append(X3(385, 440, 'Prabhāvatīguptā\'s regency and Pravarasena II', '波罗婆蒂笈多摄政与钵罗婆罗犀那二世',
             'From Rudrasena II\'s death (c. 385): Prabhāvatīguptā\'s regency for Divākarasena and Dāmodarasena, the close tie with the Guptas, Pravarasena II\'s new capital Pravarapura, his Setubandha and seventeen copper plates, until his death (c. 440).',
             '自鲁陀罗犀那二世去世（约385年）起：波罗婆蒂笈多为提婆迦罗犀那与达摩陀罗犀那摄政，与笈多关系密切，钵罗婆罗犀那二世新都钵罗婆罗补罗，其《架桥记》与十七件铜版，至其去世（约440年）止。',
             J(260, 420, 'Vidarbha and the Wardha–Nagpur country', '维达尔巴与瓦尔达—那格浦尔一带', 3.8),
             CC(g('B', 'Many land grants to Brahmins; temple endowments at Mansar and Ramtek.', '大量赐予婆罗门之土地；曼萨尔与拉姆泰克之神庙供养。'), le('C', 'no campaigns of its own recorded.', '无自主征战之记载。'),
                g('A', 'Pravarasena II\'s Prakrit Setubandha; Ramtek temples; the Gupta–Vākāṭaka court culture.', '钵罗婆罗犀那二世俗语《架桥记》；拉姆泰克神庙；笈多—伐迦陀迦宫廷文化。'),
                g('B', 'Stone temples at Mansar and Ramtek.', '曼萨尔与拉姆泰克之石构神庙。'),
                g('B', 'Regency and orderly grant administration (seventeen plates).', '摄政与有序之赐地行政（十七件铜版）。'), ORD)))
VK.append(X3(440, 480, 'Narendrasena and Pṛithivīṣeṇa II', '那连陀犀那与波栗湿缚犀那二世',
             'From the death of Pravarasena II (c. 440): Narendrasena\'s influence in central India, the wars with the Traikūṭakas and with the Vishnukundina Mādhava Varma II, Pṛithivīṣeṇa II\'s restoration of the "sunken fortunes" of the family, until his death (c. 480).',
             '自钵罗婆罗犀那二世去世（约440年）起：那连陀犀那于中印度之影响，与三峰王朝及毗湿奴昆迪纳摩陀婆跋摩二世之战，波栗湿缚犀那二世重振“沉沦之家运”，至其去世（约480年）止。',
             J(280, 460, 'Vidarbha with influence in Kosala and Mekala', '维达尔巴，影响及于憍萨罗与梅卡拉', 4.0),
             CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Defeats and recoveries against the Traikūṭakas and Vishnukundinas.', '对三峰王朝与毗湿奴昆迪纳之败与复。'),
                le('B', 'Vaishnava patronage (the Balaghat plates).', '毗湿奴派护持（巴拉卡特铜版）。'), T_LE,
                g('C', 'Feudatories in Kosala and Mekala (Vyāghradeva, Bharatabala).', '憍萨罗与梅卡拉之藩属（毗耶伽罗提婆、婆罗多跋罗）。'), ORD)))
if not A1:
    VK.append(X3(480, 510, 'Harishena and his successors', '诃梨犀那及其后继者',
                 'From Pṛithivīṣeṇa II\'s death (c. 480): Harishena of the Vatsagulma branch, ruling both Vākāṭaka kingdoms, his conquests from Avanti to Kalinga and Kuntala and the Ajanta caves, until the end of his two unnamed successors (c. 510).',
                 '自波栗湿缚犀那二世去世（约480年）起：跋沙古拉姆系之诃梨犀那兼领两伐迦陀迦王国，自阿槃提至羯陵伽与古腊拉之征服及阿旃陀石窟，至其二位佚名继承者告终（约510年）止。',
                 G(671, 485, '476–489 CE (whole Vākāṭaka realm)', 8.5),
                 CC(g('B', 'Rich patronage of Buddhist caves by ministers and feudatories.', '大臣与藩属对佛窟之丰厚供养。'), g('A', 'Harishena\'s conquests from Avanti to Kalinga and Kuntala.', '诃梨犀那自阿槃提至羯陵伽与古腊拉之征服。'),
                    g('A', 'The Ajanta caves XVI, XVII and XIX: painting and sculpture of the first rank.', '阿旃陀第16、17、19窟：一流之绘画与雕塑。'), g('B', 'Rock-cut viharas and chaityas at Ajanta.', '阿旃陀之石凿僧院与支提。'),
                    g('B', 'Ministers (Varāhadeva) ruling a large realm.', '大臣（婆罗诃提婆）治理广大疆域。'), ORD)))
SPEC[VAK] = VK

# --- Gupta Empire (P00173)
GU = []
if not A2:
    GU.append(X3(240, 319, 'Gupta and Ghaṭotkacha', '笈多与瓶首',
                 'From Gupta (c. 240; S155 D2 b): the mahārājas Gupta (Śrīgupta of Yijing, who built a temple for Chinese pilgrims) and Ghaṭotkacha in the middle Ganges region, until the accession of Chandragupta I (319/320).',
                 '自笈多（约240年；S155 D2 b）起：恒河中游之大王笈多（义净所记为中国求法僧建寺之室利笈多）与瓶首，至旃陀罗笈多一世即位（319/320年）止。',
                 J(35, 300, 'a small kingdom in the middle Ganges plain (Magadha or Prayāga, disputed)', '恒河中游平原之小王国（摩揭陀或钵逻耶伽，有争议）', 2.0),
                 CC(le('C', 'little recorded.', '记载甚少。'), le('C', 'no campaigns recorded.', '无征战之记载。'), le('C', 'a temple for Chinese pilgrims (Yijing).', '为中国求法僧建寺（义净）。'), T_LE,
                    le('C', 'local kings styled mahārāja.', '称大王之地方王。'), ORD)))
GU.append(X3(319, 330, 'Reign of Chandragupta I', '旃陀罗笈多一世时期',
             'From the accession of Chandragupta I and the start of the Gupta era (319/320): the Licchavi marriage with Kumāradevī and the title mahārājādhirāja, rule over Magadha, Prayāga and Sāketa, until his death (c. 330).',
             '自旃陀罗笈多一世即位及笈多纪元之始（319/320年）起：与离车族鸠摩罗提毗联姻并称王中之王，统治摩揭陀、钵逻耶伽与娑枳多，至其去世（约330年）止。',
             G(145, 330, '324–346 CE', 6.0),
             CC(g('B', 'Gold coinage begun (the king-and-queen type).', '开始铸造金币（国王与王后型）。'), le('C', 'consolidation in the middle Ganges plain.', '于恒河中游平原巩固。'),
                le('C', 'Brahmanical kingship; little recorded.', '婆罗门教王权；记载甚少。'), T_LE, g('B', 'A new era and imperial title.', '创纪元并称帝号。'), ORD)))
GU.append(X3(330, 375, 'Reign of Samudragupta', '沙摩陀罗笈多时期',
             'From the accession of Samudragupta (c. 330): the uprooting of the kings of Āryāvarta, the southern campaign as far as Kāñcī, the tribute of the frontier kings and peoples, the aśvamedha, until his death (c. 375).',
             '自沙摩陀罗笈多即位（约330年）起：铲除雅利安伐尔多诸王，南征至建志，边疆诸王与诸族纳贡，行马祭，至其去世（约375年）止。',
             G(1744, 355, '353–377 CE', 26.0),
             CC(g('A', 'Abundant gold coinage of several types; Gangetic agriculture and trade.', '多种类型之丰富金币；恒河农业与商贸。'),
                g('A', 'Conquest of northern India and a campaign to Kāñcī (Allahabad pillar).', '征服北印度并南征至建志（阿拉哈巴德石柱）。'),
                g('A', 'Harisena\'s prashasti; the king as poet and musician; the aśvamedha.', '诃梨犀那之颂文；国王为诗人与乐师；马祭。'), g('B', 'Fine die-struck gold coinage.', '精美打压金币。'),
                g('A', 'Direct rule of the heartland with tributary rings of kings and peoples.', '直辖核心地区，外围诸王与诸族纳贡。'), le('B', 'stable agrarian prosperity.', '稳定之农业繁荣。'))))
GU.append(X3(375, 415, 'Reign of Chandragupta II', '旃陀罗笈多二世时期',
             'From Rāmagupta\'s short reign and the accession of Chandragupta II (c. 375–376): the Vākāṭaka marriage alliance, the conquest of the Western Satraps (c. 400–415), Faxian\'s visit, until his death (c. 415).',
             '自罗摩笈多短暂在位及旃陀罗笈多二世即位（约375—376年）起：与伐迦陀迦联姻，征服西萨特拉普（约400—415年），法显来访，至其去世（约415年）止。',
             G(2495, 412, '410–416 CE', 45.0),
             CC(g('A', 'Gold and new silver coinage; western ports gained from the Satraps.', '金币与新铸银币；自总督手中取得西部港口。'), g('A', 'Conquest of Gujarat, Saurashtra and Malwa.', '征服古吉拉特、苏拉什特拉与摩腊婆。'),
                g('A', 'Kālidāsa\'s age; the Udayagiri caves; classical Sanskrit literature.', '迦梨陀娑之时代；乌达耶吉里石窟；古典梵语文学。'),
                g('A', 'The Delhi iron pillar; Udayagiri rock-cut temples.', '德里铁柱；乌达耶吉里石凿神庙。'),
                g('A', 'Provinces under kumāras and viṣayapatis; Faxian notes light taxes and mild laws.', '诸省由王子与县官治理；法显记其轻税宽刑。'),
                g('A', 'Faxian describes free hospitals and charitable houses at Pāṭaliputra.', '法显记华氏城之免费医馆与福德舍。'))))
GU.append(X3(415, 455, 'Reign of Kumāragupta I', '鸠摩罗笈多一世时期',
             'From the accession of Kumāragupta I (c. 415): the empire at its widest, the foundation of Nālandā, the Puṣyamitra rising and the first Hūṇa threat, until his death (c. 455).',
             '自鸠摩罗笈多一世即位（约415年）起：帝国疆域最广，创建那烂陀，补沙密多罗之乱与匈奴初犯，至其去世（约455年）止。',
             G(2495, 430, '417–450 CE', 50.0),
             CC(g('A', 'The largest Gupta gold coinage; western trade.', '笈多最大规模之金币；西部贸易。'), g('B', 'Held the empire; the Puṣyamitra rising suppressed by Skandagupta.', '守住帝国；塞建陀笈多平定补沙密多罗之乱。'),
                g('A', 'Foundation of Nālandā; the peacock coinage of Kārttikeya.', '创建那烂陀；鸠摩罗孔雀钱币。'), g('B', 'Temple building and coinage.', '神庙建造与钱币。'),
                g('A', 'Provincial administration recorded in the Damodarpur plates.', '达莫达尔布尔铜版所载之地方行政。'), g('A', 'Nālandā\'s learning and endowments.', '那烂陀之学术与供养。'))))
GU.append(X3(455, 500, 'Skandagupta and his successors', '塞建陀笈多及其后继者',
             'From the accession of Skandagupta (c. 455): his victory over the Hūṇas and the Sudarśana lake repairs, the loss of the west after his death (c. 467), Purugupta, Kumāragupta II and Budhagupta, until the Alchon Hūṇa conquest of the north-west (c. 500).',
             '自塞建陀笈多即位（约455年）起：其战胜匈奴及重修修善见湖，其死（约467年）后失去西部，富楼笈多、鸠摩罗笈多二世与佛陀笈多，至阿尔琼匈奴征服西北（约500年）止。',
             G(2060, 480, '476–489 CE', 38.0),
             CC(g('B', 'Debased gold coinage after Skandagupta.', '塞建陀笈多后金币成色下降。'), g('B', 'Skandagupta repelled the Hūṇas (Bhitari pillar).', '塞建陀笈多击退匈奴（比塔里石柱）。'),
                g('A', 'Āryabhaṭa\'s Āryabhaṭīya (499) and the Gupta temples of Deogarh.', '阿耶波多《阿耶波多历书》（499年）与德奥加尔笈多神庙。'),
                g('A', 'Āryabhaṭa\'s astronomy and the Sudarśana dam repairs.', '阿耶波多之天文学与修善见湖堤坝之修复。'),
                g('B', 'Succession disputes; western provinces lost.', '继承纷争；西部诸省丧失。'), g('B', 'Continued endowments at Nālandā.', '那烂陀之供养延续。'))))
GU.append(X3(500, 550, 'Gupta Empire after the Hūṇa invasions', '匈奴入侵后之笈多帝国',
             'From the Alchon Hūṇa conquest of the north-west under Toramāṇa (c. 500): Vainyagupta, Bhānugupta (Eran, 510), Narasiṃhagupta Bālāditya and Kumāragupta III, the rise of Yaśodharman and the Maukharis, until Viṣṇugupta, the last emperor (c. 550).',
             '自头罗曼统率之阿尔琼匈奴征服西北（约500年）起：胜军笈多、婆奴笈多（埃兰，510年）、那罗僧诃笈多·幼日与鸠摩罗笈多三世，耶输达曼与穆克里之兴起，至末代皇帝毗湿奴笈多（约550年）止。',
             G(1010, 520, '490–533 CE', 16.0),
             CC(g('C', 'Trade disrupted by the invasions; scarce and debased coinage.', '贸易为入侵所扰；钱币稀少且成色低。'), g('C', 'Losses to the Hūṇas and to former feudatories.', '败于匈奴及原藩属。'),
                g('B', 'Late Gupta temples and Nālandā\'s growth.', '晚期笈多神庙与那烂陀之发展。'), g('B', 'Late Gupta temple building.', '晚期笈多神庙建造。'),
                g('C', 'Feudatories took the imperial titles.', '藩属僭称帝号。'), le('C', 'disorder after the invasions.', '入侵后之动乱。'))))
SPEC[GUP] = GU

# --- Kadamba (P00178)
SPEC[KAD] = [
    X3(345, 435, 'Mayūraśarman to Raghu', '摩由罗沙摩至罗怙',
       'From Mayūraśarman\'s war on the Pallavas and their recognition of his kingdom (c. 345): Kaṅgavarman\'s wars with the Vākāṭakas, Bhagīratha and Raghu, who fell fighting the Pallavas, until the accession of Kākusthavarman (c. 435).',
       '自摩由罗沙摩与帕拉瓦交战并获承认（约345年）起：康伽跋摩与伐迦陀迦之战，婆耆罗陀与战死于对帕拉瓦之役之罗怙，至迦俱私陀跋摩即位（约435年）止。',
       G(201, 400, '353–450 CE', 3.4),
       CC(le('C', 'agrarian kingdom of the western Deccan.', '西德干之农业王国。'), g('C', 'Wars with the Pallavas and Vākāṭakas without lasting gains.', '与帕拉瓦和伐迦陀迦交战，无持久所得。'),
          g('B', 'Brahmanical revival; Mayūraśarman\'s Chandravalli inscription.', '婆罗门教复兴；摩由罗沙摩之钱德拉瓦利铭文。'), T_LE, le('C', 'a young dynastic kingdom.', '新兴之王朝王国。'), ORD)),
    X3(435, 485, 'Kākusthavarman to Mṛgeśavarman', '迦俱私陀跋摩至鹿主跋摩',
       'From the accession of Kākusthavarman (c. 435): marriage alliances with the Guptas, Vākāṭakas and Gangas, the Talagunda and Halmidi inscriptions, Śāntivarman\'s grant of the southern part to Kṛṣṇavarman I (c. 455), until the accession of Ravivarman (c. 485).',
       '自迦俱私陀跋摩即位（约435年）起：与笈多、伐迦陀迦及恒伽联姻，塔拉贡达与哈尔米迪铭文，商底跋摩将南部分予黑天跋摩一世（约455年），至日天跋摩即位（约485年）止。',
       G(202, 460, '451–545 CE', 3.7),
       CC(g('C', 'Agrarian kingdom with land grants.', '有赐地之农业王国。'), g('C', 'Pressure from the Pallavas; the southern part lost to a branch.', '受帕拉瓦压力；南部归于旁支。'),
          g('A', 'The Halmidi inscription, the earliest in Kannada; the Talagunda prashasti.', '最早之卡纳达语铭文哈尔米迪铭文；塔拉贡达颂文。'), T_LE,
          g('B', 'Royal grants and a court using Kannada in administration.', '王家赐地，宫廷以卡纳达语施政。'), ORD)),
    X3(485, 540, 'Ravivarman to the Chalukya conquest', '日天跋摩至遮娄其征服',
       'From the accession of Ravivarman (c. 485): his victories over the Pallavas, Gangas and the Triparvata branch and the Davanagere record of his suzerainty, Harivarman, Kṛṣṇavarman II\'s reunion of the branches (c. 530), until the Chalukya conquest (c. 540).',
       '自日天跋摩即位（约485年）起：其胜帕拉瓦、恒伽与三山支系及达瓦纳盖雷铭文所载之宗主权，诃利跋摩，黑天跋摩二世统一两支（约530年），至遮娄其征服（约540年）止。',
       J(220, 510, 'the Banavasi kingdom with the reunited south', '巴纳瓦西王国并统一之南部', 3.8),
       CC(g('C', 'Agrarian kingdom with temple and Buddhist grants.', '有神庙与佛寺赐地之农业王国。'), g('B', 'Ravivarman defeated the Pallavas and the Gangas.', '日天跋摩击败帕拉瓦与恒伽。'),
          g('B', 'Kannada and Sanskrit inscriptions; Jain and Buddhist patronage.', '卡纳达语与梵语铭文；护持耆那教与佛教。'), T_LE,
          g('C', 'Family wars between branches; brothers as governors.', '支系间之家族战争；诸弟为总督。'), ORD))]

# --- Pallava (P00163)
SPEC[PAL] = [
    X3(275, 350, 'Pallavas of the Prakrit charters', '俗语铜版时期之帕拉瓦',
       'From the Prakrit charters of Śivaskandavarman (c. 275–283): the dominion from the Krishna to the Pennar and Bellary, the aśvamedha and the title dharma-mahārājādhirāja, until Samudragupta\'s southern campaign and the defeat of Viṣṇugopa of Kāñcī (c. 350).',
       '自湿婆塞建陀跋摩之俗语铜版（约275—283年）起：自克里希纳河至彭纳河与贝拉里之疆域，马祭与“法王中之王”称号，至沙摩陀罗笈多南征并败建志之毗湿奴笈多（约350年）止。',
       G(305, 330, '306–352 CE', 5.0),
       CC(g('B', 'Agrarian and coastal trade economy of Tondaimandalam.', '东代曼达拉姆之农业与沿海贸易经济。'), g('C', 'Expansion to the Krishna and Bellary.', '扩张至克里希纳河与贝拉里。'),
          g('B', 'Prakrit charters and Vedic sacrifices.', '俗语铜版与吠陀祭祀。'), T_LE, g('B', 'Royal charters with officials and immunities.', '载有官吏与豁免之王家铜版。'), ORD)),
    X3(350, 436, 'Pallavas of Viṣṇugopa\'s line', '毗湿奴笈多一系之帕拉瓦',
       'From Samudragupta\'s southern campaign (c. 350): Viṣṇugopa, Kumāraviṣṇu I, Skandavarman II, Vīravarman and Skandavarman III, the loss of Kāñcī to the Cholas and its recovery, the northern lands lost to the Vishnukundinas, until the accession of Simhavarman II (436).',
       '自沙摩陀罗笈多南征（约350年）起：毗湿奴笈多、鸠摩罗毗湿奴一世、塞建陀跋摩二世、毗罗跋摩与塞建陀跋摩三世，建志失于朱罗而复得，北方诸地失于毗湿奴昆迪纳，至僧诃跋摩二世即位（436年）止。',
       J(80, 400, 'the Kāñcī and Nellore country (Cliopatria 24 thousand km² for 353–450, too small for the Nellore holdings)', '建志与内洛尔一带（Cliopatria 353—450年为2.4万平方公里，未计内洛尔诸地）', 2.0),
       CC(le('C', 'agrarian economy.', '农业经济。'), g('C', 'Lost Kāñcī for a time and the north to the Vishnukundinas.', '一度失建志，北方失于毗湿奴昆迪纳。'),
          g('B', 'Transition from Prakrit to Sanskrit charters.', '铜版由俗语转为梵语。'), T_LE, le('C', 'royal grants.', '王家赐地。'), ORD)),
    X3(436, 575, 'Simhavarman II to Simhavarman III', '僧诃跋摩二世至僧诃跋摩三世',
       'From the accession of Simhavarman II (436): the recovery of the north to the mouth of the Krishna, the Sanskrit grants of Skandavarman IV, Nandivarman I and the Kumāraviṣṇus, Kalabhra pressure on the Tamil country, until Simhaviṣṇu\'s recapture of Kāñcī (c. 575).',
       '自僧诃跋摩二世即位（436年）起：收复北方至克里希纳河口，塞建陀跋摩四世、难提跋摩一世与诸鸠摩罗毗湿奴之梵语赐地，迦拉布拉对泰米尔地区之压力，至僧诃毗湿奴收复建志（约575年）止。',
       J(90, 500, 'the Nellore and Guntur country with the Kāñcī region contested', '内洛尔与贡土尔一带，建志地区有争夺', 2.3),
       CC(le('C', 'agrarian economy.', '农业经济。'), g('C', 'Recovered the north; contested with the Kalabhras and Kadambas.', '收复北方；与迦拉布拉和卡达姆巴相争。'),
          g('B', 'Sanskrit grants; the beginnings of Pallava temple patronage.', '梵语赐地；帕拉瓦神庙供养之始。'), T_LE, le('C', 'royal grants in regnal years.', '以在位年纪年之王家赐地。'), ORD)),
    X3(575, 642, 'Simhaviṣṇu and Mahendravarman I', '僧诃毗湿奴与摩诃因陀罗跋摩一世',
       'From Simhaviṣṇu\'s recapture of Kāñcī from the Kalabhras (c. 575): his conquests to the Kaveri, Mahendravarman I\'s rock-cut temples and the Mattavilāsa, Pulakeśin II\'s invasion, Narasimhavarman I\'s victories, until the capture of Vātāpi (642).',
       '自僧诃毗湿奴自迦拉布拉手中收复建志（约575年）起：其征服至高韦里河，摩诃因陀罗跋摩一世之石凿神庙与《醉戏》，补罗稽舍二世入侵，那罗僧诃跋摩一世之胜利，至攻取伐陀比（642年）止。',
       G(105, 610, '602–625 CE', 4.5),
       CC(g('B', 'Maritime trade from Mamallapuram; tanks and irrigation.', '自马马拉普拉姆之海上贸易；水塘与灌溉。'), g('B', 'Conquest to the Kaveri; wars with Pulakeśin II.', '征服至高韦里河；与补罗稽舍二世交战。'),
          g('A', 'Rock-cut temples; Mahendravarman\'s Mattavilāsa; the Bhakti poets.', '石凿神庙；摩诃因陀罗跋摩之《醉戏》；虔信派诗人。'),
          g('B', 'Rock-cut architecture begun at Mandagapattu and Mamallapuram.', '于曼达加帕图与马马拉普拉姆开创石凿建筑。'),
          g('B', 'Royal grants and temple administration.', '王家赐地与神庙管理。'), ORD)),
    X3(642, 731, 'From the capture of Vātāpi to Paramesvaravarman II', '自攻取伐陀比至波罗迷湿伐罗跋摩二世',
       'From Narasimhavarman I\'s capture of Vātāpi (642): the naval expeditions to Lanka, Xuanzang\'s visit, Paramesvaravarman I\'s wars with Vikramāditya I, Narasimhavarman II Rājasimha\'s Shore Temple and Kailāsanātha, until the end of the main line (731).',
       '自那罗僧诃跋摩一世攻取伐陀比（642年）起：远征楞伽之海军，玄奘来访，波罗迷湿伐罗跋摩一世与超日王一世之战，那罗僧诃跋摩二世（王狮）之海岸神庙与凯拉萨纳特神庙，至主系告终（731年）止。',
       J(130, 690, 'Tondaimandalam with the Nellore country and the Kaveri lands', '东代曼达拉姆并内洛尔一带与高韦里诸地', 5.5),
       CC(g('B', 'Maritime trade; embassies to Tang China (720).', '海上贸易；遣使唐朝（720年）。'), g('B', 'Took Vātāpi; naval expeditions to Lanka.', '攻取伐陀比；海军远征楞伽。'),
          g('A', 'The Mamallapuram monuments, the Shore Temple and Kailāsanātha temple.', '马马拉普拉姆古迹、海岸神庙与凯拉萨纳特神庙。'),
          g('B', 'Structural stone temples and monolithic rathas.', '石构神庙与独石战车神殿。'), g('B', 'A stable court at Kāñcī (Xuanzang).', '建志稳定之朝廷（玄奘）。'), ORD)),
    X3(731, 803, 'Nandivarman II of the Kadava line', '卡陀婆系之难提跋摩二世',
       'From the accession of Nandivarman II Pallavamalla of the collateral Kadava line (731): the Chalukya occupation of Kāñcī under Vikramāditya II (c. 740), wars with the Pandyas, Gangas and Rashtrakutas, Dantivarman\'s accession, until Govinda III\'s southern campaign (c. 803).',
       '自卡陀婆旁系之难提跋摩二世（帕拉瓦摩罗）即位（731年）起：超日王二世时遮娄其占领建志（约740年），与潘地亚、恒伽及罗湿陀罗拘陀之战，檀提跋摩即位，至牟尼陀三世南征（约803年）止。',
       G(105, 770, '656–799 CE', 5.0),
       CC(g('B', 'Trade and temple economies of Tondaimandalam.', '东代曼达拉姆之贸易与神庙经济。'), g('C', 'Kāñcī occupied by the Chalukyas; wars with the Pandyas.', '建志为遮娄其所占；与潘地亚交战。'),
          g('B', 'The Vaikuntha Perumal temple and Vaishnava Bhakti.', '外昆塔佩鲁马尔神庙与毗湿奴派虔信运动。'), g('B', 'Structural temples at Kāñcī.', '建志之石构神庙。'),
          g('C', 'A collateral line chosen by the court; feudatories.', '朝廷所立之旁系；诸藩属。'), ORD)),
    X3(803, 897, 'Later Kadava Pallavas', '后期卡陀婆系帕拉瓦',
       'From Govinda III\'s southern campaign and Dantivarman\'s submission (c. 803): Nandivarman III\'s victory at Tellaru, Nṛpatuṅgavarman, the battle of Śrīpurambiyam (c. 885), until Aparājitavarman\'s defeat and death at the hands of Āditya I (c. 897).',
       '自牟尼陀三世南征及檀提跋摩臣服（约803年）起：难提跋摩三世之泰拉鲁之胜，尼利波昙伽跋摩，室利补朗比亚姆之战（约885年），至阿波罗阇多跋摩为阿迭多一世所败杀（约897年）止。',
       J(80, 860, 'Tondaimandalam after the Rashtrakuta invasions', '罗湿陀罗拘陀入侵后之东代曼达拉姆', 4.0),
       CC(g('C', 'Temple economy; overseas trade continued.', '神庙经济；海外贸易延续。'), g('C', 'Tributary to the Rashtrakutas; defeated by the Cholas.', '向罗湿陀罗拘陀纳贡；败于朱罗。'),
          g('B', 'Nandikkalambakam and Tamil Bhakti literature.', '《难提迦兰巴甘》与泰米尔虔信文学。'), T_LE, g('C', 'Rising Chola and Muttaraiyar vassals.', '朱罗与穆塔拉亚尔诸藩属兴起。'), ORD))]

# --- Western Ganga (P00182)
SPEC[WGA] = [
    X3(350, 469, 'Kolar and Talakad kingdom', '戈拉尔与塔拉卡德王国',
       'From Koṅgaṇivarman Mādhava at Kolar (c. 350): Mādhava I, Harivarman\'s move to Talakad (c. 390), Viṣṇugopa and Mādhava II, the eastern districts consolidated, until the accession of Avinīta (c. 469).',
       '自康伽尼跋摩·摩德诃伐都戈拉尔（约350年）起：摩德诃伐一世，诃利跋摩迁都塔拉卡德（约390年），毗湿奴笈多与摩德诃伐二世，巩固东部诸县，至阿毗尼多即位（约469年）止。',
       J(42, 420, 'Gangavāḍi round Kolar and Talakad', '戈拉尔与塔拉卡德周围之恒伽瓦迪', 1.05),
       CC(le('C', 'agrarian kingdom.', '农业王国。'), le('C', 'local wars with the Kadambas.', '与卡达姆巴之地方战争。'), g('C', 'Early Sanskrit and Kannada grants.', '早期梵语与卡纳达语赐地。'), T_LE, le('C', 'a young dynastic kingdom.', '新兴之王朝王国。'), ORD)),
    X3(469, 610, 'Avinīta and Durvinīta', '阿毗尼多与陀毗尼多',
       'From the accession of Avinīta (c. 469): the Koṅgu, Sendraka and Punnāṭa lands, Durvinīta\'s war of succession with Pallava and Chalukya backing (529) and his learning, until the Chalukya overlordship under Pulakeśin II (c. 610).',
       '自阿毗尼多即位（约469年）起：孔古、森德拉卡与蓬纳塔诸地，陀毗尼多在帕拉瓦与遮娄其支持下之继承战争（529年）及其学识，至补罗稽舍二世之遮娄其宗主权（约610年）止。',
       J(70, 560, 'Gangavāḍi with Koṅgu and Punnāṭa', '恒伽瓦迪并孔古与蓬纳塔', 1.8),
       CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Wars over Koṅgu and the succession.', '为孔古与继承而战。'),
          g('B', 'Durvinīta\'s Sanskrit works and Jain scholarship.', '陀毗尼多之梵语著作与耆那学术。'), T_LE, le('C', 'royal grants.', '王家赐地。'), ORD)),
    X3(610, 753, 'Gangas allied to the Badami Chalukyas', '与巴达米遮娄其结盟之恒伽',
       'From the Chalukya overlordship under Pulakeśin II (c. 610): joint wars against the Pallavas, Śivamāra I and Śrīpuruṣa (Gangavāḍi 96,000; the title Permanadi after victory over Nandivarman II, 731), the Koṅgu war with the Pandyas, until the fall of the Badami Chalukyas to the Rashtrakutas (753).',
       '自补罗稽舍二世之遮娄其宗主权（约610年）起：联合对帕拉瓦作战，湿婆摩罗一世与室利补卢沙（恒伽瓦迪九万六千；731年胜难提跋摩二世后称“佩尔马纳迪”），为孔古与潘地亚之战，至巴达米遮娄其亡于罗湿陀罗拘陀（753年）止。',
       J(75, 700, 'Gangavāḍi 96,000 with Koṅgu', '恒伽瓦迪九万六千并孔古', 2.0),
       CC(g('C', 'Irrigation works (Śrīpuruṣa\'s dam).', '灌溉工程（室利补卢沙之堤坝）。'), g('C', 'Allied wars against the Pallavas; reverses against the Pandyas.', '联合对帕拉瓦作战；败于潘地亚。'),
          g('B', 'Jain patronage; Śrīpuruṣa\'s Gajaśāstra.', '护持耆那教；室利补卢沙之《象论》。'), T_LE, g('C', 'A subordinate ally of the Chalukyas.', '遮娄其之从属盟友。'), ORD)),
    X3(753, 816, 'Wars with the Rashtrakutas', '与罗湿陀罗拘陀之战',
       'From the fall of the Badami Chalukyas (753): Śrīpuruṣa\'s resistance to Kṛṣṇa I, Dhruva\'s capture of Śivamāra II (c. 788) and Rashtrakuta governors in Gangavāḍi, Śivamāra\'s releases, imprisonments and death in battle, until Rācamalla I\'s recovery (c. 816).',
       '自巴达米遮娄其覆亡（753年）起：室利补卢沙抵抗黑天一世，陀鲁婆俘湿婆摩罗二世（约788年）及罗湿陀罗拘陀总督治恒伽瓦迪，湿婆摩罗之获释、被囚与战死，至罗阇摩罗一世恢复（约816年）止。',
       J(60, 790, 'Gangavāḍi contested with Rashtrakuta governors', '与罗湿陀罗拘陀总督相争之恒伽瓦迪', 1.7),
       CC(le('C', 'agrarian economy disrupted by war.', '战乱中之农业经济。'), g('C', 'Long resistance, but the king captured twice.', '长期抵抗，然国王两度被俘。'),
          g('B', 'Śivamāra II\'s works in Kannada, Sanskrit and Prakrit.', '湿婆摩罗二世之卡纳达语、梵语与俗语著作。'), T_LE, g('C', 'Kingdom partly under Rashtrakuta governors.', '王国部分由罗湿陀罗拘陀总督治理。'), ORD)),
    X3(816, 938, 'Rācamalla I to Rācamalla III', '罗阇摩罗一世至罗阇摩罗三世',
       'From Rācamalla I\'s recovery of Gangavāḍi (c. 816): the marriage of Butuga I with Amoghavarṣa\'s daughter and the Rashtrakuta alliance, Ereganga Nītimārga and Rācamalla II, Prithvipati I\'s death at Śrīpurambiyam, until Butuga II\'s accession with Rashtrakuta help (938).',
       '自罗阇摩罗一世恢复恒伽瓦迪（约816年）起：布图伽一世娶阿目佉跋沙之女及与罗湿陀罗拘陀结盟，伊罗伽伽·尼底摩伽与罗阇摩罗二世，钵栗他毗波底一世战死于室利补朗比亚姆，至布图伽二世借罗湿陀罗拘陀之助即位（938年）止。',
       J(65, 880, 'Gangavāḍi after the recovery', '恢复后之恒伽瓦迪', 1.9),
       CC(le('C', 'agrarian economy.', '农业经济。'), g('C', 'Wars with the Nolambas and as Rashtrakuta allies.', '与诺兰巴交战，并为罗湿陀罗拘陀盟军。'),
          g('B', 'Jain temples and Kannada inscriptions.', '耆那神庙与卡纳达语铭文。'), T_LE, g('C', 'A subordinate ally of the Rashtrakutas.', '罗湿陀罗拘陀之从属盟友。'), ORD)),
    X3(938, 1004, 'Butuga II to the Chola conquest', '布图伽二世至朱罗征服',
       'From Butuga II\'s accession (938): the battle of Takkolam (949) and the Tungabhadra grants, Mārasimha II\'s campaigns and the destruction of the Nolambas, Cāvuṇḍarāya and the Gommaṭeśvara of Shravanabelagola (c. 983), until the Chola conquest of Talakad (c. 1004).',
       '自布图伽二世即位（938年）起：塔科拉姆之战（949年）与通加巴德拉之封地，摩罗僧诃二世之征战及灭诺兰巴，遮文荼罗耶与施拉瓦纳贝拉戈拉之戈马特斯瓦拉像（约983年），至朱罗攻取塔拉卡德（约1004年）止。',
       J(90, 970, 'Gangavāḍi with the Tungabhadra grants', '恒伽瓦迪并通加巴德拉之封地', 2.5),
       CC(g('C', 'Agrarian economy and temple endowments.', '农业经济与神庙供养。'), g('B', 'Takkolam and Mārasimha II\'s northern campaigns.', '塔科拉姆之战与摩罗僧诃二世之北征。'),
          g('A', 'The Gommaṭeśvara colossus and Cāvuṇḍarāya\'s Kannada prose Purāṇa (978).', '戈马特斯瓦拉巨像与遮文荼罗耶之卡纳达语散文往世书（978年）。'),
          g('B', 'The 17-metre monolithic Gommaṭeśvara.', '高17米之独石戈马特斯瓦拉像。'), g('C', 'Civil war of 975 suppressed by Cāvuṇḍarāya.', '975年之内战为遮文荼罗耶平定。'), ORD))]

# --- Later Gupta (P00228)
LG = []
if A4:
    LG.append(X3(550, 575, 'Kumāragupta and Dāmodaragupta', '鸠摩罗笈多与达摩陀罗笈多',
                 'From c. 550 (R1 a): Kumāragupta\'s defeat of the Maukhari Īśānavarman (c. 554) and his death at Prayāga, Dāmodaragupta\'s fall fighting the Maukharis, Mahāsenagupta\'s war with Kamarupa, until Śarvavarman\'s invasion of Magadha (c. 575).',
                 '自约550年（R1 a）起：鸠摩罗笈多击败穆克里之伊奢那跋摩（约554年）并殁于钵逻耶伽，达摩陀罗笈多战死于对穆克里之役，摩诃犀那笈多与迦摩缕波之战，至舍婆跋摩入侵摩揭陀（约575年）止。',
                 J(120, 560, 'Magadha with Prayāga and eastern Malwa', '摩揭陀并钵逻耶伽与东摩腊婆', 4.5),
                 CC(le('C', 'agrarian kingdom of Magadha.', '摩揭陀之农业王国。'), g('B', 'Defeated Īśānavarman; wars with Kamarupa.', '击败伊奢那跋摩；与迦摩缕波交战。'),
                    g('B', 'Nālandā within the kingdom.', '那烂陀在其境内。'), T_LE, le('C', 'a kingdom of the Gupta successors.', '笈多后继王国之一。'), ORD)))
else:
    LG.append(X3(525, 575, 'Jīvitagupta I to Dāmodaragupta', '耆毗多笈多一世至达摩陀罗笈多',
                 'From Jīvitagupta I\'s campaigns (c. 525; S155 D4 b): his wars on the Himalayan and coastal powers and his authority over the Maukharis of Gayā, Kumāragupta\'s defeat of Īśānavarman (c. 554), Dāmodaragupta\'s fall, until Śarvavarman\'s invasion of Magadha (c. 575).',
                 '自耆毗多笈多一世之征伐（约525年；S155 D4 b）起：征喜马拉雅与沿海诸国并统辖伽耶之穆克里，鸠摩罗笈多击败伊奢那跋摩（约554年），达摩陀罗笈多战死，至舍婆跋摩入侵摩揭陀（约575年）止。',
                 J(120, 555, 'Magadha with Prayāga and eastern Malwa', '摩揭陀并钵逻耶伽与东摩腊婆', 4.5),
                 CC(le('C', 'agrarian kingdom of Magadha.', '摩揭陀之农业王国。'), g('B', 'Defeated Īśānavarman; campaigns towards Bengal and the Himalaya.', '击败伊奢那跋摩；征伐孟加拉与喜马拉雅方向。'),
                    g('B', 'Nālandā within the kingdom.', '那烂陀在其境内。'), T_LE, le('C', 'a kingdom of the Gupta successors.', '笈多后继王国之一。'), ORD)))
LG.append(X3(575, 606, 'Later Guptas in Malwa', '摩腊婆之后笈多',
             'From Śarvavarman\'s invasion of Magadha (c. 575): Mahāsenagupta\'s retreat to Malwa, his alliance with the Pushyabhutis and the defection of Śaśāṅka, until Devagupta of Malwa, who killed Grahavarman, was killed by Rājyavardhana (606).',
             '自舍婆跋摩入侵摩揭陀（约575年）起：摩诃犀那笈多退守摩腊婆，与普西亚布蒂结盟及设赏迦之背离，至杀诃梨跋摩之摩腊婆提婆笈多为罗阇伐弹那所杀（606年）止。',
             J(85, 590, 'eastern Malwa', '东摩腊婆', 2.4),
             CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Lost Magadha; Devagupta\'s raid on Kanyakubja.', '失摩揭陀；提婆笈多袭曲女城。'),
                le('C', 'little recorded.', '记载甚少。'), T_LE, g('C', 'A reduced kingdom with a rebel vassal (Śaśāṅka).', '缩小之王国，藩属（设赏迦）叛离。'), ORD)))
if not A3:
    LG.append(X3(606, 647, 'Later Guptas under Harsha', '戒日王时期之后笈多',
                 'From Rājyavardhana\'s victory over Devagupta (606): the house restored in Magadha by Harsha, Mādhavagupta at Harsha\'s court, until Harsha\'s death (647) (overlordship read as alliance, S155 D3 b).',
                 '自罗阇伐弹那战胜提婆笈多（606年）起：王族由戒日王复立于摩揭陀，摩陀婆笈多在戒日王宫廷，至戒日王去世（647年）止（宗主权视为同盟，S155 D3 b）。',
                 J(60, 630, 'Magadha under Harsha\'s overlordship', '戒日王宗主权下之摩揭陀', 2.4),
                 CC(le('C', 'agrarian kingdom.', '农业王国。'), le('C', 'no war of its own.', '无自主之战争。'), g('B', 'Nālandā at its height (Xuanzang).', '那烂陀极盛（玄奘）。'), T_LE,
                    g('C', 'A house serving Harsha.', '奉事戒日王之王族。'), ORD)))
LG.append(X3(647, 700, 'Mādhavagupta and Ādityasena', '摩陀婆笈多与阿迭多犀那',
             'From Harsha\'s death (647): Mādhavagupta\'s renewed independence, Ādityasena\'s imperial titles and his kingdom from the Himalayan foothills to Chhota Nagpur, the end of Tibetan influence in north Bihar, Devagupta II and Yijing\'s visit, until the accession of Viṣṇugupta (c. 700).',
             '自戒日王去世（647年）起：摩陀婆笈多重新独立，阿迭多犀那称帝号，其国自喜马拉雅山麓至焦达讷格布尔，吐蕃在北比哈尔之影响告终，提婆笈多二世与义净来访，至毗湿奴笈多即位（约700年）止。',
             J(200, 680, 'Magadha, Aṅga and north Bihar to the Chhota Nagpur', '摩揭陀、鸯伽与北比哈尔至焦达讷格布尔', 7.0),
             CC(g('B', 'Prosperous Magadha; Ādityasena\'s tanks and temples (Mandar hill).', '繁荣之摩揭陀；阿迭多犀那之水塘与神庙（曼达尔山）。'), g('B', 'Ādityasena\'s conquests; defeat by the Chalukyas (c. 696).', '阿迭多犀那之征服；约696年败于遮娄其。'),
                g('B', 'Nālandā; the Aphsad and Deo-Baranark inscriptions.', '那烂陀；阿普萨德与德奥—巴拉纳尔克铭文。'), T_LE,
                g('B', 'Imperial titles and a large kingdom.', '帝号与广大王国。'), ORD)))
LG.append(X3(700, 750, 'Viṣṇugupta and Jīvitagupta II', '毗湿奴笈多与耆毗多笈多二世',
             'From the accession of Viṣṇugupta (c. 700): the reduced kingdom of his Buxar inscription, Jīvitagupta II in Magadha and parts of Bengal, until his defeat by Yaśovarman of Kannauj (c. 750).',
             '自毗湿奴笈多即位（约700年）起：其布克萨尔铭文所示缩小之王国，耆毗多笈多二世据摩揭陀与孟加拉部分地区，至为曲女城之耶输跋摩所败（约750年）止。',
             J(120, 720, 'Magadha and parts of Bengal', '摩揭陀与孟加拉部分地区', 4.0),
             CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Defeated by Yaśovarman.', '败于耶输跋摩。'), g('B', 'Nālandā continued under royal patronage.', '那烂陀在王室护持下延续。'), T_LE,
                g('C', 'A shrinking kingdom.', '日渐缩小之王国。'), ORD)))
SPEC[LGU] = LG

# --- Pushyabhuti (P00231)
PB = []
if not A4:
    PB.append(X3(500, 580, 'Early Vardhana kings of Thānesar', '塔内瑟尔早期伐弹那诸王',
                 'From Naravardhana (c. 500; S155 D4 b): the mahārājas Naravardhana, Rājyavardhana I and Ādityavardhana at Sthāṇvīśvara, the Hūṇa and Maukhari pressures and the marriage with Mahāsenagupta\'s sister, until the accession of Prabhākaravardhana (c. 580).',
                 '自那罗伐弹那（约500年；S155 D4 b）起：萨他泥湿伐罗之大王那罗伐弹那、罗阇伐弹那一世与阿迭多伐弹那，匈奴与穆克里之压力及与摩诃犀那笈多之妹联姻，至钵罗羯罗伐弹那即位（约580年）止。',
                 J(40, 550, 'the Śrīkaṇṭha country round Thānesar', '塔内瑟尔周围之室利犍陀国', 1.5),
                 CC(le('C', 'agrarian kingdom.', '农业王国。'), le('C', 'no campaigns of its own recorded.', '无自主征战之记载。'), le('C', 'known from seals.', '见于印章。'), T_LE,
                    le('C', 'local kings styled mahārāja.', '称大王之地方王。'), ORD)))
PB.append(X3(580, 606, 'Reign of Prabhākaravardhana', '钵罗羯罗伐弹那时期',
             'From Prabhākaravardhana\'s imperial title (c. 580): his wars against the Hūṇas, Sindh, Gujarat, Gandhāra, the Lāṭas and Malwa, the Maukhari marriage of Rājyaśrī, Rājyavardhana II\'s victory over Malwa and his murder, until Harsha\'s accession (606).',
             '自钵罗羯罗伐弹那称帝号（约580年）起：征伐匈奴、信德、古吉拉特、犍陀罗、罗吒与摩腊婆，罗阇室利嫁穆克里，罗阇伐弹那二世胜摩腊婆后遇害，至戒日王即位（606年）止。',
             J(120, 600, 'the kingdom of Thānesar in Haryana and the eastern Punjab', '哈里亚纳与旁遮普东部之塔内瑟尔王国', 3.8),
             CC(le('C', 'agrarian kingdom.', '农业王国。'), g('B', 'Wars against the Hūṇas and western neighbours (Harṣacarita).', '征伐匈奴与西方诸邻（《戒日王传》）。'),
                g('B', 'Bāṇa\'s court and Śaiva royal religion.', '波那之宫廷与湿婆派王家宗教。'), T_LE, g('C', 'A kingdom rising from feudatory status.', '由藩属地位崛起之王国。'), ORD)))
PB.append(X3(606, 647, 'Reign of Harsha', '戒日王时期',
             'From Harsha\'s accession and the union with the Maukhari kingdom (606): Kanyakubja as capital, conquests across northern India and defeat by Pulakeśin II on the Narmada, the Kanauj and Prayāga assemblies, Xuanzang and the embassies to Tang China, until his death without an heir (647).',
             '自戒日王即位并合穆克里王国（606年）起：以曲女城为都，征服北印度而于讷尔默达河败于补罗稽舍二世，曲女城与钵逻耶伽大会，玄奘及遣使唐朝，至其无嗣而终（647年）止。',
             G(1059, 620, '612–632 CE', 20.0),
             CC(g('B', 'Revived Gangetic prosperity; gold coinage scarce.', '恒河流域繁荣复苏；金币稀少。'), g('B', 'Conquests in the north; checked by Pulakeśin II.', '北方之征服；为补罗稽舍二世所阻。'),
                g('A', 'Harsha\'s plays, Bāṇa\'s Harṣacarita, Nālandā and Xuanzang\'s record.', '戒日王之剧作、波那之《戒日王传》、那烂陀与玄奘之记录。'), T_LE,
                g('B', 'A large realm of vassal kings under a touring emperor.', '巡行皇帝统辖诸藩王之广大疆域。'),
                g('B', 'Quinquennial distributions at Prayāga; rest houses (Xuanzang).', '钵逻耶伽五年一次之布施；福舍（玄奘）。'))))
SPEC[PUS] = PB

PH = {}
for pid in LEGACY7:
    PH[pid] = d.rephase(pid, [x[0] for x in SPEC[pid]], source=W)

# ------------------------------------------------------------------ 5. RULERS (enwiki lists checked row by row; dates disputed throughout)
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='monarch', *, sp='circa', ep='circa', cert='disputed', x_en='', x_zh='', alt_en='', alt_zh='', src=W, lst=('enwiki', '英文维基')):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep,
             is_acting='false', alt_name_en=alt_en, alt_name_zh=alt_zh,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        if row(rid)['polity_id'] != pid:
            d.move_rulers([rid], pid, reason='belongs to this polity (S155)', source=src)
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def DEL(rid, why):
    assert rid not in USED, rid
    d.delete_ruler(rid, reason=why, source=W); USED.add(rid)
FL = dict(sp='floruit', ep='unknown')
MAHA, MAD, RAJA, REG = 'title.maharaja', 'title.maharajadhiraja', 'title.raja', 'title.regent_shezheng'

# Vakatakas (enwiki "Vakataka dynasty"; Mirashi CII 5 for the branches)
LV = ('enwiki "Vakataka dynasty"', '英文维基“伐迦陀迦王朝”')
R(VAK, 'R003390', 'Vindhyaśakti', '频陀耶湿吉', 250, 270, MAHA, lst=LV, x_en='founder; legacy 250–275 corrected to enwiki 250–270 (Mirashi the same)', x_zh='始祖；旧数据250—275年依英文维基改为250—270年（米拉希同）', alt_en='Vindhyashakti', alt_zh='频陀耶沙克蒂')
R(VAK, 'R003391', 'Pravarasena I', '钵罗婆罗犀那一世', 270, 330, MAHA, lst=LV, x_en='samrāṭ and dharmamahārāja; four aśvamedhas; legacy 275–335 corrected', x_zh='转轮王、法大王；四次马祭；旧数据275—335年已更正')
R(VAK, 'R003393', 'Rudrasena I', '鲁陀罗犀那一世', 330, 355, MAHA, lst=LV, x_en='grandson of Pravarasena I; legacy 335–360 corrected', x_zh='钵罗婆罗犀那一世之孙；旧数据335—360年已更正')
R(VAK, 'R003395', 'Pṛithivīṣeṇa I', '波栗湿缚犀那一世', 355, 380, MAHA, lst=LV, x_en='legacy 360–385 corrected', x_zh='旧数据360—385年已更正', alt_en='Prithivishena I', alt_zh='波栗提毗犀那一世')
R(VAK, 'R003396', 'Rudrasena II', '鲁陀罗犀那二世', 380, 385, MAHA, lst=LV, x_en='married Prabhāvatīguptā, daughter of Chandragupta II; Mirashi c. 400–405', x_zh='娶旃陀罗笈多二世之女波罗婆蒂笈多；米拉希作约400—405年')
R(VAK, 'R003397', 'Prabhāvatīguptā', '波罗婆蒂笈多', 385, 405, REG, role='regent', lst=LV, x_en='queen mother, regent for Divākarasena and Dāmodarasena', x_zh='太后，为提婆迦罗犀那与达摩陀罗犀那摄政', alt_en='Prabhavatigupta', alt_zh='钵罗婆婆蒂笈多')
R(VAK, 'R003399', 'Divākarasena', '提婆迦罗犀那', 385, 400, MAHA, lst=LV, x_en='minor king under his mother\'s regency; this row was "Damodarasena 410–420" in the legacy data (Dāmodarasena is Pravarasena II)', x_zh='母后摄政下之幼主；此行旧数据为“达摩陀罗犀那410—420年”（达摩陀罗犀那即钵罗婆罗犀那二世）')
R(VAK, 'R003401', 'Pravarasena II', '钵罗婆罗犀那二世', 400, 440, MAHA, lst=LV, x_en='Dāmodarasena; founder of Pravarapura, author of the Setubandha; legacy 420–455 corrected (Mirashi c. 420–450)', x_zh='即达摩陀罗犀那；钵罗婆罗补罗之建立者，《架桥记》作者；旧数据420—455年已更正（米拉希约420—450年）', alt_en='Damodarasena', alt_zh='达摩陀罗犀那')
R(VAK, 'R003402', 'Narendrasena', '那连陀犀那', 440, 460, MAHA, lst=LV, x_en='legacy 455–480 corrected', x_zh='旧数据455—480年已更正')
R(VAK, 'R003404', 'Pṛithivīṣeṇa II', '波栗湿缚犀那二世', 460, 480, MAHA, lst=LV, x_en='last king of the senior branch; legacy 480–500 corrected (Mirashi to c. 490)', x_zh='主系末王；旧数据480—500年已更正（米拉希至约490年）', alt_en='Prithivishena II', alt_zh='波栗提毗犀那二世')
LVV = ('enwiki "Vakataka dynasty" (Vatsagulma branch); Epigraphia Indica 33', '英文维基“伐迦陀迦王朝”（跋沙古拉姆系）；《印度碑铭集》第33卷')
if A1:
    R(VAT, 'R003392', 'Sarvasena', '萨婆犀那', 330, 355, MAHA, lst=LVV, x_en='second son of Pravarasena I, founder of the Vatsagulma branch; author of the Harivijaya', x_zh='钵罗婆罗犀那一世次子，跋沙古拉姆系始祖；《诃利胜利》作者', alt_en='Sarvasena I', alt_zh='萨婆犀那一世')
    R(VAT, 'R003394', 'Vindhyasena', '频陀耶犀那', 355, 400, MAHA, lst=LVV, x_en='Vindhyaśakti II; the Washim plates of his 37th year; defeated Kuntala', x_zh='即频陀耶湿吉二世；其在位第37年之瓦希姆铜版；击败古腊拉', alt_en='Vindhyashakti II', alt_zh='频陀耶湿吉二世')
    R(VAT, 'R003398', 'Pravarasena', '钵罗婆罗犀那', 400, 415, MAHA, lst=LVV, x_en='known from the Ajanta cave XVI inscription; called Pravarasena II of Vatsagulma, not the king of the senior branch', x_zh='见于阿旃陀第16窟铭文；称跋沙古拉姆之钵罗婆罗犀那二世，非主系之王', alt_en='Pravarasena II of Vatsagulma', alt_zh='跋沙古拉姆之钵罗婆罗犀那二世')
    R(VAT, 'R003400', 'Sarvasena II', '萨婆犀那二世', 415, 450, MAHA, lst=LVV, x_en='the minor king whose name is lost in the Ajanta inscription, named Sarvasena II in newer plates (Jijñāsā); enwiki "unknown" 415–450', x_zh='阿旃陀铭文中名佚之幼主，新出铜版作萨婆犀那二世；英文维基作“佚名”415—450年')
    R(VAT, 'R003403', 'Devasena', '提婆犀那', 450, 475, MAHA, lst=LVV, x_en='his minister Hastibhoja ran the administration; the Saka date 458–459 of the Sudarśana tank', x_zh='其大臣诃悉底菩阇主政；修善见水塘之塞种纪年458—459年')
    R(VAT, 'R003405', 'Harishena', '诃梨犀那', 475, 500, MAHA, lst=LVV, x_en='conquests in all directions (Ajanta cave XVI); patron of the Ajanta caves; probably annexed the senior kingdom after 480; followed by two unnamed kings to c. 510', x_zh='四方征伐（阿旃陀第16窟）；阿旃陀石窟之护持者；约480年后疑并主系；其后二位佚名之王至约510年', alt_en='Harisena', alt_zh='诃利犀那')
else:
    for rid in ('R003392', 'R003394', 'R003398', 'R003400', 'R003403'):
        DEL(rid, 'king of the collateral Vatsagulma kingdom before 480, not a ruler of the polity as counted (S155 D1 b)')
    R(VAK, 'R003405', 'Harishena', '诃梨犀那', 480, 500, MAHA, lst=LVV, x_en='of the Vatsagulma branch (c. 475–500); counted from his probable annexation of the senior kingdom after Pṛithivīṣeṇa II (c. 480); followed by two unnamed kings to c. 510', x_zh='跋沙古拉姆系（约475—500年）；自其于波栗湿缚犀那二世后疑并主系（约480年）起计；其后二位佚名之王至约510年', alt_en='Harisena', alt_zh='诃利犀那')

# Guptas (enwiki "List of Gupta emperors": Altekar's coin chronology, with Thaplyal and Chhabra where Altekar has no entry)
LGE = ('enwiki "List of Gupta emperors"', '英文维基“笈多皇帝列表”')
if not A2:
    R(GUP, None, 'Gupta', '笈多', 240, 280, MAHA, lst=LGE, x_en='Śrīgupta, founder (enwiki c. 240–280; Altekar 260–280); known from the dynasty\'s genealogy and Yijing', x_zh='室利笈多，始祖（英文维基约240—280年；阿尔特卡尔260—280年）；见于家谱与义净', alt_en='Sri Gupta', alt_zh='室利笈多')
    R(GUP, None, 'Ghaṭotkacha', '瓶首', 280, 319, MAHA, lst=LGE, x_en='son of Gupta (enwiki c. 280–319)', x_zh='笈多之子（英文维基约280—319年）', alt_en='Ghatotkacha', alt_zh='伽多铎迦遮')
R(GUP, 'R003569', 'Chandragupta I', '旃陀罗笈多一世', 319, 330, MAD, sp='', lst=LGE, x_en='accession and the Gupta era 319/320; Altekar 320–330; legacy end 335 corrected', x_zh='即位及笈多纪元319/320年；阿尔特卡尔320—330年；旧数据终年335年已更正')
R(GUP, 'R003570', 'Kācha', '迦遮', 330, 335, MAD, role='rival_claimant', lst=LGE, x_en='known from coins; either another name of Samudragupta or a rival claimant at Chandragupta I\'s death (Chhabra 325–330, Goyal 350–353); entered as a rival claimant', x_zh='见于钱币；或为沙摩陀罗笈多之别名，或为旃陀罗笈多一世死后之争位者（恰布拉325—330年，戈亚尔350—353年）；作争位者录入', alt_en='Kacha', alt_zh='迦遮笈多')
R(GUP, 'R003571', 'Samudragupta', '沙摩陀罗笈多', 330, 375, MAD, lst=LGE, x_en='Altekar 330–370; legacy start 335 corrected', x_zh='阿尔特卡尔330—370年；旧数据始年335年已更正')
R(GUP, 'R003572', 'Rāmagupta', '罗摩笈多', 375, 376, MAD, lst=LGE, x_en='known from coins and the Devīcandraguptam; Chhabra 370–374, Thaplyal 374–376', x_zh='见于钱币与《提毗旃陀罗笈多》；恰布拉370—374年，塔普利亚尔374—376年', alt_en='Ramagupta', alt_zh='罗摩笈多')
R(GUP, 'R003573', 'Chandragupta II', '旃陀罗笈多二世', 376, 415, MAD, lst=LGE, x_en='Vikramāditya; Altekar 375–412, Thaplyal 376–412; legacy 380–415 corrected', x_zh='超日王；阿尔特卡尔375—412年，塔普利亚尔376—412年；旧数据380—415年已更正', alt_en='Vikramaditya', alt_zh='超日王')
R(GUP, 'R003574', 'Kumāragupta I', '鸠摩罗笈多一世', 415, 455, MAD, lst=LGE, x_en='Thaplyal 415–455 (Altekar 416–450)', x_zh='塔普利亚尔415—455年（阿尔特卡尔416—450年）', alt_en='Kumaragupta I', alt_zh='鸠摩罗笈多一世')
R(GUP, 'R003575', 'Skandagupta', '塞建陀笈多', 455, 467, MAD, lst=LGE, x_en='', x_zh='')
R(GUP, 'R003576', 'Purugupta', '富楼笈多', 467, 473, MAD, lst=LGE, x_en='Altekar 468–470; kept to the accession of Kumāragupta II', x_zh='阿尔特卡尔468—470年；延至鸠摩罗笈多二世即位')
R(GUP, 'R003577', 'Kumāragupta II', '鸠摩罗笈多二世', 473, 476, MAD, lst=LGE, x_en='Kramāditya; Thaplyal 473–476', x_zh='迦罗摩迭多；塔普利亚尔473—476年')
R(GUP, 'R003578', 'Budhagupta', '佛陀笈多', 476, 496, MAD, lst=LGE, x_en='Altekar 475–496; legacy end 495', x_zh='阿尔特卡尔475—496年；旧数据终年495年')
R(GUP, None, 'Prakāśāditya', '光日', 496, 500, MAD, lst=LGE, x_en='known from coins (Altekar 496–500)', x_zh='见于钱币（阿尔特卡尔496—500年）', alt_en='Prakashaditya', alt_zh='钵罗迦舍迭多')
R(GUP, 'R003580', 'Vainyagupta', '胜军笈多', 500, 510, MAD, lst=LGE, x_en='Altekar 500–510; Gunaighar plate 507; legacy 507–507', x_zh='阿尔特卡尔500—510年；507年古奈加尔铜版；旧数据507—507年')
R(GUP, 'R003581', 'Bhānugupta', '婆奴笈多', 510, 518, MAD, lst=LGE, x_en='Altekar 510–518; the Eran pillar of 510; Willis takes him for a Later Gupta', x_zh='阿尔特卡尔510—518年；510年埃兰石柱；威利斯以为属后笈多', alt_en='Bhanugupta', alt_zh='婆奴笈多')
R(GUP, 'R003579', 'Narasiṃhagupta Bālāditya', '那罗僧诃笈多·幼日', 518, 532, MAD, lst=LGE, x_en='Altekar 518–532 (Narasiṃhagupta II); legacy 495–530 corrected', x_zh='阿尔特卡尔518—532年（那罗僧诃笈多二世）；旧数据495—530年已更正', alt_en='Narasimhagupta', alt_zh='那罗僧诃笈多')
R(GUP, 'R003582', 'Kumāragupta III', '鸠摩罗笈多三世', 532, 540, MAD, lst=LGE, x_en='Altekar 532–540', x_zh='阿尔特卡尔532—540年')
R(GUP, 'R003583', 'Viṣṇugupta', '毗湿奴笈多', 540, 550, MAD, lst=LGE, x_en='Candrāditya, the last recognised emperor; Damodarpur plate 542/543', x_zh='月日，最后公认之皇帝；542/543年达莫达尔布尔铜版', alt_en='Vishnugupta', alt_zh='毗湿奴笈多')

# Kadambas (enwiki "Kadamba dynasty", History)
LK = ('enwiki "Kadamba dynasty"', '英文维基“卡达姆巴王朝”')
R(KAD, 'R003706', 'Mayūraśarman', '摩由罗沙摩', 345, 365, MAHA, lst=LK, x_en='founder (Talagunda inscription); legacy end 370 corrected', x_zh='始祖（塔拉贡达铭文）；旧数据终年370年已更正', alt_en='Mayurasharma', alt_zh='摩由罗沙摩')
R(KAD, 'R003707', 'Kaṅgavarman', '康伽跋摩', 365, 390, MAHA, lst=LK, x_en='legacy 370–395 corrected', x_zh='旧数据370—395年已更正', alt_en='Kangavarma', alt_zh='康伽跋摩')
R(KAD, 'R003708', 'Bhagīratha', '婆耆罗陀', 390, 415, MAHA, lst=LK, x_en='came to power c. 390 (enwiki); end placed at Raghu\'s accession', x_zh='约390年即位（英文维基）；终年定于罗怙即位', alt_en='Bhageerath', alt_zh='婆吉罗陀')
R(KAD, 'R003709', 'Raghu', '罗怙', 415, 435, MAHA, lst=LK, x_en='died fighting the Pallavas c. 435', x_zh='约435年战死于对帕拉瓦之役')
R(KAD, 'R003710', 'Kākusthavarman', '迦俱私陀跋摩', 435, 455, MAHA, lst=LK, x_en='"ornament of the family" (Talagunda); legacy 430–450 corrected', x_zh='“家族之饰”（塔拉贡达）；旧数据430—450年已更正', alt_en='Kakusthavarma', alt_zh='迦俱悉跋摩')
R(KAD, 'R003712', 'Śāntivarman', '商底跋摩', 455, 460, MAHA, lst=LK, x_en='granted the southern part to his brother Kṛṣṇavarman I', x_zh='将南部分予其弟黑天跋摩一世', alt_en='Santivarma', alt_zh='商底跋摩')
R(KAD, 'R003713', 'Śivamandhātṛvarman', '湿婆曼陀跋摩', 460, 475, MAHA, lst=LK, x_en='brother of Śāntivarman, ruled from c. 460 for more than a decade', x_zh='商底跋摩之弟，约460年起在位十余年', alt_en='Shivamandhatruvarma', alt_zh='湿婆曼陀跋摩')
R(KAD, 'R003715', 'Mṛgeśavarman', '鹿主跋摩', 475, 485, MAHA, lst=LK, x_en='son of Śāntivarman; the Halasi plates; legacy end 490 corrected', x_zh='商底跋摩之子；哈拉西铜版；旧数据终年490年已更正', alt_en='Mrigeshavarma', alt_zh='鹿主跋摩')
R(KAD, 'R003717', 'Ravivarman', '日天跋摩', 485, 519, MAHA, lst=LK, x_en='Davanagere record of his last year (519); legacy 497–537 corrected', x_zh='其末年（519年）之达瓦纳盖雷铭文；旧数据497—537年已更正', alt_en='Ravivarma', alt_zh='日天跋摩')
R(KAD, 'R003719', 'Harivarman', '诃利跋摩', 519, 530, MAHA, lst=LK, x_en='killed by Kṛṣṇavarman II (Bannahalli plates); legacy 537–540 corrected', x_zh='为黑天跋摩二世所杀（班纳哈利铜版）；旧数据537—540年已更正', alt_en='Harivarma', alt_zh='诃利跋摩')
R(KAD, 'R003718', 'Kṛṣṇavarman II', '黑天跋摩二世', 530, 540, MAHA, lst=LK, x_en='of the Triparvata branch; reunited the kingdom c. 530 until the Chalukya conquest; legacy 516–540', x_zh='三山支系；约530年统一王国至遮娄其征服；旧数据516—540年', alt_en='Krishnavarma II', alt_zh='黑天跋摩二世')
for rid in ('R003711', 'R003714', 'R003716'):
    DEL(rid, 'king of the Triparvata branch (c. 455–530) under Banavasi and then Pallava suzerainty, not a ruler of the Kadamba kingdom (recorded i5_v3, S155)')

# Pallavas (enwiki "Pallava dynasty": Sastri chronology)
LP = ('enwiki "Pallava dynasty" (Nilakanta Sastri\'s chronology)', '英文维基“帕拉瓦王朝”（尼拉坎塔·萨斯特里年表）')
R(PAL, 'R003455', 'Simhavarman I', '僧诃跋摩一世', 275, 300, MAHA, lst=LP, x_en='first king in Sastri\'s list', x_zh='萨斯特里列表之首王')
R(PAL, None, 'Śivaskandavarman', '湿婆塞建陀跋摩', 283, '', MAHA, **FL, lst=LP, x_en='Hirahadagalli plates of his 8th year (283); the Mayidavolu and British Museum Prakrit plates; dharma-mahārājādhirāja; reign c. 275–300 in enwiki\'s text, beside Simhavarman I in Sastri\'s list', x_zh='其在位第8年（283年）之希拉哈达加利铜版；马伊达沃卢与大英博物馆俗语铜版；法王中之王；英文维基正文作约275—300年，与萨斯特里列表之僧诃跋摩一世并列', alt_en='Shivaskandavarman', alt_zh='湿婆塞建陀跋摩')
for rid, en, zh, s, e, xe, xz in [
        ('R003456', 'Viṣṇugopa I', '毗湿奴笈多一世', 350, 355, 'defeated by Samudragupta (Allahabad pillar)', '为沙摩陀罗笈多所败（阿拉哈巴德石柱）'),
        ('R003457', 'Kumāraviṣṇu I', '鸠摩罗毗湿奴一世', 350, 370, 'captured Kāñcī from the Cholas (Velurpalaiyam plates)', '自朱罗手中夺取建志（维卢尔帕拉亚姆铜版）'),
        ('R003458', 'Skandavarman II', '塞建陀跋摩二世', 370, 385, '', ''), ('R003459', 'Vīravarman', '毗罗跋摩', 385, 400, '', ''),
        ('R003460', 'Skandavarman III', '塞建陀跋摩三世', 400, 436, '', ''),
        ('R003461', 'Simhavarman II', '僧诃跋摩二世', 436, 460, 'recovered the north to the mouth of the Krishna', '收复北方至克里希纳河口'),
        ('R003462', 'Skandavarman IV', '塞建陀跋摩四世', 460, 480, '', ''), ('R003463', 'Nandivarman I', '难提跋摩一世', 480, 510, '', ''),
        ('R003464', 'Kumāraviṣṇu II', '鸠摩罗毗湿奴二世', 510, 530, '', ''), ('R003465', 'Buddhavarman', '佛陀跋摩', 530, 540, '', ''),
        ('R003466', 'Kumāraviṣṇu III', '鸠摩罗毗湿奴三世', 540, 550, '', ''), ('R003467', 'Simhavarman III', '僧诃跋摩三世', 550, 560, 'father of Simhaviṣṇu; 560–575 unaccounted in Sastri\'s list', '僧诃毗湿奴之父；萨斯特里列表560—575年无王'),
        ('R003468', 'Simhaviṣṇu', '僧诃毗湿奴', 575, 600, 'recaptured Kāñcī from the Kalabhras; Aiyangar 537–570', '自迦拉布拉手中收复建志；艾扬格537—570年'),
        ('R003469', 'Mahendravarman I', '摩诃因陀罗跋摩一世', 600, 630, 'author of the Mattavilāsa', '《醉戏》作者'),
        ('R003470', 'Narasimhavarman I', '那罗僧诃跋摩一世', 630, 668, 'Māmalla; took Vātāpi (642)', '大力士；攻取伐陀比（642年）'),
        ('R003471', 'Mahendravarman II', '摩诃因陀罗跋摩二世', 668, 672, '', ''), ('R003472', 'Paramesvaravarman I', '波罗迷湿伐罗跋摩一世', 670, 695, '', ''),
        ('R003473', 'Narasimhavarman II', '那罗僧诃跋摩二世', 695, 722, 'Rājasimha; builder of the Shore Temple and Kailāsanātha', '王狮；海岸神庙与凯拉萨纳特神庙之建造者'),
        ('R003474', 'Paramesvaravarman II', '波罗迷湿伐罗跋摩二世', 705, 710, 'as in both of enwiki\'s lists (705–710); his death ended the main line before 731', '依英文维基两份列表（705—710年）；其死后主系于731年前告终'),
        ('R003475', 'Nandivarman II', '难提跋摩二世', 731, 796, 'Pallavamalla, of the Kadava line, son of Hiraṇyavarman; Sastri 732–796', '帕拉瓦摩罗，卡陀婆系，金跋摩之子；萨斯特里732—796年'),
        ('R003476', 'Dantivarman', '檀提跋摩', 795, 846, 'submitted to Govinda III (c. 803); Aiyangar 775–825', '臣服牟尼陀三世（约803年）；艾扬格775—825年'),
        ('R003477', 'Nandivarman III', '难提跋摩三世', 846, 869, 'victor at Tellaru', '泰拉鲁之胜者'),
        ('R003478', 'Aparājitavarman', '阿波罗阇多跋摩', 880, 897, 'defeated and killed by Āditya I; Sastri 879–897, Aiyangar 882–896', '为阿迭多一世所败杀；萨斯特里879—897年，艾扬格882—896年')]:
    R(PAL, rid, en, zh, s, e, MAHA, lst=LP, x_en=xe, x_zh=xz)
R(PAL, None, 'Nṛpatuṅgavarman', '尼利波昙伽跋摩', 869, 880, MAHA, lst=LP, x_en='son of Nandivarman III; Aiyangar 869–882 (not in Sastri\'s list as tabulated)', x_zh='难提跋摩三世之子；艾扬格869—882年（未列于萨斯特里列表）', alt_en='Nripatungavarman', alt_zh='尼利波昙伽跋摩')

# Western Gangas (enwiki template "Western Ganga kings"; legacy rows checked: all match)
LW = ('enwiki "Western Ganga dynasty" (king list)', '英文维基“西恒伽王朝”（王表）')
WGR = [('R003742', 'Koṅgaṇivarman Mādhava', '康伽尼跋摩·摩德诃伐', 350, 370, 'founder at Kolar; Dadiga Mādhava in the infobox', '戈拉尔之始祖；信息框作达迪伽·摩德诃伐'),
       ('R003743', 'Mādhava I', '摩德诃伐一世', 370, 390, 'Adhava in the list', '王表作阿陀婆'), ('R003744', 'Harivarman', '诃利跋摩', 390, 410, 'moved the capital to Talakad', '迁都塔拉卡德'),
       ('R003745', 'Viṣṇugopa', '毗湿奴笈多', 410, 430, 'Vishmagoppa in the list', '王表作毗湿摩笈多'), ('R003746', 'Mādhava II', '摩德诃伐二世', 430, 469, '', ''),
       ('R003747', 'Avinīta', '阿毗尼多', 469, 529, '', ''), ('R003748', 'Durvinīta', '陀毗尼多', 529, 579, '', ''), ('R003749', 'Mushkara', '穆湿迦罗', 579, 604, '', ''),
       ('R003750', 'Polavīra', '波罗毗罗', 604, 629, '', ''), ('R003751', 'Śrīvikrama', '室利毗迦罗摩', 629, 654, '', ''), ('R003752', 'Bhūvikrama', '婆毗迦罗摩', 654, 679, '', ''),
       ('R003753', 'Śivamāra I', '湿婆摩罗一世', 679, 726, '', ''), ('R003754', 'Śrīpuruṣa', '室利补卢沙', 726, 788, 'ruled 62 years (Javali inscription); title Permanadi', '在位62年（贾瓦利铭文）；称佩尔马纳迪'),
       ('R003755', 'Śivamāra II', '湿婆摩罗二世', 788, 816, 'captured by Dhruva and again under Govinda III; died fighting the Rashtrakutas (816)', '为陀鲁婆所俘，牟尼陀三世时再被囚；816年战死于对罗湿陀罗拘陀之役'),
       ('R003756', 'Rācamalla I', '罗阇摩罗一世', 816, 843, '', ''), ('R003757', 'Ereganga Nītimārga I', '伊罗伽伽·尼底摩伽一世', 843, 870, '', ''),
       ('R003758', 'Rācamalla II', '罗阇摩罗二世', 870, 907, '', ''), ('R003759', 'Ereganga Nītimārga II', '伊罗伽伽·尼底摩伽二世', 907, 921, '', ''),
       ('R003760', 'Narasimha', '那罗僧诃', 921, 933, '', ''), ('R003761', 'Rācamalla III', '罗阇摩罗三世', 933, 938, '', ''),
       ('R003762', 'Butuga II', '布图伽二世', 938, 961, 'with Rashtrakuta help; fought at Takkolam', '借罗湿陀罗拘陀之助即位；参与塔科拉姆之战'),
       ('R003763', 'Marulaganga Nītimārga', '摩卢罗伽伽·尼底摩伽', 961, 963, '', ''), ('R003764', 'Mārasimha II Satyavākya', '摩罗僧诃二世·萨蒂亚瓦克亚', 963, 975, '', ''),
       ('R003765', 'Rācamalla IV Satyavākya', '罗阇摩罗四世·萨蒂亚瓦克亚', 975, 986, 'Cāvuṇḍarāya his minister', '遮文荼罗耶为其大臣'),
       ('R003766', 'Rācamalla V', '罗阇摩罗五世', 986, 999, 'Rakkasaganga', '罗刹恒伽')]
for rid, en, zh, s, e, xe, xz in WGR:
    alt = row(rid)['name_en']
    R(WGA, rid, en, zh, s, e, MAHA, lst=LW, x_en=xe, x_zh=xz, alt_en=alt if alt != en else '', alt_zh=row(rid)['name_zh'] if alt != en else '')
R(WGA, None, 'Nītimārga Permanadi', '尼底摩伽·佩尔马纳迪', 999, 1004, MAHA, lst=LW, x_en='last king in the list (999), until the Chola conquest of Talakad', x_zh='王表末王（999年），至朱罗攻取塔拉卡德', alt_en='Neetimarga Permanadi', alt_zh='尼底摩伽·佩尔马纳迪')

# Later Guptas (enwiki "Later Gupta dynasty", List of rulers)
LL = ('enwiki "Later Gupta dynasty"', '英文维基“后笈多王朝”')
DEL('R004361', 'Kṛṣṇagupta (c. 490–505) ruled as a feudatory of the imperial Guptas, before the polity\'s start (R1 a; nominal start, S155)')
DEL('R004362', 'Harṣagupta (c. 505–525) ruled as a feudatory of the imperial Guptas, before the polity\'s start (R1 a; nominal start, S155)')
if A4:
    DEL('R004363', 'Jīvitagupta I (c. 525–550) ruled before the polity\'s start under R1 a (S155 D4 a)')
else:
    R(LGU, 'R004363', 'Jīvitagupta I', '耆毗多笈多一世', 525, 550, MAHA, lst=LL, x_en='probably the first to claim independent status; campaigns towards the Himalaya and Bengal', x_zh='疑为首位自立者；征伐喜马拉雅与孟加拉方向', alt_en='Jivitagupta I', alt_zh='耆毗多笈多一世')
R(LGU, 'R004364', 'Kumāragupta', '鸠摩罗笈多', 550, 560, MAHA, lst=LL, x_en='defeated Īśānavarman (c. 554); died at Prayāga', x_zh='击败伊奢那跋摩（约554年）；殁于钵逻耶伽', alt_en='Kumaragupta', alt_zh='鸠摩罗笈多')
R(LGU, 'R004365', 'Dāmodaragupta', '达摩陀罗笈多', 560, 562, MAHA, lst=LL, x_en='fell fighting the Maukharis', x_zh='战死于对穆克里之役', alt_en='Damodaragupta', alt_zh='达摩陀罗笈多')
R(LGU, 'R004366', 'Mahāsenagupta', '摩诃犀那笈多', 562, 601, MAHA, lst=LL, x_en='withdrew to Malwa after Śarvavarman\'s invasion', x_zh='舍婆跋摩入侵后退守摩腊婆', alt_en='Mahasenagupta', alt_zh='摩诃犀那笈多')
R(LGU, 'R004367', 'Devagupta', '提婆笈多', 601, 606, MAHA, lst=LL, x_en='Devagupta I of Malwa, who killed Grahavarman and was killed by Rājyavardhana (606); legacy end 605', x_zh='摩腊婆之提婆笈多一世，杀诃梨跋摩后为罗阇伐弹那所杀（606年）；旧数据终年605年', alt_en='Devagupta I', alt_zh='提婆笈多一世')
R(LGU, 'R004368', 'Mādhavagupta', '摩陀婆笈多', 647 if A3 else 606, 655, MAHA, lst=LL,
  x_en=('enwiki c. 601–655; Harsha\'s companion and vassal; counted from his renewed independence after Harsha\'s death (dependency gap 606–647, S155 D3 a)' if A3 else 'enwiki c. 601–655; Harsha\'s companion and vassal (S155 D3 b)'),
  x_zh=('英文维基约601—655年；戒日王之侍从与附庸；自戒日王死后重新独立起计（依附中断606—647年，S155 D3 a）' if A3 else '英文维基约601—655年；戒日王之侍从与附庸（S155 D3 b）'), alt_en='Madhavagupta', alt_zh='摩陀婆笈多')
R(LGU, 'R004369', 'Ādityasena', '阿迭多犀那', 655, 680, MAD, lst=LL, x_en='first of the line with imperial titles (Mandar hill inscription); legacy title maharaja corrected', x_zh='该系首位称帝号者（曼达尔山铭文）；旧数据称号大王已更正', alt_en='Adityasena', alt_zh='阿迭多犀那')
R(LGU, 'R004370', 'Devagupta II', '提婆笈多二世', 680, 700, MAD, lst=LL, x_en='Yijing\'s "king of Eastern India"; defeated by the Chalukyas c. 696', x_zh='义净所称“东印度王”；约696年败于遮娄其')
R(LGU, None, 'Viṣṇugupta', '毗湿奴笈多', 700, '', MAD, ep='unknown', lst=LL, x_en='Buxar inscription; came to the throne c. 700', x_zh='布克萨尔铭文；约700年即位', alt_en='Vishnugupta', alt_zh='毗湿奴笈多')
R(LGU, None, 'Jīvitagupta II', '耆毗多笈多二世', '', 750, MAD, sp='unknown', lst=LL, x_en='Deo-Baranark inscription; defeated by Yaśovarman of Kannauj c. 750 (Gauḍavaho)', x_zh='德奥—巴拉纳尔克铭文；约750年为曲女城之耶输跋摩所败（《高达之死》）', alt_en='Jivitagupta II', alt_zh='耆毗多笈多二世')

# Pushyabhutis (enwiki "Pushyabhuti dynasty", Rulers table)
LB = ('enwiki "Pushyabhuti dynasty"', '英文维基“普西亚布蒂王朝”')
DEL('R004411', 'Puṣyabhūti is a legendary founder known only from the Harṣacarita, not in the dynasty\'s inscriptions (I4, v1.16; traditional start in the span note, S155)')
if A4:
    for rid in ('R004412', 'R004413', 'R004414'):
        DEL(rid, 'early Vardhana king styled mahārāja, before the polity\'s start under R1 a (nominal start in the span note, S155 D4 a)')
else:
    R(PUS, 'R004412', 'Naravardhana', '那罗伐弹那', 500, 525, MAHA, lst=LB, x_en='first king in the dynasty\'s seals', x_zh='该朝印章所载首王', alt_en='Nara Vardhana', alt_zh='那罗跋弹那')
    R(PUS, 'R004413', 'Rājyavardhana I', '罗阇伐弹那一世', 525, 555, MAHA, lst=LB, x_en='legacy 545–565 corrected', x_zh='旧数据545—565年已更正', alt_en='Rajya Vardhana I', alt_zh='罗阇跋弹那一世')
    R(PUS, 'R004414', 'Ādityavardhana', '阿迭多伐弹那', 555, 580, MAHA, lst=LB, x_en='married Mahāsenagupta\'s sister; legacy 565–585 corrected', x_zh='娶摩诃犀那笈多之妹；旧数据565—585年已更正', alt_en='Aditya Vardhana', alt_zh='阿迭多跋弹那')
R(PUS, 'R004415', 'Prabhākaravardhana', '钵罗羯罗伐弹那', 580, 605, MAD, lst=LB, x_en='first of the line with the sovereign title; legacy start 585 corrected', x_zh='该系首位称至尊之号者；旧数据始年585年已更正', alt_en='Prabhakara Vardhana', alt_zh='钵罗婆迦罗跋弹那')
R(PUS, 'R004416', 'Rājyavardhana II', '罗阇伐弹那二世', 605, 606, MAD, lst=LB, x_en='killed by the Gauḍa king Śaśāṅka', x_zh='为高达王设赏迦所杀', alt_en='Rajya Vardhana II', alt_zh='罗阇跋弹那二世')
R(PUS, 'R004417', 'Harṣavardhana', '戒日王', 606, 647, MAD, ep='', lst=LB, x_en='Harsha; crowned 606, capital Kanyakubja; died without an heir', x_zh='曷利沙伐弹那；606年加冕，都曲女城；无嗣而终', alt_en='Harsha', alt_zh='曷利沙伐弹那')

# Adds
LI = ('enwiki "Andhra Ikshvaku" (K. Krishna Murthy\'s dates; Upinder Singh\'s in the notes)', '英文维基“安得拉甘蔗王朝”（克里希纳·穆尔蒂年代；乌平德·辛格年代见注）')
R(IKS, None, 'Vāsiṣṭhīputra Cāṃtamūla', '婆私吒子·詹多牟罗', 225, 250, MAHA, lst=LI, x_en='founder; Rentala (year 5) and Kesanapalli (year 13) inscriptions; aśvamedha coins; Krishna Murthy 227–250, Singh 210–250', x_zh='始祖；伦塔拉（第5年）与凯萨纳帕利（第13年）铭文；马祭钱币；克里希纳·穆尔蒂227—250年，辛格210—250年', alt_en='Chamtamula', alt_zh='詹多牟罗')
R(IKS, None, 'Māṭharīputra Vīrapuruṣadatta', '摩陀利子·毗罗补卢沙达多', 250, 274, MAHA, lst=LI, x_en='at least 24 regnal years; married the daughter of the ruler of Ujjain', x_zh='在位至少24年；娶邬阇衍那统治者之女', alt_en='Virapurushadatta', alt_zh='毗罗补卢沙达多')
R(IKS, None, 'Vāsiṣṭhīputra Ehuvala Cāṃtamūla', '婆私吒子·埃胡瓦拉·詹多牟罗', 274, 300, MAHA, lst=LI, x_en='inscriptions of years 2–24; the Patagandigudem copper plate; Krishna Murthy 274–297/300', x_zh='第2—24年之铭文；帕塔甘迪古德姆铜版；克里希纳·穆尔蒂274—297/300年', alt_en='Ehuvala Chamtamula', alt_zh='埃胡瓦拉·詹多牟罗')
R(IKS, None, 'Vāsiṣṭhīputra Rudrapuruṣadatta', '婆私吒子·鲁陀罗补卢沙达多', 300, 325, MAHA, lst=LI, x_en='Gurazala (year 4) and Nagarjunakonda (year 11) inscriptions; Krishna Murthy 297–309, Singh 300–325', x_zh='古拉扎拉（第4年）与龙树山（第11年）铭文；克里希纳·穆尔蒂297—309年，辛格300—325年', alt_en='Rudrapurushadatta', alt_zh='鲁陀罗补卢沙达多')
LSa = ('enwiki "Salankayana dynasty" (order and dates unsettled)', '英文维基“沙兰迦耶那王朝”（次序与年代未定）')
R(SAL, None, 'Devavarman', '提婆跋摩', 300, '', MAHA, ep='unknown', lst=LSa, x_en='Prakrit grant from Veṅgī', x_zh='文耆之俗语赐地', alt_en='Devavarma', alt_zh='提婆跋摩')
R(SAL, None, 'Hastivarman', '象跋摩', 350, '', MAHA, **FL, lst=LSa, x_en='Hastivarman of Veṅgī captured and released by Samudragupta (Allahabad pillar); the Penugonda grant (Hatthivamma)', x_zh='文耆之象跋摩为沙摩陀罗笈多所俘而复释（阿拉哈巴德石柱）；佩努贡达赐地（哈提万摩）', alt_en='Hastiverma', alt_zh='诃悉底跋摩')
R(SAL, None, 'Nandivarman', '难提跋摩', 375, '', MAHA, ep='unknown', lst=LSa, x_en='', x_zh='', alt_en='Nandi Verma', alt_zh='难提跋摩')
R(SAL, None, 'Vijayadevavarman', '胜天跋摩', 400, '', MAHA, ep='unknown', lst=LSa, x_en='', x_zh='', alt_en='Vijayadeva Verma', alt_zh='毗阇耶提婆跋摩')
R(SAL, None, 'Vijayanandivarman', '胜喜跋摩', '', 440, MAHA, sp='unknown', lst=LSa, x_en='last king named; displaced by the Vishnukundinas', x_zh='已知末王；为毗湿奴昆迪纳所取代', alt_en='Vijayanandi Verma', alt_zh='毗阇耶难提跋摩')
LVi = ('enwiki "Vishnukundina dynasty"', '英文维基“毗湿奴昆迪纳王朝”')
for en, zh, s, e, xe, xz, ae in [
        ('Madhava Varma I', '摩陀婆跋摩一世', 420, 440, 'founder of the Vishnukundina power (enwiki c. 420–455, overlapping his successor)', '毗湿奴昆迪纳势力之奠基者（英文维基约420—455年，与其后继者重叠）', ''),
        ('Madhava Varma II', '摩陀婆跋摩二世', 440, 460, 'the most powerful king: conquests of the Ānanda-gotrika lands and Veṅgī; married a Vākāṭaka princess; 460–508 not covered in enwiki', '最强之王：征服阿难陀氏之地与文耆；娶伐迦陀迦公主；英文维基未涵盖460—508年', ''),
        ('Vikramendra Varma I', '超日因陀罗跋摩一世', 508, 528, '', '', ''), ('Indra Bhattaraka Varma', '因陀罗·跋吒罗迦跋摩', 528, 555, 'fell fighting the Kalinga subordinate Indravarman', '战死于对羯陵伽藩属因陀罗跋摩之役', ''),
        ('Vikramendra Varma II', '超日因陀罗跋摩二世', 555, 569, 'moved the capital to Denduluru', '迁都登杜卢鲁', ''), ('Govinda Varma II', '牛主跋摩二世', 569, 573, '', '', ''),
        ('Janashraya Madhava Varma IV', '阇那室罗耶·摩陀婆跋摩四世', 573, 621, 'fell fighting the Chalukyas in his 48th year', '于其在位第48年战死于对遮娄其之役', 'Madhava Varma IV'),
        ('Manchana Bhattaraka', '曼查那·跋吒罗迦', 621, 624, 'probably expelled by the Chalukyas', '疑为遮娄其所逐', '')]:
    R(VIS, None, en, zh, s, e, MAHA, lst=LVi, x_en=xe, x_zh=xz, alt_en=ae, alt_zh='摩陀婆跋摩四世' if ae else '')
LA = ('enwiki "Abhira dynasty"', '英文维基“阿毗罗王朝”')
R(ABH, None, 'Īśvarasena', '伊湿伐罗犀那', 249, '', RAJA, ep='unknown', lst=LA, x_en='son of Śivadatta and Māṭharī; Nasik cave inscription of his 9th year; coins of his years 1–2; epoch of the Kalachuri–Chedi era (249)', x_zh='湿婆达多与摩陀利之子；其在位第9年之纳西克石窟铭文；在位第1—2年之钱币；迦罗朱利—车底纪元之元年（249年）', alt_en='Ishvarasena', alt_zh='伊湿伐罗犀那')
R(ABH, None, 'Vasusena', '婆苏犀那', 278, '', RAJA, **FL, lst=LA, x_en='Vāsiṣṭhīputra Vasusena; inscription of his 30th year at Nagarjunakonda (dated 278 in enwiki "Chutu dynasty"); the last sovereign Abhira king', x_zh='婆私吒子·婆苏犀那；龙树山其在位第30年之铭文（英文维基“楚图王朝”定为278年）；最后一位有主权之阿毗罗王', alt_en='Vasushena', alt_zh='婆苏犀那')
LT = ('enwiki "Traikutaka dynasty" (years on the Kalachuri-era reading)', '英文维基“三峰王朝”（年代依迦罗朱利纪元解读）')
R(TRA, None, 'Indradatta', '因陀罗达多', 415, 440, MAHA, lst=LT, x_en='known only from the coins of his son', x_zh='仅见于其子之钱币')
R(TRA, None, 'Dahrasena', '达诃罗犀那', 455, '', MAHA, **FL, lst=LT, x_en='Pardi plates of year 207 (456 in the Kalachuri era); performed the aśvamedha', x_zh='207年（迦罗朱利纪元456年）之帕尔迪铜版；行马祭', alt_en='Dharasena', alt_zh='陀罗犀那')
R(TRA, None, 'Vyāghrasena', '毗耶伽罗犀那', 480, '', MAHA, **FL, lst=LT, x_en='Surat plates of year 241 (490 in the Kalachuri era)', x_zh='241年（迦罗朱利纪元490年）之苏拉特铜版', alt_en='Vyaghrasena', alt_zh='毗耶伽罗犀那')
R(TRA, None, 'Madhyamasena', '中犀那', 504, '', MAHA, **FL, lst=LT, x_en='his kingdom invaded by Harishena', x_zh='其国为诃梨犀那所侵')
R(TRA, None, 'Vikramasena', '超日犀那', 533, '', MAHA, **FL, lst=LT, x_en='last known king', x_zh='已知末王')
LAu = ('enwiki "Second Aulikara dynasty"', '英文维基“第二奥利卡拉王朝”')
R(AUL, None, 'Prakāśadharman', '光法', 515, '', RAJA, **FL, lst=LAu, x_en='adhirāja; Risthal inscription (515–516) records his victory over Toramāṇa; possibly the Ādityavardhana of the Chhoti Sadri record (Agarwal)', x_zh='上王；里斯塔尔铭文（515—516年）载其胜头罗曼；或即乔蒂萨德里铭文之阿迭多伐弹那（阿加瓦尔）', alt_en='Prakashadharma', alt_zh='钵罗迦舍达磨')
R(AUL, None, 'Yaśodharman', '耶输达曼', 528, '', MAD, **FL, lst=LAu, x_en='Viṣṇuvardhana; victory over Mihirakula (c. 528); rājādhirāja and parameśvara; Mandsaur inscription of 532', x_zh='毗湿奴伐弹那；胜摩酰逻矩罗（约528年）；王中之王、至尊主；532年曼德索尔铭文', alt_en='Yashodharman', alt_zh='耶输陀曼')
LM = ('enwiki "Maukharis of Kannauj"', '英文维基“曲女城穆克里王朝”')
R(MAU, None, 'Īśānavarman', '伊奢那跋摩', 550, 574, MAD, lst=LM, x_en='first of the line with the title mahārājādhirāja; Haraha inscription (554)', x_zh='该系首位称王中之王者；哈拉哈铭文（554年）', alt_en='Ishanavarman', alt_zh='伊奢那跋摩')
R(MAU, None, 'Śarvavarman', '舍婆跋摩', 574, 586, MAD, lst=LM, x_en='invaded Magadha', x_zh='入侵摩揭陀', alt_en='Sharvavarman', alt_zh='舍婆跋摩')
R(MAU, None, 'Avantivarman', '阿槃底跋摩', 586, 600, MAD, lst=LM, x_en='dates between his predecessor and his son', x_zh='年代介于其父与其子之间', alt_en='Avanti-Varman', alt_zh='阿槃底跋摩')
R(MAU, None, 'Grahavarman', '诃梨跋摩', 600, 606, MAD, lst=LM, x_en='married Rājyaśrī; killed by Devagupta of Malwa (enwiki c. 600–605)', x_zh='娶罗阇室利；为摩腊婆之提婆笈多所杀（英文维基约600—605年）', alt_en='Graha-Varman', alt_zh='揭罗诃跋摩')
if A5:
    LC = ('enwiki "Chutu dynasty"', '英文维基“楚图王朝”')
    R(CHU, None, 'Sivalananda Sātakarṇi', '湿婆罗难陀·娑多迦尼', 278, '', RAJA, **FL, lst=LC, x_en='attested by the 278 inscription of the Abhira Vasusena at Nagarjunakonda', x_zh='见于龙树山278年阿毗罗王婆苏犀那之铭文', alt_en='Vishnurudra Sivalananda Satakarni', alt_zh='毗湿奴鲁陀罗·湿婆罗难陀·娑多迦尼')
    R(CHU, None, 'Hāritīputra Śivaskandavarman', '诃利帝子·湿婆塞建陀跋摩', '', 345, RAJA, sp='unknown', lst=LC, x_en='"lord of Vaijayantī", ruler of Banavasi before the Kadambas (Kadamba inscription on the Malavalli pillar)', x_zh='“毗阇延蒂之主”，卡达姆巴之前巴纳瓦西之统治者（马拉瓦利石柱上之卡达姆巴铭文）', alt_en='Shivaskandavarman', alt_zh='湿婆塞建陀跋摩')

# ------------------------------------------------------------------ 6. attributes (§7): legacy undated rows replaced by dated rows (split at gaps, V8/V10)
for pid in LEGACY7:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source=W)
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W):
    first = True
    for sp_ in d.spans(pid):
        a, b = max(int(s), int(sp_['start'])), min(int(e), int(sp_['end']))
        if a > b:
            continue
        kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision='circa', end_precision='circa').items() if v}
        d.add_attribute(pid, attr, val, role, start=a, end=b, is_primary=primary if first else 'false', source=src, **kw)   # V8: one primary row
        first = False
def span_all(pid):
    sp_ = d.spans(pid)
    return int(sp_[0]['start']), int(sp_[-1]['end'])
ABS = 'gov.mon.absolute'
HIN, BRA, BUD, JAI = 'rel.hinduism', 'rel.brahmanism', 'rel.buddhism', 'rel.jainism'
SKT, MPK, KAN, TAM = 'lang.sanskrit', 'lang.maharashtri_prakrit', 'lang.kannada', 'lang.tamil'
IA, KND, TML, TEL = 'eth.indo_aryan', 'eth.kannadiga', 'eth.tamil', 'eth.telugu'
def basic(pid, gnote, seats, rels, langs, eth, enote=('', ''), ecert='probable'):
    s0, e0 = span_all(pid)
    att(pid, 'government_type', ABS, '', s0, e0, nen=gnote[0], nzh=gnote[1])
    for i, (seat, a, b, nen, nzh, prim) in enumerate(seats):
        att(pid, 'capital', seat, 'seat', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert='disputed')
    for i, (val, a, b, nen, nzh, cert) in enumerate(rels):
        att(pid, 'religion', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    for i, (val, a, b, prim, nen, nzh, cert) in enumerate(langs):
        att(pid, 'language', val, 'official', a if a is not None else s0, b if b is not None else e0, 'true' if i == 0 else 'false', nen, nzh, cert=cert)
    att(pid, 'ethnic_group', eth, 'ruling', s0, e0, nen=enote[0], nzh=enote[1], cert=ecert)
MON = ('Hereditary kings', '世袭国王')
IMP = ('Hereditary emperors (mahārājādhirāja) over provinces and tributary kings', '统辖诸省与纳贡诸王之世袭皇帝（王中之王）')
basic(VAK, MON, [('place.nandivardhana', None, 420, 'Nandivardhana near Ramtek', '拉姆泰克附近之难提伐弹那', 'true'),
                 ('place.pravarapura', 420, None, 'Pravarapura, founded by Pravarasena II (from his reign)', '钵罗婆罗犀那二世所建之钵罗婆罗补罗（自其在位时起）', 'true')],
      [(HIN, None, None, 'Vedic sacrifices and Śaiva royal religion; Vaishnava under Prabhāvatīguptā and Pṛithivīṣeṇa II', '吠陀祭祀与湿婆派王家宗教；波罗婆蒂笈多与波栗湿缚犀那二世时奉毗湿奴派', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit grants', '梵语赐地文书', 'probable'), (MPK, None, None, 'false', 'Maharashtri Prakrit court literature (Setubandha) and early grants', '摩诃剌陀俗语宫廷文学（《架桥记》）与早期文书', 'disputed')], IA,
      ('Brahmin house of the Deccan (Viṣṇuvṛddha gotra)', '德干之婆罗门王族（毗湿奴增长氏）'), 'disputed')
if A1:
    basic(VAT, MON, [('place.vatsagulma', None, None, 'Vatsagulma (Washim)', '跋沙古拉姆（瓦希姆）', 'true')],
          [(HIN, None, None, 'Brahmanical royal religion, with Buddhist patronage by ministers and feudatories (Ajanta)', '婆罗门教王家宗教，大臣与藩属护持佛教（阿旃陀）', 'probable')],
          [(SKT, None, None, 'true', 'Sanskrit genealogies and the Ajanta inscriptions', '梵语世系与阿旃陀铭文', 'probable'), (MPK, None, None, 'false', 'Prakrit formal parts of the Washim plates', '瓦希姆铜版之俗语正文', 'disputed')], IA,
          ('Brahmin house of the Deccan', '德干之婆罗门王族'), 'disputed')
basic(GUP, IMP, [('place.pataliputra', None, None, 'Pāṭaliputra', '华氏城', 'true'), ('place.ujjayini', 400, 467, 'Ujjayinī, the western centre after the conquest of the Satraps', '邬阇衍那，征服总督后之西部中心', 'false')],
      [(HIN, None, None, 'Vaishnava royal religion (parama-bhāgavata) with patronage of Buddhism (Nālandā) and Jainism', '毗湿奴派王家宗教（至尊薄伽梵信徒），并护持佛教（那烂陀）与耆那教', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit, the language of inscriptions, coinage and court literature', '梵语，铭文、钱币与宫廷文学之语言', 'probable')], IA)
basic(KAD, MON, [('place.vaijayantipura', None, None, 'Vaijayantī (Banavasi)', '毗阇延蒂（巴纳瓦西）', 'true')],
      [(HIN, None, None, 'Brahmanical royal religion (the founder a Brahmin), with Jain and Buddhist grants', '婆罗门教王家宗教（始祖为婆罗门），并有耆那与佛教赐地', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit grants and prashastis', '梵语赐地与颂文', 'probable'), (KAN, None, None, 'false', 'Kannada in administration (Halmidi inscription)', '卡纳达语用于行政（哈尔米迪铭文）', 'probable')], KND)
basic(PAL, MON, [('place.kanchipuram', None, None, 'Kāñcī (Kanchipuram)', '建志（甘吉布勒姆）', 'true')],
      [(HIN, None, None, 'Vedic sacrifices; Śaiva and Vaishnava temple patronage', '吠陀祭祀；护持湿婆派与毗湿奴派神庙', 'probable')],
      [(MPK, None, 350, 'true', 'Prakrit charters of the early Pallavas', '早期帕拉瓦之俗语铜版', 'disputed'), (SKT, 350, None, 'true', 'Sanskrit charters and prashastis', '梵语铜版与颂文', 'probable'),
       (TAM, 575, None, 'false', 'Tamil in the bilingual grants and inscriptions', '双语赐地与铭文中之泰米尔语', 'probable')], IA,
      ('Origin disputed (Satavahana feudatories of the Andhra country, Bhāradvāja gotra; or of Tondaimandalam)', '起源有争议（安得拉地区之百乘王朝藩属，婆罗堕阇氏；或出自东代曼达拉姆）'), 'disputed')
basic(WGA, MON, [('place.kolar', None, 390, 'Kolar', '戈拉尔', 'true'), ('place.talakad', 390, None, 'Talakad on the Kaveri', '高韦里河畔之塔拉卡德', 'true')],
      [(JAI, None, None, 'Jain patronage (Shravanabelagola, Kambadahalli) beside Brahmanical gifts', '护持耆那教（施拉瓦纳贝拉戈拉、坎巴达哈利），并有婆罗门教施舍', 'probable')],
      [(KAN, None, None, 'true', 'Kannada inscriptions and literature', '卡纳达语铭文与文学', 'probable'), (SKT, None, None, 'false', 'Sanskrit grants and works', '梵语赐地与著作', 'probable')], KND)
basic(LGU, MON, [('place.pataliputra', None, None, 'Magadha (seat not fixed; Pāṭaliputra in later references)', '摩揭陀（驻地未定；后世记载作华氏城）', 'true')],
      [(HIN, None, None, 'Vaishnava and Śaiva royal religion; Nālandā in the kingdom', '毗湿奴派与湿婆派王家宗教；那烂陀在境内', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit inscriptions (Aphsad, Deo-Baranark)', '梵语铭文（阿普萨德、德奥—巴拉纳尔克）', 'probable')], IA)
basic(PUS, MON if not A4 else IMP, [('place.sthanvishvara', None, 606, 'Sthāṇvīśvara (Thanesar)', '萨他泥湿伐罗（塔内瑟尔）', 'true'), ('place.kanyakubja', 606, None, 'Kanyakubja, Harsha\'s capital', '曲女城，戒日王之都', 'true')],
      [(HIN, None, None, 'Śaiva and solar royal religion; Harsha\'s patronage of Buddhism (Nālandā, the Kanauj assembly)', '湿婆派与太阳神王家宗教；戒日王护持佛教（那烂陀、曲女城大会）', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit court literature and inscriptions', '梵语宫廷文学与铭文', 'probable')], IA)
basic(IKS, MON, [('place.vijayapuri', None, None, 'Vijayapurī (Nagarjunakonda)', '维阇耶补利（龙树山）', 'true')],
      [(HIN, None, None, 'Vedic sacrifices of the kings; Buddhism patronised by the royal women', '诸王之吠陀祭祀；王室女性护持佛教', 'probable')],
      [(MPK, None, None, 'true', 'Prakrit inscriptions (Sanskrit from Ehuvala Cāṃtamūla on)', '俗语铭文（埃胡瓦拉·詹多牟罗起有梵语）', 'disputed')], TEL, ('Andhra kings ("Śrīparvatīya Andhras" of the Purāṇas)', '安得拉诸王（往世书之“吉祥山安得拉”）'), 'disputed')
basic(SAL, MON, [('place.vengi', None, None, 'Veṅgī (Pedavegi)', '文耆（佩达韦吉）', 'true')],
      [(HIN, None, None, 'Śaiva (Citrarathasvāmin) royal religion; one grant to a Buddhist vihāra', '湿婆派（质多罗陀主）王家宗教；一件赐予佛寺之文书', 'probable')],
      [(MPK, None, 375, 'true', 'Prakrit grants with Sanskrit portions', '夹梵语之俗语赐地', 'disputed'), (SKT, 375, None, 'true', 'Sanskrit grants', '梵语赐地', 'probable')], TEL, ('Andhra kings', '安得拉诸王'), 'disputed')
basic(VIS, MON, [('place.vengi', None, 555, 'Veṅgī country (Indrapālanagara, Amarapura and Bezwada in turn)', '文耆一带（先后为因陀罗波罗城、阿摩罗补罗与贝兹瓦达）', 'true')],
      [(HIN, None, None, 'Vedic sacrifices (aśvamedha, rājasūya) and Śaiva royal religion', '吠陀祭祀（马祭、王祭）与湿婆派王家宗教', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit copper plates', '梵语铜版', 'probable')], TEL, ('Andhra kings', '安得拉诸王'), 'disputed')
basic(ABH, MON, [('place.nasika', None, None, 'Nāsika (Nashik)', '那西迦（纳西克）', 'true')],
      [(HIN, None, None, 'Brahmanical royal religion; Buddhist cave endowments by guilds', '婆罗门教王家宗教；行会之佛窟供养', 'disputed')],
      [(SKT, None, None, 'true', 'Sanskrit Nasik inscription of Īśvarasena', '伊湿伐罗犀那之梵语纳西克铭文', 'probable')], IA, ('Ābhīra pastoral people', '阿毗罗游牧民'), 'probable')
basic(TRA, MON, [], [(HIN, None, None, 'Vaishnava royal religion; Dahrasena\'s aśvamedha', '毗湿奴派王家宗教；达诃罗犀那之马祭', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit copper plates', '梵语铜版', 'probable')], IA)
basic(AUL, MON, [('place.dashapura', None, None, 'Daśapura (Mandsaur)', '十城（曼德索尔）', 'true')],
      [(HIN, None, None, 'Śaiva royal religion (Yaśodharman\'s pillars invoke Śiva)', '湿婆派王家宗教（耶输达曼石柱祈请湿婆）', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit inscriptions dated in the Mālava era', '以摩腊婆纪元纪年之梵语铭文', 'probable')], IA)
basic(MAU, MON, [('place.kanyakubja', None, None, 'Kanyakubja (Kannauj)', '曲女城（卡瑙季）', 'true')],
      [(HIN, None, None, 'Śaiva and Vedic royal religion', '湿婆派与吠陀王家宗教', 'probable')],
      [(SKT, None, None, 'true', 'Sanskrit inscriptions (Haraha)', '梵语铭文（哈拉哈）', 'probable')], IA)
if A5:
    basic(CHU, MON, [('place.vaijayantipura', None, None, 'Vanavāsa (Banavasi)', '婆那婆私（巴纳瓦西）', 'true')],
          [(HIN, None, None, 'Brahmanical grants (Malavalli) beside Buddhist symbols on the coins', '婆罗门教赐地（马拉瓦利），钱币上亦有佛教符号', 'disputed')],
          [(MPK, None, None, 'true', 'Prakrit inscriptions', '俗语铭文', 'disputed')], KND, ('Satavahana feudatories of Kuntala', '古腊拉之百乘王朝藩属'), 'disputed')

# ------------------------------------------------------------------ 7–8. measures and grades of the adds (one row per phase)
KG = le('C', 'hereditary kings with royal grants.', '有王家赐地之世袭国王。')
NOC = le('C', 'no campaigns of note recorded.', '无重要征战之记载。')
ADDSPEC = {}
if A1:
    ADDSPEC[VAT] = [(J(150, 400, 'the Vatsagulma kingdom between the Sahyadri and the Godavari', '萨希亚德里山与哥达瓦里河间之跋沙古拉姆王国', 2.5),
                     CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Vindhyasena\'s victory over Kuntala.', '频陀耶犀那胜古腊拉。'), g('B', 'Sarvasena\'s Prakrit Harivijaya; the Washim plates.', '萨婆犀那之俗语《诃利胜利》；瓦希姆铜版。'), T_LE, KG, ORD)),
                    (G(671, 485, '476–489 CE (whole Vākāṭaka realm)', 8.5),
                     CC(g('B', 'Rich patronage of Buddhist caves by ministers and feudatories.', '大臣与藩属对佛窟之丰厚供养。'), g('A', 'Harishena\'s conquests from Avanti to Kalinga and Kuntala.', '诃梨犀那自阿槃提至羯陵伽与古腊拉之征服。'),
                        g('A', 'The Ajanta caves XVI, XVII and XIX: painting and sculpture of the first rank.', '阿旃陀第16、17、19窟：一流之绘画与雕塑。'), g('B', 'Rock-cut viharas and chaityas at Ajanta.', '阿旃陀之石凿僧院与支提。'),
                        g('B', 'Ministers (Varāhadeva) ruling a large realm.', '大臣（婆罗诃提婆）治理广大疆域。'), ORD))]
ADDSPEC[IKS] = [(J(60, 280, 'the lower Krishna valley (Guntur, Nalgonda and Krishna districts)', '下克里希纳河谷（贡土尔、纳尔贡达与克里希纳诸县）', 1.8),
                 CC(g('B', 'Prosperous Krishna valley with Roman trade links and coinage.', '繁荣之克里希纳河谷，有罗马贸易联系与钱币。'), NOC,
                    g('A', 'Nagarjunakonda\'s Buddhist art and monasteries and the Hindu temples of Vijayapurī.', '龙树山之佛教艺术与僧院及维阇耶补利之印度教神庙。'), g('B', 'Planned city, stadium and the first copper-plate charter.', '规划之城市、竞技场与首件铜版文书。'), KG, ORD))]
ADDSPEC[SAL] = [(J(32, 380, 'the Krishna–Godavari doab round Veṅgī', '文耆周围之克里希纳河与哥达瓦里河间地', 1.05),
                 CC(le('C', 'agrarian doab kingdom.', '河间地农业王国。'), le('C', 'submitted to Samudragupta.', '臣服沙摩陀罗笈多。'), le('C', 'grants to temples and Brahmins.', '赐予神庙与婆罗门之文书。'), T_LE, KG, ORD))]
ADDSPEC[VIS] = [(J(150, 470, 'coastal Andhra and Telangana under Mādhava Varma II', '摩陀婆跋摩二世治下之沿海安得拉与特伦甘纳', 4.0),
                 CC(le('C', 'agrarian kingdom.', '农业王国。'), g('B', 'Mādhava Varma II\'s conquests of Veṅgī and the Ānanda-gotrika lands.', '摩陀婆跋摩二世征服文耆与阿难陀氏之地。'),
                    g('B', 'Vedic sacrifices; rock-cut caves at Undavalli and Bhairavakonda.', '吠陀祭祀；温达瓦利与拜拉瓦孔达之石凿洞窟。'), T_LE, KG, ORD)),
                (J(130, 590, 'the Veṅgī country and coastal Kalinga', '文耆一带与沿海羯陵伽', 3.6),
                 CC(le('C', 'agrarian kingdom.', '农业王国。'), g('C', 'Repulsed the Pallavas; lost to the Chalukyas.', '击退帕拉瓦；终败于遮娄其。'), le('C', 'temple grants.', '神庙赐地。'), T_LE, KG, ORD))]
ADDSPEC[ABH] = [(J(160, 270, 'Nāsika, Aparānta, Lāṭa and Khandesh', '那西迦、阿波兰多、罗吒与坎德什', 4.2),
                 CC(g('B', 'Guilds receiving large endowments (Nasik inscriptions).', '接受大笔供养之行会（纳西克铭文）。'), le('C', 'succeeded the Satavahanas in the western Deccan.', '于西德干继百乘王朝。'),
                    g('C', 'Sanskrit inscription; an era later widely used.', '梵语铭文；其纪元后世广泛使用。'), T_LE, KG, ORD))]
ADDSPEC[TRA] = [(J(38, 470, 'northern Konkan, Aparānta and southern Gujarat', '北康坎、阿波兰多与南古吉拉特', 1.05),
                 CC(g('C', 'Silver coinage on the Western Satrap model; coastal trade.', '仿西萨特拉普之银币；沿海贸易。'), le('C', 'attacked by the Vākāṭakas.', '为伐迦陀迦所攻。'), le('C', 'Vaishnava grants; aśvamedha.', '毗湿奴派赐地；马祭。'), T_LE, KG, ORD))]
ADDSPEC[AUL] = [(J(150, 530, 'western Malwa round Daśapura (Yaśodharman\'s wider claims are tributaries, not counted, §7b)', '十城周围之西摩腊婆（耶输达曼更广之宗主权为纳贡关系，不计，§7b）', 4.5),
                 CC(le('C', 'agrarian Malwa kingdom.', '摩腊婆农业王国。'), g('A', 'Defeated Toramāṇa and Mihirakula; claims from the Brahmaputra to the western sea.', '击败头罗曼与摩酰逻矩罗；宗主权自布拉马普特拉河至西海。'),
                    g('B', 'The Sondani victory pillars and Mandsaur poetry (Vāsula).', '松达尼胜利柱与曼德索尔诗文（婆苏罗）。'), g('B', 'Monolithic victory columns at Sondani.', '松达尼之独石胜利柱。'), g('C', 'Viceroys (rājasthānīya) over provinces.', '诸省设副王（罗阇斯塔尼耶）。'), ORD))]
ADDSPEC[MAU] = [(G(533, 580, '555–611 CE', 12.0),
                 CC(g('B', 'Silver coinage on the Gupta model; the Gangetic heartland.', '仿笈多之银币；恒河核心地区。'), g('B', 'Wars with the Hūṇas, Gauḍas, Andhras and Later Guptas.', '与匈奴、高达、安得拉及后笈多交战。'),
                    g('B', 'Haraha and Barabar Sanskrit inscriptions; Kanyakubja\'s rise.', '哈拉哈与巴拉巴尔梵语铭文；曲女城之兴起。'), T_LE, g('C', 'A kingdom with feudatory branches.', '有藩属支系之王国。'), ORD))]
if A5:
    ADDSPEC[CHU] = [(J(36, 290, 'Kuntala round Banavasi with parts of the Konkan', '巴纳瓦西周围之古腊拉并康坎部分地区', 0.85),
                     CC(le('C', 'lead coinage of the Banavasi country.', '巴纳瓦西一带之铅币。'), NOC, le('C', 'Brahmanical and Buddhist gifts.', '婆罗门教与佛教施舍。'), T_LE, KG, ORD))]

def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS = {pid: [x[1] for x in SPEC[pid]] for pid in LEGACY7}
RATE = {pid: [x[2] for x in SPEC[pid]] for pid in LEGACY7}
for pid, lst in ADDSPEC.items():
    MEAS[pid] = [x[0] for x in lst]; RATE[pid] = [x[1] for x in lst]
for pid in B4:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows)
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                      population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                      note_en=v[10], note_zh=v[11], source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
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
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B4 for p, _, _ in out):
        return None
    kw.setdefault('certainty', 'disputed'); kw.setdefault('start_precision', 'circa'); kw.setdefault('end_precision', 'circa')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EVS = []
E = EVS.append
E(ev('Division of the Vākāṭaka kingdom', '伐迦陀迦王国之分立', 'evt.partition', 330, 330, [(VAK, 'party', 'phase'), (VAT, 'party', 'start')],
     'After the death of Pravarasena I the Vākāṭaka house divided: his grandson Rudrasena I ruled from Nandivardhana and his son Sarvasena founded a kingdom at Vatsagulma; the Purāṇas give him four sons.',
     '钵罗婆罗犀那一世死后伐迦陀迦王族分立：其孙鲁陀罗犀那一世都难提伐弹那，其子萨婆犀那于跋沙古拉姆另建王国；往世书称其有四子。', src='enwiki;mirashi_cii5'))
E(ev('Mayūraśarman\'s war with the Pallavas', '摩由罗沙摩与帕拉瓦之战', 'evt.revolt', 345, 345, [(KAD, 'party', 'start'), (PAL, 'party', ''), (CHU, 'party', 'end')],
     'Humiliated at Kāñcī, the Brahmin Mayūraśarman took up arms, routed the Pallava frontier guards, levied tribute on the Bāṇas and others, and was recognised by the Pallava Skandavarman as sovereign over the land from the western sea (Talagunda inscription).',
     '婆罗门摩由罗沙摩于建志受辱后起兵，击溃帕拉瓦边防，向波那等族征贡，终获帕拉瓦之塞建陀跋摩承认其对西海以东之地之主权（塔拉贡达铭文）。'))
E(ev('Samudragupta\'s southern campaign', '沙摩陀罗笈多南征', 'evt.invasion', 350, 350, [(GUP, 'party', ''), (PAL, 'affected', 'phase'), (SAL, 'affected', '')],
     'Samudragupta marched through Dakṣiṇāpatha, capturing and releasing its kings, among them Viṣṇugopa of Kāñcī and Hastivarman of Veṅgī (Allahabad pillar inscription).',
     '沙摩陀罗笈多征南路，俘而复释其诸王，其中有建志之毗湿奴笈多与文耆之象跋摩（阿拉哈巴德石柱铭文）。'))
E(ev('Vishnukundina conquest of Veṅgī', '毗湿奴昆迪纳攻取文耆', 'evt.invasion', 440, 460, [(VIS, 'party', ''), (SAL, 'party', 'end')],
     'Mādhava Varma II took the Veṅgī country from the Śālaṅkāyanas, carrying the Vishnukundina kingdom to the Godavari.',
     '摩陀婆跋摩二世自沙兰迦耶那手中夺取文耆一带，毗湿奴昆迪纳王国遂达哥达瓦里河。'))
E(ev('Skandagupta\'s war with the Hūṇas', '塞建陀笈多与匈奴之战', 'evt.war', 455, 460, [(GUP, 'party', '')],
     'Skandagupta defeated the Hūṇas who had invaded the north-west at the start of his reign (Bhitari and Junagadh inscriptions).',
     '塞建陀笈多于即位之初击败入侵西北之匈奴（比塔里与朱纳格特铭文）。'))
E(ev('Harishena\'s conquests', '诃梨犀那之征服', 'evt.war', 475, 490, [(VAT, 'party', ''), (VAK, 'party', 'end' if A1 else 'phase'), (TRA, 'affected', '')],
     'The Vākāṭaka Harishena of Vatsagulma conquered Avanti, Kosala, Kalinga, Andhra, Lāṭa, Trikūṭa and Kuntala (Ajanta cave XVI) and probably annexed the senior Vākāṭaka kingdom after Pṛithivīṣeṇa II.',
     '跋沙古拉姆之伐迦陀迦王诃梨犀那征服阿槃提、憍萨罗、羯陵伽、安得拉、罗吒、三峰与古腊拉（阿旃陀第16窟），并于波栗湿缚犀那二世后疑并伐迦陀迦主系王国。', src='enwiki;mirashi_cii5'))
E(ev('Alchon Hūṇa invasion of northern India', '阿尔琼匈奴入侵北印度', 'evt.invasion', 495, 500, [(GUP, 'affected', 'phase')],
     'The Alchon Hūṇas under Toramāṇa, and then Mihirakula, broke through the Gupta defences in the north-west and overran much of the empire\'s western and central lands by about 500.',
     '头罗曼及其后摩酰逻矩罗统率之阿尔琼匈奴突破笈多西北防线，约500年前占据帝国西部与中部大片土地。'))
E(ev('Prakāśadharman\'s victory over Toramāṇa', '光法胜头罗曼', 'evt.battle', 515, 515, [(AUL, 'party', '')],
     'The Aulikara Prakāśadharman defeated the Hūṇa ruler Toramāṇa, sacked his camp and took his harem (Risthal inscription of 515–516).',
     '奥利卡拉王光法击败匈奴统治者头罗曼，劫其营并虏其后宫（515—516年里斯塔尔铭文）。'))
E(ev('Yaśodharman\'s victory over Mihirakula', '耶输达曼胜摩酰逻矩罗', 'evt.battle', 528, 528, [(AUL, 'party', ''), (GUP, 'affected', '')],
     'Yaśodharman of Daśapura defeated the Hūṇa Mihirakula, who "worshipped his feet", and claimed homage from the Brahmaputra to the western ocean (Sondani pillar inscriptions).',
     '十城之耶输达曼击败匈奴摩酰逻矩罗，后者“礼拜其足”，并称自布拉马普特拉河至西海皆来朝（松达尼石柱铭文）。'))
E(ev('Chalukya conquest of the Kadamba kingdom', '遮娄其征服卡达姆巴王国', 'evt.invasion', 540, 540, [(KAD, 'party', 'end')],
     'The Chalukyas of Badami, formerly Kadamba vassals, conquered the kingdom of Banavasi; the Kadambas served the Chalukyas thereafter.',
     '原为卡达姆巴附庸之巴达米遮娄其征服巴纳瓦西王国；此后卡达姆巴奉事遮娄其。'))
E(ev('War between the Later Guptas and the Maukharis', '后笈多与穆克里之战', 'evt.war', 554, 562, [(LGU, 'party', ''), (MAU, 'party', '')],
     'Kumāragupta of the Later Guptas defeated the Maukhari Īśānavarman, who had taken the imperial title (Haraha, 554); his son Dāmodaragupta fell fighting the Maukharis (Aphsad inscription).',
     '后笈多之鸠摩罗笈多击败已称帝号之穆克里伊奢那跋摩（哈拉哈，554年）；其子达摩陀罗笈多战死于对穆克里之役（阿普萨德铭文）。', src='enwiki;raychaudhuri_guptas'))
E(ev('Śarvavarman\'s invasion of Magadha', '舍婆跋摩入侵摩揭陀', 'evt.invasion', 575, 575, [(MAU, 'party', ''), (LGU, 'affected', 'phase')],
     'The Maukhari Śarvavarman invaded Magadha; Mahāsenagupta withdrew to Malwa, and the Maukharis ruled the Gangetic plain from Thānesar to Nalanda.',
     '穆克里之舍婆跋摩入侵摩揭陀；摩诃犀那笈多退守摩腊婆，穆克里统治自塔内瑟尔至那烂陀之恒河平原。'))
E(ev('Simhaviṣṇu\'s recapture of Kāñcī', '僧诃毗湿奴收复建志', 'evt.war', 575, 575, [(PAL, 'party', 'phase')],
     'Simhaviṣṇu struck at the Kalabhras and recovered Kāñcī; the Tamil country was then divided between the Pallavas in the north and the Pandyas in the south.',
     '僧诃毗湿奴击迦拉布拉并收复建志；此后泰米尔地区北属帕拉瓦、南属潘地亚。'))
E(ev('Killing of Grahavarman and the war for Kanyakubja', '诃梨跋摩被杀与曲女城之战', 'evt.war', 606, 606, [(MAU, 'party', 'end'), (LGU, 'party', 'end' if A3 else ''), (PUS, 'party', 'phase')],
     'After Prabhākaravardhana\'s death Devagupta of Malwa, allied with Śaśāṅka of Gauḍa, killed the Maukhari Grahavarman and seized Rājyaśrī; Rājyavardhana defeated and killed Devagupta but was murdered by Śaśāṅka; Harsha, crowned in 606, took over Kanyakubja.',
     '钵罗羯罗伐弹那死后，摩腊婆之提婆笈多联合高达之设赏迦，杀穆克里之诃梨跋摩并劫罗阇室利；罗阇伐弹那击杀提婆笈多，却为设赏迦所害；戒日王606年加冕，接管曲女城。', src='enwiki;raychaudhuri_guptas'))
E(ev('Pulakeśin II\'s southern campaigns', '补罗稽舍二世之南征', 'evt.war', 610, 619, [(WGA, 'party', 'phase'), (PAL, 'party', ''), (KAD, 'affected', '')],
     'The Chalukya Pulakeśin II subdued the Gangas, who became his allies, and invaded the Pallava kingdom, defeating Mahendravarman I at Pullalur (c. 618–619).',
     '遮娄其之补罗稽舍二世降服恒伽，使之为盟，并入侵帕拉瓦王国，于普拉卢尔败摩诃因陀罗跋摩一世（约618—619年）。'))
E(ev('Pulakeśin II\'s conquest of Veṅgī', '补罗稽舍二世攻取文耆', 'evt.invasion', 616, 624, [(VIS, 'party', 'end')],
     'Pulakeśin II and his brother Kubja Viṣṇuvardhana took Veṅgī from the Vishnukundinas; Mādhava Varma IV fell trying to recover it (621), and Viṣṇuvardhana later founded the Eastern Chalukya line.',
     '补罗稽舍二世与其弟驼背毗湿奴伐弹那自毗湿奴昆迪纳手中夺取文耆；摩陀婆跋摩四世欲夺回而战死（621年），毗湿奴伐弹那后创东遮娄其一系。'))
E(ev('Battle on the Narmada', '讷尔默达河之战', 'evt.battle', 618, 619, [(PUS, 'party', '')],
     'Harsha\'s southward advance was halted on the Narmada by the Chalukya Pulakeśin II (Aihole inscription; Xuanzang).',
     '戒日王南进于讷尔默达河为遮娄其之补罗稽舍二世所阻（艾霍莱铭文；玄奘）。'))
E(ev('Capture of Vātāpi', '攻取伐陀比', 'evt.siege', 642, 642, [(PAL, 'party', 'phase')],
     'Narasimhavarman I defeated and killed Pulakeśin II and took the Chalukya capital Vātāpi, earning the title Vātāpikoṇḍa.',
     '那罗僧诃跋摩一世击杀补罗稽舍二世并攻取遮娄其之都伐陀比，获“伐陀比征服者”之号。'))
E(ev('Fall of the Badami Chalukyas', '巴达米遮娄其之覆亡', 'evt.invasion', 753, 753, [(WGA, 'affected', 'phase')],
     'Dantidurga of the Rashtrakutas overthrew the Chalukya Kīrtivarman II and replaced the Badami Chalukyas as the dominant power of the Deccan.',
     '罗湿陀罗拘陀之檀提杜尔伽推翻遮娄其之吉底跋摩二世，取代巴达米遮娄其为德干之霸主。'))
E(ev('Dhruva\'s capture of Śivamāra II', '陀鲁婆俘湿婆摩罗二世', 'evt.war', 788, 788, [(WGA, 'party', '')],
     'The Rashtrakuta Dhruva defeated the Ganga Śivamāra II at Mudugundur, imprisoned him and made his son Kambarasa governor of Gangavāḍi; Śivamāra was later released and imprisoned again under Govinda III.',
     '罗湿陀罗拘陀之陀鲁婆于穆杜贡杜尔击败恒伽之湿婆摩罗二世，囚之，并以其子坎巴拉萨为恒伽瓦迪总督；湿婆摩罗后获释，牟尼陀三世时再被囚。', src='enwiki;ei5_6_ganga'))
E(ev('Govinda III\'s southern campaign', '牟尼陀三世南征', 'evt.invasion', 803, 804, [(PAL, 'affected', 'phase'), (WGA, 'affected', '')],
     'The Rashtrakuta Govinda III marched to Kāñcī and made the Pallava Dantivarman pay tribute, while keeping Gangavāḍi under his governors.',
     '罗湿陀罗拘陀之牟尼陀三世进军建志，使帕拉瓦之檀提跋摩纳贡，同时以其总督控制恒伽瓦迪。'))
E(ev('Battle of Śrīpurambiyam', '室利补朗比亚姆之战', 'evt.battle', 885, 885, [(PAL, 'party', ''), (WGA, 'party', '')],
     'The Pallava Aparājitavarman, with the Ganga Prithvipati I (who fell) and the Chola Āditya I, defeated the Pandya Varaguṇavarman II; the victory left the Cholas the strongest power in the south.',
     '帕拉瓦之阿波罗阇多跋摩联合恒伽之钵栗他毗波底一世（战死）与朱罗之阿迭多一世，击败潘地亚之婆罗古那跋摩二世；此役后朱罗成为南方最强之国。'))
E(ev('Āditya I\'s conquest of Tondaimandalam', '阿迭多一世征服东代曼达拉姆', 'evt.invasion', 897, 897, [(PAL, 'party', 'end')],
     'The Chola Āditya I defeated and killed Aparājitavarman and annexed the Pallava country of Tondaimandalam.',
     '朱罗之阿迭多一世击杀阿波罗阇多跋摩，吞并帕拉瓦之东代曼达拉姆。'))
E(ev('Battle of Takkolam', '塔科拉姆之战', 'evt.battle', 949, 949, [(WGA, 'party', '')],
     'The Rashtrakuta Kṛṣṇa III, with the Ganga Butuga II, defeated the Cholas; Butuga killed the Chola prince Rājāditya and was rewarded with lands in the Tungabhadra valley.',
     '罗湿陀罗拘陀之黑天三世与恒伽之布图伽二世击败朱罗；布图伽杀朱罗王子罗阇迭多，获赐通加巴德拉河谷之地。'))
E(ev('Chola conquest of Gangavāḍi', '朱罗征服恒伽瓦迪', 'evt.invasion', 1004, 1004, [(WGA, 'party', 'end')],
     'The Chola Rājarāja I, with his son Rājendra, conquered Gangavāḍi and took Talakad (c. 1004), ending the Western Ganga kingdom; southern Karnataka stayed under the Cholas for about a century.',
     '朱罗之罗阇罗阇一世与其子罗贞陀罗征服恒伽瓦迪并攻取塔拉卡德（约1004年），西恒伽王国告终；卡纳塔克南部为朱罗统治约百年。'))
E(ev('Yaśovarman\'s conquest of Magadha', '耶输跋摩征服摩揭陀', 'evt.invasion', 750, 750, [(LGU, 'party', 'end')],
     'Yaśovarman of Kannauj defeated the king of Magadha, taken to be Jīvitagupta II, in the campaign celebrated in Vākpatirāja\'s Gauḍavaho.',
     '曲女城之耶输跋摩击败摩揭陀王（一般认为即耆毗多笈多二世），此役见于婆迦波提罗阇之《高达之死》。'))
EVS = [x for x in EVS if x]
d.link_event('E01738', GUP, 'party', '', source=W)
d.link_event('E01739', GUP, 'party', '', source=W)

# ------------------------------------------------------------------ 10. exclusions (§2a; S151 records and the batch tests)
def XC(name_en, name_zh, s, e, outcome, rel, en, zh, src=W):
    d.add_exclusion(name_en=name_en, name_zh=name_zh, start=s, end=e, start_precision='circa', end_precision='circa', region_id=SA, outcome=outcome,
                    source=src, related_polity_id=rel or '', reason_en=en, reason_zh=zh)
XC('Bṛhatphalāyanas and Ānanda-gotrikas', '布里哈特帕拉耶那与阿难陀氏', 300, 400, 'i4', None,
   'Successors of the Ikshvakus in the Krishna valley, each known from one or two copper plates of a single king (Jayavarman of the Bṛhatphalāyanas; Kandara, Attivarman and Dāmodaravarman of the Ānanda gotra): no succession of rulers or span can be established (I4) (S151 C046, recorded in S155)',
   '克里希纳河谷甘蔗王朝之后继者，各仅见于一王之一两件铜版（布里哈特帕拉耶那之胜铠；阿难陀氏之坎达罗、阿提跋摩与达摩陀罗跋摩）：无法确定统治者之继承或存续期（I4）（S151 C046，S155记录）')
XC('Parivrājaka and Ucchakalpa dynasties', '游方者王朝与乌查卡尔帕王朝', 450, 550, 'i5_v3', GUP,
   'Mahārājas of Bundelkhand (Hastin and Saṃkṣobha of the Parivrājakas; Jayanātha and Śarvanātha of Ucchakalpa) whose copper plates are dated in the Gupta era "during the enjoyment of sovereignty by the Gupta kings": feudatories with no war or treaty of their own (I5 V3, R1 a) (S151 C052, recorded in S155)',
   '本德尔坎德之诸大王（游方者之诃斯丁与商克舒波；乌查卡尔帕之阇耶那他与舍婆那他），其铜版以笈多纪元纪年，称“笈多诸王享有主权之时”：无自主战争或条约之藩属（I5 V3，R1 a）（S151 C052，S155记录）')
XC('Maukharis of Gayā (Barabar branch)', '伽耶穆克里（巴拉巴尔支）', 500, 580, 'i5_v3', LGU,
   'The Maukhari line of the Barabar and Nagarjuni cave inscriptions (Yajñavarman, Śārdūlavarman "crest-jewel of sāmantas", Anantavarman), feudatories probably of the Later Guptas: no independent period (I5 V3, R1 a) (S151 C051, recorded in S155)',
   '巴拉巴尔与龙树洞窟铭文所见之穆克里一系（耶若跋摩、“诸藩之冠”舍尔杜罗跋摩、阿难陀跋摩），疑为后笈多之藩属：无独立时期（I5 V3，R1 a）（S151 C051，S155记录）')
XC('First Aulikara dynasty (Daśapura)', '第一奥利卡拉王朝（十城）', 404, 470, 'i5_v3', GUP,
   'The first Aulikara house of Daśapura (Jayavarman, Siṃhavarman, Naravarman, Viśvavarman, Bandhuvarman and Prabhākara), dated in the Mālava era (404–467); Bandhuvarman ruled under Kumāragupta I (Mandsaur silk-weavers\' inscription, 436) and Prabhākara under the Guptas (467): feudatories with no war or treaty of their own (I5 V3, R1 a; the second house is P-add "Aulikara dynasty") (S155)',
   '十城之第一奥利卡拉王族（胜铠、狮铠、那罗跋摩、毗湿伐跋摩、班度跋摩与光作），以摩腊婆纪元纪年（404—467年）；班度跋摩奉鸠摩罗笈多一世（曼德索尔丝织工铭文，436年），光作奉笈多（467年）：无自主战争或条约之藩属（I5 V3，R1 a；第二王族另为新增政权“奥利卡拉王朝”）（S155）')
XC('Kadambas of Triparvata', '三山卡达姆巴', 455, 530, 'i5_v3', KAD,
   'The branch of Kṛṣṇavarman I, given the southern part of the Kadamba kingdom by his brother Śāntivarman (c. 455), ruling from Devagiri or Halebidu; Viṣṇuvarman first acknowledged Banavasi and then accepted Pallava suzerainty (Hebbatta record); no war or treaty of its own until Kṛṣṇavarman II reunited the kingdom (c. 530), when he became king of the whole (I5 V3) (S155)',
   '黑天跋摩一世之支系，约455年其兄商底跋摩分予卡达姆巴王国南部，都提婆耆利或哈勒比德；毗湿奴跋摩先奉巴纳瓦西，后受帕拉瓦宗主权（赫巴塔铭文）；无自主战争或条约，直至黑天跋摩二世约530年统一王国而为全国之王（I5 V3）（S155）')
if not A5:
    XC('Chuṭu dynasty (Banavasi)', '楚图王朝（巴纳瓦西）', 225, 345, 'i4', None,
       'Satavahana feudatories at Banavasi who assumed sovereignty after the Satavahana decline: two kings in inscriptions (Chuṭukulānanda Sātakarṇi and Śivaskandavarman) and lead coins, but their order and dates are unsettled and enwiki also ends them c. 250–275, so no succession or span can be fixed (I4) (S155 D5 b; S151 C042)',
       '巴纳瓦西之百乘王朝藩属，百乘衰落后自立：铭文见二王（楚图族喜·娑多迦尼与湿婆塞建陀跋摩）及铅币，然次序与年代未定，英文维基亦有约250—275年终之说，无法确定继承或存续期（I4）（S155 D5 b；S151 C042）')

# ------------------------------------------------------------------ 11. flags (§7c, strict): none attested (rows in notes/review/S3-G04-flag-check.csv)
# ------------------------------------------------------------------ 12. administrations (W10): none (the land passes between polities in the data)

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (v0.21, checked 2026-11-14)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source='cliopatria')
CW(GUP, 'Gupta Empire', 'same', 'Q11774', 'Snapshots 324–554 (145 thousand to 2.5 million km²); this polity is 319–550', '快照324—554年（14.5万至250万平方公里）；本政权为319—550年')
if A1:
    CW(VAK, 'Vakataka Kingdom', 'contains', 'Q1501306', 'Snapshots 260–554 (378–671 thousand km²): both Vākāṭaka branches; this polity is the senior branch to c. 480 (date_check); the Vatsagulma branch is a separate polity', '快照260—554年（37.8万至67.1万平方公里）：含伐迦陀迦两系；本政权为至约480年之主系（date_check）；跋沙古拉姆系另为政权')
    CW(VAT, 'Vakataka Kingdom', 'part', 'Q1501306', 'Snapshots 260–554: the whole Vākāṭaka realm; this polity is the Vatsagulma branch, c. 330–510 (date_check)', '快照260—554年：伐迦陀迦全境；本政权为跋沙古拉姆系，约330—510年（date_check）')
else:
    CW(VAK, 'Vakataka Kingdom', 'same', 'Q1501306', 'Snapshots 260–554 (378–671 thousand km²); this polity ends c. 510 (date_check)', '快照260—554年（37.8万至67.1万平方公里）；本政权约510年终（date_check）')
CW(KAD, 'Kadamba Empire', 'same', 'Q1479952', 'Snapshots 353–554 (201–202 thousand km²); this polity ends c. 540 (date_check)', '快照353—554年（20.1万至20.2万平方公里）；本政权约540年终（date_check）')
CW(PAL, 'Late Pallava Empire', 'same', 'Q466803', 'Snapshots 283–805 (24–305 thousand km²); this polity runs to c. 897 (date_check)', '快照283—805年（2.4万至30.5万平方公里）；本政权延至约897年（date_check）')
CW(MAU, 'Maukhari Dynasty', 'same', 'Q12448145', 'Snapshots 555–611 (533 thousand km²); this polity is c. 550–606', '快照555—611年（53.3万平方公里）；本政权为约550—606年')
CW(PUS, 'Harsha\'s Empire', 'part', 'Q216895', 'Snapshots 612–655 (1,059 to 161 thousand km²): Harsha\'s realm only; this polity is the Pushyabhuti kingdom from c. ' + ('580' if A4 else '500') + ' to 647 (date_check; Cliopatria runs past Harsha\'s death)', '快照612—655年（105.9万至16.1万平方公里）：仅戒日王之疆域；本政权为约' + ('580' if A4 else '500') + '—647年之普西亚布蒂王国（date_check；Cliopatria延至戒日王身后）')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #7 Maurya Empire
DATE_R = '2026-11-15'
RSRC = {GUP: 'enwiki;raychaudhuri_guptas', LGU: 'enwiki;raychaudhuri_guptas', MAU: 'enwiki;raychaudhuri_guptas', VAK: 'enwiki;mirashi_cii5'}
if A1:
    RSRC[VAT] = 'enwiki;mirashi_cii5'
for pid in B4:
    rows = ph_rows(pid)
    assert len(rows) == len(RATE[pid]), (pid, len(rows), len(RATE[pid]))
    for (sid, s, e), gr in zip(rows, RATE[pid]):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC.get(pid, W), rated_on=DATE_R, **f)
for pid in B4:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in B4:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
print('S155 applied with', SW, 'adds:', ADDS, 'events:', len(EVS))
