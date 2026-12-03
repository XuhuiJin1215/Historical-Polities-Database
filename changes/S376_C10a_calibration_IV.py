"""WITHDRAWN — NOT APPLIED, DO NOT RUN (Xuhui, S376 P4 a: C10a held for the governance revision R1–R5; rubric v2.4 withdrawn).
Kept only as the record of the proposal in notes/sessions/2026-12-02-S376-C10a.md.

S376 — Stage 3 close session C10a, calibration IV (first part): the D-heavy phases of 1800–1945.

Scope (roadmap "Stage 3 close", C10; S368 D8 a): the phases with two or more D in Economy, Governance and Social welfare whose
midpoint falls in 1800–1914 (210) or 1914–1945 (67) (`notes/review/S373-C7-worklist.csv`, session C10), plus the two 1914–1945
phases passed on by C8 for their D cells (`notes/review/S374-C8-carried.csv`: German Reich 1939–1945, French State 1940–1942):
279 phases, 623 D cells. The 413 phases from 1945 (with Iran 2026) are C10b.
Principle (Xuhui, S373): the same standard everywhere; a grade the evidence supports is kept, whatever the region.

Reading (rubric G1, era worldwide). From 1800 the ordinary state of the era (C) already has a standing bureaucracy and regular
taxation, a mainly agrarian, pastoral or single-export economy, and a largely illiterate population without public relief.
D is "clearly below the ordinary standard of its era worldwide, or collapse": civil war, rival governments, a court in flight,
a dissolving state; war devastation, bankruptcy or default, hyperinflation, a lost economic base; famine, epidemics, massacres,
mass deaths, slave raiding, or slavery or serfdom binding a large part of the people; or indicators at the bottom of the era (about the bottom fifth, G1 check).

Calls (W11: this script carries the a outcomes; see notes/sessions/2026-12-02-S376-C10a.md):
  D1  Governance D where a working state was ruled by a dictator, an absolute court, a single party or an estates constitution,
      with no civil war or collapse in the phase: 'a' 47 cells to C (40 on the list; 7 off the list with the same lines:
      Carrera, Carrillo, Guardia, Zelaya 1898–1909, the Estado Novo, Castro and Gómez, Pangalos) | 'b' only the 40 listed.
  D2  Social welfare D resting on political repression, persecution of opponents, harsh punishments or landlessness, without
      famine, mass deaths, massacre or mass bondage: 'a' 17 cells to C (13 listed; 4 off the list:
      El Salvador 1871–1896 and 1898–1913, Ecuador under García Moreno, Panama 1904–1931) | 'b' only the 13 listed.
  D3  Economy D resting on an ordinary agrarian, pastoral, frontier or raiding economy of 1800–1914, a small copra trade,
      a worldwide depression or a wartime slump without collapse: 'a' 62 cells to C (41 listed; 21 off the list with the
      same lines) | 'b' only the 41 listed.
  D4  The other 529 D cells of the list are kept (war, collapse, famine, mass death, slaving or bondage, or indicators at the
      bottom of the era, as in Tibet, the Bogd Khanate after 1915, Albania and Haiti), each phase in the review list.
  D5  Rubric v2.4: the reading above written into G6 so that C10b and later batches apply it the same way; rows re-graded
      here record rubric 2.4 (saved with the proposal: docs/rating-rubric.md, docs/prompts/rating-v1.md, scripts/build.py,
      scripts/edit_ops.py) | 'b' rubric 2.3 kept, the reading stays in the report.
Run from the repo root:  python changes/S376_C10a_calibration_IV.py   then  python scripts/validate.py
"""
import os, sys, csv
sys.exit("S376 was withdrawn (P4 a): this script must not be run.")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SES = 'S376'
RUBRIC = '2.4'
TODAY = '2026-12-02'
d = Data('.', session=SES)

rub = open(os.path.join('docs', 'rating-rubric.md'), encoding='utf-8').read()
assert '**Version:** rubric **v2.4**' in rub, 'docs/rating-rubric.md must be v2.4 (saved with the proposal)'

