"""S522 - Website changes part 2: the data side of S521 D4 a (Xuhui, 2026-12-09).
  T   two polity notes shown on the page carried working wording; reworded in both languages (logged with the old text):
      P01437 Zhongshan "on the Zhou filter list (the member and vassal tests table)";
      P01369 Kazakh Khanate (Kenesary) "(gap 60 years > 25)"
Run from the repo root:  python changes/S522_site2.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S522'
DRY = '--dry' in sys.argv
NOTES = {
    'P01437': ('A state of the Baidi (White Di), often treated as the successor of Xianyu; included as one of the Zhou-period states',
               '白狄建立的国家，常被视为鲜虞的延续；作为周代诸侯国之一收录'),
    'P01369': ('Kenesary, Ablai’s grandson, was proclaimed khan of the three jüzes in 1841 during his rising against Russia; killed 1847. '
               'Kept apart from the Kazakh Khanate (1465–1718): no khan had been raised over all three jüzes since Ablai, sixty years earlier',
               '阿布赉之孙克涅萨雷在反俄起义中于1841年被三玉兹推举为汗，1847年被杀。与哈萨克汗国（1465—1718年）分列：自六十年前的阿布赉以后，三玉兹再未共推一汗'),
}

d = Data('.', session=SES)
for pid, (en, zh) in NOTES.items():
    d.set_text('data/polities.csv', (pid,), 'note', en=en, zh=zh,
               reason='Working wording replaced by reader wording (S521 D4 a)')
print(f'{SES}: {len(NOTES)} notes reworded')
if not DRY:
    d.save()
