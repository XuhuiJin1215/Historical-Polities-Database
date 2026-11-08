"""S39 — Stage 2.9, regional pass G06 West, Central and Southern Africa, batch B1: polities starting before 1500 (25).

Sahel empires (Ghana, Takrur, Gao, Sosso, Mali, Songhai), Hausa kingdoms (Kano, Zazzau, Zamfara), the Senegambia (Waalo,
Jolof Empire, Saloum), the forest kingdoms (Nri, Ife, Bono, Benin, Ardra), Agadez, Kanem-Bornu, Kongo, Bamum and the
Zimbabwe plateau (Mapungubwe, Great Zimbabwe, Butua, Mutapa). Spans checked against English Wikipedia.
Rules: I1–I5 (+ I4 case note S34: legendary early history → dated from the documented period), R2 v1.10/v1.11, R3, §3.3a
(+ v1.7/v1.9 dependency gaps, v1.13 gap notes), Rus model for vassals (S30), I2 end notes (v1.11).
Decisions are switches below (see notes/sessions/2026-11-04-S39-G06-B1.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S39_G06_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S39) -----------------------------------------------------------------------------------------
NOTES = True          # D1: precision, certainty, source and a note on every B1 span (traditional dates → circa/disputed;
                      #     nominal continuations; checked-no-change cases), present-day codes, alternative names
EARLY = True          # D2: S34 case note — date three Sahel states from their documented period, legend in the note:
                      #     Ghana 8th century (al-Fazari; was 300), Takrur 10th century (first Arabic mention; was 500),
                      #     Gao 9th century (al-Khwarizmi; was 650). False = keep the traditional starts (circa, disputed)
GHANA_END = 1203      # D3: Ghana: 1203 = Sosso conquest (enwiki text; Soumaba Cisse row removed); 1240 = keep with
                      #     absorption into Mali (enwiki infobox "c. mid-13th century"); 1250 = keep as is
TAKRUR_END = 1285     # D4: Takrur: 1285 = Mali conquest, rule by Malian farba governors (V1; enwiki "c. 1286");
                      #     1456 = keep (Jolof conquest, enwiki lead)
GAO_END = 1300        # D5: Gao: 1300 = Mali conquest "towards the end of the 13th century" (enwiki text; Ibn Khaldun credits
                      #     Mansa Sakura); 1325 = keep (enwiki infobox)
ZAZZAU = True         # D6: Zazzau ends December 1808 (Fulani jihad, enwiki); the 13 Fulani emirs of Zaria 1804–1902 are
                      #     removed (Sokoto appointees, V1). The Habe kings at Abuja (1808/1825–1902) → Stage 7 list (R3)
WAALO = 'rus'         # D7: Waalo (was 1287–1360, one legendary ruler): 'rus' = one polity 1287–1855 continuous through Jolof
                      #     overlordship (Rus model, S30; consistent with Saloum, counted from 1494 as a Jolof vassal),
                      #     44 braks from enwiki; 'gap' = dependency gap c. 1350–1549 (rulers in the gap not listed);
                      #     'keep' = leave as is
KANEM = 'one'         # D8: Kanem-Bornu: 'one' = one polity c. 700–1893 (enwiki covers it as one state; Kanem Empire and
                      #     Bornu Empire as historiographic names); 'split' is NOT implemented here (R3 split at c. 1380 —
                      #     would need a new polity; say so and it is added in a follow-up). End 1893 (Rabih az-Zubayr);
                      #     the 1900–1902 shehus installed under French and British control are removed (I2); al-Kanemi's
                      #     years 1809–1846 become effective_ruler (title rule, v1.10)
KONGO_END = 1859      # D9: Kongo: 1859 = Pedro V takes São Salvador with Portuguese troops after swearing vassalage (V1);
                      #     1857 = enwiki infobox ("sovereign kingdom 1390–1857"); 1862 = keep
BAMUM_END = 1902      # D10: Bamum: 1902 = Germans reach Foumban, Njoya accepts German protection (I2; the 1884 claim was on
                      #     paper, cf. Burundi 1903); 1916 = French control (enwiki); 1923 = keep (Njoya deposed)
ZIMBABWE = True       # D11: Mapungubwe c. 1220–c. 1300 (codes ZAF;ZWE, tier C) and Great Zimbabwe c. 1250–c. 1450 (was 1700;
                      #     Mutapa and Butua replace it as the powers of the plateau, tier C)
AGADEZ_GAP = True     # D12: Agadez: dependency gap 1500–1591 (Songhai conquest, then Kebbi occupation; regained independence
                      #     after Tondibi; enwiki infobox "State from 1405–16th c. / 16th c.–1906"), disputed. False = no gap
RELATIONS = True      # D13: succession and vassal relations

d = Data('.', session='S39')
W = 'enwiki'
C, DIS = 'circa', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


def clip(pid, end, why, keep_equal=True):
    """Rulers after an earlier end: rows starting after it are deleted, rows running past it end there."""
    for r in d.rulers(pid):
        s, e = int(r['start']), int(r['end'] or 9999)
        if s > end or (s == end and not keep_equal):
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
        elif e > end:
            d.set_ruler(r['ruler_id'], end=end, source=W, reason=why)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


B1 = ['P00166', 'P00232', 'P00281', 'P00440', 'P00451', 'P00474', 'P00503', 'P00505', 'P00542', 'P00554', 'P00582', 'P00610',
      'P00613', 'P00661', 'P00698', 'P00717', 'P00731', 'P00754', 'P00301', 'P00679', 'P00684', 'P00568', 'P00593', 'P00705',
      'P00711']

# ---- D2 early starts (before the notes, so the notes describe the final span) ---------------------------------------
if EARLY:
    span('P00166', start=750, start_precision='century', certainty=DIS)
    d.delete_ruler(rid('P00166', 'Kaya Magan Cisse'), source=W,
                   reason='"Kaya Maghan" ("king of gold") is a royal title, not a dated person; the row (700) precedes the documented period')
    span('P00232', start=950, start_precision='century', certainty=DIS)
    span('P00281', start=850, start_precision='century', certainty=DIS)

# ---- D3–D5 Sahel ends ---------------------------------------------------------------------------------------------
if GHANA_END != 1250:
    span('P00166', end=GHANA_END, end_precision=C)
    if GHANA_END == 1203:
        d.delete_ruler(rid('P00166', 'Soumaba Cisse'), source=W,
                       reason='after the Sosso conquest (by 1203) the rulers of Koumbi were subjects of Sosso, then allies and vassals of Mali')
        d.rename_ruler(rid('P00166', 'Diara Kante'), source=W,
                       note_en='Kante (Sosso) ruler of Koumbi according to later oral tradition; dates traditional',
                       note_zh='据后世口传为统治昆比之坎特氏（索索）君主；年代为传说')
if TAKRUR_END != 1456:
    span('P00232', end=TAKRUR_END, end_precision=C)
if GAO_END != 1325:
    span('P00281', end=GAO_END, end_precision=C)

# ---- D6 Zazzau --------------------------------------------------------------------------------------------------------
if ZAZZAU:
    span('P00451', end=1808, drop_phases=True)
    emirs = [r['ruler_id'] for r in d.rulers('P00451') if int(r['start']) >= 1804 and r['name_en'] != 'Makkam']
    drop(emirs, 'Fulani emir of Zaria appointed under the Sokoto Caliphate (V1): not a ruler of the Hausa kingdom')
    d.set_ruler(rid('P00451', 'Makkam'), end=1808, source=W, reason='Muhammad Makau, last Habe king at Zaria until December 1808',
                note_en='Muhammad Makau; enwiki dates his reign November 1806 – December 1808; fled to Zuba and kept the title',
                note_zh='穆罕默德·马考；英文维基定其在位为1806年11月至1808年12月；逃往祖巴，仍保留王号')

# ---- D7 Waalo ---------------------------------------------------------------------------------------------------------
BRAKS = [
    ('Naatago Tany', '纳塔戈·塔尼', 1287, 1304), ('Fara Yerim', '法拉·耶里姆', 1304, 1316), ('Mbay Yerim', '姆拜·耶里姆', 1316, 1331),
    ('Dembaane Yerim', '登巴内·耶里姆', 1331, 1336), ("N'dyak Kumba Sam Dyakekh", '恩贾克·昆巴·萨姆·贾克赫', 1336, 1343),
    ('Fara Khet', '法拉·赫特', 1343, 1348), ("N'dyak Kumba-gi tyi Ngelogan", '恩贾克·昆巴吉·齐·恩格洛甘', 1348, 1355),
    ("N'dyak Kumba-Nan Sango", '恩贾克·昆巴南·桑戈', 1355, 1367), ("N'dyak Ko N'Dyay Mbanyik", '恩贾克·科·恩贾伊·姆巴尼克', 1367, 1380),
    ('Mbany Naatago', '姆巴尼·纳塔戈', 1380, 1381), ("Meumbody N'dyak", '默姆博迪·恩贾克', 1381, 1398),
    ('Yerim Mbanyik Konegil', '耶里姆·姆巴尼克·科内吉尔', 1398, 1415), ('Yerim Kode', '耶里姆·科德', 1415, 1485),
    ('Fara Toko', '法拉·托科', 1485, 1488), ('Fara Penda Teg Rel', '法拉·彭达·泰格·雷尔', 1488, 1496),
    ('Tykaaka Daro Khot', '恰卡·达罗·霍特', 1496, 1503), ("Naatago Fara N'dyak", '纳塔戈·法拉·恩贾克', 1503, 1508),
    ('Naatago Yerim', '纳塔戈·耶里姆', 1508, 1519), ('Fara Penda Dyeng', '法拉·彭达·让', 1519, 1531),
    ("Tani Fara N'dyak", '塔尼·法拉·恩贾克', 1531, 1542), ('Fara Koy Dyon', '法拉·科伊·琼', 1542, 1549),
    ('Fara Koy Dyop', '法拉·科伊·乔普', 1549, 1552), ('Fara Penda Langan Dyam', '法拉·彭达·兰甘·贾姆', 1552, 1556),
    ('Fara Ko Ndaama', '法拉·科·恩达马', 1556, 1563), ('Fara Aysa Naalem', '法拉·艾萨·纳莱姆', 1563, 1565),
    ('Naatago Kbaari Daaro', '纳塔戈·卡巴里·达罗', 1565, 1576), ('Beur Tyaaka Loggar', '伯尔·恰卡·洛加尔', 1576, 1640),
    ('Yerim Mbanyik Aram Bakar', '耶里姆·姆巴尼克·阿拉姆·巴卡尔', 1640, 1674), ('Naatago Aram Bakar', '纳塔戈·阿拉姆·巴卡尔', 1674, 1708),
    ("N'dyak Aram Bakar Teedyek", '恩贾克·阿拉姆·巴卡尔·泰杰克', 1708, 1733), ("Yerim N'date Bubu", '耶里姆·恩达特·布布', 1733, 1734),
    ('Meu Mbody Kumba Khedy', '默·姆博迪·昆巴·赫迪', 1734, 1735), ('Yerim Mbanyik Anta Dyop', '耶里姆·姆巴尼克·安塔·乔普', 1735, 1735),
    ('Yerim Khode Fara Mbuno', '耶里姆·霍德·法拉·姆布诺', 1735, 1736), ("N'dyak Khuri Dyop", '恩贾克·胡里·乔普', 1736, 1780),
    ('Fara Penda Teg Rel', '法拉·彭达·泰格·雷尔', 1780, 1792), ("N'dyak Kumba Khuri Yay", '恩贾克·昆巴·胡里·亚伊', 1792, 1801),
    ('Saayodo Yaasin Mbody', '萨约多·亚辛·姆博迪', 1801, 1806), ('Kruli Mbaaba', '克鲁利·姆巴巴', 1806, 1812),
    ('Amar Faatim Borso', '阿马尔·法蒂姆·博尔索', 1812, 1821), ('Yerim Mbanyik Teg', '耶里姆·姆巴尼克·泰格', 1821, 1823),
    ('Fara Penda Adam Sal', '法拉·彭达·亚当·萨尔', 1823, 1837), ('Kherfi Khari Daano', '赫尔菲·哈里·达诺', 1837, 1840),
    ('Mbeu Mbody Maalik', '姆伯·姆博迪·马利克', 1840, 1855)]
if WAALO in ('rus', 'gap'):
    span('P00610', end=1855)
    d.set_phase('P00610-01', source=W, end=1548, name_en='Brak Kingdom under Jolof Overlordship',
                reason='Waalo extended to 1855 (S39 D7)')
    d.set_phase('P00610-02', source=W, start=1549, end=1855, name_en='Independent Kingdom of the Brak',
                reason='Waalo extended to 1855 (S39 D7)')
    d.delete_ruler(rid('P00610', 'Ndiadiane Ndiaye'), source=W,
                   reason='semi-legendary founder of the Jolof Empire (already its first ruler there); replaced by the enwiki list of braks')
    for n, z, s, e in BRAKS:
        if WAALO == 'gap':
            if s >= 1350 and e <= 1549:
                continue
            if s < 1350 < e:
                e = 1350
            if s < 1549 < e:
                s = 1549
        note = {'note_en': 'Number 41 in the enwiki list; reign end not given (succeeded in 1735)',
                'note_zh': '英文维基列表第41位；卒年未载（1735年即有继位者）'} if n == 'Yerim Mbanyik Anta Dyop' else {}
        d.add_ruler('P00610', role='monarch', title_id='title.brak', name_en=n, name_zh=z, start=s, end=e, source=W,
                    reason='brak of Waalo per English Wikipedia list', start_precision=C if s < 1549 else '',
                    end_precision=C if e <= 1549 else '', **note)
    if WAALO == 'gap':
        d.add_gap('P00610', last_year=1350, resume_year=1549, source=W,
                  note_en='After a dependency gap (1350–1549: vassal of the Jolof Empire, which the Brak served with tribute and troops), '
                          'Waalo became independent when the Jolof Empire broke up after the battle of Danki (1549); symbolic tribute to '
                          'the Buurba Jolof until 1715. Conquered by France in 1855',
                  note_zh='经依附中断（1350—1549年：为沃洛夫帝国附庸，布拉克纳贡出兵）后，1549年丹基之战沃洛夫帝国瓦解，瓦洛独立；'
                          '至1715年仍向沃洛夫布尔巴象征性纳贡。1855年为法国所征服')

# ---- D8 Kanem-Bornu -----------------------------------------------------------------------------------------------------
if KANEM == 'one':
    span('P00301', end=1893)
    clip('P00301', 1893, 'after Rabih az-Zubayr took Kukawa (1893); the shehus restored at Dikwa in 1900–1902 ruled under French '
                         'and then British control (I2)')
    d.set_ruler(rid('P00301', 'Muhammad al-Amin al-Kanemi'), role='effective_ruler', source=W,
                reason='title rule (v1.10): the Sayfawa mais kept the throne until 1846; al-Kanemi ruled as shehu (sheikh)',
                note_en='Effective ruler from the defence of Bornu against the Fulani (1809); the Sayfawa mais reigned until 1846',
                note_zh='自1809年抵御富拉尼人起为实际统治者；赛法瓦王朝迈在位至1846年')
    um = rid('P00301', 'Umar bin Muhammad al-Kanemi', 1837)
    d.set_ruler(um, role='effective_ruler', end=1846, source=W,
                reason='title rule (v1.10): effective ruler until the last mai was killed (1846)')
    d.add_ruler('P00301', role='monarch', title_id='title.shehu', name_en='Umar bin Muhammad al-Kanemi',
                name_zh='奥马尔·本·穆罕默德·卡内米', start=1846, end=1853, source=W,
                reason='monarch from the end of the Sayfawa (1846; title rule v1.10)',
                note_en='First shehu as monarch after the last Sayfawa mai, Ali V, was killed (1846)',
                note_zh='末代赛法瓦迈阿里五世被杀（1846年）后首位以君主身份在位之谢胡')
    d.add_name('P00301', 'historiographic', 'Kanem Empire', '加涅姆帝国', start=700, end=1380, source=W,
               note_en='Conventional period in Kanem, to the loss of Njimi to the Bilala (c. 1380–1387)',
               note_zh='通行分期，以加涅姆为中心，至约1380—1387年尼米失于比拉拉人')
    d.add_name('P00301', 'historiographic', 'Bornu Empire', '博尔努帝国', start=1380, end=1893, source=W,
               note_en='Conventional period after the move to Bornu (capital Ngazargamu from c. 1472; Kanem recovered in the 16th century)',
               note_zh='迁至博尔努后之通行分期（约1472年起都恩加扎尔加穆；16世纪收复加涅姆）')

# ---- D9 Kongo ---------------------------------------------------------------------------------------------------------
if KONGO_END != 1862:
    span('P00679', end=KONGO_END)
    d.delete_ruler(rid('P00679', 'Pedro V', 1859), source=W,
                   reason='installed with Portuguese troops after swearing vassalage to Portugal (V1); reigned as a vassal 1859–1891')
    clip('P00679', KONGO_END, 'after the end of the independent kingdom')

# ---- D10 Bamum --------------------------------------------------------------------------------------------------------
if BAMUM_END != 1923:
    span('P00684', end=BAMUM_END)
    d.set_ruler(rid('P00684', 'Ibrahim Njoya'), end=BAMUM_END, source=W, reason='end of the independent kingdom (I2)',
                note_en=f'Reigned on under German, then French rule until deposed by the French (1923; died 1933)',
                note_zh='此后在德国、法国统治下继续在位，至1923年为法国所废（1933年卒）')

# ---- D11 Zimbabwe plateau -------------------------------------------------------------------------------------------
if ZIMBABWE:
    span('P00568', start_precision=C, end_precision=C)
    d.set_polity('P00568', source=W, present_day_codes='ZAF;ZWE', evidence_tier='C')
    span('P00593', end=1450, start_precision=C, end_precision=C, certainty=DIS, drop_phases=True)
    d.set_polity('P00593', source=W, evidence_tier='C')

# ---- D12 Agadez -------------------------------------------------------------------------------------------------------
if AGADEZ_GAP:
    d.add_gap('P00698', last_year=1500, resume_year=1591, source=W,
              note_en='After a dependency gap (1500–1591: conquest by the Songhai Empire, then occupation by Kanta\'s Kebbi), the '
                      'sultanate regained its independence after the fall of Songhai (battle of Tondibi, 1591); the sultan\'s line '
                      'continued throughout. Decline in the 17th century. Ends with French occupation (1906, I2). Nominally continued: '
                      'the sultan of Agadez remains a traditional ruler in Niger',
              note_zh='经依附中断（1500—1591年：为桑海帝国所征服，继为坎塔之凯比所占）后，桑海覆亡（1591年通迪比之战）而苏丹国复独立；'
                      '苏丹世系始终未绝。17世纪衰落。1906年法国占领而止（I2）。名义上延续：阿加德兹苏丹至今为尼日尔传统统治者')
    span('P00698', 2, certainty=DIS)

# ---- D1 notes, precision, codes and names --------------------------------------------------------------------------
if NOTES:
    N = {
        'P00166': dict(
            end_precision=C,
            note_en=('Wagadu of the Soninke, documented from the late 8th century (al-Fazari; al-Khwarizmi 830); founding traditions '
                     '(Dinga, c. 300 or earlier) are legendary (I4 case note S34). The Almoravid "conquest" of 1076 is disputed '
                     '(Conrad and Fisher) and was not an interruption. Conquered by the Sosso (by 1203); the rulers of Koumbi later '
                     'became allies and vassals of Mali (c. 1240)')
            if EARLY else
            ('Wagadu of the Soninke; founding traditional (c. 300, legendary), documented from the late 8th century (al-Fazari). '
             'Conquered by the Sosso (by 1203)'),
            note_zh=('索宁克人之瓦加杜，自8世纪末有据（法扎里；花剌子密830年）；建国传说（丁加，约300年或更早）属传说（I4案例S34）。'
                     '1076年阿尔摩拉维德"征服"有争议（康拉德与费希尔），未构成中断。约1203年为索索所灭；昆比统治者后为马里之盟友与附庸（约1240年）')
            if EARLY else '索宁克人之瓦加杜；建国为传说（约300年），自8世纪末有据（法扎里）。约1203年为索索所灭'),
        'P00232': dict(
            note_en=('Kingdom of the Senegal valley, first named in Arabic sources in the 10th century and already established then; the '
                     'Dya\'ogo dynasty (from c. 500) and the Manna conquest (826) are known from tradition. War Jabi made Islam the state '
                     'religion (before 1040). Conquered by Mali c. 1285 and ruled by Malian farba governors (V1); later Fula dynasties '
                     '(Lam Termess, Lam Taaga) and the Denianke (1526) are separate')
            if TAKRUR_END == 1285 else
            'Kingdom of the Senegal valley; tributary to Mali from c. 1285; conquered by the Jolof Empire (1456)',
            note_zh=('塞内加尔河谷王国，10世纪始见于阿拉伯史料，时已立国；贾奥戈王朝（约500年起）与曼纳氏征服（826年）出自传说。'
                     '瓦尔·贾比奉伊斯兰为国教（1040年前）。约1285年为马里征服，由马里法尔巴总督治理（V1）；其后富拉诸王朝（拉姆·泰尔梅斯、拉姆·塔加）与德尼安凯（1526年）另计')
            if TAKRUR_END == 1285 else '塞内加尔河谷王国；约1285年起臣属马里；1456年为沃洛夫帝国所征服'),
        'P00281': dict(
            note_en=('Za (Zuwa) kingdom of the Songhai at Kukiya and Gao, first named by al-Khwarizmi (9th century); al-Ya\'qubi (c. 872) '
                     'calls it the greatest realm of the Sudan. Zuwa Kusoy converted to Islam in 1009–1010. Conquered by Mali towards '
                     'the end of the 13th century (enwiki infobox: 1325, when Mansa Musa passed Gao); the Sonni of Kukiya later founded '
                     'the Songhai Empire'),
            note_zh=('桑海人之扎（祖瓦）王国，都库基亚与加奥，花剌子密（9世纪）始有记载；雅库比（约872年）称之为苏丹诸国之最。'
                     '祖瓦·库索伊于1009—1010年改宗伊斯兰。13世纪末为马里所征服（英文维基信息框作1325年，即曼萨·穆萨过加奥时）；其后库基亚之索尼王朝建立桑海帝国')),
        'P00440': dict(
            start_precision=C, certainty=DIS,
            note_en=('Founding by Bagauda (999) is the date of the Kano Chronicle, compiled in the 19th century from older tradition; '
                     'rulers before the 15th century are traditional. Tributary at times to Bornu and Kwararafa without losing its own '
                     'succession and army (I5). Taken in the Fulani jihad (1805); Muhammad Alwali was killed in 1807'),
            note_zh=('巴高达建国（999年）系《卡诺编年史》之年代，该史19世纪据旧传说编成；15世纪以前诸王出自传说。'
                     '曾数度向博尔努、夸拉拉法纳贡，然自有继承与军队（I5）。1805年于富拉尼圣战中陷落；穆罕默德·阿尔瓦利1807年被杀')),
        'P00451': dict(
            start_precision=C, certainty=DIS,
            note_en=('Founding by Gunguma (1010) is the date of the regnal list; there is a gap in the list until 1505. Queen Amina '
                     'expanded the kingdom in the 16th century. Taken in the Fulani jihad (December 1808); the Fulani emirs of Zaria '
                     'ruled under the Sokoto Caliphate. The Habe king Muhammad Makau fled to Zuba and kept the title; his successors '
                     'founded Abuja (1825), independent until the British conquest (1902) — a separate polity (R3), not yet in the data')
            if ZAZZAU else 'Founding by Gunguma (1010) is the date of the regnal list',
            note_zh=('贡古马建国（1010年）系王表年代；王表至1505年有缺。16世纪阿米娜女王拓地。1808年12月于富拉尼圣战中陷落；'
                     '扎里亚富拉尼埃米尔受索科托哈里发国节制。豪萨王穆罕默德·马考逃往祖巴而保留王号；其继承者建阿布贾（1825年），至英国征服（1902年）仍独立——为另一政体（R3），尚未收录')
            if ZAZZAU else '贡古马建国（1010年）系王表年代'),
        'P00474': dict(
            start_precision=C, end_precision='', certainty=DIS,
            note_en=('Igbo priest-kingdom ruled by the eze Nri; its authority rested on ritual and the ndi Nri officials, not on an army. '
                     'The dates of the eze come from a reconstructed king list (Ìfikuánim 1043; Chambers 2005 places him c. 1225; '
                     'enwiki infobox "9th century"). British forces made the eze Nri renounce his ritual power (1911); surrender 1912 '
                     '(enwiki). Nominally continued: the eze Nri remains a traditional ruler'),
            note_zh=('伊博人之祭司王国，由埃泽·恩里统治；其权威基于仪式与恩迪恩里官员，而非军队。埃泽年代出自重建之王表'
                     '（伊菲库阿尼姆1043年；钱伯斯2005年定于约1225年；英文维基信息框作"9世纪"）。英军迫使埃泽·恩里放弃仪式权力（1911年）；1912年投降（英文维基）。名义上延续：埃泽·恩里至今为传统统治者')),
        'P00503': dict(
            start_precision=C, end_precision=C, certainty=DIS,
            note_en=('Kingdom of the Ooni of Ile-Ife in its classical period (enwiki: c. 1200–1420; golden age 1200–1400), known from '
                     'archaeology and oral tradition. The end marks the eclipse of Ife by Oyo and Benin, not a dissolution: the Ooni '
                     'kingdom continued as a smaller state (its later history is a Stage 7 question)'),
            note_zh=('伊费城奥尼王国之古典时期（英文维基：约1200—1420年；1200—1400年为黄金时代），据考古与口传可知。'
                     '终年标志伊费为奥约与贝宁所掩，而非灭亡：奥尼王国以小邦延续（其后历史留待第7阶段）')),
        'P00505': dict(
            start=1050, start_precision='century', certainty=DIS,
            note_en=('First Akan state, centred on Bono Manso (founded c. 1000; enwiki "11th century"); king lists (Meyerowitz, from 1295) '
                     'are unreliable. Conquered by the Asante under Opoku Ware I (1722–1723); the royal line was re-established at '
                     'Techiman under Asante rule (c. 1740)'),
            note_zh=('首个阿坎国家，以博诺曼索为中心（约1000年建城；英文维基"11世纪"）；王表（迈耶罗维茨，自1295年）不可靠。'
                     '1722—1723年为阿散蒂奥波库·瓦雷一世所灭；王系后于阿散蒂治下在泰基曼重建（约1740年）')),
        'P00542': dict(
            start_precision=C, certainty=DIS,
            note_en=('Oba dynasty from Eweka I (1180, traditional; enwiki also gives 1200), after the Ogiso kings; documented from '
                     'Portuguese contact (1485). Ends with the British punitive expedition (February 1897). Nominally continued: the '
                     'Oba of Benin remains a traditional ruler'),
            note_zh=('奥巴王朝始于埃韦卡一世（1180年，传统年代；英文维基亦作1200年），继奥吉索诸王；自葡萄牙人接触（1485年）有据。'
                     '1897年2月英国讨伐而止。名义上延续：贝宁奥巴至今为传统统治者')),
        'P00554': dict(
            start_precision=C, end_precision=C,
            note_en=('Kingdom of the Kante at Sosso; Soumaoro Kante ruled Ghana\'s former capital (by 1203). Defeated by Sundiata at '
                     'Kirina (1235, Delafosse\'s date, not firmly established)'),
            note_zh=('坎特氏之索索王国；苏毛罗·坎特约1203年起统治加纳故都。基里纳之战为松迪亚塔所败（1235年，德拉福斯所定，未确证）')),
        'P00582': dict(
            start_precision=C, end_precision=C,
            note_en=('From Sundiata Keita\'s victory at Kirina (1235, traditional date). Lost the Sahel to Songhai in the 15th century '
                     'and the west to the Fula in the 16th; ends with the sack of Niani by the Bamana of Ségou (c. 1670); the Keita '
                     'continued as local rulers in Kangaba'),
            note_zh=('始于松迪亚塔·凯塔基里纳之胜（1235年，传统年代）。15世纪萨赫勒失于桑海，16世纪西部失于富拉；约1670年塞古班巴拉人洗劫尼亚尼而止；凯塔氏以地方统治者延续于康加巴')),
        'P00610': dict(
            start_precision=C, certainty='',
            note_en=('Wolof kingdom of the lower Senegal ruled by the Brak (Mbooj house); founded 1287 by tradition (enwiki). Vassal of '
                     'the Jolof Empire from c. 1350 with its own succession and government (Rus model, S30); independent after the '
                     'battle of Danki (1549), though symbolic tribute to the Buurba Jolof continued until 1715. Conquered by France (1855)')
            if WAALO == 'rus' else
            ('Wolof kingdom of the lower Senegal ruled by the Brak (Mbooj house); founded 1287 by tradition (enwiki). Vassal of the '
             'Jolof Empire from c. 1350')
            if WAALO == 'gap' else '',
            note_zh=('塞内加尔河下游之沃洛夫王国，由布拉克（姆博伊家族）统治；据传说建于1287年（英文维基）。约1350年起为沃洛夫帝国附庸，自有继承与政府（罗斯模式，S30）；'
                     '1549年丹基之战后独立，然至1715年仍向沃洛夫布尔巴象征性纳贡。1855年为法国所征服')
            if WAALO == 'rus' else
            '塞内加尔河下游之沃洛夫王国，由布拉克（姆博伊家族）统治；据传说建于1287年（英文维基）。约1350年起为沃洛夫帝国附庸'
            if WAALO == 'gap' else ''),
        'P00613': dict(
            start_precision=C, end_precision='', certainty=DIS,
            note_en=('Hausa kingdom; founding (Dakka, before 1300) traditional. Birnin Zamfara was destroyed by Gobir (c. 1756); the '
                     'kings held out at Kiawa and later Anka (not a gap: territory held). Part of Zamfara joined the Sokoto jihad (1804); '
                     'the sarkin Zamfara at Anka still ruled a distinct kingdom when the British took Sokoto (1903). Whether Anka was '
                     'independent of Sokoto after c. 1805 (I5) is unresolved'),
            note_zh=('豪萨王国；建国（达卡，1300年以前）为传说。约1756年比尔宁扎姆法拉为戈比尔所毁；诸王据守基亚瓦、后迁安卡（非中断：仍据领土）。'
                     '扎姆法拉部分加入索科托圣战（1804年）；英国取索科托（1903年）时，安卡之扎姆法拉王仍统治一独立王国。约1805年后安卡是否独立于索科托（I5）尚未定')),
        'P00661': dict(
            start_precision=C, certainty=DIS,
            note_en=('Union of the Wolof and Serer states under the Buurba Jolof, founded by the semi-legendary Ndiadiane Ndiaye '
                     '(c. 1350, enwiki). Broke up after the battle of Danki (1549): Cayor independent, the empire reduced to the Kingdom '
                     'of Jolof'),
            note_zh=('沃洛夫与塞雷尔诸国在沃洛夫布尔巴下之联合，由半传说人物恩迪亚迪亚内·恩迪亚耶所建（约1350年，英文维基）。'
                     '1549年丹基之战后瓦解：卡约尔独立，帝国缩为沃洛夫王国')),
        'P00698': dict(
            start_precision=C, certainty=DIS,
            note_en=('Tuareg sultanate of the Aïr, founded c. 1405 by oral tradition (seat at Agadez from 1430 or 1449). Conquered by the '
                     'Songhai Empire (1500)'),
            note_zh=('阿伊尔之图阿雷格苏丹国，据口传约1405年建立（1430年或1449年起以阿加德兹为驻地）。1500年为桑海帝国所征服'))
        if AGADEZ_GAP else dict(
            start_precision=C, certainty=DIS,
            note_en=('Tuareg sultanate of the Aïr, founded c. 1405 by oral tradition. Tributary to Songhai (1500–1591) and occupied '
                     'for a time by Kebbi. Ends with French occupation (1906, I2); nominally continued to the present'),
            note_zh='阿伊尔之图阿雷格苏丹国，据口传约1405年建立。1500—1591年臣属桑海，一度为凯比所占。1906年法国占领而止（I2）；名义上延续至今'),
        'P00717': dict(
            start_precision=C, certainty=DIS,
            note_en=('Aja kingdom of Allada; the king list begins c. 1440 (enwiki infobox: established 12th/13th century). Tributary to '
                     'Oyo. Conquered by Dahomey under Agaja (March 1724); a subordinate royalty was allowed later (from 1734/1742)'),
            note_zh=('阿拉达之阿贾王国；王表始于约1440年（英文维基信息框：建于12/13世纪）。向奥约纳贡。1724年3月为达荷美阿加贾所灭；其后（1734/1742年起）准立附属王室')),
        'P00731': dict(
            note_en=('From the accession of Sonni Ali (1464); Askia Muhammad took power in 1493 (same state, R2 v1.11). Ends with the '
                     'Moroccan victory at Tondibi (1591); the Askia continued in Dendi (1591–1901), a separate polity (R3), not yet in the data'),
            note_zh=('始于索尼·阿里即位（1464年）；阿斯基亚·穆罕默德1493年掌权（同一国家，R2 v1.11）。1591年通迪比之战摩洛哥获胜而止；'
                     '阿斯基亚王朝于登迪延续（1591—1901年），为另一政体（R3），尚未收录')),
        'P00754': dict(
            start_precision=C,
            note_en=('Serer kingdom renamed Saloum by Mbegan Ndour (c. 1494); a Jolof vassal until 1549. Taken into French Senegal after '
                     'the campaigns against Maba Diakhou Bâ (1867, enwiki). Nominally continued until 1969 (death of the last Maad '
                     'Saloum, Fode N\'Gouye Joof); title restored as a traditional office (2017)'),
            note_zh=('塞雷尔王国，约1494年由姆贝甘·恩杜尔更名为萨卢姆；至1549年为沃洛夫附庸。征讨马巴·迪亚库·巴之后并入法属塞内加尔（1867年，英文维基）。'
                     '名义上延续至1969年（末代萨卢姆玛德福德·恩古耶·乔夫卒）；2017年复为传统职位')),
        'P00301': dict(
            start_precision=C,
            note_en=('Founded in Kanem c. 700 under the Duguwa; the Sayfawa from Hummay (c. 1085) converted to Islam. Lost Kanem to the '
                     'Bilala c. 1380–1387 and re-centred in Bornu (Ngazargamu from c. 1472; Kanem recovered in the 16th century) — one '
                     'state in enwiki, so not split (R3). Muhammad al-Kanemi ruled from 1809 and his son Umar ended the Sayfawa (1846): '
                     'an internal takeover, a phase (R2 v1.11). Ends with the conquest of Rabih az-Zubayr (1893). Nominally continued: '
                     'the shehus were restored at Dikwa under French control (1900), then the Borno emirate under British rule'),
            note_zh=('约700年在杜古瓦王朝下建于加涅姆；自胡梅（约1085年）起赛法瓦王朝改宗伊斯兰。约1380—1387年加涅姆失于比拉拉人，重心移至博尔努'
                     '（约1472年起都恩加扎尔加穆；16世纪收复加涅姆）——英文维基视为同一国家，故不分（R3）。穆罕默德·卡内米自1809年掌权，其子奥马尔1846年终结赛法瓦王朝：'
                     '内部易主，为阶段（R2 v1.11）。1893年为拉比赫·祖拜尔所灭而止。名义上延续：1900年谢胡于法国控制下在迪克瓦复位，后为英治博尔诺酋长国')),
        'P00679': dict(
            start_precision=C,
            note_en=('Founded by Lukeni lua Nimi (c. 1390). Civil wars after the battle of Mbwila (1665), São Salvador abandoned '
                     '1678–1705, rival kings holding territory (not a gap). Ends when Pedro V took São Salvador with Portuguese troops '
                     'after swearing vassalage to Portugal (1859; V1). Nominally continued until 1914, when Portugal abolished the '
                     'titular monarchy')
            if KONGO_END == 1859 else
            (f'Founded by Lukeni lua Nimi (c. 1390). Sovereign until {KONGO_END} (enwiki); Portuguese vassal afterwards. Nominally '
             'continued until 1914'),
            note_zh=('卢肯尼·卢阿·尼米所建（约1390年）。1665年姆布维拉之战后内战，1678—1705年圣萨尔瓦多被弃，诸王各据领土（非中断）。'
                     '1859年佩德罗五世宣誓臣属葡萄牙后借葡军取圣萨尔瓦多而止（V1）。名义上延续至1914年葡萄牙废除名义君主制')
            if KONGO_END == 1859 else f'卢肯尼·卢阿·尼米所建（约1390年）。至{KONGO_END}年为主权国家（英文维基）；此后为葡萄牙附庸。名义上延续至1914年'),
        'P00684': dict(
            start_precision=C, certainty=DIS,
            note_en=('Founded by Nchare Yen at Foumban (c. 1394, traditional); reign dates before the 19th century are reconstructed. '
                     'Germany claimed the area from 1884, but the Germans first reached Foumban in 1902, when Njoya accepted German '
                     'protection (I2). Nominally continued: Njoya reigned until deposed by the French (1923); the sultan of Bamum remains '
                     'a traditional ruler')
            if BAMUM_END == 1902 else 'Founded by Nchare Yen at Foumban (c. 1394, traditional)',
            note_zh=('恩恰雷·延建于丰班（约1394年，传统年代）；19世纪以前王年为重建。德国1884年起宣称其地，然1902年德人方至丰班，恩乔亚接受德国保护（I2）。'
                     '名义上延续：恩乔亚在位至1923年为法国所废；巴穆姆苏丹至今为传统统治者')
            if BAMUM_END == 1902 else '恩恰雷·延建于丰班（约1394年，传统年代）'),
        'P00568': dict(
            note_en=('Capital on Mapungubwe Hill (c. 1220 – c. 1300, enwiki; older accounts c. 1075–1220 including the K2 phase); '
                     'known from archaeology only (three-level settlement hierarchy, elite hilltop with stone walls, gold burials), '
                     'hence tier C. Rulers named in Venda traditions are not entered'),
            note_zh=('都马蓬古布韦山（约1220—约1300年，英文维基；旧说含K2阶段作约1075—1220年）；仅据考古可知（三级聚落等级、石墙环绕之精英山顶、黄金墓葬），'
                     '故列C级。文达传说所载诸王未录')),
        'P00593': dict(
            note_en=('Shona kingdom of Great Zimbabwe; monumental building from the 13th century, an important trade centre by 1250. '
                     'Replaced in the 15th century by Mutapa (Nyatsimba Mutota, c. 1430–1450) and Butua as the powers of the plateau; the '
                     'site stayed inhabited into the 16th/17th century (enwiki infobox end). Known from archaeology only, hence tier C')
            if ZIMBABWE else '',
            note_zh=('大津巴布韦之绍纳王国；13世纪起营建巨石建筑，1250年已为重要商贸中心。15世纪为穆塔帕（尼亚茨姆巴·穆托塔，约1430—1450年）与布图阿所取代；'
                     '遗址至16/17世纪仍有人居（英文维基信息框之终年）。仅据考古可知，故列C级') if ZIMBABWE else ''),
        'P00705': dict(
            start_precision=C, end_precision=C,
            note_en=('Kalanga kingdom of the Torwa dynasty at Khami, founded c. 1425 as Great Zimbabwe declined; first written record '
                     'by Ahmad ibn Majid (1502). Conquered by Changamire Dombo, founder of the Rozvi Empire (c. 1683)'),
            note_zh=('卡兰加人托尔瓦王朝之王国，都卡米，约1425年随大津巴布韦衰落而兴；艾哈迈德·伊本·马吉德（1502年）始有记载。约1683年为罗兹维帝国创立者昌加米雷·东博所灭')),
        'P00711': dict(
            start_precision=C, certainty=DIS,
            note_en=('Founded by Nyatsimba Mutota (c. 1430). Portuguese vassal 1629–c. 1663 (Mavura installed with Portuguese help; the '
                     'treaty concessions were never carried out, so nominal, I1) and again from 1694. Fragmented in the civil war of '
                     '1759–1760; the dynasty survived in Chidima (no rulers known 1759–1803). End disputed: enwiki gives Portuguese '
                     'conquest in 1884 (older versions 1888), the last mwenemutapa Chioko Dambamupute to 1902, or 1917 (killed in battle)'),
            note_zh=('尼亚茨姆巴·穆托塔所建（约1430年）。1629—约1663年为葡萄牙附庸（马武拉借葡人之助即位；条约让与从未施行，属名义，I1），1694年后复然。'
                     '1759—1760年内战中分裂；王朝存于奇迪马（1759—1803年王名不详）。终年有争议：英文维基作1884年葡萄牙征服（旧版1888年），末代姆韦内穆塔帕奇奥科·丹巴穆普特至1902年，或1917年（战死）')),
    }
    for pid, kw in N.items():
        if kw.get('note_en') == '':
            continue
        span(pid, **kw)
    for pid in B1:                                           # spans not touched above: source only
        for s in d.spans(pid):
            if s['source'] != W:
                span(pid, int(s['span_no']))
    for pid, codes in (('P00166', 'MRT;MLI'), ('P00232', 'MRT;SEN'), ('P00610', 'SEN;MRT'), ('P00301', 'TCD;NGA;NER;CMR'),
                       ('P00731', 'MLI;NER'), ('P00582', 'MLI;GIN;SEN;GMB;MRT'), ('P00711', 'ZWE;MOZ')):
        d.set_polity(pid, source=W, present_day_codes=codes)
    for pid, en, zh in (('P00166', 'Wagadu', '瓦加杜'), ('P00232', 'Tekrur', '特克鲁尔'), ('P00505', 'Bonoman', '博诺曼'),
                        ('P00717', 'Kingdom of Allada', '阿拉达王国'), ('P00711', 'Monomotapa', '莫诺莫塔帕'),
                        ('P00705', 'Torwa state', '托尔瓦国'), ('P00679', 'Kongo dia Ntotila', '刚果迪亚恩托蒂拉')):
        d.add_name(pid, 'alternative', en, zh, source=W)
    d.set_ruler(rid('P00505', 'Ameyaw Kwakye I'), start=1712, source=W, reason='last Bonohene 1712–1740 per the enwiki king list; Bono fell in 1723')

# ---- D13 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    d.add_relation('P00166', 'P00554', 'succeeded_by', start=GHANA_END if GHANA_END != 1250 else 1203, certainty='probable', source=W,
                   note_en='Sosso conquest of Koumbi Saleh', note_zh='索索攻取昆比萨利赫')
    d.add_relation('P00554', 'P00582', 'succeeded_by', start=1235, source=W, note_en='Battle of Kirina', note_zh='基里纳之战')
    d.add_relation('P00661', 'P00796', 'succeeded_by', start=1549, source=W,
                   note_en='After the battle of Danki the empire was reduced to the Kingdom of Jolof', note_zh='丹基之战后帝国缩为沃洛夫王国')
    d.add_relation('P00795', 'P00661', 'split_from', start=1549, source=W, note_en='Battle of Danki', note_zh='丹基之战')
    if WAALO == 'rus':
        d.add_relation('P00610', 'P00661', 'vassal_of', start=1350, end=1549, certainty='probable', source=W,
                       note_en='Own Brak succession and government; tribute until 1549 (symbolic until 1715)',
                       note_zh='自有布拉克继承与政府；纳贡至1549年（象征性至1715年）')
    d.add_relation('P00754', 'P00661', 'vassal_of', start=1494, end=1549, certainty='probable', source=W)
    d.add_relation('P00440', 'P00922', 'succeeded_by', start=1805, source=W, note_en='Fulani jihad', note_zh='富拉尼圣战')
    if ZAZZAU:
        d.add_relation('P00451', 'P00922', 'succeeded_by', start=1808, source=W, note_en='Fulani jihad', note_zh='富拉尼圣战')
    d.add_relation('P00568', 'P00593', 'succeeded_by', start=1300, certainty='probable', source=W)
    d.add_relation('P00593', 'P00711', 'succeeded_by', start=1450, certainty='probable', source=W)
    d.add_relation('P00593', 'P00705', 'succeeded_by', start=1450, certainty='probable', source=W)
    d.add_relation('P00705', 'P00844', 'succeeded_by', start=1683, source=W, note_en='Conquest by Changamire Dombo', note_zh='昌加米雷·东博征服')

d.save()
