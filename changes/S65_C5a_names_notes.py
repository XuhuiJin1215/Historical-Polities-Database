"""S65 — 2.14 close, C5 part A: the concrete names-and-notes items (proposed).

C5 is split like C2: part A (this script) settles the concrete items carried into C5 by S54–S64a; the name-calibration
rules are set out as options in the S65 report, and the renaming pass itself (C5b) follows Xuhui's decisions there.
One switch per decision, each set to the recommendation.

Run from the repo root:  python changes/S65_C5a_names_notes.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

D1_KEDAH = 'note'        # 'note' = no span after 1821 (I2 T1 fails 1842–1909), reason in the note; 'span' = restored span 1842–1909
D2_SHILLUK = 'row'       # 'row' = Nyikang's row starts with the span (c. 1490, disputed); 'span1537' = span starts c. 1537 with the list
D3_TITLES = 'split'      # 'split' = Ivan IV and Peter I get one row per title (A.2); 'keep'
D4_RSFSR = 'official'    # 'official' = label the official 1918–1922 name; 'soviet_russia' = historiographic label; 'keep'
D5_PREMIER = 'split'     # 'split' = Premier rows for Niue 1974–2024 and the Cook Islands 1973–1981; 'keep'

d = Data('.', session='S65')
W = 'enwiki'
if D1_KEDAH in ('note', 'span'):
    d.add_source('sharom1971', 'Sharom Ahmat, "Kedah–Siam Relations, 1821–1905", Journal of the Siam Society 59 (1971)',
                 'https://thesiamsociety.org/wp-content/uploads/1971/03/JSS_059_1g_SharomAhmat_KedahSiamRelations.pdf',
                 '2026-11-07')

# ---------------------------------------------------------------- D1 Kedah after 1821 (S64a open question 1)
KED = 'P00175'
OLD_TAIL_EN = 'Tributary to Siam with its own sultans (Rus model, S30); ends with the Siamese invasion (1821).'
OLD_TAIL_ZH = '向暹罗纳贡而自有苏丹（罗斯模式，S30）；1821年暹罗入侵而止。'
NOTE_ADD_EN = (
    'Tributary to Siam with its own sultans (Rus model, S30), and it dealt directly with the British in Penang (1786 lease; '
    'treaties of 1791 and 1800); ends with the Siamese invasion (1821). The sultan was restored in 1842 under Siamese '
    'suzerainty, with Perlis and Kubang Pasu detached, until the Anglo-Siamese Treaty (1909) transferred Siam\'s rights to '
    'Britain. That period is not a restored span (I2 v1.22, T1 and T3): Britain had recognised Siam\'s claims in the Burney '
    'Treaty (1826); Siamese commissioners settled the 1868 treaty with the Straits Settlements on Kedah\'s behalf without the '
    'sultan; Bangkok chose the sultans (1843, 1854, the 1879 regency, 1882) and sanctioned senior appointments; from the 1890s '
    'Kedah was administered as Monthon Saiburi with the sultan as Siamese commissioner; the 1905 loan brought a '
    'Siamese-appointed financial adviser (Sharom Ahmat, JSS 59, 1971). Kedah kept its own revenues and administration, which '
    'is why the Rus model applied before 1821, but its foreign relations were decided in Bangkok.')
NOTE_ADD_ZH = (
    '向暹罗纳贡而自有苏丹（罗斯模式，S30），并直接与槟城英国人交涉（1786年租借；1791、1800年条约）；1821年暹罗入侵而止。'
    '1842年苏丹在暹罗宗主权下复位，玻璃市与古邦巴素被分出，至1909年《英暹条约》将暹罗权利移交英国。此期不另立复国时段'
    '（I2 v1.22，T1、T3）：英国已于《伯尼条约》（1826年）承认暹罗之主张；1868年与海峡殖民地之条约由暹罗专员代吉打议定，苏丹未与；'
    '曼谷择立苏丹（1843、1854年，1879年摄政，1882年）并核准高级任命；1890年代起吉打作为赛武里省（Monthon Saiburi）治理，苏丹为暹罗专员；'
    '1905年借款后设暹罗委派之财政顾问（Sharom Ahmat，《暹罗学会学报》第59卷，1971年）。吉打保有自身税收与行政，故1821年前适用罗斯模式，'
    '然其对外关系由曼谷决定。')

def kedah_note(add_en, add_zh):
    s = d.spans(KED)[0]
    assert OLD_TAIL_EN in s['note_en'] and OLD_TAIL_ZH in s['note_zh']
    return s['note_en'].replace(OLD_TAIL_EN, add_en), s['note_zh'].replace(OLD_TAIL_ZH, add_zh)

if D1_KEDAH == 'note':
    en, zh = kedah_note(NOTE_ADD_EN, NOTE_ADD_ZH)
    d.set_span(KED, 1, source='sharom1971', note_en=en, note_zh=zh)
elif D1_KEDAH == 'span':
    en, zh = kedah_note(OLD_TAIL_EN + ' Restored 1842 under Siamese suzerainty (span 2).', OLD_TAIL_ZH + '1842年在暹罗宗主权下复位（第2时段）。')
    d.set_span(KED, 1, source='sharom1971', note_en=en, note_zh=zh)
    d.add_span(KED, start=1842, end=1909, source='sharom1971', certainty='disputed',
               phase={'name_en': 'Restored sultanate under Siamese suzerainty', 'name_zh': '暹罗宗主权下复位之苏丹国'},
               note_en='After a gap (1821–1842: Siamese occupation), Ahmad Tajuddin Halim Shah II restored by Siam (1842), Perlis and Kubang Pasu detached; tributary with its own '
                       'sultans and revenues (Rus model, S30), counted as continuing although Siam settled its treaties (1868) and chose '
                       'its sultans; ends with the Anglo-Siamese Treaty (1909), which transferred Siam\'s rights to Britain (§3.3).',
               note_zh='经中断（1821—1842年：暹罗占领）后，1842年暹罗使艾哈迈德·塔朱丁·哈利姆沙二世复位，分出玻璃市与古邦巴素；纳贡而自有苏丹与税收（罗斯模式，S30），'
                       '虽暹罗代订条约（1868年）并择立苏丹，仍视为延续；1909年《英暹条约》将暹罗权利移交英国而止（§3.3）。')
    for name_en, name_zh, a, b in [('Ahmad Tajuddin Halim Shah II', '艾哈迈德·塔朱丁·哈利姆沙二世', 1842, 1843),
                                   ('Zainal Rashid Al-Mu\'adzam Shah I', '再纳·拉希德·穆阿占沙一世', 1843, 1854),
                                   ('Ahmad Tajuddin Mukarram Shah', '艾哈迈德·塔朱丁·穆卡拉姆沙', 1854, 1879),
                                   ('Zainal Rashid Mu\'adzam Shah II', '再纳·拉希德·穆阿占沙二世', 1879, 1881),
                                   ('Abdul Hamid Halim Shah', '阿卜杜勒·哈米德·哈利姆沙', 1881, 1909)]:
        d.add_ruler(KED, role='monarch', title_id='title.sultan', name_en=name_en, name_zh=name_zh, start=a, end=b, source=W,
                    reason='S65 D1 alternative: restored span; reign years from the enwiki list, to verify')

# ---------------------------------------------------------------- D2 Shilluk first ruler row (S64 open question 4)
SHI = 'P00752'
nyi = next(r for r in d.rulers(SHI) if r['name_en'] == 'Nyikango Okwä')
if D2_SHILLUK == 'row':
    d.set_ruler(nyi['ruler_id'], start=1490, start_precision='circa', certainty='disputed', source=W,
                note_en='Nyikang, the founder (span start). The list\'s reckoning gives 1537–1567; enwiki dates him to the second '
                        'half of the 15th century and his move north to c. 1550. Reign years before the 19th century are reckoned '
                        'from generations.',
                note_zh='尼康，开国者（时段起点）。本王表推算为1537—1567年；英文维基定其于15世纪下半叶，北迁约在1550年。19世纪前之在位年份系按世代推算。',
                reason='first ruler aligned with the span start (S65 D2)')
elif D2_SHILLUK == 'span1537':
    d.set_span(SHI, 1, start=1537, start_precision='circa', certainty='disputed', source=W,
               note_en='Founded by Nyikang, semi-legendary, dated here by the king list (c. 1537; enwiki: second half of the 15th '
                       'century, move north c. 1550). Traditional (nominal) start: c. 1490. Conquered by the Turco-Egyptians (1861). '
                       'Evidence tier B (I4 v1.24): first contemporary record 18th century (first European reports; Turco-Egyptian '
                       'expeditions from 1839).',
               note_zh='半传说人物尼康所建，此处依王表定于约1537年（英文维基：15世纪下半叶，北迁约1550年）。传统（名义）起始：约1490年。'
                       '1861年为土耳其-埃及所灭。证据等级B（I4 v1.24）：最早同时代记载为18世纪（欧洲人最早记述；1839年起土耳其-埃及远征）。')
    d.set_ruler(nyi['ruler_id'], start_precision='circa', certainty='disputed', source=W, reason='S65 D2 alternative')

# ---------------------------------------------------------------- D3 one row per title (A.2; S60 open question 2)
def split_title(rid, year, new_title, why):
    r = next(r for r in d.t['rulers'] if r['ruler_id'] == rid)
    end = r['end']
    d.set_ruler(rid, end=year, source=W, reason=why)
    extra = {k: r[k] for k in ('alt_name_en', 'alt_name_zh', 'end_precision', 'certainty') if r[k]}
    d.add_ruler(r['polity_id'], role=r['role'], title_id=new_title, name_en=r['name_en'], name_zh=r['name_zh'],
                start=year, end=end, source=W, reason=why, **extra)

if D3_TITLES == 'split':
    split_title('R009974', 1547, 'title.tsar', 'Ivan IV crowned Tsar of All Russia (16 January 1547); one row per title (A.2)')
    split_title('R015414', 1721, 'title.emperor', 'Peter I proclaimed Emperor of All Russia (2 November 1721); one row per title (A.2)')

# ---------------------------------------------------------------- D4 RSFSR label (S55)
RS = 'P01068'
if D4_RSFSR == 'official':
    d.set_polity(RS, name_en='Russian Socialist Federative Soviet Republic', name_zh='俄罗斯社会主义联邦苏维埃共和国', source=W)
    d.add_name(RS, 'alternative', 'Russian Soviet Federative Socialist Republic', '俄罗斯苏维埃联邦社会主义共和国', source=W,
               note_en='Word order of the 1937 constitution, used for the member republic of the USSR; common in English for the whole period',
               note_zh='1937年宪法之词序，用于苏联加盟共和国时期；英文常以之泛指全期')
elif D4_RSFSR == 'soviet_russia':
    d.t['polity_names'] = [n for n in d.t['polity_names'] if not (n['polity_id'] == RS and n['name_en'] == 'Soviet Russia')]
    d._touch('polity_names'); d._note('delete_row', RS, 'polity_names: historiographic Soviet Russia (now the label)', W)
    d.set_polity(RS, name_en='Soviet Russia', name_zh='苏维埃俄国', source=W)
    d.add_name(RS, 'alternative', 'Russian Soviet Federative Socialist Republic', '俄罗斯苏维埃联邦社会主义共和国', source=W,
               note_en='Word order of the 1937 constitution', note_zh='1937年宪法之词序')

# ---------------------------------------------------------------- D5 Premier → Prime Minister (Niue 2024, Cook Islands 1981)
def premier_until(pid, year, why):
    for r in sorted(d.rulers(pid), key=lambda r: int(r['start'])):
        if r['title_id'] != 'title.prime_minister' or int(r['start']) >= year:
            continue
        if r['end'] and int(r['end']) <= year:
            d.set_ruler(r['ruler_id'], title_id='title.premier', source=W, reason=why)
        else:
            split_title(r['ruler_id'], year, 'title.prime_minister', why)
            d.set_ruler(r['ruler_id'], title_id='title.premier', source=W, reason=why)

if D5_PREMIER == 'split':
    premier_until('P01247', 2024, 'Niue: title Premier until the constitutional amendment signed on 3 September 2024 after the referendum of 31 August')
    ck = next(p['polity_id'] for p in d.t['polities'] if p['name_en'] == 'Cook Islands')
    premier_until(ck, 1981, 'Cook Islands: title Premier until the Constitution Amendment (No. 9) Act 1980–81 (assented 5 June 1981)')

d.save()
print('S65 done:', 'Kedah spans', [(s['start'], s['end']) for s in d.spans(KED)], '| RSFSR label', d.label(RS))
