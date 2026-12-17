"""S543 - P11-4b: Tier A prevalence fill, block 2 part 2 (West Asia; S538 D4 a, S542 D7 a).

The 39 Tier A polities of reg.west_asia (90 axis gaps) and the 19 West Asian spoken-Arabic rows of S539's fill worklist
(notes/review/s539/fill_worklist.csv; the People's Democratic Republic of Yemen is not Tier A but its row is written here).
Rules as S541/S542 (standards §7.1): one row per band, a new row only where a value crosses a band, the crossing dated
`circa` between measurements; census and survey figures in share_pct/share_year; bands from narrative literature `probable`;
rows cut to the polity's spans.

Choices (the D numbers of the report; switches below):
  D1  Gulf states: the bands measure all residents, foreign nationals included (standards §7.1 as amended, v1.85), from the
      date a measurement supports them (Kuwait 1961, Bahrain 1971, Oman and Saudi Arabia throughout, Qatar and the UAE from
      c. 2005); Islam as the parent value where the census does not split Sunnis and Shias.
  D2  Fixes and second groups on axes already filled: Syria's and Israel's religion rows (a status-style note on a prevalence
      row with the wrong band), Georgia's and Abkhazia's ethnic rows split at the census crossings, Abkhazia's Georgians,
      Armenians and Russians, Iran's Azerbaijanis and Kurds.
  D3  Ancient empires and the early caliphates: religion from Bulliet's conversion curve for the caliphates; the ethnic and
      language axes of the Achaemenid, Seleucid and Sasanian empires and of the caliphates, and the religion of the
      Achaemenid and Seleucid empires, left unassessed (no group reaches a band on the sources).
  D4  Buyids, Seljuks, Ilkhanate: the Iranian grouping and branch values (standards §7a) and Sunni Islam *majority*.
  D5  Left unassessed: the Ottoman Empire's ethnic group and language, and its religion before the tax registers of c. 1520;
      Qajar Iran's ethnic group and language; Qatar and the UAE before c. 2005.
Run from the repo root:  python changes/S543_P11_fill_block2b.py [--dry]
"""
import sys, collections
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S543'
DRY = '--dry' in sys.argv
D1_RESIDENTS = True
D2_CONSISTENCY = True
D4_IRANIAN_GROUPING = True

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
    ('enwiki_s543_demography', 'English Wikipedia: "Demographics of Kuwait", "Religion in Kuwait", "Demographics of Oman", '
     '"Religion in Oman", "Demographics of Saudi Arabia", "Religion in Saudi Arabia", "Demographics of Bahrain", "Religion in '
     'Bahrain", "Demographics of Qatar", "Religion in Qatar", "Demographics of the United Arab Emirates", "Religion in the United '
     'Arab Emirates", "Languages of Turkey", "Languages of Iran", "Religion in Iran", "Religion in Iraq", "Religion in Syria", '
     '"Religion in Jordan", "Demographics of Israel", "Languages of Israel", "Religion in Cyprus", "Demographics of Cyprus", '
     '"Religion in Northern Cyprus", "Religion in Yemen", "Demographics of Georgia (country)", "Demographics of Azerbaijan", '
     '"Demographics of Abkhazia", "Demographics of the Ottoman Empire", "Spread of Islam", "Islamization of Iran", "Islam by '
     'country" (census tables and survey figures with their references)', 'https://en.wikipedia.org/wiki/Demographics_of_Kuwait',
     '2026-12-16', 'Read through the MediaWiki pages; the census figures quoted in the notes come from these tables'),
    ('pew_2025_landscape', 'Pew Research Center, "How the Global Religious Landscape Changed From 2010 to 2020" (9 June 2025), '
     'country estimates for 2020', 'https://www.pewresearch.org/religion/2025/06/09/how-the-global-religious-landscape-changed-from-2010-to-2020/',
     '2026-12-16', 'Read through enwiki "Religions by country" (the 2020 table)'),
    ('us_irf_reports', 'United States Department of State, International Religious Freedom Reports 2021-2024 (Oman, Saudi Arabia, '
     'United Arab Emirates, Yemen, Northern Cyprus), and USCIRF country factsheet Qatar 2022', 'https://www.state.gov/international-religious-freedom-reports/',
     '2026-12-16', 'Read through the enwiki "Religion in …" articles; the shares are the reports\' estimates'),
    ('kuwait_paci_census', 'Public Authority for Civil Information and Central Statistical Bureau, Kuwait: population by '
     'nationality group and religion (31 December 2020) and the census of 2021', 'https://www.csb.gov.kw/', '2026-12-16',
     'Read through enwiki "Demographics of Kuwait" and "Religion in Kuwait"'),
    ('bahrain_census', 'Information and eGovernment Authority, Bahrain: censuses of 1941-2020 (Bahraini and non-Bahraini) and the '
     'religion table of 2010', 'https://www.data.gov.bh/', '2026-12-16', 'Read through enwiki "Demographics of Bahrain" and "Religion in Bahrain"'),
    ('ncsi_oman', 'National Centre for Statistics and Information, Oman: censuses of 1993, 2003, 2010 and 2020 and the population '
     'registers (Omani and expatriate)', 'https://www.ncsi.gov.om/', '2026-12-16', 'Read through enwiki "Demographics of Oman"'),
    ('turkstat_census_language', 'State Institute of Statistics (TurkStat), Turkey: censuses of 1927-1965, mother tongue',
     'https://www.tuik.gov.tr/', '2026-12-16', 'Read through enwiki "Languages of Turkey"; 1965 is the last census to publish languages'),
    ('konda_2006', 'KONDA Research and Consultancy, "Biz Kimiz? Toplumsal Yapı Araştırması" (Who are we? Social structure '
     'survey), 2006: mother tongues', '', '2026-12-16', 'Read through enwiki "Languages of Turkey"'),
    ('cbs_israel', 'Central Bureau of Statistics, Israel: population by population group (Jews, Arabs, others), and the Social '
     'Survey 2011 (mother tongue of persons aged 20 and over)', 'https://www.cbs.gov.il/', '2026-12-16',
     'Read through enwiki "Demographics of Israel" and "Languages of Israel"'),
    ('geostat_census', 'National Statistics Office of Georgia (Geostat): censuses of 2002, 2014 and 2024 (ethnicity, mother '
     'tongue) with the Soviet census of 1989', 'https://www.geostat.ge/', '2026-12-16', 'Read through enwiki "Demographics of Georgia (country)"'),
    ('abkhazia_census', 'Censuses of Abkhazia 2003 and 2011 (ethnicity), conducted by the de facto authorities', '', '2026-12-16',
     'Read through enwiki "Demographics of Abkhazia"; Georgian sources dispute the totals'),
    ('cystat_census', 'Statistical Service of Cyprus (CYSTAT): censuses of 1960, 2011 and 2021 (ethnic community, religion)',
     'https://www.cystat.gov.cy/', '2026-12-16', 'Read through enwiki "Demographics of Cyprus" and "Religion in Cyprus"'),
    ('sci_iran', 'Statistical Centre of Iran: census of 2011 (religion) and the mother-tongue question of 1991 (49,588 mothers '
     'registering births)', 'https://www.amar.org.ir/', '2026-12-16', 'Read through enwiki "Languages of Iran" and "Religion in Iran"'),
    ('bulliet_1979', 'Richard W. Bulliet, Conversion to Islam in the Medieval Period: An Essay in Quantitative History '
     '(Harvard University Press, 1979)', '', '2026-12-16',
     'The conversion curve: under a tenth of the non-Arab subjects Muslim at the end of the Umayyad period, about two-fifths by the '
     'mid-9th century; read through enwiki "Spread of Islam" and "Islamization of Iran"'),
    ('ottoman_census_1906', 'Ottoman general census of 1905-1906 (Istatistik-i Umumi Idaresi), as tabulated by Kemal H. Karpat, '
     'Ottoman Population 1830-1914 (University of Wisconsin Press, 1985)', '', '2026-12-16',
     'Read through enwiki "Demographics of the Ottoman Empire" (millet shares of 1906)'),
    ('barkan_1957', 'Ömer Lütfi Barkan, "Essai sur les données statistiques des registres de recensement dans l\'Empire ottoman '
     'aux XVe et XVIe siècles", Journal of the Economic and Social History of the Orient 1 (1957)', '', '2026-12-16',
     'The tax registers of 1520-1535: Rumelia mostly Christian, Anatolia almost wholly Muslim (not re-read this session)'),
]
for sid, cit, url, acc, note in SRC:
    d.add_source(sid, cit, url, acc, note)
