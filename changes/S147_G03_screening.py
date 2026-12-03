"""S147 — S3-G03-S, the Oceania screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R5.

The screen is notes/review/S3-G03-screening.csv (59 candidates, one outcome each, written by notes/scripts/s147_screening.py)
and the report notes/sessions/2026-11-14-S147-G03-screening.md. The Rules (R1–R5) change no data now: their standards text is
written by notes/scripts/s147_apply_rules.py with the decided switches, and the batches apply them. This script records only
what no rule question touches: 16 screened-out candidates in data/exclusions.csv (legend and peoples: Tuʻi Pulotu i4, Roi Mata,
the Aboriginal nations, the Chamorro chiefdoms, the Nauruan clans, the United Tribes and the Māori iwi non_polity; short-lived
declarations: Franceville, the North Solomons, Vemerana, Kanaky 1984, West Papua 1971 and Minerva i3; Hutt River i1; the Cook
Islands Federation i2_t1; the Raja Ampat and Onin kingdoms i5_v1). Sources: enwiki (v1.41 §10 S4: a Wikipedia-only source is
itself the S4 statement).
No switches: every row holds under each option of R1–R5.

Run from the repo root:  python changes/S147_G03_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S147')
POL, MEL, MIC, AUS = 'reg.polynesia', 'reg.melanesia', 'reg.micronesia', 'reg.australia'

ROWS = [
    ("Tuʻi Pulotu", '图伊普洛图', -1000, 800, MEL, 'i4', 'P00421', {'start_precision': 'century', 'end_precision': 'century'},
     'A lineage of Lapita-era rulers said to have ruled from Pulotu (Fiji) until about 800; Pulotu is also the Polynesian underworld. '
     'Legend only: no polity can be dated or placed (S147)',
     '传说中拉皮塔时期自普洛图（斐济）统治至约800年之世系；普洛图亦为波利尼西亚冥界之名。仅为传说，无可断代或定位之政治实体（S147）'),
    ('Roi Mata (Efate chiefly title)', '罗伊·马塔（埃法特酋长称号）', 1000, 1600, MEL, 'non_polity', 'P01279',
     {'start_precision': 'century', 'end_precision': 'circa'},
     'A chiefly title of central Vanuatu (11th–17th century), known from tradition and the burial site of its last holder (c. 1600, '
     'UNESCO); a paramount title in a region of big-men and graded societies, without evidence of a state-level government (I1) (S147)',
     '瓦努阿图中部之酋长称号（11至17世纪），见于传说及末代持有者之墓地（约1600年，世界遗产）；为"大人物"与等级社会地区之最高称号，无国家层级政府之证据（I1）（S147）'),
    ('Aboriginal Australian nations', '澳大利亚原住民诸族', 1788, '', AUS, 'non_polity', 'P01049', {},
     'Several hundred language groups and clans before 1788, without permanent offices of rule over others or tribute: peoples, not '
     'polities (I1); recorded as one row (S147)',
     '1788年前数百个语言群体与氏族，无对他人之常设统治职位或贡赋：为人群而非政治实体（I1）；合为一条记录（S147）'),
    ('Chamorro chiefdoms (Mariana Islands)', '查莫罗酋邦（马里亚纳群岛）', 1000, 1695, MIC, 'non_polity', '', {'start_precision': 'century'},
     "Village and district chiefs (maga'lahi) of the Marianas until the Spanish–Chamorro wars (1668–1695); no island-wide ruler is "
     'recorded (I1); recorded as one row (S147)',
     '马里亚纳群岛之村落与地区酋长（maga\'lahi），至西班牙—查莫罗战争（1668—1695年）；未见全岛统治者（I1）；合为一条记录（S147）'),
    ('Nauruan clans and the Head Chief', '瑙鲁诸氏族与大酋长', 1798, 1888, MIC, 'non_polity', 'P01221', {},
     'Twelve clans without a paramount before the German annexation (1888); the Head Chief was a colonial-era office (c. 1875–1968, '
     'elected from 1921) (S147)',
     '德国吞并（1888年）前之十二氏族，无最高统治者；大酋长为殖民时期之职位（约1875—1968年，1921年起选举产生）（S147）'),
    ('Cook Islands Federation', '库克群岛联邦', 1891, 1901, POL, 'i2_t1', 'P01206', {},
     'The federal legislature formed under the British Resident (1891) within the British protectorate of 1888, annexed by New Zealand '
     '(1900–1901): never outside the protectorate (I2 T1) (S147)',
     '1891年于英国驻扎官主持下成立之联邦议会，处1888年英国保护国之内，1900—1901年为新西兰吞并：始终未脱离保护国地位（I2 T1）（S147）'),
    ('Provisional Government of Kanaky', '卡纳基临时政府', 1984, 1984, MEL, 'i3', '', {},
     'Proclaimed by the FLNKS on 1 December 1984; it held no territory against the French administration of New Caledonia, whose Kanak '
     'chiefdoms were district chiefdoms (I1) (S147)',
     '卡纳克社会主义民族解放阵线1984年12月1日宣告成立；未能对抗法国在新喀里多尼亚之管理而控制领土；当地卡纳克酋邦为地区酋邦（I1）（S147）'),
    ('Independent Commune of Franceville', '弗朗斯维尔自治市', 1889, 1890, MEL, 'i3', 'P01279', {},
     'A settlers\' municipality at present Port Vila (1889) in the neutral New Hebrides under the Anglo-French Joint Naval Commission; '
     'it lapsed within about a year without holding territory as a state (S147)',
     '1889年于今维拉港成立之移民自治市，处英法联合海军委员会治下之中立新赫布里底；约一年内即告消失，未以国家身份控制领土（S147）'),
    ('Republic of the North Solomons', '北所罗门共和国', 1975, 1976, MEL, 'i3', 'P01256', {},
     'Declared on Bougainville on 1 September 1975; Papua New Guinea\'s officials ignored it and it was reabsorbed by the August 1976 '
     'settlement: no state held a defined territory for about a year (S147)',
     '1975年9月1日于布干维尔宣布；巴布亚新几内亚官员置之不理，1976年8月和解后重归巴新：未有国家控制明确领土约一年（S147）'),
    ('Republic of Vemerana', '韦梅拉纳共和国', 1980, 1980, MEL, 'i3', 'P01279', {},
     'Declared by Nagriamel on Espiritu Santo on the eve of Vanuatu\'s independence (1980) and put down by Vanuatu and Papua New Guinean '
     'troops weeks later (S147)',
     '纳格里亚梅尔运动于瓦努阿图独立前夕（1980年）在圣埃斯皮里图岛宣布，数周后为瓦努阿图与巴布亚新几内亚军队平定（S147）'),
    ('Republic of West Papua (OPM proclamation)', '西巴布亚共和国（自由巴布亚运动宣告）', 1971, 1971, MEL, 'i3', 'P01141', {},
     'The Morning Star flag raised under Dutch rule (1961) and the Free Papua Movement\'s proclamation of a republic (1 July 1971) held '
     'no territory as a state (S147)',
     '荷兰治下升起之晨星旗（1961年）与自由巴布亚运动宣告之共和国（1971年7月1日）均未以国家身份控制领土（S147）'),
    ('Raja Ampat and Onin kingdoms', '拉贾安帕特与奥宁诸王国', 1500, 1900, MEL, 'i5_v1', 'P00723', {'start_precision': 'century', 'end_precision': 'circa'},
     'Waigeo, Salawati, Misool and Waigama (Raja Ampat) and Namatota, Kaimana, Rumbati, Fatagar, Ati-Ati, Sekar and Patipi (Onin and '
     'Kowiai): small Muslim rajas of western New Guinea within the Sultanate of Tidore\'s Papuan dependencies, which conferred their '
     'titles and took tribute, then held for the Dutch through Tidore; none acted as a state on its own account (I5 V1); recorded as '
     'one row (S147)',
     '韦吉奥、萨拉瓦蒂、米苏尔、瓦伊加马（拉贾安帕特）及纳马托塔、凯马纳、伦巴蒂、法塔加尔、阿蒂阿蒂、塞卡尔、帕蒂皮（奥宁与科瓦伊）：新几内亚西部之小穆斯林拉惹，'
     '属蒂多雷苏丹国之巴布亚属地，由其授予称号并纳贡，后经蒂多雷为荷兰所控；无一以自身名义作为国家行事（I5 V1）；合为一条记录（S147）'),
    ('United Tribes of New Zealand', '新西兰联合部落', 1835, 1840, POL, 'non_polity', 'P01055', {},
     'A declaration of independence by northern chiefs (1835) with a flag acknowledged by Britain; the confederation\'s congress never '
     'met as a standing government before the Treaty of Waitangi (1840): no standing institutions acting for the members (I5 v1.12) (S147)',
     '北部酋长之独立宣言（1835年），其旗帜获英国认可；怀唐伊条约（1840年）前联盟大会从未作为常设政府召开：无代表成员行事之常设机构（I5 v1.12）（S147）'),
    ('Māori iwi and hapū', '毛利诸部落', 1300, 1840, POL, 'non_polity', 'P01055', {'start_precision': 'century'},
     'Tribes and sub-tribes under their rangatira, without offices of rule over other iwi (I1); recorded as one row (S147)',
     '各由酋长（rangatira）统领之部落与亚部落，无统治其他部落之职位（I1）；合为一条记录（S147）'),
    ('Principality of Hutt River', '赫特河公国', 1970, 2020, AUS, 'i1', 'P01049', {},
     'A Western Australian farm declared independent (1970) in a wheat-quota dispute; Australian law and taxation continued to apply '
     'and the claim was dropped in 2020: a micronation (S147)',
     '西澳大利亚一农场因小麦配额纠纷于1970年宣布独立；澳大利亚法律与税收照常适用，2020年放弃主张：微型国家（S147）'),
    ('Republic of Minerva', '密涅瓦共和国', 1972, 1972, POL, 'i3', 'P01230', {},
     'A libertarian project on the Minerva Reefs (January 1972), annexed by Tonga in June 1972: no population and under a year (S147)',
     '1972年1月于密涅瓦礁之自由意志主义计划，同年6月为汤加吞并：无人口且不足一年（S147）'),
]
for en, zh, s, e, reg, out, rel, extra, why, why_zh in ROWS:
    kw = dict(extra)
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=reg, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
