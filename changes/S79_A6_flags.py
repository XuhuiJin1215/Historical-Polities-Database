"""S79 — Stage 3 A6 applied: schema v1.9, standards v1.32 §7c flags (Xuhui approved S78 as revised on 2026-11-08: flags only,
every design change dated for Query by Year; sensitive symbols shown normally; a uniform flag frame with a neutral
placeholder where no flag is attested (D12); images fetched by scripts/fetch_media.py as PNG renderings, not uploaded by
hand (D13)).

What this script changes (the schema, standards, validator, edit_ops, build, workbook scripts and the new
scripts/fetch_media.py change with it):
  1. data/flags.csv (new): dated principal-flag rows (Commons file name, evidence level, primary = most years).
  2. data/media.csv (new, empty): licence metadata per Commons file, written by scripts/fetch_media.py.
  3. vocab/enums.csv: labels for `flag_evidence` and `licence`.
  4. data/sources.csv: Flags of the World (fotw) and the Flag Institute (flaginstitute), the vexillology references.
  5. Pilot (S78 D11): the Kingdom of England (P00487). The royal banner of the arms served as the principal flag until the
     St George's Cross became the national flag; the date of that change is disputed (first royal use 1277, "though not as
     a national flag"; 1348 in the Flag Institute's registry; the 15th century in other references), so 1348 is used with
     certainty `disputed`. No flag before 1198 (the three lions first appear on Richard I's second seal). The flag rows
     are split at the 1649–1660 gap. The two banner file names are unverified (Commons is not reachable from the
     workspace): Xuhui's first run of fetch_media.py confirms them or lists them as not found.

Run from the repo root:  python changes/S79_A6_flags.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))

NEW = {'data/flags.csv': 'polity_id,start,end,start_precision,end_precision,commons_file,name_en,name_zh,evidence,is_primary,'
                         'certainty,source,note_en,note_zh',
       'data/media.csv': 'commons_file,licence,licence_name,licence_url,author,credit,attribution_required,sha1,width,height,'
                         'mime,retrieved'}
for path, header in NEW.items():
    if not os.path.exists(path):
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(header + '\n')
from edit_ops import Data

d = Data('.', session='S79')
for path in NEW:
    d._note('add_table', path, 'new empty table (schema v1.9; standards v1.32 §7c; S78 D7)')

ENUMS = [('flag_evidence', 'official', 'Official (adopted by law or decree)', '官方（经法令或宪法确立）'),
         ('flag_evidence', 'attested', 'Attested (use documented at the time)', '有据（当时使用有文献记载）'),
         ('flag_evidence', 'depicted', 'Depicted (known from contemporary depictions)', '图像所见（见于同时代图像）'),
         ('licence', 'public_domain', 'Public domain', '公有领域'), ('licence', 'cc0', 'CC0', 'CC0'),
         ('licence', 'cc_by', 'CC BY', 'CC BY（署名）'), ('licence', 'cc_by_sa', 'CC BY-SA', 'CC BY-SA（署名—相同方式共享）'),
         ('licence', 'other', 'Other (not usable)', '其他（不可使用）')]
have = {(e['field'], e['value']) for e in d.t['vocab/enums']}
for field, value, en, zh in ENUMS:
    if (field, value) not in have:
        n = 1 + max([int(e['sort']) for e in d.t['vocab/enums'] if e['field'] == field and e['sort']], default=0)
        d.t['vocab/enums'].append({'field': field, 'value': value, 'en': en, 'zh': zh, 'sort': str(n)})
        d._note('add_enum', f'{field}.{value}', f'{en} / {zh}')
d._touch('vocab/enums')

d.add_source('fotw', 'Flags of the World (FOTW), vexillology website', 'https://www.fotw.info/', '2026-11-08')
d.add_source('flaginstitute', 'The Flag Institute, UK Flag Registry', 'https://www.flaginstitute.org/', '2026-11-08')

E = 'P00487'
d.add_flag(E, start=1198, end=1340, commons_file='Royal Banner of England.svg', evidence='attested', certainty='probable',
           name_en='Royal Banner of England', name_zh='英格兰王旗', source='enwiki;fotw',
           note_en='Banner of the royal arms (three lions passant guardant), first on the second Great Seal of Richard I (1198); '
                   "the earliest contemporary blazon of the banner dates from Edward I's reign. Served as England's principal flag "
                   'before the St George\'s Cross.',
           note_zh='王室纹章旗（三只金狮），首见于理查一世第二枚国玺（1198年）；王旗最早的同时代纹章描述见于爱德华一世时期。'
                   '在圣乔治十字旗之前为英格兰的主要旗帜。')
d.add_flag(E, start=1340, end=1348, commons_file='Royal Banner of England (1340-1367).svg', evidence='attested',
           certainty='probable', name_en='Royal Banner of England', name_zh='英格兰王旗', source='enwiki;fotw',
           note_en='Edward III quartered the arms of France with those of England in 1340 to mark his claim to the French throne.',
           note_zh='1340年爱德华三世将法国纹章与英格兰纹章四分合并，以示其对法国王位的主张。')
d.add_flag(E, start=1348, end=1649, commons_file='Flag of England.svg', evidence='attested', certainty='disputed',
           name_en="St George's Cross", name_zh='圣乔治十字旗', source='flaginstitute;enwiki',
           note_en="Date disputed: first royal use 1277 (Edward I's foot soldiers, not yet a national flag); 1348 in the Flag "
                   'Institute registry (St George made patron of the Order of the Garter); other references put its rise as the '
                   'national flag in the 15th century. The royal banner continued as the monarch\'s flag.',
           note_zh='起始年份有争议：1277年首见王室使用（爱德华一世步兵，尚非国旗）；英国旗帜学会登记为1348年（圣乔治成为嘉德骑士团主保）；'
                   '另有资料认为其成为国旗始于15世纪。王室纹章旗仍为君主之旗。')
d.add_flag(E, start=1660, end=1707, commons_file='Flag of England.svg', evidence='attested', name_en="St George's Cross",
           name_zh='圣乔治十字旗', source='flaginstitute;enwiki',
           note_en='After the restoration; the Union Flag of 1606 was a maritime flag and did not replace it on land.',
           note_zh='复辟后续用；1606年联合旗为海上旗帜，未在陆上取代圣乔治十字旗。')
d.save()
