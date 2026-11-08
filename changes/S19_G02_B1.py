"""S19 — Stage 2.5, regional pass G02, batch B1: mainland Southeast Asia (55 polities).

Burma/Myanmar, Thailand, Laos, Cambodia, Vietnam and Champa, from Tagaung to the present. Spans checked against
English Wikipedia. Rules applied: §3.1 (v1.7), §3.3, §3.3a (gaps, dependency gaps), I2 (protectorates and associated
states end a polity), I5 V1–V3 (a vassal ends when the overlord appoints its rulers), A.3/A.7.
Decisions for Xuhui are switches below (see notes/sessions/2026-11-01-S19-G02-B1.md); set as recommended.

Run from the repo root:  python changes/S19_G02_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S19) -----------------------------------------------------------------------------------------
KHMER_MERGE = True       # D1: Khmer Empire and post-Angkor Cambodia are one polity, 802–1863 (1431 = loss of Angkor, §3.2/§3.3a)
CHAMPA_1693 = True       # D2: Champa ends 1693; the Principality of Thuận Thành (1695–1832) was a Nguyễn client state (I5 V1, I2)
LAO_1779 = True          # D3: Vientiane and Luang Phrabang end 1779, Champasak 1778: Siamese vassals whose kings Bangkok appointed (V1)
PATTANI_1786 = True      # D4: Pattani ends 1786 (Siamese conquest; rajas appointed by Siam, split into seven in 1808)
SUKHOTHAI_1419 = True    # D5: Sukhothai ends 1419 (Ayutthaya installed the king and divided the kingdom, V1)
MAC_1677 = True          # D6: Mạc continues at Cao Bằng to 1677 (lost the capital, held territory: §3.3a)
FRENCH_UNION = True      # D7: Kingdom of Laos from 1953, State of Vietnam from 1954 (associated states of the French Union, I2)
CAMBODIA_GAP = True      # D8: Cambodia interrupted 1835–1840 (Vietnamese Trấn Tây province); the dual tributary years stay inside
BURMA_EARLY = True       # D9: Tagaung, Thaton, Sri Ksetra dated as in current enwiki; legendary founders removed; Tagaung, Thaton tier B

d = Data('.', session='S19')
W = 'enwiki'

# ======================================================================================================================
# Burma / Myanmar
# ======================================================================================================================
if BURMA_EARLY:
    d.set_span('P00062', start=100, start_precision='century', end=1050, end_precision='circa', certainty='disputed',
               source=W, drop_phases=True,
               note_en='Archaeologically a city-state of the 1st millennium CE; the founding by Abhiyaza in 850 BCE is a legend first recorded in 1832 (Hmannan)',
               note_zh='考古所见为公元1千纪城邦；阿毗罗阇于前850年建国之说为1832年《琉璃宫史》首载的传说')
    d.delete_ruler('R001191', source=W, reason='Abhiyaza is legendary (Hmannan, 1832); no historical rulers of Tagaung are known')
    d.set_polity('P00062', evidence_tier='B', founder_en='', founder_zh='', source=W)
    d.set_span('P00098', start=850, start_precision='century', certainty='disputed', source=W, drop_phases=True,
               note_en='The historical kingdom probably arose in the 9th century; Mon tradition (59 kings from the Buddha’s time) is legendary, and the whole narrative is disputed (Aung-Thwin)',
               note_zh='历史上的王国约兴起于9世纪；孟族传说（自佛陀时代59王）不可信，整个叙事亦有争议（Aung-Thwin）')
    d.set_polity('P00098', evidence_tier='B', founder_en='', founder_zh='', source=W)
    d.set_span('P00197', start=300, start_precision='century', end=850, end_precision='century', certainty='disputed',
               source=W, drop_phases=True,
               note_en='Pyu city-state, c. 3rd–9th century CE (radiocarbon dates; Pyu inscriptions); declined with the Nanzhao raids of the 9th century',
               note_zh='骠人城邦，约公元3—9世纪（碳十四测年、骠文碑铭）；9世纪南诏入侵后衰落')
    d.set_polity('P00197', founder_en='', founder_zh='', source=W)

d.set_ruler('R006292', start=849, source=W, reason='clipped to the span (A.7); Pagan founded 849 by tradition')
d.set_ruler('R013095', start=1313, source=W, reason='clipped to the span (A.7): Thihathu founded Pinya in 1313 (earlier rows in Myinsaing)')
d.add_ruler('P00628', role='monarch', title_id='title.king', name_en='Kyawswa II', name_zh='觉梭瓦二世', start=1350, end=1359,
            source=W, reason='fills the 1350–1359 ruler gap (A.7)')
d.set_span('P00662', start=1365, source=W, note_en='Ava founded 26 February 1365 by Thado Minbya after taking Sagaing and Pinya (1364)',
           note_zh='1365年2月26日德多弥婆耶取实皆、彬牙（1364）后建阿瓦')
d.add_gap('P00611', last_year=1539, resume_year=1550, source=W,
          reason_en='Pegu taken by Toungoo 1539; Smim Htaw, claiming descent from Binnya Ran II, restored the kingdom 1550–1552 (§3.3)',
          note_en='Restored by Smim Sawhtut and Smim Htaw (1550–1552) after the Toungoo conquest of 1539 (§3.3: same house claimed, same title, gap ≤ 25)',
          note_zh='1539年东吁攻占后，1550—1552年由斯敏梭都、斯敏陶复国（§3.3：自称同一王室、同一称号、间隔不超过25年）')
# Prome: the legacy names were wrong; Wikipedia: Thado Minsaw, Bayin Htwe, Narapati, Minkhaung; fell 19 May 1542
d.set_ruler('R014642', name_en='Bayin Htwe', name_zh='巴因岱', start=1527, end=1532, source=W, reason='corrected name and reign')
d.set_ruler('R014643', name_en='Narapati', name_zh='那罗波帝', start=1532, end=1539, source=W, reason='corrected name and reign')
d.set_ruler('R014644', name_en='Minkhaung', name_zh='明康', start=1539, end=1542, source=W, reason='corrected name and reign; last king (Prome fell 19 May 1542)')
d.delete_ruler('R014645', source=W, reason='after 1542 Prome was ruled by Toungoo-appointed governors (outside the span)')
# Toungoo: independent from Ava on 16 October 1510 (viceroy from 1485)
d.set_span('P00746', start=1510, source=W, note_en='Mingyi Nyo, viceroy since 1485, declared independence from Ava on 16 October 1510',
           note_zh='1485年起任总督的明吉瑜于1510年10月16日脱离阿瓦独立')
d.set_ruler('R014646', start=1510, source=W, reason='king from 1510 (viceroy of Ava 1485–1510)')
d.set_ruler('R014650', name_en='Nyaungyan', name_zh='良渊', start=1599, end=1605, source=W,
            reason='the Restored Toungoo king 1599–1605 (Minye Thihathu II ruled only the city of Toungoo)')
d.add_name('P00746', 'historiographic', 'First Toungoo Empire', '东吁第一帝国', start=1510, end=1599, source=W)
d.add_name('P00746', 'historiographic', 'Restored Toungoo (Nyaungyan) dynasty', '复兴东吁王朝（良渊王朝）', start=1599, end=1752, source=W)
d.add_name('P01187', 'official', 'Union of Burma', '缅甸联邦', start=1962, end=1974, source=W, note_en='Revolutionary Council', note_zh='革命委员会时期')
d.add_name('P01187', 'official', 'Socialist Republic of the Union of Burma', '缅甸联邦社会主义共和国', start=1974, end=1988, source=W)
d.add_name('P01292', 'official', 'Union of Burma', '缅甸联邦', start=1988, end=1989, source=W)
d.add_name('P01292', 'official', 'Union of Myanmar', '缅甸联邦', start=1989, end=2010, source=W)
d.add_name('P01292', 'official', 'Republic of the Union of Myanmar', '缅甸联邦共和国', start=2010, end=2011, source=W,
           note_en='Adopted October 2010 under the 2008 constitution; the junta handed over power in March 2011', note_zh='2010年10月依2008年宪法改用；2011年3月军政府交权')

# ======================================================================================================================
# Thailand
# ======================================================================================================================
d.set_span('P00277', end=1351, source=W, drop_phases=True,
           note_en='Merged into Ayutthaya at its foundation (1351); Lopburi was afterwards an Ayutthayan province',
           note_zh='1351年阿瑜陀耶建立时并入；此后华富里为阿瑜陀耶属地')
d.set_ruler('R004918', end=1351, source=W, reason='ruled Lavo until he founded Ayutthaya (1351)')
d.delete_ruler('R004919', source=W, reason='Ramesuan governed Lopburi as an Ayutthayan prince (outside the span)')
d.set_polity('P00277', evidence_tier='B', source=W)
if SUKHOTHAI_1419:
    d.set_span('P00585', end=1419, certainty='disputed', source=W,
               note_en='Tributary of Ayutthaya from 1378; in 1419 Intharacha settled the succession, installed the king and divided the kingdom (V1); annexed 1438',
               note_zh='1378年起为阿瑜陀耶藩属；1419年因他罗阇裁决王位、扶立国王并分割其国（V1）；1438年被吞并')
    d.delete_ruler('R009803', source=W, reason='installed by Ayutthaya in 1419 (V1), outside the span')
d.add_relation('P00585', 'P00655', 'merged_into', start=1438, source=W)
d.add_relation('P00277', 'P00655', 'merged_into', start=1351, source=W)
d.set_span('P00618', start=1292, source=W, note_en='Mangrai took Hariphunchai in 1292 (Chiang Mai founded 1296); Burmese rule from 1558',
           note_zh='1292年孟莱取哈里奔猜（1296年建清迈）；1558年起受缅甸统治')
d.add_ruler('P00618', role='monarch', title_id='title.king', name_en='Setthathirath', name_zh='塞塔提拉', start=1546, end=1551,
            source=W, reason='king of Lan Na 1546–1551 (also king of Lan Xang); fills the ruler gap')
d.add_gap('P00655', last_year=1569, resume_year=1584, source=W,
          reason_en='Toungoo vassal after the fall of Ayutthaya (1569): Bayinnaung installed Maha Thammarachathirat (V1); Naresuan declared independence 1584',
          note_en='Dependency gap 1569–1584: Toungoo vassal after the fall of Ayutthaya; independence declared by Naresuan in 1584 (§3.3a)',
          note_zh='依附间断1569—1584：阿瑜陀耶陷落后为东吁藩属；1584年纳黎萱宣布独立（§3.3a）')
d.set_ruler('R013364', start=1584, source=W, reason='rulers inside the dependency gap are not listed (§3.3a)')
d.add_name('P00655', 'alternative', 'Siam', '暹罗', source=W, note_en='Chinese and European name', note_zh='中国与欧洲文献称呼')
d.add_name('P00899', 'official', 'Siam', '暹罗', start=1782, end=1932, source=W)
d.add_name('P01102', 'official', 'Siam', '暹罗', start=1932, end=1939, source=W)
d.add_name('P01102', 'official', 'Thailand', '泰国', start=1939, end=1945, source=W)
d.add_name('P01102', 'official', 'Siam', '暹罗', start=1945, end=1949, source=W)
d.add_name('P01102', 'official', 'Thailand', '泰国', start=1949, source=W)
if PATTANI_1786:
    d.set_span('P00774', end=1786, source=W, start_precision='circa',
               note_en='Conquered by Siam in 1786; afterwards rajas appointed by Siam, the realm split into seven in 1808 (V1). Founding date uncertain (enwiki: kingdom c. 1400)',
               note_zh='1786年为暹罗征服；此后拉惹由暹罗任命，1808年分为七邦（V1）。建国年代不确（英文维基：约1400年）')
    d.set_ruler('R015127', end=1786, source=W, reason='killed in the Siamese conquest of 1786')
    for rid in ('R015128', 'R015129', 'R015130', 'R015131', 'R015132', 'R015133', 'R015134'):
        d.delete_ruler(rid, source=W, reason='Siamese-appointed raja after 1786 (V1), outside the span')
d.set_ruler('R015108', start=1516, source=W, reason='clipped to the span (A.7)')

# ======================================================================================================================
# Laos
# ======================================================================================================================
d.add_gap('P00657', last_year=1574, resume_year=1591, source=W,
          reason_en='Burmese conquest 1574: kings appointed by Bayinnaung, interregnum 1583–1591; Setthathirath’s son Nokeo Koumane restored 1591',
          note_en='Dependency gap 1574–1591: Burmese-appointed kings and interregnum; restored by Setthathirath’s son Nokeo Koumane (§3.3a)',
          note_zh='依附间断1574—1591：缅甸所立国王及空位期；塞塔提拉之子诺乔·古曼复国（§3.3a）')
d.set_ruler('R013429', end=1574, source=W, reason='deposed by the Burmese conquest of 1574')
for rid in ('R013430', 'R013431', 'R013432'):
    d.delete_ruler(rid, source=W, reason='inside the dependency gap 1574–1591 (Burmese-appointed or misdated row)')
if LAO_1779:
    d.set_span('P00860', end=1779, source=W, drop_phases=True,
               note_en='Sacked by Siam in 1779 (Emerald Buddha taken); afterwards kings appointed by Bangkok (V1). Anouvong’s revolt failed (1826–1828)',
               note_zh='1779年为暹罗攻陷（玉佛被掠）；此后国王由曼谷任命（V1）。昭阿努起义失败（1826—1828）')
    for rid in ('R016181', 'R016182', 'R016183', 'R016184'):
        d.delete_ruler(rid, source=W, reason='Siamese-appointed king after 1779 (V1), outside the span')
    d.set_span('P00861', end=1779, certainty='disputed', source=W, drop_phases=True,
               note_en='Siamese vassal from 1779; Bangkok held the royal family and confirmed or installed the kings (V1); French protectorate 1893',
               note_zh='1779年起为暹罗藩属；曼谷扣押王室并册立国王（V1）；1893年成为法国保护国')
    d.set_ruler('R016190', end=1779, source=W, reason='clipped to the span (A.7)')
    for rid in ('R016191', 'R016192', 'R016193', 'R016194', 'R016195'):
        d.delete_ruler(rid, source=W, reason='Siamese vassal king after 1779 (V1), outside the span')
    d.set_span('P00868', end=1778, source=W, drop_phases=True,
               note_en='Occupied by Siam in 1778 and made a dependency; later rulers appointed by Bangkok (V1)',
               note_zh='1778年为暹罗占领并成为属国；此后统治者由曼谷任命（V1）')
    d.set_ruler('R016249', end=1778, source=W, reason='clipped to the span (A.7)')
    for rid in ('R016250', 'R016251', 'R016252', 'R016253', 'R016254', 'R016255', 'R016256', 'R016257', 'R016258', 'R016259'):
        d.delete_ruler(rid, source=W, reason='Siamese-appointed ruler after 1778 (V1), outside the span')
for pid in ('P00860', 'P00861', 'P00868'):
    d.add_relation(pid, 'P00657', 'split_from', start=1707 if pid != 'P00868' else 1713, source=W)
if FRENCH_UNION:
    d.set_span('P01124', start=1953, source=W,
               note_en='Full independence by the Franco-Lao Treaty of 22 October 1953; a French protectorate under the 1947 constitution before that (I2)',
               note_zh='1953年10月22日《法老条约》获完全独立；此前依1947年宪法仍为法国保护国（I2）')
    for rid in ('R020931', 'R020933', 'R020934', 'R020935'):
        d.delete_ruler(rid, source=W, reason='prime minister before independence (1953), outside the span')
    d.set_ruler('R020932', start=1953, source=W, reason='clipped to the span (A.7)')
    d.set_ruler('R020936', start=1953, source=W, reason='clipped to the span (A.7)')
d.set_ruler('R022325', start=1975, source=W, reason='clipped to the span (A.7); party leader since 1955')

# ======================================================================================================================
# Cambodia
# ======================================================================================================================
d.set_span('P00150', start_precision='circa', end_precision='circa', source=W,
           note_en='Chinese sources: founded in the 1st century; Chenla seceded c. 550 and completed the conquest c. 627',
           note_zh='据中国史籍建于1世纪；真腊约550年独立，约627年完成兼并')
d.add_relation('P00150', 'P00245', 'succeeded_by', source=W)
d.add_relation('P00245', 'P00327', 'succeeded_by', source=W)
K = 'P00327'
if KHMER_MERGE:
    d.merge('P00327', 'P00712', source=W,
            reason_en='Ponhea Yat abandoned Angkor after the Ayutthayan sack of 1431 and moved the capital; same king, house, title and state (§3.2 capital move; losing the capital is not an end, §3.3a)',
            reason_zh='1431年阿瑜陀耶攻破吴哥后，博涅亚放弃吴哥迁都；同一国王、王室、称号与国家（§3.2迁都；失去都城不终止政权，§3.3a）')
    d.join_spans(K, source=W, reason='Khmer Empire and post-Angkor Cambodia are one polity')
    d.set_ruler('R006051', end=1463, source=W, reason='reigned 1393–1463 (at Angkor until 1431)')
    d.delete_ruler('R014158', source=W, reason='merged into R006051 (same reign)')
    d.set_polity(K, name_en='Kingdom of Cambodia', name_zh='柬埔寨王国', qualifier_en='Angkorian and Post-Angkor Periods',
                 qualifier_zh='吴哥及后吴哥时代', source=W)
    d.set_span(K, source=W, note_en='Jayavarman II proclaimed 802; Angkor abandoned after 1431 without a break in the monarchy',
               note_zh='802年阇耶跋摩二世称王；1431年后弃吴哥但王统未断')
    d.add_name(K, 'historiographic', 'Khmer Empire', '高棉帝国', start=802, end=1431, source=W)
    d.add_name(K, 'historiographic', 'Post-Angkor Cambodia', '后吴哥时代柬埔寨', start=1431, end=1863, source=W)
    d.add_name(K, 'alternative', 'Kambuja', '甘孛智', source=W, note_en='Old Khmer and Sanskrit name', note_zh='古高棉语与梵语国名')
    d.add_name(K, 'alternative', 'Zhenla', '真腊', source=W, note_en='Chinese name', note_zh='中国史籍称呼')
else:
    K = 'P00712'
    d.add_relation('P00327', 'P00712', 'succeeded_by', source=W)
d.set_ruler('R014184', end=1757, source=W, reason='died 1757 (reigns 1748–1749 and 1756–1757)')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Outey II', name_zh='乌泰二世', start=1758, end=1775, source=W, reason='last-ruler check (A.7)')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Ang Non', name_zh='安农', start=1775, end=1779, source=W, reason='last-ruler check (A.7)')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Ang Eng', name_zh='安英', start=1779, end=1796, source=W, reason='last-ruler check (A.7)')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Ang Chan II', name_zh='安赞二世', start=1806, end=1834, source=W, reason='last-ruler check (A.7); crowned 1806 after the regency of Pok (1796–1806)')
if CAMBODIA_GAP:
    d.add_gap(K, last_year=1834, resume_year=1841, source=W,
              reason_en='Vietnam annexed Cambodia as Trấn Tây province (1835–1841) with Ang Mey as a puppet queen; Ang Duong, Ang Chan II’s brother, took power at Oudong in 1841 (§3.3)',
              note_en='Restored under Ang Duong, brother of Ang Chan II, after the Vietnamese province of Trấn Tây (1835–1841); joint Siamese–Vietnamese suzerainty from 1845, coronation 1848 (§3.3); French protectorate 1863 (I2)',
              note_zh='越南镇西省（1835—1841）之后由安赞二世之弟安东复国；1845年起暹越共同宗主，1848年加冕（§3.3）；1863年成为法国保护国（I2）')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Ang Duong', name_zh='安东', start=1841, end=1860, certainty='disputed',
            source=W, reason='last-ruler check (A.7); reign dated 1841 or 1848 (coronation)')
d.add_ruler(K, role='monarch', title_id='title.king', name_en='Norodom', name_zh='诺罗敦', start=1860, end=1863, source=W,
            reason='last-ruler check (A.7); king 1860–1904, French protectorate from 1863')

# ======================================================================================================================
# Vietnam and Champa
# ======================================================================================================================
d.set_ruler('R004538', end=602, source=W, reason='Sui conquest 602 (A.7)')
for a, b in (('P00412', 'P00431'), ('P00431', 'P00435'), ('P00435', 'P00447'), ('P00447', 'P00572'), ('P00572', 'P00691'),
             ('P00708', 'P00783'), ('P00708', 'P00898'), ('P00898', 'P00917')):
    d.add_relation(a, b, 'succeeded_by', source=W)
d.add_name('P00447', 'official', 'Đại Cồ Việt', '大瞿越', start=1009, end=1054, source=W)
d.add_name('P00447', 'official', 'Đại Việt', '大越', start=1054, end=1225, source=W)
d.add_name('P00917', 'official', 'Việt Nam', '越南', start=1804, end=1839, source=W)
d.add_name('P00917', 'official', 'Đại Nam', '大南', start=1839, end=1883, source=W)
d.add_gap('P00708', last_year=1527, resume_year=1533, source=W,
          reason_en='Mạc Đăng Dung usurped the throne 1527; Lê Trang Tông (son of Lê Chiêu Tông) was enthroned in 1533 (Revival Lê, §3.3)',
          note_en='Revival Lê from 1533: Lê Trang Tông, son of Lê Chiêu Tông, enthroned after the Mạc usurpation of 1527 (§3.3); effective power with the Trịnh lords',
          note_zh='1533年起为黎中兴：莫氏1527年篡位后，黎昭宗之子黎庄宗即位（§3.3）；实权在郑主')
d.add_name('P00708', 'historiographic', 'Early Lê', '黎初', start=1428, end=1527, source=W)
d.add_name('P00708', 'historiographic', 'Revival Lê', '黎中兴', start=1533, end=1789, source=W)
d.rename_ruler('R014056', alt_name_zh='黎永庆帝', source=W, reason='Lê Duy Phường was deposed (Vĩnh Khánh); 黎纯宗 is Lê Duy Tường')
d.rename_ruler('R014057', alt_name_zh='黎纯宗', source=W, reason='Lê Duy Tường is Thuần Tông; Ý Tông is Lê Duy Thận')
d.add_ruler('P00708', role='monarch', title_id='title.emperor', name_en='Lê Duy Thận', name_zh='黎维祳', alt_name_zh='黎懿宗',
            start=1735, end=1740, source=W, reason='fills the 1735–1740 ruler gap')
if MAC_1677:
    d.set_span('P00783', end=1677, certainty='disputed', source=W,
               note_en='Lost Thăng Long in 1592 but ruled Cao Bằng under Ming and Qing protection until 1677 (§3.3a); nominal submission to the Lê in 1627',
               note_zh='1592年失升龙，以高平为据，受明、清庇护至1677年（§3.3a）；1627年名义上降黎')
    d.set_ruler('R015299', end=1593, source=W, reason='reigned 1592–1593')
    d.add_ruler('P00783', role='monarch', title_id='title.emperor', name_en='Mạc Kính Chỉ', name_zh='莫敬止', start=1592, end=1593, source=W, reason='Cao Bằng period')
    d.add_ruler('P00783', role='monarch', title_id='title.emperor', name_en='Mạc Kính Cung', name_zh='莫敬恭', start=1593, end=1625, source=W, reason='Cao Bằng period')
    d.add_ruler('P00783', role='monarch', title_id='title.emperor', name_en='Mạc Kính Khoan', name_zh='莫敬宽', start=1625, end=1638, source=W, reason='Cao Bằng period')
    d.add_ruler('P00783', role='monarch', title_id='title.emperor', name_en='Mạc Kính Vũ', name_zh='莫敬宇', start=1638, end=1677, source=W, reason='Cao Bằng period')
    d.add_name('P00783', 'historiographic', 'Mạc of Cao Bằng', '高平莫氏', start=1592, end=1677, source=W)
# Champa
d.add_gap('P00153', last_year=1203, resume_year=1220, source=W,
          reason_en='Khmer province under a puppet government 1203–1220; Jaya Paramesvaravarman II restored independence after the Khmer withdrawal (§3.3)',
          note_en='Independence restored by Jaya Paramesvaravarman II after the Khmer occupation (1203–1220) (§3.3)',
          note_zh='高棉占领（1203—1220）后由阇耶波罗密首罗跋摩二世恢复独立（§3.3）')
if CHAMPA_1693:
    d.set_span('P00153', span_no=2, end=1693, source=W, drop_phases=True,
               note_en='Independence restored 1220 after the Khmer occupation; ends with the Nguyễn conquest of Panduranga (1692–1693). The Principality of Thuận Thành (1695–1832) was a Nguyễn client state whose kings were crowned by the Nguyễn (I5 V1)',
               note_zh='高棉占领后1220年复国；1692—1693年阮主征服宾童龙而止。顺城镇（1695—1832）为阮主附庸，国王由阮主册立（I5 V1）')
    for n in range(3317, 3332):
        d.delete_ruler(f'R00{n}', source=W, reason='ruler of the Thuận Thành client principality after 1693 (I5 V1), outside the span')
    d.add_ruler('P00153', role='monarch', title_id='title.rajadiraja', name_en='Po Saut', name_zh='婆争', start=1659, end=1693, source=W,
                reason='last independent king; captured by the Nguyễn in 1693 (A.7)')
d.add_name('P00153', 'alternative', 'Linyi', '林邑', start=192, end=757, source=W, note_en='Chinese name', note_zh='中国史籍称呼')
d.add_name('P00153', 'alternative', 'Huanwang', '环王', start=758, end=859, source=W, note_en='Chinese name', note_zh='中国史籍称呼')
d.add_name('P00153', 'alternative', 'Zhancheng', '占城', start=877, source=W, note_en='Chinese name', note_zh='中国史籍称呼')
# modern Vietnam
if FRENCH_UNION:
    d.set_span('P01134', start=1954, source=W, drop_phases=True,
               note_en='Associated state of the French Union 1949–1954 (I2); independence by the Matignon treaty of 4 June 1954',
               note_zh='1949—1954年为法兰西联邦联系邦（I2）；1954年6月4日《马提尼翁条约》独立')
    d.set_ruler('R021113', start=1954, source=W, reason='clipped to the span (A.7)')
    for rid in ('R021112', 'R021114', 'R021115', 'R021116'):
        d.delete_ruler(rid, source=W, reason='prime minister before independence (1954), outside the span')
for a, b in (('P01111', 'P01265'), ('P01134', 'P01147'), ('P01147', 'P01265'), ('P01124', 'P01258'),
             ('P01128', 'P01187'), ('P01187', 'P01292'), ('P01292', 'P01355'), ('P01145', 'P01226'), ('P01226', 'P01250'),
             ('P00344', 'P00619'), ('P00619', 'P00628'), ('P00619', 'P00630'), ('P00628', 'P00662'), ('P00630', 'P00662'),
             ('P00662', 'P00746'), ('P00611', 'P00746'), ('P00745', 'P00746'), ('P00746', 'P00887'),
             ('P00655', 'P00891'), ('P00891', 'P00899'), ('P00899', 'P01102')):
    d.add_relation(a, b, 'succeeded_by', source=W)

# ---- lineages --------------------------------------------------------------------------------------------------------
d.add_lineage('Thailand (Chakri)', '泰国（却克里王朝）', ['P00899', 'P01102'], source=W,
              note_en='The Chakri kingdom before and after the revolution of 1932 (R1)', note_zh='1932年革命前后的却克里王朝王国（R1）')
d.add_lineage('Myanmar', '缅甸', ['P01128', 'P01187', 'P01292', 'P01355'], source=W,
              note_en='Successive regimes of independent Burma/Myanmar since 1948 (coups of 1962 and 1988, constitution of 2008)',
              note_zh='1948年独立以来缅甸的历代政权（1962年与1988年政变、2008年宪法）')
d.add_lineage('Cambodia', '柬埔寨', ['P01145', 'P01226', 'P01250', 'P01337'], source=W,
              note_en='Independent Cambodia since 1953; the Vietnamese-backed People’s Republic of Kampuchea (1979–1989) is not included (I2)',
              note_zh='1953年独立以来的柬埔寨；越南扶植的柬埔寨人民共和国（1979—1989）不计入（I2）')
d.add_lineage('Laos', '老挝', ['P01124', 'P01258'], source=W, note_en='Independent Laos since 1953', note_zh='1953年独立以来的老挝')
d.add_lineage('Vietnam', '越南', ['P01111', 'P01265'], source=W,
              note_en='Democratic Republic of Vietnam and its continuation as the Socialist Republic (R1, 1976)', note_zh='越南民主共和国及其延续越南社会主义共和国（R1，1976）')
d.add_lineage('South Vietnam', '南越', ['P01134', 'P01147'], source=W,
              note_en='State of Vietnam and Republic of Vietnam (R1, 1955)', note_zh='越南国与越南共和国（R1，1955）')

d.save()
