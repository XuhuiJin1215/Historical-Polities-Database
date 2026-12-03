"""S99a — Kara Del (P00678): three gaps for the Turpan occupations of Hami (S99 Q2).
APPLIED 2026-11-09 (Xuhui: option (a), one polity with three gaps). Report notes/sessions/2026-11-09-S99a-kara-del-gaps.md.

Xu Jin's Pingfan shimo (the account of the official who led the 1495 expedition) and the Ming shi ch. 329 show three
occupations of the city of Hami by Turpan, during which no Kara Del government held any of its territory (the court and the
people who fled were lodged at Kuyu and other places inside the Ming frontier): 1473–1482, 1488–1491 and 1493–1497. Under
§3.3a these are gaps. Xuhui chose to keep one polity across them (S99 Q2 (a)): the Ming treated Hami as one guard throughout,
and the leaders who returned (Qanšin 1482, Engke Bolad 1491, Šamba 1492/1497) restored the same state and title; Qanšin's
lack of royal descent is recorded in the note as the exception to §3.3 criterion 1.

Run from the repo root:  python changes/S99a_kara_del_gaps.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S99a')
KD, MING, TURPAN = 'P00678', 'P00664', 'P00748'
SRC = 'enwiki;pingfan_ws;mingshi329_ws'
d.add_source('pingfan_ws', 'Xu Jin 許進, Pingfan shimo 平番始末 (c. 1500), vol. 1, Wikisource', 'https://zh.wikisource.org/wiki/平番始末/卷上', '2026-11-09',
             'Contemporary account by the official who led the 1495 Hami expedition: Qanšin made Zhongshun Wang (1484), killed by Ahmad (1488); city and seal returned (1491); Šamba captured (1493); Yalan held Hami with 200 men (1495); the people who fled lodged at Kuyu')
d.add_source('mingshi329_ws', 'Ming shi 明史, ch. 329, Western Regions 1: Hami Guard 哈密衞, Wikisource', 'https://zh.wikisource.org/wiki/明史/卷329', '2026-11-09',
             'Official history: the Hami Guard, the queen mother at Kuyu, the Turpan wars')

# ------------------------------------------------------------------ spans and gaps (§3.3a)
d.add_gap(KD, last_year=1473, resume_year=1482, source=SRC, reason_en='Turpan occupation of Hami; the court in exile at Kuyu inside the Ming frontier (S99a)')
d.add_gap(KD, last_year=1488, resume_year=1491, source=SRC, reason_en='Ahmad Alaq of Turpan held Hami after killing Qanšin (S99a)')
d.add_gap(KD, last_year=1493, resume_year=1497, source=SRC, reason_en='Turpan held Hami after capturing Šamba (S99a)')
T_A = ' Evidence tier A (I4 v1.24): contemporary records throughout.'
T_Az = '证据等级A（I4 v1.24）：全期有同时代记载。'
d.set_span(KD, 1, source=SRC,
           note_en='From c. 1389, when the Chagatayid prince Gunashiri (Unaširi), a Buddhist, broke away from the Northern Yuan after the death of Tögüs Temür and established himself at Hami. His successor Engke Temür accepted a Ming guard (1404–1406) and the title Zhongshun Wang, but the Ming did not govern or tax Hami (nominal, I1). The Oirats occupied it in the 1440s, and the queen mother took refuge at Kuyu in the 1460s. Ends when Sultan Ali of Turpan took Hami and carried off the queen mother and the gold seal (1473); the people who fled were lodged at Kuyu and other places inside the Ming frontier (Xu Jin, Pingfan shimo), so no Kara Del government held any of its territory (§3.3a).' + T_A,
           note_zh='自约1389年信佛之察合台系宗王兀纳失里于脱古思帖木儿死后脱离北元、据哈密自立起。其继承者安克帖木儿接受明朝设卫（1404—1406年）并受封忠顺王，然明朝不治其地、不征其税（名义臣属，I1）。1440年代为瓦剌所占，1460年代王母避居苦峪。以吐鲁番速檀阿力攻取哈密、掳王母与金印（1473年）为终；逃散之众寄居明境苦峪等处（许进《平番始末》），无本国政府据有其任何领土（§3.3a）。' + T_Az)
d.set_span(KD, 2, source=SRC,
           note_en='After a gap (1473–1482: Turpan held Hami; the court and people in exile at Kuyu), Qanšin, a Uyghur commander and the queen mother\'s nephew, retook Hami with Ming backing (1482); the Ming made him Zhongshun Wang (1484). He was not of Gunashiri\'s house (Ahmad called him "of base lineage"), but he restored the same state, guard and title, so Kara Del continues (Xuhui, S99a: one polity across the gaps; an exception to §3.3 criterion 1, recorded here). Ends when Ahmad Alaq of Turpan killed Qanšin and held Hami (1488).',
           note_zh='经中断（1473—1482年：吐鲁番据哈密；朝廷与部众流寓苦峪）后，畏兀儿都督罕慎（王母外甥）得明朝支持收复哈密（1482年），1484年受封忠顺王。其非兀纳失里家族（阿黑麻斥为“贱族”），然恢复同一国家、卫所与封号，故哈密国延续（Xuhui，S99a：跨中断为一政权；§3.3第一条之例外，记于此）。以吐鲁番阿黑麻杀罕慎、据哈密（1488年）为终。')
d.set_span(KD, 3, source=SRC,
           note_en='After a gap (1488–1491: Ahmad Alaq of Turpan held Hami), Ahmad, on the advice of his commander Yalan, returned "the city and the gold seal" (1491), and the Hami leaders under Engke Bolad, Qanšin\'s son, came back; the Ming made Šamba of Gunashiri\'s house Zhongshun Wang (1492). Ends when Ahmad took Hami again and carried off Šamba and the seal (1493).',
           note_zh='经中断（1488—1491年：吐鲁番阿黑麻据哈密）后，阿黑麻从其头目牙兰之议，“以城池、金印来归”（1491年），罕慎之子奄克孛剌等哈密首领复归；1492年明朝封兀纳失里家族之陕巴为忠顺王。以阿黑麻再取哈密、掳陕巴与金印（1493年）为终。')
d.set_span(KD, 4, source=SRC,
           note_en='After a gap (1493–1497: Turpan held Hami; in 1495 Ahmad\'s commander Yalan garrisoned the city with 200 men until Xu Jin\'s raid drove them out), Šamba was restored at Hami (1497). Ends with Mansur Khan\'s conquest of Hami (1513), when King Beyazıt submitted and the region turned to Islam.',
           note_zh='经中断（1493—1497年：吐鲁番据哈密；1495年阿黑麻之头目牙兰率精兵二百守城，为许进袭破）后，陕巴复归哈密（1497年）。以满速儿汗攻取哈密（1513年）、国王拜牙即归降、其地改宗伊斯兰教为终。')

# ------------------------------------------------------------------ phases (§1a; Ph2 c: every span after a gap starts a phase)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = d.rephase(KD, [
    P(1389, 1473, 'Gunashiri\'s house', '兀纳失里家族时期', 'From Gunashiri\'s establishment at Hami (c. 1389): the Ming guard and the title Zhongshun Wang (1404–1406), Oirat occupations (1440s), the pro-Mongol coup (1463) and Qanšin\'s leadership (1472), until Turpan took Hami (1473).',
      '自兀纳失里据哈密（约1389年）起：明朝设卫并封忠顺王（1404—1406年），瓦剌占领（1440年代），亲蒙古派政变（1463年），罕慎主政（1472年），至吐鲁番攻取哈密（1473年）止。'),
    P(1482, 1488, 'Qanšin\'s restoration', '罕慎复国', 'Short phase: the span after the first gap (Ph2 c). From Qanšin\'s recovery of Hami (1482): his investiture as Zhongshun Wang (1484) and his murder by Ahmad Alaq (1488).',
      '短阶段：第一次中断后之段（Ph2 c）。自罕慎收复哈密（1482年）起：受封忠顺王（1484年），为阿黑麻所杀（1488年）。'),
    P(1491, 1493, 'The return of Hami and Šamba', '哈密归还与陕巴', 'Short phase: the span after the second gap (Ph2 c). From Turpan\'s return of the city and seal (1491): Šamba\'s investiture (1492) and his capture by Ahmad (1493).',
      '短阶段：第二次中断后之段（Ph2 c）。自吐鲁番归还城池与金印（1491年）起：陕巴受封（1492年），为阿黑麻所掳（1493年）。'),
    P(1497, 1513, 'Šamba and Beyazıt', '陕巴与拜牙即时期', 'From Šamba\'s restoration at Hami (1497): Beyazıt\'s reign (from 1505), Turpan pressure and Mansur Khan\'s conquest (1513).',
      '自陕巴复归哈密（1497年）起：拜牙即在位（1505年起），吐鲁番进逼，终于满速儿汗攻取哈密（1513年）。')], source=SRC)
assert PH[0] == 'P00678-01', PH

# ------------------------------------------------------------------ rulers (A.7: no rulers listed inside a gap)
R = lambda rid, **f: d.set_ruler(rid, source=SRC, **f)
R('R013705', start=1482, reason='leader from his recovery of Hami (1482); Zhongshun Wang 1484 (Pingfan shimo)')
d.rename_ruler('R013705', source=SRC, reason='S99a', note_en='Uyghur commander (都督), the queen mother\'s nephew; retook Hami with Ming backing (1482); Zhongshun Wang from 1484; killed by Ahmad Alaq of Turpan (1488)',
               note_zh='畏兀儿都督，王母外甥；得明朝支持收复哈密（1482年）；1484年受封忠顺王；为吐鲁番阿黑麻所杀（1488年）')
d.add_ruler(KD, role='monarch', title_id='title.king_wang', name_en='Qanšin', name_zh='罕慎', start=1472, end=1473, source=SRC,
            note_en='Leader of Hami from 1472 until Turpan took the city (1473); led the exiles at Kuyu during the gap', note_zh='1472年起主政哈密，至吐鲁番攻取哈密（1473年）；中断期间统领苦峪流寓之众')
R('R013706', start=1491, reason='led the Hami people back when Turpan returned the city (1491), until Šamba\'s investiture (1492)')
d.delete_ruler('R013708', reason='Engke Bolad\'s second term (1493–1497) falls inside the third gap; no rulers are listed in a gap (§3.3a, A.7); recorded in the note of Šamba\'s second reign', source=SRC)
d.rename_ruler('R013709', source=SRC, reason='S99a', note_en='Restored at Hami (1497); during the Turpan occupation (1493–1497) Engke Bolad led the Hami people in exile',
               note_zh='复归哈密（1497年）；吐鲁番占领期间（1493—1497年）由奄克孛剌统领流寓之哈密部众')
d.rename_ruler('R013707', source=SRC, reason='S99a', note_en='Of Gunashiri\'s house (a nephew of the Prince of Anding), invested by the Ming (1492); captured by Ahmad Alaq (1493)',
               note_zh='兀纳失里家族成员（安定王之侄），明朝所封（1492年）；为阿黑麻所掳（1493年）')
for rid in ('R013707', 'R013709', 'R013710'):
    R(rid, reason='checked against the Pingfan shimo (S99a)')

# ------------------------------------------------------------------ attributes: one row per span (V10)
spans = [(int(s['start']), int(s['end'])) for s in sorted(d.spans(KD), key=lambda s: int(s['start']))]
for r in [r for r in d.attributes(KD) if r['start'] == '1389' and r['end'] == '1513']:
    keep = {k: r[k] for k in ('attribute', 'value_id', 'role', 'certainty', 'note_en', 'note_zh', 'source', 'is_primary')}
    d.delete_attribute(KD, r['attribute'], r['value_id'], r['role'], '1389', reason='split into one row per span (S99a gaps)', source=SRC)
    for k, (s, e) in enumerate(spans):
        d.add_attribute(KD, keep['attribute'], keep['value_id'], keep['role'], start=s, end=e, is_primary=keep['is_primary'] if k == 0 else 'false',
                        certainty=keep['certainty'], note_en=keep['note_en'], note_zh=keep['note_zh'], source=keep['source'])

for r in d.t['polity_names']:            # V10: a name dated across the gaps; leave the dates empty and say so (S98 lesson)
    if r['polity_id'] == KD and r['name_en'] == 'Hami Guard':
        r['start'], r['end'] = '', ''
        r['note_en'] = 'The Ming guard (wei) established in 1406 and kept until 1513, under which the king held the title Zhongshun Wang'
        r['note_zh'] = '1406年明朝所设之卫，存至1513年，国王受封忠顺王'
        d._touch('polity_names'); d._note('set_name', KD, 'Hami Guard: dates 1406–1513 moved into the note (spans with gaps, V10)', SRC)

# ------------------------------------------------------------------ events
d.link_event('E00612', KD, 'party', 'end', source=SRC)                     # Turpan conquest of Hami (1473) ends span 1
for en, zh, typ, s, e, links, nen, nzh in [
        ('Qanšin\'s recovery of Hami', '罕慎收复哈密', 'evt.restoration', 1482, 1482, [(KD, 'party', 'start'), (MING, 'party')],
         'Qanšin, with Ming backing, retook Hami from the Turpan garrison.', '罕慎得明朝支持，自吐鲁番守军手中收复哈密。'),
        ('Ahmad\'s seizure of Hami', '阿黑麻据哈密', 'evt.invasion', 1488, 1488, [(KD, 'party', 'end'), (TURPAN, 'party')],
         'Ahmad Alaq of Turpan lured Qanšin with a marriage offer, killed him and held Hami.', '吐鲁番阿黑麻以结亲为名诱杀罕慎，据有哈密。'),
        ('Return of Hami', '吐鲁番归还哈密', 'evt.treaty', 1491, 1491, [(KD, 'party', 'start'), (TURPAN, 'party'), (MING, 'party')],
         'On his commander Yalan\'s advice Ahmad returned the city and the gold seal to the Ming and the Hami leaders.', '阿黑麻从头目牙兰之议，将城池与金印归还明朝及哈密首领。'),
        ('Capture of Šamba', '陕巴被掳', 'evt.invasion', 1493, 1493, [(KD, 'party', 'end'), (TURPAN, 'party')],
         'Ahmad took Hami again, killed the commander Amulang and carried off King Šamba and the seal.', '阿黑麻再取哈密，杀都督阿木郎，掳国王陕巴与金印。'),
        ('Xu Jin\'s Hami expedition', '许进袭破哈密', 'evt.invasion', 1495, 1497, [(KD, 'party', 'start'), (TURPAN, 'party'), (MING, 'party')],
         'Xu Jin\'s raid drove Yalan\'s garrison from Hami (1495); Turpan sued for peace and Šamba returned to Hami (1497).', '许进袭破哈密，逐牙兰守军（1495年）；吐鲁番求和，陕巴复归哈密（1497年）。')]:
    d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=SRC, links=links)

# ------------------------------------------------------------------ measures and ratings for the new phases
KDN = ('Area and population estimates: the Hami oasis and its pastures (legacy values; no Cliopatria polygon)', '面积与人口估计：哈密绿洲及其牧地（沿用旧值；Cliopatria无多边形）')
for sid, y in ((PH[1], 1485), (PH[2], 1492), (PH[3], 1500)):
    d.set_measure(sid, area_kkm2='10', area_year=y, area_method='estimate', area_source='enwiki', area_certainty='disputed',
                  population_m='0.06', population_year=y, population_method='estimate', population_source='enwiki', population_certainty='disputed',
                  note_en=KDN[0] + '.', note_zh=KDN[1] + '。', source='enwiki')
LE, LZH = 'Limited evidence; ordinary for its region.', '证据有限；本地区一般水平。'
STD = ('C', 'The standard technology of the region.', '本地区通行之技术。')
DIMS = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
def grades(rows):
    f = {}
    for dim, (g, en, zh) in zip(DIMS, rows):
        assert len(en.split()) <= 25 and len(zh) <= 50
        f[dim], f[f'{dim}_why_en'], f[f'{dim}_why_zh'] = g, en, zh
    return f
NEW = {PH[1]: [('C', LE, LZH), ('C', 'Retook Hami from the Turpan garrison with Ming backing (1482).', '得明朝支持，自吐鲁番守军收复哈密（1482年）。'), ('C', LE, LZH), STD,
               ('D', 'A leader of no royal descent, killed by Ahmad Alaq (1488).', '非王族之首领，为阿黑麻所杀（1488年）。'), ('C', LE, LZH)],
       PH[2]: [('C', LE, LZH), ('D', 'Could not hold Hami against Turpan (1493).', '无力守哈密以拒吐鲁番（1493年）。'), ('C', LE, LZH), STD,
               ('D', 'Šamba, installed by the Ming (1492), was carried off a year later.', '明朝所立之陕巴（1492年），一年后即被掳。'), ('C', LE, LZH)],
       PH[3]: [('C', LE, LZH), ('D', 'Under Turpan pressure; conquered by Mansur Khan (1513).', '受吐鲁番进逼，终为满速儿汗所灭（1513年）。'), ('C', 'Limited evidence; Uyghur Buddhist culture.', '证据有限；畏兀儿佛教文化。'), STD,
               ('D', 'Kings installed and restored by the Ming.', '国王由明朝扶立与复立。'), ('C', LE, LZH)]}
for sid in PH:
    if sid in NEW:
        f = grades(NEW[sid])
    else:
        old = next(r for r in d.t['ratings'] if r['scope_id'] == sid)
        f = {k: old[k] for k in DIMS}
        f.update({f'{k}_why_{l}': old[f'{k}_why_{l}'] for k in DIMS for l in ('en', 'zh')})
        if old['note_en']:
            f['note_en'], f['note_zh'] = old['note_en'], old['note_zh']
    d.set_rating(sid, source='enwiki;pingfan_ws', rated_on='2026-11-09', **f)
d.save()
print('S99a: spans', [(s['start'], s['end']) for s in d.spans(KD)], 'phases', PH)
