"""S557 - F: one wording fix asked for by Xuhui (S557, point 6).

  People's Republic of China, phase 2012- (P01138-04), Culture reason: the example in brackets "(Genshin Impact)" /
  （《原神》） is taken out of the line, in both languages. The grade (Culture B) and every other cell stay as they are;
  the fact stated (games taken up worldwide) is unchanged, only its one named example goes.
Each change is logged with the old text.
Run from the repo root:  python changes/S557_prc_culture_line.py [--dry]
"""
import sys
sys.path.insert(0, 'scripts')
from edit_ops import Data

SES = 'S557'
DRY = '--dry' in sys.argv
CELLS = [
    ('data/ratings.csv', 'P01138-04', 'cult_why_en',
     'TikTok and Douyin short video, web novels and games (Genshin Impact) taken up worldwide, without a centre others followed.',
     'TikTok and Douyin short video, web novels and games taken up worldwide, without a centre others followed.'),
    ('data/ratings.csv', 'P01138-04', 'cult_why_zh',
     '抖音短视频、网络小说与游戏（《原神》）风行世界，未成他国取法的中心。',
     '抖音短视频、网络小说与游戏风行世界，未成他国取法的中心。'),
]
WHY = 'S557 (Xuhui, point 6): the bracketed example removed from the Culture reason; grade B and the fact unchanged'

d = Data('.', session=SES)
rows = {r['scope_id']: r for r in d.t['ratings']}
for path, k, col, old, new in CELLS:
    r = rows.get(k)
    if r is None:
        raise SystemExit(f'{path} {k}: no such row')
    if r[col] != old:
        raise SystemExit(f'{path} {k} {col}: is {r[col]!r}, expected {old!r}')
    r[col] = new
    d._touch('ratings')
    d._note(f'set_{col}', k, f'{path} {col} was: {old}. {WHY}', '')
    print(f'  {k} {col}: {old}\n    -> {new}')
print(f'{SES}: {len(CELLS)} changes')
if not DRY:
    d.save()
