"""S38 — Stage 2.8, regional pass G05 North and East Africa, batch B5b: polities starting 1970 to the present (19).

Ethiopia's Derg, PDRE and FDRE; Mozambique; the Comoros; Seychelles; Djibouti; Eritrea; the Sahrawi Arab Democratic Republic;
Somaliland; Somalia's governments from 2000; Mauritius as a republic; the State of Libya; South Sudan. Spans checked against
English Wikipedia.
Rules: v1.14 communist party-states (S38, Xuhui), v1.9 republic rule (republics continue through coups and new constitutions; split at state collapse and re-founding or a
change of state form), regime collapse by armed overthrow splits (Iraq 2003, Syria 2024, Libya 2011), I1 de facto independence,
I3 + case note S32 (a state proclaimed without territory counts from the first government holding territory), nominal starts
and ends marked (S36).
Decisions are switches below (see notes/sessions/2026-11-03-S38-G05-B5b.md). Proposed values are the recommendations.

Run from the repo root:  python changes/S38_G05_B5b.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S38) -----------------------------------------------------------------------------------------
PRECISION = True      # D1: notes (incl. nominal starts/ends) on every B5b span
ETHIOPIA = 'merge'    # D2: 'merge' = Derg 1974 and PDRE 1987 one polity 1974–1991 (the regime that founded the polity built the
                      #     communist party-state step by step; the 1987 constitution is a later step, v1.14); FDRE 1991–
                      #     separate (armed overthrow of the regime, as Syria 2024); 'keep' = three polities
MOZAMBIQUE = 'keep'   # D3 (revised under v1.14): 'keep' = People's Republic 1975–1990 and Republic of Mozambique 1990– (the 1990
                      #     constitution ended the communist party-state); 'merge' = one polity (v1.9 alone)
COMOROS = 'merge'     # D4: 'merge' = Comoros 1975– one polity (1978 coup and Federal Islamic Republic, 2001 Union constitution,
                      #     v1.9; the Anjouan and Mohéli secessions 1997–2001 are not breaks); 'keep' = three
SOMALIA = 'merge'     # D5: 'merge' = Somalia's re-founded state 2000– one polity (Transitional National Government 2000,
                      #     Transitional Federal Government 2004, Federal Government 2012: successive governments of the same
                      #     state, v1.9); 'keep' = three polities
ERITREA = 1991        # D6: 1991 = de facto independence when the EPLF took Asmara and formed the Provisional Government (I1;
                      #     formal independence 1993 in the note); 1993 = keep (formal independence)
SADR = 1991           # D7: Sahrawi Arab Democratic Republic (I3 case note S32): 1991 = from the ceasefire that fixed the Free
                      #     Zone as a defined territory held by the SADR (proclamation of 1976 nominal; administration seated in
                      #     the Tindouf camps in Algeria; I1 partly met); 1976 = keep (proclaimed at Bir Lehlou; Polisario held
                      #     shifting areas during the war); 'remove' = no effective government of a defined territory (fails I3)
RELATIONS = True      # D8: succession and split relations
AFGHANISTAN = True    # D9 (retro-check under v1.14, G02): split the Democratic Republic of Afghanistan at 1987: Republic of
                      #     Afghanistan 1987–1992 (the 1987 constitution ended the PDPA's communist order: renamed state,
                      #     presidency, other parties admitted; communism removed from the constitution 1990)

d = Data('.', session='S38')
W = 'enwiki'
DIS = 'disputed'


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, **kw)


def fold(keep, others, why_en, why_zh):
    for a in others:
        d.merge(keep, a, source=W, reason_en=why_en, reason_zh=why_zh)
    d.join_spans(keep, source=W, reason=why_en)


def clip_start(pid, start, why):
    for r in d.rulers(pid):
        if int(r['end'] or 9999) < start:
            d.delete_ruler(r['ruler_id'], source=W, reason=why)
        elif int(r['start']) < start:
            d.set_ruler(r['ruler_id'], start=start, source=W, reason=why)


NOTES = {
    'P01262': ('Independence from Britain as a republic (29 June 1976). France-Albert René\'s coup (1977), the one-party state '
               '(1979–1993) and the 1993 constitution are phases of the same republic (v1.9)',
               '以共和国脱离英国独立（1976年6月29日）。勒内政变（1977年）、一党制（1979—1993年）及1993年宪法均为同一共和国之阶段（v1.9）'),
    'P01267': ('Independence from France (27 June 1977). The civil war (1991–1994) and the 1992 constitution are phases (v1.9)',
               '脱离法国独立（1977年6月27日）。内战（1991—1994年）与1992年宪法均为阶段（v1.9）'),
    'P01305': ('The EPRDF took Addis Ababa (28 May 1991) after Mengistu fled: armed overthrow of the regime, a new polity (as Syria '
               '2024). Transitional Government (1991–1995), then the federal constitution (1995). The Eritrean–Ethiopian War '
               '(1998–2000) and the Tigray War (2020–2022) are phases',
               '门格斯图出逃后埃革阵攻克亚的斯亚贝巴（1991年5月28日）：政权为武力推翻，为新政体（如2024年之叙利亚）。过渡政府（1991—1995年），后行联邦宪法（1995年）。'
               '埃厄战争（1998—2000年）与提格雷战争（2020—2022年）均为阶段'),
    'P01320': ('Declared the restoration of Somaliland\'s independence (18 May 1991) after the collapse of the Somali state; unrecognised '
               'by any UN member, but it has held and governed its territory since then (I1, I3). The State of Somaliland of 26 June '
               '– 1 July 1960 lasted five days (too short for I3)',
               '索马里国家崩溃后宣布恢复索马里兰独立（1991年5月18日）；未获任何联合国会员国承认，惟自此据有并治理其领土（I1、I3）。1960年6月26日至7月1日之索马里兰国仅存五日（未满I3）'),
    'P01333': ('Republic within the Commonwealth from 12 March 1992 (R1)', '1992年3月12日起为英联邦内共和国（R1）'),
    'P01354': ('Independence from Sudan after the 2011 referendum (9 July 2011). The civil war (2013–2020) is a phase',
               '2011年公投后脱离苏丹独立（2011年7月9日）。内战（2013—2020年）为阶段'),
    'P01356': ('The National Transitional Council, formed in Benghazi (February 2011), held eastern Libya from the start of the '
               'revolution and took Tripoli (August 2011). The split between rival governments in Tripoli and the east (from 2014) and '
               'the Government of National Accord (2016) and Government of National Unity (2021) are phases of the same state (v1.9)',
               '全国过渡委员会于班加西成立（2011年2月），革命伊始即据有利比亚东部，2011年8月克的黎波里。自2014年起的黎波里与东部对立政府之分裂，'
               '以及民族团结政府（2016年）与全国团结政府（2021年）均为同一国家之阶段（v1.9）'),
}

# ---- D1 notes --------------------------------------------------------------------------------------------------------
if PRECISION:
    for pid, (en, zh) in NOTES.items():
        span(pid, note_en=en, note_zh=zh)

# ---- D2 Ethiopia -----------------------------------------------------------------------------------------------------
ETH = ('The Derg (Coordinating Committee of the Armed Forces) deposed Haile Selassie (12 September 1974) and abolished the monarchy '
       '(March 1975, R1): Provisional Military Government of Socialist Ethiopia. The 1987 constitution renamed the state the People\'s '
       'Democratic Republic of Ethiopia, with the Workers\' Party of Ethiopia (1984) as the vanguard party: later steps of the regime that founded the polity, so phases (v1.14). Ended when Mengistu fled and the '
       'EPRDF took Addis Ababa (May 1991)',
       '德尔格（武装部队协调委员会）废黜海尔·塞拉西（1974年9月12日），废除君主制（1975年3月，R1）：埃塞俄比亚社会主义临时军政府。1987年宪法于同一政权与领导人（门格斯图）下'
       '改国号为埃塞俄比亚人民民主共和国，并以埃塞俄比亚工人党（1984年）为先锋党：均为建立该政体之政权的后续步骤，故为阶段（v1.14）。1991年5月门格斯图出逃、埃革阵攻克亚的斯亚贝巴而亡')
if ETHIOPIA == 'merge':
    fold('P01244', ['P01290'], 'later steps of the founding regime (v1.14)', '建国政权之后续步骤（v1.14）')
    span('P01244', note_en=ETH[0], note_zh=ETH[1])
    d.add_name('P01244', 'official', 'Provisional Military Government of Socialist Ethiopia', '埃塞俄比亚社会主义临时军政府', start=1974, end=1987, source=W)
    d.add_name('P01244', 'official', 'People\'s Democratic Republic of Ethiopia', '埃塞俄比亚人民民主共和国', start=1987, end=1991, source=W)
elif PRECISION:
    span('P01244', note_en=ETH[0].split('. The 1987')[0], note_zh=ETH[1].split('。1987')[0])

# ---- D3 Mozambique ---------------------------------------------------------------------------------------------------
MOZ = ('Independence from Portugal (25 June 1975) as the People\'s Republic under FRELIMO. The civil war (1977–1992) and the 1990 '
       'constitution, which introduced multiparty rule and renamed the state the Republic of Mozambique, are phases (v1.9)',
       '脱离葡萄牙独立（1975年6月25日），为莫桑比克解放阵线治下之人民共和国。内战（1977—1992年）与1990年宪法（实行多党制、改国号为莫桑比克共和国）均为阶段（v1.9）')
if MOZAMBIQUE == 'merge':
    fold('P01252', ['P01301'], 'new constitution and renaming of the same republic (v1.9)', '同一共和国之新宪法与更名（v1.9）')
    d.set_polity('P01252', name_en='Republic of Mozambique', name_zh='莫桑比克共和国', source=W)
    span('P01252', note_en=MOZ[0], note_zh=MOZ[1])
    d.add_name('P01252', 'official', 'People\'s Republic of Mozambique', '莫桑比克人民共和国', start=1975, end=1990, source=W)
    d.add_name('P01252', 'official', 'Republic of Mozambique', '莫桑比克共和国', start=1990, source=W)
else:
    span('P01252', note_en='Independence from Portugal (25 June 1975) as the People\'s Republic under FRELIMO, which declared itself a '
                           'Marxist–Leninist vanguard party (1977), a later step of the founding regime (v1.14). The civil war (1977–1992) is a '
                           'phase. Ends with the 1990 constitution, which ended the communist party-state (v1.14)',
         note_zh='脱离葡萄牙独立（1975年6月25日），为莫桑比克解放阵线治下之人民共和国；该阵线1977年宣布为马克思列宁主义先锋党，为建国政权之后续步骤（v1.14）。'
                 '内战（1977—1992年）为阶段。1990年宪法终结共产党国家而止（v1.14）')
    span('P01301', note_en='The 1990 constitution introduced multiparty rule and renamed the state the Republic of Mozambique, ending the '
                           'communist party-state under the same FRELIMO government (v1.14, as a Commonwealth realm becoming a republic). '
                           'The Rome peace accords (1992) and the insurgency in Cabo Delgado (from 2017) are phases',
         note_zh='1990年宪法实行多党制、改国号为莫桑比克共和国，于同一莫解阵政府下终结共产党国家（v1.14，如英联邦王国改行共和）。罗马和平协议（1992年）与德尔加杜角省叛乱（2017年起）均为阶段')

# ---- D4 Comoros ------------------------------------------------------------------------------------------------------
COM = ('Unilateral independence from France (6 July 1975); Mayotte stayed French. Ali Soilih\'s coup (1975), the mercenary coup that '
       'restored Ahmed Abdallah and created the Federal Islamic Republic (1978), the secessions of Anjouan and Mohéli (1997–2001; '
       'the central government kept Grande Comore) and the Union constitution (2001) are phases of the same state (v1.9)',
       '单方面脱离法国独立（1975年7月6日）；马约特仍属法国。阿里·苏瓦利赫政变（1975年）、雇佣兵政变复立艾哈迈德·阿卜杜拉并建联邦伊斯兰共和国（1978年）、'
       '昂儒昂与莫埃利分离（1997—2001年；中央政府保有大科摩罗）及联盟宪法（2001年）均为同一国家之阶段（v1.9）')
if COMOROS == 'merge':
    fold('P01249', ['P01269', 'P01344'], 'coups and new constitutions of the same state (v1.9)', '同一国家之政变与新宪法（v1.9）')
    d.set_polity('P01249', name_en='Union of the Comoros', name_zh='科摩罗联盟', source=W)
    span('P01249', note_en=COM[0], note_zh=COM[1])
    d.add_name('P01249', 'official', 'Comorian State', '科摩罗国', start=1975, end=1978, source=W)
    d.add_name('P01249', 'official', 'Federal Islamic Republic of the Comoros', '科摩罗伊斯兰联邦共和国', start=1978, end=2001, source=W)
    d.add_name('P01249', 'official', 'Union of the Comoros', '科摩罗联盟', start=2001, source=W)
elif PRECISION:
    span('P01249', note_en=COM[0].split('. Ali')[0], note_zh=COM[1].split('。阿里')[0])

# ---- D5 Somalia from 2000 --------------------------------------------------------------------------------------------
SOM = ('After nine years without a central government, the Arta conference formed the Transitional National Government (August 2000), '
       'which held parts of Mogadishu (I3 case note S32: counted from the first government holding territory). The Transitional '
       'Federal Government (formed in Nairobi, October 2004; in Somalia from June 2005; Mogadishu from 2007) and the Federal Government '
       'under the provisional constitution (August 2012) are successive governments of the same re-founded state (v1.9). Large areas '
       'held by the Islamic Courts (2006) and al-Shabaab, and Somaliland and Puntland, lie outside its control (I1 partly met)',
       '经九年无中央政府后，阿尔塔会议组成过渡全国政府（2000年8月），据有摩加迪沙部分地区（S32之I3案例说明：自首个实际控制领土之政府起算）。过渡联邦政府'
       '（2004年10月成立于内罗毕；2005年6月入索马里；2007年起驻摩加迪沙）与临时宪法下之联邦政府（2012年8月）为同一重建国家之相继政府（v1.9）。'
       '伊斯兰法院联盟（2006年）与青年党所据大片地区及索马里兰、邦特兰不在其控制之下（I1部分满足）')
if SOMALIA == 'merge':
    fold('P01343', ['P01347', 'P01357'], 'successive governments of the same re-founded state (v1.9)', '同一重建国家之相继政府（v1.9）')
    d.set_polity('P01343', name_en='Federal Republic of Somalia', name_zh='索马里联邦共和国', source=W)
    span('P01343', note_en=SOM[0], note_zh=SOM[1])
    d.add_name('P01343', 'historiographic', 'Transitional National Government of Somalia', '索马里过渡全国政府', start=2000, end=2004, source=W)
    d.add_name('P01343', 'historiographic', 'Transitional Federal Government of Somalia', '索马里过渡联邦政府', start=2004, end=2012, source=W)
    d.add_name('P01343', 'official', 'Federal Republic of Somalia', '索马里联邦共和国', start=2012, source=W)
elif PRECISION:
    span('P01343', note_en=SOM[0].split('. The Transitional')[0], note_zh=SOM[1].split('。过渡联邦')[0])

# ---- D6 Eritrea ------------------------------------------------------------------------------------------------------
if ERITREA == 1991:
    span('P01339', start=1991, drop_phases=True,
         note_en='The EPLF took Asmara (24 May 1991) and formed the Provisional Government of Eritrea, de facto independent of Ethiopia '
                 'with the new Ethiopian government\'s consent (I1). Formal independence after the UN-observed referendum (24 May 1993). '
                 'The war with Ethiopia (1998–2000) is a phase',
         note_zh='厄人阵攻克阿斯马拉（1991年5月24日），成立厄立特里亚临时政府，经埃塞俄比亚新政府同意而事实独立（I1）。联合国监督公投后正式独立（1993年5月24日）。'
                 '与埃塞俄比亚之战争（1998—2000年）为阶段')
    clip_start('P01339', 1991, 'head of the Provisional Government from 1991')
else:
    span('P01339', note_en='Formal independence after the UN-observed referendum (24 May 1993); de facto independent under the Provisional '
                           'Government from May 1991', note_zh='联合国监督公投后正式独立（1993年5月24日）；自1991年5月起于临时政府下事实独立')

# ---- D7 Sahrawi Arab Democratic Republic -----------------------------------------------------------------------------
SADR_BASE = ('Proclaimed by the Polisario Front at Bir Lehlou (27 February 1976) as Spain withdrew; war with Morocco and Mauritania '
             '(Mauritania withdrew 1979). Its government and administration sit in the Tindouf refugee camps in Algeria; it holds '
             'the thinly populated zone east of the Moroccan berm (the Free Zone, about a fifth of Western Sahara). Recognised by the '
             'African Union; I1 only partly met',
             '西班牙撤离之际波利萨里奥阵线于比尔拉赫卢宣布成立（1976年2月27日）；与摩洛哥、毛里塔尼亚交战（1979年毛里塔尼亚撤出）。其政府与行政设于阿尔及利亚廷杜夫难民营；'
             '据有摩洛哥防御墙以东人烟稀少之地带（“自由区”，约占西撒哈拉五分之一）。获非洲联盟承认；I1仅部分满足')
if SADR == 1991:
    span('P01264', start=1991, certainty=DIS, drop_phases=True,
         note_en='Nominally proclaimed in 1976; counted from the UN ceasefire (September 1991), which fixed the Free Zone as a defined '
                 'territory held by the SADR (I3 case note S32; during the war Polisario\'s hold on the interior shifted). ' + SADR_BASE[0] +
                 '. The ceasefire broke down in November 2020',
         note_zh='1976年名义上宣告；自联合国停火（1991年9月）起算，停火使“自由区”成为撒哈拉阿拉伯民主共和国据有之确定领土（S32之I3案例说明；战时波利萨里奥对内陆之控制变动不定）。'
                 + SADR_BASE[1] + '。2020年11月停火破裂')
    clip_start('P01264', 1991, 'counted from 1991 (I3 case note)')
    d.absorb_phase('P01264-02', source=W, reason='one-year first phase after the start moved to 1991')
    d.set_phase('P01264-01', name_en='Ceasefire and Frozen Conflict', source=W, reason='phase now begins at the ceasefire')
elif SADR == 1976:
    span('P01264', certainty=DIS, note_en=SADR_BASE[0], note_zh=SADR_BASE[1])
else:
    d.remove_polity('P01264', source=W,
                    reason_en='no effective government of a defined territory: administration seated in the Tindouf camps in Algeria; the '
                              'Free Zone is a thinly populated military zone (I3 case note S32)',
                    reason_zh='未有效治理确定领土：行政设于阿尔及利亚廷杜夫难民营；自由区为人烟稀少之军事地带（S32之I3案例说明）')
    for pid_ in ('place.tifariti',):
        pl = next((r for r in d.t['vocab/places'] if r['id'] == pid_), None)
        if pl and not any(a['value_id'] == pid_ for a in d.t['polity_attributes']):
            d.t['vocab/places'].remove(pl); d._touch('vocab/places')
            d._note('delete_row', pid_, 'places: capital of the removed SADR, no longer used', W)

# ---- D8 relations ----------------------------------------------------------------------------------------------------
if RELATIONS:
    def cur(pid):
        r = next((r for r in d.t['retired_ids'] if r['id'] == pid), None)
        return r['replaced_by'] if r else pid
    have = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
    alive = {p['polity_id'] for p in d.t['polities']}

    def rel(a, b, t, y='', **kw):
        a, b = cur(a), cur(b)
        if a != b and a in alive and b in alive and (a, b, t) not in have and (b, a, t) not in have:
            d.add_relation(a, b, t, start=y, source=W, **kw); have.add((a, b, t))
    rel('P01290', 'P01305', 'succeeded_by', 1991)
    rel('P01224', 'P01343', 'succeeded_by', note_en='the Somali state re-founded after nine years without a central government',
        note_zh='九年无中央政府后重建之索马里国家')
    rel('P01339', 'P01290', 'split_from', ERITREA)
    if MOZAMBIQUE == 'keep':
        rel('P01252', 'P01301', 'succeeded_by', 1990)
    if ETHIOPIA == 'keep':
        rel('P01244', 'P01290', 'succeeded_by', 1987)

# ---- D9 Afghanistan 1987 (retro-check, v1.14) ------------------------------------------------------------------------
if AFGHANISTAN:
    ra = d.split('P01268', 1987, new={'name_en': 'Republic of Afghanistan', 'name_zh': '阿富汗共和国', 'qualifier_en': 'Najibullah',
                                       'qualifier_zh': '纳吉布拉时期', 'founder_en': 'Mohammad Najibullah', 'founder_zh': '穆罕默德·纳吉布拉'},
                 rulers_to_old=['R022445'], source=W, reason_en='the 1987 constitution ended the communist party-state (v1.14)',
                 reason_zh='1987年宪法终结共产党国家（v1.14）')
    d.set_ruler('R022445', end=1987, source=W, reason='split at 1987 (v1.14)')
    for r in d.t['relations']:
        if r['from_id'] == 'P01268' and r['to_id'] == ra and not r['start']:
            r['start'] = '1987'; d._touch('relations')
    d.add_ruler(ra, role='party_leader', title_id='title.general_secretary_of_pdpa', name_en='Mohammad Najibullah', name_zh='穆罕默德·纳吉布拉',
                start=1987, end=1992, source=W, reason='party leader continues in the new polity',
                note_en='PDPA renamed the Homeland (Watan) Party (1990)', note_zh='1990年人民民主党改名祖国党')
    for r in d.t['relations']:
        if r['from_id'] == 'P01268' and r['to_id'] == 'P01327':
            r['from_id'] = ra; d._touch('relations')
            d._note('set_relation', f'{ra}->P01327', 'succeeded_by 1992 moved from P01268 to the Republic of Afghanistan (1987–1992)', W)
    span('P01268', note_en='The PDPA seized power in the Saur Revolution (April 1978) and founded a communist party-state; the Soviet '
                           'intervention (1979–1989) is a phase. Ends with the constitution of November 1987 (v1.14)',
         note_zh='人民民主党于四月革命（1978年4月）夺权，建立共产党国家；苏联干预（1979—1989年）为阶段。1987年11月宪法而止（v1.14）')
    span(ra, note_en='The constitution of November 1987, ratified by a Loya Jirga, renamed the state the Republic of Afghanistan, created the '
                     'presidency (Najibullah) and admitted other parties: the end of the communist party-state under the same leaders (v1.14). '
                     'The 1990 constitution removed communism and declared an Islamic republic; the PDPA became the Watan Party (a phase). '
                     'Ended when the mujahideen took Kabul (April 1992)',
         note_zh='经大支尔格批准之1987年11月宪法改国号为阿富汗共和国，设总统（纳吉布拉）并容纳他党：同一领导人下终结共产党国家（v1.14）。1990年宪法删除共产主义、'
                 '宣布伊斯兰共和国，人民民主党改为祖国党（阶段）。1992年4月圣战者攻克喀布尔而亡')

d.save()
