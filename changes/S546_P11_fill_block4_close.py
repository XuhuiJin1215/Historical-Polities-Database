"""S546 - P11-6: the Tier A fill of Africa, the Americas and Oceania (block 4), the spoken-Arabic rows left in Africa
(S539 worklist), the screen of the other colonial powers (S545 §5) and the P11 close.

Part 1 - fill. The 60 Tier A gaps of Africa (27), Oceania (17) and the Americas (16), with the rules of S541-S545 (standards
§7.1): one row per band, a new row only where a value crosses a band, the crossing dated `circa` between measurements; census
and survey figures in share_pct/share_year; bands from narrative literature `probable`. Where no census asks the first
language, the language bands follow the census or survey shares of the peoples (D3): Kenya, Tanzania, Liberia, Sierra Leone,
Guinea-Bissau, Cameroon (regional groupings).
Part 2 - spoken Arabic in Africa (S539 worklist): Djibouti (small, about 9%), and none above 5% in Somalia, Somaliland,
the Somali Democratic Republic, Eritrea and the Comoros (the language axis of the first four filled with Somali / Tigrinya
and Tigre); Chad's spoken-Arabic row corrected to the first-language share (D5).
Part 3 - colonial screen (S545 §5; standards v1.87 §7.1, D1): the home country is the realm the polity governed as its own
(its provinces, governorates, themes, sanjaks and kingdoms joined to it, overland or across a narrow sea); the empire adds the
dependencies held apart from the realm as colonies, protectorates, mandates, leases, trust territories or condominiums. By
it the stored bands of Russia, the Ottoman Empire, Denmark-Norway, Sweden-Finland, the Roman and Byzantine empires, the
Habsburg and Papal lands, the Mughals and Muhammad Ali's Egypt are home bands and stay. Stored bands that counted colonies are
re-scoped and home rows written (Crown of Castile, Kingdom of Portugal, Kingdom of England); empire rows are written where the
colonies move a band (those three, the Dutch Republic 1648-1795, the United States 1901-1946, the Kingdom of Italy 1936-1941,
Australia 1942-1975), from the colonial totals of the Population notes (`probable`, rough reconstruction).

Choices (the D numbers of the report; switches below):
  D1  standards v1.87: the realm test for the home country (docs edited apart from this script).
  D3  Language bands from the peoples' shares where no census asks the first language.
  D4  Left unassessed: the Ethiopian Empire's ethnic group and language before 1889; the Inca Empire's ethnic group and
      language; the Government of Peace and Unity (Sudan, 2025-) ethnic group and language; Venice, Genoa, the Batavian
      Republic and the German Reich 1939-1945 with colonies.
  D5  Chad: the spoken-Arabic row (major 1960-1991) becomes minor and runs on (Chadian Arabic the first language of about
      12%; the lingua franca of 40-60%).
Run from the repo root:  python changes/S546_P11_fill_block4_close.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S546'
DRY = '--dry' in sys.argv
D3_LANG_FROM_PEOPLES = True
D5_CHAD_FIX = True
D6_EMPIRE_ROWS = True

d = Data('.', session=SES)
A = d.t['polity_attributes']
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else None))
BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']
cnt = collections.Counter()
touched = set()
skipped = []
# =============================================================== helpers (as S541-S544; scope-aware)
def bounds(pid):
    a = min(s for s, _ in SPAN[pid]); ends = [e for _, e in SPAN[pid]]
    return a, (None if None in ends else max(ends))


def yrs(r, pid):
    a, b = bounds(pid)
    return (int(r['start']) if r['start'] else a, int(r['end']) if r['end'] else (b if b is not None else 9999))


def stored(pid, att, val, s, e, scope):
    for r in A:
        if (r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] in BANDS
                and r['scope'] == scope):
            a, b = yrs(r, pid)
            if not (b <= s or a >= e) or (a, b) == (s, e):
                return r
    return None


def add(pid, att, val, band, s=None, e=None, *, note, pct='', year='', cert='probable', src='enwiki', sp='', ep='',
        scope=''):
    """One prevalence row, cut to the polity's spans (a row over a gap becomes one row per span)."""
    a0, b0 = bounds(pid)
    s1 = a0 if s is None else s
    e1 = b0 if e is None else e
    for ss, se in sorted(SPAN[pid]):
        lo = max(s1, ss)
        hi = (e1 if se is None else (se if e1 is None else min(e1, se)))
        if hi is not None and hi < lo:
            continue
        if hi is not None and hi == lo and not (s1 == e1):
            continue                                  # a shared boundary year only
        hit = stored(pid, att, val, lo, 9999 if hi is None else hi, scope)
        if hit:
            skipped.append((pid, att, val, band, lo, hi, scope, f'stored {hit["role"]} {hit["start"]}-{hit["end"]}')); continue
        f = dict(note_en=note[0], note_zh=note[1])
        if scope:
            f['scope'] = scope
        if cert:
            f['certainty'] = cert
        if pct and (year == '' or lo <= int(year) <= (9999 if hi is None else hi)):
            f.update(share_pct='%g' % float(pct), share_year=year)
        if sp and lo == s1:
            f['start_precision'] = sp
        if ep and hi == e1:
            f['end_precision'] = ep
        d.add_attribute(pid, att, val, band, source=src, start=lo, end='' if hi is None else hi, **f)
        touched.add((pid, att)); cnt[att + (' (empire)' if scope else '')] += 1


def emp(*a, **k):
    if D3_EMPIRE_RECONSTRUCTED:
        add(*a, scope='empire', **k)


def row(pid, att, val, role, start=None, scope=''):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] == role
          and r['scope'] == scope and (start is None or r['start'] == str(start))]
    assert len(rs) == 1, (pid, att, val, role, start, len(rs))
    return rs[0]


def setrow(r, *, reason, src=None, **fields):
    """Change any column of a stored row, key columns included (as S539's helper)."""
    src = src or r['source'] or 'enwiki'
    d._need(src, 'set_attribute'); d._check_sources(src)
    ch = []
    for k, v in fields.items():
        assert k in r and k != 'polity_id', k
        v = str(v)
        if r[k] != v:
            ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}'); r[k] = v
    if ch:
        d._touch('polity_attributes')
        d._note('set_attribute', r['polity_id'], f'{d.label(r["polity_id"])}: {r["attribute"]} {r["value_id"]}: ' + '; '.join(ch)
                + f' ({reason})', src)
        touched.add((r['polity_id'], r['attribute'])); cnt['fixed'] += 1


LIT = ('; band from the literature', '；依文献估计')
lit = lambda en, zh: (en + LIT[0], zh + LIT[1])
REC = ('; a rough reconstruction from the colonial totals', '；据殖民地人口总数粗略推算')
rec = lambda en, zh: (en + REC[0], zh + REC[1])

D3_EMPIRE_RECONSTRUCTED = D6_EMPIRE_ROWS

