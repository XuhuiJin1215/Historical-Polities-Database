"""S25 — Stage 2.6, regional pass G03, batch B3: South Asia c. 1200–1700 (47 polities).

The Delhi sultanates and the Mughals, the regional sultanates, Vijayanagara, the Rajput states, Nepal, Sri Lanka, the
Nayakas, Bhutan, Sikkim and the Marathas. Spans checked against English Wikipedia. Rules applied: R2 (with the v1.10 title
rule), §3.2, §3.3, §3.3a, I1, I2, I5, A.3/A.7.
Decisions are switches below (see notes/sessions/2026-11-02-S25-G03-B3.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S25_G03_B3.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S25) -----------------------------------------------------------------------------------------
R2_V111 = True            # D1 (Xuhui, v1.11): internal takeovers are phases unless historiography treats the new house as a distinct
                          #     state: Vijayanagara one polity; Bengal 1352–1538 + 1554–1576; Malwa 1401–1531 + Qadir Shah 1537–1542 +
                          #     Baz Bahadur 1555–1562; Kashmir 1339–1586; Mysore to 1799 (Hyder Ali, Tipu inside)
REVERT_V111 = True        # D1b (v1.11): Qi, Johor, Khiva merged back; the Delhi dynasties become one Delhi Sultanate (1206–1526);
                          #     Bukhara stays split at 1785 (separate state articles)
END_NOTES = True          # D11 (v1.11): end notes with "Nominally continued until …" for protectorate / puppet ends
ADD_MISSING = True        # D2: add Ahom kingdom (1228–1826), Kashmir Sultanate (1339–1586), Vaghelas (1244–1304),
                          #     Sitawaka (1521–1594), Ladakh (1460–1834), Zamorins of Calicut (c. 1124–1766)
MUGHAL = True             # D3 (Xuhui): no gap 1540–1555 (Mughal princes held Kabul and Kandahar, §3.3a); Sur rows removed
MUGHAL_1803 = True        # D3b: Mughal Empire ends 1803 (British capture of Delhi; emperor a Company pensioner, I2) rather than 1857
MALLA_SPLIT = True        # D4: Malla Nepal partitioned 1482: Kantipur (Kathmandu) 1482–1768, Bhaktapur 1482–1769, Lalitpur 1620–1768
NEPAL_MERGE = True        # D5: Gorkha Kingdom (1559–1768) and Kingdom of Nepal are one polity (1768 = conquest of the valley, capital move, §3.2)
SINHALA_MERGE = True      # D6: Dambadeniya and Gampola are one Sinhalese kingdom (capital moves of the same house, §3.2)
EURO_VASSALS = True       # D7: Kotte ends 1551 and Jaffna 1591 (Portuguese-installed kings, I2/V1); Jaffna gap 1450–1467 (Kotte conquest)
MYSORE = True             # D8 (v1.11): Mysore one polity to 1799; Hyder Ali effective ruler 1761–1782, Tipu Sultan 1782–1799
SIKKIM_1861 = True        # D9: Sikkim ends 1861 (Treaty of Tumlong, British protectorate; Political Officer ran the administration, I2 v1.9)
SMALL_FIXES = True        # D10: Gujarat Sultanate from 1407; Jaunpur to 1479; Kamata to 1498; Koch to 1773; Lohara gap 1320–1323, end 1339

d = Data('.', session='S25')
W = 'enwiki'


def new_polity(parent, *, fields, start, end, phase_en, phase_zh, note_en, note_zh, attrs=(), reason, sp='', ep='', tier='A'):
    rat = next(r for r in d.t['ratings'] if r['scope_id'] == parent)
    grades = {k: rat[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    f = {'region_id': 'reg.south_asia', 'present_day_codes': 'IND', 'evidence_tier': tier}
    f.update(fields)
    nid = d.add_polity(fields=f, spans=[{'start': start, 'end': end, 'start_precision': sp, 'end_precision': ep,
                                         'note_en': note_en, 'note_zh': note_zh}],
                       phases=[{'name_en': phase_en, 'name_zh': phase_zh, 'start': start, 'end': end}],
                       ratings=grades, attributes=list(attrs), source=W, reason_en=reason)
    d._say(f'{nid} {d.label(nid)}: grades copied from {parent} as a placeholder; review in Stage 3')
    return nid


def kings(pid, rows, title, precision=''):
    for row in rows:
        n, z, s, e = row[:4]
        role = row[4] if len(row) > 4 else 'monarch'
        d.add_ruler(pid, role=role, title_id=title, name_en=n, name_zh=z, start=s, end=e, start_precision=precision,
                    end_precision=precision, source=W, reason='ruler per English Wikipedia')


def drop_rulers(pid, pred, reason):
    for r in d.rulers(pid):
        if pred(r):
            d.delete_ruler(r['ruler_id'], source=W, reason=reason)


def clip_rulers(pid, start=None, end=None):
    for r in d.rulers(pid):
        if end is not None and r['end'] and int(r['end']) > end and int(r['start']) <= end:
            d.set_ruler(r['ruler_id'], end=end, source=W, reason='clipped to the span (A.7)')
        if start is not None and int(r['start']) < start and (not r['end'] or int(r['end']) >= start):
            d.set_ruler(r['ruler_id'], start=start, source=W, reason='clipped to the span (A.7)')


def q(pid, en, zh):
    d.set_polity(pid, qualifier_en=en, qualifier_zh=zh, source=W)


_split = d.split


def _split_named(pid, at, *, new, **kw):
    P = d.polity(pid)
    new = {'name_en': P['name_en'], 'name_zh': P['name_zh'], **new}
    return _split(pid, at, new=new, **kw)


d.split = _split_named

HINDU = {'attribute': 'religion', 'value_id': 'rel.hinduism', 'role': 'official'}

# ======================================================================================================================
# D1 house changes inside long-lived states (R2)
# ======================================================================================================================
if R2_V111:
    # --- Vijayanagara: one polity, four dynasties as historiographic names ---
    d.set_ruler('R013215', role='effective_ruler', source=W, reason='regent of the Saluva kings (1491–1503)')
    d.set_ruler('R013221', role='effective_ruler', source=W, reason='regent of Sadasiva Raya (1542–1565)')
    for n, z, a, b in (('Sangama dynasty', '桑伽马王朝', 1336, 1485), ('Saluva dynasty', '萨鲁瓦王朝', 1485, 1505),
                       ('Tuluva dynasty', '图卢瓦王朝', 1505, 1570), ('Aravidu dynasty', '阿拉维杜王朝', 1570, 1646)):
        d.add_name('P00640', 'historiographic', n, z, start=a, end=b, source=W)
    d.set_span('P00640', source=W, note_en='One empire across the Sangama, Saluva (1485), Tuluva (1505) and Aravidu (1570) dynasties, each of '
               'which came to power from inside the state (v1.11)', note_zh='一个帝国，历桑伽马、萨鲁瓦（1485）、图卢瓦（1505）、阿拉维杜（1570）诸王朝，均自国内掌权（v1.11）')

    # --- Bengal: 1352–1538 one polity; 1554–1576 a new polity ---
    d.set_span('P00656', end=1538, drop_phases=True, source=W,
               note_en='Ilyas Shahi, Ganesha (1414–1435), restored Ilyas Shahi (1435), Habshi (1487) and Hussain Shahi (1494) sultans, all taking power '
                       'from inside the state (v1.11); ended by Sher Shah Suri’s conquest (1538/39)',
               note_zh='伊利亚斯沙希、加内沙（1414—1435）、复辟伊利亚斯沙希（1435）、哈布希（1487）、侯赛因沙希（1494）诸苏丹，皆自国内掌权（v1.11）；1538/39年舍尔沙·苏里征服而终')
    for n, z, a, b in (('Ilyas Shahi dynasty', '伊利亚斯沙希王朝', 1352, 1414), ('House of Ganesha', '加内沙家族', 1414, 1435),
                       ('Ilyas Shahi dynasty', '伊利亚斯沙希王朝', 1435, 1487), ('Habshi dynasty', '哈布希王朝', 1487, 1494),
                       ('Hussain Shahi dynasty', '侯赛因沙希王朝', 1494, 1538)):
        d.add_name('P00656', 'historiographic', n, z, start=a, end=b, source=W)
    late = [r['ruler_id'] for r in d.rulers('P00656') if int(r['start']) >= 1554]
    ben2 = new_polity('P00656', fields={'name_en': 'Bengal Sultanate', 'name_zh': '孟加拉苏丹国', 'qualifier_en': 'Muhammad Shahi and Karrani',
                                        'qualifier_zh': '穆罕默德沙希与卡拉尼', 'present_day_codes': 'BGD;IND',
                                        'founder_en': 'Shamsuddin Muhammad Shah', 'founder_zh': '沙姆苏丁·穆罕默德沙'},
                      start=1554, end=1576, phase_en='Afghan sultans of Bengal', phase_zh='孟加拉阿富汗诸苏丹',
                      note_en='The Sur governor Muhammad Khan declared independence (1554); the Karrani took power from inside (1564); ended by '
                              'the Mughal victory at Rajmahal (1576)',
                      note_zh='1554年苏尔总督穆罕默德汗独立；1564年卡拉尼自内部掌权；1576年莫卧儿于拉杰默哈尔获胜而终',
                      reason='new sultanate after the Sur conquest (different house after a 16-year gap, §3.3)')
    d.move_rulers(late, ben2, source=W, reason='Bengal Sultanate 1554–1576')
    d.add_relation(ben2, 'P00656', 'restoration_of', source=W)

    # --- Malwa: Ghurid + Khalji one polity to 1531; Qadir Shah and Baz Bahadur new ---
    d.set_span('P00695', end=1531, drop_phases=True, source=W,
               note_en='Ghurid (1401) and Khalji (1436, from inside the state, v1.11) sultans; annexed by Bahadur Shah of Gujarat (1531)',
               note_zh='古尔（1401）与卡尔吉（1436，自国内掌权，v1.11）诸苏丹；1531年为古吉拉特巴哈杜尔沙吞并')
    for n, z, a, b in (('Ghurid dynasty', '古尔王朝', 1401, 1436), ('Khalji dynasty', '卡尔吉王朝', 1436, 1531)):
        d.add_name('P00695', 'historiographic', n, z, start=a, end=b, source=W)
    d.set_ruler('R013920', role='effective_ruler', source=W, reason='Rajput minister in power 1519–1527')
    drop_rulers('P00695', lambda r: r['name_en'] in ('Bahadur Shah', 'Hindal Mirza', 'Miran Muhammad Shah I', "Shuja'at Khan", 'Isa Khan'),
                'Gujarati, Mughal or Sur ruler of Malwa (A.3)')
    qr = [r['ruler_id'] for r in d.rulers('P00695') if r['name_en'] == 'Qadir Shah']
    br = [r['ruler_id'] for r in d.rulers('P00695') if r['name_en'] == 'Baz Bahadur']
    qs = new_polity('P00695', fields={'name_en': 'Malwa Sultanate', 'name_zh': '马尔瓦苏丹国', 'qualifier_en': 'Qadir Shah', 'qualifier_zh': '卡迪尔沙',
                                      'founder_en': 'Qadir Shah', 'founder_zh': '卡迪尔沙'}, start=1537, end=1542, phase_en='Qadir Shah', phase_zh='卡迪尔沙',
                    note_en='Mallu Khan made himself sultan after the Gujarati and Mughal occupations (1537); conquered by Sher Shah (1542)',
                    note_zh='古吉拉特与莫卧儿占领后马卢汗自立为苏丹（1537）；1542年为舍尔沙所灭', reason='new house after a gap (§3.3)')
    bb = new_polity('P00695', fields={'name_en': 'Malwa Sultanate', 'name_zh': '马尔瓦苏丹国', 'qualifier_en': 'Baz Bahadur', 'qualifier_zh': '巴兹·巴哈杜尔',
                                      'founder_en': 'Baz Bahadur', 'founder_zh': '巴兹·巴哈杜尔'}, start=1555, end=1562, phase_en='Baz Bahadur', phase_zh='巴兹·巴哈杜尔',
                    note_en='Baz Bahadur, son of the Sur governor Shuja’at Khan, declared himself sultan (1555); conquered by Akbar (1562)',
                    note_zh='苏尔总督舒贾特汗之子巴兹·巴哈杜尔自立为苏丹（1555）；1562年为阿克巴所灭', reason='new house after a gap (§3.3)')
    d.move_rulers(qr, qs, source=W, reason='Qadir Shah'); d.move_rulers(br, bb, source=W, reason='Baz Bahadur')
    d.add_relation(qs, 'P00695', 'restoration_of', source=W); d.add_relation(bb, 'P00695', 'restoration_of', source=W)
    d.add_lineage('Malwa Sultanate', '马尔瓦苏丹国', ['P00695', qs, bb], source=W)

if REVERT_V111:
    # Qi
    d.merge('P00045', 'P01361', source=W, reason_en='v1.11: the Tian were Qi’s own ministers and the state continued (internal takeover)',
            reason_zh='v1.11：田氏为齐国之臣，国家延续（内部夺权）')
    d.join_spans('P00045', source=W, reason='Qi is one polity (v1.11)')
    d.set_polity('P00045', name_en='Qi', name_zh='齐', lineage_id='', source=W)
    for L in [l for l in d.t['lineages'] if l['lineage_id'] == 'L0001']:
        d.t['lineages'].remove(L); d._note('delete_row', 'L0001', 'lineage Qi (Jiang Qi, Tian Qi) removed: one polity again (v1.11)', W)
    d._touch('lineages')
    d.add_name('P00045', 'historiographic', 'Jiang Qi', '姜齐', start=-1046, end=-386, source=W)
    d.add_name('P00045', 'historiographic', 'Tian Qi', '田齐', start=-386, end=-221, source=W)
    # Johor
    d.merge('P00785', 'P01366', source=W, reason_en='v1.11: the Bendahara took over the existing sultanate (internal takeover)',
            reason_zh='v1.11：宰相家族接管既有苏丹国（内部夺权）')
    d.join_spans('P00785', source=W, reason='Johor is one polity (v1.11)')
    d.set_polity('P00785', qualifier_en='', qualifier_zh='', source=W)
    d.add_name('P00785', 'historiographic', 'Malacca dynasty', '马六甲王朝', start=1528, end=1699, source=W)
    d.add_name('P00785', 'historiographic', 'Bendahara dynasty', '宰相王朝', start=1699, end=1718, source=W)
    d.add_name('P00785', 'historiographic', 'Bendahara dynasty', '宰相王朝', start=1722, end=1824, source=W)
    # Khiva
    d.merge('P00768', 'P01368', source=W, reason_en='v1.11: the Qongrat inaqs took over the existing khanate (internal takeover)',
            reason_zh='v1.11：弘吉剌惕伊纳克接管既有汗国（内部夺权）')
    d.join_spans('P00768', source=W, reason='Khiva is one polity (v1.11)')
    d.set_polity('P00768', qualifier_en='', qualifier_zh='', source=W)
    d.set_span('P00768', source=W, note_en='Arabshahid khans to c. 1728, then Chinggisid khans set up by Uzbek tribal leaders; the Qongrat inaqs held '
               'power from 1770 and took the title khan in 1804 (internal takeover, v1.11); Russian protectorate from 1873 (I2). Nominally continued '
               'until 1920 (Khorezm People’s Soviet Republic)',
               note_zh='约1728年前为阿拉布沙王朝，此后为乌兹别克部落首领所立之成吉思汗系汗；1770年起弘吉剌惕伊纳克掌权，1804年称汗（内部夺权，v1.11）；1873年起为俄国保护国（I2）。名义上延续至1920年（花剌子模人民苏维埃共和国）')
    d.add_name('P00768', 'historiographic', 'Qongrat dynasty', '弘吉剌惕王朝', start=1804, end=1873, source=W)
    # Delhi Sultanate
    d.set_span('P00631', end=1414, source=W)
    for a in ('P00612', 'P00631', 'P00700', 'P00724'):
        d.merge('P00562', a, source=W, reason_en='v1.11: Delhi Sultanate dynasties took power from inside the state',
                reason_zh='v1.11：德里苏丹国诸王朝自国内掌权')
        d.join_spans('P00562', source=W, reason='Delhi Sultanate is one polity (v1.11)')
    d.set_polity('P00562', name_en='Delhi Sultanate', name_zh='德里苏丹国', source=W)
    for n, z, a, b in (('Mamluk dynasty', '马穆鲁克王朝', 1206, 1290), ('Khalji dynasty', '卡尔吉王朝', 1290, 1320),
                       ('Tughlaq dynasty', '图格鲁克王朝', 1320, 1414), ('Sayyid dynasty', '赛义德王朝', 1414, 1451), ('Lodi dynasty', '洛迪王朝', 1451, 1526)):
        d.add_name('P00562', 'historiographic', n, z, start=a, end=b, source=W)
    d.set_span('P00562', source=W, note_en='One sultanate across the Mamluk, Khalji (1290), Tughlaq (1320), Sayyid (1414) and Lodi (1451) dynasties, each '
               'taking power from inside (v1.11); Timur sacked Delhi (1398) and Daulat Khan Lodi held it 1413–1414; ended by Babur at Panipat (1526)',
               note_zh='一个苏丹国，历马穆鲁克、卡尔吉（1290）、图格鲁克（1320）、赛义德（1414）、洛迪（1451）诸王朝，皆自国内掌权（v1.11）；1398年帖木儿洗劫德里，1413—1414年道拉特汗·洛迪据之；1526年巴布尔于帕尼帕特灭之')

# ======================================================================================================================
# D2 missing polities
# ======================================================================================================================
if ADD_MISSING:
    ahom = new_polity('P00640', fields={'name_en': 'Ahom Kingdom', 'name_zh': '阿洪王国', 'founder_en': 'Sukaphaa', 'founder_zh': '苏卡法'},
                      start=1228, end=1826, phase_en='Kingdom of Assam', phase_zh='阿萨姆王国',
                      note_en='Founded by Sukaphaa (1228) in the Brahmaputra valley; ended by the Burmese invasion (1817) and the Treaty of '
                              'Yandabo (1826); Purandar Singha’s British-protected principality (1833–1838) is not counted (I2)',
                      note_zh='1228年苏卡法建于布拉马普特拉河谷；1817年缅甸入侵、1826年《扬达波条约》而终；1833—1838年布兰达尔·辛哈之英国保护公国不计（I2）',
                      reason='missing polity (I1; enwiki Ahom kingdom)')
    kings(ahom, (('Sukaphaa', '苏卡法', 1228, 1268), ('Suhungmung', '苏洪蒙', 1497, 1539), ('Pratap Singha', '普拉塔普·辛哈', 1603, 1641),
                 ('Gadadhar Singha', '加达塔尔·辛哈', 1681, 1696), ('Rudra Singha', '鲁德拉·辛哈', 1696, 1714),
                 ('Chandrakanta Singha', '钱德拉坎塔·辛哈', 1811, 1818), ('Purandar Singha', '布兰达尔·辛哈', 1818, 1819),
                 ('Chandrakanta Singha', '钱德拉坎塔·辛哈', 1819, 1821), ('Jogeswar Singha', '约盖斯瓦尔·辛哈', 1821, 1822)), 'title.king')

    sm = new_polity('P00682', fields={'name_en': 'Kashmir Sultanate', 'name_zh': '克什米尔苏丹国', 'present_day_codes': 'IND;PAK',
                                      'founder_en': 'Shah Mir', 'founder_zh': '沙米尔'},
                    start=1339, end=1586, phase_en='Shah Mir and Chak sultans', phase_zh='沙米尔与查克诸苏丹',
                    note_en='Shah Mir took power after Kota Rani (1339); the Chaks, Kashmiri nobles, deposed the Shah Mir line in 1561 (internal, '
                            'v1.11); Mughal conquest 1586 (Yakub Shah surrendered 1589)',
                    note_zh='1339年沙米尔继科塔·拉尼掌权；1561年克什米尔贵族查克氏废沙米尔系（内部，v1.11）；1586年莫卧儿征服（叶尔孤卜沙1589年投降）',
                    reason='missing polity (I1; enwiki Kashmir Sultanate)')
    d.add_gap(sm, last_year=1540, resume_year=1551, source=W, reason_en='Mirza Haidar Dughlat ruled for Humayun through puppet sultans (V1)',
              note_en='Shah Mir sultans again after Mirza Haidar’s death (1551; §3.3); Chak dynasty from 1561 (v1.11); Mughal conquest 1586',
              note_zh='1551年米尔扎·海达尔死后沙米尔系复位（§3.3）；1561年起查克王朝（v1.11）；1586年莫卧儿征服')
    d.set_span(sm, 2, end=1586, source=W)
    kings(sm, (('Shams-ud-Din Shah Mir', '沙姆斯丁·沙米尔', 1339, 1342), ('Sikandar Butshikan', '西坎达尔', 1389, 1413),
               ('Zain-ul-Abidin', '扎因-乌尔-阿比丁', 1418, 1470), ('Habib Shah', '哈比卜沙', 1557, 1561),
               ('Ghazi Shah Chak', '加齐沙·查克', 1561, 1563), ('Yusuf Shah Chak', '优素福沙·查克', 1579, 1586)), 'title.sultan')
    for n, z, a, b in (('Shah Mir dynasty', '沙米尔王朝', 1339, 1540), ('Shah Mir dynasty', '沙米尔王朝', 1551, 1561), ('Chak dynasty', '查克王朝', 1561, 1586)):
        d.add_name(sm, 'historiographic', n, z, start=a, end=b, source=W)
    d.add_relation('P01376', sm, 'succeeded_by', source=W)

    vag = new_polity('P00415', fields={'name_en': 'Vaghela Dynasty', 'name_zh': '瓦格拉王朝', 'founder_en': 'Visaladeva', 'founder_zh': '维沙拉提婆'},
                     start=1244, end=1304, phase_en='Vaghela Gujarat', phase_zh='瓦格拉古吉拉特', attrs=[HINDU],
                     note_en='Visaladeva took the Chaulukya throne (1244); ended by Alauddin Khalji’s conquest of Gujarat (1304)',
                     note_zh='1244年维沙拉提婆登遮娄其王位；1304年阿拉丁·卡尔吉征服古吉拉特而终', reason='missing polity (I1; enwiki Vaghela dynasty)')
    kings(vag, (('Visaladeva', '维沙拉提婆', 1244, 1262), ('Karna II', '迦尔纳二世', 1296, 1304)), 'title.king')
    d.add_relation('P01374', vag, 'succeeded_by', source=W)

    sit = new_polity('P00699', fields={'name_en': 'Kingdom of Sitawaka', 'name_zh': '悉达瓦卡王国', 'present_day_codes': 'LKA',
                                       'founder_en': 'Mayadunne', 'founder_zh': '摩耶杜奈'},
                     start=1521, end=1594, phase_en='Sitawaka', phase_zh='悉达瓦卡',
                     note_en='Carved out of Kotte by Mayadunne after the “Spoiling of Vijayabahu” (1521); disintegrated after Rajasinha I’s death (1594)',
                     note_zh='1521年“维阇耶巴忽之劫”后摩耶杜奈自科特分立；1594年拉贾辛哈一世死后瓦解', reason='missing polity (I1; enwiki Kingdom of Sitawaka)')
    kings(sit, (('Mayadunne', '摩耶杜奈', 1521, 1581), ('Rajasinha I', '拉贾辛哈一世', 1581, 1593)), 'title.king')
    d.add_relation(sit, 'P00699', 'split_from', start=1521, source=W)

    lad = new_polity('P00556', fields={'name_en': 'Kingdom of Ladakh', 'name_zh': '拉达克王国', 'qualifier_en': 'Namgyal dynasty',
                                       'qualifier_zh': '南嘉王朝', 'founder_en': 'Lhachen Bhagan', 'founder_zh': '拉钦·巴甘'},
                     start=1460, end=1834, phase_en='Namgyal Ladakh', phase_zh='南嘉拉达克',
                     note_en='Lhachen Bhagan founded the Namgyal line (1460); Zorawar Singh’s Dogra conquest made it a tributary of Jammu (1834) and it was annexed by 1842',
                     note_zh='1460年拉钦·巴甘建南嘉王朝；1834年多格拉将军佐拉瓦尔·辛格征服，沦为查谟藩属，1842年前被吞并',
                     reason='missing polity (I1; enwiki Namgyal dynasty of Ladakh)')
    kings(lad, (('Lhachen Bhagan', '拉钦·巴甘', 1460, 1485), ('Sengge Namgyal', '僧格南嘉', 1616, 1642), ('Tsepal Namgyal', '次巴南嘉', 1802, 1834)),
          'title.king', precision='circa')

    zam = new_polity('P00756', fields={'name_en': 'Kingdom of Kozhikode', 'name_zh': '科泽科德王国', 'qualifier_en': 'Zamorins of Calicut',
                                       'qualifier_zh': '扎莫林', 'founder_en': 'Manavikrama', 'founder_zh': '马纳维克拉玛'},
                     start=1124, end=1766, sp='circa', phase_en='Zamorins of Calicut', phase_zh='卡利卡特扎莫林',
                     note_en='Rose after the end of the Chera Perumals (12th century); conquered by Hyder Ali of Mysore (1766)',
                     note_zh='哲罗佩鲁马尔王朝终结后兴起（12世纪）；1766年为迈索尔海德尔·阿里所征服', attrs=[HINDU], tier='B',
                     reason='missing polity (I1; enwiki Zamorin)')
    d.set_span(zam, certainty='disputed', source=W)

# ======================================================================================================================
# D3–D10
# ======================================================================================================================
if MUGHAL:
    drop_rulers('P00782', lambda r: r['name_en'] in ('Sher Shah Suri', 'Islam Shah Suri'), 'Sur emperor, recorded under the Sur Empire')
    if MUGHAL_1803:
        d.set_span('P00782', end=1803, drop_phases=True, source=W,
                   note_en='Humayun lost Hindustan to Sher Shah (1540) but the Mughal princes held Kabul and Kandahar until he returned (1555), so '
                           'not a gap (§3.3a). Ends with the British capture of Delhi (1803): the emperors became Company pensioners without army '
                           'or foreign relations (I2). Nominally continued until 1857, when Bahadur Shah II was deposed after the rebellion',
                   note_zh='1540年胡马雍失印度斯坦于舍尔沙，但莫卧儿诸王子仍据喀布尔与坎大哈，至1555年复归，故不计间断（§3.3a）。1803年英军占领德里而终：皇帝成为东印度公司年金领受者，无军队亦无外交（I2）。名义上延续至1857年，起义后巴哈杜尔沙二世被废')
        clip_rulers('P00782', end=1803)
        drop_rulers('P00782', lambda r: int(r['start']) > 1803, 'after the end of the span (1803; I2)')
    for n, z, a, b in (('Sur interregnum', '苏尔空位期', 1540, 1555),):
        d.add_name('P00782', 'historiographic', n, z, start=a, end=b, source=W, note_en='Humayun in exile; Kabul and Kandahar held by Mughal princes',
                   note_zh='胡马雍流亡；喀布尔与坎大哈由莫卧儿诸王子据守')

if MALLA_SPLIT:
    kan = d.split('P00556', 1482, source=W, new={'name_en': 'Kingdom of Kantipur', 'name_zh': '坎提普尔王国', 'qualifier_en': 'Malla dynasty',
                  'qualifier_zh': '马拉王朝', 'founder_en': 'Ratna Malla', 'founder_zh': '拉特纳·马拉'},
                  link='', reason_en='partition of the Malla kingdom after Yaksha Malla (1482)', reason_zh='亚克沙·马拉后马拉王国分裂（1482）')
    d.set_span(kan, end=1768, source=W, note_en='Kathmandu, from Ratna Malla (1482/84) to the Gorkha conquest (1768)',
               note_zh='加德满都，自拉特纳·马拉（1482/84）至1768年廓尔喀征服')
    d.set_ruler('R009280', end=1482, source=W, reason='died 1482')
    bha = new_polity('P00556', fields={'name_en': 'Kingdom of Bhaktapur', 'name_zh': '巴克塔普尔王国', 'present_day_codes': 'NPL',
                                       'qualifier_en': 'Malla dynasty', 'qualifier_zh': '马拉王朝', 'founder_en': 'Raya Malla', 'founder_zh': '拉亚·马拉'},
                     start=1482, end=1769, phase_en='Bhaktapur', phase_zh='巴克塔普尔', attrs=[HINDU],
                     note_en='Senior branch from the partition of 1482 to the Gorkha conquest (1769)', note_zh='1482年分裂后之嫡系，至1769年廓尔喀征服',
                     reason='Malla partition (D4)')
    kings(bha, (('Raya Malla', '拉亚·马拉', 1482, 1519), ('Ranajit Malla', '拉纳吉特·马拉', 1722, 1769)), 'title.king')
    lal = new_polity('P00556', fields={'name_en': 'Kingdom of Lalitpur', 'name_zh': '拉利特普尔王国', 'present_day_codes': 'NPL',
                                       'qualifier_en': 'Malla dynasty', 'qualifier_zh': '马拉王朝', 'founder_en': 'Siddhi Narasimha Malla',
                                       'founder_zh': '悉提·那罗僧诃·马拉'},
                     start=1620, end=1768, phase_en='Patan', phase_zh='帕坦', attrs=[HINDU],
                     note_en='Patan, separated from Kantipur when Shivasimha gave it to his grandson Siddhi Narasimha (1620); Gorkha conquest 1768',
                     note_zh='帕坦，1620年湿婆僧诃予其孙悉提·那罗僧诃而自坎提普尔分出；1768年廓尔喀征服', reason='Malla partition (D4)')
    kings(lal, (('Siddhi Narasimha Malla', '悉提·那罗僧诃·马拉', 1620, 1661), ('Tej Narsingh Malla', '特吉·那尔辛·马拉', 1765, 1768)), 'title.king')
    for n in (kan, bha):
        d.add_relation(n, 'P00556', 'split_from', start=1482, source=W)
    d.add_relation(lal, kan, 'split_from', start=1620, source=W)
    d.add_lineage('Malla', '马拉', ['P00556', kan, bha, lal], source=W)

if NEPAL_MERGE:
    drop_rulers('P00802', lambda r: r['name_en'] == 'Prithvi Narayan Shah', 'duplicate of the Kingdom of Nepal row (1743–1775)')
    d.merge('P00892', 'P00802', source=W, reason_en='Gorkha’s conquest of the Kathmandu valley (1768) moved the capital of the same Shah state (§3.2)',
            reason_zh='1768年廓尔喀征服加德满都谷地，同一沙阿王国迁都（§3.2）')
    d.join_spans('P00892', source=W, reason='Gorkha–Nepal is one polity')
    d.add_name('P00892', 'official', 'Gorkha Kingdom', '廓尔喀王国', start=1559, end=1768, source=W)

if SINHALA_MERGE:
    d.set_span('P00569', end=1341, drop_phases=True, source=W)
    clip_rulers('P00569', end=1341)
    d.merge('P00569', 'P00644', source=W, reason_en='Gampola was a further capital of the same Sinhalese royal line (§3.2)',
            reason_zh='甘波拉为同一僧伽罗王系之又一都城（§3.2）')
    d.join_spans('P00569', source=W, reason='Dambadeniya–Gampola is one polity')
    d.set_span('P00569', note_en='The Sinhalese kingdom after Polonnaruwa, its capital moving from Dambadeniya (1220) to Yapahuwa, Kurunegala '
               'and Gampola (1341) until 1408', note_zh='波隆纳鲁瓦之后之僧伽罗王国，都城自丹巴德尼亚（1220）迁亚帕胡瓦、库鲁内格勒、甘波拉（1341），至1408年',
               source=W)
    for n, z, s, e in (('Kingdom of Dambadeniya', '丹巴德尼亚王国', 1220, 1341), ('Kingdom of Gampola', '甘波拉王国', 1341, 1408)):
        d.add_name('P00569', 'conventional', n, z, start=s, end=e, source=W)

if EURO_VASSALS:
    d.set_span('P00699', end=1551, drop_phases=True, source=W,
               note_en='Ends 1551: Dharmapala was placed on the throne by the Portuguese and ruled as their client (I2, V1)',
               note_zh='1551年终：达摩波罗由葡萄牙人扶立，为其附庸（I2，V1）')
    drop_rulers('P00699', lambda r: int(r['start']) >= 1551, 'Portuguese client king (I2)')
    d.add_gap('P00565', last_year=1450, resume_year=1467, source=W, reason_en='conquered by Kotte (Sapumal Kumaraya)',
              note_en='Aryacakravarti rule restored (1467; §3.3); ends 1591, when the Portuguese installed Ethirimana Cinkam (I2)',
              note_zh='1467年阿利耶迦罗婆提王室复辟（§3.3）；1591年葡萄牙人扶立埃提里马纳·辛甘而终（I2）')
    d.set_span('P00565', 2, end=1591, drop_phases=True, source=W)
    drop_rulers('P00565', lambda r: int(r['start']) >= 1591 or r['name_en'] == 'Bhuvanekabahu VI', 'Kotte prince or Portuguese client (A.3, I2)')

if MYSORE:
    d.set_ruler('R013906', source=W, reason='nominal raja under Hyder Ali and Tipu', note_en='Nominal raja under Hyder Ali and Tipu until 1796',
                note_zh='海德尔·阿里与提普治下之名义王，至1796年')
    drop_rulers('P00690', lambda r: r['name_en'].startswith('Krishnaraja') and int(r['start']) >= 1799, 'restored under the subsidiary alliance (1799; I2)')
    d.add_ruler('P00690', role='effective_ruler', title_id='title.sultan', name_en='Hyder Ali', name_zh='海德尔·阿里', start=1761, end=1782,
                source=W, reason='de facto ruler (Sarvadhikari, Nawab) 1761–1782')
    d.add_ruler('P00690', role='monarch', title_id='title.sultan', name_en='Tipu Sultan', name_zh='提普苏丹', start=1782, end=1799, source=W,
                reason='Sultan of Mysore (internal takeover, v1.11)')
    d.add_name('P00690', 'historiographic', 'Sultanate of Mysore', '迈索尔苏丹国', start=1761, end=1799, source=W,
               note_en='Hyder Ali and Tipu Sultan', note_zh='海德尔·阿里与提普苏丹')

if SIKKIM_1861:
    d.set_span('P00836', end=1861, drop_phases=True, source=W,
               note_en='Ends with the Treaty of Tumlong (1861), which made Sikkim a British protectorate; from 1889 a Political Officer '
                       'ran its administration, so 1861–1975 is not a dependency gap (I2, v1.9)',
               note_zh='1861年《通隆条约》使锡金成为英国保护国而终；1889年起政治专员主持行政，故1861—1975年不作dependency gap（I2，v1.9）')
    clip_rulers('P00836', end=1861)
    drop_rulers('P00836', lambda r: int(r['start']) > 1861, 'protected state (I2)')

if SMALL_FIXES:
    d.set_span('P00683', start=1407, source=W, note_en='Zafar Khan, Tughlaq governor from 1391, proclaimed himself Muzaffar Shah in 1407',
               note_zh='1391年起任图格鲁克总督之扎法尔汗于1407年称穆扎法尔沙')
    drop_rulers('P00683', lambda r: int(r['start']) < 1404, 'governor before independence (1407)')
    d.set_ruler('R013823', start=1407, source=W, reason='sultan from 1407')
    d.set_span('P00682', end=1479, drop_phases=True, source=W, note_en='Hussain Shah Sharqi was driven out by Bahlul Lodi (1479)',
               note_zh='1479年侯赛因沙·沙尔基为巴赫卢勒·洛迪所逐')
    clip_rulers('P00682', end=1479)
    d.set_span('P00597', end=1498, drop_phases=True, source=W, note_en='Khen kings of Kamata; conquered by Alauddin Hussain Shah of Bengal (1498)',
               note_zh='卡马塔之肯王朝；1498年为孟加拉阿拉丁·侯赛因沙所灭')
    drop_rulers('P00597', lambda r: True, 'Koch kings, recorded under the Koch dynasty')
    d.set_span('P00771', end=1773, drop_phases=True, source=W, note_en='Koch Bihar became a British protected state by the treaty of 1773 (I2); '
               'Koch Hajo split off in 1581', note_zh='1773年条约使库奇比哈尔成为英国保护国（I2）；1581年库奇哈乔分出')
    d.set_span('P01376', end=1339, source=W)
    d.add_gap('P01376', last_year=1320, resume_year=1323, source=W, reason_en='Rinchan’s seizure of power (1320–1323)',
              note_en='Udayanadeva of the Lohara house restored (1323); Kota Rani to 1339', note_zh='1323年洛哈拉王室乌达亚纳提婆复位；科塔·拉尼至1339年')
    kings('P01376', (('Udayanadeva', '乌达亚纳提婆', 1323, 1338), ), 'title.king')
    d.add_ruler('P01376', role='monarch', title_id='title.queen', name_en='Kota Rani', name_zh='科塔·拉尼', start=1338, end=1339, source=W, reason='queen 1338–1339')
    for pid, end in (('P00576', 1818), ('P00732', 1818)):
        clip_rulers(pid, end=end)

# ======================================================================================================================
# D11 end notes (v1.11): why the polity ends here and how long it lived on nominally
# ======================================================================================================================
if END_NOTES:
    def nominal(pid, en, zh):
        sp = d.spans(pid)[-1]
        if 'Nominally' in sp['note_en']:
            return
        ne = (sp['note_en'].rstrip('. ') + '. ' if sp['note_en'] else '') + en
        nz = (sp['note_zh'].rstrip('。') + '。' if sp['note_zh'] else '') + zh
        d.set_span(pid, int(sp['span_no']), note_en=ne, note_zh=nz, source=sp['source'] or W)

    NOTES = [
        ('P00836', 'Nominally continued as a British, then Indian, protected state until 1975, when it was merged into India',
         '名义上作为英国、继而印度之保护国延续至1975年并入印度'),
        ('P00699', 'Nominally continued until 1597, when Dharmapala bequeathed the kingdom to the King of Portugal',
         '名义上延续至1597年，达摩波罗将王国遗赠葡萄牙国王'),
        ('P00565', 'Nominally continued under Portuguese-installed kings until annexation in 1619', '名义上由葡萄牙所立之王延续至1619年被吞并'),
        ('P00771', 'Nominally continued as the princely state of Cooch Behar until 1949', '名义上作为库奇比哈尔土邦延续至1949年'),
        ('P00690', 'Nominally continued as the Wodeyar princely state under British paramountcy until 1950', '名义上作为英国最高宗主权下之沃德亚尔土邦延续至1950年'),
        ('P00901', 'Nominally continued as a Russian protectorate until 1920 (Bukharan People’s Soviet Republic)', '名义上作为俄国保护国延续至1920年（布哈拉人民苏维埃共和国）'),
        ('P00863', 'Nominally continued as a Russian vassal until annexation in 1876', '名义上作为俄国藩属延续至1876年被吞并'),
        ('P00665', 'Nominally continued under British protection (a Resident from 1906) until independence in 1984 (Brunei Darussalam, a separate polity)',
         '名义上在英国保护下延续（1906年起设驻扎官），至1984年独立（文莱达鲁萨兰国，另列）'),
        ('P00327', 'Nominally continued under the French protectorate until 1953', '名义上在法国保护下延续至1953年'),
        ('P00848', 'Nominally continued until 1855, when the British annexed it by lapse', '名义上延续至1855年，英国以“无嗣失权”吞并'),
        ('P00810', 'Nominally continued until 1755, when the VOC divided it into Surakarta and Yogyakarta', '名义上延续至1755年，荷兰东印度公司分之为梭罗与日惹'),
        ('P00733', 'The khanships of the jüzes nominally continued until Russia abolished them (1822, 1824)', '诸玉兹之汗位名义上延续至俄国废除（1822、1824年）'),
    ]
    if ADD_MISSING:
        NOTES += [(ahom, 'Nominally continued in Purandar Singha’s British-protected principality (1833–1838)', '名义上于布兰达尔·辛哈之英国保护公国延续（1833—1838）'),
                  (lad, 'Nominally continued under Dogra suzerainty until annexation in 1842', '名义上在多格拉宗主权下延续至1842年被吞并')]
    for pid, en, zh in NOTES:
        nominal(pid, en, zh)
d.save()
