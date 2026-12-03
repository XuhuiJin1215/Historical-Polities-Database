"""S140 — S3-G02-G1e: South Sulawesi and Sumbawa — the fifth and last part of the Southeast Asia gap-filling batch G1.
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S140-G02-G1e.md. Template: changes/S139_G02_G1d.py.
One batch under W6 (4 adds, about 24 phases and 96 ruler rows): no split.

Adds (S128 plan, R1 b: negeri tested singly): Sultanate of Gowa with Tallo as a part (C073), Kingdom of Bone (C074),
Wajo (C075), Kingdom of Luwu (C076).
Records: Soppeng, Sidenreng (Ajatappareng), Tanete and the Mandar league (C077) defer; the kingdom of Bima before 1621 i4 and
the Sumbawan sultanates under Gowa i5_v3 (C093); Buton (C094) defer.

Switches (recommendation first; see the report):
  D1 Gowa's end under R7:
      'a' 18 November 1667, the Treaty of Bongaya, which R7 names (Gowa reduced to a vassal of the VOC, its dependencies
          transferred, all Europeans but the Dutch excluded); the renewed war of 1668–1669 is told in the note;
    | 'b' 12 June 1669, the fall of Somba Opu and Hasanuddin's abdication (Bongaya not yet in force while the war went on).
  D2 The Tellumpocco under Gowa (Bone 1611–1643, Wajo 1610–1670):
      'a' a phase: Gowa's overlordship left Bone and Wajo their own rulers, armies and wars among the Bugis (Bone attacked
          Wajo's Peneki in 1643; Wajo fought as Gowa's ally); the Tellumpocco left only overseas enemies to Gowa (Andaya:
          the agreement of 1624), read as tribute and overlordship, which R1 b does not count as a failure;
    | 'b' fails I5 V3 from the conquest: Bone's first span ends in 1611 (gap 1611–1667, the last 24 years under Gowa's
          appointee), Wajo's in 1610 (dependency gap 1610–1737, self-government kept).
  D3 Bone after 1667 (R7 and the VOC allies):
      'a' a second span 1667–1860: the VOC's ally under the Bungaya treaty (the reading of S139 D1 a: an alliance ends only
          with a contract that makes the ally a vassal); ends with the treaty of 13 February 1860 after the second Bone war,
          which reduced Bone "from a sovereign state allied with the Netherlands to a feudatory" (leen), the Dutch having
          installed Ahmad Idris (V1);
    | 'b' no second span (R7 read literally): under the Bungaya alliance the Company held the allies' trade and external
          affairs (Andaya) and required its passes of every ship; Bone 1667–1860 recorded i2_t1.

Run from the repo root:  python changes/S140_G02_G1e.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S140_{k}', 'a') for k in ('D1', 'D2', 'D3')}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3 = (SW[k] == 'a' for k in ('D1', 'D2', 'D3'))
d = Data('.', session='S140')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
VOC, NL, TER = 'P00812', 'P00950', 'P00747'
GOWA_END = 1667 if A1 else 1669
BONE_E1 = 1643 if A2 else 1611
WAJO_E1 = 1670 if A2 else 1610

# ------------------------------------------------------------------ sources
for args in [
        ('macknight2020', 'Campbell Macknight, Mukhlis Paeni and Muhlis Hadrawi (eds and trans.), The Bugis Chronicle of Bone (ANU Press, 2020), doi:10.22459/BCB.2020', 'https://library.oapen.org/bitstream/20.500.12657/37222/1/Bugis.pdf', DATE,
         'Open access (CC BY-NC-ND). Read through summaries of the introduction, commentary and Appendix 2: absolute dates are reckoned back from 1611 with the chronicle\'s reign lengths (Matasilompoqe 1368–1400, La Ummasaq 1400–1410, Kerrampeluaq 1410–1482, Makkalempie 1482–1502, Mappajungnge 1502–1529, Boteqe 1529–1554, Bongkangnge 1554–1584, La Icca 1584–1595, La Pattawe 1595–1602, We Tenrituppu 1602–1611, La Tenrirua 1611), imprecise before 1600; La Tenripale 1611–1630; La Maddaremmeng from 1630, taken to Makassar 1644 and exiled to Siang 1646, reinstalled 7 February 1667, abdicated 1672; To Bala set over Bone by Gowa c. 1643 until his revolt (7 August 1660); Arung Palakka ArumPone 1672–1696'),
        ('andaya1981', 'Leonard Y. Andaya, The Heritage of Arung Palakka: A History of South Sulawesi (Celebes) in the Seventeenth Century (Martinus Nijhoff, 1981; KITLV Verhandelingen 91; open access)', 'https://library.oapen.org/bitstream/20.500.12657/32242/1/613368.pdf', DATE,
         'Read in parts through summaries: Gowa kept La Tenripale on Bone\'s throne after the conquest of 1611 (South Sulawesi treaty custom); under Alauddin (1624) the Tellumpocco agreed to leave overseas enemies to Gowa for a guarantee of their existence; in November 1643 Gowa set the Bone noble Tobala over Bone (kali, or jennang), and after the second Passempe Bone was reduced from vassal to subordinate, ruled by a Gowa-appointed regent for two decades; Wajo was Gowa\'s ally; Luwu kept its independence by marriage alliance with Gowa; Karaeng Karunrung Tumabicarabutta from 1654, exiled 26 May 1664; after Bungaya the Company held trade and external affairs and Arung Palakka internal affairs, and every ship needed the Company\'s pass. The appendix of rulers and the treaty text were not reached'),
        ('caldwell2019', 'Ian Caldwell, "Luwu, Cina, Soppeng, Wajo and Bone" (working genealogies of the pre-Islamic rulers, revised 21 August 2019)', 'https://www.oxis.org/resources-3/pre-islamic-chronologies/chronologies.pdf', DATE,
         'Read through a summary: Luwu\'s rulers are dated only by century (Bataraguru, 15th century, named in a peace treaty that made Bone a client of Luwu; Dewaraja, early 16th century, the least questionable); Wajo\'s batara La Tenribali 1439–1454, La Mataesso 1454–1458, La Pateddungi 1468–1473, arung matoa La Palewo 1473–1488 … La Tadampareq 1498–1528, La Sangkuru 1607–1611; Bone\'s La Umasaq c. 1423–1447 (after Macknight and Muhlis)'),
        ('koolhof1993', 'Sirtjo Koolhof and Roger Tol, "The Delight of the Dutch Compagnie: On the Toloqna Musuq Bone by Daeng ri Aja", Jambatan 11(3) (1993), pp. 99–108', 'https://mail.oxis.org/articles-k-z/koolhof_1993.pdf', DATE,
         'Read through a summary: the Dutch sent an expedition in 1825 to force Bone to sign the renewed Bungaya treaty; Bone signed in 1838 but, by Dutch accounts, did not keep it; Queen Besse Kajuara did not come to Makassar to sign it (1857); the Dutch landed at Bajoe and took Watampone (1859)'),
        ('nordin2020', 'Mardiana Nordin, "Pemerintahan Kerajaan Bone abad ke-14 sehingga abad ke-19", Sejarah 29(2) (Universiti Malaya), doi:10.22452/sejarah.vol29no2.1', 'https://adab.um.edu.my/index.php/SEJARAH/article/view/37572', DATE,
         'Read through the abstract: the Dutch made Bone a fief (leenvorstendom) in 1860, after defeating it, and changed its administration thereafter'),
        ('idwiki_sulsel', 'Indonesian Wikipedia: "Daftar pemimpin Wajo", "Kerajaan Wajo", "Kedatuan Luwu", "Kesultanan Bone", "Kesultanan Gowa"', 'https://id.wikipedia.org/', DATE,
         'Read through the built-in browser (MediaWiki API): the list of the batara and arung matoa of Wajo after Abidin (1983, 1985) and Wellen (2014); Wajo fully sovereign again after the peace with Bone (1737), the Dutch siege of Tosora abandoned (March 1741); Wajo and Soppeng signed the Korte Verklaring after the fall of Gowa and Bone (1905); Gowa remained independent until the early 20th century after 1669')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7G = ('R7 (standards v1.42), which names "Bongaya 1667" (S140 D1 a)', 'R7（标准v1.42）明举“1667年邦加亚条约”（S140 D1 a）')
CHR = ('the Bugis Chronicle of Bone (Macknight, Paeni and Hadrawi 2020, Appendix 2: dates reckoned back from 1611)', '《波尼武吉斯编年史》（麦克奈特、帕埃尼、哈德拉维2020年，附录二：自1611年按在位年数逆推）')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

# ------------------------------------------------------------------ 1. Gowa (with Tallo as a part), S128 C073
GOW_PH = [P(1511, 1546, 'Tumapaqrisiq Kallonna', '图马帕里西克·卡隆纳',
            'From the conquest of the port of Garassiq (possibly 1511) under Tumapaqrisiq Kallonna, the first karaeng described in detail by the Gowa chronicle: thirteen Makassar states made vassals, the war that made Tallo Gowa\'s junior ally (late 1530s or early 1540s), the first harbourmaster and written laws, until the accession of Tunipalangga (c. 1546).',
            '自图马帕里西克·卡隆纳（戈瓦编年史首位详述之卡朗）征服加拉西克港（或在1511年）起：十三个望加锡小国为藩属，与塔洛之战使塔洛成为戈瓦之次盟（1530年代末或1540年代初），始设港务长与成文法，至图尼帕朗加即位（约1546年）止。'),
          P(1546, 1593, 'Tunipalangga to Tunipasuluq', '图尼帕朗加至图尼帕苏卢克',
            'From the accession of Tunipalangga (c. 1546): firearms, brick fortifications and Somba Opu as the seat of government, the conquest of the Ajatappareng and most of South Sulawesi, the pact with the Malay merchants (1561), the wars with Bone and the Tellumpocco alliance against Gowa (1582), until Tunipasuluq was deposed (1593).',
            '自图尼帕朗加即位（约1546年）起：火器、砖砌城堡，以松巴奥普为政府驻地，征服阿贾塔帕伦及南苏拉威西大部，与马来商人立约（1561年），与波尼交战及“三峰同盟”抗戈瓦（1582年），至图尼帕苏卢克被废（1593年）止。'),
          P(1593, 1639, 'Alauddin and Karaeng Matoaya', '阿劳丁与卡朗·马托阿亚',
            'From the accession of the child Alauddin with Karaeng Matoaya of Tallo as regent and chief minister (1593): the conversion of the court to Islam (1605), the Islamic wars that subjected the Bugis kingdoms (1608–1611), the conquest of Sumbawa (1618–1626), Makassar\'s growth into the free port of eastern Indonesia, until Alauddin\'s death (1639).',
            '自幼主阿劳丁即位、塔洛之卡朗·马托阿亚为摄政兼首相（1593年）起：宫廷改宗伊斯兰教（1605年），伊斯兰战争使武吉斯诸国臣服（1608—1611年），征服松巴哇（1618—1626年），望加锡成为印尼东部之自由港，至阿劳丁卒（1639年）止。'),
          P(1639, 1653, 'Malikussaid and Pattingalloang', '马利库赛义德与帕廷加洛昂',
            'From the accession of Malikussaid with Karaeng Pattingalloang as chief minister (1639): the open port defended against the VOC\'s monopoly, the defeat of Bone at Passempe and its reduction under Gowa\'s regent (1643–1646), Pattingalloang\'s learning, until Malikussaid\'s death (1653).',
            '自马利库赛义德即位、卡朗·帕廷加洛昂为首相（1639年）起：抗荷兰东印度公司之专营以保开放港口，于帕森佩败波尼并以戈瓦所任摄政治之（1643—1646年），帕廷加洛昂之学问，至马利库赛义德卒（1653年）止。'),
          P(1653, GOWA_END, 'Hasanuddin and the Makassar War', '哈桑努丁与望加锡战争',
            'From the accession of Hasanuddin (1653): the VOC\'s seizure of Panakkukang (1660), the Bugis revolt led by Arung Palakka (1660), the exile of the chief minister Karunrung (1664), and the Makassar War against the VOC and its Bugis allies (from 1666), '
            + ('until the Treaty of Bongaya (18 November 1667).' if A1 else 'through the Treaty of Bongaya (1667) and the renewed war, until the fall of Somba Opu (12 June 1669).'),
            '自哈桑努丁即位（1653年）起：荷兰东印度公司夺取帕纳库康（1660年），阿隆·帕拉卡领导武吉斯人起事（1660年），首相卡伦隆被逐（1664年），与公司及其武吉斯盟友之望加锡战争（1666年起），'
            + ('至邦加亚条约（1667年11月18日）止。' if A1 else '经邦加亚条约（1667年）与再度开战，至松巴奥普陷落（1669年6月12日）止。'))]
GOWA = newp('gowa', fields={'name_en': 'Sultanate of Gowa', 'name_zh': '戈瓦苏丹国', 'enwiki': 'Sultanate of Gowa', 'founder_en': 'Tumapaqrisiq Kallonna', 'founder_zh': '图马帕里西克·卡隆纳'},
    spans=[{'start': 1511, 'end': GOWA_END, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;andaya1981;cliopatria',
            'note_en': 'S3-G02-G1e (S140): the Makassar kingdom of Gowa with Tallo, its twin kingdom and junior partner (Tallo\'s rulers were Gowa\'s chief ministers in the first half of the 17th century; a part of the polity, not counted separately), hegemon of South Sulawesi and much of eastern Indonesia, from 1605 a sultanate. ' + R1N[0] + 'counted from c. 1511, when Tumapaqrisiq Kallonna, the first karaeng described in detail by the Gowa chronicle, probably conquered the port of Garassiq (Makassar); the eight earlier rulers are known only from the chronicle\'s genealogy (v1.16). Traditional (nominal) start: c. 1350 (Tumanurung, the heavenly-descended first queen; mid-14th century in the list of rulers). Cliopatria counts the Sultanate of Gowa from 1512. '
                       + ('Ends on 18 November 1667 (' + R7G[0] + '): after defeats by the VOC under Speelman and the Bugis under Arung Palakka, Hasanuddin signed the Treaty of Bongaya, which reduced Gowa to a vassal of the Company, transferred its dependencies, excluded all Europeans but the Dutch from Makassar and gave the Company Fort Ujung Pandang (Rotterdam). Hasanuddin renewed the war (1668), and the fall of Somba Opu (12 June 1669) and his abdication ended it. '
                          if A1 else
                          'Ends on 12 June 1669 (S140 D1 b): the Treaty of Bongaya (18 November 1667), which R7 names, was broken when Hasanuddin renewed the war in 1668; the Company\'s capture of Somba Opu, Gowa\'s main fortress, ended the war and Hasanuddin abdicated; the treaty then took effect. ')
                       + 'Nominal end: 1906 (the Dutch South Sulawesi expedition: Sultan Husain died in flight and the kingdom was put under colonial administration). ' + T_A[0] + 'the Portuguese merchant António de Paiva\'s account of 1544 (which names Gowa), within the first half.',
            'note_zh': 'S3-G02-G1e（S140）：望加锡之戈瓦王国及其孪生王国、次级伙伴塔洛（17世纪前半塔洛之君为戈瓦首相；为本政权之一部，不另立），南苏拉威西及印尼东部大部之霸主，1605年起为苏丹国。' + R1N[1] + '自约1511年起算：戈瓦编年史首位详述之卡朗图马帕里西克·卡隆纳或于此年征服加拉西克港（望加锡）；此前八君仅见编年史之世系（v1.16）。传统（名义）起始：约1350年（天降之首位女王图马努隆；君主列表作14世纪中叶）。Cliopatria自1512年起计戈瓦苏丹国。'
                       + ('止于1667年11月18日（' + R7G[1] + '）：为斯皮尔曼所率荷兰东印度公司及阿隆·帕拉卡所率武吉斯人所败后，哈桑努丁签邦加亚条约：戈瓦降为公司之藩属，其属地移交公司，望加锡除荷兰人外禁一切欧洲人，乌戎潘当堡（鹿特丹堡）归公司。哈桑努丁再度开战（1668年），松巴奥普陷落（1669年6月12日）及其退位乃告终结。'
                          if A1 else
                          '止于1669年6月12日（S140 D1 b）：R7所举之邦加亚条约（1667年11月18日）因哈桑努丁1668年再度开战而破裂；公司攻陷戈瓦主堡松巴奥普，战事结束，哈桑努丁退位，条约始生效。')
                       + '名义终止：1906年（荷兰南苏拉威西远征：苏丹侯赛因出逃中身亡，王国归殖民政府治理）。' + T_A[1] + '葡萄牙商人安东尼奥·德·派瓦1544年之记述（提及戈瓦），在前半期。'}],
    phases=GOW_PH, src='enwiki;andaya1981', reason='S3-G02-G1e (S140): S128 C073 tested, Gowa added with Tallo as a part (R1 b)')

# ------------------------------------------------------------------ 2. Bone, S128 C074
BON_PH = [P(1400, 1482, 'La Ummasa and Kerrampelua', '拉乌马萨与克兰佩卢阿',
            'From the accession of La Ummasa (c. 1400 in the chronicle\'s reckoning): Bone grew from a handful of settlements round Watampone into a small kingdom under La Ummasa and his nephew Kerrampelua, whose long reign (72 years) the chronicle records, and once accepted Luwu\'s lordship in a peace treaty, until the accession of Makkalempie (1482).',
            '自拉乌马萨即位（据编年史推算约1400年）起：波尼由瓦塔姆波内周围数个聚落发展为小王国，历拉乌马萨及其外甥克兰佩卢阿（编年史记其在位72年），并曾以和约奉卢武为宗主，至马卡伦皮耶即位（1482年）止。'),
          P(1482, 1554, 'Makkalempie to Boteqe', '马卡伦皮耶至博特埃',
            'From the accession of the queen Makkalempie (1482): Bone\'s expansion north towards the mouth of the Cenrana against Luwu, the defeat of Luwu\'s Dewaraja at Celluq, and the reigns of Mappajungnge and Boteqe, until the accession of Bongkangnge (1554).',
            '自女王马卡伦皮耶即位（1482年）起：波尼向北扩张至岑拉纳河口以抗卢武，于切卢克败卢武之德瓦拉加，历马帕炯涅与博特埃二王，至邦康涅即位（1554年）止。'),
          P(1554, 1611, 'Bongkangnge to Tenrituppu', '邦康涅至滕里图普',
            'From the accession of Bongkangnge (1554): the long war with Gowa, the Treaty of Timurung that made Bone the elder brother of the Tellumpocco with Wajo and Soppeng (1582), the murder of La Icca and the reigns of La Pattawe and the queen We Tenrituppu, until Gowa\'s Islamic war forced Bone to accept Islam (1611).',
            '自邦康涅即位（1554年）起：与戈瓦长期交战，蒂穆隆条约使波尼与瓦约、索蓬结为“三峰同盟”并为兄长（1582年），拉伊卡遇弑，历拉帕塔韦与女王韦·滕里图普，至戈瓦之伊斯兰战争迫使波尼接受伊斯兰教（1611年）止。'
            + ('' if A2 else '政权第一时段终于此（S140 D2 b）。'))]
if not A2:
    BON_PH[-1]['note_en'] = BON_PH[-1]['note_en'][:-1] + ', which ends the first span (S140 D2 b).'
if A2:
    BON_PH.append(P(1611, 1643, 'Islam under Gowa\'s overlordship', '戈瓦宗主下之伊斯兰时期',
            'From the conversion and La Tenripale\'s accession, kept on the throne by Gowa (1611): Bone a Muslim vassal of Gowa that kept its own rulers, army and the Tellumpocco, leaving overseas enemies to Gowa (1624), until La Maddaremmeng\'s war with Wajo brought Gowa\'s attack at Passempe and the appointment of Tobala over Bone (1643).',
            '自改宗及拉滕里帕勒即位（1611年，戈瓦许其在位）起：波尼为戈瓦之穆斯林藩属，仍有己之君主、军队与“三峰同盟”，海外之敌则委于戈瓦（1624年），至拉马达伦蒙攻瓦约致戈瓦于帕森佩来攻并任托巴拉治波尼（1643年）止。'))
BON_PH2 = [P(1667, 1696, 'La Maddaremmeng and Arung Palakka', '拉马达伦蒙与阿隆·帕拉卡',
                 'The first phase of the second span. From the reinstatement of La Maddaremmeng (7 February 1667) as the VOC and the Bugis defeated Gowa: Bone the VOC\'s chief ally and overlord of South Sulawesi, Arung Palakka\'s conquest of Wajo (1670) and his reign as ArumPone (1672–1696), until his death (1696).',
                 '第二时段之首阶段。自拉马达伦蒙复位（1667年2月7日，时荷兰东印度公司与武吉斯人败戈瓦）起：波尼为公司首要盟友、南苏拉威西之宗主，阿隆·帕拉卡征服瓦约（1670年）并为波尼王（1672—1696年），至其卒（1696年）止。'),
            P(1696, 1749, 'La Patau to Batari Toja', '拉帕陶至巴塔丽·托加',
                 'From the accession of La Patau (1696): the successors of Arung Palakka, the personal unions with Soppeng and Luwu under Batari Toja, and the defeat by Wajo under La Maddukelleng with the peace of 1737, until the accession of La Temmassonge (1749).',
                 '自拉帕陶即位（1696年）起：阿隆·帕拉卡之继承者，巴塔丽·托加时与索蓬、卢武共主，败于拉马杜克伦所率之瓦约并订1737年和约，至拉滕马松厄即位（1749年）止。'),
               P(1749, 1812, 'La Temmassonge and La Tenritappu', '拉滕马松厄与拉滕里塔普',
                 'From the accession of La Temmassonge (1749): Bone again the leading power of the peninsula beside the Company, its war with Wajo\'s Peneki, and La Tenritappu\'s long reign, until the accession of La Mappatunru (1812).',
                 '自拉滕马松厄即位（1749年）起：波尼复为半岛首强而与公司并立，与瓦约之佩内基交战，拉滕里塔普长期在位，至拉马帕通鲁即位（1812年）止。'),
               P(1812, 1860, 'The British interregnum to the second Bone war', '英国过渡期至第二次波尼战争',
                 'From the accession of La Mappatunru (1812): Bone\'s wars with the British (1814, 1816), its refusal of the renewed Bungaya treaty and the First Bone War (1824–1825), the signature of 1838, and the second Bone war (1859–1860), until the treaty of 13 February 1860.',
                 '自拉马帕通鲁即位（1812年）起：与英国交战（1814、1816年），拒续邦加亚条约及第一次波尼战争（1824—1825年），1838年签约，第二次波尼战争（1859—1860年），至1860年2月13日之约止。')]
BON_SP = [{'start': 1400, 'end': BONE_E1, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'macknight2020;andaya1981;enwiki',
           'note_en': 'S3-G02-G1e (S140): the Bugis kingdom of Bone on the east coast of the south-west peninsula, ruled by the ArumPone ("the king who resides in Bone") with the council of the ade\' pitu, from 1611 a sultanate. ' + R1N[0] + 'counted from c. 1400, the accession of La Ummasa in ' + CHR[0] + '; the first ruler, Manurung ri Matajang (Matasilompoqe), is a heavenly-descended tomanurung and is excluded from the chronology (Caldwell). Traditional (nominal) start: c. 1350 (Manurung ri Matajang; 1330 or 1350 in later lists, 1366 for La Ummasa in Crawfurd\'s reckoning followed by enwiki). '
                      + ('Gowa conquered Bone in its Islamic war (1611) and kept La Tenripale on the throne; Bone stayed Gowa\'s vassal with its own rulers and army (S140 D2 a). Ends in November 1643: after Bone\'s defeat at Passempe (8 October 1643) Gowa set the Bone noble Tobala over the kingdom as regent (kali or jennang), an overlord\'s choice of the ruler (V1); the revolt of La Tenriaji, whom the people raised without Gowa\'s knowledge, was crushed at the second Passempe (18 April – 25 May 1646) and Bone was reduced to "slave" status (enwiki "Battle of Passempe"; Andaya; the chronicle). '
                         if A2 else
                         'Ends in 1611 (S140 D2 b): conquered by Gowa in its Islamic war, Bone became Gowa\'s vassal and left its external affairs to Gowa (the Tellumpocco agreement of 1624 in Andaya), failing I5 V3; it kept its own rulers until Gowa set Tobala over it (November 1643). ')
                      + T_A[0] + 'the Makassar annals (lontaraq bilang), contemporary from the early 17th century, recording Bone\'s conversion (1611), within the first half.',
           'note_zh': 'S3-G02-G1e（S140）：西南半岛东岸之武吉斯王国波尼，其君称“阿伦蓬内”（居于波尼之王），与“七议”会议共治，1611年起为苏丹国。' + R1N[1] + '自约1400年起算，即' + CHR[1] + '所记拉乌马萨即位之年；首君马努隆·里·马塔章（马塔西隆波埃）为天降之“图马努隆”，不入年表（考德威尔）。传统（名义）起始：约1350年（马努隆·里·马塔章；后世列表作1330或1350年，克劳弗德推算拉乌马萨即位为1366年，英文维基从之）。'
                      + ('戈瓦于伊斯兰战争中征服波尼（1611年），许拉滕里帕勒在位；波尼为戈瓦之藩属而仍有己之君主与军队（S140 D2 a）。止于1643年11月：波尼于帕森佩战败（1643年10月8日）后，戈瓦任波尼贵族托巴拉为摄政（卡利或“耶南”）治之，乃宗主择君（V1）；民众未经戈瓦而拥立之拉滕里阿吉起事，于第二次帕森佩之役（1646年4月18日—5月25日）被平，波尼降为“奴”地位（英文维基“帕森佩战役”；安达亚；编年史）。'
                         if A2 else
                         '止于1611年（S140 D2 b）：波尼于伊斯兰战争中为戈瓦所征服，成为戈瓦之藩属，对外事务委于戈瓦（安达亚所记1624年“三峰同盟”之约），不合I5 V3；其仍有己之君主，至戈瓦任托巴拉治之（1643年11月）。')
                      + T_A[1] + '望加锡编年纪（lontaraq bilang），17世纪初起为同时代记载，记波尼改宗（1611年），在前半期。'}]
GAPB = ('After a gap (1643–1667: Gowa governed Bone through its appointee Tobala and then Arung Amali; the interruption is under 25 years and the house of Bone returned (§3.3)), ',
        '经中断（1643—1667年：戈瓦先后以其所任之托巴拉与阿隆·阿马利治波尼；中断不足25年，波尼王室复归（§3.3））后，')
NEWB = ('S3-G02-G1e (S140) D2 b: the Kingdom of Bone restored in 1667, a new polity under §3.3 (criterion 5) linked by restoration_of: Bone failed I5 V3 from 1611 and from November 1643 was governed by Gowa\'s appointees Tobala and Arung Amali, so the interruption (1611–1667) is longer than 25 years and is not a dependency gap (self-government was lost from 1643, §3.3a v1.9). ',
        'S3-G02-G1e（S140）D2 b：1667年复国之波尼王国，依§3.3（第5项）为新政权，以restoration_of相连：波尼自1611年不合I5 V3，1643年11月起由戈瓦所任之托巴拉与阿隆·阿马利治理，故中断（1611—1667年）逾25年，且非依附中断（1643年起失去自治，§3.3a v1.9）。')
BODY = ('La Maddaremmeng was reinstalled as ArumPone on 7 February 1667, when Gowa\'s men in Bone went over to Arung Palakka and the VOC (the chronicle). Bone was the Company\'s ally under the Treaty of Bongaya and, by treaty and in practice, overlord of South Sulawesi outside the Dutch lands until 1814; the Company held trade and external affairs while Arung Palakka ruled within (Andaya), read as an alliance that left Bone its own wars and succession, as in S139 D1 a (S140 D3 a). Bone refused the renewed Bungaya treaty (1824), fought the First Bone War (1824–1825) and signed only in 1838 (Koolhof and Tol). Ends on 13 February 1860: after the second Bone war the Dutch installed Ahmad Idris (Singkerru Rukka), who signed a treaty that reduced Bone from a sovereign state allied with the Netherlands to a feudatory (leen) and ceded Sinjai, Kajang and Bulukumba (enwiki "Second Bone War"; Nordin: leenvorstendom, 1860). Nominal end: 1905 (the Dutch conquest in the South Sulawesi expedition; La Pawawoi exiled; the kingdom under direct rule, restored as a self-governing land 1931–1950).',
        '1667年2月7日，戈瓦驻波尼之众投向阿隆·帕拉卡与荷兰东印度公司，拉马达伦蒙复位为波尼王（编年史）。波尼为邦加亚条约下公司之盟友，依约亦事实上为南苏拉威西除荷兰属地外之宗主，至1814年；公司掌贸易与对外事务，阿隆·帕拉卡治内（安达亚），依S139 D1 a读作同盟，波尼仍自主战和与继承（S140 D3 a）。波尼拒续邦加亚条约（1824年），经第一次波尼战争（1824—1825年），至1838年始签（库尔霍夫与托尔）。止于1860年2月13日：第二次波尼战争后荷兰立艾哈迈德·伊德里斯（辛克鲁·鲁卡），其所签之约使波尼由与荷兰结盟之主权国降为封臣（leen），并割新賈、卡章与布卢昆巴（英文维基“第二次波尼战争”；诺丁：1860年为“封邑”）。名义终止：1905年（南苏拉威西远征中为荷兰所征服；拉帕瓦沃伊被流放；王国归直接统治，1931—1950年复为自治领）。')
SP2 = {'start': 1667, 'end': 1860, 'certainty': 'probable', 'source': 'macknight2020;andaya1981;koolhof1993;nordin2020;enwiki'}
if A3 and A2:
    BON_SP.append({**SP2, 'note_en': GAPB[0] + BODY[0], 'note_zh': GAPB[1] + BODY[1]})
    BON_PH += BON_PH2
elif not A3:
    BON_SP[0]['note_en'] += ' Nominal end: 1905 (the Dutch conquest in the South Sulawesi expedition; after 1667 Bone was the VOC\'s ally under the Bungaya treaty, recorded i2_t1 under S140 D3 b).'
    BON_SP[0]['note_zh'] += '名义终止：1905年（南苏拉威西远征中为荷兰所征服；1667年后波尼为邦加亚条约下荷兰东印度公司之盟友，依S140 D3 b记为i2_t1）。'
BONE = newp('bone', fields={'name_en': 'Kingdom of Bone', 'name_zh': '波尼王国', 'enwiki': 'Bone State', 'founder_en': 'La Ummasa', 'founder_zh': '拉乌马萨'},
    spans=BON_SP, phases=BON_PH, src='macknight2020;enwiki', reason='S3-G02-G1e (S140): S128 C074 tested, Bone added (R1 b)')
BONE2 = BONE if A3 else None
if A3 and not A2:
    BON_PH2[0]['note_en'] = BON_PH2[0]['note_en'].replace('The first phase of the second span. ', '')
    BON_PH2[0]['note_zh'] = BON_PH2[0]['note_zh'].replace('第二时段之首阶段。', '')
    BONE2 = newp('bone2', fields={'name_en': 'Kingdom of Bone', 'name_zh': '波尼王国', 'qualifier_en': '1667–1860', 'qualifier_zh': '1667—1860年', 'enwiki': 'Bone State', 'founder_en': 'La Maddaremmeng', 'founder_zh': '拉马达伦蒙'},
        spans=[{**SP2, 'note_en': NEWB[0] + BODY[0], 'note_zh': NEWB[1] + BODY[1]}], phases=BON_PH2, src='macknight2020;enwiki', reason='S3-G02-G1e (S140) D2 b: Bone restored in 1667 after more than 25 years (§3.3)')
    d.add_relation(BONE2, BONE, 'restoration_of', start=1667, certainty='probable', source='macknight2020', note_en='The house of Bone restored by Arung Palakka and the VOC after Gowa\'s rule (S140 D2 b: a new polity under §3.3)', note_zh='阿隆·帕拉卡与荷兰东印度公司于戈瓦统治后复立波尼王室（S140 D2 b：依§3.3为新政权）')

# ------------------------------------------------------------------ 3. Wajo, S128 C075
WAJ_PH = [P(1440, 1474, 'The batara of Wajo', '瓦约之巴塔拉',
            'From La Tenribali\'s contract under the bajo tree with the chiefs of Boli (c. 1440): Wajo grew out of Cinnotabi under three batara ruling as absolute monarchs, until the third, La Pateddungi, was deposed and the council elected the first arung matoa (1474).',
            '自拉滕里巴利于巴约树下与博利诸首领立约（约1440年）起：瓦约由钦诺塔比发展而来，历三位专制之巴塔拉，至第三位拉帕特东吉被废、会议选出首位阿隆马托阿（1474年）止。'),
          P(1474, 1582, 'The first arung matoa', '早期阿隆马托阿',
            'From the election of La Palewo as the first arung matoa (1474): an elective principality governed with the council of forty, La Tadampareq\'s gains from Sidenreng and Cina beside Luwu, and Wajo\'s turn to Gowa\'s side by the 1560s, until the Treaty of Timurung (1582).',
            '自拉帕勒沃当选首位阿隆马托阿（1474年）起：与四十人会议共治之选举公国，拉塔丹帕雷克时随卢武取西登朗与钦纳之地，1560年代转附戈瓦，至蒂穆隆条约（1582年）止。'),
          P(1582, 1610, 'The Tellumpocco alliance', '“三峰同盟”时期',
            'From the Treaty of Timurung (1582), which made Wajo the middle brother of the Tellumpocco with Bone and Soppeng: Gowa\'s attacks of 1582 repulsed, La Mungkace\'s long rule, until Gowa\'s Islamic war forced Wajo to accept Islam (1610)' + ('.' if A2 else ', which ends the first span (S140 D2 b).'),
            '自蒂穆隆条约（1582年）使瓦约与波尼、索蓬结为“三峰同盟”并居中为弟起：击退戈瓦1582年之攻，拉蒙卡切长期在位，至戈瓦之伊斯兰战争迫使瓦约接受伊斯兰教（1610年）止' + ('。' if A2 else '，第一时段终于此（S140 D2 b）。'))]
if A2:
    WAJ_PH.append(P(1610, 1670, 'Gowa\'s ally', '戈瓦之盟邦',
            'From the conversion of Wajo by Gowa (1610): Wajo a loyal subordinate ally of Gowa with its own elected arung matoa, its war with Bone and the gains of 1643–1646, its refusal to join Arung Palakka (1660) and its fight beside Gowa in the Makassar War, until Tosora fell to Bone and the VOC (December 1670).',
            '自为戈瓦所化而改宗（1610年）起：瓦约为戈瓦之忠实次盟，仍自选阿隆马托阿，与波尼交战并于1643—1646年有所得，拒从阿隆·帕拉卡（1660年），于望加锡战争中助戈瓦作战，至托索拉陷于波尼与荷兰东印度公司（1670年12月）止。'))
WAJ_PH += [P(1737, 1795, 'La Maddukelleng and the Wajo hegemony', '拉马杜克伦与瓦约霸权',
             'The first phase of the second span. From La Maddukelleng\'s victory over Bone and the peace of 1737: Wajo the leading power of South Sulawesi and of the Tellumpocco, the attack on Makassar (1739) and the Dutch siege of Tosora abandoned (1741), the civil wars over Sidenreng and the long vacancy of the arung matoa after 1770, until La Mallalengeng\'s election (1795).',
             '第二时段之首阶段。自拉马杜克伦败波尼并订1737年和约起：瓦约为南苏拉威西及“三峰同盟”之首，攻望加锡（1739年），荷兰围托索拉而退（1741年），因西登朗而起内战，1770年后阿隆马托阿久缺，至拉马拉伦恩当选（1795年）止。'),
           P(1795, 1906, 'La Mallalengeng to the Short Declaration', '拉马拉伦恩至《简短声明》',
             'From the election of La Mallalengeng (1795): Wajo\'s merchants and diaspora across the archipelago, Brooke\'s visit (1840), long vacancies and conflicts among the Bugis states as Dutch power grew, until Wajo signed the Short Declaration after the Dutch South Sulawesi expedition (c. 1906).',
             '自拉马拉伦恩当选（1795年）起：瓦约商人与侨民遍及群岛，布鲁克来访（1840年），荷兰势力日盛之际阿隆马托阿屡缺、武吉斯诸国相争，至荷兰南苏拉威西远征后瓦约签《简短声明》（约1906年）止。')]
GAPW = (('After a dependency gap (' + str(WAJO_E1) + '–1737: '
         + ('the treaty forced on La Palili after the fall of Tosora restricted Wajo\'s political, trade and military power in addition to the Bungaya treaty (R7), and Bone dominated it; '
            if A2 else
            'Gowa\'s subordinate ally without external action of its own (S140 D2 b, V3), then, after the fall of Tosora (1670), bound by a treaty that restricted its political, trade and military power in addition to the Bungaya treaty (R7) and dominated by Bone; ')
         + 'Wajo kept its own elected arung matoa and council throughout (§3.3a)), '),
        ('经依附中断（' + str(WAJO_E1) + '—1737年：'
         + ('托索拉陷落后拉帕利利被迫所签之约于邦加亚条约之外复限制瓦约之政治、贸易与军事（R7），波尼凌驾其上；'
            if A2 else
            '为戈瓦之次盟而无自主对外行动（S140 D2 b，V3），托索拉陷落（1670年）后又受邦加亚条约之外限制其政治、贸易与军事之约所束（R7），波尼凌驾其上；')
         + '瓦约始终自选阿隆马托阿并保有会议（§3.3a））后，'))
WAJO = newp('wajo', fields={'name_en': 'Wajo', 'name_zh': '瓦约', 'enwiki': 'Wajoq', 'founder_en': 'La Tenribali', 'founder_zh': '拉滕里巴利'},
    spans=[{'start': 1440, 'end': WAJO_E1, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'idwiki_sulsel;caldwell2019;enwiki',
            'note_en': 'S3-G02-G1e (S140): the Bugis principality of Wajo (Wajoq) round Tosora and the central lakes, a confederation of three districts (limpo) under an elected arung matoa and a council of forty from 1474. ' + R1N[0] + 'counted from c. 1440, when La Tenribali of Cinnotabi made the contract under the bajo tree with the chiefs of Boli and became the first batara (Caldwell: 1439–1454; a narrative tradition about a possibly historical founder, v1.16). Traditional (nominal) start: c. 1400 (La Patiroi of Cinnotabi, the polity from which Wajo grew). '
                       + ('Gowa converted Wajo by force (1610) and Wajo became its loyal ally, keeping its own arung matoa and army (S140 D2 a). Ends in December 1670 (R7): La Tenrilai, who had refused to abide by the Bungaya treaty, was killed when Tosora fell to Arung Palakka\'s Bone and the VOC, and his successor La Palili had to sign a treaty restricting Wajo\'s political, trade and military power in addition to the Bungaya treaty (enwiki and idwiki "Wajoq"/"Kerajaan Wajo"). '
                          if A2 else
                          'Ends in 1610 (S140 D2 b): Gowa\'s Islamic war forced Wajo to accept Islam, and the Tellumpocco left their external affairs to Gowa (V3). ')
                       + T_A[0] + 'the Makassar annals (lontaraq bilang), contemporary from the early 17th century, recording Wajo\'s conversion (1610), within the first half.',
            'note_zh': 'S3-G02-G1e（S140）：托索拉及中部湖区之武吉斯公国瓦约，由三个区（limpo）结成，1474年起由选举之阿隆马托阿与四十人会议共治。' + R1N[1] + '自约1440年起算：钦诺塔比之拉滕里巴利于巴约树下与博利诸首领立约，为首位巴塔拉（考德威尔：1439—1454年；关于可能真实之开国者之叙事传统，v1.16）。传统（名义）起始：约1400年（钦诺塔比之拉帕蒂罗伊，瓦约由此发展而来）。'
                       + ('戈瓦以武力使瓦约改宗（1610年），瓦约遂为其忠实盟邦，仍有己之阿隆马托阿与军队（S140 D2 a）。止于1670年12月（R7）：拒守邦加亚条约之拉滕里莱于托索拉陷于阿隆·帕拉卡之波尼与荷兰东印度公司时阵亡，继任之拉帕利利被迫签约，于邦加亚条约之外复限制瓦约之政治、贸易与军事（英文与印尼文维基“瓦约”）。'
                          if A2 else
                          '止于1610年（S140 D2 b）：戈瓦之伊斯兰战争迫使瓦约接受伊斯兰教，“三峰同盟”之对外事务委于戈瓦（V3）。')
                       + T_A[1] + '望加锡编年纪（lontaraq bilang），17世纪初起为同时代记载，记瓦约改宗（1610年），在前半期。'},
           {'start': 1737, 'end': 1906, 'end_precision': 'circa', 'certainty': 'probable', 'source': 'idwiki_sulsel;enwiki',
            'note_en': GAPW[0] + 'La Maddukelleng, a Wajorese exile returned from Borneo, took Peneki (1736), became arung matoa and defeated Bone; by the peace of mid-1737 Bone compensated Wajo for its losses since the Makassar War and Wajo, "fully sovereign again", led the Tellumpocco: a real recovery under R7 (standards v1.42). The VOC and Bone besieged Tosora in 1741 but withdrew. Ends c. 1906: after the fall of Gowa and Bone in the South Sulawesi expedition of 1905, Wajo under La Ishak Manggabarani signed the Korte Verklaring (Short Declaration), giving up its external affairs to the Netherlands (idwiki "Kerajaan Wajo"; enwiki). No Dutch contract between 1737 and the Short Declaration was found in the sources read; the renewed Bungaya treaty of 1824 was not read, so certainty stays probable. Nominal end: 1957 (the self-governing land became Wajo Regency; no arung matoa elected after 1949).',
            'note_zh': GAPW[1] + '自婆罗洲归来之瓦约流亡者拉马杜克伦取佩内基（1736年），为阿隆马托阿并败波尼；1737年中之和约使波尼赔偿瓦约自望加锡战争以来之损失，瓦约“复得完全主权”，为“三峰同盟”之首：依R7（标准v1.42）属真正之恢复。1741年荷兰东印度公司与波尼围托索拉而退。约止于1906年：1905年南苏拉威西远征中戈瓦与波尼陷落后，瓦约于拉伊萨克·曼加巴拉尼时签《简短声明》，对外事务交予荷兰（印尼文维基“瓦约王国”；英文维基）。所读资料中未见1737年至《简短声明》间之荷兰契约；1824年续订之邦加亚条约未读，故确定性为probable。名义终止：1957年（自治领改为瓦约县；1949年后不再选阿隆马托阿）。'}],
    phases=WAJ_PH, src='idwiki_sulsel;enwiki', reason='S3-G02-G1e (S140): S128 C075 tested, Wajo added (R1 b)')

# ------------------------------------------------------------------ 4. Luwu, S128 C076
LUW_PH = [P(1450, 1493, 'The early datu', '早期达图',
            'From Bataraguru (c. 1450), the earliest identifiable ruler, named in a peace treaty that made Bone Luwu\'s client: a Bugis-led coalition of the Gulf of Bone living from the iron of Lake Matano smelted at Malangke, overlord of Wajo and much of the peninsula, until the accession of Dewaraja (c. 1493).',
            '自最早可辨之君巴塔拉古鲁（约1450年，见于使波尼为卢武附庸之和约）起：武吉斯人领导之波尼湾联盟，以马塔诺湖铁矿于马朗克冶炼为生，为瓦约及半岛大部之宗主，至德瓦拉加即位（约1493年）止。'),
          P(1493, 1605, 'Dewaraja to the conversion', '德瓦拉加至改宗',
            'From the accession of Dewaraja (c. 1493): his wars against Wajo and Sidenreng and his defeat by Bone at Celluq, Luwu\'s eclipse by the agrarian kingdoms of the south, until the datu La Patiwareq accepted Islam (February 1605).',
            '自德瓦拉加即位（约1493年）起：其攻瓦约与西登朗而于切卢克败于波尼，卢武为南方农耕诸国所掩，至达图拉帕蒂瓦雷克皈依伊斯兰教（1605年2月）止。'),
          P(1605, 1663, 'Islamic Luwu and the Gowa alliance', '伊斯兰化之卢武与戈瓦同盟',
            'From La Patiwareq\'s conversion (4 or 5 February 1605), the first of the major South Sulawesi rulers: Luwu kept its independence by marriage and alliance with Gowa, the court moved from Malangke to Palopo after a civil war (c. 1620), and its datu fought beside Gowa (1644, 1660), until the accession of Settiaraja (1663).',
            '自拉帕蒂瓦雷克改宗（1605年2月4或5日，南苏拉威西大国君主中之首位）起：卢武以联姻与结盟于戈瓦保其独立，内战后王廷自马朗克迁巴洛坡（约1620年），其达图助戈瓦作战（1644、1660年），至塞蒂亚拉加即位（1663年）止。'),
          P(1663, 1778, 'Settiaraja to We Tenrileleang', '塞蒂亚拉加至韦·滕里莱莱昂',
            'From the accession of Settiaraja (1663): the Makassar War, Settiaraja\'s deposition and reinstatement (1676), Bone\'s hegemony, the female datu Batari Tungke and Batari Toja (also ruler of Bone and Soppeng) and We Tenrileleang\'s two reigns, until the accession of La Tenripeppang (1778).',
            '自塞蒂亚拉加即位（1663年）起：望加锡战争，塞蒂亚拉加被废而复位（1676年），波尼霸权，女达图巴塔丽·通克与巴塔丽·托加（兼波尼与索蓬之主）及韦·滕里莱莱昂两度在位，至拉滕里佩庞即位（1778年）止。'),
          P(1778, 1906, 'La Tenripeppang to Andi Kambo', '拉滕里佩庞至安迪·坎博',
            'From the accession of La Tenripeppang (1778): a decayed state with its capital at Palopo (Brooke, 1830s), the datu of the 19th century, until the Dutch South Sulawesi expedition brought Luwu under the Short Declaration in Andi Kambo\'s reign (c. 1906).',
            '自拉滕里佩庞即位（1778年）起：以巴洛坡为都之衰微之国（布鲁克，1830年代），19世纪诸达图，至荷兰南苏拉威西远征于安迪·坎博在位时使卢武签《简短声明》（约1906年）止。')]
LUWU = newp('luwu', fields={'name_en': 'Kingdom of Luwu', 'name_zh': '卢武王国', 'enwiki': 'Kingdom of Luwu', 'founder_en': 'Bataraguru', 'founder_zh': '巴塔拉古鲁'},
    spans=[{'start': 1450, 'end': 1906, 'start_precision': 'circa', 'end_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;caldwell2019;andaya1981;idwiki_sulsel',
            'note_en': 'S3-G02-G1e (S140): the Bugis-led kingdom of the Gulf of Bone, ruled by the Datu (Pajung) from Malangke and from c. 1620 Palopo, regarded as the most senior of the Bugis kingdoms. ' + R1N[0] + 'counted from c. 1450, Bataraguru, the earliest identifiable ruler (mid-15th century; named in a peace treaty with Bone in the Bone and Wajo chronicles); the older dates (10th–14th century, Braam Morris 1889, after the La Galigo) are not supported by archaeology, which finds Bugis settlement in Luwu only from c. 1300 (enwiki; Caldwell). Nominal start: 1365 (Luwu named with Bantaeng and Uda as a power of the peninsula in the Desawarnana; a single record, R4). Luwu kept its independence beside Gowa by marriage and alliance (Andaya). Ends c. 1906, when the Dutch South Sulawesi expedition brought Luwu under the Short Declaration in the reign of Andi Kambo. Luwu\'s relation to the VOC after the Makassar War (whether a contract made it a vassal before 1906, R7) could not be read; the renewed Bungaya treaty of 1824 counted it among the allied or fief kingdoms (a Hasanuddin University study, abstract only); certainty disputed. Nominal end: 1954 (the self-governing kingdom abolished; the office of Datu Luwu continues). ' + T_A[0] + 'the Makassar annals (lontaraq bilang) recording La Patiwareq\'s conversion (1605), within the first half.',
            'note_zh': 'S3-G02-G1e（S140）：武吉斯人领导之波尼湾王国，其君称“达图”（帕炯），都马朗克，约1620年起都巴洛坡，被视为武吉斯诸国中最尊者。' + R1N[1] + '自约1450年起算，即最早可辨之君巴塔拉古鲁（15世纪中叶；见于波尼与瓦约编年史所记与波尼之和约）；旧说之10—14世纪（布拉姆·莫里斯1889年，据《拉加利哥》）不为考古所支持，考古所见卢武之武吉斯聚落约始于1300年（英文维基；考德威尔）。名义起始：1365年（《爪哇史颂》列卢武与班塔恩、乌达为半岛之强国；仅一条记载，R4）。卢武以联姻与结盟于戈瓦之侧保其独立（安达亚）。约止于1906年：荷兰南苏拉威西远征于安迪·坎博在位时使卢武签《简短声明》。望加锡战争后卢武与荷兰东印度公司之关系（1906年前是否有约使之为藩属，R7）无从读得；1824年续订之邦加亚条约将其列为盟邦或封邑之国（哈萨努丁大学一项研究，仅读摘要）；确定性为disputed。名义终止：1954年（自治王国废除；卢武达图之位延续至今）。' + T_A[1] + '望加锡编年纪（lontaraq bilang）记拉帕蒂瓦雷克改宗（1605年），在前半期。'}],
    phases=LUW_PH, src='enwiki;caldwell2019', reason='S3-G02-G1e (S140): S128 C076 tested, Luwu added (R1 b)')

PH = {pid: [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))] for pid in NEW.values()}

# ------------------------------------------------------------------ 5. names
NAMES = [(GOWA, 'alternative', 'Makassar', '望加锡', '', '', 'The usual name of the twin kingdom of Gowa and Tallo (and of its port city) in European and later sources', '戈瓦与塔洛孪生王国（及其港市）在欧洲与后世文献中之通称'),
         (GOWA, 'alternative', 'Gowa-Tallo', '戈瓦—塔洛', '', '', 'Tallo (Talloq), the twin kingdom founded by a branch of the Gowa house, is a part of this polity: "two kings, one people" (rua karaeng se\'re ata); its rulers were Gowa\'s chief ministers in the first half of the 17th century', '塔洛（Talloq）为戈瓦王室旁支所建之孪生王国，属本政权之一部：“二王一民”；17世纪前半其君为戈瓦首相'),
         (BONE, 'alternative', 'Boni', '博尼', '', '', 'Older European spelling', '欧洲旧拼法'),
         (BONE, 'alternative', 'Bone Saoraja', '波尼绍拉加', '', '', 'Bugis name ("Bone of the great palace")', '武吉斯语名'),
         (WAJO, 'alternative', 'Wajoq', '瓦约克', '', '', 'Bugis spelling with the glottal stop (enwiki title)', '带喉塞音之武吉斯拼法（英文维基标题）'),
         (LUWU, 'alternative', 'Wareq', '瓦雷克', '', '', 'Name of the old palace centre and of the kingdom in Bugis texts', '旧王城及王国在武吉斯文献中之名')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. events (§4a)
def _rng(pid):
    sp_ = d.spans(pid)
    return min(int(x['start']) for x in sp_), max(int(x['end']) for x in sp_)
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
        if pid in NEW.values():
            lo, hi = _rng(pid)
            if e < lo or s > hi:
                continue
            if not _ok_mark(pid, mark, s, e):
                mark = ''
        out.append((pid, role, mark))
    if not out:
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
EV = {}
EV['union'] = ev('Union of Gowa and Tallo', '戈瓦与塔洛之联合', 'evt.unification', 1540, 1540, [(GOWA, 'party', '')],
   'Tumapaqrisiq Kallonna and his sons defeated Tunipasuruq of Tallo and his allies Maros and Polombangkeng; oaths sworn at Tallo made it Gowa\'s favoured junior ally ("two kings, one people"), sealed by marriages (late 1530s or early 1540s; enwiki "Early history of Gowa and Talloq"). Named by its content.',
   '图马帕里西克·卡隆纳父子败塔洛之图尼帕苏鲁克及其盟友马罗斯与波隆邦肯；于塔洛立誓，使塔洛为戈瓦所宠之次盟（“二王一民”），以联姻巩固之（1530年代末或1540年代初；英文维基“戈瓦与塔洛早期历史”）。按内容命名。', start_precision='circa', certainty='probable')
EV['timurung'] = ev('Treaty of Timurung', '蒂穆隆条约', 'evt.treaty', 1582, 1582, [(BONE, 'party', ''), (WAJO, 'party', 'phase')],
   'Bone, Wajo and Soppeng swore a pact of mutual defence against Gowa at Timurung, burying stones (LaMumpatue ri Timurung); the Tellumpocco ("Three Peaks") made Bone the elder, Wajo the middle and Soppeng the younger brother, and repulsed Gowa\'s attacks of 1582, 1585 and 1588 (enwiki "Wajoq", "Bone State"; the chronicle\'s reckoning dates it 1582). Named by its content.',
   '波尼、瓦约与索蓬于蒂穆隆埋石立誓，结抗戈瓦之互保同盟；“三峰同盟”以波尼为兄、瓦约居中、索蓬为弟，击退戈瓦1582、1585、1588年之攻（英文维基“瓦约”“波尼”；据编年史推算为1582年）。按内容命名。', src='enwiki;macknight2020', certainty='probable')
EV['islam'] = ev('Conversion of Gowa and Tallo to Islam', '戈瓦与塔洛皈依伊斯兰教', 'evt.conversion', 1605, 1607, [(GOWA, 'party', '')],
   'Karaeng Matoaya of Tallo took the shahada on the eve of Friday 22 September 1605, followed by the young ruler of Gowa (Sultan Alauddin); the chronicle says all the people of Gowa were Muslims two years later (enwiki "Karaeng Matoaya", "Sultanate of Gowa"). Named by its content.',
   '塔洛之卡朗·马托阿亚于1605年9月22日（星期五前夕）诵清真言，戈瓦幼主（阿劳丁苏丹）继之；编年史谓两年后戈瓦之民皆为穆斯林（英文维基“卡朗·马托阿亚”“戈瓦苏丹国”）。按内容命名。', start_month='9', start_day='22', certainty='certain', src='enwiki;andaya1981')
EV['luwu1605'] = ev('Conversion of Luwu to Islam', '卢武皈依伊斯兰教', 'evt.conversion', 1605, 1605, [(LUWU, 'party', 'phase')],
   'On 4 or 5 February 1605 the datu La Patiwareq Daeng Parebbung became the first major ruler of South Sulawesi to accept Islam, taking the title Sultan Muhammad Wali Muzahir al-din, taught by Dato Sulaiman (enwiki "Kingdom of Luwu"; Caldwell). Named by its content.',
   '1605年2月4或5日，达图拉帕蒂瓦雷克·达恩·帕雷本成为南苏拉威西大国君主中首位皈依伊斯兰教者，号苏丹穆罕默德·瓦利·穆扎希尔丁，受教于达托·苏莱曼（英文维基“卢武王国”；考德威尔）。按内容命名。', start_month='2', certainty='probable', src='enwiki;caldwell2019')
EV['wars'] = ev('Islamic wars of Gowa', '戈瓦之伊斯兰战争', 'evt.war', 1608, 1611, [(GOWA, 'party', ''), (WAJO, 'affected', 'phase' if A2 else 'end'), (BONE, 'affected', 'phase' if A2 else 'end')],
   'Called the bunduq kasallannganga: after Bone refused Karaeng Matoaya\'s call to accept Islam, Gowa campaigned throughout South Sulawesi, forcing Sidenreng and Soppeng (1609), Wajo (1610) and Bone (1611) to convert; Gowa kept the defeated rulers on their thrones and the Tellumpocco kept its alliance (enwiki "Karaeng Matoaya", "Wajoq"; Andaya). Named by its content.',
   '称“伊斯兰战争”：波尼拒卡朗·马托阿亚改宗之请后，戈瓦征战南苏拉威西，迫使西登朗与索蓬（1609年）、瓦约（1610年）与波尼（1611年）改宗；戈瓦许战败之君在位，“三峰同盟”得以保留（英文维基“卡朗·马托阿亚”“瓦约”；安达亚）。按内容命名。', src='enwiki;andaya1981', certainty='certain')
EV['sumbawa'] = ev('Makassarese conquest of Sumbawa', '望加锡征服松巴哇', 'evt.invasion', 1618, 1626, [(GOWA, 'party', '')],
   'Gowa attacked Sumbawa in three expeditions (1618, 1619, 1626), partly to secure rice, and installed the Muslim prince La Kai as Sultan Abdul Kahir of Bima (converted 1621); the Sumbawan kingdoms became Gowa\'s dependants (enwiki "Bima Sultanate", "Sultanate of Gowa"). Named by its content.',
   '戈瓦三度远征松巴哇（1618、1619、1626年），部分为取得稻米，立穆斯林王子拉凯为比马苏丹阿卜杜勒·卡希尔（1621年改宗）；松巴哇诸国遂为戈瓦之附庸（英文维基“比马苏丹国”“戈瓦苏丹国”）。按内容命名。', certainty='probable')
EV['passempe'] = ev('Battle of Passempe', '帕森佩战役', 'evt.battle', 1643, 1646, [(GOWA, 'party', ''), (WAJO, 'party', ''), (BONE, 'affected', 'end')],
   'Gowa, aided by Wajo and Soppeng, defeated La Maddaremmeng of Bone at Passempe (8 October 1643), took more than 30,000 prisoners and in November set the Bone noble Tobala over the kingdom; a second battle (18 April – 25 May 1646) crushed La Tenriaji\'s revolt and reduced Bone to "slave" status (enwiki "Battle of Passempe"; Andaya; the chronicle: La Maddaremmeng exiled to Siang, 1646). The enwiki name.',
   '戈瓦得瓦约与索蓬之助，于帕森佩败波尼之拉马达伦蒙（1643年10月8日），俘三万余人，11月任波尼贵族托巴拉治其国；第二次战役（1646年4月18日—5月25日）平拉滕里阿吉之起事，波尼降为“奴”地位（英文维基“帕森佩战役”；安达亚；编年史：拉马达伦蒙1646年流放锡昂）。英文维基名称。', src='enwiki;andaya1981;macknight2020', start_month='10', start_day='8', certainty='certain')
EV['revolt1660'] = ev('Bugis revolt of 1660', '1660年武吉斯起事', 'evt.revolt', 1660, 1660, [(GOWA, 'affected', ''), (WAJO, 'party', '')],
   'Bone men set to dig Gowa\'s defences after the VOC took Panakkukang revolted under Tobala and Arung Palakka (7 August 1660); Wajo refused to join and Gowa\'s and Wajo\'s forces crushed the rising; Tobala was killed and Arung Palakka fled to Buton (25 December 1660) and then to Batavia (enwiki "Wajoq"; Andaya; the chronicle). Named by its content.',
   '荷兰东印度公司夺帕纳库康后被征为戈瓦挖掘防御工事之波尼人在托巴拉与阿隆·帕拉卡率领下起事（1660年8月7日）；瓦约拒不参与，戈瓦与瓦约之军平之；托巴拉被杀，阿隆·帕拉卡逃往布顿（1660年12月25日），继往巴达维亚（英文维基“瓦约”；安达亚；编年史）。按内容命名。', src='enwiki;andaya1981;macknight2020', start_month='8', start_day='7', certainty='certain')
EV['war'] = ev('Makassar War', '望加锡战争', 'evt.war', 1666, 1669, [(GOWA, 'affected', '' if A1 else 'end'), (BONE2, 'party', ''), (WAJO, 'party', ''), (LUWU, 'party', ''), (VOC, 'party', ''), (TER, 'party', '')],
   'The VOC declared war on Gowa (October 1666); Speelman\'s fleet with the Bugis of Arung Palakka and Ternate\'s canoes defeated Gowa, which signed the Treaty of Bongaya (18 November 1667); Hasanuddin renewed the war and the fall of Somba Opu (12 June 1669) ended it; Wajo fought beside Gowa (enwiki "Makassar War", "Sultanate of Gowa"). The enwiki name.',
   '荷兰东印度公司对戈瓦宣战（1666年10月）；斯皮尔曼舰队与阿隆·帕拉卡之武吉斯人及特尔纳特之战船败戈瓦，戈瓦签邦加亚条约（1667年11月18日）；哈桑努丁再度开战，松巴奥普陷落（1669年6月12日）始告终结；瓦约助戈瓦作战（英文维基“望加锡战争”“戈瓦苏丹国”）。英文维基名称。', certainty='certain')
EV['bone1667'] = ev('Restoration of La Maddaremmeng', '拉马达伦蒙复位', 'evt.restoration', 1667, 1667, [(BONE2, 'party', 'start')],
   'When Arung Amali\'s reinforcements in Bone went over to Arung Palakka and the VOC and Gowa\'s leaders surrendered (4 January 1667), La Maddaremmeng was brought back from Siang and reinstalled as ArumPone (7 February 1667); he abdicated in favour of Arung Palakka in 1672 (Macknight, Paeni and Hadrawi 2020). Named by its content.',
   '阿隆·阿马利驻波尼之援军投向阿隆·帕拉卡与荷兰东印度公司、戈瓦诸将投降（1667年1月4日）后，拉马达伦蒙自锡昂迎回，复位为波尼王（1667年2月7日）；1672年让位于阿隆·帕拉卡（麦克奈特、帕埃尼、哈德拉维2020年）。按内容命名。', src='macknight2020', start_month='2', start_day='7', certainty='probable')
EV['bongaya'] = ev('Treaty of Bongaya', '邦加亚条约', 'evt.treaty', 1667, 1667, [(GOWA, 'party', 'end' if A1 else ''), (VOC, 'party', ''), (BONE2, 'party', '')],
   'Signed at Bongaya on 18 November 1667 by Hasanuddin and Speelman: Gowa was reduced to a vassal of the VOC, its dependencies were transferred, all Europeans but the Dutch were excluded from Makassar, the port came under the Company\'s monopoly, Gowa\'s forts but Somba Opu were to be razed and Ujung Pandang (Fort Rotterdam) ceded; Buton and the lands conquered by the allies were freed from Gowa, and Arung Palakka recognised in Bone (enwiki "Treaty of Bongaya"; Andaya). ' + ('The end of Gowa under R7 (S140 D1 a).' if A1 else 'Broken by the renewed war of 1668–1669 (S140 D1 b).'),
   '1667年11月18日哈桑努丁与斯皮尔曼于邦加亚签订：戈瓦降为荷兰东印度公司之藩属，属地移交，望加锡除荷兰人外禁一切欧洲人，港口归公司专营，除松巴奥普外诸堡须拆毁，乌戎潘当（鹿特丹堡）割予公司；布顿及盟军所征之地脱离戈瓦，阿隆·帕拉卡获承认于波尼（英文维基“邦加亚条约”；安达亚）。' + ('依R7戈瓦终于此约（S140 D1 a）。' if A1 else '因1668—1669年再度开战而破裂（S140 D1 b）。'),
   src='enwiki;andaya1981', start_month='11', start_day='18', certainty='certain')
EV['sombaopu'] = ev('Fall of Somba Opu', '松巴奥普陷落', 'evt.siege', 1669, 1669, [(GOWA, 'affected', 'end'), (VOC, 'party', ''), (BONE2, 'party', '')],
   'Reinforced from Batavia, the VOC and its Bugis allies broke into Somba Opu, Gowa\'s strongest fortress, on 12 June 1669, ending the Makassar War; Hasanuddin gave up the throne and died a year later (12 June 1670); Speelman razed the fortress (enwiki "Sultanate of Gowa", "Fort Somba Opu"). Named by its content.',
   '得巴达维亚援军之荷兰东印度公司与其武吉斯盟友于1669年6月12日攻破戈瓦最坚固之松巴奥普堡，望加锡战争告终；哈桑努丁退位，一年后（1670年6月12日）卒；斯皮尔曼拆毁该堡（英文维基“戈瓦苏丹国”“松巴奥普堡”）。按内容命名。', start_month='6', start_day='12', certainty='certain') if not A1 else None
EV['tosora'] = ev('Fall of Tosora', '托索拉陷落', 'evt.siege', 1670, 1670, [(WAJO, 'affected', 'end' if A2 else ''), (BONE2, 'party', ''), (VOC, 'party', '')],
   'Arung Palakka invaded Wajo in mid-1670 after its arung matoa La Tenrilai refused to abide by the Bungaya treaty; the walled capital Tosora fell in December 1670 and La Tenrilai was killed; his successor La Palili signed a treaty restricting Wajo\'s political, trade and military power in addition to the Bungaya treaty, and Bone annexed the Cenrana coast (enwiki "Wajoq"; idwiki "Kerajaan Wajo"). Named by its content.',
   '瓦约之阿隆马托阿拉滕里莱拒守邦加亚条约，阿隆·帕拉卡于1670年中进攻瓦约；有城墙之都城托索拉于1670年12月陷落，拉滕里莱阵亡；继任之拉帕利利签约，于邦加亚条约之外复限制瓦约之政治、贸易与军事，波尼并岑拉纳沿岸（英文维基“瓦约”；印尼文维基“瓦约王国”）。按内容命名。', src='enwiki;idwiki_sulsel', start_month='12', certainty='probable')
EV['wajo1737'] = ev('Liberation of Wajo by La Maddukelleng', '拉马杜克伦解放瓦约', 'evt.restoration', 1736, 1737, [(WAJO, 'party', 'start'), (BONE2, 'affected', '')],
   'La Maddukelleng, back from exile in Borneo, took over Peneki (1736), was chosen arung matoa and defeated Bone with popular support; by the peace of mid-1737 Bone compensated Wajo for its losses since the Makassar War, and Wajo, fully sovereign again, was recognised as leader of the Tellumpocco (enwiki "Wajoq"; idwiki "Kerajaan Wajo"). Named by its content.',
   '自婆罗洲流亡归来之拉马杜克伦接掌佩内基（1736年），被选为阿隆马托阿，得民众支持败波尼；1737年中之和约使波尼赔偿瓦约自望加锡战争以来之损失，瓦约复得完全主权，被承认为“三峰同盟”之首（英文维基“瓦约”；印尼文维基“瓦约王国”）。按内容命名。', src='enwiki;idwiki_sulsel', certainty='probable')
EV['makassar1739'] = ev('Wajorese attack on Makassar', '瓦约进攻望加锡', 'evt.war', 1739, 1741, [(WAJO, 'party', ''), (BONE2, 'party', ''), (VOC, 'party', '')],
   'La Maddukelleng called on the Tellumpocco and Gowa to drive the Dutch from Makassar (1739); the attack failed through his allies\' desertion and Bone joined the Dutch; the VOC, Bone and their allies besieged Tosora early in 1741 but withdrew in March (idwiki "Kerajaan Wajo"). Named by its content.',
   '拉马杜克伦号召“三峰同盟”与戈瓦逐荷兰人出望加锡（1739年）；因盟友背离而败，波尼反助荷兰；1741年初荷兰东印度公司、波尼及其盟友围托索拉，3月撤退（印尼文维基“瓦约王国”）。按内容命名。', src='idwiki_sulsel', certainty='probable')
EV['bonewar1'] = ev('First Bone War', '第一次波尼战争', 'evt.war', 1824, 1825, [(BONE2, 'party', ''), (NL, 'party', '')] if BONE2 else [],
   'When Governor-General van der Capellen came to renew the Bungaya treaty (1824), Bone alone refused; its forces won at Pangkajene, Maros and Tanete, and the Dutch expedition of 1825 was withdrawn for the Java War; Bone signed the renewed treaty only in 1838 (enwiki "First Bone War"; Koolhof and Tol). The enwiki name.',
   '范德卡佩伦总督来续邦加亚条约（1824年），唯波尼拒之；波尼军胜于庞卡杰内、马罗斯与塔内特，1825年荷兰远征军因爪哇战争撤回；波尼至1838年始签续约（英文维基“第一次波尼战争”；库尔霍夫与托尔）。英文维基名称。', src='enwiki;koolhof1993', certainty='certain')
EV['bonewar2'] = ev('Second Bone War', '第二次波尼战争', 'evt.war', 1859, 1860, [(BONE2, 'affected', ''), (NL, 'party', '')] if BONE2 else [],
   'After Queen Besse Kajuara did not come to sign the Bungaya treaty and claimed lordship over other kingdoms, the Dutch landed at Bajoe (February 1859), took Watampone and, after a second expedition under van Swieten (November 1859), received Bone\'s surrender on 20 January 1860 (enwiki "Second Bone War"; Koolhof and Tol). The enwiki name.',
   '女王贝塞·卡朱阿拉不来签邦加亚条约并自居诸国之上，荷兰军登陆巴约埃（1859年2月），取瓦塔姆波内，经范斯维滕之第二次远征（1859年11月），1860年1月20日波尼投降（英文维基“第二次波尼战争”；库尔霍夫与托尔）。英文维基名称。', src='enwiki;koolhof1993', certainty='certain')
EV['bone1860'] = ev('Bone\'s treaty of 1860', '波尼1860年之约', 'evt.treaty', 1860, 1860, [(BONE2, 'party', 'end'), (NL, 'party', '')],
   'Ahmad Idris (Singkerru Rukka), installed by the Dutch after the war, signed on 13 February 1860 a treaty that reduced Bone from a sovereign state allied with the Netherlands to a feudatory (leen) and ceded Sinjai, Kajang and Bulukumba (enwiki "Second Bone War"; Nordin: leenvorstendom). Named by its content.',
   '战后荷兰所立之艾哈迈德·伊德里斯（辛克鲁·鲁卡）于1860年2月13日签约，波尼由与荷兰结盟之主权国降为封臣（leen），并割新賈、卡章与布卢昆巴（英文维基“第二次波尼战争”；诺丁：封邑）。按内容命名。', src='enwiki;nordin2020', start_month='2', start_day='13', certainty='probable') if A3 else None
EV['exp1905'] = ev('South Sulawesi expeditions', '南苏拉威西远征', 'evt.invasion', 1905, 1906, [(WAJO, 'affected', 'end'), (LUWU, 'affected', 'end'), (NL, 'party', '')],
   'The KNIL\'s expeditions of 1905–1906 (the Third Bone War and the Gowa War) forced the states of South Sulawesi to sign the Korte Verklaring (Short Declaration), accepting Dutch sovereignty and giving up their external affairs; the chief targets were Bone, Luwu and Wajo; Wajo and Soppeng signed after the fall of Gowa and Bone (enwiki "South Sulawesi expeditions of 1905"; idwiki "Kerajaan Wajo"). The enwiki name.',
   '荷属东印度军1905—1906年之远征（第三次波尼战争与戈瓦战争）迫使南苏拉威西诸国签《简短声明》，承认荷兰主权、交出对外事务；主要目标为波尼、卢武与瓦约；瓦约与索蓬于戈瓦与波尼陷落后签署（英文维基“1905年南苏拉威西远征”；印尼文维基“瓦约王国”）。英文维基名称。', src='enwiki;idwiki_sulsel', certainty='certain')

# ------------------------------------------------------------------ 7. RULERS (about 95 rows)
for args in [dict(id='title.karaeng_gowa', en='Karaeng Gowa', zh='戈瓦卡朗', gender='n', note_en='Ruler of Gowa (Karaeng Sombayya ri Gowa, "the king who is worshipped in Gowa"); kept untranslated (A.4)', note_zh='戈瓦之君（“受戈瓦崇奉之王”）；不译（A.4）'),
             dict(id='title.tumabicarabutta', en='Tumabicarabutta', zh='图马比卡拉布塔', gender='n', note_en='Chief minister and regent of Gowa, held by the rulers of Tallo in the first half of the 17th century (A.4)', note_zh='戈瓦之首相兼摄政，17世纪前半由塔洛之君担任（A.4）'),
             dict(id='title.arumpone', en='ArumPone', zh='阿伦蓬内', gender='n', note_en='Ruler of Bone (Arung Mangkaue ri Bone, "the king who resides in Bone"); kept untranslated (A.4)', note_zh='波尼之君（“居于波尼之王”）；不译（A.4）'),
             dict(id='title.batara_wajo', en='Batara Wajo', zh='瓦约巴塔拉', gender='n', note_en='The first rulers of Wajo ("sky"), absolute monarchs until 1474 (A.4)', note_zh='瓦约早期之君（“天”），1474年前为专制君主（A.4）'),
             dict(id='title.arung_matoa', en='Arung Matoa', zh='阿隆马托阿', gender='n', note_en='The elected head of Wajo ("senior lord") from 1474, chosen for life by the council of forty (A.4)', note_zh='1474年起瓦约之选举首领（“年长之主”），由四十人会议终身推举（A.4）'),
             dict(id='title.datu_luwu', en='Datu Luwu', zh='卢武达图', gender='n', note_en='Ruler of Luwu (Datu Mappanjunge ri Luwu, "the datu who holds the umbrella"; also Pajung); kept untranslated (A.4)', note_zh='卢武之君（“执伞之达图”，亦称帕炯）；不译（A.4）')]:
    d.add_term('titles', source=W, **args)

def add(pid, en, zh, s='', e='', title='', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    """Add a ruler row inside the polity's spans: clipped to the span it overlaps, skipped when it lies in a gap or after the end."""
    s_i = int(s) if s != '' else None
    e_i = int(e) if e != '' else None
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    ref = s_i if s_i is not None else e_i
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
GL = ('enwiki "Sultanate of Gowa" (list of rulers) and "Early history of Gowa and Talloq"', '英文维基“戈瓦苏丹国”（君主列表）与“戈瓦与塔洛早期历史”')
KG = 'title.karaeng_gowa'
# --- Gowa: the chronicle's rulers from the ninth; the eight earlier karaeng (Tumanurung, Tumassalangga Baraya, I Puang Loe Lembang, Tuniatabanri, Karampang ri Gowa, Tunatangkalopi, Batara Gowa, Tunijalloq ri Passukki) are named here only (v1.16, A.2)
add(GOWA, 'Tumapaqrisiq Kallonna', '图马帕里西克·卡隆纳', 1511, 1546, KG, sp='circa', ep='circa', alt_en='Daeng Matanre Karaeng Manguntungi', alt_zh='达恩·马坦雷·卡朗·曼贡通吉',
    nen=GL[0] + ': c. 1511–1546; son of Batara Gowa, the first karaeng described in detail by the chronicle; the eight earlier karaeng from Tumanurung (mid-14th century) are known only from the genealogy', nzh=GL[1] + '：约1511—1546年；巴塔拉·戈瓦之子，编年史首位详述之卡朗；自图马努隆（14世纪中叶）以来之前八君仅见世系', src='enwiki;andaya1981')
