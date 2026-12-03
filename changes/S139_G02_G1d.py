"""S139 — S3-G02-G1d: Maluku — the fourth part of the Southeast Asia gap-filling batch G1.
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S139-G02-G1d.md. Template: changes/S138_G02_G1c.py.

G1d (S137 plan: Maluku and Sulawesi) is split for size, as G1a–G1c were: G1d Maluku (this script: the four kingdoms of the
Maloko Kie Raha, with Siau and Bolaang Mongondow tested) and G1e South Sulawesi and Sumbawa (Gowa with Tallo, Bone, Wajo,
Luwu; Soppeng and the Mandar league, Bima and Buton tested; R7 and the Bongaya treaty of 1667).

Polities (2): Sultanate of Tidore P00723, Sultanate of Ternate P00747.
Adds (S128 plan, R1 b: negeri tested singly): Sultanate of Jailolo (C078), Sultanate of Bacan (C079).
Records: Jailolo under Ternate (1551–1656) i5_v3; the restored Jailolo of Nuku (1797–1832) i5_v1; Siau and Bolaang
Mongondow (C080) defer.

Switches (recommendation first; see the report):
  D1 R7 in Maluku (which VOC contract ends the kingdoms):
      'a' the contracts that turned an ally into a vassal (leen): Ternate 17 July 1683, Tidore 1780, Bacan April 1667 — the
          reading R7 itself names for Ternate (1683) and Tidore (1797 a real recovery), and the same kind of contract as the
          Balinese ones counted in S137 D1 a (lands recognised as the Company's or the Netherlands Indies');
    | 'b' the first exclusive (monopoly) contracts: Ternate 26 May 1607, Bacan 1609, Tidore 1657 (the VOC-backed accession
          of Saifuddin with the clove-extirpation contract); Tidore keeps Nuku's span 1797–1806; needs standards v1.45
          (R7's example "Ternate 1683" replaced).
  D2 Tidore's start (legacy 1450, unsourced):
      'a' c. 1475: Ciri Leliatu, the first ruler of Tidore known from a contemporary witness (his son al-Mansur told the
          Spanish of his death, 1521; al-Mansur born c. 1475), the North Malukan rulers having accepted Islam in the
          1460s–1470s; the eight earlier kolano are known only from the royal genealogy (v1.16);
    | 'b' 1450 (legacy).

Run from the repo root:  python changes/S139_G02_G1d.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S139_{k}', 'a') for k in ('D1', 'D2')}
assert all(v in 'ab' for v in SW.values()), SW
A = SW['D1'] == 'a'
d = Data('.', session='S139')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
TID, TER = 'P00723', 'P00747'
PORT, SPAIN, VOC, UK = 'P00528', 'P00579', 'P00812', 'P00859'

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_ternate', 'Encyclopaedia Britannica, "Ternate Island" (print article 588062)', 'https://www.britannica.com/place/Ternate-Island', DATE,
         'Read through the print version: an important sultanate from the 15th to the 17th century; the Portuguese arrived in 1512 and built a fort in 1522; the people of Ternate took the fort and expelled the Portuguese (1574); in 1606 the sultan signed a treaty with the Dutch granting them a spice monopoly; restriction of clove production caused revolts in 1650 and 1679; the sultan became a vassal of the Dutch East India Company'),
        ('britannica_tidore', 'Encyclopaedia Britannica, "Tidore Island"', 'https://www.britannica.com/place/Tidore-Island', DATE,
         'Read through a search extract: the Portuguese arrived in 1521, destroyed the capital and built a fort (1578); the Spanish kept a foothold well into the 17th century, aiding the Tidorese against Ternate and the Dutch; the Dutch conquered the island in 1654 but recognised the sultan\'s nominal power'),
        ('rahman2024', 'Abd. Rahman, "Indigenous Populations, Plantations, and Agrarian Conflicts in Rural North Maluku during the Colonial Period from the 17th to the 20th Century", Indonesian Historical Studies 8(1) (2024), pp. 1–25, doi:10.14710/ihis.v7i1.15936', 'https://ejournal2.undip.ac.id/index.php/ihis/article/download/15936/11133', DATE,
         'Read through a summary of the full text: in the 17th century Ternate, Tidore and Bacan had formal, written relations with the VOC; the Ternate–VOC agreement of 31 January 1652 (signed in Batavia) let the Company fell all clove trees in the sultanate for an annual compensation and put Hoamoal under the Company in Ambon; in 1779 Patra Alam and Tidore\'s officials were compelled to recognise the sovereignty of the Company over their sultanate'),
        ('swadling_plumes', 'Pamela Swadling, Plumes from Paradise (Sydney University Press, open edition 2019), ch. 6, "Sultans, suzerains and the colonial division of New Guinea"', 'https://open.sydneyuniversitypress.com.au/9781743325445/pfp-sultans-suzerains-and-the-colonial-division-of-new-guinea.html', DATE,
         'Read through a summary of the chapter: the Company influenced the choice of the sultan of Tidore who took the throne in 1657 ("their man"); first formal treaty in 1660 after the Spanish-Portuguese were ousted; treaty of 1667, renewed 1689; contracts of 1700, 1733 and 1780; the 1872 contract left Tidore only feudal tenure')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7A = ('R7 (standards v1.42) as it names Ternate 1683: the contract that turned an ally into a vassal counts (S139 D1 a)', 'R7（标准v1.42）依其所举特尔纳特1683年之例：以盟友降为藩属之约为准（S139 D1 a）')
R7B = ('R7 read literally (S139 D1 b): the first exclusive (monopoly) contract with the VOC counts', 'R7按字面（S139 D1 b）：以首份与荷兰东印度公司之专营约为准')
LRM = ('enwiki "List of rulers of Maluku" (after Valentijn, de Clercq, van Fraassen and Truhart)', '英文维基“马鲁古君主列表”（据瓦伦泰因、德克莱克、范弗拉森与特鲁哈特）')
TER_END = 1683 if A else 1607
TID_S = 1475 if SW['D2'] == 'a' else 1450
TID_E1 = 1780 if A else 1657
BAC_END = 1667 if A else 1609

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. polities: enwiki titles, founders
for pid, title in [(TER, 'Sultanate of Ternate'), (TID, 'Sultanate of Tidore')]:
    d.set_polity(pid, enwiki=title, source=W)

# ------------------------------------------------------------------ 2. adds (S128 screening C078, C079)
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

JAI_PH = [P(1514, 1533, 'Yusuf and the regency', '优素福与摄政',
            'From the first record of Jailolo under Sultan Yusuf (in power before 1514; Pires): the only real port of Halmahera, allied with Tidore and the Spanish against Portuguese-backed Ternate, the regency for the child Firuz Alauddin after Yusuf\'s death (1530), until the Portuguese destroyed the royal centre (1533).',
            '自优素福苏丹治下之吉洛洛首见记载（1514年前已在位；皮雷斯）起：哈马黑拉唯一之良港，与蒂多雷及西班牙人结盟以抗葡萄牙所支持之特尔纳特，优素福卒（1530年）后为幼主菲鲁兹·阿拉乌丁摄政，至葡萄牙人毁其王城（1533年）止。'),
          P(1533, 1551, 'Katarabumi', '卡塔拉布米',
            'From the destruction of the royal centre by the Portuguese (1533): Katarabumi, regent and then sultan (c. 1536), allied with the Tobaru and attacked Ternate\'s lands and the Christian villages of Moro from his stone fort on Jailolo Bay, until it fell to Ternate and the Portuguese (March 1551).',
            '自葡萄牙人毁其王城（1533年）起：卡塔拉布米先摄政、后称苏丹（约1536年），与托巴鲁人结盟，自吉洛洛湾之石堡攻特尔纳特属地及莫罗之基督教村落，至其城陷于特尔纳特与葡萄牙人（1551年3月）止。')]
JAI = newp('jailolo', fields={'name_en': 'Sultanate of Jailolo', 'name_zh': '吉洛洛苏丹国', 'enwiki': 'Sultanate of Jailolo', 'founder_en': 'Yusuf', 'founder_zh': '优素福'},
    spans=[{'start': 1514, 'end': 1551, 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
            'note_en': 'S3-G02-G1d (S139): the kingdom on the bay of western Halmahera, one of the four kingdoms of Maluku (Maloko Kie Raha), ruled by the Jika ma-kolano ("ruler of the bay"). ' + R1N[0] + 'counted from its first contemporary record, Sultan Yusuf in power before the Portuguese contact of 1514 (Tomé Pires, Suma Oriental, c. 1515); its earlier history is known only from later traditions (Valentijn 1724; the genealogy from Darajat, son of Jafar Sadik). Traditional (nominal) start: c. 1250 (Valentijn: a strong kingdom in Halmahera by 1250, before Ternate). Pigafetta (1521) found two Muslim kings on Halmahera, Yusuf feared and respected in Maluku. Ends in March 1551, when Ternate under Hairun and the Portuguese captain Bernaldim de Sousa took Katarabumi\'s fort after a long siege: he lost the title of king, became a sangaji (regional lord) under Hairun\'s suzerainty and died in 1552; his successors ruled as Ternate\'s vassals (recorded i5_v3). No independent source could be read; certainty probable. ' + T_A[0] + 'Pires\'s Suma Oriental (c. 1515), within the first half.',
            'note_zh': 'S3-G02-G1d（S139）：哈马黑拉西部海湾之王国，马鲁古四国（Maloko Kie Raha）之一，其主称“吉卡·马·科拉诺”（海湾之主）。' + R1N[1] + '自首份同时代记载起算：1514年葡萄牙人来访前优素福苏丹已在位（托梅·皮雷斯《东方志》，约1515年）；此前之事仅见后世传说（瓦伦泰因1724年；自贾法尔·萨迪克之子达拉贾特起之世系）。传统（名义）起始：约1250年（瓦伦泰因：1250年时已为哈马黑拉强国，早于特尔纳特）。皮加费塔（1521年）记哈马黑拉有二穆斯林王，优素福为马鲁古所敬畏。止于1551年3月：特尔纳特之海伦与葡萄牙军官贝尔纳尔丁·德·索萨久围后攻陷卡塔拉布米之堡，卡塔拉布米失王号，降为海伦宗主下之桑加吉（地方领主），1552年卒；其后继者为特尔纳特之藩属（记为i5_v3）。未能读到独立资料；确定性为probable。' + T_A[1] + '皮雷斯《东方志》（约1515年），在前半期。'}],
    phases=JAI_PH, src=W, reason='S3-G02-G1d (S139): S128 C078 tested, Jailolo added (R1 b)')

BAC_PH = [P(1512, 1557, 'Yusuf and Alauddin I', '优素福与阿拉乌丁一世',
            'From the first record of Bacan (1512; Raja Yusuf in Pires): a realm with more men and ships than Ternate, Tidore or Jailolo, ruling from Kasiruta with influence on Seram and the Papuan islands, the Portuguese raid on the capital (1534), until the accession of Hairun (Dom João) (1557).',
            '自巴占首见记载（1512年；皮雷斯记其王优素福）起：人船之众胜于特尔纳特、蒂多雷与吉洛洛，据卡西鲁塔，势及塞兰与巴布亚诸岛，1534年葡萄牙人袭其都城，至海伦（多姆·若昂）即位（1557年）止。'),
          P(1557, 1609, 'Dom João and Alauddin II', '多姆·若昂与阿拉乌丁二世',
            'From the accession of Hairun (1557), baptised as Dom João: Babullah of Ternate\'s attacks and the poisoning of Dom João (1577), Ternate\'s overlordship, then Alauddin II\'s alliance with the Spanish invasions (1603, 1606)' + (', until the VOC contract (1609).' if A else ', until the first VOC contract, which ends the polity (1609).'),
            '自海伦即位（1557年，受洗名多姆·若昂）起：特尔纳特之巴布拉来攻，毒杀多姆·若昂（1577年），特尔纳特为宗主，继而阿拉乌丁二世助西班牙人入侵（1603、1606年）' + ('，至与荷兰东印度公司订约（1609年）止。' if A else '，至首份与荷兰东印度公司之约（1609年）止，政权终于此。'))]
if A:
    BAC_PH.append(P(1609, 1667, 'The VOC alliance', '与荷兰东印度公司结盟',
            'From Simon Jansz Hoen\'s contract with Alauddin II and the Dutch Fort Barneveld at Labuha (1609): the court moved to Amassing near Labuha, the clove-extirpation contract (1653) and the Great Ambon War, in which Muhammad Ali was killed (1655), until the detailed contract of April 1667.',
            '自西蒙·扬松·胡恩与阿拉乌丁二世订约、荷兰于拉布哈筑巴内费尔特堡（1609年）起：王廷移至拉布哈附近之阿马辛，1653年订灭丁香约，安汶大战中穆罕默德·阿里阵亡（1655年），至1667年4月之详约止。'))
BAC = newp('bacan', fields={'name_en': 'Sultanate of Bacan', 'name_zh': '巴占苏丹国', 'enwiki': 'Sultanate of Bacan', 'founder_en': 'Yusuf', 'founder_zh': '优素福'},
    spans=[{'start': 1512, 'end': BAC_END, 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
            'note_en': 'S3-G02-G1d (S139): the kingdom of the Bacan islands (Kasiruta, Bacan, Mandioli, Obi) south of Halmahera, one of the four kingdoms of Maluku, its ruler the Kolano ma-dehe ("ruler of the far end"). ' + R1N[0] + 'counted from its first record, when the Portuguese reached Maluku (1512) and Pires named its king Raja Yusuf, half-brother of Bayan Sirrullah of Ternate; the earlier kings (Muhammad Bakir, Zainal Abidin) are known only from the Bacan chronicle, which does not fit contemporary sources before the late 16th century. Traditional (nominal) start: 1322 (Valentijn). Ternate dominated it after Babullah had Dom João poisoned (1577) and let Dom Henrique take the throne (1577–1581, investiture, not an installed outsider); Alauddin II recovered its freedom of action after 1583. '
                       + ('Ends in April 1667 (' + R7A[0] + '): after the contract of 1609 (VOC monopoly, Fort Barneveld) and the extirpation contract of 1653, which left the sultans their own wars and succession, Alauddin III\'s detailed contract of April 1667 put Bacan under Company control (enwiki; "Dutch protectorate 1667–1942/1946" in the list); the sale of Obi to the VOC (1682) followed. '
                          if A else
                          'Ends in 1609 (' + R7B[0] + '): Simon Jansz Hoen\'s contract with Alauddin II bound him to the VOC monopoly of the spice trade and placed a Dutch garrison at Fort Barneveld (Labuha). ')
                       + 'Nominal end: 1910 (Muhammad Usman signed the Short Declaration, the full colonial subordination of the sultanate). No independent source could be read; certainty probable. ' + T_A[0] + 'Pires\'s Suma Oriental (c. 1515), within the first half.',
            'note_zh': 'S3-G02-G1d（S139）：哈马黑拉以南巴占群岛（卡西鲁塔、巴占、曼迪奥利、奥比）之王国，马鲁古四国之一，其主称“科拉诺·马·德赫”（远方之主）。' + R1N[1] + '自首见记载起算：1512年葡萄牙人至马鲁古，皮雷斯记其王为优素福，乃特尔纳特之巴扬·西尔鲁拉之异母兄弟；更早之王（穆罕默德·巴基尔、再纳·阿比丁）仅见巴占编年史，16世纪末前与同时代资料不合。传统（名义）起始：1322年（瓦伦泰因）。巴布拉毒杀多姆·若昂（1577年）后特尔纳特支配巴占，许多姆·恩里克即位（1577—1581年，属册封，非外人所立）；1583年后阿拉乌丁二世恢复自主。'
                       + ('止于1667年4月（' + R7A[1] + '）：1609年之约（公司专营、巴内费尔特堡）与1653年灭丁香约仍许苏丹自主战和与继承，阿拉乌丁三世1667年4月之详约则置巴占于公司控制之下（英文维基；名录作“1667—1942/1946年荷兰保护”）；1682年又将奥比售予公司。'
                          if A else
                          '止于1609年（' + R7B[1] + '）：西蒙·扬松·胡恩与阿拉乌丁二世之约使其遵守荷兰东印度公司之香料专营，并于巴内费尔特堡（拉布哈）驻荷兰兵。')
                       + '名义终止：1910年（穆罕默德·乌斯曼签《简短声明》，苏丹国完全受殖民统辖）。未能读到独立资料；确定性为probable。' + T_A[1] + '皮雷斯《东方志》（约1515年），在前半期。'}],
    phases=BAC_PH, src=W, reason='S3-G02-G1d (S139): S128 C079 tested, Bacan added (R1 b)')

# ------------------------------------------------------------------ 3. names
NAMES = [(TER, 'alternative', 'Kingdom of Gapi', '加皮王国', '', '', 'Older name of the kingdom, later renamed after its capital Ternate (enwiki)', '王国旧名，后以都城特尔纳特为名（英文维基）'),
         (TID, 'alternative', 'Duko', '杜科', '', '', 'Older name of Tidore; its ruler was the Kië ma-kolano ("ruler of the mountain")', '蒂多雷旧名；其主称“基耶·马·科拉诺”（山之主）'),
         (JAI, 'alternative', 'Gilolo', '吉洛洛（旧拼）', '', '', 'Older European spelling', '欧洲旧拼法'),
         (BAC, 'alternative', 'Batjan', '巴占（荷兰拼法）', '', '', 'Dutch spelling', '荷兰拼法')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans of the existing polities
d.set_span(TER, 1, start=1486, end=TER_END, start_precision='circa', certainty='probable', source='enwiki;britannica_ternate;rahman2024', drop_phases=True,
           note_en='S3-G02-G1d (S139): the kingdom of the clove island of Ternate, ruled by the Kolano and from Zainal Abidin by sultans, overlord at its height of most of Maluku, Sula, Buru, Hoamoal and the coasts of Sulawesi. Counted from c. 1486, the traditional accession of Zainal Abidin, the first ruler to take the title of sultan and to rule by Islamic law (Valentijn; Hikayat Tanah Hitu); the Portuguese Treatise on the Moluccas (c. 1544) dates the coming of Islam to Ternate 80–90 years earlier. Traditional (nominal) start: 1257 (Momole Cico, Baab Mashur Malamo, the first kolano in Valentijn\'s chronology). The Portuguese built their fort in 1522, deposed Tabariji (1535) and murdered Hairun (1570); Babullah expelled them (1575) and ruled the widest realm. The Spanish took the island (1606); Mudafar Syah I made Ternate the VOC\'s ally (contract of 26 May 1607: Dutch protection, cloves sold only to the Company; Britannica dates it 1606). The VOC insisted on Mandar Syah\'s accession (1648), the backing of one prince of the house, read as investiture as in S134–S136. '
                   + ('Ends on 17 July 1683 (' + R7A[0] + '): after Sibori Amsterdam\'s war (1679–1681) and capture, a new treaty abrogated Ternate\'s status as a formally sovereign state and made it a vassal (leen) of the Company, which thereafter had a decisive voice in the appointment of sultans (enwiki "Sibori Amsterdam"; Britannica: the sultan became a vassal of the VOC). The extirpation contract of 1652 (Rahman 2024: 31 January; enwiki: 31 July), which gave up Hoamoal and the clove trees for an annual payment, left Ternate its own wars and succession. '
                      if A else
                      'Ends on 26 May 1607 (' + R7B[0] + '): Mudafar Syah I\'s contract with Cornelis Matelief made the VOC Ternate\'s protector and bound it to sell its cloves only to the Company (enwiki "Mudafar Syah I"; Britannica, dated 1606). The later contracts (1652 extirpation; 17 July 1683 vassalage) followed. ')
                   + 'Nominal end: 1914 (Sultan Muhammad Usman dethroned by the Dutch after the Jailolo rising; the throne stayed vacant until 1929). ' + T_A[0] + 'Tomé Pires\'s Suma Oriental (c. 1515), naming Bayan Sirrullah, within the first half.',
           note_zh='S3-G02-G1d（S139）：丁香之岛特尔纳特之王国，先由科拉诺、自再纳·阿比丁起由苏丹统治，极盛时为马鲁古大部、苏拉、布鲁、霍阿莫阿尔及苏拉威西沿岸之宗主。自约1486年起算，即传统所记再纳·阿比丁即位之年，其为首位称苏丹、依伊斯兰法治国之君（瓦伦泰因；《希图地纪》）；葡萄牙之《马鲁古论》（约1544年）谓伊斯兰教传入特尔纳特在其80—90年前。传统（名义）起始：1257年（莫莫勒·奇科，即巴布·马舒尔·马拉莫，瓦伦泰因年表之首位科拉诺）。葡萄牙人1522年筑堡，1535年废塔巴里吉，1570年杀海伦；巴布拉逐之（1575年），统治最广之疆域。西班牙人取该岛（1606年）；穆达法尔沙一世使特尔纳特成为荷兰东印度公司盟友（1607年5月26日之约：荷兰保护，丁香只售予公司；大英百科作1606年）。公司坚持立曼达尔沙（1648年），乃支持王室一王子，依S134—S136读作册封。'
                   + ('止于1683年7月17日（' + R7A[1] + '）：西博里·阿姆斯特丹之战（1679—1681年）及其被擒后，新约废除特尔纳特之形式主权，使之为公司之藩属（leen），此后苏丹之任命由公司定夺（英文维基“西博里·阿姆斯特丹”；大英百科：苏丹成为公司之藩属）。1652年之灭丁香约（拉赫曼2024：1月31日；英文维基：7月31日）以年金换取放弃霍阿莫阿尔与丁香树，然仍许特尔纳特自主战和与继承。'
                      if A else
                      '止于1607年5月26日（' + R7B[1] + '）：穆达法尔沙一世与马特利夫之约使荷兰东印度公司为特尔纳特之保护者，丁香只售予公司（英文维基“穆达法尔沙一世”；大英百科作1606年）。其后有1652年灭丁香约与1683年7月17日藩属约。')
                   + '名义终止：1914年（吉洛洛起事后苏丹穆罕默德·乌斯曼为荷兰所废；王位虚悬至1929年）。' + T_A[1] + '托梅·皮雷斯《东方志》（约1515年），记巴扬·西尔鲁拉，在前半期。')
d.set_span(TID, 1, start=TID_S, end=TID_E1, start_precision='circa', certainty='disputed' if SW['D2'] == 'a' else 'probable', source='enwiki;britannica_tidore;swadling_plumes;rahman2024', drop_phases=True,
           note_en='S3-G02-G1d (S139): the kingdom of the island of Tidore, Ternate\'s rival, whose sultans held south-east Halmahera (Gamrange) and were suzerains of the Raja Ampat and Papuan islands. '
                   + ('Counted from c. 1475 (S139 D2 a): Ciri Leliatu (Sultan Jamaluddin), converted by Syekh Mansur, is the first ruler known from a contemporary witness, his son al-Mansur, who told the Spanish (1521) that his father had been killed on a journey to Buru; al-Mansur was born c. 1475 and the North Malukan rulers accepted Islam in the 1460s–1470s (enwiki). The legacy date 1450 has no source. '
                      if SW['D2'] == 'a' else
                      'Counted from 1450 (legacy; S139 D2 b), the traditional reign of Ciri Leliatu (Sultan Jamaluddin), converted by Syekh Mansur; his son al-Mansur told the Spanish (1521) of his death on Buru. ')
                   + 'Traditional (nominal) start: 1081 (the enthronement of Sahjati, the first kolano, in local tradition; the first eight kolano are known only from the genealogy, v1.16). Tidore allied with the Spanish from Magellan\'s ships (1521) and admitted a Portuguese fort (1578) and Spanish garrisons (1606–1663); the Spanish killed Gorontalo (1639) and backed Saidi. The VOC brought Saifuddin to the throne (1657) with Mandar Syah of Ternate (Swadling: "their man"), and the Dutch conquest of 1654 in Britannica left the sultan his power; the contracts of 1660, 1667, 1689, 1700 and 1733 kept Tidore an ally, "one of the most independent kingdoms in the region". '
                   + ('Ends in 1780 (' + R7A[0] + '): after the VOC deposed Jamaluddin (1779), Patra Alam had to sign a contract that abrogated that of 1667 and turned Tidore from an ally into a vassal (enwiki "Nuku of Tidore"); Rahman 2024: Patra Alam and the grandees were compelled to recognise the Company\'s sovereignty (1779). '
                      if A else
                      'Ends in 1657 (' + R7B[0] + '): Saifuddin came to the throne with the VOC\'s arms and agreed to extirpate the clove trees of his realm for a yearly payment (enwiki "Saifuddin of Tidore"; Swadling). ')
                   + T_A[0] + 'Tomé Pires\'s Suma Oriental (c. 1515) and Pigafetta (1521), naming al-Mansur, within the first half.',
           note_zh='S3-G02-G1d（S139）：蒂多雷岛之王国，特尔纳特之敌，其苏丹据哈马黑拉东南（甘兰格），为拉贾安帕特与巴布亚诸岛之宗主。'
                   + ('自约1475年起算（S139 D2 a）：为谢赫·曼苏尔所化之西里·勒利亚图（贾马鲁丁苏丹）乃首位有同时代证人之君——其子曼苏尔1521年告西班牙人其父于赴布鲁途中遇害；曼苏尔约生于1475年，北马鲁古诸王于1460—1470年代接受伊斯兰教（英文维基）。旧数据之1450年无出处。'
                      if SW['D2'] == 'a' else
                      '自1450年起算（旧数据；S139 D2 b），即传统所记为谢赫·曼苏尔所化之西里·勒利亚图（贾马鲁丁苏丹）之在位；其子曼苏尔1521年告西班牙人其父死于布鲁。')
                   + '传统（名义）起始：1081年（地方传说中首位科拉诺萨贾蒂即位；前八位科拉诺仅见世系，v1.16）。自麦哲伦船队来访（1521年）起蒂多雷与西班牙结盟，许葡萄牙筑堡（1578年）及西班牙驻军（1606—1663年）；西班牙人杀戈龙塔洛（1639年）而立赛义迪。荷兰东印度公司与特尔纳特之曼达尔沙扶赛义夫丁即位（1657年；斯沃德林：“他们的人”），大英百科所记1654年荷兰征服仍许苏丹保有其权；1660、1667、1689、1700、1733年诸约使蒂多雷仍为盟友，“该地区最独立的王国之一”。'
                   + ('止于1780年（' + R7A[1] + '）：公司废贾马鲁丁（1779年）后，帕特拉·阿拉姆被迫签约，废1667年之约，蒂多雷由盟友降为藩属（英文维基“蒂多雷的努库”）；拉赫曼2024：帕特拉·阿拉姆与诸大臣被迫承认公司对其苏丹国之主权（1779年）。'
                      if A else
                      '止于1657年（' + R7B[1] + '）：赛义夫丁借公司兵力即位，许以年金换取砍伐境内丁香树（英文维基“蒂多雷的赛义夫丁”；斯沃德林）。')
                   + T_A[1] + '托梅·皮雷斯《东方志》（约1515年）与皮加费塔（1521年），记曼苏尔，在前半期。')
GAP = ((('After a gap (1780–1797: the contract of 1780 made Tidore a vassal of the VOC, and the Company chose the sultans Patra Alam and Kamaluddin (V1)), '
         if A else
         'After a dependency gap (1657–1797: Tidore an ally of the VOC under its monopoly contracts (R7 read literally), keeping its own government (§3.3a), until Nuku\'s recovery), '),
        ('经中断（1780—1797年：1780年之约使蒂多雷为荷兰东印度公司之藩属，帕特拉·阿拉姆与卡马鲁丁二苏丹皆由公司所择（V1））后，'
         if A else
         '经依附中断（1657—1797年：蒂多雷为荷兰东印度公司专营约下之盟友（R7按字面），自有政府（§3.3a），至努库收复）后，')))
d.set_span(TID, 2, end=1806, certainty='probable', source='enwiki;rahman2024',
           note_en=GAP[0] + 'Nuku, son of Sultan Jamaluddin, who had led the rising since 1780 from Patani in Halmahera, the Papuan islands and Seram, took Bacan and then Tidore with British help (1797), expelling the VOC-backed Kamaluddin, and was enthroned as Sultan Muhammad al-Mabus Amiruddin; a real recovery under R7 (standards v1.42), allied with the British but not set up by them (R5). With the British he took Ternate (1801). After the Peace of Amiens the Dutch returned; Nuku died in 1805 and his brother Zainal Abidin could not resist the Dutch and Ternatan attacks: Tidore was lost in 1806 and he fled, dying in exile in 1810 (enwiki "Sultanate of Tidore"; the span formerly ended in 1810). Nominal end: 1905 (the sultan\'s title lapsed and was replaced by a regency; revived 1947–1967).',
           note_zh=GAP[1] + '自1780年起据哈马黑拉之帕塔尼、巴布亚诸岛与塞兰领导起事之贾马鲁丁苏丹之子努库，借英国之助先取巴占、后取蒂多雷（1797年），逐公司所立之卡马鲁丁，即位为穆罕默德·马布斯·阿米鲁丁苏丹；依R7（标准v1.42）属真正之收复，与英国结盟而非为其所立（R5）。其与英军共取特尔纳特（1801年）。亚眠和约后荷兰人复返；努库1805年卒，其弟再纳·阿比丁不能抵御荷兰与特尔纳特之攻，蒂多雷于1806年失陷，再纳·阿比丁出逃，1810年卒于流亡（英文维基“蒂多雷苏丹国”；本时段原止于1810年）。名义终止：1905年（苏丹称号废止，改设摄政；1947—1967年复设）。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for key, pid in NEW.items():
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
TER_PH = [P(1486, 1522, 'Zainal Abidin and Bayan Sirrullah', '再纳·阿比丁与巴扬·西尔鲁拉',
            'From the traditional accession of Zainal Abidin (c. 1486): the title of sultan and Islamic law, the clove trade with Malay and Javanese merchants, the first Portuguese at Ternate (1512) and Bayan Sirrullah\'s alliance with them, until the Portuguese began their fort (1522).',
            '自传统所记再纳·阿比丁即位（约1486年）起：苏丹称号与伊斯兰法，与马来、爪哇商人之丁香贸易，葡萄牙人初至特尔纳特（1512年）及巴扬·西尔鲁拉与之结盟，至葡萄牙人始筑其堡（1522年）止。'),
          P(1522, 1570, 'The Portuguese fortress', '葡萄牙堡垒时期',
            'From the building of the Portuguese fort of São João Baptista (1522): child sultans and regents, the deposition of Tabariji (1535), Hairun\'s reign with his exile to Goa (1545–1546), the conquest of Jailolo (1551) and the act of vassalage to Portugal (1560), until the Portuguese murdered Hairun (1570).',
            '自葡萄牙人筑圣若昂·包蒂斯塔堡（1522年）起：幼主与摄政，塔巴里吉被废（1535年），海伦在位及其流放果阿（1545—1546年），征服吉洛洛（1551年），向葡萄牙称臣（1560年），至葡萄牙人杀海伦（1570年）止。'),
          (P(1570, 1606, 'Babullah and Saidi Berkat', '巴布拉与赛义迪·贝尔卡特',
             'From Babullah\'s accession after his father\'s murder (1570): the five-year siege and the expulsion of the Portuguese (1575), the "ruler of 72 islands" from Sulawesi to the Papuan islands with free trade in spices, Drake\'s visit (1579) and Saidi Berkat\'s defence against the Spanish (1603), until the Spanish conquest of Ternate (1606).',
             '自其父遇害后巴布拉即位（1570年）起：五年围城，逐葡萄牙人（1575年），“七十二岛之主”统治自苏拉威西至巴布亚诸岛，香料自由贸易，德雷克来访（1579年），赛义迪·贝尔卡特抗西班牙（1603年），至西班牙人征服特尔纳特（1606年）止。')
           if A else
           P(1570, 1607, 'Babullah and Saidi Berkat', '巴布拉与赛义迪·贝尔卡特',
             'From Babullah\'s accession after his father\'s murder (1570): the expulsion of the Portuguese (1575), the "ruler of 72 islands" with free trade in spices, the Spanish conquest of Ternate (1606), until Mudafar Syah I\'s contract with the VOC (1607).',
             '自其父遇害后巴布拉即位（1570年）起：逐葡萄牙人（1575年），“七十二岛之主”与香料自由贸易，西班牙人征服特尔纳特（1606年），至穆达法尔沙一世与荷兰东印度公司订约（1607年）止。'))]
if A:
    TER_PH += [P(1606, 1652, 'The Spanish conquest and the VOC alliance', '西班牙征服与荷兰联盟',
                 'From the Spanish conquest of the island and the deportation of Saidi Berkat to Manila (1606): Mudafar Syah I\'s alliance with the VOC (1607), the island divided between Spanish and Dutch forts, Hamzah\'s expansion in Sulawesi and Seram (1627–1648), Mandar Syah\'s accession at the VOC\'s insistence (1648) and Manilha\'s rising (1650), until the extirpation contract (1652).',
                 '自西班牙人征服该岛、流放赛义迪·贝尔卡特于马尼拉（1606年）起：穆达法尔沙一世与荷兰东印度公司结盟（1607年），岛分属西、荷两方堡垒，哈姆扎扩张于苏拉威西与塞兰（1627—1648年），公司坚持立曼达尔沙（1648年），马尼拉起事（1650年），至灭丁香约（1652年）止。'),
               P(1652, 1683, 'Mandar Syah and Sibori Amsterdam', '曼达尔沙与西博里·阿姆斯特丹',
                 'From the extirpation contract and the loss of Hoamoal (1652): the Great Ambon War (1651–1656), the Spanish withdrawal (1663), the gains on Sulawesi from the war with Makassar (1667), and Sibori Amsterdam\'s war against the VOC (1679–1681), until the treaty of vassalage (1683).',
                 '自灭丁香约与失霍阿莫阿尔（1652年）起：安汶大战（1651—1656年），西班牙撤离（1663年），对望加锡之战于苏拉威西有所得（1667年），西博里·阿姆斯特丹抗公司之战（1679—1681年），至藩属约（1683年）止。')]
rp(TER, TER_PH, 'enwiki;britannica_ternate')
TID_PH = [P(TID_S, 1521, 'Ciri Leliatu and al-Mansur', '西里·勒利亚图与曼苏尔',
            ('From Ciri Leliatu\'s rule (c. 1475): ' if SW['D2'] == 'a' else 'From Ciri Leliatu\'s traditional reign (1450): ') + 'the conversion of the court to Islam, the links with Gebe and the Raja Ampat islands remembered in tradition, al-Mansur\'s realm of Tidore, Moti and Makian (Pires: 2,000 men, 200 of them Muslims), until the Spanish ships of Magellan\'s expedition reached Tidore (1521).',
            ('自西里·勒利亚图执政（约1475年）起：' if SW['D2'] == 'a' else '自传统所记西里·勒利亚图在位（1450年）起：') + '宫廷改宗伊斯兰教，传说中与格贝及拉贾安帕特诸岛之联系，曼苏尔统治蒂多雷、莫蒂与马基安（皮雷斯：二千人，其中穆斯林二百），至麦哲伦船队之西班牙船抵蒂多雷（1521年）止。'),
          P(1521, 1578, 'The Spanish alliance', '与西班牙结盟',
            'From the arrival of Magellan\'s ships (1521): Tidore\'s alliance with the Spanish against Portuguese-backed Ternate, defeats by the Portuguese (1524–1560) and Babullah\'s expansion, until Gapi Baguna let the Portuguese build a fort on Tidore (1578).',
            '自麦哲伦船队来抵（1521年）起：蒂多雷与西班牙结盟以抗葡萄牙所支持之特尔纳特，屡败于葡萄牙人（1524—1560年），巴布拉扩张，至加皮·巴古纳许葡萄牙人于蒂多雷筑堡（1578年）止。'),
          P(1578, 1657, 'The Iberian forts', '伊比利亚堡垒时期',
            'From the Portuguese fort on Tidore (1578): the Spanish-Portuguese union, the Dutch conquest of the Portuguese fort (1605), the Spanish garrisons from 1606, Mole Majimu\'s loyalty to Spain and the rivalry of two royal lineages, the VOC–Tidore war (1653–1654), ' + ('until Saifuddin came to the throne with the VOC\'s backing (1657).' if A else 'until Saifuddin\'s VOC-backed accession and monopoly contract, which end the polity (1657).'),
            '自葡萄牙人于蒂多雷筑堡（1578年）起：西葡合并，荷兰攻取葡萄牙堡（1605年），1606年起西班牙驻军，莫勒·马吉穆忠于西班牙，王室两系相争，荷兰东印度公司与蒂多雷之战（1653—1654年），' + ('至赛义夫丁借公司之力即位（1657年）止。' if A else '至赛义夫丁借公司之力即位并订专营约（1657年）止，政权终于此。'))]
if A:
    TID_PH += [P(1657, 1728, 'Saifuddin and the VOC alliance', '赛义夫丁与荷兰联盟',
                 'From Saifuddin\'s accession (1657): the extirpation of the clove trees for a yearly payment, the Spanish withdrawal (1663), the contracts of 1667, 1689 and 1700 (East Seram granted to Tidore), Tidore\'s hold on the Papuan islands through gifts and hongi fleets, until the accession of Malikulmanan (1728).',
                 '自赛义夫丁即位（1657年）起：以年金换取砍伐丁香树，西班牙撤离（1663年），1667、1689、1700年诸约（东塞兰归蒂多雷），以馈赠与“洪吉”舰队维系对巴布亚诸岛之控制，至马利库尔马南即位（1728年）止。'),
               P(1728, 1780, 'Malikulmanan and Jamaluddin', '马利库尔马南与贾马鲁丁',
                 'From Malikulmanan\'s accession (1728): the renewed contract of 1733, rebellion in Salawati and Iranun raids, the forced cession of East Seram (1768) and the VOC\'s deposition of Jamaluddin (1779), until the contract of 1780.',
                 '自马利库尔马南即位（1728年）起：1733年续约，萨拉瓦蒂叛乱与伊拉农人侵扰，被迫割让东塞兰（1768年），公司废贾马鲁丁（1779年），至1780年之约止。')]
TID_PH.append(P(1797, 1806, 'Nuku\'s restoration', '努库复国',
                'The whole second span (9 years; one phase). From Nuku\'s capture of Tidore with British help (1797): the four kingdoms of Maluku restored with a sultan of Jailolo, the capture of Ternate with the British (1801), the Dutch return after the Peace of Amiens and Nuku\'s death (1805), until Tidore fell (1806).',
                '第二时段全段（9年；一阶段）。自努库借英国之助取蒂多雷（1797年）起：复马鲁古四国之制，立吉洛洛苏丹，与英军共取特尔纳特（1801年），亚眠和约后荷兰复返，努库卒（1805年），至蒂多雷失陷（1806年）止。'))
rp(TID, TID_PH, 'enwiki;britannica_tidore')

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
EV['ter1522'] = ev('Portuguese fortress at Ternate', '特尔纳特之葡萄牙堡垒', 'evt.treaty', 1522, 1523, [(TER, 'party', 'phase'), (PORT, 'party', '')],
   'António de Brito laid the first stone of the fort of São João Baptista near the sultan\'s court on St John\'s day 1522 (completed 15 February 1523; later Gammalamma, Fort Kastela), the first colonial fortification in Maluku, with the clove trade left to the Portuguese at a fixed price (enwiki "Fort Kastela", "Boheyat"; Britannica).',
   '安东尼奥·德·布里托于1522年圣约翰节在苏丹宫廷附近奠圣若昂·包蒂斯塔堡之基（1523年2月15日竣工；后称甘马兰马、卡斯特拉堡），为马鲁古首座殖民堡垒，丁香贸易按定价归葡萄牙人（英文维基“卡斯特拉堡”“博赫亚特”；大英百科）。',
   src='enwiki;britannica_ternate', certainty='certain')
EV['tid1521'] = ev('Magellan\'s ships at Tidore', '麦哲伦船队抵蒂多雷', 'evt.treaty', 1521, 1521, [(TID, 'party', 'phase'), (SPAIN, 'party', '')],
   'The Victoria and Trinidad, the remnant of Magellan\'s expedition, reached Tidore in November 1521; al-Mansur welcomed them as allies against Portuguese-backed Ternate, beginning Tidore\'s Spanish alliance; the sultans of Jailolo and Bacan also approached them (enwiki "Al-Mansur of Tidore", "Sultanate of Tidore"; Pigafetta). Named by its content.',
   '麦哲伦船队余部维多利亚号与特立尼达号于1521年11月抵蒂多雷；曼苏尔迎之为盟友以抗葡萄牙所支持之特尔纳特，开蒂多雷与西班牙结盟之始；吉洛洛与巴占之苏丹亦来接洽（英文维基“蒂多雷的曼苏尔”“蒂多雷苏丹国”；皮加费塔）。按内容命名。',
   start_month='11', certainty='certain')
EV['jai1533'] = ev('Portuguese destruction of the Jailolo court', '葡萄牙人毁吉洛洛王城', 'evt.invasion', 1533, 1533, [(JAI, 'affected', 'phase'), (PORT, 'party', ''), (TER, 'party', '')],
   'The Portuguese captain of Ternate, Tristão de Atayde, attacked and destroyed the royal centre of Jailolo, ending its Spanish alliance; the small Spanish detachment gave up without a fight and the child sultan Firuz was taken to Ternate, where he was later poisoned (enwiki "Sultanate of Jailolo"). Named by its content.',
   '特尔纳特之葡萄牙长官特里斯唐·德·阿泰德攻毁吉洛洛王城，断其与西班牙之盟；西班牙小队不战而降，幼主菲鲁兹被带至特尔纳特，后遭毒杀（英文维基“吉洛洛苏丹国”）。按内容命名。', certainty='probable')
EV['jai1551'] = ev('Fall of Jailolo', '吉洛洛之陷落', 'evt.siege', 1551, 1551, [(JAI, 'affected', 'end'), (TER, 'party', ''), (PORT, 'party', '')],
   'Sultan Hairun of Ternate and the Portuguese captain Bernaldim de Sousa besieged Katarabumi\'s stone fort on Jailolo Bay until provisions ran out (March 1551); Katarabumi lost the title of king, had to honour Hairun as suzerain as a sangaji, and the fortress was destroyed (enwiki "Sultanate of Jailolo"). Named by its content.',
   '特尔纳特苏丹海伦与葡萄牙军官贝尔纳尔丁·德·索萨围吉洛洛湾卡塔拉布米之石堡，至其粮尽（1551年3月）；卡塔拉布米失王号，以桑加吉身份奉海伦为宗主，堡垒被毁（英文维基“吉洛洛苏丹国”）。按内容命名。', start_month='3', certainty='probable')
EV['ter1570'] = ev('Expulsion of the Portuguese from Ternate', '葡萄牙人被逐出特尔纳特', 'evt.war', 1570, 1575, [(TER, 'party', 'phase'), (PORT, 'party', '')],
   'After the Portuguese murdered Sultan Hairun in their fort (1570), his son Babullah besieged it for five years until the garrison handed it over and withdrew to Ambon (1575; Britannica: 1574), the first victory of an archipelago state over a western power; Babullah made the fort his palace, Gammalamma (enwiki "Babullah of Ternate", "Fort Kastela"). Named by its content.',
   '葡萄牙人于其堡中杀海伦苏丹（1570年）后，其子巴布拉围堡五年，至守军交堡退往安汶（1575年；大英百科作1574年），为群岛国家首次胜西方强国；巴布拉以其堡为王宫，名甘马兰马（英文维基“特尔纳特的巴布拉”“卡斯特拉堡”）。按内容命名。',
   src='enwiki;britannica_ternate', certainty='certain')
EV['tid1578'] = ev('Portuguese fort on Tidore', '蒂多雷之葡萄牙堡垒', 'evt.treaty', 1578, 1578, [(TID, 'party', 'phase'), (PORT, 'party', '')],
   'Feeling slighted by Babullah\'s expansion, Gapi Baguna allied with the Portuguese and let them build a fort on Tidore (1578), later the Iberian fortress Os Reis Magos (enwiki "Sultanate of Tidore", "Mole Majimu"; Britannica). Named by its content.',
   '加皮·巴古纳不满巴布拉之扩张，与葡萄牙人结盟，许其于蒂多雷筑堡（1578年），即后来之伊比利亚要塞“三王堡”（英文维基“蒂多雷苏丹国”“莫勒·马吉穆”；大英百科）。按内容命名。', src='enwiki;britannica_tidore', certainty='certain')
EV['ter1606'] = ev('Spanish conquest of Ternate', '西班牙征服特尔纳特', 'evt.invasion', 1606, 1606, [(TER, 'affected', 'phase' if A else ''), (TID, 'party', ''), (SPAIN, 'party', '')],
   'A large Spanish armada from the Philippines under Pedro Bravo de Acuña, aided by Tidore, took Ternate (15 March – 1 April 1606) and reduced the kingdom to vassalage; Sultan Saidi Berkat and most of his family were taken to Manila, while Prince Mudafar was proclaimed sultan in Halmahera; the Spanish held the south of the island until 1663 (enwiki "Saidi Berkat", "Mudafar Syah I"). Named by its content.',
   '佩德罗·布拉沃·德·阿库尼亚率菲律宾之西班牙大舰队，得蒂多雷之助，取特尔纳特（1606年3月15日—4月1日），使其为藩属；苏丹赛义迪·贝尔卡特及其家族多被押往马尼拉，穆达法尔王子于哈马黑拉被拥为苏丹；西班牙据岛南至1663年（英文维基“赛义迪·贝尔卡特”“穆达法尔沙一世”）。按内容命名。',
   start_month='3', start_day='15', certainty='certain')
EV['ter1607'] = ev('Ternate\'s contract with the VOC (1607)', '特尔纳特与荷兰东印度公司之约（1607年）', 'evt.treaty', 1607, 1607, [(TER, 'party', '' if A else 'end'), (VOC, 'party', '')],
   'On 26 May 1607 the pretender-sultan Mudafar Syah I concluded a contract with Admiral Cornelis Matelief de Jonge: the Dutch were acknowledged as protectors against the Iberian powers, and Ternate would sell the cloves produced on the island only to the VOC at a fixed price; the Dutch built Fort Oranje at Malayo (enwiki "Mudafar Syah I"; Britannica dates the monopoly treaty 1606). ' + ('An alliance that left Ternate its own wars and succession (S139 D1 a).' if A else 'The end of the polity under R7 read literally (S139 D1 b).'),
   '1607年5月26日，称苏丹之穆达法尔沙一世与科内利斯·马特利夫·德·永厄将军订约：承认荷兰为抗伊比利亚诸国之保护者，岛上丁香只按定价售予荷兰东印度公司；荷兰于马拉约筑奥兰治堡（英文维基“穆达法尔沙一世”；大英百科作1606年）。' + ('此为同盟，特尔纳特仍自主战和与继承（S139 D1 a）。' if A else '依R7字面读法，政权终于此约（S139 D1 b）。'),
   src='enwiki;britannica_ternate', start_month='5', start_day='26', certainty='certain')
EV['bac1609'] = ev('Bacan\'s contract with the VOC (1609)', '巴占与荷兰东印度公司之约（1609年）', 'evt.treaty', 1609, 1609, [(BAC, 'party', 'phase' if A else 'end'), (VOC, 'party', ''), (TER if A else '', 'party', '')],
   'After Simon Jansz Hoen and Mudafar Syah I of Ternate invaded Bacan and the Spanish left Labuha, Hoen made a contract with Sultan Alauddin II, who promised to follow the VOC monopoly of the spice trade and to return some islands to Ternate; the Spanish fort became the Dutch Fort Barneveld with 50 men (enwiki "Sultanate of Bacan"). Named by its content.',
   '西蒙·扬松·胡恩与特尔纳特之穆达法尔沙一世攻巴占、西班牙人弃拉布哈后，胡恩与阿拉乌丁二世苏丹订约，苏丹许遵守荷兰东印度公司之香料专营，并归还数岛予特尔纳特；西班牙堡改为荷兰之巴内费尔特堡，驻兵五十（英文维基“巴占苏丹国”）。按内容命名。', certainty='probable')
EV['tid1657'] = ev('Saifuddin\'s accession and the Tidore–VOC alliance', '赛义夫丁即位与蒂多雷—荷兰联盟', 'evt.succession', 1657, 1657, [(TID, 'party', 'phase' if A else 'end'), (VOC, 'party', ''), (TER if A else '', 'party', '')],
   'When Sultan Saidi died (January 1657), the VOC governor of Ternate, Simon Cos, and Mandar Syah of Ternate backed Golofino against Saidi\'s son Kaicili Weda with munitions and soldiers; enthroned as Saifuddin, he agreed to extirpate the clove trees of his realm for a yearly payment and left the Spanish alliance (enwiki "Saifuddin of Tidore"; Swadling: the Company influenced the choice of "their man"; first formal treaty 1660). Named by its content.',
   '赛义迪苏丹卒（1657年1月）后，荷兰东印度公司特尔纳特总督西蒙·科斯与特尔纳特之曼达尔沙以军械兵员助戈洛菲诺对抗赛义迪之子维达王子；其即位为赛义夫丁，许以年金换取砍伐境内丁香树，并离西班牙之盟（英文维基“蒂多雷的赛义夫丁”；斯沃德林：公司影响“他们的人”之选立；1660年首份正式条约）。按内容命名。',
   src='enwiki;swadling_plumes', start_month='1', certainty='probable')
if A:
    EV['ter1652'] = ev('Ternate\'s extirpation contract (1652)', '特尔纳特灭丁香约（1652年）', 'evt.treaty', 1652, 1652, [(TER, 'party', 'phase'), (VOC, 'party', '')],
       'In the Great Ambon War, Mandar Syah agreed with the VOC at Batavia to the felling of all clove trees in the sultanate for an annual compensation (12,000 ringgits a year to Ternate, with payments to the sultan and grandees) and gave up the Ternatan governorship of Hoamoal and the Ambon Quarter (Rahman 2024: 31 January 1652; enwiki "Mandar Syah": 31 July 1652). Named by its content.',
       '安汶大战中，曼达尔沙于巴达维亚与荷兰东印度公司约定砍伐苏丹国全部丁香树以换取年金（每年一万二千林吉特，另付苏丹与诸大臣），并放弃特尔纳特对霍阿莫阿尔与安汶区之统辖（拉赫曼2024：1652年1月31日；英文维基“曼达尔沙”：1652年7月31日）。按内容命名。',
       src='rahman2024;enwiki', certainty='probable')
    EV['bac1667'] = ev('Bacan\'s contract with the VOC (1667)', '巴占与荷兰东印度公司之约（1667年）', 'evt.treaty', 1667, 1667, [(BAC, 'party', 'end'), (VOC, 'party', '')],
       'Alauddin III, who had made a contract with the VOC in January 1656 after the Great Ambon War, signed a more detailed contract in April 1667 that put Bacan under the thumb of the Dutch (enwiki "Sultanate of Bacan"; "Dutch protectorate 1667" in "List of rulers of Maluku"). Named by its content.',
       '安汶大战后于1656年1月与荷兰东印度公司订约之阿拉乌丁三世，1667年4月又签更详之约，置巴占于荷兰控制之下（英文维基“巴占苏丹国”；“马鲁古君主列表”作“1667年起荷兰保护”）。按内容命名。', start_month='4', certainty='probable')
    EV['ter1683'] = ev('Ternate\'s treaty of vassalage (1683)', '特尔纳特藩属约（1683年）', 'evt.treaty', 1683, 1683, [(TER, 'party', 'end'), (VOC, 'party', '')],
       'After Sibori Amsterdam\'s war against the VOC (1679–1681) and his capture, a new treaty of 17 July 1683 abrogated Ternate\'s status as a formally sovereign state: it became a vassal (leen) of the Company, which had a decisive voice in the appointment of sultans and drew its borders (Gorontalo, Limboto, the Gulf of Tomini and the Sangihe islands lost) (enwiki "Sibori Amsterdam"; Britannica). Named by its content.',
       '西博里·阿姆斯特丹抗荷兰东印度公司之战（1679—1681年）及其被擒后，1683年7月17日新约废特尔纳特之形式主权，使之为公司之藩属（leen），苏丹之任命由公司定夺，并由公司划定其疆界（失戈龙塔洛、林博托、托米尼湾与桑义赫群岛）（英文维基“西博里·阿姆斯特丹”；大英百科）。按内容命名。',
       src='enwiki;britannica_ternate', start_month='7', start_day='17', certainty='certain')
    EV['tid1780'] = ev('Tidore\'s contract of vassalage (1780)', '蒂多雷藩属约（1780年）', 'evt.treaty', 1779, 1780, [(TID, 'party', 'end'), (VOC, 'party', '')],
       'After the VOC arrested and exiled Sultan Jamaluddin and two of his sons (1779), its regent Gayjira and then Patra Alam had to conclude a contract that abrogated that of 1667: Tidore was turned from an ally into a vassal; Nuku left Tidore and began his rising (enwiki "Nuku of Tidore", "Sultanate of Tidore"; Rahman 2024: recognition of the Company\'s sovereignty, 1779; Swadling: the 1780 contract). Named by its content.',
       '荷兰东印度公司拘贾马鲁丁苏丹及其二子并流放之（1779年）后，其所立摄政加伊吉拉及继之之帕特拉·阿拉姆被迫订约，废1667年之约：蒂多雷由盟友降为藩属；努库离蒂多雷起事（英文维基“蒂多雷的努库”“蒂多雷苏丹国”；拉赫曼2024：1779年承认公司主权；斯沃德林：1780年之约）。按内容命名。',
       src='enwiki;rahman2024;swadling_plumes', certainty='probable')
EV['tid1797'] = ev('Nuku\'s capture of Tidore', '努库收复蒂多雷', 'evt.restoration', 1797, 1797, [(TID, 'party', 'start'), (UK, 'party', '')],
   'Allied with the British, at war with the Dutch since 1795, Nuku took the Dutch fort on Bacan and then Tidore itself (1797), expelling the VOC-backed Sultan Kamaluddin, and was enthroned as Sultan Muhammad al-Mabus Amiruddin; he restored the sultanate of Jailolo to recreate the four kingdoms of Maluku (enwiki "Nuku rebellion", "Sultanate of Tidore"). Named by its content.',
   '与1795年起对荷兰作战之英国结盟，努库先取巴占之荷兰堡，继取蒂多雷（1797年），逐公司所立之卡马鲁丁苏丹，即位为穆罕默德·马布斯·阿米鲁丁苏丹；又复立吉洛洛苏丹国以复马鲁古四国之制（英文维基“努库起义”“蒂多雷苏丹国”）。按内容命名。', certainty='certain')
EV['tid1806'] = ev('Fall of Tidore (1806)', '蒂多雷之陷落（1806年）', 'evt.invasion', 1806, 1806, [(TID, 'affected', 'end')],
   'After Nuku\'s death (November 1805) the Dutch, back in Maluku since the Peace of Amiens, and Ternate attacked Tidore; Sultan Zainal Abidin could not resist, lost Tidore in 1806 and fled, dying in exile in 1810 (enwiki "Sultanate of Tidore", "Nuku rebellion"). Named by its content.',
   '努库卒（1805年11月）后，亚眠和约后重返马鲁古之荷兰人与特尔纳特攻蒂多雷；再纳·阿比丁苏丹不能抵御，1806年失蒂多雷而出逃，1810年卒于流亡（英文维基“蒂多雷苏丹国”“努库起义”）。按内容命名。', certainty='probable')

# ------------------------------------------------------------------ 7. RULERS (enwiki "List of rulers of Maluku" and the sultans' articles; about 35 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.sultan', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    e0 = int(sp_[-1]['end'])
    if e != '' and int(e) > e0:
        nen = (nen + '; ' if nen else '') + f'reigned to {e}; clipped to the span ({e0})'
        nzh = (nzh + '；' if nzh else '') + f'在位至{e}年；截至时段终点（{e0}年）'
        e, ep = e0, ''
    if s != '' and int(s) > e0:
        return
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
# --- Ternate (the legacy first row was named after Cico, the first kolano of 1257)
R('R014660', name_en='Zainal Abidin', name_zh='再纳·阿比丁', alt_name_en='Tidore Wonge; Gapi Buta', alt_name_zh='蒂多雷·翁厄；加皮·布塔', start=1486, end=1500, start_precision='circa', end_precision='circa', certainty='disputed',
  note_en=LRM[0] + ': 1486–1500; known only from sources of the 16th century and later (the Treatise on the Moluccas, c. 1544, names the converted king Tidore Wonge; Valentijn and the Hikayat Tanah Hitu Zainal Abidin, who studied at Giri c. 1495); the legacy row was named Baab Mashur Malamo, the title of Cico (1257–1277)',
  note_zh=LRM[1] + '：1486—1500年；仅见16世纪及其后之资料（约1544年之《马鲁古论》称改宗之王为蒂多雷·翁厄；瓦伦泰因与《希图地纪》称再纳·阿比丁，约1495年游学吉利）；旧数据此行误作巴布·马舒尔·马拉莫，即奇科（1257—1277年）之称号')
R('R014661', alt_name_en='Abu Lais; Boleife', alt_name_zh='阿布·莱斯；博莱费', start_precision='circa', certainty='probable',
  note_en='The first ruler known from contemporary sources (Pires, c. 1515: "Bem Acorala"; Barbosa, c. 1518); from perhaps 1500 to his death (1521), allegedly poisoned', note_zh='首位见于同时代资料之君（皮雷斯约1515年作“Bem Acorala”；巴尔博萨约1518年）；约1500年至其卒（1521年），据传遭毒杀')
R('R014662', name_en='Boheyat', name_zh='博赫亚特', alt_name_en='Abu Hayat II', alt_name_zh='阿布·哈亚特二世', certainty='probable',
  note_en='Son of Bayan Sirrullah, a minor; letters in his name to the King of Portugal (1521, 1522) are the oldest Malay manuscripts after Tanjung Tanah; died October 1529 (the list gives 1522–1529)', note_zh='巴扬·西尔鲁拉之子，即位时年幼；以其名致葡萄牙国王之信（1521、1522年）为丹戎塔纳以后最古之马来文手稿；1529年10月卒（名录作1522—1529年）')
add(TER, 'Darwis', '达尔维斯', 1521, 1529, title='title.regent', role='regent', alt_en='Kaicili Taruwes', alt_zh='塔鲁维斯王子',
    nen='Son of Bayan Sirrullah by a co-wife; regent for Boheyat with the queen mother (enwiki "Boheyat")', nzh='巴扬·西尔鲁拉之庶子；与太后同为博赫亚特摄政（英文维基“博赫亚特”）')
R('R014663', certainty='probable', note_en=LRM[0] + ': 1529–1533, died 1536; the alternative name Hidayatullah is the legacy entry', note_zh=LRM[1] + '：1529—1533年，1536年卒；别名希达亚图拉为旧数据')
R('R014664', certainty='probable', note_en='Deposed by the Portuguese and sent to Goa (1535), baptised Dom Manuel; died at Malacca on his way back (1545)', note_zh='为葡萄牙人所废并送往果阿（1535年），受洗名多姆·曼努埃尔；1545年归途中卒于马六甲')
R('R014665', name_en='Hairun', name_zh='海伦', alt_name_en='Khairun Jamil; Hairun Jamilu', alt_name_zh='海鲁恩·贾米尔；海伦·贾米卢', certainty='probable',
  note_en='Brother of Tabariji, placed on the throne in 1535 (the backing of a prince of the house); exiled to Goa 1545–1546; signed an act of vassalage to Portugal (1560); murdered in the Portuguese fort (1570)', note_zh='塔巴里吉之弟，1535年即位（支持王室一王子）；1545—1546年流放果阿；1560年向葡萄牙称臣；1570年于葡萄牙堡中遇害')
R('R014666', certainty='certain', src='enwiki;britannica_ternate', note_en='Son of Hairun; expelled the Portuguese (1575); died July 1583', note_zh='海伦之子；逐葡萄牙人（1575年）；1583年7月卒')
R('R014667', name_en='Saidi Berkat', name_zh='赛义迪·贝尔卡特', alt_name_en='Said Din Berkat Syah', alt_name_zh='赛义德·丁·贝尔卡特沙', certainty='probable',
  note_en='Son of Babullah; taken to Manila after the Spanish conquest (1606), where he died in 1628', note_zh='巴布拉之子；西班牙征服后（1606年）被押往马尼拉，1628年卒于彼')
R('R014668', name_en='Mudafar Syah I', name_zh='穆达法尔沙一世', alt_name_en='Muzaffar Syah', alt_name_zh='穆扎法尔沙', start=1606, end=1627 if A else 1607, certainty='probable',
  note_en='Proclaimed in Halmahera after the Spanish conquest (1606; the list gives 1607); made the contract with the VOC (26 May 1607); died 16 June 1627' + ('' if A else '; clipped to the span (1607)'),
  note_zh='西班牙征服后于哈马黑拉被拥立（1606年；名录作1607年）；与荷兰东印度公司订约（1607年5月26日）；1627年6月16日卒' + ('' if A else '；截至时段终点（1607年）'))
if A:
    R('R014669', certainty='probable', note_en='Grandson of Hairun; expanded Ternate\'s hold in Sulawesi and Seram', note_zh='海伦之孙；扩张特尔纳特于苏拉威西与塞兰之势力')
    R('R014670', end=1675, certainty='probable', note_en='Son of Mudafar Syah I; installed at the VOC\'s insistence over the grandees\' choice (1648), the backing of a prince of the house; took refuge in the Dutch fort during Manilha\'s rising (1650–1653); died 3 January 1675',
      note_zh='穆达法尔沙一世之子；荷兰东印度公司不顾诸大臣之选而坚持立之（1648年），乃支持王室一王子；马尼拉起事时（1650—1653年）避入荷兰堡；1675年1月3日卒')
    R('R014671', role='rival_claimant', end=1653, certainty='probable', note_en='Brother of Mandar Syah, elected sultan by the Fala Raha and the bobato (August 1650), resident at Jailolo; yielded when a Dutch force came (January 1653)',
      note_zh='曼达尔沙之兄，为四大家族与诸头人推为苏丹（1650年8月），居吉洛洛；荷兰军至而屈服（1653年1月）')
    d.delete_ruler('R014672', reason='duplicate: Mandar Syah reigned continuously 1648–1675, Manilha being a rival claimant 1650–1653 (enwiki "Mandar Syah"); the 1648–1650 row R014670 now runs to 1675', source=W)
    add(TER, 'Kalamata', '卡拉马塔', 1652, 1653, role='rival_claimant', alt_en='Kaicili Kalamata', alt_zh='卡拉马塔王子',
        nen='Brother of Mandar Syah, proclaimed himself sultan at Jailolo (1652) in defiance of Manilha and Mandar Syah; yielded in January 1653, then joined the rebels in the Great Ambon War and died in Makassar (1676)', nzh='曼达尔沙之兄，1652年于吉洛洛自立为苏丹以抗马尼拉与曼达尔沙；1653年1月屈服，后投安汶大战之叛军，1676年卒于望加锡')
    R('R014673', end=1683, src='enwiki;britannica_ternate', certainty='probable', note_en='Son of Mandar Syah; fought the VOC (1679–1681), captured August 1681 and kept on the throne; reigned to his death (27 April 1690); clipped to the span (1683), the treaty of 17 July 1683 making Ternate a vassal',
      note_zh='曼达尔沙之子；抗荷兰东印度公司（1679—1681年），1681年8月被擒而仍在位；在位至卒（1690年4月27日）；截至时段终点（1683年），1683年7月17日之约使特尔纳特为藩属')
else:
    for rid in ('R014669', 'R014670', 'R014671', 'R014672', 'R014673'):
        d.delete_ruler(rid, reason='after the end of the polity under S139 D1 b (1607): the later sultans ruled as the VOC\'s monopoly partners (R7 read literally)', source=W)
# --- Tidore
R('R014345', name_en='Ciri Leliatu', name_zh='西里·勒利亚图', alt_name_en='Jamaluddin', alt_name_zh='贾马鲁丁', start=TID_S, end='', start_precision='circa', end_precision='unknown', certainty='disputed',
  note_en=('The ninth kolano and first Muslim ruler (converted by Syekh Mansur); reign undated: from c. 1475 (S139 D2 a) to his death on a journey to Buru, before al-Mansur\'s first record (1512); the legacy row gave 1450–1512' if SW['D2'] == 'a' else
           'The ninth kolano and first Muslim ruler (converted by Syekh Mansur); reign undated: legacy 1450 (S139 D2 b) to his death on a journey to Buru, before al-Mansur\'s first record (1512); the legacy row gave 1450–1512'),
  note_zh=('第九位科拉诺，首位穆斯林君主（为谢赫·曼苏尔所化）；在位无确年：自约1475年（S139 D2 a）至其赴布鲁途中遇害，在曼苏尔首见记载（1512年）之前；旧数据作1450—1512年' if SW['D2'] == 'a' else
           '第九位科拉诺，首位穆斯林君主（为谢赫·曼苏尔所化）；在位无确年：旧数据1450年（S139 D2 b）至其赴布鲁途中遇害，在曼苏尔首见记载（1512年）之前；旧数据作1450—1512年'))
R('R014346', start=1512, start_precision='floruit', certainty='probable', note_en='Son of Ciri Leliatu, born c. 1475; reigned from at least 1512 (Pires; Pigafetta 1521) until poisoned in the Portuguese war (1526)', note_zh='西里·勒利亚图之子，约生于1475年；至迟1512年已在位（皮雷斯；皮加费塔1521年），1526年于对葡战争中遭毒杀')
R('R014347', name_en='Amiruddin Iskandar Dzul-Karnain', name_zh='阿米鲁丁·伊斯坎达尔·祖勒盖尔奈因', alt_name_en='Mir', alt_name_zh='米尔', end=1556, end_precision='circa', certainty='probable',
  note_en=LRM[0] + ': 1526–c. 1556 (the legacy row, "Mir", gave 1526–1550); Kie Mansur, listed after him, is undated (A.2)', note_zh=LRM[1] + '：1526—约1556年（旧数据作“米尔”，1526—1550年）；名录列于其后之基·曼苏尔无年代（A.2）')
R('R014348', name_en='Gaua', name_zh='加瓦', alt_name_en='Iskandar Sani', alt_name_zh='伊斯坎达尔·萨尼', start=1556, start_precision='circa', certainty='disputed',
  note_en=LRM[0] + ': ?–1560; murdered by the Sultan of Ternate (Argensola, via enwiki "Mole Majimu")', note_zh=LRM[1] + '：？—1560年；为特尔纳特苏丹所杀（阿亨索拉，据英文维基“莫勒·马吉穆”）')
R('R014349', certainty='probable', note_en='Brother of Gaua; allied with the Portuguese and admitted their fort (1578); died April 1599', note_zh='加瓦之弟；与葡萄牙结盟，许其筑堡（1578年）；1599年4月卒')
R('R014350', alt_name_en='Jamaluddin; Kaicili Mole', alt_name_zh='贾马鲁丁；莫勒王子', certainty='probable', note_en='Son of Gaua; loyal to Spain; died 23 May 1627', note_zh='加瓦之子；忠于西班牙；1627年5月23日卒')
R('R014351', certainty='probable', note_en='Son of Mole Majimu; 1627–1634, died 1639', note_zh='莫勒·马吉穆之子；1627—1634年，1639年卒')
R('R014352', certainty='probable', note_en='Nephew of Mole Majimu; killed by the Spanish authorities for treason (1639)', note_zh='莫勒·马吉穆之侄；以叛逆罪为西班牙当局所杀（1639年）')
R('R014353', certainty='probable', note_en='Son of Ngarolamo, the Spanish candidate against Golofino (1640, the backing of a prince of the house); died January 1657', note_zh='恩加罗拉莫之子，西班牙所支持以对抗戈洛菲诺之候选人（1640年，支持王室一王子）；1657年1月卒')
if A:
    R('R014354', src='enwiki;swadling_plumes', certainty='probable', note_en='Golofino, son of Gorontalo; brought to the throne by the VOC governor Simon Cos and Mandar Syah of Ternate (1657), the backing of a prince of the house; died 2 October 1687', note_zh='戈洛菲诺，戈龙塔洛之子；由公司总督西蒙·科斯与特尔纳特之曼达尔沙扶立（1657年），乃支持王室一王子；1687年10月2日卒')
    for rid, nen, nzh in [('R014355', 'Son of Saifuddin, after an interregnum (1687–1689)', '赛义夫丁之子，经空位（1687—1689年）后即位'),
                          ('R014356', 'Son of Hamza Faharuddin (the list: Abul Falalal Mansur)', '哈姆扎·法哈尔丁之子（名录作阿布·法拉拉尔·曼苏尔）'),
                          ('R014357', 'Grandson of Gorontalo', '戈龙塔洛之孙'),
                          ('R014358', 'Amir Muiduddin Malikulmanan, son of Abul Falalal Mansur', '阿米尔·穆伊杜丁·马利库尔马南，阿布·法拉拉尔·曼苏尔之子'),
                          ('R014359', 'Amir Muhammad Masud Jamaluddin, grandson of Saifuddin; deposed and exiled by the VOC (1779), died 1783', '阿米尔·穆罕默德·马苏德·贾马鲁丁，赛义夫丁之孙；1779年为公司所废并流放，1783年卒'),
                          ('R014360', 'Grandson of Hamza Faharuddin, appointed regent by the VOC after Jamaluddin\'s deposition (1779), followed by his son Patra Alam, who signed the contract of 1780', '哈姆扎·法哈尔丁之孙，贾马鲁丁被废后公司所任之摄政（1779年），其子帕特拉·阿拉姆继之并签1780年之约')]:
        R(rid, certainty='probable', note_en=LRM[0] + '; ' + nen, note_zh=LRM[1] + '；' + nzh)
else:
    for rid in ('R014354', 'R014355', 'R014356', 'R014357', 'R014358', 'R014359', 'R014360'):
        d.delete_ruler(rid, reason='in the gap after the end of the first span under S139 D1 b (1657): the sultans ruled as the VOC\'s monopoly partners (R7 read literally)', source=W)
R('R023527', name_en='Nuku', name_zh='努库', alt_name_en='Muhammad al-Mabus Amiruddin', alt_name_zh='穆罕默德·马布斯·阿米鲁丁', certainty='certain', note_en='Son of Sultan Jamaluddin; leader of the rising from 1780, sultan from the capture of Tidore (1797) to his death (14 November 1805)', note_zh='贾马鲁丁苏丹之子；1780年起领导起事，自收复蒂多雷（1797年）为苏丹至卒（1805年11月14日）')
R('R023528', end=1806, certainty='probable', note_en='Brother of Nuku; lost Tidore in 1806 and fled, dying in exile in 1810 (the legacy row ran to 1810); clipped to the span (1806)', note_zh='努库之弟；1806年失蒂多雷而出逃，1810年卒于流亡（旧数据至1810年）；截至时段终点（1806年）')
# --- Jailolo
add(JAI, 'Yusuf', '优素福', 1514, 1530, sp='floruit', alt_en='Raja Yusuf', alt_zh='优素福王',
    nen='In power before the Portuguese contact of 1514 (Pires; Pigafetta 1521: one of two Muslim kings of Halmahera); converted by Mahadum (Hikayat Tanah Hitu); died old and ailing (1530)', nzh='1514年葡萄牙人来访前已在位（皮雷斯；皮加费塔1521年：哈马黑拉二穆斯林王之一）；为马哈杜姆所化（《希图地纪》）；年老多病而卒（1530年）')
add(JAI, 'Firuz Alauddin', '菲鲁兹·阿拉乌丁', 1530, 1536, ep='circa', alt_en='Tahubo', alt_zh='塔胡博',
    nen='Son of Yusuf, aged 5–6 at his accession; taken to Ternate after the Portuguese attack (1533) and poisoned there with Katarabumi\'s understanding (the list gives 1532–1534)', nzh='优素福之子，即位时年五六岁；1533年葡萄牙人来攻后被带至特尔纳特，在卡塔拉布米默许下遭毒杀（名录作1532—1534年）')
add(JAI, 'Kaicili Tidore', '蒂多雷王子', 1530, 1533, title='title.regent', role='regent', cert='disputed',
    nen='Nephew of Yusuf, appointed regent with Katarabumi for the child sultan (enwiki)', nzh='优素福之侄，与卡塔拉布米同受命为幼主摄政（英文维基）')
add(JAI, 'Katarabumi', '卡塔拉布米', 1536, 1552, sp='circa', alt_en='Tarkibun', alt_zh='塔尔基本',
    nen='Nephew of Yusuf, regent from 1530 and sultan from c. 1536 (the list: 1534–1552); called a "second Muhammad", he invented a script for the local language; lost his title at the fall of Jailolo (March 1551) and died by poison (1552)', nzh='优素福之侄，1530年起摄政，约1536年称苏丹（名录作1534—1552年）；被称为“第二位穆罕默德”，曾为当地语言创制文字；吉洛洛陷落（1551年3月）时失王号，1552年服毒而卒')
# --- Bacan
add(BAC, 'Yusuf', '优素福', 1512, 1520, title='title.raja', sp='floruit', ep='circa', alt_en='Raja Yusuf', alt_zh='优素福王',
    nen='Named by Pires (c. 1515), half-brother of Bayan Sirrullah of Ternate; married a daughter of Bayan Sirrullah and is said to have had him poisoned (1521); the chronicle\'s Muhammad Bakir (c. 1465) and Zainal Abidin are not given rows (A.2)', nzh='皮雷斯（约1515年）所记，特尔纳特之巴扬·西尔鲁拉之异母兄弟；娶巴扬·西尔鲁拉之女，据称与之毒杀巴扬（1521年）；编年史中之穆罕默德·巴基尔（约1465年）与再纳·阿比丁不立行（A.2）')
add(BAC, 'Alauddin I', '阿拉乌丁一世', 1520, 1557, sp='circa', nen=LRM[0] + ': c. 1520–1557; at war and peace with the Portuguese, who raided his capital and royal graves (1534)', nzh=LRM[1] + '：约1520—1557年；与葡萄牙人时战时和，葡萄牙人曾袭其都城与王陵（1534年）')
add(BAC, 'Hairun', '海伦', 1557, 1577, alt_en='Dom João', alt_zh='多姆·若昂',
    nen='Son of Alauddin I; baptised a Catholic (Dom João), forced back to Islam under Babullah\'s attacks and poisoned by his emissaries (1577)', nzh='阿拉乌丁一世之子；受洗为天主教徒（多姆·若昂），在巴布拉攻击下被迫回归伊斯兰教，1577年为其使者所毒杀')
add(BAC, 'Dom Henrique', '多姆·恩里克', 1577, 1581, nen='Son (or brother) of Dom João, allowed by Ternate to take the throne; colluded with the Portuguese and was killed in battle (1581)', nzh='多姆·若昂之子（或弟），得特尔纳特许可即位；与葡萄牙人勾结，1581年阵亡')
add(BAC, 'Alauddin II', '阿拉乌丁二世', 1581, 1609, ep='circa', nen='Young son of Dom João; cast off Ternate\'s yoke after Babullah\'s death, aided the Spanish invasions (1603, 1606), made the contract with the VOC (1609) and died soon after', nzh='多姆·若昂之幼子；巴布拉卒后摆脱特尔纳特之控制，助西班牙人入侵（1603、1606年），与荷兰东印度公司订约（1609年），不久卒')
add(BAC, 'Kaicili Malito', '马利托王子', 1609, 1614, title='title.regent', role='regent', sp='circa', nen='Regent after Alauddin II\'s death, killed in a sea battle against Tidore (1614)', nzh='阿拉乌丁二世卒后之摄政，1614年于对蒂多雷之海战中阵亡')
add(BAC, 'Nurusalat', '努鲁萨拉特', 1609, 1649, sp='circa', nen='Son of Alauddin II; c. 1609–1649; married a daughter of Saidi Berkat of Ternate (1616)', nzh='阿拉乌丁二世之子；约1609—1649年；娶特尔纳特赛义迪·贝尔卡特之女（1616年）')
add(BAC, 'Muhammad Ali', '穆罕默德·阿里', 1649, 1655, nen='Son of Nurusalat; signed the clove-extirpation contract (1653); held by the rebels in the Great Ambon War and mortally wounded at Manipa (1655)', nzh='努鲁萨拉特之子；签灭丁香约（1653年）；安汶大战中为叛军所挟，于马尼帕受重伤而卒（1655年）')
add(BAC, 'Alauddin III', '阿拉乌丁三世', 1655, 1701, nen='Son of Muhammad Ali; contracts with the VOC of January 1656 and April 1667; sold the Obi islands to the VOC (1682)', nzh='穆罕默德·阿里之子；1656年1月与1667年4月与荷兰东印度公司订约；1682年将奥比群岛售予公司')

# ------------------------------------------------------------------ 8. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.jailolo', 'Jailolo', '吉洛洛', 'Jailolo, West Halmahera', '吉洛洛（西哈马黑拉）', 'IDN', '', 'Seat of the kings of Jailolo on Jailolo Bay. Point entered by hand (the town; enwiki "Jailolo" is the volcano, so no request)', '吉洛洛诸王之王都，在吉洛洛湾。坐标手工录入（城镇；英文维基“Jailolo”为火山，故不请求）', '1.0833', '127.4667')
term('place.kasiruta', 'Kasiruta', '卡西鲁塔', 'Kasiruta Island, South Halmahera', '卡西鲁塔岛（南哈马黑拉）', 'IDN', '', 'Seat of the kings of Bacan until the early 17th century. Point entered by hand (the island; enwiki "Kasiruta" redirects to the Bacan Islands)', '17世纪初以前巴占诸王之王都。坐标手工录入（该岛；英文维基“Kasiruta”重定向至巴占群岛）', '-0.4167', '127.2')
if A:
    term('place.labuha', 'Labuha (Amassing)', '拉布哈（阿马辛）', 'Labuha, South Halmahera', '拉布哈（南哈马黑拉）', 'IDN', 'Labuha', 'Seat of the sultans of Bacan at Amassing near Labuha from the early 17th century (Fort Barneveld, 1609)', '17世纪初起巴占苏丹之王都，在拉布哈附近之阿马辛（巴内费尔特堡，1609年）')
for pid_, req in [('place.ternate', 'Ternate'), ('place.tidore', 'Tidore')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.add_term('ethnic_groups', id='eth.bacan', en='Bacan', zh='巴占人', parent='eth.austronesian', level='people', source=W,
           note_en='The Malay-speaking people of the Bacan islands, thought to have migrated from Borneo (enwiki "Bacan Malay")', note_zh='巴占群岛操马来语之民族，相传自婆罗洲迁来（英文维基“巴占马来语”）')
d.add_term('languages', id='lang.bacan_malay', en='Bacan Malay', zh='巴占马来语', parent='lang.austronesian', level='language', iso639_3='btj', glottocode='baca1243', source=W,
           note_en='A Malayic language of Bacan, distinct from North Moluccan Malay', note_zh='巴占之马来语支语言，有别于北马鲁古马来语')

OLD = (TER, TID)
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
MAL = ('A sultan ruling with a council of bobato (heads of the soa) and the first minister (jogugu), sea lord (kapita laut) and magistrates; outlying lands under appointed governors (kimelaha) and tributary sangaji', '苏丹与诸头人（各“索阿”之长）会议及首相（若古古）、海军统领（卡皮塔·劳特）与法官共治；外地由所任总督（基梅拉哈）与纳贡之桑加吉治理')
ISLN = ('Sunni Islam of the Shafi\'i school, the faith of the court and its officials (bobato akhirat); most subjects kept local religions into the 16th century (Pires: 200 Muslims among Tidore\'s 2,000 men)', '沙斐仪派逊尼伊斯兰教，宫廷及其宗教官员（彼岸头人）之信仰；16世纪多数臣民仍守本地宗教（皮雷斯：蒂多雷二千人中穆斯林二百）')
MALY = ('Malay, the language of the court\'s letters and of trade (Boheyat\'s letters of 1521–1522)', '马来语，宫廷书信与贸易用语（博赫亚特1521—1522年之信）')
for pid, cap, eth, lang, capn in [(TER, 'place.ternate', 'eth.ternate', 'lang.ternate', ('On Ternate island: the court near the Portuguese fort, which Babullah made his palace Gammalamma (1575–1606), then at Malayo and Tolucco (from 1661)', '在特尔纳特岛：宫廷先近葡萄牙堡，巴布拉以之为王宫甘马兰马（1575—1606年），后在马拉约与托卢科（1661年起）')),
                                  (TID, 'place.tidore', 'eth.tidore', 'lang.tidore', ('On Tidore island (Soasio; Fort Tohula from 1662)', '在蒂多雷岛（索阿西奥；1662年起托胡拉堡）'))]:
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *MAL, 'probable')
    att(pid, 'capital', cap, 'seat', s_, e_, 'true', *capn)
    att(pid, 'ethnic_group', eth, 'ruling', s_, e_, 'true')
    att(pid, 'language', lang, 'official', s_, e_, 'true')
    att(pid, 'language', 'lang.malay', 'official', s_, e_, 'false', *MALY, 'probable')
    att(pid, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', *ISLN, 'probable')
s_, e_ = span_of(JAI)
att(JAI, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan (Jika ma-kolano) ruling the bay and its hinterland in western Halmahera, allied with the Tobaru of the north', '苏丹（海湾之主）统治哈马黑拉西部之海湾及其腹地，与北部之托巴鲁人结盟', 'probable')
att(JAI, 'capital', 'place.jailolo', 'seat', s_, e_, 'true', 'Katarabumi\'s stone fort near the bay, garrisoned by 1,200 men, destroyed in 1551', '卡塔拉布米近湾之石堡，驻兵一千二百，1551年被毁', 'probable')
att(JAI, 'ethnic_group', 'eth.north_halmaheran_peoples', 'ruling', s_, e_, 'true', 'Grouping: the people of Jailolo and its hinterland (Sahu, Wayoli and related North Halmaheran peoples) are not named as one people in the sources read', '分组：所读资料未将吉洛洛及其腹地之民（萨胡、瓦约利等北哈马黑拉诸民族）称为一族', 'probable')
att(JAI, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', 'The faith of the king and court; the kingdom was still largely heathen (Pires, c. 1515)', '国王与宫廷之信仰；王国仍多为异教徒（皮雷斯，约1515年）', 'probable')
s_, e_ = span_of(BAC)
att(BAC, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan ruling the Bacanese soanang through the jogugu, hukum and a sea lord (kapitan laut), usually the heir; outlying chiefs (ambasaya, datu) and claims on Seram and the Papuan islands', '苏丹经由若古古、法官与海军统领（多为储君）统治巴占人各“索阿南”；外地首领（安巴萨亚、达图）及对塞兰与巴布亚诸岛之宣称', 'probable')
att(BAC, 'capital', 'place.kasiruta', 'seat', s_, 1609, 'true', 'The royal seat on Kasiruta, abandoned by the early 17th century', '卡西鲁塔之王都，17世纪初废弃', 'probable', ep='circa')
if A:
    att(BAC, 'capital', 'place.labuha', 'seat', 1609, e_, 'false', 'Amassing, on the south-west side of Bacan island near Labuha, chosen for fear of Tidore\'s war fleets (Dutch sources)', '阿马辛，在巴占岛西南、拉布哈附近，因惧蒂多雷舰队而迁（荷兰资料）', 'probable', sp='circa')
att(BAC, 'ethnic_group', 'eth.bacan', 'ruling', s_, e_, 'true', cert='probable')
att(BAC, 'language', 'lang.bacan_malay', 'official', s_, e_, 'true', 'Bacan Malay, closer to the Malay of the Straits than other Malay of Maluku', '巴占马来语，较马鲁古其他马来语更近海峡马来语', 'probable')
att(BAC, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', 'Islam confined to a thin layer of society in the 16th century', '16世纪伊斯兰教仅及社会上层', 'probable')
att(BAC, 'religion', 'rel.catholicism', 'ruling', 1557, 1575, 'false', 'Hairun\'s baptism as Dom João (1557) and the Christian community of Labuha; he was forced back to Islam under Babullah\'s attacks', '海伦受洗为多姆·若昂（1557年）及拉布哈之基督教团体；在巴布拉攻击下被迫回归伊斯兰教', 'probable', ep='circa')

# ------------------------------------------------------------------ 9. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    ay, py = min(max(int(ay), int(ph['start'])), pe_), min(max(int(py), int(ph['start'])), pe_)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=W)
EA = ('estimate', 'enwiki', 'disputed')
POPM = ('Population: estimate; the North Malukan kingdoms counted their men in thousands (Pires, c. 1515: Tidore 2,000 under the king\'s direct rule), far below the 3 M threshold (D).', '人口：估计值；北马鲁古诸国之人以千计（皮雷斯约1515年：蒂多雷国王直辖二千人），远低于300万门槛（D）。')
NOTCL = ('Not in Cliopatria (no Maluku entity in v0.21).', 'Cliopatria无此实体（v0.21无马鲁古实体）。')
VAS = ('Tributary sangaji and vassal kings are not counted (§7b).', '纳贡之桑加吉与藩王不计（§7b）。')
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
TERM = {1486: (2, 0.04, 'Area: estimate; Ternate island (111 km²) with parts of Moti, Makian and the Halmahera coast.', '面积：估计值；特尔纳特岛（111平方公里）及莫蒂、马基安与哈马黑拉沿岸之一部。'),
        1522: (10, 0.12, 'Area: estimate; with the Halmahera lands taken from Jailolo (1551) and the governed lands of the Ambon Quarter (Hoamoal) and Sula.', '面积：估计值；加上取自吉洛洛之哈马黑拉之地（1551年）及安汶区（霍阿莫阿尔）与苏拉之直辖地。'),
        1570: (30, 0.28, 'Area: estimate; Babullah\'s governed realm (Halmahera, Sula, Buru, Hoamoal and the Ambon Quarter, Banggai); the "72 islands" include many tributaries not counted.', '面积：估计值；巴布拉之直辖疆域（哈马黑拉、苏拉、布鲁、霍阿莫阿尔与安汶区、邦盖）；“七十二岛”含许多不计之纳贡者。'),
        1606: (25, 0.25, 'Area: estimate; the realm under the VOC alliance, the south of Ternate island held by Spain.', '面积：估计值；与荷兰结盟时之疆域，特尔纳特岛南部为西班牙所据。'),
        1652: (15, 0.15, 'Area: estimate; Hoamoal and the Ambon Quarter given up (1652–1656), gains on Sulawesi after 1667.', '面积：估计值；放弃霍阿莫阿尔与安汶区（1652—1656年），1667年后于苏拉威西有所得。')}
for sid, s, e in ph_rows(TER):
    a, p, en, zh = TERM[s]
    M(sid, a, s + 10, *EA, p, s + 10, *EA, en + ' ' + VAS[0] + ' ' + NOTCL[0] + ' ' + POPM[0], zh + VAS[1] + NOTCL[1] + POPM[1])
TIDM = {TID_S: (3, 0.025, 'Area: estimate; Tidore island (116 km²) with parts of Moti, Makian and south-east Halmahera.', '面积：估计值；蒂多雷岛（116平方公里）及莫蒂、马基安与哈马黑拉东南之一部。'),
        1521: (5, 0.045, 'Area: estimate; Tidore with the Gamrange lands of south-east Halmahera (Maba, Weda, Patani).', '面积：估计值；蒂多雷及哈马黑拉东南之甘兰格（马巴、韦达、帕塔尼）。'),
        1578: (5, 0.04, 'Area: estimate, as before; vital Halmahera lands were lost at the end of the 16th century.', '面积：估计值，同前；16世纪末失哈马黑拉要地。'),
        1657: (10, 0.08, 'Area: estimate; with East Seram (granted 1700); the Raja Ampat and Papuan kings are vassals and not counted.', '面积：估计值；加东塞兰（1700年所予）；拉贾安帕特与巴布亚诸王为藩属，不计。'),
        1728: (6, 0.06, 'Area: estimate; East Seram ceded (1768).', '面积：估计值；割让东塞兰（1768年）。'),
        1797: (6, 0.06, 'Area: estimate; Tidore and Gamrange under Nuku.', '面积：估计值；努库治下之蒂多雷与甘兰格。')}
for sid, s, e in ph_rows(TID):
    a, p, en, zh = TIDM[s]
    M(sid, a, s + 5, *EA, p, s + 5, *EA, en + ' ' + VAS[0] + ' ' + NOTCL[0] + ' ' + POPM[0], zh + VAS[1] + NOTCL[1] + POPM[1])
for sid, s, e in ph_rows(JAI):
    M(sid, 4, s + 5, *EA, 0.03, s + 5, *EA, 'Area: estimate; the bay and hinterland of western Halmahera (Jailolo, Sahu; about 4 thousand km²); Katarabumi had about 4,000 able-bodied men. ' + NOTCL[0] + ' ' + POPM[0],
      '面积：估计值；哈马黑拉西部之海湾及腹地（吉洛洛、萨胡；约4千平方公里）；卡塔拉布米有壮丁约四千。' + NOTCL[1] + POPM[1])
BACM = {1512: (5, 0.03), 1557: (5, 0.03), 1609: (5, 0.02)}
for sid, s, e in ph_rows(BAC):
    a, p = BACM[s]
    M(sid, a, s + 10, *EA, p, s + 10, *EA, 'Area: estimate; the Bacan islands (Bacan, Kasiruta, Mandioli; Obi to 1682) and the Gane coast of Halmahera, about 5 thousand km²; the claims on Seram and the Papuan islands are not counted (§7b). ' + NOTCL[0] + ' ' + POPM[0],
      '面积：估计值；巴占群岛（巴占、卡西鲁塔、曼迪奥利；奥比至1682年）及哈马黑拉之加内沿岸，约5千平方公里；对塞兰与巴布亚诸岛之宣称不计（§7b）。' + NOTCL[1] + POPM[1])
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(TER, PORT, 'vassal_of', start=1560, end=1570, certainty='disputed', source=W, note_en='Hairun\'s act of vassalage to the King of Portugal (1560, co-signed by Babullah; the oldest preserved Indonesian letter with seals): the sultan kept his own wars and succession (I5 holds), and the Portuguese murdered him (1570)', note_zh='海伦向葡萄牙国王称臣之书（1560年，巴布拉副署；现存最古之带印印尼书信）：苏丹仍自主战和与继承（合于I5），终为葡萄牙人所杀（1570年）')
rel(TID, SPAIN, 'vassal_of', start=1606, end=1663 if A else 1657, certainty='probable', source=W, note_en='Formally a vassal of the King of Spain with Spanish garrisons (enwiki "Saifuddin of Tidore"); the sultans kept their own wars and succession (I5 holds)', note_zh='形式上为西班牙国王之藩属，有西班牙驻军（英文维基“蒂多雷的赛义夫丁”）；苏丹仍自主战和与继承（合于I5）')
rel(BAC, TER, 'vassal_of', start=1577, end=1583, certainty='probable', source=W, note_en='Under Ternate\'s yoke after Babullah had Dom João poisoned; Dom Henrique took the throne with Ternate\'s leave (investiture); Alauddin II cast it off after Babullah\'s death (1583)', note_zh='巴布拉毒杀多姆·若昂后受特尔纳特控制；多姆·恩里克得特尔纳特许可即位（册封）；巴布拉卒（1583年）后阿拉乌丁二世摆脱之')
rel(JAI, TER, 'merged_into', start=1551, certainty='probable', source=W, note_en='Reduced to a vassal principality (sangaji) of Ternate after the fall of Jailolo (1551; recorded i5_v3); its lands later administered by Ternate', note_zh='吉洛洛陷落（1551年）后降为特尔纳特之藩属领地（桑加吉；记为i5_v3）；其地后由特尔纳特治理')

# ------------------------------------------------------------------ 11. exclusions (§2a)
X = {}
X['jai_v'] = d.add_exclusion(name_en='Jailolo under Ternate (the vassal kings)', name_zh='特尔纳特治下之吉洛洛（藩王）', start=1551, end=1656, region_id=SEA, outcome='i5_v3', related_polity_id=TER, source=W,
    reason_en='S3-G02-G1d (S139): after the fall of Jailolo (1551) Katarabumi\'s successors ruled as sangaji and, from 1558, again with the title of sultan given by the Portuguese, but as Ternate\'s tributaries bound to it by marriages; Kaicili Gujarati was killed by Ternate\'s fleet (c. 1560), Doa fought in Ternate\'s wars and left Jailolo for Ternate (1611), and the last Raja Jailolo was killed by the Dutch (1656). Fails I5 V3 (no external action of their own); Kaicili Alam (d. 1684) only held the claim.',
    reason_zh='S3-G02-G1d（S139）：吉洛洛陷落（1551年）后，卡塔拉布米之后继者以桑加吉身份统治，1558年起又获葡萄牙人所予之苏丹称号，然为特尔纳特之纳贡者，以联姻相系；古贾拉蒂王子为特尔纳特舰队所杀（约1560年），多阿为特尔纳特征战，1611年弃吉洛洛移居特尔纳特，末代吉洛洛王为荷兰人所杀（1656年）。不合I5 V3（无自主对外行动）；卡拉马特·阿拉姆王子（1684年卒）仅有其名分。')
X['jai_r'] = d.add_exclusion(name_en='Jailolo restored by Nuku', name_zh='努库复立之吉洛洛', start=1797, end=1832, region_id=SEA, outcome='i5_v1', related_polity_id=TID, source=W,
    reason_en='S3-G02-G1d (S139): Nuku enthroned Muhammad Arif Bila, a former Tidorese chief minister tracing his pedigree from Kaicili Alam, as Sultan of Jailolo (1796–1797) to restore the four kingdoms of Maluku; after 1806 Muhammad Asgar ruled under Ternate and the Dutch, who later used him as "Sultan Ceram" (1825–1832). Fails I5 V1: the rulers were installed by Tidore and then by the colonial power.',
    reason_zh='S3-G02-G1d（S139）：努库立曾任蒂多雷首相、自称出自卡拉马特·阿拉姆之穆罕默德·阿里夫·比拉为吉洛洛苏丹（1796—1797年），以复马鲁古四国之制；1806年后穆罕默德·阿斯加尔在特尔纳特与荷兰之下统治，荷兰后以之为“塞兰苏丹”（1825—1832年）。不合I5 V1：其君先由蒂多雷、后由殖民政权所立。')
X['siau'] = d.add_exclusion(name_en='Kingdom of Siau', name_zh='锡奥王国', start=1510, end=1677, start_precision='circa', region_id=SEA, outcome='defer', related_polity_id=TER, source=W,
    reason_en='S3-G02-G1d (S139), S128 C080: the Christian kingdom of the Siau islands north of Sulawesi, founded by Lokongbanua II (1510 in tradition), with lands in the Sangihe islands and the Minahasa coast; under Spanish protection with a garrison until Sibori Amsterdam of Ternate and the VOC took it (1677). The kings before the 17th century are known from local tradition only, the enwiki article is thinly sourced, and no independent source could be read: deferred to the region close.',
    reason_zh='S3-G02-G1d（S139），S128 C080：苏拉威西以北锡奥群岛之基督教王国，传说由洛孔巴努阿二世建于1510年，领有桑义赫群岛与米纳哈萨沿岸之地；受西班牙保护并有驻军，至1677年特尔纳特之西博里·阿姆斯特丹与荷兰东印度公司取之。17世纪前之王仅见地方传说，英文维基条目出处单薄，未能读到独立资料：暂缓至区域收尾。')
X['bolaang'] = d.add_exclusion(name_en='Kingdom of Bolaang (Bolaang Mongondow)', name_zh='博朗王国（博朗蒙贡多）', start=1670, end=1694, region_id=SEA, outcome='defer', source=W,
    reason_en='S3-G02-G1d (S139), S128 C080: Loloda Mokoagow, son of the Mongondow paramount chief Tadohe, took the title datu (1670) and ruled from the port of Bolaang over much of the Minahasa coast until the VOC-backed border agreement with the Minahasa (21 September 1694) confined it to the Mongondow plateau. The enwiki article is tagged for want of citations; whether the 1694 agreement or an earlier VOC contract ends it under R7 cannot be read: deferred to the region close.',
    reason_zh='S3-G02-G1d（S139），S128 C080：蒙贡多大酋长塔多赫之子洛洛达·莫科阿戈于1670年称“达图”（王），自博朗港统治米纳哈萨沿岸大部，至1694年9月21日荷兰东印度公司所支持之与米纳哈萨之划界协议将其限于蒙贡多高原。英文维基条目标注缺乏引证；依R7应止于1694年协议抑或更早之公司条约，无从读得：暂缓至区域收尾。')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)
# ------------------------------------------------------------------ 13. Cliopatria crosswalk: Cliopatria v0.21 has no Maluku entity (checked 2026-11-13).

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power); the G1a–G1c kingdoms (Demak, Banten, Gelgel) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Kora-kora war fleets, forts and imported firearms: the ordinary technology of the island states.', '科拉科拉战船、堡垒与输入之火器：岛国之通行技术。')
SOC = g('C', 'Soa kin groups, serf labour (ngofangare) and slaves; no relief beyond the ordinary.', '“索阿”亲族组织、农奴（恩戈凡加雷）劳役与奴隶；赈济未逾常例。')
SOCL = g('C', L + 'customary soa obligations.', LZ + '“索阿”之习惯义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
CLOVE = g('B', 'With Tidore the world\'s only major source of cloves.', '与蒂多雷同为世界唯一之丁香主产地。')
RT = {}
RT[TER] = {1486: CC(CLOVE, g('C', 'Local wars with Tidore and Jailolo.', '与蒂多雷、吉洛洛之地方战争。'),
                    g('C', 'The first Islamic sultanate of Maluku.', '马鲁古首个伊斯兰苏丹国。'), g('C', 'A sultan with the bobato under Islamic law.', '苏丹与诸头人依伊斯兰法治国。')),
           1522: CC(CLOVE, g('B', 'Took Jailolo (1551) and held its periphery.', '取吉洛洛（1551年）并控制其外围。'),
                    g('C', 'The oldest Malay letters (1521–1522).', '最古之马来文书信（1521—1522年）。'), g('C', 'Child sultans; the Portuguese deposed and exiled rulers.', '幼主在位；葡萄牙人废黜流放君主。')),
           1570: CC(g('B', 'Free trade in spices drew Javanese, Malay and European merchants.', '香料自由贸易吸引爪哇、马来与欧洲商人。'), g('B', 'Expelled the Portuguese (1575); regional hegemon.', '逐葡萄牙人（1575年）；地区霸主。'),
                    g('B', 'Spread Islam and Ternate\'s language across eastern Indonesia.', '传播伊斯兰教与特尔纳特语于印尼东部。'), g('B', 'Fala Raha governors over the "72 islands".', '四大家族之总督治“七十二岛”。'))}
if A:
    RT[TER][1606] = CC(CLOVE, g('B', 'Hamzah expanded in Sulawesi and Seram.', '哈姆扎扩张于苏拉威西与塞兰。'),
                       g('C', 'Court Islam and Malay letters.', '宫廷伊斯兰教与马来文书信。'), g('B', 'Kept its governors over a wide realm.', '仍以总督治广阔疆域。'))
    RT[TER][1652] = CC(g('C', 'Clove trees extirpated for VOC payments.', '为公司年金砍伐丁香树。'), g('C', 'Lost to the VOC (1681).', '败于荷兰东印度公司（1681年）。'),
                       g('C', 'Little new.', '少有新作。'), g('C', 'Dependent on the VOC; revolts of the grandees.', '依赖公司；诸大臣叛乱。'),
                       soc=g('C', 'Hoamoal\'s 12,000 people removed to Ambon (1656).', '霍阿莫阿尔一万二千人被迁至安汶（1656年）。'))
else:
    RT[TER][1570] = CC(g('B', 'Free trade in spices drew Javanese, Malay and European merchants.', '香料自由贸易吸引爪哇、马来与欧洲商人。'), g('B', 'Expelled the Portuguese (1575); regional hegemon.', '逐葡萄牙人（1575年）；地区霸主。'),
                       g('B', 'Spread Islam and Ternate\'s language across eastern Indonesia.', '传播伊斯兰教与特尔纳特语于印尼东部。'), g('B', 'Fala Raha governors over the "72 islands".', '四大家族之总督治“七十二岛”。'))
RT[TID] = {TID_S: LL(CLOVE, g('C', L + 'raids remembered in tradition.', LZ + '传说中之远征。'),
                     g('C', 'Conversion of the court to Islam.', '宫廷改宗伊斯兰教。'), g('C', L + 'a kolano turned sultan.', LZ + '科拉诺转为苏丹。')),
           1521: CC(CLOVE, g('C', 'Repeated defeats by the Portuguese.', '屡败于葡萄牙人。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Spanish alliance for survival.', '借西班牙之盟以图存。')),
           1578: CC(CLOVE, g('C', 'Held its own with Iberian forts.', '借伊比利亚堡垒自保。'),
                    g('C', 'Court Islam; a few Catholic converts.', '宫廷伊斯兰教；少数天主教皈依者。'), g('C', 'Rival royal lineages, rapid throne shifts.', '王室两系相争，王位更迭频繁。'))}
if A:
    RT[TID][1657] = CC(g('B', 'Papuan forest products and Dutch payments.', '巴布亚林产与荷兰年金。'), g('B', 'Hongi fleets kept the Papuan islands in tribute.', '“洪吉”舰队使巴布亚诸岛纳贡。'),
                       g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('B', 'Saifuddin\'s court bound its periphery by gifts.', '赛义夫丁之宫廷以馈赠维系外围。'),
                       soc=g('C', 'Tribute in slaves from the Papuan lands.', '巴布亚地区以奴隶纳贡。'))
    RT[TID][1728] = CC(g('C', 'Impoverished by the extirpation.', '因灭丁香而贫困。'), g('C', 'Rebellion in Salawati; Iranun raids.', '萨拉瓦蒂叛乱；伊拉农人侵扰。'),
                       g('C', 'Little new.', '少有新作。'), g('C', 'East Seram ceded; the sultan deposed by the VOC.', '割东塞兰；苏丹为公司所废。'))
RT[TID][1797] = CC(g('C', 'War economy of raids.', '劫掠之战时经济。'), g('B', 'Nuku\'s fleets took Tidore and, with the British, Ternate.', '努库舰队取蒂多雷，并与英军共取特尔纳特。'),
                   g('C', 'Islam as the rising\'s rallying creed.', '伊斯兰教为起事之号召。'), g('C', 'A war-time sultanate restoring the four kingdoms.', '战时苏丹国，复四国之制。'))
RT[JAI] = {1514: LL(g('C', 'Foodstuff and wild cloves; the only real port of Halmahera.', '粮食与野生丁香；哈马黑拉唯一良港。'), g('B', 'Expanded in Halmahera at Ternate\'s cost.', '于哈马黑拉扩张，损特尔纳特之地。'),
                    g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A king and then a regency for a child.', '国王在位，继为幼主摄政。')),
           1533: LL(g('C', 'Foodstuff, little or no cloves.', '粮食，几无丁香。'), g('B', 'Katarabumi resisted Ternate and the Portuguese for 18 years.', '卡塔拉布米抗特尔纳特与葡萄牙十八年。'),
                    g('C', 'Katarabumi\'s script, now lost.', '卡塔拉布米所创文字，已失传。'), g('C', 'A usurper sultan ruling from a fort.', '篡位之苏丹据堡统治。'))}
RT[BAC] = {1512: LL(g('B', 'More men and ships than Ternate; cloves as much as Ternate by mid-century.', '人船多于特尔纳特；世纪中叶丁香产量与之相当。'), g('C', 'Raided by the Portuguese (1534).', '遭葡萄牙人袭击（1534年）。'),
                    g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A king at Kasiruta with claims on Seram.', '卡西鲁塔之王，宣称领有塞兰。')),
           1557: LL(g('C', 'Ravaged by Ternate\'s attacks.', '遭特尔纳特攻击而残破。'), g('C', 'Aided the Spanish invasions (1603, 1606).', '助西班牙人入侵（1603、1606年）。'),
                    g('C', 'A Catholic ruler and a Christian community at Labuha.', '天主教君主与拉布哈之基督教团体。'), g('C', 'Under Ternate\'s yoke, then a weak recovery.', '受制于特尔纳特，继而微弱恢复。'))}
if A:
    RT[BAC][1609] = LL(g('C', 'Spice trade under the VOC monopoly.', '公司专营下之香料贸易。'), g('C', 'Wars at the VOC\'s side; the sultan killed in the Ambon War.', '随公司征战；苏丹死于安汶大战。'),
                       g('C', L + 'little new.', LZ + '少有新作。'), g('C', 'A shrunken realm with a Dutch fort.', '疆域萎缩，有荷兰堡垒。'))
RSRC = {TER: 'enwiki;britannica_ternate', TID: 'enwiki;swadling_plumes', JAI: W, BAC: W}
for pid in (TER, TID, JAI, BAC):
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in (TER, TID, JAI, BAC):
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
import nominal_labels
for pid in (TER, TID, JAI, BAC):
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
