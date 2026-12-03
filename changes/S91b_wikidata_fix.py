"""S91b — after Xuhui's fetch run of 2026-11-09 (S91 requests): polity links that cannot be filled from enwiki titles.
APPLIED 2026-11-09 (follow-up to changes/S91_G01_B3a.py; report notes/sessions/2026-11-09-S91-G01-B3a.md §10).
- P01438 Yan (Han Guang): the enwiki title 'Han Guang' is the person's article, so fetch_wikidata.py stored the person's item again
  (Q1932919). Rule from now on: `enwiki` names only an article about the polity; with none, enwiki and wikidata stay empty and the
  reading article goes in the polity note. Cleared both.
- P00121 Western Chu: 'Western Chu' is a redirect (to Chu (state)) with no item; Cliopatria's crosswalk carries Q1151705 (not verified
  from the workspace). enwiki cleared; note added.
- P01398 Xianbei Confederation (Tanshihuai): 'Xianbei state' has no linked item. enwiki cleared; note added.
Run from the repo root:  python changes/S91b_wikidata_fix.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
d = Data('.', session='S91b')
P = d.polity('P01438')
d.set_polity('P01438', wikidata='', enwiki='', source='enwiki',
             note_en=P['note_en'] + '. English Wikipedia treats it only in the article on its founder (Han Guang); no polity item',
             note_zh=P['note_zh'] + '。英文维基仅于其建立者条目（韩广）述及；无政权条目')
d.set_polity('P00121', enwiki='', source='enwiki',
             note_en='English Wikipedia has no article: "Western Chu" redirects to Chu (state), and the period is covered in Chu–Han Contention; '
                     'Cliopatria links Wikidata Q1151705 (crosswalk; not verified here)',
             note_zh='英文维基无专条：“Western Chu”重定向至楚国条目，此期见“楚汉战争”条；Cliopatria链接维基数据Q1151705（见对照表；此处未核实）')
d.set_polity('P01398', enwiki='', source='enwiki',
             note_en='English Wikipedia covers it in Tanshihuai (its founder) and Xianbei state (the wider Xianbei period, 93–234); neither has a polity item for this confederation',
             note_zh='英文维基于檀石槐（其建立者）及“鲜卑国”（93—234年之广义鲜卑时期）条目述及；均无本联盟之政权条目')
d.save()