add(GOWA, 'Tunipalangga', '图尼帕朗加', 1546, 1565, KG, sp='circa', alt_en='I Manriwagau Daeng Bonto Karaeng Lakiung', alt_zh='伊·曼里瓦高·达恩·邦托·卡朗·拉基翁',
    nen='c. 1546–1565 (Cummings, via enwiki; Andaya); introduced firearms and brick forts and made Somba Opu the seat of government', nzh='约1546—1565年（卡明斯，据英文维基；安达亚）；引入火器与砖堡，以松巴奥普为政府驻地', src='enwiki;andaya1981')
add(GOWA, 'Tunibatte', '图尼巴特', 1565, 1565, KG, alt_en='I Tajibarani Daeng Marompa Karaeng Data', alt_zh='伊·塔吉巴拉尼·达恩·马隆帕·卡朗·达塔', nen='Reigned only 40 days (1565), killed in the war with Bone', nzh='在位仅四十日（1565年），死于与波尼之战')
add(GOWA, 'Tunijalloq', '图尼贾洛', 1565, 1590, KG, alt_en='I Manggorai Daeng Mammeta', alt_zh='伊·曼戈莱·达恩·马梅塔', nen='Murdered on his way to attack Wajo (1590; Andaya)', nzh='于攻瓦约途中遇弑（1590年；安达亚）', src='enwiki;andaya1981')
add(GOWA, 'Tunipasuluq', '图尼帕苏卢克', 1590, 1593, KG, alt_en='I Tepukaraeng Daeng Parabbung', alt_zh='伊·特普卡朗·达恩·帕拉本', nen='Forced to abdicate (1593); also ruler of Tallo', nzh='被迫退位（1593年）；兼塔洛之君', src='enwiki;andaya1981')
add(GOWA, 'Alauddin', '阿劳丁', 1593, 1639, KG, alt_en='I Mangngarangi Daeng Manrabbia', alt_zh='伊·曼加朗伊·达恩·曼拉比亚', cert='certain',
    nen='Brother of Tunipasuluq, aged seven at his accession with Karaeng Matoaya as regent (Andaya); converted to Islam (1605) as Sultan Alauddin; died 15 June 1639', nzh='图尼帕苏卢克之弟，即位时年七岁，卡朗·马托阿亚为摄政（安达亚）；1605年改宗伊斯兰教，号阿劳丁苏丹；1639年6月15日卒', src='enwiki;andaya1981')
