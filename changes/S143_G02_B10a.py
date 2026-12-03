"""S143 — S3-G02-B10a: the Malay peninsula sultanates, 1516–1914 (Patani, Negeri Sembilan; adds Perak, Selangor, Terengganu,
Kelantan, the Bendahara kingdom of Pahang, Singora and the Temenggong's Johor).
PROPOSED 2026-11-13. Report notes/sessions/2026-11-13-S143-G02-B10a.md. Template: changes/S142_G02_B9.py.

B10 was over the W6 limit (about 50 estimated phases after re-phasing, about 205 ruler rows); Xuhui chose the split by era
(2026-11-13): B10a here (about 29 phases, about 95 ruler rows), B10b the maritime states since 1898.

Records: Kedah restored under Siam 1842–1909 i5_v3 (S128 carried); Setul i5_v1 (C107); Riau-Lingga i2_t1 (C109).

Switches (recommendation first; see the report):
  D1 Perak 1620–1653:   'a' a dependency gap (Aceh carried off the court in 1620, chose Perak's rulers and conducted its
                            relations, ordering its VOC contract of 1650; I5 V3, as Goryeo) | 'b' no gap, the Acehnese
                            ascendancy a phase.
  D2 Singora's start:   'a' 1642, Sulaiman's declaration of independence from Ayutthaya | 'b' c. 1605, Dato Mogol's port
                            under Siamese suzerainty (the screening's date).
  D3 Kelantan's end:    'a' 1902, the Siamese–Kelantan treaty with an adviser whose advice the raja had to follow (R7) |
                            'b' 1909, the Anglo-Siamese transfer.
  D4 Kelantan's start:  'a' c. 1764, Long Yunus, with a gap 1795–1800 (Terengganu installed its own prince) | 'b' 1800,
                            Sultan Muhammad I (before 1800 a client of Terengganu).
  D5 Pahang's start:    'a' c. 1770, the self-rule of the Raja Bendahara Tun Abdul Majid | 'b' 1853, Tun Ali's renunciation
                            of the sultan of Johor-Riau.
  D6 Temenggong's Johor:'a' added, 1855–1885 (the treaty of 1855 to the British treaty of 1885, T1) | 'b' recorded i2_t3.

Run from the repo root:  python changes/S143_G02_B10a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

KEYS = ('D1', 'D2', 'D3', 'D4', 'D5', 'D6')
SW = {k: os.environ.get(f'S143_{k}', 'a') for k in KEYS}
assert all(v in 'ab' for v in SW.values()), SW
A1, A2, A3, A4, A5, A6 = (SW[k] == 'a' for k in KEYS)
d = Data('.', session='S143')
DATE = '2026-11-13'
W = 'enwiki'
SEA = 'reg.southeast_asia'
PAT, NSM = 'P00774', 'P01397'
AYU, RAT, ACE, JOH, KED, PAH_OLD, VOC, UK, NL = 'P00655', 'P00899', 'P00755', 'P00785', 'P00175', 'P00738', 'P00812', 'P00859', 'P00950'
SIN_S = 1642 if A2 else 1605
KEL_E = 1902 if A3 else 1909
PAH_S = 1770 if A5 else 1853

# ------------------------------------------------------------------ sources
for args in [
        ('worldstatesmen_malay', 'WorldStatesmen.org, "Malay States" (Johor, Kedah, Kelantan, Negeri Sembilan, Pahang, Perak, Perlis, Selangor, Terengganu), read in the copy at bangi.pulasan.my', 'https://bangi.pulasan.my/_media/laman/malaysian_states.pdf', DATE,
         'Read (summary of the page): Perak 1528, under Thai sovereignty 1816–20 January 1874, British protectorate 20 January 1874, sultans with exact dates from 1654; Selangor 1743, under Johor 1758–1766, Dutch occupation 13 August 1784 – 29 July 1786, British protectorate October 1874; Terengganu 1725 (Zainal Abidin I, 1725–1733), Thai sovereignty c. 1781–9 July 1909; Kelantan independence restored 1764, under Terengganu 1795–1800, Thai sovereignty 1812–1909, British resident from 1903; Negeri Sembilan 1773, reduced to Sri Menanti 1876, the Yang di-Pertuan Besar from 1773 with the reigns of Raja Radin, Raja Labuh and Raja Ali; Pahang under Johor to 1853, nominal suzerainty of Johor 1770–1882, British protectorate August 1888, the Bendahara from 1699; Kedah annexed by Thailand 1821–1843, part of the monthon of Saiburi 1897–1909; Johor and Riau separate 1819, British protectorate 11 December 1885, the Temenggongs and sultans with exact dates'),
        ('kobkua1984', 'Kobkua Suwannathat-Pian, "The 1902 Siamese–Kelantan Treaty: An End to the Traditional Relations", Journal of the Siam Society 72 (1984)', 'https://thesiamsociety.org/wp-content/uploads/1984/03/JSS_072_0g_KobkuaSuwannathatPian_1903SiameseKelantanTreaty.pdf', DATE,
         'Read through a search extract: the declaration of 6 October 1902 between Britain and Siam on Kelantan and Terengganu, with the draft agreement between Siam and the rajas; the treaty, to which the sultan affixed his seal, introduced the adviser system and ended the traditional tributary relations'),
        ('eb1911_kelantan', 'Encyclopaedia Britannica, 11th edition (1911), "Kelantan", vol. 15', 'https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Kelantan', DATE,
         'Read through a search extract: by a mutual agreement made in 1902 Siam appointed a resident commissioner to Kelantan and consented, so long as the advice of that officer should be followed, to leave internal affairs to be conducted locally'),
        ('clifford_pahang1887', 'British Empire (britishempire.co.uk), "Sir Hugh Clifford"; with T. Harper, "Bordering Malaya\'s benighted lands" (Cambridge, Challenging Cosmopolitanism)', 'https://www.britishempire.co.uk/maproom/northborneo/hughclifford.htm', DATE,
         'Read through search extracts: in 1887 Weld sent Clifford to Pahang, where he persuaded its ruler to accept British control of external affairs, and Clifford was appointed British agent; within a year the sultan was compelled to accept a Resident (Rodger, 1888). Harper: Britain colonised Pahang beginning with a treaty that installed a British Agent in 1887, followed by a Resident in 1888'),
        ('royalark_selangor', 'RoyalArk.net, "Selangor" (genealogy of the ruling house)', 'https://royalark.net/Malaysia/selang3.htm', DATE,
         'Read through a search extract: Sultan Ibrahim, defeated by the Dutch and Siak at Kuala Selangor on 2 August 1784, retreated to Pahang, retook Kuala Selangor and Fort Altingsburg on 28 July 1785, and was restored by treaty on 29 July 1786')]:
    d.add_source(*args)
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')
R1N = ('Negeri tested singly (standards v1.42 R1 b): ', '“国”（negeri）逐一检验（标准v1.42 R1 b）：')
R7V = ('R7 (standards v1.42) as read in S139–S142: tribute to Siam (the bunga mas) and monopoly or friendship contracts that left the ruler his own wars and succession do not end the polity; the treaty that gives a colonial power its foreign relations or puts over the ruler a resident or adviser whose advice binds him does. ',
       'R7（标准v1.42）依S139—S142之读法：向暹罗纳贡（金银花）及仍许君主自主战和与继承之专营或友好约不使政权终止；将外交交予殖民国或置驻扎官、顾问于君主之上且其意见具约束力之约则然。')

def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

# ------------------------------------------------------------------ 0. vocabulary
d.add_term('titles', id='title.bendahara', en='Raja Bendahara', zh='盘陀诃罗（宰相王）', gender='m', source=W,
           note_en='The hereditary chief minister of Johor whose house ruled Pahang as its fief and then as its own state (1770–1882); kept untranslated (A.4)',
           note_zh='柔佛之世袭首相，其家族先以彭亨为封地、后自立为国而治之（1770—1882年）；不译（A.4）')
d.add_term('titles', id='title.temenggong', en='Temenggong', zh='天猛公', gender='m', source=W,
           note_en='Malay title of the minister of war and police; the Temenggong of Johor ruled the Johor mainland from 1855 (A.4)',
           note_zh='马来之军务与治安大臣称号；柔佛天猛公自1855年起统治柔佛本土（A.4）')
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh='', lat='', lon=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        kw = {k: v for k, v in dict(lat=lat, lon=lon).items() if v}
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh, **kw)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.kuala_selangor', 'Kuala Selangor (Bukit Malawati)', '瓜拉雪兰莪（马拉瓦蒂山）', 'Kuala Selangor', '瓜拉雪兰莪', 'MYS', 'Kuala Selangor',
     'The fortified seat of the sultans of Selangor on Bukit Malawati at the mouth of the Selangor river', '雪兰莪苏丹位于雪兰莪河口马拉瓦蒂山之设防王都')
term('place.jugra', 'Jugra', '瓜拉冷岳（祖格拉）', 'Jugra, Kuala Langat', '瓜拉冷岳县祖格拉', 'MYS', 'Jugra',
     'The residence of Sultan Abdul Samad in Langat from the 1860s', '1860年代起阿都沙末苏丹于冷岳之驻地')
term('place.kuala_terengganu', 'Kuala Terengganu', '瓜拉登嘉楼', 'Kuala Terengganu', '瓜拉登嘉楼', 'MYS', 'Kuala Terengganu',
     'The seat of the sultans of Terengganu at the mouth of the Terengganu river', '登嘉楼河口之登嘉楼苏丹王都')
term('place.kota_bharu', 'Kota Bharu', '哥打巴鲁', 'Kota Bharu', '哥打巴鲁', 'MYS', 'Kota Bharu',
     'The fort of Sultan Muhammad II on the Kelantan river (1844), the seat of the sultans of Kelantan; earlier Kota Lama nearby', '穆罕默德二世苏丹于吉兰丹河畔所筑之城（1844年），吉兰丹苏丹之王都；此前在附近之哥打拉马')
term('place.johor_bahru', 'Johor Bahru (Tanjung Puteri)', '新山（丹绒布特里）', 'Johor Bahru', '新山', 'MYS', 'Johor Bahru',
     'The seat of Johor from 1866, founded as Iskandar Puteri (1855–1858) on the strait opposite Singapore', '1866年起柔佛之治所，原名依斯干达布特里（1855—1858年建），在新加坡对岸海峡')
term('place.singora', 'Singora (Khao Daeng)', '宋卡（考登）', 'Singha Nakhon, Songkhla', '宋卡府信哈那空县', 'THA', '',
     'The fortified port of the sultans of Singora at Khao Daeng on the Sathing Phra peninsula, destroyed in 1680. Point entered by hand (approximate; no enwiki article for the site)',
     '宋卡苏丹位于沙廷帕半岛考登山之设防港口，1680年被毁。坐标手工录入（约略；遗址无英文维基条目）', '7.23', '100.56')
d.set_term('places', 'place.pattani', lat='6.87', lon='101.25', source=W, reason='hand point for Pattani (approximate); enwiki "Pattani" is a disambiguation page')
d.set_term('places', 'place.pattani', note_en='The port capital of the sultans of Patani (Kru Se, then the present town). Point entered by hand (approximate)', note_zh='北大年苏丹之港都（库塞，后为今城）。坐标手工录入（约略）', source=W)
d.request_wikidata('places', 'place.seri_menanti', 'Seri Menanti')

# ------------------------------------------------------------------ 1. existing polities
d.set_polity(PAT, name_en='Patani Kingdom', name_zh='北大年王国', enwiki='Patani Kingdom', founder_en='Ismail Shah', founder_zh='伊斯梅尔·沙', source=W)
d.set_polity(NSM, enwiki='Negeri Sembilan', source=W)

# ------------------------------------------------------------------ 2. adds (S128 C097 Perak, C098 Selangor, C099 Terengganu, C100 Kelantan, C101 Pahang, C103 Singora, C102 Johor)
NEW = {}
def newp(key, *, fields, spans, phases, src, reason, tier='A', codes='MYS', region=SEA):
    spans = [{**sp, 'note_en': sp['note_en'].strip(), 'note_zh': sp['note_zh'].strip()} for sp in spans]
    pid = d.add_polity(fields={'region_id': region, 'evidence_tier': tier, 'present_day_codes': codes, **fields}, spans=spans, phases=phases,
                       ratings={}, source=src, reason_en=reason)
    NEW[key] = pid
    return pid

# --- Perak
PER_END_EN = ('Ends on 20 January 1874 with the Pangkor Treaty (R7, named in the rule), by which the British recognised Raja Abdullah as sultan and he accepted a British Resident whose advice had to be asked and acted upon in all questions other than Malay religion and custom (T2; WorldStatesmen: British protectorate 20 January 1874). Nominal end: 1876 (the Perak War and the exile of Abdullah). '
              + 'Low\'s treaty of 18 October 1826 (Perak ceded the Dindings and Pangkor and undertook to have no political dealings with Siam, Ligor or Selangor) and the Burney Treaty of the same year are limits, not T1: Perak kept its own wars and succession. ')
PER_END_ZH = ('止于1874年1月20日之邦咯条约（R7，规则所列）：英国承认拉惹阿都拉为苏丹，其接受英国驻扎官，除马来宗教与习俗外一切事务须征询并依其意见行事（T2；WorldStatesmen：1874年1月20日为英国保护国）。名义终止：1876年（霹雳战争与阿都拉被放逐）。'
              + '1826年10月18日之罗氏条约（霹雳割天定与邦咯，并承诺不与暹罗、六坤及雪兰莪有政治往来）及同年之伯尼条约属限制而非T1：霹雳仍自主战和与继承。')
PER_START_EN = ('S3-G02-B10a (S143): the Malay sultanate of the Perak river, founded when Muzaffar Shah, a son of Sultan Mahmud Shah of Malacca, was installed at the request of the local chief Tun Saban (1528). '
                + R1N[0] + 'it had its own succession (a rotation among the royal branches), chiefs and revenue from tin. ')
PER_START_ZH = ('S3-G02-B10a（S143）：霹雳河之马来苏丹国，地方首领敦沙班请马六甲马哈茂德沙苏丹之子慕查法沙为王而立（1528年）。'
                + R1N[1] + '其自有继承（诸王支轮流）、首领与锡税收入。')
PER_ACEH_EN = ('Aceh carried off Sultan Mansur Shah I\'s family in 1577 and, at the request of Perak\'s chiefs, sent his son Ahmad Tajuddin to reign: an overlord\'s choice within the house is investiture (I5 v1.21). ')
PER_ACEH_ZH = ('1577年亚齐掳走满速沙一世苏丹之家族，应霹雳首领之请遣其子阿末·塔祖丁归国为王：宗主于王室内择立属册封（I5 v1.21）。')
PER_GAP_EN = ('Aceh\'s conquest of 1620 (Iskandar Muda carried off the sultan and thousands of people) opened a dependency gap (S143 D1 a): Aceh chose the next rulers (Mansur Shah II, Mahmud Shah I, Salehuddin and, in 1636, Muzaffar Shah II of the Siak-Perak line), and in 1650 Sultana Taj ul-Alam ordered Perak to sign a contract with the VOC (I5 V3, as Goryeo 1270–1356); Perak\'s chiefs and court continued. ')
PER_GAP_ZH = ('1620年亚齐之征服（伊斯干达·慕达掳苏丹及数千人）开启依附中断（S143 D1 a）：亚齐择立此后诸君（满速沙二世、马末沙一世、沙拉胡丁，1636年锡亚克—霹雳支之慕查法沙二世），1650年塔朱·阿拉姆女苏丹令霹雳与荷兰东印度公司订约（I5 V3，同高丽1270—1356年）；霹雳之首领与宫廷延续。')
PER_PH1 = [P(1528, 1577, 'Muzaffar Shah I and Mansur Shah I', '慕查法沙一世与满速沙一世',
             'From the installation of Muzaffar Shah I on the Perak river (1528): a new court of the Malacca house among traders from Malacca, Selangor and Sumatra, tin worked freely, until Aceh carried off Mansur Shah I\'s family (1577).',
             '自慕查法沙一世于霹雳河即位（1528年）起：马六甲王室于马六甲、雪兰莪与苏门答腊商人中立新廷，锡可自由开采，至亚齐掳走满速沙一世之家族（1577年）止。'),
           P(1577, 1620, 'Under Aceh\'s shadow', '亚齐阴影之下',
             'From the accession of Ahmad Tajuddin, sent back from Aceh (1577): rulers of the Malacca line under Aceh\'s influence and the first tin trade with the Dutch, until Iskandar Muda\'s conquest (1620).',
             '自自亚齐遣归之阿末·塔祖丁即位（1577年）起：亚齐影响下之马六甲王系诸君与对荷兰之初期锡贸易，至伊斯干达·慕达之征服（1620年）止。')]
PER_PH_ACEH = [P(1620, 1653, 'Acehnese ascendancy', '亚齐之宗主',
                 'From Iskandar Muda\'s conquest (1620): rulers chosen by Aceh, Muzaffar Shah II of the Siak-Perak line (1636), and the VOC blockade and contract that Aceh ordered (1650), until the joint treaty of Aceh, Perak and the VOC (1653).',
                 '自伊斯干达·慕达之征服（1620年）起：亚齐择立诸君，锡亚克—霹雳支之慕查法沙二世（1636年），亚齐所令之荷兰封锁与订约（1650年），至亚齐、霹雳与公司之共同条约（1653年）止。')]
PER_PH2 = [P(1653, 1747, 'Mahmud Iskandar Shah to the civil wars', '马末·依斯干达沙至内战',
             'From the joint treaty of 1653 and the long reign of Mahmud Iskandar Shah: the VOC tin store at Pangkor attacked and rebuilt (1670–1690), Perak the last heir of Malacca after 1699, and forty years of civil war among princes, chiefs, Bugis and Minangkabau, until the VOC treaty of 1747.',
             '自1653年之共同条约与马末·依斯干达沙之长期在位起：公司于邦咯之锡仓屡遭攻击而重建（1670—1690年），1699年后霹雳为马六甲之末裔，诸王子、首领、武吉斯人与米南佳保人内战四十年，至1747年公司条约止。'),
           P(1747, 1826, 'VOC tin contracts and Siamese pressure', '公司锡约与暹罗之压力',
             'From the treaty of 1747 (Dutch tin monopoly and a fort on the Perak river): Iskandar Zulkarnain\'s peace and the Dutch alliance to 1795, the renewal of 1818, Kedah\'s invasion on Siam\'s orders and Reman\'s seizure of the upper districts, until Low\'s treaty (1826).',
             '自1747年之约（荷兰锡专营与霹雳河堡垒）起：依斯干达·茹卡纳因之和平与至1795年之荷兰同盟，1818年续约，吉打奉暹罗之命入侵与勒曼占上游诸区，至罗氏条约（1826年）止。'),
           P(1826, 1874, 'From Low\'s treaty to Pangkor', '自罗氏条约至邦咯',
             'From Low\'s treaty and the Burney Treaty (1826): Siamese claims ended, the Larut tin boom under the Chinese secret societies and the Larut wars (1862–1874), and the disputed succession of 1871, until the Pangkor Treaty (1874).',
             '自罗氏条约与伯尼条约（1826年）起：暹罗之宣称终结，华人私会党下之拉律锡业繁荣与拉律战争（1862—1874年），1871年之继承争议，至邦咯条约（1874年）止。')]
if A1:
    PER_SPANS = [{'start': 1528, 'end': 1620, 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;cliopatria',
                  'note_en': PER_START_EN + PER_ACEH_EN + 'The span ends with Aceh\'s conquest of 1620 (S143 D1 a). ' + T_A[0] + 'the Portuguese and Acehnese records of the 16th century and the Dutch tin contracts of the early 17th, within the first half.',
                  'note_zh': PER_START_ZH + PER_ACEH_ZH + '本时段止于1620年亚齐之征服（S143 D1 a）。' + T_A[1] + '16世纪葡萄牙与亚齐之记载及17世纪初荷兰之锡约，在前半期。'},
                 {'start': 1653, 'end': 1874, 'certainty': 'disputed', 'source': 'enwiki;zhwiki;worldstatesmen_malay;cliopatria',
                  'note_en': 'After a dependency gap (1620–1653: Aceh\'s conquest; rulers chosen and relations conducted by Aceh), Perak dealt with the VOC on its own from the joint treaty of 15 December 1653 and the accession of Mahmud Iskandar Shah (1653–1720). ' + PER_GAP_EN + 'The end of Acehnese control is not dated in the sources read: the gap is closed at the treaty of 1653, the last act of Aceh for Perak found; WorldStatesmen\'s regency of Taj ul-Alam for Mahmud Iskandar Shah (1654–1675) would extend it. ' + R7V[0] + 'The VOC tin contracts of 1653, 1747 and 1818 are monopoly contracts. ' + PER_END_EN + 'Cliopatria counts the Sultanate of Perak 1529–1876 (23.8 thousand km²).',
                  'note_zh': '经依附中断（1620—1653年：亚齐征服；亚齐择君并主其对外）后，霹雳自1653年12月15日之共同条约与马末·依斯干达沙即位（1653—1720年）起自与公司交涉。' + PER_GAP_ZH + '所读资料未载亚齐控制结束之年：此中断止于1653年之约，即所见亚齐为霹雳行事之最后一例；WorldStatesmen所载塔朱·阿拉姆为马末·依斯干达沙摄政（1654—1675年）则将延长之。' + R7V[1] + '1653、1747与1818年之公司锡约属专营约。' + PER_END_ZH + 'Cliopatria计霹雳苏丹国为1529—1876年（23.8千平方公里）。'}]
    PER_PH = PER_PH1 + PER_PH2
else:
    PER_SPANS = [{'start': 1528, 'end': 1874, 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;cliopatria',
                  'note_en': PER_START_EN + PER_ACEH_EN + 'Aceh\'s ascendancy after its conquest of 1620 (rulers chosen by Aceh, the VOC contract ordered in 1650) is read as a phase (S143 D1 b): Perak\'s court and chiefs continued under princes connected with its house. ' + R7V[0] + 'The VOC tin contracts of 1653, 1747 and 1818 are monopoly contracts. ' + PER_END_EN + 'Cliopatria counts the Sultanate of Perak 1529–1876 (23.8 thousand km²). ' + T_A[0] + 'the Portuguese and Acehnese records of the 16th century, within the first half.',
                  'note_zh': PER_START_ZH + PER_ACEH_ZH + '1620年征服后亚齐之宗主（亚齐择君，1650年令订公司之约）读作一阶段（S143 D1 b）：霹雳之宫廷与首领在与王室相连之王子下延续。' + R7V[1] + '1653、1747与1818年之公司锡约属专营约。' + PER_END_ZH + 'Cliopatria计霹雳苏丹国为1529—1876年（23.8千平方公里）。' + T_A[1] + '16世纪葡萄牙与亚齐之记载，在前半期。'}]
    PER_PH = PER_PH1 + PER_PH_ACEH + PER_PH2
PER = newp('perak', fields={'name_en': 'Sultanate of Perak', 'name_zh': '霹雳苏丹国', 'enwiki': 'Sultan of Perak', 'founder_en': 'Muzaffar Shah I', 'founder_zh': '慕查法沙一世'},
           spans=PER_SPANS, phases=PER_PH, src='enwiki;zhwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143): S128 C097 tested, Perak added (R1 b; under R1 a it had been filtered)')

# --- Selangor
SEL = newp('selangor', fields={'name_en': 'Sultanate of Selangor', 'name_zh': '雪兰莪苏丹国', 'enwiki': 'Sultan of Selangor', 'founder_en': 'Salehuddin Shah (Raja Lumu)', 'founder_zh': '沙拉胡丁沙（拉惹鲁姆）'},
    spans=[{'start': 1766, 'end': 1874, 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;royalark_selangor;cliopatria',
            'note_en': 'S3-G02-B10a (S143): the Bugis sultanate of the Selangor and Klang rivers. Raja Lumu, son of the Bugis viceroy Daeng Chelak of Johor-Riau, was Yamtuan of Selangor from 1743 under Johor (WorldStatesmen: under Johor 1758–1766); counted from November 1766, when, to take Selangor out of the Johor empire, he had himself installed as Sultan Salehuddin Shah by Sultan Mahmud Shah of Perak (an installation by a neighbouring ruler at his own request is investiture). Nominal start: 1743 (Raja Lumu Yamtuan of Selangor). '
                       + R1N[0] + 'it had its own succession, war fleet and tin revenue. The Dutch and Siak took Kuala Selangor (July–August 1784) and installed a regent; Sultan Ibrahim retook it with Pahang\'s help in June–July 1785, so the interruption is under a year and not a gap (§3.3a); the treaty of 29 July 1786 that restored him (RoyalArk; WorldStatesmen: Dutch occupation to 29 July 1786) could not be read, and Selangor afterwards made its own wars (against Perak, against Siam in 1822) and its own treaty with the East India Company (1825). '
                       + 'Ends in 1874 (R7), when Sultan Abdul Samad accepted a British Resident (Davidson; WorldStatesmen: British protectorate October 1874), after the Klang War (1867–1874). Cliopatria counts the Sultanate of Selangor 1744–1876 (11.8 thousand km²). ' + T_A[0] + 'the Dutch and English records of the 1760s–1780s, within the first half.',
            'note_zh': 'S3-G02-B10a（S143）：雪兰莪河与巴生河之武吉斯苏丹国。柔佛—廖内武吉斯副王达因·哲拉之子拉惹鲁姆自1743年起在柔佛之下为雪兰莪严端（WorldStatesmen：1758—1766年属柔佛）；自1766年11月起算：其为使雪兰莪脱离柔佛帝国，请霹雳马末沙苏丹册立为沙拉胡丁沙苏丹（应其本人之请由邻国君主册立属册封）。名义起始：1743年（拉惹鲁姆为雪兰莪严端）。'
                       + R1N[1] + '其自有继承、战舰与锡税。荷兰与锡亚克攻取瓜拉雪兰莪（1784年7—8月）并立摄政；依布拉欣苏丹得彭亨之助于1785年6—7月收复，中断不足一年，不计（§3.3a）；使其复位之1786年7月29日条约（RoyalArk；WorldStatesmen：荷兰占领至1786年7月29日）未能读到，雪兰莪此后自主战事（攻霹雳，1822年抗暹罗）并自与东印度公司订约（1825年）。'
                       + '止于1874年（R7）：巴生战争（1867—1874年）后阿都沙末苏丹接受英国驻扎官（戴维森；WorldStatesmen：1874年10月为英国保护国）。Cliopatria计雪兰莪苏丹国为1744—1876年（11.8千平方公里）。' + T_A[1] + '1760—1780年代荷兰与英国之记载，在前半期。'}],
    phases=[P(1766, 1784, 'Salehuddin and Ibrahim to the Dutch war', '沙拉胡丁与依布拉欣至荷兰战争',
              'From Raja Lumu\'s installation as sultan by Perak (1766): the Bugis port of Kuala Selangor, Selangor\'s part in the Riau War and its raids on Dutch Malacca, until the Dutch attack (1784).',
              '自拉惹鲁姆为霹雳册立为苏丹（1766年）起：瓜拉雪兰莪之武吉斯港口，雪兰莪参与廖内战争并袭荷属马六甲，至荷兰来攻（1784年）止。'),
            P(1784, 1826, 'From the Dutch war to Ibrahim\'s death', '自荷兰战争至依布拉欣之卒',
              'From the Dutch–Selangor war (1784–1786): Ibrahim\'s recovery of Kuala Selangor, his wars and tribute claims against Perak, the defeat of Siam\'s attack on Perak (1822) and the treaty with the East India Company (1825), until his death (1826).',
              '自荷兰—雪兰莪战争（1784—1786年）起：依布拉欣收复瓜拉雪兰莪，与霹雳之战事及纳贡之索，击退暹罗攻霹雳（1822年），与东印度公司订约（1825年），至其卒（1826年）止。'),
            P(1826, 1857, 'Sultan Muhammad', '莫哈末苏丹',
              'From the accession of Sultan Muhammad (1826): the chiefs of Bernam, Kuala Selangor, Klang, Langat and Lukut acting on their own, and the opening of the Ampang tin mines, until his death without an heir (1857).',
              '自莫哈末苏丹即位（1826年）起：伯南、瓜拉雪兰莪、巴生、冷岳与卢穆诸首领各自为政，安邦锡矿开采，至其无嗣而卒（1857年）止。'),
            P(1857, 1874, 'Abdul Samad and the Klang War', '阿都沙末与巴生战争',
              'From the accession of Abdul Samad (1857): Klang and Langat granted to his sons-in-law, Kuala Lumpur\'s tin boom and the Klang War among the chiefs and Chinese factions (1867–1874), until the British Resident (1874).',
              '自阿都沙末即位（1857年）起：巴生与冷岳授予其婿，吉隆坡锡业繁荣与诸首领及华人派系之巴生战争（1867—1874年），至英国驻扎官（1874年）止。')],
    src='enwiki;zhwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143): S128 C098 tested, Selangor added (R1 b)')

# --- Terengganu
TRG = newp('terengganu', fields={'name_en': 'Sultanate of Terengganu', 'name_zh': '登嘉楼苏丹国', 'enwiki': 'Sultan of Terengganu', 'founder_en': 'Zainal Abidin I', 'founder_zh': '再纳·阿比丁一世'},
    spans=[{'start': 1725, 'end': 1909, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;cliopatria',
            'note_en': 'S3-G02-B10a (S143): the Malay sultanate of the Terengganu coast. Counted from c. 1725, when Tun Zainal Abidin, a younger brother of Sultan Abdul Jalil IV of Johor, was installed as its first sultan under Sultan Sulaiman of Johor (Tuhfat al-Nafis; WorldStatesmen 1725; zhwiki 1725, "invested by the sultan of Johor"; enwiki 1722 or 1724). As with Pahang c. 1470 (S133), an installation by the overlord at the founding is read as investiture, since his successors were chosen within his house (Mansur I, 1733, confirmed by Johor in 1741). '
                       + R1N[0] + 'Mansur I led a Malay front against the Bugis, made war on Kelantan (1764) and placed his son on its throne (1795). Terengganu sent the bunga mas to Siam from c. 1781 (WorldStatesmen), a tribute that left it its own succession and wars (R7). It refused the Siamese adviser agreement of 1902. '
                       + 'Ends in 1909 (R7, the Anglo-Siamese transfer named in the rule), when Siam transferred its rights over Terengganu to Britain (10 March, in force 9 July 1909); Terengganu then signed its own agreement giving Britain its foreign relations (1910) and took a British adviser in 1919. Cliopatria counts the Sultanate of Terengganu 1727–1904 (14.4 thousand km²). ' + T_A[0] + 'Alexander Hamilton\'s visits (1719–1720) and the Johor and Dutch records of the 1720s–1740s, at the start.',
            'note_zh': 'S3-G02-B10a（S143）：登嘉楼沿岸之马来苏丹国。自约1725年起算：柔佛阿都·加里尔四世苏丹之弟敦再纳·阿比丁于柔佛苏莱曼苏丹之下被立为首任苏丹（《珍贵的礼物》；WorldStatesmen作1725年；中文维基作1725年，“由柔佛苏丹册封”；英文维基作1722或1724年）。同彭亨约1470年（S133），立国时由宗主册立读作册封，因其后继者皆于其家族内择立（满速沙一世，1733年，1741年获柔佛确认）。'
                       + R1N[1] + '满速沙一世领导马来人抗武吉斯人，攻吉兰丹（1764年），并立其子为吉兰丹王（1795年）。登嘉楼约1781年起向暹罗进金银花（WorldStatesmen），此贡仍许其自主继承与战事（R7）。其拒绝1902年之暹罗顾问协定。'
                       + '止于1909年（R7，规则所列之英暹移交）：暹罗将其对登嘉楼之权利移交英国（3月10日签订，7月9日生效）；登嘉楼随后自与英国订约将外交交予英国（1910年），1919年接受英国顾问。Cliopatria计登嘉楼苏丹国为1727—1904年（14.4千平方公里）。' + T_A[1] + '亚历山大·汉密尔顿之来访（1719—1720年）及1720—1740年代柔佛与荷兰之记载，在起始时。'}],
    phases=[P(1725, 1793, 'Zainal Abidin I and Mansur I', '再纳·阿比丁一世与满速沙一世',
              'From the installation of Zainal Abidin I under Johor (c. 1725): a pepper port of the China trade, Mansur I\'s long reign, his leadership of the Malays against the Bugis and his war on Kelantan (1764), until his death (1793).',
              '自再纳·阿比丁一世于柔佛之下即位（约1725年）起：对华贸易之胡椒港，满速沙一世之长期在位，其领导马来人抗武吉斯人并攻吉兰丹（1764年），至其卒（1793年）止。'),
            P(1793, 1839, 'Zainal Abidin II to the succession wars', '再纳·阿比丁二世至继承之争',
              'From the accession of Zainal Abidin II (1793): Terengganu\'s prince on the throne of Kelantan (1795–1800), the bunga mas to Bangkok, and the disputed successions of 1830–1839, until Umar took the throne (1839).',
              '自再纳·阿比丁二世即位（1793年）起：登嘉楼王子居吉兰丹王位（1795—1800年），向曼谷进金银花，1830—1839年之继承争议，至乌玛即位（1839年）止。'),
            P(1839, 1909, 'Umar to Zainal Abidin III', '乌玛至再纳·阿比丁三世',
              'From the accession of Umar (1839): a long peace as a Siamese tributary left to itself, the support of Wan Ahmad in the Pahang civil war, and Zainal Abidin III\'s refusal of the Siamese adviser (1902), until the Anglo-Siamese transfer (1909).',
              '自乌玛即位（1839年）起：作为暹罗纳贡国而自治之长期和平，于彭亨内战中助旺阿末，再纳·阿比丁三世拒暹罗顾问（1902年），至英暹移交（1909年）止。')],
    src='enwiki;zhwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143): S128 C099 tested, Terengganu added (R1 b)')

# --- Kelantan
KEL_END_EN = ('Ends in 1902 (S143 D3 a; R7), with the treaty by which, after the Anglo-Siamese declaration of 6 October 1902, the raja accepted an adviser appointed by Siam (W. A. Graham, in office from 25 July 1903), Siam leaving internal affairs to Kelantan "so long as the advice of that officer should be followed" (EB 1911; Kobkua 1984: the treaty ended the traditional relations; WorldStatesmen: British resident from 1903). Nominal end: 1909 (the Anglo-Siamese transfer). '
              if A3 else
              'Ends in 1909 (S143 D3 b), with the Anglo-Siamese transfer and a British adviser (R7, named in the rule). The Siamese–Kelantan treaty of 1902, with Siam\'s adviser Graham from 1903 (EB 1911: internal affairs left to Kelantan so long as his advice was followed), is read as a phase. ')
KEL_END_ZH = ('止于1902年（S143 D3 a；R7）：英暹1902年10月6日之宣言后，拉惹依约接受暹罗所任之顾问（W. A. 格雷厄姆，1903年7月25日到任），暹罗“只要该官员之意见得到遵从”即听任吉兰丹自理内政（大英百科1911年版；Kobkua 1984：此约终结传统关系；WorldStatesmen：1903年起有英国驻扎官）。名义终止：1909年（英暹移交）。'
              if A3 else
              '止于1909年（S143 D3 b）：英暹移交并置英国顾问（R7，规则所列）。1902年暹罗—吉兰丹条约及1903年起之暹罗顾问格雷厄姆（大英百科1911年版：只要遵从其意见即听任吉兰丹自理内政）读作一阶段。')
KEL_BASE_EN = ('S3-G02-B10a (S143): the Malay state of the Kelantan valley under the house of Long Yunus. ' + R1N[0] + 'it had its own succession, chiefs and revenue; it sent the bunga mas to Siam from 1812 (WorldStatesmen), and Siam\'s settlement of the civil war of 1838–1839, which confirmed the reigning Muhammad II and gave his rival Patani, is a choice within the house (investiture, I5 v1.21). ')
KEL_BASE_ZH = ('S3-G02-B10a（S143）：隆尤努斯家族治下之吉兰丹河谷马来国家。' + R1N[1] + '其自有继承、首领与税收；1812年起向暹罗进金银花（WorldStatesmen），暹罗平定1838—1839年内战，确认在位之穆罕默德二世并以北大年予其对手，属王室内之择立（册封，I5 v1.21）。')
if A4:
    KEL_SPANS = [{'start': 1764, 'end': 1795, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;worldstatesmen_malay;cliopatria',
                  'note_en': KEL_BASE_EN + 'Counted from c. 1764 (S143 D4 a), when Long Yunus, a warlord of Patani origin, overthrew the raja of Kubang Labu, who had reunited Kelantan about 1760, and took the throne (WorldStatesmen: independence restored 1764; enwiki: enthroned by his father-in-law, the regent of Terengganu, as Yang di-Pertuan Muda). Nominal start: 1760 (the reunification by Long Muhammad or Long Pandak). The span ends at his death (1795), when Sultan Mansur of Terengganu installed his own son Tengku Muhammad, Long Yunus\'s son-in-law (an outsider installed by an overlord, I5 V1). Cliopatria counts Kelantan 1762–1904 (8.3–8.6 thousand km²). ' + T_A[0] + 'the Terengganu and Siamese records of the 1760s–1780s, within the first half.',
                  'note_zh': KEL_BASE_ZH + '自约1764年起算（S143 D4 a）：北大年出身之豪强隆尤努斯推翻约1760年统一吉兰丹之古邦拉布王而即位（WorldStatesmen：1764年恢复独立；英文维基：由其岳父登嘉楼摄政立为副王）。名义起始：1760年（隆穆罕默德或隆班达之统一）。本时段止于其卒（1795年），时登嘉楼满速沙苏丹立己子、隆尤努斯之婿登姑穆罕默德为王（宗主所立之外人，I5 V1）。Cliopatria计吉兰丹为1762—1904年（8.3—8.6千平方公里）。' + T_A[1] + '1760—1780年代登嘉楼与暹罗之记载，在前半期。'},
                 {'start': 1800, 'end': KEL_E, 'certainty': 'probable', 'source': 'enwiki;worldstatesmen_malay;kobkua1984;eb1911_kelantan;cliopatria',
                  'note_en': 'After a gap (1795–1800: Terengganu\'s prince Tengku Muhammad installed by Sultan Mansur), Long Muhammad, eldest son of Long Yunus, defeated the pro-Terengganu faction and ruled as Sultan Muhammad I (1800); Siam accepted him as ruler of a separate tributary in 1812. ' + KEL_END_EN,
                  'note_zh': '经中断（1795—1800年：满速沙苏丹立登嘉楼王子登姑穆罕默德）后，隆尤努斯长子隆穆罕默德击败亲登嘉楼派，以穆罕默德一世苏丹之号统治（1800年）；1812年暹罗承认其为单独之纳贡国君主。' + KEL_END_ZH}]
    KEL_PH = [P(1764, 1795, 'Long Yunus', '隆尤努斯',
                'From Long Yunus\'s seizure of the throne (c. 1764): Kelantan united under a raja of Patani origin allied by marriage with Terengganu, until his death (1795).',
                '自隆尤努斯夺位（约1764年）起：吉兰丹统一于北大年出身之王，与登嘉楼联姻结盟，至其卒（1795年）止。')]
else:
    KEL_SPANS = [{'start': 1800, 'end': KEL_E, 'certainty': 'probable', 'source': 'enwiki;worldstatesmen_malay;kobkua1984;eb1911_kelantan;cliopatria',
                  'note_en': KEL_BASE_EN + 'Counted from 1800 (S143 D4 b), when Long Muhammad, eldest son of Long Yunus, defeated the faction of Terengganu\'s prince and took the title Sultan Muhammad I; Siam accepted him as ruler of a separate tributary in 1812. Long Yunus (c. 1764–1795), enthroned by the regent of Terengganu, is read as Terengganu\'s client. Nominal start: 1764 (Long Yunus took the throne). ' + KEL_END_EN + 'Cliopatria counts Kelantan 1762–1904 (8.3–8.6 thousand km²). ' + T_A[0] + 'the Siamese and British records of the early 19th century, within the first half.',
                  'note_zh': KEL_BASE_ZH + '自1800年起算（S143 D4 b）：隆尤努斯长子隆穆罕默德击败登嘉楼王子一派，取穆罕默德一世苏丹之号；1812年暹罗承认其为单独之纳贡国君主。隆尤努斯（约1764—1795年）由登嘉楼摄政所立，读作登嘉楼之附庸。名义起始：1764年（隆尤努斯即位）。' + KEL_END_ZH + 'Cliopatria计吉兰丹为1762—1904年（8.3—8.6千平方公里）。' + T_A[1] + '19世纪初暹罗与英国之记载，在前半期。'}]
    KEL_PH = []
KEL_PH += [P(1800, 1835, 'Sultan Muhammad I', '穆罕默德一世苏丹',
             'From Long Muhammad\'s victory over Terengganu\'s faction (1800): Kelantan a sultanate of its own, a separate tributary of Siam from 1812, until his death without a son (1835).',
             '自隆穆罕默德击败登嘉楼一派（1800年）起：吉兰丹自为苏丹国，1812年起为暹罗之单独纳贡国，至其无子而卒（1835年）止。'),
           P(1835, KEL_E, 'Muhammad II and his successors', '穆罕默德二世及其后继者',
             'From the accession of Muhammad II (Long Senik Mulut Merah, 1835): the civil war settled by Siam (1838–1839), the new capital Kota Bharu (1844), and the reigns of Ahmad, Muhammad III, Mansur and Muhammad IV, until ' + ('the Siamese–Kelantan treaty (1902).' if A3 else 'the Anglo-Siamese transfer (1909).'),
             '自穆罕默德二世（隆塞尼克，1835年）即位起：暹罗平定之内战（1838—1839年），新都哥打巴鲁（1844年），阿末、穆罕默德三世、满速与穆罕默德四世相继在位，至' + ('暹罗—吉兰丹条约（1902年）止。' if A3 else '英暹移交（1909年）止。'))]
KEL = newp('kelantan', fields={'name_en': 'Sultanate of Kelantan', 'name_zh': '吉兰丹苏丹国', 'enwiki': 'Sultan of Kelantan', 'founder_en': 'Long Yunus' if A4 else 'Muhammad I (Long Muhammad)', 'founder_zh': '隆尤努斯' if A4 else '穆罕默德一世（隆穆罕默德）'},
           spans=KEL_SPANS, phases=KEL_PH, src='enwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143): S128 C100 tested, Kelantan added (R1 b)')

# --- Pahang (Bendahara kingdom)
PAH_END_EN = ('Ends on 8 October 1887 (R7), with the treaty by which Sultan Ahmad accepted a British agent (Hugh Clifford) and British control of Pahang\'s external affairs (T1; britishempire.co.uk; Harper: a treaty that installed a British Agent in 1887); a British Resident followed in October 1888 (WorldStatesmen: British protectorate August 1888). ')
PAH_END_ZH = ('止于1887年10月8日（R7）：阿末苏丹依约接受英国代表（休·克利福德）及英国对彭亨对外事务之控制（T1；britishempire.co.uk；哈珀：1887年之约置英国代表）；1888年10月继置英国驻扎官（WorldStatesmen：1888年8月为英国保护国）。')
PAH_BASE_EN = ('S3-G02-B10a (S143): the state of the Bendahara house of Johor in Pahang (enwiki "Pahang Kingdom"), a different house and state from the Pahang Sultanate of 1470–1617 (P00738; R2). ')
PAH_BASE_ZH = ('S3-G02-B10a（S143）：柔佛盘陀诃罗家族于彭亨之国家（英文维基“彭亨王国”），与1470—1617年之彭亨苏丹国（P00738）为不同之家族与国家（R2）。')
if A5:
    PAH_SPAN = {'start': 1770, 'end': 1887, 'start_precision': 'circa', 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;clifford_pahang1887;cliopatria',
                'note_en': PAH_BASE_EN + 'Counted from c. 1770 (S143 D5 a), when Pahang became the Bendahara\'s granted land (tanah kurnia) and Tun Abdul Majid took the title Raja, with self-rule; the allegiance to the sultan of Johor-Riau was nominal (WorldStatesmen: nominal suzerainty of Johor 1770–1882), and Pahang made war on its own (Selangor\'s recovery of Kuala Selangor with Pahang\'s help, 1785). The sultan\'s appointment of Tun Muhammad and Tun Koris among Abdul Majid\'s sons (1802–1803) is a choice within the house (investiture). Tun Ali renounced the sultan in 1853; Wan Ahmad, victor of the civil war (1857–1863), took the title Sultan (1881–1882; a title change, not a new polity, R1 v1.19). '
                           + PAH_END_EN + 'Cliopatria counts the Pahang Sultanate 1853–1889 (40.7–40.9 thousand km²). ' + T_A[0] + 'the Dutch and English records of the 1780s and the Tuhfat al-Nafis, within the first half.',
                'note_zh': PAH_BASE_ZH + '自约1770年起算（S143 D5 a）：彭亨成为盘陀诃罗之赐地，敦阿都·马吉取拉惹之号而自治；对柔佛—廖内苏丹之效忠仅属名义（WorldStatesmen：1770—1882年名义上受柔佛宗主），彭亨自主战事（1785年助雪兰莪收复瓜拉雪兰莪）。苏丹于阿都·马吉诸子中任命敦莫哈末与敦科里斯（1802—1803年）属王室内之择立（册封）。敦阿里于1853年弃苏丹之宗主；内战（1857—1863年）胜者旺阿末取苏丹之号（1881—1882年；称号之变，非新政权，R1 v1.19）。'
                           + PAH_END_ZH + 'Cliopatria计彭亨苏丹国为1853—1889年（40.7—40.9千平方公里）。' + T_A[1] + '1780年代荷兰与英国之记载及《珍贵的礼物》，在前半期。'}
    PAH_PH = [P(1770, 1806, 'Abdul Majid to Koris', '阿都·马吉至科里斯',
                'From Tun Abdul Majid\'s self-rule as Raja Bendahara (c. 1770): Pahang\'s gold and tin, its help to Selangor against the Dutch (1785) and the quarrels of his sons, until the accession of Tun Ali (1806).',
                '自敦阿都·马吉以盘陀诃罗王自治（约1770年）起：彭亨之金与锡，助雪兰莪抗荷兰（1785年），其诸子之争，至敦阿里即位（1806年）止。'),
              P(1806, 1857, 'Tun Ali', '敦阿里',
                'From the accession of Tun Ali (1806): the Johor empire dissolved, the Anglo-Dutch Treaty (1824), peace and the renunciation of the sultan of Johor-Riau (1853), until his death (1857).',
                '自敦阿里即位（1806年）起：柔佛帝国解体，英荷条约（1824年），和平与弃柔佛—廖内苏丹之宗主（1853年），至其卒（1857年）止。')]
else:
    PAH_SPAN = {'start': 1853, 'end': 1887, 'certainty': 'probable', 'source': 'enwiki;zhwiki;worldstatesmen_malay;clifford_pahang1887;cliopatria',
                'note_en': PAH_BASE_EN + 'Counted from 1853 (S143 D5 b), when the Raja Bendahara Tun Ali renounced his allegiance to the sultan of Johor-Riau and became the independent ruler of Pahang (enwiki; WorldStatesmen: personal union with Johor to 1853; Cliopatria from 1853). Nominal start: 1770 (self-rule under Tun Abdul Majid). Wan Ahmad, victor of the civil war (1857–1863), took the title Sultan (1881–1882; a title change, not a new polity, R1 v1.19). '
                           + PAH_END_EN + 'Cliopatria counts the Pahang Sultanate 1853–1889 (40.7–40.9 thousand km²). ' + T_A[0] + 'the British records of the 1850s, at the start.',
                'note_zh': PAH_BASE_ZH + '自1853年起算（S143 D5 b）：盘陀诃罗王敦阿里弃对柔佛—廖内苏丹之效忠，成为彭亨之独立君主（英文维基；WorldStatesmen：至1853年与柔佛为共主；Cliopatria自1853年起）。名义起始：1770年（敦阿都·马吉之自治）。内战（1857—1863年）胜者旺阿末取苏丹之号（1881—1882年；称号之变，非新政权，R1 v1.19）。'
                           + PAH_END_ZH + 'Cliopatria计彭亨苏丹国为1853—1889年（40.7—40.9千平方公里）。' + T_A[1] + '1850年代英国之记载，在起始时。'}
    PAH_PH = [P(1853, 1857, 'Tun Ali\'s independence', '敦阿里之独立',
                'Short phase: from Tun Ali\'s renunciation of the sultan of Johor-Riau (1853), the last years of his peaceful reign, until his death and the disputed succession (1857).',
                '短阶段：自敦阿里弃柔佛—廖内苏丹之宗主（1853年）起，其和平统治之末年，至其卒与继承之争（1857年）止。')]
PAH_PH += [P(1857, 1887, 'Civil war and Wan Ahmad', '内战与旺阿末',
             'From the death of Tun Ali (1857): the civil war between Tun Mutahir, backed by Johor and the Straits government, and Wan Ahmad, backed by Terengganu and Siam (1857–1863), Wan Ahmad\'s rule, Pahang\'s part in the Klang War (1872–1873) and his title of sultan (1881–1882), until the British treaty (1887).',
             '自敦阿里之卒（1857年）起：柔佛与海峡殖民地支持之敦莫哈末·达希与登嘉楼、暹罗支持之旺阿末之内战（1857—1863年），旺阿末之统治，彭亨参与巴生战争（1872—1873年）与其苏丹之号（1881—1882年），至英国条约（1887年）止。')]
PAH = newp('pahang', fields={'name_en': 'Pahang Kingdom', 'name_zh': '彭亨王国', 'enwiki': 'Pahang Kingdom', 'founder_en': 'Tun Abdul Majid' if A5 else 'Tun Ali', 'founder_zh': '敦阿都·马吉' if A5 else '敦阿里'},
           spans=[PAH_SPAN], phases=PAH_PH, src='enwiki;zhwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143): S128 C101 tested, the Bendahara kingdom of Pahang added (R1 b; R2: a different house from P00738)')

# --- Singora
SIN_END_EN = ('Ends in 1680, when after a siege of more than six months Ayutthaya\'s forces took and destroyed the city, which was abandoned (French East India Company and missionary accounts via enwiki). ')
SIN_END_ZH = ('止于1680年：阿瑜陀耶军围城逾六月后攻陷并毁城，城遂废弃（据英文维基所引法国东印度公司与传教士记述）。')
if A2:
    SIN_SPAN = {'start': 1642, 'end': 1680, 'certainty': 'probable', 'source': 'enwiki;cliopatria',
                'note_en': 'S3-G02-B10a (S143): the fortified port sultanate of Singora (Songkhla at Khao Daeng). Counted from 1642 (S143 D2 a), when Sulaiman, son of the founder Dato Mogol, declared independence from Ayutthaya and took the title Sultan Sulaiman Shah, walled the city and held it against at least three Siamese attacks (enwiki, after van Vliet\'s journal and the English and Dutch company records). Nominal start: 1605 (Dato Mogol\'s port, "vassal to the King of Siam" in the English company\'s instructions, perhaps a governor authorised by Ligor: an appointed office, I5 V1). '
                           + SIN_END_EN + 'Not in Cliopatria. ' + T_A[0] + 'the Dutch and English company records (van Vliet 1642, Potts 1679), at the start.',
                'note_zh': 'S3-G02-B10a（S143）：宋卡（考登之宋卡）之设防港口苏丹国。自1642年起算（S143 D2 a）：创立者达托·莫戈尔之子苏莱曼宣布脱离阿瑜陀耶而独立，取苏莱曼沙苏丹之号，筑城并至少三次击退暹罗之攻击（英文维基，据范·弗利特日记及英荷公司记录）。名义起始：1605年（达托·莫戈尔之港口，英国公司之指令称其为“暹罗国王之藩属”，或为六坤所授权之总督：受任之职，I5 V1）。'
                           + SIN_END_ZH + 'Cliopatria无此实体。' + T_A[1] + '荷英公司之记录（范·弗利特1642年、波茨1679年），在起始时。'}
    SIN_PH = []
else:
    SIN_SPAN = {'start': 1605, 'end': 1680, 'start_precision': 'circa', 'certainty': 'disputed', 'source': 'enwiki;cliopatria',
                'note_en': 'S3-G02-B10a (S143): the fortified port sultanate of Singora (Songkhla at Khao Daeng). Counted from c. 1605 (S143 D2 b), the port of Dato Mogol, a Muslim of Persian or Indo-Persian origin who accepted Siamese suzerainty and paid tribute to Ayutthaya; his son Sulaiman succeeded him (1620), declared independence (1642) and held the walled city against at least three Siamese attacks (enwiki). '
                           + SIN_END_EN + 'Not in Cliopatria. ' + T_A[0] + 'the English East India Company\'s instructions naming "Datoe Mogoll, vassall to the King of Siam" (1610s), at the start.',
                'note_zh': 'S3-G02-B10a（S143）：宋卡（考登之宋卡）之设防港口苏丹国。自约1605年起算（S143 D2 b）：达托·莫戈尔之港口，其为波斯或印度—波斯出身之穆斯林，接受暹罗宗主并向阿瑜陀耶纳贡；其子苏莱曼继位（1620年），宣布独立（1642年），据城至少三次击退暹罗之攻击（英文维基）。'
                           + SIN_END_ZH + 'Cliopatria无此实体。' + T_A[1] + '英国东印度公司指令称“达托·莫戈尔，暹罗国王之藩属”（1610年代），在起始时。'}
    SIN_PH = [P(1605, 1642, 'Dato Mogol\'s port', '达托·莫戈尔之港口',
                'From Dato Mogol\'s port at Khao Daeng (c. 1605): a duty-free harbour of the pepper and trans-peninsular trade under Siamese suzerainty, the war between Patani and Ayutthaya (1633–1634), until Sulaiman\'s declaration of independence (1642).',
                '自达托·莫戈尔于考登建港（约1605年）起：暹罗宗主下之免税胡椒与横贯半岛贸易港，北大年与阿瑜陀耶之战（1633—1634年），至苏莱曼宣布独立（1642年）止。')]
SIN_PH += [P(1642, 1680, 'Sultan Sulaiman and Mustafa', '苏莱曼苏丹与穆斯塔法',
             'From Sulaiman\'s declaration of independence (1642): the walls, moats and hill forts of Khao Daeng, Dutch and Portuguese trade, Siamese attacks repulsed, war with Patani under Mustafa (from 1668), until the Siamese siege and destruction of the city (1679–1680).',
             '自苏莱曼宣布独立（1642年）起：考登之城墙、壕沟与山堡，荷兰与葡萄牙之贸易，屡退暹罗之攻，穆斯塔法时（1668年起）与北大年交战，至暹罗围城并毁城（1679—1680年）止。')]
SIN = newp('singora', fields={'name_en': 'Sultanate of Singora', 'name_zh': '宋卡苏丹国', 'enwiki': 'Sultanate of Singora', 'founder_en': 'Sulaiman Shah' if A2 else 'Dato Mogol', 'founder_zh': '苏莱曼沙' if A2 else '达托·莫戈尔'},
           spans=[SIN_SPAN], phases=SIN_PH, codes='THA', src='enwiki', reason='S3-G02-B10a (S143): S128 C103 tested, Singora added (R1 b)')

# --- Johor (Temenggong)
JTM = None
if A6:
    JTM = newp('johor_tmg', fields={'name_en': 'Johor', 'name_zh': '柔佛', 'qualifier_en': 'Temenggong house', 'qualifier_zh': '天猛公家族', 'enwiki': '', 'founder_en': 'Temenggong Daeng Ibrahim', 'founder_zh': '天猛公达因·依布拉欣'},
        spans=[{'start': 1855, 'end': 1885, 'certainty': 'probable', 'source': 'enwiki;worldstatesmen_malay;cliopatria',
                'note_en': 'S3-G02-B10a (S143), S128 C102: the Johor mainland under the Temenggong house (descendants of the Bendahara line of Johor), a different house and state from the Johor Sultanate of 1528–1784 (P00785; R2). Counted from 10 March 1855 (S143 D6 a), when Sultan Ali Iskandar, by a treaty officiated by the Governor of the Straits Settlements, transferred all his powers over Johor except Kesang (Muar) to Temenggong Daeng Ibrahim, who had governed the Johor river settlements in fact since the 1840s (enwiki "Temenggong Daeng Ibrahim"). Britain witnessed the transfer but did not install an outsider: the Temenggong was already the ruler in practice, so the state passes T3 (I2 v1.22). Nominal start: 1841 (Daeng Ibrahim formally Temenggong). '
                           + 'Johor made its own treaties and wars: treaties of alliance with the Bendahara of Pahang (1861, 1862), an expedition to Pahang in the civil war (1862), the Jementah war against Sultan Ali\'s son (1879); Abu Bakar changed his title to Maharaja (1868, with British recognition) and to Sultan (1885–1886), title changes within one polity (R1 v1.19). Ends on 11 December 1885 (R7), with the treaty by which Britain recognised Abu Bakar as sultan and took over Johor\'s foreign relations (T1; WorldStatesmen: British protectorate 11 December 1885). Nominal end: 1914 (a British General Adviser accepted). Cliopatria\'s "Sultanate of Johor" draws this territory from 1853 to 1884 (19.5 thousand km²). The house resided at Telok Blangah in British Singapore until it moved to Tanjung Puteri (Johor Bahru) in 1866. ' + T_A[0] + 'the treaty of 1855 and the Straits Settlements records, at the start.',
                'note_zh': 'S3-G02-B10a（S143），S128 C102：天猛公家族（柔佛盘陀诃罗王系之后裔）治下之柔佛本土，与1528—1784年之柔佛苏丹国（P00785）为不同之家族与国家（R2）。自1855年3月10日起算（S143 D6 a）：阿里·依斯干达苏丹依海峡殖民地总督主持之条约，将除吉商（麻坡）以外对柔佛之一切权力移交天猛公达因·依布拉欣，后者自1840年代起实际治理柔佛河诸聚落（英文维基“天猛公达因·依布拉欣”）。英国见证移交而未立外人：天猛公已为实际统治者，故通过T3（I2 v1.22）。名义起始：1841年（达因·依布拉欣正式为天猛公）。'
                           + '柔佛自主订约与战事：与彭亨盘陀诃罗之同盟约（1861、1862年），彭亨内战中出兵（1862年），与阿里苏丹之子之金马士战争（1879年）；阿布·巴卡改号为大君（1868年，获英国承认）与苏丹（1885—1886年），属同一政权内之称号变化（R1 v1.19）。止于1885年12月11日（R7）：英国依约承认阿布·巴卡为苏丹并接管柔佛之外交（T1；WorldStatesmen：1885年12月11日为英国保护国）。名义终止：1914年（接受英国总顾问）。Cliopatria之“柔佛苏丹国”于1853—1884年绘有此地（19.5千平方公里）。王室居英属新加坡之直落布兰雅，1866年迁至丹绒布特里（新山）。' + T_A[1] + '1855年之约与海峡殖民地之记录，在起始时。'}],
        phases=[P(1855, 1885, 'Daeng Ibrahim and Abu Bakar', '达因·依布拉欣与阿布·巴卡',
                  'From the treaty of 1855: the Temenggong\'s rule over the Chinese pepper and gambier settlements of the kangchu system, the alliance with Pahang and the intervention in its civil war, Abu Bakar\'s move to Johor Bahru (1866), his title of Maharaja (1868), a Western-style administration and the Jementah war (1879), until the treaty of 1885.',
                  '自1855年之约起：天猛公统治港主制度下之华人胡椒与甘蜜聚落，与彭亨结盟并干预其内战，阿布·巴卡迁新山（1866年），取大君之号（1868年），仿西式之行政与金马士战争（1879年），至1885年之约止。')],
        src='enwiki;worldstatesmen_malay', reason='S3-G02-B10a (S143) D6 a: S128 C102 tested, the Temenggong\'s Johor added')

# ------------------------------------------------------------------ 3. names
NAMES = [(PAT, 'alternative', 'Pattani Sultanate', '北大年苏丹国', '', '', 'The former label (Stage 2); the label now follows the enwiki title (§8)', '旧标签（第二阶段）；现依英文维基条目名（§8）'),
         (PAT, 'alternative', 'Da Ni', '大泥', '', '', 'Name in the Ming Dongxi yang kao (Zhang Xie), also 大呢; Qing Hailu: 太呢 (zhwiki)', '明张燮《东西洋考》之称，亦作大呢；清《海录》作太呢（中文维基）'),
         (NSM, 'alternative', 'Negri Sembilan', '森美兰（旧拼法）', '', '', 'Older spelling', '旧拼法'),
         (PER, 'alternative', 'Perak Darul Ridzuan', '霹雳安乐之邦', '', '', 'Honorific name of the state', '国家之尊称'),
         (SEL, 'alternative', 'Selangor Darul Ehsan', '雪兰莪至诚之邦', '', '', 'Honorific name of the state', '国家之尊称'),
         (TRG, 'alternative', 'Trengganu', '丁加奴', '', '', 'Older spelling; the Chinese 丁加奴 is the traditional name', '旧拼法；中文丁加奴为传统译名'),
         (KEL, 'alternative', 'Kelantan Darul Naim', '吉兰丹福祉之邦', '', '', 'Honorific name of the state', '国家之尊称'),
         (SIN, 'alternative', 'Songkhla at Khao Daeng', '考登宋卡', '', '', 'Name in Thai historiography (enwiki)', '泰国史学之称（英文维基）')]
if A6:
    NAMES.append((JTM, 'historiographic', 'Johor (Abu Bakar\'s Johor)', '阿布·巴卡之柔佛', '1862', '1885', 'Name used for the state under Abu Bakar, "the Father of Modern Johor" (enwiki)', '阿布·巴卡（“现代柔佛之父”）时期国家之称（英文维基）'))
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 4. spans of the existing polities
d.set_span(PAT, 1, start=1516, end=1786, start_precision='circa', certainty='probable', source='enwiki;zhwiki;cliopatria', drop_phases=True,
    note_en='S3-G02-B10a (S143): the Malay sultanate of Patani on the east coast of the peninsula. Counted from c. 1516, the reign of Ismail Shah, the first ruler known to have converted to Islam, when the Portuguese first came to trade; the earlier founding by Sri Wangsa of Kota Mahligai (between 1350 and 1450; zhwiki after Xu Yunqiao c. 1474) rests on the Hikayat Patani. Traditional (nominal) start: 1474 (the founding by Sri Wangsa). '
            + 'Patani usually acknowledged Ayutthaya\'s overlordship and sent the bunga mas, but kept its own succession, war and trade (V1–V3): it attacked Ayutthaya (1563) and beat off Siamese invasions (1603, 1632–1634). In 1651 the raja of Kelantan, then a dependency of Patani (Raja Biru had incorporated it), deposed Raja Kuning and installed his son Raja Bakal: an internal takeover by a member of the realm, so a phase and not a new polity (R2 v1.11; the Kelantanese rajas ruled Patani as its own kings). '
            + 'Ends in 1786, when Prince Surasi\'s army took and destroyed the town, deported much of its people to Bangkok and Siam appointed the next rajas (Tengku Lamidin, Datuk Pengkalan), dividing Patani into seven provinces in 1808 (I5 V1; Reman recorded in S128). Nominal end: 1902 (the last raja of the restored Kelantanese line deposed by Siam). Cliopatria counts the Patani Kingdom 1572–1690 (11.3–19.8 thousand km²). ' + T_A[0] + 'Tomé Pires\'s Suma Oriental (c. 1512–1515) and the Portuguese records from 1516, at the start.',
    note_zh='S3-G02-B10a（S143）：半岛东岸之马来苏丹国北大年。自约1516年起算：首位确知皈依伊斯兰教之君伊斯梅尔·沙在位，葡萄牙人始来贸易；此前斯里·旺沙攻取哥打马里盖而建国（1350至1450年间；中文维基据许云樵作约1474年）出自《北大年纪年》。传统（名义）起始：1474年（斯里·旺沙建国）。'
            + '北大年多承认阿瑜陀耶之宗主并进金银花，然自有继承、战事与贸易（V1—V3）：其攻阿瑜陀耶（1563年）并击退暹罗入侵（1603、1632—1634年）。1651年吉兰丹王（时为北大年之属地，蓝后已将其并入）废黄后而立其子拉惹巴卡尔：属国内成员之内部夺权，故为一阶段而非新政权（R2 v1.11；吉兰丹系诸王以北大年之君统治北大年）。'
            + '止于1786年：苏拉西亲王之军攻毁其城，掳其民多赴曼谷，暹罗任命此后之拉惹（登姑拉米丁、拿督彭加兰），1808年将北大年分为七府（I5 V1；勒曼于S128记录）。名义终止：1902年（复立之吉兰丹系末代拉惹为暹罗所废）。Cliopatria计北大年王国为1572—1690年（11.3—19.8千平方公里）。' + T_A[1] + '托梅·皮雷斯《东方志》（约1512—1515年）及1516年起葡萄牙之记载，在起始时。')
d.set_span(NSM, 1, start=1773, end=1876, certainty='probable', source='enwiki;worldstatesmen_malay;cliopatria', drop_phases=True,
    note_en='S3-G02-B10a (S143): the confederation of the Minangkabau luak of the interior (Sungai Ujong, Jelebu, Johol, Rembau and the lesser districts) under an elected Yang di-Pertuan Besar. Raja Melewar (Raja Mahmud), sent from Pagaruyung, was installed as the first Yamtuan Besar at Penajis in Rembau (1773) with the consent of the territorial chiefs of the luak, who chose each ruler and fought under him (I5, v1.12); a ruler sent by the Pagaruyung court at the chiefs\' request is the confederation\'s own choice. '
            + 'The disputed elections of 1824–1836 (Raja Radin, Raja Labuh from Pagaruyung, Raja Ali) are recorded in the ruler rows (WorldStatesmen). After Sungai Ujong took a British Resident (1874), the war of Bukit Putus (1875–1876) ended in defeat; from 1876 each district made its own agreement with the British and the Yamtuan\'s state was reduced to Sri Menanti (WorldStatesmen), so the confederation no longer acted as a unit. Re-formed under British protection (1889, 1895), which is not counted (I2). Cliopatria counts Negeri Sembilan 1775–1894 (5.9 thousand km² to 1872). ' + T_A[0] + 'the Dutch and English records of Rembau and Naning of the 1770s–1790s, within the first half.',
    note_zh='S3-G02-B10a（S143）：内地米南佳保诸卢阿克（双溪乌绒、日叻务、日河、林茂及诸小区）在推选之严端下之邦联。来自帕加鲁容之拉惹·米列华（拉惹马哈茂德）于1773年经诸卢阿克领主同意，于林茂之柏那吉就任首位严端；领主们推选统治者并随之作战（I5，v1.12）；应领主之请由帕加鲁容宫廷所遣之君属邦联自身之选择。'
            + '1824—1836年之推选争议（拉惹拉丁、来自帕加鲁容之拉惹拉布、拉惹阿里）记于统治者行（WorldStatesmen）。双溪乌绒1874年接受英国驻扎官后，武吉布突之战（1875—1876年）失败；1876年起各区分别与英国订约，严端之国缩为神安池（WorldStatesmen），邦联不再作为整体行动。1889、1895年在英国保护下重组，不计入（I2）。Cliopatria计森美兰为1775—1894年（至1872年为5.9千平方公里）。' + T_A[1] + '1770—1790年代荷兰与英国关于林茂与南宁之记载，在前半期。')

# ------------------------------------------------------------------ 5. re-phasing (§1a)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)
for key, pid in NEW.items():
    PH[pid] = [x['phase_id'] for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
rp(PAT, [P(1516, 1584, 'Ismail Shah to Bahdur', '伊斯梅尔·沙至巴赫杜尔',
           'From the reign of Ismail Shah (c. 1516): Patani\'s rise as a port after the fall of Malacca, with Chinese, Portuguese and Siamese merchants, Mudhaffar Shah\'s attack on Ayutthaya (1563) and the murderous successions of 1572–1584, until the accession of Raja Hijau (1584).',
           '自伊斯梅尔·沙在位（约1516年）起：马六甲陷落后北大年兴为港口，华人、葡萄牙与暹罗商人云集，穆扎法沙攻阿瑜陀耶（1563年），1572—1584年之相残继承，至绿后即位（1584年）止。'),
         P(1584, 1651, 'The four queens', '四女王',
           'From the accession of Raja Hijau (1584): the golden age of the entrepôt with Japanese, Dutch and English factories, the water works and court arts, Raja Biru\'s incorporation of Kelantan, Raja Ungu\'s break with Siam and the wars of 1632–1634, until Raja Kuning was deposed (1651).',
           '自绿后即位（1584年）起：日本、荷兰与英国商馆林立之商埠黄金时代，水利与宫廷艺术，蓝后并吉兰丹，紫后与暹罗决裂及1632—1634年之战，至黄后被废（1651年）止。'),
         P(1651, 1688, 'The first Kelantanese rajas', '吉兰丹系初期诸王',
           'From the accession of Raja Bakal, installed by his father the raja of Kelantan (1651): the queens of Kelantanese lineage from 1670 and a declining trade, until Patani\'s refusal to recognise Phetracha and the Siamese invasion (1688).',
           '自吉兰丹王所立之子拉惹巴卡尔即位（1651年）起：1670年起吉兰丹血统之诸女王，贸易衰落，至北大年拒认帕碧罗阇而暹罗入侵（1688年）止。'),
         P(1688, 1767, 'Disorder under Ayutthaya', '阿瑜陀耶下之乱局',
           'From the Siamese invasion after Patani\'s revolt (1688): five decades of factional disorder in which foreign merchants left, the rajas Yunus and Long Nuh, and Patani\'s incursions into Kelantan, until the fall of Ayutthaya (1767).',
           '自北大年叛乱后暹罗入侵（1688年）起：五十年派系纷乱，外商离去，拉惹尤努斯与隆努，北大年侵入吉兰丹，至阿瑜陀耶陷落（1767年）止。'),
         P(1767, 1786, 'Independence to the Siamese conquest', '自独立至暹罗征服',
           'From the fall of Ayutthaya (1767): Patani\'s complete independence under Sultan Muhammad while Siam was divided, his refusal to aid Siam against Burma, until the Siamese conquest (1786).',
           '自阿瑜陀耶陷落（1767年）起：暹罗分裂之际北大年在穆罕默德苏丹下完全独立，其拒助暹罗抗缅，至暹罗征服（1786年）止。')], src='enwiki;zhwiki')
rp(NSM, [P(1773, 1824, 'Raja Melewar to Raja Lenggang', '拉惹·米列华至拉惹棱岸',
           'From the installation of Raja Melewar as Yamtuan Besar (1773): the luak united under rulers sent from Pagaruyung (Melewar, Hitam, Lenggang), the capital at Sri Menanti, until the death of Raja Lenggang (1824).',
           '自拉惹·米列华就任严端（1773年）起：诸卢阿克统一于来自帕加鲁容之统治者（米列华、伊淡、棱岸），都神安池，至拉惹棱岸之卒（1824年）止。'),
         P(1824, 1876, 'Raja Radin\'s line to Bukit Putus', '拉惹拉丁一系至武吉布突',
           'From the accession of Raja Radin (1824): the disputed elections of Raja Labuh and Raja Ali (1826–1836), the Naning War on the border (1831–1832), the tin quarrels of Sungai Ujong and the Linggi, until the war of Bukit Putus and the British settlement (1875–1876).',
           '自拉惹拉丁即位（1824年）起：拉惹拉布与拉惹阿里之推选争议（1826—1836年），边境之南宁战争（1831—1832年），双溪乌绒与林吉之锡利之争，至武吉布突之战与英国之安排（1875—1876年）止。')], src='enwiki;worldstatesmen_malay')

# ------------------------------------------------------------------ 6. events (§4a)
B10A = [PAT, NSM, PER, SEL, TRG, KEL, PAH, SIN] + ([JTM] if A6 else [])
def _in(pid, s, e):
    return any(not (e < int(x['start']) or s > int(x['end'] or 9999)) for x in d.spans(pid))
def _ok_mark(pid, mark, s, e):
    if mark == 'start':
        return any(s <= int(x['start']) <= e for x in d.spans(pid))
    if mark == 'end':
        return any(s <= int(x['end']) <= e for x in d.spans(pid) if x['end'])
    if mark == 'phase':
        return any(s <= int(x['start']) <= e for x in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    out = []
    for pid, role, mark in links:
        if not pid or not _in(pid, s, e):
            continue
        if mark and not _ok_mark(pid, mark, s, e):
            mark = ''
        out.append((pid, role, mark))
    if not any(p in B10A for p, _, _ in out):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=out, **kw)
def lk(eid, pid, role, mark, s, e):
    if pid and _in(pid, s, e):
        d.link_event(eid, pid, role, mark if (not mark or _ok_mark(pid, mark, s, e)) else '', source=W)
EV = {}
# Patani
lk('E01274', PAT, 'party', '', 1563, 1564)
EV['pat1634'] = ev('Siamese–Patani War (1634)', '暹罗—北大年战争（1634年）', 'evt.war', 1632, 1634, [(PAT, 'party', ''), (AYU, 'party', '')],
   'After Raja Ungu stopped the bunga mas, took the title paduka syah alam and allied with Johor, Ayutthaya under Prasat Thong blockaded and attacked Patani with Dutch help (1632–1634) but failed to take it; Raja Kuning restored relations, visiting Ayutthaya in 1641 (enwiki "Patani Kingdom", "Siamese–Patani War (1634)"). The enwiki name.',
   '紫后停进金银花、取“世界之主”之号并与柔佛结盟后，巴萨通治下之阿瑜陀耶借荷兰之助封锁并进攻北大年（1632—1634年），未能攻取；黄后恢复关系，1641年亲赴阿瑜陀耶（英文维基“北大年王国”“暹罗—北大年战争（1634年）”）。英文维基名称。', certainty='probable')
EV['pat1688'] = ev('Siamese invasion of Patani (1688)', '暹罗入侵北大年（1688年）', 'evt.invasion', 1688, 1691, [(PAT, 'affected', 'phase'), (AYU, 'party', '')],
   'When Phetracha took the throne of Ayutthaya (1688), Patani refused to acknowledge him and rebelled; Ayutthaya invaded with a great army and subdued it, and political disorder followed for five decades (enwiki "Patani Kingdom"). Named by its content; the date of the campaign is approximate.',
   '帕碧罗阇登阿瑜陀耶王位（1688年）时，北大年拒不承认而叛；阿瑜陀耶以大军入侵平之，此后政治乱局延续五十年（英文维基“北大年王国”）。按内容命名；战役年代为约略。', certainty='probable', end_precision='circa')
lk('E01290', PAT, 'affected', 'phase', 1765, 1767)
EV['pat1786'] = ev('Siamese invasion of Patani (1786)', '暹罗入侵北大年（1786年）', 'evt.invasion', 1786, 1786, [(PAT, 'affected', 'end'), (RAT, 'party', '')],
   'Rama I sent his brother Prince Surasi to seek the submission of Sultan Muhammad, who had refused to aid Siam against Burma; the army besieged and destroyed Patani, killed the sultan and carried thousands of people to Bangkok, and Siam appointed the next rajas (enwiki "Siamese invasion of Patani (1786)", "Patani Kingdom"). The enwiki name.',
   '拉玛一世遣其弟苏拉西亲王迫拒助暹罗抗缅之穆罕默德苏丹臣服；暹军围毁北大年，杀苏丹，掳数千人赴曼谷，并由暹罗任命此后之拉惹（英文维基“暹罗入侵北大年（1786年）”“北大年王国”）。英文维基名称。', certainty='certain')
# Negeri Sembilan
EV['ns1773'] = ev('Installation of Raja Melewar', '拉惹·米列华就任严端', 'evt.unification', 1773, 1773, [(NSM, 'party', 'start')],
   'Raja Mahmud, sent by the court of Pagaruyung at the request of the chiefs of the luak, was installed as the first Yang di-Pertuan Besar at Penajis in Rembau with the endorsement of all the territorial chiefs, uniting the districts of Negeri Sembilan (enwiki "Yang di-Pertuan Besar of Negeri Sembilan"; WorldStatesmen 1773). Named by its content.',
   '应诸卢阿克首领之请由帕加鲁容宫廷所遣之拉惹马哈茂德，经全体领主认可，于林茂之柏那吉就任首位严端，统一森美兰诸区（英文维基“森美兰严端”；WorldStatesmen：1773年）。按内容命名。', src='enwiki;worldstatesmen_malay', certainty='probable')
EV['ns1875'] = ev('War of Bukit Putus', '武吉布突之战', 'evt.war', 1875, 1876, [(NSM, 'affected', 'end'), (UK, 'party', '')],
   'After the Datuk Kelana of Sungai Ujong accepted a British Resident (1874), Yamtuan Antah and the chiefs opposed to him fought the British and Sungai Ujong at Bukit Putus and Paroi (1875–1876) and were defeated; Antah fled to Johor, and the districts made their own agreements with the British, leaving the Yamtuan only Sri Menanti (enwiki "Negeri Sembilan"; WorldStatesmen: state reduced to Sri Menanti 1876). Named by its content.',
   '双溪乌绒之拿督克拉纳接受英国驻扎官（1874年）后，严端安达与反对之首领于武吉布突与巴罗伊与英军及双溪乌绒交战（1875—1876年）而败；安达逃往柔佛，诸区各与英国订约，严端仅余神安池（英文维基“森美兰”；WorldStatesmen：1876年缩为神安池）。按内容命名。', src='enwiki;worldstatesmen_malay', certainty='probable')
# Perak
EV['per1577'] = ev('Acehnese abduction of the Perak royal family', '亚齐掳霹雳王室', 'evt.invasion', 1577, 1577, [(PER, 'affected', 'phase'), (ACE, 'party', '')],
   'Sultan Mansur Shah I disappeared, reportedly carried off by Aceh, and his widow and sixteen children were taken to Sumatra; his eldest son became Sultan of Aceh as Alauddin Mansur Syah and, at the request of Perak\'s chiefs, sent his younger brother Ahmad Tajuddin to reign in Perak (enwiki "Perak"). Named by its content.',
   '满速沙一世苏丹失踪，传为亚齐所掳，其遗孀与十六子女被带往苏门答腊；其长子为亚齐苏丹，号阿拉乌丁·满速沙，应霹雳首领之请遣其弟阿末·塔祖丁归霹雳为王（英文维基“霹雳”）。按内容命名。', certainty='probable')
EV['per1620'] = ev('Acehnese conquest of Perak', '亚齐征服霹雳', 'evt.invasion', 1620, 1620, [(PER, 'affected', 'end' if A1 else 'phase'), (ACE, 'party', '')],
   'Iskandar Muda\'s forces invaded Perak and captured its sultan, carrying him and thousands of people to Aceh; Aceh then chose Perak\'s rulers (enwiki "Perak"; zhwiki list). Named by its content.',
   '伊斯干达·慕达之军入侵霹雳，俘其苏丹，与数千人掳往亚齐；亚齐此后择立霹雳之君（英文维基“霹雳”；中文维基列表）。按内容命名。', certainty='probable')
EV['per1653'] = ev('Aceh–Perak–VOC treaty of 1653', '1653年亚齐—霹雳—荷兰东印度公司条约', 'evt.treaty', 1653, 1653, [(PER, 'party', 'start' if A1 else 'phase'), (ACE, 'party', ''), (VOC, 'party', '')],
   'After a Dutch blockade of the Perak river and the contract that Aceh\'s Sultana Taj ul-Alam had ordered Perak to sign (1650), Aceh and the VOC jointly signed a treaty with Perak on 15 December 1653 granting the Dutch exclusive rights to Perak\'s tin (enwiki "Perak"). Named by its content.',
   '荷兰封锁霹雳河、亚齐塔朱·阿拉姆女苏丹令霹雳签约（1650年）后，亚齐与公司于1653年12月15日共同与霹雳订约，授荷兰以霹雳锡之专有权（英文维基“霹雳”）。按内容命名。', start_month='12', start_day='15', certainty='probable')
EV['per1747'] = ev('Perak–VOC treaty of 1747', '1747年霹雳—荷兰东印度公司条约', 'evt.treaty', 1747, 1747, [(PER, 'party', 'phase'), (VOC, 'party', '')],
   'Sultan Muzaffar Riayat Shah III, then holding only Upper Perak after the Bugis and some chiefs had ousted him (1743), signed a treaty with Commissioner Ary Verbrugge recognising the Dutch monopoly of the tin trade and allowing a new Dutch fort on the Perak river (enwiki "Perak"). Named by its content.',
   '武吉斯人与部分首领逐之（1743年）后仅据上霹雳之慕查法沙三世苏丹，与专员阿里·弗吕赫订约，承认荷兰之锡专营并许于霹雳河新建荷兰堡垒（英文维基“霹雳”）。按内容命名。', certainty='probable')
EV['per1826'] = ev('Low\'s treaty with Perak', '罗氏与霹雳之约', 'evt.treaty', 1826, 1826, [(PER, 'party', 'phase'), (UK, 'party', '')],
   'After a small British force thwarted Ligor\'s attempt to conquer Perak, the sultan signed with Captain James Low a treaty ceding the Dindings and Pangkor to the British and undertaking to have no political dealings with Siam, Ligor or Selangor (18 October 1826); the Burney Treaty of the same year bound Siam not to obstruct Perak (enwiki "Perak", "Burney Treaty"). Named by its content.',
   '英国小部队挫败六坤征服霹雳之图后，苏丹与詹姆斯·罗上尉订约，割天定与邦咯予英国，并承诺不与暹罗、六坤及雪兰莪有政治往来（1826年10月18日）；同年之伯尼条约约束暹罗不得阻碍霹雳（英文维基“霹雳”“伯尼条约”）。按内容命名。', start_month='10', start_day='18', certainty='probable')
lk('E01330', PER, 'affected', '', 1826, 1826)
EV['larut'] = ev('Larut Wars', '拉律战争', 'evt.civil_war', 1862, 1874, [(PER, 'affected', '')],
   'Four wars between the Chinese secret societies Ghee Hin and Hai San over the tin mines of Larut, entangled with the quarrel of the Perak chiefs over the succession of 1871 (Raja Abdullah against Sultan Ismail); they led to the Pangkor Treaty (enwiki "Larut Wars"). The enwiki name.',
   '义兴与海山两华人私会党争夺拉律锡矿之四次战争，与霹雳首领间1871年继承之争（拉惹阿都拉对依斯迈苏丹）相纠缠；终致邦咯条约（英文维基“拉律战争”）。英文维基名称。', certainty='certain')
EV['pangkor'] = ev('Pangkor Treaty of 1874', '1874年邦咯条约', 'evt.treaty', 1874, 1874, [(PER, 'party', 'end'), (UK, 'party', '')],
   'Signed on 20 January 1874 between Governor Andrew Clarke and the Perak chiefs: Raja Abdullah was recognised as sultan in place of Ismail and accepted a British Resident whose advice had to be asked and acted upon on all questions other than Malay religion and custom (enwiki "Pangkor Treaty of 1874"; WorldStatesmen). The enwiki name.',
   '1874年1月20日总督安德鲁·克拉克与霹雳首领签订：拉惹阿都拉取代依斯迈获承认为苏丹，并接受英国驻扎官，除马来宗教与习俗外一切事务须征询并依其意见行事（英文维基“1874年邦咯条约”；WorldStatesmen）。英文维基名称。', start_month='1', start_day='20', src='enwiki;worldstatesmen_malay', certainty='certain')
# Selangor
EV['sel1766'] = ev('Installation of Sultan Salehuddin of Selangor', '雪兰莪沙拉胡丁苏丹之册立', 'evt.independence', 1766, 1766, [(SEL, 'party', 'start'), (PER, 'party', '')],
   'To remove Selangor from the Johor empire, Raja Lumu sought recognition from Sultan Mahmud Shah of Perak, who installed him as the first Sultan of Selangor in November 1766 with the regnal name Salehuddin Shah (enwiki "Sultan of Selangor"; zhwiki: invested by the sultan of Perak in 1766). Named by its content.',
   '拉惹鲁姆为使雪兰莪脱离柔佛帝国，请霹雳马末沙苏丹承认，后者于1766年11月立其为首任雪兰莪苏丹，号沙拉胡丁沙（英文维基“雪兰莪苏丹”；中文维基：1766年由霹雳苏丹册封）。按内容命名。', certainty='probable')
EV['dutchsel'] = ev('Dutch–Selangor war (1784–1786)', '荷兰—雪兰莪战争（1784—1786年）', 'evt.war', 1784, 1786, [(SEL, 'party', 'phase'), (VOC, 'party', ''), (PAH, 'party', '')],
   'In the Riau War the Dutch under Dirk van Hogendorp, with Siak\'s forces, took Kuala Selangor (July–August 1784) and built Fort Altingsburg; Sultan Ibrahim, sheltered in Pahang, retook it with Pahang\'s help (June–July 1785), withstood a blockade, and was restored by treaty (29 July 1786) (enwiki "Dutch–Selangor war (1784–1786)"; RoyalArk). The enwiki name.',
   '廖内战争中，荷兰范·霍亨多普率军偕锡亚克兵攻取瓜拉雪兰莪（1784年7—8月）并筑阿尔廷斯堡；避居彭亨之依布拉欣苏丹得彭亨之助收复之（1785年6—7月），顶住封锁，依约复位（1786年7月29日）（英文维基“荷兰—雪兰莪战争（1784—1786年）”；RoyalArk）。英文维基名称。', src='enwiki;royalark_selangor', certainty='probable')
EV['sel1825'] = ev('Anglo-Selangor treaty of 1825', '1825年英国—雪兰莪条约', 'evt.treaty', 1825, 1825, [(SEL, 'party', ''), (UK, 'party', '')],
   'Sultan Ibrahim signed a treaty of friendship and peace with the East India Company (John Anderson, August 1825): Selangor would not interfere in Perak, the border was fixed and Raja Hasan withdrawn from Perak (enwiki "Perak"). Named by its content.',
   '依布拉欣苏丹与东印度公司（约翰·安德森，1825年8月）订友好和平约：雪兰莪不干预霹雳，划定边界，并撤拉惹哈山出霹雳（英文维基“霹雳”）。按内容命名。', certainty='probable')
EV['klang'] = ev('Klang War', '巴生战争', 'evt.civil_war', 1867, 1874, [(SEL, 'affected', ''), (PAH, 'party', '')],
   'A civil war in Selangor between Raja Abdullah and Raja Mahdi over Klang and its tin revenue, joined by Tengku Kudin, the sultan\'s viceroy, and the Chinese factions; Pahang\'s forces fought for Tengku Kudin and took part in the capture of Kuala Lumpur (1873) (enwiki "Klang War", "Pahang Kingdom"). The enwiki name.',
   '雪兰莪拉惹阿都拉与拉惹马赫迪争夺巴生及其锡税之内战，苏丹之摄政东姑古丁与华人派系卷入；彭亨军助东姑古丁并参与攻取吉隆坡（1873年）（英文维基“巴生战争”“彭亨王国”）。英文维基名称。', certainty='certain')
EV['sel1874'] = ev('British Residency in Selangor', '英国于雪兰莪设驻扎官', 'evt.treaty', 1874, 1874, [(SEL, 'party', 'end'), (UK, 'party', '')],
   'After the Klang War Sultan Abdul Samad accepted a British Resident (James Guthrie Davidson), a system that let the British govern while the sultan remained the apparent ruler (enwiki "Selangor"; WorldStatesmen: British protectorate October 1874). Named by its content.',
   '巴生战争后阿都沙末苏丹接受英国驻扎官（詹姆斯·戴维森），此制使英国施政而苏丹仍为名义统治者（英文维基“雪兰莪”；WorldStatesmen：1874年10月为英国保护国）。按内容命名。', src='enwiki;worldstatesmen_malay', certainty='certain')
# Terengganu and Kelantan
EV['trg1764'] = ev('Terengganu\'s war on Kelantan (1764)', '登嘉楼攻吉兰丹（1764年）', 'evt.war', 1764, 1764, [(TRG, 'party', ''), (KEL, 'party', 'start')],
   'Sultan Mansur of Terengganu extended his power over a weakened and divided Kelantan, sealed by the marriage of his son to the daughter of its ruler; Long Yunus took the throne of Kelantan with Terengganu\'s backing (enwiki "Terengganu", "Kelantan"). Named by its content.',
   '登嘉楼满速沙苏丹将势力伸向衰弱分裂之吉兰丹，以其子娶吉兰丹君主之女为固；隆尤努斯在登嘉楼支持下登吉兰丹王位（英文维基“登嘉楼”“吉兰丹”）。按内容命名。', certainty='probable')
EV['kel1795'] = ev('Terengganu\'s installation of Tengku Muhammad in Kelantan', '登嘉楼立登姑穆罕默德为吉兰丹王', 'evt.succession', 1795, 1795, [(KEL, 'affected', 'end'), (TRG, 'party', '')],
   'On the death of Long Yunus, Sultan Mansur of Terengganu placed his own son Tengku Muhammad, Long Yunus\'s son-in-law, on the throne of Kelantan, against Long Yunus\'s sons (enwiki "Kelantan"; WorldStatesmen: under Terengganu rule 1795–1800). Named by its content.',
   '隆尤努斯卒，登嘉楼满速沙苏丹立己子、隆尤努斯之婿登姑穆罕默德为吉兰丹王，不顾隆尤努斯诸子（英文维基“吉兰丹”；WorldStatesmen：1795—1800年受登嘉楼统治）。按内容命名。', src='enwiki;worldstatesmen_malay', certainty='probable')
EV['kel1800'] = ev('Kelantan–Terengganu war (1795–1800)', '吉兰丹—登嘉楼战争（1795—1800年）', 'evt.war', 1795, 1800, [(KEL, 'party', 'start'), (TRG, 'party', '')],
   'Long Muhammad, eldest son of Long Yunus, made war on Terengganu\'s faction and defeated it in 1800, ruling Kelantan as Sultan Muhammad I (enwiki "Kelantan"). Named by its content.',
   '隆尤努斯长子隆穆罕默德与登嘉楼一派交战，1800年败之，以穆罕默德一世苏丹统治吉兰丹（英文维基“吉兰丹”）。按内容命名。', certainty='probable')
EV['kelcivil'] = ev('Kelantan civil war (1838–1839)', '吉兰丹内战（1838—1839年）', 'evt.civil_war', 1838, 1839, [(KEL, 'affected', ''), (RAT, 'party', '')],
   'Sultan Muhammad II fought his kinsman Tuan Besar over the throne; Siam intervened and confirmed Muhammad II in Kelantan, while his rival was later given the rule of Patani (1842) (enwiki "Kelantan", "Patani Kingdom"). Named by its content.',
   '穆罕默德二世苏丹与其族人端·勃沙争位；暹罗干预，确认穆罕默德二世治吉兰丹，其对手后得治北大年（1842年）（英文维基“吉兰丹”“北大年王国”）。按内容命名。', certainty='probable')
EV['kel1902'] = ev('Siamese–Kelantan treaty of 1902', '1902年暹罗—吉兰丹条约', 'evt.treaty', 1902, 1902, [(KEL, 'party', 'end' if A3 else ''), (RAT, 'party', ''), (UK, 'affected', '')],
   'After the Anglo-Siamese declaration of 6 October 1902 on Kelantan and Terengganu, the raja of Kelantan sealed an agreement with Siam accepting an adviser appointed by Siam (W. A. Graham, from 1903) whose advice was to be followed in internal affairs; Terengganu refused it (Kobkua 1984; EB 1911; enwiki "Kelantan rebellion"). Named by its content.',
   '英暹1902年10月6日就吉兰丹与登嘉楼之宣言后，吉兰丹王与暹罗订约，接受暹罗所任之顾问（W. A. 格雷厄姆，1903年起），内政须遵其意见；登嘉楼拒之（Kobkua 1984；大英百科1911年版；英文维基“吉兰丹起义”）。按内容命名。', src='kobkua1984;eb1911_kelantan;enwiki', certainty='certain')
lk('E01335', TRG, 'affected', 'end', 1909, 1909)
lk('E01335', KEL, 'affected', 'end', 1909, 1909)
# Pahang and Johor
EV['pah1853'] = ev('Pahang\'s renunciation of Johor-Riau', '彭亨弃柔佛—廖内之宗主', 'evt.independence', 1853, 1853, [(PAH, 'party', 'start' if not A5 else '')],
   'The Raja Bendahara Tun Ali renounced his allegiance to the sultan of Johor-Riau, confined by the Anglo-Dutch Treaty to the Dutch sphere, and became the independent ruler of Pahang (enwiki "Pahang Kingdom"; WorldStatesmen; Cliopatria counts Pahang from 1853). Named by its content.',
   '盘陀诃罗王敦阿里弃对为英荷条约所限于荷兰势力范围之柔佛—廖内苏丹之效忠，成为彭亨之独立君主（英文维基“彭亨王国”；WorldStatesmen；Cliopatria自1853年计彭亨）。按内容命名。', src='enwiki;worldstatesmen_malay', certainty='probable')
EV['pahcivil'] = ev('Pahang Civil War', '彭亨内战', 'evt.civil_war', 1857, 1863, [(PAH, 'affected', 'phase'), (TRG, 'party', ''), (JTM, 'party', ''), (RAT, 'party', '')],
   'On the death of Tun Ali, his sons Tun Mutahir, backed by the Temenggong of Johor and the Straits government, and Wan Ahmad, backed by Terengganu and Siam, fought over Pahang; Siamese vessels sent to Wan Ahmad were routed by British warships (1862), and Wan Ahmad took Pekan and drove out his brother (1863) (enwiki "Pahang Civil War", "Pahang Kingdom", "Abu Bakar of Johor"). The enwiki name.',
   '敦阿里卒，其子敦莫哈末·达希（得柔佛天猛公与海峡殖民地支持）与旺阿末（得登嘉楼与暹罗支持）争夺彭亨；遣援旺阿末之暹罗船为英舰所败（1862年），旺阿末取北根逐其兄（1863年）（英文维基“彭亨内战”“彭亨王国”“柔佛阿布·巴卡”）。英文维基名称。', certainty='certain')
EV['pah1887'] = ev('Pahang–British treaty of 1887', '1887年彭亨—英国条约', 'evt.treaty', 1887, 1887, [(PAH, 'party', 'end'), (UK, 'party', '')],
   'On 8 October 1887 Sultan Ahmad signed a treaty accepting a British agent (Hugh Clifford) and British control of Pahang\'s external affairs; in August 1888 he was compelled to ask for a British Resident (Rodger, October 1888) (britishempire.co.uk; Harper; enwiki "Pahang Uprising"). Named by its content.',
   '1887年10月8日阿末苏丹签约，接受英国代表（休·克利福德）及英国对彭亨对外事务之控制；1888年8月被迫请置英国驻扎官（罗杰，1888年10月）（britishempire.co.uk；哈珀；英文维基“彭亨起义”）。按内容命名。', start_month='10', start_day='8', src='clifford_pahang1887;enwiki', certainty='certain')
EV['joh1855'] = ev('Johor treaty of 1855', '1855年柔佛条约', 'evt.treaty', 1855, 1855, [(JTM, 'party', 'start'), (UK, 'party', '')],
   'On 10 March 1855 Sultan Ali Iskandar and Temenggong Daeng Ibrahim signed a treaty, officiated by Governor Butterworth of the Straits Settlements, by which Ali was recognised as sultan with an allowance and kept Kesang (Muar), and transferred all his powers over the rest of Johor to the Temenggong (enwiki "Temenggong Daeng Ibrahim"). Named by its content.',
   '1855年3月10日阿里·依斯干达苏丹与天猛公达因·依布拉欣在海峡殖民地总督巴特沃思主持下签约：阿里获承认为苏丹并受津贴，保留吉商（麻坡），而将柔佛其余地方之一切权力移交天猛公（英文维基“天猛公达因·依布拉欣”）。按内容命名。', start_month='3', start_day='10', certainty='certain')
EV['jementah'] = ev('Jementah Civil War', '金马士内战', 'evt.civil_war', 1879, 1879, [(JTM, 'party', '')],
   'After the death of Sultan Ali (1877) Abu Bakar took over Kesang (Muar); Ali\'s son Tengku Alam and the Muar chiefs rose against him and were defeated at Jementah (1879) (enwiki "Abu Bakar of Johor", "Jementah Civil War"). The enwiki name.',
   '阿里苏丹卒（1877年）后阿布·巴卡接管吉商（麻坡）；阿里之子东姑阿兰与麻坡首领起兵反之，败于金马士（1879年）（英文维基“柔佛阿布·巴卡”“金马士内战”）。英文维基名称。', certainty='probable')
EV['joh1885'] = ev('Johor–British treaty of 1885', '1885年柔佛—英国条约', 'evt.treaty', 1885, 1885, [(JTM, 'party', 'end'), (UK, 'party', '')],
   'Signed in London on 11 December 1885: Britain recognised Abu Bakar as Sultan of Johor and took over Johor\'s foreign relations, with a British agent; Johor kept its internal administration until it accepted a General Adviser in 1914 (enwiki "Abu Bakar of Johor"; WorldStatesmen: British protectorate 11 December 1885). Named by its content.',
   '1885年12月11日于伦敦签订：英国承认阿布·巴卡为柔佛苏丹并接管柔佛之外交，置英国代表；柔佛保有内政至1914年接受总顾问（英文维基“柔佛阿布·巴卡”；WorldStatesmen：1885年12月11日为英国保护国）。按内容命名。', start_month='12', start_day='11', src='enwiki;worldstatesmen_malay', certainty='certain')
# Singora
EV['sin1642'] = ev('Singora\'s declaration of independence', '宋卡宣布独立', 'evt.independence', 1642, 1642, [(SIN, 'party', 'start' if A2 else 'phase'), (AYU, 'affected', '')],
   'After rejecting a Siamese letter of introduction for the VOC envoy van Vliet (February 1642), Sulaiman declared independence from Ayutthaya, took the title Sultan Sulaiman Shah, and walled and fortified the city (enwiki "Sultanate of Singora", after van Vliet\'s journal). Named by its content.',
   '苏莱曼拒绝暹罗为荷兰东印度公司使节范·弗利特所写之介绍信（1642年2月）后，宣布脱离阿瑜陀耶而独立，取苏莱曼沙苏丹之号，筑城设防（英文维基“宋卡苏丹国”，据范·弗利特日记）。按内容命名。', certainty='probable')
EV['sin1680'] = ev('Destruction of Singora', '宋卡之毁', 'evt.siege', 1679, 1680, [(SIN, 'affected', 'end'), (AYU, 'party', '')],
   'Ayutthaya mounted a final offensive in 1679; after a siege of more than six months the city was taken (by a ruse, in one French account) and razed in 1680, ending a war of more than thirty years (enwiki "Sultanate of Singora", after the French company and missionary accounts and La Loubère). Named by its content.',
   '阿瑜陀耶于1679年发动最后攻势；围城逾六月后城陷（法方一说为计取），1680年被夷平，结束逾三十年之战（英文维基“宋卡苏丹国”，据法国公司与传教士记述及拉卢贝尔）。按内容命名。', certainty='probable')

# ------------------------------------------------------------------ 6a. relations
def rel(a, b, t, **kw):
    if a and b and any(int(x['start']) <= kw.get('start', 0) <= int(x['end'] or 9999) for x in d.spans(a)):
        d.add_relation(a, b, t, **kw)
rel(PAT, AYU, 'vassal_of', start=1584, end=1767, certainty='disputed', source=W, note_en='Patani acknowledged Ayutthaya\'s overlordship (Raja Hijau took the title peracau) and sent the bunga mas, with breaks of revolt (1563, 1632–1641, 1688), keeping its own succession (enwiki)', note_zh='北大年承认阿瑜陀耶之宗主（绿后取“帕拉昭”之号）并进金银花，其间有叛（1563、1632—1641、1688年），仍自有继承（英文维基）')
rel(PER, ACE, 'vassal_of', start=1577, end=1620, certainty='disputed', source=W, note_en='Aceh carried off the royal family (1577) and sent back a prince of the house to reign; Perak "fell under the authority" of Aceh (enwiki)', note_zh='亚齐掳王室（1577年）后遣王室王子归国为王；霹雳“落入亚齐之权威”（英文维基）')
rel(TRG, JOH, 'vassal_of', start=1725, end=1784, certainty='disputed', source='enwiki;zhwiki', note_en='Zainal Abidin I installed by the sultan of Johor, which "strongly influenced Terengganu\'s politics through the 18th century" (enwiki); Johor ends 1784 (S133)', note_zh='再纳·阿比丁一世由柔佛苏丹册立，柔佛“于18世纪深刻影响登嘉楼之政治”（英文维基）；柔佛止于1784年（S133）')
rel(TRG, RAT, 'vassal_of', start=1782, end=1909, certainty='probable', source='worldstatesmen_malay;enwiki', note_en='Bunga mas sent to Bangkok from c. 1781 (WorldStatesmen: Thai sovereignty c. 1781–1909); "largely left alone by the authorities in Bangkok" (enwiki)', note_zh='约1781年起向曼谷进金银花（WorldStatesmen：约1781—1909年属泰国主权）；“基本上为曼谷当局所不问”（英文维基）')
rel(KEL, TRG, 'vassal_of', start=1764, end=1795, certainty='disputed', source=W, note_en='Long Yunus enthroned by the regent of Terengganu as Yang di-Pertuan Muda; Mansur of Terengganu\'s power over Kelantan (enwiki)', note_zh='隆尤努斯由登嘉楼摄政立为副王；登嘉楼满速沙对吉兰丹之势力（英文维基）')
rel(KEL, RAT, 'vassal_of', start=1812, end=KEL_E, certainty='probable', source='worldstatesmen_malay;enwiki', note_en='Accepted by Siam as ruler of a separate tributary in 1812; the bunga mas to Bangkok (WorldStatesmen: Thai sovereignty 1812–1909)', note_zh='1812年获暹罗承认为单独纳贡国之君；向曼谷进金银花（WorldStatesmen：1812—1909年属泰国主权）')
rel(PAH, JOH, 'vassal_of', start=1770, end=1784, certainty='disputed', source='worldstatesmen_malay;enwiki', note_en='The Raja Bendahara owed allegiance to the sultan, nominal from his self-rule (WorldStatesmen: nominal suzerainty of Johor 1770–1882); Johor ends 1784 (S133)', note_zh='盘陀诃罗王效忠于苏丹，自其自治起仅属名义（WorldStatesmen：1770—1882年名义上受柔佛宗主）；柔佛止于1784年（S133）')
rel(SIN, AYU, 'vassal_of', start=1605, end=1642, certainty='probable', source=W, note_en='Dato Mogol "vassall to the King of Siam" (English company instructions), paying tribute to Ayutthaya (enwiki)', note_zh='达托·莫戈尔为“暹罗国王之藩属”（英国公司指令），向阿瑜陀耶纳贡（英文维基）')

# ------------------------------------------------------------------ 7. RULERS (enwiki, zhwiki, WorldStatesmen)
def R(rid, src=W, **f):
    d.set_ruler(rid, source=src, **f)
def X_(rid, why):
    d.delete_ruler(rid, reason=why, source=W)
def add(pid, en, zh, s='', e='', title='title.sultan', role='monarch', sp='', ep='', cert='probable', alt_en='', alt_zh='', nen='', nzh='', src=W):
    """Add a ruler row inside the polity's spans: clipped to the span it overlaps, skipped when it lies outside."""
    if pid is None:
        return None
    s_i = int(s) if s != '' else None
    e_i = int(e) if e != '' else None
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    lo_, hi_ = (s_i if s_i is not None else e_i), (e_i if e_i is not None else s_i)
    hit = [(a, b) for a, b in spans_ if lo_ <= b and hi_ >= a and not (hi_ == a and lo_ < a) and not (lo_ == b and hi_ > b)]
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