d.add_term('languages', id='lang.mingrelian', en='Mingrelian', zh='明格列尔语', parent='lang.zan', note_en='', note_zh='',
           level='language', iso639_3='xmf', glottocode='ming1252', wikidata='Q13359', source='enwiki_s543_demography')
cnt['terms'] += 1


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
W = 'enwiki;enwiki_s543_demography'
S = lambda *k: ';'.join(('enwiki', 'enwiki_s543_demography') + k)

# =============================================================== Arabian Peninsula and the Gulf (D1: all residents)
# --- Kuwait (1752-1899, 1961-)
add('P00888', 'ethnic_group', 'eth.arab', 'predominant', 1752, 1899, src=W, note=lit(
    'Arabs of the Bani Utbah town and its hinterland, with Persian, Hasawi and Bahraini families among them',
    '乌特巴部族的城镇及其腹地的阿拉伯人，其中有波斯、哈萨与巴林出身的家族'))
add('P00888', 'language', 'lang.arabic', 'predominant', 1752, 1899, src=W, note=lit('Gulf Arabic, the spoken language of the town',
                                                                                    '海湾阿拉伯语，城镇的口语'))
add('P00888', 'religion', 'rel.islam', 'predominant', 1752, 1899, src=W, note=lit(
    'Muslims, Sunni for the most part, with Shia families of Persian, Hasawi and Bahraini origin',
    '穆斯林，大多为逊尼派，另有波斯、哈萨与巴林出身的什叶派家族'))
if D1_RESIDENTS:
    add('P00888', 'ethnic_group', 'eth.arab', 'majority', 1961, None, pct=61.5, year=2021, cert='', src=S('kuwait_paci_census'), note=(
        'Kuwaitis and other Arab nationals, 61.5% of the residents at the census of 2021 (Kuwaitis between about 28% and 42% '
        'since 1975; Palestinians, Egyptians, Syrians and others the rest)',
        '科威特人与其他阿拉伯国籍居民，2021年人口普查占居民的61.5%（1975年以来科威特人约占28%—42%，其余为巴勒斯坦人、埃及人、叙利亚人等）'))
    add('P00888', 'ethnic_group', 'eth.indian', 'minor', 2005, 2014, sp='circa', ep='circa', src=S('kuwait_paci_census'), note=lit(
        'Indian nationals, the largest foreign community, about a tenth from the 2000s', '印度国籍居民，最大的外侨群体，21世纪初起约占十分之一'))
    add('P00888', 'ethnic_group', 'eth.indian', 'major', 2014, None, sp='circa', pct=24.04, year=2020, cert='', src=S('kuwait_paci_census'), note=(
        'Indian nationals, about 1.15 million (24.0%) in 2020', '印度国籍居民，2020年约115万人（24.0%）'))
    add('P00888', 'language', 'lang.arabic', 'majority', 1961, None, src=S('kuwait_paci_census'), note=lit(
        'Arabic, the first language of the Kuwaitis and the Arab nationals (61.5% of the residents in 2021); Gulf Pidgin Arabic the '
        'common tongue of the Asian workers', '阿拉伯语，科威特人与阿拉伯国籍居民的母语（2021年占居民的61.5%）；亚洲劳工的通用语为海湾洋泾浜阿拉伯语'))
    add('P00888', 'religion', 'rel.islam', 'predominant', 1961, 1995, ep='circa', src=S('kuwait_paci_census'), note=lit(
        'Muslims, nearly all the residents before the growth of the Asian workforce in the 1990s; about seven-tenths of the Muslim '
        'citizens are Sunni, the rest Shia', '穆斯林，1990年代亚洲劳工增加之前几乎为全体居民；穆斯林公民约七成为逊尼派，其余为什叶派'))
    add('P00888', 'religion', 'rel.islam', 'majority', 1995, None, sp='circa', pct=74.57, year=2020, cert='', src=S('kuwait_paci_census'), note=(
        'Muslims, 74.6% of the residents (31 December 2020): the Kuwaitis almost all, 94% of the other Arabs, 43% of the Asians; the '
        'census does not divide Sunnis and Shias', '穆斯林，占居民的74.6%（2020年12月31日）：科威特人几乎全部、其他阿拉伯人的94%、亚洲人的43%；人口统计不区分逊尼派与什叶派'))
    add('P00888', 'religion', 'rel.christianity', 'minor', 1995, None, sp='circa', pct=17.93, year=2020, cert='', src=S('kuwait_paci_census'), note=(
        'Christians, 17.9% of the residents in 2020, nearly all foreign nationals', '基督徒，2020年占居民的17.9%，几乎全为外籍居民'))
    add('P00888', 'religion', 'rel.hinduism', 'small', 2005, None, sp='circa', src=S('kuwait_paci_census'), note=lit(
        'Hindus, about 300,000 Indian nationals; "other religions" were 7.5% of the residents in 2020',
        '印度教徒，约30万印度国籍居民；2020年“其他宗教”占居民的7.5%'))

# --- Bahrain (1971-)
if D1_RESIDENTS:
    add('P01235', 'ethnic_group', 'eth.arab', 'majority', pct=53.2, year=2020, cert='', src=S('bahrain_census'), note=(
        'Bahrainis (47.4%) and other Arab nationals (5.8%) at the census of 2020; the Bahrainis were 82.5% of the people in 1971, '
        'most of them Arabs (Baharna, tribal and Huwala Arabs) beside the Ajam of Iranian descent',
        '2020年人口普查中的巴林人（47.4%）与其他阿拉伯国籍居民（5.8%）；1971年巴林人占82.5%，多为阿拉伯人（巴哈尔纳人、部落阿拉伯人与胡瓦拉人），另有伊朗裔的阿贾姆人'))
    add('P01235', 'ethnic_group', 'eth.indian', 'major', 2008, None, sp='circa', pct=25, year=2015, cert='', src=S('bahrain_census'), note=(
        'Indian nationals, about 350,000 (25%) in 2015, after the foreign share passed half at the census of 2010',
        '印度国籍居民，2015年约35万人（25%）；2010年人口普查时外籍居民已过半'))
    add('P01235', 'ethnic_group', 'eth.bengali', 'small', 2008, None, sp='circa', pct=7.88, year=2015, cert='', src=S('bahrain_census'), note=(
        'Bangladeshi nationals, about 110,000 (7.9%) in 2015', '孟加拉国国籍居民，2015年约11万人（7.9%）'))
    add('P01235', 'language', 'lang.arabic', 'majority', src=S('bahrain_census'), note=lit(
        'Arabic (Bahrani and Gulf Arabic), the first language of the Bahrainis and the Arab nationals (53.2% in 2020)',
        '阿拉伯语（巴林方言与海湾阿拉伯语），巴林人与阿拉伯国籍居民的母语（2020年占53.2%）'))
    add('P01235', 'religion', 'rel.islam', 'predominant', 1971, 2005, ep='circa', src=S('bahrain_census'), note=lit(
        'Muslims, nearly all the residents while the Bahrainis were over two-thirds; the citizens about evenly Shia and Sunni (52% '
        'Shia at the census of 1941)', '穆斯林，巴林人占三分之二以上时几乎为全体居民；公民中什叶派与逊尼派大致各半（1941年人口普查什叶派占52%）'))
    add('P01235', 'religion', 'rel.islam', 'majority', 2005, None, sp='circa', pct=70.2, year=2010, cert='', src=S('bahrain_census'), note=(
        'Muslims, 70.2% of the residents at the census of 2010 (99.8% of the citizens); the census does not divide Sunnis and Shias',
        '穆斯林，2010年人口普查占居民的70.2%（公民的99.8%）；人口普查不区分逊尼派与什叶派'))
    add('P01235', 'religion', 'rel.christianity', 'minor', 2005, None, sp='circa', pct=13.02, year=2020, cert='',
        src=S('pew_2025_landscape'), note=('Christians, 13.0% in 2020 (Pew estimate), nearly all foreign nationals',
                                           '基督徒，2020年占13.0%（皮尤估计），几乎全为外籍居民'))
    add('P01235', 'religion', 'rel.hinduism', 'minor', 2005, None, sp='circa', pct=11.07, year=2020, cert='',
        src=S('pew_2025_landscape'), note=('Hindus, 11.1% in 2020 (Pew estimate), Indian nationals', '印度教徒，2020年占11.1%（皮尤估计），为印度国籍居民'))