add(GOWA, 'Malikussaid', '马利库赛义德', 1639, 1653, KG, alt_en='I Mannuntungi Daeng Mattola Karaeng Lakiung', alt_zh='伊·曼农通吉·达恩·马托拉·卡朗·拉基翁', cert='certain', nen='Son of Alauddin; died 5 November 1653', nzh='阿劳丁之子；1653年11月5日卒')
add(GOWA, 'Hasanuddin', '哈桑努丁', 1653, 1669, KG, alt_en='I Mallombassi Daeng Mattawang Karaeng Bontomangape', alt_zh='伊·马隆巴西·达恩·马塔旺·卡朗·邦托曼加佩', cert='certain',
    nen='Son of Malikussaid; led Gowa in the Makassar War, signed the Treaty of Bongaya (1667) and abdicated after the fall of Somba Opu (June 1669); died 12 June 1670', nzh='马利库赛义德之子；领导戈瓦进行望加锡战争，签邦加亚条约（1667年），松巴奥普陷落后退位（1669年6月）；1670年6月12日卒', src='enwiki;andaya1981')
TB = 'title.tumabicarabutta'
add(GOWA, 'Karaeng Matoaya', '卡朗·马托阿亚', 1593, 1636, TB, role='head_of_government', alt_en='Sultan Abdullah Awwal al-Islam', alt_zh='苏丹阿卜杜拉·阿瓦尔·伊斯兰', cert='certain',
    nen='Ruler of Tallo; overthrew Tunipasuluq and was regent for the child Alauddin and chief minister of Gowa from 1593 until his death (1636); led the conversion (1605) and the Islamic wars (enwiki; Reid 1981 via enwiki; Andaya)', nzh='塔洛之君；推翻图尼帕苏卢克，1593年起为幼主阿劳丁之摄政及戈瓦首相，至卒（1636年）；主导改宗（1605年）与伊斯兰战争（英文维基；里德1981年，据英文维基；安达亚）', src='enwiki;andaya1981')