# --- Patani (enwiki "Patani Kingdom", chronology of rulers)
PL = ('enwiki "Patani Kingdom" (chronology of rulers)', '英文维基“北大年王国”（统治者年表）')
R('R015108', start_precision='circa', certainty='disputed', alt_name_en='Phaya Tu Nakpa', alt_name_zh='帕耶·杜·纳帕', note_en=PL[0] + ': Raja Intera, Phaya Tu Nakpa or Mahmud Shah, d. 1530?; the first ruler to convert to Islam; other rulers must have preceded him', note_zh=PL[1] + '：拉惹因德拉、帕耶·杜·纳帕或马哈茂德·沙，约卒于1530年；首位皈依伊斯兰教之君；其前当另有君主')
R('R015109', name_en='Mudhaffar Shah', name_zh='穆扎法沙', certainty='probable', note_en=PL[0] + ': 1530–1564; attacked Ayutthaya (1563) and died on the way back', note_zh=PL[1] + '：1530—1564年；攻阿瑜陀耶（1563年），归途中卒')
R('R015110', name_en='Manzur Shah', name_zh='曼苏尔沙', certainty='probable', note_en=PL[0] + ': 1564–1572; brother of Mudhaffar Shah', note_zh=PL[1] + '：1564—1572年；穆扎法沙之弟')
R('R015111', certainty='probable', note_en=PL[0] + ': 1572–1573; son of Mudhaffar Shah, murdered with his regent Raja Aisyah', note_zh=PL[1] + '：1572—1573年；穆扎法沙之子，与摄政拉惹艾莎同遭杀害')
R('R015112', name_en='Bahdur', name_zh='巴赫杜尔', certainty='probable', note_en=PL[0] + ': 1573–1584; son of Manzur Shah, murdered by his half-brother', note_zh=PL[1] + '：1573—1584年；曼苏尔沙之子，为其异母兄弟所杀')
R('R015113', title_id='title.queen', name_en='Raja Hijau', name_zh='绿后', alt_name_en='Ratu Hijau', alt_name_zh='拉都希贾乌', certainty='certain', note_en=PL[0] + ': 1584 – 28 August 1616; the Green Queen, who took the Siamese title peracau', note_zh=PL[1] + '：1584—1616年8月28日；绿后，取暹罗之“帕拉昭”号')
R('R015114', title_id='title.queen', name_en='Raja Biru', name_zh='蓝后', alt_name_en='Ratu Biru', alt_name_zh='拉都比鲁', certainty='probable', note_en=PL[0] + ': 1616–1624; sister of Raja Hijau; incorporated Kelantan', note_zh=PL[1] + '：1616—1624年；绿后之妹；并吉兰丹')
R('R015115', title_id='title.queen', name_en='Raja Ungu', name_zh='紫后', alt_name_en='Ratu Ungu', alt_name_zh='拉都乌古', certainty='probable', note_en=PL[0] + ': 1624–1635 (the article\'s text gives her death in 1634); broke with Siam', note_zh=PL[1] + '：1624—1635年（条目正文作1634年卒）；与暹罗决裂')
R('R015116', title_id='title.queen', name_en='Raja Kuning', name_zh='黄后', alt_name_en='Ratu Kuning', alt_name_zh='拉都古宁', certainty='disputed', note_en=PL[0] + ': 1635–1651; deposed by the raja of Kelantan (Kelantanese sources; the date of the end of her reign is disputed)', note_zh=PL[1] + '：1635—1651年；为吉兰丹王所废（吉兰丹史料；其在位终年有争议）')
R('R015117', title_id='title.raja', name_en='Raja Bakal', name_zh='拉惹巴卡尔', certainty='probable', note_en=PL[0] + ': 1651–1670; son of Raja Sakti I of Kelantan', note_zh=PL[1] + '：1651—1670年；吉兰丹拉惹萨克蒂一世之子')
R('R015118', title_id='title.queen', name_en='Raja Mas Kelantan', name_zh='马斯吉兰丹', certainty='disputed', note_en=PL[0] + ': 1670–1698; a king in Teeuw and Wyatt, a queen (Raja Bakal\'s widow) in al-Fatani', note_zh=PL[1] + '：1670—1698年；蒂乌与怀亚特以为男王，法塔尼以为女王（巴卡尔之遗孀）')
R('R015119', title_id='title.queen', name_en='Raja Mas Chayam', name_zh='马斯查亚姆', certainty='disputed', note_en=PL[0] + ': 1698–1702 (first reign)', note_zh=PL[1] + '：1698—1702年（首次在位）')
R('R015120', title_id='title.queen', name_en='Raja Dewi', name_zh='拉惹德维', certainty='disputed', note_en=PL[0] + ': 1702–1711', note_zh=PL[1] + '：1702—1711年')
R('R015121', title_id='title.queen', name_en='Raja Mas Chayam', name_zh='马斯查亚姆', certainty='disputed', note_en=PL[0] + ': 1716–1718 (second reign)', note_zh=PL[1] + '：1716—1718年（再次在位）')
R('R015122', title_id='title.raja', name_en='Raja Bendang Badan', name_zh='拉惹本当巴丹', start='1718', certainty='disputed', note_en=PL[0] + ': 1716–1720, or before 1715; afterwards raja of Kelantan (1715–1733); dated here from the end of Mas Chayam\'s second reign', note_zh=PL[1] + '：1716—1720年，或1715年以前；后为吉兰丹王（1715—1733年）；此处自马斯查亚姆再次在位结束起算')
R('R015123', title_id='title.raja', name_en='Raja Laksamana Dajang', name_zh='拉惹拉克萨马纳·达扬', certainty='disputed', note_en=PL[0] + ': 1720–1721 (al-Fatani gives no dates)', note_zh=PL[1] + '：1720—1721年（法塔尼未给年代）')
R('R015124', title_id='title.raja', name_en='Raja Alung Yunus', name_zh='拉惹阿隆尤努斯', certainty='disputed', note_en=PL[0] + ': 1728–1729, or 1718–1729', note_zh=PL[1] + '：1728—1729年，或1718—1729年')
R('R015125', title_id='title.raja', name_en='Raja Yunus', name_zh='拉惹尤努斯', certainty='disputed', note_en=PL[0] + ': 1729–1749', note_zh=PL[1] + '：1729—1749年')
R('R015126', title_id='title.raja', name_en='Raja Long Nuh', name_zh='拉惹隆努', certainty='disputed', note_en=PL[0] + ': 1749–1771', note_zh=PL[1] + '：1749—1771年')
R('R015127', certainty='probable', note_en=PL[0] + ': 1771–1785; killed in the Siamese conquest (1786)', note_zh=PL[1] + '：1771—1785年；死于暹罗之征服（1786年）')
# --- Negeri Sembilan (WorldStatesmen; enwiki "Yang di-Pertuan Besar of Negeri Sembilan")
NL_ = ('WorldStatesmen "Malay States" (Negeri Sembilan); enwiki "Yang di-Pertuan Besar of Negeri Sembilan"', 'WorldStatesmen“马来诸邦”（森美兰）；英文维基“森美兰严端”')
R('R023678', src='enwiki;worldstatesmen_malay', certainty='probable', alt_name_en='Raja Mahmud', alt_name_zh='拉惹马哈茂德', note_en=NL_[0] + ': 1773–1795; a grandson of Sultan Alif II of Pagaruyung, installed at Penajis in Rembau', note_zh=NL_[1] + '：1773—1795年；帕加鲁容阿利夫二世苏丹之孙，于林茂柏那吉就任')
R('R023679', src='enwiki;worldstatesmen_malay', certainty='probable', note_en=NL_[0] + ': 1795–1808; sent from Pagaruyung', note_zh=NL_[1] + '：1795—1808年；来自帕加鲁容')
R('R023680', src='enwiki;worldstatesmen_malay', certainty='probable', alt_name_en='Raja Lenggang Laut', alt_name_zh='拉惹棱岸·劳特', note_en=NL_[0] + ': 1808–1824', note_zh=NL_[1] + '：1808—1824年')
R('R023681', src='enwiki;worldstatesmen_malay', name_en='Raja Radin', name_zh='拉惹拉丁', start='1836', end='1861', certainty='probable', note_en=NL_[0] + ': third reign 1836–1861 (WorldStatesmen; the legacy row gave 1824–1861); first reign 1824, second 1831–1833', note_zh=NL_[1] + '：第三次在位1836—1861年（WorldStatesmen；旧行作1824—1861年）；首次1824年，再次1831—1833年')
add(NSM, 'Raja Radin', '拉惹拉丁', 1824, 1826, title='title.yamtuan_besar', cert='disputed', nen=NL_[0] + ': first reign 1824 (WorldStatesmen; Raja Kerjan regent 1824–1826)', nzh=NL_[1] + '：首次在位1824年（WorldStatesmen；拉惹克尔占1824—1826年摄政）', src='worldstatesmen_malay')
add(NSM, 'Raja Labuh', '拉惹拉布', 1826, 1831, title='title.yamtuan_besar', cert='disputed', alt_en='Yamtuan Sati', alt_zh='严端萨蒂', nen=NL_[0] + ': 1826 – 30 November 1831; sent from Pagaruyung', nzh=NL_[1] + '：1826—1831年11月30日；来自帕加鲁容', src='worldstatesmen_malay')
add(NSM, 'Raja Radin', '拉惹拉丁', 1831, 1833, title='title.yamtuan_besar', cert='disputed', nen=NL_[0] + ': second reign 30 November 1831 – 1833', nzh=NL_[1] + '：再次在位1831年11月30日—1833年', src='worldstatesmen_malay')
add(NSM, 'Raja Ali', '拉惹阿里', 1833, 1836, title='title.yamtuan_besar', cert='disputed', nen=NL_[0] + ': 1833–1836; Raja Ali bin Daeng Alampaki, of Bugis descent', nzh=NL_[1] + '：1833—1836年；拉惹阿里·宾·达因·阿兰巴基，武吉斯后裔', src='worldstatesmen_malay')
R('R023682', src='enwiki;worldstatesmen_malay', certainty='probable', alt_name_en='Yamtuan Ulin', alt_name_zh='严端乌林', note_en=NL_[0] + ': 1861–1869 (WorldStatesmen: Yamtuan Ulin)', note_zh=NL_[1] + '：1861—1869年（WorldStatesmen作严端乌林）')
R('R023683', src='enwiki;worldstatesmen_malay', start='1869', certainty='probable', note_en=NL_[0] + ': 1869–1888 (Tuanku Ampuan Intan regent 1869–1872; the legacy row began in 1872); fled to Johor after Bukit Putus', note_zh=NL_[1] + '：1869—1888年（端姑安邦殷丹1869—1872年摄政；旧行自1872年起）；武吉布突之战后逃往柔佛')
# --- Perak (enwiki "Sultan of Perak"; zhwiki "霹雳州苏丹"; WorldStatesmen from 1654)
PEL = ('enwiki "Sultan of Perak" (list); zhwiki "霹雳州苏丹"', '英文维基“霹雳苏丹”（列表）；中文维基“霹雳州苏丹”')
for en, zh, s, e, cert, nen, nzh in [
        ('Muzaffar Shah I', '慕查法沙一世', 1528, 1549, 'probable', '1528–1549; son of Mahmud Shah of Malacca', '1528—1549年；马六甲马哈茂德沙之子'),
        ('Mansur Shah I', '满速沙一世', 1549, 1577, 'probable', '1549–1577; disappeared, reportedly carried off by Aceh', '1549—1577年；失踪，传为亚齐所掳'),
        ('Ahmad Tajuddin Shah', '阿末·塔祖丁沙', 1577, 1584, 'probable', '1577–1584; sent from Aceh by his brother, the sultan of Aceh', '1577—1584年；由其兄亚齐苏丹自亚齐遣归'),
        ('Tajul Ariffin Shah', '塔祖·阿里芬沙', 1584, 1594, 'probable', '1584–1594', '1584—1594年'),
        ('Alauddin Shah', '阿拉乌丁沙', 1594, 1603, 'probable', '1594–1603', '1594—1603年'),
        ('Mukaddam Shah', '慕卡丹沙', 1603, 1619, 'probable', '1603–1619', '1603—1619年'),
        ('Mansur Shah II', '满速沙二世', 1619, 1627, 'disputed', '1619–1627; the Acehnese conquest of 1620 fell in his reign', '1619—1627年；1620年亚齐之征服在其在位时'),
        ('Mahmud Shah I', '马末沙一世', 1627, 1630, 'probable', '1627–1630; under Aceh', '1627—1630年；在亚齐之下'),
        ('Salehuddin Shah', '沙拉胡丁沙', 1630, 1636, 'probable', '1630–1635/1636; the last of the male Malacca line', '1630—1635/1636年；马六甲男系之末'),
        ('Muzaffar Shah II', '慕查法沙二世', 1636, 1653, 'probable', '1636 – 15 December 1653; Raja Sulong of the Siak-Perak line, sent by Iskandar Thani of Aceh; a great-grandson-in-law of Mansur Shah I (zhwiki)', '1636—1653年12月15日；锡亚克—霹雳支之拉惹苏隆，由亚齐伊斯干达·塔尼遣立；满速沙一世之外曾孙女婿（中文维基）'),
        ('Mahmud Iskandar Shah', '马末·依斯干达沙', 1653, 1720, 'probable', '1653/1654–1720 (WorldStatesmen: from 1654, with Sultana Taj ul-Alam regent to 1675)', '1653/1654—1720年（WorldStatesmen：自1654年，塔朱·阿拉姆女苏丹摄政至1675年）'),
        ('Alauddin Mughayat Shah', '阿拉乌丁·慕哈亚沙', 1720, 1728, 'probable', '1720–1728', '1720—1728年'),
        ('Muzaffar Riayat Shah III', '慕查法沙三世', 1728, 1742, 'probable', '1728–1742 (first reign; WorldStatesmen, zhwiki); enwiki: ruled Upper Perak 1728–1752', '1728—1742年（首次在位；WorldStatesmen、中文维基）；英文维基：1728—1752年治上霹雳'),
        ('Muhammad Shah', '莫哈末沙', 1742, 1750, 'disputed', '1742–1750 (WorldStatesmen, zhwiki); enwiki: ruled Lower Perak 1744–1750', '1742—1750年（WorldStatesmen、中文维基）；英文维基：1744—1750年治下霹雳'),
        ('Muzaffar Riayat Shah III', '慕查法沙三世', 1750, 1754, 'probable', '1750 – 30 August 1754 (second reign)', '1750—1754年8月30日（再次在位）'),
        ('Iskandar Zulkarnain', '依斯干达·茹卡纳因沙', 1754, 1765, 'probable', '30 August 1754 – 14 July 1765 (enwiki from 1752)', '1754年8月30日—1765年7月14日（英文维基自1752年）'),
        ('Mahmud Shah II', '马末沙二世', 1765, 1773, 'probable', '14 July 1765 – 17 June 1773', '1765年7月14日—1773年6月17日'),
        ('Alauddin Mansur Shah Iskandar Muda', '阿拉乌丁·满速沙', 1773, 1792, 'probable', '17 June 1773 – September 1792 (WorldStatesmen, zhwiki; Ahmaddin regent from 1786; enwiki ends his reign in 1786)', '1773年6月17日—1792年9月（WorldStatesmen、中文维基；阿莫都丁自1786年摄政；英文维基止于1786年）'),
        ('Ahmaddin Shah', '阿莫都丁沙', 1792, 1806, 'probable', 'September 1792 – 1806 (regent from 1786)', '1792年9月—1806年（自1786年摄政）'),
        ('Abdul Malik Mansur Shah', '阿都-马列沙', 1806, 1825, 'probable', '1806 – 18 August 1825', '1806—1825年8月18日'),
        ('Abdullah Muazzam Shah', '阿都拉·慕阿占沙', 1825, 1830, 'probable', '18 August 1825 – 20 December 1830', '1825年8月18日—1830年12月20日'),
        ('Shahabuddin Riayat Shah', '沙哈布丁沙', 1830, 1851, 'probable', '20 December 1830 – 1851', '1830年12月20日—1851年'),
        ('Abdullah Muhammad Shah I', '阿都拉·莫哈末沙一世', 1851, 1857, 'probable', '1851–1857', '1851—1857年'),
        ('Jaafar Safiuddin Muazzam Shah', '查化·沙菲乌丁沙', 1857, 1865, 'probable', '1857 – 20 March 1865', '1857—1865年3月20日'),
        ('Ali al-Mukammal Inayat Shah', '阿里·慕卡末沙', 1865, 1871, 'probable', '20 March 1865 – 25 May 1871', '1865年3月20日—1871年5月25日'),
        ('Ismail Muabidin Riayat Shah', '依斯迈·慕阿比丁沙', 1871, 1874, 'probable', '26 May 1871 – 20 January 1874; chosen by the chiefs over the Raja Muda Abdullah; set aside by the Pangkor Treaty', '1871年5月26日—1874年1月20日；诸首领舍拉惹慕达阿都拉而立之；为邦咯条约所废')]:
    add(PER, en, zh, s, e, cert=cert, nen=PEL[0] + ': ' + nen, nzh=PEL[1] + '：' + nzh, src='enwiki;zhwiki;worldstatesmen_malay' if s >= 1654 else 'enwiki;zhwiki')
