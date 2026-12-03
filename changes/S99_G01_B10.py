"""S99 — S3-G01-B10: the Mongol Empire, Yuan and Northern Yuan, Ming, medieval Japan (Kamakura, Kenmu and the Southern Court,
Muromachi), Moghulistan, Kara Del, the Oirats and the Phagmodrupa (1185–1635).
PROPOSED 2026-11-09. Report notes/sessions/2026-11-09-S99-G01-B10.md. Template: changes/S98_G01_B9.py.

Polities (12): Kamakura Shogunate P00544, Mongol Empire P00561, Yuan P00603, Japan (Kenmu Restoration and Southern Court) P00634,
Muromachi Shogunate P00639, Moghulistan P00647, Phagmodrupa P00658, Northern Yuan P00663, Ming P00664, Tatars (Mongols) P00677,
Qamil P00678 (renamed Kara Del), Oirat Confederation P00689.
`part` questions from the summary page: Wu (Zhu Yuanzhang) 1364–1368 -> Ming's start (D1); Liang (Basalawarmi, Yunnan) 1368–1381
-> Northern Yuan (judgement call: part of the Northern Yuan, a Yuan prince holding Yunnan for it).
Rubric anchors in this batch: #5 Kamakura P00544-02 and #13 Mongol Empire P00561-02 (both keep their IDs and grades; dates
updated in docs/rating-rubric.md).

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1) -> polity rows retired.

Switches (recommendation first; every combination tested, see the report):
  D1 Start of the Ming:
      'a' 1356, I1 de facto independence (S97 D1 a): Zhu Yuanzhang took Jiqing (Nanjing) and made it his seat with his own army and
          government (Britannica: in 1356 he captured Nanjing and set up his headquarters there); the rebel Song of Han Lin'er,
          whose officer he nominally remained (Duke of Wu 1361, King of Wu 1364), never controlled him. The titles of 1361, 1364
          and the empire of 1368 are elevations (R1 v1.19), so 1368 is a phase boundary. Nominal subordination to Han Lin'er's
          Song (a G4 candidate, not yet a polity) is recorded in the note.
    | 'b' 1364, Zhu Yuanzhang's proclamation as King of Wu (the screening option); 1356 the nominal start.
    | 'c' 1368, the proclamation of the Ming (the conventional date); 1356 the nominal start.
  D2 Northern Yuan and the Tatars (Mongols):
      'a' merge: Northern Yuan P00663 absorbs the Tatars P00677 (ID retired, replaced_by P00663), one polity 1368–1635. In 1388
          the Ariq Bökid Yesüder killed Tögüs Temür and took the throne with Oirat support and dropped the Chinese dynastic name:
          a rival branch of the same Chinggisid house seizing the existing khanate (R2 internal, v1.11), and a change of name
          (v1.7), so a phase; the khanate kept its realm, its title of khagan and the Chinggisid succession (Esen's khanship of
          1453–1454 reversed, title rule). enwiki ("Northern Yuan") and Seshat ("Late Mongols", one polity from 1368) treat
          1368–1635 as one regime. The change from the Yuan court in exile to a tribal confederation is a government-type row
          (Ph2 a).
    | 'b' keep two polities: Northern Yuan 1368–1388 (the Kublaid court that still called itself Great Yuan) and the Tatars
          1388–1635 (the Ming name for the eastern Mongols after the dynastic name was dropped).

Run from the repo root:  python changes/S99_G01_B10.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S99_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'))}
MA, MB = SW['D1'] == 'a', SW['D1'] == 'b'
M0 = {'a': 1356, 'b': 1364, 'c': 1368}[SW['D1']]
MERGE = SW['D2'] == 'a'
d = Data('.', session='S99')
W = 'enwiki'
KAM, MONG, YUAN, KEN, MURO, MOGH, PHAG, NY, MING, TAT, KD, OIR = (
    'P00544', 'P00561', 'P00603', 'P00634', 'P00639', 'P00647', 'P00658', 'P00663', 'P00664', 'P00677', 'P00678', 'P00689')
NYL = NY if MERGE else TAT            # the Mongol khanate after 1388
ALL = tuple(p for p in (KAM, MONG, YUAN, KEN, MURO, MOGH, PHAG, NY, MING, TAT, KD, OIR) if MERGE is False or p != TAT)
HEIAN, JOSEON, GORYEO, SSONG, JIN, WXIA, QING, SHUN, SMING, CHAG, TURPAN, DZUN, AZU, YARK, KHOSH = (
    'P00303', 'P00681', 'P00392', 'P00519', 'P00507', 'P00472', 'P00831', 'P00837', 'P00839', 'P00574', 'P00748', 'P00828', 'P00807',
    'P00770', 'P00835')
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')

d.add_source('farris2009', 'William Wayne Farris, Japan to 1600: A Social and Economic History (University of Hawaii Press, 2009); Japan\'s Medieval Population (2006), through the publisher\'s summary: population about 6 million in 1280 and 17 million in 1600',
             'https://www.degruyterbrill.com/document/doi/10.1515/9780824841591/html', '2026-11-09',
             'Read through catalogue and review summaries (Project MUSE review; UH Press record)')

# ------------------------------------------------------------------ 0. D2: Northern Yuan + Tatars
if MERGE:
    d.merge(NY, TAT, source='enwiki;seshat',
            reason_en='R2 internal (v1.11) and v1.7: in 1388 the Ariq Bökid Yesüder, a rival branch of the same Chinggisid house, took the existing khanate with Oirat support and dropped the dynastic name Great Yuan; realm, khagan title and Chinggisid succession continued (enwiki "Northern Yuan" 1368–1635; Seshat "Late Mongols" one polity from 1368) (S99 D2 a)',
            reason_zh='R2内部更替（v1.11）与v1.7：1388年阿里不哥后裔也速迭儿（同一成吉思汗家族之旁支）借瓦剌之力夺取既有汗国并废“大元”国号；疆域、大汗称号与黄金家族继承延续（英文维基“北元”1368—1635年；Seshat“晚期蒙古”自1368年为一政权）（S99 D2 a）')
    d.join_spans(NY, source='enwiki;seshat', reason='Northern Yuan and the Tatars are one polity (S99 D2 a)')
    for r in list(d.t['polity_names']):
        if r['polity_id'] == NY and r['name_type'] == 'historiographic' and r['name_en'] == 'Northern Yuan':
            d.t['polity_names'].remove(r); d._touch('polity_names')
            d._note('delete_row', NY, 'polity_names: historiographic "Northern Yuan" (now the label of the merged polity, S99 D2 a)', 'enwiki')
    d.set_polity(NY, region2_id='', founder_en='Toghon Temür', founder_zh='妥懽帖睦尔', source='enwiki',
                 note_en='The Tatars (Mongols), P00677, were a separate polity for 1388–1635 until S99 (D2 a).',
                 note_zh='鞑靼（蒙古），P00677，S99以前为1388—1635年之独立政权（D2 a）。')

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(KAM, 'Kamakura shogunate'), (MONG, 'Mongol Empire'), (YUAN, 'Yuan dynasty'), (KEN, 'Kenmu Restoration'), (MURO, 'Ashikaga shogunate'),
               (MOGH, 'Moghulistan'), (PHAG, 'Phagmodrupa dynasty'), (NY, 'Northern Yuan'), (MING, 'Ming dynasty'), (KD, 'Kara Del'), (OIR, 'Oirat Confederation')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
if not MERGE:
    d.set_polity(TAT, source='enwiki', note_en='No enwiki article of its own: the period is treated in "Northern Yuan" (1368–1635), so enwiki and wikidata stay empty (S91b rule).',
                 note_zh='英文维基无此政权专条（见“北元”条，1368—1635年），故enwiki与wikidata留空（S91b规则）。')
d.set_polity(KD, name_en='Kara Del', name_zh='哈密国', source='enwiki',
             note_en='Renamed from "Qamil" (the city) to "Kara Del", the enwiki title of the kingdom (§8; the S97b Qingyuan Prefecture lesson).',
             note_zh='由“Qamil”（城名）改为王国之英文维基标题“Kara Del”（§8；同S97b清源军之例）。')
if MA:
    d.set_polity(MING, founder_en='Zhu Yuanzhang', founder_zh='朱元璋', source='enwiki;britannica')
NAMES = [
    (KAM, 'alternative', 'Kamakura bakufu', '镰仓幕府', '', '', 'The warrior government at Kamakura; the realm was Nihon under the emperor', '镰仓之武家政权；国家仍为天皇之日本'),
    (MURO, 'alternative', 'Ashikaga shogunate', '足利幕府', '', '', 'Name used in enwiki, after the ruling house', '英文维基所用名称，以将军家族为名'),
    (KEN, 'alternative', 'Yoshino court', '吉野朝廷', 1336, 1392, 'The Southern Court at Yoshino (in the legacy data already)', '吉野之南朝'),
    (MONG, 'official', 'Great Mongol State', '大蒙古国', '', '', 'Yeke Mongghol Ulus, the state proclaimed in 1206', '1206年所建之“也客·蒙古·兀鲁思”'),
    (MOGH, 'alternative', 'Eastern Chagatai Khanate', '东察合台汗国', '', '', 'Name used in Chinese historiography and by Cliopatria', '中国史学与Cliopatria所用名称'),
    (PHAG, 'alternative', 'Pagmodru', '帕竹', '', '', 'Short form; the dynasty took its name from the Phagmodru estate at Nêdong', '简称；以乃东帕竹地方为名'),
    (KD, 'alternative', 'Qamil', '哈密', '', '', 'The city and oasis (Hami, Kumul); the kingdom\'s legacy label', '城市与绿洲名（哈密）；旧标签'),
    (KD, 'alternative', 'Hami Guard', '哈密卫', 1406, 1513, 'The Ming guard (wei) established in 1406, under which the king held the title Zhongshun Wang', '1406年明朝所设之卫，国王受封忠顺王'),
    (OIR, 'alternative', 'Four Oirat', '四卫拉特', '', '', 'Dörben Oirad, the confederation of the Choros, Torghut, Dörbet and Khoshut (or Khoid)', '准噶尔、土尔扈特、杜尔伯特与和硕特（或辉特）之联盟'),
    (OIR, 'alternative', 'Wala', '瓦剌', '', '', 'The Ming name of the Oirats', '明朝对卫拉特之称')]
if MERGE:
    NAMES += [(NY, 'official', 'Great Yuan', '大元', 1368, 1388, 'The dynastic name, kept by the court in the steppe until Yesüder dropped it (1388)', '国号，草原朝廷沿用至也速迭儿废之（1388年）'),
              (NY, 'official', 'Great Mongol State', '大蒙古国', 1388, 1635, 'Yeke Mongghol Ulus; "Great Yuan" was revived at times (Esen, Dayan Khan, Ligdan)', '也客·蒙古·兀鲁思；“大元”之号间有复用（也先、达延汗、林丹汗）'),
              (NY, 'alternative', 'Tatars', '鞑靼', 1388, 1635, 'The Ming name for the eastern Mongols; P00677 "Tatars (Mongols)" until S99', '明朝对东蒙古之称；S99以前之P00677“鞑靼（蒙古）”'),
              (NY, 'alternative', 'Mongol Khanate', '蒙古汗国', '', '', 'Name used in some modern works and by Cliopatria for 1468–1635', '部分现代著作与Cliopatria（1468—1635年）所用名称')]
else:
    NAMES += [(NY, 'official', 'Great Yuan', '大元', 1368, 1388, 'The dynastic name, kept by the court in the steppe until Yesüder dropped it (1388)', '国号，草原朝廷沿用至也速迭儿废之（1388年）'),
              (TAT, 'official', 'Great Mongol State', '大蒙古国', 1388, 1635, 'Yeke Mongghol Ulus; "Great Yuan" was revived at times (Esen, Dayan Khan, Ligdan)', '也客·蒙古·兀鲁思；“大元”之号间有复用（也先、达延汗、林丹汗）')]
WU_NAMES = [(MING, 'official', 'Wu', '吴', 1364, 1368, 'Zhu Yuanzhang\'s kingdom of Wu, proclaimed at Yingtian (Nanjing) on 4 February 1364 with its own court; it kept Han Lin\'er\'s Longfeng era until his death (1366) in most accounts and counted its own years from "Wu 1" (31 January 1367) until the Ming (23 January 1368)',
             '朱元璋之吴国，1364年2月4日于应天（南京）建立，自设百官；多数记载谓其沿用韩林儿龙凤年号至其卒（1366年），1367年1月31日起称“吴元年”，至建明（1368年1月23日）'),
            (MING, 'historiographic', 'Western Wu', '西吴', 1364, 1368, 'Historiographic name distinguishing Zhu Yuanzhang\'s Wu at Nanjing from Zhang Shicheng\'s Wu at Suzhou (1363–1367), the "Eastern Wu" (enwiki "Wuyuan (era)")',
             '史家用以区别南京朱元璋之吴与苏州张士诚之吴（1363—1367年，“东吴”）之称（英文维基“吴元”条）')]
if MA:
    NAMES += [(MING, 'official', 'Jiangnan Branch Secretariat of the Song', '宋江南等处行中书省', 1356, 1364, 'The regime\'s formal standing before the kingdom of Wu: a province of Han Lin\'er\'s rebel Song (Great Song), under its Longfeng era, with Zhu Yuanzhang at its head from May 1356 (and Duke of Wu from 1361); it had no state name of its own',
               '吴国以前之正式名分：韩林儿所建宋（大宋）之一行省，奉龙凤年号，朱元璋自1356年5月为其长官（1361年起封吴国公）；无自立之国号')] + WU_NAMES
elif MB:
    NAMES += WU_NAMES
NAMES += [(MING, 'official', 'Great Ming', '大明', 1368, 1644, 'The dynasty\'s own name ("Brightness")', '朝代自称（意为“光明”）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source='enwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans
d.set_span(KAM, 1, source='enwiki;britannica', note_en='From the victory of Minamoto no Yoritomo in the Genpei War (Dan-no-ura, 1185), when the court granted him the right to appoint military governors (shugo) and land stewards (jitō); shogun from 1192. The emperor\'s court at Heian-kyō continued beside the warrior government at Kamakura (dual rule, Appendix B), and from 1203 the Hōjō regents (shikken) held real power. Ends with the fall of Kamakura to Nitta Yoshisada and the suicide of the Hōjō (1333) in the Genkō War. ' + T_A[0],
           note_zh='自源赖朝于源平合战获胜（坛之浦，1185年）、朝廷许其设守护与地头起；1192年任征夷大将军。平安京之朝廷与镰仓武家政权并存（二元统治，附录B），1203年起北条执权掌实权。以元弘之乱中新田义贞攻陷镰仓、北条一族自尽（1333年）为终。' + T_A[1])
d.set_span(KEN, 1, source='enwiki;britannica', note_en='From Emperor Go-Daigo\'s return to Kyoto after the fall of the Kamakura shogunate (1333): the Kenmu Restoration of direct imperial rule. Ashikaga Takauji rebelled (1335), took Kyoto (1336) and set up a rival emperor; Go-Daigo escaped to Yoshino, where his line held court as the Southern Court with lands in Yoshino, parts of the Kinai and, at times, all of Kyushu (1361–1372). Losing the capital while holding territory is not an end (§3.3a; S17). Ends with the Meitoku compromise (1392), when Go-Kameyama handed the regalia to the Northern Court\'s Go-Komatsu. ' + T_A[0],
           note_zh='自后醍醐天皇于镰仓幕府覆灭后还京（1333年）起：建武新政，天皇亲政。足利尊氏叛（1335年），入京（1336年）另立天皇；后醍醐出奔吉野，其皇统于吉野称南朝，据吉野、畿内部分地区，并一度据有全九州（1361—1372年）。失都城而仍有领土者不为终结（§3.3a；S17）。以明德和约（1392年）后龟山天皇将神器交北朝后小松天皇为终。' + T_A[1])
d.set_span(MURO, 1, source='enwiki;britannica', note_en='From Ashikaga Takauji\'s capture of Kyoto, the enthronement of Kōmyō of the Northern Court and the Kenmu Code (1336); Takauji became shogun in 1338. Until 1392 the Northern Court and the shogunate fought the Southern Court (P00634; the Nanboku-chō period). After the Ōnin War (1467–1477) the provincial lords (daimyō) acted on their own; whether some of them pass I6 F3 is tested in G6. Ends when Oda Nobunaga drove the last shogun, Ashikaga Yoshiaki, from Kyoto (1573); Yoshiaki kept the title until 1588. ' + T_A[0],
           note_zh='自足利尊氏攻入京都、拥立北朝光明天皇并颁《建武式目》（1336年）起；1338年尊氏任征夷大将军。至1392年北朝与幕府同南朝（P00634）相争（南北朝时代）。应仁之乱（1467—1477年）后诸大名各自为政；其中是否有合于I6 F3者，于G6检验。以织田信长将末代将军足利义昭逐出京都（1573年）为终；义昭保有将军名号至1588年。' + T_A[1])
d.set_span(MONG, 1, source='enwiki;britannica', note_en='From the kurultai of 1206 on the Onon, which proclaimed Temüjin Chinggis Khan of the Yeke Mongghol Ulus with a new military and court order (the decimal army, the imperial guard and, by tradition, the Yassa; R1 v1.19 (c), after the Khamag Mongol P00522). The khagans conquered northern China, Central Asia, Iran and the western steppe. Ends with the double election of 1260 after Möngke\'s death (1259): Kublai and Ariq Böke both claimed the throne and the khanates went their own ways (the Yuan P00603, the Golden Horde, the Chagatai Khanate and the Ilkhanate; S17). ' + T_A[0],
           note_zh='自1206年斡难河忽里勒台尊铁木真为成吉思汗、建大蒙古国并立新军政制度（千户制、怯薛及相传之大札撒；R1 v1.19 (c)，承蒙兀国P00522）起。诸大汗征服华北、中亚、伊朗与西部草原。以蒙哥卒（1259年）后1260年两汗并立为终：忽必烈与阿里不哥争位，诸汗国各自为政（元P00603、金帐汗国、察合台汗国与伊儿汗国；S17）。' + T_A[1])
d.set_span(YUAN, 1, source='enwiki;britannica', note_en='From Kublai\'s election as khagan at Kaiping (Shangdu) (1260) and his victory over Ariq Böke (1264); the dynastic name Great Yuan (1271) is a renaming (§3.1 v1.7). The Yuan conquered the Southern Song (1276–1279). Ends when Ming troops took Dadu (Khanbaliq) and Toghon Temür fled north (1368); the court in the steppe is the Northern Yuan (P00663; R3). ' + T_A[0],
           note_zh='自忽必烈于开平（上都）即大汗位（1260年）并胜阿里不哥（1264年）起；1271年建国号大元属更名（§3.1 v1.7）。元灭南宋（1276—1279年）。以明军攻入大都、妥懽帖睦尔北走（1368年）为终；草原上之朝廷为北元（P00663；R3）。' + T_A[1])
MING_HEAD = {
    'a': ('From 1356, when Zhu Yuanzhang, a Red Turban commander, took Jiqing (Nanjing), renamed it Yingtian and made it his seat with his own army and civil government (Britannica: he captured Nanjing and set up his headquarters there; I1, S97 D1 a). He nominally served the rebel Song of Han Lin\'er (head of its Jiangnan province 1356, Duke of Wu 1361) and proclaimed himself King of Wu (1364) while still using Han Lin\'er\'s Longfeng era; Han Lin\'er, in Zhu\'s protection from 1363, drowned in 1366. Zhu proclaimed the Ming at Nanjing (23 January 1368), an elevation of title without a new state form (R1 v1.19), so a phase boundary (S99 D1 a). Han Lin\'er\'s Song is a G4 candidate. ',
          '自1356年红巾军将领朱元璋攻取集庆（南京）、改名应天府、以自有军队与文官政府据之起（大英百科：其攻占南京，设大本营于此；I1，S97 D1 a）。其名义上奉韩林儿之宋（1356年任江南行省长官，1361年封吴国公），1364年自称吴王而仍用龙凤年号；韩林儿1363年起受其保护，1366年溺亡。1368年1月23日朱元璋于南京称帝建明，属封号升格而无新国家形式（R1 v1.19），为阶段分界（S99 D1 a）。韩林儿之宋为G4候选。'),
    'b': ('From Zhu Yuanzhang\'s proclamation as King of Wu at Nanjing (4 February 1364), with his own court; he still used the Longfeng era of the rebel Song of Han Lin\'er until 1366. The Ming proclaimed at Nanjing (23 January 1368) is an elevation of title (R1 v1.19). Nominal start 1356: his capture of Jiqing (Nanjing), from which he ruled with his own army and government (Britannica; S99 D1 b). ',
          '自朱元璋于南京称吴王（1364年2月4日）、自设朝廷起；至1366年仍用韩林儿之龙凤年号。1368年1月23日于南京称帝建明，属封号升格（R1 v1.19）。名义起始1356年：攻取集庆（南京），自此以自有军队与政府统治（大英百科；S99 D1 b）。'),
    'c': ('From Zhu Yuanzhang\'s proclamation of the Ming at Nanjing (23 January 1368), the conventional date. Nominal start 1356: his capture of Jiqing (Nanjing), from which he ruled with his own army and government, nominally under the rebel Song of Han Lin\'er (Britannica; King of Wu 1364; S99 D1 c). ',
          '自朱元璋于南京称帝建明（1368年1月23日，通行年份）起。名义起始1356年：攻取集庆（南京），自此以自有军队与政府统治，名义上奉韩林儿之宋（大英百科；1364年称吴王；S99 D1 c）。')}[SW['D1']]
d.set_span(MING, 1, start=M0, source='enwiki;britannica', certainty='probable' if MA else '',
           note_en=MING_HEAD[0] + 'Ends when Li Zicheng took Beijing and the Chongzhen Emperor hanged himself (25 April 1644); the Ming princes in the south are the Southern Ming (P00839; R3). ' + T_A[0],
           note_zh=MING_HEAD[1] + '以李自成攻陷北京、崇祯帝自缢（1644年4月25日）为终；南方明室诸王为南明（P00839；R3）。' + T_A[1])
NY_LIANG = ('Basalawarmi, the Yuan Prince of Liang, held Yunnan for the Northern Yuan, using its era names, until the Ming conquest (1381); his Yunnan is treated as part of the Northern Yuan, not as a polity of its own (screening C148). ',
            '元梁王把匝剌瓦尔密奉北元年号，为北元据守云南，至明军平滇（1381年）；其云南视为北元之一部，不另立政权（筛选C148）。')
if MERGE:
    d.set_span(NY, 1, source='enwiki;seshat', note_en='From Toghon Temür\'s flight from Dadu to Shangdu (September 1368), with his court, which kept the dynastic name Great Yuan at Yingchang and Karakorum (R3: the state lost China and was re-established in the steppe; S17). ' + NY_LIANG[0] + 'In 1388, after the Ming victory at Buir Lake, the Ariq Bökid Yesüder killed Tögüs Temür, took the throne with Oirat support and dropped the dynastic name; a rival branch of the house seizing the existing khanate is a phase, not a new polity (R2 internal; S99 D2 a). The khagans were often figureheads of the Oirat and other chiefs (Esen took the title himself in 1453–1454), until Dayan Khan reunited the eastern Mongols (from c. 1480). Ends when Ejei Khan, son of Ligdan Khan, surrendered to Hong Taiji of the Later Jin with the imperial seal (1635). enwiki ("Northern Yuan") and Seshat ("Late Mongols") treat 1368–1635 as one regime. ' + T_A[0],
               note_zh='自妥懽帖睦尔率朝廷自大都北走上都（1368年9月）起，其朝廷于应昌、哈拉和林仍称大元（R3：失中原而于草原重建；S17）。' + NY_LIANG[1] + '1388年明军捕鱼儿海大捷后，阿里不哥后裔也速迭儿借瓦剌之力杀脱古思帖木儿自立，废大元国号；同一家族旁支夺取既有汗国为阶段而非新政权（R2内部更替；S99 D2 a）。此后大汗多为瓦剌等部首领之傀儡（也先1453—1454年自称大汗），至达延汗（约1480年起）重新统一东蒙古。以林丹汗之子额哲携传国玺降后金皇太极（1635年）为终。英文维基（“北元”）与Seshat（“晚期蒙古”）以1368—1635年为一政权。' + T_A[1])
else:
    d.set_span(NY, 1, source='enwiki;seshat', note_en='From Toghon Temür\'s flight from Dadu to Shangdu (September 1368), with his court, which kept the dynastic name Great Yuan at Yingchang and Karakorum (R3; S17). ' + NY_LIANG[0] + 'Ends in 1388, when after the Ming victory at Buir Lake the Ariq Bökid Yesüder killed Tögüs Temür and dropped the dynastic name (kept as a separate polity, S99 D2 b; enwiki and Seshat treat 1368–1635 as one regime). ' + T_A[0],
               note_zh='自妥懽帖睦尔率朝廷自大都北走上都（1368年9月）起，其朝廷于应昌、哈拉和林仍称大元（R3；S17）。' + NY_LIANG[1] + '以1388年明军捕鱼儿海大捷后阿里不哥后裔也速迭儿杀脱古思帖木儿、废大元国号为终（分立，S99 D2 b；英文维基与Seshat以1368—1635年为一政权）。' + T_A[1])
    d.set_span(TAT, 1, source='enwiki;seshat', note_en='From the accession of the Ariq Bökid Yesüder (1388), who dropped the dynastic name Great Yuan (kept separate from the Northern Yuan P00663, S99 D2 b). The khagans were often figureheads of the Oirat and other chiefs (Esen took the title himself in 1453–1454) until Dayan Khan reunited the eastern Mongols (from c. 1480). Ends when Ejei Khan surrendered to Hong Taiji of the Later Jin with the imperial seal (1635). ' + T_A[0],
               note_zh='自阿里不哥后裔也速迭儿即位、废大元国号（1388年）起（与北元P00663分立，S99 D2 b）。此后大汗多为瓦剌等部首领之傀儡（也先1453—1454年自称大汗），至达延汗（约1480年起）重新统一东蒙古。以额哲携传国玺降后金皇太极（1635年）为终。' + T_A[1])
d.set_span(OIR, 1, source='enwiki', note_en='From 1399, when the Oirats killed Elbeg Khan and broke away from the khagan of the Northern Yuan under their own leaders (Ugetchi Khashikha, Batula/Mahmud, then Toghon and Esen of the Choros). Under Esen (1438–1454) they dominated all Mongolia, captured the Ming emperor at Tumu (1449) and made Esen khagan (1453); after his death the four Oirat tribes acted under changing leaders whose dates are mostly unknown (enwiki lists Khishig, Arkhan, Büüvei, Khongor and Abai Khatan without dates). Ends with the death of Khara Khula (1634), whose son Erdeni Batur founded the Dzungar Khanate (P00828). Evidence tier A (I4 v1.24): Ming records from the first years.' + WO[0],
           note_zh='自1399年瓦剌杀额勒伯克汗、在自己首领（乌格齐哈什哈、巴图拉（马哈木），后为绰罗斯部之脱欢与也先）率领下脱离北元大汗起。也先时期（1438—1454年）称雄全蒙古，土木堡之役俘明英宗（1449年），1453年自立为大汗；也先死后四卫拉特由更迭之首领率领，其年代多不可考（英文维基列有克失克、阿尔罕、布委、和硕尔与阿拜哈坦，皆无年代）。以哈喇忽剌卒（1634年）、其子巴图尔珲台吉建准噶尔汗国（P00828）为终。证据等级A（I4 v1.24）：初年即有明朝记载。' + WO[1])
d.set_span(MOGH, 1, source='enwiki', note_en='From c. 1347, when the Dughlat amir Bulaji raised Tughlugh Timur as khan of the eastern Chagatai lands, independent of the amirs who ruled Transoxiana. Tughlugh Timur converted to Islam (1353) and conquered Transoxiana (1360–1361), lost in 1363. The Dughlat Qamar-ud-din killed Ilyas Khoja and took the title of khan (1368–1390), a usurpation reversed when Timur\'s invasions drove him out and the Chagatayid Khizr Khoja took the throne (1390; title rule). Split on Esen Buqa II\'s death (1462), reunited by Yunus Khan (1472); ends with Yunus Khan\'s death (1487), when his sons divided the khanate (the Turpan Khanate P00748 in the east; Mahmud Khan at Tashkent, G02). ' + T_A[0] + WO[0],
           note_zh='自约1347年朵豁剌惕部异密播鲁只拥立秃忽鲁帖木儿为东察合台地区之汗、脱离统治河中之诸异密起。秃忽鲁帖木儿皈依伊斯兰教（1353年），征服河中（1360—1361年），1363年失之。朵豁剌惕部哈马儿丁杀也里牙思火者自称汗（1368—1390年），帖木儿入侵将其逐走、察合台系黑的儿火者即位（1390年）后篡位告终（称号规则）。也先不花二世卒（1462年）后分裂，羽奴思汗重新统一（1472年）；以羽奴思汗卒（1487年）、诸子分治为终（东部为吐鲁番汗国P00748；西部马哈麻汗据塔什干，见G02）。' + T_A[1] + WO[1])
d.set_span(PHAG, 1, source='enwiki;britannica', note_en='From Tai Situ Changchub Gyaltsen\'s defeat of the Sakya regime (1354), after which he ruled Central Tibet from Nêdong under nominal Yuan, and then Ming, investiture. From 1435 the Rinpungpa, Phagmodrupa ministers in Tsang, ruled much of the west and acted as regents (1491–1499); Ngawang Tashi Drakpa (1499–1564) restored some authority. After his death the gongma were eclipsed. Ends when the Tsangpa ruler conquered Ü (1618); a nominal gongma lived on until 1671. ' + T_A[0],
           note_zh='自大司徒绛曲坚赞推翻萨迦政权（1354年）起，其以乃东为中心统治卫藏，名义上受元、明册封。1435年起帕竹之仁蚌巴大臣据后藏大部，并曾摄政（1491—1499年）；阿旺扎西扎巴（1499—1564年）一度恢复权威。其卒后贡玛权势衰落。以藏巴汗征服前藏（1618年）为终；名义贡玛延至1671年。' + T_A[1])
d.set_span(KD, 1, source='enwiki', note_en='From c. 1389, when the Chagatayid prince Gunashiri (Unaširi), a Buddhist, broke away from the Northern Yuan after the death of Tögüs Temür and established himself at Hami. His successor Engke Temür accepted a Ming guard (1404–1406) and the title Zhongshun Wang, but the Ming did not govern or tax Hami (nominal, I1). The Oirats occupied it in the 1440s; Turpan took Hami in 1473 and 1493, and the Ming reinstated princes of the house several times; whether the Turpan occupations (1473–1482, 1488–1491, 1493–1497) are gaps (§3.3a) is an open question (S99 Q2). Ends with Mansur Khan\'s conquest of Hami (1513). ' + T_A[0] + WO[0],
           note_zh='自约1389年信佛之察合台系宗王兀纳失里于脱古思帖木儿死后脱离北元、据哈密自立起。其继承者安克帖木儿接受明朝设卫（1404—1406年）并受封忠顺王，然明朝不治其地、不征其税（名义臣属，I1）。1440年代为瓦剌所占；吐鲁番于1473年、1493年攻取哈密，明朝屡次复立其王室成员；吐鲁番占领期（1473—1482年、1488—1491年、1493—1497年）是否为中断（§3.3a），待议（S99 Q2）。以满速儿汗攻取哈密（1513年）为终。' + T_A[1] + WO[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source='enwiki')
rp(KAM, [P(1185, 1221, 'Yoritomo to the Jōkyū War', '源赖朝至承久之乱', 'From Yoritomo\'s victory in the Genpei War (1185): shugo and jitō across the provinces, the conquest of the northern Fujiwara (1189), the shogunate (1192) and the rise of the Hōjō regents after his death (1199).',
            '自源赖朝赢得源平合战（1185年）起：于诸国设守护、地头，平定奥州藤原氏（1189年），开设幕府（1192年），其卒（1199年）后北条执权兴起。'),
         P(1221, 1274, 'Hōjō regency', '北条执权时期', 'From the Jōkyū War (1221), in which the shogunate defeated the retired emperor Go-Toba: the Rokuhara deputies in Kyoto, the Council of State (1225) and the Goseibai Shikimoku (1232).',
            '自承久之乱（1221年）幕府击败后鸟羽上皇起：设六波罗探题于京都，置评定众（1225年），颁《御成败式目》（1232年）。'),
         P(1274, 1333, 'The Mongol invasions and tokusō rule', '蒙古来袭与得宗专制', 'From the first Mongol invasion (1274): the second invasion (1281), the rule of the Hōjō main line (tokusō) after the Shimotsuki incident (1285), the debt-relief edict (1297) and the fall of Kamakura in the Genkō War (1333).',
            '自蒙古第一次来袭（1274年）起：第二次来袭（1281年），霜月骚动（1285年）后北条得宗专制，永仁德政令（1297年），终于元弘之乱镰仓陷落（1333年）。')])
rp(KEN, [P(1333, 1336, 'Kenmu Restoration', '建武新政', 'Short phase: Go-Daigo\'s direct rule from Kyoto after the fall of Kamakura (1333), a period of its own in historiography, until Ashikaga Takauji took Kyoto (1336).',
            '短阶段：镰仓幕府灭亡（1333年）后后醍醐天皇于京都亲政，史学上自成一期，至足利尊氏入京（1336年）止。'),
         P(1336, 1392, 'Southern Court at Yoshino', '吉野南朝', 'From Go-Daigo\'s flight to Yoshino (1336): the Southern Court of Go-Daigo, Go-Murakami, Chōkei and Go-Kameyama, Prince Kaneyoshi\'s hold on Kyushu (1361–1372) and the Meitoku compromise (1392).',
            '自后醍醐天皇出奔吉野（1336年）起：后醍醐、后村上、长庆、后龟山之南朝，怀良亲王据九州（1361—1372年），终于明德和约（1392年）。')])
rp(MURO, [P(1336, 1392, 'Nanboku-chō period', '南北朝时代', 'From Takauji\'s capture of Kyoto and the Kenmu Code (1336): the wars with the Southern Court, the Kannō disturbance (1350–1352) and Yoshimitsu\'s rule, until the reunion of the courts (1392).',
             '自尊氏攻入京都并颁《建武式目》（1336年）起：与南朝之战，观应扰乱（1350—1352年），足利义满执政，至南北朝合一（1392年）止。'),
          P(1392, 1467, 'Reunited courts to the Ōnin War', '南北朝合一至应仁之乱', 'From the reunion of the courts (1392): Yoshimitsu\'s Kitayama culture and the tally trade with Ming China (1401), the Ōei invasion (1419), Yoshinori\'s assassination (1441) and Yoshimasa\'s rule.',
             '自南北朝合一（1392年）起：足利义满之北山文化与对明勘合贸易（1401年），应永外寇（1419年），足利义教遇刺（1441年），足利义政执政。'),
          P(1467, 1573, 'Sengoku period', '战国时代', 'From the outbreak of the Ōnin War (1467): the provincial lords acting on their own, the Meiō coup (1493), the arrival of the Portuguese (1543) and firearms, and Oda Nobunaga\'s entry into Kyoto (1568).',
             '自应仁之乱爆发（1467年）起：诸大名各自为政，明应政变（1493年），葡萄牙人到来（1543年）与火枪传入，织田信长上洛（1568年）。')])
rp(MONG, [P(1206, 1227, 'Reign of Chinggis Khan', '成吉思汗时期', 'From the kurultai of 1206: the decimal army and the imperial guard, the Uyghur script for Mongolian, the submission of Western Xia (1210), the wars on the Jin (from 1211) and the conquest of the Khwarazmian Empire (1219–1221).',
             '自1206年忽里勒台起：千户制与怯薛，以畏兀儿字书写蒙古语，西夏臣服（1210年），伐金（1211年起），灭花剌子模（1219—1221年）。'),
          P(1227, 1260, 'Ögedei to Möngke', '窝阔台至蒙哥时期', 'From the conquest of Western Xia and Chinggis Khan\'s death (1227): Karakorum (1235), the conquest of the Jin (1234), the western campaign to Hungary (1236–1242), Möngke\'s census and the fall of Baghdad (1258).',
             '自灭西夏、成吉思汗卒（1227年）起：建哈拉和林（1235年），灭金（1234年），西征至匈牙利（1236—1242年），蒙哥括户，攻陷巴格达（1258年）。')])
rp(YUAN, [P(1260, 1294, 'Reign of Kublai', '忽必烈时期', 'From Kublai\'s election at Kaiping (1260): the war with Ariq Böke (1260–1264), Dadu (1267–1272), the name Great Yuan (1271), the conquest of the Southern Song (1276–1279) and the failed invasions of Japan, Vietnam and Java.',
             '自忽必烈于开平即位（1260年）起：与阿里不哥之战（1260—1264年），营建大都（1267—1272年），建国号大元（1271年），灭南宋（1276—1279年），征日本、安南、爪哇皆不利。'),
          P(1294, 1328, 'Temür to Yesün Temür', '成宗至泰定帝时期', 'From the accession of Temür (1294): peace with the western khanates (1304), the restored civil examinations (1315), the Nanpo incident (1323) and six emperors in thirty-four years.',
             '自铁穆耳即位（1294年）起：与西方诸汗国议和（1304年），恢复科举（1315年），南坡之变（1323年），三十四年间六帝。'),
          P(1328, 1340, 'El Temür and Bayan', '燕铁木儿与伯颜专权', 'From the War of the Two Capitals (1328): the chancellors El Temür and then Bayan of the Merkid ruled through child and puppet emperors, until Toqto\'a\'s coup removed Bayan (1340).',
             '自两都之战（1328年）起：丞相燕铁木儿、后为蔑儿乞伯颜挟幼主与傀儡皇帝执政，至脱脱政变逐伯颜（1340年）止。'),
          P(1340, 1368, 'Toghon Temür and the Red Turbans', '顺帝时期与红巾军', 'From Toghon Temür\'s personal rule after Bayan\'s fall (1340): the Yellow River floods and canal works (1344–1351), the Red Turban rebellion (1351), the rise of regional warlords and the loss of Dadu to the Ming (1368).',
             '自伯颜倒台后妥懽帖睦尔亲政（1340年）起：黄河水患与治河（1344—1351年），红巾军起义（1351年），地方军阀崛起，终失大都于明（1368年）。')])
MING_PH = ([P(1356, 1368, 'Duke and King of Wu', '吴国公、吴王时期', 'From the capture of Jiqing (1356): Zhu Yuanzhang\'s government at Nanjing under the nominal Song of Han Lin\'er, the victory over Chen Youliang at Lake Poyang (1363), the kingdom of Wu (1364) and the defeat of Zhang Shicheng (1367).',
               '自攻取集庆（1356年）起：朱元璋名义上奉韩林儿之宋，于南京立政府，鄱阳湖之战败陈友谅（1363年），称吴王（1364年），灭张士诚（1367年）。')] if MA else []) + [
    P(1368 if not MB else 1364, 1402, 'Hongwu and Jianwen', '洪武、建文时期', ('From the proclamation of the Ming (1368)' if not MB else 'From the kingdom of Wu (1364) and the proclamation of the Ming (1368)') + ': the expulsion of the Mongols, the Yellow Registers (1381), the abolition of the chancellorship (1380), the conquest of Yunnan (1381–1382) and the Jingnan war (1399–1402).',
      ('自建明（1368年）起' if not MB else '自称吴王（1364年）与建明（1368年）起') + '：逐蒙古，编黄册（1381年），废丞相（1380年），平云南（1381—1382年），靖难之役（1399—1402年）。'),
    P(1402, 1449, 'Yongle to Zhengtong', '永乐至正统时期', 'From the Yongle Emperor\'s seizure of the throne (1402): Zheng He\'s voyages (1405–1433), the conquest of Đại Việt (1407) and its loss (1427), the move of the capital to Beijing (1421) and the Grand Secretariat, until the Tumu crisis (1449).',
      '自永乐帝夺位（1402年）起：郑和下西洋（1405—1433年），取安南（1407年）而复失（1427年），迁都北京（1421年），内阁制度形成，至土木之变（1449年）止。'),
    P(1449, 1521, 'Jingtai to Zhengde', '景泰至正德时期', 'From the Tumu crisis and the defence of Beijing (1449): the restoration of Yingzong (1457), the rebuilding of the Great Wall, the Hongzhi revival and the Zhengde Emperor\'s favourites.',
      '自土木之变与北京保卫战（1449年）起：英宗复辟（1457年），重修长城，弘治中兴，正德帝宠信佞幸。'),
    P(1521, 1572, 'Jiajing and Longqing', '嘉靖、隆庆时期', 'From the accession of the Jiajing Emperor and the Great Rites controversy (1521): the wokou raids, Altan Khan\'s raid on Beijing (1550), the lifting of the maritime ban (1567) and the peace with Altan Khan (1571).',
      '自嘉靖帝即位与大礼议（1521年）起：倭寇侵扰，俺答汗兵临北京（庚戌之变，1550年），隆庆开关（1567年），俺答封贡（1571年）。'),
    P(1572, 1644, 'Wanli to Chongzhen', '万历至崇祯时期', 'From the accession of the Wanli Emperor (1572): Zhang Juzheng\'s reforms and the single whip tax, the Imjin war in Korea (1592–1598), the defeat at Sarhu (1619), the Later Jin wars and the peasant rebellions that ended the dynasty (1644).',
      '自万历帝即位（1572年）起：张居正改革与一条鞭法，援朝抗倭（1592—1598年），萨尔浒之败（1619年），与后金之战及农民起义，明亡（1644年）。')]
rp(MING, MING_PH)
NY_PH = [P(1368, 1388, 'Great Yuan in the steppe', '草原上之大元', 'From the flight from Dadu (1368): the Yuan court at Shangdu, Yingchang and Karakorum, the victory over the Ming in the Khangai (1372), the loss of Liaodong and Yunnan (1381) and the defeat at Buir Lake (1388).',
            '自大都北走（1368年）起：元廷驻上都、应昌、哈拉和林，岭北大败明军（1372年），失辽东与云南（1381年），终于捕鱼儿海之败（1388年）。'),
         P(1388, 1454, 'Ariq Bökid khans and Oirat dominance', '阿里不哥系诸汗与瓦剌称雄', 'From Yesüder\'s seizure of the throne (1388): khans raised and killed by Oirat and eastern chiefs (Arughtai, Toghon, Esen), Esen\'s rule through Taisun Khan and his own khanship (1453–1454).',
            '自也速迭儿夺位（1388年）起：诸汗为瓦剌与东部首领（阿鲁台、脱欢、也先）所立所弑，也先挟脱脱不花汗执政并自立为汗（1453—1454年）。'),
         P(1454, 1480, 'The small khans', '小汗时期', 'From Esen\'s death (1454): short-lived khans under the Ongliud, Yongshiyebu and Ordos chiefs, and an interregnum (1466–1475), until Mandughai raised Batu Möngke (Dayan Khan).',
            '自也先之死（1454年）起：诸小汗为翁里郁特、永谢布、鄂尔多斯等部首领所挟，并有空位期（1466—1475年），至满都海扶立巴图孟克（达延汗）止。'),
         P(1480, 1547, 'Dayan Khan and Bodi Alagh', '达延汗与博迪汗时期', 'From the enthronement of Dayan Khan (1480; also given as 1479): the six tümens under his sons, the victory at Dalan Terigün (1510), raids on the Ming frontier and Bodi Alagh Khan\'s reign.',
            '自达延汗即位（1480年，或作1479年）起：分六万户由诸子统领，达兰特哩衮之战（1510年），侵扰明边，博迪汗在位。'),
         P(1547, 1604, 'Darayisung to Buyan', '打来孙至布延汗时期', 'From the accession of Darayisung (1547): the khagan\'s Chakhar moved east under pressure from Altan Khan of the Tümed, Tümen Khan\'s code and conversion to Tibetan Buddhism (1576), while the Tümed and Khalkha princes acted on their own.',
            '自打来孙即位（1547年）起：迫于土默特俺答汗，大汗所领察哈尔东迁；图们汗立法并皈依藏传佛教（1576年）；土默特、喀尔喀诸部各自为政。'),
         P(1604, 1635, 'Ligdan Khan', '林丹汗时期', 'From the accession of Ligdan Khan (1604): his attempt to restore the khagan\'s power by force, the Mongolian Kanjur (1628–1629), the wars with the Later Jin and the Mongol princes, his death (1634) and Ejei\'s surrender (1635).',
            '自林丹汗即位（1604年）起：以武力重振汗权，译成蒙文《甘珠尔》（1628—1629年），与后金及蒙古诸部交战，林丹汗卒（1634年），额哲投降（1635年）。')]
if MERGE:
    rp(NY, NY_PH)
else:
    rp(NY, NY_PH[:1]); rp(TAT, NY_PH[1:])
NYPH = (PH[NY] if MERGE else PH[NY] + PH[TAT])      # the six phases in order
rp(OIR, [P(1399, 1438, 'Mahmud and Toghon', '马哈木与脱欢时期', 'From the Oirat break with the khagan (1399): the Ming titles for Mahmud and his peers (1409), wars with Arughtai and the eastern Mongols, and Toghon\'s rise over all the Oirats.',
            '自瓦剌与大汗决裂（1399年）起：马哈木等受明封王（1409年），与阿鲁台及东蒙古交战，脱欢统一瓦剌诸部。'),
         P(1438, 1454, 'Esen Taishi', '也先太师时期', 'From Esen\'s succession (1438): the subjection of Hami, Moghulistan and the Jurchens, the capture of the Ming emperor at Tumu (1449), Esen\'s khanship (1453) and his murder (1454).',
            '自也先继位（1438年）起：征服哈密、东察合台与女真，土木堡俘明英宗（1449年），自立为汗（1453年），被杀（1454年）。'),
         P(1454, 1552, 'The four tribes after Esen', '也先之后之四部', 'From Esen\'s death (1454): Amasanj and Ishtömör, then leaders whose dates are unknown, wars with the eastern Mongols and Moghulistan, until Altan Khan drove the Oirats from Karakorum (1552).',
            '自也先之死（1454年）起：阿马桑赤、伊什托莫尔，其后首领年代不详，与东蒙古、东察合台交战，至俺答汗将瓦剌逐出哈拉和林（1552年）止。'),
         P(1552, 1634, 'Retreat west and Khara Khula', '西迁与哈喇忽剌时期', 'From the loss of Karakorum (1552): the Oirats in the Altai and Dzungaria, wars with the Khalkha Altan Khans, the Torghut move to the Volga (1616–1617), conversion to Gelug Buddhism (1615–1616) and Khara Khula\'s leadership of the Choros.',
            '自失哈拉和林（1552年）起：瓦剌退居阿尔泰与准噶尔，与喀尔喀阿勒坦汗交战，土尔扈特西迁伏尔加河（1616—1617年），皈依格鲁派（1615—1616年），哈喇忽剌统领绰罗斯部。')])
rp(MOGH, [P(1347, 1368, 'Tughlugh Timur and Ilyas Khoja', '秃忽鲁帖木儿与也里牙思火者', 'From Tughlugh Timur\'s elevation (c. 1347): his conversion to Islam (1353), the conquest of Transoxiana (1360–1361) and its loss under Ilyas Khoja (1363–1365).',
             '自秃忽鲁帖木儿被拥立（约1347年）起：皈依伊斯兰教（1353年），征服河中（1360—1361年），也里牙思火者时失之（1363—1365年）。'),
          P(1368, 1390, 'Qamar-ud-din\'s usurpation', '哈马儿丁篡位时期', 'From the murder of Ilyas Khoja (1368): the Dughlat Qamar-ud-din as khan, the purge of the Chagatai house and Timur\'s repeated invasions of Moghulistan (1370–1390).',
             '自也里牙思火者被杀（1368年）起：朵豁剌惕部哈马儿丁称汗，屠戮察合台家族，帖木儿屡次入侵（1370—1390年）。'),
          P(1390, 1429, 'Khizr Khoja and his sons', '黑的儿火者及其诸子', 'From Khizr Khoja\'s accession (1390): peace and marriage with Timur (1397), envoys to the Ming, Timurid raids (1400) and the wars of Muhammad Khan\'s heirs.',
             '自黑的儿火者即位（1390年）起：与帖木儿议和联姻（1397年），遣使明朝，帖木儿系入侵（1400年），马哈麻汗诸后嗣相争。'),
          P(1429, 1462, 'Reign of Esen Buqa II', '也先不花二世时期', 'From the death of Awais Khan (1429): Esen Buqa II against his brother Yunus and the Timurid-backed Satuq Khan, the recovery of Kashgar (1433), raids on the Timurids and Oirat attacks.',
             '自歪思汗卒（1429年）起：也先不花二世与其兄羽奴思及帖木儿系所扶之撒都汗相争，收复喀什噶尔（1433年），侵扰帖木儿帝国，遭瓦剌进攻。'),
          P(1462, 1487, 'Reign of Yunus Khan', '羽奴思汗时期', 'From Esen Buqa II\'s death (1462): Yunus Khan in the west against Dost Muhammad and Kebek in the east, the reunion of the khanate (1472), wars with the Uzbeks and the capture of Tashkent (1484).',
             '自也先不花二世卒（1462年）起：羽奴思汗据西部，与东部之朵豁剌特·马黑麻、克伯相争，重新统一（1472年），与乌兹别克交战，取塔什干（1484年）。')])
rp(PHAG, [P(1354, 1435, 'Changchub Gyaltsen to Drakpa Jungne', '绛曲坚赞至扎巴迥乃时期', 'From the defeat of the Sakya (1354): the dzong fortresses and the new law code, Ming titles (1373, 1406), Drakpa Gyaltsen\'s long reign (1385–1432) and the founding of the Gelug order by Tsongkhapa (Ganden, 1409).',
             '自推翻萨迦（1354年）起：设宗堡，颁新法典，受明朝封号（1373、1406年），扎巴坚赞长期在位（1385—1432年），宗喀巴创格鲁派（甘丹寺，1409年）。'),
          P(1435, 1499, 'Rinpungpa ascendancy', '仁蚌巴专权时期', 'From the Rinpungpa seizure of Samdrubtse in Tsang (1435): civil war after Drakpa Jungne, the Rinpungpa occupation of Lhasa (1498) and the Rinpungpa regent Tsokye Dorje (1491–1499).',
             '自仁蚌巴夺取后藏桑珠孜（1435年）起：扎巴迥乃之后内乱，仁蚌巴占领拉萨（1498年），仁蚌巴之措杰多吉摄政（1491—1499年）。'),
          P(1499, 1564, 'Reign of Ngawang Tashi Drakpa', '阿旺扎西扎巴时期', 'From the enthronement of Ngawang Tashi Drakpa (1499): the Rinpungpa driven from Lhasa (1517), Ming investiture, the rebellions of 1553–1554 and his grandson\'s first reign.',
             '自阿旺扎西扎巴即位（1499年）起：逐仁蚌巴出拉萨（1517年），受明朝册封，1553—1554年叛乱，其孙一度在位。'),
          P(1564, 1618, 'Eclipse of the gongma', '贡玛势衰时期', 'From the death of Ngawang Tashi Drakpa (1564): a vacancy until Ngawang Drakpa Gyaltsen was acknowledged (1576), the rise of the Tsangpa (1565) and the conquest of Ü (1618).',
             '自阿旺扎西扎巴卒（1564年）起：空位至阿旺扎巴坚赞获承认（1576年），藏巴汗兴起（1565年），终于征服前藏（1618年）。')])
rp(KD, [P(1389, 1472, 'Gunashiri\'s house', '兀纳失里家族时期', 'From Gunashiri\'s establishment at Hami (c. 1389): the Ming guard and the title Zhongshun Wang (1404–1406), Oirat occupations (1440s) and the pro-Mongol coup (1463).',
           '自兀纳失里据哈密（约1389年）起：明朝设卫并封忠顺王（1404—1406年），瓦剌占领（1440年代），亲蒙古派政变（1463年）。'),
        P(1472, 1492, 'Qanšin and the Turpan wars', '罕慎与吐鲁番之战', 'From the rule of Qanšin (1472): the conquest of Hami by Turpan (1473), the court at Kuyu in Ming territory, the recovery of Hami (1482) and Qanšin\'s murder by Ahmad Alaq (1488).',
           '自罕慎执政（1472年）起：吐鲁番攻取哈密（1473年），朝廷寄居明境苦峪，收复哈密（1482年），罕慎为阿黑麻所杀（1488年）。'),
        P(1492, 1513, 'Šamba and Beyazıt', '陕巴与拜牙即时期', 'From the Ming installation of Šamba of Gunashiri\'s house (1492): his capture by Turpan (1493), his restoration (1497), Beyazıt\'s reign and Mansur Khan\'s conquest (1513).',
           '自明朝立兀纳失里家族之陕巴（1492年）起：为吐鲁番所掳（1493年），复立（1497年），拜牙即在位，终于满速儿汗攻取哈密（1513年）。')])

# ------------------------------------------------------------------ 4. RULERS (enwiki dynasty and ruler lists through search extracts; Britannica for the
#     Ashikaga shoguns, Zhu Yuanzhang and the dynasty dates)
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
    R(rid, source=src, reason=why)                      # rename_ruler does not set the row's source (S98 lesson)
def ok(rid, src='enwiki'):
    R(rid, source=src, reason='checked against the enwiki ruler list')
def rows_of(pid):
    return [r['ruler_id'] for r in sorted(d.rulers(pid), key=lambda r: (int(r['start'] or 0), r['ruler_id']))]
EMP, TENNO, NORTH, SHOGUN, SHIKKEN, KHAN, KHAGAN, DAHAN, KING, REG, DOW, CHANC, DESI, DUKE = (
    'title.emperor', 'title.emperor_tianhuang', 'title.emperor_northern_court', 'title.shogun', 'title.shikken', 'title.khan', 'title.khagan',
    'title.khagan_dahan', 'title.king_wang', 'title.regent_shezheng', 'title.empress_regent_shezhenghuangtaihou', 'title.chengxiang', 'title.desi', 'title.duke')
d.add_term('titles', id='title.taishi', en='Taishi', zh='太师', gender='m', source='enwiki',
           note_en='Mongol tayishi, from the Chinese Grand Preceptor: the title of the Oirat leaders (Toghon, Esen) and of other great chiefs', note_zh='蒙古语“太师”，源自汉语官名：瓦剌首领（脱欢、也先）及其他大首领之称号')
d.add_term('titles', id='title.gongma', en='Gongma', zh='贡玛', gender='m', source='enwiki',
           note_en='"The high one": the royal title of the Phagmodrupa rulers from Drakpa Gyaltsen (1385)', note_zh='意为“至上者”：帕竹统治者自扎巴坚赞（1385年）起之王号')

# Kamakura (dual rule: emperors as nominal monarchs, shoguns and then the Hōjō regents as effective rulers)
for rid in rows_of(KAM):
    ok(rid)
R('R009112', start=1185, source='enwiki;britannica', reason='effective ruler from the Genpei victory (1185); shogun 1192')
note('R009112', 'Lord of Kamakura from the Genpei victory (1185), when the court granted him the shugo and jitō; shogun 1192–1199', '源平合战胜利（1185年）后为镰仓殿，朝廷许设守护、地头；1192—1199年任将军', src='enwiki;britannica')
R('R009114', start=1203, reason='first shikken from 1203 (enwiki "Shikken")')
note('R009114', 'Leading member of the Council of Thirteen from 1199; first shikken (1203)', '1199年起为十三人合议之首；1203年任首任执权')
note('R009115', 'Head of the Minamoto from 1199, restrained by the Council of Thirteen; shogun 1202–1203', '1199年起为源氏家督，受十三人合议节制；1202—1203年任将军')
note('R009116', 'A figurehead under the Hōjō regents; murdered (1219)', '北条执权下之傀儡；遇刺（1219年）')
note('R009117', 'After Sanetomo\'s murder (1219) he ruled with his sister Hōjō Masako, the "nun shogun"; won the Jōkyū War (1221)', '实朝遇刺（1219年）后与其姊“尼将军”北条政子共掌政权；赢得承久之乱（1221年）')
note('R009121', 'Issued the Goseibai Shikimoku (1232)', '颁布《御成败式目》（1232年）')
note('R009134', 'Regent during both Mongol invasions (1274, 1281)', '两次蒙古来袭时之执权（1274、1281年）')
note('R009147', 'Retired as shikken in 1326 but kept power as head of the main line (tokusō) until 1333', '1326年辞执权，然以得宗身份掌权至1333年')
note('R009151', 'Enthroned by the shogunate after Go-Daigo\'s failed rising (1331); the first emperor of the Northern Court', '后醍醐举兵失败（1331年）后由幕府拥立；北朝首位天皇')

# Kenmu Restoration and the Southern Court
for rid in rows_of(KEN):
    ok(rid)
note('R013139', 'Ruled directly from Kyoto (1333–1336), then held court at Yoshino', '于京都亲政（1333—1336年），后于吉野设朝')
note('R013180', 'Handed the regalia to Go-Komatsu in the Meitoku compromise (1392)', '于明德和约中将神器交后小松天皇（1392年）')

# Muromachi (Ashikaga) shogunate: Britannica's list of the Ashikaga shoguns for the shogunal dates
for rid in rows_of(MURO):
    ok(rid)
R('R013171', start=1336, source='enwiki;britannica', reason='effective ruler from the capture of Kyoto and the Kenmu Code (1336); shogun 1338')
note('R013171', 'Took Kyoto and issued the Kenmu Code (1336); shogun 1338–1358', '攻入京都、颁《建武式目》（1336年）；1338—1358年任将军', src='enwiki;britannica')
R('R013177', start=1368, source='enwiki;britannica', reason='shogun from 1368 (Britannica)')
note('R013177', 'Shogun 1368–1394; ruled as Grand Minister and retired shogun until his death (1408); reunited the courts (1392)', '1368—1394年任将军；后以太政大臣与前将军身份执政至卒（1408年）；促成南北朝合一（1392年）', src='enwiki;britannica')
note('R013182', 'Shogun 1395–1423; ruled again after his son Yoshikazu\'s death (1425–1428)', '1395—1423年任将军；其子义量卒后复执政（1425—1428年）')
R('R013188', end=1473, source='enwiki;britannica', reason='shogun 1449–1473 (Britannica); retired in favour of Yoshihisa')
note('R013188', 'Retired in 1473 and built the Ginkaku-ji; influential until his death (1490)', '1473年退位，建银阁寺；至卒（1490年）仍有影响')
R('R013190', start=1473, source='enwiki;britannica', reason='shogun 1473–1489 (Britannica)')
R('R013192', start=1494, source='enwiki;britannica', reason='shogun 1494–1508 (Britannica)')
note('R013192', 'Installed by the kanrei Hosokawa Masamoto in the Meiō coup (1493)', '由管领细川政元于明应政变中拥立（1493年）')
R('R013194', end=1521, source='enwiki;britannica', reason='second reign 1508–1521 (Britannica)')
R('R013195', start=1521, end=1546, source='enwiki;britannica', reason='shogun 1521–1546 (Britannica)')
R('R013197', start=1546, source='enwiki;britannica', reason='shogun 1546–1565 (Britannica)')
note('R013197', 'Killed by the Miyoshi triumvirs (1565)', '为三好三人众所杀（1565年）')
note('R013200', 'Installed by Oda Nobunaga (1568), who drove him from Kyoto (1573); kept the title until 1588', '由织田信长拥立（1568年），1573年为其逐出京都；保有将军名号至1588年')

# Mongol Empire
for rid in rows_of(MONG):
    ok(rid)
for rid in ('R009339', 'R009341', 'R009343'):
    R(rid, title_id=DAHAN, reason='khagan (qa\'an), the title from Ögedei on (enwiki)')
R('R009340', start=1241, reason='regent from Ögedei\'s death (December 1241)')
note('R009337', 'Chinggis Khan; the title of khagan (qa\'an) was used from Ögedei', '成吉思汗；自窝阔台起称合罕（大汗）')
add(MONG, 'Ariq Böke', '阿里不哥', 1259, 1260, title=REG, role='regent', nen='Left in charge of Karakorum by Möngke; elected khagan there in 1260, against Kublai', nzh='蒙哥留守哈拉和林；1260年于此被推举为大汗，与忽必烈对立')

# Yuan
for rid in rows_of(YUAN):
    ok(rid)
add(YUAN, 'Ariq Böke', '阿里不哥', 1260, 1264, title=DAHAN, role='rival_claimant', nen='Khagan at Karakorum, defeated by Kublai in the Toluid civil war (1260–1264)', nzh='于哈拉和林称大汗，拖雷家族内战中为忽必烈所败（1260—1264年）')
add(YUAN, 'El Temür', '燕铁木儿', 1328, 1333, title=CHANC, role='effective_ruler', nen='Kipchak commander who won the War of the Two Capitals (1328) and made and unmade emperors as chancellor', nzh='钦察将领，赢得两都之战（1328年），以丞相身份废立皇帝')
add(YUAN, 'Bayan', '伯颜', 1333, 1340, title=CHANC, role='effective_ruler', nen='Merkid chancellor who dominated Toghon Temür, abolished the examinations (1335) and was ousted by his nephew Toqto\'a (1340)', nzh='蔑儿乞部丞相，挟制妥懽帖睦尔，废科举（1335年），1340年为其侄脱脱所逐')
note('R010096', 'Ruled in person after Bayan\'s fall (1340); fled to Shangdu (1368)', '伯颜倒台（1340年）后亲政；1368年北走上都')

# Ming
for rid in rows_of(MING):
    ok(rid)
if MA:
    add(MING, 'Zhu Yuanzhang', '朱元璋', 1356, 1364, title=DUKE, alt_en='Duke of Wu', alt_zh='吴国公', src='enwiki;britannica',
        nen='Ruled Nanjing from 1356 as an officer of Han Lin\'er\'s rebel Song (head of its Jiangnan province; Duke of Wu 1361)', nzh='1356年起以韩林儿之宋将领身份据南京（江南行省长官；1361年封吴国公）')
if MA or MB:
    add(MING, 'Zhu Yuanzhang', '朱元璋', 1364, 1368, title=KING, alt_en='King of Wu', alt_zh='吴王', src='enwiki;britannica',
        nen='Proclaimed himself King of Wu (4 February 1364), still under Han Lin\'er\'s Longfeng era until 1366', nzh='1364年2月4日自称吴王，至1366年仍用韩林儿龙凤年号')
note('R013510', 'Proclaimed the Ming at Nanjing (23 January 1368)', '1368年1月23日于南京称帝建明', src='enwiki;britannica')
note('R013511', 'Driven out by his uncle Zhu Di in the Jingnan war (1402); fate unknown', '靖难之役中为其叔朱棣所逐（1402年）；下落不明')
note('R013515', 'Captured by Esen at Tumu (1449); restored in 1457', '土木之变为也先所俘（1449年）；1457年复辟')
add(MING, 'Grand Empress Dowager Zhang', '张太皇太后', 1435, 1442, title=DOW, role='regent', nen='Grandmother of the eight-year-old Yingzong; guided the government with the grand secretaries (the Three Yangs) until her death', nzh='八岁英宗之祖母；与“三杨”等内阁大臣共理朝政至卒')
add(MING, 'Zhang Juzheng', '张居正', 1572, 1582, title=REG, role='regent', nen='Senior Grand Secretary who governed for the child Wanli Emperor with Empress Dowager Li (de facto regent); land survey and single whip tax', nzh='首辅，与李太后共为幼年万历帝理政（事实上之摄政）；清丈田亩，推行一条鞭法')
note('R013523', 'Withdrew from court business after about 1587', '约1587年后怠于临朝')

# Northern Yuan (+ Tatars): one office, khagan (大汗)
for rid in rows_of(NY) + ([] if MERGE else rows_of(TAT)):
    ok(rid)
for rid in ('R013674', 'R013675', 'R013676', 'R013677', 'R013678', 'R013679', 'R013680', 'R013681', 'R013682', 'R013683', 'R013684', 'R013685',
            'R013686', 'R013687', 'R013688', 'R013689', 'R013690', 'R013691', 'R013692', 'R013693', 'R013694', 'R013695', 'R013696'):
    R(rid, title_id=DAHAN, reason='the khagan of the Mongols, as the Northern Yuan khans (enwiki "Northern Yuan")')
note('R013674', 'Jorightu Khan, of the Ariq Böke line; killed Tögüs Temür (1388) and dropped the name Great Yuan', '卓里克图汗，阿里不哥后裔；杀脱古思帖木儿（1388年），废大元国号')
note('R013678', 'Guilichi, a non-Chinggisid usurper according to Ming sources', '鬼力赤；明朝文献称其非黄金家族')
R('R013680', start=1412, reason='enthroned by the Oirats in 1412 (enwiki "Northern Yuan")')
note('R013683', 'Toqtoa Buqa, khagan under Esen\'s control; killed by Esen\'s men (1452)', '脱脱不花，受也先控制；为也先所杀（1452年）')
note('R013685', 'Esen Taishi of the Oirats, the only non-Borjigin khagan (1453–1454); his title was not accepted and he was killed (1454); the house of Chinggis returned (title rule, no split)', '瓦剌也先太师，唯一非孛儿只斤氏之大汗（1453—1454年）；不为诸部所认，被杀（1454年）；黄金家族复位（称号规则，不分立）')
R('R013689', certainty='disputed', reason='Dayan Khan from 1480 (also given as 1479); reign dates disputed (1464–1543 in some accounts)')
note('R013689', 'Batu Möngke, raised by Queen Mandukhai; reunited the eastern Mongols; dates disputed (also 1464–1543)', '巴图孟克，满都海哈屯所立；重新统一东蒙古；年代有争议（亦作1464—1543年）')
note('R013690', 'Usurper, a son of Dayan Khan, during the minority of Bodi Alagh', '篡位者，达延汗之子，趁博迪汗年幼自立')
note('R013693', 'Converted to the Karma Kagyu (1576) and issued a law code', '皈依噶玛噶举派（1576年）并颁法典')
note('R013695', 'Ligdan Khan; died of smallpox in Kokonor (1634)', '林丹汗；1634年于青海死于天花')
note('R013696', 'Ejei Khan; surrendered to Hong Taiji with the imperial seal (1635)', '额哲；携传国玺降皇太极（1635年）')
add(NYL, 'Esen', '也先', 1439, 1453, title='title.taishi', role='effective_ruler', nen='Taishi of the Oirats, who governed the khanate through Taisun Khan; khagan 1453–1454', nzh='瓦剌太师，挟脱脱不花汗执掌汗国；1453—1454年自立为汗')

# Oirats
for rid in rows_of(OIR):
    ok(rid)
R('R013881', title_id=KHAN, reason='leader of the Four Oirats, called khan (enwiki "Oirat Confederation")')
note('R013881', 'Killed Elbeg Khan (1399); identified with Möngke-Temür in some accounts', '杀额勒伯克汗（1399年）；或以为即猛哥帖木儿')
add(OIR, 'Batula', '巴图拉', 1399, 1408, title=CHANC, alt_en='Mahmud', alt_zh='马哈木', nen='Chinsan (chancellor) of the Choros; created Prince Shunning by the Ming (1409); died 1416', nzh='绰罗斯部丞相；明封顺宁王（1409年）；卒于1416年')
for rid in ('R013882', 'R013883', 'R013884', 'R013885'):
    R(rid, title_id='title.taishi', reason='taishi, the title of the Choros leaders (enwiki)')
note('R013883', 'Khagan of the Mongols 1453–1454 (see the Northern Yuan)', '1453—1454年为蒙古大汗（见北元）')
add(OIR, 'Khara Khula', '哈喇忽剌', 1600, 1634, title='title.taishi', sp='circa', nen='Taishi of the Choros, descendant of Esen; united the Choros, Dörbet and Khoid against the Khalkha Altan Khan (1606–1627); father of Erdeni Batur', nzh='绰罗斯部太师，也先后裔；联合绰罗斯、杜尔伯特、辉特对抗喀尔喀阿勒坦汗（1606—1627年）；巴图尔珲台吉之父')

# Moghulistan (enwiki "List of Chagatai khans" and the khan articles)
for rid in rows_of(MOGH):
    ok(rid)
R('R013282', start=1347, end=1363, start_precision='circa', reason='khan from c. 1347 to his death (1363)')
R('R013283', start=1363, end=1368, reason='Ilyas Khoja 1363–1368 (enwiki)')
note('R013283', 'Murdered by Qamar-ud-din (1368)', '为哈马儿丁所杀（1368年）')
R('R013284', start=1368, end=1390, reason='Qamar-ud-din Khan Dughlat 1368–1390 (enwiki)')
note('R013284', 'Dughlat amir who took the title of khan, the only Dughlat to do so; disappeared during Timur\'s invasion (1390)', '朵豁剌惕部异密，自称汗，为该部唯一称汗者；帖木儿入侵时失踪（1390年）')
R('R013285', start=1390, end=1399, reason='Khizr Khoja 1390–1399 (enwiki)')
ren('R013288', name_en='Sher Muhammad', name_zh='失儿马黑麻', note_en='Son of Muhammad Khan; deposed by Uwais Khan with Timurid help (1425)', note_zh='马哈麻汗之子；1425年歪思汗借帖木儿系之助废之',
    why='the legacy row "Naqsh-i-Jahan 失儿马黑麻 1415" is Sher Muhammad (1421–1425)')
R('R013288', start=1421, end=1425, reason='Sher Muhammad 1421–1425 (enwiki)')
ren('R013289', name_en='Naqsh-i-Jahan', name_zh='纳黑失只罕', why='enwiki: Naqsh-i-Jahan 1415–1418 (there was no "Naqsh-i-Jahan II")')
R('R013289', start=1415, end=1418, reason='Naqsh-i-Jahan 1415–1418 (enwiki)')
R('R013290', start=1418, end=1421, reason='Uwais Khan, first reign 1418–1421 (enwiki)')
add(MOGH, 'Uwais Khan', '歪思汗', 1425, 1429, title=KHAN, nen='Second reign; killed in battle against Satuq Khan (1429)', nzh='第二次在位；与撒都汗交战时阵亡（1429年）')
R('R013291', start=1429, reason='Esen Buqa II from 1429 (enwiki)')
add(MOGH, 'Satuq Khan', '撒都汗', 1429, 1434, title=KHAN, role='rival_claimant', nen='Installed by the Timurid Ulugh Beg; held Kashgar', nzh='帖木儿系兀鲁伯所立；据喀什噶尔')
add(MOGH, 'Dost Muhammad', '朵豁剌特·马黑麻', 1462, 1469, title=KHAN, role='rival_claimant', nen='Son of Esen Buqa II, khan in the east (Aksu) against Yunus Khan', nzh='也先不花二世之子，于东部（阿克苏）称汗，与羽奴思汗对立')
add(MOGH, 'Kebek Sultan', '克伯', 1469, 1472, title=KHAN, role='rival_claimant', nen='Son of Dost Muhammad, a child khan in the east; killed (1472), after which Yunus reunited the khanate', nzh='朵豁剌特·马黑麻之子，东部幼主；被杀（1472年）后羽奴思汗重新统一')
note('R023509', 'Khan in the west from 1462, of the whole khanate from 1472; took Tashkent (1484)', '1462年起据西部，1472年起统全国；1484年取塔什干')

# Phagmodrupa (enwiki "List of rulers of Tibet" and the ruler articles)
for rid in rows_of(PHAG):
    ok(rid)
for rid in ('R013444', 'R013445', 'R013446', 'R013447', 'R013448', 'R013450', 'R013451', 'R013452', 'R013453', 'R013454'):
    R(rid, title_id='title.gongma', reason='gongma, the royal title from Drakpa Gyaltsen (1385) on (enwiki)')
note('R013440', 'Tai Situ; defeated the Sakya (1354)', '大司徒；推翻萨迦（1354年）')
R('R013446', certainty='disputed', reason='Sangye Gyaltsen\'s rule (1445–1448) was contested')
ren('R013451', name_zh='阿旺扎巴坚赞', note_en='Grandson of Ngawang Tashi Drakpa; first reign after the rebellions of 1553–1554', note_zh='阿旺扎西扎巴之孙；1553—1554年叛乱后首次在位',
    why='the legacy Chinese name 卓尾贡波 is Drowai Gonpo, his father')
R('R013451', end=1557, end_precision='circa', reason='first reign 1554–1556/57 (enwiki)')
R('R013452', start=1557, start_precision='circa', reason='second reign 1556/57–1564 (enwiki)')
ren('R013453', name_zh='阿旺扎巴坚赞', note_en='Acknowledged as gongma in 1576 after a vacancy; the Phagmodrupa no longer ruled most of Central Tibet', note_zh='空位后于1576年获承认为贡玛；帕竹已不再统治卫藏大部',
    why='the legacy Chinese name 卓尾贡波 is Drowai Gonpo')
R('R013453', end=1604, end_precision='circa', reason='died 1603/04 (enwiki)')
R('R013454', end=1613, end_precision='circa', reason='Mipham Wanggyur Gyalpo 1604–1613 (enwiki); nominal gongma followed until 1671')
note('R013454', 'Of a rival branch; the last gongma with real power in Ü; nominal gongma followed until 1671', '出自旁支；最后一位于前藏握有实权之贡玛；其后名义贡玛延至1671年')

# Kara Del (enwiki "Kara Del", after the Japanese and Chinese Wikipedias)
for rid in rows_of(KD):
    ok(rid)
R('R013697', start_precision='circa', reason='established at Hami c. 1389')
note('R013697', 'Gunashiri, a Chagatayid prince; title Prince of Weiwu Xining under the Yuan', '兀纳失里，察合台系宗王；元封威武西宁王')
note('R013698', 'Accepted the Ming guard and the title Zhongshun Wang (1404)', '接受明朝设卫并受封忠顺王（1404年）')
note('R013704', 'Queen mother, regent; rivalled by Baγ Temür (1466–1472)', '王母，摄政；与把塔木儿对立（1466—1472年）')
note('R013705', 'A Hami chief chosen by the Ming as leader without the royal title; killed by Ahmad Alaq of Turpan (1488)', '明朝所选之哈密首领，未封王；为吐鲁番阿黑麻所杀（1488年）')
note('R013707', 'Of Gunashiri\'s house, installed by the Ming (1492); captured by Turpan (1493)', '兀纳失里家族成员，明朝所立（1492年）；为吐鲁番所掳（1493年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, ethnic groups, ideology; codes
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in [
        ('place.shangdu', 'Shangdu', '上都', 'Zhenglan Banner', '正蓝旗', 'Xanadu || ~Zhenglan Banner', 'Kaiping, Kublai\'s capital until Dadu (1272) and then the summer capital; burned by the Red Turbans (1358)', '开平，大都建成（1272年）前为忽必烈之都，后为夏都；1358年为红巾军所焚'),
        ('place.yingchang', 'Yingchang', '应昌', 'Hexigten Banner', '克什克腾旗', 'zh:应昌路 || ~Hexigten Banner', 'Seat of the Yuan court in exile (1369–1370); the point is that of Hexigten Banner (approximate)', '元廷流亡驻地（1369—1370年）；坐标取今克什克腾旗（近似）'),
        ('place.yoshino', 'Yoshino', '吉野', 'Yoshino', '吉野町', 'Yoshino, Nara || ~Yoshino', 'Seat of the Southern Court (from 1336); the court also stayed at Anō and other places', '南朝驻地（1336年起）；朝廷亦曾驻贺名生等地', 'JPN'),
        ('place.avarga', 'Avarga', '阿兀拉黑', 'Delgerkhaan', '德勒格尔汗', 'Avarga || ~Delgerkhaan, Khentii', 'Chinggis Khan\'s great camp (ordo) on the Kherlen, before Karakorum (1235)', '成吉思汗于克鲁伦河畔之大斡耳朵，哈拉和林（1235年）以前之驻地', 'MNG'),
        ('place.aksu', 'Aksu', '阿克苏', 'Aksu', '阿克苏', 'Aksu, Xinjiang || ~Aksu', 'Seat of Esen Buqa II and of the eastern khans of Moghulistan', '也先不花二世及东察合台东部诸汗之驻地')]:
    term(*args[:6], nen=args[6], nzh=args[7], country=args[8] if len(args) > 8 else 'CHN')
for pid_, req in [('place.kamakura', 'Kamakura || ~Kamakura, Kanagawa'), ('place.khanbaliq', 'Khanbaliq || ~Beijing'), ('place.karakorum', 'Karakorum || ~Kharkhorin'),
                  ('place.almaliq', 'Almaliq || ~Huocheng County'), ('place.beijing', 'Beijing'), ('place.hami', 'Hami'), ('place.nanjing', 'Nanjing'),
                  ('place.phagmodru', 'zh:乃东区 || ~Nêdong District')]:
    t_ = next((t for t in d.t['vocab/places'] if t['id'] == pid_), {})
    if not (t_.get('wikidata') or t_.get('lat')):
        d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and (not r['start'] or not r['source']):
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source='enwiki')
NYE = 1635 if MERGE else 1388
# ethnic groups
for pid, eth, en, zh, s, e in [(KAM, 'eth.yamato', 'The Minamoto shoguns and the Hōjō regents', '源氏将军与北条执权', 1185, 1333),
                               (KEN, 'eth.yamato', 'The imperial house (Daikakuji line)', '天皇家（大觉寺统）', 1333, 1392),
                               (MURO, 'eth.yamato', 'The Ashikaga house', '足利氏', 1336, 1573),
                               (MONG, 'eth.mongol', 'The Borjigin (Golden Family)', '孛儿只斤氏（黄金家族）', 1206, 1260),
                               (YUAN, 'eth.mongol', 'The Borjigin house of Kublai', '忽必烈之孛儿只斤氏', 1260, 1368),
                               (NY, 'eth.mongol', 'The Borjigin (Kublaid, then Ariq Bökid and Dayanid lines)', '孛儿只斤氏（忽必烈系，后为阿里不哥系与达延汗系）', 1368, NYE),
                               (MING, 'eth.han', 'The Zhu house', '朱氏', M0, 1644),
                               (OIR, 'eth.oirats', 'The Choros and other Oirat chiefs', '绰罗斯部及其他卫拉特首领', 1399, 1634),
                               (MOGH, 'eth.mongol', 'The Chagatayid house, with the Dughlat amirs; Turkicised during the 15th century', '察合台家族与朵豁剌惕部异密；15世纪突厥化', 1347, 1487),
                               (PHAG, 'eth.tibetan', 'The Lang (Rlangs) clan of Phagmodru', '帕竹之朗氏家族', 1354, 1618),
                               (KD, 'eth.mongol', 'Gunashiri\'s Chagatayid house, ruling Uyghur and Mongol subjects', '兀纳失里之察合台家族，统治畏兀儿与蒙古臣民', 1389, 1513)]:
    att(pid, 'ethnic_group', eth, 'ruling', s, e, 'true', en, zh, cert='probable' if pid == KD else '')
if not MERGE:
    att(TAT, 'ethnic_group', 'eth.mongol', 'ruling', 1388, 1635, 'true', 'The Borjigin (Ariq Bökid and Dayanid lines)', '孛儿只斤氏（阿里不哥系与达延汗系）')
# languages
LIT = ('Written administration in Literary Chinese', '以文言文书面行政')
for pid, lang, p, en, zh, s, e in [
        (KAM, 'lang.japanese', 'true', 'Language of the court and the warrior houses (Late Middle Japanese)', '朝廷与武家之语言（中世日语）', 1185, 1333),
        (KAM, 'lang.literary_chinese', 'false', 'Written administration (kanbun) beside Japanese', '与日语并用之书面行政（汉文）', 1185, 1333),
        (KEN, 'lang.japanese', 'true', 'Language of the court (Late Middle Japanese)', '朝廷语言（中世日语）', 1333, 1392),
        (KEN, 'lang.literary_chinese', 'false', 'Written administration (kanbun)', '书面行政（汉文）', 1333, 1392),
        (MURO, 'lang.japanese', 'true', 'Language of the court and the warrior houses', '朝廷与武家之语言', 1336, 1573),
        (MURO, 'lang.literary_chinese', 'false', 'Written administration and diplomacy (kanbun)', '书面行政与外交（汉文）', 1336, 1573),
        (MONG, 'lang.middle_mongol', 'true', 'Language of the court, written in the Uyghur script from 1204', '朝廷语言，1204年起以畏兀儿字书写', 1206, 1260),
        (MONG, 'lang.persian', 'false', 'Language of administration in the conquered west', '西部被征服地区之行政语言', 1220, 1260),
        (YUAN, 'lang.middle_mongol', 'true', 'Language of the court, written in the Uyghur and \'Phags-pa (1269) scripts', '朝廷语言，以畏兀儿字与八思巴字（1269年）书写', 1260, 1368),
        (YUAN, 'lang.literary_chinese', 'false', *LIT, 1260, 1368),
        (YUAN, 'lang.persian', 'false', 'Language of the Muslim officials and of the western trade', '色目官员与西方贸易之语言', 1260, 1368),
        (NY, 'lang.middle_mongol', 'true', 'Language of the court', '朝廷语言', 1368, 1454 if MERGE else 1388),
        (NY, 'lang.literary_chinese', 'false', 'Written administration of the court in exile', '流亡朝廷之书面行政', 1368, 1388),
        (MING, 'lang.literary_chinese', 'true', *LIT, M0, 1644),
        (MING, 'lang.chinese', 'false', 'Spoken court language (Mandarin of Nanjing and Beijing)', '朝廷口语（南京、北京官话）', M0, 1644),
        (OIR, 'lang.oirat', 'true', 'Spoken language of the Oirats; the Clear Script followed only in 1648', '卫拉特人之口语；托忒文迟至1648年始创', 1399, 1634),
        (MOGH, 'lang.chagatai_turkic', 'true', 'Turkic language of the Moghuls, who were Turkicised during the 15th century', '东察合台人之突厥语，15世纪突厥化', 1347, 1487),
        (MOGH, 'lang.persian', 'false', 'Written language of chancery and literature', '公文与文学之书面语', 1347, 1487),
        (PHAG, 'lang.classical_tibetan', 'true', 'Written and court language', '书面与朝廷语言', 1354, 1618),
        (KD, 'lang.old_uyghur', 'true', 'Language of the Buddhist Uyghurs of Hami', '哈密信佛畏兀儿人之语言', 1389, 1513),
        (KD, 'lang.middle_mongol', 'false', 'Language of the Chagatayid court and its Mongol followers', '察合台系宫廷及其蒙古部众之语言', 1389, 1513)]:
    att(pid, 'language', lang, 'official', s, e, p, en, zh, cert='probable' if pid in (KD, OIR) else '')
if MERGE:
    att(NY, 'language', 'lang.mongolian', 'official', 1454, 1635, 'false', 'Language of the court (Classical Mongolian in writing from the 16th century)', '朝廷语言（16世纪起书面为古典蒙古语）')
else:
    att(TAT, 'language', 'lang.middle_mongol', 'official', 1388, 1454, 'true', 'Language of the court', '朝廷语言')
    att(TAT, 'language', 'lang.mongolian', 'official', 1454, 1635, 'false', 'Language of the court (Classical Mongolian in writing from the 16th century)', '朝廷语言（16世纪起书面为古典蒙古语）')
# religion and ideology
RITES = ('The state rites of a Chinese-style court', '汉式朝廷之国家祭祀')
CONF = ('Examinations on the Confucian classics; Zhu Xi\'s commentaries the standard', '以儒家经典取士；以朱熹注疏为准')
for pid, rel, p, en, zh, s, e, cert in [
        (KAM, 'rel.shinbutsu_shugo', 'true', 'The court\'s combined kami and Buddhist cults; Kamakura Buddhism (Pure Land, Zen, Nichiren)', '朝廷之神佛习合祭祀；镰仓新佛教（净土、禅、日莲）', 1185, 1333, ''),
        (KEN, 'rel.shinbutsu_shugo', 'true', 'The court\'s combined kami and Buddhist cults', '朝廷之神佛习合祭祀', 1333, 1392, ''),
        (MURO, 'rel.shinbutsu_shugo', 'true', 'Combined kami and Buddhist cults; Zen temples of the Five Mountains under shogunal patronage', '神佛习合；幕府庇护之禅宗五山', 1336, 1573, ''),
        (MONG, 'rel.tengrism', 'true', 'Worship of Eternal Heaven; the khagans tolerated and patronised all religions', '崇拜长生天；诸汗宽容并护持各宗教', 1206, 1260, 'probable'),
        (YUAN, 'rel.vajrayana_buddhism', 'true', 'Tibetan Buddhism at court: Phagpa as Imperial Preceptor (1260/1270)', '宫廷崇奉藏传佛教：八思巴为帝师（1260/1270年）', 1260, 1368, ''),
        (YUAN, 'rel.tengrism', 'false', 'The Mongol rites of Heaven at court', '宫廷之蒙古祭天礼仪', 1260, 1368, 'probable'),
        (NY, 'rel.tengrism', 'true', 'The Mongol rites of Heaven', '蒙古祭天礼仪', 1368, 1576 if MERGE else 1388, 'probable'),
        (MING, 'rel.chinese_folk_religion', 'true', *RITES, M0, 1644, ''),
        (OIR, 'rel.tengrism', 'true', 'Shamanism and the cult of Heaven', '萨满信仰与祭天', 1399, 1616, 'probable'),
        (OIR, 'rel.vajrayana_buddhism', 'false', 'The Oirat princes accepted Gelug Buddhism (1615–1616)', '卫拉特诸台吉皈依格鲁派（1615—1616年）', 1616, 1634, 'probable'),
        (MOGH, 'rel.tengrism', 'false', 'The Mongol traditions before the khan\'s conversion', '汗皈依前之蒙古传统', 1347, 1353, 'probable'),
        (MOGH, 'rel.sunni_islam', 'true', 'Tughlugh Timur converted to Islam with many Moghuls (1353)', '秃忽鲁帖木儿率众多部众皈依伊斯兰教（1353年）', 1353, 1487, ''),
        (PHAG, 'rel.vajrayana_buddhism', 'true', 'The Phagmodru Kagyu at Densatil and Tsetang; later patronage of the Gelug', '丹萨替与泽当之帕竹噶举；后亦护持格鲁派', 1354, 1618, ''),
        (KD, 'rel.buddhism', 'true', 'Buddhism of the Uyghurs of Hami until the Islamic conquest (1513)', '哈密畏兀儿人之佛教，至伊斯兰征服（1513年）', 1389, 1513, '')]:
    att(pid, 'religion', rel, 'official', s, e, p, en, zh, cert=cert)
TUM = ('Tümen Zasagt Khan accepted Tibetan Buddhism (1576); Altan Khan of the Tümed met the Third Dalai Lama (1578); Ligdan Khan patronised the Sakya', '图们札萨克图汗皈依藏传佛教（1576年）；土默特俺答汗会见三世达赖（1578年）；林丹汗崇奉萨迦派')
if MERGE:
    att(NY, 'religion', 'rel.vajrayana_buddhism', 'official', 1576, 1635, 'false', *TUM, cert='probable')
else:
    att(TAT, 'religion', 'rel.tengrism', 'official', 1388, 1576, 'true', 'The Mongol rites of Heaven', '蒙古祭天礼仪', cert='probable')
    att(TAT, 'religion', 'rel.vajrayana_buddhism', 'official', 1576, 1635, 'false', *TUM, cert='probable')
att(YUAN, 'ideology', 'ideo.confucianism', 'official', 1315, 1368, 'true', 'Civil examinations on Zhu Xi\'s commentaries from 1315 (suspended 1335–1340)', '1315年起以朱熹注疏开科取士（1335—1340年停废）', cert='probable')
att(MING, 'ideology', 'ideo.confucianism', 'official', 1368, 1644, 'true', *CONF)
# government type (Appendix B)
DUAL_J = ('The emperor\'s court in Kyoto beside the shogun\'s warrior government, which held real power', '京都天皇朝廷与掌握实权之将军武家政权并存')
gov(KAM, 'gov.mon.dual', 1185, 1333, 'true', 'The emperor\'s court beside the warrior government at Kamakura, ruled by the shogun and from 1203 by the Hōjō regents', '天皇朝廷与镰仓武家政权并存，由将军、1203年起由北条执权掌政', src='enwiki;britannica')
gov(KEN, 'gov.mon.absolute', 1333, 1392, 'true', 'Direct imperial rule (Kenmu), then the emperor\'s court at Yoshino with its own generals', '天皇亲政（建武），后为吉野之天皇朝廷及其将领')
gov(MURO, 'gov.mon.dual', 1336, 1573, 'true', *DUAL_J, src='enwiki;britannica')
gov(MONG, 'gov.confed.tribal', 1206, 1260, 'true', 'Khaganate: the khagan elected by the kurultai of the Chinggisid princes, ruling through the decimal army and the imperial guard', '汗国：大汗由黄金家族宗王之忽里勒台推举，以千户制与怯薛统治')
gov(YUAN, 'gov.mon.absolute', 1260, 1328, 'true', 'Emperors ruling through the Central Secretariat and the branch secretariats (provinces)', '皇帝以中书省与行中书省统治')
gov(YUAN, 'gov.mon.dual', 1328, 1340, 'false', 'The chancellors El Temür and Bayan made and unmade emperors and ruled in their name', '丞相燕铁木儿、伯颜废立皇帝并以其名义执政')
gov(YUAN, 'gov.mon.absolute', 1340, 1368, 'false', 'Toghon Temür\'s personal rule with his chancellors', '妥懽帖睦尔与其丞相亲政')
gov(NY, 'gov.mon.absolute', 1368, 1388, 'true', 'The Yuan emperor and his court in exile, with the Central Secretariat', '流亡之元朝皇帝与朝廷，仍设中书省')
gov(NYL, 'gov.confed.tribal', 1388, 1635, 'true' if not MERGE else 'false', 'Khaganate: Chinggisid khans over the Mongol tümens, often raised by the Oirat and other chiefs', '汗国：黄金家族大汗统领蒙古诸万户，常为瓦剌等部首领所立')
if MA:
    gov(MING, 'gov.mon.absolute', 1356, 1644, 'true', 'Zhu Yuanzhang\'s government at Nanjing, then emperors ruling through the ministries and, after 1380, without a chancellor', '朱元璋之南京政府，后为皇帝以六部统治，1380年后不设丞相')
else:
    gov(MING, 'gov.mon.absolute', M0, 1644, 'true', 'Emperors ruling through the ministries and, after 1380, without a chancellor', '皇帝以六部统治，1380年后不设丞相')
gov(OIR, 'gov.confed.tribal', 1399, 1634, 'true', 'The four Oirat tribes under a leading taishi, with a common assembly (chuulgan)', '四卫拉特诸部由首领太师统率，有共同之会盟（丘尔干）')
gov(MOGH, 'gov.confed.tribal', 1347, 1487, 'true', 'Chagatayid khans over the Moghul tribes, with the Dughlat amirs holding the Tarim towns', '察合台系汗统领东察合台诸部，朵豁剌惕部异密据塔里木诸城')
gov(PHAG, 'gov.mon.absolute', 1354, 1435, 'true', 'The desi and gongma ruling through dzong fortresses and appointed governors', '第悉与贡玛以宗堡及委任之宗本统治')
gov(PHAG, 'gov.mon.feudal', 1435, 1618, 'false', 'The gongma over hereditary lords (the Rinpungpa and others) with their own jurisdiction', '贡玛统辖具独立治权之世袭领主（仁蚌巴等）')
gov(KD, 'gov.mon.absolute', 1389, 1513, 'true', 'A king (Ming title Zhongshun Wang) with Uyghur and Mongol officials', '国王（明封忠顺王）与畏兀儿、蒙古官员')
# capitals
cap(KAM, 'place.kamakura', 1185, 1333, primary='true', nen='Seat of the shogunate; the emperor\'s court stayed at Heian-kyō', nzh='幕府所在；天皇朝廷仍在平安京', src='enwiki;britannica')
cap(KAM, 'place.heian_kyo', 1185, 1333, role='secondary', nen='The imperial capital, with the Rokuhara deputies from 1221', nzh='皇都，1221年起设六波罗探题')
cap(KEN, 'place.heian_kyo', 1333, 1336, nen='Go-Daigo\'s capital during the Kenmu Restoration', nzh='建武新政时后醍醐天皇之都')
cap(KEN, 'place.yoshino', 1336, 1392, primary='true', nen='The Southern Court at Yoshino, also at Anō and other refuges', nzh='吉野南朝，亦曾驻贺名生等地')
cap(MURO, 'place.heian_kyo', 1336, 1573, primary='true', nen='The shogun\'s palace in the Muromachi quarter of Kyoto (from 1378)', nzh='京都室町之将军御所（1378年起）', src='enwiki;britannica')
cap(MONG, 'place.avarga', 1206, 1235, nen='The great camp (ordo) on the Kherlen; the court moved with the seasons', nzh='克鲁伦河畔之大斡耳朵；朝廷随季节迁移')
cap(MONG, 'place.karakorum', 1235, 1260, primary='true', src='enwiki;britannica')
cap(YUAN, 'place.shangdu', 1260, 1272, nen='Kaiping, renamed Shangdu (1263)', nzh='开平，1263年改称上都')
cap(YUAN, 'place.khanbaliq', 1272, 1368, primary='true', nen='Dadu (Khanbaliq), built 1267–1272', nzh='大都（汗八里），1267—1272年营建', src='enwiki;britannica')
cap(YUAN, 'place.shangdu', 1272, 1358, role='secondary', nen='The summer capital, burned by the Red Turbans (1358)', nzh='夏都，1358年为红巾军所焚')
cap(NY, 'place.shangdu', 1368, 1369); cap(NY, 'place.yingchang', 1369, 1370)
cap(NY, 'place.karakorum', 1371, 1388, primary='true', src='enwiki')
cap(NYL, 'place.itinerant', 1388, 1635, primary='true' if not MERGE else 'false', nen='The khagan\'s camps; from the 1550s the Chakhar pastures east of the Khingan, Ligdan Khan\'s Chagan Khota (1620s)', nzh='大汗营帐；1550年代起为兴安岭以东之察哈尔牧地，林丹汗筑察罕浩特（1620年代）')
cap(MING, 'place.nanjing', M0, 1421, nen='Yingtian (Nanjing)', nzh='应天府（南京）', src='enwiki;britannica')
cap(MING, 'place.beijing', 1421, 1644, primary='true', nen='Capital from 1421 (the Yongle Emperor\'s move)', nzh='1421年永乐帝迁都后之京师', src='enwiki;britannica')
cap(MING, 'place.nanjing', 1421, 1644, role='secondary', nen='The southern capital, with a full set of ministries', nzh='南京留都，设六部')
cap(OIR, 'place.itinerant', 1399, 1634, primary='true', nen='The Oirat chiefs\' camps in western Mongolia, the Altai and Dzungaria', nzh='卫拉特诸首领于蒙古西部、阿尔泰与准噶尔之营地')
cap(MOGH, 'place.almaliq', 1347, 1368, primary='true', nen='Tughlugh Timur\'s seat (his mausoleum is there)', nzh='秃忽鲁帖木儿驻地（其陵在此）')
cap(MOGH, 'place.itinerant', 1368, 1487, nen='The khans\' camps in the Ili, Issyk-Kul and Tian Shan pastures', nzh='诸汗于伊犁、伊塞克湖与天山牧地之营帐')
cap(MOGH, 'place.aksu', 1429, 1462, role='secondary', nen='Esen Buqa II\'s seat (Tarikh-i Rashidi)', nzh='也先不花二世之驻地（《拉失德史》）')
cap(PHAG, 'place.phagmodru', 1354, 1618, primary='true', nen='Nêdong, the Phagmodrupa seat', nzh='乃东，帕竹之治所', src='enwiki;britannica')
cap(KD, 'place.hami', 1389, 1513, primary='true')
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (the a4_coverage.py method); vassals and tributaries not counted (§7b)
CODES = {MONG: 'MNG;RUS;CHN;KAZ;IRN;TKM;UZB;AFG;KGZ;TJK;UKR', YUAN: 'CHN;RUS;MNG;PRK;KOR', MING: 'CHN;VNM', NY: 'MNG;CHN;RUS',
         OIR: 'MNG;CHN;RUS', MOGH: 'CHN;KGZ;KAZ;TJK'}
if not MERGE:
    CODES[TAT] = 'MNG;CHN;RUS'
for pid in ALL:
    if pid in CODES:
        d.set_polity(pid, present_day_codes=CODES[pid], source='cliopatria;naturalearth')
    else:
        d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
d.add_relation(KD, MING, 'vassal_of', start=1404, end=1513, certainty='probable', source='enwiki',
               note_en='Engke Temür accepted a Ming guard and the title Zhongshun Wang (1404–1406); the Ming did not govern or tax Hami. ' + NOM[0], note_zh=NOM[1])
d.add_relation(KD, NYL, 'vassal_of', start=1439, end=1454, certainty='probable', source='enwiki',
               note_en='Kara Del submitted to the khanate ruled by Esen of the Oirats (enwiki: vassal of the Northern Yuan until 1455). ' + NOM[0], note_zh=NOM[1])
d.add_relation(PHAG, MING, 'vassal_of', start=1373, end=1564, certainty='disputed', source='enwiki',
               note_en='The Phagmodrupa rulers received Ming titles (Chanhua Wang, 1406) and sent tribute missions; how far this was submission is disputed among historians. ' + NOM[0], note_zh='帕竹统治者受明朝封号（阐化王，1406年）并遣使朝贡；其性质史家有争议。' + NOM[1])
for frm, to, y, en, zh, src in [(NYL, QING, 1635, 'Ejei Khan surrendered to Hong Taiji of the Later Jin (1635)', '额哲降后金皇太极（1635年）', 'enwiki'),
                                (KD, TURPAN, 1513, 'Conquered by Mansur Khan of Turpan (1513)', '为吐鲁番满速儿汗所灭（1513年）', 'enwiki'),
                                (KEN, MURO, 1392, 'The Southern Court handed the regalia to the Northern Court (Meitoku compromise, 1392)', '南朝将神器交北朝（明德和约，1392年）', 'enwiki;britannica'),
]:
    d.add_relation(frm, to, 'merged_into', start=y, source=src, note_en=en, note_zh=zh)
d.add_relation(MURO, KEN, 'split_from', start=1336, source='enwiki;britannica', note_en='Ashikaga Takauji rebelled against the Kenmu government and set up the Northern Court (1336)', note_zh='足利尊氏叛建武政府，另立北朝（1336年）')
if not any((r['from_id'], r['to_id']) == (CHAG, MOGH) for r in d.t['relations']):
    d.add_relation(CHAG, MOGH, 'succeeded_by', source='enwiki', note_en='Tughlugh Timur was raised as khan in the eastern Chagatai lands (c. 1347)', note_zh='秃忽鲁帖木儿于东察合台地区被拥立为汗（约1347年）')
d.add_relation(PHAG, 'P00803', 'succeeded_by', start=1618, source='enwiki', note_en='The Tsangpa ruler conquered Ü (1618)', note_zh='藏巴汗征服前藏（1618年）')
for r in list(d.t['relations']):
    if (r['from_id'], r['to_id'], r['type']) == (KEN, MURO, 'succeeded_by'):
        d.delete_relation(KEN, MURO, 'succeeded_by', r['start'], reason='the two courts coexisted 1336–1392; recorded as split_from (1336) and merged_into (1392)', source='enwiki')
for r in d.t['relations']:
    if r['from_id'] in ALL and not r['note_en'] and r['type'] in ('succeeded_by', 'claims_succession_of', 'split_from'):
        key = (r['from_id'], r['to_id'])
        txt = {(HEIAN, KAM): ('Minamoto no Yoritomo won the Genpei War (1185)', '源赖朝赢得源平合战（1185年）'),
               (KAM, KEN): ('Go-Daigo returned to power after the fall of Kamakura (1333)', '镰仓陷落后后醍醐天皇复掌政权（1333年）'),
               (MURO, AZU): ('Oda Nobunaga drove Ashikaga Yoshiaki from Kyoto (1573)', '织田信长将足利义昭逐出京都（1573年）'),
               (MONG, YUAN): ('Kublai\'s election (1260) and victory in the Toluid civil war (1264)', '忽必烈即位（1260年）并赢得拖雷家族内战（1264年）'),
               (YUAN, NY): ('Toghon Temür fled to the steppe with his court (1368; R3)', '妥懽帖睦尔率朝廷北走草原（1368年；R3）'),
               (YUAN, MING): ('The Ming took Dadu (1368)', '明军攻入大都（1368年）'),
               (MING, SHUN): ('Li Zicheng took Beijing (1644)', '李自成攻陷北京（1644年）'),
               (MING, SMING): ('The Ming princes continued in the south (1644; R3)', '明室诸王于南方延续（1644年；R3）'),
               (MOGH, TURPAN): ('Ahmad Alaq took the eastern part on Yunus Khan\'s death (1487)', '羽奴思汗卒后阿黑麻据东部（1487年）'),
               (OIR, DZUN): ('Erdeni Batur, son of Khara Khula, founded the Dzungar Khanate (1634)', '哈喇忽剌之子巴图尔珲台吉建准噶尔汗国（1634年）'),
               (NY, TAT): ('Yesüder took the throne and dropped the name Great Yuan (1388)', '也速迭儿即位，废大元国号（1388年）')}.get(key)
        if txt:
            r['note_en'], r['note_zh'] = txt
            r['source'] = r['source'] or 'enwiki'
            d._touch('relations'); d._note('set_relation', r['from_id'], f"{r['from_id']} {r['type']} {r['to_id']}: note added", 'enwiki')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(ids, spec):
    assert len(ids) == len(spec), (ids, len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
POPE = ('Population estimate: no count survives', '人口估计：无户口留存')
JP = ('Japan\'s population after Farris: 5.5–6.3 million in 1150, about 6 million in 1280, 9.6–10.5 million in 1450 and 15–17 million in 1600', '日本人口据Farris：1150年550—630万，1280年约600万，1450年960—1050万，1600年1500—1700万')
rows(PH[KAM], [(320.5, 1192, *G, 6.0, 1200, 'published', 'farris2009', 'probable', f'{CL}: 1192–1325 snapshot (legacy 283). {JP[0]}.', f'Cliopatria（gis）：1192—1325年快照（旧值28.3万）。{JP[1]}。'),
               (320.5, 1250, *G, 6.0, 1250, 'published', 'farris2009;seshat', 'probable', f'{CL}: 1192–1325 snapshot. {JP[0]}; Seshat 5.7–6.2 million (1300).', f'Cliopatria（gis）：1192—1325年快照。{JP[1]}；Seshat作570—620万（1300年）。'),
               (320.5, 1300, *G, 6.2, 1300, 'published', 'seshat;farris2009', 'probable', f'{CL}: 1192–1325 snapshot. Seshat 5.7–6.2 million (1300), upper value.', f'Cliopatria（gis）：1192—1325年快照。Seshat作570—620万（1300年），取上限。')])
rows(PH[KEN], [(320.5, 1333, *G, 7.0, 1333, 'derived', 'farris2009', 'disputed', f'{CL}: Kenmu Restoration snapshot (1333–1343). Population interpolated between Farris\'s 1280 and 1450 figures.', f'Cliopatria（gis）：建武新政快照（1333—1343年）。人口按Farris之1280年与1450年数值插值。'),
               (40, 1365, 'estimate', 'enwiki', 'disputed', 1.3, 1365, 'estimate', 'enwiki', 'disputed', 'Area and population estimates for the Southern Court at its height: Yoshino and Kyushu under Prince Kaneyoshi (1361–1372); Cliopatria draws no separate polygon.', '面积与人口估计，取南朝鼎盛时：吉野及怀良亲王所据九州（1361—1372年）；Cliopatria无单独多边形。')])
rows(PH[MURO], [(280, 1340, 'derived', 'cliopatria', 'disputed', 7.5, 1370, 'derived', 'farris2009', 'disputed', f'Area: {CL} Japan (320.5) less the Southern Court\'s Yoshino and Kyushu. Population interpolated between Farris\'s 1280 and 1450 figures, less the Southern Court.', '面积：Cliopatria（gis）日本（32.05万）减南朝之吉野与九州。人口按Farris之1280年与1450年数值插值，减南朝人口。'),
                (320.5, 1400, *G, 10.05, 1450, 'published', 'farris2009', 'probable', f'{CL}: Ashikaga Shogunate 1344–1458 snapshot. Population: Farris 9.6–10.5 million (1450), midpoint.', f'Cliopatria（gis）：足利幕府1344—1458年快照。人口：Farris作960—1050万（1450年），取中值。'),
                (320.8, 1468, 'gis', 'cliopatria', 'disputed', 17.0, 1500, 'published', 'seshat', 'probable', f'{CL}: the realm ("Warring States Japan" 1468–1474 snapshot); Cliopatria draws the shogun\'s own domain after 1468 as about 1 thousand km², which would give Area D. Population: Seshat 17 million (1500).', 'Cliopatria（gis）：全国（“战国日本”1468—1474年快照）；Cliopatria将1468年后之将军直辖地绘为约1千平方公里，按之则面积为D。人口：Seshat作1700万（1500年）。')])
rows(PH[MONG], [(8584.6, 1222, 'gis', 'cliopatria', 'probable', 20, 1225, *E_, f'{CL}: 1220–1226 snapshot (legacy 24,000 for the whole polity). {POPE[0]}: the steppe, northern China and Transoxiana after the wars.', f'Cliopatria（gis）：1220—1226年快照（旧值全政权2400万）。{POPE[1]}：战后之草原、华北与河中。'),
                (23974.4, 1255, *G, 60, 1255, *E_, f'{CL}: 1250–1259 snapshot (vassal kingdoms such as Goryeo, Georgia and the Rus\' principalities are drawn inside but not counted under §7b; the grade is S either way). {POPE[0]}: northern China, Iran, Central Asia and the steppe (legacy 120 M includes Song China, conquered only by the Yuan).', 'Cliopatria（gis）：1250—1259年快照（高丽、格鲁吉亚、罗斯诸公国等藩属虽绘于其内，依§7b不计；无论如何均为S）。人口估计：华北、伊朗、中亚与草原（旧值1.2亿含南宋，南宋为元所灭）。')])
YA = lambda yr, ses: (f'Area: median of {CL} (14,250, the 1294–1351 snapshot, which reaches far into Siberia) and Seshat ({ses}) under §7b D10; S either way.', f'面积：依§7b D10取Cliopatria（1425万，1294—1351年快照，北及西伯利亚）与Seshat（{ses}）之中值；无论如何均为S。')
rows(PH[YUAN], [(12625, 1294, 'derived', 'cliopatria;seshat', 'probable', 77.0, 1290, 'estimate', 'enwiki;seshat', 'probable', YA(1294, '11,000 for 1310')[0] + ' Population: enwiki 77 million (1290); Seshat 60.5–85 million (1300).', YA(1294, '1310年1100万')[1] + '人口：英文维基作7700万（1290年）；Seshat作6050—8500万（1300年）。'),
                (12625, 1310, 'derived', 'cliopatria;seshat', 'probable', 72.7, 1300, 'derived', 'seshat', 'probable', YA(1310, '11,000 for 1310')[0] + ' Population: midpoint of Seshat\'s 60.5–85 million (1300).', YA(1310, '1310年1100万')[1] + '人口：取Seshat 6050—8500万（1300年）之中值。'),
                (12375, 1330, 'derived', 'cliopatria;seshat', 'probable', 83.9, 1330, 'estimate', 'enwiki', 'probable', YA(1330, '10,500 for 1330')[0] + ' Population: enwiki 83.9 million (1330).', YA(1330, '1330年1050万')[1] + '人口：英文维基作8387万（1330年）。'),
                (12250, 1340, 'derived', 'cliopatria;seshat', 'probable', 87.1, 1350, 'estimate', 'enwiki', 'disputed', YA(1340, '10,250 for 1340')[0] + ' Population: enwiki 87.1 million (1350), before the Red Turban wars.', YA(1340, '1340年1025万')[1] + '人口：英文维基作8715万（1350年），红巾军战乱以前。')])
MING_M = ([(900, 1367, 'estimate', 'enwiki', 'disputed', 25, 1367, 'estimate', 'enwiki', 'disputed', 'Area and population estimates for Zhu Yuanzhang\'s realm before 1368 (the Yangtze provinces from Hubei and Hunan to Zhejiang); no Cliopatria polygon.', '面积与人口估计，取1368年以前朱元璋之疆域（自湖广至浙江之长江诸省）；Cliopatria无多边形。')] if MA else []) + [
    (4940.7, 1390, *G, 60.55, 1393, 'census', 'enwiki;seshat', 'probable', f'{CL}: 1385–1401 snapshot (Seshat 3.9 M km² for 1400; A either way). Population: the 1393 register, 60,545,812 (Ho Ping-ti revises to 65 million).', 'Cliopatria（gis）：1385—1401年快照（Seshat作1400年390万平方公里；无论如何均为A）。人口：1393年户口60,545,812（何炳棣修订为6500万）。'),
    (6272.6, 1425, *G, 66.6, 1403, 'census', 'seshat', 'probable', f'{CL}: 1422–1428 snapshot, including the province of Jiaozhi (Vietnam, 1407–1427); the Nurgan guards of the Jurchens, also drawn, are tributaries and would not count (§7b), A either way. Population: Seshat 60.5–66.6 million (1400), upper value.', 'Cliopatria（gis）：1422—1428年快照，含交趾布政司（越南，1407—1427年）；所绘奴儿干女真诸卫为羁縻，依§7b不计，无论如何均为A。人口：Seshat作6055—6660万（1400年），取上限。'),
    (4960.4, 1455, *G, 110, 1500, 'estimate', 'enwiki', 'disputed', f'{CL}: 1450–1467 snapshot. Population: modern estimate 110 million (1500; enwiki "Population history of China"); the registers counted about 60 million (Seshat 50.9 million for 1500).', 'Cliopatria（gis）：1450—1467年快照。人口：现代估计1.1亿（1500年；英文维基“中国人口史”）；户籍仅约6000万（Seshat作1500年5091万）。'),
    (3735.5, 1550, *G, 145, 1550, 'estimate', 'enwiki', 'disputed', f'{CL}: 1547–1551 snapshot. Population: modern estimate 145 million (1550; enwiki "Population history of China").', 'Cliopatria（gis）：1547—1551年快照。人口：现代估计1.45亿（1550年；英文维基“中国人口史”）。'),
    (3846.2, 1610, *G, 130, 1600, 'derived', 'enwiki;seshat', 'disputed', f'{CL}: 1600–1618 snapshot. Population: median of Fairbank\'s 160 million (enwiki) and Seshat\'s 90–110 million (midpoint 100) for 1600 under §7b D10; S either way.', 'Cliopatria（gis）：1600—1618年快照。人口：依§7b D10取费正清1.6亿（英文维基）与Seshat 9000万—1.1亿（中值1亿）之中值（1600年）；无论如何均为S。')]
rows(PH[MING], MING_M)
NY_M = [(3829, 1375, 'derived', 'cliopatria', 'disputed', 3.5, 1375, *E_, f'Area: {CL} Northern Yuan 1375–1401 snapshot (3,439; enwiki 5,000 for 1368) plus Basalawarmi\'s Yunnan (about 390, to 1381). {POPE[0]}: the Mongols of the steppe and Yunnan.', '面积：Cliopatria（gis）北元1375—1401年快照（343.9万；英文维基作1368年500万）加把匝剌瓦尔密之云南（约39万，至1381年）。人口估计：草原蒙古与云南。'),
        (3439.1, 1390, *G, 1.5, 1400, *E_, f'{CL}: Northern Yuan 1375–1401 snapshot (the Oirat lands are drawn separately). {POPE[0]} (legacy 1.2 M for the Tatars).', 'Cliopatria（gis）：北元1375—1401年快照（瓦剌另绘）。人口估计（鞑靼旧值120万）。'),
        (3460.0, 1470, *G, 1.2, 1470, *E_, f'{CL}: "Mongol Khanate" 1468–1474 snapshot. {POPE[0]}.', 'Cliopatria（gis）：“蒙古汗国”1468—1474年快照。人口估计。'),
        (5082.5, 1525, *G, 1.5, 1525, *E_, f'{CL}: "Mongol Khanate" 1521–1546 snapshot (Seshat: 2.5–3 M km² for the Late Mongols; A either way). {POPE[0]}.', 'Cliopatria（gis）：“蒙古汗国”1521—1546年快照（Seshat作晚期蒙古250—300万平方公里；无论如何均为A）。人口估计。'),
        (498.6, 1560, *G, 0.5, 1560, *E_, f'{CL}: 1547–1581 snapshot: only the khagan\'s Chakhar; the Tümed, Ordos and Khalkha princes acted as polities of their own (G5 tests the Tümed) and are not counted (§7b). {POPE[0]}.', 'Cliopatria（gis）：1547—1581年快照：仅大汗之察哈尔；土默特、鄂尔多斯与喀尔喀诸部自为政权（G5检验土默特），依§7b不计。人口估计。'),
        (498.7, 1610, *G, 0.5, 1610, *E_, f'{CL}: 1582–1625 snapshot (the Chakhar). {POPE[0]}.', 'Cliopatria（gis）：1582—1625年快照（察哈尔）。人口估计。')]
rows(NYPH, NY_M)
rows(PH[OIR], [(1122.7, 1425, *G, 0.5, 1425, *E_, f'{CL}: "Four Oirats" 1422–1439 snapshot. {POPE[0]} (legacy 1 M for the whole polity).', 'Cliopatria（gis）：“四卫拉特”1422—1439年快照。人口估计（旧值全政权100万）。'),
               (3962.8, 1452, *G, 1.0, 1452, *E_, f'{CL}: "Four Oirats" 1450–1462 snapshot, Esen\'s realm over all Mongolia. {POPE[0]}.', 'Cliopatria（gis）：“四卫拉特”1450—1462年快照，即也先统辖全蒙古之疆域。人口估计。'),
               (1128.0, 1470, *G, 0.5, 1470, *E_, f'{CL}: "Four Oirats" 1468–1474 snapshot. {POPE[0]}.', 'Cliopatria（gis）：“四卫拉特”1468—1474年快照。人口估计。'),
               (365.7, 1625, *G, 0.4, 1625, *E_, f'{CL}: "Oirat Confederation" 1619–1635 snapshot (Dzungaria; the Torghut on the Volga not counted). {POPE[0]}.', 'Cliopatria（gis）：“卫拉特联盟”1619—1635年快照（准噶尔；伏尔加河之土尔扈特不计）。人口估计。')])
MG = ('Cliopatria draws Moghulistan as "Chagatai Khanate" after 1347', 'Cliopatria于1347年后将东察合台绘为“察合台汗国”')
rows(PH[MOGH], [(1664.7, 1355, *G, 1.0, 1355, *E_, f'{CL}: 1352–1362 snapshot ({MG[0]}). {POPE[0]} (legacy 1 M; Seshat 1.5–2.5 M for the whole Chagatai Khanate in 1300).', f'Cliopatria（gis）：1352—1362年快照（{MG[1]}）。人口估计（旧值100万；Seshat作1300年整个察合台汗国150—250万）。'),
                (1893.0, 1370, *G, 1.0, 1370, *E_, f'{CL}: 1363–1374 snapshot. {POPE[0]}.', 'Cliopatria（gis）：1363—1374年快照。人口估计。'),
                (1763.3, 1398, *G, 1.0, 1398, *E_, f'{CL}: 1395–1401 snapshot. {POPE[0]}.', 'Cliopatria（gis）：1395—1401年快照。人口估计。'),
                (1544.9, 1435, *G, 1.0, 1435, *E_, f'{CL}: 1422–1439 snapshot. {POPE[0]}.', 'Cliopatria（gis）：1422—1439年快照。人口估计。'),
                (1383.5, 1485, *G, 1.0, 1485, *E_, f'{CL}: "Moghulistan" 1482–1491 snapshot. {POPE[0]}.', 'Cliopatria（gis）："东察合台"1482—1491年快照。人口估计。')])
TB = ('Cliopatria\'s "Tibet" (1,546) covers the whole plateau, much of it outside Phagmodrupa rule', 'Cliopatria之“西藏”（154.6万）覆盖整个高原，大部不在帕竹治下')
rows(PH[PHAG], [(450, 1400, 'estimate', 'enwiki', 'disputed', 1.0, 1400, *E_, f'Area estimate: Ü and Tsang ({TB[0]}; legacy 200). {POPE[0]}.', f'面积估计：卫藏（{TB[1]}；旧值20万）。人口估计。'),
                (250, 1440, 'estimate', 'enwiki', 'disputed', 0.6, 1440, *E_, 'Area estimate: Ü and eastern Tsang after the Rinpungpa took the west. ' + POPE[0] + '.', '面积估计：仁蚌巴据后藏西部后之前藏与后藏东部。人口估计。'),
                (200, 1520, 'estimate', 'enwiki', 'disputed', 0.5, 1520, *E_, 'Area estimate: Ü. ' + POPE[0] + '.', '面积估计：前藏。人口估计。'),
                (150, 1570, 'estimate', 'enwiki', 'disputed', 0.4, 1570, *E_, 'Area estimate: parts of Ü. ' + POPE[0] + '.', '面积估计：前藏部分地区。人口估计。')])
KDN = ('Area and population estimates: the Hami oasis and its pastures (legacy values; no Cliopatria polygon)', '面积与人口估计：哈密绿洲及其牧地（沿用旧值；Cliopatria无多边形）')
rows(PH[KD], [(10, 1420, 'estimate', 'enwiki', 'disputed', 0.06, 1420, *E_, KDN[0] + '.', KDN[1] + '。'),
              (10, 1485, 'estimate', 'enwiki', 'disputed', 0.06, 1485, *E_, KDN[0] + '.', KDN[1] + '。'),
              (10, 1500, 'estimate', 'enwiki', 'disputed', 0.06, 1500, *E_, KDN[0] + '.', KDN[1] + '。')])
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
        if not any(p['polity_id'] == pid for p in d.t['polities']) or not alive(pid, s, e):
            continue
        ok_.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok_):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok_)
# existing events: marks for the new spans and phases
d.link_event('E00406', KAM, 'party', 'start', source='enwiki')            # Genpei War -> Kamakura from 1185
d.link_event('E00556', MONG, 'party', 'start', source='enwiki')           # Kurultai of 1206
d.link_event('E00552', MONG, 'party', 'phase', source='enwiki')           # conquest of Western Xia (1226–1227) -> phase 1227
# Japan
ev('Jōkyū War', '承久之乱', 'evt.war', 1221, 1221, [(KAM, 'party', 'phase')], 'The retired emperor Go-Toba rose against the Hōjō and was defeated within a month; the shogunate confiscated the estates of his supporters and set up the Rokuhara deputies in Kyoto.', '后鸟羽上皇起兵讨伐北条氏，一月而败；幕府没收其党羽庄园，于京都设六波罗探题。', src='enwiki;britannica')
ev('Goseibai Shikimoku', '御成败式目', 'evt.constitution', 1232, 1232, [(KAM, 'party')], 'Hōjō Yasutoki\'s code of 51 articles for the warrior class, the first written law of the shogunate.', '北条泰时为武家所定之五十一条法典，为幕府首部成文法。', src='enwiki;britannica')
ev('Mongol invasions of Japan', '元日战争', 'evt.invasion', 1274, 1281, [(KAM, 'party', 'phase'), (YUAN, 'party')], 'Yuan fleets with Goryeo troops landed in northern Kyushu in 1274 and 1281 and were driven off, with heavy losses in storms.', '元朝联合高丽军于1274年、1281年两次登陆北九州，均被击退，并遭风暴重创。', src='enwiki;britannica')
ev('Shimotsuki incident', '霜月骚动', 'evt.coup', 1285, 1285, [(KAM, 'party')], 'Taira no Yoritsuna destroyed Adachi Yasumori and his supporters, leaving the Hōjō main line (tokusō) and its retainers in control.', '平赖纲灭安达泰盛一党，北条得宗及其家臣专权。')
ev('Genkō War', '元弘之乱', 'evt.civil_war', 1331, 1333, [(KAM, 'party', 'end'), (KEN, 'party', 'start')], 'Go-Daigo\'s rising against the Kamakura shogunate; Ashikaga Takauji took Kyoto and Nitta Yoshisada took Kamakura, where the Hōjō killed themselves (1333).', '后醍醐天皇起兵讨伐镰仓幕府；足利尊氏攻取京都，新田义贞攻陷镰仓，北条一族自尽（1333年）。', src='enwiki;britannica')
ev('Battle of Minatogawa', '凑川之战', 'evt.battle', 1336, 1336, [(KEN, 'party', 'phase'), (MURO, 'party', 'start')], 'Ashikaga Takauji defeated Kusunoki Masashige and Nitta Yoshisada and took Kyoto; Go-Daigo fled to Yoshino.', '足利尊氏击败楠木正成与新田义贞，攻入京都；后醍醐天皇出奔吉野。')
ev('Kannō disturbance', '观应扰乱', 'evt.civil_war', 1350, 1352, [(MURO, 'party'), (KEN, 'party')], 'War between Ashikaga Takauji and his brother Tadayoshi, in which both sides allied themselves at times with the Southern Court.', '足利尊氏与其弟直义之争，双方皆曾一度与南朝联合。')
ev('Meitoku compromise', '明德和约', 'evt.treaty', 1392, 1392, [(KEN, 'party', 'end'), (MURO, 'party', 'phase')], 'Go-Kameyama handed the imperial regalia to Go-Komatsu, ending the division of the courts.', '后龟山天皇将神器交后小松天皇，南北朝合一。', src='enwiki;britannica')
ev('Ōei invasion', '应永外寇', 'evt.invasion', 1419, 1419, [(MURO, 'affected'), (JOSEON, 'party')], 'A Joseon fleet attacked Tsushima, a base of the wokou pirates, and withdrew after a truce.', '朝鲜水军进攻倭寇据点对马岛，议和后撤回。')
ev('Kakitsu incident', '嘉吉之乱', 'evt.assassination', 1441, 1441, [(MURO, 'party')], 'The shogun Ashikaga Yoshinori was murdered by Akamatsu Mitsusuke at a banquet.', '将军足利义教于宴会中为赤松满祐所杀。')
ev('Ōnin War', '应仁之乱', 'evt.civil_war', 1467, 1477, [(MURO, 'party', 'phase')], 'War between the Hosokawa and Yamana over the shogunal succession, which destroyed much of Kyoto and began the age of warring provinces.', '细川氏与山名氏争夺将军继承权，京都大半毁于战火，揭开战国时代序幕。', src='enwiki;britannica')
ev('Meiō coup', '明应政变', 'evt.coup', 1493, 1493, [(MURO, 'party')], 'The kanrei Hosokawa Masamoto deposed the shogun Yoshitane and installed Yoshizumi.', '管领细川政元废将军足利义稙，立足利义澄。')
ev('Oda Nobunaga\'s march on Kyoto', '织田信长上洛', 'evt.invasion', 1568, 1568, [(MURO, 'party')], 'Oda Nobunaga took Kyoto and installed Ashikaga Yoshiaki as shogun.', '织田信长攻入京都，拥立足利义昭为将军。')
ev('Expulsion of Ashikaga Yoshiaki', '足利义昭被逐', 'evt.coup', 1573, 1573, [(MURO, 'party', 'end'), (AZU, 'party', 'start')], 'Nobunaga drove the shogun Yoshiaki out of Kyoto after his revolt, ending the shogunate\'s government.', '义昭举兵反抗后为信长逐出京都，室町幕府统治终结。', src='enwiki;britannica')
# Mongol Empire and Yuan
ev('Mongol conquest of the Khwarazmian Empire', '蒙古灭花剌子模', 'evt.invasion', 1219, 1221, [(MONG, 'party')], 'Chinggis Khan destroyed the Khwarazmian Empire after the Otrar massacre of his envoys and merchants; Bukhara, Samarkand, Urgench and the cities of Khorasan were sacked.', '讹答剌商队与使者被杀后成吉思汗灭花剌子模；不花剌、撒马尔罕、玉龙杰赤及呼罗珊诸城被毁。', src='enwiki;britannica')
ev('Mongol invasion of Europe', '蒙古西征（拔都西征）', 'evt.invasion', 1236, 1242, [(MONG, 'party')], 'Batu and Subutai conquered the Volga Bulgars, the Kipchaks and the Rus\' principalities and defeated the Poles and Hungarians (1241), withdrawing after Ögedei\'s death.', '拔都与速不台征服伏尔加保加尔、钦察与罗斯诸公国，败波兰、匈牙利（1241年），窝阔台卒后撤回。', src='enwiki;britannica')
ev('Siege of Baghdad', '巴格达之围', 'evt.siege', 1258, 1258, [(MONG, 'party')], 'Hülegü took and sacked Baghdad and killed the last Abbasid caliph.', '旭烈兀攻陷并洗劫巴格达，杀末代阿拔斯哈里发。', src='enwiki;britannica')
ev('Toluid Civil War', '阿里不哥之乱', 'evt.succession', 1260, 1264, [(MONG, 'party', 'end'), (YUAN, 'party', 'start')], 'Kublai and Ariq Böke were both elected khagan after Möngke\'s death; Ariq Böke surrendered in 1264.', '蒙哥卒后忽必烈与阿里不哥皆被推举为大汗；阿里不哥于1264年投降。', src='enwiki;britannica')
ev('Proclamation of the Great Yuan', '建国号大元', 'evt.reform', 1271, 1271, [(YUAN, 'party')], 'Kublai adopted the Chinese dynastic name Great Yuan, taken from the Book of Changes.', '忽必烈取《易经》之义，建国号大元。', src='enwiki;britannica')
ev('Kaidu–Kublai war', '海都之乱', 'evt.war', 1268, 1301, [(YUAN, 'party')], 'Kaidu of the house of Ögedei fought the Yuan for Central Asia and Mongolia until his death (1301).', '窝阔台系海都与元朝争夺中亚与蒙古，至其卒（1301年）。')
ev('Nanpo incident', '南坡之变', 'evt.assassination', 1323, 1323, [(YUAN, 'party')], 'The emperor Shidebala and his chancellor Baiju were murdered by the censor-in-chief Tegshi.', '御史大夫铁失弑英宗硕德八剌及丞相拜住。')
ev('War of the Two Capitals', '两都之战', 'evt.succession', 1328, 1328, [(YUAN, 'party', 'phase')], 'El Temür\'s faction at Dadu defeated the court at Shangdu and put Tugh Temür on the throne.', '燕铁木儿一派据大都击败上都朝廷，拥立图帖睦尔。')
ev('Toqto\'a\'s coup against Bayan', '脱脱逐伯颜', 'evt.coup', 1340, 1340, [(YUAN, 'party', 'phase')], 'Toqto\'a removed his uncle, the chancellor Bayan, and Toghon Temür began to rule in person.', '脱脱逐其伯父丞相伯颜，妥懽帖睦尔始亲政。')
ev('Red Turban Rebellion', '红巾军起义', 'evt.revolt', 1351, 1368, [(YUAN, 'party'), (MING, 'party', 'start')], 'Millenarian risings in the Huai and Yangtze valleys, from which the regional states of the 1360s and the Ming arose.', '淮河、长江流域之弥勒教起义，1360年代诸割据政权与明朝由此而起。', src='enwiki;britannica')
ev('Battle of Lake Poyang', '鄱阳湖之战', 'evt.battle', 1363, 1363, [(MING, 'party')], 'Zhu Yuanzhang destroyed the fleet of Chen Youliang\'s Han, the decisive battle of the Yuan–Ming transition.', '朱元璋歼灭陈友谅之汉军水师，为元明之际之决定性战役。', src='enwiki;britannica')
ev('Ming capture of Dadu', '明军攻占大都', 'evt.invasion', 1368, 1368, [(YUAN, 'party', 'end'), (MING, 'party', 'phase'), (NY, 'party', 'start')], 'Xu Da\'s army took Dadu after Toghon Temür had fled north to Shangdu.', '妥懽帖睦尔北走上都后，徐达攻入大都。', src='enwiki;britannica')
# Ming
ev('Hu Weiyong case', '胡惟庸案', 'evt.reform', 1380, 1380, [(MING, 'party')], 'The chancellor Hu Weiyong was executed for treason; the Hongwu Emperor abolished the Central Secretariat and the chancellorship.', '丞相胡惟庸以谋反被诛；洪武帝废中书省与丞相。')
ev('Jingnan campaign', '靖难之役', 'evt.civil_war', 1399, 1402, [(MING, 'party', 'phase')], 'Zhu Di, Prince of Yan, rebelled against his nephew the Jianwen Emperor and took Nanjing.', '燕王朱棣起兵反侄建文帝，攻取南京。', src='enwiki;britannica')
ev('Ming conquest of Đại Ngu', '明灭胡朝', 'evt.invasion', 1406, 1407, [(MING, 'party')], 'Ming armies overthrew the Hồ dynasty and annexed Vietnam as the province of Jiaozhi, lost to Lê Lợi in 1427.', '明军推翻胡朝，以越南为交趾布政司，1427年为黎利所复。', src='enwiki;britannica')
ev('Move of the capital to Beijing', '永乐迁都', 'evt.reform', 1421, 1421, [(MING, 'party')], 'The Yongle Emperor made Beijing, with the new Forbidden City, the capital; Nanjing became the auxiliary capital.', '永乐帝以新建紫禁城之北京为京师，南京为留都。', src='enwiki;britannica')
ev('Tumu Crisis', '土木之变', 'evt.battle', 1449, 1449, [(MING, 'party', 'phase'), (OIR, 'party'), (NYL, 'party')], 'Esen\'s Oirats destroyed the Ming army and captured the Zhengtong Emperor; Yu Qian defended Beijing.', '也先所率瓦剌歼灭明军，俘正统帝；于谦保卫北京。', src='enwiki;britannica')
ev('Great Rites Controversy', '大礼议', 'evt.succession', 1521, 1524, [(MING, 'party', 'phase')], 'Dispute over the rites due to the Jiajing Emperor\'s father, which ended with the purge of the grand secretary Yang Tinghe\'s party.', '围绕嘉靖帝生父礼仪之争，以杨廷和一派被逐告终。')
ev('Gengxu incident', '庚戌之变', 'evt.invasion', 1550, 1550, [(MING, 'party')], 'Altan Khan of the Tümed raided up to the walls of Beijing.', '土默特俺答汗兵临北京城下。')
ev('Imjin War', '壬辰战争', 'evt.war', 1592, 1598, [(MING, 'party'), (JOSEON, 'party')], 'Ming armies fought in Korea against the Japanese invasions of Toyotomi Hideyoshi.', '明军援朝，抗击丰臣秀吉之侵略。', src='enwiki;britannica')
ev('Battle of Sarhu', '萨尔浒之战', 'evt.battle', 1619, 1619, [(MING, 'party'), (QING, 'party')], 'Nurhaci\'s Later Jin defeated four Ming armies.', '努尔哈赤之后金击败明军四路。', src='enwiki;britannica')
ev('Fall of Beijing', '甲申之变', 'evt.invasion', 1644, 1644, [(MING, 'party', 'end'), (SHUN, 'party')], 'Li Zicheng\'s army took Beijing and the Chongzhen Emperor hanged himself.', '李自成攻陷北京，崇祯帝自缢。', src='enwiki;britannica')
# Mongols after 1368
ev('Battle of Lingbei', '岭北之战', 'evt.battle', 1372, 1372, [(NY, 'party'), (MING, 'party')], 'Köke Temür defeated Xu Da\'s Ming army in the Khangai, halting the Ming advance into Mongolia.', '扩廓帖木儿于杭爱山击败徐达所率明军，阻明军深入蒙古。')
ev('Battle of Buir Lake', '捕鱼儿海之战', 'evt.battle', 1388, 1388, [(NY, 'party', 'phase' if MERGE else 'end'), (MING, 'party')] + ([] if MERGE else [(TAT, 'party', 'start')]), 'Lan Yu\'s army routed Tögüs Temür, who fled and was killed by Yesüder.', '蓝玉大破脱古思帖木儿，脱古思帖木儿出逃，为也速迭儿所杀。', src='enwiki;britannica')
ev('Oirat break with Elbeg Khan', '瓦剌杀额勒伯克汗', 'evt.revolt', 1399, 1399, [(OIR, 'party', 'start'), (NYL, 'party')], 'The Oirat leaders killed Elbeg Khan and ruled the western Mongols on their own.', '瓦剌首领杀额勒伯克汗，自领西蒙古。')
ev('Esen\'s usurpation of the khanate', '也先称汗', 'evt.succession', 1453, 1454, [(NYL, 'party', 'phase'), (OIR, 'party', 'phase')], 'Esen killed Taisun Khan\'s heirs and proclaimed himself khagan; his own chiefs killed him in 1454.', '也先杀脱脱不花诸子，自立为大汗；1454年为其部下所杀。')
ev('Battle of Dalan Terigün', '达兰特哩衮之战', 'evt.battle', 1510, 1510, [(NYL, 'party')], 'Dayan Khan defeated the right-wing tümens and reunited the eastern Mongols.', '达延汗击败右翼诸万户，重新统一东蒙古。')
ev('Expulsion of the Oirats from Karakorum', '瓦剌失哈拉和林', 'evt.war', 1552, 1552, [(OIR, 'party', 'phase')], 'Altan Khan of the Tümed drove the Oirats from Karakorum, and they withdrew to the Altai and Dzungaria.', '土默特俺答汗将瓦剌逐出哈拉和林，瓦剌退往阿尔泰与准噶尔。')
ev('Conversion of Tümen Zasagt Khan', '图们汗皈依藏传佛教', 'evt.conversion', 1576, 1576, [(NYL, 'party')], 'The khagan accepted Tibetan Buddhism (Karma Kagyu); Altan Khan met the Third Dalai Lama in 1578.', '大汗皈依藏传佛教（噶玛噶举）；1578年俺答汗会见三世达赖。')
ev('Oirat conversion to Buddhism', '卫拉特皈依格鲁派', 'evt.conversion', 1615, 1616, [(OIR, 'party')], 'The Oirat princes accepted Gelug Buddhism and sent sons to be ordained.', '卫拉特诸台吉皈依格鲁派，遣子出家。')
ev('Surrender of Ejei Khan', '额哲降后金', 'evt.invasion', 1634, 1635, [(NYL, 'party', 'end'), (QING, 'party')], 'After Ligdan Khan\'s death the Later Jin received the surrender of his son Ejei and the imperial seal.', '林丹汗卒后，后金受其子额哲及传国玺之降。', src='enwiki;britannica')
# Moghulistan, Kara Del, Phagmodrupa
ev('Elevation of Tughlugh Timur', '秃忽鲁帖木儿被拥立', 'evt.succession', 1347, 1347, [(MOGH, 'party', 'start')], 'The Dughlat amir Bulaji raised Tughlugh Timur as khan of the eastern Chagatai lands.', '朵豁剌惕部异密播鲁只拥立秃忽鲁帖木儿为东察合台地区之汗。')
ev('Conversion of Tughlugh Timur', '秃忽鲁帖木儿皈依伊斯兰教', 'evt.conversion', 1353, 1353, [(MOGH, 'party')], 'The khan accepted Islam, with many of the Moghul nobles and people.', '汗率众多贵族与部众皈依伊斯兰教。')
ev('Moghul conquest of Transoxiana', '东察合台征服河中', 'evt.invasion', 1360, 1361, [(MOGH, 'party')], 'Tughlugh Timur invaded Transoxiana and briefly reunited the Chagatai Khanate.', '秃忽鲁帖木儿入侵河中，一度重新统一察合台汗国。')
ev('Qamar-ud-din\'s usurpation', '哈马儿丁篡位', 'evt.coup', 1368, 1368, [(MOGH, 'party', 'phase')], 'The Dughlat amir Qamar-ud-din killed Ilyas Khoja and made himself khan.', '朵豁剌惕部异密哈马儿丁杀也里牙思火者，自立为汗。')
ev('Timur\'s campaigns in Moghulistan', '帖木儿征东察合台', 'evt.war', 1370, 1390, [(MOGH, 'party')], 'Timur invaded Moghulistan repeatedly; Qamar-ud-din disappeared during the last campaign (1390).', '帖木儿屡次入侵东察合台；哈马儿丁于最后一役中失踪（1390年）。')
ev('Establishment of the Hami Guard', '设哈密卫', 'evt.treaty', 1406, 1406, [(KD, 'party'), (MING, 'party')], 'The Ming made Hami a guard (wei) and invested its king as Zhongshun Wang; they did not govern or tax it.', '明朝于哈密设卫，封其王为忠顺王；不治其地、不征其税。')
ev('Turpan conquest of Hami', '吐鲁番攻占哈密', 'evt.invasion', 1473, 1473, [(KD, 'party')], 'Sultan Ali of Turpan took Hami; Qanšin and the Hami court withdrew to Kuyu in Ming territory.', '吐鲁番速檀阿力攻取哈密；罕慎与哈密朝廷退居明境苦峪。')
ev('Mansur Khan\'s conquest of Hami', '满速儿汗攻取哈密', 'evt.invasion', 1513, 1513, [(KD, 'party', 'end')], 'Mansur Khan of Turpan took Hami; King Beyazıt submitted and the region turned to Islam.', '吐鲁番满速儿汗攻取哈密；国王拜牙即归降，其地改宗伊斯兰教。')
ev('Fall of the Sakya regime', '萨迦政权倾覆', 'evt.revolt', 1354, 1354, [(PHAG, 'party', 'start')], 'Changchub Gyaltsen of Phagmodru defeated the Sakya and took over the government of Central Tibet.', '帕竹之绛曲坚赞击败萨迦，接掌卫藏政权。', src='enwiki;britannica')
ev('Founding of Ganden Monastery', '甘丹寺创建', 'evt.religious', 1409, 1409, [(PHAG, 'party')], 'Tsongkhapa, with Phagmodrupa patronage, founded Ganden and the Great Prayer Festival in Lhasa, the beginnings of the Gelug order.', '宗喀巴在帕竹护持下创建甘丹寺并于拉萨举行大祈愿法会，格鲁派由此肇始。', src='enwiki;britannica')
ev('Rinpungpa seizure of Samdrubtse', '仁蚌巴夺取桑珠孜', 'evt.revolt', 1435, 1435, [(PHAG, 'party', 'phase')], 'The Rinpungpa, ministers of the Phagmodrupa, took the fortress of Samdrubtse (Shigatse) and the rule of Tsang.', '帕竹之仁蚌巴大臣夺取桑珠孜宗（日喀则），据有后藏。')
ev('Tsangpa conquest of Ü', '藏巴汗征服前藏', 'evt.invasion', 1618, 1618, [(PHAG, 'party', 'end'), ('P00803', 'party')], 'The Tsangpa ruler Karma Phuntsok Namgyal conquered Ü, ending the Phagmodrupa\'s rule.', '藏巴汗彭措南杰征服前藏，帕竹统治告终。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(KAM, 'Kamakura Shogunate', 'Q736839', 'same', 'Snapshots 1188–1332', '快照为1188—1332年'),
      (KEN, 'Kenmu Restoration', 'Q826021', 'same', 'Snapshot 1333–1343 (the polygon of all Japan; the Southern Court is not drawn separately)', '快照为1333—1343年（全日本多边形；南朝未单独绘出）'),
      (MURO, 'Ashikaga Shogunate', 'Q1154406', 'same', 'Snapshots 1344–1571 (after 1468 only the shogun\'s own domain)', '快照为1344—1571年（1468年后仅将军直辖地）'),
      (MURO, 'Warring States Japan', 'Q204023', 'part', 'Snapshots 1468–1601, covering the Sengoku years of the shogunate and the Azuchi–Momoyama period', '快照为1468—1601年，涵盖幕府战国时期与安土桃山时代'),
      (MONG, 'Mongol Empire', 'Q12557', 'same', 'Snapshots 1206–1293 (drawn past the 1260 end, over the khanates)', '快照为1206—1293年（绘至1260年以后，涵盖诸汗国）'),
      (YUAN, 'Yuan Dynasty', 'Q7313', 'same', 'Snapshots 1294–1374 (drawn past 1368)', '快照为1294—1374年（绘至1368年以后）'),
      (MING, 'Ming Dynasty', 'Q9903', 'same', 'Snapshots 1375–1644', '快照为1375—1644年'),
      (MOGH, 'Chagatai Khanate', 'Q487829', 'part', 'Snapshots 1352–1462 of Cliopatria\'s Chagatai Khanate are Moghulistan', 'Cliopatria察合台汗国1352—1462年之快照即东察合台'),
      (MOGH, 'Moghulistan', 'Q1191125', 'part', 'Snapshots 1463–1518, covering Yunus Khan\'s khanate and its successors', '快照为1463—1518年，涵盖羽奴思汗之汗国及其后继'),
      (PHAG, 'Tibet', 'Q521263', 'part', 'Cliopatria\'s "Tibet" (1363–1952) covers the plateau under successive regimes', 'Cliopatria之“西藏”（1363—1952年）涵盖历代政权下之高原'),
      (OIR, 'Four Oirats', 'Q4332415', 'contains', 'Snapshots 1402–1474', '快照为1402—1474年'),
      (OIR, 'Oirat Confederation', 'Q4332415', 'part', 'Snapshots 1619–1676, covering the last Oirat years and the early Dzungar Khanate', '快照为1619—1676年，涵盖卫拉特末年与准噶尔初期')]
if MERGE:
    XW += [(NY, 'Northern Yuan', 'Q8959', 'contains', 'Snapshots 1375–1439', '快照为1375—1439年'),
           (NY, 'Mongol Khanate', 'Q19927420', 'contains', 'Snapshots 1468–1635', '快照为1468—1635年')]
else:
    XW += [(NY, 'Northern Yuan', 'Q8959', 'part', 'Snapshots 1375–1439, covering the Northern Yuan and the early Tatars', '快照为1375—1439年，涵盖北元与早期鞑靼'),
           (TAT, 'Northern Yuan', 'Q8959', 'part', 'Snapshots 1375–1439, covering the Northern Yuan and the early Tatars', '快照为1375—1439年，涵盖北元与早期鞑靼'),
           (TAT, 'Mongol Khanate', 'Q19927420', 'contains', 'Snapshots 1468–1635', '快照为1468—1635年')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #2 Tang (P00266-05),
#     #3 Northern Song (P00426-02), #4 Joseon (P00681-01), #5 Kamakura (this batch), #12 Rouran, #13 Mongol Empire (this batch);
#     S90a Military yardstick; Xuhui's S97 guidance: be sparing with A and S, and flag candidates for Stage 3C)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
STEPPE = G('C', 'Pastoral economy with tribute and border trade.', '游牧经济，辅以贡赐与边市。')
RAT, CAL = {}, {}
def flag(sid_key, en, zh):
    CAL[sid_key] = ('Calibration flag (Stage 3C): ' + en, '校准标记（第3C阶段）：' + zh)
ANC5 = dict(econ=G('C', 'Ordinary rice economy; coinage imported from Song China rather than issued.', '一般稻作经济；货币依赖宋钱输入。'),
            mil=G('B', 'Won the Jōkyū War (1221) against the court and dominated Japan\'s warrior houses.', '承久之乱（1221年）击败朝廷，统御全国武家。'),
            cult=G('B', 'Distinctive warrior and Zen-influenced culture (Kamakura sculpture, the Hōjōki); limited diffusion.', '武家与禅宗文化独具特色（镰仓雕塑、《方丈记》），外传有限。'),
            tech=G('C', 'Standard East Asian technology, much of it adopted from Song China.', '东亚通行技术，多取自宋朝。'),
            gov=G('B', 'The Goseibai Shikimoku (1232) codified warrior law, but power was shared with the court and jitō held wide local autonomy.', '《御成败式目》（1232年）成文，但与朝廷分权，地头自主较大。'),
            soc=G('C', 'Recurrent famines (Kangi famine, 1230–1231); a rigid estate-based society.', '饥荒频仍（宽喜饥荒，1230—1231年）；庄园制社会阶层固化。'))
ANC13 = dict(econ=G('A', 'The yam relay network and paiza passes protected trade across Eurasia.', '驿站网络与牌符保障横贯欧亚的贸易。'),
             mil=G('S', 'Conquests from Korea to Hungary and Baghdad (1258) reshaped the security of several civilisations.', '征服自高丽至匈牙利、巴格达（1258年），重塑多个文明安全格局。'),
             cult=G('B', 'It carried other civilisations\' cultures across Eurasia, but its own values and literature did not deeply shape its neighbours.', '传递欧亚各文明文化，但自身价值观与文学未深刻影响周边。'),
             tech=G('C', 'Adopted Chinese and Persian siege engineering.', '吸收汉地与波斯攻城技术。'),
             gov=G('B', 'The census, the yam and the Yassa, but succession by kurultai brought repeated crises.', '有户籍、驿站与札撒，但忽里勒台推举致继承危机迭起。'),
             soc=G('C', 'Mass destruction in conquered regions; ordinary welfare in the steppe core.', '被征服地区遭大规模破坏；草原本部民生一般。'))
RAT[KAM] = [dict(econ=G('C', 'Rice farming on estates; Song coins imported for trade.', '庄园稻作；输入宋钱以供交易。'), mil=G('B', 'Destroyed the Taira (1185) and conquered the northern Fujiwara (1189).', '灭平氏（1185年），平定奥州藤原氏（1189年）。'),
                 cult=G('B', 'Unkei\'s sculpture and the Shin Kokin Wakashū (1205).', '运庆之雕塑与《新古今和歌集》（1205年）。'), tech=STD,
                 gov=G('B', 'Shugo and jitō gave the first warrior government a national reach.', '守护、地头使首个武家政权达于全国。'), soc=G('C', 'Warfare and famine (Yōwa famine, 1181) at the start; estate society.', '初期战乱与饥荒（养和饥荒，1181年）；庄园社会。')),
            ANC5,
            dict(econ=G('C', 'Markets and coin use grew, but debt drove the debt-relief edict (1297).', '市场与货币使用扩大，然债务问题致永仁德政令（1297年）。'), mil=G('B', 'Repelled both Mongol invasions (1274, 1281), with help from storms.', '两度击退蒙古来袭（1274、1281年），亦得风暴之助。'),
                 cult=G('B', 'Zen temples of Kamakura and new Buddhist schools (Nichiren, Ippen).', '镰仓禅寺与新兴佛教宗派（日莲、一遍）。'), tech=STD,
                 gov=G('C', 'Rule by the Hōjō main line; vassals unrewarded after the invasions.', '北条得宗专制；御家人于外战后未获封赏。'), soc=ORD)]
flag((KAM, 2), 'Military B, possible A (both Mongol invasions repelled).', '军事B，或可为A（两度击退蒙古来袭）。')
RAT[KEN] = [dict(econ=ORD, mil=G('B', 'Overthrew the Kamakura shogunate (1333).', '推翻镰仓幕府（1333年）。'), cult=ORD, tech=STD,
                 gov=G('D', 'The restoration failed to reward the warriors and collapsed within three years.', '新政未能酬赏武士，三年即告瓦解。'), soc=ORD),
            dict(econ=C_LE('a court in the mountains of Yoshino.', '吉野山中之朝廷。'), mil=G('C', 'Held Yoshino and, under Prince Kaneyoshi, Kyushu (1361–1372).', '据吉野，怀良亲王时据九州（1361—1372年）。'),
                 cult=G('B', 'Kitabatake Chikafusa\'s Jinnō Shōtōki (1339).', '北畠亲房著《神皇正统记》（1339年）。'), tech=STD,
                 gov=G('C', 'A legitimist court in exile with its own generals.', '自有将领之正统流亡朝廷。'), soc=C_LE())]
RAT[MURO] = [dict(econ=ORD, mil=G('B', 'Won the long war against the Southern Court.', '赢得与南朝之长期战争。'), cult=G('B', 'Zen of the Five Mountains; Musō Soseki and Tenryū-ji.', '五山禅林；梦窗疏石与天龙寺。'), tech=STD,
                  gov=G('C', 'The Kannō disturbance (1350–1352) and strong provincial governors.', '观应扰乱（1350—1352年），守护势力强大。'), soc=ORD),
             dict(econ=G('B', 'Tally trade with Ming China (1401), guilds and growing markets.', '对明勘合贸易（1401年），座与市场兴盛。'), mil=G('C', 'Repelled the Ōei invasion (1419); Yoshinori\'s murder (1441).', '击退应永外寇（1419年）；义教遇刺（1441年）。'),
                  cult=G('B', 'Zeami\'s Noh and the Kinkaku-ji (1397) shaped Japanese culture for centuries.', '世阿弥之能乐与金阁寺（1397年）影响日本文化数百年。'), tech=STD,
                  gov=G('B', 'Yoshimitsu reunited the courts (1392) and held the provincial lords in check.', '义满促成南北朝合一（1392年）并节制诸守护。'), soc=ORD),
             dict(econ=G('B', 'Sakai, the Iwami silver mine (1526) and the Portuguese trade.', '堺港、石见银山（1526年）与葡萄牙贸易。'), mil=G('D', 'The shoguns lost control of the warring provincial lords.', '将军无力节制交战之诸大名。'),
                  cult=G('B', 'Ginkaku-ji, the tea ceremony and Sesshū\'s ink painting.', '银阁寺、茶道与雪舟水墨画。'), tech=G('B', 'Cupellation silver smelting (1533) and firearms made in Japan from 1543.', '灰吹法炼银（1533年），1543年起自造火枪。'),
                  gov=G('D', 'The shogunate governed little beyond Kyoto.', '幕府号令不出京畿。'), soc=G('D', 'Endemic war, famines and peasant leagues (ikki).', '战乱频仍、饥荒与一揆。'))]
flag((MURO, 1), 'Culture B, possible A (Zeami\'s Noh, Kinkaku-ji).', '文化B，或可为A（世阿弥之能乐、金阁寺）。')
RAT[MONG] = [dict(econ=G('C', 'Pastoral economy and tribute; protected caravans after the conquests.', '游牧经济与贡赋；征服后护卫商队。'), mil=G('A', 'Conquered northern China and destroyed the Khwarazmian Empire (1219–1221).', '征服华北，灭花剌子模（1219—1221年）。'),
                  cult=G('C', 'Adopted the Uyghur script for Mongolian.', '采用畏兀儿字书写蒙古语。'), tech=G('C', 'Took siege engineers from China and Central Asia.', '取汉地与中亚之攻城工匠。'),
                  gov=G('B', 'Decimal units, the imperial guard and written law replaced clan rule.', '千户制、怯薛与成文法取代氏族统治。'), soc=G('C', 'Ordinary steppe welfare; massacres in the conquered cities.', '草原民生一般；被征服城市遭屠戮。')),
             ANC13]
flag((MONG, 0), 'Military A, possible S (the conquests of 1206–1227).', '军事A，或可为S（1206—1227年之征服）。')
RAT[YUAN] = [dict(econ=G('A', 'Paper money, the Grand Canal to Dadu and Quanzhou\'s overseas trade.', '纸钞、贯通大都之运河与泉州海外贸易。'), mil=G('A', 'Conquered the Southern Song (1279), but failed against Japan, Đại Việt and Java.', '灭南宋（1279年），然征日本、大越、爪哇皆不利。'),
                  cult=G('B', 'The \'Phags-pa script (1269) and Yuan drama.', '八思巴字（1269年）与元杂剧。'), tech=G('B', 'Guo Shoujing\'s Shoushi calendar (1281) and observatories.', '郭守敬之授时历（1281年）与天文台。'),
                  gov=G('B', 'Branch secretariats (provinces) and the Central Secretariat; fiscal abuses under Ahmad and Sangha.', '中书省与行省制度；阿合马、桑哥理财之弊。'), soc=G('C', 'A hierarchy of four peoples; relief granaries.', '四等人制；设常平仓。')),
             dict(econ=G('B', 'Trade across Eurasia after the peace of 1304; paper money inflated.', '1304年议和后欧亚贸易畅通；纸钞贬值。'), mil=G('C', 'Defeated Kaidu\'s heirs (1301) but fought no major wars.', '击败海都余部（1301年），此后无大战。'),
                  cult=G('B', 'Zhao Mengfu\'s painting and calligraphy; Yuan drama.', '赵孟頫书画；元杂剧。'), tech=G('B', 'Wang Zhen\'s Nong Shu (1313) with wooden movable type.', '王祯《农书》（1313年）及木活字。'),
                  gov=G('C', 'Civil examinations restored (1315), but six emperors in 34 years.', '恢复科举（1315年），然三十四年六帝。'), soc=ORD),
             dict(econ=G('C', 'Paper money and finances under strain.', '纸钞与财政困窘。'), mil=G('C', 'The War of the Two Capitals (1328).', '两都之战（1328年）。'), cult=ORD, tech=STD,
                  gov=G('D', 'Chancellors made and unmade emperors; Bayan abolished the examinations (1335).', '丞相废立皇帝；伯颜废科举（1335年）。'), soc=G('D', 'Famines in the 1330s.', '1330年代饥荒。')),
             dict(econ=G('D', 'Yellow River floods (1344) and the collapse of paper money.', '黄河水患（1344年），纸钞崩溃。'), mil=G('D', 'Lost China to the Red Turban states and the Ming.', '为红巾诸政权与明朝夺去中原。'), cult=ORD, tech=STD,
                  gov=G('D', 'Factional strife and regional warlords.', '朋党相争，军阀割据。'), soc=G('D', 'Floods, famine and rebellion.', '水灾、饥荒与叛乱。'))]
flag((YUAN, 0), 'Economy and Military A (Kublai\'s reign).', '经济与军事A（忽必烈时期）。')
MING_R = ([dict(econ=G('C', 'Military farms and the Yangtze economy.', '军屯与长江流域经济。'), mil=G('B', 'Defeated Chen Youliang (1363) and Zhang Shicheng (1367) and took Dadu (1368).', '败陈友谅（1363年）、张士诚（1367年），取大都（1368年）。'),
                cult=ORD, tech=STD, gov=G('B', 'A civil government of Confucian advisers at Nanjing.', '南京之儒士文官政府。'), soc=ORD)] if MA else []) + [
    dict(econ=G('B', 'Recovery under the Yellow Registers and the fish-scale land registers.', '黄册与鱼鳞图册下之恢复。'), mil=G('A', 'Expelled the Mongols and won at Buir Lake (1388); took Yunnan (1382).', '逐蒙古，捕鱼儿海大捷（1388年）；平云南（1382年）。'),
         cult=G('B', 'Early Ming literature and painting.', '明初诗文与绘画。'), tech=STD,
         gov=G('B', 'The Ming Code and ministries, but purges of tens of thousands.', '《大明律》与六部，然株连数万人。'), soc=G('B', 'Land for the landless and tax relief after the wars.', '战后授田与减免赋税。')),
    dict(econ=G('B', 'The Grand Canal restored (1415) and tribute trade.', '重开大运河（1415年），朝贡贸易。'), mil=G('B', 'Five campaigns into Mongolia; Vietnam conquered (1407) and lost (1427).', '五征漠北；取交趾（1407年）而复失（1427年）。'),
         cult=G('A', 'The Yongle Encyclopedia (1408) and the Forbidden City (1420).', '《永乐大典》（1408年）与紫禁城（1420年）。'), tech=G('B', 'Zheng He\'s treasure ships sailed to East Africa (1405–1433).', '郑和宝船远航东非（1405—1433年）。'),
         gov=G('B', 'The Grand Secretariat and the rule of Hongxi and Xuande, after Yongle\'s purges and eunuch agencies.', '内阁形成，洪宣之治，然有永乐清洗与厂卫。'), soc=ORD),
    dict(econ=G('B', 'Commercial revival; silver came into use for taxes.', '商业复苏；赋税渐用白银。'), mil=G('C', 'Lost an emperor at Tumu (1449) but held Beijing.', '土木之变失帝（1449年），然守住北京。'),
         cult=G('B', 'Wang Yangming\'s teaching of innate knowledge.', '王阳明之良知学说。'), tech=G('C', 'The Great Wall rebuilt in brick.', '以砖石重修长城。'),
         gov=G('C', 'The Hongzhi revival between eunuch rule and Zhengde\'s favourites.', '宦官专权与正德宠幸之间之弘治中兴。'), soc=ORD),
    dict(econ=G('A', 'Silver from Japan and the Americas; Jiangnan textiles; ports opened (1567).', '日本与美洲白银流入；江南纺织；隆庆开关（1567年）。'), mil=G('C', 'Wokou raids and Altan Khan at Beijing (1550).', '倭寇侵扰，俺答兵临北京（1550年）。'),
         cult=G('B', 'The Wang Yangming school spread; vernacular novels.', '阳明学流布；白话小说。'), tech=STD,
         gov=G('C', 'An absent emperor and the grand secretary Yan Song.', '皇帝怠政，严嵩当国。'), soc=ORD),
    dict(econ=G('B', 'The single whip tax and the silver economy, then fiscal crisis.', '一条鞭法与白银经济，后陷财政危机。'), mil=G('C', 'Won in Korea (1592–1598) but lost to the Later Jin from Sarhu (1619).', '援朝告捷（1592—1598年），然自萨尔浒（1619年）后屡败于后金。'),
         cult=G('A', 'Journey to the West (1592), The Peony Pavilion (1598) and Xu Guangqi\'s translations.', '《西游记》（1592年）、《牡丹亭》（1598年）与徐光启译著。'), tech=G('B', 'Li Shizhen\'s Bencao Gangmu (1596) and the Tiangong Kaiwu (1637).', '李时珍《本草纲目》（1596年）与《天工开物》（1637年）。'),
         gov=G('D', 'Wanli\'s withdrawal, Wei Zhongxian and factional purges.', '万历怠政，魏忠贤专权，党争。'), soc=G('D', 'Famine, epidemics and the peasant rebellions.', '饥荒、瘟疫与农民起义。'))]
RAT[MING] = MING_R
if MA:
    flag((MING, 0), 'Military B, possible A (the conquest of the Yangtze rivals and Dadu, 1363–1368).', '军事B，或可为A（平定长江诸雄并取大都，1363—1368年）。')
flag((MING, len(MING_R) - 1), 'Technology B, possible A (Bencao Gangmu, Tiangong Kaiwu).', '技术B，或可为A（《本草纲目》《天工开物》）。')
NY_R = [dict(econ=STEPPE, mil=G('B', 'Defeated the Ming in the Khangai (1372).', '岭北大败明军（1372年）。'), cult=ORD, tech=STD, gov=G('C', 'The Yuan court and secretariat in exile.', '流亡之元廷与中书省。'), soc=C_LE()),
        dict(econ=STEPPE, mil=G('B', 'Esen\'s Mongols captured the Ming emperor at Tumu (1449).', '也先所率蒙古军于土木堡俘明英宗（1449年）。'), cult=C_LE(), tech=STD,
             gov=G('D', 'Khans raised and killed by the Oirat and eastern chiefs.', '大汗为瓦剌与东部首领所立所弑。'), soc=C_LE()),
        dict(econ=STEPPE, mil=G('C', 'Raids on the Ming frontier.', '侵扰明边。'), cult=C_LE(), tech=STD, gov=G('D', 'Short-lived khans and an interregnum (1466–1475).', '诸汗短祚，并有空位期（1466—1475年）。'), soc=C_LE()),
        dict(econ=STEPPE, mil=G('B', 'Dayan Khan reunited the eastern Mongols (Dalan Terigün, 1510).', '达延汗重新统一东蒙古（达兰特哩衮，1510年）。'), cult=C_LE(), tech=STD,
             gov=G('B', 'The six tümens under Dayan Khan\'s sons.', '六万户由达延汗诸子统领。'), soc=C_LE()),
        dict(econ=STEPPE, mil=G('C', 'The khagan\'s Chakhar moved east under Tümed pressure.', '大汗之察哈尔迫于土默特而东迁。'), cult=G('C', 'Tibetan Buddhism adopted at court (1576).', '宫廷接受藏传佛教（1576年）。'), tech=STD,
             gov=G('C', 'Tümen Khan\'s code, but the princes acted on their own.', '图们汗立法，然诸部各自为政。'), soc=C_LE()),
        dict(econ=STEPPE, mil=G('D', 'Defeated by the Later Jin and deserted by the Mongol princes.', '为后金所败，蒙古诸部离叛。'), cult=G('B', 'The Mongolian Kanjur translated under Ligdan (1628–1629).', '林丹汗时译成蒙文《甘珠尔》（1628—1629年）。'), tech=STD,
             gov=G('D', 'Ligdan\'s centralisation by force failed; Ejei surrendered (1635).', '林丹汗以武力集权失败；额哲投降（1635年）。'), soc=G('D', 'War, flight and smallpox in the last years.', '末年战乱、流徙与天花。'))]
for k, sid in enumerate(NYPH):
    RAT[sid] = NY_R[k]
RAT[OIR] = [dict(econ=STEPPE, mil=G('B', 'Killed khagans and dominated the eastern Mongols at times.', '弑大汗，时而称雄东蒙古。'), cult=C_LE(), tech=STD, gov=G('C', 'A confederation of four tribes under rival chiefs.', '诸首领相争之四部联盟。'), soc=C_LE()),
            dict(econ=G('C', 'Large tribute missions and horse markets with the Ming.', '大规模对明朝贡与马市。'), mil=G('A', 'Ruled Mongolia from Hami to the Jurchens and captured the Ming emperor at Tumu (1449).', '统辖自哈密至女真之蒙古，土木堡俘明英宗（1449年）。'), cult=C_LE(), tech=STD,
                 gov=G('C', 'Esen\'s khanship (1453) was rejected by his own chiefs.', '也先称汗（1453年）为部众所不容。'), soc=C_LE()),
            dict(econ=STEPPE, mil=G('C', 'Wars with the eastern Mongols and Moghulistan.', '与东蒙古及东察合台交战。'), cult=C_LE(), tech=STD, gov=G('D', 'Divided under changing leaders.', '首领更迭，四分五裂。'), soc=C_LE()),
            dict(econ=STEPPE, mil=G('C', 'Lost Karakorum (1552); Khara Khula recovered the western lands (1609–1627).', '失哈拉和林（1552年）；哈喇忽剌收复西部故地（1609—1627年）。'), cult=G('C', 'Conversion to Gelug Buddhism (1615–1616).', '皈依格鲁派（1615—1616年）。'), tech=STD,
                 gov=G('C', 'The four tribes with a common assembly under Choros leadership.', '四部于绰罗斯部统领下会盟。'), soc=C_LE())]
flag((OIR, 1), 'Military A (Esen\'s hegemony, Tumu).', '军事A（也先称雄，土木之变）。')
RAT[MOGH] = [dict(econ=STEPPE, mil=G('B', 'Conquered Transoxiana (1360–1361) but lost it (1363–1365).', '征服河中（1360—1361年）而复失（1363—1365年）。'), cult=G('C', 'The khan and many Moghuls turned to Islam (1353).', '汗与众多部众皈依伊斯兰教（1353年）。'), tech=STD,
                  gov=G('C', 'Khans raised by the Dughlat amirs.', '汗由朵豁剌惕部异密拥立。'), soc=C_LE()),
             dict(econ=STEPPE, mil=G('B', 'Resisted Timur\'s invasions for twenty years.', '抵御帖木儿入侵达二十年。'), cult=C_LE(), tech=STD, gov=G('D', 'A usurper khan who purged the Chagatai house.', '篡位之汗，屠戮察合台家族。'), soc=C_LE()),
             dict(econ=STEPPE, mil=G('C', 'Timurid raids and wars over Kashgar.', '帖木儿系侵扰，争夺喀什噶尔。'), cult=C_LE(), tech=STD, gov=G('C', 'Khans dependent on the Dughlat amirs.', '诸汗倚重朵豁剌惕部异密。'), soc=C_LE()),
             dict(econ=STEPPE, mil=G('C', 'Raids on the Timurids; Oirat attacks.', '侵扰帖木儿帝国；遭瓦剌进攻。'), cult=C_LE(), tech=STD, gov=G('C', 'Rival khans backed by the Timurids.', '帖木儿系所扶之敌对诸汗。'), soc=C_LE()),
             dict(econ=STEPPE, mil=G('C', 'Wars with the Uzbeks; took Tashkent (1484).', '与乌兹别克交战；取塔什干（1484年）。'), cult=C_LE(), tech=STD, gov=G('C', 'Divided (1462–1472), then reunited by Yunus Khan.', '分裂（1462—1472年），后由羽奴思汗统一。'), soc=C_LE())]
RAT[PHAG] = [dict(econ=G('C', 'Farming and herding; Changchub Gyaltsen\'s land measures.', '农牧经济；绛曲坚赞之田土措施。'), mil=G('B', 'Overthrew the Sakya (1354) and held Central Tibet.', '推翻萨迦（1354年），据有卫藏。'),
                  cult=G('B', 'Tsongkhapa founded the Gelug order under its patronage (1409).', '宗喀巴在其护持下创格鲁派（1409年）。'), tech=STD,
                  gov=G('B', 'Dzong fortresses, appointed governors and a new law code.', '设宗堡与宗本，颁新法典。'), soc=ORD),
             dict(econ=ORD, mil=G('C', 'Civil war and the loss of Tsang to the Rinpungpa.', '内乱，后藏为仁蚌巴所据。'), cult=ORD, tech=STD, gov=G('C', 'Ministers ruled Tsang and then acted as regents.', '大臣据后藏，后摄政。'), soc=ORD),
             dict(econ=ORD, mil=G('C', 'Drove the Rinpungpa from Lhasa (1517).', '逐仁蚌巴出拉萨（1517年）。'), cult=ORD, tech=STD, gov=G('C', 'Authority restored in Ü under a long reign.', '长期在位，于前藏恢复权威。'), soc=ORD),
             dict(econ=ORD, mil=G('D', 'Lost Ü to the Tsangpa (1618).', '前藏为藏巴汗所夺（1618年）。'), cult=ORD, tech=STD, gov=G('D', 'A vacancy (1564–1576) and rulers without power.', '空位（1564—1576年），诸主无实权。'), soc=ORD)]
flag((PHAG, 0), 'Culture B, possible A (the Gelug order).', '文化B，或可为A（格鲁派创立）。')
RAT[KD] = [dict(econ=G('C', 'Oasis farming and the caravan trade to the Ming.', '绿洲农业与通明商路。'), mil=G('D', 'Occupied by the Oirats (1440s).', '为瓦剌所占（1440年代）。'), cult=C_LE('Uyghur Buddhist culture.', '畏兀儿佛教文化。'), tech=STD,
                gov=G('C', 'Kings invested by the Ming; a pro-Mongol coup (1463).', '受明册封之王；亲蒙古派政变（1463年）。'), soc=C_LE()),
           dict(econ=C_LE(), mil=G('D', 'Hami lost to Turpan (1473) and recovered only in 1482.', '哈密失于吐鲁番（1473年），1482年始收复。'), cult=C_LE(), tech=STD, gov=G('D', 'A court in exile at Kuyu; Qanšin murdered (1488).', '流亡苦峪之朝廷；罕慎被杀（1488年）。'), soc=C_LE()),
           dict(econ=C_LE(), mil=G('D', 'Taken by Turpan (1493) and conquered (1513).', '为吐鲁番所取（1493年），终被征服（1513年）。'), cult=C_LE(), tech=STD, gov=G('D', 'Kings installed and restored by the Ming.', '国王由明朝扶立与复立。'), soc=C_LE())]
SRC_B = (KAM, MURO, KEN, MONG, YUAN, MING, PHAG)
todo = [(pid, PH[pid], RAT[pid]) for pid in (KAM, KEN, MURO, MONG, YUAN, MING, OIR, MOGH, PHAG, KD)]
todo += [(None, [sid], [RAT[sid]]) for sid in NYPH]
for pid, ids, rows_ in todo:
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for i, (sid, g) in enumerate(zip(ids, rows_)):
        owner = sid[:6]
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        if g is ANC5 or g is ANC13:
            n = 5 if g is ANC5 else 13
            f['note_en'], f['note_zh'] = f'Rubric anchor #{n} (docs/rating-rubric.md §5): grades and lines fixed there.', f'评级标尺锚点{n}（docs/rating-rubric.md §5）：等级与理由以该处为准。'
        elif pid and (pid, i) in CAL:
            f['note_en'], f['note_zh'] = CAL[(pid, i)]
        src = 'enwiki;britannica' if owner in SRC_B else 'enwiki'
        d.set_rating(sid, source=src, rated_on='2026-11-09', **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()

# ------------------------------------------------------------------ 12. rubric anchors #5 and #13: re-cut phases (§1a Ph9; rubric §5 note)
assert PH[KAM][1] == 'P00544-02' and PH[MONG][1] == 'P00561-02', (PH[KAM], PH[MONG])
p = 'docs/rating-rubric.md'
txt = open(p, encoding='utf-8').read()
for old, new in [('| 5 | Kamakura shogunate · P00544-02 Hōjō regency (1222–1274) |', '| 5 | Kamakura shogunate · P00544-02 Hōjō regency (1221–1274) |'),
                 ('| 13 | Mongol Empire · P00561-02 (1228–1259) |', '| 13 | Mongol Empire · P00561-02 (1227–1260) |'),
                 ('**5. Kamakura shogunate · Hōjō regency (1222–1274)** — *Kamakura shogunate; Goseibai Shikimoku; Jōkyū War*',
                  '**5. Kamakura shogunate · Hōjō regency (1221–1274)** — *Kamakura shogunate; Goseibai Shikimoku; Jōkyū War*. *Re-phased in S99 (Ph9): the phase now starts with the Jōkyū War (1221), its turning point; ID and grades unchanged.*'),
                 ('**13. Mongol Empire · Great expansion and imperial apex (1228–1259)** — *Mongol Empire; Pax Mongolica; Yam (route); Möngke Khan*',
                  '**13. Mongol Empire · Ögedei to Möngke (1227–1260)** — *Mongol Empire; Pax Mongolica; Yam (route); Möngke Khan*. *Re-phased in S99 (Ph9): the legacy phase (1228–1259) became 1227–1260 (from Chinggis Khan\'s death to the double election of 1260; the one-year legacy phase 1260 was dropped); ID and grades unchanged.*')]:
    assert old in txt, old
    txt = txt.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(txt)
print('S99: phases', {k: v for k, v in PH.items()})
