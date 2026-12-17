"""S545 - P11-5b: the home/empire scope of the prevalence bands (S544 D2 c), then the Tier A fill of West Europe and the
colonial powers (block 3 part 2; S538 D4 a, S544 D1 a).

Part 1 - scope (schema v1.34, standards v1.86 §7.1). polity_attributes gains the column `scope`: empty = the home country
(the territory the measures count, less the land under a colony, protectorate, mandate, lease, trust territory or condominium
row of administrations.csv); `empire` = the home country with those dependencies, the territory of the Population grade.
Empire rows are written only where the colonies move a band; in the years an axis's empire rows cover they are a complete
set of bands for the whole. Enum label attribute_scope.empire "With colonies" / 含殖民地. The Empire of Japan's colonial
rows (1895-1945) become empire rows; Yamato and Japanese predominant are written for the home islands.

Part 2 - fill. The 51 Tier A gaps of West Europe (the French regimes 843-, the United Kingdom, the Netherlands, Belgium,
Luxembourg, Monaco, Francia) and of the colonial powers elsewhere (German Empire, Spain 1873-1931, Portugal 1910-), home rows
first; then empire rows for the colonial powers whose colonies move a band. Stored rows that spoke of the colonies are
re-worded as home rows (Portugal, Spain 1873-1931, the French Fourth Republic's years in exile).
Rules as S541-S544 (standards §7.1): one row per band, a new row only where a value crosses a band, the crossing dated
`circa` between measurements; census and survey figures in share_pct/share_year; bands from narrative literature `probable`.

Choices (the D numbers of the report; switches below):
  D3  Empire rows reconstructed from the colonial totals of the Population notes (rough, `probable`) for France, the
      Netherlands, Belgium, Portugal, Spain and the German Empire; the colonial peoples of Africa as the groupings
      Bantu peoples / Atlantic-Congo peoples (and their language groupings) rather than people by people.
  D4  (Xuhui: b) The United Kingdom's empire rows on all three axes, as for the other empires: India's peoples and
      languages as the groupings Indo-Aryan and Dravidian, British Africa after 1947 as Atlantic-Congo.
  D5  Left unassessed: Francia's ethnic group; Monaco's language and its people before c. 2000; the United Kingdom's religion
      1961-2000 (no census question; surveys disagree); the Free French years 1940-1943 in both scopes.
Run from the repo root:  python changes/S545_P11_fill_block3b.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S545'
DRY = '--dry' in sys.argv
D3_EMPIRE_RECONSTRUCTED = True
D4_UK_ALL_AXES = True

d = Data('.', session=SES)
A = d.t['polity_attributes']
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else None))
BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']
cnt = collections.Counter()
touched = set()
skipped = []

# =============================================================== part 1: the scope label (vocab/enums)
E = d.t['vocab/enums']
if not any(e['field'] == 'attribute_scope' and e['value'] == 'empire' for e in E):
    E.append({'field': 'attribute_scope', 'value': 'empire', 'en': 'With colonies', 'zh': '含殖民地', 'sort': '1'})
    d._touch('vocab/enums')
    d._note('add_enum', 'attribute_scope.empire', 'vocab/enums: With colonies / 含殖民地 (schema v1.34, standards v1.86 §7.1)', '')
d._touch('polity_attributes')          # the new column `scope` is written for every row (empty = the home country)
d._note('add_column', 'polity_attributes.scope', 'polity_attributes: column scope added after role (schema v1.34; empty = the '
        'home country, empire = with the colonies; standards v1.86 §7.1, S544 D2 c)', '')

# =============================================================== sources
SRC = [
    ('enwiki_s545_demography', 'English and French Wikipedia: "Religion in France", "Religion en France", "Catholicisme en France", '
     '"Religion in the United Kingdom", "Religion in the Netherlands", "Demographics of the Netherlands", "Religion in Belgium", '
     '"Demographics of Luxembourg", "Languages of Luxembourg", "Religion in Luxembourg", "Demographics of Monaco", '
     '"German Empire", "German colonial empire", "Dutch East Indies", "Demographics of the Philippines" (census tables and '
     'survey figures with their references)', 'https://en.wikipedia.org/wiki/Religion_in_France', '2026-12-16',
     'Read through the MediaWiki pages; the census and survey figures quoted in the notes come from these tables'),
    ('census_france_1851_1872', 'Statistique générale de la France: the censuses of 1851, 1861, 1866 and 1872 with a question on '
     'religion', '', '2026-12-16', 'Read through enwiki "Religion in France" and frwiki "Religion en France"'),
    ('ifop_catholicism_france', 'IFOP surveys of religious self-identification in France, 1972-2009 (Catholics 87% in 1972, 64% '
     'in 2009), and the later national surveys (government data 2020, INED, Pew Research Center 2025)', '', '2026-12-16',
     'Read through frwiki "Catholicisme en France" and "Religion en France"'),
    ('uk_census_religion', 'Office for National Statistics, National Records of Scotland and NISRA: censuses of 2001, 2011 and '
     '2021-22, religion', 'https://www.ons.gov.uk/', '2026-12-16', 'Read through enwiki "Religion in the United Kingdom"'),
    ('uk_census_1801_1921', 'Censuses of Great Britain and Ireland, 1801-1921: population of England, Wales, Scotland and Ireland',
     '', '2026-12-16', 'The populations of the four countries (not re-read this session); the bands follow their shares'),
    ('cbs_netherlands', 'Statistics Netherlands (CBS): religious affiliation 1830-2024 (censuses to 1971, surveys after) and '
     'population by migration background 2010-2026', 'https://www.cbs.nl/', '2026-12-16',
     'Read through enwiki "Religion in the Netherlands" and "Demographics of the Netherlands"'),
    ('eurel_belgium', 'Eurel and Eurobarometer: religious affiliation in Belgium, 1981, 2009, 2015-2021; European Social Survey '
     '2002-2023', 'https://www.eurel.info/', '2026-12-16', 'Read through enwiki "Religion in Belgium"'),
    ('statec_luxembourg', 'STATEC: population by nationality (1 January 2026), censuses of 2011 and 2021 (main language)',
     'https://statistiques.public.lu/', '2026-12-16', 'Read through enwiki "Demographics of Luxembourg" and "Languages of '
     'Luxembourg"'),
    ('german_reich_statistics', 'Kaiserliches Statistisches Amt: confessions at the census of 1880, native languages of the '
     'citizens at the census of 1 December 1900, colonial population 1912', '', '2026-12-16',
     'Read through enwiki "German Empire" and "German colonial empire"'),
    ('colonial_population_notes', 'The colonial totals in the population notes of the phases (Colquhoun 1814; censuses of '
     'British India 1881-1941; Dutch East Indies census 1930; Philippine census 1887; French colonial counts 1896-1958; '
     'Belgian Congo and Portuguese colonial estimates), with the composition of each colony from the general literature',
     '', '2026-12-16', 'A reconstruction: the colonial shares are rough (stated in each note); the census of India religion '
     'totals and the 1930 composition of the Indies by group were not re-read this session'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
TERM_SRC = 'enwiki;enwiki_s545_demography'
d.add_term('languages', id='lang.old_french', en='Old French', zh='古法语', parent='lang.oil', note_en='', note_zh='',
           level='stage', iso639_3='fro', glottocode='oldf1239', wikidata='Q35222', source=TERM_SRC)
d.add_term('languages', id='lang.middle_french', en='Middle French', zh='中古法语', parent='lang.oil', note_en='', note_zh='',
           level='stage', iso639_3='frm', glottocode='midd1316', wikidata='Q1473289', source=TERM_SRC)
d.add_term('languages', id='lang.occitan', en='Occitan', zh='奥克语', parent='lang.romance', note_en='', note_zh='',
           level='language', iso639_3='oci', glottocode='occi1239', wikidata='Q14185', source=TERM_SRC)
d.add_term('languages', id='lang.madurese', en='Madurese', zh='马都拉语', parent='lang.austronesian', note_en='', note_zh='',
           level='language', iso639_3='mad', glottocode='nucl1460', wikidata='Q36213', source=TERM_SRC)
d.add_term('ethnic_groups', id='eth.madurese', en='Madurese', zh='马都拉人', parent='eth.austronesian', note_en='', note_zh='',
           level='people', wikidata='', source=TERM_SRC)
d.add_term('languages', id='lang.welsh', en='Welsh', zh='威尔士语', parent='lang.brittonic', note_en='', note_zh='',
           level='language', iso639_3='cym', glottocode='wels1247', wikidata='Q9309', source=TERM_SRC)
cnt['terms'] += 6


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
W = 'enwiki;enwiki_s545_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s545_demography') + k)
CP = S('colonial_population_notes')
C, PR = 'circa', 'probable'

# =============================================================== part 1: the Empire of Japan (S544 D2 c)
JP = 'P01032'
J = 'the empire with Taiwan (1895), Karafuto and Kwantung (1905) and Korea (1910)'
JZ = '含台湾（1895年）、库页岛南部与关东州（1905年）及朝鲜（1910年）的帝国'
for att, val, band, s in [('ethnic_group', 'eth.han', 'small', '1895'), ('ethnic_group', 'eth.korean', 'major', '1910'),
                          ('ethnic_group', 'eth.yamato', 'majority', '1910'), ('language', 'lang.southern_min', 'small', '1895'),
                          ('language', 'lang.korean', 'major', '1910'), ('language', 'lang.japanese', 'majority', '1910')]:
    setrow(row(JP, att, val, band, s), scope='empire', reason='a row of the empire with its colonies (standards v1.86 §7.1, S544 D2 c)')
for att, val, en, zh, en2, zh2 in [
        ('ethnic_group', 'eth.yamato', 'Yamato, of the home islands with Hokkaido and Okinawa (the Ainu and Ryukyuans few)',
         '大和民族，本土诸岛（含北海道与冲绳）的居民（阿伊努人与琉球人为数甚少）',
         'Yamato, still over four-fifths of the empire with Taiwan (Han of Taiwan about 6% in 1905)',
         '大和民族，加上台湾后仍占帝国人口八成以上（1905年台湾汉人约占6%）'),
        ('language', 'lang.japanese', 'Japanese, the first language of the home islands',
         '日语，本土诸岛居民的母语',
         'Japanese, still over four-fifths of the empire with Taiwan', '日语，加上台湾后仍占帝国人口八成以上')]:
    r = row(JP, att, val, 'predominant', '1868')
    setrow(r, end='1945', note_en=en, note_zh=zh, reason='the home country 1868-1945 (standards v1.86 §7.1, S544 D2 c)')
    add(JP, att, val, 'predominant', 1895, 1909, scope='empire', src=r['source'] or 'enwiki', note=(en2, zh2))

# =============================================================== WEST EUROPE: Francia and the Kingdom of France (843-1792)
add('P00225', 'religion', 'rel.catholicism', 'predominant', 500, 843, sp=C, src=W, note=lit(
    'Catholic Christianity, the faith of the Gallo-Roman majority and, after Clovis, of the Franks; pagan Frisians and Saxons on '
    'the north-eastern frontier until their conversion (8th century)',
    '天主教，高卢-罗马多数居民的宗教，克洛维之后亦为法兰克人的宗教；东北边疆的弗里西人与萨克森人至8世纪皈依前仍信多神教'))
FR = 'P00339'
add(FR, 'ethnic_group', 'eth.french', 'predominant', src=W, note=lit(
    'The French (West Franks); Bretons, Basques, Flemings, Alsatians, Catalans (from 1659) and Corsicans (from 1768) together '
    'under a fifth', '法兰西人（西法兰克人）；布列塔尼人、巴斯克人、佛拉芒人、阿尔萨斯人、加泰罗尼亚人（1659年起）与科西嘉人（1768年起）合计不足五分之一'))
OC = ('Occitan of Aquitaine, Gascony, Languedoc and Provence (the langue d\'oc)', '阿基坦、加斯科涅、朗格多克与普罗旺斯的奥克语')
add(FR, 'language', 'lang.old_french', 'majority', 843, 986, src=W, note=lit(
    'The Romance of northern Gaul (the langue d\'oïl)', '北部高卢的罗曼语（奥依语）'))
add(FR, 'language', 'lang.old_occitan', 'major', 843, 986, src=W, note=lit(
    OC[0] + ', counted with Aquitaine', OC[1] + '，阿基坦计入领土期间'))
add(FR, 'language', 'lang.old_french', 'predominant', 987, 1225, src=W, note=lit(
    'Old French: the lands the kings governed lay north of the langue d\'oc until Languedoc was taken (1226-1229)',
    '古法语：朗格多克归属王室（1226—1229年）之前，国王治理的地区都在奥克语区以北'))
add(FR, 'language', 'lang.old_french', 'majority', 1226, 1339, ep=C, src=W, note=lit('Old French', '古法语'))
add(FR, 'language', 'lang.middle_french', 'majority', 1340, 1609, sp=C, ep=C, src=W, note=lit('Middle French', '中古法语'))
add(FR, 'language', 'lang.french', 'majority', 1610, 1792, sp=C, src=W, note=lit(
    'French with its northern dialects; in the 1790s only about a fifth of the people spoke standard French well (Grégoire\'s '
    'survey)', '法语及其北部方言；18世纪90年代只有约五分之一的居民能说流利的标准法语（格雷古瓦调查）'))
add(FR, 'language', 'lang.old_occitan', 'major', 1226, 1499, ep=C, src=W, note=lit(
    OC[0] + ', about a third of the kingdom', OC[1] + '，约占王国人口三分之一'))
add(FR, 'language', 'lang.occitan', 'major', 1500, 1792, sp=C, src=W, note=lit(
    OC[0] + ', about a third of the kingdom in the 18th century', OC[1] + '，18世纪约占王国人口三分之一'))
add(FR, 'religion', 'rel.catholicism', 'predominant', src=W, note=lit(
    'Catholic Christianity; the Huguenots about a tenth at their height (1560s)', '天主教；胡格诺派鼎盛时（16世纪60年代）约占十分之一'))
add(FR, 'religion', 'rel.protestantism', 'minor', 1560, 1597, sp=C, src=W, note=lit(
    'Huguenots (Reformed), about two million at the outbreak of the Wars of Religion', '胡格诺派（归正宗），宗教战争爆发时约200万人'))
add(FR, 'religion', 'rel.protestantism', 'small', 1598, 1685, src=W, note=lit(
    'Huguenots under the Edict of Nantes (1598) until its revocation (1685)', '《南特敕令》（1598年）至其废除（1685年）期间的胡格诺派'))

# =============================================================== the French regimes 1792-1870 (home: metropolitan France)
FRL = ('French with its northern dialects', '法语及其北部方言')
for pid in ('P00904', 'P00920', 'P00949', 'P00972', 'P01001', 'P01008'):
    add(pid, 'religion', 'rel.catholicism', 'predominant', src=S('census_france_1851_1872'), note=lit(
        'Catholics, 97.6% at the censuses of 1851 and 1861; Protestants about 2%', '天主教徒，1851年与1861年人口普查占97.6%；新教徒约2%'))
for pid in ('P00949', 'P00972', 'P01001', 'P01008'):
    add(pid, 'language', 'lang.french', 'majority', src=W, note=lit(
        FRL[0] + '; in 1863 about 7.5 of 38 million spoke no French (the Duruy survey)', FRL[1] + '；1863年约3800万人中有750万人不会说法语（迪吕伊调查）'))
    add(pid, 'language', 'lang.occitan', 'major', src=W, note=lit(OC[0] + ', still the first language of most of the south',
                                                                    OC[1] + '，仍是南部多数居民的母语'))
for pid in ('P00949', 'P00972', 'P01008'):
    add(pid, 'ethnic_group', 'eth.french', 'predominant', src=W, note=lit(
        'The French; Bretons, Alsatians, Basques, Flemings, Catalans and Corsicans each under 5%',
        '法兰西人；布列塔尼人、阿尔萨斯人、巴斯克人、佛拉芒人、加泰罗尼亚人与科西嘉人各不足5%'))
FR1 = 'P00904'
add(FR1, 'language', 'lang.french', 'majority', src=W, note=lit(FRL[0], FRL[1]))
add(FR1, 'language', 'lang.occitan', 'major', src=W, note=lit(OC[0], OC[1]))
add(FR1, 'language', 'lang.german', 'small', 1797, 1804, src=W, note=lit(
    'German of Alsace, German Lorraine and the Rhineland (held from 1797, annexed 1801)', '阿尔萨斯、德语洛林及莱茵兰（1797年起控制，1801年吞并）的德语'))
FE = 'P00920'
add(FE, 'ethnic_group', 'eth.french', 'majority', src=W, note=lit(
    'The French, about two-thirds of the 44 million of the 130 departments in 1811', '法兰西人，约占1811年130个省4400万人口的三分之二'))
add(FE, 'ethnic_group', 'eth.italian', 'small', 1804, 1808, src=W, note=lit(
    'Italians of Piedmont, Liguria (1805) and Parma', '皮埃蒙特、利古里亚（1805年）与帕尔马的意大利人'))
add(FE, 'ethnic_group', 'eth.italian', 'minor', 1809, 1814, src=W, note=lit(
    'Italians, with Tuscany (1808) and Rome (1809): about 5 million', '意大利人，加上托斯卡纳（1808年）与罗马（1809年）约500万'))
add(FE, 'ethnic_group', 'eth.german', 'small', src=W, note=lit(
    'Germans of Alsace, the Rhineland and, 1810-1813, the Hanseatic departments', '阿尔萨斯、莱茵兰及汉萨诸省（1810—1813年）的德意志人'))
add(FE, 'language', 'lang.french', 'majority', 1804, 1809, src=W, note=lit(FRL[0], FRL[1]))
add(FE, 'language', 'lang.french', 'major', 1810, 1814, src=W, note=lit(
    FRL[0] + ', under half of the people once Holland, the Hanseatic towns and Rome were annexed', FRL[1] + '，吞并荷兰、汉萨诸城与罗马后不足半数'))
add(FE, 'language', 'lang.occitan', 'major', src=W, note=lit(OC[0], OC[1]))
add(FE, 'language', 'lang.italian', 'small', 1804, 1808, src=W, note=lit('Italian of Piedmont, Liguria and Parma', '皮埃蒙特、利古里亚与帕尔马的意大利语'))
add(FE, 'language', 'lang.italian', 'minor', 1809, 1814, src=W, note=lit('Italian, with Tuscany and Rome', '意大利语，含托斯卡纳与罗马'))
add(FE, 'language', 'lang.german', 'small', src=W, note=lit('German of Alsace, the Rhineland and the Hanseatic departments',
                                                            '阿尔萨斯、莱茵兰与汉萨诸省的德语'))
add(FE, 'language', 'lang.dutch', 'small', 1810, 1813, src=W, note=lit(
    'Dutch of Holland (annexed 1810) and Flemish of the Belgian departments', '荷兰（1810年吞并）的荷兰语与比利时诸省的佛拉芒语'))
add(FE, 'religion', 'rel.protestantism', 'small', 1810, 1813, src=W, note=lit(
    'Protestants of Holland, the Hanseatic departments, Alsace and the Cévennes', '荷兰、汉萨诸省、阿尔萨斯与塞文山区的新教徒'))

# --- empire rows 1845-1870 (Algeria): Islam crosses 5%
for pid, a_, en, zh in [('P00972', 1845, 'Muslims of Algeria, about 2 of 37.8 million in 1846', '阿尔及利亚穆斯林，1846年约占3780万中的200万'),
                        ('P01001', None, 'Muslims of Algeria, about 2.3 of 38.5 million in 1851', '阿尔及利亚穆斯林，1851年约占3850万中的230万'),
                        ('P01008', None, 'Muslims of Algeria, about 2.9 of 43.2 million in 1866', '阿尔及利亚穆斯林，1866年约占4320万中的290万')]:
    emp(pid, 'religion', 'rel.catholicism', 'predominant', a_, None, sp=C if a_ else '', src=CP, note=rec(
        'Catholics of France and the colonies', '法国本土与殖民地的天主教徒'))
    emp(pid, 'religion', 'rel.islam', 'small', a_, None, sp=C if a_ else '', src=CP, note=rec(en, zh))

# =============================================================== the Third Republic, the French State, the Fourth and Fifth Republics
F3 = 'P01033'
add(F3, 'religion', 'rel.catholicism', 'predominant', pct=98.0, year=1872, cert='', src=S('census_france_1851_1872'), note=(
    'Catholics, 98.0% at the census of 1872 (the last to ask); no later count before the surveys of the 1970s',
    '天主教徒，1872年人口普查（最后一次询问宗教）占98.0%；20世纪70年代调查之前没有其他统计'))
add(F3, 'language', 'lang.french', 'majority', 1870, 1919, ep=C, src=W, note=lit(FRL[0], FRL[1]))
add(F3, 'language', 'lang.french', 'predominant', 1920, 1940, sp=C, src=W, note=lit(
    'French, after the schools of the Ferry laws and the First World War', '法语，经过费里法令后的学校教育与第一次世界大战之后'))
add(F3, 'language', 'lang.occitan', 'major', 1870, 1899, ep=C, src=W, note=lit(OC[0], OC[1]))
add(F3, 'language', 'lang.occitan', 'minor', 1900, 1919, sp=C, ep=C, src=W, note=lit(
    'Occitan, still spoken first by most rural southerners born before 1900', '奥克语，1900年前出生的南部农村居民多以其为母语'))
add(F3, 'language', 'lang.occitan', 'small', 1920, 1940, sp=C, src=W, note=lit(
    'Occitan, no longer passed on to most children after the First World War', '奥克语，第一次世界大战后多数家庭不再传给子女'))
VI = 'P02099'
add(VI, 'language', 'lang.french', 'predominant', src=W, note=lit('French', '法语'))
add(VI, 'language', 'lang.occitan', 'small', src=W, note=lit('Occitan, of older rural southerners', '奥克语，南部农村老年人的语言'))
add(VI, 'religion', 'rel.catholicism', 'predominant', src=W, note=lit('Catholics', '天主教徒'))
F4 = 'P01115'
setrow(row(F4, 'ethnic_group', 'eth.french', 'predominant', '1940'), start='1944',
       note_en='The French of metropolitan France, which the republic governed from the liberation (1944); the Free French years '
               '1940-1943 had no home territory; band estimated from the literature',
       note_zh='法国本土的法兰西人，共和国自解放（1944年）起治理本土；1940—1943年自由法国没有本土领土；依文献估计',
       reason='home rows from 1944: Free France governed only colonies in 1940-1943 (standards v1.86 §7.1)')
add(F4, 'language', 'lang.french', 'predominant', 1944, None, src=W, note=lit('French (metropolitan France from 1944)', '法语（1944年起的法国本土）'))
add(F4, 'language', 'lang.occitan', 'small', 1944, None, src=W, note=lit('Occitan, of older rural southerners', '奥克语，南部农村老年人的语言'))
add(F4, 'religion', 'rel.catholicism', 'predominant', 1944, None, src=W, note=lit('Catholics (metropolitan France from 1944)', '天主教徒（1944年起的法国本土）'))
F5 = 'P01157'
add(F5, 'ethnic_group', 'eth.french', 'predominant', src=W, note=lit(
    'The French; France counts no ethnicity: immigrants about 11% and their children about as many in the 2020s (INSEE)',
    '法兰西人；法国不统计民族：21世纪20年代移民约占11%，移民子女人数相近（法国国家统计局）'))
add(F5, 'language', 'lang.french', 'predominant', src=W, note=lit(
    'French; the regional and immigrant languages each under 5% as first languages', '法语；各地区语言与移民语言作为母语各不足5%'))
add(F5, 'religion', 'rel.catholicism', 'predominant', 1958, 1989, ep=C, src=S('ifop_catholicism_france'), note=lit(
    'Catholics, 87% of the French in 1972 (IFOP)', '天主教徒，1972年占法国人87%（法国民意研究所）'))
add(F5, 'religion', 'rel.catholicism', 'majority', 1990, 2014, sp=C, ep=C, src=S('ifop_catholicism_france'), note=(
    'Catholics, 64% in 2009 (IFOP)', '天主教徒，2009年占64%（法国民意研究所）'), pct=64, year=2009)
add(F5, 'religion', 'rel.catholicism', 'major', 2015, None, sp=C, src=S('ifop_catholicism_france'), note=(
    'Catholics, 47% in the government survey of 2020; Christians 46.5% (Pew Research Center, 2025)',
    '天主教徒，2020年政府调查占47%；基督徒占46.5%（皮尤研究中心，2025年）'), pct=47, year=2020)
add(F5, 'religion', 'rel.unaffiliated', 'minor', 1980, 1999, sp=C, ep=C, src=S('ifop_catholicism_france'), note=lit(
    'No religion, growing from about a tenth in the 1970s', '无宗教归属，自20世纪70年代约十分之一起增加'))
add(F5, 'religion', 'rel.unaffiliated', 'major', 2000, None, sp=C, src=S('ifop_catholicism_france'), note=(
    'No religion: 45% (INED, 2008), 33% (government survey, 2020), 42.6% (Pew Research Center, 2025)',
    '无宗教归属：45%（法国国家人口研究所，2008年），33%（政府调查，2020年），42.6%（皮尤研究中心，2025年）'), pct=42.6, year=2025)
add(F5, 'religion', 'rel.islam', 'small', 2000, None, sp=C, src=S('ifop_catholicism_france'), note=(
    'Muslims: 4-10% in the surveys of 2008-2025 (9.1%, Pew Research Center, 2025)', '穆斯林：2008—2025年各项调查为4%—10%（皮尤研究中心2025年为9.1%）'),
    pct=9.1, year=2025)

# --- French empire rows 1882-1940, 1940-1942, 1944-1958, 1958-1962 (D3)
CA = ('Catholics of France with the colonial converts', '法国本土与殖民地皈依者中的天主教徒')
VN = ('the Vietnamese of Tonkin, Annam and Cochinchina', '东京、安南与交趾支那的越南人')
AF = ('the peoples of French West and Equatorial Africa, Cameroon and Togo', '法属西非、法属赤道非洲、喀麦隆与多哥的诸民族')
emp(F3, 'religion', 'rel.catholicism', 'predominant', 1870, 1881, src=CP, note=rec(CA[0] + ', about 84% of 43 million in 1876', CA[1] + '，约占1876年4330万人的84%'))
emp(F3, 'religion', 'rel.islam', 'small', 1870, 1895, src=CP, note=rec('Muslims of Algeria, Tunisia (1881) and Senegal', '阿尔及利亚、突尼斯（1881年）与塞内加尔的穆斯林'))
emp(F3, 'religion', 'rel.catholicism', 'majority', 1882, 1895, sp=C, src=CP, note=rec(CA[0] + ', about three-fifths of 60 million in 1885', CA[1] + '，约占1885年6000万人的五分之三'))
emp(F3, 'religion', 'rel.mahayana_buddhism', 'major', 1882, 1899, sp=C, ep=C, src=CP, note=rec(
    'Buddhism and ancestor worship of ' + VN[0] + ' after the protectorates of 1883-1885', '1883—1885年保护国建立后' + VN[1] + '的佛教与祖先崇拜'))
emp(F3, 'religion', 'rel.catholicism', 'major', 1896, 1940, sp=C, src=CP, note=rec(CA[0] + ': 49% of 78 million in 1896, about 37% of 106 million in 1931', CA[1] + '：1896年占7800万人的49%，1931年约占1.06亿人的37%'))
emp(F3, 'religion', 'rel.islam', 'minor', 1896, 1919, sp=C, src=CP, note=rec('Muslims of North and West Africa, about 13-17%', '北非与西非的穆斯林，约13%—17%'))
emp(F3, 'religion', 'rel.islam', 'major', 1920, 1940, src=CP, note=rec('Muslims, with Morocco (1912) and Syria and Lebanon (1920): about 22% in 1931', '穆斯林，加上摩洛哥（1912年）与叙利亚、黎巴嫩（1920年），1931年约占22%'))
emp(F3, 'religion', 'rel.mahayana_buddhism', 'minor', 1900, 1940, sp=C, src=CP, note=rec('Buddhism and ancestor worship of ' + VN[0] + ', about 17%', VN[1] + '的佛教与祖先崇拜，约占17%'))
emp(F3, 'religion', 'rel.african_traditional', 'minor', 1896, 1940, sp=C, src=CP, note=rec('Traditional religions of ' + AF[0] + ' and Madagascar, about 11-14%', AF[1] + '及马达加斯加的传统宗教，约占11%—14%'))
emp(F3, 'ethnic_group', 'eth.french', 'majority', 1882, 1895, sp=C, src=CP, note=rec('The French, about three-fifths of the empire in 1885', '法兰西人，1885年约占帝国人口五分之三'))
emp(F3, 'ethnic_group', 'eth.french', 'major', 1896, 1940, sp=C, src=CP, note=rec('The French with the settlers: about half in 1896, 40% in 1931', '法兰西人（含移民）：1896年约占一半，1931年占40%'))
emp(F3, 'ethnic_group', 'eth.vietnamese', 'major', 1882, 1895, sp=C, src=CP, note=rec(VN[0][0].upper() + VN[0][1:] + ', about 12.5 million in 1885', VN[1] + '，1885年约1250万'))
emp(F3, 'ethnic_group', 'eth.vietnamese', 'minor', 1896, 1940, sp=C, src=CP, note=rec(VN[0][0].upper() + VN[0][1:] + ', about 16-18%', VN[1] + '，约占16%—18%'))
emp(F3, 'ethnic_group', 'eth.arab', 'small', 1882, 1919, sp=C, src=CP, note=rec('Arabs of Algeria, Tunisia and from 1912 Morocco', '阿尔及利亚、突尼斯及1912年起摩洛哥的阿拉伯人'))
emp(F3, 'ethnic_group', 'eth.arab', 'minor', 1920, 1940, src=CP, note=rec('Arabs of North Africa, Syria and Lebanon, about 12%', '北非、叙利亚与黎巴嫩的阿拉伯人，约占12%'))
emp(F3, 'ethnic_group', 'eth.atlantic_congo_peoples', 'minor', 1896, 1940, sp=C, src=CP, note=rec(AF[0][0].upper() + AF[0][1:] + ', about 10-15%', AF[1] + '，约占10%—15%'))
emp(F3, 'language', 'lang.french', 'major', 1882, 1940, sp=C, src=CP, note=rec('French, the first language of about a third of the empire', '法语，约为帝国三分之一人口的母语'))
emp(F3, 'language', 'lang.occitan', 'minor', 1882, 1895, sp=C, src=CP, note=rec(OC[0], OC[1]))
emp(F3, 'language', 'lang.occitan', 'small', 1896, 1919, sp=C, ep=C, src=CP, note=rec(OC[0], OC[1]))
emp(F3, 'language', 'lang.vietnamese', 'major', 1882, 1895, sp=C, src=CP, note=rec('Vietnamese', '越南语'))
emp(F3, 'language', 'lang.vietnamese', 'minor', 1896, 1940, sp=C, src=CP, note=rec('Vietnamese', '越南语'))
emp(F3, 'language', 'lang.arabic', 'small', 1882, 1919, sp=C, src=CP, note=rec('Spoken Arabic of North Africa', '北非的阿拉伯语口语'))
emp(F3, 'language', 'lang.arabic', 'minor', 1920, 1940, src=CP, note=rec('Spoken Arabic of North Africa, Syria and Lebanon', '北非、叙利亚与黎巴嫩的阿拉伯语口语'))
emp(F3, 'language', 'lang.atlantic_congo', 'minor', 1896, 1940, sp=C, src=CP, note=rec('The Atlantic-Congo languages of ' + AF[0], AF[1] + '的大西洋-刚果诸语言'))
# the French State (July 1940-November 1942): the Third Republic's empire less the colonies that rallied to Free France
for att, val, band, en, zh in [
        ('religion', 'rel.catholicism', 'major', CA[0], CA[1]), ('religion', 'rel.islam', 'major', 'Muslims of North and West Africa', '北非与西非的穆斯林'),
        ('religion', 'rel.mahayana_buddhism', 'minor', 'Buddhism and ancestor worship of ' + VN[0], VN[1] + '的佛教与祖先崇拜'),
        ('religion', 'rel.african_traditional', 'minor', 'Traditional religions of French West Africa and Madagascar', '法属西非与马达加斯加的传统宗教'),
        ('ethnic_group', 'eth.french', 'major', 'The French', '法兰西人'), ('ethnic_group', 'eth.vietnamese', 'minor', VN[0], VN[1]),
        ('ethnic_group', 'eth.arab', 'minor', 'Arabs of North Africa (and of Syria and Lebanon to 1941)', '北非的阿拉伯人（1941年前含叙利亚与黎巴嫩）'),
        ('ethnic_group', 'eth.atlantic_congo_peoples', 'minor', 'The peoples of French West Africa', '法属西非诸民族'),
        ('language', 'lang.french', 'major', 'French', '法语'), ('language', 'lang.vietnamese', 'minor', 'Vietnamese', '越南语'),
        ('language', 'lang.arabic', 'minor', 'Spoken Arabic', '阿拉伯语口语'),
        ('language', 'lang.atlantic_congo', 'minor', 'The Atlantic-Congo languages of French West Africa', '法属西非的大西洋-刚果诸语言')]:
    emp(VI, att, val, band, src=CP, note=rec(en, zh))
# the Provisional Government and the Fourth Republic (1944-1958)
for att, val, band, a_, b_, en, zh in [
        ('religion', 'rel.catholicism', 'major', 1944, 1958, CA[0] + ', about 35-42%', CA[1] + '，约占35%—42%'),
        ('religion', 'rel.islam', 'major', 1944, 1958, 'Muslims of North and West Africa, about a quarter to a third', '北非与西非的穆斯林，约占四分之一至三分之一'),
        ('religion', 'rel.mahayana_buddhism', 'minor', 1944, 1954, 'Buddhism and ancestor worship of ' + VN[0] + ', until 1954', VN[1] + '的佛教与祖先崇拜，至1954年'),
        ('religion', 'rel.african_traditional', 'minor', 1944, 1958, 'Traditional religions of Africa and Madagascar', '非洲与马达加斯加的传统宗教'),
        ('ethnic_group', 'eth.french', 'major', 1944, 1958, 'The French with the settlers, 36% in 1947, 45% in 1954', '法兰西人（含移民），1947年占36%，1954年占45%'),
        ('ethnic_group', 'eth.vietnamese', 'minor', 1944, 1954, VN[0][0].upper() + VN[0][1:] + ', until 1954', VN[1] + '，至1954年'),
        ('ethnic_group', 'eth.arab', 'minor', 1944, 1958, 'Arabs of Algeria, Morocco and Tunisia', '阿尔及利亚、摩洛哥与突尼斯的阿拉伯人'),
        ('ethnic_group', 'eth.atlantic_congo_peoples', 'minor', 1944, 1953, AF[0][0].upper() + AF[0][1:], AF[1]),
        ('ethnic_group', 'eth.atlantic_congo_peoples', 'major', 1954, 1958, AF[0][0].upper() + AF[0][1:] + ', about 23% after Indochina', AF[1] + '，失去印度支那后约占23%'),
        ('language', 'lang.french', 'major', 1944, 1958, 'French', '法语'),
        ('language', 'lang.vietnamese', 'minor', 1944, 1954, 'Vietnamese, until 1954', '越南语，至1954年'),
        ('language', 'lang.arabic', 'minor', 1944, 1958, 'Spoken Arabic of North Africa', '北非的阿拉伯语口语'),
        ('language', 'lang.atlantic_congo', 'minor', 1944, 1953, 'The Atlantic-Congo languages of ' + AF[0], AF[1] + '的大西洋-刚果诸语言'),
        ('language', 'lang.atlantic_congo', 'major', 1954, 1958, 'The Atlantic-Congo languages of ' + AF[0], AF[1] + '的大西洋-刚果诸语言')]:
    emp(F4, att, val, band, a_, b_, src=CP, note=rec(en, zh))
# the Fifth Republic with Algeria and (to 1960) the Community states
for att, val, band, a_, b_, en, zh in [
        ('religion', 'rel.catholicism', 'major', 1958, 1959, CA[0] + ', about 47% of 88 million in 1958', CA[1] + '，约占1958年8800万人的47%'),
        ('religion', 'rel.catholicism', 'majority', 1960, 1962, 'Catholics, about 69% with Algeria alone', '天主教徒，仅计阿尔及利亚时约占69%'),
        ('religion', 'rel.islam', 'major', 1958, 1959, 'Muslims of Algeria and the African member states, about a quarter', '阿尔及利亚与非洲成员国的穆斯林，约占四分之一'),
        ('religion', 'rel.islam', 'minor', 1960, 1962, 'Muslims of Algeria, about 19%', '阿尔及利亚穆斯林，约占19%'),
        ('religion', 'rel.african_traditional', 'minor', 1958, 1959, 'Traditional religions of the African member states', '非洲成员国的传统宗教'),
        ('ethnic_group', 'eth.french', 'majority', 1958, 1959, 'The French, about 52% of 88 million in 1958', '法兰西人，约占1958年8800万人的52%'),
        ('ethnic_group', 'eth.french', 'predominant', 1960, 1962, 'The French with the Europeans of Algeria, about 80%', '法兰西人（含阿尔及利亚的欧洲人），约占80%'),
        ('ethnic_group', 'eth.atlantic_congo_peoples', 'major', 1958, 1959, 'The peoples of the African member states of the French Community', '法兰西共同体非洲成员国的诸民族'),
        ('ethnic_group', 'eth.arab', 'small', 1958, 1959, 'Arabs of Algeria', '阿尔及利亚的阿拉伯人'),
        ('ethnic_group', 'eth.arab', 'minor', 1960, 1962, 'Arabs of Algeria, about 13%', '阿尔及利亚的阿拉伯人，约占13%'),
        ('language', 'lang.french', 'major', 1958, 1959, 'French, under half with the Community states', '法语，计入共同体成员国后不足半数'),
        ('language', 'lang.french', 'majority', 1960, 1962, 'French, with Algeria alone', '法语，仅计阿尔及利亚时'),
        ('language', 'lang.atlantic_congo', 'major', 1958, 1959, 'The Atlantic-Congo languages of the African member states', '非洲成员国的大西洋-刚果诸语言'),
        ('language', 'lang.arabic', 'small', 1958, 1959, 'Spoken Arabic of Algeria', '阿尔及利亚的阿拉伯语口语'),
        ('language', 'lang.arabic', 'minor', 1960, 1962, 'Spoken Arabic of Algeria', '阿尔及利亚的阿拉伯语口语')]:
    emp(F5, att, val, band, a_, b_, src=CP, note=rec(en, zh))

# =============================================================== the United Kingdom (home: Great Britain, with Ireland 1801-1921)
UK = 'P00859'
UC = S('uk_census_1801_1921')
add(UK, 'ethnic_group', 'eth.english', 'majority', src=UC, note=lit(
    'The English: about 78% of Great Britain in 1707, 52% of the United Kingdom with Ireland in 1801, 80% in 1921; the census '
    'counts ethnicity by other categories from 1991 (White British 74% in England and Wales, 2021)',
    '英格兰人：1707年约占大不列颠78%，1801年含爱尔兰的联合王国占52%，1921年占80%；1991年起人口普查按其他类别统计民族（2021年英格兰与威尔士的白人英国人占74%）'))
add(UK, 'ethnic_group', 'eth.scot', 'minor', 1707, 1970, ep=C, src=UC, note=lit(
    'Scots, about a sixth of Great Britain in 1707 and a tenth of the United Kingdom from 1801', '苏格兰人，1707年约占大不列颠六分之一，1801年起约占联合王国十分之一'))
add(UK, 'ethnic_group', 'eth.scot', 'small', 1971, None, sp=C, src=UC, note=lit('Scots, Scotland 8% of the population in 2021', '苏格兰人，2021年苏格兰占全国人口8%'))
add(UK, 'ethnic_group', 'eth.welsh', 'small', 1707, 1800, src=UC, note=lit('The Welsh, about 6% of Great Britain', '威尔士人，约占大不列颠6%'))
add(UK, 'ethnic_group', 'eth.irish', 'major', 1801, 1865, ep=C, src=UC, note=lit(
    'The Irish, a third of the United Kingdom in 1801 and a fifth in 1861', '爱尔兰人，1801年占联合王国三分之一，1861年占五分之一'))
add(UK, 'ethnic_group', 'eth.irish', 'minor', 1866, 1910, sp=C, ep=C, src=UC, note=lit(
    'The Irish after the Famine and emigration: 17% in 1871, 11% in 1901', '大饥荒与移民之后的爱尔兰人：1871年占17%，1901年占11%'))
add(UK, 'ethnic_group', 'eth.irish', 'small', 1911, 1921, sp=C, src=UC, note=lit('The Irish, under a tenth until the Free State (1922)', '爱尔兰人，至爱尔兰自由邦成立（1922年）不足十分之一'))
add(UK, 'language', 'lang.english', 'predominant', 1707, 1800, src=UC, note=lit(
    'English, with Scots in the Lowlands (counted with English here: no census asked before 2011)', '英语，含苏格兰低地的苏格兰语（此处并入英语：2011年前人口普查未询问）'))
add(UK, 'language', 'lang.welsh', 'small', 1707, 1800, src=UC, note=lit('Welsh, the language of most of Wales', '威尔士语，威尔士多数居民的语言'))
add(UK, 'language', 'lang.english', 'majority', 1801, 1850, src=UC, note=lit('English, with Scots', '英语，含苏格兰语'))
add(UK, 'language', 'lang.irish', 'minor', 1801, 1850, src=UC, note=lit(
    'Irish, the first language of perhaps two-fifths of Ireland before the Famine', '爱尔兰语，大饥荒前约为爱尔兰五分之二人口的母语'))
add(UK, 'language', 'lang.english', 'predominant', 1851, None, src=UC, note=lit(
    'English: Irish speakers 1.5 million at the Irish census of 1851; English the main language of 91% in England and Wales (2021)',
    '英语：1851年爱尔兰人口普查讲爱尔兰语者150万；2021年英格兰与威尔士91%居民以英语为主要语言'))
add(UK, 'language', 'lang.irish', 'small', 1851, 1860, src=UC, note=lit('Irish, 1.5 million speakers in 1851', '爱尔兰语，1851年讲者150万'))
add(UK, 'religion', 'rel.protestantism', 'predominant', 1707, 1800, src=UC, note=lit(
    'Protestants: the Church of England, the Church of Scotland and the Dissenters; Catholics 1-2%', '新教徒：英格兰教会、苏格兰教会与不从国教者；天主教徒占1%—2%'))
add(UK, 'religion', 'rel.protestantism', 'majority', 1801, 1921, src=UC, note=lit(
    'Protestants, about three-quarters with Ireland', '新教徒，含爱尔兰时约占四分之三'))
add(UK, 'religion', 'rel.catholicism', 'major', 1801, 1860, ep=C, src=UC, note=lit(
    'Catholics, mostly of Ireland: about a quarter in 1801', '天主教徒，多在爱尔兰：1801年约占四分之一'))
add(UK, 'religion', 'rel.catholicism', 'minor', 1861, 1921, sp=C, src=UC, note=lit(
    'Catholics after the Famine, about 13% in 1901', '大饥荒之后的天主教徒，1901年约占13%'))
add(UK, 'religion', 'rel.protestantism', 'predominant', 1922, 1960, ep=C, src=UC, note=lit(
    'Protestants by affiliation; no census question until 2001, and the surveys from the 1960s disagree', '依归属计的新教徒；2001年前人口普查不问宗教，20世纪60年代起的调查结果分歧'))
add(UK, 'religion', 'rel.catholicism', 'small', 1922, 1960, ep=C, src=UC, note=lit('Catholics', '天主教徒'))
add(UK, 'religion', 'rel.christianity', 'majority', 2001, 2020, pct=71.6, year=2001, cert='', src=S('uk_census_religion'), note=(
    'Christians (no denomination asked): 71.6% in 2001, 59.5% in 2011', '基督徒（未问教派）：2001年占71.6%，2011年占59.5%'))
add(UK, 'religion', 'rel.christianity', 'major', 2021, None, pct=46.53, year=2021, cert='', src=S('uk_census_religion'), note=(
    'Christians, 46.53% at the census of 2021-22', '基督徒，2021—2022年人口普查占46.53%'))
add(UK, 'religion', 'rel.unaffiliated', 'major', 2001, None, pct=37.75, year=2021, cert='', src=S('uk_census_religion'), note=(
    'No religion: 23.2% in 2001, 25.7% in 2011, 37.75% in 2021-22', '无宗教归属：2001年占23.2%，2011年占25.7%，2021—2022年占37.75%'))
add(UK, 'religion', 'rel.islam', 'small', 2015, None, sp=C, pct=5.97, year=2021, cert='', src=S('uk_census_religion'), note=(
    'Muslims, 4.4% in 2011 and 5.97% in 2021-22', '穆斯林，2011年占4.4%，2021—2022年占5.97%'))
# --- empire rows (D4 b: all three axes, groupings for India and Africa)
IA = ('the Indo-Aryan peoples of India (Bengalis, Hindustanis, Biharis, Marathas, Gujaratis, Punjabis and others)',
      '印度的印度-雅利安诸民族（孟加拉人、印度斯坦人、比哈尔人、马拉塔人、古吉拉特人、旁遮普人等）')
DR = ('the Dravidian peoples of southern India (Tamils, Telugus, Kannadigas, Malayalis)', '印度南部的达罗毗荼诸民族（泰米尔人、泰卢固人、卡纳达人、马拉雅利人）')
UKE = [
    ('ethnic_group', 'eth.english', 'majority', 1707, 1756, 'The English of Britain and the colonies, about half with Ireland', '不列颠与殖民地的英格兰人，计入爱尔兰约占一半'),
    ('ethnic_group', 'eth.irish', 'major', 1707, 1756, 'The Irish (Ireland a colony to 1800), about a fifth to a quarter', '爱尔兰人（1800年前爱尔兰为殖民地），约占五分之一至四分之一'),
    ('ethnic_group', 'eth.scot', 'minor', 1707, 1756, 'Scots, with the Ulster Scots', '苏格兰人，含阿尔斯特苏格兰人'),
    ('ethnic_group', 'eth.indo_aryan', 'majority', 1757, 1798, IA[0][0].upper() + IA[0][1:] + ': Bengal, Bihar and Orissa, about 20 of 33 million in 1763', IA[1] + '：孟加拉、比哈尔与奥里萨，1763年约占3300万中的2000万'),
    ('ethnic_group', 'eth.english', 'minor', 1757, 1817, 'The English, about a fifth in 1763 and 16% in 1801', '英格兰人，1763年约占五分之一，1801年占16%'),
    ('ethnic_group', 'eth.irish', 'small', 1757, 1798, 'The Irish', '爱尔兰人'),
    ('ethnic_group', 'eth.indo_aryan', 'major', 1799, 1817, IA[0][0].upper() + IA[0][1:] + ', about 42% of 53 million in 1801', IA[1] + '，约占1801年5300万人的42%'),
    ('ethnic_group', 'eth.dravidian_peoples', 'major', 1799, 1817, DR[0][0].upper() + DR[0][1:] + ', with Madras and Mysore (1799), about a quarter', DR[1] + '，计入马德拉斯与迈索尔（1799年）约占四分之一'),
    ('ethnic_group', 'eth.irish', 'minor', 1799, 1817, 'The Irish, about a tenth', '爱尔兰人，约占十分之一'),
    ('ethnic_group', 'eth.indo_aryan', 'majority', 1818, 1947, IA[0][0].upper() + IA[0][1:] + ': about 62% in 1867, 54% in 1901, 53% in 1931 and 1941', IA[1] + '：1867年约占62%，1901年占54%，1931年与1941年占53%'),
    ('ethnic_group', 'eth.dravidian_peoples', 'minor', 1818, 1947, DR[0][0].upper() + DR[0][1:] + ', about 14-17%', DR[1] + '，约占14%—17%'),
    ('ethnic_group', 'eth.english', 'small', 1818, 1947, 'The English of Britain and the dominions, about 7-9%', '不列颠与各自治领的英格兰人，约占7%—9%'),
    ('ethnic_group', 'eth.english', 'major', 1948, 1960, 'The English, about 30% of 135 million in 1950', '英格兰人，约占1950年1.35亿人的30%'),
    ('ethnic_group', 'eth.atlantic_congo_peoples', 'major', 1948, 1960, 'The Atlantic-Congo peoples of British Africa (Yoruba, Igbo, Akan, the Bantu peoples of East and Central Africa), about 37%', '英属非洲的大西洋-刚果诸民族（约鲁巴人、伊博人、阿坎人及东非与中非的班图诸民族），约占37%'),
    ('language', 'lang.english', 'majority', 1707, 1756, 'English (with Scots) of Britain, Ireland and the colonies', '不列颠、爱尔兰与殖民地的英语（含苏格兰语）'),
    ('language', 'lang.irish', 'minor', 1707, 1756, 'Irish, of about two-thirds of Ireland', '爱尔兰语，约为爱尔兰三分之二人口的母语'),
    ('language', 'lang.indo_aryan', 'majority', 1757, 1798, 'The Indo-Aryan languages of Bengal, Bihar and Orissa (Bengali, Bihari, Odia, Hindustani)', '孟加拉、比哈尔与奥里萨的印度-雅利安诸语言（孟加拉语、比哈尔诸语、奥里亚语、印度斯坦语）'),
    ('language', 'lang.english', 'major', 1757, 1817, 'English, about a quarter in 1763 and 1801', '英语，1763年与1801年约占四分之一'),
    ('language', 'lang.indo_aryan', 'major', 1799, 1817, 'The Indo-Aryan languages of India, about 42%', '印度的印度-雅利安诸语言，约占42%'),
    ('language', 'lang.dravidian', 'major', 1799, 1817, 'The Dravidian languages of Madras and Mysore (Tamil, Telugu, Kannada, Malayalam)', '马德拉斯与迈索尔的达罗毗荼诸语言（泰米尔语、泰卢固语、卡纳达语、马拉雅拉姆语）'),
    ('language', 'lang.indo_aryan', 'majority', 1818, 1947, 'The Indo-Aryan languages of India (Hindustani, Bengali, Marathi, Punjabi, Gujarati and others), over half', '印度的印度-雅利安诸语言（印度斯坦语、孟加拉语、马拉地语、旁遮普语、古吉拉特语等），过半'),
    ('language', 'lang.dravidian', 'minor', 1818, 1947, 'The Dravidian languages of southern India', '印度南部的达罗毗荼诸语言'),
    ('language', 'lang.english', 'minor', 1818, 1941, 'English of Britain and the dominions, about 11-13%', '不列颠与各自治领的英语，约占11%—13%'),
    ('language', 'lang.english', 'small', 1942, 1947, 'English, after Australia left the count (1942)', '英语，澳大利亚（1942年）不再计入之后'),
    ('language', 'lang.english', 'major', 1948, 1960, 'English, about 36% in 1950', '英语，1950年约占36%'),
    ('language', 'lang.atlantic_congo', 'major', 1948, 1960, 'The Atlantic-Congo languages of British Africa (Yoruba, Igbo, Akan, the Bantu languages)', '英属非洲的大西洋-刚果诸语言（约鲁巴语、伊博语、阿坎语及班图诸语言）')]
if D4_UK_ALL_AXES:
    for att, val, band, a_, b_, en, zh in UKE:
        emp(UK, att, val, band, a_, b_, src=CP, note=rec(en, zh))
IN = ('the census of India: Hindus about 70% and Muslims about 21% of British India and the princely states, 1881-1941',
      '印度人口普查：1881—1941年英属印度与诸土邦中印度教徒约占70%，穆斯林约占21%')
for att, val, band, a_, b_, en, zh in [
        ('religion', 'rel.protestantism', 'majority', 1707, 1756, 'Protestants of Great Britain, Ireland and the colonies', '大不列颠、爱尔兰与殖民地的新教徒'),
        ('religion', 'rel.catholicism', 'major', 1707, 1756, 'Catholics, mostly of Ireland (a colony to 1800): about a fifth', '天主教徒，多在爱尔兰（1800年前为殖民地）：约占五分之一'),
        ('religion', 'rel.hinduism', 'major', 1757, 1817, 'Hindus of Bengal, Bihar and the Company\'s other provinces: about 42% in 1763, 48% in 1801', '孟加拉、比哈尔与东印度公司其他省份的印度教徒：1763年约占42%，1801年约占48%'),
        ('religion', 'rel.protestantism', 'major', 1757, 1817, 'Protestants of Britain, Ireland and the colonies: about 31% in 1763, 21% in 1814', '不列颠、爱尔兰与殖民地的新教徒：1763年约占31%，1814年约占21%'),
        ('religion', 'rel.islam', 'minor', 1757, 1913, 'Muslims, mostly of India: 13-19%', '穆斯林，多在印度：13%—19%'),
        ('religion', 'rel.catholicism', 'small', 1757, 1829, 'Catholics, mostly of Ireland', '天主教徒，多在爱尔兰'),
        ('religion', 'rel.hinduism', 'majority', 1818, 1913, 'Hindus, after the Maratha wars: about 62% in 1867 and 52% in 1901 (' + IN[0] + ')', '印度教徒，马拉塔战争之后：1867年约占62%，1901年约占52%（' + IN[1] + '）'),
        ('religion', 'rel.protestantism', 'minor', 1818, 1931, 'Protestants of Britain and the dominions, about a tenth', '不列颠与各自治领的新教徒，约占十分之一'),
        ('religion', 'rel.african_traditional', 'small', 1890, 1947, 'Traditional religions of British Africa, about 5-6%', '英属非洲的传统宗教，约占5%—6%'),
        ('religion', 'rel.hinduism', 'major', 1914, 1947, 'Hindus, just under half once Egypt (1914-1922), the mandates and the African protectorates are counted', '印度教徒，计入埃及（1914—1922年）、委任统治地与非洲保护国后略低于一半'),
        ('religion', 'rel.islam', 'major', 1914, 1947, 'Muslims of India, Africa, Egypt and the mandates: about 21% in 1931 and 1941', '印度、非洲、埃及与委任统治地的穆斯林：1931年与1941年约占21%'),
        ('religion', 'rel.protestantism', 'small', 1932, 1947, 'Protestants, after the dominions left the count (Statute of Westminster)', '新教徒，各自治领（《威斯敏斯特法令》）不再计入之后'),
        ('religion', 'rel.protestantism', 'major', 1948, 1960, 'Protestants of Britain and the African colonies, about 36% of 135 million in 1950', '不列颠与非洲殖民地的新教徒，约占1950年1.35亿人的36%'),
        ('religion', 'rel.islam', 'major', 1948, 1960, 'Muslims of Nigeria, the Sudan, Malaya and East Africa, about a fifth', '尼日利亚、苏丹、马来亚与东非的穆斯林，约占五分之一'),
        ('religion', 'rel.african_traditional', 'major', 1948, 1960, 'Traditional religions of British Africa, about a fifth', '英属非洲的传统宗教，约占五分之一'),
        ('religion', 'rel.catholicism', 'small', 1948, 1960, 'Catholics of Britain and the colonies', '不列颠与殖民地的天主教徒')]:
    emp(UK, att, val, band, a_, b_, src=CP, note=rec(en, zh))

# =============================================================== the Netherlands, Belgium, Luxembourg, Monaco
NL = 'P00950'
CBS = S('cbs_netherlands')
add(NL, 'ethnic_group', 'eth.dutch', 'predominant', 1813, 1814, src=W, note=lit('The Dutch of the northern provinces', '北部诸省的荷兰人'))
add(NL, 'ethnic_group', 'eth.dutch', 'major', 1815, 1829, src=W, note=lit(
    'The Dutch, about two-fifths of the United Kingdom of the Netherlands with the south', '荷兰人，约占含南部的尼德兰联合王国五分之二'))
add(NL, 'ethnic_group', 'eth.flemish', 'major', 1815, 1829, src=W, note=lit('Flemings of the southern provinces, about a third', '南部诸省的佛拉芒人，约占三分之一'))
add(NL, 'ethnic_group', 'eth.walloon', 'major', 1815, 1829, src=W, note=lit('Walloons of the southern provinces, about a quarter', '南部诸省的瓦隆人，约占四分之一'))
add(NL, 'ethnic_group', 'eth.dutch', 'predominant', 1830, 2009, src=CBS, note=lit(
    'The Dutch (with the Frisians); those of Dutch background 79.73% in 2010 (CBS)', '荷兰人（含弗里斯兰人）；2010年荷兰背景者占79.73%（荷兰统计局）'))
add(NL, 'ethnic_group', 'eth.dutch', 'majority', 2010, None, pct=70.93, year=2026, cert='', src=CBS, note=(
    'The Dutch (with the Frisians), by migration background: 79.73% in 2010, 70.93% in 2026 (CBS)',
    '荷兰人（含弗里斯兰人），按移民背景：2010年占79.73%，2026年占70.93%（荷兰统计局）'))
add(NL, 'language', 'lang.dutch', 'predominant', 1813, 1814, src=W, note=lit('Dutch', '荷兰语'))
add(NL, 'language', 'lang.dutch', 'majority', 1815, 1829, src=W, note=lit('Dutch, with the Flemish of the south', '荷兰语，含南部的佛拉芒语'))
add(NL, 'language', 'lang.french', 'major', 1815, 1829, src=W, note=lit('French and Walloon of the southern provinces', '南部诸省的法语与瓦隆语'))
add(NL, 'language', 'lang.dutch', 'predominant', 1830, None, src=W, note=lit('Dutch; Frisian in Friesland, about 3%', '荷兰语；弗里斯兰的弗里斯兰语约占3%'))
for v, b, a_, b_, pct, py, en, zh in [
        ('rel.protestantism', 'majority', 1813, 1814, '', '', 'Protestants of the northern provinces', '北部诸省的新教徒'),
        ('rel.catholicism', 'major', 1813, 1814, '', '', 'Catholics of Brabant and Limburg', '布拉班特与林堡的天主教徒'),
        ('rel.catholicism', 'majority', 1815, 1829, '', '', 'Catholics, with the southern provinces', '天主教徒，含南部诸省'),
        ('rel.protestantism', 'major', 1815, 1829, '', '', 'Protestants of the north', '北部的新教徒'),
        ('rel.protestantism', 'majority', 1830, 1924, 59.1, 1830, 'Protestants: 59.1% in 1830, 53.8% in 1920', '新教徒：1830年占59.1%，1920年占53.8%'),
        ('rel.protestantism', 'major', 1925, 1992, 46.3, 1930, 'Protestants: 46.3% in 1930, 26% in 1990', '新教徒：1930年占46.3%，1990年占26%'),
        ('rel.protestantism', 'minor', 1993, None, 13.6, 2021, 'Protestants: 21% in 1995, 13.6% in 2021', '新教徒：1995年占21%，2021年占13.6%'),
        ('rel.catholicism', 'major', 1830, 2019, 36.5, 1930, 'Catholics: 40.8% in 1830, 36.5% in 1930, 20.1% in 2019', '天主教徒：1830年占40.8%，1930年占36.5%，2019年占20.1%'),
        ('rel.catholicism', 'minor', 2020, None, 18.3, 2021, 'Catholics: 19.8% in 2020, 18.3% in 2021', '天主教徒：2020年占19.8%，2021年占18.3%'),
        ('rel.unaffiliated', 'small', 1905, 1924, 7.8, 1920, 'No religion: 5.0% in 1909, 7.8% in 1920', '无宗教归属：1909年占5.0%，1920年占7.8%'),
        ('rel.unaffiliated', 'minor', 1925, 1964, 14.4, 1930, 'No religion: 14.4% in 1930, 18.3% in 1960', '无宗教归属：1930年占14.4%，1960年占18.3%'),
        ('rel.unaffiliated', 'major', 1965, 2014, 23.6, 1971, 'No religion: 23.6% in 1971, 45.3% in 2010', '无宗教归属：1971年占23.6%，2010年占45.3%'),
        ('rel.unaffiliated', 'majority', 2015, None, 57.5, 2021, 'No religion: 50.1% in 2015, 57.5% in 2021', '无宗教归属：2015年占50.1%，2021年占57.5%'),
        ('rel.islam', 'small', 2022, None, 6, 2024, 'Muslims: 5.6% in 2022, 6% in 2024', '穆斯林：2022年占5.6%，2024年占6%')]:
    early = a_ < 1830
    add(NL, 'religion', v, b, a_, b_, pct=pct, year=py, cert='probable' if early else '',
        sp='' if a_ in (1813, 1815, 1830) else C, src=W if early else CBS,
        note=lit(en, zh) if early else (en + ' (CBS)', zh + '（荷兰统计局）'))
# --- empire rows 1816-1949 (D3): the Indies (1816-1829 with the southern provinces)
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.javanese', 'major', 1816, 1949, 'Javanese, about two-fifths of the kingdom and the Indies (41.6% in 1930)', '爪哇人，约占王国与东印度合计人口五分之二（1930年为41.6%）'),
        ('ethnic_group', 'eth.sundanese', 'small', 1816, 1829, 'Sundanese of West Java', '西爪哇的巽他人'),
        ('ethnic_group', 'eth.sundanese', 'minor', 1830, 1949, 'Sundanese of West Java, about 12-13%', '西爪哇的巽他人，约占12%—13%'),
        ('ethnic_group', 'eth.dutch', 'minor', 1816, 1829, 'The Dutch', '荷兰人'),
        ('ethnic_group', 'eth.flemish', 'minor', 1816, 1829, 'Flemings of the southern provinces', '南部诸省的佛拉芒人'),
        ('ethnic_group', 'eth.walloon', 'minor', 1816, 1829, 'Walloons of the southern provinces', '南部诸省的瓦隆人'),
        ('ethnic_group', 'eth.dutch', 'major', 1830, 1859, 'The Dutch, about a fifth of 13.5 million in 1847', '荷兰人，约占1847年1350万人的五分之一'),
        ('ethnic_group', 'eth.dutch', 'minor', 1860, 1949, 'The Dutch with the Europeans of the Indies, 12% in 1930', '荷兰人（含东印度的欧洲人），1930年占12%'),
        ('ethnic_group', 'eth.madurese', 'small', 1830, 1949, 'Madurese of Madura and East Java, about 6-7%', '马都拉岛与东爪哇的马都拉人，约占6%—7%'),
        ('language', 'lang.javanese', 'major', 1816, 1949, 'Javanese', '爪哇语'),
        ('language', 'lang.dutch', 'major', 1816, 1859, 'Dutch (with Flemish to 1829)', '荷兰语（1829年前含佛拉芒语）'),
        ('language', 'lang.dutch', 'minor', 1860, 1949, 'Dutch', '荷兰语'),
        ('language', 'lang.french', 'minor', 1816, 1829, 'French and Walloon of the southern provinces', '南部诸省的法语与瓦隆语'),
        ('language', 'lang.sundanese', 'small', 1816, 1829, 'Sundanese', '巽他语'),
        ('language', 'lang.sundanese', 'minor', 1830, 1949, 'Sundanese', '巽他语'),
        ('language', 'lang.madurese', 'small', 1830, 1949, 'Madurese', '马都拉语'),
        ('religion', 'rel.islam', 'major', 1816, 1829, 'Muslims of Java and the outer posts, about half', '爪哇与外岛据点的穆斯林，约占一半'),
        ('religion', 'rel.catholicism', 'major', 1816, 1829, 'Catholics, mostly of the southern provinces', '天主教徒，多在南部诸省'),
        ('religion', 'rel.protestantism', 'minor', 1816, 1829, 'Protestants of the north', '北部的新教徒'),
        ('religion', 'rel.islam', 'majority', 1830, 1949, 'Muslims of the Indies: about 70% in 1847, 77% in 1930', '东印度的穆斯林：1847年约占70%，1930年占77%'),
        ('religion', 'rel.protestantism', 'minor', 1830, 1879, 'Protestants of the Netherlands and the Indies', '荷兰与东印度的新教徒'),
        ('religion', 'rel.protestantism', 'small', 1880, 1949, 'Protestants of the Netherlands and the Indies, about 7% in 1930', '荷兰与东印度的新教徒，1930年约占7%'),
        ('religion', 'rel.catholicism', 'small', 1830, 1909, 'Catholics of the Netherlands', '荷兰的天主教徒')]:
    emp(NL, att, val, band, a_, b_, src=CP, note=rec(en, zh))

BE = 'P00974'
EU = S('eurel_belgium')
add(BE, 'language', 'lang.dutch', 'majority', src=W, note=lit(
    'Dutch (Flemish), about three-fifths: Flanders and the Dutch speakers of Brussels', '荷兰语（佛拉芒语），约占五分之三：佛兰德与布鲁塞尔讲荷兰语者'))
add(BE, 'language', 'lang.french', 'major', src=W, note=lit(
    'French (with Walloon), about two-fifths; German in the east under 1%', '法语（含瓦隆语），约占五分之二；东部德语不足1%'))
add(BE, 'religion', 'rel.catholicism', 'predominant', 1830, 1969, ep=C, src=EU, note=lit(
    'Catholics, over 80% until the 1950s', '天主教徒，20世纪50年代以前超过80%'))
add(BE, 'religion', 'rel.catholicism', 'majority', 1970, 2015, sp=C, ep=C, pct=72.0, year=1981, cert='', src=EU, note=(
    'Catholics, 72.0% in 1981 and 50.0% in 2009 (Eurel)', '天主教徒，1981年占72.0%，2009年占50.0%（Eurel）'))
add(BE, 'religion', 'rel.catholicism', 'major', 2016, None, sp=C, pct=44, year=2021, cert='', src=EU, note=(
    'Catholics, 44% in 2021 (Eurobarometer); 31% in the European Social Survey of 2023', '天主教徒，2021年占44%（欧洲晴雨表）；2023年欧洲社会调查为31%'))
add(BE, 'religion', 'rel.unaffiliated', 'major', 1980, None, sp=C, pct=41, year=2021, cert='', src=EU, note=(
    'No religion: 24% in 1981 (Eurel), 41% in 2021 (Eurobarometer)', '无宗教归属：1981年占24%（Eurel），2021年占41%（欧洲晴雨表）'))
add(BE, 'religion', 'rel.islam', 'small', 2005, None, sp=C, pct=6, year=2023, cert='', src=EU, note=(
    'Muslims, 5% in 2009 (Eurel), 6% in 2023 (European Social Survey)', '穆斯林，2009年占5%（Eurel），2023年占6%（欧洲社会调查）'))
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.bantu', 'majority', 1908, 1960, 'The Bantu peoples of the Congo and, from 1916, Ruanda-Urundi: about 55% in 1910, 67% in 1959', '刚果及1916年起卢安达-乌隆迪的班图诸民族：1910年约占55%，1959年约占67%'),
        ('ethnic_group', 'eth.flemish', 'major', 1908, 1915, 'Flemings, about 23% in 1910', '佛拉芒人，1910年约占23%'),
        ('ethnic_group', 'eth.flemish', 'minor', 1916, 1960, 'Flemings, about 19% in 1959', '佛拉芒人，1959年约占19%'),
        ('ethnic_group', 'eth.walloon', 'minor', 1908, 1960, 'Walloons, about 14-18%', '瓦隆人，约占14%—18%'),
        ('language', 'lang.bantu', 'majority', 1908, 1960, 'The Bantu languages of the Congo and Ruanda-Urundi (Kikongo, Lingala, Tshiluba, Kinyarwanda, Kirundi)', '刚果与卢安达-乌隆迪的班图诸语言（刚果语、林加拉语、契卢巴语、卢旺达语、基隆迪语）'),
        ('language', 'lang.dutch', 'major', 1908, 1915, 'Dutch', '荷兰语'),
        ('language', 'lang.dutch', 'minor', 1916, 1960, 'Dutch', '荷兰语'),
        ('language', 'lang.french', 'minor', 1908, 1960, 'French', '法语'),
        ('religion', 'rel.african_traditional', 'majority', 1908, 1924, 'Traditional religions of the Congo', '刚果的传统宗教'),
        ('religion', 'rel.african_traditional', 'major', 1925, 1960, 'Traditional religions of the Congo and Ruanda-Urundi, about 30% in 1959', '刚果与卢安达-乌隆迪的传统宗教，1959年约占30%'),
        ('religion', 'rel.catholicism', 'major', 1908, 1949, 'Catholics of Belgium with the Congolese converts', '比利时与刚果皈依者中的天主教徒'),
        ('religion', 'rel.catholicism', 'majority', 1950, 1960, 'Catholics, about 55% of 27.5 million in 1959', '天主教徒，约占1959年2750万人的55%')]:
    emp(BE, att, val, band, a_, b_, src=CP, note=rec(en, zh))

LU = 'P00954'
ST = S('statec_luxembourg')
add(LU, 'ethnic_group', 'eth.luxembourger', 'predominant', 1839, 1974, ep=C, src=ST, note=lit(
    'Luxembourgers; foreign nationals 13.2% in 1961', '卢森堡人；1961年外国人占13.2%'))
add(LU, 'ethnic_group', 'eth.luxembourger', 'majority', 1975, None, sp=C, pct=53.4, year=2026, cert='', src=ST, note=(
    'Luxembourg nationals, 53.4% on 1 January 2026 (STATEC)', '卢森堡籍居民，2026年1月1日占53.4%（卢森堡国家统计局）'))
add(LU, 'ethnic_group', 'eth.portuguese', 'minor', 2011, None, pct=12.8, year=2026, cert='', src=ST, note=(
    'Portuguese nationals, 88,260 of 690,959 (12.8%) on 1 January 2026; rows from the census of 2011',
    '葡萄牙籍居民，2026年1月1日为690,959人中的88,260人（12.8%）；自2011年人口普查起记录'))
add(LU, 'ethnic_group', 'eth.french', 'small', 2011, None, pct=7.1, year=2026, cert='', src=ST, note=(
    'French nationals, 49,255 (7.1%) on 1 January 2026', '法国籍居民，2026年1月1日为49,255人（7.1%）'))
add(LU, 'language', 'lang.luxembourgish', 'predominant', 1839, 1974, ep=C, src=ST, note=lit('Luxembourgish, the spoken language', '卢森堡语，日常口语'))
add(LU, 'language', 'lang.luxembourgish', 'majority', 1975, 2017, sp=C, ep=C, pct=55.8, year=2011, cert='', src=ST, note=(
    'Luxembourgish, the main language of 55.8% at the census of 2011', '卢森堡语，2011年人口普查55.8%居民的主要语言'))
add(LU, 'language', 'lang.luxembourgish', 'major', 2018, None, sp=C, pct=48.9, year=2021, cert='', src=ST, note=(
    'Luxembourgish, the main language of 48.9% at the census of 2021', '卢森堡语，2021年人口普查48.9%居民的主要语言'))
add(LU, 'language', 'lang.portuguese', 'minor', 2011, None, pct=15.4, year=2021, cert='', src=ST, note=(
    'Portuguese, the main language of 15.7% (2011) and 15.4% (2021)', '葡萄牙语，2011年为15.7%、2021年为15.4%居民的主要语言'))
add(LU, 'language', 'lang.french', 'minor', 2011, None, pct=14.9, year=2021, cert='', src=ST, note=(
    'French, the main language of 12.1% (2011) and 14.9% (2021)', '法语，2011年为12.1%、2021年为14.9%居民的主要语言'))
add(LU, 'religion', 'rel.catholicism', 'predominant', 1839, 1989, ep=C, src=W, note=lit(
    'Catholics; Protestants 0.5% in 1885 and about 2.3% in 1914', '天主教徒；新教徒1885年占0.5%，1914年约占2.3%'))
add(LU, 'religion', 'rel.catholicism', 'majority', 1990, 2015, sp=C, ep=C, src=W, note=(
    'Catholics; Christians 70.4% in 2010 (Pew Research Center)', '天主教徒；2010年基督徒占70.4%（皮尤研究中心）'), cert='probable')
add(LU, 'religion', 'rel.catholicism', 'major', 2016, None, sp=C, pct=46, year=2021, cert='', src=W, note=(
    'Catholics, 46% in 2021 (Eurobarometer); the state may not count religion (since 1979)', '天主教徒，2021年占46%（欧洲晴雨表）；国家自1979年起不得统计宗教'))
add(LU, 'religion', 'rel.unaffiliated', 'major', 2010, None, pct=38, year=2021, cert='', src=W, note=(
    'No religion: 26.8% in 2010 (Pew Research Center), 38% in 2021', '无宗教归属：2010年占26.8%（皮尤研究中心），2021年占38%'))

MC = 'P00948'
add(MC, 'ethnic_group', 'eth.french', 'major', 2000, None, sp=C, pct=47, cert='', src=W, note=(
    'French residents, 47% (CIA World Factbook)', '法国籍居民，占47%（《世界概况》）'))
add(MC, 'ethnic_group', 'eth.monegasque', 'minor', 2000, None, sp=C, pct=16, cert='', src=W, note=(
    'Monégasques, 16% (CIA World Factbook)', '摩纳哥人，占16%（《世界概况》）'))
add(MC, 'ethnic_group', 'eth.italian', 'minor', 2000, None, sp=C, pct=16, cert='', src=W, note=(
    'Italian residents, 16% (CIA World Factbook)', '意大利籍居民，占16%（《世界概况》）'))
add(MC, 'religion', 'rel.catholicism', 'predominant', pct=90, cert='', src=W, note=(
    'Catholics, 90% (CIA World Factbook)', '天主教徒，占90%（《世界概况》）'))

# =============================================================== the colonial powers outside West Europe
GE = 'P01035'
RS = S('german_reich_statistics')
add(GE, 'ethnic_group', 'eth.german', 'predominant', pct=92.05, year=1900, cert='', src=RS, note=(
    'Germans: German the native language of 92.05% of the citizens in 1900', '德意志人：1900年92.05%的公民以德语为母语'))
add(GE, 'ethnic_group', 'eth.pole', 'small', pct=5.91, year=1900, cert='', src=RS, note=(
    'Poles: Polish 5.48%, with Masurian and Kashubian 5.91% in 1900', '波兰人：1900年波兰语占5.48%，加上马祖里语与卡舒比语共5.91%'))
add(GE, 'language', 'lang.german', 'predominant', pct=92.05, year=1900, cert='', src=RS, note=('German, 92.05% in 1900', '德语，1900年占92.05%'))
add(GE, 'language', 'lang.polish', 'small', pct=5.48, year=1900, cert='', src=RS, note=('Polish, 5.48% in 1900', '波兰语，1900年占5.48%'))
add(GE, 'religion', 'rel.protestantism', 'majority', pct=62.63, year=1880, cert='', src=RS, note=('Protestants, 62.63% in 1880', '新教徒，1880年占62.63%'))
add(GE, 'religion', 'rel.catholicism', 'major', pct=35.89, year=1880, cert='', src=RS, note=('Catholics, 35.89% in 1880', '天主教徒，1880年占35.89%'))
GC = ('the colonies counted 11,979,000 people in 1912 (German East Africa 7.5 million, Kamerun 4.6 million)',
      '1912年殖民地人口共11,979,000人（德属东非750万、喀麦隆460万）')
for att, val, band, en, zh in [
        ('ethnic_group', 'eth.german', 'majority', 'Germans, about 78% with the colonies; ' + GC[0], '德意志人，计入殖民地约占78%；' + GC[1]),
        ('ethnic_group', 'eth.bantu', 'minor', 'Bantu peoples of German East Africa and Kamerun, about 14%', '德属东非与喀麦隆的班图诸民族，约占14%'),
        ('language', 'lang.german', 'majority', 'German, about 78% with the colonies', '德语，计入殖民地约占78%'),
        ('language', 'lang.bantu', 'minor', 'Bantu languages of German East Africa and Kamerun', '德属东非与喀麦隆的班图诸语言'),
        ('religion', 'rel.protestantism', 'majority', 'Protestants, about 52% with the colonies', '新教徒，计入殖民地约占52%'),
        ('religion', 'rel.catholicism', 'major', 'Catholics, about 31% with the colonies', '天主教徒，计入殖民地约占31%'),
        ('religion', 'rel.african_traditional', 'minor', 'Traditional religions of the African colonies, about 12%', '非洲殖民地的传统宗教，约占12%')]:
    emp(GE, att, val, band, 1885, 1914, src=S('german_reich_statistics', 'colonial_population_notes'), note=rec(en, zh))

SPH = ('the Philippines counted 5,984,727 Christians at the census of 1887', '1887年菲律宾人口普查计基督徒5,984,727人')
for pid in ('P01036', 'P01037'):
    add(pid, 'language', 'lang.spanish', 'majority', src=W, note=lit('Spanish (Castilian)', '西班牙语（卡斯蒂利亚语）'))
    add(pid, 'language', 'lang.catalan', 'minor', src=W, note=lit('Catalan of Catalonia, Valencia and the Balearics', '加泰罗尼亚、巴伦西亚与巴利阿里群岛的加泰罗尼亚语'))
    add(pid, 'language', 'lang.galician', 'small', src=W, note=lit('Galician', '加利西亚语'))
    for att, val, band, en, zh in [
            ('ethnic_group', 'eth.spaniard', 'majority', 'Spaniards with the creoles of Cuba and Puerto Rico, about 73% of 25 million', '西班牙人（含古巴与波多黎各的土生白人），约占2500万人的73%'),
            ('ethnic_group', 'eth.austronesian', 'major', 'The peoples of the Philippines (Visayans, Tagalogs, Ilocanos and others), about a quarter: ' + SPH[0], '菲律宾诸民族（米沙鄢人、他加禄人、伊洛卡诺人等），约占四分之一：' + SPH[1]),
            ('language', 'lang.spanish', 'majority', 'Spanish, about 58% with Cuba and Puerto Rico', '西班牙语，计入古巴与波多黎各约占58%'),
            ('language', 'lang.catalan', 'minor', 'Catalan, about 12%', '加泰罗尼亚语，约占12%'),
            ('language', 'lang.galician', 'small', 'Galician, about 6%', '加利西亚语，约占6%'),
            ('language', 'lang.central_philippine', 'minor', 'The Central Philippine languages (Tagalog, Cebuano, Hiligaynon, Waray, Bikol)', '中菲律宾诸语言（他加禄语、宿务语、希利盖农语、瓦赖语、比科尔语）')]:
        emp(pid, att, val, band, None if pid == 'P01036' else 1874, None if pid == 'P01036' else 1898,
            src=S('colonial_population_notes'), note=rec(en, zh))
    add(pid, 'religion', 'rel.catholicism', 'predominant', src=W, note=lit('Catholics', '天主教徒')) if pid == 'P01037' else None
for pid in ('P01036', 'P01037'):
    r = row(pid, 'ethnic_group', 'eth.spaniard', 'predominant')
    setrow(r, note_en='Spaniards, with Catalans, Basques and Galicians (the home country; the colonies in the rows with colonies)',
           note_zh='西班牙人，含加泰罗尼亚人、巴斯克人与加利西亚人（本土；殖民地见含殖民地的数据）',
           reason='a home row (standards v1.86 §7.1, S544 D2 c)')

PT = 'P01059'
add(PT, 'language', 'lang.portuguese', 'predominant', src=W, note=lit('Portuguese; Mirandese recognised in 1999', '葡萄牙语；1999年承认米兰达语'))
setrow(row(PT, 'ethnic_group', 'eth.portuguese', 'predominant'), note_en='Portuguese (the home country; the colonies to 1975 in the '
       'rows with colonies)', note_zh='葡萄牙人（本土；1975年前的殖民地见含殖民地的数据）', reason='a home row (standards v1.86 §7.1, S544 D2 c)')
PC = ('Portugal 5.9 million and the colonies 7.6 million in 1910; 9.0 and 14 million in 1965', '1910年葡萄牙590万、殖民地760万；1965年分别为900万与1400万')
for att, val, band, a_, b_, en, zh in [
        ('ethnic_group', 'eth.portuguese', 'major', 1910, 1974, 'The Portuguese with the settlers, about 40-45%: ' + PC[0], '葡萄牙人（含移民），约占40%—45%：' + PC[1]),
        ('ethnic_group', 'eth.bantu', 'major', 1910, 1955, 'The Bantu peoples of Angola and Mozambique (Ovimbundu, Mbundu, Kongo, Makua, Tsonga and others)', '安哥拉与莫桑比克的班图诸民族（南姆本杜人、姆本杜人、刚果人、马库阿人、聪加人等）'),
        ('ethnic_group', 'eth.bantu', 'majority', 1956, 1974, 'The Bantu peoples of Angola and Mozambique, about half by the 1960s', '安哥拉与莫桑比克的班图诸民族，至20世纪60年代约占一半'),
        ('language', 'lang.portuguese', 'major', 1910, 1974, 'Portuguese', '葡萄牙语'),
        ('language', 'lang.bantu', 'major', 1910, 1955, 'The Bantu languages of Angola and Mozambique (Umbundu, Kimbundu, Kongo, Makhuwa and others)', '安哥拉与莫桑比克的班图诸语言（翁本杜语、姆本杜语、刚果语、马库阿语等）'),
        ('language', 'lang.bantu', 'majority', 1956, 1974, 'The Bantu languages of Angola and Mozambique', '安哥拉与莫桑比克的班图诸语言'),
        ('religion', 'rel.catholicism', 'major', 1910, 1939, 'Catholics of Portugal and the colonial converts', '葡萄牙与殖民地皈依者中的天主教徒'),
        ('religion', 'rel.catholicism', 'majority', 1940, 1974, 'Catholics, about 52% in 1965 with the missions of Angola and Mozambique', '天主教徒，计入安哥拉与莫桑比克的传教成果，1965年约占52%'),
        ('religion', 'rel.african_traditional', 'major', 1910, 1974, 'Traditional religions of Angola, Mozambique and Guinea, about 35-41%', '安哥拉、莫桑比克与几内亚的传统宗教，约占35%—41%'),
        ('religion', 'rel.islam', 'small', 1950, 1974, 'Muslims of northern Mozambique and Guinea', '莫桑比克北部与几内亚的穆斯林')]:
    emp(PT, att, val, band, a_, b_, sp=C if a_ in (1956, 1940, 1950) else '', src=CP, note=rec(en, zh))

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
            setrow(r, is_primary=want, reason='primary row by standards §7.5 after the Tier A fill')
    changed_primary.append((pid, att, new['value_id'], new['role'], new['start']))

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)

if not DRY:
    d.save()
    ap = 'docs/accepted-warnings.csv'
    with open(ap, encoding='utf-8', newline='') as f:
        lines = f.read().split('\n')
    keep = [l for l in lines if not l.startswith('V12,eth.luxembourger,')]
    with open(ap, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(keep))
    print(f'  {ap}: {len(lines) - len(keep)} V12 row removed (Luxembourger now used by a prevalence row)')
