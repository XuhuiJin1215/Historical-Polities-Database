"""S12b — Stage 2.2, part B (approved by Xuhui, S12): restorations under standards v1.3 §3.3, and I2 end dates.

Restorations that continue the earlier polity (all five §3.3 criteria hold; candidates found from the data, not labels):
  Modena, Spain (Bourbon) 1700–1808 + 1813–1873, Greece, Haiti, Mexico 1846–1863 + 1867–, Central African Republic,
  Bogd Khanate (new span 1921–1924, treated as one polity).
Restored regimes that stay separate get a restoration_of relation (§4).
I2 end dates: Mysore and Thanjavur end in 1799; Carnatic keeps 1801 (disputed).
Wallachia and Moldavia are left for the G09 pass (decided S12).

Run from the repo root:  python changes/S12b_restorations_and_end_dates.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S12')
d.add_source('mjp', 'Digithèque MJP, Constitutions (Université de Perpignan)', 'https://mjp.univ-perp.fr/constit/')
d.add_source('frus', 'Foreign Relations of the United States (US Office of the Historian)', 'https://history.state.gov/historicaldocuments')

# ---- restorations: merge ---------------------------------------------------------------------------------
MERGES = [
    ('P00725', 'P00942', 'enwiki',
     'Francis IV (1814) was the legal heir of Ercole III through his mother Maria Beatrice d\'Este; same title; absolutist order restored; gap 1796–1814 (§3.3).',
     '1814年复位的弗朗切斯科四世经其母玛丽亚·贝亚特丽切·德·埃斯特为埃尔科莱三世的合法继承人；称号相同；恢复原有专制体制；中断1796–1814年（§3.3）。'),
    ('P00855', 'P00941', 'enwiki',
     'Ferdinand VII returned and restored the absolute monarchy (1814); same house and title; gap 1808–1813. The 1868–1873 '
     'revolution and Amadeo\'s election by the Cortes stay inside the polity (§3.2), as for Greece 1862–1864 (§3.3).',
     '斐迪南七世复位并恢复君主专制（1814年）；王朝与称号相同；中断1808–1813年。1868–1873年革命及议会选立阿马德奥仍属本政权（§3.2），与希腊1862–1864年同理（§3.3）。'),
    ('P00979', 'P01105', 'enwiki;frus',
     'George II returned; the monarchical Constitution of 1911 was put back into force in October 1935; gap 1924–1935 (§3.3).',
     '乔治二世复位；1935年10月恢复1911年君主制宪法；中断1924–1935年（§3.3）。'),
    ('P00927', 'P01018', 'enwiki;mjp',
     'Republic re-established in 1859 and the Constitution of 1846 put back into force after the Second Empire; '
     'numbering of Haitian republics is not established; gap 1849–1859 (§3.3).',
     '第二帝国结束后于1859年重建共和国并恢复1846年宪法；海地共和国的序数说法不一；中断1849–1859年（§3.3）。'),
    ('P00999', 'P01030', 'enwiki',
     'Restored Republic (1867): the Constitution of 1857 resumed after the Second Mexican Empire; not numbered as a new '
     'republic; gap 1863–1867 (§3.3).',
     '共和国复辟（1867年）：第二墨西哥帝国结束后恢复1857年宪法，不作为新的序数共和国；中断1863–1867年（§3.3）。'),
    ('P01166', 'P01273', 'enwiki',
     'David Dacko, the first president, returned in 1979 and the republic was restored; no constitution was in force under '
     'Bokassa from 1966, so the prior form of government returning suffices; gap 1976–1979 (§3.3).',
     '首任总统达科于1979年复职，恢复共和国；博卡萨自1966年起无宪法施行，故恢复原有政体即符合条件；中断1976–1979年（§3.3）。'),
]
for keep, absorb, src, en, zh in MERGES:
    d.merge(keep, absorb, reason_en=en, reason_zh=zh, source=src)

# labels that only described the first span
d.set_polity('P00927', qualifier_en='', qualifier_zh='', source='enwiki')            # "South Haiti" fitted 1806–1820 only
d.set_polity('P01166', qualifier_en='', qualifier_zh='', source='enwiki')            # "Early"
d.set_polity('P00999', qualifier_en='', qualifier_zh='', source='enwiki')            # "Second Federal Republic"
d.add_name('P00999', 'historiographic', 'Second Federal Republic', '第二联邦共和国', start=1846, end=1863, source='enwiki')
d.add_name('P00999', 'historiographic', 'Restored Republic', '共和国恢复时期', start=1867, end=1876, source='enwiki')
d.add_name('P00855', 'historiographic', 'First Bourbon Restoration', '第一次波旁复辟', start=1813, end=1868, source='enwiki')
d.add_name('P00855', 'historiographic', 'Democratic Sexennium', '民主六年', start=1868, end=1873, source='enwiki')

# Bogd Khanate: restored in 1921 (Ungern, then limited monarchy under the People's Government) until the Bogd Khan's death
d.add_span('P01061', start=1921, end=1924, source='enwiki',
           phase={'name_en': 'Restored Monarchy under the People\'s Government', 'name_zh': '人民政府下的复辟君主制',
                  'note_en': 'The Bogd Khan was reinstated in 1921 and, after the People\'s Revolution, reigned as a limited '
                             'monarch until his death in 1924.'},
           note_en='Restored 1921 after Chinese occupation (1919–1921); one polity per standards §3.3 (S12)',
           note_zh='1919–1921年中国占领后于1921年复辟；按标准 §3.3 视为同一政权（S12）')

# ---- restored regimes that stay separate: restoration_of ------------------------------------------------
for frm, to, src, note, note_zh in [
    ('P00949', 'P00438', 'enwiki', 'Charter of 1814 replaced the prior order (§3.3 criterion 3)', '1814年宪章取代原有体制（§3.3 第3条）'),
    ('P01037', 'P00855', 'enwiki', 'Constitution of 1876 replaced the prior order (§3.3 criterion 3)', '1876年宪法取代原有体制（§3.3 第3条）'),
    ('P00992', 'P00962', 'enwiki', 'Huancayo Constitution of 1839 replaced that of 1834 (§3.3 criterion 3)', '1839年万卡约宪法取代1834年宪法（§3.3 第3条）'),
    ('P01337', 'P01145', 'enwiki', 'New constitution of 1993 (§3.3 criterion 3)', '1993年新宪法（§3.3 第3条）'),
    ('P01185', 'P00850', 'enwiki', 'Interruption of 72 years under colonial rule (§3.3 criterion 5)', '殖民统治中断72年（§3.3 第5条）'),
    ('P01026', 'P00998', 'enwiki', 'Numbered Second Republic after the Spanish annexation of 1861–1865 (§3.3 criterion 4)', '1861–1865年西班牙吞并后的第二共和国（§3.3 第4条）'),
]:
    d.add_relation(frm, to, 'restoration_of', source=src, note_en=note, note_zh=note_zh)

# ---- I2 end dates ---------------------------------------------------------------------------------------
d.set_span('P00690', end=1799, source='enwiki', drop_phases=True,
           note_en='Ends with the subsidiary alliance of 1799 after Tipu Sultan\'s death (I2)',
           note_zh='1799年蒂普苏丹死后签订附属同盟条约，政权终止（I2）')
d.set_ruler('R013907', end=1799, source='enwiki', reason='clipped to the end of the polity (A.7); ruled under British paramountcy to 1831')

d.absorb_phase('P00848-03', source='enwiki', reason='the polity now ends in 1799; years 1799… belong to phase 2')
d.set_span('P00848', end=1799, source='enwiki',
           note_en='Ends with the treaty of 25 October 1799 ceding civil and military administration to the East India Company (I2)',
           note_zh='1799年10月25日条约将民政与军政让予东印度公司，政权终止（I2）')
d.set_ruler('R016083', end=1799, source='enwiki', reason='clipped to the end of the polity (A.7); titular raja to 1832')
d.delete_ruler('R016084', source='enwiki', reason='Shivaji (1832–1855) reigned wholly after the polity ended in 1799 (A.7)')

d.set_span('P00864', certainty='disputed', source='enwiki',
           note_en='End 1801 = Carnatic Treaty (31 July 1801). Disputed: the 1792 treaty already garrisoned the country with '
                   'British troops paid by a subsidy (I2); revisit in the South Asia pass',
           note_zh='终止年1801＝卡纳蒂克条约（1801年7月31日）。有争议：1792年条约已由英军驻防并由其支付补助金（I2）；南亚复核时再议')

d.save()