# =============================================================== sources
SRC = [
    ('enwiki_s546_demography', 'English and Spanish Wikipedia: "Demographics of" and "Languages of" the states of Africa, Oceania '
     'and South America (Kenya, Tanzania, Eritrea, South Sudan, Cameroon, Guinea, the Gambia, Sierra Leone, Guinea-Bissau, '
     'Cape Verde, Djibouti, Somalia, Madagascar, Chad, Papua New Guinea, Vanuatu, Fiji, Nauru, Kiribati, the Federated States of '
     'Micronesia, the Marshall Islands, Palau, Samoa, Tonga, the Cook Islands, Niue, Tuvalu, Australia, Paraguay, Bolivia, '
     'Ecuador, Colombia, Argentina), "Religion in Ethiopia", "Sokoto Caliphate", "Inca Empire", "Tok Pisin", "Chadian Arabic", '
     '"White Argentines", "Demografía del Perú" (census tables and survey figures with their references)',
     'https://en.wikipedia.org/wiki/Languages_of_Kenya', '2026-12-17',
     'Read through the MediaWiki pages; the census and survey figures quoted in the notes come from these tables'),
    ('ethiopia_census_1994_2007', 'Central Statistical Agency of Ethiopia: population and housing censuses of 1994 and 2007 '
     '(religion, ethnic group, mother tongue)', '', '2026-12-17', 'Read through enwiki "Religion in Ethiopia" and '
     '"Demographics of Ethiopia"; the bands of the empire before 1974 are projected back from them'),
    ('kenya_census_2019', 'Kenya National Bureau of Statistics: 2019 census, population by ethnic affiliation', '',
     '2026-12-17', 'Read through enwiki "Demographics of Kenya"'),
    ('inei_peru_census', 'Instituto Nacional de Estadística e Informática (Peru): censuses of 1876, 1940, 2017 and 2025 '
     '(ethnic self-identification, mother tongue)', 'https://www.inei.gob.pe/', '2026-12-17',
     'Read through eswiki "Demografía del Perú" and enwiki "Languages of Peru"'),
    ('ine_bolivia_census', 'Instituto Nacional de Estadística (Bolivia): censuses of 2001, 2012 and 2024 (languages)',
     'https://www.ine.gob.bo/', '2026-12-17', 'Read through enwiki "Bolivia" and "Demographics of Bolivia"'),
    ('ine_paraguay_census_2012', 'Dirección General de Estadística, Encuestas y Censos (Paraguay): census of 2012, languages '
     'spoken at home', '', '2026-12-17', 'Read through enwiki "Languages of Paraguay"'),
    ('pacific_censuses', 'National censuses of the Pacific states: Vanuatu 2009, Nauru 2011, Palau 2015, Kiribati 2015, the '
     'Cook Islands 2016, the Marshall Islands 2006 and 2021, Niue 1991; the Federated States of Micronesia ethnic count',
     '', '2026-12-17', 'Read through the enwiki "Demographics of" and "Languages of" pages'),
    ('abs_census_language', 'Australian Bureau of Statistics: census of 2021, language used at home', 'https://www.abs.gov.au/',
     '2026-12-17', 'Read through enwiki "Languages of Australia"'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
W = 'enwiki;enwiki_s546_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s546_demography') + k)
CP = 'enwiki;colonial_population_notes'
C, PR = 'circa', 'probable'

TERMS = [   # id, en, zh, parent, iso639_3, glottocode, wikidata
    ('lang.sukuma', 'Sukuma', '苏库马语', 'lang.bantu', 'suk', 'suku1261', 'Q2638144'),
    ('lang.gikuyu', 'Gikuyu (Kikuyu)', '基库尤语', 'lang.bantu', 'kik', 'kiku1240', 'Q33587'),
    ('lang.luhya', 'Luhya', '卢希亚语', 'lang.bantu', 'luy', 'cent2288', 'Q35893'),
    ('lang.kamba', 'Kamba', '坎巴语', 'lang.bantu', 'kam', 'kamb1297', 'Q2574767'),
    ('lang.kalenjin', 'Kalenjin', '卡伦金语', 'lang.nilotic', 'kln', 'cent2293', 'Q11028135'),
    ('lang.dholuo', 'Dholuo (Luo)', '卢奥语', 'lang.nilotic', 'luo', 'luok1236', 'Q5414796'),
    ('lang.dinka', 'Dinka', '丁卡语', 'lang.nilotic', 'din', 'dink1262', 'Q56466'),
    ('lang.nuer', 'Nuer', '努尔语', 'lang.nilotic', 'nus', 'nuer1246', 'Q33675'),
    ('lang.shilluk', 'Shilluk', '希卢克语', 'lang.nilotic', 'shk', 'shil1265', 'Q36486'),
    ('lang.tigre', 'Tigre', '提格雷语', 'lang.ethiosemitic', 'tig', 'tigr1270', 'Q34129'),
    ('lang.maninka', 'Maninka', '马宁卡语', 'lang.mande', '', 'mane1267', 'Q36186'),
    ('lang.susu', 'Susu', '苏苏语', 'lang.mande', 'sus', 'susu1250', 'Q33990'),
    ('lang.mende', 'Mende', '门德语', 'lang.mande', 'men', 'mend1266', 'Q1478672'),
    ('lang.kpelle', 'Kpelle', '克佩尔语', 'lang.mande', 'kpe', 'kpel1252', 'Q35673'),
    ('lang.soninke', 'Soninke', '索宁克语', 'lang.mande', 'snk', 'soni1259', 'Q36660'),
    ('lang.krio', 'Krio', '克里奥语', 'lang.west_germanic', 'kri', 'krio1253', 'Q35744'),
    ('lang.balanta', 'Balanta', '巴兰塔语', 'lang.atlantic_congo', '', 'bala1300', 'Q35006'),
    ('lang.kabuverdianu', 'Cape Verdean Creole (Kabuverdianu)', '佛得角克里奥尔语', 'lang.west_iberian', 'kea', 'kabu1256',
     'Q35963'),
    ('lang.chuukese', 'Chuukese', '丘克语', 'lang.micronesian', 'chk', 'chuu1238', 'Q33161'),
    ('lang.trans_new_guinea', 'Trans–New Guinea', '跨新几内亚语系', '', '', 'nucl1709', 'Q34018'),
]
for tid, en, zh, par, iso, gl, q in TERMS:
    d.add_term('languages', id=tid, en=en, zh=zh, parent=par, note_en='', note_zh='',
               level='family' if tid == 'lang.trans_new_guinea' else 'language', iso639_3=iso, glottocode=gl, wikidata=q,
               source=W)
    cnt['terms'] += 1
d.add_term('ethnic_groups', id='eth.niuean', en='Niuean', zh='纽埃人', parent='eth.polynesian_peoples', note_en='', note_zh='',
           level='people', wikidata='', source=W)
cnt['terms'] += 1
PX = ('; band from the share of the people (no census asks the first language)', '；依该民族的人口比例估计（人口普查不问母语）')
px = lambda en, zh: (en + PX[0], zh + PX[1])

# =============================================================== AFRICA
# --- Ethiopian Empire (P00602): religion throughout; ethnic group and language from 1889 (D4: earlier not assessed)
ET = 'P00602'
EC = S('ethiopia_census_1994_2007')
add(ET, 'religion', 'rel.oriental_orthodoxy', 'majority', src=EC, note=lit(
    'Orthodox Christians: the people of the highland kingdom, with Muslims of the trade towns and the eastern marches, the '
    'Beta Israel and traditional believers the rest; about half of the empire Menelik II built (50.6% at the census of 1994 '
    'within the later borders)',
    '正统派基督徒：高原王国的居民，其余为商业城镇与东部边区的穆斯林、贝塔以色列人与传统信仰者；约占孟尼利克二世所建帝国的一半'
    '（按后来的疆界，1994年人口普查占50.6%）'))
add(ET, 'religion', 'rel.sunni_islam', 'major', 1889, None, sp=C, src=EC, note=lit(
    'Sunni Muslims of the east and south, about a third (32.8% in 1994)', '东部与南部的逊尼派穆斯林，约占三分之一（1994年占32.8%）'))
add(ET, 'religion', 'rel.african_traditional', 'minor', 1889, None, sp=C, src=EC, note=lit(
    'Traditional religions of the south and west, about a tenth before the Protestant missions spread (4.6% in 1994)',
    '南部与西部的传统宗教，新教传教扩展之前约占十分之一（1994年占4.6%）'))
for att, val, band, en, zh in [
        ('ethnic_group', 'eth.oromo', 'major', 'The Oromo, about a third after the southern conquests (32.1% in 1994)',
         '奥罗莫人，南方征服之后约占三分之一（1994年占32.1%）'),
        ('ethnic_group', 'eth.amhara', 'major', 'The Amhara, about three-tenths (30.1% in 1994)', '阿姆哈拉人，约占十分之三（1994年占30.1%）'),
        ('ethnic_group', 'eth.tigrinya', 'small', 'The Tigrinya of Tigray, and of Eritrea from 1952', '提格雷的提格雷尼亚人，1952年起另有厄立特里亚的提格雷尼亚人'),
        ('ethnic_group', 'eth.somali', 'small', 'The Somali of the Ogaden (6.0% in 1994)', '欧加登的索马里人（1994年占6.0%）'),
        ('language', 'lang.oromo', 'major', 'Oromo, the first language of about a third', '奥罗莫语，约三分之一人口的母语'),
        ('language', 'lang.amharic', 'major', 'Amharic, the first language of about three-tenths', '阿姆哈拉语，约十分之三人口的母语'),
        ('language', 'lang.tigrinya', 'small', 'Tigrinya, in Tigray and, from 1952, Eritrea', '提格雷尼亚语，通行于提格雷，1952年起亦通行于厄立特里亚'),
        ('language', 'lang.somali', 'small', 'Somali of the Ogaden', '欧加登的索马里语')]:
    add(ET, att, val, band, 1889, None, sp=C, src=EC, note=lit(en, zh))

