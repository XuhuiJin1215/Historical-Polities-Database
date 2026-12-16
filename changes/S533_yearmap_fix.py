"""S533 - the Year-map fault of 1809-1820 (diagnosed in S532), data part.

  P00528 Kingdom of Portugal, crosswalk row 'Kingdom of Portugal': hatch_years '1415:' -> '1415:=PRT'.
  The home of a split was the country of the year's capitals; from 1808 to 1821 the court sat at Rio de Janeiro, so in
  1809-1820 the home was Brazil only, all of mainland Portugal (Cliopatria shapes 8055-8057) was cut away as hatched land and
  no solid core was left: maps.json had the span [1809, 1820, 'f', []] and the Query by Year map stopped on 'Loading...' in
  every browser for those years. With the home fixed to Portugal the mainland is solid in every year; Portugal's land
  abroad (none in Cliopatria's 1809-1820 shapes; the African coasts from 1824) is hatched as before.
  P00888 State of Kuwait (S533 D2): the emir Mishal (R021616, from 2023) and the prime minister Ahmad Al-Abdullah
  (R021618, from 2024) had an empty end with end_precision 'unknown' (an unknown end) instead of the present, so the site
  did not show them as in office and the worklist of open rows missed Kuwait; end_precision emptied (= present). Both were
  in office in November 2026 (Kuwait government and Amiri Diwan pages).
  Code (not in this script): build_layers.py stops on a split with no core and lists capital homes away from a row's usual
  one; validate.py V42 checks geo/pieces.csv for a core in every split run; maps.py stops on a filled year with nothing to
  draw; yearmap.js and politymap.js show an error line instead of 'Loading...'.
Run from the repo root:  python changes/S533_yearmap_fix.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S533'
DRY = '--dry' in sys.argv
KEY, OLD_H, NEW_H = ('P00528', 'Kingdom of Portugal'), '1415:', '1415:=PRT'
OLD_EN = (' Map (S529): from Stage 5g the years {h} are split by present-day borders: land outside the home countries is '
          'drawn hatched (colonies, protectorates, occupied land).')
OLD_ZH = ' 地图（S529）：自第5g阶段起，{h}年的图形按今日国界切分：本土以外的土地以斜线绘出（殖民地、保护地、占领地）。'
NEW_EN = (' Map (S533): the years {h} are split; land outside the home (present-day Portugal, also while the court sat at '
          'Rio de Janeiro, 1808–1821) is drawn hatched (colonies, protectorates, occupied land).')
NEW_ZH = ' 地图（S533）：{h}年的图形加以切分；本土（今日葡萄牙，宫廷驻里约热内卢的1808—1821年亦然）以外的土地以斜线绘出（殖民地、保护地、占领地）。'

d = Data('.', session=SES)
r = next(x for x in d.t['crosswalk_cliopatria'] if (x['polity_id'], x['cliopatria_name']) == KEY)
assert r['hatch_years'] == OLD_H, r['hatch_years']
en, zh = r['note_en'], r['note_zh']
assert en.endswith(OLD_EN.format(h=OLD_H)) and zh.endswith(OLD_ZH.format(h=OLD_H)), KEY
en = en[:-len(OLD_EN.format(h=OLD_H))] + NEW_EN.format(h=NEW_H)
zh = zh[:-len(OLD_ZH.format(h=OLD_H))] + NEW_ZH.format(h=NEW_H)
d.set_crosswalk(KEY[0], KEY[1], relation=r['relation'], draw=r['draw'], draw_years=r['draw_years'], hatch_years=NEW_H,
                release=r['release'], wikidata=r['wikidata'], note_en=en, note_zh=zh, source='cliopatria')
d.log[-1]['detail'] += ('. The capital-country home was Brazil in 1809-1820 (court at Rio de Janeiro), which left mainland '
                        'Portugal hatched with no solid core and stopped the Year map for those years (S532 diagnosis; '
                        'S533 D1 a)')
d.add_source('kuwait_gov_2026', 'Government of Kuwait, "Council of Ministers" (e.gov.kw: Sheikh Ahmad Abdullah Al-Ahmad '
             'Al-Sabah, prime minister); Amiri Diwan news (da.gov.kw: cables of the Amir Sheikh Meshal Al-Ahmad Al-Jaber '
             'Al-Sabah, 19-22 November 2026) (read through search extracts)',
             'https://e.gov.kw/sites/KGOEnglish/Pages/OtherTopics/Ministers.aspx', '2026-12-15',
             'The emir and the prime minister of Kuwait in office in late 2026. Source for S533 D2.')
for rid in ('R021616', 'R021618'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r['polity_id'] == 'P00888' and r['end'] == '' and r['end_precision'] == 'unknown', rid
    d.set_ruler(rid, source=r['source'] + ';kuwait_gov_2026', end_precision='',
                reason='in office (present), not an unknown end: end_precision "unknown" was a slip (S533 D2 a)')
print(f'{SES}: 1 crosswalk row (hatch_years {OLD_H} -> {NEW_H}); 1 source; 2 ruler rows (Kuwait, present)')
if not DRY:
    d.save()