# --- Qatar (1971-; assessed from c. 2005, D5)
if D1_RESIDENTS:
    add('P01238', 'ethnic_group', 'eth.arab', 'major', 2005, None, sp='circa', src=W, note=lit(
        'Qataris (about a tenth of the residents) with Egyptian (9.4%), Sudanese, Syrian, Jordanian and other Arab nationals (2018-2019 '
        'estimates)', '卡塔尔人（约占居民的十分之一）及埃及（9.4%）、苏丹、叙利亚、约旦等阿拉伯国籍居民（2018—2019年估计）'))
    add('P01238', 'ethnic_group', 'eth.indian', 'major', 2008, None, sp='circa', pct=21.8, year=2019, cert='', src=W, note=(
        'Indian nationals, about 700,000 (21.8%) in 2019, the largest community', '印度国籍居民，2019年约70万人（21.8%），为最大群体'))
    add('P01238', 'ethnic_group', 'eth.bengali', 'minor', 2010, None, sp='circa', pct=12.5, year=2019, cert='', src=W, note=(
        'Bangladeshi nationals, about 400,000 (12.5%) in 2019', '孟加拉国国籍居民，2019年约40万人（12.5%）'))
    add('P01238', 'language', 'lang.arabic', 'major', 2005, None, sp='circa', src=W, note=lit(
        'Arabic, the first language of the Qataris and the Arab nationals; English and Hindi-Urdu the common tongues of the others',
        '阿拉伯语，卡塔尔人与阿拉伯国籍居民的母语；其他居民通用英语与印地-乌尔都语'))
    add('P01238', 'religion', 'rel.islam', 'majority', 2005, None, sp='circa', pct=65.2, year=2022, cert='', src=S('us_irf_reports'), note=(
        'Muslims, 65.2% of the residents (USCIRF, 2022), about a tenth of them Shia', '穆斯林，占居民的65.2%（美国国际宗教自由委员会，2022年），其中约十分之一为什叶派'))
    add('P01238', 'religion', 'rel.hinduism', 'minor', 2005, None, sp='circa', pct=15.9, year=2022, cert='', src=S('us_irf_reports'), note=(
        'Hindus, 15.9% (USCIRF, 2022), from India and Nepal', '印度教徒，15.9%（美国国际宗教自由委员会，2022年），来自印度与尼泊尔'))
    add('P01238', 'religion', 'rel.christianity', 'minor', 2005, None, sp='circa', pct=13.7, year=2022, cert='', src=S('us_irf_reports'), note=(
        'Christians, 13.7% (USCIRF, 2022), nearly all foreign nationals', '基督徒，13.7%（美国国际宗教自由委员会，2022年），几乎全为外籍居民'))

# --- United Arab Emirates (1971-; assessed from c. 2005, D5)
if D1_RESIDENTS:
    add('P01239', 'ethnic_group', 'eth.indian', 'major', 2005, None, sp='circa', pct=37.96, year=2024, cert='', src=W, note=(
        'Indian nationals, 38.0% of the residents in 2024 (estimate), the largest community', '印度国籍居民，2024年占居民的38.0%（估计），为最大群体'))
    add('P01239', 'ethnic_group', 'eth.arab', 'minor', 2005, None, sp='circa', src=W, note=lit(
        'Emiratis (11.5% in 2024) with Egyptian (4.2%) and other Arab nationals', '阿联酋人（2024年占11.5%）及埃及（4.2%）等阿拉伯国籍居民'))
    add('P01239', 'ethnic_group', 'eth.bengali', 'small', 2005, None, sp='circa', pct=7.38, year=2024, cert='', src=W, note=(
        'Bangladeshi nationals, 7.4% in 2024 (estimate)', '孟加拉国国籍居民，2024年占7.4%（估计）'))
    add('P01239', 'language', 'lang.arabic', 'minor', 2005, None, sp='circa', src=W, note=lit(
        'Arabic, the first language of the Emiratis and the Arab nationals; English the common tongue', '阿拉伯语，阿联酋人与阿拉伯国籍居民的母语；英语为通用语'))
    add('P01239', 'religion', 'rel.islam', 'majority', 2005, None, sp='circa', pct=75, year=2020, cert='', src=S('us_irf_reports'), note=(
        'Muslims, 75% of the residents in 2020 (Sunni 63%, Shia 7%)', '穆斯林，2020年占居民的75%（逊尼派63%，什叶派7%）'))
    add('P01239', 'religion', 'rel.christianity', 'minor', 2005, None, sp='circa', pct=13, year=2020, cert='', src=S('us_irf_reports'), note=(
        'Christians, 13% in 2020, foreign nationals', '基督徒，2020年占13%，为外籍居民'))
    add('P01239', 'religion', 'rel.hinduism', 'small', 2005, None, sp='circa', src=S('us_irf_reports', 'pew_2025_landscape'), note=lit(
        'Hindus, 6% in 2020 by the US State Department, 11.8% by Pew', '印度教徒，2020年美国国务院估计为6%，皮尤估计为11.8%'))

# --- Oman (1856-)
if D1_RESIDENTS:
    add('P01015', 'ethnic_group', 'eth.arab', 'predominant', 1856, 1980, ep='circa', src=S('ncsi_oman'), note=lit(
        'Omani Arabs, with Baloch, Swahili-speaking and Afro-Arab minorities, before the oil-era immigration',
        '阿曼阿拉伯人，另有俾路支人、说斯瓦希里语者与非裔阿拉伯人等少数群体；石油时代移民之前'))
    add('P01015', 'ethnic_group', 'eth.arab', 'majority', 1980, None, sp='circa', src=S('ncsi_oman'), note=lit(
        'Omanis (56.7% of the residents in 2024; 73.3% in 1993), mostly Arabs with many of Baloch descent, and Arab nationals',
        '阿曼人（2024年占居民的56.7%；1993年占73.3%），多为阿拉伯人，其中不少为俾路支裔，另有阿拉伯国籍居民'))
    add('P01015', 'ethnic_group', 'eth.indian', 'minor', 2010, None, sp='circa', pct=11.4, year=2014, cert='', src=S('ncsi_oman'), note=(
        'Indian nationals, 465,660 (11.4%) at the count of 2014', '印度国籍居民，2014年统计为465,660人（11.4%）'))
    add('P01015', 'language', 'lang.arabic', 'predominant', 1856, 1980, ep='circa', src=S('ncsi_oman'), note=lit(
        'Arabic (Omani, Dhofari and Shihhi Arabic), beside Balochi, Swahili and the Modern South Arabian languages of Dhofar',
        '阿拉伯语（阿曼、佐法尔与希希方言），另有俾路支语、斯瓦希里语及佐法尔的现代南阿拉伯诸语言'))
    add('P01015', 'language', 'lang.arabic', 'majority', 1980, None, sp='circa', src=S('ncsi_oman'), note=lit(
        'Arabic, the first language of most Omanis and of the Arab nationals', '阿拉伯语，大多数阿曼人与阿拉伯国籍居民的母语'))
    add('P01015', 'religion', 'rel.islam', 'predominant', pct=81.36, year=2020, cert='', src=S('pew_2025_landscape', 'us_irf_reports'), note=(
        'Muslims, 81.4% of the residents in 2020 (Pew); the citizens about half Sunni and 45% Ibadi (US State Department, 2021)',
        '穆斯林，2020年占居民的81.4%（皮尤）；公民约一半为逊尼派、45%为伊巴德派（美国国务院，2021年）'))
    add('P01015', 'religion', 'rel.hinduism', 'small', 2010, None, sp='circa', pct=9.46, year=2020, cert='', src=S('pew_2025_landscape'), note=(
        'Hindus, 9.5% in 2020 (Pew estimate), Indian nationals', '印度教徒，2020年占9.5%（皮尤估计），为印度国籍居民'))
    add('P01015', 'religion', 'rel.christianity', 'small', 2010, None, sp='circa', pct=8.14, year=2020, cert='', src=S('pew_2025_landscape'), note=(
        'Christians, 8.1% in 2020 (Pew estimate), foreign nationals', '基督徒，2020年占8.1%（皮尤估计），为外籍居民'))