# --- Tanganyika, Republic of Tanganyika, United Republic of Tanzania: Sukuma (D3); Swahili as a first language not counted
for pid in ('P01179', 'P01184', 'P01202'):
    if D3_LANG_FROM_PEOPLES:
        add(pid, 'language', 'lang.sukuma', 'minor', src=W, note=px(
            'Sukuma, the language of the largest of some 120 peoples (about 16%); none of the country\'s languages is spoken '
            'natively by a majority or a large plurality, and Swahili as a first language is not counted',
            '苏库马语，约120个民族中最大者的语言（约16%）；没有一种语言是多数或大多数人的母语，以斯瓦希里语为母语者无统计'))

# --- Kenya (P01200): the peoples of the census of 2019 (D3)
KE = S('kenya_census_2019')
if D3_LANG_FROM_PEOPLES:
    for val, band, pct, en, zh in [
            ('lang.gikuyu', 'minor', 17.1, 'Gikuyu, of the Kikuyu (17.1% in 2019)', '基库尤语，基库尤人的语言（2019年占17.1%）'),
            ('lang.luhya', 'minor', 14.3, 'Luhya, of the Luhya (14.3%)', '卢希亚语，卢希亚人的语言（占14.3%）'),
            ('lang.kalenjin', 'minor', 13.4, 'Kalenjin, of the Kalenjin (13.4%)', '卡伦金语，卡伦金人的语言（占13.4%）'),
            ('lang.dholuo', 'minor', 10.7, 'Dholuo, of the Luo (10.7%)', '卢奥语，卢奥人的语言（占10.7%）'),
            ('lang.kamba', 'small', 9.8, 'Kamba, of the Kamba (9.8%)', '坎巴语，坎巴人的语言（占9.8%）')]:
        add('P01200', 'language', val, band, src=KE, pct=pct, year='2019', note=px(en, zh))

# --- Horn of Africa
add('P01267', 'religion', 'rel.sunni_islam', 'predominant', src=W, note=('Sunni Muslims, about 94%', '逊尼派穆斯林，约占94%'))
add('P01267', 'language', 'lang.arabic', 'small', src=W, note=(
    'Spoken Arabic, the first language of about 9% (Ta\'izzi-Adeni Arabic about 59,000, Omani Arabic about 39,000)',
    '阿拉伯语口语，约9%人口的母语（塔伊兹-亚丁阿拉伯语约5.9万人，阿曼阿拉伯语约3.9万人）'))
for pid in ('P01320', 'P01343', 'P01224'):
    add(pid, 'language', 'lang.somali', 'predominant', src=W, note=(
        'Somali, the first language of almost everyone (Northern Somali about 60%, Maay about 20%, Benadiri about 18%); spoken '
        'Arabic the first language of very few', '索马里语，几乎所有人的母语（北部索马里语约60%，马伊语约20%，贝纳迪尔语约18%）；以阿拉伯语口语为母语者极少'))
for pid in ('P01320', 'P01343'):
    add(pid, 'religion', 'rel.sunni_islam', 'predominant', src=W, note=('Sunni Muslims, almost the whole population', '逊尼派穆斯林，几乎占全部人口'))
add('P01339', 'language', 'lang.tigrinya', 'major', src=W, pct=47.6, year='2006', note=(
    'Tigrinya, about 2.54 million first-language speakers (2006); spoken Arabic (Sudanese, Hadhrami, Hijazi) about 4%',
    '提格雷尼亚语，母语者约254万人（2006年）；阿拉伯语口语（苏丹、哈德拉毛、汉志方言）约占4%'))
add('P01339', 'language', 'lang.tigre', 'minor', src=W, pct=19.7, year='2006', note=(
    'Tigre, about 1.05 million speakers (2006)', '提格雷语，约105万人（2006年）'))
add('P01332', 'language', 'lang.malagasy', 'predominant', src=W, note=(
    'Malagasy, spoken throughout the island and the language of almost every home', '马尔加什语，通行全岛，几乎是所有家庭的语言'))
for val, band, en, zh in [
        ('lang.dinka', 'major', 'Dinka, about 4.5 million speakers', '丁卡语，约450万人'),
        ('lang.nuer', 'minor', 'Nuer, about 1.8 million', '努尔语，约180万人'),
        ('lang.shilluk', 'small', 'Shilluk, about 920,000', '希卢克语，约92万人')]:
    add('P01354', 'language', val, band, src=W, note=(en, zh))

# --- Cameroon (P01169): regional groupings (D3)
if D3_LANG_FROM_PEOPLES:
    for val, band, en, zh in [
            ('lang.grassfields', 'major', 'The Grassfields languages of the western highlanders (Bamileke, Bamum, Tikar; about '
             'a third)', '西部高地居民的草原诸语言（巴米累克、巴穆姆、蒂卡尔；约三分之一）'),
            ('lang.bantu', 'major', 'Bantu languages of the coastal and southern forest peoples (Duala, Bassa, Beti-Pahuin, '
             'Bulu, Fang; about three-tenths)', '沿海与南部森林民族的班图诸语言（杜阿拉、巴萨、贝蒂-帕温、布卢、芳；约十分之三）'),
            ('lang.fula', 'minor', 'Fulfulde of the Fulani of the north (about a tenth)', '北部富拉尼人的富尔富尔德语（约十分之一）')]:
        add('P01169', 'language', val, band, src=W, note=px(en, zh))

# --- West Africa
add('P00922', 'ethnic_group', 'eth.hausa', 'majority', src=W, note=lit(
    'The Hausa of the emirates of Hausaland, the bulk of the caliphate\'s 10-20 million', '豪萨地区各埃米尔国的豪萨人，占哈里发国一千万至两千万人口的大部分'))
add('P00922', 'ethnic_group', 'eth.fula', 'minor', src=W, note=lit(
    'The Fulani of the jihad and the emirs\' houses, with the pastoral Fulani', '发动圣战的富拉尼人与埃米尔家族，及游牧的富拉尼人'))
add('P00922', 'religion', 'rel.sunni_islam', 'majority', src=W, note=lit(
    'Sunni Muslims; the enslaved, a quarter to a half of the population, and the peoples of the southern emirates were in part '
    'not Muslim', '逊尼派穆斯林；占人口四分之一至一半的奴隶与南部各埃米尔国的民族部分不信伊斯兰教'))
if D3_LANG_FROM_PEOPLES:
    add('P01000', 'language', 'lang.kpelle', 'major', src=W, note=px(
        'Kpelle, of the largest people (20.2% in 2022); English and the Liberian Kreyol the first language of the coastal towns',
        '克佩尔语，最大民族的语言（2022年占20.2%）；沿海城镇以英语与利比里亚克里奥尔语为母语'))
for val, band, pct, en, zh in [
        ('lang.fula', 'major', 34.6, 'Pular (Fula), dominant in Middle Guinea', '普拉尔语（富拉语），通行于中几内亚'),
        ('lang.maninka', 'major', 24.9, 'Maninka, dominant in Upper Guinea', '马宁卡语，通行于上几内亚'),
        ('lang.susu', 'minor', 17.7, 'Susu, dominant in Lower Guinea and the plurality of Conakry', '苏苏语，通行于下几内亚，科纳克里的最大语言')]:
    add('P01158', 'language', val, band, src=W, pct=pct, note=(en, zh))
add('P01168', 'religion', 'rel.sunni_islam', 'predominant', src=W, note=('Sunni Muslims (Maliki), almost the whole population', '逊尼派穆斯林（马立克派），几乎占全部人口'))
for val, band, pct, en, zh in [
        ('lang.mandinka', 'major', 38, 'Mandinka, the first language of 38%', '曼丁戈语，38%人口的母语'),
        ('lang.fula', 'major', 21, 'Pulaar (Fula), 21%', '普拉尔语（富拉语），占21%'),
        ('lang.wolof', 'minor', 18, 'Wolof, 18%', '沃洛夫语，占18%'),
        ('lang.soninke', 'small', 9, 'Soninke, 9%', '索宁克语，占9%')]:
    add('P01231', 'language', val, band, src=W, pct=pct, note=(en, zh))
