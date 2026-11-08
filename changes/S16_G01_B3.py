"""S16 — Stage 2.4, regional pass G01 East Asia, batch B3: Sui, Tang, Five Dynasties and Ten Kingdoms, Song, Liao, Jin,
Western Xia, Dali, Tibet, Goryeo, classical Japan and the steppe to the Mongol Empire (581–1270).

Spans checked against English Wikipedia (plus archontology.org for Liao's state names). Rules applied: §3.1–3.3 and
§3.3a, I2, I5, A.3/A.7. The six decisions for Xuhui are switches below, set as Xuhui decided
(see notes/sessions/2026-11-01-S16-G01-B3.md).

Run from the repo root:  python changes/S16_G01_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S16) -----------------------------------------------------------------------------------------
JAPAN_SPLIT = 701          # D2: 701 (ritsuryō state) | 710 (keep) | None (merge Yamato into Japan: not scripted)
WU_ZHOU = True             # D3: Wu Zhou 690–705 a separate polity; Tang continues in a second span (§3.3)
DEPENDENCY = 'a'           # D4: 'a' = I2 + dependency-gap rule (Goryeo gap 1270–1356, Qocho ends 1209, Eastern Liao 1219)
                           #     'c' = treat Mongol overlordship as nominal (no Goryeo gap; Qocho/Eastern Liao unchanged)
UYGHUR_END = 840           # D5: 840 | 843 | 848 (keep)
DALI = 'gap'               # D6: 'gap' = one polity, gap 1094–1096, historiographic name Later Dali | 'split'
LATER_LIAO = True          # D7: add Later Liao (1216–1219) with the rulers now listed under Eastern Liao

d = Data('.', session='S16')
W = 'enwiki'


def clone(src, *, name_en, name_zh, start, end, phase_en, phase_zh='', founder_en='', founder_zh='', reason,
          capital=None):
    """New polity carrying over the region, codes, tier, attributes and polity-level grades of `src` (to be re-rated)."""
    P = d.polity(src)
    fields = {k: P[k] for k in ('region_id', 'region2_id', 'present_day_codes', 'evidence_tier')}
    fields.update(name_en=name_en, name_zh=name_zh, founder_en=founder_en, founder_zh=founder_zh)
    rating = next(r for r in d.t['ratings'] if r['scope_id'] == src)
    ratings = {k: v for k, v in rating.items() if k not in ('scope_id', 'dur')}
    attrs = []
    for a in d.t['polity_attributes']:
        if a['polity_id'] == src:
            a2 = {k: v for k, v in a.items() if k != 'polity_id'}
            if capital and a2['attribute'] == 'capital':
                a2['value_id'] = capital
            attrs.append(a2)
    return d.add_polity(fields=fields, spans=[{'start': start, 'end': end}],
                        phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                        ratings=ratings, attributes=attrs, source=W, reason_en=reason)


# ---- R1 clarification (D1): renamings by the same regime are names, not new polities -----------------------------------
# Liao: Great Khitan / Great Liao alternation
for s, e, en, zh in ((916, 947, 'Great Khitan', '大契丹'), (947, 983, 'Great Liao', '大辽'),
                     (983, 1066, 'Great Khitan', '大契丹'), (1066, 1125, 'Great Liao', '大辽')):
    d.add_name('P00390', 'official', en, zh, start=s, end=e, source=W,
               note_en='Official state name (also dated 938 for the first change)' if s == 947 else '',
               note_zh='正式国号（首次改名亦有938年之说）' if s == 947 else '')
d.set_span('P00390', source=W, note_en='Abaoji proclaimed emperor in 916 (khagan from 907)', note_zh='916年阿保机称帝（907年即可汗位）')
# T'aebong: three official names; Later Goguryeo is the historians' name
d.set_polity('P00375', name_zh='泰封', source=W)
for s, e, en, zh in ((901, 904, 'Goryeo', '高丽'), (904, 911, 'Majin', '摩震'), (911, 918, "T'aebong", '泰封')):
    d.add_name('P00375', 'official', en, zh, start=s, end=e, source=W)
d.add_name('P00375', 'historiographic', 'Later Goguryeo', '后高句丽', source=W)
d.set_ruler('R006719', end=918, source=W, reason='Kung Ye was overthrown and killed in 918')
# Guiyi: de facto rule from Zhang Yichao's revolt (848); kingdom titles 909–914
d.set_span('P00345', start=848, source=W, note_en='Zhang Yichao expelled the Tibetans from Shazhou in 848; Tang appointment 851',
           note_zh='848年张议潮逐吐蕃据沙州；851年唐授节度使')
d.set_ruler('R006311', start=848, source=W, reason='ruled Shazhou from 848 (Tang appointment 851)')
d.add_name('P00345', 'official', 'Jinshan Kingdom of the Western Han', '西汉金山国', start=909, end=911, source=W)
d.add_name('P00345', 'official', 'Dunhuang Kingdom of the Western Han', '西汉敦煌国', start=911, end=914, source=W)
d.add_name('P00345', 'alternative', 'Guiyi Circuit', '归义军节度使', source=W)
# Min: Wang Yanzheng's state name Yin (943–945)
d.add_name('P00384', 'alternative', 'Yin', '殷', start=943, end=945, source=W,
           note_en="Wang Yanzheng's state, renamed Min after reuniting the realm", note_zh='王延政所建国号，统一后复称闽')
# Yan (Lulong): empire proclaimed 911
d.add_name('P00366', 'official', 'Yan', '燕', start=911, end=913, source=W)
d.add_name('P00366', 'alternative', 'Lulong Circuit', '卢龙节度使', start=895, end=911, source=W)
d.add_name('P00366', 'historiographic', 'Jie Yan', '桀燕', source=W)

# ---- Japan (D2) -------------------------------------------------------------------------------------------------------
if JAPAN_SPLIT == 701:
    d.set_span('P00160', end=701, source=W,
               note_en='Beginnings of the Yamato kingship (3rd century) are traditional. Ends 701: the Taihō Code and the state name Nihon mark the ritsuryō state (R1)',
               note_zh='大和王权的起始（3世纪）为传统说法。止于701年：《大宝律令》与“日本”国号标志律令国家的建立（R1）')
    d.set_span('P00303', start=701, source=W,
               note_en='Ritsuryō state from the Taihō Code (701); name Nihon presented to the Tang in 702; capital at Heijō-kyō from 710',
               note_zh='自《大宝律令》（701）起为律令国家；702年向唐通告“日本”国号；710年迁都平城京')
    d.set_ruler('R003434', end=701, source=W, reason='Monmu: reign under the Yamato kingship to 701 (A.7)')
    d.add_ruler('P00303', role='monarch', title_id='title.emperor_tianhuang', name_en='Emperor Monmu', name_zh='文武天皇',
                start=701, end=707, source=W, reason='reign from the Taihō Code (701) under the ritsuryō state (A.7)')
    d.delete_ruler('R003435', source=W, reason='Genmei 707–710 now within Japan; merged into R005476')
    d.set_ruler('R005476', start=707, source=W, reason='Genmei reigned 707–715')
    d.add_relation('P00160', 'P00303', 'succeeded_by', source=W)
d.add_name('P00303', 'historiographic', 'Nara period', '奈良时代', start=710, end=794, source=W)
d.add_name('P00303', 'historiographic', 'Heian period', '平安时代', start=794, end=1185, source=W)
d.set_ruler('R005548', end=1185, source=W, reason='clipped to the span; his cloistered rule continued into the Kamakura period')
d.add_relation('P00303', 'P00544', 'succeeded_by', source=W)

# ---- Tang and Wu Zhou (D3) -----------------------------------------------------------------------------------------------
if WU_ZHOU:
    d.add_gap('P00266', last_year=690, resume_year=705, source=W,
              reason_en='Wu Zetian proclaimed her own Zhou dynasty (690–705); Tang restored by Zhongzong in 705 (§3.3: same house, title and order; gap 15 years)',
              reason_zh='武则天建周（690—705）；705年中宗复唐（§3.3：同一皇族、国号与制度；中断15年）')
    wz = clone('P00266', name_en='Wu Zhou', name_zh='武周', start=690, end=705, phase_en='Reign of Wu Zetian', phase_zh='武则天时期',
               founder_en='Wu Zhao', founder_zh='武曌', capital='place.luoyang_luoyang',
               reason='Wu Zetian deposed Ruizong and proclaimed the Zhou dynasty (R2: another house, the Wu, with its own ancestral temple)')
    d.move_rulers(['R004811'], wz, source=W, reason='Empress regnant of Zhou 690–705')
    d.add_name(wz, 'official', 'Zhou', '周', source=W)
    d.add_relation('P00266', wz, 'succeeded_by', source=W)

# ---- Dependencies under the Mongols (D4) ---------------------------------------------------------------------------------
if DEPENDENCY == 'a':
    # Goryeo: Yuan-dependent kingdom 1270–1356 (I2); restored by Gongmin under the same house and title
    d.add_gap('P00392', last_year=1270, resume_year=1356, source=W,
              reason_en='Yuan dependency (I2): foreign relations and the choice of kings under Yuan control from the submission of 1270 to Gongmin\'s anti-Yuan reforms of 1356; same house and title continue (§3.3a dependency gap)',
              reason_zh='元朝附属期（I2）：1270年臣服至1356年恭愍王反元改革，外交与王位废立受元控制；同一王室与国号延续（§3.3a附属中断）')
    d.set_ruler('R006863', end=1270, source=W, reason='Wonjong: reign to the submission of 1270 (A.7)')
    for rid in ('R006866', 'R006867', 'R006868', 'R006869', 'R006870', 'R006871', 'R006872', 'R006873', 'R006874', 'R006875'):
        d.delete_ruler(rid, source=W, reason='king of Goryeo under Yuan dependency (1270–1356), outside the spans (§3.3a)')
    d.set_span('P00392', span_no=2, source=W,
               note_en="Restored after the Yuan dependency of 1270–1356 (§3.3a dependency gap)",
               note_zh='1270—1356年元朝附属期后复国（§3.3a附属中断）')
    d.set_ruler('R006876', start=1356, source=W, reason="Gongmin: from his 1356 anti-Yuan reforms (A.7)")
    # Qocho: Qara Khitai overlordship was nominal (I1); Mongol vassal from 1209 (I2)
    d.set_span('P00340', end=1209, certainty='disputed', source=W,
               note_en='Qara Khitai vassal 1132–1209 with its own idiqut and army (I1); ends 1209 when Barchuq submitted to Genghis Khan (Mongol vassal until c. 1335, I2)',
               note_zh='1132—1209年为西辽藩属，仍有自己的亦都护与军队（I1）；1209年巴而术归附成吉思汗而止（此后为蒙古藩属至约1335年，I2）')
    d.add_ruler('P00340', role='monarch', title_id='title.khagan', name_en='Barchuq Art Tegin', name_zh='巴而术阿而忒的斤',
                start=1206, end=1209, start_precision='circa', certainty='disputed', source=W,
                reason='idiqut who submitted to the Mongols in 1209; rulers between 1132 and him are not known',
                note_en='Title idiqut', note_zh='称亦都护')
    d.add_relation('P00340', 'P00515', 'vassal_of', start=1132, end=1209, source=W)
    # Eastern Liao: Mongol vassal after 1219
    d.set_span('P00563', end=1219, certainty='disputed', source=W, drop_phases=True,
               note_en='Mongol ally from its founding; a vassal kingdom after the defeat of Later Liao (1219), its heirs serving at the Mongol court until 1269 (I2)',
               note_zh='建国起即为蒙古盟友；1219年平定后辽后成为蒙古藩属，王嗣入侍蒙古朝廷，至1269年（I2）')
    d.set_ruler('R009356', end=1219, source=W, reason='clipped to the span (A.7)')
    for rid in ('R009362', 'R009363', 'R009364', 'R009365'):
        d.delete_ruler(rid, source=W, reason='ruler of Eastern Liao as a Mongol vassal (after 1219), outside the span (I2)')

# ---- Later Liao (D7) -------------------------------------------------------------------------------------------------------
if LATER_LIAO:
    ll = clone('P00563', name_en='Later Liao', name_zh='后辽', start=1216, end=1219, phase_en='Revolt and collapse', phase_zh='起兵与覆灭',
               founder_en='Yelü Sibu', founder_zh='耶律厮不',
               reason='Yelü Sibu broke with his brother Yelü Liuge and proclaimed his own Liao in 1216; destroyed 1219')
    d.move_rulers(['R009357', 'R009358', 'R009359', 'R009360', 'R009361'], ll, source=W,
                  reason='rulers of Later Liao, the breakaway regime, not of Eastern Liao')
    d.set_ruler('R009358', role='regent', title_id='title.regent_shezheng', source=W, reason='Yelü Qinu was regent')
    for rid in ('R009359', 'R009360', 'R009361'):
        d.set_ruler(rid, title_id='title.king_wang', source=W, reason='only Yelü Sibu used the imperial title; his successors were kings')
    d.add_relation(ll, 'P00563', 'split_from', source=W)
d.add_relation('P00563', 'P00390', 'claims_succession_of', source=W)

# ---- Uyghur Khaganate (D5) ------------------------------------------------------------------------------------------------
if UYGHUR_END != 848:
    d.set_span('P00308', end=UYGHUR_END, source=W, drop_phases=True,
               note_en='Ordu-Baliq sacked by the Kyrgyz in 840; the remnant khagans Wujie (841–846) and Enian (846–848) led refugee hosts on the Tang frontier and among the Xi and Shiwei, without territory of their own (§3.3a)',
               note_zh='840年斡耳朵八里被黠戛斯攻破；残部乌介可汗（841—846）、遏捻可汗（846—848）率部流徙于唐边及奚、室韦之间，无自有领土（§3.3a）')
    for rid in ('R005634', 'R005635'):
        d.delete_ruler(rid, source=W, reason='remnant khagan after 840, outside the span (§3.3a: no territory of his own)')

# ---- Dali (D6) ---------------------------------------------------------------------------------------------------------------
if DALI == 'gap':
    d.add_gap('P00411', last_year=1094, resume_year=1096, source=W,
              reason_en="Gao Shengtai's Dazhong regime (1094–1096); Duan Zhengchun restored the Duan house and the Dali title in 1096 (§3.3)",
              reason_zh='高昇泰建大中国（1094—1096）；1096年段正淳复段氏与大理国号（§3.3）')
    d.add_name('P00411', 'historiographic', 'Later Dali', '后理', start=1096, end=1254, source=W)
    dz = clone('P00411', name_en='Dazhong', name_zh='大中', start=1094, end=1096, phase_en='Rule of Gao Shengtai', phase_zh='高昇泰时期',
               founder_en='Gao Shengtai', founder_zh='高昇泰',
               reason='Gao Shengtai deposed Duan Zhengming and proclaimed Dazhong (R2); the gap regime is its own polity (§3.3)')
    d.add_ruler(dz, role='monarch', title_id='title.emperor', name_en='Gao Shengtai', name_zh='高昇泰', start=1094, end=1096,
                source=W, reason='founder and only ruler of Dazhong')
    d.add_relation('P00411', dz, 'succeeded_by', source=W)

# ---- Khamag Mongol ----------------------------------------------------------------------------------------------------------
d.set_span('P00522', start_precision='circa', certainty='disputed', source=W,
           note_en='Khabul Khan, first recorded khan (1120s/1130s); some scholars doubt a state of this name',
           note_zh='合不勒汗为首位见于记载的汗（12世纪20—30年代）；部分学者质疑此国的存在')
d.add_gap('P00522', last_year=1171, resume_year=1189, source=W,
          reason_en="Confederation dissolved after Yesügei's death (1171); his son Temüjin was elected khan in 1189 (§3.3: same house and title, gap 18 years)",
          reason_zh='也速该死后（1171）联盟瓦解；1189年其子铁木真被推为汗（§3.3：同一家族与称号，中断18年）')
d.set_span('P00522', span_no=2, certainty='', note_en='', note_zh='', source=W)
d.add_term('titles', id='title.chieftain', en='Chieftain', zh='首领', gender='m', source=W)
d.set_ruler('R008699', role='effective_ruler', title_id='title.chieftain', source=W,
            reason='Yesügei led the confederation without being elected khan (A.3)')
d.add_relation('P00522', 'P00561', 'succeeded_by', source=W)
d.set_ruler('R009338', role='regent', title_id='title.regent_shezheng', source=W, reason='Tolui was regent 1227–1229, not khagan')

# ---- Tibet, Ganzhou, Western Xia --------------------------------------------------------------------------------------------
d.set_polity('P00265', name_en='Tibetan Empire', source=W)
d.set_ruler('R004805', start=838, certainty='disputed', source=W,
            reason='enthroned after Ralpachen was killed in 838; reign also given as 841–842',
            note_en='Reign also given as 841–842', note_zh='在位亦作841—842年')
d.set_span('P00365', certainty='disputed', source=W,
           note_en='Ganzhou fell to the Tanguts in 1028; the last qaghan died 1032; Hexi conquest completed 1036',
           note_zh='1028年甘州为党项所陷；末代可汗1032年死；1036年西夏尽取河西')
d.add_ruler('P00365', role='monarch', title_id='title.khagan', name_en='Yaoluoge Renmei', name_zh='药罗葛仁美',
            alt_name_en='Yingyi Qaghan', alt_name_zh='英义可汗', start=911, end=924, source=W,
            reason='first ruler with known dates (Yaglakar list)')
d.add_ruler('P00365', role='monarch', title_id='title.khagan', name_en='Baoguo Qaghan', name_zh='宝国可汗',
            start=1028, end=1032, certainty='disputed', source=W, reason='last qaghan (Yaglakar list)',
            note_en='Personal name given as Yaoluoge Yasu', note_zh='名药罗葛夜苏（转写）')
d.set_ruler('R007916', start=1038, source=W,
            reason='emperor of Great Xia from 1038; his rule of the Dingnan circuit from 1032 is outside this polity (A.7)')

# ---- succession chains -------------------------------------------------------------------------------------------------------
for a, b in (('P00262', 'P00266'), ('P00266', 'P00379'), ('P00379', 'P00395'), ('P00368', 'P00395'), ('P00395', 'P00408'),
             ('P00408', 'P00414'), ('P00414', 'P00422'), ('P00422', 'P00426'), ('P00426', 'P00519'), ('P00378', 'P00410'),
             ('P00307', 'P00377'), ('P00377', 'P00399'), ('P00399', 'P00411'), ('P00375', 'P00392')):
    d.add_relation(a, b, 'succeeded_by', source=W)
d.add_relation('P00423', 'P00414', 'claims_succession_of', source=W)
d.add_lineage('Song', '宋', ['P00426', 'P00519'], source=W,
              note_en='Northern and Southern Song: same house, re-founded in the south after the Jingkang incident (R3)',
              note_zh='北宋与南宋：同一皇族，靖康之变后于南方重建（R3）')
d.add_lineage('Liao', '辽', ['P00390', 'P00515'], source=W,
              note_en='Liao and Qara Khitai (Western Liao): the Yelü house re-founded the state in Central Asia (R3)',
              note_zh='辽与西辽：耶律氏于中亚重建国家（R3）')

# ---- verified unchanged ---------------------------------------------------------------------------------------------------
for pid in ('P00262', 'P00263', 'P00298', 'P00307', 'P00315', 'P00363', 'P00366', 'P00368', 'P00376', 'P00377', 'P00378',
            'P00379', 'P00380', 'P00381', 'P00382', 'P00384', 'P00386', 'P00391', 'P00395', 'P00396', 'P00399', 'P00405',
            'P00408', 'P00410', 'P00414', 'P00416', 'P00422', 'P00423', 'P00426', 'P00472', 'P00507', 'P00519', 'P00544',
            'P00561', 'P00564', 'P00265'):
    d.set_span(pid, source=W)
d.set_span('P00262', source=W, note_en='Yang Tong held Luoyang as Sui emperor until 619 (enwiki gives 581–618)',
           note_zh='杨侗据洛阳为隋帝至619年（英文维基作581—618）')

d.save()
