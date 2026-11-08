"""S48 — Stage 2.10, regional pass G07 South Europe, batch B5: polities starting 1914 or later (30).

Albania, Yugoslavia and its successor states, Greece 1924–, Spain 1931–, Italy 1946–, the communist party-states of Bulgaria,
Romania and Albania and their successors, Malta, the Vatican City State and Kosovo. Spans checked against English Wikipedia.
Rules: standards v1.7 (renaming is not re-proclamation), v1.9 (republics), v1.14 (communist party-states), R1, §3.2,
§3.3/§3.3a (gaps; government in exile), I2, I3 (S32 case note).
Decisions are switches below (see notes/sessions/2026-11-06-S48-G07-B5.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S48_G07_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S48) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and note on every B5 span; names; incumbent fixes (Bulgaria, Kosovo)
CODES = 'xkx'                 # D2: 'xkx' = Yugoslav states list every successor's code, and Kosovo gets the user-assigned code XKX
                              #     (new vocabulary term); 'iso' = successor codes only, Kosovo stays SRB
ALBANIA_GAP = (1916, 1918)    # D3: (1916, 1918) = gap from the fall of Durrës and Essad Pasha's exile to the Congress of Durrës;
                              #     (1916, 1920) = gap until the Congress of Lushnjë; None = no gap (status quo)
YUGO_START = 1943             # D4a: 1943 = Democratic Federal Yugoslavia, AVNOJ and the NKOJ holding liberated territory (I3 case note,
                              #      v1.14 (3)); 1945 = keep
ALBANIA_START = 1944          # D4b: 1944 = Democratic Government of Albania (Berat, October 1944); 1946 = keep
GREECE_1973 = 'third'         # D5: the junta's republic (June 1973 – July 1974): 'third' = first phase of the Hellenic Republic, which
                              #     starts in 1973 (v1.9, as Portugal 1974); 'separate' = a polity of its own (the 1974 government voided
                              #     its constitution); 'keep' = status quo (Kingdom to 1973, Third Republic from 1974, junta rulers absent)
BOSNIA = 'merge'              # D6: 'merge' = the Dayton Constitution says the Republic "shall continue its legal existence ... as a state"
                              #     (v1.9): one polity 1992–; 'separate' = status quo
SERBIA = 'fry_su'             # D7: 'fry_su' = FRY and the State Union are one state renamed under a new charter (v1.7, v1.9); the
                              #     Republic of Serbia (2006) stays separate; 'all' = Serbia also continues the State Union (as Sudan
                              #     2011); 'separate' = status quo (three polities)
LINEAGES = 'all'              # D9: 'all' = Spain, Greece, Italy, Romania, Bulgaria, Albania, Yugoslavia; 'planned' = the first five only;
                              #     None = no new lineages
RELATIONS = True              # D10: successions, secessions, restoration_of (Vatican)

d = Data('.', session='S48')
W = 'enwiki'

B5 = ['P01065', 'P01079', 'P01090', 'P01093', 'P01097', 'P01098', 'P01099', 'P01106', 'P01112', 'P01117', 'P01118', 'P01120',
      'P01126', 'P01199', 'P01246', 'P01248', 'P01257', 'P01296', 'P01299', 'P01309', 'P01313', 'P01318', 'P01319', 'P01326',
      'P01328', 'P01340', 'P01346', 'P01350', 'P01351', 'P01353']
NEW = {}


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


def add_phase(pid, name_en, name_zh, start, end, why):
    """Insert a phase (the toolkit has no add_phase; the row is logged like any other edit)."""
    ph = {c: '' for c in d.cols['phases']}
    ph.update({'phase_id': d.next_phase_id(pid), 'polity_id': pid, 'name_en': name_en, 'name_zh': name_zh,
               'start': str(start), 'end': str(end)})
    d.t['phases'].append(ph); d._touch('phases')
    d._note('add_phase', ph['phase_id'], f'{d.label(pid)}: {name_en} {start}–{end}. {why}', W)
    return ph['phase_id']


def grades(pid):
    r = next(r for r in d.t['ratings'] if r['scope_id'] == pid)
    g = {k: r[k] for k in ('area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')}
    g.update(note_en=f'Provisional: grades copied from {pid} ({d.label(pid)}) in S48; to be rated properly in Stage 3',
             note_zh=f'暂定：S48沿用{pid}之等级，待第3阶段正式评级')
    return g


def merge_same(keep, absorb, en, zh):
    d.merge(keep, absorb, source=W, reason_en=en, reason_zh=zh)
    d.join_spans(keep, source=W, reason='one state across a renaming and a new constitution (v1.7, v1.9)')


# ---- D1 incumbents (checked November 2026) ------------------------------------------------------------------------------
if NOTES:
    d.set_ruler(rid('P01299', 'Andrey Gyurov', 2026), end=2026, is_acting='true', source=W,
                reason='caretaker prime minister 19 February – 8 May 2026, succeeded by Rumen Radev',
                note_en='Caretaker prime minister', note_zh='看守内阁总理')
    d.set_ruler(rid('P01353', 'Albulena Haxhiu', 2026), end=2026, is_acting='true', source=W,
                reason='acting president as Speaker of the Assembly from 4 April 2026 until the election of Justina Shiroka Pula (6 October 2026)',
                note_en='Acting president as Speaker of the Assembly', note_zh='以议长身份代理总统')
    d.add_ruler('P01353', role='head_of_state', title_id='title.president', name_en='Justina Shiroka Pula', name_zh='尤斯蒂娜·希罗卡·普拉',
                start=2026, source=W, reason='elected by the Assembly on 6 October 2026 (2026 Kosovan presidential election)')

# ---- D2 present-day codes --------------------------------------------------------------------------------------------------
YU = 'SRB;HRV;SVN;BIH;MNE;MKD'
if CODES == 'xkx':
    d.add_term('countries', id='XKX', en='Kosovo', zh='科索沃', is_current='true', source=W,
               note_en='User-assigned code (used by the EU, the IMF and others); Kosovo has no ISO 3166-1 code',
               note_zh='自定义代码（欧盟、国际货币基金组织等使用）；科索沃无ISO 3166-1代码')
    YU += ';XKX'
    d.set_polity('P01353', present_day_codes='XKX', source=W)
for pid in ('P01079', 'P01112'):
    d.set_polity(pid, present_day_codes=YU, source=W)
for pid in ('P01328', 'P01346'):
    d.set_polity(pid, present_day_codes='SRB;MNE' + (';XKX' if CODES == 'xkx' else ''), source=W)

# ---- D3 Albania 1916–1918 -------------------------------------------------------------------------------------------------
wil = rid('P01065', 'Wilhelm I', 1914)
WIL_EN = 'Left Albania on 3 September 1914 and never abdicated; his reign officially ended with the republic (31 January 1925)'
WIL_ZH = '1914年9月3日离开阿尔巴尼亚，始终未退位；其统治于共和国成立（1925年1月31日）时正式结束'
d.rename_ruler(wil, note_en=WIL_EN, note_zh=WIL_ZH, source=W, reason='absent prince')
if ALBANIA_GAP:
    a, b = ALBANIA_GAP
    d.add_gap('P01065', last_year=a, resume_year=b, source=W,
              reason_en='Austro-Hungarian, Italian and French occupation; Essad Pasha\'s government in exile (§3.3a)')
    d.set_ruler(wil, end=a, source=W, reason='the years of occupation fall in the gap (§3.3a)')
    d.add_ruler('P01065', role='monarch', title_id='title.prince', name_en='Wilhelm I', name_zh=d.t['rulers'][[r['ruler_id'] for r in d.t['rulers']].index(wil)]['name_zh'],
                start=b, end=1925, source=W, reason='the principality resumed; the absent prince was never deposed until the republic',
                note_en=WIL_EN + ('; a High Council of Regency exercised his powers from 1920' if b <= 1920 else ''),
                note_zh=WIL_ZH + ('；1920年起由最高摄政委员会行使其职权' if b <= 1920 else ''))
    d.set_phase(phase_of('P01065', 1), name_en='Regency, Lushnjë Settlement and Zogu\'s Rise', name_zh='摄政、卢什涅体制与索古崛起',
                source=W, reason='the phase after the gap')
    if b == 1920:
        d.delete_ruler(rid('P01065', 'Turhan Përmeti', 1918), source=W,
                       reason='head of the government formed at Durrës under Italian occupation (1918–1920), inside the gap')

# ---- D4 founding dates of the communist states (v1.14 (3); I3 case note) ----------------------------------------------------
if YUGO_START == 1943:
    span('P01112', start=1943)
    d.set_ruler(rid('P01112', 'Ivan Ribar', 1945), start=1943, source=W,
                reason='President of the Presidium of AVNOJ from 29 November 1943, then of the Provisional and National Assembly',
                note_en='President of the Presidium of AVNOJ (1943–1945), then of the Presidium of the National Assembly',
                note_zh='南斯拉夫人民解放反法西斯委员会主席团主席（1943—1945年），后为国民议会主席团主席')
    d.set_ruler(rid('P01112', 'Josip Broz Tito', 1945), start=1943, source=W,
                reason='General Secretary of the Communist Party since 1939; the row starts with the polity')
if ALBANIA_START == 1944:
    span('P01118', start=1944)
    d.set_ruler(rid('P01118', 'Omer Nishani', 1946), start=1944, source=W,
                reason='Chairman of the Anti-Fascist National Liberation Council (head of state of the Democratic Government) from 1944',
                note_en='Chairman of the Anti-Fascist National Liberation Council (1944–1946), then of the Presidium of the People\'s Assembly',
                note_zh='反法西斯民族解放委员会主席（1944—1946年），后为人民议会主席团主席')
    d.set_ruler(rid('P01118', 'Enver Hoxha', 1946), start=1944, source=W,
                reason='First Secretary of the Communist Party (Party of Labour) since 1941; the row starts with the polity')

# ---- D5 Greece 1973–1974 -----------------------------------------------------------------------------------------------------
JUNTA = None
if GREECE_1973 == 'third':
    JUNTA = 'P01246'
    span('P01246', start=1973)
    d.set_phase('P01246-01', start=1974, source=W, reason='phase after the junta\'s republic')
    add_phase('P01246', "Junta's Republic", '军政府共和国', 1973, 1973, 'the junta abolished the monarchy (1 June 1973); fell in July 1974')
elif GREECE_1973 == 'separate':
    JUNTA = NEW['JR'] = d.add_polity(
        fields={'name_en': 'Hellenic Republic', 'name_zh': '希腊共和国', 'qualifier_en': 'Junta', 'qualifier_zh': '军政府时期',
                'region_id': 'reg.south_europe', 'present_day_codes': 'GRC', 'founder_en': 'Georgios Papadopoulos',
                'founder_zh': '乔治·帕帕多普洛斯', 'evidence_tier': 'A'},
        spans=[{'start': 1973, 'end': 1974}],
        phases=[{'name_en': "Junta's Republic", 'name_zh': '军政府共和国', 'start': 1973, 'end': 1974}],
        ratings=grades('P00979'),
        attributes=[{'attribute': a['attribute'], 'value_id': a['value_id'], 'role': a['role']}
                    for a in d.t['polity_attributes'] if a['polity_id'] == 'P00979' and not a['start'] and not a['end']],
        source=W, reason_en='the republic proclaimed by the junta (June 1973) until its fall (July 1974); the 1974 government voided its constitution')
if JUNTA:
    d.add_ruler(JUNTA, role='head_of_state', title_id='title.president', name_en='Georgios Papadopoulos', name_zh='乔治·帕帕多普洛斯',
                start=1973, end=1973, source=W, reason='President of the Republic from 1 June 1973 until the coup of 25 November 1973',
                note_en='Also prime minister until October 1973', note_zh='至1973年10月兼任总理')
    d.add_ruler(JUNTA, role='head_of_state', title_id='title.president', name_en='Phaedon Gizikis', name_zh='费冬·吉齐基斯',
                start=1973, end=1974, source=W, reason='installed by Dimitrios Ioannidis (25 November 1973); stayed in office under the '
                'civilian government until he resigned after the referendum (15 December 1974)',
                note_en='Installed by Brigadier Dimitrios Ioannidis, who held real power until July 1974', note_zh='由实际掌权至1974年7月之迪米特里奥斯·约安尼季斯准将扶立')
    d.add_ruler(JUNTA, role='head_of_government', title_id='title.prime_minister', name_en='Spyros Markezinis', name_zh='斯皮罗斯·马克齐尼斯',
                start=1973, end=1973, source=W, reason='prime minister 8 October – 25 November 1973')
    d.add_ruler(JUNTA, role='head_of_government', title_id='title.prime_minister', name_en='Adamantios Androutsopoulos',
                name_zh='阿达曼蒂奥斯·安德鲁措普洛斯', start=1973, end=1974, source=W, reason='prime minister 25 November 1973 – 24 July 1974')
    if GREECE_1973 == 'separate':
        d.add_ruler('P01246', role='head_of_state', title_id='title.president', name_en='Phaedon Gizikis', name_zh='费冬·吉齐基斯',
                    start=1974, end=1974, source=W, reason='remained president under the Karamanlis government until 15 December 1974')

# ---- D6 Bosnia and Herzegovina ---------------------------------------------------------------------------------------------
BIH = 'P01326'
if BOSNIA == 'merge':
    merge_same('P01326', 'P01340', 'the Dayton Constitution (1995) states that the Republic of Bosnia and Herzegovina, renamed Bosnia and '
               'Herzegovina, continues its legal existence as a state with its internal structure modified (v1.9)',
               '代顿宪法（1995年）规定波斯尼亚和黑塞哥维那共和国更名为波斯尼亚和黑塞哥维那，作为国家继续存在，仅改变内部结构（v1.9）')
    d.set_polity('P01326', name_en='Bosnia and Herzegovina', name_zh='波斯尼亚和黑塞哥维那', source=W)

# ---- D7 FRY, Serbia and Montenegro, Serbia ---------------------------------------------------------------------------------
SM = 'P01328' if SERBIA in ('fry_su', 'all') else 'P01346'
SRB = 'P01328' if SERBIA == 'all' else 'P01351'
if SERBIA in ('fry_su', 'all'):
    merge_same('P01328', 'P01346', 'the Constitutional Charter (4 February 2003) renamed the Federal Republic of Yugoslavia "Serbia and '
               'Montenegro" and made it a state union of two member states: the same state under a new name and charter (v1.7, v1.9)',
               '宪法宪章（2003年2月4日）将南斯拉夫联盟共和国更名为“塞尔维亚和黑山”，改为两成员国之国家联盟：同一国家更名并施行新宪章（v1.7、v1.9）')
    d.set_polity('P01328', name_en='State Union of Serbia and Montenegro', name_zh='塞尔维亚和黑山国家联盟', founder_en='Dobrica Ćosić',
                 founder_zh=d.polity('P01328')['founder_zh'], source=W)
if SERBIA == 'all':
    merge_same('P01328', 'P01351', 'Serbia continued the international personality of the State Union after Montenegro\'s independence '
               '(Charter, art. 60), as Sudan continued after 2011 (S37)', '黑山独立后，塞尔维亚依宪章第60条延续国家联盟之国际人格，同2011年后之苏丹（S37）')
    d.set_polity('P01328', name_en='Republic of Serbia', name_zh='塞尔维亚共和国', present_day_codes='SRB' + (';XKX' if CODES == 'xkx' else ''), source=W)

# ---- notes ---------------------------------------------------------------------------------------------------------------------
N = {}
ALB1 = ('Principality of Albania, from the Albanian delegation\'s offer of the throne to Wilhelm of Wied (21 February 1914) under the '
        'Organic Statute drawn up by the Great Powers\' International Commission of Control; he reached Durrës in March. Amid the Peasant '
        'Revolt and the Greek occupation of the south he left on 3 September 1914 and never abdicated; Essad Pasha Toptani then governed '
        'central Albania from Durrës as president of the Senate of Central Albania (October 1914), with Serbian and Italian support. ',
        '阿尔巴尼亚公国，自阿尔巴尼亚代表团依列强国际监督委员会所订《组织法》向维德的威廉献王位（1914年2月21日）起算；其于3月抵达都拉斯。'
        '农民起义与希腊占领南部之际，威廉于1914年9月3日离去，始终未退位；此后埃萨德帕夏·托普塔尼以中阿尔巴尼亚参议院主席身份（1914年10月）'
        '凭塞尔维亚与意大利支持自都拉斯统治中部。')
ALB_END = ('Ends with the proclamation of the Albanian Republic by the Constituent Assembly (31 January 1925, R1)',
           '1925年1月31日制宪议会宣告阿尔巴尼亚共和国而止（R1）')
if ALBANIA_GAP:
    a, b = ALBANIA_GAP
    N['P01065'] = [(ALB1[0] + 'Ends when Austro-Hungarian forces took Durrës and Essad\'s government left for exile (February 1916); '
                    'Austria-Hungary, Italy (which proclaimed a protectorate in 1917) and France then held the country',
                    ALB1[1] + '1916年2月奥匈军攻占都拉斯、埃萨德政府流亡而止；其后奥匈、意大利（1917年宣布保护）与法国分占全境'),
                   ((f'After a gap ({a}–{b}: Austro-Hungarian, Italian and French occupation; Essad Pasha\'s government in exile only, §3.3a), '
                     + ('the Congress of Durrës formed a national government under Turhan Përmeti (December 1918). ' if b == 1918 else '')
                     + 'The Congress of Lushnjë (January 1920) set up a High Council of Regency to exercise the powers of the absent prince, '
                     'the capital moved to Tirana and the Vlora War ended the Italian occupation (August 1920). The principality, its prince '
                     'never deposed, continues (§3.3). ' + ALB_END[0]),
                    (f'经中断（{a}—{b}年：奥匈、意大利、法国占领；埃萨德帕夏政府仅流亡在外，§3.3a）后，'
                     + ('都拉斯大会组成以图尔汉·佩尔梅提为首之国民政府（1918年12月）。' if b == 1918 else '')
                     + '卢什涅大会（1920年1月）设最高摄政委员会代行缺位亲王之职权，首都迁至地拉那，发罗拉战争结束意大利占领（1920年8月）。'
                     '公国及其从未被废之亲王延续（§3.3）。' + ALB_END[1]))]
else:
    N['P01065'] = [(ALB1[0] + 'Austro-Hungarian, Italian and French occupation (1916–1918) left only Essad\'s government in exile; the Congress '
                    'of Durrës (December 1918) and the Congress of Lushnjë (January 1920), which set up a High Council of Regency, restored a '
                    'national government. ' + ALB_END[0],
                    ALB1[1] + '1916—1918年奥匈、意大利、法国占领期间仅有埃萨德政府流亡在外；都拉斯大会（1918年12月）与设立最高摄政委员会之'
                    '卢什涅大会（1920年1月）恢复国民政府。' + ALB_END[1])]
N['P01093'] = [('Albanian Republic, proclaimed by the Constituent Assembly (31 January 1925) after Ahmet Zogu returned to power with Yugoslav '
                'help (December 1924): a change of state form (R1). Zogu was president with very broad powers under the Fundamental Statute of '
                '1925. Ends when the assembly proclaimed him King Zog I (1 September 1928, R1)',
                '阿尔巴尼亚共和国，艾哈迈德·索古借南斯拉夫之助重掌政权（1924年12月）后，由制宪议会宣告（1925年1月31日）：国家形态变更（R1）。'
                '依1925年《根本法》索古任总统、权力极广。1928年9月1日议会拥立其为国王索古一世而止（R1）')]
N['P01097'] = [('Albanian Kingdom, from the proclamation of Zog I (1 September 1928): a change of state form (R1), with a constitutional monarchy '
                'under the statute of 1928. Italian loans and the Tirana Pacts (1926–1927) brought heavy Italian influence, but Albania kept its '
                'own government and foreign relations. Ends with the Italian invasion (7 April 1939); Victor Emmanuel III took the crown of a '
                'puppet kingdom (I2) and Zog went into exile (formally deposed in 1946)',
                '阿尔巴尼亚王国，自索古一世称王（1928年9月1日）起算：国家形态变更（R1），依1928年宪章为君主立宪制。意大利贷款与《地拉那条约》'
                '（1926—1927年）使意大利影响极大，但阿尔巴尼亚仍自有政府与外交。1939年4月7日意大利入侵而止；维托里奥·埃马努埃莱三世取得傀儡王国王冠'
                '（I2），索古流亡（1946年被正式废黜）')]
PSRA_A = (('People\'s Socialist Republic of Albania, counted from the Democratic Government that the Anti-Fascist National Liberation Council '
           'formed at liberated Berat under Enver Hoxha (20 October 1944; Tirana from November): the communist-led regime that founded the '
           'state and built the communist party-state step by step (v1.14 (3); I3 case note). The People\'s Republic was proclaimed on '
           '11 January 1946. ',
           '阿尔巴尼亚社会主义人民共和国，自反法西斯民族解放委员会于已解放之培拉特组成以恩维尔·霍查为首之民主政府（1944年10月20日；11月起在地拉那）'
           '起算：共产党领导之建国政权，逐步建立共产党国家（v1.14（3）；I3案例说明）。1946年1月11日宣告人民共和国。')
          if ALBANIA_START == 1944 else
          ('People\'s Socialist Republic of Albania, from the proclamation of the People\'s Republic (11 January 1946); the Democratic Government '
           'of Enver Hoxha (October 1944) ruled before it. ',
           '阿尔巴尼亚社会主义人民共和国，自宣告人民共和国（1946年1月11日）起算；此前由恩维尔·霍查之民主政府（1944年10月起）执政。'))
N['P01118'] = [(PSRA_A[0] + 'The Party of Labour held a constitutional monopoly of power; the constitution of 1976 renamed the state People\'s '
                'Socialist Republic. Ends with the Law on Major Constitutional Provisions (29 April 1991), which created the Republic of Albania '
                'with a multiparty system (v1.14)',
                PSRA_A[1] + '劳动党依宪法垄断政权；1976年宪法改国名为社会主义人民共和国。1991年4月29日《主要宪法条款法》建立多党制阿尔巴尼亚共和国而止（v1.14）')]
N['P01309'] = [('Republic of Albania, from the Law on Major Constitutional Provisions (29 April 1991), which ended the Party of Labour\'s monopoly '
                '(v1.14). The collapse of the pyramid schemes and the unrest of 1997 and the constitution of 1998 are phases (v1.9)',
                '阿尔巴尼亚共和国，自《主要宪法条款法》（1991年4月29日）终结劳动党垄断起算（v1.14）。1997年金字塔骗局崩溃与动乱、1998年宪法均为阶段（v1.9）')]
N['P01079'] = [('Kingdom of Yugoslavia, proclaimed by Prince-Regent Alexander as the Kingdom of Serbs, Croats and Slovenes (1 December 1918): the '
                'union of the Kingdom of Serbia (joined by Montenegro through the Podgorica Assembly) with the State of Slovenes, Croats and Serbs. '
                'A union that created a new state (R1): unlike Sardinia → Italy (S47), it took a new name, a new constitution (Vidovdan, 1921) and '
                'new regnal numbers (Alexander I). Renamed Kingdom of Yugoslavia (October 1929) under King Alexander\'s dictatorship (v1.7); '
                'constitution of 1931; Banovina of Croatia (1939). Ends with the Axis invasion and capitulation (April 1941); the king and '
                'government went into exile in London. Nominally continued until the abolition of the monarchy (29 November 1945)',
                '南斯拉夫王国，由摄政王亚历山大宣告为塞尔维亚人、克罗地亚人和斯洛文尼亚人王国（1918年12月1日）：塞尔维亚王国（黑山经波德戈里察议会并入）'
                '与斯洛文尼亚人、克罗地亚人和塞尔维亚人国合并。此合并建立新国家（R1）：与撒丁→意大利（S47）不同，其采用新国名、新宪法（1921年维多夫丹宪法）'
                '与新君号序数（亚历山大一世）。1929年10月亚历山大国王独裁下更名南斯拉夫王国（v1.7）；1931年宪法；1939年设克罗地亚省。1941年4月轴心国入侵、'
                '投降而止；国王与政府流亡伦敦。名义上延续至1945年11月29日废除君主制')]
SFRY_A = (('Socialist Yugoslavia, counted from the second session of AVNOJ at Jajce (29 November 1943), which founded Democratic Federal Yugoslavia '
           'with the National Committee (NKOJ) under Tito as provisional government over the liberated territory (I3 case note); the exiled '
           'king was barred from returning. The Tito–Šubašić agreements led to a single provisional government (7 March 1945); the monarchy '
           'was abolished and the Federal People\'s Republic proclaimed on 29 November 1945. These are steps of the founding regime, which built '
           'the communist party-state (v1.14 (3)). ',
           '社会主义南斯拉夫，自南斯拉夫人民解放反法西斯委员会于亚伊采举行第二次会议（1943年11月29日）起算：该会议建立南斯拉夫民主联邦，以铁托领导之'
           '民族解放委员会为解放区临时政府（I3案例说明）；流亡国王被禁止返国。铁托—舒巴希奇协定促成统一临时政府（1945年3月7日）；1945年11月29日废除君主制、'
           '宣告联邦人民共和国。此皆建国政权之步骤，该政权逐步建立共产党国家（v1.14（3））。')
          if YUGO_START == 1943 else
          ('Socialist Yugoslavia, from the single provisional government of Democratic Federal Yugoslavia under Tito (7 March 1945); the monarchy '
           'was abolished and the Federal People\'s Republic proclaimed on 29 November 1945 (v1.14 (3)). ',
           '社会主义南斯拉夫，自铁托领导之南斯拉夫民主联邦统一临时政府（1945年3月7日）起算；1945年11月29日废除君主制、宣告联邦人民共和国（v1.14（3））。'))
N['P01112'] = [(SFRY_A[0] + 'Constitutions of 1946, 1953, 1963 (renamed Socialist Federal Republic) and 1974. Ends with the dissolution: Slovenia, '
                'Croatia (1991) and Macedonia (1991) seceded, Bosnia and Herzegovina followed (1992), and the Federal Republic of Yugoslavia was '
                'proclaimed (27 April 1992)',
                SFRY_A[1] + '1946、1953、1963（更名社会主义联邦共和国）与1974年宪法。解体而止：斯洛文尼亚、克罗地亚（1991年）与马其顿（1991年）脱离，'
                '波斯尼亚和黑塞哥维那继之（1992年），1992年4月27日宣告南斯拉夫联盟共和国')]
FRY_A = ('Federal Republic of Yugoslavia, formed by Serbia and Montenegro under the constitution of 27 April 1992 after the dissolution of the '
         'SFRY; its claim to continue the SFRY was not accepted, and it joined the UN as a new member in 2000. Kosovo came under UN '
         'administration in June 1999 (UNSCR 1244): a loss of territory, not a gap (§3.2). ',
         '南斯拉夫联盟共和国，社会主义南斯拉夫解体后由塞尔维亚与黑山依1992年4月27日宪法组成；其延续社会主义南斯拉夫之主张未获承认，2000年以新会员国加入'
         '联合国。1999年6月科索沃归联合国管理（安理会第1244号决议）：领土丧失，不计中断（§3.2）。')
SU_A = ('The Constitutional Charter (4 February 2003) renamed it Serbia and Montenegro, a state union of two member states, ',
        '宪法宪章（2003年2月4日）将其更名为塞尔维亚和黑山，为两成员国之国家联盟，')
SU_END = ('Ends with Montenegro\'s independence (3 June 2006); Serbia continued the union\'s international personality',
          '2006年6月3日黑山独立而止；塞尔维亚延续国家联盟之国际人格')
if SERBIA == 'fry_su':
    N[SM] = [(FRY_A[0] + SU_A[0] + 'the same state under a new name and charter (v1.7, v1.9; English Wikipedia treats 1992–2006 as one state). '
              + SU_END[0] + ', but its state institutions were those of the Republic of Serbia, a separate polity',
              FRY_A[1] + SU_A[1] + '同一国家更名并施行新宪章（v1.7、v1.9；英文维基百科视1992—2006年为同一国家）。' + SU_END[1] + '，但其国家机构乃塞尔维亚共和国'
              '之机构，另立为政体')]
elif SERBIA == 'all':
    N[SM] = [(FRY_A[0] + SU_A[0] + 'the same state under a new name and charter (v1.7, v1.9). After Montenegro\'s independence (3 June 2006) the '
              'Republic of Serbia continued the union\'s international personality (Charter, art. 60), so the state continues, as Sudan did '
              'after 2011 (S37); constitution of 2006. Kosovo declared independence in 2008 (not recognised by Serbia)',
              FRY_A[1] + SU_A[1] + '同一国家更名并施行新宪章（v1.7、v1.9）。2006年6月3日黑山独立后，塞尔维亚共和国依宪章第60条延续国家联盟之国际人格，故国家延续，'
              '同2011年后之苏丹（S37）；2006年宪法。2008年科索沃宣布独立（塞尔维亚不承认）')]
else:
    N['P01328'] = [(FRY_A[0] + 'Ends when the Constitutional Charter (4 February 2003) created the State Union of Serbia and Montenegro',
                    FRY_A[1] + '2003年2月4日宪法宪章建立塞尔维亚和黑山国家联盟而止')]
    N['P01346'] = [('State Union of Serbia and Montenegro, from the Constitutional Charter (4 February 2003), a state union of two member states '
                    'that succeeded the FRY. ' + SU_END[0], '塞尔维亚和黑山国家联盟，自宪法宪章（2003年2月4日）起算，为继承南斯拉夫联盟共和国之两成员国国家联盟。' + SU_END[1])]
if SERBIA != 'all':
    N['P01351'] = [('Republic of Serbia, the member state of the State Union, which became independent after Montenegro\'s secession (5 June 2006) '
                    'and continued the union\'s international personality. The union\'s own institutions ended; Serbia\'s state is the republic that '
                    'existed inside the federation, so it is a new polity (as the successor republics of 1991). Constitution of November 2006. Kosovo '
                    'declared independence in 2008 (not recognised by Serbia)',
                    '塞尔维亚共和国，原国家联盟成员国，黑山脱离后独立（2006年6月5日），延续国家联盟之国际人格。联盟自身机构终止；塞尔维亚之国家乃联邦内原有之共和国，'
                    '故为新政体（同1991年诸继承共和国）。2006年11月宪法。2008年科索沃宣布独立（塞尔维亚不承认）')]
N['P01350'] = [('Montenegro, independent after the referendum of 21 May 2006 (declared 3 June 2006). The Principality and Kingdom of Montenegro '
                '(ended 1916) are separate polities: the gap is far longer than 25 years (§3.3)',
                '黑山，2006年5月21日公投后独立（6月3日宣布）。黑山公国与王国（1916年终）另立为政体：中断远逾25年（§3.3）')]
N['P01313'] = [('Republic of Croatia, independent by the declaration of 25 June 1991 (in force 8 October 1991 after the Brioni moratorium). During '
                'the war of 1991–1995 the Republic of Serbian Krajina held about a quarter of the territory (not a gap: the government held the '
                'rest). Semi-presidential rule under Tuđman, parliamentary from 2000 (v1.9)',
                '克罗地亚共和国，1991年6月25日宣布独立（布里俄尼暂停期满后于1991年10月8日生效）。1991—1995年战争期间塞尔维亚克拉伊纳共和国据约四分之一国土'
                '（不计中断：政府据有其余部分）。图季曼时期为半总统制，2000年起为议会制（v1.9）')]
N['P01319'] = [('Republic of Slovenia, independent by the declaration of 25 June 1991; the Ten-Day War and the Brioni Agreement followed, and '
                'independence took effect on 8 October 1991',
                '斯洛文尼亚共和国，1991年6月25日宣布独立；其后十日战争与布里俄尼协定，1991年10月8日独立生效')]
N['P01318'] = [('Republic of North Macedonia, independent after the referendum of 8 September 1991 as the Republic of Macedonia. The insurgency of '
                '2001 and the Ohrid Agreement are phases; renamed North Macedonia under the Prespa Agreement (12 February 2019, v1.7)',
                '北马其顿共和国，1991年9月8日公投后以马其顿共和国之名独立。2001年武装冲突与奥赫里德协议为阶段；依普雷斯帕协议更名北马其顿（2019年2月12日，v1.7）')]
BIH_A = ('Republic of Bosnia and Herzegovina, independent after the referendum of 29 February – 1 March 1992 (declared 3 March 1992). During the '
         'war of 1992–1995 the government held only part of the country against Republika Srpska and Herzeg-Bosnia (not a gap). ',
         '波斯尼亚和黑塞哥维那共和国，1992年2月29日至3月1日公投后独立（3月3日宣布）。1992—1995年战争期间政府仅据部分国土，与塞族共和国及黑塞哥-波斯尼亚对峙（不计中断）。')
if BOSNIA == 'merge':
    N[BIH] = [(BIH_A[0] + 'The Dayton Constitution (14 December 1995) renamed it Bosnia and Herzegovina and states that it "shall continue its legal '
               'existence under international law as a state, with its internal structure modified": the same state (v1.9), now made up of the '
               'Federation and Republika Srpska. The High Representative\'s powers to impose laws and dismiss officials (from 1997) are recorded '
               'here; the I1 question they raise goes to 2.14',
               BIH_A[1] + '代顿宪法（1995年12月14日）将其更名为波斯尼亚和黑塞哥维那，并规定其“作为国家依国际法继续存在，仅改变内部结构”：同一国家（v1.9），'
               '由联邦与塞族共和国组成。高级代表自1997年起可强制立法、罢免官员，记录于此；其所涉I1问题留待2.14')]
else:
    N['P01326'] = [(BIH_A[0] + 'Ends with the Dayton Constitution (14 December 1995)', BIH_A[1] + '1995年12月14日代顿宪法而止')]
    N['P01340'] = [('Bosnia and Herzegovina, from the Dayton Constitution (14 December 1995): two entities under a constitution annexed to a peace '
                    'treaty, with a High Representative empowered to impose laws (from 1997)',
                    '波斯尼亚和黑塞哥维那，自代顿宪法（1995年12月14日）起算：依和约附件宪法由两实体组成，高级代表自1997年起可强制立法')]
N['P01353'] = [('Republic of Kosovo, from the declaration of independence (17 February 2008), counted under the I3 case note (S32): the government '
                'held almost all of the territory, although the Serb-majority north stayed outside its effective control for years. Supervised '
                'independence under the International Steering Group until September 2012, with KFOR and EULEX; recognised by about half of the '
                'UN members, not by Serbia. Under UN administration 1999–2008 (I2)',
                '科索沃共和国，自宣布独立（2008年2月17日）起算，依I3案例说明（S32）：政府据有几乎全部领土，惟塞族居多之北部多年不在其有效控制之下。'
                '2012年9月前受国际指导小组监督独立，并有驻科部队与欧盟法治团；约半数联合国会员国承认，塞尔维亚不承认。1999—2008年由联合国管理（I2）')]
N['P01090'] = [('Second Hellenic Republic, proclaimed by the Fourth National Assembly (25 March 1924) and confirmed by plebiscite (April 1924): a '
                'change of state form (R1). The Pangalos dictatorship (1925–1926) and the constitution of 1927 are phases (v1.9). Ends when '
                'Kondylis\'s coup (October 1935) and a plebiscite restored George II (November 1935)',
                '希腊第二共和国，由第四届国民议会宣告（1924年3月25日）并经公投确认（1924年4月）：国家形态变更（R1）。潘加洛斯独裁（1925—1926年）与1927年宪法为阶段'
                '（v1.9）。1935年10月孔迪利斯政变、11月公投使乔治二世复位而止')]
G3 = ('Third Hellenic Republic: after the fall of the junta (24 July 1974) Konstantinos Karamanlis formed a civilian government; it voided the '
      'junta\'s constitution and restored that of 1952 except for the form of state, which the referendum of 8 December 1974 settled in favour '
      'of the republic; constitution of 1975. ',
      '希腊第三共和国：军政府倒台（1974年7月24日）后，康斯坦丁诺斯·卡拉曼利斯组成文官政府，废止军政府宪法，恢复1952年宪法（国家形态条款除外），'
      '1974年12月8日公投定为共和；1975年宪法。')
if GREECE_1973 == 'third':
    N['P01246'] = [('Hellenic Republic, from the junta\'s abolition of the monarchy (1 June 1973), confirmed by its plebiscite of July 1973: a change '
                    'of state form (R1). Papadopoulos and, after Ioannidis\'s coup (November 1973), Gizikis were presidents. ' + G3[0] +
                    'The republic continued through this change of regime, with Gizikis in office until December 1974 (v1.9, as Portugal in 1974); '
                    'historiography counts the Third Republic from 1974',
                    '希腊共和国，自军政府废除君主制（1973年6月1日）并经其1973年7月公投确认起算：国家形态变更（R1）。帕帕多普洛斯及约安尼季斯政变（1973年11月）后之'
                    '吉齐基斯先后任总统。' + G3[1] + '共和国历此政权更替而延续，吉齐基斯留任至1974年12月（v1.9，同1974年之葡萄牙）；史学自1974年起计第三共和国')]
elif GREECE_1973 == 'separate':
    N[JUNTA] = [('Hellenic Republic of the junta, from the abolition of the monarchy (1 June 1973), confirmed by the plebiscite of July 1973: a change '
                 'of state form (R1). Papadopoulos and, after Ioannidis\'s coup (November 1973), Gizikis were presidents. Ends with the fall of the '
                 'junta (24 July 1974); the next government voided its constitution',
                 '军政府时期希腊共和国，自废除君主制（1973年6月1日）并经1973年7月公投确认起算：国家形态变更（R1）。帕帕多普洛斯及约安尼季斯政变（1973年11月）后之'
                 '吉齐基斯先后任总统。1974年7月24日军政府倒台而止；继任政府废止其宪法')]
    N['P01246'] = [(G3[0] + 'A new state order after the junta\'s republic (R1)', G3[1] + '为军政府共和国之后的新国家秩序（R1）')]
else:
    N['P01246'] = [(G3[0] + 'The junta\'s republic (June 1973 – July 1974) is not recorded as a polity (2.14)', G3[1] + '军政府共和国（1973年6月—1974年7月）未列为政体（2.14）')]
N['P01099'] = [('Second Spanish Republic, proclaimed on 14 April 1931 after the municipal elections and Alfonso XIII\'s departure (R1); constitution '
                'of December 1931. From July 1936 the Nationalist Spanish State was a rival polity in the civil war. Ends with the Nationalist '
                'victory (1 April 1939). Nominally continued as a government in exile until 1977',
                '西班牙第二共和国，市镇选举后阿方索十三世离国，于1931年4月14日宣告（R1）；1931年12月宪法。1936年7月起国民军之西班牙国为内战中之对立政体。'
                '1939年4月1日国民军胜利而止。名义上以流亡政府延续至1977年')]
N['P01106'] = [('Spanish State (Francoist Spain), from the Nationalist rising (July 1936) and Franco\'s appointment as head of state by the Junta of '
                'National Defence (1 October 1936); a rival polity of the Republic until 1939, as Joseph Bonaparte\'s Spain was of Bourbon Spain. '
                'The Law of Succession (1947) declared Spain a kingdom with Franco as regent for life (a phase, v1.4). Ends with Franco\'s death and '
                'the proclamation of Juan Carlos I (22 November 1975)',
                '西班牙国（佛朗哥西班牙），自国民军起事（1936年7月）及国防洪他任命佛朗哥为国家元首（1936年10月1日）起算；至1939年为共和国之对立政体，'
                '如约瑟夫·波拿巴之西班牙之于波旁西班牙。1947年《继承法》宣布西班牙为王国、佛朗哥为终身摄政（阶段，v1.4）。1975年佛朗哥去世、11月22日胡安·卡洛斯一世'
                '即位而止')]
N['P01257'] = [('Kingdom of Spain, from the proclamation of Juan Carlos I (22 November 1975), separate from the Spanish State by the new constitutional '
                'order of the transition: the Law for Political Reform (1977) and the Constitution of 1978 (§3.4)',
                '西班牙王国，自胡安·卡洛斯一世即位（1975年11月22日）起算，因民主过渡之新宪政秩序而与西班牙国分立：1977年《政治改革法》与1978年宪法（§3.4）')]
N['P01120'] = [('Italian Republic, from the institutional referendum of 2 June 1946 that ended the monarchy (R1); constitution of 1948. The change of '
                'party system in 1992–1994 ("Second Republic") is a phase (v1.9)',
                '意大利共和国，自1946年6月2日政体公投废除君主制（R1）起算；1948年宪法。1992—1994年政党体制剧变（“第二共和国”）为阶段（v1.9）')]
N['P01098'] = [('Vatican City State, created by the Lateran Treaty (11 February 1929; in force 7 June 1929) as the temporal territory of the Holy See, '
                'with the pope as sovereign. A new polity linked to the Papal States by `restoration_of`: the gap since 1870 is far longer than '
                '25 years (§3.3)',
                '梵蒂冈城国，依《拉特兰条约》（1929年2月11日签订，6月7日生效）设为圣座之世俗领土，教宗为君主。新政体，以`restoration_of`连接教皇国：'
                '自1870年起之中断远逾25年（§3.3）')]
N['P01126'] = [('Socialist Republic of Romania, from the forced abdication of Michael I and the proclamation of the Romanian People\'s Republic '
                '(30 December 1947): a change of state form (R1). The communist-led Groza government (from March 1945) ruled under the monarchy, '
                'a phase of the kingdom. Constitutions of 1948, 1952 and 1965 (renamed Socialist Republic). Ends with the revolution of December '
                '1989: the National Salvation Front renamed the state Romania and ended the party\'s leading role (v1.14)',
                '罗马尼亚社会主义共和国，自米哈伊一世被迫退位、宣告罗马尼亚人民共和国（1947年12月30日）起算：国家形态变更（R1）。共产党主导之格罗查政府（1945年3月起）'
                '在君主制下执政，为王国之阶段。1948、1952与1965年（更名社会主义共和国）宪法。1989年12月革命而止：救国阵线改国名为罗马尼亚并终止党的领导地位（v1.14）')]
N['P01296'] = [('Romania, from the revolution of December 1989 (v1.14); constitution of 1991',
                '罗马尼亚，自1989年12月革命起算（v1.14）；1991年宪法')]
N['P01117'] = [('People\'s Republic of Bulgaria, from the referendum that abolished the monarchy (8 September 1946; proclaimed 15 September): a '
                'change of state form (R1). The Fatherland Front government of the coup of 9 September 1944 ruled under the monarchy, a phase of the '
                'tsardom. Dimitrov Constitution (1947), Zhivkov Constitution (1971). Ends in 1990: the party\'s leading role was removed (January) and '
                'the state renamed Republic of Bulgaria (15 November 1990) (v1.14)',
                '保加利亚人民共和国，自公投废除君主制（1946年9月8日；15日宣告）起算：国家形态变更（R1）。1944年9月9日政变后之祖国阵线政府在君主制下执政，为沙皇国之阶段。'
                '1947年季米特洛夫宪法、1971年日夫科夫宪法。1990年而止：1月取消党的领导地位，11月15日改国名为保加利亚共和国（v1.14）')]
N['P01299'] = [('Republic of Bulgaria, from the change of name (15 November 1990) that completed the end of the communist party-state (v1.14); '
                'constitution of July 1991',
                '保加利亚共和国，自改国名（1990年11月15日）完成共产党国家之终结起算（v1.14）；1991年7月宪法')]
N['P01199'] = [('State of Malta, independent from Britain (21 September 1964) as a Commonwealth realm with Elizabeth II as queen. Ends when Malta '
                'became a republic within the Commonwealth (13 December 1974, R1, as other realms in S37)',
                '马耳他国，1964年9月21日脱离英国独立，为英联邦王国，伊丽莎白二世为女王。1974年12月13日成为英联邦内之共和国而止（R1，同S37之其他王国）')]
N['P01248'] = [('Republic of Malta, from the constitutional amendment of 13 December 1974 (R1); the last British forces left in 1979',
                '马耳他共和国，自1974年12月13日修宪起算（R1）；1979年英军撤离')]

if NOTES:
    live = alive()
    for pid, notes in N.items():
        if pid in live:
            sp = d.spans(pid)
            if len(sp) != len(notes):
                raise SystemExit(f'{pid}: {len(sp)} spans but {len(notes)} notes')
            for s, (en, zh) in zip(sp, notes):
                span(pid, int(s['span_no']), note_en=en, note_zh=zh)
    for pid in B5 + list(NEW.values()):
        if pid in live:
            for s in d.spans(pid):
                if s['source'] != W:
                    span(pid, int(s['span_no']))

    def nm(pid, t, en, zh, a='', b='', **kw):
        if pid in live:
            d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)
    nm('P01097', 'alternative', 'Kingdom of Albania', '阿尔巴尼亚王国')
    if ALBANIA_START == 1944:
        nm('P01118', 'historiographic', 'Democratic Government of Albania', '阿尔巴尼亚民主政府', 1944, 1946)
    nm('P01118', 'official', 'People\'s Republic of Albania', '阿尔巴尼亚人民共和国', 1946, 1976)
    nm('P01079', 'official', 'Kingdom of Serbs, Croats and Slovenes', '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国', 1918, 1929)
    nm('P01112', 'official', 'Democratic Federal Yugoslavia', '南斯拉夫民主联邦', YUGO_START, 1945)
    nm('P01112', 'official', 'Federal People\'s Republic of Yugoslavia', '南斯拉夫联邦人民共和国', 1945, 1963)
    if SERBIA in ('fry_su', 'all'):
        nm('P01328', 'official', 'Federal Republic of Yugoslavia', '南斯拉夫联盟共和国', 1992, 2003)
        nm('P01328', 'alternative', 'Serbia and Montenegro', '塞尔维亚和黑山', 2003, 2006)
    if SERBIA == 'all':
        nm('P01328', 'official', 'State Union of Serbia and Montenegro', '塞尔维亚和黑山国家联盟', 2003, 2006)
    if BOSNIA == 'merge':
        nm(BIH, 'official', 'Republic of Bosnia and Herzegovina', '波斯尼亚和黑塞哥维那共和国', 1992, 1995)
    nm('P01318', 'official', 'Republic of Macedonia', '马其顿共和国', 1991, 2019)
    nm('P01099', 'historiographic', 'Second Spanish Republic', '西班牙第二共和国')
    nm('P01106', 'historiographic', 'Francoist Spain', '佛朗哥西班牙')
    nm('P01090', 'historiographic', 'Second Hellenic Republic', '希腊第二共和国')
    nm('P01246', 'historiographic', 'Third Hellenic Republic', '希腊第三共和国', 1974, '')
    nm('P01126', 'official', 'Romanian People\'s Republic', '罗马尼亚人民共和国', 1947, 1965)

# ---- attribute ranges clipped to spans (after merges, gaps and new starts) --------------------------------------------------
for pid in alive() & (set(B5) | set(NEW.values())):
    sp = d.spans(pid)
    lo, hi = int(sp[0]['start']), sp[-1]['end']
    for a in [a for a in d.t['polity_attributes'] if a['polity_id'] == pid]:
        if hi and a['end'] and int(a['end']) > int(hi):
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: end {a["end"]} -> {hi} (span end)', W)
            a['end'] = hi; d._touch('polity_attributes')
        if a['start'] and int(a['start']) < lo:
            d._note('set_attribute', pid, f'{a["attribute"]} {a["value_id"]}: start {a["start"]} -> {lo} (span start)', W)
            a['start'] = str(lo); d._touch('polity_attributes')

# ---- D10 relations ---------------------------------------------------------------------------------------------------------------
live = alive()
if RELATIONS:
    def rel(a, b, y, en='', zh='', t='succeeded_by'):
        if a in live and b in live and a != b:
            d.add_relation(a, b, t, start=y, source=W, note_en=en, note_zh=zh)
    rel('P01065', 'P01093', 1925, 'Republic proclaimed', '宣告共和')
    rel('P01093', 'P01097', 1928, 'Zog I proclaimed king', '索古一世称王')
    rel('P01097', 'P01118', '', 'After the Italian and German occupation (1939–1944; puppet regimes, I2)', '经意大利与德国占领（1939—1944年；傀儡政权，I2）后')
    rel('P01118', 'P01309', 1991, 'Law on Major Constitutional Provisions', '《主要宪法条款法》')
    rel('P01079', 'P01112', '', 'After the Axis occupation (1941–' + str(YUGO_START) + '); the monarchy was abolished in 1945',
        '经轴心国占领（1941—' + str(YUGO_START) + '年）后；1945年废除君主制')
    for pid, y in (('P01313', 1991), ('P01319', 1991), ('P01318', 1991), (BIH, 1992)):
        rel(pid, 'P01112', y, 'Secession during the dissolution of Yugoslavia', '南斯拉夫解体中脱离', t='split_from')
    rel('P01328', 'P01112', 1992, 'Formed by Serbia and Montenegro after the dissolution', '解体后由塞尔维亚与黑山组成', t='split_from')
    if SERBIA == 'separate':
        rel('P01328', 'P01346', 2003, 'Constitutional Charter', '宪法宪章')
    if SERBIA != 'all':
        rel(SM, 'P01351', 2006, 'Montenegro\'s independence; Serbia continued the union\'s international personality', '黑山独立；塞尔维亚延续国家联盟之国际人格')
    rel('P01350', SM, 2006, 'Independence referendum', '独立公投', t='split_from')
    rel('P01353', SRB, 2008, 'Declaration of independence (not recognised by Serbia)', '宣布独立（塞尔维亚不承认）', t='split_from')
    if BOSNIA == 'separate':
        rel('P01326', 'P01340', 1995, 'Dayton Agreement', '代顿协定')
    rel('P00979', 'P01090', 1924, 'Republic proclaimed', '宣告共和')
    # Second Republic → Kingdom (1935) is the kingdom's second span; its note records the restoration (V18 forbids a link to an earlier polity)
    rel('P00979', JUNTA or 'P01246', 1973 if JUNTA else '', 'The junta abolished the monarchy (1 June 1973)' if JUNTA else 'Fall of the junta and the referendum of 1974',
        '军政府废除君主制（1973年6月1日）' if JUNTA else '军政府倒台与1974年公投')
    if GREECE_1973 == 'separate':
        rel(JUNTA, 'P01246', 1974, 'Fall of the junta (24 July 1974)', '军政府倒台（1974年7月24日）')
    rel('P01037', 'P01099', 1931, 'Alfonso XIII left; republic proclaimed', '阿方索十三世离国；宣告共和')
    rel('P01099', 'P01106', 1939, 'Nationalist victory in the civil war', '国民军赢得内战')
    rel('P01106', 'P01257', 1975, 'Franco\'s death; Juan Carlos I proclaimed', '佛朗哥去世；胡安·卡洛斯一世即位')
    rel('P01126', 'P01296', 1989, 'Revolution of December 1989', '1989年12月革命')
    rel('P01117', 'P01299', 1990, 'End of the communist party-state (v1.14)', '共产党国家终结（v1.14）')
    rel('P01199', 'P01248', 1974, 'Republic proclaimed', '宣告共和')
    rel('P01098', 'P00317', '', 'Lateran Treaty (1929); the gap since 1870 exceeds 25 years (§3.3)', '拉特兰条约（1929年）；1870年以来之中断逾25年（§3.3）', t='restoration_of')

# ---- D9 lineages ---------------------------------------------------------------------------------------------------------------
if LINEAGES:
    def lin(en, zh, members, nen, nzh):
        d.add_lineage(en, zh, [m for m in members if m in live], source=W, note_en=nen, note_zh=nzh)
    lin('Spain', '西班牙', ['P00773', 'P00855', 'P01036', 'P01037', 'P01099', 'P01106', 'P01257'],
        'The Spanish monarchy from the union of the crowns under Charles I (1516) and its successors: the Bourbon kingdom (1700; whether this '
        'split stands is a 2.14 item), the First Republic (1873), the Restoration (1874), the Second Republic (1931), the Francoist State '
        '(1936; rival of the Republic until 1939) and the Kingdom (1975). Joseph Bonaparte\'s client kingdom (1808–1813) and the crowns of '
        'Castile and Aragon before 1516 are outside the lineage',
        '自查理一世合并诸王冠（1516年）起之西班牙君主国及其后继：波旁王国（1700年；此分立是否成立留待2.14）、第一共和国（1873年）、复辟王国（1874年）、'
        '第二共和国（1931年）、佛朗哥国家（1936年；至1939年与共和国对立）与王国（1975年）。约瑟夫·波拿巴之附庸王国（1808—1813年）及1516年前之卡斯蒂利亚、'
        '阿拉贡王冠不在其内')
    lin('Greece', '希腊', ['P00970', 'P00979', 'P01090'] + ([JUNTA] if GREECE_1973 == 'separate' else []) + ['P01246'],
        'The modern Greek state from the Provisional Administration (1822): the Hellenic State, the Kingdom (1832; restored 1935), the Second '
        'Republic (1924) and the Hellenic Republic' + (' of the junta (1973) and the Third Republic (1974)' if GREECE_1973 == 'separate' else
                                                       ' (1973)' if GREECE_1973 == 'third' else ' (1974)') +
        '. Gap: Axis occupation (1941–1944)',
        '自临时行政当局（1822年）起之近代希腊国家：希腊国、王国（1832年；1935年复辟）、第二共和国（1924年）与' +
        ('军政府时期共和国（1973年）及第三共和国（1974年）' if GREECE_1973 == 'separate' else '希腊共和国（1973年）' if GREECE_1973 == 'third'
         else '希腊共和国（1974年）') + '。中断：轴心国占领（1941—1944年）')
    lin('Italy', '意大利', ['P00870', 'P01120'],
        'The Kingdom of Sardinia, renamed Kingdom of Italy (1861, v1.7), and the Italian Republic (1946, R1). The Napoleonic Italian Republic '
        'and Kingdom of Italy (1797–1814) are outside the lineage',
        '撒丁王国（1861年更名意大利王国，v1.7）与意大利共和国（1946年，R1）。拿破仑时期之意大利共和国与意大利王国（1797—1814年）不在其内')
    lin('Romania', '罗马尼亚', ['P01027', 'P01126', 'P01296'],
        'The Romanian United Principalities (1862) and Kingdom of Romania, the People\'s (Socialist) Republic (1947, R1) and Romania (1989, v1.14). '
        'Wallachia and Moldavia before 1862 are outside the lineage',
        '罗马尼亚联合公国（1862年）与罗马尼亚王国、人民（社会主义）共和国（1947年，R1）与罗马尼亚（1989年，v1.14）。1862年前之瓦拉几亚与摩尔达维亚不在其内')
    lin('Bulgaria', '保加利亚', ['P00293', 'P00545', 'P01040', 'P01117', 'P01299'],
        'The First and Second Bulgarian Empires and the modern state: the Principality and Tsardom (1879), the People\'s Republic (1946) and the '
        'Republic (1990), the "three Bulgarian states" of Bulgarian historiography. Gaps: Byzantine rule (1018–1185) and Ottoman rule '
        '(1396–1878). Old Great Bulgaria is outside the lineage',
        '第一、第二保加利亚帝国与近代国家：公国及沙皇国（1879年）、人民共和国（1946年）与共和国（1990年），即保加利亚史学所称“三个保加利亚国家”。'
        '中断：拜占庭统治（1018—1185年）与奥斯曼统治（1396—1878年）。大保加利亚不在其内')
    if LINEAGES == 'all':
        lin('Albania', '阿尔巴尼亚', ['P01065', 'P01093', 'P01097', 'P01118', 'P01309'],
            'The Principality (1914), the Republic (1925), the Kingdom (1928), the People\'s Socialist Republic (' + str(ALBANIA_START) +
            ', R1) and the Republic of Albania (1991, v1.14). Gap: Italian and German occupation (1939–1944; puppet regimes, I2)',
            '公国（1914年）、共和国（1925年）、王国（1928年）、社会主义人民共和国（' + str(ALBANIA_START) + '年，R1）与阿尔巴尼亚共和国（1991年，v1.14）。'
            '中断：意大利与德国占领（1939—1944年；傀儡政权，I2）')
        lin('Yugoslavia', '南斯拉夫', ['P01079', 'P01112', 'P01328'] + (['P01346'] if SERBIA == 'separate' else []),
            'The Kingdom of Serbs, Croats and Slovenes / Yugoslavia (1918), socialist Yugoslavia (' + str(YUGO_START) + ') and the Federal '
            'Republic of Yugoslavia / Serbia and Montenegro (1992' + ('' if SERBIA == 'all' else '–2006') + '). Gap: Axis occupation (1941–'
            + str(YUGO_START) + '). The other successor republics are outside the lineage',
            '塞尔维亚人、克罗地亚人和斯洛文尼亚人王国／南斯拉夫王国（1918年）、社会主义南斯拉夫（' + str(YUGO_START) + '年）与南斯拉夫联盟共和国／塞尔维亚和黑山'
            '（1992' + ('' if SERBIA == 'all' else '—2006') + '年）。中断：轴心国占领（1941—' + str(YUGO_START) + '年）。其他继承共和国不在其内')

# ---- retired IDs that pointed at a polity now merged away are re-pointed ----------------------------------------------------
gone = {r['id']: r['replaced_by'] for r in d.t['retired_ids'] if r['session'] == 'S48'}
for r in d.t['retired_ids']:
    while r['replaced_by'] in gone and gone[r['replaced_by']]:
        d._note('set_retired', r['id'], f'replaced_by {r["replaced_by"]} -> {gone[r["replaced_by"]]} (that polity was merged)', W)
        r['replaced_by'] = gone[r['replaced_by']]; d._touch('retired_ids')

d.save()
