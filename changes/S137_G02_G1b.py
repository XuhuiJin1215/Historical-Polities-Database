"""S137 — S3-G02-G1b: Bali 1478–1908 — the second part of the Southeast Asia gap-filling batch G1.
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S137-G02-G1b.md. Template: changes/S136_G02_G1a.py.

G1b is split again for size (S119 gap-batch rule: about 15–20 phases and 40–60 ruler rows): G1b (this script) takes the
four kingdoms of the S128 plan (Gelgel–Klungkung, Karangasem, Buleleng, Mengwi) and decides R7 for the Balinese contracts
once; G1c takes the kingdoms R1 b asks us to test (Badung, Tabanan, Gianyar, Bangli, Jembrana; Payangan and Sukawati),
Lombok (Selaparang, the Balinese kingdoms of Lombok and Mataram–Cakranegara) and the later Blambangan (X0345); Maluku and
Sulawesi move from G1c to G1d.

Adds (S128 plan, R1 b: negeri tested singly; no existing polity in this batch):
  Bali Kingdom (Gelgel and Klungkung) (C087), Kingdom of Karangasem (C088), Kingdom of Mengwi (C090),
  Kingdom of Buleleng (C089) — one or two polities under D4.

Switches (recommendation first; see the report):
  D1 R7 and the Dutch contracts (standards v1.42 R7):
      'a' literal (R7 as written): each kingdom ends with its first contract that recognised its lands as possessions of the
          Netherlands Indies (Klungkung 6 December 1841; Karangasem 1 May, Buleleng 8 May, Mengwi 24 May 1843).
    | 'b' the treaties of 1849: the contracts of 1841–1843 were never honoured and had to be re-imposed by three
          expeditions; the treaties that settled the war (June–July 1849) are counted instead (all four end in 1849:
          Buleleng and Karangasem by conquest, Klungkung and Mengwi by the settlement). Needs a standards amendment (v1.44).
    | 'c' effective control: ends at conquest (Buleleng and Karangasem 1849, Mengwi 1891 by its neighbours, Klungkung at
          the puputan of 1908); the treaties that left internal rule untouched are treated as nominal suzerainty.
          Needs a larger standards amendment (v1.44), which would reopen the Stage 2 readings of Jambi, Siak and Maguindanao.
  D2 Gelgel's start (independence from Majapahit):
      'a' c. 1478: when Girindrawardhana took Trowulan (1478), the Majapahit court ceased to act as overlord, as for Demak
          (S136 D1 a); Bali "became independent at the end of the 15th or beginning of the 16th century" (enwiki).
    | 'b' 1527: the fall of Daha, the end of Majapahit (enwiki "List of monarchs of Bali": vassalage 1343–1527).
  D3 Gelgel and Klungkung:
      'a' one polity: Anglurah Agung's usurpation at Gelgel (1656–1686) is an internal takeover (R2, a phase) and the old house
          returned at Klungkung in 1686 (Dewa Agung Jambe I, son of Dalem Di Made).
    | 'b' two polities: Klungkung (1686–) is a new polity — new seat, new title (Dewa Agung for Dalem) and a realm reduced to
          its own district; Gelgel ends in 1686.
  D4 Buleleng and the Karangasem dynasty:
      'a' two polities: Buleleng under the Panji Sakti dynasty (c. 1660–1780, conquered by Karangasem: R2 external) and
          Buleleng under the autonomous branch of the Karangasem dynasty (1806–); 1780–1806 under Karangasem.
    | 'b' one polity: the kingdom and its seat at Singaraja continued, so 1780–1806 is a dependency gap (§3.3a) and the new
          house a phase.

Run from the repo root:  python changes/S137_G02_G1b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S137_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
assert SW['D1'] in 'abc' and SW['D2'] in 'ab' and SW['D3'] in 'ab' and SW['D4'] in 'ab', SW
d = Data('.', session='S137')
DATE = '2026-11-13'
W = 'enwiki'
MAJ, BLA, NL = 'P00616', 'P01614', 'P00950'
SEA = 'reg.southeast_asia'
D1 = SW['D1']

# ------------------------------------------------------------------ sources
for args in [
        ('teeuwen_baliwars', 'Dirk Teeuwen, "The Bali-Dutch Wars, 1846–1849" (Indonesia-Dutch colonial heritage, PDF)', 'https://www.indonesia-dutchcolonialheritage.nl/BaliHistory/Bali%20Wars%201846-49.pdf', DATE,
         'Read through a summary and search extracts: in the contracts of 1843 the rajas recognised that their lands were possessions of the Dutch colonial government and gave up their reef rights; after a shipwreck in 1844 Buleleng and Karangasem would not honour them; the 1846 settlement (garrison of 200 near Buleleng); the treaties of June 1849: Dutch authority acknowledged, no relations with other foreign nations, no Dutch occupation or interference in internal affairs; the raja of Mataram (Lombok) made raja of Karangasem, the raja of Bangli of Buleleng'),
        ('um_tawankarang2019', '"Tawan karang dalam perpolitikan kolonial Belanda dengan raja-raja Bali berdasarkan surat-surat kontrak abad ke-19", Jurnal Sejarah dan Budaya 13:2 (2019), 217–227 (Universitas Negeri Malang)', 'https://journal2.um.ac.id/index.php/sejarah-dan-budaya/article/view/10586/0', DATE,
         'Read through a search extract of its archive list (ANRI): contracts with Badung 28 November 1842, Karangasem 1 May 1843, Buleleng 8 May 1843, Tabanan 22 June 1843, Bangli 25 June 1849, Jembrana 30 June 1849, Gianyar and Klungkung 13 July 1849'),
        ('nirwasita2022', 'Tjokorda Istri Agung Rai Sintha Devi, Dewa Made Alit and I Nyoman Bayu Pramartha, "Intervensi Pemerintah Hindia Belanda terhadap Kerajaan Klungkung tahun 1841–1849", Jurnal Nirwasita 3:2 (2022), 126–143', 'https://ojs.mahadewa.ac.id/index.php/nirwasita/article/download/2240/1652', DATE,
         'Read through search extracts with a companion article (Social Studies, Mahadewa): Huskus Koopman\'s missions from 27 April 1840; contracts with Badung (26 July 1841) and Klungkung (6 December 1841, Klungkung hoping for help to regain Lombok); the seven-article contract signed at the Klungkung palace on 24 May 1843 on the abolition of the reef right'),
        ('citralekha_badung', 'Inna Mirawati, article on the resistance of the Badung kingdom against the Dutch, Citra Lekha (Universitas Diponegoro)', 'https://ejournal.undip.ac.id/index.php/cilekha/article/download/6875/5634', DATE,
         'Read through a search extract: the agreement signed on 24 May 1843 between the Netherlands Indies government and seven Balinese kingdoms (Klungkung, Karangasem, Buleleng, Gianyar, Bangli, Payangan and Mengwi) included the abolition of the reef right (tawan karang)'),
        ('onzeeeuw1909', 'Onze Eeuw 9 (1909), article on Bali (DBNL)', 'https://dbnl.org/tekst/_onz001190901_01/_onz001190901_01_0091.php', DATE,
         'Read through a search extract: in 1841 contracts were concluded with the Balinese princes by which the supremacy of the Netherlands was recognised'),
        ('cornell_siam_bali', '"A Nineteenth-Century Siamese Account of Bali, with Introduction and Notes", Indonesia (Cornell Southeast Asia Program)', 'https://ecommons.cornell.edu/server/api/core/bitstreams/936db2e9-e66d-4972-8f3a-4b3bfe202809/content', DATE,
         'Read through a search extract of the introduction: the 1846 expedition against Buleleng was the culmination of threats beginning in earnest in 1841, to force the Balinese to accept permanent Dutch suzerainty and refuse posts to other foreign powers; most rajas had signed treaties of friendship that did not give sufficient control')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
CSRC = 'enwiki;um_tawankarang2019;nirwasita2022;teeuwen_baliwars'

# ------------------------------------------------------------------ the end years under D1
GK_S = 1478 if SW['D2'] == 'a' else 1527
END = {'a': dict(gk=1841, kar=1843, bul=1843, men=1843),
       'b': dict(gk=1849, kar=1849, bul=1849, men=1849),
       'c': dict(gk=1908, kar=1849, bul=1849, men=1891)}[D1]

def r7(key):
    """End sentence of a span under D1, (en, zh)."""
    if D1 == 'a':
        t = {'gk': ('Ends in 1841 (R7, standards v1.42, read literally; S137 D1 a): by the contract of 6 December 1841 the Dewa Agung recognised the supremacy of the Netherlands (Onze Eeuw 1909), which Klungkung hoped would bring Dutch help to regain Lombok; the seven-article contract signed at the palace on 24 May 1843 abolished the reef right. Nominally continued to the puputan of 18 April 1908: the 1841–1843 contracts were contested, three expeditions followed (1846–1849), Dewa Agung Istri Kanya\'s night attack at Kusamba killed General Michiels (1849), and the treaty of 1849 left the south Balinese kingdoms autonomous under nominal Dutch suzerainty. ',
                        '止于1841年（R7，标准v1.42，按字面；S137 D1 a）：1841年12月6日之约中德瓦·阿贡承认荷兰之宗主权（《我们的世纪》1909年），克隆孔冀以此得荷兰之助收复龙目；1843年5月24日于王宫所签七条之约废除“搁浅物权”。名义上延续至1908年4月18日之“普普坦”：1841—1843年诸约有争议，继以三次远征（1846—1849年），1849年德瓦·阿贡·伊斯特里·卡尼亚于库萨巴夜袭杀米希尔斯将军，1849年条约使南巴厘诸国在荷兰名义宗主权下自治。'),
             'kar': ('Ends in 1843 (R7 read literally; S137 D1 a): by the contract of 1 May 1843 the raja recognised his lands as possessions of the Netherlands Indies and gave up the reef right (ANRI list; Teeuwen). Nominally continued to 1849: after a shipwreck in 1844 Karangasem and Buleleng would not honour the contracts; they swore allegiance after the expedition of 1846 but resisted again, and in 1849 the raja died in a puputan when Lombok\'s troops, allied with the Dutch, took Karangasem, which passed to the raja of Mataram (Lombok). ',
                     '止于1843年（R7按字面；S137 D1 a）：1843年5月1日之约中国王承认其地为荷属东印度之属地并放弃搁浅物权（印尼国家档案馆目录；特温）。名义上延续至1849年：1844年船难后卡朗阿森与布莱伦不履约；1846年远征后宣誓效忠而复抗，1849年龙目军助荷兰取卡朗阿森，国王行“普普坦”而死，其国归龙目马打兰之王。'),
             'bul': ('Ends in 1843 (R7 read literally; S137 D1 a): by the contract of 8 May 1843 the raja recognised his lands as possessions of the Netherlands Indies and gave up the reef right (ANRI list; Teeuwen). Nominally continued to 1849: the patih Gusti Ketut Jelantik refused to honour it, the Dutch expeditions of 1846 and 1848 followed, and in 1849 Jagaraga fell (the first puputan the Dutch saw), the raja and Jelantik were killed in flight, and the Dutch took Buleleng (a controleur at Singaraja from 1855). ',
                     '止于1843年（R7按字面；S137 D1 a）：1843年5月8日之约中国王承认其地为荷属东印度之属地并放弃搁浅物权（印尼国家档案馆目录；特温）。名义上延续至1849年：宰相古斯蒂·克图特·杰兰蒂克拒不履约，继以1846、1848年荷兰远征；1849年贾加拉加陷落（荷兰人所见首次“普普坦”），国王与杰兰蒂克出逃被杀，荷兰取布莱伦（1855年起于新加拉惹设监督官）。'),
             'men': ('Ends in 1843 (R7 read literally; S137 D1 a): Mengwi was among the seven kingdoms named in the contract signed at the Klungkung palace on 24 May 1843 (Citra Lekha; Nirwasita 2022), which recognised Dutch authority and abolished the reef right; its own contract is not in the ANRI list read, so certainty probable. Nominally continued to 1891, when Badung, Tabanan, Gianyar and Klungkung destroyed it. ',
                     '止于1843年（R7按字面；S137 D1 a）：1843年5月24日于克隆孔王宫所签之约列有七国，孟威在其中（Citra Lekha；Nirwasita 2022），承认荷兰权威并废除搁浅物权；所读印尼国家档案馆目录无其专约，故确定性为probable。名义上延续至1891年，为巴东、塔巴南、吉安雅与克隆孔所灭。')}
        return t[key]
    if D1 == 'b' or key in ('kar', 'bul'):
        t = {'gk': ('Ends in 1849 (S137 D1 b: the treaty that settled the war counts, the contracts of 1841–1843 having been contested; standards amendment v1.44): after Dewa Agung Istri Kanya\'s night attack at Kusamba killed General Michiels, Klungkung signed the treaty of 13 July 1849 (ANRI list), acknowledging Dutch authority and renouncing relations with other foreign nations, with the Dutch promising not to occupy its land or interfere in its affairs (Teeuwen). Nominally continued to the puputan of 18 April 1908. ',
                        '止于1849年（S137 D1 b：以结束战争之条约为准，1841—1843年诸约有争议；标准修订v1.44）：德瓦·阿贡·伊斯特里·卡尼亚于库萨巴夜袭杀米希尔斯将军后，克隆孔于1849年7月13日签约（印尼国家档案馆目录），承认荷兰权威、放弃与其他外国之关系，荷兰许诺不占其地、不干其内政（特温）。名义上延续至1908年4月18日之“普普坦”。'),
             'kar': ('Ends in 1849' + (' (S137 D1 c: effective control; standards amendment v1.44)' if D1 == 'c' else ' (S137 D1 b; standards amendment v1.44)') + ': the contract of 1 May 1843 (ANRI list) was not honoured after 1844; when Lombok\'s troops, allied with the Dutch, took Karangasem in 1849 the raja died in a puputan, and the realm passed to the raja of Mataram (Lombok), who installed vassal rulers (I5 V1) (Teeuwen; enwiki). ',
                     '止于1849年' + ('（S137 D1 c：以实际控制为准；标准修订v1.44）' if D1 == 'c' else '（S137 D1 b；标准修订v1.44）') + '：1843年5月1日之约（印尼国家档案馆目录）1844年后未履行；1849年龙目军助荷兰取卡朗阿森，国王行“普普坦”而死，其国归龙目马打兰之王，由其立藩属君主（I5 V1）（特温；英文维基）。'),
             'bul': ('Ends in 1849' + (' (S137 D1 c: effective control; standards amendment v1.44)' if D1 == 'c' else ' (S137 D1 b; standards amendment v1.44)') + ': the contract of 8 May 1843 (ANRI list) was refused by the patih Gusti Ketut Jelantik; after the expeditions of 1846 and 1848, Jagaraga fell in April 1849 (the first puputan the Dutch saw), the raja and Jelantik were killed in flight, and the Dutch took Buleleng, placing it under the raja of Bangli (a controleur at Singaraja from 1855) (Teeuwen; enwiki). ',
                     '止于1849年' + ('（S137 D1 c：以实际控制为准；标准修订v1.44）' if D1 == 'c' else '（S137 D1 b；标准修订v1.44）') + '：1843年5月8日之约（印尼国家档案馆目录）为宰相古斯蒂·克图特·杰兰蒂克所拒；经1846、1848年远征，1849年4月贾加拉加陷落（荷兰人所见首次“普普坦”），国王与杰兰蒂克出逃被杀，荷兰取布莱伦，交邦利之王管辖（1855年起于新加拉惹设监督官）（特温；英文维基）。'),
             'men': ('Ends in 1849 (S137 D1 b; standards amendment v1.44): the war of 1849 was settled by the treaties made at Badung (15 June) and Klungkung (13 July), which acknowledged Dutch authority and barred relations with other foreign nations; Mengwi\'s own treaty is not in the ANRI list read, so certainty probable. Nominally continued to 1891, when its neighbours destroyed it. ',
                     '止于1849年（S137 D1 b；标准修订v1.44）：1849年之战以巴东（6月15日）与克隆孔（7月13日）之约了结，承认荷兰权威、禁与其他外国往来；所读印尼国家档案馆目录无孟威专约，故确定性为probable。名义上延续至1891年，为邻国所灭。')}
        return t[key]
    t = {'gk': ('Ends at the puputan of 18 April 1908 (S137 D1 c: effective control; standards amendment v1.44): the contracts of 1841–1843 and the treaty of 13 July 1849 left Klungkung its own government under nominal Dutch suzerainty; when the Dutch imposed their opium monopoly, the Dewa Agung closed the opium store, Gelgel attacked the Dutch post, and Dewa Agung Jambe II and about 200 followers died in a puputan before the palace (enwiki). ',
                    '止于1908年4月18日之“普普坦”（S137 D1 c：以实际控制为准；标准修订v1.44）：1841—1843年诸约及1849年7月13日条约使克隆孔在荷兰名义宗主权下自治；荷兰强推鸦片专卖，德瓦·阿贡关闭鸦片仓，格尔格尔袭荷兰哨所，德瓦·阿贡·詹贝二世与约200随从于宫前行“普普坦”而死（英文维基）。'),
         'men': ('Ends in 1891 (S137 D1 c: effective control; standards amendment v1.44): Badung, with Tabanan, Gianyar and Klungkung, conquered Mengwi and divided its lands (enwiki "Kingdom of Mengwi"); the 1843 contract had left it its own government. ',
                 '止于1891年（S137 D1 c：以实际控制为准；标准修订v1.44）：巴东联合塔巴南、吉安雅与克隆孔征服孟威，瓜分其地（英文维基“孟威王国”）；1843年之约未夺其自治。')}
    return t[key]

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
# ------------------------------------------------------------------ 1a. phases (§1a), defined before the adds

G1 = [P(GK_S, 1558, 'Dalem Ketut and Dalem Baturenggong', '达勒姆·克图特与达勒姆·巴图仁贡',
        ('From Bali\'s independence from Majapahit (c. 1478)' if SW['D2'] == 'a' else 'From the fall of Daha (1527)') + ': the seat at Gelgel, Nirartha\'s religious reform at Baturenggong\'s court, Lombok, western Sumbawa and Blambangan as tributaries, until the rebellion of Batan Jeruk (1558).',
        ('自巴厘脱离满者伯夷独立（约1478年）起' if SW['D2'] == 'a' else '自达哈陷落（1527年）起') + '：都格尔格尔，巴图仁贡朝中尼拉尔塔之宗教改革，以龙目、西松巴哇与布兰邦安为朝贡国，至巴坦·杰鲁克之乱（1558年）止。'),
      P(1558, 1623, 'Dalem Bekung and Dalem Seganing', '达勒姆·贝昆与达勒姆·塞加宁',
        'From the rebellion of Batan Jeruk (1558): the second rebellion (1578), the defeat by Pasuruan and the loss of Blambangan (1597), the first Dutch visits (1597, 1601) and Seganing\'s long reign, until his death (1623).',
        '自巴坦·杰鲁克之乱（1558年）起：第二次叛乱（1578年），败于岩望、失布兰邦安（1597年），荷兰人来访（1597、1601年），塞加宁长期在位，至其卒（1623年）止。'),
      P(1623, 1651, 'Dalem Di Made', '达勒姆·迪·马德',
        'From Dalem Di Made\'s accession (1623): Makassar\'s advance into Sumbawa and Lombok, the failed expedition to Java and the war with Mataram over Blambangan (1635–1647), Mataram\'s invasion of Bali (1639), until the fragmentation of Gelgel (1651).',
        '自达勒姆·迪·马德即位（1623年）起：望加锡进入松巴哇与龙目，远征爪哇失利，与马打兰争布兰邦安之战（1635—1647年），马打兰入侵巴厘（1639年），至格尔格尔分裂（1651年）止。'),
      P(1651, 1656, 'Dewa Cawu and the civil war', '德瓦·恰武与内战',
        'Short phase: the change of house that followed is a mandatory boundary (Ph2 b). From the fragmentation of Gelgel (1651): Dewa Cawu\'s brief reign and the internal wars, until Anglurah Agung was announced to Batavia as ruler (1656).',
        '短阶段：其后之王室更替为强制界线（Ph2 b）。自格尔格尔分裂（1651年）起：德瓦·恰武短暂在位与内战，至安格鲁拉·阿贡以君主身份通告巴达维亚（1656年）止。'),
      P(1656, 1686, 'Anglurah Agung', '安格鲁拉·阿贡',
        'From Anglurah Agung\'s rule at Gelgel (announced to Batavia in 1656; R2, an internal takeover by the chief minister): the regional lords independent, the VOC contacts of 1665–1667, until he fell in battle (1686).',
        '自安格鲁拉·阿贡据格尔格尔（1656年通告巴达维亚；R2，首相内部夺权）起：各地领主自立，1665—1667年与荷兰东印度公司往来，至其战死（1686年）止。')]
KL_PH = [P(1686, 1736, 'Dewa Agung Jambe I and Dewa Agung Gede', '德瓦·阿贡·詹贝一世与德瓦·阿贡·格德',
           'From the death of Anglurah Agung and the new palace at Klungkung (1686): the old house restored with the title Dewa Agung, the kakawin Parthayana at Surawirya\'s court, until Dewa Agung Made\'s accession (1736).',
           '自安格鲁拉·阿贡战死、克隆孔新宫落成（1686年）起：旧王室以德瓦·阿贡之号复位，苏拉维里亚朝之格卡温《帕尔塔亚纳》，至德瓦·阿贡·马德即位（1736年）止。'),
         P(1736, 1790, 'Dewa Agung Made and Dewa Agung Sakti', '德瓦·阿贡·马德与德瓦·阿贡·沙克蒂',
           'From Dewa Agung Made\'s accession (1736): the war with Gelgel\'s side branch and Karangasem, the reign of Dewa Agung Sakti, until his deposition, when Karangasem placed Dewa Agung Putra I on the throne (c. 1790).',
           '自德瓦·阿贡·马德即位（1736年）起：与格尔格尔旁支及卡朗阿森之战，德瓦·阿贡·沙克蒂在位，至其被废、卡朗阿森立德瓦·阿贡·普特拉一世（约1790年）止。')]
if D1 == 'a':
    KL_PH.append(P(1790, 1841, 'Dewa Agung Putra I and Putra II', '德瓦·阿贡·普特拉一世与二世',
                   'From Dewa Agung Putra I\'s accession (c. 1790): the palace at Kusamba, the regency of Gusti Ayu Karang (1809–1814), Putra II with Dewa Agung Istri Kanya and the Dutch commissioner\'s missions, until the contract of 1841.',
                   '自德瓦·阿贡·普特拉一世即位（约1790年）起：库萨巴之宫，古斯蒂·阿尤·卡朗摄政（1809—1814年），普特拉二世与德瓦·阿贡·伊斯特里·卡尼亚及荷兰专员之出使，至1841年之约止。'))
else:
    KL_PH.append(P(1790, 1849, 'Dewa Agung Putra I and Putra II', '德瓦·阿贡·普特拉一世与二世',
                   'From Dewa Agung Putra I\'s accession (c. 1790): the palace at Kusamba, the regency of Gusti Ayu Karang (1809–1814), Putra II with Dewa Agung Istri Kanya, the contracts of 1841–1843 and the war of 1849, until the treaty of 1849.',
                   '自德瓦·阿贡·普特拉一世即位（约1790年）起：库萨巴之宫，古斯蒂·阿尤·卡朗摄政（1809—1814年），普特拉二世与德瓦·阿贡·伊斯特里·卡尼亚，1841—1843年诸约与1849年之战，至1849年条约止。'))
    if D1 == 'c':
        KL_PH.append(P(1849, 1908, 'Under nominal Dutch suzerainty', '荷兰名义宗主权下',
                       'From the treaty of 1849: Dewa Agung Putra III, the wars among the south Balinese kingdoms and the destruction of Mengwi (1891), Dewa Agung Jambe II, until the puputan of Klungkung (1908).',
                       '自1849年条约起：德瓦·阿贡·普特拉三世，南巴厘诸国之战与孟威之亡（1891年），德瓦·阿贡·詹贝二世，至克隆孔“普普坦”（1908年）止。'))
GK_PHASES = G1 + KL_PH if SW['D3'] == 'a' else G1

KAR_PH = [P(1651, 1692, 'The Anglurah of Karangasem', '卡朗阿森之安格鲁拉',
            'From the fragmentation of Gelgel (c. 1651): the Batan Jeruk line ruling eastern Bali in its own right (Anglurah Ketut Karang, Nengah Karangasem), until the conquest of western Lombok (1692).',
            '自格尔格尔分裂（约1651年）起：巴坦·杰鲁克世系以己名统治东巴厘（安格鲁拉·克图特·卡朗、能雅·卡朗阿森），至征服西龙目（1692年）止。'),
          P(1692, 1775, 'Karangasem and Lombok', '卡朗阿森与龙目',
            'From the conquest of western Lombok (1692): the whole island after the fall of Selaparang (1740), the wars with Makassar and Bima, the attack on Gelgel\'s lord (1730s), until Anglurah Made Karangasem\'s death (1775).',
            '自征服西龙目（1692年）起：塞拉帕朗亡后据全岛（1740年），与望加锡、比马之战，袭杀格尔格尔领主（1730年代），至安格鲁拉·马德·卡朗阿森卒（1775年）止。'),
          P(1775, 1806, 'Gusti Gede Ngurah Karangasem', '古斯蒂·格德·恩古拉·卡朗阿森',
            'From Gusti Gede Ngurah Karangasem\'s accession (1775): separate Balinese courts on Lombok, the conquest of Buleleng (1780) and Jembrana, the placing of Dewa Agung Putra I in Klungkung, until his death (1806).',
            '自古斯蒂·格德·恩古拉·卡朗阿森即位（1775年）起：龙目另立巴厘诸宫，征服布莱伦（1780年）与任布拉纳，扶德瓦·阿贡·普特拉一世于克隆孔，至其卒（1806年）止。')]
if D1 == 'a':
    KAR_PH.append(P(1806, 1843, 'Gusti Gede Ngurah Lanang and his successors', '古斯蒂·格德·恩古拉·拉南及其继承者',
                    'From Gusti Gede Ngurah Lanang\'s accession (1806): Buleleng\'s ascendancy (1822), Gusti Bagus Karang\'s usurpation (1828) and death in the Lombok war (1838), Buleleng\'s kinsmen on the throne, until the contract of 1843.',
                    '自古斯蒂·格德·恩古拉·拉南即位（1806年）起：布莱伦之优势（1822年），古斯蒂·巴古斯·卡朗篡位（1828年）及其死于龙目之战（1838年），布莱伦族人居王位，至1843年之约止。'))
else:
    KAR_PH += [P(1806, 1838, 'Gusti Gede Ngurah Lanang and Gusti Bagus Karang', '古斯蒂·格德·恩古拉·拉南与古斯蒂·巴古斯·卡朗',
                 'From Gusti Gede Ngurah Lanang\'s accession (1806): the British expedition (1814), Buleleng\'s ascendancy (1822) and Gusti Bagus Karang\'s usurpation (1828), until his death in the Lombok war (1838).',
                 '自古斯蒂·格德·恩古拉·拉南即位（1806年）起：英军远征（1814年），布莱伦之优势（1822年），古斯蒂·巴古斯·卡朗篡位（1828年），至其死于龙目之战（1838年）止。'),
               P(1838, 1849, 'Gusti Gede Ngurah Karangasem', '古斯蒂·格德·恩古拉·卡朗阿森',
                 'From the Lombok war (1838): Buleleng\'s kinsmen on the throne, the contract of 1843, the expedition of 1846, until Lombok\'s conquest and the raja\'s puputan (1849).',
                 '自龙目之战（1838年）起：布莱伦族人居王位，1843年之约，1846年远征，至龙目征服与国王之“普普坦”（1849年）止。')]

MEN_PH = [P(1690, 1722, 'Gusti Agung Sakti', '古斯蒂·阿贡·沙克蒂',
            'From the foundation by the sons of Anglurah Agung (c. 1690): the court at Mengwi, the state temple Taman Ayun and the expansion over the plain of southern Bali, until Gusti Agung Sakti\'s death (1722).',
            '自安格鲁拉·阿贡诸子建国（约1690年）起：孟威宫廷，国寺塔曼阿云与向南巴厘平原之扩张，至古斯蒂·阿贡·沙克蒂卒（1722年）止。'),
          P(1722, 1767, 'Mengwi, Buleleng and Blambangan', '孟威、布莱伦与布兰邦安',
            'From Gusti Agung Made Alangkajeng\'s accession (1722): the control of Buleleng (1732–1752) and the overlordship of Blambangan, until the VOC conquest of Blambangan (1767–1768).',
            '自古斯蒂·阿贡·马德·阿朗卡让即位（1722年）起：控制布莱伦（1732—1752年）与布兰邦安之宗主权，至荷兰东印度公司征服布兰邦安（1767—1768年）止。'),
          P(1767, 1807, 'Gusti Agung Putu Agung and the regency', '古斯蒂·阿贡·普图·阿贡与摄政时期',
            'From the VOC conquest of Blambangan (1767): Gusti Agung Made Munggu and Gusti Agung Putu Agung, the long regency of Gusti Ayu Oka Kaba-Kaba, until Gusti Agung Ngurah Made Agung I came of age (1807).',
            '自荷兰东印度公司征服布兰邦安（1767年）起：古斯蒂·阿贡·马德·蒙古与古斯蒂·阿贡·普图·阿贡，古斯蒂·阿尤·奥卡·卡巴卡巴长期摄政，至古斯蒂·阿贡·恩古拉·马德·阿贡一世亲政（1807年）止。')]
MEN_LAST = END['men'] if D1 != 'c' else 1843
MEN_PH.append(P(1807, MEN_LAST, 'Gusti Agung Ngurah Made Agung I and his sons', '古斯蒂·阿贡·恩古拉·马德·阿贡一世及其子',
                'From Gusti Agung Ngurah Made Agung I\'s accession (1807): the wars with Badung and the Bugis, the subordination to Badung (1829), Made Agung II Putra and Ketut Besakih, until ' + ('the contract of 1843.' if MEN_LAST == 1843 else 'the treaties of 1849.'),
                '自古斯蒂·阿贡·恩古拉·马德·阿贡一世即位（1807年）起：与巴东及布吉人之战，从属巴东（1829年），马德·阿贡二世·普特拉与克图特·贝萨基，至' + ('1843年之约止。' if MEN_LAST == 1843 else '1849年诸约止。')))
if D1 == 'c':
    MEN_PH.append(P(1843, 1891, 'Under nominal Dutch suzerainty', '荷兰名义宗主权下',
                    'From the contract of 1843: the widow Gusti Ayu Istri Biang Agung, Gusti Agung Ngurah Made Agung III and the wars with Badung and its allies, until the fall of Mengwi (1891).',
                    '自1843年之约起：遗孀古斯蒂·阿尤·伊斯特里·比昂·阿贡，古斯蒂·阿贡·恩古拉·马德·阿贡三世与巴东及其盟邦之战，至孟威之亡（1891年）止。'))

BUL_PH = [P(1660, 1699, 'Gusti Panji Sakti', '古斯蒂·潘吉·沙克蒂',
            'From Panji Sakti\'s unification of the north (c. 1660): the seat at Singaraja, the expansion to Jembrana and the expedition to Blambangan (1697), until his death (1699).',
            '自潘吉·沙克蒂统一北方（约1660年）起：都新加拉惹，扩张至任布拉纳，远征布兰邦安（1697年），至其卒（1699年）止。'),
          P(1699, 1732, 'Gusti Panji Wayahan Danurdarastra', '古斯蒂·潘吉·瓦亚汉·达努尔达拉斯特拉',
            'From Danurdarastra\'s accession (1699): the struggles for power and the revolts of Jembrana and Karangasem, until Mengwi\'s conquest (1732).',
            '自达努尔达拉斯特拉即位（1699年）起：权力之争与任布拉纳、卡朗阿森之叛，至孟威征服（1732年）止。'),
          P(1732, 1752, 'Under Mengwi', '孟威控制时期',
            'From Mengwi\'s conquest (1732): Gusti Alit Panji on the throne under Mengwi\'s control, until Buleleng regained its independence (1752).',
            '自孟威征服（1732年）起：古斯蒂·阿利特·潘吉在孟威控制下居王位，至布莱伦复独立（1752年）止。'),
          P(1752, 1780, 'Sukasada and Singaraja', '苏卡萨达与新加拉惹',
            'From the regained independence (1752): the realm divided between Gusti Ngurah Panji at Sukasada and Gusti Ngurah Jelantik at Singaraja, until Karangasem\'s conquest (1780).',
            '自复独立（1752年）起：国分苏卡萨达之古斯蒂·恩古拉·潘吉与新加拉惹之古斯蒂·恩古拉·杰兰蒂克，至卡朗阿森征服（1780年）止。')]
BULK_PH = [P(1806, 1825, 'Gusti Gede Karang and his sons', '古斯蒂·格德·卡朗及其子',
             'From Gusti Gede Karang\'s accession (1806)' + '' + ': Jembrana taken, the British expedition (1814), Gusti Gede Ngurah Pahang\'s rule over Karangasem (1822), until Gusti Ngurah Made Karangasem\'s accession (1825).',
             '自古斯蒂·格德·卡朗即位（1806年）' + '' + '起：取任布拉纳，英军远征（1814年），古斯蒂·格德·恩古拉·帕杭兼治卡朗阿森（1822年），至古斯蒂·恩古拉·马德·卡朗阿森即位（1825年）止。'),
           P(1825, END['bul'], 'Gusti Ngurah Made Karangasem and Jelantik', '古斯蒂·恩古拉·马德·卡朗阿森与杰兰蒂克',
             'From Gusti Ngurah Made Karangasem\'s accession (1825), with his patih Gusti Ketut Jelantik: the conquest of Karangasem (1838), ' + ('until the contract of 1843.' if D1 == 'a' else 'the contract of 1843 and the expeditions of 1846 and 1848, until the fall of Jagaraga (1849).'),
             '自古斯蒂·恩古拉·马德·卡朗阿森即位（1825年）起，与宰相古斯蒂·克图特·杰兰蒂克共治：征服卡朗阿森（1838年），' + ('至1843年之约止。' if D1 == 'a' else '1843年之约与1846、1848年远征，至贾加拉加陷落（1849年）止。'))]
if SW['D4'] == 'b':
    BULK_PH[0]['note_en'] = BULK_PH[0]['note_en'].replace('From Gusti', 'After a gap (1780–1806: under Karangasem). From Gusti', 1)
    BULK_PH[0]['note_zh'] = '间断（1780—1806年：属卡朗阿森）之后。' + BULK_PH[0]['note_zh']


# ------------------------------------------------------------------ 1. adds (S128 screening)
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='IDN', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

# --- Gelgel and Klungkung
GK_END = 1686 if SW['D3'] == 'b' else END['gk']
GK_START_NOTE = (('Counted from c. 1478, when Girindrawardhana of Daha took Trowulan and the Majapahit court ceased to act as overlord, as for Demak (S136 D1 a; S137 D2 a): Bali "became independent at the end of the 15th or beginning of the 16th century" (enwiki "History of Bali"); the list of monarchs dates the vassalage 1343–1527. Nominal start: 1343 (the Majapahit conquest, after which Majapahit installed the Kepakisan house at Samprangan: I5 V1). ',
                  '自约1478年起算：其时达哈之吉林德拉瓦尔达纳攻陷特罗武兰，满者伯夷朝廷不复行宗主之实，与淡目同（S136 D1 a；S137 D2 a）：巴厘“于15世纪末或16世纪初独立”（英文维基“巴厘历史”）；君主列表以1343—1527年为藩属期。名义起始：1343年（满者伯夷征服，其后满者伯夷于桑普朗安立克帕基桑王室：I5 V1）。')
                 if SW['D2'] == 'a' else
                 ('Counted from 1527, the fall of Daha and the end of Majapahit (S137 D2 b; enwiki "List of monarchs of Bali": vassalage under Majapahit 1343–1527). Nominal start: 1343 (the Majapahit conquest and the installation of the Kepakisan house at Samprangan: I5 V1). ',
                  '自1527年达哈陷落、满者伯夷终结起算（S137 D2 b；英文维基“巴厘君主列表”：1343—1527年为满者伯夷藩属）。名义起始：1343年（满者伯夷征服并于桑普朗安立克帕基桑王室：I5 V1）。'))
GK_BODY = ('The Kepakisan house (Dalem) ruled Bali from Gelgel, with Lombok, western Sumbawa and Blambangan as tributaries in the 16th century; Dutch and Portuguese sources confirm a powerful kingdom (the Dutch met the Dalem in 1597), Makassar took its Sumbawan interests about 1619, and it fought Mataram over Blambangan (1635–1647). After internal fighting broke out on a ruler\'s death in 1651 (Balinese and Dutch sources), the chief minister Anglurah Agung (Gusti Agung Maruti) ruled Gelgel (announced to Batavia in 1656, documented from 1665) until he fell in battle in 1686. ',
           '克帕基桑王室（达勒姆）自格尔格尔统治巴厘，16世纪以龙目、西松巴哇与布兰邦安为朝贡国；荷兰与葡萄牙史料证实其为强国（1597年荷兰人谒见达勒姆），约1619年望加锡夺其松巴哇利益，1635—1647年与马打兰争布兰邦安。1651年一君主卒后内战爆发（巴厘与荷兰史料），首相安格鲁拉·阿贡（古斯蒂·阿贡·马鲁蒂）据格尔格尔（1656年通告巴达维亚，1665年起有记载），至1686年战死。')
GK_KL = ('The old house returned under Dewa Agung Jambe I, son of Dalem Di Made, with a new palace at Klungkung (Semarapura) and the title Dewa Agung (S137 D3 a: the usurpation an internal takeover, R2; one polity); the Dewa Agung kept the ritual precedence among the nine Balinese kingdoms but ruled directly only Klungkung and Nusa Penida. ',
         '旧王室于德瓦·阿贡·詹贝一世（达勒姆·迪·马德之子）治下复位，新建克隆孔（塞马拉普拉）宫，称号改为德瓦·阿贡（S137 D3 a：篡位属内部夺权，R2；为同一政权）；德瓦·阿贡在巴厘九国中保有礼仪上之首位，而直辖仅克隆孔与努沙佩尼达。')
GK_SPLIT = ('Ends in 1686 (S137 D3 b): when Anglurah Agung fell, Dewa Agung Jambe I of the old house founded a new kingdom at Klungkung with a new title, recorded as a separate polity. ',
            '止于1686年（S137 D3 b）：安格鲁拉·阿贡战死后，旧王室之德瓦·阿贡·詹贝一世于克隆孔另立新国、改称号，另立为一政权。')
GK_TIER = (T_A[0] + 'the Dutch reports of Cornelis de Houtman\'s visit to the Dalem (1597) and the Dalem\'s letter to Prince Maurits (1601), within the first half.',
           T_A[1] + '科内利斯·德·豪特曼谒见达勒姆之荷兰报告（1597年）与达勒姆致莫里茨亲王书（1601年），在前半期。')
gk_en = 'S3-G02-G1b (S137): the paramount kingdom of Bali at Gelgel and, from 1686, Klungkung. ' + R1N[0] + GK_START_NOTE[0] + GK_BODY[0] + (GK_SPLIT[0] if SW['D3'] == 'b' else GK_KL[0] + r7('gk')[0]) + GK_TIER[0]
gk_zh = 'S3-G02-G1b（S137）：巴厘之宗主王国，都格尔格尔，1686年起都克隆孔。' + R1N[1] + GK_START_NOTE[1] + GK_BODY[1] + (GK_SPLIT[1] if SW['D3'] == 'b' else GK_KL[1] + r7('gk')[1]) + GK_TIER[1]
GK = newp('gelgel', fields={'name_en': 'Bali Kingdom', 'name_zh': '巴厘王国', 'qualifier_en': 'Gelgel' if SW['D3'] == 'b' else 'Gelgel and Klungkung', 'qualifier_zh': '格尔格尔' if SW['D3'] == 'b' else '格尔格尔与克隆孔',
                                  'enwiki': '', 'founder_en': 'Dalem Ketut', 'founder_zh': '达勒姆·克图特'},
          spans=[{'start': GK_S, 'end': GK_END, 'start_precision': 'circa' if SW['D2'] == 'a' else '', 'certainty': 'probable', 'source': 'enwiki;' + ('teeuwen_baliwars;onzeeeuw1909' if SW['D3'] == 'a' else 'cliopatria'), 'note_en': gk_en, 'note_zh': gk_zh}],
          phases=GK_PHASES, src='enwiki;cliopatria', reason='S3-G02-G1b (S137): S128 C087 add (R1 b)')
# --- Karangasem
KAR = newp('karangasem', fields={'name_en': 'Kingdom of Karangasem', 'name_zh': '卡朗阿森王国', 'enwiki': 'Kingdom of Karangasem', 'founder_en': 'Anglurah Ketut Karang', 'founder_zh': '安格鲁拉·克图特·卡朗'},
    spans=[{'start': 1651, 'end': END['kar'], 'start_precision': 'circa', 'certainty': 'probable', 'source': CSRC,
            'note_en': 'S3-G02-G1b (S137): the kingdom of eastern Bali with its seat at Karangasem (Amlapura), ruled by the Batan Jeruk line (Anglurah); its first lords counted here (Anglurah Ketut Karang, Anglurah Nengah Karangasem, Anglurah Made Karang) are undated and have no ruler rows (A.2). ' + R1N[0] + 'counted from c. 1651, when Gelgel\'s unity broke down in the internal fighting after a ruler\'s death and the regional lords became independent (enwiki "Gelgel, Indonesia"; "Kingdom of Karangasem": founded in the mid-17th century); before that the lords of Karangasem were Gelgel\'s vassals (Gusti Nyoman Karang, c. 1600). Karangasem conquered western Lombok (1692) and the whole island after the fall of Selaparang (1740), which its Balinese lords ruled until separate courts formed there after 1775; it took Buleleng (1780) and held it until the autonomous Karangasem branch of Buleleng (1806). In the 1820s–1830s Buleleng\'s kings of the same house ruled or placed kinsmen on its throne (1822; 1838, after Gusti Bagus Karang fell attacking Lombok): read here as settlements inside one house, not an overlord\'s choice (open to challenge). ' + r7('kar')[0] + T_A[0] + 'the VOC records of 1691–1692 (Anglurah Ketut Karangasem; enwiki "List of monarchs of Bali"), within the first half.',
            'note_zh': 'S3-G02-G1b（S137）：巴厘东部之王国，都卡朗阿森（阿姆拉普拉），由巴坦·杰鲁克世系（安格鲁拉）统治；此处所计之早期领主（安格鲁拉·克图特·卡朗、安格鲁拉·能雅·卡朗阿森、安格鲁拉·马德·卡朗）无确年，故无统治者行（A.2）。' + R1N[1] + '自约1651年起算：其时一君主卒后之内战使格尔格尔分裂，各地领主自立（英文维基“格尔格尔”；“卡朗阿森王国”：建于17世纪中叶）；此前卡朗阿森领主为格尔格尔之藩臣（古斯蒂·纽曼·卡朗，约1600年）。卡朗阿森1692年征服西龙目，1740年塞拉帕朗亡后据全岛，其巴厘领主统治至1775年后岛上另立诸宫；1780年取布莱伦，据之至1806年卡朗阿森支系自治之布莱伦成立。1820—1830年代同族之布莱伦诸王曾统治其国或立其族人为王（1822年；1838年古斯蒂·巴古斯·卡朗攻龙目阵亡后）：此处视为同一王室内部之安排，非宗主择立（可商榷）。' + r7('kar')[1] + T_A[1] + '荷兰东印度公司1691—1692年记载（安格鲁拉·克图特·卡朗阿森；英文维基“巴厘君主列表”），在前半期。'}],
    phases=KAR_PH, src='enwiki;cliopatria', reason='S3-G02-G1b (S137): S128 C088 add (R1 b)')

# --- Mengwi
MEN = newp('mengwi', fields={'name_en': 'Kingdom of Mengwi', 'name_zh': '孟威王国', 'enwiki': 'Kingdom of Mengwi', 'founder_en': 'Gusti Agung Sakti (Gusti Agung Made Agung)', 'founder_zh': '古斯蒂·阿贡·沙克蒂（古斯蒂·阿贡·马德·阿贡）'},
    spans=[{'start': 1690, 'end': END['men'], 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;nirwasita2022;citralekha_badung' if D1 != 'c' else W,
            'note_en': 'S3-G02-G1b (S137): the kingdom of the Agung house in central southern Bali, with its seat at Mengwi and the state temple Pura Taman Ayun. ' + R1N[0] + 'counted from c. 1690 (enwiki "List of monarchs of Bali": Gusti Agung Sakti c. 1690–1722): after Anglurah Agung (Gusti Agung Maruti) fell at Gelgel (1686), his sons fled to Jimbaran and founded the kingdom (enwiki "Kingdom of Mengwi"). Mengwi held Buleleng (1732–1752) and was overlord of Blambangan until the VOC conquest (1767–1768); it was subordinate to Badung for a time from 1829 (I5 holds: its own house). ' + r7('men')[0] + T_A[0] + 'the VOC records of Mengwi\'s rule over Blambangan in the 1730s–1760s (enwiki "Blambangan Kingdom"), within the first half.',
            'note_zh': 'S3-G02-G1b（S137）：巴厘中南部阿贡王室之王国，都孟威，以塔曼阿云寺为国寺。' + R1N[1] + '自约1690年起算（英文维基“巴厘君主列表”：古斯蒂·阿贡·沙克蒂约1690—1722年）：安格鲁拉·阿贡（古斯蒂·阿贡·马鲁蒂）于格尔格尔战死（1686年）后，其子逃至金巴兰而建国（英文维基“孟威王国”）。孟威曾据布莱伦（1732—1752年），为布兰邦安之宗主至荷兰东印度公司征服（1767—1768年）；1829年起一度从属巴东（合于I5：自有王室）。' + r7('men')[1] + T_A[1] + '荷兰东印度公司对1730—1760年代孟威统治布兰邦安之记载（英文维基“布兰邦安王国”），在前半期。'}],
    phases=MEN_PH, src=W, reason='S3-G02-G1b (S137): S128 C090 add (R1 b)')

# --- Buleleng
BUL_P_EN = ('the kingdom of northern Bali (Den Bukit) founded by Gusti Panji Sakti of the Gelgel house, who united the north about 1660 and carried Buleleng\'s power to Jembrana and Blambangan (the expedition of 1697); with its seat at Singaraja (Sukasada). After his death Mengwi controlled Buleleng (1732–1752; Gusti Alit Panji kept the throne, so a phase, I5 holds) and the kingdom split between Sukasada and Singaraja; Karangasem defeated Gusti Ngurah Jelantik and took Buleleng (1780). ',
            '北巴厘（登布基特）之王国，格尔格尔王室之古斯蒂·潘吉·沙克蒂约1660年统一北方而建，势力及于任布拉纳与布兰邦安（1697年远征），都新加拉惹（苏卡萨达）。其卒后孟威控制布莱伦（1732—1752年；古斯蒂·阿利特·潘吉保有王位，故为一阶段，合于I5），国分苏卡萨达与新加拉惹；1780年卡朗阿森败古斯蒂·恩古拉·杰兰蒂克而取布莱伦。')
BUL_K_EN = ('the kingdom of Buleleng under an autonomous branch of the Karangasem dynasty (enwiki "Buleleng Regency": 1806–1849), from Gusti Gede Karang, son of the raja of Karangasem; it took Jembrana, fought the British force of 1814, ruled Karangasem itself for a time (1822) and was the main port of Bali for the slave and opium trade. From 1825 Gusti Ngurah Made Karangasem ruled with his patih Gusti Ketut Jelantik. ',
            '卡朗阿森王朝自治支系治下之布莱伦王国（英文维基“布莱伦县”：1806—1849年），始于卡朗阿森王之子古斯蒂·格德·卡朗；取任布拉纳，1814年抗英军，一度兼治卡朗阿森（1822年），为巴厘奴隶与鸦片贸易之主港。1825年起古斯蒂·恩古拉·马德·卡朗阿森与宰相古斯蒂·克图特·杰兰蒂克共治。')
BUL_TIER_P = (T_A[0] + 'the VOC reports of Panji Sakti\'s expedition to Blambangan (1697; de Graaf 1949, cited in enwiki), within the first half; no independent reference could be read, so certainty probable.',
              T_A[1] + '荷兰东印度公司对潘吉·沙克蒂1697年远征布兰邦安之报告（德·赫拉夫1949年，英文维基所引），在前半期；未能读到独立资料，故确定性为probable。')
BUL_TIER_K = (T_A[0] + 'the British reports of the expedition of 1814 against Buleleng and Karangasem (enwiki "History of Bali"), within the first half.',
              T_A[1] + '1814年英军讨布莱伦与卡朗阿森之报告（英文维基“巴厘历史”），在前半期。')
if SW['D4'] == 'a':
    BUL = newp('buleleng', fields={'name_en': 'Kingdom of Buleleng', 'name_zh': '布莱伦王国', 'qualifier_en': 'Panji Sakti dynasty', 'qualifier_zh': '潘吉·沙克蒂王朝', 'enwiki': '', 'founder_en': 'Gusti Panji Sakti', 'founder_zh': '古斯蒂·潘吉·沙克蒂'},
        spans=[{'start': 1660, 'end': 1780, 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
                'note_en': 'S3-G02-G1b (S137) D4 a: ' + BUL_P_EN[0] + R1N[0] + 'counted from c. 1660 (enwiki: Panji Sakti ruled c. 1660–c. 1700). Ends in 1780 with Karangasem\'s conquest (R2: an external conquest); the Panji princes who held Singaraja afterwards (Gusti Made Jelantik c. 1780–1793, Gusti Made Singaraja from 1793) ruled as Karangasem\'s dependants (enwiki list: "dependent on Karangasem c. 1757–1806"), and Karangasem placed its own prince, Anak Agung Rai, on the throne before 1806. ' + BUL_TIER_P[0],
                'note_zh': 'S3-G02-G1b（S137）D4 a：' + BUL_P_EN[1] + R1N[1] + '自约1660年起算（英文维基：潘吉·沙克蒂约1660—约1700年在位）。止于1780年卡朗阿森之征服（R2：外部征服）；其后据新加拉惹之潘吉诸王子（古斯蒂·马德·杰兰蒂克约1780—1793年，古斯蒂·马德·新加拉惹1793年起）为卡朗阿森之附庸（英文维基名录：“约1757—1806年附属卡朗阿森”），1806年前卡朗阿森立其王子阿纳克·阿贡·莱为王。' + BUL_TIER_P[1]}],
        phases=BUL_PH, src=W, reason='S3-G02-G1b (S137) D4 a: S128 C089 add (R1 b), Panji Sakti dynasty')
    BULK = newp('buleleng_k', fields={'name_en': 'Kingdom of Buleleng', 'name_zh': '布莱伦王国', 'qualifier_en': 'Karangasem dynasty', 'qualifier_zh': '卡朗阿森王朝', 'enwiki': '', 'founder_en': 'Gusti Gede Karang', 'founder_zh': '古斯蒂·格德·卡朗'},
        spans=[{'start': 1806, 'end': END['bul'], 'certainty': 'probable', 'source': CSRC,
                'note_en': 'S3-G02-G1b (S137) D4 a: ' + BUL_K_EN[0] + R1N[0] + 'counted from 1806, when Gusti Gede Karang ruled Buleleng in his own right; another house than the Panji Sakti kings (R2), so a new polity, not a restoration. ' + r7('bul')[0] + BUL_TIER_K[0],
                'note_zh': 'S3-G02-G1b（S137）D4 a：' + BUL_K_EN[1] + R1N[1] + '自1806年古斯蒂·格德·卡朗以己名统治布莱伦起算；与潘吉·沙克蒂诸王异族（R2），故为新政权，非复辟。' + r7('bul')[1] + BUL_TIER_K[1]}],
        phases=BULK_PH, src='enwiki', reason='S3-G02-G1b (S137) D4 a: S128 C089, the Karangasem dynasty of Buleleng (R2)')
else:
    BULK = None
    BUL = newp('buleleng', fields={'name_en': 'Kingdom of Buleleng', 'name_zh': '布莱伦王国', 'enwiki': '', 'founder_en': 'Gusti Panji Sakti', 'founder_zh': '古斯蒂·潘吉·沙克蒂'},
        spans=[{'start': 1660, 'end': 1780, 'start_precision': 'circa', 'certainty': 'probable', 'source': W,
                'note_en': 'S3-G02-G1b (S137) D4 b: ' + BUL_P_EN[0] + R1N[0] + 'counted from c. 1660 (enwiki: Panji Sakti ruled c. 1660–c. 1700). The span ends with Karangasem\'s conquest (1780); a dependency gap follows (§3.3a). ' + BUL_TIER_P[0],
                'note_zh': 'S3-G02-G1b（S137）D4 b：' + BUL_P_EN[1] + R1N[1] + '自约1660年起算（英文维基：潘吉·沙克蒂约1660—约1700年在位）。本时段止于卡朗阿森之征服（1780年），其后为附属间断（§3.3a）。' + BUL_TIER_P[1]},
               {'start': 1806, 'end': END['bul'], 'certainty': 'probable', 'source': CSRC,
                'note_en': 'After a gap (1780–1806: under Karangasem, whose princes held Singaraja as its dependants, the kingdom and its seat continuing), S137 D4 b: ' + BUL_K_EN[0] + 'The new house is a phase, not a new polity (D4 b). ' + r7('bul')[0] + BUL_TIER_K[0],
                'note_zh': '间断（1780—1806年：属卡朗阿森，其王子以附庸身份据新加拉惹，国与王都延续）之后，S137 D4 b：' + BUL_K_EN[1] + '新王室为一阶段，非新政权（D4 b）。' + r7('bul')[1] + BUL_TIER_K[1]}],
        phases=BUL_PH + BULK_PH,
        src=W, reason='S3-G02-G1b (S137) D4 b: S128 C089 add (R1 b), one polity with a dependency gap')
# --- Klungkung under D3 b (created last, so that the other IDs do not depend on D3)
KL = None
if SW['D3'] == 'b':
    KL = newp('klungkung', fields={'name_en': 'Kingdom of Klungkung', 'name_zh': '克隆孔王国', 'enwiki': '', 'founder_en': 'Dewa Agung Jambe I', 'founder_zh': '德瓦·阿贡·詹贝一世'},
              spans=[{'start': 1686, 'end': END['gk'], 'certainty': 'probable', 'source': 'enwiki;teeuwen_baliwars;onzeeeuw1909',
                      'note_en': 'S3-G02-G1b (S137) D3 b: the kingdom of the Dewa Agung at Klungkung (Semarapura), founded by Dewa Agung Jambe I, son of Dalem Di Made, after Anglurah Agung fell at Gelgel (1686); it held the ritual precedence among the nine Balinese kingdoms but ruled directly only Klungkung and Nusa Penida. ' + r7('gk')[0] + T_A[0] + 'the VOC reports of 1686 on the battle at Gelgel (enwiki "Anglurah Agung"), at the start.',
                      'note_zh': 'S3-G02-G1b（S137）D3 b：克隆孔（塞马拉普拉）德瓦·阿贡之王国，安格鲁拉·阿贡于格尔格尔战死（1686年）后由达勒姆·迪·马德之子德瓦·阿贡·詹贝一世所建；在巴厘九国中保有礼仪首位，而直辖仅克隆孔与努沙佩尼达。' + r7('gk')[1] + T_A[1] + '荷兰东印度公司1686年关于格尔格尔之战之报告（英文维基“安格鲁拉·阿贡”），在起点。'}],
              phases=KL_PH, src='enwiki', reason='S3-G02-G1b (S137) D3 b: S128 C087, split at 1686')

NEWP = tuple(x for x in (GK, KL, KAR, MEN, BUL, BULK) if x)
PH = {pid: [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))] for pid in NEWP}

# ------------------------------------------------------------------ 2. names
NAMES = [
    (GK, 'historiographic', 'Kingdom of Gelgel', '格尔格尔王国', GK_S, 1686, 'Name after the seat at Gelgel (Swecapura), to 1686', '以王都格尔格尔（斯韦查普拉）称之，至1686年'),
    (GK, 'alternative', 'Bali Dwipa', '巴厘洲', '', '', 'Old Javanese name of the island and realm', '岛与国之古爪哇语名'),
    (KAR, 'alternative', 'Karang Semadi', '卡朗塞马迪', '', '', 'Older name of Karangasem (enwiki)', '卡朗阿森之旧称（英文维基）'),
    (BUL, 'alternative', 'Den Bukit', '登布基特', '', '', 'The north Balinese lands "beyond the hills" that Panji Sakti united', '潘吉·沙克蒂所统一之北巴厘“山外之地”'),
    (MEN, 'alternative', 'Mangapura', '曼加普拉', '', '', 'Formal name of the kingdom and its palace in Balinese texts', '巴厘文献中国与王宫之雅称'),
]
if SW['D3'] == 'a':
    NAMES.append((GK, 'historiographic', 'Kingdom of Klungkung', '克隆孔王国', 1686, END['gk'], 'Name after the seat at Klungkung (Semarapura), from 1686', '以王都克隆孔（塞马拉普拉）称之，1686年起'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. events (§4a) — before re-phasing (boundaries need them)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
if SW['D2'] == 'a':
    EV['ind'] = ev('Bali\'s independence from Majapahit', '巴厘脱离满者伯夷独立', 'evt.independence', 1478, 1478, [(GK, 'party', 'start'), (MAJ, 'affected', '')],
       'When Girindrawardhana of Daha took Trowulan (1478) the Majapahit court ceased to act as overlord, and the Kepakisan house of Gelgel ruled Bali in its own right; Bali "became independent at the end of the 15th or beginning of the 16th century" (enwiki "History of Bali"). Approximate, so circa.',
       '达哈之吉林德拉瓦尔达纳攻陷特罗武兰（1478年）后满者伯夷朝廷不复行宗主之实，格尔格尔之克帕基桑王室以己名统治巴厘；巴厘“于15世纪末或16世纪初独立”（英文维基“巴厘历史”）。年代为约数。', start_precision='circa', certainty='probable')
else:
    d.link_event('E01170', GK, 'affected', 'start', source=W)
EV['rev1558'] = ev('Rebellion of Batan Jeruk', '巴坦·杰鲁克之乱', 'evt.revolt', 1558, 1558, [(GK, 'affected', 'phase')],
   'The first of two rebellions by court aristocrats against Dalem Bekung (traditionally 1558 and 1578), led by the chief minister Gusti Arya Batan Jeruk, who was killed at Bungaya; his widow\'s son later founded the Karangasem line (enwiki "Gelgel, Indonesia"; "Kingdom of Karangasem").',
   '贵族对达勒姆·贝昆之两次叛乱之一（传统作1558、1578年），由首相古斯蒂·阿里亚·巴坦·杰鲁克领导，其于本加亚被杀；其遗孀之子后开卡朗阿森世系（英文维基“格尔格尔”；“卡朗阿森王国”）。', certainty='probable')
EV['mtr1639'] = ev('Mataram invasion of Bali', '马打兰入侵巴厘', 'evt.invasion', 1639, 1639, [(GK, 'affected', ''), ('P00810', 'party', '')],
   'In the war over Blambangan (1635–1647) Sultan Agung\'s Mataram invaded Bali (1639); the Dalem asked the Dutch for help in vain and repelled Mataram alone, and Gelgel kept the upper hand in Blambangan (enwiki "History of Bali"; "Gelgel, Indonesia").',
   '争布兰邦安之战（1635—1647年）中阿贡苏丹之马打兰入侵巴厘（1639年）；达勒姆求助荷兰未果，独力击退马打兰，格尔格尔终在布兰邦安占上风（英文维基“巴厘历史”；“格尔格尔”）。', certainty='probable')
EV['cw1651'] = ev('Fragmentation of Gelgel', '格尔格尔之分裂', 'evt.civil_war', 1651, 1686, [(GK, 'affected', 'phase'), (KAR, 'party', 'start')],
   'Internal fighting broke out on a Gelgel ruler\'s death in 1651 (Balinese and Dutch sources) and went on for decades: the regional lords became independent, and the chief minister Anglurah Agung ruled Gelgel until he fell in battle against Batulepang in 1686 (enwiki "Gelgel, Indonesia"; "Anglurah Agung"). Named by its content (no enwiki article).',
   '1651年格尔格尔一君主卒后内战爆发（巴厘与荷兰史料），延续数十年：各地领主自立，首相安格鲁拉·阿贡据格尔格尔，至1686年与巴图勒邦交战而死（英文维基“格尔格尔”；“安格鲁拉·阿贡”）。按内容命名（无英文维基条目）。', certainty='certain')
EV['kl1686'] = ev('Death of Anglurah Agung at Gelgel', '安格鲁拉·阿贡死于格尔格尔', 'evt.battle', 1686, 1686, [(GK, 'party', 'end' if SW['D3'] == 'b' else 'phase'), (KL, 'party', 'start')],
   'On 31 October 1686 Anglurah Agung (Gusti Agung Maruti) fell in battle at Gelgel against the nobleman Batulepang (Balinese and Dutch sources); Dewa Agung Jambe I of the old house then built a new palace at Klungkung (enwiki "Anglurah Agung"; "Klungkung Palace").',
   '1686年10月31日安格鲁拉·阿贡（古斯蒂·阿贡·马鲁蒂）于格尔格尔与贵族巴图勒邦交战而死（巴厘与荷兰史料）；旧王室之德瓦·阿贡·詹贝一世遂于克隆孔建新宫（英文维基“安格鲁拉·阿贡”；“克隆孔宫”）。', start_month='10', start_day='31', certainty='certain')
EV['lom1692'] = ev('Karangasem conquest of Lombok', '卡朗阿森征服龙目', 'evt.invasion', 1692, 1740, [(KAR, 'party', 'phase')],
   'Karangasem\'s lords took western Lombok (1692) and, after the fall of the Sasak kingdom of Selaparang, the whole island (1740), contested with Makassar and Bima (enwiki "Kingdom of Karangasem"; "Dutch intervention in Lombok and Karangasem").',
   '卡朗阿森领主取西龙目（1692年），萨萨克人之塞拉帕朗王国亡后据全岛（1740年），与望加锡、比马相争（英文维基“卡朗阿森王国”；“荷兰干预龙目与卡朗阿森”）。', certainty='probable')
EV['bla1697'] = ev('Buleleng expedition to Blambangan', '布莱伦远征布兰邦安', 'evt.invasion', 1697, 1697, [(BUL, 'party', '')],
   'Gusti Panji Sakti carried Buleleng\'s power across the strait to Blambangan in eastern Java (1697), in the succession wars after Tawangalun (enwiki "Buleleng Regency"; S136 X0345).',
   '古斯蒂·潘吉·沙克蒂于陶旺阿伦身后之继承之争中渡海将布莱伦势力伸至东爪哇之布兰邦安（1697年）（英文维基“布莱伦县”；S136 X0345）。', certainty='probable')
EV['men1732'] = ev('Mengwi conquest of Buleleng', '孟威征服布莱伦', 'evt.invasion', 1732, 1732, [(MEN, 'party', ''), (BUL, 'affected', 'phase')],
   'Mengwi took control of Buleleng in 1732, after the death of Panji Wayahan Danurdarastra; Buleleng regained its independence in 1752 (enwiki "Buleleng Regency").',
   '1732年潘吉·瓦亚汉·达努尔达拉斯特拉卒后孟威控制布莱伦；布莱伦1752年复独立（英文维基“布莱伦县”）。', certainty='probable')
EV['bul1752'] = ev('Buleleng regains independence from Mengwi', '布莱伦脱离孟威复独立', 'evt.independence', 1752, 1752, [(BUL, 'party', 'phase'), (MEN, 'affected', '')],
   'Buleleng threw off Mengwi\'s control (1752) (enwiki "Buleleng Regency"). Named by its content (no enwiki article).', '布莱伦摆脱孟威之控制（1752年）（英文维基“布莱伦县”）。按内容命名（无英文维基条目）。', certainty='probable')
EV['voc1767'] = ev('VOC conquest of Blambangan', '荷兰东印度公司征服布兰邦安', 'evt.invasion', 1767, 1768, [(MEN, 'affected', 'phase'), ('P00812', 'party', '')],
   'The VOC conquered Blambangan in 1767–1768, ending the overlordship of the Balinese kingdoms (Mengwi) over the eastern salient of Java (enwiki "Blambangan Kingdom"; S136 X0345).',
   '荷兰东印度公司于1767—1768年征服布兰邦安，终结巴厘诸国（孟威）对爪哇东角之宗主权（英文维基“布兰邦安王国”；S136 X0345）。', certainty='probable')
EV['kar1780'] = ev('Karangasem conquest of Buleleng', '卡朗阿森征服布莱伦', 'evt.invasion', 1780, 1780, [(KAR, 'party', ''), (BUL, 'affected', 'end')],
   'Karangasem defeated Gusti Ngurah Jelantik of Buleleng (1780) and its king built the Puri Singaraja; Buleleng stayed under Karangasem until the autonomous Karangasem branch (1806) (enwiki "Buleleng Regency").',
   '卡朗阿森败布莱伦之古斯蒂·恩古拉·杰兰蒂克（1780年），其王建新加拉惹宫；布莱伦属卡朗阿森，至卡朗阿森支系自治（1806年）（英文维基“布莱伦县”）。', certainty='probable')
EV['br1814'] = ev('British expedition to Bali', '英军远征巴厘', 'evt.invasion', 1814, 1814, [(BULK or BUL, 'affected', ''), (KAR, 'affected', '')],
   'Angered by Raffles\'s abolition of the slave trade, Buleleng and Karangasem attacked Blambangan and fought British sepoys there (February 1814); in May Raffles sent a force under Major General Nightingale to Bali to obtain assurances of submission (enwiki "History of Bali").',
   '布莱伦与卡朗阿森不满莱佛士废奴，攻布兰邦安并与英属印度兵交战（1814年2月）；5月莱佛士遣南丁格尔少将率军至巴厘索取臣服之保证（英文维基“巴厘历史”）。')
EV['lom1838'] = ev('Lombok war of 1838–1839', '1838—1839年龙目战争', 'evt.war', 1838, 1839, [(KAR, 'affected', 'phase' if D1 != 'a' else '')],
   'The Balinese kingdom of Mataram on Lombok defeated its rival Singasari (Karangasem-Lombok) and united the island (1838–1839); Gusti Bagus Karang of Karangasem fell attacking Lombok, and Buleleng\'s king placed his kinsmen on Karangasem\'s throne (enwiki "Kingdom of Karangasem"; "Dutch intervention in Lombok and Karangasem"). Named by its content.',
   '龙目之巴厘马打兰王国败其对手辛加沙里（卡朗阿森—龙目），统一全岛（1838—1839年）；卡朗阿森之古斯蒂·巴古斯·卡朗攻龙目阵亡，布莱伦王立其族人为卡朗阿森王（英文维基“卡朗阿森王国”；“荷兰干预龙目与卡朗阿森”）。按内容命名。', certainty='probable')
EV['c1841'] = ev('Klungkung contract with the Netherlands Indies', '克隆孔与荷属东印度之约', 'evt.treaty', 1841, 1841, [(GK if SW['D3'] == 'a' else KL, 'party', 'end' if D1 == 'a' else ''), (NL, 'party', '')],
   'Huskus Koopman, the Dutch commissioner, concluded contracts with Badung (26 July 1841) and Klungkung (6 December 1841), by which the supremacy of the Netherlands was recognised; Klungkung signed hoping for Dutch help to regain Lombok (Nirwasita 2022; Onze Eeuw 1909).',
   '荷兰专员胡斯库斯·科普曼与巴东（1841年7月26日）及克隆孔（1841年12月6日）订约，承认荷兰之宗主权；克隆孔冀得荷兰之助收复龙目而签约（Nirwasita 2022；《我们的世纪》1909年）。', src='nirwasita2022;onzeeeuw1909', start_month='12', start_day='6', certainty='probable')
EV['c1843'] = ev('Balinese contracts of 1843', '1843年巴厘诸约', 'evt.treaty', 1843, 1843,
   [(KAR, 'party', 'end' if D1 == 'a' else ''), (BULK or BUL, 'party', 'end' if D1 == 'a' else ''), (MEN, 'party', 'end' if D1 == 'a' else ('phase' if D1 == 'c' else '')), ((GK if SW['D3'] == 'a' else KL) if D1 != 'a' else None, 'party', ''), (NL, 'party', '')],
   'Contracts with Karangasem (1 May), Buleleng (8 May) and Tabanan (22 June 1843), and the seven-article contract signed at the Klungkung palace on 24 May 1843, which named seven kingdoms (Klungkung, Karangasem, Buleleng, Gianyar, Bangli, Payangan, Mengwi): the rajas recognised their lands as possessions of the Netherlands Indies and abolished the reef right (tawan karang) (ANRI list in Jurnal Sejarah dan Budaya 2019; Nirwasita 2022; Citra Lekha; Teeuwen). Named by its content.',
   '与卡朗阿森（5月1日）、布莱伦（5月8日）、塔巴南（1843年6月22日）之约，及1843年5月24日于克隆孔王宫所签、列七国（克隆孔、卡朗阿森、布莱伦、吉安雅、邦利、帕扬安、孟威）之七条约：诸王承认其地为荷属东印度之属地并废除搁浅物权（《历史与文化学刊》2019年所列印尼国家档案馆目录；Nirwasita 2022；特温）。按内容命名。', src='um_tawankarang2019;nirwasita2022;citralekha_badung;teeuwen_baliwars', certainty='probable')
if D1 != 'a':
    EV['nb1846'] = ev('Dutch intervention in northern Bali (1846)', '荷兰干预北巴厘（1846年）', 'evt.invasion', 1846, 1846, [(BULK or BUL, 'affected', ''), (KAR, 'affected', ''), (NL, 'party', '')],
       'After the plunder of shipwrecks, a Dutch force bombarded Buleleng and took Singaraja (June 1846); the rajas recognised the treaties and accepted a garrison of 200 at their own expense, but Jelantik refused the indemnity (enwiki; Teeuwen).',
       '因劫掠船难，荷兰军炮击布莱伦、取新加拉惹（1846年6月）；诸王承认条约，自费容留200人之驻军，然杰兰蒂克拒付赔款（英文维基；特温）。', src='enwiki;teeuwen_baliwars')
    EV['nb1848'] = ev('Dutch intervention in northern Bali (1848)', '荷兰干预北巴厘（1848年）', 'evt.invasion', 1848, 1848, [(BULK or BUL, 'party', ''), (NL, 'party', '')],
       'A second Dutch expedition failed before Jelantik\'s fortress at Jagaraga (1848) (enwiki "Buleleng Regency").', '荷兰第二次远征败于杰兰蒂克之贾加拉加要塞（1848年）（英文维基“布莱伦县”）。')
    EV['b1849'] = ev('Dutch intervention in Bali (1849)', '荷兰干预巴厘（1849年）', 'evt.war', 1849, 1849,
       [(BULK or BUL, 'party', 'end'), (KAR, 'party', 'end'), (GK if SW['D3'] == 'a' else KL, 'party', 'end' if D1 == 'b' else 'phase'), (MEN, 'affected', 'end' if D1 == 'b' else ''), (NL, 'party', '')],
       'The Dutch took Jagaraga (April 1849), Lombok\'s troops allied with them took Karangasem, whose raja died in a puputan, and the raja of Buleleng and Jelantik were killed; Dewa Agung Istri Kanya\'s night attack at Kusamba killed General Michiels (25 May). The treaties of June–July 1849 (Badung, Klungkung) acknowledged Dutch authority, barred relations with other foreign nations and left internal rule to the rajas (enwiki; Teeuwen; ANRI list).',
       '荷兰取贾加拉加（1849年4月），与之结盟之龙目军取卡朗阿森，其王行“普普坦”而死，布莱伦王与杰兰蒂克被杀；德瓦·阿贡·伊斯特里·卡尼亚于库萨巴夜袭杀米希尔斯将军（5月25日）。1849年6—7月诸约（巴东、克隆孔）承认荷兰权威、禁与其他外国往来，内政仍归诸王（英文维基；特温；印尼国家档案馆目录）。', src='enwiki;teeuwen_baliwars;um_tawankarang2019')
if D1 == 'c':
    EV['men1891'] = ev('Fall of Mengwi', '孟威之亡', 'evt.invasion', 1891, 1891, [(MEN, 'affected', 'end')],
       'Badung, with Tabanan, Gianyar and Klungkung, attacked and destroyed Mengwi (1891), helped by Muslims of Serangan and Kepaon and Javanese troops (enwiki "Kingdom of Mengwi"). Named by its content.',
       '巴东联合塔巴南、吉安雅与克隆孔攻灭孟威（1891年），得塞朗安、克帕翁之穆斯林及爪哇军之助（英文维基“孟威王国”）。按内容命名。')
    EV['kl1908'] = ev('Dutch intervention in Bali (1908)', '荷兰干预巴厘（1908年）', 'evt.invasion', 1908, 1908, [(GK if SW['D3'] == 'a' else KL, 'affected', 'end'), (NL, 'party', '')],
       'Over the opium monopoly the Dutch attacked Gelgel and bombarded Klungkung; on 18 April 1908 Dewa Agung Jambe II and about 200 followers died in a puputan before the palace, and Klungkung came under direct Dutch rule (enwiki).',
       '因鸦片专卖，荷兰攻格尔格尔、炮击克隆孔；1908年4月18日德瓦·阿贡·詹贝二世与约200随从于宫前行“普普坦”而死，克隆孔归荷兰直辖（英文维基）。', start_month='4', start_day='18')

# ------------------------------------------------------------------ 5. RULERS (enwiki "List of monarchs of Bali" (after Truhart and the babad), "Gelgel, Indonesia",
#     "Dewa Agung", "Klungkung Palace", "Anglurah Agung", "Dalem Di Made", "Dewa Cawu", "Kingdom of Karangasem", "Kingdom of Mengwi",
#     "Buleleng Regency"; about 35 minutes)
def add(pid, en, zh, s='', e='', title='title.raja', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    sp_ = sorted(d.spans(pid), key=lambda x: int(x['start']))
    s0, e0 = int(sp_[0]['start']), int(sp_[-1]['end'])
    if e != '' and int(e) > e0:          # reign beyond the end of the polity
        nen = (nen + '; ' if nen else '') + f'reigned to {e}; clipped to the span ({e0})'
        nzh = (nzh + '；' if nzh else '') + f'在位至{e}年；截至时段终点（{e0}年）'
        e, ep = e0, ''
    if s != '' and int(s) < s0:
        nen = (nen + '; ' if nen else '') + f'from {s}; clipped to the span ({s0})'
        nzh = (nzh + '；' if nzh else '') + f'自{s}年；截至时段起点（{s0}年）'
        s, sp = s0, ''
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), source=src,
                       **{k: v for k, v in f.items() if v != ''})
for args in [dict(id='title.dalem', en='Dalem', zh='达勒姆', gender='m', note_en='Balinese royal title of the kings of Gelgel ("inside", the one in the palace)', note_zh='格尔格尔诸王之巴厘王号（意为“内”，居宫中者）'),
             dict(id='title.dewa_agung', en='Dewa Agung', zh='德瓦·阿贡', gender='n', note_en='Title of the kings of Klungkung from 1686 ("great god"), borne also by a ruling queen', note_zh='1686年起克隆孔诸王之号（意为“大神”），在位女王亦称之'),
             dict(id='title.anglurah', en='Anglurah', zh='安格鲁拉', gender='m', note_en='Balinese title of a lord or king of the satria lines (Karangasem, Gelgel\'s chief ministers)', note_zh='刹帝利世系领主或国王之巴厘称号（卡朗阿森、格尔格尔首相）')]:
    d.add_term('titles', source=W, **args)
LB = ('enwiki "List of monarchs of Bali"', '英文维基“巴厘君主列表”')
KLP = GK if SW['D3'] == 'a' else KL
# --- Gelgel
add(GK, 'Dalem Baturenggong', '达勒姆·巴图仁贡', '', 1558, 'title.dalem', sp='unknown', ep='circa', cert='disputed', alt_en='Dalem Waturenggong', alt_zh='达勒姆·瓦图仁贡',
    nen='Son of Dalem Ketut, the founder of the seat at Gelgel (fl. 1456 or c. 1520; undated, so no row, A.2); presumably reigned in the mid-16th century (enwiki "Gelgel, Indonesia"); patron of Nirartha; the Bali Kingdom infobox gives c. 1460–1550 or c. 1520–1558, and Dalem Bekung is mentioned from 1558', nzh='格尔格尔王座之建立者达勒姆·克图特（1456年或约1520年在位；无确年，故无行，A.2）之子；约16世纪中叶在位（英文维基“格尔格尔”）；尼拉尔塔之护持者；巴厘王国信息框作约1460—1550年或约1520—1558年，达勒姆·贝昆1558年起见于记载')
add(GK, 'Dalem Bekung', '达勒姆·贝昆', 1558, '', 'title.dalem', sp='floruit', ep='unknown', nen='Mentioned 1558–1578 (the two rebellions); defeated by Pasuruan', nzh='1558—1578年见于记载（两次叛乱）；败于岩望')
add(GK, 'Dalem Seganing', '达勒姆·塞加宁', 1580, 1623, 'title.dalem', sp='circa', cert='disputed', alt_en='Dalem Sagening', alt_zh='达勒姆·萨格宁',
    nen='An indigenous list of dates places his death at 1623; some historians later (to 1650)', nzh='本土年表置其卒于1623年；部分史家定于更晚（至1650年）')
add(GK, 'Dalem Di Made', '达勒姆·迪·马德', 1623, 1642, 'title.dalem', cert='disputed', nen='Balinese texts give his death as 1642; historians have also proposed 1651 or c. 1665', nzh='巴厘文献作卒于1642年；史家亦有1651年或约1665年之说')
add(GK, 'Dewa Pacekan', '德瓦·帕切坎', 1642, 1650, 'title.dalem', cert='disputed', nen='Mentioned in some lists only; position uncertain', nzh='仅见于部分名录；地位不明')
add(GK, 'Dewa Cawu', '德瓦·恰武', 1651, 1656, 'title.dalem', ep='circa', cert='disputed', nen='Enthroned when Gelgel fell apart in 1651 (the Pawawatekan); later accounts do not name him as ruler in his own right; died 1673 at Guliang', nzh='1651年格尔格尔分裂时即位（《帕瓦瓦特坎》）；后世记载不以其为独立君主；1673年卒于古利安')
add(GK, 'Anglurah Agung', '安格鲁拉·阿贡', 1656, 1686, 'title.anglurah', sp='circa', cert='probable', alt_en='Gusti Agung Maruti; Gusti Agung Di Made', alt_zh='古斯蒂·阿贡·马鲁蒂；古斯蒂·阿贡·迪·马德',
    nen='Chief minister (patih) who usurped Gelgel (R2, internal): announced to Batavia as ruler of Bali in 1656 (enwiki "Klungkung Palace"), documented 1665–1667 and in 1686; fell in battle on 31 October 1686', nzh='篡据格尔格尔之首相（帕提赫；R2，内部）：1656年以巴厘君主通告巴达维亚（英文维基“克隆孔宫”），1665—1667年及1686年有记载；1686年10月31日战死')
# --- Klungkung
add(KLP, 'Dewa Agung Jambe I', '德瓦·阿贡·詹贝一世', 1686, 1722, 'title.dewa_agung', ep='circa', nen='Son (or kinsman) of Dalem Di Made; founded the palace at Klungkung', nzh='达勒姆·迪·马德之子（或族人）；建克隆孔宫')
add(KLP, 'Dewa Agung Gede', '德瓦·阿贡·格德', 1722, 1736, 'title.dewa_agung', sp='circa', alt_en='Surawirya', alt_zh='苏拉维里亚', nen='The dates follow Creese (1991) on the kakawin Parthayana, cited in enwiki', nzh='年代从克里斯（1991年）对格卡温《帕尔塔亚纳》之考订，英文维基所引')
add(KLP, 'Dewa Agung Made', '德瓦·阿贡·马德', 1736, 1760, 'title.dewa_agung', ep='circa', nen='1736–c. 1760 (list); "before 1769" (enwiki "Dewa Agung")', nzh='1736—约1760年（名录）；“1769年前”（英文维基“德瓦·阿贡”）')
add(KLP, 'Dewa Agung Sakti', '德瓦·阿贡·沙克蒂', 1760, 1790, 'title.dewa_agung', sp='circa', ep='circa', nen='Mentally ill, deposed when Karangasem placed his son on the throne; died c. 1814', nzh='精神失常，卡朗阿森立其子时被废；约1814年卒')
add(KLP, 'Dewa Agung Putra I', '德瓦·阿贡·普特拉一世', 1790, 1809, 'title.dewa_agung', sp='circa', alt_en='Dewa Agung Putra Kusamba', alt_zh='德瓦·阿贡·普特拉·库萨巴', nen='Brought up in Karangasem and placed on the throne by Karangasem; built the palace at Kusamba', nzh='在卡朗阿森长大，由卡朗阿森扶上王位；建库萨巴宫')
add(KLP, 'Gusti Ayu Karang', '古斯蒂·阿尤·卡朗', 1809, 1814, 'title.regent_shezheng', role='regent', nen='Regent for the young Dewa Agung Putra II', nzh='为年幼之德瓦·阿贡·普特拉二世摄政')
add(KLP, 'Dewa Agung Putra II', '德瓦·阿贡·普特拉二世', 1814, 1850, 'title.dewa_agung', nen='Susuhunan of Bali and Lombok until 1849; signed the contracts of 1841 and 1843', nzh='至1849年为巴厘与龙目之苏苏胡南；签1841、1843年之约', src='enwiki;nirwasita2022')
add(KLP, 'Dewa Agung Istri Kanya', '德瓦·阿贡·伊斯特里·卡尼亚', 1814, 1850, 'title.queen', nen='Queen beside Putra II (died 1868); led the night attack at Kusamba that killed General Michiels (1849)', nzh='与普特拉二世并立之女王（1868年卒）；领导库萨巴夜袭，击杀米希尔斯将军（1849年）')
if D1 == 'c':
    add(KLP, 'Dewa Agung Putra III', '德瓦·阿贡·普特拉三世', 1851, 1903, 'title.dewa_agung', alt_en='Bhatara Dalem', alt_zh='巴塔拉·达勒姆', nen='Grandson of Dewa Agung Sakti; intervened in the other south Balinese kingdoms', nzh='德瓦·阿贡·沙克蒂之孙；干预南巴厘他国')
    add(KLP, 'Dewa Agung Jambe II', '德瓦·阿贡·詹贝二世', 1903, 1908, 'title.dewa_agung', nen='Killed in the puputan of 18 April 1908', nzh='死于1908年4月18日之“普普坦”')
# --- Karangasem
for en, zh, s, e, ti, sp, ep, cert, nen, nzh in [
                        ('Anglurah Ketut Karangasem', '安格鲁拉·克图特·卡朗阿森', 1691, '', 'title.anglurah', 'floruit', 'unknown', 'probable', 'Fl. 1691–1692 (VOC records); led the conquest of western Lombok', '1691—1692年在位（荷兰东印度公司记载）；领导征服西龙目'),
                ('Gusti Wayahan Karangasem', '古斯蒂·瓦亚汉·卡朗阿森', 1730, '', 'title.raja', 'floruit', 'unknown', 'probable', 'Fl. 1730', '1730年在位'),
        ('Anglurah Made Karangasem Sakti', '安格鲁拉·马德·卡朗阿森·沙克蒂', 1730, '', 'title.anglurah', 'decade', 'unknown', 'probable', 'Bagawan Atapa Rare; 1730s', '巴加万·阿塔帕·拉雷；1730年代'),
        ('Anglurah Made Karangasem', '安格鲁拉·马德·卡朗阿森', 1735, 1775, 'title.anglurah', 'circa', '', 'probable', '1730s–1775', '1730年代—1775年'),
        ('Gusti Gede Ngurah Karangasem', '古斯蒂·格德·恩古拉·卡朗阿森', 1775, 1806, 'title.raja', '', '', 'probable', 'Conquered Buleleng; the Karangasem article gives 1801–1806 for its own ruler of this name (Dewata di Tohpati)', '征服布莱伦；卡朗阿森条以同名者（托帕蒂之神）为1801—1806年'),
        ('Gusti Gede Ngurah Lanang', '古斯蒂·格德·恩古拉·拉南', 1806, 1822, 'title.raja', '', '', 'probable', 'Forced to step down when Buleleng defeated Karangasem (1822)', '布莱伦败卡朗阿森时被迫退位（1822年）'),
        ('Gusti Gede Ngurah Pahang', '古斯蒂·格德·恩古拉·帕杭', 1822, 1822, 'title.raja', '', '', 'probable', 'The king of Buleleng (I Dewa Pahang), ruling Karangasem as well', '布莱伦王（伊·德瓦·帕杭），兼治卡朗阿森'),
        ('Gusti Gede Ngurah Lanang', '古斯蒂·格德·恩古拉·拉南', 1822, 1828, 'title.raja', '', '', 'probable', 'Second reign; overthrown by Gusti Bagus Karang and fled to Lombok (died 1837)', '再度在位；为古斯蒂·巴古斯·卡朗所推翻，逃往龙目（1837年卒）'),
        ('Gusti Bagus Karang', '古斯蒂·巴古斯·卡朗', 1828, 1838, 'title.raja', '', '', 'probable', 'Son of Gusti Gede Ngurah Karangasem; seized the throne in a rebellion and fell attacking Lombok (died 1839 in the list)', '古斯蒂·格德·恩古拉·卡朗阿森之子；起兵夺位，攻龙目阵亡（名录作1839年卒）'),
        ('Gusti Gede Ngurah Karangasem', '古斯蒂·格德·恩古拉·卡朗阿森', 1838, 1849, 'title.raja', '', '', 'probable', 'Cousin of the king of Buleleng, who placed him on the throne after his son-in-law Gusti Gede Cotong was killed; died in the puputan of 1849', '布莱伦王之堂弟，其婿古斯蒂·格德·乔通被杀后由其立为王；死于1849年之“普普坦”')]:
    add(KAR, en, zh, s, e, ti, sp=sp, ep=ep, cert=cert, nen=nen, nzh=nzh)
# --- Mengwi
for en, zh, s, e, ti, role, sp, ep, nen, nzh in [
        ('Gusti Agung Sakti', '古斯蒂·阿贡·沙克蒂', 1690, 1722, 'title.raja', 'monarch', 'circa', '', 'Gusti Agung Made Agung, styled Gusti Agung Bima Sakti in the Mengwi article; son of Anglurah Agung', '孟威条称古斯蒂·阿贡·马德·阿贡，号古斯蒂·阿贡·比马·沙克蒂；安格鲁拉·阿贡之子'),
        ('Gusti Agung Made Alangkajeng', '古斯蒂·阿贡·马德·阿朗卡让', 1722, 1740, 'title.raja', 'monarch', '', 'circa', 'Son of Gusti Agung Sakti', '古斯蒂·阿贡·沙克蒂之子'),
        ('Gusti Agung Putu Mayun', '古斯蒂·阿贡·普图·马云', 1740, 1745, 'title.raja', 'monarch', 'decade', 'circa', '1740s; nephew of Alangkajeng', '1740年代；阿朗卡让之侄'),
        ('Gusti Agung Made Munggu', '古斯蒂·阿贡·马德·蒙古', 1745, 1770, 'title.raja', 'monarch', 'circa', 'circa', '1740s–1770/80; brother of Putu Mayun', '1740年代—1770/80年；普图·马云之弟'),
        ('Gusti Agung Putu Agung', '古斯蒂·阿贡·普图·阿贡', 1770, 1793, 'title.raja', 'monarch', 'circa', 'circa', '1770/80–1793/94; son of Made Munggu', '1770/80—1793/94年；马德·蒙古之子'),
        ('Gusti Ayu Oka Kaba-Kaba', '古斯蒂·阿尤·奥卡·卡巴卡巴', 1770, 1807, 'title.regent_shezheng', 'regent', 'circa', '', 'Regent for her son and grandson, 1770/80–1807', '为其子与孙摄政，1770/80—1807年'),
        ('Gusti Agung Ngurah Made Agung I', '古斯蒂·阿贡·恩古拉·马德·阿贡一世', 1807, 1823, 'title.raja', 'monarch', '', '', 'Son of Putu Agung (1793–1823 in the Mengwi article, under the regent to 1807)', '普图·阿贡之子（孟威条作1793—1823年，至1807年由摄政辅政）'),
        ('Gusti Agung Ngurah Made Agung II Putra', '古斯蒂·阿贡·恩古拉·马德·阿贡二世·普特拉', 1829, 1836, 'title.raja', 'monarch', '', '', 'Son of Made Agung I; Mengwi subordinate to Badung in his reign (1829); the years 1823–1829 have no ruler in the lists', '马德·阿贡一世之子；其时孟威从属巴东（1829年）；1823—1829年名录无君主'),
        ('Gusti Agung Ketut Besakih', '古斯蒂·阿贡·克图特·贝萨基', 1836, 1850, 'title.raja', 'monarch', '', 'circa', '1836–1850/55; brother of Made Agung II', '1836—1850/55年；马德·阿贡二世之弟'),
        ('Gusti Ayu Istri Biang Agung', '古斯蒂·阿尤·伊斯特里·比昂·阿贡', 1836, 1857, 'title.queen', 'monarch', '', '', 'Widow of Made Agung II Putra, ruling beside Ketut Besakih', '马德·阿贡二世·普特拉之遗孀，与克图特·贝萨基并立')]:
    add(MEN, en, zh, s, e, ti, role=role, sp=sp, ep=ep, nen=nen, nzh=nzh)
if D1 == 'c':
    add(MEN, 'Gusti Agung Ngurah Made Agung III', '古斯蒂·阿贡·恩古拉·马德·阿贡三世', 1859, 1891, nen='Descendant of Putu Mayun; the last raja, killed when Mengwi fell', nzh='普图·马云之后裔；末代国王，孟威亡时被杀')
# --- Buleleng
for en, zh, s, e, sp, ep, nen, nzh in [
        ('Gusti Panji Sakti', '古斯蒂·潘吉·沙克蒂', 1660, 1699, 'circa', '', 'C. 1660–1697/99 (list; the regency article gives his death as 1704)', '约1660—1697/99年（名录；布莱伦县条作1704年卒）'),
        ('Gusti Panji Wayahan Danurdarastra', '古斯蒂·潘吉·瓦亚汉·达努尔达拉斯特拉', 1699, 1732, '', '', 'Son of Panji Sakti (1697/99–1732)', '潘吉·沙克蒂之子（1697/99—1732年）'),
        ('Gusti Alit Panji', '古斯蒂·阿利特·潘吉', 1732, 1757, '', 'circa', 'Son; ruled under Mengwi\'s control (1732–1752), to c. 1757/65', '其子；在孟威控制下统治（1732—1752年），至约1757/65年'),
        ('Gusti Ngurah Panji', '古斯蒂·恩古拉·潘吉', 1757, '', 'circa', 'unknown', 'Son; ruled at Sukasada from c. 1757/65', '其子；约1757/65年起统治苏卡萨达'),
        ('Gusti Ngurah Jelantik', '古斯蒂·恩古拉·杰兰蒂克', 1757, 1780, 'circa', 'circa', 'Brother; ruled at Singaraja, defeated by Karangasem (1780)', '其弟；统治新加拉惹，为卡朗阿森所败（1780年）')]:
    add(BUL, en, zh, s, e, sp=sp, ep=ep, nen=nen, nzh=nzh)
for en, zh, s, e, nen, nzh in [
        ('Gusti Gede Karang', '古斯蒂·格德·卡朗', 1806, 1818, 'Son of Gusti Gede Ngurah Karangasem of Karangasem', '卡朗阿森之古斯蒂·格德·恩古拉·卡朗阿森之子'),
        ('Gusti Gede Ngurah Pahang', '古斯蒂·格德·恩古拉·帕杭', 1818, 1822, 'Son; also ruled Karangasem in 1822 (I Dewa Pahang)', '其子；1822年兼治卡朗阿森（伊·德瓦·帕杭）'),
        ('Gusti Made Oka Sori', '古斯蒂·马德·奥卡·索里', 1822, 1825, 'Nephew of Gusti Gede Karang', '古斯蒂·格德·卡朗之侄'),
        ('Gusti Ngurah Made Karangasem', '古斯蒂·恩古拉·马德·卡朗阿森', 1825, 1849, 'Nephew of Gusti Gede Karang; ruled with the patih Gusti Ketut Jelantik; killed in flight in 1849', '古斯蒂·格德·卡朗之侄；与宰相古斯蒂·克图特·杰兰蒂克共治；1849年出逃被杀')]:
    add(BULK or BUL, en, zh, s, e, nen=nen, nzh=nzh)

# ------------------------------------------------------------------ 6. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.gelgel', 'Gelgel', '格尔格尔', 'Gelgel, Klungkung', '格尔格尔（克隆孔）', 'IDN', 'Gelgel, Indonesia', 'Seat of the kings of Bali (Swecapura) to 1686', '至1686年巴厘诸王之王都（斯韦查普拉）')
term('place.klungkung', 'Klungkung', '克隆孔', 'Semarapura', '塞马拉普拉', 'IDN', 'Semarapura', 'Seat of the Dewa Agung from 1686 (Semarapura)', '1686年起德瓦·阿贡之王都（塞马拉普拉）')
term('place.karangasem', 'Karangasem', '卡朗阿森', 'Amlapura', '阿姆拉普拉', 'IDN', 'Amlapura', 'Seat of the kings of Karangasem', '卡朗阿森诸王之王都')
term('place.singaraja', 'Singaraja', '新加拉惹', 'Singaraja', '新加拉惹', 'IDN', 'Singaraja', 'Seat of the kings of Buleleng', '布莱伦诸王之王都')
term('place.mengwi', 'Mengwi', '孟威', 'Mengwi, Badung', '孟威（巴东）', 'IDN', 'Mengwi', 'Seat of the kings of Mengwi', '孟威诸王之王都')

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
NEG = ('A raja ruling through kin, lords (punggawa) and Brahmana priests, with power resting on ritual precedence and alliances (the Balinese negara)', '国王经由宗亲、领主（蓬加瓦）与婆罗门祭司统治，权力系于礼仪地位与联盟（巴厘之“国”）')
HIN = ('Balinese Hinduism (Shaivism with Buddhist and ancestral elements); the Brahmana preceptors of the court', '巴厘印度教（湿婆派兼佛教与祖灵成分）；宫廷之婆罗门国师')
for pid, caps in [(GK, [('place.gelgel', GK_S, 1686, 'true'), ('place.klungkung', 1686, END['gk'], 'false')]), (KL, [('place.klungkung', 1686, END['gk'], 'true')]),
                  (KAR, [('place.karangasem', 1651, END['kar'], 'true')]), (MEN, [('place.mengwi', 1690, END['men'], 'true')]),
                  (BUL, [('place.singaraja', 1660, END['bul'], 'true')]), (BULK, [('place.singaraja', 1806, END['bul'], 'true')])]:
    if not pid:
        continue
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', *NEG, 'probable')
    for cap, a, b, prim in caps:
        if a < e_ and b > s_:
            att(pid, 'capital', cap, 'seat', max(a, s_), min(b, e_), prim, *(('Gelgel was held by Anglurah Agung 1656–1686', '1656—1686年格尔格尔为安格鲁拉·阿贡所据') if cap == 'place.gelgel' else
                                                                       (('Panji Sakti\'s palace at Sukasada; Singaraja the royal town (Puri Singaraja rebuilt by Karangasem in 1780)', '潘吉·沙克蒂之宫在苏卡萨达；新加拉惹为王城（1780年卡朗阿森重建新加拉惹宫）') if (cap == 'place.singaraja' and pid == BUL) else ('', ''))))
    att(pid, 'ethnic_group', 'eth.balinese', 'ruling', s_, e_, 'true')
    att(pid, 'language', 'lang.balinese', 'official', s_, e_, 'true')
    att(pid, 'language', 'lang.old_javanese', 'liturgical', s_, e_, 'false', 'Kawi, the language of the court literature (kakawin) and of the priests', '卡威语，宫廷文学（格卡温）与祭司所用', 'probable')
    att(pid, 'religion', 'rel.hinduism', 'official', s_, e_, 'true', *HIN, 'probable')
att(KAR, 'ethnic_group', 'eth.sasak', 'majority', 1740, 1775, 'false', 'The Muslim Sasak of Lombok, ruled by Karangasem\'s lords after the fall of Selaparang (1740) until separate courts formed (after 1775)', '塞拉帕朗亡（1740年）后至另立诸宫（1775年后）为卡朗阿森领主所治之龙目穆斯林萨萨克人', 'disputed') if any(t['id'] == 'eth.sasak' for t in d.t['vocab/ethnic_groups']) else None

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe_ = int(ph['end']) if ph['end'] else 2026
    ay, py = min(max(int(ay), int(ph['start'])), pe_), min(max(int(py), int(ph['start'])), pe_)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
G = ('gis', 'cliopatria', 'probable')
GD = ('gis', 'cliopatria', 'disputed')
EA = ('estimate', 'enwiki', 'disputed')
POP17 = ('Population: estimate; European sources describe Bali in the early 17th century as densely populated, with more than 300,000 people (enwiki "Gelgel, Indonesia"), far below the 3 M threshold (D).', '人口：估计值；欧洲史料称17世纪初巴厘人口稠密，逾30万（英文维基“格尔格尔”），远低于300万门槛（D）。')
POPS = ('Population: estimate for a Balinese kingdom (one of nine on an island of perhaps 0.5–0.8 million by the 19th century), far below the 3 M threshold (D).', '人口：巴厘一国之估计值（19世纪全岛或50万—80万，分为九国），远低于300万门槛（D）。')
def n(a_en, a_zh, pop=POPS):
    return (a_en + ' ' + pop[0], a_zh + pop[1])
NOTCOUNT = ('Tributaries (Lombok, western Sumbawa, Blambangan) are counted only where Cliopatria draws them as part of the realm (§7b).', '朝贡国（龙目、西松巴哇、布兰邦安）仅在Cliopatria绘入疆域时计入（§7b）。')
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
for sid, s, e in ph_rows(GK):
    if s < 1623:
        M(sid, 7.719, s + 20, *G, 0.3, s + 20, *EA, *n('Area: Cliopatria\'s "Balinese Kingdom" (1519–1608), 7.7 thousand km² (the island of Bali). ' + NOTCOUNT[0], '面积：Cliopatria之“巴厘王国”（1519—1608年），7.7千平方公里（巴厘岛）。' + NOTCOUNT[1], POP17))
    elif s < 1651:
        M(sid, 22.062, 1630, *GD, 0.35, 1630, *EA, *n('Area: Cliopatria\'s "Balinese Kingdom" (1609–1682), 22.1 thousand km², with Lombok and western Sumbawa; Makassar took the Sumbawan interests about 1619 and parts of Lombok, so disputed.', '面积：Cliopatria之“巴厘王国”（1609—1682年），22.1千平方公里，含龙目与西松巴哇；约1619年望加锡夺其松巴哇利益及龙目部分地区，故标争议。', POP17))
    elif s < 1686:
        M(sid, 7.719, s + 2, *GD, 0.3, s + 2, *EA, *n('Area: Cliopatria\'s "Balinese Kingdom" (1683–1686), 7.7 thousand km² (the island); after 1651 the regional lords were independent, so Gelgel\'s own realm was smaller and the figure disputed (D either way).', '面积：Cliopatria之“巴厘王国”（1683—1686年），7.7千平方公里（全岛）；1651年后各地领主自立，格尔格尔实际疆域更小，故标争议（无论如何为D）。', POP17))
    else:
        M(sid, 0.315, s + 10, *EA, 0.05, s + 10, *EA, *n('Area: estimate; the Dewa Agung ruled directly only Klungkung and Nusa Penida (the present regency, 315 km²); Cliopatria draws the whole island as "Bali" (1687–1848), which is the paramountcy of the nine kingdoms, not one polity\'s territory (§7b).', '面积：估计值；德瓦·阿贡直辖仅克隆孔与努沙佩尼达（今县315平方公里）；Cliopatria将全岛绘为“巴厘”（1687—1848年），乃九国之宗主地位，非一政权之领土（§7b）。'))
if KL:
    for sid, s, e in ph_rows(KL):
        M(sid, 0.315, s + 10, *EA, 0.05, s + 10, *EA, *n('Area: estimate; Klungkung and Nusa Penida (the present regency, 315 km²); Cliopatria\'s "Bali" (1687–1848) is the whole island (§7b).', '面积：估计值；克隆孔与努沙佩尼达（今县315平方公里）；Cliopatria之“巴厘”（1687—1848年）为全岛（§7b）。'))
for sid, s, e in ph_rows(KAR):
    if 1692 <= s < 1775:
        M(sid, 5.6, 1750, *EA, 0.3, 1750, *EA, *n('Area: estimate; Karangasem (0.84 thousand km²) with Lombok (4.7), ruled by Karangasem\'s lords, wholly from 1740; not in Cliopatria.', '面积：估计值；卡朗阿森（0.84千平方公里）及其领主所治之龙目（4.7），1740年起全岛；Cliopatria无此实体。'))
    else:
        M(sid, 0.84, s + 10, *EA, 0.1, s + 10, *EA, *n('Area: estimate; the present Karangasem regency (839 km²); not in Cliopatria.' + (' The Balinese courts of Lombok were separate after 1775 and Buleleng (1780–1806) is counted as Karangasem\'s own land only in this phase\'s note, being under its princes (D either way).' if s == 1775 else ''), '面积：估计值；今卡朗阿森县（839平方公里）；Cliopatria无此实体。' + ('1775年后龙目巴厘诸宫自立；布莱伦（1780—1806年）在其王子治下，仅于本注说明（无论如何为D）。' if s == 1775 else '')))
for sid, s, e in ph_rows(MEN):
    M(sid, 0.6, s + 10, *EA, 0.1, s + 10, *EA, *n('Area: estimate; the central plain of southern Bali between Badung and Tabanan (perhaps 0.6 thousand km²); Blambangan and Buleleng as dependants are not counted (§7b); not in Cliopatria.', '面积：估计值；巴东与塔巴南之间之南巴厘中部平原（或0.6千平方公里）；布兰邦安与布莱伦为附属，不计（§7b）；Cliopatria无此实体。'))
for pid in (BUL, BULK):
    if not pid:
        continue
    for sid, s, e in ph_rows(pid):
        M(sid, 1.37 if s < 1806 else 2.2, s + 10, *EA, 0.1 if s < 1806 else 0.15, s + 10, *EA, *n(('Area: estimate; the present Buleleng regency (1,366 km²); Jembrana and Blambangan, held at times, are not added; not in Cliopatria.' if s < 1806 else
                                                                           'Area: estimate; Buleleng (1.37 thousand km²) with Jembrana (0.84), taken under Gusti Gede Karang; not in Cliopatria.'),
                                                                          ('面积：估计值；今布莱伦县（1366平方公里）；时据之任布拉纳与布兰邦安不计；Cliopatria无此实体。' if s < 1806 else
                                                                           '面积：估计值；布莱伦（1.37千平方公里）及古斯蒂·格德·卡朗所取之任布拉纳（0.84）；Cliopatria无此实体。')))

# ------------------------------------------------------------------ 8. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(GK, MAJ, 'split_from', start=GK_S, certainty='probable', source=W, note_en='The Kepakisan house installed by Majapahit (1343) ruled Bali in its own right when Majapahit ceased to act as overlord', note_zh='满者伯夷所立之克帕基桑王室（1343年）于满者伯夷不复行宗主之实时以己名统治巴厘')
if KL:
    rel(GK, KL, 'succeeded_by', start=1686, certainty='certain', source=W, note_en='Dewa Agung Jambe I of the old house took the paramountcy at Klungkung after Anglurah Agung fell (D3 b)', note_zh='安格鲁拉·阿贡战死后旧王室之德瓦·阿贡·詹贝一世于克隆孔继承宗主地位（D3 b）')
rel(KAR, GK, 'split_from', start=1651, certainty='probable', source=W, note_en='Independent when Gelgel fell apart (1651)', note_zh='格尔格尔分裂（1651年）时自立')
rel(BUL, GK, 'split_from', start=1660, certainty='probable', source=W, note_en='Panji Sakti, of the Gelgel house, united the north (c. 1660)', note_zh='格尔格尔王室之潘吉·沙克蒂统一北方（约1660年）')
rel(MEN, GK, 'split_from', start=1690, certainty='probable', source=W, note_en='Founded by the sons of Anglurah Agung after his fall at Gelgel (1686)', note_zh='安格鲁拉·阿贡于格尔格尔战死（1686年）后其子所建')
rel(BUL, MEN, 'vassal_of', start=1732, end=1752, certainty='probable', source=W, note_en='Under Mengwi\'s control, Gusti Alit Panji keeping the throne (I5 holds)', note_zh='在孟威控制下，古斯蒂·阿利特·潘吉保有王位（合于I5）')
if SW['D4'] == 'a':
    rel(BUL, KAR, 'merged_into', start=1780, certainty='probable', source=W, note_en='Conquered by Karangasem (1780); the Panji princes held Singaraja as its dependants', note_zh='为卡朗阿森所征服（1780年）；潘吉诸王子以附庸身份据新加拉惹')
    rel(BULK, KAR, 'split_from', start=1806, certainty='probable', source=W, note_en='An autonomous branch of the Karangasem dynasty from 1806 (enwiki "Buleleng Regency")', note_zh='1806年起为卡朗阿森王朝之自治支系（英文维基“布莱伦县”）')
rel(BLA, GK, 'vassal_of', start=1513, end=1597, certainty='probable', source=W, note_en='A tributary and buffer of Gelgel under Dalem Baturenggong (I5 holds: its own kings)', note_zh='达勒姆·巴图仁贡时为格尔格尔之朝贡国与屏障（合于I5：自有君主）')

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested
# The infobox of "List of monarchs of Bali" shows "a merchant flag attributed to Bali, shown in European sources from the 18th
# century" (Commons "Indonesia stati 2"): a flag-chart attribution to the island, not a dated principal flag of one kingdom
# (§7c D1–D2). No rows.

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(GK, 'Balinese Kingdom', 'same', 'Q12491027', 'Snapshots 1519–1686 (7.7 thousand km²; 22.1 with Lombok 1609–1682)', '快照为1519—1686年（7.7千平方公里；1609—1682年含龙目为22.1）')]
if SW['D3'] == 'a' or KL:
    XW.append((KL or GK, 'Bali', 'part', 'Q3125978', 'Snapshots 1687–1907: the whole island under the Dewa Agung\'s paramountcy; ours is Klungkung\'s own realm', '快照为1687—1907年：德瓦·阿贡宗主下之全岛；本库为克隆孔本国'))
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power); Demak, Mataram and Blambangan (S136) and Ayutthaya (S135) for the region.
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
R[GK] = {GK_S: CC(g('C', 'Rice and cotton cloth carried by Javanese traders; no Balinese merchant class.', '稻米与棉布由爪哇商人转运；无巴厘商人阶层。'), g('B', 'Lombok, western Sumbawa and Blambangan brought under Gelgel\'s suzerainty.', '龙目、西松巴哇与布兰邦安归格尔格尔宗主。'),
                      g('B', 'Nirartha\'s reform and literature: the Hindu-Javanese heritage carried on in Bali.', '尼拉尔塔之改革与文学：印度—爪哇遗产于巴厘延续。'), g('C', 'Dalem with hereditary ministers and Brahmana preceptors.', '达勒姆与世袭大臣、婆罗门国师。')),
         1558: CC(g('C', 'Cloth and rice trade; more than 300,000 people (European sources).', '布与米之贸易；逾三十万人（欧洲史料）。'), g('C', 'Two court rebellions; defeat by Pasuruan and loss of Blambangan.', '两次朝中叛乱；败于岩望、失布兰邦安。'),
                  g('B', 'Court literature and temple culture of the Gelgel age.', '格尔格尔时代之宫廷文学与神庙文化。'), g('C', 'Rebellions under Bekung, then a long stable reign.', '贝昆时叛乱，继以长期安定之治。')),
         1623: CC(g('C', 'Pepper-for-cloth trade through the Pasisir traders.', '经北岸商人以布易胡椒。'), g('B', 'Repelled Mataram (1639) and kept Blambangan; lost Sumbawa to Makassar.', '击退马打兰（1639年），保布兰邦安；松巴哇失于望加锡。'),
                  g('B', 'Gelgel temples and court arts.', '格尔格尔诸庙与宫廷艺术。'), g('C', 'The minister\'s power growing beside an old king.', '老王之侧首相权力日增。')),
         1651: CC(g('D', 'Trade disrupted by the civil war.', '贸易为内战所阻。'), g('D', 'Civil war; the regional lords broke away.', '内战；各地领主离去。'),
                  g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'The realm fell apart on a ruler\'s death.', '君主卒而国土瓦解。')),
         1656: CC(g('C', 'Gelgel\'s trade with Batavia continued at a lower level.', '格尔格尔与巴达维亚之贸易以较低规模延续。'), g('C', 'Held Gelgel against rival lords for thirty years.', '据格尔格尔抗诸领主三十年。'),
                  g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A usurping minister opposed by the regional lords.', '为各地领主所反对之篡位首相。')),
         1686: CC(g('C', 'A small realm living on rice and the Kusamba port.', '倚稻米与库萨巴港之小国。'), g('C', 'Ritual precedence without force over the other kingdoms.', '对他国仅有礼仪首位而无武力。'),
                  g('B', 'Klungkung the ritual centre: Kamasan painting and the Parthayana kakawin.', '克隆孔为礼仪中心：卡玛桑绘画与《帕尔塔亚纳》格卡温。'), g('C', 'Direct rule only over Klungkung and Nusa Penida.', '直辖仅克隆孔与努沙佩尼达。')),
         1736: CC(g('C', 'Small agrarian realm.', '小型农业国。'), g('C', 'Wars with Gelgel\'s side branch and Karangasem.', '与格尔格尔旁支及卡朗阿森交战。'),
                  g('B', 'The courts of Klungkung and Gelgel kept the old arts and texts.', '克隆孔与格尔格尔宫廷传承旧艺术与文献。'), g('D', 'A mentally ill king deposed with outside help.', '精神失常之王借外力被废。')),
         1790: CC(g('C', 'The port of Kusamba and the slave and opium trade.', '库萨巴港及奴隶、鸦片贸易。'), g('C' if D1 == 'a' else 'B', 'Kept its standing among the kingdoms.' if D1 == 'a' else 'Killed General Michiels at Kusamba (1849).', '保其于诸国中之地位。' if D1 == 'a' else '于库萨巴击杀米希尔斯将军（1849年）。'),
                  g('B', 'The Babad Dalem tradition and the court as the arbiter of ritual.', '《达勒姆纪》传统，宫廷为礼仪之裁断者。'), g('C', 'A regency, then a king and queen ruling together.', '先摄政，后王与女王共治。'))}
if D1 == 'c':
    R[GK][1849] = CC(g('C', 'Rice and local trade under nominal Dutch suzerainty.', '荷兰名义宗主下之稻米与本地贸易。'), g('C', 'Joined the destruction of Mengwi (1891); fell in the puputan.', '参与灭孟威（1891年）；终于“普普坦”。'),
                     g('B', 'Klungkung the ritual centre of Bali to the end.', '克隆孔至终为巴厘礼仪中心。'), g('C', 'An active king intervening in the other kingdoms.', '积极干预他国之君主。'))
if KL:
    R[KL] = {k: v for k, v in R[GK].items() if k >= 1686}
    R[GK] = {k: v for k, v in R[GK].items() if k < 1686}
R[KAR] = {1651: LL(g('C', L + 'rice farming of eastern Bali.', LZ + '东巴厘稻作。'), g('B', 'Prepared and led the conquest of western Lombok.', '筹划并领导征服西龙目。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A lord\'s line ruling in its own right.', '领主世系以己名统治。')),
          1692: CC(g('C', 'Lombok\'s rice and the trade of Ampenan.', '龙目之稻米与安佩南之贸易。'), g('B', 'Conquered Lombok (1692–1740) against Makassar and Bima.', '抗望加锡与比马而征服龙目（1692—1740年）。'),
                   g('C', 'Balinese court culture carried to Lombok.', '巴厘宫廷文化传入龙目。'), g('C', 'Rule over Lombok through Balinese lords.', '经由巴厘领主统治龙目。')),
          1775: CC(g('C', 'Rice and the slave trade.', '稻米与奴隶贸易。'), g('B', 'Conquered Buleleng and Jembrana; set up a Dewa Agung.', '征服布莱伦与任布拉纳；扶立德瓦·阿贡。'),
                   g('C', 'Palaces and water gardens of Karangasem.', '卡朗阿森之宫殿与水宫。'), g('B', 'The strongest kingdom of Bali, placing princes on other thrones.', '巴厘最强之国，立王子于他国之位。'))}
if D1 == 'a':
    R[KAR][1806] = CC(g('C', 'Rice and the slave trade.', '稻米与奴隶贸易。'), g('C', 'Lost to Buleleng (1822) and in Lombok (1838).', '败于布莱伦（1822年）与龙目（1838年）。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Usurpation and kings placed by Buleleng\'s house.', '篡位与布莱伦一系所立之君。'))
else:
    R[KAR][1806] = CC(g('C', 'Rice and the slave trade.', '稻米与奴隶贸易。'), g('C', 'Fought the British in Blambangan (1814); lost to Buleleng (1822).', '于布兰邦安抗英军（1814年）；败于布莱伦（1822年）。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Deposition and usurpation (1822, 1828).', '废立与篡位（1822、1828年）。'))
    R[KAR][1838] = CC(g('C', 'Rice and the slave trade.', '稻米与奴隶贸易。'), g('D', 'Taken by Lombok\'s troops; the raja died in a puputan.', '为龙目军所取；国王行“普普坦”而死。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'A king placed by Buleleng\'s house; the realm lost in 1849.', '布莱伦一系所立之君；1849年失国。'))
R[MEN] = {1690: LL(g('C', L + 'rice of the southern plain.', LZ + '南部平原之稻米。'), g('B', 'Expanded over the southern plain from Jimbaran to Kapal.', '自金巴兰至卡帕尔向南部平原扩张。'),
                   g('B', 'The state temple Pura Taman Ayun.', '国寺塔曼阿云。'), g('C', 'A new house founded by a fallen minister\'s sons.', '败亡首相诸子所建之新王室。')),
          1722: CC(g('C', 'Rice and the tribute of Blambangan.', '稻米与布兰邦安之贡赋。'), g('B', 'Took Buleleng (1732) and held Blambangan across the strait.', '取布莱伦（1732年），隔海据布兰邦安。'),
                   g('C', 'Taman Ayun and the court of Mengwi.', '塔曼阿云与孟威宫廷。'), g('C', 'Rule over dependants through kin.', '经由宗亲统治附属。')),
          1767: LL(g('C', L + 'rice farming.', LZ + '稻作。'), g('C', 'Blambangan lost to the VOC.', '布兰邦安失于荷兰东印度公司。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A long regency by a queen mother.', '太后长期摄政。')),
          1807: LL(g('C', L + 'rice farming.', LZ + '稻作。'), g('C', 'Wars with Badung and the Bugis; subordinate to Badung (1829).', '与巴东及布吉人交战；从属巴东（1829年）。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Brief reigns and a widow beside the king.', '短暂在位与王侧之遗孀。'))}
if D1 == 'c':
    R[MEN][1843] = LL(g('C', L + 'rice farming.', LZ + '稻作。'), g('D', 'Destroyed by its neighbours (1891).', '为邻国所灭（1891年）。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A shrinking realm divided by its neighbours.', '日蹙之国为邻国所分。'))
R[BUL] = {1660: LL(g('C', 'The port of Buleleng.', '布莱伦港。'), g('B', 'United the north; took Jembrana; expedition to Blambangan (1697).', '统一北方；取任布拉纳；远征布兰邦安（1697年）。'),
                   g('C', L + 'remembered in the Babad Buleleng.', LZ + '见于《布莱伦纪》。'), g('B', 'Panji Sakti\'s united north Balinese kingdom.', '潘吉·沙克蒂所统一之北巴厘王国。')),
          1699: LL(g('C', 'The port of Buleleng.', '布莱伦港。'), g('C', 'Revolts of Jembrana and Karangasem.', '任布拉纳与卡朗阿森之叛。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Struggles for power after the founder.', '开国者身后之权力之争。')),
          1732: LL(g('C', 'The port of Buleleng.', '布莱伦港。'), g('D', 'Conquered and controlled by Mengwi.', '为孟威征服并控制。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A king under Mengwi\'s control.', '孟威控制下之国王。')),
          1752: LL(g('C', 'The port of Buleleng.', '布莱伦港。'), g('C', 'Regained independence; lost to Karangasem (1780).', '复独立；败于卡朗阿森（1780年）。'),
                   g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'The realm split between Sukasada and Singaraja.', '国分苏卡萨达与新加拉惹。'))}
RK = {1806: CC(g('B', 'The main port of Bali for the slave and opium trade.', '巴厘奴隶与鸦片贸易之主港。'), g('B', 'Took Jembrana and Karangasem; fought the British (1814).', '取任布拉纳与卡朗阿森；抗英军（1814年）。'),
               g('C', L + 'little new.', LZ + '少有新作。'), g('C', 'A branch of the Karangasem house ruling the north.', '卡朗阿森王室之支系统治北方。')),
      1825: CC(g('B', 'Buleleng\'s port trade, the reef right over wrecks.', '布莱伦之港口贸易与船难搁浅物权。'), g('B' if D1 == 'a' else 'B', 'Conquered Karangasem (1838).' if D1 == 'a' else 'Jelantik\'s forts beat the 1848 expedition; fell at Jagaraga (1849).', '征服卡朗阿森（1838年）。' if D1 == 'a' else '杰兰蒂克之要塞挫1848年远征；贾加拉加陷落（1849年）。'),
               g('C', L + 'little new.', LZ + '少有新作。'), g('B', 'A king and an able patih, Gusti Ketut Jelantik.', '国王与干练之宰相古斯蒂·克图特·杰兰蒂克。'))}
if BULK:
    R[BULK] = RK
else:
    R[BUL].update(RK)
RSRC = {GK: 'enwiki;cliopatria', KL: W, KAR: W, MEN: W, BUL: W, BULK: 'enwiki;teeuwen_baliwars'}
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

d.save()
print('S137: switches', SW, 'new', NEW, 'phases', {k: len(v) for k, v in PH.items()})