# --- Saudi Arabia (1902-1915, 1927-)
if D1_RESIDENTS:
    add('P01050', 'ethnic_group', 'eth.arab', 'predominant', None, 2005, ep='circa', src=W, note=lit(
        'Arabs, nearly the whole people before the oil-era immigration, and over four-fifths while Arab nationals made up much of it',
        '阿拉伯人，石油时代移民之前几乎为全体居民；外籍居民多为阿拉伯人时仍逾五分之四'))
    add('P01050', 'ethnic_group', 'eth.arab', 'majority', 2005, None, sp='circa', src=W, note=lit(
        'Saudis (58.4% of the residents in 2024) and Arab nationals (Egyptians, Yemenis, Syrians, Sudanese)',
        '沙特人（2024年占居民的58.4%）及阿拉伯国籍居民（埃及人、也门人、叙利亚人、苏丹人）'))
    add('P01050', 'language', 'lang.arabic', 'predominant', None, 2005, ep='circa', src=W, note=lit(
        'Arabic (Najdi, Hejazi, Gulf and southern dialects)', '阿拉伯语（内志、汉志、海湾与南部方言）'))
    add('P01050', 'language', 'lang.arabic', 'majority', 2005, None, sp='circa', src=W, note=lit(
        'Arabic, the first language of the Saudis and the Arab nationals', '阿拉伯语，沙特人与阿拉伯国籍居民的母语'))
    add('P01050', 'religion', 'rel.sunni_islam', 'predominant', src=S('us_irf_reports', 'pew_2025_landscape'), note=lit(
        'Sunni Muslims: about 90% of the citizens (official statistics, 2022); Muslims 92.7% of the residents in 2020 (Pew)',
        '逊尼派穆斯林：约占公民的90%（官方统计，2022年）；2020年穆斯林占居民的92.7%（皮尤）'))
    add('P01050', 'religion', 'rel.shia_islam', 'minor', None, 1980, ep='circa', src=S('us_irf_reports'), note=lit(
        'Shia Muslims (Twelvers of al-Hasa and Qatif, Zaydis and Ismailis of Najran), about a tenth of the people',
        '什叶派穆斯林（哈萨与盖提夫的十二伊玛目派，奈季兰的栽德派与伊斯玛仪派），约占人口的十分之一'))
    add('P01050', 'religion', 'rel.shia_islam', 'small', 1980, None, sp='circa', src=S('us_irf_reports'), note=lit(
        'Shia Muslims, 10-12% of the citizens and so under a tenth of the residents', '什叶派穆斯林，占公民的10%—12%，因而不到居民的十分之一'))

# --- Yemen: Arab Republic, People's Democratic Republic, Republic
for pid, note_rel in (('P01188', ('Shafi\'i Sunnis of Tihama and the south, about three-fifths of the north', '帖哈麦与南部的沙斐仪派逊尼派，约占北也门的五分之三')),
                      ('P01303', ('Sunni Muslims (Shafi\'i), 60-65% (US State Department, 2024)', '逊尼派穆斯林（沙斐仪派），60%—65%（美国国务院，2024年）'))):
    add(pid, 'language', 'lang.arabic', 'predominant', src=W, note=lit('Arabic (the Yemeni dialects)', '阿拉伯语（也门诸方言）'))
    add(pid, 'religion', 'rel.sunni_islam', 'majority', src=S('us_irf_reports'), note=lit(*note_rel))
    add(pid, 'religion', 'rel.zaydi_islam', 'major', src=S('us_irf_reports'), note=lit(
        'Zaydi Shias of the northern highlands, 35-40% of Yemen', '北部高原的栽德派什叶派，约占也门的35%—40%'))
add('P01215', 'language', 'lang.arabic', 'predominant', src=W, note=lit(
    'Arabic (the Yemeni dialects); Mehri and Soqotri in the east', '阿拉伯语（也门诸方言）；东部另有迈赫里语与索科特拉语'))

# =============================================================== Levant, Mesopotamia, Anatolia
# --- Iraq (1958-2003, 2004-)
for pid in ('P01155', 'P01349'):
    add(pid, 'language', 'lang.arabic', 'majority', src=W, note=lit(
        'Mesopotamian Arabic, the first language of the Arabs (about 75-80%)', '美索不达米亚阿拉伯语，阿拉伯人（约75%—80%）的母语'))
    add(pid, 'language', 'lang.kurdish', 'minor', src=W, note=lit(
        'Kurdish (Sorani and Kurmanji), the first language of the Kurds (about 15-20%)', '库尔德语（索拉尼与库尔曼吉），库尔德人（约15%—20%）的母语'))
    add(pid, 'religion', 'rel.shia_islam', 'majority', src=S('cia_wfb'), note=lit(
        'Shia Muslims, about 55% (51% of the Muslims in a Pew survey of 2011); no census asks the branch',
        '什叶派穆斯林，约55%（2011年皮尤调查中占穆斯林的51%）；人口普查不问教派'))
    add(pid, 'religion', 'rel.sunni_islam', 'major', src=S('cia_wfb'), note=lit(
        'Sunni Muslims, Arabs and Kurds, about 40%', '逊尼派穆斯林，包括阿拉伯人与库尔德人，约40%'))

# --- Syria (1944-1958, 1961-2024; 2024-)
for pid in ('P01116', 'P01360'):
    add(pid, 'language', 'lang.arabic', 'predominant', src=W, note=lit(
        'Arabic (Levantine and Mesopotamian dialects)', '阿拉伯语（黎凡特与美索不达米亚方言）'))
    add(pid, 'language', 'lang.kurdish', 'small', src=W, note=lit(
        'Kurdish of the north-east; the Kurds about a tenth (2013), but many in Damascus speak only Arabic',
        '东北部的库尔德语；库尔德人约占十分之一（2013年），但大马士革的许多库尔德人只说阿拉伯语'))
if D2_CONSISTENCY:
    SYR = ('Muslims, about 87% before the civil war (Sunnis about 74%; Alawites, Ismailis and Twelvers about 13%), the Druze '
           'about 3% beside them; no state religion, Islam the religion of the head of state and Islamic jurisprudence a main '
           'source of law',
           '穆斯林，内战前约87%（逊尼派约74%；阿拉维派、伊斯玛仪派与十二伊玛目派约13%），另有约3%的德鲁兹人；无国教，伊斯兰教为'
           '国家元首的宗教，伊斯兰法学为主要法源')
    for st in ('1944', '1961'):
        setrow(row('P01116', 'religion', 'rel.islam', 'major', st), role='predominant', note_en=SYR[0] + LIT[0], note_zh=SYR[1] + LIT[1],
               source='enwiki;enwiki_s543_demography;cia_wfb', reason='band corrected: Muslims about 87%, not 20-49% (S543 D2)')
    setrow(row('P01360', 'religion', 'rel.islam', 'major'), role='predominant',
           note_en='Muslims, about nine-tenths (Pew 2020: 94%); Islam the religion of the president and Islamic jurisprudence the main '
                   'source of legislation (Constitutional Declaration, art. 3)' + LIT[0],
           note_zh='穆斯林，约十分之九（皮尤2020年：94%）；伊斯兰教为总统的宗教，伊斯兰法学为主要立法渊源（宪法宣言第3条）' + LIT[1],
           source='enwiki;enwiki_s543_demography;pew_2025_landscape', reason='band corrected (S543 D2)')
    add('P01116', 'religion', 'rel.christianity', 'minor', None, 2012, ep='circa', src=S('cia_wfb'), note=lit(
        'Christians (Greek Orthodox, Melkites, Armenians, Syriacs and others), about a tenth before the civil war',
        '基督徒（希腊正教会、默基特派、亚美尼亚人、叙利亚教会等），内战前约占十分之一'))