if D3_LANG_FROM_PEOPLES:
    for val, band, en, zh in [
            ('lang.temne', 'major', 'Temne, of the Temne of the north (about three-tenths)', '滕姆尼语，北部滕姆尼人的语言（约十分之三）'),
            ('lang.mende', 'major', 'Mende, the mother tongue of 31%', '门德语，31%人口的母语')]:
        add('P01237', 'language', val, band, src=W, note=px(en, zh))
add('P01237', 'language', 'lang.krio', 'minor', src=W, pct=10.5, note=(
    'Krio, the mother tongue of 10.5% and the lingua franca of nine-tenths', '克里奥语，10.5%人口的母语，九成人口的通用语'))
if D3_LANG_FROM_PEOPLES:
    for val, band, pct, en, zh in [
            ('lang.fula', 'major', 28.5, 'Fula, of the Fulani (28.5%)', '富拉语，富拉尼人的语言（占28.5%）'),
            ('lang.balanta', 'major', 22.5, 'Balanta, of the Balanta (22.5%)', '巴兰塔语，巴兰塔人的语言（占22.5%）'),
            ('lang.mandinka', 'minor', 14.7, 'Mandinka, of the Mandinga (14.7%); Guinea-Bissau Creole (Kriol) the lingua '
             'franca of nine-tenths, its first-language share not counted', '曼丁戈语，曼丁加人的语言（占14.7%）；几内亚比绍克里奥尔语为九成人口的通用语，以其为母语者无统计')]:
        add('P01243', 'language', val, band, src=W, pct=pct, note=px(en, zh))
add('P01259', 'language', 'lang.kabuverdianu', 'predominant', src=W, note=(
    'Cape Verdean Creole (Kriolu), the first language of almost all Cape Verdeans; Portuguese the language of school and state',
    '佛得角克里奥尔语，几乎所有佛得角人的母语；葡萄牙语为学校与国家的语言'))

# --- Chad (P01170): the spoken-Arabic row (D5)
if D5_CHAD_FIX:
    r = row('P01170', 'language', 'lang.arabic', 'major', 1960)
    setrow(r, role='minor', end='', src=r['source'] or 'enwiki;enwiki_s546_demography',
           note_en='Chadian Arabic, the first language of about 12% (the lingua franca of 40-60%)',
           note_zh='乍得阿拉伯语，约12%人口的母语（为40%—60%人口的通用语）',
           reason='the first-language share, not the lingua franca (standards §7.1; S546 D5)')

# =============================================================== OCEANIA
AB = S('abs_census_language')
add('P01049', 'language', 'lang.english', 'predominant', 1942, 2005, ep=C, src=AB, note=(
    'English, the language of nearly every home before the migration of the 2000s', '英语，21世纪最初十年移民潮之前几乎是所有家庭的语言'))
add('P01049', 'language', 'lang.english', 'majority', 2006, None, sp=C, src=AB, pct=72.0, year='2021', note=(
    'English, the only language used at home by 72% (2021); Mandarin 2.7%, Arabic 1.4%', '英语，2021年72%人口在家只用英语；普通话占2.7%，阿拉伯语占1.4%'))
add('P01055', 'language', 'lang.english', 'predominant', src=W, note=lit(
    'English, the first language of the great majority; Māori the first language of few', '英语，绝大多数人的母语；以毛利语为母语者很少'))
add('P01256', 'language', 'lang.tok_pisin', 'minor', 2000, None, sp=C, src=W, note=lit(
    'Tok Pisin, the primary language of perhaps a million by the 2000s; the rest speak some 840 Papuan and Austronesian '
    'languages, none of them by a twentieth', '巴布亚皮钦语，21世纪初约一百万人以其为主要语言；其余人口使用约840种巴布亚与南岛语言，无一超过二十分之一'))
PC = S('pacific_censuses')
add('P01279', 'language', 'lang.oceanic', 'majority', src=PC, pct=63.2, year='2009', note=(
    'The indigenous Oceanic languages (138 of them), the first language of 63.2% in 2009', '138种本地大洋洲语言，2009年为63.2%人口的母语'))
add('P01279', 'language', 'lang.bislama', 'major', src=PC, note=(
    'Bislama, the first language of most of the rest, above all in Port Vila and Luganville (English 2%, French 1%)',
    '比斯拉马语，其余多数人的母语，以维拉港与卢甘维尔为主（英语占2%，法语占1%）'))
add('P01291', 'language', 'lang.fiji', 'major', 1987, 1995, ep=C, src=W, note=(
    'Fijian (iTaukei), of the indigenous Fijians (46% in 1986)', '斐济语，斐济原住民的语言（1986年占46%）'))
add('P01291', 'language', 'lang.fiji', 'majority', 1996, None, sp=C, src=W, note=(
    'Fijian, of the indigenous Fijians (about 54%)', '斐济语，斐济原住民的语言（约54%）'))
add('P01291', 'language', 'lang.fiji_hindi', 'major', src=W, note=(
    'Fiji Hindi, of the Indo-Fijians (37%)', '斐济印地语，印度裔斐济人的语言（占37%）'))
add('P01221', 'language', 'lang.nauruan', 'predominant', src=PC, pct=95.3, year='2011', note=(
    'Nauruan, the primary language of 95.3% (2011)', '瑙鲁语，2011年为95.3%人口的主要语言'))
add('P01276', 'language', 'lang.gilbertese', 'predominant', src=PC, note=(
    'Gilbertese, the language of the I-Kiribati (96.2% in 2015)', '基里巴斯语，基里巴斯人的语言（2015年占96.2%）'))
for val, band, en, zh in [
        ('lang.chuukese', 'major', 'Chuukese, about 45,900 speakers (the Chuukese 49.3%)', '丘克语，约4.59万人（丘克人占49.3%）'),
        ('lang.pohnpeian', 'major', 'Pohnpeian, about 30,000 (the Pohnpeians 29.8%)', '波纳佩语，约3万人（波纳佩人占29.8%）'),
        ('lang.kosraean', 'small', 'Kosraean, of the Kosraeans (6.3%)', '科斯雷语，科斯雷人的语言（占6.3%）')]:
    add('P01274', 'language', val, band, src=PC, note=(en, zh))
add('P01289', 'language', 'lang.marshallese', 'predominant', src=PC, pct=98.2, year='2006', note=(
    'Marshallese, 98.2% (2006)', '马绍尔语，2006年占98.2%'))
for val, band, pct, en, zh in [
        ('lang.palauan', 'majority', 65.2, 'Palauan, 65.2% (2015)', '帕劳语，2015年占65.2%'),
        ('lang.english', 'minor', 19.1, 'English, 19.1%', '英语，占19.1%'),
        ('lang.filipino', 'small', 9.9, 'Filipino, of the Filipino workers (9.9%)', '菲律宾语，菲律宾劳工的语言（占9.9%）')]:
    add('P01283', 'language', val, band, src=PC, pct=pct, year='2015', note=(en, zh))
add('P01189', 'ethnic_group', 'eth.samoan', 'predominant', src=W, pct=96, note=('Samoans, 96%', '萨摩亚人，占96%'))
add('P01189', 'language', 'lang.samoan', 'predominant', src=W, note=('Samoan, the language of almost every home', '萨摩亚语，几乎是所有家庭的语言'))
add('P01230', 'language', 'lang.tongan', 'predominant', src=W, note=('Tongan, of the Tongans (over 98%)', '汤加语，汤加人的语言（占98%以上）'))
add('P01206', 'language', 'lang.rarotongan', 'majority', src=PC, note=lit(
    'Cook Islands Māori, spoken by 76.2% (2016); the Pukapukans speak their own language', '库克群岛毛利语，2016年76.2%的人口使用；普卡普卡人另有其语言'))
add('P01247', 'ethnic_group', 'eth.niuean', 'predominant', src=PC, note=lit(
    'Niueans, the great majority of the island\'s residents', '纽埃人，占岛上居民的绝大多数'))