add(PER, 'Abdullah Muhammad Shah II', '阿都拉·莫哈末沙二世', 1871, 1874, role='rival_claimant', cert='probable', alt_en='Raja Abdullah', alt_zh='拉惹阿都拉',
    nen=PEL[0] + ': the Raja Muda, passed over in 1871, who claimed the throne and was recognised by the British at Pangkor (20 January 1874; sultan to 1876)', nzh=PEL[1] + '：拉惹慕达，1871年被越过，争位并于邦咯获英国承认（1874年1月20日；苏丹至1876年）', src='enwiki;zhwiki;worldstatesmen_malay')
# --- Selangor (enwiki "Sultan of Selangor"; zhwiki "雪兰莪苏丹"; WorldStatesmen)
SLL = ('enwiki "Sultan of Selangor"; zhwiki "雪兰莪苏丹"; WorldStatesmen', '英文维基“雪兰莪苏丹”；中文维基“雪兰莪苏丹”；WorldStatesmen')
add(SEL, 'Salehuddin Shah', '沙拉胡丁沙', 1766, 1778, alt_en='Raja Lumu', alt_zh='拉惹鲁姆', nen=SLL[0] + ': 1766–1778; Yamtuan of Selangor from 1743, installed as sultan by Perak (November 1766)', nzh=SLL[1] + '：1766—1778年；1743年起为雪兰莪严端，1766年11月为霹雳册立为苏丹', src='enwiki;zhwiki;worldstatesmen_malay')
add(SEL, 'Ibrahim Shah', '依布拉欣沙', 1778, 1826, nen=SLL[0] + ': 1778 – 27 October 1826; driven out by the Dutch (1784–1785), during which they installed a regent', nzh=SLL[1] + '：1778—1826年10月27日；为荷兰所逐（1784—1785年），其间荷兰立摄政', src='enwiki;zhwiki;worldstatesmen_malay')
add(SEL, 'Muhammad Shah', '莫哈末沙', 1826, 1857, nen=SLL[0] + ': 27 October 1826 – 6 January 1857', nzh=SLL[1] + '：1826年10月27日—1857年1月6日', src='enwiki;zhwiki;worldstatesmen_malay')
add(SEL, 'Abdul Samad', '阿都沙末', 1857, 1898, nen=SLL[0] + ': 6 January 1857 – 6 February 1898 (Raja Mahmud regent to 1859)', nzh=SLL[1] + '：1857年1月6日—1898年2月6日（拉惹马末摄政至1859年）', src='enwiki;zhwiki;worldstatesmen_malay')
# --- Terengganu (WorldStatesmen; zhwiki "登嘉楼苏丹"; enwiki "Sultan of Terengganu")
TLL = ('WorldStatesmen; zhwiki "登嘉楼苏丹"; enwiki "Sultan of Terengganu"', 'WorldStatesmen；中文维基“登嘉楼苏丹”；英文维基“登嘉楼苏丹”')
for en, zh, s, e, cert, sp, nen, nzh in [
        ('Zainal Abidin I', '再纳·阿比丁一世', 1725, 1733, 'probable', 'circa', 'c. 1725 – 7 March 1733 (enwiki 1722–1741); installed under Johor', '约1725—1733年3月7日（英文维基1722—1741年）；于柔佛之下即位'),
        ('Mansur Riayat Shah I', '满速沙一世', 1733, 1793, 'probable', '', '7 March 1733 – 26 January 1793 (Engku Tanang Wangsa regent to 1741; enwiki from 1741)', '1733年3月7日—1793年1月26日（恩古·塔南·旺沙摄政至1741年；英文维基自1741年）'),
        ('Zainal Abidin II', '再纳·阿比丁二世', 1793, 1808, 'probable', '', '26 January 1793 – 23 October 1808', '1793年1月26日—1808年10月23日'),
        ('Ahmad Shah I', '阿末沙一世', 1808, 1830, 'probable', '', '23 October 1808 – 4 July 1830', '1808年10月23日—1830年7月4日'),
        ('Abdul Rahman', '阿都-拉曼', 1830, 1831, 'probable', '', '4 July 1830 – 30/31 January 1831 (regent from 1826)', '1830年7月4日—1831年1月30/31日（1826年起摄政）'),
        ('Daud', '达勿', 1831, 1831, 'disputed', '', '1831, about three months', '1831年，约三个月'),
        ('Umar', '乌玛', 1831, 1831, 'disputed', '', '1831, first reign, jointly with Mansur II', '1831年，首次在位，与满速沙二世共治'),
        ('Mansur Shah II', '满速沙二世', 1831, 1837, 'probable', '', '31 January 1831 – 8 March 1837', '1831年1月31日—1837年3月8日'),
        ('Muhammad Shah I', '莫哈末沙一世', 1837, 1839, 'probable', '', '8 March 1837 – 4 November 1839; deposed by Umar', '1837年3月8日—1839年11月4日；为乌玛所废'),
        ('Umar', '乌玛', 1839, 1876, 'probable', '', '4 November 1839 – 11 April 1876 (second reign)', '1839年11月4日—1876年4月11日（再次在位）'),
        ('Mahmud Mustafa Shah', '马末·慕斯达法沙', 1876, 1877, 'probable', '', '11 April 1876 – 16 January 1877; deposed', '1876年4月11日—1877年1月16日；被废'),
        ('Ahmad Muazzam Shah II', '阿末沙二世', 1877, 1881, 'probable', '', '16 January 1877 – 18 December 1881 (regent from 1876)', '1877年1月16日—1881年12月18日（1876年起摄政）'),
        ('Zainal Abidin III', '再纳·阿比丁三世', 1881, 1918, 'probable', '', '18 December 1881 – 25 November 1918; refused the Siamese adviser (1902)', '1881年12月18日—1918年11月25日；拒暹罗顾问（1902年）')]:
    add(TRG, en, zh, s, e, sp=sp, cert=cert, nen=TLL[0] + ': ' + nen, nzh=TLL[1] + '：' + nzh, src='enwiki;zhwiki;worldstatesmen_malay')