# --- Lebanon, Jordan, Palestine
add('P01108', 'language', 'lang.arabic', 'predominant', src=W, note=lit(
    'Lebanese Arabic; Armenian is spoken by about 4%', '黎巴嫩阿拉伯语；约4%的人口说亚美尼亚语'))
add('P01119', 'ethnic_group', 'eth.arab', 'predominant', src=W, note=lit(
    'Arabs, about 98% of the Jordanians (East Bankers and Palestinians), with Circassians, Chechens, Armenians and Kurds',
    '阿拉伯人，约占约旦人的98%（东岸人与巴勒斯坦人），另有切尔克斯人、车臣人、亚美尼亚人与库尔德人'))
add('P01119', 'language', 'lang.arabic', 'predominant', src=W, note=lit('Arabic (Levantine and Bedouin dialects)', '阿拉伯语（黎凡特与贝都因方言）'))
add('P01119', 'religion', 'rel.sunni_islam', 'predominant', src=W, note=lit(
    'Sunni Muslims; Muslims 97.2% in 2022; Christians about a fifth of Transjordan in the 1930s, 4.2% in 2005',
    '逊尼派穆斯林；2022年穆斯林占97.2%；基督徒在1930年代约占外约旦的五分之一，2005年为4.2%'))
add('P01293', 'language', 'lang.arabic', 'predominant', src=W, note=lit('Palestinian Arabic', '巴勒斯坦阿拉伯语'))
add('P01293', 'religion', 'rel.sunni_islam', 'predominant', src=S('pew_2025_landscape'), note=lit(
    'Sunni Muslims; Muslims 99.0% in 2020 (Pew estimate)', '逊尼派穆斯林；2020年穆斯林占99.0%（皮尤估计）'))

# --- Israel (1948-)
add('P01133', 'ethnic_group', 'eth.jew', 'predominant', 1948, 1995, ep='circa', src=S('cbs_israel'), note=lit(
    'Jews, over four-fifths of the population until the immigration of the 1990s brought many counted as "others"',
    '犹太人，占人口五分之四以上，直至1990年代的移民潮带来许多被列为“其他”的人口'))
add('P01133', 'ethnic_group', 'eth.jew', 'majority', 1995, None, sp='circa', pct=73.2, year=2025, cert='', src=S('cbs_israel'), note=(
    'Jews, 7,208,000 (73.2%) in 2025; "others" 5.7%', '犹太人，2025年7,208,000人（73.2%）；“其他”5.7%'))
add('P01133', 'ethnic_group', 'eth.arab', 'minor', 1948, 2005, ep='circa', src=S('cbs_israel'), note=lit(
    'Arab citizens (Muslims, Christians, Druze), East Jerusalem counted from 1967', '阿拉伯公民（穆斯林、基督徒、德鲁兹人），1967年起计入东耶路撒冷'))
add('P01133', 'ethnic_group', 'eth.arab', 'major', 2005, None, sp='circa', pct=21.1, year=2025, cert='', src=S('cbs_israel'), note=(
    'Arabs, 2,080,000 (21.1%) in 2025', '阿拉伯人，2025年2,080,000人（21.1%）'))
add('P01133', 'language', 'lang.hebrew', 'major', 1948, 2010, ep='circa', src=S('cbs_israel'), note=lit(
    'Hebrew, the first language of the Israeli-born, while most adults were immigrants', '希伯来语，以色列本土出生者的母语；当时成年人多为移民'))
add('P01133', 'language', 'lang.hebrew', 'majority', 2010, None, sp='circa', src=S('cbs_israel'), note=lit(
    'Hebrew, the mother tongue of 49% of the adults (Social Survey 2011) and of most children; over 63% of the whole population',
    '希伯来语，49%的成年人（2011年社会调查）与大多数儿童的母语；占全体人口63%以上'))
add('P01133', 'language', 'lang.arabic', 'minor', pct=18, year=2011, cert='', src=S('cbs_israel'), note=(
    'Arabic, the mother tongue of 18% of the adults (Social Survey 2011), the Arab citizens and older Mizrahi Jews',
    '阿拉伯语，18%的成年人的母语（2011年社会调查），包括阿拉伯公民与年长的米兹拉希犹太人'))
add('P01133', 'language', 'lang.russian', 'minor', 1991, None, sp='circa', pct=15, year=2011, cert='', src=S('cbs_israel'), note=(
    'Russian, the mother tongue of 15% of the adults (Social Survey 2011), after the immigration from the former Soviet Union',
    '俄语，15%的成年人的母语（2011年社会调查），源于前苏联移民'))
if D2_CONSISTENCY:
    jr = row('P01133', 'religion', 'rel.judaism', 'major')
    setrow(jr, role='predominant', end='1995', end_precision='circa',
           note_en='Jews, over four-fifths; a Jewish state by its Declaration of Independence, with Orthodox control of personal status '
                   'but no established religion' + LIT[0],
           note_zh='犹太教徒，占五分之四以上；依《独立宣言》为犹太国家，个人身份事务由正统派掌管，但无国教' + LIT[1],
           source='enwiki;enwiki_s543_demography;cbs_israel', reason='band corrected: Jews over 80% to the 1990s (S543 D2)')
    add('P01133', 'religion', 'rel.judaism', 'majority', 1995, None, sp='circa', pct=73.2, year=2025, cert='', src=S('cbs_israel'), note=(
        'Jews, 73.2% in 2025', '犹太教徒，2025年占73.2%'))
    add('P01133', 'religion', 'rel.islam', 'small', 1948, 1967, src=S('cbs_israel'), note=lit(
        'Muslims, most of the Arab citizens', '穆斯林，为阿拉伯公民的大多数'))
    add('P01133', 'religion', 'rel.islam', 'minor', 1967, None, src=S('cbs_israel'), note=lit(
        'Muslims, about 18% (East Jerusalem counted from 1967)', '穆斯林，约18%（1967年起计入东耶路撒冷）'))

# --- Turkey, the Grand National Assembly
add('P01089', 'language', 'lang.turkish', 'predominant', pct=89.76, year=1965, cert='', src=S('turkstat_census_language', 'konda_2006'), note=(
    'Turkish, the mother tongue of 86.4% (1927) to 89.8% (1965) at the censuses and of 84.5% in the KONDA survey of 2006',
    '土耳其语，人口普查中母语比例为86.4%（1927年）至89.8%（1965年），2006年KONDA调查为84.5%'))
add('P01089', 'language', 'lang.kurdish', 'small', 1923, 1985, ep='circa', pct=7.07, year=1965, cert='', src=S('turkstat_census_language'), note=(
    'Kurdish (Kurmanji), 6.7-9.2% at the censuses of 1927-1965; Zaza counted apart', '库尔德语（库尔曼吉），1927—1965年历次人口普查为6.7%—9.2%；扎扎语另计'))
add('P01089', 'language', 'lang.kurdish', 'minor', 1985, None, sp='circa', pct=11.97, year=2006, cert='', src=S('konda_2006'), note=(
    'Kurdish (Kurmanji), the mother tongue of 12.0% in the KONDA survey of 2006 (Zazaki 1.0% apart); no census has asked since 1965',
    '库尔德语（库尔曼吉），2006年KONDA调查中母语比例为12.0%（扎扎语1.0%另计）；1965年后的人口普查未再询问'))
