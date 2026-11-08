"""S60 — Stage 2.14 close, batch C1: retrospective rule applications.

The rules settled during the regional passes are applied back to the cases they left open:
- v1.19 (elevations of title) to the Korean Empire 1897 (D2);
- the S30 Rus model to Goryeo's Yuan-period dependency gap 1270–1356 (D3);
- v1.20 (post-communist remainder) to Mongolia 1990/1992 (D4; left for later discussion in S55);
- v1.9 (republics) and §3.3a to the United Provinces of the Río de la Plata after Cepeda, 1820 (D5; S58 open question 1).
The standards text (v1.21: D4, D6 armed re-foundation of a republic, D7 vassal external action and appointed offices) is edited
in docs/standards.md, not here.
Facts checked against English Wikipedia and Britannica (November 2026).
Decisions are switches below (see notes/sessions/2026-11-07-S60-C1-retrospective.md). Values are the recommendations, approved by Xuhui and applied on 2026-11-07, except D5 = keep (Xuhui).

Run from the repo root:  python changes/S60_C1_retrospective.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S60) -----------------------------------------------------------------------------------------
KOREA = 'merge'         # D2: 'merge' = Joseon + Korean Empire one polity 1392–1905 (v1.19: Gojong's imperial title, 13 Oct 1897, came
                        #     with no new state form or fundamental law; the Daehan Gukje followed 22 months later, 17 Aug 1899);
                        #     'keep' = stay split at 1897 (treats the 1897 proclamation and the 1899 law as one founding act)
KOREA_LABEL = 'latest'  # D2b (merge only): 'latest' = label Korean Empire / 大韩帝国 (S47 convention, as the Russian Empire 1263–1917);
                        #     'joseon' = label Joseon / 朝鲜王朝 (conventional name; leaves the convention to name calibration)
GORYEO = 'gap'          # D3: 'gap' = keep the dependency gap 1270–1356 (S16): the Yuan took over Goryeo's foreign relations and war,
                        #     so it fails I2/V3, unlike the Rus principalities (S30), while its own government survived (§3.3a v1.9);
                        #     'continuous' = Rus model: one span 918–1392, 1270–1356 a phase, 9 kings of 1274–1351 added
MONGOLIA = 1990         # D4: 1990 = MPR ends with the amendments of May 1990 (leading role deleted, v1.14 (1)); the same act created
                        #     the presidency and the State Little Khural, a new head-of-state order, so the state is re-founded
                        #     (v1.20) and Mongolia starts 1990; the 1992 constitution and name are a phase (v1.9);
                        #     1992 = keep (MPR to the 1992 constitution; the 1990 amendments treated as liberalising)
UPRP = 'keep'           # D5 (Xuhui: keep): 'gap' = United Provinces interrupted 1820–1825 (national Congress and Directory dissolved, 16 Feb 1820;
                        #     no common institution until the Constituent Congress and its Ley Fundamental, Jan 1825, which gave
                        #     the Governor of Buenos Aires the national executive; §3.3 holds for the return); 'keep' = one span 1816–1831

d = Data('.', session='S60')
W = 'enwiki'

GOR, JOS, KEM = 'P00392', 'P00681', 'P01048'
MPR, MNG = 'P01092', 'P01329'
UP = 'P00955'


def alive():
    return {p['polity_id'] for p in d.t['polities']}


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


def phase_at(pid, start):
    for p in d.phases(pid):
        if p['start'] == str(start):
            return p
    raise SystemExit(f'{pid}: no phase starting {start}')


def new_phase_copy(pid, src, start, end, en, zh, why):
    """A new phase with the grades of phase `src` copied (Stage 3 re-rates)."""
    q = dict(src)
    q.update({'phase_id': d.next_phase_id(pid), 'start': str(start), 'end': str(end), 'name_en': en, 'name_zh': zh,
              'note_en': '', 'note_zh': '', 'legacy_score': ''})
    d.t['phases'].append(q)
    for n in ('ratings', 'measures'):
        for r in [r for r in d.t[n] if r['scope_id'] == src['phase_id']]:
            d.t[n].append({**r, 'scope_id': q['phase_id']}); d._touch(n)
    d._touch('phases')
    d._note('split_phase', f'{src["phase_id"]};{q["phase_id"]}', f'{d.label(pid)}: new phase {en} {start}–{end} (grades copied '
            f'from {src["phase_id"]}). {why}', W)
    return q['phase_id']


def delete_lineage(lid, why):
    row = next(r for r in d.t['lineages'] if r['lineage_id'] == lid)
    for p in d.t['polities']:
        if p['lineage_id'] == lid:
            p['lineage_id'] = ''
    d.t['lineages'].remove(row)
    d._touch('lineages', 'polities')
    d._note('delete_lineage', lid, f'{row["name_en"]} lineage removed: {why}', W)


# ---- D2 Joseon and the Korean Empire (v1.19) ------------------------------------------------------------------------------
if KOREA == 'merge':
    d.merge(JOS, KEM, source=W,
            reason_en='v1.19 (S60 D2): Gojong\'s proclamation of the Korean Empire (13 October 1897) changed the ruler\'s title and the '
                      'state\'s name; it came with no new state form and no fundamental law (the Daehan Gukje followed on 17 August '
                      '1899); one state from Joseon, as the Russian Empire 1721 (S54 D11)',
            reason_zh='v1.19（S60 D2）：高宗宣布大韩帝国（1897年10月13日）仅改君号与国号；未伴随新国体或根本法（《大韩国国制》迟至1899年'
                      '8月17日）；自朝鲜王朝起为同一国家，同俄罗斯帝国1721年（S54 D11）')
    d.join_spans(JOS, source=W, reason='one polity across 1897 (v1.19)')
    d.set_span(JOS, 1, source=W,
               note_en='Joseon from Yi Seonggye\'s accession (1392). Tributary of the Ming and then the Qing (nominal suzerainty, I1) '
                       'until the Treaty of Shimonoseki (1895). Gojong proclaimed the Korean Empire on 13 October 1897 (era name '
                       'Gwangmu); the fundamental law (Daehan Gukje) followed on 17 August 1899, so the elevation is a change of title '
                       'and name, not a new polity (v1.19, S60 D2). Ends with the Japan–Korea Treaty of 17 November 1905, which made '
                       'Korea a Japanese protectorate (I2). Nominally continued until the annexation by Japan (29 August 1910).',
               note_zh='朝鲜王朝，自李成桂即位（1392年）起。为明、清之朝贡国（名义宗主，I1），至《马关条约》（1895年）止。高宗于1897年10月'
                       '13日宣布大韩帝国（年号光武）；根本法《大韩国国制》迟至1899年8月17日颁布，故称帝仅为改君号与国号，不另立政体'
                       '（v1.19，S60 D2）。1905年11月17日《乙巳条约》使韩国成为日本保护国而止（I2）。名义上延续至1910年8月29日被日本吞并。')
    p = phase_at(JOS, 1898)
    d.set_phase(p['phase_id'], start='1897', name_en='Korean Empire and the Gwangmu Reform', name_zh='大韩帝国与光武改革',
                source=W, reason='phase of the Korean Empire after the merge (S60 D2)')
    d.set_phase(phase_at(JOS, 1700)['phase_id'], end='1896', source=W, reason='the Korean Empire phase starts 1897 (S60 D2)')
    nm(JOS, 'official', 'Joseon', '朝鲜', 1392, 1897)
    nm(JOS, 'official', 'Korean Empire', '大韩帝国', 1897, 1905, note_en='Daehan Jeguk', note_zh='大韩帝国')
    nm(JOS, 'conventional', 'Joseon', '朝鲜王朝')
    nm(JOS, 'historiographic', 'Yi dynasty', '李氏朝鲜')
    if KOREA_LABEL == 'latest':
        d.set_polity(JOS, name_en='Korean Empire', name_zh='大韩帝国', source=W)
    delete_lineage('L0013', 'one polity after the v1.19 merge of Joseon and the Korean Empire (S60 D2)')
else:
    d.set_span(KEM, 1, source=W,
               note_en='Proclaimed by Gojong on 13 October 1897; kept separate from Joseon (S60 D2 = keep): the proclamation and the '
                       'fundamental law of 17 August 1899 (Daehan Gukje) are read as one founding act. Ends with the Japan–Korea Treaty '
                       'of 17 November 1905, which made Korea a Japanese protectorate (I2). Nominally continued until the annexation '
                       '(29 August 1910).',
               note_zh='高宗于1897年10月13日宣布建立；与朝鲜王朝分立（S60 D2 = keep）：宣布称帝与1899年8月17日根本法《大韩国国制》视为同一'
                       '建国行为。1905年11月17日《乙巳条约》使韩国成为日本保护国而止（I2）。名义上延续至1910年8月29日被吞并。')

# ---- D3 Goryeo under the Yuan ---------------------------------------------------------------------------------------------
if GORYEO == 'gap':
    d.set_span(GOR, 2, source=W,
               note_en='After a dependency gap (1270–1356: Yuan dependency: kings married to Yuan princesses, Yuan resident officials; '
                       'the Yuan conducted Goryeo\'s foreign relations and war and deposed its kings seven times, so it fails I2 and '
                       'I5 V3, unlike the Rus principalities, S60 D3), Gongmin restored full independence (1356; §3.3a)',
               note_zh='经依附中断（1270—1356年：元朝附属：国王尚元公主，元朝设官驻守；元朝掌其外交与战事，七度废立国王，故不合I2与I5 V3，'
                       '与罗斯诸公国不同，S60 D3）后，恭愍王恢复完全独立（1356年；§3.3a）')
else:
    d.set_span(GOR, 1, end=1356, source=W)
    d.join_spans(GOR, source=W, reason='Rus model (S30): a vassal that keeps its own house and administration continues (S60 D3)')
    d.set_span(GOR, 1, source=W,
               note_en='Goryeo from Wang Geon (918). Yuan vassal 1270–1356 (son-in-law kingdom: kings married to Yuan princesses, the '
                       'king also head of the Branch Secretariat for the Eastern Campaigns); a phase under the Rus model (S30, S60 D3 = '
                       'continuous): the Wang house kept the throne and Goryeo its own government, offices and taxes. Gongmin ended the '
                       'Yuan overlordship in 1356.',
               note_zh='高丽，自王建（918年）起。1270—1356年为元朝藩属（驸马之国：国王尚元公主，兼征东行省长官）；依罗斯模式作为一个阶段'
                       '（S30，S60 D3 = continuous）：王氏保有王位，高丽保有自身政府、官制与赋税。恭愍王于1356年摆脱元朝宗主。')
    p3, p4 = phase_at(GOR, 1151), phase_at(GOR, 1357)
    d.set_phase(p3['phase_id'], end='1270', source=W, reason='Yuan period phase follows (S60 D3)')
    d.set_phase(p4['phase_id'], start='1356', source=W, reason='Gongmin\'s break with the Yuan (S60 D3)')
    new_phase_copy(GOR, p3, 1271, 1355, 'Yuan Son-in-Law Kingdom', '元朝驸马之国', 'Yuan vassalage as a phase (S60 D3)')
    d.set_ruler(rid(GOR, 'Wang Jeon', 1260), end=1274, source=W, reason='reign to 1274 (no gap, S60 D3)')
    d.set_ruler(rid(GOR, 'Wang Jeon', 1356), start=1351, source=W, reason='reign from 1351 (no gap, S60 D3)')
    for en, zh, a, b, aen, azh in (
            ('Wang Geo', '王昛', 1274, 1298, 'Chungnyeol of Goryeo', '高丽忠烈王'),
            ('Wang Jang', '王璋', 1298, 1298, 'Chungseon of Goryeo', '高丽忠宣王'),
            ('Wang Geo', '王昛', 1298, 1308, 'Chungnyeol of Goryeo', '高丽忠烈王'),
            ('Wang Jang', '王璋', 1308, 1313, 'Chungseon of Goryeo', '高丽忠宣王'),
            ('Wang Do', '王焘', 1313, 1330, 'Chungsuk of Goryeo', '高丽忠肃王'),
            ('Wang Jeong', '王祯', 1330, 1332, 'Chunghye of Goryeo', '高丽忠惠王'),
            ('Wang Do', '王焘', 1332, 1339, 'Chungsuk of Goryeo', '高丽忠肃王'),
            ('Wang Jeong', '王祯', 1339, 1344, 'Chunghye of Goryeo', '高丽忠惠王'),
            ('Wang Heun', '王昕', 1344, 1348, 'Chungmok of Goryeo', '高丽忠穆王'),
            ('Wang Jeo', '王㫝', 1348, 1351, 'Chungjeong of Goryeo', '高丽忠定王')):
        ruler(GOR, en, zh, a, b, 'title.king', 'monarch', 'Yuan-period king (no gap, S60 D3)', alt_name_en=aen, alt_name_zh=azh)

# ---- D4 Mongolia 1990 (v1.20) ------------------------------------------------------------------------------------------------
if MONGOLIA == 1990:
    d.set_span(MPR, 1, end=1990, source=W,
               note_en='Mongolian People\'s Republic from the first constitution (26 November 1924), after the death of the Bogd Khan. '
                       'Ends 1990: the constitutional amendments of May 1990 deleted the MPRP\'s leading role (v1.14 (1)) and in the '
                       'same act created the presidency and the State Little Khural, a new head-of-state order, so the state was '
                       're-founded (v1.20, S60 D4).',
               note_zh='蒙古人民共和国，自博格多汗死后第一部宪法（1924年11月26日）起。1990年终：1990年5月宪法修正案删除蒙古人民革命党的'
                       '领导地位（v1.14 (1)），并同时设立总统与国家小呼拉尔，元首体制更新，国家重建（v1.20，S60 D4）。')
    d.set_span(MNG, 1, start=1990, source=W,
               note_en='From the constitutional amendments of May 1990 (leading role deleted; presidency and State Little Khural created): '
                       'first multiparty elections (July 1990); Punsalmaagiin Ochirbat elected President by the People\'s Great Khural '
                       '(3 September 1990). The constitution of 1992 (in force 12 February 1992) renamed the state Mongolia and brought '
                       'a directly elected president and the unicameral State Great Khural: a new constitution of the same republic, a '
                       'phase (v1.9). Re-founded state under v1.20 (S60 D4).',
               note_zh='自1990年5月宪法修正案（删除领导地位；设总统与国家小呼拉尔）起：首次多党选举（1990年7月）；人民大呼拉尔选举彭萨勒玛·'
                       '奥其尔巴特为总统（1990年9月3日）。1992年宪法（1992年2月12日生效）改国号为蒙古国，设直选总统与一院制国家大呼拉尔：'
                       '同一共和国之新宪法，作为阶段（v1.9）。依v1.20为重建之国家（S60 D4）。')
    d.set_ruler(rid(MPR, 'Punsalmaagiin Ochirbat', 1990), end=1990,
                title_id='title.chairman_of_the_presidium_of_the_peoples_great_khural', source=W,
                reason='Chairman of the Presidium from March 1990; the presidency belongs to Mongolia from 1990 (S60 D4)')
    d.set_ruler(rid(MNG, 'Punsalmaagiin Ochirbat', 1992), start=1990, source=W,
                reason='President from 3 September 1990 (one tenure across the 1992 constitution, A.2; S60 D4)')
    d.set_ruler(rid(MPR, 'Gombojavyn Ochirbat', 1990), end=1990, source=W,
                reason='MPRP leader rows only while the MPR is a party-state (A.3; S60 D4)')
    d.delete_ruler(rid(MPR, 'Büdragchaagiin Dash-Yondon', 1991), source=W,
                   reason='party chairman after the end of the party-state; not a ruler role of Mongolia (A.3; S60 D4)')
    nm(MNG, 'official', "Mongolian People's Republic", '蒙古人民共和国', 1990, 1992)
    nm(MNG, 'official', 'Mongolia', '蒙古国', 1992, '')
else:
    d.set_span(MPR, 1, source=W,
               note_en='Mongolian People\'s Republic from the first constitution (26 November 1924). Kept to the constitution of 1992 '
                       '(S60 D4 = 1992): the amendments of May 1990 (leading role deleted, presidency created) are treated as '
                       'liberalising steps under the old constitution.',
               note_zh='蒙古人民共和国，自第一部宪法（1924年11月26日）起。保留至1992年宪法（S60 D4 = 1992）：1990年5月修正案（删除领导地位、'
                       '设总统）视为旧宪法下之自由化步骤。')

# ---- D5 United Provinces of the Río de la Plata after Cepeda -----------------------------------------------------------------
UP_NOTE_HEAD_EN = ('Declaration of Independence by the Congress of Tucumán (9 July 1816). Buenos Aires had governed itself since the '
                   'May Revolution (25 May 1810) through juntas, triumvirates and, from 1814, Supreme Directors, in the name of '
                   'Ferdinand VII until 1816 (S51: the declaration starts the polity; S58 D6b).')
UP_NOTE_HEAD_ZH = ('图库曼国会宣布独立（1816年7月9日）。布宜诺斯艾利斯自五月革命（1810年5月25日）起经执政委员会、三人执政及1814年起之'
                   '最高督政官自治，至1816年仍以斐迪南七世名义（S51：以独立宣言起算；S58 D6b）。')
if UPRP == 'gap':
    d.add_gap(UP, last_year=1820, resume_year=1825, source=W,
              reason_en='national Congress and Directory dissolved after Cepeda (16 February 1820); no common institution until the '
                        'Ley Fundamental of January 1825 (S60 D5)',
              note_en='After a gap (1820–1825: the national Congress and the Directory dissolved after the battle of Cepeda, 16 February '
                      '1820; the provinces governed themselves as separate states), the General Constituent Congress (convened December '
                      '1824) restored the United Provinces: its Ley Fundamental (23 January 1825) gave the Governor of Buenos Aires the '
                      'national executive (foreign relations and war). The same republic under the same name, its national Congress '
                      'restored after five years (§3.3). National presidency under the constitution of 1826 (Rivadavia, 1826–1827); '
                      'after it collapsed the provinces again delegated foreign relations and war to the Governor of Buenos Aires. Ends '
                      '1831, when the Federal Pact founded the Argentine Confederation (S58). (S60 D5: v1.9 dissolution plus §3.3a.)',
              note_zh='经中断（1820—1825年：塞佩达之战后全国国会与督政府于1820年2月16日解散；诸省各自为政）后，制宪大会（1824年12月召开）'
                      '恢复联合省：其《根本法》（1825年1月23日）授布宜诺斯艾利斯省长以全国行政权（外交与战事）。同一共和国、同一国号，五年后'
                      '恢复全国国会（§3.3）。1826年宪法下设全国总统（里瓦达维亚，1826—1827年）；其瓦解后诸省再将外交与战事委托布宜诺斯'
                      '艾利斯省长。1831年《联邦条约》建立阿根廷邦联而止（S58）。（S60 D5：v1.9之解体加§3.3a。）')
    d.set_span(UP, 1, source=W,
               note_en=UP_NOTE_HEAD_EN + ' The national government dissolved after the battle of Cepeda (1 February 1820): the '
                       'Congress dissolved itself and the Directory was abolished (16 February 1820), so the span ends 1820 (v1.9, '
                       'dissolution; S60 D5).',
               note_zh=UP_NOTE_HEAD_ZH + '塞佩达之战（1820年2月1日）后全国政府解体：国会自行解散，督政府废除（1820年2月16日），故本时段止于'
                       '1820年（v1.9，解体；S60 D5）。')
    old = next(p for p in d.phases(UP) if p['start'] == '1820')
    d.absorb_phase(old['phase_id'], source=W, reason='one-year remainder before the gap joins the Directorate phase (S60 D5)')
    d.set_phase(phase_at(UP, 1816)['phase_id'], name_en='Directorate', name_zh='督政时期', source=W, reason='S60 D5')
    q = phase_at(UP, 1825)
    d.set_phase(q['phase_id'], name_en='Constituent Congress and Provincial Autonomy', name_zh='制宪大会与诸省自治时期',
                source=W, reason='restored span (S60 D5)')
    ruler(UP, 'Juan Gregorio de Las Heras', '胡安·格雷戈里奥·德拉斯埃拉斯', 1825, 1826, 'title.governor_of_buenos_aires',
          'head_of_state', 'national executive under the Ley Fundamental of 23 January 1825 until Rivadavia\'s presidency '
          '(February 1826) (S60 D5)')
else:
    d.set_span(UP, 1, source=W,
               note_en=UP_NOTE_HEAD_EN + ' The national government dissolved after the battle of Cepeda (February 1820); the '
                       'provinces then governed themselves, delegating foreign relations to the Governor of Buenos Aires (Ley '
                       'Fundamental 1825), with a national presidency only in 1826–1827 (Rivadavia). Kept as one polity to 1831, when '
                       'the Federal Pact founded the Argentine Confederation. S60 D5 (Xuhui: keep): the 1820–1824 "Anarchy of the Year XX" is a phase; '
                       'foreign states went on dealing with the United Provinces through Buenos Aires, and the Republic of Entre Ríos '
                       '(1820–1821) stays a Stage 7 candidate.',
               note_zh=UP_NOTE_HEAD_ZH + '塞佩达之战（1820年2月）后全国政府解体；诸省自治，外交委托布宜诺斯艾利斯省长（1825年《根本法》），'
                       '仅1826—1827年有全国总统（里瓦达维亚）。作为一个政体保留至1831年《联邦条约》建立阿根廷邦联。S60 D5（Xuhui：保留）：1820—1824年'
                       '“二〇年无政府状态”作为阶段；外国仍经布宜诺斯艾利斯与联合省交往，恩特雷里奥斯共和国（1820—1821年）仍为第七阶段候选。')

d.save()
print('S60 done; polities:', len(d.t['polities']), 'lineages:', len(d.t['lineages']), 'rulers:', len(d.t['rulers']),
      'relations:', len(d.t['relations']))
