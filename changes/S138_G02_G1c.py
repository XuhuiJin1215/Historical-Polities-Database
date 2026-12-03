"""S138 — S3-G02-G1c: Bali II and Lombok — the third part of the Southeast Asia gap-filling batch G1.
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S138-G02-G1c.md. Template: changes/S137_G02_G1b.py.

R1 b (standards v1.42): every Balinese and Lombok court is tested singly on I1–I4 and V1–V3. R7 is read literally, as
decided in S137 D1 a: each kingdom ends with its first contract that recognised its lands as Netherlands Indies possessions
(KITLV H 896: Badung 26 July 1841, Tabanan 22 June 1843, Lombok 7 June 1843; the seven-kingdom contract of 24 May 1843 for
Gianyar and Bangli).

Adds: Kingdom of Badung (c. 1660–1841), Kingdom of Tabanan (c. 1651–1843), Kingdom of Gianyar (1771–1843), Kingdom of
Bangli (c. 1800–1843, D1), Kingdom of Mataram (Lombok) (c. 1775–1843, D3), the later Blambangan (1665–1697, D5) and
Kingdom of Singasari (Lombok) (c. 1775–1839, D3 a).
Records: Jembrana i5_v1; Payangan defer; Pagesangan and Pagutan i4; Sukawati (D2); Selaparang (D4); Blambangan under the
Balinese overlords 1697–1768 defer (D5 a; X0345 retired) or X0345 kept (D5 b).

Switches (recommendation first; see the report):
  D1 Bangli's start: 'a' c. 1800 (the first dated ruler, Dewa Gede Tangkeban I, d. 1804; the lontar date 1686 nominal)
                   | 'b' 1686 (Bangli's lontar: sovereign when Gusti Agung Maruti rebelled at Gelgel).
  D2 Sukawati (c. 1711–1771): 'a' record i1 (a cadet lordship of the Klungkung house; no war or treaty of its own read;
                   passed by designation to the Manggis house of Gianyar in 1771) | 'b' defer.
  D3 The Balinese courts of Lombok: 'a' two polities, Singasari (Karangasem-Lombok, c. 1775–1839) and Mataram
                   (c. 1775–1843), from the courts that formed after Gusti Wayahan Tegeh's death (1775; Kraan 1980 via Austin)
                 | 'b' Mataram only from its union of the island (1839–1843); the earlier courts deferred.
  D4 Selaparang (the Sasak kingdom of eastern Lombok, fl. 1645–1692): 'a' defer to the region close (Gelgel dependency
                   to 1645, Gowa's claimed vassal to 1667; its independence 1667–1692 rests on later lontar; the 1674 VOC
                   treaty unread) | 'b' record i1.
  D5 The later Blambangan (X0345): 'a' add 1665–1697 (Tawangalun II at Macan Putih, VOC records; ends with Buleleng's
                   expedition, after which its princes ruled under Balinese overlords: deferred) | 'b' keep X0345 deferred.

Run from the repo root:  python changes/S138_G02_G1c.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S138_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
assert all(v in 'ab' for v in SW.values()), SW
d = Data('.', session='S138')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
NL = 'P00950'
GK, KAR, MEN, BULK, BLA1 = 'P01615', 'P01616', 'P01617', 'P01619', 'P01614'
E_LOMWAR, E_C1841, E_C1843, E_BLA1697, E_VOC1767, E_LOM1692 = 'E01377', 'E01378', 'E01379', 'E01371', 'E01374', 'E01370'

# ------------------------------------------------------------------ sources
for args in [
        ('kitlv_h896', 'KITLV manuscript H 896 (Leiden University Libraries, Special Collections), notes on Bali and Lombok with the list of contracts', 'https://kitlv-docs.library.leiden.edu/open/hs/H%20896/H0896_024.pdf', DATE,
         'Read through a search extract (OCR): contracts concluded on behalf of the government on Bali with Buleleng 26 November 1841 and 8 May 1843, Klungkung 6 December 1841 and 24 May 1843, Karangasem 11 November 1841 and 1 May 1843, Badung 26 July 1841 and 28 November 1842, Tabanan 22 June 1843, and on Lombok with the prince of Lombok (Selaparang) 7 June 1843'),
        ('anri_bali1964', 'Surat-surat perdjandjian antara keradjaan-keradjaan Bali/Lombok dengan Pemerintah Hindia Belanda 1841 s/d 1938 (Djakarta: Arsip Nasional Republik Indonesia, 1964), as listed by the Malay Concordance Project', 'https://mcp.anu.edu.au/N/PBali_bib.html', DATE,
         'Read through the bibliography page: contracts with Klungkung 1841, 1843, 1849; Buleleng 1841, 1843, 1846; Karangasem 1841, 1843, 1846, 1849; Badung 1826, 1841, 1842 ("with the princes of Badung"), 1849; Tabanan 1843, 1849; Gianyar 1849; Jembrana 1849, act of cession 1855; nothing for Bangli, Mengwi, Lombok or Payangan'),
        ('anri_balilombok', 'Daftar arsip tekstual Bali–Lombok 1789–1895 (Arsip Nasional Republik Indonesia, inventory)', 'https://anri.go.id/download/daftar-arsip-tekstual-balilombok-17891895-1630542758', DATE,
         'Read through a search extract: letters of the raja of Karangasem, Sri Paduka Gusti Wayahan Karang, to the governor-general (1789) and of the raja of Siliparang (Selaparang, i.e. Lombok), Sri Paduka Gusti Ngurah Made Karangasem (1790); Huskus Koopman\'s journals of the missions to Bali and Lombok, 4 September 1842 – 20 July 1843'),
        ('austin_sasak', 'Peter K. Austin, paper on Sasak (international symposium, ILCAA Tokyo, 27 February 2014), history section citing Kraan (1975, 1980), Clegg (2004) and Creese (1996)', 'https://lingdy.aa-ken.jp/wp-content/uploads/2014/02/140227-intl-symp-and-ws_peter_k_austin_paper.pdf', DATE,
         'Read through a search extract: the Sasak kingdoms Selaparang and Pejanggik; resistance by Selaparang (Kraan 1980: 4); in 1740 the Gelgel Balinese of west Lombok were conquered by Gusti Wayahan Tegeh, son of the Karangasem king; after his death in 1775 separate Balinese states developed in west Lombok, by the early 19th century four rivals: Karangasem-Lombok (Cakranegara), Pagesangan, Pagutan and Mataram; in 1839 the ruler of Mataram defeated the last ruler of Karangasem-Lombok and united the Balinese kingdoms of Lombok (Creese 1996: 153)'),
        ('worldstatesmen_idn', 'Ben Cahoon, WorldStatesmen.org: "Indonesian Traditional States Part 2" (Lombok: Mataram, Karang Asem Singhasari, Pagasangan, Pangutan, Lombok)', 'https://www.worldstatesmen.org/Indonesia_princely_states2.html', DATE,
         'Read in the built-in browser: a tertiary reference list; Karang Asem Singhasari rulers to 1839, Mataram rajas to 1838, the Lombok state formed 1838 with rajas Gusti Ngurah Ketut Karang Asem 1839–1870 and Agung Agung Gede Ngurah Karang Asem 1870–1894; "Dutch protectorate 1843 (largely not effected)"'),
        ('idwiki', 'Indonesian Wikipedia: "Kerajaan Selaparang", "Kerajaan Badung", "Kerajaan Gianyar", "Kerajaan Bangli", "Kerajaan Jembrana"', 'https://id.wikipedia.org/', DATE,
         'Read through the MediaWiki API (finding aid only, standards §10)')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
T_B = ('Evidence tier B (I4 v1.24): ', '证据等级B（I4 v1.24）：')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7L = ('R7 read literally, as decided in S137 D1 a', 'R7按字面，依S137 D1 a')
BAN_S = 1800 if SW['D1'] == 'a' else 1686
MAT_S = 1775 if SW['D3'] == 'a' else 1839
CSRC = 'enwiki;kitlv_h896;nirwasita2022'

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 1a. phases (§1a)
BAD_PH = [P(1660, 1683, 'Gusti Jambe Pule', '古斯蒂·詹贝·普勒',
            'From the rise of the Arya house of Badung under Gusti Jambe Pule (c. 1660), who helped the old Gelgel house against Anglurah Agung (1686 campaign prepared), until his death (1683).',
            '自巴东阿里亚王室于古斯蒂·詹贝·普勒治下兴起（约1660年）起，至其卒（1683年）止；其助格尔格尔旧王室对抗安格鲁拉·阿贡。'),
          P(1683, 1780, 'The Jambe and Pamecutan lines', '詹贝与帕梅丘坦两系',
            'From the division of the house into the Jambe line at Puri Ksatria and the Pamecutan line (1683): two palaces ruling Badung side by side, until Puri Ksatria fell in the struggle for power (c. 1780).',
            '自王室分为克萨特里亚宫之詹贝系与帕梅丘坦系（1683年）起：两宫并治巴东，至克萨特里亚宫于权力之争中失势（约1780年）止。'),
          P(1780, 1829, 'Denpasar and Pamecutan', '登巴萨与帕梅丘坦',
            'From Gusti Ngurah Made Pamecutan\'s rule (c. 1780; the new palace at Denpasar the seat from 1788): Badung the leading power of southern Bali, with Kesiman founded (1813), until Gusti Ngurah Gede Kesiman took control (1829).',
            '自古斯蒂·恩古拉·马德·帕梅丘坦执政（约1780年；1788年起以登巴萨新宫为王都）起：巴东为南巴厘之首强，1813年立克西曼宫，至古斯蒂·恩古拉·格德·克西曼掌权（1829年）止。'),
          P(1829, 1841, 'Kesiman ascendancy', '克西曼主政',
            'From Gusti Ngurah Gede Kesiman\'s control of Badung (1829), with titular rajas at Denpasar: Mengwi subordinate, Mads Lange\'s trading post at Kuta, until the contract of 26 July 1841.',
            '自古斯蒂·恩古拉·格德·克西曼掌控巴东（1829年）起，登巴萨仅存名义国王：孟威从属，马兹·兰格于库塔设商站，至1841年7月26日之约止。')]
TAB_PH = [P(1651, 1793, 'The Arya Kenceng house of Tabanan', '塔巴南之阿里亚·肯琼王室',
            'Long phase: no Ph2 or Ph3 boundary can be dated in the sources read. From Tabanan\'s independence when Gelgel fell apart (c. 1651): the Arya Kenceng house at Tabanan, the Pamecutan line of Badung branching from it, until the death of Gusti Ngurah Made Rai (1793).',
            '长阶段：所读资料中无可确年之Ph2或Ph3界线。自格尔格尔分裂时塔巴南自立（约1651年）起：塔巴南之阿里亚·肯琼王室，巴东帕梅丘坦系自其分出，至古斯蒂·恩古拉·马德·莱卒（1793年）止。'),
          P(1793, 1820, 'Gusti Ngurah Rai Penebel', '古斯蒂·恩古拉·莱·佩内贝尔',
            'From the accession of Gusti Ngurah Rai Penebel (1793): the brothers\' line, until his death (c. 1820).',
            '自古斯蒂·恩古拉·莱·佩内贝尔即位（1793年）起：兄弟相继之系，至其卒（约1820年）止。'),
          P(1820, 1843, 'Gusti Ngurah Agung I', '古斯蒂·恩古拉·阿贡一世',
            'From the accession of Gusti Ngurah Agung I (c. 1820): the pasobaya alliance with Gianyar and Badung against Klungkung\'s coalition, until the contract of 22 June 1843.',
            '自古斯蒂·恩古拉·阿贡一世即位（约1820年）起：与吉安雅、巴东结“帕索巴雅”盟以抗克隆孔联军，至1843年6月22日之约止。')]
GIA_PH = [P(1771, 1820, 'Dewa Manggis IV and V', '德瓦·曼吉斯四世与五世',
            'From the founding of Puri Agung Gianyar (19 April 1771) by Dewa Manggis Sakti, heir to Sukawati\'s lands: a new kingdom under the Dewa Agung\'s precedence, warring with Bangli and Klungkung, until the accession of Dewa Manggis VI (c. 1820).',
            '自德瓦·曼吉斯·沙克蒂建吉安雅大宫（1771年4月19日）、承苏卡瓦蒂之地起：德瓦·阿贡礼仪首位下之新国，与邦利、克隆孔交战，至德瓦·曼吉斯六世即位（约1820年）止。'),
          P(1820, 1843, 'Dewa Manggis VI', '德瓦·曼吉斯六世',
            'From the accession of Dewa Manggis VI di Rangki (c. 1820): the pasobaya with Badung and Tabanan against Klungkung, Bangli, Mengwi and Badung\'s rivals, until the contract of 24 May 1843.',
            '自德瓦·曼吉斯六世（迪·朗基）即位（约1820年）起：与巴东、塔巴南结“帕索巴雅”盟，至1843年5月24日之约止。')]
BAN_PH = ([P(1686, 1804, 'Bangli under the Nyalian house', '尼亚利安王室治下之邦利',
             'From Bangli\'s break with Gelgel during Gusti Agung Maruti\'s rebellion (1686, the Bangli lontar): the Dewa line from Nyalian ruling at Puri Bangli, until the accession of Dewa Rai (c. 1804).',
             '自古斯蒂·阿贡·马鲁蒂叛乱时邦利脱离格尔格尔（1686年，邦利棕榈叶文书）起：出自尼亚利安之德瓦一系据邦利宫，至德瓦·莱即位（约1804年）止。'),
            P(1804, 1815, 'Dewa Rai', '德瓦·莱',
             'From the accession of Dewa Rai (c. 1804) after Dewa Gede Tangkeban I, until Tangkeban\'s son returned to the throne (c. 1815).',
             '自德瓦·格德·唐克班一世之后德瓦·莱即位（约1804年）起，至唐克班之子复位（约1815年）止。')]
          if SW['D1'] == 'b' else
           [P(1800, 1815, 'Dewa Gede Tangkeban I and Dewa Rai', '德瓦·格德·唐克班一世与德瓦·莱',
             'From the first dated rule at Bangli, Dewa Gede Tangkeban I of the Nyalian house (died 1804), and Dewa Rai after him, until Tangkeban\'s son took the throne (c. 1815).',
             '自邦利首位有年可考之君主、尼亚利安王室之德瓦·格德·唐克班一世（1804年卒）及其后之德瓦·莱起，至唐克班之子即位（约1815年）止。')]) + \
         [P(1815, 1843, 'Dewa Gede Tangkeban II and III', '德瓦·格德·唐克班二世与三世',
            'From the accession of Dewa Gede Tangkeban II (c. 1815): wars with Gianyar over the border and the pact of 1837 with Klungkung and Gianyar to protect Payangan, until the contract of 24 May 1843.',
            '自德瓦·格德·唐克班二世即位（约1815年）起：与吉安雅争界，1837年与克隆孔、吉安雅约共护帕扬安，至1843年5月24日之约止。')]
MAT_PH = [P(MAT_S, 1843, 'The Balinese kingdom of Mataram', '马打兰巴厘王国',
            ('The whole span (68 years; one phase: the union of Lombok in 1839 leaves too short a remainder, Ph5). From the Balinese courts that formed in western Lombok after Gusti Wayahan Tegeh\'s death (c. 1775): Mataram one of four rival courts, until it defeated Singasari and united the island (1839), and its contract of 7 June 1843.'
             if SW['D3'] == 'a' else
             'The whole span (one phase). From Mataram\'s defeat of Singasari and the union of the island (1839), until the contract of 7 June 1843.'),
            ('全时段（68年；一阶段：1839年统一龙目后余年过短，Ph5）。自古斯蒂·瓦亚汉·特格卒（约1775年）后西龙目所立诸巴厘宫廷起：马打兰为四宫之一，至其败辛加沙里、统一全岛（1839年），及1843年6月7日之约止。'
             if SW['D3'] == 'a' else
             '全时段（一阶段）。自马打兰败辛加沙里、统一全岛（1839年）起，至1843年6月7日之约止。'))]
SIN_PH = [P(1775, 1839, 'The Karangasem court of Lombok', '龙目之卡朗阿森宫廷',
            'The whole span (64 years; one phase). From the separation of the Karangasem court at Singasari (Cakranegara) after Gusti Wayahan Tegeh\'s death (c. 1775): the senior Balinese court of Lombok, writing to Batavia as raja of Selaparang (1790), until Mataram defeated it (1839).',
            '全时段（64年；一阶段）。自古斯蒂·瓦亚汉·特格卒（约1775年）后辛加沙里（查克拉内加拉）之卡朗阿森宫廷分立起：龙目巴厘宫廷之长房，1790年以塞拉帕朗王名义致书巴达维亚，至为马打兰所败（1839年）止。')]
BLA_PH = [P(1665, 1697, 'Tawangalun II and the succession war', '陶旺阿伦二世与继承之争',
            'The whole span (32 years; one phase). From Tawangalun II\'s new capital at Macan Putih (1665): Blambangan\'s revival from Jember to Situbondo, his death (1691) and the war among Pangeran Pati and his stepbrothers, until Buleleng\'s expedition (1697).',
            '全时段（32年；一阶段）。自陶旺阿伦二世迁都马坎普提（1665年）起：布兰邦安复兴，疆域自任抹至锡图本多，其卒（1691年）后潘格兰·帕蒂与诸异母兄弟相争，至布莱伦远征（1697年）止。')]

# ------------------------------------------------------------------ 1. adds
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

# --- Badung
BAD = newp('badung', fields={'name_en': 'Kingdom of Badung', 'name_zh': '巴东王国', 'enwiki': '', 'founder_en': 'Gusti Jambe Pule', 'founder_zh': '古斯蒂·詹贝·普勒'},
    spans=[{'start': 1660, 'end': 1841, 'start_precision': 'circa', 'certainty': 'probable', 'source': CSRC,
            'note_en': 'S3-G02-G1c (S138): the kingdom of southern Bali around Denpasar, ruled by an Arya house branched from Tabanan through several palaces at once (Puri Ksatria and Pamecutan, later Denpasar and Kesiman): one polity with co-ruling palaces, as the Dutch contract of 1842 "with the princes of Badung" treats it. ' + R1N[0] + 'counted from c. 1660, Gusti Jambe Pule\'s rule (enwiki "List of monarchs of Bali"; the earlier lords Arya Notor Wandira and Gusti Ngurah Papak are undated, A.2), after Gelgel\'s unity broke down (1651); idwiki\'s Tegeh Kori line (c. 1360–1750) rests on folklore. Traditional (nominal) start: c. 1360 (Sira Arya Benculuk Tegeh Kori, made lord of Badung under the Majapahit-installed Dalem at Samprangan; Babad Badung, folklore). Badung led southern Bali from about 1780, dominated Mengwi from 1829 and admitted a Dutch recruiting station at Kuta (1826 contract, not a cession). Ends in 1841 (' + R7L[0] + '): by the contract of 26 July 1841 (KITLV H 896), seven articles like Klungkung\'s, the raja recognised that his lands belonged to the Netherlands Indies (Nirwasita 2022); renewed with the princes of Badung on 28 November 1842 (ANRI 1964). Nominal end: 1906 (the puputan of Badung at Denpasar, 20 September 1906, in the Dutch conquest of southern Bali). ' + T_A[0] + 'the dated reign of Kyai Anglurah Pamecutan Sakti (fl. 1718; enwiki list after Dutch records), within the first half; certainty probable.',
            'note_zh': 'S3-G02-G1c（S138）：南巴厘登巴萨一带之王国，由自塔巴南分出之阿里亚王室经数宫并治（克萨特里亚宫与帕梅丘坦宫，后为登巴萨宫与克西曼宫）：诸宫共治之一政权，与1842年荷兰“与巴东诸王”之约同。' + R1N[1] + '自约1660年古斯蒂·詹贝·普勒执政起算（英文维基“巴厘君主列表”；更早之阿里亚·诺托尔·万迪拉、古斯蒂·恩古拉·帕帕克无确年，A.2），时格尔格尔已分裂（1651年）；印尼文维基之特格·科里世系（约1360—1750年）出于民间传说。传统（名义）起始：约1360年（西拉·阿里亚·本楚鲁克·特格·科里于满者伯夷所立桑普朗安达勒姆之下为巴东之主；《巴东纪》，民间传说）。巴东约1780年起为南巴厘之首，1829年起支配孟威，并许荷兰于库塔设募兵站（1826年之约，非割让）。止于1841年（' + R7L[1] + '）：1841年7月26日之约（KITLV H 896）七条与克隆孔约同，国王承认其地属荷属东印度（Nirwasita 2022）；1842年11月28日与巴东诸王续约（印尼国家档案馆1964年）。名义终止：1906年（1906年9月20日荷兰征服南巴厘时巴东于登巴萨之“普普坦”）。' + T_A[1] + '帕梅丘坦·沙克蒂之在位年（1718年；英文维基名录据荷兰记载），在前半期；确定性为probable。'}],
    phases=BAD_PH, src=CSRC, reason='S3-G02-G1c (S138): S128 C091 tested, Badung added (R1 b)')
# --- Tabanan
TAB = newp('tabanan', fields={'name_en': 'Kingdom of Tabanan', 'name_zh': '塔巴南王国', 'enwiki': '', 'founder_en': 'Gusti Ngurah Tabanan (Prabhu Winalwanan)', 'founder_zh': '古斯蒂·恩古拉·塔巴南（普拉布·维纳尔瓦南）'},
    spans=[{'start': 1651, 'end': 1843, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;kitlv_h896;um_tawankarang2019',
            'note_en': 'S3-G02-G1c (S138): the kingdom of south-western Bali with its seat at Tabanan (Singasana), ruled by the Arya Kenceng house, whose ancestor Majapahit installed (Sri Arya Kenceng, c. 1434). ' + R1N[0] + 'counted from c. 1651, when Gelgel\'s unity broke down and the regional lords became independent, as for Karangasem (S137); the lords before it were Gelgel\'s vassals (Gusti Wayahan Pamedekan, died 1647; Gusti Made Pamedekan 1647–c. 1650). Nominal start: c. 1434 (Sri Arya Kenceng, installed in Tabanan under Majapahit; his line Gelgel\'s vassals until 1651: I5 V1). Ends in 1843 (' + R7L[0] + '): by the contract of 22 June 1843 (KITLV H 896; ANRI list) the raja recognised his lands as Netherlands Indies possessions and gave up the reef right. Nominal end: 1906 (the Dutch conquest of southern Bali, September 1906, in which the raja of Tabanan died). ' + T_A[0] + 'the dated reign of Gusti Ngurah Sekar (fl. 1734; enwiki list after Dutch records), within the first half; certainty probable.',
            'note_zh': 'S3-G02-G1c（S138）：巴厘西南之王国，都塔巴南（辛加萨纳），由阿里亚·肯琼王室统治，其祖为满者伯夷所立（斯里·阿里亚·肯琼，约1434年）。' + R1N[1] + '自约1651年格尔格尔分裂、各地领主自立起算，与卡朗阿森同（S137）；此前领主为格尔格尔之藩臣（古斯蒂·瓦亚汉·帕梅德坎，1647年卒；古斯蒂·马德·帕梅德坎1647—约1650年）。名义起始：约1434年（斯里·阿里亚·肯琼于满者伯夷之下受封塔巴南；其世系至1651年为格尔格尔之藩臣：I5 V1）。止于1843年（' + R7L[1] + '）：1843年6月22日之约（KITLV H 896；印尼国家档案馆目录）中国王承认其地为荷属东印度之属地并放弃搁浅物权。名义终止：1906年（1906年9月荷兰征服南巴厘，塔巴南王死之）。' + T_A[1] + '古斯蒂·恩古拉·塞卡尔之在位年（1734年；英文维基名录据荷兰记载），在前半期；确定性为probable。'}],
    phases=TAB_PH, src=W, reason='S3-G02-G1c (S138): S128 C091 tested, Tabanan added (R1 b)')
# --- Gianyar
GIA = newp('gianyar', tier='B', fields={'name_en': 'Kingdom of Gianyar', 'name_zh': '吉安雅王国', 'enwiki': '', 'founder_en': 'Dewa Manggis IV Jorog (Dewa Manggis Sakti)', 'founder_zh': '德瓦·曼吉斯四世·乔罗格（德瓦·曼吉斯·沙克蒂）'},
    spans=[{'start': 1771, 'end': 1843, 'certainty': 'probable', 'source': 'enwiki;idwiki;citralekha_badung;nirwasita2022',
            'note_en': 'S3-G02-G1c (S138): the kingdom of the Manggis house (a branch of the Gelgel Kepakisan house) in south-central Bali, founded when Dewa Manggis Sakti built Puri Agung Gianyar on 19 April 1771 as heir to the lands of Sukawati (enwiki "Gianyar Regency"; idwiki); the earlier Manggis lords of Pahang and Bengkel were chiefs under Sukawati (no rows). ' + R1N[0] + 'it deferred to the Dewa Agung\'s precedence and often followed Klungkung abroad (idwiki), but fought Bangli and Klungkung on its own account and made the pasobaya pact with Badung and Tabanan (V1–V3 held). Ends in 1843 (' + R7L[0] + '): Gianyar was among the seven kingdoms named in the contract signed at the Klungkung palace on 24 May 1843 (Citra Lekha; Nirwasita 2022); its own first contract in the ANRI list is of 1849, so certainty probable. Nominal end: 1900 (Gianyar ceded its sovereignty to the Netherlands, in effect a protectorate; enwiki "Dutch intervention in Bali (1906)"; Klungkung had held it 1884–1891). ' + T_B[0] + 'no contemporary record read before Huskus Koopman\'s reports (1840–1843), in the second half; the earlier history rests on the Babad Manggis Gianyar.',
            'note_zh': 'S3-G02-G1c（S138）：巴厘中南部曼吉斯王室（格尔格尔克帕基桑王室之支）之王国，1771年4月19日德瓦·曼吉斯·沙克蒂以苏卡瓦蒂之地继承人身份建吉安雅大宫而立（英文维基“吉安雅县”；印尼文维基）；此前帕杭、本克尔之曼吉斯领主为苏卡瓦蒂之下属首领（无行）。' + R1N[1] + '其尊德瓦·阿贡之首位，对外常从克隆孔（印尼文维基），然自行与邦利、克隆孔交战，并与巴东、塔巴南订“帕索巴雅”盟（合于V1—V3）。止于1843年（' + R7L[1] + '）：1843年5月24日于克隆孔王宫所签之约列七国，吉安雅在其中（Citra Lekha；Nirwasita 2022）；印尼国家档案馆目录所载其首约为1849年，故确定性为probable。名义终止：1900年（吉安雅将主权让与荷兰，实为保护国；英文维基“荷兰干预巴厘（1906年）”；1884—1891年曾为克隆孔所据）。' + T_B[1] + '胡斯库斯·科普曼报告（1840—1843年）之前未读到同时代记载，在后半期；早期史事据《曼吉斯吉安雅纪》。'}],
    phases=GIA_PH, src=W, reason='S3-G02-G1c (S138): S128 C091 tested, Gianyar added (R1 b)')
# --- Bangli
BAN_START = (('counted from c. 1800 (S138 D1 a): the first ruler with a date is Dewa Gede Tangkeban I of the Nyalian house, who died in 1804 (enwiki list), so his accession is put at about 1800 and certainty disputed; the period before is known only from the Puri Bangli lontar (v1.16 case note 2). Traditional (nominal) start: 1686 (the lontar: sovereign when Gusti Agung Maruti rebelled at Gelgel; Puri Bangli founded by Dewa Gede Den Bencingah c. 1576–1600). ',
              '自约1800年起算（S138 D1 a）：首位有年可考之君主为尼亚利安王室之德瓦·格德·唐克班一世，1804年卒（英文维基名录），故其即位定于约1800年，确定性为disputed；此前仅见于邦利宫棕榈叶文书（v1.16案例注2）。传统（名义）起始：1686年（文书：古斯蒂·阿贡·马鲁蒂于格尔格尔叛乱时自主；邦利宫约1576—1600年由德瓦·格德·登·本钦加所建）。')
             if SW['D1'] == 'a' else
             ('counted from 1686 (S138 D1 b): the Puri Bangli lontar and the Raja Purana Batur date Bangli\'s sovereignty to Gusti Agung Maruti\'s rebellion at Gelgel (enwiki "Bangli Regency"), a narrative tradition kept under the v1.16 case note 1; the rulers before Dewa Gede Tangkeban I (died 1804) are undated (A.2). ',
              '自1686年起算（S138 D1 b）：邦利宫棕榈叶文书与《巴图王纪》以古斯蒂·阿贡·马鲁蒂于格尔格尔叛乱时为邦利自主之始（英文维基“邦利县”），依v1.16案例注1保留此叙事传统；德瓦·格德·唐克班一世（1804年卒）之前诸君无确年（A.2）。'))
BAN = newp('bangli', tier='B', fields={'name_en': 'Kingdom of Bangli', 'name_zh': '邦利王国', 'enwiki': '', 'founder_en': 'Dewa Gede Tangkeban I', 'founder_zh': '德瓦·格德·唐克班一世'},
    spans=[{'start': BAN_S, 'end': 1843, 'start_precision': 'circa' if SW['D1'] == 'a' else '', 'certainty': 'disputed' if SW['D1'] == 'a' else 'probable', 'source': 'enwiki;citralekha_badung;nirwasita2022',
            'note_en': 'S3-G02-G1c (S138): the kingdom of the Dewa line from Nyalian (a branch of the Klungkung house) in the highlands of central Bali, with its seat at Puri Bangli. ' + R1N[0] + BAN_START[0] + 'Bangli fought Gianyar over its borders and Buleleng, and joined Klungkung and Gianyar in the pact of 1837 to protect Payangan (V1–V3 held). Ends in 1843 (' + R7L[0] + '): Bangli was among the seven kingdoms named in the contract signed at the Klungkung palace on 24 May 1843 (Citra Lekha; Nirwasita 2022), so certainty probable. Nominal end: 1908 (Bangli submitted when the Dutch invaded Klungkung and Bangli two years after the conquest of 1906; enwiki "Dutch intervention in Bali (1906)"; it had sided with the Dutch in 1849 and held Buleleng 1849–1854). ' + T_B[0] + 'no contemporary record read before the agreements of 1837 and 1843, in the second half.',
            'note_zh': 'S3-G02-G1c（S138）：巴厘中部高地尼亚利安德瓦一系（克隆孔王室之支）之王国，都邦利宫。' + R1N[1] + BAN_START[1] + '邦利与吉安雅争界，又与布莱伦交战，1837年与克隆孔、吉安雅约共护帕扬安（合于V1—V3）。止于1843年（' + R7L[1] + '）：1843年5月24日于克隆孔王宫所签之约列七国，邦利在其中（Citra Lekha；Nirwasita 2022），故确定性为probable。名义终止：1908年（1906年征服后二年荷兰进兵克隆孔与邦利，邦利臣服；英文维基“荷兰干预巴厘（1906年）”；1849年其曾助荷兰并据布莱伦至1854年）。' + T_B[1] + '1837年与1843年之约以前未读到同时代记载，在后半期。'}],
    phases=BAN_PH, src=W, reason='S3-G02-G1c (S138): S128 C091 tested, Bangli added (R1 b)')
# --- Mataram (Lombok)
MAT_START = (('counted from c. 1775 (S138 D3 a): after Gusti Wayahan Tegeh, the Karangasem prince who ruled Lombok from 1740, died in 1775, separate Balinese states formed in western Lombok, by the early 19th century four rivals (Kraan 1980 and Creese 1996, via Austin); Mataram, a Karangasem base on Lombok since 1692 (idwiki), was one of them, which WorldStatesmen dates only from c. 1827, so certainty disputed. In 1838–1839 it defeated Singasari, whose ally Gusti Bagus Karang of Karangasem fell, and united the island, including the Sasak east under garrisoned forts. ',
              '自约1775年起算（S138 D3 a）：1740年起统治龙目之卡朗阿森王子古斯蒂·瓦亚汉·特格于1775年卒，西龙目遂分立诸巴厘国，19世纪初为四国相争（克拉恩1980年、克里斯1996年，据奥斯汀）；马打兰自1692年为卡朗阿森在龙目之据点（印尼文维基），为四国之一，WorldStatesmen仅自约1827年记之，故确定性为disputed。1838—1839年其败辛加沙里（其盟友卡朗阿森之古斯蒂·巴古斯·卡朗阵亡），统一全岛，以驻防堡垒控制萨萨克人之东部。')
             if SW['D3'] == 'a' else
             ('counted from 1839 (S138 D3 b): when Mataram defeated Singasari and united the Balinese courts and the Sasak east of Lombok (Creese 1996, via Austin); the earlier courts (c. 1775–1839) are deferred to the region close. ',
              '自1839年起算（S138 D3 b）：马打兰败辛加沙里，统一龙目诸巴厘宫廷及萨萨克人之东部（克里斯1996年，据奥斯汀）；此前诸宫（约1775—1839年）留待区域收尾。'))
MAT = newp('mataram_lombok', tier='B' if SW['D3'] == 'a' else 'A', fields={'name_en': 'Kingdom of Mataram', 'name_zh': '马打兰王国', 'qualifier_en': 'Lombok', 'qualifier_zh': '龙目', 'enwiki': '', 'founder_en': 'Anglurah Ketut Karangasem', 'founder_zh': '安格鲁拉·克图特·卡朗阿森'},
    spans=[{'start': MAT_S, 'end': 1843, 'start_precision': 'circa' if SW['D3'] == 'a' else '', 'certainty': 'disputed' if SW['D3'] == 'a' else 'probable', 'source': 'enwiki;austin_sasak;kitlv_h896;worldstatesmen_idn',
            'note_en': 'S3-G02-G1c (S138): the Balinese kingdom of Lombok ruled by a branch of the Karangasem house from Mataram (and from 1866 the Cakranegara palace), styled in its dealings with Batavia the kingdom of Selaparang, i.e. Lombok; enwiki calls it the Mataram–Cakranegara kingdom. ' + R1N[0] + MAT_START[0] + 'Ends in 1843 (' + R7L[0] + '): by the contract of 7 June 1843 with "the prince of Lombok (Selaparang)" (KITLV H 896) the raja gave the Netherlands Indies his sole allegiance, in return for recognition of his rule in Lombok and non-interference (enwiki "Dutch intervention in Lombok and Karangasem"): an exclusive agreement (T1). Nominal end: 1894 (the Dutch conquest of Mataram and Cakranegara, November 1894; it had taken Karangasem as the Dutch ally in 1849 and become the richest court of the eastern archipelago). ' + ((T_B[0] + 'the first contemporary record of Mataram read is Huskus Koopman\'s report of 1843 on the war of 1838 (Historia), in the second half; the Karangasem court\'s letter of 1790 is Singasari\'s.') if SW['D3'] == 'a' else (T_A[0] + 'Huskus Koopman\'s report of 1843 on the negotiations at the Cakranegara palace (Historia), within the first half.')),
            'note_zh': 'S3-G02-G1c（S138）：卡朗阿森王室支系自马打兰（1866年起自查克拉内加拉宫）统治之龙目巴厘王国，与巴达维亚往来时称塞拉帕朗王国，即龙目；英文维基称马打兰—查克拉内加拉王国。' + R1N[1] + MAT_START[1] + '止于1843年（' + R7L[1] + '）：1843年6月7日与“龙目（塞拉帕朗）之王”所订之约（KITLV H 896）中国王唯效忠荷属东印度，以换取对其龙目统治之承认与不干涉（英文维基“荷兰干预龙目与卡朗阿森”）：排他协定（T1）。名义终止：1894年（1894年11月荷兰征服马打兰与查克拉内加拉；1849年其以荷兰盟友身份取卡朗阿森，成为东部群岛最富之宫廷）。' + ((T_B[1] + '所读马打兰最早同时代记载为胡斯库斯·科普曼1843年关于1838年战争之报告（Historia），在后半期；1790年之信属辛加沙里之卡朗阿森宫廷。') if SW['D3'] == 'a' else (T_A[1] + '胡斯库斯·科普曼1843年关于查克拉内加拉宫谈判之报告（Historia），在前半期。'))}],
    phases=MAT_PH, src='enwiki;austin_sasak', reason='S3-G02-G1c (S138): S128 C088 note (Lombok), Mataram added (R1 b)')
# --- the later Blambangan (D5 a)
BLA = None
if SW['D5'] == 'a':
    BLA = newp('blambangan2', fields={'name_en': 'Blambangan Kingdom', 'name_zh': '布兰邦安王国', 'qualifier_en': 'Macan Putih', 'qualifier_zh': '马坎普提', 'enwiki': '', 'founder_en': 'Prabhu Tawangalun II (Mas Senepo)', 'founder_zh': '普拉布·陶旺阿伦二世（马斯·塞内波）'},
        spans=[{'start': 1665, 'end': 1697, 'certainty': 'probable', 'source': 'enwiki',
                'note_en': 'S3-G02-G1c (S138) D5 a: the later Hindu kingdom of Blambangan in the eastern salient of Java, revived by Tawangalun II at Macan Putih near Banyuwangi; another house and over 60 years after the first kingdom (P01614, to 1597), so a new polity (§3.3). ' + R1N[0] + 'counted from 1665, when Tawangalun II opened the forest of Sudiamara and made Macan Putih his capital (enwiki "Blambangan Kingdom"); the list dates his reign from 1645. Nominal start: 1633 (Tawangalun I of the same house, after Mas Karian; Mataram conquered Blambangan in 1639 and held it until Tawangalun II\'s revival). His realm reached Jember, Lumajang and Situbondo. After his death (1691) his stepson Pangeran Pati and his brothers fought over the throne. Ends in 1697 with Buleleng\'s expedition, which brought Blambangan under Balinese overlordship (Buleleng, then Mengwi to the VOC conquest of 1767–1768); whether its princes of the house (Pangeran Putra 1697–1736, Danuningrat 1736–1763, Pangeran Wilis 1767–1768) passed V1–V3 under those overlords cannot be read without the VOC records (Margana 2007), so that period is recorded as deferred. Nominal end: 1768 (the VOC conquest of Blambangan; Pangeran Wilis taken, the princes of 1697–1768 deferred as a separate record). ' + T_A[0] + 'the VOC records of Tawangalun II\'s reign and of his cremation (1691; enwiki), borderline (I4 rule 3: ten years after the midpoint), decided A because the ruler they record is the polity\'s own king; no independent reference could be read, so certainty probable.',
                'note_zh': 'S3-G02-G1c（S138）D5 a：爪哇东角之后期印度教布兰邦安王国，陶旺阿伦二世于外南梦附近之马坎普提复兴；与前期王国（P01614，至1597年）非同一王室，相隔逾60年，故为新政权（§3.3）。' + R1N[1] + '自1665年陶旺阿伦二世开辟苏迪亚马拉林地、以马坎普提为都起算（英文维基“布兰邦安王国”）；名录以其在位始于1645年。名义起始：1633年（同王室之陶旺阿伦一世，继马斯·卡里安；1639年马打兰征服布兰邦安，据之至陶旺阿伦二世复兴）。其疆域及于任抹、卢马姜与锡图本多。其卒（1691年）后，继子潘格兰·帕蒂与诸兄弟争位。止于1697年布莱伦远征，自此布兰邦安归巴厘宗主（先布莱伦，后孟威，至1767—1768年荷兰东印度公司征服）；该王室诸王（潘格兰·普特拉1697—1736年、达努宁拉特1736—1763年、潘格兰·维利斯1767—1768年）于宗主之下是否合于V1—V3，非据荷兰东印度公司档案（马尔加纳2007年）不能断，故此期记为暂缓。名义终止：1768年（荷兰东印度公司征服布兰邦安，潘格兰·维利斯被俘；1697—1768年诸王另立暂缓记录）。' + T_A[1] + '荷兰东印度公司对陶旺阿伦二世之治及其火葬（1691年；英文维基）之记载，属临界（I4规则3：在中点后十年），因所记为本国君主而定为A；未能读到独立资料，故确定性为probable。'}],
        phases=BLA_PH, src=W, reason='S3-G02-G1c (S138) D5 a: X0345 tested, the later Blambangan added 1665–1697')
# --- Singasari (Lombok) (D3 a; created last, so that the other IDs do not depend on D3)
SIN = None
if SW['D3'] == 'a':
    SIN = newp('singasari_lombok', fields={'name_en': 'Kingdom of Singasari', 'name_zh': '辛加沙里王国', 'qualifier_en': 'Lombok', 'qualifier_zh': '龙目', 'enwiki': '', 'founder_en': 'Gusti Ngurah Made Karangasem', 'founder_zh': '古斯蒂·恩古拉·马德·卡朗阿森'},
        spans=[{'start': 1775, 'end': 1839, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'austin_sasak;anri_balilombok;worldstatesmen_idn',
                'note_en': 'S3-G02-G1c (S138) D3 a: the senior Balinese court of Lombok (Karangasem-Lombok, Karangasem-Sasak), with its palace at Singasari in Cakranegara. ' + R1N[0] + 'counted from c. 1775: after Gusti Wayahan Tegeh, who had ruled Lombok for Karangasem since 1740, died in 1775, separate Balinese states formed in western Lombok (Kraan 1980, via Austin), and in 1790 the raja of "Siliparang" (Selaparang, i.e. Lombok), Gusti Ngurah Made Karangasem, wrote to the governor-general on his own account (ANRI inventory), as the raja of Karangasem had done in 1789 (V3). It kept close dynastic ties with Karangasem-Bali (Creese 1996), whose king fell fighting for it. Ends in 1839: Mataram defeated its last ruler and united the island (Creese 1996: 153, via Austin; R2: conquest by another court). ' + T_A[0] + 'the raja\'s letter of 1790 to the governor-general (ANRI inventory), within the first half.',
                'note_zh': 'S3-G02-G1c（S138）D3 a：龙目巴厘宫廷之长房（卡朗阿森—龙目、卡朗阿森—萨萨克），宫在查克拉内加拉之辛加沙里。' + R1N[1] + '自约1775年起算：1740年起代卡朗阿森统治龙目之古斯蒂·瓦亚汉·特格于1775年卒，西龙目遂分立诸巴厘国（克拉恩1980年，据奥斯汀）；1790年“锡利帕朗”（塞拉帕朗，即龙目）王古斯蒂·恩古拉·马德·卡朗阿森以己名致书总督（印尼国家档案馆目录），如1789年卡朗阿森王所为（V3）。其与巴厘之卡朗阿森保持密切王族关系（克里斯1996年），后者之王为之战死。止于1839年：马打兰败其末王、统一全岛（克里斯1996年：153，据奥斯汀；R2：为他宫所征服）。' + T_A[1] + '1790年国王致总督书（印尼国家档案馆目录），在前半期。'}],
        phases=SIN_PH, src='austin_sasak;anri_balilombok', reason='S3-G02-G1c (S138) D3 a: the Karangasem court of Lombok added (R1 b)')

NEWP = tuple(x for x in (BAD, TAB, GIA, BAN, MAT, BLA, SIN) if x)

# ------------------------------------------------------------------ 2. vocabulary and names
d.add_term('ethnic_groups', id='eth.sasak', en='Sasak', zh='萨萨克', parent='eth.austronesian', level='people', source=W,
           note_en='The Austronesian people of Lombok, largely Muslim (Wetu Telu and orthodox Islam)', note_zh='龙目岛之南岛民族，多信伊斯兰教（三时教与正统伊斯兰教）')
d.add_term('languages', id='lang.sasak', en='Sasak', zh='萨萨克语', parent='lang.austronesian', level='language', iso639_3='sas', glottocode='sasa1249', source=W,
           note_en='Language of Lombok (Bali–Sasak–Sumbawa group)', note_zh='龙目岛之语言（巴厘—萨萨克—松巴哇语群）')
NAMES = [(BAD, 'alternative', 'Badeng', '巴登', '', '', 'Older name of the land (Gumi Badeng) in the Babad Badung', '《巴东纪》中之旧地名（古米·巴登）'),
         (TAB, 'alternative', 'Singasana', '辛加萨纳', '', '', 'Name of the royal town and palace of Tabanan', '塔巴南王城与王宫之名'),
         (MAT, 'alternative', 'Selaparang', '塞拉帕朗', '', '', 'Balinese name of Lombok, used by the raja in his dealings with Batavia (the contract of 1843)', '龙目之巴厘称谓，国王与巴达维亚往来时用之（1843年之约）'),
         (MAT, 'alternative', 'Mataram–Cakranegara', '马打兰—查克拉内加拉', '', '', 'After its two palaces (enwiki "Dutch intervention in Lombok and Karangasem")', '以其两宫称之（英文维基“荷兰干预龙目与卡朗阿森”）'),
         (BLA, 'historiographic', 'Kingdom of Macan Putih', '马坎普提王国', '', '', 'After Tawangalun II\'s capital', '以陶旺阿伦二世之都称之'),
         (SIN, 'alternative', 'Karangasem-Lombok', '卡朗阿森—龙目', '', '', 'Name in Kraan and Creese', '克拉恩与克里斯所用之名'),
         (SIN, 'alternative', 'Karangasem-Sasak', '卡朗阿森—萨萨克', '', '', 'Name in some Dutch and Indonesian accounts', '部分荷兰与印尼记载所用之名')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    if pid:
        d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
EV['gia1771'] = ev('Founding of Puri Agung Gianyar', '吉安雅大宫之建立', 'evt.independence', 1771, 1771, [(GIA, 'party', 'start')],
   'On 19 April 1771 Dewa Manggis Sakti made the new palace at Gianyar the seat of a sovereign kingdom, as heir to the lands of Sukawati (enwiki "Gianyar Regency", the date fixed by the regency regulation of 2004; idwiki). Named by its content.',
   '1771年4月19日德瓦·曼吉斯·沙克蒂以苏卡瓦蒂之地继承人身份，以吉安雅新宫为一自主王国之都（英文维基“吉安雅县”，日期据2004年县条例；印尼文维基）。按内容命名。',
   start_month='4', start_day='19', certainty='probable')
if SW['D3'] == 'a':
    EV['lom1775'] = ev('Division of the Balinese realm in Lombok', '龙目巴厘领地之分立', 'evt.partition', 1775, 1775, [(SIN, 'party', 'start'), (MAT, 'party', 'start'), (KAR, 'affected', '')],
       'After the death of Gusti Wayahan Tegeh (1775), the Karangasem prince who had ruled Lombok since 1740, separate Balinese states developed in western Lombok, by the early 19th century four rivals: Karangasem-Lombok (Singasari, Cakranegara), Pagesangan, Pagutan and Mataram (Kraan 1980, via Austin). Approximate, so circa.',
       '1740年起统治龙目之卡朗阿森王子古斯蒂·瓦亚汉·特格卒（1775年）后，西龙目分立诸巴厘国，19世纪初为四国相争：卡朗阿森—龙目（辛加沙里、查克拉内加拉）、帕格桑安、帕古坦与马打兰（克拉恩1980年，据奥斯汀）。年代为约数。',
       src='austin_sasak', start_precision='circa', certainty='probable')
EV['lom1843'] = ev('Lombok contract with the Netherlands Indies', '龙目与荷属东印度之约', 'evt.treaty', 1843, 1843, [(MAT, 'party', 'end'), (NL, 'party', '')],
   'On 7 June 1843 Huskus Koopman concluded a contract with "the prince of Lombok (Selaparang)" at the Cakranegara palace (KITLV H 896): the Netherlands recognised his rule in Lombok and promised not to interfere in its internal affairs, in return for his sole allegiance, the end of the reef right and an embassy to Batavia every three years; Britain\'s influence from Singapore was shut out (enwiki "Dutch intervention in Lombok and Karangasem").',
   '1843年6月7日胡斯库斯·科普曼于查克拉内加拉宫与“龙目（塞拉帕朗）之王”订约（KITLV H 896）：荷兰承认其对龙目之统治，许不干涉其内政，以换取其唯一效忠、废除搁浅物权及每三年遣使巴达维亚；英国自新加坡之影响遂被排除（英文维基“荷兰干预龙目与卡朗阿森”）。',
   src='kitlv_h896;enwiki', start_month='6', start_day='7', certainty='certain')
if BLA:
    EV['bla1691'] = ev('Blambangan succession war', '布兰邦安继承之争', 'evt.succession', 1691, 1697, [(BLA, 'affected', '')],
       'After Tawangalun II died (1691; the VOC recorded that 271 of his wives followed him in death), his stepson Pangeran Pati, Mancanagara and Sasranegara, and then Mancanapura (Dalem Agung) fought over the throne until Buleleng intervened (1697) (enwiki "Blambangan Kingdom"; "List of monarchs of Java"). Named by its content.',
       '陶旺阿伦二世卒（1691年；荷兰东印度公司载其妻271人殉葬）后，其继子潘格兰·帕蒂、曼查纳加拉与萨斯拉纳加拉，继而曼查纳普拉（达勒姆·阿贡）争位，至布莱伦干预（1697年）（英文维基“布兰邦安王国”；“爪哇君主列表”）。按内容命名。', certainty='probable')
# links to the S137 events
d.link_event(E_C1841, BAD, 'party', 'end', source='nirwasita2022;kitlv_h896',
             note_en='Badung\'s contract of 26 July 1841 (KITLV H 896), the first of Koopman\'s contracts', note_zh='巴东1841年7月26日之约（KITLV H 896），科普曼诸约之首')
for pid in (TAB, GIA, BAN):
    d.link_event(E_C1843, pid, 'party', 'end', source='kitlv_h896;citralekha_badung;um_tawankarang2019')
d.link_event(E_LOMWAR, MAT, 'party', 'start' if SW['D3'] == 'b' else '', source='austin_sasak')
if SIN:
    d.link_event(E_LOMWAR, SIN, 'party', 'end', source='austin_sasak')
if BLA:
    d.link_event(E_BLA1697, BLA, 'affected', 'end', source=W)
d.set_event(E_LOMWAR, source='enwiki;austin_sasak', reason='S138: the courts now in the data named',
            note_en='The Balinese kingdom of Mataram on Lombok defeated its rival Singasari (Karangasem-Lombok) and united the island (1838–1839; Creese 1996: 153, via Austin); Gusti Bagus Karang of Karangasem fell attacking Lombok on Singasari\'s side, and Buleleng\'s king placed his kinsmen on Karangasem\'s throne. The trader George Peacock King, harbour master at Ampenan, was said by Koopman to have started the war (enwiki "Kingdom of Karangasem"; "Dutch intervention in Lombok and Karangasem"; Historia). Named by its content.',
            note_zh='龙目之巴厘马打兰王国败其对手辛加沙里（卡朗阿森—龙目），统一全岛（1838—1839年；克里斯1996年：153，据奥斯汀）；卡朗阿森之古斯蒂·巴古斯·卡朗助辛加沙里攻龙目阵亡，布莱伦王立其族人为卡朗阿森王。科普曼称安佩南港务长、商人乔治·皮科克·金挑起此战（英文维基“卡朗阿森王国”；“荷兰干预龙目与卡朗阿森”；Historia）。按内容命名。')

# ------------------------------------------------------------------ 5. RULERS (enwiki "List of monarchs of Bali" (after Truhart and the babad), "List of monarchs of
#     Java", idwiki "Kerajaan Badung" and "Kerajaan Gianyar", WorldStatesmen for Lombok; about 30 minutes)
def add(pid, en, zh, s='', e='', title='title.raja', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    if not pid:
        return
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    s0, e0 = int(sp_[0]['start']), int(sp_[-1]['end'])
    if e != '' and int(e) > e0:
        nen = (nen + '; ' if nen else '') + f'reigned to {e}; clipped to the span ({e0})'
        nzh = (nzh + '；' if nzh else '') + f'在位至{e}年；截至时段终点（{e0}年）'
        e, ep = e0, ''
    if s != '' and int(s) < s0:
        nen = (nen + '; ' if nen else '') + f'from {s}; clipped to the span ({s0})'
        nzh = (nzh + '；' if nzh else '') + f'自{s}年；截至时段起点（{s0}年）'
        s, sp = s0, ''
    if s != '' and e != '' and int(s) > int(e):
        return
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
# --- Badung (the palaces co-ruling; the Jambe and then the Denpasar line as the seat)
for en, zh, s, e, ti, role, sp, ep, nen, nzh in [
        ('Gusti Jambe Pule', '古斯蒂·詹贝·普勒', 1660, 1683, 'title.raja', 'monarch', 'circa', '', 'Son of Gusti Ngurah Papak (enwiki list); the lords before him (Arya Notor Wandira, son of Shri Magade Nata of Tabanan) are undated (A.2)', '古斯蒂·恩古拉·帕帕克之子（英文维基名录）；此前领主（阿里亚·诺托尔·万迪拉，塔巴南斯里·马加德·纳塔之子）无确年（A.2）'),
        ('Gusti Jambe Merik', '古斯蒂·詹贝·梅里克', 1683, '', 'title.raja', 'monarch', '', 'unknown', 'Son; head of the Jambe line at Puri Ksatria from the division of 1683; his successor Gusti Jambe Ketewel is undated', '其子；1683年分系后为克萨特里亚宫詹贝系之首；继任者古斯蒂·詹贝·克特韦尔无确年'),
        ('Gusti Macan Gading', '古斯蒂·马坎·加丁', 1683, '', 'title.raja', 'monarch', '', 'unknown', 'Son of Gusti Jambe Pule; first raja of the Pamecutan line (co-ruler)', '古斯蒂·詹贝·普勒之子；帕梅丘坦系首任国王（共治）'),
        ('Kyai Anglurah Pamecutan Sakti', '基亚伊·安格鲁拉·帕梅丘坦·沙克蒂', 1718, '', 'title.anglurah', 'monarch', 'floruit', 'unknown', 'Fl. 1718; Pamecutan line (co-ruler); his successors Mur ing Ukiran and Bhija are undated', '1718年在位；帕梅丘坦系（共治）；继任者穆尔·英·乌基兰与比贾无确年'),
        ('Gusti Jambe Tangkeban', '古斯蒂·詹贝·唐克班', 1757, '', 'title.raja', 'monarch', 'circa', 'unknown', 'C. 1757; Jambe line at Puri Ksatria; his son Gusti Jambe Aji is undated', '约1757年；克萨特里亚宫詹贝系；其子古斯蒂·詹贝·阿吉无确年'),
        ('Gusti Jambe Ksatria', '古斯蒂·詹贝·克萨特里亚', '', 1780, 'title.raja', 'monarch', 'unknown', 'circa', 'Last of the Jambe line; Puri Ksatria fell in the struggle for power and passed to Kyai Ngurah Made (Denpasar)', '詹贝系末王；克萨特里亚宫于权力之争中失守，归基亚伊·恩古拉·马德（登巴萨）'),
        ('Gusti Ngurah Made Pamecutan', '古斯蒂·恩古拉·马德·帕梅丘坦', 1780, 1817, 'title.raja', 'monarch', 'circa', '', 'Kyai Ngurah Made, of the Pamecutan house; ruled before 1780 to 1817 (enwiki list); seat at the new Puri Agung Denpasar from 1788; idwiki gives 1788–1813 as "Badung I"', '基亚伊·恩古拉·马德，出帕梅丘坦王室；1780年前至1817年在位（英文维基名录）；1788年起以登巴萨新宫为王都；印尼文维基作“巴东一世”1788—1813年'),
        ('Kyai Agung Gede Raka', '基亚伊·阿贡·格德·拉卡', '', 1813, 'title.raja', 'monarch', 'unknown', '', 'Pamecutan line (co-ruler), after the division of c. 1780', '约1780年分系后之帕梅丘坦系（共治）'),
        ('Kyai Anglurah Pamecutan Mur ing Gedong', '基亚伊·安格鲁拉·帕梅丘坦·穆尔·英·格东', 1813, 1829, 'title.anglurah', 'monarch', '', '', 'Son; Pamecutan line (co-ruler)', '其子；帕梅丘坦系（共治）'),
        ('Gusti Ngurah Made Pamecutan Dewata di Satria', '古斯蒂·恩古拉·马德·帕梅丘坦·德瓦塔·迪·萨特里亚', 1817, 1828, 'title.raja', 'monarch', '', '', 'Son; raja at Denpasar ("the god at Satria", his posthumous name)', '其子；登巴萨之王（“萨特里亚之神”，其身后名）'),
        ('Gusti Ngurah Gede Kesiman', '古斯蒂·恩古拉·格德·克西曼', 1829, 1861, 'title.raja', 'effective_ruler', '', '', 'Son of Gusti Ngurah Made Pamecutan of Denpasar; lord of Kesiman from 1813, dominant in Badung from 1829 (enwiki list: "domination by Kasiman 1829–1861")', '登巴萨之古斯蒂·恩古拉·马德·帕梅丘坦之子；1813年起为克西曼之主，1829年起主宰巴东（英文维基名录：“1829—1861年克西曼主政”）'),
        ('Gusti Ngurah Gede Oka', '古斯蒂·恩古拉·格德·奥卡', 1829, 1842, 'title.raja', 'monarch', '', 'circa', 'Son of Dewata di Satria; titular raja at Denpasar 1829–1842/48', '萨特里亚之神之子；1829—1842/48年为登巴萨名义国王'),
        ('Anak Agung Lanang', '阿纳克·阿贡·拉南', 1829, 1840, 'title.raja', 'monarch', '', '', 'Grandson of Pamecutan Bhija; Pamecutan line (co-ruler)', '帕梅丘坦·比贾之孙；帕梅丘坦系（共治）'),
        ('Kyai Agung Gede Woka Mur ing Madarda', '基亚伊·阿贡·格德·沃卡·穆尔·英·马达尔达', 1840, 1851, 'title.raja', 'monarch', '', '', 'Son; Pamecutan line (co-ruler); signed with the princes of Badung in 1841–1842', '其子；帕梅丘坦系（共治）；1841—1842年与巴东诸王同签')]:
    add(BAD, en, zh, s, e, ti, role=role, sp=sp, ep=ep, nen=nen, nzh=nzh)
# --- Tabanan
for en, zh, s, e, sp, ep, cert, nen, nzh in [
        ('Gusti Ngurah Tabanan', '古斯蒂·恩古拉·塔巴南', 1650, '', 'circa', 'unknown', 'disputed', 'Prabhu Winalwanan; second reign from c. 1650, after his son Gusti Made Pamedekan (1647–c. 1650); the order of the next lords is uncertain', '普拉布·维纳尔瓦南；约1650年起再度在位，其子古斯蒂·马德·帕梅德坎（1647—约1650年）之后；其后诸领主次序不明'),
        ('Prabhu Nisweng Panida', '普拉布·尼斯翁·帕尼达', '', 1654, 'unknown', 'circa', 'disputed', 'Son of Gusti Made Pamedekan; ?–1654?', '古斯蒂·马德·帕梅德坎之子；？—1654年？'),
        ('Gusti Made Dalang', '古斯蒂·马德·达朗', 1654, '', 'circa', 'unknown', 'disputed', 'Brother; from 1654?; the regent Gusti Agung Badeng (late 17th century) is undated', '其弟；1654年？起；摄政古斯蒂·阿贡·巴登（17世纪末）无确年'),
        ('Prabhu Magada Sakti', '普拉布·马加达·沙克蒂', 1700, '', 'floruit', 'unknown', 'probable', 'C. 1700; son of Prabhu Nisweng Panida; his son Anglurah Mur Pamade is undated', '约1700年；普拉布·尼斯翁·帕尼达之子；其子安格鲁拉·穆尔·帕马德无确年'),
        ('Gusti Ngurah Sekar', '古斯蒂·恩古拉·塞卡尔', 1734, '', 'floruit', 'unknown', 'probable', 'Fl. 1734; his son Gusti Ngurah Gede is undated', '1734年在位；其子古斯蒂·恩古拉·格德无确年'),
        ('Gusti Ngurah Made Rai', '古斯蒂·恩古拉·马德·莱', '', 1793, 'unknown', '', 'probable', 'Brother of Gusti Ngurah Gede', '古斯蒂·恩古拉·格德之弟'),
        ('Gusti Ngurah Rai Penebel', '古斯蒂·恩古拉·莱·佩内贝尔', 1793, 1820, '', 'circa', 'probable', 'Brother', '其弟'),
        ('Gusti Ngurah Ubung', '古斯蒂·恩古拉·乌本', 1820, '', 'floruit', 'unknown', 'probable', 'C. 1820; son of Rai Penebel', '约1820年；莱·佩内贝尔之子'),
        ('Gusti Ngurah Agung I', '古斯蒂·恩古拉·阿贡一世', 1820, 1843, 'circa', '', 'probable', 'Grandson of Gusti Ngurah Made Rai; his son Gusti Ngurah Agung II (1843–1903) followed after the contract', '古斯蒂·恩古拉·马德·莱之孙；其子古斯蒂·恩古拉·阿贡二世（1843—1903年）于订约后继位')]:
    add(TAB, en, zh, s, e, sp=sp, ep=ep, cert=cert, nen=nen, nzh=nzh)
# --- Gianyar
for en, zh, s, e, sp, ep, nen, nzh in [
        ('Dewa Manggis IV Jorog', '德瓦·曼吉斯四世·乔罗格', 1771, 1788, '', 'circa', 'Dewa Manggis Sakti (Dewa Manggis Api); son of Dewa Manggis III Bengkel; founded Puri Agung Gianyar', '德瓦·曼吉斯·沙克蒂（德瓦·曼吉斯·阿皮）；德瓦·曼吉斯三世·本克尔之子；建吉安雅大宫'),
        ('Dewa Manggis V di Madya', '德瓦·曼吉斯五世·迪·马迪亚', 1788, 1820, 'circa', 'circa', 'Son', '其子'),
        ('Dewa Manggis VI di Rangki', '德瓦·曼吉斯六世·迪·朗基', 1820, 1847, 'circa', '', 'Son', '其子')]:
    add(GIA, en, zh, s, e, sp=sp, ep=ep, nen=nen, nzh=nzh)
# --- Bangli
add(BAN, 'Dewa Gede Tangkeban I', '德瓦·格德·唐克班一世', BAN_S if SW['D1'] == 'a' else '', 1804, sp='circa' if SW['D1'] == 'a' else 'unknown',
    cert='disputed' if SW['D1'] == 'a' else 'probable', nen='Of Nyalian; ?–1804 (enwiki list)' + ('; accession put at c. 1800 with the span (D1 a)' if SW['D1'] == 'a' else ''), nzh='出尼亚利安；？—1804年（英文维基名录）' + ('；即位随时段定于约1800年（D1 a）' if SW['D1'] == 'a' else ''))
add(BAN, 'Dewa Rai', '德瓦·莱', 1804, 1815, sp='circa', ep='circa')
add(BAN, 'Dewa Gede Tangkeban II', '德瓦·格德·唐克班二世', 1815, 1833, sp='circa', nen='Son of Dewa Gede Tangkeban I', nzh='德瓦·格德·唐克班一世之子')
add(BAN, 'Dewa Gede Tangkeban III', '德瓦·格德·唐克班三世', 1833, 1875, nen='Son; given Buleleng by the Dutch (25 June 1849 – 1854)', nzh='其子；1849年6月25日—1854年受荷兰之命兼治布莱伦')
# --- Mataram (Lombok)
add(MAT, 'Anak Agung Gusti Ngurah Ketut Karangasem', '阿纳克·阿贡·古斯蒂·恩古拉·克图特·卡朗阿森', 1830, 1838, cert='disputed', src='worldstatesmen_idn',
    nen='Raja of Mataram 1830–1838, died 1838 (WorldStatesmen, after Anglurah Ketut Karangasem I and II, the first from c. 1827); Mayura Park says the Mataram king fell in the war of 1839, leaving two sons', nzh='1830—1838年为马打兰王，1838年卒（WorldStatesmen，列于安格鲁拉·克图特·卡朗阿森一世、二世之后，前者约1827年起）；马尤拉园条称马打兰王死于1839年之战，遗二子')
add(MAT, 'Ratu Agung Gusti Ngurah Ketut Karangasem', '拉图·阿贡·古斯蒂·恩古拉·克图特·卡朗阿森', 1839, 1870, src='worldstatesmen_idn;enwiki',
    nen='Raja of Lombok 1839–1870 (WorldStatesmen); granted George Peacock King the harbour of Ampenan after the war (Historia); signed the contract of 7 June 1843; his brother Anak Agung Gede Ngurah Karangasem ruled 1870–1894', nzh='1839—1870年为龙目王（WorldStatesmen）；战后以安佩南港务授乔治·皮科克·金（Historia）；签1843年6月7日之约；其弟阿纳克·阿贡·格德·恩古拉·卡朗阿森1870—1894年在位')
# --- Singasari (Lombok)
if SIN:
    add(SIN, 'Gusti Ngurah Made Karangasem', '古斯蒂·恩古拉·马德·卡朗阿森', 1790, '', sp='floruit', ep='unknown', src='anri_balilombok',
        nen='"Sri Paduka Gusti Ngurah Mady Karang Asem", raja of Siliparang (Selaparang), letter to the governor-general of 1790 (ANRI inventory); probably the Gusti Made Karang Asem whom WorldStatesmen places in 1775', nzh='“斯里·帕杜卡·古斯蒂·恩古拉·马迪·卡朗阿森”，锡利帕朗（塞拉帕朗）王，1790年致总督书（印尼国家档案馆目录）；或即WorldStatesmen置于1775年之古斯蒂·马德·卡朗阿森')
    add(SIN, 'Gusti Gede Jelantik Sasak', '古斯蒂·格德·杰兰蒂克·萨萨克', '', 1827, sp='unknown', cert='disputed', src='worldstatesmen_idn',
        nen='Ruled jointly with Gusti Gede Ngurah Agung Paguyangan to 1827 (WorldStatesmen)', nzh='与古斯蒂·格德·恩古拉·阿贡·帕古扬安共治至1827年（WorldStatesmen）')
    add(SIN, 'Gusti Gede Ngurah Agung Paguyangan', '古斯蒂·格德·恩古拉·阿贡·帕古扬安', '', 1827, sp='unknown', cert='disputed', src='worldstatesmen_idn', nen='Co-ruler to 1827 (WorldStatesmen)', nzh='共治至1827年（WorldStatesmen）')
    add(SIN, 'Gusti Ngurah Made Karangasem', '古斯蒂·恩古拉·马德·卡朗阿森', 1827, 1835, cert='disputed', src='worldstatesmen_idn', nen='First reign (WorldStatesmen); died 1849', nzh='首次在位（WorldStatesmen）；1849年卒')
    add(SIN, 'Gusti Ngurah Bagus Panji Karangasem', '古斯蒂·恩古拉·巴古斯·潘吉·卡朗阿森', 1835, 1838, cert='disputed', src='worldstatesmen_idn', nen='Died 1839 (WorldStatesmen)', nzh='1839年卒（WorldStatesmen）')
    add(SIN, 'Gusti Ngurah Made Karangasem', '古斯蒂·恩古拉·马德·卡朗阿森', 1838, 1839, cert='disputed', src='worldstatesmen_idn', nen='Second reign; the last raja of Singasari, defeated by Mataram (1839)', nzh='再度在位；辛加沙里末王，为马打兰所败（1839年）')
# --- the later Blambangan
if BLA:
    LJ = ' (enwiki "List of monarchs of Java", after Truhart)'
    add(BLA, 'Prabhu Tawangalun II', '普拉布·陶旺阿伦二世', 1645, 1691, 'title.king', alt_en='Mas Senepo; Tawang Alun II Danureja', alt_zh='马斯·塞内波；陶旺阿伦二世·达努雷贾',
        nen='1645–1691' + LJ + '; founded Macan Putih (1665); the VOC recorded his cremation, at which 271 of his 400 wives died', nzh='1645—1691年（英文维基“爪哇君主列表”，据特鲁哈特）；建马坎普提（1665年）；荷兰东印度公司记其火葬，四百妻中271人殉死')
    add(BLA, 'Pangeran Pati', '潘格兰·帕蒂', 1691, 1691, 'title.king', nen='Stepson of Tawangalun II' + LJ, nzh='陶旺阿伦二世之继子（英文维基“爪哇君主列表”，据特鲁哈特）')
    add(BLA, 'Mancanagara', '曼查纳加拉', 1691, 1692, 'title.king', cert='disputed', nen='Briefly, with his brother Sasranegara, in the war with Pangeran Pati' + LJ, nzh='与其弟萨斯拉纳加拉短暂共治，时与潘格兰·帕蒂交战（英文维基“爪哇君主列表”，据特鲁哈特）')
    add(BLA, 'Sasranegara', '萨斯拉纳加拉', 1691, 1692, 'title.king', cert='disputed', nen='Briefly, with his brother Mancanagara' + LJ, nzh='与其兄曼查纳加拉短暂共治（英文维基“爪哇君主列表”，据特鲁哈特）')
    add(BLA, 'Mancanapura', '曼查纳普拉', 1692, 1697, 'title.king', alt_en='Dalem Agung', alt_zh='达勒姆·阿贡', nen='Brother' + LJ + '; Buleleng\'s expedition (1697) set up Pangeran Putra (Danureja), son of Sasranegara', nzh='其弟（英文维基“爪哇君主列表”，据特鲁哈特）；布莱伦远征（1697年）立萨斯拉纳加拉之子潘格兰·普特拉（达努雷贾）')

# ------------------------------------------------------------------ 6. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.denpasar', 'Denpasar', '登巴萨', 'Denpasar', '登巴萨', 'IDN', 'Denpasar', 'Seat of the kings of Badung (Puri Ksatria, Pamecutan; Puri Agung Denpasar from 1788)', '巴东诸王之王都（克萨特里亚宫、帕梅丘坦宫；1788年起登巴萨大宫）')
term('place.tabanan', 'Tabanan', '塔巴南', 'Tabanan', '塔巴南', 'IDN', 'Tabanan (town)', 'Seat of the kings of Tabanan (Singasana)', '塔巴南诸王之王都（辛加萨纳）')
term('place.gianyar', 'Gianyar', '吉安雅', 'Gianyar', '吉安雅', 'IDN', 'Gianyar (town)', 'Seat of the kings of Gianyar (Puri Agung Gianyar, 1771)', '吉安雅诸王之王都（吉安雅大宫，1771年）')
term('place.bangli', 'Bangli', '邦利', 'Bangli', '邦利', 'IDN', 'Bangli (town)', 'Seat of the kings of Bangli (Puri Bangli)', '邦利诸王之王都（邦利宫）')
term('place.mataram_lombok', 'Mataram (Lombok)', '马打兰（龙目）', 'Mataram, West Nusa Tenggara', '马塔兰（西努沙登加拉）', 'IDN', 'Mataram (city)', 'Seat of the Balinese kings of Mataram on Lombok', '龙目马打兰巴厘诸王之王都')
term('place.cakranegara', 'Cakranegara', '查克拉内加拉', 'Cakranegara, Mataram', '查克拉内加拉（马塔兰）', 'IDN', '', 'Palace of Singasari, seat of the Karangasem court of Lombok; rebuilt as the Cakranegara palace of the kings of Lombok (1866). Point entered by hand (the district centre); enwiki redirects to Mataram (city)', '辛加沙里宫，龙目卡朗阿森宫廷之王都；1866年改建为龙目诸王之查克拉内加拉宫。坐标为人工所录（区中心）；英文维基重定向至马塔兰市', lat='-8.5897', lon='116.135')
term('place.macan_putih', 'Macan Putih', '马坎普提', 'Macan Putih, Kabat, Banyuwangi', '马坎普提（卡巴特，外南梦）', 'IDN', '', 'Capital of Blambangan under Tawangalun II (1665–1691), about 10 km from Banyuwangi. Point entered by hand (approximate; the village in Kabat district)', '陶旺阿伦二世时布兰邦安之都（1665—1691年），距外南梦约10公里。坐标为人工所录（约数；卡巴特区之村）', lat='-8.26', lon='114.33')

def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    if not pid:
        return
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)
def span_of(pid):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(sp_[0]['start']), int(sp_[-1]['end'])
NEG = ('A raja ruling through kin, lords (punggawa) and Brahmana priests, with power resting on ritual precedence and alliances (the Balinese negara)', '国王经由宗亲、领主（蓬加瓦）与婆罗门祭司统治，权力系于礼仪地位与联盟（巴厘之“国”）')
NEGB = ('Several palaces of one house ruling together, the senior raja at the seat (the Balinese negara)', '一王室之数宫共治，长房国王居王都（巴厘之“国”）')
NEGL = ('A Balinese raja ruling the Sasak through Balinese lords (punggawa) and the Sasak village heads, with garrisoned forts in the east', '巴厘国王经由巴厘领主（蓬加瓦）与萨萨克村长统治萨萨克人，东部设驻防堡垒')
HIN = ('Balinese Hinduism (Shaivism with Buddhist and ancestral elements); the Brahmana preceptors of the court', '巴厘印度教（湿婆派兼佛教与祖灵成分）；宫廷之婆罗门国师')
for pid, cap, neg in [(BAD, 'place.denpasar', NEGB), (TAB, 'place.tabanan', NEG), (GIA, 'place.gianyar', NEG), (BAN, 'place.bangli', NEG)]:
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *neg, 'probable')
    att(pid, 'capital', cap, 'seat', s_, e_, 'true', *(('The Jambe palace (Puri Ksatria) and Pamecutan to c. 1780, Puri Agung Denpasar from 1788; all within present Denpasar', '至约1780年为詹贝宫（克萨特里亚宫）与帕梅丘坦宫，1788年起为登巴萨大宫；俱在今登巴萨') if pid == BAD else ('', '')))
    att(pid, 'ethnic_group', 'eth.balinese', 'ruling', s_, e_, 'true')
    att(pid, 'language', 'lang.balinese', 'official', s_, e_, 'true')
    att(pid, 'language', 'lang.old_javanese', 'liturgical', s_, e_, 'false', 'Kawi, the language of the court literature (kakawin) and of the priests', '卡威语，宫廷文学（格卡温）与祭司所用', 'probable')
    att(pid, 'religion', 'rel.hinduism', 'official', s_, e_, 'true', *HIN, 'probable')
for pid, caps in [(MAT, [('place.mataram_lombok', MAT_S, 1843)]), (SIN, [('place.cakranegara', 1775, 1839)])]:
    if not pid:
        continue
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *NEGL, 'probable')
    for cap, a, b in caps:
        att(pid, 'capital', cap, 'seat', a, b, 'true')
    att(pid, 'ethnic_group', 'eth.balinese', 'ruling', s_, e_, 'true')
    att(pid, 'ethnic_group', 'eth.sasak', 'majority' if (pid == SIN or s_ < 1839) else 'predominant', s_, e_, 'false', 'The Muslim Sasak, the great majority of Lombok\'s people (530,000 in 1894); the Balinese settled mainly in the west', '穆斯林萨萨克人，占龙目人口之绝大部分（1894年53万）；巴厘人主要居于西部', 'probable')
    att(pid, 'language', 'lang.balinese', 'official', s_, e_, 'true')
    att(pid, 'language', 'lang.sasak', 'majority' if (pid == SIN or s_ < 1839) else 'predominant', s_, e_, 'false', cert='probable')
    att(pid, 'religion', 'rel.hinduism', 'official', s_, e_, 'true', *HIN, 'probable')
    att(pid, 'religion', 'rel.islam', 'majority' if (pid == SIN or s_ < 1839) else 'predominant', s_, e_, 'false', 'Islam of the Sasak (Wetu Telu and orthodox Islam)', '萨萨克人之伊斯兰教（三时教与正统伊斯兰教）', 'probable')
if BLA:
    att(BLA, 'government_type', 'gov.mon', '', 1665, 1697, 'true', 'A Hindu Javanese king (prabhu) ruling the eastern salient through his kin and regents', '印度教爪哇君主（普拉布）经由宗亲与摄政统治东角', 'probable')
    att(BLA, 'capital', 'place.macan_putih', 'seat', 1665, 1697, 'true')
    att(BLA, 'ethnic_group', 'eth.javanese', 'ruling', 1665, 1697, 'true', 'The Javanese of the eastern salient (the later Osing)', '东角之爪哇人（后之奥辛人）', 'probable')
    att(BLA, 'language', 'lang.javanese', 'official', 1665, 1697, 'true', cert='probable')
    att(BLA, 'religion', 'rel.hinduism', 'official', 1665, 1697, 'true', 'The last Hindu kingdom of Java, allied with the Balinese courts', '爪哇最后之印度教王国，与巴厘诸宫结盟', 'probable')
# S137 carried this row to G1c (no eth.sasak term then): Karangasem's Sasak subjects on Lombok, 1740–1775
att(KAR, 'ethnic_group', 'eth.sasak', 'majority', 1740, 1775, 'false', 'The Muslim Sasak of Lombok, ruled by Karangasem\'s lords after the fall of Selaparang (1740) until separate courts formed (after 1775) (S137, carried to S138)', '塞拉帕朗亡（1740年）后至另立诸宫（1775年后）为卡朗阿森领主所治之龙目穆斯林萨萨克人（S137，移至S138）', 'disputed')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    ay, py = min(max(int(ay), int(ph['start'])), pe_), min(max(int(py), int(ph['start'])), pe_)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='enwiki' if am != 'gis' else 'cliopatria;enwiki')
EA = ('estimate', 'enwiki', 'disputed')
G = ('gis', 'cliopatria', 'disputed')
POPS = ('Population: estimate for a Balinese kingdom (one of nine on an island of perhaps 0.5–0.8 million by the 19th century), far below the 3 M threshold (D).', '人口：巴厘一国之估计值（19世纪全岛或50万—80万，分为九国），远低于300万门槛（D）。')
POPL = ('Population: estimate; Lombok had 530,000 people in 1894 (WorldStatesmen), fewer earlier, far below the 3 M threshold (D).', '人口：估计值；1894年龙目53万人（WorldStatesmen），此前更少，远低于300万门槛（D）。')
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
NOTC = ('not in Cliopatria (its "Bali", 1687–1907, is the whole island under the Dewa Agung\'s paramountcy, crosswalked to Klungkung in S137).', 'Cliopatria无此实体（其“巴厘”1687—1907年为德瓦·阿贡宗主下之全岛，S137已对应克隆孔）。')
for pid, a, a_en, a_zh, p in [(BAD, 0.55, 'Area: estimate; the present Badung regency and Denpasar (419 + 128 km²); Mengwi, dominated from 1829, keeps its own house and is not added (§7b); ', '面积：估计值；今巴东县与登巴萨市（419 + 128平方公里）；1829年起受支配之孟威自有王室，不计入（§7b）；', 0.1),
                              (TAB, 0.84, 'Area: estimate; the present Tabanan regency (839 km²); ', '面积：估计值；今塔巴南县（839平方公里）；', 0.12),
                              (GIA, 0.37, 'Area: estimate; the present Gianyar regency (368 km²); ', '面积：估计值；今吉安雅县（368平方公里）；', 0.08),
                              (BAN, 0.52, 'Area: estimate; the present Bangli regency (521 km²); ', '面积：估计值；今邦利县（521平方公里）；', 0.05)]:
    for sid, s, e in ph_rows(pid):
        M(sid, a, s + 10, *EA, p, s + 10, *EA, a_en + NOTC[0] + ' ' + POPS[0], a_zh + NOTC[1] + POPS[1])
for sid, s, e in ph_rows(MAT):
    if SW['D3'] == 'a':
        M(sid, 4.7, 1840, *EA, 0.4, 1840, *EA, 'Area: estimate; the whole of Lombok (4.7 thousand km²) after the union of 1839, the phase\'s peak; before it a court of western Lombok (perhaps 0.6), D either way; not in Cliopatria. ' + POPL[0], '面积：估计值；1839年统一后之龙目全岛（4.7千平方公里），为本阶段峰值；此前为西龙目一宫（或0.6），无论如何为D；Cliopatria无此实体。' + POPL[1])
    else:
        M(sid, 4.7, 1840, *EA, 0.4, 1840, *EA, 'Area: estimate; the whole of Lombok (4.7 thousand km²) after the union of 1839; not in Cliopatria. ' + POPL[0], '面积：估计值；1839年统一后之龙目全岛（4.7千平方公里）；Cliopatria无此实体。' + POPL[1])
if SIN:
    for sid, s, e in ph_rows(SIN):
        M(sid, 1.2, 1800, *EA, 0.15, 1800, *EA, 'Area: estimate; the senior court\'s lands in western and central Lombok (perhaps 1.2 thousand km² of the island\'s 4.7); not in Cliopatria. ' + POPL[0], '面积：估计值；长房宫廷于西、中龙目之地（全岛4.7千平方公里中或1.2）；Cliopatria无此实体。' + POPL[1])
if BLA:
    for sid, s, e in ph_rows(BLA):
        M(sid, 15.735, 1680, *G, 0.2, 1680, *EA, 'Area: Cliopatria\'s "Blambangan Kingdom" (1622–1740), 15.7 thousand km², drawn continuously although Mataram held it from 1639; Tawangalun II\'s realm reached Jember, Lumajang and Situbondo, so disputed (D either way). Population: estimate, far below the 3 M threshold (D).',
          '面积：Cliopatria之“布兰邦安王国”（1622—1740年），15.7千平方公里，虽1639年起马打兰据之而连续绘出；陶旺阿伦二世之疆域及于任抹、卢马姜与锡图本多，故标争议（无论如何为D）。人口：估计值，远低于300万门槛（D）。')

# ------------------------------------------------------------------ 8. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(BAD, GK, 'split_from', start=1660, certainty='probable', source=W, note_en='Independent after Gelgel fell apart (1651)', note_zh='格尔格尔分裂（1651年）后自立')
rel(TAB, GK, 'split_from', start=1651, certainty='probable', source=W, note_en='Independent when Gelgel fell apart (1651)', note_zh='格尔格尔分裂（1651年）时自立')
rel(BAN, GK, 'split_from', start=BAN_S, certainty='disputed', source=W, note_en='The Nyalian house, a branch of the Klungkung house, ruling in its own right', note_zh='尼亚利安王室（克隆孔王室之支）以己名统治')
rel(MEN, BAD, 'vassal_of', start=1829, end=1841, certainty='probable', source=W, note_en='Subordinate to Badung from 1829, keeping its own house (I5 holds; S137)', note_zh='1829年起从属巴东，自有王室（合于I5；S137）')
rel(MAT, KAR, 'split_from', start=MAT_S, certainty='disputed' if SW['D3'] == 'a' else 'probable', source='austin_sasak', note_en='A court of the Karangasem house on Lombok', note_zh='卡朗阿森王室在龙目之宫廷')
rel(SIN, KAR, 'split_from', start=1775, certainty='probable', source='austin_sasak', note_en='Separate from Karangasem-Bali after Gusti Wayahan Tegeh\'s death (1775), keeping close dynastic ties', note_zh='古斯蒂·瓦亚汉·特格卒（1775年）后与巴厘之卡朗阿森分立，仍保持密切王族关系')
rel(SIN, MAT, 'merged_into', start=1839, certainty='probable', source='austin_sasak', note_en='Conquered by Mataram (1839)', note_zh='为马打兰所征服（1839年）')
# No relation between the two Blambangan kingdoms: over 60 years apart and another house (no relation type fits; the span notes say it).

# ------------------------------------------------------------------ 8a. exclusions (§2a): the candidates that do not pass, or cannot yet be read
X = {}
X['jem'] = d.add_exclusion(name_en='Jembrana (the Agung and Mengwi lines)', name_zh='任布拉纳（阿贡系与孟威系）', start=1650, end=1849, start_precision='circa', region_id=SEA, outcome='i5_v1', related_polity_id=BULK, source='enwiki;idwiki;um_tawankarang2019',
    reason_en='S3-G02-G1c (S138): R1 b test. Western Bali was ruled by an Agung line descended from a Gelgel minister (17th century) and from the mid-18th century by princes of Mengwi in Mengwi\'s name; Badung then took it and set the Buginese Kapitan Patimi over it (c. 1805–1808), Buleleng conquered it, appointed its punggawa and made Gusti Putu Sloka raja (1809–1835), and regents followed (enwiki list; idwiki "Kerajaan Jembrana"). Its rulers were installed by the overlords (V1), so it never passes I5 as a kingdom in its own right; the Dutch made it a kingdom by the contract of 30 June 1849 (after R7) and took it under direct rule in 1882. Buleleng\'s measures count it from 1806 (S137).',
    reason_zh='S3-G02-G1c（S138）：R1 b检验。西巴厘先由格尔格尔一大臣之后裔阿贡系统治（17世纪），18世纪中叶起由孟威王子以孟威之名统治；后巴东取之，以布吉人卡皮坦·帕蒂米治之（约1805—1808年），布莱伦征服之，任其蓬加瓦，立古斯蒂·普图·斯洛卡为王（1809—1835年），其后为摄政（英文维基名录；印尼文维基“任布拉纳王国”）。其君由宗主所立（V1），故从未以自主王国合于I5；荷兰于1849年6月30日之约（R7之后）始立为王国，1882年改为直辖。布莱伦之测量自1806年计入之（S137）。')
X['pay'] = d.add_exclusion(name_en='Payangan', name_zh='帕扬安', start=1735, end=1843, start_precision='circa', region_id=SEA, outcome='defer', source='enwiki;citralekha_badung;nirwasita2022',
    reason_en='S3-G02-G1c (S138): R1 b test. A kingdom of the Manggis house in central Bali (enwiki "Gianyar Regency": 1735–1843), counted among the nine kingdoms, a party to the inter-kingdom treaty of 1837 (protected by Klungkung, Gianyar and Bangli) and named in the contract of 24 May 1843 (Citra Lekha), after which it collapsed. No ruler, war or treaty of its own can be dated in the sources read: deferred to the region close (Schulte Nordholt 1996).',
    reason_zh='S3-G02-G1c（S138）：R1 b检验。巴厘中部曼吉斯王室之王国（英文维基“吉安雅县”：1735—1843年），列九国之一，为1837年诸国条约之一方（受克隆孔、吉安雅、邦利保护），并见于1843年5月24日之约（Citra Lekha），其后瓦解。所读资料中无可确年之君主、战争或自主条约：留待区域收尾（舒尔特·诺德霍尔特1996年）。')
X['pgs'] = d.add_exclusion(name_en='Pagesangan and Pagutan (Balinese courts of Lombok)', name_zh='帕格桑安与帕古坦（龙目巴厘宫廷）', start=1775, end=1838, start_precision='circa', region_id=SEA, outcome='i4', source='austin_sasak;worldstatesmen_idn',
    reason_en='S3-G02-G1c (S138): R1 b test. Two of the four Balinese courts of western Lombok after 1775 (Kraan 1980, via Austin), absorbed when Mataram united the island (1838–1839). Known only by name and from a tertiary list of undated rulers (WorldStatesmen; Pagutan to 1840, Pagesangan to 1836): no dated act, war or treaty of their own, so not shown to be polities (I4).',
    reason_zh='S3-G02-G1c（S138）：R1 b检验。1775年后西龙目四巴厘宫廷中之二（克拉恩1980年，据奥斯汀），马打兰统一全岛（1838—1839年）时被并。仅知其名及一份无确年之三手君主名录（WorldStatesmen；帕古坦至1840年，帕格桑安至1836年）：无可确年之自主行为、战争或条约，未能证明其为政权（I4）。')
X['suk'] = d.add_exclusion(name_en='Sukawati', name_zh='苏卡瓦蒂', start=1711, end=1771, start_precision='circa', region_id=SEA, outcome='i1' if SW['D2'] == 'a' else 'defer', source='enwiki;idwiki',
    reason_en='S3-G02-G1c (S138) D2 ' + SW['D2'] + ': R1 b test. The court founded by Dewa Agung Anom, a son of Dewa Agung Jambe I of Klungkung (raja of Sukawati before 1713–1733), with Peliatan and Ubud; it passed by designation of its last raja to Dewa Manggis Sakti of Gianyar (19 April 1771), and its princes then served Gianyar (enwiki list, "Gianyar Regency"; idwiki). ' + ('Recorded i1: a cadet lordship of the Klungkung house, with no war, treaty or other act of its own in the sources read; its lands are counted to Gianyar from 1771.' if SW['D2'] == 'a' else 'Deferred to the region close: whether it acted on its own account cannot be read in the sources available.'),
    reason_zh='S3-G02-G1c（S138）D2 ' + SW['D2'] + '：R1 b检验。克隆孔德瓦·阿贡·詹贝一世之子德瓦·阿贡·阿诺姆所建之宫廷（1713年前—1733年为苏卡瓦蒂王），辖佩利亚坦与乌布；末王指定吉安雅之德瓦·曼吉斯·沙克蒂为继承人（1771年4月19日），其诸王子遂事吉安雅（英文维基名录、“吉安雅县”；印尼文维基）。' + ('记为i1：克隆孔王室之支系领地，所读资料中无其自主之战争、条约或其他行为；其地1771年起计入吉安雅。' if SW['D2'] == 'a' else '留待区域收尾：所见资料不能断其是否自主行事。'))
X['sel'] = d.add_exclusion(name_en='Selaparang (Sasak kingdom of Lombok)', name_zh='塞拉帕朗（龙目萨萨克王国）', start=1645, end=1692, start_precision='circa', region_id=SEA, outcome='defer' if SW['D4'] == 'a' else 'i1', source='enwiki;idwiki;austin_sasak',
    reason_en='S3-G02-G1c (S138) D4 ' + SW['D4'] + ': R1 b test. The Sasak kingdom of eastern Lombok, the centre of Sasak power in the 16th–17th centuries (enwiki "Mataram (city)"). The Dutch reported Lombok under Bali in 1603 and 1630; Gelgel retook Selaparang from rebels on 22 May 1645 (VOC letter-book, 1646, via idwiki); Makassar called its people Gowa\'s vassals until Gowa fell (1667); the VOC made a first treaty with "the Sasak princess of Lombok" in 1674 (enwiki "Lombok"); Karangasem conquered it with the defector Arya Banjar Getas about 1692. ' + ('Deferred to the region close: only 1667–1692 could pass V1–V3, its rulers then are known only from later lontar, and the 1674 treaty and the VOC records (Noorduyn; Kraan 1980) were not read.' if SW['D4'] == 'a' else 'Recorded i1: a dependency of Gelgel and then of Gowa, and its independence after 1667 rests on later lontar only.'),
    reason_zh='S3-G02-G1c（S138）D4 ' + SW['D4'] + '：R1 b检验。龙目东部之萨萨克王国，16—17世纪萨萨克人之政治中心（英文维基“马塔兰市”）。荷兰人1603、1630年报龙目属巴厘；1645年5月22日格尔格尔自叛军手中收复塞拉帕朗（1646年荷兰东印度公司书信簿，据印尼文维基）；望加锡称其民为戈瓦之藩属，至戈瓦亡（1667年）；1674年荷兰东印度公司与“龙目萨萨克公主”订首约（英文维基“龙目”）；约1692年卡朗阿森借叛臣阿里亚·班贾尔·格塔斯之力征服之。' + ('留待区域收尾：唯1667—1692年或合于V1—V3，其时君主仅见于后世棕榈叶文书，1674年之约及荷兰东印度公司档案（努尔代恩；克拉恩1980年）未读。' if SW['D4'] == 'a' else '记为i1：先为格尔格尔、后为戈瓦之附属，1667年后之独立仅据后世棕榈叶文书。'))
if SW['D3'] == 'b':
    X['sin'] = d.add_exclusion(name_en='Singasari (Karangasem court of Lombok)', name_zh='辛加沙里（龙目卡朗阿森宫廷）', start=1775, end=1839, start_precision='circa', region_id=SEA, outcome='defer', source='austin_sasak;anri_balilombok',
        reason_en='S3-G02-G1c (S138) D3 b: the senior Balinese court of Lombok after 1775, whose raja wrote to Batavia in 1790, conquered by Mataram (1839); with Mataram\'s years before 1839, deferred to the region close.',
        reason_zh='S3-G02-G1c（S138）D3 b：1775年后龙目巴厘宫廷之长房，其王1790年致书巴达维亚，1839年为马打兰所征服；与马打兰1839年前之年代同留待区域收尾。')
if BLA:
    d.delete_exclusion('X0345', reason='S138 D5 a: the later Blambangan tested in G1c; 1665–1697 added, the years under the Balinese overlords recorded separately', source=W)
    d.t['retired_ids'][-1]['reason_zh'] = 'S138 D5 a：后期布兰邦安于G1c检验；增1665—1697年，巴厘宗主下诸年另行记录'
    X['bla'] = d.add_exclusion(name_en='Blambangan under the Balinese overlords', name_zh='巴厘宗主下之布兰邦安', start=1697, end=1768, region_id=SEA, outcome='defer', related_polity_id=BLA, source='enwiki',
        reason_en='S3-G02-G1c (S138) D5 a: after Buleleng\'s expedition (1697) the princes of Tawangalun\'s house (Pangeran Putra Danureja 1697–1736, Danuningrat 1736–1763, Pangeran Wilis 1767–1768) ruled under Buleleng and then Mengwi until the VOC conquest (1767–1768) (enwiki "Blambangan Kingdom", "List of monarchs of Java"). Whether the overlords chose them (V1) or led their wars (V3) needs the VOC records (Margana 2007): deferred to the region close.',
        reason_zh='S3-G02-G1c（S138）D5 a：布莱伦远征（1697年）后，陶旺阿伦王室诸王（潘格兰·普特拉·达努雷贾1697—1736年、达努宁拉特1736—1763年、潘格兰·维利斯1767—1768年）先后在布莱伦与孟威之下统治，至荷兰东印度公司征服（1767—1768年）（英文维基“布兰邦安王国”、“爪哇君主列表”）。宗主是否择立其君（V1）或主导其战争（V3），须据荷兰东印度公司档案（马尔加纳2007年）：留待区域收尾。')
else:
    d.set_exclusion('X0345', source=W, reason='S138 D5 b: kept deferred',
                    reason_en=d.exclusion('X0345')['reason_en'] + ' S138 D5 b: tested in G1c and kept deferred: Tawangalun II at Macan Putih (1665–1691) is in the VOC records, but whether the kingdom passed V1–V3 between Mataram\'s withdrawal and the Balinese overlordship (1697) needs Margana 2007.',
                    reason_zh=d.exclusion('X0345')['reason_zh'] + 'S138 D5 b：于G1c检验后仍暂缓：马坎普提之陶旺阿伦二世（1665—1691年）见于荷兰东印度公司档案，然马打兰撤离至巴厘宗主（1697年）间是否合于V1—V3，须据马尔加纳2007年。')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)
# ------------------------------------------------------------------ 10. Cliopatria crosswalk: no entity for these courts (Cliopatria "Bali" is crosswalked to Klungkung, S137;
#     its "Blambangan Kingdom", 1519–1743, is the first kingdom's entity, S136, also drawn over the later years).
if BLA:
    d.set_crosswalk(BLA, 'Blambangan Kingdom', relation='part', wikidata='Q287996', note_en='Cliopatria draws one Blambangan 1519–1743 (crosswalked as same to P01614); the later kingdom 1665–1697 lies within its snapshots', note_zh='Cliopatria绘一布兰邦安（1519—1743年，已对应P01614为same）；后期王国1665—1697年在其快照之内', source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power); the S137 Balinese kingdoms and Blambangan (S136) for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Subak irrigation, wet rice, temple building and smithing: the ordinary technology of the Balinese states.', '苏巴克灌溉、水稻、建庙与锻冶：巴厘诸国之通行技术。')
SOC = g('C', 'Caste order with Brahmana priests; slavery and the sale of slaves abroad; no relief beyond the ordinary.', '种姓秩序与婆罗门祭司；奴隶制及向海外贩奴；赈济未逾常例。')
SOCL = g('C', L + 'customary village and caste obligations.', LZ + '村社与种姓之习惯义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
R = {}
R[BAD] = {1660: LL(g('C', L + 'rice of the southern plain.', LZ + '南部平原之稻米。'), g('C', 'Helped the old Gelgel house against Anglurah Agung.', '助格尔格尔旧王室抗安格鲁拉·阿贡。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'An Arya house ruling in its own right.', '阿里亚王室以己名统治。')),
          1683: LL(g('C', L + 'rice farming and coastal trade.', LZ + '稻作与沿海贸易。'), g('C', L + 'local wars among the palaces.', LZ + '诸宫间之地方战争。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Two palaces of one house ruling side by side.', '一王室两宫并治。')),
          1780: CC(g('C', 'Rice and the port of Kuta.', '稻米与库塔港。'), g('B', 'Badung became the leading power of southern Bali.', '巴东成为南巴厘之首强。'),
                   g('C', 'Puri Agung Denpasar and the court arts.', '登巴萨大宫与宫廷艺术。'), g('C', 'Palace government; a new seat at Denpasar (1788).', '宫廷之治；以登巴萨为新都（1788年）。')),
          1829: CC(g('B', 'Mads Lange\'s Kuta post: Bali\'s rice and slave trade with Singapore.', '马兹·兰格之库塔商站：巴厘与新加坡之稻米、奴隶贸易。'), g('B', 'Dominated Mengwi; strongest of the southern kingdoms.', '支配孟威；南方诸国之最强者。'),
                   g('C', L + 'little new.', LZ + '少有新作。'), g('C', 'Kesiman\'s lord ruling over titular rajas.', '克西曼之主凌驾名义国王。'))}
R[TAB] = {1651: LL(g('C', L + 'rice of the south-west.', LZ + '西南之稻米。'), g('C', L + 'local wars with Badung and Mengwi.', LZ + '与巴东、孟威之地方战争。'),
                   g('C', L + 'remembered in the Babad Arya Tabanan.', LZ + '见于《塔巴南阿里亚纪》。'), g('C', 'The Arya Kenceng house with regents and branch lines.', '阿里亚·肯琼王室与摄政、旁支。')),
          1793: LL(g('C', 'Rice farming under subak.', '苏巴克下之稻作。'), g('C', L + 'local wars.', LZ + '地方战争。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Succession among brothers.', '兄弟相继。')),
          1820: CC(g('C', 'Rice farming under subak.', '苏巴克下之稻作。'), g('C', 'The pasobaya alliance against Klungkung\'s coalition.', '“帕索巴雅”盟以抗克隆孔联军。'),
                   g('C', L + 'little new.', LZ + '少有新作。'), g('C', 'A stable reign to the contract.', '至订约为止之安定统治。'))}
R[GIA] = {1771: LL(g('C', 'Rice of the central plain.', '中部平原之稻米。'), g('B', 'Held its own against Bangli and Klungkung.', '抗邦利与克隆孔而自保。'),
                   g('C', 'The courts of Gianyar, Peliatan and Ubud.', '吉安雅、佩利亚坦与乌布诸宫。'), g('C', 'A new kingdom built on Sukawati\'s inheritance.', '承苏卡瓦蒂遗产而建之新国。')),
          1820: LL(g('C', 'Rice of the central plain.', '中部平原之稻米。'), g('C', 'Wars with Klungkung, Bangli and Mengwi.', '与克隆孔、邦利、孟威交战。'),
                   g('C', L + 'little new.', LZ + '少有新作。'), g('C', 'Alliance with Badung and Tabanan.', '与巴东、塔巴南结盟。'))}
R[BAN] = {(1686 if SW['D1'] == 'b' else 1800): LL(g('C', L + 'highland farming.', LZ + '高地农业。'), g('C', L + 'local wars.', LZ + '地方战争。'),
                   g('C', 'Pura Kehen and the Batur temple network.', '凯亨寺与巴图尔神庙网络。'), g('C', L + 'a line of the Nyalian house.', LZ + '尼亚利安王室之一系。')),
          1815: LL(g('C', L + 'highland farming.', LZ + '高地农业。'), g('C', 'Wars with Gianyar and Buleleng.', '与吉安雅、布莱伦交战。'),
                   g('C', 'Pura Kehen and the Batur temple network.', '凯亨寺与巴图尔神庙网络。'), g('C', 'Pact of 1837 with Klungkung and Gianyar.', '1837年与克隆孔、吉安雅订约。'))}
if SW['D1'] == 'b':
    R[BAN][1804] = LL(g('C', L + 'highland farming.', LZ + '高地农业。'), g('C', L + 'local wars.', LZ + '地方战争。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A ruler from another branch of the house.', '王室另一支之君主。'))
R[MAT] = {MAT_S: CC(g('B', 'Lombok\'s rice exports through Ampenan to Singapore and China.', '龙目稻米经安佩南输往新加坡与中国。'), g('B' if SW['D3'] == 'a' else 'C', 'Defeated Singasari and united Lombok (1839).' if SW['D3'] == 'a' else 'Held the whole island with forts in the east.', '败辛加沙里、统一龙目（1839年）。' if SW['D3'] == 'a' else '以东部堡垒据全岛。'),
                    g('C', 'Balinese court culture and the water palaces of Lombok.', '巴厘宫廷文化与龙目水宫。'), g('C', 'Balinese lords over Sasak villages; unrest in the east.', '巴厘领主治萨萨克村庄；东部不靖。'),
                    soc=g('C', 'Sasak villagers made tax-paying serfs of a Balinese elite.', '萨萨克村民沦为巴厘贵族之纳税农奴。'))}
if SIN:
    R[SIN] = {1775: LL(g('C', 'Rice of western Lombok and the trade of Ampenan.', '西龙目稻米与安佩南贸易。'), g('C', 'Rivalry with the other courts; lost to Mataram (1839).', '与他宫相争；败于马打兰（1839年）。'),
                       g('C', 'Balinese court culture carried to Lombok.', '巴厘宫廷文化传入龙目。'), g('C', 'Joint and changing rule within the house.', '王室内共治与更迭。'))}
if BLA:
    R[BLA] = {1665: CC(g('C', 'Rice and the port of Banyuwangi.', '稻米与外南梦港。'), g('B', 'Recovered the salient to Jember, Lumajang and Situbondo.', '收复东角至任抹、卢马姜与锡图本多。'),
                       g('C', 'The last Hindu court of Java; a great royal cremation.', '爪哇最后之印度教宫廷；盛大之王家火葬。'), g('C', 'A strong king, then a succession war (1691–1697).', '强君之后继以继承之争（1691—1697年）。'),
                       soc=g('C', 'Royal widows burned at the king\'s cremation (271 in 1691).', '王之火葬时寡妇殉死（1691年271人）。'))}
RSRC = {BAD: 'enwiki;nirwasita2022', TAB: W, GIA: 'enwiki;idwiki', BAN: W, MAT: 'enwiki;austin_sasak', SIN: 'austin_sasak;worldstatesmen_idn', BLA: W}
for pid in NEWP:
    for sid, s, e in ph_rows(pid):
        gr = R[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in NEWP:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years in the standard form (S100; Xuhui at the S138 application): the S137 span notes
#     said "Nominally continued to …"; restated as "Nominal end: YEAR (…)." / "名义终止：YEAR年（……）。", and Buleleng's (Panji Sakti) dependent years labelled.
NOM = {
    'P01615': [("Nominally continued to the puputan of 18 April 1908: the 1841–1843 contracts were contested, three expeditions followed (1846–1849), Dewa Agung Istri Kanya's night attack at Kusamba killed General Michiels (1849), and the treaty of 1849 left the south Balinese kingdoms autonomous under nominal Dutch suzerainty.",
                "Nominal end: 1908 (the puputan of Klungkung, 18 April 1908; the 1841–1843 contracts were contested, three expeditions followed (1846–1849), Dewa Agung Istri Kanya's night attack at Kusamba killed General Michiels (1849), and the treaty of 1849 left the south Balinese kingdoms autonomous under nominal Dutch suzerainty)."),
               ("名义上延续至1908年4月18日之“普普坦”：1841—1843年诸约有争议，继以三次远征（1846—1849年），1849年德瓦·阿贡·伊斯特里·卡尼亚于库萨巴夜袭杀米希尔斯将军，1849年条约使南巴厘诸国在荷兰名义宗主权下自治。",
                "名义终止：1908年（1908年4月18日克隆孔之“普普坦”；1841—1843年诸约有争议，继以三次远征（1846—1849年），1849年德瓦·阿贡·伊斯特里·卡尼亚于库萨巴夜袭杀米希尔斯将军，1849年条约使南巴厘诸国在荷兰名义宗主权下自治）。")],
    'P01616': [("Nominally continued to 1849: after a shipwreck in 1844 Karangasem and Buleleng would not honour the contracts; they swore allegiance after the expedition of 1846 but resisted again, and in 1849 the raja died in a puputan when Lombok's troops, allied with the Dutch, took Karangasem, which passed to the raja of Mataram (Lombok).",
                "Nominal end: 1849 (the raja died in a puputan when Lombok's troops, allied with the Dutch, took Karangasem, which passed to the raja of Mataram (Lombok); after a shipwreck in 1844 Karangasem and Buleleng had not honoured the contracts, and they swore allegiance after the expedition of 1846 but resisted again)."),
               ("名义上延续至1849年：1844年船难后卡朗阿森与布莱伦不履约；1846年远征后宣誓效忠而复抗，1849年龙目军助荷兰取卡朗阿森，国王行“普普坦”而死，其国归龙目马打兰之王。",
                "名义终止：1849年（龙目军助荷兰取卡朗阿森，国王行“普普坦”而死，其国归龙目马打兰之王；1844年船难后卡朗阿森与布莱伦不履约，1846年远征后宣誓效忠而复抗）。")],
    'P01617': [("Nominally continued to 1891, when Badung, Tabanan, Gianyar and Klungkung destroyed it.",
                "Nominal end: 1891 (Badung, Tabanan, Gianyar and Klungkung destroyed Mengwi and divided its lands)."),
               ("名义上延续至1891年，为巴东、塔巴南、吉安雅与克隆孔所灭。",
                "名义终止：1891年（巴东、塔巴南、吉安雅与克隆孔灭孟威而分其地）。")],
    'P01619': [("Nominally continued to 1849: the patih Gusti Ketut Jelantik refused to honour it, the Dutch expeditions of 1846 and 1848 followed, and in 1849 Jagaraga fell (the first puputan the Dutch saw), the raja and Jelantik were killed in flight, and the Dutch took Buleleng (a controleur at Singaraja from 1855).",
                "Nominal end: 1849 (Jagaraga fell, the first puputan the Dutch saw, the raja and Jelantik were killed in flight, and the Dutch took Buleleng, with a controleur at Singaraja from 1855; the patih Gusti Ketut Jelantik had refused to honour the contract, and the Dutch expeditions of 1846 and 1848 followed)."),
               ("名义上延续至1849年：宰相古斯蒂·克图特·杰兰蒂克拒不履约，继以1846、1848年荷兰远征；1849年贾加拉加陷落（荷兰人所见首次“普普坦”），国王与杰兰蒂克出逃被杀，荷兰取布莱伦（1855年起于新加拉惹设监督官）。",
                "名义终止：1849年（贾加拉加陷落，为荷兰人所见首次“普普坦”，国王与杰兰蒂克出逃被杀，荷兰取布莱伦，1855年起于新加拉惹设监督官；宰相古斯蒂·克图特·杰兰蒂克曾拒不履约，继以1846、1848年荷兰远征）。")],
    'P01618': [("Karangasem placed its own prince, Anak Agung Rai, on the throne before 1806. ",
                "Karangasem placed its own prince, Anak Agung Rai, on the throne before 1806. Nominal end: c. 1806 (the Panji princes held Singaraja as Karangasem's dependants until Karangasem's branch took the throne). "),
               ("1806年前卡朗阿森立其王子阿纳克·阿贡·莱为王。",
                "1806年前卡朗阿森立其王子阿纳克·阿贡·莱为王。名义终止：约1806年（潘吉诸王子以卡朗阿森附庸身份据新加拉惹，至卡朗阿森支系即位）。")],
}
for pid_, ((a_en, b_en), (a_zh, b_zh)) in NOM.items():
    sp_ = d.spans(pid_)[0]
    if a_en not in sp_['note_en'] or a_zh not in sp_['note_zh']:
        continue   # not applicable under this S137 state (e.g. another S137 switch)
    d.set_span(pid_, int(sp_['span_no']), source=sp_['source'], note_en=sp_['note_en'].replace(a_en, b_en), note_zh=sp_['note_zh'].replace(a_zh, b_zh))

d.save()
print('S138: switches', SW, 'new', NEW, 'exclusions', X)
