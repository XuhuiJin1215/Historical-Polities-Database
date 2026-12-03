"""S91a — Warring States areas by commandery count (method decided by Xuhui in S91: notes/sessions/2026-11-09-S91-warring-states-areas.md, D1–D4).
APPLIED 2026-11-09 (report notes/sessions/2026-11-09-S91a-ws-areas.md).

Each phase of the seven states and Zhongshan that starts between 414 and 316 BCE (and Qin's 316–221 phase, whose peak is the empire of 221) gets:
- Area: the units it held at the phase's peak (G4), each a Qin commandery or part of one, measured as fractions of modern prefecture-level cities
  (notes/review/S91a-commandery-proxies.csv; computed by notes/scripts/s91a_commandery_areas.py from simplified polygons of
  github.com/longwosion/geojson-map-china). Frame: the Hanshu's "fields" (ch. 28b), adjusted per phase by the Shiji's dated transfers.
  Stored as method `estimate`, certainty `disputed`; Cliopatria's earlier value kept in the note.
- Population: derived at 16/km² (S87 D8), as before.
- Ratings: re-run so that the computed Area and Population grades follow; qualitative grades and justifications unchanged.
Calibration: all units together = 2,110 thousand km² for Qin in 221 BCE (Taagepera 2.3 M for 220 BCE, Seshat 1.97 M for 230 BCE, Cliopatria 1.52 M for 222–219).
Run from the repo root:  python changes/S91a_ws_areas.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S91a')
DENS = 16
d.add_source('hanshu28', 'Ban Gu, Hanshu (汉书), ch. 28b, the "fields" (分野) of the Warring States, read through the Shiji Zhengyi quotation "列國分野" '
             '(yanwenyuan.uk) and ctext/chineseclassic.com extracts', 'https://yanwenyuan.uk/shiji/chapter/0/', '2026-11-09',
             'Primary text; the territory of each Warring States state in Han commanderies and counties (frame for the S91a commandery count)')
d.add_source('geojson_china', 'longwosion, geojson-map-china (GitHub): simplified polygons of China\'s prefecture-level cities (geometryProvince/*.json)',
             'https://github.com/longwosion/geojson-map-china', '2026-11-09',
             'Used only to compute areas of modern prefectures as proxies for Qin commanderies (S91a); no polygons copied into the data')
VALS = [  # (phase, area thousand km2, peak year, peak note, units, previous area, previous method)
    ('P00060-09', 112.3, -384, 'Guanzhong west of the Luo, Shangluo and Longxi; Hexi held by Wei', 'Neishi_W; Shangluo; Longxi', '46.4', 'gis'),
    ('P00060-10', 190.9, -324, 'with Hexi (330), Shang (328) and Shan (324), before Ba and Shu', 'Neishi_W; Shangluo; Longxi; Hexi_Wei; Shang_Wei; Shang_Qin; Shan_Wei', '90.2', 'gis'),
    ('P00060-11', 2109.7, -221, 'every unit: the empire of 221 BCE without the later southern conquests', 'Neishi_W; Hexi_Wei; Shangluo; Longxi; Beidi; Shang_Wei; Shang_Qin; Hanzhong; Shangyong; Ba; Ba_E; Shu; Qianzhong; Hedong_Wei; Hedong_Han; Shangdang_N; Shangdang_S; Taiyuan; Yanmen; Dai; Yunzhong; Jiuyuan_Zhao; Handan; Julu; Hengshan_Zhao; Zhongshan; Zhongshan_plus; Qinghe_Zhao; Hejian_Zhao; Wei_N; Henei_Wei; Henei_Han; Daliang_Wei; South_Wei; Shan_Wei; Sanchuan_Han; Zhou_domain; Zheng_land; Yingchuan_Han; Nanyang; Wey; Song; Lu; Qi_core; Yan_core; Yan_north; Liaoxi; Liaodong; Nan; Jiangxia_E; Huaibei_Chu; Huainan; Jiangdong; Jiangbei; Huaiyin; Hunan_E; Jiangxi_N; Kuaiji_S', '1750', 'derived'),
    ('P00045-09', 143.9, -300, "Qi's commanderies; Song (annexed 286, lost 284) not counted", 'Qi_core', '130', 'gis'),
    ('P00045-10', 143.9, -279, 'restored by Tian Dan (279)', 'Qi_core', '130', 'gis'),
    ('P00044-03', 806.3, -320, "between the conquest of Yue's Wu lands (333) and the loss of Hanzhong (312)", 'Nan; Jiangxia_E; Ba_E; Qianzhong; Hanzhong; Shangyong; Nanyang; Huaibei_Chu; Huainan; Jiangdong; Jiangbei; Huaiyin; Hunan_E; Jiangxi_N', '525', 'derived'),
    ('P00044-08', 548.7, -249, "after the loss of Ying and Qianzhong, with Lu (249) and Chu's share of Song", 'Jiangxia_E; Huaibei_Chu; Huainan; Jiangdong; Jiangbei; Huaiyin; Hunan_E; Jiangxi_N; Lu; Song:0.45', '525', 'derived'),
    ('P00048-07', 62.7, -330, 'Ji and the coast before the northern commanderies', 'Yan_core', '49.6', 'gis'),
    ('P00048-08', 62.7, -323, 'as before', 'Yan_core', '39.2', 'gis'),
    ('P00048-09', 256.9, -280, 'with the five northern commanderies after Qin Kai; the Qi conquests of 284–279 not counted (§7b, undone by the war)', 'Yan_core; Yan_north; Liaoxi; Liaodong', '105.2', 'gis'),
    ('P00048-03', 256.9, -278, 'as before', 'Yan_core; Yan_north; Liaoxi; Liaodong', '105.2', 'gis'),
    ('P00048-10', 84.8, -226, 'Liaodong only', 'Liaodong', '70.3', 'estimate'),
    ('P00094-05', 59.9, -403, 'Yingchuan, the Yiluo valley, Pingyang, southern Shangdang, Yewang', 'Yingchuan_Han; Sanchuan_Han; Hedong_Han; Shangdang_S; Henei_Han', '18.5', 'gis'),
    ('P00094-06', 62.2, -375, 'with Zheng (375)', 'Yingchuan_Han; Sanchuan_Han; Hedong_Han; Shangdang_S; Henei_Han; Zheng_land', '23', 'gis'),
    ('P00094-02', 62.2, -323, 'measured in 323', 'Yingchuan_Han; Sanchuan_Han; Hedong_Han; Shangdang_S; Henei_Han; Zheng_land', '15.6', 'gis'),
    ('P00094-03', 25.3, -262, 'after Shangdang, Yewang, Hedong and Yiyang were lost', 'Yingchuan_Han; Zheng_land; Sanchuan_Han:0.6', '15.9', 'gis'),
    ('P00095-05', 142.8, -403, 'Handan, Julu, Taiyuan, Dai, northern Shangdang', 'Handan; Julu; Hengshan_Zhao; Taiyuan; Shangdang_N; Wei_N; Dai', '57.6', 'gis'),
    ('P00095-06', 154.0, -350, 'with western Hejian and northern Qinghe', 'Handan; Julu; Hengshan_Zhao; Taiyuan; Shangdang_N; Wei_N; Dai; Qinghe_Zhao; Hejian_Zhao', '66.7', 'gis'),
    ('P00095-07', 248.0, -300, 'with Yanmen, Yunzhong, Jiuyuan and half of Zhongshan', 'Handan; Julu; Hengshan_Zhao; Taiyuan; Shangdang_N; Wei_N; Dai; Qinghe_Zhao; Hejian_Zhao; Yanmen; Yunzhong; Jiuyuan_Zhao; Zhongshan:0.5', '51.5', 'gis'),
    ('P00095-08', 274.1, -262, "with all Zhongshan (296) and Han's Shangdang (262)", 'Handan; Julu; Hengshan_Zhao; Taiyuan; Shangdang_N; Wei_N; Dai; Qinghe_Zhao; Hejian_Zhao; Yanmen; Yunzhong; Jiuyuan_Zhao; Zhongshan; Zhongshan_plus; Shangdang_S', '51.5', 'gis'),
    ('P00095-03', 250.7, -260, 'after Changping; Taiyuan held to 248', 'Handan; Julu; Hengshan_Zhao; Taiyuan; Wei_N; Dai; Qinghe_Zhao; Hejian_Zhao; Yanmen; Yunzhong; Jiuyuan_Zhao; Zhongshan; Zhongshan_plus', '60.6', 'gis'),
    ('P00095-09', 22.2, -228, 'the Dai commandery', 'Dai', '25.6', 'estimate'),
    ('P00096-05', 124.1, -400, 'with Zhongshan (406–381)', 'Hedong_Wei; Hexi_Wei; Shang_Wei; Henei_Wei; Daliang_Wei; South_Wei; Shan_Wei; Zhongshan', '79.3', 'gis'),
    ('P00096-06', 111.8, -369, 'as before, without Zhongshan', 'Hedong_Wei; Hexi_Wei; Shang_Wei; Henei_Wei; Daliang_Wei; South_Wei; Shan_Wei', '79.3', 'gis'),
    ('P00096-07', 111.8, -342, 'measured in 342, before Hexi (330) and Shang (328) were lost', 'Hedong_Wei; Hexi_Wei; Shang_Wei; Henei_Wei; Daliang_Wei; South_Wei; Shan_Wei', '86.3', 'gis'),
    ('P00096-08', 57.8, -293, 'measured in 293, before Hedong was ceded (290–286)', 'Hedong_Wei; Henei_Wei; Daliang_Wei; South_Wei', '97.2', 'gis'),
    ('P01437-01', 12.3, -414, 'Gu and Lingshou', 'Zhongshan', '10.7', 'estimate'),
    ('P01437-02', 12.3, -381, 'as before', 'Zhongshan', '10.7', 'gis'),
    ('P01437-03', 14.5, -314, 'with the lands taken from Yan (314)', 'Zhongshan; Zhongshan_plus', '10.7', 'gis'),
    ('P01437-04', 14.5, -309, 'measured in 309', 'Zhongshan; Zhongshan_plus', '10.7', 'gis'),
]
QIN221 = ('Calibration: all units together give Qin\'s empire of 221 BCE; Taagepera 2.3 M km² (220 BCE), Seshat 1.97 M (230 BCE) and Cliopatria 1.52 M (222–219) '
          'are the comparisons. ')
QIN221_ZH = '校验：全部单元合计即公元前221年秦帝国；对照Taagepera（前220年，230万平方公里）、Seshat（前230年，197万）与Cliopatria（前222—前219年，152万）。'
for sid, a, y, why, units, old_a, old_m in VALS:
    p = round(a * DENS / 1000, 3)
    prev = f'{old_m} {old_a} thousand km²'
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=y, area_method='estimate', area_source='hanshu28;shiji_ws;geojson_china', area_certainty='disputed',
                  population_m=f'{p:g}', population_year=y, population_method='derived', population_source='seshat;cliopatria', population_certainty='disputed',
                  note_en=(QIN221 if sid == 'P00060-11' else '') + f'Estimate by commandery count (S91a): {why}. Units: {units}. Each unit is measured as fractions '
                          f'of modern prefecture-level cities (notes/review/S91a-commandery-proxies.csv); about ±20–25%. Previous value: {prev}. '
                          f'Population derived: {a:g} thousand km² × {DENS}/km² (S87 D8) = {p:g} M.',
                  note_zh=(QIN221_ZH if sid == 'P00060-11' else '') + f'按郡计数估计（S91a）：{why}。单元：{units}。各单元以今地级市之比例计（notes/review/S91a-commandery-proxies.csv），误差约±20—25%。'
                          f'原值：{prev}。人口为推算：{a:g}千平方公里×每平方公里{DENS}人（S87 D8）＝{p:g}百万。',
                  source='hanshu28;shiji_ws;geojson_china', reason='Warring States areas by commandery count (S91a)')
QUAL = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
for sid, *_ in VALS:
    old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    f = {k: old[k] for k in QUAL}
    f.update({f'{k}_why_{l}': old[f'{k}_why_{l}'] for k in QUAL for l in ('en', 'zh')})
    if old['note_en'] or old['note_zh']:
        f.update(note_en=old['note_en'], note_zh=old['note_zh'])
    d.set_rating(sid, source='hanshu28;geojson_china', rubric_version=old['rubric_version'], prompt_version=old['prompt_version'],
                 method=old['method'], rated_on=old['rated_on'], **f)
d.save()