# --- Kelantan (WorldStatesmen; enwiki "Sultan of Kelantan", "Kelantan")
KLL = ('WorldStatesmen; enwiki "Sultan of Kelantan" and "Kelantan"', 'WorldStatesmen；英文维基“吉兰丹苏丹”与“吉兰丹”')
for en, zh, s, e, title, sp, nen, nzh in [
        ('Long Yunus', '隆尤努斯', 1764, 1795, 'title.raja', 'circa', 'July 1763/1764 – 15 July 1795; seized the throne from the raja of Kubang Labu', '1763/1764年7月—1795年7月15日；自古邦拉布王夺位'),
        ('Muhammad I', '穆罕默德一世', 1800, 1835, 'title.sultan', '', '1800 – 26 January 1835; Long Muhammad, eldest son of Long Yunus', '1800—1835年1月26日；隆尤努斯长子隆穆罕默德'),
        ('Muhammad II', '穆罕默德二世', 1835, 1886, 'title.sultan', '', '26 January 1835 – 30 October 1886; Long Senik Mulut Merah', '1835年1月26日—1886年10月30日；隆塞尼克·穆鲁特·美拉'),
        ('Ahmad', '阿末', 1886, 1890, 'title.sultan', '', '30 October 1886 – 27 February 1890', '1886年10月30日—1890年2月27日'),
        ('Muhammad III', '穆罕默德三世', 1890, 1891, 'title.sultan', '', '27 February 1890 – 11 May 1891', '1890年2月27日—1891年5月11日'),
        ('Mansur', '满速', 1891, 1899, 'title.sultan', '', '11 May 1891 – 1899/1900', '1891年5月11日—1899/1900年'),
        ('Muhammad IV', '穆罕默德四世', 1899, 1920, 'title.sultan', '', '1899/1900 – 23 December 1920; Raja, sultan from 1911 (WorldStatesmen)', '1899/1900—1920年12月23日；拉惹，1911年起称苏丹（WorldStatesmen）')]:
    add(KEL, en, zh, s, e, title=title, sp=sp, nen=KLL[0] + ': ' + nen, nzh=KLL[1] + '：' + nzh, src='enwiki;worldstatesmen_malay')
