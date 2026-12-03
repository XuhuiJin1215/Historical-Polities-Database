"""S82 — Stage 3 A7 applied: schema v1.10, standards v1.33 (Xuhui approved S81 on 2026-11-08: D1–D8 as recommended, the
hegemony route F3 included, the filter threshold at about 30 units at once, both new tables, an expected +200–400 polities).

What this script changes (the schema, standards, validator, edit_ops, build and workbook scripts change with it):
  1. data/exclusions.csv (new): candidates screened out by the coverage rule, with outcome, related polity and a bilingual
     reason (S81 D3). Polities removed since Stage 2 stay in retired_ids.csv; the build merges both lists.
  2. data/crosswalk_cliopatria.csv (new): the Cliopatria entity (or entities) each polity corresponds to, filled in the
     regional batches (S81 D7); the Stage 6 crosswalk.
  3. vocab/enums.csv: labels for `exclusion_outcome` and `crosswalk_relation`.
  4. data/sources.csv: Martin & Grube (the Maya canonical list, I6 F2b) and Hansen & Nielsen (the Greek poleis).
  5. Pilot (S81 D8): crosswalk rows for the two Maya kingdoms already in the data (Cliopatria has no single-city entities
     for the Classic Maya, so both are `part` of its "Mayan City-States"; Kaan also of "Later Mayan City-States"); the four
     candidates already recorded in Stage 2 as failing I3 (S56, S57) become the first exclusion rows.

Run from the repo root:  python changes/S82_A7_gap_filling.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))

NEW = {'data/exclusions.csv': 'exclusion_id,name_en,name_zh,start,end,start_precision,end_precision,region_id,outcome,'
                              'related_polity_id,reason_en,reason_zh,source,session',
       'data/crosswalk_cliopatria.csv': 'polity_id,cliopatria_name,relation,wikidata,release,note_en,note_zh'}
for path, header in NEW.items():
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(header + '\n')
from edit_ops import Data

d = Data('.', session='S82')
for path in NEW:
    d._note('add_table', path, 'new empty table (schema v1.10; standards v1.33; S81 D3/D7)')

ENUMS = [('exclusion_outcome', 'i1', 'Fails I1 (de facto independence)', '不符I1（事实独立）'),
         ('exclusion_outcome', 'i2_t1', 'Fails I2 T1 (foreign relations)', '不符I2 T1（对外关系）'),
         ('exclusion_outcome', 'i2_t2', 'Fails I2 T2 (government)', '不符I2 T2（政府）'),
         ('exclusion_outcome', 'i2_t3', 'Fails I2 T3 (created by a patron)', '不符I2 T3（扶植国家）'),
         ('exclusion_outcome', 'i3', 'Fails I3 (territorial control for about a year)', '不符I3（约一年的领土控制）'),
         ('exclusion_outcome', 'i4', 'Fails I4 (evidence)', '不符I4（证据）'),
         ('exclusion_outcome', 'i5_v1', 'Fails I5 V1 (own succession)', '不符I5 V1（自主继承）'),
         ('exclusion_outcome', 'i5_v2', 'Fails I5 V2 (own army and revenue)', '不符I5 V2（自有军队与财政）'),
         ('exclusion_outcome', 'i5_v3', 'Fails I5 V3 (own external action)', '不符I5 V3（自主对外行动）'),
         ('exclusion_outcome', 'filter', 'Below the significance filter (I6)', '未达显著性筛选（I6）'),
         ('exclusion_outcome', 'non_polity', 'Not a polity (culture, people, alliance, period)', '非政权（文化、族群、同盟、时期）'),
         ('exclusion_outcome', 'defer', 'Deferred (sources insufficient)', '暂缓（资料不足）'),
         ('crosswalk_relation', 'same', 'Same entity', '同一实体'),
         ('crosswalk_relation', 'part', 'Part of the Cliopatria entity', '属于该Cliopatria实体的一部分'),
         ('crosswalk_relation', 'contains', 'Contains the Cliopatria entity', '包含该Cliopatria实体'),
         ('crosswalk_relation', 'composite', 'Member of a Cliopatria composite', 'Cliopatria复合实体的成员')]
have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
for field, value, en, zh in ENUMS:
    if (field, value) not in have:
        n = 1 + max([int(e['sort']) for e in d.t['vocab/enums'] if e['field'] == field and e['sort']], default=0)
        d.t['vocab/enums'].append({'field': field, 'value': value, 'en': en, 'zh': zh, 'sort': str(n)})
        d._note('add_enum', f'{field}.{value}', f'{en} / {zh}')
d._touch('vocab/enums')

d.add_source('martin_grube', 'Simon Martin and Nikolai Grube, Chronicle of the Maya Kings and Queens, 2nd ed. (London: Thames & '
             'Hudson, 2008): Tikal, Dos Pilas, Naranjo, Caracol, Calakmul, Yaxchilan, Piedras Negras, Palenque, Tonina, Copan, '
             'Quirigua', '', '2026-11-08', 'Canonical list for the Classic Maya (standards v1.33 I6 F2b)')
d.add_source('hansen_nielsen', 'Mogens Herman Hansen and Thomas Heine Nielsen (eds.), An Inventory of Archaic and Classical Poleis '
             '(Oxford: Oxford University Press, 2004)', '', '2026-11-08', '1,035 poleis; Greek poleis are filtered by I6 F3')

# ---- pilot 1: crosswalk for the Maya kingdoms already in the data (D8)
for pid in ('P00151', 'P00196'):
    d.set_crosswalk(pid, 'Mayan City-States', relation='part', wikidata='Q28567', release='v0.21', source='cliopatria',
                    note_en='Cliopatria maps the Classic Maya lowlands as one entity (–247 to 849); no single-city entity',
                    note_zh='Cliopatria将古典期玛雅低地作为一个实体（前247年至849年），无单个城邦实体')
d.set_crosswalk('P00196', 'Later Mayan City-States', relation='part', wikidata='Q28567', release='v0.21', source='cliopatria',
                note_en="Kaan's last decades (850–909) fall in Cliopatria's later entity", note_zh='加安最后数十年（850–909年）属Cliopatria的后期实体')

# ---- pilot 2: the candidates recorded in Stage 2 as failing I3 (S56, S57) (D3)
d.add_exclusion(name_en='Republic of the Rio Grande', name_zh='格兰德河共和国', start=1840, end=1840,
                region_id='reg.central_america', outcome='i3', related_polity_id='P00999', source='enwiki',
                reason_en='Proclaimed by federalist rebels in northern Mexico in January 1840 and defeated by November; it never held '
                          'a defined territory for about a year (S56)',
                reason_zh='1840年1月由墨西哥北部联邦派起事者宣布成立，同年11月即被击败；从未在约一年内控制明确领土（S56）')
d.add_exclusion(name_en='California Republic', name_zh='加利福尼亚共和国', start=1846, end=1846,
                region_id='reg.north_america', outcome='i3', related_polity_id='P00999', source='enwiki',
                reason_en='The Bear Flag Revolt against Mexican rule (June–July 1846) lasted under a month before US forces took over '
                          'its territory (S56)',
                reason_zh='反抗墨西哥统治的熊旗起义（1846年6—7月）不足一月即由美军接管其地（S56）')
d.add_exclusion(name_en='Republic of West Florida', name_zh='西佛罗里达共和国', start=1810, end=1810,
                region_id='reg.north_america', outcome='i3', related_polity_id='P00579', source='enwiki',
                reason_en='Proclaimed by settlers in Spanish West Florida in September 1810 and annexed by the United States in '
                          'December, about three months later (S56)',
                reason_zh='1810年9月由西属西佛罗里达移民宣布成立，约三个月后（同年12月）被美国吞并（S56）')
d.add_exclusion(name_en='Republic of Spanish Haiti', name_zh='西属海地共和国', start=1821, end=1822,
                region_id='reg.caribbean', outcome='i3', related_polity_id='P00927', source='enwiki',
                reason_en='Declared in Santo Domingo in December 1821; Haiti occupied and annexed it in February 1822, about ten '
                          'weeks later (S57)',
                reason_zh='1821年12月于圣多明各宣布成立；约十周后（1822年2月）被海地占领并吞并（S57）')
d.save()
