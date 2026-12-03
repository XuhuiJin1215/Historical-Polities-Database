"""S134 — S3-G02-B6: Burma 1287–1885 — the sixth Southeast Asia batch.
PROPOSED 2026-11-12. Report notes/sessions/2026-11-12-S134-G02-B6.md. Template: changes/S133_G02_B5.py.

Polities (6): Hanthawaddy kingdom P00611, Kingdom of Ava P00662, Kingdom of Mrauk U P00709, Prome kingdom P00745,
Toungoo dynasty P00746, Konbaung dynasty P00887.
Adds (S128 plan, R3 b: Tai müang tested singly): Möng Mao, Hsenwi, Möng Yang; §3.3 (settled in S128): Restored Hanthawaddy.
Records: Möng Kawng, Kale, Hsipaw, Yawnghwe, Mong Nai (S128 C062, split here); the Shan States as a collective (C065);
the Karenni States and Kantarawaddy (C111, D5); Kengtung (C063) deferred to B7 with Lan Na.

Switches (recommendation first; see the report):
  D1 The Toungoo state in 1599 (standards §2 R3: a state that loses its core or capital and is re-established elsewhere,
     where historiography treats the result as a distinct regime, is a new polity):
      'a' split: First Toungoo Empire 1510–1599 (P00746) and Restored Toungoo dynasty 1599–1752 (new): Pegu fell on
          19 December 1599 and Nanda was carried off; Nyaungyan, who had held Ava as his own since 1597, re-founded the
          kingdom from Upper Burma ("Nyaungyan Restoration", "Restored Toungoo"; Lieberman; enwiki has a separate article
          for the First Toungoo Empire; Britannica on Nanda Bayin: the brothers "dismembered the last remnants of
          Bayinnaung's empire").
    | 'b' one polity 1510–1752 (legacy): the same house, with no interregnum (Nyaungyan was proclaimed the day Nanda fell);
          the 1599 collapse is a phase boundary.
  D2 Mrauk U's start (carried from S131):
      'a' 1429: Saw Mon (Narameikhla), the Launggyet heir, restored with a Bengal army (18 April 1429, Rakhine Razawin Thit);
          a state founded behind a foreign army by its own leaders passes I2 T3 from its foundation (standards S128 R5 note);
          the tributary years to Bengal are a phase and a vassal_of row.
    | 'b' 1437: from Min Khayi's annexation of Sandoway and Ramu, when the enwiki infobox ends the vassal status
          (Britannica dates the kingdom 1433–1785).
  D3 Hsenwi's end (R3 b: the Burmese crown's appointment of saopha from Bayinnaung's conquests is a V1 failure):
      'a' 1557: Bayinnaung's conquest of the cis-Salween Shan states; Hsenwi's levies served in his wars (I5 V3).
    | 'b' 1606: the Ming shi (ch. 315): Burma besieged Mubang with 300,000 men, carried off its ruler and installed Si Li of
          Mengmi; "Mubang then perished" (木邦遂亡).
  D4 Möng Yang's start:
      'a' c. 1449: after the fourth Luchuan campaign the Si house of Möng Mao held Möng Yang under Silu and Si Bufa; the Ming
          gave the land to Ava on paper (1449) but "Burma could not take it" (Ming shi ch. 315; 1451 embassy).
    | 'b' c. 1470: from the end of the Ava overlordship claimed by Burmese inscriptions ("until the 1470s", enwiki).
  D5 Kantarawaddy (S128 C111):
      'a' recorded i4: no account of its rulers or government before the 1870s ("no historical data on the Karenni States
          before the 19th century", enwiki); its 17 years of independence rest on the Anglo-Burmese agreement of 1875.
    | 'b' recorded defer (to the region close, with the Karenni sources).

Run from the repo root:  python changes/S134_G02_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S134_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
d = Data('.', session='S134')
DATE = '2026-11-12'
W = 'enwiki'
HAN, AVA, MRU, PRO, TOU, KON = 'P00611', 'P00662', 'P00709', 'P00745', 'P00746', 'P00887'
PAGAN, LEMRO, SUKH, AYU, LANNA, BENGAL, MUGHAL, MING, QING, YUAN, UK, MANIPUR, AHOM, SMING = (
    'P00344', 'P01591', 'P00585', 'P00655', 'P00618', 'P00656', 'P00782', 'P00664', 'P00831', 'P00603', 'P00859', 'P01391', 'P01380', 'P00839')
SEA, EA = 'reg.southeast_asia', 'reg.east_asia'

# ------------------------------------------------------------------ sources
for args in [
        ('mingshi314_ws', 'Zhang Tingyu et al., Ming shi (明史), ch. 314, Yunnan native officials 2 (雲南土司二: … 麓川、平緬), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/明史/卷314', DATE,
         'Read in the built-in browser through the Wikisource API: Si Lunfa submitted in Hongwu 15 (1382) and was made Pacification Commissioner of Pingmian, of Luchuan-Pingmian from 1384; his attacks of 1385–1388 and Mu Ying\'s victory; Dao Ganmeng\'s revolt and the Ming army\'s restoration of Si Lunfa (1398); Si Xingfa (1404) and Si Renfa (1413); the Luchuan wars'),
        ('mingshi315_ws', 'Zhang Tingyu et al., Ming shi (明史), ch. 315, Yunnan native officials 3 (雲南土司三: 緬甸 … 木邦、孟養 …), read on Chinese Wikisource', 'https://zh.wikisource.org/wiki/明史/卷315', DATE,
         'Read: Mubang (Hsenwi) — native prefect Han Difa at the end of the Jianwen era, Pacification Commission from 1404, wars with Ava (1413) and Luchuan (1440–1442), the carving out of Mengmi (1484), Burma\'s siege of 1606 after which "Mubang then perished"; Mengyang (Möng Yang) — Ava seized it in 1406, Si Renfa held it, the Ming gave it to Ava in 1449, but Si Bufa held it ("Burma could not take it", 1451) and his successors acted as its lords'),
        ('britannica_toungoo', 'Encyclopaedia Britannica, "Toungoo dynasty"', 'https://www.britannica.com/topic/Toungoo-dynasty', DATE,
         'Read through a search extract: Minkyinyo (1486–1531) usually considered the founder; "the dating of the dynasty may be considered either 1486–1752 or 1531–1752"; suzerainty over much of Laos and the Chao Phraya valley'),
        ('britannica_nanda_bayin', 'Encyclopaedia Britannica, "Nanda Bayin"', 'https://www.britannica.com/biography/Nanda-Bayin', DATE,
         'Read through a search extract: in 1599 Nanda Bayin\'s brothers, the viceroys of Toungoo, Prome and Ava, revolted, besieged Pegu with the king of Arakan, took him prisoner and dismembered the last remnants of Bayinnaung\'s empire'),
        ('britannica_mrohaung', 'Encyclopaedia Britannica, "Arakanese Kingdom of Mrohaung"', 'https://www.britannica.com/place/Arakanese-Kingdom-of-Mrohaung', DATE,
         'Read through a search extract: the kingdom 1433–1785; after Sandathudamma\'s death (1684) internal disorder, another 25 kings before Bodawpaya deposed Thamada (1785)'),
        ('britannica_alaungpaya', 'Encyclopaedia Britannica, "Alaungpaya" and "Alaungpaya Dynasty"', 'https://www.britannica.com/biography/Alaungpaya', DATE,
         'Read through search extracts: king 1752–1760; Binnya Dala of Pegu took Ava in 1752; Alaungpaya took Pegu (1757); the dynasty 1752–1885, the British annexing Upper Burma on 1 January 1886'),
        ('britannica_wareru', 'Encyclopaedia Britannica, "Wareru" and "Mon kingdom"', 'https://www.britannica.com/biography/Wareru', DATE,
         'Read through search extracts: after the Mongols sacked Pagan (1287) Wareru and Tarabya drove the Burmese out of the delta and re-established Mon independence, with the capital at Martaban; the Mon rose in the mid-18th century and re-established Pegu, which Alaungpaya razed in 1757')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

# ------------------------------------------------------------------ 1. polities: enwiki titles, founders, codes
for pid, title, src in [(HAN, 'Hanthawaddy kingdom', 'enwiki;britannica_wareru'), (AVA, 'Kingdom of Ava', W), (MRU, 'Kingdom of Mrauk U', 'enwiki;britannica_mrohaung'),
                        (PRO, 'Prome kingdom', W), (TOU, 'Toungoo dynasty' if SW['D1'] == 'b' else 'First Toungoo Empire', 'enwiki;britannica_toungoo'),
                        (KON, 'Konbaung dynasty', 'enwiki;britannica_alaungpaya')]:
    d.set_polity(pid, enwiki=title, source=src)
d.set_polity(MRU, present_day_codes='MMR;BGD', source='enwiki;cliopatria')
d.set_polity(KON, present_day_codes='MMR;THA', source='enwiki;cliopatria')
d.set_polity(TOU, present_day_codes='MMR;THA', source='enwiki;cliopatria')
if SW['D1'] == 'a':
    d.set_polity(TOU, name_en='First Toungoo Empire', name_zh='第一东吁帝国', source='enwiki;britannica_toungoo')

# ------------------------------------------------------------------ 2. adds (S128 screening)
def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='MMR', region=SEA):
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

R3N = ('Tai müang tested singly (standards v1.42 R3 b): ', '泰族勐逐一检验（标准v1.42 R3 b）：')
MMAO = newp('mongmao', codes='CHN;MMR', fields={'name_en': 'Möng Mao', 'name_zh': '麓川', 'enwiki': 'Möng Mao', 'founder_en': 'Si Kefa', 'founder_zh': '思可法', 'region2_id': EA},
    spans=[{'start': 1335, 'end': 1444, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;mingshi314_ws',
            'note_en': 'S3-G02-B6 (S134): the Tai Mao state of the Shweli valley (Luchuan and Pingmian in the Yuan and Ming records), with its capital at Selan near Ruili; region Southeast Asia with East Asia as a second region (its core is in Yunnan, its history in the Shan and Burmese records). ' + R3N[0] + 'from Si Kefa (Hsö Hkan Hpa), whose accession the chronicles place about 1335 and who defeated four Yuan expeditions (1342–1348), held Hsenwi and Möng Mit and sacked Sagaing and Pinya (1364), it acted as an independent power; Yuan and Ming titles (Pacification Commissioner of Pingmian 1355, of Luchuan-Pingmian 1384) were investiture, and it fought the Ming in 1385–1388. In 1397 Dao Ganmeng drove out Si Lunfa, whom a Ming army restored in 1398 (the house\'s own ruler, not an appointee: I5 V1 holds). Ends when the third Luchuan–Pingmian campaign took its capital again (1444) and its core became Möng Wan (Longchuan) under a new house; the Si house fled to Möng Yang (succeeded_by). Nominal start: 1276 (the Yuan Luchuan route; the chronicles carry the line back to the 6th century). ' + T_A[0] + 'the Yuan court\'s record of the expeditions of 1342–1348 and the Ming records from 1382 (Ming shi ch. 314), within the first half.',
            'note_zh': 'S3-G02-B6（S134）：瑞丽江流域之傣卯国（元明记载作麓川、平缅），都者阑（近瑞丽）；区域为东南亚，第二区域为东亚（核心在云南，史事见于掸族与缅甸记载）。' + R3N[1] + '思可法（混函法）即位，诸纪年多置于约1335年，其击败元军四次征讨（1342—1348年），据木邦、孟密，破实皆、彬牙（1364年），自此为独立之国；元、明所授官职（1355年平缅宣慰使、1384年麓川平缅宣慰使）为册封，1385—1388年且与明交战。1397年刀干孟逐思伦发，1398年明军送还复位（为本家族之君而非委任者：合于I5 V1）。以麓川第三次征讨再破其都（1444年）、其核心改为陇川而易主为止；思氏奔孟养（succeeded_by）。名义起始：1276年（元麓川路；诸纪年将世系上溯至6世纪）。' + T_A[1] + '元廷所记1342—1348年征讨及1382年起之明代记载（《明史》卷314），在前半期。'}],
    phases=[P(1335, 1382, 'Si Kefa and his sons', '思可法及其子',
              'From Si Kefa\'s accession (c. 1335): the Yuan expeditions repelled, the conquests to Assam, Kale and Hsenwi, the destruction of Sagaing and Pinya (1364), and the short reigns after his death, until Si Lunfa\'s accession (1382).',
              '自思可法即位（约1335年）起：击退元军，征服至阿萨姆、葛礼与木邦，毁实皆、彬牙（1364年），其卒后诸君在位短暂，至思伦发即位（1382年）止。'),
            P(1382, 1413, 'Si Lunfa and Si Hangfa', '思伦发与思行发',
              'From Si Lunfa\'s accession and submission to the Ming (1382): the Ming war of 1385–1388, the invasion of Ava (1393), Dao Ganmeng\'s revolt and the Ming restoration (1397–1398), and the waning of the realm under Si Hangfa, until Si Renfa\'s accession (1413).',
              '自思伦发即位并归附明朝（1382年）起：1385—1388年之明麓战争，侵阿瓦（1393年），刀干孟之乱与明军送还（1397—1398年），思行发时国势衰退，至思任发即位（1413年）止。'),
            P(1413, 1444, 'Si Renfa and the Luchuan–Pingmian campaigns', '思任发与麓川之役',
              'From Si Renfa\'s accession (1413): the reconquest of Möng Yang (1426) and the raids into Ming Yunnan, the Ming campaigns of 1438, 1441 and 1443, the fall of the capital (1442) and its second fall (1444).',
              '自思任发即位（1413年）起：复取孟养（1426年），侵扰明属云南，明1438、1441、1443年三征，都城陷落（1442年）与再陷（1444年）止。')],
    src='enwiki;mingshi314_ws', reason='S3-G02-B6 (S134): S128 C059 add (R3 b)')

HSW_END = 1557 if SW['D3'] == 'a' else 1606
HSW = newp('hsenwi', fields={'name_en': 'Hsenwi', 'name_zh': '木邦', 'enwiki': 'Hsenwi State'},
    spans=[{'start': 1402, 'end': HSW_END, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;mingshi315_ws',
            'note_en': 'S3-G02-B6 (S134): Hsenwi (Theinni; Mubang 木邦 in the Ming records), the largest of the cis-Salween Shan states. ' + R3N[0] + 'a dependant of Möng Mao until Si Lunfa\'s death (1399); from the end of the Jianwen era its native prefect Han Difa sent tribute on his own, and the Ming made Mubang a pacification commission (1404). Ming investiture and the confirmation of the house\'s own heirs are not a V1 failure; Hsenwi fought Ava (1413) and Möng Mao (1440–1442) and quarrelled with Mengmi, which the Ming carved out of it (1484). '
                       + ('Ends with Bayinnaung\'s conquest of the cis-Salween Shan states (1557), after which its saophas served in his wars and did homage at Pegu (I5 V3; R3 b, S134 D3 a); nominally continued as a Ming commission until the Burmese siege of 1606 and as a Burmese tributary until 1888. '
                          if SW['D3'] == 'a' else
                          'Ends when Burma took the city after a siege, carried off its ruler and installed Si Li of Mengmi (1606): "Mubang then perished" (Ming shi ch. 315; S134 D3 b); the years after Bayinnaung\'s conquest (1557) are a phase. ')
                       + T_A[0] + 'the Ming records of Han Difa\'s tribute and the commission of 1404 (Ming shi ch. 315), within the first half.',
            'note_zh': 'S3-G02-B6（S134）：木邦（登尼；明代作木邦），萨尔温江西岸最大之掸邦。' + R3N[1] + '思伦发卒（1399年）前为麓川属地；建文末其土知府罕的法自行入贡，明于1404年改木邦为军民宣慰使司。明之册封及认可本家族继承人不构成V1失败；木邦曾攻阿瓦（1413年）、麓川（1440—1442年），并与明自其地析置之孟密（1484年）相争。'
                       + ('以莽应龙征服萨尔温江西岸诸掸邦（1557年）而止，其后土司为其出征并赴勃固朝觐（I5 V3；R3 b，S134 D3 a）；名义上作为明之宣慰司延续至1606年缅围木邦，作为缅甸朝贡邦延续至1888年。'
                          if SW['D3'] == 'a' else
                          '以缅军围城、掳其宣慰并立孟密思礼（1606年）而止：“木邦遂亡”（《明史》卷315；S134 D3 b）；莽应龙征服（1557年）后为一阶段。')
                       + T_A[1] + '明代所记罕的法入贡及1404年设宣慰司（《明史》卷315），在前半期。'}],
    phases=[P(1402, 1444, 'Mubang commission and the Luchuan wars', '木邦宣慰司与麓川之役',
              'From Han Difa\'s first tribute (c. 1402): the pacification commission (1404), the war on Ava (1413) and Hsenwi\'s part in the Ming campaigns against Möng Mao, until Möng Mao\'s fall (1444).',
              '自罕的法首次入贡（约1402年）起：设宣慰司（1404年），攻阿瓦（1413年），参与明征麓川，至麓川灭亡（1444年）止。'),
            P(1444, 1527, 'After Möng Mao', '麓川之后',
              'From the fall of Möng Mao (1444): the lands granted by the Ming, the succession feud of 1453 and the long war with Mengmi, until the Shan conquest of Ava (1527).',
              '自麓川灭亡（1444年）起：明所赐之地，1453年继承之争，与孟密长年相争，至掸人取阿瓦（1527年）止。'),
            P(1527, 1557, 'In the Shan confederation', '掸邦联盟时期',
              'From the Shan conquest of Ava (1527): Hsenwi among the saophas who held Ava and fought Toungoo, until Bayinnaung\'s conquest of the Shan states (1557).',
              '自掸人取阿瓦（1527年）起：木邦与据阿瓦之诸土司共抗东吁，至莽应龙征服诸掸邦（1557年）止。')]
           + ([P(1557, 1606, 'Between Toungoo and the Ming', '东吁与明之间',
                 'From Bayinnaung\'s conquest (1557): Hsenwi under Burmese overlordship, the Ming commission revived after the Burmese defeat at Yaoguan (1584), until the Burmese siege and the end of the house (1606).',
                 '自莽应龙征服（1557年）起：受缅宗主，姚关败缅（1584年）后明复设宣慰，至缅围城、其家族告终（1606年）止。')] if SW['D3'] == 'b' else []),
    src='enwiki;mingshi315_ws', reason='S3-G02-B6 (S134): S128 C060 add (R3 b)')

MY_START = 1449 if SW['D4'] == 'a' else 1470
MYANG = newp('mongyang', fields={'name_en': 'Möng Yang', 'name_zh': '孟养', 'enwiki': 'Möng Yang'},
    spans=[{'start': MY_START, 'end': 1557, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;mingshi315_ws',
            'note_en': 'S3-G02-B6 (S134): Möng Yang (Mohnyin; Mengyang 孟養 in the Ming records), the Shan state of the upper Irrawaddy around Mohnyin. ' + R3N[0] + 'Ava seized it in 1406 and installed a Burmese prince, Möng Mao held it under Si Renfa (1426–1442), and the Ming gave it to Ava on paper in 1449. '
                       + ('Counted from c. 1449, when Silu and Si Bufa of the Möng Mao house held it after the fourth Luchuan campaign; Si Bufa asked the Ming for it in 1451, and "although the court refused, Bufa had already occupied it, and Burma could not take it" (Ming shi ch. 315; S134 D4 a). Ava\'s claim to overlordship until the 1470s (Burmese inscriptions) was intermittent and nominal (enwiki). '
                          if SW['D4'] == 'a' else
                          'Counted from c. 1470, when the overlordship of Ava that Burmese inscriptions claim came to an end (S134 D4 b); nominal start c. 1449 (the Si house\'s hold after the fourth Luchuan campaign). ')
                       + 'Under Sawlon it led the Shan saophas who sacked Ava (1525) and put his son Thohanbwa on its throne (1527); the Ava throne under the Shan kings stays with Ava (S128). Ends with Bayinnaung\'s conquest (6 March 1557; R3 b). ' + T_A[0] + 'the Ming record of Si Bufa\'s embassy (1451) and of Si Hongfa\'s and Si Lufa\'s tribute as lords of Mengyang (Ming shi ch. 315), within the first half.',
            'note_zh': 'S3-G02-B6（S134）：孟养（莫宁；明代作孟养），伊洛瓦底江上游莫宁一带之掸邦。' + R3N[1] + '1406年阿瓦夺其地并立缅甸王子，思任发据之（1426—1442年），1449年明以其地纸面上授阿瓦。'
                       + ('自约1449年起算，其时麓川思氏之思陆、思卜发于明第四次征讨后据之；1451年思卜发请管孟养旧地，“时朝命虽不许，然卜发已潜据之，即缅甸不能夺也”（《明史》卷315；S134 D4 a）。缅甸碑铭称阿瓦宗主权延至1470年代，然属时断时续之名义（英文维基）。'
                          if SW['D4'] == 'a' else
                          '自约1470年起算，即缅甸碑铭所称阿瓦宗主权结束之时（S134 D4 b）；名义起始约1449年（麓川第四次征讨后思氏据之）。')
                       + '思伦（苏隆）时率诸掸邦土司破阿瓦（1525年），立其子思洪法为阿瓦王（1527年）；掸王所据之阿瓦王位仍属阿瓦（S128）。以莽应龙征服（1557年3月6日；R3 b）而止。' + T_A[1] + '明代所记思卜发遣使（1451年）及思洪发、思陆发以孟养之主入贡（《明史》卷315），在前半期。'}],
    phases=[P(MY_START, 1519, 'The Si house at Möng Yang', '孟养之思氏',
              ('From the Si house\'s hold after the fourth Luchuan campaign (c. 1449): the Ming boundary stone on the Irrawaddy, Si Bufa\'s and Si Hongfa\'s tribute, and Si Lufa\'s wars with Mengmi and Hsenwi, until Sawlon\'s accession (1519).'
               if SW['D4'] == 'a' else
               'From the end of Ava\'s claimed overlordship (c. 1470): the raids into Ava, the Kabaw valley, Bhamo and Kale, and Si Lufa\'s wars with Mengmi and Hsenwi, until Sawlon\'s accession (1519).'),
              ('自麓川第四次征讨后思氏据有其地（约1449年）起：伊洛瓦底江之界碑，思卜发、思洪发入贡，思陆发与孟密、木邦交战，至思伦即位（1519年）止。'
               if SW['D4'] == 'a' else
               '自阿瓦所称宗主权结束（约1470年）起：侵扰阿瓦、葛宝谷、八莫与葛礼，思陆发与孟密、木邦交战，至思伦即位（1519年）止。')),
            P(1519, 1557, 'Sawlon and the Shan conquest of Ava', '思伦与掸人取阿瓦',
              'From Sawlon\'s accession (1519): the invasions of Ava, the sack of 1525 and the conquest of 1527, the attack on Prome (1532), his murder (1533) and the confederation\'s wars with Toungoo, until Bayinnaung\'s conquest (1557).',
              '自思伦即位（1519年）起：侵阿瓦，1525年破城、1527年征服，攻卑谬（1532年），其遇弑（1533年）及联盟与东吁之战，至莽应龙征服（1557年）止。')],
    src='enwiki;mingshi315_ws', reason='S3-G02-B6 (S134): S128 C061 add (R3 b)')

RHAN = newp('rhan', fields={'name_en': 'Restored Hanthawaddy Kingdom', 'name_zh': '复兴勃固王朝', 'enwiki': 'Restored Hanthawaddy Kingdom', 'founder_en': 'Smim Htaw Buddhaketi', 'founder_zh': '斯敏陶·佛陀吉提'},
    spans=[{'start': 1740, 'end': 1757, 'certainty': 'certain', 'source': 'enwiki;britannica_wareru;britannica_alaungpaya',
            'note_en': 'S3-G02-B6 (S134): the Mon kingdom at Pegu that grew out of the revolt of 29 November 1740, when the local court killed the governor appointed by Ava and elected Smim Htaw Buddhaketi king (8 December 1740). A new polity (S128: 188 years after Hanthawaddy\'s end and under another house, §3.3 fails; linked by restoration_of). It held Lower Burma to Prome and Toungoo by 1745, took Ava (23 March 1752) and ended the Toungoo dynasty, and fell to Alaungpaya, who took Pegu on 6 May 1757 (Britannica: the Mon kingdom "lasted only some 10 years"). ' + T_A[0] + 'the contemporary French and English East India Company records and the Burmese chronicles, within the first half.',
            'note_zh': 'S3-G02-B6（S134）：勃固之孟族王国，起于1740年11月29日之起事：当地朝臣杀阿瓦所派总督，推斯敏陶·佛陀吉提为王（1740年12月8日）。为新政权（S128：距勃固王朝之亡188年且王室不同，不合§3.3；以restoration_of关联）。1745年已据下缅甸至卑谬、东吁，1752年3月23日取阿瓦，终结东吁王朝，后亡于雍笈牙，其1757年5月6日取勃固（大英百科：孟族王国“仅存约十年”）。' + T_A[1] + '同时代法国与英国东印度公司之记载及缅甸编年史，在前半期。'}],
    phases=[P(1740, 1747, 'Smim Htaw Buddhaketi', '斯敏陶·佛陀吉提',
              'Short phase: a reign with its own character, the first years of the revived kingdom. From the Pegu revolt (1740): the annual raids up the Irrawaddy and the conquest of Lower Burma to Prome and Toungoo, until Binnya Dala took power (1747).',
              '短阶段：复国之初，自成一期。自勃固起事（1740年）起：每年沿伊洛瓦底江北犯，取下缅甸至卑谬、东吁，至宾尼亚·达拉掌权（1747年）止。'),
            P(1747, 1757, 'Binnya Dala', '宾尼亚·达拉',
              'From Binnya Dala\'s accession (1747): the invasion of Upper Burma and the capture of Ava (1752), the failed counter-offensive (1754), the execution of the Toungoo captives, until Alaungpaya took Pegu (1757).',
              '自宾尼亚·达拉即位（1747年）起：侵上缅甸并取阿瓦（1752年），1754年反攻失败，处死东吁俘虏，至雍笈牙取勃固（1757年）止。')],
    src='enwiki;britannica_wareru;britannica_alaungpaya', reason='S3-G02-B6 (S134): S128 C110 add (§3.3 fails: a new polity)')
NEWP = (MMAO, HSW, MYANG, RHAN)

# ------------------------------------------------------------------ 3. Toungoo in 1599 (D1)
RTOU = None
if SW['D1'] == 'a':
    RTOU = d.split(TOU, 1599, new={'name_en': 'Restored Toungoo dynasty', 'name_zh': '复兴东吁王朝', 'enwiki': 'Toungoo dynasty', 'wikidata': '',
                                   'founder_en': 'Nyaungyan', 'founder_zh': '良渊', 'present_day_codes': 'MMR;THA'},
                   reason_en='S134 D1 a: Pegu fell on 19 December 1599 and Nanda was carried off to Toungoo; Nyaungyan, who had held Ava since 1597, re-founded the kingdom from Upper Burma ("Nyaungyan Restoration"): §2 R3, collapse and re-foundation where historiography treats the result as a distinct regime',
                   reason_zh='S134 D1 a：1599年12月19日勃固陷落，南达被掳至东吁；1597年起据阿瓦之良渊自上缅甸重建王国（“良渊中兴”）：§2 R3，崩溃后重建且史学视为不同政权',
                   source='enwiki;britannica_nanda_bayin')
    NEW['rtou'] = RTOU
    for r in list(d.t['polity_names']):
        if r['polity_id'] == TOU and r['name_type'] == 'historiographic':
            if r['name_en'].startswith('First Toungoo'):
                d._note('delete_row', TOU, f'polity_names: {r["name_en"]} {r["start"]}–{r["end"]} (now the label, S134 D1 a)', W)
                d.t['polity_names'].remove(r)
            elif r['name_en'].startswith('Restored Toungoo'):
                d._note('set_name', TOU, f'{r["name_en"]}: moved to {RTOU} (S134 D1 a)', W)
                r['polity_id'] = RTOU; r['name_en'] = 'Nyaungyan dynasty'; r['name_zh'] = '良渊王朝'
    d._touch('polity_names')
    d.add_name(TOU, 'alternative', 'Toungoo dynasty', '东吁王朝', source=W, note_en='Name of the whole dynasty (1510–1752), of which this is the first period', note_zh='整个王朝（1510—1752年）之名，此为其前期')
    d.add_name(RTOU, 'alternative', 'Toungoo dynasty', '东吁王朝', source=W, note_en='Name of the whole dynasty (1510–1752), of which this is the second period; the Second Burmese Empire in Burmese historiography (with the first period)', note_zh='整个王朝（1510—1752年）之名，此为其后期；缅甸史学合前期称第二缅甸帝国')
    for r in [x for x in d.t['relations'] if x['from_id'] == TOU and x['to_id'] == KON and x['type'] == 'succeeded_by']:
        d.delete_relation(TOU, KON, 'succeeded_by', r['start'], reason='S134 D1 a: Konbaung succeeds the Restored Toungoo dynasty', source=W)
OLD = (HAN, AVA, MRU, PRO, TOU, KON) + ((RTOU,) if RTOU else ())
ALL = OLD + NEWP

# ------------------------------------------------------------------ 4. names
NAMES = [
    (HAN, 'alternative', 'Ramaññadesa', '罗曼那提沙', '', '', 'The Mon name of the kingdom founded by Wareru (Rāmaññadesa, "land of the Mon")', '伐丽流所建王国之孟语名称（意为“孟人之地”）'),
    (HAN, 'alternative', 'Pegu', '白古', '', '', 'European and Chinese name after the capital (Bago); 白古 in the Ming records', '欧洲与中国以都城（勃固）称之；明代作白古'),
    (HAN, 'historiographic', 'Martaban Kingdom', '莫塔马王国', 1287, 1369, 'The kingdom while its capital was Martaban (Mottama)', '以莫塔马为都城时期之称'),
    (AVA, 'alternative', 'Inwa', '因瓦', '', '', 'Burmese name of the capital', '都城之缅语名'),
    (MRU, 'alternative', 'Arakan', '阿拉干', '', '', 'Common name of the kingdom in European and Bengali records', '欧洲与孟加拉记载之通称'),
    (MRU, 'alternative', 'Mrohaung', '妙杭', '', '', 'Older romanisation of Mrauk U (Britannica: Arakanese Kingdom of Mrohaung)', '妙乌之旧拼法（大英百科作Mrohaung）'),
    (KON, 'alternative', 'Alaungpaya dynasty', '雍笈牙王朝', '', '', 'Name after the founder (Britannica; Alompra in older English)', '以开国君主为名（大英百科；旧英文作Alompra）'),
    (KON, 'historiographic', 'Third Burmese Empire', '第三缅甸帝国', '', '', 'Burmese historiography', '缅甸史学之称'),
    (MMAO, 'alternative', 'Luchuan', '麓川', '', '', 'Name in the Yuan and Ming records (麓川, with Pingmian 平缅)', '元明记载之称（麓川、平缅）'),
    (MMAO, 'alternative', 'Möng Mao Lông', '勐卯弄', '', '', 'Tai name ("great Möng Mao")', '傣语名称（“大勐卯”）'),
    (HSW, 'alternative', 'Theinni', '登尼', '', '', 'Burmese name', '缅语名称'),
    (HSW, 'alternative', 'Mubang', '木邦', '', '', 'Name in the Yuan and Ming records (木邦, Mengbang 孟邦)', '元明记载之称（木邦，一名孟邦）'),
    (MYANG, 'alternative', 'Mohnyin', '莫宁', '', '', 'Burmese name', '缅语名称'),
    (MYANG, 'alternative', 'Mengyang', '孟养', '', '', 'Name in the Ming records (孟養; Yunyuan 雲遠 in the Yuan records)', '明代记载之称（元代作云远）'),
    (RHAN, 'alternative', 'Hanthawaddy Kingdom', '勃固王朝', '', '', 'The name the kingdom took, claiming the old Hanthawaddy (and Bayinnaung\'s Pegu)', '该国所用之名，自称承旧勃固（及莽应龙之勃固）'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)
if RTOU is None:
    pass   # the two historiographic names of S67 stay on P00746

# ------------------------------------------------------------------ 5. spans
d.set_span(HAN, 1, certainty='certain', source='enwiki;britannica_wareru',
           note_en='Founded when Wareru, who had seized Martaban in 1285, declared independence from the collapsing Pagan kingdom (30 January 1287) with Sukhothai\'s backing; with Tarabya of Pegu he drove the Burmese from the delta and became sole ruler of the three Mon regions (Martaban, Pegu, Bassein) by about 1296 (Britannica). A nominal vassal of Sukhothai (1287–1298, 1307–1317, 1330) and of the Yuan (recognition of 1298): nominal homage, own succession and wars, so I5 holds; formally independent from 1330. Capital Martaban, Donwun (1364–1369) and Pegu from 1369. Ends when Tabinshwehti of Toungoo took Pegu and the delta (1538–1539) and Takayutpi fled to Prome, where he died (January 1539). ' + T_A[0] + 'the Mon and Burmese inscriptions of the Martaban kings and the Yuan recognition of 1298, within the first half.',
           note_zh='伐丽流于1285年据莫塔马，在素可泰支持下于1287年1月30日脱离崩溃中之蒲甘王国独立；与勃固之达拉比亚驱缅人出三角洲，约1296年独领孟人三区（莫塔马、勃固、勃生）（大英百科）。为素可泰（1287—1298、1307—1317、1330年）及元（1298年承认）之名义藩属：名义称臣，自主继承与征战，故合于I5；1330年起正式独立。都莫塔马，1364—1369年驻东文，1369年起都勃固。以东吁莽瑞体取勃固与三角洲（1538—1539年）、达加瑜比逃卑谬并卒于该地（1539年1月）而止。' + T_A[1] + '莫塔马诸王之孟文与缅文碑铭及1298年元之承认，在前半期。')
d.set_span(HAN, 2, certainty='probable', source=W,
           note_en='After a gap (1539–1550: Toungoo held Pegu), Smim Sawhtut and then Smim Htaw, brother of Takayutpi, restored the kingdom at Pegu after Tabinshwehti\'s murder (June 1550; §3.3: the same house and title, gap under 25 years); the kingdom "did not extend much outside the city of Bago". Bayinnaung put down the revolt on 12 March 1552.',
           note_zh='经中断（1539—1550年：东吁据勃固）后，莽瑞体遇弑，斯敏梭都、继之以达加瑜比之弟斯敏陶于勃固复国（1550年6月；§3.3：同一王室与称号，间隔不足25年）；其国“未出勃固城多远”。1552年3月12日莽应龙平之。')
d.set_span(AVA, 1, certainty='certain', source='enwiki;britannica_myanmar',
           note_en='Founded on 26 February 1365 by Thado Minbya, who had taken Sagaing and Pinya after the Maw invasions (1364). Ava fought Hanthawaddy in the Forty Years\' War (1385–1424) and lost Prome (1482) and Toungoo (1510) to rebel governors. On 25 March 1527 the Shan confederation under Sawlon of Möng Yang took Ava and put his son Thohanbwa on the throne; the Shan kings (Thohanbwa, Hkonmaing of Hsipaw, Narapati III, Narapati IV) ruled Ava\'s court and capital to 1555 and stay in this polity (S128; Cliopatria draws Ava 1529–1555 as part of its "Shan States"). Ends with Bayinnaung\'s capture of Ava (22 January 1555). ' + T_A[0] + 'the Burmese inscriptions of Thado Minbya and Swa Saw Ke and the Ming records of Ava (缅甸) from 1383, within the first half.',
           note_zh='1365年2月26日德多弥婆耶于卯人入侵（1364年）后取实皆、彬牙而建。阿瓦与勃固进行四十年战争（1385—1424年），先后失卑谬（1482年）与东吁（1510年）于叛乱总督。1527年3月25日孟养思伦率掸邦联盟取阿瓦，立其子思洪法为王；掸人诸王（思洪法、昔卜之孔迈、那罗波帝三世、四世）据阿瓦朝廷与都城至1555年，仍属本政权（S128；Cliopatria将1529—1555年之阿瓦画入其“掸邦”）。以莽应龙取阿瓦（1555年1月22日）而止。' + T_A[1] + '德多弥婆耶与斯瓦绍凯之缅文碑铭及1383年起明代所记缅甸，在前半期。')
MRU_START = 1429 if SW['D2'] == 'a' else 1437
d.set_span(MRU, 1, start=MRU_START, drop_phases=True, certainty='certain' if SW['D2'] == 'a' else 'probable', source='enwiki;britannica_mrohaung',
           note_en=(('Founded when Saw Mon (Narameikhla), the last king of Launggyet, returned from 24 years of exile at Gaur with a Bengal army under Wali Khan and Sindhi Khan and regained the throne (18 April 1429, Rakhine Razawin Thit; Mrauk U the capital from 1430). A state founded behind a foreign army by its own leaders passes I2 T3 from its foundation (S128 R5 note, S134 D2 a): Saw Mon ceded territory, took Muslim titles and paid tribute to Bengal (1429–1437 in the enwiki infobox, to 1531 in its text), recorded as a phase and a vassal_of row. Not a second span of Lemro (S131: §3.3 criterion 4; linked by restoration_of). Britannica dates the kingdom 1433–1785. '
                     if SW['D2'] == 'a' else
                     'Counted from 1437 (S134 D2 b), when Min Khayi annexed Sandoway and Ramu and the enwiki infobox ends Bengal\'s overlordship; nominal start 1429 (Saw Mon\'s restoration with a Bengal army; Britannica dates the kingdom from 1433). ')
                    + 'Mrauk U took Chittagong (1459 and again under Min Bin), repelled Toungoo (1545–1547, 1580–1581), shared the sack of Pegu (1599) and lost Chittagong to the Mughals (1666); after 1684 its guards made and unmade kings (Britannica: 25 kings). Ends when Bodawpaya\'s army took Mrauk U (2 January 1785). ' + T_A[0] + 'the coins and inscriptions of the Mrauk U kings and the Portuguese accounts, within the first half.'),
           note_zh=(('拉弥伽罗（明苏蒙），朗吉末王，在高尔流亡24年后，率瓦利汗与信德汗所领孟加拉军返国复位（1429年4月18日，《若开新史》；1430年起都妙乌）。由本国领袖借外国军队所建之国自建立起即合于I2 T3（S128 R5说明，S134 D2 a）：苏蒙割地、用穆斯林称号并向孟加拉纳贡（英文维基信息框作1429—1437年，正文作至1531年），记为一阶段及vassal_of关系。非勒穆罗之第二时段（S131：§3.3标准4；以restoration_of关联）。大英百科定为1433—1785年。'
                     if SW['D2'] == 'a' else
                     '自1437年起算（S134 D2 b），其年明凯并山多威与拉穆，英文维基信息框于此终结孟加拉之宗主权；名义起始1429年（苏蒙借孟加拉军复位；大英百科自1433年起算）。')
                    + '妙乌取吉大港（1459年及明宾时再取），击退东吁（1545—1547、1580—1581年），参与破勃固（1599年），1666年失吉大港于莫卧儿；1684年后禁卫军废立君主（大英百科：25位国王）。以孟云军队取妙乌（1785年1月2日）而止。' + T_A[1] + '妙乌诸王之钱币与碑铭及葡萄牙人记述，在前半期。'))
d.set_span(PRO, 1, certainty='probable', source=W,
           note_en='Founded when Thado Minsaw, governor of Tharrawaddy and son of Narapati I of Ava, seized Prome during the Yamethin rebellion against Minkhaung II and declared himself king (1482); Ava\'s army could not retake it. In 1532 Sawlon\'s confederation took Prome and carried off Bayin Htwe, whose son Narapati shut the gates against him and reigned as a nominal vassal of Shan-held Ava (the house\'s own heir: I5 V1 holds). Ends when Minkhaung surrendered to Toungoo after a five-month siege (19 May 1542). ' + T_A[0] + 'the Burmese inscriptions and chronicle records of Thado Minsaw\'s reign, within the first half.',
           note_zh='阿瓦那罗波帝一世之子、沙耶瓦底总督德多敏绍乘耶米丁叛乱据卑谬称王（1482年）；阿瓦军未能收复。1532年思伦之联盟取卑谬，掳巴因岱，其子那罗波帝闭门拒父，以掸人所据阿瓦之名义藩属在位（本家族之继承人：合于I5 V1）。以明康于五月围城后降于东吁（1542年5月19日）而止。' + T_A[1] + '德多敏绍时期之缅文碑铭与编年记载，在前半期。')
if SW['D1'] == 'a':
    d.set_span(TOU, 1, certainty='certain', source='enwiki;britannica_toungoo;britannica_nanda_bayin',
               note_en='Mingyi Nyo, governor of Toungoo since 1485, declared independence from Ava on 16 October 1510 (Britannica: founder 1486, or Tabinshwehti from 1531). Tabinshwehti took Pegu (1539), Martaban (1541) and Prome (1542) and moved the capital to Pegu; Bayinnaung took Ava (1555), the Shan states (1557), Lan Na (1558), Manipur (1560), Siam (1564, 1569) and Lan Xang (1574), "probably the largest empire in the history of Southeast Asia". The empire broke up after his death; ends when the viceroys of Toungoo and Prome, with Arakan, took Pegu and Nanda (19 December 1599) and the brothers "dismembered the last remnants of Bayinnaung\'s empire" (Britannica; §2 R3, S134 D1 a: the Restored Toungoo dynasty is a new polity). ' + T_A[0] + 'the Burmese inscriptions of Mingyi Nyo and the Portuguese accounts of Tabinshwehti\'s wars, within the first half.',
               note_zh='1485年起任东吁总督之明吉瑜于1510年10月16日脱离阿瓦独立（大英百科：1486年为开国者，或以1531年之莽瑞体为开国者）。莽瑞体取勃固（1539年）、莫塔马（1541年）、卑谬（1542年），迁都勃固；莽应龙取阿瓦（1555年）、诸掸邦（1557年）、兰纳（1558年）、曼尼普尔（1560年）、暹罗（1564、1569年）、澜沧（1574年），“或为东南亚史上最大之帝国”。其卒后帝国瓦解；以东吁、卑谬总督联合若开取勃固、俘南达（1599年12月19日）、诸弟“瓜分莽应龙帝国之残余”（大英百科；§2 R3，S134 D1 a：复兴东吁王朝为新政权）而止。' + T_A[1] + '明吉瑜之缅文碑铭及葡萄牙人所记莽瑞体之战，在前半期。')
    d.set_span(RTOU, 1, certainty='certain', source='enwiki;britannica_nanda_bayin',
               note_en='S3-G02-B6 (S134) D1 a: the kingdom re-founded from Upper Burma by Nyaungyan, son of Bayinnaung, who had held Ava as his own since 1597 and was proclaimed king when Pegu fell (19 December 1599; crowned 25 February 1600). Anaukpetlun reunited Lower Burma, the Shan states and Lan Na (1613–1622); Thalun\'s revenue inquest (1635) and the reforms that replaced hereditary chiefs with appointed governors outlived the dynasty. Capital Ava (1599–1613, 1635–1752) and Pegu (1613–1635). Ends when the Restored Hanthawaddy army took Ava (23 March 1752) and carried off Mahadhammaraza Dipadi. ' + T_A[0] + 'the Burmese inscriptions of Nyaungyan and Anaukpetlun and the Dutch and Portuguese records, within the first half.',
               note_zh='S3-G02-B6（S134）D1 a：莽应龙之子良渊自上缅甸重建之王国；其1597年起自据阿瓦，勃固陷落时（1599年12月19日）称王，1600年2月25日加冕。阿那毕隆复统下缅甸、诸掸邦与兰纳（1613—1622年）；他隆之赋税清查（1635年）及以委任总督取代世袭首领之改革延续至王朝之后。都阿瓦（1599—1613、1635—1752年）与勃固（1613—1635年）。以复兴勃固王朝军取阿瓦（1752年3月23日）、掳摩诃达摩罗阇帝帕帝而止。' + T_A[1] + '良渊与阿那毕隆之缅文碑铭及荷兰、葡萄牙记载，在前半期。')
else:
    d.set_span(TOU, 1, certainty='certain', source='enwiki;britannica_toungoo;britannica_nanda_bayin',
               note_en='Mingyi Nyo, governor of Toungoo since 1485, declared independence from Ava on 16 October 1510. Tabinshwehti and Bayinnaung built the largest empire of Southeast Asia; it broke up after 1581, Pegu fell on 19 December 1599, and Nyaungyan, who had held Ava since 1597, restored the dynasty from Upper Burma (one polity: the same house without an interregnum; S134 D1 b). Ends when the Restored Hanthawaddy army took Ava (23 March 1752). ' + T_A[0] + 'the Burmese inscriptions of Mingyi Nyo and the Portuguese accounts of Tabinshwehti\'s wars, within the first half.',
               note_zh='1485年起任东吁总督之明吉瑜于1510年10月16日脱离阿瓦独立。莽瑞体、莽应龙建东南亚最大之帝国；1581年后瓦解，1599年12月19日勃固陷落，1597年起据阿瓦之良渊自上缅甸中兴王朝（同一王室且无空位期，为同一政权；S134 D1 b）。以复兴勃固王朝军取阿瓦（1752年3月23日）而止。' + T_A[1] + '明吉瑜之缅文碑铭及葡萄牙人所记莽瑞体之战，在前半期。')
d.set_span(KON, 1, certainty='certain', source='enwiki;britannica_alaungpaya',
           note_en='Founded on 29 February 1752 at Moksobo by the village headman Aung Zeya (Alaungpaya) to resist the Restored Hanthawaddy kingdom; he took Ava (1753) and Pegu (1757). The dynasty destroyed Ayutthaya (1767), repelled four Qing invasions (1765–1769), took Arakan (1785), Manipur and Assam, and lost Arakan, Tenasserim, Assam and Manipur to the British by the Treaty of Yandabo (1826) and Lower Burma in 1852–1853. Ends when the British deposed Thibaw (29 November 1885); Upper Burma was annexed on 1 January 1886 (Britannica). ' + T_A[0] + 'the royal orders and inscriptions of Alaungpaya and the East India Company records, within the first half.',
           note_zh='1752年2月29日村长昂泽亚（雍笈牙）为抵抗复兴勃固王朝于莫克索波建立；1753年取阿瓦，1757年取勃固。该朝灭阿瑜陀耶（1767年），击退清军四次入侵（1765—1769年），取若开（1785年）、曼尼普尔与阿萨姆，依《杨达波条约》（1826年）失若开、丹那沙林、阿萨姆与曼尼普尔于英国，1852—1853年失下缅甸。以英国废锡袍（1885年11月29日）而止；1886年1月1日上缅甸被并（大英百科）。' + T_A[1] + '雍笈牙之王命与碑铭及东印度公司记载，在前半期。')

# ------------------------------------------------------------------ 6. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

rp(HAN, [P(1287, 1330, 'Wareru\'s Martaban', '伐丽流之莫塔马',
           'From Wareru\'s declaration of independence (1287): the Martaban kingdom under nominal Sukhothai and Yuan overlordship, Wareru\'s law book and the wars with the Myinsaing brothers, until Binnya E Law\'s accession (1330).',
           '自伐丽流宣布独立（1287年）起：名义上臣属素可泰与元之莫塔马王国，伐丽流之法典，与敏象三兄弟之战，至宾尼亚·伊劳即位（1330年）止。'),
         P(1330, 1384, 'Binnya E Law and Binnya U', '宾尼亚·伊劳与宾尼亚·乌',
           'From Binnya E Law\'s accession and the end of Sukhothai\'s overlordship (1330): the loss of Tenasserim, Martaban\'s revolt (1363) and the move of the capital to Pegu (1369), until Binnya U\'s death (1384).',
           '自宾尼亚·伊劳即位、素可泰宗主权终结（1330年）起：失丹那沙林，莫塔马叛离（1363年），迁都勃固（1369年），至宾尼亚·乌卒（1384年）止。'),
         P(1384, 1424, 'Razadarit and the Forty Years\' War', '罗娑陀利与四十年战争',
           'From Razadarit\'s accession (1384): the three Mon regions united, the Forty Years\' War with Ava and Arakan made a tributary (1413–1421), until the end of the war (1424).',
           '自罗娑陀利即位（1384年）起：统一孟人三区，与阿瓦进行四十年战争，若开为其朝贡国（1413—1421年），至战争结束（1424年）止。'),
         P(1424, 1471, 'Binnya Ran I to Shin Sawbu', '宾尼亚·兰一世至信修浮',
           'From Binnya Ran I\'s accession (1424): peace with Ava, the succession crises of 1446–1454 and Queen Shin Sawbu\'s reign, until Dhammazedi\'s accession (1471).',
           '自宾尼亚·兰一世即位（1424年）起：与阿瓦和平，1446—1454年继承危机，女王信修浮之治，至达摩悉提即位（1471年）止。'),
         P(1471, 1539, 'Dhammazedi to the Toungoo conquest', '达摩悉提至东吁征服',
           'From Dhammazedi\'s accession (1471): the golden age of Pegu\'s trade, the Kalyani reform of the Sangha (1479) and Binnya Ran II\'s long reign, until Toungoo took Pegu and the delta (1539).',
           '自达摩悉提即位（1471年）起：勃固贸易之黄金时代，迦梨耶尼僧团改革（1479年），宾尼亚·兰二世长期在位，至东吁取勃固与三角洲（1539年）止。'),
         P(1550, 1552, 'Smim Htaw\'s restoration', '斯敏陶复国',
           'Short phase: the whole of the second span, a restoration with its own character. From the revolt at Pegu after Tabinshwehti\'s murder (1550), the restoration under Smim Sawhtut and Smim Htaw, until Bayinnaung put it down (1552).',
           '短阶段：第二时段之全部，复国自成一期。自莽瑞体遇弑后勃固起事（1550年），斯敏梭都、斯敏陶复国，至莽应龙平定（1552年）止。')], 'enwiki;britannica_wareru')
rp(AVA, [P(1365, 1385, 'Thado Minbya and Swa Saw Ke', '德多弥婆耶与斯瓦绍凯',
           'From the founding of Ava (1365): the reunion of Upper Burma after the Maw invasions, Swa Saw Ke\'s wars and the revival of Pagan traditions, until the outbreak of the Forty Years\' War (1385).',
           '自阿瓦建立（1365年）起：卯人入侵后上缅甸重归统一，斯瓦绍凯之战与蒲甘传统之复兴，至四十年战争爆发（1385年）止。'),
         P(1385, 1426, 'The Forty Years\' War', '四十年战争',
           'From the outbreak of the war with Hanthawaddy (1385): the campaigns of Minkhaung I and Minye Kyawswa, the invasion of Arakan (1406) and the stalemate of 1424, until the accession of Mohnyin Thado (1426).',
           '自与勃固开战（1385年）起：明康一世与明耶觉苏之征战，侵若开（1406年），1424年相持，至莫宁德多即位（1426年）止。'),
         P(1426, 1480, 'Mohnyin Thado to Thihathura I', '莫宁德多至蒂哈都拉一世',
           'From Mohnyin Thado\'s accession (1426): the new house, recurrent revolts of Prome, Toungoo and the Shan states, the treaty with Arakan (1454) and the Ming investitures, until Minkhaung II\'s accession (1480).',
           '自莫宁德多即位（1426年）起：新王室，卑谬、东吁与诸掸邦屡叛，与若开订约（1454年），受明册封，至明康二世即位（1480年）止。'),
         P(1480, 1527, 'Minkhaung II and Narapati II', '明康二世与那罗波帝二世',
           'From Minkhaung II\'s accession (1480): the Yamethin rebellion, the loss of Prome (1482) and Toungoo (1510), and the Shan invasions and sack of 1525, until the Shan conquest of Ava (1527).',
           '自明康二世即位（1480年）起：耶米丁之乱，失卑谬（1482年）与东吁（1510年），掸人入侵并于1525年破城，至掸人取阿瓦（1527年）止。'),
         P(1527, 1555, 'The Shan kings of Ava', '阿瓦之掸人诸王',
           'From the Shan conquest of Ava (1527): Thohanbwa, Hkonmaing of Hsipaw and the two Narapatis on the throne of Ava, the loss of Pagan (1544) to Toungoo, until Bayinnaung took Ava (1555).',
           '自掸人取阿瓦（1527年）起：思洪法、昔卜之孔迈与两位那罗波帝相继为阿瓦王，1544年失蒲甘于东吁，至莽应龙取阿瓦（1555年）止。')])
MRU_PH = [P(MRU_START, 1459, 'Saw Mon and Khayi', '苏蒙与明凯',
            ('From Saw Mon\'s restoration with a Bengal army (1429): Mrauk U founded (1430), tribute and Muslim titles for the Bengal sultans, and Min Khayi\'s conquest of Sandoway and Ramu (1437), until Ba Saw Phyu\'s accession (1459).'
             if SW['D2'] == 'a' else
             'From Min Khayi\'s conquest of Sandoway and Ramu (1437): the end of Bengal\'s overlordship and the treaty with Ava (1454), until Ba Saw Phyu\'s accession (1459).'),
            ('自苏蒙借孟加拉军复位（1429年）起：建妙乌（1430年），向孟加拉苏丹纳贡并用穆斯林称号，明凯取山多威与拉穆（1437年），至巴绍漂即位（1459年）止。'
             if SW['D2'] == 'a' else
             '自明凯取山多威与拉穆（1437年）起：孟加拉宗主权终结，与阿瓦订约（1454年），至巴绍漂即位（1459年）止。')),
          P(1459, 1531, 'Ba Saw Phyu to Minkhaung', '巴绍漂至明康',
            'From Ba Saw Phyu\'s accession (1459): the first conquest of Chittagong, the line of weak kings after Dawlya\'s parricide (1482), until Min Bin\'s accession (1531).',
            '自巴绍漂即位（1459年）起：首取吉大港，道利亚弑父（1482年）后诸君孱弱，至明宾即位（1531年）止。'),
          P(1531, 1593, 'Min Bin to Min Phalaung', '明宾至明帕朗',
            'From Min Bin\'s accession (1531): the fortification of Mrauk U, Chittagong secured with Portuguese help, Toungoo repelled (1545–1547, 1580–1581) and the raids into Bengal and Tripura, until Min Razagyi\'s accession (1593).',
            '自明宾即位（1531年）起：加固妙乌，借葡萄牙人之助据吉大港，击退东吁（1545—1547、1580—1581年），袭掠孟加拉与特里普拉，至明拉扎吉即位（1593年）止。'),
          P(1593, 1638, 'Min Razagyi to Thiri Thudhamma', '明拉扎吉至提里·图达玛',
            'From Min Razagyi\'s accession (1593): the sack of Pegu with Toungoo\'s viceroy (1599), the struggle with de Brito and the Portuguese, the slave raids into Bengal and the court Manrique described, until Thiri Thudhamma\'s death (1638).',
            '自明拉扎吉即位（1593年）起：与东吁总督共破勃固（1599年），与德布里托及葡萄牙人相争，掠孟加拉人口，曼里克所记之宫廷，至提里·图达玛卒（1638年）止。'),
          P(1638, 1666, 'Narapati to the loss of Chittagong', '那罗波帝至失吉大港',
            'From Narapati\'s seizure of the throne (1638): the sack of Chittagong and the famine of 1645, Shah Shuja\'s flight to Arakan (1660), until the Mughal conquest of Chittagong (1666).',
            '自那罗波帝夺位（1638年）起：洗劫吉大港与1645年饥荒，沙·舒贾逃入若开（1660年），至莫卧儿取吉大港（1666年）止。'),
          P(1666, 1710, 'The kingmaker guards', '禁卫军废立时期',
            'From the loss of Chittagong (1666): the archer guards descended from Shah Shuja\'s men making and unmaking kings after 1684, until Sanda Wizaya\'s accession (1710).',
            '自失吉大港（1666年）起：1684年后沙·舒贾部众后裔组成之弓箭卫队废立君主，至散达·维阇耶即位（1710年）止。'),
          P(1710, 1785, 'Sanda Wizaya to the Burmese conquest', '散达·维阇耶至缅甸征服',
            'From Sanda Wizaya\'s accession (1710): a restored order under him and Nara Apaya, then usurpers in quick succession, until Bodawpaya\'s army took Mrauk U (1785).',
            '自散达·维阇耶即位（1710年）起：其与那罗阿巴亚时秩序恢复，后篡位者相继，至孟云军取妙乌（1785年）止。')]
rp(MRU, MRU_PH, 'enwiki;britannica_mrohaung')
rp(PRO, [P(1482, 1532, 'Thado Minsaw and Bayin Htwe', '德多敏绍与巴因岱',
           'From Thado Minsaw\'s seizure of Prome (1482): peace with Hanthawaddy, the league with Sawlon and the sack of Ava (1525), until the confederation\'s attack and Bayin Htwe\'s capture (1532).',
           '自德多敏绍据卑谬（1482年）起：与勃固和平，与思伦结盟并破阿瓦（1525年），至联盟来攻、巴因岱被掳（1532年）止。'),
         P(1532, 1542, 'Narapati and Minkhaung', '那罗波帝与明康',
           'From Narapati\'s accession (1532): a nominal vassal of Shan-held Ava allied with Hanthawaddy and Arakan, the Toungoo sieges, until Minkhaung\'s surrender (1542).',
           '自那罗波帝即位（1532年）起：为掸人所据阿瓦之名义藩属，与勃固、若开结盟，东吁屡围，至明康投降（1542年）止。')])
TOU_PH1 = [P(1510, 1530, 'Mingyi Nyo', '明吉瑜',
             'From Toungoo\'s independence from Ava (1510): a small frontier kingdom on the Sittaung that took in refugees from the Shan wars, until Mingyi Nyo\'s death (1530).',
             '自东吁脱离阿瓦独立（1510年）起：锡当河畔接纳掸人战乱难民之边境小国，至明吉瑜卒（1530年）止。'),
           P(1530, 1550, 'Tabinshwehti', '莽瑞体',
             'From Tabinshwehti\'s accession (1530): the conquest of Hanthawaddy (1538–1541), Prome (1542) and Pagan (1544), the failed campaigns against Arakan and Siam, until his murder (1550).',
             '自莽瑞体即位（1530年）起：征服勃固（1538—1541年）、卑谬（1542年）、蒲甘（1544年），征若开与暹罗失利，至其遇弑（1550年）止。'),
           P(1550, 1581, 'Bayinnaung\'s empire', '莽应龙帝国',
             'From Bayinnaung\'s accession (1550): the reconquest of Lower Burma, Ava (1555) and the Shan states, Lan Na, Manipur, Siam and Lan Xang, until his death (1581).',
             '自莽应龙即位（1550年）起：复取下缅甸，取阿瓦（1555年）与诸掸邦、兰纳、曼尼普尔、暹罗、澜沧，至其卒（1581年）止。'),
           P(1581, 1599, 'Reign of Nanda', '南达之治',
             'From Nanda\'s accession (1581): the revolts of Ava (1584) and Siam, the failed invasions of Siam and the depopulation of Lower Burma, until the fall of Pegu (1599).',
             '自南达即位（1581年）起：阿瓦（1584年）与暹罗叛离，侵暹失败，下缅甸人口凋零，至勃固陷落（1599年）止。')]
TOU_PH2 = [P(1599, 1629, 'Nyaungyan and Anaukpetlun', '良渊与阿那毕隆',
             'From Nyaungyan\'s proclamation at Ava (1599): the reunion of Upper Burma and the Shan states, Anaukpetlun\'s capture of Syriam (1613) and Lan Na, until Thalun\'s accession (1629).',
             '自良渊于阿瓦称王（1599年）起：复统上缅甸与诸掸邦，阿那毕隆取沙廉（1613年）与兰纳，至他隆即位（1629年）止。'),
           P(1629, 1661, 'Thalun and Pindale', '他隆与平达力',
             'From Thalun\'s accession (1629): the return of the court to Ava (1635), the revenue inquest of 1635, the Ming loyalists\' flight to Burma and the Qing threat, until Pye deposed Pindale (1661).',
             '自他隆即位（1629年）起：还都阿瓦（1635年），1635年赋税清查，南明流亡缅甸与清之威胁，至卑王废平达力（1661年）止。'),
           P(1661, 1698, 'Pye to Minye Kyawhtin', '卑王至明耶觉丁',
             'From Pye\'s seizure of the throne (1661): the surrender of the Yongli Emperor to the Qing (1662) and the long peaceful reign of Minye Kyawhtin, until Sanay\'s accession (1698).',
             '自卑王夺位（1661年）起：交出永历帝于清（1662年），明耶觉丁长期太平之治，至沙内即位（1698年）止。'),
           P(1698, 1733, 'Sanay and Taninganway', '沙内与德宁格威',
             'From Sanay\'s accession (1698): palace rule, the Manipuri raids from 1724 and the Chiang Mai revolt (1727), until Mahadhammaraza Dipadi\'s accession (1733).',
             '自沙内即位（1698年）起：深宫之治，1724年起曼尼普尔人侵扰，清迈叛乱（1727年），至摩诃达摩罗阇帝帕帝即位（1733年）止。'),
           P(1733, 1752, 'Mahadhammaraza Dipadi', '摩诃达摩罗阇帝帕帝',
             'From Mahadhammaraza Dipadi\'s accession (1733): the Manipuri raids reaching Sagaing, the Mon revolt at Pegu (1740), until the Hanthawaddy army took Ava (1752).',
             '自摩诃达摩罗阇帝帕帝即位（1733年）起：曼尼普尔人侵至实皆，勃固孟人起事（1740年），至勃固军取阿瓦（1752年）止。')]
if SW['D1'] == 'a':
    rp(TOU, TOU_PH1, 'enwiki;britannica_toungoo')
    rp(RTOU, TOU_PH2, 'enwiki;britannica_nanda_bayin')
else:
    rp(TOU, TOU_PH1 + TOU_PH2, 'enwiki;britannica_toungoo')
rp(KON, [P(1752, 1763, 'Alaungpaya and Naungdawgyi', '雍笈牙与囊陀基',
           'From Alaungpaya\'s rising at Moksobo (1752): the conquest of Ava and of the Restored Hanthawaddy kingdom (1757), Manipur and the siege of Ayutthaya (1760), and Naungdawgyi\'s suppression of revolts, until Hsinbyushin\'s accession (1763).',
           '自雍笈牙于莫克索波起兵（1752年）起：取阿瓦，灭复兴勃固王朝（1757年），征曼尼普尔，围阿瑜陀耶（1760年），囊陀基平定叛乱，至辛标信即位（1763年）止。'),
         P(1763, 1782, 'Hsinbyushin and Singu', '辛标信与辛古',
           'From Hsinbyushin\'s accession (1763): the destruction of Ayutthaya (1767), the four Qing invasions repelled (1765–1769), the loss of Lan Na (1775), until Bodawpaya\'s accession (1782).',
           '自辛标信即位（1763年）起：灭阿瑜陀耶（1767年），击退清军四次入侵（1765—1769年），失兰纳（1775年），至孟云即位（1782年）止。'),
         P(1782, 1819, 'Bodawpaya', '孟云',
           'From Bodawpaya\'s accession (1782): the new capital at Amarapura, the conquest of Arakan (1785), the failed invasions of Siam (1785–1786), the revenue inquests and monastic reforms, until his death (1819).',
           '自孟云即位（1782年）起：迁都阿摩罗补罗，征服若开（1785年），侵暹失败（1785—1786年），赋税清查与僧团改革，至其卒（1819年）止。'),
         P(1819, 1853, 'Bagyidaw to Pagan', '巴基道至蒲甘王',
           'From Bagyidaw\'s accession (1819): the conquest of Manipur and Assam, the First Anglo-Burmese War and the Treaty of Yandabo (1826), Tharrawaddy\'s coup (1837) and the loss of Lower Burma, until Mindon\'s accession (1853).',
           '自巴基道即位（1819年）起：征服曼尼普尔与阿萨姆，第一次英缅战争与《杨达波条约》（1826年），达亚瓦底政变（1837年），失下缅甸，至敏东即位（1853年）止。'),
         P(1853, 1885, 'Mindon and Thibaw', '敏东与锡袍',
           'From Mindon\'s accession (1853): the new capital at Mandalay (1857), reforms, factories and the Fifth Buddhist Council (1871), Thibaw\'s reign, until the Third Anglo-Burmese War and his deposition (1885).',
           '自敏东即位（1853年）起：建曼德勒（1857年），改革与设厂，第五次佛教结集（1871年），锡袍之治，至第三次英缅战争及其被废（1885年）止。')], 'enwiki;britannica_alaungpaya')
for pid in NEWP:
    PH[pid] = [p['phase_id'] for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]

# ------------------------------------------------------------------ 7. RULERS (enwiki "List of Burmese monarchs" (Ava, Hanthawaddy, Mrauk-U, Prome, Toungoo,
#     Restored Hanthawaddy, Konbaung tables), "List of Arakanese monarchs" (Rakhine Razawin Thit dates), "Möng Mao" (list of monarchs),
#     "Hsenwi State" and "Möng Yang" (saopha tables, unreferenced); Ming shi ch. 314–315; about 70 minutes)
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
LBM = 'list (enwiki "List of Burmese monarchs")'
# --- Hanthawaddy
for rid, cert, nen, nzh in [
        ('R010251', 'certain', 'Seized Martaban (1285) and declared independence from Pagan (30 January 1287, crowned 5 April 1287); nominal vassal of Ramkhamhaeng of Sukhothai and, from 1298, of the Yuan; murdered by his grandsons', '1285年据莫塔马，1287年1月30日脱离蒲甘独立（4月5日加冕）；名义上臣属素可泰兰甘亨，1298年起臣属元；为其孙所弑'),
        ('R010252', 'certain', 'Brother of Wareru', '伐丽流之弟'), ('R010253', 'certain', 'Nephew; restored Sukhothai\'s nominal overlordship (1307–1317)', '侄；恢复素可泰之名义宗主（1307—1317年）'),
        ('R010254', 'certain', 'Brother of Saw O', '索欧之弟'), ('R010255', 'probable', 'Usurper, killed within days', '篡位者，数日内被杀'), ('R010256', 'probable', 'Nephew of Saw Zein; reigned weeks', '索泽因之侄；在位数周'),
        ('R010257', 'certain', 'Son of Hkun Law; ended Sukhothai\'s overlordship (1330) and lost Tenasserim to Ayutthaya', '昆劳之子；终结素可泰宗主（1330年），失丹那沙林于阿瑜陀耶'),
        ('R010258', 'certain', 'Moved the capital to Donwun (1364) and Pegu (1369)', '迁都东文（1364年）与勃固（1369年）'), ('R010259', 'probable', 'Sister of Binnya U; regent during his last illness', '宾尼亚·乌之姊；其病重时摄政'),
        ('R010260', 'certain', 'Son of Binnya U; united the three Mon regions and fought Ava in the Forty Years\' War', '宾尼亚·乌之子；统一孟人三区，与阿瓦进行四十年战争'),
        ('R010261', 'certain', 'Son of Razadarit', '罗娑陀利之子'), ('R010262', 'certain', 'Brother; made peace with Ava', '弟；与阿瓦议和'), ('R010263', 'certain', 'Nephew', '侄'),
        ('R010264', 'certain', 'Cousin; son of Binnya Dhammaraza', '堂兄弟；宾尼亚·达摩罗阇之子'), ('R010265', 'certain', 'Cousin; son of Binnya Ran I', '堂兄弟；宾尼亚·兰一世之子'),
        ('R010266', 'certain', 'Daughter of Razadarit, queen regnant; built up the Shwedagon', '罗娑陀利之女，女王；扩建瑞光大金塔'),
        ('R010267', 'certain', 'Son-in-law of Shin Sawbu, a former monk; the Kalyani inscriptions and reform of the Sangha (1479)', '信修浮之婿，曾为僧；迦梨耶尼碑铭与僧团改革（1479年）'),
        ('R010268', 'certain', 'Son of Dhammazedi', '达摩悉提之子'), ('R010269', 'certain', 'Son of Binnya Ran II; lost Pegu to Toungoo and died at Prome (January 1539)', '宾尼亚·兰二世之子；失勃固于东吁，卒于卑谬（1539年1月）'),
        ('R010270', 'probable', 'Claimant at Pegu after Tabinshwehti\'s murder (June–August 1550)', '莽瑞体遇弑后于勃固称王（1550年6—8月）'),
        ('R010271', 'certain', 'Brother of Takayutpi; restored the kingdom at Pegu; defeated by Bayinnaung (12 March 1552)', '达加瑜比之弟；于勃固复国；为莽应龙所败（1552年3月12日）')]:
    R(rid, src='enwiki;britannica_wareru' if rid == 'R010251' else W, certainty=cert, note_en=nen, note_zh=nzh, reason='checked against the ' + LBM)
R('R010266', title_id='title.queen', reason='title king -> queen (queen regnant)')
ren('R010269', 'spelling of the list', name_en='Takayutpi', alt_name_en='Taka Yut Pi', alt_name_zh='达加瑜比')
# --- Ava
for rid, cert, nen, nzh in [
        ('R013490', 'certain', 'Took Sagaing and Pinya (1364) and founded Ava (26 February 1365); killed in 1367', '取实皆、彬牙（1364年），建阿瓦（1365年2月26日）；1367年阵亡'),
        ('R013491', 'certain', 'Grandson of Kyawswa of Pagan; began the Forty Years\' War (1385)', '蒲甘觉苏之孙；发动四十年战争（1385年）'), ('R013492', 'certain', 'Killed by a guard within months', '数月内为侍卫所杀'),
        ('R013493', 'certain', 'Half-brother of Tarabya; fought Razadarit', '达拉比亚之异母弟；与罗娑陀利交战'), ('R013494', 'certain', 'Son of Minkhaung I', '明康一世之子'),
        ('R013497', 'certain', 'Saopha of Mohnyin of Pinya descent, chosen by the court (1426); founder of the Mohnyin line of Ava', '彬牙后裔之莫宁土司，为朝廷所立（1426年）；阿瓦莫宁系之始'),
        ('R013498', 'certain', 'Son of Mohnyin Thado', '莫宁德多之子'), ('R013499', 'certain', 'Brother; repelled the Ming-backed Shan and made the treaty with Arakan (1454)', '弟；击退明所支持之掸人，与若开订约（1454年）'),
        ('R013501', 'certain', 'Son of Thihathura I; lost Prome (1482)', '蒂哈都拉一世之子；失卑谬（1482年）'),
        ('R013503', 'certain', 'Eldest son of Sawlon of Möng Yang, placed on the throne by the Shan confederation (1527); killed by his ministers (1542)', '孟养思伦之长子，掸邦联盟立为王（1527年）；为大臣所杀（1542年）'),
        ('R013504', 'certain', 'Saopha of Hsipaw, chosen by the ministers (1542)', '昔卜土司，为大臣所立（1542年）')]:
    R(rid, certainty=cert, note_en=nen, note_zh=nzh, reason='checked against the ' + LBM)
ren('R013495', 'name in the list', name_en='Min Hla', name_zh='明拉')
R('R013495', start='1425', end='1425', certainty='certain', note_en='Son of Thihathu; poisoned after three months (August–November 1425)', note_zh='蒂哈都之子；在位三月后被毒杀（1425年8—11月）', reason='checked (list)')
R('R013496', start='1425', certainty='certain', note_en='Lord of Kale, uncle of Min Hla; seized the throne (by 9 November 1425), driven out by Mohnyin Thado (16 May 1426)', note_zh='葛礼之主，明拉之叔；夺位（1425年11月9日前），为莫宁德多所逐（1426年5月16日）', reason='start 1426 -> 1425 (list)')
ren('R013500', 'regnal number of the list', name_en='Thihathura I', name_zh='蒂哈都拉一世')
R('R013500', certainty='certain', reason='checked (list)')
ren('R013502', 'the list names him Narapati II (Shwenankyawshin his title)', name_en='Narapati II', name_zh='那罗波帝二世', alt_name_en='Shwenankyawshin', alt_name_zh='瑞南觉信')
R('R013502', certainty='certain', note_en='Son of Minkhaung II; fled the sack of 1525 and fell when the Shan confederation took Ava (14 March 1527)', note_zh='明康二世之子；1525年城破出逃，掸邦联盟取阿瓦时阵亡（1527年3月14日）', reason='checked (list)')
ren('R013505', 'the list names him Narapati III (Mobye Narapati)', name_en='Narapati III', name_zh='那罗波帝三世', alt_name_en='Mobye Narapati', alt_name_zh='莫比耶那罗波帝')
R('R013505', certainty='certain', note_en='Son of Hkonmaing; driven out by Sithu Kyawhtin (1551)', note_zh='孔迈之子；为悉都觉廷所逐（1551年）', reason='checked (list)')
ren('R013506', 'the list names him Narapati IV (Sithu Kyawhtin)', name_en='Narapati IV', name_zh='那罗波帝四世', alt_name_en='Sithu Kyawhtin', alt_name_zh='悉都觉廷')
R('R013506', certainty='certain', note_en='Governor of Salin and viceroy of Sagaing, leader of the Möng Yang faction; lost Ava to Bayinnaung (22 January 1555)', note_zh='沙林总督、实皆副王，孟养派首领；失阿瓦于莽应龙（1555年1月22日）', reason='checked (list)')
add(AVA, 'Thihathura II', '蒂哈都拉二世', 1485, 1501, cert='certain', nen='Son of Minkhaung II, crowned joint king during his father\'s reign; died before him (4 March 1501)', nzh='明康二世之子，于父在位时加冕为共治王；先父而卒（1501年3月4日）')
# --- Mrauk U (enwiki "List of Arakanese monarchs": Rakhine Razawin Thit dates; the legacy list after 1652 did not follow it)
LAM = 'list (enwiki "List of Arakanese monarchs", Rakhine Razawin Thit)'
if SW['D2'] == 'a':
    R('R014060', certainty='certain', alt_name_en='Narameikhla', alt_name_zh='那罗弥迦罗', note_en='Last king of Launggyet (1404–1406), restored with a Bengal army (18 April 1429); founded Mrauk U (1430)', note_zh='朗吉末王（1404—1406年），借孟加拉军复位（1429年4月18日）；建妙乌（1430年）', reason='checked against the ' + LAM)
    R('R014061', certainty='certain', alt_name_en='Naranu', alt_name_zh='那罗努', note_en='Brother of Saw Mon; annexed Sandoway and Ramu (1437)', note_zh='苏蒙之弟；并山多威与拉穆（1437年）', reason='checked (list)')
else:
    drop('R014060', 'S134 D2 b: Saw Mon reigned 1429–1433, before the polity\'s start (1437); recorded in the span note')
    R('R014061', start='1437', start_precision='', certainty='certain', alt_name_en='Naranu', alt_name_zh='那罗努', note_en='Brother of Saw Mon, king from 1433; counted from his annexation of Sandoway and Ramu (1437; S134 D2 b)', note_zh='苏蒙之弟，1433年即位；自其并山多威与拉穆（1437年）起算（S134 D2 b）', reason='start 1433 -> 1437 (S134 D2 b)')
for rid, s, e, nen, nzh in [('R014062', '', '', 'Son of Khayi; took Chittagong; killed by his son Dawlya', '明凯之子；取吉大港；为其子道利亚所弑'),
                            ('R014063', '', '1492', 'Son of Ba Saw Phyu, whom he killed', '巴绍漂之子，弑父'), ('R014064', '1492', '', 'Uncle of Dawlya, son of Khayi', '道利亚之叔，明凯之子'),
                            ('R014065', '', '', 'Grandnephew, son of Dawlya', '侄孙，道利亚之子'), ('R014066', '', '', 'Maternal uncle', '舅父'), ('R014067', '', '', 'Son of Salingathu', '萨林加图之子'),
                            ('R014068', '', '', 'Son of Raza', '明拉扎之子'), ('R014069', '', '1515', 'Granduncle; brother of Salingathu (January–July 1515)', '叔祖；萨林加图之弟（1515年1—7月）'),
                            ('R014070', '1515', '1521', 'Son of Dawlya', '道利亚之子'), ('R014071', '', '', 'Son of Raza; fortified Mrauk U, built the Shitthaung temple, held Chittagong and repelled Toungoo', '明拉扎之子；加固妙乌，建西塔翁寺，据吉大港，击退东吁'),
                            ('R014072', '', '', 'Son of Min Bin', '明宾之子'), ('R014073', '', '', 'Son of Dikkha', '明迪卡之子'), ('R014074', '1572', '', 'Son of Min Bin; repelled Bayinnaung\'s threat and raided Tripura', '明宾之子；御莽应龙之威胁，袭特里普拉'),
                            ('R014075', '', '', 'Son of Phalaung; shared the sack of Pegu (1599)', '明帕朗之子；参与破勃固（1599年）'), ('R014076', '', '', 'Son of Razagyi', '明拉扎吉之子'),
                            ('R014077', '', '', 'Son of Khamaung; crowned 1635 (Manrique); died 31 May 1638', '明卡芒之子；1635年加冕（曼里克）；1638年5月31日卒'),
                            ('R014078', '', '', 'Governor of Launggyet who seized the throne (27 June 1638); great-grandson of Min Bin', '朗吉总督，夺位（1638年6月27日）；明宾之曾孙'),
                            ('R014079', '', '', 'Son of Narapati', '那罗波帝之子'), ('R014080', '', '1674', 'Son of Thado; received Shah Shuja (1660); lost Chittagong to the Mughals (1666)', '梯度之子；收留沙·舒贾（1660年）；失吉大港于莫卧儿（1666年）')]:
    f = {k: v for k, v in dict(start=s, end=e).items() if v}
    R(rid, certainty='certain', note_en=nen, note_zh=nzh, reason=('dates from the ' + LAM) if f else 'checked (list)', **f)
ren('R014081', 'the legacy "Sanda Wimala I 1684–1687" re-dated to the list', name_en='Sanda Wimala I', name_zh='散达·维马拉一世')
R('R014081', start='1700', end='1707', certainty='certain', note_en='Grandson of Thado', note_zh='梯度之孙', reason='1684–1687 -> 1700–1707 (list)')
R('R014082', start='1694', end='1696', certainty='certain', note_en='Brother of Muni Thudhammaraza', note_zh='牟尼·图达摩罗阇之弟', reason='1687–1696 -> 1694–1696 (list)')
R('R014083', certainty='certain', note_en='Son of Sanda Thuriya I; reigned two weeks (August 1696)', note_zh='散达·图里亚一世之子；在位两周（1696年8月）', reason='checked (list)')
R('R014084', certainty='certain', note_en='Usurper', note_zh='篡位者', reason='checked (list)')
ren('R014085', 'spelling of the list', name_en='Kalamandat', name_zh='卡拉曼达')
R('R014085', certainty='certain', note_en='Usurper', note_zh='篡位者', reason='checked (list)')
ren('R014087', 'regnal number of the list', name_en='Naradipati I', name_zh='那罗底帕提一世')
R('R014087', start='1698', end='1700', certainty='certain', note_en='Son of Sanda Thuriya I', note_zh='散达·图里亚一世之子', reason='1700–1702 -> 1698–1700 (list)')
R('R014088', start='1777', end='1777', certainty='certain', note_en='Usurper (May–June 1777)', note_zh='篡位者（1777年5—6月）', reason='1702–1704 -> 1777 (list: the usurper of 1777)')
R('R014089', start='1707', end='1710', certainty='certain', note_en='Grandson of Sanda Thudhamma; an interregnum of about two months followed', note_zh='散达·图达玛之孙；其后空位约两月', reason='1704–1707 -> 1707–1710 (list)')
ren('R014090', 'name in the list', name_en='Sanda Wizaya', name_zh='散达·维阇耶')
R('R014090', start='1710', end='1731', certainty='certain', note_en='Usurper who restored order and raided Sandoway and Prome', note_zh='篡位者，恢复秩序，袭山多威与卑谬', reason='1707–1710 -> 1710–1731 (list)')
ren('R014092', 'the list has Sanda Thuriya III for these years', name_en='Sanda Thuriya III', name_zh='散达·图里亚三世')
R('R014092', start='1731', end='1734', certainty='certain', note_en='Son-in-law of Sanda Wizaya', note_zh='散达·维阇耶之婿', reason='checked (list)')
ren('R014093', 'the list has Naradipati II for these years', name_en='Naradipati II', name_zh='那罗底帕提二世')
R('R014093', start='1734', end='1735', certainty='certain', note_en='Son of Sanda Thuriya III', note_zh='散达·图里亚三世之子', reason='1734–1736 -> 1734–1735 (list)')
ren('R014094', 'name in the list', name_en='Sanda Wizala', name_zh='散达·维扎拉')
R('R014094', start='1737', end='1738', certainty='certain', note_en='Cousin of Narapawara', note_zh='那罗波瓦拉之堂兄弟', reason='1736–1742 -> 1737–1738 (list)')
R('R014095', start='1738', end='1743', certainty='certain', note_en='Brother of Sanda Wizala', note_zh='散达·维扎拉之弟', reason='1742–1761 -> 1738–1743 (list)')
R('R014096', start='1774', end='1777', certainty='certain', note_en='Brother-in-law of Apaya', note_zh='阿巴亚之内兄弟', reason='1761–1764 -> 1774–1777 (list)')
R('R014097', start='1777', end='1782', certainty='certain', note_en='Usurper', note_zh='篡位者', reason='1764–1777 -> 1777–1782 (list)')
R('R014099', certainty='certain', note_en='Nephew-in-law of Sanda Thaditha; deposed when Bodawpaya\'s army took Mrauk U (2 January 1785)', note_zh='散达·塔迪塔之姻侄；孟云军取妙乌时被废（1785年1月2日）', reason='checked (list)')
for rid, nm in [('R014086', 'Sanda Thudhamma II (1698–1700)'), ('R014091', 'Sanda Vimala III (1710–1731)'), ('R014098', 'Sanda Thumana II (1777–1782)')]:
    drop(rid, f'{nm} is not in the {LAM}; its years are those of Naradipati I, Sanda Wizaya and Sanda Thaditha')
for en, zh, s, e, nen, nzh in [('Minkhaung', '明康', 1521, 1531, 'Younger brother of Thazata', '塔扎塔之弟'), ('Sekkya', '塞迦', 1564, 1572, 'Brother of Saw Hla', '索拉之弟'),
                               ('Sanay', '散奈', 1638, 1638, 'Son of Thiri Thudhamma; died after 26 days (June 1638)', '提里·图达玛之子；在位26日而卒（1638年6月）'),
                               ('Thiri Thuriya', '提里·图里亚', 1674, 1685, 'Son of Sanda Thudhamma (Uggabala)', '散达·图达玛之子（乌伽巴拉）'),
                               ('Wara Dhammaraza', '瓦拉·达摩罗阇', 1685, 1692, 'Brother of Thiri Thuriya', '提里·图里亚之弟'),
                               ('Muni Thudhammaraza', '牟尼·图达摩罗阇', 1692, 1694, 'Elder brother', '兄'),
                               ('Narapawara', '那罗波瓦拉', 1735, 1737, 'Usurper', '篡位者'), ('Nara Apaya', '那罗阿巴亚', 1743, 1761, 'Uncle of Madarit', '马达里特之叔'),
                               ('Thirithu', '提里图', 1761, 1762, 'Son of Nara Apaya', '那罗阿巴亚之子'), ('Sanda Parama', '散达·帕拉马', 1762, 1764, 'Brother of Thirithu', '提里图之弟'),
                               ('Apaya', '阿巴亚', 1764, 1774, 'Brother-in-law of Sanda Parama', '散达·帕拉马之内兄弟')]:
    add(MRU, en, zh, s, e, cert='certain', nen=nen, nzh=nzh)
# --- Prome
for rid, nen, nzh in [('R014641', 'Son of Narapati I of Ava; seized Prome and declared himself king (1482)', '阿瓦那罗波帝一世之子；据卑谬称王（1482年）'),
                      ('R014642', 'Son of Thado Minsaw; carried off by Sawlon (1532) and shut out by his son', '德多敏绍之子；为思伦所掳（1532年），其子拒之'),
                      ('R014643', 'Son of Bayin Htwe; a nominal vassal of Shan-held Ava, ally of Takayutpi', '巴因岱之子；为掸人所据阿瓦之名义藩属，达加瑜比之盟友'),
                      ('R014644', 'Brother of Narapati; surrendered to Toungoo (19 May 1542)', '那罗波帝之弟；降于东吁（1542年5月19日）')]:
    R(rid, certainty='certain', note_en=nen, note_zh=nzh, reason='checked against the ' + LBM)
# --- Toungoo
for rid, nen, nzh in [('R014646', 'Governor of Toungoo from 1485, independent king from 16 October 1510', '1485年起任东吁总督，1510年10月16日独立称王'),
                      ('R014647', 'Son of Mingyi Nyo; conquered Hanthawaddy; crowned at Pagan (1544); murdered (30 April 1550)', '明吉瑜之子；征服勃固；于蒲甘加冕（1544年）；遇弑（1550年4月30日）'),
                      ('R014649', 'Son of Bayinnaung; taken prisoner when Pegu fell (19 December 1599), died at Toungoo (1600)', '莽应龙之子；勃固陷落时被俘（1599年12月19日），卒于东吁（1600年）'),
                      ('R014650', 'Son of Bayinnaung; held Ava from 1597, king from 19 December 1599, crowned 25 February 1600', '莽应龙之子；1597年起据阿瓦，1599年12月19日称王，1600年2月25日加冕'),
                      ('R014651', 'Son of Nyaungyan; took Syriam from de Brito (1613); killed by his son (1628)', '良渊之子；自德布里托手中取沙廉（1613年）；为其子所弑（1628年）'),
                      ('R014652', 'Uncle of Minye Deibba; moved the court to Ava (1635); the revenue inquest of 1635', '明耶迪巴之叔；还都阿瓦（1635年）；1635年赋税清查'),
                      ('R014653', 'Son of Thalun; deposed by his brother (1661)', '他隆之子；为其弟所废（1661年）'), ('R014654', 'Brother of Pindale; surrendered the Yongli Emperor to the Qing (1662)', '平达力之弟；交出永历帝于清（1662年）'),
                      ('R014655', 'Son of Pye', '卑王之子'), ('R014656', 'Grandson of Thalun', '他隆之孙'), ('R014657', 'Son of Minye Kyawhtin', '明耶觉丁之子'), ('R014658', 'Son of Sanay', '沙内之子'),
                      ('R014659', 'Son of Taninganway; carried off to Pegu when Ava fell (1752) and later executed', '德宁格威之子；阿瓦陷落时被掳至勃固（1752年），后被处死')]:
    R(rid, src='enwiki;britannica_nanda_bayin' if rid in ('R014649', 'R014650') else W, certainty='certain', note_en=nen, note_zh=nzh, reason='checked against the ' + LBM)
R('R014648', start='1550', certainty='certain', note_en='Brother-in-law of Tabinshwehti; proclaimed on his death (30 April 1550), crowned after retaking Toungoo and Pegu (1551)', note_zh='莽瑞体之妻兄弟；其卒时称王（1550年4月30日），复取东吁、勃固后加冕（1551年）', reason='start 1551 -> 1550 (list)')
ren('R014649', 'the list names him Nanda', name_en='Nanda Bayin', alt_name_en='Nanda', alt_name_zh='南达')
add(RTOU or TOU, 'Minye Deibba', '明耶迪巴', 1628, 1629, cert='certain', nen='Son of Anaukpetlun, whom he killed; overthrown by Thalun (19 August 1629)', nzh='阿那毕隆之子，弑父；为他隆所推翻（1629年8月19日）')
# --- Konbaung
for rid, nen, nzh in [('R016424', 'Village headman of Moksobo who rose against the Mon (29 February 1752); died on campaign in Siam (11 May 1760)', '莫克索波村长，起兵抗孟人（1752年2月29日）；征暹途中卒（1760年5月11日）'),
                      ('R016425', 'Eldest son of Alaungpaya', '雍笈牙长子'), ('R016426', 'Second son of Alaungpaya; destroyed Ayutthaya (1767) and repelled the Qing', '雍笈牙次子；灭阿瑜陀耶（1767年），击退清军'),
                      ('R016427', 'Son of Hsinbyushin; overthrown (1782)', '辛标信之子；被推翻（1782年）'), ('R016428', 'Son of Naungdawgyi; reigned five days (February 1782)', '囊陀基之子；在位五日（1782年2月）'),
                      ('R016429', 'Fourth son of Alaungpaya; conquered Arakan (1785)', '雍笈牙第四子；征服若开（1785年）'), ('R016430', 'Grandson of Bodawpaya; lost the First Anglo-Burmese War', '孟云之孙；第一次英缅战争战败'),
                      ('R016431', 'Brother of Bagyidaw, whom he overthrew (1837)', '巴基道之弟，推翻其兄（1837年）'), ('R016432', 'Son of Tharrawaddy; lost Lower Burma (1852); deposed by Mindon', '达亚瓦底之子；失下缅甸（1852年）；为敏东所废'),
                      ('R016433', 'Half-brother of Pagan; founded Mandalay (1857)', '蒲甘王之异母弟；建曼德勒（1857年）'), ('R016434', 'Son of Mindon; deposed and exiled by the British (29 November 1885)', '敏东之子；为英国废黜并流放（1885年11月29日）')]:
    R(rid, src='enwiki;britannica_alaungpaya' if rid == 'R016424' else W, certainty='certain', note_en=nen, note_zh=nzh, reason='checked against the ' + LBM)
ren('R016428', 'the list names him Phaungka', name_en='Phaungka', alt_name_en='Phaungkaza Maung Maung', alt_name_zh='邦卡扎貌貌')
# --- adds: Möng Mao (enwiki list of monarchs; Ming shi ch. 314)
SAO = 'title.saopha'
d.add_term('titles', id=SAO, en='Saopha', zh='召法', gender='m', note_en='"Lord of heaven", the title of the rulers of the Tai (Shan) states (sawbwa in Burmese)', note_zh='“天之主”，傣（掸）邦君主之称号（缅语作“绍帕”）', source=W)
for en, zh, s, e, sp, cert, alt, altz, nen, nzh, src in [
        ('Si Kefa', '思可法', 1335, 1369, 'circa', 'probable', 'Hsö Hkan Hpa', '混函法', 'Founder of Möng Mao\'s power; defeated the Yuan expeditions (1342–1348), sacked Sagaing and Pinya (1364)', '麓川强盛之始；击败元军征讨（1342—1348年），破实皆、彬牙（1364年）', W),
        ('Zhao Bingfa', '昭併发', 1369, 1378, '', 'probable', 'Hsö Pem Hpa', '昭併发', 'Eldest son of Si Kefa', '思可法长子', W),
        ('Tai Bian', '台扁', 1378, 1379, '', 'probable', '', '', 'Son of Zhao Bingfa; killed by his uncle', '昭併发之子；为其叔所杀', W),
        ('Zhao Xiaofa', '昭肖发', 1379, 1380, '', 'probable', '', '', 'Brother of Zhao Bingfa; killed by bandits', '昭併发之弟；为盗所杀', W),
        ('Si Wafa', '思瓦发', 1380, 1382, 'circa', 'probable', '', '', 'Brother; attacked the Ming at Jinchi and was murdered (1382)', '弟；攻明金齿，被杀（1382年）', W),
        ('Si Lunfa', '思伦发', 1382, 1399, '', 'certain', 'Hsö Hom Hpa', '思伦发', 'Grandson of Si Kefa; submitted to the Ming (1382), fought them (1385–1388); driven out by Dao Ganmeng (1397) and restored by a Ming army (1398)', '思可法之孙；归附明（1382年），复与明战（1385—1388年）；为刀干孟所逐（1397年），明军送还复位（1398年）', 'enwiki;mingshi314_ws'),
        ('Si Hangfa', '思行发', 1399, 1413, 'circa', 'probable', '', '', 'Son of Si Lunfa (Si Xingfa 思行發 in the Ming shi); resigned in favour of his brother (1413)', '思伦发之子（《明史》作思行发）；让位于其弟（1413年）', 'enwiki;mingshi314_ws'),
        ('Si Renfa', '思任发', 1413, 1444, '', 'certain', 'Hsö Ngan Hpa', '思任发', 'Brother; reconquered Möng Yang and fought the Ming campaigns; fled to Ava (1442), whose king handed over his head (1446); his son Si Jifa held out at Möng Yang', '弟；复取孟养，抗明征讨；逃奔阿瓦（1442年），阿瓦王献其首（1446年）；其子思机发据孟养', 'enwiki;mingshi314_ws')]:
    add(MMAO, en, zh, s, e, title=SAO, sp=sp, cert=cert, alt_en=alt, alt_zh=altz, nen=nen, nzh=nzh, src=src)
# --- Hsenwi (enwiki saopha table; the Ming names cannot be matched with certainty)
HSN = ('Shan list (enwiki "Hsenwi State"); the Ming records name Han Difa (罕的法, c. 1402–1405), Han Binfa (罕賓發), Han Menfa (罕門法, 1428), Han Gaifa (罕蓋法, 1440) and Han Luofa (罕落法, 1453), whose identification with this list is uncertain',
       '掸文名录（英文维基“木邦”）；明代记载有罕的法（约1402—1405年）、罕宾发、罕门法（1428年）、罕盖法（1440年）、罕落法（1453年），与此名录之对应不确')
for i, (en, zh, s, e, sp) in enumerate([('Hkam Pem Hpa', '罕并法', 1402, 1406, 'circa'), ('Hkam Pöt Hpa', '罕波法', 1406, 1408, ''), ('Hkam Hkai Hpa', '罕凯法', 1408, 1412, ''),
                                        ('Hkam Yawt Hpa', '罕约法', 1412, 1445, ''), ('Hkam Wat Hpa', '罕瓦法', 1445, 1460, ''), ('Hkam Hep Hpa', '罕赫法', 1460, 1496, ''),
                                        ('Hkam Hsen Hpa', '罕先法', 1522, 1532, ''), ('Hkam Hken Hpa', '罕肯法', 1532, 1537, ''), ('Hkam Pak Hpa', '罕帕法', 1537, 1541, ''),
                                        ('Hkam Hsen Löng Hpa', '罕先弄法', 1541, min(1570, HSW_END), '')]):
    add(HSW, en, zh, s, e, title=SAO, sp=sp, cert='disputed', nen=(HSN[0] if i == 0 else 'Shan list (enwiki); dates converted from the chronicle, disputed') + ('; reigned until 1570 (after the polity\'s end)' if en == 'Hkam Hsen Löng Hpa' and HSW_END == 1557 else ''),
        nzh=(HSN[1] if i == 0 else '掸文名录（英文维基）；年代据编年史换算，有争议') + ('；在位至1570年（政权终止之后）' if en == 'Hkam Hsen Löng Hpa' and HSW_END == 1557 else ''),
        src='enwiki;mingshi315_ws' if i == 0 else W)
if SW['D3'] == 'b':
    add(HSW, 'Hkam Hküng Hpa', '罕昆法', 1570, 1606, title=SAO, cert='disputed', nen='Shan list (enwiki), reigning to 1632; the Ming shi has Han Qin (罕欽, made commissioner 1584) and his uncle Han Ji (罕𧛾), carried off by Burma in 1606', nzh='掸文名录（英文维基），在位至1632年；《明史》作罕钦（1584年为宣慰）及其叔罕𧛾，1606年为缅所掳', src='enwiki;mingshi315_ws')
# --- Möng Yang (enwiki saopha table, unreferenced; Ming shi ch. 315)
MYN = ('Shan list (enwiki "Möng Yang", unreferenced)', '掸文名录（英文维基“孟养”，无出处）')
if SW['D4'] == 'a':
    add(MYANG, 'Hso Lui Hpa', '思陆发', 1449, 1451, title=SAO, sp='circa', cert='disputed', alt_en='Silu', alt_zh='思陆', nen=MYN[0] + '; Silu, younger son of Si Renfa, who made peace with the Ming general at the Irrawaddy boundary stone (1449); ruled again 1486–1519', nzh=MYN[1] + '；思任发之幼子思陆，于伊洛瓦底江界碑与明将议和（1449年）；1486—1519年再立')
    add(MYANG, 'Hso Bou Hpa', '思卜发', 1451, 1461, title=SAO, cert='probable', alt_en='Si Bufa', alt_zh='思卜发', nen='Son of Si Renfa; asked the Ming for Mengyang (1451) and held it although the court had given it to Ava (Ming shi ch. 315)', nzh='思任发之子；请管孟养（1451年），虽明已授缅仍据之（《明史》卷315）', src='enwiki;mingshi315_ws')
add(MYANG, 'Hso Hong Hpa', '思洪发', MY_START if SW['D4'] == 'b' else 1461, 1480, title=SAO, cert='probable', alt_en='Si Hongfa', alt_zh='思洪发', nen='Son of Si Bufa; sent tribute under the name of Mengyang "as if he owned the land" (Ming shi ch. 315)', nzh='思卜发之子；朝贡辄署孟养地名，“俨然自有其地”（《明史》卷315）', src='enwiki;mingshi315_ws')
add(MYANG, 'Hso Lui Hpa', '思陆发', 1486, 1519, title=SAO, cert='disputed', alt_en='Si Lufa', alt_zh='思陆发', nen=MYN[0] + '; Si Lufa of Mengyang Jinshajiang in the Ming shi, who fought Mengmi and Hsenwi (1480s–1500s); the years 1480–1486 have no recorded ruler', nzh=MYN[1] + '；《明史》之孟养金沙江思陆发，与孟密、木邦交战（1480—1500年代）；1480—1486年无君主记载', src='enwiki;mingshi315_ws')
add(MYANG, 'Sawlon', '思伦', 1519, 1533, title=SAO, cert='certain', alt_en='Hso Long Hpa', alt_zh='思伦', nen='Led the Shan confederation that sacked Ava (1525) and took it (1527); murdered by his own ministers on the way back from Prome (1533)', nzh='率掸邦联盟破阿瓦（1525年）并取之（1527年）；自卑谬返程时为其大臣所杀（1533年）')
add(MYANG, 'Sao Sui Kiao', '召随乔', 1533, 1547, title=SAO, cert='disputed', nen=MYN[0] + '; flagged in the article as inconsistent (perhaps Thohanbwa, king of Ava 1527–1542)', nzh=MYN[1] + '；条目标为前后不一（或即1527—1542年之阿瓦王思洪法）')
add(MYANG, 'Hso Hkuan Hpa', '思宽法', 1547, 1557, title=SAO, cert='disputed', nen=MYN[0] + '; reigning to 1564; flagged as perhaps Sawlon II. Sithu Kyawhtin led the Möng Yang faction at Sagaing and Ava (1546–1555)', nzh=MYN[1] + '；在位至1564年；标为或即思伦二世。悉都觉廷于实皆、阿瓦领导孟养派（1546—1555年）')
# --- Restored Hanthawaddy
add(RHAN, 'Smim Htaw Buddhaketi', '斯敏陶·佛陀吉提', 1740, 1747, cert='certain', nen='A Mon-speaking Burman of royal lineage (cousin of Mahadhammaraza Dipadi) elected by the Pegu court (8 December 1740); fled to Chiang Mai (1747)', nzh='王室出身、操孟语之缅人（摩诃达摩罗阇帝帕帝之堂兄弟），为勃固朝臣所立（1740年12月8日）；逃往清迈（1747年）')
add(RHAN, 'Binnya Dala', '宾尼亚·达拉', 1747, 1757, cert='certain', nen='Father-in-law of Smim Htaw; took Ava (1752); captured when Pegu fell (6 May 1757), executed in 1775', nzh='斯敏陶之岳父；取阿瓦（1752年）；勃固陷落时被俘（1757年5月6日），1775年被处死', src='enwiki;britannica_alaungpaya')
# V14: an English alternative name needs a Chinese one
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)', source=W)

# ------------------------------------------------------------------ 8. attributes (§7)
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.martaban', 'Martaban', '莫塔马', 'Mottama', '莫塔马', 'MMR', 'Mottama', 'First capital of Hanthawaddy (1287–1364)', '勃固王朝之首都（1287—1364年）')
term('place.toungoo', 'Toungoo', '东吁', 'Taungoo', '东吁', 'MMR', 'Taungoo', 'Seat of the Toungoo kings (1510–1539)', '东吁诸王之驻地（1510—1539年）')
term('place.amarapura', 'Amarapura', '阿摩罗补罗', 'Amarapura', '阿摩罗补罗', 'MMR', 'Amarapura', 'Konbaung capital (1783–1821, 1842–1859)', '贡榜王朝都城（1783—1821、1842—1859年）')
term('place.shwebo', 'Shwebo', '瑞冒', 'Shwebo', '瑞冒', 'MMR', 'Shwebo', 'Moksobo, Alaungpaya\'s seat (1752–1760)', '莫克索波，雍笈牙之驻地（1752—1760年）')
term('place.selan', 'Selan', '者阑', 'Ruili area, Yunnan', '云南瑞丽一带', 'CHN', 'Selan', 'Capital of Möng Mao on the Shweli', '瑞丽江畔麓川之都城')
term('place.hsenwi', 'Hsenwi', '木邦', 'Theinni', '登尼', 'MMR', 'Theinni', 'Seat of the saophas of Hsenwi', '木邦土司之驻地')
term('place.mohnyin', 'Mohnyin', '莫宁', 'Mohnyin', '莫宁', 'MMR', 'Mohnyin', 'Seat of the saophas of Möng Yang', '孟养土司之驻地')
for pid_, req in [('place.ava', 'Inwa'), ('place.hanthawaddy', 'Bago, Myanmar'), ('place.mrauk_u', 'Mrauk U'), ('place.prome', 'Pyay'), ('place.mandalay', 'Mandalay')]:
    if not next(t for t in d.t['vocab/places'] if t['id'] == pid_)['wikidata']:
        d.request_wikidata('places', pid_, req)
d.add_term('languages', id='lang.shan', en='Shan', zh='掸语', parent='lang.tai_kadai', level='language', iso639_3='shn', glottocode='shan1277', source=W)
d.request_wikidata('languages', 'lang.shan', 'Shan language')
d.add_term('religions', id='rel.tai_folk_religion', en='Tai folk religion (Satsana Phi)', zh='傣泰民间信仰（鬼神崇拜）', parent='rel.east_asian_religions', level='tradition', source=W,
           note_en='The cult of the phi (spirits) of the Tai peoples, beside Buddhism', note_zh='傣泰诸民族之鬼神（披）崇拜，与佛教并存')
d.request_wikidata('religions', 'rel.tai_folk_religion', 'Tai folk religion')

for pid in (HAN, AVA, MRU, PRO, TOU, KON) + ((RTOU,) if RTOU else ()):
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
KINGB = ('A king above ministers (the Hluttaw) and appointed or hereditary governors and vassal rulers', '国王居大臣（议事院）及委任或世袭之总督与藩王之上')
# Hanthawaddy
att(HAN, 'government_type', 'gov.mon', '', 1287, 1552, 'true', 'A king at Martaban, later Pegu, over the governors of the three Mon regions (a loose federation before Razadarit)', '国王驻莫塔马、后驻勃固，统领孟人三区之总督（罗娑陀利以前结合松散）', 'probable')
att(HAN, 'capital', 'place.martaban', 'seat', 1287, 1369, 'true', 'Martaban; the court at Donwun 1364–1369', '莫塔马；1364—1369年宫廷驻东文')
att(HAN, 'capital', 'place.hanthawaddy', 'seat', 1369, 1552, 'false', 'Pegu (Hanthawaddy)', '勃固（汉达瓦底）')
att(HAN, 'ethnic_group', 'eth.mon', 'ruling', 1287, 1552, 'true')
att(HAN, 'language', 'lang.mon', 'official', 1287, 1552, 'true', 'Middle Mon of the court and the inscriptions (Wareru\'s law book, the Kalyani inscriptions in Mon and Pali)', '宫廷与碑铭之中古孟语（伐丽流法典、迦梨耶尼碑之孟文与巴利文）')
att(HAN, 'language', 'lang.old_burmese', 'official', 1287, 1552, 'false', 'Burmese used beside Mon in the inscriptions and the court', '碑铭与宫廷中与孟语并用之缅语', 'probable')
att(HAN, 'language', 'lang.pali', 'liturgical', 1287, 1552, 'false')
att(HAN, 'religion', *THV, 1287, 1552, 'true', 'Theravada of the Sinhalese order, reformed by Dhammazedi (1479)', '僧伽罗派上座部，达摩悉提改革（1479年）')
# Ava
att(AVA, 'government_type', 'gov.mon.absolute', '', 1365, 1555, 'true', 'A king ruling by decree with vassal governors (enwiki infobox: "None (Rule by decree)")', '国王以诏令施治，设藩属总督（英文维基信息框：“诏令治国”）', 'probable')
att(AVA, 'capital', 'place.ava', 'seat', 1365, 1555, 'true')
att(AVA, 'ethnic_group', 'eth.bamar', 'ruling', 1365, 1527, 'true')
att(AVA, 'ethnic_group', 'eth.shan', 'ruling', 1527, 1555, 'false', 'The Shan kings of the Möng Yang and Hsipaw houses', '孟养与昔卜家族之掸人诸王')
att(AVA, 'language', 'lang.old_burmese', 'official', 1365, 1555, 'true', 'Late Old Burmese of the inscriptions and the court literature', '碑铭与宫廷文学之晚期古缅语')
att(AVA, 'religion', *THV, 1365, 1555, 'true')
# Mrauk U
att(MRU, 'government_type', 'gov.mon', '', MRU_START, 1785, 'true', 'A king with ministers and governors (Launggyet, Chittagong, Sandoway); the guards made kings after 1684', '国王与大臣及总督（朗吉、吉大港、山多威）；1684年后禁卫军废立君主', 'probable')
att(MRU, 'capital', 'place.launggyet', 'seat', MRU_START, 1430, 'false') if SW['D2'] == 'a' else None
att(MRU, 'capital', 'place.mrauk_u', 'seat', max(1430, MRU_START), 1785, 'true')
att(MRU, 'ethnic_group', 'eth.rakhine', 'ruling', MRU_START, 1785, 'true')
att(MRU, 'language', 'lang.rakhine', 'official', MRU_START, 1785, 'true')
att(MRU, 'language', 'lang.persian', 'official', MRU_START, 1666, 'false', 'Persian on the coins (Burmese on one side, Persian on the other) and in the dealings with Bengal', '钱币（一面缅文，一面波斯文）及与孟加拉往来所用之波斯语', 'probable')
att(MRU, 'religion', *THV, MRU_START, 1785, 'true')
att(MRU, 'religion', 'rel.sunni_islam', 'minor', MRU_START, 1785, 'false', 'Bengali Muslims at court and in the guards; the kings took Muslim titles', '宫廷与卫队中之孟加拉穆斯林；诸王用穆斯林称号', 'probable')
# Prome
att(PRO, 'government_type', 'gov.mon', '', 1482, 1542, 'true', 'A king over the Prome, Tharrawaddy and Myede districts', '国王统领卑谬、沙耶瓦底与米德诸区', 'probable')
att(PRO, 'capital', 'place.prome', 'seat', 1482, 1542, 'true')
att(PRO, 'ethnic_group', 'eth.bamar', 'ruling', 1482, 1542, 'true')
att(PRO, 'language', 'lang.old_burmese', 'official', 1482, 1542, 'true')
att(PRO, 'religion', *THV, 1482, 1542, 'true')
# Toungoo (one or two polities)
for pid in (TOU,) + ((RTOU,) if RTOU else ()):
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon.absolute', '', s_, e_, 'true', *KINGB, 'probable')
    att(pid, 'ethnic_group', 'eth.bamar', 'ruling', s_, e_, 'true')
    att(pid, 'language', 'lang.burmese', 'official', s_, e_, 'true', 'Middle Burmese (no ISO code of its own: Burmese)', '中古缅语（无独立ISO代码：记为缅语）')
    att(pid, 'language', 'lang.pali', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', *THV, s_, e_, 'true')
for cap, cs1, ce1, prim in [('place.toungoo', 1510, 1539, 'true'), ('place.hanthawaddy', 1539, 1599, 'false'), ('place.ava', 1599, 1613, 'true'), ('place.hanthawaddy', 1613, 1635, 'false'), ('place.ava', 1635, 1752, 'false')]:
    pid = TOU if (RTOU is None or cs1 < 1599) else RTOU
    att(pid, 'capital', cap, 'seat', cs1, ce1, 'true' if (cs1 == 1510 or (RTOU and cs1 == 1599)) else 'false')
# Konbaung
att(KON, 'government_type', 'gov.mon.absolute', '', 1752, 1885, 'true', 'An absolute monarch with the Hluttaw (council of ministers) and appointed governors (myowun)', '专制君主，设议事院（大臣会议）与委任总督（缪温）', 'certain')
for cap, cs1, ce1, prim in [('place.shwebo', 1752, 1760, 'true'), ('place.sagaing', 1760, 1765, 'false'), ('place.ava', 1765, 1783, 'false'), ('place.amarapura', 1783, 1821, 'false'),
                            ('place.ava', 1821, 1842, 'false'), ('place.amarapura', 1842, 1859, 'false'), ('place.mandalay', 1859, 1885, 'false')]:
    att(KON, 'capital', cap, 'seat', cs1, ce1, prim)
att(KON, 'ethnic_group', 'eth.bamar', 'ruling', 1752, 1885, 'true')
att(KON, 'language', 'lang.burmese', 'official', 1752, 1885, 'true')
att(KON, 'language', 'lang.pali', 'liturgical', 1752, 1885, 'false')
att(KON, 'religion', *THV, 1752, 1885, 'true')
# adds
for pid, cap in [(MMAO, 'place.selan'), (HSW, 'place.hsenwi'), (MYANG, 'place.mohnyin')]:
    s_, e_ = span_of(pid)
    att(pid, 'government_type', 'gov.mon', '', s_, e_, 'true', 'A saopha over ranked officials and subordinate chiefs, each holding land and people (the Baiyi zhuan, 1396)', '召法统领分等官员与属下首领，各领土地人民（《百夷传》，1396年）', 'probable')
    att(pid, 'capital', cap, 'seat', s_, e_, 'true')
    att(pid, 'ethnic_group', 'eth.shan', 'ruling', s_, e_, 'true', 'Tai Mao and Shan' if pid == MMAO else '', '傣卯与掸' if pid == MMAO else '')
    att(pid, 'language', 'lang.shan', 'official', s_, e_, 'true', 'Old Shan (Tai Mao) of the court and chronicles', '宫廷与编年史之古掸语（傣卯语）', 'probable')
att(MMAO, 'religion', 'rel.tai_folk_religion', 'official', 1335, 1444, 'true', 'The phi cult of the Tai court; Buddhism reached the court under Si Lunfa (Ming shi: "the Pingmian did not favour the Buddha" before)', '傣族宫廷之鬼神崇拜；思伦发时佛教入宫（《明史》：此前“平缅俗不好佛”）', 'probable', 'enwiki;mingshi314_ws')
att(MMAO, 'religion', 'rel.theravada_buddhism', 'minor', 1390, 1444, 'false', 'From Si Lunfa\'s conversion (1390s); its spread contested at court (Dao Ganmeng\'s revolt)', '自思伦发皈依（1390年代）起；宫廷中有争议（刀干孟之乱）', 'probable', 'enwiki;mingshi314_ws', sp='circa')
for pid in (HSW, MYANG):
    s_, e_ = span_of(pid)
    att(pid, 'religion', 'rel.theravada_buddhism', 'official', s_, e_, 'true', '', '', 'probable')
    att(pid, 'religion', 'rel.tai_folk_religion', 'major', s_, e_, 'false', '', '', 'probable')
att(RHAN, 'government_type', 'gov.mon', '', 1740, 1757, 'true', 'A king elected by the Pegu court, with Mon ministers and generals', '勃固朝臣推立之国王，设孟族大臣与将领', 'probable')
att(RHAN, 'capital', 'place.hanthawaddy', 'seat', 1740, 1757, 'true')
att(RHAN, 'ethnic_group', 'eth.mon', 'ruling', 1740, 1757, 'true')
att(RHAN, 'language', 'lang.mon', 'official', 1740, 1757, 'true')
att(RHAN, 'religion', *THV, 1740, 1757, 'true')

# ------------------------------------------------------------------ 9. measures (§7b): one row per graded phase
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
CL = lambda nm, y, v, extra='', extra_zh='': n(f'Area: Cliopatria\'s {nm} ({y}), {v} thousand km².' + (' ' + extra if extra else ''), f'面积：Cliopatria之{nm}（{y}），{float(v):g}千平方公里。' + extra_zh)
HANN = lambda y, v, x='', xz='': CL('Hanthawaddy Kingdom', y, v, x, xz)
rows(HAN, {1287: (78.823, 1300, *G, 1.0, 1300, *EA, *HANN('1294–1374', '78.823')), 1330: (78.823, 1350, *G, 1.0, 1350, *EA, *HANN('1294–1374', '78.823')),
           1384: (78.768, 1400, *G, 1.0, 1400, *EA, *HANN('1375–1428', '78.768')), 1424: (78.317, 1440, *G, 1.0, 1440, *EA, *HANN('1429–1449', '78.317')),
           1471: (78.206, 1500, *G, 1.0, 1500, *EA, *HANN('1487–1506', '78.206')),
           1550: (8, 1551, *EA, 0.2, 1551, *EA, *n('Area: estimate; Pegu and its district (the kingdom "did not extend much outside the city of Bago").', '面积：估计值；勃固及其周边（其国“未出勃固城多远”）。'))})
AVAN = lambda y, v, x='', xz='': CL('Ava Kingdom', y, v, x, xz)
rows(AVA, {1365: (193.597, 1375, *G, 1.0, 1375, *EA, *AVAN('1375–1428', '193.597')), 1385: (193.597, 1400, *G, 1.0, 1400, *EA, *AVAN('1375–1428', '193.597')),
           1426: (192.372, 1440, *G, 1.2, 1440, *EA, *AVAN('1429–1481', '192.372')), 1480: (173.693, 1490, *G, 1.2, 1490, *EA, *AVAN('1487–1501', '173.693')),
           1527: (114.395, 1528, *GD, 1.0, 1530, *EA, *AVAN('1526–1528', '114.395', 'Cliopatria draws Ava after 1528 inside its "Shan States"; the 1528 figure (without Prome and Toungoo) stands for the Shan kings\' Ava, which lost Pagan in 1544, so disputed.', 'Cliopatria将1528年后之阿瓦画入其“掸邦”；以1528年数字（不含卑谬、东吁）代表掸王之阿瓦，其1544年失蒲甘，故标争议。'))})
MRUN = lambda y, v, x='', xz='': CL('Kingdom of Mrauk U', y, v, x, xz)
rows(MRU, {MRU_START: (84.574, 1450, *G, 0.6, 1450, *EA, *MRUN('1429–1481', '84.574')), 1459: (84.395, 1500, *G, 0.6, 1500, *EA, *MRUN('1482–1528', '84.395')),
           1531: (102.177, 1540, *GD, 0.8, 1540, *EA, *MRUN('1534–1546', '102.177', 'With Chittagong; near the 100 thousand threshold, so disputed.', '含吉大港；接近10万门槛，故标争议。')),
           1593: (76.861, 1600, *G, 1.0, 1600, *EA, *MRUN('1588–1669', '76.861', 'The coast to Martaban held jointly with Toungoo\'s viceroy (1599–1603) is not counted (a short-lived occupation of a partner\'s conquest).', '1599—1603年与东吁总督共据之至莫塔马沿岸不计（与盟友所征服之地之短暂占领）。')),
           1638: (76.861, 1650, *G, 1.0, 1650, *EA, *MRUN('1588–1669', '76.861')), 1666: (58.855, 1700, *G, 0.8, 1700, *EA, *MRUN('1670–1740', '58.855')),
           1710: (58.855, 1750, *G, 0.8, 1750, *EA, *MRUN('1762–1782', '58.855'))})
PRON = lambda y, v, x='', xz='': CL('Prome Kingdom', y, v, x, xz)
rows(PRO, {1482: (19.356, 1510, *G, 0.3, 1510, *EA, *PRON('1502–1539', '19.356')), 1532: (19.58, 1541, *G, 0.3, 1540, *EA, *PRON('1540–1546', '19.58'))})
TOUN = lambda y, v, x='', xz='': CL('First Toungoo Empire', y, v, x, xz)
POP_TH = ('Population: estimate, near the 3 M threshold, so disputed.', '人口：估计值，接近300万门槛，故标争议。')
POP35 = ('Population: the census of Thalun\'s revenue inquest (1635), 1,982,000–2,313,000 for the Irrawaddy valley (enwiki infobox) (D).', '人口：他隆赋税清查（1635年）所得伊洛瓦底江流域198.2万—231.3万（英文维基信息框）（D）。')
TSPEC = {1510: (59.14, 1520, *G, 0.3, 1520, *EA, *TOUN('1502–1528', '59.14')), 1530: (107.814, 1545, *G, 1.5, 1545, *EA, *TOUN('1540–1546', '107.814')),
         1550: (1477.943, 1580, *G, 3.5, 1580, *EA, *n('Area: Cliopatria\'s First Toungoo Empire (1579–1587), 1,477.9 thousand km², with Lan Na, the Shan states, Manipur and Lan Xang; Ayutthaya, a vassal kingdom passing I5 in Cliopatria\'s drawing only in part, is not separated.', '面积：Cliopatria之第一东吁帝国（1579—1587年），147.79万平方公里，含兰纳、诸掸邦、曼尼普尔与澜沧；阿瑜陀耶为合于I5之藩属，图中未完全分开。', POP_TH)),
         1581: (704.139, 1590, *G, 2.5, 1590, *EA, *TOUN('1588–1594', '704.139')),
         1599: (521.477, 1625, *G, 2.0, 1625, *EA, *n('Area: Cliopatria\'s "First Toungoo Empire" (1619–1652), 521.5 thousand km² (Cliopatria continues the entity to 1756).', '面积：Cliopatria之“第一东吁帝国”（1619—1652年），52.15万平方公里（Cliopatria将该实体延续至1756年）。')),
         1629: (633.315, 1655, *G, 2.2, 1635, 'estimate', 'enwiki', 'probable', *n('Area: Cliopatria\'s "First Toungoo Empire" (1653–1658), 633.3 thousand km².', '面积：Cliopatria之“第一东吁帝国”（1653—1658年），63.33万平方公里。', POP35)),
         1661: (633.792, 1675, *G, 2.3, 1675, *EA, *n('Area: Cliopatria\'s "First Toungoo Empire" (1670–1682), 633.8 thousand km².', '面积：Cliopatria之“第一东吁帝国”（1670—1682年），63.38万平方公里。')),
         1698: (633.637, 1710, *G, 2.3, 1710, *EA, *n('Area: Cliopatria\'s "First Toungoo Empire" (1683–1733), 633.6 thousand km².', '面积：Cliopatria之“第一东吁帝国”（1683—1733年），63.36万平方公里。')),
         1733: (581.199, 1735, *G, 2.0, 1735, *EA, *n('Area: Cliopatria\'s "First Toungoo Empire" (1734–1737), 581.2 thousand km².', '面积：Cliopatria之“第一东吁帝国”（1734—1737年），58.12万平方公里。'))}
if RTOU:
    rows(TOU, TSPEC); rows(RTOU, TSPEC)
else:
    rows(TOU, TSPEC)
KONN = lambda nm, y, v: CL(nm, y, v)
rows(KON, {1752: (522.158, 1762, *G, 2.5, 1762, *EA, *KONN('Konbaung Dynasty', '1762–1768', '522.158')), 1763: (669.238, 1770, *G, 3.0, 1770, *EA, *n('Area: Cliopatria\'s Konbaung Dynasty (1769–1774), 669.2 thousand km², with Lan Na to 1775.', '面积：Cliopatria之贡榜王朝（1769—1774年），66.92万平方公里，含至1775年之兰纳。', POP_TH)),
           1782: (675.755, 1800, *G, 3.0, 1800, *EA, *n('Area: Cliopatria\'s Konbaung Dynasty (1794–1814), 675.8 thousand km², with Arakan.', '面积：Cliopatria之贡榜王朝（1794—1814年），67.58万平方公里，含若开。', POP_TH)),
           1819: (797.916, 1823, *G, 3.0, 1824, 'estimate', 'enwiki', 'disputed', 'Area: Cliopatria\'s "Burma" (1822–1824), 797.9 thousand km², with Manipur and Assam (the enwiki infobox gives 794,000 km² in 1824). Population: about 3 million in 1824 (enwiki infobox), at the threshold, so disputed (C).', '面积：Cliopatria之“缅甸”（1822—1824年），79.79万平方公里，含曼尼普尔与阿萨姆（英文维基信息框作1824年79.4万平方公里）。人口：1824年约300万（英文维基信息框），恰在门槛，故标争议（C）。'),
           1853: (437.084, 1855, *G, 2.5, 1860, *EA, *KONN('Burma', '1853–1858', '437.084'))})
rows(MMAO, {1335: (120, 1364, *EA, 0.5, 1364, *EA, *n('Area: estimate; no map (Cliopatria\'s "Shan States" is a collective). The Shweli valley with Hsenwi, Möng Mit, Möng Yang and Kale under its overlordship; the chronicles\' empire to Assam and Arakan is not counted. Near the 100 thousand threshold, so disputed.', '面积：估计值；无地图（Cliopatria之“掸邦”为合称）。瑞丽江流域及其宗主下之木邦、孟密、孟养与葛礼；编年史所称至阿萨姆与若开之帝国不计。接近10万门槛，故标争议。')),
            1382: (90, 1396, *EA, 0.5, 1396, *EA, *n('Area: estimate; the realm the Baiyi zhuan describes in 1396, smaller after the Ming took Jingdong and the eastern chiefs.', '面积：估计值；《百夷传》1396年所述之地，明取景东及东部诸酋后缩小。')),
            1413: (110, 1440, *EA, 0.5, 1440, *EA, *n('Area: estimate; Si Renfa\'s realm with Möng Yang (from 1426), before the Ming campaigns; near the threshold, so disputed.', '面积：估计值；思任发之地，含孟养（1426年起），明征讨之前；接近门槛，故标争议。'))})
HSWN = n('Area: estimate; no map. Hsenwi\'s lands west of the Salween (22.7 thousand km² in 1888, after the loss of Möng Hsu, Kehsi Mansam and the Wa states), with Mang Lon east of the river.', '面积：估计值；无地图。萨尔温江以西之木邦（1888年失孟苏、克锡曼山与佤邦后为2.27万平方公里），及江东之曼伦。')
rows(HSW, {1402: (35, 1420, *EA, 0.15, 1420, *EA, *HSWN), 1444: (38, 1450, *EA, 0.15, 1450, *EA, *HSWN), 1527: (35, 1540, *EA, 0.15, 1540, *EA, *HSWN)}
     | ({1557: (35, 1580, *EA, 0.15, 1580, *EA, *HSWN)} if SW['D3'] == 'b' else {}))
MYNA = n('Area: estimate; no map. The upper Irrawaddy around Mohnyin, with Mogaung and Katha under its lords at times.', '面积：估计值；无地图。莫宁一带之伊洛瓦底江上游，时兼孟拱与杰沙。')
rows(MYANG, {MY_START: (25, 1490, *EA, 0.1, 1490, *EA, *MYNA), 1519: (28, 1525, *EA, 0.1, 1525, *EA, *MYNA)})
rows(RHAN, {1740: (65, 1745, *EA, 0.9, 1745, *EA, *n('Area: estimate; Lower Burma to Prome and Toungoo by 1745, without Martaban and Tavoy (under Siamese protection).', '面积：估计值；1745年时下缅甸至卑谬、东吁，不含受暹罗保护之莫塔马与土瓦。')),
            1747: (110, 1752, *EA, 1.5, 1752, *EA, *n('Area: estimate; with Upper Burma to Ava held from March 1752 to late 1753; near the threshold, so disputed.', '面积：估计值；含1752年3月至1753年底所据至阿瓦之上缅甸；接近门槛，故标争议。'))})
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    links = [l for l in links if l[0]]
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
d.link_event('E01182', MMAO, 'party', '', source=W)
EV['han1287'] = ev('Wareru\'s declaration of independence at Martaban', '伐丽流于莫塔马独立', 'evt.independence', 1287, 1287, [(HAN, 'party', 'start'), (PAGAN, 'affected', '')],
   'Wareru, who had seized Martaban in 1285, declared independence from the collapsing Pagan kingdom with Sukhothai\'s backing (30 January 1287) and was crowned on 5 April (enwiki "Wareru"; Britannica).',
   '1285年据莫塔马之伐丽流在素可泰支持下宣布脱离崩溃中之蒲甘独立（1287年1月30日），4月5日加冕（英文维基“伐丽流”；大英百科）。', src='enwiki;britannica_wareru')
EV['fortyyears'] = ev('Forty Years\' War', '四十年战争', 'evt.war', 1385, 1424, [(AVA, 'party', 'phase'), (HAN, 'party', '')],
   'Ava, seeking to restore Pagan\'s realm, fought Hanthawaddy under Razadarit and his successors in Lower Burma and Arakan; the war ended in a stalemate (1424) that left both kingdoms in place (enwiki "Forty Years\' War").',
   '阿瓦欲恢复蒲甘疆域，与罗娑陀利及其继承者之勃固于下缅甸与若开交战；1424年相持而罢，两国并存（英文维基“四十年战争”）。')
EV['kalyani'] = ev('Kalyani reform of the Sangha', '迦梨耶尼僧团改革', 'evt.religious', 1476, 1479, [(HAN, 'party', '')],
   'Dhammazedi sent monks to be reordained in Sri Lanka and reordained the Sangha of his kingdom at the Kalyani ordination hall (1476–1479), recording the reform in the Kalyani inscriptions; the Sinhalese order spread across Burma (enwiki "Dhammazedi", "Kalyani Inscriptions").',
   '达摩悉提遣僧赴锡兰重受戒，并于迦梨耶尼戒堂为全国僧团重授戒（1476—1479年），刻迦梨耶尼碑记之；僧伽罗派遂遍行缅甸（英文维基）。')
EV['pro1482'] = ev('Prome\'s secession from Ava', '卑谬脱离阿瓦', 'evt.independence', 1482, 1482, [(PRO, 'party', 'start'), (AVA, 'affected', '')],
   'During the Yamethin rebellion against Minkhaung II, Thado Minsaw seized Prome and declared himself king; Ava\'s army failed to retake it (enwiki "Prome kingdom").',
   '耶米丁叛乱明康二世期间，德多敏绍据卑谬称王；阿瓦军未能收复（英文维基“卑谬王国”）。')
EV['tou1510'] = ev('Toungoo\'s independence', '东吁独立', 'evt.independence', 1510, 1510, [(TOU, 'party', 'start'), (AVA, 'affected', '')],
   'Mingyi Nyo, governor of Toungoo since 1485, broke with Ava and declared himself king (16 October 1510) (enwiki "Toungoo dynasty"; Britannica).',
   '1485年起任东吁总督之明吉瑜与阿瓦决裂，称王（1510年10月16日）（英文维基“东吁王朝”；大英百科）。', src='enwiki;britannica_toungoo')
EV['ava1527'] = ev('Shan conquest of Ava', '掸人取阿瓦', 'evt.invasion', 1524, 1527, [(MYANG, 'party', ''), (PRO, 'party', ''), (HSW, 'party', 'phase'), (AVA, 'affected', 'phase')],
   'The Shan confederation under Sawlon of Möng Yang, allied with Prome, invaded Ava (1524), sacked it (1525) and took it on 25 March 1527, placing Sawlon\'s son Thohanbwa on the throne (enwiki "Möng Yang", "Kingdom of Ava").',
   '孟养思伦所率掸邦联盟与卑谬联合侵阿瓦（1524年），破城（1525年），1527年3月25日取之，立思伦之子思洪法为王（英文维基“孟养”“阿瓦王国”）。', src='enwiki;mingshi315_ws')
EV['pro1532'] = ev('Confederation attack on Prome', '掸邦联盟攻卑谬', 'evt.invasion', 1532, 1532, [(MYANG, 'party', ''), (PRO, 'affected', 'phase')],
   'Sawlon, displeased with Prome\'s support, attacked it and carried off King Bayin Htwe; his son Narapati shut the gates against his father when he escaped, and Sawlon was murdered on the way home (1533) (enwiki "Prome kingdom").',
   '思伦不满卑谬之助，攻之并掳国王巴因岱；其脱逃后其子那罗波帝闭门拒父，思伦返程中遇弑（1533年）（英文维基“卑谬王国”）。')
EV['touhan'] = ev('Toungoo–Hanthawaddy War', '东吁—勃固战争', 'evt.war', 1534, 1541, [(TOU, 'party', ''), (HAN, 'affected', 'end')],
   'Tabinshwehti and Bayinnaung raided Hanthawaddy from 1534, took Pegu and the delta (1538–1539) and Martaban (1541); Takayutpi fled to Prome and died (enwiki "Toungoo–Hanthawaddy War").',
   '莽瑞体与莽应龙自1534年攻勃固，取勃固与三角洲（1538—1539年）及莫塔马（1541年）；达加瑜比逃卑谬而卒（英文维基“东吁—勃固战争”）。')
EV['pro1542'] = ev('Toungoo conquest of Prome', '东吁征服卑谬', 'evt.siege', 1541, 1542, [(TOU, 'party', ''), (PRO, 'affected', 'end'), (MRU, 'party', '')],
   'Toungoo besieged Prome from late 1541, defeated the relief armies of the Shan confederation and Mrauk U, and took the city when Minkhaung surrendered (19 May 1542) (enwiki "Prome kingdom").',
   '东吁自1541年末围卑谬，败掸邦联盟与妙乌之援军，明康投降而取其城（1542年5月19日）（英文维基“卑谬王国”）。')
EV['mru1545'] = ev('Toungoo–Mrauk-U War', '东吁—妙乌战争', 'evt.war', 1545, 1547, [(TOU, 'party', ''), (MRU, 'party', '')],
   'Tabinshwehti invaded Arakan, took Sandoway and reached Mrauk U, but withdrew before its fortifications (1547) (enwiki "Toungoo–Mrauk-U War").',
   '莽瑞体侵若开，取山多威，兵至妙乌，因其城防坚固而退（1547年）（英文维基“东吁—妙乌战争”）。')
EV['han1550'] = ev('Smim Htaw\'s revolt', '斯敏陶起事', 'evt.revolt', 1550, 1552, [(HAN, 'party', 'end'), (TOU, 'party', '')],
   'After Tabinshwehti\'s murder (1550) the Mon restored the kingdom at Pegu under Smim Sawhtut and Smim Htaw; Bayinnaung retook Toungoo and Pegu and defeated Smim Htaw (12 March 1552) (enwiki "Hanthawaddy kingdom").',
   '莽瑞体遇弑（1550年）后孟人拥斯敏梭都、斯敏陶于勃固复国；莽应龙复取东吁、勃固，败斯敏陶（1552年3月12日）（英文维基“勃固王朝”）。')
EV['ava1555'] = ev('Bayinnaung\'s conquest of Ava', '莽应龙取阿瓦', 'evt.invasion', 1554, 1555, [(TOU, 'party', ''), (AVA, 'affected', 'end')],
   'Bayinnaung marched on the Shan-held capital and took Ava (22 January 1555), ending the Kingdom of Ava (enwiki "Kingdom of Ava"; Britannica "Bayinnaung").',
   '莽应龙进军掸人所据之都城，取阿瓦（1555年1月22日），阿瓦王国亡（英文维基“阿瓦王国”；大英百科“莽应龙”）。')
EV['shan1557'] = ev('Bayinnaung\'s conquest of the Shan states', '莽应龙征服诸掸邦', 'evt.invasion', 1556, 1557, [(TOU, 'party', ''), (MYANG, 'affected', 'end'), (HSW, 'affected', 'end' if SW['D3'] == 'a' else 'phase')],
   'Bayinnaung took the cis-Salween Shan states in a series of campaigns: Möng Mit and Hsipaw (25 January 1557), Möng Yang (6 March) and Möng Kawng (11 March), with Hsenwi; their saophas served in his later wars (enwiki "Möng Yang", "Bayinnaung").',
   '莽应龙连年征讨萨尔温江西岸诸掸邦：孟密与昔卜（1557年1月25日）、孟养（3月6日）、孟拱（3月11日）及木邦；其土司后从征（英文维基“孟养”“莽应龙”）。')
EV['ayu1564'] = ev('Burmese–Siamese War (1563–1564)', '缅暹战争（1563—1564年）', 'evt.war', 1563, 1564, [(TOU, 'party', ''), (AYU, 'affected', '')],
   'Bayinnaung invaded Siam and forced Ayutthaya to submit as a vassal (1564), the first of his conquests of Siam (enwiki "Burmese–Siamese War (1563–1564)").',
   '莽应龙侵暹，迫阿瑜陀耶称臣为藩属（1564年），为其征暹之始（英文维基）。')
EV['pegu1599'] = ev('Fall of Pegu (1599)', '勃固陷落（1599年）', 'evt.siege', 1599, 1599, [(TOU, 'affected', 'end' if RTOU else 'phase'), (MRU, 'party', ''), (RTOU, 'party', 'start')],
   'The viceroys of Toungoo and Prome and the army of Mrauk U besieged Pegu; Nanda Bayin surrendered and was carried to Toungoo (19 December 1599), while Nyaungyan, master of Ava since 1597, was proclaimed king (Britannica "Nanda Bayin"; enwiki).',
   '东吁、卑谬总督与妙乌军围勃固；南达投降并被掳至东吁（1599年12月19日），1597年起据阿瓦之良渊称王（大英百科“南达”；英文维基）。', src='enwiki;britannica_nanda_bayin')
EV['syriam1613'] = ev('Siege of Syriam (1613)', '沙廉之围（1613年）', 'evt.siege', 1612, 1613, [(RTOU or TOU, 'party', '')],
   'Anaukpetlun besieged the Portuguese adventurer Filipe de Brito at Syriam and took it (1613), restoring Burmese control of Lower Burma; Pegu became the capital again (enwiki "Anaukpetlun").',
   '阿那毕隆围葡萄牙冒险家德布里托于沙廉，取之（1613年），收复下缅甸；复都勃固（英文维基“阿那毕隆”）。')
EV['inquest1635'] = ev('Thalun\'s revenue inquest', '他隆赋税清查', 'evt.reform', 1635, 1635, [(RTOU or TOU, 'party', '')],
   'Thalun ordered a census and revenue inquest of the kingdom (1635), the basis of the crown\'s control of manpower and taxes; the Irrawaddy valley counted about 2 million people (enwiki "Toungoo dynasty").',
   '他隆下令清查全国户口赋税（1635年），为王室掌控人力与赋税之基础；伊洛瓦底江流域约200万人（英文维基“东吁王朝”）。')
EV['mru1429'] = ev('Bengal restoration of Saw Mon', '孟加拉助苏蒙复位', 'evt.restoration', 1429, 1430, [(MRU if SW['D2'] == 'a' else None, 'party', 'start'), (BENGAL, 'party', '')],
   'After 24 years of exile at Gaur, Saw Mon (Narameikhla) regained the Arakanese throne with a Bengal army under Wali Khan and Sindhi Khan (1429–1430), ceding territory and accepting the sultan\'s overlordship (enwiki "Kingdom of Mrauk U").',
   '苏蒙（拉弥伽罗）流亡高尔24年后，借瓦利汗与信德汗所率孟加拉军复位（1429—1430年），割地并奉苏丹为宗主（英文维基“妙乌王国”）。')
EV['mru1437'] = ev('Min Khayi\'s conquest of Sandoway and Ramu', '明凯取山多威与拉穆', 'evt.invasion', 1437, 1437, [(MRU, 'party', 'start' if SW['D2'] == 'b' else '')],
   'Min Khayi annexed Sandoway and Ramu (1437), extending Arakan along the coast; the enwiki infobox ends Bengal\'s overlordship here (enwiki "Kingdom of Mrauk U").',
   '明凯并山多威与拉穆（1437年），沿海扩张；英文维基信息框以此为孟加拉宗主权之终（英文维基“妙乌王国”）。')
EV['ctg1459'] = ev('Mrauk U conquest of Chittagong', '妙乌取吉大港', 'evt.invasion', 1459, 1459, [(MRU, 'party', 'phase'), (BENGAL, 'affected', '')],
   'Ba Saw Phyu occupied Chittagong at the start of his reign (1459), the first Arakanese hold on the port (enwiki "Kingdom of Mrauk U", infobox).',
   '巴绍漂即位之初占吉大港（1459年），若开首次据有该港（英文维基“妙乌王国”信息框）。')
EV['ctg1666'] = ev('Mughal conquest of Chittagong', '莫卧儿取吉大港', 'evt.invasion', 1665, 1666, [(MUGHAL, 'party', ''), (MRU, 'affected', 'phase')],
   'Shaista Khan\'s army under Buzurg Umed Khan took Sandwip (November 1665) and Chittagong after a three-day siege (27 January 1666); Arakan never regained the land beyond the Naf (enwiki "Kingdom of Mrauk U").',
   '沙伊斯塔汗遣布祖格·乌米德汗取桑德威普（1665年11月），围吉大港三日而取之（1666年1月27日）；若开再未收复纳夫河以外之地（英文维基“妙乌王国”）。')
EV['mru1785'] = ev('Konbaung conquest of Arakan', '贡榜征服若开', 'evt.invasion', 1784, 1785, [(KON, 'party', ''), (MRU, 'affected', 'end')],
   'Bodawpaya\'s army invaded Arakan in late 1784 and took Mrauk U (2 January 1785); the Mahamuni image was carried to Amarapura (enwiki "Konbaung conquest of Arakan"; Britannica).',
   '孟云军于1784年末侵若开，取妙乌（1785年1月2日）；摩诃牟尼佛像被移至阿摩罗补罗（英文维基；大英百科）。', src='enwiki;britannica_mrohaung')
EV['ming1385'] = ev('Ming–Möng Mao war', '明麓战争', 'evt.war', 1385, 1389, [(MMAO, 'party', ''), (MING, 'party', '')],
   'Si Lunfa attacked Jingdong (1385) and Ming outposts; Mu Ying defeated his army and elephants at Dingbian (1388) and Si Lunfa submitted with an indemnity (1389) (Ming shi ch. 314; enwiki "Möng Mao").',
   '思伦发寇景东（1385年）及明之边寨；沐英于定边败其兵象（1388年），思伦发谢罪输赋（1389年）（《明史》卷314；英文维基“麓川”）。', src='enwiki;mingshi314_ws')
EV['dgm1397'] = ev('Dao Ganmeng rebellion', '刀干孟之乱', 'evt.revolt', 1397, 1398, [(MMAO, 'affected', ''), (MING, 'party', '')],
   'Dao Ganmeng led the court faction opposed to Buddhism and Chinese newcomers and drove Si Lunfa out (1397); a Ming army under Mu Chun and He Fu captured Dao Ganmeng and restored Si Lunfa (1398) (Ming shi ch. 314).',
   '刀干孟率反对佛教与汉人之朝臣逐思伦发（1397年）；沐春、何福所率明军擒刀干孟，送思伦发复位（1398年）（《明史》卷314）。', src='enwiki;mingshi314_ws')
EV['luchuan'] = ev('Luchuan–Pingmian campaigns', '麓川之役', 'evt.war', 1436, 1449, [(MMAO, 'affected', 'end'), (MING, 'party', ''), (AVA, 'party', ''), (HSW, 'party', 'phase'), (MYANG if SW['D4'] == 'a' else None, 'party', 'start')],
   'The Ming sent four campaigns against Si Renfa and his son Si Jifa (1438, 1441, 1443, 1449); the capital fell in 1442 and again in 1444, when the core became Möng Wan; the last campaign crossed the Irrawaddy into Möng Yang and ended with a boundary stone (1449) (enwiki "Luchuan–Pingmian campaigns"; Ming shi ch. 314–315).',
   '明四征思任发及其子思机发（1438、1441、1443、1449年）；都城1442年陷，1444年再陷，其核心改为陇川；末次越伊洛瓦底江入孟养，立界碑而还（1449年）（英文维基；《明史》卷314—315）。', src='enwiki;mingshi314_ws;mingshi315_ws')
EV['hsw1404'] = ev('Ming Mubang pacification commission', '明设木邦宣慰司', 'evt.treaty', 1404, 1404, [(HSW, 'party', ''), (MING, 'party', '')],
   'After Han Difa\'s tribute, the Ming made Mubang a military and civil pacification commission with him as commissioner (Yongle 2, 1404) (Ming shi ch. 315).',
   '罕的法入贡后，明改木邦为军民宣慰使司，以之为使（永乐二年，1404年）（《明史》卷315）。', src='mingshi315_ws')
if SW['D3'] == 'b':
    EV['hsw1606'] = ev('Burmese conquest of Mubang', '缅破木邦', 'evt.siege', 1606, 1606, [(HSW, 'affected', 'end'), (RTOU or TOU, 'party', '')],
       'Burma besieged Mubang with a great army, took the city and carried off Han Ji; Si Li of Mengmi was installed, and "Mubang then perished" (Wanli 34, 1606) (Ming shi ch. 315).',
       '缅以三十万众围木邦，城陷，罕𧛾被掳；缅伪立孟密思礼领其众，“木邦遂亡”（万历三十四年，1606年）（《明史》卷315）。', src='mingshi315_ws')
EV['rhan1740'] = ev('Pegu revolt of 1740', '1740年勃固起事', 'evt.revolt', 1740, 1740, [(RHAN, 'party', 'start'), (RTOU or TOU, 'affected', '')],
   'The Pegu court killed the governor appointed by Ava (29 November 1740) and elected Smim Htaw Buddhaketi king (8 December); the Mon, the delta Burmans and the Karens rallied to the new kingdom (enwiki "Restored Hanthawaddy Kingdom").',
   '勃固朝臣杀阿瓦所派总督（1740年11月29日），推斯敏陶·佛陀吉提为王（12月8日）；孟人、三角洲缅人与克伦人归附新王国（英文维基“复兴勃固王朝”）。')
EV['ava1752'] = ev('Hanthawaddy capture of Ava', '勃固取阿瓦', 'evt.invasion', 1751, 1752, [(RHAN, 'party', ''), (RTOU or TOU, 'affected', 'end')],
   'Binnya Dala\'s army invaded Upper Burma (November 1751) and took Ava (23 March 1752), deporting Mahadhammaraza Dipadi and his court to Pegu (enwiki; Britannica "Alaungpaya").',
   '宾尼亚·达拉军侵上缅甸（1751年11月），取阿瓦（1752年3月23日），掳摩诃达摩罗阇帝帕帝及其朝廷至勃固（英文维基；大英百科“雍笈牙”）。', src='enwiki;britannica_alaungpaya')
EV['konhan'] = ev('Konbaung–Hanthawaddy War', '贡榜—勃固战争', 'evt.war', 1752, 1757, [(KON, 'party', 'start'), (RHAN, 'affected', 'end')],
   'Alaungpaya rose at Moksobo (29 February 1752), took Ava (1753), beat back the Hanthawaddy invasion (1754), took the delta (1755), Syriam (July 1756) and Pegu (6 May 1757) (enwiki "Konbaung–Hanthawaddy War"; Britannica).',
   '雍笈牙起兵于莫克索波（1752年2月29日），取阿瓦（1753年），击退勃固入侵（1754年），取三角洲（1755年）、沙廉（1756年7月）与勃固（1757年5月6日）（英文维基；大英百科）。', src='enwiki;britannica_alaungpaya')
EV['ayu1767'] = ev('Burmese–Siamese War (1765–1767)', '缅暹战争（1765—1767年）', 'evt.war', 1765, 1767, [(KON, 'party', ''), (AYU, 'affected', '')],
   'Hsinbyushin\'s armies besieged and destroyed Ayutthaya (7 April 1767), ending the Siamese kingdom (enwiki "Burmese–Siamese War (1765–1767)").',
   '辛标信之军围攻并毁阿瑜陀耶（1767年4月7日），暹罗王国亡（英文维基）。')
EV['qing1765'] = ev('Sino-Burmese War (1765–1769)', '清缅战争', 'evt.war', 1765, 1769, [(KON, 'party', ''), (QING, 'party', '')],
   'Burma repelled four Qing invasions through the Shan states, the third under Ming Rui (1767–1768) ending in disaster; the Treaty of Kaungton (1769) left the border unchanged (enwiki "Sino-Burmese War").',
   '缅甸击退清军经诸掸邦之四次入侵，明瑞所率第三次（1767—1768年）惨败；《老官屯和约》（1769年）维持旧界（英文维基“清缅战争”）。')
EV['assam1817'] = ev('Burmese invasions of Assam and Manipur', '缅甸侵阿萨姆与曼尼普尔', 'evt.invasion', 1817, 1826, [(KON, 'party', ''), (AHOM, 'affected', ''), (MANIPUR, 'affected', 'end')],
   'Konbaung armies invaded Assam (1817, 1819, 1821) and conquered Manipur (1819), bringing Burma into conflict with British Bengal; both were lost at Yandabo (1826) (enwiki "Burmese invasions of Assam", "Chahi Taret Khuntakpa").',
   '贡榜军侵阿萨姆（1817、1819、1821年），征服曼尼普尔（1819年），遂与英属孟加拉冲突；二地于杨达波（1826年）尽失（英文维基）。')
EV['ang1'] = ev('First Anglo-Burmese War', '第一次英缅战争', 'evt.war', 1824, 1826, [(KON, 'party', ''), (UK, 'party', '')],
   'The war with British India ended with the Treaty of Yandabo (24 February 1826): Burma ceded Arakan and Tenasserim, gave up Assam and Manipur and paid an indemnity (enwiki "First Anglo-Burmese War").',
   '与英属印度之战以《杨达波条约》（1826年2月24日）告终：缅甸割若开与丹那沙林，放弃阿萨姆与曼尼普尔，并付赔款（英文维基）。')
EV['ang2'] = ev('Second Anglo-Burmese War', '第二次英缅战争', 'evt.war', 1852, 1853, [(KON, 'party', 'phase'), (UK, 'party', '')],
   'Britain annexed Lower Burma (Pegu province) after a short war (1852); Mindon deposed Pagan Min and sued for peace (1853) (enwiki "Second Anglo-Burmese War").',
   '英国经短期战争吞并下缅甸（勃固省）（1852年）；敏东废蒲甘王并求和（1853年）（英文维基）。')
EV['council1871'] = ev('Fifth Buddhist Council', '第五次佛教结集', 'evt.religious', 1871, 1871, [(KON, 'party', '')],
   'Mindon convened the Fifth Buddhist Council at Mandalay (1871), which had the Tipitaka carved on 729 marble slabs at the Kuthodaw Pagoda (enwiki "Fifth Buddhist council").',
   '敏东于曼德勒召开第五次佛教结集（1871年），将三藏刻于固都陶佛塔之729块石碑（英文维基）。')
EV['ang3'] = ev('Third Anglo-Burmese War', '第三次英缅战争', 'evt.annexation', 1885, 1885, [(KON, 'affected', 'end'), (UK, 'party', '')],
   'A British force took Mandalay in a fortnight and deposed and exiled Thibaw (29 November 1885); Upper Burma was annexed on 1 January 1886 (enwiki "Third Anglo-Burmese War"; Britannica).',
   '英军两周内取曼德勒，废锡袍并流放之（1885年11月29日）；1886年1月1日并上缅甸（英文维基；大英百科）。', src='enwiki;britannica_alaungpaya')

# ------------------------------------------------------------------ 11. relations
def rel(a, b, t, **kw):
    if a and b:
        d.add_relation(a, b, t, **kw)
rel(RHAN, HAN, 'restoration_of', certainty='certain', source=W, note_en='Claimed the old Hanthawaddy (and Bayinnaung\'s Pegu); a new polity 188 years later under another house (S128, §3.3)', note_zh='自称承旧勃固（及莽应龙之勃固）；188年后另一王室所建，为新政权（S128，§3.3）')
rel(RHAN, KON, 'succeeded_by', certainty='certain', source=W, note_en='Alaungpaya took Pegu (1757)', note_zh='雍笈牙取勃固（1757年）')
rel(RTOU or TOU, KON, 'succeeded_by', certainty='certain', source=W, note_en='Alaungpaya rose against the Mon conquerors of Ava (1752)', note_zh='雍笈牙起兵反抗取阿瓦之孟人（1752年）')
rel(HAN, SUKH, 'vassal_of', start=1287, end=1330, certainty='disputed', source='enwiki;britannica_wareru', note_en='Nominal vassal (1287–1298, 1307–1317, 1330): homage without control of succession or war (I5 holds)', note_zh='名义藩属（1287—1298、1307—1317、1330年）：称臣而不控其继承与征战（合于I5）')
rel(MRU, BENGAL, 'vassal_of', start=MRU_START, end=1437 if SW['D2'] == 'a' else 1531, certainty='disputed', source=W, note_en='Tributary of the Bengal sultans after Saw Mon\'s restoration (1429–1437 in the enwiki infobox; "until 1531" in its text)', note_zh='苏蒙复位后为孟加拉苏丹之朝贡国（英文维基信息框作1429—1437年；正文作“至1531年”）')
rel(PRO, AVA, 'vassal_of', start=1532, end=1542, certainty='probable', source=W, note_en='Narapati a nominal vassal of the Shan-held Ava', note_zh='那罗波帝为掸人所据阿瓦之名义藩属')
rel(MMAO, MYANG, 'succeeded_by', certainty='probable', source='enwiki;mingshi315_ws', note_en='The Si house withdrew to Möng Yang after the fall of the capital (1444), where Si Renfa\'s sons held out', note_zh='都城陷落（1444年）后思氏退据孟养，思任发诸子据之')
rel(MMAO, MING, 'vassal_of', start=1382, end=1436, certainty='disputed', source='mingshi314_ws', note_en='Ming pacification commission with tribute and investiture (I5 holds: it fought the Ming in 1385–1388 and from 1436)', note_zh='明之宣慰使司，朝贡受封（合于I5：1385—1388年及1436年起与明交战）')
rel(HSW, MING, 'vassal_of', start=1404, end=HSW_END if SW['D3'] == 'b' else 1557, certainty='probable', source='mingshi315_ws', note_en='Ming pacification commission with tribute and investiture of the house\'s own heirs (I5 holds)', note_zh='明之宣慰使司，朝贡并册封本家族之继承人（合于I5）')
rel(KON, UK, 'merged_into', start=1885, certainty='certain', source='enwiki;britannica_alaungpaya', note_en='Annexed to British India (1 January 1886)', note_zh='并入英属印度（1886年1月1日）')
rel(MYANG, TOU, 'succeeded_by', start=1557, certainty='probable', source=W, note_en='Bayinnaung\'s conquest (1557); its saophas then served the Toungoo kings', note_zh='莽应龙征服（1557年）；其土司其后服属东吁诸王')

# ------------------------------------------------------------------ 12. exclusions (S128 screen: records of B6)
def X(**kw):
    return d.add_exclusion(region_id=SEA, **kw)
X(name_en='Möng Kawng (Mogaung)', name_zh='孟拱', start=1300, end=1557, start_precision='century', outcome='i4', related_polity_id=MYANG, source=W,
  reason_en='Tested singly under R3 b: its saopha line rests on a chronicle that runs back to 58 BCE; before Bayinnaung\'s conquest (11 March 1557) no contemporary record shows it acting on its own rather than under Möng Mao, Möng Yang or the Ming occupations of 1479–1483 and 1495 (S128 C062, split in S134)',
  reason_zh='按R3 b逐一检验：其土司世系出自上溯至前58年之编年史；莽应龙征服（1557年3月11日）前无同时代记载显示其自主行事，而非受麓川、孟养或明1479—1483、1495年之占领（S128 C062，S134拆分）')
X(name_en='Kale', name_zh='葛礼', start=1300, end=1557, start_precision='century', outcome='i5_v1', related_polity_id=AVA, source=W,
  reason_en='Tested singly under R3 b: the Chindwin Shan state whose lords Ava appointed from its princes (Kale Kye-Taung Nyo, 1425) and which Möng Mao and Möng Yang fought over; an appointed office fails I5 V1 (S128 C062, split in S134)',
  reason_zh='按R3 b逐一检验：亲敦江之掸邦，阿瓦以王子为其主（葛礼觉当纽，1425年），麓川与孟养争之；委任之职不合I5 V1（S128 C062，S134拆分）')
X(name_en='Hsipaw (Onbaung)', name_zh='昔卜（翁邦）', start=1300, end=1557, start_precision='century', outcome='i4', related_polity_id=AVA, source=W,
  reason_en='Tested singly under R3 b: known before 1557 from a Pagan-era inscription of an attack, a war with Ava (1415) and its saopha Hkonmaing, who became king of Ava (1542); no record of its own rulers and acts as a state before Bayinnaung\'s conquest (25 January 1557) (S128 C062, split in S134)',
  reason_zh='按R3 b逐一检验：1557年前仅见于蒲甘时期碑铭所记来犯、与阿瓦之战（1415年）及其土司孔迈之为阿瓦王（1542年）；莽应龙征服（1557年1月25日）前无其君主与国事之记载（S128 C062，S134拆分）')
X(name_en='Yawnghwe', name_zh='良瑞', start=1359, end=1557, outcome='i4', related_polity_id=AVA, source=W,
  reason_en='Tested singly under R3 b: founded according to tradition in 1359 by two brothers from Tavoy; the saopha list before 1557 is traditional, and no contemporary record shows it independent of Ava and the Shan confederation (S128 C062, split in S134)',
  reason_zh='按R3 b逐一检验：据传1359年由土瓦二兄弟所建；1557年前之土司名录出于传说，无同时代记载显示其独立于阿瓦与掸邦联盟（S128 C062，S134拆分）')
X(name_en='Mong Nai', name_zh='孟乃', start=1300, end=1557, start_precision='century', outcome='i4', related_polity_id=AVA, source=W,
  reason_en='Tested singly under R3 b: a member of the Shan confederation in the Burmese chronicle (1543); no record of its rulers or independent acts before Bayinnaung\'s conquest (S128 C062, split in S134)',
  reason_zh='按R3 b逐一检验：缅甸编年史中为掸邦联盟成员（1543年）；莽应龙征服前无其君主或自主行事之记载（S128 C062，S134拆分）')
X(name_en='Shan States (collective)', name_zh='掸邦（总称）', start=1294, end=1563, outcome='non_polity', source='enwiki;cliopatria',
  reason_en='A collective designation of colonial origin for the Shan principalities, which Cliopatria draws as one entity (1294–1563); the confederation of 1527–1555 was an alliance of saophas without standing common institutions (I5 v1.12). Crosswalk `part` for Möng Mao, Hsenwi and Möng Yang (S128 C065, recorded in S134)',
  reason_zh='殖民时期对诸掸邦之总称，Cliopatria画作一实体（1294—1563年）；1527—1555年之联盟为诸土司之同盟，无常设共同机构（I5 v1.12）。麓川、木邦、孟养之对照为part（S128 C065，S134记录）')
X(name_en='Karenni States (Kyebogyi, Bawlake, Nammekon, Naungpale)', name_zh='克耶诸邦（基博基、包拉克、南梅孔、瑙巴莱）', start=1875, end=1892, outcome='i2_t1', related_polity_id=UK, source=W,
  reason_en='Four Red Karen principalities recognised as independent "under British protection" by the Anglo-Burmese agreement of 21 June 1875; tributary to British Burma from 1892: their protected status fails I2 T1 (S128 C111, tested in S134)',
  reason_zh='四个红克伦土邦依1875年6月21日英缅协定被承认为“受英国保护”之独立邦；1892年起为英属缅甸之朝贡邦：受保护之地位不合I2 T1（S128 C111，S134检验）')
if SW['D5'] == 'a':
    X(name_en='Kantarawaddy', name_zh='坎塔拉瓦底', start=1875, end=1892, outcome='i4', source=W,
      reason_en='S134 D5 a: the largest Karenni state, "independent without official protection" from 1875 to 1892; but there is no account of its rulers, government or acts before the 1870s ("no historical data on the Karenni States before the 19th century", enwiki), and its 17 years rest on a single agreement between Britain and Mindon (S128 C111)',
      reason_zh='S134 D5 a：最大之克耶邦，1875—1892年“独立而无正式保护”；然1870年代以前无其君主、政府或行事之记载（英文维基：“19世纪以前克耶诸邦无史料”），其17年仅凭英国与敏东之一纸协定（S128 C111）')
else:
    X(name_en='Kantarawaddy', name_zh='坎塔拉瓦底', start=1875, end=1892, outcome='defer', source=W,
      reason_en='S134 D5 b: the largest Karenni state, independent without British protection 1875–1892; deferred to the region close, when Karenni sources can be read (S128 C111)',
      reason_zh='S134 D5 b：最大之克耶邦，1875—1892年独立而无英国保护；待读到克耶史料，留待区域收尾（S128 C111）')
X(name_en='Kengtung', name_zh='景栋', start=1243, end=1557, start_precision='circa', outcome='defer', related_polity_id=LANNA, source=W,
  reason_en='The Tai Khün state founded by delegates of Mangrai of Lan Na (c. 1243); a Ming native office from 1405 and often a dependant of Lan Na or Burma: its standing depends on Lan Na\'s hold, so it is decided with Lan Na in B7 (S128 C063)',
  reason_zh='兰纳孟莱之代理人所建之傣痕国（约1243年）；1405年起为明之土司，常为兰纳或缅甸之属：其地位取决于兰纳之控制，故于B7与兰纳一并决定（S128 C063）')

# ------------------------------------------------------------------ 13. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 14. Cliopatria crosswalk (§2a)
XW = [(HAN, 'Hanthawaddy Kingdom', 'same', 'Q1572529', 'Snapshots 1294–1546; the 1550–1552 restoration is not drawn', '快照为1294—1546年；1550—1552年之复国未画'),
      (AVA, 'Ava Kingdom', 'same', 'Q2500952', 'Snapshots 1375–1528; Ava under the Shan kings (1529–1555) is drawn inside Cliopatria\'s "Shan States"', '快照为1375—1528年；掸王时期之阿瓦（1529—1555年）画入Cliopatria之“掸邦”'),
      (MRU, 'Kingdom of Mrauk U', 'same', 'Q10791211', 'Snapshots 1429–1787', '快照为1429—1787年'),
      (PRO, 'Prome Kingdom', 'same', 'Q13576027', 'Snapshots 1482–1546', '快照为1482—1546年'),
      (KON, 'Konbaung Dynasty', 'same', 'Q1062422', 'Snapshots 1741–1819 (from Alaungpaya\'s home district); 1820–1884 drawn as "Burma", an entity shared with the modern state (B11)', '快照为1741—1819年（自雍笈牙之故乡起）；1820—1884年画作“缅甸”，与现代国家共用一实体（B11）')]
if RTOU:
    XW += [(TOU, 'First Toungoo Empire', 'part', 'Q23039102', 'Cliopatria\'s entity runs 1502–1756 and covers both Toungoo periods; this polity is its part to 1599', 'Cliopatria之实体为1502—1756年，涵盖东吁两期；本政权为其至1599年之部分'),
           (RTOU, 'First Toungoo Empire', 'part', 'Q23039102', 'Cliopatria\'s entity runs 1502–1756 and covers both Toungoo periods; this polity is its part from 1599', 'Cliopatria之实体为1502—1756年，涵盖东吁两期；本政权为其1599年后之部分')]
else:
    XW += [(TOU, 'First Toungoo Empire', 'same', 'Q23039102', 'Snapshots 1502–1756 (Cliopatria\'s name for the whole dynasty)', '快照为1502—1756年（Cliopatria以此名称指整个王朝）')]
XW += [(p, 'Shan States', 'part', 'Q4765854', 'Cliopatria draws the Shan principalities as one entity (1294–1563)', 'Cliopatria将诸掸邦画作一实体（1294—1563年）') for p in (MMAO, HSW, MYANG)]
for pid, name, rel_, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel_, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 15. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state),
#     #18 Benin 1440–1600 (a regional power), #4 Joseon 1392–1592; Pagan (S131) and Ayutthaya-era peers for the region.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Irrigation, brick temples and bronze casting: the ordinary technology of the Burmese kingdoms.', '灌溉、砖构佛塔与铸铜：缅甸诸王国之通行技术。')
TECHG = g('B', 'Portuguese and later Indian gunners and firearms, cast cannon and fortification.', '葡萄牙及后之印度炮手与火器，铸炮与筑城。')
SOC = g('C', 'Monastic schooling and royal merit-making; no state relief beyond the ordinary.', '寺院教育与王室功德；国家赈济未逾常例。')
TECHS = g('C', 'Wet-rice irrigation and iron working: the ordinary technology of the uplands.', '水稻灌溉与冶铁：山地之通行技术。')
SOCS = g('C', L + 'customary obligations under the saopha.', LZ + '召法之下之习惯义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def SS(econ, mil, cult, gov):
    return CC(econ, mil, cult, gov, tech=TECHS, soc=SOCS)
RAT = {}
RAT[HAN] = {1287: CC(g('C', 'Martaban\'s port trade, little recorded.', '莫塔马之港口贸易，记载甚少。'), g('C', 'Repelled the Myinsaing brothers (1287, 1294).', '击退敏象三兄弟（1287、1294年）。'),
                     g('B', 'Wareru\'s dhammathat, the earliest surviving Burmese law book.', '伐丽流法典，缅甸现存最早之法典。'), g('C', 'A loose federation of three regions.', '三区结合松散。')),
            1330: CC(g('C', 'Delta and coastal trade.', '三角洲与沿海贸易。'), g('C', 'Lost Tenasserim; Martaban revolted (1363).', '失丹那沙林；莫塔马叛离（1363年）。'),
                     g('C', L + 'little beyond temple building.', LZ + '除建寺外记载甚少。'), g('C', 'Weak control of the regions; capital moved to Pegu.', '对各区控制薄弱；迁都勃固。')),
            1384: CC(g('B', 'Pegu\'s ports and Indian Ocean trade.', '勃固诸港与印度洋贸易。'), g('B', 'Held off Ava for forty years; Arakan a tributary.', '与阿瓦相持四十年；若开为其朝贡国。'),
                     g('B', 'The Razadarit epic and Mon court culture.', '罗娑陀利史诗与孟族宫廷文化。'), g('B', 'Razadarit united the three Mon regions.', '罗娑陀利统一孟人三区。')),
            1424: CC(g('B', 'Prosperous foreign commerce after the war.', '战后对外贸易繁荣。'), g('C', 'Peace with Ava; no great wars.', '与阿瓦和平；无大战。'),
                     g('B', 'Shin Sawbu enlarged the Shwedagon.', '信修浮扩建瑞光大金塔。'), g('C', 'Succession crises 1446–1454.', '1446—1454年继承危机。')),
            1471: CC(g('B', 'The richest post-Pagan kingdom; gold, silk and spices.', '蒲甘之后最富之王国；黄金、丝绸与香料。'), g('C', 'Fell to a much smaller Toungoo.', '亡于远小于己之东吁。'),
                     g('A', 'Dhammazedi\'s Kalyani reform reshaped the Sangha across Burma.', '达摩悉提之迦梨耶尼改革重塑全缅僧团。'), g('B', 'Able kings and a long stable reign.', '诸王贤能，长期安定。')),
            1550: CC(g('C', L + 'the city of Pegu alone.', LZ + '仅勃固一城。'), g('D', 'Crushed by Bayinnaung within two years.', '两年内为莽应龙所灭。'),
                     g('C', L + 'nothing recorded.', LZ + '无记载。'), g('D', 'A claimant\'s revolt without a realm.', '无疆域之起事政权。'))}
RAT[AVA] = {1365: CC(g('C', 'Kyaukse and Minbu irrigation restored.', '恢复皎施与敏巫之灌溉。'), g('B', 'Reunited Upper Burma; Swa Saw Ke\'s wars.', '统一上缅甸；斯瓦绍凯之征战。'),
                     g('B', 'Revival of Pagan traditions and Burmese letters.', '蒲甘传统与缅文之复兴。'), g('B', 'Kings ruling by decree with appointed governors.', '国王以诏令施治，委派总督。')),
            1385: CC(g('C', 'Strained by the long war.', '为长期战争所累。'), g('B', 'Fought Pegu to a standstill; invaded Arakan.', '与勃固相持；侵若开。'),
                     g('B', 'Chronicles and court poetry flourished.', '编年史与宫廷诗歌兴盛。'), g('C', 'Exhausted; vassals restless.', '国力疲敝；藩属不安。')),
            1426: CC(g('C', 'Irrigated core, little trade.', '灌溉核心区，贸易甚少。'), g('C', 'Endless revolts of Prome, Toungoo and the Shan.', '卑谬、东吁与掸人叛乱不断。'),
                     g('B', 'Golden age of Burmese poetry (Shin Maha Thilawuntha).', '缅甸诗歌之黄金时代（信摩诃悉罗温达）。'), g('C', 'Each new king faced rebellions.', '每位新王皆遇叛乱。')),
            1480: CC(g('C', 'Lost the southern lands.', '失南方土地。'), g('D', 'Lost Prome and Toungoo; sacked in 1525.', '失卑谬、东吁；1525年城破。'),
                     g('B', 'Shin Maha Rattathara and court literature.', '信摩诃拉塔达拉与宫廷文学。'), g('D', 'Rebellions close to the capital.', '叛乱逼近都城。')),
            1527: CC(g('C', 'Upper Burma under Shan lords.', '掸人领主治下之上缅甸。'), g('C', 'Took Prome (1532) but lost Pagan (1544).', '取卑谬（1532年）而失蒲甘（1544年）。'),
                     g('D', 'Thohanbwa killed monks and looted pagodas.', '思洪法杀僧、劫掠佛塔。'), g('D', 'Kings murdered and the confederation divided.', '诸王遇弑，联盟分裂。'))}
RAT[MRU] = {MRU_START: CC(g('C', 'Coastal rice and trade with Bengal.', '沿海稻米与对孟加拉贸易。'), g('C', 'Restored by a Bengal army; took Sandoway (1437).', '借孟加拉军复国；取山多威（1437年）。'),
                          g('B', 'Mrauk U founded with its temples.', '建妙乌及其寺庙。'), g('C', 'A Bengal tributary with Muslim titles.', '为孟加拉朝贡国，用穆斯林称号。')),
            1459: CC(g('B', 'Chittagong\'s port trade.', '吉大港之港口贸易。'), g('B', 'Took Chittagong.', '取吉大港。'),
                     g('B', 'Buddhist and Islamic court culture.', '佛教与伊斯兰兼容之宫廷文化。'), g('C', 'Parricide and weak kings after 1482.', '1482年弑父后诸君孱弱。')),
            1531: CC(g('B', 'Bay of Bengal trade with Portuguese partners.', '与葡萄牙人合作之孟加拉湾贸易。'), g('B', 'Repelled Toungoo twice; raided Bengal and Tripura.', '两次击退东吁；袭掠孟加拉与特里普拉。'),
                     g('B', 'Shitthaung and Dukkanthein temples.', '西塔翁寺与杜甘登寺。'), g('B', 'Strong kings and fortified capital.', '诸王强干，都城设防。'), tech=TECHG),
            1593: CC(g('B', 'Slave and rice trade; Dutch commerce.', '奴隶与稻米贸易；与荷兰通商。'), g('B', 'Sacked Pegu (1599); held the coast to Martaban.', '破勃固（1599年）；据沿岸至莫塔马。'),
                     g('B', 'Splendid court described by Manrique.', '曼里克所记之华丽宫廷。'), g('B', 'Royal power at its height.', '王权鼎盛。'), tech=TECHG),
            1638: CC(g('C', 'Chittagong ruined; famine of 1645.', '吉大港残破；1645年饥荒。'), g('C', 'Lost Chittagong to the Mughals (1666).', '失吉大港于莫卧儿（1666年）。'),
                     g('B', 'Alaol\'s Bengali poetry at court.', '阿劳尔之孟加拉语宫廷诗歌。'), g('C', 'A usurping governor; rebellions in Chittagong.', '篡位之总督；吉大港叛乱。')),
            1666: CC(g('C', 'Trade shifted to Bengal and Lower Burma.', '贸易转向孟加拉与下缅甸。'), g('D', 'Guards made and unmade kings.', '禁卫军废立君主。'),
                     g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Internal disorder; many short reigns (Britannica).', '内乱；短命君主甚多（大英百科）。')),
            1710: CC(g('C', 'Regional rice and coastal trade.', '地区稻米与沿海贸易。'), g('D', 'Conquered by Konbaung (1785).', '为贡榜所灭（1785年）。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Order restored, then usurpers.', '秩序恢复，后篡位者相继。'))}
RAT[PRO] = {1482: CC(g('C', 'River trade at Prome.', '卑谬之河运贸易。'), g('C', 'Held off Ava; joined the sack of Ava (1525).', '抵御阿瓦；参与破阿瓦（1525年）。'),
                     g('C', 'Patron of the poet monk Shin Maha Rattathara.', '庇护诗僧信摩诃拉塔达拉。'), g('C', 'A small kingdom of three districts.', '辖三区之小王国。')),
            1532: CC(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Taken by Toungoo after a siege.', '围城后为东吁所取。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'A nominal vassal confined to Prome.', '局促卑谬之名义藩属。'))}
TOU1 = {1510: CC(g('C', 'A small frontier economy.', '边境小国之经济。'), g('B', 'Expanded while Ava collapsed.', '乘阿瓦崩溃而扩张。'),
                 g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'A refuge state of strong rule.', '治理有方之避难之邦。')),
        1530: CC(g('B', 'Won the rich delta ports.', '取富庶之三角洲诸港。'), g('A', 'Conquered Hanthawaddy, Prome and Pagan.', '征服勃固、卑谬与蒲甘。'),
                 g('B', 'Crowned at Pagan; patron of both Mon and Burman.', '于蒲甘加冕；兼护孟、缅。'), g('B', 'Mon officials kept in their posts.', '孟族官员留任原职。'), tech=TECHG),
        1550: CC(g('B', 'Pegu the trade capital of the mainland.', '勃固为大陆之贸易中心。'), g('A', 'The largest empire in Southeast Asian history.', '东南亚史上最大之帝国。'),
                 g('B', 'Buddhist missions and standardised law.', '弘法与统一律法。'), g('B', 'Stitched kingdoms together under one king.', '以一王统合诸国。'), tech=TECHG),
        1581: CC(g('C', 'Lower Burma depopulated.', '下缅甸人口凋零。'), g('C', 'Lost Siam; failed invasions.', '失暹罗；入侵失败。'),
                 g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Viceroys rebelled; the empire fell apart.', '总督叛离；帝国瓦解。'), tech=TECHG)}
TOU2 = {1599: CC(g('C', 'Recovery of the Irrawaddy valley.', '伊洛瓦底江流域复苏。'), g('B', 'Retook Syriam (1613), the Shan states and Lan Na.', '复取沙廉（1613年）、诸掸邦与兰纳。'),
                 g('C', 'Royal patronage resumed.', '王室恢复护持。'), g('B', 'A smaller, more manageable kingdom.', '更小而易治之王国。')),
        1629: CC(g('B', 'Prosperous trade and revenue.', '贸易与岁入繁荣。'), g('C', 'Defensive; no great conquests.', '取守势；无大征服。'),
                 g('B', 'Legal and religious works of the court.', '宫廷之法律与宗教著述。'), g('A', 'Thalun\'s census and appointed governorships.', '他隆之户口清查与委任总督制。')),
        1661: CC(g('B', 'Steady trade with Dutch and Indian merchants.', '与荷兰、印度商人稳定贸易。'), g('C', 'Handed the Yongli Emperor to the Qing.', '交出永历帝于清。'),
                 g('B', 'Buddhist scholarship at Ava.', '阿瓦之佛学。'), g('B', 'A long peaceful reign.', '长期太平之治。')),
        1698: CC(g('B', 'Commerce continued at Ava and Syriam.', '阿瓦与沙廉之商业延续。'), g('C', 'Manipuri raids from 1724.', '1724年起曼尼普尔侵扰。'),
                 g('B', 'Court literature and chronicles (U Kala).', '宫廷文学与编年史（吴格拉）。'), g('C', 'Palace rule and factions.', '深宫之治与党争。')),
        1733: CC(g('C', 'Trade disrupted by raids and revolt.', '贸易为侵扰与叛乱所阻。'), g('D', 'Raids to Sagaing; fell to Pegu.', '侵至实皆；亡于勃固。'),
                 g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Lost Lower Burma to the Mon.', '失下缅甸于孟人。'))}
if RTOU:
    RAT[TOU] = TOU1; RAT[RTOU] = TOU2
else:
    RAT[TOU] = {**TOU1, **TOU2}
RAT[KON] = {1752: CC(g('C', 'Upper Burma\'s farms recovering.', '上缅甸农业恢复。'), g('A', 'Reunified Burma; took Pegu (1757).', '统一缅甸；取勃固（1757年）。'),
                     g('C', 'Royal patronage resumed.', '王室恢复护持。'), g('B', 'Alaungpaya\'s energetic rule.', '雍笈牙之锐意治理。'), tech=TECHG),
            1763: CC(g('C', 'Wartime levies.', '战时征发。'), g('A', 'Destroyed Ayutthaya; repelled four Qing invasions.', '灭阿瑜陀耶；击退清军四次入侵。'),
                     g('B', 'Siamese artists and literature brought to Ava.', '暹罗艺匠与文学引入阿瓦。'), g('B', 'Strong central control.', '中央控制强大。'), tech=TECHG),
            1782: CC(g('B', 'Revenue inquests; trade with India and China.', '赋税清查；与印度、中国贸易。'), g('B', 'Took Arakan; failed in Siam.', '取若开；侵暹失败。'),
                     g('B', 'Mingun pagoda; monastic reform.', '敏贡佛塔；僧团改革。'), g('B', 'Bodawpaya\'s administrative control.', '孟云之行政控制。'), tech=TECHG),
            1819: CC(g('C', 'War costs and the Yandabo indemnity.', '战争开支与杨达波赔款。'), g('C', 'Won Assam and Manipur, lost them to Britain.', '得阿萨姆、曼尼普尔，复失于英国。'),
                     g('B', 'The Glass Palace Chronicle (1829–1832).', '《琉璃宫史》（1829—1832年）。'), g('C', 'Coups and lost provinces.', '政变与失地。'), tech=TECHG),
            1853: CC(g('B', 'Mindon\'s coinage, factories and steamers.', '敏东之铸币、工厂与轮船。'), g('D', 'Annexed in a two-week war (1885).', '于两周战争中被吞并（1885年）。'),
                     g('A', 'The Fifth Buddhist Council and the marble Tipitaka.', '第五次佛教结集与石刻三藏。'), g('B', 'Salaries and the thathameda tax.', '官员薪俸与家户税。'),
                     tech=g('B', 'Factories, telegraph and steamships under Mindon.', '敏东时之工厂、电报与轮船。'))}
RAT[MMAO] = {1335: SS(g('C', 'Wet-rice valleys and caravan trade with Yunnan.', '水稻河谷与对云南之马帮贸易。'), g('B', 'Beat four Yuan expeditions; sacked Sagaing and Pinya.', '败元军四次征讨；破实皆、彬牙。'),
                      g('C', L + 'Tai chronicles and the phi cult.', LZ + '傣族编年史与鬼神崇拜。'), g('C', 'A network of chieftaincies under the saopha.', '召法之下之首领网络。')),
             1382: SS(g('C', 'Trade with the Ming garrisons.', '与明戍军之贸易。'), g('B', 'Fought the Ming (1385–1388) and Ava (1393).', '与明（1385—1388年）及阿瓦（1393年）交战。'),
                      g('C', 'Buddhism and gunpowder brought to court.', '佛教与火药传入宫廷。'), g('C', 'Ranked officials; a coup in 1397.', '分等官员；1397年政变。')),
             1413: SS(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'Defeated the first Ming campaign (1438).', '败明第一次征讨（1438年）。'),
                      g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Appointed chiefs over conquered lands.', '于所征服之地委任首领。'))}
RAT[HSW] = {1402: SS(g('C', 'Upland rice and the caravan route to Yunnan.', '山地稻米与通云南之商道。'), g('C', 'Raided Ava (1413).', '攻阿瓦（1413年）。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A saopha with Ming investiture.', '受明册封之召法。')),
            1444: SS(g('C', 'Jade and silver trade (Mengmi\'s mines).', '玉石与银之贸易（孟密之矿）。'), g('C', 'Long feud with Mengmi.', '与孟密长期相争。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Lost Mengmi to a Ming partition (1484).', '明析出孟密（1484年）。')),
            1527: SS(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Joined the Shan wars against Toungoo.', '参与掸人抗东吁之战。'),
                     g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'A member of the Shan confederation.', '掸邦联盟成员。'))}
if SW['D3'] == 'b':
    RAT[HSW][1557] = SS(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('D', 'Overrun by Burma (1606).', '为缅所破（1606年）。'),
                        g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Between Burmese and Ming overlords.', '处缅、明两宗主之间。'))
RAT[MYANG] = {MY_START: SS(g('C', 'Amber and jade of the upper Irrawaddy.', '伊洛瓦底江上游之琥珀与玉石。'), g('C', 'Raids on Ava, Kale and Mengmi.', '侵扰阿瓦、葛礼与孟密。'),
                           g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'The Si house holding the land against the Ming award.', '思氏据地，不从明之裁定。')),
              1519: SS(g('C', L + 'little recorded.', LZ + '记载甚少。'), g('B', 'Led the Shan conquest of Ava (1527).', '领掸人征服阿瓦（1527年）。'),
                       g('C', L + 'little recorded.', LZ + '记载甚少。'), g('C', 'Sawlon murdered; the confederation bickered.', '思伦遇弑；联盟内讧。'))}
RAT[RHAN] = {1740: CC(g('C', 'Delta rice and Syriam\'s French trade.', '三角洲稻米与沙廉之法国贸易。'), g('B', 'Conquered Lower Burma to Prome.', '征服下缅甸至卑谬。'),
                      g('C', 'Revival of Mon court culture.', '孟族宫廷文化复兴。'), g('C', 'A king elected by the court.', '朝臣推立之王。')),
             1747: CC(g('C', 'War economy.', '战时经济。'), g('B', 'Took Ava (1752) before its defeat.', '取阿瓦（1752年）后败亡。'),
                      g('C', L + 'little new.', LZ + '少有新作。'), g('D', 'Executed captives and persecuted Burmans.', '处死俘虏，迫害缅人。'),
                      soc=g('D', 'Forced earrings and haircuts on the south\'s Burmans.', '强令南方缅人戴耳环、剪孟式发。'))}

RSRC = {HAN: 'enwiki;britannica_wareru', AVA: 'enwiki', MRU: 'enwiki;britannica_mrohaung', PRO: 'enwiki', TOU: 'enwiki;britannica_toungoo', KON: 'enwiki;britannica_alaungpaya',
        MMAO: 'enwiki;mingshi314_ws', HSW: 'enwiki;mingshi315_ws', MYANG: 'enwiki;mingshi315_ws', RHAN: 'enwiki;britannica_alaungpaya'}
if RTOU: RSRC[RTOU] = 'enwiki;britannica_nanda_bayin'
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
print('S134: switches', SW, 'new', NEW, 'phases', PH)
