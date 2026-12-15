"""S531 - the Cliopatria cross-check, applied (S531 D1-D8 all a). Schema v1.31.

  Geometry (scripts/build_maps.py CORRECTIONS, not data): 25 new entries for the faults A1-A12 and Crimea (report section 3).
  H   crosswalk_cliopatria.hatch_years:
        D3  German Empire 1871- home = its own 1880 shape (Posen, West Prussia, Silesia, East Prussia, Alsace-Lorraine and
            North Schleswig solid; colonies, the 1871-73 occupation of France and the 1918 eastern occupations hatched);
            Nazi Germany home = its own 1937 shape and Austria (pre-war Germany solid; annexed and occupied lands hatched).
        D4  occupied or dependent land drawn solid by Cliopatria: South Africa (South West Africa), Israel (Sinai 1956-57 and
            1967-82, the West Bank, Gaza and the Golan from 1967), Finland (East Karelia 1941-44), Greece (the Smyrna zone and
            Eastern Thrace 1919-22).
        D5  Russian Federation 2014- home = its own 2013 shape (Crimea hatched as occupied land; Ukraine's shape loses
            Crimea from 2014 by a correction).
  T   D6  Ottoman Tripolitania (1840-1911) added as a filled shape the Ottoman Empire contains: Libya was bare on the map.
Run from the repo root:  python changes/S531_crosscheck.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S531'
DRY = '--dry' in sys.argv
SRC = 'cliopatria'

HATCH = {
    ('P01035', 'German Empire'): ('1871:=@1880', 'D3: home = the Empire\'s own 1873-1884 shape, so its European provinces '
                                  'now in Poland, Russia, Lithuania, France and Denmark stay solid (S529 cut them by '
                                  'present-day borders); colonies, the 1871-73 occupation and the 1918 occupations hatched'),
    ('P01073', 'Nazi Germany'): ('1936:=@1937,AUT', 'D3: home = the Reich\'s own 1937 shape with Austria (Silesia, Pomerania, '
                                 'East Prussia solid); the Sudetenland, Memel, the annexed and occupied lands hatched'),
    ('P01058', 'South Africa'): ('1931:=ZAF', 'D4: South West Africa (a League mandate, CShapes a dependency) hatched'),
    ('P01181', 'South Africa'): ('1961:=ZAF', 'D4: South West Africa (Namibia, independent 1990) hatched'),
    ('P01133', 'State of Israel'): ('1956:1957=@1955,ISR;1967:=@1955', 'D4: home = the 1949-55 armistice lines (with '
                                    'present-day Israel in 1956-57, where Cliopatria\'s coarse 1956 border would leave a strip '
                                    'of the Negev hatched); Sinai 1956-57 and 1967-82, Gaza 1956-57, the West Bank, Gaza and '
                                    'the Golan from 1967 hatched (occupied land, S523 D12)'),
    ('P01069', 'Republic of Finland'): ('1941:1944=@1939', 'D4: home = the 1920-39 borders (the reconquered Karelian '
                                        'Isthmus solid); occupied East Karelia hatched'),
    ('P00979', 'First Hellenic Republic'): ('1919:1922=GRC', 'D4: the Smyrna zone and Eastern Thrace (Greek administration '
                                            '1919-22 under an unratified treaty) hatched'),
    ('P01335', 'Russian Federation'): ('2014:=@2013', 'D5 a: Crimea, annexed in 2014 and recognised as Ukraine\'s by UN '
                                       'General Assembly resolution 68/262, drawn as occupied land (hatched)'),
}
WIN_EN = (' Map (S531): the years {h} are split; land outside the home (present-day countries after "=", or @YEAR for this '
          'row\'s own shape of that year) is drawn hatched (occupied or dependent land).')
WIN_ZH = ' 地图（S531）：{h}年的图形加以切分；本土（“=”后的今日国家，或@年份所指本行该年的图形）以外的土地以斜线绘出（占领地或附属地）。'
OLD_EN = ' Map (S529): from Stage 5g the years {h} are split by present-day borders: land outside the home countries is drawn hatched (colonies, protectorates, occupied land).'
OLD_ZH = ' 地图（S529）：自第5g阶段起，{h}年的图形按今日国界切分：本土以外的土地以斜线绘出（殖民地、保护地、占领地）。'

d = Data('.', session=SES)
n = {'H': 0, 'T': 0}
rows = {(r['polity_id'], r['cliopatria_name']): r for r in d.t['crosswalk_cliopatria']}
for key, (hy, why) in HATCH.items():
    r = rows[key]
    en, zh = r['note_en'], r['note_zh']
    if r['hatch_years']:                       # the S529 sentence gives way to the new one
        en = en.replace(OLD_EN.format(h=r['hatch_years']), ''); zh = zh.replace(OLD_ZH.format(h=r['hatch_years']), '')
        assert 'S529' not in en and 'S529' not in zh, key
    d.set_crosswalk(key[0], key[1], relation=r['relation'], draw=r['draw'], draw_years=r['draw_years'], hatch_years=hy,
                    release=r['release'], wikidata=r['wikidata'], note_en=en + WIN_EN.format(h=hy),
                    note_zh=zh + WIN_ZH.format(h=hy), source=SRC)
    d.log[-1]['detail'] += f'. {why} (S531 {"D5" if key[0] == "P01335" else "D3" if "D3" in why else "D4"} a)'
    n['H'] += 1
d.set_crosswalk('P00621', 'Ottoman Tripolitania', relation='contains', draw='fill', wikidata='',
                note_en='Snapshots 1840–1911 (880.0 to 894.5 thousand km²): the province of Tripoli (Tripolitania, Cyrenaica, '
                        'Fezzan), which Cliopatria draws apart from the Empire\'s own shape',
                note_zh='快照1840—1911年（88.00万至89.45万平方公里）：的黎波里省（的黎波里塔尼亚、昔兰尼加、费赞），Cliopatria将其与帝国本体分开绘制',
                source=SRC)
d.log[-1]['detail'] += '. Libya was bare on the map 1840-1911 (S531 D6 a)'
n['T'] += 1
print(f'{SES}: {n}')
if not DRY:
    d.save()
