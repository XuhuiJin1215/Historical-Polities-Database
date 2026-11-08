"""S58 — Stage 2.12, regional pass G09 East Europe and the Americas, batch B5: South America (32 sheet rows).

Chimor, the Kingdom of Cusco and the Inca Empire; the independence states (United Provinces of New Granada, the Venezuelan
republics of 1811–1819, Paraguay, the United Provinces of the Río de la Plata, Chile, Gran Colombia, the Peruvian Republic, Brazil,
Bolivia, Uruguay); the post-1830 republics of Venezuela, Ecuador, Colombia (New Granada, Granadine Confederation, United States of
Colombia, Republic of Colombia), Argentina (Confederation, State of Buenos Aires, Republic), Peru, Bolivia and the Peru-Bolivian
Confederation; the Brazilian republic; Guyana (realm, republic) and Suriname.
Spans checked against English Wikipedia (November 2026) and incumbents against news reports.
Rules: I1, I2, I3, I4 (v1.16 traditional starts), §3.2, §3.3 (c4 numbered republics), §3.3a (gaps, dependency gaps), v1.7, v1.9,
v1.19, A.2, A.3, and the S51 (a declaration of independence by a body that already governs starts the polity), S52 (confederation →
federal state is R1, Switzerland 1848; a federal state renamed on enlargement is one polity), S53 (founding regimes), S56 (numbered
republics split only where the numbering marks a collapse and re-foundation; Mexico one polity) and S57 (restoration governments)
conventions.
Decisions are switches below (see notes/sessions/2026-11-07-S58-G09-B5.md). Values are the recommendations, approved by Xuhui and applied on 2026-11-07.

Run from the repo root:  python changes/S58_G09_B5.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S58) -----------------------------------------------------------------------------------------
NOTES = True            # D1: source and bilingual note on every B5 span; names; founders
CHIMOR_TIER = 'B'       # D2: 'B' = tradition-attested (Anónimo de 1604 plus Chan Chan archaeology), c. 900 – c. 1470, rulers disputed;
                        #     'A' = keep tier A (dates still marked circa)
INCA_MERGE = True       # D3: True = Kingdom of Cusco + Inca Empire one polity c. 1200–1533 (same house, growth and reorganisation
                        #     under Pachacuti without a new state form: §3.2, v1.19, as Wessex → England); False = keep two polities
NEO_INCA = True         # D4: True = add the Neo-Inca State of Vilcabamba 1537–1572 (R3 re-foundation, restoration_of the Inca Empire);
                        #     False = Stage 7 candidate only
VEN_1811 = 'three'      # D5: 'three' = First (1811–1812), Second (1813–1814) and Third (1817–1819) Republics as separate polities (§3.3 c4,
                        #     S56: the numbering marks royalist reconquest and re-foundation); 'gaps' = one polity with a gap 1814–1817
                        #     (the 1812–1813 interruption is under two calendar years and cannot be shown)
PRY_START = 1813        # D6a: 1813 = the Congress proclaimed the Republic (12 October 1813), the first act of independence (S51);
                        #      1811 = keep (revolution of 14–15 May 1811, de facto self-government)
UPRP_START = 1816       # D6b: 1816 = keep (Declaration of Independence, 9 July 1816; S51); 1810 = May Revolution (Primera Junta)
ARG = 'federal1853'     # D7: 'federal1853' = Argentine Confederation 1831–1853 (league of provinces under the Federal Pact); Argentine
                        #     Republic from the federal constitution of 1853 (R1, as Switzerland 1848), the 1860 reform and the reunion with
                        #     Buenos Aires (1861–1862) being renaming and enlargement (S52 NGC rule);
                        #     'status' = keep the split at 1861; 'one' = Confederation and Republic one polity from 1831 (constitution art. 35)
COL_MERGE = True        # D8: True = New Granada (1831), Granadine Confederation (1858), United States of Colombia (1863) and Republic of
                        #     Colombia (1886) one polity (v1.9, as Mexico S56); False = keep four
VEN_MERGE = 'all'       # D9: 'all' = State of Venezuela (1830), United States (1864), Republic (1953) and Bolivarian Republic (1999) one
                        #     polity (v1.9; the "Fifth Republic" of 1999 marks no collapse); 'keep1999' = merge 1830–1999, Bolivarian
                        #     Republic separate; 'none' = keep four
BOL = 'depgap'          # D10: 'depgap' = Bolivia one polity 1825– with a dependency gap 1836–1839 (member state of the Peru-Bolivian
                        #      Confederation, own president and congress; §3.3a v1.7/v1.9); 'phase' = one span, the confederation a
                        #      phase; 'separate' = keep two polities
PERU_START = 1838       # D11: 1838 = Gamarra's provisional government (24 August 1838), the restoration government holding territory
                        #      (S57, DR 1863); 1839 = keep
RULERS = True           # D12: collective executives (A.3), missing rulers (UPNG 1816, Colombia 1886–1892), incumbents
LINEAGES = True         # D13
RELATIONS = True        # D14

d = Data('.', session='S58')
W = 'enwiki'

CHI, CUS, INCA = 'P00373', 'P00555', 'P00715'
UPNG, VEN1, PRY, UPRP, CHL, GCOL, PER1, BRA1, BOL1, URY = (
    'P00937', 'P00938', 'P00940', 'P00955', 'P00959', 'P00960', 'P00962', 'P00964', 'P00969', 'P00971')
VEN_SV, ECU, NGR, ARGC, PBC, BOL2, PER2, BSAS, GRC, ARGR, USC, USV, COL, BRA2, VEN_R, GUY1, GUY2, SUR, VEN_B = (
    'P00973', 'P00975', 'P00976', 'P00977', 'P00981', 'P00989', 'P00992', 'P01007', 'P01017', 'P01022', 'P01024', 'P01025',
    'P01045', 'P01046', 'P01146', 'P01208', 'P01229', 'P01260', 'P01342')
SPAIN, PORTUGAL = 'P00855', 'P00528'

VEN = VEN_B if VEN_MERGE == 'all' else (VEN_R if VEN_MERGE == 'keep1999' else VEN_SV)   # holds 1830–
COLX = COL if COL_MERGE else NGR                                                        # holds 1831–
BOL_ = BOL2 if BOL != 'separate' else BOL1                                              # holds 1825–
ARG_R = ARGR if ARG != 'one' else ARGR                                                  # the Argentine Republic (kept ID)
CUSX = INCA if INCA_MERGE else CUS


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


def nm(pid, t, en, zh, a='', b='', **kw):
    if pid in alive():
        d.add_name(pid, t, en, zh, start=a, end=b, source=W, **kw)


def rel(a, b, t, start='', end='', en='', zh='', **kw):
    if a in alive() and b in alive():
        d.add_relation(a, b, t, start=start, end=end, source=W, note_en=en, note_zh=zh, **kw)


def phase_of(pid, year):
    for p in d.phases(pid):
        if int(p['start']) <= year <= d._end(p['end']):
            return p
    raise SystemExit(f'{pid}: no phase covers {year}')


# ---- D2 Chimor -----------------------------------------------------------------------------------------------------------
span(CHI, start_precision='circa', end_precision='circa', certainty='disputed')
if CHIMOR_TIER == 'B':
    d.set_polity(CHI, evidence_tier='B', source=W)
for r in d.rulers(CHI):
    d.set_ruler(r['ruler_id'], start_precision='circa', end_precision='circa', certainty='disputed', source=W,
                reason='reign dates are modern estimates; the dynasty is known from the Anónimo de 1604 (I4 v1.16)',
                note_en='Named in the Anónimo de 1604 (Historia anónima de Trujillo); reign dates are modern estimates. The chronicle '
                        'places about seven unnamed rulers between Ñancenpinco and Minchançaman.' if r['name_en'] == 'Ñancempinco' else
                        'Named in the Anónimo de 1604 (Historia anónima de Trujillo); reign dates are modern estimates.',
                note_zh='见于《1604年无名氏编年史》（特鲁希略无名史）；在位年代为现代推算。该编年史称尼安森平科与明昌卡曼之间尚有约七位无名君主。'
                        if r['name_en'] == 'Ñancempinco' else '见于《1604年无名氏编年史》（特鲁希略无名史）；在位年代为现代推算。')

# ---- D3 Kingdom of Cusco + Inca Empire --------------------------------------------------------------------------------------
for r in d.rulers(CUS):
    d.set_ruler(r['ruler_id'], start_precision='circa', end_precision='circa', certainty='disputed', source=W,
                reason='schematic 30-year reigns of the legacy data; the order follows the chronicles (I4 v1.16)')
if INCA_MERGE:
    d.merge(INCA, CUS, source=W,
            reason_en='§3.2 and v1.19: the Kingdom of Cusco and Tawantinsuyu are the same state under the same Inca house; Pachacuti '
                      '(c. 1438) seized the throne within the dynasty, defeated the Chanka and reorganised and enlarged the state without '
                      'a new state form (as Wessex → England, Bernicia → Northumbria)',
            reason_zh='§3.2与v1.19：库斯科王国与塔万廷苏尤为同一印加王室治下的同一国家；帕查库蒂（约1438年）于王朝内部夺位，击败昌卡人，改组并扩张国家，未建立新国家形式（同威塞克斯→英格兰、伯尼西亚→诺森布里亚）')
    d.join_spans(INCA, source=W, reason='one polity from c. 1200 (S58 D3)')
    span(INCA, start_precision='circa', certainty='disputed')
    d.set_polity(INCA, founder_en='Manco Cápac', founder_zh='曼科·卡帕克', source=W)
# Inca end 1533: the Sapa Incas installed by Pizarro are puppets (I2)
d.delete_ruler(rid(INCA, 'Túpac Huallpa'), source=W,
               reason='crowned by Pizarro in August 1533 after Atahualpa\'s execution; a Spanish-installed puppet (I2), noted in the end note')
manco = rid(INCA, 'Manco Inca Yupanqui')
for name in ('Pachacuti', 'Topa Inca Yupanqui', 'Huayna Capac'):
    d.set_ruler(rid(INCA, name), start_precision='circa', end_precision='circa', source=W,
                reason='pre-contact reign dates follow the reconstruction of Rowe (1945) from Cabello Balboa and are approximate')

# ---- D4 Neo-Inca State --------------------------------------------------------------------------------------------------------
NEO = None
if NEO_INCA:
    d.add_term('places', id='place.vilcabamba', en='Vilcabamba', zh='比尔卡班巴', modern_en='Espíritu Pampa', modern_zh='埃斯皮里图潘帕',
               country='PER', lat='-12.913', lon='-73.208', source=W)
    NEO = d.add_polity(fields={'name_en': 'Neo-Inca State', 'name_zh': '新印加国', 'region_id': 'reg.south_america',
                               'present_day_codes': 'PER', 'founder_en': 'Manco Inca Yupanqui', 'founder_zh': '曼科·印加·尤潘基',
                               'evidence_tier': 'A'},
                       spans=[{'start': 1537, 'end': 1572}],
                       phases=[{'name_en': 'Manco Inca\'s Resistance', 'name_zh': '曼科·印加的抵抗', 'start': 1537, 'end': 1544},
                               {'name_en': 'Vilcabamba Kingdom', 'name_zh': '比尔卡班巴王国', 'start': 1545, 'end': 1572}],
                       ratings={'area': 'D', 'pop': 'D', 'econ': 'D', 'mil': 'D', 'cult': 'C', 'tech': 'D', 'gov': 'D', 'soc': 'D',
                                'note_en': 'Provisional (S58); re-rate in Stage 3', 'note_zh': '暂定（S58）；第三阶段重评'},
                       attributes=[{'attribute': 'ethnic_group', 'value_id': 'eth.inca', 'role': 'ruling'},
                                   {'attribute': 'language', 'value_id': 'lang.quechuan', 'role': 'official'},
                                   {'attribute': 'religion', 'value_id': 'rel.inca_religion', 'role': 'official'},
                                   {'attribute': 'capital', 'value_id': 'place.vilcabamba', 'role': 'seat'}],
                       source=W, reason_en='Manco Inca\'s state in Vilcabamba after his revolt (1536–1537), until Túpac Amaru\'s capture '
                                           '(1572); R3 re-foundation of the Inca state in exile, restoration_of the Inca Empire')
    d.move_rulers([manco], NEO, source=W, reason='Sapa Inca of the Neo-Inca State 1537–1544 (S58 D4)')
    d.set_ruler(manco, start=1537, end=1544, source=W, reason='crowned by Pizarro in 1533 (puppet, I2); revolted in 1536 and ruled '
                'from Vitcos and Vilcabamba from 1537 until murdered in 1544',
                note_en='Son of Huayna Capac; crowned by Pizarro in December 1533 as a puppet; revolted in 1536 (siege of Cusco) and '
                        'withdrew to Vitcos and Vilcabamba in 1537; killed by Almagrist refugees in 1544',
                note_zh='瓦伊纳·卡帕克之子；1533年12月由皮萨罗扶立为傀儡；1536年起事（围攻库斯科），1537年退守比特科斯与比尔卡班巴；1544年为阿尔马格罗派亡命者所杀')
    for en, zh, a, b, why in (('Sayri Túpac', '赛里·图帕克', 1544, 1558, 'left Vilcabamba for Spanish Cusco in 1558'),
                              ('Titu Cusi Yupanqui', '蒂图·库西·尤潘基', 1558, 1571, 'Treaty of Acobamba (1566) without loss of de facto independence'),
                              ('Túpac Amaru', '图帕克·阿马鲁', 1571, 1572, 'captured by Viceroy Toledo\'s expedition and executed in Cusco, 24 September 1572')):
        ruler(NEO, en, zh, a, b, 'title.sapa_inca', 'monarch', why)
else:
    d.delete_ruler(manco, source=W, reason='crowned by Pizarro in December 1533 as a puppet (I2); his Neo-Inca State of 1537–1572 is a '
                   'Stage 7 candidate (S58 D4 alternative)')

# ---- D12a United Provinces of New Granada: rulers ---------------------------------------------------------------------------------
if RULERS:
    d.delete_ruler(rid(UPNG, 'Antonio Nariño', 1811), source=W,
                   reason='Nariño was President of the rival State of Cundinamarca, not an executive of the United Provinces')
    for name, a in (('José María del Castillo y Rada', 1814), ('Joaquín Camacho', 1814), ('José Miguel Pey', 1815),
                    ('Manuel Rodríguez Torices', 1815)):
        d.delete_ruler(rid(UPNG, name, a), source=W, reason='member of the collective triumvirate; only its presiding members are '
                       'kept (A.3, as the FRCA triumvirs in S56)')
    for name, a, b in (('José Fernández Madrid', 1814, 1815), ('Custodio García Róvira', 1815, 1815), ('Antonio Villavicencio', 1815, 1815)):
        r = rid(UPNG, name, a if name != 'Custodio García Róvira' else 1814)
        d.set_ruler(r, title_id='title.president_of_the_triumvirate', start=a, end=b, source=W,
                    reason='presiding member of the triumvirate (A.3: chairs of collective bodies)')
    ruler(UPNG, 'Liborio Mejía', '利沃里奥·梅希亚', 1816, 1816, 'title.president', 'head_of_state',
          'vice president acting as president, 22–30 June 1816', is_acting='true')
    ruler(UPNG, 'Custodio García Rovira', '库斯托迪奥·加西亚·罗维拉', 1816, 1816, 'title.president', 'head_of_state',
          'president 30 June – 10 July 1816')
    d.rename_ruler(rid(UPNG, 'Custodio García Róvira', 1815), name_en='Custodio García Rovira', source=W, reason='spelling')
    d.set_polity(UPNG, founder_en='Camilo Torres Tenorio', founder_zh='卡米洛·托雷斯·特诺里奥', source=W)

# ---- D5 Venezuela 1811–1819 ------------------------------------------------------------------------------------------------
VEN2 = VEN3 = None
if VEN_1811 == 'three':
    VEN2 = d.split(VEN1, 1813, new={'name_en': 'Republic of Venezuela', 'name_zh': '委内瑞拉共和国', 'qualifier_en': 'Second Republic',
                                     'qualifier_zh': '第二共和国', 'founder_en': 'Simón Bolívar', 'founder_zh': '西蒙·玻利瓦尔'},
                   old={'qualifier_en': 'First Republic', 'qualifier_zh': '第一共和国'},
                   reason_en='§3.3 c4 and S56: the First Republic fell to the royalist reconquest (capitulation of San Mateo, 25 July 1812); '
                             'Bolívar\'s Admirable Campaign re-founded the republic as a dictatorship in August 1813, numbered by '
                             'historiography as the Second Republic',
                   reason_zh='§3.3 c4与S56：第一共和国亡于保王党再征服（1812年7月25日圣马特奥投降）；1813年8月玻利瓦尔“可敬的战役”以独裁形式重建共和国，史学称第二共和国',
                   source=W, link=None)
    span(VEN1, end=1812)
    b16 = rid(VEN2, 'Simón Bolívar', 1816)
    VEN3 = d.split(VEN2, 1817, rulers_to_new=[b16], new={'name_en': 'Republic of Venezuela', 'name_zh': '委内瑞拉共和国', 'qualifier_en': 'Third Republic',
                                     'qualifier_zh': '第三共和国', 'founder_en': 'Simón Bolívar', 'founder_zh': '西蒙·玻利瓦尔'},
                   reason_en='§3.3 c4 and S56: the Second Republic fell to Boves (Caracas abandoned July 1814, Maturín 11 December 1814); '
                             'the republican government re-established at Angostura after the Guayana campaign (July 1817) is the Third Republic',
                   reason_zh='§3.3 c4与S56：第二共和国亡于博韦斯（1814年7月弃守加拉加斯，12月11日马图林失陷）；圭亚那战役后于安戈斯图拉重建的共和政府（1817年7月）为第三共和国',
                   source=W, link=None)
    span(VEN2, end=1814, drop_phases=True)
    d.set_phase(d.phases(VEN1)[0]['phase_id'], name_en='First Republic', name_zh='第一共和国', source=W)
    d.set_phase(d.phases(VEN2)[0]['phase_id'], name_en='Admirable Campaign and War to the Death', name_zh='可敬的战役与殊死战', source=W)
    for p in d.phases(VEN3):
        d.set_phase(p['phase_id'], name_en='Angostura Government', name_zh='安戈斯图拉政府', source=W)
elif VEN_1811 == 'gaps':
    d.add_gap(VEN1, last_year=1814, resume_year=1817, source=W,
              reason_en='royalist reconquest after the fall of the Second Republic; republican government restored at Angostura in 1817',
              note_en='After a gap (1814–1817: royalist reconquest after the fall of the Second Republic), Bolívar\'s government re-established the republic at Angostura after the Guayana campaign (July 1817); the Congress of Angostura (15 February 1819) adopted a new constitution and on 17 December 1819 united Venezuela with New Granada as the Republic of Colombia.',
              note_zh='经中断（1814—1817年：第二共和国覆亡后保王党再征服）后，玻利瓦尔政府于圭亚那战役后在安戈斯图拉重建共和国（1817年7月）；安戈斯图拉国会（1819年2月15日）通过新宪法，并于1819年12月17日将委内瑞拉与新格拉纳达合组为哥伦比亚共和国。')
if RULERS:
    V = {'three': (VEN1, VEN2, VEN3), 'gaps': (VEN1, VEN1, VEN1)}[VEN_1811]
    for name in ('Juan Escalona', 'Baltasar Padrón'):
        d.delete_ruler(rid(V[0], name), source=W, reason='member of the collective triumvirate of 1811–1812 (A.3); Mendoza, its first '
                       'presiding member, is kept as the conventional first president')
    d.set_ruler(rid(V[0], 'Cristóbal Mendoza'), title_id='title.president_of_the_triumvirate', source=W,
                reason='presiding member of the Executive Power; conventionally counted as the first President of Venezuela (A.3)')
    d.set_ruler(rid(V[2], 'Simón Bolívar', 1816), start=1817, end=1819, source=W,
                reason='Supreme Chief of the republic from the Angostura government (1817) until elected president by the Congress of '
                       'Angostura (15 February 1819)')

# ---- D6 independence starts -----------------------------------------------------------------------------------------------------
if PRY_START != 1811:
    span(PRY, start=PRY_START)
    if RULERS:
        for name in ('Bernardo de Velasco', 'Juan Valeriano de Zeballos'):
            d.delete_ruler(rid(PRY, name, 1811), source=W, reason='triumvirate of May–June 1811, before the proclamation of the Republic (S58 D6a)')
        d.delete_ruler(rid(PRY, 'José Gaspar Rodríguez de Francia', 1811), source=W, reason='triumvirate of 1811 (S58 D6a)')
        d.delete_ruler(rid(PRY, 'Fulgencio Yegros', 1811), source=W,
                       reason='President of the Superior Governing Junta 1811–1813, before the proclamation of the Republic (S58 D6a)')
elif RULERS:
    for name in ('Bernardo de Velasco', 'Juan Valeriano de Zeballos', 'José Gaspar Rodríguez de Francia'):
        d.delete_ruler(rid(PRY, name, 1811), source=W, reason='member of the collective triumvirate of May–June 1811 (A.3)')
if UPRP_START != 1816:
    span(UPRP, start=UPRP_START)
    if RULERS:
        d.set_ruler(rid(UPRP, 'Ignacio Álvarez Thomas', 1816), start=1815, source=W, reason='interim Supreme Director from April 1815')
        ruler(UPRP, 'Gervasio Antonio de Posadas', '赫尔瓦西奥·安东尼奥·德波萨达斯', 1814, 1815, 'title.supreme_director', 'head_of_state',
              'first Supreme Director, 31 January 1814 – 9 January 1815 (S58 D6b alternative; the juntas and triumvirates of 1810–1814 are collective, A.3)')
        ruler(UPRP, 'Carlos María de Alvear', '卡洛斯·玛丽亚·德阿尔韦亚尔', 1815, 1815, 'title.supreme_director', 'head_of_state',
              'Supreme Director, 10 January – 15 April 1815 (S58 D6b alternative)')
if RULERS:
    ph = d.phases(UPRP)
    if len(ph) == 2:
        d.set_phase(ph[0]['phase_id'], end=1819, name_en='Directorate', name_zh='督政时期', source=W,
                    reason='the national government dissolved after Cepeda (February 1820)')
        d.set_phase(ph[1]['phase_id'], start=1820, name_en='Provincial Autonomy', name_zh='诸省自治时期', source=W,
                    reason='no national government except the presidency of 1826–1827; foreign relations delegated to Buenos Aires')

# ---- D7 Argentina ---------------------------------------------------------------------------------------------------------------
urq_dir = rid(ARGC, 'Justo José de Urquiza', 1852)
later = [rid(ARGC, 'Justo José de Urquiza', 1854), rid(ARGC, 'Santiago Derqui', 1860), rid(ARGC, 'Juan Esteban Pedernera', 1861)]
if ARG == 'federal1853':
    ph = d.phases(ARGC)
    d.set_phase(ph[1]['phase_id'], end=1851, source=W, reason='Rosas fell at Caseros (3 February 1852)')
    d.set_phase(ph[2]['phase_id'], start=1852, name_en='Caseros and the Constituent Congress', name_zh='卡塞罗斯之战与制宪会议',
                source=W, reason='San Nicolás Agreement (31 May 1852) and the constitution of 1 May 1853')
    span(ARGC, end=1853, drop_phases=True)
    span(ARGR, start=1853)
    d.move_rulers(later, ARGR, source=W, reason='presidents under the constitution of 1853 (S58 D7)')
    d.set_ruler(urq_dir, end=1853, source=W, reason='Provisional Director of the Confederation until the constitution (25 May 1853)')
    ruler(ARGR, 'Justo José de Urquiza', '胡斯托·何塞·德乌尔基萨', 1853, 1854, 'title.provisional_director_of_the_confederation',
          'head_of_state', 'Provisional Director under the constitution of 1853 until he took office as president (5 March 1854)')
    ph = d.phases(ARGR)
    d.set_phase(ph[0]['phase_id'], name_en='Constitution and National Organisation', name_zh='宪法与国家组织', source=W)
    d.set_polity(ARGR, founder_en='Justo José de Urquiza', founder_zh='胡斯托·何塞·德乌尔基萨', source=W)
elif ARG == 'one':
    d.merge(ARGR, ARGC, source=W,
            reason_en='constitution art. 35 and v1.9/v1.7: the Argentine Confederation and the Argentine Republic are one state under '
                      'successive names; the constitution of 1853 is still in force (S58 D7 alternative)',
            reason_zh='宪法第35条及v1.9/v1.7：阿根廷邦联与阿根廷共和国为先后异名之同一国家；1853年宪法沿用至今（S58 D7备选）')
    d.join_spans(ARGR, source=W, reason='one polity from 1831 (S58 D7 alternative)')
    d.set_polity(ARGR, founder_en='Juan Manuel de Rosas', founder_zh='胡安·曼努埃尔·德罗萨斯', source=W)

# ---- D8 Colombia ------------------------------------------------------------------------------------------------------------------
if COL_MERGE:
    for p in (NGR, GRC, USC):
        d.merge(COL, p, source=W,
                reason_en='v1.9: New Granada, the Granadine Confederation, the United States of Colombia and the Republic of Colombia are one '
                          'republic under the constitutions of 1832, 1843, 1853, 1858, 1863 and 1886; the civil wars of 1860–1862 and 1885 '
                          'and the changes between centralism and federalism did not end the state (as Mexico, S56)',
                reason_zh='v1.9：新格拉纳达共和国、格拉纳达邦联、哥伦比亚合众国与哥伦比亚共和国为1832、1843、1853、1858、1863、1886年历部宪法下之同一共和国；1860—1862年与1885年内战及中央集权与联邦制之更替未终结国家（同墨西哥，S56）')
    d.join_spans(COL, source=W, reason='one republic from 1831 (S58 D8)')
    d.set_polity(COL, founder_en='Francisco de Paula Santander', founder_zh='弗朗西斯科·德保拉·桑坦德', source=W)
if RULERS:
    tgt = COL
    for en, zh, a, b, ac, why in (
            ('José María Campo Serrano', '何塞·玛丽亚·坎波·塞拉诺', 1886, 1887, 'true', 'designate exercising the presidency, 1 April 1886 – 6 January 1887'),
            ('Eliseo Payán', '埃利塞奥·帕扬', 1887, 1887, 'true', 'vice president exercising the presidency, 6 January – 4 June 1887'),
            ('Rafael Núñez', '拉斐尔·努涅斯', 1887, 1888, 'false', 'president, 4 June 1887 – 7 August 1888 (term 1886–1892)'),
            ('Carlos Holguín Mallarino', '卡洛斯·奥尔金·马利亚里诺', 1888, 1892, 'true', 'designate exercising the presidency for Núñez, 7 August 1888 – 7 August 1892')):
        ruler(tgt, en, zh, a, b, 'title.president', 'head_of_state', why + ' (missing from the data)', is_acting=ac)
    d.set_ruler(rid(COL, 'Gustavo Petro', 2022), end=2026, source=W, reason='term ended 7 August 2026')
    ruler(COL, 'Abelardo de la Espriella', '阿韦拉多·德拉埃斯普列利亚', 2026, '', 'title.president', 'head_of_state',
          'inaugurated in Cali on 7 August 2026 (AP)')

# ---- D9 Venezuela 1830– -------------------------------------------------------------------------------------------------------
if VEN_MERGE != 'none':
    keep = VEN_B if VEN_MERGE == 'all' else VEN_R
    for p in ((VEN_SV, USV, VEN_R) if VEN_MERGE == 'all' else (VEN_SV, USV)):
        d.merge(keep, p, source=W,
                reason_en='v1.9: the Venezuelan republic of 1830 continued through the Federal War (1859–1863), 26 constitutions and the '
                          'renamings of 1864, 1953 and 1999; the "Fourth" and "Fifth" Republics are political labels that mark no collapse '
                          'and re-foundation (S56)',
                reason_zh='v1.9：1830年之委内瑞拉共和国历经联邦战争（1859—1863年）、26部宪法及1864、1953、1999年之更名而延续；“第四”“第五”共和国为政治标签，不标志崩溃与重建（S56）')
    d.join_spans(keep, source=W, reason='one republic from 1830 (S58 D9)')
    d.set_polity(keep, founder_en='José Antonio Páez', founder_zh='何塞·安东尼奥·派斯', source=W)
    if RULERS:
        pj = [r for r in d.rulers(keep) if r['name_en'] == 'Marcos Pérez Jiménez']
        if len(pj) == 2:
            d.delete_ruler(pj[0]['ruler_id'], source=W, reason='one tenure: provisional president from 2 December 1952, then '
                           'constitutional president until 23 January 1958 (merge, S58 D9)')
            d.set_ruler(pj[1]['ruler_id'], start=1952, source=W, reason='provisional president from 2 December 1952')
if RULERS:
    d.set_ruler(rid(VEN_B, 'Delcy Rodríguez', 2026), is_acting='true', source=W,
                reason='acting president by order of the Supreme Tribunal (3 January 2026), sworn in 5 January 2026, after US forces captured Maduro',
                note_en='Vice President; acting president since 3/5 January 2026 after US forces captured Nicolás Maduro; no presidential election called as of November 2026',
                note_zh='副总统；美军于2026年1月3日俘获马杜罗后，1月3日/5日起任代总统；至2026年11月尚未举行总统选举')

# ---- D10 Bolivia -------------------------------------------------------------------------------------------------------------------
if BOL != 'separate':
    d.merge(BOL2, BOL1, source=W,
            reason_en='§3.3a (dependency gaps, v1.7/v1.9): Bolivia kept its own president and congress as a member state of the Peru-Bolivian '
                      'Confederation (1836–1839) and resumed full independence under the same title; one polity from 1825',
            reason_zh='§3.3a（依附中断，v1.7/v1.9）：玻利维亚作为秘鲁-玻利维亚邦联成员国（1836—1839年）保有本国总统与国会，其后以同一国号恢复完全独立；1825年起为一个政体')
    if BOL == 'phase':
        span(BOL2, 1, end=1839)
        d.join_spans(BOL2, source=W, reason='the confederation years are a phase (S58 D10 alternative)')
        if RULERS:
            d.set_ruler(rid(BOL2, 'Andrés de Santa Cruz', 1829), end=1839, source=W, reason='President of Bolivia until 1839')
    d.set_polity(BOL2, founder_en='Simón Bolívar', founder_zh='西蒙·玻利瓦尔', source=W)

# ---- D11 Peru --------------------------------------------------------------------------------------------------------------------------
if PERU_START != 1839:
    span(PER2, start=PERU_START)
    if RULERS:
        ruler(PER2, 'Agustín Gamarra', '阿古斯丁·加马拉', 1838, 1839, 'title.provisional_president', 'head_of_state',
              'provisional president proclaimed in Lima on 24 August 1838 (S58 D11)')
        d.set_ruler(rid(PER2, 'Agustín Gamarra', 1839), source=W, reason='constitutional president 1839–1841 (killed at Ingavi)')
if RULERS:
    d.set_ruler(rid(PER2, 'José María Balcázar', 2026), end=2026, is_acting='true', source=W,
                reason='interim president elected by Congress (18 February 2026) until 28 July 2026')
    d.set_ruler(rid(PER2, 'José Jerí', 2025), is_acting='true', source=W,
                reason='President of Congress who succeeded Boluarte (10 October 2025); removed by Congress February 2026')
    ruler(PER2, 'Keiko Fujimori', '藤森庆子', 2026, '', 'title.president', 'head_of_state', 'inaugurated 28 July 2026 (AP)')

# ---- D12b other rulers -----------------------------------------------------------------------------------------------------------
if RULERS:
    d.set_ruler(rid(PBC, 'Andrés de Santa Cruz', 1836), source=W, reason='Supreme Protector 28 October 1836 – 20 February 1839')

# ---- D1 notes, names, founders ---------------------------------------------------------------------------------------------------
if NOTES:
    # Chimor
    span(CHI, note_en='The Chimú state of the north coast of Peru, capital Chan Chan in the Moche valley. Counted from c. 900, when Chan Chan was founded (archaeology); the dynasty of Taycanamo is known from the Anónimo de 1604, and its reign dates are modern estimates (I4 v1.16: kept on archaeology plus a narrative tradition, tier ' + CHIMOR_TIER + '). At its height it ruled the coast from Tumbes to the Chillón valley. Ends c. 1470: Topa Inca, commanding for Pachacuti, defeated and captured Minchançaman, and Chimor was absorbed into the Inca state.',
         note_zh='秘鲁北部沿海之奇穆国家，都莫切河谷之昌昌。自约900年昌昌建城起算（考古）；塔伊卡纳莫王朝见于《1604年无名氏编年史》，在位年代为现代推算（I4 v1.16：依考古与叙事传统保留，证据等级' + CHIMOR_TIER + '）。极盛时统治自通贝斯至奇永河谷之沿海。约1470年终：图帕克·印加奉帕查库蒂之命击败并俘获明昌卡曼，奇穆并入印加国家。')
    # Inca
    if INCA_MERGE:
        span(INCA, note_en='The Inca state of Cusco and its empire, Tawantinsuyu. Counted from c. 1200 (disputed): the chronicles (Betanzos, Cieza, Sarmiento) narrate the reigns from Manco Cápac, and the Killke-period archaeology of the Cusco valley shows a regional polity by the 13th century (I4 v1.16, clause 1); the eight early reigns carry schematic dates. Pachacuti (c. 1438) seized the throne within the dynasty, defeated the Chanka and reorganised the state as Tawantinsuyu — a phase, not a new polity (§3.2, v1.19; S58 D3). Ends 1533: Atahualpa, captured at Cajamarca (November 1532), was executed on 26 July 1533 and Pizarro entered Cusco in November 1533. Nominally continued under Sapa Incas installed by Pizarro (Túpac Huallpa 1533, Manco Inca 1533–1536); Manco\'s revolt led to the Neo-Inca State (1537–1572).',
             note_zh='库斯科之印加国家及其帝国塔万廷苏尤。自约1200年起算（有争议）：编年史（贝坦索斯、谢萨、萨尔米恩托）自曼科·卡帕克起叙述各代君主事迹，库斯科河谷基尔克期考古显示13世纪已有区域性政体（I4 v1.16第1款）；早期八代在位年代为示意性推算。帕查库蒂（约1438年）于王朝内部夺位，击败昌卡人，将国家改组为塔万廷苏尤——属阶段而非新政体（§3.2，v1.19；S58 D3）。1533年终：阿塔瓦尔帕于卡哈马卡被俘（1532年11月），1533年7月26日被处决，皮萨罗于1533年11月进入库斯科。名义上由皮萨罗扶立之萨帕·印加延续（图帕克·瓦尔帕1533年，曼科·印加1533—1536年）；曼科起事后建立新印加国（1537—1572年）。')
    else:
        span(CUS, note_en='The Inca kingdom of Cusco, counted from c. 1200 (disputed): the chronicles narrate the reigns from Manco Cápac and Killke-period archaeology shows a regional polity (I4 v1.16, clause 1); the reign dates are schematic. Ends c. 1438: Pachacuti\'s accession and the Chanka war; the Inca Empire is kept as a separate polity (S58 D3 alternative).',
             note_zh='库斯科之印加王国，自约1200年起算（有争议）：编年史自曼科·卡帕克起叙述各代，基尔克期考古显示区域性政体（I4 v1.16第1款）；在位年代为示意性推算。约1438年终：帕查库蒂即位与昌卡战争；印加帝国另立为政体（S58 D3备选）。')
        span(INCA, note_en='Tawantinsuyu from Pachacuti\'s accession (c. 1438) (S58 D3 alternative). Ends 1533: Atahualpa executed (26 July 1533), Cusco taken (November 1533). Nominally continued under Sapa Incas installed by Pizarro (Túpac Huallpa 1533, Manco Inca 1533–1536).',
             note_zh='自帕查库蒂即位（约1438年）起之塔万廷苏尤（S58 D3备选）。1533年终：阿塔瓦尔帕被处决（1533年7月26日），库斯科失陷（1533年11月）。名义上由皮萨罗扶立之萨帕·印加延续（图帕克·瓦尔帕1533年，曼科·印加1533—1536年）。')
    if NEO:
        span(NEO, note_en='Manco Inca, crowned by Pizarro in 1533, revolted in 1536 (siege of Cusco) and in 1537 withdrew to Vitcos and Vilcabamba, where he and his sons kept an independent Inca state with its own army and diplomacy; the Treaty of Acobamba (1566) did not end its de facto independence. A re-foundation in exile, separate from the Inca Empire (R3; §3.3 c4: historiography treats it as a distinct state; S58 D4). Ends 1572: Viceroy Toledo\'s expedition took Vilcabamba and Túpac Amaru was executed in Cusco (24 September 1572).',
             note_zh='曼科·印加1533年由皮萨罗扶立，1536年起事（围攻库斯科），1537年退守比特科斯与比尔卡班巴，与其子维持一个拥有军队与外交之独立印加国家；1566年《阿科班巴条约》未终结其事实独立。为流亡中之重建，与印加帝国分立（R3；§3.3 c4：史学视为独立国家；S58 D4）。1572年终：托莱多总督远征攻占比尔卡班巴，图帕克·阿马鲁于库斯科被处决（1572年9月24日）。')
        nm(NEO, 'historiographic', 'Vilcabamba State', '比尔卡班巴国')
    nm(INCA, 'official', 'Tawantinsuyu', '塔万廷苏尤', 1438 if INCA_MERGE else '', 1533)
    if INCA_MERGE:
        nm(INCA, 'historiographic', 'Kingdom of Cusco', '库斯科王国', 1200, 1438)

    # New Granada and Venezuela 1811–1819
    span(UPNG, note_en='Confederation of the provinces of New Granada under the Act of Federation (27 November 1811); Cartagena, a founding member, had declared absolute independence on 11 November 1811, and the federal executive was entrusted to Camilo Torres from October 1812. The rival centralist State of Cundinamarca under Nariño is not part of this polity (Stage 7 candidate). Ends 1816: Morillo\'s royalist reconquest (Cartagena fell December 1815, Bogotá May 1816; the last president, Fernando Serrano, gave up in September 1816).',
         note_zh='依《联邦法案》（1811年11月27日）组成之新格拉纳达诸省邦联；创始成员卡塔赫纳已于1811年11月11日宣布完全独立，1812年10月起联邦行政权交卡米洛·托雷斯。纳里尼奥领导之对立集权派昆迪纳马卡国不属本政体（第七阶段候选）。1816年终：莫里略之保王党再征服（1815年12月卡塔赫纳陷落，1816年5月波哥大失守；末任总统费尔南多·塞拉诺于1816年9月放弃）。')
    if VEN_1811 == 'three':
        span(VEN1, note_en='Declaration of Independence by the Congress of Venezuela (5 July 1811), which had governed since the Supreme Junta of Caracas (19 April 1810) in the name of Ferdinand VII (S51: the declaration starts the polity); federal constitution of 21 December 1811. Ends 1812: after the earthquake of March 1812 and Monteverde\'s royalist offensive, Miranda capitulated at San Mateo (25 July 1812). The Second (1813) and Third (1817) Republics are separate polities (§3.3 c4, S58 D5).',
             note_zh='委内瑞拉国会宣布独立（1811年7月5日）；此前自加拉加斯最高执政委员会（1810年4月19日）起以斐迪南七世名义施政（S51：以独立宣言起算）；1811年12月21日联邦宪法。1812年终：1812年3月地震及蒙特韦德保王党攻势后，米兰达于圣马特奥投降（1812年7月25日）。第二（1813年）、第三（1817年）共和国另立为政体（§3.3 c4，S58 D5）。')
        span(VEN2, note_en='Re-founded by Bolívar after the Admirable Campaign: he entered Caracas on 6–7 August 1813 and ruled as dictator ("Liberator") without restoring the constitution of 1811, while Mariño held the east. Ends 1814: Boves\'s royalist llaneros won at La Puerta (15 June 1814), Caracas was abandoned in July and the last republican forces fell at Urica and Maturín (December 1814).',
             note_zh='玻利瓦尔经“可敬的战役”重建：1813年8月6—7日进入加拉加斯，以独裁者（“解放者”）身份统治，未恢复1811年宪法，马里尼奥据东部。1814年终：博韦斯之保王党平原骑兵于拉普埃尔塔获胜（1814年6月15日），7月弃守加拉加斯，残余共和军于乌里卡与马图林覆灭（1814年12月）。')
        span(VEN3, note_en='Republican government re-established at Angostura after the Guayana campaign (Angostura taken 17 July 1817), with Bolívar as Supreme Chief, a Council of State and, from 15 February 1819, the Congress of Angostura, which adopted a new constitution. Ends 1819: the Congress united Venezuela and New Granada as the Republic of Colombia by the Fundamental Law of 17 December 1819.',
             note_zh='圭亚那战役后于安戈斯图拉重建共和政府（1817年7月17日攻占安戈斯图拉），玻利瓦尔任最高首领，设国务会议；1819年2月15日起安戈斯图拉国会通过新宪法。1819年终：国会依1819年12月17日《根本法》将委内瑞拉与新格拉纳达合组为哥伦比亚共和国。')
    else:
        span(VEN1, note_en='Declaration of Independence (5 July 1811); First Republic to the capitulation of San Mateo (25 July 1812) and, after a royalist interlude of about a year, the Second Republic under Bolívar (August 1813 – December 1814), shown inside the first span (S58 D5 alternative).',
             note_zh='宣布独立（1811年7月5日）；第一共和国至圣马特奥投降（1812年7月25日），经约一年保王党统治后为玻利瓦尔之第二共和国（1813年8月—1814年12月），并入第一时段显示（S58 D5备选）。')
    nm(VEN1, 'official', 'American Confederation of Venezuela', '委内瑞拉美洲邦联', 1811, 1812)
    nm(VEN1, 'historiographic', 'First Republic of Venezuela', '委内瑞拉第一共和国', 1811, 1812)

    # Paraguay
    span(PRY, note_en=('Republic proclaimed by the Second National Congress on 12 October 1813, with the Reglamento de Gobierno and the consuls Francia and Yegros: the first formal act of independence (S51, S58 D6a). Self-government began with the revolution of 14–15 May 1811 (junta with the Spanish governor Velasco until June 1811, then the Superior Governing Junta under Yegros, still without a declaration); formal Act of Independence 25 November 1842. ' if PRY_START == 1813 else
                       'Revolution of 14–15 May 1811 against the Spanish governor Velasco; Superior Governing Junta (June 1811); republic proclaimed 12 October 1813; formal Act of Independence 25 November 1842. ') +
         'The War of the Triple Alliance (1864–1870) and the Allied occupation of Asunción (1869–1876) did not interrupt the polity: López\'s government held territory until March 1870, and the Paraguayan provisional government of 1869 and the constitution of 1870 followed (v1.9). Stroessner\'s rule (1954–1989) is a phase. President Santiago Peña since 2023.',
         note_zh=('1813年10月12日第二届国民大会宣布成立共和国，颁布《政府条例》，以弗朗西亚与耶格罗斯为执政：首个正式独立行动（S51，S58 D6a）。自治始于1811年5月14—15日革命（至1811年6月与西班牙总督贝拉斯科共组执政委员会，其后为耶格罗斯主持之最高执政委员会，仍未宣布独立）；1842年11月25日正式《独立法案》。' if PRY_START == 1813 else
                  '1811年5月14—15日推翻西班牙总督贝拉斯科之革命；最高执政委员会（1811年6月）；1813年10月12日宣布共和国；1842年11月25日正式《独立法案》。') +
         '三国同盟战争（1864—1870年）及盟军占领亚松森（1869—1876年）未中断本政体：洛佩斯政府控制领土至1870年3月，其后为1869年巴拉圭临时政府及1870年宪法（v1.9）。斯特罗斯纳统治（1954—1989年）为阶段。2023年起总统圣地亚哥·培尼亚。')

    # Río de la Plata and Argentina
    span(UPRP, note_en=('Declaration of Independence by the Congress of Tucumán (9 July 1816). Buenos Aires had governed itself since the May Revolution (25 May 1810) through juntas, triumvirates and, from 1814, Supreme Directors, in the name of Ferdinand VII until 1816 (S51: the declaration starts the polity; S58 D6b). ' if UPRP_START == 1816 else
                         'From the May Revolution (25 May 1810), when the Primera Junta took power in Buenos Aires (S58 D6b alternative); Declaration of Independence 9 July 1816. ') +
         'The national government dissolved after the battle of Cepeda (February 1820); the provinces then governed themselves, delegating foreign relations to the Governor of Buenos Aires (Ley Fundamental 1825), with a national presidency only in 1826–1827 (Rivadavia). Kept as one polity to 1831, when the Federal Pact founded the Argentine Confederation (open question in S58: a strict v1.9 reading would end it in 1820).',
         note_zh=('图库曼国会宣布独立（1816年7月9日）。布宜诺斯艾利斯自五月革命（1810年5月25日）起经执政委员会、三人执政及1814年起之最高督政官自治，至1816年仍以斐迪南七世名义（S51：以独立宣言起算；S58 D6b）。' if UPRP_START == 1816 else
                  '自五月革命（1810年5月25日）第一执政委员会于布宜诺斯艾利斯掌权起算（S58 D6b备选）；1816年7月9日宣布独立。') +
         '塞佩达之战（1820年2月）后全国政府解体；诸省自治，外交委托布宜诺斯艾利斯省长（1825年《根本法》），仅1826—1827年有全国总统（里瓦达维亚）。作为一个政体保留至1831年《联邦条约》建立阿根廷邦联（S58待议：严格依v1.9应于1820年终）。')
    if ARG != 'one':
        span(ARGC, note_en='League of the Argentine provinces under the Federal Pact (4 January 1831), without a national government or constitution; the Governor of Buenos Aires (Rosas, 1829–1832 and 1835–1852) conducted foreign relations and war for the Confederation. ' +
             ('Ends 1853: after Rosas fell at Caseros (3 February 1852), the San Nicolás Agreement made Urquiza Provisional Director and convened the Constituent Congress, whose federal constitution (1 May 1853, promulgated 25 May) founded the Argentine Republic (R1, as Switzerland 1848; S58 D7). Buenos Aires seceded in September 1852.' if ARG == 'federal1853' else
              'Rosas fell at Caseros (1852); the constitution of 1853 made the Confederation a federal state under Urquiza (1854–1860) and Derqui. Ends 1861: after the battle of Pavón the national government dissolved (December 1861) and Mitre reorganised the country (S58 D7 alternative: status quo).'),
             note_zh='依《联邦条约》（1831年1月4日）组成之阿根廷诸省联盟，无全国政府与宪法；布宜诺斯艾利斯省长（罗萨斯，1829—1832年、1835—1852年）代表邦联主持外交与战争。' +
             ('1853年终：罗萨斯于卡塞罗斯战败（1852年2月3日）后，《圣尼古拉斯协定》以乌尔基萨为临时督政官并召集制宪会议，其联邦宪法（1853年5月1日通过，5月25日颁布）建立阿根廷共和国（R1，同瑞士1848年；S58 D7）。布宜诺斯艾利斯于1852年9月分离。' if ARG == 'federal1853' else
              '罗萨斯于卡塞罗斯战败（1852年）；1853年宪法使邦联成为联邦国家，由乌尔基萨（1854—1860年）及德尔基主政。1861年终：帕翁之战后全国政府解散（1861年12月），米特雷重组国家（S58 D7备选：维持现状）。'))
    span(ARG_R, note_en=('Federal republic founded by the constitution of 1853 (promulgated 25 May 1853), still in force (R1: a confederation of provinces became a federal state, as Switzerland 1848; S58 D7). Urquiza was Provisional Director and from 5 March 1854 president, with the capital at Paraná while Buenos Aires stayed apart. The constitutional reform of 1860 admitted Buenos Aires and adopted the name Argentine Republic; after Pavón (1861) Mitre became president (12 October 1862) — renaming and enlargement of the same federal state (v1.7; S52, as the North German Confederation). ' if ARG == 'federal1853' else
                          ('From the Federal Pact of 1831 (S58 D7 alternative): the Confederation, the federal constitution of 1853 and the reunion with Buenos Aires (1860–1862) are one state under the names of constitution art. 35. ' if ARG == 'one' else
                           'From the reunion after Pavón (1861; S58 D7 alternative: status quo); Mitre president from 12 October 1862. ')) +
         'The coups of 1930–1976 and the military juntas are phases (v1.9). President Javier Milei since 2023.',
         note_zh=('1853年宪法（1853年5月25日颁布，沿用至今）建立之联邦共和国（R1：诸省邦联转为联邦国家，同瑞士1848年；S58 D7）。乌尔基萨任临时督政官，1854年3月5日起任总统，首都巴拉那，布宜诺斯艾利斯仍分立。1860年修宪接纳布宜诺斯艾利斯并采用阿根廷共和国国号；帕翁之战（1861年）后米特雷任总统（1862年10月12日）——同一联邦国家之更名与扩大（v1.7；S52，同北德意志邦联）。' if ARG == 'federal1853' else
                  ('自1831年《联邦条约》起算（S58 D7备选）：邦联、1853年联邦宪法及与布宜诺斯艾利斯之重新统一（1860—1862年）为宪法第35条所列诸名称下之同一国家。' if ARG == 'one' else
                   '自帕翁之战后重新统一（1861年；S58 D7备选：维持现状）起算；1862年10月12日起米特雷任总统。')) +
         '1930—1976年历次政变与军政府为阶段（v1.9）。2023年起总统哈维尔·米莱。')
    span(BSAS, note_en='Buenos Aires seceded from the Confederation after the revolution of 11 September 1852 and governed itself as a state with its own constitution (1854), army and customs. Ends 1861: the reform of 1860 had admitted it to the federal constitution, and after the battle of Pavón (17 September 1861) its governor Mitre took charge of the nation, reunited in 1862.',
         note_zh='1852年9月11日革命后布宜诺斯艾利斯脱离邦联，以拥有本国宪法（1854年）、军队与海关之国家自治。1861年终：1860年修宪已使其加入联邦宪法，帕翁之战（1861年9月17日）后其省长米特雷主持全国，1862年重新统一。')
    if ARG == 'status':
        nm(ARGC, 'official', 'Argentine Confederation', '阿根廷邦联', 1831, 1861)
    else:
        nm(ARG_R, 'official', 'Argentine Confederation', '阿根廷邦联', 1853 if ARG == 'federal1853' else 1831, 1860)
    nm(ARG_R, 'official', 'Argentine Republic', '阿根廷共和国', 1861 if ARG == 'status' else 1860, '', note_en='Constitution art. 35: United Provinces of the Río de la Plata, Argentine Republic and Argentine Confederation are all official names; "Argentine Nation" is used in laws',
       note_zh='宪法第35条：拉普拉塔联合省、阿根廷共和国、阿根廷邦联均为正式名称；法律中使用“阿根廷国”')

    # Chile, Peru, Bolivia, Ecuador, Uruguay, Brazil
    span(CHL, note_en='Independence proclaimed by O\'Higgins\'s government (act dated 1 January 1818, proclaimed 12 February 1818), which had governed since the victory of Chacabuco (12 February 1817) with O\'Higgins as Supreme Director (S51: the declaration starts the polity). The Patria Vieja (1810–1814), whose juntas governed in the name of Ferdinand VII and ended with the royalist reconquest at Rancagua, is not a polity (nominal start). The civil war of 1891, the regimes of 1924–1932 and the military dictatorship of 1973–1990 are phases (v1.9). President José Antonio Kast since 11 March 2026.',
         note_zh='奥希金斯政府宣布独立（独立法案署1818年1月1日，1818年2月12日公布）；该政府自查卡布科大捷（1817年2月12日）起以奥希金斯为最高督政官施政（S51：以独立宣言起算）。旧祖国时期（1810—1814年）之执政委员会以斐迪南七世名义施政，终于兰卡瓜保王党再征服，不计为政体（名义起始）。1891年内战、1924—1932年诸政权及1973—1990年军事独裁为阶段（v1.9）。2026年3月11日起总统何塞·安东尼奥·卡斯特。')
    span(GCOL, note_en='The Republic of Colombia, founded by the Fundamental Law of the Congress of Angostura (17 December 1819) uniting Venezuela and New Granada after Boyacá (7 August 1819); joined by Quito and Guayaquil (1822) and Panama (1821); constitution of Cúcuta (1821). Ends 1831: Venezuela (1830) and Ecuador (May 1830) seceded, Urdaneta\'s dictatorship collapsed (April–May 1831) and the remaining central departments formed the Republic of New Granada.',
         note_zh='哥伦比亚共和国，博亚卡之战（1819年8月7日）后由安戈斯图拉国会《根本法》（1819年12月17日）合并委内瑞拉与新格拉纳达而成；基多与瓜亚基尔（1822年）、巴拿马（1821年）加入；库库塔宪法（1821年）。1831年终：委内瑞拉（1830年）与厄瓜多尔（1830年5月）分离，乌达内塔独裁瓦解（1831年4—5月），其余中部各省组成新格拉纳达共和国。')
    nm(GCOL, 'historiographic', 'Gran Colombia', '大哥伦比亚')
    span(PER1, note_en='Independence proclaimed by San Martín in Lima (28 July 1821), Protector of Peru; the royalists held the highlands until Ayacucho (9 December 1824) and Callao until January 1826. Ends 1836: Santa Cruz\'s Bolivian army intervened in the civil war (1835–1836), Salaverry was defeated and executed (February 1836), and Peru was divided into the North and South Peruvian Republics, members of the Peru-Bolivian Confederation (28 October 1836). Peru restored in 1838 is a separate polity (S12: the constitution of 1834 was not reinstated).',
         note_zh='圣马丁于利马宣布独立（1821年7月28日），任秘鲁护国公；保王党据高原至阿亚库乔之战（1824年12月9日），据卡亚俄至1826年1月。1836年终：圣克鲁斯之玻利维亚军介入内战（1835—1836年），萨拉韦里战败被处决（1836年2月），秘鲁分为南、北秘鲁两共和国，加入秘鲁-玻利维亚邦联（1836年10月28日）。1838年恢复之秘鲁另立为政体（S12：未恢复1834年宪法）。')
    span(PBC, note_en='Confederation of the North Peruvian, South Peruvian and Bolivian republics under Andrés de Santa Cruz as Supreme Protector, proclaimed 28 October 1836 (Pact of Tacna, 1 May 1837, never ratified by the member congresses). Ends 1839: defeated by Chile and Peruvian exiles at Yungay (20 January 1839); Santa Cruz resigned and the confederation was dissolved (February 1839).',
         note_zh='南秘鲁、北秘鲁与玻利维亚三共和国组成之邦联，安德烈斯·德圣克鲁斯任最高护国公，1836年10月28日宣布成立（1837年5月1日《塔克纳条约》未获成员国国会批准）。1839年终：于永盖之战（1839年1月20日）败于智利与秘鲁流亡者联军；圣克鲁斯辞职，邦联解散（1839年2月）。')
    span(PER2, note_en=('Restoration government: Gamarra was proclaimed provisional president in Lima on 24 August 1838 with the Chilean "Restoration Army" and held territory in the north until the victory of Yungay (20 January 1839) — a founding regime holding territory (S57, as the Dominican Restoration of 1863; S58 D11). ' if PERU_START == 1838 else
                         'Gamarra\'s government after Yungay (20 January 1839); constitution of Huancayo (10 November 1839). ') +
         'Separate from the Peruvian Republic of 1821–1836 (S12, §3.3 c3: the Huancayo constitution of 1839 replaced that of 1834). The Chilean occupation of Lima in the War of the Pacific (1881–1883) is not a gap: Peruvian governments (García Calderón, Montero, Cáceres, Iglesias) held the interior (§3.3a). President Keiko Fujimori since 28 July 2026.',
         note_zh=('复国政府：1838年8月24日加马拉在智利“复国军”支持下于利马被推举为临时总统，并控制北部领土至永盖之战（1839年1月20日）——持有领土之建国政权（S57，同1863年多米尼加复国；S58 D11）。' if PERU_START == 1838 else
                  '永盖之战（1839年1月20日）后之加马拉政府；万卡约宪法（1839年11月10日）。') +
         '与1821—1836年秘鲁共和国分立（S12，§3.3第3条：1839年万卡约宪法取代1834年宪法）。太平洋战争中智利占领利马（1881—1883年）不构成中断：秘鲁政府（加西亚·卡尔德龙、蒙特罗、卡塞雷斯、伊格莱西亚斯）据守内地（§3.3a）。2026年7月28日起总统藤森庆子。')
    if BOL == 'depgap':
        span(BOL2, 1, note_en='Independence declared by the assembly of Upper Peru at Chuquisaca (6 August 1825) as the Republic of Bolívar, renamed Bolivia (October 1825); Bolívar and Sucre its first presidents, constitution of 1826. Santa Cruz (president from 1829) created the Peru-Bolivian Confederation in 1836: Bolivia became a member state whose foreign relations and war passed to the Supreme Protector, while it kept its own president, congress and administration (dependency gap, §3.3a).',
             note_zh='上秘鲁议会于丘基萨卡宣布独立（1825年8月6日），称玻利瓦尔共和国，同年10月改称玻利维亚；玻利瓦尔与苏克雷为首任总统，1826年宪法。圣克鲁斯（1829年起任总统）于1836年建立秘鲁-玻利维亚邦联：玻利维亚成为成员国，外交与战争归最高护国公，但保有本国总统、国会与行政（依附中断，§3.3a）。')
        span(BOL2, 2, note_en='After a dependency gap (1836–1839: member state of the Peru-Bolivian Confederation, with its own president and congress but foreign relations and war under the Supreme Protector), Bolivia resumed full independence under the same title when the confederation dissolved after Yungay; Velasco\'s government and the constitution of 1839 followed (§3.3a dependency gap: the Bolivian institutions never ceased; S58 D10). The revolution of 1952, the military regimes of 1964–1982 and the constitution of 2009 (Plurinational State) are phases (v1.9). President Rodrigo Paz since 8 November 2025.',
             note_zh='经依附中断（1836—1839年：秘鲁-玻利维亚邦联成员国，保有本国总统与国会，外交与战争归最高护国公）后，邦联于永盖之战后解体，玻利维亚以同一国号恢复完全独立；其后为贝拉斯科政府及1839年宪法（§3.3a依附中断：玻利维亚机构从未中止；S58 D10）。1952年革命、1964—1982年军政权及2009年宪法（多民族国）为阶段（v1.9）。2025年11月8日起总统罗德里戈·帕斯。')
    elif BOL == 'phase':
        span(BOL2, 1, note_en='Independence at Chuquisaca (6 August 1825); one span through the Peru-Bolivian Confederation (1836–1839), in which Bolivia kept its own president and congress (S58 D10 alternative). The revolution of 1952 and the constitution of 2009 (Plurinational State) are phases (v1.9). President Rodrigo Paz since 8 November 2025.',
             note_zh='于丘基萨卡独立（1825年8月6日）；秘鲁-玻利维亚邦联时期（1836—1839年）玻利维亚保有本国总统与国会，不中断（S58 D10备选）。1952年革命及2009年宪法（多民族国）为阶段（v1.9）。2025年11月8日起总统罗德里戈·帕斯。')
    nm(BOL_, 'official', 'Republic of Bolívar', '玻利瓦尔共和国', 1825, 1825)
    if BOL == 'phase':
        nm(BOL2, 'official', 'Republic of Bolivia', '玻利维亚共和国', 1825, 2009)
    else:
        nm(BOL_, 'official', 'Republic of Bolivia', '玻利维亚共和国', 1825, 1836)
        nm(BOL2, 'official', 'Republic of Bolivia', '玻利维亚共和国', 1839, 2009)
    nm(BOL2, 'official', 'Plurinational State of Bolivia', '多民族玻利维亚国', 2009, '')
    span(ECU, note_en='Seceded from Gran Colombia (Quito assembly, 13 May 1830) as the State of Ecuador under Juan José Flores; Republic of Ecuador from the constitution of 1835. The crisis of 1859 (four rival governments), the Liberal Revolution of 1895 and the military governments are phases (v1.9). President Daniel Noboa since 2023 (re-elected 2025).',
         note_zh='1830年5月13日基多议会脱离大哥伦比亚，称厄瓜多尔国，胡安·何塞·弗洛雷斯主政；1835年宪法起称厄瓜多尔共和国。1859年危机（四个对立政府）、1895年自由主义革命及历届军政府为阶段（v1.9）。2023年起总统丹尼尔·诺沃亚（2025年连任）。')
    nm(ECU, 'official', 'State of Ecuador', '厄瓜多尔国', 1830, 1835)
    nm(ECU, 'official', 'Republic of Ecuador', '厄瓜多尔共和国', 1835, '')
    span(URY, note_en='Independent under the preliminary peace convention between Brazil and the United Provinces (27 August 1828) ending the Cisplatine War; provisional government under Rondeau from December 1828, constitution of 18 July 1830 (Oriental State of Uruguay). The Guerra Grande (1839–1851), with rival governments in Montevideo and the Cerrito, and the civic-military dictatorship (1973–1985) are phases (v1.9). President Yamandú Orsi since 1 March 2025.',
         note_zh='1828年8月27日巴西与拉普拉塔联合省签订初步和约结束西斯普拉丁战争，乌拉圭独立；1828年12月起由隆多主持临时政府，1830年7月18日宪法（乌拉圭东岸国）。大战争（1839—1851年，蒙得维的亚与塞里托两政府对立）及公民-军事独裁（1973—1985年）为阶段（v1.9）。2025年3月1日起总统亚曼杜·奥尔西。')
    nm(URY, 'official', 'Oriental State of Uruguay', '乌拉圭东岸国', 1828, 1919)
    nm(URY, 'official', 'Oriental Republic of Uruguay', '乌拉圭东岸共和国', 1919, '')
    span(BRA1, note_en='Independence proclaimed by the Prince Regent Pedro (7 September 1822), acclaimed emperor on 12 October 1822; constitution of 1824. The Regency (1831–1840) is a phase. Ends 1889: a military coup proclaimed the republic on 15 November 1889 and Pedro II went into exile (R1).',
         note_zh='摄政王佩德罗宣布独立（1822年9月7日），1822年10月12日被拥立为皇帝；1824年宪法。摄政时期（1831—1840年）为阶段。1889年终：1889年11月15日军事政变宣布共和，佩德罗二世流亡（R1）。')
    span(BRA2, note_en='Republic proclaimed on 15 November 1889 by Deodoro da Fonseca; federal constitution of 1891. The Revolution of 1930, Vargas\'s Estado Novo (1937–1945) and the military regime (1964–1985) are phases: the numbered "republics" of Brazilian historiography mark regimes of the same federal state, not collapses and re-foundations (v1.9, S56). Official name Republic of the United States of Brazil until 1967. President Luiz Inácio Lula da Silva since 2023.',
         note_zh='1889年11月15日德奥多罗·达丰塞卡宣布共和；1891年联邦宪法。1930年革命、瓦加斯“新国家”（1937—1945年）及军政权（1964—1985年）为阶段：巴西史学之编号“共和国”为同一联邦国家之不同政权，非崩溃与重建（v1.9，S56）。1967年前正式国号为巴西合众国共和国。2023年起总统路易斯·伊纳西奥·卢拉·达席尔瓦。')
    nm(BRA2, 'official', 'Republic of the United States of Brazil', '巴西合众国共和国', 1889, 1967)
    nm(BRA2, 'official', 'Federative Republic of Brazil', '巴西联邦共和国', 1967, '')
    nm(BRA2, 'historiographic', 'First Brazilian Republic', '巴西第一共和国', 1889, 1930)
    nm(BRA2, 'historiographic', 'Estado Novo', '新国家', 1937, 1945)

    # Colombia and Venezuela after 1830
    if COL_MERGE:
        span(COL, note_en='The republic formed by the central departments of Gran Colombia after its dissolution (1831): the Republic of New Granada (constitution of 1832), the Granadine Confederation (1858), the United States of New Granada and United States of Colombia under Mosquera (1861–1863, constitution of Rionegro), and the Republic of Colombia (constitution of 1886, replaced in 1991). Under v1.9 one polity through the civil wars of 1860–1862, 1876–1877, 1885 and 1899–1902 and the shifts between federalism and centralism, as Mexico (S56; S58 D8). Panama seceded in 1903 (territorial loss). President Abelardo de la Espriella since 7 August 2026.',
             note_zh='大哥伦比亚解体后（1831年）由中部各省组成之共和国：新格拉纳达共和国（1832年宪法）、格拉纳达邦联（1858年）、莫斯克拉治下之新格拉纳达合众国与哥伦比亚合众国（1861—1863年，里奥内格罗宪法）及哥伦比亚共和国（1886年宪法，1991年为新宪法取代）。依v1.9，历经1860—1862、1876—1877、1885、1899—1902年内战及联邦制与集权制之更替为一个政体，同墨西哥（S56；S58 D8）。1903年巴拿马分离（领土丧失）。2026年8月7日起总统阿韦拉多·德拉埃斯普列利亚。')
        for t, en, zh, a, b in (('official', 'Republic of New Granada', '新格拉纳达共和国', 1831, 1858),
                                ('official', 'Granadine Confederation', '格拉纳达邦联', 1858, 1861),
                                ('official', 'United States of New Granada', '新格拉纳达合众国', 1861, 1863),
                                ('official', 'United States of Colombia', '哥伦比亚合众国', 1863, 1886),
                                ('official', 'Republic of Colombia', '哥伦比亚共和国', 1886, '')):
            nm(COL, t, en, zh, a, b)
    if VEN_MERGE == 'all':
        span(VEN, note_en='Venezuela seceded from Gran Colombia (Páez\'s assembly at Valencia, constitution of 22 September 1830) and has continued as one republic (v1.9; S58 D9): the Federal War (1859–1863) and the federal constitution of 1864 (United States of Venezuela), the caudillo and Gómez dictatorships, the constitution of 1953 (Republic of Venezuela), the Punto Fijo democracy and the constitution of 1999 (Bolivarian Republic) are phases. The "Fourth" (1830–1999) and "Fifth" (1999–) Republics are political labels, not collapses and re-foundations (S56). Maduro was captured by US forces on 3 January 2026; Vice President Delcy Rodríguez has been acting president since (US influence over the government is noted for the 2.14 I2 review).',
             note_zh='委内瑞拉脱离大哥伦比亚（派斯召集之巴伦西亚议会，1830年9月22日宪法），此后为同一共和国（v1.9；S58 D9）：联邦战争（1859—1863年）与1864年联邦宪法（委内瑞拉合众国）、考迪罗与戈麦斯独裁、1953年宪法（委内瑞拉共和国）、蓬托菲霍民主及1999年宪法（玻利瓦尔共和国）均为阶段。“第四”（1830—1999年）与“第五”（1999年—）共和国为政治标签，非崩溃与重建（S56）。2026年1月3日马杜罗为美军俘获；此后副总统德尔西·罗德里格斯任代总统（美国对政府之影响记入2.14 I2复核）。')
        for t, en, zh, a, b in (('official', 'State of Venezuela', '委内瑞拉国', 1830, 1857),
                                ('official', 'Republic of Venezuela', '委内瑞拉共和国', 1857, 1864),
                                ('official', 'United States of Venezuela', '委内瑞拉合众国', 1864, 1953),
                                ('official', 'Republic of Venezuela', '委内瑞拉共和国', 1953, 1999),
                                ('official', 'Bolivarian Republic of Venezuela', '委内瑞拉玻利瓦尔共和国', 1999, ''),
                                ('historiographic', 'Fourth Republic', '第四共和国', 1830, 1999),
                                ('historiographic', 'Fifth Republic', '第五共和国', 1999, '')):
            nm(VEN, t, en, zh, a, b)

    # Guyana, Suriname
    span(GUY1, note_en='Independent on 26 May 1966 as a Commonwealth realm under Forbes Burnham. Ends 1970: the Co-operative Republic was proclaimed on 23 February 1970 (realm → republic, R1).',
         note_zh='1966年5月26日以英联邦王国身份独立，福布斯·伯纳姆主政。1970年终：1970年2月23日宣布合作共和国（王国→共和国，R1）。')
    span(GUY2, note_en='Co-operative Republic proclaimed on 23 February 1970; executive presidency under the constitution of 1980. Burnham\'s one-party dominance and the return of competitive elections (1992) are phases (v1.9). President Irfaan Ali since 2020 (re-elected 2025).',
         note_zh='1970年2月23日宣布合作共和国；1980年宪法设立行政总统。伯纳姆一党独大及1992年恢复竞争性选举为阶段（v1.9）。2020年起总统伊尔凡·阿里（2025年连任）。')
    span(SUR, note_en='Independent from the Kingdom of the Netherlands on 25 November 1975. The military coup of 1980 (Bouterse), the National Military Council and the constitution of 1987 are phases (v1.9). President Jennifer Geerlings-Simons since 16 July 2025.',
         note_zh='1975年11月25日脱离荷兰王国独立。1980年军事政变（鲍特瑟）、国家军事委员会及1987年宪法为阶段（v1.9）。2025年7月16日起总统珍妮弗·赫尔林斯-西蒙斯。')

# ---- D13 lineages -----------------------------------------------------------------------------------------------------------------------
if LINEAGES:
    live = alive()
    if NEO:
        d.add_lineage('Inca', '印加', [p for p in (CUS, INCA, NEO) if p in live], source=W,
                      note_en='The Inca state of Cusco and Tawantinsuyu, and the Neo-Inca State of Vilcabamba', note_zh='库斯科与塔万廷苏尤之印加国家，及比尔卡班巴新印加国')
    elif not INCA_MERGE:
        d.add_lineage('Inca', '印加', [CUS, INCA], source=W, note_en='Kingdom of Cusco and Inca Empire', note_zh='库斯科王国与印加帝国')
    vm = [p for p in (VEN1, VEN2, VEN3, VEN_SV, USV, VEN_R, VEN_B) if p and p in live]
    d.add_lineage('Venezuela', '委内瑞拉', vm, source=W,
                  note_en='The First, Second and Third Republics (1811–1819) and the republic of 1830', note_zh='第一、第二、第三共和国（1811—1819年）及1830年起之共和国')
    d.add_lineage('Colombia', '哥伦比亚', [p for p in (UPNG, GCOL, NGR, GRC, USC, COL) if p in live], source=W,
                  note_en='United Provinces of New Granada (1811), the Republic of Colombia of 1819 (Gran Colombia) and the republic of 1831',
                  note_zh='新格拉纳达联合省（1811年）、1819年之哥伦比亚共和国（大哥伦比亚）及1831年起之共和国')
    d.add_lineage('Argentina', '阿根廷', [p for p in (UPRP, ARGC, BSAS, ARGR) if p in live], source=W,
                  note_en='United Provinces of the Río de la Plata, the Argentine Confederation, the State of Buenos Aires and the Argentine Republic',
                  note_zh='拉普拉塔联合省、阿根廷邦联、布宜诺斯艾利斯国及阿根廷共和国')
    d.add_lineage('Peru', '秘鲁', [PER1, PER2], source=W, note_en='Peruvian Republic (1821) and Republic of Peru (1838/1839)',
                  note_zh='秘鲁共和国（1821年）与秘鲁共和国（1838/1839年）')
    if BOL == 'separate':
        d.add_lineage('Bolivia', '玻利维亚', [BOL1, BOL2], source=W, note_en='Bolivia before and after the Peru-Bolivian Confederation',
                      note_zh='秘鲁-玻利维亚邦联前后之玻利维亚')
    d.add_lineage('Brazil', '巴西', [BRA1, BRA2], source=W, note_en='Empire (1822) and republic (1889)', note_zh='帝国（1822年）与共和国（1889年）')
    d.add_lineage('Guyana', '圭亚那', [GUY1, GUY2], source=W, note_en='Commonwealth realm (1966) and republic (1970)', note_zh='英联邦王国（1966年）与共和国（1970年）')

# ---- D14 relations ---------------------------------------------------------------------------------------------------------------------
if RELATIONS:
    rel(CHI, INCA, 'merged_into', 1470, en='conquered by Topa Inca, c. 1470', zh='约1470年为图帕克·印加征服')
    if not INCA_MERGE:
        rel(CUS, INCA, 'succeeded_by', 1438, en='Pachacuti\'s accession and the Chanka war', zh='帕查库蒂即位与昌卡战争')
    if NEO:
        rel(NEO, INCA, 'restoration_of', '', en='Manco Inca\'s state in Vilcabamba after the revolt of 1536', zh='1536年起事后曼科·印加于比尔卡班巴所建国家')
    for p, y, en, zh in ((UPNG, 1811, 'Act of Federation, 27 November 1811', '1811年11月27日《联邦法案》'),
                         (VEN1, 1811, 'Declaration of Independence, 5 July 1811', '1811年7月5日独立宣言'),
                         (PRY, PRY_START, 'Republic proclaimed, 12 October 1813' if PRY_START == 1813 else 'revolution of 14–15 May 1811',
                          '1813年10月12日宣布共和国' if PRY_START == 1813 else '1811年5月14—15日革命'),
                         (UPRP, UPRP_START, 'Declaration of Independence, 9 July 1816' if UPRP_START == 1816 else 'May Revolution, 25 May 1810',
                          '1816年7月9日独立宣言' if UPRP_START == 1816 else '1810年5月25日五月革命'),
                         (CHL, 1818, 'Chilean Declaration of Independence, 1818', '1818年智利独立宣言'),
                         (PER1, 1821, 'independence proclaimed in Lima, 28 July 1821', '1821年7月28日利马宣布独立'),
                         (BOL_, 1825, 'independence of Upper Peru, 6 August 1825', '1825年8月6日上秘鲁独立')):
        rel(p, SPAIN, 'split_from', y, en=en, zh=zh)
    rel(BRA1, PORTUGAL, 'split_from', 1822, en='Independence of Brazil, 7 September 1822', zh='1822年9月7日巴西独立')
    rel(BRA1, BRA2, 'succeeded_by', 1889, en='proclamation of the republic, 15 November 1889', zh='1889年11月15日宣布共和')
    rel(URY, BRA1, 'split_from', 1828, en='Cisplatine War; preliminary peace convention, 27 August 1828', zh='西斯普拉丁战争；1828年8月27日初步和约')
    if VEN_1811 == 'three':
        rel(VEN2, VEN1, 'restoration_of', '', en='Admirable Campaign', zh='可敬的战役')
        rel(VEN3, VEN2, 'restoration_of', '', en='Guayana campaign; government at Angostura', zh='圭亚那战役；安戈斯图拉政府')
        rel(VEN3, GCOL, 'merged_into', 1819, en='Fundamental Law of Angostura, 17 December 1819', zh='1819年12月17日安戈斯图拉《根本法》')
    else:
        rel(VEN1, GCOL, 'merged_into', 1819, en='Fundamental Law of Angostura, 17 December 1819', zh='1819年12月17日安戈斯图拉《根本法》')
    rel(UPNG, GCOL, 'succeeded_by', '', en='after the Spanish reconquest (1816–1819) and Boyacá', zh='西班牙再征服（1816—1819年）及博亚卡之战之后')
    rel(VEN, GCOL, 'split_from', 1830, en='secession of Venezuela, 1830', zh='1830年委内瑞拉分离')
    rel(ECU, GCOL, 'split_from', 1830, en='secession of Ecuador, 13 May 1830', zh='1830年5月13日厄瓜多尔分离')
    rel(GCOL, COLX, 'succeeded_by', 1831, en='dissolution of Gran Colombia; Republic of New Granada', zh='大哥伦比亚解体；新格拉纳达共和国')
    if not COL_MERGE:
        rel(NGR, GRC, 'succeeded_by', 1858, en='constitution of 1858', zh='1858年宪法')
        rel(GRC, USC, 'succeeded_by', 1863, en='Mosquera\'s victory; constitution of Rionegro', zh='莫斯克拉胜利；里奥内格罗宪法')
        rel(USC, COL, 'succeeded_by', 1886, en='Regeneration; constitution of 1886', zh='复兴运动；1886年宪法')
    if VEN_MERGE != 'all':
        if VEN_MERGE == 'none':
            rel(VEN_SV, USV, 'succeeded_by', 1864, en='Federal War; constitution of 1864', zh='联邦战争；1864年宪法')
            rel(USV, VEN_R, 'succeeded_by', 1953, en='constitution of 1953', zh='1953年宪法')
        rel(VEN_R, VEN_B, 'succeeded_by', 1999, en='constitution of 1999', zh='1999年宪法')
    rel(UPRP, ARGC if ARG != 'one' else ARGR, 'succeeded_by', 1831, en='Federal Pact, 4 January 1831', zh='1831年1月4日《联邦条约》')
    if ARG != 'one':
        rel(ARGC, ARGR, 'succeeded_by', 1853 if ARG == 'federal1853' else 1861,
            en='federal constitution of 1853' if ARG == 'federal1853' else 'battle of Pavón; national reorganisation',
            zh='1853年联邦宪法' if ARG == 'federal1853' else '帕翁之战；全国重组')
    rel(BSAS, ARGC if ARG != 'one' else ARGR, 'split_from', 1852, en='revolution of 11 September 1852', zh='1852年9月11日革命')
    rel(BSAS, ARGR, 'merged_into', 1861, en='after Pavón; reunited under the reformed constitution', zh='帕翁之战后依修订宪法重新统一')
    rel(PER1, PBC, 'merged_into', 1836, en='divided into North and South Peru, members of the confederation', zh='分为南、北秘鲁，加入邦联')
    # PER2 restoration_of PER1 already recorded (S12)
    rel(PBC, PER2, 'succeeded_by', 1839, en='dissolution after Yungay', zh='永盖之战后解体')
    rel(BOL_, PBC, 'member_of', 1836, '' if BOL == 'depgap' else 1839, en='member state of the confederation', zh='邦联成员国')
    if BOL == 'separate':
        rel(BOL1, BOL2, 'succeeded_by', '', en='after the confederation', zh='邦联之后')
    rel(GUY1, GUY2, 'succeeded_by', 1970, en='Co-operative Republic, 23 February 1970', zh='1970年2月23日合作共和国')

d.save()
