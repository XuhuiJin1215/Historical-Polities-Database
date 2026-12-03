"""S95 — S3-G01-B6: Northern and Southern dynasties, Sui and the Turkic khaganates (420–640).
PROPOSED 2026-11-09 (report notes/sessions/2026-11-09-S95-G01-B6.md). Template: changes/S94_G01_B5.py.

Polities (12): Song P00208, Southern Qi P00224, Gaochang P00219, Liang P00233, Eastern Wei P00238, Western Wei P00239,
Northern Qi P00243, First Turkic Khaganate P00250, Northern Zhou P00253, Chen P00254, Sui P00262, Eastern Turkic Khaganate P00263.
No `part` questions on the summary page.

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> exclusions -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45). No rubric anchor lies in this batch.

Switches (recommendation first; every alternative tested, see the report):
  D1 Sui end:
      'a' 619: after Emperor Yang's murder at Jiangdu (April 618) the Sui officials at Luoyang enthroned Yang Tong, whose court
          held Luoyang and Henan until Wang Shichong made him abdicate (23 May 619) and proclaimed Zheng (enwiki; Britannica:
          "In the spring of 619 Wang Shichong deposed the puppet Sui prince at Luoyang")
    | 'b' 618: Yang You's abdication to Li Yuan (12 June 618), the conventional end (enwiki, Britannica 581–618); Yang Tong is
          named in the end note as nominal continuation
  D2 Eastern Turkic Khaganate start:
      'a' 603: Yami Qaghan (Qimin), an Ashina prince made khagan by Sui in 599, took the steppe after Tardu's flight (603) and
          ruled it as a nominal Sui vassal with his own army and succession (I1 not breached; T3 does not apply to an insider
          of the ruling house); a nominal `vassal_of` row 603–615
    | 'b' 609: Shibi's accession; Yami's khaganate (599/603–609), created and protected by Sui, fails I2 T3 and is recorded in
          exclusions.csv; one phase 609–630
  D3 Dual rule in the Wei successor states:
      'a' government type `gov.mon.dual` for Eastern Wei 534–550 (Gao Huan, Gao Cheng, Gao Yang), Western Wei 535–557
          (Yuwen Tai, Yuwen Hu) and Northern Zhou 557–572 (Yuwen Hu), as Eastern Han 196–220 and Northern Wei 528–535
    | 'b' autocratic monarchy throughout; the generals are effective-ruler rows only

Run from the repo root:  python changes/S95_G01_B6.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S95_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}
d = Data('.', session='S95')
W = 'enwiki'
SONG, SQ, GC, LIANG, EW, WW, NQ, FT, NZ, CHEN, SUI, ET = (
    'P00208', 'P00224', 'P00219', 'P00233', 'P00238', 'P00239', 'P00243', 'P00250', 'P00253', 'P00254', 'P00262', 'P00263')
ALL = (SONG, SQ, GC, LIANG, EW, WW, NQ, FT, NZ, CHEN, SUI, ET)
NW, RR, WT, TANG, EJ = 'P00190', 'P00201', 'P00264', 'P00266', 'P00171'
SUI1 = 619 if SW['D1'] == 'a' else 618
ET0 = 603 if SW['D2'] == 'a' else 609
DUAL = SW['D3'] == 'a'

d.add_source('xiong2006', 'Victor Cunrui Xiong, Emperor Yang of the Sui Dynasty: His Life, Times, and Legacy (SUNY Press, 2006), chapter on Northern Zhou, Chen and Sui populations, read as a Project MUSE extract',
             'https://muse.jhu.edu/books/9780791482681/9780791482681-21.pdf', '2026-11-09',
             'Table of late 6th-century counts: Northern Qi 577, 3,032,528 households and 20,006,880 people (Tongdian); the Northern Zhou figure of 9,009,604 (579–580) judged an error (Ikeda On reads 19,009,604)')
d.add_source('hansen_rong2013', 'Valerie Hansen and Xinjiang Rong, "How the Residents of Turfan Used Textiles as Money, 273–796 CE", Journal of the Royal Asiatic Society (2013), open-access PDF at Yale',
             'https://history.yale.edu/sites/default/files/files/VALERIE%20HANSEN%20and%20XINJIANG%20RONG.pdf', '2026-11-09',
             'The Qu kings ruled Turfan from Gaochang (502–640); by 500 the majority of the oasis population was Chinese; the Tang conquest of 640')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(SONG, 'Liu Song dynasty'), (SQ, 'Southern Qi'), (LIANG, 'Liang dynasty'), (EW, 'Eastern Wei'), (WW, 'Western Wei'),
               (NQ, 'Northern Qi'), (FT, 'First Turkic Khaganate'), (NZ, 'Northern Zhou'), (CHEN, 'Chen dynasty'), (SUI, 'Sui dynasty'),
               (ET, 'Eastern Turkic Khaganate')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(GC, source='enwiki', note_en='enwiki\'s article "Gaochang" covers the ancient city and all its kingdoms (the Kan, Zhang, Ma and Qu houses), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基“高昌”一文兼述古城及阚、张、马、麹诸氏政权，故enwiki与wikidata留空（S91b规则）。')
for pid, en, zh, s, e, nen, nzh in [
        (SQ, 'Qi', '齐', 479, 502, 'The state\'s own name; "Southern Qi" and "Xiao Qi" in historiography', '国号为齐；史家称南齐、萧齐'),
        (EW, 'Wei', '魏', 534, 550, 'The state\'s own name; "Eastern Wei" in historiography', '国号为魏；史家称东魏'),
        (WW, 'Wei', '魏', 535, 557, 'The state\'s own name; "Western Wei" in historiography', '国号为魏；史家称西魏'),
        (NQ, 'Qi', '齐', 550, 577, 'The state\'s own name; "Northern Qi" and "Gao Qi" in historiography', '国号为齐；史家称北齐、高齐'),
        (NZ, 'Zhou', '周', 557, 581, 'The state\'s own name; "Northern Zhou" and "Yuwen Zhou" in historiography', '国号为周；史家称北周、宇文周')]:
    d.add_name(pid, 'official', en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)
for pid, typ, en, zh, nen, nzh in [
        (LIANG, 'historiographic', 'Xiao Liang', '萧梁', 'After the ruling Xiao house; also Southern Liang (南梁)', '依其王室；又称南梁'),
        (CHEN, 'historiographic', 'Southern Chen', '南陈', 'To distinguish it from earlier states named Chen', '以别于前代之陈'),
        (NQ, 'historiographic', 'Gao Qi', '高齐', 'After the ruling Gao house', '依其王室'),
        (NZ, 'historiographic', 'Yuwen Zhou', '宇文周', 'After the ruling Yuwen house', '依其王室'),
        (GC, 'historiographic', 'Qu Gaochang', '麹氏高昌', 'After the ruling Qu house, to distinguish it from the earlier kingdoms of Gaochang (460–501)', '依其王室，以别于此前之高昌诸政权（460—501年）'),
        (FT, 'alternative', 'Tujue', '突厥', 'The Chinese name of the Türks', '汉文史籍对突厥之称'),
        (ET, 'alternative', 'Eastern Tujue', '东突厥', 'The Chinese name', '汉文史籍之称')]:
    d.add_name(pid, typ, en, zh, source='enwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')
d.set_span(SONG, 1, source='enwiki;britannica',
           note_en='From Emperor Gong of Jin\'s abdication to Liu Yu (7 July 420) to Emperor Shun\'s abdication to Xiao Daocheng (479); Britannica dates the Liu-Song at Jiankang 420–479. ' + T_A[0],
           note_zh='自晋恭帝禅位于刘裕（420年7月7日）起，至宋顺帝禅位于萧道成（479年）止；大英百科亦作420—479年都建康。' + T_A[1])
d.set_span(SQ, 1, source='enwiki;britannica',
           note_en='From Emperor Shun of Song\'s abdication to Xiao Daocheng (479) to Emperor He\'s abdication to Xiao Yan (502). From spring 501 the rebels at Jiangling enthroned Xiao Baorong while Xiao Baojuan reigned at Jiankang; Xiao Yan took Jiankang at the end of 501. Britannica: Nan Qi 479–502. ' + T_A[0],
           note_zh='自宋顺帝禅位于萧道成（479年）起，至齐和帝禅位于萧衍（502年）止。501年春江陵起兵者立萧宝融，萧宝卷仍在建康；萧衍于501年末入建康。大英百科：南齐479—502年。' + T_A[1])
d.set_span(GC, 1, certainty='probable', source='enwiki;britannica;hansen_rong2013',
           note_en='From the overthrow of Ma Ru (501), when the people of Gaochang chose Qu Jia of Jincheng as king, to the Tang conquest (640): Qu Wentai died as Hou Junji\'s army approached and Qu Zhisheng surrendered (Britannica: Tang expeditions destroyed Gaochang\'s power in 640). '
                   'Some date the Qu kingdom from 502 (Hansen and Rong). The earlier kings (Kan from 460, Zhang and Ma, to 501) were installed by the Rouran and the Gaoche (I5 V1). The Qu kings were vassals of the Rouran, the Gaoche, the Turks, Sui and Tang in turn, with their own succession, army and revenue (I1 not breached). '
                   'The Yihe coup (613–620) is an internal usurpation inside the polity (R2). ' + T_A[0],
           note_zh='自高昌人推翻马儒、立金城麹嘉为王（501年）起，至唐灭高昌（640年）止：侯君集军将至，麹文泰惊卒，麹智盛出降（大英百科：640年唐西征破高昌）。亦有以502年为麹氏立国者（Hansen与荣新江）。此前阚氏（460年起）、张氏、马氏诸王为柔然、高车所立（I5 V1）。麹氏先后臣属柔然、高车、突厥、隋、唐，自主继承、军队与财政（未违I1）。义和政变（613—620年）为政权内部之篡夺（R2）。' + T_A[1])
d.set_span(LIANG, 1, source='enwiki;britannica',
           note_en='From Emperor He of Southern Qi\'s abdication to Xiao Yan (30 April 502) to Emperor Jing\'s abdication to Chen Baxian (16 November 557); Britannica: Nan Liang 502–557. '
                   'Hou Jing held Jiankang 549–552 and proclaimed his own Han (551–552, recorded in exclusions.csv, I3), while Xiao Yi at Jiangling continued the Liang court (emperor from 552). '
                   'The Western Liang at Jiangling (555–587) was a Western Wei, Northern Zhou and Sui puppet (retired ID P00252, I2), and Wang Lin\'s Liang under Xiao Zhuang (558–560) is recorded in exclusions.csv. ' + T_A[0],
           note_zh='自南齐和帝禅位于萧衍（502年4月30日）起，至梁敬帝禅位于陈霸先（557年11月16日）止；大英百科：南梁502—557年。侯景据建康（549—552年），自立汉国（551—552年，见exclusions.csv，I3），萧绎于江陵延续梁朝廷（552年称帝）。江陵西梁（555—587年）为西魏、北周、隋之傀儡（已退役编号P00252，I2）；王琳奉萧庄之梁（558—560年）见exclusions.csv。' + T_A[1])
d.set_span(EW, 1, source='enwiki',
           note_en='From Gao Huan\'s enthronement of Emperor Xiaojing at Luoyang after Emperor Xiaowu fled west (534; capital moved to Ye) to the emperor\'s abdication to Gao Yang (550). '
                   'Gao Huan, Gao Cheng and Gao Yang ruled through the emperor (dual rule). ' + T_A[0] + WO[0],
           note_zh='自孝武帝西奔后高欢于洛阳立孝静帝（534年；迁都邺）起，至孝静帝禅位于高洋（550年）止。高欢、高澄、高洋挟帝执政（二元统治）。' + T_A[1] + WO[1])
d.set_span(WW, 1, source='enwiki',
           note_en='From Yuwen Tai\'s enthronement of Yuan Baoju at Chang\'an after Emperor Xiaowu\'s death (535) to Emperor Gong\'s abdication to Yuwen Jue (557). Yuwen Tai and then Yuwen Hu ruled through the emperors (dual rule). ' + T_A[0] + WO[0],
           note_zh='自孝武帝崩后宇文泰于长安立元宝炬（535年）起，至魏恭帝禅位于宇文觉（557年）止。宇文泰、宇文护先后挟帝执政（二元统治）。' + T_A[1] + WO[1])
d.set_span(NQ, 1, source='enwiki;britannica',
           note_en='From Emperor Xiaojing of Eastern Wei\'s abdication to Gao Yang (9 June 550) to Northern Zhou\'s capture of Gao Wei and Gao Heng (577; Britannica: in 577 the Bei Zhou conquered the Bei Qi). '
                   'Nominal continuation to 580: Gao Shaoyi, a Qi prince, styled himself emperor under the protection of the Turkic khagan Taspar until the Turks handed him over (580); he held no territory of his own. ' + T_A[0],
           note_zh='自东魏孝静帝禅位于高洋（550年6月9日）起，至北周擒高纬、高恒（577年；大英百科：577年北周灭北齐）止。名义延续至580年：北齐宗室高绍义依突厥佗钵可汗称帝，至580年被交出；其无自有领土。' + T_A[1])
d.set_span(FT, 1, source='enwiki;britannica',
           note_en='From Bumin\'s victory over the Rouran and his proclamation as Illig Qaghan (552; Britannica: in 552 the Juan-juan empire was destroyed by the Turks) to Tardu\'s flight (603), after which the eastern and western khaganates went their own ways. '
                   'The western part under the yabgu Istämi and then Tardu (from 575) belonged to the khaganate. After Taspar\'s death (581) four claimants fought; Ishbara acknowledged Sui as overlord (585), a nominal submission (I1 not breached). The Western Turkic Khaganate (P00264) is counted from 603. ' + T_A[0],
           note_zh='自土门击败柔然、称伊利可汗（552年；大英百科：552年突厥灭柔然）起，至达头出奔（603年）、东西突厥分立止。西部由叶护室点密及达头（575年起）统领，属汗国之一部。佗钵死（581年）后四可汗并争；沙钵略称臣于隋（585年），属名义臣服（未违I1）。西突厥汗国（P00264）自603年计。' + T_A[1])
d.set_span(NZ, 1, source='enwiki;britannica',
           note_en='From Emperor Gong of Western Wei\'s abdication to Yuwen Jue (15 February 557) to Emperor Jing\'s abdication to Yang Jian (581). Yuwen Hu ruled as regent until Emperor Wu killed him (572). Britannica: the Bei Zhou reunified the north by conquering the Bei Qi (577). ' + T_A[0],
           note_zh='自西魏恭帝禅位于宇文觉（557年2月15日）起，至周静帝禅位于杨坚（581年）止。宇文护摄政，至武帝诛之（572年）。大英百科：577年北周灭北齐，统一北方。' + T_A[1])
d.set_span(CHEN, 1, source='enwiki;britannica',
           note_en='From Emperor Jing of Liang\'s abdication to Chen Baxian (16 November 557) to the Sui capture of Jiankang and Chen Shubao (10 February 589); Britannica: in 589 the Sui overwhelmed the Chen. ' + T_A[0],
           note_zh='自梁敬帝禅位于陈霸先（557年11月16日）起，至隋军攻克建康、擒陈叔宝（589年2月10日）止；大英百科：589年隋灭陈。' + T_A[1])
SUI_END = ({'a': ('After Emperor Yang\'s murder at Jiangdu (April 618) the Sui officials at Luoyang enthroned Yang Tong (22 June 618), whose court held Luoyang and much of Henan until Wang Shichong made him abdicate and proclaimed Zheng (23 May 619; Britannica: in the spring of 619 Wang Shichong deposed the puppet Sui prince at Luoyang). '
                      'Yang You at Chang\'an (617–618) was Li Yuan\'s puppet and abdicated to him (12 June 618); Yang Hao (618) was Yuwen Huaji\'s. Britannica and enwiki give 581–618. ',
                      '炀帝于江都遇弑（618年4月）后，洛阳隋臣立杨侗（618年6月22日），据洛阳及河南大部，至王世充逼其禅位、建郑（619年5月23日；大英百科：619年春王世充废洛阳之隋傀儡）。长安杨侑（617—618年）为李渊所立之傀儡，618年6月12日禅位于李渊；杨浩（618年）为宇文化及所立。大英百科与英文维基作581—618年。'),
            'b': ('Ends with Yang You\'s abdication to Li Yuan (12 June 618), the conventional end (enwiki; Britannica 581–618). Nominal continuation to 619: Yang Tong, enthroned by the Sui officials at Luoyang after Emperor Yang\'s murder, until Wang Shichong made him abdicate (23 May 619). ',
                  '以杨侑禅位于李渊（618年6月12日）为终，即通行之断限（英文维基；大英百科581—618年）。名义延续至619年：炀帝遇弑后洛阳隋臣所立之杨侗，至王世充逼其禅位（619年5月23日）。')}[SW['D1']])
d.set_span(SUI, 1, end=SUI1, source='enwiki;britannica',
           note_en='From Emperor Jing of Northern Zhou\'s abdication to Yang Jian (4 March 581). Unified China with the conquest of Chen (589). ' + SUI_END[0] + T_A[0],
           note_zh='自北周静帝禅位于杨坚（581年3月4日）起。589年灭陈，统一中国。' + SUI_END[1] + T_A[1])
ET_START = ({'a': ('From Yami Qaghan\'s (Qimin\'s) rule over the eastern steppe after Tardu\'s flight (603). Sui had made him Qimin Khagan in 599 and protected his people at Dali; as khagan he was a nominal Sui vassal ("a sort of Sui vassal", enwiki) with his own army and succession (I1 not breached; an Ashina prince, not an outsider, so I2 T3 does not apply). Shibi broke with Sui at the siege of Yanmen (615). ',
                    '自达头出奔后启民可汗（意利珍豆启民可汗）统治东部草原（603年）起。隋于599年立其为启民可汗，筑大利城以居其众；为可汗后名义上臣属隋（英文维基：“某种程度上为隋之藩属”），自有军队与继承（未违I1；为阿史那氏宗室而非外人，故不适用I2 T3）。始毕可汗于雁门之围（615年）与隋决裂。'),
             'b': ('From Shibi Qaghan\'s accession (609). Yami\'s khaganate (599/603–609), created by Sui, housed at Dali and guarded by Sui troops, is recorded in exclusions.csv (I2 T3). ',
                   '自始毕可汗即位（609年）起。启民可汗之汗国（599/603—609年）为隋所立，居大利城，由隋军保护，见exclusions.csv（I2 T3）。')}[SW['D2']])
d.set_span(ET, 1, start=ET0, certainty='probable' if SW['D2'] == 'a' else '', source='enwiki;britannica',
           note_en=ET_START[0] + 'Ends with the Tang campaign against the Eastern Turks and the capture of Illig Qaghan (630; Britannica: in 630 Taizong occupied Mongolia). ' + T_A[0],
           note_zh=ET_START[1] + '以唐伐东突厥、擒颉利可汗（630年；大英百科：630年太宗据有蒙古）为终。' + T_A[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[SONG] = d.rephase(SONG, [
    P(420, 453, 'Founding and the Yuanjia era', '立国与元嘉之治',
      'From the Abdication of Emperor Gong of Jin (420): Liu Yu\'s brief reign, Emperor Wen\'s Reign of Yuanjia (424–453) and the Yuanjia northern expeditions, until Liu Shao\'s assassination of Emperor Wen (453).',
      '自晋恭帝禅位（420年）起：武帝短暂在位，文帝元嘉之治（424—453年），元嘉北伐，至刘劭弑文帝（453年）。'),
    P(453, 466, 'From Liu Shao\'s coup', '刘劭弑逆以后',
      'From Liu Shao\'s assassination of Emperor Wen (453): Liu Jun\'s victory and reign (453–464), Liu Ziye\'s terror, until Liu Zixun\'s rebellion (466).',
      '自刘劭弑文帝（453年）起：刘骏平乱即位（453—464年），刘子业暴政，至刘子勋之乱（466年）。'),
    P(466, 479, 'From the loss of Huaibei', '失淮北以后',
      'From Liu Zixun\'s rebellion (466) and the Northern Wei conquest of Huaibei (466–469): Emperor Ming\'s purges, the Assassination of Emperor Houfei (477) and Xiao Daocheng\'s rule, until the Abdication of Emperor Shun of Song (479).',
      '自刘子勋之乱（466年）与北魏取淮北（466—469年）起：明帝诛戮宗室，后废帝遇弑（477年），萧道成专政，至宋顺帝禅位（479年）。')], source=W)
PH[SQ] = d.rephase(SQ, [
    P(479, 494, 'Founding and the Yongming era', '立国与永明之治',
      'From the Abdication of Emperor Shun of Song (479): Xiao Daocheng\'s reign and Emperor Wu\'s Yongming era (483–493), until Xiao Luan\'s coup (494).',
      '自宋顺帝禅位（479年）起：萧道成在位，武帝永明之治（483—493年），至萧鸾政变（494年）。'),
    P(494, 502, 'From Xiao Luan\'s coup', '萧鸾政变以后',
      'Short phase: Xiao Luan\'s purges and Xiao Baojuan\'s terror form a period of their own after the Yongming era. From Xiao Luan\'s coup (494): Emperor Ming\'s killings of the princes, Xiao Baojuan\'s reign, until Xiao Yan\'s capture of Jiankang (501) and the Abdication of Emperor He of Southern Qi (502).',
      '短阶段：萧鸾诛戮与萧宝卷暴政自成一期，有别于永明之治。自萧鸾政变（494年）起：明帝屠戮诸王，萧宝卷在位，至萧衍入建康（501年）与齐和帝禅位（502年）。')], source=W)
PH[GC] = d.rephase(GC, [
    P(501, 560, 'Early Qu kings', '麹氏前期',
      'From the Overthrow of Ma Ru (501): Qu Jia\'s kingdom under the Rouran and then the Gaoche, Chinese classics and teachers requested from Wei, until Qu Qiangu\'s accession (560).',
      '自推翻马儒（501年）起：麹嘉之国先后臣属柔然、高车，向魏求五经与博士，至麹乾固即位（560年）。'),
    P(560, 613, 'Qu Qiangu and Qu Boya', '麹乾固与麹伯雅',
      'From Qu Qiangu\'s accession (560), as a vassal of the Turks: Qu Boya\'s visit to the Sui court (609) and his reforms of dress, until the Yihe coup (613).',
      '自麹乾固即位（560年）、臣属突厥起：麹伯雅入隋朝觐（609年）并改易服制，至义和政变（613年）。'),
    P(613, 620, 'Yihe coup', '义和政变',
      'Short phase: an usurper\'s regime with its own era name (Yihe), between Qu Boya\'s two reigns, which historiography names the Yihe coup. From the Yihe coup (613), until the Restoration of Qu Boya (620).',
      '短阶段：篡位者自建年号（义和），介于麹伯雅两次在位之间，史称义和政变。自义和政变（613年）起，至麹伯雅复位（620年）。'),
    P(620, 640, 'Restoration to the Tang conquest', '复位至唐灭高昌',
      'From the Restoration of Qu Boya (620): Qu Wentai\'s reign, Xuanzang\'s visit to Gaochang (630) and the alliance with the Western Turks, until the Tang campaign against Gaochang (640).',
      '自麹伯雅复位（620年）起：麹文泰在位，玄奘过高昌（630年），与西突厥结盟，至唐灭高昌（640年）。')], source=W)
PH[LIANG] = d.rephase(LIANG, [
    P(502, 527, 'Founding and the Tianjian reforms', '立国与天监改制',
      'From the Abdication of Emperor He of Southern Qi (502): Emperor Wu\'s Tianjian reforms of offices and schools, the Battle of Zhongli (507), until Emperor Wu\'s renunciation at Tongtai Temple (527).',
      '自齐和帝禅位（502年）起：武帝天监年间改革官制、兴学，钟离之战（507年），至武帝同泰寺舍身（527年）。'),
    P(527, 548, 'From the Tongtai Temple renunciation', '同泰寺舍身以后',
      'From Emperor Wu\'s renunciation at Tongtai Temple (527), the first of his retreats into the monastery (527, 529, 547): Chen Qingzhi\'s northern expedition (528–529), Lý Bôn\'s revolt (541–544), until Hou Jing\'s rebellion (548).',
      '自武帝同泰寺舍身（527年）、首次出家（527、529、547年）起：陈庆之北伐（528—529年），李贲起兵（541—544年），至侯景之乱（548年）。'),
    P(548, 557, 'Hou Jing\'s rebellion and the fall', '侯景之乱与梁亡',
      'Short phase: a civil war that suspended normal government, named in historiography as Hou Jing\'s rebellion (侯景之乱). From Hou Jing\'s rebellion (548): Jiankang taken (549), the Western Wei conquest of Sichuan (553), the Fall of Jiangling (554–555) and Chen Baxian\'s coup (555), until the Abdication of Emperor Jing of Liang (557).',
      '短阶段：内战致常规政府中断，史称侯景之乱。自侯景之乱（548年）起：建康陷落（549年），西魏取蜀（553年），江陵陷落（554—555年），陈霸先政变（555年），至梁敬帝禅位（557年）。')], source=W)
PH[EW] = d.rephase(EW, [P(534, 550, 'Eastern Wei', '东魏',
    'The whole polity. From the Partition of Northern Wei (534): Ye the capital, Gao Huan\'s wars with Western Wei at Shayuan (537), Mangshan (543) and Yubi (546), Gao Cheng\'s regency, until the Abdication of Emperor Xiaojing of Eastern Wei (550).',
    '政权全期。自北魏分裂（534年）起：都邺，高欢与西魏战于沙苑（537年）、邙山（543年）、玉壁（546年），高澄执政，至东魏孝静帝禅位（550年）。')], source=W)
PH[WW] = d.rephase(WW, [P(535, 557, 'Western Wei', '西魏',
    'The whole polity. From the Partition of Northern Wei (535): Yuwen Tai\'s victory at Shayuan (537), Su Chuo\'s reforms, the twenty-four armies, the Western Wei conquest of Sichuan (553) and the Fall of Jiangling (554–555), until the Abdication of Emperor Gong of Western Wei (557).',
    '政权全期。自北魏分裂（535年）起：宇文泰沙苑之胜（537年），苏绰改制，置二十四军，西魏取蜀（553年），江陵陷落（554—555年），至西魏恭帝禅位（557年）。')], source=W)
PH[NQ] = d.rephase(NQ, [
    P(550, 565, 'Wenxuan to Wucheng', '文宣至武成',
      'From the Abdication of Emperor Xiaojing of Eastern Wei (550): Emperor Wenxuan\'s campaigns and Great Wall, the coups of 560, Emperor Wucheng and the Northern Qi Code (564), until Gao Wei\'s accession (565).',
      '自东魏孝静帝禅位（550年）起：文宣帝征伐、修长城，560年政变，武成帝在位，颁《北齐律》（564年），至高纬即位（565年）。'),
    P(565, 577, 'Reign of Gao Wei', '高纬时期',
      'From Gao Wei\'s accession (565), with Gao Zhan as retired emperor to 569: the court favourites, Wu Mingche\'s northern expedition (573–575), until the Northern Zhou conquest of Northern Qi (576–577).',
      '自高纬即位（565年）、高湛为太上皇至569年起：宠臣当政，吴明彻北伐（573—575年），至北周灭北齐（576—577年）。')], source=W)
PH[FT] = d.rephase(FT, [
    P(552, 581, 'Bumin to Taspar', '土门至佗钵',
      'From the Göktürk revolt against the Rouran (552): the Göktürk conquest of the Rouran (553–555), the destruction of the Hephthalites (557–563) and Muqan\'s and Taspar\'s steppe empire, until Taspar\'s death (581).',
      '自突厥叛柔然（552年）起：突厥灭柔然（553—555年），灭嚈哒（557—563年），木杆、佗钵之草原帝国，至佗钵死（581年）。'),
    P(581, 603, 'Civil war and the division', '内战与分裂',
      'From the Turkic civil war (581–587) after Taspar\'s death: Ishbara\'s submission to Sui (585), Tulan\'s reign, Tardu\'s claim to the whole khaganate (599), until Tardu\'s flight (603).',
      '自佗钵死后突厥内战（581—587年）起：沙钵略称臣于隋（585年），都蓝在位，达头自称大可汗（599年），至达头出奔（603年）。')], source=W)
PH[NZ] = d.rephase(NZ, [
    P(557, 572, 'Regency of Yuwen Hu', '宇文护执政',
      ('Mandatory boundary: dual rule ends 572. ' if DUAL else '') + 'From the Abdication of Emperor Gong of Western Wei (557): Yuwen Hu\'s killings of Emperors Xiaomin (557) and Ming (560), the failed attack on Luoyang (564), until the Killing of Yuwen Hu (572).',
      ('强制界限：572年二元统治结束。' if DUAL else '') + '自西魏恭帝禅位（557年）起：宇文护弑孝闵帝（557年）、明帝（560年），伐洛阳未克（564年），至诛宇文护（572年）。'),
    P(572, 581, 'From the killing of Yuwen Hu', '诛宇文护以后',
      ('Short phase: mandatory boundary (government type, 572). ' if DUAL else 'Short phase: Emperor Wu\'s personal rule is treated as a period of its own (conquest of Qi, proscription of Buddhism). ') +
      'From the Killing of Yuwen Hu (572): Emperor Wu\'s proscription of Buddhism and Daoism (574), the Northern Zhou conquest of Northern Qi (576–577), Emperor Xuan, Yang Jian\'s regency (580), until the Abdication of Emperor Jing of Northern Zhou (581).',
      ('短阶段：强制界限（572年政体变更）。' if DUAL else '短阶段：武帝亲政自成一期（灭齐、灭佛）。') +
      '自诛宇文护（572年）起：武帝废佛、道（574年），北周灭北齐（576—577年），宣帝在位，杨坚辅政（580年），至周静帝禅位（581年）。')], source=W)
PH[CHEN] = d.rephase(CHEN, [
    P(557, 569, 'Founding to Emperor Fei', '立国至废帝',
      'From the Abdication of Emperor Jing of Liang (557): wars with Wang Lin and Northern Qi, Emperor Wen\'s reign (559–566) and Emperor Fei, until Chen Xu\'s accession (569).',
      '自梁敬帝禅位（557年）起：与王琳、北齐交战，文帝在位（559—566年），废帝在位，至陈顼即位（569年）。'),
    P(569, 589, 'Emperor Xuan and Chen Shubao', '宣帝与后主',
      'From Chen Xu\'s accession (569): Wu Mingche\'s northern expedition (573–575), the Northern Zhou conquest of Huainan (578–579), Chen Shubao\'s reign (582–589), until the Sui conquest of Chen (589).',
      '自陈顼即位（569年）起：吴明彻北伐（573—575年），北周取淮南（578—579年），陈叔宝在位（582—589年），至隋灭陈（589年）。')], source=W)
SUI_E = ' and Wang Shichong\'s usurpation (619).' if SW['D1'] == 'a' else ' and Yang You\'s abdication to Li Yuan (618).'
SUI_EZ = '，至王世充篡位（619年）。' if SW['D1'] == 'a' else '，至杨侑禅位于李渊（618年）。'
PH[SUI] = d.rephase(SUI, [
    P(581, 604, 'Reign of Emperor Wen', '文帝时期',
      'From the Abdication of Emperor Jing of Northern Zhou (581): the Kaihuang Code (581–583), Daxing built (582–583), the Sui conquest of Chen (589), the Goguryeo–Sui War (598) and the relic stupas, until Emperor Wen\'s death (604).',
      '自周静帝禅位（581年）起：颁《开皇律》（581—583年），营建大兴城（582—583年），隋灭陈（589年），征高句丽（598年），建舍利塔，至文帝崩（604年）。'),
    P(604, SUI1, 'Emperor Yang and the Sui–Tang transition', '炀帝与隋末',
      'From Emperor Yang\'s accession (604): the eastern capital at Luoyang and the Grand Canal (605–611), the Goguryeo wars (612–614), Yang Xuangan\'s rebellion (613), the Siege of Yanmen (615), Li Yuan\'s rising (617), until the Jiangdu coup (618)' + SUI_E,
      '自炀帝即位（604年）起：营东都洛阳，开大运河（605—611年），三征高句丽（612—614年），杨玄感起兵（613年），雁门之围（615年），李渊起兵（617年），江都之变（618年）' + SUI_EZ)], source=W)
if SW['D2'] == 'a':
    PH[ET] = d.rephase(ET, [
        P(603, 615, 'Under Sui suzerainty', '臣属隋朝时期',
          'From Yami\'s rule over the eastern steppe (603): campaigns for Sui against the Khitans (605), Emperor Yang\'s visits to Yami\'s camp (607), Shibi\'s accession (609), until the Siege of Yanmen (615).',
          '自启民可汗统治东部草原（603年）起：为隋征契丹（605年），炀帝巡幸启民牙帐（607年），始毕即位（609年），至雁门之围（615年）。'),
        P(615, 630, 'From the siege of Yanmen', '雁门之围以后',
          'From the Siege of Yanmen (615): the Turks as patrons of the rebel states, Illig\'s raid to the Wei River and the Treaty of the Wei River bridge (626), until the Tang campaign against the Eastern Turks (629–630).',
          '自雁门之围（615年）起：突厥扶植诸割据政权，颉利兵临渭水、订渭水便桥之盟（626年），至唐伐东突厥（629—630年）。')], source=W)
else:
    PH[ET] = d.rephase(ET, [P(609, 630, 'Shibi to Illig', '始毕至颉利',
        'The whole polity. From Shibi\'s accession (609): the Siege of Yanmen (615), the Turks as patrons of the rebel states, the Treaty of the Wei River bridge (626), until the Tang campaign against the Eastern Turks (629–630).',
        '政权全期。自始毕即位（609年）起：雁门之围（615年），扶植诸割据政权，渭水便桥之盟（626年），至唐伐东突厥（629—630年）。')], source=W)

# ------------------------------------------------------------------ 4. RULERS (enwiki state articles, ruler pages and lists, read through search extracts;
#     Britannica for the Liang, Sui and the Turks; Hansen and Rong 2013 for Gaochang's dates)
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
def split(rid, at, title2, en1='', zh1='', en2='', zh2='', src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    end0, ep0 = r['end'], r['end_precision']
    d.set_ruler(rid, end=at, source=src, reason='title changes (A.2: one row per title and continuous tenure)')
    if en1:
        note(rid, en1, zh1, src)
    return add(r['polity_id'], r['name_en'], r['name_zh'], at, end0, title=title2, ep=ep0, alt_en=r['alt_name_en'], alt_zh=r['alt_name_zh'], nen=en2, nzh=zh2, src=src)
KING, EMP, HK, KHAGAN = 'title.king_wang', 'title.emperor', 'title.heavenly_king', 'title.khagan'
CHX, DJJ, XG = 'title.chengxiang', 'title.dajiangjun', 'title.xiangguo'
d.add_term('titles', id='title.dazhongzai', en='Grand Steward', zh='大冢宰', gender='n', source='enwiki',
           note_en='Head of the six ministries under the Zhou-rites system of Western Wei and Northern Zhou', note_zh='西魏、北周依《周礼》所设六官之首')
d.add_term('titles', id='title.taishanghuang', en='Retired Emperor', zh='太上皇', gender='m', source='enwiki',
           note_en='An emperor who had passed the throne to his heir but kept power', note_zh='传位于嗣君而仍掌权之皇帝')
DZZ, TSH = 'title.dazhongzai', 'title.taishanghuang'
# Song
R('R004100', source='enwiki;britannica'); note('R004100', 'Received the abdication of Emperor Gong of Jin (7 July 420); died 422', '受晋恭帝禅位（420年7月7日）；422年卒')
R('R004101', start=422, reason='acceded on Liu Yu\'s death (26 June 422)'); note('R004101', 'Deposed and killed by Xu Xianzhi and the regents (424)', '为徐羡之等辅政大臣所废杀（424年）')
R('R004102'); note('R004102', 'Reign of Yuanjia; assassinated by his heir Liu Shao (16 March 453)', '元嘉之治；为太子刘劭所弑（453年3月16日）')
R('R004103'); ren('R004103', alt_name_en='Yuanxiong', alt_name_zh='元凶', why='"the prime murderer", the name the histories give him'); note('R004103', 'Killed his father and reigned 16 March–27 May 453; overthrown and killed by Liu Jun', '弑父，453年3月16日至5月27日在位；为刘骏所败杀')
R('R004104'); note('R004104', 'Overthrew Liu Shao (20 May 453)', '讨平刘劭（453年5月20日）')
R('R004105', start=464, end=466, reason='enwiki: 12 July 464 – 1 January 466'); note('R004105', 'Killed in a palace plot (1 January 466)', '为宫中所弑（466年1月1日）')
R('R004106', start=466, reason='enwiki: 1 January 466 – 10 May 472'); note('R004106', 'Defeated Liu Zixun (466) but lost Huaibei to Northern Wei (466–469)', '平刘子勋（466年），然失淮北于北魏（466—469年）')
R('R004107', start=472, reason='acceded 10 May 472 (enwiki)'); note('R004107', 'Assassinated at Xiao Daocheng\'s instigation (477)', '为萧道成所遣人所弑（477年）')
R('R004108'); note('R004108', 'Enthroned by Xiao Daocheng; abdicated to him (479) and was killed soon after', '萧道成所立；禅位于萧道成（479年），旋被杀')
add(SONG, 'Liu Zixun', '刘子勋', 466, 466, role='rival_claimant', nen='Proclaimed emperor at Xunyang by Deng Wan (7 February–19 September 466); defeated and executed', nzh='邓琬于寻阳拥立称帝（466年2月7日至9月19日）；兵败被杀')
add(SONG, 'Xiao Daocheng', '萧道成', 477, 479, title=XG, role='effective_ruler', nen='Had Emperor Houfei killed and ruled through Emperor Shun with near-imperial powers (477); Duke, then Prince of Qi', nzh='弑后废帝，挟顺帝，权同天子（477年）；先后封齐公、齐王')
# Southern Qi
R('R004310', source='enwiki;britannica'); note('R004310', 'Received the abdication of Emperor Shun of Song (479)', '受宋顺帝禅位（479年）')
R('R004311'); note('R004311', 'The Yongming era (483–493)', '永明之治（483—493年）')
ren('R004312', name_en='Xiao Zhaoye', why='the legacy spelling contained a Cyrillic "о"')
R('R004312'); note('R004312', 'Killed in Xiao Luan\'s coup (494)', '死于萧鸾政变（494年）')
R('R004313'); note('R004313', 'Enthroned and deposed by Xiao Luan (494)', '萧鸾所立，旋被废（494年）')
R('R004314'); note('R004314', 'Killed the descendants of Emperors Gao and Wu', '诛高帝、武帝子孙')
R('R004315', start=498, reason='acceded on Emperor Ming\'s death (September 498)'); note('R004315', 'Killed when Xiao Yan took Jiankang (31 December 501); posthumously demoted to Marquess of Donghun', '萧衍入建康时被杀（501年12月31日）；追贬东昏侯')
R('R004316'); note('R004316', 'Enthroned at Jiangling by the rebels Xiao Yingzhou and Xiao Yan (14 April 501); abdicated to Xiao Yan (502) and was killed', '萧颖胄、萧衍于江陵拥立（501年4月14日）；禅位于萧衍（502年），旋被杀')
add(SQ, 'Xiao Yan', '萧衍', 501, 502, title=XG, role='effective_ruler', nen='Ruled at Jiankang after taking it (December 501) as Grand Marshal, then Duke and Prince of Liang, until Emperor He abdicated to him (502)', nzh='攻克建康（501年12月）后以大司马执政，先后封梁公、梁王，至和帝禅位（502年）')
# Liang
R('R004420', source='enwiki;britannica'); note('R004420', 'A great patron of Buddhism; entered a monastery in 527, 529 and 547 (Britannica); died a captive of Hou Jing at Jiankang (549)', '大力崇佛，于527、529、547年舍身入寺（大英百科）；为侯景所困，卒于建康（549年）', src='enwiki;britannica')
R('R004421'); note('R004421', 'Reigned under Hou Jing\'s control; forced to abdicate and killed (551)', '受制于侯景；被迫让位并遇害（551年）')
R('R004422', end=552, certainty='probable', reason='enwiki: 6 October 551 – 1 January 552; not listed among the emperors in the Book of Liang')
note('R004422', 'Hou Jing\'s puppet; forced to yield the throne to Hou Jing (1 January 552); killed on Xiao Yi\'s orders (552)', '侯景之傀儡；被迫让位于侯景（552年1月1日）；为萧绎所杀（552年）')
d.set_ruler('R004423', role='rival_claimant', start=552, end=553, source='enwiki', reason='emperor at Chengdu from 16 May 552 against Xiao Yi; defeated and killed (5 August 553)')
note('R004423', 'Prince of Wuling, governor of Yi Province, proclaimed emperor at Chengdu (552); killed fighting Xiao Yi (553)', '武陵王、益州刺史，于成都称帝（552年）；与萧绎交战被杀（553年）')
R('R004424'); note('R004424', 'Led the loyalists from Jiangling against Hou Jing; emperor from 13 December 552; killed after the Western Wei capture of Jiangling (555)', '于江陵率众讨侯景；552年12月13日称帝；西魏攻克江陵后被杀（555年）')
R('R004425'); note('R004425', 'Brought from Northern Qi and installed by Wang Sengbian (1 July 555)', '由北齐护送，王僧辩迎立（555年7月1日）')
note('R004425', 'Deposed after Chen Baxian killed Wang Sengbian (29 October 555)', '陈霸先杀王僧辩后被废（555年10月29日）')
R('R004426'); note('R004426', 'Prince of Liang (555), emperor from 1 November 555 under Chen Baxian; abdicated to him (16 November 557)', '称梁王（555年），555年11月1日即位，受制于陈霸先；禅位于陈霸先（557年11月16日）')
add(LIANG, 'Hou Jing', '侯景', 549, 551, title=XG, role='effective_ruler', nen='A defector from Eastern Wei who rebelled (548), took Jiankang (549) and ruled through Emperors Jianwen and Xiao Dong', nzh='东魏降将，起兵（548年），陷建康（549年），挟简文帝、萧栋执政')
add(LIANG, 'Hou Jing', '侯景', 552, 552, role='rival_claimant', nen='Took the throne as Emperor of Han at Jiankang (1 January 552); killed in flight after Wang Sengbian and Chen Baxian retook the city (552)', nzh='于建康称汉帝（552年1月1日）；王僧辩、陈霸先收复建康后出逃被杀（552年）')
add(LIANG, 'Chen Baxian', '陈霸先', 555, 557, title=CHX, role='effective_ruler', nen='Killed Wang Sengbian and deposed Xiao Yuanming (555); ruled through Emperor Jing until the abdication (557)', nzh='杀王僧辩、废萧渊明（555年）；挟敬帝执政，至受禅（557年）')
# Eastern Wei
R('R004518'); note('R004518', 'Enthroned by Gao Huan (534); abdicated to Gao Yang (550)', '高欢所立（534年）；禅位于高洋（550年）')
add(EW, 'Gao Huan', '高欢', 534, 547, title=CHX, role='effective_ruler', nen='Paramount general and Grand Chancellor, ruling from his headquarters at Jinyang (534–547)', nzh='以大丞相居晋阳霸府执政（534—547年）')
add(EW, 'Gao Cheng', '高澄', 547, 549, title=DJJ, role='effective_ruler', nen='Gao Huan\'s heir; assassinated by his slave Lan Jing (549)', nzh='高欢之嗣；为家奴兰京所杀（549年）')
add(EW, 'Gao Yang', '高洋', 549, 550, title=CHX, role='effective_ruler', nen='Took over the regency after Gao Cheng\'s death; received the abdication (550)', nzh='高澄死后继掌朝政；受禅（550年）')
# Western Wei
R('R004519'); note('R004519', 'Enthroned by Yuwen Tai (535); died 551', '宇文泰所立（535年）；551年崩')
R('R004520'); note('R004520', 'Deposed by Yuwen Tai (554) and killed', '为宇文泰所废（554年），旋被杀')
R('R004521'); note('R004521', 'Resumed the Tuoba surname (554); abdicated to Yuwen Jue (557)', '复姓拓跋（554年）；禅位于宇文觉（557年）')
add(WW, 'Yuwen Tai', '宇文泰', 535, 556, title=CHX, role='effective_ruler', nen='Grand Chancellor ruling through the Western Wei emperors; Su Chuo\'s reforms and the twenty-four armies; died 556', nzh='以大丞相挟西魏诸帝执政；用苏绰改制，置二十四军；556年卒')
add(WW, 'Yuwen Hu', '宇文护', 556, 557, title=DZZ, role='effective_ruler', nen='Yuwen Tai\'s nephew, entrusted with his heir; forced Emperor Gong to abdicate (557)', nzh='宇文泰之侄，受托辅其嗣子；逼魏恭帝禅位（557年）')
# Northern Qi
R('R004551', source='enwiki;britannica'); note('R004551', 'Received the abdication of Eastern Wei (9 June 550)', '受东魏禅（550年6月9日）')
R('R004552'); note('R004552', 'Deposed by his uncles Gao Yan and Gao Zhan (560)', '为其叔高演、高湛所废（560年）')
R('R004553'); note('R004553', 'Died after a riding accident (561)', '坠马伤重而崩（561年）')
R('R004554'); note('R004554', 'Passed the throne to Gao Wei (565) and ruled as retired emperor until his death (569)', '传位于高纬（565年），以太上皇执政至卒（569年）')
add(NQ, 'Gao Zhan', '高湛', 565, 569, title=TSH, role='effective_ruler', alt_en='Emperor Wucheng of Qi', alt_zh='齐武成帝', nen='Retired emperor holding power after passing the throne to Gao Wei', nzh='传位高纬后以太上皇掌权')
R('R004555'); note('R004555', 'Passed the throne to Gao Heng as Northern Zhou advanced (577); captured with him', '北周兵临时传位高恒（577年）；与之同被擒')
R('R004556'); note('R004556', 'Captured by Northern Zhou (577); killed (577)', '为北周所擒（577年）；同年被杀')
# First Turkic Khaganate
R('R004622', source='enwiki;britannica'); ren('R004622', alt_name_en='Illig Qaghan', alt_name_zh='伊利可汗', why='his regnal title (enwiki list)')
note('R004622', 'Destroyed the Rouran (552) and died the same year', '灭柔然（552年），同年卒', src='enwiki;britannica')
R('R004623'); R('R004624', source='enwiki;britannica'); note('R004624', 'Ruled the eastern centre in Mongolia (Britannica: 553–572)', '统治蒙古之东部中心（大英百科：553—572年）', src='enwiki;britannica')
R('R004625'); note('R004625', 'Patron of Buddhism; died 581', '崇佛；581年卒')
ren('R004626', name_en='Ashina Anluo', alt_name_en='Amrak', alt_name_zh='庵罗', name_zh='阿史那庵逻', why='enwiki list: Anluo (庵邏), title unknown')
R('R004626', certainty='probable'); note('R004626', 'Taspar\'s son, chosen by the council (581) and soon displaced by Ishbara', '佗钵之子，为贵族会议所立（581年），旋让位于沙钵略')
R('R004627'); note('R004627', 'Fought Apa and Tardu; acknowledged Sui as overlord (585)', '与阿波、达头相争；称臣于隋（585年）')
R('R004628')
R('R004629', start=588, reason='enwiki list: 588–599'); note('R004629', 'Killed by his own men (599)', '为部下所杀（599年）')
R('R004630', source='enwiki;britannica'); note('R004630', 'Yabgu of the west (575–599), claimed the whole khaganate (599); fled to the Tuyuhun after the Tiele revolt (603)', '西面叶护（575—599年），自称大可汗（599年）；铁勒叛后奔吐谷浑（603年）', src='enwiki;britannica')
add(FT, 'Apa Qaghan', '阿波可汗', 581, 587, title=KHAGAN, role='rival_claimant', alt_en='Daluobian', alt_zh='大逻便', nen='Muqan\'s son, whom Taspar had named heir; fought Ishbara with Tardu\'s backing', nzh='木杆之子，佗钵原欲立为嗣；得达头支持与沙钵略相争')
add(FT, 'Yami Qaghan', '启民可汗', 599, 603, title=KHAGAN, role='rival_claimant', alt_en='Qimin Khagan', alt_zh='意利珍豆启民可汗', nen='Made Qimin Khagan by Emperor Wen of Sui (599) and settled at Dali under Sui protection, against Tulan and Tardu', nzh='隋文帝立为启民可汗（599年），居大利城受隋保护，与都蓝、达头相抗')
# Northern Zhou
R('R004637', title_id=HK, reason='ruled with the title Heavenly King (天王), not emperor'); note('R004637', 'Deposed and killed by Yuwen Hu (557)', '为宇文护所废杀（557年）')
NZM2 = split('R004638', 559, EMP, 'Heavenly King (5 November 557)', '称天王（557年11月5日）', 'Took the title emperor (559); poisoned by Yuwen Hu (30 May 560)', '改称皇帝（559年）；为宇文护所毒杀（560年5月30日）')
d.set_ruler('R004638', title_id=HK, source='enwiki', reason='Heavenly King 557–559')
R('R004639'); note('R004639', 'Killed Yuwen Hu (572); proscribed Buddhism and Daoism (574); conquered Northern Qi (577)', '诛宇文护（572年）；废佛、道（574年）；灭北齐（577年）', src='enwiki;britannica')
R('R004640', start=578, reason='acceded on Emperor Wu\'s death (June 578)'); note('R004640', 'Passed the throne to his son (579) and ruled on as "Emperor Tianyuan"', '传位于子（579年），自称天元皇帝继续执政')
add(NZ, 'Yuwen Yun', '宇文赟', 579, 580, title=TSH, role='effective_ruler', alt_en='Emperor Xuan of Zhou', alt_zh='周宣帝', nen='Ruled as "Emperor Tianyuan" (天元皇帝) after passing the throne to Yuwen Chan, until his death (580)', nzh='传位宇文阐后自称天元皇帝执政，至崩（580年）')
R('R004641'); note('R004641', 'A child emperor; abdicated to Yang Jian (581)', '幼主；禅位于杨坚（581年）')
add(NZ, 'Yuwen Hu', '宇文护', 557, 572, title=DZZ, role='effective_ruler', nen='Regent who killed Emperors Xiaomin and Ming; killed by Emperor Wu (572)', nzh='摄政，弑孝闵帝、明帝；为武帝所诛（572年）')
add(NZ, 'Yang Jian', '杨坚', 580, 581, title=CHX, role='effective_ruler', nen='Father of Emperor Xuan\'s empress; Grand Chancellor and regent after Emperor Xuan\'s death (580); received the abdication (581)', nzh='宣帝皇后之父；宣帝崩后以大丞相辅政（580年）；受禅（581年）', src='enwiki;britannica')
# Chen
R('R004642', source='enwiki;britannica'); note('R004642', 'Received the abdication of Liang (16 November 557)', '受梁禅（557年11月16日）')
R('R004643'); R('R004644'); note('R004644', 'Deposed by his uncle Chen Xu (568)', '为其叔陈顼所废（568年）')
R('R004645'); note('R004645', 'Acceded 5 February 569', '569年2月5日即位')
R('R004646', source='enwiki;britannica'); note('R004646', 'Captured when Sui took Jiankang (589)', '隋克建康时被擒（589年）')
# Sui
R('R004768', source='enwiki;britannica'); note('R004768', 'Received the abdication of Northern Zhou (4 March 581); conquered Chen (589)', '受北周禅（581年3月4日）；灭陈（589年）', src='enwiki;britannica')
R('R004769', source='enwiki;britannica'); note('R004769', 'Killed in the Jiangdu coup led by Yuwen Huaji (April 618)', '死于宇文化及所领江都之变（618年4月）')
R('R004770', certainty='probable', reason='enthroned by Li Yuan at Chang\'an (18 December 617) while Emperor Yang still reigned at Jiangdu')
note('R004770', 'Li Yuan\'s puppet at Chang\'an (Britannica); abdicated to him (12 June 618)', '李渊于长安所立之傀儡（大英百科）；禅位于李渊（618年6月12日）', src='enwiki;britannica')
add(SUI, 'Li Yuan', '李渊', 617, 618, title=CHX, role='effective_ruler', nen='Grand Chancellor and Prince of Tang ruling Chang\'an through Yang You; proclaimed the Tang dynasty (618)', nzh='以大丞相、唐王挟杨侑执政于长安；建唐（618年）', src='enwiki;britannica')
add(SUI, 'Yang Hao', '杨浩', 618, 618, role='rival_claimant', nen='Proclaimed emperor by Yuwen Huaji after the Jiangdu coup; poisoned by him (618)', nzh='江都之变后宇文化及所立；为其毒杀（618年）')
if SW['D1'] == 'a':
    R('R004771', reason='enwiki: 22 June 618 – 23 May 619'); note('R004771', 'Enthroned by the Sui officials at Luoyang (22 June 618); forced to abdicate by Wang Shichong (23 May 619) and killed', '洛阳隋臣所立（618年6月22日）；为王世充逼禅（619年5月23日），旋被杀')
    add(SUI, 'Wang Shichong', '王世充', 618, 619, title=XG, role='effective_ruler', nen='Sui general who seized power at Luoyang (618) and ruled through Yang Tong until he took the throne as emperor of Zheng (619)', nzh='隋将，于洛阳专权（618年），挟杨侗执政，至自立为郑帝（619年）', src='enwiki;britannica')
else:
    d.delete_ruler('R004771', reason='after the polity\'s end (618) under S95 D1 b; named in the end note as nominal continuation', source='enwiki')
# Eastern Turkic Khaganate
if SW['D2'] == 'a':
    R('R004772'); note('R004772', 'Ashina Rangan; made Qimin Khagan by Sui (599), khagan of the eastern steppe after Tardu\'s flight (603); died 609', '阿史那染干；隋立为启民可汗（599年），达头出奔后为东部草原可汗（603年）；609年卒')
else:
    d.delete_ruler('R004772', reason='before the polity\'s start (609) under S95 D2 b; Yami is a rival claimant in the First Turkic Khaganate (599–603) and his khaganate of 603–609 is excluded (I2 T3)', source='enwiki')
R('R004773', reason='enwiki: 609 (or 611) – 619'); note('R004773', 'Besieged Emperor Yang at Yanmen (615); patron of the rebels Liu Wuzhou and Liang Shidu', '围炀帝于雁门（615年）；扶植刘武周、梁师都')
ren('R004774', name_en='Chuluo Qaghan', why='enwiki: Chuluo Qaghan')
R('R004774'); note('R004774', 'Shibi\'s brother; died 620', '始毕之弟；620年卒')
R('R004775', source='enwiki;britannica'); note('R004775', 'Captured by Tang (630)', '为唐所擒（630年）', src='enwiki;britannica')
# Gaochang (dates follow the era names in enwiki's list; scholarship differs, e.g. Qu Jia 502–519? in the Wei shu reading)
R('R004260', certainty='probable', source='enwiki;hansen_rong2013', reason='dates from the era names'); note('R004260', 'Chosen king by the people of Gaochang (501); first a vassal of the Rouran, then of the Gaoche', '高昌人推立为王（501年）；先臣柔然，后臣高车')
R('R004261', certainty='probable', reason='dates from the era names (Ganlu)')
ren('R004262', name_en='Qu Jian', alt_name_en='Qu Zijian', alt_name_zh='麹子坚', name_zh='麹坚', why='enwiki and the Wei shu: Qu Jian (麹坚); Qu Zijian in other histories')
R('R004262', certainty='probable', reason='dates from the era names (Zhanghe)')
R('R004263', certainty='probable', reason='dates from the era names (Yongping)')
ren('R004264', name_en='Unnamed king of the Heping era', name_zh='和平年号之高昌王', why='enwiki list: an unnamed son of Qu Xuanxi known by his era name Heping (551–554)')
R('R004264', certainty='probable'); note('R004264', 'Son of Qu Xuanxi; known only by his era name', '麹玄喜之子；仅知其年号')
R('R004265', certainty='probable', reason='dates from the era names (Jianchang)')
R('R004266', start=560, certainty='probable', reason='enwiki list: 560–601 (era Yanchang from 561)'); note('R004266', 'Married the Turkic khagan\'s family into the Qu house', '与突厥可汗家族联姻')
R('R004267', start=601, reason='enwiki list: 601–613 (era Yanhe from 602)'); note('R004267', 'Visited the Sui court (609) and married a Sui princess; his reforms of dress provoked the Yihe coup (613)', '入隋朝觐（609年），尚隋公主；改易服制，激起义和政变（613年）')
ren('R004268', name_en='Unnamed usurper of the Yihe era', name_zh='义和政变篡位者', why='the usurper of 613–620 is unknown (enwiki list: "unnamed usurper", era Yihe 614–619); the legacy "Qu Mou" implied a Qu')
R('R004268', certainty='probable', reason='the coup of 613 (era Yihe 614–619)'); note('R004268', 'Drove out Qu Boya, who fled to the Turks', '逐麹伯雅，伯雅奔突厥')
R('R004269'); note('R004269', 'Restored with Turkic help (620; era Chongguang)', '借突厥之力复位（620年；改元重光）')
R('R004270', start=623, reason='enwiki list: 623–640 (era Yanshou from 624)'); note('R004270', 'Received Xuanzang (630); allied with the Western Turks; died as the Tang army approached (640)', '礼遇玄奘（630年）；结西突厥；唐军将至时惊卒（640年）')
R('R004271'); note('R004271', 'Surrendered to Hou Junji (640)', '降侯君集（640年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages; codes
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
term('place.jiangdu', 'Jiangdu', '江都', 'Yangzhou', '扬州', 'zh:江都宫 || ~Yangzhou', 'Sui southern capital, Emperor Yang\'s court 616–618 (modern Yangzhou)', '隋之南都，炀帝616—618年驻跸（今扬州）')
for pid_, req in [('place.gaochang', 'zh:高昌故城 || ~Turpan'), ('place.daxing', 'zh:大兴城 || ~Xi\'an'), ('place.jiangling', 'zh:荆州古城 || ~Jingzhou'),
                  ('place.taiyuan', 'zh:晋阳古城 || ~Taiyuan'), ('place.otuken', 'Ötüken || ~Kharkhorin')]:
    if not next((t for t in d.t['vocab/places'] if t['id'] == pid_), {}).get('wikidata'):
        d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki;britannica'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def redate(pid, attr, val, role, s, e, src='enwiki', **kw):
    r = next(x for x in d.attributes(pid, attr) if x['value_id'] == val and x['role'] == role)
    ch = [f'{k} {r[k] or "∅"} -> {v}' for k, v in [('start', str(s)), ('end', str(e)), ('source', src)] + [(k, str(v)) for k, v in kw.items()] if r[k] != v]
    r.update({'start': str(s), 'end': str(e), 'source': src, **{k: str(v) for k, v in kw.items()}})
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attr} {val} {role}: ' + '; '.join(ch) + ' (dated in the batch)', src)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda s: int(s['start']))]
def drop_rel(pid, val='rel.mahayana_buddhism', why='no evidence that Buddhism was the state cult (§7.2)'):
    r = next(x for x in d.attributes(pid, 'religion') if x['value_id'] == val and x['role'] == 'official')
    d.delete_attribute(pid, 'religion', val, 'official', r['start'], reason=why, source='enwiki')
def lit(pid, s, e, nen='Written administration of a Chinese-style court', nzh='汉式朝廷之书面行政', primary='true'):
    d.add_attribute(pid, 'language', 'lang.literary_chinese', 'official', start=s, end=e, is_primary=primary, source='enwiki', note_en=nen, note_zh=nzh)
def folk(pid, s, e, nen='The state rites of a Chinese-style court', nzh='汉式朝廷之国家祭祀', primary='true'):
    d.add_attribute(pid, 'religion', 'rel.chinese_folk_religion', 'official', start=s, end=e, is_primary=primary, source='enwiki', note_en=nen, note_zh=nzh)
for pid in ALL:
    drop_symbolic(pid)
    (s0, e0), = spans_of(pid)
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and not r['start']:
            redate(pid, r['attribute'], r['value_id'], r['role'], s0, e0, src='enwiki')
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and r['source'] == '':
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
AUTO = ('Emperors ruling through a Chinese-style bureaucracy at Jiankang', '皇帝以汉式官僚于建康治国')
# Song
cap(SONG, 'place.jiankang', 420, 479, primary='true', src='enwiki;britannica')
gov(SONG, 'gov.mon.absolute', 420, 479, 'true', AUTO[0] + '; frequent revolts of imperial princes', AUTO[1] + '；宗王屡叛')
drop_rel(SONG, 'rel.daoism', why='no evidence that Daoism was the state cult (§7.2); the court kept the Chinese state rites')
folk(SONG, 420, 479); lit(SONG, 420, 479)
# Southern Qi
cap(SQ, 'place.jiankang', 479, 502, primary='true', src='enwiki;britannica'); cap(SQ, 'place.jiangling', 501, 502, nen='Emperor He\'s court, set up by the rebels', nzh='起兵者所立和帝之朝廷')
gov(SQ, 'gov.mon.absolute', 479, 502, 'true', AUTO[0], AUTO[1])
drop_rel(SQ, why='Prince Xiao Ziliang\'s Buddhist patronage was personal; no evidence that Buddhism was the state cult (§7.2)'); folk(SQ, 479, 502); lit(SQ, 479, 502)
# Liang
cap(LIANG, 'place.jiankang', 502, 552, primary='true', src='enwiki;britannica'); cap(LIANG, 'place.jiangling', 552, 555, nen='Emperor Yuan\'s capital', nzh='元帝之都'); cap(LIANG, 'place.jiankang', 555, 557)
gov(LIANG, 'gov.mon.absolute', 502, 557, 'true', AUTO[0] + '; generals ruled through the last emperors (549–557)', AUTO[1] + '；末年（549—557年）权臣挟帝')
redate(LIANG, 'religion', 'rel.mahayana_buddhism', 'official', 502, 549, src='britannica;enwiki',
       note_en='Emperor Wu, a great patron of Buddhism, prepared the first Chinese Tripitaka and entered a monastery in 527, 529 and 547 (Britannica)', note_zh='武帝大力崇佛，编成首部汉文大藏经，于527、529、547年舍身入寺（大英百科）')
folk(LIANG, 502, 557); lit(LIANG, 502, 557)
# Chen
cap(CHEN, 'place.jiankang', 557, 589, primary='true', src='enwiki;britannica')
gov(CHEN, 'gov.mon.absolute', 557, 589, 'true', AUTO[0], AUTO[1])
drop_rel(CHEN); folk(CHEN, 557, 589); lit(CHEN, 557, 589)
# Eastern Wei, Northern Qi
cap(EW, 'place.ye_linzhang', 534, 550, primary='true'); cap(EW, 'place.taiyuan', 534, 550, role='secondary', nen='Jinyang, Gao Huan\'s military headquarters (霸府)', nzh='晋阳，高欢之霸府')
if DUAL:
    gov(EW, 'gov.mon.dual', 534, 550, 'true', 'Gao Huan, Gao Cheng and Gao Yang ruled through Emperor Xiaojing (dual rule)', '高欢、高澄、高洋挟孝静帝执政（二元统治）', src='enwiki')
else:
    gov(EW, 'gov.mon.absolute', 534, 550, 'true', 'Emperor Xiaojing\'s court at Ye, with Gao Huan and his sons as effective rulers', '孝静帝之邺城朝廷，高欢父子为实际统治者', src='enwiki')
redate(EW, 'religion', 'rel.mahayana_buddhism', 'official', 534, 550, src='enwiki', certainty='probable', note_en='Court patronage of Buddhism at Ye', note_zh='邺城朝廷崇佛')
folk(EW, 534, 550, primary='false'); lit(EW, 534, 550)
cap(NQ, 'place.ye_linzhang', 550, 577, primary='true'); cap(NQ, 'place.taiyuan', 550, 577, role='secondary', nen='Jinyang, the secondary capital and military base', nzh='晋阳，别都与军事重镇')
gov(NQ, 'gov.mon.absolute', 550, 577, 'true', 'Emperors of the Gao house with a Chinese-style court at Ye and the Xianbei armies at Jinyang; the Northern Qi Code (564)', '高氏皇帝于邺设汉式朝廷，鲜卑军驻晋阳；颁《北齐律》（564年）', src='enwiki')
redate(NQ, 'religion', 'rel.mahayana_buddhism', 'official', 550, 577, src='enwiki', certainty='probable', note_en='Court sponsorship of Buddhism: the Xiangtangshan caves near Ye', note_zh='朝廷崇佛：邺城附近之响堂山石窟')
folk(NQ, 550, 577, primary='false'); lit(NQ, 550, 577)
# Western Wei, Northern Zhou
cap(WW, 'place.changan', 535, 557, primary='true')
if DUAL:
    gov(WW, 'gov.mon.dual', 535, 557, 'true', 'Yuwen Tai and then Yuwen Hu ruled through the Western Wei emperors (dual rule)', '宇文泰、宇文护先后挟西魏诸帝执政（二元统治）', src='enwiki')
else:
    gov(WW, 'gov.mon.absolute', 535, 557, 'true', 'The Western Wei emperors\' court at Chang\'an, with Yuwen Tai and Yuwen Hu as effective rulers', '西魏诸帝之长安朝廷，宇文泰、宇文护为实际统治者', src='enwiki')
redate(WW, 'religion', 'rel.mahayana_buddhism', 'official', 535, 557, src='enwiki', certainty='probable', note_en='Court patronage of Buddhism under Yuwen Tai', note_zh='宇文泰时朝廷崇佛')
folk(WW, 535, 557, primary='false'); lit(WW, 535, 557)
cap(NZ, 'place.changan', 557, 581, primary='true')
if DUAL:
    gov(NZ, 'gov.mon.dual', 557, 572, nen='Yuwen Hu as Grand Steward ruled through Emperors Xiaomin, Ming and Wu (dual rule)', nzh='宇文护以大冢宰挟孝闵帝、明帝、武帝执政（二元统治）', src='enwiki')
    gov(NZ, 'gov.mon.absolute', 572, 581, 'true', 'Emperor Wu\'s personal rule through the Zhou-rites ministries from 572', '572年起武帝依《周礼》六官亲政', src='enwiki;britannica')
else:
    gov(NZ, 'gov.mon.absolute', 557, 581, 'true', 'Emperors ruling through the Zhou-rites ministries, with Yuwen Hu as regent to 572', '皇帝依《周礼》六官治国，宇文护摄政至572年', src='enwiki;britannica')
redate(NZ, 'religion', 'rel.mahayana_buddhism', 'official', 557, 574, src='enwiki', certainty='probable', note_en='Until Emperor Wu\'s proscription of Buddhism and Daoism (574)', note_zh='至武帝废佛、道（574年）')
d.add_attribute(NZ, 'religion', 'rel.mahayana_buddhism', 'official', start=579, end=581, source='enwiki', certainty='probable', note_en='Restored under Emperors Xuan and Jing', note_zh='宣帝、静帝时恢复')
d.add_attribute(NZ, 'ideology', 'ideo.confucianism', 'official', start=557, end=581, is_primary='true', source='enwiki', note_en='Government by the offices of the Rites of Zhou; Emperor Wu ranked Confucianism first (574)', note_zh='依《周礼》设官；武帝定儒学为先（574年）')
folk(NZ, 557, 581); lit(NZ, 557, 581)
# Sui
cap(SUI, 'place.changan', 581, 583, nen='The old Han city, until the move to Daxing', nzh='汉长安旧城，至迁大兴'); cap(SUI, 'place.daxing', 583, 618, primary='true', src='enwiki;britannica')
cap(SUI, 'place.luoyang', 605, 618, role='secondary', nen='The eastern capital built by Emperor Yang', nzh='炀帝所营东都')
cap(SUI, 'place.jiangdu', 616, 618, nen='Emperor Yang\'s court from 616 until his murder', nzh='炀帝616年起驻跸，至遇弑')
if SW['D1'] == 'a':
    cap(SUI, 'place.luoyang', 618, 619, nen='Yang Tong\'s court', nzh='杨侗之朝廷')
gov(SUI, 'gov.mon.absolute', 581, SUI1, 'true', 'Emperors ruling through the three departments and six ministries; the Kaihuang Code (581–583)', '皇帝以三省六部治国；颁《开皇律》（581—583年）')
redate(SUI, 'religion', 'rel.mahayana_buddhism', 'official', 581, SUI1, src='enwiki', certainty='probable', note_en='Emperor Wen\'s court sponsorship of Buddhism: relic stupas across the empire (601–604)', note_zh='文帝以朝廷力量崇佛：诏天下建舍利塔（601—604年）')
folk(SUI, 581, SUI1); lit(SUI, 581, SUI1)
# Gaochang
cap(GC, 'place.gaochang', 501, 640, primary='true', src='enwiki;hansen_rong2013')
gov(GC, 'gov.mon.absolute', 501, 640, 'true', 'Kings of the Qu house with a Chinese-style administration of prefectures and counties', '麹氏国王以汉式郡县行政治国', src='enwiki;hansen_rong2013')
redate(GC, 'religion', 'rel.mahayana_buddhism', 'official', 501, 640, src='enwiki;hansen_rong2013', certainty='probable', note_en='Devout Buddhist kings; Xuanzang counted more than 50 monasteries in the city', note_zh='诸王笃信佛教；玄奘记城中寺院五十余所')
lit(GC, 501, 640, nen='Written administration (the Turfan documents)', nzh='书面行政（吐鲁番文书）')
# Turks
for pid, (s, e) in [(FT, (552, 603)), (ET, (ET0, 630))]:
    cap(pid, 'place.itinerant', s, e, primary='true', nen='The khagan\'s camp moved with the seasons', nzh='可汗牙帐随季节迁徙')
    cap(pid, 'place.otuken', s, e, role='secondary', nen='The sacred Ötüken uplands, centre of the eastern khaganate', nzh='于都斤山，东部汗庭之中心')
    gov(pid, 'gov.confed.tribal', s, e, 'true', 'A khaganate of steppe tribes under the Ashina house, with subordinate khagans and yabgus', '阿史那氏统领之草原部落汗国，下设小可汗与叶护', src='enwiki;britannica')
d.add_attribute(ET, 'language', 'lang.sogdian', 'official', start=ET0, end=630, is_primary='true', source='enwiki', note_en='Written administration by Sogdian scribes and advisers, as in the First Turkic Khaganate', note_zh='粟特书吏与谋臣之书面行政，同第一突厥汗国')
for r in d.attributes(ET, 'language'):
    if r['value_id'] == 'lang.old_turkic':
        r['note_en'] = 'Spoken language of the ruling Turks; the runic inscriptions are later'; r['note_zh'] = '突厥统治者之口语；鲁尼文碑铭晚出'; d._touch('polity_attributes')
for r in d.attributes(FT, 'language'):
    if r['value_id'] == 'lang.sogdian':
        r['note_en'] = 'The Bugut inscription is in Sogdian'; r['note_zh'] = '布古特碑以粟特文书写'; d._touch('polity_attributes')
# §7.5: primary = the official value covering most years (Literary Chinese for Chinese-style courts; Sogdian for the Turks)
for pid in ALL:
    for att in ('language', 'religion'):
        rows = [r for r in d.attributes(pid, att) if r['role'] == 'official']
        if not rows:
            continue
        tot = {}
        for r in rows:
            tot[r['value_id']] = tot.get(r['value_id'], 0) + int(r['end']) - int(r['start']) + 1
        if att == 'language' and any(r['value_id'] == 'lang.literary_chinese' for r in rows):
            best = 'lang.literary_chinese'
        elif att == 'language' and pid in (FT, ET):
            best = 'lang.sogdian'
        elif att == 'religion' and pid in (EW, NQ, WW, GC):
            best = 'rel.mahayana_buddhism'
        else:
            best = max(tot, key=tot.get)
        first = True
        for r in sorted(rows, key=lambda r: int(r['start'])):
            want = 'true' if (r['value_id'] == best and first) else 'false'
            if r['value_id'] == best:
                first = False
            if r['is_primary'] != want:
                r['is_primary'] = want; d._touch('polity_attributes')
                d._note('set_attribute', pid, f"{d.label(pid)}: {att} {r['value_id']}: is_primary -> {want} (§7.5)", 'enwiki')
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (notes/scripts/a4_coverage.py method)
for pid, codes, why in [(SONG, 'CHN;VNM', 'VNM 28% of the state, 54 years'), (SQ, 'CHN;VNM', 'VNM 28% of the state'), (LIANG, 'CHN;VNM', 'VNM 28% of the state, 36 years (to Lý Bôn\'s revolt)'),
                        (SUI, 'CHN;VNM', 'VNM 26% of the state, 24 years; PRK 15% for 5 years only'),
                        (FT, 'MNG;KAZ;CHN;RUS;KGZ', 'MNG core; KAZ 32%, CHN 27%, RUS 11% of the polity; KGZ 82% of the state (Tianshan seats of the western yabgu); the Sogdian and Tokharian principalities (UZB, TJK, AFG) were vassals and are not counted (§7b)'),
                        (ET, 'MNG;CHN;RUS', 'MNG core; CHN 29%, RUS 17% of the polity')]:
    d.set_polity(pid, present_day_codes=codes, source='cliopatria;naturalearth')
for pid in (GC, EW, WW, NQ, NZ, CHEN):
    d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations and exclusions
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
d.add_relation(NZ, SUI, 'succeeded_by', source='enwiki;britannica', note_en='Emperor Jing\'s abdication to Yang Jian (581)', note_zh='周静帝禅位于杨坚（581年）')
d.add_relation(FT, RR, 'split_from', start=552, source='enwiki;britannica', note_en='Bumin\'s revolt against the Rouran, whose subjects the Türks had been', note_zh='突厥原为柔然属部，土门叛之')
d.add_relation(ET, FT, 'split_from', start=ET0, source='enwiki', note_en='The eastern khaganate after Tardu\'s flight' if SW['D2'] == 'a' else 'The eastern khaganate under Shibi', note_zh='达头出奔后之东部汗国' if SW['D2'] == 'a' else '始毕治下之东部汗国')
d.add_relation(WT, FT, 'split_from', start=603, source='enwiki', note_en='The western khaganate after Tardu\'s flight', note_zh='达头出奔后之西部汗国')
for frm, to, s, e, cert, nen, nzh in [
        (GC, RR, 501, 508, 'probable', 'Qu Jia first pledged allegiance to the Rouran, whose khagan was soon killed by the Gaoche (enwiki). ', '麹嘉初臣柔然，柔然可汗旋为高车所杀（英文维基）。'),
        (GC, FT, 560, 603, 'probable', 'The Qu kings became vassals of the Göktürks and married into the khagan\'s family (enwiki). ', '麹氏臣属突厥，并与可汗家族联姻（英文维基）。'),
        (GC, WT, 603, 640, 'probable', 'Vassal and ally of the Western Turks; Qu Wentai\'s alliance against Tang (639–640). ', '臣属并结盟西突厥；麹文泰联之抗唐（639—640年）。'),
        (GC, SUI, 609, 618, 'probable', 'Qu Boya paid court to Sui (609) and married a Sui princess. ', '麹伯雅入隋朝觐（609年），尚隋公主。'),
        (GC, TANG, 630, 639, 'probable', 'Qu Wentai visited Chang\'an (630) and was received as a vassal until the break of 639. ', '麹文泰入朝长安（630年），以藩属待之，至639年交恶。'),
        (FT, SUI, 585, 597, 'probable', 'Ishbara acknowledged Sui as overlord (585) to end the civil war; Bagha and Tulan continued until Tulan turned hostile. ', '沙钵略为平内乱称臣于隋（585年）；莫何、都蓝承之，至都蓝反目。')]:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki', note_en=nen + NOM[0], note_zh=nzh + NOM[1])
if SW['D2'] == 'a':
    d.add_relation(ET, SUI, 'vassal_of', start=603, end=615, source='enwiki', note_en='Yami ruled "as a sort of Sui vassal" (enwiki); Shibi broke with Sui at Yanmen (615). ' + NOM[0], note_zh='启民“某种程度上为隋之藩属”（英文维基）；始毕于雁门与隋决裂（615年）。' + NOM[1])
else:
    d.add_exclusion(name_en='Khaganate of Yami (Qimin Khagan)', name_zh='启民可汗汗国', start=599, end=609, region_id='reg.east_asia', outcome='i2_t3', related_polity_id=ET,
                    reason_en='Created by Sui: Emperor Wen made Yami Qimin Khagan (599), built Dali to house his people and sent an army to protect him; he ruled the eastern steppe after 603 as Sui\'s client (enwiki: "a sort of Sui vassal"). S95 D2 b',
                    reason_zh='为隋所立：隋文帝立染干为启民可汗（599年），筑大利城以居其众，遣兵护之；603年后以隋之附庸统治东部草原（英文维基：“某种程度上为隋之藩属”）。S95 D2 b', source='enwiki')
d.add_exclusion(name_en='Han (Hou Jing)', name_zh='汉（侯景）', start=551, end=552, region_id='reg.east_asia', outcome='i3', related_polity_id=LIANG,
                reason_en='Hou Jing deposed Xiao Dong and took the throne as Emperor of Han at Jiankang (1 January 552); Wang Sengbian and Chen Baxian retook the city and he was killed in flight within about four months (enwiki). Under the I3 year; counted inside Liang (Hou Jing as rival claimant)',
                reason_zh='侯景废萧栋，于建康称汉帝（552年1月1日）；约四月后王僧辩、陈霸先收复建康，侯景出逃被杀（英文维基）。不足I3所需约一年；计入梁（侯景列为对立君主）', source='enwiki')
d.add_exclusion(name_en='Liang (Xiao Zhuang)', name_zh='梁（萧庄）', start=558, end=560, region_id='reg.east_asia', outcome='i2_t3', related_polity_id=LIANG,
                reason_en='Wang Lin, refusing Chen, enthroned Xiao Zhuang, a Liang prince sent back from Northern Qi, at Yingzhou (558), with Northern Qi as patron; defeated by Chen (560) and fled to Qi (enwiki). The ruler was installed from outside by the patron (I2 T3)',
                reason_zh='王琳拒陈，于郢州立北齐送还之梁宗室萧庄（558年），以北齐为后援；560年为陈所败，奔齐（英文维基）。君主由后援国自外送立（I2 T3）', source='enwiki')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
def rows(pid, spec):
    assert len(PH[pid]) == len(spec), (pid, len(PH[pid]), len(spec))
    for sid, x in zip(PH[pid], spec):
        M(sid, *x)
SC = ('the Liu Song census of 464 (906,870 households, 5.17 M people, as reported in enwiki)', '刘宋大明八年（464年）户口（906,870户、517万口，据英文维基）')
rows(SONG, [
    (2738.4, 445, *G, 5.5, 445, *E_, f'{CL}: 439–450 snapshot with Henan south of the Yellow River (legacy 2,600). Population estimate framed by {SC[0]}.', f'Cliopatria（gis）：439—450年快照，含河南（旧值260万）。人口估计参照{SC[1]}。'),
    (2361.7, 460, *G, 5.17, 464, 'census', 'enwiki', 'probable', f'{CL}: 451–475 snapshot. Population: {SC[0]}.', f'Cliopatria（gis）：451—475年快照。人口：{SC[1]}。'),
    (2361.7, 470, *G, 4.7, 470, *E_, f'{CL}: 451–475 snapshot; it does not show the loss of Huaibei (466–469), so the area is too high. Population estimate after that loss.', 'Cliopatria（gis）：451—475年快照；未反映失淮北（466—469年），面积偏大。人口为失地后之估计。')])
rows(SQ, [(2361.7, 490, *G, 5.0, 490, *E_, f'{CL}: 480–499 snapshot (legacy 2,000). Population estimate (legacy 19 M is not supported by any count); framed by {SC[0]}.', f'Cliopatria（gis）：480—499年快照（旧值200万）。人口估计（旧值1900万无户口依据），参照{SC[1]}。'),
          (2361.7, 500, *G, 4.5, 500, *E_, f'{CL}: 500–509 snapshot (Shouchun lost to Wei in 500 is not shown). Population estimate.', 'Cliopatria（gis）：500—509年快照（未反映500年寿春失于魏）。人口估计。')])
LIANG_P = ('Britannica: Jiankang grew to about a million people under the Nan Liang', '大英百科：南梁时建康人口达百万')
rows(LIANG, [
    (2361.8, 520, *G, 6.0, 520, 'estimate', 'britannica;enwiki', 'disputed', f'{CL}: 510–533 snapshot (legacy 2,200). Population estimate (legacy 23 M is not supported by any count): growth in the long peace; {LIANG_P[0]}.', f'Cliopatria（gis）：510—533年快照（旧值220万）。人口估计（旧值2300万无户口依据）：长期和平下之增长；{LIANG_P[1]}。'),
    (2361.8, 530, *G, 6.5, 540, 'estimate', 'britannica;enwiki', 'disputed', f'{CL}: 534–535 snapshot (2,038 in 536–545). Population estimate; {LIANG_P[0]}.', f'Cliopatria（gis）：534—535年快照（536—545年203.8万）。人口估计；{LIANG_P[1]}。'),
    (1941.0, 550, *G, 3.0, 555, *E_, f'{CL}: 546–554 snapshot, before the losses of Huainan, Sichuan and Jiangling. Population estimate after Hou Jing\'s devastation of the lower Yangtze.', 'Cliopatria（gis）：546—554年快照，未计淮南、蜀地、江陵之失。人口估计，侯景之乱后长江下游残破。')])
QI577 = ('Northern Qi\'s count at its conquest (577): 3,032,528 households and 20,006,880 people (Tongdian, tabulated in Xiong 2006)', '北齐亡时户口（577年）：3,032,528户、20,006,880口（《通典》，据Xiong 2006列表）')
rows(EW, [(623.8, 540, *G, 15.0, 545, 'estimate', 'xiong2006', 'disputed', f'{CL}: 534–545 snapshot (legacy 1,000). Population estimate below {QI577[0]}.', f'Cliopatria（gis）：534—545年快照（旧值100万）。人口估计，低于{QI577[1]}。')])
rows(WW, [(865.9, 545, *G, 7.0, 550, *E_, f'{CL}: 536–554 snapshot (legacy 1,300); the snapshots do not show Sichuan (553). Population estimate.', 'Cliopatria（gis）：536—554年快照（旧值130万）；未反映取蜀（553年）。人口估计。')])
rows(NQ, [(841.0, 562, *G, 20.0, 562, 'estimate', 'xiong2006', 'disputed', f'{CL}: 561–568 snapshot (618 in 555–560; legacy 1,000). Population estimate near {QI577[0]}.', f'Cliopatria（gis）：561—568年快照（555—560年61.8万；旧值100万）。人口估计，接近{QI577[1]}。'),
          (841.1, 570, *G, 20.0, 577, 'census', 'xiong2006', 'probable', f'{CL}: 569–576 snapshot. Population: {QI577[0]}.', f'Cliopatria（gis）：569—576年快照。人口：{QI577[1]}。')])
NZP = ('the Tongdian\'s 9,009,604 people for 579–580 is judged an error (Xiong 2006; Ikeda On reads 19,009,604)', '《通典》579—580年9,009,604口被认为有误（Xiong 2006；池田温读作19,009,604）')
rows(NZ, [(930.7, 565, *G, 9.0, 565, 'estimate', 'xiong2006', 'disputed', f'{CL}: 561–576 snapshot (legacy 1,500). Population estimate for Zhou\'s own lands; {NZP[0]}.', f'Cliopatria（gis）：561—576年快照（旧值150万）。人口估计，仅北周本土；{NZP[1]}。'),
          (1772.9, 578, *G, 29.0, 578, 'estimate', 'xiong2006', 'disputed', f'{CL}: 577–586 snapshot with the Qi lands. Population estimate: {QI577[0]}, plus Zhou\'s own lands; {NZP[0]}.', f'Cliopatria（gis）：577—586年快照，含齐地。人口估计：{QI577[1]}，加北周本土；{NZP[1]}。')])
rows(CHEN, [(1012.7, 565, *G, 2.0, 565, *E_, f'{CL}: 561–586 snapshot (legacy 1,000). Population estimate: the count surrendered to Sui in 589 was about 500,000 households and 2 M people (as reported in enwiki); legacy 5 M.', 'Cliopatria（gis）：561—586年快照（旧值100万）。人口估计：589年降隋时约50万户、200万口（据英文维基）；旧值500万。'),
            (1012.7, 575, *G, 2.0, 589, *E_, f'{CL}: 561–586 snapshot; Huainan (573–578) is not shown. Population: the count surrendered to Sui (589), about 2 M (as reported in enwiki).', 'Cliopatria（gis）：561—586年快照；未反映淮南（573—578年）。人口：降隋时户口（589年）约200万（据英文维基）。')])
SUIP = ('the census of 609: 8,907,546 households and 46,019,956 people (Seshat, after Graff 2002)', '大业五年（609年）户口：8,907,546户、46,019,956口（Seshat，据Graff 2002）')
SUI_M = [(3408.2, 602, *G, 40.0, 602, 'estimate', 'seshat', 'disputed', f'{CL}: 602–611 snapshot (3,319 in 592–601; enwiki 3.0 M in 589; legacy 4,670). Population estimate below {SUIP[0]}.', f'Cliopatria（gis）：602—611年快照（592—601年331.9万；英文维基589年300万；旧值467万）。人口估计，低于{SUIP[1]}。'),
         (3427.3, 612, *G, 46.02, 609, 'census', 'seshat', 'probable', f'{CL}: 612–616 snapshot. Population: {SUIP[0]}.', f'Cliopatria（gis）：612—616年快照。人口：{SUIP[1]}。')]
rows(SUI, SUI_M)
TP = ('Population estimate (legacy 3 M): no count survives; steppe densities of about 0.15–0.25 a km² over the khaganate\'s own pastures', '人口估计（旧值300万）：无户口留存；汗国本部牧地每平方公里约0.15—0.25人')
rows(FT, [(6420.4, 570, *G, 1.5, 570, *E_, f'{CL}: 561–576 snapshot (4,981 in 555–560; legacy 6,000). {TP[0]}.', f'Cliopatria（gis）：561—576年快照（555—560年498.1万；旧值600万）。{TP[1]}。'),
          (6419.7, 582, *G, 1.5, 582, *E_, f'{CL}: 577–586 snapshot; from 587 Cliopatria splits it into Eastern and Western Göktürks. {TP[0]}.', f'Cliopatria（gis）：577—586年快照；Cliopatria自587年分为东、西突厥。{TP[1]}。')])
ETP = ('Population estimate (legacy 1.3 M): no count survives', '人口估计（旧值130万）：无户口留存')
if SW['D2'] == 'a':
    rows(ET, [(2681.3, 612, *G, 1.0, 612, *E_, f'{CL}: "Eastern Göktürks" 612–616 snapshot (legacy 2,400). {ETP[0]}.', f'Cliopatria（gis）：“东突厥”612—616年快照（旧值240万）。{ETP[1]}。'),
              (2776.3, 620, *G, 1.0, 620, *E_, f'{CL}: 617–622 snapshot. {ETP[0]}.', f'Cliopatria（gis）：617—622年快照。{ETP[1]}。')])
else:
    rows(ET, [(2776.3, 620, *G, 1.0, 620, *E_, f'{CL}: "Eastern Göktürks" 617–622 snapshot (legacy 2,400). {ETP[0]}.', f'Cliopatria（gis）：“东突厥”617—622年快照（旧值240万）。{ETP[1]}。')])
GCA = ('Area estimate: the Turfan basin (no Cliopatria polygon; legacy 10)', '面积估计：吐鲁番盆地（Cliopatria无多边形；旧值1万）')
GCP = ('the Tang count of 640, about 8,000 households and 37,700 people (enwiki, after Hansen 2012)', '唐640年户口，约8,000户、37,700口（英文维基，据Hansen 2012）')
rows(GC, [(50, 530, *E_, 0.03, 530, *E_, f'{GCA[0]}. Population estimate below {GCP[0]}.', f'{GCA[1]}。人口估计，低于{GCP[1]}。'),
          (50, 600, *E_, 0.035, 600, *E_, f'{GCA[0]}. Population estimate below {GCP[0]}.', f'{GCA[1]}。人口估计，低于{GCP[1]}。'),
          (50, 615, *E_, 0.034, 615, *E_, f'{GCA[0]}. Population estimate.', f'{GCA[1]}。人口估计。'),
          (50, 630, *E_, 0.0377, 640, 'census', 'enwiki', 'probable', f'{GCA[0]}. Population: {GCP[0]}.', f'{GCA[1]}。人口：{GCP[1]}。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
d.link_event('E00233', SONG, 'party', 'start', source='enwiki;britannica')          # Abdication of Emperor Gong of Jin (420)
d.link_event('E00309', EW, 'party', 'start', source='enwiki'); d.link_event('E00309', WW, 'party', 'start', source='enwiki')   # Partition of Northern Wei
d.link_event('E00310', FT, 'party', 'start', source='enwiki;britannica')            # Göktürk revolt against the Rouran (552)
d.link_event('E00311', FT, 'party', source='enwiki')                                 # Göktürk conquest of the Rouran (553–555)
ev('Yuanjia northern expeditions', '元嘉北伐', 'evt.war', 430, 452, [(SONG, 'party'), (NW, 'party')], 'Emperor Wen\'s campaigns to recover Henan (430–431, 450, 452) failed; Wei\'s counter-invasion of 450–451 devastated the lands north of the Yangtze.', '文帝屡次北伐（430—431、450、452年）收复河南未果；北魏450—451年反攻，江北残破。')
ev('Liu Shao\'s assassination of Emperor Wen', '刘劭弑逆', 'evt.assassination', 453, 453, [(SONG, 'party', 'phase')], 'The crown prince Liu Shao, about to be deposed, killed his father (16 March 453) and was overthrown by Liu Jun within months.', '太子刘劭将被废，弑其父文帝（453年3月16日），数月后为刘骏所灭。')
ev('Liu Zixun\'s rebellion', '刘子勋之乱', 'evt.succession', 466, 466, [(SONG, 'party', 'phase')], 'Deng Wan proclaimed Liu Zixun emperor at Xunyang against Emperor Ming; most provinces joined him before Ming\'s armies won and Zixun was executed.', '邓琬于寻阳拥刘子勋称帝，与明帝对抗；诸州多附之，终为明帝军所平，子勋被杀。')
ev('Northern Wei conquest of Huaibei', '北魏取淮北', 'evt.invasion', 466, 469, [(SONG, 'affected'), (NW, 'party')], 'Song governors who had backed Liu Zixun went over to Wei; by 469 Wei held Xu, Yan, Qing and Ji provinces north of the Huai.', '附刘子勋之宋刺史降魏；至469年魏据淮北徐、兖、青、冀诸州。')
ev('Assassination of Emperor Houfei', '后废帝遇弑', 'evt.assassination', 477, 477, [(SONG, 'party')], 'At Xiao Daocheng\'s instigation attendants killed the violent young emperor; Xiao enthroned Emperor Shun and took near-imperial powers.', '萧道成使人弑暴虐之后废帝，立顺帝，权同天子。')
ev('Abdication of Emperor Shun of Song', '宋齐禅代', 'evt.succession', 479, 479, [(SONG, 'party', 'end'), (SQ, 'party', 'start')], 'Emperor Shun yielded the throne to Xiao Daocheng, who founded Qi.', '宋顺帝禅位于萧道成，建齐。', src='enwiki;britannica')
ev('Xiao Luan\'s coup', '萧鸾政变', 'evt.coup', 494, 494, [(SQ, 'party', 'phase')], 'The regent Xiao Luan killed Xiao Zhaoye, deposed Xiao Zhaowen and took the throne, then killed the sons of Emperors Gao and Wu.', '辅政萧鸾杀萧昭业，废萧昭文而自立，继而诛高帝、武帝诸子。')
ev('Xiao Yan\'s capture of Jiankang', '萧衍攻克建康', 'evt.civil_war', 500, 501, [(SQ, 'party')], 'Xiao Yan rose at Xiangyang after his brother\'s execution, enthroned Xiao Baorong at Jiangling and took Jiankang, where Xiao Baojuan was killed (December 501).', '萧衍以兄被杀起兵襄阳，于江陵立萧宝融，攻克建康，萧宝卷被杀（501年12月）。')
ev('Abdication of Emperor He of Southern Qi', '齐梁禅代', 'evt.succession', 502, 502, [(SQ, 'party', 'end'), (LIANG, 'party', 'start')], 'Emperor He yielded the throne to Xiao Yan, who founded Liang (30 April 502).', '齐和帝禅位于萧衍，建梁（502年4月30日）。', src='enwiki;britannica')
ev('Battle of Zhongli', '钟离之战', 'evt.battle', 506, 507, [(LIANG, 'party'), (NW, 'party')], 'Wei\'s great army besieging Zhongli on the Huai was routed by Wei Rui and Cao Jingzong.', '北魏大军围钟离，为韦睿、曹景宗所大败。')
ev('Emperor Wu\'s renunciation at Tongtai Temple', '梁武帝同泰寺舍身', 'evt.religious', 527, 527, [(LIANG, 'party', 'phase')], 'Emperor Wu entered Tongtai Temple as a monk, the first of his retreats (527, 529, 547); the court ransomed him back.', '武帝入同泰寺舍身为僧，为其数次出家之始（527、529、547年）；群臣以钱赎回。', src='britannica;enwiki')
ev('Chen Qingzhi\'s northern expedition', '陈庆之北伐', 'evt.invasion', 528, 529, [(LIANG, 'party'), (NW, 'party')], 'Chen Qingzhi escorted Yuan Hao to Luoyang with a small army; Erzhu Rong retook the city and the expedition was destroyed.', '陈庆之以少兵护送元颢入洛阳；尔朱荣收复洛阳，北伐军覆没。')
ev('Lý Bôn\'s revolt', '李贲起兵', 'evt.revolt', 541, 544, [(LIANG, 'affected')], 'Lý Bôn drove out the Liang governor of Jiao Province and proclaimed the state of Vạn Xuân (544).', '李贲逐梁交州刺史，建万春国（544年）。')
ev('Battle of Shayuan', '沙苑之战', 'evt.battle', 537, 537, [(WW, 'party'), (EW, 'party')], 'Yuwen Tai ambushed and routed Gao Huan\'s far larger army marching on Chang\'an, securing Guanzhong.', '宇文泰伏击并大败进逼长安之高欢大军，保有关中。')
ev('Battle of Mangshan', '邙山之战', 'evt.battle', 543, 543, [(EW, 'party'), (WW, 'party')], 'Gao Huan defeated Yuwen Tai near Luoyang.', '高欢于洛阳附近击败宇文泰。')
ev('Siege of Yubi', '玉壁之战', 'evt.siege', 546, 546, [(EW, 'party'), (WW, 'party')], 'Wei Xiaokuan held Yubi against Gao Huan\'s great siege; Gao Huan fell ill and died the next year.', '韦孝宽坚守玉壁，拒高欢大军围攻；高欢病，次年卒。')
ev('Hou Jing\'s rebellion', '侯景之乱', 'evt.revolt', 548, 552, [(LIANG, 'party', 'phase'), (EW, 'affected')], 'Hou Jing, a defector from Eastern Wei, rebelled, starved Jiankang into surrender (549) and ruled through puppet emperors until Wang Sengbian and Chen Baxian destroyed him (552).', '东魏降将侯景起兵，围困建康致其陷落（549年），挟傀儡皇帝执政，至王僧辩、陈霸先灭之（552年）。', src='enwiki;britannica')
ev('Abdication of Emperor Xiaojing of Eastern Wei', '魏齐禅代', 'evt.succession', 550, 550, [(EW, 'party', 'end'), (NQ, 'party', 'start')], 'Emperor Xiaojing yielded the throne to Gao Yang, who founded Qi (9 June 550).', '东魏孝静帝禅位于高洋，建齐（550年6月9日）。')
ev('Western Wei conquest of Sichuan', '西魏取蜀', 'evt.invasion', 553, 553, [(WW, 'party'), (LIANG, 'affected')], 'Yuchi Jiong took Chengdu while Xiao Ji was away fighting Xiao Yi.', '尉迟迥乘萧纪东攻萧绎之际取成都。')
ev('Fall of Jiangling', '江陵之陷', 'evt.siege', 554, 555, [(WW, 'party'), (LIANG, 'affected')], 'Yu Jin\'s Western Wei army took Jiangling; Emperor Yuan burned his library, surrendered and was killed, and the people were carried off to Chang\'an.', '于谨率西魏军攻克江陵；元帝焚书出降，被杀，百姓被掳往长安。')
ev('Chen Baxian\'s coup', '陈霸先袭杀王僧辩', 'evt.coup', 555, 555, [(LIANG, 'party')], 'Chen Baxian surprised Jiankang, killed Wang Sengbian and replaced the Qi-backed Xiao Yuanming with Xiao Fangzhi.', '陈霸先袭建康，杀王僧辩，以萧方智代北齐所立之萧渊明。')
ev('Abdication of Emperor Jing of Liang', '梁陈禅代', 'evt.succession', 557, 557, [(LIANG, 'party', 'end'), (CHEN, 'party', 'start')], 'Emperor Jing yielded the throne to Chen Baxian, who founded Chen (16 November 557).', '梁敬帝禅位于陈霸先，建陈（557年11月16日）。', src='enwiki;britannica')
ev('Abdication of Emperor Gong of Western Wei', '魏周禅代', 'evt.succession', 557, 557, [(WW, 'party', 'end'), (NZ, 'party', 'start')], 'Yuwen Hu had Emperor Gong yield the throne to Yuwen Jue, who took the title Heavenly King of Zhou (15 February 557).', '宇文护逼魏恭帝禅位于宇文觉，称周天王（557年2月15日）。')
ev('Destruction of the Hephthalites', '突厥灭嚈哒', 'evt.invasion', 557, 563, [(FT, 'party')], 'Istämi\'s Turks, allied with Sasanian Iran, destroyed the Hephthalite empire (Britannica: 560), giving the Turks the Silk Road west of the Pamirs.', '室点密之突厥联合萨珊波斯灭嚈哒（大英百科：560年），控制帕米尔以西之丝路。', src='britannica;enwiki')
ev('Killing of Yuwen Hu', '诛宇文护', 'evt.coup', 572, 572, [(NZ, 'party', 'phase')], 'Emperor Wu struck Yuwen Hu down in the palace and took power himself (April 572).', '武帝于宫中击杀宇文护，亲掌朝政（572年4月）。')
ev('Northern Zhou proscription of Buddhism and Daoism', '北周武帝灭佛', 'evt.religious', 574, 574, [(NZ, 'party')], 'Emperor Wu banned Buddhism and Daoism, laicised monks and confiscated monastery lands; extended to the Qi lands in 577.', '武帝禁佛、道二教，令僧道还俗，没收寺产；577年推及齐地。')
ev('Wu Mingche\'s northern expedition', '吴明彻北伐', 'evt.invasion', 573, 575, [(CHEN, 'party'), (NQ, 'affected')], 'Chen\'s general Wu Mingche took Shouyang and the lands between the Huai and the Yangtze from Northern Qi.', '陈将吴明彻自北齐取寿阳及江淮之间。')
ev('Northern Zhou conquest of Northern Qi', '北周灭北齐', 'evt.invasion', 576, 577, [(NZ, 'party'), (NQ, 'party', 'end')], 'Emperor Wu took Pingyang and Jinyang and entered Ye; Gao Wei and Gao Heng were captured (577).', '武帝取平阳、晋阳，入邺；高纬、高恒被擒（577年）。', src='enwiki;britannica')
ev('Northern Zhou conquest of Huainan', '北周取淮南', 'evt.invasion', 578, 579, [(NZ, 'party'), (CHEN, 'affected')], 'Zhou destroyed Wu Mingche\'s army at Lüliang (578) and took Huainan from Chen.', '北周于吕梁全歼吴明彻军（578年），自陈取淮南。')
ev('Abdication of Emperor Jing of Northern Zhou', '周隋禅代', 'evt.succession', 581, 581, [(NZ, 'party', 'end'), (SUI, 'party', 'start')], 'The child emperor yielded the throne to Yang Jian, who founded Sui (4 March 581).', '周静帝禅位于杨坚，建隋（581年3月4日）。', src='enwiki;britannica')
ev('Turkic civil war', '突厥内战', 'evt.civil_war', 581, 587, [(FT, 'party', 'phase')], 'After Taspar\'s death Ishbara, Apa, Tardu and others contested the khaganate; Sui played them against each other.', '佗钵死后沙钵略、阿波、达头等争立；隋从中离间。')
ev('Ishbara\'s submission to Sui', '沙钵略称臣于隋', 'evt.treaty', 585, 585, [(FT, 'party'), (SUI, 'party')], 'Pressed by Apa and Tardu, Ishbara acknowledged Sui as his overlord.', '沙钵略为阿波、达头所迫，称臣于隋。')
ev('Kaihuang Code', '开皇律', 'evt.reform', 581, 583, [(SUI, 'party')], 'Emperor Wen\'s new law code (581, revised 583), the model for the Tang code.', '文帝颁新律（581年，583年修订），为唐律之本。', src='britannica;enwiki')
ev('Sui conquest of Chen', '隋灭陈', 'evt.unification', 588, 589, [(SUI, 'party'), (CHEN, 'party', 'end')], 'Sui armies under Yang Guang crossed the Yangtze and took Jiankang (Britannica: in 589 the Sui overwhelmed the Chen), reuniting China.', '杨广统隋军渡江，攻克建康（大英百科：589年隋灭陈），中国复归统一。', src='britannica;enwiki')
ev('Grand Canal', '开凿大运河', 'evt.reform', 605, 611, [(SUI, 'party')], 'Emperor Yang\'s canals linked Luoyang with the Yangtze (605) and Hangzhou (610), and the north by 611 (Britannica).', '炀帝开运河，连通洛阳与长江（605年）、杭州（610年），611年通至北方（大英百科）。', src='britannica;enwiki')
ev('Yang Xuangan\'s rebellion', '杨玄感起兵', 'evt.revolt', 613, 613, [(SUI, 'party')], 'The minister Yang Xuangan rose against Emperor Yang during the second Goguryeo campaign and besieged Luoyang before being destroyed.', '杨玄感于炀帝二征高句丽时起兵，围洛阳，兵败身死。')
ev('Siege of Yanmen', '雁门之围', 'evt.siege', 615, 615, [(SUI, 'party'), (ET, 'party', 'phase' if SW['D2'] == 'a' else '')], 'Shibi Qaghan besieged Emperor Yang at Yanmen; the siege was lifted on a false report sent by Princess Yicheng.', '始毕可汗围炀帝于雁门；义成公主谎报军情，突厥解围而去。')
ev('Li Yuan\'s rising', '李渊起兵', 'evt.revolt', 617, 617, [(SUI, 'affected')], 'Li Yuan rose at Taiyuan, took Chang\'an and enthroned Yang You, honouring Emperor Yang as retired emperor (Britannica).', '李渊起兵太原，攻克长安，立杨侑，尊炀帝为太上皇（大英百科）。', src='britannica;enwiki')
ev('Jiangdu coup', '江都之变', 'evt.assassination', 618, 618, [(SUI, 'party')], 'Yuwen Huaji and the officers of the Xiaoguo Army killed Emperor Yang at Jiangdu and proclaimed Yang Hao.', '宇文化及与骁果军将领于江都弑炀帝，立杨浩。')
if SW['D1'] == 'a':
    ev('Wang Shichong\'s usurpation', '王世充篡隋', 'evt.coup', 619, 619, [(SUI, 'party', 'end')], 'Wang Shichong made Yang Tong yield the throne and proclaimed himself emperor of Zheng (Britannica: spring 619).', '王世充逼杨侗禅位，自立为郑帝（大英百科：619年春）。', src='britannica;enwiki')
else:
    ev('Abdication of Yang You', '隋唐禅代', 'evt.succession', 618, 618, [(SUI, 'party', 'end')], 'Yang You yielded the throne to Li Yuan, who proclaimed the Tang dynasty (12 June 618).', '杨侑禅位于李渊，李渊建唐（618年6月12日）。', src='britannica;enwiki')
ev('Treaty of the Wei River bridge', '渭水便桥之盟', 'evt.treaty', 626, 626, [(ET, 'party'), (TANG, 'party')], 'Illig Qaghan\'s army reached the Wei River near Chang\'an; Taizong met him at the bridge and bought peace.', '颉利可汗兵临长安附近渭水；太宗于便桥与之会盟，以财物换取退兵。')
ev('Tang campaign against the Eastern Turks', '唐灭东突厥之战', 'evt.invasion', 629, 630, [(ET, 'party', 'end'), (TANG, 'party')], 'Li Jing\'s army routed Illig Qaghan, who was captured (630; Britannica: in 630 Taizong occupied Mongolia).', '李靖大破颉利可汗，擒之（630年；大英百科：630年太宗据有蒙古）。', src='enwiki;britannica')
ev('Overthrow of Ma Ru', '高昌国人杀马儒', 'evt.coup', 501, 501, [(GC, 'party', 'start')], 'The people of Gaochang killed Ma Ru, who planned to move them east to Wei, and made Qu Jia king.', '高昌国人杀欲举国东迁于魏之马儒，立麹嘉为王。')
ev('Yihe coup', '义和政变', 'evt.coup', 613, 613, [(GC, 'party', 'phase')], 'An unnamed usurper drove out Qu Boya, whose reforms of dress after his visit to Sui had angered the nobles, and ruled with the era name Yihe.', '佚名篡位者逐麹伯雅（伯雅自隋归后改易服制，触怒贵族），改元义和。')
ev('Restoration of Qu Boya', '麹伯雅复位', 'evt.restoration', 620, 620, [(GC, 'party', 'phase')], 'Qu Boya returned with Turkic help and took back the throne (era Chongguang).', '麹伯雅借突厥之力复位（改元重光）。')
ev('Xuanzang\'s visit to Gaochang', '玄奘过高昌', 'evt.religious', 630, 630, [(GC, 'party')], 'Qu Wentai received the pilgrim Xuanzang with great honour and sent him west with letters to the Turkic khagan.', '麹文泰隆重礼遇玄奘，并致书突厥可汗遣送西行。')
ev('Tang campaign against Gaochang', '唐灭高昌之战', 'evt.invasion', 640, 640, [(GC, 'party', 'end'), (TANG, 'party')], 'Hou Junji\'s army crossed the desert; Qu Wentai died of fright and Qu Zhisheng surrendered. Gaochang became Xizhou.', '侯君集军越沙碛而至；麹文泰惊卒，麹智盛出降。高昌改为西州。', src='enwiki;britannica')
d.link_event('E00183', SUI, 'party', source='enwiki')                                # Goguryeo–Sui War (598–614)

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(SONG, 'Liu Song Dynasty', 'Q49697', 'Snapshots 426–479; the loss of Huaibei (466–469) is not shown', '快照为426—479年；未反映失淮北（466—469年）'),
      (SQ, 'Southern Qi', 'Q62456', 'Snapshots 480–509 (runs past 502)', '快照为480—509年（延至502年以后）'),
      (LIANG, 'Liang Dynasty', 'Q783489', 'Snapshots 510–560', '快照为510—560年'), (CHEN, 'Chen Dynasty', 'Q62454', 'Snapshots 561–591', '快照为561—591年'),
      (EW, 'Eastern Wei', 'Q307069', 'Snapshots 534–554 (runs past 550)', '快照为534—554年（延至550年以后）'), (WW, 'Western Wei', 'Q1143164', 'Snapshots 534–560', '快照为534—560年'),
      (NQ, 'Northern Qi', 'Q1143524', 'Snapshots 555–576', '快照为555—576年'), (NZ, 'Northern Zhou', 'Q551067', 'Snapshots 561–586', '快照为561—586年'),
      (SUI, 'Sui Dynasty', 'Q7405', 'Snapshots 587–627; after 618 they map the Sui–Tang transition remnants', '快照为587—627年；618年后为隋末残余'),
      (FT, 'Göktürk Khaganate', 'Q15146034', 'Snapshots 555–586; from 587 Cliopatria splits it into Eastern and Western Göktürks', '快照为555—586年；Cliopatria自587年分为东、西突厥'),
      (ET, 'Eastern Göktürks', 'Q205466', 'Snapshots 587–632; Cliopatria starts it at the split of 587, this database at ' + str(ET0), '快照为587—632年；Cliopatria以587年分裂为始，本库以' + str(ET0) + '年为始')]
for pid, name, qid, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation='same', wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02), #2 Tang (P00266-05),
#     #3 Northern Song (P00426-02), #6 Western Qin (P00188-04), #12 Rouran (P00201-02), #13 Mongol Empire (P00561-02); S90a Military yardstick)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
STDS = G('C', 'The standard technology of steppe peoples in its time.', '使用当时草原民族通行技术。')
RAT = {}
RAT[SONG] = [
    dict(econ=G('B', 'The Yuanjia era: southern farmland and trade grew in a long peace.', '元嘉之治：长期和平中江南农业与商业发展。'),
         mil=G('C', 'Lost Henan in the Yuanjia expeditions; Wei raided to the Yangtze (450).', '元嘉北伐失河南；北魏饮马长江（450年）。'),
         cult=G('B', 'Fan Ye\'s Hou Han shu, Pei Songzhi\'s commentary and Xie Lingyun\'s poetry.', '范晔《后汉书》、裴松之注、谢灵运山水诗。'), tech=STD,
         gov=G('B', 'Emperor Wen\'s frugal, orderly administration with capable ministers.', '文帝节俭，吏治有序，任用贤臣。'), soc=G('B', 'Three decades of relative peace and prosperity in the south.', '江南三十年相对太平富庶。')),
    dict(econ=ORD, mil=G('C', 'Held the Huai frontier; no gains.', '守淮河防线，无所拓展。'),
         cult=G('B', 'Bao Zhao\'s poetry; Zu Chongzhi at work.', '鲍照诗文；祖冲之在世著述。'), tech=G('B', 'Zu Chongzhi\'s Daming calendar (462).', '祖冲之《大明历》（462年）。'),
         gov=G('C', 'Xiaowu curbed the princes; Liu Ziye\'s misrule followed.', '孝武帝抑宗王；刘子业继而失政。'), soc=G('C', 'Harsh rule and Liu Ziye\'s killings.', '苛政与刘子业之屠戮。')),
    dict(econ=G('C', 'Huaibei lost and the princes\' wars drained the treasury.', '失淮北，诸王战乱耗竭府库。'), mil=G('D', 'Lost Huaibei to Northern Wei (466–469).', '淮北失于北魏（466—469年）。'), cult=ORD, tech=STD,
         gov=G('D', 'Civil war (466), purges of princes and the usurper Xiao Daocheng.', '内战（466年），屠戮宗室，权臣萧道成篡夺。'), soc=G('D', 'Civil war and Houfei\'s random killings.', '内战与后废帝滥杀。'))]
RAT[SQ] = [
    dict(econ=G('B', 'The Yongming era\'s prosperity in the south.', '永明年间江南富庶。'), mil=ORD,
         cult=G('B', 'Xiao Ziliang\'s salon and Shen Yue\'s Yongming poetics of tones.', '萧子良之西邸文学与沈约永明声律。'), tech=STD,
         gov=G('B', 'Orderly administration under Emperors Gao and Wu.', '高帝、武帝时吏治有序。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Lost Shouchun to Wei (500) and fought a civil war.', '寿春失于魏（500年），兼有内战。'), cult=ORD, tech=STD,
         gov=G('D', 'Xiao Luan\'s purges and Xiao Baojuan\'s terror.', '萧鸾屠戮与萧宝卷暴政。'), soc=G('D', 'Purges, misrule and civil war at Jiankang.', '屠戮、失政与建康内战。'))]
RAT[GC] = [
    dict(econ=G('B', 'Irrigated oasis farming and Silk Road trade, with silver coins in use.', '灌溉绿洲农业与丝路贸易，通用银钱。'), mil=G('D', 'A small oasis kingdom subject to the Rouran and the Gaoche.', '臣属柔然、高车之绿洲小国。'),
         cult=G('B', 'Chinese classics and Buddhism; the king sought the Five Classics from Wei.', '汉学与佛教并兴；王向魏求五经。'), tech=STD,
         gov=G('C', 'Chinese-style offices on a small scale.', '小规模之汉式官制。'), soc=C_LE()),
    dict(econ=G('B', 'Silk Road entrepôt; Sogdian merchants and textile money (Turfan documents).', '丝路贸易枢纽；粟特商人与织物货币（吐鲁番文书）。'), mil=G('D', 'A Turkic vassal; four cities lost to Turkic raids (590).', '突厥藩属；590年四城为突厥所破。'),
         cult=G('B', 'Chinese learning and Buddhism side by side.', '汉学与佛教并行。'), tech=STD, gov=ORD, soc=C_LE()),
    dict(econ=ORD, mil=G('D', 'No army of note; the usurper relied on the nobles.', '无可称之军力；篡位者倚仗贵族。'), cult=C_LE(), tech=STD,
         gov=G('D', 'An usurper drove out the king (613).', '篡位者逐其王（613年）。'), soc=C_LE()),
    dict(econ=G('B', 'Prosperous oasis trade; 22 cities in 640.', '绿洲贸易繁荣；640年有二十二城。'), mil=G('C', 'Raided Karasahr (638) but fell to Tang (640).', '袭焉耆（638年），终亡于唐（640年）。'),
         cult=G('B', 'Qu Wentai\'s patronage of Xuanzang; over fifty monasteries.', '麹文泰礼遇玄奘；寺院五十余所。'), tech=STD, gov=ORD, soc=C_LE())]
RAT[LIANG] = [
    dict(econ=G('B', 'Long peace and growing commerce on the lower Yangtze.', '长期和平，长江下游商业繁盛。'), mil=G('B', 'Routed Wei at Zhongli (507).', '钟离大败北魏（507年）。'),
         cult=G('A', 'Liu Xie\'s Wenxin diaolong, Zhong Rong\'s Shipin, Shen Yue and Xiao Tong\'s circle.', '刘勰《文心雕龙》、钟嵘《诗品》、沈约及萧统文士群体。'),
         tech=G('B', 'Tao Hongjing\'s pharmacology and alchemy.', '陶弘景本草与炼丹之学。'),
         gov=G('B', 'Tianjian reforms of ranks and schools for officials.', '天监年间改革官品，设学选官。'), soc=G('B', 'The longest and most stable southern reign (Britannica).', '南朝最长久、最安定之治（大英百科）。')),
    dict(econ=G('A', 'Jiankang grew to about a million people (Britannica).', '建康人口达百万（大英百科）。'), mil=G('B', 'Chen Qingzhi\'s march to Luoyang (529), soon reversed.', '陈庆之北伐入洛阳（529年），旋即败退。'),
         cult=G('A', 'Emperor Wu\'s Buddhism: the first Chinese Tripitaka (Britannica); Xiao Tong\'s Wenxuan.', '武帝崇佛：编首部汉文大藏经（大英百科）；萧统《文选》。'),
         tech=G('B', 'Monumental temples and Jiankang\'s urban works.', '大型寺院与建康都城营建。'),
         gov=G('C', 'Lax rule over the princes; the treasury ransomed the emperor from monasteries.', '宽纵宗室；国库屡赎皇帝出寺。'), soc=G('C', 'Monasteries absorbed land and taxpayers.', '寺院吸纳土地与编户。')),
    dict(econ=G('D', 'Jiankang starved and the lower Yangtze laid waste by Hou Jing.', '侯景之乱，建康饥困，长江下游残破。'), mil=G('D', 'Lost Sichuan (553) and Jiangling (555) to Western Wei.', '蜀地（553年）、江陵（555年）失于西魏。'),
         cult=G('D', 'Emperor Yuan burned his library as Jiangling fell (555).', '江陵城破，元帝焚书（555年）。'), tech=STD,
         gov=G('D', 'Rival emperors and generals\' puppets.', '诸帝并立，权臣立傀儡。'), soc=G('D', 'Famine, massacre and mass deportation from Jiangling.', '饥荒、屠戮与江陵百姓被掳。'))]
RAT[EW] = [dict(econ=G('B', 'The rich farmland of Hebei and a rebuilt capital at Ye.', '河北沃土，重建邺都。'),
                mil=G('B', 'The larger army of the north: won at Mangshan (543), lost at Shayuan (537) and Yubi (546).', '北方兵力更盛：邙山获胜（543年），沙苑（537年）、玉壁（546年）失利。'),
                cult=ORD, tech=STD, gov=G('C', 'Gao Huan\'s military rule through a puppet emperor.', '高欢挟傀儡皇帝之军事统治。'), soc=ORD)]
RAT[WW] = [dict(econ=ORD, mil=G('B', 'Won at Shayuan (537); took Sichuan (553) and Jiangling (554–555) from a Liang at war with itself.', '沙苑获胜（537年）；乘梁内乱取蜀（553年）、陷江陵（554—555年）。'),
                cult=ORD, tech=STD,
                gov=G('A', 'Su Chuo\'s reforms and the twenty-four armies, foundations of Sui and Tang institutions.', '苏绰改制与二十四军，奠定隋唐制度之基。'), soc=ORD)]
RAT[NQ] = [
    dict(econ=G('B', 'Hebei\'s wealth; the land laws revised with the Northern Qi Code (564).', '河北富庶；随《北齐律》修订田令（564年）。'), mil=G('B', 'Wenxuan\'s campaigns against the Khitans, the Rouran and Liang.', '文宣帝征契丹、柔然、梁。'),
         cult=G('B', 'The Xiangtangshan caves near Ye.', '邺城附近响堂山石窟。'), tech=STD,
         gov=G('B', 'The Northern Qi Code (564), a model for the Sui code.', '《北齐律》（564年），隋律之所本。'), soc=G('C', 'Wenxuan\'s drunken cruelty and the coups of 560.', '文宣帝酗酒暴虐与560年政变。')),
    dict(econ=ORD, mil=G('D', 'Lost Huainan to Chen (573–575) and fell to Zhou (577).', '淮南失于陈（573—575年），亡于北周（577年）。'), cult=ORD, tech=STD,
         gov=G('D', 'Rule by favourites; the general Hulü Guang executed (572).', '宠臣当政；名将斛律光被杀（572年）。'), soc=G('D', 'Venal favourites, heavy levies and collapse.', '宠臣贪墨，赋役繁重，终至覆亡。'))]
RAT[FT] = [
    dict(econ=G('B', 'Controlled the Silk Road; silk tribute from Zhou and Qi; Sogdian traders.', '控制丝路；北周、北齐输绢；粟特商人往来。'),
         mil=G('A', 'Destroyed the Rouran (552–555) and the Hephthalites (557–563).', '灭柔然（552—555年）、嚈哒（557—563年）。'),
         cult=G('C', 'Sogdian script at court; Taspar\'s Buddhism.', '宫廷用粟特文；佗钵崇佛。'), tech=STDS,
         gov=G('B', 'A dual khaganate with a western yabgu, from Manchuria to the Caspian.', '东西双汗体制，西设叶护，地跨东北至里海。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('C', 'Steppe herding; trade with Sui under tribute.', '草原游牧；以朝贡与隋通商。'), mil=G('C', 'Civil war; raids on Sui repulsed.', '内战；侵隋被击退。'),
         cult=G('C', 'The Sogdian Bugut inscription.', '粟特文布古特碑。'), tech=STDS,
         gov=G('D', 'Four rival khagans; Sui divided and ruled.', '四可汗并立；隋分而治之。'), soc=G('D', 'Civil war across the steppe.', '草原内战不休。'))]
RAT[NZ] = [
    dict(econ=ORD, mil=G('C', 'Failed before Luoyang (564).', '伐洛阳未克（564年）。'), cult=ORD, tech=STD,
         gov=G('B', 'The Zhou-rites ministries and garrison militia under a strong regent.', '强势摄政下之《周礼》六官与府兵。'), soc=G('C', 'Yuwen Hu killed two emperors.', '宇文护弑二帝。')),
    dict(econ=G('B', 'Hebei added; monastery land and serfs returned to the tax rolls.', '得河北；寺田与僧祇户归入编户。'),
         mil=G('A', 'Conquered Northern Qi (577) and took Huainan from Chen (578–579).', '灭北齐（577年），自陈取淮南（578—579年）。'),
         cult=G('C', 'Proscription of Buddhism and Daoism (574).', '废佛、道（574年）。'), tech=STD,
         gov=G('B', 'Emperor Wu\'s strong personal rule; Emperor Xuan\'s misrule followed.', '武帝强力亲政；宣帝继而失政。'), soc=G('C', 'Slaves of Qi freed (577); Xuan\'s extravagance.', '放免齐地奴婢（577年）；宣帝奢靡。'))]
RAT[CHEN] = [
    dict(econ=G('C', 'Recovery of the war-torn lower Yangtze.', '战后长江下游恢复。'), mil=G('C', 'Defeated Wang Lin and the Qi incursions.', '击败王琳与北齐入侵。'), cult=ORD, tech=STD,
         gov=G('C', 'Emperor Wen\'s diligent rule.', '文帝勤政。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Took Huainan (573–575) but lost it (578–579); fell to Sui (589).', '取淮南（573—575年），复失之（578—579年）；亡于隋（589年）。'), cult=ORD, tech=STD,
         gov=G('D', 'Chen Shubao neglected government for court poetry and banquets.', '陈叔宝耽于宫体诗与宴乐，荒废朝政。'), soc=ORD)]
RAT[SUI] = [
    dict(econ=G('A', 'A new census, state granaries and a unified coinage across China.', '新括户口，广设仓廪，全国统一钱币。'), mil=G('A', 'Reunified China (589) and divided the Turks.', '统一中国（589年），离间突厥。'),
         cult=G('B', 'Relic stupas across the empire and the revival of the classics.', '舍利塔遍天下，经学复兴。'),
         tech=G('A', 'Daxing city planned on a grid; the Anji bridge at Zhaozhou.', '大兴城棋盘式规划；赵州安济桥。'),
         gov=G('A', 'Three departments and six ministries and the Kaihuang Code (581–583).', '三省六部与《开皇律》（581—583年）。'), soc=G('B', 'Granaries against famine and land allotments.', '仓廪备荒，均田授地。')),
    dict(econ=G('A', 'The Grand Canal linked the Yangtze to the north (605–611; Britannica).', '大运河贯通南北（605—611年；大英百科）。'), mil=G('C', 'Disastrous Goguryeo wars (612–614); besieged at Yanmen (615).', '三征高句丽惨败（612—614年）；雁门被围（615年）。'),
         cult=G('B', 'The imperial libraries and the eastern capital at Luoyang.', '皇家藏书与东都洛阳。'), tech=G('A', 'The Grand Canal and the new Luoyang.', '大运河与新洛阳城。'),
         gov=G('C', 'Rebellions from 611 tore the empire apart.', '611年起叛乱四起，帝国分崩。'), soc=G('D', 'Millions conscripted for the canal and wars; famine and revolt.', '征发数百万人修河、出征；饥荒与民变。'))]
ET_R1 = dict(econ=G('C', 'Steppe herding with Sui gifts and border trade.', '草原游牧，兼得隋之赏赐与互市。'), mil=G('C', 'Fought for Sui against the Khitans (605).', '为隋征契丹（605年）。'), cult=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'), tech=STDS,
             gov=G('C', 'Yami\'s khaganate under Sui protection.', '受隋保护之启民汗国。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'))
ET_R2 = dict(econ=G('C', 'Tribute from the rebel states and Tang.', '割据诸政权与唐之贡赋。'), mil=G('B', 'Besieged Emperor Yang (615) and reached the Wei River (626).', '围炀帝（615年），兵临渭水（626年）。'),
             cult=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'), tech=STDS,
             gov=G('C', 'Patron of the Chinese rebel regimes; Tiele revolts (627).', '扶植中原割据政权；铁勒叛（627年）。'), soc=G('D', 'Heavy levies, snow disasters and famine (627–629).', '赋敛繁重，雪灾饥荒（627—629年）。'))
RAT[ET] = [ET_R1, ET_R2] if SW['D2'] == 'a' else [ET_R2]
SRC_B = (LIANG, SUI, FT, NQ, NZ, CHEN, SONG, SQ, GC, ET)
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;britannica' if pid in SRC_B else 'enwiki', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
