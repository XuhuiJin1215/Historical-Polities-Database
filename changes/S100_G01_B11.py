"""S100 — S3-G01-B11: Joseon, Ryukyu with the Three Kingdoms of Okinawa (Chūzan, Hokuzan, Nanzan), the Rinpungpa and Tsangpa,
the Turpan and Yarkent khanates, Azuchi–Momoyama and Edo Japan, the Dzungar and Khoshut khanates, and the Ming–Qing transition
(Great Shun, Great Xi, Southern Ming, Tungning), 1355–1905.
PROPOSED 2026-11-09. Report notes/sessions/2026-11-09-S100-G01-B11.md. Template: changes/S99_G01_B10.py.

Polities (14 + 2 new): Joseon P00681, Ryukyu Kingdom P00710, Rinpungpa P00714, Turpan Khanate P00748, Yarkent Khanate P00770,
Tsangpa P00803, Japan (Azuchi–Momoyama) P00807, Edo Shogunate P00816, Kingdom of Tungning P00826, Dzungar Khanate P00828,
Khoshut Khanate P00835, Great Shun P00837, Great Xi P00838, Southern Ming P00839; new: Hokuzan and Nanzan (screening C137, C138);
Chūzan (C136) becomes the first part of the Ryukyu Kingdom under D1 a, or a new polity under D1 b.
Rubric anchor in this batch: #4 Joseon P00681-01 (keeps its ID and grades; dates 1392–1592 in docs/rating-rubric.md).

Switches (recommendation first; see the report for the tests):
  D1 Chūzan and the Ryukyu Kingdom:
      'a' one polity from c. 1355 (Satto's Chūzan): Shō Hashi's seizure of Chūzan (1406) is a rival house taking the existing kingdom
          (R2 internal) and the conquests of Hokuzan (1416) and Nanzan (1429) are expansion; the kings kept the title King of Chūzan
          (中山王) to 1879 (enwiki "Chūzan", "Sanzan period"). Nominal start 1314 (Tamagusuku, chronicles only).
    | 'b' Chūzan c. 1355–1429 a polity of its own, the Ryukyu Kingdom from the unification (1429; the legacy start).
  D2 End of the Ryukyu Kingdom:
      'a' 1609, I2 T1: after the Satsuma invasion the king swore fealty to the Shimazu and the Fifteen Injunctions (1611) forbade trade
          and diplomacy without Satsuma's consent (enwiki "Foreign relations of the Ryukyu Kingdom", "Shō Nei"; Britannica: the Shimazu
          conquered the islands and forced them to pay tribute to Satsuma). Its own king and government survived (dependency, never
          regained): nominal end 1879. Its territory counts to Japan (Edo) under §7b (T1).
    | 'b' 1872, the Ryukyu Domain (legacy end).   | 'c' 1879, the annexation as Okinawa Prefecture.
  D3 End of the Yarkent Khanate:
      'a' 1680, I2 T2/T3: Galdan's conquest (1678–1680); afterwards the Dzungars installed and removed khans and khojas and held them
          hostage at Ili (enwiki "Dzungar conquest of Altishahr", "List of khans of the Yarkent and Turpan khanates"). Nominal end 1705.
    | 'b' 1705 (legacy and enwiki infobox), the last Chagatayid khan.
  D4 Start of the Khoshut Khanate:
      'a' 1637, I1: Güshi Khan defeated Choghtu Khong Tayiji at Kokonor and ruled it with his own army, with the khan title from the
          5th Dalai Lama (1637); Tibet was added 1640–1642 (enwiki "Güshi Khan"; RUDN abstract: the campaign of 1637–1642).
    | 'b' 1642 (enwiki infobox): Güshi enthroned as King of Tibet at Shigatse.
  D5 Start of the Edo shogunate:
      'a' 1600, effective rule after Sekigahara, as Kamakura from 1185 and Muromachi from 1336 (Britannica: Ieyasu seized control of
          the shogunate in 1600; shogun 1603).     | 'b' 1603, the shogun title.
  D6 Start of the Kingdom of Tungning (the Zheng regime):
      'a' 1650, I1: Koxinga killed Zheng Lian and took Xiamen (Amoy) with its garrison, ruling it with his own army, fleet and trade
          revenue under the nominal Yongli court (Cheng 2012; Andrade 2011); Prince of Yanping 1655, Taiwan 1661–1662.
    | 'b' 1655, Prince of Yanping, with the six offices at Siming (Xiamen).   | 'c' 1661, the landing on Taiwan (legacy).

Run from the repo root:  python changes/S100_G01_B11.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S100_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')}
ONE = SW['D1'] == 'a'
RYU_END = {'a': 1609, 'b': 1872, 'c': 1879}[SW['D2']]
YAR_END = {'a': 1680, 'b': 1705}[SW['D3']]
KHO0 = {'a': 1637, 'b': 1642}[SW['D4']]
EDO0 = {'a': 1600, 'b': 1603}[SW['D5']]
TUN0 = {'a': 1650, 'b': 1655, 'c': 1661}[SW['D6']]
d = Data('.', session='S100')
W = 'enwiki'
JOS, RYU, RIN, TUR, YAR, TSA, AZU, EDO, TUN, DZU, KHO, SHUN, XI, SMING = (
    'P00681', 'P00710', 'P00714', 'P00748', 'P00770', 'P00803', 'P00807', 'P00816', 'P00826', 'P00828', 'P00835', 'P00837', 'P00838', 'P00839')
GORYEO, MURO, MING, QING, PHAG, MOGH, OIR, KD, EMPJ, NY = ('P00392', 'P00639', 'P00664', 'P00831', 'P00658', 'P00647', 'P00689', 'P00678',
                                                         'P01032', 'P00663')
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')

for args in [
        ('lee_yh2019', 'Lee Young-hoon, "Korea\'s economic history of 3000 years (33): the founding of the Joseon dynasty", Hankyung (2019): population 5.55 million in 1392 and 18.38 million in 1810',
         'https://sgsg.hankyung.com/article/2019111068551', '2026-11-09', 'Read through the search extract'),
        ('white1995', 'James W. White, The Demography of Sociopolitical Conflict in Japan, 1721–1846 (Japan Research Monograph 12, IEAS Berkeley, 1995): shogunate counts of commoners, 26,065,425 in 1721; national estimates for 1600 from 6 to 20 million',
         'https://ieas.directfrompublisher.com/node/158', '2026-11-09', 'Read through the publisher\'s excerpt'),
        ('saito2015', 'Osamu Saito and Masanori Takashima, "Population, urbanisation and farm output in early modern Japan, 1600–1874" (Hitotsubashi RCESR discussion paper DP15-3, 2015): 1600 set at 17 million against Hayami\'s 10–14 million; Kito (1996) benchmarks for 1721, 1804 and 1846',
         'https://risk.ier.hit-u.ac.jp/Japanese/pdf/dp15-3_rcesr.pdf', '2026-11-09', 'Read through the search extract'),
        ('cheng2012', 'Cheng Wei-chung, War, Trade and Piracy in the China Seas, 1622–1683 (PhD thesis, Leiden, 2012), ch. 10: in September 1650 Coxinga murdered Cheng Lien (Zheng Lian) and seized control of Amoy and its garrison',
         'https://scholarlypublications.universiteitleiden.nl/access/item%3A2960933/view', '2026-11-09', 'Read through the search extract (open access)'),
        ('andrade2011', 'Tonio Andrade, Lost Colony: The Untold Story of China\'s First Great Victory over the West (Princeton UP, 2011): Zheng Lian, the uncle whom Koxinga executed to take over Xiamen; the Zheng base at Xiamen and Jinmen',
         'https://press.princeton.edu/books/paperback/9780691159249/lost-colony', '2026-11-09', 'Read through a search extract of the front matter'),
        ('rudn_khoshut', '"Tibetan context in Khoshut–Qing relations: from equality to subordination" (RUDN University repository, record 12897): the campaign of Güshi Khan in 1637–1642 and the titles granted by the 5th Dalai Lama',
         'https://repository.rudn.ru/ru/records/article/record/12897', '2026-11-09', 'Read through the abstract')]:
    d.add_source(*args)

# ------------------------------------------------------------------ 0. new polities: Hokuzan, Nanzan (and Chūzan under D1 b)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NOMR = {'dur': 'D', 'area': 'D', 'pop': 'D', 'econ': 'C', 'mil': 'C', 'cult': 'C', 'tech': 'C', 'gov': 'C', 'soc': 'C'}
SANZAN = ('The Three Kingdoms (Sanzan) of Okinawa are known from the Ming Veritable Records, which name a king of Chūzan from 1372, of Sannan (Nanzan) from 1380 and of Sanhoku (Hokuzan) from 1383; Okinawa\'s own chronicles (Chūzan Seikan 1650, Chūzan Seifu) were written centuries later, and some historians doubt that the three were separate states (Ikuta: the King of Sannan was a puppet of Chūzan).',
          '冲绳三山之事见于《明实录》：中山王自1372年、山南王（南山）自1380年、山北王（北山）自1383年见于记载；冲绳本国史书（《中山世鉴》1650年、《中山世谱》）晚出数百年，部分史家怀疑三者是否为独立国家（生田滋：山南王为中山之傀儡）。')
HOK = d.add_polity(fields={'name_en': 'Hokuzan', 'name_zh': '北山', 'region_id': 'reg.east_asia', 'present_day_codes': 'JPN', 'founder_en': 'Haniji',
                           'founder_zh': '怕尼芝', 'evidence_tier': 'A', 'enwiki': 'Hokuzan',
                           'note_en': 'The northern of the Three Kingdoms of Okinawa (Sanhoku), centred on Nakijin; added in S100 (screening C137)',
                           'note_zh': '冲绳三山之北者（山北），以今归仁为中心；S100新增（筛选C137）'},
                   spans=[{'start': 1383, 'end': 1416, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki',
                           'note_en': 'From the first tribute mission of Haniji, King of Sanhoku, recorded by the Ming (1383; first attested ruler, I4 v1.16). Traditional (nominal) start: 1314 (the founding in the chronicles, with Haniji from 1322). Ends 1416, when Shō Hashi of Chūzan took Nakijin after three of Hananchi\'s lords defected; the Ming record the last mission in 1416 (some accounts date the conquest 1419 or 1422). ' + SANZAN[0] + ' Evidence tier A (I4 v1.24): Ming records throughout the span.' + WO[0],
                           'note_zh': '自明朝所记山北王怕尼芝首次朝贡（1383年；最早见于记载之君主，I4 v1.16）起。传统（名义）起始：1314年（史书所载立国；怕尼芝1322年即位）。1416年攀安知麾下三按司倒戈、中山尚巴志攻取今归仁而止；明朝所记最后一次朝贡在1416年（或作1419、1422年征服）。' + SANZAN[1] + '证据等级A（I4 v1.24）：全期有明朝记载。' + WO[1]}],
                   phases=[P(1383, 1416, 'Kings of Sanhoku', '山北王时期', 'The whole polity (§1a Ph5). The kings Haniji, Min and Hananchi at Nakijin, their tribute missions to the Ming (1383–1416), the conquest of the Amami islands in the chronicles and the fall of Nakijin to Chūzan (1416).',
                                     '政权全期（§1a Ph5）。今归仁之怕尼芝、珉、攀安知诸王，对明朝贡（1383—1416年），史书所载经略奄美诸岛，终于今归仁陷于中山（1416年）。')],
                   ratings=NOMR, source='enwiki', reason_en='S86 C137: Hokuzan, one of the Three Kingdoms of Okinawa with its own kings in the Ming records (S100)')
NAN = d.add_polity(fields={'name_en': 'Nanzan', 'name_zh': '南山', 'region_id': 'reg.east_asia', 'present_day_codes': 'JPN', 'founder_en': 'Shōsatto',
                           'founder_zh': '承察度', 'evidence_tier': 'A', 'enwiki': 'Nanzan',
                           'note_en': 'The southern of the Three Kingdoms of Okinawa (Sannan), centred on Ōzato; added in S100 (screening C138)',
                           'note_zh': '冲绳三山之南者（山南），以大里为中心；S100新增（筛选C138）'},
                   spans=[{'start': 1380, 'end': 1429, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki',
                           'note_en': 'From the first tribute mission of Shōsatto, King of Sannan, recorded by the Ming (1380; first attested ruler, I4 v1.16). Traditional (nominal) start: 1314 (the founding by the lord of Ōzato in the chronicles). Shōsatto\'s missions ran to 1396; Ōōso reported his death and was recognised in 1404; Ōōso was murdered by Tafuchi (1413), and Taromai sent missions from 1416 to 1429. Ends 1429, when Shō Hashi took the Nanzan castle during a succession dispute. Wada suggests that Ōōso and Taromai were already Shō Hashi\'s puppets (enwiki "King of Sannan"). ' + SANZAN[0] + ' Evidence tier A (I4 v1.24): Ming records throughout the span.' + WO[0],
                           'note_zh': '自明朝所记山南王承察度首次朝贡（1380年；最早见于记载之君主，I4 v1.16）起。传统（名义）起始：1314年（史书所载大里按司立国）。承察度遣使至1396年；汪应祖报其卒、1404年受封；1413年汪应祖为达勃期所杀，他鲁每1416—1429年遣使。1429年尚巴志乘继承之争取南山城而止。和田久德以汪应祖、他鲁每已为尚巴志之傀儡（英文维基“山南王”条）。' + SANZAN[1] + '证据等级A（I4 v1.24）：全期有明朝记载。' + WO[1]}],
                   phases=[P(1380, 1429, 'Kings of Sannan', '山南王时期', 'The whole polity (§1a Ph5). The Ōzato kings Shōsatto, Ōōso and Taromai, their tribute missions to the Ming (1380–1429), the rival missions of the king\'s uncle Oueishi, Tafuchi\'s murder of Ōōso (1413) and the conquest by Shō Hashi (1429).',
                                     '政权全期（§1a Ph5）。大里之承察度、汪应祖、他鲁每诸王，对明朝贡（1380—1429年），王叔汪英紫另遣使者，达勃期弑汪应祖（1413年），终为尚巴志所灭（1429年）。')],
                   ratings=NOMR, source='enwiki', reason_en='S86 C138: Nanzan, one of the Three Kingdoms of Okinawa with its own kings in the Ming records (S100)')
CHU_HEAD = ('From Satto\'s rule at Urasoe (c. 1355; enwiki "Satto": reigned c. 1355–c. 1397, the chronicles give 1350), the first ruler attested in contemporary records: he received the Ming envoy and sent tribute in 1372 (I4 v1.16). Traditional (nominal) start: 1314 (Tamagusuku of the Eiso line, from whose reign the chronicles date the split into three kingdoms). Shunten (1187) and Eiso (1260) are legendary (screening C135). ',
            '自察度据浦添（约1355年；英文维基“察度”条：约1355—约1397年在位，史书作1350年）起，为最早见于同时代记载之君主：1372年迎明使、遣使入贡（I4 v1.16）。传统（名义）起始：1314年（英祖王统之玉城王，史书自其世起言三山分立）。舜天（1187年）、英祖（1260年）属传说（筛选C135）。')
if ONE:
    CHU = RYU
else:
    CHU = d.add_polity(fields={'name_en': 'Chūzan', 'name_zh': '中山', 'region_id': 'reg.east_asia', 'present_day_codes': 'JPN', 'founder_en': 'Satto',
                               'founder_zh': '察度', 'evidence_tier': 'A', 'enwiki': 'Chūzan',
                               'note_en': 'The central of the Three Kingdoms of Okinawa, centred on Urasoe and then Shuri; added in S100 (screening C136, D1 b)',
                               'note_zh': '冲绳三山之中者，以浦添、后以首里为中心；S100新增（筛选C136，D1 b）'},
                       spans=[{'start': 1355, 'end': 1429, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki',
                               'note_en': CHU_HEAD[0] + 'Shō Hashi overthrew Bunei (1406) and made his father Shishō king; he conquered Hokuzan (1416) and Nanzan (1429). Ends with the unification (1429), from which the Ryukyu Kingdom (P00710) is counted (S100 D1 b). ' + SANZAN[0] + ' Evidence tier A (I4 v1.24).' + WO[0],
                               'note_zh': CHU_HEAD[1] + '尚巴志推翻武宁（1406年），立其父思绍为王；灭北山（1416年）、南山（1429年）。以统一（1429年）为终，琉球国（P00710）自此起算（S100 D1 b）。' + SANZAN[1] + '证据等级A（I4 v1.24）。' + WO[1]}],
                       phases=[P(1355, 1406, 'Satto and Bunei', '察度与武宁时期', 'From Satto\'s rule at Urasoe (c. 1355): the first tribute to the Ming (1372), Naha as the port of the Okinawan trade and the Chinese settlement of Kume, until Shō Hashi overthrew Bunei (1406).',
                                         '自察度据浦添（约1355年）起：首次入贡明朝（1372年），那霸成为冲绳贸易之港，久米村华人聚居，至尚巴志推翻武宁（1406年）止。'),
                               P(1406, 1429, 'Shishō and Shō Hashi', '思绍与尚巴志时期', 'From Shō Hashi\'s seizure of Chūzan (1406): his father Shishō as king, the move to Shuri, the conquest of Hokuzan (1416) and Shō Hashi\'s own reign (1422), until the conquest of Nanzan (1429).',
                                         '自尚巴志夺取中山（1406年）起：其父思绍为王，移治首里，灭北山（1416年），尚巴志即位（1422年），至灭南山（1429年）止。')],
                       ratings=NOMR, source='enwiki', reason_en='S86 C136: Chūzan before the unification of Okinawa, a polity of its own (S100 D1 b)')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(JOS, 'Joseon'), (RYU, 'Ryukyu Kingdom'), (RIN, 'Rinpungpa'), (TUR, 'Turpan Khanate'), (YAR, 'Yarkent Khanate'), (TSA, 'Tsangpa'),
               (AZU, 'Azuchi–Momoyama period'), (EDO, 'Tokugawa shogunate'), (TUN, 'Kingdom of Tungning'), (DZU, 'Dzungar Khanate'),
               (KHO, 'Khoshut Khanate'), (SHUN, 'Shun dynasty'), (XI, 'Xi dynasty'), (SMING, 'Southern Ming')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(TUN, founder_en='Zheng Chenggong', founder_zh='郑成功', source='enwiki;britannica',
             note_en='Founder corrected from Zheng Zhilong (Koxinga\'s father, who surrendered to the Qing in 1646) to Zheng Chenggong (S100).',
             note_zh='创建者由郑芝龙（郑成功之父，1646年降清）改为郑成功（S100）。')
if ONE:
    d.set_polity(RYU, founder_en='Satto', founder_zh='察度', source='enwiki',
                 note_en='From S100 (D1 a) the polity begins with Satto\'s Chūzan (c. 1355): Shō Hashi\'s unification of Okinawa (1429) is a phase.',
                 note_zh='S100（D1 a）起本政权始于察度之中山（约1355年）：尚巴志统一冲绳（1429年）为阶段分界。')
NAMES = [
    (JOS, 'alternative', 'Great Joseon', '大朝鲜国', 1392, 1897, 'Daejoseonguk, the state\'s name in royal seals and state letters ("Joseon" alone in the legacy row)', '御宝与国书所用国号（旧数据仅作“朝鲜”）'),
    (JOS, 'alternative', 'Chosŏn', '朝鲜', '', '', 'McCune–Reischauer spelling, used in much scholarship', '马科恩－赖肖尔式拼写，学术著作多用'),
    (HOK, 'alternative', 'Sanhoku', '山北', '', '', 'The name in the Ming records and in Okinawa until the 18th century (King of Sanhoku, 山北王)', '明朝记载及18世纪以前冲绳所用名称（山北王）'),
    (NAN, 'alternative', 'Sannan', '山南', '', '', 'The name in the Ming records (King of Sannan, 山南王)', '明朝记载所用名称（山南王）'),
    (RIN, 'alternative', 'Rinpung', '仁蚌', '', '', 'After the family\'s seat at Rinpung in Rong', '以其家族驻地绒地仁蚌为名'),
    (TSA, 'alternative', 'Gtsang dynasty', '藏巴王朝', '', '', 'Britannica\'s name; the kings were known as Tsang Desi or Tsangpa Gyalpo', '大英百科所用名称；其王称藏巴第悉或藏巴汗'),
    (TUR, 'alternative', 'Eastern Moghulistan', '东蒙兀儿斯坦', '', '', 'Name used in enwiki and by Cliopatria', '英文维基与Cliopatria所用名称'),
    (TUR, 'alternative', 'Uyghurstan', '畏兀儿斯坦', '', '', 'Name in the Tarikh-i Rashidi and other Persian sources', '《拉失德史》等波斯文史料所用名称'),
    (YAR, 'alternative', 'Saidiya Khanate', '赛义德汗国', '', '', 'After the founder Sultan Said Khan (Yarkand Saidiya Khanligi)', '以创建者速檀赛德汗为名'),
    (YAR, 'alternative', 'Kashgar Khanate', '喀什噶尔汗国', '', '', 'Name used in older works', '旧著所用名称'),
    (AZU, 'alternative', 'Shokuhō regime', '织丰政权', '', '', 'Japanese historians\' name for the regimes of Oda Nobunaga and Toyotomi Hideyoshi', '日本史学对织田信长与丰臣秀吉政权之称'),
    (EDO, 'alternative', 'Tokugawa shogunate', '德川幕府', '', '', 'Name used in enwiki, after the ruling house', '英文维基所用名称，以将军家族为名'),
    (DZU, 'alternative', 'Zunghar Khanate', '准噶尔汗国', '', '', 'Variant spelling', '异拼'),
    (KHO, 'alternative', 'Ganden Phodrang', '甘丹颇章', 1642, 1717, 'The Dalai Lama\'s government at Lhasa, under the protection of the Khoshut khans as kings of Tibet', '拉萨达赖喇嘛之政府，由身为西藏之王的和硕特汗护持'),
    (SHUN, 'official', 'Great Shun', '大顺', 1644, 1646, 'Proclaimed at Xi\'an on 8 February 1644, era Yongchang; Li Zicheng had been King of Xinshun (新顺王) at Xiangyang since 1643', '1644年2月8日于西安建国，年号永昌；李自成1643年起于襄阳称新顺王'),
    (XI, 'official', 'Great Xi', '大西', '', '', 'Zhang Xianzhong\'s state: King of the West at Wuchang (1643), emperor at Chengdu (Xijing) with the era Dashun (1644)', '张献忠之国：1643年于武昌称西王，1644年于成都（西京）称帝，年号大顺'),
    (SMING, 'alternative', 'Nan Ming', '南明', '', '', 'Britannica\'s name; the regimes called themselves Great Ming', '大英百科所用名称；诸政权自称大明'),
    (SMING, 'official', 'Great Ming', '大明', '', '', 'The name kept by the Hongguang, Longwu and Yongli courts', '弘光、隆武、永历诸朝廷沿用之国号'),
    (TUN, 'official', 'Dongdu', '东都', 1661, 1664, 'Koxinga\'s name for Taiwan as the Ming "Eastern Capital" (Mingjing Dongdu); renamed Dongning by Zheng Jing (1664)', '郑成功以台湾为明之“东都”（明京东都）；1664年郑经改称东宁'),
    (TUN, 'alternative', 'Yanping Kingdom', '延平王国', '', '', 'After Koxinga\'s title Prince of Yanping (1655)', '以郑成功之延平郡王封号为名')]
if ONE:
    NAMES += [(RYU, 'official', 'Chūzan', '中山', 1355, 1429, 'The kingdom of Satto and the First Shō before the unification; the Ming invested its kings as King of Chūzan of the State of Ryukyu (琉球国中山王), a title kept to 1879', '察度王统与第一尚氏统一前之王国；明朝册封其王为“琉球国中山王”，此称号沿用至1879年'),
              (RYU, 'official', 'Ryukyu', '琉球国', 1429, RYU_END, 'The unified kingdom (Ryūkyū-koku), its kings still styled King of Chūzan', '统一后之王国（琉球国），其王仍称中山王')]
else:
    NAMES += [(CHU, 'official', 'Chūzan', '中山', '', '', 'The Ming invested its kings as King of Chūzan of the State of Ryukyu (琉球国中山王)', '明朝册封其王为“琉球国中山王”'),
              (RYU, 'official', 'Ryukyu', '琉球国', '', '', 'The unified kingdom (Ryūkyū-koku), its kings still styled King of Chūzan', '统一后之王国（琉球国），其王仍称中山王')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans
d.set_span(JOS, 1, source='enwiki;britannica', note_en='From Yi Seonggye\'s accession at Gaegyeong (5 August 1392), after he deposed King Gongyang of Goryeo; the name Joseon from 1393 and Hanseong (Seoul) the capital from 1394. A tributary of the Ming (investiture from 1401) and, after the Manchu invasion of 1636–1637, of the Qing, until the Treaty of Shimonoseki (1895): nominal suzerainty that left Joseon its own army, revenue, succession and diplomacy with Japan (I1; Qing intervention 1882–1894 noted, not counted as T2). Gojong proclaimed the Korean Empire on 13 October 1897 (era Gwangmu); the fundamental law (Daehan Gukje) followed on 17 August 1899, so the elevation is a change of title and name, not a new polity (v1.19, S60 D2). Ends with the Japan–Korea Treaty of 17 November 1905, which made Korea a Japanese protectorate (I2 T1). Nominal end: 1910 (annexation by Japan, 29 August 1910). ' + T_A[0],
           note_zh='自李成桂废高丽恭让王、于开京即位（1392年8月5日）起；1393年定国号朝鲜，1394年起都汉城（今首尔）。为明朝（1401年起受册封）及1636—1637年丙子胡乱后清朝之朝贡国，至《马关条约》（1895年）止：名义宗主，朝鲜自有军队、财政、继承与对日外交（I1；1882—1894年清朝干预载于此，不计为T2）。高宗于1897年10月13日宣布大韩帝国（年号光武）；根本法《大韩国国制》迟至1899年8月17日颁布，故称帝仅为改君号与国号，不另立政体（v1.19，S60 D2）。1905年11月17日《乙巳条约》使韩国成为日本保护国而止（I2 T1）。名义终结：1910年（1910年8月29日被日本吞并）。' + T_A[1])
RYU_TAIL = {
    1609: ('Ends 1609 (S100 D2 a, I2 T1): the Shimazu of Satsuma invaded with the shogun\'s leave, took King Shō Nei to Kagoshima and annexed the Amami islands; in the Fifteen Injunctions (1611) the king swore fealty and accepted that no trade or diplomacy would take place without Satsuma\'s consent, while the tribute to China continued under Satsuma\'s control (enwiki "Foreign relations of the Ryukyu Kingdom", "Shō Nei"; Britannica: the Shimazu forced the islands to pay tribute to Satsuma). The royal house and government at Shuri continued under Satsuma until the Ryukyu Domain (1872); the territory counts to Japan from 1609 (§7b, T1). Nominal end: 1879 (annexation as Okinawa Prefecture, 27 March 1879). ',
           '1609年止（S100 D2 a，I2 T1）：萨摩岛津氏经将军许可入侵，掳尚宁王至鹿儿岛，割取奄美诸岛；1611年《掟十五条》中国王宣誓效忠，承认非经萨摩许可不得贸易与通交，对华朝贡在萨摩控制下延续（英文维基“琉球国对外关系”“尚宁”条；大英百科：岛津氏迫使诸岛向萨摩纳贡）。首里王室与政府在萨摩治下延续至琉球藩（1872年）；1609年起其地计入日本（§7b，T1）。名义终结：1879年（改置冲绳县，1879年3月27日）。'),
    1872: ('A vassal of the Shimazu of Satsuma after the invasion of 1609 and the Fifteen Injunctions (1611), which bound its trade and diplomacy to Satsuma\'s consent, while it kept its own king and government and the tribute to China (S100 D2 b keeps the polity to 1872). Ends when Japan made the kingdom the Ryukyu Domain (14 September 1872) and Shō Tai a domain king of the Japanese peerage. Nominal end: 1879 (annexation as Okinawa Prefecture, 27 March 1879). ',
           '1609年萨摩入侵、1611年《掟十五条》后为岛津氏之附庸，贸易与通交须经萨摩许可，然自有国王与政府并继续朝贡中国（S100 D2 b存续至1872年）。日本改王国为琉球藩（1872年9月14日）、以尚泰为藩王列华族而止。名义终结：1879年（1879年3月27日改置冲绳县）。'),
    1879: ('A vassal of the Shimazu of Satsuma after the invasion of 1609 and the Fifteen Injunctions (1611), while it kept its own king and government and the tribute to China; the Ryukyu Domain from 1872 (S100 D2 c). Ends with the annexation as Okinawa Prefecture and Shō Tai\'s removal to Tokyo (27 March 1879). ',
           '1609年萨摩入侵、1611年《掟十五条》后为岛津氏之附庸，然自有国王与政府并继续朝贡中国；1872年起为琉球藩（S100 D2 c）。以改置冲绳县、尚泰被迁往东京（1879年3月27日）为终。')}[RYU_END]
if ONE:
    RYU_HEAD = (CHU_HEAD[0] + 'Shō Hashi overthrew Bunei (1406) and made his father Shishō king, a rival house taking the existing kingdom (R2 internal); he conquered Hokuzan (1416) and Nanzan (1429), and the kings kept the title King of Chūzan, so the unification is a phase (S100 D1 a). ',
                CHU_HEAD[1] + '尚巴志推翻武宁（1406年）、立其父思绍为王，属他族夺取既有王国（R2内部更替）；其灭北山（1416年）、南山（1429年），诸王仍称中山王，故统一为阶段分界（S100 D1 a）。')
else:
    RYU_HEAD = ('From the unification of Okinawa (1429), when Shō Hashi of Chūzan (P0xxxx, S100 D1 b) took Nanzan; the kings kept the title King of Chūzan of the State of Ryukyu. Shō En\'s seizure of the throne (1469) began the Second Shō dynasty (R2 internal). ',
                '自统一冲绳（1429年）中山尚巴志取南山起（S100 D1 b）；诸王仍称琉球国中山王。尚圆夺位（1469年）开第二尚氏（R2内部更替）。')
    RYU_HEAD = (RYU_HEAD[0].replace('P0xxxx', CHU), RYU_HEAD[1])
d.set_span(RYU, 1, start=1355 if ONE else 1429, start_precision='circa' if ONE else '', end=RYU_END, certainty='probable' if (ONE or RYU_END == 1609) else '',
           source='enwiki;britannica', drop_phases=True,
           note_en=RYU_HEAD[0] + RYU_TAIL[0] + 'Evidence tier A (I4 v1.24): Ming records from 1372.',
           note_zh=RYU_HEAD[1] + RYU_TAIL[1] + '证据等级A（I4 v1.24）：1372年起有明朝记载。')
d.set_span(RIN, 1, source='enwiki;britannica', certainty='probable',
           note_en='From Norzang\'s seizure of Samdrubtse (Shigatse) in Tsang (1435), in a feud within the Phagmodrupa house: the Rinpung lords ruled Tsang with their own army and dzong governors while nominally serving the Phagmodrupa gongma (I1; the Phagmodrupa is a feudal monarchy from 1435, S99). At its height under Donyo Dorje (c. 1479–1512) the family held Lhasa (1498–1517) and suzerainty over Guge. Ends 1565, when its retainer Karma Tseten, governor of Samdrubtse, defeated Ngawang Jigme Drakpa in a surprise attack and founded the Tsangpa (P00803); the family kept its home district of Rong (Britannica: the Gtsang kings overthrew the Rin-spung rulers in about 1565). ' + T_A[0],
           note_zh='自诺布桑波于帕竹家族内讧中夺取后藏桑珠孜（日喀则）（1435年）起：仁蚌领主以自有军队与宗本统治后藏，名义上奉帕竹贡玛（I1；帕竹自1435年为封建君主制，S99）。顿月多吉时（约1479—1512年）极盛，据拉萨（1498—1517年）并宗主古格。1565年其家臣、桑珠孜宗本辛厦巴·才旦多吉突袭击败阿旺晋美扎巴、建藏巴政权（P00803）而止；仁蚌家族保有绒地老家（大英百科：约1565年藏巴诸王推翻仁蚌统治者）。' + T_A[1])
d.set_span(TSA, 1, source='enwiki;britannica',
           note_en='From Karma Tseten\'s defeat of the Rinpungpa (1565), the last Tibetan royal house to rule in its own name; the kings conquered Ü (1618) and ruled most of Central Tibet as patrons of the Karma Kagyu. Ends with Güshi Khan\'s capture of Shigatse (March 1642) and the imprisonment of Karma Tenkyong (Britannica: in 1642 the last Gtsang monarch was dethroned). ' + T_A[0],
           note_zh='自辛厦巴·才旦多吉击败仁蚌巴（1565年）起，为最后一个以己名统治之西藏王室；其王征服前藏（1618年），以噶玛噶举施主之身统治卫藏大部。以固始汗攻陷日喀则（1642年3月）、囚禁噶玛丹迥旺波为终（大英百科：1642年末代藏巴王被废）。' + T_A[1])
d.set_span(TUR, 1, source='enwiki',
           note_en='From the death of Yunus Khan (1487), when his son Ahmad Alaq took the eastern part of Moghulistan with Turpan as his seat (Moghulistan P00647 ends 1487, S99). Mansur Khan (1503–1543) conquered Kara Del (Hami, 1513) and fought the Ming; his brother Sultan Said founded the Yarkent Khanate (1514), and peace between them followed in 1516. Ends 1570, when an army of the Yarkent Khanate under Abduraim Sultan took Turpan and captured Muhammad Khan ibn Mansur; khans of Turpan later sent embassies to Beijing (1647, 1657) under Yarkent. Nominal end: c. 1660 (enwiki\'s "1487–1660?": the later khans of Turpan ruled under Yarkent). ' + T_A[0] + WO[0],
           note_zh='自羽奴思汗卒（1487年）、其子阿黑麻据东察合台东部、以吐鲁番为治所起（东察合台P00647止于1487年，S99）。满速儿汗（1503—1543年）灭哈密国（1513年），与明交战；其弟速檀赛德建叶尔羌汗国（1514年），1516年两国议和。1570年叶尔羌汗国阿不都拉因速檀率军攻取吐鲁番、俘马黑麻汗而止；其后吐鲁番诸汗在叶尔羌之下曾遣使北京（1647、1657年）。名义终结：约1660年（英文维基作“1487—1660?”：后期吐鲁番诸汗在叶尔羌之下）。' + T_A[1] + WO[1])
YAR_TAIL = {1680: ('Ends 1680 (S100 D3 a, I2 T2/T3): Galdan of the Dzungars, invited by Afaq Khoja, conquered Hami, Turpan and the Tarim cities (1678–1680) and captured Ismail Khan; afterwards the Dzungars installed and removed the khans and khojas, held them hostage at Ili and took tribute (Abd ar-Rashid II 1680–1682, Muhammad Imin 1682–1692, Akbash 1695–1705). Nominal end: 1705 (the last Chagatayid khan; enwiki infobox 1514–1705). (Britannica on the conquest: Galdan occupied all of East Turkistan, subduing the Muslim population). ',
                   '1680年止（S100 D3 a，I2 T2/T3）：准噶尔噶尔丹应阿帕克和卓之邀，攻取哈密、吐鲁番与塔里木诸城（1678—1680年），俘伊思玛业勒汗；其后准噶尔废立诸汗与和卓、质之于伊犁并收贡赋（阿卜都里什特二世1680—1682年、马哈麻特·额敏1682—1692年、阿克巴什1695—1705年）。名义终结：1705年（末代察合台系汗；英文维基信息框1514—1705年）。（大英百科论其征服：噶尔丹占领全部东突厥斯坦，征服穆斯林居民）。'),
            1705: ('Galdan of the Dzungars conquered the khanate (1678–1680) and installed its khans, who ruled as Dzungar vassals (S100 D3 b keeps the polity to 1705). Ends 1705 with the last Chagatayid khan, Muhammad Mumin (Akbash Khan); the khojas then ruled the Tarim cities under the Dzungars (enwiki infobox 1514–1705). ',
                   '准噶尔噶尔丹征服汗国（1678—1680年）并扶立诸汗，为准噶尔之附庸（S100 D3 b存续至1705年）。1705年末代察合台系汗马哈麻特·木明（阿克巴什汗）败亡而止；此后诸和卓在准噶尔治下统治塔里木诸城（英文维基信息框1514—1705年）。')}[YAR_END]
d.set_span(YAR, 1, end=YAR_END, source='enwiki;britannica', certainty='probable' if YAR_END == 1680 else '', drop_phases=True,
           note_en='From Sultan Said Khan\'s conquest of Kashgar and Yarkand from the Dughlat Mirza Abu Bakr (1514), with Yarkand as the capital; the khans took Turpan (1570) and ruled the Tarim Basin until the struggles of the Aq Taghliq and Qara Taghliq khojas. ' + YAR_TAIL[0] + T_A[0] + WO[0],
           note_zh='自速檀赛德汗自朵豁剌惕部米儿咱·阿巴·癿乞儿手中夺取喀什噶尔与叶尔羌（1514年）、以叶尔羌为都起；诸汗取吐鲁番（1570年），统治塔里木盆地，至白山派与黑山派和卓相争。' + YAR_TAIL[1] + T_A[1] + WO[1])
AZU_END = EDO0
d.set_span(AZU, 1, end=AZU_END, source='enwiki;britannica', drop_phases=True,
           note_en='From Oda Nobunaga\'s expulsion of the shogun Ashikaga Yoshiaki from Kyoto (1573), when the Muromachi shogunate ends; Nobunaga, and after his death at Honnō-ji (1582) Toyotomi Hideyoshi, ruled in the emperor\'s name without the shogun title and unified Japan (1590). Dual rule (Appendix B): the emperor\'s court beside the hegemon\'s government. ' + ('Ends with Tokugawa Ieyasu\'s victory at Sekigahara (21 October 1600), from which the Edo shogunate is counted (S100 D5 a). Nominal end: 1615 (Toyotomi Hideyori held Osaka Castle until the siege of Osaka). ' if EDO0 == 1600 else 'Ends with Tokugawa Ieyasu\'s appointment as shogun (1603; S100 D5 b); Sekigahara (1600) gave him effective power. Nominal end: 1615 (Toyotomi Hideyori held Osaka Castle until the siege of Osaka). ') + 'Nominal start: 1568 (Nobunaga entered Kyoto and installed Ashikaga Yoshiaki as shogun). Britannica dates the period from 1568 or 1573 to 1600, 1603 or 1615. ' + T_A[0],
           note_zh='自织田信长将将军足利义昭逐出京都（1573年）、室町幕府终结起；信长及其死于本能寺（1582年）后之丰臣秀吉以天皇名义执政而不称将军，统一日本（1590年）。二元统治（附录B）：天皇朝廷与霸主政权并存。' + ('以德川家康关原之战获胜（1600年10月21日）为终，江户幕府自此起算（S100 D5 a）。名义终结：1615年（丰臣秀赖据大阪城至大阪之役）。' if EDO0 == 1600 else '以德川家康受封将军（1603年；S100 D5 b）为终；关原之战（1600年）使其掌握实权。名义终结：1615年（丰臣秀赖据大阪城至大阪之役）。') + '名义起始：1568年（信长入京，拥立足利义昭为将军）。大英百科以1568或1573年至1600、1603或1615年为此时期。' + T_A[1])
d.set_span(EDO, 1, start=EDO0, source='enwiki;britannica',
           note_en=('From Tokugawa Ieyasu\'s victory at Sekigahara (21 October 1600), which made him master of Japan; shogun from 1603 (S100 D5 a, as Kamakura from 1185 and Muromachi from 1336; Britannica: Ieyasu seized control of the shogunate in 1600). The Toyotomi were destroyed at Osaka (1615). ' if EDO0 == 1600 else 'From Tokugawa Ieyasu\'s appointment as shogun (1603; S100 D5 b); Nominal start: 1600 (victory at Sekigahara). ') + 'Dual rule (Appendix B): the emperor\'s court at Kyoto beside the shogun\'s government at Edo, over some 260 domains (han). Ends when Tokugawa Yoshinobu returned power to the emperor (9 November 1867) and the court proclaimed the restoration of imperial rule (3 January 1868), followed by the Boshin War; the Empire of Japan (P01032) follows. ' + T_A[0],
           note_zh=('自德川家康关原之战获胜（1600年10月21日）、成为日本之主起；1603年任将军（S100 D5 a，同镰仓自1185年、室町自1336年起算；大英百科：家康于1600年夺取幕府之权）。丰臣氏于大阪之役（1615年）覆灭。' if EDO0 == 1600 else '自德川家康受封将军（1603年；S100 D5 b）起；名义起始：1600年（关原之战获胜）。') + '二元统治（附录B）：京都天皇朝廷与江户将军政权并存，统辖约260藩。以德川庆喜大政奉还（1867年11月9日）、朝廷宣布王政复古（1868年1月3日）及其后戊辰战争为终；其后为日本帝国（P01032）。' + T_A[1])
TUN_HEAD = {1650: ('From Koxinga\'s seizure of Xiamen (Amoy) in September 1650, when he killed his cousin Zheng Lian and took over the island, its garrison and the Zheng trade (Cheng 2012; Andrade 2011): from then on he ruled Xiamen and Jinmen with his own army, fleet and revenue, negotiated with the Qing (1653–1654) and the Dutch on his own account, and only nominally served the distant Yongli court of the Southern Ming (P00839), which made him Prince of Yanping (1655) and let him set up six offices at Siming (Xiamen) (I1, as S97 D1 a and S99 D1 a; S100 D6 a). After the failed attack on Nanjing (1659) he took Taiwan from the Dutch (landing April 1661, Fort Zeelandia surrendered February 1662). ',
                   '自1650年9月郑成功杀其族兄郑联、夺取厦门及其驻军与郑氏贸易起（Cheng 2012；Andrade 2011）：此后以自有军队、水师与财源统治厦门、金门，自行与清朝（1653—1654年）及荷兰交涉，仅名义上奉远在西南之南明永历朝廷（P00839）；永历封其为延平王（1655年），许其于思明州（厦门）设六官（I1，同S97 D1 a、S99 D1 a；S100 D6 a）。南京之役（1659年）失败后自荷兰人手中取台湾（1661年4月登陆，1662年2月热兰遮城投降）。'),
            1655: ('From Koxinga\'s investiture as Prince of Yanping by the Yongli Emperor (1655) and the six offices he set up at Siming (Xiamen) (S100 D6 b); Nominal start: 1650 (Koxinga\'s seizure of Xiamen). After the failed attack on Nanjing (1659) he took Taiwan from the Dutch (1661–1662). ',
                   '自永历帝封郑成功为延平王（1655年）、郑氏于思明州（厦门）设六官起（S100 D6 b）；名义起始：1650年（郑成功夺取厦门）。南京之役（1659年）失败后自荷兰人手中取台湾（1661—1662年）。'),
            1661: ('From Koxinga\'s landing on Taiwan (April 1661) and the surrender of Fort Zeelandia (February 1662) (S100 D6 c); Nominal start: 1650 (Koxinga\'s seizure of Xiamen). ',
                   '自郑成功登陆台湾（1661年4月）、热兰遮城投降（1662年2月）起（S100 D6 c）；名义起始：1650年（郑成功夺取厦门）。')}[TUN0]
d.set_span(TUN, 1, start=TUN0, certainty='probable' if TUN0 != 1661 else '', source='enwiki;britannica;cheng2012;andrade2011' if TUN0 == 1650 else 'enwiki;britannica',
           note_en=TUN_HEAD[0] + 'Zheng Jing used the Yongli era after the emperor\'s death (1662), renamed Dongdu as Dongning (1664) and fought on the mainland during the Revolt of the Three Feudatories (1674–1680). Ends when Zheng Keshuang surrendered to the Qing after the battle of Penghu (1683; Britannica: Kangxi ordered his troops across the strait and the Zheng surrendered). ' + T_A[0],
           note_zh=TUN_HEAD[1] + '郑经于永历帝死后（1662年）仍奉永历年号，1664年改东都为东宁，三藩之乱时（1674—1680年）出兵大陆。以澎湖之战后郑克塽降清（1683年）为终（大英百科：康熙命军渡海，郑氏投降）。' + T_A[1])
d.set_span(DZU, 1, source='enwiki;britannica',
           note_en='From the succession of Erdeni Batur to his father Khara Khula as leader of the Choros (1634), who founded the khanate on the Emil River south of the Tarbagatai (the Oirat Confederation P00689 ends 1634, S99). Galdan (1671–1697, Boshugtu Khan 1678) conquered the Tarim Basin (1678–1680) and invaded Khalkha (1688) before his defeat by the Qing (1696–1697). Ends 1757: the Qing took Ili and captured Dawachi (1755), and Amursana, whom they had backed, rebelled and was defeated in 1757 (Britannica: the Dzungars remained a serious menace to China until 1757, when the Qianlong emperor defeated their last ruler, Amursana). ' + T_A[0],
           note_zh='自巴图尔珲台吉继其父哈喇忽剌为绰罗斯部首领（1634年）、于塔尔巴哈台以南额敏河建汗国起（卫拉特联盟P00689止于1634年，S99）。噶尔丹（1671—1697年，1678年称博硕克图汗）征服塔里木盆地（1678—1680年），入侵喀尔喀（1688年），终为清所败（1696—1697年）。1757年止：清军取伊犁、俘达瓦齐（1755年），清所扶植之阿睦尔撒纳反叛，1757年败亡（大英百科：准噶尔为中国大患，直至1757年乾隆帝击败其末代统治者阿睦尔撒纳）。' + T_A[1])
KHO_HEAD = {1637: ('From Güshi Khan\'s victory over Choghtu Khong Tayiji at Kokonor (1637), after which he ruled Kokonor (Amdo) with his own army and received the khan title from the 5th Dalai Lama (I1; S100 D4 a; enwiki "Güshi Khan"; RUDN abstract: the campaign of 1637–1642). He crushed the king of Beri in Kham (1640–1641) and took Shigatse from the Tsangpa (1642), and on 13 April 1642 the Dalai Lama proclaimed him khan of Tibet. ',
                   '自固始汗于青海击败绰克图台吉（1637年）起，此后以自有军队统治青海（安多），并受五世达赖喇嘛汗号（I1；S100 D4 a；英文维基“固始汗”条；俄罗斯人民友谊大学论文摘要：1637—1642年之征战）。其击灭康区白利土司（1640—1641年），自藏巴汗手中取日喀则（1642年），1642年4月13日达赖喇嘛奉其为西藏之汗。'),
            1642: ('From Güshi Khan\'s capture of Shigatse from the Tsangpa and his proclamation as khan of Tibet by the 5th Dalai Lama (13 April 1642; enwiki infobox; S100 D4 b); Nominal start: 1637 (conquest of Kokonor). ',
                   '自固始汗自藏巴汗手中取日喀则、1642年4月13日五世达赖喇嘛奉其为西藏之汗起（英文维基信息框；S100 D4 b）；名义起始：1637年（征服青海）。')}[KHO0]
d.set_span(KHO, 1, start=KHO0, certainty='probable' if KHO0 == 1637 else '', source='enwiki;britannica;rudn_khoshut' if KHO0 == 1637 else 'enwiki;britannica',
           note_en=KHO_HEAD[0] + 'Dual rule (Appendix B): the khan as king and military protector beside the Dalai Lama\'s government (Ganden Phodrang) and its regent (desi), with the Khoshut princes in Kokonor (Britannica: a joint control by Mongols and Tibetans). Ends 1717, when the Dzungar prince Tseren Dondup took Lhasa and killed Lhazang Khan; the Qing expelled the Dzungars in 1720. Nominal end: 1724 (Güshi Khan\'s descendants in Kokonor were subdued after Lobsang Danjin\'s revolt, 1723–1724). ' + T_A[0],
           note_zh=KHO_HEAD[1] + '二元统治（附录B）：汗为王与护法，与达赖喇嘛之政府（甘丹颇章）及其第悉并存，和硕特诸台吉据青海（大英百科：蒙藏共治）。1717年准噶尔策凌敦多布攻入拉萨、杀拉藏汗而止；1720年清军逐准噶尔。名义终结：1724年（固始汗后裔青海和硕特诸台吉于罗卜藏丹津之乱后被平定）。' + T_A[1])
d.set_span(SHUN, 1, certainty='probable', source='enwiki;britannica',
           note_en='From Li Zicheng\'s capture of Xiangyang (1643), where he proclaimed himself King of Xinshun with his own ministries and officials (I1); the Great Shun was proclaimed at Xi\'an on 8 February 1644 (enwiki "Shun dynasty"). Li took Beijing (25 April 1644), was beaten at Shanhai Pass by Wu Sangui and the Manchus and enthroned himself on 3 June before abandoning Beijing; he lost Xi\'an (February 1645) and died in the Jiugong Mountains (1645). Ends 1646, when the remnant armies under Li Zijing and Li Guo submitted to the Southern Ming (enwiki infobox 1644–1646). ' + T_A[0],
           note_zh='自李自成攻取襄阳（1643年）、称新顺王并设官署起（I1）；1644年2月8日于西安建大顺（英文维基“顺朝”条）。李自成攻陷北京（1644年4月25日），山海关之战为吴三桂与清军所败，6月3日称帝后弃京西走；1645年2月失西安，同年死于九宫山。1646年余部在李自敬、李过率领下归附南明而止（英文维基信息框1644—1646年）。' + T_A[1])
d.set_span(XI, 1, certainty='probable', source='enwiki',
           note_en='From Zhang Xianzhong\'s capture of Wuchang (1643), where he proclaimed himself King of the West (I1); he took Chengdu (9 September 1644), renamed it Xijing and proclaimed himself emperor of the Great Xi with the era Dashun (late 1644), ruling most of Sichuan. Ends with his death in battle against the Qing at Xichong (2 January 1647); his generals Sun Kewang and Li Dingguo later joined the Southern Ming. ' + T_A[0] + WO[0],
           note_zh='自张献忠攻取武昌（1643年）、自称西王起（I1）；其取成都（1644年9月9日），改称西京，1644年末称帝建大西，年号大顺，据四川大部。以其与清军战于西充阵亡（1647年1月2日）为终；其部将孙可望、李定国后归南明。' + T_A[1] + WO[1])
d.set_span(SMING, 1, source='enwiki;britannica',
           note_en='From the enthronement of Zhu Yousong, Prince of Fu, at Nanjing as the Hongguang Emperor (June 1644), after the fall of Beijing; the Ming princes in the south continue the dynasty under R3. Losing Nanjing (1645) while holding territory is not an end (§3.3a). The Longwu (Fuzhou, 1645–1646) and Yongli (from Zhaoqing, 1646) courts followed, beside the regency of the Prince of Lu (1645–1653) and the short Shaowu court (1646–1647). Ends with the execution of the Yongli Emperor at Kunming (1662), after his flight to Burma (1659) and his surrender by the Burmese (1661) (Britannica: captured, taken back to China and executed). Nominal end: 1683 (the Zheng regime, P00826, kept the Yongli era until its surrender). ' + T_A[0],
           note_zh='自北京陷落后福王朱由崧于南京即位、称弘光帝（1644年6月）起；南方明室诸王依R3延续明朝。失南京（1645年）而仍有领土者不为终结（§3.3a）。其后为隆武（福州，1645—1646年）与永历（肇庆起，1646年）朝廷，并有鲁王监国（1645—1653年）与短暂之绍武朝廷（1646—1647年）。以永历帝于昆明被处死（1662年）为终，此前其出奔缅甸（1659年），为缅人所献（1661年）（大英百科：被俘押回中国处死）。名义终结：1683年（郑氏政权（P00826）沿用永历年号至其降清）。' + T_A[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source='enwiki')
PH[HOK], PH[NAN] = [p['phase_id'] for p in d.phases(HOK)], [p['phase_id'] for p in d.phases(NAN)]
if not ONE:
    PH[CHU] = sorted(p['phase_id'] for p in d.phases(CHU))
rp(JOS, [P(1392, 1592, 'Founding and institutional consolidation', '建国与制度巩固时期', 'Long phase: no change of house, government type or a third of the territory; the rubric anchor phase is kept whole. From Yi Seonggye\'s accession (1392): Hanseong (1394), the strifes of the princes, Sejong\'s reign (1418–1450) with Hangul (1443), the Gyeongguk daejeon (1485) and the literati purges, until the Japanese invasion (1592). Rubric anchor #4.',
            '长阶段：王室、政体与三分之一以上疆域均无变化；评级标尺锚点阶段保持完整。自李成桂即位（1392年）起：定都汉城（1394年），王子之乱，世宗朝（1418—1450年）创训民正音（1443年），颁《经国大典》（1485年），士祸迭起，至壬辰倭乱（1592年）止。评级标尺锚点4。'),
         P(1592, 1637, 'Imjin War and the Manchu invasions', '壬辰倭乱与胡乱时期', 'From the Japanese invasion (1592): Yi Sun-sin\'s navy and the Ming relief, the recovery under Gwanghaegun, the Injo coup (1623) and the Manchu invasions of 1627 and 1636, until Injo\'s surrender at Samjeondo (1637).',
            '自日本入侵（1592年）起：李舜臣水军与明朝援军，光海君时恢复，仁祖反正（1623年），丁卯（1627年）、丙子（1636年）胡乱，至仁祖三田渡投降（1637年）止。'),
         P(1637, 1724, 'Recovery under the Qing order', '清朝体制下之恢复', 'From the surrender to the Qing (1637): the plans for a northern expedition, the Daedong tax reform extended across the provinces (to 1708), the rites controversies and the factional purges under Sukjong.',
            '自降清（1637年）起：北伐之议，大同法推行于诸道（至1708年），礼讼之争，肃宗朝党争与换局。'),
         P(1724, 1800, 'Revival under Yeongjo and Jeongjo', '英祖、正祖中兴时期', 'From Yeongjo\'s accession (1724): the policy of impartiality (tangpyeong), the equal-service reform (1750), the Gyujanggak library (1776) and Hwaseong fortress (1796).',
            '自英祖即位（1724年）起：荡平策，均役法（1750年），奎章阁（1776年），华城（1796年）。'),
         P(1800, 1864, 'Rule of the consort clans', '势道政治时期', 'From Sunjo\'s accession as a child (1800): rule by the Andong Kim and Pungyang Jo consort clans, the Catholic persecutions (1801, 1839), the Hong Gyeong-nae rebellion (1811–1812) and the Imsul uprisings (1862).',
            '自纯祖幼年即位（1800年）起：安东金氏、丰壤赵氏外戚专权，辛酉（1801年）、己亥（1839年）教难，洪景来之乱（1811—1812年），壬戌民乱（1862年）。'),
         P(1864, 1897, 'The Daewongun and the opening of Korea', '大院君与开港时期', 'From Gojong\'s accession (January 1864): the Heungseon Daewongun\'s regency and isolation policy, the Treaty of Ganghwa (1876), the Gapsin coup (1884), the Donghak revolt and the Gabo reforms (1894) and the end of Qing suzerainty (1895).',
            '自高宗即位（1864年1月）起：兴宣大院君摄政与锁国，《江华条约》（1876年），甲申政变（1884年），东学农民运动与甲午改革（1894年），清朝宗主权终结（1895年）。'),
         P(1897, 1905, 'Korean Empire', '大韩帝国', 'Short phase: the Korean Empire is a period of its own in historiography (new title, name and fundamental law). From the proclamation of the Korean Empire (1897): the Gwangmu reforms, the Daehan Gukje (1899), the land survey and the Russo-Japanese War, until the protectorate treaty (1905).',
            '短阶段：大韩帝国于史学上自成一期（新君号、国号与根本法）。自宣布大韩帝国（1897年）起：光武改革，《大韩国国制》（1899年），量田，日俄战争，至《乙巳条约》（1905年）止。')])
RYU_PH = []
if ONE:
    RYU_PH += [P(1355, 1406, 'Satto and Bunei', '察度与武宁时期', 'From Satto\'s rule at Urasoe (c. 1355): the first tribute to the Ming (1372), Naha as the port of the Okinawan trade and the Chinese settlement of Kume, until Shō Hashi overthrew Bunei (1406).',
                     '自察度据浦添（约1355年）起：首次入贡明朝（1372年），那霸成为冲绳贸易之港，久米村华人聚居，至尚巴志推翻武宁（1406年）止。'),
               P(1406, 1429, 'Shishō and Shō Hashi', '思绍与尚巴志时期', 'From Shō Hashi\'s seizure of Chūzan (1406): his father Shishō as king, the move to Shuri, the conquest of Hokuzan (1416) and Shō Hashi\'s own reign (1422), until the conquest of Nanzan (1429).',
                     '自尚巴志夺取中山（1406年）起：其父思绍为王，移治首里，灭北山（1416年），尚巴志即位（1422年），至灭南山（1429年）止。')]
RYU_PH += [P(1429, 1469, 'The First Shō unified kingdom', '第一尚氏统一王国', 'From the conquest of Nanzan (1429): Shuri as the capital of all Okinawa, the trade between China, Japan, Korea and Southeast Asia, the Shiro–Furi war (1453) and the Gosamaru–Amawari war (1458).',
                 '自灭南山（1429年）起：首里为全冲绳之都，往来中国、日本、朝鲜与东南亚之转口贸易，志鲁、布里之乱（1453年），护佐丸、阿麻和利之乱（1458年）。'),
           P(1469, 1527, 'Shō En and Shō Shin', '尚圆与尚真时期', 'From Shō En\'s seizure of the throne (1469; R2 internal): the Second Shō dynasty, Shō Shin\'s centralisation, with the lords (aji) brought to Shuri, the conquest of Yaeyama (1500) and the golden age of the trade.',
                 '自尚圆夺位（1469年；R2内部更替）起：第二尚氏，尚真集权，令诸按司移居首里，征服八重山（1500年），转口贸易之黄金时代。'),
           P(1527, 1609, 'Shō Sei to Shō Nei', '尚清至尚宁时期', 'From the accession of Shō Sei (1527): the conquest of the Amami islands (1537–1571), the decline of the Southeast Asian trade, Hideyoshi\'s demands (1589–1592) and the Satsuma invasion (1609).',
                 '自尚清即位（1527年）起：征服奄美诸岛（1537—1571年），东南亚贸易衰落，丰臣秀吉之索求（1589—1592年），萨摩入侵（1609年）。')]
if RYU_END >= 1872:
    RYU_PH += [P(1609, 1872, 'Under Satsuma', '萨摩控制时期', 'From the Satsuma invasion (1609): the Fifteen Injunctions (1611), the double tribute to China and to Satsuma and the shogun, Shō Shōken\'s and Sai On\'s reforms, and the treaties with the United States (1854), France and the Netherlands.',
                     '自萨摩入侵（1609年）起：《掟十五条》（1611年），对中国与萨摩、幕府之双重朝贡，向象贤与蔡温之改革，与美国（1854年）、法国、荷兰订约。')]
if RYU_END == 1879:
    RYU_PH += [P(1872, 1879, 'Ryukyu Domain', '琉球藩时期', 'Short phase: Japan\'s Ryukyu Domain (1872), the ban on the tribute to China (1875) and the annexation as Okinawa Prefecture (1879), a period of its own in historiography.',
                     '短阶段：日本设琉球藩（1872年），禁止对华朝贡（1875年），改置冲绳县（1879年），史学上自成一期。')]
rp(RYU, RYU_PH)
rp(RIN, [P(1435, 1479, 'Norzang and Kunzang', '诺布桑波与衮桑巴时期', 'From the seizure of Samdrubtse (1435): Norzang\'s lordship over Tsang in the civil wars of the Phagmodrupa, and his son Kunzang.',
            '自夺取桑珠孜（1435年）起：帕竹内乱中诺布桑波统治后藏，其子衮桑巴继之。'),
         P(1479, 1512, 'Donyo Dorje', '顿月多吉时期', 'From the rule of Donyo Dorje (c. 1479): the regency of his uncle Tsokye Dorje at Nêdong (1491–1499), the occupation of Lhasa (1498) and suzerainty over Guge, with the Karmapa and Shamarpa as allies.',
            '自顿月多吉执政（约1479年）起：其叔措杰多吉于乃东摄政（1491—1499年），占领拉萨（1498年），宗主古格，与噶玛巴、夏玛巴结盟。'),
         P(1512, 1565, 'Ngawang Namgyal and his sons', '阿旺南杰及其诸子时期', 'From the death of Donyo Dorje (1512): Ngawang Namgyal and Zilnonpa driven from Lhasa (1517), the defeat in Mangyül (1555), Karma Tseten\'s revolt (1557) and the fall of the dynasty (1565).',
            '自顿月多吉卒（1512年）起：阿旺南杰与孜农巴被逐出拉萨（1517年），芒域之败（1555年），辛厦巴叛（1557年），终于覆亡（1565年）。')])
rp(TSA, [P(1565, 1618, 'Kings of Tsang', '后藏诸王时期', 'From the defeat of the Rinpungpa (1565): Karma Tseten and his sons in Upper Tsang, the wars with the Gelug-supporting Mongols, the attack on Ü (1605) and Karma Phuntsok Namgyal\'s rule (1611).',
            '自击败仁蚌巴（1565年）起：辛厦巴及其诸子据上部后藏，与支持格鲁派之蒙古人交战，进攻前藏（1605年），噶玛彭措南杰执政（1611年）。'),
         P(1618, 1642, 'Rule over Ü and Tsang', '统治卫藏时期', 'From the conquest of Ü (1618): the Tsangpa as rulers of Central Tibet and patrons of the Karma Kagyu, the law code of Karma Tenkyong, the Mongol attack on Lhasa (1621) and Güshi Khan\'s conquest (1642).',
            '自征服前藏（1618年）起：藏巴汗为卫藏之主与噶玛噶举施主，噶玛丹迥旺波之法典，蒙古人攻拉萨（1621年），终于固始汗之征服（1642年）。')])
rp(TUR, [P(1487, 1503, 'Ahmad Alaq', '阿黑麻时期', 'From the death of Yunus Khan (1487): Ahmad Alaq at Turpan, his seizures of Hami (1488, 1493), the Ming embargo and his death after defeat by Shaybani Khan (1503–1504).',
            '自羽奴思汗卒（1487年）起：阿黑麻据吐鲁番，两度夺取哈密（1488、1493年），明朝闭关绝贡，为昔班尼汗所败后卒（1503—1504年）。'),
         P(1503, 1543, 'Mansur Khan', '满速儿汗时期', 'From the accession of Mansur Khan (1503): the conquest of Kara Del (1513), the war with the Ming over Hami and Suzhou (1517–1528), peace with Yarkent (1516) and raids on the Oirats.',
            '自满速儿汗即位（1503年）起：灭哈密国（1513年），为哈密与肃州与明交战（1517—1528年），与叶尔羌议和（1516年），袭扰瓦剌。'),
         P(1543, 1570, 'Shah Khan and the fall of Turpan', '沙汗时期与吐鲁番之亡', 'From the death of Mansur Khan (1543): Shah Khan\'s wars with his brother Muhammad at Hami and with the Oirats, until the Yarkent conquest (1570).',
            '自满速儿汗卒（1543年）起：沙汗与据哈密之弟马黑麻及瓦剌交战，至叶尔羌征服（1570年）止。')])
YAR_PH = [P(1514, 1560, 'Sultan Said Khan and Abdurashid Khan', '速檀赛德汗与阿不都拉失德汗时期', 'From the conquest of Kashgar and Yarkand (1514): Sultan Said\'s campaigns in Ladakh and Kashmir (1531–1533), Abdurashid\'s break with the Dughlats and his wars with the Kazakhs and Kyrgyz.',
                '自取喀什噶尔与叶尔羌（1514年）起：速檀赛德汗经略拉达克与克什米尔（1531—1533年），阿不都拉失德汗与朵豁剌惕部决裂，与哈萨克、柯尔克孜交战。'),
          P(1560, 1638, 'Abdul Karim to the brothers\' wars', '阿不都哈林至兄弟相争时期', 'From the accession of Abdul Karim Khan (1560): the conquest of Turpan (1570), the arrival of the Naqshbandi khojas (Ishaq Wali), and the wars among the khans after 1618.',
                '自阿不都哈林汗即位（1560年）起：征服吐鲁番（1570年），纳克什班迪和卓（伊斯哈克·瓦里）东来，1618年后诸汗相争。'),
          P(1638, 1680, 'Abdullah Khan and the khoja factions', '阿不都拉汗与和卓派系时期', 'From the accession of Abdullah Khan (1638): his long reign and embassies to the Qing, the rivalry of the Aq Taghliq and Qara Taghliq khojas, Ismail Khan\'s expulsion of Afaq Khoja and the Dzungar conquest (1678–1680).',
                '自阿不都拉汗即位（1638年）起：长期在位并遣使清朝，白山、黑山和卓相争，伊思玛业勒汗逐阿帕克和卓，终于准噶尔征服（1678—1680年）。')]
if YAR_END == 1705:
    YAR_PH += [P(1680, 1705, 'Khans under the Dzungars', '准噶尔治下诸汗时期', 'From the Dzungar conquest (1680): khans and khojas installed and removed by Galdan and Tsewang Rabtan, Afaq Khoja\'s rule, Muhammad Imin\'s raid on the Dzungars (1693) and the last khan, Akbash (1705).',
                     '自准噶尔征服（1680年）起：噶尔丹与策妄阿拉布坦废立诸汗与和卓，阿帕克和卓执政，马哈麻特·额敏袭准噶尔（1693年），末代汗阿克巴什（1705年）。')]
rp(YAR, YAR_PH)
rp(AZU, [P(1573, 1582, 'Oda Nobunaga', '织田信长时期', 'From the expulsion of the shogun (1573): Nobunaga\'s victory at Nagashino (1575), Azuchi Castle (1576), the surrender of the Ishiyama Hongan-ji (1580) and his death at Honnō-ji (1582).',
            '自逐将军（1573年）起：长篠之战（1575年），筑安土城（1576年），石山本愿寺降伏（1580年），信长死于本能寺之变（1582年）。'),
         P(1582, AZU_END, 'Toyotomi Hideyoshi', '丰臣秀吉时期', 'From Hideyoshi\'s victory at Yamazaki (1582): the Taikō land survey, the sword hunt (1588), the unification of Japan (1590), the invasions of Korea (1592–1598) and the Council of Five Elders after his death, ' + ('until Sekigahara (1600).' if AZU_END == 1600 else 'until Ieyasu became shogun (1603).'),
            '自山崎之战获胜（1582年）起：太阁检地，刀狩令（1588年），统一日本（1590年），侵朝之役（1592—1598年），其死后五大老辅政，' + ('至关原之战（1600年）止。' if AZU_END == 1600 else '至家康任将军（1603年）止。'))])
rp(EDO, [P(EDO0, 1651, 'Ieyasu to Iemitsu', '家康至家光时期', ('From Sekigahara (1600)' if EDO0 == 1600 else 'From Ieyasu\'s appointment as shogun (1603)') + ': the destruction of the Toyotomi (1615), the Laws for the Military Houses, alternate attendance (1635), the Shimabara rebellion (1637–1638) and the closed-country edicts (1633–1639).',
            ('自关原之战（1600年）起' if EDO0 == 1600 else '自家康任将军（1603年）起') + '：灭丰臣氏（1615年），《武家诸法度》，参勤交代（1635年），岛原之乱（1637—1638年），锁国令（1633—1639年）。'),
         P(1651, 1716, 'Ietsuna to Ietsugu', '家纲至家继时期', 'From the accession of Ietsuna (1651): the Keian uprising, the Meireki fire (1657), civil rule, Tsunayoshi\'s Genroku culture and Arai Hakuseki\'s reforms.',
            '自家纲即位（1651年）起：庆安事件，明历大火（1657年），文治政治，纲吉之元禄文化，新井白石之改革。'),
         P(1716, 1787, 'Kyōhō reforms to Tanuma', '享保改革至田沼时期', 'From Yoshimune\'s accession (1716): the Kyōhō reforms, the first national population count (1721), Dutch learning, Tanuma Okitsugu\'s commercial policy and the Tenmei famine (1782–1788).',
            '自吉宗即位（1716年）起：享保改革，首次全国人口调查（1721年），兰学，田沼意次之重商政策，天明饥荒（1782—1788年）。'),
         P(1787, 1853, 'Ienari to the Tenpō reforms', '家齐至天保改革时期', 'From Ienari\'s accession (1787): the Kansei reforms, Russian and British ships, the expulsion edict (1825), the Tenpō famine and Ōshio Heihachirō\'s revolt (1837) and the Tenpō reforms (1841–1843).',
            '自家齐即位（1787年）起：宽政改革，俄英船只来航，异国船驱逐令（1825年），天保饥荒与大盐平八郎之乱（1837年），天保改革（1841—1843年）。'),
         P(1853, 1868, 'Bakumatsu', '幕末时期', 'From Perry\'s arrival (1853): the treaties with the Western powers (1854, 1858), Ii Naosuke\'s purge and assassination (1860), the wars with Chōshū and the return of power to the emperor (1867).',
            '自佩里来航（1853年）起：与西方列强订约（1854、1858年），井伊直弼之大狱及其遇刺（1860年），长州征伐，大政奉还（1867年）。')])
TUN_PH = []
if TUN0 < 1661:
    TUN_PH += [P(TUN0, 1661, 'Koxinga at Xiamen', '郑成功据厦门时期', ('From the seizure of Xiamen (1650)' if TUN0 == 1650 else 'From the title Prince of Yanping (1655)') + ': the Zheng fleet and trade, the six offices at Siming (1655), the campaigns in Fujian and Zhejiang and the failed attack on Nanjing (1659).',
                     ('自夺取厦门（1650年）起' if TUN0 == 1650 else '自受封延平王（1655年）起') + '：郑氏水师与贸易，思明州设六官（1655年），转战闽浙，南京之役失败（1659年）。')]
TUN_PH += [P(1661, 1683, 'Tungning on Taiwan', '台湾东宁时期', ('From the landing on Taiwan (1661)' if TUN0 < 1661 else 'From the landing on Taiwan (1661)') + ': the siege of Fort Zeelandia (1661–1662), Koxinga\'s death (1662), Zheng Jing\'s Dongning (1664), his campaign in Fujian (1674–1680), the coup of Feng Xifan (1681) and the battle of Penghu (1683).',
                 '自登陆台湾（1661年）起：围热兰遮城（1661—1662年），郑成功卒（1662年），郑经改东宁（1664年），出兵福建（1674—1680年），冯锡范政变（1681年），澎湖之战（1683年）。')]
rp(TUN, TUN_PH)
rp(DZU, [P(1634, 1671, 'Erdeni Batur and Sengge', '巴图尔珲台吉与僧格时期', 'From Erdeni Batur\'s succession (1634): the founding of the khanate on the Emil, wars on the Kazakhs (1635–1646), the Mongol–Oirat Code (1640), the Clear Script (1648) and Sengge\'s murder (1670–1671).',
            '自巴图尔珲台吉继位（1634年）起：于额敏河立汗国，征哈萨克（1635—1646年），《蒙古—卫拉特法典》（1640年），托忒文（1648年），僧格被杀（1670—1671年）。'),
         P(1671, 1697, 'Galdan Boshugtu Khan', '噶尔丹博硕克图汗时期', 'From Galdan\'s return from Tibet (1671): the khan title (1678), the conquest of the Tarim Basin (1678–1680) and of Tashkent and Sairam (1684), the invasion of Khalkha (1688) and the defeats by the Qing at Ulan Butung (1690) and Jao Modo (1696).',
            '自噶尔丹自西藏归（1671年）起：称汗（1678年），征服塔里木盆地（1678—1680年）及塔什干、赛里木（1684年），入侵喀尔喀（1688年），乌兰布通（1690年）与昭莫多（1696年）为清所败。'),
         P(1697, 1745, 'Tsewang Rabtan and Galdan Tseren', '策妄阿拉布坦与噶尔丹策零时期', 'From Galdan\'s death (1697): Tsewang Rabtan\'s wars on the Kazakhs (the "Great Disaster", 1723), the occupation of Tibet (1717–1720), Galdan Tseren\'s victory over the Qing at Hoton Nor (1731) and the peace of 1739.',
            '自噶尔丹死（1697年）起：策妄阿拉布坦征哈萨克（“大灾难”，1723年），占据西藏（1717—1720年），噶尔丹策零和通淖尔大败清军（1731年），1739年议和。'),
         P(1745, 1757, 'Civil war and the Qing conquest', '内乱与清朝征服时期', 'From Galdan Tseren\'s death (1745): the wars of succession of Tsewang Dorji Namjal, Lama Dorji and Dawachi, the Qing capture of Ili (1755) and Amursana\'s revolt and defeat (1755–1757).',
            '自噶尔丹策零卒（1745年）起：策妄多尔济那木扎尔、喇嘛达尔扎、达瓦齐争位，清军取伊犁（1755年），阿睦尔撒纳叛乱与败亡（1755—1757年）。')])
rp(KHO, [P(KHO0, 1655, 'Güshi Khan', '固始汗时期', ('From the conquest of Kokonor (1637): the war with the king of Beri (1640–1641), ' if KHO0 == 1637 else 'From the enthronement at Shigatse (1642): ') + 'the Dalai Lama\'s rule over Tibet with Güshi as king (1642), the Potala (from 1645) and Güshi\'s embassy to the Qing (1653).',
            ('自征服青海（1637年）起：攻白利土司（1640—1641年），' if KHO0 == 1637 else '自日喀则即位（1642年）起：') + '达赖喇嘛统治西藏、固始汗为王（1642年），营建布达拉宫（1645年起），遣使清朝（1653年）。'),
         P(1655, 1703, 'The khans in eclipse', '诸汗势衰时期', 'From Güshi Khan\'s death (1655): Dayan Khan and Tenzin Dalai Khan as kings in name, the Great Fifth\'s regents, the Tibet–Ladakh–Mughal war (1679–1684) that added western Tibet, and Desi Sangye Gyatso\'s rule (1679–1703).',
            '自固始汗卒（1655年）起：达延汗、达赖汗徒有王号，五世达赖之第悉摄政，藏拉战争（1679—1684年）收阿里，第悉桑结嘉措执政（1679—1703年）。'),
         P(1703, 1717, 'Lhazang Khan', '拉藏汗时期', 'From Lhazang Khan\'s accession (1703): the killing of Sangye Gyatso (1705), the deposition of the 6th Dalai Lama, Qing support (1709) and the Dzungar invasion (1717).',
            '自拉藏汗即位（1703年）起：杀桑结嘉措（1705年），废六世达赖，受清支持（1709年），终于准噶尔入侵（1717年）。')])
rp(SHUN, [P(1643, 1646, 'Great Shun', '大顺', 'The whole polity (§1a Ph5). From Xiangyang (1643): the Great Shun at Xi\'an (1644), the capture of Beijing, Shanhai Pass, the retreat to Shaanxi and Huguang and the submission of the remnants to the Southern Ming (1646).',
             '政权全期（§1a Ph5）。自襄阳（1643年）起：西安建大顺（1644年），攻陷北京，山海关之战，退往陕西、湖广，余部归附南明（1646年）。')])
rp(XI, [P(1643, 1647, 'Great Xi', '大西', 'The whole polity (§1a Ph5). From Wuchang (1643): the conquest of Sichuan and the court at Chengdu (1644), the purges of the gentry and the death of Zhang Xianzhong (1647).',
           '政权全期（§1a Ph5）。自武昌（1643年）起：取四川，建朝廷于成都（1644年），屠戮士绅，张献忠战死（1647年）。')])
rp(SMING, [P(1644, 1652, 'Hongguang, Longwu and early Yongli', '弘光、隆武与永历前期', 'Short phase: the boundary of 1652 is mandatory (dual rule begins). From the Hongguang court at Nanjing (1644): the fall of Yangzhou and Nanjing (1645), the Longwu court at Fuzhou and the Prince of Lu at Shaoxing, the Yongli Emperor\'s enthronement at Zhaoqing (1646), the loyalist risings of 1648 and the loss of Guangdong and Guangxi (1650).',
              '短阶段：1652年之分界为强制分界（二元统治开始）。自南京弘光朝廷（1644年）起：扬州、南京陷落（1645年），福州隆武朝廷与绍兴鲁王监国，永历帝于肇庆即位（1646年），1648年反正，失两广（1650年）。'),
           P(1652, 1657, 'Under Sun Kewang', '孙可望挟制时期', 'Short phase: dual rule, a mandatory boundary (Ph2 a). From the alliance with the Great Xi generals (1652): Sun Kewang, Prince of Qin, held the emperor at Anlong and ruled in his name (dual rule), while Li Dingguo won at Guilin and Hengzhou (1652); Li took the emperor to Kunming (1656) and Sun defected to the Qing (1657).',
              '短阶段：二元统治，强制分界（Ph2 a）。自与大西诸将联合（1652年）起：秦王孙可望挟永历帝于安龙、以其名义执政（二元统治），李定国桂林、衡州大捷（1652年）；李定国奉永历移跸昆明（1656年），孙可望降清（1657年）。'),
           P(1657, 1662, 'Li Dingguo and the flight to Burma', '李定国与入缅时期', 'Short phase: the end of dual rule is a mandatory boundary (Ph2 a). From Sun Kewang\'s defection (1657): the Qing conquest of Guizhou and Yunnan (1658–1659), the emperor\'s flight to Burma (1659), his surrender by the Burmese (1661) and his execution at Kunming (1662).',
              '短阶段：二元统治结束为强制分界（Ph2 a）。自孙可望降清（1657年）起：清军取贵州、云南（1658—1659年），永历帝出奔缅甸（1659年），为缅人所献（1661年），于昆明遇害（1662年）。')])
assert PH[JOS][0] == 'P00681-01', PH[JOS]

# ------------------------------------------------------------------ 4. RULERS (enwiki ruler lists through search extracts; Britannica for the unifiers,
#     the Tokugawa shoguns and the Southern Ming emperors)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki'):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
def ren(rid, src='enwiki', why='enwiki ruler list', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
    R(rid, source=src, reason=why)                      # rename_ruler does not set the row's source (S98 lesson)
def ok(rid, src='enwiki'):
    R(rid, source=src, reason='checked against the enwiki ruler list')
def rows_of(pid):
    return [r['ruler_id'] for r in sorted(d.rulers(pid), key=lambda r: (int(r['start'] or 0), r['ruler_id']))]
def drop(rid, why, src='enwiki'):
    d.delete_ruler(rid, reason=why, source=src)
for tid, en, zh, g, nen, nzh in [
        ('title.queen_dowager_regent', 'Queen Dowager Regent', '垂帘听政大妃', 'f', 'A queen dowager who governed for a minor king from behind a screen (Korean suryeom cheongjeong)', '为幼主垂帘听政之大妃'),
        ('title.daewongun', 'Daewongun', '大院君', 'm', 'Grand Internal Prince: the title of a Korean king\'s father who had not himself reigned', '朝鲜国王之生父而未曾即位者之封号'),
        ('title.jianguo', 'Regent of the State', '监国', 'n', 'Jianguo: a prince or heir governing in the sovereign\'s name or in his absence (the Ming princes after 1644, the Zheng heir)', '代君主或于君主缺位时理政之亲王或储君（1644年后之明室诸王、郑氏世子）')]:
    d.add_term('titles', id=tid, en=en, zh=zh, gender=g, note_en=nen, note_zh=nzh, source='enwiki')
KING, EMP, TENNO, EMPRESS, SHOGUN, KHAN, KT, DESI, REGQ, KAMP = ('title.king', 'title.emperor', 'title.emperor_tianhuang', 'title.empress', 'title.shogun',
                                                            'title.khan', 'title.khong_tayiji', 'title.desi', 'title.queen_dowager_regent', 'title.kampaku')

# Joseon (Britannica and enwiki agree on the reigns)
for rid in rows_of(JOS):
    ok(rid, 'enwiki;britannica')
note('R013789', 'Took the throne at Gaegyeong (5 August 1392); the capital moved to Hanseong in 1394', '于开京即位（1392年8月5日）；1394年迁都汉城')
note('R013794', 'Deposed by his uncle, Grand Prince Suyang (1455), after the Gyeyu coup (1453)', '癸酉靖难（1453年）后为其叔首阳大君所废（1455年）')
note('R013798', 'Deposed (1506) and known by his princely title, not a temple name', '被废（1506年），以君号而非庙号称')
note('R013803', 'Deposed in the Injo coup (1623) and known by his princely title', '于仁祖反正（1623年）中被废，以君号称')
R('R013813', end=1864, source='enwiki;britannica', reason='died January 1864 (enwiki: reigned 1849–1864)')
note('R013814', 'Reign counted from his accession in January 1864 (lunar 1863); King until 1897, then Emperor', '1864年1月即位（阴历1863年）；1897年以前为国王，此后称帝')
note('R019361', 'Emperor of the Korean Empire until his forced abdication (1907); the polity ends with the protectorate treaty (1905)', '大韩帝国皇帝，至被迫退位（1907年）；本政权以《乙巳条约》（1905年）为终')
for args in [('Yi Yu', '李瑈', 1453, 1455, 'title.prince', 'effective_ruler', 'Grand Prince Suyang', '首阳大君', 'Seized power in the Gyeyu coup (1453) and ruled for his nephew Danjong until he took the throne as Sejo (1455)', '于癸酉靖难（1453年）夺权，代其侄端宗执政，1455年自即位为世祖'),
             ('Queen Dowager Jeonghui', '贞熹王后', 1469, 1476, REGQ, 'regent', '', '', 'Regent for the young Seongjong (enwiki)', '为幼年成宗垂帘听政'),
             ('Queen Dowager Munjeong', '文定王后', 1545, 1553, REGQ, 'regent', '', '', 'Regent for the young Myeongjong', '为幼年明宗垂帘听政'),
             ('Queen Dowager Jeongsun', '贞纯王后', 1800, 1804, REGQ, 'regent', '', '', 'Regent for the young Sunjo; the Catholic persecution of 1801', '为幼年纯祖垂帘听政；辛酉教难（1801年）'),
             ('Queen Dowager Sunwon', '纯元王后', 1834, 1840, REGQ, 'regent', '', '', 'Regent for the young Heonjong; again for Cheoljong (1849–1852)', '为幼年宪宗垂帘听政；1849—1852年再为哲宗听政'),
             ('Queen Dowager Sunwon', '纯元王后', 1849, 1852, REGQ, 'regent', '', '', 'Second regency, for Cheoljong', '第二次听政，为哲宗'),
             ('Queen Dowager Sinjeong', '神贞王后', 1864, 1866, REGQ, 'regent', '', '', 'Formal regent for the young Gojong; power lay with the Daewongun', '为幼年高宗名义听政；实权在大院君'),
             ('Yi Ha-eung', '李昰应', 1864, 1873, 'title.daewongun', 'effective_ruler', 'Heungseon Daewongun', '兴宣大院君', 'Gojong\'s father, who ruled for him until 1873: the closing of the country, the rebuilding of Gyeongbokgung and the wars with France (1866) and the United States (1871)', '高宗之父，代其执政至1873年：锁国，重建景福宫，丙寅洋扰（1866年）与辛未洋扰（1871年）')]:
    add(JOS, args[0], args[1], args[2], args[3], title=args[4], role=args[5], alt_en=args[6], alt_zh=args[7], nen=args[8], nzh=args[9], src='enwiki;britannica' if args[5] == 'effective_ruler' else 'enwiki')

# Chūzan kings (D1 a: rows of the Ryukyu Kingdom; D1 b: rows of the new Chūzan)
add(CHU, 'Satto', '察度', 1355, 1395, sp='circa', ep='circa', cert='probable', nen='First ruler attested in contemporary records: received the Ming envoy and sent tribute (1372); the chronicles give 1350–1395, enwiki c. 1355–c. 1397', nzh='最早见于同时代记载之君主：迎明使并入贡（1372年）；史书作1350—1395年，英文维基作约1355—约1397年')
add(CHU, 'Bunei', '武宁', 1396, 1406, sp='circa', cert='probable', nen='The first King of Chūzan invested by the Ming (1404); overthrown by Shō Hashi (1406; 1407 in some accounts)', nzh='首位受明册封之中山王（1404年）；为尚巴志所推翻（1406年，或作1407年）')
add(CHU, 'Shishō', '思绍', 1406, 1421, cert='probable', alt_en='Shō Shishō', alt_zh='尚思绍', nen='Installed as king by his son Shō Hashi; founder of the First Shō dynasty', nzh='其子尚巴志立之为王；第一尚氏之祖')
add(CHU, 'Shō Hashi', '尚巴志', 1406, 1421, role='effective_ruler', title='title.lord', cert='probable', nen='Ruled from behind his father, moved the seat to Shuri and conquered Hokuzan (1416)', nzh='于其父之后执掌实权，移治首里，灭北山（1416年）')
for rid in rows_of(RYU):
    ok(rid)
if ONE:
    R('R014100', start=1422, reason='king of Chūzan from 1422 (enwiki "Shō Hashi"); united Okinawa 1429')
    note('R014100', 'King of Chūzan from 1422; conquered Nanzan (1429) and united Okinawa', '1422年起为中山王；灭南山（1429年），统一冲绳')
else:
    add(CHU, 'Shō Hashi', '尚巴志', 1422, 1429, cert='probable', nen='King of Chūzan from 1422; his reign continues in the Ryukyu Kingdom from 1429', nzh='1422年起为中山王；1429年起其在位延续于琉球国')
    note('R014100', 'King of Chūzan from 1422 (in P' + CHU[1:] + '); united Okinawa (1429)', '1422年起为中山王（见' + CHU + '）；统一冲绳（1429年）')
R('R014101', end=1444, certainty='probable', reason='died 1444 (enwiki "Shō Chū"; the chronicles\' list gives 1440–1442)')
R('R014102', start=1444, certainty='probable', reason='reigned 1444–1449 (enwiki "Shō Shitatsu")')
note('R014106', 'A treasury official who took the throne after Shō Toku\'s death (1469), founding the Second Shō dynasty', '原为御锁侧官，尚德卒（1469年）后即位，开第二尚氏')
note('R014108', 'Brought the lords (aji) to Shuri and conquered Yaeyama (1500): the golden age of the kingdom', '令诸按司移居首里，征服八重山（1500年）：王国之黄金时代')
if RYU_END == 1609:
    R('R014112', end=1609, reason='the polity ends with the Satsuma invasion (S100 D2 a)')
    note('R014112', 'Taken to Kagoshima by Satsuma (1609–1611); reigned as a Satsuma vassal until 1620', '为萨摩掳至鹿儿岛（1609—1611年）；此后为萨摩附庸在位至1620年')
    for rid in rows_of(RYU):
        r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
        if int(r['start']) > 1609:
            drop(rid, 'reign after the end of the polity (1609, I2 T1, S100 D2 a); the kings reigned on as Satsuma vassals until 1879')
elif RYU_END == 1879:
    R('R014125', end=1879, reason='the polity ends with the annexation (S100 D2 c)')
note('R014111', 'The chronicles give 1573–1586; enwiki 1573–1588 in some lists', '史书作1573—1586年')
# Hokuzan and Nanzan
add(HOK, 'Haniji', '怕尼芝', 1383, 1395, sp='circa', ep='circa', cert='probable', nen='Sent tribute to the Ming in 1383–1390; the chronicles give a reign from 1322', nzh='1383—1390年对明朝贡；史书作1322年即位')
add(HOK, 'Min', '珉', 1396, 1400, sp='circa', cert='probable', nen='Attested by a tribute mission (1395)', nzh='见于1395年之朝贡')
add(HOK, 'Hananchi', '攀安知', 1401, 1416, sp='circa', cert='probable', nen='Sent 14 tribute missions; killed himself when Shō Hashi took Nakijin (1416)', nzh='遣使朝贡十四次；尚巴志攻陷今归仁时自尽（1416年）')
add(NAN, 'Shōsatto', '承察度', 1380, 1403, sp='circa', ep='circa', cert='probable', alt_en='Ofusato', alt_zh='大里', nen='Missions 1380–1396; his death was reported in 1403; the Joseon records mention a crown prince of the same name in exile (1394)', nzh='1380—1396年遣使；1403年报其卒；朝鲜实录载同名之山南王子流亡（1394年）')
add(NAN, 'Oueishi', '汪英紫', 1388, 1402, role='rival_claimant', cert='disputed', nen='The king\'s uncle, who sent his own tribute missions (1388–1397)', nzh='王叔，自遣朝贡使（1388—1397年）')
add(NAN, 'Ōōso', '汪应祖', 1403, 1413, cert='probable', nen='Recognised as King of Sannan by the Ming (1404); murdered by Tafuchi (1413)', nzh='明封山南王（1404年）；为达勃期所杀（1413年）')
add(NAN, 'Tafuchi', '达勃期', 1413, 1414, cert='disputed', nen='Usurper who murdered Ōōso and was overthrown', nzh='弑汪应祖之篡位者，旋被推翻')
add(NAN, 'Taromai', '他鲁每', 1415, 1429, cert='probable', nen='Sent missions 1416–1429; the last King of Sannan', nzh='1416—1429年遣使；末代山南王')

# Rinpungpa (enwiki list after Czaja 2013): the Rinpung princes ruled their own polity, so they are its monarchs
for rid in rows_of(RIN):
    R(rid, role='monarch', title_id='title.prince_wanggong', reason='the Rinpung lords were the rulers ("princes") of their own polity, not desi of the Phagmodrupa')
R('R014191', end=1479, end_precision='circa', reason='enwiki: 1466–c. 1479')
R('R014192', start=1479, start_precision='circa', reason='enwiki: c. 1479–1512')
R('R014194', end=1547, certainty='disputed', reason='enwiki: 1544–?; his brother ruled from 1547')
note('R014190', 'Founder of the family\'s power; took Samdrubtse (1435)', '家族权势之奠基者；夺取桑珠孜（1435年）')
note('R014192', 'The most powerful Rinpung prince; held Lhasa from 1498 with the Karmapa\'s support', '最强盛之仁蚌王公；1498年起借噶玛巴之助据拉萨')
note('R014195', 'A noted author; lost Samdrubtse to Karma Tseten (1565) and died 1597', '著名作者；1565年失桑珠孜于辛厦巴，卒于1597年')

# Tsangpa (enwiki list)
for rid in rows_of(TSA):
    ok(rid)
ren('R015528', name_zh='噶玛丹松旺波', why='the legacy Chinese name 彭措南杰 belongs to Karma Phuntsok Namgyal')
note('R015528', 'Karma Tensung Wangpo, son of Karma Tseten; probably reigned 1599–1611', '噶玛丹松旺波，辛厦巴之子；约1599—1611年在位')
note('R015529', 'Taken prisoner when Güshi Khan captured Shigatse (1642) and killed soon after', '固始汗攻陷日喀则（1642年）时被俘，旋遇害')
add(TSA, 'Khunpang Lhawang Dorje', '衮邦拉旺多吉', 1582, 1605, sp='circa', cert='probable', nen='Son of Karma Tseten, named as a ruler from 1582 (co-ruler in Tsang)', nzh='辛厦巴之子，1582年起见称为统治者（后藏共治者）')
add(TSA, 'Karma Thutob Namgyal', '噶玛图多南杰', 1586, 1610, sp='circa', cert='probable', nen='Son of Karma Tseten, ruler of Upper Tsang (co-ruler); died 17 October 1610', nzh='辛厦巴之子，上部后藏之主（共治者）；卒于1610年10月17日')
add(TSA, 'Karma Phuntsok Namgyal', '噶玛彭措南杰', 1611, 1620, cert='probable', nen='Conquered Ü (1618); king of Tibet 1618–1620 in enwiki; died March 1620 (other dates 1621–1632)', nzh='征服前藏（1618年）；英文维基作1618—1620年为西藏之王；卒于1620年3月（他说作1621—1632年）')

# Turpan (enwiki list)
for rid in rows_of(TUR):
    ok(rid)
note('R014674', 'Defeated by Shaybani Khan at Akhsi (1503) and died 1504', '于阿克西为昔班尼汗所败（1503年），卒于1504年')
R('R014675', start=1503, end=1543, reason='enwiki: 1503–1543')
note('R014675', 'Conquered Hami (1513) and fought the Ming (1517–1528); enwiki also lists a Barberchak in 1543, whose identity is unclear (not added)', '取哈密（1513年），与明交战（1517—1528年）；英文维基另列1543年之Barberchak，身份不明（未增）')
R('R014676', start=1543, end=1570, reason='enwiki: 1545–1570 (Mansur retired in 1545 in some accounts)')
ren('R014677', name_en='Muhammad Khan', name_zh='马黑麻', why='enwiki: Muhammad Khan ibn Mansur Khan, khan at Turpan in 1570 (legacy "Masu")')
R('R014677', start=1570, end=1570, reason='khan at Turpan on Shah Khan\'s death (1570), captured by the Yarkent army the same year')
note('R014677', 'Son of Mansur Khan; held Hami against his brother Shah Khan from c. 1545', '满速儿汗之子；约1545年起据哈密与其兄沙汗相抗')

# Yarkent (enwiki "List of khans of the Yarkent and Turpan khanates")
for rid in rows_of(YAR):
    ok(rid)
ren('R015071', name_en='Abdurashid Khan', name_zh='阿不都拉失德', why='enwiki name')
R('R015072', end=1591, reason='died 1591 (enwiki)')
ren('R015073', name_en='Muhammad Sultan', name_zh='马黑麻速檀', why='enwiki name (1592–1610)')
ren('R015074', name_en='Shudja ad-Din Ahmad Khan', name_zh='阿黑麻', why='enwiki name')
R('R015074', end=1618, reason='enwiki: 1610–1618')
R('R015075', role='rival_claimant', certainty='disputed', reason='not in the enwiki list of Yarkent khans; kept as a claimant')
note('R015075', 'Not in enwiki\'s list of Yarkent khans; perhaps a prince of Turpan', '不见于英文维基叶尔羌汗列表；或为吐鲁番宗王')
ren('R015076', name_en='Kuraish Sultan', why='enwiki name')
R('R015076', start=1618, end=1618, reason='enwiki: 1618')
ren('R015077', name_en='Abd al-Latif Khan', why='enwiki: Abd al-Latif (Afak) Khan')
R('R015077', start=1618, end=1630, reason='enwiki: 1618–1630, set up at 13')
R('R015078', start=1630, end=1633, reason='enwiki: Sultan Ahmad (Pulat) Khan 1630–1633')
R('R015079', start=1633, end=1636, reason='enwiki: Mahmud Sultan (Qilich Khan) 1633–1636')
R('R015080', start=1636, end=1638, reason='enwiki: Sultan Ahmad, restored 1636–1638')
R('R015081', end=1669, reason='enwiki: 1638–1669')
R('R015082', end=1670, reason='enwiki: Yulbars Khan, rival from 1667, killed 1670')
R('R015083', start=1670, end=1680, certainty='probable', reason='enwiki: restored 2 April 1670; captured by the Dzungars (1678 in the list, 1680 in "Ismail Khan")')
note('R015083', 'A first reign in 1666–1669 is also reported; captured by Galdan', '另载1666—1669年首次在位；为噶尔丹所俘')
R('R015084', start=1670, end=1670, reason='enwiki: Abd al-Latif Sultan, son of Yulbars, set up and killed in 1670')
if YAR_END == 1680:
    for rid in ('R015085', 'R015086', 'R015087', 'R015088'):
        drop(rid, 'khan installed after the end of the polity (1680, I2 T2/T3, S100 D3 a); named in the span note')
else:
    ren('R015085', name_en='Abd ar-Rashid Khan II', why='enwiki name; installed by Galdan')
    note('R015085', 'Installed by Galdan; sent to Ili (1682), surrendered to the Kangxi Emperor (1696)', '噶尔丹所立；1682年被押往伊犁，1696年降康熙帝')
    ren('R015086', name_en='Muhammad Imin Khan', why='enwiki name')
    ren('R015087', name_en='Muhammad Mumin Khan', alt_name_en='Akbash Khan', alt_name_zh='阿克巴什汗', why='enwiki name')
    R('R015087', start=1695, end=1705, reason='enwiki: 1695–1705, the last khan')
    drop('R015088', 'not in the enwiki list; the last khan was Muhammad Mumin (Akbash), 1695–1705')

# Azuchi–Momoyama (Britannica and enwiki)
for rid in rows_of(AZU):
    ok(rid, 'enwiki;britannica')
note('R015576', 'Ruled through the court without the shogun title; killed at Honnō-ji (1582)', '以朝廷名义执政而不称将军；死于本能寺之变（1582年）')
note('R015577', 'Emperor from 1557', '1557年即位')
R('R015578', start=1582, end=1598, source='enwiki;britannica', reason='effective ruler from Yamazaki (1582) to his death (1598); kampaku 1585–1591, then taikō')
note('R015578', 'Kampaku 1585–1591 and Daijō-daijin 1586; taikō (retired regent) from 1591', '1585—1591年任关白，1586年任太政大臣；1591年起称太阁')
drop('R015580', 'duplicate of R015578 (Hideyoshi\'s offices are given in its note)')
R('R015579', end=AZU_END, reason='end of the polity')
R('R015581', end=AZU_END, source='enwiki;britannica', reason='chief of the Five Elders after Hideyoshi\'s death; ' + ('victor at Sekigahara (1600)' if AZU_END == 1600 else 'shogun 1603'))
note('R015581', 'Senior of the Council of Five Elders for the child Toyotomi Hideyori', '为幼主丰臣秀赖之五大老之首')
add(AZU, 'Toyotomi Hidetsugu', '丰臣秀次', 1591, 1595, title=KAMP, role='head_of_government', nen='Hideyoshi\'s nephew and heir as kampaku; forced to kill himself (1595)', nzh='秀吉之甥，嗣任关白；被迫自尽（1595年）', src='enwiki;britannica')

# Edo (Britannica list of shoguns; enwiki emperors)
for rid in rows_of(EDO):
    ok(rid, 'enwiki;britannica')
R('R015681', start=EDO0, source='enwiki;britannica', reason=('effective ruler from Sekigahara (1600); shogun 1603–1605' if EDO0 == 1600 else 'shogun 1603–1605'))
note('R015681', ('Master of Japan after Sekigahara (1600), shogun 1603–1605; ' if EDO0 == 1600 else 'Shogun 1603–1605; ') + 'kept power as retired shogun (ōgosho) until 1616', ('关原之战（1600年）后为日本之主，1603—1605年任将军；' if EDO0 == 1600 else '1603—1605年任将军；') + '退位后以大御所掌权至1616年', src='enwiki;britannica')
R('R015682', start=EDO0, reason='emperor 1586–1611; row from the start of the polity')
note('R015683', 'Shogun under his father\'s authority until 1616; retired shogun (ōgosho) 1623–1632', '1616年以前在其父权威之下任将军；1623—1632年为大御所')
note('R015691', 'Genroku era; the Laws of Compassion for Living Things', '元禄时代；《生类怜悯令》')
note('R015696', 'The Kyōhō reforms; the first national population count (1721)', '享保改革；首次全国人口调查（1721年）')
note('R015711', 'Returned power to the emperor (9 November 1867) and resigned as shogun', '大政奉还（1867年11月9日）并辞将军职')

# Dzungar Khanate (enwiki infobox and articles; Britannica for Galdan)
for rid in rows_of(DZU):
    ok(rid)
R('R015853', role='rival_claimant', certainty='disputed', reason='enwiki: Sengge\'s sons Sonom Rabdan and Tsewang Rabtan revolted against Galdan and were defeated; Galdan ruled from 1671')
R('R015854', start=1671, source='enwiki;britannica', reason='enwiki: 1671–1697 (Britannica 1676–1697); Boshugtu Khan from 1678')
note('R015854', 'Took the title Boshugtu Khan from the Dalai Lama (1678); died after his defeat by the Qing (3 May 1697)', '受达赖喇嘛博硕克图汗号（1678年）；为清所败后死（1697年5月3日）')
note('R015855', 'Held Dzungaria against his uncle Galdan from 1689; khong tayiji 1697–1727', '1689年起据准噶尔以抗其叔噶尔丹；1697—1727年为浑台吉')
note('R015860', 'Backed by the Qing against Dawachi (1755), then rebelled; defeated in 1757 and died in Tobolsk (Britannica: the last ruler)', '先受清扶植以攻达瓦齐（1755年），旋即反叛；1757年败亡，卒于托博尔斯克（大英百科：末代统治者）', src='enwiki;britannica')

# Khoshut Khanate
for rid in rows_of(KHO):
    ok(rid)
R('R015937', start=KHO0, reason=('khan from 1637 (title from the 5th Dalai Lama), king of Tibet 1642' if KHO0 == 1637 else 'king of Tibet from 1642'))
note('R015937', 'Received the khan title from the 5th Dalai Lama (1637) and was proclaimed khan of Tibet (13 April 1642); died 14 January 1655', '受五世达赖喇嘛汗号（1637年），1642年4月13日被奉为西藏之汗；卒于1655年1月14日')
note('R015940', 'Other lists give 1668–1696 or 1668–1701', '他表作1668—1696或1668—1701年')
ren('R015941', name_en='Tenzin Wangchuk Khan', alt_name_en='Wangzar', alt_name_zh='旺札勒', why='enwiki name; reigned 1696–1697 or, more probably, 1701–1703')
R('R015941', certainty='disputed', reason='enwiki: 1696–1697 or, more probably, 1701–1703')
add(KHO, 'Sonam Rapten', '索南饶丹', 1642, 1658, title=DESI, role='head_of_government', alt_en='Sonam Chöphel', alt_zh='索南群培', nen='The Dalai Lama\'s first regent (desi), appointed by Güshi Khan as minister for administrative affairs (Britannica)', nzh='达赖喇嘛首任第悉，由固始汗任命主持行政（大英百科）', src='enwiki;britannica')
add(KHO, 'Sangye Gyatso', '桑结嘉措', 1679, 1703, title=DESI, role='effective_ruler', nen='Regent of the Great Fifth, who concealed his death (1682–1697); killed by Lhazang Khan (1705)', nzh='五世达赖之第悉，秘不发丧（1682—1697年）；为拉藏汗所杀（1705年）')

# Great Shun, Great Xi, Southern Ming, Tungning
for pid in (SHUN, XI, SMING, TUN):
    for rid in rows_of(pid):
        ok(rid, 'enwiki;britannica' if pid in (SMING, TUN) else 'enwiki')
note('R015957', 'King of Xinshun at Xiangyang (1643); emperor of the Great Shun from 1644 (Yongchang era); died 1645', '1643年于襄阳称新顺王；1644年起为大顺皇帝（年号永昌）；卒于1645年')
note('R015958', 'Li Zicheng\'s brother, named as successor in enwiki\'s infobox; led the remnants to the Southern Ming', '李自成之弟，英文维基信息框列为继承者；率余部归南明')
note('R015959', 'Li Zicheng\'s nephew; served the Longwu court as Li Chixin and died at Nanning (1649)', '李自成之侄；归隆武朝廷，赐名李赤心，卒于南宁（1649年）')
note('R015960', 'King of the West at Wuchang (1643), emperor at Chengdu (1644, era Dashun); killed at Xichong (2 January 1647)', '1643年于武昌称西王，1644年于成都称帝（年号大顺）；战死于西充（1647年1月2日）')
note('R015961', 'Captured after the fall of Nanjing (1645) and executed (1646)', '南京陷落后被俘（1645年），1646年被杀', src='enwiki;britannica')
note('R015962', 'Proclaimed at Fuzhou with Zheng Zhilong\'s support (August 1645); captured and killed (1646)', '在郑芝龙支持下于福州称帝（1645年8月）；被俘遇害（1646年）', src='enwiki;britannica')
R('R015963', role='rival_claimant', reason='enwiki: proclaimed at Guangzhou against the Yongli Emperor (December 1646), killed when the Qing took the city (January 1647)')
note('R015964', 'Proclaimed at Zhaoqing (1646); fled to Burma (1659), handed over (1661) and executed at Kunming (1662)', '于肇庆称帝（1646年）；出奔缅甸（1659年），为缅人所献（1661年），于昆明遇害（1662年）', src='enwiki;britannica')
add(SMING, 'Zhu Yihai', '朱以海', 1645, 1653, title='title.jianguo', role='rival_claimant', alt_en='Prince of Lu', alt_zh='鲁王', nen='Regent of the State at Shaoxing and then in the Zhoushan islands, rival to the Longwu and Yongli courts; renounced the regency (1653)', nzh='于绍兴、后于舟山监国，与隆武、永历朝廷并立；1653年去监国号', src='enwiki;britannica')
add(SMING, 'Sun Kewang', '孙可望', 1652, 1657, title='title.king_wang', role='effective_ruler', alt_en='Prince of Qin', alt_zh='秦王', nen='A former Great Xi general who held the Yongli Emperor at Anlong and ruled in his name; defected to the Qing (1657)', nzh='原大西将领，挟永历帝于安龙并以其名义执政；1657年降清')
R('R015840', start=TUN0, source='enwiki;britannica;cheng2012' if TUN0 == 1650 else 'enwiki;britannica', reason={1650: 'ruler of Xiamen from 1650 (S100 D6 a)', 1655: 'Prince of Yanping from 1655 (S100 D6 b)', 1661: 'Taiwan from 1661'}[TUN0])
note('R015840', 'Took Xiamen (1650); Prince of Yanping (1655); took Taiwan from the Dutch (1661–1662); died 23 June 1662', '取厦门（1650年）；受封延平王（1655年）；自荷兰人手中取台湾（1661—1662年）；卒于1662年6月23日', src='enwiki;britannica')
note('R015841', 'Prince of Yanping; renamed Dongdu as Dongning (1664); campaigned in Fujian (1674–1680)', '延平王；改东都为东宁（1664年）；出兵福建（1674—1680年）')
note('R015842', 'Put on the throne at 12 by Feng Xifan\'s coup (1681); surrendered to the Qing (1683)', '冯锡范政变后12岁即位（1681年）；降清（1683年）')
add(TUN, 'Zheng Kezang', '郑克臧', 1679, 1681, title='title.jianguo', role='head_of_government', nen='Zheng Jing\'s eldest son, Regent of the State while his father was on the mainland and after; killed in Feng Xifan\'s coup (1681)', nzh='郑经长子，其父出兵大陆期间及其后监国；冯锡范政变中被杀（1681年）')
add(TUN, 'Feng Xifan', '冯锡范', 1681, 1683, title='title.regent_shezheng', role='effective_ruler', nen='Zheng Keshuang\'s father-in-law, who ruled for the child prince until the surrender (1683)', nzh='郑克塽之岳父，代幼主执政至投降（1683年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, ideology, languages, ethnic groups; codes
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in [
        ('place.urasoe', 'Urasoe', '浦添', 'Urasoe', '浦添市', 'Urasoe Castle || ~Urasoe, Okinawa', 'Seat of the kings of Chūzan before Shuri (Urasoe gusuku)', '迁首里以前中山王之驻地（浦添城）', 'JPN'),
        ('place.nakijin', 'Nakijin', '今归仁', 'Nakijin', '今归仁村', 'Nakijin Castle || ~Nakijin, Okinawa', 'Nakijin gusuku, seat of the kings of Hokuzan', '今归仁城，北山王之驻地', 'JPN'),
        ('place.nanzan_gusuku', 'Shimajiri-Ōzato', '岛尻大里', 'Itoman', '系满市', 'Nanzan Castle || ~Itoman, Okinawa', 'Nanzan gusuku (Shimajiri-Ōzato), the seat of the kings of Nanzan in both editions of the Chūzan Seifu; Shimasoe-Ōzato is the other candidate', '南山城（岛尻大里），两版《中山世谱》所载南山王之驻地；岛添大里为另一说', 'JPN'),
        ('place.azuchi', 'Azuchi', '安土', 'Ōmihachiman', '近江八幡市', 'Azuchi Castle || ~Ōmihachiman', 'Oda Nobunaga\'s castle town on Lake Biwa (1576–1582)', '织田信长于琵琶湖畔之城下町（1576—1582年）', 'JPN'),
        ('place.osaka', 'Osaka', '大阪', 'Osaka', '大阪', 'Osaka Castle || ~Osaka', 'Hideyoshi\'s Osaka Castle (from 1583); he also held court at the Jurakudai in Kyoto and at Fushimi', '秀吉之大阪城（1583年起）；亦于京都聚乐第及伏见理政', 'JPN'),
        ('place.xiamen', 'Siming', '思明', 'Xiamen', '厦门', 'Xiamen', 'Xiamen (Amoy), renamed Siming ("Remember the Ming") by Koxinga (1655)', '厦门，郑成功改名思明州（1655年）'),
        ('place.xiangyang', 'Xiangyang', '襄阳', 'Xiangyang', '襄阳', 'Xiangyang', 'Li Zicheng\'s seat as King of Xinshun (1643), renamed Xiangjing', '李自成称新顺王之驻地（1643年），改称襄京'),
        ('place.xian', 'Xi\'an', '西安', 'Xi\'an', '西安', 'Xi\'an', 'The Ming city of Xi\'an, Li Zicheng\'s capital as Chang\'an (1644–1645)', '明代西安府城，李自成之都（称长安，1644—1645年）'),
        ('place.wuchang', 'Wuchang', '武昌', 'Wuhan', '武汉', 'Wuchang District || ~Wuhan', 'The Ming provincial capital of Huguang (now in Wuhan; not Sun Quan\'s Wuchang at Ezhou)', '明湖广省城（今武汉；非孙吴鄂州之武昌）'),
        ('place.zhaoqing', 'Zhaoqing', '肇庆', 'Zhaoqing', '肇庆', 'Zhaoqing', 'Where the Yongli Emperor was proclaimed (1646) and his court sat at times until 1650', '永历帝即位之地（1646年），至1650年朝廷屡驻于此'),
        ('place.anlong', 'Anlong', '安龙', 'Anlong County', '安龙县', 'Anlong County', 'Anlong (Ansong), where Sun Kewang held the Yongli court (1652–1656)', '安龙（安隆），孙可望挟永历朝廷驻跸之地（1652—1656年）'),
        ('place.kunming', 'Kunming', '昆明', 'Kunming', '昆明', 'Kunming', 'The Yongli court at Kunming (1656–1659)', '永历朝廷驻昆明（1656—1659年）')]:
    term(*args[:6], nen=args[6], nzh=args[7], country=args[8] if len(args) > 8 else 'CHN')
d.set_term('places', 'place.samdrubtse', en='Rinpung', zh='仁蚌', source='enwiki', reason='the legacy term named Samdrubtse but pointed to Rinbung (Rinpung dzong); Samdrubtse is place.samdrubtse_shigatse',
           note_en='Rinpung dzong in Rong, the home seat of the Rinpungpa (the ID is the legacy one)', note_zh='绒地仁蚌宗，仁蚌巴家族老家（ID沿用旧值）')
for pid_, req in [('place.samdrubtse', 'Rinbung County'), ('place.samdrubtse_shigatse', 'Shigatse Dzong || ~Shigatse'), ('place.shuri', 'Shuri Castle || ~Shuri, Okinawa'),
                  ('place.turpan', 'Turpan'), ('place.yarkent', 'Yarkant County || ~Yarkant'), ('place.ghulja', 'Yining'), ('place.edo_tokyo', 'Edo Castle || ~Tokyo'),
                  ('place.anping', 'Fort Zeelandia || ~Tainan'), ('place.xijing', 'Chengdu'), ('place.lhasa_lhasa', 'Lhasa'), ('place.hanseong', 'Seoul'), ('place.heian_kyo', 'Heian-kyō'),
                  ('place.fuzhou', 'Fuzhou'), ('place.beijing', 'Beijing'), ('place.nanjing', 'Nanjing'), ('place.gaegyeong', 'Kaesong')]:
    t_ = next((t for t in d.t['vocab/places'] if t['id'] == pid_), {})
    if not (t_.get('wikidata') or t_.get('lat')):
        d.request_wikidata('places', pid_, req)
for tid, en, zh, iso, glot, nen, nzh in [
        ('lang.central_okinawan', 'Central Okinawan', '冲绳语', 'ryu', 'cent2126', 'The language of Shuri and southern and central Okinawa (Uchinaaguchi)', '首里及冲绳中南部之语言（冲绳口）'),
        ('lang.kunigami', 'Kunigami', '国头语', 'xug', 'kuni1268', 'Northern Okinawan, spoken around Nakijin', '冲绳北部语，通行于今归仁一带')]:
    d.add_term('languages', id=tid, en=en, zh=zh, parent='lang.ryukyuan', level='language', iso639_3=iso, glottocode=glot, note_en=nen, note_zh=nzh, source='enwiki;glottolog')
    d.request_wikidata('languages', tid, en + ' language' if tid == 'lang.kunigami' else 'Okinawan language')
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
ALL = tuple(dict.fromkeys((JOS, CHU, RYU, HOK, NAN, RIN, TSA, TUR, YAR, AZU, EDO, TUN, DZU, KHO, SHUN, XI, SMING)))
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and (not r['start'] or not r['source']):
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source='enwiki')
R0 = 1355 if ONE else 1429
# ethnic groups
ETH = [(JOS, 'eth.korean', 'The Yi (Jeonju Yi) royal house', '全州李氏王室', 1392, 1905),
       (RYU, 'eth.ryukyuan', 'The Satto line, then the First and Second Shō dynasties' if ONE else 'The First and Second Shō dynasties', '察度王统，后为第一、第二尚氏' if ONE else '第一、第二尚氏', R0, RYU_END),
       (HOK, 'eth.ryukyuan', 'The Haniji line of Nakijin', '今归仁之怕尼芝王统', 1383, 1416),
       (NAN, 'eth.ryukyuan', 'The Ōzato line', '大里王统', 1380, 1429),
       (RIN, 'eth.tibetan', 'The Rinpung family (the Ger clan)', '仁蚌家族', 1435, 1565),
       (TSA, 'eth.tibetan', 'Karma Tseten\'s family (Zhingshakpa)', '辛厦巴家族', 1565, 1642),
       (TUR, 'eth.mongol', 'The Chagatayid khans, Turkicised Moghuls, over Uyghur oasis people', '突厥化之察合台系蒙兀儿汗，统治畏兀儿绿洲居民', 1487, 1570),
       (YAR, 'eth.mongol', 'The Chagatayid khans, Turkicised Moghuls, over the Turki oasis people', '突厥化之察合台系蒙兀儿汗，统治绿洲突厥语居民', 1514, YAR_END),
       (AZU, 'eth.yamato', 'The Oda and Toyotomi houses', '织田氏与丰臣氏', 1573, AZU_END),
       (EDO, 'eth.yamato', 'The Tokugawa house', '德川氏', EDO0, 1868),
       (TUN, 'eth.han', 'The Zheng family of Nan\'an, Fujian', '福建南安郑氏', TUN0, 1683),
       (DZU, 'eth.oirats', 'The Choros (Dzungar) princes', '绰罗斯（准噶尔）诸台吉', 1634, 1757),
       (KHO, 'eth.oirats', 'Güshi Khan\'s Khoshut house, beside the Tibetan Gelug hierarchy', '固始汗之和硕特家族，与藏族格鲁派教团并立', KHO0, 1717),
       (SHUN, 'eth.han', 'Li Zicheng and his commanders', '李自成及其将领', 1643, 1646),
       (XI, 'eth.han', 'Zhang Xianzhong and his commanders', '张献忠及其将领', 1643, 1647),
       (SMING, 'eth.han', 'The Zhu house', '朱氏', 1644, 1662)]
if not ONE:
    ETH.append((CHU, 'eth.ryukyuan', 'The Satto line, then the First Shō', '察度王统，后为第一尚氏', 1355, 1429))
for pid, eth, en, zh, s, e in ETH:
    att(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', en, zh, cert='probable' if pid in (HOK, NAN) else '')
# languages
LIT = ('Written administration in Literary Chinese', '以文言文书面行政')
LANG = [(JOS, 'lang.literary_chinese', 'true', 'Written administration in Literary Chinese (hanmun)', '以汉文书面行政', 1392, 1905),
        (JOS, 'lang.middle_korean', 'false', 'Spoken language of the court; Hangul promulgated 1446', '朝廷口语；1446年颁训民正音', 1392, 1600),
        (JOS, 'lang.korean', 'false', 'Spoken language of the court (Early Modern Korean); Hangul for official documents from 1894', '朝廷口语（近代朝鲜语）；1894年起公文用韩文', 1600, 1905),
        (RYU, 'lang.central_okinawan', 'true', 'Language of the Shuri court', '首里朝廷之语言', R0, RYU_END),
        (RYU, 'lang.literary_chinese', 'false', 'Diplomacy with China and Korea, through the Chinese of Kume', '经久米华人处理对华、对朝外交', R0, RYU_END),
        (RYU, 'lang.japanese', 'false', 'Royal edicts and inscriptions in Japanese kana (sōrōbun)', '王府辞令与碑文用日文假名（候文）', 1429, RYU_END),
        (HOK, 'lang.kunigami', 'true', 'Language of northern Okinawa', '冲绳北部之语言', 1383, 1416),
        (NAN, 'lang.central_okinawan', 'true', 'Language of southern Okinawa', '冲绳南部之语言', 1380, 1429),
        (RIN, 'lang.classical_tibetan', 'true', 'Written and court language', '书面与朝廷语言', 1435, 1565),
        (TSA, 'lang.classical_tibetan', 'true', 'Written and court language; Karma Tenkyong\'s law code', '书面与朝廷语言；噶玛丹迥旺波之法典', 1565, 1642),
        (TUR, 'lang.chagatai_turkic', 'true', 'Turkic language of the khans and their subjects', '诸汗及其臣民之突厥语', 1487, 1570),
        (TUR, 'lang.persian', 'false', 'Written language of chancery and literature', '公文与文学之书面语', 1487, 1570),
        (YAR, 'lang.chagatai_turkic', 'true', 'Court language: Abdurashid Khan\'s court poetry and the Twelve Muqam', '宫廷语言：阿不都拉失德汗之宫廷诗歌与十二木卡姆', 1514, YAR_END),
        (YAR, 'lang.persian', 'false', 'Written language of chancery and historiography (Tarikh-i Rashidi, 1546)', '公文与史学之书面语（《拉失德史》，1546年）', 1514, YAR_END),
        (AZU, 'lang.japanese', 'true', 'Language of the court and the warrior houses', '朝廷与武家之语言', 1573, AZU_END),
        (EDO, 'lang.japanese', 'true', 'Language of the court and the shogunate; kanbun for scholarship and diplomacy', '朝廷与幕府之语言；学术与外交用汉文', EDO0, 1868),
        (TUN, 'lang.literary_chinese', 'true', *LIT, TUN0, 1683),
        (TUN, 'lang.southern_min', 'false', 'Hokkien, the spoken language of the Zheng court and the settlers', '闽南语，郑氏朝廷与移民之口语', TUN0, 1683),
        (DZU, 'lang.oirat', 'true', 'Written in the Clear Script from 1648', '1648年起以托忒文书写', 1634, 1757),
        (KHO, 'lang.classical_tibetan', 'true', 'Language of the Ganden Phodrang\'s administration', '甘丹颇章行政语言', max(KHO0, 1642), 1717),
        (KHO, 'lang.oirat', 'false', 'Language of the Khoshut khans and their followers', '和硕特汗及其部众之语言', KHO0, 1717),
        (SHUN, 'lang.literary_chinese', 'true', *LIT, 1643, 1646), (SHUN, 'lang.chinese', 'false', 'Spoken court language', '朝廷口语', 1643, 1646),
        (XI, 'lang.literary_chinese', 'true', *LIT, 1643, 1647), (XI, 'lang.chinese', 'false', 'Spoken court language', '朝廷口语', 1643, 1647),
        (SMING, 'lang.literary_chinese', 'true', *LIT, 1644, 1662), (SMING, 'lang.chinese', 'false', 'Spoken court language (Mandarin)', '朝廷口语（官话）', 1644, 1662)]
if not ONE:
    LANG += [(CHU, 'lang.central_okinawan', 'true', 'Language of the court at Urasoe and Shuri', '浦添与首里朝廷之语言', 1355, 1429),
             (CHU, 'lang.literary_chinese', 'false', 'Diplomacy with China, through the Chinese of Kume', '经久米华人处理对华外交', 1372, 1429)]
for pid, lang, p, en, zh, s, e in LANG:
    att(pid, 'language', lang, 'official', s, e, p, en, zh, cert='probable' if pid in (HOK, NAN) or lang in ('lang.oirat',) else '')
# religion and ideology
RITES = ('The state rites of a Chinese-style court', '汉式朝廷之国家祭祀')
REL = [(RYU, 'rel.ryukyuan_religion', 'true', 'The priestesses (noro) under the high priestess Kikoe-ōgimi, organised by Shō Shin', '尚真整顿之祝女（noro）制度，以闻得大君为首', R0, RYU_END, ''),
       (RYU, 'rel.buddhism', 'false', 'Zen Buddhism at court (Engaku-ji, 1492)', '宫廷禅宗（圆觉寺，1492年）', 1429, RYU_END, ''),
       (HOK, 'rel.ryukyuan_religion', 'true', 'The native cult of the gusuku', '城寨之本土信仰', 1383, 1416, 'probable'),
       (NAN, 'rel.ryukyuan_religion', 'true', 'The native cult of the gusuku', '城寨之本土信仰', 1380, 1429, 'probable'),
       (RIN, 'rel.vajrayana_buddhism', 'true', 'Patrons of the Karma Kagyu (the Karmapa and Shamarpa) and of Sakya scholarship', '噶玛噶举（噶玛巴、夏玛巴）与萨迦学术之施主', 1435, 1565, ''),
       (TSA, 'rel.vajrayana_buddhism', 'true', 'Patrons of the Karma Kagyu against the Gelug', '噶玛噶举之施主，与格鲁派对立', 1565, 1642, ''),
       (TUR, 'rel.sunni_islam', 'true', 'Islam of the khans; the conquest of Buddhist Hami (1513)', '诸汗之伊斯兰教；攻取信佛之哈密（1513年）', 1487, 1570, ''),
       (YAR, 'rel.sunni_islam', 'true', 'Hanafi Islam with the Naqshbandi khojas (Ishaq Wali from c. 1591, Afaq Khoja)', '哈乃斐派伊斯兰教与纳克什班迪和卓（伊斯哈克·瓦里约1591年起、阿帕克和卓）', 1514, YAR_END, ''),
       (AZU, 'rel.shinbutsu_shugo', 'true', 'Combined kami and Buddhist cults; Nobunaga crushed the Enryaku-ji (1571) and the Ikkō leagues', '神佛习合；信长焚延历寺（1571年）、镇压一向一揆', 1573, AZU_END, ''),
       (EDO, 'rel.shinbutsu_shugo', 'true', 'Combined kami and Buddhist cults; temple registration of every household; Christianity banned (1614)', '神佛习合；寺请制度登记全民；禁基督教（1614年）', EDO0, 1868, ''),
       (DZU, 'rel.vajrayana_buddhism', 'true', 'Gelug Buddhism, accepted by the Oirats in 1615–1616; Galdan trained as a lama in Tibet', '格鲁派佛教，卫拉特于1615—1616年皈依；噶尔丹曾于西藏为喇嘛', 1634, 1757, ''),
       (KHO, 'rel.vajrayana_buddhism', 'true', 'The Gelug order, whose head the Dalai Lama ruled Tibet under the Khoshut kings', '格鲁派，其首领达赖喇嘛在和硕特王护持下统治西藏', KHO0, 1717, ''),
       (SHUN, 'rel.chinese_folk_religion', 'true', *RITES, 1644, 1646, 'probable'),
       (XI, 'rel.chinese_folk_religion', 'true', *RITES, 1644, 1647, 'probable'),
       (SMING, 'rel.chinese_folk_religion', 'true', *RITES, 1644, 1662, '')]
if not ONE:
    REL.append((CHU, 'rel.ryukyuan_religion', 'true', 'The native cult of the priestesses', '祝女之本土信仰', 1355, 1429, ''))
for pid, rel, p, en, zh, s, e, cert in REL:
    att(pid, 'religion', rel, 'official', s, e, p, en, zh, cert=cert)
CONF = ('Neo-Confucian orthodoxy (Zhu Xi) and civil examinations', '以朱子学为正统，开科取士')
for pid, en, zh, s, e, cert in [(JOS, *CONF, 1392, 1905, ''),
                                (EDO, 'Neo-Confucianism (the Hayashi school) as the shogunate\'s learning; the Kansei ban on heterodoxy (1790)', '朱子学（林家）为幕府官学；宽政异学之禁（1790年）', EDO0, 1868, ''),
                                (SMING, *CONF, 1644, 1662, ''), (TUN, 'A Confucian temple and examinations on Taiwan (1666)', '于台湾建孔庙、开科取士（1666年）', TUN0, 1683, ''),
                                (SHUN, 'Civil examinations held at Xiangyang and Xi\'an', '于襄阳、西安开科取士', 1643, 1646, 'probable'),
                                (XI, 'Civil examinations held at Chengdu', '于成都开科取士', 1644, 1647, 'probable')]:
    att(pid, 'ideology', 'ideo.confucianism', 'official', s, e, 'true', en, zh, cert=cert)
# government type (Appendix B)
DUAL_J = ('The emperor\'s court in Kyoto beside the warrior government, which held real power', '京都天皇朝廷与掌握实权之武家政权并存')
gov(JOS, 'gov.mon.absolute', 1392, 1905, 'true', 'Kings ruling through the State Council and the six ministries, checked by the censorate; regencies of queen dowagers and the consort clans\' dominance (1800–1863)', '国王以议政府与六曹统治，受台谏制约；大妃垂帘与外戚势道（1800—1863年）', src='enwiki;britannica')
gov(RYU, 'gov.mon.absolute', R0, RYU_END, 'true', 'Kings at Shuri with the council of three ministers (sanshikan); the lords (aji) moved to Shuri under Shō Shin', '首里国王与三司官；尚真时诸按司移居首里')
for pid, s, e in [(HOK, 1383, 1416), (NAN, 1380, 1429)] + ([] if ONE else [(CHU, 1355, 1429)]):
    gov(pid, 'gov.mon.feudal', s, e, 'true', 'A paramount lord (aji) styled king by the Ming, over other gusuku lords with their own retainers', '受明封王之大按司，统辖自有家臣之诸城按司', cert='probable')
gov(RIN, 'gov.mon.feudal', 1435, 1565, 'true', 'Hereditary princes ruling Tsang through dzong governors, nominally under the Phagmodrupa gongma', '世袭王公以宗本统治后藏，名义上奉帕竹贡玛')
gov(TSA, 'gov.mon.absolute', 1565, 1642, 'true', 'Kings of Tsang ruling through dzong governors; Karma Tenkyong\'s law code (the Sixteen Codes)', '藏巴王以宗本统治；噶玛丹迥旺波之《十六法典》')
gov(TUR, 'gov.mon.absolute', 1487, 1570, 'true', 'Chagatayid khans with Moghul amirs and oasis begs', '察合台系汗与蒙兀儿异密、绿洲伯克')
gov(YAR, 'gov.mon.absolute', 1514, YAR_END, 'true', 'Chagatayid khans with princes governing the oasis cities (Kashgar, Khotan, Aksu, Turpan)', '察合台系汗，宗王分治绿洲诸城（喀什噶尔、和阗、阿克苏、吐鲁番）')
gov(AZU, 'gov.mon.dual', 1573, AZU_END, 'true', 'The emperor\'s court beside the hegemon (Nobunaga, Hideyoshi), who held real power without the shogun title', '天皇朝廷与掌握实权而不称将军之霸主（信长、秀吉）并存', src='enwiki;britannica')
gov(EDO, 'gov.mon.dual', EDO0, 1868, 'true', *DUAL_J, src='enwiki;britannica')
gov(TUN, 'gov.mon.absolute', TUN0, 1683, 'true', 'Princes of Yanping ruling with Ming-style offices under the nominal Yongli era', '延平王以明制官署统治，名义上奉永历年号')
gov(DZU, 'gov.confed.tribal', 1634, 1757, 'true', 'Khanate: the khong tayiji over the Oirat ulus and otog, with the Mongol–Oirat Code (1640)', '汗国：浑台吉统领卫拉特诸兀鲁思与鄂托克，行《蒙古—卫拉特法典》（1640年）')
gov(KHO, 'gov.mon.dual', KHO0, 1717, 'true', 'The Khoshut khan as king and protector beside the Dalai Lama\'s government (Ganden Phodrang) and its desi', '和硕特汗为王与护法，与达赖喇嘛之政府（甘丹颇章）及第悉并存', src='enwiki;britannica')
gov(SHUN, 'gov.mon.absolute', 1643, 1646, 'true', 'Li Zicheng\'s court with renamed Ming offices', '李自成之朝廷，改易明朝官名')
gov(XI, 'gov.mon.absolute', 1643, 1647, 'true', 'Zhang Xianzhong\'s court at Chengdu', '张献忠之成都朝廷')
gov(SMING, 'gov.mon.absolute', 1644, 1652, 'true', 'Ming emperors with their grand secretaries and generals', '明朝皇帝与内阁、诸将')
gov(SMING, 'gov.mon.dual', 1652, 1657, 'false', 'Sun Kewang held the emperor at Anlong and ruled in his name', '孙可望挟永历帝于安龙并以其名义执政')
gov(SMING, 'gov.mon.absolute', 1657, 1662, 'false', 'The emperor with Li Dingguo and his court in Yunnan and Burma', '永历帝与李定国及其朝廷，在云南与缅甸')
# capitals
cap(JOS, 'place.gaegyeong', 1392, 1394, nen='The Goryeo capital, until the move to Hanseong', nzh='高丽旧都，至迁都汉城')
cap(JOS, 'place.hanseong', 1394, 1905, primary='true', nen='Hanseong (Hanyang); the court returned to Gaegyeong in 1399–1405', nzh='汉城（汉阳）；1399—1405年朝廷一度还都开京', src='enwiki;britannica')
if ONE:
    cap(RYU, 'place.urasoe', 1355, 1406, nen='Urasoe gusuku, seat of the kings of Chūzan', nzh='浦添城，中山王之驻地')
    cap(RYU, 'place.shuri', 1406, RYU_END, primary='true', nen='Shuri Castle, the royal seat from Shō Hashi', nzh='首里城，自尚巴志起为王都')
else:
    cap(CHU, 'place.urasoe', 1355, 1406, primary='true', nen='Urasoe gusuku', nzh='浦添城')
    cap(CHU, 'place.shuri', 1406, 1429, nen='Shuri Castle, from Shō Hashi', nzh='首里城，自尚巴志起')
    cap(RYU, 'place.shuri', 1429, RYU_END, primary='true', nen='Shuri Castle', nzh='首里城')
cap(HOK, 'place.nakijin', 1383, 1416, primary='true', cert='probable')
cap(NAN, 'place.nanzan_gusuku', 1380, 1429, primary='true', cert='disputed', nen='Shimajiri-Ōzato (Nanzan gusuku) in the Chūzan Seifu; Shimasoe-Ōzato is the other candidate', nzh='《中山世谱》作岛尻大里（南山城）；岛添大里为另一说')
cap(RIN, 'place.samdrubtse_shigatse', 1435, 1565, primary='true', nen='Samdrubtse (Shigatse), taken in 1435', nzh='桑珠孜（日喀则），1435年取得')
cap(RIN, 'place.samdrubtse', 1435, 1565, role='secondary', nen='Rinpung in Rong, the family seat', nzh='绒地仁蚌，家族驻地')
cap(TSA, 'place.samdrubtse_shigatse', 1565, 1642, primary='true')
cap(TUR, 'place.turpan', 1487, 1570, primary='true')
cap(YAR, 'place.yarkent', 1514, YAR_END, primary='true', src='enwiki;britannica')
cap(AZU, 'place.heian_kyo', 1573, AZU_END, primary='true', role='official', nen='The imperial capital', nzh='皇都')
cap(AZU, 'place.azuchi', 1576, 1582, nen='Nobunaga\'s Azuchi Castle', nzh='信长之安土城', src='enwiki;britannica')
cap(AZU, 'place.osaka', 1583, AZU_END, nen='Hideyoshi\'s Osaka Castle (also the Jurakudai in Kyoto and Fushimi)', nzh='秀吉之大阪城（亦有京都聚乐第与伏见）', src='enwiki;britannica')
cap(EDO, 'place.edo_tokyo', EDO0, 1868, primary='true', nen='Edo Castle, seat of the shogunate', nzh='江户城，幕府所在', src='enwiki;britannica')
cap(EDO, 'place.heian_kyo', EDO0, 1868, role='secondary', nen='The imperial capital, Kyoto', nzh='皇都京都')
if TUN0 < 1661:
    cap(TUN, 'place.xiamen', TUN0, 1661, nen='Xiamen (Siming from 1655) and Jinmen', nzh='厦门（1655年起称思明州）与金门')
cap(TUN, 'place.anping', 1661, 1683, primary='true', nen='Fort Zeelandia (Anping) and Chengtian (Tainan)', nzh='热兰遮城（安平）与承天府（台南）', src='enwiki;britannica')
cap(DZU, 'place.ghulja', 1634, 1757, primary='true', cert='probable', nen='The khans\' camps in the Ili valley; Erdeni Batur\'s first seat was on the Emil', nzh='伊犁河谷之汗帐；巴图尔珲台吉初居额敏河')
cap(KHO, 'place.lhasa_lhasa', max(KHO0, 1642), 1717, primary='true', nen='Seat of the Dalai Lama\'s government; Güshi Khan camped at Dam (Damxung) north of Lhasa', nzh='达赖喇嘛政府所在；固始汗驻牧拉萨以北之当雄', src='enwiki;britannica')
cap(KHO, 'place.itinerant', KHO0, 1717, role='secondary', nen='The Khoshut camps in Kokonor', nzh='青海和硕特诸部之营帐')
cap(SHUN, 'place.xiangyang', 1643, 1644, nen='Xiangjing', nzh='襄京')
cap(SHUN, 'place.xian', 1644, 1645, primary='true', nen='Xi\'an, renamed Chang\'an (Xijing)', nzh='西安，改称长安（西京）')
cap(SHUN, 'place.beijing', 1644, 1644, nen='April–June 1644', nzh='1644年4—6月')
cap(XI, 'place.wuchang', 1643, 1644, nen='King of the West at Wuchang', nzh='于武昌称西王')
cap(XI, 'place.xijing', 1644, 1647, primary='true', nen='Chengdu, renamed Xijing', nzh='成都，改称西京')
cap(SMING, 'place.nanjing', 1644, 1645, primary='true', nen='The Hongguang court', nzh='弘光朝廷', src='enwiki;britannica')
cap(SMING, 'place.fuzhou', 1645, 1646, nen='The Longwu court', nzh='隆武朝廷', src='enwiki;britannica')
cap(SMING, 'place.zhaoqing', 1646, 1650, nen='The Yongli court, with stays at Guilin and Nanning', nzh='永历朝廷，亦驻桂林、南宁')
cap(SMING, 'place.anlong', 1652, 1656)
cap(SMING, 'place.kunming', 1656, 1659)
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (the a4_coverage.py method)
CODES = {JOS: 'KOR;PRK', YAR: 'CHN;TJK', DZU: 'CHN;KAZ;KGZ;TJK', TUN: 'TWN;CHN' if TUN0 == 1650 else 'TWN'}
for pid in ALL:
    if pid in CODES:
        d.set_polity(pid, present_day_codes=CODES[pid], source='cliopatria;naturalearth')
    else:
        d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
for frm, to, s, e, cert, en, zh in [
        (JOS, MING, 1401, 1637, 'probable', 'Tributary from 1392 and invested by the Ming from 1401 (Taejong); Joseon kept its own army, revenue and diplomacy with Japan. ', '1392年起朝贡、1401年起受明册封（太宗）；朝鲜自有军队、财政与对日外交。'),
        (JOS, QING, 1637, 1895, 'probable', 'Tributary of the Qing after the surrender at Samjeondo (1637) until the Treaty of Shimonoseki (1895); the Qing intervention of 1882–1894 is noted in the span. ', '三田渡投降（1637年）后为清朝贡国，至《马关条约》（1895年）；1882—1894年清朝干预载于存续区间注释。'),
        (CHU, MING, 1372, 1429 if not ONE else min(RYU_END, 1644), 'probable', 'Tributary from Satto\'s first mission (1372); the kings were invested as King of Chūzan of the State of Ryukyu. ', '自察度首次入贡（1372年）起为朝贡国；诸王受封“琉球国中山王”。'),
        (HOK, MING, 1383, 1416, 'probable', 'Tribute missions of the Kings of Sanhoku (1383–1416). ', '山北王朝贡（1383—1416年）。'),
        (NAN, MING, 1380, 1429, 'probable', 'Tribute missions of the Kings of Sannan (1380–1429). ', '山南王朝贡（1380—1429年）。'),
        (RIN, PHAG, 1435, 1565, 'probable', 'The Rinpung princes nominally served the Phagmodrupa gongma while ruling Tsang with their own army; Tsokye Dorje was regent at Nêdong (1491–1499). ', '仁蚌王公名义上奉帕竹贡玛，而以自有军队统治后藏；措杰多吉曾于乃东摄政（1491—1499年）。')]:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki', note_en=en + NOM[0], note_zh=zh + NOM[1])
if not ONE:
    d.add_relation(RYU, MING, 'vassal_of', start=1429, end=min(RYU_END, 1644), certainty='probable', source='enwiki', note_en='Tributary of the Ming. ' + NOM[0], note_zh='明朝朝贡国。' + NOM[1])
if RYU_END > 1609:
    d.add_relation(RYU, QING, 'vassal_of', start=1654, end=1875, certainty='probable', source='enwiki', note_en='Tributary of the Qing (investiture 1654) beside its vassalage to Satsuma; Japan banned the tribute in 1875. ' + NOM[0], note_zh='清朝朝贡国（1654年受封），同时为萨摩之附庸；1875年日本禁其朝贡。' + NOM[1])
if YAR_END == 1705:
    d.add_relation(YAR, DZU, 'vassal_of', start=1680, end=1705, certainty='probable', source='enwiki', note_en='Khans and khojas installed and removed by the Dzungars, with tribute and hostages at Ili (S100 D3 b)', note_zh='诸汗与和卓由准噶尔废立，纳贡并质子于伊犁（S100 D3 b）')
if TUN0 < 1662:
    d.add_relation(TUN, SMING, 'vassal_of', start=TUN0, end=1662, certainty='probable', source='enwiki;britannica', note_en='Koxinga served the Yongli court in name (Prince of Yanping 1655) and used its era, but ruled with his own army, fleet and revenue. ' + NOM[0], note_zh='郑成功名义上奉永历朝廷（1655年封延平王）并用其年号，而以自有军队、水师与财源统治。' + NOM[1])
d.add_relation(KHO, QING, 'vassal_of', start=1697, end=1717, certainty='disputed', source='enwiki', note_en='The Kokonor Khoshut princes submitted to the Kangxi Emperor (1697), and Lhazang Khan ruled with Qing approval (1705–1709); enwiki calls the khanate a nominal vassal of the Qing. ' + NOM[0], note_zh='青海和硕特诸台吉归附康熙帝（1697年），拉藏汗得清朝认可执政（1705—1709年）；英文维基称汗国为清之名义藩属。' + NOM[1])
MERGE_REL = [(HOK, CHU, 1416, 'Shō Hashi of Chūzan took Nakijin (1416)', '中山尚巴志攻取今归仁（1416年）', 'enwiki'),
             (NAN, CHU if not ONE else RYU, 1429, 'Shō Hashi took the Nanzan castle (1429)', '尚巴志攻取南山城（1429年）', 'enwiki'),
             (TUR, YAR, 1570, 'The Yarkent army under Abduraim Sultan took Turpan and captured Muhammad Khan (1570)', '叶尔羌阿不都拉因速檀率军取吐鲁番、俘马黑麻汗（1570年）', 'enwiki'),
             (DZU, QING, 1757, 'The Qing conquered Dzungaria and destroyed the Dzungars (1755–1758)', '清朝征服准噶尔并屠灭其众（1755—1758年）', 'enwiki;britannica'),
             (TUN, QING, 1683, 'Zheng Keshuang surrendered after the battle of Penghu (1683)', '澎湖之战后郑克塽投降（1683年）', 'enwiki;britannica'),
             (SHUN, SMING, 1646, 'The remnant Shun armies under Li Zijing and Li Guo submitted to the Southern Ming (1645–1646)', '大顺余部在李自敬、李过率领下归附南明（1645—1646年）', 'enwiki')]
if YAR_END == 1705:
    MERGE_REL.append((YAR, DZU, 1705, 'The last khan fell (1705) and the khojas ruled under the Dzungars', '末代汗败亡（1705年），诸和卓在准噶尔治下统治', 'enwiki'))
else:
    MERGE_REL.append((YAR, DZU, 1680, 'Galdan conquered the khanate (1678–1680); the khans installed afterwards were Dzungar appointees (S100 D3 a)', '噶尔丹征服汗国（1678—1680年）；此后诸汗为准噶尔所立（S100 D3 a）', 'enwiki'))
for frm, to, y, en, zh, src in MERGE_REL:
    d.add_relation(frm, to, 'merged_into', start=y, source=src, note_en=en, note_zh=zh)
for frm, to, y, en, zh in [(TSA, KHO, 1642, 'Güshi Khan captured Shigatse and deposed Karma Tenkyong (1642)', '固始汗攻陷日喀则、废噶玛丹迥旺波（1642年）')] + ([] if ONE else [(CHU, RYU, 1429, 'Shō Hashi united Okinawa (1429)', '尚巴志统一冲绳（1429年）')]):
    d.add_relation(frm, to, 'succeeded_by', start=y, source='enwiki;britannica', note_en=en, note_zh=zh)
for r in d.t['relations']:
    key = (r['from_id'], r['to_id'], r['type'])
    txt = {(RIN, TSA, 'succeeded_by'): (1565, 'Karma Tseten defeated Ngawang Jigme Drakpa (1565)', '辛厦巴击败阿旺晋美扎巴（1565年）'),
           (AZU, EDO, 'succeeded_by'): (EDO0, 'Tokugawa Ieyasu won at Sekigahara (1600) and became shogun (1603)', '德川家康胜于关原（1600年），任将军（1603年）'),
           (EDO, EMPJ, 'succeeded_by'): (1868, 'Restoration of imperial rule (1868)', '王政复古（1868年）'),
           (TUN, SMING, 'claims_succession_of'): ('', 'The Zheng kept the Yongli era until 1683', '郑氏沿用永历年号至1683年'),
           (MURO, AZU, 'succeeded_by'): (1573, 'Oda Nobunaga drove Ashikaga Yoshiaki from Kyoto (1573)', '织田信长将足利义昭逐出京都（1573年）'),
           (MOGH, TUR, 'succeeded_by'): (1487, 'Ahmad Alaq took the eastern part on Yunus Khan\'s death (1487)', '羽奴思汗卒后阿黑麻据东部（1487年）'),
           (OIR, DZU, 'succeeded_by'): (1634, 'Erdeni Batur, son of Khara Khula, founded the Dzungar Khanate (1634)', '哈喇忽剌之子巴图尔珲台吉建准噶尔汗国（1634年）'),
           (MING, SHUN, 'succeeded_by'): (1644, 'Li Zicheng took Beijing (1644)', '李自成攻陷北京（1644年）'),
           (MING, SMING, 'succeeded_by'): (1644, 'The Ming princes continued in the south (1644; R3)', '明室诸王于南方延续（1644年；R3）')}.get(key)
    if txt and (r['start'] != str(txt[0]) or r['note_en'] != txt[1]):
        r['start'], r['note_en'], r['note_zh'] = str(txt[0]), txt[1], txt[2]
        r['source'] = r['source'] or 'enwiki'
        d._touch('relations'); d._note('set_relation', r['from_id'], f"{r['from_id']} {r['type']} {r['to_id']}: start and note checked (S100)", 'enwiki')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
d.add_source('niph_kito', 'National Institute of Public Health (Japan), MHLW research grant report 2016 (201604002A): table of Japan\'s population after Kito Hiroshi (1280–1975), e.g. 31,279 thousand in 1721, 32,626 thousand in 1828, 32,297 thousand in 1846',
             'https://mhlw-grants.niph.go.jp/system/files/2016/161021/201604002A_upload/201604002A0004.pdf', '2026-11-09', 'Read through the search extract')
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(ids, spec):
    assert len(ids) == len(spec), (ids, len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
POPE = ('Population estimate: no count survives', '人口估计：无户口留存')
TIB = ('Cliopatria draws only a generic "Tibet" (about 1,546) over the whole plateau, so the area is an estimate', 'Cliopatria仅绘整个高原之泛称“西藏”（约154.6万），故面积为估计')
JP = ('Kito\'s estimates (enwiki; NIPH table)', '鬼头宏之估计（英文维基；日本国立保健医疗科学院表）')
rows(PH[JOS], [(235.0, 1550, *G, 9.2, 1500, *E_, f'{CL}: 1516–1571 snapshot (Joseon reached the Yalu and Tumen in the 1440s). Population: enwiki 9.2 million (1500); Lee Young-hoon\'s series (5.55 million in 1392, 18.38 million in 1810) implies about 10 million by 1590, so the peak lies near the B/C line.',
                'Cliopatria（gis）：1516—1571年快照（1440年代拓至鸭绿江、图们江）。人口：英文维基作920万（1500年）；李荣薰之序列（1392年555万，1810年1838万）推算1590年前后约1000万，故峰值近B/C分界。'),
               (235.0, 1610, *G, 11.0, 1600, *E_, f'{CL}: 1600–1621 snapshot (the 1595–1599 snapshot, 203.4, shows the Japanese occupation of the south). Population: enwiki 11 million (1600).', 'Cliopatria（gis）：1600—1621年快照（1595—1599年快照为20.34万，示日军占据南部）。人口：英文维基作1100万（1600年）。'),
               (231.7, 1700, *G, 13.5, 1700, *E_, f'{CL}: 1640–1859 snapshot. Population: enwiki 13.5 million (1700).', 'Cliopatria（gis）：1640—1859年快照。人口：英文维基作1350万（1700年）。'),
               (231.7, 1780, *G, 18.0, 1800, 'derived', 'lee_yh2019', 'disputed', f'{CL}: 1640–1859 snapshot. Population: from Lee Young-hoon\'s 18.38 million for 1810, slightly earlier.', 'Cliopatria（gis）：1640—1859年快照。人口：据李荣薰1810年1838万之数略推前。'),
               (231.7, 1830, *G, 18.38, 1810, 'published', 'lee_yh2019', 'disputed', f'{CL}: 1640–1859 snapshot. Population: Lee Young-hoon 18.38 million (1810).', 'Cliopatria（gis）：1640—1859年快照。人口：李荣薰作1838万（1810年）。'),
               (231.8, 1880, *G, 16.0, 1889, *E_, f'{CL}: 1860–1894 snapshot. Population: enwiki 16 million (1889).', 'Cliopatria（gis）：1860—1894年快照。人口：英文维基作1600万（1889年）。'),
               (231.7, 1902, *G, 17.08, 1900, *E_, f'{CL}: "Korean Empire" 1900–1904 snapshot. Population: enwiki 17.08 million (1900).', 'Cliopatria（gis）：“大韩帝国”1900—1904年快照。人口：英文维基作1708.2万（1900年）。')])
RYUM_C = [(0.6, 1380, *G, 0.05, 1380, *E_, f'{CL}: "Chüzan" 1314–1401 snapshot (central Okinawa). {POPE[0]}.', 'Cliopatria（gis）：“中山”1314—1401年快照（冲绳中部）。人口估计。'),
          (2.1, 1425, *G, 0.08, 1425, *E_, f'{CL}: "Chüzan" 1422–1428 snapshot (with Hokuzan). {POPE[0]}.', 'Cliopatria（gis）：“中山”1422—1428年快照（含北山）。人口估计。')]
RYUM = [(2.2, 1450, *G, 0.1, 1450, *E_, f'{CL}: 1429–1496 snapshot (Okinawa). {POPE[0]}.', 'Cliopatria（gis）：1429—1496年快照（冲绳）。人口估计。'),
        (2.6, 1510, *G, 0.12, 1510, *E_, f'{CL}: 1497–1518 snapshot (with Yaeyama and Miyako). {POPE[0]}.', 'Cliopatria（gis）：1497—1518年快照（含八重山、宫古）。人口估计。'),
        (3.1, 1600, 'estimate', 'britannica', 'probable', 0.17, 1600, *E_, f'Area: all the Ryukyu Islands from Amami to Yonaguni (Britannica: 3,090 km²), held until 1609; Cliopatria\'s polygons end in 1520. {POPE[0]}.', '面积：自奄美至与那国之琉球全部岛屿（大英百科：3090平方公里），至1609年；Cliopatria多边形止于1520年。人口估计。')]
if RYU_END >= 1872:
    RYUM.append((2.28, 1750, 'estimate', 'enwiki', 'probable', 0.2, 1800, *E_, f'Area: Okinawa and the Sakishima islands without Amami (the later Okinawa Prefecture, 2,281 km²). {POPE[0]}.', '面积：不含奄美之冲绳与先岛诸岛（即后之冲绳县，2281平方公里）。人口估计。'))
if RYU_END == 1879:
    RYUM.append((2.28, 1875, 'estimate', 'enwiki', 'probable', 0.31, 1875, *E_, 'Area: the later Okinawa Prefecture. Population estimate before the first prefectural count.', '面积：即后之冲绳县。人口：首次县统计前之估计。'))
if ONE:
    rows(PH[RYU], RYUM_C + RYUM)
else:
    rows(PH[CHU], RYUM_C); rows(PH[RYU], RYUM)
rows(PH[HOK], [(1.3, 1400, *G, 0.02, 1400, *E_, f'{CL}: "Hokuzan" 1314–1414 snapshot (northern Okinawa). {POPE[0]}.', 'Cliopatria（gis）：“北山”1314—1414年快照（冲绳北部）。人口估计。')])
rows(PH[NAN], [(0.3, 1400, *G, 0.03, 1400, *E_, f'{CL}: "Nanzan" 1395–1401 snapshot (southern Okinawa). {POPE[0]}.', 'Cliopatria（gis）：“南山”1395—1401年快照（冲绳南部）。人口估计。')])
rows(PH[RIN], [(150, 1460, *E_, 0.25, 1460, *E_, f'Area estimate: western Tsang (Rong, Shang, Samdrubtse); {TIB[0]}. {POPE[0]}.', f'面积估计：后藏西部（绒、香、桑珠孜）；{TIB[1]}。人口估计。'),
               (300, 1500, *E_, 0.45, 1500, *E_, f'Area estimate: Tsang with Lhasa (1498–1517); the suzerainty over Guge is not counted (§7b); {TIB[0]}. {POPE[0]}.', f'面积估计：后藏加拉萨（1498—1517年）；对古格之宗主权不计（§7b）；{TIB[1]}。人口估计。'),
               (200, 1540, *E_, 0.25, 1540, *E_, f'Area estimate: Tsang (legacy value); {TIB[0]}. {POPE[0]}.', f'面积估计：后藏（沿用旧值）；{TIB[1]}。人口估计。')])
rows(PH[TSA], [(200, 1600, *E_, 0.35, 1600, *E_, f'Area estimate: Tsang; {TIB[0]}. {POPE[0]}.', f'面积估计：后藏；{TIB[1]}。人口估计。'),
               (450, 1630, *E_, 0.6, 1630, *E_, f'Area estimate: Ü and Tsang, as for the Phagmodrupa before 1435 (S99); {TIB[0]}. {POPE[0]}.', f'面积估计：卫藏，与1435年以前之帕竹同（S99）；{TIB[1]}。人口估计。')])
rows(PH[TUR], [(200, 1495, *E_, 0.15, 1495, *E_, f'Area estimate: the Turpan and Karashahr oases with their pastures (legacy value); no Cliopatria polygon (its "Moghulistan" covers both khanates). {POPE[0]}.', '面积估计：吐鲁番、焉耆绿洲及其牧地（沿用旧值）；Cliopatria无单独多边形（其“蒙兀儿斯坦”涵盖两汗国）。人口估计。'),
               (300, 1520, *E_, 0.2, 1520, *E_, f'Area estimate: Turpan, Karashahr and Hami (from 1513). {POPE[0]}.', '面积估计：吐鲁番、焉耆与哈密（1513年起）。人口估计。'),
               (250, 1550, *E_, 0.2, 1550, *E_, f'Area estimate: Turpan and Karashahr; Hami held by Muhammad against his brother. {POPE[0]}.', '面积估计：吐鲁番与焉耆；哈密为马黑麻所据以抗其兄。人口估计。')])
YARM = [(700, 1530, 'derived', 'cliopatria', 'disputed', 0.8, 1530, *E_, f'Area: {CL} "Eastern Moghulistan" 1521–1546 snapshot (938.7) less about 240 for the Turpan Khanate, separate until 1570. {POPE[0]} (legacy 1.2 million for the whole polity).', '面积：Cliopatria（gis）“东蒙兀儿斯坦”1521—1546年快照（93.87万）减去1570年以前独立之吐鲁番汗国约24万。人口估计（旧值全政权120万）。'),
        (936.4, 1610, *G, 1.0, 1610, *E_, f'{CL}: "Eastern Moghulistan" 1609–1635 snapshot (with Turpan from 1570). {POPE[0]}.', 'Cliopatria（gis）：“东蒙兀儿斯坦”1609—1635年快照（1570年起含吐鲁番）。人口估计。'),
        (936.6, 1660, *G, 1.0, 1660, *E_, f'{CL}: "Eastern Moghulistan" 1636–1682 snapshot. {POPE[0]}.', 'Cliopatria（gis）：“东蒙兀儿斯坦”1636—1682年快照。人口估计。')]
if YAR_END == 1705:
    YARM.append((340.8, 1685, 'gis', 'cliopatria', 'disputed', 0.6, 1690, *E_, f'{CL}: "Eastern Moghulistan" 1683–1686 snapshot (the khans\' remaining domain under the Dzungars). {POPE[0]}.', 'Cliopatria（gis）：“东蒙兀儿斯坦”1683—1686年快照（准噶尔治下诸汗残存之地）。人口估计。'))
rows(PH[YAR], YARM)
rows(PH[AZU], [(324.2, 1575, 'gis', 'cliopatria', 'disputed', 13.9, 1580, 'derived', 'farris2009;saito2015', 'disputed', f'{CL}: the realm ("Warring States Japan" 1572–1578 snapshot), as for the Sengoku shogunate (S99 Q3); Nobunaga held central Japan only. Population: log-linear between Farris\'s 10.05 million (1450) and 14.6 million for 1600 (next phase).',
                'Cliopatria（gis）：全国（“战国日本”1572—1578年快照），与战国时之室町幕府同（S99 Q3）；信长仅据近畿一带。人口：于Farris之1005万（1450年）与1600年1460万（下一阶段）之间对数插值。'),
               (325.1, 1590, *G, 14.6, AZU_END if AZU_END == 1600 else 1600, 'derived', 'saito2015;white1995;enwiki', 'disputed', f'{CL}: "Warring States Japan" 1588–1594 snapshot (the 1595–1599 snapshot, 356.1, adds the occupation of southern Korea, not counted). Population: median of Kito and Hayami (about 12.3 million) and Saito (17 million) for 1600 under §7b D10.',
                'Cliopatria（gis）：“战国日本”1588—1594年快照（1595—1599年快照为35.61万，含占据之朝鲜南部，不计）。人口：依§7b D10取1600年鬼头宏、速水融（约1230万）与斋藤修（1700万）之中值。')])
rows(PH[EDO], [(328.7, 1620, *G, 17.5, 1650, 'published', 'enwiki', 'probable', f'{CL}: 1609–1798 snapshot (with southern Ezo; Ryukyu under Satsuma is drawn separately until 1520 only). Population: Kito 17.50 million (1650; {JP[0]}).', f'Cliopatria（gis）：1609—1798年快照（含虾夷南部）。人口：鬼头宏作1750万（1650年；{JP[1]}）。'),
               (328.7, 1700, *G, 28.29, 1700, 'published', 'enwiki', 'probable', f'{CL}: 1609–1798 snapshot. Population: Kito 28.29 million (1700).', 'Cliopatria（gis）：1609—1798年快照。人口：鬼头宏作2828.7万（1700年）。'),
               (328.7, 1750, *G, 31.28, 1721, 'published', 'niph_kito;enwiki;white1995', 'probable', f'{CL}: 1609–1798 snapshot. Population: Kito 31.28 million (1721); the shogunate counted 26,065,425 commoners, excluding samurai and others (White 1995).', 'Cliopatria（gis）：1609—1798年快照。人口：鬼头宏作3127.9万（1721年）；幕府统计平民26,065,425人，不含武士等（White 1995）。'),
               (363.0, 1810, *G, 32.63, 1828, 'published', 'niph_kito', 'probable', f'{CL}: 1799–1821 snapshot (Ezo under direct shogunal rule). Population: Kito 32.63 million (1828).', 'Cliopatria（gis）：1799—1821年快照（虾夷由幕府直辖）。人口：鬼头宏作3262.6万（1828年）。'),
               (420.5, 1860, *G, 33.5, 1860, 'derived', 'niph_kito;enwiki', 'disputed', f'{CL}: 1856–1863 snapshot (all Ezo; Sakhalin, shared with Russia from 1855, is not counted). Population: between Kito\'s 32.30 million (1846) and the 1873 count of 35.0 million.', 'Cliopatria（gis）：1856—1863年快照（全虾夷；1855年起与俄共有之库页岛不计）。人口：介于鬼头宏1846年之3229.7万与1873年统计之3500万之间。')])
TUNM = []
if TUN0 < 1661:
    TUNM.append((3, 1655, *E_, 0.3, 1655, *E_, f'Area estimate: Xiamen, Jinmen and the coastal islands, at times parts of southern Fujian (no Cliopatria polygon). {POPE[0]}.', '面积估计：厦门、金门及沿海岛屿，间或据闽南部分地区（Cliopatria无多边形）。人口估计。'))
TUNM.append((40.9, 1670, 'gis', 'cliopatria', 'disputed', 0.2, 1680, *E_, f'{CL}: "Southern Ming" 1662–1672 snapshot, the Zheng realm on Taiwan and Penghu (the Zheng governed the south-western plains). {POPE[0]}: about 120,000 Han settlers besides the indigenous peoples (legacy 0.2 million).', 'Cliopatria（gis）：“南明”1662—1672年快照，即郑氏之台湾与澎湖（郑氏实治西南平原）。人口估计：汉人移民约12万，另有原住民（旧值20万）。'))
rows(PH[TUN], TUNM)
rows(PH[DZU], [(365.7, 1640, 'derived', 'cliopatria', 'disputed', 0.3, 1640, *E_, f'Area: the nearest {CL} snapshot ("Dzungar Khanate" 1609–1618, Dzungaria). {POPE[0]}.', '面积：最近之Cliopatria（gis）快照（“准噶尔汗国”1609—1618年，准噶尔盆地）。人口估计。'),
               (1721.9, 1685, *G, 1.0, 1685, *E_, f'{CL}: 1683–1686 snapshot, with the Tarim Basin (a Dzungar dependency after 1680, counted under §7b); the 1687–1695 snapshot (3,653) adds Khalkha, overrun in 1688 and not counted (occupation). {POPE[0]}: the Dzungars (about 0.6 million) and the Tarim oases.', 'Cliopatria（gis）：1683—1686年快照，含塔里木盆地（1680年后为准噶尔附属，依§7b计入）；1687—1695年快照（365.3万）另含1688年侵占之喀尔喀，不计（占领）。人口估计：准噶尔人（约60万）与塔里木绿洲。'),
               (2050.8, 1720, *G, 1.2, 1720, *E_, f'{CL}: 1696–1726 snapshots; the 1718–1720 snapshot (2,694) adds occupied Tibet, not counted. {POPE[0]}.', 'Cliopatria（gis）：1696—1726年诸快照；1718—1720年快照（269.4万）另含占领之西藏，不计。人口估计。'),
               (2050.5, 1750, *G, 1.2, 1750, *E_, f'{CL}: 1727–1756 snapshots. {POPE[0]}.', 'Cliopatria（gis）：1727—1756年诸快照。人口估计。')])
KHOA = ('Area: Kokonor (Cliopatria "Khoshut Khanate", 291) plus the Dalai Lama\'s Tibet (about 1.2 million km², the later political Tibet); Cliopatria draws the whole plateau (1,550). B either way.', '面积：青海（Cliopatria“和硕特汗国”，29.1万）加达赖喇嘛之西藏（约120万平方公里，即后之政治西藏）；Cliopatria绘整个高原（155万）。无论如何均为B。')
rows(PH[KHO], [(1500, 1650, 'derived', 'cliopatria;enwiki', 'disputed', 1.2, 1650, *E_, KHOA[0] + f' {POPE[0]}.', KHOA[1] + '人口估计。'),
               (1500, 1690, 'derived', 'cliopatria;enwiki', 'disputed', 1.2, 1690, *E_, KHOA[0] + f' {POPE[0]}.', KHOA[1] + '人口估计。'),
               (1500, 1710, 'derived', 'cliopatria;enwiki', 'disputed', 1.2, 1710, *E_, KHOA[0] + f' {POPE[0]}.', KHOA[1] + '人口估计。')])
rows(PH[SHUN], [(1000, 1644, *E_, 35, 1644, *E_, 'Area and population estimates for North China at the height (1644): Shaanxi, Shanxi, Henan, Hebei and parts of Shandong, Gansu and Huguang (legacy values; no Cliopatria polygon).', '面积与人口估计：1644年极盛时之华北，即陕西、山西、河南、北直隶及山东、甘肃、湖广部分地区（沿用旧值；Cliopatria无多边形）。')])
rows(PH[XI], [(450, 1645, *E_, 5, 1645, *E_, 'Area and population estimates for Sichuan (legacy values); the 1578 register counted 3.1 million people there.', '面积与人口估计：四川（沿用旧值）；1578年户口册载四川310万人。')])
rows(PH[SMING], [(2180.0, 1645, *G, 80, 1645, *E_, f'{CL}: 1645–1647 snapshot (1648–1652: 2,171.5). {POPE[0]}: south and south-west China (legacy 80 million).', 'Cliopatria（gis）：1645—1647年快照（1648—1652年为217.15万）。人口估计：华南与西南（旧值8000万）。'),
                 (600, 1655, *E_, 10, 1655, *E_, f'Area estimate: Yunnan, Guizhou and western Guangxi (Cliopatria\'s 1653–1658 snapshot draws only 198.8). {POPE[0]}.', '面积估计：云南、贵州与广西西部（Cliopatria 1653—1658年快照仅绘19.88万）。人口估计。'),
                 (400, 1658, *E_, 6, 1658, *E_, f'Area estimate: Yunnan and western Guizhou before the Qing conquest (1658–1659). {POPE[0]}.', '面积估计：清军征服前（1658—1659年）之云南与贵州西部。人口估计。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def alive(pid, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    return any(not (e < a or s > b) for a, b in sp)
def can_mark(pid, mk, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    if mk == 'start':
        return any(s <= a <= e for a, _ in sp)
    if mk == 'end':
        return any(s <= b <= e for _, b in sp)
    if mk == 'phase':
        return any(s <= int(p['start']) <= e and int(p['start']) != min(a for a, _ in sp) for p in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W):
    ok_ = []
    for ln in links:
        pid, role, mk = (ln + ('',))[:3] if len(ln) == 2 else ln
        if not any(p['polity_id'] == pid for p in d.t['polities']) or not alive(pid, s, e):
            continue
        ok_.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok_):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok_)
# existing events: links and marks for the new spans and phases
d.link_event('E00594', JOS, 'party', 'phase', source='enwiki')            # Imjin War -> Joseon phase 1592
d.link_event('E00594', AZU, 'party', '', source='enwiki;britannica')
d.link_event('E00595', JOS, 'party', '', source='enwiki')                 # Sarhu: Gang Hong-rip's Joseon army
d.link_event('E00613', TUR, 'party', '', source='enwiki')                 # Mansur Khan's conquest of Hami
d.link_event('E00616', RIN, 'party', 'start', source='enwiki')            # Rinpungpa seizure of Samdrubtse
d.link_event('E00617', TSA, 'party', 'phase', source='enwiki')            # Tsangpa conquest of Ü -> phase 1618
for eid in ('E00619', 'E00620', 'E00621', 'E00622'):
    d.link_event(eid, TUR, 'party', '', source='enwiki')
# Joseon
ev('Strifes of the princes', '王子之乱', 'evt.coup', 1398, 1400, [(JOS, 'party')], 'Yi Bangwon killed Jeong Do-jeon and the crown prince (1398) and defeated his brother Banggan (1400) before taking the throne as Taejong.', '李芳远杀郑道传与世子（1398年），败其兄芳干（1400年），后即位为太宗。')
ev('Promulgation of Hunminjeongeum', '颁布训民正音', 'evt.reform', 1446, 1446, [(JOS, 'party')], 'Sejong published the Korean alphabet (Hangul), devised in 1443, with its explanatory edition.', '世宗颁布1443年所创之朝鲜文字（韩文）及其解例本。', src='enwiki;britannica')
ev('Gyeyu coup', '癸酉靖难', 'evt.coup', 1453, 1453, [(JOS, 'party')], 'Grand Prince Suyang killed the chief ministers Hwangbo In and Kim Jong-seo and took power from his nephew Danjong; he became king as Sejo in 1455.', '首阳大君杀领议政皇甫仁、金宗瑞，夺其侄端宗之权；1455年即位为世祖。')
ev('Gyeongguk daejeon', '经国大典', 'evt.constitution', 1485, 1485, [(JOS, 'party')], 'The national code begun under Sejo was promulgated in its final form under Seongjong.', '世祖时始修之国家法典于成宗时以定本颁行。', src='enwiki;britannica')
ev('Later Jin invasion of Joseon', '丁卯胡乱', 'evt.invasion', 1627, 1627, [(JOS, 'party'), (QING, 'party')], 'Amin of the Later Jin invaded Joseon and forced a pact of brotherhood.', '后金阿敏入侵朝鲜，迫订兄弟之盟。')
ev('Qing invasion of Joseon', '丙子胡乱', 'evt.invasion', 1636, 1637, [(JOS, 'party', 'phase'), (QING, 'party')], 'Hong Taiji invaded Joseon; besieged at Namhansanseong, Injo surrendered at Samjeondo (1637) and broke with the Ming.', '皇太极入侵朝鲜；仁祖困守南汉山城，于三田渡投降（1637年），与明断交。', src='enwiki;britannica')
ev('Daedong law', '大同法', 'evt.reform', 1608, 1708, [(JOS, 'party')], 'The tribute in kind was replaced by a land tax in rice, introduced in Gyeonggi (1608) and extended to the whole country by 1708.', '以田赋纳米取代实物贡纳，1608年行于京畿，1708年推及全国。')
ev('Equal service reform', '均役法', 'evt.reform', 1750, 1750, [(JOS, 'party')], 'Yeongjo halved the military cloth tax and replaced the revenue with taxes on fishing, salt and boats.', '英祖减半军布，以渔、盐、船税补其缺。')
ev('Catholic persecution of 1801', '辛酉教难', 'evt.religious', 1801, 1801, [(JOS, 'party')], 'The regent Queen Jeongsun ordered the persecution of the Catholics; Chinese priest Zhou Wenmo and many converts were executed.', '摄政贞纯王后下令迫害天主教徒；华人神父周文谟及众多信徒被处死。')
ev('Hong Gyeong-nae\'s rebellion', '洪景来之乱', 'evt.revolt', 1811, 1812, [(JOS, 'party')], 'A revolt in Pyeongan province against discrimination of the north and the consort-clan government, crushed at Jeongju.', '平安道反对歧视西北与势道政治之起事，于定州被镇压。')
ev('Treaty of Ganghwa', '江华条约', 'evt.treaty', 1876, 1876, [(JOS, 'party'), (EMPJ, 'party')], 'After the Unyō incident Japan imposed an unequal treaty that opened three Korean ports.', '云扬号事件后日本强订不平等条约，开放朝鲜三港。', src='enwiki;britannica')
ev('Gapsin coup', '甲申政变', 'evt.coup', 1884, 1884, [(JOS, 'party')], 'Reformers led by Kim Ok-gyun seized the palace with Japanese help; Qing troops under Yuan Shikai ended the coup in three days.', '金玉均等开化派借日本之助占据王宫；袁世凯率清军三日平之。')
ev('Donghak Peasant Revolution', '东学农民运动', 'evt.revolt', 1894, 1895, [(JOS, 'party')], 'A peasant rising led by Jeon Bong-jun; the Joseon court\'s appeal to the Qing brought Japanese troops and the First Sino-Japanese War.', '全琫准领导之农民起义；朝鲜朝廷求援于清，引致日军入朝与甲午战争。')
ev('Gabo Reform', '甲午改革', 'evt.reform', 1894, 1896, [(JOS, 'party')], 'Reforms under Japanese pressure abolished the examinations and the legal class system and adopted the solar calendar.', '日本压力下之改革，废科举与身份制度，改用阳历。')
ev('Proclamation of the Korean Empire', '大韩帝国成立', 'evt.constitution', 1897, 1897, [(JOS, 'party', 'phase')], 'Gojong, back from the Russian legation, proclaimed himself emperor of the Korean Empire on 13 October 1897.', '高宗自俄国公使馆还宫，于1897年10月13日称帝，建大韩帝国。', src='enwiki;britannica')
ev('Japan–Korea Treaty of 1905', '乙巳条约', 'evt.treaty', 1905, 1905, [(JOS, 'party', 'end'), (EMPJ, 'party')], 'Signed under military pressure on 17 November 1905, it gave Japan control of Korea\'s foreign relations under a resident-general.', '1905年11月17日于武力胁迫下签订，日本以统监控制韩国外交。', src='enwiki;britannica')
# Okinawa
ev('First Ming mission to Okinawa', '明使至琉球', 'evt.treaty', 1372, 1372, [(CHU, 'party'), (MING, 'party')], 'The Ming envoy Yang Zai reached Okinawa; Satto of Chūzan sent his brother Taiki with tribute, beginning the tributary relationship.', '明使杨载至冲绳；中山王察度遣其弟泰期入贡，朝贡关系自此始。')
ev('Shō Hashi\'s seizure of Chūzan', '尚巴志夺取中山', 'evt.coup', 1406, 1406, [(CHU, 'party', 'phase')], 'Shō Hashi, lord of Sashiki, overthrew Bunei and made his father Shishō King of Chūzan, founding the First Shō dynasty.', '佐敷按司尚巴志推翻武宁，立其父思绍为中山王，开第一尚氏。')
ev('Conquest of Hokuzan', '北山之灭', 'evt.invasion', 1416, 1416, [(HOK, 'party', 'end'), (CHU, 'party')], 'Shō Hashi took Nakijin after the defection of three of Hananchi\'s lords; Hananchi killed himself.', '攀安知麾下三按司倒戈后尚巴志攻陷今归仁；攀安知自尽。')
ev('Unification of Okinawa', '三山统一', 'evt.unification', 1429, 1429, [(NAN, 'party', 'end'), (CHU, 'party', 'end' if not ONE else 'phase'), (RYU, 'party', 'start' if not ONE else 'phase')], 'Shō Hashi took the Nanzan castle during a succession dispute, uniting Okinawa under the King of Chūzan.', '尚巴志乘继承之争攻取南山城，冲绳统一于中山王。')
ev('Gosamaru–Amawari rebellion', '护佐丸·阿麻和利之乱', 'evt.revolt', 1458, 1458, [(RYU, 'party')], 'Amawari of Katsuren had the loyal lord Gosamaru destroyed and then rose against Shō Taikyū, who defeated him.', '胜连按司阿麻和利陷害忠臣护佐丸，继而叛尚泰久，为其所平。')
ev('Kanamaru\'s seizure of the throne', '金丸即位', 'evt.coup', 1469, 1469, [(RYU, 'party', 'phase')], 'After Shō Toku\'s death the court rejected his heir and enthroned the treasurer Kanamaru as Shō En, founding the Second Shō dynasty.', '尚德死后群臣废其世子，拥立御锁侧官金丸为尚圆，开第二尚氏。')
ev('Conquest of Yaeyama', '八重山之征', 'evt.invasion', 1500, 1500, [(RYU, 'party')], 'Shō Shin\'s fleet defeated Oyake Akahachi and brought the Yaeyama islands under Shuri.', '尚真遣水师击败远弥计赤蜂，八重山诸岛归首里统治。')
ev('Invasion of Ryukyu', '萨摩入侵琉球', 'evt.invasion', 1609, 1609, [(RYU, 'party', 'end' if RYU_END == 1609 else 'phase'), (EDO, 'party')], 'Satsuma\'s fleet took Amami and Shuri with the shogun\'s leave and carried King Shō Nei to Kagoshima; in 1611 he swore fealty under the Fifteen Injunctions.', '萨摩水师经幕府许可攻取奄美与首里，掳尚宁王至鹿儿岛；1611年其依《掟十五条》宣誓效忠。', src='enwiki;britannica')
if RYU_END >= 1872:
    ev('Ryukyu Disposition', '琉球处分', 'evt.annexation', 1872, 1879, [(RYU, 'party', 'end' if RYU_END == 1872 else 'phase'), (EMPJ, 'party')], 'Japan made the kingdom the Ryukyu Domain (1872), banned its tribute to China (1875) and annexed it as Okinawa Prefecture (1879).', '日本改王国为琉球藩（1872年），禁其对华朝贡（1875年），1879年改置冲绳县。', src='enwiki;britannica')
# Tibet
ev('Rinpungpa occupation of Lhasa', '仁蚌巴占领拉萨', 'evt.invasion', 1498, 1498, [(RIN, 'party'), (PHAG, 'party')], 'Donyo Dorje\'s forces took the Lhasa region, holding it until 1517 and restricting the Gelug monasteries.', '顿月多吉之军取拉萨地区，据之至1517年，并限制格鲁派寺院。')
ev('Expulsion of the Rinpungpa from Lhasa', '逐仁蚌巴出拉萨', 'evt.war', 1517, 1517, [(RIN, 'party'), (PHAG, 'party')], 'Ngawang Tashi Drakpa\'s Phagmodrupa forces drove the Rinpung lords out of Lhasa.', '帕竹阿旺扎西扎巴之军将仁蚌领主逐出拉萨。')
ev('Karma Tseten\'s revolt', '辛厦巴之叛', 'evt.revolt', 1557, 1565, [(RIN, 'party', 'end'), (TSA, 'party', 'start')], 'The governor of Samdrubtse rebelled against his Rinpung lord (1557) and defeated Ngawang Jigme Drakpa in a surprise attack (1565).', '桑珠孜宗本叛其仁蚌主（1557年），1565年突袭击败阿旺晋美扎巴。', src='enwiki;britannica')
ev('Güshi Khan\'s conquest of Tibet', '固始汗征服西藏', 'evt.invasion', 1640, 1642, [(TSA, 'party', 'end'), (KHO, 'party', 'start' if KHO0 == 1642 else '')], 'Güshi Khan crushed the king of Beri (1640–1641) and took Shigatse from Karma Tenkyong (March 1642); on 13 April 1642 the 5th Dalai Lama was installed as ruler of Tibet with Güshi as king.', '固始汗击灭白利土司（1640—1641年），1642年3月自噶玛丹迥旺波手中取日喀则；1642年4月13日五世达赖喇嘛为西藏之主，固始汗为王。', src='enwiki;britannica')
ev('Battle of the Bloody Hills', '血山之战', 'evt.battle', 1637, 1637, [(KHO, 'party', 'start')], 'Güshi Khan defeated Choghtu Khong Tayiji, the Khalkha patron of the Karma Kagyu, at Kokonor and took Amdo.', '固始汗于青海击败噶玛噶举之喀尔喀施主绰克图台吉，取安多。', src='enwiki;rudn_khoshut')
ev('Tibet–Ladakh–Mughal war', '藏拉战争', 'evt.war', 1679, 1684, [(KHO, 'party')], 'The Tibetan–Mongol army under Galdan Tsewang invaded Ladakh; the Treaty of Tingmosgang (1684) left western Tibet (Ngari) to Lhasa.', '甘丹才旺所率藏蒙联军入侵拉达克；《定姆冈条约》（1684年）使阿里归拉萨。')
ev('Lhazang Khan\'s coup', '拉藏汗之变', 'evt.coup', 1705, 1706, [(KHO, 'party')], 'Lhazang Khan defeated and killed the regent Sangye Gyatso (1705) and deposed the 6th Dalai Lama (1706) with the Kangxi Emperor\'s approval.', '拉藏汗击杀第悉桑结嘉措（1705年），得康熙帝认可废六世达赖（1706年）。', src='enwiki;britannica')
ev('Dzungar invasion of Tibet', '准噶尔侵藏', 'evt.invasion', 1717, 1720, [(KHO, 'party', 'end'), (DZU, 'party'), (QING, 'party')], 'Tseren Dondup\'s Dzungars took Lhasa and killed Lhazang Khan (1717); the Qing expelled them in 1720.', '策凌敦多布之准噶尔军攻入拉萨、杀拉藏汗（1717年）；1720年清军逐之。')
# Turpan and Yarkent
ev('Battle of Akhsi', '阿克西之战', 'evt.battle', 1503, 1503, [(TUR, 'party', 'phase')], 'Muhammad Shaybani defeated the brothers Mahmud Khan and Ahmad Alaq near Akhsi; Ahmad died in 1504 and his son Mansur succeeded at Turpan.', '昔班尼汗于阿克西附近击败马合木汗与阿黑麻兄弟；阿黑麻卒于1504年，其子满速儿嗣位于吐鲁番。')
ev('Ming–Turpan conflict', '明与吐鲁番之战', 'evt.war', 1517, 1528, [(TUR, 'party'), (MING, 'party')], 'Mansur Khan raided Suzhou and Ganzhou over Hami and trade; the Ming closed the Jiayu Pass and abandoned Hami (1528).', '满速儿汗为哈密与通贡事袭扰肃州、甘州；明朝闭嘉峪关，放弃哈密（1528年）。')
ev('Said Khan\'s conquest of Kashgar', '赛德汗取喀什噶尔', 'evt.invasion', 1514, 1514, [(YAR, 'party', 'start')], 'Sultan Said Khan took Kashgar and Yarkand from the Dughlat Mirza Abu Bakr and made Yarkand his capital.', '速檀赛德汗自朵豁剌惕部米儿咱·阿巴·癿乞儿手中夺取喀什噶尔与叶尔羌，定都叶尔羌。')
ev('Yarkent campaign in Ladakh and Kashmir', '叶尔羌征拉达克与克什米尔', 'evt.invasion', 1531, 1533, [(YAR, 'party')], 'Sultan Said Khan and Mirza Haidar Dughlat invaded Ladakh and Kashmir; the khan died on the way back (1533).', '速檀赛德汗与米儿咱·海答儿入侵拉达克与克什米尔；汗于归途卒（1533年）。')
ev('Yarkent conquest of Turpan', '叶尔羌取吐鲁番', 'evt.invasion', 1570, 1570, [(TUR, 'party', 'end'), (YAR, 'party')], 'An army of Abdul Karim Khan under his brother Abduraim Sultan took Turpan and captured Muhammad Khan.', '阿不都哈林汗之弟阿不都拉因速檀率军取吐鲁番，俘马黑麻汗。')
ev('Dzungar conquest of Altishahr', '准噶尔征服六城', 'evt.invasion', 1678, 1680, [(YAR, 'party', 'end' if YAR_END == 1680 else 'phase'), (DZU, 'party')], 'Galdan, invited by Afaq Khoja and blessed by the 5th Dalai Lama, took Hami, Turpan and the Tarim cities and captured Ismail Khan.', '噶尔丹应阿帕克和卓之邀、得五世达赖祝福，取哈密、吐鲁番与塔里木诸城，俘伊思玛业勒汗。', src='enwiki;britannica')
# Japan
d.link_event('E00574', AZU, 'party', 'start', source='enwiki;britannica')
ev('Battle of Nagashino', '长篠之战', 'evt.battle', 1575, 1575, [(AZU, 'party')], 'Oda and Tokugawa musketeers defeated the Takeda cavalry under Takeda Katsuyori.', '织田、德川联军以火枪击败武田胜赖之骑兵。', src='enwiki;britannica')
ev('Honnō-ji incident', '本能寺之变', 'evt.coup', 1582, 1582, [(AZU, 'party', 'phase')], 'Akechi Mitsuhide attacked Oda Nobunaga at the Honnō-ji in Kyoto, where Nobunaga died; Hideyoshi defeated Mitsuhide at Yamazaki eleven days later.', '明智光秀袭织田信长于京都本能寺，信长自尽；十一日后秀吉于山崎击败光秀。', src='enwiki;britannica')
ev('Siege of Odawara', '小田原征伐', 'evt.siege', 1590, 1590, [(AZU, 'party')], 'Hideyoshi forced the surrender of the Later Hōjō at Odawara, completing the unification of Japan.', '秀吉迫小田原后北条氏投降，完成日本统一。', src='enwiki;britannica')
ev('Battle of Sekigahara', '关原之战', 'evt.battle', 1600, 1600, [(AZU, 'party', 'end' if EDO0 == 1600 else ''), (EDO, 'party', 'start' if EDO0 == 1600 else '')], 'On 21 October 1600 Tokugawa Ieyasu\'s eastern army defeated Ishida Mitsunari\'s western coalition, making Ieyasu master of Japan.', '1600年10月21日德川家康之东军击败石田三成之西军，家康成为日本之主。', src='enwiki;britannica')
ev('Siege of Osaka', '大阪之役', 'evt.siege', 1614, 1615, [(EDO, 'party')], 'Ieyasu besieged Osaka Castle and destroyed the Toyotomi; Hideyori killed himself (1615).', '家康围攻大阪城，灭丰臣氏；秀赖自尽（1615年）。', src='enwiki;britannica')
ev('Closed-country edicts', '锁国令', 'evt.reform', 1633, 1639, [(EDO, 'party')], 'Edicts forbade Japanese to go abroad and expelled the Portuguese (1639), leaving the Dutch and Chinese at Nagasaki, Tsushima for Korea, Satsuma for Ryukyu and Matsumae for the Ainu.', '诸令禁日本人出海，逐葡萄牙人（1639年），仅留长崎之荷兰与中国、对马之朝鲜、萨摩之琉球与松前之阿伊努往来。', src='enwiki;britannica')
ev('Shimabara Rebellion', '岛原之乱', 'evt.revolt', 1637, 1638, [(EDO, 'party')], 'A rising of peasants and Christians in Shimabara and Amakusa against taxes and persecution, crushed at Hara Castle.', '岛原、天草农民与基督徒反抗重税与迫害之起事，于原城被镇压。', src='enwiki;britannica')
ev('Kyōhō reforms', '享保改革', 'evt.reform', 1716, 1745, [(EDO, 'party', 'phase')], 'Yoshimune\'s reforms of finance and justice: the rice levy on the daimyo, the code of 1742, the petition box and the lifting of the ban on Western books.', '吉宗之财政与司法改革：上米制，《公事方御定书》（1742年），目安箱，弛禁洋书。', src='enwiki;britannica')
ev('Tenmei famine', '天明饥荒', 'evt.famine', 1782, 1788, [(EDO, 'affected')], 'Cold summers and the eruption of Mount Asama (1783) caused famine in the north-east and riots in the cities.', '冷夏与浅间山喷发（1783年）致东北饥荒与城市骚乱。')
ev('Perry Expedition and the Convention of Kanagawa', '黑船来航与神奈川条约', 'evt.treaty', 1853, 1854, [(EDO, 'party', 'phase')], 'Commodore Perry\'s squadron forced the shogunate to sign the Convention of Kanagawa (1854), opening Shimoda and Hakodate.', '佩里舰队迫使幕府签订《神奈川条约》（1854年），开放下田与箱馆。', src='enwiki;britannica')
ev('Boshin War', '戊辰战争', 'evt.civil_war', 1868, 1869, [(EDO, 'party', 'end'), (EMPJ, 'party')], 'After the return of power (1867) and the proclamation of imperial restoration (January 1868), the Satsuma–Chōshū army defeated the shogunate at Toba–Fushimi and took Edo; the war ended at Hakodate (1869).', '大政奉还（1867年）与王政复古（1868年1月）后，萨长军于鸟羽伏见击败幕府军，取江户；战争终于箱馆（1869年）。', src='enwiki;britannica')
# Dzungars
ev('Mongol–Oirat Code', '蒙古—卫拉特法典', 'evt.constitution', 1640, 1640, [(DZU, 'party'), (KHO, 'party')], 'An assembly of Oirat and Khalkha princes under Erdeni Batur adopted a common law code (Yeke Caaji) and made Gelug Buddhism the common faith.', '巴图尔珲台吉主持之卫拉特与喀尔喀诸王公会盟，订共同法典（《大法典》），奉格鲁派为共同信仰。')
ev('Battle of Ulan Butung', '乌兰布通之战', 'evt.battle', 1690, 1690, [(DZU, 'party'), (QING, 'party')], 'A Qing army met Galdan\'s Dzungars north of Beijing; Galdan withdrew after heavy losses on both sides.', '清军迎战噶尔丹于北京以北，双方伤亡惨重后噶尔丹撤退。')
ev('Battle of Jao Modo', '昭莫多之战', 'evt.battle', 1696, 1696, [(DZU, 'party'), (QING, 'party')], 'The Kangxi Emperor\'s army destroyed Galdan\'s forces east of present Ulaanbaatar; Galdan died the next year.', '康熙帝之军于今乌兰巴托以东歼灭噶尔丹军；噶尔丹次年死。', src='enwiki;britannica')
ev('Battle of Hoton Nor', '和通淖尔之战', 'evt.battle', 1731, 1731, [(DZU, 'party'), (QING, 'party')], 'Galdan Tseren\'s Dzungars destroyed a Qing army in western Mongolia; peace followed in 1739.', '噶尔丹策零之准噶尔军于蒙古西部全歼清军；1739年议和。')
ev('Qing conquest of the Dzungar Khanate', '清朝平定准噶尔', 'evt.invasion', 1755, 1757, [(DZU, 'party', 'end'), (QING, 'party')], 'Qing armies took Ili and captured Dawachi (1755); Amursana rebelled and was defeated (1757), and the campaigns of 1757–1758 destroyed most of the Dzungar people.', '清军取伊犁、俘达瓦齐（1755年）；阿睦尔撒纳叛而败亡（1757年），1757—1758年之战事几尽灭准噶尔部众。', src='enwiki;britannica')
# Ming–Qing transition
ev('Li Zicheng\'s capture of Xiangyang', '李自成取襄阳', 'evt.invasion', 1643, 1643, [(SHUN, 'party', 'start')], 'Li Zicheng took Xiangyang, renamed it Xiangjing and proclaimed himself King of Xinshun with his own officials.', '李自成取襄阳，改称襄京，自称新顺王并设官。')
ev('Zhang Xianzhong\'s capture of Wuchang', '张献忠取武昌', 'evt.invasion', 1643, 1643, [(XI, 'party', 'start')], 'Zhang Xianzhong took Wuchang, killed the Prince of Chu and proclaimed himself King of the West.', '张献忠取武昌，杀楚王，自称西王。')
ev('Battle of Shanhai Pass', '山海关之战', 'evt.battle', 1644, 1644, [(SHUN, 'party'), (QING, 'party')], 'Wu Sangui and the Manchu regent Dorgon defeated Li Zicheng, who abandoned Beijing in June.', '吴三桂与满洲摄政王多尔衮击败李自成，李于6月弃北京。', src='enwiki;britannica')
ev('Hongguang enthronement', '弘光帝即位', 'evt.succession', 1644, 1644, [(SMING, 'party', 'start')], 'Ming officials at Nanjing enthroned Zhu Yousong, Prince of Fu, as the Hongguang Emperor.', '南京明臣拥立福王朱由崧为弘光帝。', src='enwiki;britannica')
ev('Yangzhou massacre', '扬州十日', 'evt.siege', 1645, 1645, [(SMING, 'party'), (QING, 'party')], 'The Qing took Yangzhou from Shi Kefa and massacred its people; Nanjing surrendered soon after.', '清军自史可法手中攻取扬州并屠城；南京旋即投降。', src='enwiki;britannica')
ev('Qing conquest of Fujian', '清取福建', 'evt.invasion', 1646, 1646, [(SMING, 'party'), (QING, 'party')], 'The Qing took Fuzhou, Zheng Zhilong surrendered and the Longwu Emperor was captured and killed.', '清军取福州，郑芝龙降，隆武帝被俘遇害。', src='enwiki;britannica')
ev('Battle of Xichong', '西充之战', 'evt.battle', 1647, 1647, [(XI, 'party', 'end'), (QING, 'party')], 'Qing troops under Hooge surprised Zhang Xianzhong at Xichong, where he was killed.', '豪格所率清军于西充袭击张献忠，张献忠战死。')
ev('Loyalist risings of 1648', '戊子反正', 'evt.revolt', 1648, 1649, [(SMING, 'party'), (QING, 'party')], 'Qing generals in Jiangxi (Jin Shenghuan), Guangdong (Li Chengdong) and Shanxi (Jiang Xiang) went over to the Ming; the Qing crushed them by 1649.', '江西金声桓、广东李成栋、山西姜瓖等清将反正归明；1649年为清所平。')
ev('Battles of Guilin and Hengzhou', '桂林、衡州之战', 'evt.battle', 1652, 1652, [(SMING, 'party', 'phase'), (QING, 'party')], 'Li Dingguo took Guilin, where Kong Youde killed himself, and killed the Qing prince Nikan at Hengzhou.', '李定国取桂林，孔有德自焚；于衡州斩清亲王尼堪。')
ev('Execution of the Yongli Emperor', '永历帝遇害', 'evt.assassination', 1662, 1662, [(SMING, 'party', 'end'), (QING, 'party')], 'Handed over by the Burmese king (1661), the Yongli Emperor was taken to Kunming and strangled on Wu Sangui\'s orders.', '缅王献出永历帝（1661年），押至昆明，为吴三桂下令绞杀。', src='enwiki;britannica')
ev('Koxinga\'s seizure of Xiamen', '郑成功取厦门', 'evt.coup', 1650, 1650, [(TUN, 'party', 'start' if TUN0 == 1650 else '')], 'Koxinga killed his cousin Zheng Lian and took Xiamen (Amoy), its garrison and its trade, becoming head of the Zheng organisation.', '郑成功杀族兄郑联，夺取厦门及其驻军与贸易，成为郑氏集团之首。', src='cheng2012;andrade2011')
ev('Battle of Nanjing (1659)', '南京之役', 'evt.battle', 1659, 1659, [(TUN, 'party'), (QING, 'party')], 'Koxinga\'s fleet sailed up the Yangtze and besieged Nanjing but was routed by a Qing sortie.', '郑成功水师溯长江围南京，为清军出城突袭所败。', src='britannica')
ev('Siege of Fort Zeelandia', '热兰遮城之围', 'evt.siege', 1661, 1662, [(TUN, 'party', 'start' if TUN0 == 1661 else 'phase')], 'Koxinga landed near Fort Zeelandia (April 1661) and forced the Dutch East India Company garrison to surrender after nine months (February 1662).', '郑成功于热兰遮城附近登陆（1661年4月），围城九月迫荷兰东印度公司守军投降（1662年2月）。', src='enwiki;britannica')
ev('Revolt of the Three Feudatories', '三藩之乱', 'evt.revolt', 1673, 1681, [(TUN, 'party'), (QING, 'party')], 'Wu Sangui, Shang Zhixin and Geng Jingzhong rose against the Qing; Zheng Jing joined in Fujian (1674–1680).', '吴三桂、尚之信、耿精忠反清；郑经出兵福建响应（1674—1680年）。', src='enwiki;britannica')
ev('Battle of Penghu', '澎湖海战', 'evt.battle', 1683, 1683, [(TUN, 'party', 'end'), (QING, 'party')], 'Shi Lang\'s Qing fleet destroyed the Zheng navy off Penghu; Zheng Keshuang surrendered.', '施琅之清朝水师于澎湖歼灭郑氏水师；郑克塽投降。', src='enwiki;britannica')

# ------------------------------------------------------------------ 9. flags (§7c)
# Checked on application (Xuhui, 2026-11-09): only Joseon has an attested principal flag in the batch.
# Not recorded: the king's banner (eogi), attested only from 1882 and a royal standard beside the national flag (D1);
# the Hinomaru of 1854 (the shogunate's flag for Japanese ships, a maritime flag, not a flag on land: open question for Xuhui);
# Commons designs for Ryukyu, Tungning, the Southern Ming, the Dzungars and the Tibetan states (later reconstructions, D2).
d.add_source('opm_taegeukgi', 'Office of the Prime Minister, Republic of Korea: "The National Flag – Taegeukgi" (history of the flag)',
             'https://www.opm.go.kr/en/office/pms.do', '2026-11-09')
d.add_flag(JOS, start=1883, end=1905, commons_file='Flag of Korea (1882-1910).svg', evidence='official', source='enwiki;fotw;opm_taegeukgi',
           name_en='Taegukgi', name_zh='太极旗', certainty='probable',
           note_en='Proclaimed the national flag by King Gojong in 1883 (27 January in enwiki and FOTW; 6 March in the Korean government\'s account), after Park Yeong-hyo first flew it on his mission to Japan (September 1882). No construction rules were published, so drawings varied (e.g. the Denny Taegukgi, 1886–1890); they are one design. It remained the flag of the Korean Empire (1897); the polity ends 1905.',
           note_zh='1883年高宗宣布为国旗（英文维基与FOTW作1月27日，韩国政府作3月6日）；此前朴泳孝出使日本时首次使用（1882年9月）。未颁布制式，绘法各异（如德尼太极旗，1886—1890年），视为同一设计。大韩帝国（1897年）沿用；本政权止于1905年。')
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(JOS, 'Joseon', 'Q28405', 'same', 'Snapshots 1395–1897', '快照为1395—1897年'),
      (JOS, 'Korean Empire', 'Q28233', 'contains', 'Snapshots 1898–1910, of which 1898–1905 fall in the polity', '快照为1898—1910年，其中1898—1905年属本政权'),
      (RYU, 'Ryukyu Kingdom', 'Q28025', 'same', 'Snapshots 1429–1520', '快照为1429—1520年'),
      (CHU, 'Chüzan', 'Q55521', 'contains' if ONE else 'same', 'Snapshots 1314–1428', '快照为1314—1428年'),
      (HOK, 'Hokuzan', 'Q55523', 'same', 'Snapshots 1314–1421', '快照为1314—1421年'),
      (NAN, 'Nanzan', 'Q55522', 'same', 'Snapshots 1314–1401', '快照为1314—1401年'),
      (TUR, 'Moghulistan', 'Q1191125', 'part', 'Snapshots 1487–1518 of Cliopatria\'s Moghulistan cover the Turpan khanate and its western neighbours', 'Cliopatria蒙兀儿斯坦1487—1518年之快照涵盖吐鲁番汗国及其西邻'),
      (TUR, 'Eastern Moghulistan', 'Q1191125', 'part', 'Snapshots 1519–1570 cover the Turpan and Yarkent khanates together', '1519—1570年之快照合绘吐鲁番与叶尔羌两汗国'),
      (YAR, 'Eastern Moghulistan', 'Q1191125', 'part' if YAR_END == 1705 else 'part', 'Snapshots 1519–1686: the Yarkent Khanate, with Turpan before 1570 and the Dzungar period after 1680', '快照为1519—1686年：即叶尔羌汗国，1570年前含吐鲁番，1680年后为准噶尔时期'),
      (RIN, 'Tibet', 'Q521263', 'part', 'Cliopatria\'s "Tibet" (1363–1952) covers the plateau under successive regimes', 'Cliopatria之“西藏”（1363—1952年）涵盖历代政权下之高原'),
      (TSA, 'Tibet', 'Q521263', 'part', 'Cliopatria\'s "Tibet" (1363–1952) covers the plateau under successive regimes', 'Cliopatria之“西藏”（1363—1952年）涵盖历代政权下之高原'),
      (KHO, 'Tibet', 'Q521263', 'part', 'Cliopatria\'s "Tibet" (1363–1952) covers the plateau under successive regimes', 'Cliopatria之“西藏”（1363—1952年）涵盖历代政权下之高原'),
      (KHO, 'Khoshut Khanate', 'Q10921634', 'part', 'Snapshots 1582–1695 draw Kokonor only, from before Güshi Khan\'s conquest', '快照为1582—1695年，仅绘青海，且始于固始汗征服之前'),
      (AZU, 'Warring States Japan', 'Q204023', 'part', 'Snapshots 1468–1601 cover the Sengoku years of the Muromachi shogunate and the Azuchi–Momoyama period', '快照为1468—1601年，涵盖室町幕府战国时期与安土桃山时代'),
      (EDO, 'Tokugawa Shogunate', 'Q205662', 'same', 'Snapshots 1600–1869', '快照为1600—1869年'),
      (DZU, 'Dzungar Khanate', 'Q1923401', 'same', 'Snapshots 1609–1756 (the first, 1609–1618, before the khanate)', '快照为1609—1756年（首个快照1609—1618年早于汗国）'),
      (SMING, 'Southern Ming', 'Q1198163', 'part', 'Snapshots 1645–1682: the Southern Ming to 1658, then the Zheng realm and the Three Feudatories', '快照为1645—1682年：1658年以前为南明，其后为郑氏与三藩'),
      (TUN, 'Southern Ming', 'Q1198163', 'part', 'Snapshots 1662–1682 of Cliopatria\'s Southern Ming are the Zheng realm on Taiwan (with the Three Feudatories 1673–1682)', 'Cliopatria南明1662—1682年之快照即台湾郑氏（1673—1682年并含三藩）')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #2 Tang, #3 Northern Song,
#     #4 Joseon (this batch, fixed), #5 Kamakura, #11 Ottoman, #12 Rouran, #13 Mongol Empire; S90a Military yardstick;
#     Xuhui's S97 guidance: be sparing with A and S, and flag candidates for Stage 3C)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
STEPPE = G('C', 'Pastoral economy with tribute and trade.', '游牧经济，辅以贡赋与贸易。')
RAT, CAL = {}, {}
def flag(key, en, zh):
    CAL[key] = ('Calibration flag (Stage 3C): ' + en, '校准标记（第3C阶段）：' + zh)
ANC4 = dict(econ=G('B', 'Land survey, tax reforms and Sejong\'s farming manual (Nongsa jikseol) raised yields; little commerce or coinage.', '量田与税制改革、世宗《农事直说》提高产量；商业与货币薄弱。'),
            mil=G('C', 'Held its frontiers against the Jurchen and Japanese pirates (Tsushima, 1419) without sustained expansion.', '抵御女真与倭寇（1419年征对马岛），无持续扩张。'),
            cult=G('B', 'Hangul (1443) and white porcelain are distinctive and well known, but their influence stayed largely within Korea.', '训民正音（1443年）与白瓷独具特色、广为人知，但影响基本限于本国。'),
            tech=G('B', 'Rain gauge (1441), water clocks and improved metal movable type under Sejong.', '世宗朝测雨器（1441年）、自击漏与改良金属活字。'),
            gov=G('A', 'Gyeongguk daejeon code (1485), examination bureaucracy and censorate; rule-bound royal succession.', '《经国大典》（1485年）、科举官僚与台谏；王位更替有章可循。'),
            soc=G('B', 'Relief granaries and medical offices in the capital; yangban privilege and hereditary slavery limited mobility.', '京城有义仓与惠民署；两班特权与世袭奴婢限制流动。'))
RAT[JOS] = [ANC4,
            dict(econ=G('D', 'The Imjin War cut the registered farmland to about a third of its pre-war extent.', '壬辰倭乱使在册耕地减至战前约三分之一。'),
                 mil=G('B', 'Yi Sun-sin\'s navy helped defeat Japan\'s invasions, but Joseon fell to the Manchus (1637).', '李舜臣水军助败日本入侵，然终降于清（1637年）。'),
                 cult=G('C', 'Heo Gyun\'s Tale of Hong Gildong; much heritage burned in the wars.', '许筠《洪吉童传》；大量文物毁于战火。'),
                 tech=G('B', 'Turtle ships, the hwacha and Heo Jun\'s medical compendium Donguibogam (1613).', '龟船、火车与许浚之《东医宝鉴》（1613年）。'),
                 gov=G('C', 'Factional strife, Gwanghaegun\'s deposition (1623) and Yi Gwal\'s revolt (1624).', '党争，光海君被废（1623年），李适之乱（1624年）。'),
                 soc=G('D', 'Famine, epidemics and the enslavement of captives in two invasions.', '饥荒、疫病与两次战乱中被掳为奴者。')),
            dict(econ=G('B', 'The Daedong rice tax and copper coin (Sangpyeong tongbo, 1678) spread markets.', '大同法与常平通宝（1678年）促进市场发展。'),
                 mil=G('C', 'No major wars; the northern expedition was never launched.', '无大战；北伐终未成行。'),
                 cult=G('B', 'Early Silhak scholarship and vernacular fiction (Kim Man-jung\'s The Cloud Dream of the Nine).', '实学初兴与韩文小说（金万重《九云梦》）。'),
                 tech=STD, gov=G('C', 'Rites controversies and repeated factional purges under Sukjong.', '礼讼之争与肃宗朝屡次换局。'),
                 soc=G('C', 'The Gyeongsin famine (1670–1671) killed perhaps a million people.', '庚辛大饥荒（1670—1671年）或致百万人死亡。')),
            dict(econ=G('B', 'Commercial growth, private merchants and the equal service reform (1750).', '商业发展、私商兴起与均役法（1750年）。'),
                 mil=G('C', 'Peace; Jeongjo\'s Jangyongyeong royal guard.', '承平；正祖之壮勇营。'),
                 cult=G('B', 'The Gyujanggak, Silhak scholars (Jeong Yak-yong, Pak Ji-won) and Kim Hong-do\'s genre painting.', '奎章阁，实学家丁若镛、朴趾源，金弘道风俗画。'),
                 tech=G('B', 'Hwaseong fortress (1796), built with Jeong Yak-yong\'s cranes and pulleys.', '以丁若镛之起重滑轮营建华城（1796年）。'),
                 gov=G('B', 'The impartiality policy curbed factional strife; the Sok daejeon code (1746).', '荡平策抑制党争；《续大典》（1746年）。'),
                 soc=G('C', 'Relief and lighter military taxes, but a rigid status order.', '赈济与减轻军役税，然身份秩序僵化。')),
            dict(econ=G('C', 'The land, military and grain-loan administrations grew corrupt.', '田政、军政、还谷“三政”紊乱。'),
                 mil=G('C', 'No foreign war; the Hong Gyeong-nae revolt suppressed (1812).', '无对外战争；平定洪景来之乱（1812年）。'),
                 cult=G('B', 'Kim Jeong-hui\'s calligraphy and Jeong Yak-yong\'s writings in exile.', '金正喜书法与丁若镛流放中之著述。'),
                 tech=STD, gov=G('D', 'Consort clans sold offices and ruled through child kings.', '外戚卖官鬻爵，挟幼主执政。'),
                 soc=G('D', 'Revolts (1811–1812, 1862), cholera (1821) and persecutions of Catholics.', '民乱（1811—1812、1862年），霍乱（1821年），迫害天主教徒。')),
            dict(econ=G('C', 'The Daewongun\'s finances, then treaty ports and Japanese trade after 1876.', '大院君之财政，1876年后开港与对日贸易。'),
                 mil=G('D', 'Lost Ganghwa to Japan (1875) and relied on Qing and Japanese troops.', '江华岛为日军所败（1875年），依赖清、日军队。'),
                 cult=G('C', 'Donghak and the first modern newspaper (Hanseong sunbo, 1883).', '东学与首份近代报纸《汉城旬报》（1883年）。'),
                 tech=G('C', 'The first telegraph, arsenal and modern schools.', '首条电报线、机器局与新式学校。'),
                 gov=G('D', 'Coups (1882, 1884), Qing tutelage and the murder of Queen Min (1895).', '政变（1882、1884年），清朝干预，闵妃遇害（1895年）。'),
                 soc=G('D', 'The Donghak war, famine and epidemics.', '东学战争、饥荒与疫病。')),
            dict(econ=G('C', 'The Gwangmu land survey; railways built under foreign concessions.', '光武量田；铁路由外国特许修筑。'),
                 mil=G('D', 'Could not prevent Japanese occupation in the Russo-Japanese War.', '日俄战争中无力阻止日军占领。'),
                 cult=G('C', 'The Independence Club and the newspaper Dongnip sinmun.', '独立协会与《独立新闻》。'),
                 tech=G('C', 'Electric tramway and telephone in Seoul (1899–1902).', '汉城电车与电话（1899—1902年）。'),
                 gov=G('C', 'The Daehan Gukje (1899) declared autocracy; reforms under foreign pressure.', '《大韩国国制》（1899年）宣示专制；列强压力下之改革。'),
                 soc=ORD)]
flag((JOS, 3), 'Culture B, possible A (Silhak, Kim Hong-do).', '文化B，或可为A（实学、金弘道）。')
RYU_R_C = [dict(econ=G('C', 'Tribute trade with the Ming through Naha.', '经那霸对明朝贡贸易。'), mil=G('C', 'Wars among the gusuku lords only.', '仅有诸城按司间之战。'),
                cult=C_LE(), tech=STD, gov=G('C', 'Ming investiture; Chinese settlers of Kume as envoys and scribes.', '受明册封；久米华人任使节与文书。'), soc=C_LE()),
           dict(econ=G('B', 'Shō Hashi\'s trade with China, Japan, Korea and Southeast Asia.', '尚巴志与中国、日本、朝鲜及东南亚之贸易。'),
                mil=G('B', 'Conquered Hokuzan (1416) and Nanzan (1429), uniting Okinawa.', '灭北山（1416年）、南山（1429年），统一冲绳。'),
                cult=C_LE(), tech=STD, gov=G('C', 'A new dynasty at Shuri, still a lordship among lords.', '首里新王朝，仍为诸按司之首。'), soc=C_LE())]
RYU_R = [dict(econ=G('B', 'An entrepôt between China, Japan, Korea and Southeast Asia.', '中国、日本、朝鲜与东南亚间之转口港。'), mil=G('C', 'Internal wars (1453, 1458).', '内乱（1453、1458年）。'),
              cult=G('B', 'The Bankoku Shinryō bell (1458), naming Ryukyu the bridge of nations.', '“万国津梁”钟（1458年）。'), tech=STD,
              gov=G('C', 'Succession disputes ended the First Shō dynasty (1469).', '继承之争终结第一尚氏（1469年）。'), soc=ORD),
         dict(econ=G('B', 'The height of the trade with Melaka, Ayutthaya and Fujian.', '与满剌加、阿瑜陀耶及福建贸易之极盛。'),
              mil=G('B', 'Conquered Yaeyama (1500) and Kume Island.', '征服八重山（1500年）与久米岛。'),
              cult=G('B', 'Shuri Castle, Engaku-ji (1492) and the first Omoro Sōshi songs.', '首里城、圆觉寺（1492年）与最早之《思草纸》歌谣。'), tech=STD,
              gov=G('B', 'Shō Shin brought the lords to Shuri, disarmed them and organised the priestesses.', '尚真令诸按司移居首里、收其兵器并整顿祝女。'), soc=ORD),
         dict(econ=G('C', 'The Southeast Asian trade declined before Portuguese and Chinese competitors.', '东南亚贸易在葡萄牙与中国商人竞争下衰落。'),
              mil=G('D', 'Conquered Amami (1571) but fell to Satsuma within weeks (1609).', '征服奄美（1571年），然数周即为萨摩所灭（1609年）。'),
              cult=G('B', 'The Omoro Sōshi compiled (1531–1623).', '编纂《思草纸》（1531—1623年）。'), tech=STD, gov=ORD, soc=ORD)]
if RYU_END >= 1872:
    RYU_R.append(dict(econ=G('C', 'Trade managed by Satsuma; sugar and sweet potato.', '萨摩掌控贸易；甘蔗与甘薯。'), mil=G('D', 'No army of its own; Satsuma guarded the kingdom.', '无自有军队；由萨摩守护。'),
                      cult=G('B', 'Kumiodori court drama (1719) and Sai On\'s writings.', '组踊（1719年）与蔡温著述。'), tech=STD,
                      gov=G('C', 'Shō Shōken and Sai On reformed the administration under Satsuma\'s eye.', '向象贤、蔡温在萨摩监督下整顿行政。'), soc=ORD))
if RYU_END == 1879:
    RYU_R.append(dict(econ=C_LE(), mil=G('D', 'No army; annexed by Japan.', '无军队；为日本吞并。'), cult=ORD, tech=STD, gov=G('D', 'The kingdom was dismantled by Japan.', '王国为日本所解体。'), soc=C_LE()))
flag((RYU, 'u2'), 'Economy and Governance B, possible A (Shō Shin).', '经济与治理B，或可为A（尚真）。')
if ONE:
    RAT[RYU] = RYU_R_C + RYU_R
else:
    RAT[CHU] = RYU_R_C; RAT[RYU] = RYU_R
RAT[HOK] = [dict(econ=C_LE('tribute and sulfur trade with the Ming.', '对明朝贡与硫磺贸易。'), mil=G('C', 'Fought Chūzan until Nakijin fell (1416).', '与中山相争，至今归仁陷落（1416年）。'),
                 cult=C_LE(), tech=STD, gov=C_LE('a gusuku lord styled king by the Ming.', '受明封王之城主。'), soc=C_LE())]
RAT[NAN] = [dict(econ=C_LE('tribute missions to the Ming.', '对明朝贡。'), mil=G('C', 'Fell to Chūzan amid a succession dispute (1429).', '于继承之争中为中山所灭（1429年）。'),
                 cult=C_LE(), tech=STD, gov=G('D', 'Rival claimants and the murder of Ōōso (1413).', '王位竞争与汪应祖遇弑（1413年）。'), soc=C_LE())]
RAT[RIN] = [dict(econ=ORD, mil=G('B', 'Seized Samdrubtse (1435) and dominated Tsang in the Phagmodrupa civil war.', '夺取桑珠孜（1435年），于帕竹内乱中称雄后藏。'), cult=ORD, tech=STD,
                 gov=G('C', 'Hereditary lords ruling through dzong governors.', '世袭领主以宗本统治。'), soc=ORD),
            dict(econ=ORD, mil=G('B', 'Took Lhasa (1498) and held suzerainty over Guge.', '取拉萨（1498年），宗主古格。'),
                 cult=G('B', 'Patrons of Karma Kagyu and Sakya scholarship and painting.', '噶玛噶举与萨迦学术、绘画之施主。'), tech=STD,
                 gov=G('C', 'Donyo Dorje\'s near-absolute authority, but no lasting institutions.', '顿月多吉权威几近绝对，然无持久制度。'), soc=ORD),
            dict(econ=ORD, mil=G('D', 'Driven from Lhasa (1517), beaten in Mangyül (1555) and overthrown (1565).', '被逐出拉萨（1517年），败于芒域（1555年），终被推翻（1565年）。'),
                 cult=G('C', 'Ngawang Jigme Drakpa\'s writings and the Ngak Drupma silk painting.', '阿旺晋美扎巴之著述与丝绣唐卡。'), tech=STD,
                 gov=G('D', 'An obscure succession and the revolt of the Samdrubtse governor (1557).', '继承不明，桑珠孜宗本叛乱（1557年）。'), soc=ORD)]
RAT[TSA] = [dict(econ=ORD, mil=G('B', 'Defeated the Rinpungpa (1565) and invaded Ü (1605).', '击败仁蚌巴（1565年），进攻前藏（1605年）。'), cult=ORD, tech=STD,
                 gov=G('C', 'Kings ruling through dzong governors, with co-ruling sons.', '藏巴王以宗本统治，诸子共治。'), soc=ORD),
            dict(econ=ORD, mil=G('B', 'Conquered Ü (1618) and beat the Mongols and the Ü lords (1621).', '征服前藏（1618年），击败蒙古与前藏贵族（1621年）。'),
                 cult=G('C', 'Patrons of the Karma Kagyu; the Tashi Zilnon monastery at Shigatse.', '噶玛噶举施主；日喀则扎西孜伦寺。'), tech=STD,
                 gov=G('B', 'Karma Tenkyong\'s law code (the Sixteen Codes) for Central Tibet.', '噶玛丹迥旺波为卫藏所颁之《十六法典》。'),
                 soc=G('C', 'Sectarian war with the Gelug and their Mongol allies.', '与格鲁派及其蒙古盟友之教派战争。'))]
RAT[TUR] = [dict(econ=G('C', 'Oasis farming and the caravan trade to the Ming.', '绿洲农业与通明商路。'), mil=G('C', 'Seized Hami twice (1488, 1493) but lost to Shaybani (1503).', '两度夺取哈密（1488、1493年），然败于昔班尼（1503年）。'),
                 cult=C_LE(), tech=STD, gov=ORD, soc=C_LE()),
            dict(econ=G('C', 'Silk Road trade, interrupted by the closing of the Jiayu Pass.', '丝路贸易，因嘉峪关闭关而中断。'),
                 mil=G('B', 'Conquered Hami (1513) and raided Suzhou and Ganzhou (1517–1528).', '灭哈密（1513年），袭扰肃州、甘州（1517—1528年）。'),
                 cult=G('C', 'The conversion of Hami and the eastern oases to Islam.', '哈密与东部绿洲改宗伊斯兰教。'), tech=STD, gov=ORD, soc=C_LE()),
            dict(econ=C_LE(), mil=G('D', 'Civil war between the brothers and conquest by Yarkent (1570).', '兄弟内战，终为叶尔羌所灭（1570年）。'), cult=C_LE(), tech=STD,
                 gov=G('D', 'The khanate divided between Shah Khan and Muhammad.', '汗国为沙汗与马黑麻所分。'), soc=C_LE())]
RAT[YAR] = [dict(econ=G('C', 'Oasis agriculture and the caravan trade.', '绿洲农业与商队贸易。'), mil=G('B', 'Conquered Kashgaria (1514) and raided Ladakh and Kashmir (1531–1533).', '征服喀什噶尔（1514年），入侵拉达克与克什米尔（1531—1533年）。'),
                 cult=G('B', 'Mirza Haidar\'s Tarikh-i Rashidi (1546) and the Twelve Muqam at Abdurashid\'s court.', '米儿咱·海答儿《拉失德史》（1546年）与阿不都拉失德汗宫廷之十二木卡姆。'), tech=STD,
                 gov=G('C', 'Khans with Dughlat amirs; Abdurashid broke the Dughlats.', '诸汗与朵豁剌惕异密；阿不都拉失德汗削朵豁剌惕之权。'), soc=ORD),
            dict(econ=ORD, mil=G('C', 'Took Turpan (1570); later wars among the khans.', '取吐鲁番（1570年）；后诸汗相争。'),
                 cult=G('C', 'The Naqshbandi khojas spread their orders.', '纳克什班迪和卓传播其教团。'), tech=STD,
                 gov=G('D', 'Brothers and sons fought for the throne after 1618.', '1618年后兄弟子侄争位。'), soc=ORD),
            dict(econ=ORD, mil=G('D', 'Conquered by the Dzungars (1678–1680).', '为准噶尔所征服（1678—1680年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'Rival khoja factions made and unmade khans.', '和卓派系废立诸汗。'), soc=ORD)]
if YAR_END == 1705:
    RAT[YAR].append(dict(econ=C_LE(), mil=G('D', 'Khans installed by the Dzungars; Afaq Khoja\'s rule.', '诸汗由准噶尔扶立；阿帕克和卓执政。'), cult=ORD, tech=STD,
                         gov=G('D', 'Khans and khojas appointed and removed by the Dzungars.', '诸汗与和卓由准噶尔废立。'), soc=ORD))
RAT[AZU] = [dict(econ=G('B', 'Free markets, the abolition of toll barriers and Sakai\'s trade.', '乐市乐座、废关所与堺港贸易。'),
                 mil=G('B', 'Musket volleys at Nagashino (1575) and the defeat of the Ikkō leagues united central Japan.', '长篠之战（1575年）火枪齐射与镇压一向一揆，统一近畿。'),
                 cult=G('B', 'Azuchi Castle, the Kanō school and the rise of the tea ceremony.', '安土城、狩野派与茶道之兴。'),
                 tech=G('B', 'Firearms made in quantity and used in massed volleys.', '大量制造火枪并用于齐射。'),
                 gov=G('B', 'Nobunaga ended the shogunate and broke the warrior monks.', '信长终结幕府并摧毁僧兵势力。'),
                 soc=G('C', 'Massacres at the Enryaku-ji (1571) and Nagashima (1574).', '延历寺（1571年）与长岛（1574年）之屠杀。')),
            dict(econ=G('B', 'The Taikō land survey and the silver of Iwami and Ikuno.', '太阁检地与石见、生野之银。'),
                 mil=G('A', 'Unified Japan (1590) and invaded Korea with some 150,000 men, though the invasion failed.', '统一日本（1590年），以约十五万人侵朝，然终失败。'),
                 cult=G('B', 'Momoyama art: Himeji Castle, Kanō screens and Sen no Rikyū\'s wabi tea.', '桃山美术：姬路城、狩野派屏风与千利休之侘茶。'), tech=G('B', 'Castle engineering and mining (Ikuno, Iwami).', '筑城技术与采矿（生野、石见）。'),
                 gov=G('B', 'The sword hunt (1588) and class edicts set the order the Tokugawa kept.', '刀狩令（1588年）与身份统制令奠定德川沿用之秩序。'),
                 soc=G('C', 'A frozen class order; the costs of the Korean war.', '身份固化；侵朝战争之负担。'))]
flag((AZU, 0), 'Military B, possible A (Nagashino and the unification of central Japan).', '军事B，或可为A（长篠之战与统一近畿）。')
flag((AZU, 1), 'Military A; Culture and Governance B, possible A (Momoyama art; the sword hunt and land survey).', '军事A；文化与治理B，或可为A（桃山美术；刀狩与检地）。')
RAT[EDO] = [dict(econ=G('B', 'Unified coinage, the Tōkaidō and the red-seal ship trade before seclusion.', '统一货币、东海道与锁国前之朱印船贸易。'),
                 mil=G('B', 'Destroyed the Toyotomi (1615) and crushed the Shimabara rising (1638).', '灭丰臣氏（1615年），镇压岛原之乱（1638年）。'),
                 cult=G('B', 'Nikkō Tōshō-gū and the Rinpa school of Sōtatsu.', '日光东照宫与宗达之琳派。'), tech=G('C', 'Mining and castle building; gun-making declined.', '采矿与筑城；火器制造衰落。'),
                 gov=G('A', 'Alternate attendance and the Laws for the Military Houses held some 260 domains in check.', '参勤交代与《武家诸法度》节制约260藩。'),
                 soc=G('C', 'A hereditary class order; persecution of Christians.', '世袭身份秩序；迫害基督徒。')),
            dict(econ=G('A', 'Osaka\'s rice market and merchant houses; Edo grew to about a million people.', '大阪米市与商家；江户人口增至约百万。'),
                 mil=G('C', 'Long peace without wars.', '长期承平，无战事。'),
                 cult=G('A', 'Bashō, Saikaku and Chikamatsu; ukiyo-e begins with Moronobu.', '芭蕉、西鹤与近松；菱川师宣开浮世绘。'),
                 tech=G('B', 'Seki Takakazu\'s mathematics and Miyazaki Yasusada\'s farming manual (1697).', '关孝和之和算与宫崎安贞《农业全书》（1697年）。'),
                 gov=G('B', 'Civil rule and a stable succession, despite Tsunayoshi\'s edicts.', '文治政治与平稳继承，虽有纲吉之令。'),
                 soc=G('B', 'Peace and spreading literacy in temple schools.', '承平与寺子屋普及识字。')),
            dict(econ=G('B', 'The Kyōhō reforms and the Dōjima rice futures market (1730).', '享保改革与堂岛米期货市场（1730年）。'), mil=G('C', 'Long peace without wars.', '长期承平，无战事。'),
                 cult=G('B', 'Dutch learning and Suzuki Harunobu\'s full-colour prints.', '兰学与铃木春信之锦绘。'), tech=G('B', 'Sugita Genpaku\'s translated anatomy (1774).', '杉田玄白译《解体新书》（1774年）。'),
                 gov=G('B', 'Yoshimune\'s reforms and the legal code of 1742.', '吉宗之改革与《公事方御定书》（1742年）。'),
                 soc=G('C', 'The Kyōhō (1732) and Tenmei (1782–1788) famines.', '享保（1732年）与天明（1782—1788年）饥荒。')),
            dict(econ=G('B', 'Rural industry and domain monopolies; the Tenpō crisis.', '农村手工业与藩专卖；天保危机。'), mil=G('C', 'Coastal defence against Russian and British ships.', '防备俄、英船只之海防。'),
                 cult=G('A', 'Hokusai and Hiroshige, kabuki and Motoori Norinaga\'s national learning.', '北斋与广重、歌舞伎、本居宣长之国学。'),
                 tech=G('B', 'Inō Tadataka\'s survey maps of Japan (1800–1816).', '伊能忠敬之日本实测地图（1800—1816年）。'),
                 gov=G('C', 'The Kansei and Tenpō reforms failed to restore the finances.', '宽政与天保改革未能整顿财政。'),
                 soc=G('C', 'The Tenpō famine and Ōshio Heihachirō\'s revolt (1837).', '天保饥荒与大盐平八郎之乱（1837年）。')),
            dict(econ=G('C', 'Treaty ports, inflation and the outflow of gold.', '开港、通货膨胀与黄金外流。'), mil=G('D', 'Lost the second war on Chōshū (1866) and the Boshin War.', '第二次长州征伐失败（1866年），败于戊辰战争。'),
                 cult=G('C', 'Western learning and the first missions abroad (1860).', '洋学与首批遣外使节（1860年）。'), tech=G('B', 'Nagasaki naval training and the Yokosuka shipyard (1865).', '长崎海军传习所与横须贺造船所（1865年）。'),
                 gov=G('D', 'Lost control to Satsuma and Chōshū and returned power (1867).', '失控于萨摩、长州，大政奉还（1867年）。'),
                 soc=G('C', 'Unrest, cholera (1858) and the eejanaika riots.', '动荡、霍乱（1858年）与“岂不善哉”骚动。'))]
flag((EDO, 0), 'Governance A (the bakuhan system).', '治理A（幕藩体制）。')
flag((EDO, 1), 'Economy and Culture A (Genroku).', '经济与文化A（元禄）。')
flag((EDO, 3), 'Culture A (Hokusai, Hiroshige).', '文化A（北斋、广重）。')
TUN_R = []
if TUN0 < 1661:
    TUN_R.append(dict(econ=G('B', 'The Zheng trade from Japan to Southeast Asia financed the regime.', '郑氏往来日本与东南亚之贸易支撑政权。'),
                      mil=G('B', 'A large fleet raided Fujian and Zhejiang but was routed at Nanjing (1659).', '庞大水师转战闽浙，然于南京之役溃败（1659年）。'),
                      cult=ORD, tech=STD, gov=G('C', 'Six offices at Siming under the nominal Yongli court.', '名义奉永历朝廷，于思明州设六官。'), soc=C_LE()))
TUN_R.append(dict(econ=G('B', 'Sugar, deer hides and the Japan trade; military farms opened Taiwan\'s plains.', '蔗糖、鹿皮与对日贸易；屯田开发台湾平原。'),
                  mil=G('B', 'Took Fort Zeelandia from the Dutch East India Company (1662).', '自荷兰东印度公司手中夺取热兰遮城（1662年）。'),
                  cult=G('C', 'The first Confucian temple and examinations on Taiwan (1666).', '台湾首座孔庙与科举（1666年）。'), tech=STD,
                  gov=G('C', 'Chen Yonghua\'s administration; Feng Xifan\'s coup (1681).', '陈永华之治理；冯锡范政变（1681年）。'), soc=ORD))
RAT[TUN] = TUN_R
RAT[DZU] = [dict(econ=STEPPE, mil=G('B', 'Raided the Kazakhs and captured their khan (1635).', '袭击哈萨克并俘其汗（1635年）。'),
                 cult=G('B', 'Zaya Pandita\'s Clear Script (1648) for the Oirat language.', '咱雅班第达为卫拉特语所创之托忒文（1648年）。'), tech=STD,
                 gov=G('B', 'The Mongol–Oirat Code (1640) bound the Oirat and Khalkha princes.', '《蒙古—卫拉特法典》（1640年）约束卫拉特与喀尔喀诸王公。'), soc=ORD),
            dict(econ=G('C', 'Tribute from the Tarim oases and trade with Russia.', '塔里木绿洲之贡赋与对俄贸易。'),
                 mil=G('A', 'Conquered the Tarim Basin (1680) and Tashkent (1684) and overran Khalkha (1688).', '征服塔里木盆地（1680年）与塔什干（1684年），侵占喀尔喀（1688年）。'),
                 cult=ORD, tech=STD, gov=G('C', 'Galdan\'s personal rule; Tsewang Rabtan broke away (1689).', '噶尔丹个人统治；策妄阿拉布坦自立（1689年）。'), soc=ORD),
            dict(econ=G('B', 'Copper coins, iron works and farming colonies of Tarim peasants.', '铸铜币、冶铁与塔里木农民屯垦。'),
                 mil=G('A', 'Crushed the Kazakhs (1723), took Tibet (1717) and destroyed a Qing army at Hoton Nor (1731).', '重创哈萨克（1723年），取西藏（1717年），于和通淖尔全歼清军（1731年）。'),
                 cult=ORD, tech=G('B', 'Cannon cast with the help of the Swedish prisoner Johan Gustaf Renat.', '借瑞典俘虏雷纳特之助铸炮。'),
                 gov=G('B', 'Strong khong tayiji ruling the ulus and the Tarim through their officials.', '强势浑台吉以官员统辖诸兀鲁思与塔里木。'), soc=ORD),
            dict(econ=G('C', 'Trade with Russia and the Qing, disrupted by civil war.', '对俄、对清贸易，为内战所阻。'), mil=G('D', 'Civil war and destruction by the Qing (1755–1757).', '内战，终为清所灭（1755—1757年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'Usurpations and murders among the princes (1745–1755).', '诸台吉篡夺相杀（1745—1755年）。'),
                 soc=G('D', 'Smallpox and the Qing massacres destroyed the Dzungar people.', '天花与清军屠杀几尽灭准噶尔部众。'))]
flag((DZU, 1), 'Military A (Galdan\'s conquests).', '军事A（噶尔丹之征服）。')
flag((DZU, 2), 'Military A (Tsewang Rabtan, Galdan Tseren).', '军事A（策妄阿拉布坦、噶尔丹策零）。')
RAT[KHO] = [dict(econ=ORD, mil=G('B', 'Conquered Kokonor (1637), Kham (1641) and Tsang (1642).', '征服青海（1637年）、康区（1641年）与后藏（1642年）。') if KHO0 == 1637 else G('B', 'Conquered Tsang (1642) after Kokonor and Kham.', '继青海、康区之后征服后藏（1642年）。'),
                 cult=G('B', 'The Potala Palace begun (1645) under the Great Fifth.', '五世达赖时始建布达拉宫（1645年）。'), tech=STD,
                 gov=G('B', 'The Ganden Phodrang united Tibet under the Dalai Lama, with Güshi as king.', '甘丹颇章统一西藏于达赖喇嘛之下，固始汗为王。'), soc=ORD),
            dict(econ=ORD, mil=G('C', 'Won western Tibet in the war with Ladakh (1679–1684).', '藏拉战争中取得阿里（1679—1684年）。'),
                 cult=G('B', 'The Great Fifth\'s writings and Sangye Gyatso\'s medical paintings.', '五世达赖之著述与桑结嘉措之医学唐卡。'), tech=G('C', 'Sangye Gyatso\'s medical treatise, the Blue Beryl.', '桑结嘉措之医著《蓝琉璃》。'),
                 gov=G('B', 'The desi governed; the Great Fifth\'s death was concealed for fifteen years.', '第悉执政；五世达赖之死秘而不宣十五年。'), soc=ORD),
            dict(econ=ORD, mil=G('D', 'Lost Tibet to the Dzungars (1717).', '西藏为准噶尔所夺（1717年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'Lhazang\'s coup and the deposition of the 6th Dalai Lama split Tibet.', '拉藏汗之变与废六世达赖使西藏分裂。'), soc=ORD)]
flag((KHO, 1), 'Culture B, possible A (the Potala and the Great Fifth\'s court).', '文化B，或可为A（布达拉宫与五世达赖之朝廷）。')
RAT[SHUN] = [dict(econ=G('D', 'Requisitions and plunder; no stable revenue.', '征敛掠夺；无稳定财源。'), mil=G('B', 'Took Beijing (1644) but was routed at Shanhai Pass.', '攻陷北京（1644年），然于山海关溃败。'),
                  cult=ORD, tech=STD, gov=G('D', 'A court of a few weeks in Beijing that tortured officials for silver.', '北京朝廷仅数周，拷掠官员索银。'), soc=G('D', 'Famine, war and the sack of Beijing.', '饥荒、战乱与北京遭劫。'))]
RAT[XI] = [dict(econ=G('D', 'Plunder and the ruin of Sichuan\'s farms.', '掠夺与四川农业之毁。'), mil=G('C', 'Conquered Sichuan (1644) and fell to the Qing (1647).', '取四川（1644年），终亡于清（1647年）。'),
                cult=ORD, tech=STD, gov=G('D', 'Purges of officials, gentry and examination candidates.', '屠戮官员、士绅与应试士子。'), soc=G('D', 'Massacres and war depopulated Sichuan.', '屠杀与战乱使四川人口锐减。'))]
RAT[SMING] = [dict(econ=G('C', 'The Yangtze economy, lost in 1645; then the war economy of the south.', '长江流域经济，1645年即失；后为南方之战时经济。'), mil=G('D', 'Lost Nanjing and Fujian (1645–1646) and Guangdong and Guangxi (1650).', '失南京、福建（1645—1646年）与两广（1650年）。'),
                   cult=G('B', 'Huang Zongxi, Gu Yanwu and Wang Fuzhi served the resistance.', '黄宗羲、顾炎武、王夫之投身抗清。'), tech=STD,
                   gov=G('D', 'Factional strife and the rival courts of Longwu, Shaowu, Yongli and Lu.', '党争与隆武、绍武、永历、鲁王诸朝廷并立。'), soc=G('D', 'The Yangzhou massacre (1645) and the sack of Guangzhou (1650).', '扬州十日（1645年）与广州屠城（1650年）。')),
              dict(econ=G('D', 'Requisitions in Yunnan and Guizhou.', '征敛于云贵。'), mil=G('B', 'Li Dingguo\'s victories at Guilin and Hengzhou (1652).', '李定国桂林、衡州大捷（1652年）。'),
                   cult=C_LE(), tech=STD, gov=G('D', 'Sun Kewang held the emperor captive.', '孙可望挟持永历帝。'), soc=G('D', 'War across the south-west.', '西南战乱。')),
              dict(econ=G('D', 'War in Yunnan and flight to Burma.', '云南战乱与出奔缅甸。'), mil=G('D', 'Lost Yunnan (1659); the emperor fled to Burma.', '失云南（1659年）；永历帝奔缅甸。'),
                   cult=C_LE(), tech=STD, gov=G('D', 'A fugitive court, handed over by Burma (1661).', '流亡朝廷，为缅甸所献（1661年）。'), soc=G('D', 'War and flight.', '战乱与流离。'))]
SRC_B = (JOS, AZU, EDO, DZU, KHO, SMING, TUN, TSA, RIN)
RKEY = {}
if ONE:
    for i, k in enumerate(['c1', 'c2', 'u1', 'u2', 'u3', 's', 'd'][:len(PH[RYU])]):
        RKEY[(RYU, i)] = k
else:
    for i, k in enumerate(['u1', 'u2', 'u3', 's', 'd'][:len(PH[RYU])]):
        RKEY[(RYU, i)] = k
for pid in [p for p in ALL if p in RAT]:
    ids, rows_ = PH[pid], RAT[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for i, (sid, g) in enumerate(zip(ids, rows_)):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        key = (pid, RKEY.get((pid, i), i))
        if g is ANC4:
            f['note_en'], f['note_zh'] = 'Rubric anchor #4 (docs/rating-rubric.md §5): grades and lines fixed there.', '评级标尺锚点4（docs/rating-rubric.md §5）：等级与理由以该处为准。'
        elif key in CAL:
            f['note_en'], f['note_zh'] = CAL[key]
        d.set_rating(sid, source='enwiki;britannica' if pid in SRC_B else 'enwiki', rated_on='2026-11-09', **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()

# ------------------------------------------------------------------ 12. rubric anchor #4: re-cut phase (§1a Ph9; rubric §5 note)
p = 'docs/rating-rubric.md'
txt = open(p, encoding='utf-8').read()
for old, new in [('| 4 | Joseon · P00681-01 (1392–1591) |', '| 4 | Joseon · P00681-01 (1392–1592) |'),
                 ('**4. Joseon · Founding and institutional consolidation (1392–1591)** — *Joseon; Sejong the Great; Hangul; Gyeongguk daejeon*',
                  '**4. Joseon · Founding and institutional consolidation (1392–1592)** — *Joseon; Sejong the Great; Hangul; Gyeongguk daejeon*. *Re-phased in S100 (Ph9): the phase now ends with the Japanese invasion (1592), the shared boundary year; ID and grades unchanged.*')]:
    assert old in txt, old
    txt = txt.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(txt)
print('S100: switches', SW, 'phases', {k: v for k, v in PH.items()})
