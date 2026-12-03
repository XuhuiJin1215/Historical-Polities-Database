"""S87 — S3-G01-B1, the Stage 3 pilot batch: Xia, Shang, Western Zhou, Eastern Zhou, Qi, Jin, Chu, Qin.
APPLIED 2026-11-08 with all switches 'a' (Xuhui: no objections to D1–D9; report notes/sessions/2026-11-08-S87-G01-B1.md).

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> RULERS (new step, S87) -> attributes ->
codes -> measures (§7b) -> events (§4a) -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired. Tools added in S87: edit_ops.rephase / set_rating / delete_rating / delete_relation,
validator V45 and ruler precision `unknown` (standards v1.35, schema v1.12).

Switches (recommendation first; every alternative tested with 0 errors, see the report):
  D1 Qi second span end:        'a' 203 BCE (Han Xin's conquest)     | 'b' 202 BCE (Tian Heng's claim)
  D2 Chu second span (208-206): 'a' add (King Huai II, §3.3)          | 'b' no span
  D3 Shang evidence tier:       'a' B (midpoint test, I4 v1.24)       | 'b' A (kept as before)
  D4 Late Shang area:           'a' 700 thousand km2, median (C)      | 'b' 1,250 (Taagepera 1978) (B)
  D5 Zhou suzerainty:           'a' vassal_of rows for Qi, Jin, Chu, Qin | 'b' none
  D6 Undated ruler bounds:      'a' precision `unknown` (Tang, Zu Geng, Shu Yu, Xiong Yi) | 'b' omit them; Tang keeps legacy end
  (floruit rows for Pan Geng, Xiong Ai and Xiong Dan, v1.35 A.2, added after Xuhui's approval on 2026-11-08, in both cases)
  D7 Polity-level ratings rows: 'a' delete once every phase is graded | 'b' keep
  D8 Population of the Zhou states: 'a' derived, 16 persons/km2       | 'b' legacy values copied to the phases

Run from the repo root:  python changes/S87_G01_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S87_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7', 'D8')}
d = Data('.', session='S87')
W = 'enwiki;zhwiki'          # routine facts (standards §10 S2)
DENS = 16                     # persons per km2 (D8a): Seshat Qin 40 M / 2.433 M km2 (210-207 BCE) ≈ 16.4; Western Zhou 13.5 M / 0.85 M ≈ 15.9

# ------------------------------------------------------------------ 0. sources read in S87
d.add_source('taagepera1978b', 'Rein Taagepera, "Size and Duration of Empires: Growth-Decline Curves, 3000 to 600 B.C.", '
             'Social Science Research 7 (1978), 180–196 (Table 5, China)', 'https://escholarship.org/uc/item/6wf6m5qg', '2026-11-08',
             'Areas measured on historical atlas maps; ± margins given')
d.add_source('xsz2001', '李学勤、李伯谦，〈夏商周断代工程〉（2001），项目主持人对阶段成果的介绍（夏始约前2070年、夏商分界约前1600年、'
             '盘庚迁殷约前1300年、武王克商前1046年）', 'https://www.aisixiang.com/data/2266.html', '2026-11-08',
             'Directors of the Xia–Shang–Zhou Chronology Project summarising its 2000 brief report')

# ------------------------------------------------------------------ 1. names, enwiki titles (Wikidata via fetch_wikidata.py)
for pid, t in [('P00009', 'Xia dynasty'), ('P00019', 'Shang dynasty'), ('P00043', 'Western Zhou'), ('P00067', 'Eastern Zhou'),
               ('P00045', 'Qi (state)'), ('P00050', 'Jin (Chinese state)'), ('P00044', 'Chu (state)'), ('P00060', 'Qin (state)')]:
    d.set_polity(pid, enwiki=t, source='enwiki')

# ------------------------------------------------------------------ 2. spans: tier notes (I4 rule 4), second spans (S86 D2)
TIER = {
    'P00009': ('Evidence tier B (I4 v1.24): no contemporary written record; known from later texts (Shiji, Bamboo Annals), with the '
               'Erlitou culture (c. 1850–1600 BCE) as its likely archaeological evidence.',
               '证据等级B（I4 v1.24）：无同时代文字记载；见于后世文献（《史记》《竹书纪年》），二里头文化（约前1850—前1600年）为其可能的考古证据。'),
    'P00043': ('Evidence tier A (I4 v1.24): first contemporary record 1046 BCE (the Li gui inscription on King Wu\'s conquest).',
               '证据等级A（I4 v1.24）：最早同时代记载为前1046年（利簋铭文记武王克商）。'),
    'P00067': ('Evidence tier A (I4 v1.24): first contemporary record by 722 BCE (Chunqiu annals, a later copy of the Lu court chronicle).',
               '证据等级A（I4 v1.24）：最早同时代记载不晚于前722年（《春秋》，鲁国史官记录之传本）。'),
    'P00045': ('Evidence tier A (I4 v1.24): first contemporary record by 722 BCE (Chunqiu annals); Western Zhou bronze inscriptions name Qi earlier.',
               '证据等级A（I4 v1.24）：最早同时代记载不晚于前722年（《春秋》）；西周金文已见齐。'),
    'P00050': ('Evidence tier A (I4 v1.24): first contemporary record in the 9th century BCE (the bells of Marquis Su of Jin).',
               '证据等级A（I4 v1.24）：最早同时代记载为前9世纪（晋侯苏编钟）。'),
    'P00044': ('Evidence tier A (I4 v1.24): first contemporary record by 722 BCE (Chunqiu annals); Western Zhou inscriptions record campaigns against Chu-Jing.',
               '证据等级A（I4 v1.24）：最早同时代记载不晚于前722年（《春秋》）；西周金文已记伐楚荆。'),
    'P00060': ('Evidence tier A (I4 v1.24): first contemporary record in the 7th century BCE (Chunqiu annals; Qin bronze inscriptions).',
               '证据等级A（I4 v1.24）：最早同时代记载为前7世纪（《春秋》；秦国青铜器铭文）。'),
}
if SW['D3'] == 'a':
    TIER['P00019'] = ('Evidence tier B (I4 v1.24): first contemporary record c. 1250 BCE (oracle-bone inscriptions of Wu Ding\'s reign), '
                      'after the midpoint of the span (c. 1323 BCE); the kings before Wu Ding are known from the ancestral sacrifices and the Shiji.',
                      '证据等级B（I4 v1.24）：最早同时代记载约为前1250年（武丁时期甲骨卜辞），晚于存续期中点（约前1323年）；武丁以前诸王见于祀谱与《史记》。')
    d.set_polity('P00019', evidence_tier='B', source='enwiki;xsz2001')
else:
    TIER['P00019'] = ('Evidence tier A (kept by Xuhui, S87 D3; the midpoint test would give B): first contemporary record c. 1250 BCE '
                      '(oracle-bone inscriptions of Wu Ding\'s reign).',
                      '证据等级A（S87 D3经徐辉决定保留；按中点检验应为B）：最早同时代记载约为前1250年（武丁时期甲骨卜辞）。')
for pid, (en, zh) in TIER.items():
    s = d.spans(pid)[0]
    if pid not in ('P00009', 'P00019'):      # §10 S4
        en, zh = en + ' Only Wikipedia was read for this record.', zh + '此记载仅据维基百科。'
    d.set_span(pid, 1, note_en=(s['note_en'] + '. ' if s['note_en'] else '') + en,
               note_zh=(s['note_zh'] + '。' if s['note_zh'] else '') + zh,
               source='enwiki;seshat' if pid == 'P00009' else 'enwiki' if pid != 'P00019' else 'enwiki;xsz2001')
d.set_span('P00019', 1, start_precision='circa', end_precision='', certainty='disputed', source='enwiki;xsz2001')

QI_END = -203 if SW['D1'] == 'a' else -202
d.add_span('P00045', start=-209, end=QI_END, source='enwiki;zhwiki;cliopatria', certainty='probable',
           note_en='After a gap (221–209 BCE: conquered by Qin), Tian Dan, of the former Qi royal house, proclaimed himself King of Qi '
                   'during the uprisings against Qin (209 BCE); §3.3 holds: the same house and title, the monarchy restored, a gap of 12 years. '
                   'Xiang Yu\'s three-way division (206 BCE) lasted months and is ignored (§3.3a). '
                   + ('Ends 203 BCE when Han Xin conquered Qi and captured Tian Guang; Tian Heng\'s claim to the title (203–202 BCE) held no territory. '
                      if SW['D1'] == 'a' else 'Ends 202 BCE with Tian Heng\'s flight; Han Xin had conquered Qi in 203 BCE. ')
                   + 'Cliopatria maps Qi for 206–204 BCE.',
           note_zh='经中断（前221—前209年：为秦所灭）后，齐故王族田儋于反秦起事中自立为齐王（前209年）；符合§3.3：同一王族、同一国号、'
                   '恢复君主制，中断12年。项羽三分齐地（前206年）仅数月，不计（§3.3a）。'
                   + ('前203年韩信灭齐、虏田广而止；田横称王（前203—前202年）已无领地。' if SW['D1'] == 'a'
                      else '前202年田横出亡而止；韩信已于前203年平齐。') + 'Cliopatria绘有前206—前204年之齐。',
           phase={'name_en': 'Restored kingdom', 'name_zh': '复国时期',
                  'note_en': 'Short phase: a span after a gap (§1a Ph2c). From Tian Dan\'s proclamation (209 BCE) the Tian kings held Qi through '
                             'the wars of Xiang Yu and Liu Bang.',
                  'note_zh': '短阶段：中断后之存续区间（§1a Ph2c）。自田儋称王（前209年）起，田氏诸王于项羽、刘邦相争间据有齐地。'})
if SW['D2'] == 'a':
    d.add_span('P00044', start=-208, end=-206, source='enwiki;zhwiki;cliopatria', certainty='probable',
               note_en='After a gap (223–208 BCE: conquered by Qin), Xiang Liang enthroned Xiong Xin, grandson of King Huai, as King Huai II of '
                       'Chu (208 BCE); §3.3 holds: the same royal house and title, a gap of 15 years. Ends 206 BCE when Xiang Yu made him the '
                       'titular Emperor Yi and proclaimed himself Hegemon-King of Western Chu (P00121).',
               note_zh='经中断（前223—前208年：为秦所灭）后，项梁立楚怀王之孙熊心为楚怀王（前208年）；符合§3.3：同一王族、同一国号，中断15年。'
                       '前206年项羽尊之为义帝、自立为西楚霸王（P00121）而止。',
               phase={'name_en': 'King Huai II', 'name_zh': '楚怀王（熊心）时期',
                      'note_en': 'Short phase: a span after a gap (§1a Ph2c). From the enthronement of King Huai II (208 BCE), Chu led the revolt '
                                 'against Qin while power lay with Xiang Liang and then Xiang Yu.',
                      'note_zh': '短阶段：中断后之存续区间（§1a Ph2c）。自楚怀王即位（前208年）起，楚为反秦盟主，而实权先后在项梁、项羽之手。'})

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}

PH = {}
PH['P00009'] = d.rephase('P00009', [
    P(-2070, -1600, 'Xia dynasty', '夏朝',
      'The whole span of the traditional dynasty (Chronology Project dates). No datable turning point inside it; the Erlitou culture is its main archaeological evidence.',
      '传统夏代之全部年代（断代工程年代）。其间无可确定年代的转折点；二里头文化为其主要考古证据。')], source='enwiki;xsz2001')
LONG_SHANG = 'Long phase: the capitals are known by name only, so no datable turning point divides it. '
PH['P00019'] = d.rephase('P00019', [
    P(-1600, -1300, 'Early and Middle Shang', '商代前期',
      LONG_SHANG + 'From Tang\'s victory over Xia (c. 1600 BCE): the Erligang period, with the walled city at Zhengzhou and successive moves of the capital.',
      '长阶段：诸都城仅知其名，无可确定年代的转折点。自汤灭夏（约前1600年）起：二里岗时期，有郑州商城与屡次迁都。'),
    P(-1300, -1046, 'Late Shang (Yinxu period)', '商代后期（殷墟时期）',
      'Long phase: no datable turning point after the move. From Pan Geng\'s move to Yin (c. 1300 BCE): the Anyang capital, oracle-bone records from Wu Ding (c. 1250 BCE) and wars with the fang states.',
      '长阶段：迁殷后无可确定年代的转折点。自盘庚迁殷（约前1300年）起：都于安阳，自武丁（约前1250年）起有甲骨卜辞，与诸方国征战。')],
    source='enwiki;xsz2001')
PH['P00043'] = d.rephase('P00043', [
    P(-1046, -977, 'Early Western Zhou', '西周早期',
      'From the Battle of Muye (1046 BCE) to the death of King Zhao (977 BCE): the conquest of Shang, the Rebellion of the Three Guards and the enfeoffment of the eastern states.',
      '自牧野之战（前1046年）至昭王卒（前977年）：克商、平三监之乱、分封东方诸侯。'),
    P(-976, -878, 'Middle Western Zhou', '西周中期',
      'From the accession of King Mu (976 BCE): royal appointment inscriptions show a growing officialdom while the court fought on the southern and western frontiers.',
      '自穆王即位（前976年）起：册命金文显示官制渐趋完备，王室于南方与西方边境用兵。'),
    P(-877, -771, 'Late Western Zhou', '西周晚期',
      'From the accession of King Li (877 BCE): his expulsion and the Gonghe Regency (841 BCE), wars with the Xianyun, and the sack of Haojing by the Quanrong (771 BCE).',
      '自厉王即位（前877年）起：厉王出奔与共和行政（前841年），与猃狁交战，前771年犬戎攻破镐京。')], source=W)
PH['P00067'] = d.rephase('P00067', [
    P(-770, -707, 'From the move to Luoyi', '迁都雒邑以后',
      'From King Ping\'s enthronement at Luoyi (770 BCE): the royal domain around Luoyang, still able to lead an army against Zheng.',
      '自平王立于雒邑（前770年）起：王畿在洛阳一带，尚能统兵伐郑。'),
    P(-707, -520, 'From the Battle of Xuge', '繻葛之战以后',
      'Long phase: no change of government or capital until the succession war of 520 BCE. From the defeat of the royal army at Xuge (707 BCE): the king depended on the hegemons for protection.',
      '长阶段：至前520年王位之争以前，政体与都城均无变化。自王师败于繻葛（前707年）起：周王仰赖霸主保护。'),
    P(-520, -403, 'From the Rebellion of Prince Zhao', '王子朝之乱以后',
      'From the succession war of Prince Zhao (520–516 BCE): the domain shrank further and the court moved between Wangcheng and Chengzhou.',
      '自王子朝之乱（前520—前516年）起：王畿进一步缩小，王室往来于王城与成周。'),
    P(-403, -256, 'Warring States period', '战国时期',
      'From King Weilie\'s recognition of Han, Zhao and Wei (403 BCE): the domain split into the duchies of Western and Eastern Zhou (367 BCE) until Qin took it (256 BCE).',
      '自威烈王册命韩、赵、魏为诸侯（前403年）起：王畿分裂为西周、东周二公国（前367年），至前256年为秦所取。')], source=W)
PH['P00045'] = d.rephase('P00045', [
    P(-1046, -685, 'Early Qi', '齐国前期',
      'Long phase: the capital moves from Yingqiu to Bogu (866 BCE) and Linzi (859 BCE) did not change its course. From the enfeoffment of Jiang Ziya (c. 1046 BCE): a coastal state living from fishing and salt.',
      '长阶段：自营丘迁薄姑（前866年）、再迁临淄（前859年）未改其格局。自姜太公受封（约前1046年）起：以渔盐为业的滨海之国。'),
    P(-685, -643, 'Hegemony of Duke Huan', '齐桓公称霸',
      'From the accession of Duke Huan (685 BCE): Guan Zhong\'s reforms, and Qi as the first hegemon of the Zhou states.',
      '自齐桓公即位（前685年）起：管仲改革，齐为诸侯首霸。'),
    P(-643, -548, 'After Duke Huan', '桓公以后',
      'From the death of Duke Huan (643 BCE): succession wars among his sons, and Jin\'s leadership of the Zhou states.',
      '自齐桓公卒（前643年）起：诸公子争立，晋主中原诸侯。'),
    P(-547, -481, 'Reign of Duke Jing and after', '景公时期及其后',
      'From the accession of Duke Jing (547 BCE), whose minister was Yan Ying, to the Tian clan\'s seizure of power (481 BCE).',
      '自齐景公即位（前547年，晏婴为相）至田氏专权（前481年）。'),
    P(-481, -386, 'Tian clan ascendancy', '田氏专政',
      'From Tian Heng\'s killing of Duke Jian (481 BCE): the Tian heads ruled behind dukes of the house of Jiang.',
      '自田恒弑齐简公（前481年）起：田氏宗主挟姜姓国君执政。'),
    P(-386, -284, 'Tian Qi', '田齐',
      'From the recognition of Tian He as duke (386 BCE): the Tian house, the Jixia Academy and the victories over Wei; kings from 334 BCE.',
      '自田和受封为诸侯（前386年）起：田氏为君，稷下学宫兴起，屡败魏国；前334年起称王。'),
    P(-284, -221, 'From the Battle of Jixi', '济西之战以后',
      'From the defeat at Jixi (284 BCE) and the Yan occupation, ended by Tian Dan (279 BCE), until Qi surrendered to Qin (221 BCE).',
      '自济西之战败北（前284年）、燕军占领（至前279年田单复国）起，至前221年降秦。'),
    # second span: kept from add_span (the new phase is matched by the Ph9 overlap)
    P(-209, QI_END, 'Restored kingdom', '复国时期',
      'Short phase: a span after a gap (§1a Ph2c). From Tian Dan\'s proclamation (209 BCE) the Tian kings held Qi through the wars of Xiang Yu and Liu Bang.',
      '短阶段：中断后之存续区间（§1a Ph2c）。自田儋称王（前209年）起，田氏诸王于项羽、刘邦相争间据有齐地。')], source=W)
PH['P00050'] = d.rephase('P00050', [
    P(-1042, -745, 'Western Zhou fief', '西周封国时期',
      'Long phase: before 745 BCE little more than the ruler list is known. From the enfeoffment of Shu Yu of Tang (c. 1042 BCE).',
      '长阶段：前745年以前所知几乎仅有君主世系。自唐叔虞受封（约前1042年）起。'),
    P(-745, -678, 'Quwo–Yi civil war', '曲沃代翼',
      'From the enfeoffment of Huan Shu at Quwo (745 BCE): the cadet Quwo line fought the senior line at Yi until Duke Wu took Jin (678 BCE).',
      '自桓叔受封曲沃（前745年）起：曲沃小宗与翼城大宗相争，至前678年曲沃武公并晋。'),
    P(-678, -636, 'From the Quwo succession', '曲沃代晋以后',
      'From Duke Wu\'s seizure of Jin (678 BCE): Duke Xian\'s annexations and the succession crisis after his death.',
      '自曲沃武公并晋（前678年）起：献公兼并诸国，其后继嗣之乱。'),
    P(-636, -497, 'Jin hegemony', '晋国霸业',
      'From the accession of Duke Wen (636 BCE): victory at Chengpu (632 BCE) and leadership of the Zhou states, with power passing to the ministerial lineages.',
      '自晋文公即位（前636年）起：城濮之战（前632年）获胜，主盟诸侯，权力渐归卿族。'),
    P(-497, -453, 'Wars of the ministerial lineages', '卿族内战',
      'From the war against the Fan and Zhonghang lineages (497 BCE) to the Battle of Jinyang (453 BCE).',
      '自范氏、中行氏之乱（前497年）至晋阳之战（前453年）。'),
    P(-453, -403, 'Rule of the three families', '三家专晋',
      'From the Battle of Jinyang (453 BCE): the Han, Zhao and Wei lineages divided the state behind the dukes.',
      '自晋阳之战（前453年）起：韩、赵、魏三家挟晋君瓜分晋地。'),
    P(-403, -369, 'After the partition', '三家分晋以后',
      'From the recognition of Han, Zhao and Wei as states (403 BCE): a nominal remainder (§1a Ph2d) around Quwo and Jiang until the last record (369 BCE).',
      '自韩、赵、魏受封为诸侯（前403年）起：名义上之残余（§1a Ph2d），仅有曲沃、绛一带，至最后记载（前369年）。')], source=W)
CHU = [
    P(-1030, -704, 'Viscounty of Chu', '楚子国时期',
      'Long phase: before 704 BCE little more than the ruler list is known. From the enfeoffment of Xiong Yi (c. 1030 BCE) at Danyang.',
      '长阶段：前704年以前所知几乎仅有君主世系。自熊绎受封丹阳（约前1030年）起。'),
    P(-704, -613, 'From the royal title', '称王以后',
      'From Xiong Tong\'s assumption of the title king (704 BCE): conquest of the Han river states and the move to Ying.',
      '自熊通称王（前704年）起：兼并汉水诸国，迁都于郢。'),
    P(-613, -506, 'From the accession of King Zhuang', '楚庄王以后',
      'From the accession of King Zhuang (613 BCE): victory at Bi (597 BCE) and rivalry with Jin, ended by the Wu invasion (506 BCE).',
      '自楚庄王即位（前613年）起：邲之战（前597年）获胜，与晋争霸，至吴师入郢（前506年）。'),
    P(-506, -401, 'From the Battle of Boju', '柏举之战以后',
      'From the fall of Ying to Wu (506 BCE): recovery and annexation of Chen (479 BCE) and Cai (447 BCE).',
      '自吴破郢（前506年）起：复国，灭陈（前479年）、蔡（前447年）。'),
    P(-401, -278, 'From the accession of King Dao', '楚悼王以后',
      'From the accession of King Dao (401 BCE): Wu Qi\'s reforms, the annexation of Yue lands, and the largest territory among the Warring States.',
      '自楚悼王即位（前401年）起：吴起变法，兼并越地，为战国疆域最广者。'),
    P(-278, -223, 'From the fall of Ying', '郢都陷落以后',
      'From Bai Qi\'s capture of Ying (278 BCE): capitals at Chen and Shouchun, until Qin conquered Chu (223 BCE).',
      '自白起拔郢（前278年）起：先后都陈、寿春，至前223年为秦所灭。')]
if SW['D2'] == 'a':
    CHU.append(P(-208, -206, 'King Huai II', '楚怀王（熊心）时期',
                 'Short phase: a span after a gap (§1a Ph2c). From the enthronement of King Huai II (208 BCE), Chu led the revolt against Qin '
                 'while power lay with Xiang Liang and then Xiang Yu.',
                 '短阶段：中断后之存续区间（§1a Ph2c）。自楚怀王即位（前208年）起，楚为反秦盟主，而实权先后在项梁、项羽之手。'))
PH['P00044'] = d.rephase('P00044', CHU, source=W)
PH['P00060'] = d.rephase('P00060', [
    P(-900, -770, 'Dependency of Zhou', '周之附庸',
      'From Feizi\'s grant of Qin (c. 900 BCE): an attached domain (fuyong) without noble rank, fighting the Western Rong (§1a Ph2d).',
      '自非子受封秦邑（约前900年）起：无爵位之附庸，与西戎交战（§1a Ph2d）。'),
    P(-770, -659, 'From enfeoffment as a state', '列为诸侯以后',
      'From King Ping\'s grant of noble rank to Duke Xiang (770 BCE): conquest of the Rong in the Wei valley, the first counties (688 BCE) and the move to Yong (677 BCE).',
      '自平王封襄公为诸侯（前770年）起：于渭水流域攻取戎地，始设县（前688年），迁都雍（前677年）。'),
    P(-659, -621, 'Reign of Duke Mu', '秦穆公时期',
      'From the accession of Duke Mu (659 BCE): ministers recruited from other states and hegemony over the Western Rong.',
      '自秦穆公即位（前659年）起：任用客卿，称霸西戎。'),
    P(-620, -384, 'From the death of Duke Mu', '穆公以后',
      'Long phase: no change of government, capital (Yong, 677–383 BCE) or a third of the territory. From the death of Duke Mu (621 BCE): Qin stayed on the western edge of the Zhou states.',
      '长阶段：政体、都城（雍，前677—前383年）与三分之一以上疆域均无变化。自秦穆公卒（前621年）起：秦居诸侯西陲。'),
    P(-384, -356, 'Reign of Duke Xian', '秦献公时期',
      'From the accession of Duke Xian (384 BCE): abolition of human sacrifice at burials, the move to Yueyang (383 BCE) and household registration.',
      '自秦献公即位（前384年）起：废止人殉，迁都栎阳（前383年），编户籍。'),
    P(-356, -316, 'From Shang Yang\'s reforms', '商鞅变法以后',
      'From Shang Yang\'s first reforms (356 BCE): Legalist law, counties, merit ranks and the move to Xianyang (350 BCE); kings from 325 BCE.',
      '自商鞅首次变法（前356年）起：法家律令、县制、军功爵，迁都咸阳（前350年）；前325年起称王。'),
    P(-316, -221, 'From the conquest of Ba and Shu', '灭巴蜀以后',
      'From the conquest of Ba and Shu (316 BCE): the Dujiangyan works, victory at Changping (260 BCE) and the wars of unification (230–221 BCE).',
      '自灭巴蜀（前316年）起：修都江堰，长平之战（前260年）获胜，统一战争（前230—前221年）。'),
    P(-221, -206, 'Qin dynasty', '秦朝',
      'From the unification and the title of emperor (221 BCE): commanderies across China, the uprisings from 209 BCE, and Ziying\'s surrender (206 BCE).',
      '自统一与称皇帝（前221年）起：郡县遍于全国，前209年起各地起事，至前206年子婴出降。')], source=W)

# ------------------------------------------------------------------ 4. RULERS (new step, S87): compare with enwiki, cross-check zhwiki
UNK = SW['D6'] == 'a'
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', W), **f)
# Shang (XSZ dates via enwiki's List of Chinese monarchs; the project dates only some reigns)
if UNK:
    R('R000241', start=-1600, end='', start_precision='circa', end_precision='unknown', certainty='disputed', source='enwiki;xsz2001',
      note_en='Start: the conquest of Xia (c. 1600 BCE, Chronology Project); his reign length is not dated', note_zh='始年为灭夏（约前1600年，断代工程）；在位年数不详')
else:
    R('R000241', start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;xsz2001',
      note_en='Start: the conquest of Xia (c. 1600 BCE); the end year comes from later reckonings, not from the Chronology Project', note_zh='始年为灭夏（约前1600年）；终年出自后世推算，非断代工程')
d.delete_ruler('R000242', reason='Wai Bing: no dated reign in enwiki or the Chronology Project; the legacy dates came from later reckonings (A.2)', source=W)
d.delete_ruler('R000244', reason='Zu Jia: the Chronology Project dates Zu Geng–Kang Ding together (c. 1191–1148 BCE); no individual reign (A.2)', source=W)
R('R000243', start_precision='circa', end_precision='circa', certainty='disputed', source='enwiki;zhwiki')
R('R000245', start_precision='circa', certainty='disputed', source='enwiki;xsz2001')
def add(pid, en, zh, s='', e='', title='title.king_wang', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
GRP1 = ('Chronology Project: Pan Geng (after the move to Yin), Xiao Xin and Xiao Yi together c. 1300–1251 BCE', '断代工程：盘庚（迁殷后）、小辛、小乙合计约前1300—前1251年')
GRP2 = ('Chronology Project: Zu Geng, Zu Jia, Lin Xin and Kang Ding together c. 1191–1148 BCE', '断代工程：祖庚、祖甲、廪辛、康丁合计约前1191—前1148年')
add('P00019', 'Xiao Yi', '小乙', '', -1251, sp='unknown' if UNK else '', ep='circa', cert='disputed', alt_en='Zi Lian', alt_zh='子敛', nen=GRP1[0], nzh=GRP1[1])
if UNK:
    add('P00019', 'Zu Geng', '祖庚', -1191, '', sp='circa', ep='unknown', cert='disputed', alt_en='Zi Yue', alt_zh='子跃', nen=GRP2[0], nzh=GRP2[1])
add('P00019', 'Kang Ding', '康丁', '', -1148, sp='unknown' if UNK else '', ep='circa', cert='disputed', alt_en='Geng Ding', alt_zh='庚丁', nen=GRP2[0], nzh=GRP2[1])
add('P00019', 'Wu Yi', '武乙', -1147, -1113, sp='circa', ep='circa', cert='disputed', alt_en='Zi Qu', alt_zh='子瞿', nen='Chronology Project dates; Cambridge History of Ancient China: 1131–1117 BCE', nzh='断代工程年代；《剑桥中国上古史》作前1131—前1117年')
add('P00019', 'Wen Ding', '文丁', -1112, -1102, sp='circa', ep='circa', cert='disputed', alt_en='Tai Ding', alt_zh='太丁', nen='Chronology Project dates; Cambridge History of Ancient China: 1116–1106 BCE', nzh='断代工程年代；《剑桥中国上古史》作前1116—前1106年')
add('P00019', 'Di Yi', '帝乙', -1101, -1076, sp='circa', ep='circa', cert='disputed', alt_en='Zi Xian', alt_zh='子羡', nen='Chronology Project dates; Cambridge History of Ancient China: 1105–1087 BCE', nzh='断代工程年代；《剑桥中国上古史》作前1105—前1087年')
# Floruit rows (standards v1.35 A.2, Xuhui 2026-11-08): attested as reigning in a year, reign not dated
add('P00019', 'Pan Geng', '盘庚', -1300, -1300, sp='floruit', ep='floruit', cert='disputed', alt_en='Zi Xun', alt_zh='子旬', src='enwiki;xsz2001',
    nen='Reigning at the move to Yin, c. 1300 BCE (Chronology Project); ' + GRP1[0], nzh='约前1300年迁殷时在位（断代工程）；' + GRP1[1])
# Competing chronologies (v1.35 A.2): the Chronology Project as for the spans; the Cambridge History of Ancient China (CHAC, enwiki list) as the alternative
ALT = {'R000243': '?–1189', 'R000245': '1086–1045'}
def alt_note(rid, alt):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    en = (r['note_en'] + '; ' if r['note_en'] else '') + f'Chronology Project dates; Cambridge History of Ancient China: {alt} BCE'
    zh = (r['note_zh'] + '；' if r['note_zh'] else '') + f'断代工程年代；《剑桥中国上古史》作前{alt.replace("–", "—")}年'
    d.rename_ruler(rid, note_en=en, note_zh=zh, source='enwiki', reason='alternative chronology (v1.35 A.2)')
for rid, a_ in ALT.items():
    alt_note(rid, a_)
# Western Zhou: XSZ dates as enwiki; regents as regents (A.3)
R('R000664', role='regent', title_id='title.regent_shezheng', note_en='Regent for King Cheng', note_zh='为成王摄政')
R('R000674', role='regent', title_id='title.regent_shezheng', end=-828, note_en='Gonghe Regency (841–828 BCE)', note_zh='共和行政（前841—前828年）')
for rid, a_ in {'R000663': '1049–1043', 'R000665': '1042–1006', 'R000666': '1005–978', 'R000667': '977–957', 'R000668': '956–918',
                'R000669': '917–900', 'R000670': '899–873', 'R000671': '872–866', 'R000672': '865–858', 'R000673': '857–842'}.items():
    R(rid, certainty='disputed'); alt_note(rid, a_)
# Eastern Zhou: enwiki list; usurpers as rival claimants
R('R001258', end=-521)
R('R001250', role='rival_claimant'); d.rename_ruler('R001250', name_en='Ji Tui', source=W, reason='personal name 颓 (Prince Tui)')
R('R001252', role='rival_claimant'); R('R001260', role='rival_claimant'); R('R001262', end=-469)
R('R001263', end=-442)
# Qi: enwiki rulers table (Jiang and Tian); dukes, not marquises; early reigns known only to the century
CEN = ('Reign known only to the century (enwiki); years are the legacy reckoning', '在位年代仅知其世纪（英文维基）；年份为旧有推算')
R('R000711', start_precision='circa', end_precision='century', certainty='disputed', title_id='title.duke', note_en=CEN[0], note_zh=CEN[1])
for rid in ('R000712', 'R000713', 'R000714', 'R000715'):
    R(rid, start_precision='century', end_precision='century', certainty='disputed', title_id='title.duke', note_en=CEN[0], note_zh=CEN[1])
R('R000716', start_precision='century', end_precision='circa', certainty='disputed', title_id='title.duke', note_en=CEN[0], note_zh=CEN[1])
QI = {'R000717': (-859, -851), 'R000718': (-850, -825), 'R000719': (-824, -816), 'R000720': (-815, -804), 'R000721': (-803, -795),
      'R000722': (-794, -731), 'R000723': (-730, -698), 'R000724': (-697, -686), 'R000725': (-686, -686), 'R000726': (-685, -643),
      'R000727': (-643, -643), 'R000728': (-642, -633), 'R000729': (-632, -613), 'R000730': (-613, -613), 'R000731': (-612, -609),
      'R000732': (-608, -599), 'R000733': (-598, -582), 'R000734': (-581, -554), 'R000735': (-553, -548), 'R000736': (-547, -490),
      'R000737': (-489, -489), 'R000738': (-488, -485), 'R000739': (-484, -481), 'R000740': (-480, -456), 'R000741': (-455, -405),
      'R000742': (-404, -386), 'R023498': (-386, -384), 'R000744': (-383, -375), 'R000745': (-374, -357)}
for rid, (s, e) in QI.items():
    R(rid, start=s, end=e, title_id='title.duke', **({'start_precision': 'circa'} if rid == 'R000717' else {}))
R('R000743')
R('R000746', end=-334, title_id='title.duke', note_en='Took the title king at Xuzhou (334 BCE)', note_zh='徐州相王（前334年）后称王')
add('P00045', 'Tian Yinqi', '田因齐', -334, -320, alt_en='King Wei of Qi', alt_zh='齐威王', nen='As king, from the meeting at Xuzhou (334 BCE)', nzh='徐州相王（前334年）以后')
R('R000747', end=-300); R('R000748', end=-283); R('R000749'); R('R000750')
for en, zh, s, e in [('Tian Dan', '田儋', -209, -208), ('Tian Jia', '田假', -208, -208), ('Tian Fu', '田市', -208, -206),
                     ('Tian Rong', '田荣', -206, -205), ('Tian Guang', '田广', -205, -203)]:
    add('P00045', en, zh, s, e, src='enwiki;zhwiki')
add('P00045', 'Tian Heng', '田横', -203, QI_END, src='enwiki;zhwiki', nen='Proclaimed king after Tian Guang\'s capture' + ('' if SW['D1'] == 'a' else '; fled to Peng Yue (202 BCE)'),
    nzh='田广被擒后自立为王' + ('' if SW['D1'] == 'a' else '；前202年投奔彭越'))
# Jin: enwiki list (original branch and Quwo branch); dukes from 678 BCE
if UNK:
    add('P00050', 'Yu', '虞', -1042, '', title='title.marquis', sp='circa', ep='unknown', cert='disputed', alt_en='Shu Yu of Tang', alt_zh='唐叔虞')
add('P00050', 'Fu', '福', '', -859, title='title.marquis', sp='unknown' if UNK else '', alt_en='Marquis Li of Jin', alt_zh='晋厉侯')
R('R000883', end=-678)
for rid in [f'R{n:06d}' for n in range(872, 904)]:
    if rid == 'R000883':
        continue
    f = {}
    if rid == 'R000884':
        f = {'start': -678, 'title_id': 'title.duke'}
    elif int(rid[1:]) >= 885:
        f = {'title_id': 'title.duke'}
    if rid == 'R000893':
        f['end'] = -573
    R(rid, **f)
d.rename_ruler('R000897', name_en='Quji', name_zh='去疾', source=W, reason='Duke Qing of Jin: personal name 去疾 (enwiki)')
add('P00050', 'Xiqi', '奚齐', -651, -651, title='title.duke', alt_en='Duke Shao of Jin', alt_zh='晋少公')
add('P00050', 'Zhuozi', '卓子', -651, -651, title='title.duke')
# Chu: enwiki rulers table; viscounts before 704 BCE
if UNK:
    add('P00044', 'Xiong Yi', '熊绎', -1030, '', title='title.viscount', sp='circa', ep='unknown', cert='disputed')
add('P00044', 'Xiong Ai', '熊艾', -977, -977, title='title.viscount', sp='floruit', ep='floruit', cert='disputed', nen='Attested c. 977 BCE (enwiki list)', nzh='约前977年在位（英文维基列表）')
add('P00044', 'Xiong Dan', '熊䵣', -941, -941, title='title.viscount', sp='floruit', ep='floruit', cert='disputed', nen='Attested c. 941 BCE (enwiki list)', nzh='约前941年在位（英文维基列表）')
add('P00044', 'Xiong Yan', '熊延', '', -848, title='title.viscount', sp='unknown' if UNK else '')
R('R000685', title_id='title.viscount', end=-704, note_en='Viscount 740–704 BCE; took the title king in 704 BCE', note_zh='前740—前704年为子爵；前704年称王')
add('P00044', 'Xiong Tong', '熊通', -704, -690, alt_en='King Wu of Chu', alt_zh='楚武王', nen='As king, from 704 BCE', nzh='前704年称王以后')
R('R000686', end=-677); R('R000687', start=-676)
for rid in [f'R{n:06d}' for n in range(677, 711)]:
    if rid not in ('R000685', 'R000686', 'R000687'):
        R(rid)
add('P00044', 'Lord Changping', '昌平君', -223, -223, cert='disputed', nen='Proclaimed king by Xiang Yan after Fuchu\'s capture; some sources treat him as the last king', nzh='负刍被俘后由项燕拥立；或以其为楚末王')
if SW['D2'] == 'a':
    add('P00044', 'Xiong Xin', '熊心', -208, -206, alt_en='King Huai II of Chu', alt_zh='楚怀王', src='enwiki;zhwiki',
        nen='Made the titular Emperor Yi by Xiang Yu (206 BCE)', nzh='前206年被项羽尊为义帝')
    add('P00044', 'Xiang Liang', '项梁', -208, -208, role='effective_ruler', title='title.lord', alt_en='Lord Wuxin', alt_zh='武信君', src='enwiki;zhwiki')
    add('P00044', 'Xiang Yu', '项羽', -207, -206, role='effective_ruler', title='title.duke', alt_en='Duke of Lu', alt_zh='鲁公', src='enwiki;zhwiki',
        nen='Commander after killing Song Yi (207 BCE)', nzh='前207年杀宋义后统兵')
# Qin: enwiki rulers table; dukes (公) from Duke Xiang, not counts (伯)
R('R001138', start='', start_precision='unknown' if UNK else '', note_en='Granted Qin under King Xiao of Zhou; died 858 BCE', note_zh='周孝王时受封秦邑；卒于前858年')
QIN = {'R001153': {'end': -604}, 'R001154': {'start': -603}, 'R001157': {'end': -492}, 'R001158': {'start': -491}}
for n in range(1139, 1168):
    rid = f'R{n:06d}'
    f = dict(QIN.get(rid, {}))
    if n >= 1143:
        f['title_id'] = 'title.duke'
    R(rid, **f)
R('R001168', end=-325, title_id='title.duke', note_en='Duke until he took the title king (325 BCE)', note_zh='前325年称王以前为公')
add('P00060', 'Si', '驷', -325, -311, alt_en='King Huiwen of Qin', alt_zh='秦惠文王', nen='As king, from 325 BCE', nzh='前325年称王以后')
for rid in ('R001169', 'R001170', 'R001171', 'R001172', 'R001173', 'R002780', 'R002781', 'R002782'):
    R(rid)
for rid in [f'R{n:06d}' for n in range(663, 677)] + [f'R{n:06d}' for n in range(1245, 1273)]:
    if rid not in ('R000664', 'R000674', 'R001258', 'R001250', 'R001252', 'R001260', 'R001262', 'R001263'):
        R(rid)

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, sources
def src_attr(r, src):
    """Put a source on an attribute row checked in the batch (standards §10 S7)."""
    if r['source'] != src:
        r['source'] = src; d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> {src} (checked)", src)
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, enwiki):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country='CHN', source='enwiki')
    d.request_wikidata('places', pid_, enwiki)
for args in [('place.bo_zhengzhou', 'Bo (Zhengzhou Shang City)', '亳（郑州商城）', 'Zhengzhou', '郑州', 'Zhengzhou Shang City'),
             ('place.yingqiu', 'Yingqiu', '营丘', 'Zibo', '淄博', 'Yingqiu'),
             ('place.jiang_jin', 'Jiang', '绛', 'Yicheng', '翼城', 'Jiang (Jin)'),
             ('place.xintian', 'Xintian (New Jiang)', '新田（新绛）', 'Houma', '侯马', 'Xintian'),
             ('place.danyang_chu', 'Danyang', '丹阳', 'Xichuan', '淅川', 'Danyang (Chu)'),
             ('place.chen_huaiyang', 'Chen', '陈', 'Huaiyang', '淮阳', 'Chen (state)'),
             ('place.shouchun', 'Shouchun', '寿春', 'Shou County', '寿县', 'Shouchun'),
             ('place.xiquanqiu', 'Xiquanqiu', '西犬丘', 'Li County', '礼县', 'Xiquanqiu'),
             ('place.qianwei', 'Qianwei confluence', '汧渭之会', 'Baoji', '宝鸡', 'Qian (Qin)'),
             ('place.pingyang_qin', 'Pingyang', '平阳', 'Baoji', '宝鸡', 'Pingyang (Qin)'),
             ('place.yueyang', 'Yueyang', '栎阳', "Xi'an", '西安', 'Yueyang (Qin)'),
             ('place.qinyi', 'Qin (Qinting)', '秦邑（秦亭）', 'Zhangjiachuan', '张家川', 'Qinting')]:
    term(*args)
for pid_, wiki in [('place.zhenxun', 'Zhenxun'), ('place.yin', 'Yinxu'), ('place.haojing', 'Haojing'), ('place.luoyi', 'Luoyi'),
                   ('place.linzi', 'Ancient Linzi'), ('place.tang', 'Tang (state)'), ('place.ying', 'Ying (Chu)'), ('place.yong', 'Yongcheng'),
                   ('place.xianyang', 'Xianyang (ancient city)'), ('place.pengcheng', 'Pengcheng')]:
    d.request_wikidata('places', pid_, wiki)

def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert,
                    is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert=''):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=W)
for pid in PH:
    drop_symbolic(pid)
# Xia
cap('P00009', 'place.zhenxun', -2070, -1600, 'circa', 'circa', 'disputed', 'true', nen='Traditional capital; often identified with the Erlitou site', nzh='传统都城；常被比定为二里头遗址')
gov('P00009', 'gov.mon.absolute', -2070, -1600, 'true', 'Hereditary kingship in the later tradition; no contemporary evidence', '后世传说中的世袭王权；无同时代证据', 'disputed')
for att, val, role in [('language', 'lang.old_chinese', 'official'), ('religion', 'rel.chinese_folk_religion', 'official')]:
    d.delete_attribute('P00009', att, val, role, reason='unattested for Xia: no contemporary writing or record of a state cult (§7.1 evidence)', source='enwiki')
d.set_attribute('P00009', 'ethnic_group', 'eth.huaxia', 'ruling', certainty='disputed', source='enwiki', note_en='By later tradition', note_zh='据后世传说')
src_attr(d._attr_row('P00009', 'ethnic_group', 'eth.huaxia', 'ruling'), 'enwiki')
# Shang
cap('P00019', 'place.bo_zhengzhou', -1600, -1300, 'circa', 'circa', 'disputed', nen='Zhengzhou Shang City; the Middle Shang capitals (Ao, Xiang, Geng, Bi, Yan) are undated', nzh='郑州商城；中商诸都（隞、相、耿、庇、奄）年代不详')
cap('P00019', 'place.yin', -1300, -1046, 'circa', '', '', 'true', nen="From Pan Geng's move (c. 1300 BCE)", nzh='盘庚迁殷（约前1300年）以后', src='enwiki;xsz2001')
gov('P00019', 'gov.mon.absolute', -1600, -1046, 'true', 'Kingship with the king as chief diviner; allied lords at the periphery', '王兼为主祭与占卜者；外围有方国诸侯')
# Western Zhou
cap('P00043', 'place.haojing', -1046, -771, primary='true', nen='Zongzhou (Feng and Hao)', nzh='宗周（丰镐）')
cap('P00043', 'place.luoyi', -1038, -771, 'circa', role='secondary', nen='Chengzhou, the eastern capital built under King Cheng', nzh='成周，成王时所营东都')
gov('P00043', 'gov.mon.feudal', -1046, -771, 'true', 'Fengjian: royal relatives and allies enfeoffed as hereditary lords', '分封制：王室宗亲与功臣受封为世袭诸侯')
# Eastern Zhou
cap('P00067', 'place.luoyi', -770, -256, primary='true', nen='Wangcheng and Chengzhou at Luoyang', nzh='洛阳之王城与成周')
gov('P00067', 'gov.mon.feudal', -770, -256, 'true', 'Nominal overlord of the Zhou states; the royal domain held through hereditary ministers', '名义上为诸侯共主；王畿由世袭卿士分领')
# Qi
cap('P00045', 'place.yingqiu', -1046, -866, 'circa', '', 'disputed')
cap('P00045', 'place.linzi', -859, -221, primary='true', nen='Bogu was the capital 866–859 BCE', nzh='前866—前859年都薄姑')
cap('P00045', 'place.linzi', -209, QI_END)
gov('P00045', 'gov.mon.feudal', -1046, -481, 'true')
gov('P00045', 'gov.mon.dual', -481, -386, nen='The Tian heads ruled behind dukes of the house of Jiang', nzh='田氏宗主挟姜姓国君执政')
gov('P00045', 'gov.mon.absolute', -386, -221)
gov('P00045', 'gov.mon.absolute', -209, QI_END)
# Jin
cap('P00050', 'place.tang', -1042, -669, 'circa', 'circa', 'disputed', 'true', nen='Tang, later called Yi; moves before 669 BCE are undated', nzh='唐，后称翼；前669年以前之迁徙年代不详')
cap('P00050', 'place.jiang_jin', -669, -585, nen='Jiang, enlarged by Duke Xian', nzh='绛，献公扩建')
cap('P00050', 'place.xintian', -585, -369, nen='Duke Jing moved to Xintian, called New Jiang', nzh='景公迁新田，称新绛')
gov('P00050', 'gov.mon.feudal', -1042, -369, 'true', 'From the 6th century BCE the dukes ruled through, then under, the ministerial lineages', '自前6世纪起，国君倚重并渐受制于卿族')
# Chu
cap('P00044', 'place.danyang_chu', -1030, -680, 'circa', 'circa', 'disputed')
cap('P00044', 'place.ying', -680, -278, 'circa', primary='true')
cap('P00044', 'place.chen_huaiyang', -278, -241)
cap('P00044', 'place.shouchun', -241, -223)
gov('P00044', 'gov.mon.feudal', -1030, -223, 'true', 'Kings ruling with great aristocratic lineages and enfeoffed lords (fengjun); counties in conquered lands', '王与大族、封君共治；于新得之地设县')
if SW['D2'] == 'a':
    cap('P00044', 'place.pengcheng', -208, -206, nen='After Xuyi (208 BCE)', nzh='先都盱眙（前208年）')
    gov('P00044', 'gov.mon.dual', -208, -206, nen='King Huai II with Xiang Liang, then Xiang Yu, holding power', nzh='楚怀王在位，实权先后在项梁、项羽')
# Qin
cap('P00060', 'place.qinyi', -900, -822, 'circa', 'circa', 'disputed')
cap('P00060', 'place.xiquanqiu', -822, -762, 'circa', 'circa', 'disputed')
cap('P00060', 'place.qianwei', -762, -714)
cap('P00060', 'place.pingyang_qin', -714, -677)
cap('P00060', 'place.yong', -677, -383, primary='true')
cap('P00060', 'place.yueyang', -383, -350)
cap('P00060', 'place.xianyang', -350, -206)
gov('P00060', 'gov.mon.feudal', -900, -356, 'true')
gov('P00060', 'gov.mon.absolute', -356, -206, nen="Centralised bureaucratic monarchy from Shang Yang's reforms", nzh='商鞅变法后为中央集权官僚君主制')
d.delete_attribute('P00060', 'ideology', 'ideo.legalism', 'official', '-221', reason='re-dated from Shang Yang\'s reforms', source=W)
d.add_attribute('P00060', 'ideology', 'ideo.legalism', 'official', start=-356, end=-206, is_primary='true', source=W,
                note_en="Adopted with Shang Yang's reforms (356 BCE)", note_zh='随商鞅变法（前356年）确立')
d.set_attribute('P00060', 'religion', 'rel.chinese_folk_religion', 'official', '-900', end=-206, source=W, reason='the state cults continued under the empire')
for pid in PH:                         # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group') and not r['source']:
            src_attr(r, 'enwiki')
# present-day codes: CHN confirmed for all eight (Cliopatria x Natural Earth: all territory in China) - no change

# ------------------------------------------------------------------ 6. relations: Zhou suzerainty (D5)
if SW['D5'] == 'a':
    NOTE = ('Nominal suzerainty of the Zhou king over an enfeoffed state (I1 not breached)', '周王对受封诸侯之名义宗主权（未违I1）')
    for pid, s, wz_end, ez_end, why_en, why_zh in [
            ('P00045', -1046, -771, -334, 'until King Wei took the title king (334 BCE)', '至齐威王称王（前334年）'),
            ('P00050', -1042, -771, -369, 'until the end of Jin', '至晋亡'),
            ('P00044', -1030, -771, -704, 'until Xiong Tong took the title king (704 BCE)', '至熊通称王（前704年）'),
            ('P00060', -900, -771, -325, 'until King Huiwen took the title king (325 BCE)', '至秦惠文王称王（前325年）')]:
        d.add_relation(pid, 'P00043', 'vassal_of', start=s, end=wz_end, source=W, note_en=NOTE[0], note_zh=NOTE[1])
        if ez_end <= -770:
            d.add_relation(pid, 'P00067', 'vassal_of', start=-770, end=ez_end, source=W, note_en=f'{NOTE[0]}, {why_en}', note_zh=f'{NOTE[1]}，{why_zh}')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def meas(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    a, p = f'{float(a):g}', f'{float(p):g}'          # canonical number form (export round trip)
    d.set_measure(sid, area_kkm2=a, area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=p, population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;seshat;taagepera1978b')
LEG = {r['scope_id']: r for r in d.t['measures'] if r['scope_id'] in PH}
def dens(pid, sid, a, ay, am, asrc, acert, nen, nzh):
    """Zhou states: population derived at DENS persons/km2 (D8a), or the legacy polity value copied (D8b)."""
    if SW['D8'] == 'a':
        p = round(a * DENS / 1000, 2)
        meas(sid, a, ay, am, asrc, acert, p, ay, 'derived', 'seshat;cliopatria', 'disputed',
             nen + f' Population derived: {a:g} thousand km² × {DENS}/km² (density of Seshat\'s Qin empire, 40 M on 2.43 M km², and Western Zhou, 13.5 M on 0.85 M km²) = {p:g} M.',
             nzh + f'人口为推算：{a:g}千平方公里×每平方公里{DENS}人（据Seshat秦帝国4000万人/243万平方公里与西周1350万人/85万平方公里之密度）＝{p:g}百万。')
    else:
        p = LEG[pid]['population_m']
        d.set_measure(sid, area_kkm2=a, area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                      population_m=p, population_method='legacy', note_en=nen, note_zh=nzh, source='cliopatria;seshat')
CL = 'Cliopatria (gis): the largest snapshot area in the phase.'
CLZ = 'Cliopatria（gis）：本阶段最大快照面积。'
x = PH['P00009']
meas(x[0], 230, -1800, 'derived', 'taagepera1978b;seshat', 'disputed', 1.2, -1800, 'derived', 'seshat;taagepera1978b', 'disputed',
     'Area: median of Taagepera (0.45 M km², 1800 BCE) and Seshat\'s Erlitou (10–20 thousand km²). Population: 230 thousand km² × 5/km² (density of Seshat\'s Late Shang) = 1.2 M.',
     '面积：Taagepera（前1800年，45万平方公里）与Seshat二里头（1—2万平方公里）之中位数。人口：23万平方公里×每平方公里5人（Seshat晚商密度）＝120万。')
x = PH['P00019']
meas(x[0], 430, -1300, 'derived', 'taagepera1978b;cliopatria', 'disputed', 2.2, -1300, 'derived', 'seshat;taagepera1978b', 'disputed',
     'Area: median of Taagepera (0.7 M km², 1300 BCE) and Cliopatria (154 thousand km²). Population: 430 thousand km² × 5/km² (Seshat\'s Late Shang density) = 2.2 M.',
     '面积：Taagepera（前1300年，70万平方公里）与Cliopatria（15.4万平方公里）之中位数。人口：43万平方公里×每平方公里5人（Seshat晚商密度）＝220万。')
if SW['D4'] == 'a':
    meas(x[1], 700, -1122, 'derived', 'taagepera1978b;cliopatria;seshat', 'disputed', 5.0, -1046, 'published', 'seshat', 'probable',
         'Area: median of Taagepera (1.25 M km², 1122 BCE) and Cliopatria (154 thousand km²); Seshat\'s 1.16 M km² (1150 BCE, Chase-Dunn) follows Taagepera and is counted once. Range 0.15–1.25 M km². Population: Seshat (Liu 2005; McEvedy & Jones 1978).',
         '面积：Taagepera（前1122年，125万平方公里）与Cliopatria（15.4万平方公里）之中位数；Seshat之116万平方公里（前1150年，Chase-Dunn）源自Taagepera，只计一次。范围15—125万平方公里。人口：Seshat。')
else:
    meas(x[1], 1250, -1122, 'published', 'taagepera1978b', 'disputed', 5.0, -1046, 'published', 'seshat', 'probable',
         'Area: Taagepera 1978 (1.25 ± 0.15 M km², 1122 BCE); Seshat 1.16 M km² (1150 BCE) agrees; Cliopatria maps only 154 thousand km². Population: Seshat.',
         '面积：Taagepera 1978（前1122年，125±15万平方公里）；Seshat 116万平方公里（前1150年）相符；Cliopatria仅绘15.4万平方公里。人口：Seshat。')
x = PH['P00043']
meas(x[0], 620, -1000, 'derived', 'taagepera1978b;cliopatria', 'probable', 10.5, -1000, 'published', 'seshat', 'probable',
     'Area: median of Taagepera (0.55 M km², 1050 BCE) and Cliopatria (700 thousand km², 1000 BCE). Population: Seshat 9–12 M (1045–957 BCE), midpoint.',
     '面积：Taagepera（前1050年，55万平方公里）与Cliopatria（前1000年，70万平方公里）之中位数。人口：Seshat 900—1200万（前1045—前957年），取中值。')
meas(x[1], 780, -900, 'derived', 'cliopatria;seshat', 'probable', 13.5, -900, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (700 thousand km²) and Seshat (850 thousand km², 900 BCE). Population: Seshat 13.5 M (956–795 BCE).',
     '面积：Cliopatria（70万平方公里）与Seshat（前900年，85万平方公里）之中位数。人口：Seshat 1350万（前956—前795年）。')
meas(x[2], 700, -800, 'derived', 'taagepera1978b;cliopatria;seshat', 'probable', 13.5, -850, 'published', 'seshat', 'probable',
     'Area: median of Taagepera (0.25 M km², 800 BCE), Cliopatria (700 thousand km²) and Seshat (850 thousand km²). Population: Seshat 13.5 M (956–795 BCE).',
     '面积：Taagepera（前800年，25万平方公里）、Cliopatria（70万平方公里）与Seshat（85万平方公里）之中位数。人口：Seshat 1350万。')
x = PH['P00067']
dens('P00067', x[0], 80, -770, 'derived', 'taagepera1978b;cliopatria', 'disputed',
     'Area: median of Taagepera (0.15 M km², 770 BCE) and Cliopatria\'s royal domain (9.7 thousand km², labelled "Later Zhou").', '面积：Taagepera（前770年，15万平方公里）与Cliopatria王畿（0.97万平方公里，误标为“后周”）之中位数。')
dens('P00067', x[1], 30, -600, 'derived', 'taagepera1978b;cliopatria', 'disputed',
     'Area: median of Taagepera (0.05 M km², 600 BCE) and Cliopatria (9.7 thousand km²).', '面积：Taagepera（前600年，5万平方公里）与Cliopatria（0.97万平方公里）之中位数。')
dens('P00067', x[2], 9.7, -500, 'gis', 'cliopatria', 'probable', CL, CLZ)
dens('P00067', x[3], 6.3, -403, 'gis', 'cliopatria', 'probable', CL, CLZ)
x = PH['P00045']
for i, (a, y) in enumerate([(103, -750), (103, -685), (103, -643), (86.9, -547), (120, -404), (130, -284), (130, -284), (60.2, -206)]):
    dens('P00045', x[i], a, y, 'gis', 'cliopatria', 'probable', CL + (' Cliopatria\'s first snapshot is 750 BCE.' if i == 0 else ''),
         CLZ + ('Cliopatria最早快照为前750年。' if i == 0 else ''))
x = PH['P00050']
for i, (a, y) in enumerate([(137, -750), (137, -745), (137, -678), (156, -550), (153, -497), (153, -453)]):
    if i == 3:
        dens('P00050', x[i], a, y, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (153 thousand km², 550 BCE) and Seshat (160 thousand km²).',
             '面积：Cliopatria（前550年，15.3万平方公里）与Seshat（16万平方公里）之中位数。')
    else:
        dens('P00050', x[i], a, y, 'gis', 'cliopatria', 'probable', CL, CLZ)
dens('P00050', x[6], 5, -400, 'estimate', 'cliopatria', 'disputed', 'Estimate: the remainder around Quwo and Jiang, a small part of the 153 thousand km² that Cliopatria maps to 405 BCE.',
     '估计：曲沃、绛一带之残余，仅为Cliopatria至前405年所绘15.3万平方公里之一小部分。')
x = PH['P00044']
chu = [(207, -704, 'derived', 'cliopatria;seshat', 'disputed', 'Area: median of Cliopatria (353 thousand km², 750 BCE) and Seshat (50–70 thousand km², 700 BCE).',
        '面积：Cliopatria（前750年，35.3万平方公里）与Seshat（前700年，5—7万平方公里）之中位数。'),
       (207, -700, 'derived', 'cliopatria;seshat', 'disputed', 'Area: median of Cliopatria (353 thousand km²) and Seshat (50–70 thousand km², 700 BCE).',
        '面积：Cliopatria（35.3万平方公里）与Seshat（前700年，5—7万平方公里）之中位数。'),
       (362, -600, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (353 thousand km²) and Seshat (370 thousand km², 600 BCE).',
        '面积：Cliopatria（35.3万平方公里）与Seshat（前600年，37万平方公里）之中位数。'),
       (390, -404, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (390 thousand km², 404 BCE) and Seshat (200–300 thousand km², 500 BCE; 460 thousand km² for the Warring States).',
        '面积：Cliopatria（前404年，39万平方公里）与Seshat（前500年，20—30万平方公里；战国时期46万平方公里）之中位数。'),
       (525, -284, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (589 thousand km², 284 BCE) and Seshat (460 thousand km²).',
        '面积：Cliopatria（前284年，58.9万平方公里）与Seshat（46万平方公里）之中位数。'),
       (525, -278, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (589 thousand km² in the shared year 278 BCE) and Seshat (460 thousand km²).',
        '面积：Cliopatria（共有年份前278年，58.9万平方公里）与Seshat（46万平方公里）之中位数。')]
for i, row in enumerate(chu):
    dens('P00044', x[i], *row)
if SW['D2'] == 'a':
    dens('P00044', x[6], 201, -208, 'gis', 'cliopatria', 'probable', 'Cliopatria (gis): its "Western Chu" snapshot for 208–207 BCE, the Chu of King Huai II.',
         'Cliopatria（gis）：其前208—前207年之“西楚”快照，即楚怀王之楚。')
x = PH['P00060']
dens('P00060', x[0], 20, -800, 'estimate', 'cliopatria', 'disputed', 'Estimate: smaller than the 56 thousand km² that Cliopatria maps in 750 BCE.', '估计：小于Cliopatria前750年所绘5.6万平方公里。')
for i, (a, y) in enumerate([(56.5, -750), (56.5, -659), (56.5, -620), (46.4, -384), (90.2, -326)], start=1):
    dens('P00060', x[i], a, y, 'gis', 'cliopatria', 'probable', CL, CLZ)
dens('P00060', x[6], 1750, -230, 'derived', 'cliopatria;seshat', 'probable', 'Area: median of Cliopatria (1.52 M km², 222–219 BCE) and Seshat (1.97 M km², 230 BCE).',
     '面积：Cliopatria（前222—前219年，152万平方公里）与Seshat（前230年，197万平方公里）之中位数。')
meas(x[7], 2280, -210, 'derived', 'cliopatria;seshat', 'probable', 40, -207, 'published', 'seshat', 'probable',
     'Area: median of Cliopatria (2.13 M km², 210 BCE) and Seshat (2.43 M km², 210 BCE); Taagepera\'s 2.3 M km² (220 BCE, via enwiki) agrees. Population: Seshat 40 M (207 BCE); popular estimates of 20–30 M are not sourced.',
     '面积：Cliopatria（前210年，213万平方公里）与Seshat（前210年，243万平方公里）之中位数；Taagepera之230万平方公里（前220年，据英文维基）相符。人口：Seshat 4000万（前207年）。')
for pid in PH:                                  # the polity rows retire once every phase has its own (§7b D9)
    if pid in LEG:
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;seshat')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
ev('Battle of Mingtiao', '鸣条之战', 'evt.battle', -1600, -1600, [('P00009', 'party', 'end'), ('P00019', 'party', 'start')],
   'By tradition, Tang of Shang defeated Jie, the last Xia king; the Shang dynasty replaced the Xia.', '据传商汤击败夏桀，商取代夏。',
   start_precision='circa', certainty='probable')
ev('Battle of Muye', '牧野之战', 'evt.battle', -1046, -1046, [('P00019', 'party', 'end'), ('P00043', 'party', 'start')],
   'King Wu of Zhou defeated Di Xin, the last Shang king, who killed himself; the Zhou replaced the Shang.', '周武王击败商纣王，纣自焚而死，周取代商。',
   src='enwiki;xsz2001')
ev('Rebellion of the Three Guards', '三监之乱', 'evt.revolt', -1042, -1039, [('P00043', 'party')],
   'The king\'s brothers set to guard the Shang heartland rose with Wu Geng; the Duke of Zhou crushed them and enfeoffed new eastern states.',
   '受命监殷之王弟与武庚叛乱；周公平定之，并分封东方诸侯。')
ev('Gonghe Regency', '共和行政', 'evt.revolt', -841, -828, [('P00043', 'party')],
   'A rising in the capital drove out King Li; a regency governed until King Xuan (828 BCE). 841 BCE is the first securely dated year of Chinese history.',
   '国人暴动逐厉王，共和执政至宣王即位（前828年）。前841年为中国历史确切纪年之始。')
ev('Quanrong sack of Haojing', '犬戎攻破镐京', 'evt.invasion', -771, -771, [('P00043', 'party', 'end')],
   'The Quanrong, allied with the Marquis of Shen, sacked Haojing and killed King You; the court moved east to Luoyi.', '犬戎与申侯联兵攻破镐京，杀幽王；王室东迁雒邑。')
ev('Battle of Xuge', '繻葛之战', 'evt.battle', -707, -707, [('P00067', 'party', 'phase'), ('P00065', 'party')],
   'Duke Zhuang of Zheng defeated the royal army of King Huan; the Zhou king never again led an army against a vassal.', '郑庄公击败周桓王所率王师；此后周王再未亲征诸侯。')
ev('Rebellion of Prince Zhao', '王子朝之乱', 'evt.succession', -520, -516, [('P00067', 'party', 'phase')],
   'Prince Zhao fought King Jing (Gai) for the throne; Jin restored King Jing and Zhao fled to Chu with the royal archives.', '王子朝与周敬王争位；晋助敬王复位，王子朝携周室典籍奔楚。', src='zhwiki;enwiki')
ev('Partition of Jin', '三家分晋', 'evt.partition', -403, -403,
   [('P00067', 'party', 'phase'), ('P00050', 'affected', 'phase'), ('P00094', 'party', 'start'), ('P00095', 'party', 'start'), ('P00096', 'party', 'start')],
   'King Weilie of Zhou recognised the heads of the Han, Zhao and Wei lineages as marquises, completing the division of Jin begun at Jinyang (453 BCE).',
   '周威烈王册命韩、赵、魏三家为诸侯，完成自晋阳之战（前453年）开始的晋国分裂。')
ev('Qin annexation of the Zhou royal domain', '秦灭西周', 'evt.annexation', -256, -256, [('P00067', 'affected', 'end'), ('P00060', 'party')],
   'Qin took the duchy of Western Zhou and King Nan died; the Eastern Zhou remnant fell in 249 BCE.', '秦取西周公国，周赧王卒；东周残余于前249年亡。')
ev('Quwo–Yi civil war', '曲沃代翼', 'evt.civil_war', -745, -678, [('P00050', 'party', 'phase')],
   'The cadet line enfeoffed at Quwo fought the senior line at Yi for 67 years; Duke Wu of Quwo took Jin and was recognised by the king.', '分封于曲沃之小宗与翼城大宗相争67年；曲沃武公并晋并获周王承认。', src='zhwiki;enwiki')
ev('Battle of Chengpu', '城濮之战', 'evt.battle', -632, -632, [('P00050', 'party'), ('P00044', 'party')],
   'Duke Wen of Jin defeated Chu and was confirmed as hegemon of the Zhou states.', '晋文公击败楚军，确立其诸侯霸主地位。')
ev('War of the Fan and Zhonghang lineages', '范氏、中行氏之乱', 'evt.civil_war', -497, -490, [('P00050', 'party', 'phase')],
   'The Zhao, Han, Wei and Zhi lineages destroyed the Fan and Zhonghang; four lineages remained to dominate Jin.', '赵、韩、魏、智四家灭范氏、中行氏，晋国政归四卿。', src='zhwiki;enwiki')
ev('Battle of Jinyang', '晋阳之战', 'evt.battle', -453, -453, [('P00050', 'party', 'phase')],
   'Besieged at Jinyang, the Zhao lineage turned the Han and Wei against the Zhi and destroyed it; the three families divided Jin.', '赵氏被围于晋阳，联合韩、魏反灭智氏，三家瓜分晋国。')
ev('Usurpation of Qi by Tian', '田氏代齐', 'evt.coup', -481, -386, [('P00045', 'party', 'phase')],
   'Tian Heng killed Duke Jian (481 BCE); his descendants ruled behind the Jiang dukes until the king recognised Tian He as duke (386 BCE).', '田恒弑齐简公（前481年）；其后人挟姜姓国君执政，至前386年周王立田和为诸侯。')
ev('Battle of Maling', '马陵之战', 'evt.battle', -342, -342, [('P00045', 'party'), ('P00096', 'party')],
   'Sun Bin led Qi to destroy the Wei army under Pang Juan, ending Wei\'s dominance.', '孙膑率齐军全歼庞涓所率魏军，魏国霸势告终。')
ev('Battle of Jixi', '济西之战', 'evt.battle', -284, -284, [('P00045', 'party', 'phase'), ('P00048', 'party'), ('P00060', 'party')],
   'A coalition led by Yue Yi of Yan crushed Qi; Yan held all but Ju and Jimo until Tian Dan\'s counter-attack (279 BCE).', '燕将乐毅率联军大败齐军；燕据齐地，仅莒与即墨未下，至前279年田单反攻复国。')
ev('Tian Dan\'s restoration of Qi', '田儋复齐', 'evt.restoration', -209, -209, [('P00045', 'party', 'start')],
   'Tian Dan, of the former royal house, killed the Qin magistrate of Di and proclaimed himself King of Qi.', '齐故王族田儋杀狄县令，自立为齐王。', src='enwiki;zhwiki')
ev('Battle of Wei River', '潍水之战', 'evt.battle', -204, -203, [('P00045', 'party', 'end' if SW['D1'] == 'a' else ''), ('P00121', 'party'), ('P00124', 'party')],
   'Han Xin, for Liu Bang, destroyed the Qi and Western Chu armies and captured King Tian Guang; Han Xin became King of Qi.', '韩信为刘邦大破齐楚联军，俘齐王田广，自立为齐王。')
ev('Battle of Bi', '邲之战', 'evt.battle', -597, -597, [('P00044', 'party'), ('P00050', 'party')],
   'King Zhuang of Chu defeated Jin and became hegemon of the Zhou states.', '楚庄王击败晋军，称霸诸侯。')
ev('Battle of Boju', '柏举之战', 'evt.battle', -506, -506, [('P00044', 'party', 'phase'), ('P00039', 'party')],
   'Wu, led by Sun Tzu and Wu Zixu, routed Chu and took its capital Ying; Qin\'s help let King Zhao return.', '吴军在孙武、伍子胥率领下大败楚军，攻入郢都；楚昭王借秦援复国。')
ev('Battle of Yan–Ying', '鄢郢之战', 'evt.battle', -279, -278, [('P00044', 'party', 'phase'), ('P00060', 'party')],
   'Bai Qi of Qin took Yan and then Ying; Chu moved its capital to Chen and lost the middle Yangtze.', '秦将白起拔鄢、郢；楚迁都于陈，失长江中游之地。')
ev("Qin's wars of unification", '秦灭六国之战', 'evt.unification', -230, -221,
   [('P00060', 'party', 'phase'), ('P00044', 'affected', 'end'), ('P00045', 'affected', 'end'), ('P00094', 'affected', 'end'),
    ('P00095', 'affected', 'end'), ('P00096', 'affected', 'end'), ('P00048', 'affected', 'end')],
   'Qin conquered Han (230), Zhao (228), Wei (225), Chu (223), Yan (222) and Qi (221 BCE), and King Zheng took the title of emperor.', '秦先后灭韩（前230年）、赵（前228年）、魏（前225年）、楚（前223年）、燕（前222年）、齐（前221年），秦王政称皇帝。')
if SW['D2'] == 'a':
    ev('Enthronement of King Huai II', '楚怀王熊心即位', 'evt.restoration', -208, -208, [('P00044', 'party', 'start')],
       'Xiang Liang found Xiong Xin, a grandson of King Huai, living as a shepherd and enthroned him as King Huai of Chu.', '项梁访得为人牧羊的楚怀王之孙熊心，立为楚怀王。', src='enwiki;zhwiki')
    ev('Eighteen Kingdoms', '十八路诸侯', 'evt.partition', -206, -206, [('P00044', 'affected', 'end'), ('P00121', 'party', 'start')],
       'Xiang Yu divided the former Qin realm among eighteen kings, made King Huai II the titular Emperor Yi and took the title Hegemon-King of Western Chu.',
       '项羽分封十八诸侯王，尊楚怀王为义帝，自立为西楚霸王。')
    ev('Battle of Julu', '巨鹿之战', 'evt.battle', -207, -207, [('P00044', 'party'), ('P00060', 'party')],
       'Xiang Yu, commanding Chu\'s army, destroyed the main Qin army besieging Julu.', '项羽统楚军于巨鹿大破围城之秦军主力。')
ev("Shang Yang's reforms", '商鞅变法', 'evt.reform', -356, -338, [('P00060', 'party', 'phase')],
   'Shang Yang introduced Legalist law, mutual responsibility, merit ranks and counties under Duke Xiao.', '商鞅于秦孝公时推行法家律令、连坐、军功爵与县制。', src='zhwiki;enwiki')
ev("Qin's conquest of Ba and Shu", '秦灭巴蜀', 'evt.invasion', -316, -316, [('P00060', 'party', 'phase')],
   'Qin conquered the Sichuan basin, gaining a granary and a route against Chu.', '秦征服四川盆地，得粮仓及伐楚之通道。')
ev('Battle of Changping', '长平之战', 'evt.battle', -260, -260, [('P00060', 'party'), ('P00095', 'party')],
   'Bai Qi destroyed the Zhao army; the surrendered soldiers were massacred.', '白起全歼赵军，降卒遭坑杀。')
ev('Burning of books and burying of scholars', '焚书坑儒', 'evt.religious', -213, -212, [('P00060', 'party')],
   'Li Si had books outside Qin records and practical works burned; scholars were executed the next year.', '李斯奏请焚毁秦记以外史书及非实用之书；次年坑杀儒生方士。')
ev('Dazexiang uprising', '大泽乡起义', 'evt.revolt', -209, -209, [('P00060', 'party')],
   'Conscripts led by Chen Sheng and Wu Guang rose against Qin, setting off risings across the former states.', '陈胜、吴广率戍卒反秦，引发各地起事。')
ev('Surrender of Ziying', '子婴出降', 'evt.invasion', -206, -206, [('P00060', 'party', 'end'), ('P00124', 'party')],
   'Ziying, the last Qin ruler, surrendered to Liu Bang at Zhidao; Xiang Yu later killed him.', '秦王子婴于轵道降刘邦，后为项羽所杀。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested before the empire -> placeholder

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a; S86 findings)
for pid, name, rel, qid, nen, nzh in [
        ('P00019', 'Shang Dynasty', 'same', 'Q128938', 'One shape for all three snapshots (1600–1001 BCE)', '三个快照形状相同（前1600—前1001年）'),
        ('P00043', 'Zhou Dynasty', 'same', 'Q35216', 'Snapshots 1000–751 BCE only', '仅有前1000—前751年快照'),
        ('P00067', 'Later Zhou', 'part', 'Q1154556', 'Cliopatria labels the Eastern Zhou royal domain (750–257 BCE) "Later Zhou" and uses the same entity for the Later Zhou of 951–960; only the BCE features match',
         'Cliopatria将东周王畿（前750—前257年）标为“后周”，并与951—960年之后周共用一个实体；仅公元前部分对应'),
        ('P00045', 'Qi', 'same', 'Q1143524', 'Snapshots from 750 BCE; the 206–204 BCE feature is the restored kingdom', '快照始于前750年；前206—前204年为复国之齐'),
        ('P00050', 'Jin', 'same', 'Q6201794', 'Snapshots 750–405 BCE (to the partition)', '快照为前750—前405年（至三家分晋）'),
        ('P00044', 'Chu', 'same', 'Q504759', 'Snapshots 750–224 BCE', '快照为前750—前224年'),
        ('P00060', 'Qin', 'contains', 'Q1471995', 'The state, 750–219 BCE', '秦国，前750—前219年'),
        ('P00060', 'Qin Dynasty', 'contains', 'Q7183', 'The empire, 218–209 BCE', '秦朝，前218—前209年'),
        ('P00060', 'Zhai', 'contains', 'Q7183', 'Only the 208–207 BCE feature (1.63 M km²) is the Qin remnant, mislabelled; the 206–204 BCE feature is Dong Yi\'s Zhai (excluded, X-list)',
         '仅前208—前207年之特征（163万平方公里）为误标之秦残余；前206—前204年为董翳之翟（已排除）')]:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared:
#     #1 Western Han, #6 Western Qin, #14 Old Kingdom Egypt). Duration/Area/Population computed by set_rating.
LE, LZ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
RAT = {}
RAT['P00009'] = [dict(
    econ=G('C', LE + 'Erlitou shows bronze and turquoise workshops serving a single palace centre.', LZ + '二里头有铜器与绿松石作坊，服务于单一宫殿中心。'),
    mil=G('C', LE + 'bronze weapons at Erlitou, but no campaigns are attested in contemporary sources.', LZ + '二里头出土青铜兵器，但无同时代征战记载。'),
    cult=G('C', LE + 'Erlitou palace foundations and early bronze ritual vessels; no writing.', LZ + '二里头宫殿基址与早期青铜礼器；无文字。'),
    tech=G('C', LE + 'the earliest piece-mould bronze vessels in China come from Erlitou.', LZ + '中国最早的范铸青铜容器出自二里头。'),
    gov=G('C', LE + 'a palace centre with walled enclosures; rule known only from later tradition.', LZ + '有宫城与围墙的中心；统治方式仅见后世传说。'),
    soc=G('C', LE + 'ordinary for early Bronze Age states.', LZ + '早期青铜时代国家一般水平。'))]
RAT['P00019'] = [dict(
    econ=G('B', 'Zhengzhou\'s walled city and bronze foundries drew copper and tin from the Yangtze, reaching Panlongcheng.', '郑州商城与铸铜作坊取铜锡于长江流域，远及盘龙城。'),
    mil=G('B', 'Erligang expansion planted outposts from the Yellow River to Panlongcheng on the Yangtze.', '二里岗文化扩张，据点自黄河延至长江边的盘龙城。'),
    cult=G('B', 'The Erligang bronze style spread across north and central China.', '二里岗青铜风格遍及华北与华中。'),
    tech=G('B', 'Large-scale piece-mould bronze casting at Zhengzhou, such as the great square ding.', '郑州大规模范铸青铜器，如大方鼎。'),
    gov=G('C', 'No administrative writing survives; rule ran through royal lineages and allied centres.', '未见行政文字；统治依靠王族宗族与结盟据点。'),
    soc=G('C', LE + 'ordinary for Bronze Age states; human sacrifice at foundations.', LZ + '青铜时代国家一般水平；奠基用人牲。')),
  dict(
    econ=G('B', 'Yinxu workshops cast bronze on an industrial scale; cowries and jade reached Anyang from afar.', '殷墟作坊以工业规模铸铜；海贝与玉料远道输入安阳。'),
    mil=G('B', 'Wu Ding\'s campaigns against the Guifang and Tufang, with chariots from about 1200 BCE.', '武丁征伐鬼方、土方，约前1200年起使用战车。'),
    cult=G('A', 'The oracle-bone script is the direct ancestor of the Chinese script used across East Asia.', '甲骨文为东亚通用汉字之直接源头。'),
    tech=G('B', 'Bronze casting such as the Houmuwu ding, at 832 kg among the heaviest of its age.', '后母戊鼎重832公斤，为当时最重青铜器之一。'),
    gov=G('B', 'Oracle bones record diviners, officials and royal orders to dependent lords, but power rested on the king.', '卜辞记载贞人、官员及对方国诸侯之王令，但权力系于商王。'),
    soc=G('C', 'Mass human sacrifice at the royal tombs of Anyang.', '安阳王陵大规模人殉人牲。'))]
RAT['P00043'] = [dict(
    econ=G('C', 'An agrarian economy redistributed through enfeoffment; bronze production continued Shang practice.', '以分封进行再分配的农业经济；铸铜沿袭商制。'),
    mil=G('A', 'Conquered Shang, crushed the Three Guards and planted garrison states across the North China plain.', '克商、平三监，于华北平原广建屏藩封国。'),
    cult=G('A', 'The Mandate of Heaven and Zhou ritual became founding ideas of Chinese political culture.', '天命观与周礼成为中国政治文化之奠基观念。'),
    tech=G('C', 'Adopted Shang bronze casting and chariots without major advances.', '沿用商代铸铜与战车技术，无重大进步。'),
    gov=G('B', 'The fengjian network of hereditary lords; royal officials but wide local autonomy.', '世袭诸侯之分封网络；有王官，但地方自主甚大。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'Land transactions recorded on bronzes (Qiu Wei vessels), within an ordinary agrarian economy.', '裘卫诸器记土地交易，属一般农业经济。'),
    mil=G('B', 'King Zhao died on the southern campaign; Mu and his successors held the western and southern fronts.', '昭王南征而没；穆王及其后诸王守住西南边境。'),
    cult=G('A', 'Ritual reform standardised bronze sets and the Odes; inscriptions reached their classic form.', '礼制改革规范青铜礼器组合与诗乐；金文达于成熟。'),
    tech=G('C', 'The standard bronze technology of its time and region.', '同时代本区域通行之青铜技术。'),
    gov=G('B', 'Appointment inscriptions (ceming) show offices and titles granted at court ceremonies.', '册命金文显示官职由宫廷典礼授予。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'Ordinary agrarian economy strained by frontier wars.', '一般农业经济，受边境战争拖累。'),
    mil=G('C', 'Repeated wars with the Xianyun; Haojing fell to the Quanrong in 771 BCE.', '屡与猃狁交战；前771年镐京为犬戎所破。'),
    cult=G('B', 'Long inscriptions such as the Mao Gong ding and many Odes date from this phase.', '毛公鼎等长篇金文与诸多诗篇出自此期。'),
    tech=G('C', 'The standard bronze technology of its time and region.', '同时代本区域通行之青铜技术。'),
    gov=G('C', 'King Li was expelled (842 BCE) and a regency ruled; royal authority over the lords weakened.', '厉王被逐（前842年），共和执政；王室对诸侯控制减弱。'),
    soc=G('C', 'The rising in the capital against King Li reflects hardship under his rule.', '国人暴动反映厉王统治下之民困。'))]
D_EZ = 'Depended on the hegemons and neighbours for protection; no army of its own of note.'
D_EZZ = '依赖霸主与邻国保护；无可称之军力。'
RAT['P00067'] = [dict(
    econ=G('C', 'A small royal domain around Luoyang living from its own lands.', '洛阳周边狭小王畿，赖自有土地为生。'),
    mil=G('C', 'Still fielded a royal army against Zheng, defeated at Xuge (707 BCE).', '尚能出王师伐郑，于繻葛败北（前707年）。'),
    cult=G('B', 'The royal court remained the ritual centre that legitimised the Zhou states.', '王室仍为认可诸侯合法性之礼制中心。'),
    tech=G('C', 'The standard technology of the Zhou states.', '诸侯通行技术。'),
    gov=G('C', 'Hereditary ministers held the domain; the king had little authority over the states.', '世袭卿士分领王畿；周王对诸侯几无号令之权。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'An ordinary agrarian domain, shrinking through grants to nobles.', '一般农业王畿，因赏赐卿士而日削。'),
    mil=G('D', D_EZ, D_EZZ),
    cult=G('B', 'Hegemons sought royal sanction; the court kept the Zhou ritual and archives.', '霸主求王室认可；王室保存周礼与典籍。'),
    tech=G('C', 'The standard technology of the Zhou states.', '诸侯通行技术。'),
    gov=G('C', 'Two usurpations (675 and 636 BCE) were reversed only with outside help.', '两次篡位（前675、前636年）均赖外援平定。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'A domain of under ten thousand square kilometres.', '王畿不足一万平方公里。'),
    mil=G('D', D_EZ, D_EZZ),
    cult=G('C', 'Prince Zhao carried the royal archives to Chu; the court lost its role as a centre of learning.', '王子朝携典籍奔楚；王室失去学术中心地位。'),
    tech=G('C', 'The standard technology of the Zhou states.', '诸侯通行技术。'),
    gov=G('D', 'Succession wars (520–516 BCE) and three kings in 441 BCE.', '王位之争（前520—前516年），前441年一年三王。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'A domain of a few thousand square kilometres.', '王畿仅数千平方公里。'),
    mil=G('D', D_EZ, D_EZZ),
    cult=G('C', 'The Hundred Schools flourished in the states, not at the Zhou court.', '诸子百家兴于列国，而非周室。'),
    tech=G('C', 'The standard technology of the Zhou states.', '诸侯通行技术。'),
    gov=G('D', 'The domain split into the rival duchies of Western and Eastern Zhou (367 BCE).', '王畿分裂为对立之西周、东周二公国（前367年）。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。'))]
CQ = G('C', 'The standard technology of the Zhou states.', '诸侯通行技术。')
RAT['P00045'] = [dict(
    econ=G('B', 'Fishing and sea salt on the Shandong coast made Qi a prosperous coastal state.', '山东沿海之渔盐使齐成为富庶滨海之国。'),
    mil=G('C', LE + 'held its coast against the Lai and other Yi peoples.', LZ + '在沿海抵御莱夷等东夷。'),
    cult=G('C', LE + 'Zhou bronze culture with local Dongyi elements.', LZ + '周代青铜文化兼有东夷地方因素。'),
    tech=CQ,
    gov=G('C', LE + 'a hereditary fief governed through ducal kin.', LZ + '依靠公族治理之世袭封国。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('A', 'Guan Zhong\'s salt and iron monopolies and price management made Qi the richest Zhou state.', '管仲盐铁官营与轻重之术使齐成为诸侯中最富者。'),
    mil=G('B', 'First hegemon: led the Zhou states against the Rong and Di and checked Chu at Shaoling (656 BCE).', '首霸：率诸侯攘戎狄，于召陵（前656年）遏楚。'),
    cult=G('C', 'The Guanzi carries his name but was compiled centuries later.', '《管子》托名管仲，实成书于数百年后。'),
    tech=CQ,
    gov=G('A', 'Guan Zhong reorganised Qi into fixed districts with officials, levies and military units.', '管仲将齐划为定额乡里，设官、征赋、编军。'),
    soc=G('B', 'State granaries and price stabilisation under Guan Zhong.', '管仲设仓廪、平准物价。')),
  dict(
    econ=G('B', 'Salt, fisheries and Linzi\'s markets kept Qi prosperous.', '渔盐与临淄市场使齐保持富庶。'),
    mil=G('C', 'Defeated by Jin at An (589 BCE) and overshadowed by Jin\'s hegemony.', '鞌之战（前589年）败于晋，屈居晋霸之下。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('C', 'Succession wars among Duke Huan\'s sons and the regicide by Cui Zhu (548 BCE).', '桓公诸子争立，崔杼弑君（前548年）。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Linzi was among the largest cities of the Zhou world.', '临淄为周代世界最大城市之一。'),
    mil=G('C', 'Held its ground but led no lasting coalition.', '守土而未能长期主盟。'),
    cult=G('C', 'Yan Ying\'s court; Confucius visited Qi, but the main schools arose elsewhere.', '晏婴辅政；孔子曾适齐，但主要学派兴于他处。'),
    tech=CQ,
    gov=G('C', 'Great lineages such as the Tian built private followings at the duke\'s expense.', '田氏等大族损公室以收私恩。'),
    soc=G('C', 'Heavy levies under Duke Jing, criticised by Yan Ying.', '景公赋敛沉重，晏婴屡谏。')),
  dict(
    econ=G('B', 'Commerce and salt continued under Tian rule.', '田氏执政下商业与盐业持续。'),
    mil=G('C', 'Campaigns against Lu and Wei without lasting gains.', '伐鲁、卫而无持久收获。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('C', 'Power held by the Tian heads behind puppet dukes.', '田氏宗主挟傀儡国君执政。'),
    soc=G('B', 'The Tian lent grain with a large measure and took repayment with a small one.', '田氏以大斗出贷、小斗收还以得民心。')),
  dict(
    econ=G('A', 'Linzi, with some 70,000 households, was among the largest cities in the world; Qi issued knife money.', '临淄约七万户，为世界大城之一；齐铸刀币。'),
    mil=G('B', 'Defeated Wei at Guiling (354) and Maling (342 BCE) and annexed Song (286 BCE).', '桂陵（前354年）、马陵（前342年）败魏，灭宋（前286年）。'),
    cult=G('A', 'The Jixia Academy hosted Mencius, Xunzi and Zou Yan, shaping Chinese thought.', '稷下学宫汇聚孟子、荀子、邹衍，影响中国思想深远。'),
    tech=G('B', 'The Kaogongji, a treatise on crafts and engineering, is attributed to Qi.', '工艺工程典籍《考工记》被认为出自齐国。'),
    gov=G('B', 'King Wei\'s officials were judged by results (Zou Ji); kings from 334 BCE.', '威王以实绩考核官吏（邹忌）；前334年称王。'),
    soc=G('B', 'Linzi\'s prosperity is described in the Zhanguo ce; less evidence for the countryside.', '《战国策》记临淄繁盛；乡村证据较少。')),
  dict(
    econ=G('B', 'Recovered after 279 BCE; Linzi remained a commercial centre.', '前279年后恢复；临淄仍为商业中心。'),
    mil=G('C', 'Overrun by the Yan coalition (284 BCE), then stayed out of the wars until Qin\'s conquest.', '为燕联军所破（前284年），此后避战至为秦所灭。'),
    cult=G('B', 'Jixia continued, with Xunzi heading it three times.', '稷下学宫延续，荀子三为祭酒。'),
    tech=CQ,
    gov=G('C', 'Restored by Tian Dan; King Jian\'s court passively accepted Qin\'s advance.', '田单复国；齐王建朝廷消极坐视秦之东进。'),
    soc=G('C', 'The Yan occupation devastated most of Qi (284–279 BCE).', '燕军占领使齐地大多残破（前284—前279年）。')),
  dict(
    econ=G('C', LE + 'Qi\'s economy in the civil wars is undocumented.', LZ + '内战期间齐国经济无记载。'),
    mil=G('C', 'Resisted Xiang Yu (205 BCE) but fell to Han Xin at the Wei River.', '抵抗项羽（前205年），终于潍水败于韩信。'),
    cult=G('C', LE + 'no cultural output of note.', LZ + '无可称之文化成就。'),
    tech=CQ,
    gov=G('C', 'Kings made and unmade by Tian Rong and Tian Heng within six years.', '六年间诸王由田荣、田横废立。'),
    soc=G('C', 'War between the Tian, Xiang Yu and Han devastated Qi.', '田氏、项羽与汉之间的战争使齐地残破。'))]
RAT['P00050'] = [dict(
    econ=G('C', LE + 'an ordinary agrarian fief in the Fen valley.', LZ + '汾水流域一般农业封国。'),
    mil=G('C', 'Marquis Wen helped King Ping and killed the rival King Xie (760 BCE).', '晋文侯助平王，杀携王（前760年）。'),
    cult=G('C', 'The bells of Marquis Su record a campaign in a long inscription; ordinary Zhou culture.', '晋侯苏编钟铭文记征伐；一般周文化。'),
    tech=CQ,
    gov=G('C', LE + 'a hereditary fief known mainly from its ruler list.', LZ + '世袭封国，主要见于君主世系。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', LE + 'ordinary agrarian economy.', LZ + '一般农业经济。'),
    mil=G('C', 'Fought itself for 67 years; no external expansion.', '内战67年，无对外扩张。'),
    cult=G('C', LE + 'ordinary Zhou culture.', LZ + '一般周文化。'),
    tech=CQ,
    gov=G('D', 'Quwo murdered or deposed five rulers of the senior line.', '曲沃先后弑、废大宗五君。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'Ordinary agrarian economy, enlarged by conquests.', '一般农业经济，因兼并而扩大。'),
    mil=G('B', 'Duke Xian annexed some 17 states, including Guo and Yu.', '献公兼并十余国，包括虢、虞。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('B', 'Duke Xian purged the ducal kin and ruled through appointed ministers.', '献公尽杀群公子，任用卿大夫治国。'),
    soc=G('C', 'The Li Ji intrigue and the exile of the princes.', '骊姬之乱，诸公子出亡。')),
  dict(
    econ=G('B', 'Agrarian reforms (yuantian, zhoubing) under Duke Hui and Duke Wen widened the tax base.', '惠公、文公时作爰田、州兵，扩大赋税来源。'),
    mil=G('A', 'Led the Zhou states for over a century: Chengpu (632) and Yanling (575 BCE).', '主盟诸侯逾百年：城濮（前632年）、鄢陵（前575年）。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=G('B', 'Cast its penal code on an iron tripod (513 BCE), early evidence of iron casting.', '铸刑鼎（前513年），为早期铸铁之证。'),
    gov=G('B', 'Six ministers commanded three armies; written law from 513 BCE, but the lineages grew stronger than the duke.', '六卿将三军；前513年铸刑书，但卿族强于公室。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'The ministerial lineages developed their own domains and markets.', '卿族各自经营领地与市场。'),
    mil=G('B', 'Still a leading army, though turned inward in the lineage wars.', '仍为强军，但陷于卿族内战。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=G('B', 'Iron casting at the Houma foundries.', '侯马铸铜遗址显示金属铸造发达。'),
    gov=G('C', 'The Fan and Zhonghang were destroyed in civil war; the duke had no say.', '范、中行氏于内战中覆灭；国君无权过问。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'The Han, Zhao and Wei domains were prosperous and well organised.', '韩、赵、魏领地富庶而有序。'),
    mil=G('C', 'The army belonged to the three families, not to the duke.', '军队属三家而非国君。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('D', 'Ducal institutions existed in name only while the three families divided the state.', '公室机构名存实亡，三家瓜分晋国。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', LE + 'a remnant of two towns.', LZ + '仅余二城之残余。'),
    mil=G('D', 'No army; the remnant existed at the will of Han, Zhao and Wei.', '无军队；其存续取决于韩、赵、魏。'),
    cult=G('C', LE + 'no cultural output of note.', LZ + '无可称之文化成就。'),
    tech=CQ,
    gov=G('D', 'A ducal title without a state.', '徒有国君之号而无其国。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。'))]
RAT['P00044'] = [dict(
    econ=G('C', LE + 'an agrarian fief in the Dan and Han valleys.', LZ + '丹水、汉水流域之农业封国。'),
    mil=G('C', 'Xiong Qu\'s campaigns took E (863 BCE), but Zhou kings still campaigned against Chu.', '熊渠伐取鄂（前863年），然周王仍屡伐楚。'),
    cult=G('C', LE + 'Zhou bronze culture with southern elements.', LZ + '周代青铜文化兼有南方因素。'),
    tech=CQ,
    gov=G('C', LE + 'a viscounty ruled through the Xiong lineage.', LZ + '依靠熊氏宗族统治之子国。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Controlled the copper of the middle Yangtze and the Han river trade.', '控制长江中游铜矿与汉水贸易。'),
    mil=G('B', 'Annexed Shen, Deng, Xi and other Han river states; challenged Qi at Shaoling.', '兼并申、邓、息等汉水诸国；与齐对峙召陵。'),
    cult=G('C', 'Part of the Zhou literate tradition with a distinct southern style.', '属周代书面传统，具南方风格。'),
    tech=CQ,
    gov=G('B', 'Among the first states to rule conquered lands as counties (xian) under appointed governors.', '最早以县治理新得之地、委派县公者之一。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Sunshu Ao\'s irrigation works (Quebei reservoir) under King Zhuang.', '庄王时孙叔敖修芍陂等水利。'),
    mil=G('B', 'Defeated Jin at Bi (597 BCE) and led the southern states; routed by Wu in 506 BCE.', '邲之战（前597年）败晋，主盟南方；前506年为吴所破。'),
    cult=G('B', 'Distinctive Chu bronzes, lacquer and silk with their own iconography.', '楚式青铜、漆器与丝织独具图像风格。'),
    tech=CQ,
    gov=G('B', 'A strong king with a prime minister (lingyin), but great lineages kept wide power.', '王权强，设令尹，然大族权势甚重。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Recovered quickly; annexed Chen and Cai and controlled the Huai valley.', '迅速恢复；灭陈、蔡，控制淮河流域。'),
    mil=G('B', 'Annexed Chen (479) and Cai (447 BCE) after the Wu invasion.', '吴师入郢后，灭陈（前479年）、蔡（前447年）。'),
    cult=G('B', 'Distinctive Chu lacquer, silk and bronze styles spread across the south.', '楚式漆器、丝织与青铜风格遍及南方。'),
    tech=CQ,
    gov=G('B', 'Counties and a royal administration, with powerful enfeoffed lords.', '有县制与王室行政，封君势大。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Gold plaques (ying yuan) were among the earliest gold currency in China.', '郢爰金版为中国最早之黄金货币之一。'),
    mil=G('B', 'The largest state; took Yue lands (c. 334 BCE) but lost to Qin at Danyang (312 BCE).', '疆域最广；约前334年取越地，前312年丹阳败于秦。'),
    cult=G('A', 'Qu Yuan\'s Chu ci and the Guodian Laozi; Chu poetry shaped Chinese literature.', '屈原《楚辞》与郭店《老子》；楚辞影响中国文学深远。'),
    tech=G('B', 'Fine silk weaving and lacquerware, such as the Mashan textiles.', '马山楚墓丝织品与漆器工艺精湛。'),
    gov=G('B', 'Wu Qi\'s reforms cut aristocratic privileges, reversed after King Dao\'s death.', '吴起变法削减贵族特权，悼王死后遭废。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('B', 'Moved east to Chen and Shouchun but kept the rich Huai and lower Yangtze lands.', '东迁陈、寿春，仍据富庶之淮河与长江下游。'),
    mil=G('C', 'Lost Ying (278 BCE); defeated Li Xin (225 BCE) before falling to Wang Jian.', '失郢（前278年）；前225年败李信，终亡于王翦。'),
    cult=G('B', 'The Chu ci tradition continued; Xunzi served as magistrate of Lanling.', '楚辞传统延续；荀子任兰陵令。'),
    tech=CQ,
    gov=G('C', 'Lord Chunshen dominated the court of King Kaolie.', '春申君专考烈王之政。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。'))]
if SW['D2'] == 'a':
    RAT['P00044'].append(dict(
        econ=G('C', LE + 'Chu\'s economy in the revolt is undocumented.', LZ + '反秦期间楚国经济无记载。'),
        mil=G('B', 'Chu\'s army under Xiang Yu destroyed the main Qin force at Julu (207 BCE).', '项羽所统楚军于巨鹿歼灭秦军主力（前207年）。'),
        cult=G('C', LE + 'no cultural output of note.', LZ + '无可称之文化成就。'),
        tech=CQ,
        gov=G('C', 'A figurehead king; power lay with Xiang Liang and then Xiang Yu.', '傀儡君主；实权先后在项梁、项羽。'),
        soc=G('C', 'The uprisings and the war with Qin devastated the east.', '起事与反秦战争使东方残破。')))
RAT['P00060'] = [dict(
    econ=G('C', 'Horse breeding for the Zhou king in the upper Wei valley.', '于渭水上游为周王养马。'),
    mil=G('C', 'Long wars with the Western Rong; Qin Zhong was killed in battle (822 BCE).', '与西戎长期交战；秦仲战死（前822年）。'),
    cult=G('C', LE + 'ordinary Zhou culture on the western frontier.', LZ + '西陲一般周文化。'),
    tech=CQ,
    gov=G('C', LE + 'an attached domain without noble rank.', LZ + '无爵位之附庸。'),
    soc=G('C', LE + 'ordinary for its time.', LZ + '同时代一般水平。')),
  dict(
    econ=G('C', 'Took over the farmland of the Wei valley, the old Zhou homeland.', '据有渭水流域即周人故地之农田。'),
    mil=G('B', 'Drove the Rong from the Wei valley and took the Zhou homeland.', '逐戎于渭水流域，取周人故地。'),
    cult=G('C', 'Qin bronze inscriptions follow Zhou models.', '秦国青铜铭文沿袭周制。'),
    tech=CQ,
    gov=G('B', 'Created the first counties (Gui and Ji, 688 BCE) in conquered Rong lands.', '于新得戎地始设县（邽、冀，前688年）。'),
    soc=G('C', 'Human sacrifice at ducal burials.', '国君葬礼用人殉。')),
  dict(
    econ=G('C', 'Ordinary agrarian economy; grain relief to Jin in famine (647 BCE).', '一般农业经济；前647年输粟救晋饥（泛舟之役）。'),
    mil=G('B', 'Hegemon of the Western Rong, annexing twelve Rong states.', '称霸西戎，并国十二。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('B', 'Recruited able ministers from other states, such as Baili Xi.', '任用百里奚等外来贤臣。'),
    soc=G('C', '177 people were buried with Duke Mu.', '秦穆公以177人殉葬。')),
  dict(
    econ=G('C', LE + 'an ordinary agrarian economy at Yong.', LZ + '都雍之一般农业经济。'),
    mil=G('C', 'Held its frontier; lost the lands west of the Yellow River to Wei (413–408 BCE).', '守其边境；前413—前408年河西之地为魏所夺。'),
    cult=G('C', LE + 'ordinary Zhou culture.', LZ + '一般周文化。'),
    tech=CQ,
    gov=G('C', 'Succession disputes and powerful ministers in the 5th century BCE.', '前5世纪君位纷争、权臣用事。'),
    soc=G('C', 'Human sacrifice at burials continued.', '葬礼人殉延续。')),
  dict(
    econ=G('C', 'Opened markets at the capital (378 BCE).', '于国都设市（前378年）。'),
    mil=G('B', 'Defeated Wei at Shimen (364 BCE).', '石门之战（前364年）败魏。'),
    cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
    tech=CQ,
    gov=G('B', 'Household registers in groups of five (375 BCE) and new counties.', '编户为伍（前375年），增设县。'),
    soc=G('B', 'Abolished human sacrifice at burials (384 BCE).', '废止人殉（前384年）。')),
  dict(
    econ=G('B', 'Shang Yang allowed land sales, standardised measures (344 BCE) and rewarded farming.', '商鞅开阡陌、统一度量衡（前344年）、奖励耕织。'),
    mil=G('B', 'Merit ranks rebuilt the army; Qin retook the Hexi lands from Wei.', '军功爵重塑军队；收复河西之地。'),
    cult=G('C', 'Legalist writings later collected as the Book of Lord Shang.', '后编为《商君书》之法家著作。'),
    tech=CQ,
    gov=G('A', 'Codified law, 41 counties under appointed officials and ranks by merit.', '成文律令、四十一县委官治理、以功授爵。'),
    soc=G('C', 'Mutual responsibility and harsh punishments; social rank open through military merit.', '连坐重刑；军功为晋升之途。')),
  dict(
    econ=G('A', 'Dujiangyan (256 BCE) and the Zhengguo Canal (246 BCE) made Sichuan and Guanzhong great granaries.', '都江堰（前256年）与郑国渠（前246年）使巴蜀、关中成为大粮仓。'),
    mil=G('A', 'Destroyed Zhao at Changping (260 BCE) and conquered the six states (230–221 BCE).', '长平之战（前260年）破赵，前230—前221年灭六国。'),
    cult=G('B', 'Lü Buwei\'s Lüshi chunqiu (239 BCE) compiled the thought of the schools.', '吕不韦《吕氏春秋》（前239年）汇集诸家之说。'),
    tech=G('B', 'Dujiangyan\'s engineering and standardised, workshop-marked weapons; regional, not frontier-wide (compare Western Han, anchor 1).', '都江堰工程与刻有工名之标准化兵器；具区域意义（参照锚点西汉）。'),
    gov=G('A', 'Statutes found at Shuihudi show a professional bureaucracy with written rules and audits.', '睡虎地秦简显示有成文规章与考课之专业官僚。'),
    soc=G('C', 'Granary statutes in the Shuihudi texts, but heavy levies and mass casualties of war.', '睡虎地秦简有仓律，但赋役沉重、战死者众。')),
  dict(
    econ=G('A', 'One coinage (banliang), weights and axle widths across China; roads such as the Straight Road.', '全国统一半两钱、度量衡与车轨；修直道等道路。'),
    mil=G('A', 'Meng Tian drove the Xiongnu from the Ordos (215 BCE); armies conquered the south.', '蒙恬逐匈奴出河套（前215年）；大军平定岭南。'),
    cult=G('A', 'The standardised small seal script became the basis of the Chinese script.', '统一之小篆成为汉字之基础。'),
    tech=G('B', 'The Lingqu canal, linked walls and roads; the Terracotta Army shows mass production.', '灵渠、长城连接与驰道；兵马俑显示大规模生产。'),
    gov=G('A', 'Thirty-six commanderies under appointed officials, the model of later Chinese empires.', '三十六郡由朝廷委官，为后世帝国之范本。'),
    soc=G('D', 'Forced labour on walls, roads and tombs and harsh law led to revolt within a year of the First Emperor\'s death.', '修长城、驰道、陵墓之徭役与严刑，致始皇死后一年即起事。'))]
for pid, rows in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows), (pid, len(ids), len(rows))
    for sid, g in zip(ids, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source='enwiki;zhwiki', rated_on='2026-11-08', **f)
    if SW['D7'] == 'a':
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