# ------------------------------------------------------------------ sources (accessed 2026-12-02)
SRC = [
    ('owid_literacy_longrun', 'Our World in Data, "Literacy rate" (cross-country literacy rates, 1475–2024): global estimates for '
     '1820–1970 from the OECD report "How Was Life? Global Well-being since 1820" (2014); UNESCO, "World Illiteracy at Mid-Century" '
     '(1957) for 1950', 'https://ourworldindata.org/grapher/cross-country-literacy-rates',
     'Most of the world\'s adults could not read until the mid-20th century: the ordinary standard of 1800–1945 against which '
     'Social welfare C and D are read (S376, rubric v2.4 G6).'),
]
for sid, cit, url, note in SRC:
    d.add_source(sid, cit, url, TODAY, note)

DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
changed = []
K = None   # keep the stored line


def regrade(scope, src, why, **cells):
    """cells: dim=(grade, why_en, why_zh); why_en None keeps the stored line."""
    old = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    f = {k: old[k] for k in DIMS}
    for k in DIMS:
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = old[f'{k}_why_en'], old[f'{k}_why_zh']
    f['note_en'], f['note_zh'] = old['note_en'], old['note_zh']
    for k, (g, en, zh) in cells.items():
        assert k in DIMS, k
        assert old[k] == 'D' and g == 'C', (scope, k, old[k], g)
        if en is None:
            en, zh = old[f'{k}_why_en'], old[f'{k}_why_zh']
        assert len(en.split()) <= 25 and len(zh) <= 50, (scope, k, len(en.split()), len(zh), en)
        changed.append((scope, k, old[k], g, why[k]))
        f[k] = g
        f[f'{k}_why_en'], f[f'{k}_why_zh'] = en, zh
    d.set_rating(scope, source=src, rubric_version=RUBRIC, prompt_version=old['prompt_version'] or 'rating-v1',
                 method=old['method'] if old['method'] != 'legacy' else 'ai_assisted', rated_on=TODAY, **f)
    new = next(r for r in d.t['ratings'] if r['scope_id'] == scope)
    for q in ('dur', 'area', 'pop'):
        assert new[q] == old[q], (scope, q, old[q], new[q])


# ------------------------------------------------------------------ the three readings, cell by cell
WHY = {'gov': 'D1: a working state under a dictator, absolute court, single party or estates (G6 v2.4)',
       'soc': 'D2: repression, punishment or landlessness without famine, mass death or bondage (G6 v2.4)',
       'econ': 'D3: an ordinary economy of its era, or a worldwide slump without collapse (G6 v2.4)'}

