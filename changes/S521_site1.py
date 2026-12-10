"""S521 - Website changes part 1: the data side of S520 D2, D4 and D10 (Xuhui: D2 a, D4 b, D10 a). Schema v1.26.
  R   one region per polity (S520 D2 a): the second region of 16 polities is dropped with the column `region2_id`;
      each old value is logged
  N   polity notes get a place (S520 D4 b): `note_place` = page for descriptive notes (ancestral clans, Okinawa kingdoms,
      Pandya restorations ...), sources for notes about Wikipedia/Wikidata coverage and editorial history
  C   continent of each present-day country by UN M49 (S520 D10 a; Cyprus, Armenia, Azerbaijan, Georgia in Asia):
      `vocab/countries.csv` column `continent`; enum labels for `continent` and `note_place` in `vocab/enums.csv`
Run from the repo root:  python changes/S521_site1.py [--dry] [--diff FILE]
"""
import collections, csv, sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S521'
DRY = '--dry' in sys.argv
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None

# ---- N: descriptive notes stay on the polity page (23); the other 33 go to the Sources tab
PAGE = set('''P00009 P00019 P00038 P00039 P00044 P00047 P00049 P00051 P00052 P00094 P00095 P00096
              P00710 P00768 P00831 P01032 P01367 P01369 P01370 P01371 P01437 P01440 P01441'''.split())

# ---- C: UN M49 continents (Kosovo and Taiwan, outside the M49 list, by their geographic region)
M49 = {
    'africa': '''AGO BDI BEN BFA BWA CAF CIV CMR COD COG COM CPV DJI DZA EGY ERI ESH ETH GAB GHA GIN GMB GNB GNQ KEN LBR
                 LBY LSO MAR MDG MLI MOZ MRT MUS MWI NAM NER NGA RWA SDN SEN SLE SOM SSD STP SWZ SYC TCD TGO TUN TZA UGA
                 ZAF ZMB ZWE''',
    'america': '''ABW AIA ARG ATG BES BHS BLM BLZ BMU BOL BRA BRB CAN CHL COL CRI CUB CUW CYM DMA DOM ECU FLK GLP GRD GTM
                  GUY HND HTI JAM KNA LCA MAF MEX MSR MTQ NIC PAN PER PRI PRY SLV SPM SUR SXM TCA TTO URY USA VCT VEN VGB
                  VIR''',
    'asia': '''AFG ARE ARM AZE BGD BHR BRN BTN CHN CYP GEO IDN IND IRN IRQ ISR JOR JPN KAZ KGZ KHM KOR KWT LAO LBN LKA MDV
               MMR MNG MYS NPL OMN PAK PHL PRK PSE QAT SAU SGP SYR THA TJK TKM TLS TUR TWN UZB VNM YEM''',
    'europe': '''ALB AND AUT BEL BGR BIH BLR CHE CZE DEU DNK ESP EST FIN FRA GBR GIB GRC HRV HUN IMN IRL ISL ITA LIE LTU
                 LUX LVA MCO MDA MKD MLT MNE NLD NOR POL PRT ROU RUS SMR SRB SVK SVN SWE UKR VAT XKX''',
    'oceania': 'AUS COK FJI FSM KIR MHL NIU NRU NZL PLW PNG SLB TON TUV VUT WSM',
}
CONT = {c: k for k, v in M49.items() for c in v.split()}
ENUMS = [('continent', 'africa', 'Africa', '非洲', '1'), ('continent', 'america', 'America', '美洲', '2'),
         ('continent', 'asia', 'Asia', '亚洲', '3'), ('continent', 'europe', 'Europe', '欧洲', '4'),
         ('continent', 'oceania', 'Oceania', '大洋洲', '5'),
         ('note_place', 'page', 'On the polity page', '显示于政权页', '1'),
         ('note_place', 'sources', 'With the sources', '显示于来源', '2')]

d = Data('.', session=SES)
if 'un_m49' not in {r['source_id'] for r in d.t['sources']}:
    d.add_source('un_m49', 'United Nations Statistics Division, Standard country or area codes for statistical use (M49): '
                 'geographic regions', url='https://unstats.un.org/unsd/methodology/m49/', accessed='2026-12-08',
                 note='Continent of each present-day country (Africa, Americas, Asia, Europe, Oceania); Kosovo and Taiwan, '
                      'not listed, by their geographic region.')
stats = collections.Counter(); diff = []
def logd(cls, table, key, col, old, new):
    stats[(table, cls)] += 1
    diff.append({'class': cls, 'table': table, 'id': key, 'column': col, 'old': old, 'new': new})

# R
for p in d.t['polities']:
    old = p.pop('region2_id', '')
    if old:
        d._note('set_region2_id', p['polity_id'], f'polities region2_id was: {old}. One region per polity; '
                f'{p["region_id"]} kept, column dropped (schema v1.26, S520 D2)', '')
        logd('R', 'polities', p['polity_id'], 'region2_id', old, '')
# N
for p in d.t['polities']:
    if p['note_en'] or p['note_zh']:
        new = 'page' if p['polity_id'] in PAGE else 'sources'
        p['note_place'] = new
        d._note('set_note_place', p['polity_id'], f'polities note_place was: ∅. Note shown {"on the page" if new == "page" else "with the sources"} (S520 D4)', '')
        logd('N', 'polities', p['polity_id'], 'note_place', '', new)
missing = PAGE - {p['polity_id'] for p in d.t['polities'] if p['note_place'] == 'page'}
if missing:
    raise SystemExit(f'page notes not found: {missing}')
# C
for c in d.t['vocab/countries']:
    if c['id'] not in CONT:
        raise SystemExit(f'no continent for {c["id"]}')
    c['continent'] = CONT[c['id']]
    d._note('set_continent', c['id'], f'vocab/countries continent was: ∅. UN M49 continent (S520 D10)', 'un_m49')
    logd('C', 'vocab/countries', c['id'], 'continent', '', CONT[c['id']])
extra = set(CONT) - {c['id'] for c in d.t['vocab/countries']}
if extra:
    raise SystemExit(f'M49 list has codes not in countries.csv: {extra}')
have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
for f, v, en, zh, so in ENUMS:
    if (f, v) not in have:
        d.t['vocab/enums'].append({'field': f, 'value': v, 'en': en, 'zh': zh, 'sort': so})
        d._note('add_enum', f'{f}.{v}', f'vocab/enums: {en} / {zh} (schema v1.26, S521)', 'un_m49' if f == 'continent' else '')
        logd('C' if f == 'continent' else 'N', 'vocab/enums', f'{f}.{v}', 'en', '', en)
d._touch('polities', 'vocab/countries', 'vocab/enums')

print(f'{SES}: {len(diff)} changes')
for (t, c), v in sorted(stats.items()):
    print(f'  {t:<18} {c:<3} {v:>4}')
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['class', 'table', 'id', 'column', 'old', 'new'], lineterminator='\n')
        w.writeheader(); w.writerows(diff)
    print(f'  diff: {DIFF} ({len(diff)} rows)')
if not DRY:
    d.save()
