"""S77 — Stage 3 A5 applied: schema v1.8, standards v1.31 §4a events (Xuhui approved S76 D1, D3–D12 as recommended and the
revised D2 — E3/E4 about 1–3 per phase, no hard cap, a reason above about 15 per polity — on 2026-11-08; the ruler lane is
enough, with events that caused a change of dynasty still recorded; England approved as the pilot).

What this script changes (the schema, standards, validator, edit_ops, build and workbook scripts change with it):
  1. data/events.csv and data/event_polities.csv (new, S76 D4): named events and their polity links (role, marks).
  2. vocab/event_types.csv (new, S76 D6): 7 families and 24 types, including `evt.restoration` (S76 §5 note).
  3. vocab/enums.csv: labels for `event_role` (party, affected), `event_marks` (start, end, phase) and the vocabulary level
     `type`.
  4. Pilot (S76 D11): the 11 stored events of the worked example for the Kingdom of England (P00487), with links to the
     other polities they pass the test for; two places (Battle, Runnymede). The derived entries (start, Wales, the unions,
     the 1649 gap, the 1660 restoration, the 1707 merger) are not stored: the build derives them (S76 D3).
     No phase marks: England's phases are still the legacy cut (1216/17, 1399/1400, 1603/04); marks for the Wars of the
     Roses or the Glorious Revolution come when the G08 batch re-phases the polity under §1a.
     Chinese names are the zhwiki titles as far as known; zhwiki could not be opened from the workspace, so they are
     checked in the G08 batch (the S77 report lists them).

Run from the repo root:  python changes/S77_A5_events.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))

# the new tables must exist before the data are loaded
NEW = {'data/events.csv': 'event_id,name_en,name_zh,type,start,end,start_precision,end_precision,start_month,start_day,place_id,'
                          'wikidata,certainty,source,note_en,note_zh',
       'data/event_polities.csv': 'event_id,polity_id,role,marks,note_en,note_zh',
       'vocab/event_types.csv': 'id,en,zh,parent,note_en,note_zh,level'}
for path, header in NEW.items():
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(header + '\n')
from edit_ops import Data

d = Data('.', session='S77')

# 1. tables (logged)
for path in NEW:
    d._note('add_table', path, 'new empty table (schema v1.8; standards v1.31 §4a; S76 D4/D6)')

# 2. event types (S76 D6): families, then types
FAMILIES = [
    ('evt.political', 'Political', '政治'),
    ('evt.constitutional', 'Constitutional and legal', '制度与法律'),
    ('evt.military', 'Military', '军事'),
    ('evt.diplomatic', 'Diplomatic', '外交'),
    ('evt.territorial', 'Territorial', '领土'),
    ('evt.religious_cultural', 'Religious and cultural', '宗教与文化'),
    ('evt.disaster', 'Disaster', '灾害'),
]
TYPES = [
    ('evt.revolution', 'Revolution', '革命', 'evt.political', 'Overthrow of a regime or order by a broad movement', '由广泛运动推翻政权或秩序'),
    ('evt.coup', 'Coup', '政变', 'evt.political', 'Seizure of power by a small group inside the state (including palace coups and depositions)', '国家内部少数人夺取政权（含宫廷政变与废黜）'),
    ('evt.revolt', 'Revolt or rebellion', '起义或叛乱', 'evt.political', 'Armed rising against the government that did not become a civil war', '反抗政府的武装起事，未发展为内战'),
    ('evt.civil_war', 'Civil war', '内战', 'evt.political', 'War between organised parties within one polity', '同一政权内有组织各方之间的战争'),
    ('evt.succession', 'Succession conflict', '继承危机', 'evt.political', 'Contested succession or regency crisis without a full civil war', '王位继承之争或摄政危机，未成全面内战'),
    ('evt.restoration', 'Restoration', '复辟', 'evt.political', 'Return of a former regime or ruling house (S76 §5)', '旧政权或旧王室复位（S76 §5）'),
    ('evt.assassination', 'Assassination', '刺杀', 'evt.political', 'Killing of a ruler or leading figure for political ends', '出于政治目的杀害君主或要人'),
    ('evt.reform', 'Reform', '改革', 'evt.constitutional', 'Administrative, legal, fiscal, military or social reform', '行政、法律、财政、军事或社会改革'),
    ('evt.constitution', 'Constitution or fundamental law', '宪法或根本法', 'evt.constitutional', 'A constitution, charter or fundamental law', '宪法、宪章或根本法'),
    ('evt.war', 'War', '战争', 'evt.military', 'War between polities (a campaign series with a name of its own)', '政权之间的战争（有专名的系列战事）'),
    ('evt.battle', 'Battle', '战役', 'evt.military', 'A single battle', '单次战役'),
    ('evt.siege', 'Siege', '围城', 'evt.military', 'A siege', '围城战'),
    ('evt.invasion', 'Invasion or conquest', '入侵或征服', 'evt.military', 'Invasion, attempted invasion or conquest', '入侵、未遂入侵或征服'),
    ('evt.treaty', 'Treaty or peace', '条约或和约', 'evt.diplomatic', 'Treaty, peace or alliance', '条约、和约或同盟'),
    ('evt.congress', 'Congress or summit', '会议', 'evt.diplomatic', 'Congress, conference or summit of polities', '各国会议、会谈或峰会'),
    ('evt.annexation', 'Annexation', '吞并', 'evt.territorial', 'Annexation of a territory or polity', '吞并领土或政权'),
    ('evt.partition', 'Partition', '分割', 'evt.territorial', 'Division of a polity or territory', '政权或领土的分割'),
    ('evt.unification', 'Unification', '统一', 'evt.territorial', 'Union of polities into one', '多个政权合而为一'),
    ('evt.independence', 'Independence', '独立', 'evt.territorial', 'Declaration or achievement of independence', '宣布或取得独立'),
    ('evt.conversion', 'Conversion', '改宗', 'evt.religious_cultural', 'Conversion of the ruler or adoption of a state religion', '君主改宗或确立国教'),
    ('evt.religious', 'Religious council, schism or reform', '宗教会议、分裂或改革', 'evt.religious_cultural', 'Council, schism or religious reform with a state role', '国家参与的宗教会议、分裂或宗教改革'),
    ('evt.famine', 'Famine', '饥荒', 'evt.disaster', 'Famine (E4: with a recorded effect)', '饥荒（E4：须有记录的影响）'),
    ('evt.epidemic', 'Epidemic', '瘟疫', 'evt.disaster', 'Epidemic (E4: with a recorded effect)', '瘟疫（E4：须有记录的影响）'),
    ('evt.natural_disaster', 'Natural disaster', '自然灾害', 'evt.disaster', 'Earthquake, flood, eruption (E4: with a recorded effect)', '地震、洪水、火山喷发（E4：须有记录的影响）'),
]
for tid, en, zh in FAMILIES:
    d.add_term('event_types', id=tid, en=en, zh=zh, level='family', source='enwiki')
for tid, en, zh, parent, nen, nzh in TYPES:
    d.add_term('event_types', id=tid, en=en, zh=zh, parent=parent, level='type', note_en=nen, note_zh=nzh, source='enwiki')

# 3. enum labels
ENUMS = [('event_role', 'party', 'Party', '参与方'), ('event_role', 'affected', 'Affected', '受影响方'),
         ('event_marks', 'start', 'Marks the start', '标志开始'), ('event_marks', 'end', 'Marks the end', '标志终结'),
         ('event_marks', 'phase', 'Marks a phase boundary', '标志阶段分界'),
         ('vocab_level', 'type', 'Type', '类型')]
have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
for field, value, en, zh in ENUMS:
    if (field, value) not in have:
        n = 1 + max([int(e['sort']) for e in d.t['vocab/enums'] if e['field'] == field and e['sort']], default=0)
        d.t['vocab/enums'].append({'field': field, 'value': value, 'en': en, 'zh': zh, 'sort': str(n)})
        d._note('add_enum', f'{field}.{value}', f'{en} / {zh}')
d._touch('vocab/enums')

# 4. pilot: Kingdom of England (P00487), S76 §5
d.add_term('places', id='place.battle_sussex', en='Battle', zh='巴特尔', modern_en='Battle, East Sussex', modern_zh='东萨塞克斯郡巴特尔',
           country='GBR', note_en='Site of the Battle of Hastings (1066)', note_zh='黑斯廷斯战役战场', source='enwiki')
d.add_term('places', id='place.runnymede', en='Runnymede', zh='兰尼米德', modern_en='Runnymede, Surrey', modern_zh='萨里郡兰尼米德',
           country='GBR', note_en='Where King John sealed Magna Carta (1215)', note_zh='约翰王于此加盖大宪章印玺（1215年）', source='enwiki')

E = 'P00487'
d.add_event(name_en='Battle of Hastings', name_zh='黑斯廷斯战役', type='evt.battle', start=1066, start_month=10, start_day=14,
            place_id='place.battle_sussex', source='enwiki',
            note_en='William, Duke of Normandy, defeated and killed King Harold II; William was crowned at Westminster on Christmas '
                    'Day 1066, and Norman rule replaced the Anglo-Saxon monarchy.',
            note_zh='诺曼底公爵威廉击败并杀死国王哈罗德二世；威廉于1066年圣诞节在威斯敏斯特加冕，诺曼统治取代盎格鲁-撒克逊王权。',
            links=[('P00235', 'party', 'end'), (E, 'party', 'start')])
d.add_event(name_en='Magna Carta', name_zh='大宪章', type='evt.constitution', start=1215, start_month=6, start_day=15,
            place_id='place.runnymede', source='enwiki',
            note_en='King John sealed the charter under pressure from rebel barons; annulled within months, it was reissued in 1216, '
                    '1217 and 1225 and became a foundation of English law limiting royal power.',
            note_zh='约翰王迫于叛乱贵族压力加盖印玺；数月后即被废止，1216、1217、1225年重新颁布，成为英格兰限制王权之法律基石。',
            links=[(E, 'party')])
d.add_event(name_en="Hundred Years' War", name_zh='百年战争', type='evt.war', start=1337, end=1453, source='enwiki',
            note_en="Wars between the English and French crowns over the English kings' lands in France and their claim to the French "
                    'throne; England lost all its continental possessions except Calais (lost in 1558).',
            note_zh='英法两国王室之间的战争，起因于英王在法领地及其对法国王位的主张；英格兰最终失去除加来（1558年失守）以外的全部大陆领地。',
            links=[(E, 'party'), ('P00339', 'party')])
d.add_event(name_en='Black Death in England', name_zh='英格兰黑死病', type='evt.epidemic', start=1348, end=1349, source='enwiki',
            note_en='The plague reached England in 1348 and killed a large share of the population by the end of 1349 (estimates vary '
                    'widely); the labour shortage that followed led to the Ordinance and Statute of Labourers.',
            note_zh='瘟疫于1348年传入英格兰，至1349年底造成大量人口死亡（各家估计差异甚大）；随之而来的劳力短缺促成《劳工条例》与《劳工法令》。',
            links=[(E, 'affected')])
d.add_event(name_en='Wars of the Roses', name_zh='玫瑰战争', type='evt.civil_war', start=1455, end=1487, source='enwiki',
            note_en='Civil wars between the houses of Lancaster and York for the English throne; ended by Henry Tudor\'s victory at '
                    'Bosworth (1485) and the Battle of Stoke Field (1487), which established the Tudor dynasty.',
            note_zh='兰开斯特家族与约克家族争夺英格兰王位的内战；以亨利·都铎在博斯沃思（1485年）及斯托克战役（1487年）的胜利告终，都铎王朝由此确立。',
            links=[(E, 'party')])
d.add_event(name_en='Act of Supremacy 1534', name_zh='1534年至尊法案', type='evt.religious', start=1534, source='enwiki',
            note_en='Parliament recognised Henry VIII as Supreme Head of the Church of England, ending papal authority in England; '
                    'the start of the English Reformation.',
            note_zh='议会确认亨利八世为英格兰教会最高首脑，终止教皇在英格兰的权威；英格兰宗教改革由此开始。',
            links=[(E, 'party')])
d.add_event(name_en='Spanish Armada', name_zh='西班牙无敌舰队', type='evt.invasion', start=1588, source='enwiki',
            note_en="Philip II's fleet sailed to escort an invasion army from the Spanish Netherlands; it was defeated off Gravelines "
                    'and scattered by storms, and the invasion was abandoned.',
            note_zh='腓力二世派舰队护送西属尼德兰的入侵军渡海；舰队在格拉沃利讷外海战败并遭风暴吹散，入侵计划放弃。',
            links=[(E, 'party'), ('P00579', 'party')])
d.add_event(name_en='English Civil War', name_zh='英国内战', type='evt.civil_war', start=1642, end=1651, source='enwiki',
            note_en='Wars between Royalists and Parliamentarians; Charles I was tried and executed (January 1649), the monarchy and the '
                    'House of Lords were abolished and the Commonwealth was proclaimed.',
            note_zh='保王党与议会派之间的战争；查理一世受审并被处决（1649年1月），君主制与上议院被废除，共和国宣告成立。',
            links=[(E, 'party', 'end'), ('P01429', 'party', 'start')])
d.add_event(name_en='Stuart Restoration', name_zh='斯图亚特王朝复辟', type='evt.restoration', start=1660, start_month=5, start_day=29,
            source='enwiki',
            note_en='The Convention Parliament invited Charles II to return; he entered London on 29 May 1660, and the monarchy, the '
                    'House of Lords and the Church of England were restored.',
            note_zh='非常议会迎请查理二世回国；他于1660年5月29日进入伦敦，君主制、上议院与英格兰教会随之恢复。',
            links=[(E, 'party', 'start'), ('P01429', 'affected', 'end')])
d.add_event(name_en='Glorious Revolution', name_zh='光荣革命', type='evt.revolution', start=1688, end=1689, source='enwiki',
            note_en='William of Orange landed with a Dutch army and James II fled; Parliament offered the crown to William III and '
                    'Mary II jointly and passed the Bill of Rights (1689).',
            note_zh='奥兰治的威廉率荷兰军队登陆，詹姆斯二世出逃；议会将王位共同授予威廉三世与玛丽二世，并通过《权利法案》（1689年）。',
            links=[(E, 'party'), ('P00812', 'party')])
d.add_event(name_en='Acts of Union 1707', name_zh='1707年联合法令', type='evt.unification', start=1707, start_month=5, start_day=1,
            source='enwiki',
            note_en='Acts of the Parliaments of England and Scotland united the two kingdoms as the Kingdom of Great Britain from '
                    '1 May 1707, with a single Parliament at Westminster.',
            note_zh='英格兰与苏格兰两国议会通过法令，自1707年5月1日起将两王国合并为大不列颠王国，设统一的威斯敏斯特议会。',
            links=[(E, 'party', 'end'), ('P00341', 'party', 'end'), ('P00859', 'affected', 'start')])

d.save()
