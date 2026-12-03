"""S101 — S3-G01-B12: the Qing and the early twentieth century in East Asia (1616–1990): Qing, Taiping Heavenly Kingdom,
Empire of Japan, Bogd Khanate of Mongolia, Republic of China (1912–1949), Tibet (1912–1951), Mongolian People's Republic.
PROPOSED 2026-11-10. Report notes/sessions/2026-11-10-S101-G01-B12.md. Template: changes/S100_G01_B11.py.

Polities (7): Qing P00831, Taiping Heavenly Kingdom P01006, Empire of Japan P01032, Bogd Khanate P01061, Republic of China P01062,
Tibet P01063, Mongolian People's Republic P01092. No new polities (screening: the Guangzhou governments C164 are phases of the
Republic of China; Panthay, Yettishar, the Chinese Soviet Republic and Wu Sangui's Zhou stay in S3-G01-G5). No rubric anchors.

Switches (recommendation first; see the report for the tests):
  D1 Start of the Qing (Later Jin):
      'a' 1616, Nurhaci proclaimed khan of the (Later) Jin at Hetu Ala (enwiki "Nurhaci", "Later Jin"; Hummel, Eminent Chinese of the
          Ch'ing Period). Before 1616 he held Ming offices (assistant commissioner-in-chief 1589, Dragon-Tiger General 1595) and led
          tribute missions to Beijing in person, so his Jianzhou realm was a frontier chieftaincy in the Ming system; the Seven
          Grievances (1618) renounced the Ming. Nominal start 1636 (the Great Qing).
    | 'b' 1587, I1 as for the Ming (S99 D1 a) and the late-Tang regimes (S97 D1 a): Nurhaci's own capital at Fe Ala (1587) and laws,
          his army and the conquest of the Jianzhou tribes; +1 phase (1587–1616), +1 ruler row.
  D2 Bogd Khanate under the Treaty of Kyakhta (1915):
      'a' keep the first span to 1919: the treaty barred Mongolia from political and territorial treaties and recognised Chinese
          suzerainty, but no state conducted its foreign relations; the Chinese commissioner at Urga had an escort of 200 and no
          administrative power, and Outer Mongolia stayed effectively outside Chinese control (enwiki "Treaty of Kyakhta (1915)";
          Miele 2016). Kyakhta is a phase boundary; `vassal_of` ROC 1915–1919 (nominal).
    | 'b' I2 T1 from 1915: the first span ends 1915 and the gap runs 1915–1921.
  D3 Start of Tibet:
      'a' 1912: the Qing garrison in Lhasa surrendered (Three-Point Agreement, 12 August 1912) and the Tibetan government ruled
          without a Qing or Chinese authority from that year (enwiki "Tibet (1912–1951)"). Nominal start 1913 (the 13th Dalai Lama's
          proclamation, 13 February 1913).
    | 'b' 1913, the Dalai Lama's return to Lhasa (January) and proclamation (February).
  D4 End of Tibet:
      'a' 1951 (I2 T1): the Seventeen Point Agreement (23 May 1951; accepted by the Dalai Lama 24 October 1951) ended Tibet's
          foreign relations; the PLA entered Lhasa (October 1951). Nominal end 1959 (the Ganden Phodrang government in Lhasa).
    | 'b' 1950, the PLA's capture of Chamdo (October 1950).

Run from the repo root:  python changes/S101_G01_B12.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S101_{k}', 'a') for k in ('D1', 'D2', 'D3', 'D4')}
QING0 = {'a': 1616, 'b': 1587}[SW['D1']]
KYA = SW['D2'] == 'a'
BOGD1_END = 1919 if KYA else 1915
TIB0 = {'a': 1912, 'b': 1913}[SW['D3']]
TIB1 = {'a': 1951, 'b': 1950}[SW['D4']]
d = Data('.', session='S101')
W = 'enwiki'
QING, TAI, EMPJ, BOGD, ROC, TIB, MPR = ('P00831', 'P01006', 'P01032', 'P01061', 'P01062', 'P01063', 'P01092')
MING, NY, PRC, ROCT, JAPAN, MONG, JOS, EDO = ('P00664', 'P00663', 'P01138', 'P01139', 'P01127', 'P01329', 'P00681', 'P00816')
ALL = (QING, TAI, EMPJ, BOGD, ROC, TIB, MPR)
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')

for args in [
        ('hummel_ecp', 'Arthur W. Hummel (ed.), Eminent Chinese of the Ch\'ing Period (1943–1944), entry "Nurhaci" (Fang Chao-ying): the Ming title of Dragon-Tiger General (1595), yearly tribute to the Ming court, Kundulun Khan (1606)',
         'https://en.wikisource.org/wiki/Eminent_Chinese_of_the_Ch%27ing_Period/Nurhaci', '2026-11-10', 'Read through a Wikisource mirror extract'),
        ('miele2016', 'Matteo Miele, Mongolian Independence and the British: Geopolitics and Diplomacy in High Asia, 1911–1916 (E-International Relations, 2016), chapter "The British and the Kyakhta Accords": articles 2–7 of the treaty of 7 June 1915',
         'https://www.e-ir.info/2022/08/19/the-british-and-the-kyakhta-accords/', '2026-11-10', 'Read through the publisher\'s excerpt'),
        ('webjapan_flag', 'Web Japan (Ministry of Foreign Affairs of Japan), "National Flag and Anthem: modern symbols with historical roots": Proclamation No. 57 (1870); the Hinomaru first flown at government buildings in 1872',
         'https://www.az.emb-japan.go.jp/files/000180851.pdf', '2026-11-10', 'Read through the search extract'),
        ('nso_mongolia', 'National Statistics Office of Mongolia / news.mn, "Mongolia\'s population": the census of 1918 under a decree of the Bogd Khan (647,500 Mongols, about 100,000 Chinese and 5,000 Russians); censuses of 1935, 1944, 1956, 1963, 1969, 1979 and 1989 (IHSN catalogue)',
         'https://news.mn/en/?p=786069', '2026-11-10', 'Read through the search extracts')]:
    d.add_source(*args)

# ------------------------------------------------------------------ 1. names, enwiki titles, founders
for pid, t in [(QING, 'Qing dynasty'), (TAI, 'Taiping Heavenly Kingdom'), (EMPJ, 'Empire of Japan'), (BOGD, 'Bogd Khanate of Mongolia'),
               (ROC, 'Republic of China (1912–1949)'), (TIB, 'Tibet (1912–1951)'), (MPR, "Mongolian People's Republic")]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(MPR, founder_en='Mongolian People\'s Revolutionary Party (first constitution, 1924)', founder_zh='蒙古人民革命党（1924年首部宪法）', source='enwiki',
             note_en='Founder changed from Tseren-Ochiryn Dambadorj (party chairman 1924–1928) to the party and the First Great Khural that proclaimed the republic (S101).',
             note_zh='创建者由丹巴道尔吉（1924—1928年党主席）改为宣布共和国之党与第一届国家大呼拉尔（S101）。')
d.set_polity(TIB, founder_en='13th Dalai Lama (Thubten Gyatso)', founder_zh='十三世达赖喇嘛（土登嘉措）', source='enwiki')
NAMES = [
    (QING, 'alternative', 'Daicing Gurun', '大清国', 1636, 1912, 'The Manchu name of the Great Qing', '大清之满文国号'),
    (EMPJ, 'official', 'Empire of Great Japan', '大日本帝国', 1868, 1945, 'Dai Nippon Teikoku, the name in the Meiji Constitution and in treaties (fixed in official use from 1936); "Dai Nippon" and "Nippon Teikoku" also used', '大日本帝国（Dai Nippon Teikoku），明治宪法与条约所用国号（1936年起统一于官方用语）；亦作“大日本”“日本帝国”'),
    (EMPJ, 'historiographic', 'Imperial Japan', '帝国日本', '', '', 'Common historiographic name for Japan 1868–1945', '史学通称1868—1945年之日本'),
    (BOGD, 'official', 'Mongolian State', '蒙古国', '', '', 'Mongol Uls, the state\'s own name (1911–1924); enwiki "Great Mongolian State"', '蒙古国（Mongol Uls），国家自称（1911—1924年）；英文维基作“大蒙古国”'),
    (BOGD, 'historiographic', 'Autonomous Outer Mongolia', '外蒙古自治', 1915, 1919, 'Name of the Kyakhta treaty period in Chinese and Russian usage', '恰克图条约时期之中俄称谓'),
    (BOGD, 'alternative', 'Theocratic Mongolia', '神权蒙古', '', '', 'Name used in Mongolian historiography for the Bogd Khan\'s state', '蒙古史学对博克多汗政权之称谓'),
    (ROC, 'historiographic', 'Beiyang government', '北洋政府', 1912, 1928, 'The internationally recognised government at Beijing (1912–1928)', '北京之国际承认政府（1912—1928年）'),
    (ROC, 'historiographic', 'Nationalist government', '国民政府', 1928, 1948, 'The Kuomintang government at Nanjing (and Chongqing 1937–1946) from the reunification of 1928 to the constitution of 1947–1948; it began at Guangzhou in 1925', '国民党政府，1928年统一至1947—1948年行宪（1937—1946年驻重庆）；1925年成立于广州'),
    (ROC, 'alternative', 'Empire of China', '中华帝国', 1915, 1916, 'Yuan Shikai\'s monarchy (proclaimed 12 December 1915, abolished 22 March 1916); a phase of the republic (screening C161)', '袁世凯之帝制（1915年12月12日接受、1916年3月22日撤销）；共和国之一阶段（筛选C161）'),
    (TIB, 'alternative', 'Ganden Phodrang', '甘丹颇章', '', '', 'The Dalai Lamas\' government, named after their palace at Drepung', '达赖喇嘛政府，以哲蚌寺甘丹颇章宫得名'),
    (MPR, 'official', 'Mongolian People\'s Republic', '蒙古人民共和国', 1924, 1990, 'Bügd Nairamdakh Mongol Ard Uls (BNMAU)', '蒙古人民共和国（BNMAU）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    if typ != 'official' or not any(n['polity_id'] == pid and n['name_type'] == 'official' and n['name_en'] == en for n in d.t['polity_names']):
        s_, e_ = s, e
        if pid == TIB and s_:
            s_ = max(int(s_), TIB0)
        d.add_name(pid, typ, en, zh, start=s_, end=e_, source='enwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans
QING_HEAD = {1616: ('From Nurhaci\'s proclamation as khan of the (Later) Jin at Hetu Ala (17 February 1616; enwiki "Nurhaci", Hummel). Before 1616 he had united the Jianzhou Jurchen as a holder of Ming offices (assistant commissioner-in-chief 1589, Dragon-Tiger General 1595) who brought tribute to Beijing in person; he renounced the Ming with the Seven Grievances (1618) (S101 D1 a). ',
                    '自努尔哈赤于赫图阿拉称（后）金汗（1616年2月17日；英文维基“努尔哈赤”条、Hummel）起。1616年以前，努尔哈赤以明朝官职（1589年都督佥事、1595年龙虎将军）统一建州女真，并亲赴北京朝贡；1618年以“七大恨”叛明（S101 D1 a）。'),
             1587: ('From Nurhaci\'s seat at Fe Ala (1587), where he issued his own laws while uniting the Jianzhou Jurchen with his own army (S101 D1 b, I1 as for the Ming in 1356 and the late-Tang regimes); he still held Ming offices (assistant commissioner-in-chief 1589, Dragon-Tiger General 1595) and brought tribute to Beijing, a nominal submission. Proclaimed khan of the (Later) Jin at Hetu Ala (1616) and renounced the Ming (Seven Grievances, 1618). ',
                    '自努尔哈赤据费阿拉（1587年）、自定国政、以己军统一建州女真起（S101 D1 b，I1，同1356年之明与唐末诸政权）；其仍受明官职（1589年都督佥事、1595年龙虎将军）并赴京朝贡，属名义臣服。1616年于赫图阿拉称（后）金汗，1618年以“七大恨”叛明。')}[QING0]
d.set_span(QING, 1, start=QING0, certainty='probable' if QING0 == 1587 else '', source='enwiki;britannica;hummel_ecp', drop_phases=True,
           note_en=QING_HEAD[0] + 'Hong Taiji renamed the Jurchen Manchu (1635) and proclaimed the Great Qing (1636), a change of name and title without a new state form (R1 v1.19); the Qing took Beijing after the Battle of Shanhai Pass (1644). Ends with the abdication of the Xuantong Emperor (12 February 1912) under the Articles of Favourable Treatment. Nominal start: 1636 (proclamation of the Great Qing; 1644 for rule over China). Nominal end: 1924 (Puyi kept the imperial title inside the Forbidden City until his expulsion; the twelve-day Manchu Restoration of 1917 is recorded as an exclusion, screening C162). ' + T_A[0],
           note_zh=QING_HEAD[1] + '皇太极改女真为满洲（1635年）并建号大清（1636年），属更名改号而无新国家形态（R1 v1.19）；山海关之战（1644年）后清入北京。以宣统帝依《清室优待条件》退位（1912年2月12日）为终。名义起始：1636年（建号大清；1644年始统治中国）。名义终结：1924年（溥仪在紫禁城内保留帝号至被逐；1917年为期十二日之张勋复辟作为排除项记录，筛选C162）。' + T_A[1])
d.set_span(TAI, 1, source='enwiki;britannica',
           note_en='From Hong Xiuquan\'s proclamation of the Heavenly Kingdom of Great Peace at Jintian, Guiping (11 January 1851; Britannica gives 1 January 1851), with Yang Xiuqing as the East King directing the state; Nanjing taken as Tianjing (19 March 1853). Ends with the fall of Tianjing (19 July 1864) after Hong\'s death (1 June); Hong Tianguifu was captured in October 1864, and remnant armies fought on until 1866 (Britannica), which is not a nominal continuation of the state. ' + T_A[0],
           note_zh='自洪秀全于桂平金田宣告太平天国（1851年1月11日；大英百科作1月1日）起，东王杨秀清主持国政；1853年3月19日取南京为天京。洪秀全卒（6月1日）后天京陷落（1864年7月19日）而止；幼天王洪天贵福于1864年10月被俘，残部转战至1866年（大英百科），不属国家之名义延续。' + T_A[1])
d.set_span(EMPJ, 1, source='enwiki;britannica',
           note_en='From the restoration of imperial rule (3 January 1868) and the Boshin War; the Meiji Constitution (promulgated 1889, in force 29 November 1890). Ends 1945 (I2 T2): the Allied occupation from the surrender (2 September 1945) held supreme authority over the government until 1952 (standards I2: Japan 1945–1952). Nominal end: 1947 (the Meiji Constitution stayed formally in force until the Constitution of Japan, 3 May 1947). The state of Japan from 1952 is P01127. ' + T_A[0],
           note_zh='自王政复古（1868年1月3日）与戊辰战争起；明治宪法（1889年颁布，1890年11月29日施行）。1945年止（I2 T2）：自投降（1945年9月2日）起盟军占领当局握有对政府之最高权力至1952年（标准I2：日本1945—1952年）。名义终结：1947年（明治宪法形式上施行至《日本国宪法》生效，1947年5月3日）。1952年起之日本国为P01127。' + T_A[1])
KYA_TXT = ('The Treaty of Kyakhta (7 June 1915) recognised Chinese suzerainty and barred Mongolia from political and territorial treaties, while China and Russia recognised its autonomy; the Chinese commissioner at Urga had an escort of 200 and no administrative power, and Outer Mongolia stayed effectively outside Chinese control (Miele 2016; enwiki), so the treaty is a phase boundary, not an end (S101 D2 a). ',
           '《恰克图条约》（1915年6月7日）承认中国宗主权，禁止蒙古缔结政治及领土条约，中俄则承认其自治；中国驻库伦大员卫队不过二百人，无行政之权，外蒙古实际仍在中国控制之外（Miele 2016；英文维基），故条约为阶段分界而非终结（S101 D2 a）。')
if KYA:
    d.set_span(BOGD, 1, end=1919, source='enwiki;miele2016',
               note_en='From the declaration of independence at Niislel Khüree (Urga) and the enthronement of the 8th Jebtsundamba Khutughtu as Bogd Khan (29 December 1911), after the Qing amban was expelled. ' + KYA_TXT[0] + 'Ends 1919, when Chinese troops under Xu Shuzheng occupied Urga and forced the cancellation of autonomy (November 1919). ' + T_A[0],
               note_zh='自驱逐清朝办事大臣后于京都库伦宣布独立、八世哲布尊丹巴呼图克图即博克多汗位（1911年12月29日）起。' + KYA_TXT[1] + '1919年徐树铮率军占领库伦、迫使撤销自治（1919年11月）而止。' + T_A[1])
else:
    d.set_span(BOGD, 1, end=1915, certainty='disputed', source='enwiki;miele2016', drop_phases=True,
               note_en='From the declaration of independence at Niislel Khüree (Urga) and the enthronement of the 8th Jebtsundamba Khutughtu as Bogd Khan (29 December 1911). Ends 1915 (S101 D2 b, I2 T1): the Treaty of Kyakhta (7 June 1915) recognised Chinese suzerainty and barred Mongolia from political and territorial treaties. Nominally continued as autonomous Outer Mongolia until the Chinese occupation (November 1919). ' + T_A[0],
               note_zh='自京都库伦宣布独立、八世哲布尊丹巴呼图克图即博克多汗位（1911年12月29日）起。1915年止（S101 D2 b，I2 T1）：《恰克图条约》（1915年6月7日）承认中国宗主权，禁止蒙古缔结政治及领土条约。名义上以自治外蒙古延续至中国占领（1919年11月）。' + T_A[1])
GAP0 = BOGD1_END
d.set_span(BOGD, 2, source='enwiki;britannica',
           note_en=(f'After a gap ({GAP0}–1921: ' + ('the Chinese occupation under Xu Shuzheng and the cancellation of autonomy' if KYA else 'autonomy under the Treaty of Kyakhta (I2 T1) and then the Chinese occupation') + '), the Bogd Khan was restored by Baron Ungern-Sternberg\'s troops (22 February 1921) with Jalkhanz Khutagt Damdinbazar as prime minister; one polity per §3.3 (S12). The People\'s Government of the Mongolian People\'s Party, formed at Kyakhta (March 1921), entered Niislel Khüree with the Red Army (6–11 July 1921) and kept the Bogd Khan as a limited monarch (oath agreement, November 1921). Ends with the first constitution of the Mongolian People\'s Republic (26 November 1924), after the Bogd Khan\'s death (20 May 1924). ' + T_A[0]),
           note_zh=(f'经中断（{GAP0}—1921年：' + ('徐树铮占领与撤销自治' if KYA else '恰克图条约下之自治（I2 T1），继以中国占领') + '）后，恩琴男爵之军队恢复博克多汗（1921年2月22日），以札勒堪札呼图克图达木丁巴扎尔为总理；依§3.3视为同一政权（S12）。蒙古人民党于恰克图组建之人民政府（1921年3月）随红军进入京都库伦（1921年7月6—11日），保留博克多汗为有限君主（1921年11月誓约）。博克多汗卒（1924年5月20日）后，以蒙古人民共和国首部宪法（1924年11月26日）为终。' + T_A[1]))
d.set_span(ROC, 1, source='enwiki;britannica',
           note_en='From the inauguration of Sun Yat-sen as provisional president at Nanjing (1 January 1912), after the Wuchang Uprising (10 October 1911); Yuan Shikai\'s Beiyang government at Beijing from March 1912. Rival governments of the same republic (v1.9) are phases, not polities: the Guangzhou military governments (1917–1925) and the Nationalist government (Guangzhou 1925, Wuhan and Nanjing 1927), which reunited the country in 1928 (screening C164). Ends 1949: the government lost the mainland and moved to Taipei (7 December 1949); the Republic of China on Taiwan is P01139 and the People\'s Republic P01138. ' + T_A[0],
           note_zh='自武昌起义（1911年10月10日）后孙中山于南京就任临时大总统（1912年1月1日）起；1912年3月起为北京袁世凯之北洋政府。同一共和国之对立政府（v1.9）为阶段而非政权：广州军政府（1917—1925年）与国民政府（1925年广州，1927年武汉、南京），后者于1928年统一全国（筛选C164）。1949年止：政府失去大陆、迁往台北（1949年12月7日）；台湾之中华民国为P01139，中华人民共和国为P01138。' + T_A[1])
TIB_HEAD = {1912: ('From the surrender of the Qing garrison in Lhasa under the Three-Point Agreement (12 August 1912), after the fall of the Qing; the Qing amban and troops left by January 1913 (S101 D3 a). Nominal start: 1913 (the 13th Dalai Lama\'s return to Lhasa in January and his proclamation of 13 February 1913). ',
                   '自清朝灭亡后拉萨清军依《三点协议》投降（1912年8月12日）起；清朝驻藏大臣与军队于1913年1月前撤离（S101 D3 a）。名义起始：1913年（十三世达赖喇嘛1月返回拉萨，2月13日发布文告）。'),
            1913: ('From the 13th Dalai Lama\'s return to Lhasa (January 1913) and his proclamation of 13 February 1913, after the Qing garrison had surrendered (August 1912) and left (S101 D3 b). ',
                   '自十三世达赖喇嘛返回拉萨（1913年1月）并于1913年2月13日发布文告起；此前清军已投降（1912年8月）并撤离（S101 D3 b）。')}[TIB0]
TIB_TAIL = {1951: ('Ends 1951 (I2 T1): the Seventeen Point Agreement (23 May 1951, accepted by the Dalai Lama on 24 October 1951) placed Tibet\'s foreign relations under the People\'s Republic, after the PLA took Chamdo (October 1950); the PLA entered Lhasa in October 1951 (S101 D4 a). Nominal end: 1959 (the Ganden Phodrang government in Lhasa until the uprising of March 1959). ',
                   '1951年止（I2 T1）：解放军攻取昌都（1950年10月）后，《十七条协议》（1951年5月23日签订，达赖喇嘛于1951年10月24日认可）将西藏对外事务归于中华人民共和国；1951年10月解放军进入拉萨（S101 D4 a）。名义终结：1959年（甘丹颇章政府在拉萨延续至1959年3月之事件）。'),
            1950: ('Ends 1950 (S101 D4 b): the PLA\'s capture of Chamdo (6–19 October 1950) destroyed the Tibetan army in Kham; the Seventeen Point Agreement followed (23 May 1951). Nominal end: 1959 (the Ganden Phodrang government in Lhasa until March 1959). ',
                   '1950年止（S101 D4 b）：解放军攻取昌都（1950年10月6—19日），歼灭康区藏军；继以《十七条协议》（1951年5月23日）。名义终结：1959年（甘丹颇章政府在拉萨延续至1959年3月）。')}[TIB1]
d.set_span(TIB, 1, start=TIB0, end=TIB1, source='enwiki', certainty='probable', drop_phases=True,
           note_en=TIB_HEAD[0] + 'The Dalai Lama\'s government ruled Ü-Tsang and western Kham with its own army, revenue and foreign dealings (Simla Convention with Britain 1914, treaty with Mongolia 1913); the Republic of China claimed Tibet as part of China and kept an office in Lhasa from 1934, and no state recognised Tibet\'s independence (I1: de facto independence, as described in enwiki "Tibet (1912–1951)"). ' + TIB_TAIL[0] + 'The status of Tibet in this period is disputed; the dates record de facto government only. ' + T_A[0] + ' Certainty probable. Only Wikipedia was read for this record.',
           note_zh=TIB_HEAD[1] + '达赖喇嘛政府以自有军队、财政与对外交往（1914年与英国订西姆拉条约，1913年与蒙古订约）统治卫藏与康区西部；中华民国主张西藏为中国一部分，1934年起在拉萨设办事处，无任何国家承认西藏独立（I1：事实独立，据英文维基“西藏（1912—1951）”条所述）。' + TIB_TAIL[1] + '此期西藏之地位有争议；本条日期仅记事实上之政府。' + T_A[1] + '确定性为“可能”。此记载仅据维基百科。')
d.set_span(MPR, 1, source='enwiki',
           note_en='Mongolian People\'s Republic from the first constitution (26 November 1924), after the death of the Bogd Khan. Ends 1990: the constitutional amendments of May 1990 deleted the MPRP\'s leading role (v1.14 (1)) and in the same act created the presidency and the State Little Khural, a new head-of-state order, so the state was re-founded (v1.20, S60 D4). The People\'s Party dated the revolution, and later the state, from 1921 (People\'s Government, July 1921), a phase of the Bogd Khanate here. ' + T_A[0] + ' Only Wikipedia was read for this record.',
           note_zh='博克多汗卒后，以首部宪法（1924年11月26日）建立蒙古人民共和国。1990年止：1990年5月宪法修正删除人民革命党之领导地位（v1.14（1）），并同时设总统与国家小呼拉尔，元首体制更新，故国家重建（v1.20，S60 D4）。人民党将革命及后来之国家溯至1921年（1921年7月人民政府），在此为博克多汗国之一阶段。' + T_A[1] + '此记载仅据维基百科。')

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
def rp(pid, phases):
    PH[pid] = d.rephase(pid, phases, source='enwiki')
QPH = []
if QING0 == 1587:
    QPH.append(P(1587, 1616, 'Nurhaci\'s Jianzhou state', '努尔哈赤之建州政权', 'From Nurhaci\'s seat at Fe Ala (1587): the conquest of the Jianzhou and Hada Jurchen, the Manchu script (1599), the banner companies (1601) and the move to Hetu Ala (1603), under Ming titles and tribute.',
                 '自努尔哈赤据费阿拉（1587年）起：征服建州与哈达等部，创制满文（1599年），编牛录（1601年），迁赫图阿拉（1603年），仍受明官职并朝贡。'))
QPH += [P(1616, 1644, 'Later Jin and the Qing in Manchuria', '后金与入关前之清', 'From Nurhaci\'s proclamation as khan (1616): the Seven Grievances (1618), victory at Sarhu (1619), Mukden as capital (1625), the proclamation of the Great Qing (1636) and the conquest of Joseon (1637), until the Battle of Shanhai Pass (1644).',
              '自努尔哈赤称汗（1616年）起：七大恨（1618年），萨尔浒之战（1619年），定都盛京（1625年），建号大清（1636年），征服朝鲜（1637年），至山海关之战（1644年）止。'),
        P(1644, 1683, 'Conquest of China', '入关与平定中国', 'From the Battle of Shanhai Pass (1644): Dorgon\'s regency, the wars with the Southern Ming and Zheng, the coastal evacuation, the Revolt of the Three Feudatories (1673–1681), until the conquest of Taiwan after the Battle of Penghu (1683).',
              '自山海关之战（1644年）起：多尔衮摄政，与南明及郑氏之战，迁界，三藩之乱（1673—1681年），至澎湖之战后收台湾（1683年）止。'),
        P(1683, 1735, 'Kangxi and Yongzheng', '康熙、雍正时期', 'From the conquest of Taiwan (1683): the Treaty of Nerchinsk (1689), the wars with Galdan and Khalkha\'s submission (1691), the expedition to Tibet (1720), and Yongzheng\'s Grand Council and fiscal reforms.',
              '自收台湾（1683年）起：尼布楚条约（1689年），征噶尔丹与喀尔喀归附（1691年），入藏（1720年），雍正设军机处与财政改革。'),
        P(1735, 1796, 'Reign of Qianlong', '乾隆时期', 'From the accession of Qianlong (1735): the Ten Great Campaigns, the conquest of Dzungaria and Altishahr (1755–1759), the Canton System (1757) and the Siku Quanshu, until his abdication (1796).',
              '自乾隆即位（1735年）起：十全武功，平定准噶尔与回部（1755—1759年），一口通商（1757年），《四库全书》，至其禅位（1796年）止。'),
        P(1796, 1850, 'Jiaqing and Daoguang', '嘉庆、道光时期', 'From the accession of Jiaqing (1796): the White Lotus Rebellion (1794–1804), the fall of Heshen (1799), the opium trade and the First Opium War with the Treaty of Nanking (1842).',
              '自嘉庆即位（1796年）起：白莲教起义（1794—1804年），和珅伏诛（1799年），鸦片贸易，第一次鸦片战争与《南京条约》（1842年）。'),
        P(1850, 1861, 'Taiping Rebellion and the Second Opium War', '太平天国与第二次鸦片战争', 'From the accession of Xianfeng (1850): the Taiping Rebellion, the Nian, the Second Opium War, the burning of the Old Summer Palace and the cession of Outer Manchuria (1858–1860).',
              '自咸丰即位（1850年）起：太平天国，捻军，第二次鸦片战争，火烧圆明园，割让外东北（1858—1860年）。'),
        P(1861, 1895, 'Tongzhi Restoration and Self-Strengthening', '同治中兴与洋务运动', 'From the Xinyou coup (1861): the regency of the empresses dowager, the end of the Taiping, the Self-Strengthening Movement, the reconquest of Xinjiang (1877), until defeat in the First Sino-Japanese War (1895).',
              '自辛酉政变（1861年）起：两宫垂帘，平定太平天国，洋务运动，收复新疆（1877年），至甲午战败（1895年）止。'),
        P(1895, 1912, 'Late Qing reforms and revolution', '清末新政与辛亥革命', 'From the Treaty of Shimonoseki (1895): the Hundred Days\' Reform (1898), the Boxer War (1900), the New Policies and the end of the examinations (1905), until the Xinhai Revolution and the abdication (1912).',
              '自《马关条约》（1895年）起：戊戌变法（1898年），庚子之役（1900年），新政与废科举（1905年），至辛亥革命与退位（1912年）止。')]
rp(QING, QPH)
rp(TAI, [P(1851, 1856, 'Jintian to the Tianjing incident', '金田起义至天京事变', 'Short phase: the early Taiping state directed by Yang Xiuqing, a period of its own in historiography, ended by the Tianjing incident. From the Jintian Uprising (1851): the march from Guangxi, the capture of Nanjing as Tianjing (1853), the Northern and Western Expeditions, until the Tianjing incident (1856).',
               '短阶段：杨秀清主持之前期太平天国，史学自成一期，以天京事变终。自金田起义（1851年）起：出广西，取南京为天京（1853年），北伐与西征，至天京事变（1856年）止。'),
         P(1856, 1864, 'After the Tianjing incident', '天京事变之后', 'Short phase: after the killing of the effective ruler the state was run by Hong Xiuquan\'s kinsmen, a period of its own. From the Tianjing incident (1856), when Yang Xiuqing and Wei Changhui were killed and Shi Dakai left: Hong Rengan\'s administration, Li Xiucheng\'s eastern campaigns (1860–1861), until the fall of Tianjing (1864).',
               '短阶段：实际统治者被杀后由洪氏宗亲主政，自成一期。自天京事变（1856年）杨秀清、韦昌辉被杀、石达开出走起：洪仁玕总理朝政，李秀成东征（1860—1861年），至天京陷落（1864年）止。')])
rp(EMPJ, [P(1868, 1890, 'Meiji Restoration', '明治维新', 'From the restoration of imperial rule (1868): the Boshin War, the abolition of the domains (1871), conscription and the land tax, the Satsuma Rebellion (1877), until the Meiji Constitution took effect (1890).',
                '自王政复古（1868年）起：戊辰战争，废藩置县（1871年），征兵与地租改正，西南战争（1877年），至明治宪法施行（1890年）止。'),
          P(1890, 1912, 'Meiji constitutional era', '明治宪政时期', 'From the first Imperial Diet (1890): the First Sino-Japanese War and Taiwan (1895), the Anglo-Japanese Alliance (1902), the Russo-Japanese War (1904–1905) and the annexation of Korea (1910).',
                '自第一届帝国议会（1890年）起：甲午战争与割取台湾（1895年），英日同盟（1902年），日俄战争（1904—1905年），吞并朝鲜（1910年）。'),
          P(1912, 1932, 'Taishō and early Shōwa', '大正与昭和初期', 'From the accession of Taishō (1912): the First World War and the South Seas Mandate, party cabinets and universal male suffrage (1925), the Great Kantō earthquake (1923), until the end of party government (1932).',
                '自大正天皇即位（1912年）起：第一次世界大战与南洋委任统治，政党内阁与男子普选（1925年），关东大地震（1923年），至政党政治终结（1932年）止。'),
          P(1932, 1945, 'Militarism and war', '军国主义与战争', 'From the May 15 Incident (1932): military dominance of government, the war with China from 1937, the Imperial Rule Assistance Association (1940) and the Pacific War, until the surrender (1945).',
                '自五一五事件（1932年）起：军部主导政府，1937年起全面侵华，大政翼赞会（1940年），太平洋战争，至投降（1945年）止。')])
BPH = [P(1911, 1915, 'Independence to Kyakhta', '独立至恰克图条约', 'Short phase: the years of full independence before the Treaty of Kyakhta changed the state\'s international status (S101 D2). From the declaration of independence (1911): the Bogd Khan\'s theocratic government, the capture of Khovd (1912), the campaign in Inner Mongolia (1913) and the Russo-Mongolian agreements, until the Treaty of Kyakhta (1915).',
             '短阶段：《恰克图条约》改变国家国际地位以前之完全独立时期（S101 D2）。自宣布独立（1911年）起：博克多汗之神权政府，攻克科布多（1912年），出兵内蒙古（1913年），俄蒙协约，至《恰克图条约》（1915年）止。')]
if KYA:
    BPH.append(P(1915, 1919, 'Autonomy under the Kyakhta treaty', '恰克图条约下之自治', 'Short phase: autonomy under nominal Chinese suzerainty (S101 D2 a). From the Treaty of Kyakhta (1915): autonomy under nominal Chinese suzerainty, the 1918 census, and the loss of Russian backing after 1917, until the Chinese occupation (1919).',
                 '短阶段：名义中国宗主权下之自治（S101 D2 a）。自《恰克图条约》（1915年）起：名义中国宗主权下之自治，1918年人口调查，1917年后失去俄国支持，至中国占领（1919年）止。'))
BPH.append(P(1921, 1924, 'Restoration and the People\'s Government', '复位与人民政府', 'Short phase: the span after a gap (Ph2 c). From the restoration of the Bogd Khan (1921): Ungern-Sternberg\'s rule in Urga, the People\'s Government of July 1921 with the Bogd Khan as limited monarch, until his death and the republic (1924).',
             '短阶段：空缺后之存续区间（Ph2 c）。自博克多汗复位（1921年）起：恩琴据库伦，1921年7月人民政府以博克多汗为有限君主，至其去世与建立共和国（1924年）止。'))
rp(BOGD, BPH)
rp(ROC, [P(1912, 1916, 'Founding and Yuan Shikai', '建国与袁世凯时期', 'Short phase: ends with a change of government type (Ph2 a) at Yuan Shikai\'s death. From the provisional government at Nanjing (1912): Yuan Shikai\'s presidency at Beijing, the Second Revolution (1913), his dissolution of parliament and the Empire of China (1915–1916), until his death (1916).',
               '短阶段：止于袁世凯去世时之政体变更（Ph2 a）。自南京临时政府（1912年）起：袁世凯于北京任大总统，二次革命（1913年），解散国会与洪宪帝制（1915—1916年），至其去世（1916年）止。'),
         P(1916, 1928, 'Warlord era', '北洋军阀时期', 'From Yuan Shikai\'s death (1916): Beiyang governments made by the warlord cliques, the rival governments at Guangzhou from 1917, the May Fourth Movement (1919) and the Northern Expedition, until the reunification (1928).',
               '自袁世凯去世（1916年）起：北洋军阀派系轮替执政，1917年起广州对立政府，五四运动（1919年），北伐，至统一（1928年）止。'),
         P(1928, 1937, 'Nanjing decade', '南京十年', 'Short phase: begins with a change of government type (Ph2 a), the established Nanjing decade. From the reunification under the Nationalist government (1928): one-party tutelage, the loss of Manchuria (1931–1932), the campaigns against the Communists and the currency reform (1935), until the war with Japan (1937).',
               '短阶段：始于政体变更（Ph2 a），即史称之南京十年。自国民政府统一（1928年）起：一党训政，东北沦陷（1931—1932年），围剿共产党，法币改革（1935年），至全面抗战（1937年）止。'),
         P(1937, 1945, 'War of Resistance against Japan', '抗日战争时期', 'Short phase: the war years, a period of their own in historiography (Ph5, v1.37). From the Marco Polo Bridge Incident (1937): the loss of the eastern cities, the government at Chongqing, the Second United Front and the alliance with the Western powers (1941), until Japan\'s surrender (1945).',
               '短阶段：战争年代，史学自成一期（Ph5，v1.37）。自卢沟桥事变（1937年）起：东部城市沦陷，政府迁重庆，第二次国共合作，1941年与西方结盟，至日本投降（1945年）止。'),
         P(1945, 1949, 'Civil war and the constitution', '内战与行宪', 'Short phase: the civil war years, a period of their own in historiography (Ph5, v1.37). From Japan\'s surrender (1945): the recovery of Taiwan and the occupied provinces, the civil war with the Communists, the constitution (1947) and hyperinflation, until the loss of the mainland (1949).',
               '短阶段：内战年代，史学自成一期（Ph5，v1.37）。自日本投降（1945年）起：收复台湾与沦陷区，国共内战，行宪（1947年），恶性通胀，至失去大陆（1949年）止。')])
REGENCY0 = 1934
rp(TIB, [P(TIB0, REGENCY0, 'Rule of the 13th Dalai Lama', '十三世达赖喇嘛时期', ('From the departure of the Qing garrison (1912)' if TIB0 == 1912 else 'From the 13th Dalai Lama\'s return (1913)') + ': the Simla Convention (1914), the new army and the snow lion flag, the Sino-Tibetan war of 1917–1918, until the Dalai Lama\'s death (1933) and the regency.',
               ('自清军撤离（1912年）' if TIB0 == 1912 else '自十三世达赖喇嘛返藏（1913年）') + '起：西姆拉会议（1914年），新军与雪山狮子旗，1917—1918年藏汉战事，至达赖喇嘛圆寂（1933年）与摄政。'),
         P(REGENCY0, TIB1, 'Regency and the 14th Dalai Lama', '摄政与十四世达赖喇嘛时期', 'From the regency of Reting Rinpoche (1934): the Nationalist mission in Lhasa, the enthronement of the 14th Dalai Lama (1940), Taktra\'s regency and the Reting affair (1947), until ' + ('the Seventeen Point Agreement (1951).' if TIB1 == 1951 else 'the fall of Chamdo (1950).'),
               '自热振活佛摄政（1934年）起：国民政府驻藏办事处，十四世达赖喇嘛坐床（1940年），达扎摄政与热振事件（1947年），至' + ('《十七条协议》（1951年）止。' if TIB1 == 1951 else '昌都失守（1950年）止。'))])
rp(MPR, [P(1924, 1936, 'Founding to the New Turn', '建国至新转向政策', 'From the first constitution (1924): Ulaanbaatar renamed, Dambadorj\'s leadership, the leftist confiscations and collectivisation after the Seventh Party Congress (1928), the 1932 uprising and the New Turn Policy, until the fall of Genden (1936).',
               '自首部宪法（1924年）起：库伦改名乌兰巴托，丹巴道尔吉执政，党的七大（1928年）后左倾没收与集体化，1932年起义与新转向政策，至根登倒台（1936年）止。'),
         P(1936, 1952, 'Choibalsan\'s rule', '乔巴山统治时期', 'From Choibalsan\'s rise (1936): the Great Repression (1937–1939), Khalkhin Gol (1939), the constitution of 1940, the Cyrillic alphabet, the war against Japan and the independence referendum (1945), until his death (1952).',
               '自乔巴山掌权（1936年）起：大清洗（1937—1939年），哈拉哈河战役（1939年），1940年宪法，西里尔字母，对日作战与独立公投（1945年），至其去世（1952年）止。'),
         P(1952, 1990, 'Tsedenbal and Batmönkh', '泽登巴尔与巴特蒙赫时期', 'From Tsedenbal\'s premiership (1952): the collectivisation of herding (1959), UN membership (1961), the Sino-Soviet split, Darkhan and Erdenet, Batmönkh\'s reforms (1984) and the democratic protests of 1990.',
               '自泽登巴尔任总理（1952年）起：牧业集体化（1959年），加入联合国（1961年），中苏分裂，达尔汗与额尔登特，巴特蒙赫改革（1984年），1990年民主抗议。')])

# ------------------------------------------------------------------ 4. RULERS (enwiki ruler lists through search extracts; Britannica for the Qing emperors,
#     the Taiping leaders and the Meiji emperor; checked row by row, about 50 minutes)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.king', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki', acting=False):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src,
                       is_acting='true' if acting else 'false')
def ren(rid, src='enwiki', why='enwiki ruler list', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
    R(rid, source=src, reason=why)
def ok(rid, src='enwiki'):
    R(rid, source=src, reason='checked against the enwiki ruler list')
def rows_of(pid):
    return [r['ruler_id'] for r in sorted(d.rulers(pid), key=lambda r: (int(r['start'] or 0), r['ruler_id']))]
for tid, en, zh, g, nen, nzh in [
        ('title.silon', 'Silön', '司伦', 'n', 'Prime minister of the Ganden Phodrang government (srid blon), an office created in 1907; kept untranslated (A.4)', '甘丹颇章政府之首席噶伦（srid blon），1907年设；不译（A.4）'),
        ('title.beile' if QING0 == 1587 else None, 'Beile', '贝勒', 'm', 'Jurchen and Manchu chieftain or prince (Nurhaci before 1616)', '女真、满洲之部落首领或王公（1616年前之努尔哈赤）'),
        ('title.extraordinary_president', 'Extraordinary President', '非常大总统', 'n', 'Sun Yat-sen\'s title as head of the rival government at Guangzhou (1921–1922)', '孙中山任广州对立政府首脑时之称号（1921—1922年）'),
        ('title.chairman_of_the_council_of_peoples_commissars_mn', 'Chairman of the Council of People\'s Commissars', '人民委员会主席', 'n', 'Head of government of the Mongolian People\'s Republic until 1939 (in Mongolian usage often "Council of Ministers")', '蒙古人民共和国1939年以前之政府首脑（蒙古语中常称“部长会议”）')]:
    if tid:
        d.add_term('titles', id=tid, en=en, zh=zh, gender=g, note_en=nen, note_zh=nzh, source='enwiki')
EMP, KHAN = 'title.emperor', 'title.khan'

# Qing (Britannica and enwiki agree on the reigns; era-name alternative names after A.5)
for rid, alt_en, alt_zh in [('R015740', 'Emperor Taizu of Qing', '清太祖（天命）'), ('R015741', 'Emperor Taizong of Qing', '清太宗（天聪）'),
                            ('R015890', 'Emperor Taizong of Qing', '清太宗（崇德）'), ('R015892', 'Shunzhi Emperor', '清世祖（顺治）'),
                            ('R015893', 'Kangxi Emperor', '清圣祖（康熙）'), ('R015894', 'Yongzheng Emperor', '清世宗（雍正）'),
                            ('R015895', 'Qianlong Emperor', '清高宗（乾隆）'), ('R015896', 'Jiaqing Emperor', '清仁宗（嘉庆）'),
                            ('R015897', 'Daoguang Emperor', '清宣宗（道光）'), ('R015898', 'Xianfeng Emperor', '清文宗（咸丰）'),
                            ('R015899', 'Tongzhi Emperor', '清穆宗（同治）'), ('R015901', 'Guangxu Emperor', '清德宗（光绪）'),
                            ('R015902', 'Xuantong Emperor', '宣统帝')]:
    ren(rid, 'enwiki;britannica', 'era-name alternative name (A.5); reign checked against Britannica', alt_name_en=alt_en, alt_name_zh=alt_zh)
d.rename_ruler('R015740', note_en='Proclaimed khan of the (Later) Jin at Hetu Ala, 17 February 1616', note_zh='1616年2月17日于赫图阿拉称（后）金汗', source='enwiki', reason='note')
d.rename_ruler('R015890', note_en='Proclaimed the Great Qing and took the imperial title at Mukden (1636); died September 1643', note_zh='1636年于盛京建号大清、称帝；1643年9月卒', source='enwiki', reason='note')
d.rename_ruler('R015895', note_en='Abdicated in favour of Jiaqing (9 February 1796) but kept power as Retired Emperor until his death (1799)', note_zh='1796年2月9日禅位于嘉庆，仍以太上皇掌权至1799年去世', source='enwiki;britannica', reason='note')
d.rename_ruler('R015902', note_en='Abdicated 12 February 1912; kept his title inside the Forbidden City until 1924 (nominal end in the span note)', note_zh='1912年2月12日退位；在紫禁城内保留帝号至1924年（名义终结见存续区间注释）', source='enwiki', reason='note')
ok('R015891', 'enwiki;britannica')
d.rename_ruler('R015891', note_en='Prince Rui; co-regent with Jirgalang from 1643, sole regent from 1644 until his death (1650)', note_zh='睿亲王；1643年起与济尔哈朗共同辅政，1644年起独揽摄政至去世（1650年）', source='enwiki', reason='note')
R('R015900', title_id='title.empress_regent_shezhenghuangtaihou', end=1873, source='enwiki;britannica', reason='Cixi\'s first regency (with Ci\'an) for the Tongzhi Emperor, from the Xinyou coup to his majority')
d.rename_ruler('R015900', note_en='Regent from behind the screen with Empress Dowager Ci\'an after the Xinyou coup (1861) until Tongzhi\'s majority (1873)', note_zh='辛酉政变（1861年）后与慈安太后垂帘听政，至同治亲政（1873年）', source='enwiki', reason='note')
add(QING, 'Cixi', '慈禧', 1875, 1889, 'title.empress_regent_shezhenghuangtaihou', 'regent', alt_en='Empress Dowager Cixi', alt_zh='慈禧太后', nen='Second regency for the child Guangxu Emperor (with Ci\'an until 1881) until his majority (1889)', nzh='为幼年光绪帝再度垂帘（至1881年与慈安共同），至其亲政（1889年）', src='enwiki;britannica')
add(QING, 'Cixi', '慈禧', 1898, 1908, 'title.empress_regent_shezhenghuangtaihou', 'effective_ruler', alt_en='Empress Dowager Cixi', alt_zh='慈禧太后', nen='Took power back in the coup of 1898 that ended the Hundred Days\' Reform and confined Guangxu; ruled until her death (15 November 1908)', nzh='1898年政变终止百日维新、幽禁光绪，再度掌权至去世（1908年11月15日）', src='enwiki;britannica')
add(QING, 'Ci\'an', '慈安', 1861, 1881, 'title.empress_regent_shezhenghuangtaihou', 'regent', alt_en='Empress Dowager Ci\'an', alt_zh='慈安太后', nen='Co-regent with Cixi 1861–1873 and 1875–1881 (died 8 April 1881)', nzh='1861—1873年及1875—1881年与慈禧共同垂帘（1881年4月8日卒）')
add(QING, 'Oboi', '鳌拜', 1661, 1669, 'title.regent_shezheng', 'regent', nen='One of the four regents for the young Kangxi Emperor (with Sonin, Suksaha and Ebilun), dominant from 1667; arrested by Kangxi in 1669', nzh='康熙帝幼年四辅政大臣之一（与索尼、苏克萨哈、遏必隆），1667年后专权；1669年为康熙所擒')
add(QING, 'Hongli', '弘历', 1796, 1799, 'title.taishanghuang', 'effective_ruler', alt_en='Qianlong Emperor', alt_zh='清高宗（乾隆）', nen='Retired Emperor who kept control of government until his death (7 February 1799)', nzh='以太上皇身份掌握朝政至去世（1799年2月7日）', src='enwiki;britannica')
add(QING, 'Zaifeng', '载沣', 1908, 1911, 'title.regent', 'regent', alt_en='Prince Chun', alt_zh='醇亲王', nen='Prince Regent for his son Puyi until December 1911', nzh='为其子溥仪摄政，至1911年12月')
add(QING, 'Yikuang', '奕劻', 1911, 1911, 'title.prime_minister_neigezonglidachen', 'head_of_government', alt_en='Prince Qing', alt_zh='庆亲王', nen='Head of the "royal cabinet" (May–November 1911)', nzh='“皇族内阁”总理大臣（1911年5—11月）')
add(QING, 'Yuan Shikai', '袁世凯', 1911, 1912, 'title.prime_minister_neigezonglidachen', 'head_of_government', nen='Prime minister from November 1911; negotiated the abdication (February 1912)', nzh='1911年11月起任内阁总理大臣；促成清帝退位（1912年2月）', src='enwiki;britannica')
if QING0 == 1587:
    add(QING, 'Nurhaci', '努尔哈赤', 1587, 1616, 'title.beile', 'monarch', cert='probable', nen='Chieftain of the Jianzhou Jurchen at Fe Ala (1587) and Hetu Ala (1603), holding Ming titles (S101 D1 b)', nzh='建州女真首领，驻费阿拉（1587年）、赫图阿拉（1603年），受明官职（S101 D1 b）', src='enwiki;hummel_ecp')

# Taiping (Britannica: Yang Xiuqing organised the state and its strategy; Hong Rengan prime minister from 1859)
ren('R018535', 'enwiki;britannica', 'Britannica: proclaimed Tianwang 1851; died 1 June 1864', note_en='Proclaimed Heavenly King at Jintian (11 January 1851); died 1 June 1864', note_zh='1851年1月11日于金田称天王；1864年6月1日卒')
ren('R018536', 'enwiki;britannica', 'Britannica: installed by his father before June 1864; captured October 1864', note_en='Young Heavenly King from June 1864; captured in Jiangxi (25 October) and executed (18 November 1864)', note_zh='1864年6月起为幼天王；10月25日于江西被俘，11月18日被杀')
add(TAI, 'Yang Xiuqing', '杨秀清', 1851, 1856, 'title.king_wang', 'effective_ruler', alt_en='East King', alt_zh='东王', nen='Directed the state and its armies, speaking as the voice of God; killed in the Tianjing incident (September 1856)', nzh='代天父传言，总揽军政；天京事变中被杀（1856年9月）', src='enwiki;britannica')
add(TAI, 'Hong Rengan', '洪仁玕', 1859, 1864, 'title.premier', 'head_of_government', alt_en='Shield King', alt_zh='干王', nen='Head of the administration from 1859; author of the reform programme "A New Treatise on Aids to Administration"', nzh='1859年起总理朝政；著《资政新篇》', src='enwiki;britannica')

# Empire of Japan (emperors: Britannica; prime ministers: enwiki list; family name first, as in the other Japanese rows)
for rid in rows_of(EMPJ):
    ok(rid, 'enwiki')
for rid, en in [('R018995', 'Hirota Kōki'), ('R018996', 'Hayashi Senjūrō'), ('R018997', 'Konoe Fumimaro'), ('R018998', 'Hiranuma Kiichirō'),
                ('R018999', 'Abe Nobuyuki'), ('R019000', 'Yonai Mitsumasa'), ('R019001', 'Konoe Fumimaro'), ('R019002', 'Tōjō Hideki'),
                ('R019003', 'Koiso Kuniaki'), ('R019004', 'Suzuki Kantarō')]:
    ren(rid, 'enwiki', 'name in Japanese order (family name first), as the other Japanese rows', name_en=en)
d.rename_ruler('R018961', note_en='Emperor from 1867; the restoration of imperial rule (3 January 1868)', note_zh='1867年即位；王政复古（1868年1月3日）', source='enwiki', reason='note')
R('R018961', source='enwiki;britannica', reason='Britannica: reigned 1867–1912')
add(EMPJ, 'Sanjō Sanetomi', '三条实美', 1871, 1885, 'title.daijo_daijin', 'head_of_government', nen='Chancellor of the Realm (Daijō-daijin) until the cabinet system (December 1885)', nzh='太政大臣，至内阁制度建立（1885年12月）')
add(EMPJ, 'Hirohito', '裕仁', 1921, 1926, 'title.regent_shezheng', 'regent', alt_en='Crown Prince Hirohito', alt_zh='皇太子裕仁', nen='Prince Regent (Sesshō) for the ailing Taishō Emperor from 25 November 1921', nzh='1921年11月25日起为病中之大正天皇摄政', src='enwiki;britannica')
add(EMPJ, 'Higashikuni Naruhiko', '东久迩宫稔彦王', 1945, 1945, 'title.prime_minister_neigezonglidachen', 'head_of_government', nen='Prime minister from 17 August 1945; signed for the surrender period (the occupation began 2 September 1945)', nzh='1945年8月17日起任首相；投降时期内阁（占领自1945年9月2日开始）')

# Bogd Khanate (enwiki "List of prime ministers of Mongolia")
B1E = BOGD1_END
R('R019708', end=B1E, source='enwiki', reason='first span ' + ('1911–1919' if KYA else '1911–1915 (S101 D2 b)'))
d.rename_ruler('R019708', alt_name_en='8th Jebtsundamba Khutughtu', alt_name_zh='八世哲布尊丹巴呼图克图', note_en='Enthroned 29 December 1911; forced to accept the cancellation of autonomy (1919)', note_zh='1911年12月29日即位；1919年被迫接受撤销自治', source='enwiki', reason='note')
R('R019709', end=B1E, source='enwiki', reason='first prime minister (November 1912)')
d.rename_ruler('R019709', name_en='Tögs-Ochiryn Namnansüren', note_en='Appointed July 1912 (in office from November); the Bogd Khan abolished the office in 1915 and made him minister of war, but enwiki\'s list keeps him as head of government until his death (April 1919)', note_zh='1912年7月任命（11月就任）；1915年博克多汗撤销总理一职、改任其为陆军大臣，但英文维基名单仍以其为政府首脑至去世（1919年4月）', source='enwiki', reason='full name and note')
if KYA:
    add(BOGD, 'Gonchigjalzangiin Badamdorj', '贡奇格扎勒灿·巴达木道尔吉', 1919, 1919, 'title.prime_minister', 'head_of_government', nen='Prime minister from April 1919; accepted the cancellation of autonomy under Chinese pressure (November 1919) and stayed in office under the occupation until January 1920 (gap)', nzh='1919年4月起任总理；在中国压力下接受撤销自治（1919年11月），占领期间留任至1920年1月（空缺期）')
R('R019713', source='enwiki', reason='restored 22 February 1921')
d.rename_ruler('R019713', alt_name_en='8th Jebtsundamba Khutughtu', alt_name_zh='八世哲布尊丹巴呼图克图', note_en='Restored by Ungern-Sternberg (22 February 1921); limited monarch under the People\'s Government from July 1921; died 20 May 1924', note_zh='恩琴扶其复位（1921年2月22日）；1921年7月起为人民政府下之有限君主；1924年5月20日卒', source='enwiki', reason='note')
add(BOGD, 'Jalkhanz Khutagt Sodnomyn Damdinbazar', '札勒堪札呼图克图·索德诺木·达木丁巴扎尔', 1921, 1921, 'title.prime_minister', 'head_of_government', nen='Prime minister under the restored Bogd Khan and Ungern-Sternberg (22 February–May 1921)', nzh='复位之博克多汗与恩琴治下之总理（1921年2月22日—5月）')
add(BOGD, 'Manzushir Khutagt Sambadondogiin Tserendorj', '曼殊室利呼图克图·桑巴敦多格·车林多尔济', 1921, 1921, 'title.prime_minister', 'head_of_government', acting=True, nen='Acting prime minister in Urga (May–10 July 1921)', nzh='库伦代理总理（1921年5月—7月10日）')
ren('R019711', 'enwiki', 'enwiki list: acting, 13 March–16 April 1921, head of the provisional government at Kyakhta', note_en='Head of the Mongolian People\'s Party\'s provisional government at Kyakhta (13 March–16 April 1921), a rival of the Urga government', note_zh='蒙古人民党设于恰克图之临时政府首脑（1921年3月13日—4月16日），与库伦政府对立')
R('R019711', is_acting='true', source='enwiki', reason='acting')
ren('R019712', 'enwiki', 'enwiki list: 16 April 1921–7 January 1922', note_en='Head of the provisional government at Kyakhta from 16 April 1921; prime minister in Niislel Khüree from July 1921', note_zh='1921年4月16日起任恰克图临时政府首脑；1921年7月起于京都库伦任总理')
ren('R019714', 'enwiki', 'enwiki list: 3 March 1922–23 June 1923; the same person as Jalkhanz Khutagt', name_en='Jalkhanz Khutagt Sodnomyn Damdinbazar', name_zh='札勒堪札呼图克图·索德诺木·达木丁巴扎尔')
ok('R019715')

# Republic of China (enwiki "List of leaders of the Republic of China"; rival governments as rival claimants, v1.9)
for rid in rows_of(ROC):
    ok(rid, 'enwiki')
for rid in ('R019719', 'R019722', 'R019725', 'R019726'):
    R(rid, is_acting='true', source='enwiki', reason='acting head of state (enwiki list)')
d.rename_ruler('R019717', note_en='Provisional president from 10 March 1912, formal president from October 1913; accepted the throne as Hongxian Emperor (12 December 1915) and abolished the monarchy (22 March 1916); died 6 June 1916', note_zh='1912年3月10日任临时大总统，1913年10月为正式大总统；1915年12月12日接受帝位（洪宪），1916年3月22日撤销帝制；1916年6月6日卒', source='enwiki;britannica', reason='note')
R('R019730', role='effective_ruler', end=1949, source='enwiki;britannica', reason='Chiang Kai-shek led the Nationalist government through the army and the party from 1928 until 1949 (also as Director-General and president)')
d.rename_ruler('R019730', note_en='Leader of the Nationalist government through the army and the party (1928–1949), whatever his formal office; retired from the presidency in January 1949', note_zh='不论正式职位，均通过军队与党领导国民政府（1928—1949年）；1949年1月引退', source='enwiki', reason='note')
R('R019732', end=1949, source='enwiki', reason='Director-General of the Kuomintang from 1938')
R('R019728', source='enwiki', reason='Chairman of the Nationalist government, internationally recognised head of state from 1928')
for en, zh, s, e, title, nen, nzh, acting in [
        ('Sun Yat-sen', '孙中山', 1917, 1918, 'title.generalissimo', 'Generalissimo of the military government at Guangzhou (Constitutional Protection Movement)', '广州军政府海陆军大元帅（护法运动）', False),
        ('Sun Yat-sen', '孙中山', 1921, 1922, 'title.extraordinary_president', 'Extraordinary President of the government at Guangzhou (May 1921–June 1922)', '广州政府非常大总统（1921年5月—1922年6月）', False),
        ('Sun Yat-sen', '孙中山', 1923, 1925, 'title.generalissimo', 'Generalissimo of the military government at Guangzhou (2 March 1923–12 March 1925)', '广州陆海军大元帅大本营大元帅（1923年3月2日—1925年3月12日）', False),
        ('Hu Hanmin', '胡汉民', 1925, 1925, 'title.generalissimo', 'Acting generalissimo after Sun\'s death (March–July 1925)', '孙中山逝世后代理大元帅（1925年3—7月）', True),
        ('Wang Jingwei', '汪精卫', 1925, 1926, 'title.chairman_of_the_nationalist_government', 'First chairman of the Nationalist government at Guangzhou (1 July 1925–March 1926)', '广州国民政府首任主席（1925年7月1日—1926年3月）', False),
        ('Tan Yankai', '谭延闿', 1926, 1927, 'title.chairman_of_the_nationalist_government', 'Acting chairman of the Nationalist government (Guangzhou, then Wuhan), 1926–1927', '代理国民政府主席（广州，后武汉），1926—1927年', True),
        ('Wang Jingwei', '汪精卫', 1927, 1927, 'title.chairman_of_the_nationalist_government', 'Chairman of the Wuhan Nationalist government (March–September 1927), rival of Nanjing', '武汉国民政府主席（1927年3—9月），与南京对立', False),
        ('Chiang Kai-shek', '蒋介石', 1927, 1927, 'title.chairman_of_the_nationalist_government', 'Head of the Nationalist government at Nanjing (April–August 1927)', '南京国民政府首脑（1927年4—8月）', False),
        ('Tan Yankai', '谭延闿', 1927, 1928, 'title.chairman_of_the_nationalist_government', 'Chairman of the standing committee of the Nationalist government at Nanjing (August 1927–1928); recognised head of state after the fall of Beijing (1928)', '南京国民政府常务委员会主席（1927年8月—1928年）；北京易手后为受承认之国家元首（1928年）', False)]:
    add(ROC, en, zh, s, e, title, 'rival_claimant', nen=nen, nzh=nzh, acting=acting)
add(ROC, 'Hu Weide', '胡惟德', 1926, 1926, 'title.president_dazongtong', 'head_of_state', acting=True, nen='Acting president as head of the regency cabinet (April–May 1926)', nzh='以摄政内阁代行大总统（1926年4—5月）')
add(ROC, 'Yan Huiqing', '颜惠庆', 1926, 1926, 'title.president_dazongtong', 'head_of_state', acting=True, nen='Acting president as head of the regency cabinet (May–June 1926)', nzh='以摄政内阁代行大总统（1926年5—6月）')

# Tibet (enwiki "Sikyong" list for the Silöns; Dalai Lamas and regents: enwiki "Tibet (1912–1951)")
for rid in rows_of(TIB):
    ok(rid, 'enwiki')
R('R019737', start=TIB0, source='enwiki', reason='within the span')
d.rename_ruler('R019737', note_en='13th Dalai Lama; returned to Lhasa January 1913; died 17 December 1933', note_zh='十三世达赖喇嘛；1913年1月返回拉萨；1933年12月17日圆寂', source='enwiki', reason='note')
R('R019736', title_id='title.silon', start=TIB0, source='enwiki', reason='Silön (prime minister), not Kalön Tripa (the later exile title)')
R('R019739', title_id='title.silon', start=1950, end=TIB1, source='enwiki', reason='acting Silön from November 1950')
d.rename_ruler('R019739', note_en='Monastic Silön appointed with Lukhangwa before the Dalai Lama left for Yatung (November–December 1950); dismissed 27 April 1952', note_zh='达赖喇嘛前往亚东前（1950年11—12月）与鲁康娃同任僧官司伦；1952年4月27日被解职', source='enwiki', reason='note')
R('R019738', end=TIB1, source='enwiki', reason='full powers 17 November 1950')
R('R023511', end=1950, source='enwiki', reason='regent 1941–1950')
for en, zh, s, e, nen, nzh in [
        ('Paljor Dorje Shatra', '夏扎·班觉多吉', TIB0, 1923, 'Silön from 1907; one of three serving together', '1907年起任司伦；三人同任之一'),
        ('Sholkhang Dhondup Phuntsog', '雪康·顿珠平措', TIB0, 1926, 'Silön from 1907; one of three serving together', '1907年起任司伦；三人同任之一'),
        ('Langdün Künga Wangchuk', '朗顿·贡噶旺秋', 1926, 1940, 'Silön (a nephew of the 13th Dalai Lama)', '司伦（十三世达赖喇嘛之侄）'),
        ('Lukhangwa Tsewang Rabden', '鲁康娃·泽旺饶登', 1950, TIB1, 'Lay Silön appointed with Lobsang Tashi (1950); dismissed 1952', '与罗桑扎西同任俗官司伦（1950年）；1952年被解职')]:
    if e and int(e) < TIB0:
        continue
    add(TIB, en, zh, s, e, 'title.silon', 'head_of_government', nen=nen, nzh=nzh)

# Mongolian People's Republic (enwiki "List of prime ministers of Mongolia", "List of heads of state of Mongolia", party secretaries)
for rid in rows_of(MPR):
    ok(rid, 'enwiki')
R('R020240', start=1939, source='enwiki', reason='enwiki "Dashiin Damba": party secretary 4 July 1939–8 April 1940, with Baasanjav')
d.rename_ruler('R020226', note_en='One of three party secretaries, December 1928–March 1930; again 1932–1937', note_zh='1928年12月至1930年3月为三书记之一；1932—1937年再任', source='enwiki', reason='collective secretariat')
CPC = 'title.chairman_of_the_council_of_peoples_commissars_mn'
for en, zh, s, e, title in [('Balingiin Tserendorj', '巴林·车林多尔济', 1924, 1928, CPC), ('Anandyn Amar', '阿南德·阿玛尔', 1928, 1930, CPC),
                            ('Tsengeltiin Jigjidjav', '曾格勒·吉格吉德扎布', 1930, 1932, CPC), ('Peljidiin Genden', '博勒吉德·根登', 1932, 1936, CPC),
                            ('Anandyn Amar', '阿南德·阿玛尔', 1936, 1939, CPC),
                            ('Yumjaagiin Tsedenbal', '尤睦佳·泽登巴尔', 1952, 1974, 'title.chairman_of_the_council_of_ministers'),
                            ('Jambyn Batmönkh', '姜巴·巴特蒙赫', 1974, 1984, 'title.chairman_of_the_council_of_ministers'),
                            ('Dumaagiin Sodnom', '杜玛·索德诺姆', 1984, 1990, 'title.chairman_of_the_council_of_ministers'),
                            ('Sharavyn Gungaadorj', '沙拉布·贡嘎道尔吉', 1990, 1990, 'title.chairman_of_the_council_of_ministers')]:
    add(MPR, en, zh, s, e, title, 'head_of_government')
add(MPR, 'Yumjaagiin Tsedenbal', '尤睦佳·泽登巴尔', 1952, 1984, 'title.chairman_of_the_council_of_ministers', 'effective_ruler',
    nen='Leader of the MPR as premier (1952–1974), party leader and head of state (1974–1984); removed August 1984', nzh='以总理（1952—1974年）、党魁兼国家元首（1974—1984年）身份领导蒙古，1984年8月被解职')
add(MPR, 'Khorloogiin Choibalsan', '霍尔洛·乔巴山', 1936, 1952, 'title.chairman_of_the_council_of_ministers', 'effective_ruler', cert='probable',
    nen='Dominant leader from the fall of Genden (1936) as interior minister and marshal, premier from 1939, until his death (26 January 1952)', nzh='根登倒台（1936年）后以内务部长、元帅身份主政，1939年起任总理，至去世（1952年1月26日）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, ideology, languages, ethnic groups; codes
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in ([('place.fe_ala', 'Fe Ala', '费阿拉', 'Xinbin', '新宾', 'Fe Ala || ~Xinbin Manchu Autonomous County', 'Nurhaci\'s first seat (1587–1603)', '努尔哈赤之首个驻地（1587—1603年）')] if QING0 == 1587 else []) + [('place.hetu_ala', 'Hetu Ala', '赫图阿拉', 'Xinbin', '新宾', 'Hetu Ala', 'Nurhaci\'s capital (1603–1619); renamed Xingjing (1634)', '努尔哈赤之都（1603—1619年）；1634年改称兴京'),
             ('place.chongqing', 'Chongqing', '重庆', 'Chongqing', '重庆', 'Chongqing', 'Wartime capital of the Republic of China (1937–1946)', '中华民国战时首都（1937—1946年）')]:
    term(*args[:6], nen=args[6], nzh=args[7])
for pid_, req in [('place.mukden', 'Shenyang'), ('place.tianjing', 'Nanjing'), ('place.tokyo', 'Tokyo'), ('place.niislel_khuree', 'Ulaanbaatar'),
                  ('place.ulaanbaatar', 'Ulaanbaatar'), ('place.dongjing_liaoyang', 'Liaoyang')]:
    t_ = next((t for t in d.t['vocab/places'] if t['id'] == pid_), {})
    if not (t_.get('wikidata') or t_.get('lat')):
        d.request_wikidata('places', pid_, req)
d.add_term('languages', id='lang.mandarin', en='Mandarin Chinese', zh='官话', parent='lang.sinitic', level='language', iso639_3='cmn', glottocode='mand1415',
           note_en='Including the national language (Guoyu) standardised from 1913', note_zh='含1913年起规范之国语', source='enwiki;glottolog')
d.request_wikidata('languages', 'lang.mandarin', 'Mandarin Chinese')
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
for pid in ALL:
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('capital', 'language', 'religion', 'ethnic_group', 'ideology') and (not r['start'] or not r['source']):
            d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='legacy row replaced by dated rows checked in the batch (§7)', source='enwiki')
# ethnic groups
for pid, eth, en, zh, s, e in [(QING, 'eth.manchu', 'The Aisin Gioro house and the Manchu banners', '爱新觉罗氏与满洲八旗', QING0, 1912),
                               (TAI, 'eth.han', 'Hong Xiuquan and the Hakka leaders of the God Worshipping Society', '洪秀全与拜上帝会之客家领袖', 1851, 1864),
                               (EMPJ, 'eth.yamato', 'The imperial house and the Japanese governing elite', '皇室与日本统治精英', 1868, 1945),
                               (BOGD, 'eth.mongol', 'The Khalkha nobility and lamas around the Bogd Khan (himself born in Tibet)', '博克多汗（生于西藏）周围之喀尔喀王公与喇嘛', 1911, BOGD1_END),
                               (BOGD, 'eth.mongol', 'The Bogd Khan and the leaders of the People\'s Party', '博克多汗与人民党领导人', 1921, 1924),
                               (ROC, 'eth.han', 'Han Chinese political and military leaders', '汉族政治与军事领导人', 1912, 1949),
                               (TIB, 'eth.tibetan', 'The Dalai Lama, the regents and the Tibetan aristocracy and clergy', '达赖喇嘛、摄政与西藏贵族、僧侣', TIB0, TIB1),
                               (MPR, 'eth.mongol', 'The leaders of the Mongolian People\'s Revolutionary Party', '蒙古人民革命党领导人', 1924, 1990)]:
    att(pid, 'ethnic_group', eth, 'ruling', s, e, 'false' if (pid, s) == (BOGD, 1921) else 'true', en, zh)
# languages
for pid, lang, role, prim, en, zh, s, e in [
        (QING, 'lang.manchu', 'official', 'true' if QING0 < 1644 else 'false', 'Language of the court and the banners; Manchu script from 1599', '朝廷与八旗之语言；1599年创满文', QING0, 1912),
        (QING, 'lang.literary_chinese', 'official', 'false', 'Written administration in Literary Chinese, beside Manchu', '与满文并用之文言文书面行政', 1636, 1912),
        (QING, 'lang.mongolian', 'official', 'false', 'Written Mongolian, one of the empire\'s official scripts (Lifan Yuan)', '书面蒙古文，帝国官方文字之一（理藩院）', 1636, 1912),
        (TAI, 'lang.literary_chinese', 'official', 'true', 'Written administration; the Taiping simplified the official style', '书面行政；太平天国简化公文文体', 1851, 1864),
        (EMPJ, 'lang.japanese', 'official', 'true', 'Language of government; Japanese also imposed in Korea and Taiwan', '政府语言；亦强制推行于朝鲜与台湾', 1868, 1945),
        (BOGD, 'lang.mongolian', 'official', 'true', 'Written Mongolian (Classical Mongolian script) and Khalkha', '书面蒙古文（传统蒙古文）与喀尔喀语', 1911, BOGD1_END),
        (BOGD, 'lang.mongolian', 'official', 'false', 'Written Mongolian (Classical Mongolian script) and Khalkha', '书面蒙古文（传统蒙古文）与喀尔喀语', 1921, 1924),
        (ROC, 'lang.mandarin', 'official', 'true', 'The national language (Guoyu); vernacular writing in schools from 1920', '国语；1920年起学校推行白话文', 1912, 1949),
        (ROC, 'lang.literary_chinese', 'official', 'false', 'Still used in many official documents', '仍用于许多公文', 1912, 1949),
        (TIB, 'lang.classical_tibetan', 'official', 'true', 'Written and court language of the Ganden Phodrang', '甘丹颇章之书面与朝廷语言', TIB0, TIB1),
        (MPR, 'lang.mongolian', 'official', 'true', 'Khalkha Mongolian; Cyrillic script from 1941–1946', '喀尔喀蒙古语；1941—1946年起改用西里尔字母', 1924, 1990)]:
    att(pid, 'language', lang, role, s, e, prim, en, zh)
# religion and ideology
for pid, attr, val, role, prim, en, zh, s, e in [
        (QING, 'religion', 'rel.jurchen_shamanism', 'official', 'true', 'Court shamanic rites (tangse) kept by the Manchu rulers', '满洲统治者保持之宫廷萨满祭祀（堂子）', QING0, 1912),
        (QING, 'ideology', 'ideo.confucianism', 'official', 'true', 'Confucian state orthodoxy and the examinations (Beijing from 1644; abolished 1905)', '儒家正统与科举（1644年后行于北京；1905年废科举）', 1636, 1912),
        (TAI, 'religion', 'rel.god_worshipping_society', 'official', 'true', 'Hong Xiuquan\'s Christian-derived faith, imposed in the kingdom', '洪秀全源于基督教之信仰，强制推行于境内', 1851, 1864),
        (EMPJ, 'religion', 'rel.state_shinto', 'official', 'true', 'State Shinto as the national cult (the shrine bureau 1900; abolished by the Shinto Directive, December 1945)', '国家神道为国家祭祀（1900年设神社局；1945年12月神道指令废除）', 1868, 1945),
        (BOGD, 'religion', 'rel.vajrayana_buddhism', 'official', 'true', 'Theocratic state of the Jebtsundamba Khutughtu', '哲布尊丹巴呼图克图之神权国家', 1911, BOGD1_END),
        (BOGD, 'religion', 'rel.vajrayana_buddhism', 'official', 'false', 'The Bogd Khan\'s Buddhism under the People\'s Government', '人民政府下博克多汗之佛教', 1921, 1924),
        (ROC, 'ideology', 'ideo.three_principles', 'official', 'true', 'Sun Yat-sen\'s Three Principles of the People as the doctrine of the Nationalist state', '孙中山三民主义为国民政府之国家学说', 1928, 1949),
        (TIB, 'religion', 'rel.vajrayana_buddhism', 'official', 'true', 'The Dalai Lama\'s Gelug government', '达赖喇嘛之格鲁派政府', TIB0, TIB1),
        (MPR, 'ideology', 'ideo.marxism_leninism', 'official', 'true', 'Marxism–Leninism of the Mongolian People\'s Revolutionary Party (the "non-capitalist path")', '蒙古人民革命党之马克思列宁主义（“非资本主义道路”）', 1924, 1990)]:
    att(pid, attr, val, role, s, e, prim, en, zh)
# capitals
QC = [('place.fe_ala', QING0, 1603)] if QING0 == 1587 else []
QC += [('place.hetu_ala', max(QING0, 1603), 1619), ('place.dongjing_liaoyang', 1621, 1625), ('place.mukden', 1625, 1644), ('place.beijing', 1644, 1912)]
for pl, s, e in QC:
    cap(QING, pl, s, e, primary='true' if pl == 'place.beijing' else 'false', nen={'place.dongjing_liaoyang': 'Dongjing, the Later Jin Eastern Capital near Liaoyang (1621–1625)', 'place.hetu_ala': 'Hetu Ala; Jiefan and Sarhu were brief seats (1619–1621)'}.get(pl, ''),
        nzh={'place.dongjing_liaoyang': '后金东京，近辽阳（1621—1625年）', 'place.hetu_ala': '赫图阿拉；界藩、萨尔浒曾短暂驻跸（1619—1621年）'}.get(pl, ''))
cap(QING, 'place.mukden', 1644, 1912, role='secondary', nen='Shengjing, the auxiliary capital in Manchuria', nzh='盛京，留都')
cap(TAI, 'place.tianjing', 1853, 1864, primary='true', nen='Nanjing as Tianjing; the court moved with the army before 1853 (Yong\'an 1851–1852)', nzh='南京称天京；1853年前随军转移（永安1851—1852年）')
cap(EMPJ, 'place.tokyo', 1868, 1945, primary='true', nen='Edo renamed Tokyo (1868); the emperor moved there in 1869', nzh='江户改名东京（1868年）；天皇1869年迁居')
cap(BOGD, 'place.niislel_khuree', 1911, BOGD1_END, primary='true')
cap(BOGD, 'place.niislel_khuree', 1921, 1924)
for pl, s, e, en, zh in [('place.nanjing', 1912, 1912, 'Provisional government (January–March 1912)', '临时政府（1912年1—3月）'), ('place.beijing', 1912, 1928, 'Seat of the Beiyang government', '北洋政府驻地'),
                         ('place.nanjing', 1928, 1937, 'Capital of the Nationalist government (from 1927)', '国民政府首都（1927年起）'), ('place.chongqing', 1937, 1946, 'Wartime capital (from November 1937)', '战时陪都（1937年11月起）'),
                         ('place.nanjing', 1946, 1949, 'Return to Nanjing (May 1946); the government moved to Guangzhou, Chongqing, Chengdu and Taipei in 1949', '还都南京（1946年5月）；1949年政府先后迁广州、重庆、成都、台北')]:
    cap(ROC, pl, s, e, primary='true' if (pl, s) == ('place.nanjing', 1928) else 'false', nen=en, nzh=zh)
cap(TIB, 'place.lhasa_lhasa', TIB0, TIB1, primary='true')
cap(MPR, 'place.ulaanbaatar', 1924, 1990, primary='true', nen='Niislel Khüree renamed Ulaanbaatar (1924)', nzh='京都库伦改名乌兰巴托（1924年）')
# government type (de facto tests, §7)
gov(QING, 'gov.mon.absolute', QING0, 1912, 'true', 'Khan and then emperor ruling with the banner princes, later through the Grand Council; the constitutional programme of 1908 and the Nineteen Articles (1911) were not put into effect', '汗及后来之皇帝与八旗诸王共治，后经军机处；1908年宪政大纲与1911年《十九信条》未付实施')
gov(TAI, 'gov.theocracy', 1851, 1864, 'true', 'Theocratic monarchy of the Heavenly King, with Yang Xiuqing as the voice of God until 1856', '天王之神权君主制，1856年前杨秀清代天父传言')
gov(EMPJ, 'gov.mon.absolute', 1868, 1890, 'false', 'Imperial rule through the Meiji oligarchs (Daijō-kan, cabinet from 1885) before a constitution and parliament', '立宪与议会前经明治元老（太政官，1885年起内阁）之君主统治')
gov(EMPJ, 'gov.mon.constitutional', 1890, 1932, 'true', 'Meiji Constitution and the Imperial Diet; party cabinets 1918–1932', '明治宪法与帝国议会；1918—1932年政党内阁')
gov(EMPJ, 'gov.auth', 1932, 1945, 'false', 'Military dominance of government after the May 15 Incident: no party cabinets, the Imperial Rule Assistance Association (1940); the constitution and Diet remained', '五一五事件后军部主导政府：不再有政党内阁，大政翼赞会（1940年）；宪法与议会仍存', cert='probable')
gov(BOGD, 'gov.theocracy', 1911, BOGD1_END, 'true', 'The Bogd Khan as theocratic monarch with a cabinet of five ministries', '博克多汗为神权君主，设五部内阁')
gov(BOGD, 'gov.mon.constitutional', 1921, 1924, 'false', 'Limited monarchy: the People\'s Government held power and the Bogd Khan\'s role was set by the oath agreement (November 1921); the restored theocracy under Ungern (February–July 1921) is in the span note', '有限君主制：人民政府掌权，博克多汗之地位由誓约（1921年11月）规定；恩琴治下恢复之神权（1921年2—7月）见存续区间注释')
gov(ROC, 'gov.rep.presidential', 1912, 1916, 'false', 'Provisional constitution (1912), then Yuan Shikai\'s presidential dictatorship under the Constitutional Compact (1914); the monarchy of December 1915–March 1916 never took effect and is in the phase note', '临时约法（1912年），继以《中华民国约法》下袁世凯之总统独裁（1914年）；1915年12月—1916年3月之帝制未真正施行，见阶段注释')
gov(ROC, 'gov.military', 1916, 1928, 'false', 'Beiyang governments made and unmade by warlord cliques; rival military governments at Guangzhou', '北洋政府由军阀派系轮替操纵；广州另立军政府', cert='probable')
gov(ROC, 'gov.party', 1928, 1949, 'true', 'Kuomintang one-party tutelage (Organic Law 1928); the constitution of 1947 was suspended by the Temporary Provisions (May 1948)', '国民党一党训政（1928年组织法）；1947年宪法为《动员戡乱时期临时条款》（1948年5月）所冻结')
gov(TIB, 'gov.theocracy', TIB0, TIB1, 'true', 'The Dalai Lama (or a regent) with the Kashag and the dual lay and monastic officialdom', '达赖喇嘛（或摄政）与噶厦及僧俗二元官僚')
gov(MPR, 'gov.party.communist', 1924, 1990, 'true', 'Single-party state of the Mongolian People\'s Revolutionary Party, a Soviet satellite', '蒙古人民革命党一党执政之国家，苏联卫星国')
# present-day codes (v1.30 §8: own territory, ≥ 10%, ≥ 10 years; core first, then by share of the polity's area)
for pid, codes, en, zh in [(QING, 'CHN;MNG;KAZ;TWN', 'Mongolia from 1691; eastern Kazakhstan (Ili and Tarbagatai lands, 1759–1864); Taiwan 1683–1895', '蒙古自1691年；哈萨克斯坦东部（伊犁与塔尔巴哈台之地，1759—1864年）；台湾1683—1895年'),
                           (EMPJ, 'JPN;PRK;KOR;TWN;FSM;PLW;MHL', 'Korea 1905–1945 (protectorate, then annexed), Taiwan 1895–1945, the South Seas Mandate 1914/1919–1945', '朝鲜1905—1945年（先保护后吞并），台湾1895—1945年，南洋委任统治地1914/1919—1945年')]:
    d.set_polity(pid, present_day_codes=codes, source='cliopatria;naturalearth', note_en='Codes (S101): ' + en, note_zh='代码（S101）：' + zh)

# ------------------------------------------------------------------ 6. relations
for frm, to, typ, s in [(QING, ROC, 'succeeded_by', ''), (BOGD, MPR, 'succeeded_by', ''), (ROC, PRC, 'succeeded_by', ''), (ROC, ROCT, 'succeeded_by', ''), (MPR, MONG, 'succeeded_by', '')]:
    d.delete_relation(frm, to, typ, s, reason='re-added with its year and note (S101)', source='enwiki')
for frm, to, typ, s, e, cert, en, zh in [
        (QING, ROC, 'succeeded_by', 1912, '', '', 'Abdication of the Xuantong Emperor (12 February 1912)', '宣统帝退位（1912年2月12日）'),
        (BOGD, MPR, 'succeeded_by', 1924, '', '', 'First constitution of the Mongolian People\'s Republic (26 November 1924)', '蒙古人民共和国首部宪法（1924年11月26日）'),
        (ROC, PRC, 'succeeded_by', 1949, '', '', 'Proclamation of the People\'s Republic (1 October 1949) and the loss of the mainland', '中华人民共和国成立（1949年10月1日）与失去大陆'),
        (ROC, ROCT, 'succeeded_by', 1949, '', '', 'The government moved to Taipei (7 December 1949)', '政府迁往台北（1949年12月7日）'),
        (MPR, MONG, 'succeeded_by', 1990, '', '', 'Constitutional amendments of May 1990 (v1.20, S60)', '1990年5月宪法修正（v1.20，S60）'),
        (TAI, QING, 'split_from', 1851, '', '', 'Rising at Jintian against the Qing (January 1851)', '金田起事反清（1851年1月）'),
        (TAI, QING, 'merged_into', 1864, '', '', 'The Xiang Army took Tianjing (19 July 1864)', '湘军攻陷天京（1864年7月19日）'),
        (BOGD, QING, 'split_from', 1911, '', '', 'Declaration of independence after the Xinhai Revolution (1911)', '辛亥革命后宣布独立（1911年）'),
        (TIB, QING, 'split_from', TIB0, '', 'probable', 'End of Qing authority in Lhasa after the fall of the Qing', '清亡后清朝在拉萨之权力终结'),
        (TIB, PRC, 'merged_into', TIB1, '', 'probable', 'Seventeen Point Agreement (1951) after the PLA\'s capture of Chamdo (1950); the status of Tibet before 1950 is disputed', '解放军攻取昌都（1950年）后之《十七条协议》（1951年）；1950年前西藏之地位有争议'),
        (QING, MING, 'vassal_of', QING0, 1618, 'probable', 'Nurhaci held Ming offices and sent tribute until he renounced the Ming with the Seven Grievances (1618). Nominal submission; own ruler, army and succession (I1 not breached)', '努尔哈赤受明官职、朝贡，至1618年以七大恨叛明。名义臣服；自有君主、军队与继承（未违I1）')]:
    d.add_relation(frm, to, typ, start=s, end=e, certainty=cert, source='enwiki;britannica' if frm in (QING, TAI) else 'enwiki', note_en=en, note_zh=zh)
if KYA:
    d.add_relation(BOGD, ROC, 'vassal_of', start=1915, end=1919, certainty='probable', source='enwiki;miele2016',
                   note_en='Chinese suzerainty under the Treaty of Kyakhta (1915); Mongolia kept its own government, army and commercial treaties and stayed outside Chinese control. Nominal submission (I1 not breached; S101 D2 a)',
                   note_zh='《恰克图条约》（1915年）下之中国宗主权；蒙古自有政府、军队与商约，实际不受中国控制。名义臣服（未违I1；S101 D2 a）')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
def rows(ids, spec):
    assert len(ids) == len(spec), (ids, len(spec))
    for sid, x in zip(ids, spec):
        M(sid, *x)
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
DV = ('derived', 'enwiki', 'disputed')
TIBQ = ('Tibet counts to the Qing as a protectorate from 1720 (§7b, I2 T1: Qing garrison and ambans, foreign relations under the Qing); Cliopatria draws it separately until 1793', '西藏自1720年起作为保护地计入清朝（§7b，I2 T1：清朝驻军与驻藏大臣，对外事务归清）；Cliopatria至1793年将其单独绘出')
QM = [(2516.3, 1642, *G, 4.0, 1644, *E_, f'{CL}: "Later Jin Dynasty" 1640–1644 snapshot (Manchuria and Inner Mongolia; Joseon a tributary, not counted); 1632–1635 was 281. Population: estimate for Liaodong, the banners and Inner Mongolia.',
       'Cliopatria（gis）：“后金”1640—1644年快照（东北与内蒙古；朝鲜为朝贡国，不计）；1632—1635年为28.1万。人口：辽东、八旗与内蒙古之估计。'),
      (6269.3, 1683, *G, 150, 1683, *DV, f'{CL}: 1683–1686 snapshot, with Taiwan. Population: between the modern estimates of 140 million (1650) and 160 million (1700) in enwiki "Population history of China".',
       'Cliopatria（gis）：1683—1686年快照，含台湾。人口：介于英文维基“中国人口史”之现代估计1650年1.4亿与1700年1.6亿之间。'),
      (10488.0, 1735, 'derived', 'cliopatria', 'probable', 205, 1735, *DV, f'{CL}: Qing 1734–1737 snapshot (9,237) plus Tibet (1,251, 1734–1743 snapshot). {TIBQ[0]}. Population: between the modern estimates of 160 million (1700) and 225 million (1750).',
       'Cliopatria（gis）：清1734—1737年快照（923.7万）加西藏（125.1万，1734—1743年快照）。' + TIBQ[1] + '。人口：介于1700年1.6亿与1750年2.25亿之现代估计之间。'),
      (12518.0, 1794, *G, 300, 1790, *DV, f'{CL}: 1794–1795 snapshot (Tibet now drawn within the Qing). Population: about 300 million, from the registered 297.6 million of 1800 and the modern estimate of 330 million (enwiki).',
       'Cliopatria（gis）：1794—1795年快照（西藏已绘入清朝）。人口：约3亿，据1800年在册2.976亿及现代估计3.3亿（英文维基）。'),
      (12509.3, 1800, *G, 430, 1850, 'published', 'enwiki', 'probable', f'{CL}: 1797–1804 snapshot. Population: 430 million in the registers of 1850 (modern estimate 436 million; Ho Ping-ti\'s series).',
       'Cliopatria（gis）：1797—1804年快照。人口：1850年在册4.3亿（现代估计4.361亿；何炳棣之序列）。'),
      (12101.3, 1850, *G, 430, 1850, 'published', 'enwiki', 'probable', f'{CL}: 1848–1852 snapshot; the cession of Outer Manchuria (1858–1860) and the Taiping territory reduce it to 10.4–11.5 million later in the phase. Population: 430 million (1850).',
       'Cliopatria（gis）：1848—1852年快照；割让外东北（1858—1860年）与太平天国所据之地使其后降至1040万—1150万。人口：4.3亿（1850年）。'),
      (11153.9, 1887, *G, 400, 1880, *E_, f'{CL}: 1885–1889 snapshot, after the reconquest of Xinjiang (1877). Population: about 400 million after the Taiping and Dungan wars (estimates range from 360 to 420 million).',
       'Cliopatria（gis）：1885—1889年快照，收复新疆（1877年）之后。人口：太平天国与回民战争后约4亿（估计介于3.6亿与4.2亿之间）。'),
      (11099.4, 1907, *G, 426, 1907, 'published', 'enwiki', 'disputed', f'{CL}: 1905–1910 snapshot. Population: "over 426 million" in 1907 (enwiki "Qing dynasty"; the Ministry of Civil Affairs survey of 1909–1911).',
       'Cliopatria（gis）：1905—1910年快照。人口：1907年“逾4.26亿”（英文维基“清朝”条；1909—1911年民政部调查）。')]
if QING0 == 1587:
    QM.insert(0, (50.3, 1616, 'estimate', 'cliopatria', 'disputed', 0.5, 1616, *E_, 'Cliopatria\'s first Later Jin snapshot (1619–1621) is 50.3, used as the estimate for 1616. Population: estimate for the Jianzhou and Hada Jurchen.',
                  'Cliopatria之后金首个快照（1619—1621年）为5.03万，作1616年之估计。人口：建州、哈达女真之估计。'))
rows(PH[QING], QM)
rows(PH[TAI], [(224.4, 1854, *G, 20, 1854, *E_, f'{CL}: 1853–1855 snapshot (the lower Yangtze around Tianjing, parts of Anhui, Jiangxi and Hubei). Population: estimate.', 'Cliopatria（gis）：1853—1855年快照（天京周围之长江下游及皖、赣、鄂部分）。人口：估计。'),
               (347.8, 1861, *G, 30, 1861, *E_, f'{CL}: 1861 snapshot (with Suzhou and Hangzhou). Population: "about 30 million" under the kingdom (enwiki "Taiping Heavenly Kingdom").', 'Cliopatria（gis）：1861年快照（含苏州、杭州）。人口：辖境“约3000万”（英文维基“太平天国”条）。')])
JPN = ('Own territory with its colonies (§7b); Cliopatria\'s polygons from 1932 add Manchukuo and the occupied lands, which count to nobody (T2/T3)', '本土及殖民地（§7b）；Cliopatria 1932年后之多边形含伪满洲国与占领区，不计入任何政权（T2/T3）')
rows(PH[EMPJ], [(427.3, 1885, *G, 40.0, 1890, *E_, f'{CL}: 1880–1894 snapshot (Hokkaido, the Ryukyus and the Kurils; Sakhalin exchanged in 1875). Population: about 40 million (1890; enwiki).', 'Cliopatria（gis）：1880—1894年快照（北海道、琉球与千岛；1875年以库页岛相换）。人口：约4000万（1890年；英文维基）。'),
                (746.1, 1911, *G, 65.6, 1910, *DV, f'{CL}: 1911–1914 snapshot, with Korea (protectorate 1905, annexed 1910), Taiwan, Karafuto and Kwantung. Population: Japan 49.2, Korea 13.1 and Taiwan 3.3 million (about 1910).', 'Cliopatria（gis）：1911—1914年快照，含朝鲜（1905年保护、1910年吞并）、台湾、桦太与关东州。人口：日本4920万、朝鲜1310万、台湾330万（约1910年）。'),
                (748.9, 1918, *G, 90.1, 1930, *DV, f'{CL}: 1917–1919 snapshot with the South Seas Mandate; the occupation of northern Sakhalin and the Siberian intervention (1920–1925; snapshots 928.7) are not counted (T2). Population: the 1930 censuses, Japan 64.45, Korea 21.06, Taiwan 4.59 million.', 'Cliopatria（gis）：1917—1919年快照，含南洋委任统治地；占领库页岛北部与出兵西伯利亚（1920—1925年；快照92.87万）不计（T2）。人口：1930年各地普查，日本6445万、朝鲜2106万、台湾459万。'),
                (748.4, 1940, 'derived', 'cliopatria', 'probable', 103.7, 1940, *DV, f'{JPN[0]}; the 1929–1931 snapshot (748.4) is used. Population: the 1940 censuses, Japan 73.11, Korea 24.33, Taiwan 5.87 and Karafuto 0.41 million.', JPN[1] + '；取1929—1931年快照（74.84万）。人口：1940年各地普查，日本7311万、朝鲜2433万、台湾587万、桦太41万。')])
BM = [(1569.9, 1912, *G, 0.7, 1912, *E_, f'{CL}: "Great Mongol State" 1912–1913 snapshot (Outer Mongolia; the Inner Mongolian campaign of 1913 is not counted). Population: estimate from the 1918 census.', 'Cliopatria（gis）：“大蒙古国”1912—1913年快照（外蒙古；1913年内蒙古之役不计）。人口：据1918年调查估计。')]
if KYA:
    BM.append((1569.3, 1918, *G, 0.75, 1918, 'published', 'nso_mongolia', 'probable', f'{CL}: 1917–1919 snapshot. Population: the census of 1918 (647,500 Mongols, about 100,000 Chinese, 5,000 Russians).', 'Cliopatria（gis）：1917—1919年快照。人口：1918年调查（蒙古人64.75万，汉人约10万，俄人5000）。'))
BM.append((1569.3, 1922, *G, 0.65, 1922, *E_, f'{CL}: 1922–1923 snapshot. Population: estimate (most Chinese merchants left in 1921).', 'Cliopatria（gis）：1922—1923年快照。人口：估计（多数汉商于1921年离去）。'))
rows(PH[BOGD], BM)
ROCN = ('Outer Mongolia and Tibet are not counted (separate polities; the Republic\'s claim is a paper claim, §7b)', '外蒙古与西藏不计（另为政权；民国之主张属纸面主张，§7b）')
rows(PH[ROC], [(8440.2, 1912, *G, 405.8, 1912, 'published', 'enwiki', 'disputed', f'{CL}: 1912–1913 snapshot. {ROCN[0]}. Population: the Ministry of the Interior figure of 1912 (405.8 million; no full census was ever held).', 'Cliopatria（gis）：1912—1913年快照。' + ROCN[1] + '。人口：1912年内务部数字（4.058亿；民国从未举行全面普查）。'),
               (8439.4, 1916, 'derived', 'cliopatria', 'probable', 441.8, 1928, 'published', 'enwiki', 'disputed', f'{CL}: the 1914–1915 snapshot, used for the warlord era, when the provinces under the cliques remained part of the Republic (Cliopatria draws no Beiyang polygon for 1916–1929). Population: the official figure of 1928 (441.8 million).', 'Cliopatria（gis）：取1914—1915年快照，用于军阀时期（各派系所据省份仍属民国；Cliopatria于1916—1929年无北洋多边形）。人口：1928年官方数字（4.418亿）。'),
               (7881.2, 1930, *G, 474.78, 1931, 'published', 'enwiki', 'disputed', f'{CL}: 1930–1931 snapshot; Manchuria under Manchukuo from 1932 counts to nobody (T3). Population: the official figure of 1931 (474.78 million).', 'Cliopatria（gis）：1930—1931年快照；1932年起伪满洲国统治之东北不计入任何政权（T3）。人口：1931年官方数字（4.7478亿）。'),
               (7066.5, 1937, *G, 471.1, 1937, *DV, f'{CL}: 1936–1937 snapshot, before the Japanese advance; Free China under Chongqing is 4.19 million in 1939–1942. Population: the official figure of 1936 (471.1 million), at the start of the war.', 'Cliopatria（gis）：1936—1937年快照，日军推进之前；重庆国民政府辖区1939—1942年为419万。人口：1936年官方数字（4.711亿），即战争开始时。'),
               (6451.8, 1946, *G, 461.0, 1947, 'published', 'enwiki', 'disputed', f'{CL}: 1946 snapshot (with Taiwan; the Communist areas are drawn separately). Population: the official figure of 1947 (461 million).', 'Cliopatria（gis）：1946年快照（含台湾；共产党区域单独绘出）。人口：1947年官方数字（4.61亿）。')])
TIBA = ('Cliopatria\'s "Tibet" polygon for the Ganden Phodrang', 'Cliopatria之“西藏”（甘丹颇章）多边形')
rows(PH[TIB], [(1366.0, 1920, *G, 1.0, 1920, *E_, f'{CL}: 1918–1925 snapshot, after the Sino-Tibetan war of 1917–1918 (Chamdo and western Kham). Population: estimate.', 'Cliopatria（gis）：1918—1925年快照，1917—1918年藏汉战事后（昌都与康区西部）。人口：估计。'),
               (910.7, 1947, *G, 1.0, 1947, *E_, f'{CL}: 1947 snapshot (the 1932 settlement left Tibet west of the Upper Yangtze). Population: estimate.', 'Cliopatria（gis）：1947年快照（1932年议和后西藏退至金沙江以西）。人口：估计。')])
MG = f'{CL}: Mongolian People\'s Republic'
rows(PH[MPR], [(1570.0, 1935, *G, 0.74, 1935, *E_, f'{MG}, 1932–1937 snapshot. Population: about 0.74 million at the census of 1935 (estimate; the census figure was not read).', 'Cliopatria（gis）：1932—1937年快照。人口：1935年调查约74万（估计；未读到原数）。'),
               (1572.7, 1946, *G, 0.76, 1944, *E_, f'{MG}, 1946 snapshot. Population: about 0.76 million at the census of 1944 (estimate).', 'Cliopatria（gis）：1946年快照。人口：1944年调查约76万（估计）。'),
               (1569.5, 1989, *G, 2.04, 1989, *E_, f'{MG}, 1950–1990 snapshot. Population: about 2.04 million at the census of 1989 (growth above 2.5% a year from 1956, NSO).', 'Cliopatria（gis）：1950—1990年快照。人口：1989年调查约204万（1956年起年增2.5%以上，国家统计局）。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='polity-level legacy row replaced by phase rows (§7b, S101)', source='enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def alive(pid, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    return any(not (e < a or s > b) for a, b in sp)
def can_mark(pid, mk, s, e):
    sp = [(int(x['start']), int(x['end']) if x['end'] else 9999) for x in d.spans(pid)]
    if mk == 'start':
        return any(s <= a <= e for a, _ in sp)
    if mk == 'end':
        return any(s <= b <= e for _, b in sp)
    if mk == 'phase':
        return any(s <= int(p['start']) <= e and int(p['start']) != min(a for a, _ in sp) for p in d.phases(pid))
    return True
def ev(en, zh, typ, s, e, links, nen, nzh, src=W):
    ok_ = []
    for ln in links:
        pid, role, mk = (ln + ('',))[:3] if len(ln) == 2 else ln
        if not any(p['polity_id'] == pid for p in d.t['polities']) or not alive(pid, s, e):
            continue
        ok_.append((pid, role, mk if (mk and can_mark(pid, mk, s, e)) else ''))
    if not any(p in ALL for p, _, _ in ok_):
        return None
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=ok_)
d.link_event('E00679', QING, 'party', 'phase', source='enwiki')        # Battle of Shanhai Pass -> phase 1644
d.link_event('E00691', QING, 'party', 'phase', source='enwiki')        # Battle of Penghu -> phase 1683
d.link_event('E00671', EMPJ, 'party', 'start', source='enwiki')        # Boshin War -> start 1868
d.link_event('E00638', EMPJ, 'party', '', source='enwiki')
# Qing
ev('Seven Grievances', '七大恨', 'evt.independence', 1618, 1618, [(QING, 'party'), (MING, 'affected')], 'Nurhaci renounced Ming overlordship and attacked Fushun.', '努尔哈赤告天七大恨，叛明并攻抚顺。')
ev('Proclamation of the Great Qing', '建号大清', 'evt.reform', 1636, 1636, [(QING, 'party')], 'Hong Taiji took the imperial title at Mukden and renamed the state Great Qing.', '皇太极于盛京称帝，改国号为大清。')
ev('Treaty of Nerchinsk', '尼布楚条约', 'evt.treaty', 1689, 1689, [(QING, 'party')], 'The Qing and Russia fixed their border along the Argun and the Stanovoy Range.', '清俄以额尔古纳河与外兴安岭划界。')
ev('Dolon Nor assembly', '多伦会盟', 'evt.congress', 1691, 1691, [(QING, 'party')], 'The Khalkha princes, driven out by Galdan, submitted to the Kangxi Emperor; Outer Mongolia joined the Qing.', '为噶尔丹所逐之喀尔喀诸部于多伦向康熙帝称臣；外蒙古归清。')
ev('Qing expedition to Tibet (1720)', '驱准保藏', 'evt.invasion', 1720, 1720, [(QING, 'party')], 'Qing armies drove the Dzungars from Lhasa and installed the 7th Dalai Lama; a Qing garrison and later ambans followed.', '清军逐准噶尔出拉萨，护送七世达赖喇嘛坐床；其后驻军并设驻藏大臣。')
ev('Grand Council', '设立军机处', 'evt.reform', 1729, 1729, [(QING, 'party')], 'Yongzheng created the Grand Council, which became the centre of imperial government.', '雍正设军机处，成为中枢。')
ev('Canton System', '一口通商', 'evt.reform', 1757, 1757, [(QING, 'party')], 'Qianlong confined Western trade to Canton under the Cohong merchants.', '乾隆限西洋贸易于广州，由公行经营。')
ev('White Lotus Rebellion', '川楚白莲教起义', 'evt.revolt', 1794, 1804, [(QING, 'party')], 'A sectarian rising in the Han river highlands, suppressed with local militias at great cost.', '汉水山区之白莲教起义，赖团练镇压，耗费甚巨。')
ev('First Opium War', '第一次鸦片战争', 'evt.war', 1839, 1842, [(QING, 'party')], 'Britain defeated the Qing; the Treaty of Nanking ceded Hong Kong and opened five ports.', '英国击败清朝；《南京条约》割香港、开五口。')
ev('Treaty of Aigun and Convention of Peking', '瑷珲条约与北京条约', 'evt.treaty', 1858, 1860, [(QING, 'party')], 'Russia gained the lands north of the Amur and east of the Ussuri (Outer Manchuria).', '俄国取得黑龙江以北、乌苏里江以东之地（外东北）。')
ev('Second Opium War', '第二次鸦片战争', 'evt.war', 1856, 1860, [(QING, 'party')], 'Britain and France took Beijing and burned the Old Summer Palace; the Qing opened more ports and accepted legations.', '英法攻占北京、焚圆明园；清朝增开口岸、允许公使驻京。')
ev('Xinyou coup', '辛酉政变', 'evt.coup', 1861, 1861, [(QING, 'party', 'phase')], 'Empresses Dowager Cixi and Ci\'an and Prince Gong removed the eight regents named by Xianfeng.', '慈禧、慈安两宫太后与恭亲王除去咸丰所命八大臣。')
ev('Dungan Revolt', '同治回乱', 'evt.revolt', 1862, 1877, [(QING, 'party')], 'Muslim risings in Shaanxi, Gansu and Xinjiang; Zuo Zongtang reconquered the north-west and Xinjiang (1877).', '陕甘与新疆回民起事；左宗棠平定西北并收复新疆（1877年）。')
ev('First Sino-Japanese War', '甲午战争', 'evt.war', 1894, 1895, [(QING, 'party'), (EMPJ, 'party'), (JOS, 'affected')], 'Japan defeated the Qing over Korea; the Treaty of Shimonoseki ceded Taiwan and ended Qing suzerainty over Korea.', '日本因朝鲜问题击败清朝；《马关条约》割台湾，终止清对朝鲜之宗主权。')
ev('Treaty of Shimonoseki', '马关条约', 'evt.treaty', 1895, 1895, [(QING, 'party', 'phase'), (EMPJ, 'party')], 'The Qing ceded Taiwan and the Pescadores, recognised Korea\'s independence and paid an indemnity.', '清朝割台湾、澎湖，承认朝鲜独立并赔款。')
ev('Hundred Days\' Reform', '戊戌变法', 'evt.reform', 1898, 1898, [(QING, 'party')], 'The Guangxu Emperor\'s reforms, ended after 103 days by Cixi\'s coup.', '光绪帝变法，百余日后为慈禧政变所终止。')
ev('Boxer Rebellion', '义和团运动', 'evt.war', 1899, 1901, [(QING, 'party'), (EMPJ, 'party')], 'The court backed the Boxers against the legations; the Eight-Nation Alliance took Beijing and imposed the Boxer Protocol.', '朝廷借义和团攻使馆；八国联军占北京，订《辛丑条约》。')
ev('Abolition of the imperial examinations', '废除科举', 'evt.reform', 1905, 1905, [(QING, 'party')], 'Part of the New Policies, ending the examination system after 1,300 years.', '新政之一，终结一千三百年之科举。')
ev('Xinhai Revolution', '辛亥革命', 'evt.revolution', 1911, 1912, [(QING, 'party', 'end'), (ROC, 'party', 'start')], 'From the Wuchang Uprising (10 October 1911) the provinces seceded; the Republic was proclaimed and the emperor abdicated.', '自武昌起义（1911年10月10日）起各省独立；共和国成立，清帝退位。')
# Taiping
ev('Jintian Uprising', '金田起义', 'evt.revolt', 1851, 1851, [(TAI, 'party', 'start'), (QING, 'party')], 'The God Worshippers rose at Jintian and proclaimed the Heavenly Kingdom.', '拜上帝会于金田起事，宣告太平天国。')
ev('Taiping Rebellion', '太平天国战争', 'evt.civil_war', 1850, 1864, [(QING, 'party'), (TAI, 'party')], 'The civil war between the Qing and the Taiping, in which some 20 to 30 million people died.', '清朝与太平天国之内战，死亡约两三千万人。')
ev('Taiping capture of Nanjing', '太平军攻克南京', 'evt.siege', 1853, 1853, [(TAI, 'party'), (QING, 'party')], 'The Taiping took Nanjing (19 March 1853) and made it Tianjing.', '太平军攻克南京（1853年3月19日），定为天京。')
ev('Tianjing incident', '天京事变', 'evt.coup', 1856, 1856, [(TAI, 'party', 'phase')], 'Wei Changhui killed Yang Xiuqing and thousands of his followers; Wei was then executed and Shi Dakai left Tianjing.', '韦昌辉杀杨秀清及其部属数千人；韦旋被诛，石达开出走。')
ev('Third Battle of Nanking', '天京陷落', 'evt.siege', 1864, 1864, [(TAI, 'party', 'end'), (QING, 'party')], 'Zeng Guoquan\'s Xiang Army stormed Tianjing (19 July 1864).', '曾国荃湘军攻破天京（1864年7月19日）。')
# Empire of Japan
ev('Abolition of the han system', '废藩置县', 'evt.reform', 1871, 1871, [(EMPJ, 'party')], 'The domains were replaced by prefectures under the central government.', '以中央直辖之府县取代诸藩。')
ev('Satsuma Rebellion', '西南战争', 'evt.revolt', 1877, 1877, [(EMPJ, 'party')], 'Saigō Takamori\'s rising of former samurai, crushed by the conscript army.', '西乡隆盛率士族起事，为征兵制军队所平。')
ev('Meiji Constitution', '明治宪法', 'evt.constitution', 1889, 1890, [(EMPJ, 'party', 'phase')], 'Promulgated 11 February 1889; the first Imperial Diet met in November 1890.', '1889年2月11日颁布；1890年11月召开第一届帝国议会。')
ev('Russo-Japanese War', '日俄战争', 'evt.war', 1904, 1905, [(EMPJ, 'party'), (QING, 'affected')], 'Japan defeated Russia; the Treaty of Portsmouth gave it southern Sakhalin, Kwantung and a free hand in Korea.', '日本击败俄国；《朴茨茅斯和约》使其得库页岛南部、关东州并独占朝鲜。')
ev('Japan–Korea Annexation Treaty', '日韩合并条约', 'evt.annexation', 1910, 1910, [(EMPJ, 'party')], 'Japan annexed Korea (29 August 1910).', '日本吞并朝鲜（1910年8月29日）。')
ev('Great Kantō earthquake', '关东大地震', 'evt.natural_disaster', 1923, 1923, [(EMPJ, 'affected')], 'The earthquake and fires destroyed much of Tokyo and Yokohama and killed about 105,000 people.', '地震与火灾毁东京、横滨大半，死者约10.5万人。')
ev('General Election Law of 1925', '普通选举法', 'evt.reform', 1925, 1925, [(EMPJ, 'party')], 'Universal male suffrage, passed with the Peace Preservation Law.', '男子普选，与治安维持法同时通过。')
ev('Mukden Incident', '九一八事变', 'evt.invasion', 1931, 1932, [(EMPJ, 'party'), (ROC, 'party')], 'The Kwantung Army staged a railway explosion and occupied Manchuria, where Manchukuo was set up (1932).', '关东军制造铁路爆炸、占领东北，1932年扶植伪满洲国。')
ev('May 15 Incident', '五一五事件', 'evt.coup', 1932, 1932, [(EMPJ, 'party', 'phase')], 'Naval officers assassinated Prime Minister Inukai; no party cabinet was formed again before 1945.', '海军军官刺杀犬养毅首相；至1945年不再组成政党内阁。')
ev('Second Sino-Japanese War', '抗日战争', 'evt.war', 1937, 1945, [(EMPJ, 'party'), (ROC, 'party', 'phase')], 'From the Marco Polo Bridge Incident (7 July 1937) to Japan\'s surrender.', '自卢沟桥事变（1937年7月7日）至日本投降。')
ev('Battles of Khalkhin Gol', '哈拉哈河战役', 'evt.battle', 1939, 1939, [(EMPJ, 'party'), (MPR, 'party')], 'Soviet and Mongolian forces under Zhukov defeated the Japanese Sixth Army on the Mongolian border.', '朱可夫指挥苏蒙军在蒙古边境击败日军第六军。')
ev('Pacific War', '太平洋战争', 'evt.war', 1941, 1945, [(EMPJ, 'party'), (ROC, 'party')], 'From the attack on Pearl Harbor and the invasion of South-East Asia (December 1941) to the surrender.', '自偷袭珍珠港与入侵东南亚（1941年12月）至投降。')
ev('Surrender of Japan', '日本投降', 'evt.treaty', 1945, 1945, [(EMPJ, 'party', 'end'), (ROC, 'party', 'phase')], 'Japan accepted the Potsdam Declaration (15 August) and signed the instrument of surrender (2 September 1945).', '日本接受波茨坦公告（8月15日），签署投降书（1945年9月2日）。')
# Bogd Khanate
ev('Mongolian Revolution of 1911', '外蒙古独立', 'evt.independence', 1911, 1911, [(BOGD, 'party', 'start'), (QING, 'affected')], 'The Khalkha princes and lamas expelled the Qing amban and enthroned the Bogd Khan.', '喀尔喀王公与喇嘛驱逐清朝大臣，拥立博克多汗。')
ev('Treaty of Kyakhta (1915)', '中俄蒙协约', 'evt.treaty', 1915, 1915, [(BOGD, 'party', 'phase' if KYA else 'end'), (ROC, 'party')], 'Russia, China and Mongolia recognised Outer Mongolia\'s autonomy under Chinese suzerainty.', '俄、中、蒙承认外蒙古在中国宗主权下自治。')
ev('Occupation of Mongolia (1919)', '徐树铮收复外蒙', 'evt.invasion', 1919, 1919, [(BOGD, 'affected', 'end' if KYA else ''), (ROC, 'party')], 'Xu Shuzheng\'s troops occupied Urga and forced the cancellation of autonomy (November 1919).', '徐树铮部占领库伦，迫使撤销自治（1919年11月）。')
ev('Mongolian Revolution of 1921', '1921年蒙古革命', 'evt.revolution', 1921, 1921, [(BOGD, 'party')], 'The People\'s Party and the Red Army drove out Ungern-Sternberg and set up the People\'s Government (July 1921).', '人民党与红军驱逐恩琴，建立人民政府（1921年7月）。')
ev('Constitution of the Mongolian People\'s Republic (1924)', '1924年蒙古人民共和国宪法', 'evt.constitution', 1924, 1924, [(BOGD, 'party', 'end'), (MPR, 'party', 'start')], 'The First Great Khural proclaimed the republic (26 November 1924).', '第一届国家大呼拉尔宣布成立共和国（1924年11月26日）。')
# Republic of China
ev('Second Revolution', '二次革命', 'evt.revolt', 1913, 1913, [(ROC, 'party')], 'The Kuomintang\'s rising against Yuan Shikai, defeated within two months.', '国民党讨袁之役，两月而败。')
ev('National Protection War', '护国战争', 'evt.civil_war', 1915, 1916, [(ROC, 'party')], 'Yunnan and other provinces rose against Yuan Shikai\'s monarchy, which he abolished in March 1916.', '云南等省起兵反对袁世凯帝制，袁于1916年3月撤销帝制。')
ev('Manchu Restoration', '张勋复辟', 'evt.restoration', 1917, 1917, [(ROC, 'party')], 'Zhang Xun restored Puyi for twelve days in July 1917 (recorded as an exclusion, screening C162).', '1917年7月张勋拥溥仪复辟十二日（作为排除项记录，筛选C162）。')
ev('Constitutional Protection Movement', '护法运动', 'evt.revolt', 1917, 1922, [(ROC, 'party')], 'Sun Yat-sen\'s military government at Guangzhou against the Beiyang government.', '孙中山于广州组织军政府反对北洋政府。')
ev('May Fourth Movement', '五四运动', 'evt.revolt', 1919, 1919, [(ROC, 'party')], 'Student protests against the Versailles settlement on Shandong, part of the New Culture Movement.', '学生抗议巴黎和会山东问题之决定，为新文化运动之一部分。')
ev('Northern Expedition', '北伐', 'evt.civil_war', 1926, 1928, [(ROC, 'party', 'phase')], 'The National Revolutionary Army defeated the northern warlords and took Beijing (June 1928); the Northeast changed its flags in December 1928.', '国民革命军击败北洋军阀、取北京（1928年6月）；同年12月东北易帜。')
ev('Shanghai massacre', '四一二事件', 'evt.coup', 1927, 1927, [(ROC, 'party')], 'Chiang Kai-shek\'s purge of the Communists ended the First United Front.', '蒋介石清党，第一次国共合作破裂。')
ev('Central Plains War', '中原大战', 'evt.civil_war', 1930, 1930, [(ROC, 'party')], 'Chiang Kai-shek defeated the coalition of Yan Xishan, Feng Yuxiang and Wang Jingwei.', '蒋介石击败阎锡山、冯玉祥、汪精卫联军。')
ev('Xi\'an Incident', '西安事变', 'evt.coup', 1936, 1936, [(ROC, 'party')], 'Zhang Xueliang detained Chiang Kai-shek to force a united front against Japan.', '张学良扣押蒋介石，迫其联共抗日。')
ev('Constitution of the Republic of China', '中华民国宪法', 'evt.constitution', 1947, 1947, [(ROC, 'party')], 'In force 25 December 1947; suspended in part by the Temporary Provisions (May 1948).', '1947年12月25日施行；1948年5月部分为临时条款所冻结。')
ev('Chinese Civil War (1945–1949)', '第二次国共内战', 'evt.civil_war', 1945, 1949, [(ROC, 'party', 'end')], 'The Communists defeated the Nationalists and proclaimed the People\'s Republic; the government moved to Taiwan.', '共产党击败国民党，建立中华人民共和国；国民政府迁台。')
# Tibet
ev('Expulsion of the Qing garrison from Lhasa', '驱逐拉萨清军', 'evt.independence', 1912, 1913, [(TIB, 'party', 'start'), (ROC, 'affected')], 'After fighting in Lhasa the Qing troops surrendered (Three-Point Agreement, 12 August 1912) and left by January 1913.', '拉萨交战后清军投降（《三点协议》，1912年8月12日），至1913年1月撤离。')
ev('Treaty of friendship between Tibet and Mongolia', '蒙藏条约', 'evt.treaty', 1913, 1913, [(TIB, 'party'), (BOGD, 'party')], 'Signed at Urga (January 1913); its validity is disputed.', '于库伦签订（1913年1月）；其效力有争议。')
ev('Simla Convention', '西姆拉会议', 'evt.treaty', 1914, 1914, [(TIB, 'party'), (ROC, 'party')], 'Signed by Britain and Tibet only (McMahon Line); China refused to sign.', '仅英藏签署（麦克马洪线）；中国拒签。')
ev('Sino-Tibetan war of 1917–1918', '第二次康藏纠纷', 'evt.war', 1917, 1918, [(TIB, 'party'), (ROC, 'party')], 'The Tibetan army took Chamdo and western Kham; the Rongbatsa truce (1918) fixed the line.', '藏军夺取昌都与康区西部；绒坝岔停战协定（1918年）划线。')
ev('Lungshar affair', '龙厦事件', 'evt.coup', 1934, 1934, [(TIB, 'party', 'phase')], 'After the 13th Dalai Lama\'s death, the reformer Lungshar was arrested and blinded (May 1934) and Reting Rinpoche became regent.', '十三世达赖喇嘛圆寂后，改革派龙厦被捕并被剜目（1934年5月），热振活佛出任摄政。')
ev('Reting conspiracy', '热振事件', 'evt.coup', 1947, 1947, [(TIB, 'party')], 'The former regent Reting was arrested for a plot against the regent Taktra and died in prison.', '前摄政热振被控谋害摄政达扎，被捕后死于狱中。')
ev('Battle of Chamdo', '昌都战役', 'evt.battle', 1950, 1950, [(TIB, 'party', 'end' if TIB1 == 1950 else '')], 'The PLA destroyed the Tibetan army in Kham and took Chamdo (6–19 October 1950).', '解放军歼灭康区藏军、攻取昌都（1950年10月6—19日）。')
ev('Seventeen Point Agreement', '十七条协议', 'evt.treaty', 1951, 1951, [(TIB, 'party', 'end' if TIB1 == 1951 else '')], 'Signed in Beijing (23 May 1951); the Dalai Lama accepted it on 24 October 1951 and later repudiated it as made under duress.', '于北京签订（1951年5月23日）；达赖喇嘛于1951年10月24日认可，后称系被迫而否认。')
# Mongolian People's Republic
ev('Seventh Congress of the Mongolian People\'s Revolutionary Party', '蒙古人民革命党七大', 'evt.congress', 1928, 1928, [(MPR, 'party')], 'The Comintern-backed left removed Dambadorj and the rightists and began confiscation and collectivisation.', '共产国际支持之左派撤换丹巴道尔吉等右派，开始没收与集体化。')
ev('1932 armed uprising in Mongolia', '1932年蒙古武装起义', 'evt.revolt', 1932, 1932, [(MPR, 'party')], 'Risings in the west led by lamas against collectivisation, put down with Soviet help; the New Turn Policy followed.', '西部以喇嘛为首之反集体化起事，在苏联协助下镇压；随后推行“新转向政策”。')
ev('New Turn Policy', '新转向政策', 'evt.reform', 1932, 1932, [(MPR, 'party')], 'The party ended collectivisation and the attacks on private herding (June 1932).', '党停止集体化与对私人牧业之冲击（1932年6月）。')
ev('Constitution of the Mongolian People\'s Republic (1940)', '1940年蒙古人民共和国宪法', 'evt.constitution', 1940, 1940, [(MPR, 'party')], 'The second constitution on the Soviet model, with a new flag and emblem.', '仿苏之第二部宪法，并定新国旗、国徽。')
ev('Mongolian independence referendum (1945)', '外蒙古独立公投', 'evt.independence', 1945, 1946, [(MPR, 'party'), (ROC, 'party')], 'After the Yalta agreement, the referendum of October 1945 led the Republic of China to recognise Mongolia\'s independence (January 1946).', '雅尔塔协定后，1945年10月公投，中华民国于1946年1月承认蒙古独立。')
ev('Mongolian Revolution of 1990', '1990年蒙古民主革命', 'evt.revolution', 1990, 1990, [(MPR, 'party', 'end')], 'Hunger strikes and protests led the Politburo to resign (March) and the party\'s leading role to be deleted (May 1990).', '绝食与抗议迫使政治局辞职（3月），删除党之领导地位（1990年5月）。')

# ------------------------------------------------------------------ 9. flags (§7c, strict)
FL = [(QING, 1862, 1889, 'Flag of the Qing Dynasty (1862-1889).svg', 'Yellow Dragon Flag (triangular)', '黄龙旗（三角）', 'official', 'probable',
       'Adopted in 1862 for government and naval vessels and used to represent China on diplomatic occasions and at exhibitions (enwiki); FOTW dates the triangular dragon ensign with a red sun from 1872/1873, after a green flag with a yellow cross (1867); the 1862 start is disputed between these.',
       '1862年定为官船、兵船用旗，亦于外交场合与博览会代表中国（英文维基）；FOTW以带红日之三角龙旗始于1872/1873年，此前曾用绿底黄十字旗（1867年）；1862年之始年因此有争议。'),
      (QING, 1889, 1912, 'Flag of the Qing Dynasty (1889-1912).svg', 'Yellow Dragon Flag', '黄龙旗', 'official', 'probable',
       'Rectangular version promulgated as the national flag (1888, in use from 1889; enwiki, FOTW); replaced by the Five-Coloured Flag in the provinces from January 1912.',
       '长方形国旗（1888年颁布，1889年使用；英文维基、FOTW）；1912年1月起各省改用五色旗。'),
      (EMPJ, 1870, 1945, 'Flag of Japan (1870–1999).svg', 'Hinomaru', '日之丸', 'official', 'probable',
       'Prescribed as the national flag for merchant ships by Proclamation No. 57 (27 February 1870) and flown at government buildings from 1872 (Web Japan); the legal national flag 1870–1885 and the de facto national flag on land thereafter until the law of 1999 (enwiki, FOTW). The Hinomaru of the Edo shogunate (1854) was a ship flag and is not recorded for Edo (S100 Q3).',
       '1870年2月27日太政官布告第57号定为商船国旗，1872年起悬于官署（Web Japan）；1870—1885年为法定国旗，此后在陆上为事实国旗，至1999年立法（英文维基、FOTW）。江户幕府1854年之日之丸为船旗，未记于江户（S100 Q3）。'),
      (BOGD, 1911, BOGD1_END, 'Flag of Bogd Khaanate Mongolia.svg', 'Flag of the Bogd Khanate', '博克多汗国旗', 'attested', 'probable',
       'Adopted with the declaration of independence (December 1911): a yellow banner with the Soyombo, prayer letters and red silk tails; the design was not uniform (enwiki "Flag of Mongolia", "List of Mongolian flags"; the Commons drawing was redrawn in 2021).',
       '随宣布独立采用（1911年12月）：黄色旗面饰索永布、经文字母与红色丝带；样式不统一（英文维基“蒙古国旗”“蒙古旗帜列表”；维基共享资源之图于2021年重绘）。'),
      (BOGD, 1921, 1924, 'Flag of Bogd Khaanate Mongolia.svg', 'Flag of the Bogd Khanate', '博克多汗国旗', 'attested', 'probable',
       'Used again after the restoration (enwiki: 1911–1920 and 1921–1924).', '复位后再度使用（英文维基：1911—1920、1921—1924年）。'),
      (ROC, 1912, 1928, 'Flag of China (1912–1928).svg', 'Five-Coloured Flag', '五色旗', 'official', 'probable',
       'Adopted as the national flag by the Provisional Senate (10 January 1912; proclaimed by Yuan Shikai 8 June 1912) and abolished on 17 December 1928 (FOTW cn-nwarf); the Guangzhou governments used the Blue Sky, White Sun flag, and the Empire of China (1915–1916) a variant.',
       '临时参议院定为国旗（1912年1月10日；袁世凯于1912年6月8日公布），1928年12月17日废止（FOTW cn-nwarf）；广州政府用青天白日满地红旗，中华帝国（1915—1916年）用变体。'),
      (ROC, 1928, 1949, 'Flag of the Republic of China.svg', 'Blue Sky, White Sun, and a Wholly Red Earth', '青天白日满地红旗', 'official', 'probable',
       'Made the national flag on 17 December 1928 after the Northern Expedition (FOTW; enwiki); designed by Lu Haodong (canton, 1895) and Sun Yat-sen (red field, 1906).',
       '北伐后于1928年12月17日定为国旗（FOTW；英文维基）；陆皓东设计（青天白日，1895年），孙中山加满地红（1906年）。'),
      (TIB, max(1916, TIB0), TIB1, 'Flag of Tibet.svg', 'Snow Lion Flag', '雪山狮子旗', 'attested', 'probable',
       'Adopted by the 13th Dalai Lama in 1916 for the army regiments, according to Tsarong Dasang Dadul; seen over a Tibetan government building by Eric Teichman (1917–1918) and printed in National Geographic (1934) (enwiki, FOTW). FOTW records a different design for 1920–c. 1925, not recorded here; the 14th Dalai Lama told Mao (1954) that Tibet had an army flag.',
       '据擦绒·达桑占堆，十三世达赖喇嘛于1916年为各团队采用；台克满于1917—1918年见于藏政府建筑之上，1934年刊于《国家地理》（英文维基、FOTW）。FOTW另载1920—约1925年之不同设计，此处未录；十四世达赖喇嘛1954年对毛泽东称西藏有军旗。'),
      (MPR, 1924, 1940, "Flag of the Mongolian People's Republic (1924–1940).svg", 'Flag of the Mongolian People\'s Republic', '蒙古人民共和国国旗', 'official', 'probable',
       'Described in the constitution of 26 November 1924 (red with the state emblem); the exact design was not standardised (enwiki). The red–blue–red flag with a white disc sometimes dated 1930–1940 is not attested in use (enwiki).',
       '1924年11月26日宪法所定（红底饰国徽）；样式未统一（英文维基）。有时称1930—1940年使用之红蓝红带白圆旗无使用证据（英文维基）。'),
      (MPR, 1940, 1945, "Flag of the Mongolian People's Republic (1940–1945).svg", 'Flag of the Mongolian People\'s Republic', '蒙古人民共和国国旗', 'official', 'probable',
       'Introduced with the constitution of 30 June 1940: red with the new emblem and the letters БНМАУ (enwiki; Britannica).', '随1940年6月30日宪法采用：红底饰新国徽及БНМАУ字样（英文维基；大英百科）。'),
      (MPR, 1945, 1990, "Flag of the Mongolian People's Republic (1945–1992).svg", 'Flag of the Mongolian People\'s Republic', '蒙古人民共和国国旗', 'official', 'probable',
       'Red–blue–red with the Soyombo and a star, adopted 10 June 1945 and written into the constitution in 1949 (enwiki); used until 1992.',
       '红蓝红三色饰索永布与五角星，1945年6月10日采用，1949年写入宪法（英文维基）；沿用至1992年。')]
for pid, s, e, f, en, zh, evd, cert, nen, nzh in FL:
    if s > e:
        continue
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source='enwiki;fotw' + (';webjapan_flag' if pid == EMPJ else ';britannica' if (pid, s) == (MPR, 1940) else ''),
               name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(QING, 'Qing Dynasty', 'Q8733', 'contains', 'Snapshots 1645–1911 (Tibet drawn separately until 1793)', '快照为1645—1911年（西藏至1793年单独绘出）'),
      (QING, 'Later Jin Dynasty', 'Q1062546', 'contains', 'Snapshots 1619–1644 (the Later Jin and the Great Qing before 1644)', '快照为1619—1644年（后金与入关前之大清）'),
      (TAI, 'Taiping Heavenly Kingdom', 'Q3486676', 'same', 'Snapshots 1853–1864', '快照为1853—1864年'),
      (EMPJ, 'Empire of Japan', 'Q188712', 'same', 'Snapshots 1868–1945; from 1932 the polygons include Manchukuo and the occupied lands, not counted here (§7b)', '快照为1868—1945年；1932年后多边形含伪满洲国与占领区，此处不计（§7b）'),
      (BOGD, 'Great Mongol State', 'Q7313', 'same', 'Snapshots 1912–1925', '快照为1912—1925年'),
      (ROC, 'Republic of China', 'Q148', 'part', 'Snapshots 1912–1915 and 1930–2024 (the Republic on the mainland, then on Taiwan; Cliopatria\'s Wikidata link is to the People\'s Republic)', '快照为1912—1915年及1930—2024年（大陆时期与台湾时期；Cliopatria之Wikidata链接指向中华人民共和国）'),
      (ROC, 'Empire of China', 'Q175379', 'contains', 'Snapshot 1916', '快照为1916年'),
      (ROC, 'Kuomintang', 'Q31113', 'contains', 'Snapshots 1917–1929: the southern governments and their expansion in the Northern Expedition', '快照为1917—1929年：南方政府及北伐中之扩张'),
      (TIB, 'Tibet', 'Q521263', 'part', 'Cliopatria\'s "Tibet" (1600–1952) covers successive regimes; the snapshots 1912–1952 are this polity', 'Cliopatria之“西藏”（1600—1952年）涵盖历代政权；1912—1952年快照即本政权'),
      (MPR, 'Mongolian People\'s Republic', 'Q212056', 'same', 'Snapshots 1926–1990', '快照为1926—1990年')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #2 Tang, #3 Northern Song,
#     #4 Joseon, #5 Kamakura, #11 Ottoman, #12 Rouran, #13 Mongol Empire; S90a Military yardstick; Xuhui's S97 guidance:
#     be sparing with A and S, and flag candidates for Stage 3C)
def G_(g, en, zh):
    return (g, en, zh)
RAT, CAL = {}, {}
def flag(key, en, zh):
    CAL[key] = ('Calibration flag (Stage 3C): ' + en, '校准标记（第3C阶段）：' + zh)
Q0 = dict(econ=G_('D', 'Small Jurchen economy of farming, hunting and the ginseng and fur trade with the Ming.', '女真小规模经济：农耕、狩猎与对明人参、毛皮贸易。'),
          mil=G_('C', 'United the Jianzhou and Hada Jurchen with the first banner companies.', '以初创之牛录统一建州与哈达诸部。'),
          cult=G_('C', 'Manchu script created (1599) from the Mongolian alphabet.', '以蒙古字母创制满文（1599年）。'),
          tech=G_('C', 'Iron working and fortified towns at Fe Ala and Hetu Ala.', '冶铁与费阿拉、赫图阿拉之城寨。'),
          gov=G_('C', 'Personal rule of a chieftain with clan companies and Ming titles.', '首领个人统治，辅以氏族牛录与明朝官职。'),
          soc=G_('C', 'Clan society with bondservants.', '有包衣之氏族社会。'))
RAT[QING] = ([Q0] if QING0 == 1587 else []) + [
    dict(econ=G_('C', 'Liaodong farmland worked by Han bondservants and tribute from Joseon; trade with the Ming cut off.', '辽东农地由汉人包衣耕作，兼收朝鲜贡赋；对明贸易断绝。'),
         mil=G_('B', 'Eight Banners defeated the Ming at Sarhu (1619), took Liaodong, Inner Mongolia and Joseon (1637).', '八旗于萨尔浒败明（1619年），取辽东、内蒙古并降服朝鲜（1637年）。'),
         cult=G_('C', 'Manchu script reformed (1632); translations of Chinese works and court ritual on the Ming model.', '满文改良（1632年）；翻译汉籍，仿明礼制。'),
         tech=G_('C', 'Red-barbarian cannon cast with captured Ming gunners.', '用所获明朝炮手铸造红衣大炮。'),
         gov=G_('B', 'Eight Banners as state, army and society; Six Ministries (1631) and the Lifan Yuan.', '八旗兼为国家、军队与社会；六部（1631年）与理藩院。'),
         soc=G_('C', 'Han Chinese of Liaodong enslaved or massacred in the 1620s; banner society.', '1620年代辽东汉人遭奴役或屠杀；八旗社会。')),
    dict(econ=G_('C', 'War, the coastal evacuation (1661–1683) and depression; recovery begins under Kangxi.', '战乱、迁界（1661—1683年）与萧条；康熙时始复苏。'),
         mil=G_('A', 'Conquered Ming China, crushed the Three Feudatories (1673–1681) and took Taiwan (1683).', '征服明朝中国，平三藩（1673—1681年），取台湾（1683年）。'),
         cult=G_('C', 'Ming scholarship continued largely by loyalists outside the court (no origin credit).', '明代学术多由朝外遗民延续（不计原创）。'),
         tech=G_('C', 'Ming technology taken over; Jesuit calendar and cannon at court.', '承袭明代技术；耶稣会士于朝廷修历铸炮。'),
         gov=G_('B', 'Ming bureaucracy kept under dual Manchu–Han offices; the queue order enforced.', '保留明朝官僚并满汉复职；推行剃发令。'),
         soc=G_('D', 'Massacres at Yangzhou and elsewhere, the coastal evacuation and banner land seizures.', '扬州等地屠杀、迁界与圈地。')),
    dict(econ=G_('A', 'Recovery and growth with the 1712 freeze on the poll tax and the merger of land and head taxes.', '经济恢复增长；1712年永不加赋，摊丁入亩。'),
         mil=G_('A', 'Defeated Galdan, held Russia at Albazin, took Khalkha (1691) and Tibet (1720).', '击败噶尔丹，雅克萨抗俄，收喀尔喀（1691年）与西藏（1720年）。'),
         cult=G_('B', 'Kangxi Dictionary (1716) and the Gujin tushu jicheng encyclopaedia.', '《康熙字典》（1716年）与《古今图书集成》。'),
         tech=G_('C', 'Jesuit survey maps (Huangyu quanlan tu, 1718); little indigenous innovation.', '耶稣会士测绘《皇舆全览图》（1718年）；本土创新有限。'),
         gov=G_('A', 'Yongzheng\'s Grand Council, palace memorials and the meltage-fee reform.', '雍正设军机处，行奏折制与火耗归公。'),
         soc=G_('B', 'Relief granaries and the abolition of hereditary debased status groups (1723–1731).', '常平仓赈济；削除贱籍（1723—1731年）。')),
    dict(econ=G_('A', 'Largest economy of its time; commercialised agriculture and the Canton trade.', '当时世界最大经济体；农业商品化与广州贸易。'),
         mil=G_('A', 'Ten Great Campaigns: Dzungaria and Altishahr conquered (1755–1759), but Burma and Vietnam failed.', '十全武功：平准噶尔与回部（1755—1759年），然缅甸、越南之役失利。'),
         cult=G_('A', 'Siku Quanshu, evidential scholarship and the novel Dream of the Red Chamber.', '《四库全书》、乾嘉考据与《红楼梦》。'),
         tech=G_('C', 'Agricultural and craft techniques spread; little new technology.', '农业与手工技术推广；新技术甚少。'),
         gov=G_('B', 'Strong centre, but the literary inquisition and late corruption under Heshen.', '中央强固，然有文字狱与晚期和珅之贪腐。'),
         soc=G_('B', 'Granary relief and tax remissions; population doubled without rising living standards.', '仓储赈济与蠲免；人口倍增而生活未见改善。')),
    dict(econ=G_('B', 'Still the largest economy, but the silver outflow from the opium trade hurt from the 1820s.', '仍为最大经济体，然1820年代起鸦片贸易致白银外流。'),
         mil=G_('C', 'Suppressed the White Lotus at great cost; defeated by Britain in the First Opium War.', '耗巨资镇压白莲教；第一次鸦片战争败于英国。'),
         cult=G_('B', 'Statecraft scholarship (Wei Yuan, Gong Zizhen) and continued evidential learning.', '经世之学（魏源、龚自珍）与考据学延续。'),
         tech=G_('C', 'No adoption of the industrial techniques then spreading in Europe.', '未采用当时欧洲兴起之工业技术。'),
         gov=G_('C', 'Fiscal strain, corruption and a fixed tax quota for a growing population.', '财政拮据、贪腐，税额固定而人口增长。'),
         soc=G_('C', 'Population pressure, opium addiction and banditry.', '人口压力、鸦片成瘾与匪患。')),
    dict(econ=G_('C', 'War devastated the lower Yangtze; the likin tax funded regional armies.', '战争摧残长江下游；厘金供养地方军队。'),
         mil=G_('D', 'Lost the Second Opium War; Beijing taken (1860) and the Taiping held the south-east.', '第二次鸦片战争失败；北京陷落（1860年），太平天国据东南。'),
         cult=G_('C', 'Court culture continued; much heritage destroyed, including the Old Summer Palace.', '宫廷文化延续；圆明园等大量文物被毁。'),
         tech=G_('C', 'First Western arms bought by regional commanders.', '地方统帅初购西洋军械。'),
         gov=G_('D', 'Central authority collapsed in the south; power passed to regional militia leaders.', '南方中央权力崩溃；权力转入地方团练首领。'),
         soc=G_('D', 'Tens of millions died in the Taiping and Nian wars and famines.', '太平天国、捻军战争与饥荒死者数千万。')),
    dict(econ=G_('C', 'Recovery of the Yangtze provinces; first arsenals, shipyards, mines and the China Merchants company.', '长江各省恢复；初建制造局、船政、矿务与招商局。'),
         mil=G_('C', 'Taiping and Dungan crushed, Xinjiang retaken (1877), but defeated by France (1885) and Japan (1895).', '平太平天国与回乱，收复新疆（1877年），然败于法国（1885年）与日本（1895年）。'),
         cult=G_('C', 'Translation of Western works at the Tongwen Guan and the Jiangnan Arsenal.', '同文馆与江南制造局翻译西书。'),
         tech=G_('C', 'Steamships, arsenals and telegraphs copied from the West, behind Japan.', '仿造西方轮船、军工与电报，落后于日本。'),
         gov=G_('C', 'Restoration of Confucian order with the Zongli Yamen for foreign affairs.', '恢复儒家秩序，设总理衙门办理外交。'),
         soc=G_('C', 'Postwar resettlement; famine of 1876–1879 killed about 10 million in the north.', '战后安置；1876—1879年丁戊奇荒北方死者约千万。')),
    dict(econ=G_('C', 'Treaty-port industry and railways, largely foreign-owned; the Boxer indemnity.', '通商口岸工业与铁路，多为外资；庚子赔款。'),
         mil=G_('D', 'Defeated by the Eight-Nation Alliance (1900); the New Army later turned against the dynasty.', '败于八国联军（1900年）；新军后反戈推翻清朝。'),
         cult=G_('C', 'Reform thought (Kang Youwei, Liang Qichao, Yan Fu\'s translations); exams abolished (1905).', '变法思想（康有为、梁启超，严复译著）；废科举（1905年）。'),
         tech=G_('C', 'Railways and telegraphs built mostly by foreign concessions.', '铁路与电报多由外国承办。'),
         gov=G_('C', 'New Policies and provincial assemblies (1909), too late to save the dynasty.', '新政与谘议局（1909年），未能挽救王朝。'),
         soc=G_('C', 'Modern schools spread; Boxer violence and famines.', '新式学堂推广；义和团之乱与饥荒。'))]
flag((QING, 2), 'Military A for the conquest of China; compare the Mongol and Ottoman conquests.', '军事A（征服中国）；参照蒙古与奥斯曼之征服。')
flag((QING, 3), 'Economy, Military and Governance A for High Qing (Kangxi–Yongzheng): possible S in Governance (Yongzheng reforms).', '盛清（康雍）经济、军事、治理皆A；治理或可S（雍正改革）。')
flag((QING, 4), 'Economy, Military and Culture A under Qianlong; Economy possible S (largest economy of its time).', '乾隆朝经济、军事、文化皆A；经济或可S（当时最大经济体）。')
RAT[TAI] = [dict(econ=G_('C', 'Sacred treasury and land system on paper; trade and taxes as before in practice.', '圣库与《天朝田亩制度》多在纸面；实际照旧征税通商。'),
                 mil=G_('B', 'Marched from Guangxi to Nanjing (1853) but its Northern Expedition was destroyed (1855).', '自广西进军南京（1853年），然北伐军覆没（1855年）。'),
                 cult=G_('C', 'Own scriptures, calendar and simplified official prose; Confucian texts banned.', '自有经典、天历与简化公文；禁儒书。'),
                 tech=G_('D', 'Older weapons and few firearms.', '武器陈旧，火器甚少。'),
                 gov=G_('C', 'Theocracy under Yang Xiuqing with separate men\'s and women\'s camps.', '杨秀清主持之神权政体，男女分营。'),
                 soc=G_('C', 'Banned footbinding, opium and concubinage in principle; families separated.', '原则上禁缠足、鸦片与纳妾；家庭被拆散。')),
            dict(econ=G_('C', 'Lower Yangtze cities taken (1860–1861) but trade and farming disrupted by war.', '取长江下游诸城（1860—1861年），然商贸农业为战事所扰。'),
                 mil=G_('C', 'Li Xiucheng\'s eastern campaign, then defeat by the Xiang Army and the Ever-Victorious Army.', '李秀成东征，后败于湘军与常胜军。'),
                 cult=G_('C', 'Hong Rengan\'s reform programme (Zizheng xinpian) never applied.', '洪仁玕《资政新篇》未及施行。'),
                 tech=G_('D', 'Some foreign arms bought; no production of its own.', '购得部分洋枪；无自产。'),
                 gov=G_('D', 'Power split among kings after the Tianjing incident; Hong withdrew from government.', '天京事变后诸王分权；洪秀全不理政。'),
                 soc=G_('D', 'Massacres and famine in the war zone; millions died.', '战区屠杀与饥荒；死者数百万。'))]
RAT[EMPJ] = [dict(econ=G_('B', 'Land tax reform, state factories, railways and the Bank of Japan (1882).', '地租改正、官营工厂、铁路与日本银行（1882年）。'),
                  mil=G_('B', 'Conscript army ended the Boshin and Satsuma revolts; expedition to Taiwan (1874).', '征兵军平定戊辰与西南之乱；出兵台湾（1874年）。'),
                  cult=G_('B', 'Civilisation and enlightenment: Fukuzawa Yukichi and Western learning.', '文明开化：福泽谕吉与西学。'),
                  tech=G_('B', 'Rapid transfer of Western industry, railways and telegraph.', '迅速引进西方工业、铁路与电报。'),
                  gov=G_('A', 'Abolition of the domains, a centralised state and cabinet government (1885).', '废藩置县，建立中央集权与内阁制（1885年）。'),
                  soc=G_('B', 'Legal end of the status classes and compulsory primary schooling (1872).', '废除身份等级，推行义务初等教育（1872年）。')),
             dict(econ=G_('A', 'Industrial revolution in textiles and steel (Yawata 1901) and the gold standard (1897).', '纺织与钢铁（1901年八幡）工业革命，金本位（1897年）。'),
                  mil=G_('A', 'Defeated China (1895) and Russia (1905), the first Asian victory over a European great power.', '击败中国（1895年）与俄国（1905年），亚洲国家首胜欧洲列强。'),
                  cult=G_('B', 'Natsume Sōseki and modern Japanese literature; Okakura and the art of the Meiji era.', '夏目漱石与日本近代文学；冈仓天心与明治美术。'),
                  tech=G_('B', 'Shipbuilding, railways and the Arisaka rifle; Kitasato\'s bacteriology.', '造船、铁路与有坂步枪；北里柴三郎之细菌学。'),
                  gov=G_('A', 'Meiji Constitution, Diet and a professional bureaucracy; unequal treaties revised (1899–1911).', '明治宪法、议会与专业官僚；修改不平等条约（1899—1911年）。'),
                  soc=G_('B', 'Near-universal schooling, but harsh mill labour and rural poverty.', '教育近乎普及，然工厂劳动严苛、农村贫困。')),
             dict(econ=G_('A', 'Wartime boom of 1914–1918 and a major industrial and trading power by 1930.', '1914—1918年战时繁荣，至1930年成为工业贸易大国。'),
                  mil=G_('A', 'Great power after 1919 with the world\'s third navy (Washington treaty, 1922).', '1919年后列强之一，海军居世界第三（1922年华盛顿条约）。'),
                  cult=G_('B', 'Taishō culture: Akutagawa, Tanizaki, mass media and cinema.', '大正文化：芥川、谷崎、大众传媒与电影。'),
                  tech=G_('B', 'Heavy and electrical industry, aircraft carriers (Hōshō 1922).', '重工业与电机工业，航空母舰（1922年凤翔）。'),
                  gov=G_('B', 'Party cabinets and universal male suffrage (1925), with the Peace Preservation Law.', '政党内阁与男子普选（1925年），兼治安维持法。'),
                  soc=G_('B', 'Urban middle class and labour movement; rice riots (1918) and harsh colonial rule.', '城市中产与工人运动；米骚动（1918年）与严酷殖民统治。')),
             dict(econ=G_('B', 'Heavy industry and armaments grew, then war destroyed much of the economy by 1945.', '重工业与军工扩张，至1945年经济多毁于战争。'),
                  mil=G_('A', 'Conquered eastern China and South-East Asia (1937–1942), then was destroyed (1945).', '征服中国东部与东南亚（1937—1942年），终遭毁灭（1945年）。'),
                  cult=G_('C', 'Censorship and wartime propaganda; Kawabata wrote through the period.', '审查与战时宣传；川端康成仍有创作。'),
                  tech=G_('A', 'Zero fighter, Yamato battleship and carrier aviation on a par with the leading powers.', '零式战机、大和舰与航母航空，与列强比肩。'),
                  gov=G_('C', 'Military dominance, assassinations and the Imperial Rule Assistance Association.', '军部主导、暗杀频仍与大政翼赞会。'),
                  soc=G_('D', 'Forced labour, comfort women and mass atrocities; Japan itself bombed and starved by 1945.', '强征劳工、慰安妇与大屠杀；至1945年本土遭轰炸与饥馑。'))]
flag((EMPJ, 0), 'Governance A for the Meiji centralisation.', '明治集权之治理A。')
flag((EMPJ, 1), 'Economy, Military and Governance A for the Meiji era; Military possible S (1905).', '明治时期经济、军事、治理皆A；军事或可S（1905年）。')
flag((EMPJ, 2), 'Economy and Military A (great power).', '经济与军事A（列强之一）。')
flag((EMPJ, 3), 'Military and Technology A (1937–1945).', '军事与技术A（1937—1945年）。')
BG1 = dict(econ=G_('D', 'Pastoral economy in debt to Chinese trading firms; Russian loans.', '游牧经济，负债于汉商；仰赖俄国贷款。'),
           mil=G_('C', 'Took Khovd (1912) and campaigned in Inner Mongolia (1913) with Russian arms.', '攻克科布多（1912年），以俄械出兵内蒙古（1913年）。'),
           cult=G_('C', 'Monastic culture; first newspapers and secular school in Urga.', '寺院文化；库伦首份报刊与世俗学校。'),
           tech=G_('D', 'Pastoral techniques; first telegraph and printing press via Russia.', '游牧技术；经俄国引入电报与印刷。'),
           gov=G_('C', 'Theocratic cabinet of five ministries; noble and monastic estates.', '五部神权内阁；王公与寺院领地。'),
           soc=G_('D', 'About a third of men were lamas; heavy debts and corvée.', '约三分之一男子为喇嘛；债务与徭役沉重。'))
RAT[BOGD] = [BG1] + ([dict(econ=G_('D', 'Pastoral economy; trade dependent on Russia, which collapsed after 1917.', '游牧经济；贸易依赖俄国，1917年后崩溃。'),
                          mil=G_('D', 'Small army; no defence against the Chinese occupation (1919).', '军队弱小；无力抵御中国占领（1919年）。'),
                          cult=G_('C', 'Monastic culture; the 1918 census.', '寺院文化；1918年人口调查。'),
                          tech=G_('D', 'Pastoral techniques.', '游牧技术。'),
                          gov=G_('C', 'Theocratic cabinet under nominal Chinese suzerainty.', '名义中国宗主权下之神权内阁。'),
                          soc=G_('D', 'Debt bondage and the burden of the monasteries.', '债务奴役与寺院负担。'))] if KYA else []) + [
             dict(econ=G_('D', 'Pastoral economy after war and the departure of Chinese merchants.', '战乱与汉商离去后之游牧经济。'),
                  mil=G_('C', 'People\'s army under Sükhbaatar, with the Red Army, defeated Ungern (1921).', '苏赫巴托尔之人民军与红军击败恩琴（1921年）。'),
                  cult=G_('C', 'Monastic culture with first party newspapers.', '寺院文化与初期党报。'),
                  tech=G_('D', 'Pastoral techniques.', '游牧技术。'),
                  gov=G_('C', 'People\'s Government with a limited monarch; purges of 1922.', '人民政府与有限君主；1922年清洗。'),
                  soc=G_('D', 'Feudal dues and debts; first steps against noble privilege.', '封建负担与债务；始削王公特权。'))]
RAT[ROC] = [dict(econ=G_('C', 'Light industry in the treaty ports; national finances dependent on foreign loans.', '通商口岸轻工业；国家财政依赖外债。'),
                 mil=G_('C', 'Beiyang Army crushed the Second Revolution but lost the National Protection War.', '北洋军平定二次革命，然护国战争失利。'),
                 cult=G_('B', 'New Youth (1915) began the New Culture Movement.', '《新青年》（1915年）开启新文化运动。'),
                 tech=G_('C', 'Railways and arsenals inherited from the Qing.', '继承清朝之铁路与兵工厂。'),
                 gov=G_('C', 'Parliament dissolved and the Empire of China attempted (1915–1916).', '解散国会，洪宪帝制（1915—1916年）。'),
                 soc=G_('C', 'Queue and footbinding discouraged; modern schools spread slowly.', '剪辫、劝禁缠足；新式学校缓慢推广。')),
            dict(econ=G_('C', 'Industrial boom in Shanghai and Tianjin (1914–1922) amid warlord taxation.', '上海、天津工业繁荣（1914—1922年），军阀横征。'),
                 mil=G_('D', 'Warlord wars; no national army until the Northern Expedition.', '军阀混战；北伐前无全国军队。'),
                 cult=G_('B', 'May Fourth and the New Culture Movement: Lu Xun, Hu Shi, vernacular literature.', '五四与新文化运动：鲁迅、胡适与白话文学。'),
                 tech=G_('C', 'Some modern industry and universities; little research.', '若干现代工业与大学；研究甚少。'),
                 gov=G_('D', 'Governments made by warlords at Beijing, rival governments at Guangzhou.', '北京政府由军阀操纵，广州另立政府。'),
                 soc=G_('D', 'Banditry, warlord levies and famines (1920–1921).', '匪患、军阀征敛与饥荒（1920—1921年）。')),
            dict(econ=G_('C', 'Nanjing decade: tariff autonomy, railways, the fabi currency (1935); rural crisis.', '南京十年：关税自主、铁路、法币（1935年）；农村危机。'),
                 mil=G_('C', 'Northern Expedition and campaigns against the Communists, but Manchuria lost (1931).', '北伐与围剿共产党，然丧失东北（1931年）。'),
                 cult=G_('B', 'Lu Xun, Ba Jin, Shen Congwen; Academia Sinica (1928) and Anyang excavations.', '鲁迅、巴金、沈从文；中央研究院（1928年）与殷墟发掘。'),
                 tech=G_('C', 'Universities and research institutes; limited industry.', '大学与研究机构；工业有限。'),
                 gov=G_('C', 'One-party tutelage with central control over only part of the provinces.', '一党训政，中央仅控制部分省份。'),
                 soc=G_('C', 'New Life Movement and civil code (1930); rural poverty and floods (1931).', '新生活运动与民法（1930年）；农村贫困与1931年水灾。')),
            dict(econ=G_('D', 'Coastal economy lost to Japan; inflation from 1940.', '沿海经济丧于日本；1940年起通货膨胀。'),
                 mil=G_('C', 'Held out in the interior for eight years and joined the Allied victory.', '坚守内地八年，参与同盟国胜利。'),
                 cult=G_('B', 'National Southwest Associated University kept higher learning alive.', '西南联大延续高等教育。'),
                 tech=G_('C', 'Industry moved inland on a small scale.', '工业小规模内迁。'),
                 gov=G_('C', 'Wartime government at Chongqing; seat on the UN Security Council (1945).', '重庆战时政府；联合国安理会席位（1945年）。'),
                 soc=G_('D', 'Henan famine (1942–1943), the Yellow River flood (1938) and tens of millions displaced.', '河南大饥荒（1942—1943年）、花园口决堤（1938年），数千万人流离。')),
            dict(econ=G_('D', 'Hyperinflation and the failed gold yuan (1948).', '恶性通胀，金圆券失败（1948年）。'),
                 mil=G_('D', 'Defeated by the Communists in the civil war.', '内战中败于共产党。'),
                 cult=G_('C', 'Universities and publishing continued under civil war.', '内战中大学与出版延续。'),
                 tech=G_('C', 'American aid equipment; little industry.', '美援装备；工业薄弱。'),
                 gov=G_('D', 'Constitution of 1947 suspended; corruption and the 228 Incident in Taiwan (1947).', '1947年宪法被冻结；贪腐与台湾二二八事件（1947年）。'),
                 soc=G_('D', 'Inflation ruined the urban middle class; war refugees.', '通胀摧毁城市中产；战争难民。'))]
flag((ROC, 1), 'Culture B for the May Fourth era: possible A (Lu Xun, the vernacular revolution).', '五四时期文化B；或可A（鲁迅、白话革命）。')
RAT[TIB] = [dict(econ=G_('D', 'Agro-pastoral economy with monastic and noble estates; wool trade with India.', '农牧经济，寺院与贵族庄园；对印羊毛贸易。'),
                 mil=G_('C', 'New army took Chamdo in 1917–1918; modernisation then stopped by the monasteries.', '新军于1917—1918年取昌都；其后改革为寺院所阻。'),
                 cult=G_('B', 'Gelug scholasticism with influence across Mongolia and the Himalaya.', '格鲁派经院学术，影响及于蒙古与喜马拉雅。'),
                 tech=G_('D', 'Traditional techniques; a mint, a small power plant and the telegraph from India.', '传统技术；造币厂、小电站与印度接入之电报。'),
                 gov=G_('C', 'The Dalai Lama\'s personal rule with the Kashag; tax registers revised.', '达赖喇嘛亲政与噶厦；清理赋役。'),
                 soc=G_('D', 'Serfdom (miser) bound to estates; few schools outside monasteries.', '农奴（米色）附于庄园；寺院外学校甚少。')),
            dict(econ=G_('D', 'Unchanged agro-pastoral economy; wartime trade with India and China.', '农牧经济未变；战时对印、对华贸易。'),
                 mil=G_('D', 'Army destroyed at Chamdo (1950).', '军队于昌都覆没（1950年）。'),
                 cult=G_('B', 'Monastic scholarship and the great Lhasa monasteries.', '寺院学术与拉萨三大寺。'),
                 tech=G_('D', 'Traditional techniques; first radio link in the 1940s.', '传统技术；1940年代初有无线电联络。'),
                 gov=G_('D', 'Regency struggles, the Reting affair (1947) and no reform.', '摄政之争，热振事件（1947年），无改革。'),
                 soc=G_('D', 'Serfdom and estate labour unchanged.', '农奴与庄园劳役依旧。'))]
RAT[MPR] = [dict(econ=G_('D', 'Pastoral economy; forced collectivisation (1929–1932) lost about a third of the livestock.', '游牧经济；强制集体化（1929—1932年）损失约三分之一牲畜。'),
                 mil=G_('C', 'People\'s Army trained and armed by the Soviet Union; used against the 1932 risings.', '苏联训练、装备之人民军；用于镇压1932年起事。'),
                 cult=G_('C', 'First secular schools and the Scientific Committee; attacks on the monasteries from 1929.', '首批世俗学校与经籍委员会；1929年起冲击寺院。'),
                 tech=G_('D', 'Pastoral techniques; first power station and industrial combine (1934).', '游牧技术；首座电站与工业联合企业（1934年）。'),
                 gov=G_('D', 'Party state steered by the Comintern; leftist confiscations and the 1932 uprising.', '共产国际操纵之党国；左倾没收与1932年起义。'),
                 soc=G_('D', 'Noble titles abolished; flight of herders and famine during collectivisation.', '废除王公爵位；集体化期间牧民外逃与饥荒。')),
            dict(econ=G_('C', 'War supplies to the Soviet Union; first five-year plan (1948).', '向苏联供应战时物资；第一个五年计划（1948年）。'),
                 mil=G_('C', 'Fought at Khalkhin Gol (1939) and in the 1945 Manchurian campaign beside the Red Army.', '与红军并肩参加哈拉哈河战役（1939年）与1945年东北之战。'),
                 cult=G_('D', 'Monasteries destroyed and most lamas killed or laicised; Cyrillic script and a university (1942).', '寺院被毁，喇嘛多遭杀害或还俗；西里尔字母与大学（1942年）。'),
                 tech=G_('C', 'Ulaanbaatar–Naushki railway (1949) and first industry.', '乌兰巴托—瑙什基铁路（1949年）与初期工业。'),
                 gov=G_('D', 'Choibalsan\'s dictatorship and the Great Repression (some 20,000–30,000 executed).', '乔巴山独裁与大清洗（约两三万人被处决）。'),
                 soc=G_('D', 'Terror against lamas, nobles and officials; literacy campaigns began.', '对喇嘛、王公与官员之恐怖；开始扫盲。')),
            dict(econ=G_('C', 'Collectivised herding (1959), Darkhan and the Erdenet copper mine with Soviet aid; stagnation in the 1980s.', '牧业集体化（1959年），苏援建达尔汗与额尔登特铜矿；1980年代停滞。'),
                 mil=G_('C', 'Small national army; Soviet troops returned (1966) and withdrew (1989–1990).', '国家军队规模小；苏军重返（1966年）后撤离（1989—1990年）。'),
                 cult=G_('C', 'Universal schooling and the Academy of Sciences (1961); traditional culture restricted until 1989.', '普及教育与科学院（1961年）；传统文化至1989年受限。'),
                 tech=G_('C', 'Industrial towns built with Soviet technology.', '以苏联技术兴建工业城市。'),
                 gov=G_('C', 'Tsedenbal\'s party rule, UN (1961) and Comecon (1962); party rule ended peacefully (1990).', '泽登巴尔之党治，加入联合国（1961年）与经互会（1962年）；1990年党治和平结束。'),
                 soc=G_('B', 'Near-universal literacy, free health care and rising life expectancy.', '识字率近乎普及，免费医疗，寿命提高。'))]
SRC_B = {QING, TAI, EMPJ}
for pid in ALL:
    ids, rows_ = PH[pid], RAT[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for i, (sid, g) in enumerate(zip(ids, rows_)):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        j = i - (1 if (pid == QING and QING0 == 1587) else 0)
        if pid == BOGD and not KYA and i >= 1:
            j = i + 1
        key = (pid, j)
        if key in CAL:
            f['note_en'], f['note_zh'] = CAL[key]
        d.set_rating(sid, source='enwiki;britannica' if pid in SRC_B else 'enwiki', rated_on='2026-11-10', **f)
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
print('S101: switches', SW, 'phases', {k: v for k, v in PH.items()})