add('P01247', 'language', 'lang.niuean', 'predominant', 1974, 1999, ep=C, src=PC, pct=97.4, year='1991', note=(
    'Niuean, spoken by 97.4% (1991)', '纽埃语，1991年97.4%的人口使用'))
add('P01247', 'language', 'lang.niuean', 'majority', 2000, None, sp=C, src=W, note=lit(
    'Niuean, spoken by about three-quarters in the 2010s (46% Niuean only, 30% Niuean and English)', '纽埃语，21世纪10年代约四分之三的人口使用（只说纽埃语者46%，兼说英语者30%）'))
add('P01272', 'language', 'lang.tuvaluan', 'predominant', src=W, note=('Tuvaluan', '图瓦卢语'))
add('P01272', 'language', 'lang.gilbertese', 'small', src=W, pct=5.6, note=(
    'Gilbertese of Nui, of the Micronesians (about 5.6%)', '努伊岛的基里巴斯语，密克罗尼西亚人的语言（约5.6%）'))

# =============================================================== THE AMERICAS
SPN = ('Spanish, the first language of almost everyone', '西班牙语，几乎所有人的母语')
for pid in ('P01210', 'P01159', 'P00959', 'P00971', 'P01342', 'P01022'):
    add(pid, 'language', 'lang.spanish', 'predominant', src=W, note=SPN)
add('P01045', 'language', 'lang.spanish', 'predominant', src=W, pct=99.2, note=(
    'Spanish, spoken by 99.2%; some 850,000 speak an Amerindian language', '西班牙语，99.2%的人口使用；约85万人说美洲原住民语言'))
add('P01046', 'language', 'lang.portuguese', 'predominant', src=W, note=(
    'Portuguese, the first language of nearly all (German, Italian and Japanese in immigrant communities)', '葡萄牙语，几乎所有人的母语（德语、意大利语与日语通行于移民社区）'))
add('P01022', 'ethnic_group', 'eth.blanco', 'majority', 1895, None, sp=C, src=W, note=lit(
    'Of European descent, a majority by all studies after the mass immigration (a quarter of the people foreign-born in 1895); '
    'the census asks no race question', '欧洲裔，大规模移民之后（1895年四分之一人口生于国外）各项研究均认为占多数；人口普查不设种族问题'))
add('P00975', 'language', 'lang.spanish', 'majority', 1830, 1949, ep=C, src=W, note=lit(
    'Spanish; about 30% of the people did not speak it in the 19th century', '西班牙语；19世纪约30%的人口不会说西班牙语'))
add('P00975', 'language', 'lang.spanish', 'predominant', 1950, None, sp=C, src=W, pct=97.0, year='2022', note=(
    'Spanish, 97.0% (2022 census); indigenous languages 3.2%, Kichwa four-fifths of them', '西班牙语，2022年人口普查占97.0%；原住民语言占3.2%，其中五分之四为基丘亚语'))
add('P00975', 'language', 'lang.quechuan', 'major', 1830, 1949, ep=C, src=W, note=lit(
    'Kichwa of the highland Indians', '高原原住民的基丘亚语'))
add('P00975', 'language', 'lang.quechuan', 'minor', 1950, 1989, sp=C, ep=C, src=W, note=lit(
    'Kichwa, receding before Spanish', '基丘亚语，为西班牙语所取代而逐渐减少'))
PE = S('inei_peru_census')
add('P00992', 'language', 'lang.quechuan', 'majority', 1838, 1899, ep=C, src=PE, note=lit(
    'Quechua, the language of the Indian majority (57.6% Indians at the census of 1876); Quechua remained the majority language '
    'of the highlands until the mid-20th century', '克丘亚语，原住民多数的语言（1876年人口普查原住民占57.6%）；直到20世纪中叶仍是高原多数人的语言'))
add('P00992', 'language', 'lang.quechuan', 'major', 1900, 1984, sp=C, ep=C, src=PE, note=lit(
    'Quechua (Indians 41% at the census of 1940)', '克丘亚语（1940年人口普查原住民占41%）'))
add('P00992', 'language', 'lang.quechuan', 'minor', 1985, None, sp=C, src=PE, pct=13.9, year='2017', note=(
    'Quechua, the mother tongue of 13.9% (2017); Aymara 1.7%', '克丘亚语，2017年为13.9%人口的母语；艾马拉语占1.7%'))
add('P00992', 'language', 'lang.spanish', 'major', 1838, 1929, ep=C, src=PE, note=lit(
    'Spanish of the coast and the towns', '沿海与城镇的西班牙语'))
add('P00992', 'language', 'lang.spanish', 'majority', 1930, 1989, sp=C, ep=C, src=PE, note=lit(
    'Spanish, spreading with the migration to the coast and Lima from the 1940s', '西班牙语，随20世纪40年代起向沿海与利马的移民而扩展'))
add('P00992', 'language', 'lang.spanish', 'predominant', 1990, None, sp=C, src=PE, pct=82.6, year='2017', note=(
    'Spanish, the mother tongue of 82.6% (2017)', '西班牙语，2017年为82.6%人口的母语'))
BO = S('ine_bolivia_census')
add('P00989', 'language', 'lang.spanish', 'major', 1825, 1975, ep=C, src=BO, note=lit(
    'Spanish of the towns, the whites and the mestizos', '城镇、白人与梅斯蒂索人的西班牙语'))
add('P00989', 'language', 'lang.spanish', 'majority', 1976, None, sp=C, src=BO, note=(
    'Spanish, the first language of about four-fifths by 2024 (Quechua 13.1%, Aymara 7.3%, Guaraní 0.4%)',
    '西班牙语，至2024年约五分之四人口的母语（克丘亚语13.1%，艾马拉语7.3%，瓜拉尼语0.4%）'))
add('P00989', 'language', 'lang.quechuan', 'major', 1825, 1989, ep=C, src=BO, note=lit(
    'Quechua of the valleys of Cochabamba, Chuquisaca and Potosí', '科恰班巴、丘基萨卡与波托西河谷的克丘亚语'))
add('P00989', 'language', 'lang.quechuan', 'minor', 1990, None, sp=C, src=BO, pct=13.1, year='2024', note=(
    'Quechua, the first language of 13.1% (2024)', '克丘亚语，2024年为13.1%人口的母语'))
add('P00989', 'language', 'lang.aymara', 'major', 1825, 1949, ep=C, src=BO, note=lit(
    'Aymara of the high plateau of La Paz and Oruro', '拉巴斯与奥鲁罗高原的艾马拉语'))
add('P00989', 'language', 'lang.aymara', 'minor', 1950, 2009, sp=C, ep=C, src=BO, note=lit('Aymara', '艾马拉语'))
add('P00989', 'language', 'lang.aymara', 'small', 2010, None, sp=C, src=BO, pct=7.3, year='2024', note=(
    'Aymara, the first language of 7.3% (2024)', '艾马拉语，2024年为7.3%人口的母语'))
PY = S('ine_paraguay_census_2012')
add('P00940', 'language', 'lang.guarani', 'predominant', 1813, 1949, ep=C, src=PY, note=lit(
    'Guaraní, the language of nine-tenths, mestizo and indigenous', '瓜拉尼语，九成人口的语言，包括梅斯蒂索人与原住民'))
add('P00940', 'language', 'lang.guarani', 'majority', 1950, None, sp=C, src=PY, note=(
    'Guaraní: the only home language of 34% and, with Spanish, of another 46.3% (2012; the bilingual homes split evenly '
    'between the two)', '瓜拉尼语：2012年34%的家庭只说瓜拉尼语，另有46.3%兼说西班牙语（双语家庭在两种语言之间平分计算）'))
add('P00940', 'language', 'lang.spanish', 'minor', 1813, 1949, ep=C, src=PY, note=lit(
    'Spanish of the educated and the capital', '受教育者与首都居民的西班牙语'))
add('P00940', 'language', 'lang.spanish', 'major', 1950, None, sp=C, src=PY, note=(
    'Spanish: the only home language of 15.3% and, with Guaraní, of another 46.3% (2012)', '西班牙语：2012年15.3%的家庭只说西班牙语，另有46.3%兼说瓜拉尼语'))