add(GOWA, 'Karaeng Pattingalloang', '卡朗·帕廷加洛昂', 1639, 1654, TB, role='head_of_government', alt_en='Sultan Mahmud', alt_zh='苏丹马哈茂德', cert='certain',
    nen='Son of Matoaya, ruler of Tallo (1641–1654) and chief minister from 1639 until his death (1654); kept the port open against the VOC\'s demands', nzh='马托阿亚之子，塔洛之君（1641—1654年），1639年起为首相至卒（1654年）；拒荷兰东印度公司之求以保港口开放', src='enwiki;andaya1981')
add(GOWA, 'Karaeng Karunrung', '卡朗·卡伦隆', 1654, 1664, TB, role='head_of_government', cert='probable',
    nen='Son of Pattingalloang; chief minister from 1654, given authority over Bone (1660), exiled on 26 May 1664; he later returned and was removed from office in 1675 (Andaya)', nzh='帕廷加洛昂之子；1654年起为首相，1660年受命统辖波尼，1664年5月26日被逐；后复归，1675年去职（安达亚）', src='andaya1981')
# --- Bone (the chronicle's dates, reckoned back from 1611; enwiki's list, after Crawfurd and the Watampone chart, in the notes)
AP = 'title.arumpone'
for en, zh, s, e, alt, altz, nen, nzh, sp_, ep_ in [
        ('La Ummasa', '拉乌马萨', 1400, 1410, 'To Mulaiye Panra', '托·穆莱耶·潘拉', 'The chronicle gives no length; 10 years is the editors\' estimate (enwiki 1366–1398, Caldwell c. 1423–1447)', '编年史未记年数，十年为编者之估计（英文维基1366—1398年，考德威尔约1423—1447年）', 'circa', 'circa'),
        ('Kerrampelua', '克兰佩卢阿', 1410, 1482, 'La Saliwu', '拉萨利武', '72 years in the chronicle (enwiki 1398–1470); nephew of La Ummasa', '编年史记72年（英文维基1398—1470年）；拉乌马萨之外甥', 'circa', 'circa'),
        ('Makkalempie', '马卡伦皮耶', 1482, 1502, 'We Benrigau Daeng Marawa', '韦·本里高·达恩·马拉瓦', 'Queen; an estimated 20 years (enwiki 1470–1490)', '女王；估计二十年（英文维基1470—1490年）', 'circa', 'circa'),
        ('Mappajungnge', '马帕炯涅', 1502, 1529, 'La Tenrisukki', '拉滕里苏基', '27 years (enwiki 1490–1517); defeated Luwu\'s Dewaraja at Celluq', '27年（英文维基1490—1517年）；于切卢克败卢武之德瓦拉加', 'circa', 'circa'),
        ('Boteqe', '博特埃', 1529, 1554, 'La Uliyo', '拉乌利约', '25 years before abdicating (enwiki 1517–1542)', '在位25年后退位（英文维基1517—1542年）', 'circa', ''),
        ('Bongkangnge', '邦康涅', 1554, 1584, 'La Tenrirawe', '拉滕里拉韦', '30 years after the Berlin king list (enwiki 1542–1584); concluded the Treaty of Timurung (1582)', '30年，据柏林王表（英文维基1542—1584年）；订蒂穆隆条约（1582年）', '', ''),
        ('La Icca', '拉伊卡', 1584, 1595, '', '', '11 years; murdered on the stairs of his residence (Andaya)', '在位11年；于其宅阶上遇弑（安达亚）', '', ''),
        ('La Pattawe', '拉帕塔韦', 1595, 1602, '', '', '7 years', '在位7年', '', ''),
        ('We Tenrituppu', '韦·滕里图普', 1602, 1611, 'I Dangka', '伊·当卡', 'Queen; 9 years; died at Sidenreng', '女王；在位9年；卒于西登朗', '', ''),
        ('La Tenrirua', '拉滕里鲁阿', 1611, 1611, 'Sultan Adam', '苏丹亚当', 'Reigned three months in 1611: deposed by Bone\'s nobles for urging Islam, sheltered by Gowa (the chronicle; Andaya)', '1611年在位三个月：因力主接受伊斯兰教为波尼贵族所废，受戈瓦庇护（编年史；安达亚）', '', ''),
        ('La Tenripale', '拉滕里帕勒', 1611, 1630, 'Sultan Alauddin', '苏丹阿劳丁', 'Kept on the throne by Gowa after the conquest of 1611 (Andaya); died 13 August 1630 (the Makassar annals, via the chronicle\'s editors; enwiki 1611–1626)', '1611年征服后戈瓦许其在位（安达亚）；1630年8月13日卒（望加锡编年纪，据编者；英文维基1611—1626年）', '', ''),
        ('La Maddaremmeng', '拉马达伦蒙', 1630, 1643, 'Sultan Muhammad Saleh', '苏丹穆罕默德·萨利赫', 'Acceded 1630 (enwiki 1626); defeated at Passempe (October 1643), taken to Makassar (1644) and exiled to Siang (1646)', '1630年即位（英文维基1626年）；于帕森佩战败（1643年10月），被带至望加锡（1644年），流放锡昂（1646年）', '', '')]:
    add(BONE, en, zh, s, e, AP, sp=sp_, ep=ep_, alt_en=alt, alt_zh=altz, nen=CHR[0] + '; ' + nen, nzh=CHR[1] + '；' + nzh, src='macknight2020;enwiki')
