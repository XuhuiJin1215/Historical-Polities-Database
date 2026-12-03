"""S141 — S3-G02-B8: Sumatra (Samudera Pasai, Aceh, Pagaruyung, Jambi, Palembang, Siak; adds Lamuri and Aru).
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S141-G02-B8.md. Template: changes/S140_G02_G1e.py (adds) and
changes/S139_G02_G1d.py (legacy polities). One batch under W6 (6 legacy polities and 2 adds: 35 phases, about 130 ruler rows).

Records: Pedir i4 (carried from S133/S128 C054); Deli 1814–1854, Serdang/Langkat/Asahan and Indragiri defer (S128 C125);
Taha's Upper Jambi 1858–1904 defer.

Switches (recommendation first; see the report):
  D1 Aceh's end:
      'a' 20 January 1903, the surrender of Sultan Muhammad Daud Syah (Britannica: surrendered 1903, exiled 1905); the
          sultanate kept a court in the interior (Keumala) and most of the country through the first decades of the Aceh War,
          so 1874–1903 is a phase;
    | 'b' 1874, the fall of the kraton of Kutaraja (31 January 1874) and the Dutch declaration of annexation; the later
          sultan is a resistance leader (recorded i3).
  D2 Palembang's start:
      'a' c. 1547, the Palembang kingdom of Ki Gede ing Suro's house (Pangeran Sedo ing Lautan; idwiki "Kerajaan Palembang"),
          of which the sultanate proclaimed in 1659 is the same house and seat with a new title (v1.19: no new polity);
          Javanese overlordship (Demak, Pajang, Mataram 1641) read as tribute;
    | 'b' 1659, the proclamation of the sultanate by Susuhunan Abdurrahman (legacy); the earlier kingdom a Javanese
          dependency (recorded i5_v3).
  D3 Palembang's end:
      'a' 1821, the Dutch conquest: Mahmud Badaruddin II exiled, Prabu Anom installed by the Dutch (V1) under a Dutch
          commissioner whose administration stood above the sultan (T2);
    | 'b' 7 October 1823, the formal abolition of the sultanate (legacy).

Run from the repo root:  python changes/S141_G02_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S141_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in ('D1', 'D2', 'D3'))
d = Data('.', session='S141')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
PAS, PAG, ACE, JAM, PAL, SIA = 'P00601', 'P00649', 'P00755', 'P00819', 'P00843', 'P00873'
VOC, NL, POR, UK, JOH, MAJ, MAT, OTT, YUAN, MING = 'P00812', 'P00950', 'P00528', 'P00859', 'P00785', 'P00616', 'P00810', 'P00621', 'P00603', 'P00664'
ACE_E = 1903 if A1 else 1874
PAL_S = 1547 if A2 else 1659
PAL_E = 1821 if A3 else 1823

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_aceh', 'Encyclopaedia Britannica, "Aceh" (province article) and "Acehnese War" (print article 3618)', 'https://www.britannica.com/place/Aceh', DATE,
         'Read through search extracts and the print version of "Acehnese War": the Dutch withdrew their reservation in 1873 and sent two expeditions; the palace was seized and shortly afterwards the sultan died; more than 25 years of open warfare; Muhammad Daud Syah surrendered to the Dutch in 1903 and was exiled in 1905; the war article gives 1904 for the conquest of the whole region and mentions a treaty with the new sultan recognising Dutch sovereignty that he could not enforce'),
        ('britannica_palembang', 'Encyclopaedia Britannica, "Palembang"', 'https://www.britannica.com/place/Palembang', DATE,
         'Read through a search extract: the VOC set up a trading post in 1617 and built a fort in 1659; in the mid-17th century the city became the seat of a sultanate; it was intermittently under British suzerainty (1811–14; 1818–21) and was finally abolished by the Dutch in 1823, although the sultan did not surrender until 1825'),
        ('britannica_islam_id', 'Encyclopaedia Britannica, "Indonesia: Islamic influence in Indonesia"', 'https://www.britannica.com/place/Indonesia/Islamic-influence-in-Indonesia', DATE,
         'Read through a search extract: a royal tomb at Samudra-Pasai, dated 1297, is inscribed entirely in Arabic'),
        ('locherscholten2003', 'Elsbeth Locher-Scholten, "The Establishment of Colonial Rule in Jambi: The Dual Strand of Politics and Economics" (KNAW Digital Library)', 'https://dwc.knaw.nl/DL/publications/PU00010621.pdf', DATE,
         'Read through a summary of the full text: Facharudin came to the throne in the 1820s; after his advance on Palembang (1833) a Dutch expedition forced him to capitulate; by the contracts of 1833 and 1834 he ceded the fort at Muara Kompeh and the right to levy import and export duties and kept internal self-government, Dutch officials reading the contract as a cession of sovereignty; Taha (1855–1904) was deposed by the expedition of 1858 and stayed de facto ruler of Upper Jambi; the Resident assumed the sultan\'s authority in 1901; Taha was killed in 1904'),
        ('asril_siak', 'Asril, "Raja Kecil Pendiri Kerajaan Siak Sri Indrapura", Jurnal Sosial Budaya (Lentera, Universitas Riau)', 'https://lentera.ejournal.unri.ac.id/index.php/JSBS/article/download/1973/1942', DATE,
         'Read through a search extract: comparing the Tuhfat al-Nafis and the Syair Perang Siak, Raja Kecil founded an independent kingdom at Buantan on the Siak in 1723 and was crowned as Sultan Abdul Jalil Rakhmat Syah (1723–1746); the name Siak Sri Indrapura dates from the second ruler'),
        ('bl_siak1858', 'British Library, India Office Records: notification of the Dutch East Indies Government respecting a treaty of February 1858 between the Netherlands and the ruler of Siak Sri Indrapura', 'https://searcharchives.bl.uk/catalog/041-000542170', DATE,
         'Catalogue record read: confirms the treaty of February 1858 between the Netherlands and the ruler of Siak')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7V = ('R7 (standards v1.42) as read in S139 D1 a and S140 D3 a: monopoly and alliance contracts that left the ruler his own wars and succession do not end the polity; the contract that makes him a vassal or puts a resident over him does', 'R7（标准v1.42）依S139 D1 a与S140 D3 a之读法：仍许君主自主战和与继承之专营或同盟约不使政权终止；使其为藩属或置驻扎官于其上之约则然')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1. polities: names, enwiki titles, founders
d.set_polity(PAS, enwiki='Samudera Pasai Sultanate', source=W)
d.set_polity(ACE, enwiki='Aceh Sultanate', source=W)
d.set_polity(PAG, enwiki='Pagaruyung kingdom', source=W)
d.set_polity(JAM, enwiki='Jambi Sultanate', source=W)
d.set_polity(PAL, name_en='Palembang Sultanate', name_zh='巨港苏丹国', enwiki='Palembang Sultanate', source=W,
             **({'founder_en': 'Pangeran Sedo ing Lautan', 'founder_zh': '塞多·英·劳坦亲王'} if A2 else {}))
d.set_polity(SIA, founder_en='Raja Kecil', founder_zh='拉惹基吉', enwiki='Sultanate of Siak Sri Indrapura', source=W)

# ------------------------------------------------------------------ 2. adds (S128 C052 Lamuri, C053 Aru)
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

LAM_PH = [P(1292, 1409, 'Lambri of the travellers', '游记中之南巫里',
            'From the first record of its king (Marco Polo, 1292: the kingdom of Lambri, which had submitted to the Great Khan): a port of the northern tip of Sumatra at war with Samudera (Odoric of Pordenone), listed among the lands claimed by Majapahit (1365) and partly destroyed by the tsunami of 1394, until its king\'s embassy to the Ming with Zheng He\'s fleet (1409).',
            '自其王首见记载（马可·波罗1292年：已臣服大汗之南巫里国）起：苏门答腊北端之港国，与苏木都剌常相攻战（鄂多立克），为满者伯夷所列之属地（1365年），1394年部分毁于海啸，至其王随郑和船队入明朝贡（1409年）止。'),
          P(1409, 1513, 'Islamic Lamuri', '伊斯兰化之南浡里',
            'From the Lamuri embassy to the Ming (1409): a Muslim kingdom of about a thousand households (Ma Huan, 1416) ruled by maliks and sultans whose tombstones at Lam Reh are dated 1419–1503, until it came under the king of Aceh (Pires, c. 1513).',
            '自南浡里遣使入明（1409年）起：约千余户之穆斯林国（马欢1416年），由马利克与苏丹统治，其墓碑见于兰雷，纪年1419—1503年，至归亚齐之王（皮雷斯约1513年）止。')]
LAM = newp('lamuri', fields={'name_en': 'Lamuri', 'name_zh': '南浡里', 'enwiki': 'Lambri'},
    spans=[{'start': 1292, 'end': 1513, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;idwiki',
            'note_en': 'S3-G02-B8 (S141): the kingdom at the northern tip of Sumatra (Lamri, Lambri; Chinese Lanwuli, Nanwuli, Nanboli), centred from the 13th century at Lam Reh east of Banda Aceh, the predecessor of Aceh on the same coast. Included under R4 (standards v1.42) and tested singly (R1 b): its king is recorded as submitting to the Great Khan (Marco Polo, 1292) and as coming to the Ming court with Zheng He\'s fleet (1409; Ming shi 325, via zhwiki), and its later rulers are known from dated tombstones (1419–1503). The span runs from the first to the last record. Nominal start: 900 (Ibn Khurdadhbih\'s Rami and al-Masudi\'s kings of Ramin; the Tanjore inscription of 1025 names Ilamuridesam; no ruler or embassy is recorded before 1292). Lamuri paid tribute to Sanfoqi in the 13th century (Zhu fan zhi) and to Majapahit in the 14th (Desawarnana, 1365): tribute is not a failure (R1 b). Ends c. 1513, when Tomé Pires found Lambri under the king of Achin, the only ruler of the coast (Suma Oriental, 1512–1515); idwiki dates its union into Aceh Darussalam to 1513. ' + T_A[0] + 'Marco Polo (1292), within the first half.',
            'note_zh': 'S3-G02-B8（S141）：苏门答腊北端之王国（Lamri、Lambri；汉文作兰无里、南巫里、南浡里），13世纪起以班达亚齐以东之兰雷为中心，同一海岸上亚齐之前身。依R4（标准v1.42）收录并逐一检验（R1 b）：其王臣服大汗见于马可·波罗（1292年），随郑和船队入明朝贡见于《明史》卷325（1409年，据中文维基），其后诸君见于有纪年之墓碑（1419—1503年）。时段自首条记载至末条记载。名义起始：900年（伊本·胡尔达兹贝之Rami与马苏第所记Ramin诸王；1025年坦焦尔碑记Ilamuridesam；1292年以前无君主或遣使之记载）。南浡里13世纪纳贡于三佛齐（《诸蕃志》），14世纪纳贡于满者伯夷（《爪哇史颂》，1365年）：纳贡非不合（R1 b）。约止于1513年：托梅·皮雷斯见南巫里已归亚齐之王，为该海岸唯一之君（《东方志》，1512—1515年）；印尼文维基将其并入亚齐达鲁萨兰定于1513年。' + T_A[1] + '马可·波罗（1292年），在前半期。'}],
    phases=LAM_PH, src='enwiki;zhwiki', reason='S3-G02-B8 (S141): S128 C052 tested, Lamuri added (R4, R1 b)')

ARU_PH = [P(1282, 1411, 'Haru under the Yuan and Majapahit', '元与满者伯夷时期之哑鲁',
            'From the first record of Haru (1282, when Kublai Khan demanded its submission; tribute sent in 1295): a Malay-ruled port of the east coast of North Sumatra near the Karo highlands, attacked by a Majapahit fleet (1339) and listed among Majapahit\'s claimed lands (1365), until Sultan Husain\'s embassy to the Ming (1411).',
            '自哑鲁首见记载（1282年忽必烈令其臣服；1295年入贡）起：北苏门答腊东岸近卡罗高地、由马来化统治者治理之港国，1339年遭满者伯夷舰队攻击，1365年列为满者伯夷之属地，至苏丹忽先遣使入明（1411年）止。'),
          P(1411, 1539, 'Sultans of Aru', '哑鲁诸苏丹',
            'From Sultan Husain\'s embassy to the Ming (1411): a Muslim maritime power with Orang Laut fleets that controlled the northern Strait of Malacca and rivalled Pasai and Malacca (Malay Annals), visited by Zheng He (1412, 1430) and described by Pires (c. 1513), until Aceh took its port of Kota Rentang (1539).',
            '自苏丹忽先遣使入明（1411年）起：拥有海人船队之穆斯林海上强国，控制马六甲海峡北部，与巴赛、马六甲争衡（《马来纪年》），郑和两度来访（1412、1430年），皮雷斯有所记述（约1513年），至亚齐攻取其港哥打伦当（1539年）止。'),
          P(1539, 1564, 'Between Aceh and Johor', '亚齐与柔佛之间',
            'From the Acehnese capture of Kota Rentang (1539): the court moved inland to Deli Tua, and the widowed queen allied with Johor, which retook Aru (1540), until Aceh\'s conquest of 1564 put an Acehnese prince over it.',
            '自亚齐攻取哥打伦当（1539年）起：王廷内迁至德里土亚，寡居之女王与柔佛结盟，柔佛于1540年夺回哑鲁，至1564年亚齐征服而以亚齐王子治之止。')]
ARU = newp('aru', fields={'name_en': 'Kingdom of Aru', 'name_zh': '哑鲁国', 'enwiki': 'Aru kingdom'},
    spans=[{'start': 1282, 'end': 1564, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;zhwiki;idwiki',
            'note_en': 'S3-G02-B8 (S141): the kingdom of Haru on the east coast of North Sumatra (near Medan; its capital at Kota Rentang, Hamparan Perak, then Deli Tua), with a Karo-descended population under Malay court culture. ' + R1N[0] + 'its dependants on the strait (Orang Laut, the slave market of Arcat) and its embassies show its own external action; included from its first record, the Yuan demand of 1282 and its tribute of 1295, with Ming embassies in 1411 (King Sultan Husain, 速鲁唐忽先), 1421, 1423 and 1425 (zhwiki "哑鲁", after the Ming shi). The Majapahit expedition of 1339 and the Desawarnana\'s claim (1365) are read as tribute. Ends in 1564, when Aceh conquered Aru and set the prince Abdullah, a son of Alauddin al-Kahar, over it (idwiki list, after Pinto and the Hikayat Aceh), an overlord\'s choice of the ruler (V1). Nominal end: 1613 (Iskandar Muda\'s final conquest of Aru; the Acehnese governor Gocah Pahlawan was granted its lands in 1632, the origin of Deli). ' + T_A[0] + 'the Yuan shi (1282, 1295), within the first half.',
            'note_zh': 'S3-G02-B8（S141）：北苏门答腊东岸之哑鲁王国（近棉兰；都哥打伦当（哈姆帕兰佩拉克），后迁德里土亚），居民为卡罗人后裔，宫廷为马来文化。' + R1N[1] + '其在海峡之属民（海人、阿尔卡特奴隶市场）及遣使显示其自主对外行动；自首条记载起算，即1282年元朝之诏与1295年之入贡，明朝贡使见于1411年（国王速鲁唐忽先）、1421、1423与1425年（中文维基“哑鲁”，据《明史》）。1339年满者伯夷之远征与《爪哇史颂》之宣称（1365年）读作纳贡。止于1564年：亚齐征服哑鲁，以阿劳丁·卡哈尔之子阿卜杜拉王子治之（印尼文维基名录，据平托与《亚齐纪》），属宗主择立君主（V1）。名义终止：1613年（伊斯坎达尔·穆达最终征服哑鲁；1632年亚齐将领戈恰·帕赫拉万受封其地，即日里之始）。' + T_A[1] + '《元史》（1282、1295年），在前半期。'}],
    phases=ARU_PH, src='enwiki;zhwiki;idwiki', reason='S3-G02-B8 (S141): S128 C053 tested, Aru added (R1 b)')

# ------------------------------------------------------------------ 3. names
NAMES = [(PAS, 'alternative', 'Samudera', '苏门答剌', '', '', 'Ming name of the kingdom (Yingya shenglan; also Xuwendala), from which the island takes its name', '明代之国名（《瀛涯胜览》；亦作须文达那），全岛因以得名'),
         (PAS, 'alternative', 'Pacem', '巴赛（葡萄牙拼法）', '', '', 'Portuguese name', '葡萄牙人所用之名'),
         (ACE, 'alternative', 'Aceh Darussalam', '亚齐达鲁萨兰', '', '', 'The official name (Kerajaan Aceh Darussalam)', '正式国名'),
         (ACE, 'alternative', 'Achin', '亚齐（英文旧拼）', '', '', 'Older English spelling (Dutch Atjeh)', '英文旧拼（荷兰文作Atjeh）'),
         (PAG, 'alternative', 'Minangkabau', '米南加保', '', '', 'The kingdom of the Minangkabau highlands, as European sources called it', '欧洲文献对米南加保高地王国之称'),
         (PAG, 'historiographic', 'Malayapura', '末罗瑜补罗', '1347', '1375', 'Adityawarman\'s name for his kingdom in the Amoghapasa inscription (1347)', '阿迭多跋摩于不空羂索像铭文（1347年）中对其国之称'),
         (PAL, 'alternative', 'Sultanate of Palembang Darussalam', '巨港达鲁萨兰苏丹国', '1659', str(PAL_E), 'The official name of the sultanate proclaimed in 1659', '1659年所宣布苏丹国之正式国名'),
         (SIA, 'alternative', 'Siak', '锡亚', '', '', 'Short name', '简称'),
         (ARU, 'alternative', 'Haru', '阿鲁', '', '', 'Name in the Yuan and Ming records and the Javanese texts', '元明记载与爪哇文献中之名'),
         (LAM, 'alternative', 'Lambri', '南巫里', '', '', 'Name in Marco Polo and the Malay Annals (enwiki title)', '马可·波罗与《马来纪年》中之名（英文维基标题）')]
if A2:
    NAMES.append((PAL, 'historiographic', 'Kingdom of Palembang', '巨港王国', str(PAL_S), '1659', 'The kingdom before the sultanate (idwiki "Kerajaan Palembang")', '苏丹国以前之王国（印尼文维基“巨港王国”）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
for r in [x for x in d.t['polity_names'] if x['polity_id'] == SIA and x['name_en'] == 'Johor under Raja Kecil']:
    d.t['polity_names'].remove(r)
    d._note('delete_row', SIA, 'polity_names: Johor under Raja Kecil 1718–1722 (Raja Kecil\'s reign at Riau belongs to Johor, S133 D2 a; Siak counted from 1723)', W)
    d._touch('polity_names')

# ------------------------------------------------------------------ 4. spans of the existing polities
d.set_span(PAS, 1, start=1267, end=1521, start_precision='circa', certainty='probable', source='enwiki;zhwiki;britannica_islam_id;cliopatria', drop_phases=True,
    note_en='S3-G02-B8 (S141): the first Muslim kingdom of the archipelago, at Samudera and Pasai on the north coast of Sumatra (near Lhokseumawe), the port of the pepper and gold trade between the Bay of Bengal and China. Counted from c. 1267, the traditional accession of Meurah Silu (Sultan Malikussaleh), a historical founder whose tomb is dated 1297 (Britannica; v1.16 keeps a traditional start on a historical founder). It sent envoys to the Yuan (1282, zhwiki) and was visited by Marco Polo (1292), Ibn Battuta (1345) and Zheng He; Majapahit attacked it in the mid-14th century and claimed it (1365), read as tribute. Cliopatria counts it 1272–1520. Ends in 1521, when the Portuguese occupied Pasai, built a fort and kept a client claimant on the throne (T2); Aceh took the port in 1524. Nominal end: 1524 (Ali Mughayat Syah of Aceh annexed Pasai after the Portuguese garrison left). ' + T_A[0] + 'the Yuan embassy of 1282 (Yuan shi, via zhwiki) and the royal tombstone of 1297, within the first half.',
    note_zh='S3-G02-B8（S141）：群岛首个穆斯林王国，在苏门答腊北岸之苏木都剌与巴赛（近司马威），孟加拉湾与中国间胡椒与黄金贸易之港。自约1267年起算，即传统所记默拉·西卢（马利库萨利赫苏丹）即位之年，其为有墓碑（1297年）之历史人物（大英百科；v1.16对历史人物之传统起始予以保留）。曾遣使入元（1282年，中文维基），马可·波罗（1292年）、伊本·白图泰（1345年）与郑和先后至其地；14世纪中叶满者伯夷来攻并列为属地（1365年），读作纳贡。Cliopatria计为1272—1520年。止于1521年：葡萄牙人占领巴赛，筑堡并扶立附从之王位争夺者（T2）；亚齐于1524年取其港。名义终止：1524年（葡萄牙守军撤离后亚齐之阿里·穆哈亚特·沙并吞巴赛）。' + T_A[1] + '1282年遣使入元（《元史》，据中文维基）与1297年之王陵墓碑，在前半期。')

ACE_END_EN = ('Ends on 20 January 1903 (S141 D1 a), when Sultan Muhammad Daud Syah surrendered to the Dutch (Britannica: 1903, exiled 1905): after the Dutch took the kraton of Kutaraja (31 January 1874) and declared Aceh annexed, the Acehnese proclaimed a new sultan, who kept his court in the interior (Keumala, Pidie) while the Dutch held only fortified lines round the capital for most of the war; the rulers of the ports nominally submitted to avoid a blockade. Nominal end: 1907 (the sultan exiled from Aceh; no successor was named, and guerrilla resistance went on to about 1912). '
              if A1 else
              'Ends in 1874 (S141 D1 b), when the Dutch took the kraton of Kutaraja (31 January 1874) and declared Aceh annexed; Mahmud Syah II died in the hills and the sultan proclaimed by the Acehnese (1875) led the resistance from the interior (recorded i3). Nominal end: 1903 (Sultan Muhammad Daud Syah surrendered on 20 January 1903; Britannica: exiled 1905). ')
ACE_END_ZH = ('止于1903年1月20日（S141 D1 a）：穆罕默德·达乌德·沙苏丹向荷兰投降（大英百科：1903年，1905年流放）；荷兰于1874年1月31日攻取哥打拉贾王宫并宣布兼并亚齐后，亚齐人拥立新苏丹，其廷设于内地（彼迪之克马拉），战争大部时期荷兰仅守首都周围之堡垒线；诸港统治者名义上归附以免封锁。名义终止：1907年（苏丹被逐出亚齐；未立继承人，游击抵抗延续至约1912年）。'
              if A1 else
              '止于1874年（S141 D1 b）：荷兰攻取哥打拉贾王宫（1874年1月31日）并宣布兼并亚齐；马哈茂德·沙二世卒于山中，亚齐人所立之苏丹（1875年）自内地领导抵抗（记为i3）。名义终止：1903年（穆罕默德·达乌德·沙苏丹于1903年1月20日投降；大英百科：1905年流放）。')
d.set_span(ACE, 1, start=1496, end=ACE_E, start_precision='circa', certainty='probable', source='enwiki;idwiki;britannica_aceh;cliopatria', drop_phases=True,
    note_en='S3-G02-B8 (S141): the sultanate of Aceh Darussalam at the northern tip of Sumatra, built on the lands of Lamuri, the leading power of the Strait of Malacca in the late 16th and early 17th centuries and the "porch of Mecca". Counted from c. 1496, the traditional foundation by Ali Mughayat Syah (idwiki; the Hikayat Aceh dates his coronation to 8 September 1507), a historical founder (v1.16); enwiki dates his reign from c. 1514 and Cliopatria counts Aceh from 1516. He conquered Pedir, Daya and Pasai (1524). The VOC\'s and the British contracts (the Anglo-Acehnese treaty of 1819 excluding other Europeans, abrogated by the Treaty of London of 1824) left Aceh its own wars and succession (' + R7V[0] + '). ' + ACE_END_EN + T_A[0] + 'Tomé Pires\'s Suma Oriental (1512–1515), within the first half.',
    note_zh='S3-G02-B8（S141）：苏门答腊北端之亚齐达鲁萨兰苏丹国，建于南浡里故地，16世纪末至17世纪初为马六甲海峡之首强，号“麦加之廊”。自约1496年起算，即传统所记阿里·穆哈亚特·沙立国之年（印尼文维基；《亚齐纪》记其加冕于1507年9月8日），其为历史人物（v1.16）；英文维基作约1514年起在位，Cliopatria自1516年计亚齐。其征服彼迪、达亚与巴赛（1524年）。荷兰东印度公司与英国之约（1819年英亚条约排斥其他欧洲人，1824年伦敦条约废之）仍许亚齐自主战和与继承（' + R7V[1] + '）。' + ACE_END_ZH + T_A[1] + '托梅·皮雷斯《东方志》（1512—1515年），在前半期。')

d.set_span(PAG, 1, start=1347, end=1821, certainty='disputed', source='enwiki;idwiki', drop_phases=True,
    note_en='S3-G02-B8 (S141): the kingdom of the Minangkabau highlands, ruled from Pagaruyung and Suruaso by the Raja Alam with the Raja Adat at Buo and the Raja Ibadat at Sumpur Kudus (the rajo tigo selo). Counted from 1347, when Adityawarman proclaimed himself Maharajadhiraja of Malayapura (the Amoghapasa inscription), succeeding the Melayu kingdom of Dharmasraya; he sent envoys to the Ming six times (1371–1377). Between his last inscription (1375) and Tomé Pires (1513–1515) there is no contemporary record; the tambo\'s rulers are undated, and the kingdom is counted as continuous because the same highland royal centre and its three kings are found when the record resumes (certainty disputed). Aceh\'s governors held the west coast in the early 17th century; the VOC expelled them (1663–1666), and the kingdom dealt with the VOC at Padang and the British at Bengkulu as a free inland power. The Padri war destroyed the court: the palace was burnt (1804) and most of the royal family was killed (1815). Ends on 10 February 1821, when Sultan Tunggul Alam Bagagarsyah and nineteen adat leaders signed at Padang an agreement that the Dutch took as the cession of Pagaruyung (R7); his authority as Raja was not recognised and he was made Regent of Tanah Datar. Nominal end: 1833 (Bagagarsyah arrested and exiled to Batavia; the office of the Raja Alam lapsed). No independent source could be read; certainty disputed. ' + T_A[0] + 'the Amoghapasa inscription of Adityawarman (1347), within the first half.',
    note_zh='S3-G02-B8（S141）：米南加保高地之王国，由“世界之王”（Raja Alam）据帕加鲁永与苏鲁阿索统治，另有布奥之“习俗之王”与松普尔库杜斯之“宗教之王”（三王共坐）。自1347年起算：阿迭多跋摩自称末罗瑜补罗之王中王（不空羂索像铭文），承达摩娑罗耶之末罗瑜王国；其六度遣使入明（1371—1377年）。自其最后铭文（1375年）至托梅·皮雷斯（1513—1515年）无同时代记载；传说（tambo）中诸王无年代，因记载重现时仍见同一高地王城及其三王，故视为延续（确定性为disputed）。17世纪初亚齐总督据西海岸；荷兰东印度公司逐之（1663—1666年），王国作为自主之内陆强国与巴东之公司及明古鲁之英国人交往。巴德利战争毁其王廷：王宫被焚（1804年），王族大部被杀（1815年）。止于1821年2月10日：苏丹通古尔·阿兰·巴加加尔沙与十九位习俗首领于巴东签约，荷兰视之为割让帕加鲁永（R7）；其王位未获承认，被任为塔纳达塔尔摄政。名义终止：1833年（巴加加尔沙被捕并流放巴达维亚；世界之王之位遂废）。未能读到独立资料；确定性为disputed。' + T_A[1] + '阿迭多跋摩之不空羂索像铭文（1347年），在前半期。')

d.set_span(JAM, 1, start=1615, end=1833, certainty='probable', source='enwiki;idwiki;locherscholten2003;cliopatria', drop_phases=True,
    note_en='S3-G02-B8 (S141): the Malay sultanate of the Batang Hari basin, with a Javanised court, rich on pepper in the 17th century; its sultan and crown prince (Pangeran Ratu) were elected by the four noble families. Counted from 1615, when Pangeran Kedah took the title Sultan Abdul Kahar and the English and Dutch companies opened their posts, the first ruler attested in contemporary records; the kings from Datuk Paduko Berhalo are known only from tradition (v1.16). Traditional (nominal) start: 1460 (Datuk Paduko Berhalo and Putri Selaras Pinang Masak, in the tradition). Jambi accepted Mataram\'s overlordship (1642–1663), fought Johor (1666–1679) and was split between Lower and Upper Jambi after the VOC deposed Sultan Ingalaga (1688) until 1708; the VOC\'s choice was a prince of the house (investiture), and its pepper contracts (from 1643) left Jambi its own wars and succession (' + R7V[0] + '). Ends in 1833 (R7): after Sultan Facharudin advanced on Palembang, a Dutch expedition forced him to capitulate; by the contracts of 1833 and 1834 he ceded the fort of Muara Kompeh and the import and export duties, kept internal self-government, and the Dutch read the contract as the cession of his sovereignty (Locher-Scholten). Nominal end: 1904 (Sultan Taha, deposed by the Dutch in 1858 but de facto ruler of Upper Jambi, was killed; the residency of Jambi was formed in 1906). ' + T_A[0] + 'the English and Dutch company records of 1615–1616, within the first half.',
    note_zh='S3-G02-B8（S141）：巴当哈里河流域之马来苏丹国，宫廷深受爪哇文化影响，17世纪以胡椒致富；其苏丹与王储（Pangeran Ratu）由四大贵族家族推选。自1615年起算：克达亲王称苏丹阿卜杜勒·卡哈尔，英荷二公司设商馆，为首位见于同时代记载之君；自达图·帕杜科·贝尔哈洛以下诸王仅见传说（v1.16）。传统（名义）起始：1460年（传说中之达图·帕杜科·贝尔哈洛与布特丽·塞拉拉斯·槟榔·马萨克）。占碑接受马打兰宗主权（1642—1663年），与柔佛交战（1666—1679年），公司废英加拉加苏丹（1688年）后分为下占碑与上占碑至1708年；公司所择为王室之王子（属册封），其胡椒约（1643年起）仍许占碑自主战和与继承（' + R7V[1] + '）。止于1833年（R7）：苏丹法赫鲁丁进逼巨港后，荷兰远征迫其投降；依1833与1834年之约，割让穆阿拉孔佩堡及进出口税权，仍保内政自治，荷兰视之为割让主权（洛赫尔－肖尔滕）。名义终止：1904年（1858年为荷兰所废而仍为上占碑实际统治者之塔哈苏丹被杀；1906年设占碑州）。' + T_A[1] + '1615—1616年英荷公司之记载，在前半期。')

PAL_START_EN = ('Counted from c. 1547 (S141 D2 a), when nobles of Demak under Pangeran Sedo ing Lautan settled at Palembang during the troubles after Trenggana\'s death and founded the kraton of Kuto Gawang; the sultanate proclaimed in 1659 by Susuhunan Abdurrahman, brother of the previous ruler, continued the same house and seat with a new title (v1.19). Nominal start: 1659 (the sultanate proclaimed by Susuhunan Abdurrahman). Before 1547 Palembang was governed by a patih appointed from Java (Pires). The overlordship of the Javanese courts (Demak, Pajang; Mataram from 1641) is read as tribute: Palembang made its own contracts with the VOC (from 1642) and fought it alone (1659). '
                if A2 else
                'Counted from 1659 (S141 D2 b), when Susuhunan Abdurrahman, brother of the previous ruler Pangeran Sedo ing Rajek, proclaimed the sultanate after the VOC burnt Kuto Gawang and broke with Mataram\'s overlordship; the kingdom of the same house from c. 1547 is recorded as a dependency of the Javanese courts (i5_v3). ')
PAL_START_ZH = ('自约1547年起算（S141 D2 a）：特伦加纳卒后之乱中，淡目贵族在塞多·英·劳坦亲王率领下定居巨港，建库托加旺王城；1659年前王之弟苏苏胡南·阿卜杜勒拉赫曼所宣布之苏丹国延续同一王室与王都，仅换称号（v1.19）。名义起始：1659年（苏苏胡南·阿卜杜勒拉赫曼宣布苏丹国）。1547年以前巨港由爪哇所派之帕蒂治理（皮雷斯）。爪哇诸廷（淡目、巴章；1641年起马打兰）之宗主权读作纳贡：巨港自与荷兰东印度公司订约（1642年起），并独力与之交战（1659年）。'
                if A2 else
                '自1659年起算（S141 D2 b）：荷兰东印度公司焚毁库托加旺后，前王塞多·英·拉杰克亲王之弟苏苏胡南·阿卜杜勒拉赫曼宣布苏丹国并脱离马打兰宗主；约1547年起之同一王室之王国记为爪哇诸廷之附庸（i5_v3）。')
PAL_END_EN = ('Ends in 1821 (S141 D3 a): the second Dutch expedition under de Kock took Palembang (June 1821) and exiled Mahmud Badaruddin II; the Dutch installed Prabu Anom (Ahmad Najamuddin IV), a choice of the overlord (V1), and set up a bureaucracy under a commissioner above the sultan (T2). Nominal end: 1823 (the sultanate abolished on 7 October 1823; Prabu Anom exiled to Banda in 1825). '
              if A3 else
              'Ends on 7 October 1823 (S141 D3 b), when the Dutch abolished the sultanate after the conquest of 1821. Nominal end: 1825 (Prabu Anom arrested after his flight and exiled to Banda; Britannica: the sultan did not surrender until 1825). ')
PAL_END_ZH = ('止于1821年（S141 D3 a）：德科克所率荷兰第二次远征攻取巨港（1821年6月），流放马哈茂德·巴达鲁丁二世；荷兰立普拉布·阿诺姆（艾哈迈德·纳贾穆丁四世），属宗主择立君主（V1），并设专员主持之官僚机构凌驾苏丹之上（T2）。名义终止：1823年（1823年10月7日废苏丹国；1825年普拉布·阿诺姆被流放班达）。'
              if A3 else
              '止于1823年10月7日（S141 D3 b）：1821年征服后荷兰废除苏丹国。名义终止：1825年（普拉布·阿诺姆出逃后被捕，流放班达；大英百科：苏丹至1825年始降）。')
d.set_span(PAL, 1, start=PAL_S, end=PAL_E, start_precision='circa' if A2 else '', certainty='probable', source='enwiki;idwiki;britannica_palembang;cliopatria', drop_phases=True,
    note_en='S3-G02-B8 (S141): the Malay kingdom and sultanate of the Musi basin, with a Javanised court at Palembang, overlord of Bangka and its tin from the 18th century. ' + PAL_START_EN + 'The VOC\'s pepper and tin contracts left Palembang its own wars and succession (' + R7V[0] + '). The British took Palembang and Bangka (1812) and set Ahmad Najamuddin II, a brother of the sultan, on the throne; the Dutch restored Mahmud Badaruddin II under a contract (1818), and he drove them out (1819) and repulsed their first expedition (Britannica: intermittently under British suzerainty, 1811–14 and 1818–21); the backing of a prince of the house is read as investiture. ' + PAL_END_EN + T_A[0] + 'Tomé Pires (c. 1513) and the VOC\'s records of Palembang from 1601, within the first half.',
    note_zh='S3-G02-B8（S141）：穆西河流域之马来王国与苏丹国，宫廷在巨港，深受爪哇文化影响，18世纪起为邦加岛及其锡矿之宗主。' + PAL_START_ZH + '荷兰东印度公司之胡椒与锡约仍许巨港自主战和与继承（' + R7V[1] + '）。英国取巨港与邦加（1812年），立苏丹之弟艾哈迈德·纳贾穆丁二世；荷兰依约复立马哈茂德·巴达鲁丁二世（1818年），其逐荷兰人（1819年）并击退其第一次远征（大英百科：1811—14与1818—21年间时受英国宗主）；支持王室一王子读作册封。' + PAL_END_ZH + T_A[1] + '托梅·皮雷斯（约1513年）与1601年起荷兰东印度公司有关巨港之记载，在前半期。')

d.set_span(SIA, 1, start=1723, end=1858, certainty='probable', source='enwiki;idwiki;asril_siak;bl_siak1858', drop_phases=True,
    note_en='S3-G02-B8 (S141): the Malay sultanate of the Siak river in east Sumatra, overlord at its height of the east coast from Rokan to Tamiang and of parts of the peninsula. Counted from 1723, when Raja Kecil, expelled from Riau by the Bugis (1722), founded a kingdom at Buantan on the Siak and was crowned Sultan Abdul Jalil Rahmat Syah (idwiki; Asril, after the Tuhfat al-Nafis and the Syair Perang Siak); his reign at Riau (1718–1722) belongs to Johor (S133 D2 a), so the span formerly counted from 1718 now starts in 1723. The VOC backed Raja Alam (1761), a son of Raja Kecil (investiture); the alliance of 1782 and the treaties with the British (1818) and the Dutch (1822) left Siak its own wars and succession (' + R7V[0] + '). Ends in February 1858 (R7), when Sultan Ismail, facing internal strife, signed the Treaty of Siak recognising Dutch sovereignty over Siak and its dependencies as far as Tamiang (British Library catalogue; enwiki). Nominal end: 1946 (Syarif Kasim II joined his kingdom to the Republic of Indonesia). ' + T_A[0] + 'the VOC\'s correspondence with Raja Kecil from Malacca (1720s), within the first half.',
    note_zh='S3-G02-B8（S141）：苏门答腊东部锡亚河之马来苏丹国，极盛时为自罗干至丹绒之东岸及半岛部分地区之宗主。自1723年起算：拉惹基吉被武吉斯人逐出廖内（1722年）后，于锡亚河畔之布安坦立国，即位为苏丹阿卜杜勒·贾利勒·拉赫马特·沙（印尼文维基；阿斯里尔，据《珍贵礼物》与《锡亚战争诗》）；其在廖内之统治（1718—1722年）属柔佛（S133 D2 a），故本时段原自1718年起算，今改自1723年。公司扶立拉惹基吉之子拉惹阿兰（1761年，属册封）；1782年之同盟及与英国（1818年）、荷兰（1822年）之约仍许锡亚自主战和与继承（' + R7V[1] + '）。止于1858年2月（R7）：苏丹伊斯迈尔因内乱签锡亚条约，承认荷兰对锡亚及其至丹绒之属地之主权（大英图书馆目录；英文维基）。名义终止：1946年（谢里夫·卡西姆二世将其国并入印度尼西亚共和国）。' + T_A[1] + '1720年代马六甲荷兰东印度公司与拉惹基吉之往来文书，在前半期。')
if any(x['event_id'] == 'E01258' and x['polity_id'] == SIA for x in d.t['event_polities']):
    d.unlink_event('E01258', SIA, reason='Raja Kecil\'s conquest of Johor (1718) falls before Siak\'s new start (1723); it stays with Johor (V33)', source=W)

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for key, pid in NEW.items():
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
rp(PAS, [P(1267, 1326, 'Malikussaleh and Muhammad Malik az-Zahir', '马利库萨利赫与穆罕默德·马利克·查希尔',
           'From the traditional accession of Malikussaleh (c. 1267): the conversion of the court to Islam, the embassy to the Yuan (1282), Marco Polo\'s visit (1292), the founder\'s tomb (1297) and his son\'s gold dirhams, until the accession of Ahmad Malik az-Zahir (1326).',
           '自传统所记马利库萨利赫即位（约1267年）起：宫廷皈依伊斯兰教，遣使入元（1282年），马可·波罗来访（1292年），创立者之墓碑（1297年）及其子所铸金第纳尔，至艾哈迈德·马利克·查希尔即位（1326年）止。'),
         P(1326, 1406, 'Ibn Battuta to Zainal Abidin', '伊本·白图泰至再纳·阿比丁',
           'From the accession of Ahmad Malik az-Zahir (1326): Ibn Battuta\'s visit (1345), the Shafi\'i court and its junks to China, the Majapahit attack of the mid-14th century and the Minye Tujoh inscription (1380), until the accession of Sultanah Nahrasiyah (1406).',
           '自艾哈迈德·马利克·查希尔即位（1326年）起：伊本·白图泰来访（1345年），沙斐仪派宫廷及其赴华之船，14世纪中叶满者伯夷来攻，敏耶都卓碑（1380年），至苏丹娜娜赫拉西亚即位（1406年）止。'),
         P(1406, 1474, 'Nahrasiyah and the Ming embassies', '娜赫拉西亚与明朝贡使',
           'From the accession of Sultanah Nahrasiyah (1406): Zheng He\'s fleets at Samudera and its embassies to the Ming, the pepper trade and the rise of Malacca, until the accession of Muhammad Syah II after a disputed succession (1474).',
           '自苏丹娜娜赫拉西亚即位（1406年）起：郑和船队驻泊苏门答剌及其入明朝贡，胡椒贸易，马六甲之兴起，至继承之争后穆罕默德·沙二世即位（1474年）止。'),
         P(1474, 1521, 'Muhammad Syah II to the Portuguese', '穆罕默德·沙二世至葡萄牙人',
           'From the accession of Muhammad Syah II (1474): a trade lost to Malacca, rapid successions and contested thrones, Portuguese intervention after the fall of Malacca (1511), until the Portuguese occupation of Pasai (1521).',
           '自穆罕默德·沙二世即位（1474年）起：贸易为马六甲所夺，君位更迭频仍且屡起争夺，马六甲陷落（1511年）后葡萄牙人介入，至葡萄牙人占领巴赛（1521年）止。')], src='enwiki;zhwiki')
ACE_PH = [P(1496, 1537, 'Ali Mughayat Syah and Salahuddin', '阿里·穆哈亚特·沙与萨拉赫丁',
            'From the traditional foundation by Ali Mughayat Syah (c. 1496): the union of the lands of Lamuri, the conquest of Daya, Pedir and Pasai (1524), war with the Portuguese and the first attacks on Aru, until the accession of Alauddin al-Kahar (c. 1537).',
            '自传统所记阿里·穆哈亚特·沙立国（约1496年）起：合并南浡里故地，征服达亚、彼迪与巴赛（1524年），与葡萄牙人交战并始攻哑鲁，至阿劳丁·卡哈尔即位（约1537年）止。'),
          P(1537, 1589, 'Alauddin al-Kahar and his successors', '阿劳丁·卡哈尔及其后继者',
            'From the accession of Alauddin al-Kahar (c. 1537): the alliance with the Ottomans and their gunners (1560s), the conquest of Aru (1564), attacks on Malacca and Johor, then rapid depositions under the orangkaya (1579–1589), until the accession of Alauddin Ri\'ayat Syah Sayyid al-Mukammal (1589).',
            '自阿劳丁·卡哈尔即位（约1537年）起：与奥斯曼及其炮手结盟（1560年代），征服哑鲁（1564年），攻马六甲与柔佛，继而奥朗卡亚屡废君主（1579—1589年），至阿劳丁·里亚亚特·沙·赛义德·穆卡马尔即位（1589年）止。'),
          P(1589, 1641, 'Al-Mukammal and Iskandar Muda', '穆卡马尔与伊斯坎达尔·穆达',
            'From the accession of al-Mukammal (1589): the first Dutch and English ships (1599, 1602), Iskandar Muda\'s centralising rule, the Adat Meukuta Alam, the conquest of Pahang, Kedah and the coasts of Sumatra, the defeat before Malacca (1629) and Iskandar Thani\'s reign, until the accession of Sultanah Safiatuddin (1641).',
            '自穆卡马尔即位（1589年）起：荷兰与英国船只初至（1599、1602年），伊斯坎达尔·穆达之集权统治，《王冠习俗法》，征服彭亨、吉打与苏门答腊沿岸，马六甲城下之败（1629年），伊斯坎达尔·萨尼在位，至苏丹娜萨菲亚图丁即位（1641年）止。'),
          P(1641, 1699, 'The sultanahs', '女苏丹时期',
            'From the accession of Sultanah Safiatuddin (1641): four queens ruling with the orangkaya, the loss of the west coast to the VOC (1663–1666) and of the peninsular dependencies, the ports and uleebalang growing autonomous, until the accession of Badr ul-Alam Syarif Hasyim (1699).',
            '自苏丹娜萨菲亚图丁即位（1641年）起：四位女王与奥朗卡亚共治，西海岸为荷兰东印度公司所夺（1663—1666年），半岛属地丧失，诸港与乌勒巴朗渐自主，至巴德鲁尔·阿兰·谢里夫·哈希姆即位（1699年）止。'),
          P(1699, 1823, 'Arab and Bugis dynasties', '阿拉伯与武吉斯王朝',
            'From the accession of Badr ul-Alam Syarif Hasyim (1699): short Arab reigns, the Bugis dynasty from 1727, civil wars and rival sultans, the pepper boom of the west coast, Jauhar al-Alam\'s struggle with Saiful Alam and the British treaty of 1819, until the accession of Muhammad Da\'ud Syah I (1823).',
            '自巴德鲁尔·阿兰·谢里夫·哈希姆即位（1699年）起：阿拉伯裔诸君短祚，1727年起武吉斯王朝，内战与对立苏丹，西海岸胡椒之兴，焦哈尔·阿兰与赛夫·阿兰之争及1819年英国之约，至穆罕默德·达乌德·沙一世即位（1823年）止。'),
          P(1823, 1874, 'Tuanku Ibrahim and the pepper rajas', '端姑易卜拉欣与胡椒诸王',
            'From the accession of Muhammad Da\'ud Syah I (1823): Aceh producing over half the world\'s pepper, Tuanku Ibrahim restoring the sultan\'s authority over the pepper rajas and pushing south, the Anglo-Dutch Treaty of Sumatra (1871) and the Aceh War (1873), '
            + ('until the fall of the kraton of Kutaraja (1874).' if A1 else 'until the fall of the kraton of Kutaraja, which ends the polity (1874).'),
            '自穆罕默德·达乌德·沙一世即位（1823年）起：亚齐所产胡椒逾世界之半，端姑易卜拉欣恢复苏丹对胡椒诸王之权威并南进，英荷苏门答腊条约（1871年）与亚齐战争（1873年），'
            + ('至哥打拉贾王宫陷落（1874年）止。' if A1 else '至哥打拉贾王宫陷落（1874年）止，政权终于此。'))]
if A1:
    ACE_PH.append(P(1874, 1903, 'The Aceh War in the interior', '内地之亚齐战争',
            'From the fall of the kraton of Kutaraja (1874): the sultan proclaimed by the Acehnese (1875) at Keumala in the interior, the uleebalang and ulama leading the war against the Dutch lines, van Heutsz\'s campaigns (from 1898) and the Short Declaration, until the sultan\'s surrender (1903).',
            '自哥打拉贾王宫陷落（1874年）起：亚齐人所立之苏丹（1875年）居内地之克马拉，乌勒巴朗与乌理玛领导对荷兰防线之战，范赫茨之战役（1898年起）与《简短声明》，至苏丹投降（1903年）止。'))
rp(ACE, ACE_PH, src='enwiki;idwiki;britannica_aceh')
rp(PAG, [P(1347, 1375, 'Adityawarman', '阿迭多跋摩',
           'From Adityawarman\'s proclamation as Maharajadhiraja of Malayapura (1347): Tantric Buddhist kingship, Sanskrit and Old Malay inscriptions, irrigation works at Suruaso, control of the highland gold and six embassies to the Ming (1371–1377), until his death (1375).',
           '自阿迭多跋摩自称末罗瑜补罗之王中王（1347年）起：密教王权，梵文与古马来文铭文，苏鲁阿索之水利，掌握高地黄金，六度遣使入明（1371—1377年），至其卒（1375年）止。'),
         P(1375, 1500, 'Ananggawarman to the three kings', '阿南加跋摩至三王',
           'From the accession of Ananggawarman (1375): the royal centre moved to Pagaruyung in Tanah Datar, the tambo\'s undated rulers and the emergence of the three kings (rajo tigo selo), until the conversion of the Raja Alam to Islam (c. 1500).',
           '自阿南加跋摩即位（1375年）起：王城迁至塔纳达塔尔之帕加鲁永，传说中无年代之诸王与三王制之形成，至世界之王皈依伊斯兰教（约1500年）止。'),
         P(1500, 1666, 'The Islamic kingdom', '伊斯兰王国',
           'Long phase: no dated turning point survives between the conversion and 1666. From the conversion of the Raja Alam to Islam (c. 1500; Pires): the gold of the highlands exported through the east-coast rivers, the rantau ports lost to Malacca and Aceh, Aceh\'s governors on the west coast, until the VOC drove Aceh from the west coast (1666).',
           '长阶段：自改宗至1666年无有年代可考之转折。自世界之王皈依伊斯兰教（约1500年；皮雷斯）起：高地黄金经东岸诸河输出，域外诸港为马六甲与亚齐所夺，亚齐总督据西海岸，至荷兰东印度公司逐亚齐出西海岸（1666年）止。'),
         P(1666, 1803, 'Ahmadsyah to Muningsyah', '艾哈迈德沙至穆宁沙',
           'From the VOC\'s expulsion of Aceh from the west coast (1666): the Raja Alam\'s letters to the Company at Padang (Ahmadsyah, Indermasyah), Raja Kecil\'s claims from Pagaruyung, the division of power between Suruaso and Sungai Tarab (Marsden), until the outbreak of the Padri war (1803).',
           '自荷兰东印度公司逐亚齐出西海岸（1666年）起：世界之王与巴东之公司通信（艾哈迈德沙、因德尔马沙），拉惹基吉自称出自帕加鲁永，苏鲁阿索与双溪塔拉布分权（马斯登），至巴德利战争爆发（1803年）止。'),
         P(1803, 1821, 'The Padri war', '巴德利战争',
           'From the outbreak of the Padri war (1803): the palace burnt (1804), Sultan Arifin Muningsyah\'s flight to Lubuk Jambi, the killing of most of the royal family on Tuanku Lintau\'s orders (1815) and Raffles\'s visit (1818), until the agreement with the Dutch at Padang (10 February 1821).',
           '自巴德利战争爆发（1803年）起：王宫被焚（1804年），苏丹阿里芬·穆宁沙逃往卢布克占碑，图安库·林道下令杀王族大部（1815年），莱佛士来访（1818年），至于巴东与荷兰订约（1821年2月10日）止。')], src='enwiki;idwiki')
rp(JAM, [P(1615, 1642, 'Abdul Kahar and the pepper trade', '阿卜杜勒·卡哈尔与胡椒贸易',
           'From the accession of Sultan Abdul Kahar and the English and Dutch posts (1615): the second port of Sumatra after Aceh (1616), pepper grown far up the Batang Hari, Tungkal seized from Johor, until Jambi accepted Mataram\'s overlordship (1642).',
           '自苏丹阿卜杜勒·卡哈尔即位及英荷商馆设立（1615年）起：为仅次于亚齐之苏门答腊第二大港（1616年），胡椒种至巴当哈里河上游，自柔佛夺取东卡尔，至占碑接受马打兰宗主权（1642年）止。'),
         P(1642, 1663, 'Under Mataram\'s overlordship', '马打兰宗主时期',
           'From Jambi\'s submission to Mataram (1642): Pangeran Ratu\'s court in the Javanese manner, the VOC\'s pepper contract, the marriage alliance with Johor (1659), until Jambi broke with Mataram (1663).',
           '自占碑臣服马打兰（1642年）起：王储之宫廷效爪哇之制，荷兰东印度公司之胡椒约，与柔佛之联姻（1659年），至占碑脱离马打兰（1663年）止。'),
         P(1663, 1688, 'The Johor–Jambi war', '柔佛—占碑战争',
           'From Jambi\'s break with Mataram (1663): the war with Johor (1666–1679), the sack of Batu Sawar (1673), the Makassarese refugees and Johor\'s victory (1679), until the VOC deposed Sultan Ingalaga (1688).',
           '自占碑脱离马打兰（1663年）起：与柔佛之战（1666—1679年），攻破巴株沙越（1673年），望加锡流亡者，柔佛之胜（1679年），至荷兰东印度公司废英加拉加苏丹（1688年）止。'),
         P(1688, 1708, 'Lower and Upper Jambi', '下占碑与上占碑',
           'From the VOC\'s deposition of Sultan Ingalaga (1688): Lower Jambi at Tanah Pilih under Kiai Gede with the Company\'s support and Upper Jambi under Pangeran Pringgabaya with the highlanders and Pagaruyung, until their reunion (1708).',
           '自荷兰东印度公司废英加拉加苏丹（1688年）起：下占碑在塔纳皮利由公司所支持之基艾·格德治理，上占碑由普林加巴亚亲王与高地人及帕加鲁永支持治理，至二者复合（1708年）止。'),
         P(1708, 1833, 'Reunited Jambi', '复合之占碑',
           'From the reunion under Pangeran Pringgabaya (1708): a declining downstream trade, the Company\'s post attacked (1768) and abandoned (1770), Minangkabau gold-seekers in the highlands, until Facharudin\'s capitulation to the Dutch (1833).',
           '自普林加巴亚亲王复合占碑（1708年）起：下游贸易衰落，公司商馆遭攻击（1768年）而撤离（1770年），米南加保采金者入高地，至法赫鲁丁向荷兰投降（1833年）止。')], src='enwiki;idwiki;locherscholten2003')
PAL_PH = []
if A2:
    PAL_PH += [P(1547, 1588, 'Kuto Gawang and the Demak nobles', '库托加旺与淡目贵族',
                 'From the settlement of the Demak nobles under Pangeran Sedo ing Lautan at Palembang (c. 1547): the fortified kraton of Kuto Gawang on the Musi and the rule of Kiai Gedeng Sura and his successors under the nominal overlordship of the Javanese courts, until the accession of Pangeran Madi Angsoka (1588).',
                 '自淡目贵族在塞多·英·劳坦亲王率领下定居巨港（约1547年）起：穆西河畔有防御之库托加旺王城，基艾·格登·苏拉及其后继者在爪哇诸廷名义宗主下统治，至马迪·安索卡亲王即位（1588年）止。'),
               P(1588, 1659, 'Madi Angsoka to Sedo ing Rajek', '马迪·安索卡至塞多·英·拉杰克',
                 'From the accession of Pangeran Madi Angsoka (1588): the Dutch raid (1596), relations with the VOC from 1601 and its first contract (1642), submission to Mataram (1641), until the VOC burnt Kuto Gawang and Abdurrahman proclaimed the sultanate (1659).',
                 '自马迪·安索卡亲王即位（1588年）起：荷兰来袭（1596年），1601年起与荷兰东印度公司往来，首份之约（1642年），臣服马打兰（1641年），至公司焚毁库托加旺而阿卜杜勒拉赫曼宣布苏丹国（1659年）止。')]
PAL_PH += [P(1659, 1724, 'Susuhunan Abdurrahman and his sons', '苏苏胡南·阿卜杜勒拉赫曼及其诸子',
             ('From the VOC\'s sack of Kuto Gawang and the proclamation of the sultanate (1659)' if A2 else 'From the proclamation of the sultanate after the VOC\'s sack of Kuto Gawang (1659)')
             + ': the court at Beringin Janggut, independence from Mataram, wars with Jambi, until the accession of Mahmud Badaruddin I (1724).',
             ('自荷兰东印度公司攻破库托加旺及苏丹国之宣布（1659年）起' if A2 else '自荷兰东印度公司攻破库托加旺后宣布苏丹国（1659年）起')
             + '：王廷迁至贝林金·章古特，脱离马打兰，与占碑交战，至马哈茂德·巴达鲁丁一世即位（1724年）止。'),
           P(1724, 1803, 'Mahmud Badaruddin I to Bahauddin', '马哈茂德·巴达鲁丁一世至巴哈乌丁',
             'From the accession of Mahmud Badaruddin I (1724): the tin of Bangka exploited under the sultan\'s monopoly, the kraton of Kuto Tengkuruk and the Great Mosque, the scholar al-Palimbani, and Kuto Besak completed (1797), until the accession of Mahmud Badaruddin II (1803).',
             '自马哈茂德·巴达鲁丁一世即位（1724年）起：邦加锡矿由苏丹专营开采，库托登库鲁克王城与大清真寺，学者巴林班尼，库托贝萨完工（1797年），至马哈茂德·巴达鲁丁二世即位（1803年）止。'),
           P(1803, PAL_E, 'Mahmud Badaruddin II', '马哈茂德·巴达鲁丁二世',
             'From the accession of Mahmud Badaruddin II (1803): the attack on the Dutch post (1811), the British expedition and the cession of Bangka (1812), rival sultans backed by the British and the Dutch, the defeat of the first Dutch expedition (1819), '
             + ('until the Dutch conquest (1821).' if A3 else 'the Dutch conquest (1821), until the abolition of the sultanate (1823).'),
             '自马哈茂德·巴达鲁丁二世即位（1803年）起：袭击荷兰商馆（1811年），英国远征与割让邦加（1812年），英荷各自支持之对立苏丹，击退荷兰第一次远征（1819年），'
             + ('至荷兰征服（1821年）止。' if A3 else '荷兰征服（1821年），至苏丹国被废（1823年）止。'))]
rp(PAL, PAL_PH, src='enwiki;idwiki;britannica_palembang')
rp(SIA, [P(1723, 1761, 'Raja Kecil and Raja Buwang', '拉惹基吉与拉惹布旺',
           'From Raja Kecil\'s foundation of the kingdom at Buantan (1723): his wars with the Bugis of Riau (1724–1728) and campaigns on the peninsula (1740–1745), the move to Mempura, the Guntung war against the VOC (1752–1760), until the VOC-backed accession of Raja Alam (1761).',
           '自拉惹基吉于布安坦立国（1723年）起：与廖内武吉斯人交战（1724—1728年），征战半岛（1740—1745年），迁都门普拉，抗荷兰东印度公司之关丹战争（1752—1760年），至公司扶立拉惹阿兰（1761年）止。'),
         P(1761, 1784, 'Raja Alam to Yahya', '拉惹阿兰至叶海亚',
           'From the accession of Raja Alam with the VOC\'s backing (1761): the court at Senapelan, where Muhammad Ali founded Pekanbaru, Raja Ismail\'s sea raids and his return to the throne (1779), the alliance with the VOC (1782), until Sayyid Ali took the throne (1784).',
           '自拉惹阿兰得公司支持即位（1761年）起：王廷居塞纳佩兰，穆罕默德·阿里于此建北干巴鲁，拉惹伊斯迈尔之海上袭掠及其复位（1779年），与公司结盟（1782年），至赛义德·阿里夺取王位（1784年）止。'),
         P(1784, 1827, 'Sayyid Ali and Sayyid Ibrahim', '赛义德·阿里与赛义德·易卜拉欣',
           'From the accession of Sayyid Ali, the first sultan of the Ba\'alawi house (1784): Siak at its widest with twelve dependencies on the east coast, the treaties with the British (1818) and the Dutch (1822) and the Treaty of London (1824), until the accession of Sayyid Ismail (1827).',
           '自巴阿拉维家族首位苏丹赛义德·阿里即位（1784年）起：锡亚疆域最广，东岸有十二属地，与英国（1818年）、荷兰（1822年）订约及伦敦条约（1824年），至赛义德·伊斯迈尔即位（1827年）止。'),
         P(1827, 1858, 'Sayyid Ismail', '赛义德·伊斯迈尔',
           'From the accession of Sayyid Ismail (1827): the capital moved to Siak Sri Indrapura, the east-coast dependencies breaking away (Deli, 1814 onwards), the British treaty of 1840 and internal strife, until the Treaty of Siak (1858).',
           '自赛义德·伊斯迈尔即位（1827年）起：迁都锡亚斯里因德拉普拉，东岸属地渐脱离（日里，1814年后），1840年英国之约及内乱，至锡亚条约（1858年）止。')], src='enwiki;idwiki;asril_siak')

# ------------------------------------------------------------------ 6. events (§4a)
B8 = [PAS, ACE, PAG, JAM, PAL, SIA, LAM, ARU]
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid))
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid:
            continue
        if pid in B8:
            if not any(not (e < int(x['start']) or s > int(x['end'])) for x in d.spans(pid)):
                continue
            if mark and not _ok_mark(pid, mark, s, e):
                mark = ''
        out.append((pid, role, mark))
    if not any(p in B8 for p, _, _ in out):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EV = {}
# Samudera Pasai
EV['pas1282'] = ev('Samudera embassy to the Yuan', '苏木都剌遣使于元', 'evt.treaty', 1282, 1282, [(PAS, 'party', ''), (YUAN, 'party', '')],
   'Samudera (Sumudula) sent envoys to the Yuan court in 1282, after Kublai Khan\'s missions to the southern seas (zhwiki "苏木都剌国", after the Yuan shi). Named by its content.',
   '苏木都剌于1282年遣使入元，时忽必烈遣使南海诸国（中文维基“苏木都剌国”，据《元史》）。按内容命名。', src='zhwiki', certainty='probable')
EV['pas_maj'] = ev('Majapahit attack on Samudera Pasai', '满者伯夷攻苏木都剌', 'evt.invasion', 1350, 1350, [(PAS, 'affected', ''), (MAJ, 'party', '')],
   'Majapahit attacked and looted Pasai in the mid-14th century (enwiki; zhwiki: Samudera submitted to Majapahit in the mid-14th century); the Desawarnana (1365) lists Samudra among Majapahit\'s lands, read as tribute (R1 b). Named by its content.',
   '14世纪中叶满者伯夷攻掠巴赛（英文维基；中文维基：14世纪中期苏木都剌臣服于满者伯夷）；《爪哇史颂》（1365年）列苏木都剌为满者伯夷属地，读作纳贡（R1 b）。按内容命名。', src='enwiki;zhwiki', start_precision='circa', certainty='probable')
EV['pas1521'] = ev('Portuguese occupation of Pasai', '葡萄牙占领巴赛', 'evt.invasion', 1521, 1521, [(PAS, 'affected', 'end'), (POR, 'party', '')],
   'Ten years after taking Malacca the Portuguese occupied Pasai (1521), built a fort and supported a claimant to its throne; the garrison held out against Aceh until 1524 (enwiki "Samudera Pasai Sultanate", "Acehnese–Portuguese conflicts"). Named by its content.',
   '葡萄牙人取马六甲十年后占领巴赛（1521年），筑堡并扶持一王位争夺者；守军抵御亚齐至1524年（英文维基“苏木都剌巴赛苏丹国”“亚齐—葡萄牙冲突”）。按内容命名。', certainty='certain')
EV['ace1524'] = ev('Acehnese conquest of Pasai', '亚齐征服巴赛', 'evt.invasion', 1523, 1524, [(ACE, 'party', ''), (POR, 'party', '')],
   'Ali Mughayat Syah invaded Pasai, the Portuguese ally (1523), took its capital and besieged the Portuguese fort until the garrison left (1524); Pasai was annexed to Aceh (enwiki "Acehnese–Portuguese conflicts"; idwiki "Kesultanan Aceh"). Named by its content.',
   '阿里·穆哈亚特·沙攻葡萄牙之盟邦巴赛（1523年），取其都城并围葡萄牙堡，至守军撤离（1524年）；巴赛并入亚齐（英文维基“亚齐—葡萄牙冲突”；印尼文维基“亚齐苏丹国”）。按内容命名。', src='enwiki;idwiki', certainty='certain')
# Aceh
EV['ace_ott'] = ev('Ottoman expedition to Aceh', '奥斯曼远征亚齐', 'evt.war', 1565, 1569, [(ACE, 'party', ''), (OTT, 'party', ''), (POR, 'affected', '')],
   'Alauddin al-Kahar sought Ottoman help against the Portuguese; Suleiman the Magnificent and Selim II sent gunners, guns and a fleet under Kurtoğlu Hızır Reis, and Aceh attacked Malacca with Ottoman aid (1568) (enwiki "Aceh Sultanate", "Ottoman expedition to Aceh"). The enwiki name.',
   '阿劳丁·卡哈尔求援于奥斯曼以抗葡萄牙；苏莱曼大帝与塞利姆二世遣炮手、火炮及库尔特奥卢·希兹尔·雷斯之舰队，亚齐得奥斯曼之助攻马六甲（1568年）（英文维基“亚齐苏丹国”“奥斯曼远征亚齐”）。英文维基名称。', certainty='probable')
EV['ace_aru'] = ev('Acehnese conquest of Aru', '亚齐征服哑鲁', 'evt.invasion', 1564, 1564, [(ACE, 'party', ''), (ARU, 'affected', 'end')],
   'In the year of its sack of Johor Lama, Aceh conquered Aru, defeated the queen allied with Johor and put the prince Abdullah, a son of Alauddin al-Kahar, over it (idwiki "Kerajaan Haru", after Pinto and the Hikayat Aceh; enwiki "Aru kingdom"). Named by its content.',
   '亚齐攻破旧柔佛之年征服哑鲁，败与柔佛结盟之女王，以阿劳丁·卡哈尔之子阿卜杜拉王子治之（印尼文维基“哑鲁王国”，据平托与《亚齐纪》；英文维基“哑鲁王国”）。按内容命名。', src='idwiki;enwiki', certainty='probable')
EV['ace1629'] = ev('Acehnese siege of Malacca (1629)', '亚齐围马六甲（1629年）', 'evt.siege', 1629, 1629, [(ACE, 'party', ''), (POR, 'party', ''), (JOH, 'party', '')],
   'Iskandar Muda\'s great fleet besieged Portuguese Malacca; the Portuguese and Johor destroyed his ships and, by Portuguese accounts, 19,000 men; Aceh took Kedah in the same year (enwiki "Aceh Sultanate"; idwiki: 500 warships and 60,000 men). Named by its content.',
   '伊斯坎达尔·穆达之大舰队围葡属马六甲；葡萄牙与柔佛毁其船只，据葡方记载歼一万九千人；亚齐同年取吉打（英文维基“亚齐苏丹国”；印尼文维基：战船五百、兵六万）。按内容命名。', src='enwiki;idwiki', certainty='certain')
EV['ace1819'] = ev('Anglo-Acehnese treaty of 1819', '1819年英亚条约', 'evt.treaty', 1819, 1819, [(ACE, 'party', ''), (UK, 'party', '')],
   'Raffles\'s treaty with Jauhar al-Alam (1819) restored him against Saiful Alam and bound Aceh to admit no other Europeans or Americans to reside; it was abrogated by the Anglo-Dutch Treaty of 1824. An alliance that left Aceh its own wars and succession (R7 as read in S139 and S140). Named by its content.',
   '莱佛士与焦哈尔·阿兰之约（1819年）助其复位以抗赛夫·阿兰，并约亚齐不许其他欧美人居留；1824年英荷条约废之。仍许亚齐自主战和与继承之同盟（依S139与S140对R7之读法）。按内容命名。', src='enwiki', certainty='probable')
EV['ace1871'] = ev('Anglo-Dutch Treaty of Sumatra', '英荷苏门答腊条约', 'evt.treaty', 1871, 1871, [(ACE, 'affected', ''), (UK, 'party', ''), (NL, 'party', '')],
   'Britain gave up its guarantee of Aceh\'s independence and allowed the Dutch a free hand throughout Sumatra in exchange for concessions on the Gold Coast and equal trading rights in northern Aceh; the treaty was tantamount to a declaration of war on Aceh (enwiki "Aceh Sultanate"; Britannica "Acehnese War": 1871). Named by its content.',
   '英国放弃对亚齐独立之保证，许荷兰于苏门答腊全岛自由行动，以换取黄金海岸之让与及在北亚齐之平等贸易权；此约无异于对亚齐宣战（英文维基“亚齐苏丹国”；大英百科“亚齐战争”：1871年）。按内容命名。', src='enwiki;britannica_aceh', certainty='certain')
EV['ace_war'] = ev('Aceh War', '亚齐战争', 'evt.war', 1873, 1904, [(ACE, 'affected', ''), (NL, 'party', '')],
   'The Netherlands declared war on Aceh on 26 March 1873; the second expedition took the kraton (January 1874) and Aceh was declared annexed, but resistance under the sultan, the uleebalang and the ulama went on; van Heutsz\'s campaigns forced the Short Declaration on the local rulers and the sultan surrendered (1903); guerrilla war continued to about 1912 (enwiki "Aceh War"; Britannica: 1873–1904). The enwiki name.',
   '荷兰于1873年3月26日对亚齐宣战；第二次远征攻取王宫（1874年1月）并宣布兼并亚齐，然苏丹、乌勒巴朗与乌理玛之抵抗不绝；范赫茨之战役迫地方统治者签《简短声明》，苏丹投降（1903年）；游击战延续至约1912年（英文维基“亚齐战争”；大英百科：1873—1904年）。英文维基名称。', src='enwiki;britannica_aceh', start_month='3', start_day='26', certainty='certain')
EV['ace1874'] = ev('Fall of the kraton of Kutaraja', '哥打拉贾王宫陷落', 'evt.siege', 1874, 1874, [(ACE, 'affected', 'phase' if A1 else 'end'), (NL, 'party', '')],
   'The second Dutch expedition under van Swieten took the sultan\'s palace on 31 January 1874; Mahmud Syah II withdrew to the hills and died of cholera, and the Dutch declared Aceh annexed ' + ('(a phase of Aceh under S141 D1 a).' if A1 else '(the end of Aceh under S141 D1 b).') + ' (enwiki "Aceh Sultanate"; Britannica "Acehnese War"). Named by its content.',
   '荷兰范斯维滕所率第二次远征于1874年1月31日攻取苏丹王宫；马哈茂德·沙二世退入山中，死于霍乱，荷兰宣布兼并亚齐' + ('（依S141 D1 a为亚齐之一阶段）。' if A1 else '（依S141 D1 b亚齐终于此）。') + '（英文维基“亚齐苏丹国”；大英百科“亚齐战争”）。按内容命名。', src='enwiki;britannica_aceh', start_month='1', start_day='31', certainty='certain')
if A1:
    EV['ace1903'] = ev('Surrender of Sultan Muhammad Daud Syah', '穆罕默德·达乌德·沙苏丹投降', 'evt.annexation', 1903, 1903, [(ACE, 'affected', 'end'), (NL, 'party', '')],
       'Threatened with the exile of his family, the last reigning sultan surrendered to the Dutch at Kutaraja on 20 January 1903 (enwiki "Alauddin Muhammad Daud Syah II": reign to 10 January 1903; Britannica: surrendered 1903, exiled 1905). Named by its content.',
       '末代苏丹在家族将被流放之威胁下，于1903年1月20日在哥打拉贾向荷兰投降（英文维基“阿劳丁·穆罕默德·达乌德·沙二世”：在位至1903年1月10日；大英百科：1903年投降，1905年流放）。按内容命名。', src='enwiki;britannica_aceh', start_month='1', certainty='certain')
# Pagaruyung
EV['pag_ming'] = ev('Adityawarman\'s embassies to the Ming', '阿迭多跋摩遣使入明', 'evt.treaty', 1371, 1377, [(PAG, 'party', ''), (MING, 'party', '')],
   'Adityawarman sent envoys to China six times between 1371 and 1377; the embassy of 1377 from "San-fo-ts\'i" asking recognition is linked to Ananggawarman\'s consecration as yuvaraja (enwiki "Pagaruyung kingdom"). Named by its content.',
   '阿迭多跋摩于1371至1377年间六度遣使入华；1377年“三佛齐”使者求封，与阿南加跋摩受封为太子之仪相关（英文维基“帕加鲁永王国”）。按内容命名。', certainty='probable')
EV['pag1500'] = ev('Conversion of the Raja Alam of Minangkabau to Islam', '米南加保世界之王皈依伊斯兰教', 'evt.conversion', 1500, 1500, [(PAG, 'party', 'phase')],
   'The Suma Oriental (1513–1515) records that of the three Minangkabau kings only one had become a Muslim, fifteen years earlier; the tambo names the first Muslim king Sultan Alif (enwiki "Pagaruyung kingdom"; idwiki "Raja Pagaruyung"). Named by its content.',
   '《东方志》（1513—1515年）记米南加保三王中唯一人已于十五年前成为穆斯林；传说称首位穆斯林之王为苏丹阿利夫（英文维基“帕加鲁永王国”；印尼文维基“帕加鲁永诸王”）。按内容命名。', src='enwiki;idwiki', start_precision='circa', certainty='probable')
EV['pag1666'] = ev('VOC expulsion of Aceh from the west coast of Sumatra', '荷兰东印度公司逐亚齐出苏门答腊西海岸', 'evt.war', 1663, 1666, [(PAG, 'affected', 'phase'), (ACE, 'affected', ''), (VOC, 'party', '')],
   'After the Minangkabau of the west coast rose against Aceh\'s governors (c. 1665) and the VOC set up its post at Padang (1663; the Painan contract), the Company drove Aceh from the west coast (1666); its regent wrote to Sultan Ahmadsyah of Minangkabau (9 October 1668) (enwiki "Pagaruyung kingdom"). Named by its content.',
   '西海岸米南加保人起而反抗亚齐总督（约1665年），荷兰东印度公司于巴东设馆（1663年；派南约）后，公司逐亚齐出西海岸（1666年）；其巴东长官致函米南加保苏丹艾哈迈德沙（1668年10月9日）（英文维基“帕加鲁永王国”）。按内容命名。', certainty='probable')
EV['pag_padri'] = ev('Padri War', '巴德利战争', 'evt.war', 1803, 1838, [(PAG, 'affected', 'phase'), (NL, 'party', '')],
   'The war between the Padri reformists and the adat party in the Minangkabau highlands: the Pagaruyung palace was burnt (1804), most of the royal family was killed (1815), the Dutch intervened after the agreement of 1821 and took the last Padri stronghold, Bonjol (1837–1838) (enwiki "Pagaruyung kingdom", "Padri War"). The enwiki name.',
   '米南加保高地巴德利改革派与习俗派之战：帕加鲁永王宫被焚（1804年），王族大部被杀（1815年），荷兰于1821年订约后介入，攻取巴德利最后据点朋佐尔（1837—1838年）（英文维基“帕加鲁永王国”“巴德利战争”）。英文维基名称。', certainty='certain')
EV['pag1821'] = ev('Pagaruyung agreement with the Dutch (1821)', '帕加鲁永与荷兰之约（1821年）', 'evt.treaty', 1821, 1821, [(PAG, 'party', 'end'), (NL, 'party', '')],
   'On 10 February 1821 Sultan Tunggul Alam Bagagarsyah, a nephew of Sultan Arifin Muningsyah, and nineteen adat leaders signed at Padang an agreement with the Dutch to cooperate against the Padri; though he was not considered entitled to treat for the kingdom, the Dutch took it as the submission of Pagaruyung and made him Regent of Tanah Datar (enwiki "Pagaruyung kingdom"; idwiki "Raja Pagaruyung"). Named by its content.',
   '1821年2月10日，苏丹阿里芬·穆宁沙之侄苏丹通古尔·阿兰·巴加加尔沙与十九位习俗首领于巴东与荷兰订约，协力对抗巴德利派；虽其被认为无权代王国立约，荷兰仍视之为帕加鲁永之归顺，任其为塔纳达塔尔摄政（英文维基“帕加鲁永王国”；印尼文维基“帕加鲁永诸王”）。按内容命名。', src='enwiki;idwiki', start_month='2', start_day='10', certainty='certain')
# Jambi
EV['jam1642'] = ev('Jambi\'s submission to Mataram', '占碑臣服马打兰', 'evt.treaty', 1642, 1642, [(JAM, 'party', 'phase'), (MAT, 'party', '')],
   'After Palembang submitted to a Mataram fleet of 300 ships (1641), Pangeran Ratu of Jambi, dependent on Javanese rice and drawn to Javanese culture, accepted Mataram\'s overlordship (1642) (enwiki "Jambi Sultanate"). Named by its content.',
   '巨港臣服于马打兰三百艘战船之舰队（1641年）后，依赖爪哇稻米且慕爪哇文化之占碑王储接受马打兰宗主权（1642年）（英文维基“占碑苏丹国”）。按内容命名。', certainty='probable')
EV['jam1663'] = ev('Jambi\'s break with Mataram', '占碑脱离马打兰', 'evt.independence', 1663, 1664, [(JAM, 'party', 'phase'), (MAT, 'affected', '')],
   'Encouraged by Raja Ibrahim of Johor, who had married the sultan\'s daughter (1659), Jambi broke away from Mataram\'s overlordship in 1663/64 (enwiki "Jambi Sultanate"). Named by its content.',
   '受娶苏丹之女（1659年）之柔佛拉惹易卜拉欣鼓励，占碑于1663/64年脱离马打兰宗主（英文维基“占碑苏丹国”）。按内容命名。', certainty='probable')
EV['jam_joh'] = ev('Johor–Jambi war', '柔佛—占碑战争', 'evt.war', 1666, 1679, [(JAM, 'party', ''), (JOH, 'party', '')],
   'A war fought mostly by attacks on shipping: Jambi sacked Johor\'s capital Batu Sawar (4 April 1673) and took the Bendahara; Johor\'s Laksamana recovered, and in May 1679 Johor\'s fleet of 300 ships, helped by Makassarese who deserted Jambi, forced Jambi to pay reparations (enwiki "Jambi Sultanate"). Named by its content.',
   '以袭击商船为主之战：占碑攻破柔佛都城巴株沙越（1673年4月4日）并俘宰相；柔佛海军都督收复，1679年5月柔佛三百艘战船之舰队得叛离占碑之望加锡人之助，迫占碑赔偿（英文维基“占碑苏丹国”）。按内容命名。', certainty='probable')
EV['jam1688'] = ev('Deposition of Sultan Ingalaga', '英加拉加苏丹被废', 'evt.succession', 1688, 1688, [(JAM, 'affected', 'phase'), (VOC, 'party', '')],
   'The VOC arrested and deposed Sultan Ingalaga (1688); Jambi split into Lower Jambi at Tanah Pilih under Kiai Gede, a prince of the house supported by the Company (investiture), and Upper Jambi under Pangeran Pringgabaya, supported by the highlanders and Pagaruyung (enwiki "Jambi Sultanate"). Named by its content.',
   '荷兰东印度公司拘禁并废黜英加拉加苏丹（1688年）；占碑分裂为塔纳皮利之下占碑，由公司所支持之王室王子基艾·格德治理（属册封），及由高地人与帕加鲁永所支持之普林加巴亚亲王治理之上占碑（英文维基“占碑苏丹国”）。按内容命名。', certainty='probable')
EV['jam1708'] = ev('Reunion of Jambi', '占碑复合', 'evt.unification', 1708, 1708, [(JAM, 'party', 'phase')],
   'By an arrangement of 1708 Kiai Gede gave up his authority and ceded his position to Pangeran Pringgabaya, reuniting Lower and Upper Jambi (enwiki "Jambi Sultanate"). Named by its content.',
   '依1708年之安排，基艾·格德交出权力，让位于普林加巴亚亲王，下占碑与上占碑复合（英文维基“占碑苏丹国”）。按内容命名。', certainty='probable')
EV['jam1833'] = ev('Dutch expedition to Jambi (1833)', '荷兰远征占碑（1833年）', 'evt.invasion', 1833, 1834, [(JAM, 'affected', 'end'), (NL, 'party', '')],
   'After Sultan Facharudin advanced on Palembang and forced a meeting with the Dutch Resident (1833), Governor-General van den Bosch sent an expedition; Facharudin capitulated and by the contracts of 1833 and 1834 ceded the fort of Muara Kompeh and the import and export duties for an annuity, keeping internal self-government (Locher-Scholten; enwiki "Jambi Sultanate"). Named by its content.',
   '苏丹法赫鲁丁进逼巨港并强与荷兰驻扎官会面（1833年）后，总督范登博斯遣兵远征；法赫鲁丁投降，依1833与1834年之约割让穆阿拉孔佩堡及进出口税权以换年金，仍保内政自治（洛赫尔－肖尔滕；英文维基“占碑苏丹国”）。按内容命名。', src='locherscholten2003;enwiki', certainty='certain')
# Palembang
if A2:
    EV['pal1641'] = ev('Palembang\'s submission to Mataram', '巨港臣服马打兰', 'evt.treaty', 1641, 1641, [(PAL, 'party', ''), (MAT, 'party', '')],
       'The ruler of Palembang made submission to Mataram when a fleet of 300 ships appeared before the city (1641) (enwiki "Jambi Sultanate"); read as tribute (S141 D2 a). Named by its content.',
       '马打兰三百艘战船之舰队兵临城下，巨港之君臣服马打兰（1641年）（英文维基“占碑苏丹国”）；读作纳贡（S141 D2 a）。按内容命名。', certainty='probable')
EV['pal1659'] = ev('VOC sack of Kuto Gawang', '荷兰东印度公司攻破库托加旺', 'evt.siege', 1659, 1659, [(PAL, 'affected', 'phase' if A2 else 'start'), (VOC, 'party', '')],
   'After Dutch ships were attacked at Palembang (1657), the VOC sent a punitive expedition that burnt the fortified kraton of Kuto Gawang and the city (1659); Susuhunan Abdurrahman moved the court to Beringin Janggut and proclaimed the sultanate (enwiki "Palembang Sultanate", "History of Palembang"; Britannica: a fort built in 1659). Named by its content.',
   '巨港袭击荷兰船只（1657年）后，荷兰东印度公司遣讨伐军焚毁有防御之库托加旺王城及全城（1659年）；苏苏胡南·阿卜杜勒拉赫曼迁廷于贝林金·章古特，宣布苏丹国（英文维基“巨港苏丹国”“巨港史”；大英百科：1659年筑堡）。按内容命名。', src='enwiki;britannica_palembang', certainty='certain')
EV['pal1812'] = ev('British expedition to Palembang (1812)', '英国远征巨港（1812年）', 'evt.invasion', 1812, 1812, [(PAL, 'affected', ''), (UK, 'party', '')],
   'After Mahmud Badaruddin II\'s men massacred the Dutch post (1811), a British force under Gillespie took Palembang (1812), set his brother Ahmad Najamuddin II on the throne and took Bangka and Belitung (enwiki "Palembang Sultanate", "History of Palembang"; Britannica: British suzerainty 1811–14). Named by its content.',
   '马哈茂德·巴达鲁丁二世之部众屠荷兰商馆（1811年）后，吉莱斯皮所率英军取巨港（1812年），立其弟艾哈迈德·纳贾穆丁二世，并取邦加与勿里洞（英文维基“巨港苏丹国”“巨港史”；大英百科：1811—14年英国宗主）。按内容命名。', src='enwiki;britannica_palembang', certainty='probable')
EV['pal_exp'] = ev('Dutch expeditions to Palembang', '荷兰远征巨港', 'evt.war', 1819, 1821, [(PAL, 'affected', 'end' if A3 else ''), (NL, 'party', '')],
   'Mahmud Badaruddin II drove out the Dutch (1819) and repulsed Wolterbeek\'s expedition at the fortified river; de Kock\'s second expedition took Palembang (June 1821), exiled Mahmud Badaruddin II and installed Prabu Anom under a Dutch commissioner (enwiki "Palembang Sultanate"). Named by its content.',
   '马哈茂德·巴达鲁丁二世逐荷兰人（1819年），并于设防之河道击退沃尔特贝克之远征；德科克第二次远征取巨港（1821年6月），流放马哈茂德·巴达鲁丁二世，立普拉布·阿诺姆于荷兰专员之下（英文维基“巨港苏丹国”）。按内容命名。', certainty='certain')
if not A3:
    EV['pal1823'] = ev('Abolition of the Palembang Sultanate', '巨港苏丹国被废', 'evt.annexation', 1823, 1823, [(PAL, 'affected', 'end'), (NL, 'party', '')],
       'The Dutch colonial government abolished the sultanate on 7 October 1823 and demolished Kuto Tengkuruk; Prabu Anom fled and was exiled to Banda (1825) (enwiki "Palembang Sultanate"; Britannica). Named by its content.',
       '荷兰殖民政府于1823年10月7日废除苏丹国，拆毁库托登库鲁克；普拉布·阿诺姆出逃，1825年被流放班达（英文维基“巨港苏丹国”；大英百科）。按内容命名。', src='enwiki;britannica_palembang', start_month='10', start_day='7', certainty='certain')
# Siak
EV['sia_guntung'] = ev('Guntung War', '关丹战争', 'evt.war', 1752, 1760, [(SIA, 'party', ''), (VOC, 'party', '')],
   'Siak fought the VOC over its post on Guntung island at the mouth of the Siak; in 1759 Sultan Muhammad Abdul Jalil\'s men wiped out the Dutch garrison at Pulau Guntung, killing 65 of its 72 men (Tuhfat al-Nafis, via enwiki "Sultanate of Siak Sri Indrapura"). The enwiki name.',
   '锡亚因荷兰东印度公司在锡亚河口关丹岛设馆而与之交战；1759年苏丹穆罕默德·阿卜杜勒·贾利勒之部众尽歼关丹岛荷兰守军，七十二人中杀六十五人（《珍贵礼物》，据英文维基“锡亚斯里因德拉普拉苏丹国”）。英文维基名称。', certainty='probable')
EV['sia1858'] = ev('Treaty of Siak (1858)', '锡亚条约（1858年）', 'evt.treaty', 1858, 1858, [(SIA, 'party', 'end'), (NL, 'party', '')],
   'Facing internal strife, Sultan Ismail sought Dutch protection; by the treaty of February 1858 he recognised the sovereignty of the Netherlands Indies over Siak and its dependencies as far north as Tamiang, and the Dutch undertook to maintain his rights in them (British Library catalogue; enwiki "Sultanate of Siak Sri Indrapura": part of the Dutch East Indies from 1858). Named by its content.',
   '苏丹伊斯迈尔困于内乱而求荷兰保护；依1858年2月之约，承认荷属东印度对锡亚及其北至丹绒之属地之主权，荷兰则保其在属地之权利（大英图书馆目录；英文维基“锡亚斯里因德拉普拉苏丹国”：1858年起属荷属东印度）。按内容命名。', src='bl_siak1858;enwiki', start_month='2', certainty='certain')
# Lamuri and Aru
EV['lam1394'] = ev('Tsunami of 1394 at Lamuri', '1394年南浡里海啸', 'evt.natural_disaster', 1394, 1394, [(LAM, 'affected', '')],
   'Lambri is believed to have been partly destroyed by a tsunami in 1394, recorded in the sediments of the Aceh coast (enwiki "Lambri"). Named by its content.',
   '南巫里据信于1394年部分毁于海啸，亚齐海岸之沉积有其记录（英文维基“南巫里”）。按内容命名。', certainty='disputed')
EV['lam1409'] = ev('Lamuri embassy to the Ming', '南浡里遣使于明', 'evt.treaty', 1409, 1409, [(LAM, 'party', 'phase'), (MING, 'party', '')],
   'In the seventh year of Yongle (1409) the king of Nanboli came to the capital with dozens of his officials on Zheng He\'s ships and presented lakawood; Ma Huan (1416) found its king and its thousand households Muslim (zhwiki "南浡里", after the Ming shi 325). Named by its content.',
   '明永乐七年（1409年）南浡里王率臣下数十人随郑和宝船至京师，进贡降真香；马欢（1416年）见其王与千余户皆奉伊斯兰教（中文维基“南浡里”，据《明史》卷325）。按内容命名。', src='zhwiki', certainty='probable')
EV['lam1513'] = ev('Acehnese absorption of Lamuri', '亚齐并南浡里', 'evt.annexation', 1513, 1513, [(LAM, 'affected', 'end'), (ACE, 'party', '')],
   'By the time of the Suma Oriental (1512–1515) Lambri had come under the king of Achin, the only ruler in the area; idwiki dates the union of Lamri, Pedir, Daya and Pasai into Aceh Darussalam under Ali Mughayat Syah to 1513 (enwiki "Lambri"; idwiki "Lamri"). Named by its content.',
   '至《东方志》（1512—1515年）时南巫里已归亚齐之王，为该地唯一之君；印尼文维基将南浡里、彼迪、达亚与巴赛并入阿里·穆哈亚特·沙之亚齐达鲁萨兰定于1513年（英文维基“南巫里”；印尼文维基“南浡里”）。按内容命名。', src='enwiki;idwiki', start_precision='circa', certainty='probable')
EV['aru1295'] = ev('Haru tribute to the Yuan', '哑鲁入贡于元', 'evt.treaty', 1295, 1295, [(ARU, 'party', ''), (YUAN, 'party', '')],
   'Kublai Khan demanded Haru\'s submission in 1282; Haru sent tribute to the Yuan court in 1295 (enwiki "Aru kingdom", after the Yuan shi). Named by its content.',
   '忽必烈于1282年令哑鲁臣服；哑鲁于1295年遣使入贡元廷（英文维基“哑鲁王国”，据《元史》）。按内容命名。', certainty='probable')
EV['aru1339'] = ev('Majapahit expedition against Haru and Pane', '满者伯夷远征哑鲁与班乃', 'evt.invasion', 1339, 1339, [(ARU, 'affected', ''), (MAJ, 'party', '')],
   'A Majapahit fleet attacked the coastal states of Sumatra in 1339; it failed against Samudera Pasai but gained control of Haru and Pane; the Desawarnana (1365) lists Aru among Majapahit\'s lands, read as tribute (enwiki "Aru kingdom"). Named by its content.',
   '1339年满者伯夷舰队攻苏门答腊沿岸诸国；未能取苏木都剌巴赛，而得控哑鲁与班乃；《爪哇史颂》（1365年）列哑鲁为满者伯夷属地，读作纳贡（英文维基“哑鲁王国”）。按内容命名。', certainty='disputed')
EV['aru1411'] = ev('Aru embassy to the Ming', '哑鲁遣使于明', 'evt.treaty', 1411, 1411, [(ARU, 'party', 'phase'), (MING, 'party', '')],
   'In the ninth year of Yongle (1411) Sultan Husain (速鲁唐忽先), king of Aru, sent the envoy Manlahahasan with the envoys of Calicut to present ivory and camphor; Zheng He visited Aru in 1412 and 1430, and the prince Duan Alasha sent envoys in 1421 (zhwiki "哑鲁", after the Ming shi). Named by its content.',
   '明永乐九年（1411年）哑鲁国王速鲁唐忽先遣使臣满剌哈三随古里使臣进贡象牙、龙脑香；郑和于1412与1430年出使哑鲁，1421年王子段阿剌沙遣使朝贡（中文维基“哑鲁”，据《明史》）。按内容命名。', src='zhwiki', certainty='probable')
EV['aru1539'] = ev('Acehnese capture of Kota Rentang', '亚齐攻取哥打伦当', 'evt.invasion', 1539, 1539, [(ARU, 'affected', 'phase'), (ACE, 'party', '')],
   'Under Acehnese pressure Aru\'s port capital of Kota Rentang fell to Aceh, probably in 1539 (Pinto: Alauddin al-Kahar\'s conquest of Aru), and the court moved inland to Benteng Putri Hijau (Deli Tua); Johor retook Aru for its queen (1540) (enwiki "Aru kingdom"; idwiki "Kerajaan Haru"). Named by its content.',
   '在亚齐压迫下，哑鲁之港都哥打伦当约于1539年陷于亚齐（平托：阿劳丁·卡哈尔征服哑鲁），王廷内迁至绿公主堡（德里土亚）；柔佛为其女王夺回哑鲁（1540年）（英文维基“哑鲁王国”；印尼文维基“哑鲁王国”）。按内容命名。', src='enwiki;idwiki', certainty='probable')

# ------------------------------------------------------------------ 7. RULERS (enwiki lists, idwiki lists, zhwiki; about 45 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.sultan', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    """Add a ruler row inside the polity's spans: clipped to the span it overlaps, skipped when it lies outside."""
    s_i = int(s) if s != '' else None
    e_i = int(e) if e != '' else None
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    hit = [(a, b) for a, b in spans_ if (s_i if s_i is not None else e_i) <= b and (e_i if e_i is not None else s_i) >= a]
    if not hit:
        return None
    a, b = hit[0]
    if e_i is not None and e_i > b:
        nen = (nen + '; ' if nen else '') + f'reigned to {e}; clipped to the span ({b})'
        nzh = (nzh + '；' if nzh else '') + f'在位至{e}年；截至时段终点（{b}年）'
        e, ep = b, ''
    if s_i is not None and s_i < a:
        nen = (nen + '; ' if nen else '') + f'from {s}; clipped to the span ({a})'
        nzh = (nzh + '；' if nzh else '') + f'自{s}年；截自时段起点（{a}年）'
        s, sp = a, ''
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
# --- Samudera Pasai (enwiki list; zhwiki and the Ming records for the 15th century)
PL = ('enwiki "Samudera Pasai Sultanate" (list of rulers)', '英文维基“苏木都剌巴赛苏丹国”（君主列表）')
R('R009975', src='enwiki;britannica_islam_id', start_precision='circa', certainty='probable', alt_name_en='Meurah Silu', alt_name_zh='默拉·西卢',
  note_en=PL[0] + ': 1267–1297; founder, converted to Islam; his tomb at Gampong Beuringin is dated 696 H (1297) (Britannica: a royal tomb of 1297 inscribed in Arabic)', note_zh=PL[1] + '：1267—1297年；创立者，皈依伊斯兰教；其墓在贝林金村，纪年回历696年（1297年）（大英百科：1297年之王陵，碑文全为阿拉伯文）')
