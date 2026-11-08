"""S44 — Stage 2.10, regional pass G07 South Europe, batch B2: polities starting 1000–1299 (39).

The taifas, the Christian Iberian kingdoms (Aragon, Castile, Portugal, the Crowns of Aragon and Castile, Majorca), the
Emirate of Granada; the Sardinian judicates; the Italian communes and maritime republics (Pisa, Genoa, Florence, Siena,
Lucca, Noli, Ancona, San Marino); Norman and later Sicily, Angevin Naples; Serbia, Bosnia, Arbanon, Syrmia, the Second
Bulgarian Empire; Țara Litua; Andorra. Spans checked against English Wikipedia.
Rules: proposed standards v1.15 (personal unions), v1.7 (title changes), R1, R2, §3.3/§3.3a (gaps), I2, I5.
Decisions are switches below (see notes/sessions/2026-11-06-S44-G07-B2.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S44_G07_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S44) -----------------------------------------------------------------------------------------
NOTES = True            # D1: source and note on every B2 span; names; small fixes (Gallura 1288, Majorca kingdom gap)
UNIONS = 'continue'     # D2: proposed standards v1.15, personal unions. 'continue' = a realm sharing its monarch stays its
                        #     own polity until formal union, incorporation, external conquest or I2: Portugal one polity
                        #     to 1910 (Iberian Union a phase, P00834 merged), Sicily continues to 1713, Crown of Aragon ends
                        #     1516 with Castile. 'status_quo' = Portugal split 1580/1640, Sicily ends 1410, Aragon ends 1479
PORTUGAL_START = 1128   # D3: 1128 = São Mamede, Afonso Henriques's own rule (royal title 1139 = v1.7); 1139 = keep
SICILY_1266 = True      # D4: Charles of Anjou's conquest (1266, R2) → gap 1266–1282 in Sicily (Peter III restored the
                        #     Hohenstaufen line through Constance), Angevin Naples from 1266. False = keep 1282
TITLES = True           # D5: title elevations are not new polities (v1.7): Grand Principality + Kingdom of Serbia (1217);
                        #     Banate + Kingdom of Bosnia (1377). The County → Kingdom of Sicily (1130) stays split (R1:
                        #     union with Apulia and Capua). False = keep the Serbian and Bosnian splits
BOSNIA = True           # D6: Bosnia from Kulin (1180; Borić was a Hungarian-appointed ban), gap 1299–1322 (Šubić lords)
BULGARIA_END = 1396     # D7: 1396 = fall of Vidin (enwiki infobox); 1422 = Constantine II (disputed)
TAIFAS = True           # D8: Badajoz ends 1094; Valencia second span 1075–1086 (same Amirid family); Majorca: taifa
                        #     1076–1115, the Banu Ghaniya emirate 1147–1203 a new polity
GENOA_GAPS = True       # D9: foreign lordships are gaps (Visconti 1353–1356, France 1396–1413, Milan 1421–1436, France
                        #     1458–1461, Sforza 1463–1477, Milan/France 1488–1512, France 1515–1522); False = phases
PISA_END = 1399         # D10: 1399 = Gherardo Appiani sold Pisa to Gian Galeazzo Visconti; 1406 = Florentine conquest
LUCCA = 'split'         # D11: 'split' = commune 1160–1328 and Republic of Lucca 1369–1799 (foreign lords and Pisan rule
                        #      1328–1369 exceed 25 years, §3.3); 'keep' = one polity 1160–1805
SIENA_END = 1559        # D12: 1559 = the republic at Montalcino (capital lost, territory held); 1555 = fall of Siena
NOLI = 'keep'           # D13: 'keep' = an alliance between equals (enwiki: documents show no submission), disputed;
                        #      'end1202' = Genoese protectorate from 1202 (I2)
RELATIONS = True        # D14: unions, successions, vassalage

d = Data('.', session='S44')
W = 'enwiki'
DIS = 'disputed'
C = 'circa'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def last(pid):
    return int(d.spans(pid)[-1]['span_no'])


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def fold(keep, others, why_en, why_zh):
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


def trim_before(pid, year, reason):
    for r in list(d.rulers(pid)):
        s, e = int(r['start']), int(r['end'] or 9999)
        if e < year or (e == year and s < year):
            d.delete_ruler(r['ruler_id'], reason=reason, source=W)
        elif s < year < e:
            d.set_ruler(r['ruler_id'], start=year, source=W, reason=reason)


def trim_after(pid, year, reason):
    for r in list(d.rulers(pid)):
        s, e = int(r['start']), int(r['end'] or 9999)
        if s >= year and e > year:
            d.delete_ruler(r['ruler_id'], reason=reason, source=W)
        elif s < year < e:
            d.set_ruler(r['ruler_id'], end=year, source=W, reason=reason)


def king(pid, en, zh, a, b, reason, title='title.king', **kw):
    d.add_ruler(pid, role='monarch', title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=reason, **kw)


B2 = ['P00441', 'P00446', 'P00448', 'P00449', 'P00450', 'P00452', 'P00453', 'P00456', 'P00458', 'P00459', 'P00461', 'P00466',
      'P00469', 'P00470', 'P00484', 'P00486', 'P00489', 'P00497', 'P00502', 'P00509', 'P00517', 'P00521', 'P00528', 'P00533',
      'P00538', 'P00539', 'P00545', 'P00547', 'P00549', 'P00551', 'P00567', 'P00579', 'P00580', 'P00588', 'P00605', 'P00606',
      'P00608', 'P00609', 'P00615']
NEW = {}

# ---- D2 personal unions (proposed v1.15) -----------------------------------------------------------------------------
if UNIONS == 'continue':
    # Portugal: the Iberian Union is a phase
    span('P00528', end=1640)
    for en, zh, alt_en, alt_zh, a, b in (('Philip I', '腓力一世', 'Philip II of Spain', '西班牙腓力二世', 1581, 1598),
                                        ('Philip II', '腓力二世', 'Philip III of Spain', '西班牙腓力三世', 1598, 1621),
                                        ('Philip III', '腓力三世', 'Philip IV of Spain', '西班牙腓力四世', 1621, 1640)):
        king('P00528', en, zh, a, b, 'Philippine dynasty, personal union with Spain (v1.15)', alt_name_en=alt_en, alt_name_zh=alt_zh)
    fold('P00528', ['P00834'], 'the Iberian Union (1580–1640) was a personal union; Portugal remained a separate kingdom (v1.15)',
         '伊比利亚联盟（1580—1640年）为共主邦联，葡萄牙仍为独立王国（v1.15）')
    d.set_polity('P00528', qualifier_en='', qualifier_zh='', source=W)
    # Sicily: continues in personal union with Aragon and Spain until the Treaty of Utrecht
    span('P00521', last('P00521'), end=1713)
    for en, zh, a, b, note in (('Ferdinand I', '斐迪南一世', 1412, 1416, 'King of Aragon'), ('Alfonso V', '阿方索五世', 1416, 1458, 'King of Aragon'),
                               ('John II', '胡安二世', 1458, 1479, 'King of Aragon'), ('Ferdinand II', '斐迪南二世', 1479, 1516, 'King of Aragon'),
                               ('Joanna', '胡安娜', 1516, 1555, 'Queen of Castile and Aragon'), ('Charles V', '查理五世', 1516, 1556, 'King of Spain'),
                               ('Philip II', '腓力二世', 1556, 1598, 'King of Spain'), ('Philip III', '腓力三世', 1598, 1621, 'King of Spain'),
                               ('Philip IV', '腓力四世', 1621, 1665, 'King of Spain'), ('Charles II', '卡洛斯二世', 1665, 1700, 'King of Spain'),
                               ('Philip V', '腓力五世', 1700, 1713, 'King of Spain')):
        king('P00521', en, zh, a, b, f'{note}; ruled Sicily through viceroys (v1.15)', note_en=f'{note}, reigning in Sicily through viceroys',
             note_zh='经总督统治西西里')
    # Crown of Aragon: to 1516, with Castile
    span('P00539', end=1516)
    king('P00539', 'Ferdinand II', '斐迪南二世', 1479, 1516, 'King of Aragon until his death (1516)', alt_name_en='Ferdinand the Catholic',
         alt_name_zh='天主教徒斐迪南')
if PORTUGAL_START != 1139:
    span('P00528', start=PORTUGAL_START)
    d.set_ruler(rid('P00528', 'Afonso I', 1139), start=PORTUGAL_START, source=W,
                reason='ruled Portugal from São Mamede (1128) as count/dux; king from 1139', note_en='Count (dux) from 1128, king from 1139',
                note_zh='1128年起为伯爵（公），1139年称王')

# ---- D4 Sicily 1266–1282, Angevin Naples -----------------------------------------------------------------------------
if SICILY_1266:
    d.delete_ruler(rid('P00521', 'Charles I', 1266), reason='Angevin king: listed under the Kingdom of Naples (Anjou) from 1266', source=W)
    d.add_gap('P00521', last_year=1266, resume_year=1282, source=W,
              reason_en="Charles of Anjou's conquest (1266); Peter III restored the Hohenstaufen line through Constance (1282)")
    span('P00609', start=1266)
    d.set_ruler(rid('P00609', 'Charles I', 1282), start=1266, source=W, reason='King of Sicily from the conquest (1266), of the mainland only after 1282')

# ---- D5/D6 Serbia, Bosnia --------------------------------------------------------------------------------------------
span('P00497', start_precision=C)
if BOSNIA:
    span('P00533', start=1180)
    trim_before('P00533', 1180, 'Borić was a ban appointed by the Hungarian king (I5 V1)')
    for nm, a in (('Paul Šubić', 1299), ('Mladen I Šubić', 1302), ('Mladen II Šubić', 1304)):
        d.delete_ruler(rid('P00533', nm, a), reason='Šubić lords of Bosnia during the gap 1299–1322', source=W)
    d.add_gap('P00533', last_year=1299, resume_year=1322, source=W, reason_en='Šubić lordship over Bosnia (1299–1322)')
    d.set_ruler(rid('P00533', 'Stephen I', 1287), end=1299, source=W, reason='displaced by Mladen I Šubić from 1299')
    d.set_polity('P00533', founder_en='Kulin', founder_zh='库林', source=W)
if TITLES:
    fold('P00497', ['P00567'], "Stefan Nemanjić's coronation (1217): a change of the ruler's title by the same regime (v1.7)",
         '斯特凡·奈马尼奇加冕（1217年）：同一政权之君主称号变更（v1.7）')
    d.set_polity('P00497', name_en='Kingdom of Serbia', name_zh='塞尔维亚王国', qualifier_en='Medieval', qualifier_zh='中世纪', source=W)
    fold('P00533', ['P00673'], "Tvrtko I's coronation (1377): a change of the ruler's title by the same regime (v1.7)",
         '特夫尔特科一世加冕（1377年）：同一政权之君主称号变更（v1.7）')
    d.set_polity('P00533', name_en='Kingdom of Bosnia', name_zh='波斯尼亚王国', source=W)

# ---- D7 Bulgaria -----------------------------------------------------------------------------------------------------
if BULGARIA_END != 1422:
    span('P00545', end=BULGARIA_END)
    trim_after('P00545', BULGARIA_END, "Constantine II's rule after the fall of Vidin is disputed")

# ---- D8 taifas -------------------------------------------------------------------------------------------------------
if TAIFAS:
    span('P00446', end=1094, drop_phases=True)
    trim_after('P00446', 1094, 'second taifa of Badajoz (1144–1150), a separate polity (Stage 7)')
    d.add_span('P00448', start=1075, end=1086, source=W,
               phase={'name_en': 'Amirid Restoration', 'note_en': 'Abu Bakr ibn Abd al-Aziz and his son Uthman ruled Valencia again'})
    king('P00448', 'Abu Bakr ibn Abd al-Aziz', '阿布·伯克尔·伊本·阿卜杜勒-阿齐兹', 1075, 1085, 'Amirid ruler after Toledo\'s rule (enwiki)', title='title.emir')
    king('P00448', 'Uthman ibn Abu Bakr', '奥斯曼·伊本·阿布·伯克尔', 1085, 1086, 'deposed when Alfonso VI installed al-Qadir (1086)', title='title.emir')
    # Majorca
    for nm, a in (('Mujahid al-Amiri', 1018), ('Ali Iqbal al-Dawla', 1041)):
        d.delete_ruler(rid('P00456', nm, a), reason='rulers of Dénia, which held Majorca until 1076 (listed under Dénia)', source=W)
    span('P00456', start=1076)
    d.set_polity('P00456', founder_en='Ibn Aglab al-Murtada', founder_zh='伊本·阿格拉布·穆尔塔达', source=W)
    d.delete_ruler(rid('P00456', 'Abu al-Rabi Sulayman', 1114), reason='Almoravid period after the Pisan–Catalan expedition', source=W)
    d.add_gap('P00456', last_year=1115, resume_year=1147, source=W, reason_en='Almoravid rule (1115/1116–1147)')
    d.set_ruler(rid('P00456', 'Muhammad I ibn Ghaniya', 1126), start=1147, source=W,
                reason='Almoravid governor from 1126; ruled independently after the fall of Marrakesh (1147)')
    nbg = d.split('P00456', 1147, new={'name_en': 'Banu Ghaniya Emirate', 'name_zh': '巴努加尼亚埃米尔国',
                                       'founder_en': 'Muhammad I ibn Ghaniya', 'founder_zh': '穆罕默德一世·伊本·加尼亚'},
                  link='', source=W, reason_en='the Almoravid Banu Ghaniya ruled Majorca on their own after 1147 (a different house, §3.3)',
                  reason_zh='1147年后穆拉比特王朝之巴努加尼亚家族自主统治马略卡（不同家族，§3.3）')
    NEW['BG'] = nbg
    span('P00456', end=1115)

# ---- D9 Genoa --------------------------------------------------------------------------------------------------------
GENOA = ((1353, 1356, 'lordship of the Visconti of Milan'), (1396, 1413, 'French lordship, then the Marquis of Montferrat'),
         (1421, 1436, 'lordship of Filippo Maria Visconti'), (1458, 1461, 'French lordship'), (1463, 1477, 'Sforza lordship'),
         (1488, 1512, 'Sforza, then French rule; Paolo da Novi\'s popular dogeship of 1507 lasted months'), (1515, 1522, 'French rule'))
if GENOA_GAPS:
    d.delete_ruler(rid('P00502', 'Paolo da Novi', 1507), reason='doge for some months in 1507, inside the gap 1488–1512 (§3.3a)', source=W)
    for a, b, why in GENOA:
        d.add_gap('P00502', last_year=a, resume_year=b, source=W, reason_en=why)

# ---- D10–D13 Pisa, Lucca, Siena, Noli --------------------------------------------------------------------------------
span('P00441', start_precision=C)
if PISA_END != 1406:
    span('P00441', end=PISA_END)
    trim_after('P00441', PISA_END, 'Visconti lords after the sale of Pisa (1399)')
if LUCCA == 'split':
    d.add_gap('P00538', last_year=1328, resume_year=1369, source=W, reason_en='foreign lords (1328–1342) and Pisan rule (1342–1369)')
    nl = d.split('P00538', 1369, new={'name_en': 'Republic of Lucca', 'name_zh': '卢卡共和国', 'founder_en': '', 'founder_zh': ''},
                 old={'qualifier_en': 'Commune', 'qualifier_zh': '公社'}, link='', source=W,
                 reason_en='self-rule restored after 41 years of foreign lordship and Pisan rule: more than 25 years (§3.3)',
                 reason_zh='历41年外来领主与比萨统治后恢复自治：逾25年（§3.3）')
    NEW['LU'] = nl
    span(nl, end=1799)
else:
    span('P00538', end=1799)
if SIENA_END != 1555:
    span('P00517', end=SIENA_END)
if NOLI == 'end1202':
    span('P00549', end=1202, drop_phases=True)
else:
    span('P00549', certainty=DIS)

# ---- D1 small fixes --------------------------------------------------------------------------------------------------
if NOTES:
    span('P00459', end=1288)
    d.set_ruler(rid('P00459', 'Nino Visconti', 1275), end=1288, source=W, reason='driven out by Pisa (1288); titular judge until 1296')
    d.add_gap('P00605', last_year=1286, resume_year=1295, source=W, reason_en='Aragonese occupation (1286–1295), ended by the Treaty of Anagni')
    for pid in ('P00458', 'P00459', 'P00466', 'P00484'):
        span(pid, start_precision=C)

# ---- notes -----------------------------------------------------------------------------------------------------------
CONT = UNIONS == 'continue'
NB_ = NEW.get('BG'); NL = NEW.get('LU')
N = {
    'P00441': [(('Commune of Pisa, counted from c. 1000 (consuls attested from 1085). The Appiani lordship (1392–1399) is a phase. ' +
                 ('Ends when Gherardo Appiani sold Pisa to Gian Galeazzo Visconti (1399); Visconti rule and the revolt against the '
                  'Florentine purchase ended with Florence\'s conquest (1406)' if PISA_END == 1399 else
                  'The Visconti lordship (1399–1405) is a phase; ends with the Florentine conquest (1406)')),
                ('比萨公社，约1000年起算（1085年起有执政官记载）。阿皮亚尼家族统治（1392—1399年）为阶段。' +
                 ('1399年杰拉尔多·阿皮亚尼将比萨售予吉安·加莱亚佐·维斯孔蒂而止；维斯孔蒂统治及反抗佛罗伦萨购城之起义至1406年佛罗伦萨征服而终'
                  if PISA_END == 1399 else '维斯孔蒂统治（1399—1405年）为阶段；1406年佛罗伦萨征服而止')))],
    'P00446': [('Taifa of Badajoz, founded by the Saqlabi Sabur (1009); the Aftasids ruled from 1022. Ends with the Almoravid conquest '
                '(1094); the second taifa of Badajoz (1144–1150) is a separate polity (Stage 7)' if TAIFAS else
                'Taifa of Badajoz from 1009; Almoravid rule 1094–1144',
                '巴达霍斯泰法，萨卡利巴人萨布尔所建（1009年）；1022年起阿夫塔斯家族统治。1094年穆拉比特王朝征服而止；第二次巴达霍斯泰法'
                '（1144—1150年）另为一政体（第7阶段）' if TAIFAS else '巴达霍斯泰法，1009年起')],
    'P00448': [('Taifa of Valencia under Saqlabi rulers (1010) and from 1021 the Amirid Abd al-Aziz, grandson of al-Mansur. Ends when '
                'al-Mamun of Toledo seized Valencia (1065)', '巴伦西亚泰法，先由萨卡利巴人统治（1010年），1021年起为曼苏尔之孙、阿米尔家族之阿卜杜勒-阿齐兹。'
                '1065年托莱多之马蒙夺取巴伦西亚而止')] +
               ([('After a gap (1065–1075: ruled by Toledo), Abu Bakr ibn Abd al-Aziz, of the Amirid family and Toledo\'s governor, '
                  'declared Valencia independent again (1075). Ends when Alfonso VI installed the deposed al-Qadir of Toledo (1086, R2); '
                  'El Cid\'s Valencia (1094–1102) and the later taifas are separate polities (Stage 7)',
                  '经中断（1065—1075年：归托莱多统治）后，阿米尔家族、托莱多所任总督之阿布·伯克尔·伊本·阿卜杜勒-阿齐兹再度宣布巴伦西亚独立'
                  '（1075年）。1086年阿方索六世扶立被废之托莱多统治者卡迪尔而止（R2）；熙德之巴伦西亚（1094—1102年）及其后诸泰法另为政体（第7阶段）')]
                if TAIFAS else []),
    'P00449': [('Taifa of Dénia, founded by the Amirid client Mujahid (1010), who also took the Balearic Islands. Ends with the conquest '
                'by al-Muqtadir of Zaragoza (1076)', '德尼亚泰法，阿米尔家族之附从穆贾希德所建（1010年），兼取巴利阿里群岛。1076年为萨拉戈萨之'
                '穆克塔迪尔所征服而止')],
    'P00450': [('Taifa of Almería, held by Amirid clients (1010/1014); under Abd al-Aziz of Valencia (1038–1041/1044) and then the '
                'Sumadihids. Ends with the Almoravid conquest (1091)', '阿尔梅里亚泰法，由阿米尔家族附从据有（1010/1014年）；曾归巴伦西亚之阿卜杜勒-'
                '阿齐兹（1038—1041/1044年），继为苏马迪赫家族。1091年穆拉比特王朝征服而止')],
    'P00452': [('Zirid taifa of Granada, founded by Zawi ibn Ziri (1013). Ends when the Almoravids deposed Abdallah ibn Buluggin (1090)',
                '格拉纳达齐里王朝泰法，扎维·伊本·齐里所建（1013年）。1090年穆拉比特王朝废阿卜杜拉·伊本·布卢金而止')],
    'P00453': [('Taifa of Zaragoza, under the Tujibids (1013/1018) and from 1039 the Banu Hud, who took power from within (R2 v1.11). Ends '
                'when the Almoravids took Zaragoza (1110); Imad al-Dawla kept only the fortress of Rueda under Christian protection',
                '萨拉戈萨泰法，先为图吉布家族（1013/1018年），1039年起为胡德家族，由内部夺权（R2 v1.11）。1110年穆拉比特王朝攻取萨拉戈萨而止；'
                '伊马德·道莱仅在基督徒庇护下保有鲁埃达要塞')],
    'P00456': [(('Taifa of Majorca: the Balearic Islands belonged to Dénia until its fall, when the governor al-Murtada ruled them on his '
                 'own (1076). Ends with the Pisan–Catalan expedition and the Almoravid conquest (1115); the Banu Ghaniya emirate '
                 '(1147–1203) is recorded separately') if TAIFAS else 'Taifa of Majorca from 1018 (under Dénia until 1076)',
                ('马略卡泰法：巴利阿里群岛原属德尼亚，德尼亚亡后总督穆尔塔达自主统治（1076年）。1115年比萨—加泰罗尼亚远征及穆拉比特王朝征服而止；'
                 '巴努加尼亚埃米尔国（1147—1203年）另行记录') if TAIFAS else '马略卡泰法，1018年起（1076年前属德尼亚）')],
    'P00458': [('Judicate of Cagliari, one of the four Sardinian judicates, from c. 1020 (the early judges are poorly dated). Ends when '
                'Pisa and its allies destroyed Santa Igia and partitioned the judicate (1258)', '卡利亚里裁判官国，撒丁岛四裁判官国之一，约1020年起'
                '（早期裁判官年代不详）。1258年比萨及其盟友摧毁圣伊贾并瓜分其地而止')],
    'P00459': [('Judicate of Gallura from c. 1020; ruled by the Pisan Visconti through the heiress Elena from 1207 (§3.2). Ends when '
                'Pisa drove out Nino Visconti (1288); he and his daughter Joanna remained titular rulers', '加卢拉裁判官国，约1020年起；1207年起'
                '经女继承人埃莱娜由比萨维斯孔蒂家族统治（§3.2）。1288年比萨逐尼诺·维斯孔蒂而止；尼诺及其女乔万娜仍保名义')],
    'P00461': [('Abbadid taifa of Seville (1023). Ends with the Almoravid conquest and the exile of al-Mutamid (1091)',
                '塞维利亚阿巴德王朝泰法（1023年）。1091年穆拉比特王朝征服、穆阿台米德被流放而止')],
    'P00466': [('Judicate of Logudoro (Torres) from c. 1028. Ends with the death of Adelasia (1259)', '鲁古多罗（托雷斯）裁判官国，约1028年起。'
                '1259年阿德拉西娅死而止')],
    'P00469': [('Dhunnunid taifa of Toledo, counted from Ismail al-Zahir after the end of the caliphate (1031; local notables ruled from '
                '1018). Badajoz held Toledo for under a year (1080–1081). Ends with Alfonso VI\'s conquest (1085)', '托莱多祖努恩王朝泰法，自'
                '哈里发国终结后之伊斯梅尔·扎希尔起算（1031年；1018年起由地方显贵统治）。巴达霍斯据有托莱多不足一年（1080—1081年）。1085年阿方索六世'
                '征服而止')],
    'P00470': [('Kingdom of Aragon from Ramiro I (1035). Union with Navarre (1076–1134) under the same house. Petronila married Ramon '
                'Berenguer IV of Barcelona (1137); ends when their son Alfonso II inherited both (1162, Crown of Aragon)', '阿拉贡王国，自拉米罗一世'
                '（1035年）起算。1076—1134年与纳瓦拉同归一家。佩特罗妮拉嫁巴塞罗那之拉蒙·贝伦格尔四世（1137年）；1162年二人之子阿方索二世兼承两国'
                '（阿拉贡联合王国）而止')],
    'P00484': [('Judicate of Arborea from c. 1060. After the defeat at Sanluri (1409) and the surrender of Oristano (1410), William III '
                'of Narbonne held the north until he sold his rights to Aragon (1420): capital lost, territory held (§3.3a)',
                '阿尔博雷亚裁判官国，约1060年起。桑卢里之败（1409年）与奥里斯塔诺投降（1410年）后，纳博讷之威廉三世据守北部，至1420年将权利售予'
                '阿拉贡：失首都而保有领土（§3.3a）')],
    'P00486': [("Kingdom of Castile from the division of Ferdinand I's realm (1065). Its personal union with León (1072–1157) is a phase "
                '(v1.15). Ends with the definitive union with León under Ferdinand III (1230, R1); the earlier County of Castile is a '
                'Stage 7 candidate', '卡斯蒂利亚王国，自斐迪南一世分国（1065年）起算。与莱昂之共主邦联（1072—1157年）为阶段（v1.15）。1230年'
                '斐迪南三世时与莱昂永久合并而止（R1）；此前之卡斯蒂利亚伯国为第7阶段候选')],
    'P00489': [('Norman County of Sicily, from the capture of Palermo (1071/1072) by Roger I, vassal of his brother Robert Guiscard. '
                'Roger II inherited Apulia (1127) and Capua and was crowned king (1130): a union creating a new kingdom (R1)',
                '诺曼西西里伯国，自罗杰一世（其兄罗伯特·吉斯卡尔之封臣）攻取巴勒莫（1071/1072年）起算。罗杰二世继承阿普利亚（1127年）及卡普阿并'
                '加冕称王（1130年）：联合而成新王国（R1）')],
    'P00502': [('Commune of Genoa, from the Compagna (1099); doges from 1339 (Simone Boccanegra). ' +
                ('Ends when Genoa came under the lordship of the Visconti of Milan (1353)' if GENOA_GAPS else
                 'Foreign lordships (Visconti, France, Milan, Sforza) are phases; ends when Napoleon replaced the republic with the '
                 'Ligurian Republic (1797)'),
                '热那亚公社，自同盟会（1099年）起算；1339年起有总督（西莫内·博卡内格拉）。' +
                ('1353年归米兰维斯孔蒂家族统治而止' if GENOA_GAPS else '外来领主统治（维斯孔蒂、法国、米兰、斯福尔扎）为阶段；1797年拿破仑以利古里亚共和国取代而止'))],
    'P00509': [('Republic of Florence, from the death of Margravine Matilda (1115). The Medici ascendancy (1434), the expulsions of 1494 '
                'and 1527 and the imperial siege (1529–1530) are phases. Ends when Alessandro de\' Medici was made hereditary Duke of the '
                'Florentine Republic (1532, R1)', '佛罗伦萨共和国，自女侯爵玛蒂尔达之死（1115年）起算。美第奇家族得势（1434年）、1494与1527年之驱逐及'
                '帝国围城（1529—1530年）均为阶段。1532年亚历山德罗·德·美第奇受封为世袭公爵而止（R1）')],
    'P00517': [('Republic of Siena from 1125. The Petrucci signoria (1487–1524) and the Spanish garrison under Charles V (1547–1552) are '
                'phases. ' + ('After Siena surrendered to Florence and Spain (April 1555), the republic carried on at Montalcino under French '
                'protection: capital lost, territory held (§3.3a). Ends with the Peace of Cateau-Cambrésis and the surrender of Montalcino '
                '(1559)' if SIENA_END == 1559 else 'Ends with the surrender of Siena (1555); the republic at Montalcino held out until 1559'),
                '锡耶纳共和国，1125年起。彼得鲁奇家族统治（1487—1524年）及查理五世之西班牙驻军（1547—1552年）为阶段。' +
                ('1555年4月锡耶纳降于佛罗伦萨与西班牙后，共和国在法国庇护下延续于蒙塔尔奇诺：失首都而保有领土（§3.3a）。1559年卡托-康布雷齐和约后'
                 '蒙塔尔奇诺投降而止' if SIENA_END == 1559 else '1555年锡耶纳投降而止；蒙塔尔奇诺之共和国坚持至1559年'))],
    'P00521': [('Kingdom of Sicily, from the coronation of Roger II (1130), uniting Sicily, Apulia and Capua. Henry VI took the throne in '
                'right of his wife Constance, Roger II\'s daughter (1194, §3.2). ' +
                ("Ends with Charles of Anjou's conquest and Manfred's death at Benevento (1266, R2); the Angevin kingdom is recorded as the "
                 'Kingdom of Naples' if SICILY_1266 else 'Charles of Anjou\'s rule (1266–1282) is a phase'),
                '西西里王国，自罗杰二世加冕（1130年）起算，合西西里、阿普利亚与卡普阿。亨利六世以其妻、罗杰二世之女康斯坦丝之权利即位（1194年，§3.2）。' +
                ('1266年安茹之查理征服、曼弗雷德战死贝内文托而止（R2）；安茹王国记为那不勒斯王国' if SICILY_1266 else '安茹之查理统治（1266—1282年）为阶段'))],
    'P00528': [(('From the Battle of São Mamede (1128), when Count Afonso Henriques took power; king from 1139 (v1.7), recognised by León '
                 '(Zamora, 1143). ' if PORTUGAL_START == 1128 else 'From Afonso I\'s royal title (1139). ') +
                'The Avis dynasty (1385) was chosen by the Cortes within the royal house (§3.2). ' +
                ('Philip II of Spain was acclaimed King of Portugal by the Cortes of Tomar (1581); the Iberian Union (1580–1640) was a '
                 'personal union in which Portugal remained a separate kingdom, and the Braganza restoration (1640) is a phase (v1.15). '
                 'Ends with the revolution of 5 October 1910' if CONT else 'Ends with the Iberian Union (1580)'),
                ('自圣马梅德之战（1128年）伯爵阿方索·恩里克斯掌权起算；1139年称王（v1.7），1143年萨莫拉条约获莱昂承认。' if PORTUGAL_START == 1128
                 else '自阿方索一世称王（1139年）起算。') + '阿维斯王朝（1385年）由议会于王室之内选立（§3.2）。' +
                ('西班牙腓力二世经托马尔议会拥立为葡萄牙国王（1581年）；伊比利亚联盟（1580—1640年）为共主邦联，葡萄牙仍为独立王国，布拉干萨复国'
                 '（1640年）为阶段（v1.15）。1910年10月5日革命而止' if CONT else '伊比利亚联盟（1580年）而止'))],
    'P00539': [('Crown of Aragon, from Alfonso II, heir of Aragon and Barcelona (1162). The Compromise of Caspe chose Ferdinand of '
                'Antequera (1412, §3.2). ' + ('Ferdinand II ruled Aragon alongside Castile (1479–1516), a personal union (v1.15); ends '
                'when Charles I inherited both crowns (1516) and the Monarchy of Spain began, the convention already used for Castile'
                if CONT else 'Ends with the union with Castile under Ferdinand II (1479)'),
                '阿拉贡联合王国，自兼承阿拉贡与巴塞罗那之阿方索二世（1162年）起算。卡斯佩协定选立安特克拉之斐迪南（1412年，§3.2）。' +
                ('斐迪南二世与卡斯蒂利亚并治阿拉贡（1479—1516年），为共主邦联（v1.15）；1516年查理一世兼承两王冠、西班牙君主国开始而止，与卡斯蒂利亚之惯例一致'
                 if CONT else '1479年斐迪南二世时与卡斯蒂利亚联合而止'))],
    'P00545': [('From the revolt of Peter and Asen (1185). Golden Horde overlordship in the late 13th century and Ottoman vassalage after '
                '1371 kept the Bulgarian rulers in place (I5, Rus model); Ivan Sratsimir ruled from Vidin from 1356. Tarnovo fell in 1393 '
                'and Ivan Shishman was killed at Nikopol (1395). ' + ('Ends with the fall of Vidin (1396); Constantine II may have held '
                'western Vidin lands until 1422 (disputed)' if BULGARIA_END == 1396 else 'Ends with the dispossession of Constantine II (1422)'),
                '自彼得与阿森起事（1185年）起算。13世纪后期金帐汗国宗主权与1371年后奥斯曼藩属地位均未改保加利亚统治者（I5，罗斯模式）；1356年起'
                '伊万·斯拉齐米尔治维丁。1393年特尔诺沃陷落，1395年伊万·希什曼死于尼科波尔。' +
                ('1396年维丁陷落而止；君士坦丁二世或据维丁西部至1422年（有争议）' if BULGARIA_END == 1396 else '1422年君士坦丁二世失地而止'))],
    'P00547': [('Principality of Arbanon, from Progon (1190), largely autonomous under Byzantium and then Epirus. Ends with the death of '
                'Demetrius (1216), after which Gregorios Kamonas and Golem ruled it with much less autonomy until its annexation (1256/1257)',
                '阿尔巴农公国，自普罗贡（1190年）起算，先后于拜占庭与伊庇鲁斯治下高度自治。1216年德梅特里乌斯死而止；其后格雷戈里奥斯·卡莫纳斯与'
                '戈莱姆统治时自治大减，至1256/1257年被并')],
    'P00549': [(('Republic of Noli from 1192. Its alliance with Genoa (1202) is described as a protectorate, but contemporary documents '
                 'show a relationship between equals; kept as a polity, marked disputed (I2). Ends when it was absorbed into the Ligurian '
                 'Republic (1797)') if NOLI == 'keep' else 'Republic of Noli from 1192. Ends when it accepted Genoese protection (1202, I2); '
                'nominally continued until 1797',
                ('诺利共和国，1192年起。其与热那亚之同盟（1202年）常被称为保护关系，然当时文书显示双方平等；保留为政体，标为有争议（I2）。1797年并入'
                 '利古里亚共和国而止') if NOLI == 'keep' else '诺利共和国，1192年起。1202年接受热那亚保护而止（I2）；名义上延续至1797年')],
    'P00551': [('Republic of Ancona under nominal papal sovereignty, from 1198. Ends when Clement VII took the city by surprise (1532)',
                '名义上奉教宗主权之安科纳共和国，1198年起。1532年克雷芒七世突袭夺城而止')],
    'P00579': [('Crown of Castile, from the definitive union of Castile and León under Ferdinand III (1230). The Trastámara usurpation '
                '(1369) was by a bastard of the royal house (§3.2, R2 internal). Ends when Charles I inherited Castile and Aragon (1516) '
                'and the Monarchy of Spain began', '卡斯蒂利亚联合王国，自斐迪南三世时卡斯蒂利亚与莱昂永久合并（1230年）起算。特拉斯塔马拉篡位（1369年）'
                '出自王室庶子（§3.2，R2内部）。1516年查理一世兼承卡斯蒂利亚与阿拉贡、西班牙君主国开始而止')],
    'P00580': [('Nasrid Emirate of Granada, from Muhammad I\'s rising at Arjona (1232; Granada taken 1238). Tribute to Castile from 1246 '
                'left its own succession and army in place (I5). Ends with the surrender of Granada to the Catholic Monarchs (1492)',
                '纳斯尔王朝格拉纳达埃米尔国，自穆罕默德一世于阿尔霍纳起事（1232年；1238年取格拉纳达）起算。1246年起向卡斯蒂利亚纳贡，然继承与军队自主'
                '（I5）。1492年格拉纳达降于天主教双王而止')],
    'P00588': [('Țara Litua, the voivodeship of Litovoi named in the Hospitaller diploma (1247), under Hungarian suzerainty (I5). Ends with '
                'Litovoi\'s death fighting the Hungarians (c. 1277–1279)', '利图亚，见于医院骑士团特许状（1247年）之利托沃伊统治区，奉匈牙利宗主权（I5）。'
                '利托沃伊与匈牙利作战而死（约1277—1279年）而止')],
    'P00605': [('Kingdom of Majorca, created for James II by the will of James I (1276); a vassal of Aragon from the Treaty of Perpignan '
                '(1279), keeping its own succession (I5). Ends when Peter IV annexed it (1344)', '马略卡王国，依海梅一世遗嘱为海梅二世所设（1276年）；'
                '自佩皮尼昂条约（1279年）为阿拉贡封臣，仍自主继承（I5）。1344年佩德罗四世吞并而止')],
    'P00606': [('Co-principality of Andorra, from the paréage between the Count of Foix and the Bishop of Urgell (1278); the French '
                'co-prince passed to the French head of state. Sovereignty was confirmed by the constitution of 1993',
                '安道尔共主公国，自富瓦伯爵与乌赫尔主教之共治协定（1278年）起算；法国共治亲王之位归法国元首。1993年宪法确认主权')],
    'P00608': [('Kingdom of Syrmia: the lands of the abdicated Serbian king Stefan Dragutin in Syrmia and Mačva, held from Hungary (1282). '
                'Ends with the fall of his son Stefan Vladislav II (1325)', '斯雷姆王国：逊位之塞尔维亚国王斯特凡·德拉古廷在斯雷姆与马奇瓦之领地，受封于'
                '匈牙利（1282年）。1325年其子斯特凡·弗拉迪斯拉夫二世失位而止')],
    'P00609': [(('Angevin kingdom, from Charles of Anjou\'s conquest of the Kingdom of Sicily (1266, R2); after the Sicilian Vespers (1282) '
                 'it kept the mainland (the Kingdom of Naples). ' if SICILY_1266 else 'Angevin Kingdom of Naples after the Sicilian Vespers (1282). ') +
                'Ends with Alfonso V of Aragon\'s conquest of Naples (1442, R2)',
                ('安茹王国，自安茹之查理征服西西里王国（1266年，R2）起算；西西里晚祷（1282年）后保有大陆部分（那不勒斯王国）。' if SICILY_1266 else
                 '西西里晚祷（1282年）后之安茹那不勒斯王国。') + '1442年阿拉贡之阿方索五世征服那不勒斯而止（R2）')],
    'P00615': [('Republic of San Marino, dated here from 1291; the traditional foundation by Saint Marinus (301) is legendary (S34 case '
                'note). Brief occupations (Cesare Borgia 1503, Alberoni 1739–1740) lasted under a year (§3.3a)', '圣马力诺共和国，此处自1291年起算；'
                '圣马力诺斯建国（301年）之传统属传说（S34案例）。短暂占领（切萨雷·博尔贾1503年、阿尔贝罗尼1739—1740年）均不足一年（§3.3a）')],
}
# Sicily later spans
if SICILY_1266:
    N['P00521'].append((('After a gap (1266–1282: Angevin rule), the Sicilian Vespers gave the island to Peter III of Aragon, husband of '
                         'Manfred\'s daughter Constance, restoring the Hohenstaufen line (§3.3). Known as the Kingdom of Trinacria '
                         '(1302–1372). ') + ('Passed to the Crown of Aragon (1409/1412) and with it to the Spanish kings, a personal union '
                         'under viceroys in which Sicily remained a separate kingdom (v1.15). Ends when the Treaty of Utrecht gave it to '
                         'Victor Amadeus of Savoy (1713, R2)' if CONT else 'Ends with the death of Martin II (1410), after which Sicily '
                         'was ruled by Aragon\'s kings through viceroys'),
                        ('经中断（1266—1282年：安茹统治）后，西西里晚祷使该岛归阿拉贡之佩德罗三世，其妻康斯坦丝为曼弗雷德之女，霍亨斯陶芬一系复位（§3.3）。'
                         '1302—1372年称特里纳克里亚王国。') + ('1409/1412年归阿拉贡王室，继归西班牙诸王，为总督治下之共主邦联，西西里仍为独立王国（v1.15）。'
                         '1713年乌得勒支和约将其交予萨伏依之维托里奥·阿梅迪奥而止（R2）' if CONT else '1410年马丁二世死而止，其后西西里由阿拉贡国王经总督统治')))
elif CONT:
    N['P00521'][0] = (N['P00521'][0][0] + '. Sicily passed to the Crown of Aragon (1409/1412) and to Spain, a personal union (v1.15); ends '
                      'with the Treaty of Utrecht (1713)', N['P00521'][0][1] + '。1409/1412年归阿拉贡，继归西班牙，为共主邦联（v1.15）；1713年乌得勒支和约而止')
# Serbia and Bosnia
SER = ('Grand Principality of Raška under the Vukanović house, from Vukan (1091), often a Byzantine vassal keeping its own rulers (I5). '
       'Stefan Nemanja (1166/1168) belonged to the same house (R2 internal). ',
       '拉什卡大公国，弗卡诺维奇家族自弗坎（1091年）起统治，常为拜占庭藩属而仍保自己统治者（I5）。斯特凡·奈马尼亚（1166/1168年）出自同一家族（R2内部）。')
if TITLES:
    N['P00497'] = [(SER[0] + "Stefan Nemanjić was crowned king (1217): a change of the ruler's title by the same regime (v1.7), so the "
                    'grand principality and the kingdom are one polity. Ends with Stefan Dušan\'s proclamation as emperor (1346); whether '
                    'that is also only a change of title is reviewed in B3',
                    SER[1] + '斯特凡·奈马尼奇加冕称王（1217年）：同一政权之君主称号变更（v1.7），故大公国与王国为同一政体。1346年斯特凡·杜尚称帝而止；'
                    '其是否亦仅为称号变更留待B3审查')]
    BOS_END = ("Tvrtko I was crowned king (1377): a change of the ruler's title by the same regime (v1.7), so the banate and the kingdom "
               'are one polity. Ends with the Ottoman conquest (1463)', '特夫尔特科一世加冕称王（1377年）：同一政权之君主称号变更（v1.7），'
               '故巴纳特国与王国为同一政体。1463年奥斯曼征服而止')
else:
    N['P00497'] = [(SER[0] + 'Ends when Stefan Nemanjić was crowned king (1217)', SER[1] + '1217年斯特凡·奈马尼奇加冕称王而止')]
    N['P00567'] = [('Kingdom of Serbia from the coronation of Stefan Nemanjić (1217). Ends with Stefan Dušan\'s proclamation as emperor (1346)',
                    '塞尔维亚王国，自斯特凡·奈马尼奇加冕（1217年）起算。1346年斯特凡·杜尚称帝而止')]
    BOS_END = ('Ends when Tvrtko I was crowned king (1377)', '1377年特夫尔特科一世加冕称王而止')
if BOSNIA:
    N['P00533'] = [('Banate of Bosnia, counted from Ban Kulin (1180), who ended Byzantine rule; his predecessor Borić was a ban appointed by '
                    'the Hungarian king. Hungarian overlordship was mostly nominal (I1). The Kotromanić house ruled from 1254. Ends when '
                    'Paul Šubić of Bribir took the lordship of Bosnia and installed his brother as ban (1299)',
                    '波斯尼亚巴纳特国，自终结拜占庭统治之巴恩库林（1180年）起算；其前任博里奇为匈牙利国王所任之巴恩。匈牙利宗主权多属名义（I1）。'
                    '1254年起科特罗马尼奇家族统治。1299年布里比尔之保罗·舒比奇取波斯尼亚领主之位、立其弟为巴恩而止'),
                   ('After a gap (1299–1322: Šubić lordship), Stephen II Kotromanić, son of Stephen I, became ban (vassal of Mladen II from '
                    '1314, on his own from 1322). ' + BOS_END[0], '经中断（1299—1322年：舒比奇家族统治）后，斯特凡一世之子斯特凡二世·科特罗马尼奇'
                    '为巴恩（1314年起为姆拉登二世之封臣，1322年起自主）。' + BOS_END[1])]
# Genoa later spans
if GENOA_GAPS:
    G = [('After a gap (1353–1356: lordship of the Visconti of Milan), the republic was restored under Simone Boccanegra (1356). ',
          '经中断（1353—1356年：米兰维斯孔蒂家族统治）后，共和国于西莫内·博卡内格拉治下恢复（1356年）。'),
         ('After a gap (1396–1413: French lordship, then the Marquis of Montferrat), the dogeship was restored under Giorgio Adorno (1413). ',
          '经中断（1396—1413年：法国统治，继为蒙费拉侯爵）后，总督职于乔治·阿多尔诺治下恢复（1413年）。'),
         ('After a gap (1421–1436: lordship of Filippo Maria Visconti), the Genoese rose and restored the dogeship (1436). ',
          '经中断（1421—1436年：菲利波·马里亚·维斯孔蒂统治）后，热那亚人起事恢复总督职（1436年）。'),
         ('After a gap (1458–1461: French lordship), the republic was restored with Milanese support (1461). ',
          '经中断（1458—1461年：法国统治）后，共和国得米兰支持而恢复（1461年）。'),
         ('After a gap (1463–1477: Sforza lordship), Prospero Adorno led the revolt and the dogeship returned (1477–1478). ',
          '经中断（1463—1477年：斯福尔扎统治）后，普罗斯佩罗·阿多尔诺领导起事，总督职恢复（1477—1478年）。'),
         ('After a gap (1488–1512: Sforza, then French rule; Paolo da Novi\'s popular dogeship of 1507 lasted months), Giano II di '
          'Campofregoso was elected doge (1512). ', '经中断（1488—1512年：斯福尔扎，继为法国统治；保罗·达·诺维1507年之民选总督仅数月）后，'
          '贾诺二世·迪·坎波弗雷戈索当选总督（1512年）。'),
         ('After a gap (1515–1522: French rule), Antoniotto II Adorno was made doge with imperial support (1522); Andrea Doria\'s '
          'constitution (1528) created the aristocratic republic. ', '经中断（1515—1522年：法国统治）后，安东尼奥托二世·阿多尔诺得帝国支持任总督'
          '（1522年）；安德烈亚·多里亚之宪法（1528年）建立贵族共和国。')]
    ends = [('Ends with the voluntary submission to Charles VI of France (1396)', '1396年自愿臣服法王查理六世而止'),
            ('Ends when Genoa gave itself to Filippo Maria Visconti (1421)', '1421年归附菲利波·马里亚·维斯孔蒂而止'),
            ('Ends with the submission to Charles VII of France (1458)', '1458年臣服法王查理七世而止'),
            ('Ends when Francesco Sforza took Genoa as a French fief (1463/1464)', '1463/1464年弗朗切斯科·斯福尔扎以法国封地取热那亚而止'),
            ('Ends when Genoa submitted to Milan (1488)', '1488年臣服米兰而止'),
            ('Ends when Louis XII retook Genoa (1515)', '1515年路易十二复取热那亚而止'),
            ('Ends when Napoleon replaced the republic with the Ligurian Republic (1797)', '1797年拿破仑以利古里亚共和国取代而止')]
    N['P00502'] += [(g[0] + e[0], g[1] + e[1]) for g, e in zip(G, ends)]
# Lucca
if LUCCA == 'split':
    N['P00538'] = [('Commune of Lucca, independent from the imperial privilege of 1160. The lordships of Uguccione della Faggiuola and '
                    'Castruccio Castracani (1314–1328) are phases. Ends after Castruccio\'s death, when Louis IV took the city and sold '
                    'it to a series of foreign lords (1328), followed by Pisan rule (1342–1369)', '卢卡公社，自1160年帝国特许状起独立。乌古乔内·德拉·'
                    '法焦拉与卡斯特鲁乔·卡斯特拉卡尼之统治（1314—1328年）为阶段。卡斯特鲁乔死后，路易四世取城并转售予一系列外来领主（1328年），继为比萨'
                    '统治（1342—1369年）而止')]
    N[NL] = [('Self-rule restored under the Anziani with Emperor Charles IV\'s grant (1369), after 41 years of foreign lords and Pisan rule: '
              'more than 25 years, so a new polity (§3.3). The Guinigi signoria (1400–1430) is a phase. Ends with the French occupation '
              'and the Jacobin constitution (1799); Lucca was then dependent on France', '1369年得皇帝查理四世之许，在长老会治下恢复自治；此前历41年'
              '外来领主与比萨统治，逾25年，故为新政体（§3.3）。圭尼吉家族统治（1400—1430年）为阶段。1799年法军占领并施行雅各宾宪法而止；此后卢卡'
              '依附法国')]
else:
    N['P00538'] = [('Republic of Lucca from 1160. Foreign lords and Pisan rule (1328–1369) are recorded as a phase. Ends with the French '
                    'occupation (1799)', '卢卡共和国，1160年起。外来领主与比萨统治（1328—1369年）记为阶段。1799年法军占领而止')]
if TAIFAS:
    N[NB_] = [('The Almoravid governors of the Banu Ghaniya family ruled Majorca on their own after the Almohads took Marrakesh (1147), as '
               'the last Almoravid realm, and later carried the war to Ifriqiya. A different house from the 11th-century taifa (§3.3). '
               'Ends with the Almohad conquest (1203)', '阿尔摩哈德王朝攻取马拉喀什（1147年）后，穆拉比特王朝巴努加尼亚家族之总督自主统治马略卡，为穆拉比特'
               '最后之国，后转战伊夫里基亚。与11世纪之泰法为不同家族（§3.3）。1203年阿尔摩哈德王朝征服而止')]
if NOTES:
    N['P00605'] = [(N['P00605'][0][0].replace('. Ends when Peter IV annexed it (1344)', '. Ends when Alfonso III of Aragon occupied it (1286)'),
                    N['P00605'][0][1].replace('1344年佩德罗四世吞并而止', '1286年阿拉贡之阿方索三世占领而止')),
                   ('After a gap (1286–1295: Aragonese occupation), the Treaty of Anagni restored James II (1295; evacuation 1298). Ends when '
                    'Peter IV annexed the kingdom (1344)', '经中断（1286—1295年：阿拉贡占领）后，阿纳尼条约使海梅二世复位（1295年；1298年撤军）。1344年'
                    '佩德罗四世吞并王国而止')]

if NOTES:
    alive = {p['polity_id'] for p in d.t['polities']}
    for pid, notes in N.items():
        if pid in alive:
            sp = d.spans(pid)
            if len(sp) != len(notes):
                raise SystemExit(f'{pid}: {len(sp)} spans but {len(notes)} notes')
            for s, (en, zh) in zip(sp, notes):
                span(pid, int(s['span_no']), note_en=en, note_zh=zh)
    for pid in B2 + list(NEW.values()):
        if pid in alive:
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))
    # names
    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in alive:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    if TITLES:
        nm('P00497', 'historiographic', 'Grand Principality of Serbia', '塞尔维亚大公国', 1091, 1217)
        nm('P00497', 'historiographic', 'Kingdom of Serbia', '塞尔维亚王国', 1217, 1346)
        nm('P00533', 'historiographic', 'Banate of Bosnia', '波斯尼亚巴纳特国', 1180 if BOSNIA else 1154, 1377)
        nm('P00533', 'historiographic', 'Kingdom of Bosnia', '波斯尼亚王国', 1377, 1463)
    nm('P00521', 'historiographic', 'Kingdom of Trinacria', '特里纳克里亚王国', 1302, 1372, note_en='Name of the island kingdom under the Peace of Caltabellotta',
       note_zh='卡尔塔贝洛塔和约下岛国之称')
    if CONT:
        nm('P00528', 'historiographic', 'Iberian Union', '伊比利亚联盟', 1580, 1640, note_en='Personal union with Spain (Philippine dynasty)',
           note_zh='与西班牙之共主邦联（腓力王朝）')
    nm('P00502', 'alternative', 'Most Serene Republic of Genoa', '热那亚最尊贵共和国')
    nm('P00539', 'alternative', 'Aragonese Crown', '阿拉贡王冠')

# ---- attribute ranges clipped to spans (after merges) ----------------------------------------------------------------
for pid in {p['polity_id'] for p in d.t['polities']} & set(B2 + list(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')

# ---- D14 relations ---------------------------------------------------------------------------------------------------
if RELATIONS:
    alive = {p['polity_id'] for p in d.t['polities']}

    def rel(a, b, y, en='', zh='', t='succeeded_by', end=''):
        if a in alive and b in alive and a != b:
            d.add_relation(a, b, t, start=y, end=end, source=W, note_en=en, note_zh=zh)
    rel('P00470', 'P00539', 1162, 'Union with Barcelona under Alfonso II', '阿方索二世时与巴塞罗那合并', t='merged_into')
    rel('P00486', 'P00579', 1230, 'Definitive union with León', '与莱昂永久合并', t='merged_into')
    rel('P00304', 'P00579', 1230, 'Definitive union with Castile', '与卡斯蒂利亚永久合并', t='merged_into')
    rel('P00539', 'P00773', 1516 if CONT else 1479, 'Crowns united under Charles I' if CONT else 'Union with Castile',
        '查理一世时两王冠合一' if CONT else '与卡斯蒂利亚联合', t='merged_into')
    rel('P00579', 'P00773', 1516, 'Crowns united under Charles I', '查理一世时两王冠合一', t='merged_into')
    rel('P00489', 'P00521', 1130, 'Union with Apulia and Capua; royal title (R1)', '与阿普利亚及卡普阿联合并称王（R1）')
    if SICILY_1266:
        rel('P00521', 'P00609', 1266, "Charles of Anjou's conquest (R2)", '安茹之查理征服（R2）')
    rel('P00545', 'P00293', '', 'Bulgarian state re-founded after 167 years of Byzantine rule', '历167年拜占庭统治后重建保加利亚国家',
        t='restoration_of')
    rel('P00509', 'P00788', 1532, 'Alessandro de\' Medici made hereditary duke (R1)', '亚历山德罗·德·美第奇受封世袭公爵（R1）')
    rel('P00605', 'P00539', 1279, 'Treaty of Perpignan', '佩皮尼昂条约', t='vassal_of', end=1344)
    rel('P00608', 'P00442', 1282, 'Held from the Hungarian crown', '受封于匈牙利王室', t='vassal_of', end=1325)
    rel('P00588', 'P00442', 1247, 'Hungarian suzerainty', '匈牙利宗主权', t='vassal_of', end=1279)
    if NL:
        rel(NL, 'P00538', '', 'Self-rule restored after 41 years', '历41年后恢复自治', t='restoration_of')

d.save()
