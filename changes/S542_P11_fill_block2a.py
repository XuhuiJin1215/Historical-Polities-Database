"""S542 - P11-4: Tier A prevalence fill, block 2 part 1 (South Asia, Southeast Asia, North Africa; S538 D4 a, D7 a; S541 D7 a).

Block 2 (100 polities, 231 axis gaps) is split as S541 D7 allowed: this session fills the 61 Tier A polities of reg.south_asia,
reg.southeast_asia and reg.north_africa (141 gaps); West Asia (39 polities, 90 gaps) and the spoken-Arabic rows of S539's
fill worklist follow in S543. Rules as S541 (standards §7.1): one row per band, a new row only where a value crosses a band,
the crossing dated `circa` between censuses; census and survey figures in share_pct/share_year; bands from narrative
literature `probable`; rows cut to the polity's spans.

Choices (the D numbers of the report; switches below):
  D1  Pre-modern South Asia: the Indo-Aryan and Dravidian branch/grouping terms as values where no single language or people
      reaches a band (standards §7a: a parent-level value with a note saying why); Hinduism *majority* in the Hindu kingdoms
      before c. 1000 (Buddhists and Jains beside it, their size unknown) and *predominant* after; the Maurya and Kushan
      religion axes left unassessed.
  D2  Consistency rows on axes already filled where a census measures a second group (Hindus of Ceylon, Pakistan and
      Bangladesh; Muslims of India and Nepal; Christians and Muslims of Ceylon).
  D3  Vietnam: the census value "no religion" (1999-2019) as *No religious affiliation* (standards v1.83); the Democratic
      Republic of Vietnam left unassessed (no measurement).
  D4  Left unassessed: Maurya and Kushan religion, Government of Peace and Unity (ethnic group and language), Thailand's
      Isan language (no term; ISO 639-3 counts it apart from Lao), the Kingdom of Nepal before 1952 (language) and 1991
      (ethnic group), Bhutan 1907-1910.
  Website item 3 (Xuhui): the status label "Official" for every attribute (was "Official language"), "Liturgical" likewise;
      standards v1.84 §7.2 display line.
  Indo-Aryan notes: the 40 *ruling* rows of eth.indo_aryan without a note get the reason the grouping is kept (§7a).
Run from the repo root:  python changes/S542_P11_fill_block2a.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S542'
DRY = '--dry' in sys.argv
D1_BRANCH_VALUES = True
D2_CONSISTENCY = True
D3_VIETNAM_CENSUS = True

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
    ('enwiki_s542_demography', 'English Wikipedia: "Languages of Pakistan", "Languages of India", "Demographics of Malaysia", '
     '"Languages of Singapore", "Demographics of Sri Lanka", "Demographics of the Philippines", "Languages of Indonesia", '
     '"Demographics of Brunei", "Languages of Nepal", "Religion in Vietnam", "Demographics of Sudan", "Languages of Morocco" '
     '(census tables and survey figures with their references)', 'https://en.wikipedia.org/wiki/Languages_of_Pakistan',
     '2026-12-16', 'Read through the MediaWiki pages; the census figures quoted in the notes come from these tables'),
    ('census_india', 'Office of the Registrar General and Census Commissioner, India: Census of India 1951-2011, language '
     '(Statement 4 of 2011: scheduled languages in descending order of speakers) and religion tables',
     'https://censusindia.gov.in/', '2026-12-16', 'Read through enwiki "Languages of India" and "Religion in India"'),
    ('pbs_pakistan_census', 'Pakistan Bureau of Statistics: Population censuses of 1951, 1961, 1981, 1998, 2017 and 2023 '
     '(mother tongue and religion)', 'https://www.pbs.gov.pk/', '2026-12-16',
     'Read through enwiki "Languages of Pakistan"; the 1951 and 1961 language shares there are of West Pakistan only'),
    ('dcs_srilanka_census', 'Department of Census and Statistics, Sri Lanka: Censuses of population 1946-2012 and 2024 '
     '(ethnicity and religion)', 'https://www.statistics.gov.lk/', '2026-12-16', 'Read through enwiki "Demographics of Sri Lanka"'),
    ('singstat_census', 'Department of Statistics Singapore: Censuses of population 1990, 2000, 2010, 2020 and the General '
     'Household Surveys 2015 and 2025 (language most frequently spoken at home)', 'https://www.singstat.gov.sg/', '2026-12-16',
     'Read through enwiki "Languages of Singapore"'),
    ('nepal_census', 'National Statistics Office (Central Bureau of Statistics), Nepal: Censuses of 1952/54-2021 (mother tongue, '
     'caste and ethnicity, religion)', 'https://censusnepal.cbs.gov.np/', '2026-12-16', 'Read through enwiki "Languages of Nepal"'),
    ('gso_vietnam_census', 'General Statistics Office of Vietnam: Population and housing censuses 1999, 2009 and 2019 (religion '
     'counts adherents of the registered religions; the rest are returned as having no religion)', 'https://www.gso.gov.vn/',
     '2026-12-16', 'Read through enwiki "Religion in Vietnam"'),
    ('hcp_morocco_census', 'Haut-Commissariat au Plan, Morocco: General censuses of population and housing 2014 and 2024 '
     '(languages)', 'https://www.hcp.ma/', '2026-12-16', 'Read through enwiki "Languages of Morocco"'),
    ('deps_brunei_census', 'Department of Economic Planning and Statistics, Brunei: Population censuses 1981-2021 (race)',
     'https://deps.mofe.gov.bn/', '2026-12-16', 'Read through enwiki "Demographics of Brunei"'),
    ('psa_philippines_census', 'Philippine Statistics Authority (National Statistics Office): Census of population and housing '
     '2000 (ethnicity)', 'https://psa.gov.ph/', '2026-12-16', 'Read through enwiki "Demographics of the Philippines"'),
    ('bps_indonesia_census', 'Badan Pusat Statistik: Population censuses 2000 and 2010 (ethnicity and language used daily at home)',
     'https://www.bps.go.id/', '2026-12-16', 'Read through enwiki "Languages of Indonesia"'),
    ('sudan_census_1956', 'Republic of the Sudan, Ministry for Social Affairs: First population census of Sudan 1955/56 '
     '(the only Sudanese census to record ethnicity)', '', '2026-12-16', 'Read through enwiki "Demographics of Sudan"'),
    ('eaton_1993', 'Richard M. Eaton, The Rise of Islam and the Bengal Frontier, 1204-1760 (University of California Press, 1993)',
     '', '2026-12-16', 'The spread of Islam in the Bengal delta under the Mughals; the census of 1872 as its later measure'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
d.add_term('languages', id='lang.bhojpuri', en='Bhojpuri', zh='博杰普尔语', parent='lang.indo_aryan', note_en='', note_zh='',
           level='language', iso639_3='bho', glottocode='bhoj1244', wikidata='Q33268', source='enwiki_s542_demography')
cnt['terms'] += 1


# =============================================================== helpers (as S541)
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


LIT = ('; band from the literature', '；依文献估计')
lit = lambda en, zh: (en + LIT[0], zh + LIT[1])

# =============================================================== South Asia: ancient and early medieval
IA_ETH = lit('Indo-Aryan peoples: the Prakrit-speaking population of the Indus and Ganges plains, not divided into named peoples '
             'in the sources (the grouping is kept)',
             '印度-雅利安诸民族：印度河与恒河平原操俗语的人口，史料未分出具名民族（保留分组）')
IA_LANG = lit('Indo-Aryan vernaculars (the Middle Indo-Aryan Prakrits), no single one of which is known to reach a band; the branch '
              'is kept as the value', '印度-雅利安诸俗语（中古印度-雅利安语诸普拉克里特语），无一种可知达到某一占比档；以语支作取值')
DR_ETH = lit('Dravidian peoples of the Deccan, not divided into named peoples in the sources', '德干的达罗毗荼诸民族，史料未分出具名民族')
DR_LANG = lit('Dravidian languages of the Deccan (the ancestors of Kannada and Telugu)', '德干的达罗毗荼诸语言（卡纳达语与泰卢固语的前身）')
if D1_BRANCH_VALUES:
    # Maurya: the subcontinent but the far south
    add('P00105', 'ethnic_group', 'eth.indo_aryan', 'majority', note=IA_ETH)
    add('P00105', 'ethnic_group', 'eth.dravidian_peoples', 'minor', -297, None, sp='circa', note=DR_ETH)
    add('P00105', 'language', 'lang.indo_aryan', 'majority', note=IA_LANG)
    add('P00105', 'language', 'lang.dravidian', 'minor', -297, None, sp='circa', note=DR_LANG)
    # Kushan: Bactria, Gandhara and the Ganges plain to Mathura and beyond
    add('P00148', 'ethnic_group', 'eth.indo_aryan', 'majority', note=lit(
        'Indo-Aryan peoples of Gandhara, the Punjab and the Ganges plain, the larger part of the realm; not divided into named '
        'peoples (the grouping is kept)', '犍陀罗、旁遮普与恒河平原的印度-雅利安诸民族，占帝国人口的较大部分；未分出具名民族（保留分组）'))
    add('P00148', 'ethnic_group', 'eth.iranian_peoples', 'minor', note=lit(
        'Iranian peoples of Bactria and the Oxus lands (Bactrians, Sogdians on the border), not divided into named peoples',
        '巴克特里亚与阿姆河流域的伊朗诸民族（巴克特里亚人，边境另有粟特人），未分出具名民族'))
    add('P00148', 'language', 'lang.indo_aryan', 'majority', note=lit(
        'Indo-Aryan vernaculars (Gandhari and the Prakrits of the plains); the branch is kept as the value',
        '印度-雅利安诸俗语（犍陀罗语与平原的普拉克里特语）；以语支作取值'))
    add('P00148', 'language', 'lang.bactrian', 'minor', note=lit('Bactrian, the spoken language of Bactria', '巴克特里亚语，巴克特里亚的口语'))
    # Gupta, Maukhari, Pushyabhuti, Gurjara-Pratihara: the northern plains
    for pid in ('P00173', 'P01685', 'P00231', 'P00305'):
        add(pid, 'ethnic_group', 'eth.indo_aryan', 'predominant', note=lit(
            'Indo-Aryan peoples of the northern plains, not yet divided into the later named peoples (the grouping is kept)',
            '北方平原的印度-雅利安诸民族，尚未分化为后来的具名民族（保留分组）'))
        add(pid, 'language', 'lang.indo_aryan', 'predominant', note=IA_LANG)
    # Pala: Bengal and Bihar
    add('P00312', 'ethnic_group', 'eth.indo_aryan', 'predominant', note=lit(
        'Indo-Aryan peoples of Bengal and Bihar, before the Bengali, Maithil and Magahi peoples are named apart (the grouping is kept)',
        '孟加拉与比哈尔的印度-雅利安诸民族，孟加拉人、迈蒂利人与摩揭陀人尚未分称（保留分组）'))
    add('P00312', 'language', 'lang.indo_aryan', 'predominant', note=lit(
        'The eastern Magadhan vernaculars, ancestors of Bengali, Maithili and Magahi; the branch is kept as the value',
        '东部摩揭陀诸俗语，孟加拉语、迈蒂利语与摩揭陀语的前身；以语支作取值'))
# Deccan and the south: named peoples
KN, TE, MR, TA = 'eth.kannadiga', 'eth.telugu', 'eth.marathi', 'eth.tamil'
add('P00240', 'ethnic_group', KN, 'major', note=lit('Kannadigas of Karnataka, the core of the realm', '卡纳塔克的卡纳达人，王国的核心'))
add('P00240', 'ethnic_group', 'eth.indo_aryan', 'major', note=lit(
    'Indo-Aryan peoples of Maharashtra, speakers of Maharashtri Prakrit before Marathi is named (the grouping is kept)',
    '马哈拉施特拉的印度-雅利安诸民族，马拉地语得名前操摩诃剌侘俗语（保留分组）'))
add('P00240', 'ethnic_group', TE, 'minor', None, 624, note=lit('Telugus of Vengi, held until the Eastern Chalukyas split away (624)',
                                                                 '温吉的泰卢固人，至东遮娄其分立（624年）'))
add('P00240', 'language', 'lang.kannada', 'major', note=lit('Kannada, the spoken language of Karnataka', '卡纳达语，卡纳塔克的口语'))
add('P00240', 'language', 'lang.maharashtri_prakrit', 'major', note=lit('Maharashtri Prakrit of Maharashtra', '马哈拉施特拉的摩诃剌侘俗语'))
add('P00240', 'language', 'lang.telugu', 'minor', None, 624, note=lit('Telugu of Vengi, to 624', '温吉的泰卢固语，至624年'))
add('P00314', 'ethnic_group', KN, 'major', note=lit('Kannadigas of Karnataka', '卡纳塔克的卡纳达人'))
add('P00314', 'ethnic_group', MR, 'major', note=lit('Marathis of Maharashtra, the other half of the core', '马哈拉施特拉的马拉地人，核心地区的另一半'))
add('P00314', 'language', 'lang.kannada', 'major', note=lit('Kannada, the spoken language of Karnataka', '卡纳达语，卡纳塔克的口语'))
add('P00314', 'language', 'lang.marathi', 'major', note=lit('Old Marathi of Maharashtra', '马哈拉施特拉的古马拉地语'))
add('P00342', 'ethnic_group', TA, 'majority', note=lit(
    'Tamils of the Kaveri and Tamil country; the Kannadigas of Gangavadi (1004–1116) and the Sinhalese of Rajarata (993–1070) '
    'smaller shares', '高韦里河流域与泰米尔地区的泰米尔人；恒伽瓦迪的卡纳达人（1004—1116年）与拉惹罗陀的僧伽罗人（993—1070年）占比较小'))
add('P00342', 'language', 'lang.tamil', 'majority', note=lit('Tamil, the spoken language of the core', '泰米尔语，核心地区的口语'))
add('P00424', 'ethnic_group', KN, 'major', note=lit('Kannadigas of Karnataka, the core of the realm', '卡纳塔克的卡纳达人，王国的核心'))
add('P00424', 'ethnic_group', TE, 'major', note=lit('Telugus of the western Andhra country (Telangana)', '安得拉西部（特伦甘纳）的泰卢固人'))
add('P00424', 'ethnic_group', MR, 'minor', note=lit('Marathis of southern Maharashtra', '马哈拉施特拉南部的马拉地人'))
add('P00424', 'language', 'lang.kannada', 'major', note=lit('Kannada, the spoken language of Karnataka', '卡纳达语，卡纳塔克的口语'))
add('P00424', 'language', 'lang.telugu', 'major', note=lit('Telugu of Telangana', '特伦甘纳的泰卢固语'))
add('P00424', 'language', 'lang.marathi', 'minor', note=lit('Marathi of southern Maharashtra', '马哈拉施特拉南部的马拉地语'))
add('P00546', 'ethnic_group', MR, 'majority', note=lit('Marathis of the Godavari country, the core of the kingdom', '戈达瓦里河地区的马拉地人，王国的核心'))
add('P00546', 'ethnic_group', KN, 'major', note=lit('Kannadigas of northern Karnataka', '卡纳塔克北部的卡纳达人'))
add('P00546', 'language', 'lang.marathi', 'majority', note=lit('Marathi, the spoken language of the core', '马拉地语，核心地区的口语'))
add('P00546', 'language', 'lang.kannada', 'major', note=lit('Kannada of northern Karnataka', '卡纳塔克北部的卡纳达语'))
add('P00640', 'ethnic_group', KN, 'major', note=lit('Kannadigas of Karnataka', '卡纳塔克的卡纳达人'))
add('P00640', 'ethnic_group', TE, 'major', note=lit('Telugus of the Andhra country', '安得拉地区的泰卢固人'))
add('P00640', 'ethnic_group', TA, 'major', None, 1565, note=lit(
    'Tamils of the Tamil country, ruled through the Nayakas until Talikota (1565)', '泰米尔地区的泰米尔人，由纳亚克统治，至塔利科塔之战（1565年）'))
add('P00640', 'language', 'lang.kannada', 'major', note=lit('Kannada of Karnataka', '卡纳塔克的卡纳达语'))
add('P00640', 'language', 'lang.telugu', 'major', note=lit('Telugu of the Andhra country', '安得拉地区的泰卢固语'))
add('P00640', 'language', 'lang.tamil', 'major', None, 1565, note=lit('Tamil of the Tamil country, to 1565', '泰米尔地区的泰米尔语，至1565年'))

# =============================================================== South Asia: Muslim-ruled states and the Marathas
NORTH = lit('Indo-Aryan peoples of the northern plains (Hindustani, Punjabi, Bengali and other speakers), no one of them named '
            'as the majority; the grouping is kept', '北方平原的印度-雅利安诸民族（操印度斯坦语、旁遮普语、孟加拉语等），无单一民族为多数；保留分组')
NORTH_L = lit('Indo-Aryan vernaculars of the northern plains (Hindavi, Punjabi, Bengali …); the branch is kept as the value',
              '北方平原的印度-雅利安诸俗语（印度斯坦语、旁遮普语、孟加拉语等）；以语支作取值')
if D1_BRANCH_VALUES:
    for pid in ('P00562', 'P00791', 'P00782'):
        add(pid, 'ethnic_group', 'eth.indo_aryan', 'predominant', note=NORTH)
        add(pid, 'language', 'lang.indo_aryan', 'predominant', note=NORTH_L)
for pid in ('P00656', 'P01377'):
    add(pid, 'ethnic_group', 'eth.bengali', 'predominant', note=lit('Bengalis of the delta', '三角洲的孟加拉人'))
    add(pid, 'language', 'lang.bengali', 'predominant', note=lit('Bengali, the spoken language of the population', '孟加拉语，民众的口语'))
add('P00683', 'ethnic_group', 'eth.gujarati', 'majority', note=lit(
    'Gujaratis; the Bhils and other hill peoples and the people of Malwa (1531–1537) the rest', '古吉拉特人；比尔人等山地民族及马尔瓦居民（1531—1537年）为其余部分'))
add('P00683', 'language', 'lang.gujarati', 'majority', note=lit('Gujarati, the spoken language of the population', '古吉拉特语，民众的口语'))
add('P00847', 'ethnic_group', MR, 'major', note=lit(
    'Marathis of the home provinces; at the height of the empire the Hindi-speaking north and Gujarat held more people',
    '本土的马拉地人；帝国极盛时北方印地语地区与古吉拉特人口更多'))
add('P00847', 'language', 'lang.marathi', 'major', note=lit('Marathi of the home provinces', '本土的马拉地语'))
add('P00872', 'ethnic_group', 'eth.indo_aryan', 'predominant', note=lit(
    'Indo-Aryan peoples of Awadh (speakers of Awadhi and Hindustani), not named as a people; the grouping is kept',
    '奥德的印度-雅利安诸民族（操阿瓦德语与印度斯坦语），未作具名民族；保留分组'))
add('P00872', 'language', 'lang.hindi', 'predominant', note=lit(
    'Hindi in the census sense (Awadhi and Hindustani), the spoken language of Awadh', '人口普查意义上的印地语（阿瓦德语与印度斯坦语），奥德的口语'))
HY = ('the shares of the census of 1901 for Hyderabad State (Telugu 46.6%, Marathi 26.4%, Kannada 14.3%, Urdu 10.4%) as the later '
      'measure', '以1901年海得拉巴土邦人口普查的比例（泰卢固语46.6%、马拉地语26.4%、卡纳达语14.3%、乌尔都语10.4%）作后来的参照')
add('P00874', 'ethnic_group', TE, 'major', note=('Telugus, ' + HY[0], '泰卢固人，' + HY[1]))
add('P00874', 'ethnic_group', MR, 'major', note=('Marathis of Marathwada, ' + HY[0], '马拉特瓦达的马拉地人，' + HY[1]))
add('P00874', 'ethnic_group', KN, 'minor', note=('Kannadigas, ' + HY[0], '卡纳达人，' + HY[1]))
add('P00874', 'language', 'lang.telugu', 'major', note=('Telugu, ' + HY[0], '泰卢固语，' + HY[1]))
add('P00874', 'language', 'lang.marathi', 'major', note=('Marathi, ' + HY[0], '马拉地语，' + HY[1]))
add('P00874', 'language', 'lang.kannada', 'minor', note=('Kannada, ' + HY[0], '卡纳达语，' + HY[1]))
add('P00874', 'language', 'lang.urdu', 'minor', note=('Urdu (Dakhini), the language of the Muslims, ' + HY[0], '乌尔都语（德干语），穆斯林的语言，' + HY[1]))
add('P00911', 'ethnic_group', 'eth.punjabi', 'majority', note=lit(
    'Punjabis; the Kashmiris (from 1819) and the Pashtuns of Peshawar and the Derajat smaller shares', '旁遮普人；克什米尔人（1819年起）与白沙瓦及德拉贾特的普什图人占比较小'))
add('P00911', 'ethnic_group', 'eth.kashmiri', 'small', 1819, None, note=lit('Kashmiris of the valley, from the conquest of 1819', '河谷的克什米尔人，自1819年征服起'))
add('P00911', 'ethnic_group', 'eth.pashtun', 'small', 1818, None, sp='circa', note=lit(
    'Pashtuns of Multan, Peshawar (1818–1834) and the Derajat', '木尔坦、白沙瓦（1818—1834年）与德拉贾特的普什图人'))
add('P01389', 'ethnic_group', 'eth.bengali', 'majority', note=lit(
    'Bengalis; the people of Bihar and of the Orissa borderland the rest', '孟加拉人；比哈尔及奥里萨边地的居民为其余部分'))

# religion of the South Asian monarchies (D1)
HMAJ = lit('Hindu majority; Buddhists and Jains beside them, their share not known', '印度教徒为多数；另有佛教徒与耆那教徒，比例不详')
HPRE = lit('Hindu predominant; Jains and others small', '印度教徒占绝大多数；耆那教徒等占比较小')
if D1_BRANCH_VALUES:
    for pid in ('P00173', 'P01685', 'P00231', 'P00240', 'P00305', 'P00312', 'P00314', 'P00424'):
        add(pid, 'religion', 'rel.hinduism', 'majority', note=HMAJ if pid != 'P00312' else lit(
            'Hindu majority under Buddhist kings; the Buddhists of the monasteries and the lay communities a minority whose share is '
            'not known', '佛教君主治下印度教徒为多数；寺院与在家佛教徒为少数，比例不详'))
    for pid in ('P00342', 'P00546', 'P00640'):
        add(pid, 'religion', 'rel.hinduism', 'predominant', note=HPRE)
MUSL = lit('Hindu predominant; the Muslims of the towns, the garrisons and the Punjab a minority whose share no source gives',
           '印度教徒占绝大多数；城镇、驻军与旁遮普的穆斯林为少数，史料未给出比例')
add('P00562', 'religion', 'rel.hinduism', 'predominant', note=MUSL)
add('P00791', 'religion', 'rel.hinduism', 'predominant', note=MUSL)
add('P00782', 'religion', 'rel.hinduism', 'majority', note=lit(
    'Hindu majority; the census of 1881 (Muslims 19.7% of British India) as the later bound', '印度教徒为多数；以1881年人口普查（英属印度穆斯林占19.7%）为后来的上限'))
add('P00782', 'religion', 'rel.sunni_islam', 'minor', note=lit(
    'Muslims, mostly Sunni, in the Punjab, Kashmir, the towns and the eastern Bengal delta (converted from the late 16th century, '
    'Eaton); the census of 1881 (19.7%) as the later bound', '穆斯林，多为逊尼派，分布于旁遮普、克什米尔、城镇及孟加拉三角洲东部（16世纪末起皈依，伊顿）；以1881年人口普查（19.7%）为后来的上限'),
    src='enwiki;eaton_1993')
for pid in ('P00656', 'P01377'):
    add(pid, 'religion', 'rel.hinduism', 'majority', note=lit(
        'Hindu majority; the mass conversion of the eastern delta came later, under the Mughals (Eaton)', '印度教徒为多数；三角洲东部的大规模皈依在其后的莫卧儿时期（伊顿）'),
        src='enwiki;eaton_1993')
add('P00683', 'religion', 'rel.hinduism', 'predominant', note=lit(
    'Hindu predominant; Muslims (about a tenth of Gujarat in 1901) and Jains smaller shares', '印度教徒占绝大多数；穆斯林（1901年约占古吉拉特的十分之一）与耆那教徒占比较小'))
add('P00847', 'religion', 'rel.hinduism', 'predominant', note=lit('Hindu predominant; Muslims under a tenth', '印度教徒占绝大多数；穆斯林不足一成'))
add('P00872', 'religion', 'rel.hinduism', 'predominant', note=lit(
    'Hindu predominant; Muslims about a tenth (11% of Oudh in the census of 1881), most of them Sunni under Shia nawabs',
    '印度教徒占绝大多数；穆斯林约一成（1881年人口普查占奥德的11%），多为什叶派纳瓦卜治下的逊尼派'))
add('P00872', 'religion', 'rel.islam', 'minor', note=lit(
    'Muslims, about a tenth (11% of Oudh in 1881); Sunni and Shia together, the value kept at Islam', '穆斯林约一成（1881年占奥德的11%）；逊尼派与什叶派合计，取值为伊斯兰教'))
add('P00874', 'religion', 'rel.hinduism', 'predominant', note=('Hindus about nine tenths (88.6% at the census of 1901 for Hyderabad State, as the later measure)', '印度教徒约九成（以1901年海得拉巴土邦人口普查的88.6%作后来的参照）'))
add('P00874', 'religion', 'rel.islam', 'minor', note=('Muslims about a tenth (10.4% in 1901), Sunni and Shia', '穆斯林约一成（1901年占10.4%），逊尼派与什叶派'))
add('P00911', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Muslims, mostly Sunni, the majority of the Punjab, Kashmir and the frontier', '穆斯林，多为逊尼派，为旁遮普、克什米尔与边境地区的多数'))
add('P00911', 'religion', 'rel.hinduism', 'minor', note=lit('Hindus, about a sixth', '印度教徒，约占六分之一'))
add('P00911', 'religion', 'rel.sikhism', 'minor', note=lit('Sikhs, about a tenth to a sixth, beside the Sikh court', '锡克教徒，约占十分之一至六分之一，与锡克宫廷并存'))
add('P01389', 'religion', 'rel.hinduism', 'majority', note=lit(
    'Hindu majority in Bengal, Bihar and Orissa; the census of 1872 as the later measure', '孟加拉、比哈尔与奥里萨以印度教徒为多数；以1872年人口普查作后来的参照'),
    src='enwiki;eaton_1993')
add('P01389', 'religion', 'rel.sunni_islam', 'major', note=lit(
    'Muslims, mostly Sunni, the growing peasantry of the eastern delta (Eaton); about a third of the province in the census of 1872',
    '穆斯林，多为逊尼派，三角洲东部不断增长的农民（伊顿）；1872年人口普查约占全省三分之一'), src='enwiki;eaton_1993')

# =============================================================== Nepal and Bhutan
NP = 'enwiki;enwiki_s542_demography;nepal_census'
add('P00892', 'language', 'lang.nepali', 'major', 1952, 1958, ep='circa', src=NP, note=(
    'Nepali, first language of 48.7% at the census of 1952/54; not assessed before the first census of mother tongues',
    '尼泊尔语，1952/54年人口普查母语人口占48.7%；首次母语普查前未评估'))
add('P00892', 'language', 'lang.nepali', 'majority', 1958, 1996, sp='circa', ep='circa', src=NP, note=(
    'Nepali, 51.0–58.4% at the censuses of 1961–1981 and 50.3% in 1991', '尼泊尔语，1961—1981年人口普查占51.0%—58.4%，1991年占50.3%'))
add('P00892', 'language', 'lang.nepali', 'major', 1996, None, sp='circa', pct='48.6', year='2001', src=NP, note=(
    'Nepali, 48.6% at the census of 2001', '尼泊尔语，2001年人口普查占48.6%'))
add('P00892', 'language', 'lang.maithili', 'minor', 1952, None, src=NP, note=(
    'Maithili of the eastern Terai, 11–15% at the censuses of 1952/54–2001', '东部特莱的迈蒂利语，1952/54—2001年人口普查占11%—15%'))
add('P00892', 'language', 'lang.bhojpuri', 'small', 1952, None, src=NP, note=(
    'Bhojpuri of the central Terai, about 7% at the censuses of 1952/54–2001', '中部特莱的博杰普尔语，1952/54—2001年人口普查约占7%'))
add('P00892', 'ethnic_group', 'eth.khasa', 'major', 1991, None, pct='30.0', year='2001', src=NP, note=(
    'Khas Arya (Chhetri, hill Brahmin, Thakuri), 30.6% at the census of 1991 and 30.0% in 2001, the first to record caste and '
    'ethnicity', '卡斯雅利安人（切特里、山地婆罗门、塔库里），1991年人口普查占30.6%，2001年占30.0%（首两次记录种姓与民族的普查）'))
add('P00892', 'ethnic_group', 'eth.newar', 'small', 1991, None, src=NP, note=('Newars, 5.6% at the census of 1991 and 5.5% in 2001', '尼瓦尔人，1991年人口普查占5.6%，2001年占5.5%'))
add('P00892', 'religion', 'rel.hinduism', 'predominant', note=lit(
    'Hindu predominant (86–89% at the censuses of 1952/54–1991, 80.6% in 2001); Buddhists of the Newars and the hill peoples beside them',
    '印度教徒占绝大多数（1952/54—1991年人口普查占86%—89%，2001年占80.6%）；尼瓦尔人与山地民族中另有佛教徒'), src=NP)
add('P00892', 'religion', 'rel.buddhism', 'small', 1952, 1996, ep='circa', src=NP, note=(
    'Buddhists, 5–9% at the censuses of 1952/54–1991', '佛教徒，1952/54—1991年人口普查占5%—9%'))
add('P00892', 'religion', 'rel.buddhism', 'minor', 1996, None, sp='circa', pct='10.7', year='2001', src=NP, note=(
    'Buddhists, 10.7% at the census of 2001', '佛教徒，2001年人口普查占10.7%'))
add('P01352', 'language', 'lang.nepali', 'major', pct='44.86', year='2021', cert='', src=NP, note=(
    'Nepali, first language of 44.6% at the census of 2011 and 44.9% in 2021', '尼泊尔语，2011年人口普查母语人口占44.6%，2021年占44.9%'))
add('P01352', 'language', 'lang.maithili', 'minor', pct='11.05', year='2021', cert='', src=NP, note=(
    'Maithili, 11.7% at the census of 2011 and 11.1% in 2021', '迈蒂利语，2011年人口普查占11.7%，2021年占11.1%'))
add('P01352', 'language', 'lang.bhojpuri', 'small', pct='6.24', year='2021', cert='', src=NP, note=(
    'Bhojpuri, 6.0% at the census of 2011 and 6.2% in 2021 (Tharu 5.9% and Tamang 4.9% have no term yet)', '博杰普尔语，2011年人口普查占6.0%，2021年占6.2%（塔鲁语5.9%、塔芒语4.9%暂无词条）'))
if D2_CONSISTENCY:
    add('P01352', 'religion', 'rel.buddhism', 'small', pct='8.2', year='2021', cert='', src=NP, note=(
        'Buddhists, 9.0% at the census of 2011 and 8.2% in 2021', '佛教徒，2011年人口普查占9.0%，2021年占8.2%'))
    add('P01352', 'religion', 'rel.islam', 'small', 2018, None, sp='circa', pct='5.09', year='2021', cert='', src=NP, note=(
        'Muslims of the Terai, 4.4% at the census of 2011 and 5.1% in 2021', '特莱地区的穆斯林，2011年人口普查占4.4%，2021年占5.1%'))
BT = lit('estimates (Bhutan publishes no census of ethnicity, language or religion)', '估计（不丹未公布民族、语言或宗教的人口普查）')
add('P01054', 'ethnic_group', 'eth.ngalop', 'major', 1971, None, note=(
    'Ngalops of western Bhutan; estimates range from a quarter to a half (the larger counts take the Sharchops of the east with '
    'them); ' + BT[0], '不丹西部的噶隆人；估计从四分之一到一半不等（较大数字将东部的夏尔乔人计入）；' + BT[1]))
add('P01054', 'language', 'lang.dzongkha', 'major', 1971, None, note=('Dzongkha, first language of the Ngalops, about a quarter; ' + BT[0],
                                                                       '宗卡语，噶隆人的母语，约占四分之一；' + BT[1]))
add('P01054', 'language', 'lang.nepali', 'major', 1971, None, note=(
    'Nepali, first language of the Lhotshampas of the south, about a fifth to a quarter (fewer after the expulsions of the '
    '1990s); Tshangla of the east (no term yet) about as many; ' + BT[0],
    '尼泊尔语，南部洛沙巴人的母语，约占五分之一至四分之一（1990年代驱逐后减少）；东部的仓洛语（暂无词条）人数相近；' + BT[1]))
add('P01054', 'religion', 'rel.vajrayana_buddhism', 'majority', 1971, None, pct='74.7', year='2010', note=(
    'Buddhists (Drukpa Kagyu and Nyingma) about three quarters (Pew Research Center estimate for 2010: 74.7%)',
    '佛教徒（竹巴噶举派与宁玛派）约占四分之三（皮尤研究中心2010年估计74.7%）'))
add('P01054', 'religion', 'rel.hinduism', 'major', 1971, None, pct='22.6', year='2010', note=(
    'Hindus, the Lhotshampas of the south (Pew Research Center estimate for 2010: 22.6%)', '印度教徒，南部的洛沙巴人（皮尤研究中心2010年估计22.6%）'))

# =============================================================== India, Pakistan, Ceylon, Bangladesh, Maldives
IN = 'enwiki;enwiki_s542_demography;census_india'
add('P01122', 'language', 'lang.hindi', 'major', src=IN, note=lit(
    'Hindi with Urdu and Hindustani (counted together with Punjabi at the census of 1951, about 42%)', '印地语连同乌尔都语与印度斯坦语（1951年人口普查与旁遮普语合计，约42%）'))
for lg, en_, zh_ in (('lang.telugu', 'Telugu', '泰卢固语'), ('lang.marathi', 'Marathi', '马拉地语'), ('lang.tamil', 'Tamil', '泰米尔语'),
                     ('lang.bengali', 'Bengali', '孟加拉语')):
    add('P01122', 'language', lg, 'small', src=IN, note=(f'{en_}, 7–9% at the census of 1951', f'{zh_}，1951年人口普查占7%—9%'))
    add('P01142', 'language', lg, 'small', src=IN, pct={'lang.telugu': '6.70', 'lang.marathi': '6.86', 'lang.tamil': '5.70', 'lang.bengali': '8.03'}[lg],
        year='2011', cert='', note=(f'{en_}, 5–9% at every census since 1951 ({ {"lang.telugu": "6.70", "lang.marathi": "6.86", "lang.tamil": "5.70", "lang.bengali": "8.03"}[lg] }% in 2011)',
                                   f'{zh_}，1951年以来历次人口普查均占5%—9%（2011年占{ {"lang.telugu": "6.70", "lang.marathi": "6.86", "lang.tamil": "5.70", "lang.bengali": "8.03"}[lg] }%）'))
add('P01142', 'language', 'lang.hindi', 'major', pct='43.63', year='2011', cert='', src=IN, note=(
    'Hindi (the census groups Bhojpuri, Rajasthani and other languages under it), 30.4% at the census of 1961 and 43.6% in 2011',
    '印地语（人口普查将博杰普尔语、拉贾斯坦语等归入其下），1961年人口普查占30.4%，2011年占43.6%'))
add('P01142', 'language', 'lang.urdu', 'small', 1950, 2006, ep='circa', pct='5.01', year='2001', src=IN, note=(
    'Urdu, 5.0–5.3% at the censuses of 1961–2001 (4.2% in 2011)', '乌尔都语，1961—2001年人口普查占5.0%—5.3%（2011年占4.2%）'))
if D2_CONSISTENCY:
    add('P01122', 'religion', 'rel.islam', 'small', src=IN, note=('Muslims, 9.9% at the census of 1951', '穆斯林，1951年人口普查占9.9%'))
    add('P01142', 'religion', 'rel.islam', 'small', 1950, 1956, ep='circa', pct='9.91', year='1951', src=IN, cert='', note=(
        'Muslims, 9.9% at the census of 1951', '穆斯林，1951年人口普查占9.9%'))
    add('P01142', 'religion', 'rel.islam', 'minor', 1956, None, sp='circa', pct='14.23', year='2011', src=IN, cert='', note=(
        'Muslims, 10.7% at the census of 1961 and 14.2% in 2011', '穆斯林，1961年人口普查占10.7%，2011年占14.2%'))
PK = 'enwiki;enwiki_s542_demography;pbs_pakistan_census'
EAST = ('computed from the census of 1951 (the language shares of West Pakistan with East Pakistan, about 98% Bengali)',
        '据1951年人口普查推算（西巴基斯坦的语言比例加上东巴基斯坦，后者约98%为孟加拉语）')
for pid, e in (('P01123', None), ('P01150', 1971)):
    add(pid, 'language', 'lang.bengali', 'majority', None, e, src=PK, note=('Bengali, about 55% of the population, ' + EAST[0], '孟加拉语，约占人口55%，' + EAST[1]))
    add(pid, 'language', 'lang.punjabi', 'major', None, e, src=PK, note=(
        'Punjabi (with Saraiki, then counted with it), about 30%, ' + EAST[0], '旁遮普语（当时含西莱基语），约占30%，' + EAST[1]))
    add(pid, 'language', 'lang.sindhi', 'small', None, e, src=PK, note=('Sindhi, about 6%, ' + EAST[0], '信德语，约占6%，' + EAST[1]))
add('P01150', 'language', 'lang.punjabi', 'major', 1971, None, pct='36.98', year='2023', cert='', src=PK, note=(
    'Punjabi, 48.2% at the census of 1981 (Saraiki first counted apart) and 37.0% in 2023', '旁遮普语，1981年人口普查（首次单列西莱基语）占48.2%，2023年占37.0%'))
add('P01150', 'language', 'lang.pashto', 'minor', 1971, None, pct='18.15', year='2023', cert='', src=PK, note=(
    'Pashto, 13.2% at the census of 1981 and 18.2% in 2023', '普什图语，1981年人口普查占13.2%，2023年占18.2%'))
add('P01150', 'language', 'lang.sindhi', 'minor', 1971, None, pct='14.31', year='2023', cert='', src=PK, note=(
    'Sindhi, 11.8% at the census of 1981 and 14.3% in 2023', '信德语，1981年人口普查占11.8%，2023年占14.3%'))
add('P01150', 'language', 'lang.saraiki', 'small', 1971, 1990, ep='circa', pct='9.84', year='1981', src=PK, note=(
    'Saraiki, 9.8% at the census of 1981', '西莱基语，1981年人口普查占9.8%'))
add('P01150', 'language', 'lang.saraiki', 'minor', 1990, None, sp='circa', pct='12.00', year='2023', cert='', src=PK, note=(
    'Saraiki, 10.5% at the census of 1998 and 12.0% in 2023', '西莱基语，1998年人口普查占10.5%，2023年占12.0%'))
add('P01150', 'language', 'lang.urdu', 'small', 1971, None, pct='9.25', year='2023', cert='', src=PK, note=(
    'Urdu, the first language of the Muhajirs, 7.6% at the census of 1981 and 9.3% in 2023', '乌尔都语，穆哈吉尔人的母语，1981年人口普查占7.6%，2023年占9.3%'))
add('P01150', 'religion', 'rel.sunni_islam', 'majority', None, 1971, src=PK, note=(
    'Muslims 88.1% at the census of 1961, most of them Sunni', '1961年人口普查穆斯林占88.1%，多为逊尼派'))
add('P01150', 'religion', 'rel.hinduism', 'minor', None, 1971, pct='10.7', year='1961', src=PK, note=(
    'Hindus, most of them in East Pakistan, 10.7% at the census of 1961', '印度教徒，多在东巴基斯坦，1961年人口普查占10.7%'))
add('P01150', 'religion', 'rel.sunni_islam', 'predominant', 1971, None, src=PK, note=(
    'Muslims 96.5% at the census of 2017; Sunnis about five sixths of the population (the census does not count the Shia apart)',
    '2017年人口普查穆斯林占96.5%；逊尼派约占人口六分之五（人口普查不单列什叶派）'))
add('P01150', 'religion', 'rel.shia_islam', 'minor', 1971, None, note=(
    'Shia Muslims, estimated at 10–15% of the population (Pew Research Center); no census figure', '什叶派穆斯林，估计占人口10%—15%（皮尤研究中心）；无人口普查数据'))
if D2_CONSISTENCY:
    add('P01123', 'religion', 'rel.hinduism', 'minor', pct='12.9', year='1951', src=PK, note=(
        'Hindus, most of them in East Pakistan, 12.9% at the census of 1951', '印度教徒，多在东巴基斯坦，1951年人口普查占12.9%'))
LK = 'enwiki;enwiki_s542_demography;dcs_srilanka_census'
TAM = ('Tamil, first language of the Sri Lankan and Indian Tamils and most Moors', '泰米尔语，斯里兰卡泰米尔人、印度泰米尔人及多数摩尔人的母语')
add('P01129', 'language', 'lang.sinhala', 'majority', src=LK, note=(
    'Sinhala, the language of the Sinhalese (69.4% at the census of 1953, 72.0% in 1971)', '僧伽罗语，僧伽罗人的语言（1953年人口普查占69.4%，1971年占72.0%）'))
add('P01129', 'language', 'lang.tamil', 'major', src=LK, note=(TAM[0] + ' (about 29% together in 1953, 27% in 1971)', TAM[1] + '（1953年合计约29%，1971年约27%）'))
add('P01240', 'language', 'lang.sinhala', 'majority', pct='74.10', year='2024', cert='', src=LK, note=(
    'Sinhala, the language of the Sinhalese (74.9% at the census of 2012, 74.1% in 2024)', '僧伽罗语，僧伽罗人的语言（2012年人口普查占74.9%，2024年占74.1%）'))
add('P01240', 'language', 'lang.tamil', 'major', pct='25.58', year='2024', src=LK, note=(
    TAM[0] + ' (about 24.6% together in 2012 and 25.6% in 2024)', TAM[1] + '（2012年合计约24.6%，2024年约25.6%）'))
add('P01240', 'religion', 'rel.theravada_buddhism', 'majority', pct='69.78', year='2024', cert='', src=LK, note=(
    'Buddhists, 67.3% at the census of 1971, 70.1% in 2012 and 69.8% in 2024', '佛教徒，1971年人口普查占67.3%，2012年占70.1%，2024年占69.8%'))
add('P01240', 'religion', 'rel.hinduism', 'minor', pct='12.56', year='2024', cert='', src=LK, note=(
    'Hindus, 17.6% at the census of 1971 and 12.6% in 2024', '印度教徒，1971年人口普查占17.6%，2024年占12.6%'))
add('P01240', 'religion', 'rel.sunni_islam', 'small', None, 2018, ep='circa', pct='9.66', year='2012', cert='', src=LK, note=(
    'Muslims (the Moors and Malays, Sunni), 7.1% at the census of 1971 and 9.7% in 2012', '穆斯林（摩尔人与马来人，逊尼派），1971年人口普查占7.1%，2012年占9.7%'))
add('P01240', 'religion', 'rel.sunni_islam', 'minor', 2018, None, sp='circa', pct='10.73', year='2024', cert='', src=LK, note=(
    'Muslims, 10.7% at the census of 2024', '穆斯林，2024年人口普查占10.7%'))
add('P01240', 'religion', 'rel.christianity', 'small', pct='6.92', year='2024', cert='', src=LK, note=(
    'Christians (Roman Catholics 5.6% in 2024), 7.9% at the census of 1971 and 6.9% in 2024', '基督徒（2024年天主教徒占5.6%），1971年人口普查占7.9%，2024年占6.9%'))
if D2_CONSISTENCY:
    add('P01129', 'religion', 'rel.hinduism', 'minor', src=LK, cert='', pct='18.51', year='1963', note=(
        'Hindus, 19.9% at the census of 1953 and 18.5% in 1963', '印度教徒，1953年人口普查占19.9%，1963年占18.5%'))
    add('P01129', 'religion', 'rel.christianity', 'small', src=LK, cert='', pct='8.36', year='1963', note=(
        'Christians, 9.0% at the census of 1953 and 8.4% in 1963', '基督徒，1953年人口普查占9.0%，1963年占8.4%'))
    add('P01129', 'religion', 'rel.sunni_islam', 'small', src=LK, cert='', pct='6.84', year='1963', note=(
        'Muslims (the Moors and Malays, Sunni), 6.7% at the census of 1953 and 6.8% in 1963', '穆斯林（摩尔人与马来人，逊尼派），1953年人口普查占6.7%，1963年占6.8%'))
add('P01236', 'language', 'lang.bengali', 'predominant', cert='', note=(
    'Bengali, the first language of about 98% (the Bengalis; the hill peoples of the Chittagong Hill Tracts and the Urdu-speaking '
    'Biharis the rest)', '孟加拉语，约98%人口的母语（孟加拉人；吉大港山区的山地民族与操乌尔都语的比哈尔人为其余部分）'))
if D2_CONSISTENCY:
    add('P01236', 'religion', 'rel.hinduism', 'minor', None, 1995, ep='circa', pct='13.5', year='1974', cert='', note=(
        'Hindus, 13.5% at the census of 1974 and 10.5% in 1991', '印度教徒，1974年人口普查占13.5%，1991年占10.5%'))
    add('P01236', 'religion', 'rel.hinduism', 'small', 1995, None, sp='circa', pct='7.95', year='2022', cert='', note=(
        'Hindus, 9.2% at the census of 2001 and 8.0% in 2022', '印度教徒，2001年人口普查占9.2%，2022年占8.0%'))
add('P01220', 'language', 'lang.maldivian', 'predominant', cert='', note=('Dhivehi, the language of the citizens', '迪维希语，公民的语言'))
add('P01220', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=(
    'Sunni Muslims, the whole citizenry (citizenship is limited to Muslims); foreign workers not counted apart', '逊尼派穆斯林，全体公民（仅穆斯林可为公民）；外籍劳工未单列'))

# =============================================================== Southeast Asia
TH = lit('Thai of all regions (Central, Northern, Southern and the Isan of the north-east, who call themselves Thai), about three '
         'quarters', '各地区的泰人（中部、北部、南部及自称泰人的东北伊善人），约占四分之三')
add('P01102', 'ethnic_group', 'eth.thai', 'majority', note=TH)
add('P01102', 'ethnic_group', 'eth.han', 'minor', note=lit(
    'Thai Chinese, about a seventh by descent, most of them assimilated (Skinner)', '泰国华人，按血统约占七分之一，多已同化（施坚雅）'))
add('P01102', 'language', 'lang.thai', 'major', note=lit(
    'Central Thai, the first language of about a third and spoken by nearly all; Isan (about a quarter, no term yet), Northern '
    'Thai and Southern Thai are the other first languages', '中部泰语，约三分之一人口的母语，几乎人人能说；伊善语（约四分之一，暂无词条）、北部泰语与南部泰语为其他母语'))
add('P01102', 'language', 'lang.northern_thai', 'small', note=lit('Northern Thai (Kham Mueang) of the former Lanna, about 9%', '原兰纳地区的北部泰语，约占9%'))
add('P00899', 'ethnic_group', 'eth.thai', 'majority', note=lit(
    'Siamese (Thai) of the Chao Phraya basin and the south; the Lao of the Khorat plateau a large minority', '湄南河流域与南部的暹罗人（泰人）；呵叻高原的老挝人为人数较多的少数'))
add('P00899', 'ethnic_group', 'eth.lao', 'major', note=lit(
    'Lao of the Khorat plateau (Isan) and the deported communities of the centre, about a quarter to a third',
    '呵叻高原（伊善）的老挝人及迁入中部的社群，约占四分之一至三分之一'))
add('P00899', 'ethnic_group', 'eth.han', 'small', 1850, None, sp='circa', note=lit(
    'Chinese of Bangkok and the ports, about a tenth by 1917 (Skinner)', '曼谷与各港口的华人，至1917年约占十分之一（施坚雅）'))
add('P00899', 'language', 'lang.thai', 'majority', note=lit('Thai (Siamese) of the centre and south', '中部与南部的泰语（暹罗语）'))
add('P00899', 'language', 'lang.lao', 'major', note=lit('Lao of the Khorat plateau', '呵叻高原的老挝语'))
VN = ('Vietnamese, the language of the Kinh (85.3% at the census of 2019) and of most Hoa', '越南语，京族（2019年人口普查占85.3%）及多数华人的语言')
for pid in ('P01111', 'P01134', 'P01147', 'P01265'):
    add(pid, 'language', 'lang.vietnamese', 'predominant', cert='' if pid == 'P01265' else 'probable', note=VN)
add('P01134', 'religion', 'rel.mahayana_buddhism', 'majority', note=lit(
    'Most people Buddhists or followers of the folk religion; Catholics about a tenth, more after the migration from the north '
    '(1954–1955)', '多数人为佛教徒或奉民间信仰；天主教徒约占十分之一，1954—1955年北方移民南下后增多'))
if D3_VIETNAM_CENSUS:
    VC = 'enwiki;enwiki_s542_demography;gso_vietnam_census'
    add('P01265', 'religion', 'rel.unaffiliated', 'predominant', 1999, None, pct='86.32', year='2019', cert='', src=VC, note=(
        'No registered religion: 80.8% at the census of 1999, 81.6% in 2009 and 86.3% in 2019; the census counts adherents of the '
        'registered religions only, and most of the rest keep the cult of ancestors and the folk religion',
        '无登记宗教：1999年人口普查占80.8%，2009年占81.6%，2019年占86.3%；人口普查只计登记宗教的信徒，其余多数仍奉祖先崇拜与民间信仰'))
    add('P01265', 'religion', 'rel.catholicism', 'small', 1999, None, pct='6.10', year='2019', cert='', src=VC, note=(
        'Catholics, 6.6% at the census of 2009 and 6.1% in 2019', '天主教徒，2009年人口普查占6.6%，2019年占6.1%'))
    add('P01265', 'religion', 'rel.mahayana_buddhism', 'small', 1999, 2014, ep='circa', pct='7.9', year='2009', cert='', src=VC, note=(
        'Registered Buddhists, 7.9% at the census of 2009 (4.8% in 2019)', '登记佛教徒，2009年人口普查占7.9%（2019年占4.8%）'))
add('P01128', 'language', 'lang.burmese', 'majority', note=lit(
    'Burmese, the first language of the Bamar (about two thirds); the census of 2014 did not publish ethnicity or language',
    '缅甸语，缅族（约三分之二）的母语；2014年人口普查未公布民族与语言数据'))
add('P01128', 'language', 'lang.shan', 'small', note=lit('Shan, about 6–9%', '掸语，约占6%—9%'))
add('P01258', 'language', 'lang.lao', 'majority', note=lit(
    'Lao, the first language of the Lao (53.2% at the census of 2015) and of some neighbouring Tai peoples', '老挝语，佬族（2015年人口普查占53.2%）及部分邻近傣泰民族的母语'))
add('P01337', 'language', 'lang.khmer', 'predominant', cert='', note=('Khmer, the first language of over nine tenths', '高棉语，九成以上人口的母语'))
add('P01337', 'religion', 'rel.theravada_buddhism', 'predominant', pct='97.1', year='2019', cert='', note=(
    'Buddhists, 97.1% at the census of 2019', '佛教徒，2019年人口普查占97.1%'))
add('P01345', 'language', 'lang.tetum', 'major', note=lit(
    'Tetum (Tetun Prasa and Tetun Terik), the first language of about a third; Mambai, Makasae and other languages the rest',
    '德顿语（德顿普拉萨语与德顿特里克语），约三分之一人口的母语；曼拜语、马卡赛语等为其余'))
ID = 'enwiki;enwiki_s542_demography;bps_indonesia_census'
add('P01141', 'language', 'lang.javanese', 'major', src=ID, note=lit(
    'Javanese, used at home by 31.8% at the census of 2010 (about two fifths in the 1930s)', '爪哇语，2010年人口普查在家使用者占31.8%（1930年代约五分之二）'))
add('P01141', 'language', 'lang.sundanese', 'minor', src=ID, note=lit(
    'Sundanese of West Java, about 15% (census of 2010)', '西爪哇的巽他语，约占15%（2010年人口普查）'))
PH = 'enwiki;enwiki_s542_demography;psa_philippines_census'
add('P01121', 'ethnic_group', 'eth.tagalog', 'major', pct='28.1', year='2000', cert='', src=PH, note=(
    'Tagalogs, 28.1% at the census of 2000 (the only one to ask ethnicity); about 26% in recent estimates',
    '他加禄人，2000年人口普查（唯一询问民族的普查）占28.1%；近年估计约26%'))
add('P01121', 'ethnic_group', 'eth.visayan', 'major', pct='31.6', year='2000', cert='', src=PH, note=(
    'Visayans (Cebuano, Hiligaynon, Waray and others), 31.6% at the census of 2000', '米沙鄢人（宿务人、希利盖农人、瓦赖人等），2000年人口普查占31.6%'))
add('P01121', 'language', 'lang.tagalog', 'major', src=PH, note=lit(
    'Tagalog, the first language of about a quarter at independence and of more since, through migration to Manila',
    '他加禄语，独立时约四分之一人口的母语，此后因向马尼拉迁移而增多'))
add('P01121', 'language', 'lang.cebuano', 'major', src=PH, note=lit(
    'Cebuano of the central and southern islands, about a fifth', '中部与南部诸岛的宿务语，约占五分之一'))
MY = 'enwiki;enwiki_s542_demography;dosm_malaysia'
add('P01196', 'ethnic_group', 'eth.malay', 'major', None, 2000, ep='circa', src=MY, note=(
    'Malays, 49.8% of Malaya at the census of 1957 and just under half of Malaysia to the 1990s; the other Bumiputera of Sabah '
    'and Sarawak (no single people) about a tenth', '马来人，1957年人口普查占马来亚的49.8%，至1990年代占马来西亚略低于一半；沙巴与砂拉越的其他土著（无单一民族）约占一成'))
add('P01196', 'ethnic_group', 'eth.malay', 'majority', 2000, None, sp='circa', src=MY, note=(
    'Malays, about half of the population at the census of 2010 and a larger share of the citizens since', '马来人，2010年人口普查约占一半，此后在公民中占比更大'))
add('P01196', 'ethnic_group', 'eth.han', 'major', src=MY, cert='', pct='22.5', year='2021', note=(
    'Chinese, 37.2% of Malaya in 1957, 23.2% in 2010 and 22.5% of citizens in 2021', '华人，1957年占马来亚的37.2%，2010年占23.2%，2021年占公民的22.5%'))
add('P01196', 'ethnic_group', 'eth.indian', 'minor', None, 1965, src=MY, note=(
    'Indians (most of them Tamils), 11.3% of Malaya at the census of 1957', '印度裔（多为泰米尔人），1957年人口普查占马来亚的11.3%'))
add('P01196', 'ethnic_group', 'eth.indian', 'small', 1965, None, pct='6.8', year='2021', cert='', src=MY, note=(
    'Indians, 9.0% at the census of 1970, 7.0% in 2010 and 6.8% of citizens in 2021', '印度裔，1970年人口普查占9.0%，2010年占7.0%，2021年占公民的6.8%'))
add('P01196', 'language', 'lang.malay', 'major', None, 2000, ep='circa', src=MY, note=lit(
    'Malay, the first language of the Malays and of some other Bumiputera', '马来语，马来人及部分其他土著的母语'))
add('P01196', 'language', 'lang.malay', 'majority', 2000, None, sp='circa', src=MY, note=lit(
    'Malay, the first language of the Malays (about half) and of some other Bumiputera', '马来语，马来人（约一半）及部分其他土著的母语'))
add('P01196', 'language', 'lang.chinese', 'major', src=MY, note=lit(
    'Chinese varieties (Hokkien, Cantonese, Hakka, Mandarin), the first languages of the Chinese', '汉语诸方言（闽南语、粤语、客家语、普通话），华人的母语'))
add('P01196', 'language', 'lang.tamil', 'small', src=MY, note=lit('Tamil, the first language of most Indians', '泰米尔语，多数印度裔的母语'))
add('P01196', 'religion', 'rel.sunni_islam', 'majority', pct='63.5', year='2020', cert='', src=MY, note=(
    'Muslims, about half of Malaya in 1957, 58.6% at the census of 1991 and 63.5% in 2020', '穆斯林，1957年约占马来亚的一半，1991年人口普查占58.6%，2020年占63.5%'))
add('P01196', 'religion', 'rel.buddhism', 'minor', 1980, None, sp='circa', pct='18.7', year='2020', cert='', src=MY, note=(
    'Buddhists (with the Chinese folk religion counted under it), 18.7% at the census of 2020', '佛教徒（中国民间信仰计入其中），2020年人口普查占18.7%'))
add('P01196', 'religion', 'rel.christianity', 'small', 1980, None, sp='circa', pct='9.1', year='2020', cert='', src=MY, note=(
    'Christians, most of them in Sabah and Sarawak, 9.1% at the census of 2020', '基督徒，多在沙巴与砂拉越，2020年人口普查占9.1%'))
add('P01196', 'religion', 'rel.hinduism', 'small', pct='6.1', year='2020', cert='', src=MY, note=(
    'Hindus, the Tamils, 6.1% at the census of 2020', '印度教徒，即泰米尔人，2020年人口普查占6.1%'))
SG = 'enwiki;enwiki_s542_demography;singstat_census'
HOME = ('the language most frequently spoken at home (residents)', '家中最常用语言（居民）')
add('P01207', 'language', 'lang.english', 'minor', 1990, 1995, ep='circa', pct='18.8', year='1990', cert='', src=SG, note=(
    f'English, 18.8% in 1990; {HOME[0]}; measured from the census of 1990', f'英语，1990年占18.8%；{HOME[1]}；自1990年人口普查起有测量'))
add('P01207', 'language', 'lang.english', 'major', 1995, 2021, sp='circa', ep='circa', pct='48.3', year='2020', cert='', src=SG, note=(
    f'English, 23.0% in 2000, 32.3% in 2010 and 48.3% in 2020; {HOME[0]}', f'英语，2000年占23.0%，2010年占32.3%，2020年占48.3%；{HOME[1]}'))
add('P01207', 'language', 'lang.english', 'majority', 2021, None, sp='circa', pct='58.1', year='2025', cert='', src=SG, note=(
    f'English, 58.1% in the General Household Survey of 2025; {HOME[0]}', f'英语，2025年住户调查占58.1%；{HOME[1]}'))
add('P01207', 'language', 'lang.mandarin', 'major', 1990, None, pct='26.6', year='2025', cert='', src=SG, note=(
    f'Mandarin, 23.7% in 1990, 35.0–35.6% in 2000–2010 and 26.6% in 2025; {HOME[0]}', f'华语，1990年占23.7%，2000—2010年占35.0%—35.6%，2025年占26.6%；{HOME[1]}'))
add('P01207', 'language', 'lang.chinese', 'major', 1990, 2005, ep='circa', pct='23.8', year='2000', cert='', src=SG, note=(
    f'Chinese varieties other than Mandarin (Hokkien, Teochew, Cantonese …), 39.6% in 1990 and 23.8% in 2000; {HOME[0]}',
    f'华语以外的汉语方言（闽南语、潮州话、粤语等），1990年占39.6%，2000年占23.8%；{HOME[1]}'))
add('P01207', 'language', 'lang.chinese', 'minor', 2005, 2017, sp='circa', ep='circa', pct='14.3', year='2010', cert='', src=SG, note=(
    f'Chinese varieties other than Mandarin, 14.3% in 2010 and 12.2% in 2015; {HOME[0]}', f'华语以外的汉语方言，2010年占14.3%，2015年占12.2%；{HOME[1]}'))
add('P01207', 'language', 'lang.chinese', 'small', 2017, 2024, sp='circa', ep='circa', pct='8.7', year='2020', cert='', src=SG, note=(
    f'Chinese varieties other than Mandarin, 8.7% in 2020 (4.9% in 2025); {HOME[0]}', f'华语以外的汉语方言，2020年占8.7%（2025年占4.9%）；{HOME[1]}'))
add('P01207', 'language', 'lang.malay', 'minor', 1990, 2017, ep='circa', pct='14.1', year='2000', cert='', src=SG, note=(
    f'Malay, 14.3% in 1990, 14.1% in 2000 and 10.7% in 2015; {HOME[0]}', f'马来语，1990年占14.3%，2000年占14.1%，2015年占10.7%；{HOME[1]}'))
add('P01207', 'language', 'lang.malay', 'small', 2017, None, sp='circa', pct='7.0', year='2025', cert='', src=SG, note=(
    f'Malay, 9.2% in 2020 and 7.0% in 2025; {HOME[0]}', f'马来语，2020年占9.2%，2025年占7.0%；{HOME[1]}'))
BN = 'enwiki;enwiki_s542_demography;deps_brunei_census'
add('P01286', 'ethnic_group', 'eth.malay', 'majority', pct='67.4', year='2021', cert='', src=BN, note=(
    'Malays (with the Kedayan, Tutong and other groups the census counts as Malay), 65.2% at the census of 1981 and 67.4% in 2021',
    '马来人（含人口普查归入马来人的克达岩人、都东人等），1981年人口普查占65.2%，2021年占67.4%'))
add('P01286', 'ethnic_group', 'eth.han', 'minor', None, 2018, ep='circa', pct='11.1', year='2001', cert='', src=BN, note=(
    'Chinese, 20.5% at the census of 1981, 15.6% in 1991 and 10.3% in 2011', '华人，1981年人口普查占20.5%，1991年占15.6%，2011年占10.3%'))
add('P01286', 'ethnic_group', 'eth.han', 'small', 2018, None, sp='circa', pct='9.6', year='2021', cert='', src=BN, note=(
    'Chinese, 9.6% at the census of 2021', '华人，2021年人口普查占9.6%'))
add('P01286', 'language', 'lang.malay', 'majority', src=BN, note=lit('Malay (Brunei Malay), the first language of the Malays', '马来语（文莱马来语），马来人的母语'))
add('P01286', 'religion', 'rel.sunni_islam', 'majority', note=lit(
    'Muslims, about four fifths (nearly 79% in 2011), with Buddhists and Christians each under a tenth', '穆斯林约占五分之四（2011年近79%），佛教徒与基督徒各不足一成'))

# =============================================================== North Africa
EG = lit('Egyptians, Arabic-speaking (the Copts included)', '埃及人，操阿拉伯语（科普特人计入其中）')
add('P00924', 'ethnic_group', 'eth.arab', 'predominant', None, 1821, note=EG)
add('P00924', 'ethnic_group', 'eth.arab', 'majority', 1821, None, note=lit(
    'Arabic-speaking Egyptians and the Arab tribes of the Sudan after its conquest (1820–1821); the Nubians, Beja, Fur, Nuba and '
    'the peoples of the south the rest', '操阿拉伯语的埃及人及征服苏丹（1820—1821年）后的阿拉伯部落；努比亚人、贝贾人、富尔人、努巴人及南方诸族为其余'))
add('P00924', 'language', 'lang.arabic', 'predominant', None, 1821, note=lit('Spoken Arabic (Egyptian Arabic)', '阿拉伯语口语（埃及阿拉伯语）'))
add('P00924', 'language', 'lang.arabic', 'majority', 1821, None, note=lit(
    'Spoken Arabic of Egypt and the northern Sudan; the Sudan held about two fifths of the people by the 1870s', '埃及与苏丹北部的阿拉伯语口语；至1870年代苏丹约占人口的五分之二'))
add('P00924', 'religion', 'rel.sunni_islam', 'predominant', None, 1821, note=lit(
    'Sunni Muslims, about nine tenths of Egypt; the Copts the rest', '逊尼派穆斯林，约占埃及人口九成；其余为科普特人'))
add('P00924', 'religion', 'rel.sunni_islam', 'majority', 1821, None, note=lit(
    'Sunni Muslims, about four fifths after the conquest of the Sudan, whose south and Nuba hills were not Muslim', '征服苏丹后逊尼派穆斯林约占五分之四，苏丹南部与努巴山区非穆斯林'))
EGC = ('Muslims 91% and Christians 8.3% at the census of 1927 (7.9% in 1947), most of them Coptic Orthodox',
       '1927年人口普查穆斯林占91%，基督徒占8.3%（1947年占7.9%），多为科普特正教徒')
add('P01086', 'ethnic_group', 'eth.arab', 'predominant', note=EG)
for pid in ('P01086', 'P01144', 'P01156'):
    add(pid, 'language', 'lang.arabic', 'predominant', cert='', note=('Spoken Arabic (Egyptian and Sa\'idi Arabic)', '阿拉伯语口语（埃及阿拉伯语与上埃及阿拉伯语）'))
    add(pid, 'religion', 'rel.sunni_islam', 'predominant', cert='' if pid == 'P01086' else 'probable', note=(
        'Sunni Muslims, about nine tenths; ' + EGC[0], '逊尼派穆斯林，约占九成；' + EGC[1]))
add('P01086', 'religion', 'rel.oriental_orthodoxy', 'small', cert='', pct='8.3', year='1927', note=('Coptic Orthodox Christians; ' + EGC[0], '科普特正教徒；' + EGC[1]))
add('P01144', 'religion', 'rel.oriental_orthodoxy', 'small', note=lit('Coptic Orthodox Christians, about 7–8%', '科普特正教徒，约占7%—8%'))
add('P01156', 'religion', 'rel.oriental_orthodoxy', 'small', note=lit(
    'Coptic Orthodox Christians: 5.9% at the census of 1986 (the last to publish religion); estimates of 5–10% since',
    '科普特正教徒：1986年人口普查（最后一次公布宗教）占5.9%；此后估计为5%—10%'))
SD = 'enwiki;enwiki_s542_demography;sudan_census_1956'
add('P01149', 'ethnic_group', 'eth.arab', 'major', None, 2011, src=SD, note=(
    'Arabs, 39% at the census of 1955/56; the southern peoples 30%, the western peoples 13%, the Beja and the Nuba 6% each',
    '阿拉伯人，1955/56年人口普查占39%；南方诸族30%，西部诸族13%，贝贾人与努巴人各6%'))
add('P01149', 'ethnic_group', 'eth.nuba', 'small', None, 2011, src=SD, note=('Nuba, 6% at the census of 1955/56', '努巴人，1955/56年人口普查占6%'))
add('P01149', 'ethnic_group', 'eth.arab', 'majority', 2011, None, src=SD, note=lit(
    'Arabs, estimated at half to seven tenths after the secession of South Sudan', '南苏丹分离后阿拉伯人估计占一半至七成'))
add('P01149', 'language', 'lang.arabic', 'majority', note=lit(
    'Spoken Arabic (Sudanese Arabic), the first language of about half at independence and of more after 2011', '阿拉伯语口语（苏丹阿拉伯语），独立时约一半人口的母语，2011年后占比更大'))
add('P01149', 'religion', 'rel.sunni_islam', 'majority', None, 2011, note=lit(
    'Sunni Muslims of the north, about seven tenths before the secession of the south', '北方的逊尼派穆斯林，南方分离前约占七成'))
add('P01149', 'religion', 'rel.african_traditional', 'minor', None, 1990, ep='circa', note=lit(
    'Traditional religions of the southern peoples', '南方诸族的传统宗教'))
add('P01149', 'religion', 'rel.african_traditional', 'small', 1990, 2011, sp='circa', note=lit(
    'Traditional religions, smaller as the south turned Christian during the civil wars', '传统宗教，内战期间南方转信基督教后比例下降'))
add('P01149', 'religion', 'rel.christianity', 'small', None, 1990, ep='circa', note=lit('Christians of the south', '南方的基督徒'))
add('P01149', 'religion', 'rel.christianity', 'minor', 1990, 2011, sp='circa', note=lit(
    'Christians of the south, the larger part of it by the 2000s', '南方的基督徒，至2000年代占南方人口的较大部分'))
add('P01149', 'religion', 'rel.sunni_islam', 'predominant', 2011, None, note=lit(
    'Sunni Muslims, about 97% after the secession of South Sudan', '南苏丹分离后逊尼派穆斯林约占97%'))
add('P02259', 'religion', 'rel.sunni_islam', 'predominant', note=lit(
    'Sunni Muslims, almost the whole population of Darfur and western Kordofan', '逊尼派穆斯林，几乎为达尔富尔与西科尔多凡的全部人口'))
MA = 'enwiki;enwiki_s542_demography;hcp_morocco_census'
add('P01151', 'ethnic_group', 'eth.arab', 'majority', src=MA, note=lit(
    'Arabic-speaking Moroccans (no census of ethnicity; the language census as the measure)', '操阿拉伯语的摩洛哥人（无民族普查，以语言普查为参照）'))
add('P01151', 'ethnic_group', 'eth.berber', 'major', None, 2010, ep='circa', src=MA, note=lit(
    'Berber-speaking Moroccans (Shilha, Central Atlas Tamazight, Riffians), about a third at independence; no named people is '
    'counted apart, so the grouping is kept', '操柏柏尔语的摩洛哥人（希尔哈人、中阿特拉斯塔马齐格特人、里夫人），独立时约占三分之一；未分别统计具名民族，故保留分组'))
add('P01151', 'ethnic_group', 'eth.berber', 'minor', 2010, None, sp='circa', src=MA, note=(
    'Berber-speaking Moroccans: 18.9% with an Amazigh mother tongue at the census of 2024 (24.8% speaking it)',
    '操柏柏尔语的摩洛哥人：2024年人口普查以阿马齐格语为母语者占18.9%（能说者24.8%）'))
add('P01151', 'language', 'lang.arabic', 'majority', None, 2020, ep='circa', src=MA, note=lit(
    'Spoken Arabic (Darija and Hassaniya), the first language of about two thirds at independence', '阿拉伯语口语（达里贾与哈桑尼亚语），独立时约三分之二人口的母语'))
add('P01151', 'language', 'lang.arabic', 'predominant', 2020, None, sp='circa', pct='80.6', year='2024', cert='', src=MA, note=(
    'Arabic, the mother tongue of 80.6% at the census of 2024', '阿拉伯语，2024年人口普查母语人口占80.6%'))
add('P01151', 'language', 'lang.berber', 'major', None, 2010, ep='circa', src=MA, note=lit(
    'Berber languages (Tashelhit, Central Atlas Tamazight, Tarifit), about a third at independence; the branch is kept as the value',
    '柏柏尔诸语言（希尔哈语、中阿特拉斯塔马齐格特语、塔里菲特语），独立时约占三分之一；以语族作取值'))
add('P01151', 'language', 'lang.berber', 'minor', 2010, None, sp='circa', pct='18.9', year='2024', cert='', src=MA, note=(
    'Berber languages, the mother tongue of 18.9% at the census of 2024; the branch is kept as the value', '柏柏尔诸语言，2024年人口普查母语人口占18.9%；以语族作取值'))
add('P01151', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=('Sunni Muslims (Maliki), nearly the whole population', '逊尼派穆斯林（马立克学派），几乎为全部人口'))
add('P01191', 'language', 'lang.arabic', 'majority', note=lit(
    'Spoken Arabic (Algerian Arabic), the first language of about three quarters to four fifths', '阿拉伯语口语（阿尔及利亚阿拉伯语），约四分之三至五分之四人口的母语'))
add('P01191', 'language', 'lang.berber', 'minor', pct='17.9', year='1966', note=(
    'Berber languages (Kabyle, Shawiya, Mozabite, Tuareg), 17.9% at the census of 1966; estimates up to a quarter since; the '
    'branch is kept as the value', '柏柏尔诸语言（卡拜尔语、沙维亚语、姆扎卜语、图阿雷格语），1966年人口普查占17.9%；此后估计至多四分之一；以语族作取值'))
add('P01191', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=('Sunni Muslims (Maliki), nearly the whole population', '逊尼派穆斯林（马立克学派），几乎为全部人口'))
add('P01154', 'language', 'lang.arabic', 'predominant', cert='', note=('Spoken Arabic (Tunisian Arabic); Berber speakers about 1%', '阿拉伯语口语（突尼斯阿拉伯语）；操柏柏尔语者约1%'))
add('P01154', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=('Sunni Muslims (Maliki), nearly the whole population', '逊尼派穆斯林（马立克学派），几乎为全部人口'))
add('P01356', 'language', 'lang.arabic', 'predominant', note=lit(
    'Spoken Arabic (Libyan Arabic); the Berbers of the Nafusa mountains, Zuwara and the Tuareg a smaller share',
    '阿拉伯语口语（利比亚阿拉伯语）；奈富塞山区、祖瓦拉的柏柏尔人与图阿雷格人占比较小'))
add('P01356', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=(
    'Sunni Muslims (Maliki; the Ibadis of the Nafusa mountains a small community)', '逊尼派穆斯林（马立克学派；奈富塞山区的伊巴德派为小社群）'))
add('P01264', 'language', 'lang.hassaniya', 'predominant', note=lit('Hassaniya Arabic of the Sahrawis', '撒哈拉威人的哈桑尼亚阿拉伯语'))
add('P01264', 'religion', 'rel.sunni_islam', 'predominant', cert='', note=('Sunni Muslims (Maliki), the whole population', '逊尼派穆斯林（马立克学派），全部人口'))

# =============================================================== Indo-Aryan ruling rows without a note (§7a)
RAJ = ('Grouping kept: a Rajput house; the Rajput clans are a status group, not a people in the vocabulary',
       '保留分组：拉杰普特王室；拉杰普特诸氏族为身份群体，不作为词表中的民族')
COIN = ('Grouping kept: a house known from its coins and inscriptions in the Indo-Aryan-speaking north; no people is named',
        '保留分组：仅见于北方印度-雅利安语地区钱币与铭文的王室；无具体民族可考')
GANA = ('Grouping kept: the ruling clans of a republic (gana) of the Indo-Aryan-speaking north-west; not named as a people',
        '保留分组：西北印度-雅利安语地区共和国（伽那）的统治氏族；不作为民族名称')
PLATE = ('Grouping kept: a house known from its copper-plate grants, of unknown origin; no people is named',
         '保留分组：见于铜版赐地文书的王室，出身不详；无具体民族可考')
KAL = ('Grouping kept: a Kalachuri house claiming Haihaya descent; no people is named', '保留分组：自称海哈耶后裔的迦罗朱利王室；无具体民族可考')
IA_NOTES = {
    'P00173': ('Grouping kept: the Gupta house of the middle Ganges plain, of disputed varna (Vaishya or Brahmin); no people is named',
               '保留分组：恒河中游的笈多王室，种姓归属有争议（吠舍或婆罗门）；无具体民族可考'),
    'P00228': ('Grouping kept: the Later Gupta house of Magadha and Malwa, not shown to descend from the imperial Guptas; no people is named',
               '保留分组：摩揭陀与马尔瓦的后笈多王室，与笈多帝室的世系关系未获证实；无具体民族可考'),
    'P00231': ('Grouping kept: the Pushyabhuti house of Sthanvishvara (Thanesar); no people is named', '保留分组：塔内萨尔的普西亚布蒂王室；无具体民族可考'),
    'P00244': KAL, 'P00291': KAL, 'P01712': KAL,
    'P00251': ('Grouping kept: the house of Shashanka of Gauda, of unknown origin; no people is named', '保留分组：高达的设赏迦王室，出身不详；无具体民族可考'),
    'P00269': ('Grouping kept: a Buddhist house of eastern Bengal known from its copper plates; no people is named', '保留分组：见于铜版文书的孟加拉东部佛教王室；无具体民族可考'),
    'P00305': ('Grouping kept: the Pratihara house, linked to the Gurjaras, whose origin (local or from Central Asia) is disputed; no people is named',
               '保留分组：与瞿折罗人相关的普腊蒂哈腊王室，其起源（本地或中亚）有争议；无具体民族可考'),
    'P00334': RAJ, 'P00415': RAJ, 'P01374': RAJ, 'P01375': RAJ, 'P01708': RAJ,
    'P01666': GANA, 'P01667': GANA, 'P01668': GANA, 'P01669': GANA,
    'P01670': COIN, 'P01671': COIN, 'P01672': COIN, 'P01674': COIN, 'P01675': COIN, 'P01676': COIN,
    'P01683': ('Grouping kept: the Traikutaka house of the northern Konkan, known from its copper plates; no people is named',
               '保留分组：见于铜版文书的北康坎三峰王室；无具体民族可考'),
    'P01684': ('Grouping kept: the Aulikara house of Dashapura (Mandsaur), known from its inscriptions; no people is named',
               '保留分组：见于铭文的达沙普拉（曼德索尔）奥利卡拉王室；无具体民族可考'),
    'P01685': ('Grouping kept: the Maukhari house of Kannauj; no people is named', '保留分组：曲女城的穆克里王室；无具体民族可考'),
    'P01687': ('Grouping kept: the house of Yashovarman of Kannauj, of unknown origin; no people is named', '保留分组：曲女城耶输跋摩的王室，出身不详；无具体民族可考'),
    'P01688': ('Grouping kept: the Ayudha house of Kannauj, of unknown origin; no people is named', '保留分组：曲女城的阿瑜陀王室，出身不详；无具体民族可考'),
    'P01690': ('Grouping kept: the rulers of the Takka country of the Punjab, known from Chinese and Arab reports; not named as a people',
               '保留分组：旁遮普磔迦国的统治者，见于中国与阿拉伯的记载；不作为民族名称'),
    'P01691': PLATE, 'P01692': PLATE, 'P01693': PLATE, 'P01694': PLATE, 'P01695': PLATE, 'P01696': PLATE, 'P01697': PLATE,
    'P01713': ('Grouping kept: the Yajvapala house of Narwar, of unknown origin; no people is named', '保留分组：纳尔瓦尔的亚贾瓦帕拉王室，出身不详；无具体民族可考'),
}
nnote = 0
for r in [r for r in A if r['value_id'] == 'eth.indo_aryan' and r['role'] == 'ruling' and not r['note_en']]:
    n = IA_NOTES[r['polity_id']]
    d.set_attribute(r['polity_id'], 'ethnic_group', 'eth.indo_aryan', 'ruling', r['start'], source=r['source'] or 'enwiki',
                    note_en=n[0], note_zh=n[1], reason='note for a grouping value (standards §7a)')
    nnote += 1
cnt['indo_aryan_notes'] = nnote

# =============================================================== primary rows (standards §7.5), as S541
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

# =============================================================== labels (Xuhui's website item 3): "Official" for every attribute
E = d.t['vocab/enums']


def enum(field, value, en, zh):
    for e in E:
        if (e['field'], e['value']) == (field, value):
            if (e['en'], e['zh']) != (en, zh):
                d._note('set_enum', f'{field}.{value}', f'vocab/enums: {e["en"]} / {e["zh"]} -> {en} / {zh} (standards v1.84 §7.2)', '')
                e['en'], e['zh'] = en, zh
            return
    raise SystemExit(f'enum {field}.{value} not found')


enum('attribute_role_language', 'official', 'Official', '官方')
enum('attribute_role_language', 'liturgical', 'Liturgical', '礼拜用语')
d._touch('vocab/enums')

print(f'{SES}: rows {dict(cnt)}; primary set {len(changed_primary)}; skipped {len(skipped)}')
for c in changed_primary:
    print('  primary', c)
for s in skipped:
    print('  skipped', s)


# =============================================================== standards v1.84 (§7.2 display) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


ST = 'docs/standards.md'
edit(ST, 'Display: the two rows answer *what language the government used* and *what the people spoke* ("Official language" / 官方语言; '
         'shading "first language of the population" / 母语人口占比)',
     'Display (v1.84): the two rows answer *what language the government used* and *what the people spoke*; the status bar is '
     'labelled "Official" / 官方 as on the other attributes, and the lanes carry no caption')
edit(ST, "**Status:** **v1.83** (amendments to frozen v1.0) · 2026-12-16", "**Status:** **v1.84** (amendments to frozen v1.0) · 2026-12-16")
edit(ST, "Latest: **v1.83 (S541, Xuhui; S541 D1 a, D3 a)**",
     "Latest: **v1.84 (S542, Xuhui)** §7.2 display: the language status label \"Official\" / 官方 as on the other attributes; the "
     "Profile lanes without captions. Before: **v1.83 (S541, Xuhui; S541 D1 a, D3 a)**")
SH = 'docs/standards-history.md'
with open(SH, encoding='utf-8', newline='') as f:
    h = f.read()
anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.83 (S541'))
edit(SH, anchor, anchor + "\n→ **v1.84 (S542, Xuhui's website items 2 and 3)** §7.2 display: the status bar of a language reads "
     "\"Official\" / 官方 (was \"Official language\" / 官方语言) and \"Liturgical\", as on religions; the Profile lanes lose their captions "
     "(\"Bar: official or liturgical language; shading: …\")")
edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.83', '4.7'",
     "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.84', '4.7'")
if not DRY:
    d.save()