BL = ('enwiki "Bone State" (list of ArumPone)', '英文维基“波尼”（波尼王列表）')
for en, zh, s, e, alt, altz, nen, nzh, cert in [
        ('La Maddaremmeng', '拉马达伦蒙', 1667, 1672, 'Sultan Muhammad Saleh', '苏丹穆罕默德·萨利赫', 'Restored on 7 February 1667; abdicated in favour of Arung Palakka in 1672 and died in 1678 (the chronicle)', '1667年2月7日复位；1672年让位于阿隆·帕拉卡，1678年卒（编年史）', 'certain'),
        ('Arung Palakka', '阿隆·帕拉卡', 1672, 1696, 'La Tenritatta; Sultan Saaduddin', '拉滕里塔塔；苏丹萨阿杜丁', 'Leader of the Bugis in the Makassar War, chosen ArumPone in 1672; overlord of South Sulawesi as the VOC\'s ally; died 1696', '望加锡战争中武吉斯人之领袖，1672年被推为波尼王；以荷兰东印度公司盟友之身份为南苏拉威西之宗主；1696年卒', 'certain'),
        ('La Patau', '拉帕陶', 1696, 1714, 'Sultan Idris Azimuddin', '苏丹伊德里斯·阿齐姆丁', 'Nephew of Arung Palakka', '阿隆·帕拉卡之侄', 'probable'),
        ('Batari Toja', '巴塔丽·托加', 1714, 1715, 'Sultanah Zainab Zulkiyahtuddin', '苏丹娜宰娜卜·祖尔基亚图丁', 'Queen, first reign; also ruler of Soppeng and Luwu', '女王，首次在位；兼索蓬与卢武之主', 'probable'),
        ('La Paddasajati', '拉帕达萨贾蒂', 1715, 1718, 'Sultan Sulaiman', '苏丹苏莱曼', '', '', 'probable'),
        ('La Pareppa', '拉帕雷帕', 1718, 1721, 'Sultan Shahabuddin Ismail', '苏丹沙哈布丁·伊斯梅尔', 'Also ruler of Gowa (1709–1712)', '兼戈瓦之君（1709—1712年）', 'probable'),
        ('La Panaongi', '拉帕瑙恩伊', 1721, 1724, 'Sultan Abdullah Mansor', '苏丹阿卜杜拉·曼苏尔', '', '', 'probable'),
        ('Batari Toja', '巴塔丽·托加', 1724, 1738, 'Sultanah Zainab Zulkiyahtuddin', '苏丹娜宰娜卜·祖尔基亚图丁', 'Queen, second reign; Bone defeated by Wajo (1737)', '女王，第二次在位；波尼败于瓦约（1737年）', 'probable'),
        ('Batari Toja', '巴塔丽·托加', 1741, 1749, 'Sultanah Zainab Zulkiyahtuddin', '苏丹娜宰娜卜·祖尔基亚图丁', 'Queen, third reign; the list gives no ruler for 1738–1741', '女王，第三次在位；名录1738—1741年无君', 'probable'),
        ('La Temmassonge', '拉滕马松厄', 1749, 1775, 'Sultan Abdul Razak Jalaluddin', '苏丹阿卜杜勒·拉扎克·贾拉鲁丁', 'Died 5 June 1775', '1775年6月5日卒', 'probable'),
        ('La Tenritappu', '拉滕里塔普', 1775, 1812, 'Sultan Ahmad as-Saleh Syamsuddin', '苏丹艾哈迈德·萨利赫·沙姆苏丁', 'From 5 June 1775', '自1775年6月5日', 'probable'),
        ('La Mappatunru', '拉马帕通鲁', 1812, 1823, 'Sultan Ismail Mokhtajuddin', '苏丹伊斯梅尔·穆赫塔朱丁', 'Fought the British (1814, 1816)', '与英国交战（1814、1816年）', 'probable'),
        ('Maniratu Arung Data', '马尼拉图·阿隆·达塔', 1823, 1835, 'Sultanah Salehah', '苏丹娜萨利哈', 'Queen; refused the renewed Bungaya treaty and fought the First Bone War', '女王；拒续邦加亚条约，进行第一次波尼战争', 'probable'),
        ('La Mappaseling', '拉马帕塞林', 1835, 1845, 'Sultan Adam Najamuddin', '苏丹亚当·纳贾姆丁', 'Signed the renewed Bungaya treaty (1838; Koolhof and Tol)', '签续订之邦加亚条约（1838年；库尔霍夫与托尔）', 'probable'),
        ('La Parenrengi', '拉帕伦伦吉', 1845, 1857, 'Sultan Ahmad Salleh Muhiyuddin', '苏丹艾哈迈德·萨利赫·穆希尤丁', 'Died 16 February 1858 by enwiki "Second Bone War" (the list: 1857)', '据英文维基“第二次波尼战争”卒于1858年2月16日（名录作1857年）', 'probable'),
        ('Besse Kajuara', '贝塞·卡朱阿拉', 1857, 1860, 'Pancaitana Tenriawaru', '潘凯塔纳·滕里阿瓦鲁', 'Queen, widow of La Parenrengi; fled to Soppeng in the second Bone war; Bone surrendered on 20 January 1860 and the Dutch installed Ahmad Idris', '女王，拉帕伦伦吉之遗孀；第二次波尼战争中逃往索蓬；1860年1月20日波尼投降，荷兰立艾哈迈德·伊德里斯', 'probable')]:
    if BONE2:
        add(BONE2, en, zh, s, e, AP, cert=cert, alt_en=alt, alt_zh=altz, nen=BL[0] + (': ' + nen if nen else ''), nzh=BL[1] + ('：' + nzh if nzh else ''), src='enwiki;macknight2020' if s < 1700 else W)