R('R009976', certainty='probable', note_en=PL[0] + ': 1297–1326; son of Malikussaleh; issued the first gold dirhams', note_zh=PL[1] + '：1297—1326年；马利库萨利赫之子；始铸金第纳尔')
R('R009977', certainty='probable', note_en=PL[0] + ': 1326–1340; the ruler Ibn Battuta visited (1345) is placed in his reign or his successor\'s; another reckoning gives Malik az-Zahir II c. 1340–1349', note_zh=PL[1] + '：1326—1340年；伊本·白图泰所见（1345年）之君或在其世或在其后继者之世；另一推算作马利克·查希尔二世约1340—1349年')
R('R009978', certainty='disputed', note_en=PL[0] + ': 1340–1355; attacked Karang Baru (Tamiang)', note_zh=PL[1] + '：1340—1355年；攻卡朗巴鲁（丹绒）')
R('R009979', certainty='disputed', note_en=PL[0] + ': 1360–1369', note_zh=PL[1] + '：1360—1369年')
R('R009980', name_en='Malikah Nur Ilah', name_zh='女王努尔·伊拉', start_precision='circa', end_precision='circa', certainty='disputed', alt_name_en='Wabisa', alt_name_zh='瓦比萨',
  note_en=PL[0] + ': 1360/69–1380/89; the queen of the Minye Tujoh inscription (1380)', note_zh=PL[1] + '：1360/69—1380/89年；敏耶都卓碑（1380年）之女王')
