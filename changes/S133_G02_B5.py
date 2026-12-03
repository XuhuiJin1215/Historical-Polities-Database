"""S133 — S3-G02-B5: ports of the Straits and the Philippines to c. 1600 — the fifth Southeast Asia batch.
PROPOSED 2026-11-12. Report notes/sessions/2026-11-12-S133-G02-B5.md. Template: changes/S132_G02_B4.py.

Polities (8): Kedah P00175, Tondo P00374, Kingdom of Singapura P00620, Rajahnate of Cebu P00692, Malacca Sultanate P00697,
Pahang Sultanate P00738, Rajahnate of Maynila P00757, Johor Sultanate P00785.
Adds (S128 plan, R4 a: foreign-record polities): Pan Pan, Langkasuka, Chi Tu, Tambralinga; R2 a (bayan by F3) and R4 a: Butuan;
tested: Ma-i (D4).
Records: Gangga Negara, Tun Sun (i4); Takkola (non_polity); Nakhon Si Thammarat under Sukhothai and Ayutthaya (i5_v1); Namayan,
Pila, Cainta–Kumintang–Ibalon, Pangasinan (filter, R2 a); Caboloan (i4); Peureulak (i4); Ma-i with Sandao and Pulilu (D4).
Section 0 enters the coordinates that the S132 fetch could not find (Long Biên).

Switches (recommendation first; see the report):
  D1 Johor's end under R7 a (the first exclusive or foreign-relations treaty or binding resident ends a polity):
      'a' 1784: the treaty of 10 November 1784 on board the Utrecht, by which Mahmud Shah III received Johor, Pahang and Riau
          "as a lawful and perpetual fief" of the VOC and admitted a Dutch Resident (enwiki; JSEAS on the 1818 renewal of its
          wording; Cornell eCommons on Riau); nominally continued until 1824 (Anglo-Dutch Treaty) and in Riau-Lingga to 1911.
    | 'b' 1824 (legacy): the 1784 treaty lapsed in practice (the Dutch left Riau in 1787 and the British held Malacca 1795–1818).
  D2 Johor 1718–1722 (Raja Kecil of Siak, claiming to be Mahmud Shah II's son, held the throne at Riau as Sultan Abdul Jalil
     Rahmat Shah):
      'a' no gap: the same state with its capital and institutions under a usurping claimant, reversed in 1722 (the R2 title
          rule: a brief assumption of the title that is reversed is recorded but does not split); Raja Kecil a monarch row.
    | 'b' the legacy gap 1718–1722 (another regime ruling in Johor's place, §3.3a).
  D3 Cebu's start (standards I4 v1.16: a period known only from legend starts at the first attested ruler):
      'a' 1521: Rajah Humabon in Pigafetta's account, the first record; the founder Sri Lumay of the Aginid (published 1952,
          widely held to be a modern composition) a nominal start.
    | 'b' the legacy c. 1400 (century), on the Aginid tradition.
  D4 Ma-i (S128 C044, screened `add` under R2 a):
      'a' recorded i4: the R4 a case note needs a ruler or an embassy in two dated years; the Song shi names Ma-i only among the
          countries trading at Guangzhou (ch. 186, 971) and as a distance (ch. 489), the Zhu fan zhi (1225) describes officials
          without names, and its site is disputed (Mindoro or Bay, Laguna).
    | 'b' added, 971–1339 (first and last record, circa, disputed), tier A.
  D5 Butuan's end:
      'a' 1597: the Jesuit mission (1596) and the first church (8 September 1597) brought Butuan under Spanish rule; Silongan
          (baptised Felipe) the last ruler (enwiki infobox and ruler table).
    | 'b' 1521: the last ruler in a contemporary record before the Spanish, Rajah Siagu (Pigafetta).
  D6 Langkasuka's end under the R4 case note ("from the first to the last record … unless other evidence extends it"):
      'a' c. 568: the last embassy of a named or succeeding king (Liang shu, Chen records); later sources (Yi Jing, the Tanjore
          inscription of 1025, the Zhu fan zhi's tributary of Sanfoqi, 1225) name the place without a ruler or embassy.
    | 'b' 1025: to the Tanjore inscription's "Ilangasoka", the last record that calls it a kingdom.
  D7 Singapura's start:
      'a' keep c. 1299 (the Malay Annals' founding by Sang Nila Utama, a narrative tradition about a possibly historical founder
          supported by the 14th-century site at Fort Canning; kept as circa and disputed under I4 v1.16, as Âu Lạc in S132).
    | 'b' c. 1330: the first record, Wang Dayuan's Danmaxi (Daoyi zhilüe, 1349), with a chief and a walled town that had repelled
          a Siamese fleet; the Malay Annals kings before Parameswara recorded in the note.
  D8 Kedah's end (I5 V1: an overlord who removes or appoints a ruler at will ends a vassal):
      'a' 1803: the king of Siam forced Sultan Dziaddin Mukarram Shah II to abdicate and installed his nephew Ahmad Tajuddin
          Halim Shah II, and in 1808 appointed Tunku Bisnu to Setul; nominally continued until the Siamese invasion of 1821.
    | 'b' 1821 (legacy): the Siamese invasion and direct rule.

Run from the repo root:  python changes/S133_G02_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S133_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')}
d = Data('.', session='S133')
DATE = '2026-11-12'
W = 'enwiki'
KED, TON, SIN, CEB, MAL, PAH, MAY, JOH = 'P00175', 'P00374', 'P00620', 'P00692', 'P00697', 'P00738', 'P00757', 'P00785'
FUNAN, LIANG, SUI, TANG, NSONG, MING = 'P00150', 'P00233', 'P00262', 'P00266', 'P00426', 'P00664'
SRIV, CHOLA, SUKH, AYU, RATT, MAJ, PORT, CAST, BRU, ACEH, DUTCH, PASAI, SIAK = ('P00290', 'P00342', 'P00585', 'P00655', 'P00899',
                                                                            'P00616', 'P00528', 'P00579', 'P00665', 'P00755',
                                                                            'P00812', 'P00601', 'P00873')
SEA = 'reg.southeast_asia'
BUGIS_PARENT = next((r['parent'] for r in d.t['vocab/ethnic_groups'] if r['id'] == 'eth.malay'), '')

# ------------------------------------------------------------------ 0. S132 fetch follow-up: coordinates entered by hand (W5)
d.set_term('places', 'place.long_bien', source='enwiki', lat='21.05', lon='106.02',
           note_en='Point approximate: Wikidata has an item but no coordinates; the seat of Long Biên is placed by most authors near Thuận Thành or Tiên Du (Bắc Ninh), others in Hanoi\'s Long Biên district; the point is set between them',
           note_zh='坐标为近似值：Wikidata有条目而无坐标；龙编治所多数学者置于北宁顺城或仙游，亦有置于河内龙编郡者；坐标取二者之间',
           reason='S132 fetch found no coordinates: point marked approximate')

# ------------------------------------------------------------------ sources
for args in [
        ('suishu82_ws', 'Wei Zheng et al., Sui shu (隋书), ch. 82, Southern Barbarians (南蛮: 林邑、赤土、真腊、婆利), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/隋書/卷82', DATE,
         'Read in the built-in browser: Chi Tu, a branch of Funan; king Li-fu-duo-se (利富多塞) of the Gautama clan, on the throne 16 years when Chang Jun came (607); the envoy presented the prince Nayejia at Hongnong in spring of Daye 6 (610)'),
        ('songshi489_ws', "Toqto'a et al., Song shi (宋史), ch. 489, Foreign states 5 (外国五: 占城、真腊、蒲甘、邈黎、三佛齐、阇婆、勃泥、注辇、丹眉流), read on Chinese Wikisource", 'https://zh.wikisource.org/wiki/宋史/卷489', DATE,
         'Read: Butuan (蒲端) under king Qiling (其陵) sent tribute several times in the Xianping and Jingde eras (998–1007), then king Xilipa Daxiazhi (悉离琶大遐至) with a memorial on a gold tablet; missions in Dazhong xiangfu 4 (1011). Danmeiliu (丹眉流): in Xianping 4 (1001) its ruler Duoxuji (多须机) sent nine envoys'),
        ('songshi186_ws', "Toqto'a et al., Song shi (宋史), ch. 186, Treatise on food and money 8 (食货下八: 互市舶法), read on Chinese Wikisource", 'https://zh.wikisource.org/wiki/宋史/卷186', DATE,
         'Read: from Kaibao 4 (971) the maritime trade office at Guangzhou traded with Dashi, Guluo, Shepo, Champa, Boni, Ma-i (麻逸) and Sanfoqi; no ruler or embassy of Ma-i'),
        ('mingshi325_ws', 'Zhang Tingyu et al., Ming shi (明史), ch. 325, Foreign states 6 (外国六: 浡泥、满剌加、苏门答剌 … 彭亨 … 柔佛), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/明史/卷325', DATE,
         'Read: Yongle 1 (1403) Yin Qing sent to Malacca, "which had no king and was not called a state, subject to Siam with a yearly tax of 40 taels of gold"; its chief Parameswara (拜里迷苏剌) sent envoys who reached the capital in the ninth month of Yongle 3 (1405) and was made king of Malacca; later kings by name to Mahmud; Pahang\'s royal feud with Johor under Wanli'),
        ('mingshi323_ws', 'Zhang Tingyu et al., Ming shi (明史), ch. 323, Foreign states 4 (外国四: 琉球、吕宋、合猫里 … 冯嘉施兰), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/明史/卷323', DATE,
         'Read: Lüsong (吕宋) sent tribute in Hongwu 5 (1372) and Yongle 8 (1410) with Fengjiashilan (冯嘉施兰, Pangasinan); later taken by the Franks (the Spanish)'),
        ('britannica_malacca', 'Encyclopaedia Britannica, "Sultanate of Malacca" and "Melaka"', 'https://www.britannica.com/topic/Sultanate-of-Malacca', DATE,
         'Read through search extracts: "Sultanate of Malacca, (1403?–1511), Malay dynasty that ruled the great entrepôt of Malacca"; the city was founded about 1400, when Paramesvara, ruler of Tumasik, fled the forces of Majapahit'),
        ('jseas_dutch_singapore', 'Journal of Southeast Asian Studies (Cambridge), "Dutch objections to British Singapore, 1819–1824: law, politics, commerce and a diplomatic misstep"', 'https://www.cambridge.org/core/journals/journal-of-southeast-asian-studies/article/dutch-objections-to-british-singapore-18191824-law-politics-commerce-and-a-diplomatic-misstep/7BD7A8372F2F106DE16D9DD3D192D658', DATE,
         'Read through a search extract: the 1818 wording is identical to that of 1784: Johor, Pahang, Riau and the dependent islands one kingdom, which Sultan Mahmud and his notables "acknowledge … to have received … as a lawful and perpetual fief from the Dutch"'),
        ('cornell_riau', 'Cornell University eCommons, article on Riau in the journal Indonesia (religious and cultural life of Riau)', 'https://ecommons.cornell.edu/server/api/core/bitstreams/19c48e57-4f02-49d6-8432-9e5da4d9636c/content', DATE,
         'Read through a search extract: after the Bugis-led attack on Malacca of 1784 the Dutch made a treaty with Riau in which the Sultan held his kingdom only as a fief of the VOC; after 1818 a Dutch Resident permanently at Tanjung Pinang'),
        ('pigafetta', 'Antonio Pigafetta, Relazione del primo viaggio intorno al mondo (1524–1525), English translation (Robertson), read through web copies', 'https://maharlika.pages.dev/writers/pigafetta/05-cebuanos', DATE,
         'Read through search extracts: Raha Humabon king of Zubu (Cebu), who asked tribute of visiting ships (April 1521); the chiefs of Mactan, Zula and Cilapulapu, "would not obey the King of Zubu since they are of the same status"')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
R4N = ('Known from foreign records (standards v1.42 R4 a, I4 case note): ', '见于外国记载（标准v1.42 R4 a，I4案例说明）：')

# ------------------------------------------------------------------ 1. polities: enwiki titles, founders, codes
for pid, title, src in [(KED, 'Kedah Sultanate', W), (TON, 'Tondo (historical polity)', W), (SIN, 'Kingdom of Singapura', W),
                        (CEB, 'Cebu (historical polity)', 'enwiki;pigafetta'), (MAL, 'Malacca Sultanate', 'enwiki;britannica_malacca;mingshi325_ws'),
                        (PAH, 'Pahang Sultanate', W), (MAY, 'Maynila (historical polity)', W), (JOH, 'Johor Sultanate', W)]:
    d.set_polity(pid, enwiki=title, source=src)
d.set_polity(MAL, present_day_codes='MYS;IDN', source='enwiki;cliopatria')
d.set_polity(JOH, present_day_codes='MYS;IDN;SGP', source='enwiki;cliopatria')
d.set_polity(KED, present_day_codes='MYS;THA', source='enwiki;cliopatria')
d.set_polity(TON, founder_en='', founder_zh='', source=W)
if SW['D3'] == 'a':
    d.set_polity(CEB, founder_en='Rajah Humabon', founder_zh='胡马邦', source='enwiki;pigafetta')
else:
    d.set_polity(CEB, founder_en='Sri Lumay', founder_zh='室利·鲁迈', source=W)

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='THA'):
    pid = d.add_polity(fields={'region_id': SEA, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

PAN = newp('panpan', fields={'name_en': 'Pan Pan', 'name_zh': '盘盘', 'enwiki': 'Pan Pan (kingdom)'},
    spans=[{'start': 424, 'end': 637, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;liangshu54_ws',
            'note_en': 'S3-G02-B5 (S133): a Hindu-Buddhist kingdom on the east coast of the Malay Peninsula, placed by most authors on the Bay of Bandon (Phunphin, Surat Thani), by others in Kelantan or Terengganu; it bordered Langkasuka to the south. ' + R4N[0] + 'embassies to the Liu Song in the Yuanjia, Xiaojian and Daming eras (424–464), letters from its king in 527 and 529 and missions in 534 (Liang shu ch. 54), to the Chen and the Sui, and to the Tang in 616 and in the Zhenguan era (635–637; Jiu Tangshu), under the kings Yang Dewu (楊德武) and Yang Suqu (楊粟瞿); the span runs from the first to the last embassy (circa, disputed). Srivijaya held the region by 775 (the Ligor stele). ' + T_A[0] + 'the Liu Song court\'s record of its embassies (Song shu, compiled from the court annals), within the first half.',
            'note_zh': 'S3-G02-B5（S133）：马来半岛东岸之印度教—佛教王国，多数学者置于万伦湾（素叻他尼攀平），亦有置于吉兰丹或登嘉楼者；南接狼牙修。' + R4N[1] + '刘宋元嘉、孝建、大明间（424—464年）遣使，大通元年（527年）、中大通元年（529年）其王奉表，六年（534年）遣使（《梁书》卷54），又通陈、隋，唐武德间（616年）及贞观间（635—637年，《旧唐书》）遣使，诸王有杨德武、杨粟瞿；时段自首次至末次遣使（约，有争议）。775年前其地已属室利佛逝（洛坤碑）。' + T_A[1] + '刘宋朝廷所记其遣使（《宋书》，本于朝廷起居），在前半期。'}],
    phases=[P(424, 637, 'Pan Pan of the Chinese embassies', '遣使中国之盘盘',
              'Long phase: no datable turning point. From the first embassy to the Liu Song (Yuanjia era): a court with brahmans and Buddhist monasteries sending missions to the Song, Liang, Chen, Sui and Tang, until the last Tang embassy (637).',
              '长阶段：无可确定年份之转折点。自元嘉间首次遣使刘宋起：朝中多婆罗门，有佛寺，遣使宋、梁、陈、隋、唐，至唐末次遣使（637年）止。')],
    src='enwiki;liangshu54_ws', reason='S3-G02-B5 (S133): S128 C006 add (R4 a)')

LANG_END = 568 if SW['D6'] == 'a' else 1025
LANG = newp('langkasuka', fields={'name_en': 'Langkasuka', 'name_zh': '狼牙修', 'enwiki': 'Langkasuka'},
    spans=[{'start': 495, 'end': LANG_END, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;liangshu54_ws',
            'note_en': 'S3-G02-B5 (S133): the kingdom of Lang-ya-xiu (狼牙脩) on the east coast of the peninsula, placed by Wheatley and Jacq-Hergoualc\'h at Yarang near Pattani (a dissenting view, Chand Chirayu Rajani, puts Lang-ya-xiu in the west of the Chao Phraya basin). ' + R4N[0] + 'the Liang shu (ch. 54) relates that the people dated the state 400 years back, that a man of the royal house exiled to India was recalled as king and reigned more than 20 years, and that his son Bhagadatta (婆伽達多) sent the envoy Acheduo with a memorial in Tianjian 14 (515); further embassies in 523, 531 and 568. Start: the recalled king\'s accession, about 20 years before 515 (other evidence extending the first record, R4). '
                       + ('End: the last embassy (568, S133 D6 a); Yi Jing (late 7th century), the Tanjore inscription of 1025 ("Ilangasoka") and the Zhu fan zhi (1225: a tributary of Sanfoqi) name the place without a ruler or an embassy, and Srivijaya held the peninsula by the 8th century. '
                          if SW['D6'] == 'a' else
                          'End: the Tanjore inscription of Rajendra Chola (1025), which names Ilangasoka among the conquered places as a kingdom "undaunted in fierce battles" (S133 D6 b); later records make it a tributary of Sanfoqi (Zhu fan zhi, 1225). ')
                       + T_A[0] + 'the Liang court\'s record of Bhagadatta\'s embassy (Liang shu ch. 54), within the first half.',
            'note_zh': 'S3-G02-B5（S133）：半岛东岸之狼牙脩国，惠特利与雅克-赫古阿尔克置于北大年附近之也冷（另有昌·奇拉尤·拉贾尼之异说，置于湄南河流域西部）。' + R4N[1] + '《梁书》卷54载国人谓立国四百余年，王族贤者被逐至天竺，后迎还为王，在位二十余年，其子婆伽达多于天监十四年（515年）遣使阿撤多奉表；其后523、531、568年又遣使。起始：被迎还之王即位，约在515年前二十年（以其他证据延伸首次记载，R4）。'
                       + ('终止：末次遣使（568年，S133 D6 a）；义净（7世纪末）、坦焦尔碑（1025年，“Ilangasoka”）及《诸蕃志》（1225年：三佛齐属国）仅载其地名而无君主或遣使，8世纪时室利佛逝已据半岛。'
                          if SW['D6'] == 'a' else
                          '终止：罗贞陀罗·朱罗之坦焦尔碑（1025年）列Ilangasoka于所征服之地，称其“勇于鏖战”（S133 D6 b）；后之记载以之为三佛齐属国（《诸蕃志》，1225年）。')
                       + T_A[1] + '梁朝所记婆伽达多遣使（《梁书》卷54），在前半期。'}],
    phases=[P(495, LANG_END, 'Langkasuka of the Liang embassies', '遣使梁朝之狼牙修',
              ('From the accession of the king recalled from India (about 495): a walled city with gates and towers, a king riding an elephant under a white parasol, and embassies to the Liang (515–531) and the Chen (568).'
               if SW['D6'] == 'a' else
               'Long phase: no datable turning point after 568. From the accession of the king recalled from India (about 495): embassies to the Liang and the Chen, then centuries known only from travellers, until the Chola raid (1025).'),
              ('自自天竺迎还之王即位（约495年）起：有城郭门楼，王乘象、罩白盖，遣使梁（515—531年）与陈（568年）。'
               if SW['D6'] == 'a' else
               '长阶段：568年后无可确定年份之转折点。自自天竺迎还之王即位（约495年）起：遣使梁、陈，其后数百年仅见于行旅记载，至朱罗来袭（1025年）止。').replace('自自', '自'))],
    src='enwiki;liangshu54_ws', reason='S3-G02-B5 (S133): S128 C017 add (R4 a)')

CHI = newp('chitu', codes='THA;MYS', fields={'name_en': 'Chi Tu', 'name_zh': '赤土', 'enwiki': 'Chi Tu', 'founder_en': 'Li-fu-duo-se', 'founder_zh': '利富多塞'},
    spans=[{'start': 591, 'end': 610, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;suishu82_ws',
            'note_en': 'S3-G02-B5 (S133): the "Red Earth" kingdom (Raktamṛttikā) of the Malay Peninsula, placed in Kelantan, Songkhla or Pattani. ' + R4N[0] + 'the Sui envoy Chang Jun reached its capital Sengzhi in 607 and described its king Li-fu-duo-se (利富多塞) of the Gautama clan, who had reigned 16 years since his father abdicated to become a monk, his court of brahmans and his officials; the king\'s envoy Nayejia was received at Hongnong in spring 610 (Sui shu ch. 82). Start: the king\'s accession, 16 years before 607 (circa); end: the last record (610). ' + T_A[0] + 'the Sui court\'s record of the embassy (Sui shu ch. 82), within the polity\'s years.',
            'note_zh': 'S3-G02-B5（S133）：马来半岛之“赤土”国（Raktamṛttikā），或置于吉兰丹、宋卡或北大年。' + R4N[1] + '隋使常骏于607年至其都僧祇城，记其王瞿昙氏利富多塞，其父出家传位，在位已十六年，朝中多婆罗门，置官分职；王遣那邪迦随骏入贡，610年春谒帝于弘农（《隋书》卷82）。起始：王即位，在607年前十六年（约）；终止：末次记载（610年）。' + T_A[1] + '隋廷所记出使（《隋书》卷82），在政权存续期内。'}],
    phases=[P(591, 610, 'Reign of Li-fu-duo-se', '利富多塞之治',
              'Whole polity: from Li-fu-duo-se\'s accession (about 591), a court of brahmans at Sengzhi with a fleet of thirty ships, until his envoy\'s audience with Emperor Yang (610).',
              '全时段：自利富多塞即位（约591年）起，僧祇城朝中多婆罗门，有船三十艘，至其使谒隋炀帝（610年）止。')],
    src='enwiki;suishu82_ws', reason='S3-G02-B5 (S133): S128 C015 add (R4 a)')

TAM = newp('tambralinga', fields={'name_en': 'Tambralinga', 'name_zh': '单马令', 'enwiki': 'Tambralinga', 'founder_en': 'Duoxuji', 'founder_zh': '多须机'},
    spans=[{'start': 1001, 'end': 1272, 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;songshi489_ws',
            'note_en': 'S3-G02-B5 (S133): the kingdom of Nakhon Si Thammarat on the east coast of the peninsula (Danmeiliu 丹眉流 in the Song shi, Danmaling 单马令 in the Zhu fan zhi). ' + R4N[0] + 'its ruler Duoxuji (多须机) sent nine envoys to the Song in Xianping 4 (1001) (Song shi ch. 489); embassies again in 1016 and 1070; the Wat Sema Mueang inscription (1230) of King Chandrabhanu Sri Dharmaraja, who invaded Sri Lanka (1247) and made himself king of Jaffna. The span runs from the first embassy to the end of the Padmavamsa line (c. 1272), after which princes appointed from Phetchaburi–Ayodhya ruled the city as a Siamese müang (recorded i5_v1 in S133). Its standing under Srivijaya, Pagan and Angkor in the 11th–12th centuries is disputed (tributary claims in the Chinese geographies; Wyatt and Jacq-Hergoualc\'h doubt them). ' + T_A[0] + 'the Song court\'s record of the embassy of 1001 (Song shi ch. 489), within the first half.',
            'note_zh': 'S3-G02-B5（S133）：半岛东岸那空是贪玛叻之王国（《宋史》作丹眉流，《诸蕃志》作单马令）。' + R4N[1] + '咸平四年（1001年）其主多须机遣使九人入宋（《宋史》卷489）；1016、1070年再遣使；1230年玛哈泰寺碑载国王旃陀罗巴努（室利达摩罗阇），其于1247年侵锡兰，自立为贾夫纳王。时段自首次遣使至莲花世系断绝（约1272年），其后由佛丕—阿瑜陀耶委派之王子以暹罗属城治之（S133记为i5_v1）。11—12世纪其于室利佛逝、蒲甘、吴哥之地位有争议（中国地理书载为属国；怀亚特与雅克-赫古阿尔克存疑）。' + T_A[1] + '宋廷所记1001年遣使（《宋史》卷489），在前半期。'}],
    phases=[P(1001, 1025, 'Embassies to the Song', '遣使宋朝',
              'From Duoxuji\'s embassy (1001): a Vaishnava court of the Bay of Nakhon Si Thammarat dealing directly with the Song, until the Chola raid on Srivijaya and its allies (1025).',
              '自多须机遣使（1001年）起：那空是贪玛叻湾之毗湿奴派朝廷直接通宋，至朱罗袭室利佛逝及其盟国（1025年）止。'),
            P(1025, 1247, 'Tambralinga after the Chola raid', '朱罗来袭后之单马令',
              'Long phase: no datable turning point inside it (the Pagan and Angkorian claims are undated). From the Chola raid (1025): the Padmavamsa kings, Sinhalese monks and Theravada Buddhism, embassies of 1070 and the inscription of 1230, until Chandrabhanu\'s invasion of Sri Lanka (1247).',
              '长阶段：其间无可确定年份之转折点（蒲甘、吴哥之宗主说无确年）。自朱罗来袭（1025年）起：莲花世系诸王、僧伽罗僧人与上座部佛教，1070年遣使与1230年碑铭，至旃陀罗巴努侵锡兰（1247年）止。'),
            P(1247, 1272, 'Chandrabhanu\'s wars in Sri Lanka', '旃陀罗巴努之锡兰战争',
              'From Chandrabhanu\'s first invasion of Sri Lanka (1247): his kingdom in Jaffna and the defeats of 1258–1262, until the end of the Padmavamsa line (c. 1272).',
              '自旃陀罗巴努首侵锡兰（1247年）起：其据贾夫纳称王，1258—1262年战败，至莲花世系断绝（约1272年）止。')],
    src='enwiki;songshi489_ws', reason='S3-G02-B5 (S133): S128 C026 add (R4 a)')

BUT_END = 1597 if SW['D5'] == 'a' else 1521
BUT = newp('butuan', codes='PHL', fields={'name_en': 'Butuan', 'name_zh': '蒲端', 'enwiki': 'Butuan (historical polity)', 'founder_en': 'Kiling', 'founder_zh': '其陵'},
    spans=[{'start': 1001, 'end': BUT_END, 'certainty': 'disputed', 'source': 'enwiki;songshi489_ws' + (';pigafetta' if SW['D5'] == 'b' else ''),
            'note_en': 'S3-G02-B5 (S133): the gold-trading rajahnate of the Agusan river mouth in north-eastern Mindanao, with the balangay boat burials and the Butuan ivory seal. It passes the bayan filter by F3 (R2 a: its rajahs held the Caraga coast and Limasawa\'s ruler was a brother, Pigafetta) and R4 a: its king Qiling (其陵, Kiling) sent tribute several times in 998–1007, the first dated mission on 17 March 1001, and king Xilipa Daxiazhi (悉离琶大遐至, Sri Bata Shaja) sent a memorial on a gold tablet; missions in 1011 (Song shi ch. 489). The Nanhai zhi (1304) reports a Bruneian conquest of Butuan, Sulu and Ma-i, later undone. '
                       + ('Ends with the Jesuit mission (1596) and the first church (8 September 1597), which brought Butuan under Spanish rule; Silongan (baptised Felipe) the last rajah (S133 D5 a). '
                          if SW['D5'] == 'a' else
                          'Ends after the last contemporary record of its rajah before the Spanish, Siagu, who met Magellan at Limasawa (March 1521) (S133 D5 b). ')
                       + T_A[0] + 'the Song court\'s record of the embassy of 1001 (Song shi ch. 489), within the first half.',
            'note_zh': 'S3-G02-B5（S133）：棉兰老岛东北阿古桑河口以黄金贸易著称之拉惹国，有巴朗盖船葬与蒲端象牙印。依F3通过巴扬筛选（R2 a：其拉惹据卡拉加沿海，利马萨瓦之王为其兄弟，皮加费塔），亦合R4 a：其王其陵于998—1007年间屡次入贡，首次有确日之使团在1001年3月17日，其后国主悉离琶大遐至以金版镌表来上；1011年再遣使（《宋史》卷489）。《南海志》（1304年）载浡泥曾征服蒲端、苏禄、麻逸，后各复国。'
                       + ('以耶稣会传教（1596年）与首座教堂落成（1597年9月8日）使蒲端归西班牙统治而止；末代拉惹为西隆甘（受洗名费利佩）（S133 D5 a）。'
                          if SW['D5'] == 'a' else
                          '以西班牙人到来前最后一位见于同时代记载之拉惹西亚古于利马萨瓦会见麦哲伦（1521年3月）而止（S133 D5 b）。')
                       + T_A[1] + '宋廷所记1001年遣使（《宋史》卷489），在前半期。'}],
    phases=[P(1001, 1521, 'Butuan of the Song embassies', '遣使宋朝之蒲端',
              'Long phase: no datable turning point between the embassies of 1001–1011 and the Spanish contact. From King Kiling\'s embassy (1001): gold working, boat building and trade with Champa, China and Brunei, until Magellan\'s meeting with Rajah Siagu (1521).',
              '长阶段：1001—1011年遣使与西班牙人接触之间无可确定年份之转折点。自其陵王遣使（1001年）起：金器、造船，与占城、中国、浡泥贸易，至麦哲伦会见拉惹西亚古（1521年）止。')]
           + ([P(1521, 1597, 'Siagu to Silongan', '西亚古至西隆甘',
                 'From the meeting with Magellan at Limasawa (1521): the rajahs Siagu, Linampas and Silongan, Legazpi\'s paper encomienda (1571), until the Jesuit mission and the first church (1597).',
                 '自于利马萨瓦会见麦哲伦（1521年）起：拉惹西亚古、林南帕斯、西隆甘，黎牙实比纸面之委托监护（1571年），至耶稣会传教与首座教堂（1597年）止。')] if SW['D5'] == 'a' else []),
    src='enwiki;songshi489_ws', reason='S3-G02-B5 (S133): S128 C043 add (R2 a, R4 a)')

if SW['D4'] == 'b':
    MAI = newp('mai', codes='PHL', fields={'name_en': 'Ma-i', 'name_zh': '麻逸', 'enwiki': 'Ma-i'},
        spans=[{'start': 971, 'end': 1339, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;songshi186_ws',
                'note_en': 'S3-G02-B5 (S133) D4 b: a trading polity of Mindoro (or Bay, Laguna) in the Chinese records: among the countries trading at Guangzhou from 971 (Song shi ch. 186), described in the Zhu fan zhi (1225) with officials under white parasols and the dependants Sandao and Pulilu, and in the Daoyi zhilüe (1349); the last dated reference c. 1339. Passes R2 a by F3 (dependants). ' + T_A[0] + 'the Song record of 971 (Song shi ch. 186), within the first half.',
                'note_zh': 'S3-G02-B5（S133）D4 b：中国记载中民都洛（或拉古纳湾）之贸易政权：971年起列于广州通商诸国（《宋史》卷186），《诸蕃志》（1225年）记其官吏用白伞及属国三屿、蒲里噜，又见《岛夷志略》（1349年）；末次有年份之记载约在1339年。依F3（有属国）通过R2 a。' + T_A[1] + '宋971年之记载（《宋史》卷186），在前半期。'}],
        phases=[P(971, 1339, 'Ma-i of the Song and Yuan traders', '宋元商贾所记之麻逸',
                  'Long phase: no datable turning point. From the first record of its trade at Guangzhou (971), until the last reference (c. 1339).',
                  '长阶段：无可确定年份之转折点。自首次见于广州通商（971年）起，至末次记载（约1339年）止。')],
        src='enwiki;songshi186_ws', reason='S3-G02-B5 (S133) D4 b: S128 C044 added')
else:
    MAI = None
NEWP = tuple(v for v in (PAN, LANG, CHI, TAM, BUT, MAI) if v)

# ------------------------------------------------------------------ 3. names
NAMES = [
    (TON, 'alternative', 'Tundun', '通敦', 900, 900, 'Name in the Laguna Copperplate Inscription (900), read by Postma', '拉古纳铜板铭文（900年）中之名称，波斯特马释读'),
    (TON, 'alternative', 'Kingdom of Tondo', '汤都王国', '', '', 'Spanish and later popular name; Tondo was a bayan led by a lakan (San Buenaventura, 1613)', '西班牙人及后世通俗称呼；汤都实为拉坎所领之巴扬（圣布埃纳文图拉，1613年）'),
    (MAY, 'alternative', 'Kingdom of Luzon', '吕宋', '', '', 'Name of Maynila (or of the Manila Bay polities together) in Portuguese, Spanish and Chinese records (Lusong, 吕宋)', '葡萄牙、西班牙及中国记载对梅尼拉（或马尼拉湾诸政权合称）之称呼'),
    (CEB, 'alternative', 'Sugbu', '宿务', '', '', 'Cebuano name; Zubu in Pigafetta', '宿务语名称；皮加费塔作Zubu'),
    (SIN, 'alternative', 'Temasek', '淡马锡', '', '', 'Older name of the island and town; Danmaxi (单马锡) in Wang Dayuan\'s Daoyi zhilüe (1349)', '岛与城之旧称；汪大渊《岛夷志略》（1349年）作单马锡'),
    (MAL, 'alternative', 'Manlajia', '满剌加', '', '', 'Name in the Ming records (满剌加, Ming shi ch. 325)', '明代史籍之称（《明史》卷325）'),
    (JOH, 'alternative', 'Johor-Riau', '柔佛—廖内', 1722, 1784 if SW['D1'] == 'a' else 1824, 'The sultanate with its seat at Riau under the Bugis Yang di-Pertuan Muda', '武吉斯副王时期以廖内为驻地之苏丹国'),
    (PAN, 'alternative', 'Panpan', '盘盘', '', '', 'Chinese name (盤盤) in the Liang shu and the Tang histories', '《梁书》与唐史之名称'),
    (LANG, 'alternative', 'Lang-ya-xiu', '狼牙脩', '', '', 'Name in the Liang shu (狼牙脩); Lang-jia-shu in Yi Jing, Lingyasijia in the Zhu fan zhi', '《梁书》之名称；义净作郎迦戍，《诸蕃志》作凌牙斯加'),
    (CHI, 'alternative', 'Raktamrittika', '赤土', '', '', 'Sanskrit "red earth", the equivalent of 赤土 (the Buddhagupta stone)', '梵语“红土”，即赤土（佛陀笈多石刻）'),
    (TAM, 'alternative', 'Danmeiliu', '丹眉流', '', '', 'Name in the Song shi (丹眉流); Danmaling (单马令) in the Zhu fan zhi', '《宋史》之名称；《诸蕃志》作单马令'),
    (BUT, 'alternative', 'Puduan', '蒲端', '', '', 'Name in the Song shi (蒲端)', '《宋史》之名称'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

def clip_name(pid, end, why):
    for r in d.t['polity_names']:
        if r['polity_id'] == pid and r['end'] and int(r['end']) > end:
            d._note('set_name', pid, f'{r["name_en"]} ({r["name_type"]}): end {r["end"]} -> {end}. {why}', W)
            r['end'] = str(end)
            if r['start'] and int(r['start']) > end:
                d._note('delete_row', pid, f'polity_names: {r["name_en"]} {r["start"]}–{r["end"]} (after the polity\'s end). {why}', W)
                d.t['polity_names'].remove(r)
    d._touch('polity_names')

# ------------------------------------------------------------------ 4. spans
d.set_span(TON, 1, start_precision='circa', certainty='disputed', source='enwiki',
           note_en='The Tagalog and Kapampangan bayan on the northern side of the Pasig delta, led by a lakan, the most senior of its datus. First named in the Laguna Copperplate Inscription (21 April 900) as Tundun, whose leader (the senapati Jayadewa, in Postma\'s reading) witnessed a debt release; the next records are the 16th-century Bruneian and Spanish accounts (the Ming "Lüsong" embassies of 1372–1410 may be Tondo\'s or Maynila\'s). It passes the bayan filter by F3 (R2 a): Tondo and Maynila shared a monopoly of the Chinese trade and led an alliance of the Bulacan and Pampanga settlements, though Lakandula told Goiti there was "no single king over these lands". Ends with Lakandula\'s submission to Legazpi and the Spanish city of Manila (1571); the native line kept its standing until the Tondo conspiracy (1587–1588). ' + T_A[0] + 'the Laguna Copperplate Inscription (900), within the first half.',
           note_zh='巴石河三角洲北岸之他加禄与邦板牙巴扬，由众达图之长拉坎统领。最早见于拉古纳铜板铭文（900年4月21日），作Tundun，其首领（据波斯特马释读为将军贾亚德瓦）见证一笔债务之免除；其后之记载为16世纪之浡泥与西班牙记述（明代1372—1410年之“吕宋”入贡或属汤都，或属梅尼拉）。依F3通过巴扬筛选（R2 a）：汤都与梅尼拉共享中国贸易之垄断，并领导布拉干与邦板牙诸聚落之联盟，惟拉坎杜拉告戈伊蒂“此地并无一统之王”。以拉坎杜拉归附黎牙实比、西班牙马尼拉城建立（1571年）而止；土著世系之地位保持至汤都密谋（1587—1588年）。' + T_A[1] + '拉古纳铜板铭文（900年），在前半期。')
d.set_span(MAY, 1, start_precision='circa', certainty='probable', source='enwiki',
           note_en='The fortified Tagalog bayan on the southern side of the Pasig delta, ruled by rajahs of a house linked to Brunei: by tradition founded or taken over around 1500, when Sultan Bolkiah of Brunei attacked Tondo to break its hold on the China trade (the "Battle of Manila (1500)"). It passes the bayan filter by F3 (R2 a): with Tondo it led the Manila Bay alliance and held Namayan and the river settlements under its influence. Its rajahs (Salalila, his widow, Ache, Sulayman) succeeded within the house, so the Bruneian link is a vassalage that passes I5 V1–V3. Ends when Legazpi declared Maynila the Spanish city of Manila (24 June 1571) after agreements with Rajah Matanda, Lakandula and Sulayman. ' + T_A[0] + 'the account of Prince Ache (the later Rajah Matanda) captured by Elcano\'s ships in 1521, within the first half.',
           note_zh='巴石河三角洲南岸设防之他加禄巴扬，由与浡泥相联之王室拉惹统治：据传约1500年浡泥苏丹博尔基亚攻汤都以打破其对华贸易之控制时建立或接管（“1500年马尼拉之战”）。依F3通过巴扬筛选（R2 a）：与汤都共领马尼拉湾联盟，纳马延及沿河聚落受其影响。其拉惹（萨拉利拉、其遗孀、阿切、苏莱曼）在王室内继承，故与浡泥之关系为合于I5 V1—V3之藩属。以黎牙实比与拉惹马坦达、拉坎杜拉、苏莱曼议定后宣布梅尼拉为西班牙马尼拉城（1571年6月24日）而止。' + T_A[1] + '1521年埃尔卡诺船队所俘王子阿切（后之拉惹马坦达）之记述，在前半期。')
CEB_START = 1521 if SW['D3'] == 'a' else 1400
d.set_span(CEB, 1, start=CEB_START, drop_phases=True, start_precision='' if SW['D3'] == 'a' else 'century', certainty='probable' if SW['D3'] == 'a' else 'disputed',
           source='enwiki;pigafetta',
           note_en=(('The Cebuano rajahnate of Sugbu at Singhapala, first recorded by Pigafetta when Magellan reached its port (7 April 1521): Rajah Humabon, who asked tribute of visiting ships, was baptised with his chiefs (14 April 1521) and asked Magellan to subdue Lapulapu of Mactan, whose chiefs "would not obey the King of Zubu since they are of the same status" (Pigafetta). Start at the first attested ruler (I4 v1.16; S133 D3 a). Nominal start: mid-15th century (Sri Lumay, a Chola prince in the Aginid chronicle, published in 1952 and widely held to be a modern composition; a Suwu appears in the Zhu fan zhi of 1225). '
                     if SW['D3'] == 'a' else
                     'The Cebuano rajahnate of Sugbu at Singhapala, counted from the 15th century on the Aginid tradition of its founder Sri Lumay (S133 D3 b; the chronicle was published in 1952 and its authenticity is disputed); first recorded by Pigafetta (April 1521), who describes Rajah Humabon. ')
                    + 'Ends with the conquest by Legazpi (1565) and Rajah Tupas\'s treaty of submission. It passes the bayan filter by F3 (R2 a) as the ruling settlement of Cebu island with the allied chiefs of Mactan and the neighbouring islands, though Lapulapu defied it. ' + T_A[0] + 'Pigafetta\'s account (1521), ' + ('within the polity\'s years.' if SW['D3'] == 'a' else 'after the midpoint, so tier B.')),
           note_zh=(('宿务之宿务语拉惹国，都辛哈帕拉，最早见于皮加费塔记麦哲伦船队抵其港（1521年4月7日）：拉惹胡马邦向来船索贡，与其属下首领受洗（1521年4月14日），并请麦哲伦征服麦克坦之拉普拉普，麦克坦首领称“既同为一等，不服宿务之王”（皮加费塔）。以首位可考之君主起算（I4 v1.16；S133 D3 a）。名义起始：15世纪中叶（《阿吉尼德》所载朱罗王子室利·鲁迈；该书1952年刊布，多认为系近代所作；《诸蕃志》（1225年）有“苏物”）。'
                     if SW['D3'] == 'a' else
                     '宿务之宿务语拉惹国，都辛哈帕拉，据《阿吉尼德》所载开国者室利·鲁迈之传说自15世纪起算（S133 D3 b；该书1952年刊布，真伪有争议）；最早见于皮加费塔（1521年4月），记拉惹胡马邦。')
                    + '以黎牙实比征服（1565年）及拉惹图帕斯订约归附而止。依F3通过巴扬筛选（R2 a），为宿务岛之统治聚落，有麦克坦及邻岛之盟友首领，惟拉普拉普抗命。' + T_A[1] + '皮加费塔之记述（1521年），' + ('在政权存续期内。' if SW['D3'] == 'a' else '在中点之后，故为B级。')))
if SW['D3'] == 'b':
    d.set_polity(CEB, evidence_tier='B', source='enwiki;pigafetta')
else:
    d.set_polity(CEB, evidence_tier='A', source='enwiki;pigafetta')
SIN_START = 1299 if SW['D7'] == 'a' else 1330
d.set_span(SIN, 1, start=SIN_START, start_precision='circa', certainty='disputed', source='enwiki',
           note_en=(('The Malay kingdom on Temasek, counted from its founding by Sang Nila Utama (Sri Tri Buana), a prince from Palembang, in 1299 according to the Malay Annals (the year calculated back from Parameswara\'s death in the Ming records): a narrative tradition about a possibly historical founder, supported by the 14th-century walled settlement and palace site at Fort Canning (Miksic), kept as circa and disputed (I4 v1.16; S133 D7 a). '
                     if SW['D7'] == 'a' else
                     'The Malay kingdom on Temasek, counted from its first record (S133 D7 b): Wang Dayuan visited Danmaxi about 1330 and describes a chief, a walled town on the hill (Ban Zu) and a Siamese fleet of about 70 ships repelled a few years earlier (Daoyi zhilüe, 1349). Nominal start: 1299 (Sang Nila Utama\'s founding in the Malay Annals, whose four kings before Parameswara are uncorroborated). ')
                    + 'Wang Dayuan\'s word for its ruler (酋長, chief) may mark a dependant of Siam or Majapahit. Majapahit attacked it about 1350; it was sacked in 1398 (by Majapahit in the Malay Annals, by Siam in the Portuguese accounts), and its last king Parameswara fled to found Malacca. ' + T_B[0] + 'the first contemporary record is Wang Dayuan\'s, written in 1349, after the midpoint.'),
           note_zh=(('淡马锡岛上之马来王国，自巨港王子桑·尼拉·乌他玛（室利·特里·布瓦纳）开国起算，《马来纪年》作1299年（据明代记载之拜里迷苏剌卒年逆推）：为关于可能真实之开国者之叙事传统，有福康宁山14世纪城垣与宫殿遗址为佐证（米克西克），保留为“约”并标争议（I4 v1.16；S133 D7 a）。'
                     if SW['D7'] == 'a' else
                     '淡马锡岛上之马来王国，自首次记载起算（S133 D7 b）：汪大渊约1330年至单马锡，记其酋长、山上城郭（班卒）及数年前击退暹罗约七十艘战船（《岛夷志略》，1349年）。名义起始：1299年（《马来纪年》所载桑·尼拉·乌他玛开国，拜里迷苏剌以前四王无旁证）。')
                    + '汪大渊称其君为“酋长”，或表明其为暹罗或满者伯夷之属。约1350年满者伯夷来攻；1398年城破（《马来纪年》作满者伯夷，葡萄牙记载作暹罗），末王拜里迷苏剌出走，建马六甲。' + T_B[1] + '最早之同时代记载为汪大渊1349年所撰，在中点之后。'))
d.set_span(MAL, 1, start=1400, start_precision='circa', certainty='probable', source='enwiki;britannica_malacca;mingshi325_ws',
           note_en='From Parameswara\'s settlement at the mouth of the Bertam (Malacca) river after his flight from Singapura (c. 1400; Britannica "founded about 1400", "1403?"). The Ming envoy Yin Qing found it in 1403 "without a king, not called a state, subject to Siam" (Ming shi ch. 325); Parameswara\'s envoys reached Nanjing in 1405 and he was invested as king of Malacca, the start of Ming protection against Siam. Malacca fell to the Portuguese on 15 August 1511; Sultan Mahmud Shah held Bintan until the Portuguese razed it (1526) and died at Kampar (1528): losing the capital while holding territory is not a gap (§3.3a). His son Alauddin Riayat Shah II founded Johor and another son Perak. ' + T_A[0] + 'the Ming records of 1403–1405 (Ming shilu; Ming shi ch. 325), within the first half.',
           note_zh='自拜里迷苏剌逃离新加坡后定居于伯淡（马六甲）河口起（约1400年；大英百科：“约1400年建立”“1403年？”）。明使尹庆1403年至其地，见其“无王，亦不称国，服属暹罗”（《明史》卷325）；1405年其使至南京，封为满剌加国王，自此受明保护以抗暹罗。1511年8月15日马六甲陷于葡萄牙；苏丹马哈茂德沙据民丹至1526年为葡人所毁，1528年卒于甘巴：失都城而仍保有土地不构成中断（§3.3a）。其子阿劳丁·里亚特沙二世建柔佛，另一子建霹雳。' + T_A[1] + '明1403—1405年之记载（《明实录》；《明史》卷325），在前半期。')
d.set_span(PAH, 1, certainty='probable', source='enwiki',
           note_en='The sultanate founded when Sultan Mansur Shah of Malacca exiled his son Raja Muhammad and installed him in Pahang with a court and a bendahara (c. 1470), after the Malaccan conquest of the old Pahang kingdom (1454). A vassal of Malacca to 1511 (Malacca installed the first two sultans, but it never removed a ruler of Pahang, whose kings then succeeded within their own house, made war on Terengganu and quarrelled openly with Malacca: I5 V1–V3 hold from the founding). Ends when Aceh sacked Pahang and Sultan Abdul Jalil Shah III (Raja Bujang) fled to Lingga (1617); nominally continued until 1623, when he became sultan of Johor and the two thrones were joined. ' + T_A[0] + 'the inscription on Sultan Muhammad Shah\'s tomb at Langgar (17 September 1475), within the first half.',
           note_zh='马六甲苏丹曼苏尔沙放逐其子拉惹穆罕默德，命其率朝臣与宰相至彭亨为苏丹（约1470年）而建，此前马六甲已征服旧彭亨王国（1454年）。1511年以前为马六甲之藩属（马六甲立前二任苏丹，然从未废黜彭亨君主，其后王位在本家族内继承，彭亨亦自攻登嘉楼，并与马六甲公开交恶：自建国起即合于I5 V1—V3）。以亚齐攻破彭亨、苏丹阿卜杜勒·贾利勒沙三世（拉惹布章）逃往林加（1617年）而止；名义上延续至1623年，其年其人成为柔佛苏丹，两国王位合一。' + T_A[1] + '朗加尔之苏丹穆罕默德沙墓碑铭文（1475年9月17日），在前半期。')
KED_END = 1803 if SW['D8'] == 'a' else 1821
d.set_span(KED, 1, end=KED_END, certainty='disputed', source='enwiki;sharom1971', drop_phases=True,
           note_en='Malay sultanate of Kedah, counted from the late 15th century (S64a): an Acehnese account (Winstedt) dates the ruler\'s conversion to Islam to 1474, and the Malay Annals have a raja of Kedah seek the nobat from Sultan Mahmud of Malacca; Tomé Pires (c. 1512–1515) describes it as a dependant of Siam. Traditional (nominal) start: 330 (the Hindu line from Merong Mahawangsa in the Hikayat Merong Mahawangsa and the 1928 genealogy; the sultans from 1136). Kedah sent the bunga mas to Siam while keeping its own succession and army; Aceh took it and carried off Sultan Sulaiman Shah II (1619); it leased Penang to the British (1786) and ceded Province Wellesley (1800). '
                   + ('Ends when the king of Siam forced Sultan Dziaddin Mukarram Shah II to abdicate and installed his nephew Ahmad Tajuddin Halim Shah II (1803; I5 V1: an overlord who removes and appoints a ruler; S133 D8 a); Siam also made Tunku Bisnu ruler of Setul (1808). Nominally continued until the Siamese invasion of 1821; the restored sultanate of 1842–1909 is left to B10. '
                      if SW['D8'] == 'a' else
                      'Ends with the Siamese invasion (November 1821) and direct Siamese rule (S133 D8 b); the restored sultanate of 1842–1909 is left to B10. ')
                   + T_A[0] + 'Pires\'s Suma Oriental (c. 1512–1515), within the first half.',
           note_zh='马来吉打苏丹国，自15世纪末起算（S64a）：亚齐方面记载（温斯泰德引）定其君主改宗伊斯兰于1474年，《马来纪年》载吉打王求马六甲苏丹马哈茂德赐诺巴特乐；托梅·皮雷斯（约1512—1515年）述其为暹罗藩属。传统（名义）起始：330年（《墨荣·摩诃旺沙传》与1928年世系所载自墨荣·摩诃旺沙起之印度教王系；苏丹自1136年起）。吉打向暹罗进贡金银花而自主继承、自有军队；亚齐攻取吉打，掳苏丹苏莱曼沙二世（1619年）；租借槟榔屿予英国（1786年），割威省（1800年）。'
                   + ('以暹罗国王逼苏丹迪亚乌丁·穆卡拉姆沙二世退位、立其侄艾哈迈德·塔朱丁·哈利姆沙二世（1803年；I5 V1：宗主废立君主；S133 D8 a）而止；暹罗又立东姑比斯努为沙敦王（1808年）。名义上延续至1821年暹罗入侵；1842—1909年复立之苏丹国留待B10。'
                      if SW['D8'] == 'a' else
                      '以暹罗入侵（1821年11月）及其直接统治而止（S133 D8 b）；1842—1909年复立之苏丹国留待B10。')
                   + T_A[1] + '皮雷斯《东方志》（约1512—1515年），在前半期。')
if SW['D8'] == 'a':
    clip_name(KED, 1803, 'S133 D8 a: Kedah ends 1803')

# Johor (D1, D2)
JOH_END = 1784 if SW['D1'] == 'a' else 1824
JN1 = ('Founded by Alauddin Riayat Shah II, son of the last sultan of Malacca, after his father\'s death at Kampar (1528), with its seat on the Johor river (Johor Lama). Johor fought the Portuguese at Malacca and Aceh in the "triangular war" (Aceh sacked Johor Lama in 1564 and Batu Sawar in 1613), joined Pahang to its throne in 1623, helped the Dutch take Malacca (1641) and lost Batu Sawar to Jambi (1673). The Malacca house ended with the murder of Mahmud Shah II (1699) and the Bendahara Abdul Jalil became sultan: one polity across the two houses (S25, R2 internal). ',
       '马六甲末代苏丹之子阿劳丁·里亚特沙二世于其父卒于甘巴（1528年）后所建，驻柔佛河畔（旧柔佛）。柔佛于“三角战争”中与马六甲之葡萄牙人及亚齐相争（亚齐1564年破旧柔佛，1613年破峇株沙瓦），1623年兼领彭亨王位，助荷兰取马六甲（1641年），1673年峇株沙瓦为占碑所破。马六甲王系以马哈茂德沙二世遇弑（1699年）而绝，宰相阿卜杜勒·贾利勒继位：两王系同为一个政权（S25，R2内部更替）。')
JN_KECIL = ('In February 1718 Raja Kecil of Siak, claiming to be Mahmud Shah II\'s posthumous son, took the capital with Minangkabau and Orang Laut forces and reigned at Riau as Sultan Abdul Jalil Rahmat Shah until the Bugis drove him out and crowned Sulaiman, son of Abdul Jalil IV (4 October 1722): ',
            '1718年2月，自称马哈茂德沙二世遗腹子之锡亚克拉惹基吉率米南加保人与海人取其都城，以苏丹阿卜杜勒·贾利勒·拉赫马特沙之号在廖内称王，至武吉斯人逐之、立阿卜杜勒·贾利勒四世之子苏莱曼（1722年10月4日）止：')
JN_END = (('From 1722 the Bugis Yang di-Pertuan Muda held effective power (effective_ruler rows; gov.mon.dual). Ends with the treaty of 10 November 1784, made on board the Utrecht after the Riau War, by which Mahmud Shah III received Johor, Pahang and Riau "as a lawful and perpetual fief" of the VOC and admitted a Dutch Resident (JSEAS; Cornell eCommons; R7 a, S133 D1 a). Nominally continued until 1824 (the Anglo-Dutch Treaty divided Johor and Riau-Lingga); the Dutch left Riau in 1787 and returned in 1818. '
           if SW['D1'] == 'a' else
           'From 1722 the Bugis Yang di-Pertuan Muda held effective power (effective_ruler rows; gov.mon.dual). The VOC treaty of 1784 (a perpetual fief with a Resident) is a phase here (S133 D1 b); ends with the Anglo-Dutch Treaty (1824), which divided the sultanate into Johor and Riau-Lingga. '),
          ('1722年起武吉斯副王掌实权（effective_ruler行；gov.mon.dual）。以廖内战争后于乌得勒支号上所订1784年11月10日条约而止：马哈茂德沙三世受柔佛、彭亨、廖内为荷兰东印度公司“合法永久之封地”，并接纳荷兰驻扎官（JSEAS；康奈尔eCommons；R7 a，S133 D1 a）。名义上延续至1824年（英荷条约分柔佛与廖内—林加）；荷兰人1787年撤离廖内，1818年复至。'
           if SW['D1'] == 'a' else
           '1722年起武吉斯副王掌实权（effective_ruler行；gov.mon.dual）。1784年荷兰东印度公司条约（永久封地并派驻扎官）于此为一阶段（S133 D1 b）；以英荷条约（1824年）将苏丹国分为柔佛与廖内—林加而止。'))
if SW['D2'] == 'a':
    d.set_span(JOH, 1, end=1722, source='enwiki')
    d.join_spans(JOH, source='enwiki', reason='S133 D2 a: Raja Kecil reigned in Johor itself 1718–1722 (no gap; the R2 title rule)')
    d.set_span(JOH, 1, end=JOH_END, certainty='probable', source='enwiki;jseas_dutch_singapore;cornell_riau', drop_phases=True,
               note_en=JN1[0] + JN_KECIL[0] + 'a usurping claimant inside the same state, reversed within four years, so not a gap (the R2 title rule; S133 D2 a). ' + JN_END[0] + T_A[0] + 'the Portuguese records of Alauddin Riayat Shah II\'s wars and the Ming records of Johor (柔佛), within the first half.',
               note_zh=JN1[1] + JN_KECIL[1] + '为同一国家内之篡位者，四年内被推翻，故不构成中断（R2头衔规则；S133 D2 a）。' + JN_END[1] + T_A[1] + '葡萄牙所记阿劳丁·里亚特沙二世之战事及明代所记柔佛，在前半期。')
else:
    d.set_span(JOH, 1, source='enwiki',
               note_en=JN1[0] + 'The span ends with Raja Kecil\'s seizure of the throne (1718). ' + T_A[0] + 'the Portuguese records of Alauddin Riayat Shah II\'s wars and the Ming records of Johor (柔佛), within the first half.',
               note_zh=JN1[1] + '本时段以拉惹基吉夺位（1718年）而止。' + T_A[1] + '葡萄牙所记阿劳丁·里亚特沙二世之战事及明代所记柔佛，在前半期。')
    d.set_span(JOH, 2, end=JOH_END, source='enwiki;jseas_dutch_singapore;cornell_riau', drop_phases=True,
               note_en='After a gap (1718–1722: Raja Kecil of Siak held the throne at Riau; S133 D2 b), the Bugis under Daeng Parani drove Raja Kecil out and crowned Sulaiman, son of the deposed Abdul Jalil IV (4 October 1722; §3.3: the son of the deposed sultan). ' + JN_END[0].rstrip(),
               note_zh='经中断（1718—1722年：锡亚克之拉惹基吉据廖内王位；S133 D2 b）后，武吉斯人逐之、立阿卜杜勒·贾利勒四世之子苏莱曼（1722年10月4日）（§3.3：被废苏丹之子）。' + JN_END[1])
if SW['D1'] == 'a':
    clip_name(JOH, 1784, 'S133 D1 a: Johor ends 1784 (R7 a)')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

rp(TON, [P(900, 1500, 'Tundun of the Laguna Copperplate', '拉古纳铜板之通敦',
           'Long phase: no datable turning point for six centuries. From the first record (900): the Pasig delta bayan of the inscription, trading with Java and later with China, until the Bruneian attack and the rise of Maynila (c. 1500).',
           '长阶段：六百年间无可确定年份之转折点。自首次记载（900年）起：铭文所见巴石河三角洲之巴扬，通爪哇，后通中国，至浡泥来攻、梅尼拉兴起（约1500年）止。'),
         P(1500, 1571, 'Lakans of Tondo', '汤都之拉坎',
           'From the Bruneian attack on Tondo (c. 1500): Tondo beside a Bruneian-linked Maynila, Lakandula\'s control of the Chinese trade, until his submission to Legazpi (1571).',
           '自浡泥攻汤都（约1500年）起：汤都与亲浡泥之梅尼拉并立，拉坎杜拉掌控对华贸易，至其归附黎牙实比（1571年）止。')])
rp(MAY, [P(1500, 1521, 'Bruneian foundation', '浡泥所立',
           'From the Bruneian attack on Tondo and the installation of a Bruneian-linked house at Maynila (c. 1500): Rajah Salalila\'s fortified town, until his death and the regency of his widow (c. 1521).',
           '自浡泥攻汤都并于梅尼拉立亲浡泥之王室（约1500年）起：拉惹萨拉利拉之设防城镇，至其卒、遗孀摄政（约1521年）止。'),
         P(1521, 1571, 'Rajah Matanda and Rajah Sulayman', '拉惹马坦达与拉惹苏莱曼',
           'From the succession of Prince Ache (c. 1521), commander of the Bruneian fleet: the palisaded port, the burning of 1570 and the agreement with Legazpi, until the Spanish city of Manila (1571).',
           '自统领浡泥水军之王子阿切继位（约1521年）起：栅城港口、1570年之焚城与黎牙实比之议定，至西班牙马尼拉城建立（1571年）止。')])
if SW['D3'] == 'a':
    rp(CEB, [P(1521, 1565, 'Humabon and Tupas', '胡马邦与图帕斯',
               'Whole polity: from Magellan\'s arrival at Sugbu (April 1521), the baptism of Humabon and the battle of Mactan, to Rajah Tupas\'s submission to Legazpi (1565).',
               '全时段：自麦哲伦抵宿务（1521年4月）、胡马邦受洗与麦克坦之战起，至拉惹图帕斯归附黎牙实比（1565年）止。')], 'enwiki;pigafetta')
else:
    rp(CEB, [P(1400, 1521, 'Sugbu before the Spanish', '西班牙人到来前之宿务',
               'Long phase: no datable turning point. From the traditional founding by Sri Lumay (15th century): the port of Singhapala, until Magellan\'s arrival (1521).',
               '长阶段：无可确定年份之转折点。自传说中室利·鲁迈开国（15世纪）起：辛哈帕拉港，至麦哲伦到来（1521年）止。'),
             P(1521, 1565, 'Humabon and Tupas', '胡马邦与图帕斯',
               'From Magellan\'s arrival (1521), the baptism of Humabon and the battle of Mactan, to Rajah Tupas\'s submission to Legazpi (1565).',
               '自麦哲伦到来（1521年）、胡马邦受洗与麦克坦之战起，至拉惹图帕斯归附黎牙实比（1565年）止。')], 'enwiki;pigafetta')
rp(SIN, [P(SIN_START, 1350, 'Temasek and early Singapura', '淡马锡与早期新加坡拉',
           ('From the traditional founding by Sang Nila Utama (1299): the walled port on the Singapore River trading with the Yuan, the Siamese fleet repelled (c. 1330), until the Majapahit attack (c. 1350).'
            if SW['D7'] == 'a' else
            'From Wang Dayuan\'s visit to Danmaxi (c. 1330): the walled port trading with the Yuan, until the Majapahit attack (c. 1350).'),
           ('自传说中桑·尼拉·乌他玛开国（1299年）起：新加坡河畔与元朝通商之设防港口，击退暹罗水军（约1330年），至满者伯夷来攻（约1350年）止。'
            if SW['D7'] == 'a' else
            '自汪大渊至单马锡（约1330年）起：与元朝通商之设防港口，至满者伯夷来攻（约1350年）止。')),
         P(1350, 1398, 'Singapura between Siam and Majapahit', '暹罗与满者伯夷之间的新加坡拉',
           'From the Majapahit attack (c. 1350): the port claimed by Ayutthaya and Majapahit, Parameswara\'s reign, until the sack of 1398 and his flight to the peninsula.',
           '自满者伯夷来攻（约1350年）起：为阿瑜陀耶与满者伯夷所争之港口，拜里迷苏剌之治，至1398年城破、其出走半岛止。')])
rp(MAL, [P(1400, 1424, 'Parameswara and Megat Iskandar Shah', '拜里迷苏剌与梅加特·伊斯干达沙',
           'From Parameswara\'s settlement at the Bertam river mouth (c. 1400): Ming investiture (1405), the royal visits of 1411 and 1419 and the walled town, until the accession of Muhammad Shah (1424).',
           '自拜里迷苏剌定居伯淡河口（约1400年）起：受明册封（1405年），1411、1419年亲朝，筑城，至穆罕默德沙即位（1424年）止。'),
         P(1424, 1459, 'Muhammad Shah to Muzaffar Shah', '穆罕默德沙至穆扎法尔沙',
           'From Muhammad Shah\'s accession (1424): the sultan\'s title, Islamic court and maritime laws, the four shahbandars and the Siamese attacks repelled (1446, 1456), until the accession of Mansur Shah (1459).',
           '自穆罕默德沙即位（1424年）起：苏丹称号、伊斯兰化之宫廷与海事法、四港务官，击退暹罗来攻（1446、1456年），至曼苏尔沙即位（1459年）止。'),
         P(1459, 1488, 'Mansur Shah and Alauddin Riayat Shah', '曼苏尔沙与阿劳丁·里亚特沙',
           'From Mansur Shah\'s accession (1459): Tun Perak as bendahara, Pahang, Kampar, Siak and Indragiri brought under Malacca, until the accession of Mahmud Shah (1488).',
           '自曼苏尔沙即位（1459年）起：敦·霹雳为宰相，彭亨、甘巴、锡亚克、因德拉吉里归附马六甲，至马哈茂德沙即位（1488年）止。'),
         P(1488, 1511, 'Reign of Mahmud Shah', '马哈茂德沙之治',
           'From Mahmud Shah\'s accession (1488): the entrepôt at its height under the bendaharas Tun Perak and Tun Mutahir, Kelantan taken (1506), until the Portuguese capture of Malacca (1511).',
           '自马哈茂德沙即位（1488年）起：宰相敦·霹雳、敦·穆塔希尔时港口最盛，取吉兰丹（1506年），至葡萄牙攻陷马六甲（1511年）止。'),
         P(1511, 1528, 'Bintan and Kampar', '民丹与甘巴',
           'From the capture of Malacca (1511): the court at Bintan raiding Portuguese Malacca, until the Portuguese razed Bintan (1526) and Mahmud Shah died at Kampar (1528).',
           '自马六甲陷落（1511年）起：宫廷驻民丹，袭扰葡属马六甲，至葡人毁民丹（1526年）、马哈茂德沙卒于甘巴（1528年）止。')],
   'enwiki;britannica_malacca;mingshi325_ws')
rp(PAH, [P(1470, 1495, 'Muhammad Shah and Ahmad Shah', '穆罕默德沙与艾哈迈德沙',
           'From the installation of Raja Muhammad as sultan (c. 1470): two Malaccan princes at Pekan, the killing of Tun Telanai of Terengganu and the quarrels with Malacca, until Ahmad Shah\'s abdication (c. 1495).',
           '自拉惹穆罕默德立为苏丹（约1470年）起：两位马六甲王子驻北根，杀登嘉楼之敦·特拉奈，与马六甲交恶，至艾哈迈德沙退位（约1495年）止。'),
         P(1495, 1540, 'Mansur Shah I to Muzaffar Shah', '曼苏尔沙一世至穆扎法尔沙',
           'From the joint reign of Abdul Jalil and Mansur Shah I (c. 1495): the Ligor invasion repelled (1500), the fall of Malacca and the wars against the Portuguese (1522–1525), until the death of Muzaffar Shah (1540).',
           '自阿卜杜勒·贾利勒与曼苏尔沙一世共治（约1495年）起：击退六坤入侵（1500年），马六甲陷落与抗葡战争（1522—1525年），至穆扎法尔沙卒（1540年）止。'),
         P(1540, 1590, 'Zainal Abidin to Abdul Kadir', '扎伊纳尔·阿比丁至阿卜杜勒·卡迪尔',
           'From Zainal Abidin Shah\'s accession (1540): alliances with Johor against Portuguese Malacca (1550) and gold trade with Malacca, until the death of Abdul Kadir Alauddin Shah (1590).',
           '自扎伊纳尔·阿比丁沙即位（1540年）起：与柔佛联合攻葡属马六甲（1550年），与马六甲之黄金贸易，至阿卜杜勒·卡迪尔·阿劳丁沙卒（1590年）止。'),
         P(1590, 1617, 'Abdul Ghafur and the Acehnese wars', '阿卜杜勒·加福尔与亚齐战争',
           'From the death of Abdul Kadir (1590): Abdul Ghafur\'s Dutch alliance and Johor\'s attack (1612), until the Acehnese sack of Pahang (1617).',
           '自阿卜杜勒·卡迪尔卒（1590年）起：阿卜杜勒·加福尔与荷兰结盟，柔佛来攻（1612年），至亚齐攻破彭亨（1617年）止。')])
KED_PH = [P(1474, 1619, 'Kedah between Malacca and Siam', '马六甲与暹罗之间的吉打',
            'From the ruler\'s conversion to Islam (c. 1474): the nobat sought from Malacca, tribute to Siam and the pepper trade, until the Acehnese conquest (1619).',
            '自君主改宗伊斯兰（约1474年）起：求马六甲赐诺巴特乐，向暹罗进贡，胡椒贸易，至亚齐征服（1619年）止。'),
          P(1619, 1710, 'From the Acehnese conquest', '自亚齐征服起',
            'From the Acehnese conquest and the capture of Sulaiman Shah II (1619): the restored line under Rijaluddin Muhammad Shah, until the accession of Muhammad Jiwa Zainal Adilin II (1710).',
            '自亚齐征服、掳苏莱曼沙二世（1619年）起：里贾鲁丁·穆罕默德沙复兴王系，至穆罕默德·吉瓦·再纳·阿迪林二世即位（1710年）止。'),
          P(1710, 1786, 'Reign of Muhammad Jiwa II and his son', '穆罕默德·吉瓦二世及其子之治',
            'From Muhammad Jiwa Zainal Adilin II\'s accession (1710): his long reign and the Bugis wars, until the lease of Penang to the British (1786).',
            '自穆罕默德·吉瓦·再纳·阿迪林二世即位（1710年）起：其长期在位与武吉斯战争，至租借槟榔屿予英国（1786年）止。'),
          P(1786, KED_END, 'From the lease of Penang', '自租借槟榔屿起',
            ('From the lease of Penang (1786): the war with the East India Company (1791) and the cession of Province Wellesley (1800), until Siam forced Dziaddin II to abdicate (1803).'
             if SW['D8'] == 'a' else
             'From the lease of Penang (1786): the cession of Province Wellesley (1800), the Siamese-imposed succession of 1803 and the partition of Setul (1808), until the Siamese invasion (1821).'),
            ('自租借槟榔屿（1786年）起：与东印度公司之战（1791年）及割让威省（1800年），至暹罗逼迪亚乌丁二世退位（1803年）止。'
             if SW['D8'] == 'a' else
             '自租借槟榔屿（1786年）起：割让威省（1800年），1803年暹罗强定之继位与1808年分立沙敦，至暹罗入侵（1821年）止。'))]
rp(KED, KED_PH, 'enwiki;sharom1971')
JOH_PH = [P(1528, 1564, 'Alauddin Riayat Shah II at Johor Lama', '旧柔佛之阿劳丁·里亚特沙二世',
            'From the founding at Pekan Tua and Johor Lama (1528): attacks on Portuguese Malacca with Perak and Pahang, until the Acehnese sack of Johor Lama (1564).',
            '自于旧北干与旧柔佛立国（1528年）起：与霹雳、彭亨共攻葡属马六甲，至亚齐攻破旧柔佛（1564年）止。'),
          P(1564, 1623, 'Triangular war', '三角战争',
            'From the Acehnese sack of Johor Lama (1564): war against Portugal and Aceh, the Dutch treaties of 1606 and the sack of Batu Sawar (1613), until the accession of Abdul Jalil Shah III (1623).',
            '自亚齐攻破旧柔佛（1564年）起：与葡萄牙、亚齐交战，1606年与荷兰订约，峇株沙瓦被破（1613年），至阿卜杜勒·贾利勒沙三世即位（1623年）止。'),
          P(1623, 1673, 'Johor-Pahang under Abdul Jalil Shah III', '阿卜杜勒·贾利勒沙三世之柔佛—彭亨',
            'From Abdul Jalil Shah III\'s accession and the union with Pahang (1623): the Dutch conquest of Malacca with Johor\'s help (1641) and the war with Jambi, until Jambi sacked Batu Sawar (1673).',
            '自阿卜杜勒·贾利勒沙三世即位、兼领彭亨（1623年）起：助荷兰取马六甲（1641年），与占碑交战，至占碑攻破峇株沙瓦（1673年）止。'),
          P(1673, 1699, 'From the sack of Batu Sawar', '自峇株沙瓦被破起',
            'From the Jambi sack of Batu Sawar (1673): the court at Riau and Kota Tinggi, the Bugis help that won the war (1679) and the trade of Riau, until the murder of Mahmud Shah II (1699).',
            '自占碑攻破峇株沙瓦（1673年）起：宫廷驻廖内与哥打丁宜，武吉斯人助战获胜（1679年），廖内贸易，至马哈茂德沙二世遇弑（1699年）止。')]
if SW['D2'] == 'a':
    JOH_PH.append(P(1699, 1722, 'Abdul Jalil IV and Raja Kecil', '阿卜杜勒·贾利勒四世与拉惹基吉',
                    'From the Bendahara Abdul Jalil\'s accession (1699): the new Bendahara house, Raja Kecil\'s seizure of the throne (1718) and his reign at Riau, until the Bugis crowned Sulaiman (1722).',
                    '自宰相阿卜杜勒·贾利勒即位（1699年）起：宰相王系，拉惹基吉夺位（1718年）及其在廖内之治，至武吉斯人立苏莱曼（1722年）止。'))
else:
    JOH_PH.append(P(1699, 1718, 'Reign of Abdul Jalil Shah IV', '阿卜杜勒·贾利勒沙四世之治',
                    'From the Bendahara Abdul Jalil\'s accession (1699), until Raja Kecil took the throne (1718).',
                    '自宰相阿卜杜勒·贾利勒即位（1699年）起，至拉惹基吉夺位（1718年）止。'))
JOH_PH.append(P(1722, 1784, 'Bugis Yang di-Pertuan Muda', '武吉斯副王时期',
                'From the coronation of Sulaiman with Bugis help (1722): the Yang di-Pertuan Muda Daeng Marewah, Daeng Chelak, Daeng Kemboja and Raja Haji ruling from Riau, until the Riau War and the VOC treaty (1784).',
                '自武吉斯人助立苏莱曼（1722年）起：副王达因·马勒瓦、达因·车拉、达因·坎博扎、拉惹·哈只驻廖内掌政，至廖内战争与荷兰东印度公司条约（1784年）止。'))
if SW['D1'] == 'b':
    JOH_PH.append(P(1784, 1824, 'From the VOC treaty to the partition', '自荷兰东印度公司条约至分治',
                    'From the VOC treaty (1784): the Dutch fief and Resident, the court at Lingga, the Temenggong in Johor and Singapore and the Bendahara in Pahang, until the Anglo-Dutch Treaty (1824).',
                    '自荷兰东印度公司条约（1784年）起：荷兰封地与驻扎官，宫廷驻林加，天猛公据柔佛与新加坡，宰相据彭亨，至英荷条约（1824年）止。'))
rp(JOH, JOH_PH, 'enwiki;jseas_dutch_singapore;cornell_riau')
for pid in NEWP:
    PH[pid] = [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]
OLD = (KED, TON, SIN, CEB, MAL, PAH, MAY, JOH)
ALL = OLD + NEWP

# ------------------------------------------------------------------ 6. RULERS (enwiki polity articles, their infoboxes and ruler tables, "Sultan of Johor",
#     "Kedah Sultanate" (list of sultans), "Yang di-Pertuan Muda of Riau"; Ming shi ch. 325, Song shi ch. 489, Liang shu ch. 54, Sui shu ch. 82; about 60 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.raja', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def drop(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src)
def ren(rid, why, **f):
    d.rename_ruler(rid, reason=why, source=W, **f)

# --- Tondo (infobox: Jayadewa c. 900; Gat Lontok and Dayang Kalangitan 1450–1500 "citation needed", not added; Malangsi; Lakandula)
add(TON, 'Jayadewa', '贾亚德瓦', 900, 900, title='title.ruler', sp='floruit', ep='floruit', cert='disputed',
    nen='Named in the Laguna Copperplate Inscription (900); in Postma\'s reading the senapati (commander) of Tundun and lord minister of Pailah', nzh='见于拉古纳铜板铭文（900年）；据波斯特马释读为通敦之将军（senapati）兼派拉之大臣')
add(TON, 'Malangsi', '马朗西', 1500, 1521, title='title.lakan', sp='circa', ep='circa', cert='disputed',
    nen='Ruler of Tondo, the cousin with whom Prince Ache (Rajah Matanda) disputed territory before 1521; named in the "Will of Fernando Malang Balagtas" (Alfonso 2016); others identify the cousin with the young Lakandula', nzh='汤都之君，1521年前王子阿切（拉惹马坦达）与之争地之堂兄弟；见于《费尔南多·马朗·巴拉格塔斯遗嘱》（阿方索2016年）；亦有以此人为青年拉坎杜拉者')
R('R006717', start='1521', start_precision='circa', certainty='probable', note_en='Bunao, the lakan (Lakandula) of Tondo met by Goiti and Legazpi (1570–1571); allied with the Spanish, baptised Carlos; died 1575', note_zh='布瑙，戈伊蒂与黎牙实比所见汤都之拉坎（拉坎杜拉）（1570—1571年）；与西班牙结盟，受洗名卡洛斯；卒于1575年', reason='checked; start circa')
# --- Maynila (infobox: Salalila c. 1500s–c. 1521; Ache c. 1521–1572; Sulayman 1571–1575)
R('R014827', start='1500', start_precision='circa', end_precision='circa', certainty='disputed', note_en='Rajah Salalila (Rajah Sulayman I in later tradition), presumed father of Rajah Matanda; after his death his widow ruled for the young Ache', note_zh='拉惹萨拉利拉（后世传说中之苏莱曼一世），推定为拉惹马坦达之父；其卒后遗孀为幼子阿切摄政', reason='checked; dates circa')
R('R014828', start_precision='circa', certainty='probable', note_en='Rajah Ache (Rajah Matanda, "the old rajah"), grandson of the sultan of Brunei and commander of its fleet, captured by Elcano\'s ships (1521); agreed with Legazpi (1571); died 1572', note_zh='拉惹阿切（拉惹马坦达，“老拉惹”），浡泥苏丹之孙，统领其水军，1521年为埃尔卡诺船队所俘；1571年与黎牙实比议定；卒于1572年', reason='checked; start circa')
add(MAY, 'Sulayman', '苏莱曼', 1570, 1571, sp='floruit', cert='probable', alt_en='Rajah Sulayman III', alt_zh='苏莱曼三世',
    nen='Co-ruler of Maynila with Rajah Matanda, his uncle; resisted Goiti (1570), made terms with Legazpi (1571); killed at Bangkusay or in 1574', nzh='与其叔拉惹马坦达共治梅尼拉；抗戈伊蒂（1570年），与黎牙实比议和（1571年）；死于班库赛或1574年')
# --- Cebu
R('R013911', start='1521', start_precision='floruit' if SW['D3'] == 'a' else 'circa', end='1521', certainty='certain', src='enwiki;pigafetta',
  note_en='Rajah Humabon, "king of Zubu" in Pigafetta; baptised Carlos (14 April 1521); his men killed Magellan\'s officers at a feast (1 May 1521); died before 1565', note_zh='拉惹胡马邦，皮加费塔称“宿务之王”；受洗名卡洛斯（1521年4月14日）；其部众于宴会上杀麦哲伦部下（1521年5月1日）；卒于1565年前', reason='checked')
R('R013912', certainty='probable', note_en='Rajah Tupas, nephew of Humabon (tradition); defeated by Legazpi and signed the treaty of submission (1565); died 1567', note_zh='拉惹图帕斯，传为胡马邦之侄；为黎牙实比所败，订约归附（1565年）；卒于1567年', reason='checked')
# --- Singapura (infobox: the Malay Annals kings, reign years reckoned back from Parameswara\'s death, Linehan 1947)
SIN_N = ('Malay Annals only; reign years reckoned back from Parameswara\'s death in the Ming records (Linehan 1947)', '仅见于《马来纪年》；在位年据明代记载拜里迷苏剌卒年逆推（林汉1947年）')
if SW['D7'] == 'a':
    R('R012992', start_precision='circa', certainty='disputed', note_en='Sang Nila Utama (Sri Tri Buana), prince of Palembang, founder in the Malay Annals; ' + SIN_N[0], note_zh='桑·尼拉·乌他玛（室利·特里·布瓦纳），巨港王子，《马来纪年》所载开国者；' + SIN_N[1], reason='checked; disputed')
else:
    drop('R012992', 'S133 D7 b: the founder of the Malay Annals before the first record (c. 1330); recorded in the span note')
for rid, nm in [('R012993', 'Sri Wikrama Wira'), ('R012994', 'Sri Rana Wikrama'), ('R012995', 'Sri Maharaja')]:
    R(rid, certainty='disputed', note_en=SIN_N[0], note_zh=SIN_N[1], reason='checked; disputed')
R('R012996', start_precision='circa', certainty='probable', src='enwiki;mingshi325_ws',
  note_en='Parameswara (Sri Iskandar Shah in the Malay Annals), in the Portuguese accounts a Palembang prince who killed the ruler of Singapura and reigned five years; fled after the sack of 1398 and founded Malacca', note_zh='拜里迷苏剌（《马来纪年》作室利·伊斯干达沙），葡萄牙记载称其为巨港王子，杀新加坡拉之君而在位五年；1398年城破后出走，建马六甲', reason='checked')
# --- Malacca (infobox; Ming shi ch. 325 names)
R('R013935', title_id='title.raja', start='1400', start_precision='circa', certainty='certain', alt_name_en='Iskandar Shah', alt_name_zh='伊斯干达沙', src='enwiki;mingshi325_ws',
  note_en='Bailimisula (拜里迷苏剌) in the Ming records; invested as king of Malacca (1405), visited Nanjing with 540 people (1411); died 1414. Many authors identify him with the Iskandar Shah of the Malay Annals', note_zh='明代记载作拜里迷苏剌；受封满剌加国王（1405年），率五百四十余人朝明（1411年）；卒于1414年。多数学者以之为《马来纪年》之伊斯干达沙', reason='title sultan -> raja (king in the Ming records); start 1402 -> c. 1400')
R('R013936', title_id='title.raja', certainty='probable', alt_name_en='Muganshayudi\'ersha', alt_name_zh='母干撒于的儿沙', src='enwiki;mingshi325_ws',
  note_en='Son of Parameswara, reported his father\'s death to the Ming (1414) and was invested; some authors take him to be Parameswara himself under a Muslim name', note_zh='拜里迷苏剌之子，1414年赴明告父丧，受封袭位；亦有学者以之为拜里迷苏剌改用穆斯林名之同一人', reason='title sultan -> raja; checked')
R('R013937', certainty='probable', alt_name_en='Raja Tengah', alt_name_zh='西里麻哈剌', src='enwiki;mingshi325_ws',
  note_en='Raja Tengah, Sri Maharaja (西里麻哈剌) in the Ming records; adopted the name Muhammad Shah and the title sultan; the Undang-Undang Laut Melaka', note_zh='拉惹登加，明代记载作西里麻哈剌；改名穆罕默德沙并称苏丹；颁《马六甲海事法》', reason='checked')
R('R013938', certainty='probable', alt_name_en='Sri Parameswara Dewa Shah', alt_name_zh='息力八密息瓦儿丢八沙', src='enwiki;mingshi325_ws',
  note_en='Raja Ibrahim; killed with Raja Rokan in the palace coup of 1446', note_zh='拉惹易卜拉欣；1446年宫廷政变中与拉惹罗坎同被杀', reason='checked')
R('R013939', certainty='certain', src='enwiki;mingshi325_ws', note_en='Raja Kasim; repelled the Siamese invasions of 1446 and 1456 with Tun Perak; asked the Ming for investiture (1455)', note_zh='拉惹卡西姆；与敦·霹雳击退暹罗1446、1456年之入侵；1455年请明册封', reason='checked')
R('R013940', certainty='certain', src='enwiki;mingshi325_ws', note_en='Brought Pahang, Kampar, Siak and Indragiri under Malacca; invested by the Ming (1459)', note_zh='使彭亨、甘巴、锡亚克、因德拉吉里归附；受明册封（1459年）', reason='checked')
R('R013941', certainty='certain', note_en='Son of Mansur Shah; extended Malacca to the Riau-Lingga islands', note_zh='曼苏尔沙之子；扩至廖内—林加群岛', reason='checked')
R('R013942', certainty='certain', src='enwiki;mingshi325_ws', note_en='Lost Malacca to Albuquerque (15 August 1511) and abdicated in favour of his son Ahmad', note_zh='1511年8月15日失马六甲于阿尔布克尔克，传位于其子艾哈迈德', reason='checked')
R('R013943', certainty='probable', note_en='Son of Mahmud Shah, sultan at Bintan after the fall of Malacca; put to death on his father\'s order (1513)', note_zh='马哈茂德沙之子，马六甲陷落后于民丹为苏丹；奉父命被处死（1513年）', reason='checked')
R('R013944', certainty='certain', note_en='Mahmud Shah resumed the throne at Bintan; fled to Kampar when the Portuguese razed Bintan (1526) and died there (1528), Marhum Kampar', note_zh='马哈茂德沙于民丹复位；1526年葡人毁民丹后逃往甘巴，1528年卒于该地，号甘巴先王', reason='checked')
# --- Pahang (infobox and text)
R('R014572', certainty='certain', note_en='Raja Muhammad, son of Mansur Shah of Malacca, installed as sultan (c. 1470); died 17 September 1475 (tomb inscription)', note_zh='马六甲曼苏尔沙之子拉惹穆罕默德，立为苏丹（约1470年）；1475年9月17日卒（墓碑）', reason='checked')
ren('R014573', 'name: the infobox links Ahmad Shah I; Abdul Jamil was his name in the Malay Annals', name_en='Ahmad Shah I', name_zh='艾哈迈德沙一世', alt_name_en='Abdul Jamil Shah I', alt_name_zh='阿卜杜勒·贾米尔沙一世')
R('R014573', start_precision='', end_precision='circa', certainty='probable', note_en='Elder brother of Muhammad Shah (Bustan al-Salatin); abdicated about 1495 for his son Mansur and withdrew upriver (Marhum Syeikh); died 1511/1512', note_zh='穆罕默德沙之兄（《诸王花园》）；约1495年让位于其子曼苏尔，退居上游（谢赫先王）；卒于1511/1512年', reason='checked')
R('R014574', start_precision='circa', certainty='probable', note_en='Eldest son of Muhammad Shah; reigned jointly with Mansur Shah I; died 917 AH (1511/1512, tomb inscription)', note_zh='穆罕默德沙之长子；与曼苏尔沙一世共治；卒于伊斯兰历917年（1511/1512年，墓碑）', reason='checked')
R('R014575', start_precision='circa', certainty='probable', note_en='Son of Ahmad Shah I; joint ruler from c. 1495, sole ruler from 1512; killed by his own warriors (between 1512 and 1519)', note_zh='艾哈迈德沙一世之子；约1495年起共治，1512年起独治；为其武士所杀（1512—1519年间）', reason='checked')
R('R014576', certainty='probable', note_en='Son of Muhammad Shah; son-in-law of Mahmud Shah of Malacca, whose wars against the Portuguese he joined (1522–1525)', note_zh='穆罕默德沙之子；马六甲马哈茂德沙之婿，参与其抗葡之战（1522—1525年）', reason='checked')
R('R014577', certainty='probable', note_en='Killed in 1540 (Pinto)', note_zh='1540年被杀（平托）', reason='checked')
R('R014578', certainty='probable', note_en='Younger brother of Muzaffar Shah; joined the siege of Malacca (1550)', note_zh='穆扎法尔沙之弟；参与围攻马六甲（1550年）', reason='checked')
R('R014579', certainty='probable', note_en='Killed in a war against Javanese Hindus in southern Pahang (c. 1560)', note_zh='约1560年于彭亨南部与爪哇印度教徒交战时阵亡', reason='checked')
R('R014580', certainty='disputed', note_en='Brother of Mansur Shah II; the infobox gives a joint reign 1560–1575, the text says he was murdered in 1560', note_zh='曼苏尔沙二世之弟；信息框作1560—1575年共治，正文称其1560年被弑', reason='checked; disputed')
R('R014581', start='1560', certainty='probable', note_en='Half-brother of Abdul Jamal; joint ruler from 1560 (infobox); sent gold to the Portuguese governor (1586)', note_zh='阿卜杜勒·贾米尔之异母弟；1560年起共治（信息框）；1586年赠金予葡萄牙总督', reason='start 1575 -> 1560 (joint reign, enwiki infobox)')
R('R014582', certainty='probable', note_en='A boy, replaced after about a year by his half-brother Abdul Ghafur (Bustan al-Salatin)', note_zh='幼主，约一年后为其异母兄阿卜杜勒·加福尔所代（《诸王花园》）', reason='checked')
R('R014583', certainty='certain', note_en='Allied with the Dutch (Matelief, 1607); defeated Johor with Brunei\'s help (1613)', note_zh='与荷兰结盟（马特利夫，1607年）；借浡泥之助败柔佛（1613年）', reason='checked')
R('R014584', certainty='probable', note_en='Son of Abdul Ghafur; replaced after a year', note_zh='阿卜杜勒·加福尔之子；一年后被取代', reason='checked')
R('R014585', certainty='certain', note_en='Raja Bujang, installed with Portuguese support (1615); fled to Lingga when Aceh attacked (1617); sultan of Johor from 1623 (Johor\'s row)', note_zh='拉惹布章，借葡萄牙支持即位（1615年）；亚齐来攻时逃往林加（1617年）；1623年起为柔佛苏丹（见柔佛之行）', reason='checked')
# --- Kedah (enwiki "Kedah Sultanate" list of sultans)
R('R008834', src='enwiki;sharom1971', certainty='disputed', note_en='List 1473–1506; the conversion of c. 1474 (S64a) starts the polity; the earlier sultans of the 1928 genealogy are in the span note', note_zh='名录作1473—1506年；约1474年改宗（S64a）为政权起点；1928年世系所载之前诸苏丹见时段说明', reason='checked')
for rid in ('R008835', 'R008836'):
    R(rid, certainty='probable', reason='checked (list)')
R('R008837', certainty='probable', note_en='Captured by Aceh (1619) and taken to Aceh (Kedah Annals)', note_zh='为亚齐所掳（1619年），携往亚齐（《吉打纪年》）', reason='checked')
R('R008838', end='1652', certainty='probable', reason='end 1651 -> 1652 (list)')
R('R008839', start='1652', end='1662', certainty='probable', reason='1651–1661 -> 1652–1662 (list)')
R('R008840', start='1662', end='1688', certainty='probable', reason='1661–1687 -> 1662–1688 (list)')
R('R008841', start='1688', certainty='probable', reason='start 1687 -> 1688 (list)')
for rid in ('R008842', 'R008843'):
    R(rid, certainty='probable', reason='checked (list)')
R('R008844', certainty='certain', note_en='Longest reign of the line; invited Francis Light, whose promise of protection led to the lease of Penang', note_zh='该王系在位最久者；招来弗朗西斯·莱特，其保护之诺导致租借槟榔屿', reason='checked')
R('R008845', certainty='certain', note_en='Leased Penang to the East India Company (1786); defeated when he tried to retake it (1791)', note_zh='租借槟榔屿予东印度公司（1786年）；欲收回而战败（1791年）', reason='checked')
R('R008846', certainty='certain', note_en='Ceded Province Wellesley (1800); forced by the king of Siam to abdicate (1803)', note_zh='割让威省（1800年）；为暹罗国王逼令退位（1803年）', reason='checked')
if SW['D8'] == 'a':
    drop('R008847', 'S133 D8 a: Ahmad Tajuddin Halim Shah II was installed by Siam (1803), after the polity\'s end (I5 V1); the restored sultanate 1842–1909 is left to B10')
else:
    R('R008847', certainty='certain', note_en='Installed by Siam in place of his uncle (1803); exiled after the Siamese invasion (1821); restored 1842–1845', note_zh='暹罗以之取代其叔（1803年）；暹罗入侵后流亡（1821年）；1842—1845年复位', reason='checked')
# --- Johor ("Sultan of Johor" list; the Yang di-Pertuan Muda list)
for rid, why in [('R015303', 'Son of Mahmud Shah of Malacca; founded Johor at Pekan Tua and Johor Lama; carried off to Aceh when it sacked Johor Lama and died there (1564)'),
                 ('R015304', 'Moved the court to Seluyut'), ('R015305', 'A child'), ('R015306', 'Returned the court to Johor Lama, sacked by the Portuguese (1587); moved to Batu Sawar'),
                 ('R015307', 'Raja Bongsu\'s brother; Aceh sacked Batu Sawar (1613) and took him to Aceh'), ('R015308', 'Raja Bongsu, who signed the Dutch treaties of 1606'),
                 ('R015309', 'Raja Bujang, formerly sultan of Pahang (1615–1617); joined the two thrones; helped the Dutch take Malacca (1641)'), ('R015310', 'Won the Jambi war with Bugis help (1679)'),
                 ('R015311', 'Killed by Megat Sri Rama (1699), ending the Malacca house'), ('R015314', 'Crowned at Riau with Bugis help (4 October 1722); real power with the Yang di-Pertuan Muda'),
                 ('R015315', ''), ('R015316', ''), ]:
    R(rid, certainty='certain', note_en=why, note_zh={'R015303': '马六甲马哈茂德沙之子；于旧北干、旧柔佛建柔佛；亚齐破旧柔佛时被掳至亚齐，卒于该地（1564年）', 'R015304': '迁宫廷至塞卢尤',
      'R015305': '幼主', 'R015306': '迁回旧柔佛，1587年为葡人所破；迁峇株沙瓦', 'R015307': '拉惹邦苏之兄；亚齐破峇株沙瓦（1613年），携其至亚齐', 'R015308': '拉惹邦苏，1606年与荷兰订约',
      'R015309': '拉惹布章，原彭亨苏丹（1615—1617年）；合两国王位；助荷兰取马六甲（1641年）', 'R015310': '借武吉斯人之助赢得占碑之战（1679年）', 'R015311': '为梅加特·斯里·拉马所杀（1699年），马六甲王系绝',
      'R015314': '借武吉斯人之助于廖内加冕（1722年10月4日）；实权在副王', 'R015315': '', 'R015316': ''}[rid], reason='checked')
R('R015312', certainty='certain', note_en='The Bendahara Abdul Jalil, proclaimed sultan on the regicide of 1699; deposed by Raja Kecil (1718) and killed at Kuala Pahang (1721)', note_zh='宰相阿卜杜勒·贾利勒，1699年弑君后被立为苏丹；1718年为拉惹基吉所废，1721年于瓜拉彭亨被杀', reason='checked')
if SW['D2'] == 'a':
    add(JOH, 'Raja Kecil', '拉惹基吉', 1718, 1722, title='title.sultan', cert='probable', alt_en='Abdul Jalil Rahmat Shah', alt_zh='阿卜杜勒·贾利勒·拉赫马特沙',
        nen='Claimed to be the posthumous son of Mahmud Shah II; took the capital (February 1718) and reigned at Riau until driven out by the Bugis (1722); then first sultan of Siak (1722–1746)', nzh='自称马哈茂德沙二世之遗腹子；1718年2月取都城，在廖内称王，至1722年为武吉斯人所逐；其后为锡亚克首任苏丹（1722—1746年）')
if SW['D1'] == 'a':
    R('R015317', end='1784', certainty='certain', note_en='Made sultan as a child by the Bugis (1770); signed the VOC treaty of 1784 on board the Utrecht, with which the polity ends; reigned until 1811 at Riau and Lingga (nominal continuation)', note_zh='1770年幼年为武吉斯人所立；1784年于乌得勒支号上签订荷兰东印度公司条约，政权于此终结；在廖内、林加在位至1811年（名义延续）', reason='end 1811 -> 1784: the polity ends with the 1784 treaty (S133 D1 a)')
    drop('R015318', 'S133 D1 a: reigned 1811–1824, after the polity\'s end (R7 a, 1784); the Riau-Lingga sultanate is tested in B10 (S128 C109)')
else:
    R('R015317', certainty='certain', note_en='Made sultan as a child by the Bugis (1770); signed the VOC treaty of 1784; died at Lingga (1811)', note_zh='1770年幼年为武吉斯人所立；1784年签订荷兰东印度公司条约；1811年卒于林加', reason='checked')
    R('R015318', certainty='certain', note_en='Made sultan by the Bugis at Riau (1812); the British recognised his elder brother Hussein at Singapore (1819)', note_zh='1812年为武吉斯人立于廖内；英国于新加坡承认其兄胡先（1819年）', reason='checked')
YDM = [('Daeng Marewah', '达因·马勒瓦', 1722, 1728), ('Daeng Chelak', '达因·车拉', 1728, 1745), ('Daeng Kemboja', '达因·坎博扎', 1745, 1777), ('Raja Haji', '拉惹·哈只', 1777, 1784)]
for en, zh, s, e in YDM:
    add(JOH, en, zh, s, e, role='effective_ruler', title='title.yamtuan_muda', cert='certain',
        nen='Bugis Yang di-Pertuan Muda of Riau, holder of effective power under the sultan' + (' (died fighting the Dutch at Teluk Ketapang, 18 June 1784)' if en == 'Raja Haji' else ''),
        nzh='武吉斯族廖内副王，苏丹之下掌实权' + ('（1784年6月18日与荷兰人战于直落吉打邦时阵亡）' if en == 'Raja Haji' else ''))
# --- adds
add(PAN, 'Yang Suqu', '杨粟瞿', 635, 635, title='title.king', sp='floruit', ep='floruit', cert='probable', src='enwiki;liangshu54_ws',
    nen='King of Pan Pan in the Tang histories, on a golden dragon throne; son of Yang Dewu (楊德武), before whom nothing was preserved; the embassy of the Zhenguan era (635) is placed in his reign', nzh='唐史所载盘盘王，坐金龙床；杨德武之子，此前世系无存；贞观间（635年）遣使系于其在位时')
add(LANG, 'Bhagadatta', '婆伽达多', 515, 515, title='title.king', sp='floruit', ep='floruit', cert='certain', src='enwiki;liangshu54_ws',
    nen='Son of the king recalled from India; sent the envoy Acheduo (阿撤多) with a memorial to Emperor Wu of Liang (Tianjian 14, 515); the missions of 523, 531 and 568 came from him and his successor', nzh='自天竺迎还之王之子；天监十四年（515年）遣使阿撤多奉表梁武帝；523、531、568年之使来自其本人及其继承者')
add(CHI, 'Li-fu-duo-se', '利富多塞', 591, 610, title='title.king', sp='circa', ep='floruit', cert='certain', src='enwiki;suishu82_ws',
    nen='King of the Gautama clan (瞿曇氏); his father abdicated to become a monk; on the throne 16 years when Chang Jun arrived (607); his son Nayejia led the return embassy (610)', nzh='瞿昙氏之王；其父出家传位；常骏至时（607年）在位十六年；其子那邪迦率使回访（610年）')
add(TAM, 'Duoxuji', '多须机', 1001, 1001, title='title.king', sp='floruit', ep='floruit', cert='certain', src='enwiki;songshi489_ws',
    nen='Ruler (国主) of Danmeiliu who sent nine envoys with tribute to the Song in Xianping 4 (1001) (Song shi ch. 489)', nzh='丹眉流国主，咸平四年（1001年）遣使九人入贡（《宋史》卷489）')
add(TAM, 'Chandrabhanu', '旃陀罗巴努', 1230, 1263, title='title.king', sp='floruit', ep='circa', cert='probable', alt_en='Sri Dharmaraja', alt_zh='室利达摩罗阇', src=W,
    nen='King of Tambralinga of the Padmavamsa in the Wat Sema Mueang inscription (1230); invaded Sri Lanka (1247 and 1258–1262) and made himself king of Jaffna; died in Sri Lanka', nzh='1230年玛哈泰寺碑所载莲花世系之单马令王；侵锡兰（1247年、1258—1262年），自立为贾夫纳王；卒于锡兰')
add(BUT, 'Kiling', '其陵', 1001, 1009, cert='certain', src='enwiki;songshi489_ws',
    nen='King of Butuan (蒲端國主其陵) who sent tribute several times in the Xianping and Jingde eras, the first dated mission on 17 March 1001; asked for the same honours as Champa (Song shi ch. 489)', nzh='蒲端国主其陵，咸平、景德间屡次入贡，首次有确日之使团在1001年3月17日；请与占城同等之礼遇（《宋史》卷489）')
add(BUT, 'Sri Bata Shaja', '悉离琶大遐至', 1011, 1011, sp='floruit', ep='floruit', cert='probable', src='enwiki;songshi489_ws',
    nen='Successor of Kiling who sent a memorial engraved on a gold tablet; missions of 1011 (Song shi ch. 489)', nzh='其陵之继承者，以金版镌表来上；1011年遣使（《宋史》卷489）')
add(BUT, 'Siagu', '西亚古', 1521, 1521, sp='floruit', ep='floruit' if SW['D5'] == 'b' else '', cert='certain', src='enwiki;pigafetta',
    nen='Rajah of Butuan and Caraga, brother of Rajah Kolambu of Limasawa and cousin of Humabon; met Magellan at Limasawa (March 1521)', nzh='蒲端与卡拉加之拉惹，利马萨瓦拉惹科兰布之兄弟，胡马邦之堂兄弟；于利马萨瓦会见麦哲伦（1521年3月）')
if SW['D5'] == 'a':
    add(BUT, 'Linampas', '林南帕斯', 1521, 1567, cert='probable', nen='Son of Siagu (enwiki ruler table)', nzh='西亚古之子（英文维基君主表）')
    add(BUT, 'Silongan', '西隆甘', 1567, 1596, cert='probable', alt_en='Felipe Silongan', alt_zh='费利佩·西隆甘', nen='Last rajah; converted to Christianity and baptised Felipe', nzh='末代拉惹；皈依基督教，受洗名费利佩')
if MAI:
    pass   # Ma-i: no ruler named in the records
# V14: an English alternative name needs a Chinese one
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)', source=W)

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
APX = ('Point approximate', '坐标为近似值')
term('place.bintan', 'Bintan', '民丹', 'Bintan Island', '民丹岛', 'IDN', 'Bintan Island', 'Seat of the exiled Malacca court at Kopak, 1511–1526', '1511—1526年马六甲流亡宫廷驻地（科帕）')
term('place.kampar', 'Kampar', '甘巴', 'Kampar Regency, Riau', '廖内甘巴县', 'IDN', 'Kampar Regency', 'Where Sultan Mahmud Shah of Malacca died (1528)', '马六甲苏丹马哈茂德沙卒地（1528年）')
term('place.batu_sawar', 'Batu Sawar', '峇株沙瓦', 'Kota Tinggi district, Johor', '柔佛哥打丁宜县', 'MYS', '', APX[0] + ': seat of Johor on the upper Johor river, sacked by Aceh (1613) and Jambi (1673)', APX[1] + '：柔佛河上游之柔佛驻地，为亚齐（1613年）与占碑（1673年）所破', '1.8', '103.93')
term('place.kota_tinggi', 'Kota Tinggi', '哥打丁宜', 'Kota Tinggi', '哥打丁宜', 'MYS', 'Kota Tinggi', 'Seat of Johor after 1673 (Kota Tinggi and Makam Tauhid)', '1673年后柔佛驻地')
term('place.riau', 'Riau', '廖内', 'Tanjungpinang, Bintan', '民丹丹戎槟榔', 'IDN', 'Tanjungpinang', 'Seat of Johor-Riau under the Bugis Yang di-Pertuan Muda (Hulu Riau on the Riau river)', '武吉斯副王时期柔佛—廖内之驻地（廖内河上之上廖内）')
term('place.butuan', 'Butuan', '蒲端', 'Butuan', '武端', 'PHL', 'Butuan', 'Seat of the rajahs of Butuan on the Agusan river', '阿古桑河畔蒲端拉惹之驻地')
term('place.yarang', 'Yarang', '也冷', 'Yarang district, Pattani', '北大年也冷县', 'THA', 'Yarang district', 'The walled site near Pattani identified with the capital of Langkasuka', '北大年附近被认为是狼牙修都城之城址')
term('place.nakhon_si_thammarat', 'Nakhon Si Thammarat', '那空是贪玛叻', 'Nakhon Si Thammarat', '那空是贪玛叻', 'THA', 'Nakhon Si Thammarat', 'Seat of Tambralinga (Ligor)', '单马令（六坤）之驻地')
for pid_, req in [('place.malacca_city', 'Malacca City'), ('place.johor_lama', 'Johor Lama'), ('place.pekan', 'Pekan, Pahang'), ('place.alor_setar', 'Alor Setar'),
                  ('place.singapura', 'Fort Canning Hill'), ('place.tondo', 'Tondo, Manila'), ('place.manila', 'Manila')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.set_term('places', 'place.singhapala', source='enwiki', lat='10.33', lon='123.92',
           note_en='Point approximate: the old town of the rajahs at Mabolo, Cebu City (enwiki has no article for the site)', note_zh='坐标为近似值：宿务市马博洛之拉惹旧城（英文维基无该遗址条目）',
           reason='no Wikidata point for the site: entered by hand')
d.add_term('titles', id='title.yamtuan_muda', en='Yang di-Pertuan Muda', zh='副王', gender='m', note_en='The Bugis viceroy of Johor-Riau (from 1722), who held effective power under the sultan', note_zh='柔佛—廖内之武吉斯副王（1722年起），于苏丹之下掌实权', source=W)
d.add_term('ethnic_groups', id='eth.bugis', en='Bugis', zh='武吉斯人', parent=BUGIS_PARENT, level='people', source=W)
d.request_wikidata('ethnic_groups', 'eth.bugis', 'Bugis')
d.add_term('religions', id='rel.visayan_polytheism', en='Visayan religion (Anitism)', zh='米沙鄢宗教（安尼托信仰）', parent='rel.austronesian_pacific', level='tradition', source=W)
d.request_wikidata('religions', 'rel.visayan_polytheism', 'Philippine mythology')

for pid in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)

def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)
def span_of(pid):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(sp_[0]['start']), int(sp_[-1]['end'])
MALAY = ('eth.malay', 'ruling')
CLM = ('Classical Malay in Jawi, the language of the court, letters and law codes', '古典马来语（爪夷文），宫廷、书信与法典之语言')
SULT = ('A sultan above the bendahara, temenggung, laksamana and shahbandars; the daulat of the ruler', '苏丹居宰相、天猛公、海军都督与港务官之上；君主之“道勒”（神圣主权）')
ISL = ('Sunni Islam (Shafi\'i) as the religion of the ruler and court', '逊尼派伊斯兰教（沙斐仪派）为君主与宫廷之宗教')
BAY = ('A paramount datu (lakan or rajah) over the datus of the bayan\'s settlements', '巴扬诸聚落达图之上之最高达图（拉坎或拉惹）')
# Tondo
ts, te = span_of(TON)
att(TON, 'government_type', 'gov.mon', '', ts, te, 'true', *BAY, 'probable')
att(TON, 'capital', 'place.tondo', 'seat', ts, te, 'true')
att(TON, 'ethnic_group', 'eth.tagalog', 'ruling', ts, te, 'true', 'Tagalog and Kapampangan datus', '他加禄与邦板牙达图')
att(TON, 'language', 'lang.old_malay', 'official', 900, 1500, 'true', 'Old Malay in Kawi script, the language of the Laguna Copperplate Inscription', '卡维文古马来语，拉古纳铜板铭文之语言', 'probable')
att(TON, 'language', 'lang.tagalog', 'predominant', ts, te, 'false')
att(TON, 'religion', 'rel.tagalog_polytheism', 'official', ts, te, 'true', 'Anitism with Indian influence', '受印度影响之安尼托信仰', 'probable')
# Maynila
ms, me = span_of(MAY)
att(MAY, 'government_type', 'gov.mon', '', ms, me, 'true', *BAY, 'probable')
att(MAY, 'capital', 'place.manila', 'seat', ms, me, 'true', 'The palisaded town at the Pasig mouth (later Intramuros)', '巴石河口之栅城（后之王城区）')
att(MAY, 'ethnic_group', 'eth.tagalog', 'ruling', ms, me, 'true')
att(MAY, 'language', 'lang.tagalog', 'predominant', ms, me, 'true')
att(MAY, 'language', 'lang.malay', 'official', ms, me, 'false', 'Malay of the Bruneian court and trade', '浡泥宫廷与贸易之马来语', 'probable')
att(MAY, 'religion', 'rel.sunni_islam', 'official', ms, me, 'true', 'Islam of the ruling house and the Bruneian traders', '王室与浡泥商人之伊斯兰教', 'probable')
att(MAY, 'religion', 'rel.tagalog_polytheism', 'major', ms, me, 'false', 'Most of the people kept the Tagalog religion', '多数民众仍奉他加禄宗教', 'probable')
# Cebu
cs_, ce_ = span_of(CEB)
att(CEB, 'government_type', 'gov.mon', '', cs_, ce_, 'true', *BAY, 'probable')
att(CEB, 'capital', 'place.singhapala', 'seat', cs_, ce_, 'true')
att(CEB, 'ethnic_group', 'eth.visayan', 'ruling', cs_, ce_, 'true')
att(CEB, 'language', 'lang.cebuano', 'predominant', cs_, ce_, 'true')
att(CEB, 'religion', 'rel.visayan_polytheism', 'official', cs_, ce_, 'true', 'Visayan religion; the baptisms of 1521 were not followed by Christian practice until 1565', '米沙鄢宗教；1521年之洗礼至1565年前未成基督教实践', 'probable')
# Singapura
ss_, se_ = span_of(SIN)
att(SIN, 'government_type', 'gov.mon', '', ss_, se_, 'true', 'A raja of the Palembang line with the Orang Laut', '巨港王系之拉惹，倚海人', 'disputed')
att(SIN, 'capital', 'place.singapura', 'seat', ss_, se_, 'true', 'The walled town and the palace on Fort Canning Hill (Bukit Larangan)', '福康宁山（禁山）上之城郭与宫殿')
att(SIN, 'ethnic_group', *MALAY, ss_, se_, 'true')
att(SIN, 'language', 'lang.old_malay', 'official', ss_, se_, 'true', '', '', 'probable')
att(SIN, 'religion', 'rel.hinduism', 'official', ss_, se_, 'true', 'Hindu–Buddhist court (Malay Annals; the Fort Canning finds)', '印度教—佛教宫廷（《马来纪年》；福康宁山出土）', 'probable')
# Malacca
att(MAL, 'government_type', 'gov.mon.absolute', '', 1400, 1528, 'true', *SULT, 'probable')
att(MAL, 'capital', 'place.malacca_city', 'seat', 1400, 1511, 'true')
att(MAL, 'capital', 'place.bintan', 'seat', 1511, 1526, 'false', 'Kopak on Bintan, razed by the Portuguese (1526)', '民丹之科帕，1526年为葡人所毁')
att(MAL, 'capital', 'place.kampar', 'seat', 1526, 1528, 'false')
att(MAL, 'ethnic_group', *MALAY, 1400, 1528, 'true')
att(MAL, 'language', 'lang.malay', 'official', 1400, 1528, 'true', *CLM)
att(MAL, 'religion', 'rel.hinduism', 'official', 1400, 1414, 'true', 'Parameswara\'s court before his conversion', '拜里迷苏剌改宗以前之宫廷', 'disputed')
att(MAL, 'religion', 'rel.sunni_islam', 'official', 1414, 1528, 'false', 'Parameswara\'s conversion (c. 1414, Pires) or Muhammad Shah\'s (1424–1444, Malay Annals); disputed', '拜里迷苏剌改宗（约1414年，皮雷斯）或穆罕默德沙改宗（1424—1444年，《马来纪年》）；有争议', 'disputed')
# Pahang
att(PAH, 'government_type', 'gov.mon', '', 1470, 1617, 'true', 'A sultan of the Malacca house with his own bendahara', '马六甲王室之苏丹，自有宰相', 'probable')
att(PAH, 'capital', 'place.pekan', 'seat', 1470, 1617, 'true', 'Pekan (Tanjung Langgar and Kota Biram)', '北根（丹戎朗加尔与比兰城）')
att(PAH, 'ethnic_group', *MALAY, 1470, 1617, 'true')
att(PAH, 'language', 'lang.malay', 'official', 1470, 1617, 'true', *CLM)
att(PAH, 'religion', 'rel.sunni_islam', 'official', 1470, 1617, 'true', *ISL, 'certain')
# Kedah
att(KED, 'government_type', 'gov.mon', '', 1474, KED_END, 'true', 'A sultan with his chiefs, sending the bunga mas to Siam', '苏丹与其诸首领，向暹罗进贡金银花', 'probable')
att(KED, 'capital', 'place.alor_setar', 'seat', 1785, KED_END, 'true', 'Kota Setar, founded in 1785; earlier the court moved among the river towns of Kedah (Kota Siputeh, Kuala Kedah)', '哥打士打，1785年建；此前宫廷于吉打诸河镇间迁徙（哥打实布爹、瓜拉吉打）')
att(KED, 'ethnic_group', *MALAY, 1474, KED_END, 'true')
att(KED, 'language', 'lang.malay', 'official', 1474, KED_END, 'true', *CLM)
att(KED, 'religion', 'rel.sunni_islam', 'official', 1474, KED_END, 'true', *ISL, 'certain')
# Johor
js_, je_ = span_of(JOH)
att(JOH, 'government_type', 'gov.mon.absolute', '', 1528, 1722, 'true', *SULT, 'probable')
att(JOH, 'government_type', 'gov.mon.dual', '', 1722, je_, 'false', 'The sultan reigning, the Bugis Yang di-Pertuan Muda governing from Riau', '苏丹在位，武吉斯副王驻廖内主政', 'certain')
for cap, cs1, ce1, cn in [('place.johor_lama', 1528, 1587, ('Johor Lama (Kota Batu) on the Johor river, with a move to Seluyut after 1564', '柔佛河畔之旧柔佛（哥打巴都），1564年后一度迁塞卢尤')),
                          ('place.batu_sawar', 1587, 1673, ('Batu Sawar; under Abdul Jalil Shah III no fixed capital until 1640', '峇株沙瓦；阿卜杜勒·贾利勒沙三世时至1640年无固定都城')),
                          ('place.kota_tinggi', 1673, 1722, None), ('place.riau', 1722, je_, None)]:
    att(JOH, 'capital', cap, 'seat', cs1, min(ce1, je_), 'true' if cs1 == 1528 else 'false', *(cn or ('', '')))
att(JOH, 'ethnic_group', *MALAY, js_, je_, 'true')
att(JOH, 'ethnic_group', 'eth.bugis', 'ruling', 1722, je_, 'false', 'The Bugis Yang di-Pertuan Muda and their followers', '武吉斯副王及其部众', 'certain') if any(t['id'] == 'eth.bugis' for t in d.t['vocab/ethnic_groups']) else None
att(JOH, 'language', 'lang.malay', 'official', js_, je_, 'true', *CLM)
att(JOH, 'religion', 'rel.sunni_islam', 'official', js_, je_, 'true', *ISL, 'certain')
# adds
att(PAN, 'government_type', 'gov.mon', '', 424, 637, 'true', 'A king on a golden dragon throne with four ranks of officers', '王坐金龙床，置四等官', 'probable')
att(PAN, 'religion', 'rel.hinduism', 'official', 424, 637, 'true', 'Brahmans honoured at court', '朝中尊婆罗门', 'probable')
att(PAN, 'religion', 'rel.buddhism', 'official', 424, 637, 'false', 'Monasteries, and the king\'s letters in Buddhist terms', '有佛寺，王之表文用佛教语', 'probable')
att(LANG, 'government_type', 'gov.mon', '', 495, LANG_END, 'true', 'A king riding an elephant under a white parasol with an armed guard', '王乘象，罩白盖，兵卫甚设', 'probable')
att(LANG, 'capital', 'place.yarang', 'seat', 495, LANG_END, 'true', 'The brick-walled city of the Liang shu, identified with the Yarang site', '《梁书》所载砖城，比定为也冷遗址', 'disputed')
att(LANG, 'religion', 'rel.buddhism', 'official', 495, LANG_END, 'true', 'Buddhist memorial of 515; Buddhist structures at Yarang', '515年之佛教表文；也冷之佛教建筑', 'probable')
att(LANG, 'religion', 'rel.hinduism', 'major', 495, LANG_END, 'false', 'Hindu objects at Yarang', '也冷之印度教遗物', 'disputed')
att(CHI, 'government_type', 'gov.mon', '', 591, 610, 'true', 'A king with three councillors, a judge and town officials (nayaka, pati)', '王下有三执政、一掌刑法及诸城那邪迦、钵帝', 'certain')
att(CHI, 'religion', 'rel.buddhism', 'official', 591, 610, 'true', '"They honour the Buddha" (Sui shu)', '“其俗敬佛”（《隋书》）', 'certain')
att(CHI, 'religion', 'rel.hinduism', 'major', 591, 610, 'false', '"and especially brahmans" (Sui shu)', '“尤重婆罗门”（《隋书》）', 'probable')
att(TAM, 'government_type', 'gov.mon', '', 1001, 1272, 'true', 'A Siva-king sharing power with subordinates and kin', '湿婆王与属下及亲族分权', 'probable')
att(TAM, 'capital', 'place.nakhon_si_thammarat', 'seat', 1001, 1272, 'true', 'The Haad Sai Kaew dune and Nakhon Si Thammarat; Chaiya was the earlier centre in some readings', '海赛乔沙丘与那空是贪玛叻；部分学者以猜耶为早期中心', 'probable')
att(TAM, 'religion', 'rel.hinduism', 'official', 1001, 1156, 'true', 'Vaishnava and Shaiva court', '毗湿奴派与湿婆派宫廷', 'probable')
att(TAM, 'religion', 'rel.theravada_buddhism', 'official', 1156, 1272, 'false', 'Under the Padmavamsa kings (from 1156 at the latest), with Sinhalese monks', '莲花世系诸王时（最迟1156年起），有僧伽罗僧人', 'probable')
bs_, be_ = span_of(BUT)
att(BUT, 'government_type', 'gov.mon', '', bs_, be_, 'true', 'A rajah over the Butuan and Caraga settlements', '拉惹统领蒲端与卡拉加诸聚落', 'probable')
att(BUT, 'capital', 'place.butuan', 'seat', bs_, be_, 'true')
att(BUT, 'ethnic_group', 'eth.visayan', 'ruling', bs_, be_, 'true', 'Butuanon (Visayan) rajahs', '蒲端（米沙鄢）拉惹')
att(BUT, 'religion', 'rel.visayan_polytheism', 'predominant', bs_, be_, 'true', '', '', 'probable')
att(BUT, 'religion', 'rel.hinduism', 'official', bs_, be_, 'false', 'Indic court religion (the Golden Tara, the Indian name of King Kiling); superficial Islam by 1521', '印度式宫廷宗教（金多罗像、其陵王之印度名）；至1521年伊斯兰仅浅入', 'disputed')
if MAI:
    att(MAI, 'government_type', 'gov.mon', '', 971, 1339, 'true', 'Officials under white parasols (Zhu fan zhi)', '官吏用白伞（《诸蕃志》）', 'disputed')

# ------------------------------------------------------------------ 8. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe_ and int(ph['start']) <= int(py) <= pe_, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    for sid in PH[pid]:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        M(sid, *spec[int(ph['start'])])
G = ('gis', 'cliopatria', 'probable')
GD = ('gis', 'cliopatria', 'disputed')
EA = ('estimate', 'enwiki', 'disputed')
EST = ('estimate', 'enwiki', 'probable')
POPD = ('Population: estimate; no published figure, well below the 3 M threshold (D).', '人口：估计值；无已刊估计，远低于300万门槛（D）。')
def n(a_en, a_zh, pop=POPD):
    return (a_en + ' ' + pop[0], a_zh + pop[1])
rows(TON, {900: (4.953, 1375, *G, 0.02, 1375, *EST, *n('Area: Cliopatria\'s Tondo (1375–1496); no map before 1375.', '面积：Cliopatria之汤都（1375—1496年）；1375年前无地图。')),
           1500: (4.84, 1520, *G, 0.043, 1570, *EST, 'Area: Cliopatria\'s Tondo (1497–1571). Population: Linda Newson\'s estimate of about 43,000 for 1570 (enwiki) (D).', '面积：Cliopatria之汤都（1497—1571年）。人口：琳达·纽森估计1570年约4.3万（英文维基）（D）。')})
rows(MAY, {1500: (2.954, 1521, *G, 0.02, 1510, *EST, *n('Area: Cliopatria\'s Maynila (1521–1525).', '面积：Cliopatria之梅尼拉（1521—1525年）。')),
           1521: (3.359, 1550, *G, 0.03, 1550, *EST, *n('Area: Cliopatria\'s Maynila (1526–1571).', '面积：Cliopatria之梅尼拉（1526—1571年）。'))})
CEBN = n('Area: Cliopatria\'s Rajahnate of Cebu (1497–1571), the northern part of Cebu island.', '面积：Cliopatria之宿务拉惹国（1497—1571年），即宿务岛北部。')
rows(CEB, {1521: (6.669, 1530, *G, 0.05, 1530, *EST, *CEBN)} if SW['D3'] == 'a' else {1400: (6.669, 1500, *G, 0.05, 1500, *EST, *CEBN), 1521: (6.669, 1530, *G, 0.05, 1530, *EST, *CEBN)})
SINN = n('Area: Cliopatria\'s Kingdom of Singapura (1305–1401), the island of Singapore.', '面积：Cliopatria之新加坡拉王国（1305—1401年），即新加坡岛。')
rows(SIN, {SIN_START: (0.691, 1330, *G, 0.01, 1330, *EST, *SINN), 1350: (0.691, 1370, *G, 0.01, 1370, *EST, *SINN)})
MALN = ('Area: estimate. Cliopatria\'s "Sultanate of Malacca" is 6.9 thousand km² in 1459–1511 (the town and its river districts) and 230 thousand in 1512–1528 (the realm as in the enwiki map, with Pahang and the Sumatran coast); here the sultanate\'s own peninsula lands from the Dindings to Johor and Riau-Lingga, with the east Sumatran dependencies Kampar, Siak and Indragiri whose rulers Malacca appointed or confirmed, but not Pahang, a vassal that passes I5 and has its own territory (§7b). ',
        '面积：估计值。Cliopatria之“马六甲苏丹国”1459—1511年为6.9千平方公里（城镇及其河区），1512—1528年为23万（即英文维基地图之疆域，含彭亨与苏门答腊沿海）；此处计苏丹国本身自天定至柔佛之半岛土地及廖内—林加，并计马六甲任命或认可其君主之苏门答腊东岸属地甘巴、锡亚克、因德拉吉里，而不计合于I5、自有领土之藩属彭亨（§7b）。')
rows(MAL, {1400: (3, 1410, *EA, 0.002, 1405, *EST, 'Area: estimate; the river mouth from Kuala Linggi to Kuala Kesang (roughly the modern state of Malacca, under Megat Iskandar Shah). Population: about 2,000 at Yin Qing\'s visit (enwiki) (D).', '面积：估计值；自瓜拉宁宜至瓜拉吉生之河口（梅加特·伊斯干达沙时大致即今马六甲州）。人口：尹庆来访时约2000人（英文维基）（D）。'),
           1424: (25, 1450, *EA, 0.05, 1450, *EST, *n('Area: estimate; Muzaffar Shah held the peninsula from the Dindings to Johor.', '面积：估计值；穆扎法尔沙据自天定至柔佛之半岛。')),
           1459: (150, 1477, *EA, 0.3, 1477, *EST, *n(MALN[0] + 'Near the 100 thousand threshold, so disputed.', MALN[1] + '接近10万门槛，故标争议。')),
           1488: (150, 1500, *EA, 0.3, 1500, *EST, *n(MALN[0] + 'With Kelantan from 1506.', MALN[1] + '1506年起含吉兰丹。')),
           1511: (42, 1520, *EA, 0.05, 1520, *EST, *n('Area: estimate; Johor, Riau-Lingga and Kampar after the loss of the town.', '面积：估计值；失城后之柔佛、廖内—林加与甘巴。'))})
PAHN = n('Area: estimate; the Pahang river basin (no map: Cliopatria\'s "Pahang Sultanate" of 1853–1889 is the later Bendahara kingdom, 40.7 thousand km²).', '面积：估计值；彭亨河流域（无地图：Cliopatria之“Pahang Sultanate”1853—1889年为后来之宰相王国，4.07万平方公里）。')
rows(PAH, {1470: (32, 1480, *EA, 0.1, 1480, *EST, *PAHN), 1495: (36, 1520, *EA, 0.1, 1520, *EST, *PAHN), 1540: (36, 1560, *EA, 0.1, 1560, *EST, *PAHN), 1590: (36, 1600, *EA, 0.1, 1600, *EST, *PAHN)})
KEDN = lambda y, v: n(f'Area: Cliopatria\'s Sultanate of Kedah ({y}), {v} thousand km², with Setul and Perlis.', f'面积：Cliopatria之吉打苏丹国（{y}），{float(v):g}千平方公里，含沙敦与玻璃市。')
rows(KED, {1474: (13.083, 1520, *G, 0.1, 1520, *EST, *KEDN('1512–1571', '13.083')), 1619: (13.112, 1650, *G, 0.1, 1650, *EST, *KEDN('1588–1690', '13.112')),
           1710: (13.083, 1750, *G, 0.15, 1750, *EST, *KEDN('1691–1799', '13.083')), 1786: (11.334, 1800, *G, 0.15, 1800, *EST, *KEDN('1800–1821, after the cession of Penang and Province Wellesley', '11.334'))})
JOHD = n('Area: derived from Cliopatria\'s Sultanate of Johor (1529–1625, 208.0 thousand km²), less Pahang (about 40, a separate polity until 1623): 168; the drawing includes the east Sumatran coast (Siak, Kampar, Bengkalis) under Johor\'s appointed chiefs.', '面积：据Cliopatria之柔佛苏丹国（1529—1625年，20.8万平方公里）减去彭亨（约4万，1623年前为独立政权）推算：16.8万；图中含柔佛委派首领治下之苏门答腊东岸（锡亚克、甘巴、明古连）。')
JOHN = lambda y, v: n(f'Area: Cliopatria\'s Sultanate of Johor ({y}), {v} thousand km², with Pahang, Riau-Lingga and the east Sumatran coast.', f'面积：Cliopatria之柔佛苏丹国（{y}），{float(v):g}千平方公里，含彭亨、廖内—林加与苏门答腊东岸。')
JOH_SPEC = {1528: (168, 1550, 'derived', 'cliopatria', 'disputed', 0.2, 1550, *EST, *JOHD), 1564: (168, 1600, 'derived', 'cliopatria', 'disputed', 0.2, 1600, *EST, *JOHD),
            1623: (206.799, 1650, *G, 0.3, 1650, *EST, *JOHN('1626–1669', '206.799')), 1673: (179.138, 1680, *G, 0.3, 1680, *EST, *JOHN('1670–1690', '179.138')),
            1699: (179.225, 1710, *G, 0.3, 1710, *EST, *JOHN('1691–1726', '179.225')), 1722: (164.664, 1750, *G, 0.3, 1750, *EST, *JOHN('1727–1819', '164.664')),
            1784: (164.664, 1800, *G, 0.3, 1800, *EST, *JOHN('1727–1819', '164.664'))}
rows(JOH, JOH_SPEC)
ADDN = lambda en, zh: n('Area: estimate; no map. ' + en, '面积：估计值；无地图。' + zh)
rows(PAN, {424: (22, 530, *EA, 0.1, 530, *EST, *ADDN('A coastal kingdom of the Bay of Bandon or the Kelantan coast.', '万伦湾或吉兰丹沿海之沿海王国。'))})
rows(LANG, {495: (15, 515, *EA, 0.1, 515, *EST, *ADDN('The Pattani river and its hinterland; the Liang shu\'s "30 days east to west" is not a measure of controlled land.', '北大年河及其腹地；《梁书》“东西三十日行”并非所控土地之量度。'))})
rows(CHI, {591: (18, 607, *EA, 0.1, 607, *EST, *ADDN('The Sui shu says "several thousand li" across; the site is disputed.', '《隋书》称“地方数千里”；地点有争议。'))})
TAMN = ADDN('The coast of Nakhon Si Thammarat and the Bay of Bandon.', '那空是贪玛叻与万伦湾沿海。')
rows(TAM, {1001: (28, 1010, *EA, 0.2, 1010, *EST, *TAMN), 1025: (28, 1150, *EA, 0.2, 1150, *EST, *TAMN), 1247: (28, 1250, *EA, 0.2, 1250, *EST, *TAMN)})
BUTN = ADDN('The Agusan delta and the Caraga coast to Surigao.', '阿古桑三角洲及至苏里高之卡拉加沿海。')
rows(BUT, {1001: (12, 1100, *EA, 0.05, 1100, *EST, *BUTN), 1521: (12, 1550, *EA, 0.05, 1550, *EST, *BUTN)} if SW['D5'] == 'a' else {1001: (12, 1100, *EA, 0.05, 1100, *EST, *BUTN)})
if MAI:
    rows(MAI, {971: (5, 1225, *EA, 0.03, 1225, *EST, *ADDN('A river town with its dependants.', '一河镇及其属地。'))})
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
d.link_event('E01157', TAM, 'affected', 'phase', source='enwiki;britannica_srivijaya')
if SW['D6'] == 'b':
    d.link_event('E01157', LANG, 'affected', 'end', source='enwiki;britannica_srivijaya')
EV['chitu607'] = ev('Sui embassy to Chi Tu', '隋使赤土', 'evt.treaty', 607, 610, [(SUI, 'party', ''), (CHI, 'party', '')],
   'Emperor Yang sent Chang Jun and Wang Junzheng to Chi Tu (607); the king\'s son Nayejia returned with them and was received at Hongnong (610) (Sui shu ch. 82).',
   '隋炀帝遣常骏、王君政使赤土（607年）；王子那邪迦随之入朝，610年谒帝于弘农（《隋书》卷82）。', src='enwiki;suishu82_ws')
EV['lang515'] = ev('Langkasuka embassy to the Liang', '狼牙修遣使梁朝', 'evt.treaty', 515, 515, [(LANG, 'party', ''), (LIANG, 'party', '')],
   'King Bhagadatta sent the envoy Acheduo with a memorial to Emperor Wu of Liang (Tianjian 14, 515), the first of four recorded missions (Liang shu ch. 54).',
   '婆伽达多王遣使阿撤多奉表梁武帝（天监十四年，515年），为所记四次遣使之首（《梁书》卷54）。', src='enwiki;liangshu54_ws')
EV['tam1247'] = ev('Chandrabhanu\'s invasions of Sri Lanka', '旃陀罗巴努侵锡兰', 'evt.invasion', 1247, 1262, [(TAM, 'party', 'phase')],
   'King Chandrabhanu of Tambralinga invaded Sri Lanka (1247), was driven back, set himself up in Jaffna and attacked again with Tamil allies, until his defeat by the Pandyas (c. 1262) (enwiki "Chandrabhanu", "Tambralinga").',
   '单马令王旃陀罗巴努侵锡兰（1247年），被逐退后据贾夫纳，又借泰米尔盟军再攻，至约1262年为潘地亚所败（英文维基“旃陀罗巴努”“单马令”）。')
EV['tam1272'] = ev('End of the Padmavamsa line of Tambralinga', '单马令莲花世系之终', 'evt.succession', 1272, 1272, [(TAM, 'affected', 'end'), (SUKH, 'affected', '')],
   'After plague and a Javanese attack, the last Padmavamsa king died without heirs (c. 1272); a prince from Phetchaburi–Ayodhya was assigned to Nakhon Si Thammarat, which became a Siamese müang and a tributary of Sukhothai (enwiki "Tambralinga").',
   '经瘟疫与爪哇来袭，莲花世系末王无嗣而卒（约1272年）；佛丕—阿瑜陀耶派王子治那空是贪玛叻，遂为暹罗属城及素可泰之朝贡国（英文维基“单马令”）。', start_precision='circa', certainty='disputed')
EV['but1001'] = ev('Butuan embassy to the Song', '蒲端遣使宋朝', 'evt.treaty', 1001, 1011, [(BUT, 'party', ''), (NSONG, 'party', '')],
   'King Kiling\'s envoys reached the Song court on 17 March 1001, again in 1003 and 1007, and his successor\'s embassy came in 1011 with a memorial on a gold tablet (Song shi ch. 489).',
   '其陵王之使于1001年3月17日至宋廷，1003、1007年复至；其继承者1011年遣使，以金版镌表（《宋史》卷489）。', src='enwiki;songshi489_ws')
EV['lima1521'] = ev('Magellan\'s expedition in the Visayas', '麦哲伦船队在米沙鄢', 'evt.treaty', 1521, 1521, [(BUT, 'party', 'phase' if SW['D5'] == 'a' else 'end'), (CEB, 'party', 'start' if SW['D3'] == 'a' else 'phase'), (CAST, 'party', '')],
   'Magellan met Rajah Kolambu of Limasawa and Rajah Siagu of Butuan (March 1521), sailed to Cebu (7 April), where Humabon and his chiefs were baptised (14 April), and held blood compacts with the rajahs (Pigafetta).',
   '麦哲伦会见利马萨瓦拉惹科兰布与蒲端拉惹西亚古（1521年3月），航至宿务（4月7日），胡马邦与其首领受洗（4月14日），并与诸拉惹歃血为盟（皮加费塔）。', src='enwiki;pigafetta')
EV['mactan'] = ev('Battle of Mactan', '麦克坦之战', 'evt.battle', 1521, 1521, [(CEB, 'party', ''), (CAST, 'party', '')],
   'Lapulapu of Mactan defeated and killed Magellan (27 April 1521), who had attacked him for Humabon; Humabon\'s men then killed many of the Spanish at a feast (1 May) (Pigafetta).',
   '麦克坦之拉普拉普击败并杀死为胡马邦出征之麦哲伦（1521年4月27日）；胡马邦部众随后于宴会上杀西班牙人多名（5月1日）（皮加费塔）。', src='enwiki;pigafetta')
if SW['D5'] == 'a':
    EV['but1597'] = ev('Jesuit mission to Butuan', '耶稣会传教蒲端', 'evt.annexation', 1596, 1597, [(BUT, 'affected', 'end'), (CAST, 'party', '')],
       'Jesuits under Valerio de Ledesma began a mission at Butuan (1596) to secure a Spanish foothold in Mindanao; the first church was inaugurated on 8 September 1597, bringing Butuan under Spanish rule (enwiki).',
       '瓦莱里奥·德莱德斯马率耶稣会士于1596年在蒲端传教，以在棉兰老取得立足点；1597年9月8日首座教堂落成，蒲端归西班牙统治（英文维基）。')
EV['cebu1565'] = ev('Spanish conquest of Cebu', '西班牙征服宿务', 'evt.invasion', 1565, 1565, [(CEB, 'affected', 'end'), (CAST, 'party', '')],
   'Legazpi\'s fleet bombarded and took Cebu (27 April 1565); Rajah Tupas submitted by treaty and the Spanish founded San Miguel, their first settlement in the islands (enwiki).',
   '黎牙实比舰队炮击并攻取宿务（1565年4月27日）；拉惹图帕斯订约归附，西班牙人建圣米格尔，为其在群岛之首个据点（英文维基）。')
EV['tondo1500'] = ev('Bruneian attack on Tondo', '浡泥攻汤都', 'evt.invasion', 1500, 1500, [(BRU, 'party', ''), (TON, 'affected', 'phase'), (MAY, 'party', 'start')],
   'Sultan Bolkiah of Brunei attacked Tondo to break its monopoly of the China trade and set up Maynila under a Bruneian-linked house (c. 1500, "Battle of Manila (1500)"; enwiki "Tondo (historical polity)").',
   '浡泥苏丹博尔基亚攻汤都以打破其对华贸易垄断，并立亲浡泥之王室于梅尼拉（约1500年，“1500年马尼拉之战”；英文维基“汤都”）。', start_precision='circa', certainty='disputed')
EV['manila1570'] = ev('Battle of Manila (1570)', '马尼拉之战（1570年）', 'evt.battle', 1570, 1570, [(MAY, 'affected', ''), (CAST, 'party', '')],
   'Martín de Goiti\'s force fought Rajah Sulayman at Maynila (24 May 1570) and the town was burnt (enwiki "Maynila (historical polity)").',
   '马丁·德戈伊蒂部与拉惹苏莱曼战于梅尼拉（1570年5月24日），城被焚（英文维基“梅尼拉”）。')
EV['manila1571'] = ev('Spanish establishment of Manila', '西班牙建立马尼拉城', 'evt.annexation', 1571, 1571, [(MAY, 'affected', 'end'), (TON, 'affected', 'end'), (CAST, 'party', '')],
   'Legazpi reached terms with Rajah Matanda, Lakandula and Sulayman (19 May 1571) and declared Maynila the Spanish city of Manila (24 June 1571); the Macabebe chief Tarik Sulayman fell at Bangkusay (3 June) (enwiki).',
   '黎牙实比与拉惹马坦达、拉坎杜拉、苏莱曼议定（1571年5月19日），宣布梅尼拉为西班牙马尼拉城（6月24日）；马卡贝贝首领塔里克·苏莱曼战死于班库赛（6月3日）（英文维基）。')
EV['sin1350'] = ev('Majapahit attack on Singapura', '满者伯夷攻新加坡拉', 'evt.invasion', 1350, 1350, [(MAJ, 'party', ''), (SIN, 'affected', 'phase')],
   'A Majapahit fleet under Hayam Wuruk attacked Singapura (c. 1350) and was beaten off (enwiki "Kingdom of Singapura", "Sack of Singapore").',
   '哈奄·武禄之满者伯夷水军攻新加坡拉（约1350年），被击退（英文维基“新加坡拉王国”“新加坡之劫”）。', start_precision='circa', certainty='disputed')
EV['sin1398'] = ev('Sack of Singapura', '新加坡拉之劫', 'evt.invasion', 1398, 1398, [(SIN, 'affected', 'end'), (MAJ, 'party', '')],
   'Singapura fell to a Majapahit attack in the Malay Annals (to Siam in the Portuguese accounts) (1398); Parameswara fled to the peninsula (enwiki "Sack of Singapore").',
   '《马来纪年》载新加坡拉为满者伯夷所破（葡萄牙记载作暹罗）（1398年）；拜里迷苏剌出走半岛（英文维基“新加坡之劫”）。', certainty='disputed')
EV['mal1405'] = ev('Ming investiture of Malacca', '明封满剌加', 'evt.treaty', 1403, 1405, [(MAL, 'party', ''), (MING, 'party', '')],
   'The Ming envoy Yin Qing came to Malacca (1403); Parameswara\'s envoys reached Nanjing (1405) and he was made king of Malacca, with a stele for the "guardian mountain of the state"; Zheng He called from 1407 (Ming shi ch. 325).',
   '明使尹庆至满剌加（1403年）；拜里迷苏剌之使至南京（1405年），封为满剌加国王，封其山为镇国之山并立碑；郑和自1407年起屡至（《明史》卷325）。', src='enwiki;mingshi325_ws')
EV['mal1446'] = ev('Siamese invasions of Malacca', '暹罗入侵马六甲', 'evt.war', 1446, 1456, [(MAL, 'party', ''), (AYU, 'party', '')],
   'Ayutthaya invaded overland (1446) and by sea (1456); Tun Perak and Tun Hamzah drove the fleet off near Batu Pahat, and Malacca made Tun Perak bendahara (enwiki "Malacca Sultanate").',
   '阿瑜陀耶陆路（1446年）与海路（1456年）入侵；敦·霹雳与敦·哈姆扎于峇株巴辖附近击退其水军，马六甲遂以敦·霹雳为宰相（英文维基“马六甲苏丹国”）。')
EV['mal1511'] = ev('Capture of Malacca (1511)', '葡萄牙攻占马六甲（1511年）', 'evt.invasion', 1511, 1511, [(PORT, 'party', ''), (MAL, 'affected', 'phase')],
   'Afonso de Albuquerque\'s fleet attacked on 25 July and took Malacca on 15 August 1511; Sultan Mahmud Shah withdrew to Pahang and Bintan (enwiki "Capture of Malacca (1511)").',
   '阿方索·德阿尔布克尔克舰队7月25日进攻，1511年8月15日攻占马六甲；苏丹马哈茂德沙退往彭亨与民丹（英文维基）。')
EV['bin1526'] = ev('Portuguese destruction of Bintan', '葡萄牙毁民丹', 'evt.invasion', 1526, 1526, [(PORT, 'party', ''), (MAL, 'affected', '')],
   'Pedro Mascarenhas razed the sultan\'s fortified capital at Kopak on Bintan (1526); Mahmud Shah fled to Kampar, where he died in 1528 (enwiki).',
   '佩德罗·马斯卡雷尼亚斯攻毁民丹科帕之苏丹都城（1526年）；马哈茂德沙逃往甘巴，1528年卒于该地（英文维基）。')
EV['pah1617'] = ev('Acehnese conquest of Pahang', '亚齐征服彭亨', 'evt.invasion', 1617, 1617, [(ACEH, 'party', ''), (PAH, 'affected', 'end')],
   'Iskandar Muda of Aceh attacked Pahang, which had accepted a Portuguese-backed sultan; Abdul Jalil Shah III fled to Lingga (1617) (enwiki "Pahang Sultanate").',
   '亚齐伊斯干达·慕达攻接受葡萄牙所扶苏丹之彭亨；阿卜杜勒·贾利勒沙三世逃往林加（1617年）（英文维基“彭亨苏丹国”）。')
EV['pah1612'] = ev('Johor–Pahang war', '柔佛—彭亨战争', 'evt.war', 1612, 1613, [(JOH, 'party', ''), (PAH, 'party', ''), (BRU, 'party', '')],
   'After a royal quarrel Johor attacked Pahang and overran the suburbs of Pekan (September 1612); Pahang beat Johor with Brunei\'s help (1613) (enwiki "Pahang Sultanate"; Ming shi ch. 325).',
   '因王室争端，柔佛攻彭亨，破北根近郊（1612年9月）；彭亨借浡泥之助败柔佛（1613年）（英文维基“彭亨苏丹国”；《明史》卷325）。', src='enwiki;mingshi325_ws')
EV['ked1619'] = ev('Acehnese conquest of Kedah', '亚齐征服吉打', 'evt.invasion', 1619, 1619, [(ACEH, 'party', ''), (KED, 'affected', 'phase')],
   'Iskandar Muda\'s fleet took Kedah and carried Sultan Sulaiman Shah II to Aceh (1619) (enwiki "Kedah Sultanate").',
   '伊斯干达·慕达之水军取吉打，掳苏丹苏莱曼沙二世至亚齐（1619年）（英文维基“吉打苏丹国”）。')
EV['ked1786'] = ev('Lease of Penang', '租借槟榔屿', 'evt.treaty', 1786, 1786, [(KED, 'party', 'phase')],
   'Sultan Abdullah Mukarram Shah let Francis Light occupy Penang for the East India Company (11 August 1786) on a promise of protection against Siam that the company did not keep (enwiki "Kedah Sultanate").',
   '苏丹阿卜杜拉·穆卡拉姆沙以抗暹罗之保护承诺允弗朗西斯·莱特为东印度公司占据槟榔屿（1786年8月11日），公司未践其诺（英文维基“吉打苏丹国”）。')
EV['ked1803'] = ev('Siamese deposition of Dziaddin II of Kedah', '暹罗废吉打迪亚乌丁二世', 'evt.succession', 1803, 1803, [(KED, 'affected', 'end' if SW['D8'] == 'a' else ''), (RATT, 'party', '')],
   'The king of Siam forced Sultan Dziaddin Mukarram Shah II to abdicate and installed his nephew Ahmad Tajuddin Halim Shah II (1803); in 1808 Siam made the rival claimant Tunku Bisnu ruler of Setul (enwiki "Kedah Sultanate").',
   '暹罗国王逼苏丹迪亚乌丁·穆卡拉姆沙二世退位，立其侄艾哈迈德·塔朱丁·哈利姆沙二世（1803年）；1808年又立争位者东姑比斯努为沙敦王（英文维基“吉打苏丹国”）。')
if SW['D8'] == 'b':
    EV['ked1821'] = ev('Siamese invasion of Kedah', '暹罗入侵吉打', 'evt.invasion', 1821, 1821, [(KED, 'affected', 'end'), (RATT, 'party', '')],
       'Siamese forces from Ligor took Alor Setar (November 1821); Sultan Ahmad Tajuddin fled to Penang and Siam ruled Kedah directly until 1842 (enwiki "Siamese invasion of Kedah").',
       '六坤之暹罗军取亚罗士打（1821年11月）；苏丹艾哈迈德·塔朱丁逃往槟榔屿，暹罗直接统治吉打至1842年（英文维基“暹罗入侵吉打”）。')
EV['joh1564'] = ev('Acehnese sack of Johor Lama', '亚齐破旧柔佛', 'evt.invasion', 1564, 1564, [(ACEH, 'party', ''), (JOH, 'affected', 'phase')],
   'Aceh took Johor Lama and carried Sultan Alauddin Riayat Shah II to Aceh, where he was killed (1564) (enwiki "Johor Sultanate").',
   '亚齐取旧柔佛，掳苏丹阿劳丁·里亚特沙二世至亚齐并杀之（1564年）（英文维基“柔佛苏丹国”）。')
EV['mal1641'] = ev('Siege of Malacca (1641)', '马六甲之围（1641年）', 'evt.siege', 1640, 1641, [(DUTCH, 'party', ''), (JOH, 'party', ''), (PORT, 'affected', '')],
   'Dutch and Johor forces under the Bendahara of Johor besieged Portuguese Malacca from August 1640; it surrendered on 14 January 1641 and passed to the VOC under the agreement of 1606 (enwiki "Johor Sultanate").',
   '荷兰与柔佛宰相所率联军自1640年8月围葡属马六甲，1641年1月14日城降，依1606年协议归荷兰东印度公司（英文维基“柔佛苏丹国”）。')
EV['joh1673'] = ev('Jambi sack of Batu Sawar', '占碑破峇株沙瓦', 'evt.invasion', 1673, 1673, [(JOH, 'affected', 'phase')],
   'In the Johor–Jambi wars (1666–1679) Jambi sacked the Johor capital Batu Sawar (1673); Abdul Jalil Shah III fled to Pahang and died there (1677) (enwiki "Johor Sultanate", "Johor–Jambi wars").',
   '柔佛—占碑战争（1666—1679年）中占碑攻破柔佛都城峇株沙瓦（1673年）；阿卜杜勒·贾利勒沙三世逃往彭亨，1677年卒（英文维基）。')
EV['joh1699'] = ev('Assassination of Mahmud Shah II of Johor', '柔佛马哈茂德沙二世遇弑', 'evt.assassination', 1699, 1699, [(JOH, 'affected', 'phase')],
   'Megat Sri Rama killed Sultan Mahmud Shah II in revenge for his wife (1699), ending the Malacca line; the Bendahara Abdul Jalil was proclaimed sultan (enwiki "Johor Sultanate").',
   '梅加特·斯里·拉马为其妻复仇，杀苏丹马哈茂德沙二世（1699年），马六甲王系绝；宰相阿卜杜勒·贾利勒被立为苏丹（英文维基“柔佛苏丹国”）。')
EV['joh1718'] = ev('Raja Kecil\'s conquest of Johor', '拉惹基吉取柔佛', 'evt.invasion', 1718, 1718, [(JOH, 'affected', 'end' if SW['D2'] == 'b' else ''), (SIAK, 'party', '')],
   'Raja Kecil, claiming to be the son of Mahmud Shah II, took the Johor capital with Minangkabau and Orang Laut forces (February 1718) and proclaimed himself Sultan Abdul Jalil Rahmat Shah (enwiki "Raja Kecil").',
   '自称马哈茂德沙二世之子之拉惹基吉率米南加保人与海人取柔佛都城（1718年2月），自立为苏丹阿卜杜勒·贾利勒·拉赫马特沙（英文维基“拉惹基吉”）。')
EV['joh1722'] = ev('Bugis restoration of Sulaiman of Johor', '武吉斯人立柔佛苏莱曼', 'evt.restoration', 1722, 1722, [(JOH, 'party', 'phase' if SW['D2'] == 'a' else 'start')],
   'The Bugis brothers under Daeng Parani drove Raja Kecil from Riau and crowned Sulaiman, son of Abdul Jalil IV (4 October 1722); Daeng Marewah became the first Yang di-Pertuan Muda (enwiki "Yang di-Pertuan Muda of Riau").',
   '达因·帕拉尼等武吉斯兄弟逐拉惹基吉出廖内，立阿卜杜勒·贾利勒四世之子苏莱曼（1722年10月4日）；达因·马勒瓦为首任副王（英文维基“廖内副王”）。')
EV['joh1784'] = ev('Riau War and the VOC treaty of 1784', '廖内战争与1784年荷兰东印度公司条约', 'evt.treaty', 1784, 1784,
   [(JOH, 'party', 'end' if SW['D1'] == 'a' else 'phase'), (DUTCH, 'party', '')],
   'The VOC besieged Riau and then defeated the Bugis before Malacca, where Raja Haji fell (18 June 1784); on 10 November 1784 Mahmud Shah III accepted Johor, Pahang and Riau as a perpetual fief of the VOC with a Dutch Resident and the exclusion of the Bugis from office (enwiki; JSEAS; Cornell eCommons).',
   '荷兰东印度公司围廖内，后于马六甲城下败武吉斯人，拉惹·哈只阵亡（1784年6月18日）；1784年11月10日马哈茂德沙三世接受柔佛、彭亨、廖内为公司之永久封地，接纳荷兰驻扎官，并禁武吉斯人任职（英文维基；JSEAS；康奈尔eCommons）。',
   src='enwiki;jseas_dutch_singapore;cornell_riau')

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(SIN, MAL, 'succeeded_by', certainty='probable', source='enwiki;britannica_malacca', note_en='Parameswara, last king of Singapura, founded Malacca (c. 1400)', note_zh='新加坡拉末王拜里迷苏剌建马六甲（约1400年）')
rel(MAL, JOH, 'succeeded_by', certainty='certain', source=W, note_en='Alauddin Riayat Shah II, son of the last sultan of Malacca, founded Johor (1528)', note_zh='马六甲末代苏丹之子阿劳丁·里亚特沙二世建柔佛（1528年）')
rel(PAH, MAL, 'vassal_of', start=1470, end=1511, certainty='probable', source=W, note_en='Founded by a Malaccan prince; Malacca\'s vassal until the fall of Malacca, with its own succession and wars (I5 holds)', note_zh='由马六甲王子所建；至马六甲陷落前为其藩属，自主继承、自行征战（合于I5）')
rel(MAY, BRU, 'vassal_of', start=1500, end=1571, certainty='disputed', source=W, note_en='A Bruneian satellite in the sources; its rajahs were kin of the sultan of Brunei and succeeded within their own house', note_zh='史料称为浡泥之附庸；其拉惹为浡泥苏丹之亲族，在本家族内继承')
rel(TON, CAST, 'merged_into', start=1571, certainty='certain', source=W, note_en='Lakandula\'s submission and the Spanish city of Manila (1571)', note_zh='拉坎杜拉归附与西班牙马尼拉城建立（1571年）')
rel(MAY, CAST, 'merged_into', start=1571, certainty='certain', source=W, note_en='Declared the Spanish city of Manila (24 June 1571)', note_zh='宣布为西班牙马尼拉城（1571年6月24日）')
rel(CEB, CAST, 'merged_into', start=1565, certainty='certain', source=W, note_en='Legazpi\'s conquest and Tupas\'s treaty (1565)', note_zh='黎牙实比征服与图帕斯订约（1565年）')
if SW['D5'] == 'a':
    rel(BUT, CAST, 'merged_into', start=1597, certainty='probable', source=W, note_en='The Jesuit mission and church (1596–1597)', note_zh='耶稣会传教与教堂（1596—1597年）')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of B5)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Gangga Negara', name_zh='恒河城', start=100, end=1026, start_precision='century', outcome='i4', source=W,
  reason_en='A semi-legendary Hindu kingdom of the Malay Annals and the Kedah Annals in the Beruas–Dinding area; no ruler is recorded within the period and its fall to Rajendra Chola (1025) rests on an identification (S128 C016, recorded in S133)',
  reason_zh='《马来纪年》与《吉打纪年》所载天定—马鲁士一带之半传说印度教王国；期内无君主记载，其1025年亡于罗贞陀罗·朱罗之说出于比定（S128 C016，S133记录）')
X(name_en='Tun Sun', name_zh='顿逊', start=200, end=600, start_precision='century', end_precision='century', outcome='i4', related_polity_id=FUNAN, source='enwiki;liangshu54_ws',
  reason_en='Five "kings" on the isthmus subject to Funan (Liang shu ch. 54); no ruler named and the site disputed, so it fails the R4 a case note, and as a Funan dependant it would fail I5 V1–V3 in any case (S128 C018, recorded in S133)',
  reason_zh='《梁书》卷54载地峡上属扶南之“五王”；无君主名，地点有争议，不合R4 a案例说明，且作为扶南属地亦不合I5 V1—V3（S128 C018，S133记录）')
X(name_en='Takkola', name_zh='头谷', start=100, end=1200, start_precision='century', end_precision='century', outcome='non_polity', source=W,
  reason_en='An emporium on the isthmus named by Ptolemy, the Milindapañha and the Tanjore inscription (1025); no ruler or institutions are recorded: a port, not a polity (S128 C019, recorded in S133)',
  reason_zh='托勒密、《弥兰陀问经》与坦焦尔碑（1025年）所载地峡之商埠；无君主或机构记载：为港口而非政权（S128 C019，S133记录）')
X(name_en='Nakhon Si Thammarat under Sukhothai and Ayutthaya', name_zh='洛坤（素可泰、阿瑜陀耶属下）', start=1272, end=1782, start_precision='circa', outcome='i5_v1', related_polity_id=AYU, source=W,
  reason_en='After the end of Tambralinga\'s Padmavamsa line (c. 1272), princes appointed from Phetchaburi–Ayodhya ruled the city; it was Sukhothai\'s southernmost tributary (the Ram Khamhaeng stele) and then a Siamese müang whose rulers the kings appointed (I5 V1) (S128 C027, recorded in S133)',
  reason_zh='单马令莲花世系断绝（约1272年）后，由佛丕—阿瑜陀耶委派之王子治其城；为素可泰最南之朝贡国（兰甘亨碑），后为暹罗属城，其君由国王任命（I5 V1）（S128 C027，S133记录）')
X(name_en='Namayan', name_zh='纳马延', start=1175, end=1571, start_precision='circa', outcome='filter', related_polity_id=MAY, source=W,
  reason_en='A Pasig river bayan of several barangays (Sapa) upstream of Maynila; no dependants or territory beyond its river reach are shown, so it falls below the bayan filter (R2 a, F3); Cliopatria draws it 1202–1571 (S128 C045, recorded in S133)',
  reason_zh='梅尼拉上游巴石河上由数个巴朗盖组成之巴扬（萨帕）；无属地或越出其河段之领土记载，故未达巴扬筛选（R2 a，F3）；Cliopatria绘其1202—1571年（S128 C045，S133记录）')
X(name_en='Pila (Pailah)', name_zh='皮拉', start=900, end=1571, start_precision='circa', outcome='filter', related_polity_id=TON, source=W,
  reason_en='The Pailah of the Laguna Copperplate Inscription (900), placed at Pila (Laguna) or in Bulacan; a bayan without recorded dependants, below the bayan filter (R2 a) (S128 C046, recorded in S133)',
  reason_zh='拉古纳铜板铭文（900年）之派拉，置于拉古纳之皮拉或布拉干；无属地记载之巴扬，未达巴扬筛选（R2 a）（S128 C046，S133记录）')
X(name_en='Cainta, Kumintang and Ibalon', name_zh='凯恩塔、库敏堂、伊巴隆', start=1200, end=1571, start_precision='century', outcome='filter', related_polity_id=MAY, source=W,
  reason_en='Luzon bayan known from the Spanish accounts (Cainta\'s fortified town, the Kumintang of Batangas, Ibalon in Bicol); no dependants shown, below the bayan filter (R2 a) (S128 C047, recorded in S133)',
  reason_zh='西班牙记载所见之吕宋巴扬（凯恩塔之设防城镇、八打雁之库敏堂、比科尔之伊巴隆）；无属地记载，未达巴扬筛选（R2 a）（S128 C047，S133记录）')
if SW['D4'] == 'a':
    X(name_en='Ma-i (with Sandao and Pulilu)', name_zh='麻逸（及三屿、蒲里噜）', start=971, end=1339, start_precision='circa', end_precision='circa', outcome='i4', source='enwiki;songshi186_ws;songshi489_ws',
      reason_en='S133 D4 a: the Chinese records name Ma-i among the countries trading at Guangzhou (Song shi ch. 186, 971), give its distance from Champa (ch. 489) and describe its officials and its dependants Sandao and Pulilu (Zhu fan zhi, 1225) without naming a ruler or recording an embassy, and its site is disputed (Mindoro or Bay, Laguna): it fails the R4 a case note (S128 C044 and C048)',
      reason_zh='S133 D4 a：中国记载列麻逸于广州通商诸国（《宋史》卷186，971年），记其距占城之程（卷489），述其官吏及属国三屿、蒲里噜（《诸蕃志》，1225年），而无君主名或遣使记载，且地点有争议（民都洛或拉古纳湾）：不合R4 a案例说明（S128 C044与C048）')
else:
    X(name_en='Sandao and Pulilu', name_zh='三屿与蒲里噜', start=1225, end=1225, outcome='filter', related_polity_id=MAI, source=W,
      reason_en='Named in the Zhu fan zhi (1225) as dependants of Ma-i: below the bayan filter (R2 a) and dependants of Ma-i (S128 C048, recorded in S133)',
      reason_zh='《诸蕃志》（1225年）列为麻逸之属国：未达巴扬筛选（R2 a），且为麻逸属地（S128 C048，S133记录）')
X(name_en='Caboloan', name_zh='卡博洛安', start=1500, end=1611, start_precision='century', outcome='i4', source=W,
  reason_en='The interior Pangasinan polity of Binalatongan; its kings Kasikis and Kasilag go back only to the census of 1918 and are doubted by Fernandez (2010), and no contemporary record names its ruler before the Spanish (S128 C082 tested in S133)',
  reason_zh='宾纳拉通安之内陆邦阿西楠政权；其王卡西基斯、卡西拉格仅可追溯至1918年人口普查，费尔南德斯（2010年）存疑，西班牙人到来前无同时代记载名其君主（S128 C082于S133检验）')
X(name_en='Pangasinan (Lingayen Gulf coast)', name_zh='冯嘉施兰（林加延湾沿岸）', start=1406, end=1572, outcome='filter', source='enwiki;mingshi323_ws',
  reason_en='The coastal Pangasinan of the Ming records sent tribute in 1406–1411 under named chieftains (Kamayin and others) with Lüsong (Ming shi ch. 323), so R4 a holds, but no dependants or hegemony are recorded: below the bayan filter (R2 a, F3) (S128 C082 tested in S133)',
  reason_zh='明代记载之沿海冯嘉施兰于1406—1411年由具名首领（嘎麻因等）随吕宋入贡（《明史》卷323），合于R4 a，然无属地或霸权记载：未达巴扬筛选（R2 a，F3）（S128 C082于S133检验）')
X(name_en='Peureulak', name_zh='八儿剌', start=840, end=1292, start_precision='circa', outcome='i4', related_polity_id=PASAI, source=W,
  reason_en='Its sultans from 840 rest on late Acehnese tradition (the Idharul Haq); Marco Polo (1292) names Ferlec as a Muslim town without a ruler: no contemporary record of a polity (S128 C051, recorded in S133)',
  reason_zh='其自840年起之苏丹仅见于晚期亚齐传说（《真理之显》）；马可·波罗（1292年）仅称Ferlec为穆斯林城镇而无君主：无政权之同时代记载（S128 C051，S133记录）')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(TON, 'Tondo', 'same', 'Q1642472', 'Snapshots 1375–1571', '快照为1375—1571年'),
      (CEB, 'Rajahnate of Cebu', 'same', 'Q4401071', 'Snapshots 1497–1571', '快照为1497—1571年'),
      (SIN, 'Kingdom of Singapura', 'same', 'Q27842', 'Snapshots 1305–1401', '快照为1305—1401年'),
      (MAL, 'Sultanate of Malacca', 'same', 'Q46652', 'Only the snapshots of 1459–1528 are the sultanate; Cliopatria continues the entity as Portuguese and Dutch Malacca to 1861', '仅1459—1528年之快照为苏丹国；Cliopatria将该实体延续为葡属及荷属马六甲至1861年'),
      (KED, 'Sultanate of Kedah', 'same', 'Q1317579', 'Snapshots 1139–1910; the restored sultanate after 1842 is left to B10', '快照为1139—1910年；1842年后复立之苏丹国留待B10'),
      (JOH, 'Sultanate of Johor', 'same', 'Q1150344', 'Snapshots 1529–1884; the drawing after 1824 is the later Johor (S128 C102)', '快照为1529—1884年；1824年后之图为后来之柔佛（S128 C102）')]
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power), #4 Joseon 1392–1592; Srivijaya and Champa (S129–S130) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECHP = g('C', 'Boat building, iron and gold working: the ordinary technology of the island ports.', '造船、冶铁与金工：海岛港口之通行技术。')
TECHM = g('C', 'Malay shipbuilding, bronze cannon bought or cast; nothing beyond its neighbours.', '马来造船，购铸铜炮；未超越邻邦。')
SOCP = g('C', L + 'no welfare beyond ordinary datu obligations.', LZ + '除一般达图义务外无民生记载。')
SOCM = g('C', 'Customary law and Islamic charity; no state relief beyond the ordinary.', '习惯法与伊斯兰慈善；国家赈济未逾常例。')
def CC(econ, mil, cult, gov, tech=TECHM, soc=SOCM):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def PP(econ, mil, cult, gov):
    return CC(econ, mil, cult, gov, tech=TECHP, soc=SOCP)
RAT = {}
RAT[TON] = {900: PP(g('C', L + 'river trade with Java recorded in the inscription.', LZ + '铭文所见与爪哇之河运贸易。'), g('C', L + 'nothing recorded.', LZ + '无记载。'),
                    g('C', 'The Laguna Copperplate, the oldest Philippine document.', '拉古纳铜板，菲律宾最古之文书。'), g('C', L + 'a senapati and officials in one inscription.', LZ + '仅一铭文载将军与官员。')),
            1500: PP(g('B', 'Shared monopoly of the Chinese trade with Maynila.', '与梅尼拉共享对华贸易垄断。'), g('C', 'Lost ground to Brunei; no resistance to Legazpi.', '败于浡泥；未抗黎牙实比。'),
                     g('C', 'Baybayin script and Anito cult.', '巴贝因文字与安尼托信仰。'), g('C', 'A lakan over allied datus; no single king.', '拉坎统领盟友达图；无一统之王。'))}
RAT[MAY] = {1500: PP(g('C', 'Retail of Chinese goods across the islands.', '于群岛零售中国货物。'), g('C', 'Set up by a Bruneian attack.', '由浡泥攻伐而立。'),
                     g('C', L + 'Islam brought by Bruneian traders.', LZ + '浡泥商人带来伊斯兰教。'), g('C', L + 'a rajah\'s court with a palisade.', LZ + '设栅之拉惹宫廷。')),
            1521: PP(g('C', 'Port of the Manila Bay trade with Brunei and China.', '马尼拉湾对浡泥与中国贸易之港。'), g('C', 'Cannon and palisade; burnt in 1570.', '有火炮与木栅；1570年被焚。'),
                     g('C', 'Islamic court with Tagalog culture.', '伊斯兰宫廷兼他加禄文化。'), g('C', 'Co-rulers Matanda and Sulayman.', '马坦达与苏莱曼共治。'))}
CEBR = PP(g('C', 'A port taxing visiting ships.', '向来船征税之港口。'), g('C', 'Allied with Magellan; Mactan defied it.', '与麦哲伦结盟；麦克坦抗命。'),
          g('C', L + 'Visayan religion; first baptisms 1521.', LZ + '米沙鄢宗教；1521年首批洗礼。'), g('C', 'A rajah over allied chiefs.', '拉惹统领盟友首领。'))
RAT[CEB] = {CEB_START: CEBR} if SW['D3'] == 'a' else {1400: PP(g('C', L + 'a trading port.', LZ + '贸易港口。'), g('C', L + 'nothing recorded.', LZ + '无记载。'), g('C', L + 'nothing recorded.', LZ + '无记载。'), g('C', L + 'known from a disputed chronicle.', LZ + '仅见于有争议之编年史。')), 1521: CEBR}
RAT[SIN] = {SIN_START: CC(g('C', 'Entrepôt of Yuan trade; Chinese wares at Fort Canning.', '元代转口港；福康宁山出土中国器物。'), g('C', 'Repelled a Siamese fleet (c. 1330).', '击退暹罗水军（约1330年）。'),
                        g('C', L + 'Malay Annals legend; gold ornaments of Fort Canning.', LZ + '《马来纪年》传说；福康宁山金饰。'), g('C', L + 'a chief perhaps under an overlord.', LZ + '酋长或受宗主节制。'), soc=SOCP),
            1350: CC(g('C', 'Port trade between Siam and Java.', '暹罗与爪哇间之港口贸易。'), g('D', 'Sacked in 1398.', '1398年城破。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'a raja dependent on the Orang Laut.', LZ + '倚海人之拉惹。'), soc=SOCP)}
RAT[MAL] = {1400: CC(g('B', 'A new port drawing traders under Ming protection.', '明保护下吸引商贾之新港。'), g('C', 'Walled town; relied on Ming protection.', '筑城；倚明保护。'),
                     g('C', 'Royal visits to the Ming court.', '亲朝明廷。'), g('C', 'A raja with a bendahara over a small realm.', '拉惹与宰相治一小邦。')),
            1424: CC(g('A', 'Four shahbandars and the Maritime Laws regulated a leading entrepôt.', '四港务官与海事法管理一大转口港。'), g('B', 'Repelled Siamese invasions in 1446 and 1456.', '击退1446、1456年暹罗入侵。'),
                     g('B', 'Centre of Islamic learning and Classical Malay.', '伊斯兰学术与古典马来语之中心。'), g('B', 'Codified laws and offices under the sultan.', '苏丹之下法典化之法律与官职。')),
            1459: CC(g('A', 'Chief entrepôt of the Straits for Indian cloth, spices and Chinese goods.', '海峡印度布、香料与中国货物之首要转口港。'), g('B', 'Conquered Pahang\'s rulers and the Sumatran coast.', '征服彭亨统治者及苏门答腊沿海。'),
                     g('A', 'Malay literature, Jawi and Islamic scholarship spread the Malacca model.', '马来文学、爪夷文与伊斯兰学术传播马六甲模式。'), g('A', 'Tun Perak\'s bendaharaship and the Malacca law codes.', '敦·霹雳任宰相与马六甲法典。')),
            1488: CC(g('A', 'Peak of the entrepôt: Pires counted traders from 84 languages.', '转口港极盛：皮雷斯记有84种语言之商人。'), g('C', 'Took Kelantan, but fell to Albuquerque in weeks.', '取吉兰丹，然数周内为阿尔布克尔克所破。'),
                     g('A', 'Hikayat and court culture at their height.', '传记文学与宫廷文化最盛。'), g('B', 'Able bendaharas, but court feuds weakened it.', '宰相能干，然宫廷内斗削弱之。')),
            1511: CC(g('C', 'Lost the entrepôt; trade dispersed.', '失转口港；贸易四散。'), g('C', 'Raids on Malacca until Bintan was razed.', '袭扰马六甲至民丹被毁。'),
                     g('C', 'Court traditions carried to Johor and Perak.', '宫廷传统传至柔佛与霹雳。'), g('C', 'A court in exile with island bases.', '据岛屿之流亡宫廷。'))}
PAHR = lambda e, m, c, gv: CC(e, m, c, gv)
RAT[PAH] = {1470: CC(g('C', 'Gold and tin of the Pahang river.', '彭亨河之金与锡。'), g('C', 'Killed Terengganu\'s chief; no great war.', '杀登嘉楼首领；无大战。'),
                     g('C', 'Tomb inscriptions of its first sultan.', '首任苏丹之墓碑铭文。'), g('C', 'A Malaccan court transplanted to Pekan.', '移植于北根之马六甲式宫廷。')),
            1495: CC(g('C', 'Gold trade with Malacca and Patani.', '与马六甲、北大年之黄金贸易。'), g('B', 'Repelled Ligor (1500) and fought the Portuguese.', '击退六坤（1500年），抗葡萄牙。'),
                     g('C', L + 'little beyond court tradition.', LZ + '除宫廷传统外记载甚少。'), g('C', 'Joint rulers and a strong bendahara.', '共治君主与强势宰相。')),
            1540: CC(g('C', 'Gold sold in quantity at Malacca.', '大量黄金售于马六甲。'), g('C', 'Joined sieges of Malacca without success.', '参与围攻马六甲未果。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Rulers murdered in succession.', '君主相继被弑。')),
            1590: CC(g('C', 'Trade with the Dutch and Patani.', '与荷兰、北大年贸易。'), g('C', 'Beat Johor (1613) but fell to Aceh (1617).', '败柔佛（1613年），后亡于亚齐（1617年）。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A foreign-backed sultan before the fall.', '亡前为外国所扶之苏丹。'))}
RAT[KED] = {1474: CC(g('C', 'Pepper and rice trade at the Kedah river.', '吉打河之胡椒与稻米贸易。'), g('C', 'A tributary of Siam with no great wars.', '暹罗之朝贡国，无大战。'),
                     g('C', 'Islamic court and the nobat.', '伊斯兰宫廷与诺巴特乐。'), g('C', 'A sultan with his chiefs.', '苏丹与其诸首领。')),
            1619: CC(g('C', 'Recovered trade after the Acehnese raid.', '亚齐袭击后恢复贸易。'), g('D', 'Conquered by Aceh and its sultan carried off.', '为亚齐征服，苏丹被掳。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'The line restored under Rijaluddin.', '里贾鲁丁复兴王系。')),
            1710: CC(g('C', 'Pepper, tin and the trade of Kuala Kedah.', '胡椒、锡与瓜拉吉打之贸易。'), g('C', 'Wars with the Bugis; no lasting gain.', '与武吉斯人交战；无持久之得。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A long reign of a sultan with his chiefs.', '苏丹长期在位，与诸首领共治。')),
            1786: CC(g('C', 'Supplied Penang; rent from the Company.', '供给槟榔屿；收公司租金。'), g('D', 'Beaten by the Company (1791); ceded land (1800).', '为公司所败（1791年）；割地（1800年）。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Succession disputes settled by Siam.', '继位之争由暹罗裁定。'))}
JOHR = {1528: CC(g('B', 'Johor Lama drew Muslim traders who avoided Portuguese Malacca.', '旧柔佛吸引避开葡属马六甲之穆斯林商人。'), g('C', 'Raided Malacca; sacked by Aceh (1564).', '袭扰马六甲；为亚齐所破（1564年）。'),
                 g('C', 'Carried on the Malacca court tradition.', '承袭马六甲宫廷传统。'), g('C', 'Malacca offices restored on the Johor river.', '于柔佛河畔恢复马六甲官制。')),
        1564: CC(g('C', 'Trade disrupted by the triangular war.', '三角战争扰乱贸易。'), g('C', 'Survived Portuguese and Acehnese sacks.', '历葡萄牙与亚齐数次攻破而存。'),
                 g('B', 'The Sejarah Melayu recompiled at the Johor court (1612).', '《马来纪年》于柔佛宫廷重编（1612年）。'), g('C', 'Moving capitals and divided courts.', '都城屡迁，宫廷分立。')),
        1623: CC(g('B', 'Regained the Straits trade after Malacca\'s fall (1641).', '马六甲陷落（1641年）后重获海峡贸易。'), g('B', 'Helped the Dutch take Malacca (1641).', '助荷兰取马六甲（1641年）。'),
                 g('C', 'Malay court culture continued.', '马来宫廷文化延续。'), g('C', 'Johor and Pahang under one sultan.', '柔佛与彭亨合于一苏丹。')),
        1673: CC(g('B', 'Riau grew into a leading entrepôt.', '廖内成为重要转口港。'), g('C', 'Won the Jambi war only with Bugis help.', '仅借武吉斯人之助赢得占碑战争。'),
                 g('C', 'Islamic learning at Riau.', '廖内之伊斯兰学术。'), g('D', 'Capital lost; an erratic sultan murdered.', '失都城；乖张之苏丹遇弑。')),
        1699: CC(g('C', 'Riau trade continued under strife.', '纷争中廖内贸易延续。'), g('D', 'Lost the throne to Raja Kecil (1718).', '王位为拉惹基吉所夺（1718年）。'),
                 g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A contested new house and a usurper.', '受争议之新王系与篡位者。')),
        1722: CC(g('B', 'Riau an entrepôt for Bugis spices, gambier and Chinese trade.', '廖内为武吉斯香料、甘蜜与华人贸易之转口港。'), g('B', 'Bugis fleets fought the Dutch to a standstill (1757).', '武吉斯舰队与荷兰人相持（1757年）。'),
                 g('B', 'Riau a centre of Islamic and Malay learning.', '廖内为伊斯兰与马来学术中心。'), g('C', 'Sultans reigning, Bugis viceroys ruling.', '苏丹在位，武吉斯副王主政。')),
        1784: CC(g('C', 'Trade at Riau under Dutch fief and Bugis rivalry.', '荷兰封地与武吉斯之争下之廖内贸易。'), g('C', 'Expelled the Dutch briefly with Ilanun help (1787).', '借伊拉农人一度逐荷兰人（1787年）。'),
                 g('C', 'Raja Ali Haji\'s circle began at Riau.', '拉惹阿里·哈只之文圈始于廖内。'), g('D', 'Breaking into Johor, Pahang and Riau-Lingga.', '分裂为柔佛、彭亨、廖内—林加。'))}
RAT[JOH] = {k: v for k, v in JOHR.items() if k in [int(next(x for x in d.t['phases'] if x['phase_id'] == s)['start']) for s in PH[JOH]]}
RAT[PAN] = {424: CC(g('C', 'An isthmus port trading with China and India.', '与中国、印度贸易之地峡港口。'), g('C', L + 'nothing recorded.', LZ + '无记载。'),
                    g('C', 'Brahmans and monasteries at court.', '朝中婆罗门与佛寺。'), g('C', 'A king with four ranks of officers.', '王下置四等官。'), tech=TECHP, soc=SOCP)}
RAT[LANG] = {495: CC(g('C', 'Aloeswood and camphor trade.', '沉香与龙脑贸易。'), g('C', L + 'an armed guard; no wars recorded.', LZ + '有兵卫；无战事记载。'),
                     g('C', 'Brick city with towers; Buddhist memorial of 515.', '有楼阁之砖城；515年佛教表文。'), g('C', L + 'a king and nobles in gold.', LZ + '王与贵臣饰金。'), tech=TECHP, soc=SOCP)}
RAT[CHI] = {591: CC(g('C', 'Gold, camphor and a fleet of thirty ships.', '黄金、龙脑与船三十艘。'), g('C', L + 'a guard of a hundred.', LZ + '卫士百余。'),
                    g('C', 'A court of brahmans and Buddhist imagery.', '婆罗门之宫廷与佛教图像。'), g('B', 'Councillors, a judge and town officials (Sui shu).', '执政、掌刑法与诸城官吏（《隋书》）。'), tech=TECHP, soc=SOCP)}
RAT[TAM] = {1001: CC(g('C', 'Aromatics trade with the Song.', '与宋之香料贸易。'), g('C', 'Allied with Srivijaya against the Cholas.', '与室利佛逝联合抗朱罗。'),
                     g('C', 'Vaishnava images of the peninsula.', '半岛之毗湿奴造像。'), g('C', L + 'a ruler sending envoys.', LZ + '遣使之君主。'), tech=TECHP, soc=SOCP),
            1025: CC(g('B', 'The finest aromatics overseas (Lingwai daida).', '海外香料之最（《岭外代答》）。'), g('C', L + 'no wars recorded.', LZ + '无战事记载。'),
                     g('B', 'Theravada centre with Sinhalese monks.', '有僧伽罗僧人之上座部中心。'), g('C', L + 'a Siva-king with kin.', LZ + '湿婆王与亲族。'), tech=TECHP, soc=SOCP),
            1247: CC(g('C', 'Trade disrupted by the wars.', '战争扰乱贸易。'), g('B', 'Invaded Sri Lanka and took Jaffna, then was defeated.', '侵锡兰，取贾夫纳，后战败。'),
                     g('B', 'The 1230 Sanskrit inscription and the Dharmaraja ideal.', '1230年梵文碑铭与法王理想。'), g('C', 'A king abroad; the line ended by c. 1272.', '王在海外；约1272年王系断绝。'), tech=TECHP, soc=SOCP)}
RAT[BUT] = {1001: PP(g('B', 'Gold mining and working; trade from Champa to Persia.', '采金与金工；贸易自占城至波斯。'), g('C', L + 'nothing recorded.', LZ + '无记载。'),
                     g('B', 'The Golden Tara, the ivory seal and gold regalia.', '金多罗像、象牙印与金质王器。'), g('C', L + 'a rajah sending embassies.', LZ + '遣使之拉惹。')),
            1521: PP(g('C', 'Gold trade into the Spanish period.', '黄金贸易延至西班牙时期。'), g('C', L + 'no resistance recorded.', LZ + '无抵抗记载。'),
                     g('C', L + 'superficial Islam, then Christianity.', LZ + '浅入之伊斯兰，后为基督教。'), g('C', 'Rajahs over the Caraga coast.', '拉惹统领卡拉加沿海。'))}
if SW['D5'] == 'b':
    del RAT[BUT][1521]
if MAI:
    RAT[MAI] = {971: PP(g('C', 'Barter trade with Chinese ships on credit.', '与中国船之赊账易货贸易。'), g('C', L + 'few pirates reached it.', LZ + '少有海盗至此。'),
                        g('C', L + 'metal images in the wilds.', LZ + '荒野中之金属造像。'), g('C', L + 'officials under white parasols.', LZ + '官吏用白伞。'))}

RSRC = {TON: 'enwiki', MAY: 'enwiki', CEB: 'enwiki;pigafetta', SIN: 'enwiki', MAL: 'enwiki;britannica_malacca;mingshi325_ws', PAH: 'enwiki', KED: 'enwiki;sharom1971',
        JOH: 'enwiki;jseas_dutch_singapore', PAN: 'enwiki;liangshu54_ws', LANG: 'enwiki;liangshu54_ws', CHI: 'enwiki;suishu82_ws', TAM: 'enwiki;songshi489_ws', BUT: 'enwiki;songshi489_ws'}
if MAI: RSRC[MAI] = 'enwiki;songshi186_ws'
for pid in ALL:
    ids = PH[pid]
    for sid in ids:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        gr = RAT[pid][int(ph['start'])]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
    assert len(ids) == len(RAT[pid]), (pid, len(ids), len(RAT[pid]))
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S133: switches', SW, 'new', NEW, 'phases', PH)
