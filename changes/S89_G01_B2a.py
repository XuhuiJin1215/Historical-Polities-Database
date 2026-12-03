"""S89 — S3-G01-B2a: the Spring and Autumn states of the central plain: Lu, Song, Wey, Cao, Chen, Cai.
PROPOSED 2026-11-08 (report notes/sessions/2026-11-08-S89-G01-B2a.md). Template: changes/S87_G01_B1.py.

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes ->
measures (§7b) -> events (§4a) -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1)
-> polity-level rows retired (V45).

Switches (recommendation first; every alternative tested, see the report):
  D1 Evidence tier of Chen, Cai, Cao: 'a' A (the Shiji's year table from 841 BCE copies court records, I4 rule 2)
                                      | 'b' B (only the Chunqiu, from 722 BCE, after the midpoint of each span)
  D2 Early rulers with no year in enwiki or the Shiji (Song 6, Cao 4, Chen 4): 'a' delete (A.2), names kept in a note
                                      | 'b' keep the legacy years with precision `century`, disputed (the S87 Qi model)
  D3 Wey's Warring States chronology: 'a' enwiki's list (corrected chronology), the Shiji's years in notes
                                      | 'b' the Shiji's years (legacy), enwiki's in notes
  D4 Wey after 254 BCE:              'c' (S89 review) the span ends 254 BCE: I2 T2 fails once Wei appoints the ruler (252) and
                                          Qin then holds the state as a client (241); 'Nominal end: 209 BCE' in the note
                                      | 'a' span kept to 209: vassal_of Wei 252–241 and Qin 241–209, dependency phases (Ph2d)
                                      | 'b' as 'a', no relation rows
  D5 Qi of Song (469 BCE):           'a' kept as a rival claimant (Zuozhuan), disputed | 'b' deleted (not in enwiki's list)

Run from the repo root:  python changes/S89_G01_B2a.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S89_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4', 'D5')}
SW['D4'] = os.environ.get('S89_D4', 'c')
WEY_END = -254 if SW['D4'] == 'c' else -209
d = Data('.', session='S89')
W = 'enwiki;zhwiki'          # routine facts (standards §10 S2)
DENS = 16                     # persons per km2 (S87 D8): Seshat Qin and Western Zhou densities
d.add_source('shiji_ws', 'Sima Qian, Shiji (史记), chapters read on Chinese Wikisource (zh.wikisource.org): ch. 37, 卫康叔世家', 'https://zh.wikisource.org/wiki/史記/卷037',
             '2026-11-08', 'Primary text; used for Wey\'s title reductions (346, 320 BCE), the killing of Lord Huai, the move to Yewang and the deposition of Lord Jiao')
WS = 'enwiki;zhwiki;shiji_ws'
LU, SONG, WEY, CAO, CHEN, CAI = 'P00049', 'P00053', 'P00052', 'P00051', 'P00046', 'P00047'
ALL = (LU, SONG, WEY, CAO, CHEN, CAI)

# ------------------------------------------------------------------ 1. names, enwiki titles (Wikidata via fetch_wikidata.py)
for pid, t in [(LU, 'Lu (state)'), (SONG, 'Song (state)'), (WEY, 'Wey (state)'), (CAO, 'Cao (state)'),
               (CHEN, 'Chen (state)'), (CAI, 'Cai (state)')]:
    d.set_polity(pid, enwiki=t, source='enwiki')

# ------------------------------------------------------------------ 2. spans: tier notes (I4 rule 4); Chen's span note fixed
T841 = ('the Shiji\'s year table of the states (ch. 14), which from 841 BCE copies the court records of the states and names its ruler in that year',
        '《史记·十二诸侯年表》自前841年起据各国史记逐年列出，是年已载其君')
TIER = {
    LU: ('Evidence tier A (I4 v1.24): first contemporary record by 841 BCE (' + T841[0] + '); the Lu court chronicle itself survives from 722 BCE as the Chunqiu.',
         '证据等级A（I4 v1.24）：最早同时代记载不晚于前841年（' + T841[1] + '）；鲁史本身自前722年起以《春秋》传世。'),
    SONG: ('Evidence tier A (I4 v1.24): first contemporary record by 841 BCE (' + T841[0] + ').',
           '证据等级A（I4 v1.24）：最早同时代记载不晚于前841年（' + T841[1] + '）。'),
    WEY: ('Evidence tier A (I4 v1.24): first contemporary record by 841 BCE (' + T841[0] + '); a Western Zhou bronze naming Kangshu (the Kang Hou gui) '
          'is reported but was not read.',
          '证据等级A（I4 v1.24）：最早同时代记载不晚于前841年（' + T841[1] + '）；另有记康叔之西周铜器（康侯簋），未经查阅。'),
}
for pid, mid in ((CAO, 764), (CHEN, 762), (CAI, 746)):
    if SW['D1'] == 'a':
        TIER[pid] = (f'Evidence tier A (I4 v1.24): first contemporary record by 841 BCE ({T841[0]}), before the midpoint of its years (c. {mid} BCE); '
                     'the Chunqiu (from 722 BCE) follows.',
                     f'证据等级A（I4 v1.24）：最早同时代记载不晚于前841年（{T841[1]}），早于存续年数中点（约前{mid}年）；其后有《春秋》（前722年起）。')
    else:
        TIER[pid] = (f'Evidence tier B (I4 v1.24): the first surviving contemporary text is the Chunqiu (from 722 BCE), after the midpoint of its years (c. {mid} BCE); '
                     'the Shiji\'s year table (from 841 BCE) is a later compilation.',
                     f'证据等级B（I4 v1.24）：现存最早同时代文本为《春秋》（前722年起），晚于存续年数中点（约前{mid}年）；《史记》年表（前841年起）为后世编纂。')
        d.set_polity(pid, evidence_tier='B', source='enwiki;ctext')
for pid, (en, zh) in TIER.items():
    s = d.spans(pid)[0]
    en, zh = en + ' Only Wikipedia and ctext were read for this record.', zh + '此记载仅据维基百科与ctext。'
    base_en = s['note_en']
    if pid == CHEN:
        base_en, s_zh = 'Traditional enfeoffment date (early Western Zhou); annexed by Chu 534 BCE', '传统受封年代（西周初）；前534年为楚所灭'
    else:
        s_zh = s['note_zh']
    d.set_span(pid, 1, note_en=(base_en + '. ' if base_en else '') + en, note_zh=(s_zh + '。' if s_zh else '') + zh,
               source='enwiki;ctext')
if SW['D4'] == 'c':
    d.set_span(WEY, 1, end=-254, certainty='probable', source='enwiki;ctext;shiji_ws',
               note_en=d.spans(WEY)[0]['note_en'] + ' Ends 254 BCE, when King Anxi of Wei imprisoned and killed Lord Huai; from then Wey fails I2 '
               '(T2: Wei installed Lord Yuan in 252 BCE; T1/T2: Qin took Puyang and kept the lord at Yewang as a client from 241 BCE). '
               'Nominal end: 209 BCE (the Second Emperor of Qin deposed Lord Jiao; Shiji ch. 37; a modern revision, Hirase Takao and Zhou Zhenhe, gives 221 BCE).',
               note_zh=d.spans(WEY)[0]['note_zh'] + '前254年魏安釐王囚杀卫怀君而止；此后卫不符I2（T2：前252年魏立卫元君；T1/T2：前241年秦取濮阳，'
               '以卫君居野王为附庸）。名义终年：前209年（秦二世废卫君角；《史记》卷三十七；今人平势隆郎、周振鹤或订为前221年）。')
else:
    d.set_span(WEY, 1, note_en=d.spans(WEY)[0]['note_en'] + ' End: 209 BCE, when the Second Emperor of Qin deposed Lord Jiao (Shiji); '
               'a modern revision (Hirase Takao, Zhou Zhenhe) places it in 221 BCE.',
               note_zh=d.spans(WEY)[0]['note_zh'] + '终年：前209年秦二世废卫君角（《史记》）；今人（平势隆郎、周振鹤）或订为前221年。', source='enwiki;ctext')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[LU] = d.rephase(LU, [
    P(-1042, -807, 'Western Zhou fief', '西周封国时期',
      'Long phase: before 807 BCE little more than the ruler list is known. From the enfeoffment of Bo Qin, son of the Duke of Zhou (c. 1042 BCE), at Qufu.',
      '长阶段：前807年以前所知几乎仅有君主世系。自周公之子伯禽受封曲阜（约前1042年）起。'),
    P(-807, -722, "From Boyu's usurpation", '伯御篡位以后',
      "From Boyu's killing of Duke Yi (807 BCE): King Xuan of Zhou killed Boyu and installed Duke Xiao (796 BCE).",
      '自伯御弑鲁懿公（前807年）起：周宣王诛伯御，立鲁孝公（前796年）。'),
    P(-722, -662, 'Early Spring and Autumn period', '春秋初期',
      'From the accession of Duke Yin (722 BCE), the first year of the Chunqiu: wars with Qi and Song and the victory at Changshao (684 BCE).',
      '自鲁隐公即位（前722年，《春秋》始年）起：与齐、宋交战，长勺之战（前684年）获胜。'),
    P(-662, -562, 'Rise of the Three Huan', '三桓兴起',
      "From the succession crisis after Duke Zhuang's death (662 BCE): the Jisun, Mengsun and Shusun lineages, descended from Duke Huan, took the chief offices.",
      '自鲁庄公卒后之继嗣之乱（前662年）起：桓公之后季孙、孟孙、叔孙三家执掌要职。'),
    P(-562, -517, 'Division of the ducal house', '三分公室',
      'From the Three Huan\'s division of the ducal army (562 BCE): the lineages took the levies and revenues, and in 537 BCE divided them four ways.',
      '自三桓三分公室（前562年）起：三家分取军赋，前537年又四分公室。'),
    P(-517, -407, "From Duke Zhao's exile", '昭公出奔以后',
      "From Duke Zhao's flight after his attack on the Jisun failed (517 BCE): the Jisun governed; Confucius served briefly (c. 500–497 BCE) and taught in Lu.",
      '自鲁昭公攻季孙氏失败出奔（前517年）起：季孙氏执政；孔子短暂出仕（约前500—前497年）并在鲁讲学。'),
    P(-407, -249, 'Warring States period', '战国时期',
      'Long phase: no change of government, capital or a third of the territory is datable. From the accession of Duke Mu (407 BCE), who took power back from the lineages, '
      'to the conquest by Chu (249 BCE).',
      '长阶段：政体、都城与三分之一以上疆域均无可确定年代之变化。自鲁穆公即位（前407年）收回权柄起，至前249年为楚所灭。')], source=W)
PH[SONG] = d.rephase(SONG, [
    P(-1038, -710, 'Western Zhou fief and early Song', '西周封国与宋国前期',
      'Long phase: before 710 BCE little more than the ruler list is known. From the enfeoffment of Weizi, brother of the last Shang king, at Shangqiu (c. 1038 BCE), '
      'to keep the Shang ancestral sacrifices.',
      '长阶段：前710年以前所知几乎仅有君主世系。自商末王之兄微子受封商丘（约前1038年）以奉商祀起。'),
    P(-710, -650, "From Hua Du's coup", '华督之乱以后',
      "From Hua Du's killing of Duke Shang (710 BCE): court murders and the wars of Duke Zhuang and Duke Huan.",
      '自华督弑宋殇公（前710年）起：宫廷弑杀频仍，庄公、桓公时期之战事。'),
    P(-650, -637, 'Reign of Duke Xiang', '宋襄公时期',
      "From the accession of Duke Xiang (650 BCE): his bid to lead the Zhou states after Duke Huan of Qi, ended by Chu at Hong (638 BCE).",
      '自宋襄公即位（前650年）起：继齐桓公后图霸诸侯，至泓之战（前638年）为楚所败。'),
    P(-636, -546, 'Between Jin and Chu', '晋楚之间',
      "From the accession of Duke Cheng (636 BCE), after Duke Xiang's death: Song sided with Jin and withstood Chu's siege of 595–594 BCE.",
      '自宋成公即位（前636年，襄公卒后）起：宋依附于晋，抵御楚军前595—前594年之围攻。'),
    P(-546, -370, 'From the peace conference', '弭兵之会以后',
      'Long phase: no change of house, government or a third of the territory is datable until 370 BCE. From the conference of 546 BCE at Song, '
      'where Jin and Chu agreed to share leadership; Song took Cao (487 BCE).',
      '长阶段：至前370年，王室、政体与三分之一以上疆域均无可确定年代之变化。自前546年于宋举行之弭兵之会（晋楚共为盟主）起；前487年宋灭曹。'),
    P(-369, -318, 'Dai Song', '戴氏之宋',
      'From the seizure of the throne by Ticheng (369 BCE) of the Dai branch, descended from Duke Dai: a change of ruling house inside the polity (§1a Ph2b).',
      '自戴公后裔剔成夺位（前369年）起：国内统治家系更替（§1a Ph2b）。'),
    P(-318, -286, 'Kingdom of Song', '宋王国',
      'From Yan\'s assumption of the title king (318 BCE): wars against Qi, Chu and Wei and the annexation of Teng, until Qi, Chu and Wei partitioned Song (286 BCE).',
      '自宋王偃称王（前318年）起：与齐、楚、魏交战，灭滕，至前286年为齐、楚、魏所瓜分。')], source=W)
WEY_PH = [
    P(-1040, -813, 'Western Zhou fief', '西周封国时期',
      'Long phase: before 813 BCE little more than the ruler list is known. From the enfeoffment of Kangshu at Zhaoge after the Rebellion of the Three Guards (c. 1040 BCE); '
      'the rank was raised to marquis in the 9th century BCE.',
      '长阶段：前813年以前所知几乎仅有君主世系。自三监之乱后康叔受封朝歌（约前1040年）起；前9世纪升为侯爵。'),
    P(-813, -719, 'From the accession of Duke Wu', '卫武公以后',
      "From Duke Wu's seizure of the throne (813 BCE): his 55-year reign and his help to King Ping (770 BCE).",
      '自卫武公夺位（前813年）起：在位55年，助周平王东迁（前770年）。'),
    P(-719, -660, 'Succession quarrels', '继嗣纷争',
      "From Zhouyu's killing of Duke Huan (719 BCE): Duke Hui's expulsion and return (696–688 BCE) and the reign of Duke Yi.",
      '自州吁弑卫桓公（前719年）起：卫惠公出奔与复位（前696—前688年），懿公在位。'),
    P(-660, -559, 'From the Di invasion', '狄人灭卫以后',
      'From the destruction of Zhaoge by the Di (660 BCE): Qi refounded Wey at Chuqiu (658 BCE); the capital moved to Diqiu (629 BCE).',
      '自狄人攻破朝歌（前660年）起：齐助卫复国于楚丘（前658年）；前629年迁都帝丘。'),
    P(-559, -478, "From Duke Xian's expulsion", '献公出奔以后',
      'From the expulsion of Duke Xian by the Sun lineage (559 BCE) to the succession war between Duke Chu and his father Kuaikui (480–478 BCE).',
      '自孙林父逐卫献公（前559年）至卫出公与其父蒯聩之争（前480—前478年）。'),
    P(-478, -346, 'Early Warring States period', '战国前期',
      'From the death of Kuaikui (478 BCE) and the return of Duke Chu (477 BCE): a small duchy between Wei, Zhao and Qi.',
      '自蒯聩死（前478年）、卫出公复位（前477年）起：处于魏、赵、齐之间的小国。'),
    P(-346, -252, 'From the reduction of the title', '贬号以后',
      'From the ruler\'s reduction of his title to marquis (346 BCE), and to lord (320 BCE), when only Puyang remained.',
      '自国君贬号为侯（前346年）、再贬为君（前320年）起，仅余濮阳。'),
    P(-252, -241, 'Dependency of Wei', '魏之附庸',
      'Short phase: a dependency period (§1a Ph2d). From Wei\'s installation of Lord Yuan (252 BCE), after it had killed Lord Huai (254 BCE).',
      '短阶段：附庸时期（§1a Ph2d）。自魏立卫元君（前252年，此前魏杀卫怀君，前254年）起。'),
    P(-241, -209, 'Client of Qin at Yewang', '秦之附庸（野王）',
      'A nominal continuation (§1a Ph2d). From Qin\'s capture of Puyang (241 BCE), which moved the ruler to Yewang, until the Second Emperor deposed Lord Jiao (209 BCE).',
      '名义上之延续（§1a Ph2d）。自秦取濮阳、徙卫君于野王（前241年）起，至前209年秦二世废卫君角。')]
if SW['D4'] == 'c':
    WEY_PH = WEY_PH[:6] + [P(-346, -254, 'From the reduction of the title', '贬号以后',
        'From the ruler\'s reduction of his title to marquis (346 BCE), and to lord (320 BCE), when only Puyang remained, until Wei killed Lord Huai (254 BCE).',
        '自国君贬号为侯（前346年）、再贬为君（前320年）、仅余濮阳起，至前254年魏杀卫怀君。')]
PH[WEY] = d.rephase(WEY, WEY_PH, source=W)
PH[CAO] = d.rephase(CAO, [
    P(-1041, -760, 'Western Zhou fief', '西周封国时期',
      'Long phase: before 760 BCE little more than the ruler list is known. From the enfeoffment of Zhenduo, a son of King Wen, at Taoqiu (c. 1041 BCE).',
      '长阶段：前760年以前所知几乎仅有君主世系。自文王之子振铎受封陶丘（约前1041年）起。'),
    P(-760, -632, 'From Duke Mu', '曹穆公以后',
      "From Duke Mu's killing of his brother (760 BCE): the first duke of Cao, then the long reign of Duke Huan.",
      '自曹穆公杀兄自立（前760年）起：曹国首位称公者，其后桓公长期在位。'),
    P(-632, -515, 'From the Jin conquest', '晋入曹以后',
      'From the capture of Duke Gong by Jin before the Battle of Chengpu (632 BCE): Cao followed Jin and gave up lands to Song and Lu.',
      '自城濮之战前晋俘曹共公（前632年）起：曹从晋，割地予宋、鲁。'),
    P(-515, -487, 'Last years of Cao', '曹国末期',
      'From the capture of Duke Dao by Song (515 BCE): two dukes murdered in turn, and the annexation by Song (487 BCE).',
      '自宋执曹悼公（前515年）起：两君相继被弑，至前487年为宋所灭。')], source=W)
PH[CHEN] = d.rephase(CHEN, [
    P(-1045, -707, 'Western Zhou fief and early Chen', '西周封国与陈国前期',
      'Long phase: before 707 BCE little more than the ruler list is known. From the enfeoffment of Gui Man, a descendant of Shun, at Wanqiu (c. 1045 BCE).',
      '长阶段：前707年以前所知几乎仅有君主世系。自舜之后裔妫满受封宛丘（约前1045年）起。'),
    P(-707, -599, "From Chen Tuo's coup", '陈佗之乱以后',
      "From Chen Tuo's killing of the heir (707 BCE): Chen between Zheng, Qi and Chu, until Duke Ling's murder by Xia Zhengshu (599 BCE).",
      '自陈佗杀太子（前707年）起：陈处于郑、齐、楚之间，至前599年夏征舒弑陈灵公。'),
    P(-599, -534, 'Satellite of Chu', '楚之附从',
      'From the Xia Zhengshu affair (599–598 BCE), when King Zhuang of Chu briefly annexed Chen and restored it: Chen followed Chu until it was annexed (534 BCE).',
      '自夏征舒之乱（前599—前598年，楚庄王一度灭陈旋复之）起：陈从楚，至前534年为楚所灭。'),
    P(-529, -479, 'Restored Chen', '复国之陈',
      'A span after a gap (§1a Ph2c). From King Ping of Chu\'s restoration of Duke Hui (529 BCE) until King Hui of Chu annexed Chen (479 BCE).',
      '中断后之存续区间（§1a Ph2c）。自楚平王复立陈惠公（前529年）起，至前479年楚惠王灭陈。')], source=W)
PH[CAI] = d.rephase(CAI, [
    P(-1045, -684, 'Western Zhou fief and early Cai', '西周封国与蔡国前期',
      'Long phase: before 684 BCE little more than the ruler list is known. From the enfeoffment of Shu Du, a son of King Wen, at Shangcai (c. 1045 BCE).',
      '长阶段：前684年以前所知几乎仅有君主世系。自文王之子叔度受封上蔡（约前1045年）起。'),
    P(-684, -543, 'From the Battle of Shen', '莘之战以后',
      'From the capture of Marquis Ai by Chu at Shen (684 BCE): Cai served Chu and the northern hegemons by turns.',
      '自楚于莘俘蔡哀侯（前684年）起：蔡于楚与北方霸主之间反复依附。'),
    P(-543, -531, 'Reign of Marquis Ling', '蔡灵侯时期',
      'From the murder of Marquis Jing by his heir (543 BCE) until King Ling of Chu killed Marquis Ling and annexed Cai (531 BCE).',
      '自世子弑蔡景侯（前543年）起，至前531年楚灵王杀蔡灵侯、灭蔡。'),
    P(-529, -493, 'Restored at Xincai', '复国于新蔡',
      'A span after a gap (§1a Ph2c). From King Ping of Chu\'s restoration of Marquis Ping (529 BCE) at Xincai; Cai joined Wu against Chu (506 BCE).',
      '中断后之存续区间（§1a Ph2c）。自楚平王复立蔡平侯于新蔡（前529年）起；前506年蔡联吴伐楚。'),
    P(-493, -447, 'Cai at Zhoulai', '迁州来以后',
      'From the move to Zhoulai (Xiacai) under Wu\'s protection (493 BCE) until King Hui of Chu annexed Cai (447 BCE).',
      '自依吴迁都州来（下蔡，前493年）起，至前447年楚惠王灭蔡。')], source=W)

# ------------------------------------------------------------------ 4. RULERS: enwiki lists, ctext (Shiji ch. 14) for the 841 BCE row
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', W), **f)
def add(pid, en, zh, s='', e='', title='title.duke', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src=W):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src=W):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
PRE841 = ('Years counted back from 841 BCE by the Shiji\'s reign lengths', '年代据《史记》在位年数自前841年上推')
def early(rid, s_, e_, ids, title):
    """D2: rulers with no year in enwiki or the Shiji."""
    if SW['D2'] == 'a':
        d.delete_ruler(rid, reason='no dated reign in enwiki or the Shiji; the legacy years were a reconstruction (A.2). Name kept in the note of '
                       + ids, source=W)
    else:
        R(rid, start=s_, end=e_, start_precision='century', end_precision='century', certainty='disputed', title_id=title,
          note_en='Reign known only by its place in the ruler list; years are the legacy reckoning',
          note_zh='在位仅知其于世系中之次序；年份为旧有推算')

# --- Lu: enwiki table (from the Shiji); dukes; ctext: Duke Zhen in his 15th year in 841, Duke Yi's first year 815
LU_Y = {'R000836': (-1042, -998), 'R000837': (-998, -995), 'R000838': (-994, -989), 'R000839': (-988, -975), 'R000840': (-974, -925),
        'R000841': (-924, -888), 'R000842': (-887, -856), 'R000843': (-855, -826), 'R000844': (-825, -816), 'R000845': (-815, -807),
        'R000846': (-806, -796), 'R000847': (-795, -769), 'R000848': (-768, -723), 'R000849': (-722, -712), 'R000850': (-711, -694),
        'R000851': (-693, -662), 'R000852': (-662, -662), 'R000853': (-661, -660), 'R000854': (-659, -627), 'R000855': (-626, -609),
        'R000856': (-608, -591), 'R000857': (-590, -573), 'R000858': (-572, -542), 'R000859': (-542, -542), 'R000860': (-541, -510),
        'R000861': (-509, -495), 'R000862': (-494, -467), 'R000863': (-466, -429), 'R000864': (-428, -408), 'R000865': (-407, -377),
        'R000866': (-376, -353), 'R000867': (-352, -344), 'R000868': (-343, -323), 'R000869': (-322, -303), 'R000870': (-302, -278),
        'R000871': (-277, -249)}
for rid, (s_, e_) in LU_Y.items():
    f = {'start': s_, 'end': e_, 'title_id': 'title.duke'}
    if s_ < -841:
        f.update(certainty='probable', note_en=PRE841[0], note_zh=PRE841[1])
    if rid == 'R000836':
        f.update(start_precision='circa', note_en=PRE841[0] + '; enwiki gives c. 1042–997 and Duke Kao from 998', note_zh=PRE841[1] + '；英文维基作约前1042—前997年，考公自前998年')
    if rid == 'R000843':
        f['source'] = 'enwiki;zhwiki;ctext'
    R(rid, **f)
note('R000846', 'Not counted as a duke: King Xuan of Zhou killed him (796 BCE)', '未列为鲁公：前796年为周宣王所诛')
note('R000847', 'The Shiji counts his reign from 806 BCE, the year after Duke Yi\'s death', '《史记》自前806年（懿公卒之次年）起计其在位')
note('R000862', 'Fled to Yue (468 BCE) and died abroad', '前468年奔越，卒于外')

# --- Song: enwiki list; dukes; Lord Ticheng; Yan duke then king (318 BCE)
R('R000971', start=-1038, end='', start_precision='circa', end_precision='unknown', certainty='disputed',
  note_en='Enfeoffed after the Rebellion of the Three Guards; reign length not known', note_zh='三监之乱后受封；在位年数不详')
SONG_EARLY = [('R000972', -1024, -986), ('R000973', -985, -942), ('R000974', -941, -919), ('R000975', -918, -895), ('R000976', -894, -879), ('R000977', -878, -859)]
for rid, s_, e_ in SONG_EARLY:
    early(rid, s_, e_, 'Duke Xi of Song (R000978)', 'title.duke')
SONG_Y = {'R000978': (-859, -831), 'R000979': (-830, -800), 'R000980': (-799, -799), 'R000981': (-799, -766), 'R000982': (-765, -748),
          'R000983': (-747, -729), 'R000984': (-728, -720), 'R000985': (-719, -711), 'R000986': (-710, -692), 'R000987': (-691, -682),
          'R000988': (-682, -682), 'R000989': (-681, -651), 'R000990': (-650, -637), 'R000991': (-636, -620), 'R000992': (-620, -620),
          'R000993': (-619, -611), 'R000994': (-610, -589), 'R000995': (-588, -576), 'R000996': (-575, -532), 'R000997': (-531, -517),
          'R000998': (-516, -451), 'R001000': (-450, -404), 'R001001': (-403, -396), 'R001002': (-395, -373), 'R001003': (-372, -370)}
for rid, (s_, e_) in SONG_Y.items():
    R(rid, start=s_, end=e_, title_id='title.duke', source='enwiki;zhwiki;ctext' if rid == 'R000978' else W)
if SW['D2'] == 'a':
    note('R000978', 'Preceded by Weizhong, Ji, Duke Ding, Duke Min I, Duke Yang and Duke Li, who have no dated reigns (A.2)',
         '其前有微仲、宋公稽、丁公、湣公、炀公、厉公，在位年代不详（A.2）')
d.rename_ruler('R000994', name_en='Bao', name_zh='鲍', alt_name_en='Duke Wen of Song', source=W, reason='personal name 鲍 (enwiki); 鲍革 in some texts')
d.rename_ruler('R000997', name_en='Zuo', name_zh='佐', source=W, reason='Duke Yuan of Song: personal name 佐 (enwiki, Shiji)')
d.rename_ruler('R000998', name_en='Touman', name_zh='头曼', source=W, reason='Duke Jing of Song: personal name 头曼 (enwiki, Shiji)')
note('R000998', 'The Zuozhuan has him die in 469 BCE', '《左传》载其卒于前469年')
d.rename_ruler('R001000', name_en='De', name_zh='得', alt_name_en='Duke Zhao II of Song', source=W, reason='personal name 得 (enwiki); 特 in the Shiji')
note('R001000', 'Possibly 468–404 BCE by the Zuozhuan chronology (enwiki); called Te 特 in the Shiji', '据《左传》纪年或为前468—前404年（英文维基）；《史记》作“特”')
if SW['D5'] == 'a':
    R('R000999', role='rival_claimant', start=-469, end=-469, certainty='disputed',
      note_en='Enthroned by the Huang lineage on the death of Duke Jing and driven out (Zuozhuan, 469 BCE); not in the Shiji or enwiki\'s list, '
              'whose chronology has Duke Jing reign to 451 BCE',
      note_zh='景公卒，皇氏立之，旋被逐（《左传》，前469年）；《史记》与英文维基列表无此人，其纪年景公至前451年')
else:
    d.delete_ruler('R000999', reason='not in enwiki\'s list; under its chronology (Duke Jing to 451 BCE) a claimant of 469 BCE cannot be placed (A.6)', source=W)
R('R001004', title_id='title.lord', start=-369, end=-329, note_en='Of the Dai branch, descended from Duke Dai; seized the throne from Duke Huan II',
  note_zh='戴公之后，自宋桓侯（辟兵）夺位')
R('R001005', title_id='title.duke', start=-328, end=-318, note_en='Killed or drove out his brother Ticheng (328 BCE); duke until he took the title king (318 BCE)',
  note_zh='前328年弑（或逐）其兄剔成而立；前318年称王以前为公')
add(SONG, 'Yan', '偃', -318, -286, title='title.king_wang', alt_en='King Kang of Song', alt_zh='宋康王', nen='As king, from 318 BCE', nzh='前318年称王以后')

# --- Wey: enwiki family tree; counts, marquises (9th century), dukes from 813, marquis from 346, lord from 320
add(WEY, 'Feng', '封', -1040, '', title='title.marquis', sp='circa', ep='unknown', cert='disputed', alt_en='Kangshu of Wey', alt_zh='卫康叔',
    nen='Marquis Kang (康侯) of the Kang Hou gui; his successors before Marquis Qing (Kangbo, Kaobo, Sibo, Zhibo, Jingbo, Zhenbo) have no dated reigns (A.2)',
    nzh='康侯簋之“康侯”；其后至顷侯之间诸君（康伯、考伯、嗣伯、挚伯、靖伯、贞伯）在位年代不详（A.2）')
WS_A = {  # enwiki (corrected chronology) and the Shiji's years
    'R000963': ((-415, -383), (-414, -373)), 'R000964': ((-383, -372), (-372, -362)), 'R000965': ((-372, -346), (-361, -346)),
    'R000966': ((-343, -335), (-332, -325)), 'R000967': ((-335, -320), (-324, -320)), 'R000968': ((-293, -254), (-282, -254)),
    'R000969': ((-252, -242), (-252, -230)), 'R000970': ((-242, -209), (-229, -209))}
WEY_Y = {'R000931': (-867, -855), 'R000932': (-855, -813), 'R000933': (-813, -813), 'R000934': (-813, -758), 'R000935': (-758, -735),
         'R000936': (-735, -719), 'R000937': (-719, -719), 'R000938': (-719, -700), 'R000939': (-700, -696), 'R000940': (-696, -688),
         'R000941': (-688, -669), 'R000942': (-669, -660), 'R000943': (-660, -660), 'R000944': (-660, -635), 'R000945': (-635, -600),
         'R000946': (-632, -630), 'R000947': (-600, -589), 'R000948': (-589, -577), 'R000949': (-577, -559), 'R000950': (-559, -547),
         'R000951': (-547, -544), 'R000952': (-544, -535), 'R000953': (-535, -493), 'R000954': (-493, -480), 'R000955': (-479, -478),
         'R000956': (-478, -478), 'R000957': (-478, -477), 'R000958': (-477, -456), 'R000959': (-456, -451), 'R000960': (-451, -432),
         'R000961': (-432, -426), 'R000962': (-426, -415)}
for rid, (s_, e_) in WEY_Y.items():
    f = {'start': s_, 'end': e_}
    if rid in ('R000931', 'R000932'):
        f['title_id'] = 'title.marquis'
    elif rid == 'R000933':
        f['title_id'] = 'title.count'
    else:
        f['title_id'] = 'title.duke'
    if rid == 'R000932':
        f['source'] = 'enwiki;zhwiki;ctext'
    R(rid, **f)
note('R000931', 'Raised to marquis by King Yi of Zhou', '周夷王命为侯')
d.rename_ruler('R000932', alt_name_en='Marquis Xi of Wey', alt_name_zh='卫釐侯', source=W, reason='enwiki: Marquis Xi (釐 read xī)')
note('R000958', 'Second reign; enwiki\'s article on him gives 477–470 BCE', '复位；英文维基其本人条目作前477—前470年')
LBL = {'R000963': ('', '', 'title.duke'), 'R000964': ('', '', 'title.duke'),
       'R000965': ('Duke Sheng\'s successor; duke until the title was reduced to marquis (346 BCE)', '前346年贬号为侯以前为公', 'title.duke'),
       'R000966': ('', '', 'title.marquis'),
       'R000967': ('Marquis until the title was reduced to lord (320 BCE)', '前320年贬号为君以前为侯', 'title.marquis'),
       'R000968': ('Killed by King Anxi of Wei (254 BCE)', '前254年为魏安釐王所杀', 'title.lord'),
       'R000969': ('Installed by Wei (252 BCE)', '前252年魏所立', 'title.lord'),
       'R000970': ('Moved to Yewang when Qin took Puyang (241 BCE); deposed by the Second Emperor (209 BCE)', '前241年秦取濮阳，徙野王；前209年为秦二世所废', 'title.lord')}
for rid, (a_, b_) in WS_A.items():
    if SW['D4'] == 'c' and rid in ('R000969', 'R000970'):
        continue
    (s_, e_), alt = (a_, b_) if SW['D3'] == 'a' else (b_, a_)
    en, zh, title = LBL[rid]
    R(rid, start=s_, end=e_, title_id=title, certainty='disputed', source=WS)
    lbl_en, lbl_zh = ('Shiji', '《史记》') if SW['D3'] == 'a' else ('enwiki (corrected chronology)', '英文维基（订正纪年）')
    note(rid, (en + '; ' if en else '') + f'{lbl_en}: {-alt[0]}–{-alt[1]} BCE', (zh + '；' if zh else '') + f'{lbl_zh}：前{-alt[0]}—前{-alt[1]}年')
if SW['D4'] == 'c':
    for rid, nm in (('R000969', 'Lord Yuan'), ('R000970', 'Lord Jiao')):
        d.delete_ruler(rid, reason=f'{nm} ruled after the end of the span (254 BCE, I2): a lord installed by Wei, then a Qin client; named in the span note', source=WS)
cs, ss = (-346, -343) if SW['D3'] == 'a' else (-346, -333)
add(WEY, 'Su', '遫', cs, ss, title='title.marquis', cert='disputed', src=WS, alt_en='Marquis Cheng of Wey', alt_zh='卫成侯',
    nen='As marquis, from 346 BCE' + ('; Shiji: to 333 BCE' if SW['D3'] == 'a' else '; enwiki: to 343 BCE'),
    nzh='前346年贬号为侯以后' + ('；《史记》至前333年' if SW['D3'] == 'a' else '；英文维基至前343年'))
ls, le = (-320, -293) if SW['D3'] == 'a' else (-320, -283)
add(WEY, 'Lord Si of Wey', '卫嗣君', ls, le, title='title.lord', cert='disputed', src=WS,
    nen='As lord, from 320 BCE' + ('; Shiji: to 283 BCE' if SW['D3'] == 'a' else '; enwiki: to 293 BCE'),
    nzh='前320年贬号为君以后' + ('；《史记》至前283年' if SW['D3'] == 'a' else '；英文维基至前293年'))

# --- Cao: enwiki table; counts until 760 BCE, dukes from Duke Mu; ctext: Count Yi in his 24th year in 841, Count You's first year 834
R('R000905', start=-1041, end='', start_precision='circa', end_precision='unknown', certainty='disputed',
  note_en='enwiki gives his death as 1053 BCE, before the conquest by the Chronology Project\'s dates; reign length not known',
  note_zh='英文维基作卒于前1053年，早于断代工程之克商年代；在位年数不详')
for rid, s_, e_ in [('R000906', -1015, -992), ('R000907', -991, -925), ('R000908', -924, -885), ('R000909', -884, -865)]:
    early(rid, s_, e_, 'Count Yi of Cao (R000910)', 'title.count')
CAO_Y = {'R000910': (-864, -835), 'R000911': (-834, -826), 'R000912': (-826, -796), 'R000913': (-794, -760), 'R000914': (-760, -760)}
for rid, (s_, e_) in CAO_Y.items():
    R(rid, start=s_, end=e_, title_id='title.count', source='enwiki;zhwiki;ctext' if rid in ('R000910', 'R000911') else W)
if SW['D2'] == 'a':
    note('R000910', 'Preceded by Count Tai, Lord Zhong, Count Gong and Count Xiao, who have no dated reigns (A.2)', '其前有太伯、仲君、宫伯、孝伯，在位年代不详（A.2）')
d.rename_ruler('R000913', name_en='Si', name_zh='兕', source=W, reason='Count Hui of Cao: personal name 兕 (enwiki); 雉 in some texts')
d.rename_ruler('R000914', alt_name_en='Count Fei of Cao', alt_name_zh='曹废伯', source=W, reason='enwiki: Count Fei')
for n in range(915, 931):
    R(f'R{n:06d}', title_id='title.duke' if n < 930 else 'title.count')
note('R000930', 'No posthumous name; captured when Song annexed Cao (487 BCE)', '无谥号；前487年宋灭曹时被俘')

# --- Chen: wikiwand table of enwiki; dukes; reign lengths before Duke You are conjecture (enwiki)
R('R000751', start=-1045, end='', start_precision='circa', end_precision='unknown', certainty='disputed', title_id='title.duke',
  note_en='enwiki\'s reign lengths before Duke You are conjecture', note_zh='英文维基注明幽公以前在位年数出于推测')
for rid, s_, e_ in [('R000752', -985, -961), ('R000753', -960, -939), ('R000754', -938, -905), ('R000755', -904, -855)]:
    early(rid, s_, e_, 'Duke You of Chen (R000756)', 'title.duke')
for n in range(756, 778):
    rid = f'R{n:06d}'
    if rid == 'R000774':
        continue
    R(rid, title_id='title.duke', source='enwiki;zhwiki;ctext' if rid == 'R000756' else W)
if SW['D2'] == 'a':
    note('R000756', 'Preceded by Duke Shen, Duke Xiang, Duke Xiao and Duke Shen (慎), whose reign lengths in enwiki are conjecture (A.2)',
         '其前有申公、相公、孝公、慎公，英文维基所列在位年数出于推测（A.2）')
note('R000770', 'A minister who killed Duke Ling; killed by King Zhuang of Chu (598 BCE)', '弑陈灵公之大夫；前598年为楚庄王所杀')
note('R000777', 'enwiki\'s table ends his reign in 478 BCE; Chen ended in 479 BCE (span)', '英文维基表作至前478年；陈亡于前479年（存续区间）')

# --- Cai: enwiki list; Shu Du and his first two successors held no marquisate; marquises from Marquis Gong
R('R000778', start=-1045, end='', start_precision='circa', end_precision='unknown', certainty='disputed', title_id='title.count',
  note_en='Took part in the Rebellion of the Three Guards and was exiled; the first three rulers held no marquisate (enwiki)',
  note_zh='参与三监之乱被放逐；前三君未称侯（英文维基）')
add(CAI, 'Marquis Li of Cai', '蔡厉侯', '', -863, title='title.marquis', sp='unknown',
    nen='Preceded by Cai Zhong (Hu), Bo Huang and Marquis Gong, who have no dated reigns (A.2)', nzh='其前有蔡仲（胡）、蔡伯荒、宫侯，在位年代不详（A.2）')
for n in range(779, 801):
    rid = f'R{n:06d}'
    if rid == 'R000792':
        continue
    f = {}
    if rid == 'R000794':
        f = {'start': -522, 'end': -521}
    R(rid, source='enwiki;zhwiki;ctext' if rid == 'R000779' else W, **f)
note('R000793', 'enwiki: 530–522 BCE; counted here from the restoration (529 BCE)', '英文维基作前530—前522年；此处自复国（前529年）起计')
note('R000796', 'Moved the capital to Zhoulai (493 BCE); killed by his ministers (491 BCE)', '前493年迁都州来；前491年为大夫所杀')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, sources
def src_attr(r, src):
    if r['source'] != src:
        r['source'] = src; d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> {src} (checked)", src)
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh=''):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country='CHN', source='enwiki',
                   note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in ([('place.zhaoge', 'Zhaoge', '朝歌', 'Qi County', '淇县', 'Zhaoge || ~Qi County, Henan'),
             ('place.chuqiu_wey', 'Chuqiu', '楚丘', 'Hua County', '滑县', 'zh:楚丘 (卫国) || ~Hua County',
              'Location disputed (Hua County or near Puyang)', '地望有争议（滑县或濮阳附近）'),
             ('place.xincai', 'Xincai', '新蔡', 'Xincai', '新蔡', '~Xincai County'),
             ('place.xiacai', 'Xiacai (Zhoulai)', '下蔡（州来）', 'Fengtai', '凤台', 'Zhoulai || ~Fengtai County')]
             + ([] if SW['D4'] == 'c' else [('place.yewang', 'Yewang', '野王', 'Qinyang', '沁阳', '~Qinyang')])):
    term(*args)
for pid_, req in [('place.qufu', 'zh:鲁国故城 || ~Qufu'), ('place.suiyang', 'zh:宋国故城 || ~Shangqiu'), ('place.diqiu', '~Puyang'),
                  ('place.taoqiu', '~Dingtao District'), ('place.wanqiu', 'Wanqiu || ~Huaiyang District'), ('place.shangcai', 'zh:蔡国故城 || ~Shangcai County')]:
    d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, sp='', ep='', cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert,
                    is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert=''):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=W)
for pid in ALL:
    drop_symbolic(pid)
cap(LU, 'place.qufu', -1042, -249, 'circa', primary='true')
gov(LU, 'gov.mon.feudal', -1042, -249, 'true', 'From 562 BCE the Three Huan lineages held the army and revenues behind the dukes, as Jin\'s ministerial lineages did; '
    'Duke Mu took power back (407 BCE)', '前562年起三桓挟公室分掌军赋，与晋之卿族相类；鲁穆公收回权柄（前407年）')
cap(SONG, 'place.suiyang', -1038, -286, 'circa', primary='true', nen='Shangqiu, the Song capital', nzh='商丘，宋都')
gov(SONG, 'gov.mon.feudal', -1038, -286, 'true', 'Dukes of the Shang royal house ruling through hereditary ministerial lineages', '商王室后裔之宋公，倚世卿而治')
cap(WEY, 'place.zhaoge', -1040, -660, 'circa', primary='true', nen='The former Shang capital', nzh='商之旧都')
cap(WEY, 'place.chuqiu_wey', -658, -629, cert='disputed', nen='After the Di sack of Zhaoge, Duke Dai and Duke Wen were first settled at Cao (漕, 660–658 BCE)',
    nzh='狄破朝歌后，戴公、文公先居漕（前660—前658年）')
cap(WEY, 'place.diqiu', -629, -241 if SW['D4'] != 'c' else -254, nen='Puyang', nzh='濮阳')
if SW['D4'] != 'c':
    cap(WEY, 'place.yewang', -241, -209)
gov(WEY, 'gov.mon.feudal', -1040, WEY_END, 'true', 'Hereditary dukes, from 346 BCE marquises and from 320 BCE lords of a single county', '世袭之公，前346年起为侯，前320年起为一县之君')
cap(CAO, 'place.taoqiu', -1041, -487, 'circa', primary='true')
gov(CAO, 'gov.mon.feudal', -1041, -487, 'true')
cap(CHEN, 'place.wanqiu', -1045, -534, 'circa', primary='true')
cap(CHEN, 'place.wanqiu', -529, -479)
gov(CHEN, 'gov.mon.feudal', -1045, -534, 'true')
gov(CHEN, 'gov.mon.feudal', -529, -479)
cap(CAI, 'place.shangcai', -1045, -531, 'circa', primary='true')
cap(CAI, 'place.xincai', -529, -493)
cap(CAI, 'place.xiacai', -493, -447, nen='Moved under Wu\'s protection', nzh='依吴而迁')
gov(CAI, 'gov.mon.feudal', -1045, -531, 'true')
gov(CAI, 'gov.mon.feudal', -529, -447)
for pid in ALL:                         # routine status rows checked against the enwiki infoboxes (§10 S2)
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group') and not r['source']:
            src_attr(r, 'enwiki')
# present-day codes: CHN confirmed for all six (Cliopatria: all territory in China) - no change

# ------------------------------------------------------------------ 6. relations: Zhou suzerainty (S87 D5); Wey's dependency (D4)
NOTE = ('Nominal suzerainty of the Zhou king over an enfeoffed state (I1 not breached)', '周王对受封诸侯之名义宗主权（未违I1）')
for pid, s, ez_end, why_en, why_zh in [
        (LU, -1042, -256, 'until the end of the Zhou royal domain', '至周王畿亡'),
        (SONG, -1038, -318, 'until Yan took the title king (318 BCE)', '至宋王偃称王（前318年）'),
        (WEY, -1040, -256, 'until the end of the Zhou royal domain', '至周王畿亡'),
        (CAO, -1041, -487, 'until the end of Cao', '至曹亡')]:
    d.add_relation(pid, 'P00043', 'vassal_of', start=s, end=-771, source=W, note_en=NOTE[0], note_zh=NOTE[1])
    d.add_relation(pid, 'P00067', 'vassal_of', start=-770, end=ez_end, source=W, note_en=f'{NOTE[0]}, {why_en}', note_zh=f'{NOTE[1]}，{why_zh}')
for pid, end1, end2 in [(CHEN, -534, -479), (CAI, -531, -447)]:
    d.add_relation(pid, 'P00043', 'vassal_of', start=-1045, end=-771, source=W, note_en=NOTE[0], note_zh=NOTE[1])
    d.add_relation(pid, 'P00067', 'vassal_of', start=-770, end=end1, source=W, note_en=NOTE[0], note_zh=NOTE[1])
    d.add_relation(pid, 'P00067', 'vassal_of', start=-529, end=end2, source=W, note_en=NOTE[0] + ', after the restoration', note_zh=NOTE[1] + '，复国以后')
if SW['D4'] == 'c':
    pass
elif SW['D4'] == 'a':
    d.add_relation(WEY, 'P00096', 'vassal_of', start=-252, end=-241, source=WS,
                   note_en='Wei killed Lord Huai (254 BCE) and installed his own son-in-law, Lord Yuan (252 BCE)', note_zh='魏杀卫怀君（前254年），立其婿卫元君（前252年）')
    d.add_relation(WEY, 'P00060', 'vassal_of', start=-241, end=-209, source=WS,
                   note_en='Qin took Puyang and moved the lord to Yewang (241 BCE); a client without foreign relations until deposed (209 BCE)',
                   note_zh='秦取濮阳，徙卫君于野王（前241年）；无外交之附庸，至前209年被废')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def meas(sid, a, ay, am, acert, nen, nzh):
    p = round(a * DENS / 1000, 3)
    a_, p_ = f'{float(a):g}', f'{float(p):g}'
    d.set_measure(sid, area_kkm2=a_, area_year=ay, area_method=am, area_source='cliopatria', area_certainty=acert,
                  population_m=p_, population_year=ay, population_method='derived', population_source='seshat;cliopatria', population_certainty='disputed',
                  note_en=nen + f' Population derived: {a:g} thousand km² × {DENS}/km² (S87 D8) = {p:g} M; the uniform density probably understates the central plain.',
                  note_zh=nzh + f'人口为推算：{a:g}千平方公里×每平方公里{DENS}人（S87 D8）＝{p:g}百万；统一密度或低估中原人口。',
                  source='cliopatria;seshat')
CL, CLZ = 'Cliopatria (gis): the largest snapshot area in the phase.', 'Cliopatria（gis）：本阶段最大快照面积。'
EST, ESTZ = 'Estimate: Cliopatria\'s first snapshot (750 BCE) applied to the earlier phase.', '估计：以Cliopatria最早快照（前750年）之面积用于此前阶段。'
MEAS = {
    LU: [(43.7, -807, 'estimate'), (43.7, -750, 'gis'), (43.7, -722, 'gis'), (43.7, -662, 'gis'), (43.7, -562, 'gis'), (43.7, -517, 'gis'), (39.3, -407, 'gis')],
    SONG: [(22.6, -750, 'estimate'), (22.6, -710, 'gis'), (22.6, -650, 'gis'), (22.6, -636, 'gis'), (34.2, -383, 'gis'), (34.7, -350, 'gis'), (34.7, -318, 'gis')],
    WEY: [(7.04, -813, 'estimate'), (7.04, -750, 'gis'), (7.04, -719, 'gis'), (7.04, -660, 'gis'), (7.04, -559, 'gis'), (6.95, -478, 'gis'), (5.81, -284, 'gis'), (5.81, -252, 'gis')],
    CAO: [(4.02, -760, 'estimate'), (4.02, -750, 'gis'), (4.02, -632, 'gis'), (4.02, -515, 'gis')],
    CHEN: [(5.05, -750, 'estimate'), (5.05, -707, 'gis'), (5.05, -599, 'gis'), (5.05, -529, 'gis')],
    CAI: [(3.68, -750, 'estimate'), (3.68, -684, 'gis'), (3.68, -543, 'gis'), (3.68, -529, 'gis'), (3.68, -493, 'gis')]}
LEG = {r['scope_id'] for r in d.t['measures'] if r['scope_id'] in ALL}
for pid, rows in MEAS.items():
    for sid, (a, y, m) in zip(PH[pid], rows):
        if m == 'estimate':
            meas(sid, a, y, 'estimate', 'disputed', EST, ESTZ)
        else:
            extra_en = extra_zh = ''
            if pid in (CHEN, CAI, CAO):
                extra_en, extra_zh = ' Cliopatria maps only the core around the capital.', 'Cliopatria仅绘都城周边核心区。'
            meas(sid, a, y, 'gis', 'probable', CL + extra_en, CLZ + extra_zh)
if SW['D4'] != 'c':
  meas(PH[WEY][8], 1.5, -241, 'estimate', 'disputed', 'Estimate: the single county of Yewang, far smaller than the 5.8 thousand km² Cliopatria maps around Puyang to 248 BCE.',
     '估计：野王一县，远小于Cliopatria至前248年所绘濮阳一带之5.8千平方公里。')
for pid in ALL:
    if pid in LEG:
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;seshat')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
d.link_event('E00014', WEY, 'affected', source=W, note_en='Wey was created for Kangshu in the former Shang heartland', note_zh='平乱后封康叔于殷故地')
d.link_event('E00014', CAI, 'party', source=W, note_en='Shu Du of Cai was one of the Three Guards', note_zh='蔡叔度为三监之一')
d.link_event('E00022', CAO, 'affected', 'phase', source=W, note_en='Jin took Cao and captured Duke Gong before the battle', note_zh='战前晋入曹，执曹共公')
d.link_event('E00022', WEY, 'affected', source=W, note_en='Jin occupied Wey and drove out Duke Cheng', note_zh='晋取卫，卫成公出奔')
d.link_event('E00022', SONG, 'party', source=W, note_en='Jin went to war to relieve Song from Chu\'s siege', note_zh='晋为救宋而战')
d.link_event('E00022', CHEN, 'party', source=W, note_en='Fought on the side of Chu', note_zh='从楚而战')
d.link_event('E00031', CAI, 'party', source=W, note_en='Marquis Zhao of Cai joined Wu against Chu', note_zh='蔡昭侯联吴伐楚')
ev("Boyu's usurpation", '伯御之乱', 'evt.succession', -807, -796, [(LU, 'party', 'phase')],
   'Boyu killed Duke Yi of Lu and ruled until King Xuan of Zhou attacked Lu, killed him and installed Duke Xiao.', '伯御弑鲁懿公自立，至周宣王伐鲁诛之，立鲁孝公。', src='zhwiki;enwiki')
ev('Battle of Changshao', '长勺之战', 'evt.battle', -684, -684, [(LU, 'party'), ('P00045', 'party')],
   'Lu, advised by Cao Gui, defeated the invading army of Qi.', '鲁用曹刿之谋，击败来犯之齐军。')
ev("Qingfu's disorders", '庆父之乱', 'evt.succession', -662, -660, [(LU, 'party', 'phase')],
   'Qingfu had two heirs of Duke Zhuang killed (662, 660 BCE); Ji You enthroned Duke Xi and the Three Huan lineages rose.', '庆父先后弑子般、鲁湣公（前662、前660年）；季友立鲁僖公，三桓由此兴起。', src='zhwiki;enwiki')
ev('Division of the ducal house of Lu', '三分公室', 'evt.reform', -562, -562, [(LU, 'party', 'phase')],
   'The Jisun, Mengsun and Shusun divided the ducal army and its levies among themselves; in 537 BCE they divided them four ways.', '季孙、孟孙、叔孙三家三分鲁之公室军赋；前537年又四分公室。', src='zhwiki;enwiki')
ev("Exile of Duke Zhao of Lu", '鲁昭公出奔', 'evt.coup', -517, -510, [(LU, 'party', 'phase')],
   'Duke Zhao attacked the Jisun, was defeated by the three lineages and fled to Qi; he died in exile at Ganhou (510 BCE).', '鲁昭公攻季孙氏，为三家所败，奔齐；前510年卒于乾侯。', src='zhwiki;enwiki')
ev('Demolition of the Three Strongholds', '堕三都', 'evt.reform', -498, -498, [(LU, 'party')],
   'Confucius, as minister of justice, had the walled seats of the three lineages pulled down; the campaign stalled at Cheng.', '孔子为司寇，主张拆毁三家都邑城墙；至郕而止。', src='zhwiki;enwiki')
ev('Chu annexation of Lu', '楚灭鲁', 'evt.annexation', -249, -249, [(LU, 'affected', 'end'), ('P00044', 'party')],
   'King Kaolie of Chu annexed Lu; Duke Qing became a commoner.', '楚考烈王灭鲁，鲁顷公废为庶人。')
ev("Hua Du's coup", '华督之乱', 'evt.coup', -710, -710, [(SONG, 'party', 'phase')],
   'The minister Hua Du killed Kong Fujia and Duke Shang, and enthroned Duke Zhuang.', '大夫华督杀孔父嘉与宋殇公，立宋庄公。', src='zhwiki;enwiki')
ev('Battle of Hong', '泓之战', 'evt.battle', -638, -638, [(SONG, 'party'), ('P00044', 'party')],
   'Duke Xiang of Song would not attack Chu while it crossed the Hong river and was routed; his bid for hegemony ended.', '宋襄公不肯半渡而击楚军，遂大败，图霸之业告终。')
ev('Siege of Song', '楚围宋', 'evt.siege', -595, -594, [(SONG, 'party'), ('P00044', 'party')],
   'Chu besieged Shangqiu for nine months; Song held out and made peace on equal terms.', '楚围商丘九月，宋坚守，终以平等之约讲和。', src='zhwiki;enwiki')
ev('Peace conference of 546 BCE', '弭兵之会', 'evt.congress', -546, -546, [(SONG, 'party', 'phase'), ('P00050', 'party'), ('P00044', 'party'), (LU, 'party'), (WEY, 'party'), (CAO, 'party'), (CHEN, 'party'), (CAI, 'party')],
   'At a conference at Song called by Xiang Xu, Jin and Chu agreed to share leadership of the Zhou states, bringing decades of relative peace.',
   '宋向戌召集弭兵之会，晋楚共为诸侯盟主，此后数十年相对和平。', src='zhwiki;enwiki')
ev('Song annexation of Cao', '宋灭曹', 'evt.annexation', -487, -487, [(CAO, 'affected', 'end'), (SONG, 'party')],
   'Duke Jing of Song conquered Cao and took Bo Yang prisoner; Jin sent no help.', '宋景公灭曹，俘曹伯阳；晋未救。')
ev('Usurpation of Song by Dai', '戴氏取宋', 'evt.coup', -370, -369, [(SONG, 'party', 'phase')],
   'Ticheng of the Dai branch seized the throne from Duke Huan II; his brother Yan later ruled as king.', '戴氏剔成自宋桓侯夺位；其弟偃后称王。', src='zhwiki;enwiki')
ev('Qi conquest of Song', '齐灭宋', 'evt.annexation', -286, -286, [(SONG, 'affected', 'end'), ('P00045', 'party')],
   'King Min of Qi, with Chu and Wei, conquered Song; King Yan fled to Wei and died there.', '齐湣王联合楚、魏灭宋，宋王偃奔魏而死。')
ev('Di invasion of Wey', '狄人灭卫', 'evt.invasion', -660, -658, [(WEY, 'affected', 'phase'), ('P00045', 'party')],
   'The Di defeated Wey at Xingze, killed Duke Yi and sacked Zhaoge; Duke Huan of Qi refounded Wey at Chuqiu (658 BCE).', '狄人败卫于荧泽，杀卫懿公，破朝歌；齐桓公助卫复国于楚丘（前658年）。', src='zhwiki;enwiki')
ev("Expulsion of Duke Xian of Wey", '卫献公出奔', 'evt.coup', -559, -547, [(WEY, 'party', 'phase')],
   'The ministers Sun Linfu and Ning Zhi drove out Duke Xian and enthroned Duke Shang; Duke Xian returned in 547 BCE.', '孙林父、宁殖逐卫献公，立卫殇公；前547年献公复位。', src='zhwiki;enwiki')
ev("Kuaikui's coup", '蒯聩之乱', 'evt.succession', -480, -478, [(WEY, 'party', 'phase')],
   'Kuaikui seized the throne from his son Duke Chu (Zilu died in the fighting); he was killed in 478 BCE and Duke Chu returned.', '蒯聩自其子卫出公夺位（子路死于此乱）；前478年蒯聩被杀，出公复位。', src='zhwiki;enwiki')
ev("Reduction of Wey's title", '卫贬号', 'evt.reform', -346, -346, [(WEY, 'party', 'phase')],
   'The ruler of Wey reduced his title from duke to marquis (346 BCE) and later to lord (320 BCE), keeping only Puyang.', '卫君自贬号为侯（前346年），后又贬为君（前320年），仅保濮阳。', src=WS)
if SW['D4'] == 'c':
    ev("Wei's killing of Lord Huai of Wey", '魏杀卫怀君', 'evt.assassination', -254, -254, [(WEY, 'affected', 'end'), ('P00096', 'party')],
       'Lord Huai of Wey, visiting the Wei court, was imprisoned and killed; Wei installed Lord Yuan (252 BCE), and Wey lived on only as a dependency.',
       '卫怀君朝魏，魏囚杀之；魏立卫元君（前252年），卫此后仅为附庸。', src=WS)
ev("Qin capture of Puyang", '秦拔濮阳', 'evt.invasion', -241, -241, ([] if SW['D4'] == 'c' else [(WEY, 'affected', 'phase')]) + [('P00060', 'party')],
   'Qin took Puyang into its Dong commandery and moved the lord of Wey to Yewang.', '秦取濮阳置东郡，徙卫君于野王。', src=WS)
ev('Deposition of Lord Jiao of Wey', '秦二世废卫君角', 'evt.annexation', -209, -209, ([] if SW['D4'] == 'c' else [(WEY, 'affected', 'end')]) + [('P00060', 'party')],
   'The Second Emperor of Qin made Lord Jiao a commoner, ending the last Zhou vassal state.', '秦二世废卫君角为庶人，周代最后之诸侯国至此而绝。', src=WS)
ev('Capture of Duke Dao of Cao', '宋执曹悼公', 'evt.invasion', -515, -515, [(CAO, 'affected', 'phase'), (SONG, 'party')],
   'Duke Jing of Song detained Duke Dao of Cao, who died a prisoner in Song.', '宋景公拘执曹悼公，悼公卒于宋。')
ev("Chen Tuo's coup", '陈佗之乱', 'evt.succession', -707, -706, [(CHEN, 'party', 'phase')],
   'Chen Tuo killed the heir of Duke Huan and took the throne; Cai killed him the next year.', '陈佗杀陈桓公太子自立；次年为蔡所杀。', src='zhwiki;enwiki')
ev('Xia Zhengshu affair', '夏征舒之乱', 'evt.invasion', -599, -598, [(CHEN, 'affected', 'phase'), ('P00044', 'party')],
   'Xia Zhengshu killed Duke Ling; King Zhuang of Chu killed him and annexed Chen as a county, then restored it on Shen Shushi\'s advice.', '夏征舒弑陈灵公；楚庄王诛之，以陈为县，后从申叔时之谏复封陈。', src='zhwiki;enwiki')
ev('Chu annexation of Chen (534 BCE)', '楚灭陈（前534年）', 'evt.annexation', -534, -534, [(CHEN, 'affected', 'end'), ('P00044', 'party')],
   'King Ling of Chu used a succession dispute to annex Chen and set Chuan Fengxu over it.', '楚灵王借陈之继嗣之争灭陈，以穿封戌为陈公。', src='zhwiki;enwiki')
ev('Restoration of Chen and Cai', '楚平王复陈蔡', 'evt.restoration', -529, -529, [(CHEN, 'affected', 'start'), (CAI, 'affected', 'start'), ('P00044', 'party')],
   'King Ping of Chu, newly enthroned, restored Chen and Cai under their own ruling houses.', '楚平王即位，复封陈、蔡二国。', src='zhwiki;enwiki')
ev('Chu annexation of Chen (479 BCE)', '楚灭陈（前479年）', 'evt.annexation', -479, -479, [(CHEN, 'affected', 'end'), ('P00044', 'party')],
   'King Hui of Chu annexed Chen and killed Duke Min.', '楚惠王灭陈，杀陈湣公。')
ev('Battle of Shen', '莘之战', 'evt.battle', -684, -684, [(CAI, 'affected', 'phase'), ('P00044', 'party')],
   'King Wen of Chu defeated Cai at Shen and captured Marquis Ai.', '楚文王败蔡师于莘，俘蔡哀侯。', src='zhwiki;enwiki')
ev('Qi invasion of Cai', '齐伐蔡', 'evt.invasion', -656, -656, [(CAI, 'affected'), ('P00045', 'party'), ('P00044', 'party')],
   'Duke Huan of Qi led the states against Cai and then confronted Chu, ending in the covenant of Shaoling.', '齐桓公率诸侯伐蔡，进而伐楚，订召陵之盟。', src='zhwiki;enwiki')
ev('Murder of Marquis Jing of Cai', '蔡世子般弑君', 'evt.assassination', -543, -543, [(CAI, 'party', 'phase')],
   'Marquis Jing\'s heir Ban killed his father, reportedly over the heir\'s wife, and ruled as Marquis Ling.', '蔡景侯世子般弑父，即蔡灵侯。', src='zhwiki;enwiki')
ev('Chu annexation of Cai (531 BCE)', '楚灭蔡（前531年）', 'evt.annexation', -531, -531, [(CAI, 'affected', 'end'), ('P00044', 'party')],
   'King Ling of Chu lured Marquis Ling of Cai to a feast, killed him and annexed Cai.', '楚灵王诱蔡灵侯赴宴而杀之，遂灭蔡。', src='zhwiki;enwiki')
ev('Chu annexation of Cai (447 BCE)', '楚灭蔡（前447年）', 'evt.annexation', -447, -447, [(CAI, 'affected', 'end'), ('P00044', 'party')],
   'King Hui of Chu took Xiacai and ended Cai.', '楚惠王取下蔡，蔡亡。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
for pid, name, qid, nen, nzh in [
        (LU, 'Lu', 'Q555994', 'Snapshots 750–248 BCE', '快照为前750—前248年'),
        (SONG, 'Song', 'Q7462', 'Snapshots 750–285 BCE', '快照为前750—前285年'),
        (WEY, 'Wey', 'Q1147897', 'Snapshots 750–248 BCE; the Yewang years (241–209 BCE) are not mapped', '快照为前750—前248年；野王时期（前241—前209年）未绘'),
        (CAO, 'Cao', 'Q204077', 'Snapshots 750–451 BCE, beyond the end of Cao (487 BCE)', '快照为前750—前451年，晚于曹亡（前487年）'),
        (CHEN, 'Chen', 'Q1069690', 'Snapshots 750–451 BCE, beyond the end of Chen (479 BCE); no gap shown for 534–529 BCE', '快照为前750—前451年，晚于陈亡（前479年）；未示前534—前529年之中断'),
        (CAI, 'Cai', 'Q1025803', 'Snapshots 750–451 BCE; no gap shown for 531–529 BCE', '快照为前750—前451年；未示前531—前529年之中断')]:
    d.set_crosswalk(pid, name, relation='same', wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared:
#     #1 Western Han, #6 Western Qin, #14 Old Kingdom Egypt; S87 Qi and Jin for the Zhou states). Duration/Area/Population computed.
LE, LZ = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
C_LE = lambda what_en='ordinary for a Zhou fief.', what_zh='周代封国一般水平。': G('C', LE + what_en, LZ + what_zh)
TQ = G('C', 'The standard bronze technology of the Zhou states.', '诸侯通行之青铜技术。')
TQ_L = G('C', LE + 'the standard bronze technology of the Zhou states.', LZ + '诸侯通行之青铜技术。')
EQ = G('C', 'An ordinary agrarian economy of the central plain.', '中原一般农业经济。')
SQ = G('C', 'Ordinary for the Zhou states; no recorded relief or unusual burdens.', '诸侯一般水平；无特别之赈济或苛役记载。')
DEP_M = G('D', 'No army of note; it depended on stronger neighbours for its survival.', '无可称之军力；仰赖强邻存续。')
FIEF = dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=TQ_L, gov=C_LE('rule through the enfeoffed lineage under the Zhou king.', '受封宗族在周王之下统治。'), soc=C_LE())
RAT = {}
RAT[LU] = [
    dict(FIEF, cult=G('B', 'Held the royal rites granted to the heirs of the Duke of Zhou; later called the keeper of Zhou ritual.', '受赐周公之后之天子礼乐；后世称“周礼尽在鲁”。')),
    dict(econ=EQ, mil=C_LE('a royal army invaded Lu to remove Boyu.', '周宣王兴师入鲁诛伯御。'), cult=G('B', 'Kept the Zhou royal rites at Qufu.', '曲阜保有周之礼乐。'),
         tech=TQ, gov=G('C', 'A usurpation ended by royal intervention; the king chose the next duke.', '篡位为周王所平，并由周王择立新君。'), soc=SQ),
    dict(econ=EQ, mil=G('B', 'Defeated Qi and Song several times and won at Changshao (684 BCE).', '屡败齐、宋，长勺之战（前684年）获胜。'),
         cult=G('B', 'The Lu court chronicle kept from 722 BCE became the Spring and Autumn Annals.', '自前722年所记鲁史，即后之《春秋》。'),
         tech=TQ, gov=G('C', 'Ducal rule disturbed by two regicides (712, 694 BCE).', '公室统治两度遭弑（前712、前694年）。'), soc=SQ),
    dict(econ=G('B', 'Taxed land by area (594 BCE), an early step away from the well-field system.', '初税亩（前594年），为突破井田制之早期举措。'),
         mil=G('C', 'A middle-ranking army, usually allied with Jin against Qi.', '中等兵力，多联晋以抗齐。'), cult=G('B', 'The Lu chronicle and court rituals continued; Zang Wenzhong was famed for learning.', '鲁史与宫廷礼乐延续；臧文仲以博学著称。'),
         tech=TQ, gov=G('C', 'The Three Huan lineages took the chief offices from Duke Xi onwards.', '自僖公以后三桓执掌要职。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'The Three Huan divided the ducal army (562 BCE) and later its levies four ways (537 BCE).', '三桓三分公室军（前562年），后又四分（前537年）。'),
         cult=G('B', 'Confucius was born (551 BCE) and educated in Lu\'s ritual tradition.', '孔子生于鲁（前551年），受鲁之礼乐传统熏陶。'),
         tech=TQ, gov=G('C', 'The dukes reigned while the Jisun lineage controlled revenue and troops.', '鲁公在位，而季孙氏掌握赋税与兵员。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'A middle-ranking army under the Jisun; no major wars won or lost.', '季孙氏统兵，中等兵力；无重大胜败。'),
         cult=G('S', 'Confucius taught in Lu; Confucianism shaped government, education and family across China, Korea, Japan and Vietnam.', '孔子在鲁讲学；儒学塑造中、朝、日、越之政治、教育与家庭。'),
         tech=TQ, gov=G('C', 'Duke Zhao died in exile; the Jisun governed, with Confucius briefly in office.', '鲁昭公卒于外；季孙氏执政，孔子短暂出仕。'), soc=SQ),
    dict(econ=EQ, mil=G('D', 'Lost lands to Qi and Chu; a minor power among the Warring States.', '失地于齐、楚；战国时期之小国。'),
         cult=G('B', 'Mozi came from Lu, and the Confucian schools kept their centre at Qufu.', '墨子出于鲁，儒家学派仍以曲阜为中心。'),
         tech=TQ, gov=G('C', 'Duke Mu took power back from the ministerial lineages.', '鲁穆公自卿族收回权柄。'), soc=SQ)]
RAT[SONG] = [
    dict(FIEF, cult=G('B', 'Kept the Shang ancestral sacrifices as heirs of the former dynasty; the Odes of Shang.', '以商之后裔奉商祀；《商颂》。')),
    dict(econ=EQ, mil=G('C', 'Fought Zheng and Lu with mixed results.', '与郑、鲁交战，互有胜负。'), cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
         tech=TQ, gov=G('C', 'Hua Du\'s murder of Duke Shang began a run of court killings.', '华督弑殇公，开宫廷屡弑之端。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Sought to lead the states but was routed by Chu at Hong (638 BCE).', '图霸诸侯，泓之战（前638年）为楚所败。'), cult=G('C', 'Remembered for Duke Xiang\'s code of chivalrous warfare.', '以宋襄公之“仁义之师”见称。'),
         tech=TQ, gov=G('C', 'Ordinary ducal rule with ministerial lineages.', '公室与世卿共治，一般水平。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Withstood Chu\'s nine-month siege of Shangqiu (595–594 BCE).', '抵御楚军围商丘九月（前595—前594年）。'), cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
         tech=TQ, gov=G('C', 'Ministerial lineages such as the Hua and Yue shared power with the dukes.', '华氏、乐氏等世卿与宋公共掌国政。'), soc=SQ),
    dict(econ=G('B', 'Tao, taken from Cao (487 BCE), became the chief market of the central plain.', '前487年取自曹之陶，成为中原最大市场。'), mil=G('C', 'Held its own against Zheng and Chu.', '与郑、楚相持。'),
         cult=G('B', 'Hosted the peace conference of 546 BCE; Mozi\'s followers defended Song against Chu.', '主办弭兵之会（前546年）；墨家助宋守城抗楚。'),
         tech=TQ, gov=G('C', 'Ducal rule with powerful ministers; the Huang lineage\'s coup of 469 BCE.', '公室与强卿共治；前469年有皇氏之变。'), soc=SQ),
    dict(econ=G('B', 'Tao and Shangqiu remained major markets.', '陶与商丘仍为大市。'), mil=G('C', 'A middle power among the Warring States.', '战国时期之中等国家。'),
         cult=G('B', 'Zhuang Zhou, an official at Meng in Song, wrote the core of the Zhuangzi.', '庄周为宋蒙之漆园吏，著《庄子》内篇。'),
         tech=TQ, gov=G('C', 'The Dai branch seized the throne (369 BCE).', '戴氏夺位（前369年）。'), soc=SQ),
    dict(econ=G('B', 'Tao and Shangqiu remained major markets.', '陶与商丘仍为大市。'), mil=G('B', 'King Yan defeated Qi, Chu and Wei and annexed Teng.', '宋王偃败齐、楚、魏，灭滕。'),
         cult=G('B', 'Zhuang Zhou\'s work continued at Meng.', '庄周于蒙继续著述。'), tech=TQ,
         gov=G('C', 'King Yan ruled as a king among the Warring States.', '宋王偃以王号立于战国诸国之间。'),
         soc=G('D', 'King Yan is remembered as a tyrant; Qi, Chu and Wei partitioned Song (286 BCE).', '宋王偃以暴君见称；前286年宋为齐、楚、魏所分。'))]
RAT[WEY] = [
    dict(FIEF, gov=G('C', LE + 'the rank was raised from count to marquis under King Yi.', LZ + '周夷王时由伯升为侯。')),
    dict(econ=EQ, mil=G('B', 'Duke Wu helped King Ping restore the Zhou court (770 BCE); Wey was among the leading states.', '卫武公助周平王东迁（前770年）；卫为强国之一。'),
         cult=G('B', 'The Odes of Bei, Yong and Wei, and Duke Wu\'s own poem in the Shijing.', '《诗经》邶、鄘、卫风，及卫武公自作之诗。'),
         tech=TQ, gov=G('B', 'Duke Wu\'s 55-year reign, remembered as a model of ministerial counsel heeded.', '卫武公在位55年，以纳谏见称。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Joined wars against Zheng; Duke Yi\'s neglect left the army weak.', '参与伐郑；懿公荒政，兵力衰弱。'),
         cult=G('B', 'Many of the Odes of Wey date from these courts.', '《卫风》诸篇多出于此期宫廷。'),
         tech=TQ, gov=G('D', 'Zhouyu\'s regicide (719 BCE) and Duke Hui\'s expulsion (696–688 BCE).', '州吁弑君（前719年）与卫惠公出奔（前696—前688年）。'), soc=SQ),
    dict(econ=G('C', 'Duke Wen rebuilt the economy at Chuqiu, encouraging farming, crafts and trade.', '卫文公于楚丘重建经济，务材训农、通商惠工。'),
         mil=G('D', 'The Di destroyed Wey (660 BCE); it survived only through Qi\'s help.', '狄人灭卫（前660年）；赖齐之助而存。'), cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'),
         tech=TQ, gov=G('C', 'Restored ducal rule; Jin occupied Wey briefly (632 BCE).', '公室复立；前632年一度为晋所占。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'A middle-ranking state, usually with Jin.', '中等国家，多从晋。'),
         cult=G('B', 'Confucius lived in Wey for years; Qu Boyuan and Shi Yu served Duke Ling.', '孔子居卫多年；蘧伯玉、史鱼事卫灵公。'),
         tech=TQ, gov=G('C', 'The Sun lineage drove out Duke Xian; the Kuaikui succession war followed.', '孙氏逐卫献公；其后有蒯聩之乱。'), soc=SQ),
    dict(econ=EQ, mil=DEP_M, cult=G('B', 'Wu Qi and Shang Yang, the reformers of Chu and Qin, were natives of Wey.', '楚、秦变法者吴起、商鞅皆为卫人。'),
         tech=TQ, gov=G('C', 'A small duchy keeping its rites between Wei, Zhao and Qi.', '于魏、赵、齐之间保其宗庙之小国。'), soc=SQ),
    dict(econ=C_LE('a single county around Puyang.', '濮阳一县。'), mil=DEP_M, cult=C_LE(), tech=TQ_L,
         gov=G('D', 'The rulers reduced their titles to marquis and lord to avoid notice; only Puyang remained.', '国君自贬为侯、为君以求自保；仅余濮阳。'), soc=C_LE()),
    dict(econ=C_LE('a single county around Puyang.', '濮阳一县。'), mil=DEP_M, cult=C_LE(), tech=TQ_L,
         gov=G('D', 'A dependency of Wei, whose king chose its lord.', '魏之附庸，其君由魏王所立。'), soc=C_LE()),
    dict(econ=C_LE('a single county at Yewang.', '野王一县。'), mil=DEP_M, cult=C_LE(), tech=TQ_L,
         gov=G('D', 'A client of Qin without foreign relations, kept for its ancestral sacrifices.', '无外交之秦附庸，仅存宗祀。'), soc=C_LE())]
RAT[CAO] = [
    dict(FIEF),
    dict(econ=EQ, mil=C_LE('a small state seldom at war on its own account.', '小国，鲜有自主之战事。'), cult=C_LE(), tech=TQ,
         gov=G('C', 'Duke Mu seized power by killing his brother (760 BCE); long reign of Duke Huan.', '曹穆公杀兄自立（前760年）；桓公长期在位。'), soc=SQ),
    dict(econ=EQ, mil=G('D', 'Jin captured Duke Gong (632 BCE) and gave Cao lands to Song.', '晋俘曹共公（前632年），割曹地予宋。'), cult=C_LE(), tech=TQ,
         gov=G('C', 'Ordinary ducal rule as a follower of Jin.', '从晋之公室，一般水平。'), soc=SQ),
    dict(econ=EQ, mil=G('D', 'Song captured Duke Dao (515 BCE) and annexed Cao (487 BCE).', '宋执曹悼公（前515年），灭曹（前487年）。'), cult=C_LE(), tech=TQ,
         gov=G('D', 'Two dukes were murdered in turn (510, 506 BCE).', '两君相继被弑（前510、前506年）。'), soc=SQ)]
RAT[CHEN] = [
    dict(FIEF),
    dict(econ=EQ, mil=G('C', 'A small state allied by turns with Zheng, Qi and Chu.', '小国，先后依附郑、齐、楚。'),
         cult=G('C', 'Ten odes of Chen are in the Shijing.', '《诗经》存《陈风》十篇。'), tech=TQ,
         gov=G('C', 'Chen Tuo\'s coup (707 BCE) and later court disorders.', '陈佗之乱（前707年）及其后之宫廷纷乱。'), soc=SQ),
    dict(econ=EQ, mil=DEP_M, cult=G('C', 'Part of the Zhou literate tradition with ordinary output.', '属周代书面传统，成就一般。'), tech=TQ,
         gov=G('C', 'A Chu satellite after King Zhuang\'s intervention (598 BCE).', '楚庄王干预（前598年）后为楚之附从。'), soc=SQ),
    dict(econ=C_LE(), mil=DEP_M, cult=C_LE(), tech=TQ_L,
         gov=G('C', 'Restored by Chu (529 BCE) and annexed by it (479 BCE).', '为楚所复（前529年），又为楚所灭（前479年）。'), soc=C_LE())]
RAT[CAI] = [
    dict(FIEF),
    dict(econ=EQ, mil=G('D', 'Chu captured Marquis Ai at Shen (684 BCE); Cai served Chu and Jin by turns.', '楚于莘俘蔡哀侯（前684年）；蔡于楚、晋之间反复依附。'), cult=C_LE(), tech=TQ,
         gov=G('C', 'Ordinary marquisal rule between Chu and the northern hegemons.', '于楚与北方霸主之间之侯国，一般水平。'), soc=SQ),
    dict(econ=EQ, mil=DEP_M, cult=C_LE(), tech=TQ,
         gov=G('D', 'Marquis Ling murdered his father; Chu lured and killed him (531 BCE).', '蔡灵侯弑父；前531年为楚诱杀。'), soc=SQ),
    dict(econ=EQ, mil=G('C', 'Joined Wu in the invasion of Chu that took Ying (506 BCE).', '联吴伐楚，攻入郢都（前506年）。'), cult=C_LE(), tech=TQ,
         gov=G('C', 'Restored by Chu (529 BCE), then turned to Wu.', '为楚所复（前529年），后转而依吴。'), soc=SQ),
    dict(econ=EQ, mil=DEP_M, cult=G('C', 'Bronzes from Marquis Zhao\'s tomb at Shou County show the Cai court\'s workshops.', '寿县蔡昭侯墓青铜器显示蔡国宫廷作坊水平。'), tech=TQ,
         gov=G('C', 'Moved to Zhoulai under Wu\'s protection (493 BCE); Marquis Zhao was killed by his ministers (491 BCE).', '依吴迁州来（前493年）；蔡昭侯为大夫所杀（前491年）。'), soc=SQ)]
if SW['D4'] == 'c':
    RAT[WEY] = RAT[WEY][:7]
for pid, rows in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows), (pid, len(ids), len(rows))
    for sid, g in zip(ids, rows):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        d.set_rating(sid, source=WS if pid == WEY else ('enwiki;zhwiki;britannica' if pid == LU else 'enwiki;zhwiki'), rated_on='2026-11-08', **f)
    d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