R('R009981', certainty='disputed', note_en=PL[0] + ': 1394–1400; Majapahit attacked Pasai in his reign; the Ming knew him as Zaynuabiding (宰奴里阿必丁), killed in war with Nagur', note_zh=PL[1] + '：1394—1400年；其世满者伯夷攻巴赛；明人称宰奴里阿必丁，死于与那孤儿之战')
R('R009982', name_en='Nahrasiyah', name_zh='娜赫拉西亚', certainty='probable', alt_name_en='Sultanah Nahrasiyah', alt_name_zh='苏丹娜娜赫拉西亚',
  note_en=PL[0] + ': 1406–1428; the queen in whose reign Zheng He\'s fleets called at Samudera; her tomb (1428) survives', note_zh=PL[1] + '：1406—1428年；其世郑和船队驻泊苏门答剌；其墓（1428年）尚存')
for rid in ('R009983', 'R009984', 'R009985', 'R009986', 'R009987', 'R009988', 'R009989'):
    R(rid, certainty='disputed', note_en=PL[0] + '; the 15th-century reigns rest on tombstones and the Hikayat Raja Pasai', note_zh=PL[1] + '；15世纪诸君之年代据墓碑与《巴赛诸王传》')
for rid in ('R009990', 'R009991', 'R009992', 'R009993', 'R009994', 'R009995'):
    R(rid, certainty='disputed', note_en=PL[0] + '; a period of rapid and contested successions', note_zh=PL[1] + '；君位更迭频仍且屡起争夺之时期')
