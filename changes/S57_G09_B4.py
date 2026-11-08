"""S57 — Stage 2.12, regional pass G09 East Europe and the Americas, batch B4: the Caribbean (23 sheet rows).

Haiti (First Empire, State of Haiti, Kingdom of Haiti, Republic of Haiti, Second Empire); Dominican Republic (First, Second, Third and
Fourth Republics); Cuba (First Republic, Socialist Republic); Trinidad and Tobago (realm, republic), Jamaica, Barbados (dominion,
republic), the Bahamas, Grenada, Dominica, Saint Lucia, Saint Vincent and the Grenadines, Antigua and Barbuda, Saint Kitts and Nevis.
Spans checked against English Wikipedia (November 2026) and incumbents against news reports.
Rules: I1, I2, I3, §3.3 (restorations, c4 numbered republics), §3.3a (gaps), v1.9 (republics), v1.14 (3) (communist party-state built
by the founding regime), v1.19 (elevations of title), A.2, A.3 (party leaders; acting holders), and the S53 (founding regimes count
from their first government holding territory) and S56 (numbered republics split only where the numbering marks a collapse and
re-foundation) conventions.
Decisions are switches below (see notes/sessions/2026-11-07-S57-G09-B4.md). Values are the recommendations (proposed, not yet
approved).

Run from the repo root:  python changes/S57_G09_B4.py   then  python scripts/validate.py
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S57) -----------------------------------------------------------------------------------------
NOTES = True                  # D1: source and bilingual note on every B4 span; names; codes (Haiti 1822–1844 also DOM); label of
                              #     Saint Kitts and Nevis without brackets; Haitian republic phase 1820 (unification)
DR2_START = 1863              # D2: 1863 = the Restoration government at Santiago (14 September 1863), which declared independence and
                              #     held the Cibao (S53 founding regime); 1865 = keep (Spanish withdrawal)
DR_MERGE = True               # D3: True = Third and Fourth Dominican Republics one polity 1924– (v1.9: civil war, inter-American
                              #     intervention and the constitution of 1966 inside one republic; the numbering of 1966 is disputed);
                              #     False = keep two polities
DR3_START = 1924              # D4: 1924 = Vásquez inaugurated and the US military government ended (12 July 1924); 1922 = the
                              #     provisional government of Vicini Burgos under the occupation (21 October 1922)
CUBA_GAP = True               # D5: True = gap 1906–1909 (US Provisional Government of Cuba under Taft and Magoon; §3.3a), the same
                              #     republic resuming in 1909 (§3.3); False = no gap (provisional government read as acting for Cuba)
RULERS = True                 # D6: A.3 party leaders of Cuba; Dessalines as Governor-General for life (A.2); Dominican Restoration
                              #     presidents (with D2) and Henríquez y Carvajal (1916); duplicate removed; incumbents
LINEAGES = True               # D7: Haiti, Dominican Republic, Cuba, Trinidad and Tobago, Barbados
RELATIONS = True              # D8

d = Data('.', session='S57')
W = 'enwiki'

HE1, HST, HREP, HKG, HE2 = 'P00919', 'P00926', 'P00927', 'P00939', 'P01004'
DR1, DR2, DR3, DR4 = 'P00998', 'P01026', 'P01091', 'P01210'
CU1, CU2 = 'P01051', 'P01159'
TT1, JAM, BB1, BHS, GRD, TT2, DMA, LCA, VCT, ATG, KNA, BB2 = (
    'P01186', 'P01190', 'P01209', 'P01242', 'P01245', 'P01263', 'P01270', 'P01277', 'P01278', 'P01281', 'P01284', 'P01358')
FR1, SPAIN, SPAIN2 = 'P00904', 'P00855', 'P01037'
DR = DR4 if DR_MERGE else DR3          # the polity that holds 1924– (or 1924–1966)


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def span(pid, n=1, **kw):
    if pid in alive():
        d.set_span(pid, n, source=W, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def ruler(pid, en, zh, a, b, title, role, why, **kw):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=a, end=b, source=W, reason=why, **kw)


def add_phase_at(pid, at, en, zh, why):
    """Cut the phase covering year `at` so that a new phase starts in `at` (grades copied; Stage 3 re-rates)."""
    for p in d.phases(pid):
        ps, pe = int(p['start']), d._end(p['end'])
        if ps < at <= pe:
            q = dict(p)
            q.update({'phase_id': d.next_phase_id(pid), 'start': str(at), 'name_en': en, 'name_zh': zh, 'note_en': '',
                      'note_zh': '', 'legacy_score': ''})
            d.t['phases'].append(q)
            for n in ('ratings', 'measures'):
                for r in [r for r in d.t[n] if r['scope_id'] == p['phase_id']]:
                    d.t[n].append({**r, 'scope_id': q['phase_id']}); d._touch(n)
            d._note('split_phase', f'{p["phase_id"]};{q["phase_id"]}', f'{d.label(pid)}: new phase {en} from {at} '
                    f'(grades copied). {why}', W)
            p['end'] = str(at - 1)
            d._touch('phases')
            return p['phase_id'], q['phase_id']
    raise SystemExit(f'{pid}: no phase covers {at}')


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


def rel(a, b, t, start='', end='', en='', zh='', **kw):
    if a in alive() and b in alive():
        d.add_relation(a, b, t, start=start, end=end, source=W, note_en=en, note_zh=zh, **kw)


# ---- D2 Second Dominican Republic: start -----------------------------------------------------------------------------------------
if DR2_START != 1865:
    span(DR2, start=DR2_START)
    if RULERS:
        T = 'title.president_of_the_provisional_government_linshizhengfuzongtong'
        ruler(DR2, 'José Antonio Salcedo', '何塞·安东尼奥·萨尔塞多', 1863, 1864, T, 'head_of_state',
              'President of the Restoration government at Santiago, 14 September 1863 – 10 October 1864 (S57 D2)')
        ruler(DR2, 'Gaspar Polanco', '加斯帕尔·波兰科', 1864, 1865, T, 'head_of_state',
              'President of the Restoration government, 10 October 1864 – 24 January 1865 (S57 D2)')
        ruler(DR2, 'Benigno Filomeno de Rojas', '贝尼尼奥·菲洛梅诺·德罗哈斯', 1865, 1865, T, 'head_of_state',
              'President of the Restoration government, 24 January – 24 March 1865 (S57 D2)')
if RULERS:
    ruler(DR2, 'Pedro Antonio Pimentel', '佩德罗·安东尼奥·皮门特尔', 1865, 1865, 'title.president', 'head_of_state',
          'President under the constitution of the Restoration, 25 March – 4 August 1865 (missing from the data; A.3)')
    ruler(DR2, 'Francisco Henríquez y Carvajal', '弗朗西斯科·恩里克斯-卡瓦哈尔', 1916, 1916, 'title.provisional_president', 'head_of_state',
          'provisional president elected by Congress, 31 July – 29 November 1916, until the US military government (A.3)')

# ---- D4 Third Dominican Republic: start ---------------------------------------------------------------------------------------
if DR3_START != 1924:
    span(DR3, start=DR3_START)
    ruler(DR3, 'Juan Bautista Vicini Burgos', '胡安·包蒂斯塔·维奇尼·布尔戈斯', 1922, 1924, 'title.provisional_president', 'head_of_state',
          'provisional president under the Hughes–Peynado plan, 21 October 1922 – 12 July 1924 (S57 D4 alternative)')

# ---- D3 Third + Fourth Dominican Republic -----------------------------------------------------------------------------------
if DR_MERGE:
    for p in d.phases(DR3):
        if p['end'] == '1966':
            d.set_phase(p['phase_id'], end='1965', source=W, reason='the next phase starts in 1966 (merge, S57 D3)')
    d.merge(DR4, DR3, source=W, reason_en='v1.9: the Dominican republic continued through the civil war and inter-American intervention of '
            '1965–1966 (Dominican governments throughout: Caamaño, Imbert, the provisional government of García-Godoy) and the constitution '
            'of 1966; the numbering of a Fourth Republic from 1966 is disputed (the Academia Dominicana de la Historia sees the Third '
            'Republic continuing), so it marks no collapse and re-foundation (S56)',
            reason_zh='v1.9：多米尼加共和国历经1965—1966年内战与美洲国家干预（始终有多米尼加政府：卡马尼奥、因贝尔特、加西亚-戈多伊临时政府）及1966年宪法而延续；1966年起“第四共和国”之编号有争议（多米尼加历史学院认为第三共和国延续），故不标志崩溃与重建（S56）')
    d.join_spans(DR4, source=W, reason='one republic from 1924 (S57 D3)')
    d.set_polity(DR4, qualifier_en='Third Republic', qualifier_zh='第三共和国', founder_en='Horacio Vásquez',
                 founder_zh='奥拉西奥·巴斯克斯', source=W)
    # capital: the city was called Ciudad Trujillo only 1936–1961 (the merge carried the Third Republic's row for 1924–1966)
    caps = [r for r in d.t['polity_attributes'] if r['polity_id'] == DR4 and r['attribute'] == 'capital']
    ct = [r for r in caps if r['value_id'] == 'place.ciudad_trujillo']
    sd = [r for r in caps if r['value_id'] == 'place.santo_domingo']
    if ct and sd:
        ct[0].update({'start': '1936', 'end': '1961', 'source': W})
        sd[0].update({'start': '1962', 'source': W})
        d.t['polity_attributes'].append({**sd[0], 'start': str(DR3_START), 'end': '1935', 'is_primary': 'false'})
        d._touch('polity_attributes')
        d._note('set_attribute', DR4, 'capital: Santo Domingo 1924–1935 and 1962–, Ciudad Trujillo 1936–1961 (renamed 1936, name restored '
                'November 1961)', W)

# ---- D5 Cuba 1906–1909 ------------------------------------------------------------------------------------------------------
if CUBA_GAP:
    d.add_gap(CU1, last_year=1906, resume_year=1909, source=W,
              reason_en='US Provisional Government of Cuba (29 September 1906 – 28 January 1909) under Taft and Magoon after Estrada Palma '
                        'resigned and Congress elected no successor; no Cuban government of its own (§3.3a)',
              note_en='After a gap (1906–1909: the US Provisional Government of Cuba under William H. Taft and Charles E. Magoon, set up under the Platt Amendment after President Estrada Palma resigned and Congress elected no successor), the same republic and the constitution of 1901 resumed with José Miguel Gómez, elected in 1908 and inaugurated on 28 January 1909 (§3.3). The revolution of 1933, the constitution of 1940 and Batista\'s coup of 1952 are phases (v1.9). The Platt Amendment (US right of intervention, limits on treaties and debt) stood until 1934: whether the republic meets I2 before then is part of the 2.14 item on client and protected states in the Americas. Ends 1959: Batista fled on 1 January 1959 and the revolutionary government took power.',
              note_zh='经中断（1906—1909年：埃斯特拉达·帕尔马总统辞职、国会未选出继任者后，美国依《普拉特修正案》设立古巴临时政府，由威廉·塔夫脱与查尔斯·马贡主持）后，同一共和国及1901年宪法恢复，何塞·米格尔·戈麦斯1908年当选、1909年1月28日就职（§3.3）。1933年革命、1940年宪法及1952年巴蒂斯塔政变为阶段（v1.9）。《普拉特修正案》（美国干预权，条约与债务限制）施行至1934年：此前共和国是否符合I2列入2.14美洲附庸与保护国条目。1959年终：巴蒂斯塔于1959年1月1日出逃，革命政府掌权。')
    d.delete_ruler(rid(CU1, 'Charles Edward Magoon', 1906), source=W,
                   reason='US provisional governor; officials of a foreign administration during a gap are not rulers (§3.3a, A.3; S57 D5)')

# ---- D6 rulers and incumbents ------------------------------------------------------------------------------------------------------
if RULERS:
    d.add_term('titles', id='title.governor_general_for_life', en='Governor-General for Life', zh='终身总督', gender='n', source=W)
    d.add_term('titles', id='title.first_secretary_of_pcc', en='First Secretary of the PCC', zh='古共中央第一书记', gender='n', source=W,
               note_en='First Secretary of the Central Committee of the Communist Party of Cuba', note_zh='古巴共产党中央委员会第一书记')
    ruler(HE1, 'Jean-Jacques Dessalines', '让-雅克·德萨林', 1804, 1804, 'title.governor_general_for_life', 'head_of_state',
          'Governor-General for life from 1 January 1804 until proclaimed emperor (22 September 1804) (A.2: a new title is a new row)')
    d.set_ruler([r for r in d.rulers(HE1) if r['title_id'] == 'title.emperor'][0]['ruler_id'],
                alt_name_en='Jacques I', alt_name_zh='雅克一世', source=W, reason='regnal name',
                note_en='Proclaimed emperor on 22 September 1804, crowned 6 October 1804; assassinated 17 October 1806',
                note_zh='1804年9月22日称帝，10月6日加冕；1806年10月17日遇刺')
    d.set_ruler([r for r in d.rulers(HKG) if r['title_id'] == 'title.king'][0]['ruler_id'], alt_name_en='Henri I', alt_name_zh='亨利一世',
                source=W, reason='regnal name')
    d.set_ruler([r for r in d.rulers(HE2) if r['title_id'] == 'title.emperor'][0]['ruler_id'], alt_name_en='Faustin I', alt_name_zh='福斯坦一世',
                source=W, reason='regnal name')
    for en, zh, a, b in (('Fidel Castro', '菲德尔·卡斯特罗', 1965, 2011), ('Raúl Castro', '劳尔·卡斯特罗', 2011, 2021),
                         ('Miguel Díaz-Canel', '米格尔·迪亚斯-卡内尔', 2021, '')):
        ruler(CU2, en, zh, a, b, 'title.first_secretary_of_pcc', 'party_leader',
              'First Secretary of the Communist Party of Cuba (A.3: party leader of a communist party-state)')
    dup = [r for r in d.rulers(DR) if r['name_en'] == 'Rafael Estrella Ureña']
    if len(dup) > 1:
        d.delete_ruler(dup[1]['ruler_id'], source=W, reason='duplicate of ' + dup[0]['ruler_id'] + ' (acting president 3 March – 16 August 1930)')
        d.set_ruler(dup[0]['ruler_id'], is_acting='true', source=W, reason='acting president 3 March – 16 August 1930')
    d.set_ruler(rid(HREP, 'Laurent Saint-Cyr', 2025), end=2026, source=W,
                reason='the Transitional Presidential Council dissolved on 7 February 2026 at the end of its mandate')
    d.set_ruler(rid(HREP, 'Alix Didier Fils-Aimé', 2026), source=W, reason='sole executive from 7 February 2026',
                note_en='Prime Minister since 11 November 2024; sole executive after the Transitional Presidential Council\'s mandate ended (7 February 2026)',
                note_zh='2024年11月11日起任总理；过渡总统委员会任期届满（2026年2月7日）后独掌行政权')
    d.set_ruler(rid(LCA, 'Errol Charles', 2021), end=2026, source=W, reason='demitted office on 31 July 2026',
                note_en='Acting 11 November 2021 – 31 October 2024, Governor-General from 1 November 2024 to 31 July 2026',
                note_zh='2021年11月11日至2024年10月31日代理，2024年11月1日至2026年7月31日任总督')
    ruler(LCA, 'Felix Finisterre', '费利克斯·菲尼斯特雷', 2026, '', 'title.governor_general', 'governor_general',
          'acting Governor-General from 1 August 2026 (Office of the Prime Minister, 3 August 2026)', is_acting='true')

# ---- D1 codes, label, phase -------------------------------------------------------------------------------------------------------
if NOTES:
    d.set_polity(HREP, present_day_codes='HTI;DOM', source=W)
    d.set_polity(KNA, name_en='Federation of Saint Christopher and Nevis', source=W)
    add_phase_at(HREP, 1820, 'Unified Republic', '统一共和国',
                 'Boyer reunited Haiti (1820) and ruled the whole of Hispaniola from 1822 to 1844')

# ---- D1 notes and names ----------------------------------------------------------------------------------------------------------
if NOTES:
    span(HE1, note_en='Independence proclaimed at Gonaïves on 1 January 1804 by Jean-Jacques Dessalines, Governor-General for life, after the defeat of the French expedition; proclaimed Emperor Jacques I (22 September 1804) under the imperial constitution of 20 May 1805. Ends 1806: Dessalines was assassinated (17 October 1806) and the country split between Christophe\'s State of Haiti in the north and the republic of Pétion in the south.',
         note_zh='法国远征军败后，终身总督让-雅克·德萨林于1804年1月1日在戈纳伊夫宣布独立；1804年9月22日称帝为雅克一世，1805年5月20日颁行帝国宪法。1806年终：德萨林遇刺（1806年10月17日），国家分裂为北方克里斯托夫之海地国与南方佩蒂翁之共和国。')
    nm(HE1, 'official', 'Empire of Haiti', '海地帝国', 1804, 1806, note_en='French: Empire d\'Haïti', note_zh='法语：Empire d\'Haïti')
    span(HST, note_en='Northern state of Henri Christophe, who rejected the republican constitution of December 1806 that curtailed the presidency and ruled the north from Cap-Haïtien as President and Generalissimo for life under the constitution of 17 February 1807. Ends 1811: Christophe proclaimed himself King Henri I (26 March 1811) with a royal constitution and a hereditary monarchy — a change of state form with a new fundamental law (v1.19 (a), (c)).',
         note_zh='亨利·克里斯托夫之北方国家：他拒绝1806年12月削弱总统权力之共和宪法，依1807年2月17日宪法以终身总统兼大元帅身份自海地角统治北方。1811年终：克里斯托夫自立为国王亨利一世（1811年3月26日），颁布王国宪法并立世袭君主制——国体改变并颁行新根本法（v1.19 (a)、(c)）。')
    nm(HST, 'historiographic', 'Northern Haiti', '北海地', 1806, 1811)
    span(HKG, note_en='Kingdom of Henri I in the north (proclaimed 26 March 1811, crowned 2 June 1811), with a hereditary nobility, the Code Henry, the capital Cap-Henry and the palace of Sans-Souci and the Citadelle Laferrière. Ends 1820: after a stroke and a mutiny Henri I shot himself (8 October 1820) and the north was annexed by Boyer\'s republic.',
         note_zh='北方亨利一世之王国（1811年3月26日宣布，6月2日加冕），设世袭贵族，颁《亨利法典》，都亨利角，建无忧宫与拉费里埃城堡。1820年终：亨利一世中风且遭兵变，开枪自尽（1820年10月8日），北方为布瓦耶之共和国兼并。')
    span(HREP, note_en='Founded by the constituent assembly at Port-au-Prince (constitution of 27 December 1806); Christophe, elected president, refused, and Alexandre Pétion was elected in March 1807 (president for life from 1816). Jean-Pierre Boyer reunited Haiti after Christophe\'s death (1820) and took the eastern, formerly Spanish part of the island (February 1822): the republic ruled all Hispaniola until the Dominican independence of 27 February 1844. France recognised Haitian independence for an indemnity (1825). Ends 1849 (first span): President Faustin Soulouque proclaimed himself emperor (26 August 1849).',
         note_zh='由太子港制宪会议建立（1806年12月27日宪法）；当选总统之克里斯托夫拒绝就任，亚历山大·佩蒂翁于1807年3月当选（1816年起终身总统）。让-皮埃尔·布瓦耶于克里斯托夫死后（1820年）统一海地，并于1822年2月取得原属西班牙之岛东部：共和国统治全伊斯帕尼奥拉岛至1844年2月27日多米尼加独立。法国以赔款为条件承认海地独立（1825年）。1849年终（第一段）：福斯坦·苏鲁克总统称帝（1849年8月26日）。')
    span(HREP, 2, note_en='After a gap (1849–1859: Faustin Soulouque\'s Second Empire of Haiti), the republic was re-established by Fabre Geffrard and the constitution of 1846 put back in force (1859; §3.3). The US occupation (1915–1934), under which Haitian presidents and the legislature continued while the United States controlled customs, finances and the gendarmerie, is a phase; its I2 status goes to the 2.14 item on client and protected states in the Americas. The Duvalier presidency for life (1957–1986) is a phase (v1.9). No elected president since the assassination of Jovenel Moïse (2021): Prime Minister Ariel Henry, the Transitional Presidential Council (2024–2026) and, from 7 February 2026, Prime Minister Alix Didier Fils-Aimé as sole executive.',
         note_zh='经中断（1849—1859年：福斯坦·苏鲁克之海地第二帝国）后，法布尔·热弗拉尔重建共和国，恢复1846年宪法（1859年；§3.3）。美国占领期间（1915—1934年）海地总统与议会延续，美国控制海关、财政与宪兵，为阶段；其I2地位列入2.14美洲附庸与保护国条目。杜瓦利埃终身总统时期（1957—1986年）为阶段（v1.9）。若弗内尔·莫伊兹遇刺（2021年）后无民选总统：先后由总理阿里埃尔·亨利、过渡总统委员会（2024—2026年）执政，2026年2月7日起总理阿利克斯·迪迪埃·菲斯-埃梅独掌行政权。')
    for a, b in ((1806, 1849), (1859, '')):
        nm(HREP, 'official', 'Republic of Haiti', '海地共和国', a, b, note_en='French: République d\'Haïti; Haitian Creole: Repiblik Ayiti',
           note_zh='法语：République d\'Haïti；海地克里奥尔语：Repiblik Ayiti')
    span(HE2, note_en='Faustin Soulouque, president since 1847, proclaimed himself Emperor Faustin I (26 August 1849; imperial constitution of 1849, crowned 1852) — a change of state form (R1, v1.19 (a)). His campaigns against the Dominican Republic failed (1849, 1855–1856). Ends 1859: deposed by Fabre Geffrard (15 January 1859), who restored the republic.',
         note_zh='1847年起任总统之福斯坦·苏鲁克自立为皇帝福斯坦一世（1849年8月26日；1849年帝国宪法，1852年加冕）——国体改变（R1，v1.19 (a)）。其进攻多米尼加共和国之战役均告失败（1849年、1855—1856年）。1859年终：为法布尔·热弗拉尔推翻（1859年1月15日），共和国恢复。')

    span(DR1, note_en='Independence from Haiti proclaimed in Santo Domingo on 27 February 1844 (La Trinitaria: Duarte, Sánchez, Mella); Central Government Junta, then Pedro Santana president under the constitution of San Cristóbal (6 November 1844). Rivalry of Santana and Báez; the Cibao revolution of 1857–1858 set up a rival government in Santiago (Valverde). Ends 1861: Santana had the country annexed to Spain (18 March 1861) and became its captain general.',
         note_zh='1844年2月27日于圣多明各宣布脱离海地独立（三位一体会：杜阿尔特、桑切斯、梅利亚）；先由中央政府执政委员会执政，后佩德罗·桑塔纳依圣克里斯托瓦尔宪法（1844年11月6日）任总统。桑塔纳与巴埃斯对立；1857—1858年锡瓦奥革命于圣地亚哥另立政府（巴尔韦德）。1861年终：桑塔纳使国家并入西班牙（1861年3月18日），自任都督。')
    dr2_start = ('Counted from the Restoration government at Santiago (14 September 1863), formed after the Grito de Capotillo (16 August 1863); it declared independence and held the Cibao (S53: a founding regime counts from its first government holding territory). Spain annulled the annexation (3 March 1865) and withdrew (July 1865).'
                 if DR2_START != 1865 else
                 'Counted from the Spanish withdrawal (1865); the Restoration government at Santiago (from 14 September 1863) is not counted (S57 D2 alternative).')
    dr2_start_zh = ('自圣地亚哥复国政府（1863年9月14日）起算，该政府成立于卡波蒂略起义（1863年8月16日）之后，宣布独立并据有锡瓦奥（S53：建国政权自其首个据有领土之政府起算）。西班牙废止兼并（1865年3月3日）并撤军（1865年7月）。'
                    if DR2_START != 1865 else
                    '自西班牙撤军（1865年）起算；圣地亚哥复国政府（1863年9月14日起）不计（S57 D2备选）。')
    span(DR2, note_en=dr2_start + ' A new polity, not a continuation of the First Republic: historiography counts the restored state as the Second Republic (§3.3 c4; restoration_of). Dictatorship of Ulises Heureaux (1887–1899) a phase; US customs receivership from 1905. Ends 1916: the US military government (29 November 1916), which displaced the provisional president Francisco Henríquez y Carvajal.',
         note_zh=dr2_start_zh + '为新政体而非第一共和国之延续：史学将复国后之国家称为第二共和国（§3.3 第4款；restoration_of）。乌利塞斯·厄鲁独裁（1887—1899年）为阶段；1905年起美国接管海关。1916年终：美国军政府（1916年11月29日）取代临时总统弗朗西斯科·恩里克斯-卡瓦哈尔。')
    dr3_start = ('Founded on 12 July 1924, when Horacio Vásquez took office and the US military government ended (the last US troops left in September 1924). Nominal start: 1922 (provisional government of Juan Bautista Vicini Burgos from 21 October 1922 under the Hughes–Peynado plan, while US forces remained and the occupation continued).'
                 if DR3_START == 1924 else
                 'Counted from the provisional government of Juan Bautista Vicini Burgos (21 October 1922) under the Hughes–Peynado plan, which took over the National Palace and the administration while US forces remained (S57 D4 alternative); Horacio Vásquez took office on 12 July 1924, when the military government ended.')
    dr3_start_zh = ('1924年7月12日奥拉西奥·巴斯克斯就职、美国军政府结束时建立（美军于1924年9月撤尽）。名义起始：1922年（依休斯—佩纳多计划，胡安·包蒂斯塔·维奇尼·布尔戈斯临时政府自1922年10月21日执政，其时美军仍驻、占领未终）。'
                    if DR3_START == 1924 else
                    '自胡安·包蒂斯塔·维奇尼·布尔戈斯临时政府（1922年10月21日）起算，该政府依休斯—佩纳多计划接管国家宫与行政，其时美军仍驻（S57 D4备选）；1924年7月12日军政府结束，奥拉西奥·巴斯克斯就职。')
    if DR_MERGE:
        span(DR4, note_en=dr3_start + ' One republic (v1.9) through the Trujillo dictatorship (1930–1961), the Council of State (1962), Bosch\'s presidency and the coup of 1963, the civil war and the inter-American intervention of 1965–1966 — Dominican governments throughout (Caamaño\'s constitutionalists, Imbert\'s Government of National Reconstruction, then the provisional government of Héctor García-Godoy), so no gap — and the constitution of 1966. Some historians count a Fourth Republic from 1966; others, among them the Academia Dominicana de la Historia, see the Third Republic continuing. Luis Abinader president since 2020.',
             note_zh=dr3_start_zh + '历经特鲁希略独裁（1930—1961年）、国务委员会（1962年）、博什总统任期与1963年政变、1965—1966年内战及美洲国家干预——始终有多米尼加政府（卡马尼奥之护宪派、因贝尔特之民族重建政府，后为埃克托尔·加西亚-戈多伊临时政府），故无中断——及1966年宪法，仍为同一共和国（v1.9）。部分史家自1966年起算第四共和国；另一些史家（包括多米尼加历史学院）认为第三共和国延续。2020年起路易斯·阿比纳德尔任总统。')
        nm(DR4, 'historiographic', 'Era of Trujillo', '特鲁希略时代', 1930, 1961)
        nm(DR4, 'historiographic', 'Fourth Republic', '第四共和国', 1966, '', note_en='numbering used by some historians; disputed',
           note_zh='部分史家之编号；有争议')
    else:
        span(DR3, note_en=dr3_start + ' Trujillo dictatorship (1930–1961) a phase. Ends 1966 (S57 D3 alternative): the civil war and inter-American intervention of 1965–1966 and the constitution of 1966, from which historiography counts a Fourth Republic.',
             note_zh=dr3_start_zh + '特鲁希略独裁（1930—1961年）为阶段。1966年终（S57 D3备选）：1965—1966年内战与美洲国家干预及1966年宪法，史学自此计第四共和国。')
        nm(DR3, 'historiographic', 'Era of Trujillo', '特鲁希略时代', 1930, 1961)
        span(DR4, note_en='Fourth Republic from the inauguration of Joaquín Balaguer (1 July 1966) and the constitution of November 1966 (S57 D3 alternative). Luis Abinader president since 2020.',
             note_zh='自华金·巴拉格尔就职（1966年7月1日）及1966年11月宪法起之第四共和国（S57 D3备选）。2020年起路易斯·阿比纳德尔任总统。')
    for pid in (DR1, DR2, DR):
        nm(pid, 'official', 'Dominican Republic', '多米尼加共和国', note_en='Spanish: República Dominicana', note_zh='西班牙语：República Dominicana')

    span(CU1, note_en='Republic inaugurated on 20 May 1902, when the US military government (1898–1902) handed over to President Tomás Estrada Palma; the constitution of 1901 carried the Platt Amendment. Ends 1906 (first span): Estrada Palma resigned after the August revolution and the United States set up a provisional government (29 September 1906).',
         note_zh='1902年5月20日共和国成立，美国军政府（1898—1902年）移交总统托马斯·埃斯特拉达·帕尔马；1901年宪法附有《普拉特修正案》。1906年终（第一段）：八月革命后埃斯特拉达·帕尔马辞职，美国设立临时政府（1906年9月29日）。')
    if not CUBA_GAP:
        span(CU1, note_en='Republic inaugurated on 20 May 1902, when the US military government (1898–1902) handed over to President Tomás Estrada Palma; the constitution of 1901 carried the Platt Amendment (to 1934; I2 at 2.14). The US Provisional Government of 1906–1909 (Taft, Magoon) acted for the republic under the constitution and kept its ministries, so it is read as a phase (S57 D5 alternative). Revolution of 1933, constitution of 1940, Batista\'s coup of 1952 are phases (v1.9). Ends 1959: Batista fled on 1 January 1959.',
             note_zh='1902年5月20日共和国成立，美国军政府（1898—1902年）移交总统托马斯·埃斯特拉达·帕尔马；1901年宪法附有《普拉特修正案》（至1934年；I2列入2.14）。1906—1909年美国临时政府（塔夫脱、马贡）依宪法代共和国行事并保留各部，视为阶段（S57 D5备选）。1933年革命、1940年宪法、1952年巴蒂斯塔政变为阶段（v1.9）。1959年终：巴蒂斯塔于1959年1月1日出逃。')
    nm(CU1, 'official', 'Republic of Cuba', '古巴共和国', note_en='Spanish: República de Cuba', note_zh='西班牙语：República de Cuba')
    span(CU2, note_en='Revolutionary government from 1 January 1959 (presidents Urrutia, then Dorticós; Fidel Castro prime minister from February 1959). The revolution overthrew the state order of the First Republic (v1.9), and the founding regime built the communist party-state step by step — the socialist character proclaimed (April 1961), the Communist Party of Cuba (1965), the socialist constitution (1976) — so the polity starts in 1959 and the later steps are phases (v1.14 (3)). The constitution of 2019, which recreated the offices of president and prime minister, is a phase. Miguel Díaz-Canel First Secretary since 2021 and president since 2018 (as President of the Council of State) and 2019; Manuel Marrero prime minister since 2019.',
         note_zh='1959年1月1日起之革命政府（总统先后为乌鲁蒂亚、多蒂科斯；1959年2月起菲德尔·卡斯特罗任总理）。革命推翻第一共和国之国家秩序（v1.9），建国政权逐步建成共产党国家——宣布革命之社会主义性质（1961年4月）、成立古巴共产党（1965年）、颁行社会主义宪法（1976年）——故政体始于1959年，后续步骤为阶段（v1.14 (3)）。2019年宪法恢复总统与总理职位，为阶段。米格尔·迪亚斯-卡内尔2021年起任第一书记，2018年（国务委员会主席）及2019年起任总统；曼努埃尔·马雷罗2019年起任总理。')
    nm(CU2, 'official', 'Republic of Cuba', '古巴共和国', note_en='Spanish: República de Cuba', note_zh='西班牙语：República de Cuba')

    span(TT1, note_en='Independent on 31 August 1962 as a Commonwealth realm (Prime Minister Eric Williams). Ends 1976: became a republic within the Commonwealth on 1 August 1976 under the constitution of 1976 — a change of state form (R1).',
         note_zh='1962年8月31日以英联邦王国身份独立（总理埃里克·威廉斯）。1976年终：依1976年宪法于1976年8月1日改为英联邦内之共和国——国体改变（R1）。')
    span(TT2, note_en='Republic from 1 August 1976 (first president Ellis Clarke, the last governor-general); the Jamaat al Muslimeen coup attempt (1990) failed. President Christine Kangaloo since 2023; Kamla Persad-Bissessar prime minister since May 2025.',
         note_zh='1976年8月1日起为共和国（首任总统为末任总督埃利斯·克拉克）；1990年穆斯林协会政变未遂。2023年起克里斯蒂娜·坎加卢任总统；2025年5月起卡姆拉·珀塞德-比塞萨尔任总理。')
    nm(TT2, 'official', 'Republic of Trinidad and Tobago', '特立尼达和多巴哥共和国', 1976, '')
    span(JAM, note_en='Independent on 6 August 1962 as a Commonwealth realm, after leaving the West Indies Federation (1961). Governor-General Patrick Allen since 2009; Andrew Holness prime minister since 2016 (re-elected 2025).',
         note_zh='退出西印度联邦（1961年）后，于1962年8月6日以英联邦王国身份独立。2009年起帕特里克·艾伦任总督；2016年起安德鲁·霍尔尼斯任总理（2025年连任）。')
    span(BB1, note_en='Independent on 30 November 1966 as a Commonwealth realm (Prime Minister Errol Barrow). Ends 2021: became a parliamentary republic on 30 November 2021 — a change of state form (R1).',
         note_zh='1966年11月30日以英联邦王国身份独立（总理埃罗尔·巴罗）。2021年终：2021年11月30日改为议会制共和国——国体改变（R1）。')
    span(BB2, note_en='Parliamentary republic from 30 November 2021: President Sandra Mason (2021–2025, the last governor-general), Jeffrey Bostic since 2025; Mia Mottley prime minister since 2018 (re-elected February 2026).',
         note_zh='2021年11月30日起为议会制共和国：总统桑德拉·梅森（2021—2025年，末任总督），2025年起杰弗里·博斯蒂克；米娅·莫特利2018年起任总理（2026年2月连任）。')
    span(BHS, note_en='Independent on 10 July 1973 as a Commonwealth realm (Prime Minister Lynden Pindling). Governor-General Cynthia Pratt since 2023; Philip Davis prime minister since 2021 (re-elected May 2026).',
         note_zh='1973年7月10日以英联邦王国身份独立（总理林登·平德林）。2023年起辛西娅·普拉特任总督；2021年起菲利普·戴维斯任总理（2026年5月连任）。')
    nm(BHS, 'official', 'Commonwealth of The Bahamas', '巴哈马联邦', 1973, '')
    span(GRD, note_en='Independent on 7 February 1974 as a Commonwealth realm (Prime Minister Eric Gairy). The People\'s Revolutionary Government of Maurice Bishop (1979–1983) suspended the constitution but kept the Crown and the governor-general; after Bishop\'s killing and the US-led invasion (October 1983), Governor-General Paul Scoon governed with an advisory council until the elections of 1984 — all phases of one state (v1.9). Governor-General Cécile La Grenade since 2013; Dickon Mitchell prime minister since 2022.',
         note_zh='1974年2月7日以英联邦王国身份独立（总理埃里克·盖里）。莫里斯·毕晓普之人民革命政府（1979—1983年）中止宪法但保留王室与总督；毕晓普遇害及美国主导之入侵（1983年10月）后，总督保罗·斯昆率咨询委员会执政至1984年选举——均为同一国家之阶段（v1.9）。2013年起塞西尔·拉格雷纳德任总督；2022年起迪肯·米切尔任总理。')
    span(DMA, note_en='Independent on 3 November 1978 as a parliamentary republic within the Commonwealth. President Sylvanie Burton since 2023; Roosevelt Skerrit prime minister since 2004.',
         note_zh='1978年11月3日以英联邦内议会制共和国身份独立。2023年起西尔瓦妮·伯顿任总统；2004年起罗斯福·斯凯里特任总理。')
    nm(DMA, 'official', 'Commonwealth of Dominica', '多米尼克国', 1978, '')
    span(LCA, note_en='Independent on 22 February 1979 as a Commonwealth realm (Prime Minister John Compton). Governor-General Errol Charles (acting from 2021, appointed 2024) stepped down on 31 July 2026; Felix Finisterre acting since 1 August 2026. Philip J. Pierre prime minister since 2021 (re-elected 2025).',
         note_zh='1979年2月22日以英联邦王国身份独立（总理约翰·康普顿）。总督埃罗尔·查尔斯（2021年起代理，2024年正式任命）于2026年7月31日卸任；2026年8月1日起费利克斯·菲尼斯特雷代理。2021年起菲利普·皮埃尔任总理（2025年连任）。')
    span(VCT, note_en='Independent on 27 October 1979 as a Commonwealth realm; the referendum of 2009 on a republican constitution failed. Godwin Friday prime minister since November 2025; Governor-General Stanley John since 6 January 2026.',
         note_zh='1979年10月27日以英联邦王国身份独立；2009年共和宪法公投未获通过。2025年11月起戈德温·弗赖迪任总理；2026年1月6日起斯坦利·约翰任总督。')
    span(ATG, note_en='Independent on 1 November 1981 as a Commonwealth realm (Prime Minister Vere Bird). Governor-General Rodney Williams since 2014; Gaston Browne prime minister since 2014 (fourth term from April 2026).',
         note_zh='1981年11月1日以英联邦王国身份独立（总理维尔·伯德）。2014年起罗德尼·威廉斯任总督；2014年起加斯顿·布朗任总理（2026年4月起第四任期）。')
    span(KNA, note_en='Independent on 19 September 1983 as a federal Commonwealth realm; Nevis\'s secession referendum (1998) failed. Governor-General Marcella Liburd since 2023; Terrance Drew prime minister since 2022.',
         note_zh='1983年9月19日以联邦制英联邦王国身份独立；1998年尼维斯脱离公投未获通过。2023年起马塞拉·利伯德任总督；2022年起特伦斯·德鲁任总理。')
    nm(KNA, 'conventional', 'Saint Kitts and Nevis', '圣基茨和尼维斯')

# ---- D7 lineages ---------------------------------------------------------------------------------------------------------------------
if LINEAGES:
    live = alive()
    d.add_lineage('Haiti', '海地', [p for p in (HE1, HST, HKG, HREP, HE2) if p in live], source=W,
                  note_en='Independent Haiti: the First Empire, the northern State and Kingdom, the republic (in the south from 1806, all Haiti from 1820) and the Second Empire',
                  note_zh='独立后之海地：第一帝国、北方之海地国与海地王国、共和国（1806年起据南方，1820年起统一全境）及第二帝国')
    d.add_lineage('Dominican Republic', '多米尼加共和国', [p for p in (DR1, DR2, DR3, DR4) if p in live], source=W,
                  note_en='The numbered Dominican republics: First (1844), Second (1863/1865), Third (1924)' + ('' if DR_MERGE else ' and Fourth (1966)'),
                  note_zh='多米尼加历届编号共和国：第一（1844年）、第二（1863/1865年）、第三（1924年）' + ('' if DR_MERGE else '及第四（1966年）'))
    d.add_lineage('Cuba', '古巴', [CU1, CU2], source=W, note_en='First Republic (1902) and the socialist republic (1959)',
                  note_zh='第一共和国（1902年）与社会主义共和国（1959年）')
    d.add_lineage('Trinidad and Tobago', '特立尼达和多巴哥', [TT1, TT2], source=W, note_en='Commonwealth realm (1962) and republic (1976)',
                  note_zh='英联邦王国（1962年）与共和国（1976年）')
    d.add_lineage('Barbados', '巴巴多斯', [BB1, BB2], source=W, note_en='Commonwealth realm (1966) and republic (2021)',
                  note_zh='英联邦王国（1966年）与共和国（2021年）')

# ---- D8 relations ----------------------------------------------------------------------------------------------------------------
if RELATIONS:
    rel(HE1, FR1, 'split_from', 1804, en='Declaration of Independence at Gonaïves, 1 January 1804', zh='1804年1月1日戈纳伊夫独立宣言')
    rel(HE1, HREP, 'succeeded_by', 1806, en='assassination of Dessalines; republican constitution of 27 December 1806', zh='德萨林遇刺；1806年12月27日共和宪法')
    rel(HST, HE1, 'split_from', 1806, en='Christophe rejected the republican constitution and held the north', zh='克里斯托夫拒绝共和宪法，据有北方')
    rel(HST, HKG, 'succeeded_by', 1811, en='Christophe proclaimed king, 26 March 1811', zh='1811年3月26日克里斯托夫称王')
    rel(HKG, HREP, 'merged_into', 1820, en='annexed by Boyer after Henri I\'s death', zh='亨利一世死后为布瓦耶兼并')
    rel(HREP, HE2, 'succeeded_by', 1849, en='Soulouque proclaimed emperor, 26 August 1849', zh='1849年8月26日苏鲁克称帝')
    rel(DR1, HREP, 'split_from', 1844, en='Dominican independence, 27 February 1844', zh='1844年2月27日多米尼加独立')
    rel(DR1, SPAIN, 'merged_into', 1861, en='annexation to Spain, 18 March 1861', zh='1861年3月18日并入西班牙')
    rel(DR2, SPAIN, 'split_from', DR2_START, en='Restoration War (1863–1865)', zh='复国战争（1863—1865年）')
    rel(DR2, DR3 if not DR_MERGE else DR4, 'succeeded_by', '', en='after the US occupation (1916–1924)', zh='美国占领（1916—1924年）之后')
    if not DR_MERGE:
        rel(DR3, DR4, 'succeeded_by', 1966, en='civil war and intervention of 1965–1966; constitution of 1966', zh='1965—1966年内战与干预；1966年宪法')
    rel(CU1, SPAIN2, 'split_from', '', en='after the Spanish–American War and the US military government (1898–1902)', zh='美西战争及美国军政府（1898—1902年）之后')
    rel(CU1, CU2, 'succeeded_by', 1959, en='Cuban Revolution', zh='古巴革命')
    rel(TT1, TT2, 'succeeded_by', 1976, en='republic, 1 August 1976', zh='1976年8月1日改行共和')
    rel(BB1, BB2, 'succeeded_by', 2021, en='republic, 30 November 2021', zh='2021年11月30日改行共和')

d.save()
