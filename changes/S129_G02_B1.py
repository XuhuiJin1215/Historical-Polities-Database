"""S129 — S3-G02-B1: Funan, Chenla, Cambodia (Angkorian and post-Angkor) and Champa — the first Southeast Asia batch.
PROPOSED 2026-11-11. Report notes/sessions/2026-11-11-S129-G02-B1.md. Template: changes/S125_G01_G6c.py (and S102_G01_B13.py).

Polities (4): Funan P00150, Chenla P00245, Kingdom of Cambodia (Angkorian and post-Angkor) P00327, Champa P00153.
No adds (S128 plan). No span dates changed. No rubric anchors in the region; anchors compared: #4 Joseon, #5 Kamakura,
#6 Western Qin, #16 Aksum, #18 Benin, #21 Venice.

Switches (recommendation first; see the report):
  D1 Funan's rulers before the first dated Chinese record (Soma, Kaundinya I, Hun Panhuang, Panpan, Fan Shiman, Fan Jinsheng):
      'a' kept with the enwiki list's years, precision circa, certainty disputed (the years are modern reconstructions from
          the order of reigns in the Liang shu).
    | 'b' omitted (A.2: dates resting only on later reconstruction); the list starts with Fan Zhan (embassy of 243).
  D2 Cambodian kings 1336–1431 (two enwiki lists disagree):
      'a' "Monarchy of Cambodia" (the target of "List of monarchs of Cambodia"; A.6 list first): Trasak Paem 1336–1340,
          Nippean Bat 1340–1346, Sithean Reachea 1346–1347, Lompong Reachea 1347–1352, Soryavong 1357–1363,
          Borom Reameathiptei 1363–1373, Thomma Saok 1373–1393, Ponhea Yat 1394–1463.
    | 'b' as (a), plus the "Khmer Empire" article's In Reachea (1394–c. 1421) as monarch and Ponhea Yat from 1405.
  D3 Area of the phase 1218–1295 (Taagepera's 1.0 M km² for 1290 against Cliopatria's 0.52–0.83 M km²):
      'a' the median of Taagepera (1,000) and Cliopatria's phase peak (830): 915 thousand km², certainty disputed -> Area C.
    | 'b' Taagepera's 1,000 thousand km² (published) -> Area B for that phase (and the polity envelope).

Run from the repo root:  python changes/S129_G02_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S129_{k}', 'a') for k in ('D1', 'D2', 'D3')}
d = Data('.', session='S129')
W = 'enwiki'
WZ = 'enwiki;zhwiki'
FUN, CHE, CAM, CHA = 'P00150', 'P00245', 'P00327', 'P00153'
ALL = (FUN, CHE, CAM, CHA)
REASON = 'S3-G02-B1 (S129)'

for args in [
        ('maspero1928', 'Georges Maspero, Le royaume de Champa (Paris and Brussels, 1928; English tr. The Champa Kingdom, White Lotus, 2002): the king list and dynasties',
         'https://archive.org/details/leroyaumedechamp00masp', '2026-11-11', 'Not read directly: the enwiki "King of Champa" and zhwiki "占婆君主列表" tables follow it (zhwiki cites Feng Chengjun\'s translation)'),
        ('klassen2021', 'Sarah Klassen et al., "Diachronic modeling of the population within the medieval Greater Angkor Region settlement complex", Science Advances 7 (19), 2021: 700,000–900,000 people in the Greater Angkor Region at the peak (1180–1300)',
         'https://pmc.ncbi.nlm.nih.gov/articles/PMC8104873/', '2026-11-11', 'Read through the open-access text (PMC) and press summaries'),
        ('evans2023', 'Damian Evans, Martin Polkinghorne, Roland Fletcher et al., "Perspectives on the \'collapse\' of Angkor and the Khmer Empire", in The Routledge Handbook of the Archaeology of Collapse (2023), ch. 37 (CC BY-NC-ND)',
         'https://library.oapen.org/bitstream/20.500.12657/75014/1/9781351128940_10.4324_9781351128940-37.pdf', '2026-11-11', 'Read through a search extract of the open-access chapter: Greater Angkor about three-quarters of a million people; earlier estimates around a million (Groslier 1979)'),
        ('seshat_khmer', 'Seshat Global History Databank, polities "Khmer Empire" (kh_angkor_1, kh_angkor_2) and "Khmer Kingdom" (kh_khmer_k): narrative and population notes ("the total population of the empire in this period is still unclear")',
         'https://seshat-db.com/core/polity/41', '2026-11-11', 'Read through search extracts of the Seshat polity pages'),
        ('loc_cambodia', 'Library of Congress, Federal Research Division, Cambodia: A Country Study (1987), "Domination by Thailand and by Vietnam": the Mekong delta under Vietnamese administration by the end of the 17th century, Cambodia cut off from the sea',
         'https://country-studies.com/cambodia/domination-by-thailand-and-by-vietnam.html', '2026-11-11', 'Read through a mirror of the Country Study text'),
        ('salem_champa', 'EBSCO Research Starters (Salem Press), "Champa Wins Independence from Dai Viet": Che Anan\'s revolt (1323–1326) and Che Bong Nga\'s wars (1360–1390)',
         'https://www.ebsco.com/research-starters/history/champa-wins-independence-dai-viet', '2026-11-11', 'Read through a search extract')]:
    d.add_source(*args)

T_A = ('Evidence tier A (I4 v1.24): contemporary records (Chinese embassy records, inscriptions) at the midpoint.',
       '证据等级A（I4 v1.24）：中点有同时代记载（中国史籍所载遣使、碑铭）。')

# ------------------------------------------------------------------ 1. polities: enwiki titles, codes (A4: Cliopatria × Natural Earth), founders
d.set_polity(FUN, enwiki='Funan', present_day_codes='KHM;VNM', founder_en='Queen Soma', founder_zh='柳叶', source=W)
d.set_polity(CHE, enwiki='Chenla', present_day_codes='KHM;VNM;THA;LAO', source=W)
d.set_polity(CAM, enwiki='Khmer Empire', present_day_codes='KHM;THA;VNM;LAO', source=W)
d.set_polity(CHA, enwiki='Champa', founder_zh='区连', source=W)

# ------------------------------------------------------------------ 2. names
NAMES = [
    (CHE, 'historiographic', 'Land Chenla', '陆真腊', 707, 802, 'Tang name for the northern realm after the division of 707; also called Wendan (文单) and Polou (婆镂)', '唐代对707年分裂后北部之称；又称文单、婆镂'),
    (CHE, 'historiographic', 'Water Chenla', '水真腊', 707, 802, 'Tang name for the southern, delta realm after the division of 707', '唐代对707年分裂后南部三角洲之称'),
    (CHE, 'alternative', 'Wendan', '文单', 707, 802, 'Chinese name of Land Chenla (Xin Tang shu)', '陆真腊之中文别称（《新唐书》）'),
    (CAM, 'official', 'Kambujadesa', '甘孛智国', 802, 1431, 'Kambujadeśa, "country of Kambuja", in the Sanskrit and Old Khmer inscriptions', '碑铭中之梵语、古高棉语国名，意为“甘菩遮之国”'),
    (CHA, 'alternative', 'Lâm Ấp', '林邑', 192, 757, 'Vietnamese reading of the Chinese name Linyi', '中文国名“林邑”之越南语读音'),
    (CHA, 'alternative', 'Chiêm Thành', '占城', '', '', 'Vietnamese reading of the Chinese name Zhancheng', '中文国名“占城”之越南语读音'),
    (CHA, 'official', 'Nagara Campa', '占婆城国', '', '', 'Campānagara / Nagara Campa, the kingdom\'s own name in the inscriptions from the 7th century', '碑铭中自7世纪起之自称'),
    (CHA, 'historiographic', 'Panduranga', '宾童龙', 1471, 1693, 'The southern rump kingdom after the fall of Vijaya (1471), named after its principality', '毗阇耶陷落（1471年）后之南部残余王国，以其地区名之'),
]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. spans (dates confirmed; notes rewritten, nominal start labelled)
d.set_span(FUN, 1, source='enwiki;liangshu54_ws;cliopatria',
           note_en='Traditional (nominal) start: c. 50 (the founding by Hun Tian (Kaundinya) and the queen Liuye (Soma) in the Liang shu, placed in the first century by modern reconstruction; Cliopatria starts at 51). First dated record: Fan Zhan\'s embassy to Wu (243). Chenla seceded c. 550 and completed the conquest c. 627 (the king moved from Temu to Nafuna). ' + T_A[0],
           note_zh='传统（名义）起始：约50年（《梁书》所载混填与女王柳叶立国，现代推定为1世纪；Cliopatria始于51年）。首个纪年记载：范旃遣使于吴（243年）。真腊约550年独立，约627年完成兼并（国王自特牧迁那弗那）。' + T_A[1])
d.set_span(CHE, 1, source='enwiki;cliopatria',
           note_en='From the secession of Chenla from Funan (c. 550; Cliopatria 555) to Jayavarman II\'s consecration (802). Michael Vickery argues that "Chenla" was a Chinese label for several principalities; the data keeps one polity, divided 707–802 into Land and Water Chenla (S19). ' + T_A[0],
           note_zh='自真腊脱离扶南（约550年；Cliopatria为555年）至阇耶跋摩二世即位（802年）。维克里认为“真腊”乃中国对若干小国之统称；本数据仍作一政权，707—802年分为陆真腊与水真腊（S19）。' + T_A[1])
d.set_span(CHA, 1, source='enwiki;liangshu54_ws',
           note_en='From Khu Liên\'s revolt in Xianglin county (192), the founding of Linyi, to the Khmer annexation (1203). Cliopatria\'s Champa starts in 207. ' + T_A[0],
           note_zh='自区连于象林县起事（192年）建林邑，至高棉兼并（1203年）。Cliopatria之占婆始于207年。' + T_A[1])

# ------------------------------------------------------------------ 4. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

rp(FUN, [
    P(50, 220, 'Hun dynasty', '混氏王朝',
      'Long phase: no datable turning point before Fan Shiman\'s accession (c. 220). From the traditional founding by Hun Tian (Kaundinya) and Liuye (Soma): Hun Panhuang divided the towns among his sons as "small kings", and his son Panpan left the government to the general Fan Man (Liang shu).',
      '长阶段：范师蔓即位（约220年）前无可确定年份之转折点。自传统所称混填与柳叶立国起：混盘况分诸邑与子孙为“小王”，其子盘盘委国事于大将范蔓（《梁书》）。'),
    P(220, 357, 'Fan dynasty', '范氏王朝',
      'From the accession of Fan Shiman (Fan Man, c. 220), raised by the people after Panpan: conquests of more than ten states along the coast, the Wu envoys Kang Tai and Zhu Ying, and embassies to Wu (243) and Jin (280s) under Fan Zhan and Fan Xun.',
      '自范师蔓（范蔓）于盘盘之后为国人所立（约220年）起：攻伐沿海十余国，吴使康泰、朱应来访，范旃、范寻遣使于吴（243年）与晋（280年代）。'),
    P(357, 420, 'Zhu Zhantan', '竺旃檀时期',
      'From the embassy of King Zhu Zhantan (Chandana), a ruler of Indian name, to the Jin court (357); the kingdom is otherwise unrecorded until Kaundinya II.',
      '自天竺姓名之王竺旃檀遣使晋廷（357年）起；此后至憍陈如二世，其国史事无考。'),
    P(420, 550, 'Kaundinya dynasty', '憍陈如王朝',
      'From the accession of Kaundinya II (c. 420), a Brahmin who "changed the system to the laws of India" (Liang shu): Sanskrit inscriptions, embassies to Song, Qi and Liang under Sri Indravarman, Jayavarman and Rudravarman, and Funanese monks translating sutras in China.',
      '自婆罗门憍陈如二世即位（约420年）、“复改制度，用天竺法”（《梁书》）起：梵文碑铭，持梨陀跋摩、阇耶跋摩、留陀跋摩遣使于宋、齐、梁，扶南僧人在华译经。'),
    P(550, 627, 'Chenla\'s rise and Nafuna', '真腊兴起与那弗那',
      'From the secession of Chenla (c. 550): the king lost his capital Temu and moved south to Nafuna, and Chenla under Bhavavarman I and Mahendravarman took the rest by c. 627.',
      '自真腊独立（约550年）起：国王失其都城特牧，南迁那弗那，真腊在拔婆跋摩一世与摩诃因陀罗跋摩治下至约627年尽并其地。')])

rp(CHE, [
    P(550, 616, 'Bhavapura period', '婆伐补罗时期',
      'From the secession from Funan (c. 550) under the line of Vīravarman: Bhavavarman I\'s capital Bhavapura (temple inscription of 598) and the attacks on Funan with Citrasena (Mahendravarman).',
      '自毗罗跋摩一系脱离扶南（约550年）起：拔婆跋摩一世都婆伐补罗（598年神庙碑铭），与质多斯那（摩诃因陀罗跋摩）共攻扶南。'),
    P(616, 707, 'Isanapura and unified Chenla', '伊奢那补罗与统一真腊',
      'From the accession of Isanavarman I (c. 616) and his capital Isanapura (Sambor Prei Kuk): the conquest of Funan completed, embassies to Sui and Tang, Jayavarman I and Queen Jayadevi.',
      '自伊奢那跋摩一世即位（约616年）建伊奢那补罗（三波坡雷古）起：完成兼并扶南，遣使于隋、唐，阇耶跋摩一世与阇耶提鞞女王。'),
    P(707, 802, 'Land and Water Chenla', '陆真腊与水真腊',
      'From the division recorded in the Tang histories after the Shenlong era (707): Land Chenla (Wendan) in the north and Water Chenla in the delta, the latter dependent on the Shailendras of Java by the late 8th century, until Jayavarman II\'s consecration (802).',
      '自唐史所载神龙以后之分裂（707年）起：北为陆真腊（文单），南为三角洲之水真腊，后者至8世纪末依附爪哇夏连特拉王朝，至阇耶跋摩二世即位（802年）止。')])

rp(CAM, [
    P(802, 889, 'Hariharalaya period', '诃里诃罗洛耶时期',
      'From Jayavarman II\'s consecration as chakravartin on Phnom Kulen (802), proclaiming independence from Java: the court at Hariharalaya, Indravarman I\'s Bakong and the Indratataka reservoir.',
      '自阇耶跋摩二世于荔枝山受转轮王灌顶（802年）、宣布脱离爪哇起：都诃里诃罗洛耶，因陀罗跋摩一世建巴孔寺与因陀罗塔塔卡水池。'),
    P(889, 1006, 'Yasodharapura and Koh Ker', '耶输陀罗补罗与贡开',
      'From Yasovarman I\'s new capital Yasodharapura around Phnom Bakheng (889): Jayavarman IV\'s court at Koh Ker (928–944), Rajendravarman II\'s return to Angkor and Banteay Srei (967), until the succession war of 1002–1006.',
      '自耶输跋摩一世以巴肯山为中心建新都耶输陀罗补罗（889年）起：阇耶跋摩四世都贡开（928—944年），罗贞陀罗跋摩二世还都吴哥，女王宫（967年），至1002—1006年王位之争止。'),
    P(1006, 1080, 'Suryavarman I and his successors', '苏利耶跋摩一世及其继承者',
      'From Suryavarman I\'s victory in the succession war (1006): the oath of the officials (1011), expansion into the Chao Phraya basin (Lavo), the Baphuon and the West Baray under Udayadityavarman II.',
      '自苏利耶跋摩一世赢得王位之争（1006年）起：官员誓忠（1011年），扩张至湄南河流域（罗斛），优陀耶迭多跋摩二世建巴芳寺与西池。'),
    P(1080, 1177, 'Mahidharapura dynasty', '摩醯陀罗补罗王朝',
      'From Jayavarman VI of the Mahidharapura line (1080): Phimai, Suryavarman II\'s Angkor Wat and his campaigns against Đại Việt and Champa, until the Cham sack of Yasodharapura (1177).',
      '自摩醯陀罗补罗一系之阇耶跋摩六世（1080年）起：披迈寺，苏利耶跋摩二世建吴哥窟并征大越与占婆，至占婆攻破耶输陀罗补罗（1177年）止。'),
    P(1177, 1218, 'Jayavarman VII', '阇耶跋摩七世时期',
      'From the Cham sack of Yasodharapura (1177) and Jayavarman VII\'s expulsion of the Cham and coronation (1181): Angkor Thom and the Bayon, hospitals and rest houses, Mahayana Buddhism as the royal cult, the conquest of Champa (1190–1203).',
      '自占婆攻破耶输陀罗补罗（1177年）及阇耶跋摩七世逐占军、加冕（1181年）起：吴哥城与巴戎寺，医院与驿舍，大乘佛教为王室信仰，征服占婆（1190—1203年）。'),
    P(1218, 1295, 'Indravarman II and Jayavarman VIII', '因陀罗跋摩二世与阇耶跋摩八世',
      'From the death of Jayavarman VII (1218): Champa lost (1220) and the upper Chao Phraya towns to Sukhothai, the Shaivite reaction against Buddhist images, and the Yuan demand for submission (1283).',
      '自阇耶跋摩七世去世（1218年）起：失占婆（1220年）与湄南河上游诸城于素可泰，湿婆派毁佛像，元朝要求臣服（1283年）。'),
    P(1295, 1336, 'Theravāda Angkor', '上座部吴哥',
      'From Indravarman III\'s seizure of the throne (1295), who made Theravāda Buddhism the state religion: Zhou Daguan\'s visit (1296–1297) and the last Sanskrit inscription (1327).',
      '自因陀罗跋摩三世夺位（1295年）、立上座部佛教为国教起：周达观来访（1296—1297年），最后一方梵文碑铭（1327年）。'),
    P(1336, 1431, 'Late Angkor (chronicle period)', '晚期吴哥（编年史时期）',
      'From Trasak Paem\'s accession (1336), the first king of the Royal Chronicles: Ayutthaya\'s occupations (1352–1357, 1393–1394) and the siege of 1431, after which Ponhea Yat abandoned Angkor.',
      '自王家编年史首王特拉萨帕恩即位（1336年）起：阿瑜陀耶两度占领（1352—1357、1393—1394年）及1431年之围，此后波涅亚弃吴哥。'),
    P(1431, 1512, 'Chaktomuk era', '四臂湾时期',
      'From the abandonment of Angkor (1431): Ponhea Yat\'s courts at Basan and Phnom Penh (Chaktomuk), and succession wars among his descendants under Ayutthaya\'s pressure.',
      '自弃吴哥（1431年）起：波涅亚先后都巴桑与金边（四臂湾），其后裔在阿瑜陀耶压力下争位。'),
    P(1512, 1594, 'Longvek era', '洛韦时期',
      'From Sdach Korn\'s usurpation (1512) and the civil war won by Ang Chan I, who built Longvek: Portuguese and Spanish contacts, Satha I, until the fall of Longvek to Ayutthaya (1594).',
      '自斯达甘篡位（1512年）及安赞一世平定内战、营建洛韦起：与葡萄牙、西班牙接触，萨塔一世，至洛韦为阿瑜陀耶所陷（1594年）止。'),
    P(1594, 1620, 'Srei Santhor era', '斯雷桑托时期',
      'From the fall of Longvek (1594): the Spanish expedition and the Cambodian–Spanish war (1593–1599), kings installed from Ayutthaya, courts at Srei Santhor and Lvea Aem.',
      '自洛韦陷落（1594年）起：西班牙远征与柬西战争（1593—1599年），由阿瑜陀耶扶立之王，都斯雷桑托与罗韦恩。'),
    P(1620, 1698, 'Early Oudong era', '乌东前期',
      'From Chey Chettha II\'s capital at Oudong (1620) and his marriage alliance with the Nguyễn lords: Prey Nokor opened to Vietnamese settlers (1623), Ramadhipati I\'s conversion to Islam, succession wars backed by Siam and the Nguyễn.',
      '自哲塔二世都乌东（1620年）并与阮主联姻起：普利安哥开放越人移居（1623年），列密提巴迭一世改宗伊斯兰教，暹罗与阮主各扶一方之争位战争。'),
    P(1698, 1794, 'Late Oudong era', '乌东后期',
      'From the Nguyễn creation of Gia Định prefecture in the Mekong delta (1698): kings alternately installed by Siam and the Nguyễn, and the lower provinces and Hà Tiên lost to the Nguyễn.',
      '自阮主于湄公河三角洲设嘉定府（1698年）起：国王由暹罗与阮主交替扶立，下游诸省及河仙渐失于阮主。'),
    P(1794, 1834, 'Ang Eng and Ang Chan II', '安英与安赞二世',
      'From Siam\'s annexation of Battambang and Siem Reap (1794): Ang Eng and Ang Chan II under Siamese and Vietnamese overlordship, until the death of Ang Chan II and the Vietnamese province of Trấn Tây (1834).',
      '自暹罗吞并马德望与暹粒（1794年）起：安英、安赞二世受暹越双重宗主，至安赞二世去世、越南设镇西（1834年）止。'),
    P(1841, 1863, 'Ang Duong\'s restoration', '安东复国',
      'From Ang Duong\'s restoration after the Vietnamese province of Trấn Tây (1841; a span after a gap, Ph2 c): joint Siamese–Vietnamese suzerainty (1845), coronation (1848), Norodom, until the French protectorate treaty (1863).',
      '自安东于越南镇西省之后复国（1841年；间断后之新时段，Ph2 c）起：暹越共同宗主（1845年），加冕（1848年），诺罗敦，至法国保护条约（1863年）止。')])

rp(CHA, [
    P(192, 337, 'Khu Liên\'s line', '区连一系',
      'From Khu Liên\'s revolt in Xianglin county (192), the founding of Linyi: his descendants and his sister\'s son Fan Xiong, then Fan Yi, until Fan Yi\'s death (337).',
      '自区连于象林县起事建林邑（192年）起：其子孙及外甥范熊、范逸相继为王，至范逸卒（337年）止。'),
    P(337, 421, 'Fan Wen\'s dynasty', '范文王朝',
      'From Fan Wen\'s usurpation (337): wars with Jin over Rinan, Fan Fo, and Bhadravarman I (Fan Huda), founder of the sanctuary of Mỹ Sơn, until Fan Yangmai I (421).',
      '自范文篡立（337年）起：与晋争日南，范佛，以及开创美山圣地之拔陀罗跋摩一世（范胡达），至范阳迈一世（421年）止。'),
    P(421, 529, 'Fan Yangmai\'s dynasty', '范阳迈王朝',
      'From Fan Yangmai I (421): Liu Song\'s sack of the capital (446), the Funanese prince Dang Genchun\'s usurpation and Fan Zhunong\'s restoration (late 5th century), embassies to Song, Qi and Liang, until Rudravarman I (529).',
      '自范阳迈一世（421年）起：刘宋攻破林邑（446年），5世纪末扶南王子当根纯篡位与范诸农复位，遣使于宋、齐、梁，至律陀罗跋摩一世（529年）止。'),
    P(529, 605, 'Gangaraja dynasty at Kandapurpura', '恒河王朝（犍陀补罗）',
      'From Rudravarman I (529), founder of a new line: Sambhuvarman\'s rebuilding of the Mỹ Sơn temple, until the Sui invasion under Liu Fang sacked the capital (605).',
      '自开创新系之律陀罗跋摩一世（529年）起：商菩跋摩重建美山神庙，至隋将刘方攻破都城（605年）止。'),
    P(605, 653, 'Simhapura period', '僧伽补罗时期',
      'From the Sui invasion under Liu Fang (605), which sacked the capital: the court at Simhapura (Trà Kiệu), Sambhuvarman and Kandarpadharma, and the troubles after Prabhasadharma\'s murder (645).',
      '自隋将刘方攻破都城（605年）起：都僧伽补罗（茶荞），商菩跋摩与范头黎，范镇龙遇害（645年）后之乱。'),
    P(653, 757, 'Vikrantavarman\'s line', '毗建陀跋摩一系',
      'From Vikrantavarman I (Prakasadharma, 653), who took the title rajadiraja: the Mỹ Sơn foundations of the 7th century and embassies to Tang, until the end of the line with Rudravarman II (757).',
      '自始称“万王之王”之毗建陀跋摩一世（波罗迦含达摩，653年）起：7世纪美山诸庙，遣使于唐，至律陀罗跋摩二世绝嗣（757年）止。'),
    P(757, 854, 'Huanwang (southern dynasty)', '环王（南方王朝）',
      'From Prithivindravarman (757), whose southern dynasty ruled from Virapura and was called Huanwang by the Tang: Javanese raids (774, 787) and Harivarman I\'s wars with Tang Annam.',
      '自毕底邠陀罗跋摩（757年）起，南方王朝都毗罗补罗，唐称环王：爪哇来袭（774、787年），诃梨跋摩一世与唐安南交战。'),
    P(854, 989, 'Indrapura dynasty', '因陀罗补罗王朝',
      'From Indravarman II (854), who founded Indrapura and the Buddhist monastery of Đồng Dương (875): the classical art of Mỹ Sơn and relations with Java, until Lê Hoàn\'s sack of Indrapura (982) and Lưu Kế Tông\'s usurpation in the north (986–989).',
      '自因陀罗跋摩二世（854年）建因陀罗补罗与同阳佛寺（875年）起：美山古典艺术，与爪哇往来，至黎桓攻破因陀罗补罗（982年）及刘继宗据北方篡位（986—989年）。'),
    P(989, 1044, 'Vijaya and the northern wars', '毗阇耶与北方战争',
      'From Harivarman II (989), who ended Lưu Kế Tông\'s usurpation: the capital moved to Vijaya (c. 1000) and the wars with Đại Việt, until Lý Thái Tông\'s sack of Vijaya (1044).',
      '自终结刘继宗篡位之诃梨跋摩二世（989年）起：迁都毗阇耶（约1000年），与大越交战，至李太宗攻破毗阇耶（1044年）止。'),
    P(1044, 1074, 'Jaya Paramesvaravarman I\'s dynasty', '阇耶波罗密首罗跋摩一世王朝',
      'From Jaya Paramesvaravarman I (1044), a ruler from the south: rebuilding after the Lý sack, until Rudravarman III\'s capture by Lý Thánh Tông and the cession of three northern districts (1069).',
      '自南方之阇耶波罗密首罗跋摩一世（1044年）起：李朝劫掠后重建，至律陀罗跋摩三世为李圣宗所俘并割北方三州（1069年）。'),
    P(1074, 1145, 'Harivarman IV\'s dynasty', '诃梨跋摩四世王朝',
      'From Harivarman IV (1074): victories over Đại Việt and the Khmer, Jaya Indravarman II\'s reign, until Suryavarman II\'s occupation of Vijaya (1145).',
      '自诃梨跋摩四世（1074年）起：胜大越与高棉，阇耶因陀罗跋摩二世在位，至苏利耶跋摩二世占领毗阇耶（1145年）止。'),
    P(1145, 1190, 'Jaya Harivarman I\'s dynasty', '阇耶诃梨跋摩一世王朝',
      'From the Khmer occupation of Vijaya (1145) and Jaya Harivarman I\'s reunification (1147–1150): Jaya Indravarman IV\'s sack of Yasodharapura (1177), until Jayavarman VII\'s conquest (1190).',
      '自高棉占领毗阇耶（1145年）及阇耶诃梨跋摩一世重新统一（1147—1150年）起：阇耶因陀罗跋摩四世攻破耶输陀罗补罗（1177年），至阇耶跋摩七世征服（1190年）止。'),
    P(1190, 1203, 'Khmer-installed kings', '高棉扶立之王',
      'From Jayavarman VII\'s conquest (1190): the Khmer prince Vidyanandana (Suryavarman) as king at Vijaya and Panduranga, Jaya Indravarman V, until the Khmer annexation (1203).',
      '自阇耶跋摩七世征服（1190年）起：高棉王子毗底耶难陀（苏利耶跋摩）为毗阇耶与宾童龙之王，阇耶因陀罗跋摩五世，至高棉兼并（1203年）止。'),
    P(1220, 1318, 'Restoration and the Yuan war', '复国与抗元',
      'From Jaya Paramesvaravarman II\'s restoration after the Khmer withdrawal (1220; a span after a gap): Indravarman V\'s resistance to the Yuan invasion (1283–1285) and Jaya Simhavarman III\'s cession of Ô and Lý for Princess Huyền Trân (1306).',
      '自高棉撤军后阇耶波罗密首罗跋摩二世复国（1220年；间断后之新时段）起：因陀罗跋摩五世抗元（1283—1285年），阇耶僧伽跋摩三世为娶玄珍公主割乌、里二州（1306年）。'),
    P(1318, 1390, 'Jaya Ananda and Po Binasuor', '制阿难与制蓬峨',
      'From Jaya Ananda (1318), raised after Đại Việt captured Jaya Simhavarman V: Po Binasuor (Chế Bồng Nga) sacked Thăng Long (1371, 1377–1378) until his death in battle (1390).',
      '自大越俘阇耶僧伽跋摩五世后所立之制阿难（1318年）起：制蓬峨攻破升龙（1371、1377—1378年），至其战死（1390年）止。'),
    P(1390, 1471, 'Jaya Simhavarman VI\'s dynasty', '阇耶僧伽跋摩六世王朝',
      'From Jaya Simhavarman VI (La Ngai, 1390): losses to the Hồ (1402) and the Lê, Ming embassies, until Lê Thánh Tông\'s conquest of Vijaya (1471).',
      '自阇耶僧伽跋摩六世（罗皑，1390年）起：失地于胡朝（1402年）与后黎，遣使于明，至黎圣宗攻陷毗阇耶（1471年）止。'),
    P(1471, 1611, 'Kingdom of Panduranga', '宾童龙王国',
      'From the fall of Vijaya (1471): Champa reduced to Kauthara and Panduranga under the Panduranga dynasties and tributary to the Lê, until the Nguyễn took Phú Yên (1611).',
      '自毗阇耶陷落（1471年）起：占婆仅余古笪罗与宾童龙，由宾童龙诸王统治并朝贡后黎，至阮主取富安（1611年）止。'),
    P(1611, 1693, 'Panduranga under Nguyễn pressure', '阮主压力下之宾童龙',
      'From the Nguyễn conquest of Phú Yên (1611): Po Rome (1627–1651), Kauthara lost (1653), until the Nguyễn conquest of Panduranga (1692–1693).',
      '自阮主取富安（1611年）起：婆罗美（1627—1651年），失古笪罗（1653年），至阮主征服宾童龙（1692—1693年）止。')])

# ------------------------------------------------------------------ 5. RULERS (enwiki lists: Funan "List of rulers of Funan", Chenla "List of rulers",
#     "Monarchy of Cambodia" (target of "List of monarchs of Cambodia"), "King of Champa"; zhwiki "柬埔寨君主", "占婆君主列表"
#     (after Maspero); Liang shu ch. 54 for Funan and Linyi; Britannica on the post-Angkor kings; about 90 minutes)
def R(rid, src=WZ, **f):
    d.set_ruler(rid, source=src, **f)
def ok(rid, src=WZ, reason='checked against the enwiki and zhwiki lists'):
    d.set_ruler(rid, source=src, reason=reason)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=WZ):
    f = dict(start_precision=sp, end_precision=ep, certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh)
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, source=src,
                       **{k: v for k, v in f.items() if v != ''})
LS = 'enwiki;zhwiki;liangshu54_ws'
REC = 'Reconstructed years (enwiki list); the Liang shu gives only the order of reigns'
REC_ZH = '年份为现代推定（英文维基列表）；《梁书》仅载王位次序'

# --- Funan (enwiki "Funan" § List of rulers; zhwiki "柬埔寨君主" § 扶南; Liang shu ch. 54)
if SW['D1'] == 'a':
    add(FUN, 'Soma', '柳叶', 180, 190, title='title.queen', sp='circa', ep='circa', cert='disputed', alt_en='Liuye',
        nen='Queen of the founding legend (Liang shu: Liuye); ' + REC + '; zhwiki places her before 68', nzh='立国传说中之女王（《梁书》：柳叶）；' + REC_ZH + '；中文维基置于68年以前', src=LS)
    add(FUN, 'Kaundinya I', '混填', 190, 198, sp='circa', ep='circa', cert='disputed', alt_en='Hun Tian',
        nen='Hun Tian of the Liang shu, who married Liuye; ' + REC, nzh='《梁书》之混填，娶柳叶；' + REC_ZH, src=LS)
    add(FUN, 'Hun Panhuang', '混盘况', 198, 217, sp='circa', ep='circa', cert='disputed',
        nen='Divided the towns among his sons and grandsons as "small kings"; died aged over ninety (Liang shu); ' + REC, nzh='分诸邑与子孙为“小王”，年九十余卒（《梁书》）；' + REC_ZH, src=LS)
    add(FUN, 'Panpan', '盘盘', 217, 220, sp='circa', ep='circa', cert='disputed',
        nen='Reigned three years and left the government to his general Fan Man (Liang shu); ' + REC, nzh='立三年而死，国事委大将范蔓（《梁书》）；' + REC_ZH, src=LS)
    add(FUN, 'Fan Shiman', '范蔓', 220, 228, sp='circa', ep='circa', cert='disputed', alt_en='Fan Man', alt_zh='范师蔓',
        nen='Raised by the people, styled himself Great King of Funan and conquered more than ten states (Liang shu: 范蔓); ' + REC + '; zhwiki c. 201–225', nzh='国人共举为王，自号扶南大王，攻十余国（《梁书》作范蔓）；' + REC_ZH + '；中文维基作约201—225年', src=LS)
    add(FUN, 'Fan Jinsheng', '范金生', 228, 230, sp='circa', ep='circa', cert='disputed',
        nen='Fan Man\'s heir, sent against Jinlin and killed by Fan Zhan (Liang shu); listed as a ruler by enwiki; ' + REC, nzh='范蔓太子，代伐金邻，为范旃所杀（《梁书》）；英文维基列为君主；' + REC_ZH, src=LS)
add(FUN, 'Fan Zhan', '范旃', 230, 243, sp='circa', ep='circa', cert='probable',
    nen='Fan Man\'s sister\'s son, who seized the throne; sent embassies to India and to Wu (243). enwiki lists 230–240, which the embassy of 243 contradicts', nzh='范蔓姊子，篡位自立；遣使天竺与吴（243年）。英文维基作230—240年，与243年遣使相抵触', src=LS)
add(FUN, 'Fan Chang', '范长', 243, 243, sp='circa', ep='circa', cert='probable',
    nen='Fan Man\'s son, who killed Fan Zhan and was killed by Fan Xun (Liang shu)', nzh='范蔓之子，袭杀范旃，又为范寻所杀（《梁书》）', src=LS)
add(FUN, 'Fan Xun', '范寻', 243, 287, sp='circa', ep='circa', cert='probable',
    nen='Received the Wu envoys Kang Tai and Zhu Ying and sent embassies to Jin in the Taikang era, 280–289 (Liang shu); enwiki lists 240–248 and zhwiki c. 244–289', nzh='接待吴使康泰、朱应，晋武帝太康中（280—289年）遣使（《梁书》）；英文维基作240—248年，中文维基作约244—289年', src=LS)
add(FUN, 'Chandana', '竺旃檀', 357, 357, sp='floruit', ep='floruit', alt_en='Zhu Zhantan',
    nen='Sent tame elephants to the Jin court in the first year of Shengping (357)', nzh='晋穆帝升平元年（357年）奉表献驯象', src=LS)
add(FUN, 'Kaundinya II', '憍陈如', 420, '', sp='circa', ep='unknown', cert='probable', alt_en='Qiao Chenru',
    nen='An Indian Brahmin raised as king, who "changed the system to the laws of India" (Liang shu); enwiki 420, zhwiki c. 410–434', nzh='天竺婆罗门，迎立为王，“复改制度，用天竺法”（《梁书》）；英文维基作420年，中文维基作约410—434年', src=LS)
add(FUN, 'Sri Indravarman', '持梨陀跋摩', 434, 438, sp='floruit', ep='floruit', alt_en='Chilituobamo',
    nen='Embassies to the Liu Song court in 434, 435 and 438 (zhwiki; Liang shu: in the reign of Emperor Wen of Song); enwiki 430–440', nzh='434、435、438年遣使刘宋（中文维基；《梁书》：宋文帝世）；英文维基作430—440年', src=LS)
R('R003195', src=LS, start_precision='circa', certainty='probable', alt_name_en='Kaundinya Jayavarman', alt_name_zh='憍陈如阇耶跋摩',
  note_en='Embassy to Southern Qi in the Yongming era (484); titled General Pacifying the South and King of Funan by Liang (503); died 514 (Liang shu). enwiki starts his reign in 470 (text: 480)',
  note_zh='南齐永明中（484年）遣使；梁天监二年（503年）封安南将军、扶南王；514年卒（《梁书》）。英文维基作470年即位（正文作480年）',
  reason='start precision circa; the 484 embassy is the first dated record')
R('R003196', src=LS, end_precision='circa', certainty='probable',
  note_en='Killed his legitimate younger brother to take the throne (514); embassies to Liang until 539 (Liang shu). enwiki ends his reign in 545, zhwiki in 550',
  note_zh='杀嫡弟自立（514年）；遣使于梁至539年（《梁书》）。英文维基作545年止，中文维基作550年止',
  reason='end 550 kept (zhwiki; the start of Chenla), precision circa')

# --- Chenla (enwiki "Chenla" § List of rulers: all years "c."; zhwiki "柬埔寨君主" § 真腊)
for rid in ('R004560', 'R004561', 'R004562', 'R004564', 'R004565', 'R004566', 'R004567', 'R004568', 'R004570', 'R004571'):
    R(rid, start_precision='circa', end_precision='circa', reason='enwiki gives every Chenla reign as c.; checked against zhwiki')
R('R004560', certainty='disputed', note_en='First king in the Cambodian origin legend (son of the sage Kambu and the nymph Mera); his reign is not attested in contemporary inscriptions',
  note_zh='柬埔寨起源传说中之首王（仙人甘菩与天女弥罗之子）；其在位无同时代碑铭佐证', reason='legendary: certainty disputed')
R('R004561', certainty='disputed', note_en='Son of Srutavarman in the origin legend; gave his name to Sreshthapura (Vat Phou)', note_zh='起源传说中室利多跋摩为舍鲁塔跋摩之子；室利多补罗（瓦普）以之得名', reason='legendary: certainty disputed')
R('R004563', title_id='title.queen', start_precision='circa', end_precision='circa', certainty='disputed',
  note_en='A semi-legendary queen regnant (enwiki)', note_zh='半传说之女王（英文维基）', reason='title: queen regnant (enwiki "Kambuja-raja-lakshmi")')
R('R004569', title_id='title.queen', start_precision='circa', end_precision='circa', name_zh='阇耶提鞞',
  note_en='Queen regnant, attested in 713 (enwiki)', note_zh='女王，713年有载（英文维基）', reason='title: queen regnant (enwiki "Jayadevi"); zhwiki 阇耶提鞞女王')
R('R004570', note_en='The last king of Water Chenla, beheaded by the king of Zabag (Java), according to the Arab account (enwiki)',
  note_zh='水真腊末王，据阿拉伯记载为阇婆格（爪哇）王所斩（英文维基）', reason='note')
add(CHE, 'Pushkaraksha', '补什加罗娑', 713, 730, title='title.maharaja', sp='circa', ep='circa',
    nen='Ruler at Aninditapura after the division (Separation Period); zhwiki 716–730', nzh='分裂后都阿宁迭多补罗（分治时期）；中文维基作716—730年')
add(CHE, 'Shambhuvarman', '商菩跋摩', 730, 760, title='title.maharaja', sp='circa', ep='circa')
add(CHE, 'Rajendravarman I', '罗贞陀罗跋摩一世', 760, 770, title='title.maharaja', sp='circa', ep='circa', nen='zhwiki 760–780', nzh='中文维基作760—780年')

# --- Cambodia, Angkor (enwiki "Monarchy of Cambodia" § Khmer Empire; "Khmer Empire" § List of rulers; zhwiki "柬埔寨君主")
for rid in ('R006020', 'R006021', 'R006022', 'R006023', 'R006024', 'R006025', 'R006026', 'R006027', 'R006028', 'R006029',
            'R006031', 'R006032', 'R006033', 'R006035', 'R006040', 'R006042', 'R006044', 'R006045'):
    ok(rid)
R('R006019', certainty='disputed', note_en='Reign to 835 in the "Khmer Empire" list and zhwiki (the reading of Jacques and Vickery); 850 in "Monarchy of Cambodia" and the infobox (Coedès)',
  note_zh='“高棉帝国”条目与中文维基作在位至835年（雅克、维克里之说）；“柬埔寨君主制”条目与信息框作850年（戈岱司之说）', reason='both readings noted; 835 kept')
R('R006022', note_en='zhwiki 889–900; the enwiki lists give 889–910', note_zh='中文维基作889—900年；英文维基诸表作889—910年', reason='note')
R('R006030', end=1006, note_en='Contested the throne with Suryavarman I; his inscriptions run to 1010–1011 (enwiki "Khmer Empire": three kings ruled at once 1001–1006)',
  note_zh='与苏利耶跋摩一世争位；其碑铭延至1010—1011年（英文维基“高棉帝国”：1001—1006年三王并立）', reason='end 1010 -> 1006 (both enwiki lists, zhwiki)')
R('R006034', certainty='disputed', note_en='1080 in "Monarchy of Cambodia" and zhwiki; 1090 in the "Khmer Empire" list. A usurper from Vimayapura (Phimai)',
  note_zh='“柬埔寨君主制”与中文维基作1080年；“高棉帝国”表作1090年。出自毗摩耶补罗（披迈）之篡位者', reason='disputed start noted')
add(CAM, 'Nripatindravarman', '尼利波丁陀罗跋摩', 1080, 1113, title='title.maharaja', role='rival_claimant', cert='disputed',
    nen='Listed beside Jayavarman VI in "Monarchy of Cambodia" (1080–1113); a rival king of the Angkor line', nzh='“柬埔寨君主制”与阇耶跋摩六世并列（1080—1113年）；吴哥一系之对立君主')
R('R006036', end=1150, note_en='Last dated inscription 1145; reign to 1150 in "Monarchy of Cambodia", the infobox and zhwiki (1145 in the "Khmer Empire" list)',
  note_zh='最后纪年碑铭为1145年；“柬埔寨君主制”、信息框与中文维基作在位至1150年（“高棉帝国”表作1145年）', reason='end 1145 -> 1150 (list and zhwiki)')
R('R006037', end=1156, certainty='disputed', note_en='1150–1156 in "Monarchy of Cambodia" and zhwiki; 1150–1160 in the "Khmer Empire" list',
  note_zh='“柬埔寨君主制”与中文维基作1150—1156年；“高棉帝国”表作1150—1160年', reason='end 1160 -> 1156 (list and zhwiki)')
R('R006038', start=1156, end=1165, certainty='disputed', note_en='1156–1165 in "Monarchy of Cambodia" and zhwiki; 1160–1167 in the "Khmer Empire" list; overthrown by his minister Tribhuvanadityavarman',
  note_zh='“柬埔寨君主制”与中文维基作1156—1165年；“高棉帝国”表作1160—1167年；为大臣特里布婆那迭多跋摩所推翻', reason='1160–1167 -> 1156–1165')
R('R006039', start=1165, certainty='disputed', note_en='Killed in the Cham sack of Yasodharapura (1177); start 1165 in "Monarchy of Cambodia" and zhwiki, 1167 in the "Khmer Empire" list',
  note_zh='死于占婆攻破耶输陀罗补罗（1177年）；“柬埔寨君主制”与中文维基作1165年即位，“高棉帝国”表作1167年', reason='start 1167 -> 1165')
R('R006041', start=1218, reason='start 1219 -> 1218 ("Monarchy of Cambodia", zhwiki)')
R('R006043', note_en='Overthrew his father-in-law Jayavarman VIII and made Theravāda Buddhism the state religion; zhwiki 1295–1307',
  note_zh='推翻其岳父阇耶跋摩八世，立上座部佛教为国教；中文维基作1295—1307年', reason='note')
CHRON = ('Royal Chronicles chronology ("Monarchy of Cambodia"); Britannica: the years after Angkor are "a confusing mixture of uncertain dates"',
         '王家编年史纪年（“柬埔寨君主制”）；大英百科：吴哥以后之年代“混杂着不确定的日期”')
SRC_CH = 'enwiki;zhwiki;britannica'
R('R006046', src=SRC_CH, name_en='Trasak Paem', name_zh='达柴·帕恩', start=1336, end=1340, alt_name_en='Sri Suriyobandhu', alt_name_zh='室利苏利耶般度',
  certainty='disputed', note_en='First king of the Royal Chronicles (the "sweet cucumber" founder); ' + CHRON[0], note_zh='王家编年史之首王（“甜瓜王”）；' + CHRON[1],
  reason='was "Jayavarman Paramesvara 1336–1346"; the list names the 1336 king Trasak Paem (1336–1340)')
R('R006047', src=SRC_CH, start=1340, end=1346, certainty='disputed', note_en=CHRON[0], note_zh=CHRON[1], reason='1346–1351 -> 1340–1346')
R('R006048', src=SRC_CH, start=1346, end=1347, certainty='disputed', note_en=CHRON[0], note_zh=CHRON[1], reason='1351–1357 -> 1346–1347')
add(CAM, 'Lompong Reachea', '兰蓬罗阇', 1347, 1352, title='title.maharaja', cert='disputed', nen='Followed by Ayutthaya\'s occupation (1352–1357); ' + CHRON[0], nzh='其后为阿瑜陀耶占领（1352—1357年）；' + CHRON[1], src=SRC_CH)
R('R006049', src=SRC_CH, name_en='Soryavong', name_zh='苏利耶旺', start=1357, end=1363, certainty='disputed', note_en=CHRON[0], note_zh=CHRON[1],
  reason='was "Borom Reachea I 1357–1362"; the list names the king of 1357–1363 Soryavong')
R('R006050', src=SRC_CH, name_en='Borom Reameathiptei', name_zh='婆罗摩罗摩', start=1363, end=1373, alt_name_en='Parama Ramadhipati', alt_name_zh='',
  certainty='disputed', note_en=CHRON[0], note_zh=CHRON[1], reason='was "Treiak Reachea 1362–1393"; the list has Borom Reameathiptei 1363–1373 and Thomma Saok 1373–1393')
add(CAM, 'Thomma Saok', '达摩输', 1373, 1393, title='title.maharaja', cert='disputed', alt_en='Dhammasoka',
    nen='Followed by Ayutthaya\'s occupation (1393–1394); ' + CHRON[0], nzh='其后为阿瑜陀耶占领（1393—1394年）；' + CHRON[1], src=SRC_CH)
if SW['D2'] == 'a':
    R('R006051', src=SRC_CH, start=1394, alt_name_en='Borom Reachea I', alt_name_zh='',
      note_en='Abandoned Angkor after the siege of 1431 and reigned on at Basan and Phnom Penh; the "Khmer Empire" list has In Reachea 1394–c. 1421 and Ponhea Yat 1405–1431. ' + CHRON[0],
      note_zh='1431年之围后弃吴哥，续在巴桑、金边为王；“高棉帝国”表作因列治亚1394—约1421年、波涅亚1405—1431年。' + CHRON[1], reason='start 1393 -> 1394')
else:
    add(CAM, 'In Reachea', '因列治亚', 1394, 1421, title='title.maharaja', ep='circa', cert='disputed', nen='"Khmer Empire" list only; ' + CHRON[0], nzh='仅见于“高棉帝国”表；' + CHRON[1], src=SRC_CH)
    R('R006051', src=SRC_CH, start=1405, alt_name_en='Borom Reachea I', alt_name_zh='', certainty='disputed',
      note_en='Start 1405 as in the "Khmer Empire" list (1394 in "Monarchy of Cambodia"); abandoned Angkor after 1431. ' + CHRON[0],
      note_zh='依“高棉帝国”表作1405年即位（“柬埔寨君主制”作1394年）；1431年后弃吴哥。' + CHRON[1], reason='start 1393 -> 1405 (D2 b)')

# --- Cambodia after Angkor ("Monarchy of Cambodia" §§ Chaktomuk, Longvek, Srei Santhor, Oudong eras; zhwiki; Britannica)
def C(rid, **f):
    f.setdefault('certainty', 'disputed')
    f.setdefault('note_en', CHRON[0]); f.setdefault('note_zh', CHRON[1])
    R(rid, src=SRC_CH, **f)
def Cadd(en, zh, s, e, role='monarch', alt_en='', alt_zh='', nen='', nzh=''):
    return add(CAM, en, zh, s, e, title='title.king', role=role, cert='disputed', alt_en=alt_en, alt_zh=alt_zh,
               nen=(nen + '; ' if nen else '') + CHRON[0], nzh=(nzh + '；' if nzh else '') + CHRON[1], src=SRC_CH)
C('R014159', alt_name_en='Narayanaraja I', reason='checked (1463–1469)')
C('R014160', end=1475, alt_name_en='Rama Rajadhipati', reason='end 1479 -> 1475')
Cadd('Srei Soriyotei', '室利苏利约台', 1472, 1475, role='rival_claimant', alt_en='Sri Suriyodaya', nen='Rival king listed beside Srei Reachea')
C('R014161', start=1476, alt_name_en='Dhammaraja I', reason='start 1479 -> 1476')
C('R014162', name_en='Srei Sukonthor', name_zh='斯雷·索空托', alt_name_en='Sri Sugandhara I', reason='was "Neay Kan 1504–1512": the list names the king of 1504–1512 Srei Sukonthor; Neay Kan (Sdach Korn) reigned from 1512')
Cadd('Sdach Korn', '斯达甘', 1512, 1525, alt_en='Srei Chettha', nen='A usurper outside the royal house; 1512–1525 (enwiki "Sdach Korn"), 1512–1521 in the list; civil war with Ang Chan I from 1516', nzh='王室以外之篡位者；1512—1525年（英文维基“斯达甘”），列表作1512—1521年；1516年起与安赞一世内战')
C('R014163', start=1516, certainty='probable', note_en='Fought Sdach Korn from 1516 and won (1525); moved the capital to Longvek (Britannica: palace there in 1553)',
  note_zh='1516年起与斯达甘交战并获胜（1525年）；迁都洛韦（大英百科：1553年建宫于此）', reason='start 1512 -> 1516')
C('R014164', name_en='Baraminreachea', name_zh='巴拉明列治亚', alt_name_en='Paramindaraja', reason='renamed as in the list (Barom Reachea II is the king of 1597–1599)')
C('R014165', end=1584, reason='end 1594 -> 1584 (list; Satha I fled at the fall of Longvek in 1594)')
C('R014166', start=1584, end=1594, reason='1594–1596 -> 1584–1594')
Cadd('Preah Ram I', '普列兰一世', 1594, 1596, alt_en='Reamea Cheung Prey')
Cadd('Preah Ram II', '普列兰二世', 1596, 1597, alt_en='Keo Ban On')
C('R014167', name_en='Barom Reachea II', name_zh='巴龙列谢二世', start=1597, end=1599, alt_name_en='Ponhea Ton', reason='was "Barom Reachea III 1596–1599"')
C('R014168', name_en='Barom Reachea III', name_zh='巴龙列谢三世', start=1599, end=1600, alt_name_en='Ponhea An', reason='was "Barom Reachea IV 1599–1600"')
Cadd('Kaev Hua I', '乔华一世', 1600, 1603, alt_en='Ponhea Nhom')
Cadd('Barom Reachea IV', '巴龙列谢四世', 1603, 1618, alt_en='Srei Soriyopor')
C('R014169', reason='checked (1618–1628)')
C('R014170', name_en='Thommo Reachea II', name_zh='托摩列谢二世', start=1628, end=1631, alt_name_en='Ponhea To',
  reason='was "Outey Reachea I 1628–1640": Outey was the regent (uparat); the list has Ponhea To 1628–1631 and Ponhea Nou 1631–1640')
Cadd('Ang Tong Reachea', '安通列治亚', 1631, 1640, alt_en='Ponhea Nou')
C('R014171', reason='checked (1640–1642)')
C('R014172', name_en='Reameathiptei I', name_zh='列密提巴迭一世', alt_name_en='Sultan Ibrahim', reason='renamed as in the list (Ramadhipati I; converted to Islam)')
C('R014173', reason='checked (1658–1672)')
C('R014174', reason='checked (1672–1673)')
C('R014175', reason='checked (1673–1674)')
C('R014176', name_en='Ang Nan', name_zh='安南', end=1674, alt_name_en='Batom Reachea III', reason='1674–1675 -> 1674; renamed (the list keeps "Ang Non II" for the king of 1775–1779)')
C('R014177', reason='checked (first reign 1675–1695)')
C('R014178', name_en='Outey I', name_zh='乌迭一世', end=1696, alt_name_en='Ang Yong', reason='was "Outey Reachea II 1695–1699": the list has Outey I 1695–1696, then Chey Chettha IV again')
Cadd('Chey Chettha IV', '哲塔四世', 1696, 1699, nen='Second reign')
C('R014179', end=1700, alt_name_en='Parama Ramadhipati', reason='1699–1701 -> 1699–1700 (first reign)')
C('R014181', name_en='Chey Chettha IV', name_zh='哲塔四世', start=1700, end=1702, note_en='Third reign; ' + CHRON[0], note_zh='第三次在位；' + CHRON[1],
  reason='was "Chey Chettha V 1702–1703": the list gives the reign of 1700–1702 to Chey Chettha IV (Chey Chettha V is Ang Snguon, 1749–1755)')
C('R014180', name_en='Thommo Reachea III', name_zh='托摩列谢三世', start=1702, end=1703, alt_name_en='Ang Tham', reason='was "Thommo Reachea II 1701–1702" (first reign of Ang Tham)')
C('R014182', name_en='Chey Chettha IV', name_zh='哲塔四世', start=1703, end=1706, note_en='Fourth reign; ' + CHRON[0], note_zh='第四次在位；' + CHRON[1],
  reason='was "Thommo Reachea III 1703–1747", which merged three kings\' reigns')
Cadd('Thommo Reachea III', '托摩列谢三世', 1706, 1709, alt_en='Ang Tham', nen='Second reign')
Cadd('Ang Em', '安恩', 1710, 1722, alt_en='Parama Ramadhipati', nen='Second reign')
Cadd('Satha II', '萨达二世', 1722, 1736, alt_en='Ang Chey', nen='First reign')
Cadd('Thommo Reachea III', '托摩列谢三世', 1736, 1747, alt_en='Ang Tham', nen='Third reign')
C('R014183', reason='checked (1747)')
C('R014184', start=1748, end=1749, alt_name_en='Ramadhipati III', reason='1747–1757 -> 1748–1749 (first reign; the second is 1755–1758)')
Cadd('Satha II', '萨达二世', 1749, 1749, alt_en='Ang Chey', nen='Second reign')
Cadd('Chey Chettha V', '哲塔五世', 1749, 1755, alt_en='Ang Snguon')
Cadd('Ang Tong', '安东', 1755, 1758, alt_en='Ramadhipati III', nen='Second reign')
C('R023514', name_zh='乌迭二世', alt_name_en='Ang Ton', reason='checked (1758–1775)')
C('R023515', name_en='Ang Non II', name_zh='安农二世', alt_name_en='Ream Reachea', reason='renamed as in the list (Ang Non II)')
C('R023516', end=1782, alt_name_en='Narayanaraja III', certainty='probable', reason='1779–1796 -> 1779–1782 (first reign; in Bangkok 1782–1794)')
add(CAM, 'Ang Eng', '安英', 1794, 1796, title='title.king', alt_en='Narayanaraja III', cert='probable',
    nen='Second reign, restored by Siam in exchange for Battambang and Siem Reap (Britannica)', nzh='第二次在位，暹罗扶立并以马德望与暹粒为代价（大英百科）', src=SRC_CH)
C('R023517', certainty='probable', alt_name_en='Outey Reachea III', note_en='Regency during his minority 1796–1806; died 1834, after which Vietnam made Cambodia the province of Trấn Tây',
  note_zh='1796—1806年年幼由摄政；1834年卒，其后越南改柬埔寨为镇西省', reason='checked (1806–1834)')
C('R023518', certainty='probable', note_en='Installed with Siamese support in 1841 and crowned in 1848 after the Vietnamese troops left (Britannica); the list counts his reign from the coronation',
  note_zh='1841年在暹罗支持下即位，越军撤走后于1848年加冕（大英百科）；列表自加冕计其在位', reason='start 1841 kept (span 2)')
C('R023519', certainty='certain', note_en='Reigned from 19 October 1860; signed the French protectorate treaty on 11 August 1863 (continued under the protectorate, P01145)',
  note_zh='1860年10月19日即位；1863年8月11日签订法国保护条约（保护国时期见P01145）', reason='checked (1860–1863)')

# --- Champa (enwiki "King of Champa" § List of kings; zhwiki "占婆君主列表" (after Maspero); Liang shu ch. 54 for Linyi)
MS = 'enwiki;zhwiki;maspero1928'
LSC = 'enwiki;zhwiki;liangshu54_ws'
R('R003251', src=LSC, title_id='title.king', note_en='Qu Lian / Qu Da of the Chinese sources, who killed the county magistrate of Xianglin and made himself king (Liang shu)', note_zh='中国史籍作区连、区达，杀象林县令自立为王（《梁书》）', reason='title king (Chinese 王)')
R('R003252', src=LSC, title_id='title.king', name_zh='范熊', reason='name_zh 范雄 -> 范熊 (Liang shu: 立外甥范熊; zhwiki)')
add(CHA, 'Phạm Dật', '范逸', '', 337, sp='unknown', alt_en='Fan Yi', nen='Son of Fan Xiong; died in the third year of Xiankang (337, Liang shu); enwiki "?–336"', nzh='范熊之子；咸康三年（337年）卒（《梁书》）；英文维基作“?—336年”', src=LSC)
R('R003253', src=LSC, title_id='title.king', start=337, alt_name_en='Fan Wen', note_en='A slave of a Rinan chief who usurped the throne on Fan Yi\'s death (337); died 349 (Liang shu)', note_zh='日南夷帅家奴，范逸死后篡立（337年）；349年卒（《梁书》）', reason='start 336 -> 337 (Liang shu: 咸康三年)')
R('R003254', src=LSC, title_id='title.king', alt_name_en='Fan Fo', reason='checked; title king')
R('R003255', src=LSC, title_id='title.maharaja', alt_name_en='Fan Huda', alt_name_zh='范胡达', note_en='Founder of the Mỹ Sơn sanctuary (Bhadreśvara); Fan Huda (Jin shu) or Xuda (Liang shu)', note_zh='美山圣地（拔陀罗首罗）之创建者；《晋书》作范胡达，《梁书》作须达', reason='title maharaja (Sanskrit inscriptions)')
add(CHA, 'Manorathavarman', '范文敌', '', 420, title='title.maharaja', sp='unknown', alt_en='Fan Wendi', nen='Killed by the Funanese prince Dang Genchun (Liang shu); enwiki "?–420"', nzh='为扶南王子当根纯所杀（《梁书》）；英文维基作“?—420年”', src=LSC)
for rid in ('R003256', 'R003257', 'R003258', 'R003259', 'R003260', 'R003261'):
    R(rid, src=LSC, title_id='title.king', reason='checked; title king (known from Chinese records)')
R('R003259', src=LSC, note_en='Son of a Funanese king, who seized the throne (Liang shu); the years follow Maspero', note_zh='扶南王子，篡夺王位（《梁书》）；年份依马司培罗', reason='note')
for rid in ('R003262', 'R003263', 'R003264', 'R003265', 'R003266'):
    R(rid, src=MS, title_id='title.maharaja', reason='checked; title maharaja')
add(CHA, 'Prabhasadharma', '范镇龙', 645, '', title='title.maharaja', ep='unknown', nen='Murdered by a minister in 645 (enwiki list: 645–?)', nzh='645年为大臣所弑（英文维基列表：645—?年）', src=MS)
add(CHA, 'Daughter of Kandarpadharma', '头黎之女', '', 653, title='title.queen', sp='unknown', cert='probable',
    nen='Raised as queen after the murder of Prabhasadharma (Xin Tang shu, as in the enwiki list); zhwiki lists Isanavarman (?–653) instead', nzh='范镇龙遇弑后被立为女王（《新唐书》，英文维基列表）；中文维基此位作伊萨那跋摩（?—653年）', src=MS)
R('R003267', src=MS, title_id='title.rajadiraja', alt_name_en='Prakasadharma', alt_name_zh='诸葛地', note_en='Changed the royal title from maharaja to rajadiraja (enwiki "King of Champa")', note_zh='将王号由“摩诃罗阇”改为“万王之王”（英文维基“占婆国王”）', reason='title rajadiraja (introduced by him)')
add(CHA, 'Naravahanavarman', '那罗婆诃那跋摩', 686, '', title='title.rajadiraja', ep='unknown', src=MS)
for rid in ('R003268', 'R003269'):
    R(rid, src=MS, reason='checked')
R('R003270', src=MS, start=757, name_en='Prithivindravarman', name_zh='毕底邠陀罗跋摩', reason='start 758 -> 757 (both lists)')
add(CHA, 'Satyavarman', '萨多跋摩', 770, 787, title='title.rajadiraja', src=MS)
add(CHA, 'Indravarman I', '因陀罗跋摩一世', 787, 801, title='title.rajadiraja', src=MS)
R('R003271', src=MS, reason='checked')
add(CHA, 'Vikrantavarman III', '毗建陀跋摩三世', 817, 854, title='title.rajadiraja', src=MS)
R('R003272', src=MS, end=898, reason='end 893 -> 898 (both lists)')
add(CHA, 'Jaya Simhavarman I', '阇耶僧伽跋摩一世', 898, 903, title='title.rajadiraja', src=MS)
add(CHA, 'Saktivarman', '萨克提跋摩', 904, 905, title='title.rajadiraja', src=MS)
R('R003273', src=MS, name_en='Bhadravarman III', name_zh='婆陀伐摩三世', start=905, end=917, reason='was "Bhavavarman 903–910": the lists have Bhadravarman III 905–917')
R('R003274', src=MS, start=918, reason='start 910 -> 918 (both lists)')
R('R003275', src=MS, reason='checked (959–965)')
R('R003276', src=MS, start=965, reason='start 972 -> 965 (both lists)')
R('R003277', src=MS, reason='checked (982–986)')
add(CHA, 'Lưu Kế Tông', '刘继宗', 986, 989, title='title.king', role='rival_claimant', alt_en='Liu Jizong',
    nen='A Vietnamese officer who seized power in northern Champa after Lê Hoàn\'s invasion (enwiki "Lưu Kế Tông": 986–989; the list 986–988)', nzh='黎桓入侵后在占婆北部夺权之越南军官（英文维基“刘继宗”：986—989年；列表作986—988年）', src=MS)
R('R003278', src=MS, reason='checked (989–997)')
R('R003279', src=MS, alt_name_en='Yang Pu Ku Vijaya Sri', alt_name_zh='杨普俱毗茶室离', reason='checked; alternative name as in the lists')
R('R003280', src=MS, end=1018, reason='end 1010 -> 1018 (both lists)')
R('R003281', src=MS, start=1018, end=1030, alt_name_en='Yang Pu Ku Sri', alt_name_zh='', reason='1010–1018 -> 1018–1030 (the lists\' Yang Pu Ku Sri)')
R('R003282', src=MS, start=1030, end=1041, reason='1018–1030 -> 1030–1041 (enwiki; zhwiki ?–1041)')
R('R003283', src=MS, start=1041, note_en='Killed in Lý Thái Tông\'s invasion (1044)', note_zh='死于李太宗入侵（1044年）', reason='start 1030 -> 1041 (both lists)')
R('R003284', src=MS, reason='checked (1044–1060)')
add(CHA, 'Bhadravarman IV', '婆陀伐摩四世', 1060, 1061, title='title.rajadiraja', src=MS)
for rid in ('R003285', 'R003286', 'R003287', 'R003288', 'R003289', 'R003290', 'R003291', 'R003292', 'R003293', 'R003294', 'R003295',
            'R003297', 'R003299', 'R003300', 'R003301', 'R003302', 'R003303', 'R003304', 'R003305', 'R003306', 'R003307', 'R003308',
            'R003309', 'R003311', 'R003312', 'R003313', 'R003314', 'R003315', 'R003316'):
    R(rid, src=MS, reason='checked against the enwiki and zhwiki lists')
for rid in ('R003296', 'R003298'):
    R(rid, src=MS, alt_name_en='Vidyanandana', alt_name_zh='毗底耶难陀',
      note_en='Khmer prince installed by Jayavarman VII (1190), king at Vijaya and then at Panduranga until the annexation (1203)', note_zh='阇耶跋摩七世所立之高棉王子（1190年），先后为毗阇耶与宾童龙之王，至兼并（1203年）', reason='note')
R('R003310', src=MS, end='', end_precision='unknown', reason='end 1446 -> unknown (both lists: 1441–?)')
R('R003307', src=MS, alt_name_en='Chế Bồng Nga', alt_name_zh='制蓬峨', reason='alternative name')
# Panduranga kings (enwiki and zhwiki lists after the Panduranga chronicle (Sakkarai dak rai patao); dates from a 19th-century chronicle)
PCH = ('Panduranga chronicle date (enwiki and zhwiki lists)', '宾童龙编年史所载年份（英文、中文维基列表）')
for en, zh, s, e, extra_en, extra_zh in [
        ('Po Kabrah', '婆格布拉', 1460, 1494, 'King at Panduranga from 1460, beside the kings at Vijaya until 1471–1474', '1460年起为宾童龙王，至1471—1474年与毗阇耶之王并立'),
        ('Po Kabih', '婆格比', 1494, 1530, '', ''), ('Po Karutdrak', '婆卡鲁特拉', 1530, 1536, '', ''),
        ('Po Maha Sarak', '婆摩诃沙拉', 1536, 1541, '', ''), ('Po Kunarai', '婆古那莱', 1541, 1553, '', ''), ('Po At', '婆乙', 1553, 1579, '', ''),
        ('Po Klaong Halau', '婆克朗哈劳', 1579, 1603, '', ''), ('Po Nit', '婆尼', 1603, 1613, '', ''), ('Po Jai Paran', '婆斋巴兰', 1613, 1618, '', ''),
        ('Po Aih Khang', '婆艾康', 1618, 1622, '', ''), ('Po Klaong Mah Nai', '婆克朗如来', 1622, 1627, '', ''),
        ('Po Rome', '婆罗美', 1627, 1651, 'Muslim name Sultan Abdul Hamid Shah (enwiki "Po Rome")', '穆斯林名苏丹阿卜杜勒·哈米德沙（英文维基“婆罗美”）'),
        ('Po Nraop', '婆抋', 1651, 1653, '', ''), ('Po Saktiraydapaghoh', '婆萨地莱达巴果', 1654, 1657, '', ''), ('Po Jatamah', '婆扎达玛', 1657, 1659, '', '')]:
    add(CHA, en, zh, s, e, title='title.rajadiraja', cert='probable', nen=(extra_en + '; ' if extra_en else '') + PCH[0], nzh=(extra_zh + '；' if extra_zh else '') + PCH[1], src=WZ)
R('R023525', src=WZ, end=1692, name_en='Po Saot', certainty='probable', note_en='Captured by the Nguyễn in 1692; Panduranga was annexed in 1693 and became the principality of Thuận Thành (1695). ' + PCH[0],
  note_zh='1692年为阮主所俘；宾童龙于1693年被兼并，1695年改为顺城镇。' + PCH[1], reason='end 1693 -> 1692 (both lists)')

# V14: an English alternative name needs a Chinese one; where none is given, the Chinese name of the row serves (as S102)
for r in [x for x in d.t['rulers'] if x['polity_id'] in ALL and x['alt_name_en'] and not x['alt_name_zh']]:
    d.rename_ruler(r['ruler_id'], alt_name_zh=r['name_zh'], reason='alt_name_zh from name_zh (V14)')

# ------------------------------------------------------------------ 6. attributes (§7): capitals, government type, religion, languages, ethnic groups
def term(pid_, en, zh, modern_en, modern_zh, country, req='', nen='', nzh=''):
    if not any(t['id'] == pid_ for t in d.t['vocab/places']):
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source=W, note_en=nen, note_zh=nzh)
    if req:
        d.request_wikidata('places', pid_, req)
term('place.hariharalaya', 'Hariharalaya', '诃里诃罗洛耶', 'Roluos', '罗洛士', 'KHM', 'Hariharalaya')
term('place.koh_ker', 'Koh Ker', '贡开', 'Koh Ker', '贡开', 'KHM', 'Koh Ker', 'Lingapura, Jayavarman IV\'s capital (928–944)', '林伽补罗，阇耶跋摩四世之都（928—944年）')
term('place.longvek', 'Longvek', '洛韦', 'Longvek', '洛韦', 'KHM', 'Longvek')
term('place.srei_santhor', 'Srei Santhor', '斯雷桑托', 'Srey Santhor', '斯雷桑托', 'KHM', 'Srey Santhor district', 'Royal seat after the fall of Longvek (1594–1620), with Lvea Aem; also Basan of the 1430s', '洛韦陷落后之王都（1594—1620年），兼罗韦恩；亦即1430年代之巴桑')
term('place.oudong', 'Oudong', '乌东', 'Oudong', '乌东', 'KHM', 'Oudong')
term('place.kandapurpura', 'Kandapurpura', '犍陀补罗', 'near Huế', '顺化附近', 'VNM', '', 'Capital of Linyi before 605; location disputed (near Huế)', '605年前林邑之都；位置有争议（顺化附近）')
term('place.simhapura', 'Simhapura', '僧伽补罗', 'Trà Kiệu', '茶荞', 'VNM', 'Trà Kiệu')
term('place.virapura', 'Virapura', '毗罗补罗', 'near Phan Rang', '藩朗附近', 'VNM', '', 'Capital of the southern (Huanwang) dynasty, 757–875; location uncertain', '南方（环王）王朝之都，757—875年；位置不确定')
term('place.indrapura_champa', 'Indrapura', '因陀罗补罗', 'Đồng Dương', '同阳', 'VNM', 'Indrapura (Champa)')
term('place.panduranga', 'Panduranga', '宾童龙', 'Phan Rang–Tháp Chàm', '藩朗－塔占', 'VNM', 'Phan Rang–Tháp Chàm')
for pid_, req in [('place.vijaya', 'Vijaya (Champa)'), ('place.isanapura', 'Isanapura'), ('place.vyadhapura', 'Vyadhapura'),
                  ('place.yasodharapura', 'Angkor'), ('place.champasak', 'Champasak (town)')]:
    d.request_wikidata('places', pid_, req)
d.add_term('languages', id='lang.pali', en='Pali', zh='巴利语', parent='lang.indo_aryan', level='language', iso639_3='pli', glottocode='pali1273', source=W)
d.request_wikidata('languages', 'lang.pali', 'Pali')

for pid in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source=W)

def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src=W, sp='', ep=''):
    # one row per span the period touches (V10: attributes stay inside the spans; gaps 1203–1220 Champa, 1834–1841 Cambodia)
    spans_ = sorted(((int(x['start']), int(x['end'])) for x in d.spans(pid)))
    pieces = [(max(s, a), min(e, b)) for a, b in spans_ if not (e < a or s > b)]
    for k, (s1, e1) in enumerate(pieces):
        kw = {kk: v for kk, v in dict(certainty=cert, note_en=nen if k == 0 else '', note_zh=nzh if k == 0 else '',
                                      start_precision=sp if s1 == s else '', end_precision=ep if e1 == e else '').items() if v}
        d.add_attribute(pid, attr, val, role, start=s1, end=e1, is_primary=primary if k == 0 else 'false', source=src, **kw)

# Funan
att(FUN, 'government_type', 'gov.mon.feudal', '', 50, 627, 'true', 'A paramount king over "small kings" governing the towns (Liang shu); Indian-style kingship from Kaundinya II', '大王统领分治诸邑之“小王”（《梁书》）；憍陈如二世起行天竺式王制', 'probable', 'enwiki;liangshu54_ws', sp='circa', ep='circa')
att(FUN, 'capital', 'place.vyadhapura', 'seat', 50, 550, 'true', 'Temu (特牧) of the Chinese sources, identified by Coedès with Vyadhapura near Ba Phnom; the king moved south to Nafuna after Chenla took it', '中国史籍之特牧，戈岱司比定为巴普农附近之毗耶陀补罗；真腊取之后国王南迁那弗那', 'disputed', 'enwiki;liangshu54_ws', sp='circa', ep='circa')
att(FUN, 'ethnic_group', 'eth.khmer', 'ruling', 50, 627, 'true', 'Vickery: "impossible to assert that Funan … and its dominant groups were anything but Khmer"; the evidence is indirect', '维克里：“无法断言扶南及其统治群体不是高棉人”；证据为间接', 'disputed', sp='circa', ep='circa')
att(FUN, 'language', 'lang.sanskrit', 'official', 420, 627, 'true', 'Sanskrit inscriptions of the 5th–6th centuries (Gunavarman, Rudravarman)', '5—6世纪梵文碑铭（求那跋摩、留陀跋摩）', sp='circa', ep='circa')
att(FUN, 'language', 'lang.old_khmer', 'predominant', 50, 627, 'false', 'Proto-Khmeric speech (enwiki infobox); no Khmer text survives before 611', '原始高棉语（英文维基信息框）；611年前无高棉文文献', 'disputed', sp='circa', ep='circa')
att(FUN, 'religion', 'rel.hinduism', 'official', 50, 627, 'true', 'Worship of Shiva and Vishnu; the Liang shu describes two- and four-faced bronze gods', '崇祀湿婆与毗湿奴；《梁书》载二面四手、四面八手之铜像', 'probable', 'enwiki;liangshu54_ws', sp='circa', ep='circa')
att(FUN, 'religion', 'rel.buddhism', 'major', 420, 627, 'false', 'Buddhism under the Kaundinya kings: the coral Buddha image sent to Liang (503) and Funanese monks translating sutras in China', '憍陈如诸王时佛教流行：献梁珊瑚佛像（503年），扶南僧人在华译经', '', 'enwiki;liangshu54_ws', sp='circa', ep='circa')

# Chenla
att(CHE, 'government_type', 'gov.mon.feudal', '', 550, 802, 'true', 'Kings over vassal rulers (samantanṛpa) such as Narasimhagupta (inscription of 598); divided 707–802', '国王统辖藩属君主（如598年碑铭之那罗僧伽笈多）；707—802年分裂', '', 'enwiki', sp='circa')
att(CHE, 'capital', 'place.champasak', 'seat', 550, 616, 'true', 'The early base near Vat Phou (Lingaparvata), and Bhavavarman I\'s Bhavapura (598); both identifications are debated', '瓦普（林伽山）附近之早期根据地，及拔婆跋摩一世之婆伐补罗（598年）；比定均有争议', 'disputed', sp='circa', ep='circa')
att(CHE, 'capital', 'place.isanapura', 'seat', 616, 802, 'false', 'Isanavarman I\'s capital (Sambor Prei Kuk); after 707 the capital of Land Chenla on Pelliot\'s reading', '伊奢那跋摩一世之都（三波坡雷古）；707年后据伯希和为陆真腊之都', 'probable', sp='circa')
att(CHE, 'ethnic_group', 'eth.khmer', 'ruling', 550, 802, 'true', sp='circa')
att(CHE, 'language', 'lang.sanskrit', 'official', 550, 802, 'true', 'Sanskrit inscriptions of the kings (Vīravarman, Bhavavarman I, Isanavarman I)', '诸王之梵文碑铭（毗罗跋摩、拔婆跋摩一世、伊奢那跋摩一世）', sp='circa')
att(CHE, 'language', 'lang.old_khmer', 'official', 611, 802, 'false', 'Old Khmer inscriptions from 611 (Angkor Borei, K. 600)', '自611年起之古高棉文碑铭（吴哥波雷，K.600）')
att(CHE, 'religion', 'rel.hinduism', 'official', 550, 802, 'true', 'Royal cults of Shiva and Harihara', '湿婆与诃里诃罗之王室信仰', sp='circa')

# Cambodia
att(CAM, 'government_type', 'gov.mon.absolute', '', 802, 1863, 'true', 'Devaraja kingship over provinces governed by royal officials and temple foundations; after 1431 kings under Siamese and Vietnamese pressure', '神王制，各省由王室官员与神庙基金治理；1431年后国王受暹越挟制', '', 'enwiki;britannica')
for s, e, pl, prim, nen, nzh, cert in [
        (802, 889, 'place.hariharalaya', 'false', 'With Mahendraparvata (Phnom Kulen) under Jayavarman II', '阇耶跋摩二世时兼荔枝山（摩醯因陀罗跋伐多）', ''),
        (889, 928, 'place.yasodharapura', 'false', '', '', ''),
        (928, 944, 'place.koh_ker', 'false', '', '', ''),
        (944, 1431, 'place.yasodharapura', 'true', 'Angkor, rebuilt as Angkor Thom by Jayavarman VII', '吴哥，阇耶跋摩七世重建为吴哥城', ''),
        (1431, 1434, 'place.srei_santhor', 'false', 'Basan, Ponhea Yat\'s first seat after Angkor', '巴桑，波涅亚离开吴哥后之首个驻地', 'probable'),
        (1434, 1528, 'place.phnom_penh', 'false', 'Chaktomuk', '四臂湾', ''),
        (1528, 1594, 'place.longvek', 'false', 'Ang Chan I\'s capital; Britannica dates his palace there to 1553', '安赞一世之都；大英百科称其1553年建宫于此', 'probable'),
        (1594, 1620, 'place.srei_santhor', 'false', 'Srei Santhor and Lvea Aem', '斯雷桑托与罗韦恩', ''),
        (1620, 1834, 'place.oudong', 'false', '', '', ''),
        (1841, 1863, 'place.oudong', 'false', 'Norodom moved to Phnom Penh in 1866, under the protectorate', '诺罗敦于1866年保护国时期迁金边', '')]:
    att(CAM, 'capital', pl, 'seat', s, e, prim, nen, nzh, cert, 'enwiki;britannica' if pl == 'place.longvek' else W)
att(CAM, 'ethnic_group', 'eth.khmer', 'ruling', 802, 1863, 'true')
att(CAM, 'language', 'lang.old_khmer', 'official', 802, 1431, 'true')
att(CAM, 'language', 'lang.sanskrit', 'official', 802, 1327, 'false', 'Sanskrit court inscriptions until the last one (1327)', '宫廷梵文碑铭至最后一方（1327年）')
att(CAM, 'language', 'lang.middle_khmer', 'official', 1431, 1863, 'false')
att(CAM, 'language', 'lang.pali', 'liturgical', 1295, 1863, 'false', 'Language of Theravāda Buddhism from Indravarman III\'s reign', '因陀罗跋摩三世起上座部佛教之经典语言')
att(CAM, 'religion', 'rel.hinduism', 'official', 802, 1295, 'true', 'Shaivite devaraja cult; Vaishnavism under Suryavarman II (Angkor Wat)', '湿婆派神王崇拜；苏利耶跋摩二世时崇毗湿奴（吴哥窟）')
att(CAM, 'religion', 'rel.mahayana_buddhism', 'official', 1181, 1218, 'false', 'Jayavarman VII\'s royal cult (the Bayon)', '阇耶跋摩七世之王室信仰（巴戎寺）')
att(CAM, 'religion', 'rel.theravada_buddhism', 'official', 1295, 1863, 'false', 'State religion from Indravarman III (enwiki "Khmer Empire")', '因陀罗跋摩三世起为国教（英文维基“高棉帝国”）')

# Champa
att(CHA, 'government_type', 'gov.mon.feudal', '', 192, 1203, 'true', 'A king of kings over the principalities (Indrapura, Amaravati, Vijaya, Kauthara, Panduranga); "federation or absolutism" is debated', '万王之王统辖诸地区（因陀罗补罗、阿摩罗缚底、毗阇耶、古笪罗、宾童龙）；“联邦抑或专制”有争议', 'probable')
att(CHA, 'government_type', 'gov.mon.feudal', '', 1220, 1693, 'false', '', '', 'probable')
for s, e, pl, prim, cert in [(192, 605, 'place.kandapurpura', 'false', 'disputed'), (605, 757, 'place.simhapura', 'false', ''),
                             (757, 875, 'place.virapura', 'false', 'disputed'), (875, 982, 'place.indrapura_champa', 'false', ''),
                             (1000, 1203, 'place.vijaya', 'true', ''), (1220, 1471, 'place.vijaya', 'false', ''), (1471, 1693, 'place.panduranga', 'false', '')]:
    att(CHA, 'capital', pl, 'seat', s, e, prim, cert=cert, sp='circa' if s == 1000 else '')
att(CHA, 'ethnic_group', 'eth.cham', 'ruling', 192, 1693, 'true')
att(CHA, 'language', 'lang.cham', 'official', 192, 1693, 'true', 'Old Cham inscriptions from the 4th century (Đông Yên Châu), Middle Cham later (no separate ISO codes for the stages)', '自4世纪（东安州）起之古占文碑铭，其后为中古占语（各阶段无独立ISO代码）')
att(CHA, 'language', 'lang.sanskrit', 'official', 380, 1471, 'false', 'Sanskrit royal inscriptions from Bhadravarman I', '自拔陀罗跋摩一世起之梵文王室碑铭')
att(CHA, 'religion', 'rel.hinduism', 'official', 380, 1693, 'true', 'Shaivism: Bhadreśvara at Mỹ Sơn', '湿婆派：美山之拔陀罗首罗')
att(CHA, 'religion', 'rel.mahayana_buddhism', 'official', 875, 982, 'false', 'Indravarman II\'s monastery of Lakṣmīndra Lokeśvara at Đồng Dương', '因陀罗跋摩二世于同阳所建吉祥自在菩萨寺')
att(CHA, 'religion', 'rel.islam', 'major', 1600, 1693, 'false', 'Islam among the Cham of Panduranga; Po Rome bore a Muslim name', '宾童龙占人信奉伊斯兰教；婆罗美有穆斯林名', 'probable', sp='circa')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    pe = int(ph['end']) if ph['end'] else 2026
    assert int(ph['start']) <= int(ay) <= pe and int(ph['start']) <= int(py) <= pe, (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    ids = PH[pid]
    assert len(ids) == len(spec), (pid, len(ids), len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
G = ('gis', 'cliopatria', 'probable')
EST = ('estimate', 'enwiki', 'probable')
POPN = ('Population: estimate; no published figure for the polity, and every credible value is far below the 3 M threshold (D).',
        '人口：估计值；该政权无已刊估计，任何可信数值均远低于300万门槛（D）。')
def n(a_en, a_zh):
    return (a_en + ' ' + POPN[0], a_zh + POPN[1])

rows(FUN, [(245.3, 100, *G, 0.5, 200, *EST, *n('Area: Cliopatria\'s Funan polygon (one shape 51–640) over the delta and the lower Mekong; dependants such as Dunsun (Liang shu: 羁属) not counted.', '面积：Cliopatria之扶南多边形（51—640年同一形状），含三角洲与湄公河下游；顿逊等羁属之国不计。')),
           (245.3, 240, *G, 0.8, 340, *EST, *n('Area: Cliopatria (the same polygon); Fan Shiman\'s conquests were tributaries, not provinces.', '面积：Cliopatria（同一多边形）；范蔓所攻诸国为属国，非其所辖。')),
           (245.3, 400, *G, 0.8, 400, *EST, *n('Area: Cliopatria (the same polygon).', '面积：Cliopatria（同一多边形）。')),
           (245.3, 500, *G, 1.0, 500, *EST, *n('Area: Cliopatria (the same polygon).', '面积：Cliopatria（同一多边形）。')),
           (245.3, 560, *G, 0.8, 560, *EST, *n('Area: Cliopatria draws the full polygon until 640; the north was already Chenla\'s, so the figure is high for the years after 550.', '面积：Cliopatria至640年仍绘全境；北部已属真腊，550年后之数偏高。'))])
rows(CHE, [(183.8, 600, *G, 0.5, 600, *EST, *n('Area: Cliopatria\'s Chenla 555–616 (north of the Dângrêk and the middle Mekong).', '面积：Cliopatria之真腊555—616年（扁担山脉南北与湄公河中游）。')),
           (427.0, 650, *G, 1.0, 680, *EST, *n('Area: Cliopatria\'s Chenla 641–709, after the annexation of Funan.', '面积：Cliopatria之真腊641—709年，并扶南之后。')),
           (426.9, 750, 'gis', 'cliopatria', 'probable', 1.0, 750, *EST, *n('Area: Cliopatria\'s Land Chenla (183.7) plus Water Chenla (243.2), 718–799; Water Chenla under Javanese domination late in the century.', '面积：Cliopatria之陆真腊（18.37万）加水真腊（24.32万），718—799年；水真腊于8世纪末受爪哇支配。'))])

KAREA_1218 = {'a': (915, 1240, 'derived', 'taagepera1997;cliopatria', 'disputed',
                    'Area (D3 a): the median of Taagepera\'s 1.0 M km² (1290; Turchin et al. 2006 repeat it, counted once) and Cliopatria\'s phase peak (830 thousand, 1220–1240), which falls to 516 thousand from 1241.',
                    '面积（D3 a）：塔格佩拉之100万平方公里（1290年；图尔钦等2006年沿用，计一次）与Cliopatria本阶段峰值（83万，1220—1240年）之中位数；Cliopatria自1241年降至51.6万。'),
              'b': (1000, 1290, 'published', 'taagepera1997', 'disputed',
                    'Area (D3 b): Taagepera\'s 1.0 M km² for 1290 (Turchin et al. 2006 repeat it); Cliopatria draws 830 thousand (1220–1240) and 516 thousand from 1241.',
                    '面积（D3 b）：塔格佩拉1290年之100万平方公里（图尔钦等2006年沿用）；Cliopatria绘为83万（1220—1240年）与自1241年之51.6万。')}[SW['D3']]
KP = ('Population: estimate. Greater Angkor alone held 0.7–0.9 M at its peak (Klassen et al. 2021); Groslier\'s 1.9 M was for the region around Angkor; Seshat calls the empire\'s total "unclear"; an older enwiki infobox gave 2 M for 1150. The total may approach the 3 M threshold.',
      '人口：估计值。大吴哥地区峰值即达70—90万（克拉森等2021年）；格罗利耶之190万指吴哥周边地区；Seshat称帝国总数“尚不清楚”；英文维基旧信息框作1150年200万。总数或接近300万门槛。')
PA_ = ('Population: estimate; enwiki\'s post-Angkor infobox gives 1.65 M (1700) and 2.09 M (1800), source not stated.', '人口：估计值；英文维基后吴哥时期信息框作165万（1700年）、209万（1800年），未注来源。')
KEST = ('estimate', 'klassen2021;evans2023;seshat_khmer', 'disputed')
PEST = ('estimate', 'enwiki', 'probable')
rows(CAM, [(450.0, 850, *G, 1.2, 880, *KEST, 'Area: Cliopatria\'s Khmer Empire 806–874. ' + KP[0], '面积：Cliopatria之高棉帝国806—874年。' + KP[1]),
           (397.6, 950, *G, 1.5, 1000, *KEST, 'Area: Cliopatria 875–1027. ' + KP[0], '面积：Cliopatria 875—1027年。' + KP[1]),
           (540.6, 1040, *G, 2.0, 1050, *KEST, 'Area: Cliopatria 1028–1055, with the Chao Phraya basin. ' + KP[0], '面积：Cliopatria 1028—1055年，含湄南河流域。' + KP[1]),
           (397.6, 1150, *G, 2.0, 1150, *KEST, 'Area: Cliopatria 1056–1187. ' + KP[0], '面积：Cliopatria 1056—1187年。' + KP[1]),
           (953.2, 1210, 'gis', 'cliopatria', 'probable', 2.5, 1210, *KEST, 'Area: Cliopatria 1206–1219, with Champa (a Khmer province 1203–1220, counted to the overlord under §7b); Taagepera\'s 1.0 M km² is dated 1290. ' + KP[0],
            '面积：Cliopatria 1206—1219年，含占婆（1203—1220年为高棉行省，依§7b计入宗主）；塔格佩拉之100万平方公里系1290年数。' + KP[1]),
           (KAREA_1218[0], KAREA_1218[1], KAREA_1218[2], KAREA_1218[3], KAREA_1218[4], 2.5, 1240, *KEST, KAREA_1218[5] + ' ' + KP[0], KAREA_1218[6] + KP[1]),
           (515.9, 1300, *G, 2.0, 1300, *KEST, 'Area: Cliopatria 1241–1313. ' + KP[0], '面积：Cliopatria 1241—1313年。' + KP[1]),
           (516.1, 1355, *G, 1.5, 1340, *KEST, 'Area: Cliopatria 1352–1362 (516.1 thousand), falling to 240 thousand by 1375. ' + KP[0], '面积：Cliopatria 1352—1362年（51.61万），至1375年降至24万。' + KP[1]),
           (286.9, 1480, *G, 1.2, 1500, *PEST, 'Area: Cliopatria 1475–1539. ' + PA_[0], '面积：Cliopatria 1475—1539年。' + PA_[1]),
           (286.9, 1520, *G, 1.3, 1580, *PEST, 'Area: Cliopatria 1475–1539. ' + PA_[0], '面积：Cliopatria 1475—1539年。' + PA_[1]),
           (274.4, 1600, *G, 1.3, 1600, *PEST, 'Area: Cliopatria 1588–1652. ' + PA_[0], '面积：Cliopatria 1588—1652年。' + PA_[1]),
           (274.5, 1660, *G, 1.6, 1690, *PEST, 'Area: Cliopatria 1653–1690. ' + PA_[0], '面积：Cliopatria 1653—1690年。' + PA_[1]),
           (184.8, 1760, *G, 1.7, 1760, *PEST, 'Area: Cliopatria 1700–1795 (184.8 thousand); its snapshot of 1691–1699 (273.7) still draws the delta that the Nguyễn organised as Gia Định in 1698. ' + PA_[0],
            '面积：Cliopatria 1700—1795年（18.48万）；其1691—1699年快照（27.37万）仍绘入1698年阮主设嘉定府之三角洲。' + PA_[1]),
           (115.1, 1810, *G, 2.0, 1810, *PEST, 'Area: Cliopatria 1803–1858, without Battambang and Siem Reap (Siamese from 1794). ' + PA_[0], '面积：Cliopatria 1803—1858年，不含马德望与暹粒（1794年起属暹罗）。' + PA_[1]),
           (115.1, 1850, *G, 1.0, 1860, *PEST, 'Area: Cliopatria 1803–1858. Population: estimate; Henri Mouhot put the kingdom at about one million (1860, enwiki).', '面积：Cliopatria 1803—1858年。人口：估计值；亨利·穆奥估计王国约百万人（1860年，英文维基）。')])

CH_P = ('Population: estimate; enwiki\'s infobox gives 2.5 M for the peak (800) without a source; every credible value is below the 3 M threshold (D).',
        '人口：估计值；英文维基信息框作峰值250万（800年），未注来源；任何可信数值均低于300万门槛（D）。')
PROV = 'Area: derived from present provinces (enwiki): '
rows(CHA, [(72.7, 250, *G, 0.3, 330, *EST, 'Area: Cliopatria\'s Champa 207–545. ' + CH_P[0], '面积：Cliopatria之占婆207—545年。' + CH_P[1]),
           (72.7, 380, *G, 0.4, 400, *EST, 'Area: Cliopatria 207–545; Fan Wen\'s occupation of Rinan (347–350) was not held. ' + CH_P[0], '面积：Cliopatria 207—545年；范文占领日南（347—350年）未能持守。' + CH_P[1]),
           (72.7, 500, *G, 0.4, 500, *EST, 'Area: Cliopatria 207–545. ' + CH_P[0], '面积：Cliopatria 207—545年。' + CH_P[1]),
           (79.3, 550, *G, 0.5, 600, *EST, 'Area: Cliopatria 546–554. ' + CH_P[0], '面积：Cliopatria 546—554年。' + CH_P[1]),
           (77.8, 620, *G, 0.5, 640, *EST, 'Area: Cliopatria 617–640. ' + CH_P[0], '面积：Cliopatria 617—640年。' + CH_P[1]),
           (77.9, 700, *G, 0.6, 750, *EST, 'Area: Cliopatria 641–874. ' + CH_P[0], '面积：Cliopatria 641—874年。' + CH_P[1]),
           (77.9, 800, *G, 0.7, 850, *EST, 'Area: Cliopatria 641–874. ' + CH_P[0], '面积：Cliopatria 641—874年。' + CH_P[1]),
           (130.3, 900, *G, 1.0, 950, *EST, 'Area: Cliopatria 875–1027. ' + CH_P[0], '面积：Cliopatria 875—1027年。' + CH_P[1]),
           (130.3, 1010, *G, 1.0, 1030, *EST, 'Area: Cliopatria 875–1027. ' + CH_P[0], '面积：Cliopatria 875—1027年。' + CH_P[1]),
           (130.3, 1060, *G, 1.0, 1060, *EST, 'Area: Cliopatria 1056–1071, before the cession of the three districts (1069). ' + CH_P[0], '面积：Cliopatria 1056—1071年，割让三州（1069年）之前。' + CH_P[1]),
           (123.6, 1100, *G, 1.0, 1100, *EST, 'Area: Cliopatria 1072–1187. ' + CH_P[0], '面积：Cliopatria 1072—1187年。' + CH_P[1]),
           (123.6, 1170, *G, 1.0, 1170, *EST, 'Area: Cliopatria 1072–1187. ' + CH_P[0], '面积：Cliopatria 1072—1187年。' + CH_P[1]),
           (123.4, 1195, *G, 0.9, 1195, *EST, 'Area: Cliopatria 1188–1205. ' + CH_P[0], '面积：Cliopatria 1188—1205年。' + CH_P[1]),
           (123.4, 1250, *G, 1.0, 1300, *EST, 'Area: Cliopatria 1220–1313; Ô and Lý ceded in 1306. ' + CH_P[0], '面积：Cliopatria 1220—1313年；1306年割乌、里二州。' + CH_P[1]),
           (111.4, 1340, *G, 1.0, 1370, *EST, 'Area: Cliopatria 1314–1362. ' + CH_P[0], '面积：Cliopatria 1314—1362年。' + CH_P[1]),
           (111.1, 1400, *G, 0.8, 1400, *EST, 'Area: Cliopatria 1363–1428 (92.8 thousand from 1429). ' + CH_P[0], '面积：Cliopatria 1363—1428年（自1429年为9.28万）。' + CH_P[1]),
           (19.5, 1500, 'derived', 'enwiki', 'probable', 0.2, 1500, *EST, PROV + 'southern Phú Yên (about 3), Khánh Hòa 5.2, Ninh Thuận 3.4 and Bình Thuận 7.9 thousand km², the remnant south of the 1471 border; Cliopatria draws only Panduranga (8.0). Population: estimate.',
            '面积：据今省份（英文维基）推算：富安南部（约0.3万）、庆和0.52万、宁顺0.34万、平顺0.79万平方公里，即1471年边界以南之残余；Cliopatria仅绘宾童龙（0.80万）。人口：估计值。'),
           (16.5, 1620, 'derived', 'enwiki', 'probable', 0.15, 1620, *EST, PROV + 'Khánh Hòa 5.2, Ninh Thuận 3.4 and Bình Thuận 7.9 thousand km² until Kauthara was lost (1653), then 11.3. Population: estimate.',
            '面积：据今省份（英文维基）推算：庆和0.52万、宁顺0.34万、平顺0.79万平方公里，至失古笪罗（1653年），其后1.13万。人口：估计值。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase has a measures row (§7b D9); the polity peak is the maximum over the phases', source=W)

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
EV = {}
EV['khu'] = ev('Khu Liên\'s revolt', '区连起事', 'evt.revolt', 192, 192, [(CHA, 'party', 'start')],
   'Khu Liên (Qu Lian), an official of Xianglin county in Rinan commandery, killed the magistrate and made himself king of Linyi (Liang shu; enwiki "Lâm Ấp").',
   '日南郡象林县功曹区连杀县令自立为林邑王（《梁书》；英文维基“林邑”）。', src='enwiki;liangshu54_ws', start_precision='circa', end_precision='circa')
EV['chs'] = ev('Secession of Chenla', '真腊独立', 'evt.independence', 550, 550, [(CHE, 'party', 'start'), (FUN, 'affected', 'phase')],
   'Chenla, a dependency of Funan in the middle Mekong, became independent under the line of Vīravarman and Bhavavarman I (Sui shu; enwiki "Chenla").',
   '湄公河中游之扶南属国真腊在毗罗跋摩、拔婆跋摩一世一系治下独立（《隋书》；英文维基“真腊”）。', start_precision='circa', end_precision='circa')
EV['chf'] = ev('Chenla\'s conquest of Funan', '真腊兼并扶南', 'evt.invasion', 600, 627, [(CHE, 'party'), (FUN, 'affected', 'end')],
   'Bhavavarman I and Citrasena (Mahendravarman) attacked Funan; Isanavarman I completed the conquest early in the Zhenguan era (Sui shu, Xin Tang shu; enwiki "Funan").',
   '拔婆跋摩一世与质多斯那（摩诃因陀罗跋摩）攻扶南；伊奢那跋摩一世于贞观初完成兼并（《隋书》《新唐书》；英文维基“扶南”）。', start_precision='circa', end_precision='circa')
EV['sui'] = ev('Sui invasion of Linyi', '隋伐林邑', 'evt.invasion', 605, 605, [(CHA, 'affected', 'phase')],
   'The Sui general Liu Fang defeated the elephant army of Sambhuvarman and sacked the capital; the court moved to Simhapura (enwiki "Champa").',
   '隋将刘方破商菩跋摩之象军，攻陷都城；王廷迁僧伽补罗（英文维基“占婆”）。')
EV['div'] = ev('Division of Chenla', '真腊分裂', 'evt.partition', 707, 707, [(CHE, 'party', 'phase')],
   'After the Shenlong era Chenla split into Land Chenla (Wendan) and Water Chenla (Xin Tang shu; enwiki "Chenla").',
   '神龙以后真腊分为陆真腊（文单）与水真腊（《新唐书》；英文维基“真腊”）。', start_precision='circa', end_precision='circa')
EV['jav'] = ev('Javanese raids on Indochina', '爪哇袭扰中南半岛', 'evt.invasion', 767, 787, [(CHA, 'affected'), (CHE, 'affected')],
   'Fleets from Java raided the Cham coast (774, 787) and subdued Water Chenla (enwiki "Javanese raids on Indochina").',
   '爪哇舰队袭扰占婆沿海（774、787年）并降服水真腊（英文维基“爪哇袭扰中南半岛”）。')
EV['j2'] = ev('Consecration of Jayavarman II', '阇耶跋摩二世灌顶称王', 'evt.independence', 802, 802, [(CAM, 'party', 'start'), (CHE, 'affected', 'end')],
   'On Phnom Kulen Jayavarman II had himself consecrated chakravartin, proclaiming Kambuja\'s independence from Java (Sdok Kak Thom inscription; enwiki "Khmer Empire").',
   '阇耶跋摩二世于荔枝山受转轮王灌顶，宣布甘菩遮脱离爪哇独立（斯多卡通碑铭；英文维基“高棉帝国”）。', place_id='place.hariharalaya')
EV['982'] = ev('Lê Hoàn\'s invasion of Champa', '黎桓伐占城', 'evt.invasion', 982, 982, [(CHA, 'affected')],
   'Lê Hoàn of Đại Việt sacked Indrapura and killed Paramesvaravarman I; the Cham court later moved south to Vijaya (enwiki "Champa").',
   '大越黎桓攻破因陀罗补罗，杀波罗密首罗跋摩一世；占婆王廷其后南迁毗阇耶（英文维基“占婆”）。', place_id='place.indrapura_champa')
EV['1044'] = ev('Lý Thái Tông\'s invasion of Champa', '李太宗伐占城', 'evt.invasion', 1044, 1044, [(CHA, 'affected')],
   'Lý Thái Tông defeated and killed Jaya Simhavarman II and sacked Vijaya (enwiki "Champa").', '李太宗败杀阇耶僧伽跋摩二世，攻破毗阇耶（英文维基“占婆”）。', place_id='place.vijaya')
EV['1069'] = ev('Lý Thánh Tông\'s campaign against Champa', '李圣宗伐占城', 'evt.invasion', 1069, 1069, [(CHA, 'affected')],
   'Lý Thánh Tông captured Rudravarman III, who ceded three northern districts (Địa Lý, Ma Linh, Bố Chính) for his release (enwiki "Champa").',
   '李圣宗俘律陀罗跋摩三世，后者割北方三州（地哩、麻令、布政）以赎身（英文维基“占婆”）。')
EV['1145'] = ev('Khmer occupation of Vijaya', '高棉占领毗阇耶', 'evt.invasion', 1145, 1149, [(CAM, 'party'), (CHA, 'affected', 'phase')],
   'Suryavarman II sacked Vijaya, deposed Jaya Indravarman III and held the city until Jaya Harivarman I drove the Khmer out (enwiki "Khmer–Cham wars").',
   '苏利耶跋摩二世攻破毗阇耶，废阇耶因陀罗跋摩三世，占据至阇耶诃梨跋摩一世逐走高棉军（英文维基“高棉—占婆战争”）。', place_id='place.vijaya')
EV['1177'] = ev('Cham sack of Yasodharapura', '占婆攻破耶输陀罗补罗', 'evt.invasion', 1177, 1177, [(CHA, 'party'), (CAM, 'affected', 'phase')],
   'Jaya Indravarman IV\'s fleet sailed up the Mekong and the Tonlé Sap, killed Tribhuvanadityavarman and looted Angkor (enwiki "Jaya Indravarman IV"; Britannica).',
   '阇耶因陀罗跋摩四世舰队溯湄公河、洞里萨湖而上，杀特里布婆那迭多跋摩，劫掠吴哥（英文维基“阇耶因陀罗跋摩四世”；大英百科）。', src='enwiki;britannica', place_id='place.yasodharapura')
EV['1190'] = ev('Jayavarman VII\'s conquest of Champa', '阇耶跋摩七世征服占婆', 'evt.invasion', 1190, 1203, [(CAM, 'party'), (CHA, 'affected', 'phase')],
   'Jayavarman VII took Vijaya (1190) and installed the Khmer prince Vidyanandana; after a decade of revolts Champa was annexed as a Khmer province (1203–1220) (enwiki "Khmer–Cham wars").',
   '阇耶跋摩七世取毗阇耶（1190年），立高棉王子毗底耶难陀；经十余年叛乱，占婆被并为高棉行省（1203—1220年）（英文维基“高棉—占婆战争”）。')
EV['yuan'] = ev('Mongol invasion of Champa', '元朝征占城', 'evt.invasion', 1283, 1285, [(CHA, 'affected')],
   'Sogetu\'s Yuan army landed and took Vijaya, but Indravarman V withdrew to the hills and the invaders left; Champa sent tribute (enwiki "Mongol invasion of Champa").',
   '唆都率元军登陆取毗阇耶，因陀罗跋摩五世退入山地，元军撤离；占城纳贡（英文维基“元朝征占城”）。')
EV['1306'] = ev('Cession of Ô and Lý', '割让乌、里二州', 'evt.treaty', 1306, 1306, [(CHA, 'party')],
   'Jaya Simhavarman III ceded the districts of Ô and Lý to Đại Việt as the bride price for Princess Huyền Trân (enwiki "Champa").',
   '阇耶僧伽跋摩三世以乌、里二州为聘礼割予大越，娶玄珍公主（英文维基“占婆”）。')
EV['1371'] = ev('Chế Bồng Nga\'s sack of Thăng Long', '制蓬峨攻破升龙', 'evt.invasion', 1371, 1371, [(CHA, 'party')],
   'Po Binasuor (Chế Bồng Nga) sailed up the Red River and sacked the Trần capital Thăng Long; he did so again in 1377–1378 (enwiki "Chế Bồng Nga").',
   '制蓬峨溯红河而上攻破陈朝都城升龙；1377—1378年再度攻破（英文维基“制蓬峨”）。')
EV['1431'] = ev('Fall of Angkor', '吴哥陷落', 'evt.siege', 1431, 1431, [(CAM, 'affected', 'phase')],
   'Ayutthaya\'s army under Borommarachathirat II took Angkor after a siege; Ponhea Yat abandoned the city for Basan and Phnom Penh (enwiki "Siege of Angkor (1431)"; Britannica).',
   '阿瑜陀耶波隆摩罗阇二世围陷吴哥；波涅亚弃城迁巴桑与金边（英文维基“1431年吴哥之围”；大英百科）。', src='enwiki;britannica', place_id='place.yasodharapura')
EV['1471'] = ev('Đại Việt conquest of Champa', '后黎攻灭占城', 'evt.invasion', 1471, 1471, [(CHA, 'affected', 'phase')],
   'Lê Thánh Tông took Vijaya and captured Trà Toàn (Maha Sajan); the north became Quảng Nam and Champa was reduced to the south (enwiki "Cham–Vietnamese War (1471)").',
   '黎圣宗攻陷毗阇耶，俘槃罗茶全；北部设广南道，占婆仅余南方（英文维基“1471年占越战争”）。', place_id='place.vijaya')
EV['sp'] = ev('Cambodian–Spanish War', '柬埔寨—西班牙战争', 'evt.war', 1593, 1597, [(CAM, 'party')],
   'Spanish and Portuguese adventurers from Manila intervened for Satha I and his sons; they killed the usurper Preah Ram I and were massacred in 1599 (enwiki "Cambodian–Spanish War").',
   '马尼拉之西葡冒险者为萨塔一世父子出兵；杀篡位者普列兰一世，1599年被屠（英文维基“柬埔寨—西班牙战争”）。')
EV['1594'] = ev('Fall of Longvek', '洛韦陷落', 'evt.siege', 1594, 1594, [(CAM, 'affected', 'phase')],
   'Naresuan of Ayutthaya captured Longvek and carried off many captives; Satha I fled (Britannica "Lovek"; enwiki "Fall of Longvek").',
   '阿瑜陀耶纳黎萱攻陷洛韦，掳走大批人口；萨塔一世出逃（大英百科“洛韦”；英文维基“洛韦陷落”）。', src='enwiki;britannica', place_id='place.longvek')
EV['1611'] = ev('Nguyễn conquest of Phú Yên', '阮主取富安', 'evt.invasion', 1611, 1611, [(CHA, 'affected', 'phase')],
   'Nguyễn Hoàng\'s general Văn Phong took the land up to the Cả pass and organised it as Phú Yên (enwiki "Nam tiến").', '阮潢部将文丰取至𡽫𡸈之地，设富安府（英文维基“南进”）。')
EV['1698'] = ev('Establishment of Gia Định', '嘉定府之设', 'evt.annexation', 1698, 1698, [(CAM, 'affected', 'phase')],
   'Nguyễn Hữu Cảnh organised the Vietnamese-settled lands around Prey Nokor (Saigon) as Gia Định prefecture under the Nguyễn lords (enwiki "Nam tiến").',
   '阮有镜将普利安哥（西贡）一带越人移居之地设为嘉定府，归阮主（英文维基“南进”）。')
EV['1692'] = ev('Nguyễn conquest of Panduranga', '阮主征服宾童龙', 'evt.invasion', 1692, 1693, [(CHA, 'affected', 'end')],
   'Nguyễn Phúc Chu\'s army captured Po Saot (1692) and annexed Panduranga as Thuận Thành (1693); a vassal principality was restored in 1695 (enwiki "Panduranga (Champa)").',
   '阮福淍军俘婆争（1692年），并宾童龙为顺城（1693年）；1695年复立为藩属之顺城镇（英文维基“宾童龙”）。', place_id='place.panduranga')
EV['1794'] = ev('Siamese annexation of Battambang and Siem Reap', '暹罗吞并马德望与暹粒', 'evt.annexation', 1794, 1794, [(CAM, 'affected', 'phase')],
   'Rama I restored Ang Eng to the throne and took Battambang and Siem Reap, with the ruins of Angkor, under direct Siamese rule (Britannica).',
   '拉玛一世扶立安英复位，并将马德望与暹粒（含吴哥遗址）纳入暹罗直辖（大英百科）。', src='enwiki;britannica')
EV['1834'] = ev('Vietnamese annexation of Cambodia', '越南设镇西省', 'evt.annexation', 1834, 1835, [(CAM, 'affected', 'end')],
   'After Ang Chan II\'s death Minh Mạng made Cambodia the province of Trấn Tây with Ang Mey as a puppet queen (enwiki "Trấn Tây").', '安赞二世死后明命帝改柬埔寨为镇西省，立安眉为傀儡女王（英文维基“镇西”）。')
EV['1841'] = ev('Siamese–Vietnamese War (1841–1845)', '暹越战争（1841—1845年）', 'evt.war', 1841, 1845, [(CAM, 'party', 'start')],
   'A Cambodian rising (1840) and a Siamese invasion restored the kingdom under Ang Duong; the peace of 1845 set joint Siamese–Vietnamese suzerainty (enwiki "Siamese–Vietnamese War (1841–1845)"; Britannica).',
   '柬埔寨起事（1840年）与暹罗出兵使安东复国；1845年和约定暹越共同宗主（英文维基“暹越战争（1841—1845年）”；大英百科）。', src='enwiki;britannica')
EV['1863'] = ev('French protectorate treaty with Cambodia', '法柬保护条约', 'evt.treaty', 1863, 1863, [(CAM, 'party', 'end')],
   'King Norodom signed the treaty placing Cambodia under French protection (11 August 1863) (enwiki "French protectorate of Cambodia").',
   '诺罗敦国王签订条约，柬埔寨受法国保护（1863年8月11日）（英文维基“法属柬埔寨”）。', start_month=8, start_day=11)

# ------------------------------------------------------------------ 9. flags (§7c, strict): none attested (rows in notes/review/S3-G02-flag-check.csv)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(FUN, 'Funan', 'same', 'Q867782', 'One shape for the four snapshots (51–640)', '四个快照形状相同（51—640年）'),
      (CHE, 'Chenla', 'same', 'Q1057118', 'Snapshots 555–717; Cliopatria draws the north (555–640) and then the united realm (641–717)', '快照为555—717年；先绘北部（555—640年），后绘统一之国（641—717年）'),
      (CHE, '(Chenla)', 'composite', 'Q1057118', 'Cliopatria\'s composite of Chenla, Land Chenla and Water Chenla; all three are this one polity here (S19)', 'Cliopatria之复合体（真腊、陆真腊、水真腊）；三者在本数据中均为本政权（S19）'),
      (CHE, 'Land Chenla', 'contains', 'Q1057118', 'Snapshots 718–805: the northern realm after the division of 707', '快照为718—805年：707年分裂后之北部'),
      (CHE, 'Water Chenla', 'contains', 'Q1057118', 'Snapshots 718–805: the delta realm after the division of 707', '快照为718—805年：707年分裂后之三角洲部分'),
      (CAM, 'Khmer Empire', 'same', 'Q201705', 'Snapshots 800–1867: Cliopatria keeps one entity through the post-Angkor kingdom (to 1867, into the protectorate)', '快照为800—1867年：Cliopatria以一实体涵盖后吴哥王国（至1867年，入保护国时期）'),
      (CAM, 'Cambodia', 'contains', 'Q424', 'Snapshots 1700–1802 (85.5 then 81.4 thousand km²), drawn inside the Khmer Empire entity', '快照为1700—1802年（8.55万、8.14万平方公里），绘于“高棉帝国”实体之内'),
      (CHA, 'Chámpa', 'same', 'Q216786', 'Snapshots 207–1652; Cliopatria ends at 1652, our span runs to the Nguyễn conquest of Panduranga (1692–1693)', '快照为207—1652年；Cliopatria止于1652年，本数据至阮主征服宾童龙（1692—1693年）')]
for pid, name, rel, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #4 Joseon 1392–1592,
#     #5 Kamakura 1221–1274, #6 Western Qin (typical small state), #16 Aksum 301–600, #18 Benin 1440–1600, #21 Venice (small, rich).
#     Moves of two steps or more from the legacy envelope cite Britannica (post-Angkor Cambodia).
def g(grade_, en, zh):
    return (grade_, en, zh)
L, LZ = 'Limited evidence; ', '证据有限；'
RAT = {}
RAT[FUN] = [
    dict(econ=g('C', L + 'the Óc Eo port and delta canals already traded with India and Rome (coins of 152 CE).', LZ + '奥高港与三角洲运河已与印度、罗马往来（152年钱币）。'),
         mil=g('C', L + 'Hun Panhuang subdued the neighbouring towns by ruse and force (Liang shu).', LZ + '混盘况以诈力兼并诸邑（《梁书》）。'),
         cult=g('C', L + 'Indian-derived cults and dress introduced by Hun Tian in the founding legend.', LZ + '立国传说中混填引入天竺式信仰与服饰。'),
         tech=g('C', L + 'wet-rice farming and canal digging in the delta, standard for the region.', LZ + '三角洲水稻种植与开渠，属本区域通行技术。'),
         gov=g('C', L + 'a paramount king over "small kings" ruling the towns (Liang shu).', LZ + '大王统领分治诸邑之“小王”（《梁书》）。'),
         soc=g('C', L + 'no evidence of welfare beyond ordinary village life.', LZ + '除一般村落生活外无民生记载。')),
    dict(econ=g('B', 'Óc Eo the leading entrepôt between India and China; taxes paid in gold, silver, pearls and perfumes (Kang Tai).', '奥高为印中之间首要商港；以金银珠香纳税（康泰）。'),
         mil=g('B', 'Fan Shiman built large ships and conquered more than ten states, extending his realm 5,000–6,000 li (Liang shu).', '范蔓造大船，攻十余国，开地五六千里（《梁书》）。'),
         cult=g('C', 'Books and archives in Indian-derived script (Kang Tai); engraved silverware.', '有书籍与档案，用天竺系文字（康泰）；银器雕镂。'),
         tech=g('C', 'Ocean-going ships and the delta canal network, comparable to other Indianised ports.', '远洋船舶与三角洲运河网，与其他印度化港口相当。'),
         gov=g('C', 'Kings rose by usurpation and murder (Fan Zhan, Fan Chang, Fan Xun); rule through dependent towns.', '王位多由篡弑而得（范旃、范长、范寻）；以属邑为治。'),
         soc=g('C', 'Walled villages and agriculture; trial by ordeal and no prisons (Liang shu).', '有城邑与农耕；以神判断狱，无牢狱（《梁书》）。')),
    dict(econ=g('C', L + 'trade continued; only the embassy of 357 with tame elephants is recorded.', LZ + '贸易延续；仅载357年献驯象之使。'),
         mil=g('C', L + 'no campaigns recorded after Fan Xun.', LZ + '范寻以后无征战记载。'),
         cult=g('C', L + 'a king of Indian name (Chandana) points to closer ties with India.', LZ + '国王用天竺名（旃檀），显示与印度联系加深。'),
         tech=g('C', L + 'no change from the previous phase is recorded.', LZ + '较前一阶段无变化之记载。'),
         gov=g('C', L + 'a single recorded ruler in sixty years.', LZ + '六十年间仅载一王。'),
         soc=g('C', L + 'nothing recorded on livelihoods.', LZ + '民生无载。')),
    dict(econ=g('B', 'Repeated embassies with coral, sandalwood and gold to Song, Qi and Liang; still a main port of the sea route.', '屡以珊瑚、旃檀、黄金遣使宋、齐、梁；仍为海路要港。'),
         mil=g('C', 'No conquests recorded; Linyi was the aggressor, and Rudravarman seized power by fratricide.', '无征伐记载；林邑为攻方，留陀跋摩弑弟夺位。'),
         cult=g('B', 'Sanskrit inscriptions; Funanese monks Saṅghapāla and Mandrasena translated sutras in Liang China.', '梵文碑铭；扶南僧伽婆罗、曼陀罗仙在梁译经。'),
         tech=g('C', 'Standard technology of the Indianised ports.', '印度化港口之通行技术。'),
         gov=g('C', 'Kaundinya II "changed the system to the laws of India"; still rule through local lords.', '憍陈如二世“改制度，用天竺法”；仍依地方首领为治。'),
         soc=g('C', 'Ordinary for its time; communal ponds rather than wells (Liang shu).', '同时代一般水平；数十家共一池汲水（《梁书》）。')),
    dict(econ=g('C', 'Trade shifting to the Malacca Strait route; the delta economy shrank as Chenla took the north.', '贸易转向马六甲海峡航线；真腊夺北后三角洲经济收缩。'),
         mil=g('D', 'Lost the capital Temu to Chenla and moved to Nafuna; conquered by c. 627.', '都城特牧为真腊所夺，迁那弗那；约627年被兼并。'),
         cult=g('C', 'Last Sanskrit inscriptions of the kingdom (Rudravarman); Buddhist images continued.', '王国最后之梵文碑铭（留陀跋摩）；佛像造像延续。'),
         tech=g('C', 'No change in technology is recorded.', '技术无变化之记载。'),
         gov=g('C', L + 'a shrinking court at Nafuna.', LZ + '那弗那之王廷日蹙。'),
         soc=g('C', L + 'nothing recorded on livelihoods.', LZ + '民生无载。'))]

RAT[CHE] = [
    dict(econ=g('C', 'Inland rice economy of the middle Mekong, still subordinate to Funan\'s trade.', '湄公河中游内陆稻作经济，贸易仍依附扶南。'),
         mil=g('B', 'Bhavavarman I and Citrasena broke away from Funan and attacked it.', '拔婆跋摩一世与质多斯那脱离并进攻扶南。'),
         cult=g('C', 'Early Sanskrit inscriptions with the Harihara cult (Vīravarman).', '早期梵文碑铭与诃里诃罗崇拜（毗罗跋摩）。'),
         tech=g('C', 'Standard brick and stone temple building of the region.', '本区域通行之砖石神庙建筑。'),
         gov=g('C', 'Vassal rulers such as Narasimhagupta under successive kings (inscription of 598).', '那罗僧伽笈多等藩属君主相继臣服（598年碑铭）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Rice-growing kingdom with the delta ports of former Funan; embassies to Sui and Tang.', '兼有旧扶南三角洲港口之稻作王国；遣使于隋、唐。'),
         mil=g('B', 'Completed the conquest of Funan; Isanavarman claimed rule "over Suvarnabhumi as far as the sea".', '完成兼并扶南；伊奢那跋摩自称统治“金地直至大海”。'),
         cult=g('B', 'Sambor Prei Kuk with its octagonal towers; the first Old Khmer inscriptions (from 611).', '三波坡雷古八角形塔；最早之古高棉文碑铭（611年起）。'),
         tech=g('C', 'Brick temple architecture and reservoirs standard for the region.', '砖构神庙与水池，属本区域通行技术。'),
         gov=g('C', 'Kings over vassal princes; the realm split soon after Queen Jayadevi.', '国王统辖藩属诸侯；阇耶提鞞女王后不久即分裂。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', L + 'inscriptions fall sharply; Water Chenla open to Javanese raids.', LZ + '碑铭锐减；水真腊易遭爪哇袭扰。'),
         mil=g('D', 'Water Chenla subdued by Java; its last king Mahipativarman beheaded by the king of Zabag.', '水真腊为爪哇所降；末王摩希提婆跋摩为阇婆格王所斩。'),
         cult=g('C', 'Few inscriptions; temple building continued on a small scale.', '碑铭稀少；神庙营建规模甚小。'),
         tech=g('C', 'No change in technology is recorded.', '技术无变化之记载。'),
         gov=g('C', 'Divided into Land and Water Chenla and several principalities (Vickery).', '分为陆、水真腊及若干小国（维克里）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。'))]

RAT[CAM] = [
    dict(econ=g('B', 'Rice surplus from the Roluos plain and the Indratataka reservoir supported a new royal capital.', '罗洛士平原与因陀罗塔塔卡水池之稻米剩余支撑新王都。'),
         mil=g('B', 'Jayavarman II subdued rival kings, ended Javanese overlordship and defeated a Cham army (790).', '阇耶跋摩二世降服诸王，摆脱爪哇宗主，败占婆军（790年）。'),
         cult=g('B', 'The devaraja cult; Bakong, the first great temple-mountain, and Preah Ko.', '神王崇拜；首座大型山庙巴孔寺与神牛寺。'),
         tech=g('B', 'Indratataka, the first large baray (3.8 by 0.8 km), began Angkorian hydraulic engineering.', '因陀罗塔塔卡为首座大型人工湖（3.8×0.8公里），开吴哥水利工程之端。'),
         gov=g('B', 'A consecrated king over provincial lords; priestly families served the court for generations (Sdok Kak Thom).', '受灌顶之王统辖各地首领；祭司家族世代侍奉王廷（斯多卡通碑）。'),
         soc=g('C', 'Ordinary for its time; corvée labour for temples.', '同时代一般水平；神庙徭役。')),
    dict(econ=g('B', 'Yasodharapura and the East Baray (7.5 km) sustained a growing urban population.', '耶输陀罗补罗与东池（7.5公里）供养日增之城市人口。'),
         mil=g('B', 'Rajendravarman II campaigned against Champa (946) and held the Khorat plateau.', '罗贞陀罗跋摩二世征占婆（946年），据呵叻高原。'),
         cult=g('B', 'Phnom Bakheng, Koh Ker and Banteay Srei (967), the finest Khmer relief carving.', '巴肯寺、贡开与女王宫（967年），高棉浮雕之精品。'),
         tech=g('B', 'The East Baray and the Koh Ker reservoir extended large-scale water storage.', '东池与贡开水库扩大了大规模蓄水。'),
         gov=g('B', 'Royal officials and temple estates, but a rival court at Koh Ker (928–944) and contested successions.', '有王室官员与神庙田产，但贡开另立王廷（928—944年），继承多争。'),
         soc=g('C', 'Ordinary for its time; temple foundations held land and labour.', '同时代一般水平；神庙基金占有土地与劳力。')),
    dict(econ=g('A', 'Angkor among the largest pre-industrial urban complexes; the West Baray (8 by 2.1 km) irrigated the plain.', '吴哥为前工业时代最大城市群之一；西池（8×2.1公里）灌溉平原。'),
         mil=g('B', 'Suryavarman I took Lavo and the Chao Phraya basin and fought Tambralinga and Champa.', '苏利耶跋摩一世取罗斛与湄南河流域，与单马令、占婆交战。'),
         cult=g('B', 'The Baphuon and Preah Vihear; Mahayana patronage beside the Shaivite state cult.', '巴芳寺与柏威夏寺；湿婆国教之外兼崇大乘。'),
         tech=g('B', 'The West Baray, the largest reservoir yet built in the region.', '西池为本区域迄今最大之水库。'),
         gov=g('B', 'An oath of loyalty sworn by about 4,000 officials (1011); land records in inscriptions.', '约四千官员宣誓效忠（1011年）；碑铭载田产簿籍。'),
         soc=g('C', 'Ordinary for its time; temple estates organised labour and storage.', '同时代一般水平；神庙田产组织劳力与仓储。')),
    dict(econ=g('A', 'Resources for Angkor Wat, the largest religious monument in the world, drawn from a dense rice economy.', '以稠密稻作经济供建世界最大宗教建筑吴哥窟。'),
         mil=g('B', 'Suryavarman II occupied Vijaya (1145) but failed against Đại Việt; Champa sacked the capital in 1177.', '苏利耶跋摩二世占毗阇耶（1145年），征大越失利；1177年都城遭占婆攻破。'),
         cult=g('A', 'Angkor Wat and Phimai; the Angkor style spread across the Khorat plateau and the Chao Phraya basin.', '吴哥窟与披迈寺；吴哥风格传遍呵叻高原与湄南河流域。'),
         tech=g('B', 'Angkor Wat\'s engineering on sand foundations and its moat; hydraulic city at full extent.', '吴哥窟砂基与护城河工程；水利城市规模达到极致。'),
         gov=g('B', 'Strong kings but usurpations (Jayavarman VI, Suryavarman II) and a minister\'s coup (1165).', '王权强大，然多篡位（阇耶跋摩六世、苏利耶跋摩二世）及大臣政变（1165年）。'),
         soc=g('C', 'Ordinary for its time; heavy corvée for the great temples.', '同时代一般水平；修建大庙之徭役繁重。')),
    dict(econ=g('A', 'Peak of Greater Angkor (0.7–0.9 M people, Klassen 2021); Angkor Thom and new reservoirs.', '大吴哥人口峰值（70—90万，克拉森2021年）；吴哥城与新水池。'),
         mil=g('A', 'Expelled the Cham, conquered Champa (1190–1203) and ruled the largest Khmer realm.', '逐占婆军，征服占婆（1190—1203年），疆域为高棉之最。'),
         cult=g('A', 'The Bayon, Ta Prohm and Preah Khan; Mahayana art spread across the realm.', '巴戎寺、塔布茏寺与圣剑寺；大乘艺术遍及全境。'),
         tech=g('B', 'Roads with stone bridges and rest houses across the empire.', '全境修筑石桥道路与驿舍。'),
         gov=g('B', 'Centralised royal works and provinces, still dependent on one king\'s authority.', '王室工程与行省高度集中，仍系于一王之权威。'),
         soc=g('A', '102 hospitals and 121 rest houses founded by the king (Ta Prohm and Preah Khan steles).', '国王设医院102所、驿舍121处（塔布茏寺、圣剑寺碑）。')),
    dict(econ=g('B', 'Angkor still large and wealthy, but the outer provinces and Champa were lost.', '吴哥仍大而富，但失外省与占婆。'),
         mil=g('C', 'Lost Champa (1220) and the upper Chao Phraya to Sukhothai; avoided war with the Yuan.', '失占婆（1220年）与湄南河上游于素可泰；避免与元交战。'),
         cult=g('B', 'Shaivite revival with large-scale defacing of Buddhist images; continued building at Angkor.', '湿婆派复兴，大规模毁损佛像；吴哥营建继续。'),
         tech=g('B', 'The hydraulic system maintained at its full extent.', '水利系统在全盛规模下维持。'),
         gov=g('B', 'Long, stable reigns (Indravarman II, Jayavarman VIII) over a smaller realm.', '因陀罗跋摩二世、阇耶跋摩八世长期稳定统治于缩小之疆域。'),
         soc=g('C', 'Ordinary for its time; the hospital network fell into disuse.', '同时代一般水平；医院体系废弛。')),
    dict(econ=g('B', 'Zhou Daguan describes markets run by women, Chinese traders and three rice harvests a year.', '周达观记妇女主市、华商往来、一年三四熟。'),
         mil=g('C', 'No major wars recorded; Siamese raids had laid waste villages (Zhou Daguan).', '无大战记载；暹人入寇使村落荒芜（周达观）。'),
         cult=g('B', 'Theravāda Buddhism adopted as the state religion; the last Sanskrit inscription (1327).', '立上座部佛教为国教；最后一方梵文碑铭（1327年）。'),
         tech=g('C', 'No new major works; maintenance of the inherited system.', '无新大型工程；维护既有系统。'),
         gov=g('B', 'A functioning court and provinces described by Zhou Daguan, after Indravarman III\'s coup.', '因陀罗跋摩三世政变后，周达观所记朝廷与州郡运转如常。'),
         soc=g('C', 'Slavery widespread; schooling through Buddhist monasteries (Zhou Daguan).', '奴婢普遍；教育经由佛寺（周达观）。')),
    dict(econ=g('C', 'Decline of Angkor\'s hydraulic economy amid droughts and floods (Britannica: a state "in eclipse").', '旱涝之下吴哥水利经济衰退（大英百科：国家“处于衰落”）。'),
         mil=g('D', 'Ayutthaya occupied Angkor (1352–1357, 1393–1394) and took it in 1431 (Britannica).', '阿瑜陀耶占吴哥（1352—1357、1393—1394年），1431年陷之（大英百科）。'),
         cult=g('C', 'Theravāda monasteries; no new monuments of note.', '上座部寺院；无重要新建筑。'),
         tech=g('C', 'The hydraulic network silted and was no longer extended.', '水利网淤塞，不再扩建。'),
         gov=g('C', 'Chronicle successions disputed and interrupted by Siamese occupations.', '编年史所载继承多争，屡为暹罗占领所断。'),
         soc=g('C', 'Ordinary for its time; war and plague after the mid-14th century.', '同时代一般水平；14世纪中叶后战乱与疫病。')),
    dict(econ=g('C', 'River trade at Phnom Penh replaced Angkor\'s rice-temple economy (Britannica: a minor state).', '金边之河运贸易取代吴哥之稻作神庙经济（大英百科：小国）。'),
         mil=g('C', 'Held the Mekong heartland against Ayutthaya; no expansion.', '据守湄公河腹地对抗阿瑜陀耶；无扩张。'),
         cult=g('C', 'Theravāda Buddhism and Middle Khmer literature; Angkor Wat kept as a Buddhist shrine.', '上座部佛教与中古高棉文学；吴哥窟作为佛寺沿用。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Succession wars among Ponhea Yat\'s descendants (Britannica: "uncertain dates").', '波涅亚后裔争位（大英百科：“日期不确定”）。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('B', 'A time of Cambodian prosperity (Britannica); Longvek a port for Chinese, Japanese, Malay and Iberian traders.', '柬埔寨繁荣时期（大英百科）；洛韦为华、日、马来及伊比利亚商人之港口。'),
         mil=g('C', 'Ang Chan I held off Ayutthaya, but Longvek fell in 1594 (Britannica).', '安赞一世抵御阿瑜陀耶，然洛韦于1594年陷落（大英百科）。'),
         cult=g('C', 'Ang Chan I reoccupied Angkor and restored some temples (Britannica); Angkor Wat\'s unfinished reliefs completed.', '安赞一世重据吴哥并修复若干神庙（大英百科）；补刻吴哥窟未完成之浮雕。'),
         tech=g('C', 'Standard technology; firearms acquired through European traders.', '通行技术；经欧洲商人获得火器。'),
         gov=g('C', 'Sdach Korn\'s usurpation and a decade of civil war before Ang Chan I\'s restoration.', '斯达甘篡位及十年内战，后安赞一世复位。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('C', 'Trade continued at a reduced level after the sack of Longvek.', '洛韦遭劫后贸易缩减延续。'),
         mil=g('D', 'Naresuan sacked Lovek and carried off many captives (Britannica); Spanish adventurers fought in the succession war.', '纳黎萱攻破洛韦并掳走大批人口（大英百科）；西班牙冒险者卷入争位战争。'),
         cult=g('C', 'Theravāda monastic culture continued.', '上座部寺院文化延续。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('D', 'Five kings in nine years, some installed from Ayutthaya; Britannica: "weak kings being undermined by members of their families".', '九年五王，数王由阿瑜陀耶扶立；大英百科：“弱君为宗室所掣肘”。'),
         soc=g('C', 'Ordinary for its time; war and deportations.', '同时代一般水平；战乱与掳掠。')),
    dict(econ=g('C', 'Phnom Penh trade with the Dutch and Japanese; the Mekong outlet passing to Vietnamese settlers.', '金边与荷兰、日本贸易；湄公河出海口渐为越人所据。'),
         mil=g('C', 'Defeated Siamese invasions (1622) but relied on Nguyễn help and suffered their interventions.', '击退暹罗入侵（1622年），然依赖阮主援助并屡受其干预。'),
         cult=g('C', 'Theravāda culture; a king converted to Islam with Cham and Malay support.', '上座部文化；一王在占人与马来人支持下改宗伊斯兰教。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Rival princes backed by Siam and the Nguyễn (Britannica).', '诸王子分由暹罗与阮主支持（大英百科）。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('C', 'Cut off from the sea, trading abroad only with Vietnamese permission (Library of Congress country study).', '与海隔绝，对外贸易须经越南许可（美国国会图书馆国别研究）。'),
         mil=g('D', 'Lost the Mekong delta to the Nguyễn; kings sought Tai or Vietnamese protection and "lost territory and sovereignty" (Britannica).', '湄公河三角洲失于阮主；国王求庇于暹越而“失地丧权”（大英百科）。'),
         cult=g('C', 'Theravāda monastic culture continued.', '上座部寺院文化延续。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('D', '22 monarchs between 1603 and 1848 (Britannica), installed alternately by Siam and the Nguyễn amid civil wars.', '1603至1848年间凡22君（大英百科），由暹罗与阮主交替扶立，内战不断。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('C', 'A reduced inland rice economy without Battambang and the sea.', '失马德望与出海口后之内陆稻作经济。'),
         mil=g('D', 'Battambang and Siem Reap ceded to Siam for Eng\'s restoration (1794, Britannica); Vietnamese troops restored Ang Chan II (1813).', '为安英复位割马德望与暹粒于暹罗（1794年，大英百科）；越军扶安赞二世复位（1813年）。'),
         cult=g('C', 'Theravāda monastic culture continued.', '上座部寺院文化延续。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('D', 'A regency (1796–1806), then Ang Chan II acknowledging both Siamese and Vietnamese suzerainty (Britannica).', '摄政（1796—1806年），其后安赞二世兼认暹越宗主（大英百科）。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('C', 'Recovery of an inland rice economy after the war of 1841–1845.', '1841—1845年战后内陆稻作经济之恢复。'),
         mil=g('D', 'Restored by Siamese arms; Duong crowned only after the Vietnamese troops left (Britannica); sought French protection.', '依暹军复国；越军撤走后安东方得加冕（大英百科）；求法国保护。'),
         cult=g('C', 'Theravāda monasteries rebuilt; Ang Duong known as a poet-king.', '重建上座部寺院；安东以诗人国王著称。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Royal administration restored by Ang Duong under Siamese protection.', '安东在暹罗保护下恢复王室行政。'),
         soc=g('C', 'Ordinary for its time; recovery from war and depopulation.', '同时代一般水平；战乱与人口流失后之恢复。'))]

RAT[CHA] = [
    dict(econ=g('C', L + 'a coastal kingdom trading aloeswood, gold and tortoiseshell (Liang shu).', LZ + '滨海王国，贸易沉香、黄金与玳瑁（《梁书》）。'),
         mil=g('C', 'Won independence from the Han commandery and held it against the Jin.', '脱离汉郡独立并抵御晋。'),
         cult=g('C', L + 'little is recorded before the Sanskrit inscriptions of the 4th century.', LZ + '4世纪梵文碑铭以前少有记载。'),
         tech=g('C', L + 'standard technology of the coast.', LZ + '沿海通行技术。'),
         gov=g('C', L + 'kings of one house with a chief minister.', LZ + '一家之王与国相为治。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Coastal trade and new rice land; Fan Wen coveted the fertile Rinan plain (Liang shu).', '沿海贸易与新垦稻田；范文觊觎日南沃土（《梁书》）。'),
         mil=g('B', 'Fan Wen annexed neighbouring states and held Rinan (347–350); raids on Jiaozhi continued.', '范文吞并旁国，据日南（347—350年）；寇交趾不断。'),
         cult=g('B', 'Bhadravarman I founded Mỹ Sơn; the earliest Cham-language inscription (Đông Yên Châu).', '拔陀罗跋摩一世创美山；最早之占语碑铭（东安州）。'),
         tech=g('C', 'Fan Wen introduced Chinese-style palaces, war chariots and weapons (Liang shu).', '范文引入中式宫室、兵车与器械（《梁书》）。'),
         gov=g('C', 'Usurpations and succession killings (Fan Wen, Didzhen\'s nephew).', '多篡弑之事（范文、敌真之甥）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Gold and silver statues melted down by the Song army (446) show royal wealth.', '刘宋军熔其金人得金数十万斤（446年），可见王室之富。'),
         mil=g('C', 'Raided Rinan yearly but lost the capital to the Song (446).', '岁寇日南，然都城为刘宋攻破（446年）。'),
         cult=g('C', 'Hindu and Buddhist cults; writing on palm leaves (Liang shu).', '印度教与佛教并行；书于树叶（《梁书》）。'),
         tech=g('C', 'Standard technology of the coast.', '沿海通行技术。'),
         gov=g('C', 'A Funanese prince\'s usurpation and a restoration in the late 5th century.', '5世纪末扶南王子篡位与复位。'),
         soc=g('C', 'Ordinary for its time; trial by elephant (Liang shu).', '同时代一般水平；以象踏刑罪（《梁书》）。')),
    dict(econ=g('C', 'Coastal trade; tribute to Liang and Sui.', '沿海贸易；朝贡梁与隋。'),
         mil=g('C', 'Defeated by the Sui army of Liu Fang (605).', '为隋将刘方所败（605年）。'),
         cult=g('B', 'Sambhuvarman rebuilt the Bhadreśvara temple at Mỹ Sơn in brick.', '商菩跋摩以砖重建美山拔陀罗首罗神庙。'),
         tech=g('C', 'Brick temple architecture standard in the region.', '本区域通行之砖构神庙。'),
         gov=g('C', 'Rule of the Gangaraja line over the coastal principalities.', '恒河王系统辖沿海诸地区。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Recovery of trade after the Sui sack; tribute to Tang.', '隋劫后贸易恢复；朝贡唐朝。'),
         mil=g('C', 'No major wars recorded after 605.', '605年后无重大战事记载。'),
         cult=g('C', 'Continued building at Mỹ Sơn and Simhapura.', '美山与僧伽补罗继续营建。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Prabhasadharma murdered by a minister (645); a queen and an interregnum followed.', '范镇龙为大臣所弑（645年）；继以女王与空位。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Coastal trade and embassies to Tang.', '沿海贸易与遣使唐朝。'),
         mil=g('C', 'No major wars recorded.', '无重大战事记载。'),
         cult=g('B', 'Mỹ Sơn E1 style and the inscriptions of Vikrantavarman I.', '美山E1风格与毗建陀跋摩一世碑铭。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'The title rajadiraja asserted over the principalities; long, stable reigns.', '以“万王之王”统摄诸地区；在位长而稳定。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Trade from the southern ports; temples plundered by Javanese raiders.', '南方港口贸易；神庙遭爪哇来袭者劫掠。'),
         mil=g('C', 'Javanese fleets burned temples (774, 787); Harivarman I raided Tang Annam.', '爪哇舰队焚庙（774、787年）；诃梨跋摩一世袭唐安南。'),
         cult=g('C', 'Po Nagar temple rebuilt after the raids.', '遭袭后重建天依女神庙。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'A southern dynasty at Virapura with the northern principalities kept.', '南方王朝都毗罗补罗，仍领北方诸地区。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('B', 'Height of Cham maritime trade with China, Java and the Middle East.', '占婆与中国、爪哇、中东海上贸易之鼎盛。'),
         mil=g('C', 'Held its own until Lê Hoàn sacked Indrapura (982).', '自保有余，至黎桓攻破因陀罗补罗（982年）。'),
         cult=g('A', 'Đồng Dương Buddhist monastery (875) and the classical Mỹ Sơn style, a distinct Cham art.', '同阳佛寺（875年）与美山古典风格，自成一格之占婆艺术。'),
         tech=g('C', 'Brick temple building of high quality but standard techniques.', '砖构神庙质量高，然技术属通行。'),
         gov=g('C', 'King of kings over principalities with their own lords.', '万王之王统辖自有首领之诸地区。'),
         soc=g('C', 'Ordinary for its time.', '同时代一般水平。')),
    dict(econ=g('C', 'Trade with Song China continued from Vijaya.', '自毗阇耶与宋朝通商不辍。'),
         mil=g('D', 'A Vietnamese usurper ruled the north; Đại Việt sacked Vijaya and killed the king (1044).', '越人篡据北方；大越攻破毗阇耶并杀王（1044年）。'),
         cult=g('C', 'Building continued at Mỹ Sơn and Po Nagar.', '美山与天依女神庙营建继续。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Capital moved south to Vijaya; usurpations and short reigns.', '迁都南方毗阇耶；篡位频仍，在位短暂。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Rebuilding after the Lý sack; trade with Song.', '李朝劫掠后重建；与宋通商。'),
         mil=g('D', 'Rudravarman III captured by Lý Thánh Tông and forced to cede three districts (1069).', '律陀罗跋摩三世为李圣宗所俘，被迫割三州（1069年）。'),
         cult=g('C', 'Restoration of the Mỹ Sơn temples.', '修复美山诸庙。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Revolts in Panduranga against the king (1050).', '宾童龙反抗国王（1050年）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Ordinary coastal economy with trade to Song China.', '一般沿海经济，与宋通商。'),
         mil=g('C', 'Harivarman IV repelled Đại Việt and the Khmer; later kings tributary to Đại Việt.', '诃梨跋摩四世击退大越与高棉；后王朝贡大越。'),
         cult=g('C', 'Mỹ Sơn restored by Harivarman IV.', '诃梨跋摩四世修复美山。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Usurpation by Paramabhodhisatva (1081–1086) and restoration.', '波罗摩菩提萨埵篡位（1081—1086年）与复位。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Ordinary coastal economy; horses sought from China for war.', '一般沿海经济；为战事求购中国马匹。'),
         mil=g('B', 'Jaya Indravarman IV\'s fleet sacked Yasodharapura and killed the Khmer king (1177).', '阇耶因陀罗跋摩四世舰队攻破耶输陀罗补罗，杀高棉王（1177年）。'),
         cult=g('C', 'Building at Mỹ Sơn and Vijaya (Bình Định towers).', '美山与毗阇耶营建（平定诸塔）。'),
         tech=g('C', 'Naval warfare on inland waters; otherwise standard technology.', '内陆水战；余属通行技术。'),
         gov=g('C', 'Reunified by Jaya Harivarman I after civil war and Khmer occupation.', '内战与高棉占领后由阇耶诃梨跋摩一世重新统一。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', L + 'war and occupation disrupted trade.', LZ + '战乱与占领扰乱贸易。'),
         mil=g('D', 'Conquered by Jayavarman VII; kings installed and removed by the Khmer.', '为阇耶跋摩七世所征服；国王由高棉废立。'),
         cult=g('C', 'Bayon-style Khmer influence on Cham temples (Tháp Bánh Ít).', '巴戎风格之高棉影响及于占婆神庙（银塔）。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('D', 'Khmer-installed kings, revolts and civil war until annexation (1203).', '高棉扶立之王，叛乱与内战，至兼并（1203年）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Trade with Yuan China and the ports of the archipelago.', '与元朝及群岛诸港通商。'),
         mil=g('B', 'Indravarman V\'s guerrilla resistance forced the Yuan army out (1283–1285).', '因陀罗跋摩五世游击抵抗迫使元军撤离（1283—1285年）。'),
         cult=g('C', 'Po Klong Garai and late Mỹ Sơn temples.', '波克朗加莱塔与晚期美山诸庙。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Restored royal line with stable reigns; Ô and Lý ceded by treaty (1306).', '复国王统在位稳定；依约割乌、里二州（1306年）。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Plunder from the raids on Đại Việt; ordinary coastal trade.', '劫掠大越所得；一般沿海贸易。'),
         mil=g('A', 'Po Binasuor sacked Thăng Long from 1371, killed Emperor Trần Duệ Tông (1377) and regained the lost provinces (Salem Press).', '制蓬峨自1371年屡破升龙，陈睿宗战死（1377年），收复失地（塞勒姆出版社）。'),
         cult=g('C', 'Few new monuments; Cham script in court records.', '新建筑少；宫廷文书用占文。'),
         tech=g('C', 'Standard technology; Po Binasuor was killed by Vietnamese gunfire (1390).', '通行技术；制蓬峨为越军火器所杀（1390年）。'),
         gov=g('C', 'A strong king, but power rested on him alone and collapsed at his death.', '国王强势，然权力系于一身，身死即崩。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Trade with Ming China; Champa a stop for Zheng He\'s fleets (1405–1433).', '与明朝通商；占城为郑和舰队停泊之地（1405—1433年）。'),
         mil=g('D', 'Lost northern provinces to the Hồ (1402) and Vijaya to the Lê (1471).', '北部诸州失于胡朝（1402年），毗阇耶失于后黎（1471年）。'),
         cult=g('C', 'Late Cham temples; Islam reaching the ports.', '晚期占婆神庙；伊斯兰教传入港口。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Succession wars among the princes from the 1440s.', '1440年代起诸王子争位。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Panduranga\'s ports traded with the Malay world and the Portuguese.', '宾童龙港口与马来世界及葡萄牙人通商。'),
         mil=g('D', 'A remnant tributary to the Lê, unable to recover the north.', '朝贡后黎之残余，无力收复北方。'),
         cult=g('C', 'Islam and the Bani tradition spread among the Cham.', '伊斯兰教与巴尼派传统在占人中传播。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', L + 'the Panduranga dynasties are known mainly from a later chronicle.', LZ + '宾童龙诸王主要见于后世编年史。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。')),
    dict(econ=g('C', 'Ports trading with the Malay world and Makassar; a shrinking territory.', '港口与马来世界、望加锡通商；疆土日蹙。'),
         mil=g('D', 'Lost Phú Yên (1611) and Kauthara (1653), then conquered by the Nguyễn (1692).', '失富安（1611年）与古笪罗（1653年），终为阮主征服（1692年）。'),
         cult=g('C', 'Po Rome, a Muslim king, honoured as a god in Cham tradition.', '穆斯林国王婆罗美在占族传统中被奉为神。'),
         tech=g('C', 'Standard technology of the region.', '本区域通行技术。'),
         gov=g('C', 'Po Rome\'s long reign; later kings fought the Nguyễn and lost.', '婆罗美长期在位；后王与阮主交战失败。'),
         soc=g('C', L + 'ordinary for its time.', LZ + '同时代一般水平。'))]

RSRC = {FUN: 'enwiki;liangshu54_ws', CHE: 'enwiki', CAM: 'enwiki;britannica;klassen2021;loc_cambodia', CHA: 'enwiki;liangshu54_ws;salem_champa'}
for pid in ALL:
    ids, rows_ = PH[pid], RAT[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, gr in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in gr.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=RSRC[pid], rated_on='2026-11-11', **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source=W)

d.save()
print('S129: switches', SW, 'phases', PH)