GOV = {  # D1 a — listed
    'P00990-10': ('C', 'Personal rule over a working state: jefes políticos, coffee taxes and the Liberal codes of 1877.',
                  '个人统治而国家运转：政治首长、咖啡税与1877年自由派法典。'),
    'P00990-12': ('C', 'Twenty-two years of personal rule through jefes políticos and the army; administration and taxes kept working.',
                  '二十二年个人统治，凭政治首长与军队；行政与税收照常运转。'),
    'P00990-14': ('C', 'Centralised personal rule: intendants replaced elected mayors (1935); balanced budgets and road building.',
                  '集权个人统治：以督办取代民选市长（1935年）；预算平衡，修筑道路。'),
    'P00991-10': ('C', 'Sixteen years of personal rule that ended the civil wars; a thin but working administration.',
                  '十六年个人统治终结内战；行政单薄而运转。'),
    'P00995-09': ('C', 'A family succession with managed elections; the ministries and the coffee taxes kept working.',
                  '家族相继执政，选举受操控；各部与咖啡税照常运转。'),
    'P00995-11': ('C', 'Personal rule over a working administration; the Central Reserve Bank founded (1934).',
                  '个人统治而行政运转；设立中央储备银行（1934年）。'),
    'P00999-04': ('C', 'Managed re-elections over a working federal administration: railways, customs and budget surpluses.',
                  '连任受操控，然联邦行政运转：铁路、海关与财政盈余。'),
    'P01002-11': ('C', 'A coup regime over a working civil administration; overthrown after two years.',
                  '政变政权，文官行政照常；两年后被推翻。'),
    'P00927-16': ('C', 'Personal rule confirmed by plebiscites, over the administration left by the US occupation.',
                  '以公民投票确认之个人统治，沿用美国占领时期留下之行政体系。'),
    'P00977-02': ('C', 'Seventeen years of personal rule from Buenos Aires; the provinces kept their governors; the Mazorca enforced it.',
                  '自布宜诺斯艾利斯个人统治十七年；各省保留省长；以马索卡强制。'),
    'P00992-15': ('C', 'Rule by decree with APRA banned; the ministries and taxes kept working after the rising of 1932.',
                  '以法令统治并取缔阿普拉党；1932年起事后各部与税收仍运转。'),
    'P00959-13': ('C', 'Rule by decree that built state agencies: the Carabineros and the Comptroller General (both 1927).',
                  '以法令统治而建国家机构：宪兵队与审计总署（均1927年）。'),
    'P01022-10': ('C', 'A military provisional government ruling by decree over a working administration.',
                  '军人临时政府以法令统治，行政照常运转。'),
    'P01046-06': ('C', 'A military provisional government by decree: church and state separated, the 1891 constitution drafted.',
                  '军人临时政府以法令施政：政教分离，起草1891年宪法。'),
    'P00528-21': ('C', "Rotating parties and João Franco's rule by decree (1907–1908) over a working administration.",
                  '两党轮替与若昂·佛朗哥以敕令施政（1907—1908年），行政照常。'),
    'P00579-16': ('C', 'The absolute monarchy restored with its councils and intendants; liberals persecuted.',
                  '复辟专制君主制，沿用各院与监督官；迫害自由派。'),
    'P00579-18': ('C', "Absolute monarchy with a working administration: López Ballesteros's budget (1828) and the Commercial Code (1829).",
                  '专制君主制而行政运转：洛佩斯·巴列斯特罗斯之预算（1828年）与商法典（1829年）。'),
    'P00956-02': ('C', 'A centralised absolute monarchy after 1849, with political trials.', '1849年后之集权专制君主制，兼有政治审判。'),
    'P00317-19': ('C', 'Clerical administration with legations and courts; Austrian troops against the risings of 1831.',
                  '教士行政，设使节区与法院；以奥军镇压1831年起事。'),
    'P00615-09': ('C', 'One-party rule under Italian fascist tutelage; the captains regent and the council kept working.',
                  '意大利法西斯监护下之一党统治；执政官与议会照常运转。'),
    'P01027-09': ('C', 'A royal dictatorship (1938) with a single party over a working administration.',
                  '1938年起王室独裁，设单一政党，行政照常运转。'),
    'P01027-10': ('C', "A military dictatorship that crushed the Legion's rising (1941) and kept the administration working.",
                  '军事独裁，镇压铁卫团叛乱（1941年），行政照常运转。'),
    'P01040-09': ('C', 'A royal dictatorship without parties over a working administration.', '无政党之王室独裁，行政照常运转。'),
    'P01040-07': ('C', 'The constitution suspended; Russian generals headed ministries that kept working.',
                  '宪法中止；俄国将军主持各部，行政照常运转。'),
    'P01079-04': ('C', 'A royal dictatorship that redrew the country into banovinas and unified the law codes.',
                  '国王独裁，将全国重划为巴诺维纳并统一法典。'),
    'P01073-04': ('C', 'One-party dictatorship over a working civil service: Gleichschaltung, the Gestapo, camps, rule outside the law.',
                  '一党专政而文官体系运转：一体化、盖世太保、集中营，法外统治。'),
    'P01082-03': ('C', 'Dictatorship without parliament; the February fighting and the July putsch (1934) put down within days.',
                  '无议会之专政；1934年二月内战与七月政变均数日内平息。'),
    'P01083-02': ('C', "Horthy's regency with a working parliament and administration; three anti-Jewish laws (1938–1941).",
                  '霍尔蒂摄政，议会与行政照常；三部反犹法（1938—1941年）。'),
    'P02099-01': ('C', "Pétain's dictatorship ran the French administration in both zones, collaborating with the occupier.",
                  '贝当独裁政权掌管两区法国行政，与占领者合作。'),
    'P01086-04': ('C', 'Parliamentary monarchy with a working administration; a corrupt court and unstable cabinets.',
                  '议会君主制，行政运转；宫廷腐败，内阁不稳。'),
    'P00681-09': ('C', 'The bureaucracy kept working while consort clans sold offices and ruled through child kings.',
                  '官僚体系仍运转，然外戚卖官鬻爵、挟幼主执政。'),
    'P00952-04': ('C', "The estates' constitution of 1755: the grand duke ruling with the knights and towns.",
                  '1755年等级宪制：大公与骑士、城市共治。'),
    'P00952-03': ('C', "The estates' constitution restored (1850); a working ducal administration without a parliament.",
                  '1850年恢复等级宪制；大公行政运转，无议会。'),
    'P01093-01': ('C', 'An authoritarian presidency resting on clan chiefs and the gendarmerie.', '威权总统制，倚靠氏族首领与宪兵。'),
    'P01063-02': ('C', 'The Kashag and the regents ran the government; the Reting affair (1947) was put down.',
                  '噶厦与摄政主持政府；热振事件（1947年）被平定。'),
    'P01092-05': ('C', "Choibalsan's dictatorship ran a party-state; the Great Repression executed some 20,000–30,000.",
                  '乔巴山独裁，党国体制运转；大清洗处决约两三万人。'),
    'P02392-01': ('C', 'A landdrost and council over a few hundred families.', '一位地方长官与议会治理数百户。'),
    'P01010-06': ('C', 'Four regional commandants under the United League; a weak centre.', '联合同盟下四位地区总司令；中央薄弱。'),
    'P00987-01': ('C', 'An elected Volksraad at Pietermaritzburg; the chair changed each session.', '彼得马里茨堡之民选议会；主席每届更换。'),
    'P01800-01': ('C', 'The four Sardar brothers shared the state as a family council, at times disputing it.',
                  '四位萨达尔兄弟以家族会议共治，时有争执。'),
}
GOV_OFF = {  # D1 a — off the list, same lines
    'P00990-07': ('C', "Carrera's life presidency with the Church and a conservative administration; a stable state.",
                  '卡雷拉终身总统，倚教会与保守派行政；国家稳定。'),
    'P01002-08': ('C', "Guardia's personal rule: the 1871 constitution, the railway contract and a working administration.",
                  '瓜迪亚个人统治：1871年宪法、铁路合同，行政运转。'),
    'P01002-04': ('C', "Carrillo's personal rule organised the administration under the Ley de Bases (1841).",
                  '卡里略个人统治整顿行政，颁布《基本法》（1841年）。'),
    'P00986-10': ('C', "Zelaya's personal rule over a working state: railways, public schools and a professional army.",
                  '塞拉亚个人统治而国家运转：铁路、公立学校与职业军队。'),
    'P01046-09': ('C', "Vargas's dictatorship built the federal administration: the DASP civil-service department (1938) and labour courts.",
                  '瓦加斯独裁建立联邦行政：公职管理部（1938年）与劳工法院。'),
    'P01342-07': ('C', "Gómez's dictatorship centralised the state: a national army and treasury paid from oil revenue.",
                  '戈麦斯独裁集权国家：以石油收入供养国军与国库。'),
    'P01090-03': ('C', 'A military dictatorship over a working administration, overthrown within a year.',
                  '军事独裁，行政照常运转，不足一年被推翻。'),
}
SOC = {  # D2 a — listed
    'P00952-04': ('C', 'Serfdom abolished (1820), leaving most villagers landless labourers on the estates.',
                  '1820年废除农奴制，多数村民成为庄园之无地雇工。'),
    'P00952-03': ('C', K, K),
    'P00995-09': ('C', 'Coffee estates left most peasants landless; few schools in the countryside.', '咖啡庄园使多数农民失地；乡村学校稀少。'),
    'P00991-02': ('C', 'Banana company towns with hospitals on the coast; rural poverty elsewhere.', '沿海香蕉公司城镇设医院；他处农村贫困。'),
    'P00991-10': ('C', 'Rural poverty and scarce schooling; opponents jailed or exiled.', '农村贫困，教育稀缺；反对者遭监禁或流放。'),
    'P01002-11': ('C', 'Free compulsory primary schooling since 1869; opponents repressed.', '自1869年起实行免费义务初等教育；反对者受镇压。'),
    'P00317-19': ('C', 'Church hospitals and poor relief, but ghettos for the Jews and rural banditry.', '有教会医院与济贫，然有犹太隔都与乡间盗匪。'),
    'P00317-20': ('C', 'Church charity and schools; political repression after 1849.', '教会慈善与学校；1849年后之政治镇压。'),
    'P00956-02': ('C', 'Rural poverty and scarce schooling; political prisoners after 1849.', '农村贫困，教育稀缺；1849年后多政治犯。'),
    'P00579-16': ('C', 'Post-war hardship and scarce schooling; liberals persecuted.', '战后困苦，教育稀缺；自由派受迫害。'),
    'P00615-09': ('C', 'Ordinary rural welfare; violence against opponents and the racial law of 1942.',
                  '乡村民生属一般水平；对反对者施暴，1942年种族法。'),
    'P01800-01': ('C', 'Harsh punishments; otherwise ordinary welfare for the region and time.', '刑罚严酷；民生则属本区域同期一般水平。'),
    'P01800-02': ('C', 'Flaying and live burial as punishments; otherwise ordinary welfare for the time.', '以剥皮、活埋为刑；民生则属同期一般水平。'),
}
SOC_OFF = {  # D2 a — off the list
    'P00995-08': ('C', 'Coffee estates left most peasants landless; few schools in the countryside.', '咖啡庄园使多数农民失地；乡村学校稀少。'),
    'P00995-07': ('C', 'Communal lands abolished (1881–1882), leaving many peasants landless.', '废除公社土地（1881—1882年），众多农民失地。'),
    'P00975-08': ('C', 'Church schools multiplied under García Moreno; non-Catholics excluded.', '加西亚·莫雷诺治下教会学校大增；排斥非天主教徒。'),
    'P01052-01': ('C', 'Canal-era sanitation and city schools; West Indian workers excluded.', '运河时期之卫生与城市学校；西印度工人受排斥。'),
}
DEP = ('Exports hit by the world Depression, as in most export economies; no collapse.', '与多数出口经济同受世界大萧条冲击；未至崩溃。')
ECON = {  # D3 a — listed
    'P00986-07': ('C', 'Cattle ranching with local trade: an ordinary agrarian economy for its era.', '牧牛与地方贸易：同时代一般农业经济。'),
    'P00991-07': ('C', 'Ranching and silver mining with local trade: an ordinary economy for its era.', '牧业、银矿与地方贸易：同时代一般经济。'),
    'P00987-01': ('C', K, K), 'P00987-02': ('C', K, K), 'P01010-05': ('C', K, K), 'P01010-06': ('C', K, K),
    'P01010-07': ('C', K, K), 'P01013-04': ('C', K, K), 'P01044-01': ('C', K, K), 'P02391-01': ('C', K, K),
    'P02392-01': ('C', K, K), 'P02393-01': ('C', K, K), 'P02394-01': ('C', K, K), 'P02399-01': ('C', K, K),
    'P02401-01': ('C', K, K),
    'P02319-01': ('C', 'A raiding economy in slaves and horses, its surplus taken from neighbours.', '以奴隶与马匹为主之劫掠经济，剩余取自邻邦。'),
    'P02319-02': ('C', 'A raiding economy in slaves, its surplus taken from neighbours.', '以奴隶为主之劫掠经济，剩余取自邻邦。'),
    'P00854-05': ('C', K, K), 'P00854-06': ('C', K, K), 'P01011-01': ('C', K, K), 'P01011-04': ('C', K, K),
    'P00870-02': ('C', 'Pastoralism, grain and feudal estates: an ordinary agrarian economy for its era.', '牧业、谷物与封建庄园：同时代一般农业经济。'),
    'P01027-05': ('C', K, K), 'P01040-07': ('C', K, K),
    'P01760-03': ('C', K, K), 'P01760-04': ('C', K, K), 'P01761-02': ('C', K, K), 'P01762-01': ('C', K, K),
    'P01657-03': ('C', K, K), 'P01653-03': ('C', K, K), 'P01654-02': ('C', K, K), 'P01061-01': ('C', K, K),
    'P01054-01': ('C', K, K), 'P02342-01': ('C', K, K),
    'P00927-16': ('C', 'Coffee exports hit by the world Depression; customs still under US control.', '咖啡出口受世界大萧条冲击；海关仍受美国控制。'),
    'P00975-12': ('C',) + DEP, 'P00975-13': ('C',) + DEP,
    'P01022-10': ('C', 'Grain and beef exports hit by the world Depression; no collapse.', '谷物与牛肉出口受世界大萧条冲击；未至崩溃。'),
    'P01079-04': ('C', K, K),
    'P01027-10': ('C', 'Oil and grain delivered to Germany; output held until the bombing of 1944.', '向德国供应石油与粮食；产出维持至1944年轰炸。'),
    'P01002-11': ('C', 'Coffee exports hit by the wartime slump; no collapse.', '咖啡出口受战时萧条冲击；未至崩溃。'),
}
ECON_OFF = {  # D3 a — off the list
    'P00615-07': ('C', 'Farming and quarrying with emigration: an ordinary agrarian economy for its era.', '农业与采石，兼有移民：同时代一般农业经济。'),
    'P00870-03': ('C', 'Pastoralism, grain and feudal estates: an ordinary agrarian economy for its era.', '牧业、谷物与封建庄园：同时代一般农业经济。'),
    'P00953-05': ('C', K, K),
    'P00979-08': ('C', 'An agrarian economy servicing the loan of 1832.', '偿付1832年贷款之农业经济。'),
    'P01011-02': ('C', K, K), 'P01027-06': ('C', K, K), 'P01040-06': ('C', K, K), 'P01040-08': ('C', K, K),
    'P01655-03': ('C', K, K), 'P02395-01': ('C', K, K), 'P02396-01': ('C', K, K), 'P02396-02': ('C', K, K),
    'P02396-03': ('C', K, K), 'P02397-01': ('C', K, K), 'P02397-03': ('C', K, K), 'P02398-01': ('C', K, K),
    'P02403-01': ('C', K, K), 'P01808-01': ('C', K, K), 'P01808-02': ('C', K, K),
    'P00986-14': ('C',) + DEP,
    'P00989-16': ('C', 'Tin exports hit by the world Depression, as in most export economies; no collapse.', '锡出口与多数出口经济同受世界大萧条冲击；未至崩溃。'),
}
assert (len(GOV), len(GOV_OFF), len(SOC), len(SOC_OFF), len(ECON), len(ECON_OFF)) == (40, 7, 13, 4, 41, 21)

