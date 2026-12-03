"""S375 — Stage 3 close session C9, calibration III: the pre-1800 drift outliers.

Scope (roadmap "Stage 3 close", C9): the 137 phases the S373 drift screen marked as graded well above or below era-and-size peers
(`notes/review/S373-C7-worklist.csv`, session C9) and the non-S cells of the 16 phases passed on by C8
(`notes/review/S374-C8-carried.csv`): 153 phases. Each grade is re-read against the rubric rows as written (v2.3) and the anchors.
Principle (Xuhui, S373): the same standard everywhere, not regional averages; a flagged phase whose evidence supports its grades is
kept, whatever its residual.

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S375-C9.md):
  D1  Drift-high cells graded above their rubric row: 'a' 57 cells in 39 phases lowered one step (Military A where the record
      shows regional hegemony or a defence, not macro-regional dominance; Culture A where the forms are famous but did not shape
      neighbouring peoples; Economy A where the polity was prosperous for its region but not among the world's leading economies;
      Technology A without a world-frontier advantage; Governance A without codified law or rule-bound succession). One cell, the
      Aztec Governance of 1502–1519, is off the list: the leaderboard check found it above the same system in the phase before |
      'b' only the clear cases lowered; the 14 borderline cells named in the report kept.
  D2  Drift-low Governance D in phases whose bureaucracy still worked: 'a' 5 cells raised to B (the rubric's B row: a standing
      bureaucracy, power leaning on rulers or strongmen) | 'b' kept at D as part of the decline.
  D3  D grades resting only on an absent record (rubric G5: without evidence a grade is C, "Limited evidence;"): 'a' 26 cells in 17
      phases raised to C, including 14 cells in 8 phases outside the drift list that carry the same lines | 'b' only the 12 cells
      in the 9 listed phases.
  D4  The other phases on the list (101 of 153, including every anchor phase): 'a' kept, each recorded in the review list with its reading |
      'b' (no alternative beyond D1–D3 b).
Run from the repo root:  python changes/S375_C9_calibration_III.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S375'
RUBRIC = '2.3'
TODAY = '2026-12-02'
d = Data('.', session=SES)

# ------------------------------------------------------------------ sources (accessed 2026-12-02; search extracts)
SRC = [
    ('martin_kaanul_2024', 'Simon Martin, "In search of the serpent kings: From Dzibanche to Calakmul", Ancient Mesoamerica (2024); with the '
     'Cambridge Core studies of the Kaanu\'l hegemony (c. 500–751; hypothetical maximum extent about 210,000 km²)',
     'https://doi.org/10.1017/S095653612200030X',
     'The Kaanu\'l high kings (kaloomte\') installed and supervised vassal kings (Naranjo 546 and 693; Caracol 619); the vassal courts '
     'kept their own dynasties. Supports Military A for the hegemon and Governance B (S375 D1).'),
    ('whe_tarascan', 'World History Encyclopedia, "Tarascan Civilization" (M. Cartwright): a highly centralised, hierarchical system over '
     'some 90 cities around Lake Pátzcuaro; empire of over 75,000 km²; enwiki "Purépecha Empire": possibly the first truly territorial '
     'state of Mesoamerica, an administrative bureaucracy at Tzintzuntzan from about 1440; no written records',
     'https://www.worldhistory.org/Tarascan_Civilization/', ''),
    ('unesco_kilwa', 'UNESCO Silk Roads Programme, "Kilwa Kisiwani: an East African trading port on the Maritime Silk Roads": Husuni Kubwa '
     '(14th century), Yuan porcelain at the palace, Ibn Battuta\'s visit (1331); World History Encyclopedia, "Kilwa": the gold of Great '
     'Zimbabwe through Sofala', 'https://en.unesco.org/silkroad/node/11106', ''),
    ('britannica_bayan_yuan', 'Encyclopaedia Britannica, "Bayan" and "Togon-temür": Bayan held almost complete control of the government in '
     'the early years of Togon-temür, suspended the civil-service examinations; deposed in 1340',
     'https://www.britannica.com/biography/Bayan-Mongol-minister', ''),
]
for sid, cit, url, note in SRC:
    d.add_source(sid, cit, url, TODAY, note)

DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
changed = []
def regrade(scope, src, why, **cells):
    """cells: dim=(grade, why_en, why_zh); why_en None keeps the stored line."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    f = {k: old[k] for k in DIMS}
    for k in DIMS:
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = old[f'{k}_why_en'], old[f'{k}_why_zh']
    f['note_en'], f['note_zh'] = old['note_en'], old['note_zh']
    for k, (g, en, zh) in cells.items():
        assert k in DIMS, k
        assert g != old[k], (scope, k, g)
        if en is None:
            en, zh = old[f'{k}_why_en'], old[f'{k}_why_zh']
        assert len(en.split()) <= 25 and len(zh) <= 50, (scope, k, len(en.split()), len(zh))
        changed.append((scope, k, old[k], g, why))
        f[k] = g
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = en, zh
    d.set_rating(scope, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (scope, q, old[q], new[q])

# ------------------------------------------------------------------ D1 a: drift-high cells above their rubric row
T = 'rubric row (C9, S375 D1 a)'
K = None   # keep the stored line
# Central America
regrade('P02433-02', 'enwiki;martin_kaanul_2024', T,
        mil=('B', 'Regional wins as a Kaanu\'l ally: defeated Tikal (562) and conquered Naranjo (631).',
             '作为卡安王朝盟友取得区域胜利：击败蒂卡尔（562年）、征服纳兰霍（631年）。'))
regrade('P00196-06', 'enwiki;martin_kaanul_2024', T,
        cult=('B', "Calakmul's great pyramids and codex-style vases: famous Classic Maya art with limited diffusion.",
              '卡拉克穆尔大金字塔与抄本风格陶瓶：著名古典玛雅艺术，扩散有限。'),
        gov=('B', 'Overlord of the lowland kings through installations and alliances; the vassal kingdoms kept their own courts.',
             '以扶立与联盟统御低地诸王；附庸诸国保有各自宫廷。'))
regrade('P00151-05', 'enwiki', T,
        cult=('B', 'Temples I–VI and twin-pyramid groups: distinctive Classic Maya monuments with limited diffusion.',
              '一至六号神庙与双金字塔建筑群：独特之古典玛雅建筑，扩散有限。'))
regrade('P02443-01', 'enwiki', T,
        econ=('B', 'Maritime trade through Isla Cerritos: clearly prosperous for Mesoamerica, not among the world\'s leading economies.',
              '经伊斯拉塞里托斯港之海上贸易：在中美洲明显繁荣，非世界领先经济体。'),
        cult=('B', 'The Castillo and the Great Ballcourt: famous monuments; the Feathered Serpent cult spread within Yucatán.',
              '卡斯蒂略金字塔与大球场：著名建筑；羽蛇崇拜传播于尤卡坦境内。'))
regrade('P00707-01', 'enwiki', T,
        mil=('B', 'Regional hegemony: conquest of the Basin of Mexico and Morelos.', '区域霸权：征服墨西哥盆地与莫雷洛斯。'))
regrade('P00623-02', 'enwiki;whe_tarascan', T,
        mil=('B', 'Regional hegemony in west Mexico; defeated the Aztec army in 1479 and fortified the frontier.',
             '称霸墨西哥西部；1479年击败阿兹特克军并设防边境。'),
        tech=('B', 'Copper, bronze and silver metallurgy, the most advanced in Mesoamerica: regional importance.',
              '铜、青铜与银冶金居中美洲之首，具区域意义。'),
        gov=('B', 'A centralised territorial state with a bureaucracy at Tzintzuntzan (c. 1440); no written law.',
             '以钦聪灿为中心之集权领土国家，约1440年设官僚；无成文法。'),
        soc=('C', 'Limited evidence; multi-ethnic frontier settlers under tribute.', '证据有限；多族裔边疆移民承担贡赋。'))
regrade('P00707-04', 'enwiki', T,
        gov=('B', 'A hegemonic tributary empire: conquered city-states kept their own rulers under tribute collectors.',
             '霸权式纳贡帝国：被征服城邦保留本地君主，由收贡官监管。'))
regrade('P00707-05', 'enwiki', T + '; off the list, same system as P00707-04',
        gov=('B', "Moctezuma II centralised the court, but conquered city-states still kept their own rulers under tribute collectors.",
             '蒙特祖马二世集权于宫廷，然被征服城邦仍保留本地君主，由收贡官监管。'))
# East Africa
regrade('P00425-05', 'enwiki;unesco_kilwa', T,
        cult=('B', "Husuni Kubwa and the Great Mosque's domed extension: distinctive Swahili architecture with limited diffusion.",
              '胡苏尼库布瓦宫与大清真寺穹顶扩建：独特斯瓦希里建筑，扩散有限。'))
# North Africa
regrade('P00066-06', 'enwiki', T,
        cult=('B', "Taharqa's building at Karnak, Kawa and Jebel Barkal: an archaising revival of Egyptian forms.",
              '塔哈尔卡于卡纳克、卡瓦与博尔戈尔山之营建：复古埃及形制。'))
regrade('P00064-11', 'enwiki', T,
        mil=('B', 'Won the Mercenary War and conquered southern Iberia: regional hegemony after the loss of Sicily.',
             '赢得雇佣兵战争并征服伊比利亚南部：失西西里后之区域霸权。'))
regrade('P00123-01', 'enwiki', T,
        econ=('B', 'Grain exports and settled agriculture: clearly prosperous for its region.', '谷物出口与定居农业：在本区域明显繁荣。'),
        mil=('B', "Rome's ally at Zama; seized Carthaginian lands: regional hegemony in North Africa.",
             '扎马之战为罗马盟军；蚕食迦太基土地：北非区域霸权。'),
        gov=('B', "A centralised kingdom with towns and coinage, resting on Masinissa's personal rule.",
             '有城镇与钱币之集权王国，依赖马西尼萨个人统治。'))
regrade('P00066-12', 'enwiki', T,
        cult=('B', 'The temples of Naqa, the Meroë pyramids and Meroitic writing: distinctive, with limited diffusion.',
              '纳卡神庙、麦罗埃金字塔与麦罗埃文字：独特而扩散有限。'))
regrade('P00325-02', 'enwiki', T,
        econ=('B', "Ifriqiya's grain and trade with Sicily: clearly prosperous for its region.", '伊弗里基亚之谷物及与西西里之贸易：在本区域明显繁荣。'))
regrade('P00354-01', 'enwiki', T,
        cult=('B', 'The Mosque of Ibn Tulun: a celebrated monument without broad diffusion.', '伊本·图伦清真寺：著名建筑，扩散有限。'))
regrade('P00578-05', 'enwiki', T,
        econ=('B', 'Tunis a hub of trade with Italy and Aragon: clearly prosperous for its region.', '突尼斯为与意大利、阿拉贡贸易之枢纽：在本区域明显繁荣。'),
        cult=('B', 'Zaytuna learning and Andalusi refugees: distinctive, with limited diffusion.', '宰图纳学术与安达卢斯移民：独特而扩散有限。'),
        gov=('B', 'Caliphal administration on the Almohad model; tribal shaykhs kept wide autonomy.', '仿穆瓦希德之哈里发行政；部落谢赫保有较大自主。'))
regrade('P00578-02', 'enwiki', T,
        econ=('B', 'Corsairing and trade revenue: clearly prosperous for its region.', '私掠与贸易收入：在本区域明显繁荣。'),
        gov=('B', 'Centralised under Abu Faris, resting on strong sultans rather than rule-bound succession.', '阿布·法里斯时集权，依赖强君而非有章可循之继承。'))
regrade('P00283-08', 'enwiki', T,
        cult=('B', 'The Cruciform Church, the Throne Hall and the Faras cathedral paintings: distinctive, with limited diffusion.',
              '十字形教堂、王座殿与法拉斯大教堂壁画：独特而扩散有限。'))
# West Africa (passed on by C8)
regrade('P00503-02', 'enwiki;met_benin_owo_ijebu', T,
        econ=('B', 'The largest emporium of the forest belt; beads and cloth on the road to the Sahel: regional prosperity.',
              '森林带最大商埠；珠子与布匹经商路通往萨赫勒：区域繁荣。'),
        tech=('B', 'Lost-wax brass casting, glass-bead making and potsherd pavements: inventions of regional importance.',
              '失蜡法铜铸、玻璃珠制造与陶片铺地：具区域意义之发明。'))
# South Asia
regrade('P00271-05', 'enwiki', T,
        cult=('B', 'Mārtaṇḍa temple and the zenith of Kashmiri sculpture: distinctive, with diffusion still limited.',
              '马尔坦德神庙与克什米尔雕塑之巅峰：独特，扩散尚有限。'))
# South Europe
regrade('P00041-06', 'enwiki', T,
        mil=('B', 'Won at Marathon and Salamis with Greek allies: defence, not yet dominance across the Aegean.',
             '与希腊盟邦胜于马拉松与萨拉米斯：属防御，尚未称霸爱琴海。'))
regrade('P02122-03', 'enwiki', T,
        mil=('B', 'The largest army and fleet of the Greek world, fighting Carthage to a draw in Sicily: regional hegemony.',
             '希腊世界最大之陆海军，与迦太基在西西里相持：区域霸权。'))
regrade('P02126-01', 'enwiki', T,
        cult=('B', "Archytas' mathematics and Apulian vase painting: distinctive, with limited diffusion.", '阿尔库塔斯之数学与阿普利亚陶画：独特而扩散有限。'))
regrade('P00089-05', 'enwiki', T,
        mil=('B', 'Conquered peninsular Italy in the Samnite Wars and against Pyrrhus: regional hegemony.', '萨莫奈战争与对皮洛士之战征服意大利半岛：区域霸权。'))
regrade('P02116-02', 'enwiki', T,
        mil=('B', 'The leading navy against pirates and Philip V, within the Aegean: regional.', '对抗海盗与腓力五世之首要海军，限于爱琴海：区域性。'),
        tech=('B', 'Naval engineering and the defence of 305–304: of regional importance.', '海军工程与305—304年之守城：具区域意义。'))
regrade('P02116-03', 'enwiki', T,
        tech=('B', 'Naval engineering of regional importance.', '具区域意义之海军工程。'))
regrade('P02122-09', 'enwiki', T,
        econ=('B', 'Grain exports and the lex Hieronica tithe: clearly prosperous for its region.', '谷物出口与希耶罗什一税法：在本区域明显繁荣。'))
regrade('P02115-03', 'enwiki', T,
        cult=('B', 'Polybius, a League statesman, wrote his Histories as a hostage in Rome; little other output.',
              '联盟政治家波利比乌斯于罗马为质时撰《历史》；其余成就有限。'))
regrade('P00129-03', 'enwiki', T,
        mil=('B', 'Burebista conquered from the Tisza to the Black Sea: regional hegemony.', '布雷比斯塔征服自蒂萨河至黑海：区域霸权。'))
regrade('P00129-04', 'enwiki', T,
        mil=('B', 'Beat Fuscus (86) and resisted Trajan through two wars: strong regional defence.', '击败富斯库斯（86年），两度抵御图拉真：区域防御有力。'),
        tech=('B', 'Fortress system built with Roman engineers: regional importance.', '借助罗马工匠修建要塞体系：具区域意义。'))
# Southeast Asia
regrade('P00344-04', 'enwiki', T,
        mil=('B', 'Anawrahta unified the Irrawaddy valley and took Thaton: regional hegemony.', '阿奴律陀统一伊洛瓦底江流域并取直通：区域霸权。'),
        cult=('B', K, K))
regrade('P00447-04', 'enwiki', T,
        mil=('B', 'Lý Thường Kiệt raided Song China (1075) and held its invasion; Champa ceded three provinces (1069): regional.',
             '李常杰袭宋（1075年）并抵御宋军入侵；占城割三州（1069年）：区域性。'),
        cult=('B', K, K),
        gov=('B', 'Civil examinations from 1075 beside an aristocratic court; the merit-recruited bureaucracy was still small.',
             '1075年始开科举，然朝廷仍以贵族为主，科举取士规模尚小。'))
regrade('P00572-02', 'enwiki', T,
        mil=('B', 'Defeated the Yuan invasions of 1285 and 1287–1288 at the Bạch Đằng: defence, not macro-regional dominance.',
             '1285年与1287—1288年于白藤江击败元军入侵：属防御，非称霸大区域。'),
        cult=('B', K, K))
regrade('P00708-06', 'enwiki', T,
        econ=('B', 'Hồng Đức land registers, dikes and settlement in the south: clearly prosperous for its region.',
              '洪德地簿、堤防与南方垦殖：在本区域明显繁荣。'),
        cult=('B', K, K))
# West Europe
regrade('P01428-01', 'enwiki', T,
        econ=('B', 'A large heregeld and North Sea trade: prosperous for its region, not among the world\'s leading economies.',
              '巨额军役税与北海贸易：在本区域繁荣，非世界领先。'))
regrade('P02083-03', 'enwiki', T,
        mil=('B', 'Conquered England (Hastings, 1066) and took Maine (1063): regional hegemony in north-west Europe.',
             '征服英格兰（黑斯廷斯，1066年）并取曼恩（1063年）：西北欧区域霸权。'))
regrade('P02092-01', 'enwiki', T,
        cult=('B', "Gaston Fébus's Livre de chasse, widely copied; Froissart at Orthez (1388): distinctive, limited diffusion.",
              '加斯东·菲布斯《狩猎之书》广为传抄；傅华萨访奥尔泰兹（1388年）：独特而扩散有限。'))
regrade('P02097-02', 'enwiki', T,
        mil=('B', 'Decisive ally of England, then arbiter of France at Arras (1435): a regional power.', '先为英格兰之关键盟友，后于阿拉斯（1435年）仲裁法国：区域强权。'))
regrade('P02097-07', 'enwiki', T,
        mil=('B', "Farnese's reconquest with the Army of Flanders, Spain's army in the Netherlands: credited to Spain (G3).",
             '法尔内塞以佛兰德斯军团收复南部；该军属西班牙，计入西班牙（G3）。'))
D1_CELLS = len(changed)

# ------------------------------------------------------------------ D2 a: Governance D where the bureaucracy still worked
T = 'rubric row (C9, S375 D2 a)'
regrade('P00147-06', 'enwiki', T,
        gov=('B', 'Liang Ji, then the eunuchs ran the court; the bureaucracy still taxed the empire until the Yellow Turbans (184).',
             '梁冀与宦官先后专权；黄巾起事（184年）前官僚体系仍在全国征税。'))
regrade('P00157-03', 'enwiki', T,
        gov=('B', "Sun Hao's purges and arbitrary rule over a working administration; the great clans kept wide autonomy.",
             '孙皓滥杀专断，然行政仍运转；大族保有较大自主。'))
regrade('P00141-10', 'enwiki', T,
        gov=('B', "Yeon Gaesomun's military dictatorship held the state together against Tang until his sons' feud (666).",
             '渊盖苏文之军事独裁维系国家抗唐，直至诸子内讧（666年）。'))
regrade('P00243-02', 'enwiki', T,
        gov=('B', 'Rule by favourites over a working bureaucracy; the general Hulü Guang executed (572).', '宠幸当权，然官僚体系仍运转；名将斛律光被杀（572年）。'))
regrade('P00603-04', 'enwiki;britannica_bayan_yuan', T,
        gov=('B', 'Chancellors El Temür and Bayan made and unmade emperors; Bayan suspended the examinations (1335).',
             '燕铁木儿与伯颜相继废立皇帝；伯颜停科举（1335年）。'))
D2_CELLS = len(changed) - D1_CELLS

# ------------------------------------------------------------------ D3 a: D grades resting only on an absent record (G5)
T = 'G5 limited evidence (C9, S375 D3 a)'
def le(scope, dim):
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    assert old[dim] == 'D', (scope, dim, old[dim])
    en, zh = old[f'{dim}_why_en'], old[f'{dim}_why_zh']
    if dim == 'gov':
        assert en == 'Rule of a single strongman.', (scope, en)
        return ('C', 'Limited evidence; rule of a single strongman through personal networks.', '证据有限；由一强人凭个人网络统治。')
    assert any(s in en for s in ('No cultural work', 'No recorded output', 'no fiscal work recorded', 'No fiscal work recorded')), (scope, en)
    return ('C', 'Limited evidence; ' + en[0].lower() + en[1:], '证据有限；' + zh)
CULT_LE = ['P00179-01', 'P01510-02', 'P01511-01', 'P01512-01', 'P01513-01', 'P01514-01', 'P01515-01', 'P01516-01', 'P01517-01',
           'P01518-01', 'P01518-02', 'P01519-01', 'P01520-01', 'P01521-01', 'P01524-01', 'P01525-01', 'P01526-01']
ECON_LE = ['P01511-01', 'P01512-01', 'P01515-01', 'P01516-01', 'P01517-01']
GOV_LE = ['P01514-01', 'P01515-01', 'P01516-01', 'P01517-01']
for sc in sorted(set(CULT_LE) | set(ECON_LE) | set(GOV_LE)):
    cells = {}
    if sc in CULT_LE: cells['cult'] = le(sc, 'cult')
    if sc in ECON_LE: cells['econ'] = le(sc, 'econ')
    if sc in GOV_LE: cells['gov'] = le(sc, 'gov')
    regrade(sc, 'enwiki', T, **cells)
D3_CELLS = len(changed) - D1_CELLS - D2_CELLS

d.save()
print(f'{len(changed)} grade changes in {len({c[0] for c in changed})} phases (D1 {D1_CELLS}, D2 {D2_CELLS}, D3 {D3_CELLS})')
assert (D1_CELLS, D2_CELLS, D3_CELLS) == (57, 5, 26), (D1_CELLS, D2_CELLS, D3_CELLS)

# ------------------------------------------------------------------ review lists (notes/review)
rp = os.path.join('..', 'notes', 'review')
W = [r for r in csv.DictReader(open(os.path.join(rp, 'S373-C7-worklist.csv'), encoding='utf-8')) if r['session'] == 'C9']
CAR = [r['phase_id'] for r in csv.DictReader(open(os.path.join(rp, 'S374-C8-carried.csv'), encoding='utf-8')) if r['to_session'] == 'C9']
listed = [r['phase_id'] for r in W] + CAR
touched = {c[0] for c in changed}
with open(os.path.join(rp, 'S375-C9-changes.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'dimension', 'old', 'new', 'why', 'on_c9_list'])
    for c in changed:
        wr.writerow(list(c) + ['yes' if c[0] in listed else 'no (same lines, D3)'])
READ = {'drift_high': 'kept: the grades match their rubric rows (G2: quality and reach, not size; a small polity can lead)',
        'drift_low': 'kept: a decline or collapse phase graded on its actual state (G4.3; the D rows include collapse)'}
with open(os.path.join(rp, 'S375-C9-kept.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'source_list', 'reading'])
    wl = {r['phase_id']: r for r in W}
    for p in listed:
        if p in touched:
            continue
        if p in wl:
            fl = wl[p]['flags'].split(';')[-1]
            wr.writerow([p, 'S373 worklist C9 (' + fl + ')', READ[fl]])
        else:
            wr.writerow([p, 'S374-C8-carried', 'kept: non-S cells match their rubric rows and, for anchors, the anchor line'])
print(f'review lists: {len(changed)} changed cells; {sum(1 for p in listed if p not in touched)} listed phases kept of {len(listed)}')
