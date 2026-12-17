"""S539 - P11-1: language roles and the *ruling* rule (S538 D1 a as revised, D2 a, D3 a, D6 a; standards v1.81).

D1 a  The two language rows answer two questions: what language the government used (status `official`) and what the people
      spoke (prevalence bands). `official` = the language the state conducted its administration and law in: its written
      language where it wrote, otherwise (a state without writing) the spoken language of government. A spoken court language
      beside a written language of administration is no status row: it goes into the note of the *ruling* row (Xianbei,
      Xiongnu ...). No new role.
D2 a  The 280 rows of notes/review/s538/lang_official_review.csv:
      - Middle Chinese (93 rows) becomes a prevalence row (predominant; majority in the northern states of non-Han houses, the
        Hexi states, Gaochang and Guiyi); Literary Chinese added as `official` where it was missing (12 polities); the two
        Chouchi states (Di population) lose the row, the spoken share not assessed.
      - "Chinese" (27): prevalence rows (predominant; majority for Wu Sangui's Zhou); Literary Chinese for Qara Khitai and the
        five Hui states, Mandarin (written vernacular) for the Chinese Soviet Republic; dropped where a more specific Chinese
        variety is recorded (the two Taiwan risings, Liu Lichuan, Dacheng) or the population was largely not Chinese-speaking
        (Pingnan Guo, Xingyi, Hezhou, Urumqi).
      - "Arabic" (93 official rows): 92 become Standard Arabic (Classical and Modern); the Qedarites keep Arabic as the
        language of a state without written administration. Spoken Arabic is added as prevalence for the polities ended before
        1950 whose population was Arabic-speaking (41 rows); modern states are left to the Tier A fill.
      - The 67 rows beside Literary Chinese, one by one: Old and Middle Korean, Old Japanese, Nara-Heian Japanese, Central
        Okinawan, Min Nan (Tungning) and Hakka (Lanfang) become prevalence; unwritten court languages (Xianbei, Xiongnu, Jie,
        Di, Qiangic, Tuyuhun; Khitan at Eastern and Later Liao; Tibetan at Xiliangfu; Nuosu at Great Liang) go into the note of
        the *ruling* row; written ones stay (Khitan at Liao, Tangut, Jurchen, Mongol, Manchu, Persian at the Yuan, Japanese from
        1185, Chữ Nôm, Mandarin of the Republic, Arabic at Pingnan Guo). Joseon gains Korean as `official` from 1894.
D3 a  *ruling* only for a ruling house that rules (and constitutional monarchies until the monarch ceased to direct the
      government: a dated cut) or a group to which law or practice confined power; not for city or league republics closed by
      class or status, nor for modern republics, party states and juntas. One-person rule in a pre-modern polity (tyrants,
      warlords, rebel kings) counts as a ruling house; clan oligarchies (gana-sanghas, Tlaxcallan, Mayapan) as ruling lineages.
      The 317 rows of notes/review/s538/ruling_review.csv by the table RULING below: 83 kept, 31 kept as confined groups,
      192 dropped, 11 cut; Norway 1814-1884 and Luxembourg 1839-1868 gain the union kings as their ruling rows. Where a row
      goes, the same group's prevalence is written with a source where one supports a band; modern states whose share needs a
      census reading are left to the Tier A fill (listed in the report).
D6 a  Labels (vocab/enums): "Official language" / 官方语言 etc. by attribute; Ruling (ruling house or ruling group) /
      统治（统治家族或统治集团）. Captions on the Profile tab (site code, not here).
Run from the repo root:  python changes/S539_P11_attributes.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S539'
DRY = '--dry' in sys.argv
d = Data('.', session=SES)
A = d.t['polity_attributes']
LV = {r['id']: r for r in d.t['vocab/languages']}
EV = {r['id']: r for r in d.t['vocab/ethnic_groups']}
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else 2026))
cnt = collections.Counter()
touched = set()        # (pid, attribute) pairs whose primary row is re-chosen
fill = []              # rows left to the Tier A fill: (pid, value, start, end, why)
skipped = []

PROB = ('Band estimated from the literature', '依文献估计')


def setrow(r, *, source, reason, **fields):
    """set_attribute for any column, the key ones included (set_attribute takes `role` as its key argument)."""
    d._need(source, 'set_attribute'); d._check_sources(source)
    ch = []
    for k, v in fields.items():
        assert k in r and k != 'polity_id', k
        v = str(v)
        if r[k] != v:
            ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}'); r[k] = v
    if ch:
        d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f'{d.label(r["polity_id"])}: {r["attribute"]} {r["value_id"]}: ' + '; '.join(ch)
                + f' ({reason})', source)


def rows(pid, att, val=None, role=None):
    return [r for r in A if r['polity_id'] == pid and r['attribute'] == att and (val is None or r['value_id'] == val)
            and (role is None or r['role'] == role)]


def one(pid, att, val, role, start):
    h = [r for r in A if (r['polity_id'], r['attribute'], r['value_id'], r['role'], r['start']) == (pid, att, val, role, str(start))]
    assert len(h) == 1, (pid, att, val, role, start, len(h))
    return h[0]


def yr(r, pid):
    a = min(s for s, _ in SPAN[pid]); b = max(e for _, e in SPAN[pid])
    return (int(r['start']) if r['start'] else a, int(r['end']) if r['end'] else b)


def overlaps(pid, att, val, s, e, roles):
    for r in rows(pid, att, val):
        if r['role'] in roles:
            a, b = yr(r, pid)
            if not (b <= s or a >= e) or (a, b) == (s, e):     # a shared boundary year is no overlap
                return r
    return None


BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']


def to_band(r, band, *, note=None, certainty='probable', source=None, reason):
    """Re-role an official language row as a prevalence row (the row keeps its years and value)."""
    pid = r['polity_id']
    f = {'role': band, 'certainty': certainty}
    if note:
        f['note_en'], f['note_zh'] = note
    setrow(r, source=source or r['source'] or 'enwiki', reason=reason, **f)
    touched.add((pid, r['attribute'])); cnt['lang_to_band'] += 1


def add_band(pid, att, val, band, s, e, *, pct='', year='', note=PROB, certainty='probable', source='enwiki', reason):
    a0 = min(x for x, _ in SPAN[pid]); b0 = max(y for _, y in SPAN[pid])
    s1 = s if s is not None else a0; e1 = e if e is not None else b0
    hit = overlaps(pid, att, val, s1, e1, BANDS)
    if hit:
        skipped.append((pid, att, val, s1, e1, f'prevalence row already stored ({hit["role"]} {hit["start"]}-{hit["end"]})'))
        return None
    f = dict(note_en=note[0], note_zh=note[1])
    if pct:
        f.update(share_pct=pct, share_year=year)
    if certainty:
        f['certainty'] = certainty
    d.add_attribute(pid, att, val, band, source=source, start='' if s is None else s, end='' if e is None else e, **f)
    touched.add((pid, att)); cnt[f'add_{att}_band'] += 1
    return True


# =============================================================== D2: language rows
LC = 'lang.literary_chinese'
CSC = ('Written administration of a Chinese-style court', '汉式朝廷的书面行政')

# --- Middle Chinese (93 rows)
MC_MAJ = {'P00180', 'P00190', 'P00193', 'P00203', 'P00238', 'P00239', 'P00243', 'P00253',   # northern states of non-Han houses
          'P00170', 'P00194', 'P00219', 'P00345'}                                           # Hexi states, Gaochang, Guiyi
MC_DROP = {'P00165', 'P01362'}                                                               # the Chouchi states (Di population)
MC_NOTE = {('', ''): ('Spoken language of the population (Middle Chinese)', '民众的口语（中古汉语）'),
           ('Spoken court language (Late Middle Chinese)', '朝廷口语（晚期中古汉语）'):
               ('Spoken language of the court and the population (Late Middle Chinese)', '朝廷与民众的口语（晚期中古汉语）')}
for r in [r for r in A if r['attribute'] == 'language' and r['role'] == 'official' and r['value_id'] == 'lang.middle_chinese']:
    pid = r['polity_id']
    if not rows(pid, 'language', LC, 'official'):
        d.add_attribute(pid, 'language', LC, 'official', source='enwiki', start=r['start'], end=r['end'], certainty='probable',
                        note_en=CSC[0], note_zh=CSC[1])
        touched.add((pid, 'language')); cnt['lc_added'] += 1
    if pid in MC_DROP:
        d.delete_attribute(pid, 'language', r['value_id'], 'official', r['start'], source=r['source'] or 'enwiki',
                           reason='spoken stage, not the language of administration (standards v1.81 §7.2); the Di population\'s '
                                  'share of Chinese speech not assessed')
        touched.add((pid, 'language')); cnt['lang_deleted'] += 1
        continue
    to_band(r, 'majority' if pid in MC_MAJ else 'predominant', note=MC_NOTE[(r['note_en'], r['note_zh'])],
            reason='spoken stage of Chinese: a prevalence row, not the official language (standards v1.81 §7.2)')

# --- "Chinese" (27 rows)
CH_SPOKEN = ('Spoken Chinese of the population', '民众所说的汉语')
HUI = {'P01552', 'P01561', 'P01562', 'P01563', 'P01565'}
HUI_LC = ('Titles and documents in Literary Chinese; the Hui leaders spoke Chinese', '称号与文书用文言文；回民首领说汉语')
for r in [r for r in A if r['attribute'] == 'language' and r['role'] == 'official' and r['value_id'] == 'lang.chinese']:
    pid, src = r['polity_id'], r['source'] or 'enwiki'
    why = 'the spoken macrolanguage, not the language of administration (standards v1.81 §7.2)'
    if pid == 'P00515':                                              # Qara Khitai: the Chinese of titles, calendar and coins
        d.set_attribute(pid, 'language', 'lang.chinese', 'official', r['start'], source=src, value_id=LC,
                        reason='written Chinese: Literary Chinese (standards v1.81 §7.2)')
        cnt['lang_revalued'] += 1; continue
    if pid == 'P01542':                                              # Chinese Soviet Republic: written vernacular
        d.set_attribute(pid, 'language', 'lang.chinese', 'official', r['start'], source=src, value_id='lang.mandarin',
                        reason='written vernacular Chinese: Mandarin, as for the Republic of China (standards v1.81 §7.2)')
        add_band(pid, 'language', 'lang.chinese', 'predominant', r['start'], r['end'], note=CH_SPOKEN, source=src, reason=why)
        cnt['lang_revalued'] += 1; continue
    if pid in HUI:
        d.add_attribute(pid, 'language', LC, 'official', source=src, start=r['start'], end=r['end'], certainty='probable',
                        note_en=HUI_LC[0], note_zh=HUI_LC[1])
        touched.add((pid, 'language')); cnt['lc_added'] += 1
    if pid in {'P01556', 'P01564', 'P01557', 'P01558', 'P01540', 'P01565', 'P01562', 'P01552'}:
        d.delete_attribute(pid, 'language', 'lang.chinese', 'official', r['start'], source=src,
                           reason=why + ('; a more specific Chinese variety is recorded as prevalence'
                                         if pid in {'P01556', 'P01564', 'P01557', 'P01558'} else
                                         '; the spoken share in a largely non-Chinese population not assessed'))
        touched.add((pid, 'language')); cnt['lang_deleted'] += 1
        continue
    to_band(r, 'majority' if pid == 'P01539' else 'predominant', note=CH_SPOKEN, reason=why)

# --- "Arabic" (93 official rows)
AR_SPOKEN = ('Spoken Arabic of the population', '民众所说的阿拉伯语')
AR_PRED = {'P00155', 'P00195', 'P00686', 'P00721', 'P00813', 'P00818', 'P00846', 'P00881', 'P00889', 'P00967', 'P00983',
           'P01053', 'P01066', 'P01081', 'P01986', 'P01987', 'P01988', 'P01989', 'P01990', 'P01991', 'P01992', 'P01993',
           'P01994', 'P01995', 'P01996', 'P01997'}
AR_MAJ = {'P00162', 'P00824', 'P00882', 'P01100', 'P01414', 'P01964', 'P01985'}
AR_FIRST_ONLY = {'P00888': '1752'}                                  # Kuwait: the 1961- row is left to the Tier A fill
for r in [r for r in A if r['attribute'] == 'language' and r['role'] == 'official' and r['value_id'] == 'lang.arabic']:
    pid = r['polity_id']
    if pid == 'P00069':                                              # the Qedarites: no written administration attested
        d.set_attribute(pid, 'language', 'lang.arabic', 'official', r['start'], source=r['source'] or 'enwiki',
                        note_en='Old Arabic (Dumaitic), the language of a state without written administration; Aramaic in the Persian period',
                        note_zh='古阿拉伯语（杜迈语），无书面行政的国家所用语言；波斯时期用阿拉米语',
                        reason='kept: a state without writing takes its spoken language of government (standards v1.81 §7.2)')
        cnt['lang_kept'] += 1; continue
    d.set_attribute(pid, 'language', 'lang.arabic', 'official', r['start'], source=r['source'] or 'enwiki',
                    value_id='lang.classical_arabic', reason='official Arabic is the written standard (standards v1.81 §7.2)')
    cnt['lang_revalued'] += 1
    if (pid in AR_PRED or pid in AR_MAJ) and AR_FIRST_ONLY.get(pid, r['start']) == r['start']:
        add_band(pid, 'language', 'lang.arabic', 'majority' if pid in AR_MAJ else 'predominant',
                 int(r['start']) if r['start'] else None, int(r['end']) if r['end'] else None, note=AR_SPOKEN,
                 reason='spoken Arabic of an Arabic-speaking population (standards v1.81 §7.1)')
    elif not r['end'] or int(r['end']) >= 1950:
        fill.append((pid, 'language', 'lang.arabic', r['start'], r['end'], 'spoken Arabic share (census)'))

# --- the 67 rows beside Literary Chinese
OK_ = ('Spoken language of the population (Old Korean)', '民众的口语（古朝鲜语）')
MK_ = ('Spoken language of the court and the population (Middle Korean)', '朝廷与民众的口语（中古朝鲜语）')
SPOKEN67 = {   # (pid, value, start): (band, note or None)
    ('P00139', 'lang.old_korean', ''): ('predominant', OK_),
    ('P00141', 'lang.old_korean', ''): ('majority', ('Spoken language of the population (Old Korean); the place of the Goguryeo language is disputed',
                                                     '民众的口语（古朝鲜语）；高句丽语的归属有争议')),
    ('P00143', 'lang.old_korean', ''): ('predominant', OK_),
    ('P00363', 'lang.old_korean', '892'): ('predominant', OK_),
    ('P00375', 'lang.old_korean', '895'): ('predominant', OK_),
    ('P00160', 'lang.old_japanese', '250'): ('predominant', ('Spoken language of the population (Old Japanese)', '民众的口语（上古日语）')),
    ('P00303', 'lang.japanese', '701'): ('predominant', ("The spoken vernacular, written in man'yōgana and later kana for poetry and court literature, not in administration",
                                                        '民众与朝廷的口语，以万叶假名及后来的假名书写诗歌和宫廷文学，未用于行政')),
    ('P00392', 'lang.middle_korean', '918'): ('predominant', MK_),
    ('P00392', 'lang.middle_korean', '1356'): ('predominant', MK_),
    ('P01522', 'lang.middle_korean', '1135'): ('predominant', MK_),
    ('P01523', 'lang.middle_korean', '1270'): ('predominant', MK_),
    ('P00681', 'lang.middle_korean', '1392'): ('predominant', ('Spoken language of the court and the population (Middle Korean); Hangul promulgated in 1446',
                                                               '朝廷与民众的口语（中古朝鲜语）；1446年颁布谚文')),
    ('P00681', 'lang.korean', '1600'): ('predominant', ('Spoken language of the court and the population (Early Modern Korean)',
                                                        '朝廷与民众的口语（近代朝鲜语）')),
    ('P00710', 'lang.central_okinawan', '1355'): ('majority', ('The language of Okinawa and the Shuri court; other Ryukyuan languages in the outer islands',
                                                               '冲绳及首里王府的语言；外岛使用其他琉球语')),
    ('P00826', 'lang.southern_min', '1650'): ('majority', None),
    ('P00897', 'lang.hakka_chinese', '1777'): ('majority', ("Hakka, the language of the kongsi's miners", '客家话，公司矿工的语言')),
}
COURT = {   # unwritten court languages -> the note of the ruling row: (pid, value, start) -> ruling (value, start)
    ('P00164', 'lang.tuyuhun', '284'): ('eth.tuyuhun', '284'), ('P00164', 'lang.tuyuhun', '618'): ('eth.tuyuhun', '618'),
    ('P00167', 'lang.xiongnu', '304'): ('eth.xiongnu', '304'), ('P00172', 'lang.jie', '319'): ('eth.jie', '319'),
    ('P00177', 'lang.xianbei', '337'): ('eth.xianbei', '337'), ('P00185', 'lang.xianbei', '384'): ('eth.xianbei', '384'),
    ('P00186', 'lang.xianbei', '384'): ('eth.xianbei', '384'), ('P00187', 'lang.qiang', '384'): ('eth.qiang', '384'),
    ('P00188', 'lang.xianbei', '385'): ('eth.xianbei', '385'), ('P00188', 'lang.xianbei', '409'): ('eth.xianbei', '409'),
    ('P00189', 'lang.di', '386'): ('eth.di', '386'), ('P00192', 'lang.xianbei', '397'): ('eth.xianbei', '397'),
    ('P00200', 'lang.xiongnu', '397'): ('eth.xiongnu', '397'), ('P00202', 'lang.xiongnu', '407'): ('eth.xiongnu', '407'),
    ('P00563', 'lang.khitan', '1213'): ('eth.khitan', '1213'), ('P01364', 'lang.khitan', '1216'): ('eth.khitan', '1216'),
    ('P01533', 'lang.classical_tibetan', '948'): ('eth.tibetan', '948'), ('P01553', 'lang.nuosu', '1621'): ('eth.yi', '1621'),
}
COURT_LANG = {'lang.classical_tibetan': ('Tibetan', '藏语'), 'lang.nuosu': ('Nuosu (Yi)', '彝语（诺苏话）')}
review67 = [r for r in A if r['attribute'] == 'language' and r['role'] == 'official' and r['value_id'] != LC
            and r['value_id'] not in ('lang.middle_chinese', 'lang.chinese', 'lang.arabic')
            and rows(r['polity_id'], 'language', LC, 'official')]
for r in review67:
    pid, k = r['polity_id'], (r['polity_id'], r['value_id'], r['start'])
    if k in SPOKEN67:
        band, note = SPOKEN67[k]
        to_band(r, band, note=note, reason='spoken language beside a written language of administration: prevalence (standards v1.81 §7.2)')
    elif k in COURT:
        ev, es = COURT[k]
        ru = one(pid, 'ethnic_group', ev, 'ruling', es)
        en_l, zh_l = COURT_LANG.get(r['value_id'], (LV[r['value_id']]['en'], LV[r['value_id']]['zh']))
        add_en, add_zh = f'Court language: {en_l}, not written in administration', f'宫廷语言：{zh_l}，未用于书面行政'
        d.set_attribute(pid, 'ethnic_group', ev, 'ruling', es, source=ru['source'] or 'enwiki',
                        note_en=(ru['note_en'] + '; ' if ru['note_en'] else '') + add_en,
                        note_zh=(ru['note_zh'] + '；' if ru['note_zh'] else '') + add_zh,
                        reason='an unwritten court language is noted on the ruling row (standards v1.81 §7.2)')
        d.delete_attribute(pid, 'language', r['value_id'], 'official', r['start'], source=r['source'] or 'enwiki',
                           reason='unwritten court language beside written Literary Chinese: noted on the ruling row (standards v1.81 §7.2)')
        touched.add((pid, 'language')); cnt['court_noted'] += 1
    else:
        cnt['lang_kept'] += 1          # a written language of administration (Khitan at Liao, Tangut, Japanese from 1185 ...)
setrow(one('P00681', 'language', 'lang.middle_korean', 'predominant', '1392'), source='enwiki', end='1599',
       reason='the Middle Korean band ends the year before the Early Modern Korean band (V23)')
d.add_attribute('P00681', 'language', 'lang.korean', 'official', source='enwiki', start=1894, end=1905,
                note_en='Hangul for official documents from the Gabo Reform (1894)', note_zh='甲午改革（1894年）起公文使用谚文')
touched.add(('P00681', 'language')); cnt['lang_official_added'] += 1

# =============================================================== D3: ruling rows
RULING = """
P00032 -1200 eth.indo_aryan|K|
P00036 -900 eth.indo_aryan|K|
P00041 -683 eth.greek|D|majority
P00058 -930 eth.greek|K||The Agiad and Eurypontid kings and the Spartiate citizens~亚基斯和欧里庞提德两王室及斯巴达公民
P00064 -814 eth.phoenician|K|
P00080 -600 eth.indo_aryan|G|
P00084 -550 eth.indo_aryan|G|
P00086 -600 eth.iranian_peoples|G|
P00089 -509 eth.latin|D|-
P00297 726 eth.italian|D|majority
P00341 1660 eth.scot|K|
P00367 895 eth.magyar|K|
P00409 1340 eth.dane|C=1901|predominant@1901-1943
P00409 1945 eth.dane|D|predominant
P00432 970 eth.swede|C=1917|F
P00441 1081 eth.italian|D|predominant
P00441 1329 eth.italian|D|predominant
P00441 1405 eth.italian|D|predominant
P00443 1200 eth.maya|K|
P00469 1032 eth.berber|K|
P00487 1660 eth.english|K|
P00502 1099 eth.italian|D|majority
P00502 1313 eth.italian|D|majority
P00502 1335 eth.italian|D|majority
P00502 1356 eth.italian|D|majority
P00502 1413 eth.italian|D|majority
P00502 1435 eth.italian|D|majority
P00502 1461 eth.italian|D|majority
P00502 1478 eth.italian|D|majority
P00502 1512 eth.italian|D|majority
P00502 1522 eth.italian|D|majority
P00502 1528 eth.italian|D|majority
P00509 1125 eth.italian|D|predominant
P00517 1224 eth.italian|D|predominant
P00517 1404 eth.italian|D|predominant
P00525 1136 eth.rus|D|majority
P00528 1128 eth.portuguese|K|
P00532 1965 eth.maldivian|D|predominant
P00549 1192 eth.italian|D|predominant
P00551 1137 eth.italian|D|predominant
P00551 1383 eth.italian|D|predominant
P00579 1230 eth.spaniard|K|
P00600 1547 eth.russian|K|
P00606 1814 eth.catalan|D|F
P00615 1530 eth.sammarinese|D|F
P00621 1299 eth.turkish|K|
P00651 1348 eth.rus|D|predominant
P00659 1815 eth.german|K|
P00660 1358 eth.dalmatian_italian|D|-
P00685 1111 eth.italian|D|predominant
P00685 1167 eth.italian|D|predominant
P00685 1329 eth.italian|K||The Visconti and Sforza lords and dukes~维斯孔蒂家族和斯福尔扎家族的领主与公爵
P00726 1453 eth.german|K|
P00780 1525 eth.german|K|
P00788 1814 eth.austrian_german|K|
P00812 1581 eth.dutch|D|predominant
P00823 1714 eth.german|K|
P00852 1813 eth.german|K|
P00858 1705 eth.turkish|K|
P00859 1707 eth.english|C=1834|F
P00869 1866 eth.german|K|
P00870 1720 eth.italian|C=1861|predominant@1861-1946
P00878 1759 eth.italian|K|
P00888 1961 eth.arab|K|
P00892 1559 eth.thakuri|C=1990|-
P00897 1777 eth.han|G||Hakka miners from Jiaying (Meizhou); power reserved to the Chinese members of the kongsi~嘉应（梅州）客家矿工；权力限于公司的华人成员
P00903 1779 eth.turkoman|K|
P00904 1792 eth.french|D|predominant
P00905 1795 eth.dutch|D|predominant
P00906 1490 eth.kanaka_maoli|C=1887|major:45.1:1890@1887-1893
P00907 1802 eth.french|D|-
P00907 1802 eth.italian|D|predominant
P00918 1813 eth.german|K|
P00924 1805 eth.albanian|K|
P00928 1806 eth.german|K|
P00929 1803 eth.german|K|
P00930 1806 eth.german|K|
P00933 1803 eth.german|K|
P00947 1814 eth.norwegian|D|predominant@1814-1940
P00947 1944 eth.norwegian|D|F
P00948 1861 eth.monegasque|K|
P00949 1814 eth.french|K||The Bourbon kings Louis XVIII and Charles X~波旁王朝的路易十八和查理十世
P00950 1813 eth.dutch|C=1848|F
P00952 1806 eth.german|K|
P00954 1839 eth.luxembourger|D|F
P00954 1944 eth.luxembourger|D|F
P00956 1816 eth.italian|K|
P00961 1822 eth.criollo|K|
P00965 1919 eth.pashtun|K|
P00972 1830 eth.french|K||The house of Orléans (Louis-Philippe)~奥尔良王室（路易-菲利普）
P00974 1830 eth.flemish|D|majority
P00974 1830 eth.walloon|D|major
P00979 1862 eth.dane|C=1875|-
P00979 1935 eth.dane|D|-
P00979 1944 eth.dane|D|-
P00979 1832 eth.german|K|
P00987 1838 eth.boer|G|
P01000 1847 eth.americo_liberian|G|
P01001 1848 eth.french|D|predominant
P01003 1848 eth.swiss_german|D|F
P01008 1852 eth.french|K||The Bonaparte emperor Napoleon III~波拿巴王朝皇帝拿破仑三世
P01010 1844 eth.boer|G|
P01010 1884 eth.boer|G|
P01012 1854 eth.americo_liberian|G|
P01013 1854 eth.boer|G|
P01028 1867 eth.german|K|
P01028 1867 eth.magyar|K|
P01032 1868 eth.yamato|K|
P01033 1870 eth.french|D|predominant
P01034 1871 eth.fijian|K|
P01035 1867 eth.german|K|
P01036 1873 eth.spaniard|D|F
P01037 1874 eth.spaniard|K|
P01044 1884 eth.boer|G|
P01054 1971 eth.ngalop|C=2008|F
P01058 1931 eth.boer|G|
P01059 1910 eth.portuguese|D|predominant
P01061 1921 eth.mongol|D|predominant
P01062 1912 eth.han|D|predominant
P01068 1917 eth.russian|D|majority
P01069 1917 eth.finn|D|predominant
P01070 1918 eth.azerbaijani|D|majority
P01071 1918 eth.armenian|D|majority
P01072 1918 eth.georgian|D|majority
P01073 1935 eth.german|G|
P01075 1918 eth.pole|D|majority:68.9:1931
P01076 1918 eth.estonian|D|predominant:88.1:1934
P01077 1918 eth.latvian|D|majority:75.5:1935
P01078 1918 eth.lithuanian|D|predominant:84.2:1923
P01079 1918 eth.serb|K|
P01080 1918 eth.icelander|D|predominant
P01086 1922 eth.turkish|K|
P01087 1922 eth.russian|D|majority:50.8:1989
P01089 1923 eth.turkish|D|majority
P01092 1924 eth.mongol|D|predominant
P01094 1925 eth.persian|K|
P01099 1931 eth.spaniard|D|F
P01100 1932 eth.arab|K|
P01102 1932 eth.thai|D|F
P01106 1936 eth.spaniard|D|F
P01108 1944 eth.arab|D|predominant
P01109 1944 eth.icelander|D|predominant
P01111 1945 eth.vietnamese|D|predominant
P01115 1940 eth.french|D|predominant
P01116 1944 eth.arab|D|predominant
P01116 1961 eth.arab|D|predominant
P01119 1946 eth.arab|K|
P01120 1946 eth.italian|D|predominant
P01121 1946 eth.tagalog|D|F
P01124 1953 eth.lao|D|F
P01125 1944 eth.pole|D|predominant
P01127 1952 eth.yamato|D|predominant
P01128 1948 eth.bamar|D|majority
P01131 1948 eth.korean|D|predominant
P01132 1948 eth.korean|D|predominant
P01133 1948 eth.jew|D|F
P01134 1954 eth.vietnamese|D|predominant
P01138 1949 eth.han|D|predominant:91.1:2020
P01139 1949 eth.han|D|predominant
P01141 1945 eth.javanese|D|major
P01143 1951 eth.arab|K|
P01144 1953 eth.arab|D|predominant
P01145 1953 eth.khmer|K||Sihanouk, as king and from 1955 as prince and head of state, with the royal house~西哈努克（先为国王，1955年起以亲王身份任国家元首）及王室
P01147 1955 eth.vietnamese|D|predominant
P01148 1956 eth.turkish|D|-
P01149 1956 eth.arab|D|F
P01151 1956 eth.arab|K|
P01154 1957 eth.arab|D|predominant
P01155 1958 eth.arab|D|majority
P01156 1958 eth.arab|D|predominant
P01157 1958 eth.french|D|F
P01168 1960 eth.arab|G|
P01171 1960 eth.greek|D|majority:77.1:1960
P01181 1961 eth.boer|G|
P01188 1962 eth.arab|D|predominant
P01191 1962 eth.arab|D|majority
P01192 1962 eth.hutu|G|
P01196 1957 eth.malay|D|F
P01213 1966 eth.tutsi|G|
P01215 1967 eth.arab|D|predominant
P01222 1969 eth.arab|D|predominant
P01226 1970 eth.khmer|D|predominant
P01230 1970 eth.tongan|C=2010|predominant@2010-
P01235 1971 eth.arab|K|
P01241 1973 eth.pashtun|D|major
P01250 1975 eth.khmer|D|predominant
P01257 1975 eth.spaniard|C=1977|F
P01258 1975 eth.lao|D|majority:53.2:2015
P01264 1991 eth.sahrawi|D|predominant
P01265 1976 eth.vietnamese|D|predominant:85.3:2019
P01268 1978 eth.pashtun|D|major
P01275 1979 eth.persian|D|majority
P01285 1983 eth.turkish|D|predominant
P01291 1987 eth.fijian|G|
P01293 1994 eth.arab|D|predominant
P01295 1989 eth.pole|D|predominant
P01300 1990 eth.lithuanian|D|predominant:84.6:2021
P01303 1990 eth.arab|D|predominant
P01304 1992 eth.armenian|D|predominant:99.7:2015
P01306 1991 eth.georgian|D|predominant:86.8:2014
P01307 1991 eth.kyrgyz|D|majority:70.9:2009
P01308 1991 eth.russian|D|major:29.1:2015
P01310 1991 eth.armenian|D|predominant:98.1:2011
P01311 1991 eth.azerbaijani|D|predominant:91.6:2009
P01312 1991 eth.belarusian|D|predominant:84.9:2019
P01314 1991 eth.estonian|D|majority:69.1:2021
P01315 1991 eth.kazakh|D|F
P01316 1991 eth.latvian|D|majority:62.7:2021
P01317 1991 eth.moldovan|D|majority:75.1:2014
P01321 1991 eth.ossetian|D|predominant:89.9:2015
P01322 1991 eth.tajik|D|F
P01323 1991 eth.uzbek|D|F
P01324 1991 eth.turkmen|D|F
P01325 1991 eth.ukrainian|D|majority:77.8:2001
P01327 1992 eth.tajik|D|major
P01329 1990 eth.mongol|D|predominant
P01330 1994 eth.abkhazian|D|majority:50.8:2011
P01335 1991 eth.russian|D|F
P01337 1993 eth.khmer|D|predominant
P01348 2001 eth.pashtun|D|major
P01349 2004 eth.arab|D|majority
P01356 2011 eth.arab|D|predominant
P01360 2024 eth.arab|D|predominant
P01392 1748 eth.punjabi|K||The hereditary chiefs (sardars) of the Sikh misls~锡克各米斯尔的世袭首领（萨达尔）
P01415 1920 eth.turkish|D|majority
P01418 1987 eth.pashtun|D|major
P01422 1530 eth.italian|D|predominant
P01430 1291 eth.swiss_german|D|majority
P01431 1803 eth.swiss_german|D|majority
P01435 1845 eth.tongan|K|
P01462 25 eth.han|K|
P01522 1135 eth.korean|K|
P01523 1270 eth.korean|K|
P01533 906 eth.han|K|
P01533 948 eth.tibetan|K|
P01542 1931 eth.han|D|predominant
P01548 1944 eth.uyghur|D|-
P01556 1787 eth.han|K|
P01557 1853 eth.han|K|
P01562 1864 eth.hui|K|
P01563 1865 eth.hui|K|
P01564 1862 eth.han|K|
P01565 1862 eth.hui|K|
P01638 1776 eth.han|G||Hakka miners from Huizhou and Jiaying; power reserved to the Chinese members of the kongsi~惠州和嘉应的客家矿工；权力限于公司的华人成员
P01646 1898 eth.tagalog|D|-
P01647 1979 eth.khmer|D|predominant
P01666 -150 eth.indo_aryan|G|
P01667 -150 eth.indo_aryan|G|
P01668 -100 eth.indo_aryan|G|
P01669 -150 eth.indo_aryan|G|
P01751 1710 eth.punjabi|K|
P01808 1921 eth.tuvan|D|-
P01883 -168 eth.lycian|D|predominant
P01960 1337 eth.persian|D|majority
P02003 -350 eth.greek|D|predominant
P02013 1648 eth.ukrainian|D|predominant
P02013 1666 eth.ukrainian|D|predominant
P02014 1918 eth.russian|D|predominant
P02015 1917 eth.ukrainian|D|majority
P02020 1600 eth.dargin|D|predominant
P02025 1861 eth.circassian|D|predominant
P02026 1991 eth.chechen|D|predominant
P02027 1991 eth.gagauz|D|predominant
P02039 983 eth.polabian_slav|D|predominant
P02056 1534 eth.french|D|predominant
P02056 1813 eth.french|D|predominant
P02057 1524 eth.swiss_german|D|-
P02058 1634 eth.swiss_german|D|-
P02060 1813 eth.german|K|
P02099 1940 eth.french|D|predominant
P02100 -379 eth.greek|D|predominant
P02100 -447 eth.greek|D|predominant
P02101 -375 eth.greek|D|predominant
P02101 -432 eth.greek|D|predominant
P02102 -370 eth.greek|D|predominant
P02103 -657 eth.greek|K||The Cypselid tyrants~库普塞洛斯家族僭主
P02104 -404 eth.greek|K||The tyrants of Pherae (Lycophron, Jason and Alexander)~斐赖僭主（吕科弗隆、伊阿宋和亚历山大）
P02113 -233 eth.greek|D|predominant
P02114 -323 eth.greek|D|predominant
P02115 -280 eth.greek|D|predominant
P02116 -323 eth.greek|D|predominant
P02116 -408 eth.greek|D|predominant
P02122 -485 eth.greek|K||Tyrants and kings: the Deinomenids, the two Dionysii, Agathocles and Hieron II~僭主和国王：戴诺米尼德家族、两位狄奥尼修斯、阿加索克利斯和希伦二世
P02123 -600 eth.greek|D|majority
P02124 -510 eth.greek|D|predominant
P02125 -494 eth.greek|K||The Anaxilid tyrants, of Messenian descent~阿那克西拉斯家族僭主（美塞尼亚后裔）
P02126 -380 eth.greek|D|predominant
P02127 -91 eth.italic|D|predominant
P02132 839 eth.italic|K|
P02149 1031 eth.arab|K||The Jahwarid house~贾赫瓦尔家族
P02174 1234 eth.arab|K|
P02175 1494 eth.italian|D|predominant
P02176 1755 eth.corsican|D|predominant
P02178 1266 eth.italian|D|predominant
P02218 1848 eth.italian|D|predominant
P02219 1848 eth.italian|D|predominant
P02222 1943 eth.croat|D|majority
P02229 -631 eth.greek|K|
P02230 -276 eth.greek|K|
P02249 1627 eth.morisco|G|
P02258 1921 eth.berber|D|predominant
P02259 2025 eth.baggara|D|-
P02261 1612 eth.arma|G|
P02281 1829 eth.yoruba|D|predominant
P02282 1830 eth.yoruba|K|
P02293 1700 eth.akan|D|predominant
P02315 1790 eth.lebu|D|predominant
P02391 1856 eth.boer|G|
P02392 1854 eth.boer|G|
P02393 1882 eth.boer|G|
P02394 1882 eth.boer|G|
P02395 1886 eth.boer|G|
P02448 1348 eth.tlaxcaltec|K|
P02457 1850 eth.yucatec_maya|G|
P02458 1875 eth.yaqui|K|
P02471 1491 eth.butonese|K|
P02478 -600 eth.greek|D|predominant
"""
CUT = {   # pid: (en, zh) appended to the note of a cut row
    'P00409': ('ruling until the change of system of 1901 (parliamentary government)', '统治至1901年体制变革（实行议会制政府）'),
    'P00432': ('ruling until parliamentary government was established in 1917', '统治至1917年确立议会制政府'),
    'P00859': ('ruling until 1834, the last dismissal of a ministry by the monarch', '统治至1834年君主最后一次罢免内阁'),
    'P00870': ('ruling until 1861, when parliamentary government took hold in the Kingdom of Italy', '统治至1861年意大利王国确立议会制政府'),
    'P00892': ('ruling until the constitution of 1990', '统治至1990年宪法'),
    'P00906': ('ruling until the Bayonet Constitution of 1887', '统治至1887年《刺刀宪法》'),
    'P00950': ('ruling until ministerial responsibility in the constitution of 1848', '统治至1848年宪法确立内阁责任制'),
    'P00979': ('ruling until 1875, when the king accepted government by the parliamentary majority', '统治至1875年国王接受议会多数组阁原则'),
    'P01054': ('ruling until the constitution of 2008', '统治至2008年宪法'),
    'P01230': ('ruling until the reforms of 2010', '统治至2010年政治改革'),
    'P01257': ('ruling until the first democratic elections of 1977', '统治至1977年首次民主选举'),
}
CODE_WHY = {'D': 'no ruling house that rules and no group to which law or practice confined power (standards v1.81 §7.2)',
            'C': 'the monarch ceased to direct the government (standards v1.81 §7.2)'}
kept = collections.Counter()
for line in RULING.strip().splitlines():
    key, act, prev, *rest = line.split('|')
    pid, start, val = key.split()
    r = one(pid, 'ethnic_group', val, 'ruling', start)
    src = r['source'] or 'enwiki'
    s0, e0 = yr(r, pid)
    if rest and rest[0]:
        n_en, n_zh = rest[0].split('~')
        d.set_attribute(pid, 'ethnic_group', val, 'ruling', start, source=src, note_en=n_en, note_zh=n_zh,
                        reason='the ruling row names the house or group that ruled (standards v1.81 §7.2)')
    if act in ('K', 'G'):
        kept[act] += 1; continue
    if act == 'D':
        d.delete_attribute(pid, 'ethnic_group', val, 'ruling', start, source=src, reason=CODE_WHY['D'])
        cnt['ruling_dropped'] += 1; ps, pe = s0, e0
    else:
        y = int(act.split('=')[1])
        en_s, zh_s = CUT[pid]
        d.set_attribute(pid, 'ethnic_group', val, 'ruling', start, source=src, end=y, end_precision='',
                        note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en_s,
                        note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh_s, reason=CODE_WHY['C'])
        cnt['ruling_cut'] += 1; ps, pe = y, e0
    touched.add((pid, 'ethnic_group'))
    if prev in ('-', ''):
        cnt['prev_none'] += 1; continue
    if prev == 'F':
        fill.append((pid, 'ethnic_group', val, ps, '' if pe == 2026 and not r['end'] else pe, 'share needs a census reading'))
        cnt['prev_fill'] += 1; continue
    spec, _, rng = prev.partition('@')
    if rng:
        a, b = rng.split('-'); ps = int(a); pe = int(b) if b else None
    else:
        pe = None if (not r['end'] and act == 'D') else pe
        ps = None if (not r['start'] and act == 'D') else ps
    band, *num = spec.split(':')
    if num:
        pct, year = num
        note = ('Census of 1890 (Hawaiians and part-Hawaiians)', '1890年人口普查（夏威夷人及混血夏威夷人）') if pid == 'P00906' \
            else (f'Census of {year}', f'{year}年人口普查')
        ok = add_band(pid, 'ethnic_group', val, band, ps, pe, pct=pct, year=year, note=note, certainty='',
                      reason='the prevalence of the group whose ruling row went (standards v1.81 §7.2)')
    else:
        ok = add_band(pid, 'ethnic_group', val, band, ps, pe, reason='the prevalence of the group whose ruling row went (standards v1.81 §7.2)')
    cnt['prev_written' if ok else 'prev_skipped'] += 1

# the union kings as the ruling rows of Norway 1814-1884 and Luxembourg 1839-1868
d.add_attribute('P00947', 'ethnic_group', 'eth.swede', 'ruling', source='enwiki', start=1814, end=1884,
                note_en='The union kings of Sweden-Norway (house of Bernadotte), who appointed the Norwegian council until parliamentary government (1884)',
                note_zh='瑞典-挪威联合王国国王（贝尔纳多特王朝），在1884年实行议会制前任命挪威内阁')
d.add_attribute('P00954', 'ethnic_group', 'eth.dutch', 'ruling', source='enwiki', start=1839, end=1868,
                note_en='The kings of the Netherlands as grand dukes (house of Orange-Nassau), who directed the government until the constitution of 1868',
                note_zh='荷兰国王兼任大公（奥伦治-拿骚王朝），1868年宪法前主导政府')
touched.update({('P00947', 'ethnic_group'), ('P00954', 'ethnic_group')}); cnt['ruling_added'] += 2

# =============================================================== primary rows (standards §7.5) for the pairs touched
STATUS_ROLE = {'language': 'official', 'ethnic_group': 'ruling'}


def span_years(r, pid):
    a, b = yr(r, pid); return b - a + 1


changed_primary = []
for pid, att in sorted(touched):
    rs = rows(pid, att)
    if not rs:
        continue
    cur = [r for r in rs if r['is_primary'] == 'true']
    stat = [r for r in rs if r['role'] == STATUS_ROLE[att]]
    if stat:
        best = max(span_years(r, pid) for r in stat)
        cand = [r for r in stat if span_years(r, pid) == best]
    else:
        prevs = [r for r in rs if r['role'] in BANDS]
        top = min(BANDS.index(r['role']) for r in prevs)
        tops = [r for r in prevs if BANDS.index(r['role']) == top]
        best = max(span_years(r, pid) for r in tops)
        cand = [r for r in tops if span_years(r, pid) == best]
    if len(cur) == 1 and (cur[0] in cand or (stat and cur[0]['role'] == STATUS_ROLE[att])
                          or (not stat and cur[0]['role'] in BANDS and cur[0]['role'] == cand[0]['role'])):
        continue                       # the stored primary still fits the rule: left as it is
    new = sorted(cand, key=lambda r: yr(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            d.set_attribute(pid, att, r['value_id'], r['role'], r['start'], source=r['source'] or 'enwiki', is_primary=want,
                            reason='primary row by standards §7.5 after the reclassification')
    changed_primary.append((pid, att, new['value_id'], new['role']))

# =============================================================== D6: labels (vocab/enums)
E = d.t['vocab/enums']


def enum(field, value, en, zh, sort=''):
    for e in E:
        if (e['field'], e['value']) == (field, value):
            if (e['en'], e['zh']) != (en, zh):
                d._note('set_enum', f'{field}.{value}', f'vocab/enums: {e["en"]} / {e["zh"]} -> {en} / {zh} (standards v1.81 §7.2)', '')
                e['en'], e['zh'] = en, zh
            return
    E.append({'field': field, 'value': value, 'en': en, 'zh': zh, 'sort': sort})
    d._note('add_enum', f'{field}.{value}', f'vocab/enums: {en} / {zh} (standards v1.81 §7.2)', '')


enum('attribute_role', 'ruling', 'Ruling (ruling house or ruling group)', '统治（统治家族或统治集团）')
enum('attribute_role_language', 'official', 'Official language', '官方语言', '1')
enum('attribute_role_language', 'liturgical', 'Liturgical language', '礼拜用语', '2')
enum('attribute_role_language', 'minimal', 'Under 5% (official)', '不足5%（具官方地位）', '3')
d._touch('vocab/enums')

print(f'{SES}: {dict(cnt)}; kept {dict(kept)}; primary re-chosen {len(changed_primary)}; to the fill {len(fill)}; skipped {len(skipped)}')
for s in skipped:
    print('  skipped', s)
if '--lists' in sys.argv:
    import csv
    with open(sys.argv[sys.argv.index('--lists') + 1], 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['polity_id', 'attribute', 'value_id', 'start', 'end', 'why'])
        w.writerows(fill)
# =============================================================== standards v1.81 (§7.1, §7.2) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


ST = 'docs/standards.md'
LANG_OLD = "| `language` | `official`, `liturgical` | **official:** the **written language of administration**, de jure or de facto (Literary Chinese in imperial China, Latin in medieval Western Europe, Persian at the Mughal court); several possible. **liturgical:** the language of the established religion where it differs and historiography stresses it. The prevalence rows record **spoken** first languages |"
LANG_NEW = ("| `language` | `official`, `liturgical` | **official** (v1.81): the language **the state conducted its administration and law in**, de jure or de facto: "
            "its **written** language where it wrote (Literary Chinese in imperial China, Latin in medieval Western Europe, Persian at the Mughal court; "
            "Standard Arabic, never the spoken macrolanguage), otherwise, in a state without writing, the spoken language of government (Quechua under the Inca, "
            "Old Arabic of the Qedarites); several possible. A spoken language beside a written one is **not** a status: what the population spoke is a "
            "prevalence row (Middle Chinese, Old and Middle Korean, Heian Japanese), and an unwritten **court language** (Xianbei, Xiongnu, Jie at the courts "
            "of the Sixteen Kingdoms) is named in the note of the *ruling* row. **liturgical:** the language of the established religion where it differs and "
            "historiography stresses it. The prevalence rows record **spoken** first languages. Display: the two rows answer *what language the government used* "
            "and *what the people spoke* (\"Official language\" / 官方语言; shading \"first language of the population\" / 母语人口占比) |")
ETH_OLD = "| `ethnic_group` | `ruling` | The ethnic origin of the **ruling house** at accession, per mainstream historiography; a new house is a new row. In republics and party-states only where power was reserved by law or in practice to one group (Americo-Liberians 1847–1980, apartheid South Africa, Rhodesia) |"
ETH_NEW = ("| `ethnic_group` | `ruling` | (v1.81) The ethnic origin of a **ruling house that rules**, at accession, per mainstream historiography; a new house is a new row. "
           "It covers autocratic, feudal, elective, dual, tribal and theocratic monarchies; one-person rule in a pre-modern polity (tyrants, warlords, rebel kings); "
           "the ruling clans and lineages of clan oligarchies (the gana-sanghas, Tlaxcallan, Mayapan); and constitutional monarchies **until the monarch ceased to "
           "direct the government**, a dated cut stated in the note (the United Kingdom 1834, the Netherlands 1848, Italy 1861, Greece 1875, Denmark 1901, "
           "Sweden 1917). It also covers a **group to which law or practice confined power** (Americo-Liberians 1847–1980, the Boer republics, South Africa "
           "1931–1994, Rhodesia, the Reich citizenship law of 1935, Rwanda 1962–1994, Burundi 1966–1993, Fiji 1987–1998). It does **not** apply to city and "
           "league republics whose citizenship or patriciate was closed by class or status (Athens, Rome, Venice, Genoa, the Swiss cantons), nor to the heads of "
           "modern republics, party states and juntas: a predominant people there is a prevalence row (modern Japan: Yamato predominant). Where a *ruling* row "
           "is removed or cut, the same group's prevalence is written where a source supports a band. Display: \"Ruling (ruling house or ruling group)\" / "
           "统治（统治家族或统治集团） |")
edit(ST, LANG_OLD, LANG_NEW)
edit(ST, ETH_OLD, ETH_NEW)
edit(ST, "**Status:** **v1.80** (amendments to frozen v1.0) · 2026-12-15", "**Status:** **v1.81** (amendments to frozen v1.0) · 2026-12-16")
edit(ST, "Latest: **v1.80 (S535, Xuhui; S534 D3 a, D4 a)**", "Latest: **v1.81 (S539, Xuhui; S538 D1 a as revised, D2 a, D3 a, D6 a)** §7.2: *official* language = the language of administration and law (written where the state wrote), spoken languages as prevalence, unwritten court languages in the *ruling* note; *ruling* only for a ruling house that rules (constitutional monarchies to a dated cut) or a group to which law or practice confined power. Before: **v1.80 (S535, Xuhui; S534 D3 a, D4 a)**")
SH = 'docs/standards-history.md'
with open(SH, encoding='utf-8', newline='') as f:
    h = f.read()
anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.80 (S535'))
edit(SH, anchor, anchor + "\n→ **v1.81 (S539, Xuhui; S538 D1 a as revised, D2 a, D3 a, D6 a)** §7.2 language: *official* = the language the state conducted its administration and law in (its written language where it wrote; in a state without writing the spoken language of government); a spoken language beside a written one is a prevalence row, an unwritten court language a note on the *ruling* row; Standard Arabic and Literary Chinese, not the spoken macrolanguages, as official values. §7.2 ethnic group: *ruling* only for a ruling house that rules (monarchies; pre-modern one-person rule; ruling clans; constitutional monarchies to a dated cut where the monarch ceased to direct the government) or a group to which law or practice confined power; not for class-closed city and league republics nor modern republics, party states and juntas; the same group's prevalence written where a ruling row goes. Labels \"Official language\" and \"Ruling (ruling house or ruling group)\"")
edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.32', '1.80', '4.7'",
     "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.32', '1.81', '4.7'")

ACCEPT = [   # vocabulary terms left unused by this session: kept for the fill and the classification review (S540)
    ('eth.baggara', 'Baggara: kept for prevalence rows of Sudan and Chad in the Tier A fill'),
    ('eth.dalmatian_italian', 'Dalmatian Italians: kept for prevalence rows in the fill; reviewed in the classification review'),
    ('eth.luxembourger', 'Luxembourgers: the prevalence of Luxembourg is written in the Tier A fill (census)'),
    ('eth.sammarinese', 'Sammarinese: the prevalence of San Marino is written in the Tier A fill (census)'),
    ('eth.tuvan', 'Tuvans: kept for a prevalence row of the Tuvan republic; reviewed in the classification review'),
    ('lang.di', 'Di: now named only in a ruling-row note as a court language; kept until the classification review'),
    ('lang.jie', 'Jie: now named only in a ruling-row note as a court language; kept until the classification review'),
    ('lang.tuyuhun', 'Tuyuhun: now named only in a ruling-row note as a court language; kept until the classification review'),
]
if not DRY:
    d.save()
    import csv, io
    ap = 'docs/accepted-warnings.csv'
    with open(ap, encoding='utf-8', newline='') as f:
        have = {(r['check'], r['id'], r['match']) for r in csv.DictReader(f)}
    buf = io.StringIO(); w = csv.writer(buf, lineterminator='\n')
    for tid, why in ACCEPT:
        if ('V12', tid, 'is not used') not in have:
            w.writerow(['V12', tid, 'is not used', why, SES])
    with open(ap, 'a', encoding='utf-8', newline='') as f:
        f.write(buf.getvalue())
    print(f'  {ap}: {len(ACCEPT)} V12 rows')
