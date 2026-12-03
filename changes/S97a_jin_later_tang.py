"""S97a — Former Jin (P00368) and Later Tang (P00395) under R1 v1.19: one polity or two? PROPOSED 2026-11-09 (S97 open question Q1,
test requested by Xuhui). Report notes/sessions/2026-11-09-S97a-jin-later-tang.md. Runs after S97 (applied 2026-11-09).

Switch (recommendation first; both tested, see the report):
  D1  'a' merge: Later Tang P00395 absorbs Former Jin P00368 (ID retired, replaced_by P00395). One span 883–937 under the Li house
          of the Shatuo. In 923 Li Cunxu, Prince of Jin, took the imperial title and the state name Tang; under standards v1.19
          (R1, elevations of title) that splits a polity only with (a) a new state form, (b) a formal union of two polities, or
          (c) a new constitution or fundamental law. None applies: monarchy before and after; same house, army and Hedong core;
          the conquest of Later Liang (923) is growth by conquest, not a union of two polities into a new state. Same treatment
          as Wu (king 919, emperor 927), Former Shu (prince 903, emperor 907), Min (emperor 933), Southern Han (emperor 917) in S97.
          Label by §8 (two-thirds rule): official name Jin 896–923 (27 of 54 years, 50%), Tang 923–937 (26%), no state name
          883–896 (Hedong Circuit); no name reaches two-thirds, so the latest name applies: "Later Tang" (conventional form).
          The ID of the label and of the Wikidata item (Later Tang) is kept.
    | 'b' keep two polities (the Five Dynasties convention: the 923 proclamation set up a full imperial court and restored the Tang
          ancestral temples, which historiography treats as a new dynasty); both span notes record the S97a decision.

Run from the repo root:  python changes/S97a_jin_later_tang.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

MERGE = os.environ.get('S97a_D1', 'a') == 'a'
d = Data('.', session='S97a')
JIN, LT = 'P00368', 'P00395'
SRC = 'enwiki;britannica'

if not MERGE:
    for pid, en, zh in ((JIN, ' Kept separate from Later Tang (P00395) in S97a (D1 b): the 923 proclamation is treated as a new dynasty, as in the Five Dynasties convention.',
                         '于S97a中与后唐（P00395）分立（D1 b）：依五代之通例，以923年称帝为新朝。'),
                        (LT, ' Kept separate from Former Jin (P00368) in S97a (D1 b): the 923 proclamation is treated as a new dynasty, as in the Five Dynasties convention.',
                         '于S97a中与前晋（P00368）分立（D1 b）：依五代之通例，以923年称帝为新朝。')):
        sp = d.spans(pid)[0]
        ne = sp['note_en'].replace(' see the S97 report (open question).', '').replace('; see the S97 report (open question)', '')
        nz = sp['note_zh'].replace('；见S97报告（待议）', '')
        d.set_span(pid, 1, note_en=ne + en, note_zh=nz + zh, source=SRC)
    d.save()
    sys.exit()

# ------------------------------------------------------------------ 1. merge
prim = {(r['attribute'], r['value_id'], r['role'], r['start']): r['is_primary']
        for r in d.t['polity_attributes'] if r['polity_id'] == JIN}
jin_phases = [p['phase_id'] for p in sorted(d.phases(JIN), key=lambda p: int(p['start']))]
d.merge(LT, JIN, source=SRC,
        reason_en='R1 v1.19: the 923 imperial title and the state name Tang came without a new state form, a formal union or a new fundamental law; same Li house of the Shatuo, army and Hedong core (S97a D1 a)',
        reason_zh='R1 v1.19：923年称帝、国号唐，既无国体变更，亦无正式合并或新根本法；同为沙陀李氏，军队与河东根基不变（S97a D1 a）')
d.join_spans(LT, source=SRC, reason='Former Jin and Later Tang are one polity (S97a D1 a)')
ph = sorted(d.phases(LT), key=lambda p: int(p['start']))
for p in ph:                                   # join_spans tiles phases the old way (next starts the year after): restore the shared year
    if p['start'] == '924':
        d.set_phase(p['phase_id'], start='923', source=SRC, reason='shared phase boundary year (standards v1.28 §1a)')
ph = sorted(d.phases(LT), key=lambda p: int(p['start']))
assert [(p['start'], p['end']) for p in ph] == [('883', '908'), ('908', '923'), ('923', '937')], [(p['start'], p['end']) for p in ph]

# ------------------------------------------------------------------ 2. span, polity, names
d.set_span(LT, 1, certainty='probable', source=SRC,
           note_en=('One polity under the Li house of the Shatuo from 883 to 937 (S97a D1 a): Former Jin and Later Tang. '
                    'The start follows I1 (de facto independence; S97 D1 a): from Li Keyong\'s appointment as military governor of Hedong after he retook '
                    'Chang\'an from Huang Chao (883); the court\'s campaign against him failed (890). Britannica, the independent source read, gives only the '
                    'conventional dates, so the I1 year rests on enwiki and its sources (the Zizhi tongjian) and its certainty is probable. Nominal start 896 '
                    '(created Prince of Jin, 1 January 896). Li Cunxu refused to recognise Later Liang and kept the Tang era name; in 923 he proclaimed the Tang '
                    'dynasty at Weizhou and conquered Later Liang. Under R1 v1.19 the new title and state name do not start a new polity: monarchy before and '
                    'after, the same house, army and Hedong core, and no new fundamental law. Ends with the fall of Luoyang to Shi Jingtang and the Liao '
                    '(11 January 937), when Li Congke burned himself. Label by §8: no official name covers two-thirds of the years (Jin 896–923, Tang 923–937), '
                    'so the latest, in its conventional form "Later Tang". Evidence tier A (I4 v1.24): contemporary records throughout.'),
           note_zh=('沙陀李氏一政权，883—937年（S97a D1 a）：前晋与后唐。起始依I1（事实独立；S97 D1 a）：自李克用逐黄巢、收复长安后受任河东节度使（883年）起；'
                    '朝廷讨伐失败（890年）。所读独立来源（大英百科）仅载通行年份，I1年份据英文维基及其所本（《资治通鉴》），故确定性为“可能”。名义起始896年（896年1月1日封晋王）。'
                    '李存勖不奉后梁正朔，沿用唐年号；923年于魏州称帝建唐，同年灭后梁。依R1 v1.19，新尊号与国号不另立政权：前后皆君主制，同一家族、军队与河东根基，亦无新根本法。'
                    '以石敬瑭与辽军攻陷洛阳、李从珂自焚（937年1月11日）为终。依§8定名：无一正式国号满三分之二年份（晋896—923年，唐923—937年），故取最后者之通称“后唐”。'
                    '证据等级A（I4 v1.24）：全期有同时代记载。'))
d.set_polity(LT, founder_en='Li Keyong', founder_zh='李克用', source=SRC)
d.add_name(LT, 'alternative', 'Former Jin', '前晋', start='883', end='923', source='enwiki',
           note_en='Historiographic name of the state before 923 (enwiki "Jin (Later Tang precursor)"); a separate polity P00368 until S97a',
           note_zh='923年以前之史家称谓（英文维基“Jin (Later Tang precursor)”）；S97a以前为独立政权P00368')

# ------------------------------------------------------------------ 3. attributes: join the rows that now touch at 923
rows = [r for r in d.t['polity_attributes'] if r['polity_id'] == LT]
for a in [r for r in rows if r['start'] == '883' and r['end'] == '923']:
    b = next((r for r in rows if (r['attribute'], r['value_id'], r['role']) == (a['attribute'], a['value_id'], a['role']) and r['start'] == '923'), None)
    if b is None:
        continue
    end_b, prim_b = b['end'], b['is_primary']
    d.delete_attribute(LT, b['attribute'], b['value_id'], b['role'], '923', reason='joined with the 883–923 row (S97a merge)', source=SRC)
    d.set_attribute(LT, a['attribute'], a['value_id'], a['role'], '883', end=end_b,
                    is_primary=prim.get((a['attribute'], a['value_id'], a['role'], '883'), prim_b), source=SRC, reason='S97a merge: 883–937')
for r in [r for r in d.t['polity_attributes'] if r['polity_id'] == LT]:
    k = (r['attribute'], r['value_id'], r['role'], r['start'])
    if k in prim and r['end'] in ('923',) and r['is_primary'] != prim[k]:
        d.set_attribute(LT, *k, is_primary=prim[k], source=SRC, reason='S97a merge: primary flag kept from Former Jin')

d.set_attribute(LT, 'capital', 'place.luoyang_luoyang', 'seat', '923', is_primary='false', source=SRC,
                reason='one primary capital (V8): Taiyuan (Jinyang), the seat for 40 of the 54 years; Luoyang 923–937 stays a dated seat')
# Later Liang no longer precedes the merged polity (V18): it was conquered by it in 923
r = next(x for x in d.t['relations'] if (x['from_id'], x['to_id'], x['type']) == ('P00379', LT, 'succeeded_by'))
d.delete_relation('P00379', LT, 'succeeded_by', r['start'], reason='Later Tang now starts in 883 (S97a merge); recorded as merged_into 923', source=SRC)
d.add_relation('P00379', LT, 'merged_into', start='923', source=SRC, note_en='Conquered by Later Tang (923)', note_zh='为后唐所灭（923年）')

# ------------------------------------------------------------------ 4. phases, events, crosswalk, ratings
p1, p2, p3 = (p['phase_id'] for p in ph)
d.set_phase(p2, name_en='Li Cunxu as Prince of Jin', name_zh='李存勖为晋王时期', source=SRC, reason='S97a merge')
d.set_phase(p3, name_en='Emperors of Later Tang', name_zh='后唐诸帝', source=SRC, reason='S97a merge',
            note_en=('From Li Cunxu\'s proclamation of the Tang dynasty at Weizhou (923): the conquest of Later Liang (923) and Former Shu (925), '
                     'the Xingjiao Gate mutiny (926), Li Siyuan\'s reign (926–933), and the succession wars ending with Shi Jingtang\'s revolt (936–937).'),
            note_zh='自李存勖于魏州称帝建唐（923年）起：灭后梁（923年）与前蜀（925年），兴教门之变（926年），李嗣源在位（926—933年），终于继位之争与石敬瑭之叛（936—937年）。')
d.link_event('E00453', LT, 'party', 'phase', source=SRC)            # the proclamation now marks a phase, not the start
for r in [x for x in d.t['crosswalk_cliopatria'] if x['polity_id'] == LT]:
    if r['cliopatria_name'] == 'Former Jin':
        d.set_crosswalk(LT, 'Former Jin', relation='contains', wikidata=r['wikidata'], source='cliopatria',
                        note_en='Snapshot 922–925 (and Cliopatria\'s "Later Jin" polygon of 911–921, also Li Cunxu\'s Jin): the state before 923',
                        note_zh='快照922—925年（Cliopatria 911—921年之“后晋”多边形亦为李存勖之晋）：923年以前之国')
    elif r['cliopatria_name'] == 'Later Tang':
        d.set_crosswalk(LT, 'Later Tang', relation='contains', wikidata=r['wikidata'], source='cliopatria',
                        note_en='Snapshot 926–935: the state from 923', note_zh='快照926—935年：923年以后之国')
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
for sid in (p1, p2, p3):                     # Duration is the age at the phase end, now counted from 883
    old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
    keep = {k: old[k] for k in DIMS}
    keep.update({f'{k}_why_{l}': old[f'{k}_why_{l}'] for k in DIMS for l in ('en', 'zh')})
    if old['note_en']:
        keep['note_en'], keep['note_zh'] = old['note_en'], old['note_zh']
    d.set_rating(sid, source=SRC, rated_on=old['rated_on'], **keep)
print('S97a: phases', [(p['phase_id'], p['start'], p['end'], p['name_en']) for p in sorted(d.phases(LT), key=lambda p: int(p['start']))],
      'from', jin_phases)
d.save()
