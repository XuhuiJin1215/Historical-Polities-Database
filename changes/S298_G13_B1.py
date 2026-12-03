"""S298 — S3-G13-B1: the Sahel empires to c. 1600 — the Ghana Empire (P00166), the Gao Empire (P00281), Takrur (P00232), the Sosso Empire
(P00554) and the Mali Empire (P00582). Standards v1.60; S297 screening (C002 the legacy line; C003 Tadmakka, C009 Silla, C010 the Soninke
successor states and C012 Lam Termess, Lam Taaga and Futa Kingi tested).
Every ruler row checked against the English Wikipedia articles and their lists ("Keita dynasty" rendered tables and the mansa infoboxes,
"Ghana Empire" § List of rulers, "Za dynasty", "Gao Empire", "Takrur", "War Jabi", "Sosso Empire") and against the History Files king lists
("Manden Kurufa / Mali Empire", "Old Ghana / Wagadou", "Songhai" with the Za of Gao), read 2026-11-24. WorldStatesmen has no list for the
medieval Sahel (its Mali pages begin with Segu and Masina).
Spans, re-phasing, dated attributes, per-phase measures, events, names, records, relations, crosswalk (Cliopatria v0.21, cloned 2026-11-24)
and ratings (rubric v2.1; anchor no. 17 P00582-02 kept). No flags (none attested, §7c); no administrations (W10: the Sahel passes from polity
to polity; Mali's provinces and vassal kingdoms are members, recorded in S297, X1258).
PROPOSED 2026-11-24 (S298). Report notes/sessions/2026-11-24-S298-G13-B1.md. Templates: changes/S285_G12_B1.py, changes/S296_G12_B12.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The end of the Mali Empire: 'a' c. 1610, the division of Manden among the three sons of Mahmud IV (no single Keita ruled it again;
     enwiki, Cliopatria 1611); the Niani–Kangaba remnant and Mama Maghan (c. 1660–1670) recorded with the Keita successor kingdoms (i4)
     and 1670 kept as the nominal end | 'b' 1670 kept (the sack of Niani by Ségou), with a remnant phase c. 1610–1670.
  D2 The legacy Ghana list: 'a' only the kings named by al-Bakri (Bassi, Tunka Manin) are entered; Dyabe Cisse (the legendary founder),
     the Jariso kings of Tautain's oral list (Kambine Diaresso to Birama, with Delafosse's invented dates) and Diara Kante (Delafosse's
     construction, without evidence: enwiki "Sosso Empire") are deleted | 'b' the Tautain list kept as floruit rows, disputed.
  D3 Tenguella's Futa Kingi (c. 1464–1512): 'a' the first phase of the Empire of Great Fulo (P00769): the same house (Tenguella and his son
     Koli), the Portuguese "Great Fulo" for both, Koli's war continued without a break and re-took Kingi; the start c. 1464 set when
     P00769 is treated in B6 (carried; no data change here) | 'b' a polity of its own (c. 1464–1512), added in B6.
Run from the repo root:  python changes/S298_G13_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S298')
DATE = '2026-11-24'
W, CLIO = 'enwiki', 'cliopatria'
GH, GAO, TK, SO, ML = 'P00166', 'P00281', 'P00232', 'P00554', 'P00582'
ALMO, SONG, FULO = 'P00478', 'P00731', 'P00769'
ALL = (GH, GAO, TK, SO, ML)
TAG = ('S3-G13-B1 (S298): ', 'S3-G13-B1（S298）：')
F, T = 'false', 'true'
C, PR, DI = 'certain', 'probable', 'disputed'
CI, FL, CE, UN = 'circa', 'floruit', 'century', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-24)
S = dict(
    SH=('enwiki_sahel_g13b1', 'English Wikipedia, "Ghana Empire" (History; Government § List of rulers), "Gao Empire", "Za dynasty", "Takrur", "War Jabi", '
        '"Lebi ibn War Jabi", "Sosso Empire", "Soumaoro Kanté", "Mali Empire" (History, Territorial administration, Population), "Keita dynasty" (rendered '
        'tables), "Mansa (title)", the infoboxes of the mansa articles, "Sundiata Keita", "Silla (Senegal River Valley)", "Essouk", "Kingdom of Diarra", "Méma", '
        '"Diafounou", "Guidimakha", "Kaniaga", "Tenguella", "Empire of Great Fulo" (read through the API in the built-in browser, S298)',
        'https://en.wikipedia.org/wiki/Mali_Empire',
        'Ghana: first named 788–793 (al-Fazari), al-Ya\'qubi 889/890 (vassal kings), Awdaghust taken 990 and lost to the Almoravids 1054, Bassi (d. 1063) '
        'and Tunka Manin (from 1063) in al-Bakri (1068), conversion c. 1076, Sosso conquest by 1203; the Jariso list and the Diara Kante story are '
        'Delafosse\'s constructions. Gao: Kawkaw from al-Khwarizmi and al-Ya\'qubi (c. 872), Za Kusoy\'s conversion 1009–1010, al-Zuhri\'s Sunni '
        'conversion 1083, three Zaghe kings in epitaphs (d. 1100, 1110, 1120), absorbed by Mali towards the end of the 13th century. Takrur: War Jabi\'s '
        'Islamic law (1035, d. 1040/41), Lebi at Tabfarilla (1056), Mali\'s farba from c. 1286. Mali: Kirina c. 1235, the mansas after Ibn Khaldun, '
        'Timbuktu lost 1433–1434, Songhai sack of the capital 1544/45, defeat at Jenne 26 April 1599, division after Mahmud IV (c. 1610); area 1,100,000 '
        'km² in 1380 and 400,000 in 1500 (Taagepera), 1,240,140 km² in 1350.'),
    HF=('historyfiles_sahel_kings', 'The History Files, king lists "Manden Kurufa (Mali Empire)", "Old Ghana / Wagadou" and "Songhai" (Za dynasty at Gao) '
        '(web fetch, S298)', 'https://www.historyfiles.co.uk/KingListsAfrica/AfricaMandenKurufa.htm',
        'The independent list for every row: the mansas from Mari Jata I (1235–1255) to Mahmud IV (fl. c. 1590) and Mama Maghan (fl. c. 1610s, Kita); '
        'Ghana: Bassi 1040–1062, Tunka Menin 1062–1068, the "Sosso ghanas" Kambine Diaresso to Diara Kante as tradition, Soumaoro c. 1200–1234; '
        'the Za of Gao from Kusoy (fl. c. 1010), names of oral tradition without dates.'),
    NQ=('alnaqar_takrur_1969', 'U. al-Naqar, "Takrur: the history of a name", Journal of African History 10 (1969) 365–374, after al-Bakri (search extract, '
        'Cambridge Core, S298)', 'https://www.cambridge.org/core/journals/journal-of-african-history/article/takrur-the-history-of-a-name/93E383A3979636DFD8EAD68F501DABCB',
        'Al-Bakri: War Jabi of Takrur converted and imposed Islam, died 432 H (1040/41); his son Labi fought for the Almoravids. Independent source for '
        'the Takrur rows.'),
    LG=('lange_gao_epitaphs', 'D. Lange, on the royal epitaphs of Gao-Sané ("Les rois de Gao-Sané et les Almoravides", JAH 1991; summary on sciencegate), and '
        'P. F. de Moraes Farias, West African Medieval Arabic Inscriptions (Presses de l\'Inalco) (search extracts, S298)',
        'https://books.openedition.org/pressesinalco/29920',
        'Three Muslim kings of Gao-Sané with the names of Muhammad and his first two successors died in 1100, 1110 and 1120 (the third also Yama b. '
        'K.ma, the Yama Kitsi of the chronicles); local Berbers took power from the Qanda dynasty by c. 1080. Independent source for the Gao rows.'))
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
SRCW = ';'.join((W, SH, HF))
SRC = {GH: SRCW, GAO: ';'.join((W, SH, HF, LG)), TK: ';'.join((W, SH, NQ)), SO: SRCW, ML: SRCW}

d.add_term('places', id='place.kukiya', en='Kukiya', zh='库基亚', note_en='Early seat of the Za kings on the Niger, near Bentiya; site of 14th–15th-century epitaphs',
           note_zh='扎王早期驻地，在尼日尔河畔本蒂亚附近；有14—15世纪墓铭', modern_en='Bentiya', modern_zh='本蒂亚', country='MLI', source=W)


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. polities, labels and spans (D1 a)
for pid_, en_, q_ in [(GH, 'Ghana Empire', 'Q206789'), (GAO, 'Gao Empire', 'Q1493766'), (TK, 'Takrur', 'Q2272880'), (SO, 'Sosso Empire', 'Q13099593'),
                      (ML, 'Mali Empire', 'Q184536')]:
    d.set_polity(pid_, source=SRC[pid_], enwiki=en_, wikidata=q_)
d.set_polity(GH, source=SRC[GH], founder_en='', founder_zh='')
d.set_polity(GAO, source=SRC[GAO], founder_en='', founder_zh='')
d.set_polity(TK, source=SRC[TK], founder_en='', founder_zh='')

assert [(s['start'], s['end']) for s in d.spans(GH)] == [('750', '1203')]
d.set_span(GH, 1, start_precision=CE, end_precision=CI, certainty=DI, source=SRC[GH],
           note_en=TAG[0] + 'Wagadu of the Soninke, the "land of gold" of the Arab geographers: first named by al-Fazari (788–793) and on al-Khwarizmi\'s map '
           '(833); al-Ya\'qubi (889/890) names kings under its authority; it took Awdaghust in 990 and lost it to the Almoravids in 1054. Al-Bakri (1068) '
           'describes the court of Bassi and Tunka Manin with Muslim ministers. The country converted to Islam about 1076; the tradition of an Almoravid '
           'conquest is rejected by Conrad and Fisher (1982) and the span is not broken. Al-Idrisi (1154) still describes a great kingdom. Ends with the '
           'Sosso conquest of Ghana (by 1203, Barth\'s date); the kings of Koumbi later served Mali as vassals (al-Umari). Evidence tier A (I4 v1.24): '
           'first contemporary record 788–793 (al-Fazari). Traditional (nominal) start: c. 300 (Dinga and the 44 kings, 22 before and 22 after the '
           'Hijra, of the Tarikh al-Sudan; S49 rule 2).',
           note_zh=TAG[1] + '索宁克人之瓦加杜，阿拉伯地理学家所称“黄金之国”：法扎里（788—793年）始见其名，花剌子密之图（833年）亦载；雅库比（889/890年）称其治下有诸王；990年取奥达戈斯特，'
           '1054年失于穆拉比特。巴克里（1068年）记巴西与通卡·马宁之朝廷，大臣多为穆斯林。约1076年举国改宗伊斯兰；穆拉比特征服之说为康拉德与费希尔（1982年）所否定，时段不断。伊德里西'
           '（1154年）仍记为大国。以索索征服加纳（不晚于1203年，巴尔特所定）而止；其后昆比之王为马里附庸（乌马里）。证据等级A（I4 v1.24）：最早同时代记载为788—793年（法扎里）。'
           '传统（名义）起始：约300年（丁加及《苏丹史》所载伊斯兰前后各22王，共44王；S49第2条）。')
assert [(s['start'], s['end']) for s in d.spans(GAO)] == [('850', '1300')]
d.set_span(GAO, 1, start_precision=CE, end_precision=CI, certainty=DI, source=SRC[GAO],
           note_en=TAG[0] + 'The kingdom of Kawkaw on the Niger bend, ruled by the Za (Zuwa) kings first at Kukiya and by the early 10th century at Gao: named by '
           'al-Khwarizmi (first half of the 9th century) and by al-Ya\'qubi (c. 872) as "the greatest of the realms of the Sudan". Za Kusoy converted to Islam '
           'in 1009–1010; al-Zuhri dates a Sunni conversion to 1083, when the Zaghe kings of the Gao-Saney epitaphs (d. 1100, 1110, 1120) appear, a new house '
           'or a branch absorbed by the Za (Lange, Hunwick; disputed). Absorbed by Mali towards the end of the 13th century (Ibn Khaldun credits Sakura, the '
           'Tarikh al-Sudan Musa; enwiki\'s infobox has 1325); the Sonni of Kukiya later founded the Songhai Empire (P00731). Evidence tier A (I4 v1.24): first '
           'contemporary record c. 830 (al-Khwarizmi). Traditional (nominal) start: c. 690 (Za al-Yaman at Kukiya, Tarikh al-Sudan; the 32 Za kings of its '
           'list are not entered: names without dates or events, S49 rule 3, except Kusoy).',
           note_zh=TAG[1] + '尼日尔河曲之卡乌卡乌王国，扎（祖瓦）王先都库基亚，至10世纪初都加奥：花剌子密（9世纪前半叶）及雅库比（约872年，“苏丹诸国之最大者”）有载。扎·库索伊于1009—1010年'
           '改宗伊斯兰；祖赫里定逊尼派之改宗于1083年，时加奥—萨内墓铭所载扎格诸王（卒于1100、1110、1120年）出现，或为新王室，或为扎王一系所并（朗格、亨威克；有争议）。13世纪末并于马里'
           '（伊本·赫勒敦归于萨库拉，《苏丹史》归于穆萨；英文维基信息框作1325年）；其后库基亚之索尼氏建桑海帝国（P00731）。证据等级A（I4 v1.24）：最早同时代记载为约830年（花剌子密）。'
           '传统（名义）起始：约690年（《苏丹史》所载库基亚之扎·阿勒亚曼；其表所列32位扎王仅有名号而无年代与事迹，依S49第3条不录，库索伊除外）。')
assert [(s['start'], s['end']) for s in d.spans(TK)] == [('950', '1285')]
d.set_span(TK, 1, start_precision=CE, end_precision=CI, certainty=DI, source=SRC[TK],
           note_en=TAG[0] + 'The kingdom of Takrur on the middle Senegal, named in Arabic sources from the 10th century and established by then; the Dya\'ogo and '
           'Manna dynasties before it are known from tradition. War Jabi made Islamic law the law of the state (c. 1035) and subjected Silla; his son Lebi '
           'fought with the Almoravids (1056). Al-Idrisi (1154) describes Takrur as the dominant kingdom of the valley, with Silla among its dependencies. '
           'Ends with Mali\'s conquest (c. 1285–1286) and the rule of Malian farba governors (V1). The later Fula dynasties of Lam Termess and Lam Taaga are '
           'recorded (i4), and the Denianke kingdom (1512) is P00769. Evidence tier A (I4 v1.24): first contemporary record 1068 (al-Bakri on War Jabi, '
           'd. 1040/41), within the first half. Traditional (nominal) start: c. 500 (the Dya\'ogo blacksmith kings).',
           note_zh=TAG[1] + '塞内加尔河中游之塔克鲁尔王国，10世纪起见于阿拉伯史料，时已立国；此前之贾奥戈与曼纳王朝出自传说。瓦尔·贾比以伊斯兰法为国法（约1035年）并征服锡拉；其子莱比与穆拉比特'
           '并肩作战（1056年）。伊德里西（1154年）记塔克鲁尔为河谷之主国，锡拉为其属地。以马里征服（约1285—1286年）及马里法尔巴总督之统治而止（V1）。其后拉姆·泰尔梅斯与拉姆·塔加之富拉'
           '王朝另录（i4），德尼安凯王国（1512年）为P00769。证据等级A（I4 v1.24）：最早同时代记载为1068年（巴克里记瓦尔·贾比，卒于1040/41年），在前半期内。传统（名义）起始：约500年'
           '（贾奥戈之铁匠王）。')
assert [(s['start'], s['end']) for s in d.spans(SO)] == [('1200', '1235')]
d.set_span(SO, 1, start_precision=CI, end_precision=CI, certainty=DI, source=SRC[SO],
           note_en=TAG[0] + 'The kingdom of the Kante at Sosso (Kaniaga), risen from a clan of royal slaves and governors of Ghana: Soumaoro Kanté conquered Ghana '
           '(by 1203), Diarra, Gajaaga and the Manding chiefdoms with the goldfields of Bure. Defeated and killed by Sundiata at Kirina (c. 1235, Delafosse\'s '
           'conventional date); Sosso was destroyed. Delafosse\'s story of a Diarisso dynasty and of Diara Kante as Soumaoro\'s father is a construction '
           'without evidence (enwiki). Evidence tier B (I4 v1.24): no contemporary written record; known from the Sundiata epic and from Ibn Khaldun '
           '(c. 1393), both later; the Almohad letter of 1199 "to the king of the Sudan in Ghana" does not name Sosso.',
           note_zh=TAG[1] + '索索（卡尼亚加）之坎特氏王国，出自加纳之王室奴隶与总督氏族：苏毛罗·坎特征服加纳（不晚于1203年）、迪亚拉、加贾加及曼丁诸酋邦与布雷金矿。基里纳之战为松迪亚塔所败杀'
           '（约1235年，德拉福斯所定之通行年代）；索索被毁。德拉福斯所述迪亚里索王朝及迪亚拉·坎特为苏毛罗之父之说，系无据之构拟（英文维基）。证据等级B（I4 v1.24）：无同时代文字记载；'
           '据《松迪亚塔史诗》与伊本·赫勒敦（约1393年）可知，皆为后世；1199年穆瓦希德致“加纳之苏丹王”书信未提索索。')
assert [(s['start'], s['end']) for s in d.spans(ML)] == [('1235', '1670')]
d.set_span(ML, 1, end='1610', start_precision=CI, end_precision=CI, certainty=PR, source=SRC[ML],
           note_en=TAG[0] + 'The Mali Empire of the Keita mansas, from Sundiata\'s victory over the Sosso at Kirina (c. 1235) to the division of Manden among the '
           'three sons of Mahmud IV after his death (c. 1610; D1 a): no single Keita ruled Manden again (enwiki; Cliopatria to 1611). It reached the Atlantic, '
           'Takrur, Walata, Timbuktu and Gao under Sakura and Musa I, lost Gao about 1375, Timbuktu (1433–1434) and Walata to the Tuareg, Méma and the Niger '
           'bend to Songhai (1465–1468) and Diafunu (1502), and was defeated by the Moroccans at Jenne (1599). Evidence tier A (I4 v1.24): first contemporary '
           'record c. 1337–1340 (al-Umari), with Ibn Battuta (1352–1353) and Ibn Khaldun. Nominal end: 1670 (the Keita mansas of the Niani–Kangaba remnant to '
           'Mama Maghan and the sack of Niani by the Bamana of Ségou, recorded with the Keita successor kingdoms).',
           note_zh=TAG[1] + '凯塔氏曼萨之马里帝国，自松迪亚塔基里纳之战胜索索（约1235年）至马哈茂德四世死后曼丁为其三子所分（约1610年；D1 a）：此后再无一位凯塔统治全曼丁（英文维基；'
           'Cliopatria至1611年）。萨库拉与穆萨一世时疆域及大西洋、塔克鲁尔、瓦拉塔、廷巴克图与加奥；约1375年失加奥，1433—1434年廷巴克图与瓦拉塔失于图阿雷格，1465—1468年梅马与尼日尔'
           '河曲失于桑海，1502年失迪亚富努，1599年杰内之战败于摩洛哥。证据等级A（I4 v1.24）：最早同时代记载为约1337—1340年（乌马里），伊本·白图泰（1352—1353年）与伊本·赫勒敦继之。'
           '名义终止：1670年（尼亚尼—康加巴残余之凯塔曼萨至马马·马干，及塞古班巴拉人洗劫尼亚尼；与凯塔后继诸王国一并另录）。')

# ------------------------------------------------------------------ 2. re-phasing (§1a)
PH = {}
PH[GH] = d.rephase(GH, [
    P(750, 990, 'Wagadu in the early Arabic records', '早期阿拉伯记载中之瓦加杜',
      'From the first records of the kingdom (al-Fazari, 788–793): the gold–salt trade between the Sahara and the Niger, the king with vassal kings under '
      'him (al-Ya\'qubi, 889/890), the "wealthiest king on earth" of Ibn Hawqal, until the conquest of Awdaghust (990).',
      '自王国最早之记载（法扎里，788—793年）起：撒哈拉与尼日尔河之间之金盐贸易，其王统辖诸王（雅库比，889/890年），伊本·豪卡勒所谓“世上最富之王”，至攻取奥达戈斯特（990年）止。',
      long_=('the 9th- and 10th-century records describe the kingdom but date no turning point inside it', '9—10世纪之记载描述该王国，然未载其间可确定年代之转折')),
    P(990, 1076, 'From the conquest of Awdaghust', '自攻取奥达戈斯特',
      'From Ghana\'s conquest of Awdaghust (990): a governor installed in the Saharan terminus, its loss to the Almoravids (1054), the court of Bassi and '
      'Tunka Manin with Muslim ministers described by al-Bakri (1068), until the conversion of Ghana to Islam (c. 1076).',
      '自加纳攻取奥达戈斯特（990年）起：于撒哈拉商路终点设总督，1054年失于穆拉比特，巴克里（1068年）所记巴西与通卡·马宁之朝廷与穆斯林大臣，至加纳改宗伊斯兰（约1076年）止。'),
    P(1076, 1203, 'Islamic Ghana', '伊斯兰化之加纳',
      'From the conversion of Ghana to Islam (c. 1076): wars with Almoravid help against Tadmakka and Silla (1083), the great Muslim capital of al-Idrisi '
      '(1154) and the control of the Bambuk gold, until the Sosso conquest of Ghana (by 1203).',
      '自加纳改宗伊斯兰（约1076年）起：借穆拉比特之助攻塔德迈卡与锡拉（1083年），伊德里西（1154年）所记穆斯林大都与对班布克金矿之控制，至索索征服加纳（不晚于1203年）止。')],
    source=SRC[GH], reason='re-phased (§1a)')
PH[GAO] = d.rephase(GAO, [
    P(850, 1009, 'The kingdom of Kawkaw', '卡乌卡乌王国',
      'From the first records of Kawkaw (al-Khwarizmi, al-Ya\'qubi c. 872): the Za kings at Kukiya and from the early 10th century at Gao, kings paying '
      'allegiance to them, a king who "pretends to be a Muslim" (al-Muhallabi), until the conversion of Za Kusoy (1009).',
      '自卡乌卡乌最早之记载（花剌子密、雅库比约872年）起：扎王先都库基亚，10世纪初起都加奥，诸王向其效忠，其王“佯为穆斯林”（穆哈拉比），至扎·库索伊改宗（1009年）止。',
      long_=('the 9th- and 10th-century records date no turning point inside the period; the move from Kukiya to Gao is undated',
             '9—10世纪之记载未载其间可确定年代之转折；自库基亚迁加奥之年不详')),
    P(1009, 1083, 'From the conversion of Za Kusoy', '自扎·库索伊改宗',
      'From the conversion of Za Kusoy (1009–1010; Ph3: a new state religion): a Muslim king over a largely non-Muslim people (al-Bakri, 1068), the two '
      'towns of Gao and Gao-Saney, until Sunni Islam and the Zaghe kings at Gao (1083).',
      '自扎·库索伊改宗（1009—1010年；Ph3：新国教）起：穆斯林之王统治多非穆斯林之民（巴克里，1068年），加奥与加奥—萨内双城，至逊尼派伊斯兰与扎格诸王立于加奥（1083年）止。'),
    P(1083, 1300, 'The Zaghe kings and after', '扎格诸王及其后',
      'From Sunni Islam and the Zaghe kings at Gao (1083; Ph2 b, a new house, disputed): royal epitaphs on marble from Almería (d. 1100, 1110, 1120), '
      'the queens of the inscriptions, an undocumented 13th century, until Mali absorbed Gao (c. 1300).',
      '自逊尼派伊斯兰与扎格诸王立于加奥（1083年；Ph2 b，新王室，有争议）起：阿尔梅里亚大理石之王家墓铭（卒于1100、1110、1120年），铭文所载之王后，记载阙如之13世纪，至马里并加奥'
      '（约1300年）止。',
      long_=('after the last epitaph (1120) no record dates a turning point until the Malian conquest', '末一墓铭（1120年）之后至马里征服，并无记载可定转折之年'))],
    source=SRC[GAO], reason='re-phased (§1a)')
PH[TK] = d.rephase(TK, [
    P(950, 1035, 'The early kingdom of Takrur', '塔克鲁尔早期王国',
      'From the first Arabic records of Takrur (10th century): a kingdom of the middle Senegal floodplain trading Awlil salt and Bambuk gold, until War '
      'Jabi\'s adoption of Islamic law (c. 1035).',
      '自塔克鲁尔最早之阿拉伯记载（10世纪）起：塞内加尔河中游泛滥平原之王国，贩运阿乌利勒之盐与班布克之金，至瓦尔·贾比采行伊斯兰法（约1035年）止。'),
    P(1035, 1285, 'From War Jabi\'s adoption of Islamic law', '自瓦尔·贾比采行伊斯兰法',
      'From War Jabi\'s adoption of Islamic law (c. 1035; Ph3: a new state religion): the holy war on Silla, Lebi\'s alliance with the Almoravids, the '
      'dominant kingdom of al-Idrisi (1154), the Serer exodus and the crisis of the 13th century, until the Malian conquest of Takrur (c. 1285).',
      '自瓦尔·贾比采行伊斯兰法（约1035年；Ph3：新国教）起：讨伐锡拉之圣战，莱比与穆拉比特之结盟，伊德里西（1154年）所记之主国，塞雷尔人之出走与13世纪之危机，至马里征服塔克鲁尔'
      '（约1285年）止。',
      long_=('the 12th century is known only from al-Idrisi\'s description and the 13th-century crisis (the fall of the last Manna king) is undated',
             '12世纪仅见伊德里西之描述，13世纪之危机（末代曼纳王之倾覆）年代不详'))],
    source=SRC[TK], reason='re-phased (§1a)')
PH[SO] = d.rephase(SO, [
    P(1200, 1235, 'Sosso under Soumaoro Kanté', '苏毛罗·坎特治下之索索',
      'From the rise of the Kante of Sosso against Ghana (c. 1200): the conquest of Ghana, Diarra, Gajaaga and the Manding chiefdoms, the flight of Muslim '
      'traders from Koumbi to Walata and Djenne, until the Battle of Kirina (c. 1235).',
      '自索索坎特氏起而反加纳（约1200年）起：征服加纳、迪亚拉、加贾加与曼丁诸酋邦，穆斯林商人自昆比逃往瓦拉塔与杰内，至基里纳之战（约1235年）止。')],
    source=SRC[SO], reason='re-phased (§1a)')
PH[ML] = d.rephase(ML, [
    P(1235, 1285, 'Sundiata and his sons', '松迪亚塔及其诸子',
      'From the Battle of Kirina (c. 1235): Sundiata proclaimed mansa over the Manding kingdoms, his generals\' conquests from Kaabu to Takrur and Walata, '
      'the reigns of his sons Uli, Wati and Khalifa and of Abu Bakr, until Sakura\'s seizure of power (c. 1285).',
      '自基里纳之战（约1235年）起：松迪亚塔被拥为曼丁诸国之曼萨，其将领征服自卡布至塔克鲁尔与瓦拉塔，其子乌利、瓦蒂、哈利法及阿布·巴克尔相继在位，至萨库拉夺权（约1285年）止。'),
    P(1285, 1312, 'Sakura and the restored Keita', '萨库拉与凯塔复位',
      'From Sakura\'s seizure of power (c. 1285; Ph3: a reign treated as an era of its own): conquests to the ocean and eastward, Sakura\'s pilgrimage and '
      'death, the Keita restored under Qu and Muhammad and the Atlantic voyages, until Musa I\'s accession (c. 1312).',
      '自萨库拉夺权（约1285年；Ph3：史学视为独立时代之统治）起：西至大洋、东向之征服，萨库拉之朝觐与死，库与穆罕默德复凯塔之统并远航大西洋，至穆萨一世即位（约1312年）止。'),
    P(1312, 1389, 'Mansa Musa and his successors', '曼萨·穆萨及其继承者',
      'From Musa I\'s accession (c. 1312): the peaceful annexation of Timbuktu and the pilgrimage of 1324, Sulayman\'s court described by Ibn Battuta '
      '(1352–1353), the short reigns after 1360 and the loss of Gao, until Sandaki\'s seizure of power (1389). Kept as rubric anchor no. 17.',
      '自穆萨一世即位（约1312年）起：和平并入廷巴克图与1324年朝觐，伊本·白图泰（1352—1353年）所记苏莱曼之朝廷，1360年后诸王在位短暂及失加奥，至桑达基夺权（1389年）止。为评分基准'
      '第17号保留。'),
    P(1389, 1433, 'From Sandaki to the loss of Timbuktu', '自桑达基至失廷巴克图',
      'From Sandaki\'s seizure of power (1389): palace coups, Mahmud I and Musa III, Mossi raids on Macina, until the Tuareg capture of Timbuktu (1433).',
      '自桑达基夺权（1389年）起：宫廷政变，马哈茂德一世与穆萨三世，莫西人袭扰马西纳，至图阿雷格攻取廷巴克图（1433年）止。'),
    P(1433, 1545, 'From the loss of Timbuktu to the sack of the capital', '自失廷巴克图至都城被洗劫',
      'From the Tuareg capture of Timbuktu (1433; Ph3: the loss of the Sahel): Walata lost (1436), Méma and the Niger bend to Songhai, Mahmud II\'s '
      'embassies with Portugal (1487–1495), the wars with Tenguella and the loss of Diafunu (1502), until the Songhai sack of the Malian capital (1545).',
      '自图阿雷格攻取廷巴克图（1433年；Ph3：失萨赫勒）起：失瓦拉塔（1436年），梅马与尼日尔河曲失于桑海，马哈茂德二世与葡萄牙互遣使节（1487—1495年），与滕圭拉交战及失迪亚富努（1502年），'
      '至桑海洗劫马里都城（1545年）止。'),
    P(1545, 1610, 'From the sack of the capital to the division', '自都城被洗劫至分裂',
      'From the Songhai sack of the Malian capital (1545; Ph3): the attack on Bighu (c. 1550), authority regained over Wuli and Kala, Mahmud IV\'s defeat '
      'by the Moroccans at the Battle of Jenne (1599), until the division of Mali among Mahmud IV\'s sons (c. 1610).',
      '自桑海洗劫马里都城（1545年；Ph3）起：进攻比古（约1550年），重得对乌利与卡拉之权，马哈茂德四世杰内之战败于摩洛哥（1599年），至马哈茂德四世诸子分裂马里（约1610年）止。')],
    source=SRC[ML], reason='re-phased (§1a)')
assert PH[ML][2] == 'P00582-02', PH[ML]

# ------------------------------------------------------------------ 3. RULERS: legacy rows checked; rows added or deleted (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, sp=CI, ep=CI, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=F, certainty=cert,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=CI, ep=CI, role='monarch', **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=F, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
def dele(pid_, rid, reason):
    global N_DEL
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    d.delete_ruler(rid, reason=reason, source=SRC[pid_])
    N_DEL += 1

# --- Ghana: 11 legacy rows; 2 kept, 9 deleted (D2 a)
assert len(d.rulers(GH)) == 11, len(d.rulers(GH))
chk(GH, 'R003513', 1040, 1063, PR, 'Al-Bakri: Basi became king in 431 H (1040) and died in 455 H (1063); enwiki "Ghana Empire" (Bassi, 10??–1063); History Files 1040–1062',
    '巴克里：巴西于回历431年（1040年）即位，455年（1063年）卒；英文维基《加纳帝国》（巴西，10??—1063年）；History Files作1040—1062年', name_en='Bassi', name_zh='巴西')
chk(GH, 'R003514', 1063, 1068, PR, 'Bassi\'s sister\'s son, king when al-Bakri wrote (1068); end unknown (the floruit year); enwiki "Ghana Empire" (from 1063); History '
    'Files 1062–1068', '巴西之外甥，巴克里成书时（1068年）在位；止年不详（取在位可考年份）；英文维基《加纳帝国》（1063年起）；History Files作1062—1068年', ep=FL)
for rid in ('R003512',):
    dele(GH, rid, 'D2 a: Dyabe Cisse is the legendary founder of the Wagadu traditions (Monteil, Delafosse), with no dated record; rulers known only from legend '
         'are not entered (S49 rule 3)')
for rid in ('R003515', 'R003516', 'R003517', 'R003518', 'R003519', 'R003520', 'R003521'):
    dele(GH, rid, 'D2 a: one of the Jariso kings of Tautain\'s oral list (1880s), whose dates are Delafosse\'s inventions; enwiki: "some of the names ... are assigned '
         'to provincial governors in other sources, and may simply be a catch-all of names"; no contemporary or narrative record (S49 rule 3)')
dele(GH, 'R003522', 'D2 a: Diara Kante as ruler of Koumbi and father of Soumaoro is Delafosse\'s construction from mixed traditions; "there is in fact no evidence that '
     'Diarra had any connection to Soumaoro Kante" (enwiki "Sosso Empire")')

# --- Gao: 1 legacy row, 3 added (the epitaph kings)
assert len(d.rulers(GAO)) == 1, len(d.rulers(GAO))
chk(GAO, 'R004948', 1009, 1009, PR, 'Za Kusoy, the fifteenth Za of the Tarikh al-Sudan, the first to convert to Islam (1009–1010); enwiki "Gao Empire", "Za dynasty"; History '
    'Files "Kusoy Muslim Dam", fl. c. 1010', '扎·库索伊，《苏丹史》所列第十五位扎王，首位改宗伊斯兰者（1009—1010年）；英文维基《加奥帝国》《扎王朝》；History Files作“库索伊·穆斯林·达姆”，'
    '约1010年在位', sp=FL, ep=FL, name_en='Za Kusoy', name_zh='扎·库索伊')
for en, zh, s, e, nen, nzh in [
        ('Abu Abd Allah Muhammad', '阿布·阿卜杜拉·穆罕默德', 1083, 1100, 'The first of the three Zaghe kings of the Gao-Saney epitaphs, died 494 H (1100); start placed at '
         'al-Zuhri\'s date for the Sunni conversion (Lange: the Gao-Sané Berbers took power by c. 1080); enwiki "Gao Empire" (deaths in 1100, 1110 and 1120)',
         '加奥—萨内墓铭所载三位扎格王之首，卒于回历494年（1100年）；始年取祖赫里所定逊尼派改宗之年（朗格：加奥—萨内之柏柏尔人约于1080年掌权）；英文维基《加奥帝国》（卒于1100、1110、1120年）'),
        ('Abu Bakr ibn Abi Quhafa', '阿布·巴克尔·伊本·阿比·库哈法', 1100, 1110, 'The second Zaghe king of the epitaphs, died 1110; the regnal name of the first caliph',
         '墓铭所载第二位扎格王，卒于1110年；取第一任哈里发之名为号'),
        ('Umar ibn al-Khattab', '欧麦尔·伊本·哈塔卜', 1110, 1120, 'The third Zaghe king of the epitaphs, died 1120, also named Yama b. K.ma: the Yama Kitsi of the chronicles '
         '(Lange)', '墓铭所载第三位扎格王，卒于1120年，又名亚马·本·克马：即编年史之亚马·基齐（朗格）')]:
    add(GAO, en, zh, s, e, DI, nen, nzh, 'title.king', sp=CI, ep='exact')

# --- Takrur: 2 legacy rows
assert len(d.rulers(TK)) == 2, len(d.rulers(TK))
chk(TK, 'R004418', 1030, 1040, PR, 'Al-Bakri: converted and imposed Islam, made war on the king of Silla, died 432 H (1040/41); enwiki "War Jabi", "Takrur" (Islamic law 1035); '
    'al-Naqar (JAH 1969)', '巴克里：改宗并推行伊斯兰，攻锡拉王，卒于回历432年（1040/41年）；英文维基《瓦尔·贾比》《塔克鲁尔》（1035年行伊斯兰法）；纳卡尔（《非洲史学报》1969年）')
chk(TK, 'R004419', 1040, 1056, PR, 'War Jabi\'s son Labi, who fought with Yahya ibn Umar at Tabfarilla (1056; the floruit year as end); enwiki "Lebi ibn War Jabi"; al-Naqar '
    '(JAH 1969)', '瓦尔·贾比之子拉比，随叶海亚·伊本·欧麦尔战于塔布法里拉（1056年；以在位可考年份为止年）；英文维基《莱比·伊本·瓦尔·贾比》；纳卡尔（《非洲史学报》1969年）', ep=FL)

# --- Sosso: 1 legacy row
assert len(d.rulers(SO)) == 1, len(d.rulers(SO))
chk(SO, 'R009258', 1200, 1235, DI, 'Tradition (the Sundiata epic; Ibn Khaldun\'s "Susu"); killed or vanished at Kirina (c. 1235); enwiki "Sosso Empire", "Soumaoro Kanté"; '
    'History Files c. 1200–1234', '传说（《松迪亚塔史诗》；伊本·赫勒敦之“苏苏”）；基里纳之战（约1235年）身死或失踪；英文维基《索索帝国》《苏毛罗·坎特》；History Files作约1200—1234年')

# --- Mali: 21 legacy rows, 2 added, 1 deleted (D1 a)
assert len(d.rulers(ML)) == 21, len(d.rulers(ML))
KD = 'enwiki "Keita dynasty" table'
def ml(rid, s, e, cert, ien, hf, xen='', xzh='', izh=None, hzh=None, **kw):
    nen = f'{KD} {ien}; History Files {hf}' + (f'. {xen}' if xen else '')
    nzh = f'英文维基《凯塔王朝》表{izh or ien}；History Files作{hzh or hf}' + (f'。{xzh}' if xzh else '')
    chk(ML, rid, s, e, cert, nen, nzh, **kw)
ml('R009738', 1235, 1255, PR, 'c. 1235–1255 (Mari Djata I)', '1235–1255', 'Infobox c. 1235 – c. 1255', '信息框约1235—约1255年', izh='约1235—1255年（马里·贾塔一世）')
ml('R009739', 1255, 1270, PR, 'c. 1255–1270', '1255–1270', 'Ibn Khaldun\'s Wali, son of Sundiata; made the pilgrimage under Baybars', '伊本·赫勒敦之瓦利，松迪亚塔之子；于拜伯尔斯时朝觐',
   izh='约1255—1270年', name_en='Uli I', name_zh='乌利一世', alt_name_en='Wali', alt_name_zh='瓦利')
ml('R009740', 1270, 1274, PR, 'c. 1270–1274', '1270–1274', 'Son (or adopted son) of Sundiata', '松迪亚塔之子（或养子）', izh='约1270—1274年', name_en='Wati', name_zh='瓦蒂')
ml('R009741', 1274, 1275, PR, 'c. 1274–1275', '1274', 'Deposed and killed for his cruelty (Ibn Khaldun)', '因暴虐被废杀（伊本·赫勒敦）', izh='约1274—1275年', name_en='Khalifa', name_zh='哈利法')
ml('R009742', 1275, 1285, PR, 'c. 1275–1285', '1274–1285', 'Son of Sundiata\'s daughter', '松迪亚塔之外孙', izh='约1275—1285年', name_en='Abu Bakr', name_zh='阿布·巴克尔')
ml('R009743', 1285, 1300, PR, 'c. 1285–1300 (usurper)', '1285–1300', 'A freed slave, not of the Keita; killed returning from the pilgrimage near Tajura',
   '获释奴隶，非凯塔氏；朝觐归途于塔朱拉附近被杀', izh='约1285—1300年（篡位者）', name_en='Sakura', name_zh='萨库拉')
ml('R009744', 1300, 1305, PR, 'c. 1300–1305', '1300–1305 (Qu / Gao, son of Uli)', izh='约1300—1305年', hzh='1300—1305年（库／高，乌利之子）', name_en='Qu', name_zh='库',
   alt_name_en='Gao', alt_name_zh='高')
ml('R009745', 1305, 1312, PR, 'c. 1305–1312', '1305–1310', 'Launched the two Atlantic voyages and did not return; Musa was recognised in his absence (the History Files '
   'Abu Bakr II of 1310–1312 is a reading of the same events)', '发起两次大西洋远航而未返；穆萨于其离去后被承认（History Files之1310—1312年阿布·巴克尔二世为对同一事件之另一解读）',
   izh='约1305—1312年', name_en='Muhammad ibn Qu', name_zh='穆罕默德·伊本·库')
ml('R009746', 1312, 1337, PR, '1312–1337', '1312–1337', 'Infobox c. 1312–1337 (25 years; c. 1332 also argued)', '信息框约1312—1337年（25年；亦有约1332年卒之说）', name_en='Musa I',
   alt_name_en='Mansa Musa', alt_name_zh='曼萨·穆萨')
ml('R009747', 1337, 1341, PR, '1337–1341', '1337–1341', 'Son of Musa', '穆萨之子')
ml('R009748', 1341, 1360, PR, '1341–1360 (co-ruler Kassi)', '1341–1360', 'Infobox c. 1340–1359; brother of Musa; died 1360 (Ibn Khaldun)', '信息框约1340—1359年；穆萨之兄弟；1360年卒（伊本·赫勒敦）',
   izh='1341—1360年（共治者卡西）', name_en='Sulayman', name_zh='苏莱曼', alt_name_en='Suleyman', alt_name_zh='苏莱曼')
ml('R009749', 1360, 1360, PR, '1360 (Camba)', '1360 (nine months)', 'Son of Sulayman', '苏莱曼之子', hzh='1360年（九个月）')
ml('R009750', 1360, 1374, PR, '1360–1374', '1360–1374', 'Son of Maghan I; seized the throne in a brief civil war', '马干一世之子；经短暂内战夺位')
ml('R009751', 1374, 1387, PR, '1374–1387', '1374–1387', 'Dominated by the kankoro-sigui Mari Djata', '为宰辅玛里·贾塔所制')
ml('R009752', 1387, 1389, PR, '1387–1389', '1387–1388', 'Infobox c. 1387 – c. 1389', '信息框约1387—约1389年')
ml('R009753', 1389, 1390, PR, '1389–1390 (usurper)', '1388–1390', 'Married to the mother of Musa II; killed by Mahmud', '娶穆萨二世之母；为马哈茂德所杀', izh='1389—1390年（篡位者）')
ml('R009754', 1390, 1404, PR, '1390–1404 (Maghan III, also Mahmud I)', '1390–1404/15', 'Infobox c. 1390–1415; end moved from 1400 to the table\'s 1404', '信息框约1390—1415年；止年由1400年改从表中之1404年',
   izh='1390—1404年（马干三世，又称马哈茂德一世）', alt_name_en='Mahmud I', alt_name_zh='马哈茂德一世')
add(ML, 'Musa III', '穆萨三世', 1404, 1440, DI, f'{KD} 1404–c. 1440; History Files fl. c. 1440 (at war with the Fula); relationship to Maghan III unknown',
    '英文维基《凯塔王朝》表1404—约1440年；History Files作约1440年在位（与富拉人交战）；与马干三世之关系不详', 'title.mansa', ep=CI)
add(ML, 'Uli II', '乌利二世', 1460, 1481, DI, f'{KD} c. 1460–1480/81, infobox c. 1460–1480/81; History Files fl. c. 1460',
    '英文维基《凯塔王朝》表约1460—1480/81年，信息框同；History Files作约1460年在位', 'title.mansa')
ml('R009755', 1481, 1496, PR, '1480/1481–1496', 'fl. c. 1480', 'Received the Portuguese envoys (1487) and sought an alliance against Tenguella (1493)', '接见葡萄牙使节（1487年），并求结盟以抗滕圭拉（1493年）',
   hzh='约1480年在位')
ml('R009756', 1496, 1559, DI, '1496–1559', 'fl. c. 1540', 'Infobox 1496–1559; a reign of 63 years is doubtful (a vacancy or unknown mansa followed to c. 1590)', '信息框1496—1559年；63年之在位存疑（其后至约1590年空位或不详）',
   hzh='约1540年在位')
ml('R009757', 1590, 1610, PR, 'c. 1590–c. 1610', 'fl. c. 1590', 'Defeated at Jenne (1599); after his death his three sons divided Manden', '杰内之战败（1599年）；死后三子分裂曼丁',
   izh='约1590—约1610年', hzh='约1590年在位')
dele(ML, 'R009758', 'D1 a: Mama Maghan (c. 1660–1670) was mansa of the Niani–Kangaba remnant after the division of Mali (c. 1610): recorded with the Keita successor '
     'kingdoms (exclusions, i4); the Mali Empire now ends c. 1610')

# ------------------------------------------------------------------ 4. attributes (§7): dated rows; legacy undated rows replaced
for pid_ in ALL:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PR, primary=None):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=CI, end_precision=CI, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
GOV = {GH: ('A king succeeded by his sister\'s son, with vassal kings, ministers, a treasurer and interpreters (al-Bakri)', '以外甥继位之王，统辖诸附庸王，有大臣、司库与通译（巴克里）'),
       GAO: ('The Za (Zuwa) kings, with kings paying allegiance to them (al-Ya\'qubi)', '扎（祖瓦）王，诸王向其效忠（雅库比）'),
       TK: ('A king who imposed Islamic law and made holy war (al-Bakri)', '推行伊斯兰法并兴圣战之王（巴克里）'),
       SO: ('Personal rule of the Kante king through slave officials and governors (tradition)', '坎特王以奴隶官员与总督行个人统治（传说）'),
       ML: ('The mansa chosen within the Keita and acclaimed before the Gbara, ruling through farba governors and vassal kings; no institution limited him',
            '曼萨于凯塔氏中推出，经“格巴拉”议会拥立，以法尔巴总督与附庸诸王施政；无制度限制其权')}
SPAN = {p: (int(d.spans(p)[0]['start']), int(d.spans(p)[0]['end'])) for p in ALL}
for pid_ in ALL:
    s, e = SPAN[pid_]
    A(pid_, 'government_type', 'gov.mon.absolute', '', s, e, *GOV[pid_], cert=PR if pid_ != SO else DI)
# religion (status, then the largest group where the sources allow)
A(GH, 'religion', 'rel.soninke_religion', 'official', 750, 1076, 'The king\'s cult of the sacred grove with its priests and royal tumuli (al-Bakri)', '王之圣林崇拜、祭司与王家冢墓（巴克里）')
A(GH, 'religion', 'rel.sunni_islam', 'official', 1076, 1203, 'Ghana converted about 1076; al-Idrisi (1154) has the country fully Muslim', '约1076年改宗；伊德里西（1154年）记其举国为穆斯林')
A(GAO, 'religion', 'rel.songhay_religion', 'official', 850, 1009, 'Before Za Kusoy\'s conversion; al-Muhallabi\'s king only "pretends" to be Muslim', '扎·库索伊改宗之前；穆哈拉比所记之王仅“佯为”穆斯林', cert=DI)
A(GAO, 'religion', 'rel.ibadi_islam', 'official', 1009, 1083, 'Islam from Za Kusoy\'s conversion (1009–1010), probably Ibadi, as among the merchants of Tahert and Ouargla (Gomez, Levtzion)',
  '自扎·库索伊改宗（1009—1010年）之伊斯兰，或为伊巴德派，同于塔赫特与瓦尔格拉之商人（戈麦斯、莱夫齐翁）', cert=DI)
A(GAO, 'religion', 'rel.sunni_islam', 'official', 1083, 1300, 'Al-Zuhri dates the conversion to orthodox Islam to 1083; the Zaghe epitaphs are Sunni', '祖赫里定改宗正统伊斯兰于1083年；扎格诸王墓铭属逊尼派')
A(GAO, 'religion', 'rel.songhay_religion', 'majority', 1009, 1300, 'Al-Bakri (1068): the king Muslim, most of his subjects not', '巴克里（1068年）：王为穆斯林，臣民多非穆斯林', cert=PR)
A(TK, 'religion', 'rel.sunni_islam', 'official', 1035, 1285, 'Islamic law imposed by War Jabi, "the first in the Sahel" (al-Bakri)', '瓦尔·贾比推行伊斯兰法，“萨赫勒之首”（巴克里）')
A(SO, 'religion', 'rel.soninke_religion', 'official', 1200, 1235, 'Soumaoro\'s war medicine and fire oracle at Bantamba; persecution of Muslim kings and traders (tradition)', '苏毛罗于班坦巴之战药与火卜；迫害穆斯林王与商人（传说）', cert=DI)
A(ML, 'religion', 'rel.sunni_islam', 'official', 1235, 1610, 'Muslim mansas from Uli\'s pilgrimage; the Friday prayer, qadis and the mosques of Timbuktu and Niani (Ibn Battuta)', '自乌利朝觐起诸曼萨为穆斯林；聚礼、法官与廷巴克图、尼亚尼之清真寺（伊本·白图泰）')
A(ML, 'religion', 'rel.mandinka_religion', 'majority', 1235, 1610, 'Most rural subjects kept the traditional religions; Ibn Battuta notes pre-Islamic court customs', '乡村臣民多守传统宗教；伊本·白图泰记朝廷之前伊斯兰习俗', cert=PR)
# language: the written language of administration; the spoken first language of the largest group
for pid_, s, e, cert, nen, nzh in [
        (GH, 750, 1203, PR, 'Arabic, written by the king\'s Muslim interpreters, treasurer and ministers and in his correspondence with the Almoravids (al-Bakri)', '阿拉伯语，王之穆斯林通译、司库与大臣所书，亦用于与穆拉比特之通信（巴克里）'),
        (GAO, 1009, 1300, PR, 'Arabic of the royal epitaphs and the Muslim court', '王家墓铭与穆斯林朝廷所用之阿拉伯语'),
        (TK, 1035, 1285, PR, 'Arabic of Islamic law and the Muslim court', '伊斯兰法与穆斯林朝廷所用之阿拉伯语'),
        (ML, 1235, 1610, C, 'Arabic of the mansas\' chancery and their letters to Egypt and Morocco', '曼萨文书处与致埃及、摩洛哥书信所用之阿拉伯语')]:
    A(pid_, 'language', 'lang.classical_arabic', 'official', s, e, nen, nzh, cert=cert)
A(GH, 'language', 'lang.soninke', 'majority', 750, 1203, 'Soninke of Wagadu', '瓦加杜之索宁克语')
A(GAO, 'language', 'lang.songhay', 'majority', 850, 1300, 'Songhay of the Niger bend (the family term kept; the Gao variety is Koyraboro Senni, to be recoded with Songhai in B2)',
  '尼日尔河曲之桑海语（暂用语系一级；加奥之变体为科伊拉博罗·森尼语，B2与桑海一并改码）')
A(SO, 'language', 'lang.soninke', 'majority', 1200, 1235, 'Soninke of Kaniaga (the Sosso were Soninke)', '卡尼亚加之索宁克语（索索人属索宁克）', cert=DI)
A(ML, 'language', 'lang.mandinka', 'major', 1235, 1610, 'Manding (Maninka and Mandinka) of the core and the western provinces, beside Soninke, Fula, Songhay and others',
  '核心区与西部诸省之曼丁语（马宁卡语与曼丁卡语），另有索宁克语、富拉语、桑海语等')
# ethnic group of the ruling house
A(GH, 'ethnic_group', 'eth.soninke', 'ruling', 750, 1203, 'The Soninke kings of Wagadu (the Cisse in tradition)', '瓦加杜之索宁克王（传说为西塞氏）', cert=C)
A(GAO, 'ethnic_group', 'eth.songhai', 'ruling', 850, 1300, 'The Za of the Songhai; the Zaghe kings of 1083–1120 were perhaps local Berbers (Lange) or Sanhaja (Hunwick)',
  '桑海人之扎王；1083—1120年之扎格诸王或为当地柏柏尔人（朗格）或桑哈贾人（亨威克）')
A(TK, 'ethnic_group', 'eth.soninke', 'ruling', 950, 1285, 'The Manna dynasty, a Soninke clan from Wagadu (tradition)', '曼纳王朝，出自瓦加杜之索宁克氏族（传说）', cert=DI)
A(SO, 'ethnic_group', 'eth.soninke', 'ruling', 1200, 1235, 'The Kante of Sosso, Soninke', '索索之坎特氏，属索宁克')
A(ML, 'ethnic_group', 'eth.mandinka', 'ruling', 1235, 1610, 'The Keita of Manding (Sakura, 1285–1300, a freed slave of the court)', '曼丁之凯塔氏（萨库拉，1285—1300年，为宫廷之获释奴隶）', cert=C)
# capitals
for pid_, pl, role, s, e, nen, nzh, cert in [
        (GH, 'place.koumbi_saleh', 'seat', 750, 1203, 'Koumbi Saleh, the twin town of al-Bakri\'s capital (the king\'s town and the Muslim town), likely a later capital (Gestrich)',
         '昆比萨利赫，巴克里所记双城都城（王城与穆斯林城），或为较晚之都城（格斯特里希）', DI),
        (GAO, 'place.kukiya', 'seat', 850, 900, 'Kukiya, the early seat of the Za (Tarikh al-Sudan)', '库基亚，扎王早期驻地（《苏丹史》）', DI),
        (GAO, 'place.gao', 'seat', 900, 1300, 'Gao (Gao Ancien, with the older palace), beside the trading town of Gao-Saney', '加奥（加奥古城，有较早之王宫），旁为商城加奥—萨内', PR),
        (TK, 'place.hoorewendu', 'seat', 950, 1285, 'The capital lay on both banks of the Senegal in the middle valley (Ibn Sa\'id); its site is not located, and Hoorewendu is the '
         'legacy identification', '都城跨塞内加尔河中游两岸（伊本·赛义德）；遗址未定，霍雷文杜为旧数据之比定', DI),
        (SO, 'place.sosso', 'seat', 1200, 1235, 'Sosso near Boron (Koulikoro Region); Kukuba (Koulouba) was Soumaoro\'s fortress', '博龙附近之索索（库利科罗区）；库库巴（库卢巴）为苏毛罗之堡', PR),
        (ML, 'place.niani', 'seat', 1235, 1610, 'Location disputed: Niani on the Sankarani (Vidal, Niane) is the usual identification; Dakajalan, Kangaba and a mobile court are '
         'proposed (Conrad, Fauvelle)', '所在有争议：桑卡拉尼河畔之尼亚尼（维达尔、尼亚内）为通行比定；亦有达卡贾兰、康加巴及流动宫廷之说（康拉德、福韦勒）', DI)]:
    A(pid_, 'capital', pl, role, s, e, nen, nzh, cert=cert)

# ------------------------------------------------------------------ 5. names
for pid_, typ, en, zh, s, e, nen, nzh in [
        (GH, 'alternative', 'Ghanata', '加纳塔', 750, 1203, 'A form of the name in the Arabic sources', '阿拉伯史料中之名称形式'),
        (GAO, 'historiographic', 'Kawkaw', '卡乌卡乌', 850, 1300, 'Kawkaw or Kuku, the name of the town and kingdom in the Arabic sources', '卡乌卡乌或库库，阿拉伯史料中之城名与国名'),
        (GAO, 'alternative', 'Kingdom of Gao', '加奥王国', 850, 1300, 'The usual descriptive name', '通行之描述性名称'),
        (SO, 'alternative', 'Kaniaga', '卡尼亚加', 1200, 1235, 'The Malinke name of the region where the kingdom arose', '该王国兴起地区之马林克语名'),
        (ML, 'alternative', 'Manden', '曼丁', 1235, 1610, 'Manding name of the core country and of the empire (Mandé, Manden Duguba)', '核心地区及帝国之曼丁语名（曼德、曼丁·杜古巴）')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 6. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    rough_en, rough_zh = ('; rough estimate', '；粗略估计') if pm == 'estimate' else ('', '')
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}{rough_en}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}{rough_zh}）。',
                  source=';'.join(dict.fromkeys(x for y in (asrc, psrc) for x in y.split(';') if x)))
def GA(name, yrs_, xen='', xzh=''):
    return (f'Cliopatria "{name}" {yrs_}' + (f'; {xen}' if xen else ''), f'Cliopatria“{name}”{yrs_}年' + (f'；{xzh}' if xzh else ''))
DENS = ('density of the Sahel and savanna, about 3–5 per km²; no published figure', '萨赫勒与稀树草原之密度，每平方公里约3—5人；无公开数字')
MEAS = {}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'])) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
MEAS[GH] = [(203.6, 900, 'gis', CLIO, PR, *GA('Ghana Empire', '793–1084', 'the Hodh and the Awkar between the Senegal and the Niger', '塞内加尔河与尼日尔河之间之霍德与阿乌卡尔'),
             0.8, 900, 'estimate', W, DI, *DENS),
            (203.6, 1050, 'gis', CLIO, PR, *GA('Ghana Empire', '793–1084', 'Awdaghust (990–1054) not drawn', '未绘奥达戈斯特（990—1054年）'),
             1.0, 1050, 'estimate', W, DI, *DENS),
            (203.6, 1150, 'gis', CLIO, PR, *GA('Ghana Empire', '1085–1201'),
             1.0, 1150, 'estimate', W, DI, *DENS)]
MEAS[GAO] = [(75, 950, 'estimate', W, DI, 'the Niger valley from Kukiya to Gao and its hinterland; no Cliopatria layer', '自库基亚至加奥之尼日尔河谷及其腹地；Cliopatria无图层',
              0.3, 950, 'estimate', W, DI, 'the Niger bend; no published figure', '尼日尔河曲；无公开数字'),
             (75, 1050, 'estimate', W, DI, 'the Niger valley around Gao; no Cliopatria layer', '加奥周边之尼日尔河谷；Cliopatria无图层',
              0.4, 1050, 'estimate', W, DI, 'the Niger bend; no published figure', '尼日尔河曲；无公开数字'),
             (75, 1100, 'estimate', W, DI, 'the Niger valley around Gao; no Cliopatria layer', '加奥周边之尼日尔河谷；Cliopatria无图层',
              0.4, 1100, 'estimate', W, DI, 'the Niger bend; no published figure', '尼日尔河曲；无公开数字')]
MEAS[TK] = [(74.2, 1000, 'gis', CLIO, DI, *GA('Takrur', '1040–1055', 'the layer begins in 1040', '图层始于1040年'),
             0.25, 1000, 'estimate', W, DI, 'the middle Senegal floodplain; no published figure', '塞内加尔河中游泛滥平原；无公开数字'),
            (74.2, 1100, 'gis', CLIO, PR, *GA('Takrur', '1056–1138'),
             0.3, 1100, 'estimate', W, DI, 'the middle Senegal floodplain with Silla; no published figure', '塞内加尔河中游泛滥平原及锡拉；无公开数字')]
MEAS[SO] = [(203.6, 1220, 'gis', CLIO, DI, *GA('Sosso Empire', '1202–1235', 'the same polygon as Ghana\'s', '与加纳同一多边形'),
             1.0, 1220, 'estimate', W, DI, *DENS)]
MEAS[ML] = [(973.4, 1250, 'gis', CLIO, PR, *GA('Mali Empire', '1241–1414', 'Taagepera\'s 100,000 km² for 1250 is the Manding core before the conquests', '塔格佩拉1250年之10万平方公里为征服前之曼丁核心区'),
             2.5, 1280, 'estimate', W, DI, *DENS),
            (973.4, 1300, 'gis', CLIO, PR, *GA('Mali Empire', '1241–1414'),
             2.5, 1300, 'estimate', W, DI, *DENS),
            (1300, 1350, 'published', W, PR, 'enwiki: about 1,240,140 km² by 1350, 1.3 million in its infobox (Orum); rubric v2.1 example', '英文维基：1350年约124万平方公里，信息框作130万（奥鲁姆）；评分标准v2.1之例',
             4, 1350, 'estimate', W, DI, 'about 3 per km² over the empire; the 40–50 million once in enwiki has no scholarly basis', '全境每平方公里约3人；英文维基曾载之4000—5000万并无学术依据'),
            (1100, 1390, 'published', W, PR, 'Taagepera and Turchin: 1,100,000 km² in 1380', '塔格佩拉与图尔钦：1380年110万平方公里',
             3.5, 1390, 'estimate', W, DI, *DENS),
            (1114, 1440, 'gis', CLIO, DI, *GA('Mali Empire', '1415–1462', 'drawn larger than the 1380 figure; Taagepera has 400,000 km² by 1500', '所绘大于1380年之数；塔格佩拉1500年为40万平方公里'),
             2.5, 1440, 'estimate', W, DI, *DENS),
            (345.4, 1550, 'gis', CLIO, PR, *GA('Mali Empire', '1475–1563', 'the 1564–1611 layers have 127.5–128.5', '1564—1611年图层为12.75万—12.85万'),
             1.0, 1550, 'estimate', W, DI, *DENS)]
OURS = set()
for pid_ in ALL:
    if any(r['scope_id'] == pid_ for r in d.t['measures']):
        d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), v in zip(rows_, MEAS[pid_]):
        assert s <= v[1] <= e and s <= v[8] <= e, (sid, s, e, v[1], v[8])
        MS(sid, *v); OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same layer and estimate in another phase).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段之同一图层与估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 7. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src=SRCW, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', PR)
    kw.setdefault('start_precision', CI); kw.setdefault('end_precision', CI)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
ev('Ghana\'s conquest of Awdaghust', '加纳攻取奥达戈斯特', 'evt.annexation', 990, 990, [(GH, 'party', PH_)],
   'Ghana took the Saharan trading town of Awdaghust and installed its own governor (Ibn Hawqal\'s successors, al-Bakri).', '加纳攻取撒哈拉商城奥达戈斯特并置总督（巴克里等）。')
ev('Almoravid capture of Awdaghust', '穆拉比特攻取奥达戈斯特', 'evt.invasion', 1054, 1054, [(ALMO, 'party', ''), (GH, 'affected', '')],
   'The Almoravids took Awdaghust, a seat of Ghana\'s king, and killed its people for submitting to Ghana (al-Bakri).', '穆拉比特攻取加纳王之驻地奥达戈斯特，以其臣服加纳而屠其民（巴克里）。')
ev('Conversion of Ghana to Islam', '加纳改宗伊斯兰', 'evt.conversion', 1076, 1076, [(GH, 'party', PH_)],
   'Ghana\'s king and court converted to Islam about 1076, whether or not under Almoravid pressure; al-Idrisi (1154) describes a Muslim kingdom.',
   '约1076年加纳之王与朝廷改宗伊斯兰，或出于穆拉比特之压力；伊德里西（1154年）记为穆斯林王国。', certainty=DI)
ev('Sosso conquest of Ghana', '索索征服加纳', 'evt.invasion', 1203, 1203, [(SO, 'party', ''), (GH, 'affected', EN_)],
   'Soumaoro Kanté\'s Sosso took Koumbi and the Soninke lands of Ghana (Barth\'s date, c. 1203); Muslim traders left for Walata and Djenne.',
   '苏毛罗·坎特之索索攻取昆比与加纳之索宁克诸地（巴尔特所定，约1203年）；穆斯林商人迁往瓦拉塔与杰内。', certainty=DI)
ev('Conversion of Za Kusoy', '扎·库索伊改宗', 'evt.conversion', 1009, 1010, [(GAO, 'party', PH_)],
   'Za Kusoy, fifteenth of the Za kings, was the first to convert to Islam (Tarikh al-Sudan, 400 H).', '第十五位扎王库索伊首先改宗伊斯兰（《苏丹史》，回历400年）。', src=SRC[GAO])
ev('Sunni conversion of Gao', '加奥改奉逊尼派', 'evt.conversion', 1083, 1083, [(GAO, 'party', PH_)],
   'Al-Zuhri dates the conversion of Gao (and Tadmakka) to orthodox Islam to 1083, when the Zaghe kings of the Gao-Saney epitaphs appear.',
   '祖赫里定加奥（及塔德迈卡）改奉正统伊斯兰于1083年，时加奥—萨内墓铭所载扎格诸王出现。', src=SRC[GAO], certainty=DI)
ev('Malian conquest of Gao', '马里征服加奥', 'evt.annexation', 1300, 1300, [(ML, 'party', ''), (GAO, 'affected', EN_)],
   'Mali absorbed Gao towards the end of the 13th century (Ibn Khaldun credits Sakura; the Tarikh al-Sudan has Musa\'s general take it c. 1325).',
   '13世纪末马里并加奥（伊本·赫勒敦归于萨库拉；《苏丹史》称穆萨之将约1325年取之）。', src=SRC[GAO], certainty=DI)
ev('War Jabi\'s adoption of Islamic law', '瓦尔·贾比采行伊斯兰法', 'evt.conversion', 1035, 1035, [(TK, 'party', PH_)],
   'War Jabi of Takrur converted, imposed Islamic law and made war on Silla, the first Sahelian ruler to do so (al-Bakri).', '塔克鲁尔之瓦尔·贾比改宗，推行伊斯兰法并攻锡拉，为萨赫勒首例（巴克里）。',
   src=SRC[TK])
ev('Malian conquest of Takrur', '马里征服塔克鲁尔', 'evt.annexation', 1285, 1285, [(ML, 'party', ''), (TK, 'affected', EN_)],
   'Mali conquered Takrur about 1285–1286 and ruled it through farba governors (the Tonjon of local memory).', '约1285—1286年马里征服塔克鲁尔，以法尔巴总督治之（当地记忆中之通容王朝）。', src=SRC[TK], certainty=DI)
ev('Battle of Kirina', '基里纳之战', 'evt.battle', 1235, 1235, [(ML, 'party', ST_), (SO, 'affected', EN_)],
   'Sundiata\'s coalition of Manding, Méma and Wagadu defeated Soumaoro Kanté; Sosso was destroyed and Sundiata proclaimed mansa (Delafosse\'s date).',
   '松迪亚塔率曼丁、梅马与瓦加杜联军败苏毛罗·坎特；索索被毁，松迪亚塔被拥为曼萨（德拉福斯所定年代）。', certainty=DI)
ev('Sakura\'s seizure of power', '萨库拉夺权', 'evt.coup', 1285, 1285, [(ML, 'party', PH_)],
   'Sakura, a freed slave of the court, took the throne from the Keita and led conquests that extended Mali to the ocean (Ibn Khaldun).',
   '宫廷获释奴隶萨库拉自凯塔氏夺位，所领征服使马里西至大洋（伊本·赫勒敦）。')
ev('Pilgrimage of Mansa Musa', '曼萨·穆萨朝觐', 'evt.religious', 1324, 1325, [(ML, 'party', '')],
   'Musa I travelled to Mecca by Cairo with a great following; his gifts lowered the value of gold in Egypt for years (al-Umari, al-Maqrizi).',
   '穆萨一世率大批随从经开罗赴麦加；其馈赠致埃及金价数年低落（乌马里、马克里齐）。', start_precision='exact', end_precision='exact', certainty=C)
ev('Sandaki\'s seizure of power', '桑达基夺权', 'evt.coup', 1389, 1389, [(ML, 'party', PH_)],
   'Sandaki, married to Musa II\'s mother, took the throne from Maghan II and was killed by Mahmud a year later (Ibn Khaldun).', '娶穆萨二世之母之桑达基自马干二世夺位，一年后为马哈茂德所杀（伊本·赫勒敦）。')
ev('Tuareg capture of Timbuktu', '图阿雷格攻取廷巴克图', 'evt.invasion', 1433, 1434, [(ML, 'affected', PH_)],
   'Tuareg under Akil ag Amalwal took Timbuktu from Mali; Walata followed three years later (Tarikh al-Sudan).', '阿基勒·阿格·阿马勒瓦勒所率图阿雷格自马里取廷巴克图；三年后瓦拉塔亦失（《苏丹史》）。')
ev('Songhai sack of the Malian capital', '桑海洗劫马里都城', 'evt.invasion', 1545, 1545, [(SONG, 'party', ''), (ML, 'affected', PH_)],
   'A Songhai army under the kanfari Dawud sacked the capital of Mali (1544 or 1545) but did not hold it (Tarikh al-Sudan).', '桑海坎法里达乌德率军洗劫马里都城（1544或1545年），然未据守（《苏丹史》）。')
ev('Battle of Jenne (1599)', '杰内之战（1599年）', 'evt.battle', 1599, 1599, [(ML, 'party', '')],
   'Mahmud IV tried to take Jenne from the Moroccans; betrayed by Bukar of Kala, his army was defeated by firearms on 26 April 1599.',
   '马哈茂德四世欲自摩洛哥人手中夺杰内；因卡拉之布卡尔倒戈，1599年4月26日其军败于火器。', start_precision='exact', end_precision='exact')
ev('Division of Mali among the sons of Mahmud IV', '马哈茂德四世诸子分裂马里', 'evt.partition', 1610, 1610, [(ML, 'affected', EN_)],
   'After Mahmud IV\'s death his three sons fought over Manden; no single Keita ruled it again (oral tradition; enwiki).', '马哈茂德四世死后三子争夺曼丁，此后再无一位凯塔统治全境（口传；英文维基）。', certainty=DI)

# ------------------------------------------------------------------ 8. records (exclusions.csv): S297 C003, C009, C010, C012; D1 a
XS = []
for nen, nzh, s, e, sp, ep, out, rel, ren, rzh, src in [
        ('Silla on the middle Senegal (11th–12th centuries)', '塞内加尔河中游之锡拉（11—12世纪）', 1030, 1154, CE, CE, 'i4', TK,
         'Tested on the foreign-records note (v1.42, S297 C009): al-Bakri (1068) describes Silla\'s ruler as "almost a match for the king of Ghana", but no record names '
         'him or a successor in two dated years; War Jabi subjected and converted it (c. 1035), Ghana fought it with Almoravid help (1083) and al-Idrisi (1154) lists '
         'it among Takrur\'s dependencies; modern scholars read it as a trading city-state dependent on its neighbours (S298)',
         '依外来记载案例（v1.42，S297 C009）检验：巴克里（1068年）称锡拉之君“几与加纳王相埒”，然无记载于两个有年代之年份载其名或其继任者；瓦尔·贾比征服并使之改宗（约1035年），加纳借'
         '穆拉比特之助攻之（1083年），伊德里西（1154年）列为塔克鲁尔之属地；今人视为依附邻国之商业城邦（S298）', SRC[TK]),
        ('Tadmakka (Essouk) in the Adrar des Ifoghas (9th–15th centuries)', '阿德拉尔—伊福加斯之塔德迈卡（埃苏克，9—15世纪）', 850, 1400, CE, CE, 'i4', GAO,
         'Tested on the foreign-records note (v1.42, S297 C003): Ibn Hawqal (967–988) and al-Bakri (1068) describe a Berber caravan town "resembling Mecca", and '
         'al-Zuhri a war against it by Ghana with Almoravid help (1083), but no record names its rulers in two dated years; al-Umari lists the Kel Gres of Tadmakka '
         'among Mali\'s subject tribes (S298)',
         '依外来记载案例（v1.42，S297 C003）检验：伊本·豪卡勒（967—988年）与巴克里（1068年）记为“似麦加”之柏柏尔商队城镇，祖赫里记加纳借穆拉比特之助攻之（1083年），然无记载于两个'
         '有年代之年份载其统治者之名；乌马里列塔德迈卡之凯勒格雷斯为马里属部（S298）', SRC[GAO]),
        ('Kingdom of Diarra (Kingui) of the Niakhaté and Diawara (11th century–1860)', '尼亚卡泰与迪亚瓦拉氏之迪亚拉（金圭）王国（11世纪—1860年）', 1076, 1860, CE, 'exact', 'i4', GH,
         'Tested on V1–V3 and I4 (S297 C010): a Soninke kingdom that broke from Ghana in the late 11th century and was under Sosso and Mali from the early 13th; '
         'under the Diawara (from the early 15th century) it grew "increasingly independent of Malian influence", was divided among Silamaghan\'s sons, swore '
         'fealty to Songhai after 1512, was a vassal of Kaarta from 1754 and was ended by Umar Tall (1860). Its kings are known only from undated tradition before '
         'the 19th century, so no period of independence can be dated or given a succession of rulers (I4); the Zafunu of Yaqut is perhaps Diarra, Diafunu or '
         'Ghana itself (S298)',
         '依V1—V3与I4检验（S297 C010）：11世纪末脱离加纳之索宁克王国，13世纪初起属索索与马里；迪亚瓦拉氏（15世纪初起）治下“日益摆脱马里之影响”，后为西拉马甘诸子所分，1512年后'
         '臣服桑海，1754年起为卡尔塔附庸，1860年为乌马尔·塔勒所灭。19世纪之前其王仅见于无年代之传说，故无从确定独立之时段或其历代统治者（I4）；雅古特所记之扎富努或为迪亚拉、'
         '迪亚富努或加纳本身（S298）', SRC[GH]),
        ('Soninke provinces after Ghana: Méma, Diafunu and Guidimakha (11th–16th centuries)', '加纳之后之索宁克诸省：梅马、迪亚富努与吉迪马卡（11—16世纪）', 1076, 1600, CE, CE, 'i5_v3', ML,
         'Tested on V1–V3 (S297 C010): provinces or vassal dyamare of Ghana, Mali and Songhai. Méma sheltered Sundiata and held an autonomous place in Mali, regained '
         'independence in 1433 and fell to Songhai by the mid-15th century (under 25 years, no named rulers); Diafunu, an important province of Mali in al-Umari\'s list, '
         'was taken by Songhai in 1502; Guidimakha was ruled by the Soumare and later the Kamara tunka inside the empires. Their wars and treaties were their '
         'overlords\' (V3) (S298)',
         '依V1—V3检验（S297 C010）：加纳、马里与桑海之省份或附庸部落联盟。梅马曾庇护松迪亚塔，在马里享自治地位，1433年复独立，15世纪中叶为桑海所并（不足25年，无具名统治者）；'
         '迪亚富努为乌马里所列马里之重要省份，1502年为桑海所取；吉迪马卡由苏马雷氏及其后之卡马拉氏通卡于诸帝国内治理。其战争与条约皆出于宗主（V3）（S298）', SRC[ML]),
        ('Lam Termess and Lam Taaga in Takrur (14th–15th centuries)', '塔克鲁尔之拉姆·泰尔梅斯与拉姆·塔加（14—15世纪）', 1350, 1500, CE, CE, 'i4', TK,
         'Tested as later phases of Takrur (S297 C012, S39): Fula dynasties that took power in the middle Senegal as Mali\'s hold weakened in the 14th century, before '
         'the Jolof conquest; they are known as dynasty names in tradition, without dated rulers, and the region may have been held by Diarra (enwiki "Takrur") (S298)',
         '作为塔克鲁尔之后续阶段检验（S297 C012、S39）：14世纪马里控制减弱时于塞内加尔河中游掌权之富拉王朝，其后为沃洛夫所并；仅以王朝之名见于传说，无有年代之统治者，该地或属迪亚拉'
         '（英文维基《塔克鲁尔》）（S298）', SRC[TK]),
        ('Keita kingdoms after the division of Mali: Niani–Kangaba, Kita and Joma (c. 1610–19th century)', '马里分裂后之凯塔诸王国：尼亚尼—康加巴、基塔与乔马（约1610—19世纪）', 1610, 1850, CI, CE,
         'i4', ML,
         'Recorded with D1 a: after Mahmud IV\'s death his sons divided Manden; an unknown number of mansas followed at Niani until Mama Maghan (c. 1660–1670), who '
         'moved to Kangaba after a failed attack on Ségou, and Keita lines ruled Kangaba, Kita and Joma later. Apart from Mama Maghan no ruler is dated before the 19th '
         'century (I4); the Bamana of Ségou sacked Niani (c. 1670) and later held the region as tributary (S298)',
         '随D1 a另录：马哈茂德四世死后诸子分裂曼丁；尼亚尼其后有不详数目之曼萨，至马马·马干（约1660—1670年）攻塞古失利后迁康加巴，凯塔诸支后统康加巴、基塔与乔马。除马马·马干外，'
         '19世纪之前无统治者可定年代（I4）；塞古班巴拉人洗劫尼亚尼（约1670年），其后以该地为纳贡之地（S298）', SRC[ML])]:
    XS.append(d.add_exclusion(name_en=nen, name_zh=nzh, start=s, end=e, start_precision=sp, end_precision=ep, region_id='reg.west_africa', outcome=out,
                              related_polity_id=rel, reason_en=ren, reason_zh=rzh, source=src))

# ------------------------------------------------------------------ 9. relations; administrations (W10): none
for f_, t_, s_, nen, nzh, src in [(TK, ML, 1285, 'Mali conquered Takrur and ruled it through farba governors', '马里征服塔克鲁尔并以法尔巴总督治之', SRC[TK]),
                                  (GAO, ML, 1300, 'Mali absorbed Gao', '马里并加奥', SRC[GAO])]:
    d.add_relation(f_, t_, 'succeeded_by', start=s_, certainty=PR, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, cloned 2026-11-24); flags: none attested (§7c strict)
for pid_, name, rel_, q, nen, nzh in [
        (GH, 'Ghana Empire', 'same', 'Q206789', 'Snapshots 793–1201 (203.6 thousand km²); the data has c. 750–1203 (date_check: start +43)', '快照793—1201年（20.36万平方公里）；本数据为约750—1203年（date_check：起始+43）'),
        (TK, 'Takrur', 'same', 'Q2272880', 'Snapshots 1040–1235 (74.2 thousand km²); the data has c. 950–1285 (date_check: start +90, end −50)', '快照1040—1235年（7.42万平方公里）；本数据为约950—1285年（date_check：起始+90，终止−50）'),
        (SO, 'Sosso Empire', 'same', 'Q13099593', 'Snapshot 1202–1235 (203.6 thousand km², Ghana\'s polygon)', '快照1202—1235年（20.36万平方公里，同加纳之多边形）'),
        (ML, 'Mali Empire', 'same', 'Q184536', 'Snapshots 1236–1611 (973.4 to 1,114.0, then 345.4 from 1475 and 127.5 from 1564 thousand km²); ends with the data (c. 1610)',
         '快照1236—1611年（97.34万至111.40万，1475年起34.54万，1564年起12.75万平方公里）；与本数据同止（约1610年）')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. phase ratings (rubric v2.1, standards §9)
# Anchor kept: no. 17 Mali Empire P00582-02 (A A A B A B), with its rubric lines; compared with no. 13 (Aksum) and the Kush and Makuria grades of G12.
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
LE = ('Limited evidence; ', '证据有限；')
def L(en, zh):
    return g('C', LE[0] + en, LE[1] + zh)
ST = g('C', 'Standard Sahelian iron, cavalry and earthen building of the period.', '当时萨赫勒通行之铁器、骑兵与土坯建筑。')
RT = {
  GH: [CC(g('B', 'Taxed the trans-Saharan gold and salt trade; "the land of gold" of al-Fazari and Ibn Hawqal.', '征收跨撒哈拉金盐贸易之税；法扎里与伊本·豪卡勒所谓“黄金之国”。'),
          g('B', 'Kings under its authority from the Senegal to the Niger (al-Ya\'qubi, 889/890).', '自塞内加尔河至尼日尔河诸王受其统辖（雅库比，889/890年）。'),
          L('a royal cult and tumuli; no writing of its own.', '王室崇拜与冢墓；无自有文字。'), ST,
          L('a sacred king over vassal kings.', '神圣之王统辖诸附庸王。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Salt duties and the royal monopoly of gold nuggets (al-Bakri).', '盐税与王室对金块之专有（巴克里）。'),
          g('B', 'Took and governed Awdaghust (990–1054); a large army in al-Bakri.', '攻取并治理奥达戈斯特（990—1054年）；巴克里记其大军。'),
          g('C', 'A Muslim town with twelve mosques beside the king\'s town.', '王城旁有十二座清真寺之穆斯林城。'), ST,
          g('B', 'A treasurer, interpreters, ministers and a governor of the city (al-Bakri).', '司库、通译、大臣与城守（巴克里）。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Al-Idrisi\'s "most extensive trade" and the Bambuk gold.', '伊德里西所谓“贸易最盛”与班布克之金。'),
          g('C', 'Wars on Tadmakka and Silla with Almoravid help; lost to Sosso.', '借穆拉比特之助攻塔德迈卡与锡拉；终为索索所灭。'),
          g('C', 'A Muslim court and schools (al-Sharishi).', '穆斯林朝廷与学校（沙里希）。'), ST,
          L('a Muslim kingdom of uncertain organisation.', '组织不明之穆斯林王国。'), L('ordinary for the period.', '同期一般水平。'))],
  GAO: [CC(g('B', 'Southern terminus of a trans-Saharan route; carnelian beads and Middle Eastern glass at Gao-Saney.', '跨撒哈拉商路南端；加奥—萨内出土光玉髓珠与中东玻璃。'),
           g('B', '"All the kingdoms obey its king" (al-Ya\'qubi, c. 872); cavalry and camelry.', '“诸国皆服其王”（雅库比，约872年）；骑兵与骆驼兵。'),
           L('no writing before Islam.', '伊斯兰之前无文字。'), ST, L('Za kings with allied kings.', '扎王与盟属诸王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Twin towns of court and market on the Niger (al-Bakri).', '尼日尔河畔朝廷与市集之双城（巴克里）。'), L('no recorded campaigns.', '无征战记载。'),
           g('C', 'A Muslim king and mosque among a non-Muslim people.', '穆斯林之王与清真寺，民多非穆斯林。'), ST, L('Za kings at Gao.', '加奥之扎王。'), L('ordinary for the period.', '同期一般水平。')),
        CC(g('B', 'Marble stelae imported from Almería across the Sahara.', '自阿尔梅里亚越撒哈拉输入之大理石碑。'), L('no recorded campaigns.', '无征战记载。'),
           g('B', 'Royal epitaphs in Arabic verse, among the oldest writing of West Africa.', '阿拉伯诗体王家墓铭，为西非最早之文字之一。'), ST,
           L('Zaghe kings and queens of high office.', '扎格诸王与身居高位之王后。'), L('ordinary for the period.', '同期一般水平。'))],
  TK: [CC(L('floodplain farming and the Awlil salt trade.', '泛滥平原农业与阿乌利勒盐贸易。'), L('no recorded wars.', '无战事记载。'), L('no writing before Islam.', '伊斯兰之前无文字。'),
          ST, L('a riverine kingdom.', '河谷王国。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Controlled the trade posts linking Awlil salt and Bambuk gold; cotton cloth exports.', '控制连接阿乌利勒之盐与班布克之金之商站；出口棉布。'),
          g('B', 'Subjected Silla; Takruri cavalry fought for the Almoravids.', '征服锡拉；塔克鲁尔骑兵为穆拉比特而战。'),
          g('B', 'First Sahelian state to adopt Islamic law; "Takrur" became the Arab name for West Africans.', '萨赫勒首个采行伊斯兰法之国；“塔克鲁尔”成为阿拉伯人对西非人之称。'),
          ST, g('C', 'A Muslim king without recorded institutions.', '穆斯林之王，制度无载。'), g('C', 'Serer persecuted and driven out under Islamic law.', '塞雷尔人在伊斯兰法下受迫害而出走。'))],
  SO: [CC(L('the horse trade and the Bure goldfields.', '马匹贸易与布雷金矿。'), g('B', 'Conquered Ghana, Diarra, Gajaaga and the Manding chiefdoms (tradition).', '征服加纳、迪亚拉、加贾加与曼丁诸酋邦（传说）。'),
          L('an oral tradition; the Sosso Bala balafon kept at Niagassola.', '口传传统；尼亚加索拉所藏索索巴拉木琴。'), L('blacksmith kings of iron-working fame.', '以冶铁著称之铁匠王。'),
          L('rule through slave officials and governors.', '倚奴隶官员与总督统治。'), g('C', 'Persecution drove Soninke and Muslim traders away (tradition).', '迫害致索宁克人与穆斯林商人出走（传说）。'))],
  ML: [CC(g('B', 'Brought the Wangara goldfields of Bure under the empire.', '将布雷之万加拉金矿纳入帝国。'),
          g('B', 'Won at Kirina; generals conquered from Kaabu to Takrur and Walata.', '基里纳之胜；诸将征服自卡布至塔克鲁尔与瓦拉塔。'),
          g('B', 'The Sunjata epic and the founding charter remembered across Mande.', '《松迪亚塔史诗》与建国约章流传于曼德各地。'), ST,
          g('B', 'Twelve kingdoms under one mansa with the Gbara council.', '十二王国奉一曼萨，有格巴拉议会。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Trade with North Africa increased under Sakura (Ibn Khaldun).', '萨库拉时与北非贸易增长（伊本·赫勒敦）。'),
          g('A', 'Sakura\'s conquests carried Mali from the ocean eastward to the Niger bend.', '萨库拉之征服使马里西起大洋东至尼日尔河曲。'),
          g('B', 'Sakura\'s pilgrimage; Muslim scholars at court.', '萨库拉之朝觐；朝廷有穆斯林学者。'), g('C', 'Muhammad\'s two Atlantic voyages were lost.', '穆罕默德之两次大西洋远航均失。'),
          g('C', 'A usurper, a restoration and a ruler lost at sea.', '篡位、复统与失踪海上之君。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('A', 'Controlled the gold trade of West Africa; Mansa Musa\'s hajj (1324) depressed the gold price in Cairo.', '掌控西非黄金贸易；曼萨·穆萨朝觐（1324年）致开罗金价下跌。'),
          g('A', 'Flag checked, kept: held lands from the Atlantic to Gao, about 2,000 km, for a century, with a large standing army.', '复核维持：据有自大西洋至加奥约两千公里之地达百年，常备军规模庞大。'),
          g('A', 'Timbuktu\'s mosques and scholars spread Islamic learning across the Sahel.', '廷巴克图清真寺与学者将伊斯兰学术传遍萨赫勒。'),
          g('B', 'Sudano-Sahelian earthen architecture (Djinguereber Mosque).', '苏丹—萨赫勒式土坯建筑（津加里贝尔清真寺）。'),
          g('A', 'Provinces under appointed farba governors; succession disputes after Musa count against.', '各省由委任的法尔巴总督治理；穆萨之后继承纷争为减分项。'),
          g('B', 'Prosperous trading cities; rural welfare little documented.', '商城繁荣；乡村民生记载甚少。')),
       CC(g('B', 'Still solvent and holding the gold routes except Gao (Ibn Khaldun).', '仍财用充足，除加奥外掌控金路（伊本·赫勒敦）。'),
          g('C', 'Lost Gao; Mossi raids reached Macina.', '失加奥；莫西人袭及马西纳。'), g('B', 'Timbuktu\'s scholarship continued under Malian rule.', '马里治下廷巴克图学术延续。'), ST,
          g('C', 'Palace coups and a powerful kankoro-sigui.', '宫廷政变与权臣宰辅。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('B', 'Bambuk gold and the Gambia trade with the Portuguese.', '班布克之金与冈比亚之对葡贸易。'),
          g('C', 'Lost Timbuktu, Walata, Méma and Diafunu; fought Tenguella.', '失廷巴克图、瓦拉塔、梅马与迪亚富努；与滕圭拉交战。'),
          g('C', 'Ordinary Islamic and Mande court culture.', '一般之伊斯兰与曼德宫廷文化。'), ST,
          g('C', 'Mansas sought Portuguese help against their rivals.', '诸曼萨求葡萄牙之助以抗对手。'), L('ordinary for the period.', '同期一般水平。')),
       CC(g('C', 'A reduced realm seeking the Bighu gold.', '国土缩小，转求比古之金。'),
          g('C', 'Regained Wuli and Kala but lost at Jenne (1599).', '重得乌利与卡拉，然杰内之战败（1599年）。'),
          g('C', 'Ordinary output.', '文化产出一般。'), ST,
          g('C', 'A reduced court; the realm divided after Mahmud IV.', '朝廷缩小；马哈茂德四世后国土分裂。'), L('ordinary for the period.', '同期一般水平。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
    if any(r['scope_id'] == pid_ for r in d.t['ratings']):
        d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)
r_ = next(r for r in d.t['ratings'] if r['scope_id'] == 'P00582-02')
assert tuple(r_[k] for k in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')) == ('A', 'A', 'A', 'B', 'A', 'B'), 'rubric anchor no. 17 changed'
ph2 = next(p for p in d.t['phases'] if p['phase_id'] == 'P00582-02')
assert (ph2['start'], ph2['end']) == ('1312', '1389'), 'rubric anchor no. 17 dates changed'

# ------------------------------------------------------------------ 12. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS[0], '…', XS[-1])