# --- Pahang (WorldStatesmen; enwiki "Pahang Kingdom"; zhwiki "彭亨苏丹")
HLL = ('WorldStatesmen (Bendahara); enwiki "Pahang Kingdom"; zhwiki "彭亨苏丹"', 'WorldStatesmen（盘陀诃罗）；英文维基“彭亨王国”；中文维基“彭亨苏丹”')
for en, zh, s, e, cert, nen, nzh in [
        ('Tun Abdul Majid', '敦阿都·马吉', 1770, 1802, 'probable', '1770–1802; the first Raja Bendahara', '1770—1802年；首任盘陀诃罗王'),
        ('Tun Muhammad', '敦莫哈末', 1802, 1803, 'disputed', '1802–1803; appointed by Sultan Mahmud Shah III, drowned on his way from Riau to Pahang', '1802—1803年；马哈茂德沙三世苏丹所任，自廖内赴彭亨途中溺亡'),
        ('Tun Koris', '敦科里斯', 1803, 1806, 'probable', '1803–1806', '1803—1806年'),
        ('Tun Ali', '敦阿里', 1806, 1857, 'probable', '1806–1857 (WorldStatesmen: to October 1858; enwiki: died 1856 or 1857); renounced the sultan of Johor-Riau (1853)', '1806—1857年（WorldStatesmen：至1858年10月；英文维基：1856或1857年卒）；弃柔佛—廖内苏丹之宗主（1853年）'),
        ('Tun Mutahir', '敦莫哈末·达希', 1857, 1863, 'probable', '1857 – 30 May 1863; expelled by Wan Ahmad, died at Kuala Sedili', '1857—1863年5月30日；为旺阿末所逐，卒于瓜拉士地里'),
        ('Wan Koris', '旺科里斯', 1863, 1863, 'disputed', '30 May – 3 June 1863; son of Tun Mutahir', '1863年5月30日—6月3日；敦莫哈末·达希之子'),
        ('Ahmad al-Muazzam Shah', '阿末·慕阿占沙', 1863, 1909, 'probable', '10 June 1863 – 1909; Raja Bendahara Tun Ahmad (Wan Ahmad), sultan from 1881–1882 (proclaimed 12 December 1884; recognised by the Straits government 1887)', '1863年6月10日—1909年；盘陀诃罗王敦阿末（旺阿末），1881—1882年起称苏丹（1884年12月12日宣告；1887年获海峡殖民地承认）')]:
    add(PAH, en, zh, s, e, title='title.bendahara', cert=cert, nen=HLL[0] + ': ' + nen, nzh=HLL[1] + '：' + nzh, src='enwiki;zhwiki;worldstatesmen_malay')