add('P00715', 'religion', 'rel.inca_religion', 'predominant', src=W, note=lit(
    'The Andean religion of the huacas and the ancestors, with the state cult of Inti over it', '以瓦卡与祖先崇拜为核心的安第斯宗教，其上为国家的印蒂太阳崇拜'))

# =============================================================== COLONIAL SCREEN (standards v1.87 §7.1; S545 §5)
HOME = 'a home row (standards v1.87 §7.1, S546 D1)'
EMP = 'a row of the empire with its colonies (standards v1.87 §7.1, S546 D1)'

# --- Crown of Castile (P00579): home = Castile, from 1716 Spain; empire = with the Indies and the Philippines
CA = 'P00579'
r = row(CA, 'ethnic_group', 'eth.spaniard', 'major', 1230)
setrow(r, role='predominant', note_en='Castilians and the other peoples of Spain (Galicians, Basques, Asturleonese; the Catalans '
       'and Valencians from 1716); the Indies in the rows with colonies',
       note_zh='卡斯蒂利亚人与西班牙其他民族（加利西亚人、巴斯克人、阿斯图里亚斯-莱昂人；1716年起含加泰罗尼亚人与巴伦西亚人）；西属美洲见含殖民地的数据',
       reason=HOME)
r = row(CA, 'language', 'lang.spanish', 'majority', 1230)
setrow(r, note_en='Castilian (Spanish), with Galician, Basque and Asturleonese in the kingdom and Catalan from 1716; the Indies in '
       'the rows with colonies', note_zh='卡斯蒂利亚语（西班牙语），王国内另有加利西亚语、巴斯克语与阿斯图里亚斯-莱昂语，1716年起另有加泰罗尼亚语；西属美洲见含殖民地的数据',
       reason=HOME)
add(CA, 'language', 'lang.galician', 'minor', src=W, note=lit('Galician, about a tenth of the Crown\'s people', '加利西亚语，约占王国人口十分之一'))
add(CA, 'language', 'lang.catalan', 'minor', 1716, None, src=W, note=lit(
    'Catalan of Catalonia, Valencia and the Balearics after the Nueva Planta decrees (about a sixth of Spain in 1797)',
    '《新基本法令》之后加泰罗尼亚、巴伦西亚与巴利阿里群岛的加泰罗尼亚语（1797年约占西班牙六分之一）'))
add(CA, 'religion', 'rel.catholicism', 'majority', 1230, 1501, src=W, note=lit(
    'Catholics, with the Mudéjars and the Jews', '天主教徒，另有穆德哈尔人与犹太人'))
add(CA, 'religion', 'rel.catholicism', 'predominant', 1502, None, src=W, note=lit(
    'Catholics after the expulsion of the Jews (1492) and the forced conversion of the Muslims (1502)', '驱逐犹太人（1492年）与强迫穆斯林改宗（1502年）之后的天主教徒'))
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.indigena', 'majority', 1521, 1599, 'The Indians of New Spain and Peru, the majority of the whole '
         'until the epidemics', '新西班牙与秘鲁的印第安人，瘟疫之前占全体的多数'),
        ('ethnic_group', 'eth.indigena', 'major', 1600, 1823, 'The Indians of the Indies, about 7.5 of 29 million about 1800',
         '西属美洲的印第安人，1800年前后约占2900万人中的750万'),
        ('ethnic_group', 'eth.spaniard', 'major', 1521, 1823, 'Spaniards of Spain and the criollos of the Indies',
         '西班牙本土的西班牙人与西属美洲的克里奥约人'),
        ('ethnic_group', 'eth.spaniard', 'majority', 1824, 1873, 'Spaniards of Spain, Cuba and Puerto Rico after the loss of '
         'the mainland', '失去美洲大陆之后西班牙本土、古巴与波多黎各的西班牙人'),
        ('ethnic_group', 'eth.mestizo', 'minor', 1700, 1823, 'Mestizos and the other castas, about a sixth about 1800',
         '梅斯蒂索人与其他卡斯塔混血群体，1800年前后约占六分之一'),
        ('ethnic_group', 'eth.austronesian', 'small', 1750, 1823, 'The peoples of the Philippines', '菲律宾诸民族'),
        ('ethnic_group', 'eth.austronesian', 'minor', 1824, 1849, 'The peoples of the Philippines', '菲律宾诸民族'),
        ('ethnic_group', 'eth.austronesian', 'major', 1850, 1873, 'The peoples of the Philippines, about a fifth with 4.3 '
         'million in 1860', '菲律宾诸民族，1860年约430万人，约占五分之一'),
        ('language', 'lang.catalan', 'small', 1716, 1823, 'Catalan of Catalonia, Valencia and the Balearics',
         '加泰罗尼亚、巴伦西亚与巴利阿里群岛的加泰罗尼亚语'),
        ('language', 'lang.catalan', 'minor', 1824, 1873, 'Catalan, about an eighth after the loss of the mainland',
         '加泰罗尼亚语，失去美洲大陆之后约占八分之一'),
        ('language', 'lang.galician', 'small', 1824, 1873, 'Galician (Galicia 1.8 million in 1860)', '加利西亚语（1860年加利西亚180万人）'),
        ('religion', 'rel.american_indigenous', 'majority', 1521, 1559, 'The religions of Mesoamerica and the Andes before the '
         'mass baptisms', '大规模受洗之前中美洲与安第斯地区的宗教'),
        ('religion', 'rel.catholicism', 'major', 1521, 1559, 'Catholics of Castile and the first converts', '卡斯蒂利亚的天主教徒与最早的皈依者'),
        ('religion', 'rel.catholicism', 'predominant', 1560, 1873, 'Catholics: the Indians baptised by the 1560s, the old beliefs '
         'surviving within the new faith', '天主教徒：印第安人至16世纪60年代已受洗，旧信仰在新宗教中延续'),
        ('language', 'lang.spanish', 'major', 1521, 1749, 'Spanish', '西班牙语'),
        ('language', 'lang.spanish', 'majority', 1750, 1873, 'Spanish, with the mestizos and the hispanised Indians',
         '西班牙语，含梅斯蒂索人与西班牙化的印第安人'),
        ('language', 'lang.uto_aztecan', 'major', 1521, 1599, 'Nahuatl of central Mexico', '墨西哥中部的纳瓦特尔语'),
        ('language', 'lang.uto_aztecan', 'minor', 1600, 1749, 'Nahuatl', '纳瓦特尔语'),
        ('language', 'lang.uto_aztecan', 'small', 1750, 1823, 'Nahuatl', '纳瓦特尔语'),
        ('language', 'lang.quechuan', 'minor', 1532, 1749, 'Quechua of Peru, Charcas and Quito', '秘鲁、查尔卡斯与基多的克丘亚语'),
        ('language', 'lang.quechuan', 'small', 1750, 1824, 'Quechua', '克丘亚语'),
        ('language', 'lang.mayan', 'small', 1542, 1823, 'The Mayan languages of Yucatán and Guatemala', '尤卡坦与危地马拉的玛雅诸语言'),
        ('language', 'lang.central_philippine', 'minor', 1824, 1873, 'Tagalog, Cebuano and the other Central Philippine '
         'languages', '他加禄语、宿务语与其他中菲律宾诸语言')]:
    emp(CA, att, val, band, a_, b_, sp=C if a_ not in (1521, 1532, 1542, 1716) else '', src=CP, note=rec(en, zh))

# --- Kingdom of Portugal (P00528): home = Portugal; empire = with Brazil (to 1822) and Africa
PT = 'P00528'
r = row(PT, 'ethnic_group', 'eth.portuguese', 'majority', 1128)
setrow(r, role='predominant', note_en='The Portuguese of the kingdom (Madeira and the Azores included); Brazil and the African '
       'colonies in the rows with colonies', note_zh='王国内的葡萄牙人（含马德拉群岛与亚速尔群岛）；巴西与非洲殖民地见含殖民地的数据', reason=HOME)
add(PT, 'religion', 'rel.catholicism', 'majority', 1128, 1496, src=W, note=lit(
    'Catholics, with Muslim and Jewish communities', '天主教徒，另有穆斯林与犹太社群'))
