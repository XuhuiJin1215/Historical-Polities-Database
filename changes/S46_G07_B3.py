"""S46 — Stage 2.10, regional pass G07 South Europe, batch B3: polities starting 1300–1799 (28).

Wallachia, Moldavia, the post-Dušan Serbian lordships and the Despotate, Ragusa; Milan, Savoy, Urbino, Modena, Ferrara,
Naples (Trastámara, Bourbon), Florence/Tuscany, Parma, Sardinia, the two Sicilies of Savoy and Bourbon; Habsburg and Bourbon
Spain; Hospitaller Malta, Gozo, Montenegro; the Cisalpine and Ligurian republics. Spans checked against English Wikipedia.
Rules: standards v1.15 (personal unions), v1.7 (title changes), R1, R2, §3.3/§3.3a (gaps), I2, I5.
Decisions are switches below (see notes/sessions/2026-11-06-S46-G07-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S46_G07_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S46) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and note on every B3 span; names
SERBIAN_EMPIRE = 'merge'      # D2: 'merge' = Dušan's imperial title (1346) is a change of title by the same regime and dynasty, as in
                              #     1217 (v1.7): one Nemanjić Serbia 1091–1371; 'separate' = the empire stays its own polity
MORAVIAN_DESPOTATE = 'merge'  # D3: 'merge' = Lazar's principality and Stefan Lazarević's despotate are one polity (title change,
                              #     same regime, v1.7), gap 1439–1444 (Ottoman rule); 'status_quo' = two polities
PRILEP = 'keep'               # D4: Marko's Ottoman-vassal lordship passes I5 (own succession, own lands); 'remove' = fails I1
MILAN = 'split'               # D5: the Golden Ambrosian Republic (1447–1450) is a new polity (R1 state form) and the duchy has a
                              #     gap 1447–1450; 'keep' = a phase of the duchy
URBINO_GAP = True             # D6: Medici duchy of Lorenzo II (1516–1521) is a gap (§3.3a); Borgia's 1502–1503 occupation is not
TUSCANY = 'merge'             # D7: Duchy of Florence → Grand Duchy of Tuscany (1569) is a title change (v1.7); 'status_quo' = two
NAPLES_1442 = True            # D8: Aragonese Naples starts with Alfonso V's conquest (1442), a personal union until 1458 (v1.15)
SPANISH_NAPLES = 'add'        # D9: Naples under Spain (1504–1707) is a separate kingdom in personal union (v1.15), so it is added now
                              #     with its kings and a union; 'stage7' = leave it on the Stage 7 candidate list
UNIONS = True                 # D10: Savoy–Sicily (1713–1720), Savoy–Sardinia (1720–1847), Aragon–Sicily–Naples (1442–1458),
                              #      Bourbon Naples–Sicily (1735–1806)
ESTE_UNION = True             # D11: Modena and Ferrara under the Este (1471–1597)
MOLDAVIA_START = 1359         # D12: 1359 = Bogdan I's revolt against Hungary (the march of Dragoș and Sas had Hungarian-appointed
                              #      voivodes, I5 V1 fails); 1346 = keep
GOZO = 'keep'                 # D13: Gozitan Nation (1798–1801), self-governing in Ferdinand III's name; 'remove' = fails I1
SPAIN_1700 = 'defer'          # D14: Habsburg Monarchy of Spain / Bourbon Kingdom of Spain stay two polities until the 2.14
                              #      consistency pass (Nueva Planta 1707–1716); 'merge' = one Spain 1516–1873
RELATIONS = True              # D15: successions, vassalage

d = Data('.', session='S46')
W = 'enwiki'
DIS = 'disputed'

B3 = ['P00633', 'P00645', 'P00646', 'P00660', 'P00668', 'P00669', 'P00670', 'P00685', 'P00696', 'P00702', 'P00719', 'P00725',
      'P00729', 'P00739', 'P00773', 'P00787', 'P00788', 'P00793', 'P00805', 'P00854', 'P00855', 'P00867', 'P00870', 'P00877',
      'P00878', 'P00907', 'P00908', 'P00909']
NEW = {}
OTT, HUN = 'P00621', 'P00442'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    g = {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    g.update(note_en=f'Provisional: grades copied from {pid} ({d.label(pid)}) in S46; to be rated properly in Stage 3',
             note_zh=f'暂定：S46沿用{pid}之等级，待第3阶段正式评级')
    return g


def new_polity(fields, spans, phases, template, why):
    """A new polity whose provisional grades and whole-span attributes are copied from a comparable polity (template)."""
    attrs = [{'attribute': a['attribute'], 'value_id': a['value_id'], 'role': a['role']}
             for a in d.t['polity_attributes'] if a['polity_id'] == template and not a['start'] and not a['end']]
    return d.add_polity(fields=fields, spans=spans, phases=phases, ratings=grades(template), attributes=attrs, source=W, reason_en=why)


# ---- D2 Serbian Empire ------------------------------------------------------------------------------------------------
if SERBIAN_EMPIRE == 'merge':
    d.merge('P00497', 'P00645', source=W, reason_en="Stefan Dušan's proclamation as emperor (1346): a change of the ruler's title by the "
            'same regime (v1.7)', reason_zh='斯特凡·杜尚称帝（1346年）：同一政权之君主称号变更（v1.7）')
    d.join_spans('P00497', source=W, reason='Kingdom and Empire are one polity (v1.7)')

# ---- D3 Moravian Serbia and the Despotate --------------------------------------------------------------------------------
if MORAVIAN_DESPOTATE == 'merge':
    d.merge('P00669', 'P00696', source=W, reason_en="Stefan Lazarević's title of despot (1402) is a change of title by the same regime "
            '(v1.7); the Lazarević state continued under Đurađ Branković, Lazar\'s grandson through his daughter (§3.2)',
            reason_zh='斯特凡·拉扎列维奇受专制君主称号（1402年）为同一政权之称号变更（v1.7）；拉扎尔外孙杜拉德·布兰科维奇继之（§3.2）')
    d.join_spans('P00669', source=W, reason='Moravian Serbia and the Despotate are one polity (v1.7)')
    d.set_polity('P00669', name_en='Serbian Despotate', name_zh='塞尔维亚专制国', founder_en='Lazar Hrebeljanović',
                 founder_zh='拉扎尔·赫雷别利亚诺维奇', source=W)
    d.add_gap('P00669', last_year=1439, resume_year=1444, source=W,
              reason_en='Ottoman annexation after the fall of Smederevo (1439); Đurađ restored by the Peace of Szeged (1444)')
    djura = rid('P00669', 'Đurađ Branković', 1427)
    d.set_ruler(djura, end=1439, source=W, reason='Smederevo fell to the Ottomans (1439)')
    d.add_ruler('P00669', role='monarch', title_id='title.despot', name_en='Đurađ Branković', name_zh='杜拉德·布兰科维奇',
                start=1444, end=1456, source=W, reason='restored by the Peace of Szeged (1444)')

# ---- D4 Prilep ------------------------------------------------------------------------------------------------------------
if PRILEP == 'remove':
    d.remove_polity('P00668', reason_en="Marko's lordship was an Ottoman vassalage from the start with no state of its own (I1)",
                    reason_zh='马尔科领地自始为奥斯曼藩属，无独立国家体制（I1）', source=W)

# ---- D5 Milan -----------------------------------------------------------------------------------------------------------
if MILAN == 'split':
    d.add_gap('P00685', last_year=1447, resume_year=1450, source=W,
              reason_en='Golden Ambrosian Republic (1447–1450) after the death of Filippo Maria Visconti')
    NEW['AMB'] = new_polity(
        {'name_en': 'Golden Ambrosian Republic', 'name_zh': '黄金安布罗西亚共和国', 'region_id': 'reg.south_europe',
         'present_day_codes': 'ITA', 'evidence_tier': 'A'},
        [{'start': 1447, 'end': 1450, 'note_en': 'Proclaimed by the Milanese after the death of Filippo Maria Visconti (August 1447) '
                                                 'as a commune under the patron saint Ambrose, a new state form (R1). Ends when Francesco Sforza, '
                                                 'who had besieged the city, entered Milan and was acclaimed duke (March 1450)',
          'note_zh': '1447年8月菲利波·马里亚·维斯孔蒂死后，米兰人宣布成立以圣安布罗修斯为守护之公社共和国，为新国家形态（R1）。'
                     '1450年3月围城之弗朗切斯科·斯福尔扎入城并被拥立为公爵而止'}],
        [{'name_en': 'Golden Ambrosian Republic', 'name_zh': '黄金安布罗西亚共和国', 'start': 1447, 'end': 1450}],
        'P00908',
        'a communal republic between the Visconti and Sforza dukes; state form changed (R1)')

# ---- D6 Urbino -----------------------------------------------------------------------------------------------------------
if URBINO_GAP:
    d.delete_ruler(rid('P00719', 'Cesare Borgia', 1502), reason='occupation of under a year, Guidobaldo remained the legitimate duke (§3.3a)', source=W)
    d.set_ruler(rid('P00719', 'Guidobaldo I da Montefeltro', 1482), end=1508, source=W, reason='restored in 1503 after the Borgia occupation')
    d.delete_ruler(rid('P00719', 'Guidobaldo I da Montefeltro', 1503), reason='one continuous reign 1482–1508', source=W)
    d.add_gap('P00719', last_year=1516, resume_year=1521, source=W,
              reason_en="Lorenzo II de' Medici, made duke by Leo X (1516–1519), then papal administration until 1521")
    d.delete_ruler(rid('P00719', "Lorenzo de' Medici", 1516), reason="Medici duchy of Urbino during the gap 1516–1521 (§3.3a)", source=W)

# ---- D7 Florence → Tuscany ----------------------------------------------------------------------------------------------
if TUSCANY == 'merge':
    zh = d.polity('P00805')['name_zh']
    d.merge('P00788', 'P00805', source=W, reason_en="Pius V crowned Cosimo I grand duke (1569): a change of the ruler's title by the same "
            'regime (v1.7)', reason_zh='庇护五世加冕科西莫一世为大公（1569年）：同一政权之君主称号变更（v1.7）')
    d.join_spans('P00788', source=W, reason='the duchy and the grand duchy are one polity (v1.7)')
    d.set_polity('P00788', name_en='Grand Duchy of Tuscany', name_zh=zh, founder_en="Alessandro de' Medici", founder_zh='亚历山德罗·德·美第奇', source=W)

# ---- D8 Naples 1442 ------------------------------------------------------------------------------------------------------
if NAPLES_1442:
    span('P00729', start=1442)
    d.add_ruler('P00729', role='monarch', title_id='title.king', name_en='Alfonso I', name_zh='阿方索一世', start=1442, end=1458, source=W,
                reason='King of Naples after his conquest (1442), ruling from Naples; Alfonso V of Aragon', alt_name_en='Alfonso V of Aragon',
                alt_name_zh='阿拉贡的阿方索五世', note_en='Alfonso the Magnanimous; also King of Aragon and Sicily', note_zh='宽宏者阿方索；兼阿拉贡与西西里国王')

# ---- D12 Moldavia ------------------------------------------------------------------------------------------------------
if MOLDAVIA_START == 1359:
    span('P00646', start=1359)
    d.delete_ruler(rid('P00646', 'Dragoș I', 1346), reason='Hungarian-appointed voivode of the march before Bogdan I (I5 V1)', source=W)
    d.delete_ruler(rid('P00646', 'Sas', 1354), reason='Hungarian-appointed voivode of the march before Bogdan I (I5 V1)', source=W)
    d.set_polity('P00646', founder_en='Bogdan I', founder_zh='博格丹一世', source=W)

# ---- D13 Gozo ------------------------------------------------------------------------------------------------------------
if GOZO == 'remove':
    d.remove_polity('P00909', reason_en='a local revolt government under Sicilian nominal sovereignty, shorter than the inclusion threshold (I1)',
                    reason_zh='西西里名义主权下之地方起义政府，不足纳入标准（I1）', source=W)

# ---- D14 Spain 1700 -----------------------------------------------------------------------------------------------------
if SPAIN_1700 == 'merge':
    d.merge('P00773', 'P00855', source=W, reason_en='the Bourbon succession (1700) kept the monarchy; Nueva Planta (1707–1716) made it a single state',
            reason_zh='1700年波旁继位后君主国延续；新基本法令（1707—1716年）使之成为单一国家')
    d.join_spans('P00773', source=W, reason='one Spanish monarchy')

# ---- D9 Spanish Naples (optional) -------------------------------------------------------------------------------------
if SPANISH_NAPLES == 'add':
    NEW['SN'] = new_polity(
        {'name_en': 'Kingdom of Naples', 'name_zh': '那不勒斯王国', 'qualifier_en': 'Spanish', 'qualifier_zh': '西班牙',
         'region_id': 'reg.south_europe', 'present_day_codes': 'ITA', 'founder_en': 'Ferdinand II of Aragon', 'founder_zh': '阿拉贡的斐迪南二世', 'evidence_tier': 'A'},
        [{'start': 1504, 'end': 1707, 'note_en': 'The Great Captain took the kingdom from the French (1503) and the Treaty of Lyon confirmed Ferdinand II (1504, R2). '
                                                 'A separate kingdom ruled by viceroys in personal union with Aragon and then Spain (v1.15). Ends when Austrian troops '
                                                 'took Naples in the War of the Spanish Succession (1707, R2)',
          'note_zh': '大将军夺取王国于法军（1503年），1504年里昂条约确认斐迪南二世（R2）。由总督治理之独立王国，先后与阿拉贡、西班牙共主（v1.15）。'
                     '1707年西班牙王位继承战争中奥军攻占那不勒斯而止（R2）'}],
        [{'name_en': 'Spanish Viceroyalty', 'name_zh': '西班牙总督治理', 'start': 1504, 'end': 1707}],
        'P00729',
        'Naples under the Spanish crown, a separate kingdom in personal union (v1.15)')
    for at in d.t['polity_attributes']:
        if at['polity_id'] == NEW['SN'] and at['attribute'] == 'ethnic_group':
            d._note('set_attribute', NEW['SN'], f'ethnic_group {at["value_id"]} -> eth.spaniard (copied legacy value replaced)', W)
            at['value_id'] = 'eth.spaniard'
    for en, zh, alt_en, alt_zh, a, b in (('Ferdinand III', '斐迪南三世', 'Ferdinand II of Aragon', '阿拉贡斐迪南二世', 1504, 1516),
                                         ('Joanna III', '胡安娜三世', 'Joanna of Castile', '卡斯蒂利亚的胡安娜', 1516, 1555),
                                         ('Charles IV', '查理四世', 'Charles I of Spain', '西班牙查理一世', 1516, 1554),
                                         ('Philip I', '腓力一世', 'Philip II of Spain', '西班牙腓力二世', 1554, 1598),
                                         ('Philip II', '腓力二世', 'Philip III of Spain', '西班牙腓力三世', 1598, 1621),
                                         ('Philip III', '腓力三世', 'Philip IV of Spain', '西班牙腓力四世', 1621, 1665),
                                         ('Charles V', '查理五世', 'Charles II of Spain', '西班牙卡洛斯二世', 1665, 1700),
                                         ('Philip IV', '腓力四世', 'Philip V of Spain', '西班牙腓力五世', 1700, 1707)):
        d.add_ruler(NEW['SN'], role='monarch', title_id='title.king', name_en=en, name_zh=zh, start=a, end=b, source=W,
                    reason='King of Naples, ruling through viceroys (v1.15)', alt_name_en=alt_en, alt_name_zh=alt_zh)

# ---- D1 small fixes: regnal numbers in Bourbon Sicily ------------------------------------------------------------------
if NOTES:
    d.rename_ruler(rid('P00878', 'Charles III', 1735), name_en='Charles V', name_zh='查理五世', alt_name_en='Charles III of Spain',
                   alt_name_zh='西班牙卡洛斯三世', source=W, reason='King of Sicily as Charles V (Charles VII of Naples, Charles III of Spain)')

# ---- notes -----------------------------------------------------------------------------------------------------------------
N = {
    'P00633': [('Principality of Wallachia, from Basarab I\'s victory over Charles I of Hungary at Posada (1330), which ended Hungarian '
                'overlordship. Mircea the Elder paid tribute to the Ottomans from 1417. The end date is only the first stage: Ottoman '
                'suzerainty left the voivodes their own succession and army (I5, Rus model), so the span is extended to 1716 and beyond in G09 '
                '(roadmap 2.12)',
                '瓦拉几亚公国，自巴萨拉布一世于波萨达击败匈牙利国王查理一世（1330年）、终结匈牙利宗主权起算。1417年起老米尔恰向奥斯曼纳贡。'
                '此止年仅为第一阶段：奥斯曼宗主权下君主仍自主继承并保有军队（I5，罗斯模式），故将于G09延至1716年及以后（路线图2.12）')],
    'P00645': [('Serbian Empire: Stefan Dušan was crowned emperor (1346) and held Macedonia, Epirus, Thessaly and much of Albania, with his own '
                'law code. Ends with the death of Stefan Uroš V (1371), after which the great nobles ruled as independent lords. Whether '
                'the elevation of 1346 is only a title change (as in 1217) is the question of D2 in report S46',
                '塞尔维亚帝国：斯特凡·杜尚加冕称帝（1346年），据有马其顿、伊庇鲁斯、色萨利及阿尔巴尼亚大部，并颁行法典。1371年斯特凡·乌罗什五世死，'
                '诸大贵族各自为政而止。1346年称帝是否仅为称号变更（如1217年）见报告S46之D2')],
    'P00646': [('Principality of Moldavia, counted from Bogdan I\'s crossing of the Carpathians and revolt against Hungary (1359), which made '
                'it independent' if MOLDAVIA_START == 1359 else
                'Principality of Moldavia, from the march founded by Dragoș (1346), whose voivodes were appointed by the Hungarian king',
                '。')],
    'P00660': [('Republic of Ragusa, independent of Venice by the Treaty of Zadar (1358). Under Hungarian protection until 1526 and tributary to '
                'the Ottomans from 1458, it kept its own rector, councils and laws (I5). Ends with the French occupation (1806) and Marmont\'s '
                'abolition of the republic (1808)',
                '拉古萨共和国，1358年扎达尔条约使之脱离威尼斯。1526年前受匈牙利保护，1458年起向奥斯曼纳贡，而仍保有自己的总督、议会与法律（I5）。'
                '1806年法军占领、1808年马尔蒙废除共和国而止')],
    'P00668': [('Lordship of Prilep of King Marko Mrnjavčević, who inherited his father Vukašin\'s lands after the Battle of the Maritsa (1371). '
                'He was an Ottoman vassal who kept his own lands, court and succession (I5). Ends with his death at Rovine, fighting for the '
                'Ottomans (1395), and the annexation of his lands',
                '普里莱普领地，国王马尔科·姆尔尼亚夫切维奇于马里查河之战（1371年）后继承其父武卡欣之领地。其为奥斯曼藩属，仍保有自己的领地、宫廷与继承（I5）。'
                '1395年为奥斯曼作战死于罗维讷、领地被并而止')],
    'P00670': [('Lordship of Vuk Branković around Kosovo and Skopje, a great noble of Lazar\'s realm with his own lands, army and succession '
                '(I5), later an Ottoman vassal. The end year (1412) is the dataset\'s date and has not been verified against a source; it is '
                'marked disputed and listed for Stage 7 review',
                '武克·布兰科维奇在科索沃与斯科普里一带之领地，为拉扎尔国之大贵族，有自己的领地、军队与继承（I5），后为奥斯曼藩属。止年（1412年）沿用数据集原值，'
                '未经史料核对；标为有争议，并列入第7阶段复核')],
    'P00685': [('Duchy of Milan, from the investiture of Gian Galeazzo Visconti as duke by King Wenceslaus (1395). ' +
                ('Ends with the death of Filippo Maria Visconti (1447) and the proclamation of the Golden Ambrosian Republic'
                 if MILAN == 'split' else 'The Golden Ambrosian Republic (1447–1450) is not separated here. Ends with Louis XII\'s conquest and '
                 'the flight of Ludovico Sforza (1499)'),
                '米兰公国，自文策斯劳斯国王授吉安·加莱亚佐·维斯孔蒂公爵位（1395年）起算。' +
                ('1447年菲利波·马里亚·维斯孔蒂死、黄金安布罗西亚共和国宣告成立而止' if MILAN == 'split' else
                 '黄金安布罗西亚共和国（1447—1450年）此处不单列。1499年路易十二征服、卢多维科·斯福尔扎出逃而止'))] +
               ([('After a gap (1447–1450: Golden Ambrosian Republic), Francesco Sforza took Milan and was acclaimed duke (1450). Ends with Louis '
                  'XII\'s conquest and the flight of Ludovico Sforza (1499); the brief Sforza restorations (1500, 1512–1515, 1522–1535) '
                  'and Spanish Milan are Stage 7 candidates',
                  '经中断（1447—1450年：黄金安布罗西亚共和国）后，弗朗切斯科·斯福尔扎取米兰并被拥立为公爵（1450年）。1499年路易十二征服、卢多维科·斯福尔扎'
                  '出逃而止；斯福尔扎家族短暂复位（1500年、1512—1515年、1522—1535年）及西属米兰为第7阶段候选')] if MILAN == 'split' else []),
    'P00702': [('Duchy of Savoy, from the elevation of Amadeus VIII by Emperor Sigismund (1416). The French and Bernese occupation (1536–1559) '
                'and the Napoleonic annexations (1792–1814) took the capital and most of the land but left the dynasty holding Nice, Aosta '
                'and, later, Sardinia: capital lost, territory held (§3.3a). From 1713 in personal union with Sicily and from 1720 with Sardinia '
                '(v1.15). Ends with the Perfect Fusion of the Savoyard states into the Kingdom of Sardinia (1847)',
                '萨伏依公国，自皇帝西吉斯蒙德擢升阿梅德奥八世为公爵（1416年）起算。法国与伯尔尼占领（1536—1559年）及拿破仑兼并（1792—1814年）夺去都城与大部分'
                '领土，而王朝仍据有尼斯、奥斯塔，其后据撒丁：失首都而保有领土（§3.3a）。1713年起与西西里、1720年起与撒丁共主（v1.15）。'
                '1847年萨伏依诸邦“完全合并”入撒丁王国而止')],
    'P00719': [("Duchy of Urbino, from Oddantonio da Montefeltro's elevation to duke by Eugenius IV (1443). Cesare Borgia held the duchy for "
                'less than a year (1502–1503) while Guidobaldo remained the legitimate duke (§3.3a)' +
                ('. Ends when Lorenzo de\' Medici, backed by Leo X, drove out Francesco Maria I della Rovere (1516)' if URBINO_GAP else
                 '; the Medici duchy (1516–1521) is a phase') + '. The duchy passed to the papacy after Francesco Maria II (1631)',
                '乌尔比诺公国，自尤金四世擢奥丹托尼奥·达·蒙特费尔特罗为公爵（1443年）起算。切萨雷·博尔贾据有公国不足一年（1502—1503年），期间圭多巴尔多仍为'
                '合法公爵（§3.3a）' + ('。1516年洛伦佐·德·美第奇在利奥十世支持下逐弗朗切斯科·玛丽亚一世·德拉·罗韦雷而止' if URBINO_GAP else
                                    '；美第奇公国（1516—1521年）为阶段') + '。弗朗切斯科·玛丽亚二世之后公国归教廷')] +
               ([('After a gap (1516–1521: Medici duchy of Lorenzo II, then papal administration), Francesco Maria I della Rovere regained Urbino '
                  'in the revolt after Leo X\'s death (1521). Ends when Urban VIII took over the duchy on the death of Francesco Maria II (1631)',
                  '经中断（1516—1521年：洛伦佐二世之美第奇公国，继为教廷管辖）后，利奥十世死后起事，弗朗切斯科·玛丽亚一世·德拉·罗韦雷复得乌尔比诺（1521年）。'
                  '1631年弗朗切斯科·玛丽亚二世死、乌尔班八世接管公国而止')] if URBINO_GAP else []),
    'P00725': [("Duchy of Modena and Reggio, from Borso d'Este's investiture by Emperor Frederick III (1452). Personal union with the Duchy of "
                'Ferrara under the Este (1471–1597) (v1.15). Ends with the French conquest and the Cispadane Republic (1796)',
                '摩德纳与雷焦公国，自皇帝腓特烈三世授博尔索·德斯特公爵位（1452年）起算。1471—1597年与费拉拉公国同属埃斯特家族共主（v1.15）。'
                '1796年法军征服、成立西波河共和国而止'),
               ('After a gap (1796–1814: Cispadane and Cisalpine republics, then the Kingdom of Italy), Francis IV of Austria-Este was restored '
                '(1814), heir through his mother Maria Beatrice d\'Este (§3.2). Ends when Francis V left after the Second Italian War (1859); the duchy joined '
                'the United Provinces of Central Italy and was annexed by Sardinia (1860)', '经中断（1796—1814年：西波河与山南共和国，继为意大利王国）后，'
                '经其母玛丽亚·贝亚特丽切·德斯特继承之奥地利—埃斯特之弗朗切斯科四世复位（1814年，§3.2）。1859年第二次意大利独立战争后弗朗切斯科五世出走而止；'
                '公国加入中意大利联合省，1860年并入撒丁')],
    'P00729': [(('Kingdom of Naples under the Aragonese Trastámara, from the conquest by Alfonso V (1442, R2), who ruled from Naples; a personal '
                 'union with Aragon and Sicily until his death (1458), when his natural son Ferdinand I inherited Naples alone (v1.15). '
                if NAPLES_1442 else 'Kingdom of Naples under Ferdinand I, the natural son of Alfonso V (1458). ') +
               'The French invasion (1494–1496) did not end the dynasty: capital lost, territory held (§3.3a). Ends with the Franco-Spanish '
               'partition and the removal of Frederick (1501)',
               ('阿拉贡特拉斯塔马拉家族治下之那不勒斯王国，自阿方索五世征服（1442年，R2）起算，其在那不勒斯治国；至其死（1458年）与阿拉贡、西西里共主，'
                '庶子斐迪南一世单独继承那不勒斯（v1.15）。' if NAPLES_1442 else '阿方索五世庶子斐迪南一世（1458年）治下之那不勒斯王国。') +
               '法军入侵（1494—1496年）未终结王朝：失首都而保有领土（§3.3a）。1501年法西瓜分、腓特烈被废而止')],
    'P00739': [("Duchy of Ferrara, from Borso d'Este's elevation by Pope Paul II (1471); the earlier Este marquisate is a Stage 7 candidate. "
                'Personal union with Modena (1471–1597) (v1.15). Ends when Clement VIII took Ferrara after Alfonso II died without a legitimate '
                'heir (1597); Cesare d\'Este kept Modena',
                '费拉拉公国，自教宗保罗二世擢博尔索·德斯特（1471年）起算；此前之埃斯特侯国为第7阶段候选。1471—1597年与摩德纳共主（v1.15）。'
                '1597年阿方索二世无嫡嗣死、克雷芒八世收回费拉拉而止；切萨雷·德斯特保有摩德纳')],
    'P00773': [('Monarchy of Spain, from the accession of Charles I to Castile and Aragon (1516). A composite monarchy: the crowns of Castile, '
                'Aragon and Navarre kept their own laws and institutions, and Sicily, Naples and Portugal (1580–1640) were linked to it in '
                'personal unions (v1.15). Ends with the death of Charles II and the extinction of the Habsburg line (1700). Whether the '
                'Bourbon kingdom is the same polity is deferred to the 2.14 consistency pass (Nueva Planta, 1707–1716)',
                '西班牙君主国，自查理一世继承卡斯蒂利亚与阿拉贡（1516年）起算。为复合君主国：卡斯蒂利亚、阿拉贡与纳瓦拉诸王冠各保法律与制度，西西里、那不勒斯与'
                '葡萄牙（1580—1640年）以共主邦联相连（v1.15）。1700年卡洛斯二世死、哈布斯堡一系绝嗣而止。波旁王国是否同一政体留待2.14一致性审查'
                '（新基本法令，1707—1716年）')],
    'P00787': [('Sovereign Military Order of St John on Malta, from the grant of Malta, Gozo and Tripoli by Charles V (1530; a falcon was owed '
                'yearly to the viceroy of Sicily). A sovereign order with its own grand masters, fleet and laws (I5). Ends when Napoleon took '
                'Malta and Grand Master Hompesch surrendered (1798)',
                '马耳他圣约翰主权军事修会，自查理五世授马耳他、戈佐与的黎波里（1530年；每年向西西里总督纳猎鹰一只）起算。为有自己团长、舰队与法律的主权修会（I5）。'
                '1798年拿破仑占领马耳他、洪佩施团长投降而止')],
    'P00788': [('Duchy of Florence, from Alessandro de\' Medici (1532, R1). ' +
                ('Pius V crowned Cosimo I grand duke (1569), a change of title by the same regime (v1.7), so the duchy and the grand duchy are one polity. '
                 'The Habsburg-Lorraine succession (1737) was settled by the great powers and is a phase. Ends with the French occupation and the '
                 'Kingdom of Etruria (1801)' if TUSCANY == 'merge' else 'Ends when Pius V crowned Cosimo I grand duke (1569)'),
                '佛罗伦萨公国，自亚历山德罗·德·美第奇（1532年，R1）起算。' +
                ('庇护五世加冕科西莫一世为大公（1569年），为同一政权之称号变更（v1.7），故公国与大公国为同一政体。哈布斯堡—洛林继位（1737年）由列强议定，为阶段。'
                 '1801年法军占领与伊特鲁里亚王国而止' if TUSCANY == 'merge' else '1569年庇护五世加冕科西莫一世为大公而止'))] +
               ([('After a gap (1801–1814: Kingdom of Etruria, then French annexation), Ferdinand III returned (1814). Ends with the annexation by '
                  'Sardinia after the plebiscite (1860)', '经中断（1801—1814年：伊特鲁里亚王国，继为法国兼并）后，斐迪南三世复位（1814年）。'
                  '1860年公投后并入撒丁而止')] if TUSCANY == 'merge' else []),
    'P00793': [('Duchy of Parma and Piacenza, from Paul III\'s grant to his son Pier Luigi Farnese (1545); the Farnese line ended in 1731 and Don '
                'Carlos of Bourbon held it until 1735, then Austria, then Philip of Bourbon (1748), all by great-power settlement (phases). '
                'Ends with the French annexation (1802)',
                '帕尔马与皮亚琴察公国，自保罗三世封其子皮耶尔·路易吉·法尔内塞（1545年）起算；法尔内塞家族于1731年绝嗣，波旁之唐·卡洛斯据有至1735年，'
                '继为奥地利，1748年波旁之腓力，皆由列强议定（阶段）。1802年法国兼并而止')],
    'P00805': [('Grand Duchy of Tuscany, from Cosimo I\'s coronation as grand duke by Pius V (1569). The Habsburg-Lorraine succession (1737) was '
                'settled by the great powers and is a phase. Ends with the French occupation and the Kingdom of Etruria (1801)',
                '托斯卡纳大公国，自庇护五世加冕科西莫一世为大公（1569年）起算。哈布斯堡—洛林继位（1737年）由列强议定，为阶段。'
                '1801年法军占领与伊特鲁里亚王国而止'),
               ('After a gap (1801–1814: Kingdom of Etruria, then French annexation), Ferdinand III returned (1814). Ends with the annexation by '
                'Sardinia after the plebiscite (1860)', '经中断（1801—1814年：伊特鲁里亚王国，继为法国兼并）后，斐迪南三世复位（1814年）。'
                '1860年公投后并入撒丁而止')],
    'P00854': [('Prince-Bishopric of Montenegro, from Danilo I Petrović-Njegoš, who became metropolitan and ruled the tribes of Cetinje (1697), '
                'under nominal Ottoman suzerainty (I1). Ends when Danilo II secularised the state as a principality (1852, R1)',
                '黑山主教亲王国，自达尼洛一世·彼得罗维奇-涅果什为都主教并统治采蒂涅诸部（1697年）起算，名义上隶属奥斯曼（I1）。'
                '1852年达尼洛二世将国家世俗化为公国而止（R1）')],
    'P00855': [('Kingdom of Spain under the Bourbons, from Philip V (1700), who inherited by the will of Charles II. The Nueva Planta decrees '
                '(1707–1716) united the crowns into a single state. Ends with the Bayonne abdications and the installation of Joseph Bonaparte '
                '(1808)' if SPAIN_1700 == 'defer' else 'Kingdom of Spain, continuing the Monarchy of Spain under Philip V (1700). Ends with the Bayonne abdications (1808)',
                '波旁王朝治下之西班牙王国，自依卡洛斯二世遗嘱继位的腓力五世（1700年）起算。新基本法令（1707—1716年）合诸王冠为单一国家。'
                '1808年巴约讷退位与约瑟夫·波拿巴被扶立而止'),
               ('After a gap (1808–1813: Napoleon installed Joseph Bonaparte while the Cortes of Cádiz and the juntas fought on), Ferdinand VII '
                'returned (1813–1814). Ends with the First Republic (1873)', '经中断（1808—1813年：拿破仑扶立约瑟夫·波拿巴，加的斯议会与各洪塔继续抵抗）后，'
                '费尔南多七世复位（1813—1814年）。1873年第一共和国而止')],
    'P00867': [('Kingdom of Sicily under Victor Amadeus II of Savoy, who received the island by the Treaty of Utrecht (1713) and was crowned '
                'at Palermo; in personal union with Savoy (v1.15). Ends when he exchanged it with Austria for Sardinia (1720)',
                '萨伏依之维托里奥·阿梅迪奥二世依乌得勒支和约（1713年）得西西里岛并在巴勒莫加冕，治下之西西里王国，与萨伏依共主（v1.15）。'
                '1720年与奥地利交换撒丁而止')],
    'P00870': [('Kingdom of Sardinia, from the exchange with Austria (1720), joining the island to the Savoyard states in a personal union with '
                'the Duchy of Savoy (v1.15) until the Perfect Fusion (1847). The French conquest of Piedmont (1798–1814) sent the court to the '
                'island: capital lost, territory held (§3.3a). Ends with the proclamation of the Kingdom of Italy (1861)',
                '撒丁王国，自与奥地利交换（1720年）起算，岛与萨伏依诸邦合并，与萨伏依公国共主（v1.15）至1847年“完全合并”。法军征服皮埃蒙特（1798—1814年）'
                '使宫廷迁岛：失首都而保有领土（§3.3a）。1861年意大利王国宣告成立而止')],
    'P00877': [('Kingdom of Naples under Charles of Bourbon (Charles VII), who conquered it from Austria (1734) and was recognised by the Treaty of Vienna (1735); his son Ferdinand IV followed. In personal union with Sicily (v1.15). '
                'The Parthenopean Republic (1799) held Naples for months while the king held Sicily: capital lost, territory held (§3.3a). '
                'Ends with the French conquest and Joseph Bonaparte (1806, R2)',
                '波旁之查理（查理七世）治下之那不勒斯王国，其于1734年自奥地利征服，1735年维也纳条约承认；子斐迪南四世继之。与西西里共主（v1.15）。帕滕诺佩共和国（1799年）据那不勒斯数月而国王据西西里：'
                '失首都而保有领土（§3.3a）。1806年法军征服、约瑟夫·波拿巴而止（R2）')],
    'P00878': [('Kingdom of Sicily under Charles of Bourbon (Charles V, crowned at Palermo 1735), the island kingdom returned to an independent Bourbon line after the Austrian '
                'interlude (1720–1734, a Stage 7 candidate), in personal union with Naples until 1806 (v1.15). Ferdinand III ruled it from Palermo through the French era with British protection. '
                'Ends with the union with Naples as the Kingdom of the Two Sicilies (1816, R1)',
                '波旁之查理（查理五世，1735年于巴勒莫加冕）治下之西西里王国（1735年），经奥地利时期（1720—1734年，第7阶段候选）后复归独立之波旁一系。斐迪南三世在英国保护下于巴勒莫'
                '度过法国时代。1816年与那不勒斯合为两西西里王国而止（R1）')],
    'P00907': [('Cisalpine Republic, created by Napoleon from the Transpadane and Cispadane republics (1797), a French client state; renamed '
                'the Italian Republic (1802; whether that renaming is a new polity is reviewed in B4, v1.7). Whether client states of this kind meet I2 is a 2.14 item',
                '山南共和国，拿破仑合波河以北与波河以南共和国而成（1797年），为法国附庸国；1802年改称意大利共和国（是否为新政体于B4依v1.7审查）。此类附庸国是否合I2留待2.14')],
    'P00908': [('Ligurian Republic, the French client state that replaced the Republic of Genoa (1797); annexed by France (1805). Whether '
                'client states of this kind meet I2 is a 2.14 item',
                '利古里亚共和国，取代热那亚共和国之法国附庸国（1797年）；1805年为法国兼并。此类附庸国是否合I2留待2.14')],
    'P00909': [('Gozitan Nation, set up when Gozo expelled its French garrison (1798) and governed itself under Saverio Cassar in the name of '
                'Ferdinand III of Sicily, who was nominal sovereign. Ends with the British takeover (1801)',
                '戈佐国：1798年戈佐驱逐法军后，由萨韦里奥·卡萨尔以西西里国王斐迪南三世（名义君主）之名自治。1801年英国接管而止')],
}
N['P00646'] = [(N['P00646'][0][0] + ('. The march of Dragoș and Sas (1346–1359) had Hungarian-appointed voivodes (I5 V1 fails). The end date is '
                                     'only the first stage: Moldavia stayed under its own voivodes as an Ottoman tributary, so the span is extended '
                                     'to 1711 and beyond in G09 (roadmap 2.12)'
                                     if MOLDAVIA_START == 1359 else
                                     '. The end date is only the first stage: the span is extended to 1711 and beyond in G09 (roadmap 2.12)'),
                '摩尔达维亚公国，自博格丹一世越喀尔巴阡山反抗匈牙利（1359年）、独立起算。德拉戈什与萨斯之边区（1346—1359年）的总督由匈牙利国王任命'
                '（I5 V1不合）。此止年仅为第一阶段：摩尔达维亚作为奥斯曼纳贡国仍由自己的总督统治，故将于G09延至1711年及以后（路线图2.12）'
                if MOLDAVIA_START == 1359 else
                '摩尔达维亚公国，自德拉戈什所建边区（1346年）起算，其总督由匈牙利国王任命。此止年仅为第一阶段：将于G09延至1711年及以后（路线图2.12）')]
if SPAIN_1700 == 'merge':
    N['P00773'] = [('Monarchy of Spain, from the accession of Charles I to Castile and Aragon (1516). A composite monarchy until the Nueva Planta '
                    'decrees (1707–1716); the Bourbon succession (1700) kept the same monarchy (R2 internal). A gap (1808–1813) follows the Bayonne '
                    'abdications and the installation of Joseph Bonaparte. Ends with the First Republic (1873)',
                    '西班牙君主国，自查理一世继承卡斯蒂利亚与阿拉贡（1516年）起算。至新基本法令（1707—1716年）前为复合君主国；1700年波旁继位仍为同一君主国'
                    '（R2内部）。巴约讷退位与约瑟夫·波拿巴被扶立后有中断（1808—1813年）。1873年第一共和国而止'),
                   ('After a gap (1808–1813), Ferdinand VII returned (1813–1814). Ends with the First Republic (1873)',
                    '经中断（1808—1813年）后费尔南多七世复位（1813—1814年）。1873年第一共和国而止')]
    N.pop('P00855', None)
if SERBIAN_EMPIRE == 'merge':
    N['P00497'] = [('Medieval Serbian state: the Grand Principality of Raška under the Vukanović house from Vukan (1091), often a Byzantine vassal keeping '
                    'its own rulers (I5); Stefan Nemanja (1166/1168) belonged to the same house (R2 internal). Stefan Nemanjić was crowned king (1217) '
                    'and Stefan Dušan emperor (1346): changes of the ruler\'s title by the same regime (v1.7). Ends with the death of Stefan Uroš V '
                    '(1371), after which the great nobles ruled as independent lords. The label (Kingdom of Serbia) is kept until the 2.14 name calibration',
                    '中世纪塞尔维亚国家：弗卡诺维奇家族自弗坎（1091年）起统治之拉什卡大公国，常为拜占庭藩属而仍保自己统治者（I5）；斯特凡·奈马尼亚（1166/1168年）出自同一'
                    '家族（R2内部）。斯特凡·奈马尼奇称王（1217年）、斯特凡·杜尚称帝（1346年）均为同一政权之君主称号变更（v1.7）。1371年斯特凡·乌罗什五世死、诸大贵族各自为政而止。名称（塞尔维亚王国）暂留，待2.14名称校准')]
if MORAVIAN_DESPOTATE == 'merge':
    N['P00669'] = [('Moravian Serbia, from the rise of Prince Lazar after the fall of Dušan\'s empire (1371). Ottoman vassalage after Kosovo (1389) '
                    'left the Lazarević princes their own succession and army (I5). Stefan Lazarević became despot (1402), a change of title by '
                    'the same regime (v1.7), and was a Hungarian vassal from 1403. Đurađ Branković, Lazar\'s grandson through his daughter, '
                    'succeeded (1427, §3.2). Ends with the Ottoman capture of Smederevo (1439)',
                    '摩拉维亚塞尔维亚，自杜尚帝国瓦解后拉扎尔公爵崛起（1371年）起算。科索沃之战（1389年）后的奥斯曼藩属地位未改拉扎列维奇诸公自主继承与军队（I5）。'
                    '斯特凡·拉扎列维奇为专制君主（1402年），为同一政权之称号变更（v1.7），1403年起为匈牙利封臣。拉扎尔外孙杜拉德·布兰科维奇继位（1427年，§3.2）。'
                    '1439年奥斯曼攻陷斯梅代雷沃而止'),
                   ('After a gap (1439–1444: Ottoman rule), Đurađ Branković was restored by the Peace of Szeged (1444). Ends with the Ottoman '
                    'conquest of Smederevo (1459); the Hungarian Despotate that followed (1458–1537) is a Stage 7 candidate',
                    '经中断（1439—1444年：奥斯曼统治）后，杜拉德·布兰科维奇依塞格德和约复位（1444年）。1459年奥斯曼征服斯梅代雷沃而止；其后之匈牙利属专制国'
                    '（1458—1537年）为第7阶段候选')]
    N.pop('P00696', None)
else:
    N['P00669'] = [('Moravian Serbia, from the rise of Prince Lazar after the fall of Dušan\'s empire (1371); Ottoman vassalage after Kosovo (1389) '
                    'left his successors their own succession and army (I5). Ends when Stefan Lazarević became despot (1402)',
                    '摩拉维亚塞尔维亚，自杜尚帝国瓦解后拉扎尔公爵崛起（1371年）起算；科索沃之战（1389年）后的奥斯曼藩属地位未改其继承人自主继承与军队（I5）。'
                    '1402年斯特凡·拉扎列维奇为专制君主而止')]
    N['P00696'] = [('Serbian Despotate, from the title of despot given to Stefan Lazarević (1402); Hungarian vassal from 1403, restored by '
                   'Đurađ Branković after the Ottoman capture of Smederevo (1439–1444). Ends with the Ottoman conquest (1459)',
                   '塞尔维亚专制国，自斯特凡·拉扎列维奇受专制君主称号（1402年）起算；1403年起为匈牙利封臣；1439年奥斯曼攻陷斯梅代雷沃后，杜拉德·布兰科维奇于1444年复国。'
                   '1459年奥斯曼征服而止')]
if MILAN == 'split' and 'AMB' not in NEW:
    raise SystemExit('Ambrosian Republic not created')

if NOTES:
    live = alive()
    for pid, notes in N.items():
        if pid in live:
            sp = d.spans(pid)
            if len(sp) != len(notes):
                raise SystemExit(f'{pid}: {len(sp)} spans but {len(notes)} notes')
            for s, (en, zh) in zip(sp, notes):
                span(pid, int(s['span_no']), note_en=en, note_zh=zh)
    for pid in B3 + list(NEW.values()):
        if pid in live:
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))
    if 'P00670' in live:
        span('P00670', certainty=DIS)

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm('P00660', 'alternative', 'Republic of Dubrovnik', '杜布罗夫尼克共和国')
    nm('P00787', 'alternative', 'Order of Saint John on Malta', '马耳他圣约翰修会')
    nm('P00870', 'alternative', 'Piedmont-Sardinia', '皮埃蒙特—撒丁')
    nm('P00685', 'alternative', 'Visconti-Sforza Milan', '维斯孔蒂—斯福尔扎治下米兰')
    if MORAVIAN_DESPOTATE == 'merge':
        nm('P00669', 'historiographic', 'Principality of Moravian Serbia', '摩拉维亚塞尔维亚公国', 1371, 1402)
    if TUSCANY == 'merge':
        nm('P00788', 'historiographic', 'Duchy of Florence', '佛罗伦萨公国', 1532, 1569)
    if SERBIAN_EMPIRE == 'merge':
        nm('P00497', 'historiographic', 'Serbian Empire', '塞尔维亚帝国', 1346, 1371)
    if SPAIN_1700 == 'merge':
        nm('P00773', 'historiographic', 'Kingdom of Spain (Bourbon)', '西班牙王国（波旁）', 1700, 1873)

# ---- attribute ranges clipped to spans (after merges and gaps) ------------------------------------------------------
for pid in alive() & (set(B3) | set(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')

# ---- D10/D11 unions -------------------------------------------------------------------------------------------------------
live = alive()
if UNIONS:
    if {'P00702', 'P00867'} <= live:
        d.add_union('Savoy and Sicily', '萨伏依—西西里联合', [('P00702', 1713, 1720), ('P00867', 1713, 1720)], source=W,
                    note_en='Victor Amadeus II ruled Sicily from 1713 until the exchange for Sardinia (1720).',
                    note_zh='维托里奥·阿梅迪奥二世自1713年起兼治西西里，至1720年换取撒丁止。')
    if {'P00702', 'P00870'} <= live:
        d.add_union('Savoy and Sardinia', '萨伏依—撒丁联合', [('P00702', 1720, 1847), ('P00870', 1720, 1847)], source=W,
                    note_en='The Duchy of Savoy and the Kingdom of Sardinia kept separate laws until the Perfect Fusion (1847).',
                    note_zh='萨伏依公国与撒丁王国各保法律，至1847年“完全合并”。')
    if {'P00539', 'P00521', 'P00729'} <= live and NAPLES_1442:
        d.add_union('Aragon, Sicily and Naples (Alfonso V)', '阿拉贡—西西里—那不勒斯联合（阿方索五世）',
                    [('P00539', 1442, 1458), ('P00521', 1442, 1458), ('P00729', 1442, 1458)], source=W,
                    note_en='Alfonso V held all three crowns; Naples passed to his natural son Ferdinand I in 1458.',
                    note_zh='阿方索五世兼领三王冠；1458年那不勒斯归其庶子斐迪南一世。')
if UNIONS and {'P00877', 'P00878'} <= live:
    d.add_union('Naples and Sicily (Bourbon)', '那不勒斯—西西里联合（波旁）', [('P00877', 1735, 1806), ('P00878', 1735, 1806)], source=W,
                note_en='Charles of Bourbon and Ferdinand IV/III held both crowns; the kingdoms were united as the Two Sicilies in 1816.',
                note_zh='波旁之查理与斐迪南四世（三世）兼领两王冠；1816年合为两西西里王国。')
if 'SN' in NEW:
    mem = [(NEW['SN'], 1504, 1707), ('P00539', 1504, 1516)]
    mem += [('P00773', 1516, 1700), ('P00855', 1700, 1707)] if 'P00855' in live else [('P00773', 1516, 1707)]
    d.add_union('Naples under the Spanish crown', '西班牙王室治下之那不勒斯联合', mem, source=W,
                note_en='Ferdinand II and his Habsburg and Bourbon successors ruled Naples through viceroys until the Austrian conquest (1707).',
                note_zh='斐迪南二世及其哈布斯堡、波旁继承人经总督统治那不勒斯，至1707年奥军征服。')
if ESTE_UNION and {'P00725', 'P00739'} <= live:
    d.add_union('Este lands (Modena and Ferrara)', '埃斯特领地联合（摩德纳与费拉拉）', [('P00725', 1471, 1597), ('P00739', 1471, 1597)], source=W,
                note_en='Borso d\'Este and his successors held both duchies until Ferrara reverted to the papacy (1597).',
                note_zh='博尔索·德斯特及其继承人兼领两公国，至1597年费拉拉归教廷。')

# ---- D15 relations ---------------------------------------------------------------------------------------------------------
if RELATIONS:
    live = alive()

    def rel(a, b, y, en='', zh='', t='succeeded_by', end=''):
        if a in live and b in live and a != b:
            d.add_relation(a, b, t, start=y, end=end, source=W, note_en=en, note_zh=zh)
    emp = 'P00645' if SERBIAN_EMPIRE == 'separate' else 'P00497'
    mor = 'P00669'
    if SERBIAN_EMPIRE == 'separate':
        rel('P00497', 'P00645', 1346, "Stefan Dušan's proclamation as emperor", '斯特凡·杜尚称帝')
        for t in ('P00668', mor, 'P00670'):
            rel('P00645', t, 1371, "Breakup of the empire after Uroš V's death", '乌罗什五世死后帝国瓦解')
    else:
        for t in ('P00668', mor, 'P00670'):
            rel('P00497', t, 1371, "Breakup of the empire after Uroš V's death", '乌罗什五世死后帝国瓦解')
    if MORAVIAN_DESPOTATE != 'merge':
        rel('P00669', 'P00696', 1402, 'Title of despot', '专制君主称号')
    rel('P00668', OTT, 1371, 'Vassal of Bayezid I', '巴耶塞特一世之封臣', t='vassal_of', end=1395)
    rel(mor, OTT, 1389, 'Vassal after Kosovo (until 1402)', '科索沃战后为封臣（至1402年）', t='vassal_of', end=1402)
    rel('P00696' if MORAVIAN_DESPOTATE != 'merge' else mor, HUN, 1403, 'Stefan Lazarević became a vassal of Sigismund (Tata, 1403)',
        '斯特凡·拉扎列维奇成为西吉斯蒙德之封臣（塔塔，1403年）', t='vassal_of', end=1459)
    rel('P00909', 'P00878', 1798, 'Governed in the name of Ferdinand III of Sicily', '以西西里国王斐迪南三世之名治理', t='vassal_of', end=1801)
    rel('P00660', HUN, 1358, 'Treaty of Zadar; protection until 1526', '扎达尔条约；1526年前受保护', t='vassal_of', end=1526)
    rel('P00660', OTT, 1458, 'Annual tribute; own government kept (I5)', '岁贡；保有自己政府（I5）', t='vassal_of', end=1808)
    rel('P00609', 'P00729', 1442, "Alfonso V's conquest (R2)", '阿方索五世征服（R2）')
    rel('P00521', 'P00867', 1713, 'Treaty of Utrecht', '乌得勒支和约')
    if MILAN == 'split':
        rel('P00685', NEW['AMB'], 1447, 'Republic proclaimed at the death of Filippo Maria Visconti', '菲利波·马里亚·维斯孔蒂死后宣告共和')
    if SPANISH_NAPLES == 'add':
        rel('P00729', NEW['SN'], 1501, 'Franco-Spanish partition (1501); Spanish conquest completed 1503, Treaty of Lyon 1504 (R2)', '法西瓜分（1501年）；1503年西班牙完成征服，1504年里昂条约（R2）')
    rel('P00502', 'P00908', 1797, 'French occupation; Ligurian Republic', '法军占领；利古里亚共和国')

# ---- retired IDs that pointed at a polity now merged away are re-pointed ----------------------------------------------------
gone = {r['id']: r['replaced_by'] for r in d.t['retired_ids'] if r['session'] == 'S46'}
for r in d.t['retired_ids']:
    while r['replaced_by'] in gone and gone[r['replaced_by']]:
        d._note('set_retired', r['id'], f'replaced_by {r["replaced_by"]} -> {gone[r["replaced_by"]]} (that polity was merged)', W)
        r['replaced_by'] = gone[r['replaced_by']]; d._touch('retired_ids')

d.save()