R('R009996', certainty='disputed', note_en=PL[0] + ': 1514–1517, the last listed sultan; the Portuguese backed rival claimants until their occupation (1521)', note_zh=PL[1] + '：1514—1517年，名录所列末位苏丹；葡萄牙人扶持诸王位争夺者，至其占领（1521年）')
# --- Aceh (enwiki list; idwiki for the founder)
AL = ('enwiki "Aceh Sultanate" (list of sultans)', '英文维基“亚齐苏丹国”（苏丹列表）')
R('R014776', src='enwiki;idwiki', start_precision='circa', certainty='disputed',
  note_en=AL[0] + ': c. 1514–1530; the founder in the tradition (1496, idwiki), crowned on 8 September 1507 by the Hikayat Aceh; died 1530 (idwiki: 1528)', note_zh=AL[1] + '：约1514—1530年；传统所记之创立者（1496年，印尼文维基），《亚齐纪》记其于1507年9月8日加冕；1530年卒（印尼文维基作1528年）')
R('R014777', end_precision='circa', certainty='probable', note_en=AL[0] + ': 1530–c. 1537/39; son of Ali Mughayat Syah', note_zh=AL[1] + '：1530—约1537/39年；阿里·穆哈亚特·沙之子')
R('R014778', start_precision='circa', certainty='probable', note_en=AL[0] + ': c. 1537/39–1571; allied with the Ottomans', note_zh=AL[1] + '：约1537/39—1571年；与奥斯曼结盟')
for rid in ('R014779', 'R014780', 'R014781', 'R014782', 'R014783', 'R014784', 'R014785', 'R014786'):
    R(rid, certainty='probable', note_en=AL[0], note_zh=AL[1])
