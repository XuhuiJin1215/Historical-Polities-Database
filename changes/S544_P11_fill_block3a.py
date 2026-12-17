"""S544 - P11-5a: Tier A prevalence fill, block 3 part 1 (Europe without West Europe and the colonial powers; S538 D4 a,
S543 D6 a).

Europe has 163 Tier A axis gaps (96 polities). The session is split (S543 D6 a): this part (5a) takes the 112 gaps of the
Central, East, North and South European polities that held no overseas colonies; part 5b (S545) takes West Europe (44 gaps)
and the colonial powers elsewhere (German Empire, Spain 1873-1931, Portugal 1910-), whose bands depend on decision D2 (do the
colonies' peoples count in the bands, as standards §7.1 and the Empire of Japan's rows have it?).
Rules as S541-S543 (standards §7.1): one row per band, a new row only where a value crosses a band, the crossing dated
`circa` between measurements; census and survey figures in share_pct/share_year; bands from narrative literature `probable`;
rows cut to the polity's spans; the bands count the population of the territory that the measures count (§7b).

Choices (the D numbers of the report; switches below):
  D3  Denmark and Sweden: the stored ethnic rows split where the counted territory changes the band (Norway counted in
      Denmark 1537-1814, Finland in Sweden 1250-1809); Norwegians *major* added for 1537-1814.
  D4  Left unassessed: ethnic group of the Roman Republic, the Roman Empire, the Western Roman Empire and the Byzantine
      Empire before 641; Macedonia's ethnic group and language and its religion after 334 BCE; the Roman Republic's language
      after 338 BCE; the Habsburg hereditary lands' (Archduchy of Austria) ethnic group and language 1720-1850 and religion
      c. 1530-c. 1630; the Soviet Union's religion (D5).
  D5  Soviet Union religion: left unassessed (one census, 1937, suppressed, adults only, not by denomination in the
      sources read).
  D6  Language censuses as the basis of ethnic bands where no ethnicity was asked (Austria-Hungary 1910, Switzerland); new
      terms Romands (eth.romand), Liechtensteiners (eth.liechtensteiner), Yiddish (lang.yiddish).
Run from the repo root:  python changes/S544_P11_fill_block3a.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S544'
DRY = '--dry' in sys.argv
D3_NORDIC_FIX = True
D5_USSR_RELIGION_1937 = False

d = Data('.', session=SES)
A = d.t['polity_attributes']
SPAN = collections.defaultdict(list)
for s in d.t['spans']:
    SPAN[s['polity_id']].append((int(s['start']), int(s['end']) if s['end'] else None))
BANDS = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal']
cnt = collections.Counter()
touched = set()
skipped = []

# =============================================================== sources
SRC = [
    ('enwiki_s544_demography', 'English Wikipedia: "Russian Empire Census", "Russian Empire", "1937 Soviet census", "Languages of '
     'the Soviet Union", "2021 Russian census", "Demographics of Hungary", "Kingdom of Hungary", "Religion in Hungary", '
     '"Austria-Hungary", "Ethnic and religious composition of Austria-Hungary", "1931 Polish census", "Languages of Switzerland", '
     '"Religion in Switzerland", "Demographics of Liechtenstein", "Religion in Liechtenstein", "Church of Sweden", "Church of '
     'Norway", "Church of Denmark", "Religion in Finland", "Religion in Iceland", "Religion in the Czech Republic", '
     '"Demographics of Slovakia", "Languages of …" (Albania, Belarus, Bosnia and Herzegovina, Bulgaria, Croatia, Hungary, '
     'Lithuania, Malta, Moldova, Montenegro, North Macedonia, Poland, Romania, Serbia, Slovenia, Spain), "Demographics of '
     'Croatia", "Demographics of Kosovo", "Demographics of Moldova", "Demographics of the Czech Republic", "Transnistria", '
     '"Kingdom of Yugoslavia", "Religion in Greece", "Religion in Malta", "Religion in San Marino" (census tables and survey '
     'figures with their references)', 'https://en.wikipedia.org/wiki/Russian_Empire_Census', '2026-12-16',
     'Read through the MediaWiki pages; the census figures quoted in the notes come from these tables'),
    ('russian_census_1897', 'First General Census of the Russian Empire, 1897: population by native language and by faith (the '
     'Demoscope Weekly tables)', 'http://www.demoscope.ru/weekly/ssp/rus_lan_97.php', '2026-12-16',
     'Read through enwiki "Russian Empire Census"; Finland, Bukhara and Khiva not covered'),
    ('kabuzan_1990', 'V. M. Kabuzan, Narody Rossii v XVIII veke: chislennost\' i etnicheskii sostav (Moscow: Nauka, 1990)', '',
     '2026-12-16', 'The Russian share of the empire\'s people, 70.7% in 1719 and 44.6% in 1917, with 20.1 million Russians in '
     '1795; read through ruwiki "Русские"'),
    ('census_austria_hungary_1910', 'Censuses of 31 December 1910 of the Austrian and Hungarian halves and of Bosnia and '
     'Herzegovina: language of everyday use (Austria), mother tongue (Hungary) and religion, as tabulated in Geographischer Atlas '
     'zur Vaterlandskunde (1911), Tabelle 3', '', '2026-12-16',
     'Read through enwiki "Ethnic and religious composition of Austria-Hungary" and "Austria-Hungary"'),
    ('polish_census_1931', 'Główny Urząd Statystyczny, Drugi powszechny spis ludności z dn. 9.XII.1931 r. (Warsaw, 1938): '
     'population by first language and by faith', '', '2026-12-16', 'Read through enwiki "1931 Polish census"'),
    ('swiss_fso_census', 'Swiss Federal Statistical Office: federal censuses 1850-2000 and the structural surveys from 2010 '
     '(main language; religion 1900-2023)', 'https://www.bfs.admin.ch/', '2026-12-16',
     'Read through enwiki "Languages of Switzerland" and "Religion in Switzerland"'),
    ('liechtenstein_statistics', 'Amt für Statistik, Liechtenstein: population by nationality, main language (2010, 2020) and '
     'religion (1980-2020)', 'https://www.llv.li/', '2026-12-16',
     'Read through enwiki "Demographics of Liechtenstein" and "Religion in Liechtenstein"'),
    ('nordic_church_statistics', 'Membership of the national Lutheran churches: Church of Sweden (1980-2024), Church of Norway '
     '(Statistics Norway, 2000-2025), Church of Denmark (Statistics Denmark, 1990-2025), Statistics Finland (religious '
     'affiliation 1900-2024), Statistics Iceland (registration in religious organisations, 1990-2026)', '', '2026-12-16',
     'Read through the enwiki church and "Religion in …" articles'),
    ('czso_census', 'Czech Statistical Office: censuses of 1991, 2001, 2011 and 2021 (religion, mother tongue)',
     'https://www.czso.cz/', '2026-12-16', 'Read through enwiki "Religion in the Czech Republic"'),
    ('rosstat_census_2021', 'Federal State Statistics Service (Rosstat): All-Russian population census 2021, ethnicity',
     'https://rosstat.gov.ru/', '2026-12-16', 'Read through enwiki "2021 Russian census" (shares of all residents and of those '
     'who stated an ethnicity)'),
    ('kosovo_census_2024', 'Kosovo Agency of Statistics: census of April 2024 (ethnicity, native language)',
     'https://ask.rks-gov.net/', '2026-12-16', 'Read through enwiki "Demographics of Kosovo"'),
    ('stark_1996', 'Rodney Stark, The Rise of Christianity: A Sociologist Reconsiders History (Princeton University Press, '
     '1996), the growth curve of the Christian share (about 2% in 250, 10% in 300, over half by 350)', '', '2026-12-16',
     'A modelled estimate, contested in detail but the usual reference for the order of magnitude (not re-read this session)'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
TERM_SRC = 'enwiki;enwiki_s544_demography'
d.add_term('ethnic_groups', id='eth.romand', en='Romand (French-speaking Swiss)', zh='瑞士法语区人', parent='eth.romance_peoples',
           note_en='The French-speaking Swiss of the Romandy', note_zh='罗曼德地区讲法语的瑞士人', level='people', wikidata='',
           source=TERM_SRC)
d.add_term('ethnic_groups', id='eth.liechtensteiner', en='Liechtensteiner', zh='列支敦士登人', parent='eth.germanic_peoples',
           note_en='', note_zh='', level='people', wikidata='', source=TERM_SRC)
d.add_term('languages', id='lang.yiddish', en='Yiddish', zh='意第绪语', parent='lang.west_germanic', note_en='', note_zh='',
           level='language', iso639_3='yid', glottocode='yidd1255', wikidata='Q8641', source=TERM_SRC)
d.add_term('languages', id='lang.galician', en='Galician', zh='加利西亚语', parent='lang.west_iberian', note_en='', note_zh='',
           level='language', iso639_3='glg', glottocode='gali1258', wikidata='Q9307', source=TERM_SRC)
cnt['terms'] += 4


# =============================================================== helpers (as S541/S542)
def bounds(pid):
    a = min(s for s, _ in SPAN[pid]); ends = [e for _, e in SPAN[pid]]
    return a, (None if None in ends else max(ends))


def yrs(r, pid):
    a, b = bounds(pid)
    return (int(r['start']) if r['start'] else a, int(r['end']) if r['end'] else (b if b is not None else 9999))


def stored(pid, att, val, s, e):
    for r in A:
        if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] in BANDS:
            a, b = yrs(r, pid)
            if not (b <= s or a >= e) or (a, b) == (s, e):
                return r
    return None


def add(pid, att, val, band, s=None, e=None, *, note, pct='', year='', cert='probable', src='enwiki', sp='', ep=''):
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
        hit = stored(pid, att, val, lo, 9999 if hi is None else hi)
        if hit:
            skipped.append((pid, att, val, band, lo, hi, f'stored {hit["role"]} {hit["start"]}-{hit["end"]}')); continue
        f = dict(note_en=note[0], note_zh=note[1])
        if cert:
            f['certainty'] = cert
        if pct and (year == '' or lo <= int(year) <= (9999 if hi is None else hi)):
            f.update(share_pct='%g' % float(pct), share_year=year)      # the workbook writes numbers without trailing zeros
        if sp and lo == s1:
            f['start_precision'] = sp
        if ep and hi == e1:
            f['end_precision'] = ep
        d.add_attribute(pid, att, val, band, source=src, start=lo, end='' if hi is None else hi, **f)
        touched.add((pid, att)); cnt[att] += 1


def row(pid, att, val, role, start=None):
    rs = [r for r in A if r['polity_id'] == pid and r['attribute'] == att and r['value_id'] == val and r['role'] == role
          and (start is None or r['start'] == str(start))]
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
W = 'enwiki;enwiki_s544_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s544_demography') + k)
C, PR = 'circa', 'probable'

# =============================================================== CENTRAL EUROPE
# --- Holy Roman Empire (843-1806); counted territory as the measures: imperial Italy 962-c. 1250, the Bohemian lands 1749-1806
HRE = 'P00338'
add(HRE, 'ethnic_group', 'eth.german', 'predominant', 843, 962, src=W, note=lit(
    'The peoples of East Francia (Franks, Saxons, Bavarians, Swabians, Thuringians), with Slavs on the eastern marches',
    '东法兰克的诸民族（法兰克人、萨克森人、巴伐利亚人、施瓦本人、图林根人），东部边区有斯拉夫人'))
add(HRE, 'ethnic_group', 'eth.german', 'majority', 962, 1250, ep=C, src=W, note=lit(
    'Germans, about 4 of 7 million in 1000, while imperial rule in Italy lasted', '德意志人，帝国统治意大利期间约占700万中的400万（1000年）'))
add(HRE, 'ethnic_group', 'eth.italian', 'major', 962, 1250, ep=C, src=W, note=lit(
    'Italians of the Kingdom of Italy, about 3 of 7 million in 1000; imperial rule there lapsed in the 13th century',
    '意大利王国的意大利人，1000年约占700万中的300万；13世纪帝国在当地的统治名存实亡'))
add(HRE, 'ethnic_group', 'eth.german', 'predominant', 1250, 1749, sp=C, src=W, note=lit(
    'Germans; Dutch and Flemings of the Burgundian Netherlands (to 1648) and French speakers of Lorraine and the Free County among the rest',
    '德意志人；其余有勃艮第尼德兰的荷兰人与佛拉芒人（至1648年）及洛林与弗朗什-孔泰的法语居民'))
add(HRE, 'ethnic_group', 'eth.german', 'majority', 1749, 1806, src=W, note=lit(
    'Germans, about four-fifths once the Bohemian lands are counted (from 1749)', '德意志人，计入波希米亚诸领地（1749年起）后约占五分之四'))
add(HRE, 'ethnic_group', 'eth.czech', 'minor', 1749, 1806, src=W, note=lit(
    'Czechs of Bohemia and Moravia, about a tenth of the Empire\'s 27 million in 1790', '波希米亚与摩拉维亚的捷克人，约占1790年帝国2700万人口的十分之一'))
add(HRE, 'language', 'lang.old_high_german', 'predominant', 843, 962, src=W, note=lit(
    'Old High German, with the Old Saxon (Low German) dialects of the north', '古高地德语，北部为古萨克森语（低地德语）方言'))
add(HRE, 'language', 'lang.old_high_german', 'majority', 962, 1049, ep=C, src=W, note=lit(
    'Old High German and Old Saxon, of the German lands', '古高地德语与古萨克森语，德意志诸地的语言'))
add(HRE, 'language', 'lang.middle_high_german', 'majority', 1050, 1250, sp=C, ep=C, src=W, note=lit(
    'Middle High German, with Middle Low German in the north', '中古高地德语，北部为中古低地德语'))
add(HRE, 'language', 'lang.italian', 'major', 962, 1250, ep=C, src=W, note=lit(
    'The Italo-Romance vernaculars of imperial Italy', '帝国治下意大利的意大利-罗曼诸方言'))
add(HRE, 'language', 'lang.middle_high_german', 'predominant', 1250, 1349, sp=C, ep=C, src=W, note=lit(
    'Middle High German and Middle Low German', '中古高地德语与中古低地德语'))
add(HRE, 'language', 'lang.german', 'predominant', 1350, 1749, sp=C, src=W, note=lit(
    'German (Early New High German from about 1350, with the Low German dialects); Dutch in the Netherlands to 1648',
    '德语（约1350年起为早期新高地德语，含低地德语诸方言）；1648年前尼德兰讲荷兰语'))
add(HRE, 'language', 'lang.german', 'majority', 1749, 1806, src=W, note=lit(
    'German, about four-fifths with the Bohemian lands', '德语，计入波希米亚诸领地后约占五分之四'))
add(HRE, 'language', 'lang.czech', 'minor', 1749, 1806, src=W, note=lit('Czech of Bohemia and Moravia', '波希米亚与摩拉维亚的捷克语'))
add(HRE, 'religion', 'rel.catholicism', 'predominant', 843, 1530, ep=C, src=W, note=lit(
    'Catholic Christianity, before the Reformation', '宗教改革前的天主教'))
add(HRE, 'religion', 'rel.catholicism', 'major', 1530, 1620, sp=C, ep=C, src=W, note=lit(
    'Catholics, reduced by the Reformation to the Habsburg, Bavarian and ecclesiastical lands', '天主教徒，宗教改革后主要限于哈布斯堡、巴伐利亚与教会领地'))
add(HRE, 'religion', 'rel.protestantism', 'major', 1530, 1560, sp=C, ep=C, src=W, note=lit(
    'Lutherans and Reformed, spreading through the princely states and towns', '路德宗与归正宗，在诸侯国与城市中传播'))
add(HRE, 'religion', 'rel.protestantism', 'majority', 1560, 1620, sp=C, ep=C, src=W, note=lit(
    'Protestants, the larger part of the Empire\'s people at the height of the Reformation (about 1570)', '新教徒，宗教改革鼎盛时（约1570年）占帝国人口多数'))
add(HRE, 'religion', 'rel.catholicism', 'majority', 1620, 1806, sp=C, src=W, note=lit(
    'Catholics, after the Counter-Reformation in the Habsburg lands, Bohemia and the Upper Palatinate', '天主教徒，哈布斯堡领地、波希米亚与上普法尔茨反宗教改革之后'))
add(HRE, 'religion', 'rel.protestantism', 'major', 1620, 1806, sp=C, src=W, note=lit(
    'Lutherans and Reformed of the northern and central states', '北部与中部诸邦的路德宗与归正宗'))

# --- Kingdom of Hungary (895-1849); with Croatia, without Transylvania 1541-1848 (as the measures)
HU = 'P00367'
HUN_EST = ('Estimates of the Hungarian share tabulated in enwiki "Demographics of Hungary": about two-thirds around 900, 70-80% in '
           '1222, 60-70% with Croatia in 1370, 75-90% in 1490, 50-55% in 1699',
           '维基“匈牙利人口”所列匈牙利人比例的各家估计：约900年约三分之二，1222年为70%—80%，1370年（含克罗地亚）为60%—70%，1490年为75%—90%，1699年为50%—55%')
add(HU, 'ethnic_group', 'eth.magyar', 'majority', 895, 1700, ep=C, src=W, note=lit('Hungarians. ' + HUN_EST[0], '匈牙利人。' + HUN_EST[1]))
add(HU, 'ethnic_group', 'eth.magyar', 'major', 1700, None, sp=C, src=W, note=lit(
    'Hungarians after the Ottoman wars and the resettlement: 35-55% in the estimates for 1720 and 1790, 41.6% in 1846 (with Croatia)',
    '奥斯曼战争与移民安置之后的匈牙利人：1720年与1790年的估计为35%—55%，1846年为41.6%（含克罗地亚）'))
for v, lv, en, zh in [('eth.slovak', 'lang.slovak', 'Slovaks of Upper Hungary', '上匈牙利的斯洛伐克人'),
                      ('eth.german', 'lang.german', 'Germans, old town burghers and the settlers of the 18th-century resettlement',
                       '德意志人，旧城市市民与18世纪安置的移民'),
                      ('eth.romanian', 'lang.romanian', 'Romanians of the Banat, Partium and Crișana', '巴纳特、帕尔蒂乌姆与克里沙纳的罗马尼亚人')]:
    add(HU, 'ethnic_group', v, 'minor', 1720, None, sp=C, src=W, note=lit(
        en + ' (in the kingdom with Croatia-Slavonia, Romanians 17%, Slovaks 13% and Germans 10% in 1869)',
        zh + '（1869年王国含克罗地亚-斯拉沃尼亚，罗马尼亚人占17%，斯洛伐克人13%，德意志人10%）'))
    ln = {'lang.slovak': ('Slovak', '斯洛伐克语'), 'lang.german': ('German', '德语'), 'lang.romanian': ('Romanian', '罗马尼亚语')}[lv]
    add(HU, 'language', lv, 'minor', 1720, None, sp=C, src=W, note=lit(ln[0] + ', following the ethnic band', ln[1] + '，与民族比例相应'))
add(HU, 'language', 'lang.old_hungarian', 'majority', 895, 1526, src=W, note=lit(
    'Old Hungarian, the language of the Hungarians (the period ends with Mohács, 1526)', '古匈牙利语，匈牙利人的语言（此期以1526年莫哈奇之战为界）'))
add(HU, 'language', 'lang.hungarian', 'majority', 1526, 1700, ep=C, src=W, note=lit(
    'Hungarian, of the Hungarians (50-55% in 1699)', '匈牙利语，匈牙利人的语言（1699年占50%—55%）'))
add(HU, 'language', 'lang.hungarian', 'major', 1700, None, sp=C, src=W, note=lit(
    'Hungarian, of the Hungarians (41.6% in 1846 with Croatia)', '匈牙利语，匈牙利人的语言（1846年含克罗地亚占41.6%）'))
add(HU, 'religion', 'rel.tengrism', 'predominant', 895, 999, ep=C, src=W, note=lit(
    'The traditional religion of the Hungarian tribes, before the conversion under Stephen I', '斯蒂芬一世改宗之前匈牙利诸部的传统宗教'))
add(HU, 'religion', 'rel.catholicism', 'predominant', 1000, 1550, sp=C, ep=C, src=W, note=lit(
    'Catholic Christianity; Orthodox Serbs and Vlachs on the southern and eastern margins', '天主教；南部与东部边地有东正教的塞尔维亚人与弗拉赫人'))
add(HU, 'religion', 'rel.protestantism', 'majority', 1570, 1680, sp=C, ep=C, src=W, note=lit(
    'Lutherans and Calvinists: Protestantism was adopted by most Hungarians in the 16th century', '路德宗与加尔文宗：16世纪多数匈牙利人皈依新教'))
add(HU, 'religion', 'rel.catholicism', 'major', 1570, 1680, sp=C, ep=C, src=W, note=lit(
    'Catholics, regaining ground with the Counter-Reformation', '天主教徒，随反宗教改革逐渐恢复'))
add(HU, 'religion', 'rel.catholicism', 'majority', 1680, None, sp=C, src=W, note=lit(
    'Catholics (Greek Catholics included), after the Counter-Reformation and the resettlement', '天主教徒（含希腊礼天主教徒），反宗教改革与移民安置之后'))
add(HU, 'religion', 'rel.protestantism', 'major', 1680, None, sp=C, src=W, note=lit(
    'Calvinists and Lutherans, chiefly Hungarians, Slovaks and Germans', '加尔文宗与路德宗，主要为匈牙利人、斯洛伐克人与德意志人'))
add(HU, 'religion', 'rel.eastern_orthodoxy', 'minor', 1700, None, sp=C, src=W, note=lit(
    'Orthodox Serbs and Romanians', '东正教的塞尔维亚人与罗马尼亚人'))

# --- Archduchy of Austria (1453-1867): the hereditary lands to 1720; the whole empire with Hungary 1850-1867 (D4: 1720-1850 left)
AT = 'P00726'
add(AT, 'ethnic_group', 'eth.german', 'majority', 1453, 1720, src=W, note=lit(
    'Germans of the hereditary lands (Austria, Styria, Carinthia, Tyrol)', '世袭领地（奥地利、施蒂利亚、克恩顿、蒂罗尔）的德意志人'))
add(AT, 'ethnic_group', 'eth.slovene', 'minor', 1453, 1720, src=W, note=lit(
    'Slovenes of Carniola, Lower Styria and southern Carinthia', '卡尼奥拉、下施蒂利亚与克恩顿南部的斯洛文尼亚人'))
add(AT, 'language', 'lang.german', 'majority', 1453, 1720, src=W, note=lit('German (Austro-Bavarian and Alemannic)', '德语（奥地利-巴伐利亚方言与阿勒曼尼方言）'))
add(AT, 'language', 'lang.slovene', 'minor', 1453, 1720, src=W, note=lit('Slovene', '斯洛文尼亚语'))
for v, lv, b, en, zh in [('eth.german', 'lang.german', 'major', 'Germans', '德意志人'), ('eth.magyar', 'lang.hungarian', 'minor', 'Hungarians', '匈牙利人'),
                         ('eth.czech', 'lang.czech', 'minor', 'Czechs', '捷克人')]:
    add(AT, 'ethnic_group', v, b, 1850, 1867, src=W, note=lit(
        en + ' of the whole empire with Hungary (the census of 1857; compare Austria-Hungary in 1910)', '全帝国（含匈牙利）的' + zh + '（1857年人口普查；参照1910年奥匈帝国）'))
    add(AT, 'language', lv, b, 1850, 1867, src=W, note=lit(
        'The language of the ' + en + ' (the census of 1857)', zh + '的语言（1857年人口普查）'))
add(AT, 'religion', 'rel.catholicism', 'predominant', 1453, 1530, ep=C, src=W, note=lit(
    'Catholic Christianity before the Reformation (the Protestant decades c. 1530-c. 1630 are not assessed)', '宗教改革前的天主教（约1530—1630年新教盛行的数十年未作评估）'))
add(AT, 'religion', 'rel.catholicism', 'predominant', 1630, 1850, sp=C, src=W, note=lit(
    'Catholics after the Counter-Reformation (Greek Catholics of Galicia included); Orthodox Romanians and Serbs of Transylvania and the Banat and Protestants a small part',
    '反宗教改革后的天主教徒（含加利西亚的希腊礼天主教徒）；特兰西瓦尼亚与巴纳特的东正教罗马尼亚人与塞尔维亚人及新教徒为少数'))
add(AT, 'religion', 'rel.catholicism', 'majority', 1850, 1867, src=W, note=lit(
    'Catholics of the whole empire with Hungary (76.6% in Austria-Hungary in 1910)', '全帝国（含匈牙利）的天主教徒（1910年奥匈帝国为76.6%）'))
add(AT, 'religion', 'rel.protestantism', 'small', 1850, 1867, src=W, note=lit(
    'Protestants, chiefly of Hungary and Transylvania', '新教徒，主要在匈牙利与特兰西瓦尼亚'))
add(AT, 'religion', 'rel.eastern_orthodoxy', 'small', 1850, 1867, src=W, note=lit(
    'Orthodox Romanians and Serbs', '东正教的罗马尼亚人与塞尔维亚人'))

# --- Kingdom of Prussia (1525-1867; the Duchy alone to 1701)
PRU = 'P00780'
add(PRU, 'ethnic_group', 'eth.german', 'majority', 1525, 1701, src=W, note=lit(
    'Germans of ducal Prussia, beside the Masurian Poles of the south and the Lithuanians of the north-east', '普鲁士公国的德意志人，南部有马祖里波兰人，东北部有立陶宛人'))
add(PRU, 'ethnic_group', 'eth.pole', 'minor', 1525, 1701, src=W, note=lit('Masurian Poles', '马祖里波兰人'))
add(PRU, 'ethnic_group', 'eth.lithuanian', 'minor', 1525, 1701, src=W, note=lit('Lithuanians of Prussian Lithuania', '普鲁士立陶宛的立陶宛人'))
add(PRU, 'ethnic_group', 'eth.german', 'predominant', 1701, 1793, src=W, note=lit(
    'Germans of the Brandenburg-Prussian lands', '勃兰登堡-普鲁士诸领地的德意志人'))
add(PRU, 'ethnic_group', 'eth.pole', 'small', 1701, 1772, src=W, note=lit(
    'Poles: the Masurians, and from 1742 the Polish-speaking Upper Silesians', '波兰人：马祖里人，1742年起另有讲波兰语的上西里西亚人'))
add(PRU, 'ethnic_group', 'eth.pole', 'minor', 1772, 1793, src=W, note=lit(
    'Poles, with West Prussia and the Netze District (1772)', '波兰人，含西普鲁士与诺特奇区（1772年）'))
add(PRU, 'ethnic_group', 'eth.german', 'majority', 1793, 1807, src=W, note=lit(
    'Germans, with South Prussia and New East Prussia taken in the second and third partitions of Poland', '德意志人；第二、三次瓜分波兰取得南普鲁士与新东普鲁士'))
add(PRU, 'ethnic_group', 'eth.pole', 'major', 1793, 1807, src=W, note=lit(
    'Poles, about a third of the 8.7 million subjects of 1797', '波兰人，约占1797年870万臣民的三分之一'))
add(PRU, 'ethnic_group', 'eth.german', 'predominant', 1807, 1867, src=W, note=lit(
    'Germans; the Poles of Posen, West Prussia and Upper Silesia about a tenth after 1815', '德意志人；1815年后波森、西普鲁士与上西里西亚的波兰人约占十分之一'))
add(PRU, 'ethnic_group', 'eth.pole', 'small', 1807, 1815, src=W, note=lit('Poles of the rump kingdom after Tilsit', '提尔西特和约后残存王国的波兰人'))
add(PRU, 'ethnic_group', 'eth.pole', 'minor', 1815, 1867, src=W, note=lit(
    'Poles of the Grand Duchy of Posen, West Prussia and Upper Silesia, with the Masurians', '波森大公国、西普鲁士与上西里西亚的波兰人及马祖里人'))
for (v, b, s, e) in [('lang.german', 'majority', 1525, 1701), ('lang.polish', 'minor', 1525, 1701), ('lang.lithuanian', 'minor', 1525, 1701),
                     ('lang.german', 'predominant', 1701, 1793), ('lang.polish', 'small', 1701, 1772), ('lang.polish', 'minor', 1772, 1793),
                     ('lang.german', 'majority', 1793, 1807), ('lang.polish', 'major', 1793, 1807), ('lang.german', 'predominant', 1807, 1867),
                     ('lang.polish', 'small', 1807, 1815), ('lang.polish', 'minor', 1815, 1867)]:
    en = {'lang.german': 'German', 'lang.polish': 'Polish (Masurian and Upper Silesian dialects included)', 'lang.lithuanian': 'Lithuanian'}[v]
    zh = {'lang.german': '德语', 'lang.polish': '波兰语（含马祖里与上西里西亚方言）', 'lang.lithuanian': '立陶宛语'}[v]
    add(PRU, 'language', v, b, s, e, src=W, note=lit(en + ', following the ethnic bands', zh + '，与民族比例相应'))
add(PRU, 'religion', 'rel.protestantism', 'predominant', 1525, 1742, src=W, note=lit(
    'Lutherans, with the Reformed court and Huguenot settlers', '路德宗，另有归正宗宫廷与胡格诺派移民'))
add(PRU, 'religion', 'rel.protestantism', 'majority', 1742, 1867, src=W, note=lit(
    'Protestants, 64.9% of Prussia\'s people in 1871 (with the lands annexed in 1866)', '新教徒，1871年占普鲁士人口的64.9%（含1866年并入之地）'))
add(PRU, 'religion', 'rel.catholicism', 'minor', 1742, 1772, src=W, note=lit('Catholics of Silesia', '西里西亚的天主教徒'))
add(PRU, 'religion', 'rel.catholicism', 'major', 1772, 1867, src=W, note=lit(
    'Catholics of the Polish lands, Silesia and, from 1815, the Rhineland and Westphalia (33.5% in 1871)', '波兰诸地、西里西亚以及1815年起莱茵兰与威斯特伐利亚的天主教徒（1871年占33.5%）'))

# --- Polish-Lithuanian Commonwealth (1569-1795): language axis
PLC = 'P00804'
add(PLC, 'language', 'lang.polish', 'major', src=W, note=lit(
    'Polish, of the Poles and increasingly of the Lithuanian and Ruthenian nobility and towns', '波兰语，波兰人以及日益波兰化的立陶宛与鲁塞尼亚贵族和城市的语言'))
add(PLC, 'language', 'lang.ruthenian', 'major', src=W, note=lit(
    'Ruthenian (the ancestor of Belarusian and Ukrainian), of the Ruthenian peasantry and Orthodox townspeople', '鲁塞尼亚语（白俄罗斯语与乌克兰语的前身），鲁塞尼亚农民与东正教市民的语言'))
add(PLC, 'language', 'lang.lithuanian', 'small', src=W, note=lit('Lithuanian, of the Lithuanians', '立陶宛语，立陶宛人的语言'))
add(PLC, 'language', 'lang.yiddish', 'small', src=W, note=lit('Yiddish, of the Jews', '意第绪语，犹太人的语言'))

# --- Swiss Confederation (1848-): ethnic bands read from the language census (D6)
CH = 'P01003'
add(CH, 'ethnic_group', 'eth.swiss_german', 'majority', src=S('swiss_fso_census'), note=lit(
    'German-speaking Swiss, read from the census of main language (German 63.7% of the residents in 2000; about seven-tenths in the 19th century)',
    '德语区瑞士人，据人口普查的主要语言推算（2000年德语占居民的63.7%；19世纪约十分之七）'))
add(CH, 'ethnic_group', 'eth.romand', 'major', src=S('swiss_fso_census'), note=lit(
    'French-speaking Swiss (French 20.4% of the residents in 2000)', '法语区瑞士人（2000年法语占居民的20.4%）'))
add(CH, 'language', 'lang.german', 'majority', pct=63.7, year=2000, cert='', src=S('swiss_fso_census'), note=(
    'German (Swiss German dialects), the main language of 63.7% of the residents at the census of 2000', '德语（瑞士德语方言），2000年人口普查占居民主要语言的63.7%'))
add(CH, 'language', 'lang.french', 'major', pct=20.4, year=2000, cert='', src=S('swiss_fso_census'), note=(
    'French, 20.4% in 2000', '法语，2000年为20.4%'))
add(CH, 'language', 'lang.italian', 'small', 1848, 1960, ep=C, src=S('swiss_fso_census'), note=lit(
    'Italian of Ticino and the Italian valleys of the Grisons', '提契诺与格劳宾登意大利语山谷的意大利语'))
add(CH, 'language', 'lang.italian', 'minor', 1960, 1985, sp=C, ep=C, src=S('swiss_fso_census'), note=lit(
    'Italian, with the Italian immigrants of the post-war decades (about an eighth around 1970)', '意大利语，加上战后数十年的意大利移民（约1970年约占八分之一）'))
add(CH, 'language', 'lang.italian', 'small', 1985, None, sp=C, pct=6.5, year=2000, cert='', src=S('swiss_fso_census'), note=(
    'Italian, 6.5% in 2000', '意大利语，2000年为6.5%'))
add(CH, 'religion', 'rel.protestantism', 'majority', 1848, 1965, ep=C, pct=57.8, year=1900, cert='', src=S('swiss_fso_census'), note=(
    'Swiss Protestants (Reformed), 57.8% in 1900 and 52.7% in 1960', '瑞士新教徒（归正宗），1900年为57.8%，1960年为52.7%'))
add(CH, 'religion', 'rel.protestantism', 'major', 1965, 2021, sp=C, ep=C, pct=21.8, year=2020, cert='', src=S('swiss_fso_census'), note=(
    'Swiss Protestants, 48.8% in 1970, 33.9% in 2000, 21.8% in 2020', '瑞士新教徒，1970年为48.8%，2000年为33.9%，2020年为21.8%'))
add(CH, 'religion', 'rel.protestantism', 'minor', 2021, None, sp=C, pct=19.5, year=2023, cert='', src=S('swiss_fso_census'), note=(
    'Swiss Protestants, 19.5% in 2023', '瑞士新教徒，2023年为19.5%'))
add(CH, 'religion', 'rel.catholicism', 'major', pct=30.7, year=2023, cert='', src=S('swiss_fso_census'), note=(
    'Catholics, 41.6% in 1900, 46.7% in 1970 (Italian and Spanish immigrants), 30.7% in 2023', '天主教徒，1900年为41.6%，1970年为46.7%（意大利与西班牙移民），2023年为30.7%'))
add(CH, 'religion', 'rel.unaffiliated', 'small', 1983, 1997, sp=C, ep=C, pct=7.5, year=1990, cert='', src=S('swiss_fso_census'), note=(
    'No religion, 3.9% in 1980 and 7.5% in 1990', '无宗教，1980年为3.9%，1990年为7.5%'))
add(CH, 'religion', 'rel.unaffiliated', 'minor', 1997, 2009, sp=C, ep=C, pct=11.4, year=2000, cert='', src=S('swiss_fso_census'), note=(
    'No religion, 11.4% in 2000', '无宗教，2000年为11.4%'))
add(CH, 'religion', 'rel.unaffiliated', 'major', 2009, None, sp=C, pct=35.6, year=2023, cert='', src=S('swiss_fso_census'), note=(
    'No religion, 20.6% in 2010 and 35.6% in 2023', '无宗教，2010年为20.6%，2023年为35.6%'))

# --- Liechtenstein (1866-)
LI = 'P00869'
add(LI, 'ethnic_group', 'eth.liechtensteiner', 'predominant', 1866, 1960, ep=C, src=S('liechtenstein_statistics'), note=lit(
    'Liechtensteiners, before the post-war industrial boom brought foreign workers', '列支敦士登人，战后工业繁荣引入外籍劳工之前'))
add(LI, 'ethnic_group', 'eth.liechtensteiner', 'majority', 1960, None, sp=C, pct=66.2, year=2017, cert='', src=S('liechtenstein_statistics'), note=(
    'Liechtenstein citizens, 66.2% of the residents in 2017; Swiss, Austrians and Germans the largest foreign groups',
    '列支敦士登公民，2017年占居民的66.2%；瑞士人、奥地利人与德国人为最大的外籍群体'))
add(LI, 'language', 'lang.german', 'predominant', pct=92.4, year=2020, cert='', src=S('liechtenstein_statistics'), note=(
    'German (Alemannic dialects), the main language of 94.5% in 2010 and 92.4% in 2020', '德语（阿勒曼尼方言），2010年为94.5%、2020年为92.4%居民的主要语言'))
add(LI, 'religion', 'rel.catholicism', 'predominant', 1866, 1997, ep=C, pct=84.9, year=1990, cert='', src=S('liechtenstein_statistics'), note=(
    'Catholics, 85.8% in 1980 and 84.9% in 1990', '天主教徒，1980年为85.8%，1990年为84.9%'))
add(LI, 'religion', 'rel.catholicism', 'majority', 1997, None, sp=C, pct=69.6, year=2020, cert='', src=S('liechtenstein_statistics'), note=(
    'Catholics, 78.4% in 2000 and 69.6% in 2020', '天主教徒，2000年为78.4%，2020年为69.6%'))

# --- Austria-Hungary (1867-1918): the 1910 census of language (D6); Bosnia and Herzegovina counted from 1908
AH = 'P01028'
AHN = ('at the censuses of 1910 (language of everyday use in Austria, mother tongue in Hungary)', '1910年人口普查（奥地利为日常用语，匈牙利为母语）')
for v, lv, b, pct, en, zh in [('eth.german', 'lang.german', 'major', 23.36, 'Germans', '德意志人'),
                              ('eth.magyar', 'lang.hungarian', 'minor', 19.57, 'Hungarians', '匈牙利人'),
                              ('eth.czech', 'lang.czech', 'minor', 12.54, 'Czechs', '捷克人'),
                              ('eth.pole', 'lang.polish', 'small', 9.68, 'Poles', '波兰人'),
                              ('eth.ruthenian', 'lang.ukrainian', 'small', 7.78, 'Ruthenians (Ukrainians)', '鲁塞尼亚人（乌克兰人）'),
                              ('eth.romanian', 'lang.romanian', 'small', 6.27, 'Romanians', '罗马尼亚人')]:
    lname = {'eth.german': ('German', '德语'), 'eth.magyar': ('Hungarian', '匈牙利语'), 'eth.czech': ('Czech', '捷克语'),
             'eth.pole': ('Polish', '波兰语'), 'eth.ruthenian': ('Ukrainian ("Ruthenian" in the census)', '乌克兰语（人口普查称“鲁塞尼亚语”）'), 'eth.romanian': ('Romanian', '罗马尼亚语')}[v]
    add(AH, 'ethnic_group', v, b, pct=pct, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
        f'{en}, {pct}% by language {AHN[0]}', f'{zh}，按语言计占{pct}%（{AHN[1]}）'))
    add(AH, 'language', lv, b, pct=pct, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
        f'{lname[0]}, {pct}% {AHN[0]}', f'{lname[1]}，{pct}%（{AHN[1]}）'))
add(AH, 'language', 'lang.serbo_croatian', 'small', 1867, 1908, src=S('census_austria_hungary_1910'), note=lit(
    'Serbo-Croatian of Croatia-Slavonia, Dalmatia and southern Hungary, before Bosnia was counted', '克罗地亚-斯拉沃尼亚、达尔马提亚与匈牙利南部的塞尔维亚-克罗地亚语（尚未计入波斯尼亚）'))
add(AH, 'language', 'lang.serbo_croatian', 'minor', 1908, 1918, pct=10.94, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
    f'Serbo-Croatian, 10.94% {AHN[0]}, Bosnia and Herzegovina included', f'塞尔维亚-克罗地亚语，10.94%（{AHN[1]}），含波斯尼亚和黑塞哥维那'))
add(AH, 'religion', 'rel.catholicism', 'majority', pct=76.6, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
    'Catholics, 76.6% in 1910 (64-66% Latin and 10-12% Eastern rite)', '天主教徒，1910年为76.6%（拉丁礼64%—66%，东方礼10%—12%）'))
add(AH, 'religion', 'rel.protestantism', 'small', pct=8.9, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
    'Protestants (Lutheran, Reformed, Unitarian), 8.9% in 1910', '新教徒（路德宗、归正宗、一位论派），1910年为8.9%'))
add(AH, 'religion', 'rel.eastern_orthodoxy', 'small', pct=8.7, year=1910, cert='', src=S('census_austria_hungary_1910'), note=(
    'Orthodox Serbs and Romanians, 8.7% in 1910', '东正教的塞尔维亚人与罗马尼亚人，1910年为8.7%'))

# --- interwar and post-war states of Central Europe: language axis
add('P01073', 'language', 'lang.german', 'predominant', src=W, note=lit(
    'German, the mother tongue of nearly all (the Polish lands annexed in 1939 are not counted)', '德语，几乎全体居民的母语（1939年吞并的波兰领土不计）'))
CS1 = 'P01074'
add(CS1, 'language', 'lang.czech', 'majority', 1918, 1938, src=W, note=lit(
    'Czech, of the Czechs (51% at the census of 1921, which counted "Czechoslovaks" by mother tongue)', '捷克语，捷克人的语言（1921年人口普查按母语统计“捷克斯洛伐克人”，捷克人占51%）'))
add(CS1, 'language', 'lang.german', 'major', 1918, 1938, src=W, note=lit('German, of the Germans (23%)', '德语，德意志人的语言（23%）'))
add(CS1, 'language', 'lang.slovak', 'minor', 1918, 1939, src=W, note=lit('Slovak, of the Slovaks (15%)', '斯洛伐克语，斯洛伐克人的语言（15%）'))
add(CS1, 'language', 'lang.hungarian', 'small', 1918, 1938, src=W, note=lit('Hungarian of southern Slovakia (about 5.6% in 1921)', '斯洛伐克南部的匈牙利语（1921年约5.6%）'))
PL2 = 'P01075'
add(PL2, 'language', 'lang.polish', 'majority', pct=68.9, year=1931, cert='', src=S('polish_census_1931'), note=(
    'Polish, the first language of 21,993,444 of 31,915,779 (68.9%) at the census of 1931', '波兰语，1931年人口普查3191.58万人中2199.34万人的第一语言（68.9%）'))
add(PL2, 'language', 'lang.ukrainian', 'minor', pct=13.9, year=1931, cert='', src=S('polish_census_1931'), note=(
    'Ukrainian (10.1%) and "Ruthenian" (3.8%) in 1931', '乌克兰语（10.1%）与“鲁塞尼亚语”（3.8%），1931年'))
add(PL2, 'language', 'lang.yiddish', 'small', pct=7.8, year=1931, cert='', src=S('polish_census_1931'), note=(
    'Yiddish, 2,489,034 (7.8%) in 1931, beside 243,539 who gave Hebrew', '意第绪语，1931年248.9万人（7.8%），另有24.4万人报希伯来语'))
HOR = 'P01083'
add(HOR, 'language', 'lang.hungarian', 'predominant', 1920, 1938, src=W, note=lit(
    'Hungarian, in Trianon Hungary (Hungarians about nine-tenths)', '匈牙利语，特里亚农条约后的匈牙利（匈牙利人约占十分之九）'))
add(HOR, 'language', 'lang.hungarian', 'majority', 1938, 1944, src=W, note=lit(
    'Hungarian, with the lands regained in 1938-1941 (Hungarians about 78%)', '匈牙利语，含1938—1941年收复之地（匈牙利人约占78%）'))
for pid, v, en, zh in [('P01125', 'lang.polish', 'Polish, of nearly all after the post-war border changes and expulsions', '波兰语，战后边界变动与驱逐后几乎为全体居民的语言'),
                       ('P01135', 'lang.hungarian', 'Hungarian (the first language of some 98.9% today)', '匈牙利语（今约98.9%居民的第一语言）'),
                       ('P01136', 'lang.german', 'German', '德语'),
                       ('P01113', 'lang.german', 'German (Austro-Bavarian and Alemannic dialects)', '德语（奥地利-巴伐利亚方言与阿勒曼尼方言）'),
                       ('P01137', 'lang.german', 'German; no census asks for language (the microcensus has asked for the language spoken at home since 2017)',
                        '德语；人口普查不调查语言（2017年起微型普查调查家庭用语）'),
                       ('P01294', 'lang.hungarian', 'Hungarian, the first language of some 98.9%', '匈牙利语，约98.9%居民的第一语言'),
                       ('P01295', 'lang.polish', 'Polish, the household language of nearly all (37.9 million at the census of 2021)', '波兰语，几乎全体居民的家庭用语（2021年人口普查3787万人）'),
                       ('P01336', 'lang.czech', 'Czech, the sole mother tongue of 92-98% depending on the survey', '捷克语，依调查不同为92%—98%居民的唯一母语')]:
    add(pid, 'language', v, 'predominant', src=W, note=lit(en, zh))
for pid in ('P01110', 'P01130', 'P01297'):
    add(pid, 'language', 'lang.czech', 'majority', src=W, note=lit('Czech, of the Czechs (about two-thirds)', '捷克语，捷克人的语言（约三分之二）'))
    add(pid, 'language', 'lang.slovak', 'major', src=W, note=lit('Slovak, of the Slovaks (about three-tenths)', '斯洛伐克语，斯洛伐克人的语言（约十分之三）'))
add('P01297', 'religion', 'rel.catholicism', 'major', src=S('czso_census'), note=lit(
    'Catholics: 39.1% in the Czech lands and about three-fifths in Slovakia at the census of 1991', '天主教徒：1991年人口普查捷克诸地为39.1%，斯洛伐克约五分之三'))
add('P01297', 'religion', 'rel.unaffiliated', 'major', src=S('czso_census'), note=lit(
    'No religion, about two-fifths in the Czech lands and a tenth in Slovakia in 1991', '无宗教，1991年捷克诸地约五分之二，斯洛伐克约十分之一'))
CZ = 'P01336'
add(CZ, 'religion', 'rel.unaffiliated', 'majority', 1993, 2006, ep=C, src=S('czso_census'), note=lit(
    'No religion, about three-fifths at the census of 2001', '无宗教，2001年人口普查约五分之三'))
add(CZ, 'religion', 'rel.unaffiliated', 'major', 2006, None, sp=C, pct=47.8, year=2021, cert='', src=S('czso_census'), note=(
    'No religion, 47.8% at the census of 2021 (30.1% did not answer)', '无宗教，2021年人口普查为47.8%（30.1%未作答）'))
add(CZ, 'religion', 'rel.catholicism', 'major', 1993, 2006, ep=C, pct=39.1, year=1991, cert='', src=S('czso_census'), note=(
    'Catholics, 39.1% at the census of 1991', '天主教徒，1991年人口普查为39.1%'))
add(CZ, 'religion', 'rel.catholicism', 'minor', 2006, 2016, sp=C, ep=C, src=S('czso_census'), note=lit(
    'Catholics, about a tenth at the census of 2011', '天主教徒，2011年人口普查约十分之一'))
add(CZ, 'religion', 'rel.catholicism', 'small', 2016, None, sp=C, pct=9.3, year=2021, cert='', src=S('czso_census'), note=(
    'Catholics, 9.3% at the census of 2021', '天主教徒，2021年人口普查为9.3%'))
SK = 'P01338'
add(SK, 'language', 'lang.slovak', 'predominant', src=W, note=lit(
    'Slovak, of the Slovaks (80.7% in 2011, 83.8% in 2021)', '斯洛伐克语，斯洛伐克人的语言（2011年80.7%，2021年83.8%）'))
add(SK, 'language', 'lang.hungarian', 'minor', 1993, 2005, ep=C, src=W, note=lit(
    'Hungarian of southern Slovakia (Hungarians 10.8% in 1991)', '斯洛伐克南部的匈牙利语（1991年匈牙利人占10.8%）'))
add(SK, 'language', 'lang.hungarian', 'small', 2005, None, sp=C, src=W, note=lit(
    'Hungarian (Hungarians 8.5% in 2011 and 7.75% in 2021)', '匈牙利语（匈牙利人2011年8.5%，2021年7.75%）'))

# =============================================================== EAST EUROPE
RU = 'P00600'
add(RU, 'ethnic_group', 'eth.rus', 'predominant', 1263, 1546, src=W, note=lit(
    'Rus\' of Muscovy and the north-eastern principalities, with Finnic peoples of the forest belt', '莫斯科及东北诸公国的罗斯人，林带另有芬兰-乌戈尔诸族'))
add(RU, 'ethnic_group', 'eth.russian', 'predominant', 1547, 1650, ep=C, src=W, note=lit(
    'Russians, after the conquest of Kazan, Astrakhan and Siberia had added Tatars, Chuvash, Mari and Siberian peoples',
    '俄罗斯人；征服喀山、阿斯特拉罕与西伯利亚后增加了鞑靼人、楚瓦什人、马里人与西伯利亚诸族'))
add(RU, 'ethnic_group', 'eth.russian', 'majority', 1650, 1795, sp=C, ep=C, pct=70.7, year=1719, cert='', src=S('kabuzan_1990'), note=(
    'Russians, 70.7% of the empire in 1719 (Kabuzan), after Left-bank Ukraine (1654) and before the partitions of Poland',
    '俄罗斯人，1719年占帝国人口的70.7%（卡布赞），时在左岸乌克兰（1654年）并入之后、瓜分波兰之前'))
add(RU, 'ethnic_group', 'eth.russian', 'major', 1795, 1917, sp=C, pct=44.31, year=1897, cert='', src=S('russian_census_1897', 'kabuzan_1990'), note=(
    'Russians: 20.1 million in 1795 (about half); "Great Russian" the native language of 44.31% at the census of 1897',
    '俄罗斯人：1795年2010万人（约一半）；1897年人口普查“大俄罗斯语”为44.31%居民的母语'))
add(RU, 'ethnic_group', 'eth.ukrainian', 'minor', 1654, 1917, sp=C, pct=17.81, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Ukrainians ("Little Russians"), from the Hetmanate (1654); 17.81% by native language in 1897', '乌克兰人（“小俄罗斯人”），自盖特曼国（1654年）起；1897年按母语计占17.81%'))
add(RU, 'ethnic_group', 'eth.pole', 'small', 1795, 1917, pct=6.31, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Poles, after the partitions and the Kingdom of Poland (1815); 6.31% by native language in 1897', '波兰人，瓜分波兰与波兰王国（1815年）之后；1897年按母语计占6.31%'))
add(RU, 'language', 'lang.old_east_slavic', 'predominant', 1263, 1546, src=W, note=lit(
    'Old East Slavic (Middle Russian) of the Rus\'', '罗斯人的古东斯拉夫语（中古俄语）'))
add(RU, 'language', 'lang.russian', 'predominant', 1547, 1650, ep=C, src=W, note=lit('Russian', '俄语'))
add(RU, 'language', 'lang.russian', 'majority', 1650, 1795, sp=C, ep=C, src=S('kabuzan_1990'), note=lit(
    'Russian, of the Russians (70.7% in 1719)', '俄语，俄罗斯人的语言（1719年占70.7%）'))
add(RU, 'language', 'lang.russian', 'major', 1795, 1917, sp=C, pct=44.31, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Russian ("Great Russian"), the native language of 44.31% in 1897', '俄语（“大俄罗斯语”），1897年为44.31%居民的母语'))
add(RU, 'language', 'lang.ukrainian', 'minor', 1654, 1917, sp=C, pct=17.81, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Ukrainian ("Little Russian"), 17.81% in 1897', '乌克兰语（“小俄罗斯语”），1897年为17.81%'))
add(RU, 'language', 'lang.polish', 'small', 1795, 1917, pct=6.31, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Polish, 6.31% in 1897', '波兰语，1897年为6.31%'))
add(RU, 'religion', 'rel.eastern_orthodoxy', 'predominant', 1263, 1795, ep=C, src=W, note=lit(
    'Orthodox Christians; Muslim Tatars and Bashkirs (from 1552) and Lutherans of the Baltic provinces (from 1721) a small part',
    '东正教徒；穆斯林鞑靼人与巴什基尔人（1552年起）及波罗的海诸省的路德宗（1721年起）为少数'))
add(RU, 'religion', 'rel.eastern_orthodoxy', 'majority', 1795, 1917, sp=C, pct=69.34, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Orthodox, 69.34% at the census of 1897 (Old Believers 1.75% apart)', '东正教徒，1897年人口普查为69.34%（另有旧礼仪派1.75%）'))
add(RU, 'religion', 'rel.islam', 'small', 1783, 1865, ep=C, src=W, note=lit(
    'Muslims of the Volga, the Urals, the Crimea (1783) and the Caucasus', '伏尔加、乌拉尔、克里米亚（1783年）与高加索的穆斯林'))
add(RU, 'religion', 'rel.islam', 'minor', 1865, 1917, sp=C, pct=11.07, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Muslims, with Kazakhstan and Turkestan; 11.07% in 1897', '穆斯林，含哈萨克草原与突厥斯坦；1897年为11.07%'))
add(RU, 'religion', 'rel.catholicism', 'small', 1795, 1917, pct=9.13, year=1897, cert='', src=S('russian_census_1897'), note=(
    'Roman Catholics of the Polish and Lithuanian lands, 9.13% in 1897', '波兰与立陶宛诸地的罗马天主教徒，1897年为9.13%'))
add('P01068', 'language', 'lang.russian', 'majority', src=W, note=lit('Russian, of the Russians', '俄语，俄罗斯人的语言'))
add('P01068', 'religion', 'rel.eastern_orthodoxy', 'majority', src=W, note=lit(
    'Orthodox Christians; Muslims of the Volga, the Urals and Turkestan the largest other group', '东正教徒；伏尔加、乌拉尔与突厥斯坦的穆斯林为其次'))
add('P02015', 'language', 'lang.ukrainian', 'majority', src=W, note=lit('Ukrainian, of the Ukrainians', '乌克兰语，乌克兰人的语言'))
add('P02014', 'language', 'lang.russian', 'predominant', src=W, note=lit('Russian, of the Russians', '俄语，俄罗斯人的语言'))
add('P02014', 'religion', 'rel.eastern_orthodoxy', 'predominant', src=W, note=lit('Orthodox Christians', '东正教徒'))
SU = 'P01087'
add(SU, 'language', 'lang.russian', 'majority', src=W, note=lit(
    'Russian, the native language of about half of the Soviet people and more by 1989 (Comrie)', '俄语，约半数苏联居民的母语，1989年时更多（科姆里）'))
add(SU, 'language', 'lang.ukrainian', 'minor', src=W, note=lit('Ukrainian, of most Ukrainians', '乌克兰语，多数乌克兰人的语言'))
if D5_USSR_RELIGION_1937:
    add(SU, 'religion', 'rel.unaffiliated', 'major', 1937, 1937, pct=43.3, year=1937, cert='', src=W, note=(
        'Atheists, 42.2 million (43.3%) of the persons over 16 who answered the suppressed census of 1937',
        '无神论者，1937年被封存的人口普查中16岁以上作答者的4220万人（43.3%）'))
add('P01300', 'language', 'lang.lithuanian', 'predominant', src=W, note=lit(
    'Lithuanian, the first language of over 85%', '立陶宛语，85%以上居民的第一语言'))
add('P01300', 'language', 'lang.russian', 'small', src=W, note=lit('Russian, of the Russians and part of the other minorities', '俄语，俄罗斯人与部分其他少数民族的语言'))
add('P01300', 'language', 'lang.polish', 'small', src=W, note=lit('Polish, of the Poles of the Vilnius region (6.5% Poles in 2021)', '波兰语，维尔纽斯地区波兰人的语言（2021年波兰人占6.5%）'))
add('P01308', 'language', 'lang.russian', 'majority', src=W, note=lit(
    'Russian, the mother tongue of an overall majority, some Moldovans and Ukrainians included', '俄语，总体多数居民的母语，含部分摩尔多瓦人与乌克兰人'))
add('P01312', 'language', 'lang.russian', 'majority', src=W, note=lit(
    'Russian, the language usually spoken at home by 58.6% of Belarusians in 1999 and about seven-tenths in 2009 (the census answers on "native language" favour Belarusian)',
    '俄语，1999年58.6%的白俄罗斯人、2009年约十分之七的白俄罗斯人在家中通常使用（人口普查“母语”一项多答白俄罗斯语）'))
add('P01312', 'language', 'lang.belarusian', 'major', src=W, note=lit(
    'Belarusian, spoken at home by 41.3% of Belarusians in 1999 and 26.1% in 2009', '白俄罗斯语，1999年41.3%、2009年26.1%的白俄罗斯人在家中使用'))
add('P01317', 'language', 'lang.romanian', 'majority', src=W, note=lit(
    'Romanian ("Moldovan" in the census answers), the native language of about three-quarters (2004)', '罗马尼亚语（人口普查中多答“摩尔多瓦语”），约四分之三居民的母语（2004年）'))
add('P01317', 'language', 'lang.russian', 'minor', src=W, note=lit(
    'Russian, the native language of the Russians and many Ukrainians and Gagauz', '俄语，俄罗斯人及许多乌克兰人与加告兹人的母语'))
RF = 'P01335'
add(RF, 'ethnic_group', 'eth.russian', 'predominant', pct=80.85, year=2021, cert='', src=S('rosstat_census_2021'), note=(
    'Russians, 80.85% of those who stated an ethnicity at the census of 2021 (71.76% of all residents); 79.8% in 2002',
    '俄罗斯人，2021年人口普查申报民族者的80.85%（全体居民的71.76%）；2002年为79.8%'))
add(RF, 'language', 'lang.russian', 'predominant', src=S('rosstat_census_2021'), note=lit(
    'Russian, the native language of the Russians and of many members of the other peoples', '俄语，俄罗斯人及其他民族许多成员的母语'))

# =============================================================== NORTH EUROPE (D3: Denmark and Sweden)
DK = 'P00409'
NC = S('nordic_church_statistics')
if D3_NORDIC_FIX:
    r = row(DK, 'ethnic_group', 'eth.dane', 'predominant', 1340)
    setrow(r, end='1537', note_en='Danes of Denmark with Scania, before Norway was counted (1537)',
           note_zh='丹麦本土（含斯堪尼亚）的丹麦人，挪威计入（1537年）之前', reason='split where Norway is counted (S544 D3)')
    for (rr, s) in [(row(DK, 'ethnic_group', 'eth.dane', 'predominant', 936), None), (row(DK, 'ethnic_group', 'eth.dane', 'predominant', 1945), None)]:
        setrow(rr, note_en='Danes', note_zh='丹麦人', reason='note no longer about Denmark-Norway (S544 D3)')
    add(DK, 'ethnic_group', 'eth.dane', 'majority', 1537, 1658, src=W, note=lit(
        'Danes, about three-fifths in 1645 (Denmark with Scania 0.8 of 1.3 million)', '丹麦人，1645年约五分之三（含斯堪尼亚的丹麦130万人中的80万）'))
    add(DK, 'ethnic_group', 'eth.dane', 'major', 1658, 1814, src=W, note=lit(
        'Danes, about half after the loss of Scania (0.7 of 1.5 million in 1720; 0.93 of 1.86 million at the censuses of 1801)',
        '丹麦人，失去斯堪尼亚后约一半（1720年150万中的70万；1801年人口普查186万中的93万）'))
    add(DK, 'ethnic_group', 'eth.norwegian', 'major', 1537, 1814, src=W, note=lit(
        'Norwegians of Denmark-Norway, 0.45 of 1.3 million in 1645 and 0.88 of 1.86 million in 1801', '丹麦-挪威的挪威人，1645年130万中的45万，1801年186万中的88万'))
    add(DK, 'ethnic_group', 'eth.dane', 'predominant', 1814, 1943, src=W, note=lit(
        'Danes, after Norway passed to Sweden (the duchies of Schleswig and Holstein not counted)', '丹麦人，挪威归瑞典之后（石勒苏益格与荷尔斯泰因公国不计）'))
add(DK, 'language', 'lang.old_norse', 'predominant', 936, 1099, ep=C, src=W, note=lit('Old Norse (Old East Norse)', '古诺斯语（古东诺斯语）'))
for (s, e, b, en, zh) in [(1100, 1332, 'predominant', 'Danish', '丹麦语'), (1340, 1537, 'predominant', 'Danish', '丹麦语'),
                          (1537, 1658, 'majority', 'Danish, of the Danes', '丹麦语，丹麦人的语言'), (1658, 1814, 'major', 'Danish, of the Danes', '丹麦语，丹麦人的语言'),
                          (1814, None, 'predominant', 'Danish', '丹麦语')]:
    add(DK, 'language', 'lang.danish', b, s, e, sp=(C if s == 1100 else ''), src=W, note=lit(en, zh))
add(DK, 'language', 'lang.norwegian', 'major', 1537, 1814, src=W, note=lit(
    'Norwegian dialects of the Norwegians (Danish was the written language)', '挪威人的挪威语方言（书面语为丹麦语）'))
add(DK, 'religion', 'rel.norse_paganism', 'predominant', 936, 1000, ep=C, src=W, note=lit(
    'Norse religion, before the conversion begun by Harald Bluetooth (c. 965)', '蓝牙哈拉尔（约965年）开始改宗之前的诺斯宗教'))
add(DK, 'religion', 'rel.catholicism', 'predominant', 1050, 1535, sp=C, src=W, note=lit('Catholic Christianity', '天主教'))
add(DK, 'religion', 'rel.protestantism', 'predominant', 1536, 2012, ep=C, pct=80.9, year=2010, cert='', src=NC, note=(
    'Lutherans of the Church of Denmark: 89.3% in 1990, 80.9% in 2010', '丹麦国教会的路德宗信徒：1990年为89.3%，2010年为80.9%'))
add(DK, 'religion', 'rel.protestantism', 'majority', 2012, None, sp=C, pct=70.7, year=2025, cert='', src=NC, note=(
    'Members of the Church of Denmark, 77.8% in 2015 and 70.7% in 2025', '丹麦国教会成员，2015年为77.8%，2025年为70.7%'))
SE = 'P00432'
if D3_NORDIC_FIX:
    r = row(SE, 'ethnic_group', 'eth.swede', 'predominant', 970)
    setrow(r, end='1250', note_en='Swedes, before Finland was counted', note_zh='瑞典人，芬兰计入之前',
           reason='split where Finland is counted (S544 D3)')
    add(SE, 'ethnic_group', 'eth.swede', 'majority', 1250, 1809, src=W, note=lit(
        'Swedes, while Finland (Finns about a quarter) and, 1561-1721, the Baltic provinces were part of the realm',
        '瑞典人，时芬兰（芬兰人约四分之一）及1561—1721年的波罗的海诸省属于王国'))
    add(SE, 'ethnic_group', 'eth.swede', 'predominant', 1809, None, src=W, note=lit(
        'Swedes; Sámi, Finns of the Torne valley and, recently, immigrants', '瑞典人；另有萨米人、托尔讷河谷的芬兰人以及近年的移民'))
add(SE, 'language', 'lang.old_norse', 'predominant', 970, 1224, src=W, note=lit('Old Norse (Old East Norse)', '古诺斯语（古东诺斯语）'))
add(SE, 'language', 'lang.swedish', 'predominant', 1225, 1250, src=W, note=lit('Swedish (Old Swedish)', '瑞典语（古瑞典语）'))
add(SE, 'language', 'lang.swedish', 'majority', 1250, 1809, src=W, note=lit('Swedish, of the Swedes and the Swedish-speaking Finns', '瑞典语，瑞典人与讲瑞典语芬兰人的语言'))
add(SE, 'language', 'lang.finnish', 'major', 1250, 1809, src=W, note=lit('Finnish, of the Finns', '芬兰语，芬兰人的语言'))
add(SE, 'language', 'lang.swedish', 'predominant', 1809, None, src=W, note=lit('Swedish', '瑞典语'))
add(SE, 'religion', 'rel.norse_paganism', 'predominant', 970, 1099, ep=C, src=W, note=lit(
    'Norse religion (the temple at Uppsala until the late 11th century)', '诺斯宗教（乌普萨拉神庙存续至11世纪末）'))
add(SE, 'religion', 'rel.catholicism', 'predominant', 1100, 1526, sp=C, src=W, note=lit('Catholic Christianity', '天主教'))
add(SE, 'religion', 'rel.protestantism', 'predominant', 1527, 2003, ep=C, pct=82.9, year=2000, cert='', src=NC, note=(
    'Lutherans of the Church of Sweden: 92.9% in 1980, 82.9% in 2000', '瑞典教会的路德宗信徒：1980年为92.9%，2000年为82.9%'))
add(SE, 'religion', 'rel.protestantism', 'majority', 2003, None, sp=C, pct=51.4, year=2024, cert='', src=NC, note=(
    'Members of the Church of Sweden, 77.0% in 2005 and 51.4% in 2024', '瑞典教会成员，2005年为77.0%，2024年为51.4%'))
NO = 'P00947'
add(NO, 'language', 'lang.norwegian', 'predominant', src=W, note=lit('Norwegian (Bokmål and Nynorsk written forms of the dialects)', '挪威语（各方言以书面挪威语与新挪威语书写）'))
add(NO, 'religion', 'rel.protestantism', 'predominant', 1814, 2008, ep=C, pct=85.9, year=2000, cert='', src=NC, note=(
    'Lutherans of the Church of Norway, 85.9% in 2000', '挪威教会的路德宗信徒，2000年为85.9%'))
add(NO, 'religion', 'rel.protestantism', 'majority', 2008, None, sp=C, pct=60.9, year=2025, cert='', src=NC, note=(
    'Members of the Church of Norway, 78.0% in 2010 and 60.9% in 2025', '挪威教会成员，2010年为78.0%，2025年为60.9%'))
FI = 'P01069'
add(FI, 'language', 'lang.finnish', 'predominant', src=W, note=lit('Finnish', '芬兰语'))
add(FI, 'language', 'lang.swedish', 'minor', 1917, 1940, ep=C, src=W, note=lit('Swedish, about 11% in 1920', '瑞典语，1920年约11%'))
add(FI, 'language', 'lang.swedish', 'small', 1940, None, sp=C, src=W, note=lit('Swedish, about 5% today', '瑞典语，今约5%'))
add(FI, 'religion', 'rel.protestantism', 'predominant', 1917, 2007, ep=C, pct=85.1, year=2000, cert='', src=NC, note=(
    'Lutherans of the Evangelical Lutheran Church, 98.1% in 1900, 95.0% in 1950, 85.1% in 2000', '福音路德会信徒，1900年为98.1%，1950年为95.0%，2000年为85.1%'))
add(FI, 'religion', 'rel.protestantism', 'majority', 2007, None, sp=C, pct=62.2, year=2024, cert='', src=NC, note=(
    'Members of the Evangelical Lutheran Church, 78.3% in 2010 and 62.2% in 2024', '福音路德会成员，2010年为78.3%，2024年为62.2%'))
add(FI, 'religion', 'rel.unaffiliated', 'small', 1965, 1989, sp=C, ep=C, pct=7.8, year=1980, cert='', src=NC, note=(
    'No religious affiliation, 2.8% in 1950 and 7.8% in 1980', '无宗教归属，1950年为2.8%，1980年为7.8%'))
add(FI, 'religion', 'rel.unaffiliated', 'minor', 1989, 2011, sp=C, ep=C, pct=12.7, year=2000, cert='', src=NC, note=(
    'No religious affiliation, 10.2% in 1990 and 12.7% in 2000', '无宗教归属，1990年为10.2%，2000年为12.7%'))
add(FI, 'religion', 'rel.unaffiliated', 'major', 2011, None, sp=C, pct=34.9, year=2024, cert='', src=NC, note=(
    'No religious affiliation, 19.2% in 2010 and 34.9% in 2024', '无宗教归属，2010年为19.2%，2024年为34.9%'))
IS = 'P01109'
add(IS, 'language', 'lang.icelandic', 'predominant', src=W, note=lit('Icelandic', '冰岛语'))
add(IS, 'religion', 'rel.protestantism', 'predominant', 1944, 2011, ep=C, src=NC, note=lit(
    'Lutherans of the Church of Iceland (92.6% in 1990) and the Lutheran free churches', '冰岛国教会（1990年为92.6%）与路德宗自由教会的信徒'))
add(IS, 'religion', 'rel.protestantism', 'majority', 2011, None, sp=C, pct=61.6, year=2026, cert='', src=NC, note=(
    'Lutherans: the Church of Iceland 56.3% and the Lutheran free churches 5.3% in 2026', '路德宗信徒：2026年冰岛国教会占56.3%，路德宗自由教会占5.3%'))

# =============================================================== SOUTH EUROPE: the ancient and Byzantine empires (D4)
add('P00078', 'religion', 'rel.ancient_greek_polytheism', 'predominant', -653, -334, src=W, note=lit(
    'Greek religion of the Macedonians (the cults of Zeus at Dion and of the Argead ancestors); the empire after 334 BCE not assessed',
    '马其顿人的希腊宗教（迪翁的宙斯崇拜与阿吉德王朝的祖先崇拜）；公元前334年后的帝国未作评估'))
ROM_PAG = ('the Greek, Roman and Italic cults (a grouping value)', '希腊、罗马与意大利诸崇拜（分组值）')
add('P00089', 'language', 'lang.latin', 'predominant', -509, -338, src=W, note=lit(
    'Latin of Rome and Latium (the language axis after the Latin War, with Oscan, Etruscan, Greek, Celtic and Punic speakers, is not assessed)',
    '罗马与拉丁姆的拉丁语（拉丁战争后奥斯坎语、伊特鲁里亚语、希腊语、凯尔特语与布匿语人群并存，语言一项未作评估）'))
add('P00089', 'religion', 'rel.ancient_mediterranean', 'predominant', -509, -120, ep=C, src=W, note=lit(
    'Polytheism of ' + ROM_PAG[0], ROM_PAG[1] + '的多神信仰'))
add('P00089', 'religion', 'rel.ancient_mediterranean', 'majority', -120, -27, sp=C, src=W, note=lit(
    'Polytheism of ' + ROM_PAG[0] + ', with the Celtic, Iberian, Punic and Syrian cults of the provinces the rest',
    ROM_PAG[1] + '的多神信仰，其余为各行省的凯尔特、伊比利亚、布匿与叙利亚诸崇拜'))
RE = 'P00142'
add(RE, 'language', 'lang.latin', 'major', src=S('scheidel_roman_population'), note=lit(
    'Latin, the spoken language of Italy and the western provinces', '拉丁语，意大利与西部诸行省的口语'))
add(RE, 'language', 'lang.ancient_greek', 'major', src=S('scheidel_roman_population'), note=lit(
    'Greek (Koine), of Greece, Asia Minor and the cities of the East; Aramaic, Coptic, Punic, Celtic and others the rest',
    '希腊语（通用希腊语），希腊、小亚细亚与东方诸城的语言；其余为阿拉姆语、科普特语、布匿语、凯尔特语等'))
add(RE, 'religion', 'rel.ancient_mediterranean', 'majority', -27, 330, ep=C, src=S('stark_1996'), note=lit(
    'Polytheism of ' + ROM_PAG[0] + '; Egyptian, Celtic and Semitic cults and Judaism the rest', ROM_PAG[1] + '的多神信仰；其余为埃及、凯尔特与闪族诸崇拜及犹太教'))
add(RE, 'religion', 'rel.ancient_mediterranean', 'major', 330, 395, sp=C, src=S('stark_1996'), note=lit(
    'Pagans, still a large part of the people under Constantine\'s successors', '多神信仰者，君士坦丁诸继承者时仍占人口很大部分'))
for (b, s, e, en, zh) in [('small', 260, 300, 'Christians, about 2% in 250 and a tenth by 300 (Stark\'s curve)', '基督徒，250年约2%，300年约十分之一（斯塔克曲线）'),
                          ('minor', 300, 315, 'Christians, about a tenth at the Great Persecution', '基督徒，大迫害时约十分之一'),
                          ('major', 315, 345, 'Christians, growing fast under Constantine', '基督徒，君士坦丁时迅速增长'),
                          ('majority', 345, 395, 'Christians, over half by about 350', '基督徒，约350年过半')]:
    add(RE, 'religion', 'rel.christianity', b, s, e, sp=C, ep=(C if e != 395 else ''), src=S('stark_1996'), note=lit(en, zh))
add('P00191', 'language', 'lang.latin', 'majority', src=W, note=lit(
    'Latin, the spoken language of Italy, Gaul, Spain and Africa; Gothic and other Germanic of the federates, Punic and Berber in Africa',
    '拉丁语，意大利、高卢、西班牙与阿非利加的口语；同盟者讲哥特语等日耳曼语，阿非利加另有布匿语与柏柏尔语'))
add('P00191', 'religion', 'rel.catholicism', 'majority', src=W, note=lit(
    'Nicene (Catholic) Christians; Arian federates and rural pagans the rest', '尼西亚派（大公）基督徒；其余为阿里乌派同盟者与乡间多神信仰者'))
BY = 'P00176'
add(BY, 'ethnic_group', 'eth.romaioi', 'majority', 641, 1453, src=S('treadgold_byzantine_population'), note=lit(
    'Greek-speaking Romans (Romaioi), with Armenians, Slavs and, 1018-1185, Bulgarians; the empire before 641 is not assessed',
    '讲希腊语的罗马人（罗梅伊人），另有亚美尼亚人、斯拉夫人与1018—1185年的保加利亚人；641年前的帝国未作评估'))
add(BY, 'language', 'lang.ancient_greek', 'major', 395, 641, src=S('treadgold_byzantine_population'), note=lit(
    'Greek, of Greece, Asia Minor and the eastern cities; Coptic, Syriac (Aramaic), Armenian and Latin the rest', '希腊语，希腊、小亚细亚与东方诸城的语言；其余为科普特语、叙利亚语（阿拉姆语）、亚美尼亚语与拉丁语'))
add(BY, 'language', 'lang.ancient_greek', 'majority', 641, 1453, src=S('treadgold_byzantine_population'), note=lit(
    'Medieval Greek, after the loss of Egypt and Syria', '失去埃及与叙利亚后的中古希腊语'))
add(BY, 'religion', 'rel.christianity', 'majority', 395, 450, src=W, note=lit(
    'Christians, before the schism of Chalcedon; pagans and Jews the rest', '迦克墩分裂前的基督徒；其余为多神信仰者与犹太人'))
add(BY, 'religion', 'rel.eastern_orthodoxy', 'majority', 451, 641, src=W, note=lit(
    'Chalcedonian Christians, the imperial church', '迦克墩派基督徒，帝国教会'))
add(BY, 'religion', 'rel.oriental_orthodoxy', 'major', 451, 641, src=W, note=lit(
    'Miaphysites of Egypt and Syria', '埃及与叙利亚的合性论派'))
add(BY, 'religion', 'rel.eastern_orthodoxy', 'predominant', 641, 1453, src=W, note=lit(
    'Orthodox Christians; Armenians, Paulicians and Muslims a small part', '东正教徒；亚美尼亚人、保罗派与穆斯林为少数'))

# =============================================================== SOUTH EUROPE: microstates, Italy, Spain
AD = 'P00606'
for (s, e) in [(1278, 1812), (1814, 1950)]:
    add(AD, 'language', 'lang.catalan', 'predominant', s, e, src=W, note=lit('Catalan, of the Andorrans', '加泰罗尼亚语，安道尔人的语言'))
add(AD, 'language', 'lang.catalan', 'major', 1950, None, src=W, note=lit(
    'Catalan, of the Andorrans and the Catalan immigrants', '加泰罗尼亚语，安道尔人与加泰罗尼亚移民的语言'))
add(AD, 'language', 'lang.spanish', 'major', 1950, None, src=W, note=lit(
    'Spanish, of the immigrants from Spain, widely spoken', '西班牙语，西班牙移民的语言，使用广泛'))
add(AD, 'religion', 'rel.catholicism', 'predominant', src=W, note=lit('Catholics', '天主教徒'))
SM = 'P00615'
add(SM, 'ethnic_group', 'eth.sammarinese', 'predominant', pct=84.95, year=2009, cert='', src=W, note=(
    'Sammarinese, 84.95% in 2009', '圣马力诺人，2009年为84.95%'))
add(SM, 'ethnic_group', 'eth.italian', 'minor', 2009, None, pct=14.6, year=2009, cert='', src=W, note=(
    'Italians and others, 14.6% in 2009', '意大利人及其他，2009年为14.6%'))
add(SM, 'religion', 'rel.catholicism', 'predominant', src=W, note=lit(
    'Catholics (91.5% Christian in a 2021 report)', '天主教徒（2021年报告基督徒占91.5%）'))
add('P00870', 'religion', 'rel.catholicism', 'predominant', src=W, note=lit(
    'Catholics; Waldensians, Jews and, from 1890, the Muslims of the African colonies (a few per cent) the rest', '天主教徒；其余为韦尔多派、犹太人及1890年起非洲殖民地的穆斯林（百分之几）'))
add('P01098', 'language', 'lang.italian', 'major', src=W, note=lit(
    'Italian, among the clergy, the Swiss Guard and the lay residents of many nations', '意大利语，于来自多国的神职人员、瑞士近卫队与世俗居民之间'))
add('P01098', 'religion', 'rel.catholicism', 'predominant', src=W, note=lit('Catholics (clergy, religious and the Swiss Guard)', '天主教徒（神职人员、修会人士与瑞士近卫队）'))
for pid in ('P01099', 'P01106'):
    add(pid, 'language', 'lang.spanish', 'majority', src=W, note=lit(
        'Spanish (Castilian), the first language of about three-quarters', '西班牙语（卡斯蒂利亚语），约四分之三居民的第一语言'))
    add(pid, 'language', 'lang.catalan', 'minor', src=W, note=lit('Catalan of Catalonia, Valencia and the Balearics', '加泰罗尼亚、巴伦西亚与巴利阿里的加泰罗尼亚语'))
    add(pid, 'language', 'lang.galician', 'small', src=W, note=lit('Galician', '加利西亚语'))
add('P01106', 'religion', 'rel.catholicism', 'predominant', src=W, note=lit('Catholics', '天主教徒'))
ES = 'P01257'
add(ES, 'language', 'lang.spanish', 'majority', src=W, note=lit(
    'Spanish, the first language of most; Catalan 10.5%, Galician 3.8%, Basque 1.4% as first languages, and immigrants\' languages',
    '西班牙语，多数居民的第一语言；以加泰罗尼亚语为第一语言者10.5%、加利西亚语3.8%、巴斯克语1.4%，另有移民的语言'))
add(ES, 'language', 'lang.catalan', 'minor', src=W, note=lit('Catalan, the first language of 10.5%', '加泰罗尼亚语，10.5%居民的第一语言'))
add('P01120', 'language', 'lang.italian', 'predominant', src=W, note=lit(
    'Italian, with the regional Italo-Romance languages counted with it as in the Kingdom\'s rows', '意大利语，与王国时期相同，各地区意大利-罗曼语计入其中'))

# =============================================================== SOUTH EUROPE: Balkans, Greece, Malta
KY = 'P01079'
add(KY, 'language', 'lang.serbo_croatian', 'majority', src=W, note=lit(
    'Serbo-Croatian ("Serbo-Croato-Slovene" of the censuses, Macedonian dialects included)', '塞尔维亚-克罗地亚语（人口普查的“塞尔维亚-克罗地亚-斯洛文尼亚语”，含马其顿方言）'))
add(KY, 'language', 'lang.slovene', 'small', src=W, note=lit('Slovene', '斯洛文尼亚语'))
add(KY, 'religion', 'rel.eastern_orthodoxy', 'major', src=W, note=lit('Orthodox, about half', '东正教徒，约一半'))
add(KY, 'religion', 'rel.catholicism', 'major', src=W, note=lit('Catholics, around 40%', '天主教徒，约40%'))
add(KY, 'religion', 'rel.islam', 'minor', src=W, note=lit('Muslims, most of the rest', '穆斯林，其余多数'))
YU = 'P01112'
for v, b, en, zh in [('lang.serbo_croatian', 'majority', 'Serbo-Croatian, of the Serbs, Croats, Muslims and Montenegrins', '塞尔维亚-克罗地亚语，塞尔维亚人、克罗地亚人、穆斯林与黑山人的语言'),
                     ('lang.slovene', 'small', 'Slovene', '斯洛文尼亚语'), ('lang.macedonian', 'small', 'Macedonian', '马其顿语'),
                     ('lang.albanian', 'small', 'Albanian', '阿尔巴尼亚语')]:
    add(YU, 'language', v, b, src=W, note=lit(en + ', following the ethnic bands', zh + '，与民族比例相应'))
add('P01126', 'language', 'lang.romanian', 'predominant', src=W, note=lit('Romanian', '罗马尼亚语'))
add('P01126', 'language', 'lang.hungarian', 'small', src=W, note=lit('Hungarian, of the Hungarians of Transylvania', '匈牙利语，特兰西瓦尼亚匈牙利人的语言'))
add('P01296', 'language', 'lang.romanian', 'predominant', pct=91, year=2002, cert='', src=W, note=(
    'Romanian, the primary language of 91% at the census of 2002', '罗马尼亚语，2002年人口普查91%居民的主要语言'))
add('P01296', 'language', 'lang.hungarian', 'small', pct=6.1, year=2011, cert='', src=W, note=(
    'Hungarian, the native language of 6.1% in 2011', '匈牙利语，2011年为6.1%居民的母语'))
add('P01246', 'language', 'lang.greek', 'predominant', src=W, note=lit('Greek', '希腊语'))
add('P01246', 'religion', 'rel.eastern_orthodoxy', 'predominant', src=W, note=lit(
    'Orthodox Christians, 81-90% in 2022 (no census has asked since 1951)', '东正教徒，2022年为81%—90%（1951年后的人口普查未调查宗教）'))
add('P01248', 'language', 'lang.maltese', 'predominant', src=W, note=lit(
    'Maltese; English is the first language of about a tenth', '马耳他语；约十分之一居民以英语为第一语言'))
add('P01248', 'religion', 'rel.catholicism', 'predominant', pct=82.6, year=2021, cert='', src=W, note=(
    'Catholics, 82.6% at the census of 2021', '天主教徒，2021年人口普查为82.6%'))
add('P01299', 'language', 'lang.bulgarian', 'predominant', src=W, note=lit('Bulgarian, spoken natively by 86.2%', '保加利亚语，86.2%居民的母语'))
add('P01299', 'language', 'lang.turkish', 'small', src=W, note=lit('Turkish, 8.8%', '土耳其语，8.8%'))
add('P01309', 'language', 'lang.albanian', 'predominant', pct=91.07, year=2023, cert='', src=W, note=(
    'Albanian, the language spoken at home by 91.07% at the census of 2023', '阿尔巴尼亚语，2023年人口普查91.07%居民的家庭用语'))
add('P01313', 'language', 'lang.serbo_croatian', 'predominant', pct=96.41, year=2021, cert='', src=W, note=(
    'Serbo-Croatian: Croatian the native language of 95.25% and Serbian of 1.16% at the census of 2021', '塞尔维亚-克罗地亚语：2021年人口普查95.25%居民的母语为克罗地亚语，1.16%为塞尔维亚语'))
add('P01318', 'language', 'lang.macedonian', 'majority', pct=66.49, year=2002, cert='', src=W, note=(
    'Macedonian, 1,344,815 of 2,022,547 (66.49%) at the census of 2002', '马其顿语，2002年人口普查202.25万人中的134.48万人（66.49%）'))
add('P01318', 'language', 'lang.albanian', 'major', pct=25.12, year=2002, cert='', src=W, note=(
    'Albanian, 507,989 (25.12%) in 2002', '阿尔巴尼亚语，2002年50.80万人（25.12%）'))
add('P01319', 'language', 'lang.slovene', 'predominant', pct=87.8, year=2002, cert='', src=W, note=(
    'Slovene, the first language of 87.8% in 2002', '斯洛文尼亚语，2002年87.8%居民的第一语言'))
add('P01326', 'language', 'lang.serbo_croatian', 'predominant', pct=98.22, year=2013, cert='', src=W, note=(
    'Serbo-Croatian: Bosnian 52.86%, Serbian 30.76%, Croatian 14.6% as mother tongues at the census of 2013', '塞尔维亚-克罗地亚语：2013年人口普查母语为波斯尼亚语52.86%、塞尔维亚语30.76%、克罗地亚语14.6%'))
add('P01328', 'language', 'lang.serbo_croatian', 'majority', src=W, note=lit(
    'Serbo-Croatian, of the Serbs, Montenegrins and Muslims', '塞尔维亚-克罗地亚语，塞尔维亚人、黑山人与穆斯林的语言'))
add('P01328', 'language', 'lang.albanian', 'minor', src=W, note=lit('Albanian, of the Albanians of Kosovo', '阿尔巴尼亚语，科索沃阿尔巴尼亚人的语言'))
add('P01350', 'language', 'lang.serbo_croatian', 'predominant', src=W, note=lit(
    'Serbo-Croatian: Serbian 43% and Montenegrin 35%, with Bosnian and Croatian', '塞尔维亚-克罗地亚语：塞尔维亚语43%、黑山语35%，另有波斯尼亚语与克罗地亚语'))
add('P01350', 'language', 'lang.albanian', 'small', src=W, note=lit('Albanian, of the Albanians', '阿尔巴尼亚语，阿尔巴尼亚人的语言'))
add('P01351', 'language', 'lang.serbo_croatian', 'predominant', src=W, note=lit(
    'Serbo-Croatian: Serbian the mother tongue of 84.4%, with Bosnian (2.2%) and Croatian', '塞尔维亚-克罗地亚语：塞尔维亚语为84.4%居民的母语，另有波斯尼亚语（2.2%）与克罗地亚语'))
add('P01353', 'language', 'lang.albanian', 'predominant', pct=93.67, year=2024, cert='', src=S('kosovo_census_2024'), note=(
    'Albanian, the native language of 93.67% at the census of 2024', '阿尔巴尼亚语，2024年人口普查93.67%居民的母语'))

# =============================================================== primary rows (standards §7.5), as S541-S543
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
    prevs = [r for r in rs if r['role'] in BANDS]
    top = min(BANDS.index(r['role']) for r in prevs)
    tops = [r for r in prevs if BANDS.index(r['role']) == top]
    tot = collections.Counter()
    for r in tops:
        tot[r['value_id']] += years(r, pid)
    pct = collections.defaultdict(float)
    for r in tops:
        pct[r['value_id']] = max(pct[r['value_id']], float(r['share_pct'] or 0))
    keep = cur[0]['value_id'] if len(cur) == 1 and cur[0]['role'] == BANDS[top] else ''
    best_val = max(sorted(tot), key=lambda v: (tot[v], v == keep, pct[v]))
    if keep == best_val:
        continue
    new = sorted([r for r in tops if r['value_id'] == best_val], key=lambda r: -years(r, pid))[0]
    for r in rs:
        want = 'true' if r is new else 'false'
        if r['is_primary'] != want:
            d.set_attribute(pid, att, r['value_id'], r['role'], r['start'], source=r['source'] or 'enwiki', is_primary=want,
                            reason='primary row by standards §7.5 after the Tier A fill')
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
    keep = [l for l in lines if not l.startswith('V12,eth.sammarinese,')]
    with open(ap, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(keep))
    print(f'  {ap}: {len(lines) - len(keep)} V12 row removed (Sammarinese now used by a prevalence row)')
