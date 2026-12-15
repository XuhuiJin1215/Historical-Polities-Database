"""S524 - Stage 5b: Cliopatria release label and crosswalk name fixes (S523 D10 a, §0). Schema v1.27.
  R   every crosswalk row: release `v0.21` -> `v0.2.1` (the stored label was the zip's file suffix; the GitHub tag is v0.2.1)
  T   displayed texts that name the release: "Cliopatria v0.21" -> "Cliopatria v0.2.1" (measures notes, one source citation,
      one crosswalk note); the old text is logged
  N   four crosswalk names that do not match v0.2.1 exactly (S523 §0):
      P00527 "Zagwe Dynasty" -> "Zagwe dynasty" (case);
      P00999 "Centralist Republic of Mexico" -> "Centralist Mexico" (renamed);
      P00999 "Second Federal Republic of Mexico" dropped: its 1846-1864 layers are in "Federated Republic of Mexico", whose
             note now names them;
      P01175 "Republic of Mali" -> "Mali Federation" (v0.2.1 names the whole 1960-2024 layer so; QID Q216632)
Run from the repo root:  python changes/S524_maps_5b.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data
from validate import row_key

SES = 'S524'
DRY = '--dry' in sys.argv
OLD, NEW = 'v0.21', 'v0.2.1'
SRC = 'cliopatria'
WHY = 'Cliopatria release label: the tag is v0.2.1 (S523 D10 a)'

d = Data('.', session=SES)
cw = d.t['crosswalk_cliopatria']

def row(pid, name):
    r = [x for x in cw if x['polity_id'] == pid and x['cliopatria_name'] == name]
    assert len(r) == 1, (pid, name, len(r))
    return r[0]

def rename(pid, old, new, **kw):
    r = dict(row(pid, old))
    fields = {k: r[k] for k in ('relation', 'wikidata', 'note_en', 'note_zh')}
    fields.update(kw)
    d.set_crosswalk(pid, new, release=NEW, source=SRC, **fields)
    d.delete_crosswalk(pid, old, reason=f'Renamed to {new!r}: the name in Cliopatria v0.2.1 (S523 §0)', source=SRC)

# ---- N
rename('P00527', 'Zagwe Dynasty', 'Zagwe dynasty')
rename('P00999', 'Centralist Republic of Mexico', 'Centralist Mexico')
fed = row('P00999', 'Federated Republic of Mexico')
d.set_crosswalk('P00999', 'Federated Republic of Mexico', relation=fed['relation'], release=NEW, wikidata=fed['wikidata'],
                note_en='Layers 1824–1835 (3,188.3) and 1846–1864 (2,796.8 → 2,086.4 after 1848 → 1,773.4 in 1864 under the '
                        'French); its 1836–1845 layers (1,352.8 → 668.1) overlap "Centralist Mexico"',
                note_zh='图层1824—1835年（3,188.3）与1846—1864年（2,796.8→1848年后2,086.4→1864年法国治下1,773.4）；'
                        '其1836—1845年图层（1,352.8→668.1）与“Centralist Mexico”重叠',
                source=SRC)
d.delete_crosswalk('P00999', 'Second Federal Republic of Mexico',
                   reason='Not in Cliopatria v0.2.1: its 1846–1864 layers are in "Federated Republic of Mexico" (S523 §0)', source=SRC)
rename('P01175', 'Republic of Mali', 'Mali Federation', wikidata='Q216632',
       note_en='Cliopatria names the whole layer "Mali Federation": 1960 (1,446.3, the federation with Senegal, X1358), then '
               '1961–2024 (1,246.7, the republic); the data starts in 1960 (date_check)',
       note_zh='Cliopatria将整个图层称为“Mali Federation”：1960年（1,446.3，含塞内加尔的联邦，X1358），1961—2024年'
               '（1,246.7，共和国）；本数据始于1960年（date_check）')

# ---- R and T (crosswalk)
n_r = 0
for r in list(cw):
    if r['release'] == NEW and OLD not in r['note_en'] + r['note_zh']:
        continue
    d.set_crosswalk(r['polity_id'], r['cliopatria_name'], relation=r['relation'], release=NEW, wikidata=r['wikidata'],
                    note_en=r['note_en'].replace(OLD, NEW), note_zh=r['note_zh'].replace(OLD, NEW), source=SRC)
    n_r += 1

# ---- T (measures notes, source citation)
n_t = 0
for r in d.t['measures']:
    en, zh = r['note_en'], r['note_zh']
    if OLD in en or OLD in zh:
        d.set_text('data/measures.csv', row_key('data/measures.csv', r), 'note',
                   en=en.replace(OLD, NEW), zh=zh.replace(OLD, NEW), reason=WHY)
        n_t += 1
for r in d.t['sources']:
    if OLD in r['citation']:
        d.set_citation(r['source_id'], r['citation'].replace(OLD, NEW), reason=WHY)
        n_t += 1

left = sum(OLD in v for t in ('crosswalk_cliopatria', 'measures', 'sources') for r in d.t[t] for v in r.values())
print(f'{SES}: names 4 (3 renamed, 1 merged); crosswalk rows relabelled {n_r}; texts {n_t} rows; "{OLD}" left {left}')
assert left == 0
if not DRY:
    d.save()