add(PT, 'religion', 'rel.catholicism', 'predominant', 1497, None, src=W, note=lit(
    'Catholics after the expulsion and forced conversions of 1496-1497', '1496—1497年驱逐与强迫改宗之后的天主教徒'))
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.portuguese', 'majority', 1700, 1822, 'The Portuguese of Portugal and the whites of Brazil (Portugal '
         'about 2.8 million and Brazil about 1.7 million in the 1770s)', '葡萄牙本土的葡萄牙人与巴西白人（18世纪70年代葡萄牙约280万人，巴西约170万人）'),
        ('ethnic_group', 'eth.preto', 'minor', 1700, 1822, 'The enslaved and free Black people of Brazil', '巴西被奴役与自由的黑人'),
        ('ethnic_group', 'eth.pardo', 'small', 1700, 1822, 'The pardos of Brazil', '巴西的帕尔多人'),
        ('ethnic_group', 'eth.portuguese', 'majority', 1851, 1889, 'The Portuguese (Portugal 5.0 of about 8 million)', '葡萄牙人（约800万人中葡萄牙本土占500万）'),
        ('ethnic_group', 'eth.portuguese', 'major', 1890, 1910, 'The Portuguese (Portugal 6.0 of about 13 million)', '葡萄牙人（约1300万人中葡萄牙本土占600万）'),
        ('ethnic_group', 'eth.bantu', 'major', 1851, 1910, 'The Bantu peoples of Angola and Mozambique', '安哥拉与莫桑比克的班图诸民族'),
        ('religion', 'rel.catholicism', 'predominant', 1700, 1822, 'Catholics of Portugal and Brazil, the enslaved baptised',
         '葡萄牙与巴西的天主教徒，被奴役者亦已受洗'),
        ('religion', 'rel.catholicism', 'majority', 1851, 1889, 'Catholics of Portugal, Goa and Cape Verde', '葡萄牙、果阿与佛得角的天主教徒'),
        ('religion', 'rel.catholicism', 'major', 1890, 1910, 'Catholics of Portugal and the colonies', '葡萄牙与殖民地的天主教徒'),
        ('religion', 'rel.african_traditional', 'major', 1851, 1910, 'Traditional religions of Angola and Mozambique',
         '安哥拉与莫桑比克的传统宗教'),
        ('religion', 'rel.islam', 'small', 1890, 1910, 'Muslims of northern Mozambique and Guinea', '莫桑比克北部与几内亚的穆斯林'),
        ('language', 'lang.portuguese', 'majority', 1700, 1822, 'Portuguese; the língua geral and the African languages of Brazil '
         'each under a twentieth', '葡萄牙语；巴西的通用语与非洲诸语言各不足二十分之一'),
        ('language', 'lang.portuguese', 'majority', 1851, 1889, 'Portuguese', '葡萄牙语'),
        ('language', 'lang.portuguese', 'major', 1890, 1910, 'Portuguese', '葡萄牙语'),
        ('language', 'lang.bantu', 'major', 1851, 1910, 'The Bantu languages of Angola and Mozambique', '安哥拉与莫桑比克的班图诸语言')]:
    emp(PT, att, val, band, a_, b_, sp=C if a_ in (1700, 1851, 1890) else '', src=CP, note=rec(en, zh))

# --- Kingdom of England (P00487): home = England and Wales; empire = with Ireland (1603-1707)
EN = 'P00487'
for s_ in (1603, 1660):
    setrow(row(EN, 'ethnic_group', 'eth.english', 'majority', s_), scope='empire', reason=EMP)
    setrow(row(EN, 'ethnic_group', 'eth.irish', 'major', s_), scope='empire', reason=EMP)
add(EN, 'ethnic_group', 'eth.english', 'predominant', 1604, None, src=W, note=lit(
    'The English of England and Wales; Ireland in the rows with colonies', '英格兰与威尔士的英格兰人；爱尔兰见含殖民地的数据'))
add(EN, 'ethnic_group', 'eth.welsh', 'small', 1284, None, src=W, note=lit(
    'The Welsh after the conquest of Wales (1283), about 7% of England and Wales (360,000 of 5.6 million in 1641)',
    '征服威尔士（1283年）之后的威尔士人，约占英格兰与威尔士的7%（1641年560万人中占36万）'))
add(EN, 'language', 'lang.old_english', 'predominant', 1066, 1149, ep=C, src=W, note=lit(
    'Old English; Anglo-Norman French the language of the conquerors, a few per cent', '古英语；征服者的盎格鲁-诺曼法语仅占百分之几'))
add(EN, 'language', 'lang.middle_english', 'predominant', 1150, 1499, sp=C, ep=C, src=W, note=lit('Middle English', '中古英语'))
add(EN, 'language', 'lang.english', 'predominant', 1500, None, sp=C, src=W, note=lit(
    'Early Modern English; Ireland in the rows with colonies', '早期现代英语；爱尔兰见含殖民地的数据'))
add(EN, 'language', 'lang.welsh', 'small', 1284, None, src=W, note=lit('Welsh', '威尔士语'))
add(EN, 'religion', 'rel.catholicism', 'predominant', 1066, 1558, src=W, note=lit(
    'Catholics, the Henrician and Edwardian changes included', '天主教徒，亨利八世与爱德华六世的变革期间亦然'))
add(EN, 'religion', 'rel.protestantism', 'predominant', 1559, None, src=W, note=lit(
    'Members of the Church of England from the Elizabethan settlement; the recusant Catholics under a twentieth by 1600 and '
    'the Dissenters after 1662 a few per cent', '伊丽莎白宗教和解之后的英格兰国教会成员；1600年前后拒绝从国教的天主教徒不足二十分之一，1662年后的不从国教者仅占百分之几'))
for s_, e_ in ((1603, 1649), (1660, 1707)):
    emp(EN, 'language', 'lang.english', 'majority', s_, e_, src=CP, note=rec(
        'English, about seven-tenths with Ireland', '英语，计入爱尔兰约占十分之七'))
    emp(EN, 'language', 'lang.irish', 'major', s_, e_, src=CP, note=rec(
        'Irish of the Kingdom of Ireland (about 1.9 of 7.5 million in 1641)', '爱尔兰王国的爱尔兰语（1641年750万人中约190万）'))
    emp(EN, 'religion', 'rel.protestantism', 'majority', s_, e_, src=CP, note=rec(
        'Protestants of England, Wales and the Irish plantations', '英格兰、威尔士与爱尔兰殖民垦区的新教徒'))
    emp(EN, 'religion', 'rel.catholicism', 'major', s_, e_, src=CP, note=rec(
        'Catholics, above all the Irish', '天主教徒，以爱尔兰人为主'))

# --- Dutch Republic (P00812): home rows; empire 1648-1795 with the Company's lands
NL = 'P00812'
add(NL, 'language', 'lang.dutch', 'predominant', src=W, note=lit('Dutch, with Frisian in Friesland', '荷兰语，弗里斯兰另有弗里斯兰语'))
add(NL, 'religion', 'rel.protestantism', 'majority', 1648, None, src=W, note=lit(
    'Protestants: the Reformed public church with the Lutherans and Mennonites, about three-fifths', '新教徒：公共的归正会与路德宗、门诺派，约占五分之三'))
