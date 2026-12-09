"""S399 — Stage M1c close, part 1: rubric v4.1. The eight rubric anchors of ladder eras E01-E03 re-fixed against the
A test and the ladder.

Scope (roadmap Stage M1, M1c; S393 D9; S394 D11, S395 D11, S396, S397 D11, S398 D11). The era sessions of M1c left
the anchors untouched because their grades and lines are fixed in the rubric (section 5) and change only by a rubric
amendment. This script rewrites their eight rating rows under rubric 4.1:
  no. 1  P00124-02 Western Han, Emperor Wu            no. 14 P00002-01 Old Kingdom, Dynasties 3-4
  no. 7  P00105-02 Maurya, Ashoka                     no. 15 P00005-01 Eighth Dynasty at Memphis
  no. 9  P00085-02 Achaemenids, Darius I to II        no. 16 P00152-07 Christian Aksum to Kaleb
  no. 19 P00041-02 Athens, 479-404 BCE                no. 20 P00142-01 Roman Principate
The documents of the amendment (docs/rating-rubric.md v4.1, docs/rating-ladder.md v4.1, docs/prompts/rating-v1.md,
RUBRIC_VERSION in scripts/build.py and the default in scripts/edit_ops.py) are installed with it; the ladder
amendments of E01-E03 are documents only (the data already carry those grades from S394-S398).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-03-S399-M1c-close-1.md):
  D2  Anchor 1, Western Han under Emperor Wu: Technology B->A as the ladder (blast-furnace ironworks under the state
      monopoly; the stored line measured Han against later China); the Economy and Military A lines name their
      comparison | b: Technology kept at B and the ladder amended back.
  D3  Anchor 16, Christian Aksum to Kaleb: Economy and Culture A->B as the ladder; Social welfare B->C (no livelihood
      fact of the phase is recorded: the reading of S398 D7 for Aksum 270-340); the Technology line re-worded (coinage
      is Economy, G3.1) | b: Social welfare kept at B as the ladder has it.
  D4  Anchors 7, 9, 14, 15, 19 and 20: grades kept; every A line names its comparison (G7), regional yardsticks go
      (G1), and a line that stood on another dimension's fact is rewritten (G3.1: Athens Technology) | b: lines left.
  D6  Rows record rubric 4.1; the 1,095 rows of M1c stay on 4.0 (documents only).
Governance: the eight lines are already in the five-test form (S379) and are not changed; each row's note repeats
the tests. Every row's note names the session, each changed or re-worded cell with its decision and reason, and the
source keys (Xuhui's standing instruction, S379).
Run from the repo root:  python changes/S399_M1c_close_v41.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S399'
PART = 'M1c close'
RUBRIC = '4.1'
TODAY = '2026-12-03'
d = Data('.', session=SES)
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
DN = {'econ': ('Econ', '经济'), 'mil': ('Mil', '军事'), 'cult': ('Cult', '文化'), 'tech': ('Tech', '科技'),
      'gov': ('Gov', '治理'), 'soc': ('Soc', '民生')}
ZT = {'O': '秩', 'A': '行', 'L': '法', 'S': '更', 'I': '整'}

# ---------------------------------------------------------------- reasons
RS = {
 'cmp': ('the A line now names the comparison of the A test (G7).', 'A之理由写明A的检验所比较之对象（G7）。'),
 'reg': ('a regional yardstick re-worded to the world frame (G1).', '区域性标尺改为世界参照（G1）。'),
 'han_t': ('the ladder (E03): blast-furnace ironworks under the state monopoly stood at the world frontier and gave a '
           'lasting economic and military edge; the stored B measured Han against later China (G1).',
           '依阶梯（E03）：官营高炉冶铁居世界前沿，并带来持久之经济与军事优势；原评B系以后世中国为参照（G1）。'),
 'aks_e': ('the ladder (E03): gold coinage and the Red Sea trade put it clearly above ordinary; a small kingdom living '
           'on one route is not beside Rome, Iran and the Guptas (A test 2).',
           '依阶梯（E03）：金币与红海贸易使其明显高于一般；小国而恃一路，不能与罗马、伊朗、笈多并列（A的检验第2项）。'),
 'aks_c': ('the ladder (E03): the conversion and the Ge\'ez script lasted in Ethiopia but were little taken up '
           'abroad; first in its region, not among the leaders of the age (A test 2).',
           '依阶梯（E03）：皈依与吉兹文字于埃塞俄比亚流传久远而外传甚少；居本区域之首，非当世领先者（A的检验第2项）。'),
 'aks_t': ('coinage is Economy and palaces are Culture (G3.1); the line now names the farming and stone working.',
           '铸币属经济、宫殿属文化（G3.1）；理由改写为农业与石作。'),
 'aks_s': ('"a prosperous urban core" is no livelihood fact of most of the phase; the reading of S398 D7 for Aksum '
           '270-340 (B needs such a fact), so the default (G5).',
           '“城区繁荣”并非本阶段大部分年份之生计事实；同S398 D7对阿克苏姆270-340年之读法（B须有此类事实），故取默认（G5）。'),
 'g31': ('the stored line stood on a warship and on buildings, which are Military and Culture (G3.1); the line now '
         'names mining, metallurgy and astronomy.',
         '原理由所据为战船与建筑，分属军事与文化（G3.1）；改写为采矿、冶金与天文。'),
 'mon': ('one monument is B at most (A test 3): the line now names the century of building and the techniques behind '
         'it.', '单一建筑至多B（A的检验第3项）：理由改写为百年营建及其所恃之技术。'),
 'liv': ('the line now names a livelihood fact (G9) in place of "prosperity"; the fact is from general knowledge and '
         'was not read in a source in S399.', '理由改写为生计事实（G9）以代“繁荣”；此事实出于通识，S399未据来源核对。'),
}
SOURCES = [
 ('wagner_han_iron', 'Donald B. Wagner, "Technology as seen through the case of ferrous metallurgy in Han China" '
  '(author\'s text of an Enciclopedia Italiana article; read through search extracts, S399)',
  'https://donwagner.dk/EncIt/EncIt.html',
  'In 117 BCE Emperor Wu approved a state monopoly of iron production and trade; under the monopoly, archaeological '
  'evidence indicates that iron was produced in large-scale blast-furnace works; a Roman state monopoly of iron would '
  'have been absurd, and the difference lay in the technology of iron production. Independent source for S399 D2 '
  '(anchor 1, Western Han under Emperor Wu: Technology A).'),
 ('whe_aksum', 'World History Encyclopedia, "Kingdom of Axum" (M. Cartwright, 2019); with Smarthistory, "Aksumite '
  'coins" (read through search extracts, S399)',
  'https://www.worldhistory.org/Kingdom_of_Axum/',
  'Aksum prospered on farming, herding and control of the trade in gold and ivory; the first state south of the Sahara '
  'to mint coins, found as far as India and Sri Lanka; Christianity adopted about 350 and the cross put on the coins; '
  'the Ge\'ez script is still used in Ethiopia; the territory was about 300 by 160 kilometres, its strength the control '
  'of trade. Independent source for S399 D3 (anchor 16, Christian Aksum to Kaleb: Economy and Culture B).'),
]

# anchor: (number, era, phase, tests, {dim: (grade, line_en, line_zh, D-number, reason key)}, extra source keys)
A = [
 (1, 'E03', 'P00124-02', '+ + + 0 +', {
  'econ': ('A', 'Salt and iron monopolies, the wuzhu coin (118 BCE) and trade opened to Central Asia: beside the Roman Mediterranean, the largest economy of its age.',
           '盐铁官营、五铢钱（前118年）与通西域之贸易：与罗马治下之地中海并为当世最大经济体。', 'D2', 'cmp'),
  'mil': ('A', 'Drove the Xiongnu beyond the Gobi (119 BCE), took Nanyue and Gojoseon and reached Ferghana: with Rome\'s, the strongest army of its age.',
          '逐匈奴于漠北（前119年），平南越、朝鲜，远征大宛：与罗马并为当世最强之军。', 'D2', 'cmp'),
  'tech': ('A', 'Blast-furnace ironworks under the state monopoly (117 BCE) cast tools and weapons in mass; the Roman world still forged bloomery iron.',
           '盐铁官营（前117年）下之高炉铁官大量铸造农具兵器；同时罗马世界仍用块炼铁锻打。', 'D2', 'han_t'),
  }, ('wagner_han_iron',)),
 (7, 'E02', 'P00105-02', '+ + + 0 +', {
  'econ': ('A', 'State workshops, trunk roads and punch-marked coin across the subcontinent: with the Ptolemies and Qin, among the largest economies of its age.',
           '官营作坊、干道与打印币遍及次大陆：与托勒密、秦并列当世最大经济体。', 'D4', 'cmp'),
  'mil': ('A', 'Kalinga conquered (c. 261 BCE) and nearly all the subcontinent held by one army, a match for any Hellenistic kingdom\'s.',
          '征服羯陵伽（约前261年），以一军据有几乎整个次大陆，足与希腊化诸国之军相匹。', 'D4', 'cmp'),
  'cult': ('A', 'Edicts in Prakrit, Greek and Aramaic and missions that carried Buddhism to Sri Lanka: beside Alexandria, the widest cultural reach of its age.',
           '敕令以俗语、希腊文、阿拉米文颁行，使团传佛教至斯里兰卡：与亚历山大城并为当世文化辐射最广者。', 'D4', 'cmp'),
  'tech': ('B', 'Mirror-polished monolithic pillars moved hundreds of kilometres and the first rock-cut halls at Barabar: stone working clearly beyond the ordinary of its age.',
           '镜面抛光之独石柱远运数百公里，并开凿巴拉巴尔最早之石窟：石作明显高于当世一般。', 'D4', 'reg'),
  }, ()),
 (9, 'E02', 'P00085-02', '+ + + 0 +', {
  'econ': ('A', 'The daric, the Royal Road and a canal to the Red Sea joined Egypt, Mesopotamia and the Indus: the largest economy of its age.',
           '大流克金币、御道与通红海运河连接埃及、两河与印度河：当世最大之经济体。', 'D4', 'cmp'),
  'mil': ('A', 'Held lands from Thrace to the Indus and sent fleets and armies into Greece: the largest forces of its age, though beaten there.',
          '疆域自色雷斯至印度河，水陆并进远征希腊：兵力为当世之最，虽败于希腊。', 'D4', 'cmp'),
  'cult': ('A', 'Imperial Aramaic from Egypt to Bactria and the court art of Persepolis: with the Greek cities, the widest cultural reach of its age.',
           '帝国阿拉米语通行于埃及至巴克特里亚，波斯波利斯宫廷艺术：与希腊诸城并为当世辐射最广者。', 'D4', 'cmp'),
  'tech': ('B', 'Qanat irrigation carried across the plateau and into Egypt\'s oases, and long-distance road building: improvements of more than local importance.',
           '坎儿井灌溉推行于高原并及埃及绿洲，兼有长途道路工程：其改进之意义超出本地。', 'D4', 'reg'),
  'soc': ('B', 'Persepolis tablets record state rations for workers, with extra for mothers; limited evidence for the countryside.',
          '波斯波利斯泥板载官府向工匠发放口粮，产妇另有加给；乡村证据有限。', 'D4', 'liv'),
  }, ()),
 (14, 'E01', 'P00002-01', '+ + 0 + +', {
  'econ': ('A', 'The Nile surplus, gathered by the state, fed tens of thousands of builders: no economy of its age matched it, Sumer\'s cities included.',
           '国家征集尼罗河剩余，供养数万工匠：当世经济无出其右，苏美尔诸城亦不及。', 'D4', 'cmp'),
  'cult': ('A', 'Hieroglyphic writing, the canon of Egyptian art and divine kingship set forms that lasted three millennia: with Sumer, the leading culture of its age.',
           '象形文字、埃及艺术范式与神王观念所立之制延续三千年：与苏美尔并为当世文化之首。', 'D4', 'cmp'),
  'tech': ('A', 'From Djoser\'s step pyramid to Giza, a century of stone building unmatched anywhere for millennia; copper tools, quarrying and Nile transport.',
           '自左塞尔阶梯金字塔至吉萨，百年石构工程数千年间举世无匹；铜器、采石与尼罗河运输。', 'D4', 'mon'),
  'soc': ('B', 'Rations of bread, beer and meat and treated injuries in the Giza workers\' town; little evidence beyond the royal works.',
          '吉萨工匠镇有面包、啤酒与肉食配给，伤者得治；王室工程之外证据较少。', 'D4', 'liv'),
  }, ()),
 (15, 'E01', 'P00005-01', '- - 0 - -', {
  'tech': ('C', 'Copper tools and mud-brick building: the ordinary toolkit of its age.', '铜器与泥砖建筑，为当世通行技术。', 'D4', 'reg'),
  }, ()),
 (16, 'E03', 'P00152-07', '+ + 0 0 0', {
  'econ': ('B', 'Gold, silver and bronze coins, found as far as India, and the Red Sea trade through Adulis: a rich kingdom living on one route.',
           '金、银、铜三种铸币远见于印度，经阿杜利斯营红海贸易：富国而所恃仅一路。', 'D3', 'aks_e'),
  'cult': ('B', 'Christian from about 350, with the vocalised Geʿez script and the cross on coins: lasting in Ethiopia, little taken up abroad.',
           '约350年皈依基督教，有带元音之吉兹文字与钱币十字：传于埃塞俄比亚久远，外传甚少。', 'D3', 'aks_c'),
  'tech': ('B', 'Terraced and dammed highland farming and dressed-stone building, with monolithic stelae raised into Ezana\'s reign: above the ordinary toolkit of its age.',
           '高原梯田与筑坝农业、琢石建筑，独石碑之立延至埃扎纳时：高于当世通行技术。', 'D3', 'aks_t'),
  'soc': ('C', 'Limited evidence; a prosperous town at Aksum, nothing recorded of most people\'s livelihoods.',
          '证据有限；阿克苏姆城区繁荣，多数民众生计未见记载。', 'D3', 'aks_s'),
  }, ('whe_aksum',)),
 (19, 'E02', 'P00041-02', '+ + + - +', {
  'econ': ('A', 'Laurion silver made the owl the Aegean\'s trade coin and Piraeus its busiest port: with Carthage, the leading trade economy of its age (G2).',
           '劳里昂银矿使猫头鹰币成为爱琴海通货，比雷埃夫斯为其最繁忙港口：与迦太基并为当世贸易经济之首（G2）。', 'D4', 'cmp'),
  'tech': ('B', 'Laurion\'s deep silver mines with ore washeries and cupellation, and Meton\'s nineteen-year cycle (432 BCE): work of more than local importance.',
           '劳里昂深井银矿之洗矿与灰吹法，默冬十九年周期（前432年）：其意义超出本地。', 'D4', 'g31'),
  }, ()),
 (20, 'E03', 'P00142-01', '+ + + 0 +', {
  'tech': ('A', 'Concrete, aqueducts, roads and the Pantheon dome: Roman engineering stood at the world frontier, as Han ironworking did.',
           '混凝土、引水渠、道路与万神殿穹顶：罗马工程居世界前沿，与汉之冶铁并立。', 'D4', 'cmp'),
  }, ()),
]

def rule(tests):
    t = tests.split(); tot = sum({'+': 1, '0': 0, '-': -1}[c] for c in t); weak = t.count('-')
    if tot >= 4 and weak == 0: return 'A', tot
    if tot >= 2 and t[0] != '-': return 'B', tot
    if t[0] == '-' and tot <= -2: return 'D', tot
    return 'C', tot

for sid, cit, url, note in SOURCES:
    d.add_source(sid, cit, url, TODAY, note)

ratings = {r['scope_id']: dict(r) for r in d.t['ratings']}
log = []
assert len(A) == 8
for num, era, sid, tests, cells, srcs in A:
    old = ratings[sid]
    assert old['rubric_version'] == '3.1' and f'Rubric anchor no. {num} ' in old['note_en'], (sid, old['rubric_version'])
    f = {k: old[k] for k in old if k.endswith('_why_en') or k.endswith('_why_zh') or k in DIMS}
    grade, tot = rule(tests)
    assert grade == old['gov'], (sid, grade, old['gov'])
    en = [f'{SES} {PART} (rubric {RUBRIC}): anchor no. {num} re-fixed against the A test and the ladder (era {era}); '
          f'grades and lines as in docs/rating-rubric.md section 5, v4.1.']
    zh = [f'{SES} M1c收尾（评分标准{RUBRIC}）：锚定政权第{num}号依A的检验与阶梯（{era}时代）重定；等级与理由见docs/rating-rubric.md第5节（v4.1）。']
    for dim, (g, l_en, l_zh, dn, rkey) in cells.items():
        r_en, r_zh = RS[rkey]
        a = old[dim]
        assert old[f'{dim}_why_en'] != l_en, (sid, dim, 'line unchanged')
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, l_en, l_zh
        g_en, g_zh = DN[dim]
        if a != g:
            en.append(f'Changed {g_en} {a}->{g} ({dn} a): {r_en}')
            zh.append(f'改{g_zh}{a}->{g}（{dn} a）：{r_zh}')
        else:
            en.append(f'{g_en} {g} kept, line re-worded ({dn} a): {r_en}')
            zh.append(f'{g_zh}{g}维持，理由改写（{dn} a）：{r_zh}')
        log.append((sid, dim, a, g, dn))
    t = tests.split()
    en.append('Governance tests ' + ' '.join(f'{k}{v}' for k, v in zip('OALSI', t)) +
              f' (+ strong, 0 ordinary, - weak; total {tot:+d}) -> {grade} by G8.3: Gov {grade} and its line kept (S379).')
    zh.append('治理五项 ' + ' '.join(f'{ZT[k]}{v}' for k, v in zip('OALSI', t)) +
              f'（+强、0一般、-弱；合计{tot:+d}），按G8.3为{grade}：治理{grade}及其理由维持（S379）。')
    kept = [DN[x][0] for x in DIMS if x not in cells and x != 'gov']
    if kept:
        en.append('Kept with their lines: ' + ', '.join(kept) + '.')
        zh.append('等级与理由均维持：' + '、'.join(DN[x][1] for x in DIMS if x not in cells and x != 'gov') + '。')
    src = 'enwiki' + ''.join(';' + s for s in srcs)
    en.append(f'Source: {src}.'); zh.append(f'来源：{src}。')
    for dim in DIMS:
        assert len(f[f'{dim}_why_en'].split()) <= 25, (sid, dim, len(f[f'{dim}_why_en'].split()), f[f'{dim}_why_en'])
        assert len(f[f'{dim}_why_zh']) <= 50, (sid, dim, len(f[f'{dim}_why_zh']), f[f'{dim}_why_zh'])
    f['note_en'] = old['note_en'] + ' ' + ' '.join(en)
    f['note_zh'] = old['note_zh'] + ''.join(zh)
    d.set_rating(sid, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (sid, q, old[q], new[q])

ch = [x for x in log if x[2] != x[3]]
print(f'{SES}: {len(A)} anchor rows rewritten; {len(log)} cells re-read or re-worded; {len(ch)} grade changes')
for sid, dim, a, b, dn in ch:
    print(f'  {sid} {dim}: {a} -> {b}  ({dn})')
d.save()