add('P01415', 'language', 'lang.turkish', 'majority', src=S('turkstat_census_language'), note=lit(
    'Turkish, before the exchange with Greece (86.4% of the Republic in 1927)', '土耳其语，与希腊交换人口之前（1927年占共和国人口的86.4%）'))
add('P01415', 'language', 'lang.kurdish', 'small', src=S('turkstat_census_language'), note=lit(
    'Kurdish of the east (8.7% of the Republic in 1927)', '东部的库尔德语（1927年占共和国人口的8.7%）'))
add('P01415', 'religion', 'rel.islam', 'predominant', src=S('turkstat_census_language'), note=lit(
    'Muslims (Sunnis and Alevis) in the Anatolia of the national movement, beside the Greeks of the Pontus and Cappadocia until the '
    'exchange of 1923', '民族运动控制下安纳托利亚的穆斯林（逊尼派与阿列维派），另有本都与卡帕多西亚的希腊人，至1923年人口交换'))

# --- Ottoman Empire (religion from c. 1520; ethnic group and language left, D5)
add('P00621', 'religion', 'rel.islam', 'majority', 1520, 1922, sp='circa', pct=74.23, year=1906, cert='', src=S('barkan_1957', 'ottoman_census_1906'), note=(
    'Muslims: in the tax registers of 1520-1535 Anatolia almost wholly Muslim and Rumelia mostly Christian, with the Arab provinces '
    'from 1516-1517; 74.2-76.1% at the census of 1906 (Sunnis, Alevis and the Shias of Iraq counted together)',
    '穆斯林：1520—1535年税册中安纳托利亚几乎全为穆斯林，鲁米利亚多为基督徒，1516—1517年起加上阿拉伯诸省；1906年人口普查占74.2%—76.1%（逊尼派、阿列维派与伊拉克的什叶派合计）'))
add('P00621', 'religion', 'rel.eastern_orthodoxy', 'major', 1520, 1878, sp='circa', src=S('barkan_1957'), note=lit(
    'Orthodox Christians of Rumelia and Anatolia (Greeks, Bulgarians, Serbs, Vlachs, Albanians), until the losses of 1878',
    '鲁米利亚与安纳托利亚的东正教徒（希腊人、保加利亚人、塞尔维亚人、弗拉赫人、阿尔巴尼亚人），至1878年失地'))
add('P00621', 'religion', 'rel.eastern_orthodoxy', 'minor', 1878, 1912, src=S('ottoman_census_1906'), note=lit(
    'Orthodox Christians: the Greek Orthodox millet 13.9% at the census of 1906, with the Bulgarian Exarchate beside it, until the '
    'Balkan Wars', '东正教徒：1906年人口普查中希腊正教米勒特占13.9%，另有保加利亚督主教区信众，至巴尔干战争'))
add('P00621', 'religion', 'rel.oriental_orthodoxy', 'small', 1878, 1915, pct=5.07, year=1906, cert='', src=S('ottoman_census_1906'), note=(
    'Armenians (the Armenian millet, Apostolic for the most part), 5.1-5.5% at the census of 1906, until the genocide of 1915',
    '亚美尼亚人（亚美尼亚米勒特，大多属使徒教会），1906年人口普查占5.1%—5.5%，至1915年大屠杀'))

# =============================================================== Cyprus
add('P01171', 'language', 'lang.greek', 'majority', 1960, 1974, pct=77.1, year=1960, cert='', src=S('cystat_census'), note=(
    'Greek (Cypriot Greek), the language of the Greek Cypriots, 77.1% at the census of 1960', '希腊语（塞浦路斯希腊语），希腊族塞浦路斯人的语言，1960年人口普查占77.1%'))
add('P01171', 'language', 'lang.greek', 'predominant', 1974, None, src=S('cystat_census'), note=lit(
    'Greek, in the area the Republic controls after 1974', '希腊语，1974年后共和国控制区'))
add('P01171', 'language', 'lang.turkish', 'minor', 1960, 1974, pct=18.2, year=1960, cert='', src=S('cystat_census'), note=(
    'Turkish, the language of the Turkish Cypriots, 18.2% in 1960, until the partition of 1974', '土耳其语，土耳其族塞浦路斯人的语言，1960年占18.2%，至1974年分治'))
add('P01171', 'religion', 'rel.eastern_orthodoxy', 'majority', 1960, 1974, src=S('cystat_census'), note=lit(
    'Orthodox Christians of the Church of Cyprus, the Greek Cypriots (77.1% in 1960)', '塞浦路斯教会的东正教徒，即希腊族塞浦路斯人（1960年占77.1%）'))
add('P01171', 'religion', 'rel.eastern_orthodoxy', 'predominant', 1974, None, pct=89.08, year=2011, cert='', src=S('cystat_census'), note=(
    'Orthodox Christians, 89.1% of the residents of the area the Republic controls in 2011; 74.5% in 2021, when 17.3% gave no religion',
    '东正教徒，2011年占共和国控制区居民的89.1%；2021年为74.5%，另有17.3%未申报宗教'))
add('P01171', 'religion', 'rel.sunni_islam', 'minor', 1960, 1974, pct=18.2, year=1960, cert='', src=S('cystat_census'), note=(
    'Sunni Muslims, the Turkish Cypriots (18.2% in 1960), until the partition of 1974', '逊尼派穆斯林，即土耳其族塞浦路斯人（1960年占18.2%），至1974年分治'))
add('P01285', 'language', 'lang.turkish', 'predominant', src=W, note=lit(
    'Turkish, of the Turkish Cypriots and the settlers from Turkey', '土耳其语，土耳其族塞浦路斯人与来自土耳其的移民所说'))
add('P01285', 'religion', 'rel.sunni_islam', 'predominant', src=S('us_irf_reports'), note=lit(
    'Sunni Muslims, about 97% (2022 estimate); no official statistics', '逊尼派穆斯林，约97%（2022年估计）；无官方统计'))

# =============================================================== Iran
IRAN_LANG = [('lang.persian', 'majority', ('Persian, the mother tongue of 50.2% in the survey of 1991 and about 61-63% in later estimates',
                                           '波斯语，1991年调查中母语比例为50.2%，后来的估计约为61%—63%')),
             ('lang.azerbaijani', 'minor', ('Azerbaijani, 13-21% in the surveys and estimates (20.6% in 1991)',
                                            '阿塞拜疆语，各项调查与估计为13%—21%（1991年为20.6%）')),
             ('lang.kurdish', 'small', ('Kurdish, 7-10% in the surveys and estimates (10% in 1991)', '库尔德语，各项调查与估计为7%—10%（1991年为10%）'))]
for pid in ('P01094', 'P01275'):
    for v, b, n in IRAN_LANG:
        add(pid, 'language', v, b, src=S('sci_iran'), note=lit(*n))
    add(pid, 'religion', 'rel.twelver_islam', 'predominant', src=S('sci_iran'), note=lit(
        'Twelver Shias, 90-95% of the Muslims; Muslims 99.4% at the census of 2011 (online surveys of 2020-2023 report far fewer '
        'believers, but their samples are self-selected)',
        '十二伊玛目派什叶派，占穆斯林的90%—95%；2011年人口普查穆斯林占99.4%（2020—2023年的网络调查显示信徒少得多，但样本为自选）'))
    add(pid, 'religion', 'rel.sunni_islam', 'small', src=S('sci_iran'), note=lit(
        'Sunni Muslims (Kurds, Baloch, Turkmen, Arabs of the Gulf coast), 5-10% of the Muslims', '逊尼派穆斯林（库尔德人、俾路支人、土库曼人、海湾沿岸阿拉伯人），占穆斯林的5%—10%'))
add('P01094', 'ethnic_group', 'eth.persian', 'majority', src=S('sci_iran'), note=lit(
    'Persians, about half to three-fifths, by the mother-tongue figures', '波斯人，依母语数据约占一半至五分之三'))
