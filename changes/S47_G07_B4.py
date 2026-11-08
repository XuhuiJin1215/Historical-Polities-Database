"""S47 — Stage 2.10, regional pass G07 South Europe, batch B4: polities starting 1800–1913 (22).

Napoleonic Italy, Spain, Naples and the Ionian Islands; the restored Italian duchies, the Two Sicilies and Italian unification;
Spain and Portugal 1873–1931; Greece, Serbia, Montenegro, Romania and Bulgaria. Spans checked against English Wikipedia.
Rules: standards v1.7 (renaming / title change is not re-proclamation), v1.9 (republics), v1.15 (personal unions), R1, R2,
§3.2, §3.3/§3.3a (gaps; government in exile), I2, I3 (S32 case note), I5.
Decisions are switches below (see notes/sessions/2026-11-06-S47-G07-B4.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S47_G07_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S47) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and note on every B4 span; names; small fixes (regnal names, Greek Axis-installed PMs)
CISALPINE = 'merge'           # D2: 'merge' = the Italian Republic (1802) is the Cisalpine Republic renamed under a new constitution
                              #     (v1.7, v1.9): one polity 1797–1805; 'separate' = two polities
CLIENTS = 'keep'              # D3: Napoleonic client and protected states (Septinsular Republic, Etruria, Napoleonic Italy, Joseph's
                              #     Spain) stay, with the I2 question on the 2.14 list; 'remove' = excluded now as client states (I2)
NAPOLEONIC_NAPLES = 'add'     # D4: 'add' = Kingdom of Naples of Joseph Bonaparte and Murat (1806–1815) as a new polity;
                              #     'stage7' = leave it on the Stage 7 list. Either way Bourbon Naples gets a span 1815–1816
SPAIN_1808 = 'continuous'     # D5: 'continuous' = the juntas, Regency and Cortes of Cádiz held territory in Ferdinand VII's name, so
                              #     Bourbon Spain has no gap 1808–1813 (§3.3a); 'gap' = keep the gap
BALKAN_TITLES = 'merge'       # D6: Serbia 1882, Romania 1881, Montenegro 1910: principality → kingdom by the same regime under the
                              #     same constitution and dynasty is a title change (v1.7): 'merge'; 'separate' = status quo
BULGARIA_1908 = 'merge'       # D7: Bulgarian independence and the title of tsar (1908) under the same Tarnovo Constitution: 'merge';
                              #     'separate' = two polities
ITALY_1861 = 'merge'          # D8: the Kingdom of Sardinia renamed itself Kingdom of Italy (1861) under the same king, numbering,
                              #     constitution and parliament (v1.7): 'merge'; 'separate' = R1 reading (unification as a new state)
GREECE_START = 1822           # D9a: 1822 = Provisional Administration of Greece (held territory, I3 case note); 1827 = keep
BULGARIA_START = 1879         # D9b: 1879 = Tarnovo Constitution and Alexander's election (the Russian provisional administration
                              #      1878–1879 is an occupation, I2); 1878 = keep
ROMANIA_START = 1862          # D9c: 1862 = formal union under Cuza (R1); 1859 = double election of Cuza; 1866 = keep (Carol I)
GREECE_GAP = True             # D10a: Axis occupation 1941–1944 is a gap (government in exile only, §3.3a; Ethiopia 1936–1941)
MONTENEGRO_END = 1916         # D10b: 1916 = capitulation (government in exile only); 1918 = keep (Podgorica Assembly)
SERBIA_GAP = False            # D10c: False = no gap in 1915–1918 (the Serbian army held Bitola from November 1916); True = gap
PARMA_RESTORATION = True      # D11: Restored Parma `restoration_of` the old duchy (stays separate, §3.4)
UNIONS = True                 # D12: France–Italy (Napoleon, 1805–1814); Naples–Sicily again 1815–1816 (U0014)
RELATIONS = True              # D13: successions, annexations
QIN = 'merge'                 # D14 (retrospective G01, Xuhui): 'merge' = the Qin state and the Qin dynasty are one polity (Ying Zheng's
                              #      imperial title, 221 BCE, is a change of title by the same regime, v1.7, as Later Jin → Qing in S17),
                              #      and Western Han starts with Liu Bang as King of Han (206 BCE); 'separate' = status quo

d = Data('.', session='S47')
W = 'enwiki'
DIS = 'disputed'

B4 = ['P00912', 'P00913', 'P00915', 'P00923', 'P00935', 'P00943', 'P00951', 'P00953', 'P00956', 'P00970', 'P00979', 'P01011',
      'P01021', 'P01027', 'P01036', 'P01037', 'P01040', 'P01042', 'P01043', 'P01056', 'P01057', 'P01059']
TOUCHED = ['P00907', 'P00870', 'P00855', 'P00877', 'P00060', 'P00124']          # earlier-batch polities whose spans change here
NEW = {}
FRANCE = 'P00920'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def phase_of(pid, i=0):
    return d.phases(pid)[i]['phase_id']


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    g = {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    g.update(note_en=f'Provisional: grades copied from {pid} ({d.label(pid)}) in S47; to be rated properly in Stage 3',
             note_zh=f'暂定：S47沿用{pid}之等级，待第3阶段正式评级')
    return g


def new_polity(fields, spans, phases, template, why):
    attrs = [{'attribute': a['attribute'], 'value_id': a['value_id'], 'role': a['role']}
             for a in d.t['polity_attributes'] if a['polity_id'] == template and not a['start'] and not a['end']]
    return d.add_polity(fields=fields, spans=spans, phases=phases, ratings=grades(template), attributes=attrs, source=W, reason_en=why)


def merge_title(keep, absorb, en, zh):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason='one polity across a change of title (v1.7)')


# ---- D1 small fixes (rulers) ----------------------------------------------------------------------------------------------
if NOTES:
    # Greek prime ministers installed by the Axis headed the collaborationist Hellenic State, a puppet (I2), not the Kingdom
    for name, s in (('Georgios Tsolakoglou', 1941), ('Konstantinos Logothetopoulos', 1942), ('Ioannis Rallis', 1943)):
        d.delete_ruler(rid('P00979', name, s), source=W, reason='head of the Axis collaborationist Hellenic State (a puppet, I2), '
                       'not a prime minister of the Kingdom of Greece')
    d.rename_ruler(rid('P01011', 'Nikola I', 1860), name_en='Nicholas I', alt_name_en='Nikola I Petrović-Njegoš',
                   alt_name_zh='尼古拉一世·彼得罗维奇-涅果什', source=W, reason='same English form as his row as king')
    d.rename_ruler(rid('P00953', 'Milan Obrenović IV', 1868), name_en='Milan I', alt_name_en='Milan Obrenović IV',
                   alt_name_zh='米兰·奥布雷诺维奇四世', source=W, reason='same English form as his row as king (Milan I of Serbia)')

# ---- D3 client states (alternative: remove) -------------------------------------------------------------------------------
if CLIENTS == 'remove':
    for pid in ('P00912', 'P00913', 'P00923', 'P00935') + (('P00915',) if CISALPINE == 'separate' else ()):
        d.remove_polity(pid, reason_en='a Napoleonic client or protected state without control of its foreign relations (I2)',
                        reason_zh='拿破仑附庸或受保护国，外交不自主（I2）', source=W)

# ---- D2 Cisalpine Republic → Italian Republic ---------------------------------------------------------------------------
cis_zh = d.polity('P00907')['name_zh']
if CISALPINE == 'merge' and 'P00915' in alive():
    merge_title('P00907', 'P00915', 'the Consulta of Lyon (1802) gave the Cisalpine Republic a new constitution and the name Italian '
                'Republic: the same republic renamed (v1.7, v1.9)', '1802年里昂协商会议授奇萨尔皮纳共和国以新宪法与“意大利共和国”之名：同一共和国更名（v1.7、v1.9）')
    d.set_polity('P00907', name_en='Italian Republic', name_zh='意大利共和国', qualifier_en='Napoleonic', qualifier_zh='拿破仑时期', source=W)

# ---- D4 Napoleonic Naples; Bourbon Naples 1815–1816 --------------------------------------------------------------------
d.add_span('P00877', start=1815, end=1816, source=W,
           phase={'name_en': 'Second Bourbon Restoration in Naples', 'name_zh': '那不勒斯第二次波旁复辟'})
d.add_ruler('P00877', role='monarch', title_id='title.king', name_en='Ferdinand IV', name_zh='斐迪南四世', start=1815, end=1816, source=W,
            reason='returned to Naples after Murat (June 1815); King of the Two Sicilies as Ferdinand I from December 1816',
            note_en='Also Ferdinand III of Sicily; from 1816 Ferdinand I of the Two Sicilies', note_zh='兼西西里之斐迪南三世；1816年起为两西西里之斐迪南一世')
if NAPOLEONIC_NAPLES == 'add' and CLIENTS == 'keep':
    NEW['NAP'] = new_polity(
        {'name_en': 'Kingdom of Naples', 'name_zh': '那不勒斯王国', 'qualifier_en': 'Napoleonic', 'qualifier_zh': '拿破仑时期',
         'region_id': 'reg.south_europe', 'present_day_codes': 'ITA', 'founder_en': 'Joseph Bonaparte', 'founder_zh': '约瑟夫·波拿巴',
         'evidence_tier': 'A'},
        [{'start': 1806, 'end': 1815}],
        [{'name_en': "Joseph Bonaparte's Reign", 'name_zh': '约瑟夫·波拿巴时期', 'start': 1806, 'end': 1808},
         {'name_en': "Murat's Reign", 'name_zh': '缪拉时期', 'start': 1809, 'end': 1815}],
        'P00877',
        'French client kingdom in mainland southern Italy between the Bourbon reigns (R2)')
    d.add_ruler(NEW['NAP'], role='monarch', title_id='title.king', name_en='Joseph Bonaparte', name_zh='约瑟夫·波拿巴', start=1806, end=1808,
                source=W, reason='entered Naples February 1806; king by decree of 30 March 1806', alt_name_en='Joseph Napoleon', alt_name_zh='约瑟夫·拿破仑')
    d.add_ruler(NEW['NAP'], role='monarch', title_id='title.king', name_en='Joachim Murat', name_zh='若阿基姆·缪拉', start=1808, end=1815,
                source=W, reason='king from 1 August 1808 until the Treaty of Casalanza (May 1815)', alt_name_en='Joachim Napoleon', alt_name_zh='若阿基姆·拿破仑')

# ---- D5 Spain 1808–1813 -------------------------------------------------------------------------------------------------
if SPAIN_1808 == 'continuous':
    span('P00855', 1, end=1813)
    d.set_phase('P00855-02', end=1788, source=W, reason='phase years as before')
    d.set_phase('P00855-03', end=1813, source=W, reason='Bourbon Spain continues through the Peninsular War (§3.3a)')
    d.join_spans('P00855', source=W, reason='the juntas, Regency and Cortes of Cádiz held territory in Ferdinand VII\'s name: not a gap (§3.3a)')
    d.set_ruler(rid('P00855', 'Ferdinand VII', 1813), start=1808, source=W, reason='King from the abdication at Aranjuez (March 1808); in French '
                'captivity 1808–1813 while the Supreme Central Junta and the Regency governed in his name',
                note_en='In captivity at Valençay 1808–1813; the Supreme Central Junta (1808–1810) and the Regency with the Cortes of Cádiz (1810–1814) governed in his name',
                note_zh='1808—1813年被囚于瓦朗赛；最高中央洪他（1808—1810年）及摄政会议与加的斯议会（1810—1814年）以其名义施政')

# ---- D6/D7/D8 title changes ------------------------------------------------------------------------------------------------
if BALKAN_TITLES == 'merge':
    merge_title('P00953', 'P01043', 'Milan I proclaimed himself king (1882) under the same constitution and dynasty: a change of title (v1.7)',
                '米兰一世依同一宪法、同一王朝称王（1882年）：称号变更（v1.7）')
    d.set_polity('P00953', name_en='Kingdom of Serbia', name_zh='塞尔维亚王国', source=W)
    merge_title('P01027', 'P01042', 'Carol I was crowned king (1881) under the same constitution and dynasty: a change of title (v1.7)',
                '卡罗尔一世依同一宪法、同一王朝加冕为王（1881年）：称号变更（v1.7）')
    d.set_polity('P01027', name_en='Kingdom of Romania', name_zh='罗马尼亚王国', source=W)
    merge_title('P01011', 'P01057', 'Nicholas I proclaimed himself king (1910) under the constitution of 1905: a change of title (v1.7)',
                '尼古拉一世依1905年宪法称王（1910年）：称号变更（v1.7）')
    d.set_polity('P01011', name_en='Kingdom of Montenegro', name_zh='黑山王国', source=W)
if BULGARIA_1908 == 'merge':
    merge_title('P01040', 'P01056', 'Ferdinand I declared independence and took the title of tsar (1908) under the same Tarnovo Constitution: '
                'a change of title (v1.7)', '斐迪南一世宣布独立并改称沙皇（1908年），仍依同一特尔诺沃宪法：称号变更（v1.7）')
    d.set_polity('P01040', name_en='Tsardom of Bulgaria', name_zh='保加利亚沙皇国', founder_en='Alexander I', founder_zh='亚历山大一世', source=W)
if ITALY_1861 == 'merge':
    merge_title('P00870', 'P01021', 'the Kingdom of Sardinia took the name Kingdom of Italy (law of 17 March 1861) under the same king, regnal '
                'number, constitution and parliament: a change of name and title (v1.7)',
                '撒丁王国依1861年3月17日法律改称意大利王国，国王、君号序数、宪法与议会如故：国名与称号变更（v1.7）')
    d.set_polity('P00870', name_en='Kingdom of Italy', name_zh='意大利王国', source=W)
    ve = rid('P00870', 'Victor Emmanuel II', 1849)
    d.set_ruler(ve, end=1878, source=W, reason='one reign: King of Sardinia, King of Italy from 1861 (same regnal number)',
                note_en='King of Sardinia; King of Italy from 17 March 1861', note_zh='撒丁国王；1861年3月17日起为意大利国王')
    d.delete_ruler(rid('P00870', 'Victor Emmanuel II', 1861), source=W, reason='joined with his Sardinian row (one reign, v1.7)')

ITA = 'P00870' if ITALY_1861 == 'merge' else 'P01021'
SRB = 'P00953' if BALKAN_TITLES == 'merge' else 'P01043'
ROU = 'P01027' if BALKAN_TITLES == 'merge' else 'P01042'
MNE = 'P01011' if BALKAN_TITLES == 'merge' else 'P01057'
BGR = 'P01040' if BULGARIA_1908 == 'merge' else 'P01056'

# ---- D9 starts -------------------------------------------------------------------------------------------------------------
if GREECE_START == 1822:
    span('P00970', start=1822)
    d.set_phase(phase_of('P00970'), start=1822, source=W, reason='Provisional Administration of Greece (1822)')
    d.add_term('titles', id='title.president_of_the_executive', en='President of the Executive', zh='行政院主席', gender='n', source=W)
    d.add_term('titles', id='title.president_of_the_government_commission', en='President of the Government Commission', zh='政府委员会主席',
               gender='n', source=W)
    for en, zh, t, a, b in (('Alexandros Mavrokordatos', '亚历山德罗斯·马夫罗科扎托斯', 'title.president_of_the_executive', 1822, 1823),
                            ('Petros Mavromichalis', '彼得罗斯·马夫罗米哈利斯', 'title.president_of_the_executive', 1823, 1823),
                            ('Georgios Kountouriotis', '格奥尔基奥斯·孔杜里奥蒂斯', 'title.president_of_the_executive', 1823, 1826),
                            ('Andreas Zaimis', '安德烈亚斯·扎伊米斯', 'title.president_of_the_government_commission', 1826, 1827)):
        d.add_ruler('P00970', role='head_of_state', title_id=t, name_en=en, name_zh=zh, start=a, end=b, source=W,
                    reason='head of the Provisional Administration of Greece (List of heads of state of Greece)')
if BULGARIA_START == 1879:
    span('P01040', start=1879)
    d.set_phase(phase_of('P01040'), start=1879, source=W, reason='Tarnovo Constitution and the election of Alexander I (1879)')
if ROMANIA_START in (1859, 1862):
    span('P01027', start=ROMANIA_START)
    d.set_phase(phase_of('P01027'), start=ROMANIA_START, source=W, reason='Cuza\'s ' + ('double election (1859)' if ROMANIA_START == 1859 else 'formal union (1862)'))
    d.set_polity('P01027', founder_en='Alexandru Ioan Cuza', founder_zh='亚历山德鲁·伊万·库扎', source=W)
    d.add_ruler('P01027', role='monarch', title_id='title.domn', name_en='Alexandru Ioan Cuza', name_zh='亚历山德鲁·伊万·库扎', start=ROMANIA_START, end=1866,
                source=W, reason='Domnitor of the United Principalities; deposed February 1866',
                note_en='Prince of Moldavia and of Wallachia from 1859; of the Romanian United Principalities 1862–1866',
                note_zh='1859年起为摩尔达维亚与瓦拉几亚大公；1862—1866年为罗马尼亚联合公国大公')
    for en, zh, a, b in (('Barbu Catargiu', '巴尔布·卡塔尔久', 1862, 1862), ('Nicolae Kretzulescu', '尼古拉·克雷祖列斯库', 1862, 1863),
                         ('Mihail Kogălniceanu', '米哈伊尔·科格尔尼恰努', 1863, 1865), ('Constantin Bosianu', '康斯坦丁·博西亚努', 1865, 1865),
                         ('Nicolae Kretzulescu', '尼古拉·克雷祖列斯库', 1865, 1866)):
        d.add_ruler('P01027', role='head_of_government', title_id='title.prime_minister_shouxiang', name_en=en, name_zh=zh, start=a, end=b,
                    source=W, reason='President of the Council of Ministers (List of heads of government of Romania)')
    for en, zh in (('Nicolae Golescu', '尼古拉·戈列斯库'), ('Lascăr Catargiu', '拉斯卡尔·卡塔尔久'), ('Nicolae Haralambie', '尼古拉·哈拉兰比')):
        d.add_ruler('P01027', role='regent', title_id='title.regent_shezheng', name_en=en, name_zh=zh, start=1866, end=1866, source=W,
                    reason='Princely Lieutenancy after the deposition of Cuza (February–May 1866)',
                    note_en='Member of the Princely Lieutenancy', note_zh='摄政委员会成员')

# ---- D10 world-war occupations ----------------------------------------------------------------------------------------------
if GREECE_GAP:
    d.add_gap('P00979', last_year=1941, resume_year=1944, source=W,
              reason_en='Axis occupation, complete with the fall of Crete (June 1941); government in exile until October 1944')
    g2 = rid('P00979', 'George II', 1935)
    d.set_ruler(g2, end=1941, source=W, reason='left Crete for Cairo (May 1941); in exile 1941–1946', note_en='in exile 1941–1946', note_zh='1941—1946年流亡')
    d.add_ruler('P00979', role='monarch', title_id='title.king', name_en='George II', name_zh='乔治二世', start=1944, end=1947, source=W,
                reason='the kingdom resumed with the return of the government (October 1944); regency of Archbishop Damaskinos until the '
                'plebiscite returned the king (September 1946)', note_en='regency of Archbishop Damaskinos 1944–1946; returned after the plebiscite of 1946',
                note_zh='1944—1946年由达马斯基诺斯大主教摄政；1946年公投后返国')
    d.set_phase('P00979-04', name_en='Restored Monarchy, Metaxas Regime and War', name_zh='君主复辟、梅塔克萨斯政权与战争', source=W,
                reason='the phase is cut by the gap 1941–1944')
    d.set_phase(next(p['phase_id'] for p in d.phases('P00979') if p['start'] == '1944'),
                name_en='Liberation and Civil War', name_zh='解放与内战', source=W, reason='the phase after the gap 1941–1944')
    d.set_ruler(rid('P00979', 'Emmanouil Tsouderos', 1941), end=1941, source=W,
                reason='appointed in Athens (April 1941); the years in exile fall in the gap (§3.3a)')
    d.delete_ruler(rid('P00979', 'Sofoklis Venizelos', 1944), source=W, reason='prime minister of the government in exile only (April 1944), inside the gap (§3.3a)')
if MONTENEGRO_END == 1916:
    span(MNE, int(d.spans(MNE)[-1]['span_no']), end=1916)
    d.set_phase(d.phases(MNE)[-1]['phase_id'], end=1916, source=W, reason='capitulation to Austria-Hungary (January 1916)')
    d.set_ruler(rid(MNE, 'Nicholas I', 1910), end=1916, source=W, reason='in exile from January 1916; deposed by the Podgorica Assembly (November 1918)',
                note_en='in exile from 1916; deposed by the Podgorica Assembly (26 November 1918)', note_zh='1916年起流亡；1918年11月26日为波德戈里察议会所废')
    for name, s in (('Andrija Radović', 1916), ('Milo Matanović', 1917), ('Evgenije Popović', 1917)):
        d.delete_ruler(rid(MNE, name, s), source=W, reason='prime minister of the government in exile only (§3.3a)')
if SERBIA_GAP:
    d.add_gap(SRB, last_year=1915, resume_year=1918, source=W,
              reason_en='Central Powers occupation (late 1915); government on Corfu and army on the Salonika front until the liberation (1918)')


# ---- D14 Qin (retrospective G01) -------------------------------------------------------------------------------------------
if QIN == 'merge':
    d.merge('P00060', 'P00119', source=W, reason_en="Ying Zheng's imperial title (221 BCE) is a change of title by the same regime and house "
            '(v1.7), as the Later Jin → Qing (S17); the conquest of the other states is territorial growth (§3.2)',
            reason_zh='嬴政称皇帝（前221年）为同一政权、同一家族之称号变更（v1.7），同后金→清（S17）；兼并六国为领土扩张（§3.2）')
    d.join_spans('P00060', source=W, reason='Qin state and Qin dynasty are one polity (v1.7)')
    d.set_polity('P00060', qualifier_en='', qualifier_zh='', lineage_id='', source=W)
    d._note('delete_row', 'L0003', 'lineages: Qin (single member after the merge of P00119 into P00060)', W)
    d.t['lineages'] = [l for l in d.t['lineages'] if l['lineage_id'] != 'L0003']; d._touch('lineages')
    d.rename_ruler('R002780', alt_name_en='Qin Shi Huang', alt_name_zh='秦始皇', source=W, reason='First Emperor')
    d.rename_ruler('R002781', alt_name_en='Qin Er Shi', alt_name_zh='秦二世', source=W, reason='Second Emperor')
    span('P00124', start=-206)
    d.set_phase('P00124-01', start=-206, source=W, reason='Liu Bang King of Han from 206 BCE (v1.7)')
    d.add_ruler('P00124', role='monarch', title_id='title.king_wang', name_en='Liu Bang', name_zh='刘邦', start=-206, end=-202, source=W,
                reason='King of Han, enfeoffed by Xiang Yu (206 BCE); emperor from 202 BCE (v1.7)', alt_name_en='King of Han', alt_name_zh='汉王')

# ---- notes ---------------------------------------------------------------------------------------------------------------------
CLIENT_EN = ' Whether client states of this kind meet I2 is a 2.14 item'
CLIENT_ZH = '。此类附庸国是否合乎I2留待2.14'
N = {}
N['P00912'] = [('Septinsular Republic (Republic of the Seven United Islands), set up by the Russo-Ottoman Convention of Constantinople (March 1800) '
                'after the two powers had expelled the French from the Ionian Islands (1798–1799): an Ottoman tributary under Russian protection, '
                'with Russian garrisons and a constitution of 1803 drafted under Russian supervision. Ends when the Treaty of Tilsit ceded the islands '
                'to France (1807).' + CLIENT_EN.replace('client states', 'protected republics'),
                '七岛共和国（七岛联合共和国），俄奥两国于1798—1799年逐出伊奥尼亚群岛之法军后，依1800年3月君士坦丁堡协定设立：受俄国保护之奥斯曼纳贡国，'
                '驻有俄军，1803年宪法在俄国监督下制定。1807年提尔西特和约将群岛割予法国而止' + CLIENT_ZH.replace('附庸国', '受保护共和国'))]
N['P00913'] = [('Kingdom of Etruria, created from the Grand Duchy of Tuscany by the Treaty of Aranjuez (1801) for Louis of Bourbon-Parma in exchange '
                'for Parma; a French client kingdom, separate from Tuscany (§3.4). Louis II (Charles Louis) reigned from 1803 under the regency of his '
                'mother Maria Luisa. Ends with the French annexation (December 1807).' + CLIENT_EN,
                '伊特鲁里亚王国，依1801年阿兰胡埃斯条约由托斯卡纳大公国改建，授予波旁—帕尔马之路易以换取帕尔马；法国附庸王国，与托斯卡纳分立（§3.4）。'
                '1803年起路易二世（卡洛·路易吉）在其母玛丽亚·路易莎摄政下在位。1807年12月法国兼并而止' + CLIENT_ZH)]
CIS_EN = ('Cisalpine Republic, created by Napoleon from the Cispadane and Transpadane republics (1797), a French sister republic. The Austro-Russian '
          'occupation of April 1799 – June 1800 lasted about 14 months but covered no whole calendar year, so it is not recorded as a gap; the '
          'republic was re-established with its institutions after Marengo. ')
CIS_ZH = ('奇萨尔皮纳共和国，拿破仑以奇斯帕达纳与特兰斯帕达纳共和国合建（1797年），为法国姊妹共和国。1799年4月至1800年6月奥俄占领约14个月，'
          '未涵盖整个历年，故不记为中断；马伦戈战役后共和国连同其机构恢复。')
if CISALPINE == 'merge':
    N['P00907'] = [(CIS_EN + 'The Consulta of Lyon (January 1802) gave it a new constitution and the name Italian Republic, with Napoleon as president '
                    'and Francesco Melzi d\'Eril as vice-president: the same republic renamed (v1.7, v1.9). Ends when Napoleon took the title King of '
                    'Italy (March 1805, R1).' + CLIENT_EN,
                    CIS_ZH + '1802年1月里昂协商会议授以新宪法及“意大利共和国”之名，拿破仑任总统、弗朗切斯科·梅尔齐·戴里尔任副总统：同一共和国更名（v1.7、v1.9）。'
                    '1805年3月拿破仑称意大利国王而止（R1）' + CLIENT_ZH)]
else:
    N['P00907'] = [(CIS_EN + 'Ends with the Consulta of Lyon and the Italian Republic (January 1802).' + CLIENT_EN,
                    CIS_ZH + '1802年1月里昂协商会议、成立意大利共和国而止' + CLIENT_ZH)]
    N['P00915'] = [('Italian Republic, from the Consulta of Lyon (January 1802), which gave the Cisalpine Republic a new constitution, with Napoleon as '
                    'president. Ends when Napoleon took the title King of Italy (March 1805, R1).' + CLIENT_EN,
                    '意大利共和国，自1802年1月里昂协商会议授奇萨尔皮纳共和国以新宪法、拿破仑任总统起算。1805年3月拿破仑称意大利国王而止（R1）' + CLIENT_ZH)]
N['P00923'] = [('Kingdom of Italy, proclaimed when the Italian Republic offered Napoleon the crown (17 March 1805; crowned at Milan in May): a change '
                'of state form (R1). Governed by the viceroy Eugène de Beauharnais, in personal union with the French Empire (v1.15); it annexed '
                'Venetia (1806), the Marche (1808) and South Tyrol (1810). Ends with Eugène\'s armistice and the Austrian occupation of Milan (April 1814).'
                + CLIENT_EN,
                '意大利王国，意大利共和国向拿破仑献王冠（1805年3月17日；5月于米兰加冕）而成立：国家形态变更（R1）。由总督欧仁·德·博阿尔内治理，'
                '与法兰西帝国共主（v1.15）；先后并入威尼西亚（1806年）、马尔凯（1808年）与南蒂罗尔（1810年）。1814年4月欧仁停战、奥军占领米兰而止' + CLIENT_ZH)]
N['P00935'] = [('Kingdom of Spain under Joseph Bonaparte, installed by Napoleon after the Bayonne abdications (1808) under the Bayonne Statute: a French '
                'client kingdom holding Madrid and much of Spain with French armies, while the juntas, the Regency and the Cortes of Cádiz governed '
                'in Ferdinand VII\'s name' + (' (Bourbon Spain therefore continues through these years)' if SPAIN_1808 == 'continuous' else '') +
                '. Ends when Joseph left Spain after Vitoria (1813) and the Treaty of Valençay restored Ferdinand.' + CLIENT_EN,
                '约瑟夫·波拿巴治下西班牙王国，巴约讷退位（1808年）后由拿破仑依巴约讷宪章扶立：法国附庸王国，凭法军据有马德里及西班牙大部，同时各地洪他、'
                '摄政会议与加的斯议会以费尔南多七世名义施政' + ('（故波旁西班牙于此期间延续）' if SPAIN_1808 == 'continuous' else '') +
                '。1813年维多利亚战役后约瑟夫离开西班牙、瓦朗赛条约恢复费尔南多而止' + CLIENT_ZH)]
if 'NAP' in NEW:
    N[NEW['NAP']] = [('Kingdom of Naples under Joseph Bonaparte (1806–1808) and Joachim Murat (1808–1815), set up after the French invasion drove '
                      'Ferdinand IV to Sicily (February 1806); a French client kingdom with its own army and administration, which under Murat '
                      'joined the Allies (1814) and fought Austria on its own (1815). Ends with Murat\'s defeat at Tolentino and the Treaty of '
                      'Casalanza (May 1815); Ferdinand IV returned.' + CLIENT_EN,
                      '那不勒斯王国，1806年2月法军入侵迫使斐迪南四世退往西西里后建立，先后由约瑟夫·波拿巴（1806—1808年）与若阿基姆·缪拉'
                      '（1808—1815年）为王；法国附庸王国，自有军队与行政，缪拉治下曾加入反法同盟（1814年）并单独对奥作战（1815年）。'
                      '1815年5月缪拉败于托伦蒂诺、签卡萨兰扎条约而止；斐迪南四世复位' + CLIENT_ZH)]
NAP_GAP_EN = 'Napoleonic Kingdom of Naples' if 'NAP' in NEW else 'French conquest; Joseph Bonaparte and Joachim Murat'
NAP_GAP_ZH = '拿破仑时期那不勒斯王国' if 'NAP' in NEW else '法国征服；约瑟夫·波拿巴与若阿基姆·缪拉'
NAPLES_2 = (f'After a gap (1806–1815: {NAP_GAP_EN}), Ferdinand IV himself returned to Naples (June 1815; §3.3), again in personal union with '
            'Sicily (v1.15). Ends when he united the two kingdoms as the Kingdom of the Two Sicilies (December 1816, R1)',
            f'经中断（1806—1815年：{NAP_GAP_ZH}）后，斐迪南四世本人返回那不勒斯（1815年6月；§3.3），再度与西西里共主（v1.15）。'
            '1816年12月两国合为两西西里王国而止（R1）')
N['P00943'] = [('Duchy of Parma, Piacenza and Guastalla, given for life to Napoleon\'s wife Marie Louise by the Treaty of Fontainebleau (1814) and '
                'the Congress of Vienna rather than to the Bourbon-Parma heir, so it is not a continuation of the old duchy (§3.4). On her death the '
                'Bourbon-Parma line returned under Charles II, formerly Duke of Lucca (1847). The revolution of 1848–1849 did not interrupt it for a '
                'whole year. Ends when the regent Louise of Artois left after the Second Italian War (June 1859); annexed by Sardinia after the '
                'plebiscite (March 1860)',
                '帕尔马、皮亚琴察与瓜斯塔拉公国，依1814年枫丹白露条约与维也纳会议授予拿破仑之妻玛丽·路易丝终身领有，而非波旁—帕尔马继承人，故不延续旧公国'
                '（§3.4）。其死后，原卢卡公爵查理二世使波旁—帕尔马一系重返（1847年）。1848—1849年革命未使之中断满一年。1859年6月第二次意大利独立战争后'
                '摄政阿图瓦的路易丝出走而止；1860年3月公投后并入撒丁')]
N['P00951'] = [('Duchy of Lucca, created by the Congress of Vienna (1815) for Maria Luisa of Bourbon, former queen of Etruria, until the Bourbon-Parma '
                'line could return to Parma. Her son Charles Louis (Charles I) ceded it to Tuscany in October 1847, shortly before he succeeded to Parma '
                'as Charles II. Elisa Bonaparte\'s Principality of Lucca and Piombino (1805–1814) is a Stage 7 candidate',
                '卢卡公国，维也纳会议（1815年）为前伊特鲁里亚王后、波旁之玛丽亚·路易莎所设，以待波旁—帕尔马一系重返帕尔马。其子卡洛·路易吉（卡洛一世）'
                '于1847年10月将卢卡让予托斯卡纳，旋即继承帕尔马为查理二世。埃莉萨·波拿巴之卢卡和皮翁比诺公国（1805—1814年）为第7阶段候选')]
SRB_A = ('Principality of Serbia, from the Second Serbian Uprising under Miloš Obrenović (1815), who was recognised as prince (1817) and as hereditary '
         'prince by the hatt-i sharif of 1830. Under Ottoman suzerainty, with Ottoman garrisons until 1867, it kept its own succession (the Skupština '
         'chose and deposed princes, among them the Karađorđević prince Aleksandar, 1842–1858), army and wars (I5); independence was recognised '
         'at Berlin (1878). ')
SRB_Z = ('塞尔维亚公国，自米洛什·奥布雷诺维奇领导第二次塞尔维亚起义（1815年）起算，其1817年获承认为大公，1830年御诏承认世袭。在奥斯曼宗主权下'
         '（奥斯曼驻军至1867年），仍自主继承（国民议会拥立或废黜大公，包括1842—1858年之卡拉乔尔杰维奇家族亚历山大）、自有军队并自行作战（I5）；'
         '1878年柏林会议承认独立。')
SRB_K = ('Milan I proclaimed himself king (1882) under the same constitution and dynasty, a change of title (v1.7). ',
         '1882年米兰一世依同一宪法、同一王朝称王，为称号变更（v1.7）。')
SRB_WW = ('Occupied by the Central Powers from late 1915, but the Serbian army retook Bitola in Serbian Macedonia (November 1916) and held it, '
          'so there is no gap. Ends with the union in the Kingdom of Serbs, Croats and Slovenes (1 December 1918)',
          '1915年底起遭同盟国占领，但塞尔维亚军队于1916年11月收复塞属马其顿之比托拉并据守之，故不计中断。1918年12月1日组成塞尔维亚人、'
          '克罗地亚人和斯洛文尼亚人王国而止')
if BALKAN_TITLES == 'merge':
    if SERBIA_GAP:
        N[SRB] = [(SRB_A + SRB_K[0] + 'Ends with the Central Powers\' occupation (late 1915)', SRB_Z + SRB_K[1] + '1915年底同盟国占领而止'),
                  ('After a gap (1915–1918: Central Powers occupation; government on Corfu), the Serbian army liberated the country (autumn 1918). '
                   'Ends with the union in the Kingdom of Serbs, Croats and Slovenes (1 December 1918)',
                   '经中断（1915—1918年：同盟国占领；政府在科孚岛）后，塞尔维亚军队解放国土（1918年秋）。1918年12月1日组成塞尔维亚人、克罗地亚人和斯洛文尼亚人王国而止')]
    else:
        N[SRB] = [(SRB_A + SRB_K[0] + SRB_WW[0], SRB_Z + SRB_K[1] + SRB_WW[1])]
else:
    N['P00953'] = [(SRB_A + 'Ends when Milan I proclaimed himself king (1882)', SRB_Z + '1882年米兰一世称王而止')]
    N['P01043'] = ([('Kingdom of Serbia, from Milan I\'s proclamation as king (1882). ' + SRB_WW[0], '塞尔维亚王国，自米兰一世称王（1882年）起算。' + SRB_WW[1])]
                   if not SERBIA_GAP else
                   [('Kingdom of Serbia, from Milan I\'s proclamation as king (1882). Ends with the Central Powers\' occupation (late 1915)',
                     '塞尔维亚王国，自米兰一世称王（1882年）起算。1915年底同盟国占领而止'),
                    ('After a gap (1915–1918: Central Powers occupation; government on Corfu), the Serbian army liberated the country (autumn 1918). '
                     'Ends with the union in the Kingdom of Serbs, Croats and Slovenes (1 December 1918)',
                     '经中断（1915—1918年：同盟国占领；政府在科孚岛）后，塞尔维亚军队解放国土（1918年秋）。1918年12月1日组成塞尔维亚人、克罗地亚人和斯洛文尼亚人王国而止')])
N['P00956'] = [('Kingdom of the Two Sicilies, formed when Ferdinand IV of Naples and III of Sicily united his kingdoms as Ferdinand I (December 1816) '
                'and abolished Sicily\'s separate institutions: a union creating a new state, with a new title and regnal number (R1). The Sicilian '
                'revolution of 1848–1849 held the island for about 16 months while the king held Naples, so it is not a gap (the revolutionary '
                'Kingdom of Sicily is a Stage 7 candidate). Ends with Garibaldi\'s conquest, the plebiscite of October 1860 and the fall of Gaeta '
                '(February 1861); annexed by Sardinia, which took the name Kingdom of Italy in March 1861',
                '两西西里王国，那不勒斯之斐迪南四世（西西里之斐迪南三世）合并两王国而称斐迪南一世（1816年12月），并废除西西里之独立体制：以新国号与新君号'
                '建立新国家之联合（R1）。1848—1849年西西里革命据岛约16个月，国王仍据那不勒斯，故不计中断（革命之西西里王国为第7阶段候选）。'
                '1860年加里波第征服、10月公投，1861年2月加埃塔陷落而止；并入撒丁，撒丁于1861年3月改称意大利王国')]
GR_A = (('First Hellenic Republic: the Provisional Administration of Greece, set up by the First National Assembly at Epidaurus with the Constitution '
         'of 1822 (January 1822), which held the Peloponnese and the islands through the War of Independence (I3; counted from the first government '
         'holding territory, S32 case note). The Third National Assembly at Troezen elected Ioannis Kapodistrias governor (1827) and the state '
         'was renamed the Hellenic State; ',
         '第一希腊共和国：1822年1月埃皮达鲁斯第一次国民议会以1822年宪法设立“希腊临时行政当局”，独立战争期间据有伯罗奔尼撒与诸岛（I3；依S32案例注释'
         '自首个据有领土之政府起算）。1827年特罗曾第三次国民议会选举约阿尼斯·卡波季斯蒂亚斯为执政官，国号改称“希腊国”；')
        if GREECE_START == 1822 else
        ('Hellenic State, from the election of Ioannis Kapodistrias as governor by the Third National Assembly at Troezen (1827); the Provisional '
         'Administration of Greece (1822–1827) is not counted here; ',
         '希腊国，自1827年特罗曾第三次国民议会选举约阿尼斯·卡波季斯蒂亚斯为执政官起算；希腊临时行政当局（1822—1827年）此处不计；'))
N['P00970'] = [(GR_A[0] + 'independence was recognised by the London Protocol (1830). Ends with the London Conference\'s choice of Otto of Bavaria as '
                'king (1832, R1)', GR_A[1] + '1830年伦敦议定书承认独立。1832年伦敦会议选定巴伐利亚之奥托为国王而止（R1）')]
GR1 = ('Kingdom of Greece, from the London Conference\'s choice of Otto of Bavaria (1832; he arrived in 1833). Otto was deposed in 1862 and the '
       'National Assembly elected George I of the Glücksburg house (1863), not a new polity (§3.2). Ends with the proclamation of the Second '
       'Hellenic Republic (March 1924)',
       '希腊王国，自伦敦会议选定巴伐利亚之奥托（1832年；1833年抵希）起算。奥托1862年被废，国民议会选举格吕克斯堡家族之乔治一世（1863年），'
       '不为新政体（§3.2）。1924年3月宣告第二希腊共和国而止')
GR2 = ('After a gap (1924–1935: the Second Hellenic Republic), George II returned and the monarchical Constitution of 1911 was put back in force '
       '(1935; §3.3). ', '经中断（1924—1935年：第二希腊共和国）后，乔治二世复位，1911年君主制宪法恢复施行（1935年；§3.3）。')
GR_END = ('The junta of 1967–1974 kept the monarchy in name under regents after Constantine II\'s flight (1967). Ends with the junta\'s abolition of '
          'the monarchy (June 1973), confirmed by plebiscite',
          '1967—1974年军政府在康斯坦丁二世出走（1967年）后以摄政名义保留君主制。1973年6月军政府废除君主制、经公投确认而止')
if GREECE_GAP:
    N['P00979'] = [GR1, (GR2[0] + 'Ends when the Axis occupation was completed with the fall of Crete (June 1941); the king and government went into exile',
                         GR2[1] + '1941年6月克里特陷落、轴心国完成占领而止；国王与政府流亡'),
                   ('After a gap (1941–1944: Axis occupation; a government in exile alone does not continue the span, §3.3a, as Ethiopia 1936–1941), '
                    'the government of Georgios Papandreou returned to Athens (October 1944) and George II returned after the plebiscite (1946). ' + GR_END[0],
                    '经中断（1941—1944年：轴心国占领；仅有流亡政府不延续存续期，§3.3a，同埃塞俄比亚1936—1941年）后，格奥尔基奥斯·帕潘德里欧政府返回雅典'
                    '（1944年10月），乔治二世于1946年公投后返国。' + GR_END[1])]
else:
    N['P00979'] = [GR1, (GR2[0] + 'The Axis occupation (1941–1944) is not treated as a gap: the recognised government continued in exile. ' + GR_END[0],
                         GR2[1] + '轴心国占领（1941—1944年）不计中断：受承认之政府在流亡中延续。' + GR_END[1])]
MNE_A = ('Principality of Montenegro, from Danilo I\'s secularisation of the prince-bishopric (1852, R1); de facto independent, recognised at '
         'Berlin (1878). ', '黑山公国，自达尼洛一世将主教亲王国世俗化（1852年，R1）起算；事实独立，1878年柏林会议承认。')
MNE_K = ('Nicholas I proclaimed himself king (August 1910) under the constitution of 1905, a change of title (v1.7). ',
         '1910年8月尼古拉一世依1905年宪法称王，为称号变更（v1.7）。')
MNE_E = (('Ends with the capitulation to Austria-Hungary (January 1916), after which only a government in exile remained (§3.3a). Nominally continued '
          'until the Podgorica Assembly deposed Nicholas and proclaimed union with Serbia (November 1918); the government in exile lasted until 1922',
          '1916年1月向奥匈投降而止，此后仅存流亡政府（§3.3a）。名义上延续至1918年11月波德戈里察议会废黜尼古拉并宣布与塞尔维亚合并；流亡政府存续至1922年')
         if MONTENEGRO_END == 1916 else
         ('Occupied by Austria-Hungary from January 1916, with the king and government in exile. Ends when the Podgorica Assembly deposed Nicholas and '
          'proclaimed union with Serbia (November 1918)',
          '1916年1月起为奥匈占领，国王与政府流亡。1918年11月波德戈里察议会废黜尼古拉并宣布与塞尔维亚合并而止'))
if BALKAN_TITLES == 'merge':
    N[MNE] = [(MNE_A[0] + MNE_K[0] + MNE_E[0], MNE_A[1] + MNE_K[1] + MNE_E[1])]
else:
    N['P01011'] = [(MNE_A[0] + 'Ends when Nicholas I proclaimed himself king (1910)', MNE_A[1] + '1910年尼古拉一世称王而止')]
    N['P01057'] = [('Kingdom of Montenegro, from Nicholas I\'s proclamation as king (1910). ' + MNE_E[0], '黑山王国，自尼古拉一世称王（1910年）起算。' + MNE_E[1])]
SAR = ('Kingdom of Sardinia, from the exchange with Austria (1720), joining the island to the Savoyard states in a personal union with the Duchy of '
       'Savoy (v1.15) until the Perfect Fusion (1847). The French conquest of Piedmont (1798–1814) sent the court to the island: capital lost, '
       'territory held (§3.3a). Charles Albert granted the Statuto Albertino (1848, v1.4). ',
       '撒丁王国，自与奥地利交换（1720年）起算，海岛与萨伏依诸邦相连，与萨伏依公国共主（v1.15），至“完全合并”（1847年）。法国征服皮埃蒙特'
       '（1798—1814年）使宫廷迁至岛上：失首都而保有领土（§3.3a）。卡洛·阿尔贝托颁布《阿尔贝托宪章》（1848年，v1.4）。')
ITA_E = ('Rome was taken in 1870. After the armistice of 1943 the king\'s government held the south (Kingdom of the South), so there is no gap. '
         'Ends with the referendum for a republic (June 1946)',
         '1870年取罗马。1943年停战后国王政府据有南方（南方王国），故不计中断。1946年6月公投改行共和而止')
if ITALY_1861 == 'merge':
    N['P00870'] = [(SAR[0] + 'After annexing Lombardy (1859), central Italy (1860) and the Two Sicilies (1860–1861), the kingdom took the name Kingdom of '
                    'Italy (law of 17 March 1861) under the same king, regnal number, constitution and parliament: a change of name and title by the '
                    'same state (v1.7; Sardinia is the legal predecessor of Italy). ' + ITA_E[0],
                    SAR[1] + '并吞伦巴第（1859年）、中意大利（1860年）与两西西里（1860—1861年）后，依1861年3月17日法律改称意大利王国，国王、君号序数、'
                    '宪法与议会如故：同一国家更改国名与称号（v1.7；撒丁为意大利之法律前身国）。' + ITA_E[1])]
else:
    N['P00870'] = [(SAR[0] + 'Ends when it took the name Kingdom of Italy (March 1861)', SAR[1] + '1861年3月改称意大利王国而止')]
    N['P01021'] = [('Kingdom of Italy, proclaimed by the Sardinian parliament (17 March 1861) after the annexations of 1859–1860, treated here as a new '
                    'state (R1). ' + ITA_E[0], '意大利王国，1859—1860年诸并吞后由撒丁议会宣告成立（1861年3月17日），此处视为新国家（R1）。' + ITA_E[1])]
ROU_A = {1862: ('Romanian United Principalities, from the formal union of Moldavia and Wallachia under Alexandru Ioan Cuza, with one government and '
                'assembly at Bucharest (January 1862; R1, a union creating a new state). Cuza had been elected prince of both principalities in 1859, '
                'a personal union of two states that the data does not yet hold (Wallachia and Moldavia are extended in G09). ',
                '罗马尼亚联合公国，自摩尔达维亚与瓦拉几亚在亚历山德鲁·伊万·库扎治下正式合并、于布加勒斯特设统一政府与议会（1862年1月；R1，联合建立新国家）'
                '起算。库扎1859年已当选两公国大公，为两国共主，惟两公国此时尚未在数据中（瓦拉几亚与摩尔达维亚于G09延伸）。'),
         1859: ('United Principalities of Moldavia and Wallachia, from the double election of Alexandru Ioan Cuza (January 1859); the two principalities '
                'kept separate governments until their formal union (1862). ',
                '摩尔达维亚与瓦拉几亚联合公国，自亚历山德鲁·伊万·库扎双重当选（1859年1月）起算；两公国至正式合并（1862年）前仍各有政府。'),
         1866: ('Principality of Romania, from the accession of Carol of Hohenzollern-Sigmaringen (1866); the United Principalities under Cuza '
                '(1859–1866) are not counted here. ',
                '罗马尼亚公国，自霍亨索伦—西格马林根之卡罗尔即位（1866年）起算；库扎治下之联合公国（1859—1866年）此处不计。')}[ROMANIA_START]
ROU_M = ('Under Ottoman suzerainty with its own succession, army and wars (I5)' + ('; Cuza was deposed (1866) and the assembly chose Carol of '
         'Hohenzollern-Sigmaringen under the constitution of 1866 (§3.2), which named the state Romania' if ROMANIA_START != 1866 else '') +
         '. Independence was recognised at Berlin (1878). ',
         '在奥斯曼宗主权下自主继承、自有军队并自行作战（I5）' + ('；1866年库扎被废，议会依1866年宪法拥立霍亨索伦—西格马林根之卡罗尔（§3.2），'
         '国号定为罗马尼亚' if ROMANIA_START != 1866 else '') + '。1878年柏林会议承认独立。')
ROU_K = ('Carol I was crowned king (1881) under the same constitution and dynasty, a change of title (v1.7). Ends with the forced abdication of '
         'Michael I and the proclamation of the People\'s Republic (30 December 1947)',
         '1881年卡罗尔一世依同一宪法、同一王朝加冕为王，为称号变更（v1.7）。1947年12月30日米哈伊一世被迫退位、宣告人民共和国而止')
if BALKAN_TITLES == 'merge':
    N[ROU] = [(ROU_A[0] + ROU_M[0] + ROU_K[0], ROU_A[1] + ROU_M[1] + ROU_K[1])]
else:
    N['P01027'] = [(ROU_A[0] + ROU_M[0] + 'Ends when Carol I was crowned king (1881)', ROU_A[1] + ROU_M[1] + '1881年卡罗尔一世加冕为王而止')]
    N['P01042'] = [('Kingdom of Romania, from the coronation of Carol I (1881). Ends with the forced abdication of Michael I and the proclamation of '
                    'the People\'s Republic (30 December 1947)', '罗马尼亚王国，自卡罗尔一世加冕（1881年）起算。1947年12月30日米哈伊一世被迫退位、宣告人民共和国而止')]
N['P01036'] = [('First Spanish Republic, proclaimed by the Cortes after Amadeo I abdicated (February 1873), a change of state form (R1). After the '
                'federalist and cantonal risings and General Pavía\'s coup (January 1874), Francisco Serrano ruled it as a unitary republic, still the '
                'same republic (v1.9). Ends with Martínez Campos\'s pronunciamiento at Sagunto and the proclamation of Alfonso XII (December 1874)',
                '西班牙第一共和国，阿马德奥一世退位（1873年2月）后由议会宣告成立，国家形态变更（R1）。经联邦派与州郡起义及1874年1月帕维亚将军政变后，'
                '弗朗西斯科·塞拉诺以单一制共和国统治，仍为同一共和国（v1.9）。1874年12月马丁内斯·坎波斯在萨贡托发动军事宣言、拥立阿方索十二世而止')]
N['P01037'] = [('Kingdom of Spain under the Restoration, from the proclamation of Alfonso XII (December 1874), son of the deposed Isabella II; the new '
                'constitutional order of 1876 makes it a separate polity (§3.4; `restoration_of` Bourbon Spain). The Primo de Rivera dictatorship '
                '(1923–1930) suspended the constitution under the same king (phase). Ends when Alfonso XIII left the country and the Second Republic '
                'was proclaimed (April 1931)',
                '复辟时期西班牙王国，自被废之伊莎贝拉二世之子阿方索十二世被拥立（1874年12月）起算；1876年建立新宪政秩序，故为独立政体（§3.4；'
                '`restoration_of`波旁西班牙）。普里莫·德·里维拉独裁（1923—1930年）在同一国王下中止宪法（阶段）。1931年4月阿方索十三世离国、宣告第二共和国而止')]
BG_A = (('Principality of Bulgaria, created by the Treaty of Berlin (1878) under Ottoman suzerainty, counted from the Tarnovo Constitution and the '
         'election of Alexander of Battenberg (April 1879), when the Russian provisional administration (1878–1879, an occupation administration, '
         'I2) handed over. ',
         '保加利亚公国，依柏林条约（1878年）建立，受奥斯曼宗主，自特尔诺沃宪法与亚历山大·巴滕贝格当选（1879年4月）、俄国临时行政当局'
         '（1878—1879年，占领行政，I2）移交权力起算。')
        if BULGARIA_START == 1879 else
        ('Principality of Bulgaria, created by the Treaty of Berlin (July 1878) under Ottoman suzerainty; under a Russian provisional administration '
         'until the Tarnovo Constitution and the election of Alexander of Battenberg (1879). ',
         '保加利亚公国，依柏林条约（1878年7月）建立，受奥斯曼宗主；至特尔诺沃宪法与亚历山大·巴滕贝格当选（1879年）前由俄国临时行政当局管理。'))
BG_M = ('It had its own constitution, army and foreign policy (I5): it united with Eastern Rumelia and defeated Serbia (1885). ',
        '自有宪法、军队与外交（I5）：1885年与东鲁米利亚合并并击败塞尔维亚。')
BG_K = ('Ferdinand I declared independence and took the title of tsar (October 1908) under the same Tarnovo Constitution, a change of title (v1.7), '
        'as Serbia, Romania and Montenegro continued through their independence in 1878. Ends with the referendum that abolished the monarchy '
        '(September 1946)',
        '1908年10月斐迪南一世宣布独立、改称沙皇，仍依同一特尔诺沃宪法，为称号变更（v1.7），正如塞尔维亚、罗马尼亚与黑山在1878年独立前后延续。'
        '1946年9月公投废除君主制而止')
if BULGARIA_1908 == 'merge':
    N['P01040'] = [(BG_A[0] + BG_M[0] + BG_K[0], BG_A[1] + BG_M[1] + BG_K[1])]
else:
    N['P01040'] = [(BG_A[0] + BG_M[0] + 'Ends with the declaration of independence as a tsardom (October 1908)', BG_A[1] + BG_M[1] + '1908年10月宣布独立为沙皇国而止')]
    N['P01056'] = [('Tsardom of Bulgaria, from the declaration of independence (October 1908). Ends with the referendum that abolished the monarchy '
                    '(September 1946)', '保加利亚沙皇国，自宣布独立（1908年10月）起算。1946年9月公投废除君主制而止')]
N['P01059'] = [('Portuguese Republic, from the revolution of 5 October 1910 that overthrew the monarchy (R1). The First Republic, the military '
                'dictatorship (1926), the Estado Novo (Constitution of 1933), the Carnation Revolution (1974) and the Constitution of 1976 are phases '
                'of one republic (v1.9)',
                '葡萄牙共和国，自1910年10月5日革命推翻君主制（R1）起算。第一共和国、军事独裁（1926年）、新国家体制（1933年宪法）、康乃馨革命（1974年）'
                '与1976年宪法均为同一共和国之阶段（v1.9）')]
if SPAIN_1808 == 'continuous':
    N['P00855'] = [('Kingdom of Spain under the Bourbons, from Philip V (1700), who inherited by the will of Charles II. The Nueva Planta decrees '
                    '(1707–1716) united the crowns into a single state. After the Bayonne abdications (1808) Napoleon installed Joseph Bonaparte, but '
                    'the juntas, the Supreme Central Junta (1808–1810) and the Regency with the Cortes of Cádiz (1810–1814) governed in the name of the '
                    'captive Ferdinand VII and held part of Spain and the Indies: capital lost, territory held, not a gap (§3.3a). Ferdinand returned '
                    '(1813–1814) and restored absolutism. The revolution of 1868 and the election of Amadeo I (1870) stay inside (§3.4). Ends with the '
                    'First Republic (1873)',
                    '波旁西班牙王国，自依卡洛斯二世遗嘱继位之腓力五世（1700年）起算。新基本法令（1707—1716年）将诸王冠合为单一国家。1808年巴约讷退位后'
                    '拿破仑扶立约瑟夫·波拿巴，但各地洪他、最高中央洪他（1808—1810年）及摄政会议与加的斯议会（1810—1814年）以被囚之费尔南多七世名义施政，'
                    '据有西班牙部分地区与美洲属地：失首都而保有领土，不计中断（§3.3a）。费尔南多1813—1814年回国并恢复专制。1868年革命与阿马德奥一世当选'
                    '（1870年）仍在其内（§3.4）。1873年第一共和国而止')]

if QIN == 'merge':
    N['P00060'] = [('Qin, from Feizi, granted Qin as a Zhou dependency (c. 900 BCE); a full Zhou state from 770 BCE, kings from 325 BCE. Shang Yang\'s '
                    'reforms (356–338 BCE) made it a centralised, legalist bureaucratic monarchy. Ying Zheng completed the conquest of the other '
                    'states and took the new title of huangdi (221 BCE): a change of title by the same regime and house (v1.7), as the Later Jin → '
                    'Qing (S17); the commanderies were extended over the whole realm. "Qin (state)" and "Qin dynasty" are kept as historiographic '
                    'names. Ends when Ziying surrendered to Liu Bang (206 BCE)',
                    '秦，自非子受封秦地为周附庸（约前900年）起算；前770年起为正式诸侯国，前325年称王。商鞅变法（前356—前338年）使之成为中央集权之法家官僚君主制。'
                    '嬴政兼并六国并首创“皇帝”称号（前221年）：同一政权、同一家族之称号变更（v1.7），同后金→清（S17）；郡县推行于全境。“秦国”与“秦朝”保留为史学名称。'
                    '前206年子婴降刘邦而止')]
    N['P00124'] = [('Western Han, counted from Liu Bang\'s enfeoffment as King of Han by Xiang Yu (206 BCE); he took Guanzhong and fought Western Chu with '
                    'his own army and was proclaimed emperor after Gaixia (202 BCE), a change of title (v1.7). Ends with Wang Mang\'s Xin dynasty (9 CE)',
                    '西汉，自刘邦受项羽封为汉王（前206年）起算；其据关中、以己军与西楚相争，垓下之战后称帝（前202年），为称号变更（v1.7）。公元9年王莽建新而止')]

if NOTES:
    live = alive()
    for pid, notes in N.items():
        if pid in live:
            sp = d.spans(pid)
            if len(sp) != len(notes):
                raise SystemExit(f'{pid}: {len(sp)} spans but {len(notes)} notes')
            for s, (en, zh) in zip(sp, notes):
                span(pid, int(s['span_no']), note_en=en, note_zh=zh)
    span('P00877', 2, note_en=NAPLES_2[0], note_zh=NAPLES_2[1])
    for pid in B4 + list(NEW.values()):
        if pid in live:
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm('P00912', 'alternative', 'Republic of the Seven United Islands', '七岛联合共和国')
    nm('P00935', 'alternative', 'Spain under Joseph Bonaparte', '约瑟夫·波拿巴治下西班牙')
    nm('P00943', 'official', 'Duchy of Parma, Piacenza and Guastalla', '帕尔马、皮亚琴察与瓜斯塔拉公国', 1814, 1847)
    nm('P01036', 'historiographic', 'First Spanish Republic', '西班牙第一共和国')
    nm('P01059', 'historiographic', 'First Portuguese Republic', '葡萄牙第一共和国', 1910, 1926)
    nm('P01059', 'historiographic', 'Estado Novo', '新国家', 1933, 1974)
    nm('P00970', 'historiographic', 'First Hellenic Republic', '第一希腊共和国', GREECE_START, 1832)
    if GREECE_START == 1822:
        nm('P00970', 'official', 'Provisional Administration of Greece', '希腊临时行政当局', 1822, 1827)
    if CISALPINE == 'merge':
        nm('P00907', 'official', 'Cisalpine Republic', cis_zh, 1797, 1802)
    if BALKAN_TITLES == 'merge':
        nm(SRB, 'official', 'Principality of Serbia', '塞尔维亚公国', 1815, 1882)
        nm(MNE, 'official', 'Principality of Montenegro', '黑山公国', 1852, 1910)
        if ROMANIA_START != 1866:
            nm(ROU, 'official', 'Romanian United Principalities', '罗马尼亚联合公国', ROMANIA_START, 1866)
        nm(ROU, 'conventional', 'Principality of Romania', '罗马尼亚公国', 1866, 1881)
    if BULGARIA_1908 == 'merge':
        nm(BGR, 'official', 'Principality of Bulgaria', '保加利亚大公国', BULGARIA_START, 1908)
        nm(BGR, 'alternative', 'Kingdom of Bulgaria', '保加利亚王国', 1908, 1946)
    if ITALY_1861 == 'merge':
        nm(ITA, 'official', 'Kingdom of Sardinia', '撒丁王国', 1720, 1861)
    if QIN == 'merge':
        nm('P00060', 'historiographic', 'Qin (state)', '秦国', -900, -221)
        nm('P00060', 'historiographic', 'Qin dynasty', '秦朝', -221, -206)

# ---- attribute ranges clipped to spans (after merges, gaps and new starts) --------------------------------------------------
for pid in alive() & (set(B4) | set(TOUCHED) | set(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')

# ---- D11/D12 restoration, unions ----------------------------------------------------------------------------------------------
live = alive()
if PARMA_RESTORATION:
    d.add_relation('P00943', 'P00793', 'restoration_of', source=W,
                   note_en='The duchy was re-created for Marie Louise (1814), not for the Bourbon-Parma heir (§3.4); that line returned in 1847',
                   note_zh='公国为玛丽·路易丝重建（1814年），非为波旁—帕尔马继承人（§3.4）；该系于1847年重返')
if UNIONS:
    if 'P00923' in live:
        d.add_union('France and Italy (Napoleon)', '法兰西—意大利联合（拿破仑）', [(FRANCE, 1805, 1814), ('P00923', 1805, 1814)], source=W,
                    note_en='Napoleon was Emperor of the French and King of Italy; Italy was governed by the viceroy Eugène de Beauharnais.',
                    note_zh='拿破仑兼法兰西皇帝与意大利国王；意大利由总督欧仁·德·博阿尔内治理。')
    d.add_union_member('U0014', 'P00877', 1815, 1816, source=W)
    d.add_union_member('U0014', 'P00878', 1815, 1816, source=W)

# ---- D13 relations ---------------------------------------------------------------------------------------------------------------
if RELATIONS:
    def rel(a, b, y, en='', zh='', t='succeeded_by', end=''):
        if a in live and b in live and a != b:
            d.add_relation(a, b, t, start=y, end=end, source=W, note_en=en, note_zh=zh)
    rel('P00788', 'P00913', 1801, 'Treaty of Aranjuez', '阿兰胡埃斯条约')
    rel('P00913', FRANCE, 1807, 'Annexed by France', '为法国兼并', t='merged_into')
    rel('P00912', FRANCE, 1807, 'Ceded to France at Tilsit', '提尔西特和约割予法国', t='merged_into')
    rel('P00907', 'P00915', 1802, 'Consulta of Lyon', '里昂协商会议')
    rel('P00907' if CISALPINE == 'merge' else 'P00915', 'P00923', 1805, 'Napoleon took the crown of Italy', '拿破仑取意大利王冠')
    if 'NAP' in NEW:
        rel('P00877', NEW['NAP'], 1806, 'French conquest (R2)', '法国征服（R2）')
    rel('P00877', 'P00956', 1816, 'Union as the Two Sicilies', '合为两西西里', t='merged_into')
    rel('P00878', 'P00956', 1816, 'Union as the Two Sicilies', '合为两西西里', t='merged_into')
    rel('P00951', 'P00788', 1847, 'Ceded to Tuscany', '让予托斯卡纳', t='merged_into')
    for pid, y in (('P00943', 1859), ('P00725', 1859), ('P00788', 1860)):
        rel(pid, ITA if ITALY_1861 == 'merge' else 'P00870', y, 'Annexed by Sardinia after the plebiscites of March 1860', '1860年3月公投后并入撒丁', t='merged_into')
    rel('P00956', ITA if ITALY_1861 == 'merge' else 'P00870', 1861, 'Annexed after the plebiscite of October 1860; Gaeta fell in February 1861',
        '1860年10月公投后并入；1861年2月加埃塔陷落', t='merged_into')
    if ITALY_1861 != 'merge':
        rel('P00870', 'P01021', 1861, 'Renamed Kingdom of Italy', '改称意大利王国')
    rel('P00317', ITA, 1870, 'Capture of Rome', '攻占罗马', t='merged_into')
    rel(ITA, 'P01120', 1946, 'Institutional referendum', '政体公投')
    rel('P00855', 'P01036', 1873, 'Abdication of Amadeo I', '阿马德奥一世退位')
    rel('P01036', 'P01037', 1874, 'Pronunciamiento of Sagunto', '萨贡托军事宣言')
    rel('P00528', 'P01059', 1910, 'Revolution of 5 October 1910', '1910年10月5日革命')
    rel('P00970', 'P00979', 1832, 'Otto chosen king by the London Conference', '伦敦会议选定奥托为王')
    rel('P00979', 'P01090', 1924, 'Republic proclaimed', '宣告共和')
    # Greece 1973 → Third Republic: left to B5, which reviews the junta's republic (1973–1974) and P01246's start
    rel('P00854', MNE if BALKAN_TITLES == 'merge' else 'P01011', 1852, 'Secularisation under Danilo I', '达尼洛一世世俗化')
    if BALKAN_TITLES != 'merge':
        rel('P00953', 'P01043', 1882, 'Milan I proclaimed king', '米兰一世称王')
        rel('P01027', 'P01042', 1881, 'Carol I crowned king', '卡罗尔一世加冕')
        rel('P01011', 'P01057', 1910, 'Nicholas I proclaimed king', '尼古拉一世称王')
    if BULGARIA_1908 != 'merge':
        rel('P01040', 'P01056', 1908, 'Independence and the title of tsar', '独立并称沙皇')
    rel('P01043' if BALKAN_TITLES != 'merge' else SRB, 'P01079', 1918, 'Kingdom of Serbs, Croats and Slovenes', '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国')
    if MONTENEGRO_END == 1918:
        rel(MNE, 'P01079', 1918, 'Podgorica Assembly', '波德戈里察议会', t='merged_into')
    rel(BGR, 'P01117', 1946, 'Monarchy abolished by referendum', '公投废除君主制')
    rel(ROU, 'P01126', 1947, 'Abdication of Michael I', '米哈伊一世退位')

# ---- retired IDs that pointed at a polity now merged away are re-pointed ----------------------------------------------------
gone = {r['id']: r['replaced_by'] for r in d.t['retired_ids'] if r['session'] == 'S47'}
for r in d.t['retired_ids']:
    while r['replaced_by'] in gone and gone[r['replaced_by']]:
        d._note('set_retired', r['id'], f'replaced_by {r["replaced_by"]} -> {gone[r["replaced_by"]]} (that polity was merged)', W)
        r['replaced_by'] = gone[r['replaced_by']]; d._touch('retired_ids')

d.save()