SRCS = {'P01002-11': 'enwiki;owid_literacy_longrun'}
scopes = sorted(set(GOV) | set(GOV_OFF) | set(SOC) | set(SOC_OFF) | set(ECON) | set(ECON_OFF))
for sc in scopes:
    cells = {}
    for dim, A, B in (('gov', GOV, GOV_OFF), ('soc', SOC, SOC_OFF), ('econ', ECON, ECON_OFF)):
        if sc in A: cells[dim] = A[sc]
        if sc in B: cells[dim] = B[sc]
    src = 'enwiki;owid_literacy_longrun' if 'soc' in cells else 'enwiki'
    regrade(sc, SRCS.get(sc, src), WHY, **cells)

d.save()
n = {k: sum(1 for c in changed if c[1] == k) for k in ('gov', 'soc', 'econ')}
print(f"{len(changed)} grade changes in {len({c[0] for c in changed})} phases (D1 gov {n['gov']}, D2 soc {n['soc']}, D3 econ {n['econ']})")
assert (n['gov'], n['soc'], n['econ']) == (47, 17, 62), n

# ------------------------------------------------------------------ review lists (notes/review)
rp = os.path.join('..', 'notes', 'review')
W = [r for r in csv.DictReader(open(os.path.join(rp, 'S373-C7-worklist.csv'), encoding='utf-8'))
     if r['session'] == 'C10' and r['era'] != '1945+']
