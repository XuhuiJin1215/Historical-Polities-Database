"""S95a — retro-check of B1–B5 under standards v1.37 Ph5 (rare short phases).
PROPOSED 2026-11-09 (report notes/sessions/2026-11-09-S95a-short-phases.md). Xuhui asked (2026-11-09) whether polities treated before
v1.37 should also adopt the rule; every B1–B5 phase was listed and two clear cases were found:

  1. Qin P00060: the Qin dynasty phase (221–206 BCE) is split at the death of the First Emperor (210 BCE). 221–210 keeps P00060-03;
     210–206 (the Second Emperor and the fall of Qin) is a new short phase.
  2. Eastern Han P00147: Dong Zhuo's seizure of the court (189) and the Chang'an years under Li Jue and Guo Si, until Emperor Xian
     reached Cao Cao (196), become a short phase. The Yellow Turban years (184–189) join the reign of Huan and Ling (146–189, keeps
     P00147-06); P00147-07 (184–196) overlaps the new 189–196 by less than two-thirds and is replaced (Ph9).

Considered and not changed: Xin and other one-phase polities under about 20 years (two stubs), Western Han under Empress Lü (no clean
boundary), Western Jin 311–316 (two stubs), the Gonghe regency (13 years, no exception needed).

Run from the repo root:  python changes/S95a_short_phases.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S95a')
QIN, EH = 'P00060', 'P00147'
W = 'enwiki'

def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def cur(pid):
    return [{k: r[k] for k in ('start', 'end', 'name_en', 'name_zh', 'note_en', 'note_zh')}
            for r in sorted(d.phases(pid), key=lambda r: int(r['start']))]

# ------------------------------------------------------------------ 1. Qin
ev_q = d.add_event(name_en='Shaqiu plot', name_zh='沙丘之谋', type='evt.succession', start=-210, end=-210, source='enwiki',
                   note_en='When the First Emperor died on tour at Shaqiu, Zhao Gao and Li Si forged his will: the heir Fusu was ordered to kill himself and Huhai was enthroned as Second Emperor.',
                   note_zh='始皇巡行崩于沙丘，赵高、李斯矫诏，赐太子扶苏死，立胡亥为二世皇帝。', links=[(QIN, 'party', 'phase')])
new = []
for p in cur(QIN):
    if p['start'] == '-221':
        new.append(P(-221, -210, 'Reign of the First Emperor', '始皇帝时期',
                     'From the unification and the title of emperor (221 BCE): commanderies across China, one script, coinage and measures, the Burning of books and burying of scholars (213–212 BCE), until the Shaqiu plot (210 BCE).',
                     '自统一天下、称皇帝（前221年）起：郡县遍于天下，书同文、统一钱币与度量衡，焚书坑儒（前213—前212年），至沙丘之谋（前210年）。'))
        new.append(P(-210, -206, 'The Second Emperor and the fall of Qin', '二世与秦亡',
                     'Short phase: the collapse of the empire in rebellion, a period of its own in historiography (the fall of Qin, 秦亡). From the Shaqiu plot (210 BCE): Zhao Gao\'s rule, the Dazexiang uprising (209 BCE), the Battle of Julu (207 BCE), until the Surrender of Ziying (206 BCE).',
                     '短阶段：帝国于民变中崩溃，史学上自成一期（秦亡）。自沙丘之谋（前210年）起：赵高专权，大泽乡起义（前209年），巨鹿之战（前207年），至子婴出降（前206年）。'))
    else:
        new.append(p)
PQ = d.rephase(QIN, new, source=W)
Q1, Q2 = PQ[PQ.index('P00060-03')], PQ[PQ.index('P00060-03') + 1]
assert Q1 == 'P00060-03'

# ------------------------------------------------------------------ 2. Eastern Han
for eid, marks in (('E00146', ''), ('E00147', 'phase')):
    d.link_event(eid, EH, 'party', marks, source='enwiki')
new = []
for p in cur(EH):
    if p['start'] == '146':
        new.append(P(146, 189, 'Reigns of Huan and Ling', '桓灵时期',
                     'From the accession of Emperor Huan (146 CE): Liang Ji\'s dominance until 159, then the eunuchs, the partisan prohibitions (166, 169), the sale of offices and the Yellow Turban Rebellion (184), until Dong Zhuo\'s seizure of power (189).',
                     '自桓帝即位（146年）起：梁冀专权至159年，继以宦官，党锢之祸（166、169年），卖官鬻爵，黄巾起义（184年），至董卓专权（189年）。'))
    elif p['start'] == '184':
        new.append(P(189, 196, 'Dong Zhuo and the Chang\'an court', '董卓之乱与长安朝廷',
                     'Short phase: the court held by generals and moved to Chang\'an, a period of its own in historiography (董卓之乱). From Dong Zhuo\'s seizure of power (189): Emperor Shao deposed, Luoyang burned and the court moved to Chang\'an (190), Dong Zhuo killed (192), Li Jue and Guo Si\'s rule, until Emperor Xian reached Cao Cao at Xu (196).',
                     '短阶段：朝廷为权臣所挟、迁于长安，史学上自成一期（董卓之乱）。自董卓专权（189年）起：废少帝，焚洛阳、迁都长安（190年），董卓被杀（192年），李傕、郭汜专政，至献帝归曹操于许（196年）。'))
    else:
        new.append(p)
PE = d.rephase(EH, new, source=W)
E6 = 'P00147-06'; E8 = PE[PE.index(E6) + 1]

# ------------------------------------------------------------------ 3. measures
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;seshat')
QA = ('Area: median of Cliopatria (2.13 M km², 210 BCE) and Seshat (2.43 M km², 210 BCE); Taagepera\'s 2.3 M km² (220 BCE, via enwiki) agrees', '面积：Cliopatria（前210年，213万平方公里）与Seshat（前210年，243万平方公里）之中位数；Taagepera（前220年，经英文维基）230万平方公里相符')
M(Q1, 2280, -210, 'derived', 'cliopatria;seshat', 'probable', 40, -210, 'estimate', 'seshat', 'probable',
  f'{QA[0]}. Population: Seshat\'s 40 M (207 BCE), taken for the end of the reign; popular estimates of 20–30 M are not sourced.',
  f'{QA[1]}。人口：Seshat之4000万（前207年），用于始皇末年；流行之2000—3000万说无出处。')
M(Q2, 2280, -210, 'derived', 'cliopatria;seshat', 'probable', 40, -207, 'published', 'seshat', 'probable',
  f'{QA[0]}; the empire was lost to the rebels from 209 BCE. Population: Seshat 40 M (207 BCE).',
  f'{QA[1]}；前209年起帝国为起义者所夺。人口：Seshat 4000万（前207年）。')
M(E8, 3516, 190, 'derived', 'cliopatria;seshat', 'disputed', 50, 190, 'estimate', 'seshat', 'disputed',
  'Area: median of Cliopatria (3.82 M km², 184–196 CE) and Seshat (3.21 M km², 180 CE); the court controlled far less. Population estimate: below the last census (157 CE, 56.49 M) after the Yellow Turban war and the burning of Luoyang.',
  '面积：Cliopatria（184—196年，382万平方公里）与Seshat（180年，321万平方公里）之中位数；朝廷实际所控远小于此。人口估计：经黄巾之乱与焚洛阳，低于最后一次户口（157年，5649万）。')

# ------------------------------------------------------------------ 4. ratings (rubric v2.1, prompt rating-v1)
def G(g, en, zh):
    return (g, en, zh)
STD = G('C', 'The standard technology of the time.', '当时通行之技术。')
RAT = {
    Q1: dict(econ=G('A', 'One coinage (banliang), weights and axle widths across China; roads such as the Straight Road.', '全国统一半两钱、度量衡与车轨；修直道等道路。'),
             mil=G('A', 'Meng Tian drove the Xiongnu from the Ordos (215 BCE); armies conquered the south.', '蒙恬逐匈奴出河套（前215年）；大军平定岭南。'),
             cult=G('A', 'The standardised small seal script became the basis of the Chinese script.', '统一之小篆成为汉字之基础。'),
             tech=G('B', 'The Lingqu canal, linked walls and roads; the Terracotta Army shows mass production.', '灵渠、长城连接与驰道；兵马俑显示大规模生产。'),
             gov=G('A', 'Thirty-six commanderies under appointed officials, the model of later Chinese empires.', '三十六郡由朝廷委官，为后世帝国之范本。'),
             soc=G('D', 'Forced labour on walls, roads and tombs under harsh law.', '修长城、驰道、陵墓之徭役与严刑峻法。')),
    Q2: dict(econ=G('D', 'Levies for the Epang palace and the mausoleum, then war across the empire.', '为阿房宫、骊山陵征发，继而战火遍及天下。'),
             mil=G('D', 'Lost the east to the rebels; Zhang Han\'s army destroyed at Julu (207 BCE).', '东方尽失于起义军；章邯军败于巨鹿（前207年）。'),
             cult=G('C', 'No new work; the court silenced dissent.', '无新创；朝廷钳制言论。'), tech=STD,
             gov=G('D', 'Zhao Gao\'s rule: Li Si executed (208 BCE) and the Second Emperor forced to suicide (207 BCE).', '赵高专权：李斯被杀（前208年），二世被逼自杀（前207年）。'),
             soc=G('D', 'Conscripts rose at Dazexiang (209 BCE); famine and war followed.', '戍卒起于大泽乡（前209年）；饥荒与战乱随之。')),
    E6: dict(econ=G('C', 'Large but strained by the Qiang wars and the sale of offices.', '规模庞大，然为羌乱与卖官所困。'),
             mil=G('C', 'Crushed the Qiang (167–169) and the Yellow Turbans (184–185) but lost to Tanshihuai (177).', '平羌（167—169年）、破黄巾（184—185年），然败于檀石槐（177年）。'),
             cult=G('B', 'Zheng Xuan\'s commentaries; the Xiping stone classics (175).', '郑玄注经；熹平石经（175年）。'),
             tech=G('B', 'Improved paper in wider use.', '改良纸张更广泛使用。'),
             gov=G('D', 'Liang Ji, then the eunuchs; the partisan prohibitions and the sale of offices.', '梁冀专权，继以宦官；党锢之祸与卖官鬻爵。'),
             soc=G('D', 'Epidemics and famines drove the poor to the Yellow Turban rising (184).', '疫病与饥荒驱使贫民投身黄巾起义（184年）。')),
    E8: dict(econ=G('D', 'War destroyed Luoyang (190) and the central plain.', '战火焚毁洛阳（190年）与中原。'),
             mil=G('D', 'The court had no army of its own; warlords fought over the provinces.', '朝廷无自有之军；群雄争夺州郡。'),
             cult=G('D', 'Luoyang and the imperial libraries burned (190).', '洛阳与皇家藏书焚毁（190年）。'), tech=STD,
             gov=G('D', 'Dong Zhuo deposed Emperor Shao; Li Jue and Guo Si held the court hostage (192–195).', '董卓废少帝；李傕、郭汜挟持朝廷（192—195年）。'),
             soc=G('D', 'Massacres, famine at Chang\'an (194) and epidemics.', '屠戮、长安饥荒（194年）与疫病。'))}
for sid, g in RAT.items():
    f = {}
    for dim, (grade_, en, zh) in g.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source='enwiki;seshat' if sid in (Q1, Q2) else 'enwiki', rated_on='2026-11-09', **f)

d.save()
