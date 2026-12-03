"""S135 — S3-G02-B7: Tai and Lao kingdoms — the seventh Southeast Asia batch.
PROPOSED 2026-11-12. Report notes/sessions/2026-11-12-S135-G02-B7.md. Template: changes/S134_G02_B6.py.

Polities (9): Sukhothai P00585, Lan Na P00618, Ayutthaya P00655, Lan Xang P00657, Vientiane P00860,
Luang Phrabang P00861, Champasak P00868, Thonburi P00891, Rattanakosin P00899.
Adds (S128 plan, R3 b: Tai müang tested singly): Phayao, Nan; under D3 a Chiang Mai (Ong Kham) 1727–1763 (S128 C112).
Records: Xian (C029), Suphannabhum (C030), Phrip Phri (C031), Yonok (C058), Muang Sua (C066), Muang Phuan (C067);
Kengtung (C063, X0334, deferred from B6) decided here (D5).

Switches (recommendation first; see the report):
  D1 Sukhothai's end:
      'a' 1438: Borommapan (Maha Thammaracha IV), the Phra Ruang heir whom Intharacha of Ayutthaya backed in the succession war
          of 1419, reigned to his death in 1438, when Borommarachathirat II installed his own son as viceroy and Sukhothai
          was "conquered and incorporated" (Britannica); backing one heir of the house is investiture, not an overlord's
          appointee (the R3 b reading used for the Shan states in S134); tributary from 1378, a phase and a vassal_of row.
    | 'b' 1419 (legacy): Ayutthaya's intervention in the succession is read as the overlord choosing the ruler (I5 V1).
  D2 Lan Na's start:
      'a' c. 1262: Mangrai, king of Ngoenyang from 1261, founded Chiang Rai (1262) and conquered Haripuñjaya (1292) and
          founded Chiang Mai (1296) as the same ruler and realm (enwiki "Mangrai": king of Ngoenyang 1261–1292, first king
          of Lan Na 1292–1311); the earlier Ngoenyang line is the traditional start (S128 C057 part).
    | 'b' 1292 (legacy; enwiki infobox): from the conquest of Haripuñjaya.
  D3 Chiang Mai 1727–1763 (S128 C112):
      'a' a new polity "Chiang Mai (Ong Kham)" c. 1727–1763: Chiang Mai revolted against the Restored Toungoo governor (1727),
          drove back the Burmese in 1727–1728 and 1731–1732 under Ong Kham, an exiled king of Luang Phrabang, submitted to
          Konbaung in 1757 (investiture, the house kept) and was retaken by force in January 1763; §3.3 fails for Lan Na
          (169 years, another house).
    | 'b' recorded defer, to the region close (a second span of Lan Na is ruled out: §3.3 allows a gap of at most 25 years,
          validator V6, and 1558–1727 is 169).
  D4 Ayutthaya's start (the Ayodhya/Xian question carried from S131):
      'a' 1351 (4 March, enwiki; Britannica "about 1350"): the kingdom's foundation by Uthong; Xian of the Chinese and
          Vietnamese records is a designation for one or more lower Chao Phraya polities (S128 C029 non_polity).
    | 'b' c. 1292: Xian's first embassy to the Yuan, read as Ayodhya (Baker and Pasuk), with 1292–1351 a phase.
  D5 Kengtung (X0334, deferred from B6):
      'a' i5_v1: its rulers were Lan Na princes appointed from Chiang Mai to the 15th century (enwiki's two saopha lists),
          and from 1557 a Burmese tributary whose saophas the Burmese crown confirmed or replaced; the years between rest on
          a chronicle list with gaps.
    | 'b' defer, to the region close.
  D6 Suphannabhum and Phrip Phri (S128 C030, C031):
      'a' i4 both: their pre-1351 rulers come from late chronicles and the 1684 Siamese Instructions; the Chinese records
          (Chen Li Fu 1200–1205, Pi-ch'a-pu-li in the 1290s, Su-men-bang 1349) are identified with them only by modern
          proposals, so R4's "agreed region" is not met.
    | 'b' defer both, to the region close.

Run from the repo root:  python changes/S135_G02_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S135_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')}
d = Data('.', session='S135')
DATE = '2026-11-12'
W = 'enwiki'
SUK, LANNA, AYU, LXG, VTE, LPB, CPS, THO, RAT = 'P00585', 'P00618', 'P00655', 'P00657', 'P00860', 'P00861', 'P00868', 'P00891', 'P00899'
HARI, LAVO, KHMER, TOU, RTOU, KON, HAN, THAI, NGUYEN, TAYSON, LE, MING, UK, FR3, KEDAH = (
    'P01593', 'P00277', 'P00327', 'P00746', 'P01608', 'P00887', 'P00611', 'P01102', 'P00917', 'P00898', 'P00708', 'P00664', 'P00859', 'P01033', 'P00175')
SEA = 'reg.southeast_asia'

# ------------------------------------------------------------------ sources
for args in [
        ('britannica_sukhothai', 'Encyclopaedia Britannica, "Sukhothai" and "Sukhothai kingdom"', 'https://www.britannica.com/place/Sukhothai', DATE,
         'Read through search extracts: after 1351 Sukhothai\'s influence waned and in 1438 the town was conquered and incorporated into the Ayutthaya kingdom; after Ramkhamhaeng\'s death (1298) the kingdom lost power and in 1438 was absorbed into Ayutthaya'),
        ('britannica_lan_na', 'Encyclopaedia Britannica, "Lan Na" and "Mangrai"', 'https://www.britannica.com/place/Lan-Na', DATE,
         'Read through search extracts: Lan Na one of the first major Tai kingdoms, dated 1296–1556; Mangrai (born 1239, died 1317) founded Chiang Mai (1296), the capital of Lan Na, which remained a major power until the 16th century'),
        ('britannica_lan_xang', 'Encyclopaedia Britannica, "Lan Xang" and "Laos: History"', 'https://www.britannica.com/place/Lan-Xang', DATE,
         'Read through search extracts: Lan Xang dated 1353–1707, flourishing from the 14th century until it split into Vien Chang and Luang Prabang in the 18th century; recorded Lao history begins with Fa Ngum, who founded Lan Xang with the help of Angkor; the south seceded as Champassak (1713)'),
        ('britannica_ayutthaya', 'Encyclopaedia Britannica, "Ayutthaya" and "Thailand: The Ayutthayan period, 1351–1767"', 'https://www.britannica.com/place/Ayutthaya-Thailand', DATE,
         'Read through search extracts: the town founded by Ramathibodi I about 1350; the sack of the city by the armies of Hsinbyushin in 1767 marked the end of the kingdom, the king and royal family deported to Burma'),
        ('britannica_taksin', 'Encyclopaedia Britannica, "Taksin" and "Thailand: The Thon Buri and Early Bangkok periods"', 'https://www.britannica.com/biography/Taksin', DATE,
         'Read through search extracts: king 1767–1782, who reunited Siam after 1767, established his capital at Thon Buri, repelled new Burmese attacks and defeated other contenders by 1770; died 6 April 1782'),
        ('britannica_rama_i', 'Encyclopaedia Britannica, "Rama I" and "Chakkri Dynasty"', 'https://www.britannica.com/biography/Rama-I', DATE,
         'Read through search extracts: Siamese king 1782–1809 and founder of the Chakkri dynasty; moved the capital to Bangkok and renovated the institutions of public life')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): no contemporary record in the first half; ', '证据等级B（I4 v1.24）：前半期无同时代记载；')

# ------------------------------------------------------------------ 1. polities: labels, enwiki titles, codes
d.set_polity(SUK, name_en='Sukhothai Kingdom', source='enwiki;britannica_sukhothai')
d.set_term('places', 'place.sukhotai', en='Sukhothai', source=W, reason='spelling as enwiki and the polity label')
for pid, title, src in [(SUK, 'Sukhothai Kingdom', 'enwiki;britannica_sukhothai'), (LANNA, 'Lanna Kingdom', 'enwiki;britannica_lan_na'),
                        (AYU, 'Ayutthaya Kingdom', 'enwiki;britannica_ayutthaya'), (LXG, 'Lan Xang', 'enwiki;britannica_lan_xang'),
                        (VTE, 'Kingdom of Vientiane', W), (LPB, 'Kingdom of Luang Phrabang', W), (CPS, 'Kingdom of Champasak', W),
                        (THO, 'Thonburi Kingdom', 'enwiki;britannica_taksin'), (RAT, 'Rattanakosin Kingdom (1782–1932)', 'enwiki;britannica_rama_i')]:
    d.set_polity(pid, enwiki=title, source=src)
d.set_polity(AYU, present_day_codes='THA;MMR', source='enwiki;cliopatria')
d.set_polity(LXG, present_day_codes='LAO;THA', source='enwiki;cliopatria')
d.set_polity(RAT, present_day_codes='THA;KHM;LAO', source='enwiki;cliopatria')
d.set_polity(SUK, founder_en='Si Inthrathit', founder_zh='室利膺陀罗铁', source=W)
d.set_polity(LANNA, founder_en='Mangrai', founder_zh='孟莱', source='enwiki;britannica_lan_na')
d.set_polity(LXG, founder_en='Fa Ngum', founder_zh='法昂', source='enwiki;britannica_lan_xang')
d.set_polity(THO, founder_en='Taksin', founder_zh='郑信', source='enwiki;britannica_taksin')
d.set_polity(RAT, founder_en='Rama I (Phutthayotfa Chulalok)', founder_zh='拉玛一世（帕佛陀约华朱拉洛）', source='enwiki;britannica_rama_i')

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='THA', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

R3N = ('Tai müang tested singly (standards v1.42 R3 b): ', '泰族勐逐一检验（标准v1.42 R3 b）：')
PHY = newp('phayao', tier='B', fields={'name_en': 'Phayao', 'name_zh': '帕尧', 'enwiki': 'Phayao Kingdom', 'founder_en': 'Ngammueang', 'founder_zh': '昂孟'},
    spans=[{'start': 1258, 'end': 1338, 'certainty': 'probable', 'source': 'enwiki;cliopatria',
            'note_en': 'S3-G02-B7 (S135): the Tai Yuan kingdom of the Ing valley around Phayao (Phukamyao). ' + R3N[0] + 'counted from Ngammueang (Ngam Muang), the first ruler attested outside the Phayao chronicle\'s royal genealogy, who succeeded in 1258; he ceded towns to Mangrai, conquered Pua (Nan) in 1263, and allied with Mangrai and Ram Khamhaeng (the "three kings"), acting as an equal of both. Ends when Kham Fu of Lan Na, with Phanong of Nan, sacked the two capitals and annexed Phayao (1338). Nominal start: 1096 or earlier (the founding by Chomtham in the Phayao chronicle, dated 1037–1131 in its versions; royal genealogy only, v1.16). Cliopatria draws "Phayao Kingdom" 1294–1343. ' + T_B[0] + 'Ngammueang and his successors are known from the 16th-century and later Chiang Mai, Phayao and Nan chronicles; no inscription or foreign record of the kingdom was read.',
            'note_zh': 'S3-G02-B7（S135）：英河流域以帕尧（普卡姚）为中心之傣阮王国。' + R3N[1] + '自昂孟（Ngam Muang）起算，其为帕尧编年史王系之外首位有据之君主，1258年继位；曾割城予孟莱，1263年征服普阿（难），与孟莱、兰甘亨结盟（“三王”），与二者相埒。以兰纳坎富联合难之帕农破其两都、并帕尧（1338年）而止。名义起始：1096年或更早（帕尧编年史所记宗坦建国，各本作1037—1131年；仅为王系，v1.16）。Cliopatria绘“帕尧王国”1294—1343年。' + T_B[1] + '昂孟及其继承者见于16世纪及其后之清迈、帕尧、难编年史；未读到该国之碑铭或外国记载。'}],
    phases=[P(1258, 1338, 'Ngammueang and his successors', '昂孟及其继承者',
              'The whole span (80 years; one phase, the reigns after Ngammueang being undated): Ngammueang\'s accession (1258), the loss of Thoeng and Chiang Kham to Mangrai, the conquest of Pua (1263) and its loss (c. 1320), the alliance of the three kings, Khamdaeng and Khamlue, until the Lan Na annexation (1338).',
              '全时段（80年；昂孟以后诸君无确年，故为一阶段）：昂孟即位（1258年），失登、清康于孟莱，征服普阿（1263年）及其失去（约1320年），三王之盟，坎登与坎吕，至并入兰纳（1338年）止。')],
    src='enwiki;cliopatria', reason='S3-G02-B7 (S135): S128 C055 add (R3 b)')

NAN = newp('nan', tier='B', fields={'name_en': 'Nan', 'name_zh': '难', 'enwiki': 'Nan Kingdom', 'founder_en': 'Phanong', 'founder_zh': '帕农'},
    spans=[{'start': 1323, 'end': 1449, 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
            'note_en': 'S3-G02-B7 (S135): the Kao (Tai) kingdom of the Nan basin, at Pua and from 1368 at Nan. ' + R3N[0] + 'counted from c. 1323, when the court of Pua crowned Phanong, heir of the old Phukha line, and ended Phayao\'s rule (enwiki infobox 1323; the text gives 1313 and 1320). It moved its capital to Phu Phiang Chae Haeng (1359) and Nan (1368), allied with Sukhothai by sworn inscriptions (the pact of 1393), was held by the lords of Phrae for some months (1399–1400) and was conquered by Tilokaraj of Lan Na (1449), who installed Phasaeng as a vassal; annexed in 1461. A proposal that Kham Fu of Lan Na held Pua after 1338 (Chaloemwut, from the Pu Khun Chit Khun Chot inscription) is noted, not followed. Nominal start: 1282 (the founding of Pua by Khun Fong; Phukha\'s line from 1269 is chronicle tradition). Not in Cliopatria. ' + T_B[0] + 'the first contemporary record read about is the Sukhothai–Nan pact inscription (1393), in the second half; no independent reference could be read, so certainty probable.',
            'note_zh': 'S3-G02-B7（S135）：难河流域之考（泰）族王国，都普阿，1368年起都难。' + R3N[1] + '自约1323年起算，其时普阿朝廷立旧普卡世系之继承人帕农，结束帕尧之统治（英文维基信息框作1323年；正文作1313、1320年）。1359年迁都普平切亨，1368年迁难；以誓约碑铭与素可泰结盟（1393年之盟），1399—1400年为帕府之主据有数月，1449年为兰纳提洛卡拉所征服，立帕盛为藩臣；1461年被并。有说兰纳坎富于1338年后据普阿（查伦武，据普坤吉坤措碑），记而不从。名义起始：1282年（坤丰建普阿；1269年起之普卡世系为编年史传说）。Cliopatria无此实体。' + T_B[1] + '所知最早同时代记载为素可泰—难盟誓碑（1393年），在后半期；未能读到独立资料，故确定性为probable。'}],
    phases=[P(1323, 1361, 'Phanong and Kranmueang at Pua', '帕农与甘孟都普阿',
              'From Phanong\'s accession and the end of Phayao\'s rule (c. 1323): the war with Lan Na over Phayao (1338), Kranmueang\'s move to Phu Phiang Chae Haeng (1359) and his poisoning, until Phakong\'s accession (1361).',
              '自帕农即位、帕尧统治结束（约1323年）起：与兰纳争帕尧之战（1338年），甘孟迁都普平切亨（1359年）及遭毒杀，至帕孔即位（1361年）止。'),
            P(1361, 1398, 'Phakong and Khamtan at Nan', '帕孔与坎丹都难',
              'From Phakong\'s accession (1361): the move to Nan (1368), the aid to Sukhothai against Ayutthaya (1376) and Khamtan\'s sworn alliance with Sukhothai (1393), until Srichanta\'s accession (1398).',
              '自帕孔即位（1361年）起：迁都难（1368年），援素可泰抗阿瑜陀耶（1376年），坎丹与素可泰立誓结盟（1393年），至西詹塔即位（1398年）止。'),
            P(1398, 1449, 'Srichanta to the Lan Na conquest', '西詹塔至兰纳征服',
              'From Srichanta\'s accession (1398): the Phrae conquest and Hung\'s restoration with Sukhothai\'s help (1399–1400), the succession war of 1433–1435, until Tilokaraj took Nan (1449).',
              '自西詹塔即位（1398年）起：帕府征服与洪借素可泰之助复位（1399—1400年），1433—1435年继承之争，至提洛卡拉取难（1449年）止。')],
    src=W, reason='S3-G02-B7 (S135): S128 C056 add (R3 b)')

CHM = None
CHM_NOTE = ('Chiang Mai revolted against the governor of the Restored Toungoo kings over taxation (1727): Thepsingh killed the governor, and Ong Kham, a former king of Luang Phrabang (1713–1723) living as a monk, was offered the throne; the city and the Ping valley drove back Burmese armies in 1727–1728 and 1731–1732 and held out as an independent city-state. Ong Kham submitted to Alaungpaya in 1757 and kept his throne (investiture: I5 holds); after his death his son Ong Chan and then the former monk Khihut held the city, which revolted with Siamese encouragement in 1761 and was retaken by Konbaung in January 1763.',
            '清迈因赋税反抗复兴东吁诸王之总督（1727年）：贴星杀总督，迎曾任琅勃拉邦王（1713—1723年）而出家之昂坎为王；清迈与平河流域于1727—1728、1731—1732年击退缅军，以独立城邦自守。1757年昂坎降于雍笈牙而保王位（册封：合于I5）；其卒后子昂占、继之以还俗僧人奇胡据城，1761年在暹罗鼓动下反叛，1763年1月为贡榜所复取。')
CHM_PH = [P(1727, 1759, 'Ong Kham\'s Chiang Mai', '昂坎之清迈',
            'From the revolt against the Toungoo governor (1727): Thepsingh\'s brief rule, Ong Kham\'s reign, the defeat of the Burmese armies (1727–1728, 1731–1732) and the submission to Alaungpaya (1757), until Ong Chan took over (1759).',
            '自反抗东吁总督（1727年）起：贴星短暂执政，昂坎在位，击退缅军（1727—1728、1731—1732年），降于雍笈牙（1757年），至昂占接管（1759年）止。'),
          P(1759, 1763, 'Ong Chan and Khihut', '昂占与奇胡',
            'Short phase: the last years of the city-state, with their own character (a revolt against the new overlord). From Ong Chan\'s takeover (1759): Khihut\'s rule and the revolt of 1761, until Konbaung retook Chiang Mai (1763).',
            '短阶段：城邦末年，自成一期（反抗新宗主）。自昂占接管（1759年）起：奇胡执政与1761年之反叛，至贡榜复取清迈（1763年）止。')]
if SW['D3'] == 'a':
    CHM = newp('chiangmai', fields={'name_en': 'Chiang Mai', 'name_zh': '清迈', 'qualifier_en': 'Ong Kham', 'qualifier_zh': '昂坎', 'founder_en': 'Thepsingh', 'founder_zh': '贴星'},
        spans=[{'start': 1727, 'end': 1763, 'certainty': 'probable', 'source': 'enwiki;cliopatria',
                'note_en': 'S3-G02-B7 (S135) D3 a: the independent city-state of Chiang Mai and the Ping valley (S128 C112; enwiki has no article: Lan Na, Ong Kham and the List of rulers of Lan Na). ' + CHM_NOTE[0] + ' A new polity: §3.3 fails for Lan Na (169 years after 1558, another house). Cliopatria draws "Lan Na" 1734–1761. ' + T_A[0] + 'the Burmese royal records of the campaigns of 1727–1732 and 1757–1763 (compiled in the Konbaung chronicles), within the first half; not read.',
                'note_zh': 'S3-G02-B7（S135）D3 a：清迈与平河流域之独立城邦（S128 C112；英文维基无专条：见兰纳、昂坎及兰纳君主列表）。' + CHM_NOTE[1] + '为新政权：对兰纳不合§3.3（1558年后169年，王室不同）。Cliopatria绘“兰纳”1734—1761年。' + T_A[1] + '缅甸王室所记1727—1732、1757—1763年之战事（辑入贡榜编年史），在前半期；未读原文。'}],
        phases=CHM_PH, src='enwiki;cliopatria', reason='S3-G02-B7 (S135) D3 a: S128 C112 add (new polity; §3.3 fails for Lan Na)')
NEWP = (PHY, NAN) + ((CHM,) if CHM else ())

# ------------------------------------------------------------------ 3. names
NAMES = [
    (SUK, 'alternative', 'Sukhodaya', '素可泰（梵名）', '', '', 'Sanskrit form of the name ("dawn of happiness")', '名称之梵语形式（意为“幸福之黎明”）'),
    (LANNA, 'alternative', 'Babai Xifu', '八百媳妇', '', '', 'Name in the Yuan and Ming records ("eight hundred wives"), first attested in 1292', '元明记载之称，首见于1292年'),
    (LANNA, 'alternative', 'Zinme', '清迈（缅称）', '', '', 'Burmese name after the capital (Zinme, Yun Pyi)', '缅甸以都城称之（Zinme，又称庸国）'),
    (AYU, 'alternative', 'Krung Tai', '泰国（古称）', '', '', 'The kingdom\'s own name ("Tai country"); foreigners called it Siam', '本国自称（意为“泰之国”）；外人称暹罗'),
    (AYU, 'alternative', 'Xianluo', '暹罗', '', '', 'Name in the Ming records (Xianluohu 暹羅斛 until 1377, then Xianluo)', '明代记载之称（1377年前作暹罗斛，其后作暹罗）'),
    (LXG, 'alternative', 'Lan Xang Hom Khao', '澜沧（全称）', '', '', 'Full name ("land of a million elephants and the white parasol")', '全称（意为“百万大象与白伞之地”）'),
    (LXG, 'alternative', 'Laowo', '老挝', '', '', 'Name in the Ming records (the Laowo pacification commission 老撾軍民宣慰使司)', '明代记载之称（老挝军民宣慰使司）'),
    (VTE, 'alternative', 'Vieng Chan', '万象（永珍）', '', '', 'Lao name of the capital', '都城之老挝语名'),
    (LPB, 'alternative', 'Nanzhang', '南掌', '', '', 'Name in the Qing records for the kingdom at Luang Phrabang', '清代记载对琅勃拉邦王国之称'),
    (CPS, 'alternative', 'Bassac', '巴沙', '', '', 'Name after its seat in French and older European usage', '法国及旧欧洲文献以其驻地称之'),
    (THO, 'alternative', 'Krung Thonburi', '吞武里京', '', '', 'Name after the capital', '以都城称之'),
    (RAT, 'historiographic', 'Bangkok period', '曼谷王朝时期', '', '', 'Name of the period in Western historiography (Britannica: Early Bangkok period)', '西方史学对该时期之称（大英百科：早期曼谷时期）'),
    (PHY, 'alternative', 'Phukamyao', '普卡姚', '', '', 'Old name of the kingdom in the Phayao chronicle', '帕尧编年史中该国之旧称'),
    (NAN, 'alternative', 'Mueang Pua', '勐普阿', '', '', 'Name after the first capital (Pua, to 1359)', '以首都普阿（至1359年）称之'),
    (NAN, 'alternative', 'Kao state', '考国', '', '', 'Name after its people, the Kao', '以其民考人称之'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans
SUK_END = 1438 if SW['D1'] == 'a' else 1419
d.set_span(SUK, 1, end=SUK_END, certainty='probable', source='enwiki;britannica_sukhothai', drop_phases=True,
           note_en='Founded when Pho Khun Bang Klang Hao (Si Inthrathit), with Pho Khun Pha Mueang, rose against the Khmer-appointed governor of Sukhothai (traditionally 1238). Ram Khamhaeng (1279–1298) made it the leading Tai power with tributaries from Martaban to Luang Prabang and Nakhon Si Thammarat; they broke away after his death. Ayutthaya invaded in 1349 and Sukhothai became its tributary (1378), with its centre at Song Khwae (Phitsanulok). '
                   + ('In the succession war after Maha Thammaracha III\'s death (1419) Intharacha of Ayutthaya backed one heir of the house, Borommapan (Maha Thammaracha IV), who reigned to his death (1438): backing an heir of the house is investiture (as the Shan states, S134; S135 D1 a). Ends in 1438, when Borommarachathirat II installed his son Ramesuan as viceroy with Ayutthayan officials and Sukhothai was "conquered and incorporated" (Britannica); the Northern Cities were merged into Ayutthaya in the 15th and 16th centuries. '
                      if SW['D1'] == 'a' else
                      'Ends in 1419, when Intharacha of Ayutthaya settled the succession war after Maha Thammaracha III\'s death and installed Borommapan (I5 V1; S135 D1 b); Sukhothai was annexed in 1438. ')
                   + 'Nominal start: c. 1127 or earlier (the city-state of the chronicles). ' + T_A[0] + 'the Ram Khamhaeng inscription (No. 1; its date and authenticity are debated) and the inscriptions of Li Thai, with the Yuan records of embassies from 1292, within the first half.',
           note_zh='坡坤邦克朗昊（室利膺陀罗铁）与坡坤帕孟起兵反抗高棉所任素可泰总督而建（传统作1238年）。兰甘亨（1279—1298年）使之成为泰族首强，朝贡国自莫塔马至琅勃拉邦与洛坤；其卒后纷纷离去。1349年阿瑜陀耶入侵，1378年素可泰为其朝贡国，中心移至双溪（彭世洛）。'
                   + ('摩诃达摩罗阇三世卒后（1419年）继承之争中，阿瑜陀耶因陀罗差支持本家族继承人之一波隆摩班（摩诃达摩罗阇四世），其在位至卒（1438年）：支持本家族继承人属册封（同掸邦，S134；S135 D1 a）。以1438年波隆摩罗阇二世任其子拉梅萱为副王、携阿瑜陀耶官员入驻、素可泰被“征服并入”（大英百科）而止；北方诸城于15—16世纪并入阿瑜陀耶。'
                      if SW['D1'] == 'a' else
                      '以1419年阿瑜陀耶因陀罗差平定摩诃达摩罗阇三世卒后之继承之争、立波隆摩班（I5 V1；S135 D1 b）而止；1438年素可泰被并。')
                   + '名义起始：约1127年或更早（编年史所记之城邦）。' + T_A[1] + '兰甘亨碑（第一碑；其年代与真伪有争议）及立泰诸碑，与1292年起元代所记遣使，在前半期。')
LANNA_START = 1262 if SW['D2'] == 'a' else 1292
d.set_span(LANNA, 1, start=LANNA_START, start_precision='circa' if SW['D2'] == 'a' else '', certainty='probable', source='enwiki;britannica_lan_na', drop_phases=True,
           note_en=(('Counted from Mangrai, who became king of Ngoenyang (Chiang Saen) in 1261 and founded Chiang Rai (1262), from which he took Phayao\'s towns, conquered Haripuñjaya (1292) and founded Chiang Mai (1296) as the same ruler and realm (enwiki "Mangrai": king of Ngoenyang 1261–1292, first king of Lan Na 1292–1311; S135 D2 a); Britannica dates Lan Na from 1296. '
                     if SW['D2'] == 'a' else
                     'Counted from Mangrai\'s conquest of Haripuñjaya (1292; S135 D2 b; enwiki infobox), Chiang Mai founded in 1296; nominal start c. 1262 (Mangrai at Ngoenyang and Chiang Rai). ')
                    + 'Lan Na annexed Phayao (1338) and Nan (1449), fought Ayutthaya (1441–1474) and reached its height under Tilokaraj; after succession struggles (1538–1551) and the reign of a Lao prince (Setthathirath, 1546–1547) Bayinnaung took Chiang Mai and Mekuti surrendered (2 April 1558): a Burmese tributary from then on (§3.3a), its later rulers Burmese appointees (1564–). The Ngoenyang line before Mangrai is the traditional start (S128 C057). ' + T_A[0] + 'the Yuan records of Babai Xifu from 1292 and the Lan Na inscriptions, within the first half.'),
           note_zh=(('自孟莱起算：其1261年为恩央（清盛）王，1262年建清莱，由此取帕尧诸城，1292年征服哈里奔猜，1296年建清迈，始终为同一君主与王国（英文维基“孟莱”：1261—1292年为恩央王，1292—1311年为兰纳首王；S135 D2 a）；大英百科以1296年为兰纳之始。'
                     if SW['D2'] == 'a' else
                     '自孟莱征服哈里奔猜（1292年；S135 D2 b；英文维基信息框）起算，1296年建清迈；名义起始约1262年（孟莱据恩央、清莱）。')
                    + '兰纳并帕尧（1338年）与难（1449年），与阿瑜陀耶交战（1441—1474年），提洛卡拉时鼎盛；继承之争（1538—1551年）及老挝王子（塞塔提拉，1546—1547年）在位后，莽应龙取清迈，梅库提于1558年4月2日投降：此后为缅甸朝贡国（§3.3a），后来之君主为缅甸所委（1564年起）。孟莱以前之恩央世系为传统起始（S128 C057）。' + T_A[1] + '1292年起元代所记八百媳妇及兰纳碑铭，在前半期。'))
AYU_START = 1351 if SW['D4'] == 'a' else 1292
d.set_span(AYU, 1, start=AYU_START, start_precision='' if SW['D4'] == 'a' else 'circa', certainty='certain' if SW['D4'] == 'a' else 'disputed',
           source='enwiki;britannica_ayutthaya', drop_phases=True,
           note_en=(('Founded on 4 March 1351, when Uthong (Ramathibodi I), lord of Lavo and heir of Suphannaphum and Phrip Phri, moved his court to the island of Ayodhya (Britannica: about 1350). The city and the polity of Ayodhya existed before 1351, and Baker and Pasuk read Xian of the Yuan records (embassies from 1292) as Ayodhya; but Xian may denote several port polities (Vickery, Ishii), so 1351 is kept (S128 C029; S135 D4 a). Nominal start: c. 1292 (Xian\'s first embassy). '
                     if SW['D4'] == 'a' else
                     'Counted from c. 1292, Xian\'s first embassy to the Yuan, reading Xian as Ayodhya (Baker and Pasuk; S135 D4 b); the kingdom\'s conventional foundation by Uthong (4 March 1351) is a phase boundary. Xian may also denote several port polities (Vickery, Ishii), so disputed. ')
                    + 'The Suphannaphum and Uthong houses alternated until 1409; Ayutthaya took Angkor (1431), absorbed Sukhothai (1438) and under Trailokanat built the centralised administration. Ends when Bayinnaung took the city (2 August 1569) and installed Maha Thammaracha as his vassal (I5 V1; the dependency gap 1569–1584, §3.3a). ' + T_A[0] + 'the Ming records of Xianluohu\'s embassies from 1370 and the Si Sattha and Ayutthaya inscriptions, within the first half.'),
           note_zh=(('1351年3月4日，华富里之主、素攀那普与碧武里之继承者乌通（拉玛铁菩提一世）迁朝廷于阿瑜陀耶岛而建（大英百科：约1350年）。1351年前阿瑜陀耶城与其政权已存在，贝克与帕素以元代记载之“暹”（1292年起遣使）为阿瑜陀耶；然“暹”或指数个港口政权（维克里、石井），故仍取1351年（S128 C029；S135 D4 a）。名义起始：约1292年（暹首次遣使）。'
                     if SW['D4'] == 'a' else
                     '自约1292年暹首次遣使于元起算，以暹为阿瑜陀耶（贝克与帕素；S135 D4 b）；乌通传统建国（1351年3月4日）为阶段分界。“暹”或亦指数个港口政权（维克里、石井），故标争议。')
                    + '素攀那普与乌通两系交替至1409年；阿瑜陀耶取吴哥（1431年），并素可泰（1438年），戴莱洛迦纳时建立集权行政。以莽应龙取城（1569年8月2日）、立摩诃昙摩罗差为藩臣（I5 V1；1569—1584年为依附中断，§3.3a）而止。' + T_A[1] + '1370年起明代所记暹罗斛遣使及室利沙塔碑与阿瑜陀耶碑铭，在前半期。'))
d.set_span(AYU, 2, certainty='certain', source='enwiki;britannica_ayutthaya',
           note_en='After a dependency gap (1569–1584: a vassal of the First Toungoo Empire under a king Bayinnaung installed), Naresuan, son of the vassal king Maha Thammaracha, renounced Burmese overlordship (1584) and defeated the Burmese armies (1584–1593; the dynasty and title continued, §3.3a). The Prasat Thong and Ban Phlu Luang kings made Ayutthaya a centre of Asian trade; Narai\'s court received French embassies (1685, 1687) until the revolution of 1688. Ends when Konbaung took and destroyed the city after a 14-month siege (7 April 1767) and carried off the royal family (Britannica).',
           note_zh='经依附中断（1569—1584年：为第一东吁帝国藩属，国王为莽应龙所立）后，藩王摩诃昙摩罗差之子那瑞宣宣布脱离缅甸宗主（1584年），击败缅军（1584—1593年；王朝与称号延续，§3.3a）。巴萨通与班普銮诸王使阿瑜陀耶成为亚洲贸易中心；那莱朝廷接待法国使团（1685、1687年），至1688年革命止。以贡榜围城十四月后取城并毁之（1767年4月7日）、掳王室而止（大英百科）。')
d.set_span(LXG, 1, certainty='certain', source='enwiki;britannica_lan_xang',
           note_en='Founded when Fa Ngum, a Lao prince raised at Angkor, took Muang Sua with a Khmer army and was crowned king of Lan Xang Hom Khao (1353; Britannica 1353–1707). Samsenthai\'s census (1376) and the long 15th century were followed by the Đại Việt invasion (1479–1484), Photisarath\'s Buddhist reforms and Setthathirath\'s move of the capital to Vientiane (1560). Ends when Bayinnaung took Vientiane (1574) and installed Voravongsa I as his vassal (I5 V1), with Burmese-appointed kings and an interregnum after (the gap 1574–1591, §3.3a). Nominal start: 698 (Muang Sua under the Khun Lo line, chronicle tradition; S128 C066). ' + T_A[0] + 'the Ming records of Laowo from 1402 and the Lao inscriptions of the 15th century, within the first half.',
           note_zh='在吴哥长大之老挝王子法昂借高棉军取勐斯瓦，加冕为澜沧王（1353年；大英百科1353—1707年）而建。三森泰户口清查（1376年）与漫长之15世纪后，有大越入侵（1479—1484年）、波提沙拉之佛教改革及塞塔提拉迁都万象（1560年）。以莽应龙取万象（1574年）、立沃拉翁萨一世为藩臣（I5 V1）而止，其后为缅甸所立诸王及空位期（1574—1591年为中断，§3.3a）。名义起始：698年（坤罗世系之勐斯瓦，编年史传说；S128 C066）。' + T_A[1] + '1402年起明代所记老挝及15世纪老挝碑铭，在前半期。')
d.set_span(LXG, 2, certainty='probable', source=W,
           note_en='After a dependency gap (1574–1591: Burmese-appointed kings, then an interregnum), Nokeo Koumane, son of Setthathirath, released by Nanda Bayin, was crowned at Vientiane (1591) and declared independence (the same house and title, §3.3a; the enwiki infobox ends Burmese vassalage in 1594). Sourigna Vongsa\'s reign (1638–1694) was the kingdom\'s second golden age. Ends with the partition after the succession wars: Setthathirath II held Vientiane and Kingkitsarat was crowned at Luang Phrabang (1707), the south seceding as Champasak (1713).',
           note_zh='经依附中断（1574—1591年：缅甸所立诸王，继之以空位）后，塞塔提拉之子诺乔·库曼为南达勃因所释，1591年于万象加冕并宣布独立（同一王室与称号，§3.3a；英文维基信息框以1594年结束缅甸藩属）。苏里亚翁萨在位（1638—1694年）为王国之第二黄金时代。以继承战争后之分裂而止：塞塔提拉二世据万象，吉萨拉于琅勃拉邦加冕（1707年），南部于1713年分立为占巴塞。')
d.set_span(VTE, 1, certainty='probable', source='enwiki;britannica_lan_xang',
           note_en='The kingdom of Setthathirath II (Sai Ong Hue) at Vientiane after the partition of Lan Xang (1707). A Burmese vassal from 1765 (tribute and levies, the house kept: I5 holds). Ends when Thonburi\'s army under Chao Phraya Chakri took Vientiane (1779) and carried off the Emerald Buddha and the royal family; afterwards Bangkok appointed or confirmed its kings (I5 V1), and Anouvong\'s rebellion failed (1826–1828). Cliopatria draws "Vientiane" to 1827.',
           note_zh='澜沧分裂（1707年）后塞塔提拉二世（赛翁顺）在万象之王国。1765年起为缅甸藩属（纳贡出兵，王室不变：合于I5）。以吞武里军在却克里统率下取万象（1779年）、携玉佛与王室而去而止；其后曼谷委任或认可其王（I5 V1），阿努冯之起事失败（1826—1828年）。Cliopatria绘“万象”至1827年。')
d.set_span(LPB, 1, certainty='probable', source='enwiki;britannica_lan_xang',
           note_en='The kingdom of Kingkitsarat at Luang Phrabang after the partition of Lan Xang (1707), with Muang Phuan as a tributary. It repelled a Vietnamese invasion (1749) and became a Burmese vassal (1764–1765; the house kept: I5 holds). Ends when Surinyavong II submitted to Thonburi (1779); Bangkok then held the royal family and confirmed or installed its kings (I5 V1), and it came under French protection in 1893. Cliopatria draws it to 1894 (the date check +115).',
           note_zh='澜沧分裂（1707年）后吉萨拉在琅勃拉邦之王国，盆蛮为其朝贡国。1749年击退越南入侵，1764—1765年为缅甸藩属（王室不变：合于I5）。以苏林亚冯二世降于吞武里（1779年）而止；其后曼谷扣押王室、认可或委任其王（I5 V1），1893年归法国保护。Cliopatria绘至1894年（日期核对+115）。')
d.set_span(CPS, 1, certainty='probable', source='enwiki;britannica_lan_xang',
           note_en='The southern Lao kingdom of Nokasad, grandson of Sourigna Vongsa, at Champasak (Bassac), which seceded from Vientiane (1713; Britannica). Ends when Thonburi\'s army occupied it (1778) and made it a dependency; Sayakumane was taken to Bangkok and later rulers were appointed by Siam (I5 V1). Cliopatria draws it to 1894 (the date check +116).',
           note_zh='苏里亚翁萨之孙诺卡萨在占巴塞（巴沙）之南部老挝王国，1713年脱离万象（大英百科）。以吞武里军占领（1778年）并使之附属而止；萨亚库曼被带往曼谷，其后之君主由暹罗委任（I5 V1）。Cliopatria绘至1894年（日期核对+116）。')
d.set_span(THO, 1, certainty='certain', source='enwiki;britannica_taksin',
           note_en='Phraya Tak (Taksin) broke out of besieged Ayutthaya (January 1767), raised an army at Chanthaburi, seized Thonburi (6 November 1767) and was crowned there on 28 December 1767; by 1770 he had defeated the rival regimes of Phimai, Phitsanulok, Sawangburi and Nakhon Si Thammarat (Britannica). Ends when Taksin was deposed (1 April 1782) and Chao Phraya Chakri took the throne (6 April). ' + T_A[0] + 'the Qing and Thonburi records of Taksin\'s embassies (from 1767) and the royal chronicles, within the first half.',
           note_zh='披耶达（郑信）于1767年1月突围出阿瑜陀耶，在尖竹汶募兵，1767年11月6日取吞武里，12月28日在此加冕；至1770年平定披迈、彭世洛、沙旺武里与洛坤诸割据政权（大英百科）。以郑信被废（1782年4月1日）、昭披耶却克里即位（4月6日）而止。' + T_A[1] + '清廷与吞武里所记郑信遣使（1767年起）及王室编年史，在前半期。')
d.set_span(RAT, 1, certainty='certain', source='enwiki;britannica_rama_i',
           note_en='Founded when Chao Phraya Chakri took the throne as Rama I (6 April 1782) and moved the capital to Bangkok (Britannica). The Chakri kings repelled Burma (1785–1786), annexed Vientiane (1828) and fought Vietnam over Cambodia; Mongkut opened Siam by the Bowring Treaty (1855) and Chulalongkorn built a centralised state while ceding Lao and Cambodian lands to France (1893, 1904, 1907) and the northern Malay states to Britain (1909). Ends with the revolution of 24 June 1932, which made Siam a constitutional monarchy (S12: the Kingdom of Thailand is a new polity). ' + T_A[0] + 'the royal decrees and the Burney Treaty (1826), within the first half.',
           note_zh='昭披耶却克里以拉玛一世即位（1782年4月6日）并迁都曼谷而建（大英百科）。却克里诸王击退缅甸（1785—1786年），并万象（1828年），为柬埔寨与越南交战；蒙固以《宝宁条约》（1855年）开放暹罗，朱拉隆功建立集权国家，同时割老挝、柬埔寨之地予法国（1893、1904、1907年）及北部马来诸邦予英国（1909年）。以1932年6月24日革命使暹罗成为君主立宪国而止（S12：泰王国为新政权）。' + T_A[1] + '王室诏令与《伯尼条约》（1826年），在前半期。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for pid in NEWP:
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]

SUK_PH = [P(1238, 1279, 'Si Inthrathit and Ban Mueang', '室利膺陀罗铁与班孟',
            'From the rising against the Khmer governor (1238): the Phra Ruang dynasty founded and Sukhothai\'s rule extended over the upper Chao Phraya valley, until Ram Khamhaeng\'s accession (1279).',
            '自反抗高棉总督（1238年）起：帕銮王朝建立，素可泰统治扩及湄南河上游，至兰甘亨即位（1279年）止。'),
          P(1279, 1298, 'Ram Khamhaeng', '兰甘亨',
            'From Ram Khamhaeng\'s accession (1279): the tributaries from Martaban to Luang Prabang and Nakhon Si Thammarat, the alliance with Mangrai and Ngammueang, the Sukhothai script and the embassies to the Yuan (1292–), until his death (1298).',
            '自兰甘亨即位（1279年）起：朝贡国自莫塔马至琅勃拉邦与洛坤，与孟莱、昂孟结盟，素可泰文字与遣使于元（1292年起），至其卒（1298年）止。'),
          P(1298, 1347, 'Loe Thai and Ngua Nam Thum', '乐泰与牛南统',
            'From Loe Thai\'s accession (1298): the tributaries broke away (Martaban 1319, Tak to Lan Na 1321, Suphan Buri), until the succession crisis and Li Thai\'s accession (1347).',
            '自乐泰即位（1298年）起：朝贡国纷纷离去（莫塔马1319年，达府归兰纳1321年，素攀武里），至继承危机与立泰即位（1347年）止。'),
          P(1347, 1368, 'Li Thai (Maha Thammaracha I)', '立泰（摩诃达摩罗阇一世）',
            'From Li Thai\'s accession (1347): the Traibhumikatha, the Sri Lankan Buddhist order and the inscriptions, the Ayutthayan invasion (1349) and the move to Song Khwae, until his death (1368).',
            '自立泰即位（1347年）起：《三界经》、锡兰佛教僧团与诸碑铭，阿瑜陀耶入侵（1349年）与迁至双溪，至其卒（1368年）止。'),
          P(1368, 1419, 'Maha Thammaracha II and III', '摩诃达摩罗阇二世与三世',
            'From Lue Thai\'s accession (1368): submission to Ayutthaya as a tributary (1378), the alliance with Nan and the reign of Sai Lue Thai, until the succession war (1419).',
            '自律泰即位（1368年）起：降为阿瑜陀耶之朝贡国（1378年），与难结盟，赛律泰在位，至继承之争（1419年）止。')]
if SW['D1'] == 'a':
    SUK_PH.append(P(1419, 1438, 'Borommapan (Maha Thammaracha IV)', '波隆摩班（摩诃达摩罗阇四世）',
                    'From Borommapan\'s accession with Ayutthaya\'s backing (1419): the last Phra Ruang king at Song Khwae, a tributary of Ayutthaya, until his death and the installation of Ayutthaya\'s viceroy (1438).',
                    '自波隆摩班借阿瑜陀耶支持即位（1419年）起：双溪之末代帕銮王，为阿瑜陀耶朝贡国，至其卒与阿瑜陀耶副王之任（1438年）止。'))
rp(SUK, SUK_PH, 'enwiki;britannica_sukhothai')

LN_PH = ([P(1262, 1292, 'Mangrai at Chiang Rai', '孟莱都清莱',
             'From Mangrai\'s foundation of Chiang Rai (c. 1262): the conquest of the Kok valley, the towns taken from Phayao and the alliance of the three kings, until the conquest of Haripuñjaya (1292).',
             '自孟莱建清莱（约1262年）起：征服谷河流域，自帕尧取城，三王之盟，至征服哈里奔猜（1292年）止。')] if SW['D2'] == 'a' else []) + [
         P(LANNA_START if SW['D2'] == 'b' else 1292, 1355, 'Mangrai and his sons', '孟莱及其子孙',
           ('From the conquest of Haripuñjaya (1292): Chiang Mai founded (1296), the Yuan expeditions against Babai Xifu (1301–1303), the wars of Mangrai\'s sons and the annexation of Phayao (1338), until Kue Na\'s accession (1355).'),
           ('自征服哈里奔猜（1292年）起：建清迈（1296年），元征八百媳妇（1301—1303年），孟莱诸子之争与并帕尧（1338年），至库纳即位（1355年）止。')),
         P(1355, 1441, 'Kue Na to Sam Fang Kaen', '库纳至三芳甘',
           'From Kue Na\'s accession (1355): the Sri Lankan Buddhist order brought from Sukhothai (1369) and Wat Phra That Doi Suthep (1386), Saen Muang Ma\'s peace and the Ming wars, until Tilokaraj\'s accession (1441).',
           '自库纳即位（1355年）起：自素可泰引入锡兰佛教僧团（1369年），建双龙寺（1386年），森孟玛之治与明军之战，至提洛卡拉即位（1441年）止。'),
         P(1441, 1487, 'Tilokaraj', '提洛卡拉',
           'From Tilokaraj\'s accession (1441): the war with Ayutthaya (1441–1474), the conquest of Nan (1449) and the Shan borderlands, and the Buddhist council at Chiang Mai, until his death (1487).',
           '自提洛卡拉即位（1441年）起：与阿瑜陀耶之战（1441—1474年），征服难（1449年）及掸族边地，清迈之佛教结集，至其卒（1487年）止。'),
         P(1487, 1526, 'Yot Chiang Rai and Kaeo', '尤清莱与盖奥',
           'From Yot Chiang Rai\'s accession (1487): the golden age of Lan Na art and Pali learning under Kaeo, and the wars with Ayutthaya (1507–1513), until Ket\'s accession (1526).',
           '自尤清莱即位（1487年）起：盖奥时兰纳艺术与巴利学术之黄金时代，与阿瑜陀耶之战（1507—1513年），至吉特即位（1526年）止。'),
         P(1526, 1558, 'Ket to Mekuti', '吉特至梅库提',
           'From Ket\'s accession (1526): his deposition and restoration (1538–1543), the queen Chiraprapha and the Lao prince Setthathirath, the interregnum (1547–1551) and Mekuti, until Bayinnaung took Chiang Mai (1558).',
           '自吉特即位（1526年）起：其被废与复位（1538—1543年），女王吉拉帕拉帕与老挝王子塞塔提拉，空位期（1547—1551年）与梅库提，至莽应龙取清迈（1558年）止。')]
rp(LANNA, LN_PH, 'enwiki;britannica_lan_na')

AYU_PH = ([P(1292, 1351, 'Ayodhya (Xian)', '阿瑜陀耶城（暹）',
              'From Xian\'s first embassy to the Yuan (c. 1292): the port polity of Ayodhya and its neighbours, the war with Champa (1313–1315) and Wang Dayuan\'s account, until Uthong\'s foundation of the kingdom (1351).',
              '自暹首次遣使于元（约1292年）起：阿瑜陀耶港口政权及其邻邦，与占婆之战（1313—1315年），汪大渊之记载，至乌通建国（1351年）止。')] if SW['D4'] == 'b' else []) + [
          P(1351, 1409, 'Uthong and the Suphannaphum house', '乌通与素攀那普系',
            'From the foundation by Uthong (1351): the rivalry of the Uthong (Lavo) and Suphannaphum houses, the campaigns against Sukhothai, Lan Na and Angkor, and the Ming embassies, until Intharacha\'s accession (1409).',
            '自乌通建国（1351年）起：乌通（华富里）系与素攀那普系之争，征素可泰、兰纳与吴哥，遣使于明，至因陀罗差即位（1409年）止。'),
          P(1409, 1448, 'Intharacha and Borommarachathirat II', '因陀罗差与波隆摩罗阇二世',
            'From Intharacha\'s accession (1409): the Suphannaphum house\'s rule, the capture of Angkor (1431) and the absorption of Sukhothai (1438), until Trailokanat\'s accession (1448).',
            '自因陀罗差即位（1409年）起：素攀那普系统治，取吴哥（1431年），并素可泰（1438年），至戴莱洛迦纳即位（1448年）止。'),
          P(1448, 1488, 'Trailokanat', '戴莱洛迦纳',
            'From Trailokanat\'s accession (1448): the reforms of the civil and military departments and the sakdina ranks, the war with Lan Na (1441–1474) from Phitsanulok, until his death (1488).',
            '自戴莱洛迦纳即位（1448年）起：文武二部与萨迪纳等级之改革，自彭世洛与兰纳交战（1441—1474年），至其卒（1488年）止。'),
          P(1488, 1548, 'Ramathibodi II to Yotfa', '拉玛铁菩提二世至约法',
            'From Borommarachathirat III\'s accession (1488): Ramathibodi II\'s long reign, the first Portuguese embassy (1511) and Portuguese gunners, Chairacha\'s wars and the regency of Si Sudachan, until Maha Chakkraphat\'s accession (1548).',
            '自波隆摩罗阇三世即位（1488年）起：拉玛铁菩提二世长期在位，葡萄牙首次遣使（1511年）与葡萄牙炮手，猜拉差之战与西素达占摄政，至摩诃查克拉帕即位（1548年）止。'),
          P(1548, 1569, 'Maha Chakkraphat to the first fall', '摩诃查克拉帕至首次陷落',
            'From Maha Chakkraphat\'s accession (1548): the Burmese wars of 1547–1549, 1563–1564 and 1568–1569, until Bayinnaung took Ayutthaya (1569).',
            '自摩诃查克拉帕即位（1548年）起：1547—1549、1563—1564、1568—1569年诸缅暹战争，至莽应龙取阿瑜陀耶（1569年）止。'),
          P(1584, 1629, 'Naresuan and his successors', '那瑞宣及其继承者',
            'From the renunciation of Burmese overlordship (1584): Naresuan\'s victories (1584–1593) and campaigns in Burma, Cambodia and Lan Na, the Dutch and Japanese trade under Ekathotsarot and Songtham, until Prasat Thong\'s accession (1629).',
            '自宣布脱离缅甸宗主（1584年）起：那瑞宣之胜利（1584—1593年）及征缅、柬、兰纳，艾卡托沙罗与宋探时之荷兰、日本贸易，至巴萨通即位（1629年）止。'),
          P(1629, 1688, 'Prasat Thong and Narai', '巴萨通与那莱',
            'From Prasat Thong\'s accession (1629): the royal trade monopolies, Narai\'s court at Lopburi, the French embassies and Phaulkon, until the revolution of 1688.',
            '自巴萨通即位（1629年）起：王室贸易专营，那莱在华富里之朝廷，法国使团与华尔康，至1688年革命止。'),
          P(1688, 1733, 'Phetracha to Thai Sa', '碧差拉差至泰沙',
            'From Phetracha\'s accession in the revolution of 1688: the expulsion of the French garrison, the rice trade with China and the succession wars, until Borommakot\'s accession (1733).',
            '自碧差拉差借1688年革命即位起：逐法国驻军，对华大米贸易，继承之争，至波隆摩阁即位（1733年）止。'),
          P(1733, 1767, 'Borommakot to the second fall', '波隆摩阁至二次陷落',
            'From Borommakot\'s accession (1733): the revival of the Sangha and the mission to Kandy (1753), then the Konbaung invasions (1759–1760, 1765–1767), until the fall of Ayutthaya (1767).',
            '自波隆摩阁即位（1733年）起：僧团复兴与遣僧至康提（1753年），继之以贡榜入侵（1759—1760、1765—1767年），至阿瑜陀耶陷落（1767年）止。')]
rp(AYU, AYU_PH, 'enwiki;britannica_ayutthaya')

rp(LXG, [P(1353, 1372, 'Fa Ngum', '法昂',
           'From Fa Ngum\'s coronation (1353): the conquest of Vientiane (1356), the Khorat plateau and the upper Mekong with a Khmer army, and Theravada Buddhism brought from Angkor, until his exile (1372).',
           '自法昂加冕（1353年）起：借高棉军征服万象（1356年）、呵叻高原与湄公河上游，自吴哥引入上座部佛教，至其被逐（1372年）止。'),
         P(1372, 1428, 'Samsenthai and Lan Kham Daeng', '三森泰与兰坎登',
           'From Samsenthai\'s accession (1372): the census of 1376 and the organisation of the müang, the Ming commission (1402), until Lan Kham Daeng\'s death (1428).',
           '自三森泰即位（1372年）起：1376年户口清查与诸勐之组织，明设宣慰司（1402年），至兰坎登卒（1428年）止。'),
         P(1428, 1479, 'The succession crisis and Chakkaphat', '继承危机与查卡帕',
           'From Phommathat\'s accession (1428): seven short reigns under the regent Nang Keo Phimpha, the interregnum (1438–1441) and Chakkaphat Phaen Phaeo\'s reign, until the Đại Việt invasion (1479).',
           '自蓬玛塔即位（1428年）起：女摄政娘乔披帕下之七位短命君主，空位期（1438—1441年），查卡帕平沛在位，至大越入侵（1479年）止。'),
         P(1479, 1548, 'Suvanna Banlang to Photisarath', '苏万那班朗至波提沙拉',
           'From Suvanna Banlang\'s accession (1479): the Đại Việt war (1479–1484), Visoun\'s restoration of the court and the Phra Bang, and Photisarath\'s Buddhist reforms and wars with Lan Na and Ayutthaya, until his death (1548).',
           '自苏万那班朗即位（1479年）起：大越战争（1479—1484年），维孙重振宫廷并迎勃拉邦佛，波提沙拉之佛教改革及与兰纳、阿瑜陀耶之战，至其卒（1548年）止。'),
         P(1548, 1574, 'Setthathirath', '塞塔提拉',
           'From Setthathirath\'s accession (1548): the capital moved to Vientiane (1560), That Luang and Haw Phra Kaew built, the defence against Bayinnaung, Sen Soulintha\'s regency, until the Burmese took Vientiane (1574).',
           '自塞塔提拉即位（1548年）起：迁都万象（1560年），建塔銮与玉佛寺，抵御莽应龙，森苏林塔摄政，至缅军取万象（1574年）止。'),
         P(1591, 1638, 'Nokeo Koumane to Vichai', '诺乔·库曼至维猜',
           'From Nokeo Koumane\'s coronation and independence (1591): the recovery from Burmese rule, short reigns and court factions, until Sourigna Vongsa\'s accession (1638).',
           '自诺乔·库曼加冕独立（1591年）起：自缅甸统治中恢复，短命君主与朝廷派系，至苏里亚翁萨即位（1638年）止。'),
         P(1638, 1694, 'Sourigna Vongsa', '苏里亚翁萨',
           'From Sourigna Vongsa\'s accession (1638): the second golden age, the Dutch visit of Van Wuysthoff (1641) and the borders agreed with Ayutthaya and Đại Việt, until his death (1694).',
           '自苏里亚翁萨即位（1638年）起：第二黄金时代，荷兰人范武伊斯托夫来访（1641年），与阿瑜陀耶、大越议定疆界，至其卒（1694年）止。'),
         P(1694, 1707, 'The succession wars', '继承战争',
           'From Tian Thala\'s usurpation (1694): Nan Tharat and Setthathirath II, who took Vientiane with Vietnamese help (1698), and the princes\' revolt in the north, until the partition (1707).',
           '自田塔拉篡位（1694年）起：南塔拉与借越南之助取万象之塞塔提拉二世（1698年），北方诸王子叛离，至分裂（1707年）止。')], 'enwiki;britannica_lan_xang')
rp(VTE, [P(1707, 1730, 'Setthathirath II', '塞塔提拉二世',
           'From the partition of Lan Xang (1707): Setthathirath II at Vientiane, the loss of the south to Champasak (1713), until his death (1730).',
           '自澜沧分裂（1707年）起：塞塔提拉二世都万象，南部分立为占巴塞（1713年），至其卒（1730年）止。'),
         P(1730, 1779, 'Ong Long and Ong Boun', '昂龙与昂本',
           'From Ong Long\'s accession (1730): the wars with Luang Phrabang, Burmese overlordship from 1765, Ong Boun\'s alliance with Burma, until Thonburi took Vientiane (1779).',
           '自昂龙即位（1730年）起：与琅勃拉邦之战，1765年起受缅甸宗主，昂本与缅甸结盟，至吞武里取万象（1779年）止。')])
rp(LPB, [P(1707, 1749, 'Kingkitsarat to Inthasom', '吉萨拉至因塔宋',
           'From the partition of Lan Xang (1707): Kingkitsarat\'s coronation, Ong Kham\'s deposition (1723) and Inthasom\'s long reign, until his death (1749).',
           '自澜沧分裂（1707年）起：吉萨拉加冕，昂坎被废（1723年），因塔宋长期在位，至其卒（1749年）止。'),
         P(1749, 1779, 'Inthaphom to Surinyavong II', '因塔蓬至苏林亚冯二世',
           'From Inthaphom\'s accession (1749): the Vietnamese invasion repelled, Burmese overlordship from 1764–1765, until the submission to Thonburi (1779).',
           '自因塔蓬即位（1749年）起：击退越南入侵，1764—1765年起受缅甸宗主，至降于吞武里（1779年）止。')])
rp(CPS, [P(1713, 1738, 'Nokasad', '诺卡萨',
           'From the secession from Vientiane (1713): Nokasad\'s kingdom at Champasak and the Lao settlement of the Khorat plateau (Suwannaphum 1718), until his death (1738).',
           '自脱离万象（1713年）起：诺卡萨都占巴塞之王国，老挝人移居呵叻高原（素旺那普1718年），至其卒（1738年）止。'),
         P(1738, 1778, 'Sayakumane', '萨亚库曼',
           'From Sayakumane\'s accession (1738): the kingdom\'s widest extent along the Mekong, until Thonburi occupied it (1778).',
           '自萨亚库曼即位（1738年）起：沿湄公河之最大疆域，至吞武里占领（1778年）止。')])
rp(THO, [P(1767, 1782, 'Taksin', '郑信',
           'The whole span (15 years): Taksin\'s capture of Thonburi and coronation (1767), the defeat of the regional regimes (1768–1770), the conquest of Chiang Mai (1775), the Burmese invasion of 1775–1776, the conquest of the Lao kingdoms (1778–1779) and the Cambodian campaigns, until his deposition (1782).',
           '全时段（15年）：郑信取吞武里并加冕（1767年），平定各地割据（1768—1770年），取清迈（1775年），1775—1776年缅军入侵，征服老挝诸国（1778—1779年）与用兵柬埔寨，至其被废（1782年）止。')], 'enwiki;britannica_taksin')
rp(RAT, [P(1782, 1809, 'Rama I', '拉玛一世',
           'From Rama I\'s accession (1782): Bangkok founded, the Nine Armies\' War (1785–1786) and the Three Seals Law (1805), until his death (1809).',
           '自拉玛一世即位（1782年）起：建曼谷，九军之战（1785—1786年），《三印法典》（1805年），至其卒（1809年）止。'),
         P(1809, 1851, 'Rama II and Rama III', '拉玛二世与三世',
           'From Rama II\'s accession (1809): the Burney Treaty (1826), the destruction of Vientiane (1827–1828) and the wars with Vietnam over Cambodia (1833–1845), until Rama III\'s death (1851).',
           '自拉玛二世即位（1809年）起：《伯尼条约》（1826年），毁万象（1827—1828年），为柬埔寨与越南交战（1833—1845年），至拉玛三世卒（1851年）止。'),
         P(1851, 1868, 'Mongkut', '蒙固',
           'From Mongkut\'s accession (1851): the Bowring Treaty (1855) and the treaties with the Western powers, the loss of Cambodia\'s suzerainty to France (1867), until his death (1868).',
           '自蒙固即位（1851年）起：《宝宁条约》（1855年）及与西方列强之条约，柬埔寨宗主权归法国（1867年），至其卒（1868年）止。'),
         P(1868, 1910, 'Chulalongkorn', '朱拉隆功',
           'From Chulalongkorn\'s accession (1868): the Front Palace crisis (1874–1875), the abolition of slavery and corvée, the ministries and the monthon system, the crisis of 1893 and the treaties of 1907 and 1909, until his death (1910).',
           '自朱拉隆功即位（1868年）起：前宫危机（1874—1875年），废奴与徭役，设各部与省府制，1893年危机及1907、1909年条约，至其卒（1910年）止。'),
         P(1910, 1932, 'Vajiravudh and Prajadhipok', '瓦吉拉武与巴差提朴',
           'From Vajiravudh\'s accession (1910): the Palace Revolt (1912), Siam in the First World War (1917) and the revision of the unequal treaties, the depression under Prajadhipok, until the revolution of 1932.',
           '自瓦吉拉武即位（1910年）起：宫廷政变未遂（1912年），暹罗参加第一次世界大战（1917年）与修订不平等条约，巴差提朴时之经济萧条，至1932年革命止。')], 'enwiki;britannica_rama_i')

# ------------------------------------------------------------------ 6. RULERS (enwiki "List of monarchs of Thailand" (Sukhothai, Ayutthaya, Thonburi, Chakri tables),
#     "List of rulers of Lan Na", "List of monarchs of Laos" (Lan Xang, Vientiane, Luang Phrabang, Champasak tables), "Phayao Kingdom",
#     "Nan Kingdom" (text and the inscription/chronicle comparison), "Lan Na" and "Ong Kham"; about 60 minutes)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
def drop(rid, why, src=W):
    d.delete_ruler(rid, reason=why, source=src)
def ren(rid, why, **f):
    d.rename_ruler(rid, reason=why, source=W, **f)
LMT = ('list (enwiki "List of monarchs of Thailand")', '名录（英文维基“泰国君主列表”）')
LLN = ('list (enwiki "List of rulers of Lan Na", after the Chiang Mai Chronicle)', '名录（英文维基“兰纳君主列表”，据清迈编年史）')
LML = ('list (enwiki "List of monarchs of Laos")', '名录（英文维基“老挝君主列表”）')
def ok(rid, cert='probable', nen='', nzh='', lst=LMT, src=W):
    R(rid, src=src, certainty=cert, note_en=nen or lst[0], note_zh=nzh or lst[1])
# --- Sukhothai
for rid in ('R009795', 'R009796', 'R009797', 'R009798', 'R009799', 'R009800'):
    ok(rid)
R('R009797', src='enwiki;britannica_sukhothai', certainty='probable', note_en=LMT[0] + '; Britannica: died 1298', note_zh=LMT[1] + '；大英百科：卒于1298年')
ren('R009801', 'the list\'s Maha Thammaracha II is Lue Thai (the legacy name belongs to his son)', name_en='Lue Thai', name_zh='律泰', alt_name_en='Maha Thammaracha II', alt_name_zh='摩诃达摩罗阇二世')
R('R009801', end=1400, certainty='probable', note_en=LMT[0] + '; a tributary of Ayutthaya from 1378', note_zh=LMT[1] + '；1378年起为阿瑜陀耶朝贡国')
ren('R009802', 'the list\'s Maha Thammaracha III is Sai Lue Thai (Sai Songkhram was Ram Khamhaeng\'s son, regent in 1298)', name_en='Sai Lue Thai', name_zh='赛律泰', alt_name_en='Maha Thammaracha III', alt_name_zh='摩诃达摩罗阇三世')
R('R009802', start=1400, end=1419, certainty='probable', note_en=LMT[0], note_zh=LMT[1])
add(SUK, 'Sai Songkhram', '赛颂堪', 1298, 1298, title='title.regent', role='regent', cert='disputed',
    nen=LMT[0] + ': son of Ram Khamhaeng, regent before Loe Thai\'s accession', nzh=LMT[1] + '：兰甘亨之子，乐泰即位前摄政')
if SW['D1'] == 'a':
    add(SUK, 'Borommapan', '波隆摩班', 1419, 1438, cert='probable', alt_en='Maha Thammaracha IV', alt_zh='摩诃达摩罗阇四世',
        nen=LMT[0] + ': won the succession war against his brother Phaya Ram with Intharacha\'s backing (1419; 1424 in the Sukhothai article)', nzh=LMT[1] + '：借因陀罗差之支持在继承之争中胜其兄帕耶兰（1419年；素可泰条作1424年）')
# --- Lan Na
R('R012975', src='enwiki;britannica_lan_na', start=LANNA_START, start_precision='circa' if SW['D2'] == 'a' else '', certainty='probable',
  note_en=('King of Ngoenyang from 1261 and of Lan Na from 1292 (enwiki "Mangrai"); end 1311 (list) or 1317 (Britannica, the Chiang Mai Chronicle)'),
  note_zh='1261年起为恩央王，1292年起为兰纳王（英文维基“孟莱”）；卒年1311年（名录）或1317年（大英百科、清迈编年史）')
for rid, alt in (('R012976', '1311/1318–1325/1327'), ('R012977', '1325/1327–1334/1338'), ('R012978', '1334/1338–1336/1345'), ('R012979', '1337/1345–1355/1367'), ('R012980', '1355/1367–1385/1388')):
    R(rid, certainty='disputed', note_en=LLN[0] + f'; the chronicles differ ({alt})', note_zh=LLN[1] + f'；诸编年史互异（{alt}）')
R('R012981', end=1402, certainty='probable', note_en=LLN[0], note_zh=LLN[1])
R('R012982', start=1402, certainty='probable', note_en=LLN[0] + '; end 1441 or 1442', note_zh=LLN[1] + '；卒年1441或1442年')
for rid in ('R012983', 'R012984'):
    ok(rid, lst=LLN)
R('R012985', end=1526, certainty='probable', note_en=LLN[0], note_zh=LLN[1])
R('R012986', end=1538, certainty='probable', note_en=LLN[0] + ': first reign, deposed by his son Chai', note_zh=LLN[1] + '：首次在位，为其子猜所废')
add(LANNA, 'Chai', '猜', 1538, 1543, cert='probable', nen=LLN[0] + ': son of Ket and Chiraprapha; deposed his father', nzh=LLN[1] + '：吉特与吉拉帕拉帕之子；废其父')
add(LANNA, 'Ket', '吉特', 1543, 1545, cert='probable', nen=LLN[0] + ': second reign', nzh=LLN[1] + '：第二次在位')
ok('R012987', lst=LLN)
R('R023513', end=1547, certainty='probable', note_en=LLN[0] + ': the Lao prince (son of Photisarath) on the Lan Na throne, who returned to Lan Xang (1547); interregnum 1547–1551', note_zh=LLN[1] + '：老挝王子（波提沙拉之子）登兰纳王位，1547年返澜沧；1547—1551年空位')
R('R012988', certainty='probable', note_en=LLN[0] + ': saopha of Mong Nai of Mangrai\'s line; surrendered to Bayinnaung (2 April 1558), a vassal to 1564', note_zh=LLN[1] + '：孟莱后裔之孟乃土司；1558年4月2日降于莽应龙，为藩臣至1564年')
# --- Chiang Mai 1727–1763 (D3: new polity or second Lan Na span)
for en, zh, s, e, nen, nzh in [('Thepsingh', '贴星', 1727, 1727, 'A commoner who killed the Burmese governor and held the city briefly', '杀缅甸总督并短暂据城之平民'),
                               ('Ong Kham', '昂坎', 1727, 1759, 'Former king of Luang Phrabang (1713–1723), offered the throne; to 1759 in the list, to his death in 1769 in the enwiki article', '前琅勃拉邦王（1713—1723年），受迎为王；名录作至1759年，英文维基本条作至其卒（1769年）'),
                               ('Ong Chan', '昂占', 1759, 1761, 'Son of Ong Kham', '昂坎之子'),
                               ('Khihut', '奇胡', 1761, 1763, 'A former monk of Wat Duang Dee who took over from Ong Chan; ruled to the Burmese reconquest', '端迪寺还俗僧人，代昂占执政；至缅甸复取止')] if CHM else []:
    add(CHM, en, zh, s, e, cert='disputed' if en == 'Ong Kham' else 'probable', nen=LLN[0] + ': ' + nen, nzh=LLN[1] + '：' + nzh)
# --- Ayutthaya
for rid in ('R013345', 'R013346', 'R013347', 'R013348', 'R013349', 'R013351', 'R013352', 'R013353', 'R013354', 'R013355', 'R013356', 'R013359',
            'R013360', 'R013361', 'R013365', 'R013366', 'R013367', 'R013368', 'R013369', 'R013371', 'R013372', 'R013373', 'R013374', 'R013375',
            'R013376', 'R013377', 'R013379'):
    ok(rid, cert='certain' if rid >= 'R013365' else 'probable', src='enwiki;britannica_ayutthaya' if rid in ('R013345', 'R013379') else W)
R('R013350', certainty='disputed', note_en=LMT[0] + ': 1395–1405 in the list, 1395–1409 elsewhere; deposed by Intharacha', note_zh=LMT[1] + '：名录作1395—1405年，他处作1395—1409年；为因陀罗差所废')
R('R013357', end=1533, certainty='probable', note_en=LMT[0] + ': a child king of five months', note_zh=LMT[1] + '：在位五月之幼主')
R('R013358', start=1533, certainty='probable', note_en=LMT[0], note_zh=LMT[1])
R('R013362', end=1564, certainty='certain', note_en=LMT[0] + ': first reign; taken to Pegu after the war of 1563–1564', note_zh=LMT[1] + '：首次在位；1563—1564年战后被带往勃固')
add(AYU, 'Maha Chakkraphat', '摩诃查克拉帕', 1568, 1569, cert='probable', nen=LMT[0] + ': second reign as co-king with his son, died during the siege', nzh=LMT[1] + '：与其子共治之第二次在位，卒于围城中')
R('R013363', start=1564, certainty='certain', note_en=LMT[0] + ': king under Burmese overlordship from 1564 (the house\'s own heir: investiture); captured when the city fell (1569)', note_zh=LMT[1] + '：1564年起在缅甸宗主下为王（本家族继承人：册封）；城陷时被俘（1569年）')
R('R013364', certainty='certain', note_en=LMT[0] + ': king from 1569 as Bayinnaung\'s vassal (the dependency gap); counted from his renunciation of Burmese overlordship (1584)', note_zh=LMT[1] + '：1569年起为莽应龙之藩王（依附中断期）；自其宣布脱离缅甸宗主（1584年）起计')
add(AYU, 'Athittayawong', '阿提耶翁', 1629, 1629, cert='certain', nen=LMT[0] + ': reigned 36 days, deposed by Prasat Thong', nzh=LMT[1] + '：在位36日，为巴萨通所废')
R('R013370', certainty='certain', note_en=LMT[0] + ': to 1655 in the list, 1656 elsewhere', note_zh=LMT[1] + '：名录作至1655年，他处作1656年')
R('R013378', certainty='certain', note_en=LMT[0] + ': abdicated after three months; co-king again during the siege of 1759–1760', note_zh=LMT[1] + '：三月后退位；1759—1760年围城时复为共治王')
# --- Lan Xang
R('R013413', src='enwiki;britannica_lan_xang', start=1353, end=1372, certainty='certain', note_en=LML[0] + ': crowned 5 January 1353; exiled to Nan (1372)', note_zh=LML[1] + '：1353年1月5日加冕；被逐至难（1372年）')
R('R013414', start=1372, certainty='certain', note_en=LML[0], note_zh=LML[1])
R('R013415', start=1417, certainty='probable', note_en=LML[0], note_zh=LML[1])
for rid in ('R013416', 'R013417', 'R013418'):
    ok(rid, lst=LML)
R('R013419', end=1432, certainty='probable', note_en=LML[0] + ': reigned five months', note_zh=LML[1] + '：在位五月')
add(LXG, 'Lusai', '鲁赛', 1432, 1433, cert='probable', nen=LML[0] + ': reigned six months', nzh=LML[1] + '：在位六月')
add(LXG, 'Khai Bua Ban', '凯布班', 1433, 1436, cert='probable', nen=LML[0] + ': grandson of Samsenthai', nzh=LML[1] + '：三森泰之孙')
add(LXG, 'Kham Keut', '坎科', 1436, 1438, cert='disputed', nen=LML[0] + ': illegitimate son of Samsenthai', nzh=LML[1] + '：三森泰之庶子')
ren('R013420', 'the list\'s name; she held power behind the seven short reigns and reigned briefly herself (1438)', name_en='Nang Keo Phimpha', name_zh='娘乔披帕', alt_name_en='Maha Devi', alt_name_zh='摩诃提毗')
R('R013420', role='monarch', title_id='title.queen', start=1438, end=1438, certainty='disputed', note_en=LML[0] + ': a daughter of Fa Ngum who made and unmade the kings of 1428–1438; killed in 1438; interregnum 1438–1441', note_zh=LML[1] + '：法昂之女，废立1428—1438年诸王；1438年被杀；1438—1441年空位')
drop('R013421', 'the same king as Chakkaphat Phaen Phaeo (Sai Tia Kaphut was his earlier name); the list has one reign 1441–1479')
ren('R013422', 'the list\'s name', name_en='Chakkaphat Phaen Phaeo', name_zh='查卡帕平沛', alt_name_en='Sai Tia Kaphut', alt_name_zh='赛提亚卡普')
R('R013422', certainty='certain', note_en=LML[0] + ': son of Samsenthai', note_zh=LML[1] + '：三森泰之子')
ok('R013423', lst=LML)
R('R013424', start=1486, end=1495, certainty='probable', note_en=LML[0], note_zh=LML[1])
R('R013425', start=1495, end=1500, certainty='probable', note_en=LML[0] + ': under his uncle\'s regency 1495–1497', note_zh=LML[1] + '：1495—1497年由其叔摄政')
R('R013426', start=1500, certainty='certain', note_en=LML[0], note_zh=LML[1])
for rid in ('R013427', 'R013428'):
    ok(rid, cert='certain', lst=LML)
add(LXG, 'Nokeo Koumane', '诺乔·库曼', 1571, 1572, cert='probable', nen=LML[0] + ': first reign as an infant under his grandfather\'s regency, deposed by him', nzh=LML[1] + '：首次在位，尚在襁褓，由外祖父摄政，后为其所废')
R('R013429', start=1572, end=1574, certainty='probable', note_en=LML[0] + ': first reign 1572–1575 (to the Burmese conquest here); a Burmese vassal again 1580–1582', note_zh=LML[1] + '：首次在位1572—1575年（此处至缅甸征服止）；1580—1582年复为缅甸藩王')
R('R013433', certainty='certain', note_en=LML[0] + ': crowned at Vientiane (1591) and declared independence', note_zh=LML[1] + '：于万象加冕（1591年）并宣布独立')
R('R013434', end=1621, certainty='probable', note_en=LML[0], note_zh=LML[1])
add(LXG, 'Oupagnouvarath', '乌帕努瓦拉', 1621, 1622, cert='probable', nen=LML[0] + ': son of Voravongsa II', nzh=LML[1] + '：沃拉翁萨二世之子')
for rid in ('R013435', 'R013436', 'R013437'):
    ok(rid, lst=LML)
add(LXG, 'Vichai', '维猜', 1637, 1638, cert='probable', nen=LML[0] + ': son of Mon Keo', nzh=LML[1] + '：孟乔之子')
ren('R013438', 'the list\'s name (the legacy "Vongsa" is a short form)', name_en='Sourigna Vongsa', name_zh='苏里亚翁萨')
R('R013438', start=1638, certainty='certain', note_en=LML[0] + ': the second golden age of Lan Xang; enwiki "Sourigna Vongsa" gives 1637 for his accession', note_zh=LML[1] + '：澜沧之第二黄金时代；英文维基本条作1637年即位')
add(LXG, 'Tian Thala', '田塔拉', 1694, 1695, cert='probable', nen=LML[0] + ': a senior minister who usurped the throne for six months', nzh=LML[1] + '：篡位六月之重臣')
add(LXG, 'Nan Tharat', '南塔拉', 1695, 1698, cert='probable', nen=LML[0] + ': grandson of Vichai', nzh=LML[1] + '：维猜之孙')
ren('R013439', 'the list\'s Setthathirath II (Sai Ong Hue), nephew of Sourigna Vongsa', name_en='Setthathirath II', name_zh='塞塔提拉二世', alt_name_en='Sai Ong Hue', alt_name_zh='赛翁顺')
R('R013439', start=1698, certainty='probable', note_en=LML[0] + ': took Vientiane with Vietnamese help (1698); king of Vientiane after the partition (1707–1730)', note_zh=LML[1] + '：借越南之助取万象（1698年）；分裂后为万象王（1707—1730年）')
# --- Vientiane, Luang Phrabang, Champasak
R('R016178', certainty='certain', note_en=LML[0], note_zh=LML[1])
ren('R016178', 'his personal name as an alternative', alt_name_en='Sai Ong Hue', alt_name_zh='赛翁顺')
ok('R016179', lst=LML, nen=LML[0] + ': a Burmese vassal from 1765', nzh=LML[1] + '：1765年起为缅甸藩王')
R('R016180', end=1779, certainty='probable', note_en=LML[0] + ': first reign to the Siamese capture of Vientiane (1779); restored as a Siamese vassal (1780–1781)', note_zh=LML[1] + '：首次在位至暹罗取万象（1779年）；复为暹罗藩王（1780—1781年）')
ren('R016180', 'the list\'s spelling', name_en='Ong Boun', name_zh='昂本')
R('R016185', certainty='probable', note_en=LML[0] + ': crowned in 1706 or 1707', note_zh=LML[1] + '：1706或1707年加冕')
ok('R016186', lst=LML, nen=LML[0] + ': deposed by Inthasom (1723); later king at Chiang Mai (1727–)', nzh=LML[1] + '：为因塔宋所废（1723年）；后为清迈王（1727年起）')
ok('R016187', lst=LML)
ren('R016188', 'the list\'s name', name_en='Inthaphom', name_zh='因塔蓬', alt_name_en='Intharavongsa', alt_name_zh='因塔拉冯萨')
R('R016188', certainty='probable', note_en=LML[0] + ': repelled the Vietnamese invasion and abdicated in favour of his brother (1749)', note_zh=LML[1] + '：击退越南入侵后让位于其兄（1749年）')
ren('R016189', 'the list\'s spelling', name_en='Sotika Koumane', name_zh='索提卡·库曼')
R('R016189', certainty='disputed', note_en=LML[0] + ': a Burmese vassal from 1764–1765; abdicated by 1768 or died by 1771', note_zh=LML[1] + '：1764—1765年起为缅甸藩王；1768年前退位或1771年前卒')
R('R016190', certainty='disputed', note_en=LML[0] + ': succeeded by 1768 (abdication) or seized the throne by 1771; submitted to Thonburi (1779)', note_zh=LML[1] + '：1768年前因让位继立，或1771年前夺位；降于吞武里（1779年）')
R('R016248', end=1738, certainty='probable', note_en=LML[0] + ': grandson of Sourigna Vongsa', note_zh=LML[1] + '：苏里亚翁萨之孙')
R('R016249', start=1738, certainty='probable', note_en=LML[0] + ': reigned to 1791, a Siamese vassal after 1778', note_zh=LML[1] + '：在位至1791年，1778年后为暹罗藩王')
# --- Thonburi, Rattanakosin
R('R016448', src='enwiki;britannica_taksin', certainty='certain', note_en=LMT[0] + ': crowned 28 December 1767, deposed 1 April 1782', note_zh=LMT[1] + '：1767年12月28日加冕，1782年4月1日被废')
for rid in ('R016629', 'R016630', 'R016631', 'R016632', 'R016633', 'R016634'):
    ok(rid, cert='certain', src='enwiki;britannica_rama_i' if rid == 'R016629' else W)
R('R016635', certainty='certain', note_en=LMT[0] + ': reigned to his abdication in 1935; a constitutional monarch after the revolution of 1932 (the Kingdom of Thailand, P01102)', note_zh=LMT[1] + '：在位至1935年退位；1932年革命后为立宪君主（泰王国，P01102）')
# --- Phayao and Nan (adds)
PHN = ('enwiki "Phayao Kingdom" and "Ngammueang" (the Phayao and Chiang Mai chronicles)', '英文维基“帕尧王国”“昂孟”（帕尧、清迈编年史）')
add(PHY, 'Ngammueang', '昂孟', 1258, '', ep='unknown', cert='probable', alt_en='Ngam Muang', alt_zh='昂孟',
    nen=PHN[0] + ': succeeded his father Mingmueang (1258); retired to Mueang Ngao, his death undated (some sources give 1298 without evidence)', nzh=PHN[1] + '：继其父明孟（1258年）；退居勐鄂，卒年无考（或作1298年，无据）')
add(PHY, 'Khamlue', '坎吕', '', 1338, sp='unknown', cert='probable',
    nen=PHN[0] + ': son of Khamdaeng (whose reign is undated, so he is not listed); fled when Lan Na and Nan sacked Phayao (1338)', nzh=PHN[1] + '：坎登之子（坎登在位无年代，故不列）；兰纳与难破帕尧时出奔（1338年）')
NANN = ('enwiki "Nan Kingdom" (the Nan chronicle; the Pu Khun Chit Khun Chot inscription lists the kings differently)', '英文维基“难王国”（难编年史；普坤吉坤措碑所列诸王不同）')
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Phanong', '帕农', 1323, 1353, 'circa', '', 'disputed', 'heir of the Phukha line, crowned at Pua when it threw off Phayao (1313, 1320 or 1323)', '普卡世系之继承人，普阿脱离帕尧时加冕（1313、1320或1323年）'),
        ('Kranmueang', '甘孟', 1353, 1361, '', '', 'probable', 'moved the capital to Phu Phiang Chae Haeng (1359); poisoned on Ayutthaya\'s order', '迁都普平切亨（1359年）；奉阿瑜陀耶之命被毒杀'),
        ('Phakong', '帕孔', 1361, '', '', 'unknown', 'probable', 'moved the capital to Nan (1368); aided Sukhothai against Ayutthaya (1376)', '迁都难（1368年）；援素可泰抗阿瑜陀耶（1376年）'),
        ('Khamtan', '坎丹', '', 1398, 'unknown', '', 'probable', 'swore the alliance with Sukhothai (1393); poisoned at his consecration', '与素可泰立誓结盟（1393年）；受灌顶时被毒杀'),
        ('Srichanta', '西詹塔', 1398, 1399, '', '', 'probable', 'killed when the lords of Phrae took Nan (1399)', '帕府之主取难时被杀（1399年）'),
        ('Hung', '洪', 1400, '', '', 'unknown', 'probable', 'brother of Srichanta, restored with a Sukhothai army (1400)', '西詹塔之弟，借素可泰军复位（1400年）'),
        ('Intakaenthao', '因塔干陶', 1433, 1434, '', '', 'probable', 'first reign; imprisoned by his brothers', '首次在位；为其弟所囚'),
        ('Phaeng', '平', 1434, 1435, '', '', 'probable', 'seized the throne; killed in an elephant duel', '夺位；象战中被杀'),
        ('Intakaenthao', '因塔干陶', 1435, 1449, '', '', 'probable', 'second reign with Sukhothai\'s (or Ayutthaya\'s) help; fled to Chaliang when Tilokaraj took Nan (1449)', '借素可泰（或阿瑜陀耶）之助第二次在位；提洛卡拉取难时逃往查良（1449年）')]:
    add(NAN, en, zh, s, e, sp=sp, ep=ep, cert=cert, nen=NANN[0] + ': ' + nen, nzh=NANN[1] + '：' + nzh)
# V14: an English alternative name needs a Chinese one
ALL = (SUK, LANNA, AYU, LXG, VTE, LPB, CPS, THO, RAT) + NEWP
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)', source=W)

# ------------------------------------------------------------------ 7. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.chiang_rai', 'Chiang Rai', '清莱', 'Chiang Rai', '清莱', 'THA', 'Chiang Rai', 'Mangrai\'s capital (1262–)', '孟莱之都城（1262年起）')
term('place.song_khwae', 'Song Khwae', '双溪', 'Phitsanulok', '彭世洛', 'THA', 'Phitsanulok', 'Sukhothai\'s centre from 1347; Ayutthaya\'s capital 1463–c. 1488', '1347年起素可泰之中心；1463—约1488年阿瑜陀耶之都城')
term('place.phayao', 'Phayao', '帕尧', 'Phayao', '帕尧', 'THA', 'Phayao', 'Capital of the Phayao kingdom', '帕尧王国之都城')
term('place.pua', 'Pua', '普阿', 'Pua district', '普阿县', 'THA', 'Pua district', 'First capital of Nan (to 1359)', '难之首都（至1359年）')
term('place.nan', 'Nan', '难', 'Nan', '难', 'THA', 'Nan, Thailand', 'Capital of Nan from 1368', '1368年起难之都城')
for pid_, req in [('place.sukhotai', 'Sukhothai Historical Park'), ('place.chiang_mai', 'Chiang Mai'), ('place.ayutthaya', 'Ayutthaya Historical Park'),
                  ('place.luang_prabang', 'Luang Prabang'), ('place.vientiane', 'Vientiane'), ('place.thonburi', 'Thonburi'), ('place.bangkok', 'Bangkok')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)

OLD = (SUK, LANNA, AYU, LXG, VTE, LPB, CPS, THO, RAT)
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
THV = ('rel.theravada_buddhism', 'official')
MANDALA = ('A king over the müang (city-principalities) of his realm, whose lords held their own lands under oath and tribute (the mandala)', '国王统辖境内诸勐（城邦），其主依誓约与贡赋各领其地（曼荼罗）')
# Sukhothai
s_, e_ = span_of(SUK)
att(SUK, 'government_type', 'gov.mon', '', s_, e_, 'true', *MANDALA, 'probable')
att(SUK, 'capital', 'place.sukhotai', 'seat', 1238, 1347, 'true')
att(SUK, 'capital', 'place.song_khwae', 'seat', 1347, e_, 'false', 'Song Khwae (Phitsanulok) the centre of power under Ayutthaya\'s overlordship (enwiki infobox 1347–1438)', '受阿瑜陀耶宗主时以双溪（彭世洛）为权力中心（英文维基信息框1347—1438年）')
att(SUK, 'ethnic_group', 'eth.thai', 'ruling', s_, e_, 'true')
att(SUK, 'language', 'lang.thai', 'official', s_, e_, 'true', 'Old Thai in the Sukhothai script (from 1283)', '素可泰文字所书之古泰语（1283年起）')
att(SUK, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
att(SUK, 'religion', *THV, s_, e_, 'true', 'Sri Lankan Theravada brought from Nakhon Si Thammarat under Ram Khamhaeng; the forest monks under Li Thai', '兰甘亨时自洛坤引入锡兰上座部；立泰时之林居僧团', 'probable')
att(SUK, 'religion', 'rel.tai_folk_religion', 'major', s_, e_, 'false', 'The spirit of Phra Khaphung mountain in the Ram Khamhaeng inscription', '兰甘亨碑所记帕卡蓬山神', 'probable')
# Lan Na
s_, e_ = 1262 if SW['D2'] == 'a' else 1292, 1558
att(LANNA, 'government_type', 'gov.mon', '', s_, e_, 'true', *MANDALA, 'probable')
if SW['D2'] == 'a':
    att(LANNA, 'capital', 'place.chiang_rai', 'seat', 1262, 1292, 'true', 'Mangrai\'s capital; he also resided at Fang and Wiang Kum Kam before founding Chiang Mai', '孟莱之都城；建清迈前亦驻芳与文贡甘', 'probable')
att(LANNA, 'capital', 'place.chiang_mai', 'seat', 1292, 1558, 'true' if SW['D2'] == 'b' else 'false', 'Chiang Mai founded in 1296 (Mangrai at Wiang Kum Kam nearby from 1292)', '清迈建于1296年（1292年起孟莱驻其旁之文贡甘）')
att(LANNA, 'ethnic_group', 'eth.northern_thai', 'ruling', s_, e_, 'true', 'Tai Yuan', '傣阮人')
att(LANNA, 'language', 'lang.northern_thai', 'official', s_, e_, 'true', 'Northern Thai in the Tai Tham script', '以兰纳文书写之北部泰语')
att(LANNA, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
att(LANNA, 'religion', *THV, s_, e_, 'true', 'The Sri Lankan order from 1369; Pali scholarship under Tilokaraj and Kaeo (the Jinakalamali, 1516)', '1369年起锡兰僧团；提洛卡拉与盖奥时之巴利学术（《胜者时鬘》，1516年）')
att(LANNA, 'religion', 'rel.tai_folk_religion', 'major', s_, e_, 'false', '', '', 'probable')
# Chiang Mai 1727–1763
if CHM:
    att(CHM, 'government_type', 'gov.mon', '', 1727, 1763, 'true', 'A king over the city and the lords of the Ping valley', '国王统辖清迈城与平河流域诸主', 'probable')
    att(CHM, 'capital', 'place.chiang_mai', 'seat', 1727, 1763, 'true')
    att(CHM, 'ethnic_group', 'eth.northern_thai', 'ruling', 1727, 1763, 'true', 'Tai Yuan under a Lao king (Ong Kham)', '老挝王（昂坎）治下之傣阮人')
    att(CHM, 'language', 'lang.northern_thai', 'official', 1727, 1763, 'true')
    att(CHM, 'religion', *THV, 1727, 1763, 'true')
# Ayutthaya
s_, e_ = span_of(AYU)
att(AYU, 'government_type', 'gov.mon', '', s_, 1448, 'true', 'A confederation of port polities under the Ayutthaya king, with princes ruling Lopburi and Suphanburi (enwiki infobox: city-state confederation)', '阿瑜陀耶王统辖之港口政权联合体，王子分领华富里与素攀武里（英文维基信息框：城邦联合）', 'probable')
att(AYU, 'government_type', 'gov.mon.absolute', '', 1448, e_, 'false', 'From Trailokanat\'s reforms: the king above ministries and sakdina ranks, with provinces under appointed governors (mercantile absolutism from c. 1600)', '自戴莱洛迦纳改革起：国王居各部与萨迪纳等级之上，诸府由委任总督治理（约1600年起为重商专制）', 'probable')
att(AYU, 'capital', 'place.ayutthaya', 'seat', s_, 1463, 'true')
att(AYU, 'capital', 'place.song_khwae', 'seat', 1463, 1488, 'false', 'Trailokanat\'s principal capital at Phitsanulok during the Lan Na war (enwiki infobox 1463–c. 1488)', '与兰纳交战时戴莱洛迦纳以彭世洛为主都（英文维基信息框1463—约1488年）', 'probable', ep='circa')
att(AYU, 'capital', 'place.ayutthaya', 'seat', 1488, 1569, 'false')
att(AYU, 'capital', 'place.ayutthaya', 'seat', 1584, 1767, 'false')
att(AYU, 'capital', 'place.lopburi', 'secondary', 1666, 1688, 'false', 'Narai\'s residence and second capital (early 1680s–1688 as principal capital in the enwiki infobox)', '那莱之驻地与第二都城（英文维基信息框作1680年代初至1688年为主都）', 'probable', sp='circa')
att(AYU, 'ethnic_group', 'eth.thai', 'ruling', s_, e_, 'true', 'Siamese', '暹罗人')
att(AYU, 'language', 'lang.thai', 'official', s_, e_, 'true')
att(AYU, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
att(AYU, 'religion', *THV, s_, e_, 'true')
# Lan Xang and the Lao kingdoms
s_, e_ = span_of(LXG)
att(LXG, 'government_type', 'gov.mon', '', s_, e_, 'true', *MANDALA, 'probable')
att(LXG, 'capital', 'place.luang_prabang', 'seat', 1353, 1560, 'true')
att(LXG, 'capital', 'place.vientiane', 'seat', 1560, 1574, 'false')
att(LXG, 'capital', 'place.vientiane', 'seat', 1591, 1707, 'false')
for pid, cap in ((LXG, None), (VTE, 'place.vientiane'), (LPB, 'place.luang_prabang'), (CPS, 'place.champasak')):
    s_, e_ = span_of(pid)
    if cap:
        att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *MANDALA, 'probable')
        att(pid, 'capital', cap, 'seat', s_, e_, 'true')
    att(pid, 'ethnic_group', 'eth.lao', 'ruling', s_, e_, 'true')
    att(pid, 'language', 'lang.lao', 'official', s_, e_, 'true', 'Lao in the Tai Tham (religious) and Lao (secular) scripts' if pid == LXG else '', '以经文字（宗教）与老挝文（世俗）书写之老挝语' if pid == LXG else '')
    att(pid, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', *THV, s_, e_, 'true')
    att(pid, 'religion', 'rel.tai_folk_religion', 'major', s_, e_, 'false', 'The phi cults, which Photisarath tried to suppress (1527)' if pid == LXG else '', '鬼神崇拜，波提沙拉曾欲禁之（1527年）' if pid == LXG else '', 'probable')
# Thonburi and Rattanakosin
for pid, cap in ((THO, 'place.thonburi'), (RAT, 'place.bangkok')):
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon.absolute', '', s_, e_, 'true', 'An absolute monarch above the ministries and the sakdina ranks' + (' (to the revolution of 1932)' if pid == RAT else ''), '专制君主居各部与萨迪纳等级之上' + ('（至1932年革命）' if pid == RAT else ''), 'certain' if pid == RAT else 'probable')
    att(pid, 'capital', cap, 'seat', s_, e_, 'true')
    att(pid, 'ethnic_group', 'eth.thai', 'ruling', s_, e_, 'true', 'Siamese' + (' under a king of Teochew Chinese descent' if pid == THO else ''), '暹罗人' + ('，国王为潮州华裔' if pid == THO else ''))
    att(pid, 'language', 'lang.thai', 'official', s_, e_, 'true')
    att(pid, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', *THV, s_, e_, 'true', 'Mongkut\'s Dhammayuttika reform (from 1833) and the Sangha Act of 1902' if pid == RAT else '', '蒙固之法宗派改革（1833年起）与1902年僧伽法' if pid == RAT else '')
    att(pid, 'religion', 'rel.sunni_islam', 'small', s_, e_, 'false', 'The Malay south and the Muslim communities of the capital', '马来南部与都城穆斯林社群', 'probable')
# adds
att(PHY, 'government_type', 'gov.mon', '', 1258, 1338, 'true', *MANDALA, 'probable')
att(PHY, 'capital', 'place.phayao', 'seat', 1258, 1338, 'true')
att(NAN, 'government_type', 'gov.mon', '', 1323, 1449, 'true', *MANDALA, 'probable')
att(NAN, 'capital', 'place.pua', 'seat', 1323, 1368, 'true', 'Pua to 1359, then Phu Phiang Chae Haeng (1359–1368)', '至1359年都普阿，继迁普平切亨（1359—1368年）', 'probable')
att(NAN, 'capital', 'place.nan', 'seat', 1368, 1449, 'false')
for pid in (PHY, NAN):
    s_, e_ = span_of(pid)
    att(pid, 'ethnic_group', 'eth.northern_thai', 'ruling', s_, e_, 'true', 'Tai Yuan' if pid == PHY else 'Kao (Tai) people', '傣阮人' if pid == PHY else '考（泰）人', 'probable')
    att(pid, 'language', 'lang.northern_thai', 'official', s_, e_, 'true', '', '', 'probable')
    att(pid, 'religion', *THV, s_, e_, 'true', '', '', 'probable')
    att(pid, 'religion', 'rel.tai_folk_religion', 'major', s_, e_, 'false', 'Ancestral and river spirits sworn by in the Nan–Sukhothai pact' if pid == NAN else '', '难—素可泰盟誓所告之祖灵与河神' if pid == NAN else '', 'probable')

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
POPD = ('Population: estimate; no published figure, below the 3 M threshold (D).', '人口：估计值；无已刊估计，低于300万门槛（D）。')
def n(a_en, a_zh, pop=POPD):
    return (a_en + ' ' + pop[0], a_zh + pop[1])
CL = lambda nm, y, v, extra='', extra_zh='', pop=POPD: n(f'Area: Cliopatria\'s {nm} ({y}), {v} thousand km².' + (' ' + extra if extra else ''), f'面积：Cliopatria之{nm}（{y}），{float(v):g}千平方公里。' + extra_zh, pop)
SUKN = lambda y, v, x='', xz='': CL('Sukhothai Kingdom', y, v, x, xz)
TRIB = ('Cliopatria draws the tributaries of Ram Khamhaeng\'s time inside the kingdom, so disputed.', 'Cliopatria将兰甘亨时之朝贡国画入境内，故标争议。')
spec = {1238: (271.851, 1260, *GD, 0.3, 1260, *EA, *SUKN('1241–1293', '271.851', *TRIB)),
        1279: (395.134, 1295, *GD, 0.5, 1295, *EA, *SUKN('1294–1343', '395.134', *TRIB)),
        1298: (395.134, 1300, *GD, 0.5, 1300, *EA, *SUKN('1294–1343', '395.134', 'The tributaries broke away after 1298, which Cliopatria\'s polygon does not show, so disputed.', '1298年后朝贡国离去，Cliopatria未反映，故标争议。')),
        1347: (395.336, 1355, *GD, 0.5, 1355, *EA, *SUKN('1352–1362', '395.336', 'Disputed as above.', '同上标争议。')),
        1368: (277.468, 1370, *GD, 0.4, 1370, *EA, *SUKN('1363–1374', '277.468', 'From 1375 Cliopatria\'s Sukhothai is 63 thousand km².', '1375年起Cliopatria之素可泰为6.3万平方公里。')),
        1419: (63.249, 1430, *G, 0.3, 1430, *EA, *SUKN('1422–1449', '63.249'))}
rows(SUK, spec)
LNN = lambda y, v, x='', xz='': CL('Lan Na Kingdom', y, v, x, xz)
rows(LANNA, {1262: (28, 1290, *EA, 0.12, 1290, *EA, *n('Area: estimate; the Kok and upper Ing valleys around Chiang Rai and Chiang Saen before the conquest of Haripuñjaya.', '面积：估计值；征服哈里奔猜前清莱、清盛一带之谷河与英河上游。')),
             1292: (78.973, 1350, *G, 0.2, 1350, *EA, *LNN('1344–1362', '78.973')),
             1355: (78.973, 1360, *G, 0.2, 1360, *EA, *LNN('1344–1362', '78.973')),
             1441: (90, 1460, *EA, 0.3, 1460, *EA, *n('Area: estimate; Cliopatria\'s 52.6 thousand km² (1453–1458) omits Nan (annexed 1449, about 12 thousand km²), Phrae and the Shan borderlands that Tilokaraj held.', '面积：估计值；Cliopatria之5.26万平方公里（1453—1458年）未含提洛卡拉所据之难（1449年并，约1.2万平方公里）、帕府与掸族边地。')),
             1487: (90, 1500, *EA, 0.3, 1500, *EA, *n('Area: estimate, as under Tilokaraj (Cliopatria 52.5 thousand km²).', '面积：估计值，同提洛卡拉时（Cliopatria为5.25万平方公里）。')),
             1526: (52.548, 1540, *G, 0.3, 1540, *EA, *LNN('1512–1555', '52.548')),
             1727: (52.5, 1740, *G, 0.2, 1740, *EA, *CL('Lan Na', '1741–1756', '52.8')),
             1759: (52.5, 1760, *G, 0.2, 1760, *EA, *CL('Lan Na', '1757–1761', '52.8'))})
if CHM:
    rows(CHM, {1727: (52.8, 1745, *G, 0.2, 1745, *EA, *CL('Lan Na', '1741–1756', '52.8')),
               1759: (52.8, 1760, *G, 0.2, 1760, *EA, *CL('Lan Na', '1757–1761', '52.8'))})
AYN = lambda y, v, x='', xz='', pop=POPD: CL('Ayutthaya Kingdom', y, v, x, xz, pop)
POPA = ('Population: estimate (about 1.9 million in La Loubère\'s count of 1688 as reported in enwiki; disputed), below the 3 M threshold (D).', '人口：估计值（英文维基所引拉卢贝尔1688年之数约190万；有争议），低于300万门槛（D）。')
rows(AYU, {1292: (40, 1340, *EA, 0.4, 1340, *EA, *n('Area: estimate; Ayodhya and the lower Chao Phraya ports before 1351 (D4 b).', '面积：估计值；1351年前之阿瑜陀耶与湄南河下游诸港（D4 b）。')),
           1351: (320.519, 1400, *G, 1.0, 1400, *EA, *AYN('1395–1449', '320.519', 'Cliopatria\'s first snapshot (1352–1374) is the island city only (7.5 thousand km²).', 'Cliopatria首幅快照（1352—1374年）仅为岛城（7500平方公里）。')),
           1409: (320.519, 1430, *G, 1.2, 1430, *EA, *AYN('1395–1449', '320.519')),
           1448: (393.691, 1480, *G, 1.5, 1480, *EA, *AYN('1459–1506', '393.691')),
           1488: (404.390, 1530, *G, 1.5, 1530, *EA, *AYN('1529–1546', '404.390')),
           1548: (404.430, 1555, *G, 1.5, 1555, *EA, *AYN('1547–1563', '404.430')),
           1584: (450.398, 1605, *G, 1.8, 1605, *EA, *AYN('1600–1618', '450.398')),
           1629: (420.236, 1665, *G, 1.9, 1688, *EA, *AYN('1662–1669', '420.236', pop=POPA)),
           1688: (393.636, 1700, *G, 2.0, 1700, *EA, *AYN('1691–1708', '393.636', pop=POPA)),
           1733: (415.905, 1755, *G, 2.5, 1760, *EA, *AYN('1752–1761', '415.905', pop=('Population: estimate, below but near the 3 M threshold, so disputed (D).', '人口：估计值，略低于300万门槛，故标争议（D）。')))})
LXN = lambda y, v, x='', xz='', pop=POPD: CL('Lan Xang', y, v, x, xz, pop)
POPL = ('Population: about 400,000 in 1500 (enwiki infobox); Samsenthai\'s census of 1376 counted 300,000 Tai men; below the 3 M threshold (D).', '人口：1500年约40万（英文维基信息框）；三森泰1376年清查计傣族男丁30万；低于300万门槛（D）。')
LXCL = ('Cliopatria draws the Khorat plateau and the Lao uplands inside the kingdom throughout, so disputed.', 'Cliopatria始终将呵叻高原与老挝山地画入境内，故标争议。')
rows(LXG, {1353: (375.643, 1365, *GD, 0.4, 1370, *EA, *LXN('1363–1374', '375.643', *LXCL, pop=POPL)),
           1372: (377.302, 1380, *GD, 0.4, 1376, *EA, *LXN('1375–1384', '377.302', *LXCL, pop=POPL)),
           1428: (375.668, 1440, *GD, 0.4, 1440, *EA, *LXN('1429–1449', '375.668', *LXCL, pop=POPL)),
           1479: (375.460, 1500, *GD, 0.4, 1500, *EA, *LXN('1450–1506', '375.460', *LXCL, pop=POPL)),
           1548: (375.329, 1560, *GD, 0.5, 1560, *EA, *LXN('1534–1563', '375.329', *LXCL)),
           1591: (375.346, 1600, *GD, 0.5, 1600, *EA, *LXN('1595–1599', '375.346', *LXCL)),
           1638: (375.572, 1655, *GD, 0.5, 1655, *EA, *LXN('1653–1658', '375.572', *LXCL)),
           1694: (375.322, 1700, *GD, 0.5, 1700, *EA, *LXN('1659–1705', '375.322', *LXCL))})
rows(VTE, {1707: (172.393, 1720, *G, 0.3, 1720, *EA, *CL('Vientiane', '1709–1774', '172.393')),
           1730: (172.393, 1750, *G, 0.3, 1750, *EA, *CL('Vientiane', '1709–1774', '172.393'))})
rows(LPB, {1707: (160.856, 1740, *G, 0.2, 1740, *EA, *CL('Kingdom of Luang Phrabang', '1738–1768', '160.856')),
           1749: (160.856, 1760, *G, 0.2, 1760, *EA, *CL('Kingdom of Luang Phrabang', '1738–1768', '160.856'))})
rows(CPS, {1713: (42.010, 1730, *G, 0.1, 1730, *EA, *CL('Kingdom of Champasak', '1709–1774', '42.010')),
           1738: (42.010, 1760, *G, 0.1, 1760, *EA, *CL('Kingdom of Champasak', '1709–1774', '42.010'))})
POPT = ('Population: estimate after the losses of 1765–1767, below the 3 M threshold (D).', '人口：1765—1767年损失后之估计值，低于300万门槛（D）。')
rows(THO, {1767: (360.015, 1772, *G, 1.8, 1780, *EA, *CL('Thonburi Kingdom', '1769–1774', '360.015', pop=POPT))})
RTN = lambda y, v, pop: CL('Rattanakosin Kingdom', y, v, '', '', pop)
rows(RAT, {1782: (430.036, 1800, *G, 3.0, 1800, *EA, *RTN('1796–1821', '430.036', ('Population: estimate, near the 3 M threshold, so disputed.', '人口：估计值，接近300万门槛，故标争议。'))),
           1809: (618.375, 1835, *G, 4.5, 1850, *EA, *RTN('1828–1841', '618.375', ('Population: estimate (about 4–5 million at mid-century), C.', '人口：估计值（世纪中叶约400—500万），C。'))),
           1851: (607.066, 1860, *G, 5.5, 1865, *EA, *RTN('1853–1884', '607.066', ('Population: estimate, C.', '人口：估计值，C。'))),
           1868: (672.509, 1887, *G, 8.0, 1910, *EA, *RTN('1885–1889', '672.509', ('Population: estimate for 1910, before the first census (1911: about 8.3 million), C.', '人口：1910年估计值，首次人口普查（1911年约830万）之前，C。'))),
           1910: (522.069, 1920, *G, 11.5, 1929, *('census', 'enwiki', 'probable'), *RTN('1911–1929', '522.069', ('Population: the census of 1929, about 11.5 million (legacy figure), B.', '人口：1929年人口普查约1150万（旧数据），B。')))})
rows(PHY, {1258: (5.231, 1300, *G, 0.05, 1300, *EA, *CL('Phayao Kingdom', '1294–1332', '5.231', 'Phayao\'s core basin only; its outer towns (Hua Mueang Nok) are not drawn, D either way.', '仅帕尧核心盆地；外围诸城（华孟诺）未画，无论如何为D。'))})
rows(NAN, {1323: (11.5, 1340, *EA, 0.06, 1340, *EA, *n('Area: estimate; the upper Nan basin around Pua (Nan province is 11.5 thousand km²). Not in Cliopatria.', '面积：估计值；普阿一带之难河上游（今难府1.15万平方公里）。Cliopatria无此实体。')),
           1361: (11.5, 1380, *EA, 0.06, 1380, *EA, *n('Area: estimate, as above.', '面积：估计值，同上。')),
           1398: (11.5, 1420, *EA, 0.06, 1420, *EA, *n('Area: estimate, as above.', '面积：估计值，同上。'))})
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 9. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
SUK_END_MARK = 'end'
EV['suk1238'] = ev('Si Inthrathit\'s rising at Sukhothai', '室利膺陀罗铁起兵素可泰', 'evt.independence', 1238, 1238, [(SUK, 'party', 'start'), (KHMER, 'affected', '')],
   'Pho Khun Bang Klang Hao and Pho Khun Pha Mueang rose against the Khmer-appointed governor of Sukhothai; Bang Klang Hao reigned as Si Inthrathit (traditional date; enwiki "Sukhothai Kingdom").',
   '坡坤邦克朗昊与坡坤帕孟起兵反抗高棉所任素可泰总督；邦克朗昊以室利膺陀罗铁为号即位（传统年代；英文维基“素可泰王国”）。')
EV['ayu1349'] = ev('Ayutthaya\'s invasion of Sukhothai', '阿瑜陀耶入侵素可泰', 'evt.invasion', 1349, 1349, [(AYU, 'party', ''), (SUK, 'affected', '')],
   'Armies of Ayutthaya invaded the kingdom in Li Thai\'s reign; the centre of Sukhothai\'s power shifted to Song Khwae (enwiki "Sukhothai Kingdom"). Under D4 a the date falls before Ayutthaya\'s span and the link is to Sukhothai alone.',
   '立泰时阿瑜陀耶军入侵；素可泰权力中心移至双溪（英文维基“素可泰王国”）。D4 a下此年在阿瑜陀耶时段之前，仅连素可泰。') if SW['D4'] == 'b' else \
   ev('Ayutthaya\'s invasion of Sukhothai', '阿瑜陀耶入侵素可泰', 'evt.invasion', 1349, 1349, [(SUK, 'affected', '')],
   'Armies from Ayutthaya (before its foundation as a kingdom in 1351) invaded in Li Thai\'s reign; the centre of Sukhothai\'s power shifted to Song Khwae (enwiki "Sukhothai Kingdom").',
   '立泰时来自阿瑜陀耶之军（其1351年建国前）入侵；素可泰权力中心移至双溪（英文维基“素可泰王国”）。')
EV['suk1378'] = ev('Sukhothai\'s submission to Ayutthaya', '素可泰臣服阿瑜陀耶', 'evt.treaty', 1378, 1378, [(SUK, 'affected', ''), (AYU, 'party', '')],
   'Borommarachathirat I\'s campaigns forced Maha Thammaracha II to accept Ayutthaya\'s overlordship as a tributary (enwiki "Sukhothai Kingdom", infobox 1378–1438).',
   '波隆摩罗阇一世之征伐迫使摩诃达摩罗阇二世以朝贡国接受阿瑜陀耶之宗主权（英文维基“素可泰王国”，信息框1378—1438年）。')
EV['suk1419'] = ev('Sukhothai succession war of 1419', '1419年素可泰继承之争', 'evt.succession', 1419, 1419, [(SUK, 'affected', 'phase' if SW['D1'] == 'a' else 'end'), (AYU, 'party', '')],
   'After Maha Thammaracha III\'s death his sons Phaya Ram and Phaya Ban Mueang fought for the throne; Intharacha of Ayutthaya intervened and installed Ban Mueang as Borommapan (Maha Thammaracha IV) (1419 in the list; 1424 in the Sukhothai article).',
   '摩诃达摩罗阇三世卒后其子帕耶兰与帕耶班孟争位；阿瑜陀耶因陀罗差干预，立班孟为波隆摩班（摩诃达摩罗阇四世）（名录作1419年；素可泰条作1424年）。')
EV['suk1438'] = ev('Ayutthaya\'s annexation of Sukhothai', '阿瑜陀耶并素可泰', 'evt.annexation', 1438, 1438, [(SUK, 'affected', 'end')] * (SW['D1'] == 'a') + [(AYU, 'party', '')],
   'On Borommapan\'s death Borommarachathirat II installed his son Ramesuan (the future Trailokanat) as viceroy at Sukhothai with Ayutthayan officials and a garrison, ending Sukhothai as a kingdom (enwiki; Britannica: conquered and incorporated in 1438).',
   '波隆摩班卒，波隆摩罗阇二世以其子拉梅萱（后之戴莱洛迦纳）为素可泰副王，携阿瑜陀耶官员与驻军，素可泰王国告终（英文维基；大英百科：1438年被征服并入）。', src='enwiki;britannica_sukhothai')
if SW['D2'] == 'a':
    EV['ln1262'] = ev('Foundation of Chiang Rai', '建清莱', 'evt.unification', 1262, 1262, [(LANNA, 'party', 'start')],
       'Mangrai, king of Ngoenyang from 1261, founded Chiang Rai as his capital and began the conquest of the neighbouring müang (enwiki "Mangrai", "Phayao Kingdom").',
       '1261年起为恩央王之孟莱建清莱为都，始征服邻近诸勐（英文维基“孟莱”“帕尧王国”）。')
d.link_event('E01186', LANNA, 'party', 'phase' if SW['D2'] == 'a' else 'start', source=W)
EV['cm1296'] = ev('Foundation of Chiang Mai', '建清迈', 'evt.reform', 1296, 1296, [(LANNA, 'party', '')],
   'Mangrai founded Chiang Mai, with Ram Khamhaeng and Ngammueang said to have attended, as the capital of Lan Na (enwiki "Lanna Kingdom"; Britannica "Mangrai").',
   '孟莱建清迈为兰纳都城，相传兰甘亨与昂孟与会（英文维基“兰纳王国”；大英百科“孟莱”）。', src='enwiki;britannica_lan_na')
EV['phy1338'] = ev('Lan Na annexation of Phayao', '兰纳并帕尧', 'evt.annexation', 1338, 1338, [(LANNA, 'party', ''), (PHY, 'affected', 'end'), (NAN, 'party', '')],
   'Kham Fu of Lan Na and Phanong of Nan sacked Phayao\'s two capitals and Khamlue fled; Lan Na annexed Phayao and Nan took its towns on the upper Yom, after which the allies fought over the loot (enwiki "Phayao Kingdom", "Nan Kingdom").',
   '兰纳坎富与难之帕农破帕尧两都，坎吕出奔；兰纳并帕尧，难取其永河上游诸城，二者旋因战利品相攻（英文维基“帕尧王国”“难王国”）。')
EV['nan1323'] = ev('Pua\'s independence from Phayao', '普阿脱离帕尧', 'evt.independence', 1323, 1323, [(NAN, 'party', 'start'), (PHY, 'affected', '')],
   'The court of Pua crowned Phanong, heir of the old Phukha line, after Ngammueang\'s army withdrew from Pua rather than fight his own son (enwiki "Nan Kingdom": 1323 in the infobox, 1313 or 1320 in the text).',
   '昂孟之军不愿与其子交战而自普阿撤退后，普阿朝廷立旧普卡世系之继承人帕农（英文维基“难王国”：信息框作1323年，正文作1313或1320年）。', start_precision='circa')
EV['lnwar'] = ev('Ayutthaya–Lan Na War (1441–1474)', '阿瑜陀耶—兰纳战争（1441—1474年）', 'evt.war', 1441, 1474, [(AYU, 'party', ''), (LANNA, 'party', '')],
   'A border war that began with Ayutthaya\'s invasion of southern Lan Na and continued with breaks to 1474; Trailokanat moved his capital to Phitsanulok, and the war ended in a stalemate with small Lan Na gains (enwiki).',
   '始于阿瑜陀耶入侵兰纳南部、时断时续至1474年之边境战争；戴莱洛迦纳迁都彭世洛，以相持告终，兰纳略有所得（英文维基）。')
EV['nan1449'] = ev('Lan Na conquest of Nan', '兰纳征服难', 'evt.invasion', 1449, 1449, [(LANNA, 'party', ''), (NAN, 'affected', 'end')],
   'Tilokaraj marched through Mueang Lo, Pong and Khuan, bombarded Nan with artillery and stormed it; Intakaenthao fled to Chaliang, and Phasaeng ruled as a vassal until Nan was annexed (1461) (enwiki "Nan Kingdom").',
   '提洛卡拉经勐罗、蓬、宽进军，以炮轰难而克之；因塔干陶逃往查良，帕盛为藩臣至难被并（1461年）（英文维基“难王国”）。')
EV['ln1558'] = ev('Burmese conquest of Lan Na', '缅甸征服兰纳', 'evt.invasion', 1558, 1558, [(LANNA, 'affected', 'end'), (TOU, 'party', '')],
   'Bayinnaung\'s armies invaded from the north and Mekuti surrendered Chiang Mai on 2 April 1558; Lan Na became a Burmese tributary for most of the next two centuries (enwiki "Lanna Kingdom").',
   '莽应龙军自北入侵，梅库提于1558年4月2日献清迈投降；其后两百年间兰纳多为缅甸之朝贡国（英文维基“兰纳王国”）。')
EV['cm1727'] = ev('Chiang Mai revolt of 1727', '1727年清迈起事', 'evt.revolt', 1727, 1727, [(CHM, 'party', 'start'), (RTOU, 'affected', '')],
   'Chiang Mai revolted against high taxation; Thepsingh killed the Burmese governor, Ong Kham was made king, and the city drove back the Restored Toungoo armies in 1727–1728 and 1731–1732 (enwiki "Lanna Kingdom", "Ong Kham").',
   '清迈因重税起事；贴星杀缅甸总督，立昂坎为王，1727—1728、1731—1732年击退复兴东吁军（英文维基“兰纳王国”“昂坎”）。')
EV['cm1763'] = ev('Konbaung reconquest of Chiang Mai', '贡榜复取清迈', 'evt.invasion', 1762, 1763, [(CHM, 'affected', 'end'), (KON, 'party', '')],
   'Chiang Mai, a vassal of Konbaung since 1757, revolted in 1761 with Siamese encouragement; the Burmese suppressed the rebellion by January 1763 and used Lan Na as their base against the Lao states and Siam (enwiki "Lanna Kingdom").',
   '1757年起为贡榜藩属之清迈于1761年在暹罗鼓动下反叛；缅军于1763年1月前平之，并以兰纳为攻老挝诸国与暹罗之基地（英文维基“兰纳王国”）。')
d.link_event('E01191', AYU, 'party', 'start' if SW['D4'] == 'a' else 'phase', source=W)
if SW['D4'] == 'b':
    EV['xian1292'] = ev('Xian\'s first embassy to the Yuan', '暹首次遣使于元', 'evt.treaty', 1292, 1292, [(AYU, 'party', 'start')],
       'Xian sent its first embassy to the Yuan court; after demands for submission its king Gan-mu-ding came in person with tribute (1295) (enwiki "Ayutthaya Kingdom"; Luce identified him with the king of Phrip Phri).',
       '暹首次遣使于元廷；元索其臣服后，其王敢木丁亲携贡物入朝（1295年）（英文维基“阿瑜陀耶王国”；卢斯以之为碧武里王）。')
EV['angkor1431'] = ev('Fall of Angkor', '吴哥陷落', 'evt.siege', 1430, 1431, [(AYU, 'party', ''), (KHMER, 'affected', '')],
   'Ayutthaya besieged Angkor Thom for about seven months and took it (conventionally 1431); the Khmer court moved its centre south (enwiki "Fall of Angkor").',
   '阿瑜陀耶围吴哥通王城约七月而克之（传统作1431年）；高棉朝廷南移（英文维基“吴哥陷落”）。')
EV['bsw1547'] = ev('Burmese–Siamese War (1547–1549)', '缅暹战争（1547—1549年）', 'evt.war', 1547, 1549, [(AYU, 'party', ''), (TOU, 'party', '')],
   'Tabinshwehti\'s invasion and siege of Ayutthaya, the first of the Burmese–Siamese wars; Queen Suriyothai died in battle on her war elephant (enwiki).',
   '莽瑞体入侵并围阿瑜陀耶，为缅暹战争之首；王后素丽瑶泰乘战象阵亡（英文维基）。')
d.link_event('E01274', AYU, 'affected', '', source=W)
EV['bsw1568'] = ev('Burmese–Siamese War (1568–1569)', '缅暹战争（1568—1569年）', 'evt.war', 1568, 1569, [(AYU, 'affected', 'end'), (TOU, 'party', '')],
   'Ayutthaya attacked Phitsanulok, a Burmese vassal; Bayinnaung\'s intervention ended with the fall of Ayutthaya on 2 August 1569, which became a Burmese vassal (enwiki).',
   '阿瑜陀耶攻缅甸藩属彭世洛；莽应龙干预，1569年8月2日阿瑜陀耶陷落，沦为缅甸藩属（英文维基）。')
EV['bsw1584'] = ev('Burmese–Siamese War (1584–1593)', '缅暹战争（1584—1593年）', 'evt.independence', 1584, 1593, [(AYU, 'party', 'start'), (TOU, 'affected', '')],
   'Naresuan renounced Burmese overlordship (1584) and defeated the Burmese invasions, ending with the battle of Nong Sarai (1593), where he is said to have killed the crown prince Mingyi Swa in an elephant duel; Siam was free of Burma for 174 years (enwiki).',
   '那瑞宣宣布脱离缅甸宗主（1584年），击退缅军入侵，以农萨莱之战（1593年）告终，相传其于象战中杀缅甸太子明吉斯瓦；暹罗此后174年免于缅甸控制（英文维基）。')
EV['rev1688'] = ev('Siamese revolution of 1688', '1688年暹罗革命', 'evt.coup', 1688, 1688, [(AYU, 'party', 'phase')],
   'Phetracha, Narai\'s military adviser, seized power as Narai lay ill, killed his heir and the minister Phaulkon, took the throne and expelled the French garrison (enwiki).',
   '那莱之军事顾问碧差拉差趁那莱病重夺权，杀其继承人与大臣华尔康，即位并驱逐法国驻军（英文维基）。')
EV['bsw1759'] = ev('Burmese–Siamese War (1759–1760)', '缅暹战争（1759—1760年）', 'evt.war', 1759, 1760, [(AYU, 'party', ''), (KON, 'party', '')],
   'Alaungpaya\'s invasion reached Ayutthaya; the siege was abandoned when he fell fatally ill (enwiki).',
   '雍笈牙入侵直抵阿瑜陀耶；其病危，围城遂罢（英文维基）。')
d.link_event('E01290', AYU, 'affected', 'end', source='enwiki;britannica_ayutthaya')
EV['lx1353'] = ev('Fa Ngum\'s foundation of Lan Xang', '法昂建澜沧', 'evt.unification', 1353, 1353, [(LXG, 'party', 'start')],
   'Fa Ngum, raised at Angkor, took Muang Sua with a Khmer army and was crowned king of Lan Xang Hom Khao (5 January 1353), going on to take Vientiane (1356) (enwiki "Lan Xang", "List of monarchs of Laos"; Britannica).',
   '在吴哥长大之法昂借高棉军取勐斯瓦，加冕为澜沧王（1353年1月5日），继取万象（1356年）（英文维基；大英百科）。', src='enwiki;britannica_lan_xang')
EV['lxdv'] = ev('Đại Việt–Lan Xang War (1479–1484)', '大越—澜沧战争（1479—1484年）', 'evt.war', 1479, 1484, [(LXG, 'affected', ''), (LE, 'party', ''), (LANNA, 'party', '')],
   'The "White Elephant War": Lê Thánh Tông invaded Lan Xang and took Luang Prabang; the conflict drew in the Tai of Sip Song Chau Tai, Lan Na and Sipsong Panna, and the Vietnamese withdrew (enwiki).',
   '“白象之战”：黎圣宗入侵澜沧，取琅勃拉邦；战事波及西双朱泰、兰纳与西双版纳诸傣，越军终撤（英文维基）。')
EV['lx1560'] = ev('Move of Lan Xang\'s capital to Vientiane', '澜沧迁都万象', 'evt.reform', 1560, 1560, [(LXG, 'party', '')],
   'Setthathirath moved the capital from Luang Prabang to Vientiane, better placed against Burma, and built That Luang and Haw Phra Kaew (enwiki "Lan Xang", "Setthathirath").',
   '塞塔提拉为抗缅迁都自琅勃拉邦至万象，建塔銮与玉佛寺（英文维基）。')
EV['lx1574'] = ev('Burmese conquest of Lan Xang', '缅甸征服澜沧', 'evt.invasion', 1574, 1575, [(LXG, 'affected', 'end'), (TOU, 'party', '')],
   'After Setthathirath\'s death Bayinnaung took Vientiane (1574) and installed Voravongsa I as his vassal (1575); Lan Xang was a Burmese vassal 1574–1578 and 1580–1594 (enwiki infobox).',
   '塞塔提拉卒后莽应龙取万象（1574年），立沃拉翁萨一世为藩王（1575年）；澜沧于1574—1578、1580—1594年为缅甸藩属（英文维基信息框）。')
EV['lx1591'] = ev('Nokeo Koumane\'s restoration', '诺乔·库曼复国', 'evt.restoration', 1591, 1591, [(LXG, 'party', 'start')],
   'Released by Nanda Bayin, Setthathirath\'s son Nokeo Koumane was crowned at Vientiane and declared Lan Xang\'s independence from Burma (enwiki "Keo Koumane").',
   '塞塔提拉之子诺乔·库曼为南达勃因所释，于万象加冕并宣布澜沧脱离缅甸独立（英文维基）。')
EV['lx1707'] = ev('Partition of Lan Xang', '澜沧分裂', 'evt.partition', 1707, 1707, [(LXG, 'affected', 'end'), (VTE, 'party', 'start'), (LPB, 'party', 'start')],
   'After the succession wars Kingkitsarat was crowned at Luang Phrabang, leaving Setthathirath II with the kingdom of Vientiane; the south seceded as Champasak (1713) (enwiki; Britannica).',
   '继承战争后吉萨拉于琅勃拉邦加冕，塞塔提拉二世仅保万象王国；南部于1713年分立为占巴塞（英文维基；大英百科）。', src='enwiki;britannica_lan_xang')
EV['cps1713'] = ev('Secession of Champasak', '占巴塞分立', 'evt.independence', 1713, 1713, [(CPS, 'party', 'start'), (VTE, 'affected', '')],
   'Nokasad, grandson of Sourigna Vongsa, was proclaimed king at Champasak, taking the south out of the kingdom of Vientiane (enwiki "Kingdom of Champasak"; Britannica).',
   '苏里亚翁萨之孙诺卡萨于占巴塞称王，南部脱离万象王国（英文维基；大英百科）。', src='enwiki;britannica_lan_xang')
EV['lao1778'] = ev('Siamese conquest of the Lao kingdoms (1778–1779)', '暹罗征服老挝诸国（1778—1779年）', 'evt.invasion', 1778, 1779, [(THO, 'party', ''), (CPS, 'affected', 'end'), (VTE, 'affected', 'end'), (LPB, 'affected', 'end')],
   'Thonburi\'s armies occupied Champasak (1778), took Vientiane after a siege (1779), carrying off the Emerald Buddha and the royal family, and received Luang Phrabang\'s submission; the three kingdoms became Siamese dependencies (enwiki "Thonburi Kingdom", "Kingdom of Vientiane", "Kingdom of Champasak").',
   '吞武里军占领占巴塞（1778年），围克万象（1779年），携玉佛与王室而去，琅勃拉邦归降；三国皆为暹罗附庸（英文维基）。')
EV['tho1767'] = ev('Taksin\'s recovery of the Chao Phraya', '郑信收复湄南河流域', 'evt.restoration', 1767, 1767, [(THO, 'party', 'start'), (KON, 'affected', '')],
   'Taksin sailed from Chanthaburi with 5,000 men, seized Thonburi (6 November 1767), drove the Burmese from their camp at Phosamton and was crowned at Thonburi (28 December 1767) (enwiki "Taksin"; Britannica).',
   '郑信率五千人自尖竹汶溯流而上，取吞武里（1767年11月6日），破缅军于菩三屯营，于吞武里加冕（1767年12月28日）（英文维基；大英百科）。', src='enwiki;britannica_taksin')
d.link_event('E01230', THO, 'party', '', source=W)
EV['lanna1775'] = ev('Siamese conquest of Lanna (1774–1775)', '暹罗征服兰纳（1774—1775年）', 'evt.invasion', 1774, 1775, [(THO, 'party', ''), (KON, 'affected', '')],
   'Taksin\'s armies, joined by Kawila of Lampang, took Burmese-held Chiang Mai (15 January 1775) and began the transfer of Lan Na from Burmese to Siamese rule (enwiki).',
   '郑信之军会同南邦之卡威拉取缅据清迈（1775年1月15日），兰纳始由缅甸转归暹罗（英文维基）。')
EV['bsw1775'] = ev('Burmese–Siamese War (1775–1776)', '缅暹战争（1775—1776年）', 'evt.war', 1775, 1776, [(THO, 'party', ''), (KON, 'party', '')],
   'Maha Thiha Thura\'s large invasion of northern Siam took Phitsanulok (15 March 1776) but withdrew after Hsinbyushin\'s death (enwiki).',
   '摩诃梯诃都罗大举入侵暹北，取彭世洛（1776年3月15日），因孟驳卒而撤（英文维基）。')
EV['tho1782'] = ev('Deposition of Taksin', '郑信被废', 'evt.coup', 1782, 1782, [(THO, 'affected', 'end'), (RAT, 'party', 'start')],
   'A revolt at Thonburi deposed Taksin (1 April 1782); Chao Phraya Chakri returned from Cambodia, was proclaimed king on 6 April and had Taksin executed, founding the Chakri dynasty (enwiki "Taksin", "Rama I"; Britannica).',
   '吞武里兵变废郑信（1782年4月1日）；昭披耶却克里自柬埔寨回师，4月6日即位，处死郑信，建却克里王朝（英文维基；大英百科）。', src='enwiki;britannica_taksin;britannica_rama_i')
EV['nine'] = ev('Burmese–Siamese War (1785–1786)', '缅暹战争（1785—1786年）', 'evt.war', 1785, 1786, [(RAT, 'party', ''), (KON, 'party', '')],
   'The "Nine Armies\' Wars": Bodawpaya invaded with about 144,000 men in nine armies; the Siamese defeated them at Lat Ya and elsewhere (enwiki).',
   '“九军之战”：孟云以约十四万四千人分九军入侵；暹罗于拉雅等地击败之（英文维基）。')
EV['burney'] = ev('Burney Treaty', '伯尼条约', 'evt.treaty', 1826, 1826, [(RAT, 'party', ''), (UK, 'party', '')],
   'The first treaty between Siam and Britain, signed at Bangkok on 20 June 1826 by Henry Burney and Rama III, regulating trade and the northern Malay states (enwiki).',
   '暹罗与英国之首个条约，1826年6月20日由伯尼与拉玛三世于曼谷签订，规范贸易与北部马来诸邦（英文维基）。')
EV['laorev'] = ev('Lao rebellion (1826–1828)', '老挝起事（1826—1828年）', 'evt.revolt', 1826, 1828, [(RAT, 'party', '')],
   'Anouvong of Vientiane tried to end Siamese suzerainty and advanced to Saraburi; the Siamese counterattack took and destroyed Vientiane, which was annexed (enwiki).',
   '万象阿努冯欲终结暹罗宗主权，进至沙拉武里；暹罗反攻克万象并毁之，遂并其地（英文维基）。')
EV['bowring'] = ev('Bowring Treaty', '宝宁条约', 'evt.treaty', 1855, 1855, [(RAT, 'party', ''), (UK, 'party', '')],
   'Treaty of Friendship and Commerce between Britain and Siam, signed at Bangkok on 18 April 1855: free trade, low tariffs and extraterritoriality, the model for later unequal treaties (enwiki).',
   '英暹友好通商条约，1855年4月18日于曼谷签订：自由贸易、低关税与领事裁判权，为后来不平等条约之范本（英文维基）。')
EV['frontpalace'] = ev('Front Palace Crisis', '前宫危机', 'evt.succession', 1874, 1875, [(RAT, 'party', '')],
   'A power struggle between the reforming Chulalongkorn and the conservative vice-king Bovorn Vichaichan (28 December 1874 – 24 February 1875); the viceroyalty was abolished in 1885 (enwiki).',
   '锐意改革之朱拉隆功与守旧之副王博翁威差参之权力斗争（1874年12月28日—1875年2月24日）；副王制于1885年废除（英文维基）。')
EV['fs1893'] = ev('Franco-Siamese crisis of 1893', '1893年法暹危机', 'evt.war', 1893, 1893, [(RAT, 'affected', ''), (FR3, 'party', '')],
   'After the Paknam incident Siam ceded the lands east of the Mekong to France (3 October 1893) (enwiki).',
   '北榄事件后暹罗割湄公河以东之地予法国（1893年10月3日）（英文维基）。')
EV['as1909'] = ev('Anglo-Siamese Treaty of 1909', '1909年英暹条约', 'evt.treaty', 1909, 1909, [(RAT, 'party', ''), (UK, 'party', '')],
   'Signed at Bangkok on 10 March 1909: Siam relinquished Kedah, Kelantan, Terengganu and Perlis to Britain, which gave up extraterritoriality; the treaty fixed the Malaysia–Thailand border (enwiki).',
   '1909年3月10日于曼谷签订：暹罗将吉打、吉兰丹、登嘉楼与玻璃市让予英国，英国放弃领事裁判权；定马泰边界（英文维基）。')
EV['ww1'] = ev('Siam in the First World War', '暹罗参加第一次世界大战', 'evt.war', 1917, 1918, [(RAT, 'party', '')],
   'Siam declared war on Germany and Austria-Hungary (July 1917) and sent an expeditionary force to the Western Front (1918), gaining the revision of its unequal treaties (enwiki).',
   '暹罗对德、奥匈宣战（1917年7月），遣远征军赴西线（1918年），借此得修订不平等条约（英文维基）。')
EV['rev1932'] = ev('Siamese revolution of 1932', '1932年暹罗革命', 'evt.revolution', 1932, 1932, [(RAT, 'affected', 'end'), (THAI, 'party', 'start')],
   'The Khana Ratsadon staged a bloodless coup on 24 June 1932, ending absolute monarchy; Prajadhipok accepted a constitution (enwiki).',
   '民党于1932年6月24日发动不流血政变，终结专制君主制；巴差提朴接受宪法（英文维基）。')
for eid, pid in (('E01222', RAT), ('E01253', RAT), ('E01234', SUK)):
    if any(x['event_id'] == eid and x['polity_id'] == pid for x in d.t['event_polities']):
        d.link_event(eid, pid, next(x['role'] for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid), '', source=W)

# ------------------------------------------------------------------ 10. relations
d.delete_relation(CPS, LXG, 'split_from', '1713', reason='Champasak seceded from the kingdom of Vientiane (1713), Lan Xang having ended in 1707', source='enwiki;britannica_lan_xang')
d.add_relation(CPS, VTE, 'split_from', start=1713, certainty='certain', source='enwiki;britannica_lan_xang', note_en='Nokasad\'s secession from Vientiane (1713)', note_zh='诺卡萨脱离万象（1713年）')
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(SUK, AYU, 'vassal_of', start=1378, end=SUK_END, certainty='probable', source='enwiki;britannica_sukhothai', note_en='Tributary of Ayutthaya (enwiki infobox 1378–1438); its own kings and wars (I5 holds)', note_zh='阿瑜陀耶之朝贡国（英文维基信息框1378—1438年）；自有君主与征战（合于I5）')
rel(PHY, LANNA, 'merged_into', start=1338, certainty='probable', source=W, note_en='Annexed by Kham Fu of Lan Na (1338); its upper Yom towns to Nan', note_zh='为兰纳坎富所并（1338年）；永河上游诸城归难')
rel(NAN, LANNA, 'merged_into', start=1449, certainty='probable', source=W, note_en='Conquered by Tilokaraj (1449); a vassal under Phasaeng, annexed 1461', note_zh='为提洛卡拉所征服（1449年）；帕盛时为藩属，1461年被并')
rel(AYU, TOU, 'vassal_of', start=1564, end=1569, certainty='probable', source=W, note_en='After the war of 1563–1564 Mahinthrathirat, the house\'s own heir, reigned under Bayinnaung\'s overlordship (I5 holds) until the war of 1568–1569', note_zh='1563—1564年战后，本家族继承人玛欣达拉铁在莽应龙宗主下为王（合于I5），至1568—1569年之战')
rel(VTE, KON, 'vassal_of', start=1765, end=1779, certainty='probable', source=W, note_en='Burmese vassal (enwiki infobox 1765–1779): tribute and levies, the house kept (I5 holds)', note_zh='缅甸藩属（英文维基信息框1765—1779年）：纳贡出兵，王室不变（合于I5）')
rel(LPB, KON, 'vassal_of', start=1765, end=1779, certainty='probable', source=W, note_en='Burmese vassal after the invasion of 1764–1765 (hostages and tribute; the house kept: I5 holds)', note_zh='1764—1765年入侵后为缅甸藩属（质子与贡赋；王室不变：合于I5）')
if CHM:
    rel(CHM, RTOU, 'split_from', start=1727, certainty='probable', source=W, note_en='Revolt against the Restored Toungoo governor (1727)', note_zh='反抗复兴东吁总督（1727年）')
    rel(CHM, KON, 'vassal_of', start=1757, end=1763, certainty='probable', source=W, note_en='Ong Kham submitted to Alaungpaya (1757) and kept his throne (investiture: I5 holds)', note_zh='昂坎降于雍笈牙（1757年）而保王位（册封：合于I5）')
    rel(CHM, KON, 'merged_into', start=1763, certainty='probable', source=W, note_en='Retaken by Konbaung (January 1763)', note_zh='为贡榜复取（1763年1月）')
if not any(x['from_id'] == LANNA and x['type'] in ('merged_into', 'succeeded_by') for x in d.t['relations']):
    rel(LANNA, TOU, 'merged_into', start=1558, certainty='certain', source='enwiki;britannica_lan_na', note_en='Mekuti surrendered to Bayinnaung (2 April 1558); a Burmese tributary from then on', note_zh='梅库提降于莽应龙（1558年4月2日）；此后为缅甸朝贡国')
rel(LXG, TOU, 'merged_into', start=1574, certainty='probable', source='enwiki;britannica_lan_xang', note_en='Bayinnaung took Vientiane (1574) and installed a vassal king; restored in 1591 (second span)', note_zh='莽应龙取万象（1574年）并立藩王；1591年复国（第二时段）')
for pid in (VTE, LPB, CPS):
    rel(pid, THO, 'merged_into', start=1779 if pid != CPS else 1778, certainty='probable', source=W,
        note_en='A Siamese dependency after the conquest of 1778–1779, its rulers appointed or confirmed by Bangkok (I5 V1)', note_zh='1778—1779年征服后为暹罗附庸，其君主由曼谷委任或认可（I5 V1）')

# ------------------------------------------------------------------ 11. exclusions (S128 screen: records of B7)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Xian (Siam of the Chinese records)', name_zh='暹', start=1149, end=1349, outcome='non_polity', related_polity_id=AYU, source=W,
  reason_en='A Chinese and Vietnamese designation (from 1149 in the Đại Việt annals, embassies to the Yuan from 1292) for one or more polities of the lower Chao Phraya; scholars identify it with Sukhothai, Suphanburi, Ayodhya or the port polities as a group (Vickery, Ishii): not itself a polity. Its parts are tested singly (Suphannabhum, Phrip Phri) and Ayutthaya\'s start is decided in S135 D4 (S128 C029)',
  reason_zh='中国与越南对湄南河下游一个或数个政权之称（《大越史记》自1149年起，1292年起遣使于元）；学者或以为素可泰、素攀武里、阿瑜陀耶，或以为诸港口政权之总称（维克里、石井）：本身非政权。其组成部分逐一检验（素攀那普、碧武里），阿瑜陀耶之起始由S135 D4决定（S128 C029）')
for nm, zh, s, e, c in [('Suphannabhum', '素攀那普', 1150, 1351, 'C030'), ('Phrip Phri', '碧武里', 1157, 1351, 'C031')]:
    if SW['D6'] == 'a':
        X(name_en=nm, name_zh=zh, start=s, end=e, start_precision='circa', outcome='i4', related_polity_id=AYU, source=W,
          reason_en=f'S135 D6 a: a Siamese city-state ({"Suphan Buri" if nm == "Suphannabhum" else "Phetchaburi"}) whose pre-1351 rulers come from late chronicles and the 1684 Siamese Instructions to the envoys to Portugal; the Chinese records ({"Chen Li Fu, 1200–1205; Su-men-bang, 1349" if nm == "Suphannabhum" else "Pi-ch\'a-pu-li in the 1290s, its king Gan-mu-ding by Luce\'s identification"}) are tied to it only by modern proposals, so R4\'s agreed region is not met; absorbed into Ayutthaya under Uthong (1351) (S128 {c})',
          reason_zh=f'S135 D6 a：暹罗城邦（{"素攀武里" if nm == "Suphannabhum" else "佛丕"}），其1351年前之君主出自晚期编年史及1684年遣葡使团训令；中国记载（{"真里富，1200—1205年；苏门邦，1349年" if nm == "Suphannabhum" else "1290年代之碧差不里，其王敢木丁据卢斯之比定"}）仅凭现代推测与之相系，故不合R4“公认地域”之要求；1351年乌通时并入阿瑜陀耶（S128 {c}）')
    else:
        X(name_en=nm, name_zh=zh, start=s, end=e, start_precision='circa', outcome='defer', related_polity_id=AYU, source=W,
          reason_en=f'S135 D6 b: a Siamese city-state absorbed into Ayutthaya (1351), whose identification in the Chinese records is debated; deferred to the region close (S128 {c})',
          reason_zh=f'S135 D6 b：1351年并入阿瑜陀耶之暹罗城邦，其于中国记载中之比定有争议；留待区域收尾（S128 {c}）')
X(name_en='Yonok', name_zh='庸那迦', start=600, end=1100, start_precision='century', outcome='i4', related_polity_id=LANNA, source=W,
  reason_en='The semi-legendary kingdom of the Chiang Saen (Yonok) chronicles before Ngoenyang; no record outside the chronicle tradition (S128 C058)',
  reason_zh='恩央以前清盛（庸那迦）编年史所记之半传说王国；编年史传统之外无记载（S128 C058）')
X(name_en='Muang Sua', name_zh='孟斯瓦', start=698, end=1353, start_precision='century', outcome='i4', related_polity_id=LXG, source=W,
  reason_en='Luang Prabang under the Khun Lo line before Lan Xang, known only from Lao chronicle tradition; Fa Ngum\'s Lan Xang (1353) is the first attested start, recorded as Lan Xang\'s nominal start (S128 C066)',
  reason_zh='澜沧以前坤罗世系之琅勃拉邦，仅见于老挝编年史传统；法昂之澜沧（1353年）为首个有据之起始，记为澜沧之名义起始（S128 C066）')
X(name_en='Muang Phuan (Xieng Khouang)', name_zh='盆蛮（川圹）', start=1350, end=1899, start_precision='circa', outcome='i5_v1', related_polity_id=LXG, source=W,
  reason_en='The Phuan principality of the Xieng Khouang plateau: part of Lan Xang from Fa Ngum\'s time, a tributary of Đại Việt (1434) and of Luang Phrabang, Vientiane and Siam after 1707; Vientiane named its governor (1751) and Siam and Vientiane removed its rulers (1789–1793), so it never held its own succession while independent (I5 V1) (S128 C067)',
  reason_zh='川圹高原之盆蛮：法昂时起为澜沧之一部，1434年为大越朝贡国，1707年后为琅勃拉邦、万象与暹罗之朝贡国；万象曾任其总督（1751年），暹罗与万象曾废其君（1789—1793年），独立期间从未自主继承（I5 V1）（S128 C067）')
if not CHM:
    X(name_en='Chiang Mai (1727–1763)', name_zh='清迈（1727—1763年）', start=1727, end=1763, outcome='defer', related_polity_id=LANNA, source=W,
      reason_en='S135 D3 b: the independent city-state of Chiang Mai under Thepsingh, Ong Kham, Ong Chan and Khihut (1727–1763), deferred to the region close; a second span of Lan Na is ruled out by §3.3 (gap of 169 years, another house) (S128 C112)',
      reason_zh='S135 D3 b：贴星、昂坎、昂占、奇胡治下之清迈独立城邦（1727—1763年），留待区域收尾；作为兰纳第二时段为§3.3所不许（间隔169年，王室不同）（S128 C112）')
kx = next(x for x in d.t['exclusions'] if x['exclusion_id'] == 'X0334')
if SW['D5'] == 'a':
    d.set_exclusion('X0334', outcome='i5_v1', source=W,
        reason_en='S135 D5 a: the Tai Khün state of Kengtung, founded by Mangrai\'s delegates (c. 1243); both enwiki saopha lists make its rulers Lan Na princes and relatives of the Chiang Mai kings to the late 15th century (appointed offices: I5 V1), it was a Ming native office from 1405, and from Bayinnaung\'s conquest (1557) a Burmese tributary whose saophas the crown confirmed or replaced; the years between rest on a chronicle list with gaps and no independent record (S128 C063; deferred from B6)',
        reason_zh='S135 D5 a：景栋之傣痕国，由孟莱之代理人所建（约1243年）；英文维基两份土司名录皆以其君主为兰纳王子及清迈王之亲属，至15世纪末（委任之职：I5 V1），1405年起为明之土司，莽应龙征服（1557年）后为缅甸朝贡国，其土司由缅王认可或更替；其间诸年仅凭有缺之编年名录，无独立记载（S128 C063；自B6延后）')
else:
    d.set_exclusion('X0334', outcome='defer', source=W,
        reason_en='S135 D5 b: deferred again, to the region close: Lan Na princes ruled it to the late 15th century and Burma from 1557, but the years between need the Kengtung chronicle (S128 C063)',
        reason_zh='S135 D5 b：再延后至区域收尾：15世纪末前由兰纳王子统治，1557年起属缅甸，其间诸年需景栋编年史（S128 C063）')

# ------------------------------------------------------------------ 12. flags (§7c, strict): Siam's attested flags (enwiki "Flag of Thailand", historical national flags table)
FTH = ('enwiki "Flag of Thailand" (historical national flags)', '英文维基“泰国国旗”（历史国旗）')
RED = ('Plain red flag', '红色素旗')
d.add_flag(AYU, start=1680, end=1767, start_precision='circa', commons_file='Flag of Thailand (Ayutthaya period).svg', name_en=RED[0], name_zh=RED[1], evidence='attested', certainty='probable', source=W,
           note_en=FTH[0] + ': the first flag used for Siam was "probably a plain red one", first used under Narai (1656–1688); the national ensign of the late Ayutthaya period from c. 1680. No flag is attested before.', note_zh=FTH[1] + '：暹罗所用之首面旗帜“或为红色素旗”，始于那莱（1656—1688年）；约1680年起为阿瑜陀耶后期之国家船旗。此前无旗可考。')
d.add_flag(THO, start=1767, end=1782, commons_file='Flag of Thailand (Ayutthaya period).svg', name_en=RED[0], name_zh=RED[1], evidence='attested', certainty='probable', source=W,
           note_en=FTH[0] + ': the plain red ensign continued in the Thonburi period (c. 1680–c. 1782).', note_zh=FTH[1] + '：红色素旗延用于吞武里时期（约1680—约1782年）。')
for s_, e_, f_, en, zh, evd, sp, nen, nzh in [
        (1782, 1817, 'Flag of Thailand (1782).svg', 'Red flag with a white chakra', '红底白轮旗', 'attested', 'circa', 'state and naval ensign decreed by Rama I, the chakra presumably for the Chakri dynasty; the plain red flag remained the civil ensign', '拉玛一世所定之国旗与海军旗，轮或象征却克里王朝；红色素旗仍为民用船旗'),
        (1817, 1855, 'Flag of Thailand (1817).svg', 'Red flag with a white elephant inside the chakra', '红底轮中白象旗', 'attested', 'circa', 'the change made by Rama II', '拉玛二世之改动'),
        (1855, 1916, 'Flag of Thailand 1855.svg', 'White elephant on red (Thong Chang Puak)', '红底白象旗', 'official', '', 'national ensign decreed by Mongkut (1855) because a plain flag was not distinct enough; the civil ensign from 1893, when the state flag added regalia to the elephant', '蒙固所定之国家船旗（1855年），因素旗不足以区别；1893年起为民用旗，国旗之象加饰'),
        (1916, 1917, 'Flag of Thailand (1916).svg', 'Red flag with two white stripes', '红底双白条旗', 'official', '', 'the civil ensign of 1916–1917, red and white in five stripes', '1916—1917年之民用旗，红白五条'),
        (1917, 1932, 'Flag of Thailand.svg', 'Trairanga (tricolour)', '三色旗', 'official', '', 'the current design, the middle stripe dark blue, adopted in 1917 as national flag and civil and state ensign', '现行图案，中间为深蓝条，1917年定为国旗及民用、国家船旗')]:
    d.add_flag(RAT, start=s_, end=e_, start_precision=sp, commons_file=f_, name_en=en, name_zh=zh, evidence=evd, certainty='probable' if evd == 'attested' else 'certain', source=W,
               note_en=FTH[0] + ': ' + nen + '.', note_zh=FTH[1] + '：' + nzh + '。')

# ------------------------------------------------------------------ 13. Cliopatria crosswalk (§2a)
XW = [(SUK, 'Sukhothai Kingdom', 'same', 'Q863279', 'Snapshots 1241–1458 (ours ends 1438 or 1419; Cliopatria\'s last snapshot is the city alone)', '快照为1241—1458年（本库止于1438或1419年；Cliopatria末幅仅为城市）'),
      (LANNA, 'Lan Na Kingdom', 'same', 'Q1059707', 'Snapshots 1294–1563', '快照为1294—1563年'),
      (AYU, 'Ayutthaya Kingdom', 'same', 'Q841364', 'Snapshots 1352–1768 (the 1572–1587 gap matches the dependency gap)', '快照为1352—1768年（1572—1587年之缺与依附中断相合）'),
      (LXG, 'Lan Xang', 'same', 'Q853477', 'Snapshots 1363–1708 (drawn through the gap of 1574–1591)', '快照为1363—1708年（中断期1574—1591年亦画）'),
      (VTE, 'Vientiane', 'same', 'Q9326', 'Snapshots 1709–1827 (to the annexation; ours ends at the Siamese conquest of 1779)', '快照为1709—1827年（至被并；本库止于1779年暹罗征服）'),
      (LPB, 'Kingdom of Luang Phrabang', 'same', 'Q190165', 'Snapshots 1709–1894 (ours ends 1779)', '快照为1709—1894年（本库止于1779年）'),
      (CPS, 'Kingdom of Champasak', 'same', 'Q403369', 'Snapshots 1709–1894 (ours 1713–1778)', '快照为1709—1894年（本库1713—1778年）'),
      (THO, 'Thonburi Kingdom', 'same', 'Q1115291', 'Snapshots 1769–1782', '快照为1769—1782年'),
      (RAT, 'Rattanakosin Kingdom', 'same', 'Q1155700', 'Snapshots 1783–1931', '快照为1783—1931年'),
      (PHY, 'Phayao Kingdom', 'same', 'Q4202088', 'Snapshots 1294–1343 (the core basin only)', '快照为1294—1343年（仅核心盆地）')]
XW += [(CHM, 'Lan Na', 'part', 'Q1059707', 'Cliopatria\'s second "Lan Na" entity (1600–1618, 1734–1761) covers Burmese-ruled Lan Na and this city-state; its 1734–1761 snapshots are this polity', 'Cliopatria第二个“兰纳”实体（1600—1618、1734—1761年）兼含缅属兰纳与本城邦；其1734—1761年快照即本政权')] if CHM else []
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power), #4 Joseon 1392–1592; Pagan (S131) and Konbaung (S134) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice irrigation, brick and stucco temples and bronze casting: the ordinary technology of the Tai kingdoms.', '水稻灌溉、砖构灰塑佛寺与铸铜：泰族诸国之通行技术。')
TECHG = g('B', 'Firearms with Portuguese and later other foreign gunners, cast cannon and brick fortifications.', '火器与葡萄牙及其他外籍炮手，铸炮与砖砌城防。')
SOC = g('C', 'Monastic schooling and royal merit-making; corvée and bondage; no state relief beyond the ordinary.', '寺院教育与王室功德；徭役与依附民；国家赈济未逾常例。')
SOCL = g('C', L + 'customary obligations under the müang lords.', LZ + '诸勐之主下之习惯义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov):
    return CC(econ, mil, cult, gov, soc=SOCL)
RAT_ = {}
RAT_[SUK] = {1238: LL(g('C', 'Rice and the trade of the upper Chao Phraya.', '稻米与湄南河上游之贸易。'), g('B', 'Threw off Khmer rule and extended over the upper valley.', '摆脱高棉统治，扩及上游河谷。'),
                      g('C', L + 'little recorded before Ram Khamhaeng.', LZ + '兰甘亨以前记载甚少。'), g('C', 'A müang chief\'s new kingdom.', '勐主新立之王国。')),
             1279: CC(g('B', 'Sangkhalok ceramics exported; free trade proclaimed in Inscription No. 1.', '宋胶洛陶瓷外销；第一碑宣示自由贸易。'), g('B', 'Tributaries from Martaban to Luang Prabang and Nakhon Si Thammarat.', '朝贡国自莫塔马至琅勃拉邦与洛坤。'),
                      g('A', 'The Sukhothai script, ancestor of Thai writing, and Sri Lankan Theravada.', '素可泰文字为泰文之祖，并引入锡兰上座部。'), g('B', 'Paternal kingship over allied and tributary müang.', '对盟邦与朝贡勐之父权式王权。'),
                      tech=g('B', 'Chinese-style high-fired ceramic kilns at Sukhothai and Si Satchanalai.', '素可泰与西萨差那莱之中国式高温窑。')),
             1298: CC(g('C', 'Ceramic trade continued in a shrunken realm.', '疆域缩小而陶瓷贸易延续。'), g('D', 'Tributaries broke away; Lan Na took Tak.', '朝贡国离去；兰纳取达府。'),
                      g('B', 'Loe Thai\'s monasteries and inscriptions.', '乐泰之寺院与碑铭。'), g('C', 'Reduced to a local power.', '降为地方势力。'),
                      tech=g('B', 'The Sangkhalok kilns at their height.', '宋胶洛窑业鼎盛。')),
             1347: CC(g('C', 'Ceramics and regional trade.', '陶瓷与地区贸易。'), g('D', 'Invaded by Ayutthaya (1349).', '为阿瑜陀耶所侵（1349年）。'),
                      g('A', 'Li Thai\'s Traibhumikatha, the founding text of Thai Buddhist cosmology.', '立泰之《三界经》，泰国佛教宇宙观之奠基文献。'), g('C', 'A scholarly king of a weakened state.', '衰弱之国之学者君主。')),
             1368: CC(g('C', 'Regional trade from Song Khwae.', '自双溪之地区贸易。'), g('D', 'Submitted to Ayutthaya (1378).', '臣服阿瑜陀耶（1378年）。'),
                      g('B', 'Buddhist monuments and inscriptions continued.', '佛教建筑与碑铭延续。'), g('C', 'A tributary kingdom under its own kings.', '自有君主之朝贡王国。'))}
if SW['D1'] == 'a':
    RAT_[SUK][1419] = CC(g('C', 'The Northern Cities\' trade with Ayutthaya.', '北方诸城与阿瑜陀耶之贸易。'), g('D', 'Dependent on Ayutthaya\'s armies.', '依赖阿瑜陀耶之军。'),
                         g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'A king installed after a succession war.', '继承之争后所立之王。'))
RAT_[LANNA] = {1262: LL(g('C', 'Upland rice valleys of the Kok.', '谷河山间稻谷。'), g('B', 'Mangrai\'s conquests from Chiang Rai.', '孟莱自清莱之征服。'),
                        g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'Mangrai\'s strong rule over the new müang.', '孟莱对新取诸勐之强力统治。')),
               1292: CC(g('B', 'The Ping valley and the caravan trade with Yunnan.', '平河流域与通云南之驮队贸易。'), g('B', 'Repelled the Yuan expeditions (1301–1303).', '击退元军征讨（1301—1303年）。'),
                        g('B', 'Chiang Mai founded; Mon Buddhism of Haripuñjaya adopted.', '建清迈；承哈里奔猜之孟族佛教。'), g('B', 'Mangrai\'s law (Mangraisat) and Chiang Mai\'s order.', '孟莱法典与清迈之秩序。')),
               1355: CC(g('B', 'Caravan trade and rice surpluses.', '驮队贸易与稻米余粮。'), g('C', 'Defensive wars with the Ming and Ayutthaya.', '与明及阿瑜陀耶之防御战。'),
                        g('B', 'Sri Lankan order and Wat Phra That Doi Suthep (1386).', '锡兰僧团与双龙寺（1386年）。'), g('B', 'Saen Muang Ma\'s long peace.', '森孟玛之长期和平。')),
               1441: CC(g('B', 'Salt of Nan and the northern trade routes.', '难之盐与北方商路。'), g('B', 'Held Ayutthaya for thirty years; took Nan and Shan lands.', '与阿瑜陀耶相持三十年；取难与掸地。'),
                        g('B', 'Wat Chet Yot and the Buddhist council at Chiang Mai.', '七峰寺与清迈之佛教结集。'), g('B', 'Tilokaraj ruled firmly after deposing his father.', '提洛卡拉废父后统治稳固。')),
               1487: CC(g('B', 'Prosperous trade and temple building.', '贸易繁荣，广建佛寺。'), g('C', 'Wars with Ayutthaya to 1513.', '与阿瑜陀耶交战至1513年。'),
                        g('A', 'Golden age of Pali scholarship (the Jinakalamali, 1516) and Lan Na art.', '巴利学术之黄金时代（《胜者时鬘》，1516年）与兰纳艺术。'), g('B', 'Stable reigns of Yot Chiang Rai and Kaeo.', '尤清莱与盖奥之治稳定。')),
               1526: CC(g('C', 'Trade disrupted by civil war.', '贸易为内战所阻。'), g('D', 'Fell to Bayinnaung (1558).', '亡于莽应龙（1558年）。'),
                        g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Depositions, a foreign king and an interregnum.', '废立、外国君主与空位期。'))}
CHM_R = {1727: LL(g('C', 'The Ping valley\'s rice and trade.', '平河流域之稻米与贸易。'), g('B', 'Twice drove back the Burmese armies.', '两次击退缅军。'),
                  g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A Lao king ruling a city-state.', '老挝王治理之城邦。')),
         1759: LL(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Retaken by Konbaung (1763).', '为贡榜所复取（1763年）。'),
                  g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A former monk\'s rule and a failed revolt.', '还俗僧人执政，反叛失败。'))}
if CHM:
    RAT_[CHM] = CHM_R
RAT_[AYU] = {1351: CC(g('B', 'Rice and the junk trade with China.', '稻米与对华帆船贸易。'), g('B', 'Campaigns against Sukhothai, Lan Na and Angkor.', '征素可泰、兰纳与吴哥。'),
                      g('B', 'Wat Phutthaisawan and the early Ayutthaya style.', '佛泰沙旺寺与早期阿瑜陀耶风格。'), g('B', 'A confederation under rival royal houses.', '两王室相争下之联合体。')),
             1409: CC(g('B', 'Port trade with China and the Indian Ocean.', '与中国及印度洋之港口贸易。'), g('A', 'Took Angkor (1431) and absorbed Sukhothai (1438).', '取吴哥（1431年），并素可泰（1438年）。'),
                      g('B', 'Wat Ratchaburana (1424) and its crypt treasures.', '拉嘉布拉纳寺（1424年）及其地宫宝藏。'), g('B', 'The Suphannaphum house united the crown.', '素攀那普系统一王权。')),
             1448: CC(g('B', 'A growing rice and trading state.', '日益壮大之稻米与贸易国家。'), g('B', 'Thirty years\' war with Lan Na.', '与兰纳三十年战争。'),
                      g('B', 'The Mahachat Khamluang (1482) and court literature.', '《大世词》（1482年）与宫廷文学。'), g('A', 'Trailokanat\'s ministries, sakdina ranks and Palatine Law.', '戴莱洛迦纳之各部、萨迪纳等级与宫廷法。')),
             1488: CC(g('A', 'One of Asia\'s great ports; Portuguese, Chinese and Persian trade.', '亚洲大港之一；葡萄牙、中国与波斯贸易。'), g('B', 'Wars with Lan Na and the first Burmese war.', '与兰纳之战及首次缅暹战争。'),
                      g('B', 'Wat Phra Si Sanphet and the royal chronicles\' beginnings.', '帕西讪佩寺与王室编年史之始。'), g('B', 'Stable rule, then a child king and a regency.', '统治稳定，后有幼主与摄政。'), tech=TECHG),
             1548: CC(g('B', 'Trade continued through the wars.', '战时贸易延续。'), g('C', 'Lost two wars and the capital (1569).', '两战皆败，都城失陷（1569年）。'),
                      g('B', 'Court culture under Maha Chakkraphat.', '摩诃查克拉帕时之宫廷文化。'), g('C', 'Burmese vassalage from 1564.', '1564年起受缅甸宗主。'), tech=TECHG),
             1584: CC(g('A', 'Dutch, Japanese and Chinese trade revived.', '荷兰、日本与中国贸易复兴。'), g('A', 'Naresuan defeated Burma and campaigned to Pegu and Cambodia.', '那瑞宣败缅，兵至勃固与柬埔寨。'),
                      g('B', 'Revival of the court after the wars.', '战后宫廷复兴。'), g('B', 'Strong kings, then succession killings (1610–1629).', '诸王强干，后有继承之杀（1610—1629年）。'), tech=TECHG),
             1629: CC(g('A', 'Royal trade monopolies; a centre of Asian commerce.', '王室贸易专营；亚洲商业中心。'), g('B', 'Held its frontiers; Chiang Mai campaign (1661–1662).', '守其疆界；征清迈（1661—1662年）。'),
                      g('A', 'Narai\'s court poetry, Persian and French exchanges.', '那莱之宫廷诗歌，与波斯、法国交流。'), g('B', 'Royal absolutism with powerful ministers.', '王权专制，重臣权重。'), tech=TECHG),
             1688: CC(g('A', 'The rice trade with China and Chinese merchants.', '对华大米贸易与华商。'), g('C', 'Expelled the French; no great wars.', '逐法国人；无大战。'),
                      g('B', 'Literature and temple restoration.', '文学与修复佛寺。'), g('C', 'Succession wars at each reign\'s end.', '每代末皆有继承之争。'), tech=TECHG),
             1733: CC(g('B', 'Chinese trade and early capitalism.', '对华贸易与早期资本主义。'), g('D', 'Destroyed by Konbaung (1767).', '为贡榜所灭（1767年）。'),
                      g('A', 'Borommakot\'s Sangha revival; monks sent to restore ordination in Kandy (1753).', '波隆摩阁复兴僧团；遣僧赴康提重建戒统（1753年）。'), g('D', 'Factional strife and a weak last king.', '党争与孱弱之末代君主。'), tech=TECHG)}
if SW['D4'] == 'b':
    RAT_[AYU][1292] = LL(g('B', 'Port trade with China.', '对华港口贸易。'), g('C', 'Attacked Champa (1313–1315).', '攻占婆（1313—1315年）。'),
                         g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', L + 'rulers unknown.', LZ + '君主不详。'))
RAT_[LXG] = {1353: LL(g('C', 'Upland rice and Mekong river trade.', '山地稻米与湄公河贸易。'), g('B', 'Fa Ngum\'s conquests from Sipsong Panna to the Khorat plateau.', '法昂之征服自西双版纳至呵叻高原。'),
                      g('B', 'Theravada and the Phra Bang brought from Angkor.', '自吴哥引入上座部与勃拉邦佛。'), g('B', 'A conqueror\'s mandala of müang.', '征服者之诸勐曼荼罗。')),
             1372: LL(g('C', 'River trade and forest goods.', '河运贸易与林产。'), g('C', 'Peaceful frontiers.', '边境安宁。'),
                      g('B', 'Buddhist foundations at Luang Prabang.', '琅勃拉邦之佛教建筑。'), g('B', 'Samsenthai\'s census (1376) and müang organisation.', '三森泰之户口清查（1376年）与诸勐组织。')),
             1428: LL(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Kings murdered; an interregnum (1438–1441).', '诸王遇弑；空位期（1438—1441年）。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Seven short reigns under a regent.', '摄政下七位短命君主。')),
             1479: CC(g('C', 'Recovery after the Vietnamese sack.', '越军洗劫后之恢复。'), g('B', 'Survived the Đại Việt invasion; wars with Lan Na.', '挺过大越入侵；与兰纳交战。'),
                      g('B', 'Visoun\'s court chronicles and the Phra Bang enshrined.', '维孙之宫廷编年史与奉安勃拉邦佛。'), g('B', 'Photisarath\'s reforms and suppression of the phi cults.', '波提沙拉之改革与禁鬼神崇拜。')),
             1548: CC(g('C', 'Mekong trade from Vientiane.', '万象之湄公河贸易。'), g('B', 'Long resistance to Bayinnaung.', '长期抵抗莽应龙。'),
                      g('A', 'That Luang, Haw Phra Kaew and Wat Xieng Thong.', '塔銮、玉佛寺与香通寺。'), g('B', 'Setthathirath\'s strong reign, then a regency.', '塞塔提拉之强盛，后有摄政。')),
             1591: LL(g('C', 'Recovery after Burmese rule.', '缅甸统治后之恢复。'), g('C', 'Independence regained without great wars.', '无大战而复独立。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Short reigns and court factions.', '短命君主与朝廷派系。')),
             1638: CC(g('B', 'Prosperous trade described by Van Wuysthoff (1641).', '范武伊斯托夫所述之繁荣贸易（1641年）。'), g('C', 'Peaceful borders agreed with neighbours.', '与邻国议定疆界，边境安宁。'),
                      g('A', 'The second golden age of Lao Buddhism and letters.', '老挝佛教与文学之第二黄金时代。'), g('B', 'A long, orderly reign with strict law.', '长期有序之治，执法严明。')),
             1694: LL(g('C', 'Trade disrupted by war.', '贸易为战事所阻。'), g('D', 'Civil wars and Vietnamese intervention.', '内战与越南干预。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Usurpations ending in partition.', '篡位相继，终于分裂。'))}
for pid, a1, a2 in ((VTE, 1707, 1730), (LPB, 1707, 1749), (CPS, 1713, 1738)):
    RAT_[pid] = {a1: LL(g('C', 'Mekong rice and river trade.', '湄公河稻米与河运贸易。'), g('C', 'Wars with the other Lao kingdoms.', '与其他老挝王国交战。'),
                         g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A successor kingdom of Lan Xang.', '澜沧之继承王国。')),
                 a2: LL(g('C', 'Mekong rice and river trade.', '湄公河稻米与河运贸易。'),
                         g('C', 'Repelled the Vietnamese (1749), then a Burmese vassal (1765).', '击退越南（1749年），后为缅甸藩属（1765年）。') if pid == LPB else g('D', 'Conquered by Thonburi (1778–1779).', '为吞武里所征服（1778—1779年）。'),
                         g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Under Burmese overlordship from 1765.', '1765年起受缅甸宗主。') if pid != CPS else g('C', 'Sayakumane\'s long reign.', '萨亚库曼长期在位。'))}
RAT_[THO] = {1767: CC(g('C', 'Recovery from devastation; the China junk trade revived.', '自残破中恢复；对华帆船贸易复兴。'), g('A', 'Reunited Siam, repelled Burma and conquered the Lao kingdoms.', '统一暹罗，击退缅甸，征服老挝诸国。'),
                      g('C', 'Temples restored; the Emerald Buddha brought to Thonburi.', '修复佛寺；玉佛迎至吞武里。'), g('B', 'A conqueror king who rebuilt the state, erratic at the end.', '重建国家之征服者君主，晚年乖张。'), tech=TECHG)}
RAT_[RAT] = {1782: CC(g('B', 'Junk trade with China and royal monopolies.', '对华帆船贸易与王室专营。'), g('A', 'Defeated the Nine Armies (1785–1786); ruled Lan Na and Laos.', '击败九军（1785—1786年）；统治兰纳与老挝。'),
                      g('B', 'The Ramakien and the Tipitaka revised (1788).', '《拉玛坚》与三藏校订（1788年）。'), g('A', 'The Three Seals Law (1805) codified the law.', '《三印法典》（1805年）编纂律法。'), tech=TECHG),
             1809: CC(g('B', 'Sugar and the China trade grew.', '蔗糖与对华贸易增长。'), g('B', 'Destroyed Vientiane; held Vietnam in Cambodia.', '毁万象；在柬埔寨与越南相持。'),
                      g('A', 'Sunthorn Phu\'s poetry and the Wat Pho inscriptions.', '顺通蒲之诗与卧佛寺碑铭。'), g('B', 'Stable kings; the Burney Treaty (1826).', '诸王安定；《伯尼条约》（1826年）。'), tech=TECHG),
             1851: CC(g('A', 'Rice exports boomed after the Bowring Treaty.', '《宝宁条约》后稻米出口激增。'), g('C', 'No major wars; Cambodia lost to France.', '无大战；柬埔寨归法国。'),
                      g('B', 'Mongkut\'s Dhammayuttika reform and scholarship.', '蒙固之法宗派改革与学术。'), g('B', 'Treaty diplomacy kept Siam independent.', '条约外交保全暹罗独立。'),
                      tech=g('B', 'Printing presses, steamships and the first modern buildings.', '印刷机、轮船与首批现代建筑。')),
             1868: CC(g('A', 'Railways, rice exports and a modern treasury.', '铁路、稻米出口与现代财政。'), g('C', 'Ceded lands to France and Britain.', '割地予法、英。'),
                      g('B', 'Modern schools and literature.', '现代学校与文学。'), g('A', 'Ministries and the monthon system centralised the state.', '设各部与省府制，国家集权化。'),
                      tech=g('B', 'Railways, telegraph and modern public works.', '铁路、电报与现代公共工程。'), soc=g('A', 'Slavery and corvée abolished; modern schools and hospitals.', '废奴除役；兴现代学校与医院。')),
             1910: CC(g('B', 'Rice exports; hit by the depression.', '稻米出口；受经济萧条冲击。'), g('C', 'A token force in the First World War.', '一战中派象征性部队。'),
                      g('B', 'Vajiravudh\'s literature and Chulalongkorn University.', '瓦吉拉武之文学与朱拉隆功大学。'), g('B', 'Treaties revised; a failed palace revolt (1912).', '修订条约；宫廷政变未遂（1912年）。'),
                      tech=g('B', 'Railways extended; electricity and radio in Bangkok.', '铁路延伸；曼谷通电与广播。'), soc=g('B', 'Compulsory primary education (1921).', '义务初等教育（1921年）。'))}
RAT_[PHY] = {1258: LL(g('C', L + 'rice of the Ing valley.', LZ + '英河流域之稻米。'), g('C', 'Took Pua; lost towns to Mangrai.', '取普阿；失城于孟莱。'),
                      g('C', L + 'chronicle tradition only.', LZ + '仅有编年史传统。'), g('C', 'Ngammueang an equal ally of Mangrai and Ram Khamhaeng.', '昂孟与孟莱、兰甘亨为平等盟友。'))}
RAT_[NAN] = {1323: LL(g('C', 'Salt wells of Bo Kluea.', '博克鲁阿之盐井。'), g('C', 'Joined Lan Na against Phayao (1338).', '与兰纳共攻帕尧（1338年）。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A small kingdom of the Nan basin.', '难河流域之小王国。')),
             1361: LL(g('C', 'Salt and river trade.', '盐与河运贸易。'), g('C', 'Aided Sukhothai against Ayutthaya (1376).', '援素可泰抗阿瑜陀耶（1376年）。'),
                      g('C', 'The sworn-alliance inscriptions with Sukhothai.', '与素可泰之盟誓碑铭。'), g('C', 'Kings poisoned on Ayutthaya\'s order.', '诸王遭阿瑜陀耶毒杀。')),
             1398: LL(g('C', 'Salt that tempted Lan Na.', '引兰纳觊觎之盐。'), g('D', 'Conquered by Phrae (1399) and Lan Na (1449).', '为帕府（1399年）与兰纳（1449年）所征服。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Succession wars decided by outside armies.', '继承之争由外军决定。'))}

RSRC = {SUK: 'enwiki;britannica_sukhothai', LANNA: 'enwiki;britannica_lan_na', AYU: 'enwiki;britannica_ayutthaya', LXG: 'enwiki;britannica_lan_xang',
        VTE: W, LPB: W, CPS: W, THO: 'enwiki;britannica_taksin', RAT: 'enwiki;britannica_rama_i', PHY: 'enwiki;cliopatria', NAN: W}
if CHM: RSRC[CHM] = 'enwiki;cliopatria'
for pid in ALL:
    ids = PH[pid]
    for sid in ids:
        ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
        gr = RAT_[pid][int(ph['start'])]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S135: switches', SW, 'new', NEW, 'phases', {k: len(v) for k, v in PH.items()})