CAR = [r['phase_id'] for r in csv.DictReader(open(os.path.join(rp, 'S374-C8-carried.csv'), encoding='utf-8'))
       if r['to_session'] == 'C10']
CAR = [p for p in CAR if p in ('P01073-05', 'P02099-01')]     # P01275-09 (Iran 2026) is 1945+: C10b
listed = [r['phase_id'] for r in W] + CAR
assert len(listed) == 279, len(listed)
with open(os.path.join(rp, 'S376-C10a-changes.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'dimension', 'old', 'new', 'why', 'on_c10a_list'])
    for c in changed:
        wr.writerow(list(c) + ['yes' if c[0] in listed else 'no (same lines)'])

R = {r['scope_id']: r for r in d.t['ratings']}
KEPT_READ = {
    'gov': 'civil war, coups or rival governments, a court in flight, a dissolving or occupied state',
    'econ': 'war devastation, bankruptcy or default, hyperinflation, a lost economic base, or famine',
    'soc': 'famine, epidemics, massacre or mass deaths, slave raiding, slavery or bondage, or indicators at the bottom of the era',
}
with open(os.path.join(rp, 'S376-C10a-kept.csv'), 'w', encoding='utf-8', newline='') as f:
    wr = csv.writer(f, lineterminator='\n')
    wr.writerow(['phase_id', 'dimension', 'grade', 'line_en', 'reading'])
    kept = 0
    for p in listed:
        r = R[p]
        for k in ('econ', 'gov', 'soc'):
            if r[k] == 'D':
                kept += 1
                wr.writerow([p, k, 'D', r[f'{k}_why_en'], 'kept (D4 a): ' + KEPT_READ[k]])
print(f'review lists: {len(changed)} changed cells; {kept} D cells kept on the 279 listed phases')
