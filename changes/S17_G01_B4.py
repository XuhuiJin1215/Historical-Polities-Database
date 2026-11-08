"""S17 — Stage 2.4, regional pass G01 East Asia, batch B4: Yuan to the present (38 polities).

Spans checked against English Wikipedia. Rules applied: §3.1 (v1.7: renaming is not re-proclamation), §3.3, §3.3a,
I2 (protectorates and occupation end a polity), A.3/A.7. Decisions for Xuhui are switches below, set as Xuhui
decided (see notes/sessions/2026-11-01-S17-G01-B4.md).

Run from the repo root:  python changes/S17_G01_B4.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (report S17) -----------------------------------------------------------------------------------------
MONGOL_YUAN_1260 = True    # D1: Mongol Empire ends 1260 (dissolution); Kublai's realm is Yuan from 1260 (Great Yuan from 1271)
QING_MERGE = True          # D2: Later Jin folded into Qing (1616–1912), Later Jin as a name (v1.7)
SOUTHERN_COURT = True      # D3: Kenmu Restoration continues as the Southern Court to 1392 (§3.3a)
JAPAN_OCCUPATION = True    # D4: Empire of Japan ends 1945; Japan (1947 constitution) from 1952 (I2: Allied occupation)
KOREA_1905 = True          # D5: Korean Empire ends 1905 (protectorate treaty, I2)
TUNGNING = True            # D6: Ming Zheng → Kingdom of Tungning 1661–1683; Southern Ming ends 1662

d = Data('.', session='S17')
W = 'enwiki'

# ---- Mongol Empire and Yuan (D1) ----------------------------------------------------------------------------------------
if MONGOL_YUAN_1260:
    d.set_span('P00561', end=1260, source=W,
               note_en="Unified empire dissolved after Möngke's death (1259): rival khans elected in 1260 and the khanates became independent",
               note_zh='蒙哥死后（1259）统一帝国解体：1260年两汗并立，诸汗国自立')
    d.set_span('P00603', start=1260, source=W,
               note_en='Kublai enthroned 1260; dynastic name Great Yuan adopted 1271 (a renaming, §3.1 v1.7)',
               note_zh='1260年忽必烈即位；1271年建国号大元（改名，§3.1 v1.7）')
    d.delete_ruler('R009344', source=W, reason='Kublai 1260–1271 is now within Yuan; merged into R010085')
    d.set_ruler('R010085', start=1260, source=W, reason='Kublai reigned 1260–1294')
    d.add_name('P00603', 'official', 'Great Mongol State', '大蒙古国', start=1260, end=1271, source=W)
    d.add_name('P00603', 'official', 'Great Yuan', '大元', start=1271, end=1368, source=W)
d.add_relation('P00561', 'P00603', 'succeeded_by', source=W)

# ---- Later Jin and Qing (D2) ----------------------------------------------------------------------------------------------
if QING_MERGE:
    d.merge('P00831', 'P00820', source=W,
            reason_en='Hong Taiji renamed the Jin state Qing and took the imperial title in 1636: a renaming by the same regime (§3.1 v1.7)',
            reason_zh='1636年皇太极改国号为清并称帝：同一政权改名（§3.1 v1.7）')
    d.join_spans('P00831', source=W, reason='Later Jin and Qing are one polity')
    d.set_polity('P00831', founder_en='Nurhaci', founder_zh='努尔哈赤', source=W)
    d.set_span('P00831', source=W, note_en='Nurhaci proclaimed the (Later) Jin in 1616; renamed Great Qing in 1636',
               note_zh='1616年努尔哈赤建（后）金；1636年改国号大清')
    d.add_name('P00831', 'official', 'Jin', '金', start=1616, end=1636, source=W)
    d.add_name('P00831', 'historiographic', 'Later Jin', '后金', start=1616, end=1636, source=W)
    d.add_name('P00831', 'official', 'Great Qing', '大清', start=1636, end=1912, source=W)

# ---- Kenmu Restoration and the Southern Court (D3) -------------------------------------------------------------------
if SOUTHERN_COURT:
    d.set_span('P00634', end=1392, source=W,
               note_en="Go-Daigo's government lost Kyoto in 1336 but held Yoshino and parts of Kyushu as the Southern Court until the reunification of 1392 (§3.3a)",
               note_zh='后醍醐天皇政权1336年失京都，以吉野及九州部分地区为南朝延续至1392年南北朝合一（§3.3a）')
    d.set_polity('P00634', qualifier_en='Kenmu Restoration and Southern Court', qualifier_zh='建武新政与南朝', source=W)
    d.set_ruler('R013139', end=1339, source=W, reason='Go-Daigo reigned until his death in 1339 (from 1336 at Yoshino)')
    d.delete_ruler('R013169', source=W, reason='merged into R013139 (same reign, now in the Southern Court polity)')
    d.move_rulers(['R013172', 'R013176', 'R013180'], 'P00634', source=W,
                  reason='Southern Court emperors (Go-Murakami, Chōkei, Go-Kameyama)')
    d.add_name('P00634', 'historiographic', 'Kenmu Restoration', '建武新政', start=1333, end=1336, source=W)
    d.add_name('P00634', 'historiographic', 'Southern Court', '南朝', start=1336, end=1392, source=W)
    d.add_name('P00634', 'alternative', 'Yoshino Court', '吉野朝廷', start=1336, end=1392, source=W)
    d.add_name('P00639', 'historiographic', 'Northern Court', '北朝', start=1336, end=1392, source=W,
               note_en='The emperors recognised by the Ashikaga until 1392', note_zh='至1392年为足利氏所奉之天皇')

# ---- Occupation of Japan (D4) --------------------------------------------------------------------------------------------
if JAPAN_OCCUPATION:
    d.set_span('P01032', end=1945, source=W,
               note_en='Ends with the surrender of 1945: Allied occupation until 1952 (I2)', note_zh='1945年投降而止：盟军占领至1952年（I2）')
    d.set_ruler('R018988', end=1945, source=W, reason='clipped to the span (A.7)')
    for rid in ('R019005', 'R019006', 'R019007'):
        d.delete_ruler(rid, source=W, reason='prime minister under the Allied occupation (1945–1952), outside the spans (I2)')
    d.set_span('P01127', start=1952, source=W,
               note_en='Sovereignty restored by the Treaty of San Francisco (28 April 1952); constitution of 1947',
               note_zh='1952年4月28日《旧金山和约》生效恢复主权；1947年宪法')
    d.set_ruler('R020973', start=1952, source=W, reason='clipped to the span (A.7)')
    d.set_ruler('R020975', start=1952, source=W, reason='clipped to the span (A.7)')
    for rid in ('R020972', 'R020974'):
        d.delete_ruler(rid, source=W, reason='prime minister under the Allied occupation (1945–1952), outside the span (I2)')

# ---- Korean Empire (D5) ----------------------------------------------------------------------------------------------------
if KOREA_1905:
    d.set_span('P01048', end=1905, source=W,
               note_en='Ends with the Japan–Korea Treaty of 17 November 1905, which made Korea a Japanese protectorate (I2); annexed 1910',
               note_zh='1905年11月17日《乙巳条约》使韩国成为日本保护国而止（I2）；1910年被吞并')
    d.set_ruler('R019361', end=1905, source=W, reason='clipped to the span (A.7)')
    d.delete_ruler('R019362', source=W, reason='Sunjong reigned 1907–1910 under the Japanese protectorate, outside the span (I2)')

# ---- Southern Ming and Tungning (D6) ------------------------------------------------------------------------------------
if TUNGNING:
    d.set_span('P00839', end=1662, source=W, drop_phases=True,
               note_en='Ends with the execution of the Yongli Emperor (1662)', note_zh='1662年永历帝被杀而止')
    d.set_span('P00826', start=1661, source=W,
               note_en="Koxinga took Taiwan from the Dutch in 1661; a princedom owing allegiance to the Southern Ming, surrendered to the Qing 1683",
               note_zh='1661年郑成功自荷兰人手中夺取台湾；奉南明正朔的郡王国，1683年降清')
    d.set_polity('P00826', name_en='Kingdom of Tungning', name_zh='东宁王国', source=W)
    d.delete_ruler('R015839', source=W, reason='Zheng Zhilong was a Ming official and surrendered to the Qing in 1646; not a ruler of Tungning')
    d.set_ruler('R015840', start=1661, source=W, reason='ruler of Taiwan from 1661 (Prince of Yanping from 1655)')
    d.add_name('P00826', 'historiographic', 'Ming Zheng', '明郑', source=W)
    d.add_name('P00826', 'official', 'Dongning', '东宁', start=1664, end=1683, source=W)

# ---- Moghulistan, Qamil, Tatars -------------------------------------------------------------------------------------------
d.set_span('P00647', end=1487, source=W,
           note_en="Split on Esen Buqa II's death (1462) and reunited by Yunus Khan in 1472; divided between his sons in 1487 (Turpan in the east)",
           note_zh='也先不花二世死后（1462）分裂，1472年羽奴思汗重新统一；1487年分予其子（东部为吐鲁番）')
d.add_ruler('P00647', role='monarch', title_id='title.khan', name_en='Yunus Khan', name_zh='羽奴思汗', start=1462, end=1487,
            source=W, reason='khan of Moghulistan 1462–1487 (sole ruler from 1472)')
d.add_relation('P00647', 'P00748', 'succeeded_by', source=W)
d.set_ruler('R013697', start=1389, source=W, reason='clipped to the span: Gunashiri established himself at Qamil c. 1389 (A.7)')
d.set_span('P00678', start_precision='circa', source=W)
d.add_name('P00677', 'historiographic', 'Northern Yuan', '北元', source=W,
           note_en='Continuation of the Northern Yuan under the Ariq Bökid line', note_zh='阿里不哥后裔一系延续的北元')

# ---- Tibet, Bogd Khanate ----------------------------------------------------------------------------------------------------
d.add_ruler('P01063', role='regent', title_id='title.regent_shezheng', name_en='Thubten Jampel Yeshe Gyaltsen', name_zh='土丹降白益西丹贝坚赞',
            alt_name_en='5th Reting Rinpoche', alt_name_zh='第五世热振活佛', start=1934, end=1941, source=W,
            reason='regent of Tibet 1934–1941 (A.3: effective ruler)')
d.add_ruler('P01063', role='regent', title_id='title.regent_shezheng', name_en='Ngawang Sungrab Thutob', name_zh='阿旺松饶',
            alt_name_en='3rd Taktra Rinpoche', alt_name_zh='第三世达扎活佛', start=1941, end=1950, source=W,
            reason='regent of Tibet 1941–1950 (A.3: effective ruler)')
d.set_ruler('R019738', start=1940, source=W, reason='enthroned 22 February 1940; temporal power from November 1950',
            note_en='Temporal power from 17 November 1950', note_zh='1950年11月17日亲政')
d.delete_ruler('R019710', source=W, reason='prime minister after the abolition of autonomy (1919–1920), outside the spans')

# ---- succession and lineages -----------------------------------------------------------------------------------------------
for a, b in (('P00544', 'P00634'), ('P00634', 'P00639'), ('P00639', 'P00807'), ('P00807', 'P00816'), ('P00816', 'P01032'),
             ('P00603', 'P00664'), ('P00664', 'P00839'), ('P00664', 'P00837'), ('P00681', 'P01048'),
             ('P00831', 'P01062'), ('P01062', 'P01138'), ('P01062', 'P01139'), ('P00603', 'P00663'), ('P00663', 'P00677'),
             ('P00689', 'P00828'), ('P01061', 'P01092'), ('P01092', 'P01329'), ('P00714', 'P00803')):
    d.add_relation(a, b, 'succeeded_by', source=W)
d.add_relation('P01032', 'P01127', 'succeeded_by', source=W,
               note_en='Allied occupation 1945–1952 between the two (I2): Japan had no foreign relations; the 1947 constitution took effect under occupation and sovereignty returned in 1952',
               note_zh='两者之间为1945—1952年盟军占领期（I2）：日本无外交权；1947年宪法于占领期间施行，1952年恢复主权')
d.add_relation('P00826', 'P00839', 'claims_succession_of', source=W)
d.add_lineage('Japan', '日本', ['P00160', 'P00303', 'P00544', 'P00634', 'P00639', 'P00807', 'P00816', 'P01032', 'P01127'], source=W,
              note_en='Successive regimes of the Japanese state under the imperial house (R1; R2 under dual rule). Not independent during the Allied occupation, 1945–1952 (I2)',
              note_zh='天皇家统绪下日本国家的历代政权（R1；二元统治下的R2）。1945—1952年盟军占领期间非独立（I2）')
d.add_lineage('Ming', '明', ['P00664', 'P00839'], source=W,
              note_en='Ming and Southern Ming: same house, re-established in the south after 1644 (R3)',
              note_zh='明与南明：同一皇族，1644年后于南方重建（R3）')
d.add_lineage('Yuan', '元', ['P00603', 'P00663', 'P00677'], source=W,
              note_en='Yuan and its continuation in Mongolia after 1368 (Northern Yuan) under the Borjigin (R3, R2 in 1388)',
              note_zh='元及1368年后在蒙古的延续（北元），孛儿只斤氏（R3；1388年R2）')
d.add_lineage('Joseon', '朝鲜', ['P00681', 'P01048'], source=W,
              note_en='Joseon and the Korean Empire: the Yi house; empire proclaimed 1897 with a new legal order (R1)',
              note_zh='朝鲜王朝与大韩帝国：李氏；1897年称帝并建立新法制（R1）')
d.add_lineage('Republic of China', '中华民国', ['P01062', 'P01139'], source=W,
              note_en='Republic of China before and after the move to Taiwan in 1949 (R3)',
              note_zh='1949年迁台前后的中华民国（R3）')

# ---- verified unchanged ---------------------------------------------------------------------------------------------------
for pid in ('P00639', 'P00658', 'P00664', 'P00677', 'P00681', 'P00689', 'P00710', 'P00714', 'P00748', 'P00770', 'P00803',
            'P00807', 'P00816', 'P00828', 'P00835', 'P00837', 'P00838', 'P01006', 'P01061', 'P01062', 'P01063', 'P01092',
            'P01131', 'P01132', 'P01138', 'P01139', 'P01329'):
    d.set_span(pid, source=W)

d.save()