# --- Wajo (idwiki "Daftar pemimpin Wajo", after Abidin 1983, 1985 and Wellen 2014; Caldwell's dates in the notes)
WL = ('idwiki "Daftar pemimpin Wajo" (after Abidin and Wellen)', '印尼文维基“瓦约领袖列表”（据阿比丁与韦伦）')
BW, AM = 'title.batara_wajo', 'title.arung_matoa'
add(WAJO, 'La Tenribali', '拉滕里巴利', 1440, 1454, BW, sp='circa', ep='circa', cert='disputed', nen='The first batara, who made the contract under the bajo tree; Caldwell: 1439–1454, with La Tenritippe', nzh='首位巴塔拉，于巴约树下立约；考德威尔：1439—1454年，与拉滕里蒂佩', src='caldwell2019;idwiki_sulsel')
add(WAJO, 'La Mataesso', '拉马塔埃索', 1454, 1458, BW, sp='circa', ep='circa', cert='disputed', nen='Caldwell: 1454–1458 (Abidin: c. 1455–1480)', nzh='考德威尔：1454—1458年（阿比丁：约1455—1480年）', src='caldwell2019;idwiki_sulsel')
add(WAJO, 'La Pateddungi To Samallangi', '拉帕特东吉·托·萨马朗伊', 1468, 1474, BW, sp='circa', cert='disputed', nen='The third and last batara, deposed by his people (Caldwell: 1468–1473; Abidin: c. 1480–1482)', nzh='第三位亦即末位巴塔拉，为其民所废（考德威尔：1468—1473年；阿比丁：约1480—1482年）', src='caldwell2019;idwiki_sulsel')
for en, zh, s, e, nen, nzh in [
        ('La Palewo To Palippu', '拉帕勒沃·托·帕利普', 1474, 1481, 'The first arung matoa, elected by the council (Caldwell: 1473–1488)', '首位阿隆马托阿，由会议选出（考德威尔：1473—1488年）'),
        ('La Obbi Settiriwareq', '拉奥比·塞蒂里瓦雷克', 1481, 1486, '', ''),
        ('La Tenritumpu To Langi', '拉滕里通普·托·朗伊', 1486, 1491, 'The list gives "1486–1481", read 1486–1491', '名录作“1486—1481年”，读作1486—1491年'),
        ('La Tadampareq Puang ri Maggalatung', '拉塔丹帕雷克·普昂·里·马加拉通', 1491, 1521, 'Enwiki c. 1491–1521; Caldwell 1498–1528, the earliest securely dated reign', '英文维基约1491—1521年；考德威尔1498—1528年，为最早确定之在位期'),
        ('La Tenripakado To Nampe', '拉滕里帕卡多·托·南佩', 1524, 1535, '', ''),
        ('La Temassonge', '拉特马松厄', 1535, 1538, '', ''),
        ('La Warani To Temmagiang', '拉瓦拉尼·托·特马吉昂', 1538, 1547, '', ''),
        ('La Mallageni', '拉马拉格尼', 1547, 1547, '', ''),
        ('La Mappapuli To Appademmeng', '拉马帕普利·托·阿帕德蒙', 1547, 1564, '', ''),
        ('La Pakoko To Pabbele', '拉帕科科·托·帕贝勒', 1564, 1567, '', ''),
        ('La Mungkace To Uddamang', '拉蒙卡切·托·乌达芒', 1567, 1607, 'Signed the Treaty of Timurung (1582)', '签蒂穆隆条约（1582年）'),
        ('La Sangkuru Patau Mulajaji', '拉桑库鲁·帕陶·穆拉加吉', 1607, 1610, 'The first Muslim arung matoa (Sultan Abdul Rahman)', '首位穆斯林阿隆马托阿（苏丹阿卜杜勒·拉赫曼）'),
        ('La Mappepulu To Appamole', '拉马佩普卢·托·阿帕莫勒', 1612, 1616, '', ''),
        ('La Samalewa To Appakiung', '拉萨马勒瓦·托·阿帕基翁', 1616, 1621, 'Deposed by his people for arbitrary acts (enwiki gives 1612–1616)', '因专断为其民所废（英文维基作1612—1616年）'),
        ('La Pakallongi To Alinrungi', '拉帕卡隆伊·托·阿林伦吉', 1621, 1626, 'First term', '首任'),
        ('To Mappassaungnge', '托·马帕骚涅', 1627, 1628, 'Offered to guard Gowa\'s capital while its ruler was on campaign', '曾自请于戈瓦之君出征时守其都城'),
        ('La Pakallongi To Alinrungi', '拉帕卡隆伊·托·阿林伦吉', 1628, 1636, 'Second term', '再任'),
        ('La Tenrilai To Uddamang', '拉滕里莱·托·乌达芒', 1636, 1639, '', ''),
        ('La Sigajang To Bunne', '拉西加章·托·本内', 1639, 1643, '', ''),
        ('La Makkaraka To Patemmui', '拉马卡拉卡·托·帕特穆伊', 1643, 1648, '', ''),
        ('La Temmassonge Puanna Daeli', '拉滕马松厄·普安纳·达埃利', 1648, 1651, '', ''),
        ('La Paramma To Rewo', '拉帕拉马·托·雷沃', 1651, 1658, '', ''),
        ('La Tenrilai To Sengngeng', '拉滕里莱·托·森恩根', 1658, 1670, 'Son-in-law of Hasanuddin; led Wajo in the Makassar War and fell at the siege of Tosora (1670)', '哈桑努丁之婿；领导瓦约参与望加锡战争，阵亡于托索拉之围（1670年）'),
        ('La Maddukelleng', '拉马杜克伦', 1736, 1754, 'Freed Wajo from Bone\'s dominance and tried to drive the Dutch from Makassar; resigned 1754', '使瓦约脱离波尼控制，并图逐荷兰人出望加锡；1754年辞位'),
        ('La Maddanaca', '拉马达纳查', 1754, 1755, 'Resigned after a year', '一年后辞位'),
        ('La Passaung Puanna La Omo', '拉帕骚·普安纳·拉奥莫', 1758, 1761, '', ''),
        ('La Mappajung Puanna Salowo', '拉马帕炯·普安纳·萨洛沃', 1761, 1767, '', ''),
        ('La Malliungeng To Alleong', '拉马柳恩恩·托·阿列昂', 1767, 1770, 'Resigned (1770); the council could not agree on a successor for many years', '辞位（1770年）；会议多年未能推定继任者'),
        ('La Mallalengeng', '拉马拉伦恩', 1795, 1817, '', ''),
        ('La Manang To Appamadeng', '拉马南·托·阿帕马登', 1821, 1825, '', ''),
        ('La Paddengngeng Puanna Pallaguna', '拉帕登恩·普安纳·帕拉古纳', 1839, 1845, '', ''),
        ('La Pawellangi Pajumperoe', '拉帕韦朗伊·帕炯佩罗埃', 1854, 1859, '', ''),
        ('La Cincing Akil Ali Karaeng Mangeppe', '拉辛钦·阿基尔·阿里·卡朗·曼格佩', 1859, 1885, '', ''),
        ('La Koro Arung Padali', '拉科罗·阿隆·帕达利', 1885, 1891, '', ''),
        ('La Passamula', '拉帕萨穆拉', 1892, 1897, '', ''),
        ('La Ishak Manggabarani', '拉伊萨克·曼加巴拉尼', 1900, 1916, 'Signed the Korte Verklaring (Short Declaration)', '签《简短声明》')]:
    add(WAJO, en, zh, s, e, AM, nen=WL[0] + ('; ' + nen if nen else ''), nzh=WL[1] + ('；' + nzh if nzh else ''), src='idwiki_sulsel')
# --- Luwu (enwiki "Kingdom of Luwu", list of rulers; Caldwell for the 15th and 16th centuries)
LL_ = ('enwiki "Kingdom of Luwu" (list of rulers)', '英文维基“卢武王国”（君主列表）')
DL = 'title.datu_luwu'
add(LUWU, 'Bataraguru', '巴塔拉古鲁', 1450, '', DL, sp='circa', ep='unknown', cert='disputed', nen='The earliest identifiable ruler (mid-15th century), named in a peace treaty in which Bone became Luwu\'s client (Caldwell: 15th century); To Sangkawana and La Busatana (15th century) are undated and named here only (A.2)', nzh='最早可辨之君（15世纪中叶），见于使波尼为卢武附庸之和约（考德威尔：15世纪）；托·桑卡瓦纳与拉布萨塔纳（15世纪）无年代，仅于此提及（A.2）', src='enwiki;caldwell2019')
add(LUWU, 'Dewaraja', '德瓦拉加', 1493, 1528, DL, sp='circa', ep='circa', cert='disputed', alt_en='To Sangerreng; Datu Kellali', alt_zh='托·桑格伦；达图·克拉利', nen=LL_[0] + ': late 15th century – c. 1528 (c. 1493–c. 1526 in the text); the least questionable of the pre-Islamic rulers (Caldwell); defeated by Bone at Celluq. Datu ri Saolebbi, Sangkaria and Maningo ri Bajo (16th century) are undated (A.2)', nzh=LL_[1] + '：15世纪末—约1528年（正文作约1493—约1526年）；伊斯兰化前诸君中最可靠者（考德威尔）；于切卢克败于波尼。达图·里·绍勒比、桑卡里亚与马宁戈·里·巴约（16世纪）无年代（A.2）', src='enwiki;caldwell2019')
for en, zh, s, e, alt, altz, nen, nzh, sp_, ep_, cert in [
        ('La Patiwareq', '拉帕蒂瓦雷克', 1595, 1615, 'Daeng Parebbung; Sultan Muhammad', '达恩·帕雷本；苏丹穆罕默德', 'Converted to Islam (February 1605); buried at Malangke', '皈依伊斯兰教（1605年2月）；葬于马朗克', 'circa', 'circa', 'probable'),
        ('Patipasaung', '帕蒂帕骚', 1615, 1637, 'Sultan Abdullah', '苏丹阿卜杜拉', '', '', 'circa', '', 'probable'),
        ('La Basso', '拉巴索', 1637, 1663, 'Sultan Ahmad Nazaruddin', '苏丹艾哈迈德·纳扎鲁丁', 'Died in Gowa (Matinroe ri Gowa)', '卒于戈瓦', '', '', 'probable'),
        ('Settiaraja', '塞蒂亚拉加', 1663, 1704, 'Daeng Massuro', '达恩·马苏罗', 'Deposed and reinstated in 1676 (Andaya); went to help Gowa against the VOC', '1676年被废而复位（安达亚）；曾往助戈瓦抗荷兰东印度公司', '', '', 'probable'),
        ('La Onro Topalaguna', '拉翁罗·托帕拉古纳', 1704, 1715, '', '', 'The list gives 1704–1715 and Batari Tungke from 1706', '名录作1704—1715年，巴塔丽·通克自1706年', '', '', 'disputed'),
        ('Batari Tungke', '巴塔丽·通克', 1706, 1715, 'Sultanah Fatimah', '苏丹娜法蒂玛', 'The second female ruler; overlaps La Onro in the list', '第二位女君；名录中与拉翁罗重叠', '', '', 'disputed'),
        ('Batari Toja', '巴塔丽·托加', 1715, 1748, 'Sultanah Zaenab', '苏丹娜宰娜卜', 'Also ruler of Bone and Soppeng', '兼波尼与索蓬之主', '', '', 'probable'),
        ('We Tenrileleang', '韦·滕里莱莱昂', 1748, 1760, '', '', 'First reign; also ruler of Tanete', '首次在位；兼塔内特之主', '', '', 'probable'),
        ('Tosibengngareng', '托西本恩加伦', 1760, 1765, 'La Kaseng', '拉卡森', '', '', '', '', 'probable'),
        ('We Tenrileleang', '韦·滕里莱莱昂', 1765, 1778, '', '', 'Second reign', '第二次在位', '', '', 'probable'),
        ('La Tenripeppang', '拉滕里佩庞', 1778, 1810, 'Daeng Paliq', '达恩·帕利克', '', '', '', '', 'probable'),
        ('We Tenri Awaru', '韦·滕里·阿瓦鲁', 1810, 1825, 'Sultanah Hawa', '苏丹娜哈瓦', 'Also ruler of Soppeng', '兼索蓬之主', '', '', 'probable'),
        ('La Oddang Pero', '拉奥当·佩罗', 1825, 1854, '', '', '', '', '', '', 'probable'),
        ('Patipatau', '帕蒂帕陶', 1854, 1880, 'Sultan Abdul Karim Toapanyompa', '苏丹阿卜杜勒·卡里姆', '', '', '', '', 'probable'),
        ('We Addi Luwu', '韦·阿迪·卢武', 1880, 1883, '', '', '', '', '', '', 'probable'),
        ('Iskandar Opu Daeng Paliq', '伊斯坎达尔·奥普·达恩·帕利克', 1883, 1901, '', '', '', '', '', '', 'probable'),
        ('Andi Kambo', '安迪·坎博', 1901, 1935, 'Sultanah Zaenab', '苏丹娜宰娜卜', 'The Dutch first came to Luwu in her reign', '荷兰人于其在位时首至卢武', '', '', 'probable')]:
    add(LUWU, en, zh, s, e, DL, sp=sp_, ep=ep_, cert=cert, alt_en=alt, alt_zh=altz, nen=LL_[0] + (': ' + nen if nen else ''), nzh=LL_[1] + ('：' + nzh if nzh else ''))

# ------------------------------------------------------------------ 8. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.kale_gowa', 'Kale Gowa (Tamalate)', '卡勒戈瓦（塔马拉特）', 'Gowa Regency, South Sulawesi', '南苏拉威西戈瓦县', 'IDN', '', 'The inland royal centre of Gowa before Somba Opu. Point entered by hand (approximate)', '松巴奥普以前戈瓦之内陆王城。坐标手工录入（约略）', '-5.195', '119.459')
term('place.somba_opu', 'Somba Opu', '松巴奥普', 'Makassar, South Sulawesi', '南苏拉威西望加锡', 'IDN', 'Fort Somba Opu', 'The walled royal citadel of Gowa at the port of Makassar, seat of government from Tunipalangga until 1669', '戈瓦于望加锡港之王城堡垒，自图尼帕朗加至1669年为政府驻地')
term('place.watampone', 'Watampone', '瓦塔姆波内', 'Watampone, Bone Regency', '波尼县瓦塔姆波内', 'IDN', 'Watampone', 'The royal seat of Bone', '波尼之王都')
term('place.tosora', 'Tosora', '托索拉', 'Tosora, Majauleng, Wajo Regency', '瓦约县马糟伦区托索拉', 'IDN', '', 'The walled capital of Wajo. Point entered by hand (approximate; no enwiki article)', '瓦约有城墙之都城。坐标手工录入（约略；无英文维基条目）', '-4.04', '120.14')
term('place.malangke', 'Malangke (Wareq)', '马朗克（瓦雷克）', 'Malangke, North Luwu', '北卢武县马朗克', 'IDN', '', 'The palace centre of Luwu until c. 1620, where iron from Lake Matano was smelted. Point entered by hand (approximate)', '约1620年以前卢武之王城，马塔诺湖之铁于此冶炼。坐标手工录入（约略）', '-2.86', '120.4')
term('place.palopo', 'Palopo', '巴洛坡', 'Palopo, South Sulawesi', '南苏拉威西巴洛坡', 'IDN', 'Palopo', 'The capital of Luwu from c. 1620', '约1620年起卢武之都城')
d.add_term('ethnic_groups', id='eth.makassar', en='Makassar', zh='望加锡人', parent='eth.austronesian', level='people', source=W,
           note_en='The Makassar-speaking people of the south-western peninsula of Sulawesi (enwiki "Makassar people")', note_zh='苏拉威西西南半岛操望加锡语之民族（英文维基“望加锡人”）')
d.add_term('languages', id='lang.makasar', en='Makassarese', zh='望加锡语', parent='lang.austronesian', level='language', iso639_3='mak', glottocode='maka1311', source=W,
           note_en='South Sulawesi language of Gowa and Tallo, written in the Lontara script', note_zh='戈瓦与塔洛之南苏拉威西语言，以龙塔拉文书写')
d.add_term('languages', id='lang.buginese', en='Buginese', zh='武吉斯语', parent='lang.austronesian', level='language', iso639_3='bug', glottocode='bugi1244', source=W,
           note_en='South Sulawesi language of Bone, Wajo, Soppeng and Luwu, written in the Lontara script', note_zh='波尼、瓦约、索蓬与卢武之南苏拉威西语言，以龙塔拉文书写')
