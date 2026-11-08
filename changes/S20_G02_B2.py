"""S20 — Stage 2.5, regional pass G02, batch B2: maritime Southeast Asia (47 polities).

Indonesia, Malaysia, the Philippines, Brunei, Singapore and Timor-Leste, from Old Kedah to the present. Spans checked
against English Wikipedia. Rules applied: §3.1 (v1.7 renaming), §3.2 (capital move), §3.3, §3.3a (gaps, dependency
gaps), I2 (a polity ends when it cedes sovereignty or foreign relations), I5 V1–V3, A.3/A.7.
Decisions are switches below (see notes/sessions/2026-11-01-S20-G02-B2.md), set as Xuhui decided. D1/D2 were declined in favour of
standards v1.9 (dependency gaps need internal self-government); v1.9's republic rule also merges Myanmar 1948– into one polity.

Run from the repo root:  python changes/S20_G02_B2.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S20) -----------------------------------------------------------------------------------------
BRUNEI_DEP_GAP = False    # D1 (declined; v1.9): Sultanate of Brunei 1368–1888 and Brunei Darussalam 1984– are one polity (dependency gap, §3.3a v1.7)
CAMBODIA_DEP_GAP = False  # D2 (declined; v1.9): Kingdom of Cambodia (802–1863) and the Sangkum kingdom (1953–1970) are one polity (dependency gap)
KEDAH_MERGE = True        # D3: Old Kedah and the Kedah Sultanate are one polity (conversion of 1136 = renaming, §3.1 v1.7)
JOHOR_1699 = True         # D4: Johor split at 1699 (Bendahara usurpation, R2); Raja Kecil's Johor reign (1718–1722) belongs to Siak (§3.2)
INDONESIA_1945 = True     # D5: Republic of Indonesia from 1945 (proclamation; held territory, as the DRV does from 1945)
COLONIAL_ENDS = True      # D6: Mataram 1749, Maguindanao 1861, Jambi 1833, Siak 1858, Pagaruyung 1821 (sovereignty ceded, I2)
TIDORE_NUKU = True        # D7: Tidore restored 1797–1810 under Nuku and Zainal Abidin (§3.3, gap 1780–1797)
MYANMAR_ONE = True        # v1.9 republics: Myanmar 1948– is one polity (coups 1962/1988 and constitutions 1974/2008 inside)

d = Data('.', session='S20')
W = 'enwiki'

# ======================================================================================================================
# Java and Sumatra, to 1500
# ======================================================================================================================
d.set_span('P00183', start_precision='circa', end_precision='circa', certainty='disputed', source=W,
           note_en='Known from 5th-century inscriptions of Purnawarman; the dates 358–669 come from the later Wangsakerta manuscripts',
           note_zh='见于5世纪补尔那跋摩碑铭；358—669年之年代出自较晚的旺萨克尔塔抄本')
d.add_ruler('P00183', role='monarch', title_id='title.raja', name_en='Purnawarman', name_zh='补尔那跋摩', start=395, end=434,
            start_precision='circa', end_precision='circa', certainty='disputed', source=W, reason='the king of the inscriptions (A.7)')
d.add_relation('P00183', 'P00289', 'succeeded_by', source=W)
d.set_span('P00290', certainty='disputed', source=W,
           note_en='c. 671 (Yijing) to the Chola raids of 1025; Chinese sources name a Sanfoqi for centuries after, which some historians still call Srivijaya',
           note_zh='约671年（义净）至1025年朱罗袭击；此后数百年中国史籍仍记“三佛齐”，部分史家仍视为室利佛逝')
d.delete_ruler('R005178', source=W, reason='Sanfoqi envoy-king of 1028, after the end of the span (1025)')
d.set_span('P00306', start=716, source=W, note_en='Sanjaya’s accession 716 (Daksa’s era; Canggal inscription 732); ended by the Wurawari attack of 1016/1017',
           note_zh='716年珊阇耶即位（达克萨纪年；732年坎加尔碑）；1016/1017年沃拉瓦里之袭而亡')
d.add_name('P00306', 'alternative', 'Medang', '麦当', source=W)
d.add_relation('P00306', 'P00457', 'succeeded_by', source=W)
d.set_span('P00457', end=1042, certainty='disputed', source=W,
           note_en='Airlangga divided the kingdom between his sons in November 1042 (Pamwatan and Gandhakuti inscriptions); some accounts give 1045',
           note_zh='1042年11月艾尔朗加分国予二子（帕姆瓦坦碑、甘陀古提碑）；一说1045年')
d.set_ruler('R007687', end=1042, source=W, reason='abdicated at the partition (1042)')
d.set_span('P00475', start=1042, source=W, note_en='One of the two kingdoms of Airlangga’s partition (1042); reunited with Kediri c. 1136',
           note_zh='艾尔朗加分国（1042）所成二国之一；约1136年与谏义里合并')
d.set_ruler('R007950', start=1042, source=W, reason='king from the partition (1042)')
for a, b in (('P00457', 'P00475'), ('P00457', 'P00473'), ('P00473', 'P00570'), ('P00570', 'P00616'), ('P00616', 'P00741'),
             ('P00620', 'P00697'), ('P00697', 'P00785'), ('P00289', 'P00800'), ('P01153', 'P01196')):
    d.add_relation(a, b, 'succeeded_by', source=W)
d.add_relation('P00475', 'P00473', 'merged_into', start=1136, source=W)
d.add_relation('P01207', 'P01196', 'split_from', start=1965, source=W)

# ======================================================================================================================
# Malay world
# ======================================================================================================================
if KEDAH_MERGE:
    d.merge('P00175', 'P00526', source=W,
            reason_en='The Kedah chronicle makes the first sultan (1136) the converted king of the old line: a change of religion and title by the same house, not a new state (§3.1 v1.7)',
            reason_zh='据吉打王统记，首任苏丹（1136）即旧王系改宗之王：同一王室改宗易号，非新国家（§3.1 v1.7）')
    d.join_spans('P00175', source=W, reason='Old Kedah and the Kedah Sultanate are one polity')
    d.set_polity('P00175', name_en='Kedah', name_zh='吉打', evidence_tier='B', source=W)
    d.set_span('P00175', source=W, end_precision='',
               note_en='Dynasty known from the Kedah chronicles (Hikayat Merong Mahawangsa); Islam adopted 1136 by tradition; Siamese invasion 1821',
               note_zh='王统见于吉打编年史（《墨荣·摩诃旺沙传》）；相传1136年改宗伊斯兰；1821年暹罗入侵')
    d.add_name('P00175', 'historiographic', 'Old Kedah', '古吉打', start=330, end=1136, source=W)
    d.add_name('P00175', 'official', 'Kedah Sultanate', '吉打苏丹国', start=1136, end=1821, source=W)
else:
    d.set_polity('P00175', evidence_tier='B', source=W)
    d.add_relation('P00175', 'P00526', 'succeeded_by', source=W)
d.set_polity('P00620', evidence_tier='B', source=W)
d.set_span('P00620', certainty='disputed', source=W,
           note_en='Known mainly from the Malay Annals; Parameswara left in 1398 and founded Malacca (R3)',
           note_zh='主要见于《马来纪年》；1398年拜里米苏拉出走，建马六甲（R3）')
d.set_span('P00697', end=1528, source=W,
           note_en='Malacca fell to the Portuguese in 1511; Sultan Mahmud Shah held Bintan until 1526 and died at Kampar in 1528 (§3.3a); his son founded Johor',
           note_zh='1511年马六甲陷于葡萄牙；马哈茂德沙据民丹至1526年，1528年卒于甘巴（§3.3a）；其子建柔佛')
if JOHOR_1699:
    nj = d.split('P00785', 1699, source=W,
                 new={'name_en': 'Johor Sultanate', 'name_zh': '柔佛苏丹国', 'qualifier_en': 'Bendahara Dynasty',
                      'qualifier_zh': '盘陀诃罗王朝', 'founder_en': 'Abdul Jalil Shah IV', 'founder_zh': '阿卜杜勒·贾里勒沙四世'},
                 old={'qualifier_en': 'Malacca Dynasty', 'qualifier_zh': '马六甲王朝'},
                 reason_en='Mahmud Shah II, last of the Malacca line, was assassinated in 1699 and the Bendahara made himself sultan (R2)',
                 reason_zh='1699年马六甲王系末代苏丹马哈茂德沙二世遇刺，盘陀诃罗自立为苏丹（R2）')
    d.set_ruler('R015312', end=1718, source=W, reason='deposed by Raja Kecil in 1718')
    d.add_gap(nj, last_year=1718, resume_year=1722, source=W,
              reason_en='Raja Kecil of Siak held the Johor throne 1718–1722; Sulaiman, son of Abdul Jalil IV, was restored with Bugis help (§3.3)',
              note_en='Restored under Sulaiman, son of Abdul Jalil IV, after Raja Kecil’s reign (1718–1722) (§3.3)',
              note_zh='拉惹基吉统治（1718—1722）后由阿卜杜勒·贾里勒四世之子苏莱曼复位（§3.3）')
    d.set_span('P00873', start=1718, source=W,
               note_en='Raja Kecil took the Johor throne in 1718; driven from Riau in 1722, he moved his court to Siak (§3.2); Dutch sovereignty from 1858',
               note_zh='1718年拉惹基吉夺取柔佛王位；1722年被逐出廖内，迁廷于锡亚（§3.2）；1858年起受荷兰主权')
    d.delete_ruler('R015313', source=W, reason='Raja Kecil’s Johor reign joined to his Siak row R016301 (same regime)')
    d.set_ruler('R016301', start=1718, source=W, reason='Raja Kecil reigned from 1718 (at Riau until 1722, then Siak)')
    d.add_name('P00873', 'historiographic', 'Johor under Raja Kecil', '拉惹基吉治下的柔佛', start=1718, end=1722, source=W)
    lj = d.add_lineage('Malacca–Johor', '马六甲—柔佛', ['P00620', 'P00697', 'P00785', nj], source=W,
                       note_en='Parameswara’s line: Singapura, Malacca (1402, R3), Johor (1528, R3); the Bendahara dynasty from 1699 (R2)',
                       note_zh='拜里米苏拉一系：新加坡拉、马六甲（1402，R3）、柔佛（1528，R3）；1699年起为盘陀诃罗王朝（R2）')
else:
    d.add_lineage('Malacca–Johor', '马六甲—柔佛', ['P00620', 'P00697', 'P00785'], source=W,
                  note_en='Parameswara’s line: Singapura, Malacca (1402, R3), Johor (1528, R3)', note_zh='拜里米苏拉一系：新加坡拉、马六甲（1402，R3）、柔佛（1528，R3）')
d.set_span('P00738', end=1617, certainty='disputed', source=W, drop_phases=True,
           note_en='Sacked by Aceh in 1617; from 1623 the throne was held by the sultans of Johor (union with Johor)',
           note_zh='1617年为亚齐所破；1623年起王位由柔佛苏丹兼领（并入柔佛）')
d.add_relation('P00738', 'P00785', 'merged_into', start=1623, source=W)
if TIDORE_NUKU:
    d.set_span('P00723', end=1810, source=W)
    d.add_gap('P00723', last_year=1780, resume_year=1797, source=W,
              reason_en='Dutch vassal treaty 1780 with sultans appointed by the VOC (V1); Nuku, son of Sultan Jamaluddin, took Tidore with British help in 1797 (§3.3)',
              note_en='Restored by Nuku, son of Sultan Jamaluddin, in 1797 after the Dutch vassal treaty of 1780 (§3.3); his successor Zainal Abidin was driven out by 1810',
              note_zh='1780年荷兰附庸条约之后，1797年由贾马鲁丁苏丹之子努库复国（§3.3）；继任者再纳·阿比丁至1810年被逐')
    d.add_ruler('P00723', role='monarch', title_id='title.sultan', name_en='Nuku', name_zh='努库', start=1797, end=1805, source=W, reason='restored independence')
    d.add_ruler('P00723', role='monarch', title_id='title.sultan', name_en='Zainal Abidin', name_zh='再纳·阿比丁', start=1805, end=1810, source=W,
                reason='last independent sultan')

# ======================================================================================================================
# Java and Sumatra after 1500
# ======================================================================================================================
d.set_span('P00741', end=1554, source=W, drop_phases=True,
           note_en='Ends with the death of Arya Penangsang (1554); Hadiwijaya moved the court to Pajang (Pajang Sultanate, a Stage 7 candidate)',
           note_zh='1554年阿里亚·佩南桑死而亡；哈迪维查亚迁廷巴章（巴章苏丹国为第7阶段候选）')
d.set_ruler('R014600', end=1554, source=W, reason='killed 1554')
d.set_span('P00784', start=1549, source=W, drop_phases=True, note_en='A Demak duchy from 1527; Ratu Kalinyamat declared it independent of Demak in 1549',
           note_zh='1527年起为淡目属国；1549年卡利尼亚马特女王宣布脱离淡目独立')
d.delete_ruler('R015300', source=W, reason='duke under Demak, killed 1549 before independence (outside the span)')
d.add_relation('P00784', 'P00741', 'split_from', start=1549, source=W)
d.set_ruler('R014626', end=1613, source=W, reason='clipped to the span (A.7); Cirebon became a Mataram vassal in 1613')
if COLONIAL_ENDS:
    d.set_span('P00810', end=1749, source=W, drop_phases=True,
               note_en='On his deathbed in December 1749 Pakubuwono II ceded the sovereignty of Mataram to the VOC; partitioned at Giyanti (1755) (I2)',
               note_zh='1749年12月巴库布沃诺二世临终将马打兰主权让予荷兰东印度公司；1755年吉扬蒂分治（I2）')
    d.delete_ruler('R015603', source=W, reason='installed by the VOC in 1749 (I2), outside the span')
    d.set_span('P00819', end=1833, certainty='disputed', source=W, drop_phases=True,
               note_en='Defeated by the Dutch in 1833, Sultan Fakhruddin recognised Dutch sovereignty (contract of 1834); Sultan Thaha resisted from 1855 until 1904',
               note_zh='1833年为荷兰所败，法赫鲁丁苏丹承认荷兰主权（1834年契约）；塔哈苏丹1855年起抵抗至1904年')
    for rid in ('R015737', 'R015738', 'R015739'):
        d.delete_ruler(rid, source=W, reason='sultan under Dutch sovereignty after 1833 (I2), outside the span')
    d.set_span('P00873', end=1858, source=W, drop_phases=True)
    d.delete_ruler('R016311', source=W, reason='sultan under Dutch sovereignty after the treaty of 1858 (I2), outside the span')
    d.set_span('P00649', end=1821, certainty='disputed', source=W, drop_phases=True,
               note_en='The royal court was overrun by the Padri in 1815; in February 1821 the surviving royals and adat leaders ceded Pagaruyung to the Dutch (I2)',
               note_zh='1815年王廷为巴德利派攻破；1821年2月幸存王族与习惯法首领将帕加鲁永让予荷兰（I2）')
    d.set_ruler('R013311', end=1821, source=W, reason='clipped to the span (A.7)')
    d.set_span('P00772', end=1861, source=W, drop_phases=True,
               note_en='Sultan Kudarat II accepted Spanish sovereignty and a Spanish garrison at Cotabato in 1861 (I2); Buayan carried on the resistance',
               note_zh='1861年库达拉特二世接受西班牙主权并允其驻军哥打巴托（I2）；抵抗由布瓦延继续')
    d.set_ruler('R015099', end=1861, source=W, reason='clipped to the span (A.7)')
    for rid in ('R015100', 'R015101', 'R015102'):
        d.delete_ruler(rid, source=W, reason='under Spanish (later US) sovereignty after 1861 (I2), outside the span')
if INDONESIA_1945:
    d.set_span('P01141', start=1945, source=W,
               note_en='Proclaimed 17 August 1945; the Republic held Java and Sumatra through the revolution and was recognised by the Netherlands in December 1949 (federal RIS until August 1950)',
               note_zh='1945年8月17日宣布独立；革命期间据有爪哇与苏门答腊，1949年12月获荷兰承认（至1950年8月为联邦制印度尼西亚联邦共和国）')
    d.set_ruler('R021215', start=1945, source=W, reason='president from 1945')
d.add_name('P01141', 'official', 'Republic of the United States of Indonesia', '印度尼西亚联邦共和国', start=1949, end=1950, source=W)
d.set_ruler('R021758', start=1963, source=W, reason='clipped to the span (A.7); prime minister of Malaya from 1957')
d.add_lineage('Malaysia', '马来西亚', ['P01153', 'P01196'], source=W,
              note_en='Federation of Malaya and its union with Sabah, Sarawak and Singapore as Malaysia (R1, 1963)',
              note_zh='马来亚联合邦及其与沙巴、砂拉越、新加坡组成马来西亚（R1，1963）')

# ======================================================================================================================
# Borneo
# ======================================================================================================================
d.set_ruler('R013551', end=1888, source=W, reason='clipped to the span (A.7): British protectorate 1888')
if BRUNEI_DEP_GAP:
    d.merge('P00665', 'P01286', source=W,
            reason_en='The Bolkiah house and the sultanate stayed in place under the British protectorate (1888–1984) and regained independence under the same title (dependency gap, §3.3a v1.7)',
            reason_zh='英国保护期间（1888—1984）博尔基亚王室与苏丹国体制不变，独立后称号相同（依附间断，§3.3a v1.7）')
    d.set_span('P00665', span_no=2, source=W,
               note_en='Independence 1 January 1984 after a dependency gap, 1888–1984: British protectorate (Japanese occupation 1941–1945) (§3.3a)',
               note_zh='依附间断1888—1984：英国保护国（1941—1945年日本占领）；1984年1月1日独立（§3.3a）')
    d.add_name('P00665', 'official', 'Brunei Darussalam', '文莱达鲁萨兰国', start=1984, source=W)
else:
    d.add_relation('P01286', 'P00665', 'restoration_of', source=W,
                   note_en='Same house and title, but the British Resident governed 1906–1959 (v1.9: no dependency gap; §3.3 gap > 25)',
                   note_zh='同一王室与称号，但1906—1959年由英国驻扎官治理（v1.9：非依附间断；§3.3间隔超过25年）')
d.set_span('P00997', start=1841, source=W, note_en='James Brooke installed as Raja in 1841 (confirmed by Brunei 1842); British protectorate 1888',
           note_zh='1841年詹姆斯·布鲁克就任拉惹（1842年获文莱确认）；1888年成为英国保护国')

# ======================================================================================================================
# Philippines
# ======================================================================================================================
d.set_span('P00374', end=1571, start_precision='circa', certainty='disputed', source=W, drop_phases=True,
           note_en='First mentioned in the Laguna Copperplate Inscription (900); ruled from Spanish Manila after 1571 (the Tondo conspiracy of 1587–1588 ended the native lineage)',
           note_zh='始见于拉古纳铜板铭文（900年）；1571年后受西班牙马尼拉统治（1587—1588年汤都密谋后土著王系断绝）')
d.delete_ruler('R006716', source=W, reason='Jayadewa was minister of Pailah in the Laguna inscription, not ruler of Tondo')
d.set_ruler('R006717', start=1521, end=1571, certainty='disputed', source=W, reason='Lakandula ruled Tondo from after 1521 until the Spanish conquest')
d.delete_ruler('R006718', source=W, reason='appointed under Spanish rule after 1571, outside the span')
d.set_ruler('R014828', end=1571, source=W, reason='clipped to the span (A.7)')
d.delete_ruler('R014829', source=W, reason='after the Spanish conquest of 1571, outside the span')
d.set_polity('P00692', evidence_tier='B', source=W)
d.set_span('P00692', start_precision='century', certainty='disputed', source=W,
           note_en='Known from Pigafetta (1521) and the Legazpi expedition (1565); the founder Sri Lumay appears only in the disputed Aginid chronicle',
           note_zh='见于皮加费塔（1521）与黎牙实比远征（1565）记载；开国者室利·鲁迈仅见于有争议的《阿吉尼德》')
d.delete_ruler('R013910', source=W, reason='Sri Lumay is semi-legendary (Aginid only)')
d.set_polity('P00692', founder_en='', founder_zh='', source=W)

# ======================================================================================================================
# Cambodia (dependency gap, D2)
# ======================================================================================================================
if CAMBODIA_DEP_GAP:
    d.merge('P00327', 'P01145', source=W,
            reason_en='The Norodom house and the kingdom stayed in place under the French protectorate (1863–1953) and regained independence under the same title (dependency gap, §3.3a v1.7)',
            reason_zh='法国保护期间（1863—1953）诺罗敦王室与王国体制不变，独立后称号相同（依附间断，§3.3a v1.7）')
    d.set_polity('P00327', qualifier_en='802–1970', qualifier_zh='802—1970', source=W)
    d.set_span('P00327', span_no=3, source=W,
               note_en='Independence 9 November 1953 after a dependency gap, 1863–1953: French protectorate (Japanese-sponsored kingdom 1945) (§3.3a); ends with the coup of 1970',
               note_zh='依附间断1863—1953：法国保护国（1945年日本扶植王国）；1953年11月9日独立（§3.3a）；1970年政变而终')
    d.add_name('P00327', 'historiographic', 'Sangkum period', '桑功时期', start=1953, end=1970, source=W)
    L = next(l for l in d.t['lineages'] if l['name_en'] == 'Cambodia')
    L['note_en'] = 'The Cambodian kingdom (to 1970) and the regimes that followed; the Vietnamese-backed People’s Republic of Kampuchea (1979–1989) is not included (I2)'
    L['note_zh'] = '柬埔寨王国（至1970年）及其后历代政权；越南扶植的柬埔寨人民共和国（1979—1989）不计入（I2）'
    d._touch('lineages'); d._note('set_lineage', L['lineage_id'], 'note updated after the Cambodia merge', W)
else:
    d.add_relation('P01145', 'P00327', 'restoration_of', source=W,
                   note_en='Same house and title, but French officials ran the administration 1884–1953 (v1.9: no dependency gap; §3.3 gap > 25)',
                   note_zh='同一王室与称号，但1884—1953年由法国官员治理（v1.9：非依附间断；§3.3间隔超过25年）')

# ======================================================================================================================
# Myanmar (standards v1.9, republics)
# ======================================================================================================================
if MYANMAR_ONE:
    for a in ('P01187', 'P01292', 'P01355'):
        d.merge('P01128', a, source=W,
                reason_en='A republic continues through coups and new constitutions while the state continues (standards v1.9): the coups of 1962 and 1988 and the constitutions of 1974 and 2008 are phases of one polity',
                reason_zh='国家延续期间，共和国历经政变与新宪法仍为同一政权（标准v1.9）：1962、1988年政变与1974、2008年宪法均为同一政权内的阶段')
        d.join_spans('P01128', source=W, reason='Myanmar 1948– is one polity (v1.9)')
    d.set_polity('P01128', name_en='Republic of the Union of Myanmar', name_zh='缅甸联邦共和国', qualifier_en='', qualifier_zh='', source=W)
    d.set_span('P01128', source=W,
               note_en='Independent 4 January 1948; military coups 1962 and 1988 and the constitutions of 1974 and 2008 fall inside the polity (v1.9); coup of 2021',
               note_zh='1948年1月4日独立；1962、1988年军事政变及1974、2008年宪法均在同一政权之内（v1.9）；2021年政变')
    d.add_name('P01128', 'official', 'Union of Burma', '缅甸联邦', start=1948, end=1962, source=W)
    for n in d.t['polity_names']:
        if n['polity_id'] == 'P01128' and n['name_en'] == 'Republic of the Union of Myanmar' and n['end'] == '2011':
            n['end'] = ''; d._touch('polity_names'); d._note('set_name', 'P01128', 'Republic of the Union of Myanmar 2010–present (was 2010–2011)', W)
    L = next(l for l in d.t['lineages'] if l['name_en'] == 'Myanmar')
    d.t['lineages'].remove(L)
    for P in d.t['polities']:
        if P['lineage_id'] == L['lineage_id']:
            P['lineage_id'] = ''
    d._touch('lineages', 'polities'); d._note('delete_lineage', L['lineage_id'], 'Myanmar lineage removed: one polity after the v1.9 merge', W)

d.save()