add(NL, 'religion', 'rel.catholicism', 'major', 1648, None, src=W, note=lit(
    'Catholics, tolerated without public worship, about a third', '天主教徒，受到容忍但不得公开礼拜，约占三分之一'))
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.dutch', 'majority', 1648, 1712, 'The Dutch (the provinces about 1.9 of 2.8 million in 1700)', '荷兰人（1700年280万人中各省约占190万）'),
        ('ethnic_group', 'eth.dutch', 'major', 1713, 1795, 'The Dutch (the provinces about 2.0 of 5.2 million in 1770)', '荷兰人（1770年520万人中各省约占200万）'),
        ('ethnic_group', 'eth.austronesian', 'minor', 1648, 1712, 'The Javanese, Moluccans and other peoples of the Company\'s lands', '公司领地上的爪哇人、马鲁古人与其他民族'),
        ('ethnic_group', 'eth.austronesian', 'major', 1713, 1795, 'The Javanese, Sundanese, Madurese and other peoples of the '
         'Company\'s lands after the cessions of Mataram (1743, 1755); the Sinhalese and Tamils of the Ceylon coast not separated',
         '马打蓝割让（1743年、1755年）之后公司领地上的爪哇人、巽他人、马都拉人与其他民族；锡兰沿海的僧伽罗人与泰米尔人未单列'),
        ('language', 'lang.dutch', 'majority', 1648, 1712, 'Dutch', '荷兰语'),
        ('language', 'lang.dutch', 'major', 1713, 1795, 'Dutch', '荷兰语'),
        ('language', 'lang.austronesian', 'minor', 1648, 1712, 'Javanese, Malay and the languages of the Moluccas', '爪哇语、马来语与马鲁古诸语言'),
        ('language', 'lang.austronesian', 'major', 1713, 1795, 'Javanese, Sundanese, Madurese and Malay', '爪哇语、巽他语、马都拉语与马来语'),
        ('religion', 'rel.protestantism', 'major', 1648, 1795, 'Protestants of the provinces', '各省的新教徒'),
        ('religion', 'rel.catholicism', 'major', 1648, 1712, 'Catholics of the provinces', '各省的天主教徒'),
        ('religion', 'rel.catholicism', 'minor', 1713, 1795, 'Catholics of the provinces', '各省的天主教徒'),
        ('religion', 'rel.islam', 'minor', 1648, 1712, 'Muslims of the Company\'s lands', '公司领地上的穆斯林'),
        ('religion', 'rel.islam', 'major', 1713, 1795, 'Muslims of Java and the other Company\'s lands', '爪哇与公司其他领地上的穆斯林')]:
    emp(NL, att, val, band, a_, b_, sp=C, src=CP, note=rec(en, zh))

# --- United States (P00895): empire 1901-1946 with the Philippines and Puerto Rico
US = 'P00895'
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.white_american', 'majority', 1901, 1946, 'Whites, about 79% with the Philippines and Puerto Rico '
         '(118 of 150 million in 1940)', '白人，计入菲律宾与波多黎各约占79%（1940年1.5亿人中占1.18亿）'),
        ('ethnic_group', 'eth.african_american', 'minor', 1901, 1909, 'African Americans', '非洲裔美国人'),
        ('ethnic_group', 'eth.african_american', 'small', 1910, 1946, 'African Americans', '非洲裔美国人'),
        ('ethnic_group', 'eth.austronesian', 'small', 1901, 1920, 'The peoples of the Philippines (7.6 million in 1903)', '菲律宾诸民族（1903年760万人）'),
        ('ethnic_group', 'eth.austronesian', 'minor', 1921, 1946, 'The peoples of the Philippines (16.0 million in 1939)', '菲律宾诸民族（1939年1600万人）'),
        ('language', 'lang.english', 'majority', 1901, 1946, 'English', '英语'),
        ('language', 'lang.central_philippine', 'small', 1901, 1946, 'Tagalog, Cebuano and the other Central Philippine languages',
         '他加禄语、宿务语与其他中菲律宾诸语言'),
        ('religion', 'rel.protestantism', 'majority', 1901, 1946, 'Protestants', '新教徒'),
        ('religion', 'rel.catholicism', 'major', 1901, 1946, 'Catholics of the United States, the Philippines and Puerto Rico',
         '美国、菲律宾与波多黎各的天主教徒')]:
    emp(US, att, val, band, a_, b_, sp=C if a_ in (1910, 1921) else '', src=CP, note=rec(en, zh))

# --- Kingdom of Italy (P00870): empire 1936-1941 with Italian East Africa and Libya
IT = 'P00870'
for att, val, band, en, zh in [
        ('ethnic_group', 'eth.italian', 'majority', 'Italians, about three-quarters (42.4 of about 56 million)', '意大利人，约占四分之三（约5600万人中占4240万）'),
        ('ethnic_group', 'eth.cushitic_peoples', 'minor', 'The Oromo, Somali, Sidama, Afar and other Cushitic peoples of East Africa',
         '东非的奥罗莫人、索马里人、锡达马人、阿法尔人与其他库希特民族'),
        ('ethnic_group', 'eth.semitic_peoples', 'small', 'The Amhara and Tigrinya, and the Arabs of Libya', '阿姆哈拉人与提格雷尼亚人，及利比亚的阿拉伯人'),
        ('language', 'lang.italian', 'majority', 'Italian and the regional languages of Italy', '意大利语与意大利各地方语言'),
        ('language', 'lang.cushitic', 'minor', 'Oromo, Somali and the other Cushitic languages', '奥罗莫语、索马里语与其他库希特语言'),
        ('language', 'lang.ethiosemitic', 'small', 'Amharic and Tigrinya', '阿姆哈拉语与提格雷尼亚语'),
        ('religion', 'rel.catholicism', 'majority', 'Catholics, about three-quarters', '天主教徒，约占四分之三'),
        ('religion', 'rel.sunni_islam', 'minor', 'Sunni Muslims of Libya, Somalia, Eritrea and Ethiopia', '利比亚、索马里、厄立特里亚与埃塞俄比亚的逊尼派穆斯林'),
        ('religion', 'rel.oriental_orthodoxy', 'small', 'Orthodox Christians of Ethiopia and Eritrea', '埃塞俄比亚与厄立特里亚的正统派基督徒')]:
    emp(IT, att, val, band, 1936, 1941, src=CP, note=rec(en, zh))

# --- Australia (P01049): empire 1942-1975 with Papua and New Guinea
AU = 'P01049'
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.english', 'major', 1942, 1975, 'English and the other peoples of British descent', '英格兰人及其他不列颠裔'),
        ('ethnic_group', 'eth.papuan', 'minor', 1942, 1975, 'The peoples of Papua and New Guinea (2.2 million in 1966)', '巴布亚与新几内亚的诸民族（1966年220万人）'),
        ('language', 'lang.english', 'predominant', 1942, 1959, 'English', '英语'),
        ('language', 'lang.english', 'majority', 1960, 1975, 'English', '英语'),
        ('language', 'lang.trans_new_guinea', 'minor', 1942, 1975, 'The Trans–New Guinea languages of the highlands and the '
         'mainland, about two-thirds of New Guinea\'s people', '高地与本岛的跨新几内亚诸语言，约占新几内亚人口三分之二'),
        ('religion', 'rel.christianity', 'majority', 1942, 1975, 'Christians of Australia and the missions of New Guinea', '澳大利亚的基督徒与新几内亚的传教区'),
        ('religion', 'rel.austronesian_pacific', 'small', 1942, 1959, 'Traditional religions of the New Guinea highlands', '新几内亚高地的传统宗教')]:
    emp(AU, att, val, band, a_, b_, sp=C if a_ == 1960 else '', ep=C if b_ == 1959 else '', src=CP, note=rec(en, zh))
# =============================================================== primary rows (standards §7.5), as S541-S544 (home rows only)
STATUS = {'language': ('official', 'liturgical'), 'ethnic_group': ('ruling',), 'religion': ('official', 'ruling')}


def years(r, pid):
    a, b = yrs(r, pid)
    return b - a + 1


changed_primary = []
for pid, att in sorted(touched):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att]
    cur = [r for r in rs if r['is_primary'] == 'true']
    if [r for r in rs if r['role'] in STATUS[att]]:
        continue                                      # a status row stays primary (unchanged by this session)
    prevs = [r for r in rs if r['role'] in BANDS and not r['scope']]
    if not prevs:
        continue
    top = min(BANDS.index(r['role']) for r in prevs)
    tops = [r for r in prevs if BANDS.index(r['role']) == top]
    tot = collections.Counter()
    for r in tops:
        tot[r['value_id']] += years(r, pid)
    pct = collections.defaultdict(float)
    for r in tops:
        pct[r['value_id']] = max(pct[r['value_id']], float(r['share_pct'] or 0))
    keep = cur[0]['value_id'] if len(cur) == 1 and cur[0]['role'] == BANDS[top] and not cur[0]['scope'] else ''
    best_val = max(sorted(tot), key=lambda v: (tot[v], v == keep, pct[v]))
    if keep == best_val:
        continue
    new = sorted([r for r in tops if r['value_id'] == best_val], key=lambda r: -years(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            setrow(r, is_primary=want, reason='primary row by standards §7.5 after the Tier A fill (S546)')
    changed_primary.append((pid, att, new['value_id'], new['role'], new['start']))

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)

if not DRY:
    d.save()