R('R014784', alt_name_en='Raja Buyung', alt_name_zh='拉惹布永', certainty='probable', note_en=AL[0] + ': 1585/86–1589', note_zh=AL[1] + '：1585/86—1589年')
R('R014787', certainty='certain', src='enwiki;idwiki', note_en=AL[0] + ': 1607–1636; grandson of al-Mukammal; conquered Pahang (1617) and Kedah (1619), lost his fleet before Malacca (1629)', note_zh=AL[1] + '：1607—1636年；穆卡马尔之孙；征服彭亨（1617年）与吉打（1619年），1629年于马六甲城下丧其舰队')
R('R014788', certainty='probable', note_en=AL[0] + ': 1636–1641; a prince of Pahang, son-in-law of Iskandar Muda', note_zh=AL[1] + '：1636—1641年；彭亨王子，伊斯坎达尔·穆达之婿')
R('R014789', name_en='Safiatuddin Tajul Alam', name_zh='萨菲亚图丁·塔朱勒·阿兰', title_id='title.sultana', certainty='probable', alt_name_en='Safi al-Din Taj al-Alam', alt_name_zh='萨菲丁·塔吉·阿兰',
  note_en=AL[0] + ': 1641–1675; widow of Iskandar Thani, the first of four sultanahs', note_zh=AL[1] + '：1641—1675年；伊斯坎达尔·萨尼之遗孀，四位女苏丹之首')
for rid, en, zh in [('R014790', 'Nurul Alam Naqiatuddin', '努鲁勒·阿兰·纳基亚图丁'), ('R014791', 'Inayat Zakiatuddin', '伊纳亚特·扎基亚图丁'), ('R014792', 'Kamalat Syah', '卡马拉特·沙')]:
    R(rid, name_en=en, name_zh=zh, title_id='title.sultana', certainty='probable', note_en=AL[0] + '; a sultanah', note_zh=AL[1] + '；女苏丹')
for rid in ('R014793', 'R014794', 'R014795', 'R014796', 'R014797', 'R014798', 'R014799', 'R014800', 'R014803'):
    R(rid, certainty='probable', note_en=AL[0], note_zh=AL[1])
R('R014801', role='rival_claimant', certainty='probable', note_en=AL[0] + ': 1764–1765, during Mahmud Syah I\'s reign (listed among the sultans; a rival enthroned while he was driven out)', note_zh=AL[1] + '：1764—1765年，在马哈茂德·沙一世在位期间（列于苏丹名录；其被逐时所立之对立君主）')
R('R014802', role='rival_claimant', certainty='probable', note_en=AL[0] + ': 1773, during Mahmud Syah I\'s reign (a rival)', note_zh=AL[1] + '：1773年，在马哈茂德·沙一世在位期间（对立君主）')
R('R014804', name_en='Alauddin Jauhar ul-Alam Syah', name_zh='阿劳丁·焦哈尔·阿兰·沙', start=1795, end=1815, certainty='probable',
  note_en=AL[0] + ': first reign 1795–1815; the legacy row gave Syarif Saiful Alam Syah for these years', note_zh=AL[1] + '：第一次在位1795—1815年；旧数据此行误作谢里夫·赛夫·阿兰·沙')
R('R014805', name_en='Syarif Saiful Alam Syah', name_zh='谢里夫·赛夫·阿兰·沙', start=1815, end=1819, certainty='probable',
  note_en=AL[0] + ': 1815–1819; son of the Penang merchant Syed Hussain, raised by the rebellious chiefs; removed by Raffles\'s treaty (1819); the legacy row gave Jauhar al-Alam 1815–1823', note_zh=AL[1] + '：1815—1819年；槟城商人赛义德·侯赛因之子，为叛乱首领所立；依莱佛士之约（1819年）被废；旧数据此行误作焦哈尔·阿兰1815—1823年')
R('R014806', name_en='Alauddin Jauhar ul-Alam Syah', name_zh='阿劳丁·焦哈尔·阿兰·沙', start=1819, end=1823, certainty='probable',
  note_en=AL[0] + ': second reign 1819–1823, restored with British help; the legacy row gave Syarif Ibrahim 1823–1838', note_zh=AL[1] + '：第二次在位1819—1823年，得英国之助复位；旧数据此行误作谢里夫·易卜拉欣1823—1838年')
R('R014807', name_en='Alauddin Muhammad Da\'ud Syah I', name_zh='阿劳丁·穆罕默德·达乌德·沙一世', start=1823, end=1838, certainty='probable',
  note_en=AL[0] + ': 1823–1838 (the legacy row gave 1838–1870); his brother Tuanku Ibrahim rose to power in his reign', note_zh=AL[1] + '：1823—1838年（旧数据作1838—1870年）；其弟端姑易卜拉欣于其世掌权')
add(ACE, 'Alauddin Sulaiman Ali Iskandar Syah', '阿劳丁·苏莱曼·阿里·伊斯坎达尔·沙', 1838, 1857,
    nen=AL[0] + ': 1838–1857; his reign was dominated by his uncle Tuanku Ibrahim', nzh=AL[1] + '：1838—1857年；其世由其叔端姑易卜拉欣主政')
add(ACE, 'Alauddin Ibrahim Mansur Syah', '阿劳丁·易卜拉欣·曼苏尔·沙', 1857, 1870, alt_en='Tuanku Ibrahim; Ali Alauddin Mansur Syah', alt_zh='端姑易卜拉欣；阿里·阿劳丁·曼苏尔·沙',
    nen=AL[0] + ': 1857–1870; restored the sultan\'s authority over the pepper rajas and extended Aceh southward', nzh=AL[1] + '：1857—1870年；恢复苏丹对胡椒诸王之权威，向南扩张亚齐')
R('R014808', certainty='certain', src='enwiki;britannica_aceh', note_en=AL[0] + ': 1870–1874; abandoned the capital after the palace fell (31 January 1874) and died of cholera', note_zh=AL[1] + '：1870—1874年；王宫陷落（1874年1月31日）后弃都，死于霍乱')
if A1:
    R('R014809', name_en='Alauddin Muhammad Da\'ud Syah II', name_zh='阿劳丁·穆罕默德·达乌德·沙二世', start=1875, end=1903, certainty='certain', src='enwiki;britannica_aceh',
      note_en=AL[0] + ': proclaimed 4 March 1875 as a child, with Tuanku Hasyim as regent; held his court at Keumala; surrendered on 20 January 1903 (Britannica: 1903), exiled in 1907', note_zh=AL[1] + '：1875年3月4日幼年被拥立，端姑哈希姆为摄政；廷设克马拉；1903年1月20日投降（大英百科：1903年），1907年被流放')
else:
    d.delete_ruler('R014809', reason='after the end of the polity under S141 D1 b (1874): the sultan proclaimed in 1875 led the resistance from the interior (recorded i3)', source=W)
# --- Pagaruyung (enwiki text; idwiki "Raja Pagaruyung")
GL = ('idwiki "Raja Pagaruyung" (list)', '印尼文维基“帕加鲁永诸王”（名录）')
R('R013310', title_id='title.maharajadhiraja', certainty='certain', src='enwiki;idwiki',
  note_en='Proclaimed himself Maharajadhiraja of Malayapura in 1347 (the Amoghapasa inscription); his last inscription is dated 1375; earlier a vassal king (uparaja) of Majapahit', note_zh='1347年自称末罗瑜补罗之王中王（不空羂索像铭文）；最后铭文纪年1375年；此前为满者伯夷之藩王')
add(PAG, 'Ananggawarman', '阿南加跋摩', 1375, 1417, title='title.maharajadhiraja', ep='circa', cert='disputed', src='enwiki;idwiki',
    nen=GL[0] + ': 1375–1417; son of Adityawarman, consecrated yuvaraja in his father\'s lifetime (the Batusangkar inscription); the tambo\'s Sultan Alif is identified with him by some', nzh=GL[1] + '：1375—1417年；阿迭多跋摩之子，其父在世时受封太子（巴图桑卡尔碑）；或以传说中之苏丹阿利夫当之')
add(PAG, 'Wijayawarman', '维阇耶跋摩', 1417, 1440, title='title.raja', sp='circa', ep='circa', cert='disputed', src='idwiki',
    nen=GL[0] + ': 1417–1440 (Yang Dipertuan Maharaja Sakti at Malayapura); not dated by a contemporary record', nzh=GL[1] + '：1417—1440年（于末罗瑜补罗之至尊大王）；无同时代记载定年')
add(PAG, 'Ahmadsyah', '艾哈迈德沙', 1668, 1674, sp='floruit', alt_en='Iskandar Zur-Karnain', alt_zh='伊斯坎达尔·祖勒盖尔奈因', src='enwiki;idwiki',
    nen='The first Raja Alam with the title of sultan in a dated record: the VOC regent Jacob Pits wrote to him on 9 October 1668; died in 1674 by Dutch records', nzh='首位于有年代之记载中称苏丹之世界之王：1668年10月9日荷兰东印度公司长官雅各布·皮茨致函于彼；据荷兰记载卒于1674年')
add(PAG, 'Indermasyah', '因德尔马沙', 1674, 1730, ep='floruit', cert='disputed', src='enwiki;idwiki',
    nen='Son of Ahmadsyah; wrote to the VOC at Padang as "raja of Suruaso" and corresponded regularly until 1730 (idwiki; the list gives 1674–1698)', nzh='艾哈迈德沙之子；以“苏鲁阿索之王”名义致函巴东之公司，往来通信至1730年（印尼文维基；名录作1674—1698年）')
add(PAG, 'Yang Dipertuan Puti Jamilan', '至尊公主贾米兰', 1732, 1732, title='title.sultana', sp='floruit', ep='floruit', cert='disputed',
    nen='The queen recorded by the VOC regent at Padang (1732) as sending golden spears and swords to establish herself as ruler of the "golden earth" (enwiki)', nzh='巴东之公司长官所记（1732年）之女王，遣金矛金剑以示其为“黄金之地”之主（英文维基）')
R('R013311', name_en='Arifin Muningsyah', name_zh='阿里芬·穆宁沙', alt_name_en='Raja Alam Muningsyah', alt_name_zh='世界之王穆宁沙', start='', start_precision='unknown', end=1821, certainty='probable', src='enwiki;idwiki',
  note_en='The last Raja Alam; fled from the Padri to Lubuk Jambi (1815), returned to Pagaruyung under Dutch protection (1824) and died in 1825; clipped to the span (1821); the legacy row was named Tangkal Alam (1789–1821), the title of his nephew Bagagarsyah, Regent of Tanah Datar 1821–1833 (no row: after the end)',
  note_zh='末位世界之王；1815年避巴德利派逃往卢布克占碑，1824年在荷兰保护下返回帕加鲁永，1825年卒；截至时段终点（1821年）；旧数据此行作坦卡尔·阿兰（1789—1821年），乃其侄巴加加尔沙之称号，其1821—1833年为塔纳达塔尔摄政（时段终止后，不立行）')
# --- Jambi (enwiki "List of sultans of Jambi"; Locher-Scholten)
JL = ('enwiki "List of sultans of Jambi"', '英文维基“占碑苏丹列表”')
R('R015728', alt_name_en='Pangeran Kedah', alt_name_zh='克达亲王', certainty='probable', note_en=JL[0] + ': 1615–1643; the first to take the title of sultan', note_zh=JL[1] + '：1615—1643年；首位称苏丹者')
R('R015729', alt_name_en='Pangeran Depati Anom; Abdul Djafri', alt_name_zh='德帕蒂·阿诺姆亲王；阿卜杜勒·贾弗里', certainty='probable', note_en=JL[0] + ': 1643–1665; as Pangeran Ratu accepted Mataram\'s overlordship (1642)', note_zh=JL[1] + '：1643—1665年；任王储时接受马打兰宗主权（1642年）')
R('R015730', alt_name_en='Raden Penulis; Anom Ingalaga', alt_name_zh='拉登·佩努利斯；阿诺姆·英加拉加', end=1688, certainty='probable',
  note_en=JL[0] + ': 1665–1690; arrested and deposed by the VOC in 1688 (enwiki "Jambi Sultanate"), the date used here', note_zh=JL[1] + '：1665—1690年；1688年为荷兰东印度公司拘禁废黜（英文维基“占碑苏丹国”），此处取之')
R('R015731', alt_name_en='Kiai Gede; Raden Tjakra Negara', alt_name_zh='基艾·格德；拉登·查克拉·内加拉', start=1688, certainty='disputed',
  note_en=JL[0] + ': 1690–1696; the Kiai Gede of Lower Jambi set up with the VOC\'s support after Ingalaga\'s deposition (1688), a prince of the house (investiture); Pangeran Pringgabaya ruled Upper Jambi until the reunion of 1708', note_zh=JL[1] + '：1690—1696年；英加拉加被废（1688年）后得公司支持之下占碑基艾·格德，乃王室王子（属册封）；普林加巴亚亲王治上占碑至1708年复合')
for rid in ('R015732', 'R015733', 'R015734'):
    R(rid, certainty='disputed', note_en=JL[0] + '; the 18th-century dates do not agree with the article\'s account of the reunion under Pringgabaya (1708)', note_zh=JL[1] + '；18世纪之年代与条目所述普林加巴亚复合（1708年）不尽相符')
R('R015735', alt_name_en='Mas\'ud Badaruddin', alt_name_zh='马苏德·巴达鲁丁', certainty='disputed', note_en=JL[0] + ': 1790–1812', note_zh=JL[1] + '：1790—1812年')
R('R015736', alt_name_en='Mohildin', alt_name_zh='莫希尔丁', end=1829, end_precision='circa', certainty='disputed',
  note_en=JL[0] + ': 1812–1833; Sultan Mohildin of the article, who faced the rising of 1811 and the civil war of 1817/18; his son Facharudin came to the throne in the 1820s (Locher-Scholten; enwiki: between 1821 and 1829), so his reign is ended c. 1829', note_zh=JL[1] + '：1812—1833年；即条目中之莫希尔丁苏丹，经1811年之乱与1817/18年之内战；其子法赫鲁丁于1820年代即位（洛赫尔－肖尔滕；英文维基：1821至1829年间），故其在位止于约1829年')
add(JAM, 'Muhammad Fakhruddin', '穆罕默德·法赫鲁丁', 1829, 1841, sp='circa', cert='disputed', alt_en='Facharudin', alt_zh='法查鲁丁', src='locherscholten2003;enwiki',
    nen='Son of Mohildin; came to the throne in the 1820s (Locher-Scholten; the list gives 1833–1841); capitulated to the Dutch (1833) and signed the contracts of 1833 and 1834', nzh='莫希尔丁之子；1820年代即位（洛赫尔－肖尔滕；名录作1833—1841年）；向荷兰投降（1833年），签1833与1834年之约')