d.add_term('religions', id='rel.south_sulawesi_traditional', en='South Sulawesi traditional religion', zh='南苏拉威西传统宗教', parent='rel.austronesian_pacific', level='tradition', source=W,
           note_en='The pre-Islamic religion of the Bugis and Makassar courts (attoriolong): the cult of the heavenly-descended tomanurung and of the royal regalia, with bissu priests', note_zh='武吉斯与望加锡宫廷之伊斯兰化前宗教（attoriolong）：崇奉天降之“图马努隆”与王室神器，有“比苏”祭司')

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
TRAD = ('The religion of the court before Islam: the cult of the tomanurung and the regalia, with bissu priests', '伊斯兰化前宫廷之宗教：崇奉“图马努隆”与神器，有“比苏”祭司')
ISL = ('Sunni Islam of the Shafi\'i school from the conversion of the court; the bissu and much older custom (adat) remained', '宫廷改宗起为沙斐仪派逊尼伊斯兰教；“比苏”及许多旧习俗（adat）仍存')
# Gowa
s_, e_ = span_of(GOWA)
att(GOWA, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A karaeng chosen from the royal house with the Bate Salapang (nine banner chiefs), a chief minister (tumabicarabutta, the ruler of Tallo in the 17th century), harbourmaster (sabannaraq) and ministers (tumailalang); vassal rulers bound by oaths and tribute', '自王室中推立之卡朗与“九旗”首领共治，有首相（17世纪由塔洛之君担任）、港务长与大臣；藩属之君以誓约与贡赋相系', 'probable')
att(GOWA, 'capital', 'place.kale_gowa', 'seat', s_, 1546, 'true', 'The inland royal centre of Kale Gowa until Tunipalangga made Somba Opu the seat of government', '图尼帕朗加以松巴奥普为政府驻地以前之内陆王城卡勒戈瓦', 'probable', ep='circa')
att(GOWA, 'capital', 'place.somba_opu', 'seat', 1546, e_, 'false', 'Somba Opu at the port of Makassar (Garassiq), the brick-walled citadel', '望加锡港（加拉西克）之砖墙王城松巴奥普', 'probable', sp='circa')
att(GOWA, 'ethnic_group', 'eth.makassar', 'ruling', s_, e_, 'true')
att(GOWA, 'language', 'lang.makasar', 'official', s_, e_, 'true', 'Makassarese, the language of the chronicles and annals in the Lontara script', '望加锡语，编年史与编年纪所用之语言，以龙塔拉文书写', 'probable')
att(GOWA, 'language', 'lang.malay', 'official', 1561, e_, 'false', 'Malay, the language of trade and of the Malay community granted rights in 1561', '马来语，贸易用语及1561年获特许之马来社群之语言', 'probable')
att(GOWA, 'language', 'lang.arabic', 'liturgical', 1605, e_, 'false')
att(GOWA, 'religion', 'rel.south_sulawesi_traditional', 'official', s_, 1605, 'true', *TRAD, 'probable')
att(GOWA, 'religion', 'rel.sunni_islam', 'official', 1605, e_, 'false', *ISL, 'certain', src='enwiki;andaya1981')
# Bone
s_, e_ = span_of(BONE)
att(BONE, 'government_type', 'gov.mon', '', s_, e_, 'true', 'An ArumPone of the heavenly-descended house with the council of seven (ade\' pitu) and the chief minister (tomarilaleng); the ruler could be deposed (La Icca, La Tenrirua)', '天降王室之阿伦蓬内与“七议”会议及首相共治；君主可被废黜（拉伊卡、拉滕里鲁阿）', 'probable')
att(BONE, 'capital', 'place.watampone', 'seat', s_, e_, 'true', 'Watampone (Bone); Arung Palakka also held court at Bontoala near Makassar', '瓦塔姆波内；阿隆·帕拉卡亦于望加锡附近之邦托阿拉设廷', 'probable')
att(BONE, 'ethnic_group', 'eth.bugis', 'ruling', s_, e_, 'true')
att(BONE, 'language', 'lang.buginese', 'official', s_, e_, 'true', 'Buginese, the language of the chronicle in the Lontara script', '武吉斯语，编年史所用之语言，以龙塔拉文书写', 'probable')
att(BONE, 'language', 'lang.arabic', 'liturgical', 1611, e_, 'false')
att(BONE, 'religion', 'rel.south_sulawesi_traditional', 'official', s_, 1611, 'true', *TRAD, 'probable')
att(BONE, 'religion', 'rel.sunni_islam', 'official', 1611, e_, 'false', 'Sunni Islam, accepted under compulsion from Gowa (1611); La Maddaremmeng\'s stricter Islam (freeing of slaves) provoked the crisis of 1643', '逊尼伊斯兰教，1611年迫于戈瓦而接受；拉马达伦蒙推行更严格之伊斯兰教（释放奴隶），引发1643年之危机', 'certain', src='macknight2020;enwiki')
if BONE2 and BONE2 != BONE:
    s_, e_ = span_of(BONE2)
    att(BONE2, 'government_type', 'gov.mon', '', s_, e_, 'true', 'An ArumPone of the house of Bone with the council of seven (ade\' pitu); overlord of South Sulawesi as the VOC\'s ally', '波尼王室之阿伦蓬内与“七议”会议共治；以荷兰东印度公司盟友之身份为南苏拉威西之宗主', 'probable')
    att(BONE2, 'capital', 'place.watampone', 'seat', s_, e_, 'true', 'Watampone (Bone); Arung Palakka also held court at Bontoala near Makassar', '瓦塔姆波内；阿隆·帕拉卡亦于望加锡附近之邦托阿拉设廷', 'probable')
    att(BONE2, 'ethnic_group', 'eth.bugis', 'ruling', s_, e_, 'true')
    att(BONE2, 'language', 'lang.buginese', 'official', s_, e_, 'true')
    att(BONE2, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
    att(BONE2, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true')
# Wajo
s_, e_ = span_of(WAJO)
att(WAJO, 'government_type', 'gov.mon.absolute', '', s_, 1474, 'true', 'The batara, absolute monarchs until the third was deposed', '巴塔拉为专制君主，至第三位被废', 'probable')
att(WAJO, 'government_type', 'gov.mon.elective', '', 1474, e_, 'false', 'The arung matoa, elected for life from the nobility by the council of forty (arung patampulu), governed with the six leaders of the three districts (Petta Wajo); three commoner punggawa could veto an election', '阿隆马托阿由四十人会议自贵族中终身推选，与三区六首领（瓦约诸主）共治；三位平民“蓬加瓦”可否决选举', 'probable')
att(WAJO, 'capital', 'place.tosora', 'seat', s_, e_, 'true', 'Tosora, the walled capital', '有城墙之都城托索拉', 'probable')
att(WAJO, 'ethnic_group', 'eth.bugis', 'ruling', s_, e_, 'true')
att(WAJO, 'language', 'lang.buginese', 'official', s_, e_, 'true')
att(WAJO, 'language', 'lang.arabic', 'liturgical', 1610, e_, 'false')
att(WAJO, 'religion', 'rel.south_sulawesi_traditional', 'official', s_, 1610, 'true', *TRAD, 'probable')
att(WAJO, 'religion', 'rel.sunni_islam', 'official', 1610, e_, 'false', 'Sunni Islam from the conversion forced by Gowa (1610)', '1610年迫于戈瓦改宗起为逊尼伊斯兰教', 'certain', src='enwiki;andaya1981')
# Luwu
s_, e_ = span_of(LUWU)
att(LUWU, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A datu of the senior Bugis lineage over a coalition of peoples of the Gulf of Bone (Bugis on the coast, Pamona, Padoe, Wotu and other peoples inland), held together by trade and the datu\'s peace', '武吉斯最尊世系之达图统领波尼湾诸民族之联盟（沿海之武吉斯人，内陆之帕莫纳、帕多埃、沃图等），以贸易与达图之和平维系', 'probable')
att(LUWU, 'capital', 'place.malangke', 'seat', s_, 1620, 'true', 'Malangke (Wareq) on the central coastal plain, abandoned after a civil war', '中部沿海平原之马朗克（瓦雷克），内战后废弃', 'probable', ep='circa')
att(LUWU, 'capital', 'place.palopo', 'seat', 1620, e_, 'false', '', '', 'probable', sp='circa')
att(LUWU, 'ethnic_group', 'eth.bugis', 'ruling', s_, e_, 'true', 'The Bugis-speaking court and coastal settlers; most subjects spoke other Sulawesi languages', '操武吉斯语之宫廷与沿海移民；臣民多操其他苏拉威西语言', 'probable')
att(LUWU, 'language', 'lang.buginese', 'official', s_, e_, 'true')
att(LUWU, 'language', 'lang.arabic', 'liturgical', 1605, e_, 'false')
att(LUWU, 'religion', 'rel.south_sulawesi_traditional', 'official', s_, 1605, 'true', *TRAD, 'probable')
att(LUWU, 'religion', 'rel.sunni_islam', 'official', 1605, e_, 'false', 'Sunni Islam from La Patiwareq\'s conversion (February 1605), the first among the major South Sulawesi courts', '自拉帕蒂瓦雷克改宗（1605年2月）起为逊尼伊斯兰教，南苏拉威西大国中之首', 'probable')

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
POP = ('Population: estimate; the densely farmed lowlands of South Sulawesi held hundreds of thousands of people in the 17th century (Makassar city about 100,000 at its height, Reid via ANU Press), far below the 3 M threshold (D).', '人口：估计值；17世纪南苏拉威西精耕之低地有数十万人（望加锡城极盛时约十万，里德，据澳国立大学出版社），远低于300万门槛（D）。')
GOWM = {1511: (6, 0.2, 'Area: estimate; Gowa with Garassiq, Tallo and the Makassar lands made vassal or annexed in the south-west (about 6 thousand km²); Cliopatria\'s Sultanate of Gowa (1512–1669) is a core of 2.6 thousand km².', '面积：估计值；戈瓦及加拉西克、塔洛与西南所并之望加锡诸地（约6千平方公里）；Cliopatria之戈瓦苏丹国（1512—1669年）为2.6千平方公里之核心。'),
        1546: (12, 0.32, 'Area: estimate; with the Makassar coast from Maros to Bulukumba and Selayar governed by Gowa; the conquered Bugis kingdoms are vassals.', '面积：估计值；加由戈瓦直辖之马罗斯至布卢昆巴之望加锡沿岸及塞拉亚；所征之武吉斯诸国为藩属。'),
        1593: (14, 0.42, 'Area: estimate; the governed Makassar lands; Bone, Wajo, Soppeng, Sumbawa and the overseas dependencies are vassals.', '面积：估计值；直辖之望加锡诸地；波尼、瓦约、索蓬、松巴哇及海外属地为藩属。'),
        1639: (15, 0.46, 'Area: estimate; as before, with Bone reduced under Gowa\'s regent from 1643 (a dependency, counted from then).', '面积：估计值；同前，1643年起波尼由戈瓦所任摄政治理（属地，自此计入）。'),
        1653: (16, 0.44, 'Area: estimate; with Bone governed through Gowa\'s regent until 1667.', '面积：估计值；含至1667年由戈瓦摄政治理之波尼。')}
for sid, s, e in ph_rows(GOWA):
    a, p, en, zh = GOWM[s]
    M(sid, a, s + 10, 'estimate', 'enwiki;cliopatria', 'disputed', p, s + 10, 'estimate', 'enwiki', 'disputed', en + ' ' + VAS[0] + ' ' + POP[0], zh + VAS[1] + POP[1])
BONM = {1400: (1.2, 0.05, 'Area: estimate; a handful of settlements round Watampone growing to a third of the present regency.'),
        1482: (1.8, 0.08, 'Area: estimate; with the gains north towards the Cenrana.'),
        1554: (2.3, 0.11, 'Area: estimate; Cliopatria\'s Sultanate of Bone (1512–1669) is 2.2 thousand km².'),
        1611: (2.4, 0.12, 'Area: estimate, as before; Cliopatria 2.2 thousand km².'),
        1667: (3.5, 0.18, 'Area: estimate; Bone with the Cenrana coast taken from Wajo (1670) and the southern lands (Sinjai, Kajang, Bulukumba); the kingdoms under Bone\'s hegemony are not counted; Cliopatria (1670–1858) 2.0 thousand km².'),
        1696: (3.4, 0.19, 'Area: estimate, as before.'),
        1749: (3.6, 0.21, 'Area: estimate, as before.'),
        1812: (3.3, 0.22, 'Area: estimate; Bone\'s own lands before the cession of Sinjai, Kajang and Bulukumba (1860); 2,600 km² after it (Britannica 1911 via enwiki).')}
BONZ = {1400: '面积：估计值；瓦塔姆波内周围数聚落，渐增至今县三分之一。', 1482: '面积：估计值；加北向岑拉纳之所得。', 1554: '面积：估计值；Cliopatria之波尼苏丹国（1512—1669年）为2.2千平方公里。',
        1611: '面积：估计值，同前；Cliopatria为2.2千平方公里。', 1667: '面积：估计值；波尼及取自瓦约之岑拉纳沿岸（1670年）与南部诸地（新賈、卡章、布卢昆巴）；受波尼霸权之诸国不计；Cliopatria（1670—1858年）为2.0千平方公里。',
        1696: '面积：估计值，同前。', 1749: '面积：估计值，同前。', 1812: '面积：估计值；割让新賈、卡章与布卢昆巴（1860年）前波尼之自有领土；割让后2,600平方公里（据英文维基所引1911年大英百科）。'}
for sid, s, e in ph_rows(BONE) + (ph_rows(BONE2) if BONE2 and BONE2 != BONE else []):
    a, p, en = BONM[s]
    M(sid, a, s + 10, 'estimate', 'cliopatria;enwiki', 'disputed', p, s + 10, 'estimate', 'enwiki', 'disputed', en + ' ' + VAS[0] + ' ' + POP[0], BONZ[s] + VAS[1] + POP[1])
WAJM = {1440: (1.2, 0.04), 1474: (2, 0.07), 1582: (2.6, 0.1), 1610: (2.8, 0.12), 1737: (2.7, 0.13), 1795: (2.5, 0.14)}
for sid, s, e in ph_rows(WAJO):
    a, p = WAJM[s]
    M(sid, a, s + 10, 'estimate', 'enwiki', 'disputed', p, s + 10, 'estimate', 'enwiki', 'disputed',
      'Area: estimate; the three districts of Wajo round Tosora and the central lakes, with the lands taken from Sidenreng and Cina (the present regency is 2.5 thousand km²); member communities (wanua) are counted, vassal states are not. ' + VAS[0] + ' Not in Cliopatria. ' + POP[0],
      '面积：估计值；托索拉及中部湖区之瓦约三区，加取自西登朗与钦纳之地（今县2.5千平方公里）；成员村社（wanua）计入，藩属之国不计。' + VAS[1] + 'Cliopatria无此实体。' + POP[1])
LUWM = {1450: (14, 0.05), 1493: (15, 0.06), 1605: (13, 0.07), 1663: (12, 0.075), 1778: (12.5, 0.08)}
for sid, s, e in ph_rows(LUWU):
    a, p = LUWM[s]
    M(sid, a, s + 10, 'estimate', 'enwiki', 'disputed', p, s + 10, 'estimate', 'enwiki', 'disputed',
      'Area: estimate; the thinly peopled lands of the Gulf of Bone from Larompong to Malili and the iron country of Lake Matano (the four present regencies of Luwu Raya total about 17 thousand km², partly beyond the datu\'s reach); claims on the south-east peninsula are not counted. Not in Cliopatria. Population: estimate; a coalition of small coastal and upland communities (Brooke, 1830s: Palopo about 300 houses), far below the 3 M threshold (D).',
      '面积：估计值；自拉龙蓬至马利利之波尼湾人口稀少之地及马塔诺湖铁矿区（今大卢武四县共约1.7万平方公里，部分非达图所能及）；对东南半岛之宣称不计。Cliopatria无此实体。人口：估计值；沿海与山地小社群之联盟（布鲁克1830年代：巴洛坡约三百户），远低于300万门槛（D）。')

# ------------------------------------------------------------------ 10. relations
def rel(a, b, t, **kw):
    if a and b and any(int(x['start']) <= kw.get('start', 0) <= int(x['end']) for x in d.spans(a)):
        d.add_relation(a, b, t, **kw)
if A2:
    rel(BONE, GOWA, 'vassal_of', start=1611, end=1643, certainty='disputed', source='andaya1981;macknight2020', note_en='Conquered in Gowa\'s Islamic war and kept under its own ruler La Tenripale as Gowa\'s vassal (Andaya: "magnanimous terms"); the Tellumpocco left overseas enemies to Gowa (1624) but kept its alliance and its wars among the Bugis (S140 D2 a)', note_zh='于戈瓦伊斯兰战争中被征服，以其君拉滕里帕勒为戈瓦之藩属（安达亚：“宽厚之条件”）；“三峰同盟”将海外之敌委于戈瓦（1624年），然仍保同盟及武吉斯诸国间之战事（S140 D2 a）')
    rel(WAJO, GOWA, 'vassal_of', start=1610, end=1670, certainty='disputed', source='andaya1981;enwiki', note_en='Converted by Gowa (1610) and thereafter its loyal subordinate ally ("a slave of the Karaeng" in La Tenrilai\'s words, an ally by its service in Andaya), with its own elected arung matoa and army (S140 D2 a)', note_zh='为戈瓦所化（1610年），此后为其忠实次盟（拉滕里莱自谓“卡朗之奴”，安达亚谓其以效力得盟友地位），仍自选阿隆马托阿并有军队（S140 D2 a）')

# ------------------------------------------------------------------ 11. exclusions (§2a)
X = {}
X['soppeng'] = d.add_exclusion(name_en='Soppeng', name_zh='索蓬', start=1550, end=1906, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', related_polity_id=BONE, source='enwiki;caldwell2019;idwiki_sulsel',
    reason_en='S3-G02-G1e (S140), S128 C077: the Bugis kingdom of Soppeng (formed by La Mataesso in the mid-16th century from West and East Soppeng, Caldwell), the younger brother of the Tellumpocco (1582), converted by Gowa (1609), Arung Palakka\'s ally in the Makassar War and the VOC\'s ally afterwards, often in personal union with Bone and Luwu in the 18th century; signed the Short Declaration with Wajo (c. 1906). Its rulers after 1600 and its standing under Bone\'s hegemony (1670–1696) could not be read (no enwiki article; idwiki "Kesultanan Soppeng" not read in full): deferred to the region close.',
    reason_zh='S3-G02-G1e（S140），S128 C077：武吉斯王国索蓬（16世纪中叶由拉马塔埃索合东西索蓬而成，考德威尔），“三峰同盟”之幼弟（1582年），为戈瓦所化（1609年），望加锡战争中为阿隆·帕拉卡之盟友，其后为荷兰东印度公司之盟友，18世纪常与波尼、卢武共主；与瓦约同签《简短声明》（约1906年）。1600年后之君主及其在波尼霸权下（1670—1696年）之地位无从读得（无英文维基条目；印尼文维基“索蓬苏丹国”未通读）：暂缓至区域收尾。')
X['ajatappareng'] = d.add_exclusion(name_en='Sidenreng and the Ajatappareng', name_zh='西登朗与阿贾塔帕伦', start=1500, end=1906, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', related_polity_id=GOWA, source='enwiki;andaya1981',
    reason_en='S3-G02-G1e (S140), S128 C077: Sidenreng, Sawitto, Suppa, Rappang and Alitta, the Bugis confederation "west of the lake" (Ajatappareng), conquered by Gowa under Tunipalangga (c. 1550s), Sidenreng converted in 1609; whether the confederation had standing common institutions (I5 confederation test) or each member passes V1–V3 could not be read: deferred to the region close.',
    reason_zh='S3-G02-G1e（S140），S128 C077：西登朗、萨维托、苏帕、拉庞与阿利塔，即“湖西”之武吉斯联盟（阿贾塔帕伦），图尼帕朗加时为戈瓦所征服（约1550年代），西登朗1609年改宗；其是否有常设共同机构（I5联盟检验）或各成员是否合于V1–V3无从读得：暂缓至区域收尾。')
X['tanete'] = d.add_exclusion(name_en='Tanete (Agangnionjo)', name_zh='塔内特（阿岗尼翁乔）', start=1600, end=1906, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', related_polity_id=GOWA, source='enwiki;macknight2020',
    reason_en='S3-G02-G1e (S140), S128 C077: the small Bugis-Makassar kingdom on the west coast between Gowa and the Ajatappareng, a Gowa dependency in the 17th century and a Dutch ally in the 19th (its ruler We Tenrileleang also ruled Luwu); its chronicle is a late 19th-century work (Niemann 1883) and no independent source could be read: deferred to the region close.',
    reason_zh='S3-G02-G1e（S140），S128 C077：戈瓦与阿贾塔帕伦之间西海岸之武吉斯—望加锡小国，17世纪为戈瓦之附庸，19世纪为荷兰盟友（其君韦·滕里莱莱昂兼治卢武）；其编年史成于19世纪末（尼曼1883年），未能读到独立资料：暂缓至区域收尾。')
X['mandar'] = d.add_exclusion(name_en='The Mandar league (Pitu Baqbana Binanga)', name_zh='曼达尔联盟（七河口）', start=1600, end=1906, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', source='enwiki',
    reason_en='S3-G02-G1e (S140), S128 C077: the league of the seven Mandar river-mouth kingdoms led by Balanipa (with the seven upland kingdoms, Pitu Ulunna Salu), an ally and dependant of Gowa and later of the VOC; the I5 confederation test (standing common institutions acting externally) cannot be applied from the enwiki stubs read ("Mandarese people", "Balanipa"): deferred to the region close.',
    reason_zh='S3-G02-G1e（S140），S128 C077：以巴拉尼帕为首之曼达尔七个河口王国之联盟（另有山地七国），先为戈瓦、后为荷兰东印度公司之盟友与附庸；据所读英文维基短条目（“曼达尔人”“巴拉尼帕”）无法施行I5联盟检验（有否对外行动之常设共同机构）：暂缓至区域收尾。')
X['bima_k'] = d.add_exclusion(name_en='Kingdom of Bima (before Islam)', name_zh='比马王国（伊斯兰化以前）', start=1515, end=1621, start_precision='circa', region_id=SEA, outcome='i4', source='enwiki',
    reason_en='S3-G02-G1e (S140), S128 C093: the Hindu-Buddhist kingdom of Mbojo in eastern Sumbawa, named as a trading land by Tomé Pires (c. 1515); its kings (Indera Jambrut … Mantau Asi Sawo) are known from the Bo chronicle and legend without dates, and no ruler is attested in a dated record before La Kai (1621). Fails I4 (R4: a single foreign record, no datable ruler).',
    reason_zh='S3-G02-G1e（S140），S128 C093：松巴哇东部之印度教—佛教王国姆博乔，托梅·皮雷斯（约1515年）记为贸易之地；其诸王（因德拉·詹布鲁特……曼陶·阿西·萨沃）仅见《博》编年与传说，无年代，拉凯（1621年）以前无君见于有年代之记载。不合I4（R4：仅一条外国记载，无可定年之君）。')
X['sumbawa'] = d.add_exclusion(name_en='Sultanates of Bima, Dompu and Sumbawa under Gowa', name_zh='戈瓦治下之比马、多姆普与松巴哇苏丹国', start=1621, end=1669, region_id=SEA, outcome='i5_v3', related_polity_id=GOWA, source='enwiki',
    reason_en='S3-G02-G1e (S140), S128 C093: after Gowa\'s expeditions (1618–1626) the prince La Kai, backed by a Makassar fleet against the usurper Salisi, became Sultan Abdul Kahir of Bima (1621; the backing of a prince of the house, investiture); Gowa put down the rising of 1632–1633, Bima\'s sultans married Makassar princesses and fought in Gowa\'s wars, and Sumbawa (united 1648) and Dompu were likewise Gowa\'s dependants. Fails I5 V3 (no external action of their own). After the Makassar War Bima surrendered to the VOC (8 December 1669) as a subordinate ally with a Dutch posthouder and the Company\'s sappanwood monopoly (R7); it became a fief in 1905 (enwiki "Bima Sultanate").',
    reason_zh='S3-G02-G1e（S140），S128 C093：戈瓦远征（1618—1626年）后，王子拉凯借望加锡舰队之助逐篡位者萨利西，为比马苏丹阿卜杜勒·卡希尔（1621年；支持王室一王子，属册封）；戈瓦平1632—1633年之乱，比马苏丹娶望加锡公主并为戈瓦征战，松巴哇（1648年统一）与多姆普亦为戈瓦附庸。不合I5 V3（无自主对外行动）。望加锡战争后比马降于荷兰东印度公司（1669年12月8日），为附属盟邦，有荷兰驻员与公司之苏木专营（R7）；1905年成为封邑（英文维基“比马苏丹国”）。')
X['buton'] = d.add_exclusion(name_en='Sultanate of Buton', name_zh='布顿苏丹国', start=1540, end=1906, start_precision='circa', end_precision='circa', region_id=SEA, outcome='defer', related_polity_id=TER, source='enwiki;zhwiki',
    reason_en='S3-G02-G1e (S140), S128 C094: the kingdom (Wolio) of Buton island, a sultanate from Murhum (c. 1540) with its own written constitution (Martabat Tujuh), between Ternate, Gowa and the VOC (alliance from 1613; freed from Gowa by the Bungaya treaty, 1667). The enwiki article is short, the sultans\' list (zhwiki) has gaps and overlapping dates, and whether the alliance of 1613 or a later contract ends it under R7 could not be read: deferred to the region close.',
    reason_zh='S3-G02-G1e（S140），S128 C094：布顿岛之王国（沃利奥），自穆尔胡姆（约1540年）为苏丹国，有成文宪制（七阶），处特尔纳特、戈瓦与荷兰东印度公司之间（1613年起与公司结盟；1667年邦加亚条约使其脱离戈瓦）。英文维基条目甚短，中文维基之苏丹列表有缺漏与重叠，依R7应止于1613年之盟约抑或其后之约无从读得：暂缓至区域收尾。')
if not A3:
    X['bone_v'] = d.add_exclusion(name_en='Bone under the Bungaya alliance', name_zh='邦加亚同盟下之波尼', start=1667, end=1860, region_id=SEA, outcome='i2_t1', related_polity_id=BONE, source='andaya1981;enwiki',
        reason_en='S3-G02-G1e (S140) D3 b: restored in 1667 as the VOC\'s ally, Bone under Arung Palakka and his successors ruled South Sulawesi within, while the Company held trade and external affairs and required its passes of every ship (Andaya); R7 read literally makes the Bungaya alliance a failure of T1. The treaty of 1860 made Bone a fief.',
        reason_zh='S3-G02-G1e（S140）D3 b：1667年复国为荷兰东印度公司之盟友，阿隆·帕拉卡及其后继者治南苏拉威西之内政，公司则掌贸易与对外事务，并要求一切船只持其通行证（安达亚）；按R7字面，邦加亚同盟不合T1。1860年之约使波尼为封邑。')

# ------------------------------------------------------------------ 12. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)
# ------------------------------------------------------------------ 13. Cliopatria crosswalk (v0.21, checked 2026-11-13)
d.set_crosswalk(GOWA, 'Sultanate of Gowa', relation='same', wikidata='Q1408641', note_en='Two snapshots (1512–1661, 1662–1669), one shape of 2.6 thousand km² (a core)', note_zh='两个快照（1512—1661、1662—1669年），同一形状，2.6千平方公里（核心区）', source='cliopatria')
d.set_crosswalk(BONE, 'Sultanate of Bone', relation='same', wikidata='Q43292', note_en='Three snapshots (1512–1669, 1670–1856, 1857–1858), 2.2 and 2.0 thousand km²; Cliopatria\'s Wikidata entry as given', note_zh='三个快照（1512—1669、1670—1856、1857—1858年），2.2与2.0千平方公里；Cliopatria之维基数据条目照录', source='cliopatria')

ALLP = list(dict.fromkeys(p for p in (GOWA, BONE, BONE2, WAJO, LUWU) if p))
if BONE2 and BONE2 != BONE:
    d.set_crosswalk(BONE2, 'Sultanate of Bone', relation='same', wikidata='Q43292', note_en='The snapshots of 1670–1856 and 1857–1858 (2.0 thousand km²)', note_zh='1670—1856与1857—1858年之快照（2.0千平方公里）', source='cliopatria')
# ------------------------------------------------------------------ 14. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #18 Benin 1440–1600
#     (a regional power); for the region the G1a–G1d kingdoms (Demak, Banten, Ternate).
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice irrigation, iron weapons and boats: the ordinary technology of the archipelago.', '水稻灌溉、铁兵器与舟船：群岛之通行技术。')
SOC = g('C', 'Nobles, commoners and slaves under adat; no relief beyond the ordinary.', '依习俗分贵族、平民与奴隶；赈济未逾常例。')
SOCL = g('C', L + 'customary adat obligations.', LZ + '习俗之义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
FIRE = g('B', 'Firearms, cannon and brick forts adopted and made locally (the Palembang bullet).', '采用并自造火器、大炮与砖堡（巨港弹）。')
PORT_ = g('B', 'Makassar the free port of eastern Indonesia: spices, rice, slaves and textiles (A candidate).', '望加锡为印尼东部之自由港：香料、稻米、奴隶与布匹（A候选）。')
RT = {}
RT[GOWA] = {1511: CC(g('C', 'Rice lands and the newly won port of Garassiq.', '稻田与新得之加拉西克港。'), g('B', 'Conquered thirteen Makassar states and Tallo.', '征服十三个望加锡小国及塔洛。'),
                     g('C', 'The first written laws and chronicle-keeping.', '始有成文法与编年记录。'), g('C', 'A karaeng with a new harbourmaster.', '卡朗与新设之港务长。')),
            1546: CC(g('B', 'Malay traders settled under the pact of 1561.', '马来商人依1561年之约定居。'), g('B', 'Subdued most of South Sulawesi with firearms.', '以火器使南苏拉威西大部臣服。'),
                     g('C', 'Makassar chronicles and court custom.', '望加锡编年史与宫廷礼俗。'), g('B', 'Specialised offices: tumailalang, sabannaraq.', '专职官署：大臣与港务长。'), tech=FIRE),
            1593: CC(PORT_, g('B', 'Islamic wars subjected the Bugis; Sumbawa and East Borneo conquered.', '伊斯兰战争使武吉斯人臣服；征服松巴哇与东婆罗洲。'),
                     g('B', 'Spread Islam across South Sulawesi and Sumbawa.', '传播伊斯兰教于南苏拉威西与松巴哇。'), g('B', 'Matoaya\'s ministry; dated annals kept.', '马托阿亚执政；编有纪年之编年纪。'), tech=FIRE),
            1639: CC(PORT_, g('B', 'Reduced Bone (1643–1646); held the VOC at bay.', '降服波尼（1643—1646年）；抵御荷兰东印度公司。'),
                     g('B', 'Pattingalloang\'s library, translations and European science.', '帕廷加洛昂之藏书、译著与欧洲科学。'), g('B', 'Stable dual rule of Gowa and Tallo.', '戈瓦与塔洛之稳定双元统治。'), tech=FIRE),
            1653: CC(g('B', 'Still a major port until the war.', '战前仍为重要港口。'), g('B', 'Fought the VOC and its Bugis allies for three years.', '与公司及其武吉斯盟友交战三年。'),
                     g('C', 'Court Islam and chronicles.', '宫廷伊斯兰教与编年史。'), g('C', 'Factional rifts: Karunrung exiled.', '派系分裂：卡伦隆被逐。'), tech=FIRE)}
RT[BONE] = {1400: LL(g('C', 'Wet-rice expansion round Watampone.', '瓦塔姆波内周围之水稻扩张。'), g('C', 'Local conquests of nearby settlements.', '征服附近聚落。'),
                     g('C', L + 'remembered in the later chronicle.', LZ + '见于后世编年史。'), g('C', 'A ruler with the council of seven.', '君主与七议会议共治。')),
            1482: LL(g('C', 'Rice and access to the Cenrana trade route.', '稻米与岑拉纳商路。'), g('B', 'Defeated Luwu and pushed north.', '败卢武而北进。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Succession settled by the council.', '由会议定继承。')),
            1554: CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('B', 'Repelled Gowa and led the Tellumpocco.', '击退戈瓦并领导三峰同盟。'),
                     g('C', 'Bugis custom and the Timurung pact.', '武吉斯习俗与蒂穆隆之盟。'), g('C', 'A ruler murdered; council politics.', '君主遇弑；会议政治。'))}
if A2:
    RT[BONE][1611] = CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Fought under Gowa\'s overlordship; defeated 1643.', '在戈瓦宗主下作战；1643年战败。'),
                        g('C', 'Islam accepted; La Maddaremmeng\'s strict reforms.', '接受伊斯兰教；拉马达伦蒙之严格改革。'), g('C', 'A vassal court with its own rulers.', '有己之君主之藩属宫廷。'))
if A3:
    RT.setdefault(BONE2, RT[BONE])
    RT[BONE2][1667] = CC(g('B', 'Tribute and labour from the subject kingdoms.', '属国之贡赋与劳役。'), g('B', 'Arung Palakka\'s hegemony; expeditions to Java and Sumatra.', '阿隆·帕拉卡之霸权；远征爪哇与苏门答腊。'),
                        g('C', 'The Chronicle of Bone written (c. 1672).', '撰成波尼编年史（约1672年）。'), g('B', 'Overlord of the peninsula beside the VOC.', '与公司并立之半岛宗主。'))
    RT[BONE2][1696] = CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Defeated by Wajo (1737).', '败于瓦约（1737年）。'),
                        g('C', 'Court Islam and Bugis letters.', '宫廷伊斯兰教与武吉斯文献。'), g('C', 'Personal unions; contested successions.', '共主；继承之争。'))
    RT[BONE2][1749] = CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('B', 'Again the leading military power of the peninsula.', '复为半岛首要军事强国。'),
                        g('C', 'Court Islam and Bugis letters.', '宫廷伊斯兰教与武吉斯文献。'), g('C', 'Long reigns under the VOC alliance.', '公司同盟下之长期在位。'))
    RT[BONE2][1812] = CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Beat the Dutch (1824) but lost in 1859–1860.', '败荷兰（1824年），而败于1859—1860年。'),
                        g('C', 'Bugis letters; the war poem Toloqna Musuq Bone.', '武吉斯文献；战争诗《波尼战歌》。'), g('C', 'Queens and disputed successions.', '女王与继承之争。'))
