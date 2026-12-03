"""S146 — S3-G02-C: Southeast Asia (G02) region close. PROPOSED 2026-11-14. Report notes/sessions/2026-11-14-S146-G02-close.md.
Template: changes/S145_G02_B11.py (administrations) and changes/S126_G01_close.py (region close).

Main step: the retrospective administrations fill for every G01 and G02 polity treated before S3-G02-B11 (W10, standards v1.46 §7b
D13, S144a): one row per non-polity territory in each gap and dependency gap, and after each end (or before each start) until a
polity in the data governs the land again. Sized under W6 as one sub-step (about 140 rows with the recommended switches, against
the 250-row limit; no split).

Switches (recommendation first; see the report):
  D1 International administrations (UNTEA 1962–1963, UNTAC 1992–1993, UNTAET 1999–2002): 'a' rows with no administering polity
     (standards v1.47, schema v1.14; run notes/scripts/s146_apply_v147.py first) | 'b' no rows (the UN periods stay in notes and
     in the record X0304).
  D2 Native states under colonial contracts (the Dutch zelfbesturen and the Moro sultanates under Spain and the United States,
     whose polities end under R7 but whose houses ruled on under a resident): 'a' one protectorate row each, with the native
     polity (as Annam, Cambodia and the Shan States in S145) | 'b' none: the colony rows cover them, the native rule in their notes.
  D3 Occupations and client states over the land of a polity that lives on (Manchukuo, Mengjiang, the Japanese-sponsored Chinese
     governments, the Russian and Soviet occupations of Manchuria): 'a' rows (as the records X0037, X0038, X0180 and S144a's
     example of Manchukuo) | 'b' none (W10's letter: only gaps, ends and starts).
  D4 Event types for crises, elections and atrocities (S145): 'a' a family evt.economic with the type evt.economic_crisis, and the
     types evt.election and evt.mass_atrocity under evt.political; four events left out in S145 are added and the Cambodian
     genocide is retyped | 'b' no new types.

Not switches: F1 the State of Cambodia flag file renamed on Commons (S145 fetch); F2 build.py's STANDARDS_VERSION, left at 1.45
by S144a (1.46, or 1.47 under D1 a).

Run from the repo root (notes/ beside repo/):
    [D1 a only]  python ../notes/scripts/s146_apply_v147.py .
    python changes/S146_G02_close.py      then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4')
SW = {k: os.environ.get(f'S146_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S146')
DATE = '2026-11-14'
W = 'enwiki'

# administering and native polities
UK, USA, JPN, NL, DRP, BAT, FEMP, POR, PREP, CAST, SREP, SPAIN, FR3, GER, RUS, USSR, ROC, AUS, EDO, THA, SIAM, IDN = (
    'P00859', 'P00895', 'P01032', 'P00950', 'P00812', 'P00905', 'P00920', 'P00528', 'P01059', 'P00579', 'P01036', 'P01037',
    'P01033', 'P01035', 'P00600', 'P01087', 'P01062', 'P01049', 'P00816', 'P01102', 'P00899', 'P01141')
YUAN, TOUNGOO, ACEH, EHAN, TANG, TIBEMP, XIONGNU, SILLA, LIAO, JIN, NQI, NWEI, WWEI, NZHOU = (
    'P00603', 'P00746', 'P00755', 'P00147', 'P00266', 'P00265', 'P00120', 'P00139', 'P00390', 'P00507', 'P00243', 'P00190',
    'P00239', 'P00253')
SPN = [CAST, SREP, SPAIN]                     # the Spanish monarchy to 1873, the First Republic, the Restoration kingdom
DUTCH_VOC = [DRP, BAT]                        # the VOC's sovereign: the Dutch Republic, then the Batavian Republic
DUTCH = [NL, FEMP]                       # the Dutch East Indies: the Kingdom of the Netherlands (1813–), before it the
                                              # French Empire (the Batavian Commonwealth and the Kingdom of Holland are no polities)

# ------------------------------------------------------------------ sources (independent references read for this session)
for args in [
        ('britannica_dutch_east_indies', 'Encyclopaedia Britannica, "Dutch East Indies" and "Indonesia: The Dutch colonial state"', 'https://www.britannica.com/place/Dutch-East-Indies', DATE,
         'Read through a search extract: the VOC\'s possessions were taken over by the Dutch state on 1 January 1800 (the company dissolved in 1799); British rule of Java 1811–1816; sovereignty transferred to Indonesia on 27 December 1949, except western New Guinea'),
        ('britannica_straits_settlements', 'Encyclopaedia Britannica, "Straits Settlements"', 'https://www.britannica.com/place/Straits-Settlements', DATE,
         'Read through a search extract: Penang, Malacca and Singapore grouped in 1826 under the East India Company, a crown colony from 1 April 1867, dissolved in 1946 (Singapore a separate colony; Penang and Malacca to the Malayan Union)')]:
    d.add_source(*args)

# ------------------------------------------------------------------ F1, F2 (not switches)
d.set_flag('P01647', 1989, commons_file='Flag of the State of Cambodia (1989–1992).svg', source=W,
           reason='the Commons file was renamed (fetch_media.py, 2026-11-14: redirect from "Flag of the State of Cambodia.svg"); same image')
for m in d.t['media']:          # the licence row fetch_media.py read through the redirect belongs to the new name (same sha1)
    if m['commons_file'] == 'Flag of the State of Cambodia.svg':
        m['commons_file'] = 'Flag of the State of Cambodia (1989–1992).svg'
        d._touch('media'); d._note('set_media', m['commons_file'], 'renamed from "Flag of the State of Cambodia.svg" (Commons move; metadata unchanged)', W)
# F3: Pahang Sultanate -> Johor merged_into 1623 falls outside Pahang's span (1470–1617; V10): no start, as for successions across a gap
d.delete_relation('P00738', 'P00785', 'merged_into', '1623', reason='year outside the span of P00738 (V10)', source=W)
d.add_relation('P00738', 'P00785', 'merged_into', source=W,
               note_en='After the Acehnese conquest of Pahang (1617), its throne was joined to Johor\'s (1623).',
               note_zh='亚齐征服彭亨（1617年）后，其王位并入柔佛（1623年）。')
if not A1:      # under D1 a, notes/scripts/s146_apply_v147.py sets 1.47
    p = os.path.join('scripts', 'build.py')
    s = open(p, encoding='utf-8').read()
    s = s.replace("SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.13', '1.45', '2.1'",
                  "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.13', '1.46', '2.1'")
    open(p, 'w', encoding='utf-8', newline='').write(s)

# ------------------------------------------------------------------ administrations (W10, standards v1.46 §7b D13)
ROWS = []          # (switch or '', name_en, name_zh, type, start, end, admins, codes, source, note_en, note_zh, native, certainty, wikidata)


def R(sw, en, zh, typ, s, e, admins, codes, nen, nzh, native='', cert='certain', wd='', src=W, sp='', ep=''):
    ROWS.append((sw, en, zh, typ, s, e, admins, codes, src, nen, nzh, native, cert, wd, sp, ep))

# ================================================================== G01 East Asia
# --- dependency gaps (protectorate: counted to the overlord, as §7b counts dependency gaps)
R('', 'Protectorate of the Western Regions (Eastern Han, 91–107)', '西域都护府（东汉，91—107年）', 'protectorate', 91, 107, [EHAN], 'CHN',
  'Ban Chao\'s protectorate-general over the Tarim states from 91, when the Han levied the kings\' troops and installed rulers, until the protectorate was abandoned (107): the dependency gaps of Khotan (P01473), Kucha (P01474) and Shanshan (P01475). The earlier Han protectorate (60 BCE–23, 74–76) is recorded X0065.',
  '班超自91年起之西域都护府，汉廷征发诸国兵并废立其王，至107年罢都护：于阗（P01473）、龟兹（P01474）与鄯善（P01475）之依附中断。此前之汉代都护（前60—23年、74—76年）记为X0065。')
R('', 'Khotan under the Anxi Protectorate', '安西都护府治下之于阗', 'protectorate', 648, 790, [TANG], 'CHN',
  'Khotan as one of the Four Garrisons of the Tang Anxi Protectorate from 648, its Viśa kings invested and kept in place (Tibetan rule 670–692 and the later years are part of the same dependency gap), until the Tibetan conquest of the Tarim (c. 790).',
  '自648年起于阗为唐安西都护府四镇之一，尉迟氏国王受册封而留任（670—692年吐蕃统治亦属同一依附中断），至吐蕃征服塔里木（约790年）。', native='P01473', cert='probable', ep='circa')
R('', 'Khotan under the Tibetan Empire', '吐蕃治下之于阗', 'protectorate', 790, 842, [TIBEMP], 'CHN',
  'Tibetan rule over Khotan from about 790, the Viśa kings remaining, until the break-up of the Tibetan Empire after Langdarma (842); the local Tibetan commanders held on until Khotan\'s restoration (851), not entered separately.',
  '约790年起吐蕃统治于阗，尉迟氏国王仍在，至朗达玛之后吐蕃帝国瓦解（842年）；其后吐蕃地方将领据守至于阗复国（851年），不另列。', native='P01473', cert='probable', sp='circa')
R('', 'Goryeo under the Yuan', '元朝治下之高丽', 'protectorate', 1270, 1356, [YUAN], 'KOR;PRK',
  'The Yuan dependency of Goryeo (P00392): kings married to Yuan princesses, Yuan resident officials (darughachi) and the Branch Secretariat for the Eastern Campaigns (Zhengdong xingsheng), the Yuan conducting its foreign relations and deposing its kings, until Gongmin\'s restoration of full independence (1356).',
  '高丽（P00392）之元朝依附期：国王尚元朝公主，元廷派驻达鲁花赤并设征东行省，元廷掌其外交并屡次废立其王，至恭愍王恢复完全独立（1356年）。', native='P00392')
R('', 'Guge under the Sakya and the Yuan', '萨迦与元朝治下之古格', 'protectorate', 1277, 1363, [YUAN], 'CHN;IND',
  'Ngari under Sakya and Yuan rule (the dependency gap of Guge, P01532) until the kingdom grew strong again as the Yuan and its Sakya protégés declined (1363).',
  '阿里在萨迦与元朝统治下（古格P01532之依附中断），至元朝及其所扶持之萨迦衰落、古格重新强盛（1363年）。', native='P01532', cert='probable')
# --- client states and protected states recorded i2 (S86–S125 records)
R('', 'Southern Xiongnu', '南匈奴', 'protectorate', 48, 216, [EHAN], 'CHN;MNG',
  'The southern tribes that submitted to the Han in 48, with a Han envoy and troops at the chanyu\'s court from 50 (recorded i2_t1, X0040); after the Xiongnu (P00120) ended (91) their land stayed under Han protection until Cao Cao divided them into five divisions (216).',
  '48年归附汉朝之南部诸部，自50年使匈奴中郎将率兵驻单于庭（记为i2_t1，X0040）；匈奴（P00120）终结（91年）后其地仍受汉保护，至曹操分其众为五部（216年）。', cert='probable')
R('', 'Han of Lu Fang', '卢芳之汉', 'client_state', 29, 36, [XIONGNU], 'CHN',
  'Lu Fang, set up as Emperor of Han by the Xiongnu shanyu, held the northern frontier commanderies of the fallen Xin (P00144) with Xiongnu backing until he fled to the Xiongnu (36) (recorded i2_t3, X0053).',
  '卢芳为匈奴单于立为汉帝，在匈奴支持下据有已亡之新朝（P00144）北边诸郡，至36年逃入匈奴（记为i2_t3，X0053）。', cert='probable')
R('', 'Wudu, Wuxing and Yinping', '武都、武兴与阴平', 'protectorate', 443, 580, [NWEI, WWEI, NZHOU], 'CHN',
  'The Yang house of Chouchi (P01362) held its frontier fortresses as generals and governors invested by Northern Wei, then Western Wei and Northern Zhou, after Chouchi was made a garrison (443), until Northern Zhou abolished the last of them (580) (recorded i2_t1, X0043).',
  '仇池（P01362）为北魏改为镇（443年）后，杨氏以北魏、西魏、北周所授将军、刺史之职据守边地城戍，至北周废其末支（580年）（记为i2_t1，X0043）。', cert='probable')
R('', 'Liang of Xiao Zhuang', '萧庄之梁', 'client_state', 558, 560, [NQI], 'CHN',
  'Wang Lin, refusing the Chen, enthroned the Liang prince Xiao Zhuang, sent back from Northern Qi, at Yingzhou (558) under Northern Qi protection, after the Liang (P00233) ended (557); defeated by the Chen (560) (recorded i2_t3, X0045).',
  '梁（P00233）亡（557年）后，王琳拒陈，于郢州拥立北齐遣还之梁宗室萧庄（558年），受北齐保护；560年为陈所败（记为i2_t3，X0045）。', cert='probable')
R('', 'Goguryeo of An Seung (Bodeok)', '安胜之高句丽（报德）', 'client_state', 670, 683, [SILLA], 'PRK;KOR',
  'After the fall of Goguryeo (P00141, 668), Geom Mojam enthroned An Seung at Hanseong (670); Silla recognised him as King of Goguryeo and from 674 as King of Bodeok at Iksan, until it absorbed the kingdom (683) (recorded i2_t3, X0041).',
  '高句丽（P00141）亡（668年）后，剑牟岑于汉城拥立安胜（670年）；新罗册其为高句丽王，674年起为益山之报德王，至683年并其国（记为i2_t3，X0041）。', cert='probable')
R('', 'Dongdan', '东丹国', 'client_state', 926, 936, [LIAO], 'CHN;PRK;RUS',
  'Abaoji made conquered Balhae (P00298) the kingdom of Dongdan under his eldest son Yelü Bei (926); its court was moved to Liaoyang (928) and its autonomy ended after Yelü Bei fled to Later Tang (930, absorbed by 936) (recorded i2_t3, X0141).',
  '阿保机将所灭之渤海（P00298）改为东丹国，以长子耶律倍为王（926年）；928年迁其都于辽阳，耶律倍投奔后唐（930年）后自治渐废，至936年并入（记为i2_t3，X0141）。', cert='probable')
R('', 'Da Chu (Zhang Bangchang)', '大楚（张邦昌）', 'client_state', 1127, 1127, [JIN], 'CHN',
  'The Jin made the Song minister Zhang Bangchang emperor of Chu at Kaifeng after taking the two Song emperors (third month of 1127); he abdicated when the Jin withdrew, after 33 days (recorded i2_t3, X0128).',
  '金人掳宋二帝后立宋臣张邦昌为楚帝于开封（1127年三月）；金军北撤后三十三日即退位（记为i2_t3，X0128）。')
R('', 'Da Qi (Liu Yu)', '大齐（刘豫）', 'client_state', 1130, 1137, [JIN], 'CHN',
  'A buffer state created by the Jin on the former Northern Song (P00426) lands south of the Yellow River, with Liu Yu as emperor (1130), abolished by the Jin (1137) (recorded i2_t3, X0036).',
  '金于原北宋（P00426）黄河以南之地所立缓冲国，以刘豫为帝（1130年），1137年为金所废（记为i2_t3，X0036）。')
# --- Taiwan before Tungning, Ryukyu after 1609
R('', 'Dutch Formosa', '荷属台湾', 'colony', 1624, 1662, [DRP], 'TWN',
  'The Dutch East India Company\'s colony in south-western Taiwan from Fort Zeelandia (1624), extended to the north after 1642, until Koxinga took it (Fort Zeelandia surrendered February 1662; Kingdom of Tungning, P00826).',
  '荷兰东印度公司以热兰遮城为中心之台湾西南部殖民地（1624年），1642年后扩及北部，至郑成功攻取（1662年2月热兰遮城投降；东宁王国，P00826）。', wd='Q699446')
R('', 'Spanish Formosa', '西属台湾', 'colony', 1626, 1642, [CAST], 'TWN',
  'The Spanish colony at Keelung and Tamsui in northern Taiwan, governed from Manila, until the Dutch took it (1642).',
  '西班牙于台湾北部基隆与淡水之殖民地，由马尼拉管辖，至1642年为荷兰人所夺。', wd='Q74049')
R('', 'Ryukyu Kingdom under Satsuma', '萨摩藩治下之琉球王国', 'protectorate', 1609, 1879, [EDO, JPN], 'JPN',
  'After the Shimazu invasion (1609) the kings at Shuri ruled under Satsuma\'s control of their trade and diplomacy, the tribute to China continuing (the dynasty\'s nominal continuation, native polity P00710); the Ryukyu Domain of the Empire of Japan from 1872 until the annexation as Okinawa Prefecture (1879). The Amami islands were annexed to Satsuma in 1609.',
  '岛津入侵（1609年）后，首里之国王在萨摩控制其贸易与外交下统治，对华朝贡仍续（王朝之名义延续，本土政权P00710）；1872年起为日本帝国之琉球藩，至1879年改为冲绳县。奄美诸岛于1609年并入萨摩。', native='P00710')
# --- Qing coast and Korea: leased territories and colonies after the end of the Qing (1912) and of Joseon (1905)
R('', 'Portuguese Macau (settlement under Chinese sovereignty)', '葡萄牙人居留之澳门（中国主权下）', 'leased_territory', 1557, 1887, [POR], 'CHN',
  'The Portuguese settlement at Macau from 1557, paying ground rent to the Ming and Qing, who kept jurisdiction until Ferreira do Amaral expelled the Chinese officials (1849), until the Sino-Portuguese Treaty of Peking (1887).',
  '自1557年起葡萄牙人居留澳门，向明清缴纳地租，中国保有管辖权至亚马留驱逐中国官员（1849年），至1887年中葡和好通商条约。', cert='probable')
R('', 'Portuguese Macau', '葡属澳门', 'colony', 1887, 1999, [POR, PREP], 'CHN',
  'Under Portuguese administration by the Treaty of Peking (1887), an overseas province from 1951 and Chinese territory under Portuguese administration from 1976, until its handover to the People\'s Republic of China (20 December 1999).',
  '依1887年条约归葡萄牙管治，1951年起为海外省，1976年起为葡萄牙管治下之中国领土，至1999年12月20日移交中华人民共和国。', wd='Q3916279')
R('', 'British Hong Kong', '英属香港', 'colony', 1841, 1997, [UK], 'CHN',
  'Hong Kong Island occupied in 1841 (ceded 1842), Kowloon added in 1860 and the New Territories leased in 1898; a Crown colony, then a dependent territory from 1983, until the handover to the People\'s Republic of China (1 July 1997). The Japanese occupation (1941–1945) is a separate row.',
  '1841年占领香港岛（1842年割让），1860年增九龙，1898年租借新界；为英国直辖殖民地，1983年起为属土，至1997年7月1日移交中华人民共和国。日占时期（1941—1945年）另列一行。', wd='Q1054923')
R('', 'Japanese occupation of Hong Kong', '香港日占时期', 'military_occupation', 1941, 1945, [JPN], 'CHN',
  'From the British surrender (25 December 1941) to the Japanese surrender (August 1945), governed by a Japanese governor-general.',
  '自英军投降（1941年12月25日）至日本投降（1945年8月），由日本总督统治。', wd='Q701967')
R('', 'Russian Dalian (Kwantung Oblast)', '俄属关东州（旅大租借地）', 'leased_territory', 1898, 1905, [RUS], 'CHN',
  'Port Arthur and Dalny on the Liaodong peninsula, leased by the Qing to Russia under the Pavlov agreement (1898) until the Russo-Japanese War transferred the lease to Japan (1905).',
  '辽东半岛之旅顺与大连，依1898年旅大租地条约租予俄国，至日俄战争后租借权转归日本（1905年）。', wd='Q7382031')
R('', 'Kwantung Leased Territory', '关东州', 'leased_territory', 1905, 1945, [JPN], 'CHN',
  'The southern tip of the Liaodong peninsula with Port Arthur and Dairen, leased by Japan from 1905 (the Treaty of Portsmouth) until the Soviet occupation (August 1945).',
  '辽东半岛南端，含旅顺与大连，自1905年（朴次茅斯条约）由日本租借，至苏军占领（1945年8月）。', wd='Q678658')
R('', 'Weihaiwei', '英属威海卫', 'leased_territory', 1898, 1930, [UK], 'CHN',
  'A British leased territory of about 750 km² from 1898, returned to the Republic of China on 1 October 1930.',
  '自1898年起英国租借，面积约750平方公里，1930年10月1日交还中华民国。', wd='Q15939896')
R('', 'Kiautschou Bay Leased Territory', '胶州湾租借地', 'leased_territory', 1898, 1914, [GER], 'CHN',
  'A German leased territory of 552 km² round Tsingtao from 1898 until the Japanese siege (November 1914).',
  '自1898年起德国租借青岛一带，面积552平方公里，至日军围攻（1914年11月）。', wd='Q675321')
R('', 'Japanese occupation of Tsingtao', '日本占领青岛', 'military_occupation', 1914, 1922, [JPN], 'CHN',
  'Japan took Tsingtao and the leased territory in the siege of 1914 and held them until the settlement of the Shandong question at the Washington Conference returned them to China (December 1922).',
  '日本于1914年围攻中取得青岛及租借地，至华盛顿会议解决山东问题后交还中国（1922年12月）。')
R('', 'Guangzhouwan', '广州湾', 'leased_territory', 1898, 1945, [FR3], 'CHN',
  'A French leased territory on the Leizhou peninsula administered by French Indochina from 1898 (under the Vichy French State 1940–1944, not a polity), occupied by Japan from February 1943, and returned to the Republic of China in 1945.',
  '雷州半岛之法国租借地，自1898年由法属印度支那管辖（1940—1944年属维希法国政府，非政权），1943年2月起为日本占领，1945年交还中华民国。', wd='Q1506615')
R('', 'Japanese occupation of Guangzhouwan', '日本占领广州湾', 'military_occupation', 1943, 1945, [JPN], 'CHN',
  'Japanese forces occupied the French leased territory in February 1943 and held it until the surrender (August 1945).',
  '日军于1943年2月占领法国租借地，至投降（1945年8月）。', cert='probable')
R('', 'Taiwan under Japanese rule', '台湾日治时期', 'colony', 1895, 1945, [JPN], 'TWN',
  'Taiwan and the Penghu Islands, ceded by the Qing in the Treaty of Shimonoseki (1895), ruled by a Japanese governor-general until the surrender (October 1945), when the Republic of China (P01062) took over.',
  '台湾与澎湖依马关条约（1895年）由清朝割让，由日本台湾总督统治，至日本投降（1945年10月），由中华民国（P01062）接收。', wd='Q137816')
R('', 'Japanese protectorate of Korea', '日本保护下之韩国', 'protectorate', 1905, 1910, [JPN], 'KOR;PRK',
  'By the Japan–Korea Treaty of 17 November 1905 Japan took over Korea\'s foreign relations and set up a resident-general (Itō Hirobumi); the Korean Empire\'s nominal continuation (native polity P00681) until the annexation (29 August 1910).',
  '依1905年11月17日日韩协约，日本接管韩国外交并设统监（伊藤博文）；为大韩帝国之名义延续（本土政权P00681），至1910年8月29日日韩合并。', native='P00681')
R('', 'Korea under Japanese rule (Chōsen)', '朝鲜日治时期', 'colony', 1910, 1945, [JPN], 'KOR;PRK',
  'Annexed on 29 August 1910 and ruled by a governor-general until the surrender of August 1945, when the peninsula was divided into Soviet and American occupation zones.',
  '1910年8月29日被吞并，由朝鲜总督府统治，至1945年8月日本投降，半岛分为苏美两个占领区。', wd='Q503585')
R('', 'United States Army Military Government in Korea', '驻朝鲜美国陆军司令部军政厅', 'occupation_zone', 1945, 1948, [USA], 'KOR',
  'The American zone south of the 38th parallel from 9 September 1945 until the proclamation of the Republic of Korea (P01132) on 15 August 1948.',
  '自1945年9月9日起北纬38度线以南之美国占领区，至1948年8月15日大韩民国（P01132）成立。', wd='Q484104')
R('', 'Soviet Civil Administration in Korea', '苏联驻朝鲜民政局', 'occupation_zone', 1945, 1948, [USSR], 'PRK',
  'The Soviet zone north of the 38th parallel from 24 August 1945, governing with the Provisional People\'s Committee for North Korea from 1946, until the proclamation of the Democratic People\'s Republic of Korea (P01131) on 9 September 1948.',
  '自1945年8月24日起北纬38度线以北之苏联占领区，1946年起与北朝鲜临时人民委员会共同治理，至1948年9月9日朝鲜民主主义人民共和国（P01131）成立。', wd='Q15242873')
# --- Japan 1945–1952 and the islands held after 1952; the South Seas Mandate
R('', 'Allied occupation of Japan', '同盟国军事占领日本', 'military_occupation', 1945, 1952, [USA, UK, AUS], 'JPN',
  'Japan under the Supreme Commander for the Allied Powers (SCAP, MacArthur) from the surrender (2 September 1945), with the British Commonwealth Occupation Force, until the Treaty of San Francisco took effect (28 April 1952; Japan, P01127).',
  '自日本投降（1945年9月2日）起由盟军最高司令官（麦克阿瑟）治理，英联邦占领军参与，至旧金山和约生效（1952年4月28日；日本，P01127）。', wd='Q696251')
R('', 'United States administration of the Ryukyu Islands', '美国治理琉球群岛', 'military_occupation', 1945, 1972, [USA], 'JPN',
  'The United States Military Government of the Ryukyu Islands (1945–1950) and the Civil Administration (USCAR, 1950–1972), with the Government of the Ryukyu Islands from 1952, until the reversion of Okinawa (15 May 1972); the Tokara Islands returned in 1952 and the Amami Islands in 1953.',
  '美国琉球列岛军政府（1945—1950年）与琉球列岛美国民政府（1950—1972年），1952年起有琉球政府，至冲绳归还（1972年5月15日）；吐噶喇列岛于1952年、奄美群岛于1953年归还。')
R('', 'United States administration of the Bonin and Volcano Islands', '美国治理小笠原与火山列岛', 'military_occupation', 1945, 1968, [USA], 'JPN',
  'Held by the United States Navy after the battle of Iwo Jima (1945), the Japanese inhabitants kept away, until the return to Japan (26 June 1968).',
  '硫磺岛战役（1945年）后由美国海军控制，日本居民不得返回，至1968年6月26日归还日本。', cert='probable')
R('', 'South Seas Mandate', '南洋群岛', 'mandate', 1920, 1945, [JPN], 'FSM;PLW;MHL',
  'The former German islands of Micronesia, occupied by Japan in 1914 and held as a League of Nations mandate from 1920 (governed from Koror), until the American conquest (1944–1945).',
  '原德属密克罗尼西亚诸岛，1914年为日本占领，1920年起为国际联盟委任统治地（治所在科罗尔），至美军攻占（1944—1945年）。', wd='Q718763')
R('', 'United States military government of Micronesia', '美国在密克罗尼西亚之军政', 'military_occupation', 1944, 1947, [USA], 'FSM;PLW;MHL',
  'The United States Navy governed the islands taken from Japan (from 1944) until the trusteeship agreement (18 July 1947).',
  '美国海军治理自日本夺取之诸岛（1944年起），至托管协定（1947年7月18日）。', cert='probable')
R('', 'Trust Territory of the Pacific Islands', '太平洋群岛托管地', 'trust_territory', 1947, 1994, [USA], 'FSM;MHL;PLW;USA',
  'A United Nations strategic trust territory administered by the United States from 1947; the Marshall Islands and the Federated States of Micronesia became freely associated states in 1986, the Northern Marianas a US commonwealth, and Palau independent in 1994.',
  '1947年起由美国管理之联合国战略托管地；马绍尔群岛与密克罗尼西亚联邦于1986年成为自由联系国，北马里亚纳为美国自治邦，帕劳于1994年独立。', wd='Q129237')
# --- Mongolia and Xinjiang
R('', 'Chinese occupation of Outer Mongolia', '中国占领外蒙古', 'military_occupation', 1919, 1921, [ROC], 'MNG',
  'The Beiyang troops under Xu Shuzheng occupied Urga and forced the cancellation of autonomy (October–November 1919): the gap of the Bogd Khanate (P01061), until Ungern-Sternberg\'s forces routed the Chinese garrison (February–March 1921).',
  '徐树铮所率北洋军占领库伦并迫使撤销自治（1919年10—11月）：博克多汗国（P01061）之中断，至恩琴所部击溃中国守军（1921年2—3月）。', native='P01061', wd='Q4222403')
R('', 'Russian occupation of Ili', '俄国占领伊犁', 'military_occupation', 1871, 1881, [RUS], 'CHN',
  'Russia occupied the Ili valley in 1871, ending the Ili Sultanate (P01551), and returned its eastern part to the Qing by the Treaty of Saint Petersburg (1881).',
  '俄国于1871年占领伊犁河谷，伊犁苏丹国（P01551）终结，依1881年圣彼得堡条约将其东部交还清朝。')
# --- D3: occupations and client states over the land of a polity that lives on (the Qing, the Republic of China)
R('D3', 'Russian occupation of Manchuria', '俄国占领东北', 'military_occupation', 1900, 1905, [RUS], 'CHN',
  'Russian troops occupied Manchuria in the Boxer war (1900) and stayed beyond the agreed withdrawal until the Russo-Japanese War and the Treaty of Portsmouth (1905); the Qing (P00831) kept its claim.',
  '俄军于庚子之役中占领东北（1900年），逾期不撤，至日俄战争与朴次茅斯条约（1905年）；清朝（P00831）保有主权主张。', cert='probable')
R('D3', 'Manchukuo', '满洲国', 'client_state', 1932, 1945, [JPN], 'CHN',
  'The puppet state created by Japan out of the three north-eastern provinces of the Republic of China (P01062) after the Mukden Incident, proclaimed on 1 March 1932 (an empire under Puyi from 1934), until the Soviet invasion (August 1945) (recorded i2_t3, X0037).',
  '九一八事变后日本以中华民国（P01062）东北三省所建之傀儡国，1932年3月1日成立（1934年起为溥仪之帝国），至苏军进攻（1945年8月）（记为i2_t3，X0037）。', wd='Q30623')
R('D3', 'Mengjiang', '蒙疆', 'client_state', 1936, 1945, [JPN], 'CHN',
  'The Mongol Military Government (12 May 1936) and from 1939 the Mengjiang United Autonomous Government under Demchugdongrub at Kalgan, set up by Japan in Chahar and Suiyuan, nominally under the Wang Jingwei government from 1940, until August 1945 (recorded i2_t3, X0180).',
  '日本于察哈尔与绥远扶植之蒙古军政府（1936年5月12日），1939年起为德王于张家口之蒙疆联合自治政府，1940年起名义上属汪精卫政府，至1945年8月（记为i2_t3，X0180）。', wd='Q697837')
R('D3', 'Provisional Government of the Republic of China (1937–1940)', '中华民国临时政府（1937—1940年）', 'client_state', 1937, 1940, [JPN], 'CHN',
  'The puppet government set up by the Japanese army at Peking (14 December 1937) over occupied North China, merged into the Wang Jingwei government (March 1940) (with X0038).',
  '日军于北平扶植之傀儡政府（1937年12月14日），统辖华北占领区，1940年3月并入汪精卫政府（见X0038）。', wd='Q704714')
R('D3', 'Reformed Government of the Republic of China', '中华民国维新政府', 'client_state', 1938, 1940, [JPN], 'CHN',
  'The puppet government set up at Nanjing (28 March 1938) over occupied Central China, merged into the Wang Jingwei government (March 1940) (with X0038).',
  '于南京扶植之傀儡政府（1938年3月28日），统辖华中占领区，1940年3月并入汪精卫政府（见X0038）。', wd='Q708865')
R('D3', 'Reorganized National Government of the Republic of China (Wang Jingwei regime)', '汪精卫国民政府', 'client_state', 1940, 1945, [JPN], 'CHN',
  'Wang Jingwei\'s government at Nanjing (30 March 1940), which absorbed the Provisional and Reformed governments and nominally administered Japanese-occupied China, until the Japanese surrender (August 1945) (recorded i2_t3, X0038).',
  '汪精卫于南京成立之政府（1940年3月30日），合并临时政府与维新政府，名义上管辖日本占领区，至日本投降（1945年8月）（记为i2_t3，X0038）。', wd='Q696242')
R('D3', 'Soviet occupation of Manchuria', '苏军占领东北', 'military_occupation', 1945, 1946, [USSR], 'CHN',
  'The Red Army occupied Manchuria in the war against Japan (August 1945) and withdrew by May 1946, handing much of it to the Communist forces; Port Arthur and Dairen stayed a Soviet naval base until 1955 (not entered).',
  '红军于对日作战中占领东北（1945年8月），至1946年5月撤出，大部交予共产党军队；旅顺与大连作为苏联海军基地至1955年（不另列）。', cert='probable')

# ================================================================== G02 Southeast Asia (B11's mainland rows were entered in S145)
# --- dependency gaps
R('', 'Ayutthaya under the First Toungoo Empire', '东吁王朝治下之阿瑜陀耶', 'protectorate', 1569, 1584, [TOUNGOO], 'THA',
  'Ayutthaya (P00655) after Bayinnaung\'s conquest (1569): a vassal kingdom under Maha Thammaracha, whom he installed, until Naresuan renounced Toungoo (1584).',
  '莽应龙征服（1569年）后之阿瑜陀耶（P00655）：其所立之摩诃·坦马拉惹下之附庸王国，至纳黎萱宣布脱离东吁（1584年）。', native='P00655')
R('', 'Lan Xang under the First Toungoo Empire', '东吁王朝治下之澜沧', 'protectorate', 1574, 1591, [TOUNGOO], 'LAO;THA',
  'Lan Xang (P00657) under Burmese-appointed kings and an interregnum after the Burmese capture of Vientiane (1574), until Nokeo Koumane was crowned (1591).',
  '缅军攻占万象（1574年）后之澜沧（P00657），由缅甸所立之王统治并经空位期，至诺乔·古曼加冕（1591年）。', native='P00657', cert='probable')
R('', 'Perak under Aceh', '亚齐治下之霹雳', 'protectorate', 1620, 1653, [ACEH], 'MYS',
  'Perak (P01639) after Iskandar Muda\'s conquest (1620): Aceh chose its rulers and conducted its relations, until Perak dealt with the VOC on its own (1653).',
  '伊斯干达·慕达征服（1620年）后之霹雳（P01639）：亚齐择立其君并掌其外交，至霹雳自行与荷兰东印度公司交涉（1653年）。', native='P01639', cert='probable')
R('', 'Wajo under the treaty of 1670', '1670年条约下之瓦约', 'protectorate', 1670, 1737, DUTCH_VOC[:1], 'IDN',
  'Wajo (P01631) after the fall of Tosora: the treaty forced on La Palili by the VOC and Arung Palakka\'s Bone restricted its political, trade and military power, Bone dominating it, until La Maddukelleng\'s recovery (1737).',
  '托索拉陷落后之瓦约（P01631）：荷兰东印度公司与阿隆·巴拉卡之骨国强加于拉帕利利之条约限制其政治、贸易与军事权力，骨国支配之，至拉马杜凯冷光复（1737年）。', native='P01631', cert='probable')
R('', 'Tidore under the VOC (1780–1797)', '荷兰东印度公司治下之蒂多雷（1780—1797年）', 'protectorate', 1780, 1797, [DRP, BAT], 'IDN',
  'The contract of 1780 made Tidore (P00723) a vassal of the VOC, which chose the sultans Patra Alam and Kamaluddin, until Nuku took Tidore with British help (1797).',
  '1780年契约使蒂多雷（P00723）成为荷兰东印度公司之附庸，公司择立苏丹巴特拉·阿拉姆与卡马鲁丁，至努库在英国协助下夺取蒂多雷（1797年）。', native='P00723')
# --- Philippines
R('', 'Captaincy General of the Philippines', '菲律宾都督府', 'colony', 1565, 1898, SPN, 'PHL',
  'The Spanish colony from Legazpi\'s settlement at Cebu (1565) and Manila (1571), governed through the Viceroyalty of New Spain until 1821 and then from Madrid; it took the land of Cebu (P00692), Tondo (P00374), Maynila (P00757), Butuan (P01603) and, from the treaties of 1851–1887, the Moro sultanates; ended by the Spanish–American War and the Treaty of Paris (1898).',
  '西班牙殖民地，始于黎牙实比在宿务（1565年）与马尼拉（1571年）之定居，至1821年经新西班牙总督辖区治理，此后由马德里直辖；包括宿务（P00692）、汤都（P00374）、马尼拉（P00757）、武端（P01603）之地，及依1851—1887年诸条约之摩洛诸苏丹国；因美西战争与巴黎条约（1898年）而终。', wd='Q2721139')
R('', 'British occupation of Manila', '英国占领马尼拉', 'military_occupation', 1762, 1764, [UK], 'PHL',
  'Manila and Cavite held by the British in the Seven Years\' War from 6 October 1762 to April 1764.',
  '七年战争中英国自1762年10月6日至1764年4月占领马尼拉与甲米地。', wd='Q559069')
R('', 'Military Government of the Philippine Islands', '美国菲律宾群岛军政府', 'military_occupation', 1898, 1902, [USA], 'PHL',
  'The American military government from the capture of Manila (14 August 1898), fighting the First Philippine Republic (P01646); civil government under William Howard Taft took over the pacified provinces from 4 July 1901, and military rule ended in 1902.',
  '自攻占马尼拉（1898年8月14日）起之美国军政府，期间与第一菲律宾共和国（P01646）交战；1901年7月4日起塔夫脱主持之民政政府接管已平定诸省，军政于1902年结束。', wd='Q31351948')
R('', 'Insular Government of the Philippine Islands', '美属菲律宾群岛岛屿政府', 'colony', 1901, 1935, [USA], 'PHL',
  'The American civil government under a governor-general and the Philippine Commission, with an elected assembly from 1907, until the Commonwealth (15 November 1935).',
  '美国之民政政府，由总督与菲律宾委员会主持，1907年起有民选议会，至自治邦成立（1935年11月15日）。', wd='Q6042084')
R('', 'Commonwealth of the Philippines', '菲律宾自治邦', 'colony', 1935, 1946, [USA], 'PHL',
  'A self-governing American dependency under the Tydings–McDuffie Act, its foreign affairs kept by the United States, in exile 1942–1945, until independence (4 July 1946; P01121).',
  '依泰丁斯－麦克达菲法之自治美国属地，外交由美国掌握，1942—1945年流亡，至独立（1946年7月4日；P01121）。', wd='Q146328')
R('', 'Japanese occupation of the Philippines', '日本占领菲律宾', 'military_occupation', 1942, 1945, [JPN], 'PHL',
  'From the fall of Manila (January 1942) and Corregidor (May 1942) to the Japanese surrender (September 1945).',
  '自马尼拉（1942年1月）与科雷希多（1942年5月）陷落至日本投降（1945年9月）。', wd='Q3175954')
R('', 'Second Philippine Republic', '菲律宾第二共和国', 'client_state', 1943, 1945, [JPN], 'PHL',
  'José P. Laurel\'s republic under the Japanese occupation (14 October 1943 – 17 August 1945) (recorded i2_t3, X0296).',
  '日本占领下之劳雷尔共和国（1943年10月14日—1945年8月17日）（记为i2_t3，X0296）。', wd='Q2027229')
R('D2', 'Sultanate of Sulu under Spanish sovereignty', '西班牙主权下之苏禄苏丹国', 'protectorate', 1851, 1899, SPN, 'PHL;MYS',
  'The sultans ruled on after the treaty of 1851 that made Sulu part of the Philippines under Spain and the protocol of 1878 (Spain occupied Jolo from 1876): the sultanate\'s nominal continuation (native polity P00728), until the American Kiram–Bates agreement (1899).',
  '1851年条约使苏禄归属西班牙治下之菲律宾，1878年议定书（西班牙自1876年占领和乐）后苏丹续治：苏丹国之名义延续（本土政权P00728），至美国之基拉姆－贝茨协定（1899年）。', native='P00728', cert='probable')
R('D2', 'Sultanate of Sulu under the United States', '美国治下之苏禄苏丹国', 'protectorate', 1899, 1904, [USA], 'PHL',
  'The Kiram–Bates agreement (20 August 1899) left the sultan his internal rule under American sovereignty until the United States abrogated it (2 March 1904) and governed Sulu directly through the Moro Province; the sultan gave up his temporal power by the Carpenter Agreement (1915).',
  '基拉姆－贝茨协定（1899年8月20日）在美国主权下保留苏丹之内政，至美国废止该协定（1904年3月2日）并经摩洛省直接治理苏禄；苏丹依卡彭特协议（1915年）放弃世俗权力。', native='P00728', wd='', cert='probable')
R('D2', 'Sultanate of Maguindanao under Spanish sovereignty', '西班牙主权下之马京达瑙苏丹国', 'protectorate', 1861, 1888, SPN, 'PHL',
  'After Sultan Makakwa accepted Spanish sovereignty and a garrison at Cotabato (1861) the sultans reigned under Spain until the death of Jalal ud-Din Pablu (1888): the sultanate\'s nominal continuation (native polity P00772).',
  '苏丹马卡克瓦接受西班牙主权与哥打巴托驻军（1861年）后，苏丹在西班牙下在位，至贾拉勒丁·巴勃鲁去世（1888年）：苏丹国之名义延续（本土政权P00772）。', native='P00772', cert='probable')
R('D2', 'Sultanate of Buayan under Spanish sovereignty', '西班牙主权下之布阿扬苏丹国', 'protectorate', 1887, 1899, [SPAIN], 'PHL',
  'Datu Uto\'s capitulation (10 March 1887) made Buayan a vassal of Spain, which built forts in its lands, until the end of Spanish rule (1898–1899); Datu Ali resisted the Americans until 1905 (native polity P00653).',
  '达图·乌托投降（1887年3月10日）使布阿扬成为西班牙附庸，西班牙于其地筑堡，至西班牙统治结束（1898—1899年）；达图·阿里抗美至1905年（本土政权P00653）。', native='P00653', cert='probable')
# --- British Borneo
R('', 'Brunei under British protection', '英国保护下之文莱', 'protectorate', 1888, 1984, [UK], 'BRN',
  'From the protection agreement of 17 September 1888 (Britain conducting foreign relations; a British Resident whose advice bound the sultan from 1906 to 1959; internal self-government under the constitution of 1959) until full independence (1 January 1984; Brunei Darussalam, P01286): the sultanate\'s nominal continuation (native polity P00665). The Japanese occupation (1941–1945) is a separate row.',
  '自1888年9月17日保护协定（英国掌外交；1906—1959年英国驻扎官之建议对苏丹有约束力；1959年宪法下内政自治）至完全独立（1984年1月1日；文莱达鲁萨兰国，P01286）：苏丹国之名义延续（本土政权P00665）。日占时期（1941—1945年）另列一行。', native='P00665', src='enwiki;britannica_brunei')
R('', 'Crown Colony of Labuan', '纳闽直辖殖民地', 'colony', 1848, 1906, [UK], 'MYS',
  'The island ceded by Brunei (1846), a Crown colony from 1848, administered by the British North Borneo Company 1890–1906, and part of the Straits Settlements from 1907.',
  '文莱割让之岛（1846年），1848年起为直辖殖民地，1890—1906年由英属北婆罗洲公司管理，1907年起属海峡殖民地。', wd='Q6420545')
R('', 'British North Borneo', '英属北婆罗洲', 'protectorate', 1882, 1946, [UK], 'MYS',
  'The territory granted by Brunei and Sulu (1877–1878) and administered by the British North Borneo Chartered Company (charter of 1 November 1881, in office from 1882), a British protectorate from 1888, until the Crown colony (1946).',
  '文莱与苏禄所授之地（1877—1878年），由英属北婆罗洲渣打公司管理（1881年11月1日特许状，1882年开始治理），1888年起为英国保护国，至1946年改为直辖殖民地。', cert='probable')
R('', 'Raj of Sarawak under British protection', '英国保护下之砂拉越王国', 'protectorate', 1888, 1946, [UK], 'MYS',
  'The Brooke state as a British protected state from 14 June 1888 (foreign relations to Britain) until Vyner Brooke ceded it to the Crown (1 July 1946): its nominal continuation (native polity P00997). The Japanese occupation (1941–1945) is a separate row.',
  '自1888年6月14日起布鲁克政权为英国保护国（外交归英国），至查尔斯·维纳·布鲁克将其割让予英王（1946年7月1日）：其名义延续（本土政权P00997）。日占时期（1941—1945年）另列一行。', native='P00997')
R('', 'Japanese occupation of British Borneo', '日本占领英属婆罗洲', 'military_occupation', 1941, 1945, [JPN], 'MYS;BRN',
  'Sarawak, Brunei, Labuan and North Borneo under Japanese military government from the landings at Miri (16 December 1941) to the surrender (September 1945).',
  '自日军登陆美里（1941年12月16日）至投降（1945年9月），砂拉越、文莱、纳闽与北婆罗洲由日本军政统治。', wd='Q15243087')
R('', 'British Military Administration (Borneo)', '英国军政府（婆罗洲）', 'military_occupation', 1945, 1946, [UK, AUS], 'MYS;BRN',
  'The interim military administration of British Borneo from 12 September 1945 to 1 July 1946, with its headquarters at Labuan and largely run by Australian forces.',
  '1945年9月12日至1946年7月1日英属婆罗洲之过渡军政，总部设于纳闽，主要由澳大利亚部队主持。', wd='Q16953961')
R('', 'Crown Colony of North Borneo', '北婆罗洲直辖殖民地', 'colony', 1946, 1963, [UK], 'MYS',
  'North Borneo with Labuan, a Crown colony from 15 July 1946 until it joined Malaysia (P01196) as Sabah on 16 September 1963.',
  '北婆罗洲连同纳闽，自1946年7月15日起为直辖殖民地，至1963年9月16日以沙巴之名加入马来西亚（P01196）。', wd='Q16933920')
R('', 'Crown Colony of Sarawak', '砂拉越直辖殖民地', 'colony', 1946, 1963, [UK], 'MYS',
  'A Crown colony from 1 July 1946 until it joined Malaysia (P01196) on 16 September 1963.',
  '自1946年7月1日起为直辖殖民地，至1963年9月16日加入马来西亚（P01196）。', wd='Q5589708')
# --- Malacca, the Straits Settlements and Singapore
R('', 'Portuguese Malacca', '葡属马六甲', 'colony', 1511, 1641, [POR], 'MYS',
  'The city taken from the Malacca Sultanate (P00697) on 15 August 1511 and held by Portugal (with Spain\'s king 1580–1640) until the Dutch and Johor took it (14 January 1641).',
  '1511年8月15日自马六甲苏丹国（P00697）夺取之城市，由葡萄牙据有（1580—1640年同奉西班牙国王），至荷兰与柔佛攻取（1641年1月14日）。', wd='Q2988343')
R('', 'Dutch Malacca', '荷属马六甲', 'colony', 1641, 1825, [DRP, BAT, NL], 'MYS',
  'The VOC\'s possession from 1641 and the Dutch state\'s from 1800, ceded to Britain by the Anglo-Dutch Treaty of 1824 (in effect 1825); the British occupation of 1795–1818 is a separate row.',
  '1641年起为荷兰东印度公司属地，1800年起归荷兰国家，依1824年英荷条约割让予英国（1825年生效）；1795—1818年英国占领另列一行。', wd='Q949314')
R('', 'British occupation of Malacca', '英国占领马六甲', 'military_occupation', 1795, 1818, [UK], 'MYS',
  'Malacca held by the East India Company for the Prince of Orange from 1795 in the French Revolutionary and Napoleonic Wars, returned to the Netherlands in 1818.',
  '法国大革命与拿破仑战争期间，东印度公司自1795年代奥兰治亲王据守马六甲，1818年交还荷兰。', cert='probable')
R('', 'Penang (Prince of Wales Island)', '槟城（威尔士亲王岛）', 'colony', 1786, 1826, [UK], 'MYS',
  'Penang Island acquired from Kedah (P00175) by the East India Company (1786), with Province Wellesley ceded in 1800, a presidency of the Company from 1805, until the Straits Settlements (1826).',
  '东印度公司自吉打（P00175）取得槟榔屿（1786年），1800年获割威斯利省，1805年起为公司之管区，至海峡殖民地成立（1826年）。', cert='probable')
R('', 'Singapore under the East India Company', '东印度公司治下之新加坡', 'colony', 1819, 1826, [UK], 'SGP',
  'The British trading post founded by Raffles under the Treaty of Singapore (6 February 1819), on land of the Johor house (P00785 ended 1784), ceded outright by the treaty of 1824, until the Straits Settlements (1826).',
  '莱佛士依新加坡条约（1819年2月6日）所建之英国商站，位于柔佛王室之地（P00785于1784年终结），1824年条约完全割让，至海峡殖民地成立（1826年）。', wd='Q111032472', cert='probable')
R('', 'Straits Settlements', '海峡殖民地', 'colony', 1826, 1946, [UK], 'MYS;SGP',
  'Penang, Malacca and Singapore grouped under the East India Company (1826), a residency of Bengal (1830), a Crown colony from 1 April 1867 (with the Dindings, and Labuan from 1907), dissolved on 1 April 1946 (Singapore a separate colony; Penang and Malacca to the Malayan Union). The Japanese occupation (1942–1945) is a separate row.',
  '槟城、马六甲与新加坡在东印度公司下合组（1826年），1830年为孟加拉之驻扎区，1867年4月1日起为直辖殖民地（含天定，1907年起含纳闽），1946年4月1日解散（新加坡另为殖民地；槟城与马六甲并入马来亚联邦）。日占时期（1942—1945年）另列一行。', wd='Q376178', src='enwiki;britannica_straits_settlements')
R('', 'Colony of Singapore', '新加坡殖民地', 'colony', 1946, 1963, [UK], 'SGP',
  'A separate Crown colony from 1 April 1946, self-governing from 1959, until Singapore joined Malaysia (16 September 1963); as a state of Malaysia (1963–1965) it was governed by a polity in the data (P01196).',
  '1946年4月1日起为单独之直辖殖民地，1959年起自治，至1963年9月16日加入马来西亚；作为马来西亚之州（1963—1965年）由资料中之政权（P01196）治理。', wd='Q4373718')
# --- the Malay states under British (and Siamese) protection
R('', 'Perak under British protection', '英国保护下之霹雳', 'protectorate', 1874, 1895, [UK], 'MYS',
  'From the Pangkor Treaty (20 January 1874), a British Resident advising the sultan in all matters but religion and custom, until the Federated Malay States (1895): the sultanate\'s nominal continuation (native polity P01639).',
  '自邦咯条约（1874年1月20日）起，英国驻扎官就宗教与习俗以外一切事务向苏丹提出建议，至马来联邦（1895年）：苏丹国之名义延续（本土政权P01639）。', native='P01639')
R('', 'Selangor under British protection', '英国保护下之雪兰莪', 'protectorate', 1874, 1895, [UK], 'MYS',
  'From Sultan Abdul Samad\'s acceptance of a British Resident (1874) until the Federated Malay States (1895) (native polity P01640).',
  '自苏丹阿卜杜勒·萨马德接受英国驻扎官（1874年）至马来联邦（1895年）（本土政权P01640）。', native='P01640')
R('', 'Negeri Sembilan under British protection', '英国保护下之森美兰', 'protectorate', 1876, 1895, [UK], 'MYS',
  'After the Bukit Putus war each luak made its own agreement with the British (Sungai Ujong had a Resident from 1874); the confederation was re-formed under British protection (1889) and joined the Federated Malay States (1895) (native polity P01397).',
  '武吉布杜战争后各卢阿克分别与英国订约（双溪乌戎自1874年设驻扎官）；1889年在英国保护下重组联邦，1895年加入马来联邦（本土政权P01397）。', native='P01397', cert='probable')
R('', 'Pahang under British protection', '英国保护下之彭亨', 'protectorate', 1887, 1895, [UK], 'MYS',
  'From the treaty of 8 October 1887 (a British agent, British control of external affairs; a Resident from 1888) until the Federated Malay States (1895) (native polity P01643).',
  '自1887年10月8日条约（英国代理人，英国掌对外事务；1888年起设驻扎官）至马来联邦（1895年）（本土政权P01643）。', native='P01643')
R('', 'Federated Malay States', '马来联邦', 'protectorate', 1895, 1946, [UK], 'MYS',
  'Perak, Selangor, Negeri Sembilan and Pahang federated under a British Resident-General at Kuala Lumpur (1 July 1896 in force; treaty of 1895), until the Malayan Union (1 April 1946). The Japanese occupation (1942–1945) is a separate row.',
  '霹雳、雪兰莪、森美兰与彭亨在吉隆坡之英国总驻扎官下组成联邦（1895年条约，1896年7月1日生效），至马来亚联邦（1946年4月1日）。日占时期（1942—1945年）另列一行。', wd='Q1400154')
R('', 'Johor under British protection', '英国保护下之柔佛', 'protectorate', 1885, 1946, [UK], 'MYS',
  'From the treaty of 11 December 1885 (Britain took over Johor\'s foreign relations and recognised Abu Bakar as sultan) and the General Adviser of 1914, an Unfederated Malay State, until the Malayan Union (1946): the Temenggong state\'s nominal continuation (native polity P01645).',
  '自1885年12月11日条约（英国接管柔佛外交并承认阿布·巴卡为苏丹）及1914年总顾问，为马来属邦之一，至马来亚联邦（1946年）：天猛公政权之名义延续（本土政权P01645）。', native='P01645')
R('', 'Siamese occupation of Kedah', '暹罗占领吉打', 'military_occupation', 1821, 1842, [SIAM], 'MYS;THA',
  'Siam invaded Kedah (November 1821), drove Sultan Ahmad Tajuddin II to Penang and governed it through Siamese officials until his restoration as a tributary (1842) (the restored sultanate of 1842–1909 is recorded i5_v3).',
  '暹罗入侵吉打（1821年11月），苏丹艾哈迈德·塔朱丁二世避走槟城，暹罗以本国官员治理，至其以朝贡国身份复位（1842年）（1842—1909年复辟之苏丹国记为i5_v3）。', native='P00175', cert='probable')
R('', 'Kelantan under Siamese protection', '暹罗保护下之吉兰丹', 'protectorate', 1902, 1909, [SIAM], 'MYS',
  'From the treaty of 1902 by which the raja accepted an adviser appointed by Siam (W. A. Graham, from 1903) until the Anglo-Siamese treaty transferred Kelantan to Britain (1909) (native polity P01642).',
  '自1902年条约（拉惹接受暹罗所派顾问，1903年起由格雷厄姆任之）至1909年英暹条约将吉兰丹移交英国（本土政权P01642）。', native='P01642')
for st, stz, nat, nen, nzh in [
        ('Kedah', '吉打', '', 'transferred by Siam in the Anglo-Siamese treaty (10 March, in force 9 July 1909), with a British adviser from 1909 (agreement of 1923)', '依英暹条约由暹罗移交（1909年3月10日签订，7月9日生效），1909年起设英国顾问（1923年协定）'),
        ('Perlis', '玻璃市', '', 'transferred by Siam in the Anglo-Siamese treaty (1909), with a British adviser (agreement of 1930); Perlis was part of Kedah until 1842', '依英暹条约由暹罗移交（1909年），设英国顾问（1930年协定）；玻璃市至1842年属吉打'),
        ('Kelantan', '吉兰丹', 'P01642', 'transferred by Siam in the Anglo-Siamese treaty (1909), the Siamese adviser replaced by a British one (agreement of 1910)', '依英暹条约由暹罗移交（1909年），暹罗顾问改为英国顾问（1910年协定）'),
        ('Terengganu', '登嘉楼', 'P01641', 'transferred in the Anglo-Siamese treaty (1909), with an agreement giving Britain its foreign relations (1910) and a British adviser from 1919', '依英暹条约移交（1909年），1910年协定将外交交予英国，1919年起设英国顾问')]:
    R('', f'{st} under British protection', f'英国保护下之{stz}', 'protectorate', 1909, 1946, [UK], 'MYS',
      f'An Unfederated Malay State: {nen}, until the Malayan Union (1946)' + (f' (native polity {nat}).' if nat else '.'),
      f'马来属邦之一：{nzh}，至马来亚联邦（1946年）' + (f'（本土政权{nat}）。' if nat else '。'), native=nat, cert='probable')
R('', 'Japanese occupation of Malaya and Singapore', '日本占领马来亚与新加坡', 'military_occupation', 1941, 1945, [JPN], 'MYS;SGP',
  'From the landings at Kota Bharu (8 December 1941) and the fall of Singapore (15 February 1942, renamed Syonan) to the surrender (September 1945); the four northern states were handed to Thailand in 1943 (a separate row).',
  '自日军登陆哥打巴鲁（1941年12月8日）与新加坡陷落（1942年2月15日，改称昭南）至投降（1945年9月）；北部四州于1943年移交泰国（另列一行）。', wd='Q713768')
R('', 'Si Rat Malai (Thai-administered Malay states)', '马来四邦（泰国管辖）', 'military_occupation', 1943, 1945, [THA], 'MYS',
  'Kedah, Perlis, Kelantan and Terengganu handed by Japan to Thailand (18 October 1943) and governed as Thai provinces until the end of the war (1945): an annexation undone by the war, not counted (§7b D4 a).',
  '吉打、玻璃市、吉兰丹与登嘉楼由日本移交泰国（1943年10月18日），作为泰国府治理至战争结束（1945年）：随战争而废之吞并，不计（§7b D4 a）。', wd='Q13014118')
R('', 'British Military Administration (Malaya)', '英国军政府（马来亚）', 'military_occupation', 1945, 1946, [UK], 'MYS;SGP',
  'The interim military administration of Malaya and Singapore from the reoccupation (September 1945) until the Malayan Union and the Colony of Singapore (1 April 1946).',
  '自光复（1945年9月）起马来亚与新加坡之过渡军政，至马来亚联邦与新加坡殖民地成立（1946年4月1日）。', wd='Q4096586')
R('', 'Malayan Union', '马来亚联邦（1946—1948年）', 'colony', 1946, 1948, [UK], 'MYS',
  'The Malay states with Penang and Malacca united as a Crown colony under a governor (1 April 1946), replaced after Malay opposition by the Federation of Malaya (1 February 1948).',
  '马来诸邦连同槟城与马六甲合为一由总督治理之直辖殖民地（1946年4月1日），因马来人反对而于1948年2月1日为马来亚联合邦所代。', wd='Q976099')
R('', 'Federation of Malaya (1948–1957)', '马来亚联合邦（1948—1957年）', 'protectorate', 1948, 1957, [UK], 'MYS',
  'The nine Malay states (British protected states) and the settlements of Penang and Malacca under a British high commissioner (1 February 1948), self-governing from 1955, until independence on 31 August 1957, from which it is the polity P01196.',
  '九个马来邦（英国保护邦）与槟城、马六甲二地在英国高级专员下组成（1948年2月1日），1955年起自治，至1957年8月31日独立，此后为政权P01196。')
R('', 'Riau-Lingga Sultanate', '廖内－林加苏丹国', 'protectorate', 1824, 1911, [NL], 'IDN',
  'The Riau half of the Johor empire after the Anglo-Dutch Treaty (1824), under Abdul Rahman and his successors, its foreign relations held by the Netherlands (recorded i2_t1, X0377), until the Dutch deposed the sultan and annexed it (1911).',
  '1824年英荷条约后柔佛帝国之廖内部分，由阿卜杜勒·拉赫曼及其后继者统治，外交由荷兰掌握（记为i2_t1，X0377），至荷兰废黜苏丹并吞并之（1911年）。', wd='Q3503553', cert='probable')
# --- the Dutch East Indies
R('', 'Dutch East India Company possessions in the Indies', '荷兰东印度公司在东印度之属地', 'colony', 1605, 1799, DUTCH_VOC, 'IDN',
  'The VOC\'s territories from the capture of Ambon (1605), with a governor-general from 1610 and Batavia from 1619 (on Jayakarta, taken from Banten), growing by conquest and contract over Java and the eastern islands, until the company was dissolved (31 December 1799). The native states under its contracts have rows of their own where they ruled on.',
  '荷兰东印度公司之领地，始于攻占安汶（1605年），1610年起设总督，1619年起以巴达维亚（夺自万丹之雅加达）为治所，经征服与契约扩及爪哇与东部诸岛，至公司解散（1799年12月31日）。在其契约下继续统治之土邦另列各行。', wd='Q5317276', cert='probable')
R('', 'Dutch East Indies', '荷属东印度', 'colony', 1800, 1949, DUTCH, 'IDN',
  'The company\'s possessions taken over by the Batavian state (1 January 1800), ruled for the Kingdom of Holland and the French Empire (1806–1811) and the Kingdom of the Netherlands (from 1816), conquered outward until about 1910, until the transfer of sovereignty to Indonesia (27 December 1949); the British interregnum (1811–1816), the Japanese occupation (1942–1945) and the native states have rows of their own.',
  '公司属地由巴达维亚国家接管（1800年1月1日），先后为荷兰王国（路易·波拿巴）与法兰西帝国（1806—1811年）及尼德兰王国（1816年起）治理，向外征服至约1910年，至主权移交印度尼西亚（1949年12月27日）；英国过渡统治（1811—1816年）、日本占领（1942—1945年）与诸土邦另列各行。', wd='Q188161', src='enwiki;britannica_dutch_east_indies')
R('', 'British occupation of Java', '英国占领爪哇', 'military_occupation', 1811, 1816, [UK], 'IDN',
  'The British invasion of Java (August–September 1811) and Raffles\'s lieutenant-governorship, with Palembang, Banjarmasin and Bangka, until the return to the Netherlands under the Anglo-Dutch convention (August 1816).',
  '英国入侵爪哇（1811年8—9月）与莱佛士任副总督，兼及巨港、马辰与邦加，至依英荷协定交还荷兰（1816年8月）。', src='enwiki;britannica_dutch_east_indies')
R('', 'British occupation of the Moluccas (1796–1803)', '英国占领摩鹿加群岛（1796—1803年）', 'military_occupation', 1796, 1803, [UK], 'IDN',
  'Ambon and Banda taken from the Dutch in 1796 (Ternate in 1801, with Nuku of Tidore), returned under the Peace of Amiens (1803).',
  '1796年自荷兰人手中夺取安汶与班达（1801年联合蒂多雷之努库取特尔纳特），依亚眠和约归还（1803年）。', cert='probable')
R('', 'British occupation of the Moluccas (1810–1817)', '英国占领摩鹿加群岛（1810—1817年）', 'military_occupation', 1810, 1817, [UK], 'IDN',
  'The British invasion of the Spice Islands (February–August 1810: Ambon, Banda, Ternate) until the return to the Netherlands (1817).',
  '英国入侵香料群岛（1810年2—8月：安汶、班达、特尔纳特），至交还荷兰（1817年）。', cert='probable')
R('', 'Japanese occupation of the Dutch East Indies', '荷属东印度日占时期', 'military_occupation', 1942, 1945, [JPN], 'IDN',
  'From the Dutch capitulation (8 March 1942) to the Japanese surrender (August–September 1945), Java and Sumatra under the army and the eastern islands under the navy.',
  '自荷军投降（1942年3月8日）至日本投降（1945年8—9月），爪哇与苏门答腊归陆军、东部诸岛归海军治理。', wd='Q702310')
for st, stz, s, e, wd, nen, nzh in [
        ('State of East Indonesia', '东印度尼西亚国', 1946, 1950, 'Q2625496', 'formed at the Denpasar conference (December 1946) in the eastern islands', '于登巴萨会议（1946年12月）在东部诸岛成立'),
        ('State of East Sumatra', '东苏门答腊国', 1947, 1950, 'Q1192437', 'set up after the Dutch reoccupation of North Sumatra (1947)', '于荷军重占北苏门答腊后成立（1947年）'),
        ('State of Pasundan', '巴巽丹国', 1948, 1950, 'Q7143131', 'formed in West Java (1948)', '于西爪哇成立（1948年）'),
        ('State of Madura', '马都拉国', 1948, 1950, 'Q2382633', 'formed on Madura and the neighbouring islands (1948)', '于马都拉及邻近诸岛成立（1948年）'),
        ('State of South Sumatra', '南苏门答腊国', 1948, 1950, 'Q12500249', 'formed in southern Sumatra (1948)', '于南苏门答腊成立（1948年）'),
        ('State of East Java', '东爪哇国', 1948, 1950, 'Q19729673', 'formed in East Java (1948)', '于东爪哇成立（1948年）')]:
    R('', st, stz, 'client_state', s, e, [NL], 'IDN',
      f'A federal state created by the Netherlands during the revolution, {nen}, with Dutch reserved powers; a member of the United States of Indonesia from December 1949, merged into the Republic (P01141) in 1950 (recorded i2_t3, X0301).',
      f'荷兰于印尼独立战争期间所建之联邦邦，{nzh}，荷兰保留权力；1949年12月起为印度尼西亚联邦共和国成员，1950年并入共和国（P01141）（记为i2_t3，X0301）。', wd=wd)
R('', 'Netherlands New Guinea', '荷属新几内亚', 'colony', 1949, 1962, [NL], 'IDN',
  'Western New Guinea, kept by the Netherlands at the transfer of sovereignty (1949) and claimed by Indonesia, until the New York Agreement handed it to the UN (1 October 1962).',
  '新几内亚西部，荷兰于主权移交（1949年）时保留，印度尼西亚主张其主权，至依纽约协定移交联合国（1962年10月1日）。', wd='Q941881')
R('D1', 'United Nations Temporary Executive Authority (West New Guinea)', '联合国临时行政当局（西新几内亚）', 'international_administration', 1962, 1963, [], 'IDN',
  'The United Nations administered western New Guinea under the New York Agreement from 1 October 1962 until it handed the territory to Indonesia (P01141) on 1 May 1963 (administrator: the United Nations, not a polity).',
  '联合国依纽约协定自1962年10月1日治理新几内亚西部，至1963年5月1日移交印度尼西亚（P01141）（管理者：联合国，非政权）。', wd='Q135225621')
R('', 'Surakarta Sunanate under the Dutch', '荷兰治下之梭罗苏南国', 'protectorate', 1749, 1945, [DRP, BAT, NL], 'IDN',
  'Mataram\'s court at Surakarta, whose ruler ceded the realm\'s sovereignty to the VOC (December 1749) and held it from the Company and the Dutch state (recorded i2_t1, X0287): the Mataram sultanate\'s nominal continuation (native polity P00810), until the sunan declared for the Republic of Indonesia (1945; the special region was abolished in 1946).',
  '马打兰于梭罗之宫廷，其统治者将国家主权让予荷兰东印度公司（1749年12月），自公司及荷兰国家受领其国（记为i2_t1，X0287）：马打兰苏丹国之名义延续（本土政权P00810），至苏南宣布支持印度尼西亚共和国（1945年；特别区于1946年废除）。', native='P00810', wd='Q2122499')
R('', 'Yogyakarta Sultanate under the Dutch', '荷兰治下之日惹苏丹国', 'protectorate', 1755, 1945, [DRP, BAT, NL], 'IDN',
  'Founded by the Treaty of Giyanti (1755) on lands held from the VOC since the cession of 1749 (recorded i2_t1, X0286), much reduced after the Java War (1825–1830), until the sultan joined the Republic of Indonesia (September 1945; the Special Region of Yogyakarta).',
  '依吉扬提条约（1755年）建立于1749年让与后自荷兰东印度公司受领之地（记为i2_t1，X0286），爪哇战争（1825—1830年）后大幅缩减，至苏丹加入印度尼西亚共和国（1945年9月；日惹特别区）。', native='P00810', wd='Q2114397')
# --- Portuguese Timor and East Timor
R('', 'Portuguese Timor', '葡属帝汶', 'colony', 1702, 1975, [POR, PREP], 'TLS',
  'The Portuguese colony of eastern Timor, declared in 1702 (the boundary with the Dutch settled in 1859–1916), until the Portuguese withdrawal and the Indonesian invasion (1975). The Japanese occupation (1942–1945) is a separate row.',
  '帝汶岛东部之葡萄牙殖民地，1702年宣布（与荷属之界线于1859—1916年确定），至葡萄牙撤离与印度尼西亚入侵（1975年）。日占时期（1942—1945年）另列一行。', wd='Q142965')
R('', 'Japanese occupation of Portuguese Timor', '日本占领葡属帝汶', 'military_occupation', 1942, 1945, [JPN], 'TLS',
  'Japanese forces occupied the neutral colony from February 1942 until the surrender (August 1945), with heavy loss of life.',
  '日军自1942年2月起占领该中立殖民地，至投降（1945年8月），死伤惨重。', wd='Q138683427')
R('', 'Indonesian occupation of East Timor', '印度尼西亚占领东帝汶', 'military_occupation', 1975, 1999, [IDN], 'TLS',
  'From the invasion (7 December 1975; annexed as the province of Timor Timur in 1976, not recognised by the UN) until the withdrawal after the independence referendum (October 1999); not counted to Indonesia (§7b D4 b).',
  '自入侵（1975年12月7日；1976年并为东帝汶省，联合国不予承认）至独立公投后撤离（1999年10月）；不计入印度尼西亚（§7b D4 b）。', wd='Q2665403')
R('D1', 'United Nations Transitional Administration in East Timor', '联合国东帝汶过渡行政当局', 'international_administration', 1999, 2002, [], 'TLS',
  'The United Nations administered East Timor from 25 October 1999 until independence (20 May 2002; P01345) (administrator: the United Nations, not a polity).',
  '联合国自1999年10月25日治理东帝汶，至独立（2002年5月20日；P01345）（管理者：联合国，非政权）。', wd='Q332358')
R('D1', 'United Nations Transitional Authority in Cambodia', '柬埔寨过渡时期联合国权力机构', 'international_administration', 1992, 1993, [], 'KHM',
  'UNTAC, operational from 15 March 1992 under the Paris Agreements, controlled the foreign affairs, defence, finance, security and information of the existing administrations while the Supreme National Council held sovereignty, until the constitution of 24 September 1993 (Kingdom of Cambodia, P01337); the State of Cambodia\'s nominal continuation (native polity P01647) (administrator: the United Nations, not a polity; recorded X0304).',
  '柬埔寨过渡时期联合国权力机构依巴黎协定自1992年3月15日运作，控制既有各行政当局之外交、国防、财政、安全与新闻，最高国民委员会持有主权，至1993年9月24日宪法（柬埔寨王国，P01337）；为柬埔寨国之名义延续（本土政权P01647）（管理者：联合国，非政权；记为X0304）。', native='P01647', wd='Q593662')
# --- D2: the native states under Dutch contracts (zelfbesturen) whose polities end under R7
VOC_NL = [DRP, BAT, NL]
for en, zh, s, e, admins, nat, nen, nzh, cert in [
        ('Sultanate of Ternate under the Dutch', '荷兰治下之特尔纳特苏丹国', 1683, 1914, VOC_NL, 'P00747',
         'a vassal (leen) of the VOC from the treaty of 1683, the Company deciding the appointment of sultans, until the Dutch dethroned Muhammad Usman and annexed the sultanate (1914; the throne vacant until 1929)',
         '自1683年条约起为荷兰东印度公司之封臣，公司决定苏丹之任命，至荷兰废黜穆罕默德·乌斯曼并吞并苏丹国（1914年；王位虚悬至1929年）', 'certain'),
        ('Sultanate of Tidore under the Dutch', '荷兰治下之蒂多雷苏丹国', 1806, 1905, [NL, FEMP], 'P00723',
         'after the Dutch and Ternate retook Tidore (1806) the sultans reigned under the contracts of 1817 and later within the Residency of Ternate (the British occupation of 1810–1817 is a separate row), until the title lapsed and a regency replaced it (1905)',
         '荷兰与特尔纳特夺回蒂多雷（1806年）后，苏丹依1817年及其后契约在特尔纳特驻扎区内在位（1810—1817年英国占领另列一行），至苏丹称号中止、以摄政代之（1905年）', 'probable'),
        ('Sultanate of Bacan under the Dutch', '荷兰治下之巴占苏丹国', 1667, 1949, VOC_NL, 'P01628',
         'under Company control from Alauddin III\'s contract of 1667 and a self-governing land of the Netherlands Indies (the Short Declaration, 1910), until the transfer of sovereignty (1949)',
         '自阿劳丁三世1667年契约起受公司控制，为荷属东印度之自治领地（1910年签短声明），至主权移交（1949年）', 'probable'),
        ('Sultanate of Gowa under the Dutch', '荷兰治下之戈瓦苏丹国', 1667, 1906, VOC_NL, 'P01629',
         'a vassal of the VOC from the Treaty of Bongaya (1667), until the South Sulawesi expedition put the kingdom under colonial administration (1906; restored as a self-governing land 1936–1950)',
         '自邦加亚条约（1667年）起为荷兰东印度公司之附庸，至南苏拉威西远征将王国置于殖民行政之下（1906年；1936—1950年恢复为自治领地）', 'certain'),
        ('Kingdom of Bone under the Dutch', '荷兰治下之骨国', 1860, 1905, [NL], 'P01630',
         'a feudatory (leen) of the Netherlands from the treaty of 13 February 1860, until the Dutch conquest in the South Sulawesi expedition (1905; restored as a self-governing land 1931–1950)',
         '自1860年2月13日条约起为荷兰之封邦，至南苏拉威西远征中为荷兰征服（1905年；1931—1950年恢复为自治领地）', 'certain'),
        ('Wajo under the Dutch', '荷兰治下之瓦约', 1906, 1949, [NL], 'P01631',
         'a self-governing land of the Netherlands Indies from the Short Declaration (c. 1906) until the transfer of sovereignty (1949)',
         '自短声明（约1906年）起为荷属东印度之自治领地，至主权移交（1949年）', 'probable'),
        ('Kingdom of Luwu under the Dutch', '荷兰治下之卢武王国', 1906, 1949, [NL], 'P01632',
         'a self-governing land of the Netherlands Indies from the Short Declaration (c. 1906) until the transfer of sovereignty (1949)',
         '自短声明（约1906年）起为荷属东印度之自治领地，至主权移交（1949年）', 'probable'),
        ('Banten Sultanate under the VOC', '荷兰东印度公司治下之万丹苏丹国', 1683, 1813, [DRP, BAT, FEMP], 'P00800',
         'under the treaty of 1684 (the pepper monopoly, a Company garrison) after Sultan Haji\'s restoration (1683), until the sultanate was annexed and abolished (1808–1813)',
         '哈吉苏丹复位（1683年）后受1684年条约约束（胡椒专卖、公司驻军），至苏丹国被吞并并废除（1808—1813年）', 'certain'),
        ('Cirebon sultanates under the Dutch', '荷兰治下之井里汶诸苏丹国', 1681, 1906, [DRP, BAT, NL], 'P00743',
         'the Kasepuhan and Kanoman courts (and Kacirebonan from 1807) under VOC protection from 1681, until they lost their authority over their lands with the municipality of Cirebon (1906; ceremonial thereafter)',
         '卡塞普汉与卡诺曼宫廷（1807年起加卡西雷波南）自1681年受荷兰东印度公司保护，至井里汶市设立而失去对其土地之权力（1906年；此后仅具礼仪地位）', 'probable'),
        ('Jambi Sultanate under the Dutch', '荷兰治下之占碑苏丹国', 1833, 1906, [NL], 'P00819',
         'internal self-government under the contracts of 1833–1834, Sultan Taha holding Upper Jambi after 1858 (recorded X0367), until the residency of Jambi was formed (1906)',
         '依1833—1834年契约保有内政自治，1858年后塔哈苏丹据上占碑（记为X0367），至占碑驻扎区设立（1906年）', 'probable'),
        ('Sultanate of Siak under the Dutch', '荷兰治下之锡亚苏丹国', 1858, 1946, [NL], 'P00873',
         'a self-governing state under Dutch sovereignty from the Treaty of Siak (1858), with Dutch advisers, until Syarif Kasim II joined the Republic of Indonesia (1945–1946)',
         '自锡亚条约（1858年）起为荷兰主权下之自治邦，设荷兰顾问，至谢里夫·卡西姆二世加入印度尼西亚共和国（1945—1946年）', 'probable'),
        ('Sultanate of Banjar under the Dutch', '荷兰治下之马辰苏丹国', 1787, 1860, [DRP, BAT, NL], 'P00781',
         'a fief of the VOC from the contract of 1787 (renewed 1817 and 1823; the British held the ceded districts 1812–1816), until the Dutch abolished the sultanate (11 June 1860)',
         '自1787年契约起为荷兰东印度公司之封地（1817年与1823年续订；1812—1816年英国据有所割诸县），至荷兰废除苏丹国（1860年6月11日）', 'certain'),
        ('Sultanate of Kutai under the Dutch', '荷兰治下之古戴苏丹国', 1844, 1949, [NL], 'P01635',
         'a self-governing land under the Resident at Banjarmasin from the treaty of 1844, until the transfer of sovereignty (1949; the Special Region of Kutai until 1960)',
         '自1844年条约起为马辰驻扎官下之自治领地，至主权移交（1949年；古戴特别区存续至1960年）', 'probable'),
        ('Sultanate of Sambas under the Dutch', '荷兰治下之三发苏丹国', 1818, 1949, [NL], 'P01636',
         'a Dutch protectorate from the contract of 1818, until the transfer of sovereignty (1949)',
         '自1818年契约起为荷兰保护国，至主权移交（1949年）', 'probable'),
        ('Pontianak Sultanate under the Dutch', '荷兰治下之坤甸苏丹国', 1779, 1949, VOC_NL, 'P01637',
         'the sultanate recognised by the VOC, which seated its Resident for West Borneo at Pontianak (contract of 5 July 1779), until the transfer of sovereignty (1949; abolished 1950)',
         '荷兰东印度公司承认之苏丹国，公司之西婆罗洲驻扎官驻坤甸（1779年7月5日契约），至主权移交（1949年；1950年废除）', 'probable'),
        ('Lanfang kongsi under the Dutch', '荷兰治下之兰芳公司', 1823, 1884, [NL], 'P00897',
         'the kongsi under Dutch authority from Liu Taiji (1823), its heads bearing the Dutch title kapitan, until the Dutch took Mandor (1884)',
         '自刘台二（1823年）起公司受荷兰管辖，其首领称荷兰所授之甲必丹，至荷兰攻取东万律（1884年）', 'probable'),
        ('Bali Kingdom (Klungkung) under Dutch suzerainty', '荷兰宗主权下之巴厘王国（克隆孔）', 1841, 1908, [NL], 'P01615',
         'the Dewa Agung\'s kingdom under the contracts of 1841–1843 and the nominal suzerainty left by the treaty of 1849, until the puputan of Klungkung (18 April 1908)',
         '依1841—1843年契约及1849年条约所留之名义宗主权下之德瓦·阿贡王国，至克隆孔布普坦（1908年4月18日）', 'probable'),
        ('Kingdom of Badung under Dutch suzerainty', '荷兰宗主权下之巴东王国', 1841, 1906, [NL], 'P01620',
         'under the contracts of 1841–1842 and the treaty of 1849, until the Dutch conquest and the puputan of Badung (20 September 1906)',
         '依1841—1842年契约与1849年条约，至荷兰征服与巴东布普坦（1906年9月20日）', 'probable'),
        ('Kingdom of Tabanan under Dutch suzerainty', '荷兰宗主权下之塔巴南王国', 1843, 1906, [NL], 'P01621',
         'under the contract of 22 June 1843 and the treaty of 1849, until the Dutch conquest of southern Bali (September 1906)',
         '依1843年6月22日契约与1849年条约，至荷兰征服南巴厘（1906年9月）', 'probable'),
        ('Kingdom of Gianyar under Dutch suzerainty', '荷兰宗主权下之吉安雅王国', 1843, 1900, [NL], 'P01622',
         'under the contracts of 1843 and 1849, until Gianyar ceded its sovereignty to the Netherlands and its ruler governed as a Dutch regent (1900)',
         '依1843年与1849年契约，至吉安雅将主权让予荷兰、其统治者以荷兰摄政身份治理（1900年）', 'probable'),
        ('Kingdom of Bangli under Dutch suzerainty', '荷兰宗主权下之邦利王国', 1843, 1908, [NL], 'P01623',
         'under the contract of 1843 and the treaty of 1849, until it submitted in the Dutch campaign of 1908',
         '依1843年契约与1849年条约，至1908年荷兰征讨中归顺', 'probable'),
        ('Kingdom of Karangasem under Dutch suzerainty', '荷兰宗主权下之卡朗阿森王国', 1843, 1849, [NL], 'P01616',
         'under the contract of 1 May 1843, until Lombok\'s troops, allied with the Dutch, took Karangasem (1849); it was then ruled from Lombok (a separate row) and from 1894 by a Dutch-appointed regent',
         '依1843年5月1日契约，至与荷兰结盟之龙目军攻取卡朗阿森（1849年）；其后由龙目统治（另列一行），1894年起由荷兰所任摄政治理', 'probable'),
        ('Kingdom of Buleleng under Dutch suzerainty', '荷兰宗主权下之布莱伦王国', 1843, 1849, [NL], 'P01619',
         'under the contract of 8 May 1843, until the fall of Jagaraga and the Dutch occupation of Buleleng (1849; a controleur at Singaraja from 1855)',
         '依1843年5月8日契约，至加加拉加陷落与荷兰占领布莱伦（1849年；1855年起于新加拉惹设监督官）', 'probable'),
        ('Kingdom of Mengwi under Dutch suzerainty', '荷兰宗主权下之门维王国', 1843, 1891, [NL], 'P01617',
         'under Dutch protection from the contract of 1843, until Badung, Tabanan, Gianyar and Klungkung destroyed it and divided its lands (1891)',
         '自1843年契约起受荷兰保护，至巴东、塔巴南、吉安雅与克隆孔将其灭亡并瓜分其地（1891年）', 'probable'),
        ('Kingdom of Mataram (Lombok) under Dutch suzerainty', '荷兰宗主权下之马打兰王国（龙目）', 1843, 1894, [NL], 'P01624',
         'under the exclusive agreement of 7 June 1843, ruling Lombok and from 1849 Karangasem, until the Dutch conquest of Mataram and Cakranegara (November 1894)',
         '依1843年6月7日排他性协定，统治龙目，1849年起兼治卡朗阿森，至荷兰征服马打兰与查克拉内加拉（1894年11月）', 'probable')]:
    R('D2', en, zh, 'protectorate', s, e, admins, 'IDN',
      f'The native state\'s nominal continuation (native polity {nat}): {nen}.', f'土邦之名义延续（本土政权{nat}）：{nzh}。', native=nat, cert=cert)

# ------------------------------------------------------------------ write the rows (switch filter)
ON = {'': True, 'D1': A1, 'D2': A2, 'D3': A3}
ADMIN = []
for sw, en, zh, typ, s, e, admins, codes, src, nen, nzh, native, cert, wd, sp, ep in ROWS:
    if not ON[sw]:
        continue
    kw = dict(present_day_codes=codes, certainty=cert, note_en=nen, note_zh=nzh)
    for k, v in (('native_polity_id', native), ('wikidata', wd), ('start_precision', sp), ('end_precision', ep)):
        if v:
            kw[k] = v
    ADMIN.append(d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=admins, source=src, **kw))
print(f'  administrations added: {len(ADMIN)} ({ADMIN[0]}–{ADMIN[-1]})')

# ------------------------------------------------------------------ D4: event types for crises, elections and atrocities
if A4:
    d.add_term('event_types', id='evt.economic', en='Economic', zh='经济', parent='', note_en='', note_zh='', level='family', source=W)
    d.add_term('event_types', id='evt.economic_crisis', en='Economic or financial crisis', zh='经济或金融危机', parent='evt.economic',
               note_en='A financial crash, currency collapse or depression with a recorded effect on the polity', note_zh='对政权有记录影响之金融崩溃、货币崩溃或萧条', level='type', source=W)
    d.add_term('event_types', id='evt.election', en='Election or referendum', zh='选举或公投', parent='evt.political',
               note_en='A national election or referendum that changed or decided a stored fact or a phase (E2–E3)', note_zh='改变或决定所存事实或阶段之全国选举或公投（E2—E3）', level='type', source=W)
    d.add_term('event_types', id='evt.mass_atrocity', en='Genocide or mass atrocity', zh='种族灭绝或大规模暴行', parent='evt.political',
               note_en='Genocide, mass killing, mass expulsion or deportation carried out by a state or its forces', note_zh='国家或其武装所为之种族灭绝、大规模屠杀、大规模驱逐或强制迁移', level='type', source=W)
    d.set_event('E01589', type='evt.mass_atrocity', source=W, reason='S145 used evt.revolution for want of a leaf type (S146 D4 a)')
    MYS, MMR, PHL, KOR = 'P01196', 'P01128', 'P01121', 'P01132'
    d.add_event(name_en='1997 Asian financial crisis', name_zh='亚洲金融风暴', type='evt.economic_crisis', start=1997, end=1998,
                note_en='Began with the float of the Thai baht (2 July 1997) and spread to Indonesia, Malaysia, the Philippines and South Korea; IMF programmes in Thailand, Indonesia and Korea; in Indonesia it brought down Suharto (May 1998) (enwiki).',
                note_zh='始于泰铢浮动（1997年7月2日），蔓延至印度尼西亚、马来西亚、菲律宾与韩国；泰国、印度尼西亚与韩国接受国际货币基金组织方案；在印度尼西亚导致苏哈托下台（1998年5月）（英文维基）。',
                source=W, wikidata='Q80880', start_month='7', start_day='2',
                links=[(THA, 'affected'), (IDN, 'affected'), (MYS, 'affected'), (PHL, 'affected'), (KOR, 'affected')])
    d.add_event(name_en='1990 Myanmar general election', name_zh='1990年缅甸议会选举', type='evt.election', start=1990,
                note_en='The first multi-party election since 1960 (27 May 1990), won in a landslide by Aung San Suu Kyi\'s National League for Democracy; the SLORC refused to transfer power (enwiki).',
                note_zh='1960年以来首次多党选举（1990年5月27日），昂山素季之全国民主联盟压倒性获胜；国家恢复法律和秩序委员会拒绝移交权力（英文维基）。',
                source=W, wikidata='Q4999446', start_month='5', start_day='27', links=[(MMR, 'party')])
    d.add_event(name_en='Rohingya genocide', name_zh='罗兴亚人种族灭绝', type='evt.mass_atrocity', start=2016, end=2017,
                note_en='The military clearance operations in Rakhine State (October 2016 – January 2017 and from August 2017) drove over 700,000 Rohingya into Bangladesh; persecution continued (enwiki).',
                note_zh='缅军于若开邦之清剿行动（2016年10月—2017年1月及2017年8月起）迫使逾70万罗兴亚人逃往孟加拉国；迫害持续（英文维基）。',
                source=W, wikidata='Q28136551', links=[(MMR, 'party')])
    d.add_event(name_en='2025–26 Myanmar general election', name_zh='2025年缅甸大选', type='evt.election', start=2025, end=2026,
                note_en='Held by the junta in three phases (28 December 2025 – 25 January 2026) only where it governed; the parliament it produced elected Min Aung Hlaing president (3 April 2026) (enwiki; AP).',
                note_zh='军政府分三阶段举行（2025年12月28日—2026年1月25日），仅限其所控制地区；所产生之议会选举敏昂莱为总统（2026年4月3日）（英文维基；美联社）。',
                source='enwiki;ap_myanmar_2026', wikidata='Q110362982', start_month='12', start_day='28', links=[(MMR, 'party')])

d.save()
