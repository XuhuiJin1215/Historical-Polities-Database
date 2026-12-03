"""S97 — S3-G01-B8: Five Dynasties and Ten Kingdoms, with the Later Three Kingdoms of Korea and the Yunnan successors (883–979).
PROPOSED 2026-11-09; APPLIED 2026-11-09 with D1 a, D2 a, D3 a (Xuhui), and Later Shu Culture 930–955, Wuyue Culture 948–978 and
Economy (all phases) and Former Jin Military 908–923 lowered from A to B (Southern Tang Culture stays A). Report notes/sessions/2026-11-09-S97-G01-B8.md. Template: changes/S96_G01_B7.py.

Polities (24): Later Baekje P00363, Yan (Lulong) P00366, Former Jin P00368, T'aebong P00375, Qi P00376, Dachanghe P00377,
Wu P00378, Later Liang P00379, Former Shu P00380, Chu P00381, Wuyue P00382, Min P00384, Zhao (Chengde) P00386,
Southern Han P00391, Later Tang P00395, Jingnan P00396, Dayining P00399, Later Shu P00405, Later Jin P00408,
Southern Tang P00410, Later Han P00414, Qingyuan P00416, Later Zhou P00422, Northern Han P00423.
No `part` questions on the summary page. No rubric anchor lies in this batch.

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1) -> polity rows retired.

Switches (recommendation first; every combination tested, see the report):
  D1 Start of the late-Tang regional regimes and their analogues (Former Jin, Qi, Former Shu, Wu, Wuyue, Min, Chu, Yan,
     Southern Han, Jingnan, Later Shu, Qingyuan, T'aebong):
      'a' I1 (de facto independence), the test already used for the Guiyi Circuit (848; S96) and the Tahirids: from the year
          the founder held the core with his own army and kept it against rivals and the court, which only confirmed him.
          Former Jin 883, Qi 887, Former Shu 891, Wu 892, Wuyue 893, Min 893, T'aebong 895, Chu 896, Yan 897 (installed by
          Li Keyong in 895, independent from 897: I2 T3), Southern Han 901, Jingnan 912, Later Shu 930, Qingyuan 947.
          The princely and imperial titles become phase boundaries or ruler rows; the conventional dates go in the notes.
    | 'b' keep the legacy (conventional, title-based) starts: Former Jin 896, Qi 901, Former Shu 907, Wu 902, Wuyue 907,
          Min 909, T'aebong 901, Chu 907, Yan 895, Southern Han 917, Jingnan 924, Later Shu 934, Qingyuan 949; the I1 years
          are named in the span notes as nominal starts.
  D2 Later Jin under the Liao (936–942):
      'a' a polity from 936, with a nominal `vassal_of` Liao 936–942: Shi Jingtang was Later Tang's own governor, not an
          outsider installed by the patron, and Later Jin kept its own government, army and diplomacy (I2 T3 passed)
    | 'b' a polity only from 942, when Shi Chonggui repudiated vassalage: 936–942 fails I2 T3 (Liao invested Shi Jingtang
          and received the Sixteen Prefectures and tribute); Shi Jingtang's row is deleted
  D3 Government type of Wu under Xu Wen and Xu Zhigao (908–937):
      'a' dual rule (gov.mon.dual): a military strongman with his own army ruled beside the Yang princes (Appendix B; the
          Eastern Wei and Northern Zhou precedent of S95 D3); Xu Wen and Xu Zhigao are `effective_ruler` rows
    | 'b' autocratic monarchy with the two Xus as `regent` rows (the S96 D3 Heian reading)

Run from the repo root:  python changes/S97_G01_B8.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S97_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}
A = SW['D1'] == 'a'
LJA = SW['D2'] == 'a'
DUALW = SW['D3'] == 'a'
d = Data('.', session='S97')
W = 'enwiki'
LB, YAN, JIN, TAE, QI, DCH, WU, LL, FS, CHU, WY, MIN, ZHAO, SH, LT, JN, DYN, LS, LJ, ST, LH, QY, LZ, NH = (
    'P00363', 'P00366', 'P00368', 'P00375', 'P00376', 'P00377', 'P00378', 'P00379', 'P00380', 'P00381', 'P00382', 'P00384',
    'P00386', 'P00391', 'P00395', 'P00396', 'P00399', 'P00405', 'P00408', 'P00410', 'P00414', 'P00416', 'P00422', 'P00423')
ALL = (LB, YAN, JIN, TAE, QI, DCH, WU, LL, FS, CHU, WY, MIN, ZHAO, SH, LT, JN, DYN, LS, LJ, ST, LH, QY, LZ, NH)
TANG, NZ, SILLA, GOR, LIAO, DALI, NSONG = 'P00266', 'P00307', 'P00139', 'P00392', 'P00390', 'P00411', 'P00426'
SA = {JIN: 883, QI: 887, FS: 891, WU: 892, WY: 893, MIN: 893, TAE: 895, CHU: 896, YAN: 897, SH: 901, JN: 912, LS: 930, QY: 947}
SB = {JIN: 896, QI: 901, FS: 907, WU: 902, WY: 907, MIN: 909, TAE: 901, CHU: 907, YAN: 895, SH: 917, JN: 924, LS: 934, QY: 949}
S0 = SA if A else SB
LJ0 = 936 if LJA else 942
CHINESE = (YAN, JIN, QI, WU, LL, FS, CHU, WY, MIN, ZHAO, SH, LT, JN, LS, LJ, ST, LH, QY, LZ, NH)
SHATUO = (JIN, LT, LJ, LH, NH)

d.add_source('songshi_hh', 'Song shi 宋史, household counts recorded when the southern states and Northern Han surrendered (963–979), as cited in secondary summaries (zhwiki 五代十国; for Wuyue also chinadigitaltimes.net, 2026, citing the Song shi annals)',
             'https://chinadigitaltimes.net/chinese/?p=725158', '2026-11-09',
             'Jingnan 142,300 households (963); Hunan 97,388 (963); Later Shu 534,029 (965); Southern Han 170,263 (971); Southern Tang 655,065 (975); Wuyue 550,680 (978, 14 prefectures); Qingyuan 151,978 (978); Northern Han 35,220 (979)')
d.add_source('he2016', 'He Fanneng, Li Meijiao and Liu Haolong, "Reconstruction of cropland area at Lu scale … in the Northern Song Dynasty", Acta Geographica Sinica 71.11 (2016), table 1',
             'https://www.geog.com.cn/article/2016/0375-5444/0375-5444-71-11-1967/T1-0375-5444-71-11-1967.html', '2026-11-09',
             'Registered households: 976, 3.091 M; 997, 4.133 M')
d.add_source('bigenc', 'Great Russian Encyclopedia (Bolshaya rossiyskaya entsiklopediya), "Duan Siping"', 'https://bigenc.ru/c/duan-sypin-2faf4d', '2026-11-09',
             'Yang Ganzhen became ruler of Da Yining (929–937) in 930; Duan Siping defeated him in 936 and founded Dali in 937')
d.add_source('bryson2019', 'Megan Bryson, "The Great Kingdom of Eternal Peace: Buddhist Kingship in Tenth-Century Dali", Asia Major (2019), as cited by enwiki "Dachanghe"',
             'https://en.wikipedia.org/wiki/Dachanghe', '2026-11-09', 'Dachanghe rulers Zheng Maisi 903–909, Zheng Renmin 910–926, Zheng Longdan 926–927')

# ------------------------------------------------------------------ 1. names, founders, enwiki titles
for pid, t in [(LB, 'Later Baekje'), (YAN, 'Yan (Five Dynasties period)'), (JIN, 'Jin (Later Tang precursor)'), (TAE, "T'aebong"),
               (QI, "Qi (Li Maozhen's state)"), (DCH, 'Dachanghe'), (WU, 'Yang Wu'), (LL, 'Later Liang (Five Dynasties)'), (FS, 'Former Shu'),
               (CHU, 'Ma Chu'), (WY, 'Wuyue'), (MIN, 'Min (Ten Kingdoms)'), (ZHAO, 'Zhao (Five Dynasties period)'), (SH, 'Southern Han'),
               (LT, 'Later Tang'), (JN, 'Jingnan'), (LS, 'Later Shu'), (LJ, 'Later Jin (Five Dynasties)'), (ST, 'Southern Tang'),
               (LH, 'Later Han (Five Dynasties)'), (QY, 'Qingyuan Circuit'), (LZ, 'Later Zhou'), (NH, 'Northern Han')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(DYN, source='enwiki', note_en='No enwiki article covers Dayining (it is treated in "Dachanghe" and "Duan Siping"), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基无大义宁专条（见“大长和”“段思平”条），故enwiki与wikidata留空（S91b规则）。')
d.set_polity(LB, founder_en='Gyeon Hwon', founder_zh='甄萱', source='enwiki')
d.set_polity(TAE, founder_en='Gung Ye', founder_zh='弓裔', source='enwiki')
if A:
    d.set_polity(MIN, founder_en='Wang Chao', founder_zh='王潮', source='enwiki')
    d.set_polity(SH, founder_en='Liu Yin', founder_zh='刘隐', source='enwiki')
for pid, typ, en, zh, s, e, nen, nzh in [
        (LB, 'official', 'Baekje', '百济', 900, 936, 'The state\'s own name from Gyeon Hwon\'s proclamation at Wansanju (900); "Later" is historiographic', '甄萱于完山州称王（900年）后之国号；“后”为史家所加'),
        (LB, 'alternative', 'Hubaekje', '后百济', '', '', 'Korean form of the historiographic name', '史学名称之朝鲜语读法'),
        (TAE, 'alternative', 'Taebong', '泰封', '', '', 'Revised Romanisation (the McCune–Reischauer form is the enwiki title)', '新罗马字拼写（英文维基条目用马科恩—赖肖尔式）'),
        (JIN, 'alternative', 'Hedong', '河东', '', '', 'After the Hedong Circuit, its core', '因其核心河东道而名'),
        (JIN, 'official', 'Jin', '晋', 896, 923, 'Li Keyong was created Prince of Jin (1 January 896); "Former" is historiographic', '李克用受封晋王（896年1月1日）；“前”为史家所加'),
        (QI, 'official', 'Qi', '岐', 901, 924, 'Li Maozhen was created Prince of Qi (901)', '李茂贞受封岐王（901年）'),
        (YAN, 'alternative', 'Great Yan', '大燕', 911, 913, 'Liu Shouguang\'s imperial name', '刘守光称帝之国号'),
        (ZHAO, 'official', 'Zhao', '赵', 910, 922, 'After Wang Rong\'s title Prince of Zhao', '因王镕赵王之号'),
        (ZHAO, 'alternative', 'Chengde Circuit', '成德军', '', '', 'The Tang circuit that formed the state', '构成此国之唐代藩镇'),
        (WU, 'alternative', 'Yang Wu', '杨吴', '', '', 'After the ruling Yang house', '因杨氏而名'),
        (WU, 'alternative', 'Hongnong', '弘农', 905, 919, 'After the princely title of Yang Wo and Yang Longyan', '因杨渥、杨隆演弘农王之号'),
        (WU, 'alternative', 'Southern Wu', '南吴', '', '', 'To distinguish it from the Wu of antiquity', '以别于先秦之吴'),
        (WU, 'alternative', 'Huainan', '淮南', '', '', 'After the Huainan Circuit, its core', '因其核心淮南道而名'),
        (LL, 'official', 'Liang', '梁', 907, 923, 'The dynasty\'s own name; "Later" is historiographic', '朝代自称；“后”为史家所加'),
        (FS, 'official', 'Shu', '蜀', 903, 925, 'Prince of Shu (903), then the Great Shu empire (907)', '903年封蜀王，907年称大蜀皇帝'),
        (FS, 'alternative', 'Wang Shu', '王蜀', '', '', 'After the ruling Wang house', '因王氏而名'),
        (CHU, 'alternative', 'Ma Chu', '马楚', '', '', 'After the ruling Ma house', '因马氏而名'),
        (CHU, 'alternative', 'Southern Chu', '南楚', '', '', 'To distinguish it from the Chu of antiquity', '以别于先秦之楚'),
        (MIN, 'alternative', 'Great Min', '大闽', 933, 945, 'Imperial name under Wang Yanjun and his successors', '王延钧称帝后之国号'),
        (SH, 'official', 'Great Yue', '大越', 917, 918, 'Liu Yan\'s first imperial name', '刘䶮称帝初之国号'),
        (SH, 'official', 'Great Han', '大汉', 918, 971, 'Name adopted in 918', '918年所改国号'),
        (LT, 'official', 'Tang', '唐', 923, 937, 'Li Cunxu claimed to restore the Tang dynasty; "Later" is historiographic', '李存勖自称复兴唐室；“后”为史家所加'),
        (JN, 'alternative', 'Nanping', '南平', '', '', 'After Gao Jixing\'s title Prince of Nanping (924)', '因高季兴南平王之号（924年）'),
        (JN, 'alternative', 'Northern Chu', '北楚', '', '', 'A Song-era name', '宋人之称'),
        (DCH, 'alternative', 'Changhe', '长和', '', '', 'Short form', '简称'),
        (DYN, 'alternative', 'Great Yining', '大义宁', '', '', 'English rendering', '英译'),
        (LS, 'official', 'Shu', '蜀', 933, 965, 'Prince of Shu (933), then emperor of Shu (934)', '933年封蜀王，934年称帝'),
        (LS, 'alternative', 'Meng Shu', '孟蜀', '', '', 'After the ruling Meng house', '因孟氏而名'),
        (LJ, 'official', 'Jin', '晋', LJ0, 947, 'The dynasty\'s own name; "Later" is historiographic', '朝代自称；“后”为史家所加'),
        (ST, 'official', 'Qi', '齐', 937, 939, 'Xu Zhigao\'s first dynastic name (Great Qi)', '徐知诰初建国号大齐'),
        (ST, 'official', 'Tang', '唐', 939, 975, 'Renamed Tang when Xu Zhigao took the surname Li (939)', '939年徐知诰复姓李，改国号唐'),
        (ST, 'alternative', 'Jiangnan', '江南', 958, 975, 'After 958 the rulers styled themselves Rulers of Jiangnan (江南国主)', '958年后自称江南国主'),
        (LH, 'official', 'Han', '汉', 947, 951, 'The dynasty\'s own name; "Later" is historiographic', '朝代自称；“后”为史家所加'),
        (QY, 'official', 'Pinghai Circuit', '平海军', 964, 978, 'Renamed by Song (9 March 964)', '宋改名（964年3月9日）'),
        (LZ, 'official', 'Zhou', '周', 951, 960, 'The dynasty\'s own name; "Later" is historiographic', '朝代自称；“后”为史家所加'),
        (NH, 'official', 'Han', '汉', 951, 979, 'Liu Min continued the Han name of his brother Liu Zhiyuan\'s dynasty', '刘旻沿用其兄刘知远所建之汉号')]:
    if s != '' and s < (S0.get(pid, 0) if pid in S0 else 0):
        s = S0[pid]
    if pid == LJ and s != '' and s < LJ0:
        s = LJ0
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)

for r in d.t['polity_names']:      # a legacy name range that starts before the polity under D1 a
    if r['polity_id'] in S0 and r['start'] and int(r['start']) < S0[r['polity_id']]:
        old = r['start']; r['start'] = str(S0[r['polity_id']]); d._touch('polity_names')
        d._note('set_name', r['polity_id'], f"{d.label(r['polity_id'])}: name {r['name_en']} start {old} -> {r['start']} (inside the span, S97 D1)", 'enwiki')

# ------------------------------------------------------------------ 2. spans
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')
I1 = ('The start follows I1 (de facto independence), the test used for the Guiyi Circuit (S96) and the Tahirids: the founder held the core with his own army and kept it against rivals and the court, which only confirmed him (S97 D1 a). Britannica, the independent source read, gives only the conventional dates, so the I1 year rests on enwiki and its sources (the Zizhi tongjian) and its certainty is probable. ',
      '起始依I1（事实独立）判定，与归义军（S96）、塔希尔王朝同一标准：创立者以自有军队据守核心地区，抗衡对手与朝廷，朝廷仅予追认（S97 D1 a）。所读独立来源（大英百科）仅载通行年份，I1年份据英文维基及其所本（《资治通鉴》），故确定性为“可能”。')
CONV = ('Conventional (title-based) start kept (S97 D1 b). ', '保留通行之（以封号为准之）起始（S97 D1 b）。')
def span(pid, en_a, zh_a, en_b, zh_b, tail_en, tail_zh, src='enwiki', cert='', wo=True):
    head_en, head_zh = (I1[0] + en_a, I1[1] + zh_a) if A else (CONV[0] + en_b, CONV[1] + zh_b)
    w = WO if wo else ('', '')
    cert = cert or ('probable' if A else '')
    kw = {'certainty': cert} if cert else {}
    d.set_span(pid, 1, start=S0[pid], source=src, note_en=head_en + tail_en + T_A[0] + w[0], note_zh=head_zh + tail_zh + T_A[1] + w[1], **kw)

span(JIN, 'From Li Keyong\'s appointment as military governor of Hedong after he retook Chang\'an from Huang Chao (883); the court\'s campaign against him failed (890). Nominal start 896 (created Prince of Jin, 1 January 896); enwiki gives "883 (or 896 or 907)". ',
     '自李克用逐黄巢、收复长安后受任河东节度使（883年）起；朝廷讨伐失败（890年）。名义起始896年（896年1月1日封晋王）；英文维基作“883年（或896、907年）”。',
     'From Li Keyong\'s creation as Prince of Jin (1 January 896). Nominal start 883 (military governor of Hedong; I1). ', '自李克用封晋王（896年1月1日）起。名义起始883年（河东节度使；I1）。',
     'Li Cunxu refused to recognise Later Liang and kept the Tang era name; ends when he proclaimed the Tang dynasty (Later Tang, 923). ', '李存勖不奉后梁正朔，沿用唐年号；以其称帝建唐（后唐，923年）为终。', src='enwiki')
span(QI, 'From Li Maozhen\'s appointment as military governor of Fengxiang (887), which he held against the court (893) and from which he seized Emperor Zhaozong (901–903). Nominal start 901 (Prince of Qi). ',
     '自李茂贞任凤翔节度使（887年）起；曾抗拒朝廷（893年），并挟持昭宗（901—903年）。名义起始901年（封岐王）。',
     'From Li Maozhen\'s creation as Prince of Qi (901). Nominal start 887 (military governor of Fengxiang; I1). ', '自李茂贞封岐王（901年）起。名义起始887年（凤翔节度使；I1）。',
     'He kept the Tang era name and the title Prince of Qi after 907; ends with his submission to Later Tang (924), when he was created Prince of Qin and died. ', '907年后仍用唐年号、岐王之号；以归附后唐（924年）、受封秦王旋卒为终。')
span(FS, 'From Wang Jian\'s capture of Chengdu and appointment as military governor of Xichuan (891). Nominal start 907 (emperor of Great Shu). ',
     '自王建攻克成都、任西川节度使（891年）起。名义起始907年（称大蜀皇帝）。',
     'From Wang Jian\'s proclamation as emperor of Great Shu (907). Nominal start 891 (Xichuan; I1). ', '自王建称大蜀皇帝（907年）起。名义起始891年（据西川；I1）。',
     'Ends with the Later Tang conquest (925), when Wang Zongyan surrendered at Chengdu. Britannica dates Former Shu 907–925. ', '以后唐灭蜀（925年）、王宗衍于成都出降为终。大英百科作907—925年。', src='enwiki;britannica', wo=False)
span(WU, 'From Yang Xingmi\'s recapture of Yangzhou and appointment as military governor of Huainan (892). Nominal start 902 (Prince of Wu; Britannica\'s date). ',
     '自杨行密收复扬州、任淮南节度使（892年）起。名义起始902年（封吴王；大英百科之年份）。',
     'From Yang Xingmi\'s creation as Prince of Wu (902; Britannica). Nominal start 892 (Huainan; I1). ', '自杨行密封吴王（902年；大英百科）起。名义起始892年（据淮南；I1）。',
     'Ends when Yang Pu yielded the throne to Xu Zhigao (Li Bian), who founded Southern Tang (937; R2 title rule, v1.10). ', '以杨溥禅位于徐知诰（李昪）、建南唐（937年；R2封号规则，v1.10）为终。', src='enwiki;britannica', wo=False)
span(WY, 'From Qian Liu\'s appointment as military governor of Zhenhai with his seat at Hangzhou (893; prefect of Hangzhou under Dong Chang from 887). Nominal start 907 (King of Wuyue). ',
     '自钱镠任镇海军节度使、治杭州（893年；887年起为董昌所属之杭州刺史）起。名义起始907年（封吴越王）。',
     'From Qian Liu\'s creation as King of Wuyue (907). Nominal start 893 (Zhenhai; I1). ', '自钱镠封吴越王（907年）起。名义起始893年（镇海军；I1）。',
     'Ends when Qian Chu surrendered his thirteen prefectures and one army to Song (978). Britannica dates Wuyue 907–978. ', '以钱俶纳土归宋（978年，十三州一军）为终。大英百科作907—978年。', src='enwiki;britannica', wo=False)
span(MIN, 'From Wang Chao\'s capture of Fuzhou and control of the Fujian circuit (893). Nominal start 909 (Wang Shenzhi created Prince of Min). ',
     '自王潮攻克福州、据福建（893年）起。名义起始909年（王审知封闽王）。',
     'From Wang Shenzhi\'s creation as Prince of Min (909). Nominal start 893 (Wang Chao\'s capture of Fuzhou; I1). ', '自王审知封闽王（909年）起。名义起始893年（王潮克福州；I1）。',
     'Wang Yanjun proclaimed the Min empire (933); civil war with Wang Yanzheng\'s Yin at Jianzhou (943–945). Ends with the Southern Tang conquest of Jianzhou (945); Fuzhou passed to Wuyue (947). ', '王延钧称帝（933年）；与建州王延政之殷国内战（943—945年）。以南唐克建州（945年）为终；福州归吴越（947年）。', src='enwiki;britannica', wo=False)
span(TAE, 'From Gung Ye\'s break with Yanggil and acclamation as general by his own army in the north-east (894–895; Samguk sagi via enwiki); capital at Songak from 898. Nominal start 901 (proclaimed king of Goryeo). ',
     '自弓裔脱离梁吉、于东北为其部众推为将军（894—895年；《三国史记》，据英文维基）起；898年都松岳。名义起始901年（称高丽王）。',
     'From Gung Ye\'s proclamation as king of Goryeo (901). Nominal start 895 (acclaimed general; I1). ', '自弓裔称高丽王（901年）起。名义起始895年（被推为将军；I1）。',
     'Renamed Majin (904) and T\'aebong (911) (R1 v1.7: renaming is not re-proclamation); ends when Wang Geon overthrew Gung Ye and founded Goryeo (918). ', '改国号摩震（904年）、泰封（911年）（R1 v1.7：改名不为重建）；以王建推翻弓裔、建高丽（918年）为终。', cert='probable' if A else '')
span(CHU, 'From Ma Yin\'s takeover of the Wu\'an army and Changsha after Liu Jianfeng\'s murder (896). Nominal start 907 (King of Chu); Britannica dates Chu from 927, when Later Tang recognised the kingdom. ',
     '自刘建锋遇害后马殷接掌武安军、据长沙（896年）起。名义起始907年（封楚王）；大英百科以927年后唐册封楚国为始。',
     'From Ma Yin\'s creation as King of Chu (907). Nominal start 896 (Wu\'an; I1); Britannica dates Chu 927–951. ', '自马殷封楚王（907年）起。名义起始896年（武安军；I1）；大英百科作927—951年。',
     'Ends with the Southern Tang conquest of Changsha (951); the Wuping Circuit of Liu Yan and Zhou Xingfeng held the rest of Hunan until 963 (a G4 candidate). ', '以南唐攻取长沙（951年）为终；刘言、周行逢之武平军据湖南其余之地至963年（G4候选）。', src='enwiki;britannica', wo=False)
span(YAN, 'From Liu Rengong\'s break with Li Keyong, who had installed him at Youzhou in 895 (897; I2 T3: a ruler installed by a patron counts only once he stands on his own). Nominal start 895. ',
     '自刘仁恭背叛李克用（897年）起；895年李克用立之于幽州（I2 T3：庇护者所立之君主自立后方计）。名义起始895年。',
     'From Liu Rengong\'s installation at Youzhou by Li Keyong (895). Nominal start 897 (break with Li Keyong; I2 T3). ', '自李克用立刘仁恭于幽州（895年）起。名义起始897年（背叛李克用；I2 T3）。',
     'Liu Shouguang deposed his father (907) and proclaimed the Great Yan empire (911); ends when Jin took Youzhou (913; he was captured in January 914). ', '刘守光囚父（907年），称大燕皇帝（911年）；以晋军攻克幽州（913年；914年1月刘守光被擒）为终。')
span(SH, 'From Liu Yin\'s takeover of the Qinghai army at Guangzhou as acting military governor (901). Nominal start 917 (Liu Yan proclaimed emperor). ',
     '自刘隐以留后接掌广州清海军（901年）起。名义起始917年（刘䶮称帝）。',
     'From Liu Yan\'s proclamation as emperor (917). Nominal start 901 (Liu Yin at Guangzhou; I1). ', '自刘䶮称帝（917年）起。名义起始901年（刘隐据广州；I1）。',
     'Ends with the Song conquest of Guangzhou (971). Britannica dates Southern Han 917–971. ', '以宋克广州（971年）为终。大英百科作917—971年。', src='enwiki;britannica', wo=False)
span(JN, 'From 912, when Gao Jichang stopped sending tribute to Later Liang, rebuilt Jiangling\'s walls and opened his own diplomacy with Former Shu and Wu (913), which Liang could not stop (enwiki "Gao Jixing"). Nominal start 924 (Prince of Nanping). ',
     '自912年高季昌停止向后梁纳贡、增筑江陵城，并自与前蜀、吴通使（913年），后梁无力制止（英文维基“高季兴”）起。名义起始924年（封南平王）。',
     'From Gao Jixing\'s creation as Prince of Nanping by Later Tang (924; Britannica\'s date). Nominal start 912 (stopped tribute to Liang; I1). ', '自高季兴受后唐封南平王（924年；大英百科之年份）起。名义起始912年（停止向梁纳贡；I1）。',
     'Ends with the Song annexation (963). ', '以宋吞并（963年）为终。', src='enwiki;britannica', cert='probable' if A else '', wo=False)
span(LS, 'From Meng Zhixiang\'s rising with Dong Zhang against Later Tang (930), which defeated the imperial army; he remained a titular vassal until he proclaimed himself emperor. Nominal start 934. ',
     '自孟知祥与董璋起兵抗后唐（930年）、击退官军起；此后名义称臣，至称帝。名义起始934年。',
     'From Meng Zhixiang\'s proclamation as emperor (16 March 934). Nominal start 930 (rising against Later Tang; I1). ', '自孟知祥称帝（934年3月16日）起。名义起始930年（起兵抗后唐；I1）。',
     'Ends with the Song conquest (965). Britannica dates Later Shu 934–965. ', '以宋灭蜀（965年）为终。大英百科作934—965年。', src='enwiki;britannica', wo=False)
span(QY, 'From 947, when Liu Congxiao held Quanzhou in de facto independence from Southern Tang (enwiki "Qingyuan Circuit"); he controlled all south Fujian by 949. Nominal start 949 (Southern Tang created the Qingyuan Circuit). ',
     '自947年留从效据泉州、事实上独立于南唐（英文维基“清源军”）起；949年尽有闽南。名义起始949年（南唐置清源军）。',
     'From the creation of the Qingyuan Circuit for Liu Congxiao (949). Nominal start 947 (de facto independence; I1). ', '自南唐为留从效置清源军（949年）起。名义起始947年（事实独立；I1）。',
     'Renamed Pinghai by Song (964); ends when Chen Hongjin surrendered Quanzhou and Zhangzhou to Song (978). ', '宋改名平海军（964年）；以陈洪进献泉、漳二州归宋（978年）为终。')
d.set_span(LB, 1, source='enwiki', note_en='From Gyeon Hwon\'s seizure of Mujinju (892), the start of the Later Three Kingdoms; he proclaimed himself king of Baekje at Wansanju in 900. Ends with the Battle of Illicheon (936), when Goryeo, joined by Gyeon Hwon himself, destroyed Singeom\'s army. ' + T_A[0] + WO[0],
           note_zh='自甄萱攻取武珍州（892年）起，为后三国之始；900年于完山州称百济王。以一利川之战（936年）高丽（甄萱亦从之）击灭神剑之军为终。' + T_A[1] + WO[1])
d.set_span(DCH, 1, source='enwiki;bryson2019', note_en='From the chief minister Zheng Maisi\'s massacre of the Nanzhao royal house (902) to Yang Ganzhen\'s killing of Zheng Longdan (928), who set up Zhao Shanzheng\'s Datianxing (928–929; excluded under I3, recorded in G4). ' + T_A[0],
           note_zh='自清平官郑买嗣屠灭南诏王族（902年）起，至杨干贞弑郑隆亶（928年）、立赵善政之大天兴（928—929年；依I3不收，G4记录）止。' + T_A[1])
d.set_span(DYN, 1, source='enwiki;bigenc', note_en='From Yang Ganzhen\'s deposition of Zhao Shanzheng and proclamation of Dayining (929) to Duan Siping\'s victory (936) and founding of Dali (937). ' + T_A[0],
           note_zh='自杨干贞废赵善政、建大义宁（929年）起，至段思平破之（936年）、建大理（937年）止。' + T_A[1])
d.set_span(ZHAO, 1, source='enwiki', note_en='From 910, when Later Liang tried to seize Chengde and Wang Rong, Prince of Zhao, broke with Liang and allied with Jin; the Wang house had ruled Chengde since 821. Whether the Hebei circuits count before 910 is tested in G3 (S86). Ends when Jin took Zhenzhou (922). ' + T_A[0] + WO[0],
           note_zh='自910年后梁谋取成德、赵王王镕与梁决裂而联晋起；王氏自821年据成德。河朔藩镇910年以前是否计入，于G3检验（S86）。以晋克镇州（922年）为终。' + T_A[1] + WO[1])
d.set_span(LL, 1, source='enwiki;britannica', note_en='From Emperor Ai\'s abdication to Zhu Wen (12 May 907) to the Later Tang capture of Kaifeng (923), when Zhu Youzhen killed himself. ' + T_A[0],
           note_zh='自哀帝禅位于朱温（907年5月12日）起，至后唐攻入开封、朱友贞自杀（923年）止。' + T_A[1])
d.set_span(LT, 1, source='enwiki;britannica', note_en='From Li Cunxu\'s proclamation of the Tang dynasty at Weizhou (May 923) to the fall of Luoyang to Shi Jingtang and the Liao (11 January 937), when Li Congke burned himself. Former Jin (P00368) was the same regime under Li Cunxu before 923; see the S97 report (open question). ' + T_A[0],
           note_zh='自李存勖于魏州称帝建唐（923年5月）起，至石敬瑭与辽军攻陷洛阳、李从珂自焚（937年1月11日）止。923年以前同一政权为前晋（P00368）；见S97报告（待议）。' + T_A[1])
LJ_HEAD = ({'a': ('From Shi Jingtang\'s proclamation at Taiyuan with Liao support (936). He ceded the Sixteen Prefectures and paid tribute as the "son emperor", but he was Later Tang\'s own governor and kept his government, army and diplomacy (I2 T3 passed, S97 D2 a). ',
                  '自石敬瑭借辽兵于太原称帝（936年）起。割让燕云十六州，称“儿皇帝”纳贡，然其本为后唐节度使，自有政府、军队与外交（通过I2 T3，S97 D2 a）。'),
            'b': ('From 942, when Shi Chonggui repudiated vassalage to the Liao. Nominal start 936: Shi Jingtang was invested by the Liao emperor and ruled as his client (I2 T3, S97 D2 b). ',
                  '自942年石重贵拒绝向辽称臣起。名义起始936年：石敬瑭受辽帝册立，为其附庸（I2 T3，S97 D2 b）。')}[SW['D2']])
d.set_span(LJ, 1, start=LJ0, source='enwiki;britannica', note_en=LJ_HEAD[0] + 'Ends with the Liao capture of Kaifeng (January 947). ' + T_A[0], note_zh=LJ_HEAD[1] + '以辽军攻入开封（947年1月）为终。' + T_A[1])
d.set_span(ST, 1, source='enwiki;britannica', note_en='From Yang Pu\'s abdication to Xu Zhigao (11 November 937), who named the state Qi and renamed it Tang (939). Ends with the Song capture of Jinling (975; Li Yu surrendered at the turn of 975/976; Britannica 937–975/976). ' + T_A[0],
           note_zh='自杨溥禅位于徐知诰（937年11月11日）起，初国号齐，939年改唐。以宋军攻克金陵（975年；李煜于975/976年之交出降；大英百科作937—975/976年）为终。' + T_A[1])
d.set_span(LH, 1, source='enwiki;britannica', note_en='From Liu Zhiyuan\'s proclamation at Taiyuan during the Liao occupation of Kaifeng (947) to Guo Wei\'s coup (951). ' + T_A[0],
           note_zh='自辽据开封之际刘知远于太原称帝（947年）起，至郭威兵变（951年）止。' + T_A[1])
d.set_span(LZ, 1, source='enwiki;britannica', note_en='From Guo Wei\'s proclamation (951) to the Chenqiao mutiny (960), when Zhao Kuangyin took the throne from Chai Zongxun. ' + T_A[0],
           note_zh='自郭威称帝（951年）起，至陈桥兵变（960年）赵匡胤受柴宗训禅位止。' + T_A[1])
d.set_span(NH, 1, source='enwiki;britannica', note_en='From Liu Min\'s proclamation at Taiyuan after Guo Wei\'s coup (951) to the Song conquest of Taiyuan (979). A Liao protégé ("nephew emperor") throughout, with its own government and army (I1). ' + T_A[0],
           note_zh='自郭威兵变后刘旻于太原称帝（951年）起，至宋克太原（979年）止。终始为辽所庇护（称“侄皇帝”），自有政府与军队（I1）。' + T_A[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source='enwiki')
rp(LB, [P(892, 936, 'Gyeon Hwon and Singeom', '甄萱与神剑', 'From Gyeon Hwon\'s seizure of Mujinju (892): wars with Silla and Goryeo, the sack of Gyeongju (927), the defeat at Gochang (930) and Singeom\'s coup (935).',
         '自甄萱攻取武珍州（892年）起：与新罗、高丽交战，攻破庆州（927年），古昌之败（930年），神剑政变（935年）。')])
rp(YAN, [P(S0[YAN], 913, 'Liu Rengong and Liu Shouguang', '刘仁恭与刘守光', 'From ' + ('Liu Rengong\'s break with Li Keyong (897)' if A else 'Li Keyong\'s installation of Liu Rengong (895)') + ': wars with Jin and Liang, Liu Shouguang\'s coup (907) and Great Yan empire (911).',
          '自' + ('刘仁恭背叛李克用（897年）' if A else '李克用立刘仁恭（895年）') + '起：与晋、梁交战，刘守光囚父（907年），称大燕皇帝（911年）。')])
rp(JIN, [P(S0[JIN], 908, 'Reign of Li Keyong', '李克用时期', 'From ' + ('Li Keyong\'s appointment to Hedong (883)' if A else 'Li Keyong\'s creation as Prince of Jin (896)') + ': the Shatuo army in Shanxi, wars with Zhu Wen, and refusal to recognise Later Liang (907).',
          '自' + ('李克用任河东节度使（883年）' if A else '李克用封晋王（896年）') + '起：沙陀军据山西，与朱温交战，不奉后梁（907年）。'),
         P(908, 923, 'Reign of Li Cunxu', '李存勖时期', 'From Li Cunxu\'s accession (908): victories at Luzhou (908) and Bozhou (911), the conquest of Yan (913) and Weibo (915), and the war along the Yellow River.',
          '自李存勖嗣位（908年）起：潞州（908年）、柏乡（911年）之捷，灭燕（913年），取魏博（915年），夹河之战。')])
if A:
    rp(TAE, [P(895, 905, 'Gung Ye at Myeongju and Songak', '弓裔据溟州、松岳', 'From Gung Ye\'s acclamation as general (895): conquests in central Korea, Wang Geon\'s submission (896), the capital at Songak (898) and the kingdom of Goryeo (901).',
              '自弓裔被推为将军（895年）起：征服朝鲜半岛中部，王建归附（896年），都松岳（898年），称高丽王（901年）。'),
             P(905, 918, 'Majin and T\'aebong at Cheorwon', '摩震、泰封都铁原', 'From the move of the capital to Cheorwon (905): Gung Ye\'s Maitreya kingship and purges, until Wang Geon\'s coup (918).',
              '自迁都铁原（905年）起：弓裔自称弥勒、屠戮臣下，至王建政变（918年）。')])
else:
    rp(TAE, [P(901, 918, 'Gung Ye\'s kingdom', '弓裔之国', 'From Gung Ye\'s proclamation as king (901): the move to Cheorwon (905), Gung Ye\'s Maitreya kingship and purges, until Wang Geon\'s coup (918).',
              '自弓裔称王（901年）起：迁都铁原（905年），弓裔自称弥勒、屠戮臣下，至王建政变（918年）。')])
if A:
    rp(QI, [P(887, 903, 'Li Maozhen and the Tang court', '李茂贞挟制唐廷', 'From Li Maozhen\'s appointment to Fengxiang (887): fifteen prefectures in the west, wars on the court (893, 895) and the seizure of Emperor Zhaozong (901), until the siege of Fengxiang (902–903).',
             '自李茂贞任凤翔节度使（887年）起：据西部十五州，两犯京师（893、895年），劫持昭宗（901年），至凤翔之围（902—903年）。'),
            P(903, 924, 'After the siege of Fengxiang', '凤翔之围以后', 'From the surrender of Emperor Zhaozong to Zhu Wen (903): a reduced Qi that kept the Tang era name until it submitted to Later Tang (924).',
             '自交出昭宗于朱温（903年）起：岐国疆土日蹙，沿用唐年号，至归附后唐（924年）。')])
else:
    rp(QI, [P(901, 924, 'Prince of Qi', '岐王李茂贞', 'From Li Maozhen\'s creation as Prince of Qi (901): the seizure of Emperor Zhaozong, the siege of Fengxiang (902–903) and a reduced state that kept the Tang era name until 924.',
             '自李茂贞封岐王（901年）起：劫持昭宗，凤翔之围（902—903年），此后疆土日蹙，沿用唐年号至924年。')])
rp(DCH, [P(902, 928, 'The Zheng house', '郑氏三世', 'From Zheng Maisi\'s usurpation (902): three Zheng rulers at Yangjumie, a defeat by Former Shu (914) and marriage missions to the Chinese courts.',
          '自郑买嗣篡位（902年）起：郑氏三主都羊苴咩，败于前蜀（914年），屡向中原求婚。')])
rp(WU, [P(S0[WU], 908, 'Yang Xingmi and Yang Wo', '杨行密与杨渥', 'From ' + ('Yang Xingmi\'s recapture of Yangzhou (892)' if A else 'Yang Xingmi\'s creation as Prince of Wu (902)') + ': the victory at Qingkou (897), the conquest of Jiangxi (906) and refusal to recognise Later Liang (907).',
         '自' + ('杨行密收复扬州（892年）' if A else '杨行密封吴王（902年）') + '起：清口之捷（897年），取江西（906年），不奉后梁（907年）。'),
        P(908, 927, 'Regency of Xu Wen', '徐温执政', 'From the murder of Yang Wo (908): Xu Wen ruled from Jinling through the Yang princes; Yang Longyan took the title King of Wu (919).',
         '自杨渥被弑（908年）起：徐温坐镇金陵，挟杨氏执政；杨隆演称吴国王（919年）。'),
        P(927, 937, 'Empire of Wu under Xu Zhigao', '吴帝国与徐知诰', 'From Xu Wen\'s death and Yang Pu\'s proclamation as emperor (927): Xu Zhigao governed and prepared the transfer of the throne (937).',
         '自徐温卒、杨溥称帝（927年）起：徐知诰执政，筹备受禅（937年）。')])
rp(LL, [P(907, 923, 'Zhu Wen and his sons', '朱温父子', 'From the abdication of Emperor Ai (907): Zhu Wen\'s empire on the central plain, the war with Jin, the loss of Weibo (915), until the Later Tang capture of Kaifeng (923).',
         '自哀帝禅位（907年）起：朱温据中原称帝，与晋交战，失魏博（915年），至后唐攻入开封（923年）。')])
if A:
    rp(FS, [P(891, 907, 'Wang Jian in Xichuan', '王建据西川', 'From Wang Jian\'s capture of Chengdu (891): the conquest of Dongchuan (897) and Shannan West (903), as Prince of Shu from 903.',
             '自王建攻克成都（891年）起：取东川（897年）、山南西道（903年），903年封蜀王。'),
            P(907, 925, 'Empire of Great Shu', '大蜀帝国', 'From Wang Jian\'s proclamation as emperor (907): a Sichuan empire of literati and Buddhist patronage, until the Later Tang conquest (925).',
             '自王建称帝（907年）起：蜀地帝国，文士荟萃、崇奉佛教，至后唐灭蜀（925年）。')])
else:
    rp(FS, [P(907, 925, 'Empire of Great Shu', '大蜀帝国', 'From Wang Jian\'s proclamation as emperor (907): a Sichuan empire of literati and Buddhist patronage, until the Later Tang conquest (925).',
             '自王建称帝（907年）起：蜀地帝国，文士荟萃、崇奉佛教，至后唐灭蜀（925年）。')])
rp(CHU, [P(S0[CHU], 930, 'Reign of Ma Yin', '马殷时期', 'From ' + ('Ma Yin\'s takeover at Changsha (896)' if A else 'Ma Yin\'s creation as King of Chu (907)') + ': the conquest of Hunan and north-east Guangxi, and the tea, silk and horse trade.',
          '自' + ('马殷据长沙（896年）' if A else '马殷封楚王（907年）') + '起：尽取湖南及桂东北，经营茶、丝、马匹贸易。'),
         P(930, 947, 'Ma Xisheng and Ma Xifan', '马希声与马希范', 'From Ma Yin\'s death (930): rule by his sons; Ma Xifan\'s court at Changsha and the Xizhou bronze pillar (940).',
          '自马殷卒（930年）起：其子相继执政；马希范营长沙宫室，立溪州铜柱（940年）。'),
         P(947, 951, 'War of the Ma brothers', '马氏兄弟之争', 'Short phase: from Ma Xiguang\'s accession (947) the brothers fought for the throne, which suspended normal government until the Southern Tang conquest (951); historiography names the period after the brothers\' strife.',
          '短阶段：自马希广嗣位（947年）起，诸兄弟争位，常政中断，至南唐灭楚（951年）；史称“众驹争槽”。')])
rp(WY, [P(S0[WY], 932, 'Reign of Qian Liu', '钱镠时期', 'From ' + ('Qian Liu\'s appointment to Zhenhai (893)' if A else 'Qian Liu\'s creation as King of Wuyue (907)') + ': the destruction of Dong Chang (896), the Qiantang seawall (910) and peace with Wu after 919.',
         '自' + ('钱镠任镇海军节度使（893年）' if A else '钱镠封吴越王（907年）') + '起：灭董昌（896年），筑钱塘捍海塘（910年），919年后与吴和好。'),
        P(932, 948, 'Qian Yuanguan and his sons', '钱元瓘父子', 'From Qian Liu\'s death (932): Qian Yuanguan, Qian Hongzuo and Qian Hongzong; the Fuzhou expedition (946–947).',
         '自钱镠卒（932年）起：钱元瓘、钱弘佐、钱弘倧相继；出兵福州（946—947年）。'),
        P(948, 978, 'Reign of Qian Chu', '钱俶时期', 'From Hu Jinsi\'s deposition of Qian Hongzong and Qian Chu\'s accession (948): Buddhist patronage and printing, alliance with Song, until the surrender of the kingdom (978).',
         '自胡进思废钱弘倧、钱俶嗣位（948年）起：崇佛刻经，附宋，至纳土归宋（978年）。')])
rp(MIN, [P(S0[MIN], 925, 'Wang Chao and Wang Shenzhi' if A else 'Reign of Wang Shenzhi', '王潮与王审知' if A else '王审知时期',
          'From ' + ('Wang Chao\'s capture of Fuzhou (893)' if A else 'Wang Shenzhi\'s creation as Prince of Min (909)') + ': frugal rule, the Gantang harbour and trade at Quanzhou and Fuzhou.',
          '自' + ('王潮攻克福州（893年）' if A else '王审知封闽王（909年）') + '起：节俭为政，开甘棠港，泉州、福州海外贸易兴盛。'),
         P(925, 945, 'Successors of Wang Shenzhi', '王审知诸子', 'From Wang Shenzhi\'s death (925): the Min empire (933), murders in the ruling house and the Yin civil war (943–945), until the Southern Tang conquest (945).',
          '自王审知卒（925年）起：称帝建大闽（933年），宗室相残，殷国内战（943—945年），至南唐灭闽（945年）。')])
rp(ZHAO, [P(910, 921, 'Reign of Wang Rong', '王镕时期', 'From Wang Rong\'s break with Later Liang (910): alliance with Jin and the victory at Bozhou (911).',
           '自王镕与后梁决裂（910年）起：联晋，柏乡之捷（911年）。'),
          P(921, 922, 'Zhang Wenli and Zhang Chujin', '张文礼父子', 'Short phase: a change of ruling house (Ph2 b) — Zhang Wenli\'s mutiny killed Wang Rong and his clan (921); Jin besieged Zhenzhou until it fell (922).',
           '短阶段：统治家族更替（Ph2 b）——张文礼兵变弑王镕、屠其族（921年）；晋军围镇州至城破（922年）。')])
if A:
    rp(SH, [P(901, 917, 'Liu Yin and Liu Yan as governors', '刘隐、刘䶮据岭南', 'From Liu Yin\'s takeover at Guangzhou (901): the conquest of Lingnan\'s warlords and of Ningyuan from Chu (911), as princes under Later Liang.',
             '自刘隐据广州（901年）起：削平岭南诸豪，取楚之宁远军（911年），受后梁封王。'),
            P(917, 942, 'Emperor Liu Yan', '刘䶮称帝', 'From Liu Yan\'s proclamation as emperor of Great Yue (917), renamed Han (918): maritime trade at Guangzhou and wars in Jinghai (930–931, 938).',
             '自刘䶮称大越皇帝（917年）、次年改汉起：广州海外贸易，用兵静海（930—931、938年）。'),
            P(942, 971, 'Liu Bin, Liu Sheng and Liu Chang', '刘玢、刘晟、刘鋹', 'From Liu Yan\'s death (942): fratricide, the gain of Guangxi from Chu (951) and eunuch government, until the Song conquest (971).',
             '自刘䶮卒（942年）起：兄弟相残，取楚之桂州诸地（951年），宦官专政，至宋灭南汉（971年）。')])
else:
    rp(SH, [P(917, 942, 'Emperor Liu Yan', '刘䶮称帝', 'From Liu Yan\'s proclamation as emperor of Great Yue (917), renamed Han (918): maritime trade at Guangzhou and wars in Jinghai (930–931, 938).',
             '自刘䶮称大越皇帝（917年）、次年改汉起：广州海外贸易，用兵静海（930—931、938年）。'),
            P(942, 971, 'Liu Bin, Liu Sheng and Liu Chang', '刘玢、刘晟、刘鋹', 'From Liu Yan\'s death (942): fratricide, the gain of Guangxi from Chu (951) and eunuch government, until the Song conquest (971).',
             '自刘䶮卒（942年）起：兄弟相残，取楚之桂州诸地（951年），宦官专政，至宋灭南汉（971年）。')])
rp(LT, [P(923, 937, 'Zhuangzong and Mingzong', '庄宗与明宗', 'From Li Cunxu\'s proclamation (923): the conquest of Later Liang (923) and Former Shu (925), Li Siyuan\'s reign (926–933) and the struggles of his heirs, until Shi Jingtang\'s revolt (936–937).',
         '自李存勖称帝（923年）起：灭后梁（923年）、前蜀（925年），明宗之治（926—933年），嗣君相争，至石敬瑭起兵（936—937年）。')])
rp(JN, [P(S0[JN], 963, 'The Gao house', '高氏割据', 'From ' + ('Gao Jichang\'s break with Later Liang (912)' if A else 'Gao Jixing\'s creation as Prince of Nanping (924)') + ': a small Yangtze state that lived by trade, tolls and shifting allegiances, until the Song annexation (963).',
         '自' + ('高季昌与后梁决裂（912年）' if A else '高季兴封南平王（924年）') + '起：长江小国，赖商贸、过境之利与周旋诸国而存，至宋吞并（963年）。')])
rp(DYN, [P(929, 937, 'Reign of Yang Ganzhen', '杨干贞时期', 'From Yang Ganzhen\'s proclamation of Dayining (929) to Duan Siping\'s rising (936–937).', '自杨干贞建大义宁（929年）起，至段思平起兵（936—937年）。')])
rp(LS, [P(S0[LS], 955, 'Meng Zhixiang and the early reign of Meng Chang', '孟知祥与孟昶前期', 'From ' + ('Meng Zhixiang\'s rising against Later Tang (930)' if A else 'Meng Zhixiang\'s proclamation as emperor (934)') + ': the conquest of Dongchuan (932), Meng Chang\'s long reign, the Huajian ji (940) and the Shu stone classics.',
         '自' + ('孟知祥起兵抗后唐（930年）' if A else '孟知祥称帝（934年）') + '起：取东川（932年），孟昶长期在位，《花间集》（940年），蜀石经。'),
        P(955, 965, 'From the loss of Qin and Feng', '失秦、凤以后', 'From the Later Zhou capture of four northern prefectures (955): a defensive Shu until the Song conquest (965).', '自后周夺取秦、凤等四州（955年）起：后蜀转取守势，至宋灭蜀（965年）。')])
rp(LJ, [P(LJ0, 947, 'Shi Jingtang and Shi Chonggui' if LJA else 'Reign of Shi Chonggui', '石敬瑭与石重贵' if LJA else '石重贵时期',
         ('From Shi Jingtang\'s proclamation with Liao support (936): the cession of the Sixteen Prefectures, Shi Chonggui\'s break with the Liao (942) and the Liao invasions (944–947).' if LJA else
          'From Shi Chonggui\'s repudiation of vassalage (942): the Liao invasions (944–947) until the fall of Kaifeng.'),
         ('自石敬瑭借辽兵称帝（936年）起：割燕云十六州，石重贵与辽绝（942年），辽军南侵（944—947年）。' if LJA else '自石重贵拒称臣于辽（942年）起：辽军南侵（944—947年），至开封陷落。'))])
rp(ST, [P(937, 958, 'Li Bian and Li Jing as emperors', '李昪、李璟称帝', 'From Yang Pu\'s abdication (937): the conquest of western Min (945) and Chu (951), until the loss of Huainan to Later Zhou (958).',
         '自杨溥禅位（937年）起：取闽西部（945年）、楚（951年），至江北之地尽失于后周（958年）。'),
        P(958, 975, 'Rulers of Jiangnan', '江南国主', 'From Li Jing\'s surrender of Huainan and of the imperial title (958): Li Jing and Li Yu as rulers under Later Zhou and Song, until the fall of Jinling (975).',
         '自李璟割江北、去帝号（958年）起：李璟、李煜以国主奉后周、宋，至金陵陷落（975年）。')])
rp(LH, [P(947, 951, 'Liu Zhiyuan and Liu Chengyou', '刘知远与刘承祐', 'From Liu Zhiyuan\'s proclamation (947): the recovery of Kaifeng, the three rebellions (948–949) and Liu Chengyou\'s purges, until Guo Wei\'s coup (951).',
         '自刘知远称帝（947年）起：收复开封，三镇之叛（948—949年），刘承祐诛戮大臣，至郭威兵变（951年）。')])
rp(QY, [P(S0[QY], 962, 'Reign of Liu Congxiao', '留从效时期', 'From ' + ('Liu Congxiao\'s de facto independence at Quanzhou (947)' if A else 'the creation of the Qingyuan Circuit (949)') + ': frugal rule and the growth of Quanzhou\'s overseas trade.',
         '自' + ('留从效据泉州自立（947年）' if A else '南唐置清源军（949年）') + '起：节俭为政，泉州海外贸易兴起。'),
        P(962, 978, 'Chen Hongjin', '陈洪进时期', 'From Chen Hongjin\'s coup after Liu Congxiao\'s death (962): rule under Song suzerainty (Pinghai Circuit from 964) until the surrender (978).',
         '自留从效卒、陈洪进政变（962年）起：奉宋为宗主（964年改平海军），至献地（978年）。')])
rp(LZ, [P(951, 960, 'Guo Wei and Chai Rong', '郭威与柴荣', 'From Guo Wei\'s proclamation (951): Shizong\'s reforms and campaigns — Gaoping (954), Qin and Feng (955), Huainan (956–958) and the north (959) — until the Chenqiao mutiny (960).',
         '自郭威称帝（951年）起：世宗改革与征伐——高平（954年）、秦凤（955年）、淮南（956—958年）、北伐（959年）——至陈桥兵变（960年）。')])
rp(NH, [P(951, 979, 'The Liu house at Taiyuan', '刘氏据太原', 'From Liu Min\'s proclamation (951): a Liao-protected state in Shanxi that repelled Later Zhou (954) and Song (968–969) until the Song conquest (979).',
         '自刘旻称帝（951年）起：依辽据山西，击退后周（954年）、宋（968—969年），至宋灭北汉（979年）。')])

# ------------------------------------------------------------------ 4. RULERS (enwiki ruler articles and the dynasty infoboxes, read through search extracts and,
#     for Gao Jixing, the article itself; Britannica for the state dates; Bryson 2019 via enwiki for Dachanghe; bigenc for Dayining)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.emperor', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki'):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
def ren(rid, src='enwiki', why='enwiki ruler list', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
KING, WANG, EMP, JDS, GUOZHU = 'title.king', 'title.king_wang', 'title.emperor', 'title.jiedushi', 'title.king_guozhu'
d.add_term('titles', id='title.jiangjun', en='General', zh='将军', gender='m', source='enwiki',
           note_en='Military title taken by a rebel leader acclaimed by his troops before he claimed a royal title', note_zh='起事首领为部众推戴、未称王前所用之军号')

# Later Baekje (Revised Romanisation, S92b rule)
ren('R006665', name_en='Gyeon Hwon', alt_name_en='Kyŏn Hwŏn', alt_name_zh='甄萱', why='Revised Romanisation (S92b); McCune–Reischauer as alternative')
R('R006665'); note('R006665', 'Seized Mujinju (892) and proclaimed himself king of Baekje at Wansanju (900); recognised by Wuyue and Later Tang; deposed by his son Singeom (March 935), fled to Goryeo and died in 936', '攻取武珍州（892年），于完山州称百济王（900年）；受吴越、后唐册封；935年3月为其子神剑所废，奔高丽，936年卒')
ren('R006666', name_en='Gyeon Singeom', alt_name_en='Kyŏn Sin\'gŏm', alt_name_zh='甄神剑', why='Revised Romanisation (S92b)')
R('R006666'); note('R006666', 'Killed his brother Geumgang and confined his father (935); surrendered after Illicheon (936)', '杀其弟金刚、囚其父（935年）；一利川之战后出降（936年）')
# T'aebong
ren('R006719', name_en='Gung Ye', alt_name_en='Kung Ye', alt_name_zh='弓裔', why='Revised Romanisation (S92b)')
R('R006719'); note('R006719', 'Proclaimed king of Goryeo (901); renamed the state Majin (904) and T\'aebong (911); claimed to be Maitreya; overthrown and killed (918)', '称高丽王（901年）；改国号摩震（904年）、泰封（911年）；自称弥勒；918年被推翻遇害')
if A:
    add(TAE, 'Gung Ye', '弓裔', 895, 901, title='title.jiangjun', cert='probable', alt_en='Kung Ye', alt_zh='弓裔',
        nen='Acclaimed general by his army after leaving the rebel Yanggil (894–895); took central Korea, received Wang Geon\'s submission (896) and defeated Yanggil (899)', nzh='脱离梁吉后为部众推为将军（894—895年）；取朝鲜半岛中部，王建归附（896年），破梁吉（899年）')
# Yan (Lulong)
R('R006672', start=S0[YAN], reason='S97 D1: ' + ('independent from his break with Li Keyong (897)' if A else 'installed by Li Keyong (895)'))
note('R006672', 'Installed at Youzhou by Li Keyong (895); turned against him and defeated him at Mukou (897); deposed and confined by his son (907); executed by Li Cunxu (914)', '895年李克用立于幽州；897年背之，败李克用于木瓜涧；907年为其子所囚；914年为李存勖所杀')
R('R006673', title_id=WANG, end=911, reason='Prince of Hejian, then of Yan (908), under Later Liang until his imperial proclamation (A.2: one row per title)')
note('R006673', 'Deposed his father (907) and killed his brother Liu Shouwen (909); created Prince of Hejian and Prince of Yan (908) by Later Liang', '囚父（907年），杀兄刘守文（909年）；后梁封河间王、燕王（908年）')
add(YAN, 'Liu Shouguang', '刘守光', 911, 913, title=EMP, nen='Emperor of Great Yan from 8 September 911; Jin took Youzhou (913) and captured him in January 914; executed 914', nzh='911年9月8日称大燕皇帝；913年晋克幽州，914年1月被擒，同年被杀')
# Former Jin
if A:
    add(JIN, 'Li Keyong', '李克用', 883, 896, title=JDS, nen='Military governor of Hedong after he retook Chang\'an from Huang Chao (883); defeated the imperial army (890)', nzh='逐黄巢、收复长安后任河东节度使（883年）；击败官军（890年）')
R('R006680'); note('R006680', 'Created Prince of Jin (1 January 896); refused to recognise Later Liang (907); died 24 February 908', '受封晋王（896年1月1日）；不奉后梁（907年）；908年2月24日卒')
R('R006681'); note('R006681', 'Prince of Jin from 23 February 908; proclaimed the Tang dynasty (13 May 923), the start of Later Tang', '908年2月23日嗣晋王；923年5月13日称帝建唐，为后唐之始')
# Qi
if A:
    add(QI, 'Li Maozhen', '李茂贞', 887, 901, title=JDS, nen='Military governor of Fengxiang (887); twice marched on Chang\'an (893, 895)', nzh='凤翔节度使（887年）；两度兵犯长安（893、895年）')
R('R006720'); note('R006720', 'Created Prince of Qi (901); held Emperor Zhaozong at Fengxiang until Zhu Wen\'s siege (901–903); kept the Tang era name after 907; submitted to Later Tang and was created Prince of Qin (924); died 17 May 924', '封岐王（901年）；挟昭宗于凤翔，至朱温围城（901—903年）；907年后沿用唐年号；924年归后唐，封秦王，同年5月17日卒')
# Dachanghe
R('R006721', source='enwiki;bryson2019'); ren('R006721', alt_name_en='Zheng Anguo', alt_name_zh='郑安国', why='later name (enwiki)')
note('R006721', 'Killed the infant Nanzhao king and the Meng clan (902); enwiki dates his reign 903–909', '弑南诏幼主，屠蒙氏（902年）；英文维基作903—909年在位', src='enwiki;bryson2019')
R('R006722', source='enwiki;bryson2019'); note('R006722', 'Attacked Former Shu and was defeated (914); enwiki dates his reign 910–926', '攻前蜀败绩（914年）；英文维基作910—926年在位', src='enwiki;bryson2019')
R('R006723', source='enwiki;bryson2019'); note('R006723', 'Killed by Yang Ganzhen (928, Tiancheng 3; enwiki gives 926–927)', '为杨干贞所弑（928年，天成三年；英文维基作926—927年）', src='enwiki;bryson2019')
# Wu
if A:
    add(WU, 'Yang Xingmi', '杨行密', 892, 902, title=JDS, nen='Military governor of Huainan after retaking Yangzhou (892); routed Zhu Wen\'s invasion at Qingkou (897)', nzh='收复扬州后任淮南节度使（892年）；清口大破朱温之军（897年）', src='enwiki;britannica')
R('R006724'); note('R006724', 'Created Prince of Wu by Tang (902); died 24 December 905', '902年唐封吴王；905年12月24日卒')
R('R006725'); note('R006725', 'Prince of Hongnong; refused to recognise Later Liang (907); murdered by Xu Wen and Zhang Hao (9 June 908)', '弘农王；不奉后梁（907年）；908年6月9日为徐温、张颢所弑')
R('R006726', end=920, reason='died 17 June 920 (enwiki Yang Longyan; the Wu infobox\'s 921 is the first year of Yang Pu\'s era)')
note('R006726', 'Prince of Hongnong (908), of Wu (910); took the title King of Wu and his own era name (919); a puppet of Xu Wen', '弘农王（908年）、吴王（910年）；919年称吴国王，建元武义；徐温之傀儡')
R('R006727', title_id=WANG, end=927, reason='King of Wu 920–927, emperor from 29 November 927 (A.2: one row per title)')
note('R006727', 'King of Wu from 7 July 920', '920年7月7日即吴王位')
add(WU, 'Yang Pu', '杨溥', 927, 937, title=EMP, alt_en='Emperor Rui of Wu', alt_zh='吴睿帝', nen='Emperor from 29 November 927; yielded the throne to Xu Zhigao (10 November 937)', nzh='927年11月29日称帝；937年11月10日禅位于徐知诰')
XROLE = 'effective_ruler' if DUALW else 'regent'
add(WU, 'Xu Wen', '徐温', 908, 927, title='title.regent_shezheng', role=XROLE, alt_en='Prince Zhongwu of Qi', alt_zh='齐忠武王',
    nen='Killed his co-regent Zhang Hao (908) and ruled Wu from Jinling through the Yang princes until his death (20 November 927)', nzh='杀同掌政之张颢（908年），坐镇金陵挟杨氏执政，至卒（927年11月20日）')
add(WU, 'Xu Zhigao', '徐知诰', 927, 937, title='title.regent_shezheng', role=XROLE, alt_en='Li Bian', alt_zh='李昪',
    nen='Junior regent at Guangling from 918; senior regent after Xu Wen\'s death (927); Prince of Qi (937) and founder of Southern Tang', nzh='918年起于广陵辅政；927年徐温卒后总揽朝政；937年封齐王，建南唐')
# Later Liang
R('R006728', source='enwiki;britannica'); note('R006728', 'Took the throne from Emperor Ai (1 June 907); murdered by his son Zhu Yougui (18 July 912)', '受哀帝禅位（907年6月1日）；912年7月18日为其子朱友珪所弑')
R('R006729'); note('R006729', 'Killed his father and reigned until the guards rose for Zhu Youzhen (March 913)', '弑父自立，913年3月禁军拥朱友贞而亡')
R('R006730'); note('R006730', 'Also Zhu Zhen; killed himself when Later Tang took Kaifeng (923)', '又名朱瑱；923年后唐攻入开封时自杀')
# Former Shu
if A:
    add(FS, 'Wang Jian', '王建', 891, 903, title=JDS, nen='Took Chengdu from Chen Jingxuan and was made military governor of Xichuan (891)', nzh='自陈敬瑄手中夺取成都，任西川节度使（891年）')
    add(FS, 'Wang Jian', '王建', 903, 907, title=WANG, nen='Created Prince of Shu (903)', nzh='受封蜀王（903年）')
R('R006731', source='enwiki;britannica'); note('R006731', 'Emperor of Great Shu from 3 November 907; died 11 July 918', '907年11月3日称大蜀皇帝；918年7月11日卒')
ren('R006732', name_en='Wang Zongyan', name_zh='王宗衍', alt_name_en='Wang Yan', alt_name_zh='王衍', why='enwiki article title')
R('R006732'); note('R006732', 'Surrendered to the Later Tang army at Chengdu (925); killed on the way to Luoyang (926)', '925年于成都降后唐；926年赴洛阳途中被杀')
# Chu
if A:
    add(CHU, 'Ma Yin', '马殷', 896, 907, title=JDS, nen='Took over the Wu\'an army after Liu Jianfeng\'s murder (896) and was made military governor', nzh='刘建锋遇害后接掌武安军（896年），任节度使')
R('R006733'); note('R006733', 'King of Chu under Later Liang (907); Later Tang recognised the kingdom of Chu (927); died 2 December 930', '907年后梁封楚王；927年后唐册为楚国王；930年12月2日卒')
R('R006734', title_id=JDS, reason='he kept the title of military governor and did not take the royal title (enwiki Ma Xisheng)')
note('R006734', 'Did not take the royal title; killed his father\'s minister Gao Yu; died 932', '未称王；杀其父之谋臣高郁；932年卒')
R('R006735', title_id=JDS, end=934, reason='military governor from 14 September 932, Prince of Chu from 7 February 934 (A.2)')
add(CHU, 'Ma Xifan', '马希范', 934, 947, title=WANG, nen='Prince of Chu from 7 February 934; built the Tianceng palace; set up the Xizhou bronze pillar (940); died 30 May 947', nzh='934年2月7日封楚王；营天策府；立溪州铜柱（940年）；947年5月30日卒')
R('R006736'); note('R006736', 'Killed when his brother Ma Xi\'e took Changsha (950)', '其兄马希萼攻入长沙时被杀（950年）')
ren('R006737', name_en='Ma Xi\'e', why='enwiki spelling')
R('R006737'); note('R006737', 'Deposed by his officers (22 October 951)', '951年10月22日为部将所废')
R('R006738', title_id=JDS, reason='acting military governor (enwiki Ma Xichong)'); note('R006738', 'Acting military governor; surrendered to Southern Tang (16 November 951)', '权知武安军；951年11月16日降南唐')
# Wuyue
if A:
    add(WY, 'Qian Liu', '钱镠', 893, 902, title=JDS, nen='Military governor of Zhenhai from 893, seated at Hangzhou; destroyed Dong Chang (896)', nzh='893年起任镇海军节度使，治杭州；灭董昌（896年）')
R('R006739', start=902 if A else 907, reason='Prince of Yue (902), Prince of Wu (904), King of Wuyue (907): one 王 title row (A.2)' if A else 'King of Wuyue (907)')
note('R006739', 'Prince of Yue (902) and of Wu (904); King of Wuyue (907); built the Qiantang seawall (910); died 6 May 932', '越王（902年）、吴王（904年）；吴越王（907年）；筑钱塘捍海塘（910年）；932年5月6日卒')
R('R006740'); R('R006741'); R('R006742'); note('R006742', 'Deposed by the general Hu Jinsi (948)', '948年为大将胡进思所废')
R('R006743'); note('R006743', 'Allied with Song against Southern Tang; surrendered the kingdom to Song (978)', '助宋攻南唐；978年纳土归宋')
# Min
if A:
    add(MIN, 'Wang Chao', '王潮', 893, 898, title=JDS, nen='Took Fuzhou (893); governor of Fujian, then military governor of Weiwu (896/897); died 2 January 898', nzh='攻克福州（893年）；福建观察使，后为威武军节度使（896/897年）；898年1月2日卒')
    add(MIN, 'Wang Shenzhi', '王审知', 898, 909, title=JDS, nen='Military governor of Weiwu after his brother Wang Chao (898); Commandery Prince of Langya (904)', nzh='继其兄王潮为威武军节度使（898年）；封琅琊郡王（904年）')
R('R006750'); note('R006750', 'Prince of Min from 27 April 909; died 30 December 925', '909年4月27日封闽王；925年12月30日卒')
R('R006751'); note('R006751', 'Called himself King of Min (926); killed by his brothers (927)', '自称大闽国王（926年）；927年为其弟所杀')
ren('R006752', name_zh='王延钧', alt_name_en='Wang Lin', alt_name_zh='王鏻', why='enwiki name; legacy character fixed')
R('R006752', title_id=WANG, end=933, reason='prince until he proclaimed the Min empire (933) (A.2)')
add(MIN, 'Wang Yanjun', '王延钧', 933, 935, title=EMP, alt_en='Wang Lin', alt_zh='王鏻', nen='Emperor of Great Min from 933; killed by his son Wang Jipeng (935)', nzh='933年称大闽皇帝；935年为其子王继鹏所弑')
ren('R006753', name_en='Wang Jipeng', name_zh='王继鹏', alt_name_en='Wang Chang', alt_name_zh='王昶', why='enwiki article title')
R('R006753'); note('R006753', 'Killed in the mutiny that raised his uncle Wang Yanxi (939)', '939年兵变中被杀，其叔王延羲继立')
ren('R006754', name_en='Wang Yanxi', name_zh='王延羲', alt_name_en='Wang Xi', alt_name_zh='王曦', why='enwiki article title')
R('R006754'); note('R006754', 'Killed by Zhu Wenjin and Lian Chongyu (944)', '944年为朱文进、连重遇所弑')
R('R006755', role='rival_claimant', end=944, reason='emperor of Yin at Jianzhou against Wang Yanxi (943–944), then ruler of Min (944–945)')
note('R006755', 'Proclaimed the empire of Yin at Jianzhou (943)', '于建州称殷帝（943年）')
add(MIN, 'Wang Yanzheng', '王延政', 944, 945, title=EMP, nen='After Wang Yanxi\'s murder he restored the name Min and was acknowledged at Fuzhou (945); surrendered to Southern Tang at Jianzhou (October 945)', nzh='王延羲被弑后复国号闽，福州归之（945年）；945年10月于建州降南唐')
add(MIN, 'Zhu Wenjin', '朱文进', 944, 945, title=EMP, role='rival_claimant', nen='Usurper at Fuzhou after killing Wang Yanxi; later styled acting military governor under Later Jin; killed by Fuzhou officers (945)', nzh='弑王延羲后据福州自立，后受后晋为威武军留后；945年为福州将吏所杀')
# Zhao (Chengde)
R('R006770', title_id=WANG, reason='Prince of Zhao (Later Liang title, 907/910); enwiki reign 910–921')
note('R006770', 'Ruled Chengde from 883; Prince of Zhao; broke with Later Liang and allied with Jin (910); killed in Zhang Wenli\'s mutiny (921)', '883年起据成德；封赵王；910年与后梁绝而联晋；921年死于张文礼兵变')
R('R006771'); note('R006771', 'Wang Rong\'s adopted son (as Wang Deming); took over after the mutiny (921) and died of shock when Jin attacked', '王镕养子（名王德明）；921年兵变后自立，晋军来攻时惊死')
R('R006772'); note('R006772', 'Held Zhenzhou with his brothers until it fell (922); executed', '与诸弟守镇州至城破（922年）；被杀')
d.delete_ruler('R006773', reason='Zhang Chuqiu was Zhang Chujin\'s brother and co-commander, not a ruler; the legacy row also repeated Zhang Chujin\'s Chinese name (enwiki Zhang Chujin)', source='enwiki')
# Southern Han
if A:
    add(SH, 'Liu Yin', '刘隐', 901, 911, title=JDS, nen='Acting military governor of Qinghai (901), full 904/905; Prince of Dapeng, Nanping and Nanhai under Later Liang; died 4 April 911', nzh='清海军留后（901年），904/905年真除；后梁封大彭王、南平王、南海王；911年4月4日卒')
    add(SH, 'Liu Yan', '刘䶮', 911, 917, title=WANG, alt_en='Liu Zhi', alt_zh='刘陟', nen='Military governor of Qinghai and Prince of Nanhai', nzh='清海军节度使、南海王')
R('R006827', source='enwiki;britannica'); note('R006827', 'Emperor of Great Yue from 5 September 917 (Han from 918); died 10 June 942', '917年9月5日称大越皇帝（918年改汉）；942年6月10日卒')
R('R006828'); note('R006828', 'Killed by his brother Liu Sheng (943)', '943年为其弟刘晟所杀')
R('R006829'); note('R006829', 'Killed his brothers; took Guangxi from Chu (951)', '诛诸弟；取楚之桂州诸地（951年）')
ren('R006830', name_zh='刘鋹', why='legacy character fixed (enwiki Liu Chang)')
R('R006830'); note('R006830', 'Government by eunuchs; surrendered to Song (971)', '宦官专政；971年降宋')
# Later Tang
ren('R006903', name_zh='李存勖', why='the same character as his Former Jin row')
R('R006903', source='enwiki;britannica'); note('R006903', 'Proclaimed the Tang dynasty at Weizhou (13 May 923); took Kaifeng (923) and Chengdu (925); killed in the Xingjiao Gate mutiny (15 May 926)', '923年5月13日于魏州称帝；取开封（923年）、成都（925年）；926年5月15日死于兴教门之变')
ren('R006904', name_en='Li Siyuan', name_zh='李嗣源', alt_name_en='Li Dan', alt_name_zh='李亶', why='enwiki article title (Li Dan was his later name)')
R('R006904'); note('R006904', 'Li Keyong\'s adopted son, raised by the mutiny of 926; Mingzong\'s reforms; died 933', '李克用养子，926年兵变拥立；明宗之治；933年卒')
R('R006905'); note('R006905', 'Overthrown by Li Congke (934)', '934年为李从珂所废')
R('R006906'); note('R006906', 'Burned himself when Shi Jingtang and the Liao took Luoyang (11 January 937)', '石敬瑭与辽军攻入洛阳时自焚（937年1月11日）')
# Jingnan
if A:
    add(JN, 'Gao Jixing', '高季兴', 912, 924, title=JDS, alt_en='Gao Jichang', alt_zh='高季昌', nen='Later Liang\'s military governor of Jingnan from 906/907; stopped sending tribute (912) and opened his own diplomacy (913); Prince of Bohai (913)', nzh='906/907年起为后梁荆南节度使；912年停止纳贡，913年自与诸国通使；封渤海王（913年）')
R('R006907', start=924, reason='Prince of Nanping from 14 April 924 (enwiki)'); ren('R006907', alt_name_en='Gao Jichang', alt_name_zh='高季昌', why='name until 923')
note('R006907', 'Prince of Nanping (924) and of Qin (926); rebelled against Later Tang and submitted to Wu (928); died 28 January 929', '封南平王（924年）、秦王（926年）；928年叛后唐、附吴；929年1月28日卒')
R('R006908', start=929, reason='succeeded on his father\'s death (January 929; enwiki 929–948)')
note('R006908', 'Military governor; Prince of Bohai (932) and of Nanping (934); died 1 December 948', '节度使；封渤海王（932年）、南平王（934年）；948年12月1日卒')
R('R006909'); R('R006910'); R('R006911'); note('R006911', 'Surrendered Jingnan to Song (963)', '963年以荆南降宋')
# Dayining
R('R006941', end=937, source='enwiki;bigenc', reason='ruler of Dayining until Duan Siping\'s victory (bigenc; enwiki Duan Siping)')
note('R006941', 'Killed Zheng Longdan (928), deposed Zhao Shanzheng and proclaimed Dayining (929); overthrown by Duan Siping (936–937)', '弑郑隆亶（928年），废赵善政，建大义宁（929年）；为段思平所灭（936—937年）', src='enwiki;bigenc')
d.delete_ruler('R006942', reason='the legacy row "Yang Zhao 930–937" is not confirmed: bigenc and enwiki (Duan Siping) name Yang Ganzhen as the ruler whom Duan Siping overthrew', source='enwiki;bigenc')
# Later Shu
if A:
    add(LS, 'Meng Zhixiang', '孟知祥', 930, 933, title=JDS, nen='Later Tang\'s military governor of Xichuan from 925/926; rose with Dong Zhang (930), took Dongchuan (932)', nzh='925/926年起为后唐西川节度使；与董璋起兵（930年），取东川（932年）')
    add(LS, 'Meng Zhixiang', '孟知祥', 933, 934, title=WANG, nen='Created Prince of Shu by Later Tang (933)', nzh='后唐封蜀王（933年）')
R('R007010', source='enwiki;britannica'); note('R007010', 'Emperor from 16 March 934; died 7 September 934', '934年3月16日称帝；同年9月7日卒')
R('R007011'); ren('R007011', alt_name_en='Meng Renzan', alt_name_zh='孟仁赞', why='birth name')
note('R007011', 'Reigned 10 September 934 – 23 February 965; surrendered to Song', '934年9月10日至965年2月23日在位；降宋')
# Later Jin
if LJA:
    R('R007041', source='enwiki;britannica'); note('R007041', 'Proclaimed with Liao support (936); ceded the Sixteen Prefectures and called himself "son emperor"; died 942', '936年借辽兵称帝；割燕云十六州，称“儿皇帝”；942年卒')
else:
    d.delete_ruler('R007041', reason='S97 D2 b: Later Jin counts from 942; Shi Jingtang ruled as a client invested by the Liao (I2 T3); named in the span note', source='enwiki;britannica')
R('R007042'); note('R007042', 'Repudiated vassalage to the Liao (942); captured when the Liao took Kaifeng (947)', '942年拒绝称臣于辽；947年辽陷开封被俘')
# Southern Tang
R('R007075', source='enwiki;britannica'); ren('R007075', alt_name_en='Xu Zhigao', alt_name_zh='徐知诰', why='name until 939')
note('R007075', 'Took the throne from Yang Pu (11 November 937); took the surname Li and renamed the state Tang (939); died 943', '937年11月11日受杨溥禅位；939年复姓李，改国号唐；943年卒')
R('R007076'); note('R007076', 'Conquered western Min (945) and Chu (951); lost Huainan to Later Zhou (958)', '取闽西部（945年）、楚（951年）；958年江北尽失于后周')
R('R007077'); note('R007077', 'Gave up the imperial title and used the Later Zhou calendar (958); moved to Nanchang and died (961)', '去帝号，奉后周正朔（958年）；迁南昌，961年卒')
R('R007078'); note('R007078', 'The ci poet; surrendered when Song took Jinling (975)', '词人；975年宋克金陵出降')
# Later Han
R('R007130'); ren('R007130', alt_name_en='Liu Gao', alt_name_zh='刘暠', why='later name')
note('R007130', 'Proclaimed at Taiyuan (947) and entered Kaifeng after the Liao withdrawal; died 948', '947年于太原称帝，辽退后入开封；948年卒')
R('R007131'); note('R007131', 'Killed the regent ministers (950) and was killed in Guo Wei\'s rising (951)', '诛杀辅政大臣（950年），郭威起兵时被杀（951年）')
# Qingyuan
R('R007151', start=S0[QY], reason='S97 D1: ' + ('de facto independent from 947 (enwiki Qingyuan Circuit)' if A else 'Qingyuan Circuit created 949'))
note('R007151', 'Prince of Jinjiang; held Quanzhou from 946; nominal vassal of Southern Tang and later Song; died 962', '晋江王；946年起据泉州；名义上臣属南唐，后奉宋；962年卒')
R('R007152'); note('R007152', 'Acting military governor; seized by Chen Hongjin (962)', '留后；962年为陈洪进所执')
R('R007153'); note('R007153', 'Set up by Chen Hongjin and deposed by him (963)', '陈洪进所立，963年为其所废')
add(QY, 'Chen Hongjin', '陈洪进', 962, 963, title='title.dajiangjun', role='effective_ruler', nen='Army commander who held power behind Zhang Hansi until he deposed him (963)', nzh='以统军使立张汉思而执实权，963年废之')
R('R007154'); note('R007154', 'Military governor of Pinghai from 964; surrendered to Song (978)', '964年起为平海军节度使；978年献地归宋')
# Later Zhou
R('R007175', source='enwiki;britannica'); note('R007175', 'Proclaimed after his rising against Liu Chengyou (951); died 954', '起兵推翻刘承祐后称帝（951年）；954年卒')
R('R007176'); ren('R007176', alt_name_en='Guo Rong', alt_name_zh='郭荣', why='name as Guo Wei\'s adopted son')
note('R007176', 'Shizong: Gaoping (954), the Buddhist suppression (955), the conquest of Huainan (956–958); died 959', '世宗：高平之战（954年），限佛（955年），取淮南（956—958年）；959年卒')
R('R007177'); note('R007177', 'Yielded the throne to Zhao Kuangyin (960)', '960年禅位于赵匡胤')
# Northern Han
R('R007178'); ren('R007178', alt_name_en='Liu Chong', alt_name_zh='刘崇', why='earlier name')
note('R007178', 'Liu Zhiyuan\'s brother; "nephew emperor" to the Liao; defeated at Gaoping (954)', '刘知远之弟；称辽之“侄皇帝”；败于高平（954年）')
R('R007179'); ren('R007179', alt_name_en='Liu Chengjun', alt_name_zh='刘承钧', why='earlier name')
ren('R007180', name_en='Liu Ji\'en', why='enwiki spelling'); R('R007180'); note('R007180', 'Murdered after two months (968)', '在位两月被弑（968年）')
R('R007181'); note('R007181', 'Surrendered when Song took Taiyuan (979)', '宋克太原时出降（979年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, ethnic groups, ideology; codes
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in [
        ('place.mujinju', 'Mujinju', '武珍州', 'Gwangju', '光州', 'zh:光州广域市 || ~Gwangju', 'Silla provincial seat seized by Gyeon Hwon (892); his base until 900', '甄萱所取之新罗州治（892年）；900年以前为其根据地', 'KOR'),
        ('place.weizhou', 'Weizhou', '魏州', 'Daming', '大名', 'zh:大名县 || ~Daming County', 'Capital of the Weibo Circuit (Xingtang prefecture); Li Cunxu\'s base from 915 and the place of his proclamation (923)', '魏博镇治所（兴唐府）；915年起为李存勖驻地，923年于此称帝'),
        ('place.jianzhou', 'Jianzhou', '建州', 'Jian\'ou', '建瓯', 'zh:建瓯市 || ~Jian\'ou', 'Wang Yanzheng\'s seat (943–945)', '王延政之治所（943—945年）'),
        ('place.hongzhou', 'Hongzhou', '洪州', 'Nanchang', '南昌', 'zh:南昌市 || ~Nanchang', 'Southern Tang\'s Southern Capital (Nandu), where Li Jing moved in 961', '南唐南都，李璟961年迁此')]:
    term(*args[:6], nen=args[6], nzh=args[7], country=args[8] if len(args) > 8 else 'CHN')
for pid_, req in [('place.guangling', 'zh:扬州市 || ~Yangzhou'), ('place.jinling', 'zh:南京市 || ~Nanjing'), ('place.hangzhou', 'zh:杭州市 || ~Hangzhou'),
                  ('place.fuzhou', 'zh:福州市 || ~Fuzhou'), ('place.changsha', 'zh:长沙市 || ~Changsha'), ('place.kaifeng', 'zh:开封市 || ~Kaifeng'),
                  ('place.fengxiang', 'zh:凤翔区 || ~Fengxiang District'), ('place.zhenzhou', 'zh:正定县 || ~Zhengding County'), ('place.quanzhou', 'zh:泉州市 || ~Quanzhou'),
                  ('place.wansanju', 'zh:全州市 || ~Jeonju'), ('place.cheorwon', 'zh:铁原郡 || ~Cheorwon County'), ('place.gaegyeong', 'zh:开京 || ~Kaesong')]:
    if not next((t for t in d.t['vocab/places'] if t['id'] == pid_), {}).get('wikidata'):
        d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def span_of(pid):
    s = sorted(d.spans(pid), key=lambda x: int(x['start']))
    return int(s[0]['start']), int(s[-1]['end'])
# every legacy row (undated, unsourced) is replaced by dated, sourced rows
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and not r['start']:
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source='enwiki')
LIT = ('Written administration in Literary Chinese', '以文言文书面行政')
MC = ('Spoken court language (Late Middle Chinese)', '朝廷口语（晚期中古汉语）')
RITES = ('The state rites of a Chinese-style court', '汉式朝廷之国家祭祀')
CONF = ('Examinations on the Confucian classics and Confucian court ritual', '以儒家经典取士，行儒家朝仪')
ABS = ('A monarch (or a hereditary governor acting as one) ruling through a Chinese-style administration and his own army', '君主（或行君主之实之世袭节度使）以汉式行政与自有军队统治')
BUD = {WY: ('State patronage: Qian Chu\'s 84,000 printed dharani stupas and the Yongming Yanshou school', '国家崇奉：钱俶刊印八万四千宝箧印经塔，永明延寿一系'),
       ST: ('Court patronage under Li Jing and Li Yu; monasteries supported from the treasury', '李璟、李煜崇佛，国库供养寺院'),
       MIN: ('Wang Shenzhi\'s temple building; Wang Yanjun ordained some 20,000 monks (930)', '王审知广建寺院；王延钧度僧约二万（930年）'),
       SH: ('Liu Yan and his heirs patronised the Yunmen school', '刘䶮及其子孙崇奉云门宗')}
for pid in CHINESE:
    s, e = span_of(pid)
    att(pid, 'ethnic_group', 'eth.shatuo_turk' if pid in SHATUO else 'eth.han', 'ruling', s, e, 'true',
        'The ruling house, of Shatuo Turkic origin' if pid in SHATUO else 'The ruling house', '统治家族，出自沙陀突厥' if pid in SHATUO else '统治家族')
    att(pid, 'language', 'lang.literary_chinese', 'official', s, e, 'true', *LIT)
    att(pid, 'language', 'lang.middle_chinese', 'official', s, e, 'false', *MC)
    att(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, 'false' if pid in BUD else 'true', *RITES)
    if pid in BUD:
        att(pid, 'religion', 'rel.mahayana_buddhism', 'official', s, e, 'true', *BUD[pid], cert='probable')
    att(pid, 'ideology', 'ideo.confucianism', 'official', s, e, 'true', *CONF, cert='probable')
    if pid == WU and DUALW:
        gov(pid, 'gov.mon.absolute', s, 908, 'true', *ABS)
        gov(pid, 'gov.mon.dual', 908, e, 'false', 'Xu Wen and then Xu Zhigao, with their own army at Jinling, ruled beside the Yang princes (dual rule)', '徐温、徐知诰拥兵金陵，挟杨氏执政（二元统治）', src='enwiki;britannica')
    else:
        gov(pid, 'gov.mon.absolute', s, e, 'true', *ABS)
for pid, en, zh in [(LB, 'The Gyeon house, Silla subjects of the south-west', '甄氏，新罗西南之民'), (TAE, 'Gung Ye, said to be a Silla prince, and his followers', '弓裔（相传为新罗王子）及其部众')]:
    s, e = span_of(pid)
    att(pid, 'ethnic_group', 'eth.samhan', 'ruling', s, e, 'true', en, zh)
    att(pid, 'language', 'lang.old_korean', 'official', s, e, 'true', 'The spoken language of the court', '朝廷口语')
    att(pid, 'language', 'lang.literary_chinese', 'official', s, e, 'false', 'Written administration and diplomacy', '书面行政与外交')
    att(pid, 'religion', 'rel.mahayana_buddhism', 'official', s, e, 'true', 'State Buddhism inherited from Silla' if pid == LB else 'State religion; Gung Ye claimed to be Maitreya',
        '承新罗之国家佛教' if pid == LB else '国教；弓裔自称弥勒', cert='probable')
    gov(pid, 'gov.mon.absolute', s, e, 'true', 'A king with Silla-style offices' if pid == LB else 'A king with his own council of offices (Gwangpyeongseong, 904)', '国王仿新罗设官' if pid == LB else '国王自设官署（广评省，904年）')
for pid, eth, en, zh in [(DCH, 'eth.han', 'The Zheng house, descendants of the Tang official Zheng Hui captured by Nanzhao', '郑氏，南诏所俘唐官郑回之后'),
                         (DYN, 'eth.bai', 'Yang Ganzhen, of the Bai (Baiman) aristocracy', '杨干贞，白蛮贵族')]:
    s, e = span_of(pid)
    att(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', en, zh, cert='probable')
    att(pid, 'language', 'lang.literary_chinese', 'official', s, e, 'true', 'Written administration (the Nanzhao tradition)', '书面行政（承南诏传统）')
    att(pid, 'religion', 'rel.mahayana_buddhism', 'official', s, e, 'true', 'Esoteric (Azhali) Buddhist kingship of the Erhai region (Bryson 2019)', '洱海地区之密宗（阿吒力）佛教王权（Bryson 2019）', cert='probable',
        src='enwiki;bryson2019')
    gov(pid, 'gov.mon.absolute', s, e, 'true', 'Kings (or emperors) with Nanzhao-style chief ministers', '君主沿南诏之制设清平官')
# capitals
s0 = S0
cap(LB, 'place.mujinju', 892, 900, nen='Gyeon Hwon\'s first base', nzh='甄萱初据之地'); cap(LB, 'place.wansanju', 900, 936, primary='true', nen='Proclaimed king here (900); modern Jeonju', nzh='于此称王（900年）；今全州')
if A:
    cap(TAE, 'place.itinerant', 895, 898, nen='Gung Ye\'s army moved through the north-east (Myeongju) and central Korea', nzh='弓裔军队转战东北（溟州）与半岛中部')
cap(TAE, 'place.gaegyeong', 898 if A else 901, 905, nen='Songak (Kaesong), Wang Geon\'s home town', nzh='松岳（开城），王建故里'); cap(TAE, 'place.cheorwon', 905, 918, primary='true')
cap(YAN, 'place.youzhou', S0[YAN], 913, primary='true')
cap(JIN, 'place.taiyuan', S0[JIN], 923, primary='true', nen='Jinyang, the Hedong seat', nzh='晋阳，河东治所'); cap(JIN, 'place.weizhou', 916, 923, role='secondary', nen='Li Cunxu\'s headquarters after the Weibo mutiny (915)', nzh='魏博兵变（915年）后李存勖驻地')
cap(QI, 'place.fengxiang', S0[QI], 924, primary='true')
cap(DCH, 'place.yangjumie', 902, 928, primary='true'); cap(DYN, 'place.yangjumie', 929, 937, primary='true')
cap(WU, 'place.guangling', S0[WU], 937, primary='true', nen='Yangzhou (Jiangdu)', nzh='扬州（江都）'); cap(WU, 'place.jinling', 917, 937, role='secondary', nen='Seat of the regents Xu Wen and Xu Zhigao', nzh='徐温、徐知诰坐镇之地')
cap(LL, 'place.kaifeng', 907, 909, primary='true', nen='Dongdu (Bianzhou)', nzh='东都（汴州）'); cap(LL, 'place.luoyang_luoyang', 909, 913, nen='Zhu Wen moved the court to Luoyang (909)', nzh='朱温迁洛阳（909年）')
cap(LL, 'place.kaifeng', 913, 923, nen='Zhu Youzhen reigned from Kaifeng', nzh='朱友贞居开封')
cap(FS, 'place.chengdu', S0[FS], 925, primary='true'); cap(CHU, 'place.changsha', S0[CHU], 951, primary='true'); cap(WY, 'place.hangzhou', S0[WY], 978, primary='true', nen='Xifu (Hangzhou)', nzh='西府（杭州）')
cap(MIN, 'place.fuzhou', S0[MIN], 945, primary='true', nen='Changle (Fuzhou)', nzh='长乐（福州）'); cap(MIN, 'place.jianzhou', 944, 945, nen='Wang Yanzheng ruled the reunited Min from Jianzhou', nzh='王延政于建州统治复合之闽')
cap(ZHAO, 'place.zhenzhou', 910, 922, primary='true'); cap(SH, 'place.panyu', S0[SH], 971, primary='true', nen='Xingwang (Guangzhou)', nzh='兴王府（广州）')
cap(LT, 'place.weizhou', 923, 923, nen='Proclaimed at Weizhou (Xingtang)', nzh='于魏州（兴唐府）称帝'); cap(LT, 'place.luoyang_luoyang', 923, 937, primary='true')
cap(JN, 'place.jiangling', S0[JN], 963, primary='true'); cap(LS, 'place.chengdu', S0[LS], 965, primary='true')
if LJA:
    cap(LJ, 'place.taiyuan', 936, 937); cap(LJ, 'place.luoyang_luoyang', 937, 938, nen='The Later Tang capital, held until the move to Kaifeng (938)', nzh='后唐旧都，至迁开封（938年）')
cap(LJ, 'place.kaifeng', 938 if LJA else 942, 947, primary='true', nen='Made the Eastern Capital (938)', nzh='938年定为东京')
cap(ST, 'place.jinling', 937, 961, primary='true'); cap(ST, 'place.hongzhou', 961, 961, nen='Li Jing moved to the Southern Capital and died there (961)', nzh='李璟迁南都，同年卒'); cap(ST, 'place.jinling', 961, 975, nen='Li Yu returned to Jinling', nzh='李煜还金陵')
cap(LH, 'place.taiyuan', 947, 947); cap(LH, 'place.kaifeng', 947, 951, primary='true'); cap(QY, 'place.quanzhou', S0[QY], 978, primary='true')
cap(LZ, 'place.kaifeng', 951, 960, primary='true'); cap(NH, 'place.taiyuan', 951, 979, primary='true')
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (notes/scripts/a4_coverage.py method). Southern Han's Jinghai (VNM) was held only 930–931 (< 10 years)
d.set_polity(TAE, present_day_codes='KOR;PRK', source='cliopatria;naturalearth')
for pid in ALL:
    if pid != TAE:
        d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
REL = []
if A:   # the late-Tang regimes acknowledged the Tang court until 907 (as the Guiyi Circuit, S96)
    for pid in (JIN, QI, FS, WU, WY, MIN, CHU, YAN, SH):
        REL.append((pid, TANG, S0[pid], 907, 'probable', 'A Tang circuit in name; the court confirmed its governors. '))
REL += [(WY, LL, 907, 923, 'probable', 'Qian Liu accepted Later Liang\'s investiture as King of Wuyue. '), (WY, LT, 923, 937, 'probable', 'Investiture by Later Tang. '),
        (WY, LJ, max(937, LJ0), 947, 'probable', 'Investiture by Later Jin. '), (WY, LH, 947, 951, 'probable', 'Investiture by Later Han. '), (WY, LZ, 951, 960, 'probable', 'Investiture by Later Zhou. '),
        (WY, NSONG, 960, 978, 'probable', 'Tribute to Song until the surrender (978). '),
        (MIN, LL, max(909, S0[MIN]), 923, 'probable', 'Wang Shenzhi accepted Later Liang\'s title Prince of Min (909). '), (MIN, LT, 923, 933, 'probable', 'Tribute to Later Tang until Wang Yanjun proclaimed the empire (933). '),
        (CHU, LL, 907, 923, 'probable', 'Ma Yin accepted Later Liang\'s title King of Chu. '), (CHU, LT, 923, 936, 'probable', 'Later Tang recognised the kingdom of Chu (927). '),
        (JN, LT, 924, 928, 'probable', 'Later Tang created Gao Jixing Prince of Nanping (924); he rebelled in 928. '),
        (ST, LZ, 958, 960, 'certain', 'Li Jing gave up the imperial title and used the Later Zhou calendar (958). '), (ST, NSONG, 960, 975, 'certain', 'Li Jing and Li Yu as rulers of Jiangnan under Song. '),
        (QY, ST, S0[QY], 960, 'probable', 'Nominal submission to Southern Tang, which created the Qingyuan Circuit (949). '), (QY, NSONG, 960, 978, 'probable', 'Nominal submission to Song (Pinghai Circuit from 964). '),
        (NH, LIAO, 951, 979, 'certain', 'Liu Min called himself "nephew emperor" to the Liao, whose armies defended Taiyuan. '),
        (YAN, LL, 907, 911, 'probable', 'Liu Shouguang accepted Later Liang\'s titles until he proclaimed his empire (911). ')]
if A:
    REL.append((LS, LT, 930, 934, 'probable', 'Meng Zhixiang remained a titular vassal of Later Tang after his rising (Prince of Shu, 933). '))
if LJA:
    REL.append((LJ, LIAO, 936, 942, 'certain', 'Shi Jingtang called himself "son emperor", ceded the Sixteen Prefectures and paid tribute; Shi Chonggui repudiated vassalage (942). '))
for frm, to, s, e, cert, nen in REL:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki;britannica' if to in (LIAO, NSONG) else 'enwiki', note_en=nen + NOM[0], note_zh=NOM[1])
d.add_relation(LS, LT, 'split_from', start=S0[LS], source='enwiki', note_en='Meng Zhixiang, Later Tang\'s governor of Xichuan, rose against the court (930) and proclaimed himself emperor (934)', note_zh='后唐西川节度使孟知祥起兵（930年），称帝（934年）')
d.add_relation(FS, LT, 'merged_into', start=925, source='enwiki;britannica', note_en='Conquered by Later Tang (925)', note_zh='为后唐所灭（925年）')
d.add_relation(QI, LT, 'merged_into', start=924, source='enwiki', note_en='Li Maozhen submitted to Later Tang (924)', note_zh='李茂贞归附后唐（924年）')
d.add_relation(YAN, JIN, 'merged_into', start=913, source='enwiki', note_en='Conquered by Jin (913)', note_zh='为晋所灭（913年）')
d.add_relation(ZHAO, JIN, 'merged_into', start=922, source='enwiki', note_en='Conquered by Jin (922)', note_zh='为晋所灭（922年）')
for frm, to, y, en, zh in [(MIN, ST, 945, 'Conquered by Southern Tang (945); Fuzhou went to Wuyue (947)', '为南唐所灭（945年）；福州归吴越（947年）'),
                           (CHU, ST, 951, 'Conquered by Southern Tang (951)', '为南唐所灭（951年）'),
                           (JN, NSONG, 963, 'Annexed by Song (963)', '为宋所并（963年）'), (LS, NSONG, 965, 'Conquered by Song (965)', '为宋所灭（965年）'),
                           (SH, NSONG, 971, 'Conquered by Song (971)', '为宋所灭（971年）'), (ST, NSONG, 975, 'Conquered by Song (975)', '为宋所灭（975年）'),
                           (WY, NSONG, 978, 'Surrendered to Song (978)', '纳土归宋（978年）'), (QY, NSONG, 978, 'Surrendered to Song (978)', '献地归宋（978年）'),
                           (NH, NSONG, 979, 'Conquered by Song (979)', '为宋所灭（979年）'), (LB, GOR, 936, 'Conquered by Goryeo (936)', '为高丽所灭（936年）')]:
    d.add_relation(frm, to, 'merged_into', start=y, source='enwiki;britannica' if to == NSONG else 'enwiki', note_en=en, note_zh=zh)
for r in d.t['relations']:
    if r['from_id'] in ALL and not r['note_en'] and r['type'] in ('succeeded_by', 'claims_succession_of'):
        r['source'] = r['source'] or 'enwiki'
        if r['from_id'] == JIN:
            r['note_en'], r['note_zh'] = 'Li Cunxu proclaimed the Tang dynasty (923)', '李存勖称帝建唐（923年）'
        elif r['from_id'] == LL:
            r['note_en'], r['note_zh'] = 'Later Tang conquered Later Liang (923)', '后唐灭后梁（923年）'
        elif r['from_id'] == LT:
            r['note_en'], r['note_zh'] = 'Shi Jingtang overthrew Later Tang with Liao help (936–937)', '石敬瑭借辽兵灭后唐（936—937年）'
        elif r['from_id'] == LJ:
            r['note_en'], r['note_zh'] = 'Liu Zhiyuan proclaimed Han after the Liao conquest of Later Jin (947)', '辽灭后晋后刘知远称汉（947年）'
        elif r['from_id'] == LH:
            r['note_en'], r['note_zh'] = 'Guo Wei\'s coup (951)', '郭威兵变（951年）'
        elif r['from_id'] == LZ:
            r['note_en'], r['note_zh'] = 'The Chenqiao mutiny (960)', '陈桥兵变（960年）'
        elif r['from_id'] == WU:
            r['note_en'], r['note_zh'] = 'Yang Pu yielded the throne to Xu Zhigao (937)', '杨溥禅位于徐知诰（937年）'
        elif r['from_id'] == DCH:
            r['note_en'], r['note_zh'] = 'After Zhao Shanzheng\'s Datianxing (928–929, excluded under I3)', '其间有赵善政之大天兴（928—929年，依I3不收）'
        elif r['from_id'] == DYN:
            r['note_en'], r['note_zh'] = 'Duan Siping overthrew Yang Ganzhen (936–937)', '段思平灭杨干贞（936—937年）'
        elif r['from_id'] == TAE:
            r['note_en'], r['note_zh'] = 'Wang Geon overthrew Gung Ye (918)', '王建推翻弓裔（918年）'
        elif r['from_id'] == NH:
            r['note_en'], r['note_zh'] = 'Liu Min, Liu Zhiyuan\'s brother, kept the Han name at Taiyuan', '刘知远之弟刘旻于太原沿用汉号'
        d._touch('relations'); d._note('set_relation', r['from_id'], f"{r['from_id']} {r['type']} {r['to_id']}: note added", 'enwiki')


# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(pid, spec):
    assert len(PH[pid]) == len(spec), (pid, len(PH[pid]), len(spec))
    for sid, x in zip(PH[pid], spec):
        M(sid, *x)
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
GD = ('gis', 'cliopatria', 'disputed')
E_ = ('estimate', 'enwiki', 'disputed')
HH = ('derived', 'songshi_hh', 'disputed')
HHN = ('households recorded at the surrender (Song shi, via secondary summaries) × 5 persons; registered figures, so the actual population was probably higher; consistent with the 3.09 M households of Song in 976 (He et al. 2016)',
       '纳土时所录户数（《宋史》，据二手转述）×每户5口；为在籍数，实际人口或更多；与宋976年309万户相合（何凡能等2016）')
NOPOLY = ('no Cliopatria polygon', 'Cliopatria无多边形')
POPE = ('Population estimate: no count survives', '人口估计：无户口留存')
rows(LB, [(25.0, 920, *G, 0.8, 920, *E_, f'{CL}: 892–935 snapshot (legacy 25). {POPE[0]} for Silla\'s south-west (legacy 0.8 M).', f'Cliopatria（gis）：892—935年快照（旧值2.5万）。{POPE[1]}，为新罗西南之地（旧值80万）。')])
rows(YAN, [(63.2, 911, *G, 1.5, 911, *E_, f'{CL}: 911–921 snapshot (drawn past the 913 end): Lulong and Yichang. {POPE[0]}; Lulong\'s nine prefectures (legacy 0.6 M).', f'Cliopatria（gis）：911—921年快照（绘至913年以后）：卢龙、义昌。{POPE[1]}；卢龙九州（旧值60万）。')])
rows(JIN, [(150, 900, *E_, 3.0, 900, *E_, f'Area estimate: the Hedong Circuit (Shanxi); {NOPOLY[0]} before 911. Population estimate (Hedong\'s Tang registers of 742 held about 3.7 M; legacy 3 M).', f'面积估计：河东道（山西）；911年以前{NOPOLY[1]}。人口估计（河东道742年户籍约370万；旧值300万）。'),
           (300, 921, *E_, 6.0, 921, *E_, f'Area estimate: Hedong with Lulong (913), Weibo (915) and Chengde (922); {CL} draws only 71.6 (911–921, labelled "Later Jin") and 135 (922–925). Population estimate.', f'面积估计：河东加卢龙（913年）、魏博（915年）、成德（922年）；Cliopatria仅绘7.16万（911—921年，误标“后晋”）与13.5万（922—925年）。人口估计。')])
TAEN = (f'{CL}: 911–921 snapshot (legacy 40); enwiki speaks of two-thirds of the peninsula at the height (915). {POPE[0]} (legacy 0.9 M).', f'Cliopatria（gis）：911—921年快照（旧值4万）；英文维基称其极盛（915年）据半岛三分之二。{POPE[1]}（旧值90万）。')
rows(TAE, ([(60, 901, *E_, 1.0, 901, *E_, 'Area estimate before the 911 snapshot (81.8). ' + POPE[0] + '.', '面积估计（早于911年快照8.18万）。' + POPE[1] + '。')] if A else []) +
          [(81.8, 915, *G, 1.5, 915, *E_, *TAEN)])
rows(QI, ([(200, 900, *E_, 2.0, 900, *E_, 'Area estimate: Fengxiang with Binning, Shannan West and Tianxiong (some fifteen prefectures). ' + POPE[0] + '.', '面积估计：凤翔加邠宁、山南西道、天雄（约十五州）。' + POPE[1] + '。'),
           (94.4, 915, *G, 0.8, 915, *E_, f'{CL}: 911–925 snapshot. {POPE[0]} (legacy 0.8 M).', f'Cliopatria（gis）：911—925年快照。{POPE[1]}（旧值80万）。')] if A else
          [(200, 902, *E_, 2.0, 902, *E_, f'Area estimate at the 902 extent (fifteen prefectures); {CL} 94.4 for 911–925. ' + POPE[0] + '.', f'面积估计，取902年疆域（约十五州）；Cliopatria 911—925年为9.44万。' + POPE[1] + '。')]))
rows(DCH, [(321.8, 905, *G, 2.0, 905, *E_, f'{CL}: the Nanzhao polygon of 866–910, drawn past the 902 end, is Dachanghe\'s extent (legacy 670). {POPE[0]} (legacy 2 M).', f'Cliopatria（gis）：866—910年南诏多边形（绘至902年以后）即大长和疆域（旧值67万）。{POPE[1]}（旧值200万）。')])
rows(DYN, [(360.6, 930, 'gis', 'cliopatria', 'disputed', 2.0, 930, *E_, f'{CL}: the Dali polygon of 947–969 as a proxy ({NOPOLY[0]} for Dayining; legacy 670). {POPE[0]}.', f'Cliopatria（gis）：以947—969年大理多边形为替代（大义宁{NOPOLY[1]}；旧值67万）。{POPE[1]}。')])
rows(WU, [(330, 906, *E_, 3.0, 906, *E_, f'Area estimate: Huainan with Jiangxi (906), before the 911 snapshot. {POPE[0]}.', f'面积估计：淮南加江西（906年），早于911年快照。{POPE[1]}。'),
          (374.4, 915, *G, 4.0, 915, *E_, f'{CL}: 911–946 snapshot ("Southern Wu"; legacy 350). Population estimate: Southern Tang had 655,065 households in 975 without Huainan (Song shi).', f'Cliopatria（gis）：911—946年快照（“南吴”；旧值35万）。人口估计：南唐975年无江北而有655,065户（《宋史》）。'),
          (374.4, 930, *G, 4.0, 930, *E_, f'{CL}: 911–946 snapshot. Population estimate (as above).', f'Cliopatria（gis）：911—946年快照。人口估计（同上）。')])
rows(LL, [(793.6, 915, *G, 12.0, 915, *E_, f'{CL}: 911–921 snapshot (legacy 900). Population estimate: about a third of China\'s 39 M c. 900 (enwiki, Population history of China); legacy 10 M.', f'Cliopatria（gis）：911—921年快照（旧值90万）。人口估计：约当900年前后全国3900万之三分之一（英文维基“中国人口史”）；旧值1000万。')])
FSN = (f'{CL}: 911–925 snapshot (legacy 500). Population estimate: Later Shu had 534,029 households in 965 (Song shi); legacy 3 M.', f'Cliopatria（gis）：911—925年快照（旧值50万）。人口估计：后蜀965年有534,029户（《宋史》）；旧值300万。')
rows(FS, ([(500, 903, *E_, 3.5, 903, *E_, 'Area estimate: Xichuan with Dongchuan (897) and Shannan West (903). Population estimate.', '面积估计：西川加东川（897年）、山南西道（903年）。人口估计。')] if A else []) +
         [(605.2, 915, *G, 4.0, 915, *E_, *FSN)])
CHN_ = (f'{CL}: 911–959 snapshots (legacy 350). Population estimate (legacy 2 M); Hunan had only 97,388 registered households in 963 (Song shi).', f'Cliopatria（gis）：911—959年快照（旧值35万）。人口估计（旧值200万）；湖南963年仅在籍97,388户（《宋史》）。')
rows(CHU, [(416.7, 920, *G, 2.0, 920, *E_, *CHN_), (416.6, 940, *G, 2.0, 940, *E_, *CHN_), (416.6, 949, *G, 1.5, 949, *E_, *CHN_)])
WYN = (f'{CL}: 911–979 snapshots (legacy 120); Fuzhou added in 947.', f'Cliopatria（gis）：911—979年快照（旧值12万）；947年加福州。')
rows(WY, [(124.2, 920, *G, 2.5, 920, *E_, WYN[0] + ' Population estimate (legacy 4 M).', WYN[1] + '人口估计（旧值400万）。'),
          (125.0, 947, *G, 2.5, 947, *E_, WYN[0] + ' Population estimate.', WYN[1] + '人口估计。'),
          (125.0, 960, *G, 2.75, 978, *HH, WYN[0] + ' Population: 550,680 ' + HHN[0] + '.', WYN[1] + '人口：550,680' + HHN[1] + '。')])
rows(MIN, [(121.9, 920, *G, 1.5, 920, *E_, f'{CL}: 911–946 snapshots (legacy 124). Population estimate (legacy 1 M).', f'Cliopatria（gis）：911—946年快照（旧值12.4万）。人口估计（旧值100万）。'),
           (121.9, 935, *G, 1.5, 935, *E_, f'{CL}: 911–946 snapshots. Population estimate.', f'Cliopatria（gis）：911—946年快照。人口估计。')])
ZN = ('Area estimate: the four prefectures of Chengde (Zhen, Ji, Shen, Zhao); ' + NOPOLY[0] + ' (legacy 80). Population estimate (legacy 4 M).', '面积估计：成德四州（镇、冀、深、赵）；' + NOPOLY[1] + '（旧值8万）。人口估计（旧值400万）。')
rows(ZHAO, [(30, 915, *E_, 1.0, 915, *E_, *ZN), (30, 921, *E_, 1.0, 921, *E_, *ZN)])
SHA = ('Area derived: ' + CL + ' 911–946 snapshot (322.7) less Jinghai (northern Vietnam, about 58), which Southern Han held only in 930–931 (legacy 400)', '面积推算：Cliopatria 911—946年快照（32.27万）减静海（越南北部，约5.8万），南汉仅于930—931年据之（旧值40万）')
rows(SH, ([(265, 911, 'derived', 'cliopatria', 'probable', 1.0, 911, *E_, SHA[0] + '. Population estimate.', SHA[1] + '。人口估计。')] if A else []) +
         [(265, 930, 'derived', 'cliopatria', 'probable', 1.0, 930, *E_, SHA[0] + '. Population estimate (legacy 3 M).', SHA[1] + '。人口估计（旧值300万）。'),
          (261.0, 960, *G, 0.85, 971, *HH, f'{CL}: 947–979 snapshots. Population: 170,263 {HHN[0]}.', f'Cliopatria（gis）：947—979年快照。人口：170,263{HHN[1]}。')])
rows(LT, [(1556.4, 930, *G, 15.0, 930, *E_, f'{CL}: 926–935 snapshot, with Former Shu\'s lands until Meng Zhixiang\'s rising (legacy 2,250). Population estimate (legacy 15 M).', f'Cliopatria（gis）：926—935年快照，含孟知祥起兵前之前蜀故地（旧值225万）。人口估计（旧值1500万）。')])
rows(JN, [(71.7, 930, *G, 0.71, 963, *HH, f'{CL}: 926–969 snapshots (legacy 50). Population: 142,300 {HHN[0]}.', f'Cliopatria（gis）：926—969年快照（旧值5万）。人口：142,300{HHN[1]}。')])
rows(LS, [(606.1, 940, *G, 3.5, 940, *E_, f'{CL}: 936–946 snapshot (legacy 450). Population estimate (legacy 4 M).', f'Cliopatria（gis）：936—946年快照（旧值45万）。人口估计（旧值400万）。'),
          (575, 960, *E_, 2.67, 965, *HH, f'Area estimate: {CL}\'s 605.7 (947–969) less Qin, Feng, Cheng and Jie, lost to Later Zhou in 955. Population: 534,029 {HHN[0]}.', f'面积估计：Cliopatria之60.57万（947—969年）减955年失于后周之秦、凤、成、阶四州。人口：534,029{HHN[1]}。')])
rows(LJ, [(790.3, 945 if not LJA else 940, *G, 11.0, 945 if not LJA else 940, *E_, f'{CL}: 936–946 snapshot, without the Sixteen Prefectures (legacy 1,150). Population estimate (legacy 11 M).', f'Cliopatria（gis）：936—946年快照，不含燕云十六州（旧值115万）。人口估计（旧值1100万）。')])
rows(ST, [(495.5, 950, 'gis', 'cliopatria', 'probable', 5.0, 950, *E_, f'{CL}: 947–959 snapshot, labelled "Southern Wu" in Cliopatria, with western Min (legacy 766). Population estimate.', f'Cliopatria（gis）：947—959年快照（Cliopatria标作“南吴”），含闽西部（旧值76.6万）。人口估计。'),
          (380, 965, *E_, 3.3, 975, *HH, f'Area estimate: the 495.5 less Huainan\'s fourteen prefectures (958); {CL}\'s 960–979 polygon (773.9) wrongly includes Hunan. Population: 655,065 {HHN[0]}.', f'面积估计：49.55万减江北十四州（958年）；Cliopatria 960—979年多边形（77.39万）误含湖南。人口：655,065{HHN[1]}。')])
rows(LH, [(790.3, 949, *G, 9.0, 949, *E_, f'{CL}: 947–959 snapshot (legacy 1,050). Population estimate after the Liao plunder (legacy 9 M).', f'Cliopatria（gis）：947—959年快照（旧值105万）。人口估计，经辽军掳掠之后（旧值900万）。')])
rows(QY, [(36, 955, 'estimate', 'enwiki', 'probable', 0.7, 955, *E_, 'Area: 36,000 km² (enwiki "Qingyuan Circuit"; ' + NOPOLY[0] + '). Population estimate.', '面积：3.6万平方公里（英文维基“清源军”；' + NOPOLY[1] + '）。人口估计。'),
          (36, 970, 'estimate', 'enwiki', 'probable', 0.76, 978, *HH, 'Area as above. Population: 151,978 ' + HHN[0] + '; enwiki gives 800,000 for 978.', '面积同上。人口：151,978' + HHN[1] + '；英文维基作978年80万。')])
rows(LZ, [(902.6, 960, *G, 13.0, 959, *E_, f'{CL}: 960 snapshot, with Huainan (958) (legacy 1,150). Population estimate (legacy 13 M).', f'Cliopatria（gis）：960年快照，含淮南（958年）（旧值115万）。人口估计（旧值1300万）。')])
rows(NH, [(26.5, 965, 'gis', 'cliopatria', 'disputed', 0.5, 960, *E_, f'{CL}: 960–979 snapshots; the twelve prefectures were probably larger (legacy 60), but both values give D. Population estimate; 35,220 households were registered at the surrender (979; Song shi).', f'Cliopatria（gis）：960—979年快照；十二州实际或更大（旧值6万），两值皆为D。人口估计；979年降宋时在籍35,220户（《宋史》）。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')
# Tang 904–907 (S96): under D1 a the southern regimes are polities of their own from 891–901, so Zhu Quanzhong's Tang is only the north
if A:
    t10 = next(r for r in d.t['measures'] if r['scope_id'] == 'P00266-10')
    d.set_measure('P00266-10', area_kkm2='900', area_year='905', area_method='estimate', area_source='enwiki;cliopatria', area_certainty='disputed',
                  population_m='12', population_year='905', population_method='estimate', population_source='enwiki', population_certainty='disputed',
                  note_en='Area estimate (S97 D1 a): the lands under Zhu Quanzhong, close to Later Liang\'s 793.6 (Cliopatria 911–921) with Guanzhong; Former Jin, Qi, Wu, Wuyue, Min, Chu, Yan, Former Shu and Southern Han are polities of their own from 883–901. Population estimate (S96: 25 M).',
                  note_zh='面积估计（S97 D1 a）：朱全忠所控之地，约当后梁79.36万（Cliopatria 911—921年）加关中；前晋、岐、吴、吴越、闽、楚、燕、前蜀、南汉自883—901年起各为政权。人口估计（S96：2500万）。', source='enwiki;cliopatria',
                  reason='S97 D1 a: the late-Tang regional regimes are not counted to Tang after their starts')
    old = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00266-10')
    keep = {k: old[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc', 'econ_why_en', 'econ_why_zh', 'mil_why_en', 'mil_why_zh', 'cult_why_en', 'cult_why_zh',
                                'tech_why_en', 'tech_why_zh', 'gov_why_en', 'gov_why_zh', 'soc_why_en', 'soc_why_zh', 'note_en', 'note_zh')}
    d.set_rating('P00266-10', source='enwiki;britannica', rated_on=old['rated_on'], **keep)
    t9 = next(r for r in d.t['measures'] if r['scope_id'] == 'P00266-09')
    d.set_measure('P00266-09', note_en=t9['note_en'].replace('the warlord states (Yan of Lulong 895, Former Jin 896, Qi 901, Wu 902)', 'the regional regimes (Former Jin 883, Qi 887, Former Shu 891, Wu 892, Wuyue and Min 893, Chu 896, Yan 897, Southern Han 901; S97 D1 a)'),
                  note_zh=t9['note_zh'].replace('割据诸政权（卢龙燕895年、前晋896年、岐901年、吴902年）', '割据诸政权（前晋883年、岐887年、前蜀891年、吴892年、吴越与闽893年、楚896年、燕897年、南汉901年；S97 D1 a）'),
                  source='enwiki', reason='S97 D1 a: the list of regional regimes updated')

# ------------------------------------------------------------------ 8. events (§4a)
def alive(pid, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    return any(not (e < a or s > b) for a, b in sp)
def can_mark(pid, mk, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    if mk == 'start':
        return any(s <= a <= e for a, _ in sp)
    if mk == 'end':
        return any(s <= b <= e for _, b in sp)
    if mk == 'phase':
        return any(s <= int(p['start']) <= e for p in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W):
    ok = []
    for ln in links:
        pid, role, mk = (ln + ('',))[:3] if len(ln) == 2 else ln
        if not alive(pid, s, e):
            continue
        ok.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok)
d.link_event('E00194', LB, 'party', 'start', source='enwiki')
ev('Recapture of Chang\'an from Huang Chao', '收复长安', 'evt.battle', 883, 883, [(JIN, 'party', 'start'), (TANG, 'party')], 'Li Keyong\'s Shatuo cavalry drove Huang Chao from Chang\'an; Li Keyong was made military governor of Hedong.', '李克用率沙陀骑兵逐黄巢出长安，受任河东节度使。', src='enwiki;britannica')
ev('Imperial campaign against Li Keyong', '朝廷讨伐李克用', 'evt.war', 890, 891, [(JIN, 'party'), (TANG, 'party')], 'Zhang Jun\'s imperial army, sent against Hedong, was routed; the court restored Li Keyong\'s titles.', '张濬所率讨伐河东之官军大败；朝廷恢复李克用官爵。')
ev('Wang Jian\'s capture of Chengdu', '王建取成都', 'evt.siege', 891, 891, [(FS, 'party', 'start'), (TANG, 'affected')], 'After a three-year war Wang Jian starved Chengdu into surrender and took Xichuan from Chen Jingxuan.', '王建经三年征战围困成都，迫陈敬瑄出降，据有西川。')
ev('Defeat of Sun Ru', '杨行密破孙儒', 'evt.battle', 892, 892, [(WU, 'party', 'start')], 'Yang Xingmi defeated and killed Sun Ru at Xuanzhou, recovered Yangzhou and was made military governor of Huainan.', '杨行密于宣州破杀孙儒，收复扬州，任淮南节度使。')
ev('Wang Chao\'s capture of Fuzhou', '王潮取福州', 'evt.siege', 893, 893, [(MIN, 'party', 'start')], 'Wang Shenzhi and Wang Yanfu took Fuzhou for Wang Chao, who became master of the Fujian circuit.', '王审知、王彦复为王潮攻克福州，王潮遂据福建。')
ev('Gung Ye\'s break with Yanggil', '弓裔脱离梁吉', 'evt.revolt', 894, 895, [(TAE, 'party', 'start'), (SILLA, 'affected')], 'Gung Ye led his own army into the north-east, where his soldiers acclaimed him general.', '弓裔率部东入溟州，为部众推为将军。')
ev('Destruction of Dong Chang', '钱镠灭董昌', 'evt.war', 895, 896, [(WY, 'party')], 'Dong Chang proclaimed himself emperor at Yuezhou; Qian Liu destroyed him and took Zhedong.', '董昌于越州称帝；钱镠灭之，并有浙东。')
ev('Murder of Liu Jianfeng', '刘建锋遇害', 'evt.assassination', 896, 896, [(CHU, 'party', 'start')], 'Liu Jianfeng was killed by an officer at Changsha; the army chose Ma Yin as its commander.', '刘建锋于长沙为部下所杀，军中推马殷为帅。')
ev('Battle of Mukou', '木瓜涧之战', 'evt.battle', 897, 897, [(YAN, 'party', 'start'), (JIN, 'party')], 'Liu Rengong, having broken with Li Keyong, defeated the Jin army at the Mukou ravine.', '刘仁恭背李克用，于木瓜涧大败晋军。')
ev('Battle of Qingkou', '清口之战', 'evt.battle', 897, 897, [(WU, 'party')], 'Yang Xingmi and Zhu Jin destroyed Zhu Wen\'s invading army at Qingkou on the Huai, securing Huainan.', '杨行密、朱瑾于淮河清口全歼朱温南侵之军，淮南遂安。')
ev('Wang Jian\'s conquest of Dongchuan', '王建取东川', 'evt.invasion', 897, 897, [(FS, 'party')], 'Wang Jian took Zizhou; Gu Yanhui killed himself and all Sichuan came under Wang Jian.', '王建克梓州，顾彦晖自杀，全蜀归王建。')
ev('Siege of Fengxiang', '凤翔之围', 'evt.siege', 902, 903, [(QI, 'party', 'phase'), (TANG, 'affected')], 'Zhu Quanzhong besieged Li Maozhen, who held Emperor Zhaozong, until Li surrendered the emperor (903).', '朱全忠围凤翔，迫挟持昭宗之李茂贞交出天子（903年）。')
ev('Proclamation of the Great Shu empire', '王建称帝', 'evt.independence', 907, 907, [(FS, 'party', 'start' if not A else 'phase')], 'Wang Jian refused to recognise Later Liang and proclaimed himself emperor of Great Shu (3 November 907).', '王建不奉后梁，称大蜀皇帝（907年11月3日）。', src='enwiki;britannica')
ev('Murder of Yang Wo', '杨渥被弑', 'evt.coup', 908, 908, [(WU, 'party', 'phase')], 'Xu Wen and Zhang Hao had Yang Wo killed (9 June 908); Xu Wen then killed Zhang Hao and ruled through Yang Longyan.', '徐温、张颢弑杨渥（908年6月9日）；徐温旋杀张颢，挟杨隆演执政。')
ev('Battle of Luzhou', '潞州之战', 'evt.battle', 908, 908, [(JIN, 'party'), (LL, 'party')], 'Li Cunxu broke the Later Liang siege of Luzhou with a surprise attack in fog.', '李存勖乘雾突袭，解后梁潞州之围。')
ev('Gung Ye\'s proclamation as king', '弓裔称王', 'evt.independence', 901, 901, [(TAE, 'party', 'start' if not A else '')], 'Gung Ye proclaimed himself king of Goryeo at Songak (901).', '弓裔于松岳称高丽王（901年）。')
ev('Battle of Baixiang', '柏乡之战', 'evt.battle', 911, 911, [(JIN, 'party'), (LL, 'party'), (ZHAO, 'party')], 'Jin and Zhao destroyed a large Later Liang army at Baixiang, ending Liang\'s hold on Hebei.', '晋、赵联军于柏乡大破后梁军，后梁失河北之势。')
ev('Proclamation of the Great Yan empire', '刘守光称帝', 'evt.independence', 911, 911, [(YAN, 'party')], 'Liu Shouguang proclaimed himself emperor of Great Yan (8 September 911).', '刘守光称大燕皇帝（911年9月8日）。')
ev('Gao Jichang\'s break with Later Liang', '高季昌自立', 'evt.independence', 912, 913, [(JN, 'party', 'start'), (LL, 'affected')], 'Gao Jichang stopped sending tribute to Later Liang, doubled Jiangling\'s walls and opened his own diplomacy with Former Shu and Wu.', '高季昌停止向后梁纳贡，增筑江陵城，自与前蜀、吴通使。')
ev('Jin conquest of Yan', '晋灭燕', 'evt.invasion', 912, 913, [(YAN, 'party', 'end'), (JIN, 'party')], 'Zhou Dewei\'s Jin army took Youzhou (913); Liu Shouguang was captured in flight (January 914).', '周德威所率晋军克幽州（913年）；刘守光出逃被擒（914年1月）。')
ev('Weibo mutiny', '魏博兵变', 'evt.revolt', 915, 915, [(LL, 'party'), (JIN, 'party')], 'The Weibo army mutinied against Later Liang\'s partition of the circuit and went over to Jin, which gained all Hebei.', '魏博军反对后梁分镇而哗变，归晋，晋尽有河北。')
ev('Proclamation of Great Yue', '刘䶮称帝', 'evt.independence', 917, 917, [(SH, 'party', 'start' if not A else 'phase')], 'Liu Yan proclaimed himself emperor of Great Yue (5 September 917), renamed Han the next year.', '刘䶮称大越皇帝（917年9月5日），次年改汉。', src='enwiki;britannica')
ev('Battle of Huliupo', '胡柳陂之战', 'evt.battle', 918, 918, [(JIN, 'party'), (LL, 'party')], 'A costly Jin victory over Later Liang; Zhou Dewei was killed.', '晋胜后梁，然伤亡惨重，周德威战死。')
ev('Wang Geon\'s coup', '王建推翻弓裔', 'evt.coup', 918, 918, [(TAE, 'party', 'end'), (GOR, 'party', 'start')], 'Four generals overthrew Gung Ye and enthroned Wang Geon, who founded Goryeo.', '四将推翻弓裔，拥立王建，建高丽。')
ev('Battle of Langshan River', '狼山江之战', 'evt.battle', 919, 919, [(WU, 'party'), (WY, 'party')], 'Wuyue\'s fleet defeated Wu on the Yangtze estuary; peace followed for two decades.', '吴越水军于长江口大败吴军；此后两国和好二十余年。')
ev('Proclamation of the kingdom of Wu', '吴建国称王', 'evt.independence', 919, 919, [(WU, 'party')], 'At Xu Wen\'s urging Yang Longyan took the title King of Wu and his own era name, claiming sovereignty.', '杨隆演从徐温之议，称吴国王，建元武义，自主一国。')
ev('Zhang Wenli\'s mutiny', '张文礼之乱', 'evt.coup', 921, 921, [(ZHAO, 'party', 'phase')], 'Guards incited by Wang Rong\'s adopted son Zhang Wenli killed Wang Rong and his clan.', '王镕养子张文礼煽动亲军，弑王镕，屠其族。')
ev('Fall of Zhenzhou', '镇州之役', 'evt.siege', 921, 922, [(ZHAO, 'party', 'end'), (JIN, 'party')], 'Jin besieged Zhenzhou for a year; the city fell and Zhang Chujin was executed (922).', '晋围镇州一年；城破，张处瑾被杀（922年）。')
ev('Proclamation of Later Tang', '李存勖称帝', 'evt.succession', 923, 923, [(JIN, 'party', 'end'), (LT, 'party', 'start')], 'Li Cunxu proclaimed himself emperor of Tang at Weizhou (13 May 923), claiming to restore the Tang.', '李存勖于魏州称帝（923年5月13日），国号唐，自称复兴唐室。', src='enwiki;britannica')
ev('Later Tang conquest of Later Liang', '后唐灭后梁', 'evt.invasion', 923, 923, [(LL, 'party', 'end'), (LT, 'party')], 'Li Cunxu crossed the Yellow River and took Kaifeng; Zhu Youzhen killed himself.', '李存勖渡河袭取开封，朱友贞自杀。', src='enwiki;britannica')
ev('Li Maozhen\'s submission to Later Tang', '李茂贞归附后唐', 'evt.treaty', 924, 924, [(QI, 'party', 'end'), (LT, 'party')], 'Li Maozhen sent his son to Luoyang to submit as a subject and was created Prince of Qin.', '李茂贞遣子赴洛阳称臣，受封秦王。')
ev('Later Tang conquest of Former Shu', '后唐灭前蜀', 'evt.invasion', 925, 925, [(FS, 'party', 'end'), (LT, 'party')], 'Li Jiji and Guo Chongtao took Chengdu in seventy days; Wang Zongyan surrendered.', '李继岌、郭崇韬七十日克成都，王宗衍出降。', src='enwiki;britannica')
ev('Xingjiao Gate mutiny', '兴教门之变', 'evt.coup', 926, 926, [(LT, 'party')], 'Mutinous guards killed Li Cunxu at Luoyang; Li Siyuan, already in revolt, took the throne.', '禁军于洛阳兴教门作乱，弑李存勖；已起兵之李嗣源即位。')
ev('Battle of Gongsan', '公山之战', 'evt.battle', 927, 927, [(LB, 'party'), (GOR, 'party')], 'After the sack of Gyeongju, Gyeon Hwon routed Wang Geon near Daegu; Shin Sung-gyeom died saving Wang.', '攻破庆州后，甄萱于大丘附近大败王建，申崇谦为救王建战死。')
ev('Yang Ganzhen\'s coup', '杨干贞弑郑隆亶', 'evt.coup', 928, 928, [(DCH, 'party', 'end')], 'Yang Ganzhen killed Zheng Longdan and set up Zhao Shanzheng\'s Datianxing.', '杨干贞弑郑隆亶，立赵善政，建大天兴。')
ev('Proclamation of Dayining', '杨干贞建大义宁', 'evt.coup', 929, 929, [(DYN, 'party', 'start')], 'Yang Ganzhen deposed Zhao Shanzheng and took the throne himself as ruler of Great Yining.', '杨干贞废赵善政，自立，国号大义宁。', src='enwiki;bigenc')
ev('Meng Zhixiang\'s rising', '孟知祥起兵', 'evt.revolt', 930, 931, [(LS, 'party', 'start'), (LT, 'party')], 'Meng Zhixiang and Dong Zhang defeated the army that Later Tang sent against Sichuan; the court accepted their autonomy.', '孟知祥、董璋击退后唐讨蜀之军，朝廷默许其自治。')
ev('Battle of Gochang', '古昌之战', 'evt.battle', 930, 930, [(LB, 'party'), (GOR, 'party')], 'Goryeo destroyed Gyeon Hwon\'s army at Gochang (Andong); the Silla lords went over to Goryeo.', '高丽于古昌（安东）大破甄萱之军，新罗诸豪归附高丽。')
ev('Proclamation of the Min empire', '王延钧称帝', 'evt.independence', 933, 933, [(MIN, 'party')], 'Wang Yanjun proclaimed himself emperor of Great Min and stopped tribute to Later Tang.', '王延钧称大闽皇帝，绝贡于后唐。')
ev('Proclamation of Later Shu', '孟知祥称帝', 'evt.independence', 934, 934, [(LS, 'party', 'start' if not A else '')], 'After Li Siyuan\'s death Meng Zhixiang proclaimed himself emperor of Shu (16 March 934).', '明宗卒后孟知祥称帝（934年3月16日），国号蜀。', src='enwiki;britannica')
ev('Battle of Illicheon', '一利川之战', 'evt.battle', 936, 936, [(LB, 'party', 'end'), (GOR, 'party')], 'Wang Geon, with Gyeon Hwon in his train, destroyed Singeom\'s army; Later Baekje fell and Korea was reunited.', '王建偕甄萱击灭神剑之军，后百济亡，朝鲜半岛复归统一。')
ev('Shi Jingtang\'s revolt', '石敬瑭起兵', 'evt.revolt', 936, 937, [(LT, 'party', 'end'), (LJ, 'party', 'start'), (LIAO, 'party')], 'Shi Jingtang rose at Taiyuan, was enthroned by the Liao emperor and took Luoyang with Liao troops (January 937).', '石敬瑭于太原起兵，受辽帝册立，借辽兵攻陷洛阳（937年1月）。', src='enwiki;britannica')
ev('Duan Siping\'s rising', '段思平起兵', 'evt.revolt', 936, 937, [(DYN, 'party', 'end'), (DALI, 'party', 'start')], 'Duan Siping, with the chiefs of eastern Yunnan, overthrew Yang Ganzhen and founded Dali.', '段思平联合滇东诸部，推翻杨干贞，建大理。', src='enwiki;bigenc')
ev('Abdication of Yang Pu', '杨吴禅代', 'evt.succession', 937, 937, [(WU, 'party', 'end'), (ST, 'party', 'start')], 'Yang Pu yielded the throne to Xu Zhigao (11 November 937), who proclaimed Great Qi, renamed Tang in 939.', '杨溥禅位于徐知诰（937年11月11日），国号大齐，939年改唐。', src='enwiki;britannica')
ev('Cession of the Sixteen Prefectures', '割让燕云十六州', 'evt.annexation', 938, 938, [(LJ, 'party'), (LIAO, 'party')], 'Later Jin formally handed the Sixteen Prefectures south of the Great Wall to the Liao.', '后晋正式将燕云十六州割予辽。', src='enwiki;britannica')
ev('Battle of Bach Dang', '白藤江之战', 'evt.battle', 938, 938, [(SH, 'party')], 'Ngô Quyền destroyed the Southern Han fleet with stakes in the Bach Dang river, ending Southern Han claims to Jinghai.', '吴权于白藤江以木桩阻敌，全歼南汉水军，南汉谋取静海之图遂绝。')
ev('Shi Chonggui\'s break with the Liao', '石重贵绝辽', 'evt.independence', 942, 942, [(LJ, 'party', 'start' if not LJA else ''), (LIAO, 'party')], 'Shi Chonggui announced his accession as "grandson" but refused to call himself a subject of the Liao.', '石重贵即位，告哀于辽称孙而不称臣。')
ev('Yin civil war', '闽殷内战', 'evt.civil_war', 943, 945, [(MIN, 'party')], 'Wang Yanzheng proclaimed Yin at Jianzhou against his brother Wang Yanxi; Zhu Wenjin killed Wang Yanxi (944).', '王延政于建州称殷，与其兄王延羲相攻；朱文进弑王延羲（944年）。')
ev('Liao conquest of Later Jin', '辽灭后晋', 'evt.invasion', 944, 947, [(LJ, 'party', 'end'), (LIAO, 'party')], 'After victories in 944–945, Later Jin\'s army under Du Chongwei surrendered (946); the Liao took Kaifeng (January 947).', '944—945年后晋曾获胜，946年杜重威降辽；辽军入开封（947年1月）。', src='enwiki;britannica')
ev('Southern Tang conquest of Min', '南唐灭闽', 'evt.invasion', 945, 945, [(MIN, 'party', 'end'), (ST, 'party')], 'Southern Tang took Jianzhou and Wang Yanzheng surrendered (October 945).', '南唐克建州，王延政出降（945年10月）。')
ev('Battle of Fuzhou', '福州之战', 'evt.war', 946, 947, [(WY, 'party'), (ST, 'party')], 'Wuyue relieved Li Renda at Fuzhou and defeated the Southern Tang army; Fuzhou passed to Wuyue.', '吴越援李仁达于福州，大败南唐军，福州归吴越。')
ev('Liu Congxiao\'s rising at Quanzhou', '留从效据泉州', 'evt.independence', 946, 947, [(QY, 'party', 'start')], 'Liu Congxiao killed the Min-appointed prefect of Quanzhou (946) and expelled the Southern Tang garrison, ruling in de facto independence.', '留从效杀泉州刺史（946年），逐南唐戍兵，事实上自立。')
ev('Proclamation of Later Han', '刘知远称帝', 'evt.succession', 947, 947, [(LH, 'party', 'start')], 'Liu Zhiyuan proclaimed himself emperor at Taiyuan and entered Kaifeng after the Liao withdrew.', '刘知远于太原称帝，辽退后入开封。', src='enwiki;britannica')
ev('War of the Ma brothers', '马氏兄弟之争', 'evt.civil_war', 947, 951, [(CHU, 'party', 'phase')], 'Ma Xi\'e fought his brother Ma Xiguang for the throne, took Changsha (950) and was deposed by his officers (951).', '马希萼与其弟马希广争位，攻入长沙（950年），951年为部将所废。')
ev('Hu Jinsi\'s coup', '胡进思政变', 'evt.coup', 947, 948, [(WY, 'party', 'phase')], 'The general Hu Jinsi deposed Qian Hongzong and enthroned his brother Qian Chu.', '大将胡进思废钱弘倧，立其弟钱俶。')
ev('Rebellion of the three governors', '三镇之叛', 'evt.revolt', 948, 949, [(LH, 'party')], 'Li Shouzhen, Zhao Siwan and Wang Jingchong rose against Later Han; Guo Wei suppressed them.', '李守贞、赵思绾、王景崇叛后汉，郭威平之。')
ev('Guo Wei\'s coup', '郭威兵变', 'evt.coup', 951, 951, [(LH, 'party', 'end'), (LZ, 'party', 'start')], 'After Liu Chengyou killed his family, Guo Wei marched on Kaifeng and took the throne as emperor of Zhou.', '刘承祐杀郭威家属，郭威举兵入开封，称帝，国号周。', src='enwiki;britannica')
ev('Proclamation of Northern Han', '刘旻称帝', 'evt.independence', 951, 951, [(NH, 'party', 'start'), (LIAO, 'party')], 'Liu Min kept the Han name at Taiyuan and sought the protection of the Liao.', '刘旻于太原沿用汉号，求庇于辽。')
ev('Southern Tang conquest of Chu', '南唐灭楚', 'evt.invasion', 951, 951, [(CHU, 'party', 'end'), (ST, 'party')], 'Bian Hao\'s army entered Changsha; Ma Xichong and the Ma clan were moved to Jinling.', '边镐率军入长沙，马希崇及马氏族人被迁金陵。')
ev('Battle of Gaoping', '高平之战', 'evt.battle', 954, 954, [(LZ, 'party'), (NH, 'party'), (LIAO, 'party')], 'Chai Rong defeated Northern Han and its Liao allies at Gaoping and then reformed the palace army.', '柴荣于高平大破北汉与辽之联军，旋整顿禁军。', src='enwiki;britannica')
ev('Later Zhou capture of Qin and Feng', '后周取秦凤', 'evt.invasion', 955, 955, [(LS, 'party', 'phase'), (LZ, 'party')], 'Later Zhou took Qin, Feng, Cheng and Jie prefectures from Later Shu.', '后周取后蜀秦、凤、成、阶四州。')
ev('Restriction of Buddhism by Later Zhou', '周世宗限佛', 'evt.religious', 955, 955, [(LZ, 'party')], 'Shizong closed some 30,000 unregistered monasteries and melted bronze images into coin.', '世宗废无敕额寺院三万余所，销铜像铸钱。')
ev('Later Zhou conquest of Huainan', '后周取淮南', 'evt.invasion', 956, 958, [(LZ, 'party'), (ST, 'party', 'phase')], 'Shizong took Southern Tang\'s fourteen prefectures north of the Yangtze; Li Jing gave up the imperial title (958).', '世宗尽取南唐江北十四州；李璟去帝号（958年）。', src='enwiki;britannica')
ev('Chenqiao mutiny', '陈桥兵变', 'evt.coup', 960, 960, [(LZ, 'party', 'end'), (NSONG, 'party', 'start')], 'The army proclaimed Zhao Kuangyin emperor at Chenqiao; Chai Zongxun yielded the throne and Song was founded.', '禁军于陈桥拥立赵匡胤，柴宗训禅位，宋朝建立。', src='enwiki;britannica')
ev('Chen Hongjin\'s coup', '陈洪进政变', 'evt.coup', 962, 962, [(QY, 'party', 'phase')], 'After Liu Congxiao\'s death Chen Hongjin seized Liu Shaozi and set up Zhang Hansi, whom he deposed in 963.', '留从效卒后，陈洪进执留绍镃，立张汉思，963年废之。')
ev('Song annexation of Jingnan', '宋取荆南', 'evt.annexation', 963, 963, [(JN, 'party', 'end'), (NSONG, 'party')], 'A Song army sent against Hunan passed through Jiangling and took it; Gao Jichong surrendered.', '宋军借道讨湖南，袭取江陵，高继冲出降。', src='enwiki;britannica')
ev('Song conquest of Later Shu', '宋灭后蜀', 'evt.invasion', 964, 965, [(LS, 'party', 'end'), (NSONG, 'party')], 'Song armies reached Chengdu in 66 days; Meng Chang surrendered (965).', '宋军六十六日抵成都，孟昶出降（965年）。', src='enwiki;britannica')
ev('Song conquest of Southern Han', '宋灭南汉', 'evt.invasion', 970, 971, [(SH, 'party', 'end'), (NSONG, 'party')], 'Pan Mei\'s Song army defeated the Southern Han elephants and took Guangzhou; Liu Chang surrendered.', '潘美所率宋军破南汉象阵，克广州，刘鋹出降。', src='enwiki;britannica')
ev('Song conquest of Southern Tang', '宋灭南唐', 'evt.invasion', 974, 975, [(ST, 'party', 'end'), (NSONG, 'party'), (WY, 'party')], 'Song and Wuyue armies besieged Jinling, which fell at the end of 975; Li Yu surrendered.', '宋与吴越围金陵，975年末城破，李煜出降。', src='enwiki;britannica')
ev('Qian Chu\'s surrender of Wuyue', '吴越纳土', 'evt.annexation', 978, 978, [(WY, 'party', 'end'), (NSONG, 'party')], 'Qian Chu handed his thirteen prefectures and one army, with 550,680 households, to Song.', '钱俶以十三州一军、550,680户纳土归宋。', src='enwiki;songshi_hh')
ev('Chen Hongjin\'s surrender', '陈洪进献地', 'evt.annexation', 978, 978, [(QY, 'party', 'end'), (NSONG, 'party')], 'Chen Hongjin gave Quanzhou and Zhangzhou to Song (3 June 978).', '陈洪进献泉、漳二州于宋（978年6月3日）。')
ev('Song conquest of Northern Han', '宋灭北汉', 'evt.siege', 979, 979, [(NH, 'party', 'end'), (NSONG, 'party'), (LIAO, 'party')], 'Song Taizong defeated a Liao relief army and took Taiyuan; Liu Jiyuan surrendered.', '宋太宗击退辽援军，克太原，刘继元出降。', src='enwiki;britannica')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(LB, 'Hubaekje', 'Q698239', 'same', 'Snapshots 892–935', '快照为892—935年'), (YAN, 'Yan Kingdom', 'Q1291919', 'same', 'Snapshot 911–921 (drawn past the 913 end)', '快照为911—921年（绘至913年以后）'),
      (JIN, 'Former Jin', 'Q6201794', 'same', 'Snapshot 922–925; Cliopatria\'s "Later Jin" polygon of 911–921 is also Li Cunxu\'s Jin', '快照为922—925年；Cliopatria 911—921年之“后晋”多边形亦为李存勖之晋'),
      (TAE, 'Taebong', 'Q699871', 'same', 'Snapshot 911–921', '快照为911—921年'), (QI, 'Qi Kingdom', 'Q1319681', 'same', 'Snapshots 911–925', '快照为911—925年'),
      (DCH, 'Nanzhao', 'Q1045322', 'part', 'Cliopatria draws Nanzhao to 910, so Dachanghe\'s first years lie inside its Nanzhao entity', 'Cliopatria将南诏绘至910年，故大长和最初数年在其南诏实体之内'),
      (WU, 'Southern Wu', 'Q107994370', 'same', 'Snapshot 911–946 (to 946, past the 937 end); its 947–959 snapshot is Southern Tang', '快照为911—946年（延至937年以后）；其947—959年快照实为南唐'),
      (LL, 'Later Liang Dynasty', 'Q783489', 'same', 'Snapshots 911–925', '快照为911—925年'), (FS, 'Former Shu', 'Q571453', 'same', 'Snapshots 911–925', '快照为911—925年'),
      (CHU, 'Southern Chu', 'Q1192347', 'same', 'Snapshots 911–959 (past the 951 end)', '快照为911—959年（延至951年以后）'), (WY, 'Wuyue', 'Q1193822', 'same', 'Snapshots 911–979', '快照为911—979年'),
      (MIN, 'Min', 'Q224634', 'same', 'Snapshots 911–946', '快照为911—946年'), (SH, 'Southern Han', 'Q1198071', 'same', 'Snapshots 911–979; the 911–946 polygon includes Jinghai (northern Vietnam), held only 930–931', '快照为911—979年；911—946年多边形含静海（越南北部），南汉仅于930—931年据之'),
      (LT, 'Later Tang', 'Q1143126', 'same', 'Snapshot 926–935', '快照为926—935年'), (JN, 'Jingnan', 'Q1325075', 'same', 'Snapshots 926–969', '快照为926—969年'),
      (LS, 'Later Shu', 'Q526507', 'same', 'Snapshots 936–969', '快照为936—969年'), (LJ, 'Later Jin', 'Q1154540', 'same', 'Snapshot 936–946; the 911–921 polygon under the same name is Li Cunxu\'s Jin', '快照为936—946年；同名911—921年多边形实为李存勖之晋'),
      (ST, 'Southern Tang', 'Q1326742', 'same', 'Snapshots 960–979, which wrongly include Hunan; Southern Tang 947–959 is drawn as "Southern Wu"', '快照为960—979年，误含湖南；947—959年之南唐绘作“南吴”'),
      (LH, 'Later Han', 'Q957429', 'same', 'Snapshot 947–959 (past the 951 end)', '快照为947—959年（延至951年以后）'), (LZ, 'Later Zhou', 'Q1154556', 'same', 'Snapshot 960 only', '仅960年快照'),
      (NH, 'Northern Han', 'Q1141471', 'same', 'Snapshots 960–979', '快照为960—979年')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02), #2 Tang (P00266-05),
#     #3 Northern Song (P00426-02), #5 Kamakura (P00544-02), #6 Western Qin (P00188-04); S90a Military yardstick)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
RAT = {}
RAT[LB] = [dict(econ=ORD, mil=G('B', 'Sacked Gyeongju (927) and beat Goryeo at Gongsan, but lost at Gochang (930) and Illicheon.', '攻破庆州（927年），公山败高丽，然古昌（930年）、一利川两败。'),
                cult=C_LE(), tech=STD, gov=G('C', 'Silla-style offices; recognised by Wuyue and Later Tang.', '仿新罗设官；受吴越、后唐册封。'), soc=C_LE())]
RAT[YAN] = [dict(econ=ORD, mil=G('B', 'Defeated Li Keyong at Mukou (897) and held off Zhu Wen, then fell to Jin (913).', '木瓜涧败李克用（897年），抗朱温，终为晋所灭（913年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'Liu Shouguang imprisoned his father, killed his brother and ruled by terror.', '刘守光囚父杀兄，以暴虐为政。'), soc=G('D', 'Liu Rengong hoarded the people\'s coin and tattooed his conscripts.', '刘仁恭敛民钱藏之，黥面征兵。'))]
RAT[JIN] = [dict(econ=ORD, mil=G('B', 'Shatuo cavalry retook Chang\'an (883) and beat the imperial army (890), but lost ground to Zhu Wen.', '沙陀骑兵收复长安（883年），败官军（890年），然屡失地于朱温。'), cult=ORD, tech=STD,
                 gov=G('C', 'A military household of adopted sons governing Hedong.', '以养子为核心之军事家族治河东。'), soc=ORD),
            dict(econ=ORD, mil=G('A', 'Won at Luzhou (908) and Baixiang (911), took Yan, Weibo and Zhao, and repelled the Khitan.', '潞州（908年）、柏乡（911年）之捷，取燕、魏博、赵，击退契丹。'), cult=ORD, tech=STD,
                 gov=G('C', 'Military rule over Hedong and the Hebei circuits.', '以军政治河东与河朔诸镇。'), soc=G('C', 'Constant war along the Yellow River.', '夹河连年征战。'))]
TAE_R = [dict(econ=ORD, mil=G('B', 'Conquered central Korea from Myeongju to Songak.', '自溟州至松岳，征服半岛中部。'), cult=C_LE(), tech=STD, gov=C_LE(), soc=C_LE()),
         dict(econ=ORD, mil=G('B', 'Took Naju by sea (903–909) and held two-thirds of the peninsula.', '海路取罗州（903—909年），据半岛三分之二。'), cult=G('C', 'Buddhist kingship: Gung Ye as Maitreya.', '佛教王权：弓裔自称弥勒。'), tech=STD,
              gov=G('D', 'Gung Ye\'s purges; he killed his queen and sons (915).', '弓裔屠戮臣下，杀其妃与二子（915年）。'), soc=G('D', 'Terror at court and heavy levies.', '朝廷恐怖，赋役繁重。'))]
RAT[TAE] = TAE_R if A else [dict(econ=ORD, mil=G('B', 'Held two-thirds of the peninsula by 915 through Wang Geon\'s campaigns.', '借王建之征伐，至915年据半岛三分之二。'), cult=G('C', 'Buddhist kingship: Gung Ye as Maitreya.', '佛教王权：弓裔自称弥勒。'),
                                 tech=STD, gov=G('D', 'Gung Ye\'s purges; he killed his queen and sons (915).', '弓裔屠戮臣下，杀其妃与二子（915年）。'), soc=G('D', 'Terror at court and heavy levies.', '朝廷恐怖，赋役繁重。'))]
RAT[QI] = ([dict(econ=ORD, mil=G('B', 'Dominated the court: marched on Chang\'an (893, 895) and seized Emperor Zhaozong (901).', '挟制朝廷：两犯长安（893、895年），劫持昭宗（901年）。'), cult=ORD, tech=STD,
                 gov=G('C', 'A military household of adopted sons over fifteen prefectures.', '以养子为核心之军事家族据十五州。'), soc=ORD),
            dict(econ=ORD, mil=G('D', 'Lost Shannan, Binning and Tianxiong to Shu and Liang.', '山南、邠宁、天雄相继失于蜀、梁。'), cult=ORD, tech=STD, gov=G('C', 'Kept the Tang era name in a shrinking principality.', '疆土日蹙，仍奉唐年号。'), soc=ORD)] if A else
           [dict(econ=ORD, mil=G('C', 'Held the emperor (901–903) but lost most lands to Zhu Wen and Former Shu.', '挟天子（901—903年），然多数领土失于朱温与前蜀。'), cult=ORD, tech=STD,
                 gov=G('C', 'A military household that kept the Tang era name.', '军事家族统治，仍奉唐年号。'), soc=ORD)])
RAT[DCH] = [dict(econ=ORD, mil=G('C', 'Attacked Former Shu and was defeated (914).', '攻前蜀败绩（914年）。'), cult=G('C', 'Esoteric Buddhist kingship continued from Nanzhao (Bryson 2019).', '承南诏之密宗佛教王权（Bryson 2019）。'), tech=STD,
                 gov=G('C', 'Three Zheng rulers kept the Nanzhao offices.', '郑氏三主沿南诏官制。'), soc=C_LE())]
WU3 = G('C', ('Dual rule' if DUALW else 'Regency') + ' while Xu Zhigao prepared the transfer of the throne.', ('二元统治' if DUALW else '摄政') + '，徐知诰筹备受禅。')
RAT[WU] = [dict(econ=G('B', 'Rebuilt war-ruined Yangzhou; salt and trade of the Huai and Yangtze.', '重建战后残破之扬州；经营江淮盐利与商贸。'), mil=G('B', 'Destroyed Zhu Wen\'s invasion at Qingkou (897) and took Jiangxi (906).', '清口歼朱温南侵之军（897年），取江西（906年）。'),
                cult=ORD, tech=STD, gov=G('B', 'Yang Xingmi\'s lenient rule restored Huainan after the wars.', '杨行密宽政，淮南于战后复苏。'), soc=G('B', 'Refugees resettled and levies lightened.', '安集流民，轻徭薄赋。')),
           dict(econ=G('B', 'Taxes paid in silk and grain instead of cash (921) revived farming.', '改钱纳为绢粟（921年），农业复兴。'), mil=G('B', 'Held its frontiers; beaten by Wuyue at Langshan River (919), then peace.', '守住边境；狼山江败于吴越（919年），此后和好。'),
                cult=ORD, tech=STD, gov=G('B', 'Song Qiqiu\'s and Xu Zhigao\'s fiscal and land reforms.', '宋齐丘、徐知诰之财政与田制改革。'), soc=G('B', 'Recovery of farming under the new tax rules.', '新税法下农业恢复。')),
           dict(econ=G('B', 'Jiangnan prosperity; Jinling grew as the regents\' seat.', '江南繁荣；金陵为执政者驻地而兴盛。'), mil=G('C', 'No major war.', '无大战。'), cult=G('B', 'Jinling\'s court gathered northern literati.', '金陵广纳北方文士。'), tech=STD,
                gov=WU3, soc=G('B', 'Peace and light taxes.', '安定，赋税轻。'))]
RAT[LL] = [dict(econ=G('C', 'Zhu Wen encouraged farming, but the war with Jin drained Henan.', '朱温劝课农桑，然与晋战争耗竭河南。'), mil=G('B', 'A strong army that lost repeatedly to Jin (Luzhou, Baixiang, Huliupo).', '军力强盛，然屡败于晋（潞州、柏乡、胡柳陂）。'), cult=ORD, tech=STD,
                gov=G('C', 'The Chongzheng Council ended eunuch control, but murders at court.', '设崇政院以去宦官之权，然宫廷屡生弑逆。'), soc=G('C', 'Tattooed conscripts and war levies.', '黥面征兵，军赋繁重。'))]
FS2 = dict(econ=G('B', 'Rich Sichuan trade in silk and tea.', '蜀地丝、茶贸易富庶。'), mil=G('C', 'Held the passes, then fell in seventy days (925).', '据守关隘，终七十日而亡（925年）。'),
           cult=G('B', 'Wei Zhuang and Guanxiu at court; the Yong Mausoleum of Wang Jian.', '韦庄、贯休在朝；王建永陵。'), tech=STD, gov=G('C', 'Wang Zongyan\'s misrule and favourites.', '王宗衍荒政，宠信佞臣。'), soc=G('C', 'Heavy taxes under Wang Zongyan.', '王宗衍时赋敛繁重。'))
RAT[FS] = ([dict(econ=G('B', 'Sichuan\'s farming and trade, spared the northern wars.', '蜀地农商，免于北方战乱。'), mil=G('B', 'Took Dongchuan (897) and Shannan West (903).', '取东川（897年）、山南西道（903年）。'), cult=ORD, tech=STD,
                 gov=G('B', 'Wang Jian employed Tang literati who fled to Shu.', '王建任用入蜀之唐朝士人。'), soc=G('B', 'Order in Sichuan amid the collapse of Tang.', '唐末大乱中蜀地安定。')), FS2] if A else [FS2])
RAT[CHU] = [dict(econ=G('B', 'Tea, silk and horse trade; lead and iron coins kept silver in Chu.', '茶、丝、马匹贸易；铸铅铁钱，留白银于境内。'), mil=G('B', 'Conquered Hunan and north-east Guangxi and held off Wu.', '尽取湖南及桂东北，拒吴。'), cult=ORD, tech=STD,
                 gov=G('B', 'Gao Yu\'s fiscal policies and peace with the northern courts.', '高郁理财，与中原诸朝和好。'), soc=G('B', 'Peace and prosperity under Ma Yin.', '马殷时期安定富庶。')),
            dict(econ=G('B', 'Trade continued; Ma Xifan\'s extravagant building.', '贸易延续；马希范大兴土木。'), mil=G('C', 'Subdued the Xizhou tribes (940).', '平溪州诸蛮（940年）。'), cult=G('C', 'The Tianceng palace and its eighteen scholars.', '天策府十八学士。'), tech=STD,
                 gov=G('C', 'Ma Xifan\'s extravagance and heavy taxes.', '马希范奢靡，赋敛繁重。'), soc=G('C', 'Heavy levies.', '赋役繁重。')),
            dict(econ=G('D', 'War around Changsha.', '长沙周边战乱。'), mil=G('D', 'Civil war; conquered by Southern Tang (951).', '内战；为南唐所灭（951年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'Brothers fought for the throne.', '兄弟争位。'), soc=G('D', 'Changsha sacked (950).', '长沙遭劫掠（950年）。'))]
RAT[WY] = [dict(econ=G('A', 'Hangzhou, Mingzhou and Yue celadon: a leading hub of crafts and maritime trade.', '杭州、明州与越窑青瓷：手工业与海上贸易之重镇。'), mil=G('B', 'Destroyed Dong Chang (896) and won at Langshan River (919).', '灭董昌（896年），狼山江之捷（919年）。'),
                cult=G('B', 'Hangzhou\'s Buddhist temples and literati.', '杭州佛寺林立，文士荟萃。'), tech=G('B', 'The Qiantang seawall of bamboo cages and stone (910).', '竹笼石塘之钱塘捍海塘（910年）。'),
                gov=G('B', 'Long, stable rule by the Qian house.', '钱氏长期稳定统治。'), soc=G('B', 'Seawalls and irrigation protected the delta.', '海塘与水利护卫三角洲。')),
           dict(econ=G('A', 'Delta trade and celadon exports continued.', '三角洲贸易与青瓷外销延续。'), mil=G('B', 'Took Fuzhou from Southern Tang (947).', '自南唐手中取福州（947年）。'), cult=G('B', 'Buddhist patronage continued.', '崇佛不辍。'),
                tech=G('B', 'Advanced Yue celadon kilns.', '越窑青瓷工艺精进。'), gov=G('C', 'Three rulers in sixteen years; generals deposed Qian Hongzong.', '十六年间三易其主；大将废钱弘倧。'), soc=ORD),
           dict(econ=G('A', 'Hangzhou a major port for Japan, Korea and the southern seas.', '杭州为通日本、高丽与南海之大港。'), mil=G('C', 'Supported Song against Southern Tang (975).', '助宋攻南唐（975年）。'),
                cult=G('A', 'Yongming Yanshou\'s Zongjing lu; 84,000 printed dharani stupas; Tiantai texts recovered from Korea.', '永明延寿《宗镜录》；八万四千宝箧印经塔；自高丽求回天台典籍。'),
                tech=G('B', 'Mass printing of dharani sutras (956, 965, 975).', '大规模刊印陀罗尼经（956、965、975年）。'), gov=G('B', 'Stable rule and a peaceful surrender to Song.', '统治稳定，和平纳土。'),
                soc=G('C', 'Harsh tax collection reported by Southern Tang envoys.', '南唐使者所记催租苛酷。'))]
RAT[MIN] = [dict(econ=G('B', 'The Gantang harbour; trade at Quanzhou and Fuzhou.', '开甘棠港；泉州、福州贸易兴盛。'), mil=ORD, cult=G('B', 'Schools founded and northern scholars welcomed.', '兴办学校，延揽北方士人。'), tech=STD,
                 gov=G('B', 'Wang Shenzhi\'s frugal rule and low taxes.', '王审知节俭为政，赋税轻省。'), soc=G('B', 'Peace and low taxes.', '安定，赋税轻。')),
            dict(econ=G('C', 'Trade continued amid court violence.', '宫廷动乱中贸易延续。'), mil=G('C', 'Civil war; conquered by Southern Tang (945).', '内战；为南唐所灭（945年）。'), cult=G('C', 'Mass ordinations of monks (930).', '大度僧尼（930年）。'), tech=STD,
                 gov=G('D', 'Five rulers killed in twenty years.', '二十年间五主被弑。'), soc=G('D', 'Civil war and heavy levies.', '内战与重赋。'))]
RAT[ZHAO] = [dict(econ=ORD, mil=G('C', 'With Jin, won at Baixiang (911).', '与晋联军柏乡之捷（911年）。'), cult=ORD, tech=STD, gov=G('C', 'The Wang house\'s hereditary rule of Chengde.', '王氏世袭统治成德。'), soc=ORD),
             dict(econ=ORD, mil=G('C', 'Held Zhenzhou against Jin for a year.', '守镇州抗晋一年。'), cult=ORD, tech=STD, gov=G('D', 'A mutiny killed the Wang clan.', '兵变屠灭王氏。'), soc=G('D', 'Siege and famine at Zhenzhou.', '镇州围城与饥荒。'))]
SH2 = [dict(econ=G('B', 'Maritime trade, pearls and incense at Guangzhou.', '广州海外贸易，珍珠与香料。'), mil=G('C', 'Failed in Jinghai; its fleet was destroyed at Bach Dang (938).', '用兵静海失利；白藤江水军覆没（938年）。'), cult=ORD, tech=STD,
            gov=G('C', 'Cruel punishments; eunuchs rose to power.', '刑罚残酷；宦官渐盛。'), soc=G('C', 'Harsh punishments.', '刑罚严苛。')),
       dict(econ=G('B', 'Trade continued at Guangzhou.', '广州贸易延续。'), mil=G('C', 'Took Guangxi from Chu (951), then collapsed before Song.', '取楚之桂州诸地（951年），终于宋前崩溃。'), cult=ORD, tech=STD,
            gov=G('D', 'Eunuch government and Liu Chang\'s misrule.', '宦官专政，刘鋹昏乱。'), soc=G('D', 'Cruel punishments and heavy taxes.', '酷刑与重赋。'))]
RAT[SH] = ([dict(econ=G('B', 'Guangzhou\'s maritime trade.', '广州海外贸易。'), mil=G('B', 'Subdued Lingnan\'s warlords and took Ningyuan from Chu (911).', '削平岭南诸豪，取楚之宁远军（911年）。'), cult=ORD, tech=STD,
                  gov=G('B', 'Northern literati employed in Lingnan.', '任用南迁之北方士人。'), soc=ORD)] if A else []) + SH2
RAT[LT] = [dict(econ=G('C', 'Recovery under Mingzong after Zhuangzong\'s exactions.', '庄宗苛敛之后，明宗时期恢复。'), mil=G('B', 'Conquered Later Liang (923) and Former Shu (925), but lost Shu to Meng Zhixiang.', '灭后梁（923年）、前蜀（925年），然蜀地复失于孟知祥。'),
                cult=G('B', 'The state printing of the Nine Classics began (932).', '官刻九经始于此（932年）。'), tech=STD, gov=G('C', 'Mingzong\'s reforms between mutinies and succession wars.', '明宗改革介于兵变与继承之争之间。'),
                soc=G('C', 'Famine and mutinies under Zhuangzong.', '庄宗时饥荒与兵变。'))]
RAT[JN] = [dict(econ=G('B', 'Lived by Yangtze transit trade and tolls.', '赖长江过境贸易与关税为生。'), mil=G('C', 'A small army; survived by diplomacy.', '兵力微弱，赖外交周旋而存。'), cult=ORD, tech=STD,
                gov=G('B', 'Shrewd diplomacy kept Jingnan alive for half a century.', '善于周旋，立国半个世纪。'), soc=ORD)]
RAT[DYN] = [dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=STD, gov=G('D', 'Yang Ganzhen\'s harsh rule provoked Duan Siping\'s rising.', '杨干贞暴政，激起段思平起兵。'), soc=C_LE())]
RAT[LS] = [dict(econ=G('B', 'Sichuan\'s prosperity in silk and markets.', '蜀地丝织与市集繁荣。'), mil=G('B', 'Took Dongchuan (932), Shannan West (934) and Qin and Feng (947).', '取东川（932年）、山南西道（934年）、秦凤（947年）。'),
                cult=G('A', 'The Huajian ji (940), first anthology of ci; the Shu stone classics; a court painting academy.', '《花间集》（940年）为首部词集；蜀石经；宫廷画院。'), tech=G('B', 'Printing of the classics at Chengdu (953).', '成都刻印经籍（953年）。'),
                gov=G('B', 'Three decades of stable rule.', '三十年安定之治。'), soc=G('B', 'Peace and prosperity.', '安定富庶。')),
           dict(econ=G('B', 'Sichuan stayed prosperous.', '蜀地仍富庶。'), mil=G('D', 'Lost four prefectures (955) and fell to Song in 66 days.', '失四州（955年），六十六日为宋所灭。'), cult=G('B', 'Painting and letters continued at Chengdu.', '成都绘画与文学不辍。'),
                tech=G('B', 'Printing continued at Chengdu.', '成都刻书不辍。'), gov=G('C', 'Corrupt ministers in the last years.', '末年权臣贪腐。'), soc=ORD)]
RAT[LJ] = [dict(econ=G('C', 'Tribute to the Liao and locust famines (942–944).' if LJA else 'Locust famines (942–944).', '向辽纳贡，蝗灾饥荒（942—944年）。' if LJA else '蝗灾饥荒（942—944年）。'),
                mil=G('C', 'Won at Yangcheng (945), then the army surrendered (946).', '阳城之捷（945年），终全军降辽（946年）。'), cult=ORD, tech=STD,
                gov=G('D', 'Ceded the Sixteen Prefectures; revolts against a "son emperor".' if LJA else 'Broke with the Liao without the means to fight them.', '割燕云十六州；“儿皇帝”屡遭叛乱。' if LJA else '与辽绝而无力抵御。'),
                soc=G('D', 'Locust famines and Liao plunder (946–947).', '蝗灾饥荒与辽军掳掠（946—947年）。'))]
RAT[ST] = [dict(econ=G('B', 'Jiangnan\'s farming and crafts: Chengxin Hall paper, Li Tinggui ink.', '江南农业与手工业：澄心堂纸、李廷珪墨。'), mil=G('B', 'Conquered western Min (945) and Chu (951), but kept neither Fuzhou nor Hunan.', '取闽西部（945年）、楚（951年），然福州、湖南皆未能保有。'),
                cult=G('A', 'Feng Yansi\'s ci, Dong Yuan\'s landscapes, Zhou Wenju and the court painters.', '冯延巳之词，董源山水，周文矩等宫廷画家。'), tech=G('B', 'Renowned paper and ink making.', '造纸、制墨工艺著称。'),
                gov=G('B', 'Song Qiqiu\'s reforms and examinations (952).', '宋齐丘改革，开科取士（952年）。'), soc=G('B', 'Peace and light taxes under Li Bian.', '李昪时安定轻赋。')),
           dict(econ=G('B', 'Jiangnan prosperity despite tribute to Zhou and Song.', '虽向周、宋纳贡，江南仍富庶。'), mil=G('D', 'Lost Huainan (958) and fell to Song (975).', '失江北（958年），为宋所灭（975年）。'),
                cult=G('A', 'Li Yu\'s ci, among the finest of the form; Gu Hongzhong\'s Night Revels.', '李煜之词为词中极品；顾闳中《韩熙载夜宴图》。'), tech=G('B', 'Renowned paper and ink making.', '造纸、制墨工艺著称。'),
                gov=G('C', 'Rulers of Jiangnan under Song suzerainty.', '以江南国主奉宋为宗主。'), soc=ORD)]
RAT[LH] = [dict(econ=G('D', 'The north ruined by the Liao occupation.', '北方经辽军占领而残破。'), mil=G('C', 'Guo Wei crushed three rebellions (948–949).', '郭威平三镇之叛（948—949年）。'), cult=ORD, tech=STD,
                gov=G('D', 'Liu Chengyou killed his ministers; Su Fengji\'s harsh laws.', '刘承祐诛大臣；苏逢吉法令严酷。'), soc=G('D', 'Execution for petty theft.', '盗窃小罪亦处死。'))]
RAT[QY] = [dict(econ=G('B', 'Quanzhou\'s overseas trade grew and the city was enlarged.', '泉州海外贸易兴起，城池扩建。'), mil=ORD, cult=ORD, tech=STD, gov=G('B', 'Liu Congxiao\'s frugal, orderly rule.', '留从效节俭有序之治。'), soc=ORD),
           dict(econ=G('B', 'Trade continued at Quanzhou.', '泉州贸易延续。'), mil=ORD, cult=ORD, tech=STD, gov=G('C', 'A coup, then rule under Song suzerainty.', '政变后奉宋为宗主。'), soc=ORD)]
RAT[LZ] = [dict(econ=G('B', 'Shizong surveyed land taxes, repaired canals and enlarged Kaifeng.', '世宗均定田赋，疏浚运河，扩建开封。'), mil=G('B', 'Won at Gaoping (954) and took Qin and Feng, Huainan and three Liao prefectures.', '高平之捷（954年），取秦凤、淮南及辽之三州。'), cult=ORD, tech=STD,
                gov=G('B', 'Shizong\'s reforms: palace army, law code (958) and tax equalisation.', '世宗改革：整顿禁军，修《显德刑统》（958年），均定赋税。'), soc=G('B', 'Fairer land taxes and fewer idle monks.', '田赋趋均，冗僧减少。'))]
RAT[NH] = [dict(econ=G('D', 'Poor Shanxi paying tribute to the Liao.', '贫瘠之山西向辽纳贡。'), mil=G('C', 'Held Taiyuan against Later Zhou (954) and Song (968–969) with Liao help.', '借辽兵守太原，抗后周（954年）与宋（968—969年）。'), cult=ORD, tech=STD,
                gov=G('C', 'A Liao protégé with its own court.', '依附于辽而自有朝廷。'), soc=G('D', 'Heavy conscription; only 35,220 households registered by 979.', '征兵繁重；至979年在籍仅35,220户。'))]
SRC_B = (FS, WU, WY, MIN, CHU, SH, LT, LS, LJ, ST, LH, LZ, NH, LL)
CAL = {}
# Xuhui's grade decisions at approval (2026-11-09): the proposed S/A candidates were judged overrated; only Southern Tang
# Culture keeps A (both phases, no S). The others go from A to B, with a note for the Stage 3C calibration; Wuyue Economy goes to B
# in all three phases, so that the grade stays consistent across the polity.
XG = {}
for pid, y0, dim in ((LS, 930, 'cult'), (WY, 948, 'cult'), (WY, 893, 'econ'), (WY, 932, 'econ'), (WY, 948, 'econ'), (JIN, 908, 'mil')):
    sid = next((p['phase_id'] for p in d.t['phases'] if p['polity_id'] == pid and p['start'] == str(y0)), None)
    if sid is None or sid not in PH[pid]:
        continue
    i = PH[pid].index(sid)
    g_, en_, zh_ = RAT[pid][i][dim]
    assert g_ == 'A', (sid, dim, g_)
    RAT[pid][i][dim] = ('B', en_, zh_)
    XG.setdefault((pid, i), []).append(dim)
DIM_ZH = {'econ': '经济', 'cult': '文化', 'mil': '军事'}
for k, dims in XG.items():
    assert k not in CAL
    CAL[k] = (f'Xuhui (S97 approval): {" and ".join(dims)} A -> B, judged overrated; to be revisited in the Stage 3C calibration.',
              f'徐辉（S97审批）：{"、".join(DIM_ZH[x] for x in dims)}由A降为B，认为评级偏高；留待第3C阶段校准时再议。')
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        if (pid, ids.index(sid)) in CAL:
            f['note_en'], f['note_zh'] = CAL[(pid, ids.index(sid))]
        src = 'enwiki;songshi_hh' if pid == WY else ('enwiki;britannica' if pid in SRC_B else 'enwiki')
        d.set_rating(sid, source=src, rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