# --- Palembang (enwiki and idwiki lists; idwiki "Kerajaan Palembang" for the kings before 1659 under D2 a)
KL = ('idwiki "Kerajaan Palembang" (list of rulers)', '印尼文维基“巨港王国”（君主列表）')
if A2:
    for en, zh, s, e, nen, nzh in [
            ('Pangeran Sedo ing Lautan', '塞多·英·劳坦亲王', 1547, 1552, 'Leader of the Demak nobles who settled at Palembang; a descendant of Raden Patah', '定居巨港之淡目贵族之首领；拉登·帕塔之后裔'),
            ('Kiai Gedeng Sura Tua', '老基艾·格登·苏拉', 1552, 1553, 'Founder of the kraton of Kuto Gawang in the tradition (Ki Gede ing Suro)', '传说中库托加旺王城之创建者（基·格德·英·苏罗）'),
            ('Kiai Gedeng Sura Muda', '少基艾·格登·苏拉', 1553, 1575, 'Kiai Mas Adipati Anom ing Sura', '基艾·马斯·阿迪帕蒂·阿诺姆·英·苏拉'),
            ('Kiai Mas Depati', '基艾·马斯·德帕蒂', 1575, 1587, '', ''),
            ('Pangeran Madi Angsoka', '马迪·安索卡亲王', 1588, 1623, 'The Dutch raid of 1596 and the first contacts with the VOC (1601) fall in his reign', '荷兰1596年之袭击与1601年与公司之初次接触在其世'),
            ('Pangeran Madi Alit', '马迪·阿利特亲王', 1623, 1624, '', ''),
            ('Pangeran Sedo ing Puro', '塞多·英·普罗亲王', 1624, 1631, '', ''),
            ('Pangeran Sedo ing Kenayan', '塞多·英·克纳延亲王', 1631, 1643, 'Submitted to Mataram (1641) and made the first contract with the VOC (1642)', '臣服马打兰（1641年），与公司订首约（1642年）'),
            ('Pangeran Sedo ing Pasarean', '塞多·英·帕萨雷安亲王', 1643, 1644, 'Sultan Jamaluddin; a descendant of Sunan Giri', '苏丹贾马鲁丁；苏南·吉利之后裔')]:
        add(PAL, en, zh, s, e, title='title.raja', cert='disputed', src='idwiki', nen=KL[0] + f': {s}–{e}' + ('; ' + nen if nen else ''), nzh=KL[1] + f'：{s}—{e}年' + ('；' + nzh if nzh else ''))
    add(PAL, 'Pangeran Sedo ing Rajek', '塞多·英·拉杰克亲王', 1644, 1659, title='title.raja', cert='disputed', alt_en='Pangeran Mangkurat; Jamaluddin Mangkurat VI', alt_zh='芒库拉特亲王；贾马鲁丁·芒库拉特六世', src='idwiki',
        nen=KL[0] + ': 1643–1659 (idwiki "Kesultanan Palembang": 1652–1659); brother of Abdurrahman; fled when the VOC burnt Kuto Gawang (1659)', nzh=KL[1] + '：1643—1659年（印尼文维基“巨港苏丹国”作1652—1659年）；阿卜杜勒拉赫曼之兄；荷兰东印度公司焚库托加旺时出走（1659年）')
SL = ('enwiki "Palembang Sultanate" and idwiki "Kesultanan Palembang" (lists of sultans)', '英文维基“巨港苏丹国”与印尼文维基“巨港苏丹国”（苏丹列表）')
R('R016002', certainty='probable', alt_name_en='Khalifatul Mukminin Sayidul Imam; Kemas Hindi', alt_name_zh='信士之哈里发·伊玛目之首；克马斯·欣迪', note_en=SL[0] + ': 1659–1706; proclaimed the sultanate (1659)', note_zh=SL[1] + '：1659—1706年；宣布苏丹国（1659年）')
for rid in ('R016003', 'R016004', 'R016007', 'R016008'):
    R(rid, certainty='probable', note_en=SL[0], note_zh=SL[1])
R('R016005', role='rival_claimant', certainty='probable', note_en=SL[0] + ': 1724–1727, ruled jointly with his half-brother Mahmud Badaruddin I until driven out', note_zh=SL[1] + '：1724—1727年，与其异母兄弟马哈茂德·巴达鲁丁一世共治，后被逐')
R('R016006', certainty='probable', note_en=SL[0] + ': 1724–1757 (enwiki elsewhere 1756); exploited the tin of Bangka', note_zh=SL[1] + '：1724—1757年（英文维基另处作1756年）；开采邦加之锡')
R('R016009', certainty='certain', src='enwiki;britannica_palembang', note_en=SL[0] + ': first reign 1803–1812, driven out by the British (1812)', note_zh=SL[1] + '：第一次在位1803—1812年，为英国所逐（1812年）')
R('R016010', certainty='probable', note_en=SL[0] + ': 1812–1813, his brother, set on the throne by the British (the backing of a prince of the house)', note_zh=SL[1] + '：1812—1813年，其弟，为英国所立（支持王室一王子）')
R('R016011', certainty='probable', note_en=SL[0] + ': second reign 1813', note_zh=SL[1] + '：第二次在位1813年')
R('R016012', certainty='probable', note_en=SL[0] + ': 1813–1817 (Britannica: British suzerainty to 1814)', note_zh=SL[1] + '：1813—1817年（大英百科：英国宗主至1814年）')
R('R016013', certainty='probable', note_en=SL[0] + ': third reign 1817–1821, restored under a Dutch contract (1818), drove out the Dutch (1819), exiled after the conquest of 1821', note_zh=SL[1] + '：第三次在位1817—1821年，依荷兰之约复位（1818年），逐荷兰人（1819年），1821年征服后被流放')
R('R016014', certainty='probable', note_en=SL[0] + ': 1819–1821, son of Mahmud Badaruddin II, raised beside his father', note_zh=SL[1] + '：1819—1821年，马哈茂德·巴达鲁丁二世之子，与其父并立')
if A3:
    d.delete_ruler('R016015', reason='installed by the Dutch after the conquest of 1821, the end of the polity under S141 D3 a (V1)', source=W)
else:
    R('R016015', certainty='probable', note_en=SL[0] + ': 1821–1823, installed by the Dutch after the conquest; exiled to Banda (1825)', note_zh=SL[1] + '：1821—1823年，征服后为荷兰所立；1825年流放班达')
# --- Siak (enwiki and idwiki lists; Asril)
KS = ('enwiki and idwiki "Kesultanan Siak Sri Inderapura" (lists of sultans)', '英文维基与印尼文维基“锡亚斯里因德拉普拉苏丹国”（苏丹列表）')
R('R016301', name_en='Abdul Jalil Rahmat Syah I', name_zh='阿卜杜勒·贾利勒·拉赫马特·沙一世', alt_name_en='Raja Kecil', alt_name_zh='拉惹基吉', start=1723, end=1740, certainty='probable', src='idwiki;enwiki;asril_siak',
  note_en=KS[0] + ': 1723–1740 (enwiki list 1722–1740); founded the kingdom at Buantan; died 1746 (Asril: reigned 1723–1746); the legacy row ran 1718–1746', note_zh=KS[1] + '：1723—1740年（英文维基名录作1722—1740年）；于布安坦立国；1746年卒（阿斯里尔：在位1723—1746年）；旧数据此行作1718—1746年')
R('R016302', alt_name_en='Raja Buwang', alt_name_zh='拉惹布旺', start=1740, end=1760, certainty='probable',
  note_en=KS[0] + ': 1740–1760 (enwiki text 1746–1761); son of Raja Kecil; moved the court to Mempura; destroyed the VOC garrison at Guntung (1759)', note_zh=KS[1] + '：1740—1760年（英文维基正文作1746—1761年）；拉惹基吉之子；迁廷门普拉；歼关丹之公司守军（1759年）')
R('R016303', certainty='probable', note_en=KS[0] + ': 1760–1761; forced off the throne by the VOC, he roamed the seas for eighteen years', note_zh=KS[1] + '：1760—1761年；为公司迫退位，漂泊海上十八年')
R('R016304', alt_name_en='Raja Alam', alt_name_zh='拉惹阿兰', end=1766, certainty='probable',
  note_en=KS[0] + ': 1761–1766 (enwiki list 1761–1765); son of Raja Kecil, took power with VOC help (the backing of a prince of the house); moved the capital to Senapelan', note_zh=KS[1] + '：1761—1766年（英文维基名录作1761—1765年）；拉惹基吉之子，借公司之助掌权（支持王室一王子）；迁都塞纳佩兰')
R('R016305', start=1766, certainty='probable', note_en=KS[0] + ': 1766–1779; founded Pekanbaru', note_zh=KS[1] + '：1766—1779年；建北干巴鲁')
R('R016306', certainty='probable', note_en=KS[0] + ': second reign 1779–1781', note_zh=KS[1] + '：第二次在位1779—1781年')
R('R016307', certainty='probable', note_en=KS[0] + ': 1781–1784; made an alliance with the VOC against the British (1 August 1782); overthrown by Sayyid Ali, died in Terengganu (1791)', note_zh=KS[1] + '：1781—1784年；与公司结盟以抗英国（1782年8月1日）；为赛义德·阿里所推翻，1791年卒于登嘉楼')
R('R016308', name_en='Sayyid Ali Abdul Jalil Syaifuddin', name_zh='赛义德·阿里·阿卜杜勒·贾利勒·赛夫丁', end=1811, certainty='probable',
  note_en=KS[0] + ': 1784–1811; son of Sayyid Usman and grandson of Raja Alam through his mother, the first sultan of the Ba\'alawi house', note_zh=KS[1] + '：1784—1811年；赛义德·乌斯曼之子，其母为拉惹阿兰之女，巴阿拉维家族首位苏丹')
R('R016309', name_en='Sayyid Ibrahim Abdul Jalil Khaliluddin', name_zh='赛义德·易卜拉欣·阿卜杜勒·贾利勒·哈利卢丁', start=1811, end=1827, certainty='probable',
  note_en=KS[0] + ': 1811–1827 (enwiki text 1810–1815); treaties with the British (31 August 1818) and the Dutch (1822)', note_zh=KS[1] + '：1811—1827年（英文维基正文作1810—1815年）；与英国（1818年8月31日）及荷兰（1822年）订约')
R('R016310', name_en='Sayyid Ismail Abdul Jalil Jalaluddin', name_zh='赛义德·伊斯迈尔·阿卜杜勒·贾利勒·贾拉鲁丁', start=1827, end=1858, certainty='probable', src='idwiki;enwiki;bl_siak1858',
  note_en=KS[0] + ': 1827–1864, forced to abdicate by the Dutch (1864); signed the treaty of 1858; clipped to the span (1858); the legacy row gave 1815–1854', note_zh=KS[1] + '：1827—1864年，1864年为荷兰迫退位；签1858年之约；截至时段终点（1858年）；旧数据此行作1815—1854年')
# --- Lamuri (dated tombstones, enwiki "Lambri" after the Lam Reh inscriptions; the Ming record of 1409)
TL = ('enwiki "Lambri" (rulers from the dated tombstones of Lam Reh)', '英文维基“南巫里”（据兰雷有纪年之墓碑）')
for en, zh, e, t, nen, nzh in [
        ('Malik Syamsuddin', '马利克·夏姆苏丁', 1419, 'title.malik', 'died 822 H', '卒于回历822年'),
        ('Malik Alawuddin', '马利克·阿拉乌丁', 1419, 'title.malik', 'died 822 H', '卒于回历822年'),
        ('Muhammad ibn Alawuddin', '穆罕默德·伊本·阿拉乌丁', 1431, 'title.sultan', 'died 834 H', '卒于回历834年'),
        ('Malik Nizar ibn Zaid', '马利克·尼扎尔·伊本·扎伊德', 1434, 'title.malik', 'died 837 H', '卒于回历837年'),
        ('Malik Jawaduddin', '马利克·贾瓦杜丁', 1439, 'title.malik', 'died 842 H', '卒于回历842年'),
        ('Malik Zaid', '马利克·扎伊德', 1441, 'title.malik', 'died 844 H', '卒于回历844年'),
        ('Malik Zainal Abidin', '马利克·再纳·阿比丁', 1442, 'title.malik', 'died 845 H', '卒于回历845年'),
        ('Malik Muhammad Syah', '马利克·穆罕默德·沙', 1444, 'title.malik', 'died 848 H', '卒于回历848年'),
        ('Muhammad Syah', '穆罕默德·沙', 1503, 'title.sultan', 'died 908 H; the last ruler of Lamuri on the tombstones', '卒于回历908年；墓碑所见南浡里末位君主')]:
    add(LAM, en, zh, '', e, title=t, sp='unknown', cert='disputed', src='enwiki;idwiki',
        nen=TL[0] + ': ' + nen + '; reign start unknown; a malik\'s tombstone does not prove that he reigned alone', nzh=TL[1] + '：' + nzh + '；即位年不详；马利克之墓碑不足以证其独自在位')
add(LAM, 'King of Nanboli', '南浡里王', 1409, 1409, title='title.raja', sp='floruit', ep='floruit', cert='probable', src='zhwiki',
    nen='The unnamed Muslim king who came to the Ming court with Zheng He\'s fleet (1409; zhwiki "南浡里", after the Ming shi)', nzh='随郑和宝船入明朝贡之穆斯林国王，名不详（1409年；中文维基“南浡里”，据《明史》）')
# --- Aru (zhwiki after the Ming shi; idwiki list)
HL = ('idwiki "Kerajaan Haru" (list of rulers)', '印尼文维基“哑鲁王国”（君主列表）')
add(ARU, 'Sultan Husain', '速鲁唐忽先', 1411, 1456, sp='floruit', cert='probable', alt_en='Sultan Husin', alt_zh='苏丹忽先', src='zhwiki;idwiki',
    nen='The king who sent envoys to the Ming in 1411 (速鲁唐忽先, zhwiki after the Ming shi); ' + HL[0] + ': 1410–1456', nzh='1411年遣使入明之王（速鲁唐忽先，中文维基据《明史》）；' + HL[1] + '：1410—1456年')
add(ARU, 'Mansur Syah', '曼苏尔·沙', 1456, 1477, cert='disputed', src='idwiki', nen=HL[0] + ': 1456–1477', nzh=HL[1] + '：1456—1477年')
add(ARU, 'Ali Boncar', '阿里·邦恰尔', 1477, 1500, ep='circa', cert='disputed', src='idwiki', nen=HL[0] + ': 1477–1500; followed by the wars with Aceh (1500–1538) without a listed ruler', nzh=HL[1] + '：1477—1500年；其后与亚齐交战（1500—1538年），名录无君')
add(ARU, 'Enche Sinni', '恩切·辛妮', 1538, 1564, title='title.sultana', sp='circa', cert='disputed', alt_en='Puteri Enche Sinni', alt_zh='恩切·辛妮公主', src='idwiki;enwiki',
    nen=HL[0] + ': c. 1538–1564; the widowed queen of Aru in Pinto\'s account, who allied with Johor against Aceh', nzh=HL[1] + '：约1538—1564年；平托所记哑鲁之寡后，联柔佛以抗亚齐')