# --- Singora (enwiki "Sultanate of Singora")
GLL = ('enwiki "Sultanate of Singora"', '英文维基“宋卡苏丹国”')
add(SIN, 'Dato Mogol', '达托·莫戈尔', 1605, 1620, title='title.datu', sp='circa', cert='disputed', nen=GLL[0] + ': founder, died 1620; "vassall to the King of Siam"', nzh=GLL[1] + '：创立者，1620年卒；“暹罗国王之藩属”')
add(SIN, 'Sulaiman Shah', '苏莱曼沙', 1620, 1668, cert='probable', nen=GLL[0] + ': 1620–1668; governor under Siam, sultan from his declaration of independence (1642)', nzh=GLL[1] + '：1620—1668年；暹罗下之总督，自宣布独立（1642年）起为苏丹')
add(SIN, 'Mustafa', '穆斯塔法', 1668, 1680, cert='probable', nen=GLL[0] + ': 1668–1680; captured when the city fell', nzh=GLL[1] + '：1668—1680年；城陷时被俘')
# --- Johor (Temenggong) (enwiki; WorldStatesmen)
if A6:
    JLL = ('enwiki "Temenggong Daeng Ibrahim" and "Abu Bakar of Johor"; WorldStatesmen', '英文维基“天猛公达因·依布拉欣”与“柔佛阿布·巴卡”；WorldStatesmen')
    add(JTM, 'Daeng Ibrahim', '达因·依布拉欣', 1855, 1862, title='title.temenggong', cert='certain', nen=JLL[0] + ': Temenggong from 1841 (de facto from 1833), ruler of Johor 10 March 1855 – 31 January 1862', nzh=JLL[1] + '：1841年起为天猛公（1833年起实际），1855年3月10日—1862年1月31日为柔佛统治者', src='enwiki;worldstatesmen_malay')
    add(JTM, 'Abu Bakar', '阿布·巴卡', 1862, 1895, title='title.temenggong', cert='certain', nen=JLL[0] + ': 1 February 1862 – 4 June 1895; Temenggong, Maharaja from 1868, Sultan from 1885 (proclaimed 13 February 1886)', nzh=JLL[1] + '：1862年2月1日—1895年6月4日；天猛公，1868年起为大君，1885年起为苏丹（1886年2月13日宣告）', src='enwiki;worldstatesmen_malay')

