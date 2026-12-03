"""S98 — S3-G01-B9: Liao, Song, Jin, Goryeo, Dali, Western Xia, with the Khamag Mongol and the Khitan and Jurchen
successor states of 1213–1233 (907–1392).
PROPOSED 2026-11-09. Report notes/sessions/2026-11-09-S98-G01-B9.md. Template: changes/S97_G01_B8.py.

Polities (12): Liao P00390, Goryeo P00392, Dali Kingdom P00411, Northern Song P00426, Western Xia P00472, Dazhong P01365,
Jin P00507, Southern Song P00519, Khamag Mongol P00522, Eastern Liao P00563, Eastern Xia P00564, Later Liao P01364.
`part` question from the summary page: Dingnan Circuit (Tangut), 881–1038 -> Western Xia's start (D2).
Rubric anchor in this batch: #3 Northern Song P00426-02 (D3).

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1) -> polity rows retired.

Switches (recommendation first; every combination tested, see the report):
  D1 Start of the Liao:
      'a' 907, Abaoji's election as khagan of the Khitan (Britannica's date, 907–1125). The imperial title of 916 is an
          elevation of title without a new state form (R1 v1.19), so a phase boundary, and the change from tribal
          confederation to autocratic monarchy is recorded as a government-type row (Ph2 a).
    | 'b' 916, Abaoji's proclamation as emperor (the enwiki infobox and many Chinese historians); 907 is the nominal start.
  D2 Start of Western Xia (summary page: Dingnan Circuit `part` question):
      'a' 982, Li Jiqian's refusal to give up the Dingnan Circuit when Li Jipeng surrendered it to Song (Cambridge History
          of China vi: the Hsia state "ca. 982–1227"; Cliopatria from 990). Liao vassal (986), King of Xia (990), recognised
          by Song as governor of Dingnan (998), Lingzhou taken (1002); the imperial title of 1038 is a phase (R1 v1.19).
          The Tuoba-Li house's Dingnan Circuit before 982 (nominal start 881) goes to the G3 test of the late-Tang
          circuits, with Zhao (Chengde) before 910 (S97 Q2).
    | 'b' 1038, Li Yuanhao's proclamation as emperor (Britannica, enwiki); 982 is the nominal start.
  D3 Northern Song phases and rubric anchor #3 (P00426-02, 998–1110):
      'a' three phases: 960–997, 997–1100, 1100–1127. P00426-02 keeps its ID (overlap ≥ 2/3, Ph9) and its anchor grades
          A C A S A A; the anchor table gets the new dates, and the welfare line drops Huizong's foundations (after 1100).
    | 'b' four phases: 960–997, 997–1067, 1067–1100 (New Policies and Yuanyou), 1100–1127. P00426-02 is deleted (overlap
          < 2/3) and anchor #3 moves to the new 997–1067 phase, whose grades are the anchor's; the rubric table is edited.

Run from the repo root:  python changes/S98_G01_B9.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S98_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}
LA = SW['D1'] == 'a'
XA = SW['D2'] == 'a'
SA3 = SW['D3'] == 'a'
d = Data('.', session='S98')
W = 'enwiki'
LIAO, GOR, DALI, NS, WX, DZ, JIN, SS, KM, EL, EX, LL = (
    'P00390', 'P00392', 'P00411', 'P00426', 'P00472', 'P01365', 'P00507', 'P00519', 'P00522', 'P00563', 'P00564', 'P01364')
ALL = (LIAO, GOR, DALI, NS, WX, DZ, JIN, SS, KM, EL, EX, LL)
MONG, YUAN, JOSEON, QARA, SILLA, LBAEK, LZHOU, NHAN, DYN, WY, ST = (
    'P00561', 'P00603', 'P00681', 'P00515', 'P00139', 'P00363', 'P00422', 'P00423', 'P00399', 'P00382', 'P00410')
L0 = 907 if LA else 916
X0 = 982 if XA else 1038

d.add_source('chc6', 'Herbert Franke and Denis Twitchett (eds.), The Cambridge History of China, vol. 6: Alien Regimes and Border States, 907–1368 (Cambridge, 1994), ch. 2, Ruth Dunnell, "The Hsi Hsia" (read through the Cambridge Core chapter summary)',
             'https://www.cambridge.org/core/product/identifier/CBO9781139054744A007/type/BOOK_PART', '2026-11-09',
             'The Hsia state (ca. 982–1227) embraced the Ordos and the Gansu corridor; a population numbering perhaps three million')

# ------------------------------------------------------------------ 1. names, founders, enwiki titles
for pid, t in [(LIAO, 'Liao dynasty'), (GOR, 'Goryeo'), (DALI, 'Dali Kingdom'), (WX, 'Western Xia'), (JIN, 'Jin dynasty (1115–1234)'),
               (KM, 'Khamag Mongol'), (EL, 'Eastern Liao'), (EX, 'Eastern Xia'), (LL, 'Later Liao')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
for pid in (NS, SS):
    d.set_polity(pid, source='enwiki', note_en='No enwiki article of its own: the period is treated in "Song dynasty", so enwiki and wikidata stay empty (S91b rule).',
                 note_zh='英文维基无此时期专条（见“宋朝”条），故enwiki与wikidata留空（S91b规则）。')
d.set_polity(DZ, source='enwiki', note_en='No enwiki article covers Dazhong as a state (it is treated in "Gao Shengtai" and "Dali Kingdom"), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基无大中国专条（见“高昇泰”“大理国”条），故enwiki与wikidata留空（S91b规则）。')
if XA:
    d.set_polity(WX, founder_en='Li Jiqian', founder_zh='李继迁', source='enwiki;chc6')
for pid, typ, en, zh, s, e, nen, nzh in [
        (LIAO, 'alternative', 'Khitan Empire', '契丹国', '', '', 'Name used in enwiki and Western scholarship', '英文维基与西方学界所用名称'),
        (LIAO, 'alternative', 'Qidan', '契丹', '', '', 'Chinese name of the Khitan, the state\'s name in 916–947 and 983–1066', '契丹之汉名，916—947年、983—1066年之国号'),
        (GOR, 'alternative', 'Koryŏ', '高丽', '', '', 'McCune–Reischauer form', '马科恩—赖肖尔式拼写'),
        (GOR, 'official', 'Goryeo', '高丽', '', '', 'The state\'s own name, taken from Goguryeo (as Gung Ye\'s state in 901)', '国号，承高句丽（弓裔901年亦用之）'),
        (DALI, 'alternative', 'Dali State', '大理国', '', '', 'The state\'s own name, in full', '国号全称'),
        (NS, 'official', 'Great Song', '大宋', 960, 1127, 'The dynasty\'s own name; "Northern" is historiographic', '朝代自称；“北”为史家所加'),
        (NS, 'alternative', 'Bei Song', '北宋', '', '', 'Pinyin form of the historiographic name', '史学名称之拼音'),
        (SS, 'official', 'Great Song', '大宋', 1127, 1279, 'The dynasty\'s own name; "Southern" is historiographic', '朝代自称；“南”为史家所加'),
        (SS, 'alternative', 'Nan Song', '南宋', '', '', 'Pinyin form of the historiographic name', '史学名称之拼音'),
        (WX, 'official', 'Great Xia', '大夏', 1038, 1227, 'The empire\'s Chinese name; in Tangut the Great State of the White and Lofty', '帝国之汉文国号；西夏文作“白高大国”'),
        (WX, 'alternative', 'Xi Xia', '西夏', '', '', 'Pinyin form; "Western" is historiographic', '拼音；“西”为史家所加'),
        (WX, 'alternative', 'Tangut Empire', '唐古特帝国', '', '', 'Name used in Western scholarship', '西方学界所用名称'),
        (JIN, 'official', 'Great Jin', '大金', 1115, 1234, 'The dynasty\'s own name ("Golden")', '朝代自称（意为“金”）'),
        (JIN, 'alternative', 'Jurchen Jin', '女真金', '', '', 'Name used in Western scholarship', '西方学界所用名称'),
        (KM, 'alternative', 'Menggu', '萌古', '', '', 'A Chinese form of the name in Jin and Song records', '金、宋文献中之译名'),
        (EL, 'official', 'Liao', '辽', 1213, 1219, 'Yelü Liuge\'s dynastic name; "Eastern" is historiographic', '耶律留哥所立国号；“东”为史家所加'),
        (LL, 'official', 'Liao', '辽', 1216, 1219, 'Yelü Sibu\'s dynastic name; "Later" is historiographic', '耶律厮不所立国号；“后”为史家所加'),
        (EX, 'official', 'Dazhen', '大真', 1215, 1217, 'Puxian Wannu\'s first name for the state, at Dongjing', '蒲鲜万奴于东京所立初名'),
        (EX, 'alternative', 'Dongzhen', '东真', '', '', 'The name used in Goryeo records', '高丽文献所用名称'),
        (DZ, 'official', 'Dazhong', '大中', 1094, 1096, 'Gao Shengtai\'s name for the state ("Great Middle")', '高昇泰所立国号')]:
    if pid == WX and s != '' and s < X0:
        s = X0
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)
for r in d.t['polity_names']:      # a legacy name range that starts before the polity under D1 b
    if r['polity_id'] == LIAO and r['start'] and int(r['start']) < L0:
        old = r['start']; r['start'] = str(L0); d._touch('polity_names')
        d._note('set_name', LIAO, f'Liao: name {r["name_en"]} start {old} -> {L0} (inside the span, S98 D1)', 'enwiki')

# ------------------------------------------------------------------ 2. spans
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')
LIAO_HEAD = {
    'a': ('From Abaoji\'s election as khagan of the Khitan (27 February 907), the first khagan from outside the Yaonian lineage in more than a century and a half, who refused to stand down at the end of his term and proclaimed himself emperor with his own era name in 916. The imperial title is an elevation of title without a new state form (R1 v1.19), so 916 is a phase boundary and the change from tribal confederation to autocratic monarchy a government-type row (S98 D1 a). Britannica dates the Liao 907–1125 and notes that Chinese historians often prefer 916. Whether the Yaonian-led Khitan confederation before 907 was a polity is a question for G3. ',
          '自耶律阿保机当选契丹可汗（907年2月27日）起；其为一个半世纪以来首位非遥辇氏可汗，任满不肯交权，916年称帝建元。称帝属封号升格而无新国家形式（R1 v1.19），故916年为阶段分界，部落联盟转为君主专制以政体行记录（S98 D1 a）。大英百科作907—1125年，并称中国史家多取916年。907年以前遥辇氏契丹联盟是否为政权，于G3检验。'),
    'b': ('From Abaoji\'s proclamation as emperor with his own era name (916; the enwiki infobox and many Chinese historians). Nominal start 907: his election as khagan of the Khitan, Britannica\'s date (S98 D1 b). ',
          '自耶律阿保机称帝建元（916年；英文维基信息框及中国史家多取此年）起。名义起始907年：当选契丹可汗，大英百科取此年（S98 D1 b）。')}[SW['D1']]
d.set_span(LIAO, 1, start=L0, source='enwiki;britannica', note_en=LIAO_HEAD[0] + 'Ends with the Jin capture of Emperor Tianzuo (26 March 1125); the Northern Liao at Nanjing (1122–1123) failed I3 (G4 record), and Yelü Dashi\'s Qara Khitai (P00515) continues the Liao lineage in Central Asia (R3). ' + T_A[0],
           note_zh=LIAO_HEAD[1] + '以金俘天祚帝（1125年3月26日）为终；南京之北辽（1122—1123年）不合I3（G4记录），耶律大石之西辽（P00515）于中亚延续辽之谱系（R3）。' + T_A[1])
d.set_span(GOR, 1, source='enwiki;britannica', note_en='From Wang Geon\'s coup against Gung Ye and enthronement (25 July 918); the capital moved from Cheorwon to Gaegyeong (919); Silla surrendered (935) and Later Baekje fell (936). Britannica dates the dynasty from 935, when it ruled the whole peninsula. Ends at the Yuan dependency (1270), a dependency gap (span 2). ' + T_A[0],
           note_zh='自王建推翻弓裔、即位（918年7月25日）起；919年自铁原迁都开京；新罗来降（935年），后百济亡（936年）。大英百科以统一半岛之935年为始。以依附元朝（1270年）为终，为依附中断（见第二段）。' + T_A[1])
g2 = next(s for s in d.spans(GOR) if s['span_no'] == '2')
d.set_span(GOR, 2, source='enwiki;britannica', note_en=g2['note_en'].rstrip('.') + '. Ends when Yi Seong-gye, master of the court since the Wihwado retreat (1388), deposed Gongyang and took the throne (1392; Joseon, P00681).',
           note_zh=(g2['note_zh'] or '经依附中断（1270—1356年：元朝之依附国）后，恭愍王恢复完全独立（1356年；§3.3a）。') + '以威化岛回军（1388年）后掌控朝廷之李成桂废恭让王、自立（1392年；朝鲜，P00681）为终。')
d.set_span(DALI, 1, source='enwiki;britannica', note_en='From Duan Siping\'s victory over Yang Ganzhen and proclamation at Dali (937). A tributary of Song from 982 in name only (enwiki: essentially an independent state). Ends when the chancellor Gao Shengtai took the throne (1094; Dazhong, P01365). ' + T_A[0],
           note_zh='自段思平破杨干贞、于大理立国（937年）起。982年起名义上向宋朝贡（英文维基：实为独立国家）。以相国高昇泰篡位（1094年；大中，P01365）为终。' + T_A[1])
d.set_span(DALI, 2, source='enwiki;britannica', note_en='After a gap (1094–1096: Gao Shengtai\'s Dazhong regime), Duan Zhengchun restored the Duan house and the Dali title (1096; §3.3); the Gao chancellors, Dukes of the Central State, held real power to the end ("Later Dali"). Ends with the Mongol conquest: Kublai took Dali (1253; Britannica\'s end) and Duan Xingzhi was captured at Shanchan (1254). Nominally continued: the Duan served the Mongols as Maharajas of Dali until the Ming conquest (1382; I2).',
           note_zh='经中断（1094—1096年：高昇泰之大中）后，段正淳复立段氏、恢复大理国号（1096年；§3.3）；高氏世为相国（中国公），实掌国政至亡（“后理”）。以蒙古征服为终：忽必烈克大理（1253年；大英百科之终年），段兴智于鄯阐被擒（1254年）。名义延续：段氏为蒙古之大理总管（摩诃罗嵯），至明军平滇（1382年；I2）。')
d.set_span(NS, 1, source='enwiki;britannica', note_en='From the Chenqiao mutiny, when Zhao Kuangyin took the throne from Later Zhou (960), to the Jingkang incident: the Jin took Kaifeng and carried off Huizong and Qinzong (1127). Zhao Gou re-founded the dynasty in the south (Southern Song, P00519; R3). ' + T_A[0],
           note_zh='自陈桥兵变赵匡胤代后周（960年）起，至靖康之变金军攻陷开封、掳徽钦二帝（1127年）止。赵构于南方重建宋室（南宋，P00519；R3）。' + T_A[1])
d.set_span(SS, 1, source='enwiki;britannica', note_en='From Zhao Gou\'s enthronement at Yingtian (Shangqiu) (12 June 1127); capital at Lin\'an (Hangzhou) from 1138. Ends at the Battle of Yamen (1279): after Lin\'an surrendered (1276), the loyalist courts of Duanzong and Zhao Bing still held parts of Fujian and Guangdong (losing the capital while holding territory is not a gap, §3.3a). ' + T_A[0],
           note_zh='自赵构于应天府（商丘）即位（1127年6月12日）起；1138年定都临安（杭州）。以崖山海战（1279年）为终：临安投降（1276年）后，端宗、赵昺之流亡朝廷仍据闽、粤部分地区（失都城而仍有领土者不为中断，§3.3a）。' + T_A[1])
d.set_span(JIN, 1, source='enwiki;britannica', note_en='From Aguda\'s proclamation as emperor of the Great Jin (1115), after his rising against the Liao (1114). The Jin conquered the Liao (1125) and northern Song China (1127); moved the capital from Huining to Zhongdu (1153) and, under Mongol pressure, to Kaifeng (1214). Ends with the fall of Caizhou to the Mongols and Song (1234). ' + T_A[0],
           note_zh='自完颜阿骨打起兵反辽（1114年）后称帝建大金（1115年）起。金灭辽（1125年）、取宋之北方（1127年）；1153年自会宁迁都中都，迫于蒙古于1214年迁汴京。以蔡州为蒙、宋联军攻破（1234年）为终。' + T_A[1])
WX_HEAD = {
    'a': ('From 982, when Li Jiqian refused to give up the Dingnan Circuit after his cousin Li Jipeng surrendered it to Song, and led the Tangut tribes against Song from the Ordos. With Liao support (vassal 986, King of Xia 990) he forced Song to recognise him as governor of Dingnan (998) and took Lingzhou (1002); his grandson Li Yuanhao proclaimed the empire of Great Xia (1038), an elevation of title without a new state form (R1 v1.19), so a phase boundary (S98 D2 a). The Cambridge History of China dates the Xia state ca. 982–1227; Cliopatria starts it in 990; Britannica gives 1038–1227. Nominal start 881: the Tuoba-Li house held the Dingnan Circuit from Tuoba Sigong; whether the late-Tang circuits count before their kingdoms is tested in G3 (with Zhao (Chengde) before 910, S97 Q2). ',
          '自982年李继捧以定难军降宋、其族弟李继迁拒不归附、率党项诸部据鄂尔多斯抗宋起。得辽支持（986年称臣，990年封夏国王），迫宋授以定难军节度使（998年），取灵州（1002年）；其孙李元昊称帝建大夏（1038年），属封号升格而无新国家形式（R1 v1.19），为阶段分界（S98 D2 a）。《剑桥中国史》作约982—1227年；Cliopatria始于990年；大英百科作1038—1227年。名义起始881年：拓跋（李）氏自拓跋思恭据定难军；唐末藩镇于称王之前是否计入，于G3检验（与成德赵国910年以前同，S97 Q2）。'),
    'b': ('From Li Yuanhao\'s proclamation as emperor of Great Xia (10 November 1038; Britannica 1038–1227). Nominal start 982: Li Jiqian\'s refusal to surrender the Dingnan Circuit to Song (the Cambridge History of China dates the Xia state ca. 982–1227; S98 D2 b). ',
          '自李元昊称帝建大夏（1038年11月10日；大英百科作1038—1227年）起。名义起始982年：李继迁拒绝以定难军归宋（《剑桥中国史》作约982—1227年；S98 D2 b）。')}[SW['D2']]
d.set_span(WX, 1, start=X0, source='enwiki;britannica;chc6', certainty='probable' if XA else '', note_en=WX_HEAD[0] + 'A vassal of the Jin from 1124 and of the Mongols from 1210 in name, with its own army and succession (I1). Ends when the last emperor, Li Xian, surrendered at Zhongxing and was executed (1227). ' + T_A[0],
           note_zh=WX_HEAD[1] + '1124年起名义臣属金，1210年起名义臣属蒙古，自有军队与继承（I1）。以末帝李睍于中兴府出降被杀（1227年）为终。' + T_A[1])
d.set_span(KM, 1, source='enwiki;britannica', note_en='From the election of Khabul Khan (c. 1130/1131; enwiki: 1120s/1130s), the first recorded khan of the "Whole Mongols", who fought off the Jin (1135–1147); no khan was elected after Hotula (c. 1160), and Yesügei\'s leadership ended with his death (1171), when the confederation broke up. Some scholars doubt a state of this name; Britannica (history of Mongolia) names the "All the Mongols" whom the Jin opposed by favouring the Tatars. Evidence tier A (I4 v1.24): first contemporary record in the 1140s (Jin and Song reports of the war with the Menggu, as summarised in enwiki); the khans\' dates come from the Secret History and Rashid al-Din, written later.',
           note_zh='自合不勒当选为汗（约1130/1131年；英文维基作1120年代或1130年代）起，其为“全体蒙古”首位有记载之汗，曾击退金军（1135—1147年）；忽图剌（约1160年）之后未再推举可汗，也速该之领导以其卒（1171年）而终，联盟瓦解。部分学者怀疑此国之存在；大英百科（蒙古史）提及金朝扶植塔塔儿以对抗之“全体蒙古”。证据等级A（I4 v1.24）：最早同时代记载为1140年代（金、宋关于与萌古交战之记载，据英文维基转述）；诸汗年代出自较晚之《蒙古秘史》与拉施特。')
k2 = next(s for s in d.spans(KM) if s['span_no'] == '2')
d.set_span(KM, 2, source='enwiki;britannica', note_en=k2['note_en'].rstrip('.') + '. He defeated the Tatars (1202), the Kereit (1203) and the Naiman (1204). Ends with the kurultai of 1206 that proclaimed him Chinggis Khan of the Yeke Mongol Ulus with a new military and court order (the decimal army, the imperial guard and, by tradition, the Yassa): a new polity, the Mongol Empire (P00561; R1 v1.19 (c)).',
           note_zh=(k2['note_zh'] or '经中断（1171—1189年：也速该卒后联盟瓦解）后，其子铁木真被推举为汗（1189年）：同一家族、同一称号（§3.3）。') + '先后击败塔塔儿（1202年）、克烈（1203年）与乃蛮（1204年）。以1206年忽里勒台尊其为成吉思汗、建大蒙古国，并立新军政制度（千户制、怯薛及相传之大札撒）为终：为新政权蒙古帝国（P00561；R1 v1.19 (c)）。')
d.set_span(EL, 1, source='enwiki', note_en='From Yelü Liuge\'s proclamation as King of Liao (1213), after his rising against the Jin (1212), with his capital at Xianping (Kaiyuan). He allied himself with Genghis Khan from the start and refused the imperial title (1215), keeping his own army and succession (I2 T3: a state that existed and allied itself with a patron passes). Ends after the defeat of Later Liao (1219), when the kingdom became a Mongol vassal whose heirs lived at the Mongol court (I2); nominally continued until 1269. ' + T_A[0] + WO[0],
           note_zh='自耶律留哥起兵反金（1212年）后称辽王（1213年）起，都咸平（开原）。自始即与成吉思汗结盟，拒绝称帝（1215年），自有军队与继承（I2 T3：已存在之国家与庇护者结盟者计入）。以后辽覆灭（1219年）后沦为蒙古附庸、嗣君居于蒙古宫廷（I2）为终；名义延续至1269年。' + T_A[1] + WO[1])
d.set_span(LL, 1, source='enwiki', note_en='From Yelü Sibu\'s proclamation as emperor (1216), breaking with his brother Liuge\'s pro-Mongol Eastern Liao, to the suicide of Yelü Hanshe at Gangdong in Goryeo, besieged by Mongol, Eastern Liao and Goryeo forces (1219). ' + T_A[0] + WO[0],
           note_zh='自耶律厮不称帝（1216年）、与其兄留哥之亲蒙东辽决裂起，至耶律喊舍于高丽江东城为蒙古、东辽、高丽联军所围而自杀（1219年）止。' + T_A[1] + WO[1])
d.set_span(EX, 1, source='enwiki', note_en='From Puxian Wannu\'s rising against the Jin and proclamation of Dazhen at Dongjing (Liaoyang) (1215); he moved to the Tumen basin and named the state Eastern Xia, with its capital Nanjing near Yanji (1217). A Mongol vassal in name, with revolts (1217, 1222); ends when Güyük took its capitals and executed Wannu (1233). ' + T_A[0] + WO[0],
           note_zh='自蒲鲜万奴叛金、于东京（辽阳）建大真（1215年）起；1217年移据图们江流域，改国号东夏，都南京（今延吉附近）。名义臣属蒙古而屡叛（1217、1222年）；以贵由攻破其诸都、斩万奴（1233年）为终。' + T_A[1] + WO[1])
d.set_span(DZ, 1, source='enwiki;britannica', note_en='From the chancellor Gao Shengtai\'s seizure of the Dali throne (1094), when he renamed the state Dazhong, to his death (1096), when his son Gao Taiming returned the throne to the Duan (Dali, P00411, span 2). Britannica calls the state of 1094–1253 Houli (Later Dali). Kept as a polity of its own (Stage 2: R2, a different house, with the gap in Dali\'s span). ' + T_A[0],
           note_zh='自相国高昇泰篡大理之位、改国号大中（1094年）起，至其卒（1096年）、其子高泰明还政段氏（大理，P00411，第二段）止。大英百科称1094—1253年之国为后理。作为独立政权保留（第二阶段：R2，异姓，大理之段间留中断）。' + T_A[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source='enwiki')
LIAO_PH = ([P(907, 916, 'Abaoji as khagan of the Khitan', '阿保机为契丹可汗', 'From Abaoji\'s election as khagan (907): wars on the Xi, Shiwei and Jurchen, Chinese settlements in the Khitan lands and the revolts of his brothers (911–913).',
              '自阿保机当选可汗（907年）起：征伐奚、室韦、女真，于契丹之地安置汉人，诸弟屡叛（911—913年）。')] if LA else []) + [
    P(916, 947, 'Abaoji and Taizong', '太祖、太宗时期', ('From Abaoji\'s proclamation as emperor (916)' if LA else 'From Abaoji\'s proclamation as emperor (916), the start of the span') + ': the Khitan scripts, the conquest of Balhae (926), the Sixteen Prefectures (938) and the capture of Kaifeng (947).',
      '自阿保机称帝（916年）起：创制契丹文字，灭渤海（926年），得燕云十六州（938年），入开封（947年）。'),
    P(947, 982, 'Shizong to Jingzong', '世宗至景宗时期', 'From the accession of Shizong (947): the dual administration of northern and southern chancelleries, three emperors of whom two were murdered, and the wars with Later Zhou and Song (959, 979).',
      '自世宗即位（947年）起：南北面官双轨行政，三帝之中二帝遇弑，与后周、宋交战（959、979年）。'),
    P(982, 1031, 'Reign of Shengzong', '圣宗时期', 'From the accession of Shengzong (982), with Empress Dowager Chengtian regent until 1009: victories over Song, the Treaty of Chanyuan (1005) and the wars with Goryeo (993–1019).',
      '自圣宗即位（982年）起，承天太后摄政至1009年：屡败宋军，澶渊之盟（1005年），与高丽交战（993—1019年）。'),
    P(1031, 1101, 'Xingzong and Daozong', '兴宗、道宗时期', 'From the accession of Xingzong (1031): higher Song payments (1042), the wars with Western Xia (1044, 1049), the Liao Tripitaka and the Yelü Yixin affair (1075–1077).',
      '自兴宗即位（1031年）起：宋增岁币（1042年），与西夏交战（1044、1049年），刻印辽藏，耶律乙辛之乱（1075—1077年）。'),
    P(1101, 1125, 'Reign of Tianzuo', '天祚帝时期', 'From the accession of Tianzuo (1101): the Jurchen rising (1114), the loss of the five capitals (1116–1122) and the emperor\'s capture (1125).',
      '自天祚帝即位（1101年）起：女真起兵（1114年），五京相继失陷（1116—1122年），天祚帝被俘（1125年）。')]
rp(LIAO, LIAO_PH)
rp(GOR, [P(918, 981, 'Taejo to Gyeongjong', '太祖至景宗时期', 'From Wang Geon\'s accession (918): the unification of the Later Three Kingdoms (936), Gwangjong\'s slave review (956) and first civil examinations (958).',
            '自王建即位（918年）起：统一后三国（936年），光宗奴婢按检法（956年）与首开科举（958年）。'),
         P(981, 1046, 'Seongjong to Jeongjong', '成宗至靖宗时期', 'From the accession of Seongjong (981): the Confucian administration of twelve provinces, the wars with the Liao (993–1019) and the Cheolli Jangseong wall (1033–1044).',
           '自成宗即位（981年）起：以儒家制度设十二牧，与辽交战（993—1019年），筑千里长城（1033—1044年）。'),
         P(1046, 1170, 'Munjong to Uijong', '文宗至毅宗时期', 'From the accession of Munjong (1046): the aristocratic civil order, Yi Ja-gyeom\'s revolt (1126) and Myocheong\'s rebellion (1135), and nominal vassalage to the Jin (1126).',
           '自文宗即位（1046年）起：门阀文官体制，李资谦之乱（1126年），妙清之乱（1135年），名义臣属金（1126年）。'),
         P(1170, 1196, 'Early military rule', '武臣政权前期', 'From the military coup of 1170: generals ruled through Myeongjong and killed one another in turn; slave and peasant revolts.',
           '自1170年武臣政变起：诸将挟明宗执政，相互残杀；奴婢与农民起义。'),
         P(1196, 1232, 'Choe Chung-heon and Choe U', '崔忠献与崔瑀', 'From Choe Chung-heon\'s coup (1196): the Choe house\'s hereditary dictatorship, which made and unmade kings, until the first Mongol invasion (1231).',
           '自崔忠献政变（1196年）起：崔氏世袭专政，废立国王，至蒙古首次入侵（1231年）。'),
         P(1232, 1270, 'The Ganghwa court and the Mongol wars', '江华岛朝廷与抗蒙战争', 'From the move of the court to Ganghwa Island (1232): six Mongol invasions, the carving of the Tripitaka Koreana, the fall of the Choe (1258) and submission to the Mongols (1259).',
           '自朝廷迁江华岛（1232年）起：蒙古六次入侵，雕刻高丽大藏经，崔氏覆灭（1258年），向蒙古称臣（1259年）。'),
         P(1356, 1388, 'Gongmin and U', '恭愍王与辛禑', 'From Gongmin\'s break with the Yuan (1356): the recovery of the north-east, the Red Turban invasions (1359, 1361), Sin Don\'s reforms and the Japanese pirates.',
           '自恭愍王反元（1356年）起：收复东北，红巾军入侵（1359、1361年），辛旽改革，倭寇侵扰。'),
         P(1388, 1392, 'Yi Seong-gye\'s ascendancy', '李成桂掌权', 'Short phase: a mandatory boundary (dual rule, Ph2 a). From the Wihwado retreat (1388): Yi Seong-gye deposed U and Chang, carried out the land reform (1391) and took the throne (1392).',
           '短阶段：强制分界（二元统治，Ph2 a）。自威化岛回军（1388年）起：李成桂废禑、昌二王，行科田法（1391年），终自立（1392年）。')])
rp(DALI, [P(937, 1080, 'Duan Siping to Duan Lianyi', '段思平至段廉义时期', 'From Duan Siping\'s founding (937): the eight prefectures and the Buddhist kingship of the Erhai region, tribute to Song from 982.',
             '自段思平立国（937年）起：设八府，洱海地区之佛教王权，982年起向宋朝贡。'),
          P(1080, 1094, 'The Gao ascendancy', '高氏崛起', 'From Yang Yizhen\'s murder of Duan Lianyi (1080) and the restoration of Duan Shouhui by Gao Zhisheng: the Gao chancellors controlled the court until Gao Shengtai took the throne (1094).',
           '自杨义贞弑段廉义（1080年）、高智昇复立段寿辉起：高氏相国掌控朝政，至高昇泰篡位（1094年）。'),
          P(1096, 1172, 'Later Dali: Duan Zhengchun to Duan Zhengxing', '后理：段正淳至段正兴时期', 'From the restoration of the Duan (1096): kings in name under the Gao chancellors, Song recognition (1117) and the horse markets with Southern Song.',
           '自段氏复位（1096年）起：高氏相国当政、段氏为名义国王，宋册封（1117年），与南宋开马市。'),
          P(1172, 1254, 'Duan Zhixing to the Mongol conquest', '段智兴至蒙古征服', 'From the accession of Duan Zhixing (1172): the Long Roll of Buddhist Images, the feuds of the Gao branches, and Kublai\'s conquest (1253–1254).',
           '自段智兴即位（1172年）起：《张胜温画梵像》，高氏诸支相争，忽必烈征服（1253—1254年）。')])
rp(DZ, [P(1094, 1096, 'Reign of Gao Shengtai', '高昇泰时期', 'From Gao Shengtai\'s seizure of the throne (1094) to his death (1096).', '自高昇泰篡位（1094年）起，至其卒（1096年）。')])
NS_PH = [P(960, 997, 'Taizu and Taizong', '太祖、太宗时期', 'From the Chenqiao mutiny (960): the conquest of the southern states (963–979) and Northern Han (979), the defeats by the Liao (979, 986) and civil rule over the generals.',
           '自陈桥兵变（960年）起：平南方诸国（963—979年）与北汉（979年），两败于辽（979、986年），以文制武。')]
if SA3:
    NS_PH += [P(997, 1100, 'Zhenzong to Zhezong', '真宗至哲宗时期', 'From the accession of Zhenzong (997): the Treaty of Chanyuan (1005), the war with Western Xia (1040–1044), the Qingli reforms (1043), Wang Anshi\'s New Policies (1069) and the Yuanyou reversal (1085).',
                '自真宗即位（997年）起：澶渊之盟（1005年），宋夏战争（1040—1044年），庆历新政（1043年），王安石变法（1069年），元祐更化（1085年）。')]
else:
    NS_PH += [P(997, 1067, 'Zhenzong to Yingzong', '真宗至英宗时期', 'From the accession of Zhenzong (997): the Treaty of Chanyuan (1005), the first state paper money (1024), the war with Western Xia (1040–1044) and the Qingli reforms (1043).',
                '自真宗即位（997年）起：澶渊之盟（1005年），首发官交子（1024年），宋夏战争（1040—1044年），庆历新政（1043年）。'),
              P(1067, 1100, 'New Policies and Yuanyou', '熙丰变法与元祐更化', 'From the accession of Shenzong (1067): Wang Anshi\'s New Policies (1069), the failed offensive against Western Xia (1081–1082) and the Yuanyou reversal under Empress Dowager Gao (1085–1093).',
                '自神宗即位（1067年）起：王安石变法（1069年），攻西夏失利（1081—1082年），高太后主政之元祐更化（1085—1093年）。')]
NS_PH += [P(1100, 1127, 'Huizong and Qinzong', '徽宗、钦宗时期', 'From the accession of Huizong (1100): Cai Jing\'s ministry, the court painting academy, the Alliance Conducted at Sea with the Jin (1120), Fang La\'s rising (1120) and the Jingkang incident (1125–1127).',
            '自徽宗即位（1100年）起：蔡京当政，宫廷画院，与金海上之盟（1120年），方腊起义（1120年），靖康之变（1125—1127年）。')]
rp(NS, NS_PH)
rp(SS, [P(1127, 1162, 'Reign of Gaozong', '高宗时期', 'From Zhao Gou\'s enthronement (1127): flight to the south, the Jin invasions, Yue Fei\'s campaigns, the Treaty of Shaoxing (1142) under Qin Hui and the victory at Caishi (1161).',
           '自赵构即位（1127年）起：南渡，金军南侵，岳飞北伐，秦桧主持之绍兴和议（1142年），采石之捷（1161年）。'),
        P(1162, 1234, 'Xiaozong to the fall of Jin', '孝宗至金亡', 'From the accession of Xiaozong (1162): the Longxing peace (1165), Zhu Xi\'s Neo-Confucianism, Han Tuozhou\'s war (1206–1208) and Shi Miyuan\'s chancellorship.',
           '自孝宗即位（1162年）起：隆兴和议（1165年），朱熹理学，韩侂胄北伐（1206—1208年），史弥远当政。'),
        P(1234, 1276, 'Wars with the Mongols', '宋蒙战争', 'From the attempt to recover Kaifeng and Luoyang after the fall of Jin (1234): four decades of war with the Mongols, the defence of Diaoyu (1259), Jia Sidao\'s ministry and the fall of Xiangyang (1273).',
           '自金亡后端平入洛（1234年）起：宋蒙战争四十余年，钓鱼城之守（1259年），贾似道当政，襄阳陷落（1273年）。'),
        P(1276, 1279, 'The loyalist courts', '流亡朝廷', 'Short phase: the capital surrendered (1276) and the court survived in the south-east as a government on the move until Yamen (1279), a period of its own in historiography.',
           '短阶段：临安投降（1276年）后，朝廷流亡东南，至崖山（1279年）；史家视为独立时期。')])
rp(JIN, [P(1115, 1135, 'Aguda and Wuqimai', '太祖、太宗时期', 'From Aguda\'s proclamation (1115): the conquest of the Liao (1125) and of northern Song China (1125–1127), with the Jurchen council of chiefs and the mengan-mouke units.',
            '自阿骨打称帝（1115年）起：灭辽（1125年），取宋之北方（1125—1127年），行勃极烈制与猛安谋克。'),
         P(1135, 1161, 'Xizong and Hailing', '熙宗与海陵王时期', 'From the accession of Xizong (1135): the Tianjuan reforms (1138), the Treaty of Shaoxing (1142), Hailing\'s move to Zhongdu (1153) and his invasion of Song (1161).',
            '自熙宗即位（1135年）起：天眷改制（1138年），绍兴和议（1142年），海陵王迁都中都（1153年），南侵宋（1161年）。'),
         P(1161, 1211, 'Shizong and Zhangzong', '世宗、章宗时期', 'From the accession of Shizong (1161): the Longxing peace (1165), the census of 1207 and the defeat of Han Tuozhou\'s invasion (1206–1208).',
            '自世宗即位（1161年）起：隆兴和议（1165年），1207年户口统计，击退韩侂胄北伐（1206—1208年）。'),
         P(1211, 1234, 'The Mongol wars', '蒙金战争', 'From the Battle of Yehuling (1211): the loss of the north, the move to Kaifeng (1214), the war with Song (1217–1224) and the fall of Caizhou (1234).',
            '自野狐岭之战（1211年）起：北方沦陷，迁都汴京（1214年），与宋交战（1217—1224年），蔡州陷落（1234年）。')])
WX_PH = ([P(982, 1038, 'Li Jiqian, Li Deming and Yuanhao', '李继迁、李德明与元昊', 'From Li Jiqian\'s revolt (982): the war with Song in the Ordos, Liao vassalage (986), Lingzhou (1002), the conquest of the Hexi corridor under Li Deming and Yuanhao, and the Tangut script (1036).',
            '自李继迁起兵（982年）起：于鄂尔多斯抗宋，臣辽（986年），取灵州（1002年），李德明、元昊取河西走廊，创制西夏文字（1036年）。')] if XA else []) + [
    P(1038, 1048, 'Reign of Yuanhao as emperor', '元昊称帝时期', ('From Yuanhao\'s proclamation as emperor (1038)' if XA else 'From Yuanhao\'s proclamation as emperor (1038), the start of the span') + ': victories over Song (1040–1042) and Liao (1044) and the peace of 1044 with Song payments.',
      '自元昊称帝（1038年）起：屡败宋军（1040—1042年）与辽军（1044年），1044年宋夏和议，宋岁赐银绢。'),
    P(1048, 1099, 'The regency period', '母党摄政时期', 'From the accession of the infant Yizong (1048): three child emperors under the Mozang and Liang consort clans, the Song offensives (1081–1082) and the loss of Pingxia (1097–1099).',
      '自幼主毅宗即位（1048年）起：三朝幼主，没藏、梁氏母党专政，宋军进攻（1081—1082年），失平夏城（1097—1099年）。'),
    P(1099, 1209, 'Chongzong to Huanzong', '崇宗至桓宗时期', 'From Chongzong\'s personal rule after the Pingxia war (1099): Jin vassalage (1124), Renzong\'s schools and law code, the Kokonor conquest (1136) and Xiangzong\'s coup (1206).',
      '自平夏之战后崇宗亲政（1099年）起：臣金（1124年），仁宗兴学、颁律令，取青海（1136年），襄宗政变（1206年）。'),
    P(1209, 1227, 'The Mongol wars', '蒙夏战争', 'From the Mongol siege of Zhongxing (1209–1210): submission to Genghis Khan (1210), the war with Jin (1214–1224) and the Mongol conquest (1226–1227).',
      '自蒙古围中兴府（1209—1210年）起：臣服成吉思汗（1210年），与金交战（1214—1224年），蒙古灭夏（1226—1227年）。')]
rp(WX, WX_PH)
rp(KM, [P(1131, 1160, 'Khabul, Ambaghai and Hotula', '合不勒、俺巴孩、忽图剌三汗', 'From the election of Khabul Khan (c. 1131): wars with the Jin (1135–1147) and the Tatars; Ambaghai handed to the Jin and executed (c. 1156).',
           '自合不勒当选为汗（约1131年）起：与金（1135—1147年）、塔塔儿交战；俺巴孩被执送金廷处死（约1156年）。'),
        P(1160, 1171, 'Yesügei without a khan', '也速该时期（无汗）', 'From the death of Hotula Khan (c. 1160): no khan was elected; Yesügei of the Kiyat led the Mongols until the Tatars poisoned him (1171).',
           '自忽图剌汗卒（约1160年）起：未再推举可汗；乞颜部也速该统领蒙古，至为塔塔儿所毒杀（1171年）。'),
        P(1189, 1206, 'Temüjin as khan', '铁木真为汗', 'From Temüjin\'s election as khan (c. 1189): wars with Jamukha, the Tatars (1202), the Kereit (1203) and the Naiman (1204), and the decimal army.',
           '自铁木真被推举为汗（约1189年）起：与札木合、塔塔儿（1202年）、克烈（1203年）、乃蛮（1204年）交战，建千户制。')])
rp(EL, [P(1213, 1219, 'Reign of Yelü Liuge', '耶律留哥时期', 'From Yelü Liuge\'s proclamation (1213): the alliance with the Mongols, the capture of Dongjing (1215), the split of Later Liao (1216) and its defeat (1219).',
           '自耶律留哥称王（1213年）起：与蒙古结盟，取东京（1215年），后辽分裂（1216年）及其覆灭（1219年）。')])
rp(LL, [P(1216, 1219, 'Yelü Sibu to Yelü Hanshe', '耶律厮不至耶律喊舍', 'From Yelü Sibu\'s proclamation (1216): four rulers in three years, the flight into Goryeo (1217–1218) and the siege of Gangdong (1219).',
           '自耶律厮不称帝（1216年）起：三年四易其主，逃入高丽（1217—1218年），江东城之围（1219年）。')])
rp(EX, [P(1215, 1233, 'Reign of Puxian Wannu', '蒲鲜万奴时期', 'From Puxian Wannu\'s proclamation at Dongjing (1215): the move to the Tumen basin (1217), raids on Goryeo, revolts against the Mongols (1217, 1222) and the Mongol conquest (1233).',
           '自蒲鲜万奴于东京称王（1215年）起：移据图们江流域（1217年），侵扰高丽，两叛蒙古（1217、1222年），为蒙古所灭（1233年）。')])

# ------------------------------------------------------------------ 4. RULERS (enwiki dynasty and ruler articles through search extracts; Britannica for the
#     founders and the dynasty dates; Cambridge History of China vi for Li Jiqian's start)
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
def ok(rid, src='enwiki'):
    R(rid, source=src, reason='checked against the enwiki ruler list')
EMP, KING, WANG, KHAN, KHAGAN, DOW, REG, MIL, CHIEF = ('title.emperor', 'title.king', 'title.king_wang', 'title.khan', 'title.khagan',
                                                      'title.empress_regent_shezhenghuangtaihou', 'title.regent_shezheng', 'title.military_dictator', 'title.chieftain')

# Liao
if LA:
    add(LIAO, 'Yelü Abaoji', '耶律阿保机', 907, 916, title=KHAGAN, alt_en='Emperor Taizu of Liao', alt_zh='辽太祖', src='enwiki;britannica',
        nen='Elected khagan of the Khitan (27 February 907); refused to stand down and put down his brothers\' revolts (911–913)', nzh='907年2月27日当选契丹可汗；不肯交权，平诸弟之乱（911—913年）')
R('R006818', source='enwiki;britannica'); note('R006818', 'Proclaimed emperor with his own era name (916); conquered Balhae and died on the way back (6 September 926)', '916年称帝建元；灭渤海，归途中卒（926年9月6日）')
add(LIAO, 'Shulü Ping', '述律平', 926, 927, title=DOW, role='regent', alt_en='Empress Dowager Yingtian', alt_zh='应天皇太后',
    nen='Abaoji\'s widow; ruled after his death and set her second son Deguang on the throne instead of the heir Bei (927)', nzh='阿保机遗孀；阿保机卒后主政，舍太子倍而立次子德光（927年）')
R('R006819', start=927, reason='enthroned 11 December 927 (enwiki Emperor Taizong of Liao); Shulü Ping ruled in 926–927')
note('R006819', 'Gained the Sixteen Prefectures (938), took Kaifeng (947) and died on the way north (18 May 947)', '得燕云十六州（938年），入开封（947年），北归途中卒（947年5月18日）')
R('R006820'); note('R006820', 'Killed by the rebel Yelü Chage (951)', '为叛臣耶律察割所弑（951年）')
R('R006821'); note('R006821', 'Murdered by his attendants (969)', '为近侍所弑（969年）')
ok('R006822')
R('R006823'); note('R006823', 'Personal rule from his mother\'s death (1009); Treaty of Chanyuan (1005)', '母后卒后亲政（1009年）；澶渊之盟（1005年）')
add(LIAO, 'Xiao Chuo', '萧绰', 982, 1009, title=DOW, role='regent', alt_en='Empress Dowager Chengtian', alt_zh='承天皇太后', src='enwiki;britannica',
    nen='Regent for her son Shengzong with Han Derang until her death (1009); led the campaign that ended in the Treaty of Chanyuan', nzh='与韩德让共辅其子圣宗，至卒（1009年）；亲征至澶渊之盟')
ok('R006824')
add(LIAO, 'Xiao Noujin', '萧耨斤', 1031, 1034, title=DOW, role='regent', alt_en='Empress Dowager Qin\'ai', alt_zh='钦哀皇太后', cert='probable',
    nen='Xingzong\'s mother; seized power on his accession and was banished after her plot to depose him (1034)', nzh='兴宗生母；兴宗即位后专权，谋废立事败被逐（1034年）')
R('R006825'); note('R006825', 'Had his heir killed in the Yelü Yixin affair (1077)', '耶律乙辛之乱中太子被害（1077年）')
R('R006826', source='enwiki;britannica'); note('R006826', 'Fled before the Jin from 1122; captured (26 March 1125)', '1122年起避金流亡；1125年3月26日被俘')

# Goryeo (Revised Romanisation, S92b rule; personal names as in the enwiki king articles)
ok('R006831', 'enwiki;britannica'); ok('R006832')
R('R006833', start=945, reason='reigned 945–949 (enwiki list of Goryeo monarchs)')
for rid in ('R006834', 'R006835', 'R006836'):
    ok(rid)
ren('R006837', name_zh='王诵', why='personal name 王誦 (Wang Song), simplified 王诵, not 王讼')
ok('R006837')
R('R006838', start=1009, reason='Mokjong deposed by Gang Jo (1009); Hyeonjong reigned 1009–1031 (enwiki)')
ok('R006839')
R('R006840', start=1034, reason='reigned 1034–1046 (enwiki list)')
for rid in ('R006841', 'R006842', 'R006843', 'R006844', 'R006845', 'R006846'):
    ok(rid)
R('R006847', start=1122, reason='Yejong died 1122; Injong reigned 1122–1146 (enwiki)')
ok('R006848'); ok('R006850'); ok('R006853'); ok('R006855')
ren('R006856', name_en='Wang O', alt_name_en='Gangjong of Goryeo', why='personal name Wang O (王祦) per enwiki Gangjong of Goryeo; Wang Suk was an earlier name')
R('R006856'); note('R006856', 'Also named Wang Suk; placed on the throne by Choe Chung-heon (1211)', '又名王璹；崔忠献所立（1211年）')
ren('R006857', name_en='Wang Cheol', alt_name_en='Gojong of Goryeo', why='personal name Wang Cheol per enwiki Gojong of Goryeo (born Wang Jil)')
R('R006857'); note('R006857', 'Reigned through the Mongol invasions from Ganghwa (1232–1259)', '蒙古入侵期间于江华岛在位（1232—1259年）')
ren('R006863', name_en='Wang Sik', alt_name_en='Wonjong of Goryeo', why='personal name Wang Sik (王禃) per enwiki Wonjong of Goryeo')
R('R006863'); note('R006863', 'Reigned 1260–1274; the row ends with the span (Yuan dependency from 1270)', '在位1260—1274年；本行止于本段之终（1270年起依附元朝）')
add(GOR, 'Yi Uibang', '李义方', 1170, 1174, title=MIL, role='effective_ruler', alt_en='Yi Ŭi-bang', alt_zh='李义方',
    nen='Led the coup of 1170 with Jeong Jungbu, deposed Uijong and ruled through Myeongjong; killed by Jeong\'s son (1174)', nzh='与郑仲夫发动1170年政变，废毅宗，挟明宗执政；为郑仲夫之子所杀（1174年）')
R('R006849', start=1174, reason='sole military ruler 1174–1179 after Yi Uibang (enwiki Goryeo military regime)')
note('R006849', 'Co-leader of the coup of 1170; killed by Gyeong Daeseung (1179)', '1170年政变首领之一；为庆大升所杀（1179年）')
ok('R006851'); ok('R006852')
R('R006854', start=1196, reason='killed Yi Uimin and took power in 1196 (enwiki Goryeo military regime)')
note('R006854', 'Founded the hereditary Choe dictatorship; deposed Myeongjong (1197) and Huijong (1211)', '建崔氏世袭专政；废明宗（1197年）、熙宗（1211年）')
ren('R006858', name_en='Choe U', alt_name_en='Choe I', alt_name_zh='崔怡', name_zh='崔瑀', why='enwiki lists him as Choe U (崔瑀), later renamed Choe I (崔怡)')
R('R006858'); note('R006858', 'Moved the court to Ganghwa (1232) and commissioned the Tripitaka Koreana', '迁都江华岛（1232年），主持雕造高丽大藏经')
ok('R006859'); ok('R006860')
d.delete_ruler('R006861', reason='Yu Gyeong, a civil official who joined Kim Jun\'s coup of 1258, is not in the enwiki list of military rulers (Kim Jun 1258–1268)', source='enwiki')
ren('R006862', name_en='Kim Jun', alt_name_en='Kim Injun', alt_name_zh='金仁俊', name_zh='金俊', why='enwiki lists him as Kim Jun (金俊), also Kim Injun')
R('R006862'); note('R006862', 'Killed Choe Ui (1258); killed by Im Yeon (1268)', '杀崔竩（1258年）；为林衍所杀（1268年）')
ok('R006864'); ok('R006865')
R('R006876'); note('R006876', 'King from 1351; the row starts with span 2 (independence from the Yuan, 1356)', '1351年即位；本行始于第二段（1356年脱离元朝）')
ok('R006877'); ok('R006878'); ok('R006879')
add(GOR, 'Yi Seonggye', '李成桂', 1388, 1392, title='title.chief_minister', role='effective_ruler', alt_en='Taejo of Joseon', alt_zh='朝鲜太祖', src='enwiki;britannica',
    nen='Turned back at Wihwado Island and seized the court (1388); deposed U and Chang, installed Gongyang and took the throne himself (1392)', nzh='威化岛回军，控制朝廷（1388年）；废禑、昌，立恭让王，终自立（1392年）')

# Dali
for rid in ('R007079', 'R007080', 'R007081', 'R007082', 'R007083', 'R007084', 'R007085', 'R007086', 'R007087', 'R007088', 'R007089', 'R007090'):
    ok(rid)
note('R007079', 'Defeated Yang Ganzhen of Dayining and founded Dali (937)', '破大义宁杨干贞，建大理（937年）')
note('R007090', 'Killed by the usurper Yang Yizhen (1080)', '为篡位者杨义贞所弑（1080年）')
R('R007091'); note('R007091', 'Placed on the throne by Gao Zhisheng after Yang Yizhen\'s fall (1080)', '杨义贞败后为高智昇所立（1080年）')
R('R007092'); note('R007092', 'Forced to abdicate to Gao Shengtai and become a monk (1094)', '被迫让位于高昇泰，出家为僧（1094年）')
R('R007093'); note('R007093', 'Restored by Gao Taiming (1096); abdicated to become a monk (1108)', '高泰明复立之（1096年）；1108年出家')
R('R007094'); note('R007094', 'Also Duan Yu; created King of Dali by Song (1117)', '又名段誉；1117年受宋册封为大理国王')
R('R007095', end=1172, reason='Duan Zhixing reigned 1172–1200 (enwiki Dali Kingdom infobox)')
R('R007096', start=1172, reason='reigned 1172–1200 (enwiki Dali Kingdom infobox)')
for rid in ('R007097', 'R007098', 'R007099'):
    ok(rid)
R('R007100', source='enwiki;britannica'); note('R007100', 'Fled to Shanchan when Kublai took Dali (1253) and was captured (1254); then Maharaja of Dali under the Mongols', '忽必烈克大理（1253年）时奔鄯阐，1254年被擒；后为蒙古之大理摩诃罗嵯')
R('R023506'); note('R023506', 'Chancellor who took the throne (1094); on his deathbed told his son Gao Taiming to return it to the Duan (1096)', '以相国篡位（1094年）；临终嘱其子高泰明还政段氏（1096年）')

# Northern Song
ok('R007242', 'enwiki;britannica'); ok('R007243'); ok('R007244')
add(NS, 'Liu E', '刘娥', 1022, 1033, title=DOW, role='regent', alt_en='Empress Zhangxian Mingsu', alt_zh='章献明肃皇后', nen='Zhenzong\'s empress; regent for Renzong until her death (1033)', nzh='真宗皇后；辅政仁宗至卒（1033年）')
ok('R007245'); ok('R007246')
add(NS, 'Empress Dowager Cao', '曹太后', 1063, 1064, title=DOW, role='regent', alt_en='Empress Cishengguang\'xian', alt_zh='慈圣光献皇后', nen='Renzong\'s empress; regent during Yingzong\'s illness (1063–1064)', nzh='仁宗皇后；英宗病中垂帘听政（1063—1064年）')
ok('R007247'); ok('R007248')
add(NS, 'Empress Dowager Gao', '高太后', 1085, 1093, title=DOW, role='regent', alt_en='Empress Xuanren Shenglie', alt_zh='宣仁圣烈皇后', nen='Yingzong\'s empress; as grand empress dowager she ruled for Zhezong and reversed the New Policies (Yuanyou era)', nzh='英宗皇后；以太皇太后辅政哲宗，废新法（元祐更化）')
R('R007249', source='enwiki;britannica'); note('R007249', 'Abdicated in favour of Qinzong as the Jin approached (January 1126); carried off by the Jin (1127)', '金军南下时禅位钦宗（1126年1月）；1127年被金掳去')
add(NS, 'Empress Dowager Xiang', '向太后', 1100, 1100, title=DOW, role='regent', alt_en='Empress Qinsheng', alt_zh='钦圣皇后', cert='probable', nen='Shenzong\'s empress; chose Huizong and briefly shared in government (1100)', nzh='神宗皇后；定策立徽宗，短暂同听政（1100年）')
R('R007250'); note('R007250', 'Carried off by the Jin with his father (1127)', '与其父同为金所掳（1127年）')
# Southern Song
R('R008637', source='enwiki;britannica'); note('R008637', 'Abdicated to Xiaozong (1162) and lived on as Retired Emperor until 1187', '1162年禅位孝宗，为太上皇至1187年')
for rid in ('R008638', 'R008639', 'R008640', 'R008641', 'R008642'):
    ok(rid)
R('R008643'); note('R008643', 'Surrendered Lin\'an to the Mongols (1276)', '以临安降元（1276年）')
add(SS, 'Xie Daoqing', '谢道清', 1274, 1276, title=DOW, role='regent', alt_en='Grand Empress Dowager Xie', alt_zh='谢太皇太后', nen='Lizong\'s empress; regent for her grandson Gongdi until the surrender of Lin\'an (1276)', nzh='理宗皇后；辅政其孙恭帝至临安投降（1276年）')
ok('R008644')
add(SS, 'Yang Juliang', '杨巨良', 1276, 1279, title=DOW, role='regent', alt_en='Empress Dowager Yang', alt_zh='杨太后', cert='probable', nen='Duzong\'s consort; regent for her son Duanzong and for Zhao Bing in the loyalist court; drowned herself after Yamen (1279)', nzh='度宗妃；于流亡朝廷辅政其子端宗及赵昺；崖山之后投海（1279年）')
R('R008645'); note('R008645', 'Drowned with Lu Xiufu at Yamen (1279)', '崖山海战与陆秀夫同投海（1279年）')

# Jin
ok('R008467', 'enwiki;britannica'); ok('R008468')
R('R008469', end=1150, reason='murdered 9 January 1150 (enwiki Emperor Xizong of Jin)')
R('R008470', start=1150, reason='reigned 1150–1161 (enwiki)'); note('R008470', 'Moved the capital to Zhongdu (1153); killed by his officers during his invasion of Song (1161)', '迁都中都（1153年）；南侵宋时为部将所杀（1161年）')
ok('R008471'); ok('R008472'); ok('R008473')
R('R008474', end=1224, reason='died 14 January 1224 (enwiki Emperor Xuanzong of Jin)'); note('R008474', 'Moved the court to Kaifeng (1214)', '迁都汴京（1214年）')
R('R008475', start=1224, reason='reigned 1224–1234 (enwiki)'); note('R008475', 'Killed himself at Caizhou after abdicating (1234)', '于蔡州禅位后自杀（1234年）')
ok('R008476')

# Western Xia
if XA:
    add(WX, 'Li Jiqian', '李继迁', 982, 990, title=CHIEF, src='enwiki;chc6', nen='Refused to surrender the Dingnan Circuit to Song (982) and led the Tangut tribes from the Ordos; submitted to the Liao (986)',
        nzh='拒绝以定难军归宋（982年），率党项诸部据鄂尔多斯；臣辽（986年）')
    add(WX, 'Li Jiqian', '李继迁', 990, 1004, title=WANG, alt_en='Zhao Baoji', alt_zh='赵保吉', nen='King of Xia by Liao investiture (990); governor of Dingnan by Song recognition (998); took Lingzhou (1002); died of wounds (26 January 1004)',
        nzh='受辽册封为夏国王（990年）；宋授定难军节度使（998年）；取灵州（1002年）；伤重而卒（1004年1月26日）')
    add(WX, 'Li Deming', '李德明', 1004, 1032, title=WANG, nen='King of Xiping by Song (1006) and King of Xia by Liao; moved the seat to Xingzhou (1020); his son took the Hexi corridor',
        nzh='受宋封西平王（1006年）、辽封夏国王；迁治兴州（1020年）；其子取河西走廊')
    add(WX, 'Weiming Yuanhao', '嵬名元昊', 1032, 1038, title=WANG, alt_en='Li Yuanhao', alt_zh='李元昊', nen='Took the clan name Weiming, created the Tangut script (1036) and Song-style offices before proclaiming the empire (1038)',
        nzh='改姓嵬名，创制西夏文字（1036年），仿宋设官，后称帝（1038年）')
R('R007916', source='enwiki;britannica'); note('R007916', 'Proclaimed emperor of Great Xia (10 November 1038); killed by his son Ningling Ge (1048)', '1038年11月10日称帝建大夏；为其子宁令哥所弑（1048年）')
ok('R007917')
add(WX, 'Lady Mozang', '没藏氏', 1048, 1056, title=DOW, role='regent', alt_en='Empress Dowager Mozang', alt_zh='没藏太后', nen='Yizong\'s mother; ruled for the infant emperor until she was killed (1056)', nzh='毅宗生母；辅政幼主，至被杀（1056年）')
add(WX, 'Mozang Epang', '没藏讹庞', 1056, 1061, title=REG, role='regent', nen='Yizong\'s uncle; regent until the emperor had him executed (1061)', nzh='毅宗之舅；摄政至被毅宗诛杀（1061年）')
ok('R007918')
add(WX, 'Empress Dowager Liang', '梁太后', 1068, 1085, title=DOW, role='regent', alt_en='Empress Gongsu', alt_zh='恭肃皇后', nen='Huizong\'s mother; regent with her brother Liang Yimai, confined the emperor (1080) and fought Song (1081–1082); died 1085', nzh='惠宗生母；与其弟梁乙埋专政，幽禁惠宗（1080年），抗宋（1081—1082年）；1085年卒')
ok('R007919')
add(WX, 'Empress Dowager Liang', '梁太后', 1086, 1099, title=DOW, role='regent', alt_en='Empress Zhaojian', alt_zh='昭简皇后', cert='probable', nen='Chongzong\'s mother; regent until her death during the Pingxia war (1099)', nzh='崇宗生母；摄政至平夏之战期间卒（1099年）')
for rid in ('R007920', 'R007921', 'R007922', 'R007923', 'R007924'):
    ok(rid)
note('R007921', 'Deposed and killed in Xiangzong\'s coup (1206)', '为襄宗政变所废杀（1206年）')
note('R007922', 'Submitted to Genghis Khan after the siege of Zhongxing (1210)', '中兴府之围后臣服成吉思汗（1210年）')
R('R007925'); note('R007925', 'Surrendered at Zhongxing and was executed by the Mongols (1227)', '于中兴府出降，为蒙古所杀（1227年）')

# Khamag Mongol
R('R008696', start_precision='circa', certainty='probable', reason='reign c. 1131–1148 (enwiki Khabul Khan: 1120s/1130s – 1148)')
note('R008696', 'First recorded khan; fought off the Jin (1135–1147), who recognised him as paramount ruler of the Mongols (1146/1147)', '首位有记载之汗；击退金军（1135—1147年），金承认其为蒙古之主（1146/1147年）')
R('R008697', certainty='disputed', reason='reign dates disputed (enwiki: 1148–1156; Baumer 1146–1156)')
note('R008697', 'Seized by the Tatars and executed by the Jin', '为塔塔儿所执，送金处死')
R('R008698', start_precision='circa', end_precision='circa', reason='c. 1156–1160 (enwiki Khamag Mongol)'); note('R008698', 'Fought thirteen battles against the Tatars to avenge Ambaghai', '为报俺巴孩之仇与塔塔儿十三战')
R('R008699'); note('R008699', 'Chief of the Kiyat and leader of the Mongols without the title of khan; poisoned by the Tatars (1171)', '乞颜部首领，无汗号而统领蒙古；为塔塔儿毒杀（1171年）')
R('R008700', start_precision='circa', reason='elected khan c. 1189 (enwiki Khamag Mongol)'); note('R008700', 'Temüjin, elected khan c. 1189; proclaimed Chinggis Khan of the Yeke Mongol Ulus (1206)', '铁木真，约1189年被推为汗；1206年称成吉思汗，建大蒙古国')
# Eastern Liao, Later Liao, Eastern Xia
R('R009356', title_id=WANG, reason='King of Liao (遼王); he refused the imperial title (enwiki Eastern Liao)')
note('R009356', 'Reigned 1213–1220; the row ends with the span (Mongol vassal from 1219)', '在位1213—1220年；本行止于本段之终（1219年起为蒙古附庸）')
for rid in ('R009357', 'R009358', 'R009359', 'R009360', 'R009361'):
    ok(rid)
note('R009357', 'Killed soon after his proclamation (1216)', '称帝后不久被杀（1216年）')
note('R009361', 'Killed himself when Gangdong fell (1219)', '江东城破时自杀（1219年）')
R('R009366'); note('R009366', 'Jin commander in Liaodong who rebelled (1215); Heavenly King of Dazhen, then Eastern Xia; executed by the Mongols (1233)', '金朝辽东将领，1215年叛金；称大真天王，后改东夏；1233年为蒙古所杀')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, ethnic groups, ideology; codes
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in [
        ('place.ganghwa', 'Ganghwa', '江华', 'Ganghwa County', '江华郡', 'zh:江华郡 || ~Ganghwa County', 'Goryeo\'s refuge capital on Ganghwa Island during the Mongol wars (1232–1270)', '抗蒙期间高丽之江华岛都城（1232—1270年）', 'KOR'),
        ('place.huining', 'Huining', '会宁', 'Acheng District', '阿城区', 'zh:金上京会宁府 || ~Acheng District', 'The first Jin capital (Shangjing Huining), at Acheng, Harbin', '金初都城上京会宁府，在今哈尔滨阿城区'),
        ('place.caizhou', 'Caizhou', '蔡州', 'Runan County', '汝南县', 'zh:汝南县 || ~Runan County', 'Last refuge of the Jin court (1233–1234)', '金朝最后行在（1233—1234年）'),
        ('place.lingzhou', 'Lingzhou (Xiping)', '灵州（西平府）', 'Lingwu', '灵武', 'zh:灵武市 || ~Lingwu', 'Taken by Li Jiqian (1002) and renamed Xiping; the Tangut seat until 1020', '李继迁所取（1002年），改西平府；1020年以前为党项治所'),
        ('place.yingtian', 'Yingtian', '应天府', 'Shangqiu', '商丘', 'zh:商丘市 || ~Shangqiu', 'The Song Southern Capital, where Zhao Gou was enthroned (1127)', '宋南京应天府，赵构于此即位（1127年）'),
        ('place.dongjing_liaoyang', 'Dongjing', '东京', 'Liaoyang', '辽阳', 'zh:辽阳市 || ~Liaoyang', 'The Liao and Jin Eastern Capital (Liaoyang); Puxian Wannu\'s seat in 1215–1217', '辽、金东京（辽阳）；1215—1217年为蒲鲜万奴治所'),
        ('place.zhongjing_liao', 'Zhongjing (Liao)', '中京（辽）', 'Ningcheng County', '宁城县', 'zh:辽中京 || ~Ningcheng County', 'The Liao Central Capital (Dadingfu, from 1007), not Eastern Liao\'s Zhongjing at Kaiyuan', '辽中京大定府（1007年起），非东辽开原之中京'),
        ('place.chengzhou', 'Chengzhou', '澄州', 'Haicheng', '海城', 'zh:海城市 || ~Haicheng', 'Later Liao\'s capital (enwiki "Later Liao"); the identification with Haicheng is approximate', '后辽都城（英文维基“后辽”）；比定为海城系约略')]:
    term(*args[:6], nen=args[6], nzh=args[7], country=args[8] if len(args) > 8 else 'CHN')
for pid_, req in [('place.shangjing', 'zh:辽上京 || ~Bairin Left Banner'), ('place.gaegyeong', 'zh:开城 || ~Kaesong'), ('place.yangjumie', 'zh:大理古城 || ~Dali City'),
                  ('place.kaifeng', 'zh:开封市 || ~Kaifeng'), ('place.xingqing', 'zh:银川市 || ~Yinchuan'), ('place.zhongdu', 'zh:金中都 || ~Beijing'),
                  ('place.linan', 'zh:杭州市 || ~Hangzhou'), ('place.onon_river', 'Onon River'), ('place.zhongjing', 'zh:开原市 || ~Kaiyuan, Liaoning'),
                  ('place.nanjing_tumen', 'zh:城子山山城 || ~Yanji'), ('place.pyongyang', 'zh:平壤 || ~Pyongyang'), ('place.hanseong', 'zh:首尔特别市 || ~Seoul'),
                  ('place.luoyang_luoyang', 'zh:洛阳市 || ~Luoyang'), ('place.cheorwon', 'zh:铁原郡 || ~Cheorwon County')]:
    t_ = next((t for t in d.t['vocab/places'] if t['id'] == pid_), {})
    if not (t_.get('wikidata') or t_.get('lat')):           # places with an approximate point from an earlier batch are not re-requested
        d.request_wikidata('places', pid_, req)
if 'lang.jurchen' not in {t['id'] for t in d.t['vocab/languages']}:
    d.add_term('languages', id='lang.jurchen', en='Jurchen', zh='女真语', parent='lang.tungusic', level='language', iso639_3='juc', glottocode='jurc1239', source='enwiki;iso6393;glottolog',
               note_en='Language of the Jin founders, written in the Jurchen script from 1119', note_zh='金朝建立者之语言，1119年起以女真文书写')
    d.request_wikidata('languages', 'lang.jurchen', 'Jurchen language')
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def spans_of(pid):
    return [(int(x['start']), int(x['end'])) for x in sorted(d.spans(pid), key=lambda x: int(x['start']))]
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and not r['start']:
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy undated row replaced by dated rows checked in the batch (§7)', source='enwiki')
LIT = ('Written administration in Literary Chinese', '以文言文书面行政')
MC = ('Spoken court language (Late Middle Chinese)', '朝廷口语（晚期中古汉语）')
RITES = ('The state rites of a Chinese-style court', '汉式朝廷之国家祭祀')
CONF = ('Examinations on the Confucian classics and Confucian court ritual', '以儒家经典取士，行儒家朝仪')
ABS = ('An emperor or king ruling through a centralised bureaucracy and his own army', '皇帝或国王以中央官僚体系与自有军队统治')
SPEC = {   # pid: (ethnic, en, zh, [(lang, primary, en, zh)], [(religion, primary, en, zh, cert)], ideology rows [(start, en, zh)])
    LIAO: ('eth.khitan', 'The Yelü house of the Khitan', '契丹耶律氏', [('lang.khitan', 'true', 'Language of the court and of the northern administration, written in the Khitan scripts (920, 925)', '朝廷与北面官之语言，以契丹大小字书写（920、925年）'),
                                                                         ('lang.literary_chinese', 'false', 'Written language of the southern administration', '南面官之书面语')],
           [('rel.mahayana_buddhism', 'true', 'Court patronage of Buddhism; the Liao Tripitaka', '朝廷崇佛；刻印辽藏', 'probable')], []),
    NS: ('eth.han', 'The Zhao house', '赵氏', [('lang.literary_chinese', 'true', *LIT), ('lang.middle_chinese', 'false', *MC)], [('rel.chinese_folk_religion', 'true', *RITES, '')], [(960, *CONF)]),
    SS: ('eth.han', 'The Zhao house', '赵氏', [('lang.literary_chinese', 'true', *LIT), ('lang.middle_chinese', 'false', *MC)], [('rel.chinese_folk_religion', 'true', *RITES, '')],
         [(1127, 'Examinations on the Confucian classics; Zhu Xi\'s commentaries became the examination standard (1241)', '以儒家经典取士；朱熹注疏定为科举标准（1241年）')]),
    JIN: ('eth.jurchen', 'The Wanyan house of the Jurchen', '女真完颜氏', [('lang.jurchen', 'true', 'Language of the court, written in the Jurchen script (1119)', '朝廷语言，以女真文书写（1119年）'),
                                                                          ('lang.literary_chinese', 'false', *LIT)],
          [('rel.mahayana_buddhism', 'true', 'Court patronage of Buddhism', '朝廷崇佛', 'probable'), ('rel.jurchen_shamanism', 'false', 'Jurchen rites of heaven and shamans at court', '朝廷之女真祭天与萨满', 'probable')],
          [(1138, 'Confucian examinations and court ritual from the Tianjuan reforms (1138)', '天眷改制（1138年）后以儒家取士、行儒家朝仪')]),
    WX: ('eth.tangut', 'The Tuoba-Li (Weiming) house of the Tanguts', '党项拓跋（李、嵬名）氏', [('lang.tangut', 'true', 'Official language, written in the Tangut script (1036)', '官方语言，以西夏文书写（1036年）'),
                                                                                           ('lang.literary_chinese', 'false', 'Written language beside Tangut', '与西夏文并用之书面语')],
         [('rel.mahayana_buddhism', 'true', 'State religion (Britannica); the Tangut Tripitaka', '国教（大英百科）；西夏文大藏经', '')],
         [(1144, 'Renzong\'s Confucian schools (1144) and the cult of Confucius as emperor (1146)', '仁宗兴办儒学（1144年），尊孔子为文宣帝（1146年）')]),
    KM: ('eth.mongol', 'The Borjigin and Taichiud clans of the Mongols', '蒙古孛儿只斤氏与泰赤乌氏', [('lang.middle_mongol', 'true', 'Spoken language of the Mongols', '蒙古人之口语')],
         [('rel.tengrism', 'true', 'Worship of Heaven and the spirits under shamans', '崇拜长生天与诸神灵，由萨满主祭', 'probable')], []),
    EL: ('eth.khitan', 'The Yelü house of the Khitan', '契丹耶律氏', [('lang.khitan', 'true', 'Language of the Khitan court', '契丹朝廷之语言'), ('lang.literary_chinese', 'false', *LIT)],
         [('rel.mahayana_buddhism', 'true', 'Buddhism of the Liao tradition', '承辽之佛教', 'probable')], []),
    LL: ('eth.khitan', 'The Yelü house of the Khitan', '契丹耶律氏', [('lang.khitan', 'true', 'Language of the Khitan court', '契丹朝廷之语言'), ('lang.literary_chinese', 'false', *LIT)],
         [('rel.mahayana_buddhism', 'true', 'Buddhism of the Liao tradition', '承辽之佛教', 'probable')], []),
    EX: ('eth.jurchen', 'Puxian Wannu, a Jurchen commander of the Jin', '女真人蒲鲜万奴，金朝将领', [('lang.jurchen', 'true', 'Language of the court; Jurchen inscriptions of Eastern Xia survive', '朝廷语言；有东夏女真文铭刻存世'),
                                                                                           ('lang.literary_chinese', 'false', *LIT)],
         [('rel.mahayana_buddhism', 'true', 'Buddhism of the Jin tradition', '承金之佛教', 'probable')], []),
    DALI: ('eth.bai', 'The Duan house of the Bai (Baiman) aristocracy, who claimed Han ancestry', '白蛮段氏，自称汉人之后', [('lang.literary_chinese', 'true', 'Written administration (the Nanzhao tradition)', '书面行政（承南诏传统）')],
           [('rel.mahayana_buddhism', 'true', 'Esoteric (Azhali) Buddhist kingship; many kings abdicated to become monks', '密宗（阿吒力）佛教王权；多位国王禅位为僧', '')], []),
    DZ: ('eth.bai', 'The Gao house of the Bai aristocracy', '白蛮高氏', [('lang.literary_chinese', 'true', 'Written administration (the Nanzhao tradition)', '书面行政（承南诏传统）')],
         [('rel.mahayana_buddhism', 'true', 'Esoteric (Azhali) Buddhism', '密宗（阿吒力）佛教', '')], []),
    GOR: ('eth.korean', 'The Wang house of Gaegyeong', '开京王氏', [('lang.middle_korean', 'true', 'Spoken language of the court (Early Middle Korean)', '朝廷口语（前期中世朝鲜语）'),
                                                                   ('lang.literary_chinese', 'false', 'Written administration and examinations', '书面行政与科举')],
          [('rel.mahayana_buddhism', 'true', 'State religion: national preceptors, the Tripitaka Koreana and Taejo\'s Ten Injunctions', '国教：国师、高丽大藏经与太祖《训要十条》', '')],
          [(958, 'Civil examinations on the Confucian classics from 958; the National Academy (992)', '958年起以儒家经典取士；国子监（992年）')])}
for pid, (eth, een, ezh, langs, rels, ideos) in SPEC.items():
    sp = spans_of(pid)
    for k, (s, e) in enumerate(sp):
        prim = 'true' if k == 0 else 'false'
        att(pid, 'ethnic_group', eth, 'ruling', s, e, prim, een, ezh, cert='probable' if pid == DALI else '')
        for lang, p, en, zh in langs:
            att(pid, 'language', lang, 'official', s, e, p if k == 0 else 'false', en, zh)
        for rel, p, en, zh, cert in rels:
            att(pid, 'religion', rel, 'official', s, e, p if k == 0 else 'false', en, zh, cert=cert, src='enwiki;britannica' if pid == WX else 'enwiki')
        for y0, en, zh in ideos:
            if y0 <= e:
                att(pid, 'ideology', 'ideo.confucianism', 'official', max(s, y0), e, 'true' if k == 0 else 'false', en, zh, cert='probable')
# government type (Appendix B)
if LA:
    gov(LIAO, 'gov.confed.tribal', 907, 916, 'false', 'The Khitan tribal confederation under an elected khagan, whose office Abaoji kept beyond his term', '契丹部落联盟，可汗由推选，阿保机任满不肯交权', src='enwiki;britannica')
gov(LIAO, 'gov.mon.absolute', 916, 1125, 'true', 'Emperors with a dual administration: northern chancelleries for the tribes, southern ones of the Tang type for the Chinese', '皇帝以南北面官双轨统治：北面治部族，南面仿唐制治汉人', src='enwiki;britannica')
gov(GOR, 'gov.mon.absolute', 918, 1170, 'true', *ABS)
gov(GOR, 'gov.mon.dual', 1170, 1270, 'false', 'Military rule: generals and then the Choe house governed through their own guards and councils beside the kings', '武臣政权：诸将及崔氏以私兵与都房、教定都监挟王执政', src='enwiki;britannica')
gov(GOR, 'gov.mon.absolute', 1356, 1388, 'false', *ABS)
gov(GOR, 'gov.mon.dual', 1388, 1392, 'false', 'Yi Seong-gye, with his own army after the Wihwado retreat, made and unmade kings', '李成桂于威化岛回军后拥兵废立国王', src='enwiki;britannica')
gov(DALI, 'gov.mon.absolute', 937, 1094, 'true', 'Kings (emperors in the Duan style) with Nanzhao-style offices and eight prefectures', '国王（段氏称帝）沿南诏官制，设八府')
gov(DALI, 'gov.mon.absolute', 1096, 1254, 'false', 'Kings in name; the Gao chancellors, Dukes of the Central State, held real power (whether this is dual rule is open, S98)', '段氏为名义国王；高氏世为相国（中国公）实掌国政（是否为二元统治，待议，S98）', cert='probable')
gov(DZ, 'gov.mon.absolute', 1094, 1096, 'true', 'Gao Shengtai as emperor', '高昇泰称帝')
for pid in (NS, SS):
    gov(pid, 'gov.mon.absolute', *spans_of(pid)[0], 'true', 'Emperors ruling through an examination bureaucracy under civilian control', '皇帝以科举官僚体系、文官主导施政')
gov(JIN, 'gov.mon.absolute', 1115, 1234, 'true', 'Emperors with a dual administration; a council of Jurchen chiefs (bojilie) until the reforms of 1135–1138', '皇帝行双轨行政；1135—1138年改制前有勃极烈会议')
gov(WX, 'gov.mon.absolute', X0, 1227, 'true', 'Kings and then emperors ruling through Tangut and Song-style offices', '国王、后为皇帝，以党项与宋式官制统治')
for s, e in spans_of(KM):
    gov(KM, 'gov.confed.tribal', s, e, 'true' if s == 1131 else 'false', 'Mongol clans under an elected khan, chosen by the kurultai', '蒙古诸部由忽里勒台推举可汗')
for pid in (EL, LL, EX):
    gov(pid, 'gov.mon.absolute', *spans_of(pid)[0], 'true', 'A king or emperor with his own army and officials', '国王或皇帝自有军队与官员')
# capitals
cap(LIAO, 'place.itinerant', L0, 918, nen='The khagan\'s camps before Shangjing was built (918)', nzh='上京建成（918年）以前之可汗营帐')
cap(LIAO, 'place.shangjing', 918, 1120, primary='true', nen='Shangjing Linhuang; the emperors still moved between seasonal camps', nzh='上京临潢府；皇帝仍行四时捺钵', src='enwiki;britannica')
cap(LIAO, 'place.zhongjing_liao', 1007, 1122, role='secondary', nen='The Central Capital, built 1007', nzh='中京，1007年建')
cap(LIAO, 'place.itinerant', 1120, 1125, nen='Tianzuo in flight after the Jin took Shangjing (1120)', nzh='金克上京（1120年）后天祚帝流亡')
cap(GOR, 'place.cheorwon', 918, 919, nen='Gung Ye\'s capital, kept for a year', nzh='弓裔旧都，沿用一年')
cap(GOR, 'place.gaegyeong', 919, 1232, primary='true', src='enwiki;britannica')
cap(GOR, 'place.pyongyang', 918, 1270, role='secondary', nen='Seogyeong, the Western Capital', nzh='西京')
cap(GOR, 'place.ganghwa', 1232, 1270)
cap(GOR, 'place.gaegyeong', 1356, 1392)
cap(GOR, 'place.hanseong', 1382, 1383, role='secondary', nen='Hanyang (Namgyeong), where the court stayed briefly', nzh='汉阳（南京），朝廷短暂驻跸')
cap(GOR, 'place.hanseong', 1390, 1391, role='secondary', nen='Hanyang (Namgyeong), where the court stayed briefly', nzh='汉阳（南京），朝廷短暂驻跸')
cap(DALI, 'place.yangjumie', 937, 1094, primary='true', src='enwiki;britannica'); cap(DALI, 'place.yangjumie', 1096, 1254)
cap(DZ, 'place.yangjumie', 1094, 1096, primary='true')
cap(NS, 'place.kaifeng', 960, 1127, primary='true', nen='Dongjing (Bianjing)', nzh='东京（汴京）', src='enwiki;britannica'); cap(NS, 'place.luoyang_luoyang', 960, 1127, role='secondary', nen='Xijing, the Western Capital', nzh='西京')
cap(SS, 'place.yingtian', 1127, 1128); cap(SS, 'place.guangling', 1128, 1129, nen='Yangzhou', nzh='扬州')
cap(SS, 'place.linan', 1129, 1276, primary='true', nen='Lin\'an (Hangzhou), the "temporary residence" (xingzai) from 1138', nzh='临安（杭州），1138年起为“行在”')
cap(SS, 'place.jinling', 1129, 1138, role='secondary', nen='Jiankang, where the court also stayed', nzh='建康，朝廷亦曾驻此')
cap(SS, 'place.fuzhou', 1276, 1277, nen='Duanzong enthroned at Fuzhou', nzh='端宗于福州即位'); cap(SS, 'place.itinerant', 1277, 1279, nen='The court at sea and on the Guangdong coast (Gangzhou, Yamen)', nzh='朝廷漂泊海上与粤东沿岸（碙洲、崖山）')
cap(JIN, 'place.huining', 1115, 1153, src='enwiki;britannica'); cap(JIN, 'place.zhongdu', 1153, 1214, primary='true', src='enwiki;britannica')
cap(JIN, 'place.kaifeng', 1214, 1233, nen='Nanjing (Bianjing)', nzh='南京（汴京）', src='enwiki;britannica'); cap(JIN, 'place.caizhou', 1233, 1234)
if XA:
    cap(WX, 'place.itinerant', 982, 1002, nen='Li Jiqian\'s camps in the Ordos (the Dijin marsh)', nzh='李继迁于鄂尔多斯之营地（地斤泽）')
    cap(WX, 'place.lingzhou', 1002, 1020)
    cap(WX, 'place.xingqing', 1020, 1227, primary='true', nen='Xingzhou, renamed Xingqing (1033) and Zhongxing (1205)', nzh='兴州，1033年改兴庆府，1205年改中兴府')
else:
    cap(WX, 'place.xingqing', 1038, 1227, primary='true', nen='Xingqing, renamed Zhongxing (1205)', nzh='兴庆府，1205年改中兴府')
for s, e in spans_of(KM):
    cap(KM, 'place.onon_river', s, e, primary='true' if s == 1131 else 'false', cert='probable', nen='The pastures of the Onon and Kherlen; the khans had no fixed seat', nzh='斡难河与克鲁伦河之牧地；诸汗无固定驻地')
cap(EL, 'place.zhongjing', 1213, 1219, primary='true', nen='Xianping (Kaiyuan), named the Central Capital', nzh='咸平（开原），号中京')
cap(LL, 'place.chengzhou', 1216, 1219, primary='true', cert='probable')
cap(EX, 'place.dongjing_liaoyang', 1215, 1217); cap(EX, 'place.nanjing_tumen', 1217, 1233, primary='true', nen='Nanjing, the Chengzishan mountain fortress near Yanji', nzh='南京，今延吉附近城子山山城')
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (notes/scripts/a4_coverage.py method)
CODES = {LIAO: 'CHN;MNG', GOR: 'PRK;KOR', JIN: 'CHN;RUS;PRK', EX: 'CHN;RUS'}
for pid in ALL:
    if pid in CODES:
        d.set_polity(pid, present_day_codes=CODES[pid], source='cliopatria;naturalearth')
    else:
        d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
REL = [(GOR, LIAO, 994, 1116, 'probable', 'Goryeo took the Liao calendar and sent tribute after the first Khitan war (994), until the Liao collapse. '),
       (GOR, JIN, 1126, 1215, 'probable', 'Goryeo accepted Jin suzerainty (1126) until the Jin lost the north to the Mongols. '),
       (GOR, MONG, 1259, 1270, 'probable', 'Crown Prince Wang Sik submitted to Kublai (1259), before the Yuan dependency (1270). '),
       (WX, LIAO, 1049, 1125, 'probable', 'The Liao forced Western Xia into vassalage after their campaigns of 1044 and 1049. '),
       (WX, JIN, 1124, 1225, 'certain', 'Western Xia accepted Jin suzerainty (1124); peace with Jin restored in 1225. '),
       (WX, MONG, 1210, 1217, 'probable', 'Li Anquan submitted to Genghis Khan after the siege of Zhongxing (1210); Western Xia refused troops in 1217. '),
       (SS, JIN, 1142, 1165, 'certain', 'By the Treaty of Shaoxing the Song emperor called himself a subject of the Jin and paid tribute; the Longxing peace (1165) made them uncle and nephew. '),
       (DALI, NS, 982, 1094, 'probable', 'Dali sent tribute to Song from 982 (enwiki: essentially independent). '),
       (DALI, NS, 1117, 1127, 'probable', 'Song created Duan Zhengyan King of Dali (1117). '),
       (EL, MONG, 1213, 1219, 'probable', 'Yelü Liuge allied himself with Genghis Khan and acted as his ally in Liaodong. '),
       (EX, MONG, 1216, 1217, 'probable', 'Puxian Wannu sent his son as a hostage to the Mongols (1216) and rebelled in 1217. '),
       (EX, MONG, 1218, 1222, 'probable', 'Puxian Wannu submitted again and joined the Mongol campaign into Goryeo (1218); he revolted in 1222. ')]
if XA:
    REL += [(WX, LIAO, 986, 1038, 'probable', 'Li Jiqian submitted to the Liao (986) and received the title King of Xia (990); Li Deming kept the relation. '),
            (WX, NS, 998, 1038, 'probable', 'Song recognised Li Jiqian as governor of Dingnan (998) and Li Deming as King of Xiping (1006). ')]
for frm, to, s, e, cert, nen in REL:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki;britannica' if to in (LIAO, JIN) else 'enwiki', note_en=nen + NOM[0], note_zh=NOM[1])
for frm, to, y, en, zh, src in [(LIAO, JIN, 1125, 'Conquered by the Jin (1125)', '为金所灭（1125年）', 'enwiki;britannica'),
                                (JIN, MONG, 1234, 'Conquered by the Mongols and Song (1234)', '为蒙古与宋所灭（1234年）', 'enwiki;britannica'),
                                (WX, MONG, 1227, 'Conquered by the Mongols (1227)', '为蒙古所灭（1227年）', 'enwiki;britannica'),
                                (DALI, MONG, 1254, 'Conquered by the Mongols (1253–1254)', '为蒙古所灭（1253—1254年）', 'enwiki;britannica'),
                                (EX, MONG, 1233, 'Conquered by the Mongols (1233)', '为蒙古所灭（1233年）', 'enwiki'),
                                (LL, EL, 1219, 'Destroyed by Eastern Liao with Mongol and Goryeo forces (1219)', '为东辽联合蒙古、高丽所灭（1219年）', 'enwiki'),
                                (SS, YUAN, 1279, 'Conquered by the Yuan (1276–1279)', '为元所灭（1276—1279年）', 'enwiki;britannica')]:
    d.add_relation(frm, to, 'merged_into', start=y, source=src, note_en=en, note_zh=zh)
if not any(r['from_id'] == GOR and r['type'] == 'succeeded_by' for r in d.t['relations']):
    d.add_relation(GOR, JOSEON, 'succeeded_by', start=1392, source='enwiki;britannica', note_en='Yi Seong-gye took the throne (1392)', note_zh='李成桂即位（1392年）')
for r in d.t['relations']:
    if r['from_id'] in ALL and not r['note_en'] and r['type'] in ('succeeded_by', 'claims_succession_of', 'split_from'):
        r['source'] = r['source'] or 'enwiki'
        if r['from_id'] == NS:
            r['note_en'], r['note_zh'] = 'Zhao Gou re-founded the dynasty in the south after the Jingkang incident (1127; R3)', '靖康之变后赵构于南方重建宋室（1127年；R3）'
        elif r['from_id'] == DALI:
            r['note_en'], r['note_zh'] = 'Gao Shengtai took the throne (1094); the Duan were restored in 1096 (Dali span 2)', '高昇泰篡位（1094年）；1096年段氏复位（大理第二段）'
        elif r['from_id'] == KM:
            r['note_en'], r['note_zh'] = 'The kurultai of 1206 proclaimed Temüjin Chinggis Khan of the Yeke Mongol Ulus', '1206年忽里勒台尊铁木真为成吉思汗，建大蒙古国'
        elif r['from_id'] == EL:
            r['note_en'], r['note_zh'] = 'Yelü Liuge took the dynastic name Liao (1213)', '耶律留哥建国号辽（1213年）'
        elif r['from_id'] == LL:
            r['note_en'], r['note_zh'] = 'Yelü Sibu broke with his brother Liuge (1216)', '耶律厮不与其兄留哥决裂（1216年）'
        else:
            continue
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
E_ = ('estimate', 'enwiki', 'disputed')
NOPOLY = ('no Cliopatria polygon', 'Cliopatria无多边形')
POPE = ('Population estimate: no count survives', '人口估计：无户口留存')
LIAO_M = ([(265.8, 911, *G, 0.6, 911, *E_, f'{CL}: 911–921 snapshot (legacy 4,890 for the whole polity). {POPE[0]}: the Khitan tribes and the Chinese settled among them.', f'Cliopatria（gis）：911—921年快照（旧值全政权489万）。{POPE[1]}：契丹诸部及其间所置汉人。')] if LA else []) + [
    (1763.9, 930, *G, 2.5, 930, *E_, f'{CL}: 926–935 snapshot, with Balhae. {POPE[0]}.', f'Cliopatria（gis）：926—935年快照，含渤海故地。{POPE[1]}。'),
    (1924.5, 970, *G, 3.5, 970, *E_, f'{CL}: 960–979 snapshot, with the Sixteen Prefectures. {POPE[0]}.', f'Cliopatria（gis）：960—979年快照，含燕云十六州。{POPE[1]}。'),
    (1924.0, 1000, *G, 4.0, 1000, *E_, f'{CL}: 990–1039 snapshot (legacy 4,890 is far larger than every map). {POPE[0]}.', f'Cliopatria（gis）：990—1039年快照（旧值489万远大于各地图）。{POPE[1]}。'),
    (1923.4, 1060, *G, 9.0, 1100, *E_, f'{CL}: 1040–1110 snapshot. Population: enwiki gives a peak of 9 million (legacy 9 M).', f'Cliopatria（gis）：1040—1110年快照。人口：英文维基作极盛900万（旧值900万）。'),
    (1923.2, 1111, *G, 8.0, 1110, *E_, f'{CL}: 1111–1125 snapshot, before the Jurchen conquests. {POPE[0]}.', f'Cliopatria（gis）：1111—1125年快照，女真征服之前。{POPE[1]}。')]
rows(LIAO, LIAO_M)
GN = lambda snap: (f'{CL}: {snap} snapshot (legacy 221). {POPE[0]} (legacy 5.5 M).', f'Cliopatria（gis）：{snap}年快照（旧值22.1万）。{POPE[1]}（旧值550万）。')
rows(GOR, [(142.9, 940, *G, 2.5, 940, *E_, *GN('936–1138')), (142.9, 1020, *G, 3.5, 1020, *E_, *GN('936–1138')), (142.9, 1100, *G, 4.0, 1100, *E_, *GN('936–1138')),
           (142.6, 1180, *G, 4.0, 1180, *E_, *GN('1139–1215')), (142.6, 1210, *G, 4.0, 1210, *E_, *GN('1139–1215')), (142.6, 1240, *G, 3.5, 1240, *E_, *GN('1227–1259')),
           (207.2, 1370, *G, 4.0, 1370, *E_, *GN('1363–1374')), (208.2, 1390, *G, 4.0, 1390, *E_, *GN('1385–1394'))])
DN = lambda snap: (f'{CL}: {snap} snapshot (legacy 720). {POPE[0]}; legacy value 3 M kept.', f'Cliopatria（gis）：{snap}年快照（旧值72万）。{POPE[1]}；沿用旧值300万。')
rows(DALI, [(360.6, 950, *G, 3.0, 950, *E_, *DN('947–969')), (360.4, 1090, *G, 3.0, 1090, *E_, *DN('970–1055 and 1056–1249')),
            (359.8, 1130, *G, 3.0, 1130, *E_, *DN('1056–1249')), (359.8, 1200, *G, 3.0, 1200, *E_, *DN('1056–1249'))])
rows(DZ, [(359.8, 1095, *G, 3.0, 1095, *E_, *DN('1056–1249 (Dali)'))])
NS_M = [(2765.9, 985, *G, 32.1, 980, 'derived', 'seshat', 'disputed', f'{CL}: 980–989 snapshot (legacy 2,800). Population: 6,418,500 registered households in 980 (Seshat, citing secondary literature) × 5 persons.',
         f'Cliopatria（gis）：980—989年快照（旧值280万）。人口：980年在籍6,418,500户（Seshat转引）×每户5口。')]
if SA3:
    NS_M += [(2799.8, 1080, *G, 100, 1100, 'published', 'seshat', 'disputed', f'{CL}: 1056–1125 snapshot. Population: Mote (2003) estimates about 100 million by 1100 (via Seshat); Hartman gives 60 million; the 1102 register counted about 20 million households (legacy 126 M).',
              f'Cliopatria（gis）：1056—1125年快照。人口：牟复礼（2003）估计1100年约1亿（据Seshat）；Hartman作6000万；1102年在籍约2000万户（旧值1.26亿）。')]
else:
    NS_M += [(2763.3, 1050, *G, 60, 1050, 'published', 'seshat', 'disputed', f'{CL}: 1040–1055 snapshot. Population: Hartman\'s general estimate of 60 million (via Seshat); estimates for c. 1000 range from 60 to 100 million.',
              f'Cliopatria（gis）：1040—1055年快照。人口：Hartman之概估6000万（据Seshat）；约1000年之估计在6000万至1亿之间。'),
             (2799.8, 1080, *G, 98, 1078, 'derived', 'seshat', 'disputed', f'{CL}: 1056–1125 snapshot. Population: 16,402,631 registered households in 1078 × 6 persons (Seshat).',
              f'Cliopatria（gis）：1056—1125年快照。人口：1078年在籍16,402,631户×每户6口（Seshat）。')]
NS_M += [(2799.8, 1110, *G, 100, 1110, 'published', 'enwiki;seshat', 'disputed', f'{CL}: 1056–1125 snapshot. Population: 80–110 million in the 1120s (Chaffee 2015, via enwiki); about 100 million by 1100 (Mote, via Seshat).',
          f'Cliopatria（gis）：1056—1125年快照。人口：1120年代8000万至1.1亿（Chaffee 2015，据英文维基）；1100年约1亿（牟复礼，据Seshat）。')]
rows(NS, NS_M)
rows(SS, [(2057.3, 1150, *G, 60, 1160, 'published', 'enwiki', 'disputed', f'{CL}: 1139–1240 snapshot (legacy 2,000). Population: enwiki (Chaffee 2015) gives 65 million for the south; lower at the start of the dynasty (legacy 81 M).',
           f'Cliopatria（gis）：1139—1240年快照（旧值200万）。人口：英文维基（Chaffee 2015）作南方6500万；立国之初较少（旧值8100万）。'),
          (2057.3, 1200, *G, 65, 1200, 'published', 'enwiki', 'disputed', f'{CL}: 1139–1240 snapshot. Population: 65 million (Chaffee 2015, via enwiki).', f'Cliopatria（gis）：1139—1240年快照。人口：6500万（Chaffee 2015，据英文维基）。'),
          (1944.0, 1255, *G, 65, 1255, 'published', 'enwiki', 'disputed', f'{CL}: 1250–1259 snapshot, after the loss of Sichuan\'s north. Population as before.', f'Cliopatria（gis）：1250—1259年快照，川北失陷之后。人口同上。'),
          (400, 1277, 'estimate', 'enwiki', 'disputed', 15, 1277, *E_, 'Area estimate: the parts of Fujian and Guangdong held by the loyalist courts (' + NOPOLY[0] + '). Population estimate.', '面积估计：流亡朝廷所据闽、粤部分地区（' + NOPOLY[1] + '）。人口估计。')])
rows(JIN, [(1373.3, 1130, *G, 25, 1130, *E_, f'{CL}: 1126–1138 snapshot. {POPE[0]} for the conquered north.', f'Cliopatria（gis）：1126—1138年快照。{POPE[1]}，为新征服之北方。'),
           (2117.2, 1142, *G, 32.7, 1142, 'census', 'seshat', 'probable', f'{CL}: 1139–1205 snapshot. Population: 32.7 million in 1142 (Seshat).', f'Cliopatria（gis）：1139—1205年快照。人口：1142年3270万（Seshat）。'),
           (2858.6, 1200, 'derived', 'cliopatria;seshat', 'disputed', 53.5, 1207, 'census', 'seshat', 'probable', 'Area: median of Cliopatria (2,117, 1139–1205) and Seshat (3,600) (standards §7b D10; legacy 3,610). Population: 53,532,151 in the census of 1207 (Jin shi, via Seshat).',
            '面积：Cliopatria（211.7万，1139—1205年）与Seshat（360万）之中位数（标准§7b D10；旧值361万）。人口：1207年户口统计53,532,151人（《金史》，据Seshat）。'),
           (784.2, 1220, *G, 20, 1220, *E_, f'{CL}: 1216–1226 snapshot, after the loss of the north. {POPE[0]}.', f'Cliopatria（gis）：1216—1226年快照，北方沦陷之后。{POPE[1]}。')])
WXN = (' enwiki gives 1,000,000 km² for 1100 and older versions 800,000 (legacy 900), which would give B; the Cliopatria polygon is used.', '英文维基作1100年100万平方公里，旧版作80万（旧值90万），按之则为B；此处用Cliopatria多边形。')
WX_M = ([(113.5, 1000, *G, 1.0, 1000, *E_, f'{CL}: 990–1033 snapshot (the Ordos). {POPE[0]}.', f'Cliopatria（gis）：990—1033年快照（鄂尔多斯）。{POPE[1]}。')] if XA else []) + [
    (473.6, 1045, 'gis', 'cliopatria', 'disputed', 2.5, 1045, *E_, f'{CL}: 1040–1125 snapshot.' + WXN[0] + f' {POPE[0]}.', f'Cliopatria（gis）：1040—1125年快照。' + WXN[1] + f'{POPE[1]}。'),
    (473.6, 1080, 'gis', 'cliopatria', 'disputed', 2.5, 1080, *E_, f'{CL}: 1040–1125 snapshot. {POPE[0]}.', f'Cliopatria（gis）：1040—1125年快照。{POPE[1]}。'),
    (474.4, 1150, 'gis', 'cliopatria', 'disputed', 3.0, 1150, 'published', 'chc6', 'probable', f'{CL}: 1139–1205 snapshot. Population: "perhaps three million" at the height in the mid-twelfth century (Cambridge History of China vi; legacy 2.5 M).',
     f'Cliopatria（gis）：1139—1205年快照。人口：十二世纪中叶极盛时“或三百万”（《剑桥中国史》第六卷；旧值250万）。'),
    (471.4, 1210, 'gis', 'cliopatria', 'disputed', 2.5, 1210, *E_, f'{CL}: 1206–1215 snapshot. {POPE[0]}.', f'Cliopatria（gis）：1206—1215年快照。{POPE[1]}。')]
rows(WX, WX_M)
rows(KM, [(300, 1140, 'estimate', 'enwiki', 'disputed', 0.5, 1140, *E_, 'Area and population estimates (legacy values; ' + NOPOLY[0] + ').', '面积与人口估计（沿用旧值；' + NOPOLY[1] + '）。'),
          (200, 1165, 'estimate', 'enwiki', 'disputed', 0.3, 1165, *E_, 'Area and population estimates for the broken confederation (' + NOPOLY[0] + ').', '面积与人口估计，联盟瓦解之时（' + NOPOLY[1] + '）。'),
          (2464.2, 1206, 'gis', 'cliopatria', 'disputed', 1.0, 1206, *E_, 'Area: Cliopatria\'s first Mongol Empire snapshot (1206–1209), showing the steppe Temüjin held by 1205. Population estimate.', '面积：Cliopatria蒙古帝国首个快照（1206—1209年），即铁木真至1205年所据草原。人口估计。')])
rows(EL, [(150, 1215, 'estimate', 'enwiki', 'disputed', 1.0, 1215, *E_, 'Area and population estimates: northern Liaodong (' + NOPOLY[0] + '; legacy 250 and 1.5 M).', '面积与人口估计：辽东北部（' + NOPOLY[1] + '；旧值25万、150万）。')])
rows(LL, [(50, 1217, 'estimate', 'enwiki', 'disputed', 0.3, 1217, *E_, 'Area and population estimates (' + NOPOLY[0] + ').', '面积与人口估计（' + NOPOLY[1] + '）。')])
rows(EX, [(300, 1220, 'estimate', 'enwiki', 'disputed', 1.0, 1220, *E_, 'Area and population estimates: the Tumen basin and the coast to the east (' + NOPOLY[0] + '; legacy 400 and 2.5 M).', '面积与人口估计：图们江流域及其以东沿海（' + NOPOLY[1] + '；旧值40万、250万）。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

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
    ok_ = []
    for ln in links:
        pid, role, mk = (ln + ('',))[:3] if len(ln) == 2 else ln
        if not alive(pid, s, e):
            continue
        ok_.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok_):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok_)
# Liao
ev('Abaoji\'s election as khagan', '阿保机当选可汗', 'evt.succession', 907, 907, [(LIAO, 'party', 'start')], 'Abaoji of the Yila tribe was chosen khagan of the Khitan in place of the Yaonian lineage and refused to stand down after his term.', '迭剌部阿保机取代遥辇氏当选契丹可汗，任满不肯交权。', src='enwiki;britannica')
ev('Revolts of Abaoji\'s brothers', '诸弟之乱', 'evt.revolt', 911, 913, [(LIAO, 'party')], 'Abaoji\'s brothers rose three times to claim the khaganate by election; he defeated them.', '阿保机诸弟三次起事，欲依推选夺可汗之位，皆败。')
ev('Abaoji\'s proclamation as emperor', '阿保机称帝', 'evt.reform', 916, 916, [(LIAO, 'party', 'phase' if LA else 'start')], 'Abaoji took the title of emperor, proclaimed an era name and named his son Bei heir, replacing election by dynastic succession.', '阿保机称帝建元，立子倍为太子，以世袭代推选。', src='enwiki;britannica')
ev('Battle of Gaoliang River', '高梁河之战', 'evt.battle', 979, 979, [(LIAO, 'party'), (NS, 'party')], 'Song Taizong, marching on Youzhou after taking Taiyuan, was routed by the Liao.', '宋太宗克太原后进攻幽州，为辽军击溃。')
ev('Yongxi campaign', '雍熙北伐', 'evt.war', 986, 986, [(NS, 'party'), (LIAO, 'party')], 'Song\'s second attempt on the Sixteen Prefectures ended in defeat at Qigou Pass.', '宋第二次北伐燕云，岐沟关大败。')
ev('Goryeo–Khitan War', '高丽—契丹战争', 'evt.war', 993, 1019, [(GOR, 'party'), (LIAO, 'party')], 'Three Liao invasions (993, 1010, 1018); Goryeo kept its lands and accepted Liao suzerainty.', '辽三次入侵（993、1010、1018年）；高丽保有国土，奉辽正朔。', src='enwiki;britannica')
ev('Battle of Gwiju', '龟州之战', 'evt.battle', 1019, 1019, [(GOR, 'party'), (LIAO, 'party')], 'Gang Gam-chan destroyed the third Liao invasion army.', '姜邯赞歼灭辽第三次入侵之军。')
ev('Treaty of Chanyuan', '澶渊之盟', 'evt.treaty', 1005, 1005, [(NS, 'party'), (LIAO, 'party')], 'After a Liao invasion reached the Yellow River, Song agreed to annual payments of silk and silver; peace lasted over a century.', '辽军南下至黄河，宋许岁币绢银；和平维持百余年。', src='enwiki;britannica')
ev('Battle of Hequ', '河曲之战', 'evt.battle', 1044, 1044, [(LIAO, 'party'), (WX, 'party')], 'Xingzong\'s invasion of Western Xia was defeated by Yuanhao.', '辽兴宗亲征西夏，为元昊所败。')
ev('Jurchen rising under Aguda', '阿骨打起兵', 'evt.revolt', 1114, 1115, [(JIN, 'party', 'start'), (LIAO, 'party')], 'Aguda rose against the Liao (1114) and proclaimed the Great Jin (1115).', '阿骨打起兵反辽（1114年），称帝建大金（1115年）。', src='enwiki;britannica')
ev('Battle of Hubudagang', '护步达冈之战', 'evt.battle', 1115, 1115, [(JIN, 'party'), (LIAO, 'party')], 'Aguda\'s small army routed Tianzuo\'s great expedition.', '阿骨打以少胜多，大败天祚帝亲征之军。')
ev('Alliance Conducted at Sea', '海上之盟', 'evt.treaty', 1120, 1120, [(NS, 'party'), (JIN, 'party')], 'Song and Jin agreed to attack the Liao together; Song was to recover the Sixteen Prefectures.', '宋金约定夹攻辽，宋得收回燕云。')
ev('Jin conquest of the Liao', '金灭辽', 'evt.invasion', 1116, 1125, [(LIAO, 'party', 'end'), (JIN, 'party')], 'The Jin took the five Liao capitals (1116–1122) and captured Tianzuo (1125).', '金相继攻取辽五京（1116—1122年），俘天祚帝（1125年）。', src='enwiki;britannica')
# Goryeo
ev('Slave Review Act', '奴婢按检法', 'evt.reform', 956, 956, [(GOR, 'party')], 'Gwangjong freed people enslaved in the wars, weakening the great families.', '光宗放免战乱中沦为奴婢者，削弱豪族。')
ev('First Goryeo civil service examination', '高丽首开科举', 'evt.reform', 958, 958, [(GOR, 'party')], 'Gwangjong held examinations on the Chinese model, advised by Shuang Ji.', '光宗依双冀之议，仿中国开科取士。')
ev('Yi Ja-gyeom\'s revolt', '李资谦之乱', 'evt.revolt', 1126, 1126, [(GOR, 'party')], 'The consort kinsman Yi Ja-gyeom seized power and burned the palace before he was overthrown.', '外戚李资谦专权，焚宫，旋败。')
ev('Myocheong\'s rebellion', '妙清之乱', 'evt.revolt', 1135, 1136, [(GOR, 'party')], 'The monk Myocheong rose at Pyongyang; Kim Bu-sik put it down.', '僧妙清据西京起事，金富轼平之。')
ev('Military coup of 1170', '庚寅武臣政变', 'evt.coup', 1170, 1170, [(GOR, 'party', 'phase')], 'Generals led by Yi Uibang and Jeong Jungbu killed civil officials and deposed Uijong.', '李义方、郑仲夫等武将屠戮文臣，废毅宗。', src='enwiki;britannica')
ev('Mangi and Mangsoi\'s rebellion', '亡伊亡所伊之乱', 'evt.revolt', 1176, 1177, [(GOR, 'party')], 'A rising of the people of Gongju special district against their low status.', '公州鸣鹤所民众反抗贱民地位之起义。')
ev('Choe Chung-heon\'s coup', '崔忠献政变', 'evt.coup', 1196, 1196, [(GOR, 'party', 'phase')], 'Choe Chung-heon killed Yi Uimin and founded the Choe dictatorship.', '崔忠献杀李义旼，建崔氏专政。')
ev('Mongol invasions of Korea', '蒙古侵略高丽', 'evt.invasion', 1231, 1259, [(GOR, 'party'), (MONG, 'party')], 'Six Mongol invasions; the court held out on Ganghwa until it submitted (1259).', '蒙古六次入侵；朝廷坚守江华岛，至1259年称臣。', src='enwiki;britannica')
ev('Gongmin\'s break with the Yuan', '恭愍王反元', 'evt.independence', 1356, 1356, [(GOR, 'party', 'start')], 'Gongmin purged the pro-Yuan Gi family, abolished the Yuan offices and took back the north-east.', '恭愍王诛亲元之奇氏一族，罢元朝机构，收复东北。')
ev('Wihwado retreat', '威化岛回军', 'evt.coup', 1388, 1388, [(GOR, 'party', 'phase')], 'Sent against Ming Liaodong, Yi Seong-gye turned back at Wihwado Island and seized the capital.', '李成桂奉命攻明辽东，至威化岛回军，控制京城。', src='enwiki;britannica')
ev('Founding of Joseon', '朝鲜建国', 'evt.coup', 1392, 1392, [(GOR, 'party', 'end'), (JOSEON, 'party', 'start')], 'Yi Seong-gye deposed Gongyang and took the throne.', '李成桂废恭让王即位。', src='enwiki;britannica')
ev('Siege of Gangdong', '江东城之围', 'evt.siege', 1218, 1219, [(LL, 'party', 'end'), (EL, 'party'), (GOR, 'party'), (MONG, 'party'), (EX, 'party')], 'Mongol, Eastern Liao, Eastern Xia and Goryeo forces besieged the Khitan rebels in Gangdong; Yelü Hanshe killed himself.', '蒙古、东辽、东夏与高丽联军围契丹余众于江东城；耶律喊舍自杀。')
# Dali and Dazhong
ev('Yang Yizhen\'s usurpation', '杨义贞篡位', 'evt.coup', 1080, 1080, [(DALI, 'party', 'phase')], 'Yang Yizhen killed Duan Lianyi; Gao Zhisheng defeated him and restored the Duan.', '杨义贞弑段廉义；高智昇讨平之，复立段氏。')
ev('Gao Shengtai\'s seizure of the throne', '高昇泰篡位', 'evt.coup', 1094, 1094, [(DALI, 'party', 'end'), (DZ, 'party', 'start')], 'The chancellor Gao Shengtai made Duan Zhengming abdicate and named the state Dazhong.', '相国高昇泰迫段正明禅位，改国号大中。')
ev('Restoration of the Duan', '段氏复位', 'evt.restoration', 1096, 1096, [(DZ, 'party', 'end'), (DALI, 'party', 'start')], 'Gao Taiming carried out his father\'s wish and placed Duan Zhengchun on the throne.', '高泰明遵父遗命，立段正淳。')
ev('Mongol conquest of the Dali Kingdom', '蒙古灭大理', 'evt.invasion', 1253, 1254, [(DALI, 'party', 'end'), (MONG, 'party')], 'Kublai crossed the Jinsha River and took Dali; Duan Xingzhi was captured at Shanchan.', '忽必烈渡金沙江取大理；段兴智于鄯阐被擒。', src='enwiki;britannica')
# Northern Song and Western Xia
ev('Li Jiqian\'s revolt', '李继迁起兵', 'evt.revolt', 982, 982, [(WX, 'party', 'start'), (NS, 'party')], 'When Li Jipeng surrendered the Dingnan Circuit to Song, his cousin Li Jiqian fled to the Ordos and rallied the Tangut tribes.', '李继捧以定难军降宋，其族弟李继迁出奔地斤泽，号召党项诸部。', src='enwiki;chc6')
ev('Capture of Lingzhou', '李继迁取灵州', 'evt.siege', 1002, 1002, [(WX, 'party'), (NS, 'party')], 'Li Jiqian took Lingzhou from Song and made it his seat (Xiping).', '李继迁攻克宋之灵州，以为治所（西平府）。')
ev('Yuanhao\'s proclamation as emperor', '元昊称帝', 'evt.reform', 1038, 1038, [(WX, 'party', 'phase' if XA else 'start'), (NS, 'affected')], 'Li Yuanhao proclaimed himself emperor of Great Xia and broke with Song.', '李元昊称帝，国号大夏，与宋决裂。', src='enwiki;britannica')
ev('Song–Xia war of 1040–1044', '宋夏战争（1040—1044年）', 'evt.war', 1040, 1044, [(WX, 'party'), (NS, 'party')], 'Yuanhao defeated Song at Sanchuankou, Haoshuichuan and Dingchuan; peace with annual Song gifts (1044).', '元昊败宋于三川口、好水川、定川；1044年议和，宋岁赐。', src='enwiki;britannica')
ev('Qingli reforms', '庆历新政', 'evt.reform', 1043, 1045, [(NS, 'party')], 'Fan Zhongyan\'s programme of administrative and educational reform, soon abandoned.', '范仲淹推行之吏治与教育改革，旋即中止。')
ev('New Policies', '王安石变法', 'evt.reform', 1069, 1085, [(NS, 'party')], 'Wang Anshi\'s reforms of finance, the army, the militia and the examinations.', '王安石之财政、军事、保甲与科举改革。', src='enwiki;britannica')
ev('Song offensive against Western Xia', '宋攻西夏', 'evt.war', 1081, 1082, [(NS, 'party'), (WX, 'party')], 'A five-route Song invasion failed at Lingzhou (1081) and Yongle (1082).', '宋五路伐夏，灵州（1081年）、永乐（1082年）皆败。')
ev('Pingxia war', '平夏城之战', 'evt.war', 1097, 1099, [(WX, 'party', 'phase'), (NS, 'party')], 'Song advanced and fortified Pingxia and defeated the Xia counter-attack (1098); peace followed (1099), and the regent Empress Dowager Liang died.', '宋筑平夏城，败夏军反攻（1098年）；1099年议和，梁太后卒。')
ev('Fang La rebellion', '方腊起义', 'evt.revolt', 1120, 1121, [(NS, 'party')], 'A rising in Zhejiang against the Flower and Rock levies.', '浙江民众反抗花石纲之起义。')
ev('Jingkang incident', '靖康之变', 'evt.invasion', 1125, 1127, [(NS, 'party', 'end'), (JIN, 'party')], 'The Jin besieged and took Kaifeng and carried off Huizong, Qinzong and the court.', '金军围攻并攻陷开封，掳徽、钦二帝及宗室北去。', src='enwiki;britannica')
# Southern Song and Jin
ev('Enthronement of Gaozong', '高宗即位', 'evt.restoration', 1127, 1127, [(SS, 'party', 'start')], 'Zhao Gou, the only son of Huizong left free, was enthroned at Yingtian.', '徽宗诸子中唯赵构未被掳，于应天府即位。', src='enwiki;britannica')
ev('Battle of Huangtiandang', '黄天荡之战', 'evt.battle', 1130, 1130, [(SS, 'party'), (JIN, 'party')], 'Han Shizhong\'s fleet trapped the Jin army on the Yangtze for weeks.', '韩世忠水军困金军于长江数十日。')
ev('Treaty of Shaoxing', '绍兴和议', 'evt.treaty', 1141, 1142, [(SS, 'party'), (JIN, 'party')], 'Song ceded the land north of the Huai, called itself a subject of the Jin and paid tribute; Yue Fei was executed.', '宋割淮北，向金称臣纳贡；岳飞被害。', src='enwiki;britannica')
ev('Tianjuan reforms', '天眷改制', 'evt.reform', 1138, 1138, [(JIN, 'party')], 'Xizong replaced the Jurchen council of chiefs with Tang–Song style ministries.', '熙宗以唐宋式官制取代勃极烈制。')
ev('Battle of Caishi', '采石之战', 'evt.battle', 1161, 1161, [(SS, 'party'), (JIN, 'party')], 'Yu Yunwen\'s paddle-wheel ships stopped Hailing\'s crossing of the Yangtze; Hailing was murdered by his officers.', '虞允文以车船阻海陵王渡江；海陵王为部将所杀。')
ev('Longxing peace', '隆兴和议', 'evt.treaty', 1164, 1165, [(SS, 'party'), (JIN, 'party')], 'Song became the Jin emperor\'s "nephew" instead of a subject, with lower payments.', '宋改称侄而不再称臣，岁币减少。')
ev('Kaixi war', '开禧北伐', 'evt.war', 1206, 1208, [(SS, 'party'), (JIN, 'party')], 'Han Tuozhou\'s offensive against the Jin failed; his head was sent to the Jin for peace.', '韩侂胄北伐失败，其首级被送金以求和。')
ev('Battle of Yehuling', '野狐岭之战', 'evt.battle', 1211, 1211, [(JIN, 'party', 'phase'), (MONG, 'party')], 'Genghis Khan destroyed the main Jin field army north of Zhongdu.', '成吉思汗于中都以北全歼金军主力。', src='enwiki;britannica')
ev('Mongol siege of Kaifeng', '蒙古围汴京', 'evt.siege', 1232, 1233, [(JIN, 'party'), (MONG, 'party')], 'After Sanfengshan the Mongols besieged Kaifeng, defended with thunder-crash bombs; Aizong fled to Caizhou.', '三峰山之战后蒙古围汴京，金军以震天雷守城；哀宗奔蔡州。')
ev('Siege of Caizhou', '蔡州之战', 'evt.siege', 1233, 1234, [(JIN, 'party', 'end'), (SS, 'party'), (MONG, 'party')], 'Mongol and Song armies took Caizhou; Aizong killed himself and Mo died in the fighting.', '蒙宋联军破蔡州；哀宗自杀，末帝死于乱军。', src='enwiki;britannica')
ev('Recovery of the three capitals', '端平入洛', 'evt.war', 1234, 1234, [(SS, 'party', 'phase'), (MONG, 'party')], 'Song troops occupied Kaifeng and Luoyang after the fall of Jin and were driven out by the Mongols, opening the war.', '金亡后宋军进占汴、洛，为蒙古击退，宋蒙战争由此开始。')
ev('Siege of Diaoyu Fortress', '钓鱼城之战', 'evt.siege', 1259, 1259, [(SS, 'party'), (MONG, 'party')], 'The fortress held; the Great Khan Möngke died during the siege.', '钓鱼城坚守不下；蒙哥汗死于围城中。')
ev('Battle of Xiangyang', '襄阳之战', 'evt.siege', 1267, 1273, [(SS, 'party'), (YUAN, 'party')], 'A six-year Yuan siege took Xiangyang and Fancheng, opening the Yangtze.', '元军围襄阳、樊城六年，破之，长江门户洞开。', src='enwiki;britannica')
ev('Surrender of Lin\'an', '临安投降', 'evt.invasion', 1276, 1276, [(SS, 'party', 'phase'), (YUAN, 'party')], 'Grand Empress Dowager Xie surrendered the capital and Gongdi to Bayan.', '谢太皇太后率恭帝以临安降伯颜。', src='enwiki;britannica')
ev('Battle of Yamen', '崖山海战', 'evt.battle', 1279, 1279, [(SS, 'party', 'end'), (YUAN, 'party')], 'The Yuan fleet destroyed the loyalist fleet; Lu Xiufu drowned with the boy emperor.', '元军击溃宋军水师；陆秀夫负幼帝投海。', src='enwiki;britannica')
# Western Xia, Khamag Mongol and the north-east
ev('Mongol siege of Zhongxing', '蒙古围中兴府', 'evt.siege', 1209, 1210, [(WX, 'party', 'phase'), (MONG, 'party')], 'Genghis Khan besieged the Xia capital and tried to flood it; Li Anquan submitted with tribute and a princess.', '成吉思汗围中兴府，欲引水灌城；李安全纳贡献女请降。', src='enwiki;britannica')
ev('Mongol conquest of Western Xia', '蒙古灭西夏', 'evt.invasion', 1226, 1227, [(WX, 'party', 'end'), (MONG, 'party')], 'After Xia refused troops, Genghis Khan destroyed its cities; the last emperor surrendered and was killed.', '西夏拒绝出兵，成吉思汗屠灭其诸城；末帝出降被杀。', src='enwiki;britannica')
ev('Jin campaigns against the Mongols', '金与蒙古之战', 'evt.war', 1135, 1147, [(KM, 'party'), (JIN, 'party')], 'Khabul Khan repelled the Jin armies; the Jin recognised him as ruler of the Mongols (1146/1147).', '合不勒汗击退金军；金承认其为蒙古之主（1146/1147年）。')
ev('Death of Yesügei', '也速该之死', 'evt.assassination', 1171, 1171, [(KM, 'party', 'end')], 'Yesügei was poisoned by Tatars; his followers abandoned his family.', '也速该为塔塔儿人毒杀；部众离弃其家。')
ev('Battle of Chakirmaut', '纳忽崖之战', 'evt.battle', 1204, 1204, [(KM, 'party')], 'Temüjin destroyed the Naiman, the last great rival on the steppe.', '铁木真击灭乃蛮，草原最后之强敌。')
ev('Kurultai of 1206', '1206年忽里勒台', 'evt.unification', 1206, 1206, [(KM, 'party', 'end'), (MONG, 'party')], 'The assembly on the Onon proclaimed Temüjin Chinggis Khan of the Yeke Mongol Ulus.', '斡难河畔大会尊铁木真为成吉思汗，建大蒙古国。', src='enwiki;britannica')
ev('Yelü Liuge\'s rising', '耶律留哥起兵', 'evt.revolt', 1212, 1213, [(EL, 'party', 'start'), (JIN, 'party')], 'The Khitan commander Yelü Liuge rose against the Jin with Mongol support and took the title King of Liao.', '契丹将领耶律留哥借蒙古之助叛金，称辽王。')
ev('Puxian Wannu\'s rising', '蒲鲜万奴叛金', 'evt.revolt', 1215, 1215, [(EX, 'party', 'start'), (JIN, 'party')], 'The Jin commander in Liaodong proclaimed the kingdom of Dazhen at Dongjing.', '金辽东将领蒲鲜万奴于东京建大真国。')
ev('Yelü Sibu\'s proclamation', '耶律厮不称帝', 'evt.revolt', 1216, 1216, [(LL, 'party', 'start'), (EL, 'party')], 'Opponents of Liuge\'s Mongol alliance made his brother Sibu emperor.', '反对留哥亲蒙之众拥其弟厮不称帝。')
ev('Mongol conquest of Eastern Xia', '蒙古灭东夏', 'evt.invasion', 1233, 1233, [(EX, 'party', 'end'), (MONG, 'party')], 'Güyük took the Eastern Xia capitals and executed Puxian Wannu.', '贵由攻破东夏诸都，斩蒲鲜万奴。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(LIAO, 'Liao Dynasty', 'Q4958', 'same', 'Snapshots 911–1125', '快照为911—1125年'),
      (GOR, 'Goryeo', 'Q28208', 'same', 'Snapshots 922–1394; the polygons run through the Yuan dependency (1270–1356), which is a gap here', '快照为922—1394年；多边形贯穿依附元朝时期（1270—1356年），本库作中断'),
      (DALI, 'Kingdom of Dali', 'Q26472', 'same', 'Snapshots 947–1259, including Dazhong (1094–1096)', '快照为947—1259年，含大中（1094—1096年）'),
      (DZ, 'Kingdom of Dali', 'Q26472', 'part', 'Dazhong lies inside Cliopatria\'s Kingdom of Dali', '大中在Cliopatria之大理国实体之内'),
      (NS, 'Northern Song', 'Q7462', 'same', 'Snapshots 961–1138 (drawn past the 1127 end)', '快照为961—1138年（绘至1127年以后）'),
      (SS, 'Southern Song', 'Q7462', 'same', 'Snapshots 1139–1278', '快照为1139—1278年'),
      (WX, 'Western Xia', 'Q7427', 'same', 'Snapshots 990–1226', '快照为990—1226年'),
      (JIN, 'Great Jin', 'Q5066', 'same', 'Snapshots 1126–1235', '快照为1126—1235年')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #2 Tang (P00266-05),
#     #3 Northern Song (this batch), #4 Joseon (P00681-01), #5 Kamakura (P00544-02), #6 Western Qin (P00188-04), #12 Rouran, #13 Mongol Empire; S90a Military yardstick;
#     Xuhui's S97 guidance: be sparing with A and S, and flag candidates for Stage 3C rather than grading them up)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
RAT, CAL = {}, {}
def flag(pid, i, en, zh):
    CAL[(pid, i)] = ('Calibration flag (Stage 3C): ' + en, '校准标记（第3C阶段）：' + zh)
LIAO_R = ([dict(econ=ORD, mil=G('B', 'Subdued the Xi, Shiwei and Jurchen tribes and raided the Chinese frontier.', '征服奚、室韦、女真诸部，侵掠中原边境。'), cult=C_LE(), tech=STD,
                gov=G('C', 'A tribal confederation shaken by three revolts of the khagan\'s brothers.', '部落联盟，可汗诸弟三度叛乱。'), soc=C_LE())] if LA else []) + [
    dict(econ=G('B', 'Walled towns of settled Chinese and Balhae subjects beside the pastoral economy.', '游牧经济之外，设汉人与渤海人之城郭农耕。'), mil=G('B', 'Conquered Balhae (926), won the Sixteen Prefectures (938) and took Kaifeng (947).', '灭渤海（926年），得燕云十六州（938年），入开封（947年）。'),
         cult=G('B', 'Created the Khitan large (920) and small scripts.', '创制契丹大字（920年）与小字。'), tech=STD, gov=G('C', 'Imperial institutions built on the tribal order.', '于部落体制之上建立帝制。'), soc=ORD),
    dict(econ=G('B', 'Farming and trade of the Sixteen Prefectures.', '燕云十六州之农业与商贸。'), mil=G('B', 'Defeated Song at the Gaoliang River (979) but lost three prefectures to Later Zhou (959).', '高梁河败宋（979年），然失三州于后周（959年）。'), cult=ORD, tech=STD,
         gov=G('C', 'The dual administration took shape, but two emperors were murdered.', '南北面官制度成形，然二帝遇弑。'), soc=ORD),
    dict(econ=G('B', 'Song silk and silver after Chanyuan; markets on the frontier.', '澶渊之盟后得宋岁币绢银；边境互市。'), mil=G('A', 'The leading army of East Asia: beat Song repeatedly and imposed the Chanyuan payments (1005).', '东亚最强之军：屡败宋军，迫成澶渊岁币（1005年）。'),
         cult=G('B', 'Buddhist building: the Guanyin Pavilion of Dule Temple (984).', '佛寺营建：独乐寺观音阁（984年）。'), tech=STD,
         gov=G('B', 'Empress Dowager Chengtian and Han Derang reformed law and opened examinations.', '承天太后与韩德让修订律法，开科取士。'), soc=ORD),
    dict(econ=G('B', 'Higher Song payments (1042) and steady trade.', '宋增岁币（1042年），贸易稳定。'), mil=G('B', 'Forced Western Xia into vassalage (1049) after a defeat at Hequ (1044).', '河曲之败（1044年）后，终迫西夏称臣（1049年）。'),
         cult=G('B', 'The Liao Tripitaka and Khitan Buddhist scholarship.', '刻印辽藏，契丹佛学兴盛。'), tech=G('B', 'The Yingxian Wooden Pagoda (1056), the tallest wooden building of its age.', '应县木塔（1056年），为当时最高之木构建筑。'),
         gov=G('C', 'Yelü Yixin\'s intrigues and the murder of the heir (1077).', '耶律乙辛擅权，太子被害（1077年）。'), soc=ORD),
    dict(econ=C_LE('famine and war in the last years.', '末年饥荒与战乱。'), mil=G('D', 'Routed by the Jurchen at Hubudagang (1115) and lost all five capitals.', '护步达冈为女真所败（1115年），五京尽失。'), cult=ORD, tech=STD,
         gov=G('D', 'Tianzuo\'s neglect and purges drove commanders to the Jin.', '天祚帝荒政滥诛，将帅相继降金。'), soc=G('C', 'Famine and flight as the state collapsed.', '国家崩溃之际饥荒与流亡。'))]
RAT[LIAO] = LIAO_R
flag(LIAO, 1 if LA else 0, 'Military B, possible A (Balhae, the Sixteen Prefectures and Kaifeng).', '军事B，或可为A（灭渤海、得燕云、入开封）。')
RAT[GOR] = [dict(econ=ORD, mil=G('B', 'Unified the Later Three Kingdoms (936).', '统一后三国（936年）。'), cult=G('B', 'State Buddhism and the Ten Injunctions; Goryeo absorbed Balhae\'s elite.', '国家佛教与《训要十条》；吸纳渤海遗民精英。'), tech=STD,
                 gov=G('B', 'Gwangjong\'s slave review (956) and civil examinations (958).', '光宗奴婢按检（956年），开科取士（958年）。'), soc=ORD),
            dict(econ=ORD, mil=G('B', 'Repelled three Liao invasions, decisively at Gwiju (1019).', '击退辽三次入侵，龟州大捷（1019年）。'), cult=G('B', 'National Academy (992); the first Tripitaka carving began (1011).', '国子监（992年）；始雕初雕大藏经（1011年）。'), tech=G('B', 'Large-scale woodblock printing of the first Tripitaka.', '大规模雕版刊刻初雕大藏经。'),
                 gov=G('B', 'Seongjong\'s Confucian centralisation in twelve provinces.', '成宗以儒家制度集权，设十二牧。'), soc=G('B', 'Relief granaries (Uichang) set up in 986.', '986年设义仓。')),
            dict(econ=G('B', 'Trade with Song merchants at Byeongnando.', '碧澜渡与宋商贸易。'), mil=G('C', 'Yun Gwan\'s nine forts against the Jurchen were given back (1109).', '尹瓘所筑东北九城归还女真（1109年）。'),
                 cult=G('B', 'Celadon at its height; Kim Bu-sik\'s Samguk sagi (1145).', '青瓷臻于极盛；金富轼《三国史记》（1145年）。'), tech=G('B', 'Inlaid celadon and the completed first Tripitaka (1087).', '镶嵌青瓷；初雕大藏经告成（1087年）。'),
                 gov=G('B', 'Munjong\'s institutions; aristocratic factions in the 1120s–1130s.', '文宗典章；1120至1130年代门阀之争。'), soc=ORD),
            dict(econ=ORD, mil=ORD, cult=ORD, tech=STD, gov=G('D', 'Generals deposed kings and killed one another.', '武将废立国王，相互残杀。'), soc=G('D', 'Slave and peasant revolts across the country.', '奴婢与农民起义遍及全国。')),
            dict(econ=ORD, mil=G('C', 'Suppressed revolts; overrun by the Mongols (1231).', '镇压叛乱；为蒙古所侵（1231年）。'), cult=G('B', 'Jinul\'s Seon Buddhism and Yi Gyu-bo\'s writing.', '知讷之禅宗与李奎报之诗文。'), tech=STD,
                 gov=G('C', 'A stable hereditary dictatorship beside puppet kings.', '傀儡国王之旁有稳定之世袭专政。'), soc=G('C', 'Manjeok\'s slave conspiracy (1198) crushed.', '万积奴婢之谋（1198年）被镇压。')),
            dict(econ=G('D', 'Six invasions laid the mainland waste.', '六次入侵，本土残破。'), mil=G('B', 'Held out on Ganghwa against the Mongols for 27 years.', '据江华岛抗蒙二十七年。'), cult=G('B', 'The Tripitaka Koreana (1236–1251), still preserved at Haeinsa.', '高丽大藏经（1236—1251年），至今存于海印寺。'),
                 tech=G('B', 'Books printed with metal movable type by 1234, the earliest recorded.', '1234年前已用金属活字印书，为最早之记载。'), gov=G('C', 'Military rule from an island refuge.', '武臣政权据岛执政。'), soc=G('D', 'Mass captivity and famine on the mainland.', '本土大批人口被掳，饥荒。')),
            dict(econ=ORD, mil=G('B', 'Recovered the north-east (1356) and repelled the Red Turbans (1359, 1361).', '收复东北（1356年），击退红巾军（1359、1361年）。'), cult=G('B', 'Neo-Confucian scholars; the Jikji printed with metal type (1377).', '性理学兴起；以金属活字印《直指》（1377年）。'),
                 tech=G('B', 'Metal movable type and gunpowder weapons (Choe Mu-seon, 1377).', '金属活字与火器（崔茂宣，1377年）。'), gov=G('C', 'Sin Don\'s reforms failed; Gongmin was murdered (1374).', '辛旽改革失败；恭愍王遇弑（1374年）。'), soc=G('C', 'Japanese pirate raids on the coasts.', '倭寇侵扰沿海。')),
            dict(econ=G('C', 'The land reform (1391) redistributed estates.', '科田法（1391年）重新分配田产。'), mil=G('C', 'Repelled pirates; turned back from Liaodong.', '击退倭寇；自辽东回军。'), cult=ORD, tech=STD,
                 gov=G('C', 'Yi Seong-gye made and unmade kings.', '李成桂废立国王。'), soc=ORD)]
flag(GOR, 2, 'Culture B, possible A (Goryeo celadon; the Samguk sagi).', '文化B，或可为A（高丽青瓷；《三国史记》）。')
flag(GOR, 5, 'Technology B, possible A (the earliest recorded metal movable type).', '技术B，或可为A（最早有记载之金属活字）。')
RAT[DALI] = [dict(econ=ORD, mil=ORD, cult=G('B', 'Esoteric Buddhist kingship; kings abdicated to become monks.', '密宗佛教王权；国王禅位为僧。'), tech=STD, gov=G('C', 'Duan kings with eight prefectures and Nanzhao offices.', '段氏设八府，沿南诏官制。'), soc=C_LE()),
             dict(econ=ORD, mil=ORD, cult=ORD, tech=STD, gov=G('D', 'A king murdered (1080); the Gao chancellors took control.', '国王遇弑（1080年）；高氏相国掌权。'), soc=C_LE()),
             dict(econ=G('B', 'Horse markets with Southern Song at Hengshan.', '与南宋于横山开马市。'), mil=ORD, cult=G('B', 'Buddhist temples and steles under the Gao.', '高氏营建佛寺、立碑。'), tech=STD, gov=G('C', 'Kings in name under the Gao chancellors.', '高氏相国当政，段氏为名义国王。'), soc=C_LE()),
             dict(econ=G('B', 'Trade in horses and goods with Song and the south-west.', '与宋及西南诸地之马匹与货物贸易。'), mil=G('C', 'Fell to Kublai\'s invasion (1253–1254).', '亡于忽必烈之征伐（1253—1254年）。'), cult=G('B', 'Zhang Shengwen\'s Long Roll of Buddhist Images (1172–1176).', '张胜温《画梵像》长卷（1172—1176年）。'), tech=STD,
                  gov=G('C', 'Rival Gao branches under nominal Duan kings.', '高氏诸支相争，段氏为名义国王。'), soc=C_LE())]
RAT[DZ] = [dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=STD, gov=G('C', 'A chancellor\'s usurpation, reversed at his death.', '相国篡位，卒后还政。'), soc=C_LE())]
ANC3 = dict(econ=G('A', 'Jiaozi, the first state paper money (1024); the most urbanised economy of its age; Song coins circulated across East Asia.', '交子（1024年）为首种官方纸币；城市化冠绝当时；宋钱通行东亚。'),
            mil=G('C', 'Held its frontiers but paid annual subsidies to the Liao (1005) and Western Xia.', '守土而无力开拓，向辽（1005年澶渊之盟）、西夏输纳岁币。'),
            cult=G('A', 'Neo-Confucianism, printed classics and Song painting shaped Korea, Japan and Vietnam.', '理学、刻本经籍与宋画深刻影响高丽、日本、越南。'),
            tech=G('S', 'First gunpowder formulas (Wujing Zongyao, 1044), Bi Sheng\'s movable type and the mariner\'s compass transformed the world.', '火药配方首载《武经总要》（1044年），毕昇活字与航海罗盘改变世界。'),
            gov=G('A', 'Mature examination bureaucracy under civilian control; Wang Anshi\'s reforms; stable succession.' if SA3 else 'Mature examination bureaucracy under civilian control; Fan Zhongyan\'s Qingli reforms (1043); stable succession.',
                  '科举官僚成熟、文官治国；王安石变法；皇位更替平稳。' if SA3 else '科举官僚成熟、文官治国；范仲淹庆历新政（1043年）；皇位更替平稳。'),
            soc=G('A', 'Ever-normal and charity granaries, public pharmacies and almshouses; prefectural schools ordered in the Qingli reforms (1044).' if SA3 else 'Ever-normal and charity granaries and Fan Zhongyan\'s charitable clan estate; prefectural schools ordered in the Qingli reforms (1044).',
                  '常平仓、广惠仓、惠民药局与居养院；庆历诏州县立学（1044年）。' if SA3 else '常平仓、广惠仓与范氏义庄；庆历诏州县立学（1044年）。'))
NS1 = dict(econ=G('B', 'Recovery and a unified market after the southern conquests.', '平定南方后经济恢复，市场统一。'), mil=G('B', 'Reunited China (963–979) but lost to the Liao (979, 986).', '统一中国（963—979年），然两败于辽（979、986年）。'),
           cult=G('B', 'The Taiping yulan and the great compilations of the 980s.', '《太平御览》等980年代大型类书。'), tech=G('B', 'The Kaibao Tripitaka printed from woodblocks (971–983).', '雕版刊印开宝藏（971—983年）。'),
           gov=G('B', 'Civil rule over the generals; the examinations expanded.', '以文制武；扩大科举。'), soc=G('B', 'Ever-normal granaries restored (992).', '恢复常平仓（992年）。'))
NS_LAST = dict(econ=G('A', 'Kaifeng above a million people; paper money and nationwide trade.', '开封人口逾百万；纸币与全国贸易。'), mil=G('D', 'Lost Kaifeng and two emperors to the Jin (1127).', '为金所破开封、掳二帝（1127年）。'),
               cult=G('A', 'Huizong\'s painting academy and Zhang Zeduan\'s Along the River.', '徽宗画院与张择端《清明上河图》。'), tech=G('B', 'Advanced crafts; Ru and Ding wares.', '工艺精良；汝窑、定窑。'),
               gov=G('D', 'Cai Jing\'s faction and the Flower and Rock levies.', '蔡京专权与花石纲之扰。'), soc=G('C', 'Paupers\' hospitals and cemeteries (1102–1104), but Fang La\'s rising.', '安济坊与漏泽园（1102—1104年），然有方腊起义。'))
NS_67 = dict(econ=G('A', 'Green-sprouts loans and state trade in the most commercial economy of its time.', '青苗法与市易法，经济商业化冠绝当时。'), mil=G('C', 'Defeated at Lingzhou (1081) and Yongle (1082).', '灵州（1081年）、永乐（1082年）两败。'),
             cult=G('A', 'Su Shi, Sima Guang\'s Zizhi tongjian (1084) and Shen Kuo.', '苏轼、司马光《资治通鉴》（1084年）与沈括。'), tech=G('A', 'Su Song\'s astronomical clock tower (1092); Shen Kuo describes the magnetic compass.', '苏颂水运仪象台（1092年）；沈括记述指南针。'),
             gov=G('B', 'Reforms and reversals between the New and Old parties.', '新旧党争，变法与更化反复。'), soc=G('B', 'Relief and almshouses (1098) amid factional swings.', '党争之中有赈济与居养院（1098年）。'))
RAT[NS] = [NS1, ANC3, NS_LAST] if SA3 else [NS1, ANC3, NS_67, NS_LAST]
RAT[SS] = [dict(econ=G('B', 'Rebuilt in the south; maritime trade grew at Quanzhou and Mingzhou.', '南方重建；泉州、明州海外贸易兴起。'), mil=G('B', 'Held the Huai line; Yue Fei\'s victories and Caishi (1161).', '守住淮河一线；岳飞之捷与采石之战（1161年）。'),
                 cult=G('B', 'Li Qingzhao and the Southern Song academy painters.', '李清照与南宋画院画家。'), tech=G('B', 'Fire lances (1132) and paddle-wheel warships.', '火枪（1132年）与车船。'),
                 gov=G('C', 'Qin Hui\'s dominance and the execution of Yue Fei (1142).', '秦桧专权，岳飞被害（1142年）。'), soc=G('C', 'Refugees from the north and war levies.', '北方流民与战时赋役。')),
           dict(econ=G('A', 'Paper huizi, Quanzhou\'s overseas trade and the richest commercial economy of its age.', '会子纸币，泉州海外贸易，商业经济冠绝当时。'), mil=G('C', 'Han Tuozhou\'s war on the Jin failed (1206–1208).', '韩侂胄北伐失败（1206—1208年）。'),
                cult=G('A', 'Zhu Xi\'s Neo-Confucian synthesis, the orthodoxy of East Asia for seven centuries.', '朱熹集理学之大成，为东亚七百年之正统。'), tech=G('B', 'Compass navigation and gunpowder weapons.', '罗盘导航与火药兵器。'),
                gov=G('B', 'Xiaozong\'s revival; powerful chancellors afterwards.', '孝宗中兴；其后权相当政。'), soc=G('B', 'Community granaries (shecang) and relief institutions.', '社仓与诸赈济机构。')),
           dict(econ=G('B', 'Lin\'an the largest city, but inflation and Jia Sidao\'s public fields (1263).', '临安为最大城市，然通货膨胀，贾似道行公田法（1263年）。'), mil=G('B', 'Held the Mongols for four decades; Diaoyu (1259).', '抗蒙四十余年；钓鱼城（1259年）。'),
                cult=G('B', 'Neo-Confucian orthodoxy established (1241).', '理学定为官学（1241年）。'), tech=G('B', 'Gunpowder bombs and fortress engineering.', '火药炸弹与城防工程。'),
                gov=G('C', 'Jia Sidao\'s ministry and court factions.', '贾似道当政与朝廷党争。'), soc=G('C', 'Inflation and war levies.', '通胀与战时赋役。')),
           dict(econ=G('D', 'Coastal refuges only.', '仅据沿海避难之地。'), mil=G('D', 'Destroyed at Yamen (1279).', '崖山覆灭（1279年）。'), cult=ORD, tech=STD, gov=G('D', 'A court of child emperors at sea.', '海上幼主朝廷。'), soc=G('D', 'Flight and slaughter in the south.', '南方流离与屠戮。'))]
flag(SS, 1, 'Culture A, possible S (Zhu Xi\'s Neo-Confucianism).', '文化A，或可为S（朱熹理学）。')
RAT[JIN] = [dict(econ=ORD, mil=G('A', 'Destroyed the Liao (1125) and took northern China (1127) within a decade.', '十年之间灭辽（1125年）并取中国北方（1127年）。'), cult=G('C', 'The Jurchen large script (1119).', '女真大字（1119年）。'), tech=STD,
                 gov=G('C', 'A council of Jurchen chiefs and mengan-mouke units.', '勃极烈会议与猛安谋克。'), soc=G('D', 'Devastation and mass deportations in the north.', '北方残破，人口大批被掳。')),
            dict(econ=G('B', 'North China\'s farming recovered.', '华北农业恢复。'), mil=G('B', 'Held the north by the Treaty of Shaoxing; failed at Caishi (1161).', '以绍兴和议保有北方；采石之败（1161年）。'), cult=ORD, tech=STD,
                 gov=G('C', 'Tang–Song style ministries (1138), but Hailing\'s purges.', '仿唐宋设官（1138年），然海陵王滥杀。'), soc=ORD),
            dict(econ=G('B', 'Recovery: 53.5 million people registered in 1207.', '经济恢复：1207年在籍5350万人。'), mil=G('B', 'Defeated Han Tuozhou\'s invasion (1206–1208).', '击退韩侂胄北伐（1206—1208年）。'), cult=G('B', 'Jin drama (zhugongdiao) and a revival of letters.', '金代诸宫调与文学复兴。'),
                 tech=G('C', 'The Lugou Bridge (1192); standard crafts.', '卢沟桥（1192年）；通行工艺。'), gov=G('B', 'Shizong\'s frugal and stable reign.', '世宗节俭，政局安定。'), soc=G('B', 'Granaries and a stable countryside.', '常平仓，乡村安定。')),
            dict(econ=G('D', 'The north lost; Henan ruined by war and plague.', '北方沦陷；河南毁于战乱与瘟疫。'), mil=G('C', 'Resisted for 23 years; routed at Sanfengshan (1232).', '抵抗二十三年；三峰山大败（1232年）。'), cult=ORD,
                 tech=G('B', 'Thunder-crash bombs and fire lances at Kaifeng (1232).', '汴京之守用震天雷与飞火枪（1232年）。'), gov=G('D', 'A shrinking court at war with Mongols and Song.', '朝廷日蹙，与蒙、宋两面作战。'), soc=G('D', 'Siege, famine and plague at Kaifeng (1232–1233).', '汴京围城、饥荒与瘟疫（1232—1233年）。'))]
flag(JIN, 0, 'Military A (the conquest of the Liao and northern Song).', '军事A（灭辽、取北宋）。')
WX_R = ([dict(econ=G('C', 'Horses, salt and the Hexi trade.', '马匹、青盐与河西贸易。'), mil=G('B', 'Won the Ordos from Song (982–1004) and the Hexi corridor from the Uyghurs.', '自宋夺鄂尔多斯（982—1004年），自回鹘夺河西走廊。'), cult=G('B', 'The Tangut script (1036).', '创制西夏文字（1036年）。'), tech=STD,
                 gov=G('C', 'Tribal chiefs under the Li house; Song-style offices from 1032.', '李氏统领诸部首领；1032年起仿宋设官。'), soc=C_LE())] if XA else []) + [
    dict(econ=G('C', 'War and the closing of Song markets.', '战争与宋关闭榷场。'), mil=G('B', 'Beat Song at Sanchuankou, Haoshuichuan and Dingchuan and Liao at Hequ (1044).', '败宋于三川口、好水川、定川，败辽于河曲（1044年）。'),
         cult=G('B', 'The Tangut script in official use.', '西夏文行于官府。'), tech=STD, gov=G('B', 'Tangut and Song-style offices; Yuanhao\'s centralising reforms.', '党项与宋式官制并行；元昊集权改革。'), soc=C_LE()),
    dict(econ=ORD, mil=G('B', 'Repulsed Song at Lingzhou (1081) and won at Yongle (1082).', '灵州退宋军（1081年），永乐大捷（1082年）。'), cult=G('B', 'The Tangut translation of the Buddhist canon (1038–1090).', '西夏文佛经翻译（1038—1090年）。'), tech=STD,
         gov=G('C', 'Consort clans ruled for three child emperors.', '三朝幼主，母党专政。'), soc=ORD),
    dict(econ=G('B', 'Farming in the Ningxia plain and Hexi trade.', '宁夏平原农业与河西贸易。'), mil=ORD, cult=G('B', 'Renzong\'s schools (1144) and Tangut printing.', '仁宗兴学（1144年），西夏文刻书。'), tech=G('B', 'Printing in Tangut, including movable type.', '西夏文印刷，包括活字。'),
         gov=G('B', 'The Tiansheng law code under Renzong.', '仁宗颁行《天盛律令》。'), soc=C_LE()),
    dict(econ=G('D', 'War and the siege floods ruined the plain.', '战争与灌城之水毁坏平原。'), mil=G('C', 'Resisted, submitted, then was destroyed.', '抵抗、臣服，终被灭。'), cult=ORD, tech=STD, gov=G('D', 'Coups (1206, 1211) and divided counsels.', '政变迭起（1206、1211年），朝议分裂。'), soc=G('D', 'Mass killing at the conquest (1227).', '亡国时惨遭屠戮（1227年）。'))]
RAT[WX] = WX_R
flag(WX, 1 if XA else 0, 'Military B, possible A (victories over both Song and Liao, 1040–1044).', '军事B，或可为A（1040—1044年兼败宋、辽）。')
RAT[KM] = [dict(econ=C_LE(), mil=G('B', 'Repelled the Jin armies (1135–1147).', '击退金军（1135—1147年）。'), cult=C_LE(), tech=STD, gov=G('C', 'Elected khans of the Mongol clans.', '蒙古诸部推举可汗。'), soc=C_LE()),
           dict(econ=C_LE(), mil=ORD, cult=C_LE(), tech=STD, gov=G('D', 'No khan; the clans drifted apart.', '无汗，诸部离散。'), soc=C_LE()),
           dict(econ=C_LE(), mil=G('B', 'Destroyed the Tatars, Kereit and Naiman (1202–1204).', '击灭塔塔儿、克烈、乃蛮（1202—1204年）。'), cult=C_LE(), tech=STD,
                gov=G('B', 'Decimal units and the imperial guard replaced clan levies (1204).', '以千户制与怯薛取代氏族兵（1204年）。'), soc=C_LE())]
flag(KM, 2, 'Military B, possible A (Temüjin unified the steppe in three years).', '军事B，或可为A（铁木真三年统一草原）。')
RAT[EL] = [dict(econ=C_LE(), mil=G('C', 'Took Liaodong from the Jin with Mongol help.', '借蒙古之助自金夺辽东。'), cult=C_LE(), tech=STD, gov=G('C', 'A Khitan kingdom allied to the Mongols.', '与蒙古结盟之契丹王国。'), soc=C_LE())]
RAT[LL] = [dict(econ=C_LE(), mil=G('D', 'Driven into Goryeo and destroyed (1219).', '被逐入高丽，终覆灭（1219年）。'), cult=C_LE(), tech=STD, gov=G('D', 'Four rulers in three years, each killed by his rival.', '三年四主，相继被杀。'), soc=C_LE())]
RAT[EX] = [dict(econ=C_LE(), mil=G('C', 'Raided Goryeo and twice revolted against the Mongols.', '侵扰高丽，两叛蒙古。'), cult=C_LE(), tech=STD, gov=G('C', 'A Jurchen kingdom with Jin-style offices.', '沿金制设官之女真王国。'), soc=C_LE())]
SRC_B = (LIAO, GOR, NS, SS, JIN, WX, DALI)
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        i = ids.index(sid)
        if g is ANC3:
            f['note_en'], f['note_zh'] = 'Rubric anchor #3 (docs/rating-rubric.md §5): grades and lines fixed there.', '评级标尺锚点3（docs/rating-rubric.md §5）：等级与理由以该处为准。'
        elif (pid, i) in CAL:
            f['note_en'], f['note_zh'] = CAL[(pid, i)]
        src = 'enwiki;britannica' if pid in SRC_B else 'enwiki'
        d.set_rating(sid, source=src, rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()

# ------------------------------------------------------------------ 12. rubric anchor #3: the re-cut Northern Song phase (§1a Ph9; rubric §5 note)
NSA = PH[NS][1]
p = 'docs/rating-rubric.md'
txt = open(p, encoding='utf-8').read()
old_row = '| 3 | Northern Song · P00426-02 (998–1110) |'
assert old_row in txt
yrs = '997–1100' if SA3 else '997–1067'
pname = 'Zhenzong to Zhezong' if SA3 else 'Zhenzong to Yingzong'
txt = txt.replace(old_row, f'| 3 | Northern Song · {NSA} ({yrs}) |')
txt = txt.replace('**3. Northern Song · Economic and cultural apex (998–1110)**', f'**3. Northern Song · {pname} ({yrs})**', 1)
note3 = (f' *Re-phased in S98 (Ph9): the legacy phase P00426-02 (998–1110) became {NSA} ({yrs}); grades unchanged; '
         + ('the welfare line drops Huizong\'s foundations (after 1100).*' if SA3 else 'the governance and welfare lines now cite the Qingli reforms instead of Wang Anshi\'s reforms and Huizong\'s foundations, which fall in later phases.*'))
txt = txt.replace('— *Song dynasty; Wujing Zongyao; Bi Sheng; Jiaozi (currency)*', '— *Song dynasty; Wujing Zongyao; Bi Sheng; Jiaozi (currency)*.' + note3, 1)
old_s = '- S **A** — State relief granaries, orphanages, public pharmacies and paupers\' hospitals; schools under Huizong. / 常平仓、居养院、惠民药局、安济坊；徽宗兴学。'
assert old_s in txt
txt = txt.replace(old_s, f'- S **A** — {ANC3["soc"][1]} / {ANC3["soc"][2]}')
if not SA3:
    old_g = '- G **A** — Mature examination bureaucracy under civilian control; Wang Anshi\'s reforms; stable succession. / 科举官僚成熟、文官治国；王安石变法；皇位更替平稳。'
    assert old_g in txt
    txt = txt.replace(old_g, f'- G **A** — {ANC3["gov"][1]} / {ANC3["gov"][2]}')
open(p, 'w', encoding='utf-8', newline='').write(txt)