# ------------------------------------------------------------------ 8. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.lamreh', 'Lam Reh', '兰雷', 'Lamreh, Aceh Besar', '大亚齐县兰雷', 'IDN', '', 'The centre of Lamuri from the 13th century, with its royal tombstones. Point entered by hand (approximate; no enwiki article)', '13世纪起南浡里之中心，有王族墓碑。坐标手工录入（约略；无英文维基条目）', '5.59', '95.53')
term('place.kota_rentang', 'Kota Rentang', '哥打伦当', 'Hamparan Perak, Deli Serdang', '日里雪冷县哈姆帕兰佩拉克', 'IDN', '', 'The port capital of Aru with its Muslim tombstones. Point entered by hand (approximate; no enwiki article)', '哑鲁之港都，有穆斯林墓碑。坐标手工录入（约略；无英文维基条目）', '3.74', '98.62')
term('place.deli_tua', 'Deli Tua (Benteng Putri Hijau)', '德里土亚（绿公主堡）', 'Deli Tua, Deli Serdang', '日里雪冷县德里土亚', 'IDN', 'Deli Tua', 'The inland fortress to which the court of Aru moved after the fall of Kota Rentang', '哥打伦当陷落后哑鲁王廷迁居之内陆堡垒')
term('place.keumala', 'Keumala', '克马拉', 'Keumala, Pidie', '彼迪县克马拉', 'IDN', '', 'The court of the sultans of Aceh in the interior during the Aceh War. Point entered by hand (approximate; no enwiki article)', '亚齐战争期间亚齐苏丹之内地王廷。坐标手工录入（约略；无英文维基条目）', '5.24', '96.04')
d.set_term('places', 'place.pasai', lat='5.12', lon='97.25', source=W, reason='hand point for Samudera (Gampong Beuringin, the tomb of Malikussaleh), approximate; enwiki has no article for the town')
d.set_term('places', 'place.pasai', note_en='The twin port towns of Samudera and Pasai on the Pasai river, east of Lhokseumawe. Point entered by hand (approximate)', note_zh='巴赛河畔苏木都剌与巴赛之双港城，在司马威以东。坐标手工录入（约略）', source=W)
for pid_, req in [('place.kutaraja', 'Banda Aceh'), ('place.palembang', 'Palembang'), ('place.tanah_pilih', 'Jambi (city)'), ('place.pagaruyung', 'Pagaruyung Palace'), ('place.siak_sri_indrapura', 'Siak Sri Indrapura')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.add_term('ethnic_groups', id='eth.karo', en='Karo', zh='卡罗人', parent='eth.austronesian', level='people', source=W,
           note_en='The Karo Batak people of the highlands of North Sumatra, from whom the population of Aru is thought to descend (enwiki "Aru kingdom", "Karo people")', note_zh='北苏门答腊高地之卡罗巴塔克人，哑鲁居民相传出其后（英文维基“哑鲁王国”“卡罗人”）')

OLD = (PAS, ACE, PAG, JAM, PAL, SIA)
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
ISL = ('Sunni Islam of the Shafi\'i school', '沙斐仪派逊尼伊斯兰教')
# Samudera Pasai
s_, e_ = span_of(PAS)
att(PAS, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan of the house of Malikussaleh, with foreign Muslim merchants and scholars in the administration', '马利库萨利赫家族之苏丹，外来穆斯林商人与学者参与治理', 'probable')
att(PAS, 'capital', 'place.pasai', 'seat', s_, e_, 'true', 'The wooden-walled royal town of Samudera-Pasai (Ibn Battuta)', '有木城墙之苏木都剌—巴赛王城（伊本·白图泰）', 'probable')
att(PAS, 'ethnic_group', 'eth.acehnese', 'ruling', s_, e_, 'true', 'The coastal people of north Sumatra; the dynasty\'s origin is not recorded', '北苏门答腊沿海之民；王室来源无记载', 'disputed')
att(PAS, 'language', 'lang.old_malay', 'official', s_, e_, 'true', 'Malay, the language of the Minye Tujoh inscription (1380) and of the Hikayat Raja Pasai', '马来语，敏耶都卓碑（1380年）与《巴赛诸王传》所用之语言', 'probable')
att(PAS, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(PAS, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0] + ' (Ibn Battuta)', ISL[1] + '（伊本·白图泰）', 'certain', src='enwiki;britannica_islam_id')
# Aceh
s_, e_ = span_of(ACE)
att(ACE, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan with the orangkaya and, from the 17th century, the uleebalang heading the mukim; under the sultanahs (1641–1699) the orangkaya held power', '苏丹与奥朗卡亚共治，17世纪起乌勒巴朗领各“穆基姆”；女苏丹时期（1641—1699年）奥朗卡亚掌权', 'probable')
att(ACE, 'capital', 'place.kutaraja', 'seat', s_, min(e_, 1874), 'true', 'Bandar Aceh Darussalam (Kutaraja), the royal citadel (dalam) on the Aceh river', '亚齐河畔之王城（达兰），即班达亚齐达鲁萨兰（哥打拉贾）', 'certain')
if A1:
    att(ACE, 'capital', 'place.keumala', 'seat', 1878, e_, 'false', 'The court of Sultan Muhammad Daud Syah in the interior of Pidie during the Aceh War', '亚齐战争期间穆罕默德·达乌德·沙苏丹于彼迪内地之王廷', 'probable', sp='circa')
att(ACE, 'ethnic_group', 'eth.acehnese', 'ruling', s_, e_, 'true')
att(ACE, 'language', 'lang.malay', 'official', s_, e_, 'true', 'Malay in Jawi script, the language of the court chronicles, laws and letters (Hikayat Aceh, Adat Meukuta Alam)', '爪夷文马来语，宫廷编年、法律与书信之语言（《亚齐纪》《王冠习俗法》）', 'probable')
att(ACE, 'language', 'lang.acehnese', 'majority', s_, e_, 'false', 'Acehnese, the spoken language of the core lands; Gayo, Alas and other languages in the interior', '亚齐语，核心地区之口语；内地有加约、阿拉斯等语言', 'probable')
att(ACE, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(ACE, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0] + '; Aceh the centre of Islamic scholarship (Hamzah Fansuri, ar-Raniri, Abdurrauf of Singkil)', ISL[1] + '；亚齐为伊斯兰学术中心（哈姆扎·范苏里、拉尼里、辛基尔之阿卜杜勒劳夫）', 'certain')
# Pagaruyung
s_, e_ = span_of(PAG)
att(PAG, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A maharaja and later the Raja Alam, with the Raja Adat and Raja Ibadat (rajo tigo selo) and the council of four ministers (Basa Ampek Balai); the nagari governed themselves by adat', '王中王，后为世界之王，与习俗之王、宗教之王（三王共坐）及四大臣会议共治；各“纳加里”依习俗自治', 'probable')
att(PAG, 'capital', 'place.pagaruyung', 'seat', s_, e_, 'true', 'Pagaruyung and Suruaso in Tanah Datar (Adityawarman\'s inscriptions at Suruaso and Bukit Gombak)', '塔纳达塔尔之帕加鲁永与苏鲁阿索（阿迭多跋摩铭文见于苏鲁阿索与武吉贡巴）', 'probable')
att(PAG, 'ethnic_group', 'eth.minangkabau', 'ruling', s_, e_, 'true')
att(PAG, 'language', 'lang.minangkabau', 'official', s_, e_, 'true', 'Minangkabau, the language of the tambo and of the court', '米南加保语，传说与宫廷之语言', 'probable')
att(PAG, 'language', 'lang.old_malay', 'official', s_, 1500, 'false', 'Old Malay (with Sanskrit) of Adityawarman\'s inscriptions', '阿迭多跋摩铭文所用之古马来语（兼梵文）', 'probable', ep='circa')
att(PAG, 'language', 'lang.arabic', 'liturgical', 1500, e_, 'false', sp='circa')
att(PAG, 'religion', 'rel.vajrayana_buddhism', 'official', s_, 1500, 'true', 'Tantric (Bhairava) Buddhism of Adityawarman and Ananggawarman (the hevajra consecration)', '阿迭多跋摩与阿南加跋摩之密教（大黑天）佛教（喜金刚灌顶）', 'probable', ep='circa')
att(PAG, 'religion', 'rel.sunni_islam', 'official', 1500, e_, 'false', ISL[0] + ' from the conversion of the Raja Alam (Pires); adat and Islam reconciled in "adat basandi syarak"', ISL[1] + '，自世界之王改宗起（皮雷斯）；“习俗基于教法”调和习俗与伊斯兰教', 'probable', sp='circa')
# Jambi
s_, e_ = span_of(JAM)
att(JAM, 'government_type', 'gov.mon.elective', '', s_, e_, 'true', 'The sultan and the crown prince (Pangeran Ratu) elected from the Kraton family by the four noble families; the Pangeran Ratu governed with the council of twelve (Rapat XII)', '苏丹与王储由四大贵族家族自王室推选；王储与十二人会议共理政务', 'probable')
att(JAM, 'capital', 'place.tanah_pilih', 'seat', s_, e_, 'true', 'Tanah Pilih (Jambi) on the Batang Hari', '巴当哈里河畔之塔纳皮利（占碑）', 'probable')
att(JAM, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true')
att(JAM, 'language', 'lang.malay', 'official', s_, e_, 'true')
att(JAM, 'language', 'lang.javanese', 'official', s_, 1750, 'false', 'Javanese, spoken at court well into the 18th century; Jambi\'s coins were inscribed in Javanese', '爪哇语，宫廷用至18世纪；占碑钱币铸爪哇文', 'probable', ep='circa')
att(JAM, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(JAM, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true')
# Palembang
s_, e_ = span_of(PAL)
att(PAL, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A ruler (pangeran, from 1659 susuhunan or sultan) of the house descended from Demak nobles, with a Javanese-style court and the priyayi', '出自淡目贵族之王室之君（亲王，1659年起称苏苏胡南或苏丹），有爪哇式宫廷与贵族', 'probable')
att(PAL, 'capital', 'place.palembang', 'seat', s_, e_, 'true', 'Palembang: the kraton of Kuto Gawang ' + ('(c. 1547–1659), ' if A2 else '(to 1659), ') + 'Beringin Janggut, Kuto Tengkuruk and Kuto Besak (1797)', '巨港：库托加旺王城' + ('（约1547—1659年）' if A2 else '（至1659年）') + '、贝林金·章古特、库托登库鲁克与库托贝萨（1797年）', 'certain')
att(PAL, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true', 'The Palembang Malays, with a court of Javanese descent', '巨港马来人，宫廷为爪哇后裔', 'probable')
att(PAL, 'language', 'lang.malay', 'official', s_, e_, 'true')
att(PAL, 'language', 'lang.javanese', 'official', s_, e_, 'false', 'Javanese, the language of the court', '爪哇语，宫廷语言', 'probable')
att(PAL, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(PAL, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true')
# Siak
s_, e_ = span_of(SIA)
att(SIA, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A sultan of Raja Kecil\'s house and from 1784 of the Ba\'alawi house, with the four great chiefs (Datuk Empat Suku)', '拉惹基吉家族之苏丹，1784年起为巴阿拉维家族，与四大部族首领共治', 'probable')
att(SIA, 'capital', 'place.siak_sri_indrapura', 'seat', s_, e_, 'true', 'On the Siak river: Buantan (1723), Mempura, Senapelan (Pekanbaru, from 1761) and Siak Sri Indrapura (from 1827)', '锡亚河畔：布安坦（1723年）、门普拉、塞纳佩兰（北干巴鲁，1761年起）与锡亚斯里因德拉普拉（1827年起）', 'probable')
att(SIA, 'ethnic_group', 'eth.malay', 'ruling', s_, e_, 'true')
att(SIA, 'language', 'lang.malay', 'official', s_, e_, 'true')
att(SIA, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
att(SIA, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true')
# Lamuri
s_, e_ = span_of(LAM)
att(LAM, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A king, later maliks and sultans', '国王，后为马利克与苏丹', 'probable')
att(LAM, 'capital', 'place.lamreh', 'seat', s_, e_, 'true', 'Lam Reh (Bukit Lamreh), where the 13th–15th-century remains and tombstones are found; the earlier centre may have been at Lambaro', '兰雷（兰雷山），有13—15世纪遗迹与墓碑；更早之中心或在兰巴罗', 'disputed')
att(LAM, 'ethnic_group', 'eth.acehnese', 'ruling', s_, e_, 'true', 'The people of the northern tip of Sumatra, ancestors of the Acehnese', '苏门答腊北端之民，亚齐人之先', 'disputed')
att(LAM, 'language', 'lang.old_malay', 'official', s_, e_, 'true', 'Malay (with Arabic on the tombstones)', '马来语（墓碑兼用阿拉伯文）', 'disputed')
att(LAM, 'religion', 'rel.hinduism', 'official', s_, 1409, 'true', 'Marco Polo found the people "idolators" (1292); Hindu and Buddhist remains', '马可·波罗谓其民“拜偶像”（1292年）；有印度教与佛教遗迹', 'disputed')
att(LAM, 'religion', 'rel.sunni_islam', 'official', 1409, e_, 'false', 'King and people Muslim by the early 15th century (Ma Huan, 1416); the tombstone of Sultan Sulaiman at Lam Reh may date from 1211 or 1437', '15世纪初王与民皆为穆斯林（马欢1416年）；兰雷苏莱曼苏丹之墓碑或为1211年或为1437年', 'probable', src='zhwiki;enwiki')
att(LAM, 'language', 'lang.arabic', 'liturgical', 1409, e_, 'false')
# Aru
s_, e_ = span_of(ARU)
att(ARU, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A king with Malay titles (Raja Pahlawan, Sri Indra) over the coast and the Karo hinterland (the four rajas of the hinterland)', '有马来称号（拉惹·帕赫拉万、斯里·因陀罗）之王，统治沿海与卡罗腹地（腹地四王）', 'probable')
att(ARU, 'capital', 'place.kota_rentang', 'seat', s_, 1539, 'true', 'Kota Rentang near the coast (Hamparan Perak)', '近海之哥打伦当（哈姆帕兰佩拉克）', 'disputed')
att(ARU, 'capital', 'place.deli_tua', 'seat', 1539, e_, 'false', 'Benteng Putri Hijau (Deli Tua), the fortress inland', '内陆之绿公主堡（德里土亚）', 'disputed')
att(ARU, 'ethnic_group', 'eth.karo', 'ruling', s_, e_, 'true', 'A Karo-descended population under Malay court culture', '卡罗人后裔之居民，宫廷为马来文化', 'disputed')
att(ARU, 'language', 'lang.malay', 'official', s_, e_, 'true', 'Malay of the court and the coast', '宫廷与沿海之马来语', 'probable')
att(ARU, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', 'Islam of the court and the coast (Ma Huan, 1416; tombstones at Kota Rentang); the hinterland Karo kept their own religion (Pemena)', '宫廷与沿海之伊斯兰教（马欢1416年；哥打伦当墓碑）；腹地卡罗人保留其原有宗教（佩梅纳）', 'probable', src='zhwiki;enwiki')
att(ARU, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')

# ------------------------------------------------------------------ 9. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    ay, py = min(max(int(ay), int(ph['start'])), pe_), min(max(int(py), int(ph['start'])), pe_)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source=W)
VAS = ('Vassal and tributary rulers are not counted (§7b).', '藩属与纳贡之君不计（§7b）。')
POPS = ('Population: estimate; the river and coastal states of Sumatra held at most a few hundred thousand people each (Jambi about 60,000 in 1852, enwiki), far below the 3 M threshold (D).', '人口：估计值；苏门答腊之河流与沿海诸国各至多数十万人（占碑1852年约六万，英文维基），远低于300万门槛（D）。')
TABLE = {
    PAS: {1267: (6, 0.08, 'Area: estimate; the Pasai and Peusangan river lands; Cliopatria\'s Samudera Pasai Sultanate (1272–1351) is 8.7 thousand km².', '面积：估计值；巴赛河与佩桑甘河流域；Cliopatria之苏木都剌巴赛苏丹国（1272—1351年）为8.7千平方公里。'),
          1326: (8.7, 0.12, 'Area: Cliopatria 8.7 thousand km² (1272–1351), 8.4 (1363–1458).', '面积：Cliopatria 8.7千平方公里（1272—1351年），8.4（1363—1458年）。'),
          1406: (8.4, 0.15, 'Area: Cliopatria 8.4 thousand km² (1363–1458).', '面积：Cliopatria 8.4千平方公里（1363—1458年）。'),
          1474: (8.2, 0.14, 'Area: Cliopatria 8.7 thousand km² (1459–1515), 8.2 (1516–1520).', '面积：Cliopatria 8.7千平方公里（1459—1515年），8.2（1516—1520年）。')},
    ACE: {1496: (9, 0.1, 'Area: estimate; Aceh Besar with the lands of Lamuri, then Daya and Pedir; Cliopatria\'s Sultanate of Aceh (1516–1525) is 9.0 thousand km².', '面积：估计值；大亚齐及南浡里故地，后加达亚与彼迪；Cliopatria之亚齐苏丹国（1516—1525年）为9.0千平方公里。'),
          1537: (41, 0.25, 'Area: estimate; with Pasai and the north coast and the west-coast ports governed by Aceh; Cliopatria 29 thousand km² (1529–1539) and 44.5 (1540–1571).', '面积：估计值；含巴赛、北岸及亚齐直辖之西岸诸港；Cliopatria 29千平方公里（1529—1539年）与44.5（1540—1571年）。'),
          1589: (90, 0.4, 'Area: estimate; Aceh with the west- and east-coast ports under its panglima (governors); Cliopatria 60–127 thousand km² (1572–1639) includes Pahang, Kedah and other vassals, not counted here.', '面积：估计值；亚齐及其总督（panglima）所治之东西两岸诸港；Cliopatria 60—127千平方公里（1572—1639年）含彭亨、吉打等藩属，此处不计。'),
          1641: (45, 0.35, 'Area: estimate; the west coast lost to the VOC (1663–1666); Cliopatria 42 thousand km² (1640–1861).', '面积：估计值；西海岸为公司所夺（1663—1666年）；Cliopatria 42千平方公里（1640—1861年）。'),
          1699: (42, 0.3, 'Area: Cliopatria 42 thousand km² (1640–1861); the pepper rajas of the coasts were nominal vassals.', '面积：Cliopatria 42千平方公里（1640—1861年）；沿岸胡椒诸王为名义藩属。'),
          1823: (50, 0.45, 'Area: estimate; with Tuanku Ibrahim\'s gains in the south; Cliopatria 42.3 thousand km² (1862–1872).', '面积：估计值；含端姑易卜拉欣在南方之所得；Cliopatria 42.3千平方公里（1862—1872年）。'),
          1874: (26, 0.4, 'Area: estimate; the interior held by the sultan and the resistance while the Dutch held fortified lines and the ports; shrinking after 1898.', '面积：估计值；苏丹与抵抗者所据之内地，荷兰据堡垒线与诸港；1898年后渐缩。')},
    PAG: {1347: (25, 0.2, 'Area: estimate; Adityawarman\'s Malayapura from the upper Batang Hari (Dharmasraya) to the Minangkabau highlands; not in Cliopatria.', '面积：估计值；阿迭多跋摩之末罗瑜补罗，自巴当哈里河上游（达摩娑罗耶）至米南加保高地；Cliopatria无此实体。'),
          1375: (12, 0.18, 'Area: estimate; the three luhak of the Minangkabau highlands (darek); the rantau and coastal ports not counted.', '面积：估计值；米南加保高地之三“卢哈克”（达雷克）；域外与沿海诸港不计。'),
          1500: (10, 0.22, 'Area: estimate; the highlands, with the east-coast rantau lost to Malacca and Aceh.', '面积：估计值；高地，东岸域外之地为马六甲与亚齐所夺。'),
          1666: (10.5, 0.25, 'Area: estimate; the highlands; the west-coast ports under the VOC and Inderapura practically independent.', '面积：估计值；高地；西岸诸港归公司，因德拉普拉实际独立。'),
          1803: (6.5, 0.2, 'Area: estimate; the lands still loyal to the Raja Alam during the Padri war.', '面积：估计值；巴德利战争中仍忠于世界之王之地。')},
    JAM: {1615: (25, 0.07, 'Area: estimate; the lower and middle Batang Hari and Tembesi; Cliopatria\'s Sultanate of Jambi (1670–1821) is 27.7 thousand km².', '面积：估计值；巴当哈里河与登贝西河中下游；Cliopatria之占碑苏丹国（1670—1821年）为27.7千平方公里。'),
          1642: (26, 0.08, 'Area: estimate; with Tungkal (to 1655).', '面积：估计值；含东卡尔（至1655年）。'),
          1663: (27.7, 0.075, 'Area: Cliopatria 27.7 thousand km² (1670–1821).', '面积：Cliopatria 27.7千平方公里（1670—1821年）。'),
          1688: (27, 0.065, 'Area: estimate; Lower and Upper Jambi under two princes of the house, counted together.', '面积：估计值；王室二王子分治之下占碑与上占碑，合计。'),
          1708: (27.5, 0.06, 'Area: Cliopatria 27.7 and 27.5 thousand km²; Kerinci and the highlands autonomous from the mid-18th century. Population: about 60,000 in 1852 (enwiki).', '面积：Cliopatria 27.7与27.5千平方公里；格林芝与高地18世纪中叶起自治。人口：1852年约六万（英文维基）。')},
    PAL: {1547: (40, 0.12, 'Area: estimate; the Musi delta and lower basin; Cliopatria\'s Sultanate of Palembang (1512–1555) is 75.7 thousand km², including the upland ulu.', '面积：估计值；穆西河三角洲与下游；Cliopatria之巨港苏丹国（1512—1555年）为75.7千平方公里，含上游山地。'),
          1588: (51, 0.15, 'Area: estimate; Cliopatria 75.2 thousand km² (1556–1669).', '面积：估计值；Cliopatria 75.2千平方公里（1556—1669年）。'),
          1659: (70, 0.2, 'Area: estimate; the Musi basin with the upland ulu; Cliopatria 75.2 and 75.0 thousand km².', '面积：估计值；穆西河流域及上游山地；Cliopatria 75.2与75.0千平方公里。'),
          1724: (76, 0.25, 'Area: estimate; with Bangka and Belitung; Cliopatria 75.0 thousand km² (1670–1808).', '面积：估计值；含邦加与勿里洞；Cliopatria 75.0千平方公里（1670—1808年）。'),
          1803: (64, 0.3, 'Area: estimate; Bangka and Belitung ceded to the British (1812); Cliopatria 74.8 (1809–1819) and 54.6 thousand km² (1820–1821).', '面积：估计值；邦加与勿里洞割予英国（1812年）；Cliopatria 74.8（1809—1819年）与54.6千平方公里（1820—1821年）。')},
    SIA: {1723: (11.5, 0.05, 'Area: estimate; the Siak basin and Bengkalis; not in Cliopatria.', '面积：估计值；锡亚河流域与望加丽；Cliopatria无此实体。'),
          1761: (14, 0.06, 'Area: estimate; with the upper Siak at Senapelan.', '面积：估计值；含塞纳佩兰之锡亚河上游。'),
          1784: (16, 0.08, 'Area: estimate; Siak with Rokan and Kampar governed directly; the twelve east-coast dependencies (Deli, Serdang, Langkat, Asahan …) were vassals.', '面积：估计值；锡亚及直辖之罗干与甘巴；东岸十二属地（日里、雪冷、朗加、阿沙汉……）为藩属。'),
          1827: (15, 0.09, 'Area: estimate, as before.', '面积：估计值，同前。')},
    LAM: {1292: (2, 0.01, 'Area: estimate; the coast of Aceh Besar round Lam Reh and Lambaro; not in Cliopatria.', '面积：估计值；兰雷与兰巴罗周围之大亚齐沿岸；Cliopatria无此实体。'),
          1409: (2.5, 0.006, 'Area: estimate, as before. Population: about a thousand households (Ma Huan, 1416).', '面积：估计值，同前。人口：约千余户（马欢1416年）。')},
    ARU: {1282: (8, 0.04, 'Area: estimate; the coast and lower rivers between Wampu and Deli with the nearest hinterland; not in Cliopatria.', '面积：估计值；万普河与日里河之间沿岸与下游及邻近腹地；Cliopatria无此实体。'),
          1411: (10.5, 0.05, 'Area: estimate; with the slave-market town in Arcat and the coast to Rokan (Pires); Orang Laut dependants not counted.', '面积：估计值；含阿尔卡特之奴隶市场与至罗干之沿岸（皮雷斯）；海人属民不计。'),
          1539: (6, 0.03, 'Area: estimate; the inland lands of Deli Tua after the loss of the coast.', '面积：估计值；失去沿海后德里土亚之内陆。')}}
MSRC = {PAS: 'cliopatria;enwiki', ACE: 'cliopatria;enwiki', PAG: 'enwiki;idwiki', JAM: 'cliopatria;enwiki', PAL: 'cliopatria;enwiki', SIA: 'enwiki;idwiki', LAM: 'enwiki;zhwiki', ARU: 'enwiki;zhwiki'}
for pid in B8:
    for sid, s, e in ph_rows(pid):
        a, p, en, zh = TABLE[pid][s]
        meth = 'estimate'
        M(sid, a, s + 10, meth, MSRC[pid], 'disputed', p, s + 10, 'estimate', 'enwiki', 'disputed', en + ' ' + VAS[0] + ' ' + POPS[0], zh + VAS[1] + POPS[1])
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b and any(int(x['start']) <= kw.get('start', 0) <= int(x['end']) for x in d.spans(a)):
        d.add_relation(a, b, t, **kw)
rel(JAM, MAT, 'vassal_of', start=1642, end=1663, certainty='disputed', source=W, note_en='Pangeran Ratu accepted Mataram\'s overlordship (1642) for rice and protection; Jambi kept its own rulers, contracts with the VOC and wars, and broke away in 1663/64 (enwiki "Jambi Sultanate")', note_zh='王储为稻米与保护接受马打兰宗主权（1642年）；占碑仍有己之君主、与公司之约及战事，1663/64年脱离（英文维基“占碑苏丹国”）')
if A2:
    rel(PAL, MAT, 'vassal_of', start=1641, end=1659, certainty='disputed', source=W, note_en='Palembang submitted to Mataram before a fleet of 300 ships (1641); it kept its own rulers and dealt with the VOC itself; Abdurrahman broke with Mataram in 1659 (S141 D2 a)', note_zh='巨港于三百艘战船之舰队前臣服马打兰（1641年）；仍有己之君主并自与公司交涉；阿卜杜勒拉赫曼1659年脱离马打兰（S141 D2 a）')
rel(LAM, ACE, 'succeeded_by', start=1513, certainty='probable', source='enwiki;idwiki', note_en='Aceh Darussalam was built on the lands of Lamuri and absorbed it by c. 1513 (enwiki "Lambri"; idwiki "Kesultanan Aceh", "Lamri")', note_zh='亚齐达鲁萨兰建于南浡里故地，约1513年并之（英文维基“南巫里”；印尼文维基“亚齐苏丹国”“南浡里”）')

# ------------------------------------------------------------------ 11. exclusions (§2a)
X = {}
X['pedir'] = d.add_exclusion(name_en='Pedir (Pidie)', name_zh='彼迪', start=1490, end=1521, start_precision='circa', region_id=SEA, outcome='i4', related_polity_id=ACE, source='enwiki;idwiki',
    reason_en='S3-G02-B8 (S141), S128 C054 (carried from S133): the port kingdom of Pedir on the north coast of Sumatra, described by Varthema (c. 1505), the Portuguese of 1509 and Tomé Pires (c. 1513) as a busy pepper port with its own king and the former overlord of Achin, conquered by Ali Mughayat Syah of Aceh (c. 1521). No ruler of Pedir is named with a date in the records read (idwiki\'s "Sultan Ma\'ruf Syah" and its account of the kingdom of Sama Indra rest on a late local history, M. Junus Djamil), and the Chinese "Poli" of the 5th–7th centuries is not securely Pedir. Fails I4 (R4: no ruler or embassy recorded in two dated years; a port described by travellers is not yet a datable polity).',
    reason_zh='S3-G02-B8（S141），S128 C054（承S133）：苏门答腊北岸之港国彼迪，瓦尔泰马（约1505年）、1509年之葡萄牙人与托梅·皮雷斯（约1513年）均记为有己之国王之繁忙胡椒港，曾为亚齐之宗主，约1521年为亚齐之阿里·穆哈亚特·沙所征服。所读记载中无一彼迪君主附有年代（印尼文维基之“苏丹马鲁夫·沙”及其萨马因陀罗王国之说出自晚近地方史家朱努斯·贾米勒），5—7世纪汉文之“婆利”亦未能确指彼迪。不合I4（R4：无两个有年代之年份记其君主或遣使；行旅所述之港口尚非可定年之政权）。')
X['deli'] = d.add_exclusion(name_en='Sultanate of Deli (1814–1854)', name_zh='日里苏丹国（1814—1854年）', start=1814, end=1854, region_id=SEA, outcome='defer', related_polity_id=SIA, source='enwiki',
    reason_en='S3-G02-B8 (S141), S128 C125: Deli, founded by Aceh\'s commander Gocah Pahlawan on the lands of Aru (1632) and held in turn by Aceh, Siak and Johor, broke away from Siak in practice under Tuanku Amaluddin (Sultan Panglima Mangedar Alam), whose title came by a certificate of the sultan of Siak (8 August 1814); Aceh took Deli again in 1854 (Sultan Osman taken to Aceh), and Netscher\'s contract of 1862 put Deli under Siak "under the protection of the Netherlands Indies". Whether Deli conducted its own external relations in 1814–1854 (Anderson\'s mission of 1823 dealt with it directly) or remained Siak\'s vassal (the certificate of 1814) could not be read from an independent source: deferred to the region close, the likeliest east-coast add.',
    reason_zh='S3-G02-B8（S141），S128 C125：日里由亚齐将领戈恰·帕赫拉万于哑鲁故地所建（1632年），先后为亚齐、锡亚与柔佛所控；端姑阿马卢丁（苏丹潘利马·曼格达尔·阿兰）时实际脱离锡亚，然其称号来自锡亚苏丹之证书（1814年8月8日）；1854年亚齐再取日里（苏丹奥斯曼被带往亚齐），1862年内彻尔之约使日里“在荷属东印度保护下”从属锡亚。日里于1814—1854年是否自主对外（1823年安德森使团直接与之交涉）抑或仍为锡亚之藩属（1814年之证书），未能读到独立资料：暂缓至区域收尾，为东岸最可能之增补。')
X['serdang'] = d.add_exclusion(name_en='Serdang, Langkat and Asahan', name_zh='雪冷、朗加与阿沙汉', start=1630, end=1865, start_precision='circa', region_id=SEA, outcome='defer', related_polity_id=SIA, source='enwiki',
    reason_en='S3-G02-B8 (S141), S128 C125: the east-coast Malay states of Serdang (split from Deli, 1723), Langkat (from c. 1568, a commander of Aru) and Asahan (c. 1630, a son of Iskandar Muda), dependants of Aceh and Siak until the early 19th century, then claiming independence (Asahan under Muhammad Husain Rahmad Shah) until the Dutch contracts of 1862–1865. The enwiki articles are short and give no date or source for their independence: deferred with Deli to the region close.',
    reason_zh='S3-G02-B8（S141），S128 C125：东岸马来诸国雪冷（1723年自日里分出）、朗加（约1568年，哑鲁一将领所建）与阿沙汉（约1630年，伊斯坎达尔·穆达之子所建），19世纪初以前为亚齐与锡亚之附庸，其后自称独立（阿沙汉在穆罕默德·侯赛因·拉赫马德·沙时），至1862—1865年荷兰之约。英文维基条目甚短，其独立之年代与出处均缺：与日里同暂缓至区域收尾。')
X['indragiri'] = d.add_exclusion(name_en='Indragiri', name_zh='因德拉吉里', start=1500, end=1838, start_precision='circa', region_id=SEA, outcome='defer', related_polity_id=PAG, source='enwiki',
    reason_en='S3-G02-B8 (S141), S128 C125: the Malay kingdom of the Indragiri river, a Minangkabau rantau port in Pires, later a dependency of Malacca and Johor, raided by Jambi (1670, 1673), which recognised Dutch sovereignty in 1838; there is no enwiki article and its rulers and periods of independence could not be read: deferred to the region close.',
    reason_zh='S3-G02-B8（S141），S128 C125：因德拉吉里河之马来王国，皮雷斯记为米南加保域外港口，后为马六甲与柔佛之属地，遭占碑袭击（1670、1673年），1838年承认荷兰主权；无英文维基条目，其君主与独立时期无从读得：暂缓至区域收尾。')
X['taha'] = d.add_exclusion(name_en='Upper Jambi under Sultan Taha', name_zh='塔哈苏丹治下之上占碑', start=1858, end=1904, region_id=SEA, outcome='defer', related_polity_id=JAM, source='locherscholten2003;enwiki',
    reason_en='S3-G02-B8 (S141): Sultan Taha Saifuddin (1855–1904), who refused the new Dutch contract, was deposed by the expedition of 1858, withdrew to Upper Jambi and stayed its de facto ruler, keeping his distance from the Dutch, while "contract sultans" reigned in Lower Jambi; the Resident assumed the sultan\'s authority in 1901, and Taha was killed in 1904 (Locher-Scholten). Whether Upper Jambi passed I1 and I3 as a state of its own (a real recovery under R7) or was a resistance zone could not be decided from the summary read: deferred to the region close.',
    reason_zh='S3-G02-B8（S141）：拒签荷兰新约之塔哈·赛夫丁苏丹（1855—1904年）为1858年之远征所废，退居上占碑，仍为其实际统治者，与荷兰保持距离，下占碑则由“契约苏丹”在位；1901年驻扎官接掌苏丹之权，1904年塔哈被杀（洛赫尔－肖尔滕）。上占碑是否作为独立国家合于I1与I3（依R7属真正之收复）抑或仅为抵抗区，据所读摘要无法判定：暂缓至区域收尾。')
if not A1:
    X['ace_int'] = d.add_exclusion(name_en='Aceh in the interior (1874–1903)', name_zh='内地之亚齐（1874—1903年）', start=1874, end=1903, region_id=SEA, outcome='i3', related_polity_id=ACE, source='enwiki;britannica_aceh',
        reason_en='S3-G02-B8 (S141) D1 b: after the fall of the kraton (1874) and the Dutch annexation, the sultan proclaimed by the Acehnese (1875) led the resistance from Keumala in the interior with the uleebalang and ulama; read as a resistance without a defined, governed territory (I3). He surrendered in 1903.',
        reason_zh='S3-G02-B8（S141）D1 b：王宫陷落（1874年）及荷兰兼并后，亚齐人所立之苏丹（1875年）与乌勒巴朗、乌理玛自内地克马拉领导抵抗；读作无确定、受治理领土之抵抗（I3）。其于1903年投降。')
if not A2:
    X['pal_k'] = d.add_exclusion(name_en='Kingdom of Palembang (before the sultanate)', name_zh='巨港王国（苏丹国以前）', start=1547, end=1659, start_precision='circa', region_id=SEA, outcome='i5_v3', related_polity_id=PAL, source='idwiki;enwiki',
        reason_en='S3-G02-B8 (S141) D2 b: the kingdom of the house of Ki Gede ing Suro at Kuto Gawang (c. 1547–1659), under the overlordship of Demak, Pajang and from 1641 Mataram, read as a Javanese dependency (V3); the sultanate proclaimed in 1659 counts from then.',
        reason_zh='S3-G02-B8（S141）D2 b：基·格德·英·苏罗家族于库托加旺之王国（约1547—1659年），先后在淡目、巴章及1641年起马打兰宗主之下，读作爪哇之附庸（V3）；1659年所宣布之苏丹国自此起算。')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none recorded (rows in notes/review/S3-G02-flag-check.csv)
# ------------------------------------------------------------------ 13. Cliopatria crosswalk (v0.21, checked 2026-11-13)
d.set_crosswalk(PAS, 'Samudera Pasai Sultanate', relation='same', wikidata='Q3284315', note_en='Five snapshots 1272–1520, 8.2–8.7 thousand km²', note_zh='五个快照（1272—1520年），8.2—8.7千平方公里', source='cliopatria')
d.set_crosswalk(ACE, 'Sultanate of Aceh', relation='same', wikidata='Q1061057', note_en='Snapshots 1516–1913 (9.0 to 127.4 thousand km², the larger shapes of 1609–1639 including vassals), with later snapshots (1946–1959) that belong to the province, not the sultanate', note_zh='快照1516—1913年（9.0至127.4千平方公里，1609—1639年之较大形状含藩属），另有属于省份而非苏丹国之晚期快照（1946—1959年）', source='cliopatria')
d.set_crosswalk(JAM, 'Sultanate of Jambi', relation='same', wikidata='Q1679856', note_en='Snapshots 1670–1904, 27.1–27.7 thousand km²; Cliopatria runs past the end of 1833 to Taha\'s death', note_zh='快照1670—1904年，27.1—27.7千平方公里；Cliopatria延至塔哈之死，晚于1833年之终止', source='cliopatria')
d.set_crosswalk(PAL, 'Sultanate of Palembang', relation='same', wikidata='Q3503555', note_en='Snapshots 1459–1821, 54.6–77.0 thousand km²; Cliopatria starts before the kingdom of c. 1547', note_zh='快照1459—1821年，54.6—77.0千平方公里；Cliopatria之起点早于约1547年之王国', source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #18 Benin 1440–1600
#     (a regional power); for the region Malacca, Johor, Banten and Gowa.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice and swidden farming, iron tools and boats: the ordinary technology of the archipelago.', '水稻与刀耕火种、铁器与舟船：群岛之通行技术。')
GUN = g('B', 'Cannon cast locally and from Ottoman gunners; large war galleys.', '本地铸炮并得奥斯曼炮手；大型战船。')
SOC = g('C', 'Nobles, commoners and slaves under adat and sharia; no relief beyond the ordinary.', '依习俗与教法分贵族、平民与奴隶；赈济未逾常例。')
SOCL = g('C', L + 'customary obligations.', LZ + '习俗之义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
PEP = g('B', 'A leading pepper port of the Indian Ocean trade.', '印度洋贸易中之重要胡椒港。')
RT = {}
RT[PAS] = {1267: LL(g('B', 'Gold and pepper port between Bengal and China.', '孟加拉与中国间之黄金胡椒港。'), g('C', 'Local wars with Peureulak and Lamuri.', '与八儿剌、南浡里之地方战争。'),
                    g('B', 'First Muslim court of the archipelago; Arabic tombstones.', '群岛首个穆斯林宫廷；阿拉伯文墓碑。'), g('C', 'A sultan with foreign Muslim officials.', '苏丹与外来穆斯林官员共治。')),
           1326: CC(g('B', 'Gold dirhams; junks to China.', '金第纳尔；赴华之船。'), g('C', 'Attacked Tamiang; looted by Majapahit.', '攻丹绒；遭满者伯夷劫掠。'),
                    g('A', 'Centre of Shafi\'i learning, the hub from which Islam spread in the archipelago (A candidate).', '沙斐仪派学术中心，伊斯兰教由此传播群岛（A候选）。'), g('B', 'Ibn Battuta\'s ordered court and qadis.', '伊本·白图泰所见有序之宫廷与法官。')),
           1406: CC(PEP, g('C', 'Wars with Nagur; Ming protection.', '与那孤儿交战；受明朝保护。'),
                    g('B', 'Islamic scholarship; the Hikayat Raja Pasai.', '伊斯兰学术；《巴赛诸王传》。'), g('B', 'A queen\'s long, stable reign.', '女王长期稳定之统治。')),
           1474: CC(g('C', 'Trade lost to Malacca.', '贸易为马六甲所夺。'), g('C', 'Unable to resist the Portuguese.', '无力抵御葡萄牙人。'),
                    g('B', 'Still a seat of Islamic learning.', '仍为伊斯兰学术之所。'), g('C', 'Rapid and contested successions.', '君位更迭频仍且屡起争夺。'))}
RT[ACE] = {1496: CC(g('C', 'Ports of the northern tip.', '北端诸港。'), g('B', 'Conquered Daya, Pedir and Pasai; fought the Portuguese.', '征服达亚、彼迪与巴赛；与葡萄牙人交战。'),
                    g('C', 'Islam and the heritage of Pasai.', '伊斯兰教与巴赛之遗产。'), g('C', 'A new sultanate of conquered ports.', '由所征服诸港组成之新苏丹国。')),
           1537: CC(PEP, g('B', 'Ottoman-aided sieges of Malacca; conquest of Aru.', '得奥斯曼之助围马六甲；征服哑鲁。'),
                    g('B', 'Islamic learning under Ottoman ties.', '与奥斯曼往来下之伊斯兰学术。'), g('C', 'Orangkaya depose sultans in the 1570s–80s.', '1570—80年代奥朗卡亚屡废苏丹。'), tech=GUN),
           1589: CC(g('B', 'Pepper and tin monopolies; gold coinage.', '胡椒与锡之专营；金币。'), g('A', 'Iskandar Muda\'s fleets conquered Pahang, Kedah and much of Sumatra (A candidate).', '伊斯坎达尔·穆达之舰队征服彭亨、吉打与苏门答腊大部（A候选）。'),
                    g('B', 'Hamzah Fansuri, ar-Raniri; Malay letters.', '哈姆扎·范苏里、拉尼里；马来文学。'), g('B', 'Centralised rule; Adat Meukuta Alam; rotating governors.', '集权统治；《王冠习俗法》；轮换总督。'), tech=GUN),
           1641: CC(PEP, g('C', 'Lost the west coast and peninsular vassals.', '失西海岸与半岛藩属。'),
                    g('B', 'Abdurrauf of Singkil; Malay Qur\'an commentary.', '辛基尔之阿卜杜勒劳夫；马来文古兰经注。'), g('B', 'Queens with an orangkaya council; stable for decades.', '女王与奥朗卡亚会议共治，数十年稳定。')),
           1699: CC(PEP, g('C', 'Civil wars and rival sultans.', '内战与对立苏丹。'),
                    g('C', 'Court Islam; Acehnese identity grows.', '宫廷伊斯兰教；亚齐认同渐强。'), g('C', 'Weak sultans; autonomous uleebalang.', '苏丹势弱；乌勒巴朗自主。')),
           1823: CC(g('B', 'Over half the world\'s pepper.', '产世界胡椒之半以上。'), g('C', 'Southward expansion; then the Dutch invasion.', '向南扩张；继而荷兰入侵。'),
                    g('C', 'Court Islam and hikayat.', '宫廷伊斯兰教与传记文学。'), g('B', 'Tuanku Ibrahim restored royal authority.', '端姑易卜拉欣恢复王权。'))}
if A1:
    RT[ACE][1874] = CC(g('C', 'Pepper ports used to fund resistance.', '以胡椒港收入资助抵抗。'), g('B', 'Held the Dutch to their lines for two decades.', '二十年间使荷兰困守防线。'),
                       g('B', 'Hikayat Prang Sabi: the literature of holy war.', '《圣战传》：圣战文学。'), g('C', 'A court in the interior; power with uleebalang and ulama.', '内地之王廷；权在乌勒巴朗与乌理玛。'))
RT[PAG] = {1347: LL(g('B', 'Highland gold controlled and traded.', '掌控并输出高地黄金。'), g('C', L + 'Adityawarman\'s earlier campaigns for Majapahit.', LZ + '阿迭多跋摩早年为满者伯夷征战。'),
                    g('B', 'Tantric kingship; Sanskrit and Old Malay inscriptions.', '密教王权；梵文与古马来文铭文。'), g('C', 'A maharaja with an embryonic court.', '王中王与初具规模之宫廷。')),
           1375: LL(g('C', L + 'gold of the highlands.', LZ + '高地黄金。'), g('C', L + 'remembered war with Majapahit (1409).', LZ + '传说中与满者伯夷之战（1409年）。'),
                    g('C', L + 'the tambo.', LZ + '传说（tambo）。'), g('C', L + 'the three kings take shape.', LZ + '三王制形成。')),
           1500: LL(g('C', 'Gold exported through the rivers.', '黄金经诸河输出。'), g('C', 'Lost the rantau ports to Aceh and Malacca.', '域外诸港为亚齐与马六甲所夺。'),
                    g('B', 'Adat and Islam: the Minangkabau order.', '习俗与伊斯兰教：米南加保秩序。'), g('B', 'Rajo tigo selo with self-governing nagari.', '三王共坐与自治之纳加里。')),
           1666: CC(g('C', 'Gold trade with the VOC at Padang.', '与巴东之公司之黄金贸易。'), g('C', 'No wars of its own recorded.', '无自身战事之记载。'),
                    g('B', 'Prestige across the Malay world (Negeri Sembilan).', '声望及于马来世界（森美兰）。'), g('C', 'Power divided between Suruaso and Sungai Tarab.', '苏鲁阿索与双溪塔拉布分权。')),
           1803: CC(g('D', 'The highlands wrecked by the Padri war.', '高地毁于巴德利战争。'), g('D', 'Could not defend its court.', '不能守其王廷。'),
                    g('C', 'Adat against the Padri reformists.', '习俗派对抗巴德利改革派。'), g('D', 'Royal family killed; the king in flight.', '王族被杀；国王出逃。'))}
RT[JAM] = {1615: CC(PEP, g('C', 'Took Tungkal from Johor.', '自柔佛夺取东卡尔。'), g('C', 'Javanised court culture.', '爪哇化之宫廷文化。'), g('C', 'An elected sultan and crown prince.', '推选之苏丹与王储。')),
           1642: CC(g('B', 'Pepper exports under the VOC contract.', '依公司之约输出胡椒。'), g('C', 'Under Mataram\'s protection.', '受马打兰保护。'), g('C', 'Javanese court style.', '爪哇式宫廷。'), g('C', 'A vassal court with its own rulers.', '有己之君主之藩属宫廷。')),
           1663: CC(g('C', 'Trade wrecked by the war at sea.', '贸易毁于海上战争。'), g('B', 'Sacked Johor\'s capital (1673).', '攻破柔佛都城（1673年）。'), g('C', 'Makassarese refugees at court.', '宫廷收容望加锡流亡者。'), g('C', 'Factional quarrels with the Makassarese.', '与望加锡人之派系纷争。')),
           1688: CC(g('C', 'Declining downstream trade.', '下游贸易衰落。'), g('C', 'No wars of its own recorded.', '无自身战事之记载。'), g('C', 'Javanese court style.', '爪哇式宫廷。'), g('D', 'Split between two princes.', '二王子分治。')),
           1708: CC(g('C', 'Upstream gold and pepper; stagnant port.', '上游黄金胡椒；港口停滞。'), g('C', 'Drove out the VOC post (1768–1770).', '逐公司商馆（1768—1770年）。'), g('C', 'Malay and Javanese court culture.', '马来与爪哇宫廷文化。'), g('C', 'Elective monarchy; highlands drifting away.', '推选君主制；高地渐离。'))}
RT[PAL] = {1659: CC(g('B', 'Pepper port of south Sumatra.', '南苏门答腊之胡椒港。'), g('C', 'Wars with Jambi; sacked by the VOC.', '与占碑交战；遭公司攻破。'), g('C', 'Javanese court culture.', '爪哇宫廷文化。'), g('C', 'New sultanate beside the VOC fort.', '公司堡垒旁之新苏丹国。')),
           1724: CC(g('B', 'Bangka tin under the sultan\'s monopoly.', '苏丹专营之邦加锡矿。'), g('C', 'No major wars.', '无重大战事。'), g('B', 'Al-Palimbani; mosques and kraton.', '巴林班尼；清真寺与王城。'), g('B', 'Stable reigns; a brick kraton.', '统治稳定；砖砌王城。')),
           1803: CC(g('C', 'Tin and pepper; Bangka lost (1812).', '锡与胡椒；失邦加（1812年）。'), g('B', 'Repulsed the Dutch expedition of 1819.', '击退1819年荷兰远征。'), g('C', 'Court culture continued.', '宫廷文化延续。'), g('C', 'Rival sultans backed by foreigners.', '外国所支持之对立苏丹。'))}
if A2:
    RT[PAL][1547] = LL(g('C', 'River trade of the Musi.', '穆西河贸易。'), g('C', L + 'local wars.', LZ + '地方战事。'), g('C', 'Javanese court tradition.', '爪哇宫廷传统。'), g('C', 'A pangeran under nominal Javanese overlordship.', '名义上受爪哇宗主之亲王。'))
    RT[PAL][1588] = CC(g('B', 'Pepper drew Chinese and European buyers.', '胡椒吸引华人与欧洲买家。'), g('C', 'Raided by the Dutch (1596); fought the VOC (1659).', '遭荷兰袭击（1596年）；与公司交战（1659年）。'), g('C', 'Javanese court tradition.', '爪哇宫廷传统。'), g('C', 'Short reigns; tribute to Mataram.', '在位短暂；纳贡马打兰。'))
RT[SIA] = {1723: CC(g('C', 'River trade of the Siak.', '锡亚河贸易。'), g('B', 'Fought the Bugis and destroyed the Guntung garrison.', '与武吉斯人交战并歼关丹守军。'), g('C', 'Malay court; Syair Perang Siak.', '马来宫廷；《锡亚战争诗》。'), g('C', 'A claimant\'s new kingdom.', '王位争夺者所建之新王国。')),
           1761: CC(g('B', 'Interior trade via Pekanbaru.', '经北干巴鲁之内陆贸易。'), g('B', 'Raja Ismail\'s sea raids to Bangka.', '拉惹伊斯迈尔袭掠远及邦加。'), g('C', 'Malay court culture.', '马来宫廷文化。'), g('C', 'Disputed successions.', '继承之争。')),
           1784: CC(g('B', 'Control of the east-coast trade routes.', '控制东岸商路。'), g('B', 'Twelve dependencies on the east coast.', '东岸十二属地。'), g('C', 'Arab-descended court; Islamic learning.', '阿拉伯裔宫廷；伊斯兰学术。'), g('B', 'Overlord of the east coast.', '东岸之宗主。')),
           1827: CC(g('C', 'Trade shrinking with the dependencies.', '随属地流失贸易萎缩。'), g('C', 'Dependencies broke away.', '属地纷纷脱离。'), g('C', 'Malay court culture.', '马来宫廷文化。'), g('C', 'Internal strife.', '内乱。'))}
RT[LAM] = {1292: LL(g('C', 'Brazilwood, camphor and a monsoon harbour.', '苏木、樟脑与季风港。'), g('C', 'Wars with Samudera.', '与苏木都剌交战。'), g('C', L + 'travellers\' tales.', LZ + '行旅传闻。'), g('C', 'A small port kingdom.', '小港国。')),
           1409: LL(g('C', 'Lakawood and a staging port.', '降真香与中转港。'), g('C', L + 'no wars recorded.', LZ + '无战事记载。'), g('C', 'Muslim court; inscribed tombstones.', '穆斯林宫廷；有铭文之墓碑。'), g('C', 'Maliks and sultans.', '马利克与苏丹。'))}
RT[ARU] = {1282: LL(g('C', 'Camphor, benzoin and forest produce.', '樟脑、安息香与林产。'), g('C', L + 'attacked by Majapahit.', LZ + '遭满者伯夷攻击。'), g('C', L + 'Karo and Malay customs.', LZ + '卡罗与马来习俗。'), g('C', 'A coastal king.', '沿海之王。')),
           1411: CC(g('C', 'Slave market and piracy; not a great entrepôt.', '奴隶市场与海盗；非大商埠。'), g('B', 'A maritime power with Orang Laut fleets.', '拥海人船队之海上强国。'), g('C', 'Court Islam and Malay etiquette.', '宫廷伊斯兰教与马来礼仪。'), g('C', 'Malay-titled rulers over Karo lands.', '有马来称号之君统治卡罗之地。')),
           1539: CC(g('D', 'Cut off from the sea trade.', '与海上贸易隔绝。'), g('C', 'Held out with Johor\'s help.', '得柔佛之助坚守。'), g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'A queen\'s court at Deli Tua.', '德里土亚之女王宫廷。'))}
RSRC = {PAS: 'enwiki;zhwiki', ACE: 'enwiki;britannica_aceh', PAG: 'enwiki;idwiki', JAM: 'enwiki;locherscholten2003', PAL: 'enwiki;britannica_palembang', SIA: 'enwiki;idwiki', LAM: 'enwiki;zhwiki', ARU: 'enwiki;zhwiki'}
for pid in B8:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B8:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
import nominal_labels
for pid in B8:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