for pid in (('P01094', 'P01275') if D2_CONSISTENCY else ('P01094',)):
    add(pid, 'ethnic_group', 'eth.azerbaijani', 'minor', src=S('sci_iran'), note=lit(
        'Azerbaijanis of the north-west, Tehran and other cities', '西北部、德黑兰及其他城市的阿塞拜疆人'))
    add(pid, 'ethnic_group', 'eth.kurdish', 'small', src=S('sci_iran'), note=lit('Kurds of the west', '西部的库尔德人'))
add('P00903', 'religion', 'rel.twelver_islam', 'predominant', src=W, note=lit(
    'Twelver Shias, the faith of most of the people since the Safavids; Sunni Kurds, Turkmen and Baloch, Armenians, Jews and '
    'Zoroastrians the rest', '十二伊玛目派什叶派，萨法维王朝以来大多数人的信仰；其余为逊尼派库尔德人、土库曼人与俾路支人，以及亚美尼亚人、犹太人与琐罗亚斯德教徒'))

# =============================================================== Caucasus
GE = 'P01306'
add(GE, 'language', 'lang.georgian', 'majority', 1991, 1994, ep='circa', src=S('geostat_census'), note=lit(
    'Georgian, of the Georgians (70.1% at the Soviet census of 1989), before Abkhazia and South Ossetia were lost and many Russians '
    'and Armenians left', '格鲁吉亚语，格鲁吉亚人的语言（1989年苏联人口普查占70.1%）；在阿布哈兹与南奥塞梯失控、许多俄罗斯人与亚美尼亚人离开之前'))
add(GE, 'language', 'lang.georgian', 'predominant', 1994, None, sp='circa', pct=85.1, year=2024, cert='', src=S('geostat_census'), note=(
    'Georgian, the mother tongue of 84.1% (2002), 87.6% (2014) and 85.1% (2024)', '格鲁吉亚语，母语比例为84.1%（2002年）、87.6%（2014年）与85.1%（2024年）'))
add(GE, 'language', 'lang.azerbaijani', 'small', pct=6.76, year=2024, cert='', src=S('geostat_census'), note=(
    'Azerbaijani, 6.5% (2002) and 6.8% (2024)', '阿塞拜疆语，6.5%（2002年）与6.8%（2024年）'))
add(GE, 'language', 'lang.armenian', 'small', 1991, 2008, ep='circa', pct=5.39, year=2002, cert='', src=S('geostat_census'), note=(
    'Armenian, 5.4% in 2002 (3.9% in 2014)', '亚美尼亚语，2002年为5.4%（2014年为3.9%）'))
add(GE, 'language', 'lang.russian', 'small', 1991, 1994, ep='circa', src=S('geostat_census'), note=lit(
    'Russian, of the Russians (6.3% in 1989; 1.5% in 2002)', '俄语，俄罗斯人的语言（1989年占6.3%；2002年为1.5%）'))
if D2_CONSISTENCY:
    setrow(row(GE, 'ethnic_group', 'eth.georgian', 'predominant'), start='1994', start_precision='circa',
           source='enwiki;enwiki_s543_demography;geostat_census',
           note_en='Georgians, 83.8% (2002), 86.8% (2014) and 84.1% (2024) at the censuses',
           note_zh='格鲁吉亚人，人口普查占83.8%（2002年）、86.8%（2014年）与84.1%（2024年）', reason='split at the crossing of c. 1994 (S543 D2)')
    add(GE, 'ethnic_group', 'eth.georgian', 'majority', 1991, 1994, ep='circa', pct=70.1, year=1989, src=S('geostat_census'), cert='', note=(
        'Georgians, 70.1% at the Soviet census of 1989', '格鲁吉亚人，1989年苏联人口普查占70.1%'))
add('P01310', 'language', 'lang.armenian', 'predominant', src=W, note=lit(
    'Armenian, of the Armenians (98.1% in 2011)', '亚美尼亚语，亚美尼亚人的语言（2011年占98.1%）'))
add('P01311', 'language', 'lang.azerbaijani', 'predominant', src=W, note=lit(
    'Azerbaijani, of the Azerbaijanis (82.7% in 1989, 91.6% in 2009)', '阿塞拜疆语，阿塞拜疆人的语言（1989年占82.7%，2009年占91.6%）'))
add('P01311', 'language', 'lang.russian', 'small', 1991, 1995, ep='circa', src=W, note=lit(
    'Russian, of the Russians (5.6% in 1989; 1.8% in 1999)', '俄语，俄罗斯人的语言（1989年占5.6%；1999年为1.8%）'))
AB = 'P01330'
AB_ROWS = [  # (ethnic value, language value, band to c. 2007, pct 2003, band from c. 2007, pct 2011, en, zh)
    ('eth.georgian', 'lang.mingrelian', 'major', 21.3, 'minor', 17.93, 'Georgians, mostly Mingrelians of Gali', '格鲁吉亚人，多为加利的明格列尔人'),
    ('eth.armenian', 'lang.armenian', 'major', 20.8, 'minor', 17.39, 'Armenians (Hamshen Armenians for the most part)', '亚美尼亚人（多为哈姆辛亚美尼亚人）'),
    ('eth.russian', 'lang.russian', 'minor', 10.8, 'small', 9.17, 'Russians', '俄罗斯人'),
]
add(AB, 'language', 'lang.abkhaz', 'major', 1994, 2007, ep='circa', pct=43.8, year=2003, cert='', src=S('abkhazia_census'), note=(
    'Abkhaz, of the Abkhaz (43.8% at the census of 2003)', '阿布哈兹语，阿布哈兹人的语言（2003年人口普查占43.8%）'))
add(AB, 'language', 'lang.abkhaz', 'majority', 2007, None, sp='circa', pct=50.71, year=2011, cert='', src=S('abkhazia_census'), note=(
    'Abkhaz, of the Abkhaz (50.7% at the census of 2011); Russian the common language', '阿布哈兹语，阿布哈兹人的语言（2011年人口普查占50.7%）；俄语为通用语'))
for ev, lv, b1, p1, b2, p2, en, zh in AB_ROWS:
    lang_en = {'lang.mingrelian': 'Mingrelian', 'lang.armenian': 'Armenian', 'lang.russian': 'Russian'}[lv]
    lang_zh = {'lang.mingrelian': '明格列尔语', 'lang.armenian': '亚美尼亚语', 'lang.russian': '俄语'}[lv]
    add(AB, 'language', lv, b1, 1994, 2007, ep='circa', pct=p1, year=2003, cert='', src=S('abkhazia_census'), note=(
        f'{lang_en}, of the {en[0].lower() + en[1:]} ({p1}% in 2003)', f'{lang_zh}，{zh}的语言（2003年占{p1}%）'))
    add(AB, 'language', lv, b2, 2007, None, sp='circa', pct=p2, year=2011, cert='', src=S('abkhazia_census'), note=(
        f'{lang_en}, of the {en[0].lower() + en[1:]} ({p2:g}% in 2011)', f'{lang_zh}，{zh}的语言（2011年占{p2:g}%）'))
    if D2_CONSISTENCY:
        add(AB, 'ethnic_group', ev, b1, 1994, 2007, ep='circa', pct=p1, year=2003, cert='', src=S('abkhazia_census'), note=(
            f'{en}, {p1}% at the census of 2003', f'{zh}，2003年人口普查占{p1}%'))
        add(AB, 'ethnic_group', ev, b2, 2007, None, sp='circa', pct=p2, year=2011, cert='', src=S('abkhazia_census'), note=(
            f'{en}, {p2:g}% at the census of 2011', f'{zh}，2011年人口普查占{p2:g}%'))
if D2_CONSISTENCY:
    ar = row(AB, 'ethnic_group', 'eth.abkhazian', 'majority')
    setrow(ar, start='2007', start_precision='circa', source='enwiki;enwiki_s543_demography;abkhazia_census',
           share_pct='50.71', note_en='Abkhaz, 50.7% at the census of 2011 (the count is disputed: those of mixed descent may have declared themselves Abkhaz)',
           note_zh='阿布哈兹人，2011年人口普查占50.7%（该数字有争议：混血者或申报为阿布哈兹人）', reason='split at the crossing of c. 2007 (S543 D2)')
    add(AB, 'ethnic_group', 'eth.abkhazian', 'major', 1994, 2007, ep='circa', pct=43.8, year=2003, cert='', src=S('abkhazia_census'), note=(
        'Abkhaz, 43.8% at the census of 2003', '阿布哈兹人，2003年人口普查占43.8%'))