# ------------------------------------------------------------------ 8. attributes (§7)
OLD = (PAT, NSM)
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
def malay_set(pid, gov_note, gov_note_zh, eth='eth.malay', eth_note='', eth_note_zh='', gov='gov.mon', cert='probable'):
    s_, e_ = span_of(pid)
    att(pid, 'government_type', gov, '', s_, e_, 'true', gov_note, gov_note_zh, cert)
    att(pid, 'ethnic_group', eth, 'ruling', s_, e_, 'true', eth_note, eth_note_zh, cert)
    att(pid, 'language', 'lang.malay', 'official', s_, e_, 'true', 'Malay in Jawi script for the court, letters and law', '宫廷、书信与法律用爪夷文马来语', 'probable')
    att(pid, 'language', 'lang.arabic', 'liturgical', s_, e_, 'false')
    att(pid, 'religion', 'rel.sunni_islam', 'official', s_, e_, 'true', ISL[0], ISL[1], 'certain')
    return s_, e_
s_, e_ = malay_set(PAT, 'A sultan or raja with the bendahara and the orang kaya; queens reigned 1584–1651 and in the late 17th century', '苏丹或拉惹与宰相及贵族共治；1584—1651年及17世纪末有女王在位')
att(PAT, 'capital', 'place.pattani', 'seat', s_, e_, 'true', 'Patani at Kru Se (Keresik), then the present town', '库塞（克雷西克）之北大年，后为今城', 'probable')
s_, e_ = malay_set(NSM, 'An elected Yang di-Pertuan Besar chosen by the territorial chiefs (penghulu luak, later undang) under the matrilineal adat perpatih', '在母系之“伯巴提习俗”下由诸领主（卢阿克首领，后称乌丹）推选之严端', eth='eth.minangkabau', gov='gov.mon.elective')
att(NSM, 'capital', 'place.seri_menanti', 'seat', s_, e_, 'true', 'Seri Menanti, the Yamtuan\'s seat', '严端之驻地神安池', 'probable')
att(NSM, 'language', 'lang.minangkabau', 'official', s_, e_, 'false', 'Negeri Sembilan Malay, close to Minangkabau, in the adat', '习俗中之森美兰马来语，近米南佳保语', 'disputed')
s_, e_ = malay_set(PER, 'A sultan chosen in rotation among the royal branches by the order of princely titles, with the four, eight and sixteen chiefs (orang besar); the royal seat moved along the Perak river with each reign', '依王子称号之序于诸王支间轮流择立之苏丹，与四大、八大、十六首领共治；王居随各代沿霹雳河迁移')
s_, e_ = malay_set(SEL, 'A sultan with the territorial chiefs of the river districts (Bernam, Kuala Selangor, Klang, Langat, Lukut), largely autonomous from 1826', '苏丹与诸河区（伯南、瓜拉雪兰莪、巴生、冷岳、卢穆）首领共治，1826年后诸区多自主', eth='eth.bugis', eth_note='A Bugis dynasty claiming descent from the rulers of Luwu, over Malay, Bugis and Chinese subjects', eth_note_zh='自称出自卢乌君主之武吉斯王朝，统治马来、武吉斯与华人臣民')
att(SEL, 'capital', 'place.kuala_selangor', 'seat', s_, 1857, 'true', 'Kuala Selangor (Bukit Malawati)', '瓜拉雪兰莪（马拉瓦蒂山）', 'probable')
att(SEL, 'capital', 'place.jugra', 'seat', 1857, e_, 'false', 'Langat (Jugra), Abdul Samad\'s residence', '阿都沙末之驻地冷岳（祖格拉）', 'probable')
s_, e_ = malay_set(TRG, 'A sultan with the great chiefs; an orderly administration under Mansur I praised by European visitors', '苏丹与大首领共治；满速沙一世时行政井然，为欧洲来客所称')
att(TRG, 'capital', 'place.kuala_terengganu', 'seat', s_, e_, 'true', 'Kuala Terengganu', '瓜拉登嘉楼', 'probable')
s_, e_ = malay_set(KEL, 'A raja, sultan from 1800, with princes holding the districts', '拉惹，1800年起为苏丹，诸王子分领各区')
att(KEL, 'capital', 'place.kota_bharu', 'seat', s_, e_, 'true', 'Kota Lama, then Kota Bharu (from 1844)', '哥打拉马，后为哥打巴鲁（1844年起）', 'probable')
s_, e_ = malay_set(PAH, 'A Raja Bendahara, sultan from 1881–1882, with the four, eight and sixteen hereditary territorial nobles (orang besar)', '盘陀诃罗王，1881—1882年起为苏丹，与四大、八大、十六世袭地方贵族共治')
att(PAH, 'capital', 'place.pekan', 'seat', s_, e_, 'true', 'Pekan', '北根', 'probable')
s_, e_ = malay_set(SIN, 'A sultan of a house of Persian or Indo-Persian origin (tradition) over a fortified trading port', '波斯或印度—波斯出身之家族（传说）之苏丹，治设防商港', cert='disputed', eth_note='The ruling house of Persian or Indo-Persian origin in tradition, perhaps a Malay governor\'s line; a Malay, Siamese and Chinese population', eth_note_zh='传说为波斯或印度—波斯出身之王室，或为马来总督一系；马来、暹罗与华人居民')
att(SIN, 'capital', 'place.singora', 'seat', s_, e_, 'true', 'The walled city at Khao Daeng', '考登之城', 'probable')
if A6:
    s_, e_ = malay_set(JTM, 'A Temenggong, Maharaja from 1868, with a council of state and a Western-style civil service; Chinese settlements governed by kangchu under river documents (surat sungai)', '天猛公，1868年起为大君，设国务会议与仿西式文官；华人聚落依“河流文书”由港主治理')
    att(JTM, 'capital', 'place.johor_bahru', 'seat', 1866, e_, 'true', 'Tanjung Puteri (Johor Bahru) from 1866; earlier the house resided at Telok Blangah in British Singapore', '1866年起为丹绒布特里（新山）；此前王室居英属新加坡之直落布兰雅', 'certain')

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
POPS = ('Population: estimate; the peninsular states held at most a few hundred thousand people each (Pahang about 57,000 at the census of 1891; Kelantan about 300,000 c. 1900), far below the 3 M threshold (D).', '人口：估计值；半岛诸国各至多数十万人（彭亨1891年普查约57,000人；吉兰丹约1900年约30万人），远低于300万门槛（D）。')
TABLE = {
    PAT: {1516: (11.9, 0.08, 'Area: Cliopatria\'s Patani Kingdom 11.9 thousand km² (1572–1587).', '面积：Cliopatria之北大年王国11.9千平方公里（1572—1587年）。'),
          1584: (19.8, 0.15, 'Area: Cliopatria 11.3 (1588–1608) and 19.8 thousand km² (1609–1686, with Kelantan incorporated under Raja Biru).', '面积：Cliopatria 11.3（1588—1608年）与19.8千平方公里（1609—1686年，含蓝后所并之吉兰丹）。'),
          1651: (19.5, 0.12, 'Area: Cliopatria 19.8 thousand km² (1609–1686); Kelantan\'s share uncertain.', '面积：Cliopatria 19.8千平方公里（1609—1686年）；吉兰丹部分不确。'),
          1688: (11.5, 0.09, 'Area: estimate; Patani without Kelantan (Cliopatria 19.8 to 1690).', '面积：估计值；不含吉兰丹之北大年（Cliopatria至1690年为19.8）。'),
          1767: (12, 0.1, 'Area: estimate; the Patani coast and interior to the Kelantan border.', '面积：估计值；北大年沿岸与内地至吉兰丹边界。')},
    NSM: {1773: (5.9, 0.04, 'Area: Cliopatria\'s Negeri Sembilan 5.9 thousand km² (1775–1872).', '面积：Cliopatria之森美兰5.9千平方公里（1775—1872年）。'),
          1824: (5.8, 0.06, 'Area: Cliopatria 5.9 (to 1872) and 3.7 thousand km² (1873–1876).', '面积：Cliopatria 5.9（至1872年）与3.7千平方公里（1873—1876年）。')},
    PER: {1528: (20, 0.04, 'Area: estimate; the Perak valley; Cliopatria\'s Sultanate of Perak 23.8 thousand km² (1529–1876).', '面积：估计值；霹雳河谷；Cliopatria之霹雳苏丹国23.8千平方公里（1529—1876年）。'),
          1577: (23.8, 0.05, 'Area: Cliopatria 23.8 thousand km².', '面积：Cliopatria 23.8千平方公里。'),
          1620: (23.5, 0.045, 'Area: Cliopatria 23.8 thousand km²; under Aceh.', '面积：Cliopatria 23.8千平方公里；在亚齐之下。'),
          1653: (23.7, 0.055, 'Area: Cliopatria 23.8 thousand km².', '面积：Cliopatria 23.8千平方公里。'),
          1747: (22, 0.06, 'Area: estimate; Upper Perak districts taken by Reman (1818–1826) not counted; Cliopatria 23.8.', '面积：估计值；勒曼所占上霹雳诸区（1818—1826年）不计；Cliopatria 23.8。'),
          1826: (24, 0.08, 'Area: Cliopatria 24.0 thousand km² (1822–1876); the Dindings ceded (1826); population swelled by Chinese miners in Larut.', '面积：Cliopatria 24.0千平方公里（1822—1876年）；割天定（1826年）；拉律华人矿工使人口增加。')},
    SEL: {1766: (11.8, 0.02, 'Area: Cliopatria\'s Sultanate of Selangor 11.8 thousand km² (1744–1774).', '面积：Cliopatria之雪兰莪苏丹国11.8千平方公里（1744—1774年）。'),
          1784: (11.7, 0.025, 'Area: Cliopatria 11.7 thousand km² (1775–1872).', '面积：Cliopatria 11.7千平方公里（1775—1872年）。'),
          1826: (11.6, 0.03, 'Area: Cliopatria 11.7 thousand km².', '面积：Cliopatria 11.7千平方公里。'),
          1857: (11.8, 0.05, 'Area: Cliopatria 11.7–11.8 thousand km²; Chinese miners at Kuala Lumpur and Ampang.', '面积：Cliopatria 11.7—11.8千平方公里；吉隆坡与安邦之华人矿工。')},
    TRG: {1725: (14.4, 0.05, 'Area: Cliopatria\'s Sultanate of Terengganu 14.4 thousand km² (1727–1904).', '面积：Cliopatria之登嘉楼苏丹国14.4千平方公里（1727—1904年）。'),
          1793: (14.3, 0.07, 'Area: Cliopatria 14.4 thousand km²; Kelantan under Terengganu\'s prince (1795–1800) not counted.', '面积：Cliopatria 14.4千平方公里；登嘉楼王子治下之吉兰丹（1795—1800年）不计。'),
          1839: (14.4, 0.12, 'Area: Cliopatria 14.4 thousand km².', '面积：Cliopatria 14.4千平方公里。')},
    KEL: {1764: (8.6, 0.08, 'Area: Cliopatria\'s Kelantan 8.6 thousand km² (1762–1889).', '面积：Cliopatria之吉兰丹8.6千平方公里（1762—1889年）。'),
          1800: (8.5, 0.1, 'Area: Cliopatria 8.6 thousand km².', '面积：Cliopatria 8.6千平方公里。'),
          1835: (8.4, 0.25, 'Area: Cliopatria 8.6 (to 1889) and 8.3 thousand km² (1890–1904); about 300,000 people c. 1900 (estimate).', '面积：Cliopatria 8.6（至1889年）与8.3千平方公里（1890—1904年）；约1900年约30万人（估计）。')},
    PAH: {1770: (38, 0.035, 'Area: estimate; the Pahang basin; Cliopatria\'s Pahang Sultanate 40.7 thousand km² from 1853.', '面积：估计值；彭亨河流域；Cliopatria之彭亨苏丹国自1853年为40.7千平方公里。'),
          1806: (40, 0.04, 'Area: estimate; Cliopatria 40.7 thousand km² from 1853.', '面积：估计值；Cliopatria自1853年为40.7千平方公里。'),
          1853: (40.7, 0.042, 'Area: Cliopatria 40.7 thousand km² (1853–1876).', '面积：Cliopatria 40.7千平方公里（1853—1876年）。'),
          1857: (40.9, 0.05, 'Area: Cliopatria 40.7–40.9 thousand km² (1853–1889); about 57,000 people at the census of 1891.', '面积：Cliopatria 40.7—40.9千平方公里（1853—1889年）；1891年普查约57,000人。')},
    SIN: {1605: (1.5, 0.015, 'Area: estimate; the port and the southern Sathing Phra peninsula; not in Cliopatria.', '面积：估计值；港口与沙廷帕半岛南部；Cliopatria无此实体。'),
          1642: (2, 0.02, 'Area: estimate; the walled port with Chai Buri; not in Cliopatria.', '面积：估计值；设防港口及猜武里；Cliopatria无此实体。')}}
if A6:
    TABLE[JTM] = {1855: (19.5, 0.1, 'Area: Cliopatria\'s Sultanate of Johor 19.5 thousand km² (1853–1884), the mainland (Muar added in 1877); Chinese pepper and gambier planters.', '面积：Cliopatria之柔佛苏丹国19.5千平方公里（1853—1884年），即本土（1877年并麻坡）；华人胡椒与甘蜜种植者。')}
MSRC = {PAT: 'cliopatria;enwiki', NSM: 'cliopatria;enwiki', PER: 'cliopatria;enwiki', SEL: 'cliopatria;enwiki', TRG: 'cliopatria;enwiki', KEL: 'cliopatria;enwiki',
        PAH: 'cliopatria;enwiki', SIN: 'enwiki', JTM: 'cliopatria;enwiki'}
for pid in B10A:
    for sid, s, e in ph_rows(pid):
        a, p, en, zh = TABLE[pid][s]
        acert = 'probable' if MSRC[pid].startswith('cliopatria') and not en.startswith('Area: estimate') else 'disputed'
        M(sid, a, s + 10, 'gis' if acert == 'probable' else 'estimate', MSRC[pid], acert, p, s + 10, 'estimate', 'enwiki', 'disputed', en + ' ' + VAS[0] + ' ' + POPS[0], zh + VAS[1] + POPS[1])
for pid in OLD:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 10. exclusions (§2a)
XR = {}
XR['kedah'] = d.add_exclusion(name_en='Kedah Sultanate restored under Siam (1842–1909)', name_zh='暹罗下复立之吉打苏丹国（1842—1909年）', start=1842, end=1909, region_id=SEA, outcome='i5_v3', related_polity_id=KED, source='enwiki;worldstatesmen_malay',
    reason_en='S3-G02-B10a (S143), carried from S128 and S133 (Kedah ends 1803, I5 V1): after twenty years of direct Siamese rule (1821–1842) Siam restored Sultan Ahmad Tajuddin Halim Shah II, a choice within the house (investiture), but over a Kedah reduced by the partition of 1839–1843 (Perlis, Kubang Pasu, Setul under Siamese appointees). No war or treaty of Kedah\'s own is recorded: its sultans bore Siamese governor\'s titles (Phraya, Chao Phraya Syburi), Siam negotiated its boundary with the British, Kedah became the core of the Siamese monthon of Saiburi (1897), and in 1905 it took a Siamese financial adviser and a state council (enwiki "Kedah Sultanate", "Abdul Hamid Halim of Kedah"; WorldStatesmen). Fails V3 (own external action) from the restoration to the Anglo-Siamese transfer (1909); a restoration after 39 years would in any case be a new polity (S130). Cliopatria draws Kedah 1842–1910 (9.3–9.6 thousand km²).',
    reason_zh='S3-G02-B10a（S143），承自S128与S133（吉打止于1803年，I5 V1）：暹罗直接统治二十年（1821—1842年）后复立阿末·塔祖丁·哈林沙二世苏丹，属王室内之择立（册封），然吉打已因1839—1843年之分割而缩小（玻璃市、古邦巴苏、沙敦归暹罗所任之人）。未见吉打自己之战事或条约：其苏丹带暹罗总督之衔（帕耶、昭帕耶赛武里），暹罗与英国议定其边界，吉打成为暹罗赛武里省之核心（1897年），1905年接受暹罗财政顾问与国务会议（英文维基“吉打苏丹国”“吉打阿都·哈密·哈林”；WorldStatesmen）。自复立至英暹移交（1909年）不合V3（自主对外）；39年后之复立无论如何亦为新政权（S130）。Cliopatria绘吉打1842—1910年（9.3—9.6千平方公里）。')
