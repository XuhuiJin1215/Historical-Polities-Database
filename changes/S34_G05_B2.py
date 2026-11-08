"""S34 — Stage 2.8, regional pass G05 North and East Africa, batch B2: polities starting 1–999 (21).

Aksum, the Nubian kingdoms (Nobatia, Makuria, Alodia), the Vandals and the Romano-Berber kingdoms, the early Islamic
dynasties of the Maghreb and Egypt, Shewa, Mogadishu, Kilwa and Simien. Spans checked against English Wikipedia.
Also the S33 follow-up (Xuhui): phases marking the anchor events of the Middle and New Kingdoms of Egypt.
Rules: I1, I4, I5 V1 (+ S30 Rus model), §3.3a, v1.11 end notes.
Decisions are switches below (see notes/sessions/2026-11-03-S34-G05-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S34_G05_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S34) -----------------------------------------------------------------------------------------
PRECISION = True       # D1: precision, source and notes on every B2 span
SIMIEN = 'redate'      # D2 (Xuhui: re-date; sovereignty check in B3): 'redate' = keep the ID for the documented Beta Israel
                       #     self-rule in Semien (first chronicle mention 1329 – end of autonomy 1626); the legend goes to the note;
                       #     'remove' = Kingdom of Simien excluded (I4: known only from late legend; enwiki: semi-legendary,
                       #     historicity considered unlikely by scholars); 'tierB' = keep as tier B
MAKURIA = 'rus'        # D3: 'rus' = start c. 450 (5th century); continuous through the Mamluk interventions (1276–1324: the
                       #     sultans installed princes of the house, the Rus model, S30); after the civil war of 1365 a rump
                       #     kingdom at Gebel Adda (capital lost, territory held: not a gap, §3.3a); ends c. 1500 (disputed);
                       #     'strict' = same start, ends 1276 (Mamluk-installed king, V1)
KILWA_1505 = True      # D4: Kilwa ends 1505 (Portuguese sack; Almeida installed Muhammad ibn Rukn ad-Din, V1); nominal after
MAURO_ROMAN_578 = True # D5: Mauro-Roman Kingdom ends 578 (Garmul's defeat), no overlap with its rump, the Kingdom of Altava
NOBATIA = True         # D6: Nobatia c. 400 – 7th century (annexed by Makuria by 707)
EGYPT_ANCHORS = True   # D7: S33 follow-up: Middle and New Kingdom phases start at the conventional anchor events
RELATIONS = True       # D8: succession relations among the B2 polities

d = Data('.', session='S34')
W = 'enwiki'
C, CEN, DIS = 'circa', 'century', 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def drop(ids, why):
    for rid in ids:
        d.delete_ruler(rid, source=W, reason=why)


B2 = ['P00152', 'P00210', 'P00212', 'P00222', 'P00226', 'P00248', 'P00261', 'P00283', 'P00302', 'P00309', 'P00318', 'P00320',
      'P00324', 'P00325', 'P00354', 'P00369', 'P00385', 'P00407', 'P00420', 'P00425', 'P00427']

# ---- D1 precision ----------------------------------------------------------------------------------------------------
if PRECISION:
    NOTES = {
        'P00152': ('Kingdom centred on Aksum from about the 1st century CE; ended c. 960 by the invasion of a queen remembered in '
                   'tradition as Gudit. Dates approximate', '约1世纪起以阿克苏姆为中心之王国；约960年为传说中之女王古迪特入侵而亡。年代约略'),
        'P00210': ('Gaiseric\'s Vandals held Numidia as foederati from the treaty of Hippo (435), with their own king and army (I1: '
                   'nominal suzerainty); took Carthage (439); independence recognised (442). Conquered by Belisarius (534)',
                   '盖萨里克之汪达尔人依希波条约（435年）以同盟者身份据努米底亚，自有国王与军队（I1：名义宗主权）；439年取迦太基；442年获承认独立。534年为贝利撒留所灭'),
        'P00226': ('Romano-Berber kingdom in the Aurès; ended with the death of the Kahina (c. 703)', '奥雷斯山区之罗马-柏柏尔王国；约703年卡希娜死而亡'),
        'P00248': ('Kingdom with its capital at Soba; its northern province al-Abwab broke away (13th century); ended by the Funj (c. 1500)',
                   '都索巴之王国；北部阿布瓦卜省于13世纪分离；约1500年为丰吉所灭'),
        'P00261': ('Rump of the Mauro-Roman Kingdom at Altava after Garmul\'s defeat (578); no rulers recorded until the 670s; '
                   'conquered by the Umayyads (c. 708)', '加尔穆尔败亡（578年）后毛里-罗马王国于阿尔塔瓦之残余；670年代前统治者无考；约708年为倭马亚所灭'),
        'P00324': ('After the Fatimid-allied Miknasa took Fez (917–927) the Idrisids held the Rif from Hajar an-Nasr: territory held, not '
                   'a gap (§3.3a). Ended by the Umayyads of Córdoba (974); Hasan ibn Kannun\'s return in 985 lasted months',
                   '法蒂玛之盟友米克纳萨占菲斯（917—927年）后，伊德里斯家族以哈贾尔纳斯尔据里夫：据有领土，不构成中断（§3.3a）。974年为科尔多瓦倭马亚所灭；985年哈桑·本·坎农复归仅数月'),
        'P00354': ('Ahmad ibn Tulun, sent as deputy governor (868), made himself autonomous (control of revenue 872, Syria 878) under '
                   'nominal Abbasid suzerainty (I1); the Abbasids reconquered Egypt (905)',
                   '艾哈迈德·伊本·图伦以副总督身份赴任（868年），在阿拔斯名义宗主下自主（872年掌财政，878年取叙利亚）（I1）；905年阿拔斯收复埃及'),
        'P00407': ('Muhammad ibn Tughj al-Ikhshid, governor from 935, ruled Egypt autonomously under nominal Abbasid suzerainty; '
                   'conquered by the Fatimids (969)', '穆罕默德·伊本·图格吉·伊赫什德自935年为总督，在阿拔斯名义宗主下自主统治埃及；969年为法蒂玛所灭'),
        'P00420': ('Rulers known only sporadically (Abu Bakr, visited by Ibn Battuta in 1331); later under Ajuran influence. Dates approximate',
                   '统治者仅零星可考（1331年伊本·白图泰所见之阿布·伯克尔）；后受阿居兰影响。年代约略'),
        'P00369': ('Makhzumi sultanate in Shewa; conquered by Ifat (c. 1285)', '舍瓦之马赫祖米苏丹国；约1285年为伊法特所灭'),
    }
    CIRCA_START = {'P00152', 'P00226', 'P00248', 'P00302', 'P00309', 'P00369', 'P00420', 'P00425'}
    CIRCA_END = {'P00152', 'P00226', 'P00248', 'P00261', 'P00369', 'P00420'}
    for pid in B2:
        if pid in ('P00427', 'P00283', 'P00212', 'P00222', 'P00425'):
            continue                                                   # handled below
        kw = {}
        if pid in CIRCA_START:
            kw['start_precision'] = C
        if pid in CIRCA_END:
            kw['end_precision'] = C
        if pid in NOTES:
            kw['note_en'], kw['note_zh'] = NOTES[pid]
        span(pid, **kw)

# ---- D2 Simien -------------------------------------------------------------------------------------------------------
if SIMIEN == 'remove':
    d.remove_polity('P00427', source=W,
                    reason_en='fails I4: a Beta Israel kingdom known only from late legend; no evidence of a unified state '
                              '(enwiki: semi-legendary; historicity considered unlikely by scholars)',
                    reason_zh='不符I4：仅见于晚出传说之贝塔以色列王国，无统一国家之证据（英文维基：半传说性，学界多认为不可信）')
    pl = next((r for r in d.t['vocab/places'] if r['id'] == 'place.amba_yehouda'), None)
    if pl and not any(a['value_id'] == 'place.amba_yehouda' for a in d.t['polity_attributes']):
        d.t['vocab/places'].remove(pl); d._touch('vocab/places')
        d._note('delete_row', 'place.amba_yehouda', 'places: capital of the removed Kingdom of Simien, no longer used', W)
elif SIMIEN == 'redate':
    span('P00427', start=1329, end=1626, start_precision=C, certainty=DIS, drop_phases=True,
         note_en='Beta Israel self-rule in the Semien Mountains, documented from the chronicle of Amda Seyon (campaign of 1329) to its end '
                 'under Susenyos I (campaign against the last capital in the Sägänät valley, 1626). Earlier periods (a kingdom from the 4th '
                 'century; Queen Gudit, c. 960) are Beta Israel tradition without supporting evidence (enwiki: historicity unlikely); the '
                 'queen who devastated Aksum c. 960 is not securely linked to the Beta Israel. Re-dated in S34 (I4); whether it was '
                 'sovereign or a vassal of Ethiopia (I5 V1–V3) is checked in G05 B3',
         note_zh='塞米恩山区之贝塔以色列自治，自阿姆达·塞永编年史（1329年征讨）至苏森约斯一世时终结（1626年进攻其末都塞格内特谷地）。'
                 '更早时期（4世纪立国之说；约960年之女王古迪特）为贝塔以色列传说，无佐证（英文维基：可信度低）；约960年蹂躏阿克苏姆之女王与贝塔以色列之关联并不确定。'
                 'S34重新定年（I4）；其为主权国家抑或埃塞俄比亚附庸（I5 V1–V3）于G05 B3核查')
    d.delete_ruler('R007251', source=W, reason='Gudit (c. 960–1000): legendary queen of Simien, outside the re-dated span')
    ph = d.phases('P00427')[0]['phase_id']
    d.set_phase(ph, source=W, reason='re-dated polity (S34)', name_en='Beta Israel self-rule in Semien', name_zh='塞米恩之贝塔以色列自治',
                note_en='Wars with the Ethiopian emperors (Yeshaq, Sarsa Dengel, Susenyos); rulers to be added in B3',
                note_zh='与埃塞俄比亚诸帝（耶沙克、萨尔萨·丹格尔、苏森约斯）交战；统治者于B3补录')
    d.add_name('P00427', 'alternative', 'Kingdom of Beta Israel', '贝塔以色列王国', source=W)
    d.add_name('P00427', 'historiographic', 'Kingdom of the Gideonites', '基甸王国', source=W, note_en='name in Beta Israel tradition',
               note_zh='贝塔以色列传统中之称谓')
else:
    d.set_polity('P00427', evidence_tier='B', source=W)
    span('P00427', start_precision=C, end_precision=C, certainty=DIS)

# ---- D3 Makuria ------------------------------------------------------------------------------------------------------
MK_START = ('Nubian kingdom with its capital at Dongola (founded c. 500), formed in the 5th century after the fall of Kush; '
            'first known king Qalidurut, who concluded the Baqt with the Arabs (652). Annexed Nobatia in the 7th century',
            '都栋古拉（约500年建）之努比亚王国，库施衰亡后形成于5世纪；首位可考之王卡利杜鲁特与阿拉伯人订立《巴克特》（652年）。7世纪兼并诺巴提亚')
if MAKURIA == 'rus':
    span('P00283', start=450, start_precision=CEN, end=1500, end_precision=C, certainty=DIS,
         note_en=MK_START[0] + '. From 1276 the Mamluk sultans repeatedly installed or removed kings, but always princes of the house '
                               '(Shakanda, Barshanbu, Kanz ad-Dawla through the female line), and the kingdom kept its own administration: '
                               'the Rus model (S30), so no break. After the civil war of 1365 the court moved to Gebel Adda and the rump '
                               'kingdom (Dotawo) held Lower Nubia (capital lost, territory held: not a gap, §3.3a); last known king Joel '
                               '(fl. 1463–1484), perhaps Queen Gaua (c. 1520). Ends c. 1500; Dongola under the Funj by then',
         note_zh=MK_START[1] + '。1276年起马穆鲁克苏丹屡次废立国王，然所立皆王室成员（沙坎达、巴尔尚布、经母系之坎兹·道拉），王国保有自身行政：'
                               '依罗斯模式（S30），不构成中断。1365年内战后朝廷迁至盖贝勒阿达，残存王国（多塔沃）据下努比亚（失都而据地，不构成中断，§3.3a）；'
                               '末位可考之王约埃尔（约1463—1484年在位），或有女王高娃（约1520年）。约1500年止；时栋古拉已归丰吉')
    d.add_ruler('P00283', role='monarch', title_id='title.king', name_en='Joel', name_zh='约埃尔', start=1463, end=1484,
                start_precision=C, end_precision=C, note_en='King of Dotawo at Gebel Adda; attested 1463 and 1484',
                note_zh='盖贝勒阿达之多塔沃王；见于1463年与1484年', source=W, reason='last known king (enwiki)')
else:
    span('P00283', start=450, start_precision=CEN, end=1276, drop_phases=True,
         note_en=MK_START[0] + '. Ends 1276, when the Mamluks installed Shakanda and garrisoned Dongola (V1). Nominally continued '
                               'under Mamluk-installed kings, and as the rump kingdom of Dotawo until c. 1500',
         note_zh=MK_START[1] + '。1276年马穆鲁克立沙坎达并驻军栋古拉而止（V1）。名义上延续于马穆鲁克所立诸王，并以多塔沃残存王国延续至约1500年')
    drop([r['ruler_id'] for r in d.rulers('P00283') if int(r['start']) >= 1276], 'after the end (V1)')

# ---- D4 Kilwa --------------------------------------------------------------------------------------------------------
KIL = ('Founded by Ali ibn al-Hasan, of Shirazi tradition (traditionally 957); Mahdali dynasty from 1277. Vasco da Gama imposed '
       'tribute (1502), which did not end it (I5)', '由设拉子传统之阿里·本·哈桑所建（传统定为957年）；1277年起马赫达利王朝。1502年瓦斯科·达伽马强征贡赋，不终结政体（I5）')
if KILWA_1505:
    span('P00425', end=1505, start_precision=C,
         note_en=KIL[0] + '. Ends 1505, when Francisco de Almeida sacked Kilwa, built a fort and installed Muhammad ibn Rukn ad-Din (V1). '
                          'Nominally continued under Portuguese-installed sultans; the fort was abandoned in 1512 and a reduced town-state '
                          'survived under Portuguese and later Omani overlordship (not recorded)',
         note_zh=KIL[1] + '。1505年阿尔梅达攻掠基尔瓦、筑堡并立穆罕默德·本·鲁肯丁而止（V1）。名义上延续于葡萄牙所立诸苏丹；1512年弃堡，其后缩小之城邦在葡萄牙及阿曼宗主下延续（未录）')
    drop(['R007240', 'R007241'], 'Portuguese-installed sultans after 1505 (V1)')
else:
    span('P00425', start_precision=C, note_en=KIL[0], note_zh=KIL[1])

# ---- D5 Mauro-Roman Kingdom ------------------------------------------------------------------------------------------
if MAURO_ROMAN_578:
    span('P00222', end=578, start_precision=C,
         note_en='Romano-Berber kingdom in Mauretania Caesariensis, independent of Rome since the Vandal invasion (429); Masuna styled '
                 'himself king of the Moors and Romans at Altava (508). Garmul\'s defeat by the Byzantines (578) broke it up; the Kingdom '
                 'of Altava continued as its rump (a smaller successor state, R3)',
         note_zh='毛里塔尼亚凯撒利亚之罗马-柏柏尔王国，自汪达尔入侵（429年）脱离罗马；马苏纳于阿尔塔瓦自称摩尔人与罗马人之王（508年）。578年加尔穆尔为拜占庭所败而瓦解；'
                 '阿尔塔瓦王国为其残余（较小之继承国，R3）')

# ---- D6 Nobatia ------------------------------------------------------------------------------------------------------
if NOBATIA:
    span('P00212', start=400, start_precision=C, end_precision=CEN,
         note_en='Kingdom in Lower Nubia with its capital at Faras; defeated the Blemmyes (King Silko); Christian from 543. Annexed by '
                 'Makuria in the 7th century (by 707), circumstances unknown; remained an eparchy within Makuria',
         note_zh='下努比亚之王国，都法拉斯；击败布莱米人（西尔科王）；543年改宗基督教。7世纪（707年前）为马库里亚兼并，详情不明；在马库里亚内为总督辖区')

# ---- D7 Egypt: anchor phases (S33 follow-up) -------------------------------------------------------------------------
if EGYPT_ANCHORS:
    d.set_phase('P00010-04', source=W, reason='S33 follow-up (Xuhui): phase ends at the conventional start of the Middle Kingdom',
                name_en='Theban Kingdom (Eleventh Dynasty)', name_zh='底比斯王国（第十一王朝）', end=-2055,
                note_en='The Intef kings of Thebes held Upper Egypt against the Herakleopolitan kings; Mentuhotep II succeeded c. 2060',
                note_zh='底比斯之因特夫诸王据上埃及与赫拉克利奥波利斯诸王相抗；约前2060年孟图霍特普二世继位')
    d.set_phase('P00010-01', source=W, reason='S33 follow-up (Xuhui): conventional start of the Middle Kingdom',
                name_en='Reunification and Early Middle Kingdom', name_zh='重新统一与中王国前期', start=-2054,
                note_en='Mentuhotep II\'s reunification of Egypt (c. 2055; some date it c. 2040) is the conventional start of the Middle '
                        'Kingdom; Twelfth Dynasty from Amenemhat I (c. 1991)',
                note_zh='孟图霍特普二世统一埃及（约前2055年，或定为约前2040年）为中王国之通行起点；阿蒙涅姆赫特一世（约前1991年）起为第十二王朝')
    d.set_phase('P00022-04', source=W, reason='S33 follow-up (Xuhui): phase ends at the conventional start of the New Kingdom',
                name_en='Theban Kingdom (Seventeenth Dynasty)', name_zh='底比斯王国（第十七王朝）',
                note_en='The Theban kings fought the Hyksos (Seqenenre Tao, Kamose); Ahmose I took Avaris and expelled them (c. 1550)',
                note_zh='底比斯诸王与希克索斯作战（塞格嫩拉·陶、卡摩斯）；约前1550年雅赫摩斯一世攻取阿瓦里斯并驱逐之')
    d.set_phase('P00022-01', source=W, reason='S33 follow-up (Xuhui): conventional start of the New Kingdom',
                name_en='Reunification and Early New Kingdom', name_zh='重新统一与新王国前期',
                note_en='The expulsion of the Hyksos and the reunification of Egypt (c. 1550; radiocarbon 1570–1544) are the conventional '
                        'start of the New Kingdom; Eighteenth Dynasty consolidation and expansion',
                note_zh='驱逐希克索斯、重新统一埃及（约前1550年；放射性碳测年前1570—1544年）为新王国之通行起点；第十八王朝之巩固与扩张')

# ---- D8 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    d.add_relation('P00222', 'P00261', 'succeeded_by', start=578, source=W, note_en='rump state at Altava', note_zh='阿尔塔瓦之残余国家')
    d.add_relation('P00212', 'P00283', 'merged_into', source=W, note_en='annexed by Makuria in the 7th century', note_zh='7世纪为马库里亚兼并')
    for a, b, y in (('P00354', 'P00407', ''), ('P00325', 'P00385', 909)):
        d.add_relation(a, b, 'succeeded_by', start=y, source=W)

d.save()