# =============================================================== Islamic State 2014-2019
add('P01998', 'ethnic_group', 'eth.arab', 'predominant', src=W, note=lit(
    'Sunni Arabs of the Euphrates and Tigris valleys under the group\'s rule; Kurds, Yazidis, Turkmen and Christians fled or were '
    'driven out', '该组织统治下幼发拉底河与底格里斯河流域的逊尼派阿拉伯人；库尔德人、雅兹迪人、土库曼人与基督徒逃离或被驱逐'))
add('P01998', 'language', 'lang.arabic', 'predominant', src=W, note=lit('Arabic (Mesopotamian and Syrian dialects)', '阿拉伯语（美索不达米亚与叙利亚方言）'))
add('P01998', 'religion', 'rel.sunni_islam', 'predominant', src=W, note=lit(
    'Sunni Muslims; Shias, Yazidis and Christians were killed, enslaved or expelled', '逊尼派穆斯林；什叶派、雅兹迪人与基督徒遭杀害、奴役或驱逐'))

# =============================================================== the caliphates: religion by Bulliet's conversion curve (D3)
BUL = S('bulliet_1979')
add('P00273', 'religion', 'rel.islam', 'minor', 640, None, sp='circa', src=BUL, note=lit(
    'Muslims: the Arabs of Arabia and the garrison towns, after the conquest of Syria, Iraq and Egypt; few converts among the '
    'conquered', '穆斯林：征服叙利亚、伊拉克与埃及之后，阿拉伯半岛与驻军城镇的阿拉伯人；被征服者中改宗者甚少'))
add('P00273', 'religion', 'rel.christianity', 'major', 640, None, sp='circa', src=BUL, note=lit(
    'Christians of Syria, Egypt and Iraq (Melkites, Miaphysites, the Church of the East)', '叙利亚、埃及与伊拉克的基督徒（默基特派、合性论派、东方教会）'))
for pid in ('P01895', 'P00286'):
    add(pid, 'religion', 'rel.islam', 'minor', src=BUL, note=lit(
        'Muslims: the Arabs, with under a tenth of the non-Arab subjects converted by the end of the Umayyad period (Bulliet)',
        '穆斯林：阿拉伯人，倭马亚时期末非阿拉伯臣民中改宗者不到十分之一（布列特）'))
    add(pid, 'religion', 'rel.christianity', 'major', src=BUL, note=lit(
        'Christians of Syria, Egypt, Iraq, North Africa and (from 711) Iberia', '叙利亚、埃及、伊拉克、北非及（711年起）伊比利亚的基督徒'))
add('P00313', 'religion', 'rel.islam', 'minor', 750, 790, ep='circa', src=BUL, note=lit(
    'Muslims, still a minority of the subjects at the Abbasid revolution', '穆斯林，阿拔斯革命时仍为臣民中的少数'))
add('P00313', 'religion', 'rel.islam', 'major', 790, 880, sp='circa', ep='circa', src=BUL, note=lit(
    'Muslims, about two-fifths by the mid-9th century on Bulliet\'s curve for Iran, slower in Egypt and Syria',
    '穆斯林，按布列特对伊朗的曲线，9世纪中叶约占五分之二；埃及与叙利亚较慢'))
add('P00313', 'religion', 'rel.islam', 'majority', 880, None, sp='circa', src=BUL, note=lit(
    'Muslims, a majority of the caliphate\'s subjects from the late 9th century', '穆斯林，9世纪末起占哈里发国臣民的多数'))
add('P00313', 'religion', 'rel.christianity', 'major', src=BUL, note=lit(
    'Christians: Muslims are not thought to have become the majority in Egypt before the 10th century or in Syria much later',
    '基督徒：一般认为埃及在10世纪之前、叙利亚在更晚以前穆斯林尚未成为多数'))

# =============================================================== Buyids, Seljuks, Ilkhanate (D4)
if D4_IRANIAN_GROUPING:
    IR_ETH = ('Iranian peoples of the plateau (Persians, Daylamites, Kurds, Lurs and others), not counted apart in the sources (the '
              'grouping is kept)', '高原上的伊朗诸民族（波斯人、德莱木人、库尔德人、卢尔人等），史料未分别计数（保留分组）')
    IR_LANG = ('Iranian languages (New Persian and the western and northern Iranian vernaculars); the branch is kept as the value',
               '伊朗诸语言（新波斯语及西部与北部伊朗诸方言）；以语支作取值')
    for pid in ('P00406', 'P00471', 'P00598'):
        add(pid, 'ethnic_group', 'eth.iranian_peoples', 'majority', src=W, note=lit(*IR_ETH))
        add(pid, 'language', 'lang.iranian', 'majority', src=W, note=lit(*IR_LANG))
        add(pid, 'religion', 'rel.sunni_islam', 'majority', src=S('bulliet_1979'), note=lit(
            'Sunni Muslims, the larger part of the Iranian Muslims until the Safavids', '逊尼派穆斯林，萨法维王朝之前占伊朗穆斯林的较大部分'))
    add('P00406', 'ethnic_group', 'eth.arab', 'major', src=W, note=lit('Arabs of Iraq and Khuzistan', '伊拉克与胡齐斯坦的阿拉伯人'))
    add('P00406', 'language', 'lang.arabic', 'major', src=W, note=lit('Arabic of Iraq and Khuzistan', '伊拉克与胡齐斯坦的阿拉伯语'))
    add('P00406', 'religion', 'rel.shia_islam', 'minor', src=W, note=lit(
        'Shias of Iraq (Kufa, Baghdad\'s Karkh), Qom and Rayy', '伊拉克（库法、巴格达的卡尔赫区）、库姆与雷伊的什叶派'))

# =============================================================== primary rows (standards §7.5), as S541/S542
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


# =============================================================== standards v1.85 (§7.1 residents) and the version constant
def edit(path, old, new):
    if DRY:
        return
    with open(path, encoding='utf-8', newline='') as f:
        t = f.read()
    assert t.count(old) == 1, (path, old[:60])
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(t.replace(old, new))


ST = 'docs/standards.md'
ANCHOR = '- **No religion (v1.83):**'
edit(ST, ANCHOR, '- **Residents (v1.85):** the bands measure everyone living in the territory, citizens and foreign nationals alike (the '
                 'Gulf states, where foreign workers are most of the people); groups of foreign nationals are recorded from the census '
                 'or official counts by nationality (Indians, Bangladeshis), and where no count exists before a date the rows start at '
                 'that date rather than being guessed back.\n' + ANCHOR)
edit(ST, "**Status:** **v1.84** (amendments to frozen v1.0) · 2026-12-16", "**Status:** **v1.85** (amendments to frozen v1.0) · 2026-12-16")
edit(ST, "Latest: **v1.84 (S542, Xuhui)**",
     "Latest: **v1.85 (S543, Xuhui; S543 D1 a)** §7.1 residents: the bands count foreign nationals too; rows for migrant groups "
     "start where a count exists. Before: **v1.84 (S542, Xuhui)**")
SH = 'docs/standards-history.md'
with open(SH, encoding='utf-8', newline='') as f:
    h = f.read()
anchor = next(l for l in h.split('\n') if l.startswith('→ **v1.84 (S542'))
edit(SH, anchor, anchor + "\n→ **v1.85 (S543, Xuhui; S543 D1 a)** §7.1: new bullet *Residents*: prevalence bands measure all residents, "
     "foreign nationals included (the Gulf states); foreign groups from census or official counts by nationality; rows start where "
     "a count exists")
edit('scripts/build.py', "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.84', '4.7'",
     "SCHEMA_VERSION, STANDARDS_VERSION, RUBRIC_VERSION = '1.33', '1.85', '4.7'")
if not DRY:
    d.save()