XR['setul'] = d.add_exclusion(name_en='Setul (Setul Mambang Segara)', name_zh='沙敦（沙敦曼邦塞加拉）', start=1808, end=1916, region_id=SEA, outcome='i5_v1', related_polity_id=RAT, source='enwiki',
    reason_en='S3-G02-B10a (S143), S128 C107: the cadet Kedah state created when Siam, to settle the succession crisis of 1803, appointed Tunku Bisnu ruler of Setul (1808); a principality made and filled by the overlord (I5 V1), reunited with Kedah in 1892 under Siamese authority and kept by Siam in 1909, then governed by officials sent from Nakhon Si Thammarat from 1916 (enwiki "Kedah Sultanate", "Satun province").',
    reason_zh='S3-G02-B10a（S143），S128 C107：暹罗为平息1803年继承危机而任东姑比斯努为沙敦统治者（1808年）所立之吉打旁支邦国；宗主所设并任人之邦（I5 V1），1892年在暹罗权下与吉打复合，1909年归暹罗，1916年起由洛坤所派官员治理（英文维基“吉打苏丹国”“沙敦府”）。')
XR['riau'] = d.add_exclusion(name_en='Riau-Lingga Sultanate', name_zh='廖内—林加苏丹国', start=1824, end=1911, region_id=SEA, outcome='i2_t1', related_polity_id=JOH, source='enwiki;worldstatesmen_malay',
    reason_en='S3-G02-B10a (S143), S128 C109: the Riau half of the Johor sultanate after the Anglo-Dutch Treaty (1824), under Abdul Rahman Muazzam Shah and his successors with the Bugis Yang di-Pertuan Muda at Penyengat. Its rulers held the realm under the VOC fief treaty of 1784, renewed in 1818 "with identical wording" (S133 D1 a), and the later Dutch contracts; the Dutch deposed Mahmud Muzaffar Shah (1857) and installed Sulaiman II, and deposed Abdul Rahman II (1911) and annexed the sultanate. Under R7 no year passes I2 (T1). Cliopatria draws the Riau-Lingga Sultanate 1820–1856 (101.9–103.8 thousand km²).',
    reason_zh='S3-G02-B10a（S143），S128 C109：英荷条约（1824年）后柔佛苏丹国之廖内一半，由阿都拉曼·慕阿占沙及其后继者与驻本庄岛之武吉斯副王统治。其君依1784年荷兰东印度公司封地约（1818年“措辞相同”续订，S133 D1 a）及其后荷兰诸约领其国；荷兰废马哈茂德·慕扎法沙（1857年）而立苏莱曼二世，并废阿都拉曼二世（1911年）而吞并苏丹国。依R7无一年合I2（T1）。Cliopatria绘廖内—林加苏丹国1820—1856年（101.9—103.8千平方公里）。')
if not A6:
    XR['johor_tmg'] = d.add_exclusion(name_en='Johor under the Temenggong house (1855–1885)', name_zh='天猛公家族治下之柔佛（1855—1885年）', start=1855, end=1885, region_id=SEA, outcome='i2_t3', related_polity_id=JOH, source='enwiki;worldstatesmen_malay',
        reason_en='S3-G02-B10a (S143) D6 b, S128 C102: the Johor mainland transferred to Temenggong Daeng Ibrahim by Sultan Ali Iskandar under a treaty officiated by the Governor of the Straits Settlements (10 March 1855), the Temenggong residing at Telok Blangah in British Singapore until 1866; read as a state made by the British settlement of the succession (I2 T3) until the treaty of 11 December 1885 gave Britain its foreign relations (T1).',
        reason_zh='S3-G02-B10a（S143）D6 b，S128 C102：依海峡殖民地总督主持之条约（1855年3月10日），阿里·依斯干达苏丹将柔佛本土移交天猛公达因·依布拉欣，天猛公至1866年居英属新加坡之直落布兰雅；读作英国安排继承所造之国（I2 T3），至1885年12月11日之约将外交交予英国（T1）。')

# ------------------------------------------------------------------ 11. flags (§7c, strict; rows in notes/review/S3-G02-flag-check.csv)
if A6:
    d.add_flag(JTM, start=1855, end=1865, commons_file='Flag of Johor (1855–1865).svg', evidence='attested', source='enwiki;worldstatesmen_malay',
               name_en='Flag of Johor', name_zh='柔佛旗', certainty='probable',
               note_en='A black flag with a square white canton, flown by Johor between 1855 and 1865 (enwiki "Flag and coat of arms of Johor"; WorldStatesmen; Commons file description).',
               note_zh='黑底、左上白色方形之旗，1855至1865年间柔佛所用（英文维基“柔佛旗帜与徽章”；WorldStatesmen；维基共享资源文件说明）。')
    d.add_flag(JTM, start=1865, end=1871, commons_file='Flag of Johor (1865 - 1871).svg', evidence='depicted', source='worldstatesmen_malay',
               name_en='Flag of Johor', name_zh='柔佛旗', certainty='disputed',
               note_en='The flag of 1865–1871 shown by WorldStatesmen and the Commons file "Flag of the Sultanate of Johor from 1865 - 1871"; its design is not described in the text read.',
               note_zh='WorldStatesmen及维基共享资源文件“1865—1871年柔佛苏丹国旗”所示之1865—1871年旗；所读文字未述其图案。')
    d.add_flag(JTM, start=1871, end=1885, commons_file='Flag of Johor.svg', evidence='attested', source='enwiki;worldstatesmen_malay',
               name_en='Flag of Johor', name_zh='柔佛旗', certainty='probable',
               note_en='Navy blue with a red canton bearing a white crescent and star, adopted in 1871 (WorldStatesmen) and already in use while Johor was a sovereign kingdom (enwiki).',
               note_zh='藏青底，左上红色区内白色新月与星，1871年采用（WorldStatesmen），柔佛为主权王国时已使用（英文维基）。')

# ------------------------------------------------------------------ 12. Cliopatria crosswalk (v0.21, checked 2026-11-13)
d.set_crosswalk(PAT, 'Patani Kingdom', relation='same', wikidata='Q584435', note_en='Snapshots 1572–1690, 11.3 to 19.8 thousand km² (Kelantan included 1609–1686)', note_zh='快照1572—1690年，11.3至19.8千平方公里（1609—1686年含吉兰丹）', source='cliopatria')
d.set_crosswalk(NSM, 'Negeri Sembilan', relation='same', wikidata='Q213893', note_en='Snapshots 1775–1894, 5.9 thousand km² to 1872, then 3.7–2.2; Cliopatria runs past the end of 1876', note_zh='快照1775—1894年，至1872年为5.9千平方公里，其后3.7—2.2；Cliopatria晚于1876年之终止', source='cliopatria')
d.set_crosswalk(PER, 'Sultanate of Perak', relation='same', wikidata='Q2649311', note_en='Snapshots 1529–1876, 23.8–24.0 thousand km²; no gap for the Acehnese period', note_zh='快照1529—1876年，23.8—24.0千平方公里；亚齐时期无中断', source='cliopatria')
d.set_crosswalk(SEL, 'Sultanate of Selangor', relation='same', wikidata='Q7636765', note_en='Snapshots 1744–1876, 11.7–11.8 thousand km² (from Raja Lumu\'s Yamtuan period)', note_zh='快照1744—1876年，11.7—11.8千平方公里（自拉惹鲁姆为严端时起）', source='cliopatria')
d.set_crosswalk(TRG, 'Sultanate of Terengganu', relation='same', wikidata='Q5769444', note_en='Snapshots 1727–1904, 14.4 thousand km²', note_zh='快照1727—1904年，14.4千平方公里', source='cliopatria')
d.set_crosswalk(KEL, 'Kelantan', relation='same', wikidata='Q185944', note_en='Snapshots 1762–1904, 8.3–8.6 thousand km²; no gap 1795–1800', note_zh='快照1762—1904年，8.3—8.6千平方公里；1795—1800年无中断', source='cliopatria')
d.set_crosswalk(PAH, 'Pahang Sultanate', relation='same', wikidata='Q30592233', note_en='Snapshots 1853–1889, 40.7–40.9 thousand km² (the Bendahara kingdom from Tun Ali\'s independence)', note_zh='快照1853—1889年，40.7—40.9千平方公里（自敦阿里独立起之盘陀诃罗王国）', source='cliopatria')
if A6:
    d.set_crosswalk(JTM, 'Sultanate of Johor', relation='part', wikidata='Q1150344', note_en='Cliopatria draws one Johor 1529–1884; its snapshots 1853–1884 (19.5 thousand km²) are this polity\'s territory', note_zh='Cliopatria绘一柔佛1529—1884年；其1853—1884年之快照（19.5千平方公里）即本政权之疆域', source='cliopatria')
d.set_crosswalk(KED, 'Sultanate of Kedah', relation='same', wikidata='Q1317579', note_en='Snapshots 1139–1910; the restored sultanate after 1842 is recorded (S143, i5_v3)', note_zh='快照为1139—1910年；1842年后复立之苏丹国已记录（S143，i5_v3）', source='cliopatria')

# ------------------------------------------------------------------ 13. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #18 Benin 1440–1600
#     (a regional power); for the region Malacca, Johor, Aceh and Kedah.
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
TECH = g('C', 'Wet-rice farming, tin smelting, boats and cannon: the ordinary technology of the peninsula.', '水稻、炼锡、舟船与火炮：半岛之通行技术。')
SOC = g('C', 'Nobles, freemen and debt-bondsmen under adat and sharia; no relief beyond the ordinary.', '依习俗与教法分贵族、自由民与债奴；赈济未逾常例。')
SOCL = g('C', L + 'customary obligations.', LZ + '习俗之义务。')
def CC(econ, mil, cult, gov, tech=TECH, soc=SOC):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
def LL(econ, mil, cult, gov, tech=TECH):
    return CC(econ, mil, cult, gov, tech=tech, soc=SOCL)
RT = {}
RT[PAT] = {1516: CC(g('B', 'A rising entrepôt for Chinese, Portuguese and Siamese traders.', '华人、葡萄牙与暹罗商人之新兴商埠。'), g('C', 'Attacked Ayutthaya (1563) without lasting gain.', '攻阿瑜陀耶（1563年）而无持久之得。'),
                    g('C', 'Islam adopted by the court.', '宫廷皈依伊斯兰教。'), g('D', 'Rulers murdered in succession struggles.', '继承之争中君主屡遭杀害。')),
           1584: CC(g('B', 'Golden age of the entrepôt with European and Japanese factories.', '欧洲与日本商馆林立之商埠黄金时代。'), g('B', 'Beat off Siamese invasions (1603, 1632–1634).', '击退暹罗入侵（1603、1632—1634年）。'),
                    g('B', 'Court music, dance and crafts praised by visitors.', '宫廷乐舞与工艺为来客所称。'), g('B', 'Stable rule of four queens; water works.', '四女王之稳定统治；水利工程。')),
           1651: CC(g('C', 'Trade declining.', '贸易衰落。'), g('C', 'Wars with Singora; Siamese pressure.', '与宋卡交战；暹罗之压力。'),
                    g('C', 'Court culture continued.', '宫廷文化延续。'), g('C', 'Kelantanese rajas and queens.', '吉兰丹系诸王与女王。')),
           1688: LL(g('C', 'Foreign merchants left.', '外商离去。'), g('C', 'Subdued by Siam; incursions into Kelantan.', '为暹罗所平；侵入吉兰丹。'),
                    g('C', L + 'the Hikayat Patani compiled.', LZ + '《北大年纪年》成书。'), g('D', 'Five decades of factional disorder.', '五十年派系纷乱。')),
           1767: LL(g('C', 'Trade recovering under independence.', '独立下贸易复苏。'), g('C', 'Could not resist the Siamese army (1786).', '未能抵御暹军（1786年）。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('C', 'Sultan Muhammad\'s independent court.', '穆罕默德苏丹之独立宫廷。'))}
RT[NSM] = {1773: LL(g('C', 'Rice and tin of the inland valleys.', '内地河谷之米与锡。'), g('C', 'Wars against Bugis claimants.', '与武吉斯争位者交战。'),
                    g('C', 'Minangkabau adat perpatih.', '米南佳保之伯巴提习俗。'), g('C', 'Elected Yamtuan with the chiefs of the luak.', '诸卢阿克首领推选之严端。')),
           1824: LL(g('C', 'Tin of Sungai Ujong and the Linggi.', '双溪乌绒与林吉之锡。'), g('C', 'Chiefs\' wars; defeat at Bukit Putus.', '首领之战；武吉布突之败。'),
                    g('C', 'Adat perpatih.', '伯巴提习俗。'), g('D', 'Disputed elections; chiefs acting alone.', '推选争议；首领各自为政。'))}
RT[PER] = {1528: LL(g('C', 'Tin worked freely; river trade.', '锡可自由开采；河流贸易。'), g('C', L + 'local wars.', LZ + '地方战事。'),
                    g('C', 'Malacca court traditions and regalia.', '马六甲宫廷传统与御器。'), g('C', 'A sultan with chiefs of the river.', '苏丹与河流首领。')),
           1577: LL(g('C', 'Tin trade with the Dutch beginning.', '对荷兰之锡贸易初起。'), g('C', 'Taken by Aceh (1620).', '为亚齐所取（1620年）。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Rulers under Aceh\'s shadow.', '亚齐阴影下之君。')),
           1620: LL(g('C', 'Tin under Acehnese and Dutch control.', '锡受亚齐与荷兰之控。'), g('C', 'Under Aceh.', '在亚齐之下。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Rulers chosen by Aceh.', '亚齐所择之君。')),
           1653: CC(g('B', 'Tin exported under VOC contracts.', '依公司之约出口锡。'), g('C', 'Attacks on the Dutch store; civil wars.', '攻荷兰锡仓；内战。'),
                    g('C', 'Last heir of the Malacca line after 1699.', '1699年后为马六甲王系之末裔。'), g('C', 'Long reign, then decades of civil war.', '长期在位后数十年内战。')),
           1747: CC(g('B', 'Tin under Dutch monopoly; Chinese miners invited.', '荷兰专营下之锡；招华人矿工。'), g('C', 'Lost upper districts to Reman and Kedah.', '上游诸区失于勒曼与吉打。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Peace under Iskandar Zulkarnain; Dutch alliance.', '依斯干达·茹卡纳因时之和平；荷兰同盟。')),
           1826: CC(g('B', 'The Larut tin boom.', '拉律锡业繁荣。'), g('C', 'Chiefs and secret societies at war.', '首领与私会党交战。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('D', 'Disputed succession; chiefs beyond control.', '继承争议；首领失控。'))}
RT[SEL] = {1766: LL(g('C', 'Tin and the Bugis trade.', '锡与武吉斯贸易。'), g('B', 'Raids on Dutch Malacca with Bugis fleets.', '以武吉斯舰队袭荷属马六甲。'),
                    g('C', 'Bugis court traditions.', '武吉斯宫廷传统。'), g('C', 'A new Bugis sultanate.', '新武吉斯苏丹国。')),
           1784: CC(g('C', 'Tin trade disrupted and restored.', '锡贸易中断而复。'), g('B', 'Retook Kuala Selangor from the Dutch; fought Siam.', '自荷兰收复瓜拉雪兰莪；抗暹罗。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'A strong sultan over the river chiefs.', '强势苏丹统辖河流首领。')),
           1826: LL(g('C', 'Ampang tin mines opened.', '安邦锡矿开采。'), g('C', 'No major wars.', '无重大战事。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('D', 'Five districts acting on their own.', '五区各自为政。')),
           1857: CC(g('B', 'Kuala Lumpur\'s tin boom.', '吉隆坡锡业繁荣。'), g('C', 'The Klang War among chiefs and factions.', '首领与派系之巴生战争。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('D', 'Civil war; the sultan a bystander.', '内战；苏丹旁观。'))}
RT[TRG] = {1725: CC(g('C', 'Pepper for the China trade.', '对华贸易之胡椒。'), g('B', 'Mansur led the Malays against the Bugis; took Kelantan.', '满速沙领马来人抗武吉斯人；取吉兰丹。'),
                    g('C', 'Court Islam and Malay letters.', '宫廷伊斯兰教与马来文献。'), g('B', 'Well-ordered administration under Mansur I.', '满速沙一世时行政井然。')),
           1793: LL(g('C', 'Coastal trade and crafts.', '沿海贸易与工艺。'), g('C', 'Lost Kelantan (1800).', '失吉兰丹（1800年）。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Disputed successions (1830–1839).', '继承争议（1830—1839年）。')),
           1839: CC(g('C', 'Trade, weaving and boatbuilding.', '贸易、织造与造船。'), g('C', 'No major wars; aid to Wan Ahmad.', '无重大战事；援旺阿末。'),
                    g('B', 'Islamic learning under Umar and Zainal Abidin III.', '乌玛与再纳·阿比丁三世时之伊斯兰学术。'), g('C', 'Stable sultans left alone by Bangkok.', '为曼谷所不问之稳定苏丹。'))}
RT[KEL] = {1764: LL(g('C', 'Rice of the Kelantan plain.', '吉兰丹平原之米。'), g('C', L + 'wars of unification.', LZ + '统一之战。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('C', 'A raja allied with Terengganu.', '与登嘉楼结盟之王。')),
           1800: LL(g('C', 'Rice and gold.', '米与黄金。'), g('C', 'Won Kelantan back from Terengganu.', '自登嘉楼夺回吉兰丹。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'A sultan over princely districts.', '统辖诸王子领区之苏丹。')),
           1835: CC(g('C', 'Rice, gold and the Kota Bharu market.', '米、黄金与哥打巴鲁市场。'), g('C', 'Civil war settled by Siam.', '暹罗平定之内战。'),
                    g('B', 'Kota Bharu a centre of Islamic learning.', '哥打巴鲁为伊斯兰学术中心。'), g('C', 'Muhammad II built a centralised state.', '穆罕默德二世建集权国家。'))}
RT[PAH] = {1770: LL(g('C', 'Gold and tin of the Pahang interior.', '彭亨内地之金与锡。'), g('C', 'Helped Selangor against the Dutch (1785).', '助雪兰莪抗荷兰（1785年）。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('C', 'A Raja Bendahara and his chiefs.', '盘陀诃罗王与诸首领。')),
           1806: LL(g('C', 'Gold mines at Jelai; tin coinage.', '日赖之金矿；锡币。'), g('C', 'No major wars.', '无重大战事。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('C', 'Tun Ali\'s peaceful rule.', '敦阿里之和平统治。')),
           1853: LL(g('C', 'Gold and tin.', '金与锡。'), g('C', 'No major wars.', '无重大战事。'),
                    g('C', L + 'court Islam.', LZ + '宫廷伊斯兰教。'), g('C', 'Independent Raja Bendahara.', '独立之盘陀诃罗王。')),
           1857: CC(g('C', 'Monopolies leased to merchants; gold exports.', '专营出租予商人；黄金出口。'), g('B', 'Wan Ahmad won the civil war and fought in Selangor.', '旺阿末赢得内战并战于雪兰莪。'),
                    g('C', 'Court Islam.', '宫廷伊斯兰教。'), g('C', 'Graded hierarchy of hereditary chiefs.', '世袭首领之等级体系。'))}
RT[SIN] = {1605: LL(g('B', 'Duty-free port of the pepper trade.', '免税之胡椒贸易港。'), g('C', L + 'under Siam.', LZ + '在暹罗之下。'),
                    g('C', L + 'a Muslim port town.', LZ + '穆斯林港镇。'), g('C', 'A governor under Siamese suzerainty.', '暹罗宗主下之总督。')),
           1642: CC(g('B', 'Pepper and tin port of the Dutch and Portuguese.', '荷兰与葡萄牙之胡椒与锡港。'), g('B', 'Walls and hill forts held off Siam for decades.', '城墙与山堡数十年抗暹罗。'),
                    g('C', 'A Muslim court; Sulaiman\'s tomb and cannon.', '穆斯林宫廷；苏莱曼之墓与大炮。'), g('C', 'A fortified sultanate of one house.', '一家族之设防苏丹国。'), tech=g('B', 'Western-style fortifications and cast cannon.', '西式要塞与铸炮。'))}
if A6:
    RT[JTM] = {1855: CC(g('B', 'Kangchu pepper and gambier plantations with Chinese capital.', '港主制胡椒与甘蜜种植，华人资本。'), g('C', 'Small forces; won the Jementah war (1879).', '兵力小；赢金马士战争（1879年）。'),
                        g('C', 'Malay court with English education.', '受英文教育之马来宫廷。'), g('B', 'Western-style civil service and modern diplomacy under Abu Bakar.', '阿布·巴卡时仿西式文官与近代外交。'), tech=g('B', 'Telegraph, roads and a modern capital.', '电报、道路与近代都城。'))}
RSRC = {PAT: 'enwiki;zhwiki', NSM: 'enwiki;worldstatesmen_malay', PER: 'enwiki;zhwiki', SEL: 'enwiki;zhwiki', TRG: 'enwiki;zhwiki', KEL: 'enwiki;worldstatesmen_malay',
        PAH: 'enwiki;zhwiki', SIN: 'enwiki', JTM: 'enwiki;worldstatesmen_malay'}
for pid in B10A:
    for sid, s, e in ph_rows(pid):
        gr = RT[pid][s]
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on=DATE, **f)
for pid in B10A:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 14. nominal years: every span note of the batch in the standard form (standards v1.44; V46 asserted)
import nominal_labels
for pid in B10A:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)

d.save()
