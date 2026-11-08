"""S14 — Stage 2.4, regional pass G01 East Asia, batch B1: Xia, Shang, Zhou and the Zhou states (to 221 BCE), plus Minyue.

Every span is checked against English Wikipedia (and Britannica where noted). Early Zhou enfeoffment dates are
traditional, so they are marked circa; dates resting on the Xia–Shang–Zhou Chronology Project are marked disputed.
Gaps follow standards §3.3a (S14): Chen, Cai, Yan and Minyue were interrupted and restored by their legal heirs.
Rulers recorded during the Chen and Cai gaps were Chu's governors, not rulers of those states (A.3), and are removed.

Run from the repo root:  python changes/S14_G01_B1.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S14')
W, WZ, B = 'enwiki', 'enwiki;zhwiki', 'enwiki;britannica'
XSZ_EN = 'Dates of the Xia–Shang–Zhou Chronology Project; chronology before 841 BCE is disputed'
XSZ_ZH = '采用夏商周断代工程年代；公元前841年以前的年代有争议'
TRAD_EN, TRAD_ZH = 'Traditional enfeoffment date (early Western Zhou)', '传统受封年代（西周初）'

# ---- Xia, Shang, Zhou -------------------------------------------------------------------------------------
d.set_span('P00009', start_precision='circa', end_precision='circa', certainty='disputed', source=W,
           note_en=XSZ_EN + '; historicity of the Xia debated', note_zh=XSZ_ZH + '；夏朝的历史真实性存在争议')
d.set_polity('P00009', evidence_tier='B', founder_zh='禹', source=W,
             note_en='Ancestral clan: Si (姒)', note_zh='姓：姒')
d.set_span('P00019', start_precision='circa', certainty='disputed', source=W, note_en=XSZ_EN, note_zh=XSZ_ZH)
d.set_polity('P00019', founder_zh='汤', note_en='Ancestral clan: Zi (子)', note_zh='姓：子', source=W)
d.add_name('P00019', 'alternative', 'Yin', '殷', source=W, note_en='After the move of the capital to Yin', note_zh='盘庚迁殷以后的称呼')
d.set_span('P00043', certainty='disputed', source=W, note_en=XSZ_EN + ' (start)', note_zh=XSZ_ZH + '（始年）')
d.set_span('P00067', source=W)
for pid, a, b in (('P00043', -1046, -771), ('P00067', -770, -256)):
    d.add_name(pid, 'alternative', 'Zhou', '周', start=a, end=b, source=W)
d.add_lineage('Zhou', '周', ['P00043', 'P00067'], source=W, note_en='Western and Eastern Zhou (R3)', note_zh='西周与东周（R3）')
for a, b in (('P00009', 'P00019'), ('P00019', 'P00043'), ('P00043', 'P00067')):
    d.add_relation(a, b, 'succeeded_by', source=W)

# ---- Zhou states: spans -----------------------------------------------------------------------------------
for pid in ('P00045', 'P00051', 'P00052', 'P00053', 'P00048'):
    d.set_span(pid, start_precision='circa', source=W, note_en=TRAD_EN, note_zh=TRAD_ZH)
d.set_span('P00044', start=-1030, start_precision='circa', source=W,
           note_en='Xiong Yi enfeoffed with Chu under King Cheng of Zhou (c. 1030 BCE)', note_zh='周成王时熊绎受封于楚（约前1030年）')
d.set_span('P00046', start_precision='circa', end=-479, source=W, note_en=TRAD_EN + '; annexed by Chu 479 BCE',
           note_zh=TRAD_ZH + '；前479年为楚所灭')
d.set_span('P00047', start_precision='circa', source=W, note_en=TRAD_EN, note_zh=TRAD_ZH)
d.set_span('P00049', start=-1042, start_precision='circa', end=-249, source=B,
           note_en=TRAD_EN + '; invaded by Chu 256 BCE, annexed 249 BCE', note_zh=TRAD_ZH + '；前256年楚攻鲁，前249年灭鲁')
d.set_span('P00050', start_precision='circa', end=-369, certainty='disputed', source=W,
           note_en='End: the Bamboo Annals last record Duke Huan (Duke Xiao) moved to Tunliu in 369 BCE (Wikipedia). Other datings: '
                   '376 BCE (Shiji: Han, Zhao and Wei divide the last Jin lands); 349 BCE (Duke Jing, of doubtful historicity)',
           note_zh='终年：《竹书纪年》最后记晋桓公（孝公）于前369年迁屯留（维基百科）。另说：前376年（《史记》三家分晋余地）；前349年（晋静公，真实性存疑）')
d.set_ruler('R000903', end=-369, source=W, reason='Duke Xiao (Duke Huan in the Bamboo Annals), last recorded in 369 BCE')
d.delete_ruler('R000904', source=W, reason='Duke Jing (Jujiu, 357–349 BCE): historicity doubted; after the end of Jin in 369 BCE (decided S14)')
d.set_span('P00060', start=-900, start_precision='circa', source=W,
           note_en='Feizi granted Qin as a Zhou dependency (c. 900 BCE); a full Zhou state from 770 BCE',
           note_zh='非子受封秦地为周附庸（约前900年）；前770年列为诸侯')
d.set_span('P00065', source=W)
d.set_span('P00039', start_precision='century', certainty='disputed', source=W,
           note_en='Founding by Taibo is traditional (12th–11th century BCE); recorded history from Shoumeng (585 BCE)',
           note_zh='泰伯建吴为传说（前12—前11世纪）；有确切记载始于寿梦（前585年）')
d.set_span('P00038', start_precision='century', certainty='disputed', source=W,
           note_en='Founding traditional; records begin with King Yunchang (late 6th century BCE). Conquest by Chu dated 306 BCE '
                   '(Yang Kuan) or 334/333 BCE (Shiji)',
           note_zh='建国为传说；记载始于允常（前6世纪末）。为楚所灭的年代有前306年（杨宽）与前334/333年（《史记》）两说')
for pid in ('P00094', 'P00096'):
    d.set_span(pid, source=W, note_en='Recognised as a Zhou state by King Weilie in 403 BCE (de facto partition of Jin 453 BCE)',
               note_zh='前403年周威烈王列为诸侯（前453年三家实际分晋）')
d.set_span('P00095', source=W,
           note_en='Recognised as a Zhou state in 403 BCE; after the fall of Handan (228 BCE) a remnant held Dai until 222 BCE',
           note_zh='前403年列为诸侯；前228年邯郸陷落后，余部据代至前222年')
d.set_span('P01361', source=W)
d.add_name('P00038', 'alternative', 'Yuyue', '于越', source=W)
d.add_name('P00039', 'alternative', 'Gouwu', '句吴', source=W)
d.add_name('P00044', 'alternative', 'Jing', '荆', source=W)
d.add_name('P00096', 'alternative', 'Liang', '梁', start=-361, end=-225, source=W, note_en='After the capital moved to Daliang',
           note_zh='迁都大梁以后')

# ---- gaps (standards §3.3a) -------------------------------------------------------------------------------
d.add_gap('P00046', last_year=-534, resume_year=-529, source=W,
          reason_en='Annexed by Chu (534 BCE); restored by King Ping of Chu with Duke Hui, of the Chen house (529 BCE); continues under §3.3',
          note_en='Restored 529 BCE', note_zh='前529年复国')
d.delete_ruler('R000774', source=W, reason='Chuanfeng Xu governed Chen for Chu during the annexation (534–529 BCE); not a ruler of Chen (A.3)')
d.set_ruler('R000777', end=-479, source=W, reason='Duke Min killed when Chu annexed Chen in 479 BCE')
d.add_gap('P00047', last_year=-531, resume_year=-529, source=W,
          reason_en='Annexed by Chu (531 BCE); restored by King Ping of Chu with Marquis Ping, of the Cai house (529 BCE); continues under §3.3',
          note_en='Restored 529 BCE', note_zh='前529年复国')
d.delete_ruler('R000792', source=W, reason='Qiji (later King Ping of Chu) governed Cai for Chu during the annexation; not a ruler of Cai (A.3)')
d.set_ruler('R000793', start=-529, source=W, reason='Marquis Ping restored in 529 BCE')
d.add_gap('P00048', last_year=-314, resume_year=-311, source=W, note_en='Restored under King Zhao (311 BCE)', note_zh='燕昭王复国（前311年）',
          reason_en='Conquered by Qi in 314 BCE (Kuai and Zizhi killed); King Zhao, Kuai\'s son, installed with Zhao\'s help, '
                    'reigning from 311 BCE; continues under §3.3')
d.set_ruler('R000830', end=-314, source=W, reason='Zizhi killed in the Qi invasion of 314 BCE')
d.set_ruler('R000831', start=-311, source=W, reason='King Zhao reigned 311–279 BCE')
d.set_ruler('R000836', start=-1042, source=W, reason='Bo Qin, Duke Tai of Lu, c. 1042–997 BCE; aligned with the start of Lu')
d.set_ruler('R000871', end=-249, source=B, reason='Duke Qing deposed when Chu annexed Lu in 249 BCE')

# ---- the three Jin states: rulers before 403 BCE clipped (A.7); split from Jin --------------------------
for rid in ('R002499', 'R002510', 'R002520'):
    d.set_ruler(rid, start=-403, source=W, reason='clipped to the recognition of the state in 403 BCE (A.7); earlier years as head of the clan within Jin')
for pid in ('P00094', 'P00095', 'P00096'):
    d.add_relation(pid, 'P00050', 'split_from', start=-403, source=W)

# ---- Qin -------------------------------------------------------------------------------------------------
d.add_relation('P00060', 'P00119', 'succeeded_by', source=W)
d.add_lineage('Qin', '秦', ['P00060', 'P00119'], source=W, note_en='Qin state and Qin dynasty (R1: empire proclaimed 221 BCE)',
              note_zh='秦国与秦朝（R1：前221年称帝）')

# ---- Minyue ----------------------------------------------------------------------------------------------
d.set_span('P00107', certainty='disputed', source=W,
           note_en='Founded by the Yue royal house after the fall of Yue (306 or 334 BCE)', note_zh='越国灭亡后越王族所建（前306年或前334年）')
d.add_gap('P00107', last_year=-222, resume_year=-202, source=B,
          reason_en='Qin deposed the king and made Minyue the Minzhong commandery (222 BCE); Han restored the same king, Wuzhu, '
                    'in 202 BCE; continues under §3.3',
          note_en='Restored by the Han in 202 BCE (King Wuzhu)', note_zh='前202年汉复立无诸为闽越王')

# ---- founders: ancestral clan moved out of the name into the polity note (§8 v1.4: kept, not dropped) ------
for pid, fz, clan_en, clan_zh in (('P00038', '无余', 'Si', '姒'), ('P00039', '泰伯', 'Ji', '姬'), ('P00044', '鬻熊', 'Mi', '芈'),
                                  ('P00047', '蔡叔度', 'Ji', '姬'), ('P00049', '伯禽', 'Ji', '姬'), ('P00051', '曹叔振铎', 'Ji', '姬'),
                                  ('P00052', '卫康叔', 'Ji', '姬'), ('P00094', '韩虔', 'Ji', '姬'), ('P00095', '赵籍', 'Ying', '嬴'),
                                  ('P00096', '魏斯', 'Ji', '姬')):
    d.set_polity(pid, founder_zh=fz, note_en=f'Ancestral clan: {clan_en} ({clan_zh})', note_zh=f'姓：{clan_zh}', source=W)

d.save()