RT[WAJO] = {1440: LL(g('C', 'Wet-rice and lake fisheries.', '水稻与湖泊渔业。'), g('C', L + 'local wars of the lakes.', LZ + '湖区之地方战争。'),
                     g('C', 'Founding contract under the bajo tree.', '巴约树下之立国契约。'), g('C', 'Absolute batara, the last deposed.', '专制之巴塔拉，末位被废。')),
            1474: CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Gains from Sidenreng and Cina beside Luwu.', '随卢武取西登朗与钦纳之地。'),
                     g('C', 'Wajo chronicles and law.', '瓦约编年史与法律。'), g('B', 'Elective council government with commoner tribunes.', '有平民护民官之选举会议政府。')),
            1582: CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Repulsed Gowa with the Tellumpocco.', '与三峰同盟击退戈瓦。'),
                     g('C', 'Bugis custom.', '武吉斯习俗。'), g('B', 'Elective council government; La Mungkace\'s 40 years.', '选举会议政府；拉蒙卡切四十年。'))}
if A2:
    RT[WAJO][1610] = CC(g('C', 'Ordinary agrarian surplus.', '一般农业剩余。'), g('C', 'Gowa\'s loyal ally in its wars.', '为戈瓦征战之忠实盟邦。'),
                        g('C', 'Islam accepted (1610).', '接受伊斯兰教（1610年）。'), g('B', 'Elective council government kept under Gowa.', '在戈瓦之下仍保选举会议政府。'))
RT[WAJO][1737] = CC(g('B', 'Wajorese diaspora trade and La Salewangeng\'s investment fund.', '瓦约侨民贸易与拉萨勒旺恩之投资基金。'), g('B', 'Defeated Bone; led the Tellumpocco.', '败波尼；领导三峰同盟。'),
                    g('B', 'The Ammana Gappa code of commerce and navigation.', '阿马纳·加帕商业航海法典。'), g('C', 'Civil wars; long vacancies after 1770.', '内战；1770年后久缺首领。'))
RT[WAJO][1795] = CC(g('B', 'Wajorese merchants across the archipelago.', '瓦约商人遍及群岛。'), g('C', 'Held its own among the Bugis states.', '于武吉斯诸国间自保。'),
                    g('C', 'Wajorese law and diaspora networks.', '瓦约法律与侨民网络。'), g('C', 'Elective council; frequent vacancies.', '选举会议；屡有空缺。'))
RT[LUWU] = {1450: LL(g('B', 'Iron of Lake Matano smelted and exported to the south.', '马塔诺湖铁矿冶炼并输往南方。'), g('B', 'Feared overlord of much of the peninsula.', '为半岛大部所畏之宗主。'),
                     g('C', 'Senior lineage of the La Galigo world.', '《拉加利哥》世界之最尊世系。'), g('C', 'A datu over a multi-ethnic coalition.', '达图统领多民族联盟。')),
            1493: LL(g('B', 'Iron and forest produce exported.', '输出铁器与林产。'), g('C', 'Dewaraja\'s raids; defeat by Bone.', '德瓦拉加之侵掠；败于波尼。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A datu over a multi-ethnic coalition.', '达图统领多民族联盟。')),
            1605: CC(g('C', 'Iron and forest produce.', '铁器与林产。'), g('C', 'Fought beside Gowa.', '助戈瓦作战。'),
                     g('C', 'First major court to accept Islam.', '首个皈依伊斯兰教之大国宫廷。'), g('C', 'Civil war and the move to Palopo.', '内战与迁都巴洛坡。')),
            1663: CC(g('C', 'Forest produce trade.', '林产贸易。'), g('C', 'Under Bone\'s hegemony.', '受波尼霸权所制。'),
                     g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Personal unions with Bone and Soppeng.', '与波尼、索蓬共主。')),
            1778: CC(g('D', 'A decayed backwater (Brooke).', '衰败之僻地（布鲁克）。'), g('C', 'Held its own in the hills.', '据山地自保。'),
                     g('C', 'Court Islam; the senior Bugis lineage.', '宫廷伊斯兰教；武吉斯最尊世系。'), g('C', 'A weak datu over scattered lands.', '弱势达图统领分散之地。'))}
RSRC = {GOWA: 'enwiki;andaya1981', BONE: 'macknight2020;enwiki', BONE2: 'macknight2020;enwiki', WAJO: 'idwiki_sulsel;enwiki', LUWU: 'enwiki;caldwell2019'}
for pid in ALLP:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in ALLP:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 15. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
import nominal_labels
for pid in ALLP:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
