"""S96 — S3-G01-B7: Tang and its neighbours (618–907; Qocho, Guiyi and Ganzhou to 1036/1209).
PROPOSED 2026-11-09; APPLIED 2026-11-09 (Xuhui: D1 a with 843 marked as Qocho's nominal start, D2 a, D3 a; Japan Culture 967–1068 A, flagged
for Stage 3C calibration; Second Turkic Culture 716–734 A, also flagged). Report notes/sessions/2026-11-09-S96-G01-B7.md. Template: changes/S95_G01_B6.py.

Polities (12): Tibetan Empire P00265, Tang P00266, Second Turkic Khaganate P00294, Wu Zhou P01363, Balhae P00298,
Japan (Nara–Heian) P00303, Nanzhao P00307, Uyghur Khaganate P00308, Yan (An–Shi) P00315, Qocho P00340, Guiyi P00345,
Ganzhou Uyghur Kingdom P00365. No `part` questions on the summary page. Rubric anchor #2 (Tang P00266-05, 705–755) lies in
this batch: its period, ID, grades and lines are kept exactly as in docs/rating-rubric.md.

Work order (docs/workflow.md, Stage 3): names -> spans -> re-phasing (§1a) -> rulers -> attributes -> codes -> measures (§7b)
-> events (§4a) -> relations -> flags (§7c: none attested) -> Cliopatria crosswalk -> ratings (rubric v2.1) -> polity rows retired.
Section 0 adds the approximate-point notes for the five S95 places that Xuhui's fetch run stored as `approx` (S94a practice).

Switches (recommendation first; every alternative tested, see the report):
  D1 Qocho start:
      'a' 866: Pugu Jun took Xizhou (Qocho) and Beiting from the Guiyi Circuit and proclaimed himself khan and idiqut (866;
          enwiki "Qocho"; Fu Ma 2014). Before 866 Turfan was held by the Tibetans and Guiyi; Pang Tegin's Uyghurs (c. 843–866)
          were based at Yanqi (Karashahr), a different centre, and are named in the span note
    | 'b' 843: enwiki's infobox date (the Uyghur flight from Mongolia), with Pang Tegin (843–866) as the first ruler
  D2 Second Turkic Khaganate end:
      'a' 745: after Özmiş's death (744) the Turks elected Kulun Beg (Baimei Qaghan), who fought on until the Uyghurs captured
          and beheaded him (745). The S93 D3 / S94 D3 rule: the same house with its own government and army counts until it ends
    | 'b' 744: the conventional end (enwiki 682–744); Kulun Beg named in the end note as nominal continuation
  D3 Government type of Heian Japan under the regents and the retired emperors:
      'a' autocratic monarchy throughout (701–1185), with the sesshō/kampaku as `regent` rows and the retired emperors
          (Daijō Tennō) as `monarch` rows (A.3: "monarch + effective regents")
    | 'b' dual rule 858–1068 (Fujiwara regency) and 1087–1185 (cloistered rule): the regents and retired emperors become
          `effective_ruler` rows

Run from the repo root:  python changes/S96_G01_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

SW = {k: os.environ.get(f'S96_{k}', v) for k, v in (('D1', 'a'), ('D2', 'a'), ('D3', 'a'))}
d = Data('.', session='S96')
W = 'enwiki'
TIB, TANG, TURK, WZ, BAL, JP, NZ, UY, YAN, QO, GY, GZ = (
    'P00265', 'P00266', 'P00294', 'P01363', 'P00298', 'P00303', 'P00307', 'P00308', 'P00315', 'P00340', 'P00345', 'P00365')
ALL = (TIB, TANG, TURK, WZ, BAL, JP, NZ, UY, YAN, QO, GY, GZ)
SUI, ET, TYH, SILLA, LIANG_L, LIAO, KAM, DCH, QK, WXIA, ABB = (
    'P00262', 'P00263', 'P00164', 'P00139', 'P00379', 'P00390', 'P00544', 'P00377', 'P00515', 'P00472', 'P00313')
QO0 = 866 if SW['D1'] == 'a' else 843
TURK1 = 745 if SW['D2'] == 'a' else 744
DUALJ = SW['D3'] == 'b'

d.add_source('graff2002', 'David A. Graff, Medieval Chinese Warfare, 300–900 (Routledge, 2002), chapter on the founding of the Tang, read as a Taylor & Francis extract',
             'https://www.taylorfrancis.com/books/9780203206683/chapters/10.4324/9780203206683-12', '2026-11-09',
             'Registered population: 609, 8,907,546 households and 46,019,956 people; in an unspecified year between 634 and 643, 2,874,249 households and some 12 million people')
d.add_source('farris2006', 'William Wayne Farris, Japan\'s Medieval Population: Famine, Fertility, and Warfare in a Transformative Age (University of Hawaii Press, 2006) and Daily Life and Demographics in Ancient Japan (2009), as cited by Seshat (jp_nara, Heian) and reviews',
             'https://seshat-db.com/core/polity/147', '2026-11-09',
             'Japan c. 730: 5.8–6.4 M; c. 950: 4.4–5.6 M; 1150: 5.5–6.3 M (population essentially static 700–1150, a dip about 950)')
d.add_source('fuma2014', 'Fu Ma 付马, "The Qočo Uighur Kingdom between 866 and 876: a study of the Dunhuang document BD11287" (唐咸通乾符年间的西州回鹘政权), Dunhuang Research 2014.2, abstract',
             'https://buddhism.lib.ntu.edu.tw/en/search/search_detail.jsp?seq=565196', '2026-11-09',
             'In 866 (Xiantong 7) Pugu Jun rose and founded the Xizhou Uyghur regime; it was confined to the city of Qocho for some years (866–876)')

# ------------------------------------------------------------------ 0. S95 fetch follow-up: approximate points (S94a practice)
APPROX = 'point of a modern place (fetch status approx, or an item without coordinates)'
for pid_, en, zh in [
        ('place.jiangdu', 'Sui southern capital, Emperor Yang\'s court 616–618 (modern Yangzhou); the point is that of Yangzhou (approximate).', '隋之南都，炀帝616—618年驻跸（今扬州）；坐标取今扬州（近似）。'),
        ('place.daxing', 'Sui capital from 583, on the site of Tang Chang\'an; the point is that of Xi\'an (approximate).', '隋都（583年起），即唐长安城址；坐标取今西安（近似）。'),
        ('place.jiangling', 'The old city of Jingzhou; the point is that of Jingzhou (approximate).', '荆州古城；坐标取今荆州（近似）。'),
        ('place.taiyuan', 'Jinyang, the walled city south-west of modern Taiyuan; the point is that of Taiyuan (approximate).', '晋阳古城，在今太原西南；坐标取今太原（近似）。'),
        ('place.otuken', 'The sacred Ötüken uplands in the Khangai; the Wikidata item has no coordinates, so the point is that of Kharkhorin (approximate).', '杭爱山中之于都斤山；维基数据条目无坐标，故取今哈拉和林（近似）。')]:
    d.set_term('places', pid_, note_en=en, note_zh=zh, source='enwiki', reason=APPROX)

# ------------------------------------------------------------------ 1. names, enwiki titles
for pid, t in [(TIB, 'Tibetan Empire'), (TANG, 'Tang dynasty'), (TURK, 'Second Turkic Khaganate'), (WZ, 'Wu Zhou'), (BAL, 'Balhae'),
               (NZ, 'Nanzhao'), (UY, 'Uyghur Khaganate'), (QO, 'Qocho'), (GY, 'Guiyi Prefecture'), (GZ, 'Ganzhou Uyghur Kingdom')]:
    d.set_polity(pid, enwiki=t, source='enwiki')
d.set_polity(JP, source='enwiki', note_en='No enwiki article covers the Nara–Heian state as such ("Nara period" and "Heian period" are period articles), so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基无专述奈良—平安国家之条目（“奈良时代”“平安时代”为时代条目），故enwiki与wikidata留空（S91b规则）。')
d.set_polity(YAN, source='enwiki', note_en='enwiki covers the regime in "An Lushan rebellion" and "Yan (An–Shi)"-type redirects only, so enwiki and wikidata stay empty (S91b rule).',
             note_zh='英文维基仅于“安史之乱”条目述及此政权，故enwiki与wikidata留空（S91b规则）。')
d.set_polity(GZ, founder_en='Huaijian Qaghan', founder_zh='怀建可汗', source='enwiki')
if SW['D1'] == 'a':
    d.set_polity(QO, founder_en='Pugu Jun', founder_zh='仆固俊', source='enwiki;fuma2014')
d.set_polity(TURK, founder_en='Ilterish Qaghan', founder_zh='颉跌利施可汗', source='enwiki')
for pid, typ, en, zh, s, e, nen, nzh in [
        (BAL, 'official', 'Zhen', '震', 698, 713, 'The state\'s first name; Tang invested Dae Joyeong as Prince of Bohai Commandery in 713 (Britannica: the Zhen kingdom became the Bohai kingdom in 713)', '初号震国；713年唐册大祚荣为渤海郡王（大英百科：震国713年改称渤海）'),
        (BAL, 'alternative', 'Parhae', '渤海', '', '', 'McCune–Reischauer form (Revised Romanisation is the family rule, S92b)', '马科恩—赖肖尔式拼写（家族规则用新罗马字，S92b）'),
        (BAL, 'alternative', 'Bohai', '渤海', '', '', 'Chinese reading of the name', '汉语读音'),
        (NZ, 'official', 'Dali', '大礼', 859, 877, 'Shilong took the title emperor and renamed the state (859)', '世隆称帝，改国号大礼（859年）'),
        (NZ, 'official', 'Dafengmin', '大封民', 877, 897, 'Name adopted by Longshun', '隆舜所改国号'),
        (TIB, 'alternative', 'Tubo', '吐蕃', '', '', 'The Chinese name', '汉文史籍之称'),
        (TURK, 'historiographic', 'Later Tujue', '后突厥', '', '', 'The Chinese name', '汉文史籍之称'),
        (TURK, 'official', 'Türük el', '突厥国', '', '', 'The state\'s own name in the Orkhon inscriptions ("state of the Turks")', '鄂尔浑碑铭中之自称（“突厥之国”）'),
        (UY, 'alternative', 'Huihe', '回纥', '', '', 'The Chinese name before 788, when the khagan asked for the form Huihu (回鹘)', '788年可汗请改称回鹘以前之汉文称呼'),
        (QO, 'alternative', 'West Uyghur Kingdom', '西州回鹘', '', '', 'Also the Xizhou Uyghurs, after the Tang name of Gaochang', '又称西州回鹘，因唐代高昌称西州'),
        (QO, 'alternative', 'Idiqut state', '亦都护国', '', '', 'After the ruler\'s title idiqut', '因君主称号亦都护'),
        (GZ, 'alternative', 'Hexi Uyghurs', '河西回鹘', '', '', 'Also the Ganzhou Uyghurs', '亦称甘州回鹘'),
        (WZ, 'historiographic', 'Second Zhou', '武周', '', '', 'To distinguish it from the Zhou dynasty of antiquity', '以别于先秦之周')]:
    d.add_name(pid, typ, en, zh, start=s, end=e, source='britannica;enwiki' if (pid == BAL and typ == 'official') else 'enwiki', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 2. spans
T_A = ('Evidence tier A (I4 v1.24): contemporary records throughout.', '证据等级A（I4 v1.24）：全期有同时代记载。')
T_A2 = ('Evidence tier A (I4 v1.24): contemporary records and documents, though the ruler list has gaps.', '证据等级A（I4 v1.24）：有同时代记载与文书，惟君主世系有缺。')
WO = (' Only Wikipedia was read for this record.', '此记载仅据维基百科。')
d.set_span(TIB, 1, source='enwiki',
           note_en='From Songtsen Gampo\'s accession (618; some date it to 629) to the assassination of Langdarma (842), after which his heirs Ösung and Yumtän divided the realm (the Era of Fragmentation). Cliopatria draws it 623–849. ' + T_A[0] + WO[0],
           note_zh='自松赞干布即位（618年；或作629年）起，至朗达玛遇刺（842年）止，此后其嗣维松与云丹分立（分裂时期）。Cliopatria绘作623—849年。' + T_A[1] + WO[1])
d.set_span(TANG, 1, source='enwiki;britannica',
           note_en='From Yang You\'s abdication to Li Yuan (18 June 618) to Wu Zetian\'s proclamation of the Zhou dynasty (16 October 690). Sui\'s Luoyang court lasted to 619 (S95 D1 a). ' + T_A[0],
           note_zh='自杨侑禅位于李渊（618年6月18日）起，至武则天建周（690年10月16日）止。隋洛阳朝廷延至619年（S95 D1 a）。' + T_A[1])
d.set_span(TANG, 2, source='enwiki;britannica',
           note_en='After a gap (690–705: Wu Zetian proclaimed her own Zhou dynasty), Zhongzong restored the Tang in the Shenlong Coup (705): same house, title and order (§3.3). Ends with Emperor Ai\'s abdication to Zhu Wen (907), who founded Later Liang. ' + T_A[0],
           note_zh='经中断（690—705年：武则天自立武周）后，神龙政变中宗复唐（705年）：同一皇室、国号与制度（§3.3）。以哀帝禅位于朱温（907年）、朱温建后梁为终。' + T_A[1])
TURK_END = ({'a': ('Ends 745: after Özmiş was killed (744) the Turks elected Kulun Beg (Baimei Qaghan), who resisted the Uyghurs and the Tang general Wang Zhongsi until the Uyghurs captured and beheaded him (745). The same house with its own army counts until it ends (S93 D3, S94 D3). enwiki gives 682–744. ',
                      '终于745年：乌苏米施可汗被杀（744年）后突厥人立白眉可汗（鹘陇匐），抵御回纥与唐将王忠嗣，至745年为回纥所擒斩。同一王室仍有军队者计至其终（S93 D3、S94 D3）。英文维基作682—744年。'),
             'b': ('Ends with the death of Özmiş Qaghan (744), the conventional end (enwiki 682–744). Nominal continuation to 745: Kulun Beg (Baimei Qaghan), elected by the remaining Turks, until the Uyghurs beheaded him. ',
                   '以乌苏米施可汗被杀（744年）为终，即通行断限（英文维基682—744年）。名义延续至745年：残部所立白眉可汗，至为回纥所斩。')}[SW['D2']])
d.set_span(TURK, 1, end=TURK1, source='enwiki',
           note_en='From Qutlugh\'s (Ilterish Qaghan\'s) rising in the Yin Mountains against Tang rule (682), after half a century of Tang rule over the Turks (630–682). ' + TURK_END[0] + T_A[0] + WO[0],
           note_zh='自骨咄禄（颉跌利施可汗）于阴山起兵反唐（682年）起，此前突厥受唐统治半世纪（630—682年）。' + TURK_END[1] + T_A[1] + WO[1])
d.set_span(WZ, 1, source='enwiki;britannica',
           note_en='From Wu Zetian\'s proclamation of the Zhou dynasty with herself as emperor (16 October 690) to the Shenlong Coup (705), when she yielded the throne to Zhongzong, who restored the Tang. A new polity under R1 (a new dynasty and state name), with the same territory and government as Tang. ' + T_A[0],
           note_zh='自武则天建周、自立为帝（690年10月16日）起，至神龙政变（705年）传位中宗、中宗复唐止。依R1为新政权（新王朝、新国号），疆域与政府同唐。' + T_A[1])
d.set_span(BAL, 1, source='britannica;enwiki',
           note_en='From Dae Joyeong\'s victory over the Tang at Tianmenling and his founding of the state of Zhen (698) to the Khitan conquest (926); Britannica: Zhen was founded in 698, became Bohai in 713, and was overthrown by the Khitan in 926. ' + T_A[0],
           note_zh='自大祚荣天门岭破唐军、建震国（698年）起，至契丹灭渤海（926年）止；大英百科：698年建震国，713年改称渤海，926年为契丹所灭。' + T_A[1])
d.set_span(JP, 1, source='enwiki;britannica',
           note_en='The ritsuryō state from the Taihō Code (701); the name Nihon was presented to the Tang in 702; capital at Heijō-kyō from 710 and Heian-kyō from 794. Ends with the Genpei War (1180–1185), when Minamoto no Yoritomo\'s regime at Kamakura took over government (P00544). ' + T_A[0],
           note_zh='自《大宝律令》（701年）起为律令国家；702年向唐通告“日本”国号；710年迁平城京，794年迁平安京。以源平合战（1180—1185年）告终，源赖朝之镰仓政权接管政务（P00544）。' + T_A[1])
d.set_span(NZ, 1, source='enwiki;britannica',
           note_en='From Piluoge\'s unification of the Six Zhao, with Tang recognising him as King of Yunnan (738; Britannica dates the unification to 729), to the chief minister Zheng Maisi\'s usurpation and massacre of the royal clan (902; Britannica: Nanzhao fell in 902). ' + T_A[0],
           note_zh='自皮逻阁统一六诏、唐册为云南王（738年；大英百科作729年统一）起，至清平官郑买嗣篡位、屠戮王族（902年；大英百科：902年亡）止。' + T_A[1])
d.set_span(UY, 1, source='britannica;enwiki',
           note_en='From Qutlugh Bilge Köl\'s overthrow of the last Göktürk khagan (744) to the Kyrgyz sack of Ordu-Baliq (840); Britannica: the Uyghurs established their empire in 744 and remained dominant until 840. The remnant khagans Wujie (841–846) and Enian (846–848) led refugee hosts on the Tang frontier without territory of their own (§3.3a). ' + T_A[0],
           note_zh='自骨力裴罗推翻末代突厥可汗（744年）起，至黠戛斯攻破斡耳朵八里（840年）止；大英百科：回鹘744年建国，称雄至840年。残部乌介可汗（841—846年）、遏捻可汗（846—848年）流徙唐边，无自有领土（§3.3a）。' + T_A[1])
d.set_span(YAN, 1, source='enwiki;britannica',
           note_en='From An Lushan\'s proclamation as Emperor of Yan at Luoyang (5 February 756; the rebellion began on 16 December 755) to Shi Chaoyi\'s suicide in flight (763). Britannica: the rebel leadership failed after the able Shi Siming\'s death, and the decisive Henan campaign came in 762. ' + T_A[0],
           note_zh='自安禄山于洛阳称大燕皇帝（756年2月5日；叛乱始于755年12月16日）起，至史朝义兵败自缢（763年）止。大英百科：史思明死后叛军领导失败，762年河南决战。' + T_A[1])
QO_START = ({'a': ('From Pugu Jun\'s capture of Xizhou (Qocho) and Beiting and his proclamation as khan and idiqut (866; enwiki; Fu Ma 2014). Nominal start 843 (enwiki\'s infobox date, the Uyghur flight from Mongolia), marked here and not used as the span start (S96 D1, Xuhui). Turfan had been held by the Tibetans and then the Guiyi Circuit; the Uyghurs who fled Mongolia in 840–843 were based under Pang Tegin at Yanqi (Karashahr), a different centre, until 866 (Britannica dates the kingdom c. 850–1250). ',
                    '自仆固俊攻取西州（高昌）、北庭，自称可汗、亦都护（866年；英文维基；付马2014）起。名义起始843年（英文维基信息框；回鹘自漠北西迁），标注于此而不作断限。吐鲁番此前先后为吐蕃、归义军所据；840—843年西迁之回鹘由庞特勤统领，驻焉耆，另为一中心，至866年（大英百科作约850—1250年）。'),
             'b': ('From the Uyghur flight from Mongolia (843, enwiki\'s infobox date), with Pang Tegin at Yanqi as the first ruler; Pugu Jun took Xizhou (Qocho) and Beiting in 866 (Fu Ma 2014). Britannica dates the kingdom c. 850–1250. ',
                   '自回鹘西迁（843年，英文维基信息框之年份）起，以驻焉耆之庞特勤为首任君主；866年仆固俊取西州（高昌）、北庭（付马2014）。大英百科作约850—1250年。')}[SW['D1']])
d.set_span(QO, 1, start=QO0, certainty='probable', source='enwiki;britannica;fuma2014',
           note_en=QO_START[0] + 'Qara Khitai vassal 1132–1209 with its own idiqut and army (I1); ends 1209, when Barchuq killed the Gurkhan\'s resident and submitted to Genghis Khan (Mongol vassal until c. 1335, I2). ' + T_A2[0],
           note_zh=QO_START[1] + '1132—1209年为西辽藩属，仍有自己的亦都护与军队（I1）；1209年巴而术杀西辽监国、归附成吉思汗而止（此后为蒙古藩属至约1335年，I2）。' + T_A2[1])
d.set_span(GY, 1, source='enwiki',
           note_en='From Zhang Yichao\'s expulsion of the Tibetans from Shazhou (848; Tang appointment as Guiyi jiedushi 851) to the Tangut annexation (1036; Cao Xianshun had submitted to the Tanguts in 1030). The circuit was nominally a Tang (and later Five Dynasties and Song) command but de facto independent, with its own hereditary rulers, army and revenue (I1). ' + T_A[0] + WO[0],
           note_zh='自张议潮逐吐蕃据沙州（848年；851年唐授归义军节度使）起，至党项吞并（1036年；曹贤顺1030年已降党项）止。名义上为唐（及五代、宋）之藩镇，实则独立，世袭君主、自有军队与财政（I1）。' + T_A[1] + WO[1])
d.set_span(GZ, 1, source='enwiki',
           note_en='From the Uyghur seizure of Ganzhou under Huaijian Qaghan (894) to the Tangut annexation (1036); Ganzhou itself fell to the Tanguts in 1028 and the last khagan died in 1032. The kingdom forced the Guiyi Circuit into a subordinate alliance (911) and accepted Song as nominal suzerain (961). ' + T_A[0] + WO[0],
           note_zh='自怀建可汗率回鹘据甘州（894年）起，至党项吞并（1036年）止；甘州城1028年陷于党项，末代可汗1032年死。曾迫归义军为附庸盟国（911年），961年名义上奉宋为宗主。' + T_A[1] + WO[1])

# ------------------------------------------------------------------ 3. re-phasing (§1a)
def P(s, e, en, zh, nen, nzh):
    return {'start': s, 'end': e, 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
PH = {}
PH[TIB] = d.rephase(TIB, [
    P(618, 650, 'Reign of Songtsen Gampo', '松赞干布时期',
      'From Songtsen Gampo\'s accession (618): unification of the plateau, the conquest of Zhangzhung (644) and the marriage alliance with Tang (Princess Wencheng, 641).',
      '自松赞干布即位（618年）起：统一高原，征服象雄（644年），与唐和亲（文成公主，641年）。'),
    P(650, 699, 'Regency of the Gar clan', '噶尔家族专政',
      'From Songtsen Gampo\'s death (650): the chief ministers Gar Tongtsen and his sons ruled for the child tsenpos, took Tuyuhun (663) and the Tarim garrisons (670), until Tridu Songtsen destroyed the Gar (699).',
      '自松赞干布卒（650年）起：大论禄东赞父子为幼主执政，取吐谷浑（663年）与安西四镇（670年），至赤都松赞诛灭噶尔氏（699年）。'),
    P(699, 755, 'Tridu Songtsen and Me Agtsom', '赤都松赞与赤德祖赞',
      'From the fall of the Gar clan (699): the tsenpos ruled in person; Princess Jincheng\'s marriage (710) and long wars with Tang over the Tarim and Hexi.',
      '自噶尔氏覆灭（699年）起：赞普亲政；金城公主和亲（710年），与唐长期争夺西域与河西。'),
    P(755, 797, 'Reign of Trisong Detsen', '赤松德赞时期',
      'From Trisong Detsen\'s accession (755): the Tibetan occupation of Chang\'an (763), the conquest of Hexi and Dunhuang (786), and Buddhism as the state religion (779).',
      '自赤松德赞即位（755年）起：攻入长安（763年），取河西、敦煌（786年），立佛教为国教（779年）。'),
    P(797, 842, 'Later tsenpos to the fragmentation', '后期赞普至分裂',
      'From Muné Tsenpo\'s accession (797): Tride Songtsen, Ralpacan and the Changqing Treaty with Tang (821–823), and Langdarma, until his assassination (842).',
      '自牟尼赞普即位（797年）起：赤德松赞、赤祖德赞与唐长庆会盟（821—823年）、朗达玛，至朗达玛遇刺（842年）。')], source='enwiki')
PH[TANG] = d.rephase(TANG, [
    P(618, 649, 'Founding and the Zhenguan era', '立国与贞观之治',
      'From the Abdication of Yang You (618): Gaozu\'s reconquest of the Sui realm, the Xuanwu Gate Incident (626) and Taizong\'s Reign of Zhenguan, with the defeat of the Eastern Turks (630).',
      '自杨侑禅位（618年）起：高祖平定隋末群雄，玄武门之变（626年）与太宗贞观之治，灭东突厥（630年）。'),
    P(649, 690, 'Gaozong and Empress Wu', '高宗与武后',
      'From Gaozong\'s accession (649): the conquests of the Western Turks, Baekje and Goguryeo, and Empress Wu\'s rise to power (from 660), until she proclaimed her own Zhou dynasty (690).',
      '自高宗即位（649年）起：平西突厥、百济、高句丽，武后渐掌大权（660年起），至其自建周朝（690年）。'),
    P(705, 755, 'High Tang', '盛唐',
      'From the Shenlong Coup (705), which restored the Tang: Zhongzong, Ruizong and Xuanzong\'s Kaiyuan era, until the An Lushan Rebellion (755).',
      '自神龙政变复唐（705年）起：中宗、睿宗与玄宗开元之治，至安史之乱（755年）。'),
    P(755, 763, 'An Lushan Rebellion', '安史之乱',
      'Short phase: the An Lushan Rebellion (755–763) suspended normal government; Chang\'an and Luoyang fell, Xuanzong fled to Sichuan and the court survived with Uyghur help.',
      '短期阶段：安史之乱（755—763年）使常规统治中断；两京陷落，玄宗奔蜀，朝廷赖回纥之助得存。'),
    P(763, 835, 'Mid Tang', '中唐',
      'From the death of Shi Chaoyi (763): a smaller empire with autonomous Hebei circuits, the two-tax system (780) and Xianzong\'s Yuanhe restoration (805–820), until the Ganlu Incident (835).',
      '自史朝义败亡（763年）起：疆域缩小，河朔藩镇自治，两税法（780年）与宪宗元和中兴（805—820年），至甘露之变（835年）。'),
    P(835, 875, 'From the Ganlu Incident', '甘露之变以后',
      'From the Ganlu Incident (835): eunuch control of the court, the Huichang persecution of Buddhism (845) and Xuanzong\'s Dazhong era, until the Huang Chao Rebellion (875).',
      '自甘露之变（835年）起：宦官控制朝廷，会昌灭佛（845年）与宣宗大中之治，至黄巢之乱（875年）。'),
    P(875, 904, 'Huang Chao Rebellion and the warlords', '黄巢之乱与藩镇割据',
      'From the Huang Chao Rebellion (875–884), which took Chang\'an (880): the court depended on warlords such as Li Keyong and Zhu Wen, who divided the empire.',
      '自黄巢之乱（875—884年，880年陷长安）起：朝廷仰赖李克用、朱温等军阀，天下分裂。'),
    P(904, 907, 'Under Zhu Quanzhong', '朱全忠挟制',
      'Short phase: from Zhu Quanzhong\'s removal of the court to Luoyang and his murder of Emperor Zhaozong (904), he ruled through Emperor Ai (dual rule) until the abdication (907).',
      '短期阶段：自朱全忠挟朝廷迁洛阳并弑昭宗（904年）起，挟哀帝执政（二元统治），至禅位（907年）。')], source='enwiki;britannica')
assert PH[TANG][2] == 'P00266-05', PH[TANG]          # rubric anchor #2 keeps its ID (Ph9; docs/rating-rubric.md)
PH[WZ] = d.rephase(WZ, [
    P(690, 705, 'Reign of Wu Zetian', '武则天时期',
      'The whole polity: from Wu Zetian\'s proclamation of the Zhou dynasty (690) to the Shenlong Coup (705).',
      '整个政权：自武则天建周（690年）至神龙政变（705年）。')], source='enwiki')
PH[TURK] = d.rephase(TURK, [
    P(682, 716, 'Ilterish and Qapaghan', '颉跌利施与默啜',
      'From Ilterish\'s rising (682): the reconquest of the Mongolian heartland (687–691) and Qapaghan\'s expansion against the Khitan, Kyrgyz and Türgesh, until his death (716).',
      '自颉跌利施起兵（682年）起：收复漠北本土（687—691年），默啜西征契丹、黠戛斯、突骑施，至其死（716年）。'),
    P(716, 734, 'Reign of Bilge Qaghan', '毗伽可汗时期',
      'From Kül Tegin\'s coup and Bilge Qaghan\'s accession (716): peace with Tang, the advice of Tonyukuk and the Orkhon inscriptions, until Bilge\'s poisoning (734).',
      '自阙特勤政变、毗伽可汗即位（716年）起：与唐和好，暾欲谷辅政，立鄂尔浑碑，至毗伽被毒死（734年）。'),
    P(734, TURK1, 'Succession struggles and the fall', '汗位之争与覆亡',
      'From Yollıg Qaghan\'s accession (734): weak khagans, the usurper Kutluk Yabgu and the revolt of the Basmyls, Uyghurs and Karluks, until ' + ('Kulun Beg\'s death (745).' if SW['D2'] == 'a' else 'Özmiş Qaghan\'s death (744).'),
      '自伊然可汗即位（734年）起：可汗孱弱，骨咄叶护篡立，拔悉密、回纥、葛逻禄叛，至' + ('白眉可汗被杀（745年）。' if SW['D2'] == 'a' else '乌苏米施可汗被杀（744年）。'))], source='enwiki')
PH[BAL] = d.rephase(BAL, [
    P(698, 737, 'Founding under Go and Mu', '高王、武王立国',
      'From the Battle of Tianmenling (698): Dae Joyeong\'s state of Zhen, invested by Tang as Bohai (713), and King Mu\'s expansion and war with Tang (732).',
      '自天门岭之战（698年）起：大祚荣建震国，713年受唐册封为渤海；武王拓土并与唐交战（732年）。'),
    P(737, 793, 'Reign of King Mun', '文王时期',
      'From King Mun\'s accession (737): Tang-style government, the moves to the Central (742) and Upper Capital (755), and the longest reign of the kingdom.',
      '自文王即位（737年）起：仿唐制，迁中京（742年）、上京（755年），为渤海在位最久之王。'),
    P(793, 818, 'Six short reigns', '六王短祚',
      'From King Mun\'s death (793): six kings in 25 years, including a deposition (793) and the court\'s return to the Upper Capital (794).',
      '自文王卒（793年）起：二十五年间六王更替，有废立（793年），并还都上京（794年）。'),
    P(818, 926, 'From King Seon to the fall', '宣王以后至亡国',
      'From King Seon\'s accession (818): the conquest of the northern Mohe and the kingdom\'s greatest extent ("flourishing land in the east"), until the Khitan conquest (926).',
      '自宣王即位（818年）起：征服北部靺鞨，疆域最广（“海东盛国”），至契丹灭渤海（926年）。')], source='britannica;enwiki')
PH[JP] = d.rephase(JP, [
    P(701, 794, 'Nara period', '奈良时代',
      'From the Taihō Code (701): the ritsuryō state at Fujiwara-kyō and from 710 Heijō-kyō, with state Buddhism (provincial temples 741, Tōdai-ji 752), until the move to Heian-kyō (794).',
      '自《大宝律令》（701年）起：律令国家先都藤原京，710年迁平城京，推行国家佛教（741年国分寺，752年东大寺），至迁平安京（794年）。'),
    P(794, 858, 'Early Heian period', '平安前期',
      'From the move to Heian-kyō (794): direct rule by Kanmu, Saga and their sons, campaigns against the Emishi, until Seiwa\'s accession under Fujiwara no Yoshifusa\'s regency (858).',
      '自迁平安京（794年）起：桓武、嵯峨及其子嗣亲政，征讨虾夷，至清和天皇即位、藤原良房摄政（858年）。'),
    P(858, 967, 'Rise of the Fujiwara regency', '摄关政治之兴起',
      'From Seiwa\'s accession under Yoshifusa (858): the first regents from outside the imperial house, interrupted by the direct rule of Uda, Daigo and Murakami, until Reizei\'s accession (967).',
      '自良房辅清和即位（858年）起：首次由皇族以外者摄政，其间宇多、醍醐、村上亲政，至冷泉天皇即位（967年）。'),
    P(967, 1068, 'Fujiwara regency', '摄关政治',
      'From Reizei\'s accession (967): the Fujiwara regents held office without a break, Michinaga and Yorimichi at their height, until Go-Sanjō\'s accession (1068).',
      '自冷泉天皇即位（967年）起：藤原氏摄关相继不绝，道长、赖通时最盛，至后三条天皇即位（1068年）。'),
    P(1068, 1087, 'Go-Sanjō and Shirakawa', '后三条与白河亲政',
      'From Go-Sanjō\'s accession (1068): an emperor without a Fujiwara mother ruled in person, with the estate-record office (1069), followed by Shirakawa, until Shirakawa\'s abdication (1087).',
      '自后三条天皇即位（1068年）起：非藤原氏外孙之天皇亲政，设记录庄园券契所（1069年），继以白河天皇，至白河让位（1087年）。'),
    P(1087, 1156, 'Cloistered rule', '院政',
      'From Shirakawa\'s abdication (1087): retired emperors Shirakawa and Toba governed from their palaces, until the Hōgen Rebellion (1156).',
      '自白河让位（1087年）起：白河、鸟羽二上皇于院厅执政，至保元之乱（1156年）。'),
    P(1156, 1185, 'Hōgen–Heiji and Taira rule', '保元平治与平氏政权',
      'From the Hōgen Rebellion (1156): warrior clans decided court politics, Taira no Kiyomori dominated the court (1167–1181), and the Genpei War ended the period (1180–1185).',
      '自保元之乱（1156年）起：武士左右朝政，平清盛专权（1167—1181年），源平合战（1180—1185年）终结此期。')], source='enwiki')
PH[NZ] = d.rephase(NZ, [
    P(738, 779, 'Piluoge and Geluofeng', '皮逻阁与阁逻凤',
      'From the unification of the Six Zhao (738): the capital at Taihe, victories over Tang (751, 754) and alliance with Tibet (752), until Yimouxun\'s accession (779).',
      '自统一六诏（738年）起：都太和城，两败唐军（751、754年），附吐蕃（752年），至异牟寻即位（779年）。'),
    P(779, 859, 'From the move to Yangjumie', '迁都羊苴咩以后',
      'From Yimouxun\'s accession (779): the capital at Yangjumie, the return to Tang allegiance (794), and expansion into the Pyu lands and Sichuan (829), until Shilong took the title emperor (859).',
      '自异牟寻即位（779年）起：都羊苴咩城，复归唐（794年），拓地骠国，攻成都（829年），至世隆称帝（859年）。'),
    P(859, 902, 'Emperors of Dali', '大礼称帝时期',
      'From Shilong\'s accession as emperor (859), who renamed the state Dali: wars in Annan (862–866) and Sichuan, until Zheng Maisi\'s usurpation (902).',
      '自世隆称帝、改国号大礼（859年）起：征安南（862—866年）、扰蜀，至郑买嗣篡位（902年）。')], source='enwiki;britannica')
PH[UY] = d.rephase(UY, [
    P(744, 762, 'Founding and the Tang alliance', '立国与助唐',
      'From the overthrow of the Göktürks (744): Qutlugh Bilge Köl and Bayanchur built the khaganate and sent armies to retake Chang\'an and Luoyang for Tang (757), until Bögü\'s conversion to Manichaeism (762).',
      '自推翻突厥（744年）起：骨力裴罗、磨延啜立国，遣兵助唐收复两京（757年），至牟羽可汗皈依摩尼教（762年）。'),
    P(762, 795, 'Bögü and Tun Bagha', '牟羽与顿莫贺',
      'From Bögü\'s conversion (762): Manichaeism as the state religion, Tun Bagha Tarkhan\'s coup (779–780) and his successors, until the Yaglakar line ended (795).',
      '自牟羽可汗皈依（762年）起：以摩尼教为国教，顿莫贺达干政变（779—780年）及其后嗣，至药罗葛氏绝嗣（795年）。'),
    P(795, 840, 'Ädiz dynasty', '跌跌氏时期',
      'From the accession of Qutlugh of the Ädiz clan (795): wars with Tibet over Beshbalik, the treaty with Tibet (822), until the Kyrgyz sack of Ordu-Baliq (840).',
      '自跌跌氏骨咄禄即位（795年）起：与吐蕃争北庭，与吐蕃会盟（822年），至黠戛斯攻破斡耳朵八里（840年）。')], source='britannica;enwiki')
PH[YAN] = d.rephase(YAN, [
    P(756, 763, 'Yan of the An and Shi', '安史之燕',
      'The whole polity: from An Lushan\'s proclamation at Luoyang (756) to Shi Chaoyi\'s death (763).',
      '整个政权：自安禄山于洛阳称帝（756年）至史朝义败亡（763年）。')], source='enwiki')
QO_PH = [
    P(866, 965, 'Early idiquts', '早期亦都护',
      'From Pugu Jun\'s capture of Xizhou and Beiting (866): the Uyghurs settled at Qocho and Beshbalik and took the oases to Kucha, with Manichaeism as the court religion, until Buddhism replaced it (c. 965).',
      '自仆固俊取西州、北庭（866年）起：回鹘定居高昌、别失八里，拓地至龟兹，以摩尼教为宫廷宗教，至约965年改奉佛教。'),
    P(965, 1132, 'Buddhist kingdom', '佛教王国时期',
      'Long phase: from the turn to Buddhism (c. 965) no datable turning point survives until the Qara Khitai overlordship (1132); the kingdom of the Song embassy of Wang Yande (981–984) and of the Turfan Buddhist manuscripts.',
      '长期阶段：自改奉佛教（约965年）至臣属西辽（1132年）之间无可考之转折点；即宋使王延德（981—984年）所见、吐鲁番佛教写本所属之王国。'),
    P(1132, 1209, 'Under the Qara Khitai', '臣属西辽时期',
      'From the submission to the Qara Khitai (1132): the idiquts kept their own army and rule, paying tribute through a Gurkhan\'s resident, until Barchuq\'s submission to Genghis Khan (1209).',
      '自臣属西辽（1132年）起：亦都护仍自有军队与统治，经西辽监国纳贡，至巴而术归附成吉思汗（1209年）。')]
if SW['D1'] == 'b':
    QO_PH.insert(0, P(843, 866, 'Pang Tegin at Yanqi', '庞特勤驻焉耆',
                      'From the Uyghur flight from Mongolia (843): Pang Tegin\'s Uyghurs at Yanqi (Karashahr), recognised by Tang as Huaijian Qaghan (856), until Pugu Jun took Xizhou (866).',
                      '自回鹘西迁（843年）起：庞特勤率回鹘驻焉耆，856年受唐册为怀建可汗，至仆固俊取西州（866年）。'))
PH[QO] = d.rephase(QO, QO_PH, source='enwiki;britannica;fuma2014')
PH[GY] = d.rephase(GY, [
    P(848, 892, 'Zhang family', '张氏归义军',
      'From Zhang Yichao\'s uprising (848): the Guiyi Circuit took back Hexi from the Tibetans (to 861) and lost Ganzhou and Liangzhou again (881–882), under Zhang Yichao, Zhang Huaishen and Zhang Huaiding.',
      '自张议潮起义（848年）起：归义军自吐蕃收复河西（至861年），又失甘、凉二州（881—882年）；历张议潮、张淮深、张淮鼎。'),
    P(892, 896, 'Suo Xun and the Li brothers', '索勋与李氏诸子',
      'Short phase: Suo Xun, Zhang Yichao\'s son-in-law, seized power (892) and was killed (894) by Zhang Yichao\'s daughter and her Li sons, who held power until 896.',
      '短期阶段：张议潮之婿索勋夺位（892年），894年为张议潮之女及其李氏诸子所杀，李氏执政至896年。'),
    P(896, 914, 'Zhang Chengfeng and the Jinshan kingdom', '张承奉与金山国',
      'From Zhang Chengfeng\'s accession (896): he took Yizhou and Xizhou (904) and proclaimed the Western Han Jinshan kingdom (909), but was defeated by the Ganzhou Uyghurs (911).',
      '自张承奉即位（896年）起：取伊州、西州（904年），建西汉金山国（909年），911年败于甘州回鹘。'),
    P(914, 1036, 'Cao family', '曹氏归义军',
      'From Cao Yijin\'s takeover (914): the Cao rulers restored the circuit, allied with Ganzhou and Khotan by marriage and kept Dunhuang\'s culture, until the Tangut annexation (1036).',
      '自曹议金接管（914年）起：曹氏复归义军之号，与甘州回鹘、于阗联姻，保有敦煌文化，至党项吞并（1036年）。')], source='enwiki')
PH[GZ] = d.rephase(GZ, [
    P(894, 924, 'Reign of Huaijian Qaghan', '怀建可汗时期',
      'From the seizure of Ganzhou (894): the kingdom aided the last Tang emperors (902) and forced the Jinshan kingdom into a subordinate alliance (911), until Huaijian\'s death and the succession war (924).',
      '自据甘州（894年）起：援唐昭宗（902年），迫金山国为附庸盟国（911年），至怀建可汗卒、诸子争立（924年）。'),
    P(924, 1036, 'Later khagans to the Tangut conquest', '后期诸可汗至亡于党项',
      'From Diyin\'s accession (924): marriage alliances with the Cao of Dunhuang, Song suzerainty (961) and the turn from Manichaeism to Buddhism, until the Tangut conquests (1028–1036).',
      '自狄银即位（924年）起：与敦煌曹氏联姻，奉宋为宗主（961年），由摩尼教转奉佛教，至党项征服（1028—1036年）。')], source='enwiki')

# ------------------------------------------------------------------ 4. RULERS (enwiki dynasty articles, ruler pages and lists, read through search extracts;
#     Britannica for Tokihira and Tadahira, the Uyghurs and Bohai; Fu Ma 2014 for Pugu Jun)
def R(rid, **f):
    d.set_ruler(rid, source=f.pop('source', 'enwiki'), **f)
def add(pid, en, zh, s='', e='', title='title.emperor', role='monarch', sp='', ep='', cert='', alt_en='', alt_zh='', nen='', nzh='', src='enwiki'):
    return d.add_ruler(pid, role=role, title_id=title, name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep,
                       certainty=cert, alt_name_en=alt_en, alt_name_zh=alt_zh, note_en=nen, note_zh=nzh, source=src)
def note(rid, en, zh, src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, note_en=(r['note_en'] + '; ' if r['note_en'] else '') + en, note_zh=(r['note_zh'] + '；' if r['note_zh'] else '') + zh,
                   source=src, reason='note added in the ruler check')
def ren(rid, src='enwiki', why='enwiki ruler list', **f):
    d.rename_ruler(rid, source=src, reason=why, **f)
def split(rid, at, title2, en1='', zh1='', en2='', zh2='', src='enwiki'):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    end0, ep0 = r['end'], r['end_precision']
    d.set_ruler(rid, end=at, source=src, reason='title changes (A.2: one row per title and continuous tenure)')
    if en1:
        note(rid, en1, zh1, src)
    return add(r['polity_id'], r['name_en'], r['name_zh'], at, end0, title=title2, ep=ep0, alt_en=r['alt_name_en'], alt_zh=r['alt_name_zh'], nen=en2, nzh=zh2, src=src)
KING, EMP, KHAGAN, TSENPO, JDS = 'title.king', 'title.emperor', 'title.khagan', 'title.tsenpo', 'title.jiedushi'
d.add_term('titles', id='title.lonchen', en='Lönchen', zh='大论', gender='n', source='enwiki',
           note_en='Chief minister of the Tibetan Empire (blon chen); kept untranslated (A.4)', note_zh='吐蕃之首席大臣（blon chen），汉文史籍称大论、大相')
LONCHEN, TSH = 'title.lonchen', 'title.taishanghuang'

# Tibetan Empire
R('R004795', end=650, reason='Songtsen Gampo died in 650 (enwiki: 618/629–650)'); note('R004795', 'Accession 618 or 629; united the plateau, conquered Zhangzhung (644) and married Princess Wencheng (641); died 650', '618年或629年即位；统一高原，灭象雄（644年），娶文成公主（641年）；650年卒')
R('R004796', start=635, end=640, certainty='disputed', reason='co-monarch in the Songtsen Gampo infobox (635–640)')
note('R004796', 'Said to have reigned five years while his father withdrew; dates unclear (also 641–646, or 649–655 in the List of emperors of Tibet) and not in the Tibetan or Chinese annals; died before his father', '相传其父退位时在位五年；年代不明（或作641—646年，《吐蕃赞普列表》作649—655年），不见于藏、汉史书；先其父卒')
d.delete_ruler('R004797', reason='a second reign of Songtsen Gampo 655–660 is impossible: he died in 650 (the Songtsen Gampo and Mangsong Mangtsen articles)', source='enwiki')
R('R004798', start=650, reason='succeeded his grandfather in 650 (enwiki: 650–676)'); note('R004798', 'Succeeded as an infant; power lay with the Lönchen Gar Tongtsen; died 676 (Tibetan Annals)', '幼年即位，大权在大论禄东赞；676年卒（《吐蕃大事纪年》）')
R('R004799'); note('R004799', 'Enthroned as a child with Gar Trinring Tsendro as regent; destroyed the Gar clan (698–699); died on campaign in Nanzhao (704)', '幼年即位，钦陵摄政；诛灭噶尔氏（698—699年）；704年卒于南诏军中')
add(TIB, 'Lha Balpo', '拉拔布', 704, 705, title=TSENPO, cert='disputed', nen='Briefly enthroned after Tridu Songtsen\'s death and deposed in favour of the infant Tride Tsuktsen (List of rulers of Tibet)', nzh='赤都松赞死后短暂即位，旋被废，改立幼主赤德祖赞')
R('R004800'); ren('R004800', alt_name_en='Me Agtsom', alt_name_zh='弃隶缩赞', why='the common epithet'); note('R004800', 'Enthroned as an infant under his grandmother Thrimalö\'s regency; married Princess Jincheng (710)', '幼年即位，祖母没庐氏摄政；娶金城公主（710年）')
R('R004801'); note('R004801', 'Took Chang\'an (763) and Dunhuang (786); founded Samye and made Buddhism the state religion (779)', '攻入长安（763年），取敦煌（786年）；建桑耶寺，立佛教为国教（779年）')
R('R004802'); R('R004803', start=799, reason='List of rulers of Tibet: 799–815')
R('R004804'); note('R004804', 'Concluded the Changqing Treaty with Tang (821–823); murdered (838)', '与唐长庆会盟（821—823年）；遇弑（838年）')
R('R004805'); note('R004805', 'Persecuted Buddhism; assassinated by a monk (842)', '迫害佛教；为僧人所刺（842年）')
add(TIB, 'Gar Tongtsen Yülsung', '禄东赞', 650, 667, title=LONCHEN, role='effective_ruler', cert='probable', nen='Lönchen who held power for the infant Mangsong Mangtsen: tax reform (653), census (654), first law code (655); died 667', nzh='大论，为幼主芒松芒赞执政：税制改革（653年）、清点户口（654年）、首部法典（655年）；667年卒')
add(TIB, 'Gar Tsenye Dompu', '赞悉若', 667, 685, title=LONCHEN, role='effective_ruler', cert='probable', nen='Gar Tongtsen\'s eldest son and successor as Lönchen', nzh='禄东赞长子，继任大论')
add(TIB, 'Gar Trinring Tsendro', '论钦陵', 685, 699, title=LONCHEN, role='effective_ruler', cert='probable', nen='Lönchen and regent for Tridu Songtsen; victor of Dafei River (670); killed himself when the tsenpo turned on the Gar (699)', nzh='大论，为赤都松赞摄政；大非川之战胜者（670年）；赞普讨噶尔氏时自尽（699年）')
add(TIB, 'Thrimalö', '没庐氏', 705, 712, title='title.regent_shezheng', role='regent', cert='probable', nen='Widow of Mangsong Mangtsen and grandmother of Tride Tsuktsen; regent until her death (712)', nzh='芒松芒赞之妃、赤德祖赞之祖母；摄政至卒（712年）')

# Tang
R('R004806', source='enwiki;britannica'); note('R004806', 'Received Yang You\'s abdication (18 June 618); abdicated to Li Shimin after the Xuanwu Gate Incident (626)', '受杨侑禅位（618年6月18日）；玄武门之变后传位李世民（626年）')
R('R004807'); note('R004807', 'Reign of Zhenguan; "Heavenly Khagan" after the defeat of the Eastern Turks (630)', '贞观之治；灭东突厥后称“天可汗”（630年）')
R('R004808'); note('R004808', 'Empress Wu shared and then held power from 660', '660年起武后参政并渐掌大权')
R('R004809'); note('R004809', 'Deposed by Empress Dowager Wu after six weeks (684)', '在位六周即为武太后所废（684年）')
R('R004810'); note('R004810', 'Kept in seclusion while Empress Dowager Wu ruled; yielded the throne to her (690)', '幽居深宫，武太后临朝；690年让位于武后')
add(TANG, 'Wu Zhao', '武曌', 660, 683, title='title.empress_consort', role='effective_ruler', cert='probable', alt_en='Wu Zetian', alt_zh='武则天',
    nen='Gaozong\'s empress from 655; from 660, when he fell ill, she decided state affairs and was called one of the "Two Sages" (二圣)', nzh='655年立为皇后；660年高宗患病后参决政事，与高宗并称“二圣”')
add(TANG, 'Wu Zhao', '武曌', 684, 690, title='title.empress_regent_shezhenghuangtaihou', role='regent', alt_en='Wu Zetian', alt_zh='武则天',
    nen='Empress dowager who held court for Ruizong after deposing Zhongzong (684), until she took the throne herself (690)', nzh='废中宗后临朝称制，至自立为帝（690年）', src='enwiki;britannica')
R('R004812'); note('R004812', 'Restored by the Shenlong Coup (705); poisoned (710), probably by Empress Wei', '神龙政变复位（705年）；710年遇毒，或为韦后所为')
R('R004813'); note('R004813', 'Enthroned by Empress Wei and deposed in the Tanglong coup within weeks (710)', '韦后所立，数周后于唐隆政变中被废（710年）')
R('R004814'); note('R004814', 'Restored by Li Longji and Princess Taiping (710); abdicated to Li Longji (712)', '李隆基与太平公主拥立复位（710年）；传位李隆基（712年）')
add(TANG, 'Li Dan', '李旦', 712, 713, title=TSH, role='effective_ruler', alt_en='Emperor Ruizong of Tang', alt_zh='唐睿宗',
    nen='As retired emperor he kept the major appointments and decisions until Xuanzong destroyed Princess Taiping\'s faction (713)', nzh='为太上皇仍掌重大任免与决策，至玄宗诛太平公主一党（713年）')
R('R004815'); note('R004815', 'Kaiyuan era; abdicated to Suzong during the An Lushan Rebellion (756)', '开元之治；安史之乱中传位肃宗（756年）')
R('R004816'); note('R004816', 'Proclaimed at Lingwu (756); recovered the capitals with Uyghur aid (757)', '于灵武即位（756年）；借回纥兵收复两京（757年）')
R('R004817'); R('R004818'); note('R004818', 'Introduced the two-tax system (780); fled Chang\'an in the Jingyuan mutiny (783)', '行两税法（780年）；泾原兵变中出奔（783年）')
R('R004819'); note('R004819', 'Abdicated after the failed Yongzhen reform (805)', '永贞革新失败后让位（805年）')
R('R004820'); note('R004820', 'The Yuanhe restoration: subdued Huaixi (817) and the Hebei circuits; killed by eunuchs (820)', '元和中兴：平淮西（817年），河朔归顺；为宦官所弑（820年）')
R('R004821'); R('R004822', end=827, reason='enwiki: 29 February 824 – 9 January 827'); note('R004822', 'Killed by eunuchs (9 January 827)', '为宦官所弑（827年1月9日）')
R('R004823', start=827, reason='enwiki: 13 January 827 – 10 February 840'); note('R004823', 'Failed to destroy the eunuchs in the Ganlu Incident (835)', '甘露之变诛宦官失败（835年）')
R('R004824'); note('R004824', 'The Huichang persecution of Buddhism (845)', '会昌灭佛（845年）')
R('R004825'); note('R004825', 'The Dazhong era; retook Hexi through Zhang Yichao (848–851)', '大中之治；借张议潮收复河西（848—851年）')
R('R004826'); R('R004827'); note('R004827', 'Fled to Chengdu when Huang Chao took Chang\'an (880–885)', '黄巢陷长安时奔成都（880—885年）')
R('R004828'); note('R004828', 'Taken to Luoyang and murdered on Zhu Quanzhong\'s orders (904)', '为朱全忠挟往洛阳并遇弑（904年）')
R('R004829'); note('R004829', 'Enthroned by Zhu Quanzhong; abdicated to him (907) and was killed (908)', '朱全忠所立；禅位于朱全忠（907年），次年被杀')
add(TANG, 'Zhu Wen', '朱温', 904, 907, title='title.king_wang', role='effective_ruler', alt_en='Zhu Quanzhong', alt_zh='朱全忠',
    nen='Prince of Liang; moved the court to Luoyang, killed Emperor Zhaozong (904) and ruled through Emperor Ai until the abdication (907)', nzh='梁王；挟朝廷迁洛阳，弑昭宗（904年），挟哀帝执政至受禅（907年）', src='enwiki;britannica')
# Wu Zhou
R('R004811', source='enwiki;britannica'); ren('R004811', alt_name_en='Wu Zetian', alt_name_zh='武则天', why='the common name')
note('R004811', 'Proclaimed the Zhou dynasty (16 October 690); yielded the throne to Zhongzong in the Shenlong Coup (705)', '建周称帝（690年10月16日）；神龙政变中传位中宗（705年）')

# Second Turkic Khaganate
R('R005224'); ren('R005224', alt_name_en='Qutlugh', alt_name_zh='骨咄禄', why='personal name'); note('R005224', 'Rose against Tang in the Yin Mountains (682); died 691 (692 in some lists)', '于阴山起兵反唐（682年）；691年卒（或作692年）')
R('R005225'); ren('R005225', alt_name_en='Mochuo', alt_name_zh='默啜', why='Chinese name'); note('R005225', 'Ilterish\'s brother; killed by the Bayirku (716)', '颉跌利施之弟；为拔曳固所杀（716年）')
R('R005226'); note('R005226', 'Qapaghan\'s son; killed with his supporters by Kül Tegin (716)', '默啜之子；为阙特勤所杀（716年）')
R('R005227', start=716, reason='enwiki infobox: 716–734'); ren('R005227', alt_name_en='Mojilian', alt_name_zh='默棘连', why='personal name')
note('R005227', 'Raised by his brother Kül Tegin; advised by Tonyukuk; poisoned (734)', '其弟阙特勤所立；暾欲谷辅之；遇毒（734年）')
R('R005228'); R('R005229'); note('R005229', 'Killed by Pan Kul Tigin\'s faction (741)', '为判阙特勤一派所杀（741年）')
add(TURK, 'Kutluk Yabgu', '骨咄叶护', 741, 742, title=KHAGAN, nen='A usurper not of the Ashina house; killed in the revolt of the Basmyls, Uyghurs and Karluks (742)', nzh='非阿史那氏之篡位者；死于拔悉密、回纥、葛逻禄之叛（742年）')
R('R005230'); note('R005230', 'Elected khagan (742); killed by the Basmyl leader Ashina Shi (744), his head sent to Chang\'an', '742年被立；为拔悉密首领阿史那施所杀（744年），首级送长安')
add(TURK, 'Ashina Shi', '阿史那施', 742, 744, title=KHAGAN, role='rival_claimant', nen='The Basmyl chief, proclaimed khagan by the rebel tribes; overthrown by the Uyghurs (744)', nzh='拔悉密首领，叛部所立之可汗；为回纥所败（744年）')
if SW['D2'] == 'a':
    add(TURK, 'Kulun Beg', '鹘陇匐', 744, 745, title=KHAGAN, alt_en='Baimei Qaghan', alt_zh='白眉可汗', nen='Elected by the remaining Turks after Özmiş\'s death; captured and beheaded by the Uyghurs (745)', nzh='乌苏米施死后残部所立；为回纥所擒斩（745年）')

# Balhae (Revised Romanisation, S92b rule; enwiki "List of Balhae monarchs")
for rid, en, why in [('R005356', 'Dae Muye', 'Revised Romanisation'), ('R005357', 'Dae Heummu', 'Revised Romanisation'), ('R005358', 'Dae Wonui', 'Revised Romanisation'),
                     ('R005359', 'Dae Hwayeo', 'Revised Romanisation'), ('R005360', 'Dae Sungrin', 'Revised Romanisation'), ('R005363', 'Dae Myeongchung', 'Revised Romanisation'),
                     ('R005368', 'Dae Wihae', 'Revised Romanisation (enwiki "Tae Wihae" in McCune–Reischauer)')]:
    ren(rid, name_en=en, why=why)
for rid in ('R005355', 'R005356', 'R005357', 'R005358', 'R005359', 'R005360', 'R005361', 'R005362', 'R005363', 'R005364', 'R005365', 'R005366', 'R005367', 'R005368'):
    R(rid)
note('R005355', 'Founded Zhen (698); invested by Tang as Prince of Bohai Commandery (713)', '建震国（698年）；713年受唐册为渤海郡王', src='britannica;enwiki')
note('R005356', 'Expanded north; attacked the Tang port of Dengzhou (732)', '北拓疆土；攻唐登州（732年）')
note('R005357', 'Era names Daeheung and Boryeok; moved to the Central (742) and Upper Capitals (755)', '年号大兴、宝历；迁中京（742年）、上京（755年）')
note('R005358', 'Deposed and killed by the nobles within a year (793)', '即位不及一年即为国人所废杀（793年）')
note('R005364', 'Conquered the northern Mohe; Balhae reached its greatest extent', '征服北部靺鞨，渤海疆域最广')
note('R005368', 'Not in some king lists; confirmed by the Tang Huiyao (895)', '部分王表未载；《唐会要》可证（895年）')
R('R005369', start=906, reason='enwiki List of Balhae monarchs: 906–926'); note('R005369', 'Surrendered to the Khitan at the Upper Capital (926)', '于上京降契丹（926年）')

# Japan (enwiki List of emperors of Japan; Sesshō and Kampaku; Britannica on Tokihira and Tadahira)
R('R023504'); note('R023504', 'Reigned from 697; the row is clipped to the polity\'s start (A.7)', '697年即位；本行按政权起始截取（A.7）')
for rid in [r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] == JP and r['source'] == '' and r['ruler_id'] not in ('R005490', 'R005491', 'R005494', 'R005497', 'R005552', 'R005558')]:
    R(rid)
R('R005490', start=858, reason='enwiki Sesshō and Kampaku: sesshō 858–872 for Emperor Seiwa'); note('R005490', 'Acted as regent from Seiwa\'s accession (858) and was formally named sesshō after the Ōtenmon Incident (866)', '自清和即位（858年）起摄政，应天门之变后正式受命摄政（866年）')
R('R005491', start=876, reason='named sesshō at Yōzei\'s accession (876; Mototsune article and career list)'); note('R005491', 'Daijō-daijin from 880; deposed Yōzei (884)', '880年任太政大臣；废阳成天皇（884年）')
R('R005494', start=884, reason='first named kampaku under Kōkō (884; enwiki and Britannica: Mototsune created the post)'); note('R005494', 'Confirmed as kampaku by Uda (887); retired 890, died 891', '宇多天皇再命为关白（887年）；890年辞，891年卒')
d.delete_ruler('R005497', reason='Fujiwara no Tokihira never held the office of sesshō or kampaku (Britannica: "never assumed the post of kampaku"); the regent title was a posthumous honour (909)', source='britannica;enwiki')
d.set_ruler('R005552', role='effective_ruler', start=1179, end=1181, source='enwiki', reason='held the court after his coup of 1179 (Go-Shirakawa confined) until his death (1181); he was Daijō-daijin only in 1167')
note('R005552', 'Daijō-daijin briefly (1167); dominated the court from the Jishō coup (1179), moved it to Fukuhara (1180); died 1181', '短任太政大臣（1167年）；治承政变（1179年）后专擅朝政，迁都福原（1180年）；1181年卒')
d.set_ruler('R005558', role='effective_ruler', source='enwiki', reason='head of the Taira after Kiyomori (1181); fled the capital with Antoku (1183); captured at Dan-no-ura (1185)')
note('R005558', 'Led the Taira from 1181; fled the capital with Emperor Antoku (1183)', '1181年起统领平氏；1183年挟安德天皇出京')
note('R005557', 'Taken west by the Taira (1183); drowned at Dan-no-ura (1185)', '1183年为平氏挟往西国；坛之浦之战中溺亡（1185年）')
add(JP, 'Emperor Go-Toba', '后鸟羽天皇', 1183, 1185, title='title.emperor_tianhuang', nen='Enthroned by Go-Shirakawa (1183) while Antoku was with the Taira; reigned until 1198 (Kamakura shogunate, P00544)', nzh='安德天皇为平氏挟持时，后白河法皇立之（1183年）；在位至1198年（镰仓幕府，P00544）')
note('R005530', 'Cloistered rule from his abdication (1087) until his death (1129)', '自让位（1087年）至卒（1129年）行院政')
note('R005541', 'Cloistered rule after Shirakawa\'s death (1129–1156)', '白河死后行院政（1129—1156年）')
note('R005548', 'Cloistered rule, confined by Taira no Kiyomori 1179–1181; continued to 1192 under Kamakura', '行院政，1179—1181年为平清盛幽禁；入镰仓时代后续至1192年')
if DUALJ:
    for r in d.t['rulers']:
        if r['polity_id'] == JP and r['role'] == 'regent' and r['start'] and 858 <= int(r['start']) < 1068:
            d.set_ruler(r['ruler_id'], role='effective_ruler', source='enwiki', reason='dual rule 858–1068 (S96 D3 b): the regents as effective rulers')
        if r['polity_id'] == JP and r['title_id'] == 'title.daijo_tenno':
            d.set_ruler(r['ruler_id'], role='effective_ruler', source='enwiki', reason='dual rule 1087–1185 (S96 D3 b): the retired emperors as effective rulers')

# Nanzhao
R('R005612', start=738, reason='King of Yunnan from 738 (enwiki; Piluoge\'s page gives 728 as his accession as chief of Mengshe)')
note('R005612', 'Chief of Mengshe from 728; united the Six Zhao and was invested by Tang as King of Yunnan (738)', '728年为蒙舍诏主；统一六诏，738年受唐册为云南王')
R('R005613'); note('R005613', 'Defeated Tang armies (751, 754) and accepted a Tibetan title (752); the Dehua stele', '两败唐军（751、754年），受吐蕃封号（752年）；立《德化碑》')
ren('R005614', name_en='Yimouxun', why='enwiki spelling'); R('R005614'); note('R005614', 'Moved the capital to Yangjumie (779); returned to Tang allegiance at Mount Cang (794)', '迁都羊苴咩城（779年）；点苍山会盟复归唐（794年）')
R('R005615'); ren('R005616', name_en='Quanlongcheng', why='enwiki spelling'); R('R005616'); note('R005616', 'Killed by the general Wang Cuodian (816)', '为权臣王嵯巅所杀（816年）')
R('R005617'); note('R005617', 'Raised by Wang Cuodian', '王嵯巅所立')
R('R005618'); note('R005618', 'Conquered the Pyu city-states (832); Wang Cuodian attacked Chengdu (829)', '破骠国（832年）；王嵯巅攻成都（829年）')
R('R005619'); note('R005619', 'Took the title emperor and renamed the state Dali (859); invaded Annan (862–866)', '称帝，改国号大礼（859年）；攻安南（862—866年）')
R('R005620'); R('R005621'); note('R005621', 'Killed as an infant with the royal clan by Zheng Maisi (902)', '幼主，为郑买嗣与王族同被杀（902年）')

# Uyghur Khaganate (enwiki Yaglakar clan and khagan pages; Sinor's list for alternatives)
for rid, alt_en, alt_zh in [('R005622', 'Kutlug I Bilge', '骨力裴罗'), ('R005623', 'Bayanchur', '磨延啜'), ('R005624', 'Bögü Qaghan', '牟羽可汗'), ('R005625', 'Tun Baga Tarkhan', '顿莫贺达干')]:
    ren(rid, alt_name_en=alt_en, alt_name_zh=alt_zh, why='personal or common name')
for rid in ('R005622', 'R005623', 'R005624', 'R005625', 'R005626', 'R005627', 'R005628', 'R005629', 'R005630'):
    R(rid, source='enwiki;britannica' if rid == 'R005622' else 'enwiki')
note('R005624', 'Adopted Manichaeism (762); murdered by Tun Baga Tarkhan (780; 779 in Sinor\'s list)', '奉摩尼教（762年）；为顿莫贺达干所杀（780年；Sinor作779年）')
note('R005625', 'Seized the throne (780) and suppressed Manichaeism; died 789', '篡位（780年），抑摩尼教；789年卒')
note('R005628', 'First khagan of the Ädiz clan; the Yaglakar line had ended (795)', '跌跌氏首位可汗；药罗葛氏已绝嗣（795年）')
R('R005631', end=832, reason='murdered in 832 (enwiki; Sinor: 824–832)'); R('R005632', start=832, reason='enwiki and Sinor: 832–839')
note('R005632', 'Forced to kill himself (839)', '被迫自尽（839年）')
R('R005633'); note('R005633', 'A minister who seized the throne with Shatuo help (839); killed when the Kyrgyz took Ordu-Baliq (840)', '借沙陀兵篡位之宰相（839年）；黠戛斯破斡耳朵八里时被杀（840年）')

# Yan (An–Shi)
R('R005719', source='enwiki;britannica'); note('R005719', 'Rebelled at Fanyang (16 December 755); proclaimed Emperor of Yan at Luoyang (5 February 756); killed by his son (757)', '于范阳起兵（755年12月16日）；756年2月5日于洛阳称大燕皇帝；为其子所杀（757年）')
R('R005720'); note('R005720', 'Lost Luoyang (757) and held out at Yecheng; killed by Shi Siming (759)', '失洛阳（757年），据邺城；为史思明所杀（759年）')
R('R005721', source='enwiki;britannica'); note('R005721', 'Submitted to Tang (757), rebelled again (758) and took the throne (759); retook Luoyang; killed by his son (761)', '降唐（757年），复叛（758年），759年称帝；复取洛阳；为其子所杀（761年）')
R('R005722'); note('R005722', 'Defeated in Henan with Uyghur help to Tang (762); killed himself in flight (763)', '唐借回纥兵大败之于河南（762年）；763年逃亡中自缢')

# Qocho (dates of the 10th–12th-century idiquts from Turghun Almas via enwiki, which flags the list as self-contradictory: disputed)
if SW['D1'] == 'a':
    d.delete_ruler('R006203', reason='Pang Tegin led the Uyghurs at Yanqi (Karashahr) before Qocho was founded (866); named in the span note (S96 D1 a)', source='enwiki;fuma2014')
else:
    d.set_ruler('R006203', certainty='disputed', source='enwiki', reason='Almas\'s list gives 850–866; legacy 843 kept as the start (S96 D1 b)')
    note('R006203', 'Led the Uyghurs at Yanqi (Karashahr); recognised by Tang as Huaijian Qaghan (856)', '统领驻焉耆之回鹘；856年受唐册为怀建可汗')
ren('R006204', name_en='Pugu Jun', alt_name_en='Boko Tekin', alt_name_zh='仆固特勤', why='the name in the Chinese sources and in Fu Ma 2014; Boko Tekin (Almas) as alternative', src='enwiki;fuma2014')
d.set_ruler('R006204', certainty='probable', source='enwiki;fuma2014', reason='866 per Fu Ma 2014; end 871 per Almas (not otherwise attested)')
note('R006204', 'Took Xizhou and Beiting and proclaimed himself khan and idiqut (866); end of reign from Almas only', '取西州、北庭，自称可汗、亦都护（866年）；退位年仅见于阿勒玛斯', src='enwiki;fuma2014')
for rid in ('R006205', 'R006206', 'R006207', 'R006208', 'R006209', 'R006210', 'R006211'):
    d.set_ruler(rid, certainty='disputed', source='enwiki', reason='dates from Turghun Almas (1992) via enwiki, which flags its two ruler lists as contradictory')
note('R006206', 'Sent the embassy of 981 to Song as "Lion King Arslan Khan" (Wang Yande\'s mission, 981–984)', '981年遣使入宋，称“师子王阿厮兰汉”（王延德出使，981—984年）')
d.set_ruler('R006212', end='', end_precision='unknown', certainty='disputed', source='enwiki', reason='Almas gives 1126–?; the legacy end 1132 was inferred from the Qara Khitai overlordship (A.2: do not fill gaps)')
d.set_ruler('R023505', start=1208, source='enwiki', reason='idiqut from 1208 (enwiki Barchuq Art Tegin: 1208–1235); clipped to the span end 1209')
note('R023505', 'Killed the Gurkhan\'s resident and submitted to Genghis Khan (1209); reigned to 1235 as a Mongol vassal', '杀西辽监国，归附成吉思汗（1209年）；以蒙古藩属在位至1235年')

# Guiyi
for rid in ('R006311', 'R006312', 'R006313', 'R006314', 'R006316', 'R006317', 'R006318', 'R006319', 'R006320', 'R006321', 'R006322'):
    R(rid)
note('R006311', 'Drove the Tibetans from Shazhou (848); Tang jiedushi (851); went to Chang\'an (867) and died there (872)', '逐吐蕃据沙州（848年）；唐授节度使（851年）；867年入朝长安，872年卒')
note('R006312', 'Zhang Yichao\'s nephew; killed in a coup (890)', '张议潮之侄；死于政变（890年）')
note('R006314', 'Zhang Yichao\'s son-in-law; killed by Zhang Yichao\'s daughter and her Li sons (894)', '张议潮之婿；为张议潮之女及其李氏诸子所杀（894年）')
R('R006315', start=896, reason='enwiki: Li Mingzhen\'s sons were ousted and Zhang Chengfeng became jiedushi in 896 (a Cambridge study dates his rule from 894)')
split('R006315', 909, EMP, 'Jiedushi; took Yizhou and Xizhou from Qocho (904)', '节度使；自高昌回鹘取伊州、西州（904年）',
      'Proclaimed the Western Han Jinshan kingdom with himself as "Son of Heaven" (909; 910 in some accounts); after the defeat by Ganzhou (911) the Dunhuang kingdom; overthrown by Cao Yijin (914)', '建西汉金山国，自称“白衣天子”（909年；或作910年）；911年败于甘州后改称敦煌国；914年为曹议金所代')
note('R006316', 'Restored the name Guiyi; styled himself Great King Tuoxi (931); married a Ganzhou princess', '复称归义军；自号拓西大王（931年）；娶甘州回鹘公主')
note('R006322', 'Seized power from his uncle Cao Yanlu (1002)', '自其叔曹延禄夺位（1002年）')
R('R006323'); note('R006323', 'Submitted to the Tanguts (1030); the circuit was annexed in 1036', '降党项（1030年）；1036年归义军被吞并')

# Ganzhou Uyghur Kingdom (enwiki Ganzhou Uyghur Kingdom timeline and Yaglakar clan table; they disagree on several reigns: noted)
add(GZ, 'Huaijian Qaghan', '怀建可汗', 894, 911, title=KHAGAN, cert='disputed', alt_en='Pang Tegin', alt_zh='庞特勤',
    nen='Led the Uyghurs who took Ganzhou (894; enwiki calls him Pangteqin). enwiki\'s timeline has him die in 924, while the Yaglakar list starts Renmei in 911; the end follows the list', nzh='率回鹘据甘州（894年；英文维基称庞特勤）。英文维基年表谓其924年卒，药罗葛氏世系则以仁美911年起，此从世系')
R('R023507', certainty='probable'); note('R023507', 'Received a Later Tang investiture as Yingyi Qaghan; died 924, followed by a war between his brothers', '受后唐册为英义可汗；924年卒，诸弟争立')
add(GZ, 'Diyin', '狄银', 924, 926, title=KHAGAN, nen='Won the succession war (924); died 926', nzh='于继位之争中胜出（924年）；926年卒')
add(GZ, 'Aduoyu', '阿咄欲', 926, '', title=KHAGAN, ep='unknown', alt_en='Shunhua Qaghan', alt_zh='顺化可汗', cert='probable', nen='Married a daughter of Cao Yijin of Dunhuang; end of reign unknown (933 in enwiki\'s timeline)', nzh='娶敦煌曹议金之女；退位年不详（英文维基年表作933年）')
add(GZ, 'Renyu', '仁裕', '', 959, title=KHAGAN, sp='unknown', alt_en='Fenghua Qaghan', alt_zh='奉化可汗', cert='probable', nen='Invested by the Five Dynasties courts; the Yaglakar list ends his reign in 959', nzh='受五代诸朝册封；药罗葛氏世系作959年止')
add(GZ, 'Jingqiong', '景琼', 960, 975, title=KHAGAN, cert='probable', nen='Accepted Song suzerainty (961)', nzh='奉宋为宗主（961年）')
add(GZ, 'Milie', '密礼遏', 976, 983, title=KHAGAN, cert='probable', alt_en='Yaglakar Bilge Qaghan', alt_zh='药罗葛毗伽可汗', nen='Yeluohe Mili\'e in enwiki\'s timeline', nzh='英文维基年表作夜落纥密礼遏')
add(GZ, 'Lusheng', '禄胜', 983, 1003, title=KHAGAN, cert='probable', nen='Repelled the Tanguts', nzh='击退党项')
add(GZ, 'Zhongshun Baode Qaghan', '忠顺保德可汗', 1004, 1016, title=KHAGAN, cert='probable', nen='Personal name unknown; defeated by the Liao (1010)', nzh='名讳不详；1010年为辽所败')
add(GZ, 'Huaining Shunhua Qaghan', '怀宁顺化可汗', 1016, 1023, title=KHAGAN, cert='probable', alt_en='Yaoluoge Guihua', alt_zh='药罗葛归化', nen='Personal name from the Yaglakar clan table', nzh='名讳据英文维基药罗葛氏世系表')
add(GZ, 'Guizhong Baoshun Qaghan', '归忠保顺可汗', 1023, 1028, title=KHAGAN, cert='probable', alt_en='Yaoluoge Tongshun', alt_zh='药罗葛通顺', nen='Died when the Tanguts took Ganzhou (1028); personal name from the Yaglakar clan table', nzh='党项陷甘州时卒（1028年）；名讳据英文维基药罗葛氏世系表')
note('R023508', 'Personal name Yaoluoge Yasu in the Yaglakar clan table; killed himself after the Tangut conquest (1032)', '英文维基药罗葛氏世系表载其名Yaoluoge Yasu；党项征服后自尽（1032年）')

# ------------------------------------------------------------------ 5. attributes (§7): capitals, government type, religion, languages, ethnic groups; codes
def drop_symbolic(pid):
    for r in [r for r in d.attributes(pid, 'capital') if r['role'] == 'symbolic']:
        d.delete_attribute(pid, 'capital', r['value_id'], 'symbolic', r['start'], reason='legacy symbolic capital replaced by dated seat rows (§7.3)', source='enwiki')
def term(pid_, en, zh, modern_en, modern_zh, req, nen='', nzh='', country='CHN'):
    if pid_ not in {t['id'] for t in d.t['vocab/places']}:
        d.add_term('places', id=pid_, en=en, zh=zh, modern_en=modern_en, modern_zh=modern_zh, country=country, source='enwiki', note_en=nen, note_zh=nzh)
    d.request_wikidata('places', pid_, req)
for args in [
        ('place.heijo_kyo', 'Heijō-kyō', '平城京', 'Nara', '奈良', 'zh:平城京 || ~Nara', 'Capital 710–740 and 745–784', '都城（710—740年、745—784年）', 'JPN'),
        ('place.kuni_kyo', 'Kuni-kyō', '恭仁京', 'Kizugawa', '木津川', 'zh:恭仁京 || ~Kizugawa, Kyoto', 'Emperor Shōmu\'s capital 740–744', '圣武天皇之都（740—744年）', 'JPN'),
        ('place.nagaoka_kyo', 'Nagaoka-kyō', '长冈京', 'Mukō', '向日', 'zh:长冈京 || ~Mukō', 'Kanmu\'s capital 784–794', '桓武天皇之都（784—794年）', 'JPN'),
        ('place.fukuhara_kyo', 'Fukuhara-kyō', '福原京', 'Kobe', '神户', 'zh:福原京 || ~Kobe', 'Taira no Kiyomori\'s capital in 1180', '平清盛所营之都（1180年）', 'JPN'),
        ('place.taihe_nanzhao', 'Taihe', '太和城', 'Dali', '大理', 'zh:太和城遗址 || ~Dali City', 'Nanzhao capital 738–779, south of Dali old town', '南诏都城（738—779年），在大理古城南', 'CHN'),
        ('place.beshbalik', 'Beshbalik', '别失八里', 'Jimsar', '吉木萨尔', 'zh:北庭故城 || ~Jimsar County', 'Tang Beiting; the summer capital of Qocho', '唐北庭；高昌回鹘之夏都', 'CHN'),
        ('place.dongmoshan', 'Dongmoshan', '东牟山', 'Dunhua', '敦化', 'zh:敖东城 || ~Dunhua', 'Balhae\'s first capital (the "Old State", 698–742), near modern Dunhua; site debated', '渤海最初都城（“旧国”，698—742年），在今敦化附近；遗址有争议', 'CHN'),
        ('place.junggyeong', 'Junggyeong', '中京显德府', 'Helong', '和龙', 'zh:西古城 || ~Helong', 'Balhae\'s Central Capital (742–755), the Xigucheng site', '渤海中京（742—755年），即西古城遗址', 'CHN'),
        ('place.donggyeong', 'Donggyeong', '东京龙原府', 'Hunchun', '珲春', 'zh:八连城 || ~Hunchun', 'Balhae\'s Eastern Capital (785–794), the Baliancheng site', '渤海东京（785—794年），即八连城遗址', 'CHN'),
        ('place.xiangzhou', 'Xiangzhou', '相州', 'Anyang', '安阳', '~Anyang', 'Tang Xiangzhou ("Yecheng" in the An–Shi sources), An Qingxu\'s capital 757–759', '唐相州（安史史料称邺城），安庆绪之都（757—759年）', 'CHN')]:
    term(*args[:6], nen=args[6], nzh=args[7], country=args[8])
for pid_, req in [('place.heian_kyo', 'zh:平安京 || ~Kyoto'), ('place.lhasa', 'zh:逻些 || ~Lhasa'), ('place.ordu_baliq', 'Ordu-Baliq || ~Kharkhorin'),
                  ('place.yongcheonbu', 'zh:渤海上京龙泉府遗址 || ~Ning\'an'), ('place.shazhou', 'zh:沙州 || ~Dunhuang'), ('place.ganzhou', 'zh:甘州 || ~Zhangye'),
                  ('place.luoyang_luoyang', 'zh:隋唐洛阳城 || ~Luoyang'), ('place.youzhou', 'zh:幽州 || ~Beijing'), ('place.yangjumie', 'zh:羊苴咩城 || ~Dali City')]:
    if not next((t for t in d.t['vocab/places'] if t['id'] == pid_), {}).get('wikidata'):
        d.request_wikidata('places', pid_, req)
def cap(pid, place, s, e, cert='', primary='false', role='seat', nen='', nzh='', src='enwiki'):
    d.add_attribute(pid, 'capital', place, role, start=s, end=e, certainty=cert, is_primary=primary, note_en=nen, note_zh=nzh, source=src)
def gov(pid, g, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, 'government_type', g, '', start=s, end=e, is_primary=primary, note_en=nen, note_zh=nzh, certainty=cert, source=src)
def redate(pid, attr, val, role, s, e, src='enwiki', **kw):
    r = next(x for x in d.attributes(pid, attr) if x['value_id'] == val and x['role'] == role)
    ch = [f'{k} {r[k] or "∅"} -> {v}' for k, v in [('start', str(s)), ('end', str(e)), ('source', src)] + [(k, str(v)) for k, v in kw.items()] if r[k] != v]
    r.update({'start': str(s), 'end': str(e), 'source': src, **{k: str(v) for k, v in kw.items()}})
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attr} {val} {role}: ' + '; '.join(ch) + ' (dated in the batch)', src)
def spans_of(pid):
    return [(int(s['start']), int(s['end'])) for s in sorted(d.spans(pid), key=lambda s: int(s['start']))]
def drop(pid, attr, val, role, why, src='enwiki'):
    r = next(x for x in d.attributes(pid, attr) if x['value_id'] == val and x['role'] == role)
    d.delete_attribute(pid, attr, val, role, r['start'], reason=why, source=src)
def att(pid, attr, val, role, s, e, primary='false', nen='', nzh='', cert='', src='enwiki'):
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, certainty=cert, note_en=nen, note_zh=nzh, source=src)
def lit(pid, s, e, nen='Written administration of a Chinese-style court', nzh='汉式朝廷之书面行政', primary='true'):
    att(pid, 'language', 'lang.literary_chinese', 'official', s, e, primary, nen, nzh)
def folk(pid, s, e, nen='The state rites of a Chinese-style court', nzh='汉式朝廷之国家祭祀', primary='false'):
    att(pid, 'religion', 'rel.chinese_folk_religion', 'official', s, e, primary, nen, nzh)
for pid in ALL:
    drop_symbolic(pid)
    sp = spans_of(pid)
    for r in list(d.attributes(pid)):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and not r['start']:
            redate(pid, r['attribute'], r['value_id'], r['role'], sp[0][0], sp[0][1], src='enwiki')
            for s2, e2 in sp[1:]:     # Tang's second span (705–907): the same rows again (§7: rows lie inside spans)
                att(pid, r['attribute'], r['value_id'], r['role'], s2, e2, 'false', r['note_en'], r['note_zh'], r['certainty'])
    for r in d.attributes(pid):
        if r['attribute'] in ('language', 'religion', 'ethnic_group', 'ideology') and r['source'] == '':
            r['source'] = 'enwiki'; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{r['attribute']} {r['value_id']} {r['role']}: source ∅ -> enwiki (checked)", 'enwiki')
CHI = ('Emperors ruling through the three departments and six ministries and the Tang Code', '皇帝以三省六部与唐律治国')
# Tang
cap(TANG, 'place.changan', 618, 690, primary='true', src='enwiki;britannica'); cap(TANG, 'place.changan', 705, 904, src='enwiki;britannica',
    nen='Occupied by the rebels 756–757, by Tibet in 763 and by Huang Chao 880–883', nzh='756—757年为叛军所据，763年为吐蕃所陷，880—883年为黄巢所据')
cap(TANG, 'place.luoyang_luoyang', 657, 690, role='secondary', nen='The Eastern Capital (东都) from 657', nzh='657年起为东都')
cap(TANG, 'place.luoyang_luoyang', 705, 904, role='secondary', nen='The Eastern Capital', nzh='东都')
cap(TANG, 'place.chengdu', 881, 885, nen='Emperor Xizong\'s court in exile during Huang Chao\'s occupation of Chang\'an', nzh='黄巢据长安时僖宗流亡之朝廷')
cap(TANG, 'place.luoyang_luoyang', 904, 907, nen='Zhu Quanzhong moved the court to Luoyang (904)', nzh='朱全忠挟朝廷迁洛阳（904年）')
gov(TANG, 'gov.mon.absolute', 618, 690, 'true', CHI[0], CHI[1], src='enwiki;britannica')
gov(TANG, 'gov.mon.absolute', 705, 904, 'false', CHI[0] + '; autonomous jiedushi in Hebei after 763 and eunuch control of the court in the 9th century', CHI[1] + '；763年后河朔藩镇自治，九世纪宦官专权', src='enwiki;britannica')
gov(TANG, 'gov.mon.dual', 904, 907, 'false', 'Zhu Quanzhong ruled through Emperor Ai after killing Zhaozong (dual rule)', '朱全忠弑昭宗后挟哀帝执政（二元统治）', src='enwiki;britannica')
for r in d.attributes(TANG, 'religion'):
    if r['value_id'] == 'rel.daoism':
        r['note_en'] = 'The Li emperors claimed descent from Laozi; Daoism was ranked above Buddhism (637) and its texts were examined (741)'
        r['note_zh'] = '李唐皇室自称老子之后；道教位列佛教之前（637年），并设道举（741年）'; r['certainty'] = 'probable'; d._touch('polity_attributes')
folk(TANG, 618, 690); folk(TANG, 705, 907)
lit(TANG, 618, 690); lit(TANG, 705, 907, primary='false')
att(TANG, 'ideology', 'ideo.confucianism', 'official', 618, 690, 'true', 'Examinations on the Confucian classics; Kong Yingda\'s Correct Meaning of the Five Classics (653)', '以儒家经典取士；孔颖达《五经正义》（653年）', 'probable')
att(TANG, 'ideology', 'ideo.confucianism', 'official', 705, 907, 'false', 'Examinations on the Confucian classics', '以儒家经典取士', 'probable')
for r in d.attributes(TANG, 'ethnic_group'):
    if r['value_id'] == 'eth.han':
        r['note_en'] = 'The Li house, of mixed Han and Xianbei descent (Gaozu\'s mother was of the Dugu clan)'; r['note_zh'] = '李氏皇室，汉与鲜卑混血（高祖母独孤氏）'; d._touch('polity_attributes')
# Wu Zhou
cap(WZ, 'place.luoyang_luoyang', 690, 705, primary='true', nen='Shendu (神都), the "divine capital"', nzh='神都', src='enwiki;britannica')
cap(WZ, 'place.changan', 690, 705, role='secondary', nen='The Western Capital; the court resided there 701–703', nzh='西京；701—703年朝廷驻此')
gov(WZ, 'gov.mon.absolute', 690, 705, 'true', 'The empress ruling through the Tang institutions, with secret police and the examinations widened', '女皇沿用唐制治国，任用酷吏，扩大科举', src='enwiki;britannica')
drop(WZ, 'religion', 'rel.daoism', 'official', 'Wu Zetian ranked Buddhism above Daoism (691); no evidence that Daoism was the state cult under Zhou (§7.2)')
att(WZ, 'religion', 'rel.mahayana_buddhism', 'official', 690, 705, 'true', 'Ranked above Daoism (691); the Great Cloud Sutra commentary supported her rule', '佛教位列道教之前（691年）；《大云经疏》为其称帝张本', 'probable')
folk(WZ, 690, 705); lit(WZ, 690, 705)
att(WZ, 'ideology', 'ideo.confucianism', 'official', 690, 705, 'true', 'Examinations on the Confucian classics, palace examinations (690)', '以儒家经典取士，始设殿试（690年）', 'probable')
# Tibetan Empire
d.add_term('religions', id='rel.bon', en='Bon', zh='苯教', parent='rel.east_asian_religions', level='tradition', source='enwiki',
           note_en='The pre-Buddhist royal cult and religion of Tibet', note_zh='佛教传入前吐蕃之王室祭祀与宗教')
cap(TIB, 'place.lhasa', 633, 842, primary='true', cert='probable', nen='Rasa (Lhasa), the royal seat from Songtsen Gampo; the court also moved between seasonal camps (the Old Tibetan Annals)', nzh='逻些（拉萨），松赞干布以来之王都；朝廷亦随季节迁徙于各牙帐（《吐蕃大事纪年》）')
cap(TIB, 'place.itinerant', 618, 633, nen='Before the move to Lhasa the court lived in the Yarlung valley and moved between residences', nzh='迁逻些以前，朝廷居雅砻河谷，迁徙不定')
gov(TIB, 'gov.mon.absolute', 618, 842, 'true', 'The tsenpo with a council of great ministers (Lönchen) from the noble clans; the Gar clan ruled 650–699', '赞普与贵族大论共议国政；650—699年噶尔氏专政')
drop(TIB, 'religion', 'rel.mahayana_buddhism', 'official', 'recoded: Tibetan Buddhism is Vajrayana in the vocabulary, and it was official only from 779')
att(TIB, 'religion', 'rel.bon', 'official', 618, 779, 'true', 'The royal cult of the divine tsenpo before Trisong Detsen\'s edict', '赤松德赞兴佛诏书以前之赞普神圣王权祭祀', 'probable')
att(TIB, 'religion', 'rel.vajrayana_buddhism', 'official', 779, 841, 'false', 'Trisong Detsen founded Samye and made Buddhism the state religion (779); Langdarma\'s persecution (from 841)', '赤松德赞建桑耶寺，立佛教为国教（779年）；朗达玛灭佛（841年起）', 'probable')
drop(TIB, 'language', 'lang.tibetic', 'official', 'recoded to Old Tibetan (A2 vocabulary standards: language stage, not group)')
att(TIB, 'language', 'lang.old_tibetan', 'official', 618, 842, 'true', 'The Tibetan script was adopted under Songtsen Gampo; the Old Tibetan Annals and the treaty pillar of 823', '松赞干布时创制藏文；《吐蕃大事纪年》与长庆会盟碑（823年）')
# Second Turkic Khaganate
cap(TURK, 'place.itinerant', 682, TURK1, primary='true', nen='The khagan\'s camp moved with the seasons', nzh='可汗牙帐随季节迁徙')
cap(TURK, 'place.otuken', 687, TURK1, role='secondary', nen='The sacred Ötüken uplands, the centre from Ilterish\'s return (687)', nzh='于都斤山，颉跌利施北返（687年）后之中心')
gov(TURK, 'gov.confed.tribal', 682, TURK1, 'true', 'A khaganate of the twelve Türk tribes under the Ashina house, with the Toquz Oghuz as subjects', '阿史那氏统领突厥十二部之汗国，九姓铁勒为属部')
for r in d.attributes(TURK, 'language'):
    if r['value_id'] == 'lang.old_turkic':
        r['note_en'] = 'The Orkhon inscriptions of Tonyukuk, Kül Tegin and Bilge Qaghan (720s–735)'; r['note_zh'] = '暾欲谷、阙特勤、毗伽可汗诸鄂尔浑碑（720年代—735年）'; d._touch('polity_attributes')
# Balhae
cap(BAL, 'place.dongmoshan', 698, 742, cert='probable', nen='The "Old State" (旧国) at Mount Dongmo; site debated', nzh='东牟山“旧国”；遗址有争议')
cap(BAL, 'place.junggyeong', 742, 755, cert='probable'); cap(BAL, 'place.yongcheonbu', 755, 785, src='enwiki;britannica', nen='The Upper Capital (上京龙泉府), near modern Ning\'an', nzh='上京龙泉府，在今宁安')
cap(BAL, 'place.donggyeong', 785, 794, cert='probable'); cap(BAL, 'place.yongcheonbu', 794, 926, primary='true')
gov(BAL, 'gov.mon.absolute', 698, 926, 'true', 'Kings with era names ruling through Tang-style three departments and six ministries and five capitals', '国王建元，仿唐设三省六部与五京')
lit(BAL, 698, 926, nen='Written administration (the epitaphs of Princesses Jeonghye and Jeonghyo; letters to Japan)', nzh='书面行政（贞惠、贞孝公主墓志；致日本国书）')
drop(BAL, 'language', 'lang.balhae', 'official', 'no evidence of an official written Balhae language; the court wrote Literary Chinese (§7.2)')
for r in d.attributes(BAL, 'religion'):
    if r['value_id'] == 'rel.mahayana_buddhism':
        r['certainty'] = 'probable'; r['note_en'] = 'Royal patronage of Buddhism: King Mun styled himself a "golden wheel" Buddhist king'; r['note_zh'] = '王室崇佛：文王号“金轮圣法大王”'; d._touch('polity_attributes')
for r in d.attributes(BAL, 'ethnic_group'):
    if r['value_id'] == 'eth.mohe':
        r['certainty'] = 'probable'; r['note_en'] = 'Dae Joyeong was of Sumo Mohe stock (New Book of Tang) and a former Goguryeo general (Britannica); Korean historiography stresses the Goguryeo origin'; r['note_zh'] = '大祚荣为粟末靺鞨人（《新唐书》），原高句丽将领（大英百科）；韩国史学强调其高句丽渊源'; r['source'] = 'enwiki;britannica'; d._touch('polity_attributes')
# Japan
cap(JP, 'place.fujiwara_kyo', 701, 710); cap(JP, 'place.heijo_kyo', 710, 740); cap(JP, 'place.kuni_kyo', 740, 744); cap(JP, 'place.naniwa', 744, 745)
cap(JP, 'place.heijo_kyo', 745, 784); cap(JP, 'place.nagaoka_kyo', 784, 794); cap(JP, 'place.heian_kyo', 794, 1180, primary='true', src='enwiki;britannica')
cap(JP, 'place.fukuhara_kyo', 1180, 1180, nen='Taira no Kiyomori\'s move of the court (June–December 1180)', nzh='平清盛挟朝廷迁都（1180年6—12月）'); cap(JP, 'place.heian_kyo', 1180, 1185)
JAB = ('The tennō ruling through the ritsuryō offices (Daijō-kan)', '天皇以律令官制（太政官）治国')
if DUALJ:
    gov(JP, 'gov.mon.absolute', 701, 858, 'true', JAB[0], JAB[1])
    gov(JP, 'gov.mon.dual', 858, 1068, 'false', 'The Fujiwara regents (sesshō and kampaku) ruled for the emperors (dual rule, S96 D3 b)', '藤原摄政、关白代天皇执政（二元统治，S96 D3 b）')
    gov(JP, 'gov.mon.absolute', 1068, 1087, 'false', JAB[0] + ': Go-Sanjō and Shirakawa ruled in person', JAB[1] + '：后三条、白河亲政')
    gov(JP, 'gov.mon.dual', 1087, 1185, 'false', 'Retired emperors governed from their palaces, and Taira no Kiyomori from 1179 (dual rule, S96 D3 b)', '上皇于院厅执政，1179年后平清盛专权（二元统治，S96 D3 b）')
else:
    gov(JP, 'gov.mon.absolute', 701, 1185, 'true', JAB[0] + '; Fujiwara regents (858–1068) and retired emperors (1087–1185) exercised power in the emperor\'s name', JAB[1] + '；藤原摄关（858—1068年）与上皇（1087—1185年）以天皇名义执政')
for r in d.attributes(JP, 'religion'):
    if r['value_id'] == 'rel.mahayana_buddhism':
        r['note_en'] = 'State Buddhism: provincial temples (741) and the Great Buddha of Tōdai-ji (752); Tendai and Shingon from 805–806'; r['note_zh'] = '国家佛教：国分寺（741年）与东大寺大佛（752年）；805—806年天台、真言二宗传入'; d._touch('polity_attributes')
att(JP, 'religion', 'rel.shinto', 'official', 701, 1185, 'false', 'The court\'s kami rites under the Department of Worship (Jingi-kan) and the Ise shrine', '神祇官所掌朝廷祭祀与伊势神宫', 'probable')
lit(JP, 701, 1185, nen='Written administration (kanbun): the codes, the Six National Histories and court documents', nzh='书面行政（汉文）：律令、六国史与公文')
for r in d.attributes(JP, 'language'):
    if r['value_id'] == 'lang.japanese':
        r['note_en'] = 'The vernacular, written in man\'yōgana and later kana for poetry and court literature'; r['note_zh'] = '以万叶假名及后来之假名书写和歌与宫廷文学之本族语'; d._touch('polity_attributes')
# Nanzhao
cap(NZ, 'place.taihe_nanzhao', 738, 779, src='enwiki;britannica'); cap(NZ, 'place.yangjumie', 779, 902, primary='true', src='enwiki;britannica', nen='Yangjumie (modern Dali old town)', nzh='羊苴咩城（今大理古城）')
gov(NZ, 'gov.mon.absolute', 738, 902, 'true', 'Kings (and from 859 emperors) ruling with chief ministers (qingpingguan) and a military administration of jiedushi', '国王（859年后称帝）与清平官共治，设节度使军政', src='enwiki;britannica')
lit(NZ, 738, 902, nen='Written administration in Chinese (the Dehua stele, 766)', nzh='以汉文书写行政文书（《南诏德化碑》，766年）')
drop(NZ, 'language', 'lang.nuosu', 'official', 'no evidence that Nuosu (Yi) was written in Nanzhao; the court wrote Chinese, and Bai scriptures are attested (§7.2)')
redate(NZ, 'religion', 'rel.mahayana_buddhism', 'official', 823, 902, src='enwiki', certainty='probable', note_en='Esoteric (Azhali) Buddhism under the later kings; the Chongsheng pagoda at Dali', note_zh='后期诸王崇奉密宗（阿吒力教）；大理崇圣寺塔')
for r in d.attributes(NZ, 'ethnic_group'):
    if r['value_id'] == 'eth.yi':
        r['certainty'] = 'probable'; r['source'] = 'enwiki;britannica'; d._touch('polity_attributes')
        r['note_en'] = 'The Meng house of the Mengshe zhao, of the Wuman, usually taken as Yi ancestors (Britannica\'s older "Tai" view is not followed); the Bai formed the bulk of the population around Dali (Britannica)'
        r['note_zh'] = '蒙舍诏蒙氏，属乌蛮，一般视为彝族先民（不取大英百科旧说“泰族”）；大理一带居民以白族先民为主（大英百科）'
# Uyghur Khaganate
cap(UY, 'place.ordu_baliq', 744, 840, primary='true', src='britannica;enwiki', nen='Ordu-Baliq (Karabalghasun) on the Orkhon, built up under Bayanchur; a fortified town amid farmland (Tamim ibn Bahr, c. 821)', nzh='鄂尔浑河畔斡耳朵八里（哈喇巴喇哈孙），磨延啜时营建；约821年塔明·伊本·巴赫尔记为田野环绕之城')
gov(UY, 'gov.confed.tribal', 744, 840, 'true', 'A confederation of the Nine Clans (Toquz Oghuz) under a Uyghur khagan, with a powerful chief minister (Britannica)', '回纥可汗统领九姓之联盟，宰相权重（大英百科）', src='britannica;enwiki')
att(UY, 'religion', 'rel.tengrism', 'official', 744, 762, 'false', 'The traditional cult of Tengri before Bögü\'s conversion', '牟羽可汗皈依以前之腾格里崇拜', 'probable')
redate(UY, 'religion', 'rel.manichaeism', 'official', 762, 840, src='enwiki;britannica', note_en='Bögü adopted Manichaeism (762); Tun Bagha Tarkhan suppressed it (780–789) and his successors restored it', note_zh='牟羽可汗奉摩尼教（762年）；顿莫贺达干抑之（780—789年），其后嗣复奉')
drop(UY, 'language', 'lang.old_uyghur', 'official', 'the khaganate wrote in Old Turkic runes and Sogdian; Old Uyghur (oui) is coded for the later Uyghur kingdoms')
att(UY, 'language', 'lang.old_turkic', 'official', 744, 840, 'true', 'Runic inscriptions of Bayanchur (Terkhin, Tes, Shine Usu)', '磨延啜诸鲁尼文碑（铁尔痕、铁兹、希内乌苏）')
att(UY, 'language', 'lang.sogdian', 'official', 744, 840, 'false', 'Sogdian scribes and the trilingual Karabalgasun inscription', '粟特书吏与三语九姓回鹘可汗碑', 'probable')
# Yan
cap(YAN, 'place.luoyang_luoyang', 756, 757, primary='true'); cap(YAN, 'place.xiangzhou', 757, 759, cert='probable'); cap(YAN, 'place.youzhou', 759, 759, nen='Fanyang, renamed Yanjing by Shi Siming', nzh='范阳，史思明改称燕京')
cap(YAN, 'place.luoyang_luoyang', 759, 762); cap(YAN, 'place.youzhou', 762, 763, nen='Shi Chaoyi\'s flight', nzh='史朝义败退')
gov(YAN, 'gov.mon.absolute', 756, 763, 'true', 'Emperors of a rebel regime built on the Fanyang, Pinglu and Hedong armies', '以范阳、平卢、河东诸军为基础之叛军政权皇帝')
drop(YAN, 'religion', 'rel.zoroastrianism', 'official', 'An Lushan\'s Sogdian background does not make Zoroastrianism a state cult; no evidence (§7.2)')
folk(YAN, 756, 763, primary='true'); lit(YAN, 756, 763)
for r in d.attributes(YAN, 'ethnic_group'):
    if r['value_id'] == 'eth.sogdian':
        r['note_en'] = 'An Lushan was of Sogdian and Göktürk descent; Shi Siming was also of Sogdian descent'; r['note_zh'] = '安禄山为粟特与突厥混血；史思明亦粟特后裔'; d._touch('polity_attributes')
# Qocho
cap(QO, 'place.gaochang', QO0 if SW['D1'] == 'a' else 866, 1209, primary='true', src='enwiki;fuma2014', nen='The winter capital (Idiqut-shahri)', nzh='冬都（亦都护城）')
cap(QO, 'place.beshbalik', QO0 if SW['D1'] == 'a' else 866, 1209, role='secondary', nen='The summer capital', nzh='夏都')
gov(QO, 'gov.mon.absolute', QO0, 1209, 'true', 'Idiquts of the Uyghurs ruling the Turfan oases and Beshbalik', '回鹘亦都护统治吐鲁番诸绿洲与别失八里')
if SW['D1'] == 'b':
    cap(QO, 'place.itinerant', 843, 866, nen='Pang Tegin\'s Uyghurs at Yanqi (Karashahr)', nzh='庞特勤所部驻焉耆')
att(QO, 'religion', 'rel.manichaeism', 'official', QO0, 965, 'false', 'The court religion until the turn to Buddhism (enwiki: official 843–965)', '至改奉佛教以前之宫廷宗教（英文维基：843—965年为官方宗教）', 'probable')
redate(QO, 'religion', 'rel.mahayana_buddhism', 'official', 965, 1209, src='enwiki;britannica', certainty='probable', note_en='The Buddhist kingdom of the Turfan manuscripts and the Bezeklik caves', note_zh='吐鲁番写本与柏孜克里克石窟所见之佛教王国')
# Guiyi
cap(GY, 'place.shazhou', 848, 1036, primary='true')
gov(GY, 'gov.mon.absolute', 848, 1036, 'true', 'Hereditary military governors (jiedushi) under nominal Tang and later suzerainty; the Jinshan kingdom 909–914', '名义上奉中原王朝之世袭节度使；909—914年为金山国')
lit(GY, 848, 1036, nen='Written administration (the Dunhuang documents)', nzh='书面行政（敦煌文书）')
for r in d.attributes(GY, 'religion'):
    if r['value_id'] == 'rel.mahayana_buddhism':
        r['certainty'] = 'probable'; r['note_en'] = 'Rulers\' patronage of the Mogao caves and the Buddhist community of Dunhuang'; r['note_zh'] = '统治者供养莫高窟与敦煌僧团'; d._touch('polity_attributes')
# Ganzhou
cap(GZ, 'place.ganzhou', 894, 1028, primary='true', nen='Lost to the Tanguts in 1028', nzh='1028年陷于党项')
gov(GZ, 'gov.mon.absolute', 894, 1036, 'true', 'Khagans of the Yaglakar line ruling the Ganzhou oasis and its Uyghur tribes', '药罗葛氏可汗统治甘州绿洲及其回鹘部众')
redate(GZ, 'religion', 'rel.manichaeism', 'official', 894, 980, src='enwiki', certainty='probable', note_en='Official until about 980 (enwiki)', note_zh='至约980年为官方宗教（英文维基）')
att(GZ, 'religion', 'rel.mahayana_buddhism', 'official', 980, 1036, 'false', 'Buddhism replaced Manichaeism; monks and nuns served as envoys to Song', '佛教取代摩尼教；僧尼充任使宋使者', 'probable')
# §7.5 primary flags, set explicitly per polity and attribute
PRIM = {(TANG, 'religion'): 'rel.daoism', (WZ, 'religion'): 'rel.mahayana_buddhism', (YAN, 'religion'): 'rel.chinese_folk_religion',
        (TIB, 'religion'): 'rel.bon', (UY, 'religion'): 'rel.manichaeism', (QO, 'religion'): 'rel.mahayana_buddhism', (GZ, 'religion'): 'rel.manichaeism',
        (JP, 'religion'): 'rel.mahayana_buddhism', (NZ, 'religion'): 'rel.mahayana_buddhism', (BAL, 'religion'): 'rel.mahayana_buddhism', (GY, 'religion'): 'rel.mahayana_buddhism',
        (TURK, 'religion'): 'rel.tengrism',
        (TANG, 'language'): 'lang.literary_chinese', (WZ, 'language'): 'lang.literary_chinese', (YAN, 'language'): 'lang.literary_chinese', (BAL, 'language'): 'lang.literary_chinese',
        (JP, 'language'): 'lang.literary_chinese', (NZ, 'language'): 'lang.literary_chinese', (GY, 'language'): 'lang.literary_chinese', (TIB, 'language'): 'lang.old_tibetan',
        (UY, 'language'): 'lang.old_turkic', (TURK, 'language'): 'lang.old_turkic', (QO, 'language'): 'lang.old_uyghur', (GZ, 'language'): 'lang.old_uyghur'}
for (pid, att_), best in PRIM.items():
    first = True
    for r in sorted([r for r in d.attributes(pid, att_) if r['role'] == 'official'], key=lambda r: int(r['start'])):
        want = 'true' if (r['value_id'] == best and first) else 'false'
        if r['value_id'] == best:
            first = False
        if r['is_primary'] != want:
            r['is_primary'] = want; d._touch('polity_attributes')
            d._note('set_attribute', pid, f"{d.label(pid)}: {att_} {r['value_id']}: is_primary -> {want} (§7.5)", 'enwiki')
# present-day codes (§8 v1.30): Cliopatria polygons x Natural Earth 50m (notes/scripts/a4_coverage.py method)
for pid, codes, src in [(TANG, 'CHN;VNM;KGZ', 'cliopatria;naturalearth'), (WZ, 'CHN;VNM;KGZ', 'cliopatria;naturalearth'), (BAL, 'CHN;PRK;RUS', 'cliopatria;naturalearth'),
                        (NZ, 'CHN;VNM', 'cliopatria;naturalearth'), (UY, 'MNG;CHN;RUS', 'cliopatria;naturalearth'), (TURK, 'MNG;CHN;RUS', 'enwiki')]:
    d.set_polity(pid, present_day_codes=codes, source=src)
for pid in (TIB, JP, YAN, QO, GY, GZ):
    d.set_polity(pid, source='enwiki;cliopatria')

# ------------------------------------------------------------------ 6. relations
NOM = ('Nominal submission; own ruler, army and succession (I1 not breached)', '名义臣服；自有君主、军队与继承（未违I1）')
d.add_relation(TURK, ET, 'restoration_of', certainty='probable', source='enwiki', note_en='Ilterish restored the Turkic khaganate of the Ashina after half a century of Tang rule (630–682)', note_zh='颉跌利施于唐统治半世纪（630—682年）后复兴阿史那氏突厥汗国')
d.add_relation(TURK, UY, 'succeeded_by', source='enwiki;britannica', note_en='The Uyghurs, Basmyls and Karluks overthrew the Turks (742–744/745)', note_zh='回纥、拔悉密、葛逻禄推翻突厥（742—744/745年）')
d.add_relation(UY, QO, 'succeeded_by', source='enwiki;britannica', note_en='Uyghur refugees from Mongolia founded the kingdom at Turfan', note_zh='漠北西迁回鹘于吐鲁番建国')
d.add_relation(UY, GZ, 'succeeded_by', source='enwiki', note_en='Uyghur refugees settled in the Hexi corridor founded the kingdom at Ganzhou', note_zh='流寓河西之回鹘于甘州建国')
d.add_relation(YAN, TANG, 'split_from', start=756, source='enwiki;britannica', note_en='An Lushan\'s rebellion against Tang (755)', note_zh='安禄山叛唐（755年）')
for frm, to, s, e, cert, nen, nzh in [
        (NZ, TANG, 738, 750, 'probable', 'Piluoge united the Six Zhao with Tang support and was invested as King of Yunnan (738). ', '皮逻阁借唐之力统一六诏，受册为云南王（738年）。'),
        (NZ, TIB, 752, 794, 'probable', 'Geluofeng accepted a Tibetan title as the tsenpo\'s "younger brother" king (752). ', '阁逻凤受吐蕃封为“赞普钟”（752年）。'),
        (NZ, TANG, 794, 859, 'probable', 'Yimouxun returned to Tang allegiance at Mount Cang (794), until Shilong took the title emperor (859). ', '异牟寻于点苍山会盟复归唐（794年），至世隆称帝（859年）。'),
        (BAL, TANG, 713, 907, 'probable', 'Tang invested the kings as princes, then kings, of Bohai from 713 (Britannica). ', '713年起唐册封渤海王（大英百科）。'),
        (GY, TANG, 851, 907, 'probable', 'Tang named Zhang Yichao jiedushi of the Guiyi Circuit (851); the circuit was isolated by Tibetan and Uyghur lands. ', '唐授张议潮归义军节度使（851年）；归义军为吐蕃、回鹘之地所隔绝。'),
        (GY, GZ, 911, 914, 'probable', 'After the defeat of 911 the Jinshan kingdom accepted the Ganzhou khagan as "father" ("the Khan is the father, the Son of Heaven is the son"). ', '911年败后金山国奉甘州可汗为父（“可汗是父，天子是子”）。')]:
    d.add_relation(frm, to, 'vassal_of', start=s, end=e, certainty=cert, source='enwiki;britannica' if frm == BAL else 'enwiki', note_en=nen + NOM[0], note_zh=nzh + NOM[1])
for r in d.t['relations']:
    if r['from_id'] == QO and r['to_id'] == QK and r['type'] == 'vassal_of' and not r['note_en']:
        r['note_en'] = 'enwiki dates the submission to the Qara Khitai to 1128; 1132 kept with Yelü Dashi\'s westward advance. ' + NOM[0]
        r['note_zh'] = '英文维基作1128年臣属西辽；此从耶律大石西进之1132年。' + NOM[1]; r['certainty'] = 'probable'; d._touch('relations')

# ------------------------------------------------------------------ 7. measures (§7b): one row per graded phase
def M(sid, a, ay, am, asrc, acert, p, py, pm, psrc, pcert, nen, nzh):
    ph = next(x for x in d.t['phases'] if x['phase_id'] == sid)
    assert int(ph['start']) <= int(ay) <= int(ph['end']) and int(ph['start']) <= int(py) <= int(ph['end']), (sid, ay, py)
    d.set_measure(sid, area_kkm2=f'{float(a):g}', area_year=ay, area_method=am, area_source=asrc, area_certainty=acert,
                  population_m=f'{float(p):g}', population_year=py, population_method=pm, population_source=psrc, population_certainty=pcert,
                  note_en=nen, note_zh=nzh, source='cliopatria;enwiki')
CL = 'Cliopatria (gis)'
G = ('gis', 'cliopatria', 'probable')
E_ = ('estimate', 'enwiki', 'disputed')
def rows(pid, spec):
    assert len(PH[pid]) == len(spec), (pid, len(PH[pid]), len(spec))
    for sid, x in zip(PH[pid], spec):
        M(sid, *x)
TP = ('Population estimate (legacy 4 M): no count survives; an order of magnitude for the plateau and the lands it governed (Tuyuhun, and later Hexi and the Tarim oases)', '人口估计（旧值400万）：无户口留存；高原及所辖之地（吐谷浑，后及河西、西域绿洲）之数量级估计')
rows(TIB, [(1894.0, 645, *G, 1.5, 650, *E_, f'{CL}: 641–655 snapshot (legacy 3,500). {TP[0]}.', f'Cliopatria（gis）：641—655年快照（旧值350万）。{TP[1]}。'),
           (3217.6, 680, *G, 2.5, 680, *E_, f'{CL}: 674–691 snapshot, with Tuyuhun and the Tarim garrisons. {TP[0]}.', f'Cliopatria（gis）：674—691年快照，含吐谷浑与安西四镇。{TP[1]}。'),
           (2728.4, 710, *G, 2.5, 720, *E_, f'{CL}: 705–717 snapshot. {TP[0]}.', f'Cliopatria（gis）：705—717年快照。{TP[1]}。'),
           (3856.4, 795, *G, 3.0, 790, *E_, f'{CL}: 793–829 snapshot, with Hexi and Dunhuang (786). {TP[0]}.', f'Cliopatria（gis）：793—829年快照，含河西与敦煌（786年）。{TP[1]}。'),
           (3856.8, 835, *G, 3.0, 820, *E_, f'{CL}: 830–839 snapshot. {TP[0]}.', f'Cliopatria（gis）：830—839年快照。{TP[1]}。')])
T755 = ('the census of 755: 8,914,709 households and 52,919,309 people (enwiki Population history of China); Britannica (Twitchett): the registers of 742 give slightly more than 50 M, with only about 70 percent registered', '天宝十四载（755年）户口：8,914,709户、52,919,309口（英文维基“中国人口史”）；大英百科（杜希德）：742年户籍略逾5000万，仅约七成入籍')
JIMI = ('the 633–681 snapshots (6.1–8.7 M) include loose-rein (jimi) lands of the steppe under native chiefs, which §7b does not count', '633—681年快照（610万—870万）含草原羁縻之地，由本族首领自治，§7b不计')
rows(TANG, [
    (3600, 640, 'derived', 'cliopatria', 'probable', 20.0, 649, 'estimate', 'graff2002', 'disputed',
     f'Area derived: {CL} 630–632 snapshot (3,549) before the steppe was drawn, plus Gaochang (Xizhou, 640); {JIMI[0]}. Population estimate: the registers of 634–643 counted about 2.87 M households and some 12 M people (Graff 2002), far below the actual population after the wars.',
     f'面积推算：Cliopatria 630—632年快照（354.9万），未计草原，加高昌（西州，640年）；{JIMI[1]}。人口估计：634—643年间户籍约287万户、1200万口（Graff 2002），远低于战乱后实际人口。'),
    (4000, 669, 'derived', 'cliopatria', 'disputed', 40.0, 690, 'estimate', 'enwiki', 'disputed',
     f'Area derived: {CL} 682–691 snapshot (3,553) after the steppe was lost, plus the Four Garrisons and Beiting garrisoned from 658; {JIMI[0]}. Population estimate between the registers of the 630s (12 M) and of 705 (37.14 M; modern estimate 48.3 M).',
     f'面积推算：Cliopatria 682—691年快照（355.3万，草原已失），加658年起驻军之安西四镇与北庭；{JIMI[1]}。人口估计介于630年代户籍（1200万）与705年户籍（3714万；今人估计4830万）之间。'),
    (5030, 715, 'derived', 'taagepera1997;cliopatria', 'probable', 52.92, 755, 'census', 'enwiki;britannica', 'probable',
     f'Area: median of Taagepera (5.4 M in 715; the rubric\'s example) and {CL} (4.65 M in 751–754). Population: {T755[0]}.',
     f'面积：Taagepera（715年540万；评分细则示例）与Cliopatria（751—754年465万）之中位数。人口：{T755[1]}。'),
    (4523.1, 755, *G, 52.92, 755, 'census', 'enwiki;britannica', 'probable',
     f'{CL}: 755–756 snapshot; the rebel Yan (P00315) held Hebei and Henan from 756 and is not counted. Population: {T755[0]} (the shared year 755).',
     f'Cliopatria（gis）：755—756年快照；叛燕（P00315）756年起据河北、河南，不计入。人口：{T755[1]}（共享年份755年）。'),
    (3093.5, 800, *G, 50.6, 800, *E_, f'{CL}: 768–829 snapshot (with the autonomous Hebei circuits; Hexi and the west under Tibet). Population: the modern estimate for 800 in enwiki\'s table.',
     'Cliopatria（gis）：768—829年快照（含河朔自治藩镇；河西与西域属吐蕃）。人口：英文维基表中800年之今人估计。'),
    (2907.4, 855, *G, 50.0, 850, *E_, f'{CL}: 850–859 snapshot; the later snapshots (3.0–3.1 M) add Hexi, which the Guiyi Circuit (P00345), a polity of its own, held. Population estimate between the modern figures for 800 (50.6 M) and 900 (39 M).',
     'Cliopatria（gis）：850—859年快照；其后快照（302万—312万）加入河西，而河西为归义军（P00345）所据，另为政权。人口估计介于800年（5060万）与900年（3900万）今人估计之间。'),
    (2907.4, 875, *G, 45.0, 875, *E_, f'{CL}: 850–859 snapshot as the extent at 875; the warlord states (Yan of Lulong 895, Former Jin 896, Qi 901, Wu 902) are polities in the data and are not counted after their starts. Population estimate.',
     'Cliopatria（gis）：以850—859年快照为875年疆域；割据诸政权（卢龙燕895年、前晋896年、岐901年、吴902年）在本库另为政权，自其起始不计入。人口估计。'),
    (1800, 905, *E_, 25.0, 905, *E_, f'Area estimate: {CL}\'s 2.9–3.1 M less Former Jin, Qi, Wu and Yan (Lulong). Population estimate: enwiki\'s 39 M for China in 900, less the separate states.',
     '面积估计：Cliopatria之290万—310万减去前晋、岐、吴、卢龙燕。人口估计：英文维基900年全国3900万，减去割据诸国。')])
rows(WZ, [(4245.6, 700, *G, 37.14, 705, 'census', 'enwiki', 'probable', f'{CL}: "Tang Dynasty" 692–704 snapshot (legacy area S, from the protectorate maps). Population: the register of 705 (Shenlong 1), 6,156,141 households and 37,140,000 people (enwiki Population history of China; modern estimate 48.3 M).',
           'Cliopatria（gis）：“唐”692—704年快照（旧值面积S，出自都护府地图）。人口：神龙元年（705年）户籍，6,156,141户、37,140,000口（英文维基“中国人口史”；今人估计4830万）。')])
KP = ('no Cliopatria polygon; estimate from the Eastern Turkic Khaganate\'s extent (2.7–2.8 M, S95), with the Kyrgyz and Bayirku lands under Qapaghan (legacy 3,500)', 'Cliopatria无多边形；参照东突厥汗国之范围（270万—280万，S95）估计，默啜时加黠戛斯、拔曳固之地（旧值350万）')
KPP = ('Population estimate (legacy 0.5 M): no count survives', '人口估计（旧值50万）：无户口留存')
rows(TURK, [(2800, 710, *E_, 1.0, 710, *E_, f'Area estimate: {KP[0]}. {KPP[0]}.', f'面积估计：{KP[1]}。{KPP[1]}。'),
            (2700, 720, *E_, 1.0, 720, *E_, f'Area estimate: {KP[0]}. {KPP[0]}.', f'面积估计：{KP[1]}。{KPP[1]}。'),
            (2500, 735, *E_, 0.8, 735, *E_, f'Area estimate: {KP[0]}; losses to the rebel tribes from 742. {KPP[0]}.', f'面积估计：{KP[1]}；742年起叛部分去。{KPP[1]}。')])
BP = ('Population estimate (legacy 2.5 M): no count survives', '人口估计（旧值250万）：无户口留存')
rows(BAL, [(125.3, 720, *G, 0.6, 730, *E_, f'{CL}: 705–740 snapshot (legacy 600). {BP[0]}.', f'Cliopatria（gis）：705—740年快照（旧值60万）。{BP[1]}。'),
           (331.8, 760, *G, 1.5, 790, *E_, f'{CL}: 741–824 snapshot. {BP[0]}.', f'Cliopatria（gis）：741—824年快照。{BP[1]}。'),
           (331.8, 800, *G, 1.5, 810, *E_, f'{CL}: 741–824 snapshot. {BP[0]}.', f'Cliopatria（gis）：741—824年快照。{BP[1]}。'),
           (483.5, 830, *G, 2.5, 850, *E_, f'{CL}: 825–849 snapshot, after the conquest of the northern Mohe. {BP[0]}.', f'Cliopatria（gis）：825—849年快照，北部靺鞨已平。{BP[1]}。')])
FA = ('Farris (via Seshat): 5.8–6.4 M c. 730, 4.4–5.6 M c. 950, 5.5–6.3 M in 1150; McEvedy and Jones give 4.0 M for 800', 'Farris（据Seshat）：约730年580万—640万，约950年440万—560万，1150年550万—630万；McEvedy与Jones作800年400万')
J1 = (230.1, 750, *G); J2 = (243.5, 815, *G)
rows(JP, [(*J1, 6.1, 730, 'published', 'farris2006;seshat', 'probable', f'{CL}: "Nara Japan" 710–787 snapshot (legacy 283). Population: {FA[0]}.', f'Cliopatria（gis）：“奈良日本”710—787年快照（旧值28.3万）。人口：{FA[1]}。'),
          (*J2, 5.5, 800, 'estimate', 'farris2006;seshat', 'disputed', f'{CL}: "Heian Japan" 814–1093 snapshot, with the Emishi lands of the north. Population estimate between Farris\'s figures; {FA[0]}.', f'Cliopatria（gis）：“平安日本”814—1093年快照，含北方虾夷之地。人口估计介于Farris诸值之间；{FA[1]}。'),
          (243.5, 900, *G, 5.0, 950, 'published', 'farris2006;seshat', 'probable', f'{CL}: 814–1093 snapshot. Population: {FA[0]}.', f'Cliopatria（gis）：814—1093年快照。人口：{FA[1]}。'),
          (243.5, 1000, *G, 5.0, 1000, 'estimate', 'farris2006;seshat', 'disputed', f'{CL}: 814–1093 snapshot. Population estimate; {FA[0]}.', f'Cliopatria（gis）：814—1093年快照。人口估计；{FA[1]}。'),
          (243.5, 1080, *G, 5.5, 1087, 'estimate', 'farris2006;seshat', 'disputed', f'{CL}: 814–1093 snapshot. Population estimate; {FA[0]}.', f'Cliopatria（gis）：814—1093年快照。人口估计；{FA[1]}。'),
          (243.6, 1120, *G, 5.9, 1150, 'published', 'farris2006;seshat', 'probable', f'{CL}: 1094–1176 snapshot. Population: {FA[0]}.', f'Cliopatria（gis）：1094—1176年快照。人口：{FA[1]}。'),
          (243.6, 1180, *G, 5.9, 1156, 'published', 'farris2006;seshat', 'probable', f'{CL}: 1177–1187 snapshot. Population: Farris\'s 1150 figure (5.5–6.3 M).', 'Cliopatria（gis）：1177—1187年快照。人口：Farris之1150年数值（550万—630万）。')])
NP = ('Population estimate (legacy 1 M): no count survives', '人口估计（旧值100万）：无户口留存')
rows(NZ, [(591.1, 760, *G, 1.5, 770, *E_, f'{CL}: 755–799 snapshot (legacy 750). {NP[0]}.', f'Cliopatria（gis）：755—799年快照（旧值75万）。{NP[1]}。'),
          (792.6, 835, *G, 2.0, 835, *E_, f'{CL}: 830–849 snapshot. {NP[0]}.', f'Cliopatria（gis）：830—849年快照。{NP[1]}。'),
          (678.5, 862, *G, 2.0, 860, *E_, f'{CL}: 860–865 snapshot; the occupation of Annan (862–866) is not counted (§7b D4). {NP[0]}.', f'Cliopatria（gis）：860—865年快照；占领安南（862—866年）不计（§7b D4）。{NP[1]}。')])
UP = ('Population estimate (legacy 2 M): no count survives; the Nine Clans and their subjects', '人口估计（旧值200万）：无户口留存；九姓及其属部')
rows(UY, [(3724.3, 760, *G, 1.0, 760, *E_, f'{CL}: 757–762 snapshot (legacy 3,100). {UP[0]}.', f'Cliopatria（gis）：757—762年快照（旧值310万）。{UP[1]}。'),
          (3893.2, 770, *G, 1.2, 770, *E_, f'{CL}: 763–777 snapshot. {UP[0]}.', f'Cliopatria（gis）：763—777年快照。{UP[1]}。'),
          (3027.9, 800, *G, 1.0, 800, *E_, f'{CL}: 793–839 snapshot. {UP[0]}.', f'Cliopatria（gis）：793—839年快照。{UP[1]}。')])
rows(YAN, [(600, 757, *E_, 17.0, 756, 'derived', 'britannica;enwiki', 'disputed', 'Area estimate: Hebei and most of Henan at the height of the rebellion (756–757); no polygon (legacy 800). Population derived: about a third of the 742 registers (slightly over 50 M) lived on the Great Plain of Hebei and Henan (Britannica).',
            '面积估计：叛乱极盛时（756—757年）据河北及河南大部；无多边形（旧值80万）。人口推算：742年户籍（略逾5000万）约三分之一在河北、河南大平原（大英百科）。')])
QA = ('Qocho Kingdom', '高昌回鹘')
QOP = ('Population estimate (legacy 1 M): no count survives; the Turfan, Beshbalik and Kucha oases', '人口估计（旧值100万）：无户口留存；吐鲁番、别失八里、龟兹诸绿洲')
QO_M = [(653.1, 870, *G, 0.5, 900, *E_, f'{CL}: 860–887 snapshot (legacy 150). {QOP[0]}.', f'Cliopatria（gis）：860—887年快照（旧值15万）。{QOP[1]}。'),
        (653.2, 1050, *G, 0.5, 1050, *E_, f'{CL}: 1040–1125 snapshot. {QOP[0]}.', f'Cliopatria（gis）：1040—1125年快照。{QOP[1]}。'),
        (652.8, 1135, *G, 0.5, 1150, *E_, f'{CL}: 1126–1138 snapshot. {QOP[0]}.', f'Cliopatria（gis）：1126—1138年快照。{QOP[1]}。')]
if SW['D1'] == 'b':
    QO_M.insert(0, (100, 850, *E_, 0.1, 850, *E_, 'Area estimate: the Yanqi (Karashahr) oasis and its pastures; no polygon. Population estimate.', '面积估计：焉耆绿洲及其牧地；无多边形。人口估计。'))
rows(QO, QO_M)
GP = ('no Cliopatria polygon (legacy 50)', 'Cliopatria无多边形（旧值5万）')
rows(GY, [(300, 861, *E_, 0.4, 861, *E_, f'Area estimate: at its height (861) the circuit held about eleven prefectures from Shazhou to Liangzhou; {GP[0]}. Population estimate (legacy 0.4 M).', f'面积估计：极盛时（861年）辖沙州至凉州约十一州；{GP[1]}。人口估计（旧值40万）。'),
          (60, 894, *E_, 0.1, 894, *E_, f'Area estimate: Shazhou and Guazhou; {GP[0]}. Population estimate.', f'面积估计：沙、瓜二州；{GP[1]}。人口估计。'),
          (100, 905, *E_, 0.15, 905, *E_, f'Area estimate: Shazhou and Guazhou with Yizhou and Xizhou (904); {GP[0]}. Population estimate.', f'面积估计：沙、瓜二州加伊、西二州（904年）；{GP[1]}。人口估计。'),
          (60, 950, *E_, 0.15, 950, *E_, f'Area estimate: Shazhou and Guazhou; {GP[0]}. Population estimate.', f'面积估计：沙、瓜二州；{GP[1]}。人口估计。')])
GZP = ('Population estimate (legacy 0.1 M): no count survives', '人口估计（旧值10万）：无户口留存')
rows(GZ, [(233.0, 900, *G, 0.2, 920, *E_, f'{CL}: "Ganzhou Kingdom" 896–910 snapshot (legacy 60). {GZP[0]}.', f'Cliopatria（gis）：“甘州王国”896—910年快照（旧值6万）。{GZP[1]}。'),
          (232.6, 950, *G, 0.2, 950, *E_, f'{CL}: 926–989 snapshot. {GZP[0]}.', f'Cliopatria（gis）：926—989年快照。{GZP[1]}。')])
for pid in ALL:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='every phase now has its own measures row (S72 D9, V27)', source='cliopatria;enwiki')

# ------------------------------------------------------------------ 8. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw)
d.link_event('E00243', TIB, 'party', source='enwiki')       # Tibetan invasion of Tuyuhun (660–663): already linked to Tuyuhun; Tibet is now linked
d.link_event('E00242', TANG, 'party', source='enwiki') if not any(r['event_id'] == 'E00242' and r['polity_id'] == TANG for r in d.t['event_polities']) else None
# Tang and Wu Zhou
ev('Abdication of Yang You', '隋唐禅代', 'evt.succession', 618, 618, [(TANG, 'party', 'start'), (SUI, 'party')], 'Yang You, Li Yuan\'s puppet at Chang\'an, yielded the throne to him; Li Yuan proclaimed the Tang dynasty (18 June 618).', '长安之杨侑禅位于李渊；李渊建唐（618年6月18日）。', src='enwiki;britannica')
ev('Xuanwu Gate Incident', '玄武门之变', 'evt.coup', 626, 626, [(TANG, 'party')], 'Li Shimin killed his brothers Li Jiancheng and Li Yuanji at the palace gate; Gaozu made him heir and abdicated to him.', '李世民于宫门杀兄建成、弟元吉；高祖立其为太子并传位。')
ev('Tang campaigns against the Western Turks', '唐灭西突厥之战', 'evt.invasion', 640, 657, [(TANG, 'party')], 'From the conquest of Gaochang to Su Dingfang\'s victory over Ashina Helu on the Irtysh (657), Tang brought the Western Turkic tribes under protectorates.', '自灭高昌至苏定方于伊丽水大破阿史那贺鲁（657年），唐以都护府羁縻西突厥诸部。')
ev('Battle of Dafei River', '大非川之战', 'evt.battle', 670, 670, [(TANG, 'party'), (TIB, 'party')], 'Gar Trinring Tsendro destroyed Xue Rengui\'s army sent to restore Tuyuhun; Tang abandoned the Four Garrisons (670).', '论钦陵大败薛仁贵所率复吐谷浑之军；唐罢安西四镇（670年）。')
ev('Proclamation of Wu Zhou', '武周革命', 'evt.succession', 690, 690, [(TANG, 'party', 'end'), (WZ, 'party', 'start')], 'Empress Dowager Wu set Ruizong aside and took the throne as emperor of a new Zhou dynasty (16 October 690).', '武太后废睿宗，自立为帝，国号周（690年10月16日）。', src='enwiki;britannica')
ev('Shenlong Coup', '神龙政变', 'evt.restoration', 705, 705, [(WZ, 'party', 'end'), (TANG, 'party', 'start')], 'Zhang Jianzhi and the guards killed the Zhang brothers and made the ailing Wu Zetian yield the throne to Zhongzong, who restored the Tang (20 February 705).', '张柬之等率禁军诛二张，逼病中之武则天传位中宗，复国号唐（705年2月20日）。', src='enwiki;britannica')
ev('Tanglong coup', '唐隆政变', 'evt.coup', 710, 710, [(TANG, 'party')], 'Li Longji and Princess Taiping killed Empress Wei and restored Ruizong.', '李隆基与太平公主诛韦后，拥睿宗复位。')
ev('Battle of Talas', '怛罗斯之战', 'evt.battle', 751, 751, [(TANG, 'party'), (ABB, 'party')], 'An Abbasid army defeated Gao Xianzhi\'s Tang force on the Talas River (Britannica).', '阿拔斯军于怛罗斯河击败高仙芝所率唐军（大英百科）。', src='britannica;enwiki')
ev('Nanzhao–Tang wars of the Xi\'er River', '天宝战争', 'evt.war', 751, 754, [(TANG, 'party'), (NZ, 'party')], 'Two Tang armies sent against Nanzhao were destroyed near Lake Er (751, 754); Britannica: an army of 50,000 almost wholly lost.', '唐两次征南诏，均于洱海附近覆没（751、754年）；大英百科：五万之师几乎全军覆没。', src='britannica;enwiki')
ev('An Lushan Rebellion', '安史之乱', 'evt.revolt', 755, 763, [(TANG, 'party', 'phase'), (YAN, 'party'), (UY, 'party')], 'An Lushan rose at Fanyang (16 December 755), took Luoyang and Chang\'an; with Uyghur help Tang retook the capitals (757) and destroyed the rebels (763).', '安禄山于范阳起兵（755年12月16日），陷洛阳、长安；唐借回纥兵收复两京（757年），763年平叛。', src='enwiki;britannica')
ev('Proclamation of the Yan dynasty', '安禄山称帝', 'evt.succession', 756, 756, [(YAN, 'party', 'start')], 'An Lushan proclaimed himself Emperor of Great Yan at Luoyang (5 February 756).', '安禄山于洛阳称大燕皇帝（756年2月5日）。')
ev('Death of Shi Chaoyi', '史朝义败亡', 'evt.civil_war', 763, 763, [(YAN, 'party', 'end'), (TANG, 'party', 'phase')], 'Defeated in Henan (762) and abandoned by his generals, Shi Chaoyi hanged himself in flight; the rebellion ended (17 February 763).', '史朝义于河南兵败（762年），部将纷降，逃亡中自缢；叛乱平定（763年2月17日）。', src='enwiki;britannica')
ev('Tibetan occupation of Chang\'an', '吐蕃陷长安', 'evt.invasion', 763, 763, [(TIB, 'party'), (TANG, 'affected')], 'A Tibetan army took Chang\'an for about two weeks and enthroned a puppet emperor before withdrawing.', '吐蕃军攻陷长安约两周，立傀儡皇帝而去。')
ev('Two-tax system', '两税法', 'evt.reform', 780, 780, [(TANG, 'party')], 'Yang Yan replaced the equal-field taxes with summer and autumn taxes on land and property.', '杨炎以夏秋两季按资产与田亩征税，取代租庸调。')
ev('Jingyuan mutiny', '泾原兵变', 'evt.revolt', 783, 784, [(TANG, 'party')], 'Mutinous troops took Chang\'an and proclaimed Zhu Ci emperor; Dezong fled to Fengtian until Li Sheng retook the city.', '叛军据长安，拥朱泚称帝；德宗奔奉天，至李晟收复京师。')
ev('Huaixi campaign', '平淮西之战', 'evt.civil_war', 815, 817, [(TANG, 'party')], 'Xianzong\'s armies destroyed the rebel Huaixi circuit; Li Su took Caizhou in a night march through snow (817).', '宪宗出兵平淮西；李愬雪夜入蔡州（817年）。')
ev('Changqing Treaty', '长庆会盟', 'evt.treaty', 821, 823, [(TANG, 'party'), (TIB, 'party')], 'Tang and Tibet swore a peace fixing their frontier; the bilingual treaty pillar stands at Lhasa (823).', '唐与吐蕃会盟定界；拉萨立汉藏双语会盟碑（823年）。')
ev('Ganlu Incident', '甘露之变', 'evt.coup', 835, 835, [(TANG, 'party', 'phase')], 'Emperor Wenzong\'s plot to massacre the eunuchs failed; the eunuchs killed the chief ministers and controlled the court.', '文宗谋诛宦官失败；宦官屠杀宰相，控制朝廷。')
ev('Huichang persecution of Buddhism', '会昌灭佛', 'evt.religious', 842, 846, [(TANG, 'party')], 'Emperor Wuzong closed more than 4,600 monasteries and laicised some 260,000 monks and nuns (845).', '武宗毁寺四千六百余所，勒令僧尼还俗约二十六万人（845年）。')
ev('Huang Chao Rebellion', '黄巢之乱', 'evt.revolt', 875, 884, [(TANG, 'party', 'phase')], 'Wang Xianzhi and Huang Chao rose in the north-east; Huang Chao sacked Guangzhou (879) and took Chang\'an (880), where he ruled as emperor of Qi until Li Keyong drove him out (883).', '王仙芝、黄巢起于山东；黄巢破广州（879年），陷长安（880年）称大齐皇帝，至李克用逐之（883年）。', src='enwiki;britannica')
ev('Murder of Emperor Zhaozong', '昭宗遇弑', 'evt.assassination', 904, 904, [(TANG, 'party')], 'Zhu Quanzhong moved the court to Luoyang and had Zhaozong killed (22 September 904), enthroning his young son.', '朱全忠挟朝廷迁洛阳，弑昭宗（904年9月22日），立其幼子。')
ev('Abdication of Emperor Ai', '唐梁禅代', 'evt.succession', 907, 907, [(TANG, 'party', 'end'), (LIANG_L, 'party', 'start')], 'Emperor Ai yielded the throne to Zhu Wen, who founded Liang (12 May 907).', '哀帝禅位于朱温，朱温建梁（907年5月12日）。', src='enwiki;britannica')
# Tibetan Empire
ev('Marriage of Princess Wencheng', '文成公主入藏', 'evt.treaty', 641, 641, [(TIB, 'party'), (TANG, 'party')], 'Taizong gave Princess Wencheng in marriage to Songtsen Gampo after Tibetan raids on the frontier.', '吐蕃犯边后，太宗以文成公主嫁松赞干布。')
ev('Tibetan conquest of Zhangzhung', '吐蕃灭象雄', 'evt.annexation', 644, 645, [(TIB, 'party')], 'Songtsen Gampo overran the western kingdom of Zhangzhung and killed its king Ligmigya.', '松赞干布攻灭西部象雄国，杀其王李迷夏。')
ev('Fall of the Gar clan', '噶尔家族覆灭', 'evt.coup', 698, 699, [(TIB, 'party', 'phase')], 'Tridu Songtsen turned on the Gar; Gar Trinring Tsendro killed himself and his brother and son fled to Tang (699).', '赤都松赞讨噶尔氏；论钦陵自尽，其弟赞婆与子论弓仁奔唐（699年）。')
ev('Founding of Samye', '桑耶寺建成', 'evt.religious', 779, 779, [(TIB, 'party')], 'Trisong Detsen founded Samye, the first Buddhist monastery of Tibet, and declared Buddhism the state religion.', '赤松德赞建桑耶寺，为吐蕃首座佛寺，并定佛教为国教。')
ev('Tibetan capture of Dunhuang', '吐蕃取沙州', 'evt.siege', 786, 786, [(TIB, 'party')], 'After a long siege Dunhuang surrendered, completing the Tibetan conquest of Hexi.', '沙州经长期围困后降，吐蕃尽取河西。')
ev('Assassination of Langdarma', '朗达玛遇刺', 'evt.assassination', 842, 842, [(TIB, 'party', 'end')], 'Langdarma was killed by the monk Lhalung Palgyi Dorje; his heirs Ösung and Yumtän divided the empire.', '朗达玛为僧人拉隆·贝吉多吉所刺；其嗣维松、云丹分立，吐蕃瓦解。')
# Second Turkic Khaganate
ev('Ilterish\'s rising', '颉跌利施起兵', 'evt.revolt', 682, 682, [(TURK, 'party', 'start'), (TANG, 'affected')], 'Qutlugh, a descendant of the Ashina khagans, rose in the Yin Mountains with Tonyukuk and proclaimed himself Ilterish Qaghan.', '阿史那氏后裔骨咄禄与暾欲谷于阴山起兵，自称颉跌利施可汗。')
ev('Battle of Bolchu', '博勒楚河之战', 'evt.battle', 711, 711, [(TURK, 'party')], 'Tonyukuk crossed the Altai and destroyed the Türgesh army in Dzungaria.', '暾欲谷越阿尔泰山，于准噶尔大破突骑施军。')
ev('Kül Tegin\'s coup', '阙特勤政变', 'evt.coup', 716, 716, [(TURK, 'party')], 'After Qapaghan\'s death Kül Tegin killed Inel Qaghan and his supporters and raised his brother Bilge to the throne.', '默啜死后，阙特勤杀小可汗及其党，立其兄毗伽为可汗。')
ev('Fall of the Second Turkic Khaganate', '后突厥覆亡', 'evt.revolt', 742, TURK1, [(TURK, 'party', 'end'), (UY, 'party', 'start')], 'The Basmyls, Uyghurs and Karluks rose (742); the Uyghur Qutlugh Bilge Köl killed Özmiş Qaghan and founded his own khaganate (744)' + ('; Kulun Beg was beheaded in 745.' if SW['D2'] == 'a' else '.'), '拔悉密、回纥、葛逻禄起兵（742年）；回纥骨力裴罗杀乌苏米施可汗，自立为可汗（744年）' + ('；白眉可汗745年被斩。' if SW['D2'] == 'a' else '。'), src='enwiki;britannica')
# Balhae
ev('Battle of Tianmenling', '天门岭之战', 'evt.battle', 698, 698, [(BAL, 'party', 'start'), (TANG, 'party')], 'Dae Joyeong defeated the Wu Zhou general Li Kaigu at Tianmenling and founded the state of Zhen at Mount Dongmo.', '大祚荣于天门岭击败武周将领李楷固，于东牟山建震国。', src='enwiki;britannica')
ev('Balhae attack on Dengzhou', '渤海攻登州', 'evt.invasion', 732, 733, [(BAL, 'party'), (TANG, 'party')], 'King Mu\'s fleet raided the Tang port of Dengzhou in Shandong; Tang and Silla counter-attacked.', '武王遣水军袭唐登州；唐与新罗反击。')
ev('Khitan conquest of Balhae', '契丹灭渤海', 'evt.invasion', 925, 926, [(BAL, 'party', 'end'), (LIAO, 'party')], 'Abaoji\'s Khitan army took the Upper Capital and Dae Inseon surrendered (926; Britannica).', '阿保机率契丹军攻克上京，大諲譔出降（926年；大英百科）。', src='britannica;enwiki')
# Japan
ev('Fujiwara no Hirotsugu\'s rebellion', '藤原广嗣之乱', 'evt.revolt', 740, 740, [(JP, 'party')], 'Hirotsugu rose in Kyūshū against the influence of Kibi no Makibi and Genbō and was defeated.', '藤原广嗣于九州起兵反对吉备真备、玄昉，兵败。')
ev('Consecration of the Great Buddha of Tōdai-ji', '东大寺大佛开眼', 'evt.religious', 752, 752, [(JP, 'party')], 'Emperor Shōmu\'s colossal bronze Buddha, the centre of the provincial temple system, was consecrated.', '圣武天皇所铸巨型铜佛开眼，为国分寺体系之中心。')
ev('Fujiwara no Nakamaro\'s rebellion', '藤原仲麻吕之乱', 'evt.revolt', 764, 764, [(JP, 'party')], 'Nakamaro rose against the retired Empress Kōken and the monk Dōkyō and was killed; Junnin was deposed.', '藤原仲麻吕起兵反对孝谦上皇与道镜，败死；淳仁天皇被废。')
ev('Kusuko Incident', '药子之变', 'evt.coup', 810, 810, [(JP, 'party')], 'Retired Emperor Heizei\'s attempt to return the capital to Nara failed; Saga secured the throne.', '平城上皇谋还都平城京失败；嵯峨天皇巩固皇位。')
ev('Ōtenmon Incident', '应天门之变', 'evt.coup', 866, 866, [(JP, 'party')], 'After the palace gate burned, Fujiwara no Yoshifusa ruined the Tomo clan and was formally named sesshō.', '应天门火后，藤原良房借机打击伴氏，正式受命摄政。')
ev('Taira no Masakado\'s rebellion', '平将门之乱', 'evt.revolt', 939, 940, [(JP, 'party')], 'Masakado seized the Kantō provinces and styled himself the "new emperor" until he was killed.', '平将门据关东诸国，自称“新皇”，后被诛。')
ev('Anna Incident', '安和之变', 'evt.coup', 969, 969, [(JP, 'party')], 'Minamoto no Takaakira was exiled; the Fujiwara regency was thereafter held without a break.', '源高明被贬；此后藤原氏摄关相继不绝。')
ev('Former Nine Years\' War', '前九年之役', 'evt.war', 1051, 1062, [(JP, 'party')], 'Minamoto no Yoriyoshi and Yoshiie defeated the Abe clan of Mutsu.', '源赖义、义家父子平定陆奥安倍氏。')
ev('Later Three Years\' War', '后三年之役', 'evt.war', 1083, 1087, [(JP, 'party')], 'Minamoto no Yoshiie intervened in the Kiyohara succession in Dewa.', '源义家介入出羽清原氏内争。')
ev('Hōgen Rebellion', '保元之乱', 'evt.civil_war', 1156, 1156, [(JP, 'party', 'phase')], 'On Toba\'s death, Sutoku and Go-Shirakawa fought for the court with Taira and Minamoto warriors; Go-Shirakawa won.', '鸟羽死后，崇德与后白河借平氏、源氏武士争夺朝政，后白河胜。')
ev('Heiji Rebellion', '平治之乱', 'evt.civil_war', 1159, 1160, [(JP, 'party')], 'Taira no Kiyomori defeated Minamoto no Yoshitomo and became the leading power at court.', '平清盛击败源义朝，执掌朝政。')
ev('Genpei War', '源平合战', 'evt.civil_war', 1180, 1185, [(JP, 'party', 'end'), (KAM, 'party')], 'The Minamoto under Yoritomo destroyed the Taira, ending at Dan-no-ura (1185); Yoritomo\'s regime at Kamakura took over government.', '源赖朝所率源氏灭平氏，终于坛之浦之战（1185年）；镰仓政权接管政务。', src='enwiki;britannica')
# Nanzhao
ev('Unification of the Six Zhao', '南诏统一六诏', 'evt.unification', 738, 738, [(NZ, 'party', 'start')], 'Piluoge of Mengshe absorbed the other five zhao with Tang support and was invested as King of Yunnan (Britannica dates the unification to 729).', '蒙舍诏皮逻阁借唐之力兼并五诏，受册为云南王（大英百科作729年）。', src='enwiki;britannica')
ev('Covenant of Mount Cang', '点苍山会盟', 'evt.treaty', 794, 794, [(NZ, 'party'), (TANG, 'party'), (TIB, 'affected')], 'Yimouxun swore allegiance to Tang before the Tang envoy Cui Zuoshi and attacked the Tibetans at the Iron Bridge.', '异牟寻与唐使崔佐时盟于点苍山，归唐，并袭破吐蕃于铁桥。')
ev('Nanzhao invasion of Pyu', '南诏破骠国', 'evt.invasion', 832, 832, [(NZ, 'party')], 'Nanzhao armies sacked the Pyu city of Halin and carried off thousands of captives (Britannica: war deep into Myanmar in 832).', '南诏军破骠国汉林城，掳众数千（大英百科：832年深入缅甸）。', src='britannica;enwiki')
ev('Nanzhao invasion of Annan', '南诏攻安南', 'evt.invasion', 862, 866, [(NZ, 'party'), (TANG, 'affected')], 'Nanzhao took the Tang protectorate of Annan (863) until Gao Pian drove it out (866).', '南诏陷唐安南都护府（863年），至高骈逐之（866年）。', src='britannica;enwiki')
ev('Zheng Maisi\'s usurpation', '郑买嗣篡位', 'evt.coup', 902, 902, [(NZ, 'party', 'end'), (DCH, 'party', 'start')], 'The chief minister Zheng Maisi killed the infant king and some 800 of the royal clan and founded Da Changhe.', '清平官郑买嗣弑幼主，屠王族八百余人，建大长和国。', src='enwiki;britannica')
# Uyghur Khaganate
ev('Uyghur recapture of the Tang capitals', '回纥助唐收复两京', 'evt.battle', 757, 757, [(UY, 'party'), (TANG, 'party'), (YAN, 'party')], 'Uyghur cavalry helped Guo Ziyi retake Chang\'an and Luoyang from the rebels.', '回纥骑兵助郭子仪自叛军手中收复长安、洛阳。')
ev('Bögü\'s conversion to Manichaeism', '牟羽可汗皈依摩尼教', 'evt.conversion', 762, 763, [(UY, 'party')], 'Campaigning at Luoyang, Bögü met Manichaean priests and made their faith the religion of the khaganate.', '牟羽可汗征洛阳时遇摩尼教士，以其教为国教。', src='enwiki;britannica')
ev('Tun Bagha Tarkhan\'s coup', '顿莫贺达干政变', 'evt.coup', 779, 780, [(UY, 'party')], 'Opposing Bögü\'s plan to invade Tang, the chief minister killed him and some 2,000 of his family and Sogdian advisers.', '宰相顿莫贺达干反对牟羽侵唐之谋，杀之及其族人、粟特谋臣约二千人。')
ev('Kyrgyz sack of Ordu-Baliq', '黠戛斯破回鹘', 'evt.invasion', 840, 840, [(UY, 'party', 'end')], 'Amid famine and civil war the Yenisei Kyrgyz took and burned the Uyghur capital; the Uyghurs scattered to Gansu, Turfan and the Tang frontier (Britannica).', '饥荒与内乱之际，叶尼塞黠戛斯攻陷并焚毁回鹘都城；回鹘部众散往甘肃、吐鲁番与唐边（大英百科）。', src='britannica;enwiki')
# Qocho, Guiyi, Ganzhou
ev('Pugu Jun\'s capture of Xizhou', '仆固俊取西州', 'evt.invasion', 866, 866, [(QO, 'party', 'start' if SW['D1'] == 'a' else ''), (GY, 'affected')], 'Pugu Jun took Xizhou (Qocho), Beiting and Luntai, which the Guiyi Circuit had just won from the Tibetans, and proclaimed himself khan (Fu Ma 2014).', '仆固俊攻取归义军新自吐蕃夺得之西州、北庭、轮台，自称可汗（付马2014）。', src='enwiki;fuma2014')
ev('Qocho\'s submission to the Qara Khitai', '高昌回鹘臣属西辽', 'evt.treaty', 1130, 1132, [(QO, 'party'), (QK, 'party')], 'Yelü Dashi\'s Khitan, moving west, received the idiqut\'s submission; Qocho paid tribute through a Gurkhan\'s resident.', '耶律大石率契丹西进，亦都护归附；高昌回鹘经西辽监国纳贡。')
ev('Barchuq\'s submission to Genghis Khan', '巴而术归附成吉思汗', 'evt.treaty', 1209, 1209, [(QO, 'party', 'end')], 'The idiqut Barchuq killed the Gurkhan\'s resident Shaukam and offered his kingdom to Genghis Khan.', '亦都护巴而术杀西辽监国少监，举国归附成吉思汗。', src='enwiki;britannica')
ev('Zhang Yichao\'s uprising', '张议潮起义', 'evt.revolt', 848, 848, [(GY, 'party', 'start')], 'Zhang Yichao expelled the Tibetan garrison from Shazhou and sent envoys to Chang\'an.', '张议潮逐吐蕃守将据沙州，遣使入朝。')
ev('Jinshan kingdom', '西汉金山国', 'evt.independence', 909, 914, [(GY, 'party')], 'Zhang Chengfeng proclaimed the Western Han Jinshan kingdom with himself as "white-robed Son of Heaven"; after defeat by Ganzhou (911) it became the Dunhuang kingdom, abolished by Cao Yijin (914).', '张承奉建西汉金山国，自称白衣天子；911年败于甘州后改称敦煌国，914年为曹议金所废。')
ev('Ganzhou–Jinshan war', '甘州回鹘攻金山国', 'evt.war', 910, 911, [(GZ, 'party'), (GY, 'party')], 'The Ganzhou Uyghurs defeated the Jinshan kingdom and forced it into an alliance as the lesser partner.', '甘州回鹘大败金山国，迫其为附庸盟国。')
ev('Uyghur seizure of Ganzhou', '回鹘据甘州', 'evt.independence', 894, 894, [(GZ, 'party', 'start')], 'Uyghurs settled in the Hexi corridor took Ganzhou from the Guiyi Circuit\'s control and made it their royal seat.', '流寓河西之回鹘夺取归义军所失之甘州，立为王庭。')
ev('Tangut conquest of Ganzhou', '党项取甘州', 'evt.invasion', 1028, 1028, [(GZ, 'party')], 'Li Yuanhao took Ganzhou; the khagan died and his successor Baoguo fled.', '李元昊攻取甘州；可汗卒，继立之宝国可汗出奔。')
ev('Tangut conquest of Hexi', '党项尽取河西', 'evt.annexation', 1036, 1036, [(GZ, 'party', 'end'), (GY, 'party', 'end')], 'The Tanguts took Guazhou, Shazhou and Suzhou, ending the Guiyi Circuit and the Ganzhou Uyghur kingdom.', '党项取瓜、沙、肃三州，归义军与甘州回鹘俱亡。')

# ------------------------------------------------------------------ 9. flags (§7c): none attested -> placeholder
# ------------------------------------------------------------------ 10. Cliopatria crosswalk (§2a)
XW = [(TIB, 'Tibetan Empire', 'Q2431480', 'same', 'Snapshots 623–849 (runs to 849, past the 842 end)', '快照为623—849年（延至842年以后）'),
      (TANG, 'Tang Dynasty', 'Q9683', 'same', 'Snapshots 623–910; they include Wu Zhou (690–705) and, in 633–681, loose-rein lands not counted under §7b', '快照为623—910年；含武周（690—705年），633—681年含§7b不计之羁縻之地'),
      (WZ, 'Tang Dynasty', 'Q9683', 'part', 'Cliopatria draws Wu Zhou inside its Tang entity (690–705)', 'Cliopatria将武周绘入其唐实体（690—705年）'),
      (BAL, 'Balhae', 'Q28322', 'same', 'Snapshots 705–925', '快照为705—925年'),
      (JP, 'Nara Japan', 'Q189178', 'contains', 'Cliopatria splits the period: Nara Japan 710–792', 'Cliopatria分期：奈良日本710—792年'),
      (JP, 'Heian Japan', 'Q193292', 'contains', 'Heian Japan 793–1187', '平安日本793—1187年'),
      (NZ, 'Nanzhao', 'Q1045322', 'same', 'Snapshots 741–910 (runs past the 902 end)', '快照为741—910年（延至902年以后）'),
      (UY, 'Uyghur Khaganate', 'Q831218', 'same', 'Snapshots 750–849 (starts after 744, runs past 840)', '快照为750—849年（始于744年之后，延至840年以后）'),
      (QO, 'Qocho Kingdom', 'Q2662180', 'same', 'Snapshots 860–1138 (Cliopatria starts it at 860, this database at ' + str(QO0) + ')', '快照为860—1138年（Cliopatria以860年为始，本库以' + str(QO0) + '年为始）'),
      (GZ, 'Ganzhou Kingdom', 'Q1000124', 'same', 'Snapshots 860–1039 (Cliopatria starts it at 860, this database at 894)', '快照为860—1039年（Cliopatria以860年为始，本库以894年为始）')]
for pid, name, qid, rel, nen, nzh in XW:
    d.set_crosswalk(pid, name, relation=rel, wikidata=qid, note_en=nen, note_zh=nzh, source='cliopatria')

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1; anchors compared: #1 Western Han (P00124-02), #2 Tang (P00266-05, kept as fixed),
#     #3 Northern Song (P00426-02), #5 Kamakura (P00544-02), #6 Western Qin (P00188-04), #12 Rouran (P00201-02); S90a Military yardstick)
LE, LZH = 'Limited evidence; ', '证据有限；'
def G(g, en, zh):
    return (g, en, zh)
def C_LE(en='ordinary for its region.', zh='本地区一般水平。'):
    return G('C', LE + en, LZH + zh)
ORD = G('C', 'Ordinary for its time.', '当时一般水平。')
STD = G('C', 'The standard technology of the region.', '本地区通行之技术。')
STDS = G('C', 'The standard technology of steppe peoples in its time.', '使用当时草原民族通行技术。')
RAT = {}
RAT[TIB] = [
    dict(econ=G('C', 'Barley farming and herding in the Yarlung valley, with tribute from the conquered clans.', '雅砻河谷农牧并举，兼收被征服部族之贡赋。'),
         mil=G('B', 'United the plateau, conquered Zhangzhung (644) and forced a marriage alliance on Tang.', '统一高原，灭象雄（644年），迫唐和亲。'),
         cult=G('B', 'The Tibetan script was created and Buddhism arrived with the Nepalese and Chinese princesses.', '创制藏文；尼泊尔、唐朝公主带入佛教。'), tech=STD,
         gov=G('B', 'Songtsen\'s laws and the division of the realm into military-administrative districts.', '松赞干布立法，划分军政区域。'), soc=C_LE()),
    dict(econ=ORD, mil=G('A', 'Took Tuyuhun (663) and the Tarim garrisons (670), routing Tang at Dafei River.', '取吐谷浑（663年）与安西四镇（670年），大非川大败唐军。'),
         cult=C_LE(), tech=STD, gov=G('B', 'Gar Tongtsen\'s tax reform (653), census (654) and law code (655).', '禄东赞改税制（653年）、清点户口（654年）、立法典（655年）。'), soc=C_LE()),
    dict(econ=ORD, mil=G('B', 'Decades of war with Tang over the Tarim and Hexi with mixed results.', '与唐争夺西域、河西数十年，互有胜负。'),
         cult=C_LE(), tech=STD, gov=G('C', 'Regency for an infant tsenpo after the Gar were destroyed.', '诛噶尔氏后幼主即位，太后摄政。'), soc=C_LE()),
    dict(econ=G('B', 'Controlled the Silk Road through Hexi and the Tarim; tribute and plunder from Tang.', '据河西、西域控制丝路；得唐之贡赋与掳掠。'),
         mil=G('A', 'Took Chang\'an (763), Hexi and Dunhuang (786) and Beshbalik (790).', '攻入长安（763年），取河西、敦煌（786年）及北庭（790年）。'),
         cult=G('A', 'Samye (779), state Buddhism and the great translation project that shaped Tibetan civilisation.', '建桑耶寺（779年），立佛教为国教，大规模译经奠定藏文明。'), tech=STD,
         gov=G('B', 'A council of great ministers governed an empire of many peoples, including Chinese Dunhuang.', '大论议事，统治含汉人敦煌在内之多民族帝国。'), soc=C_LE()),
    dict(econ=G('B', 'Kept the Silk Road lands until the 840s.', '保有丝路诸地至840年代。'), mil=G('B', 'Held its frontiers; peace with Tang by the Changqing Treaty (821–823).', '守住疆界；长庆会盟（821—823年）与唐议和。'),
         cult=G('B', 'The Mahāvyutpatti (814) standardised Buddhist translation.', '《翻译名义大集》（814年）规范译经。'), tech=STD,
         gov=G('C', 'Ralpacan murdered (838); Langdarma\'s rule ended in assassination and division.', '赤祖德赞遇弑（838年）；朗达玛遇刺，国家分裂。'), soc=G('C', 'Heavy levies for monasteries; Langdarma\'s persecution.', '为寺院重敛；朗达玛灭佛。'))]
RAT[TANG] = [
    dict(econ=G('B', 'Recovery after the Sui wars under the equal-field system and light taxes.', '隋末战乱后以均田、轻税恢复经济。'),
         mil=G('A', 'Destroyed the Eastern Turks (630), took Tuyuhun (635) and Gaochang (640).', '灭东突厥（630年），取吐谷浑（635年）、高昌（640年）。'),
         cult=G('A', 'Xuanzang\'s journey and translations; the official histories of the earlier dynasties (636).', '玄奘西行与译经；修前代诸史（636年）。'), tech=G('B', 'Inherited Sui engineering; the Grand Canal kept in use.', '承隋之工程技术；大运河持续使用。'),
         gov=G('A', 'The Reign of Zhenguan: three departments and six ministries, the Tang Code, remonstrance by Wei Zheng.', '贞观之治：三省六部、唐律、魏征直谏。'), soc=G('B', 'Light taxes and order, but a registered population of only 12 M after the wars.', '赋轻政清，然战后编户仅约一千二百万。')),
    dict(econ=G('A', 'Prosperity and Silk Road trade under the protectorates; Chang\'an a world city.', '都护府保障丝路贸易，经济繁荣；长安为世界都会。'),
         mil=G('A', 'Conquered the Western Turks (657), Baekje (660) and Goguryeo (668).', '平西突厥（657年）、百济（660年）、高句丽（668年）。'),
         cult=G('A', 'Annotated Tang Code and Correct Meaning of the Five Classics (653); Longmen\'s great Buddha (675).', '《唐律疏议》与《五经正义》（653年）；龙门奉先寺大佛（675年）。'), tech=G('B', 'Advanced silk, ceramics and astronomy (Li Chunfeng\'s calendar).', '丝织、陶瓷与天文（李淳风历法）发达。'),
         gov=G('A', 'The Tang institutions at their full extent; Empress Wu widened the examinations.', '唐制臻于完备；武后扩大科举。'), soc=G('B', 'Growing registers and stable food supply; purges at court.', '编户增长，粮食稳定；宫廷清洗不断。')),
    dict(econ=G('A', 'Equal-field taxation and the Grand Canal fed a huge surplus; Chang\'an and Guangzhou were hubs of Silk Road and maritime trade.', '均田租庸调与大运河支撑巨大剩余；长安、广州为丝路与海上贸易枢纽。'),
         mil=G('A', 'Protectorates in the Tarim Basin and beyond the Pamirs until Talas (751).', '安西、北庭都护府越葱岭，直至怛罗斯之战（751年）。'),
         cult=G('S', 'Tang law, script, Buddhism and poetry were adopted wholesale by Japan, Silla and Bohai.', '唐律、文字、佛教与诗歌为日本、新罗、渤海全面吸收。'),
         tech=G('B', 'Advanced porcelain and silk; woodblock printing emerging, its decisive spread came later.', '瓷器与丝织发达；雕版印刷兴起，广泛普及在后。'),
         gov=G('A', 'Three Departments and Six Ministries, examination recruitment, the Tang Code; copied by Japan (Taihō Code).', '三省六部、科举取士、《唐律疏议》；日本《大宝律令》仿之。'),
         soc=G('A', 'Ever-normal and charity granaries, examinations open to commoners, a large registered peasantry.', '常平仓、义仓赈济，科举向平民开放，编户齐民规模庞大。')),
    dict(econ=G('D', 'Hebei and Henan devastated; both capitals sacked.', '河北、河南残破；两京遭劫。'), mil=G('C', 'Lost both capitals; recovered them only with Uyghur cavalry.', '两京失守；赖回纥骑兵方得收复。'),
         cult=G('B', 'Du Fu and Wang Wei wrote through the war.', '杜甫、王维于战乱中创作。'), tech=STD,
         gov=G('C', 'The court fled to Sichuan; Suzong ruled from Lingwu and Fengxiang.', '朝廷奔蜀；肃宗于灵武、凤翔理政。'), soc=G('D', 'Massacres, famine and flight; the registers fell by two-thirds.', '屠戮、饥荒、流亡；户籍减少约三分之二。')),
    dict(econ=G('B', 'The two-tax system (780), Liu Yan\'s salt monopoly and the growing south.', '两税法（780年）、刘晏盐法与江南发展。'),
         mil=G('C', 'Lost the west to Tibet; Hebei autonomous; Huaixi retaken (817).', '西域、河西失于吐蕃；河朔自治；收复淮西（817年）。'),
         cult=G('A', 'Han Yu\'s guwen movement, Bai Juyi and Liu Zongyuan.', '韩愈古文运动、白居易、柳宗元。'), tech=G('B', 'Tea culture (Lu Yu\'s Classic of Tea) and early printing.', '茶文化（陆羽《茶经》）与早期印刷。'),
         gov=G('C', 'Autonomous jiedushi and eunuch-commanded armies; Xianzong\'s restoration (805–820).', '藩镇自治，宦官掌禁军；宪宗元和中兴（805—820年）。'), soc=ORD),
    dict(econ=G('B', 'Southern commerce and "flying money" remittances.', '江南商业繁盛，“飞钱”汇兑。'), mil=G('C', 'Recovered Hexi through Zhang Yichao but lost Annan to Nanzhao (863).', '借张议潮收复河西，然安南陷于南诏（863年）。'),
         cult=G('B', 'Li Shangyin and Du Mu; the Huichang persecution damaged Buddhism.', '李商隐、杜牧；会昌灭佛重创佛教。'),
         tech=G('A', 'The Diamond Sutra of 868, the oldest dated printed book; early gunpowder recipes.', '咸通九年（868年）《金刚经》为现存最早有纪年印本；火药配方初现。'),
         gov=G('C', 'Eunuchs chose the emperors after the Ganlu Incident.', '甘露之变后宦官废立皇帝。'), soc=G('C', 'Famine and banditry in the 860s.', '860年代饥荒与盗匪。')),
    dict(econ=G('D', 'Huang Chao\'s war ruined the Yangtze cities and Chang\'an.', '黄巢之乱摧毁江淮诸城与长安。'), mil=G('D', 'The court relied on Li Keyong and Zhu Wen.', '朝廷仰赖李克用、朱温。'),
         cult=G('C', 'Wei Zhuang\'s Lament of the Lady of Qin recorded the ruin.', '韦庄《秦妇吟》记其残破。'), tech=STD,
         gov=G('D', 'Central authority collapsed among the warlords.', '中央权威瓦解，藩镇割据。'), soc=G('D', 'Massacres and famine; Chang\'an depopulated.', '屠戮与饥荒；长安人口凋零。')),
    dict(econ=G('D', 'A rump state around Luoyang.', '仅存洛阳一隅之残局。'), mil=G('D', 'The army was Zhu Quanzhong\'s.', '兵权尽归朱全忠。'), cult=ORD, tech=STD,
         gov=G('D', 'A puppet emperor; Zhu killed the ministers at Baima (905).', '傀儡皇帝；朱全忠白马驿屠杀朝臣（905年）。'), soc=G('D', 'War and dislocation across the north.', '北方战乱流离。'))]
RAT[WZ] = [dict(econ=G('A', 'Prosperity continued; the registers reached 37 M (705).', '经济持续繁荣；编户达3714万口（705年）。'),
                mil=G('B', 'Retook the Four Garrisons (692) but suffered the Khitan revolt (696) and Turkic raids.', '收复安西四镇（692年），然有契丹之乱（696年）与突厥侵扰。'),
                cult=G('A', 'Buddhist patronage and the rise of examination literati such as Chen Zi\'ang.', '崇佛，进士文人如陈子昂兴起。'), tech=G('B', 'The Tang standard: silk, ceramics, astronomy.', '唐代标准技术：丝织、陶瓷、天文。'),
                gov=G('B', 'Secret police and purges, but able ministers such as Di Renjie and palace examinations.', '任用酷吏、清洗，然有狄仁杰等能臣与殿试。'), soc=G('B', 'Stable provision, but vagrancy grew after the Khitan war.', '供给稳定，然契丹之乱后流民增多。'))]
RAT[TURK] = [
    dict(econ=G('C', 'Herds, raids and tribute from Tang and the Sogdian trade.', '畜牧、掳掠及唐之贡赋与粟特贸易。'),
         mil=G('A', 'Retook Mongolia and defeated the Khitan, Kyrgyz (710) and Türgesh (711).', '收复漠北，破契丹、黠戛斯（710年）、突骑施（711年）。'),
         cult=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'), tech=STDS,
         gov=G('B', 'Ilterish restored the twelve-tribe order with Tonyukuk as counsellor.', '颉跌利施恢复十二部体制，暾欲谷辅政。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('B', 'Peace and a silk-for-horses trade with Tang (727).', '与唐和好，以马易绢（727年）。'), mil=G('B', 'Repelled the Tang and Basmyl attack (720).', '击退唐与拔悉密之进攻（720年）。'),
         cult=G('A', 'The Orkhon inscriptions of Kül Tegin and Bilge (732, 735), the first Turkic literature.', '阙特勤碑与毗伽可汗碑（732、735年），为最早突厥文学。'), tech=STDS,
         gov=G('B', 'Bilge and Kül Tegin with Tonyukuk: a stable council.', '毗伽、阙特勤与暾欲谷共治，政局稳定。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('C', 'Trade with Tang continued until the civil war.', '与唐贸易持续至内乱。'), mil=G('D', 'Overthrown by the Basmyls, Uyghurs and Karluks.', '为拔悉密、回纥、葛逻禄所灭。'),
         cult=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'), tech=STDS,
         gov=G('D', 'Khagans murdered in turn and a usurper (741).', '可汗相继被杀，篡位者出（741年）。'), soc=G('D', 'Civil war and the flight of the Türks.', '内战与突厥人四散。'))]
RAT[BAL] = [
    dict(econ=C_LE(), mil=G('B', 'Defeated the Zhou army at Tianmenling (698) and raided Dengzhou (732).', '天门岭破周军（698年），袭登州（732年）。'), cult=C_LE(), tech=STD,
         gov=G('C', 'A new state of Goguryeo and Mohe elites under Tang investiture.', '高句丽与靺鞨上层所建新国，受唐册封。'), soc=C_LE()),
    dict(econ=G('B', 'Trade routes to Tang, Silla and Japan (the "Japan road").', '通往唐、新罗、日本之贸易道路（“日本道”）。'), mil=ORD,
         cult=G('B', 'Tang-style learning; the epitaphs of Princesses Jeonghye and Jeonghyo.', '仿唐文教；贞惠、贞孝公主墓志。'), tech=STD,
         gov=G('B', 'Three departments, six ministries and five capitals on the Tang model.', '仿唐设三省六部与五京。'), soc=C_LE()),
    dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=STD, gov=G('C', 'Six kings in 25 years, one deposed and killed (793).', '二十五年六王更替，一王被废杀（793年）。'), soc=C_LE()),
    dict(econ=G('B', 'Furs, horses and trade with Japan; the "flourishing land in the east".', '以皮毛、马匹及对日贸易著称；“海东盛国”。'), mil=G('B', 'Conquered the northern Mohe; fell to the Khitan (926).', '征服北部靺鞨；亡于契丹（926年）。'),
         cult=G('B', 'Buddhist art and envoys versed in Chinese poetry.', '佛教艺术；使节擅汉诗。'), tech=STD,
         gov=G('B', 'Fifteen prefectures (fu) under five capitals.', '五京十五府之地方制度。'), soc=C_LE())]
RAT[JP] = [
    dict(econ=G('C', 'Rice-land allotment and the first coins (Wadō kaichin, 708).', '班田收授，铸和同开珎（708年）。'), mil=G('C', 'Campaigns against the Emishi; two rebellions (740, 764).', '征讨虾夷；两次叛乱（740、764年）。'),
         cult=G('A', 'Kojiki (712), Nihon Shoki (720), the Man\'yōshū and Tōdai-ji.', '《古事记》（712年）、《日本书纪》（720年）、《万叶集》与东大寺。'),
         tech=G('B', 'Cast the Great Buddha of Tōdai-ji (752), among the largest bronze castings of the age.', '铸东大寺大佛（752年），为当时最大铜铸之一。'),
         gov=G('B', 'The Taihō and Yōrō codes with provincial governors and registers.', '《大宝律令》《养老律令》，设国司、户籍。'), soc=G('C', 'The smallpox epidemic of 735–737 killed perhaps a quarter of the people.', '735—737年天花流行，或致四分之一人口死亡。')),
    dict(econ=ORD, mil=G('B', 'Sakanoue no Tamuramaro subdued the Emishi of the north (801).', '坂上田村麻吕平定北方虾夷（801年）。'),
         cult=G('A', 'Saichō and Kūkai founded Tendai and Shingon; imperial anthologies of Chinese verse.', '最澄、空海开天台、真言二宗；敕撰汉诗集。'), tech=STD,
         gov=G('B', 'Kanmu\'s reforms and the new capital at Heian-kyō.', '桓武改革，营建平安京。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'The rebellions of Masakado and Sumitomo (939–941).', '平将门、藤原纯友之乱（939—941年）。'),
         cult=G('A', 'Kana writing and the Kokin Wakashū (905).', '假名文字与《古今和歌集》（905年）。'), tech=STD,
         gov=G('B', 'The Engishiki (927) codified the ritsuryō procedures.', '《延喜式》（927年）汇编律令施行细则。'), soc=ORD),
    dict(econ=G('C', 'Private estates (shōen) grew at the expense of state land.', '私有庄园扩张，侵蚀公田。'), mil=ORD,
         cult=G('A', 'The Tale of Genji, "generally considered the world\'s first novel" (Britannica), and The Pillow Book.', '《源氏物语》（大英百科：公认世界最早之长篇小说）与《枕草子》。'), tech=STD,
         gov=G('B', 'Stable regency government under Michinaga and Yorimichi.', '道长、赖通时摄关政治稳定。'), soc=ORD),
    dict(econ=G('C', 'Go-Sanjō\'s estate-record office (1069) checked the shōen.', '后三条设记录庄园券契所（1069年）清查庄园。'), mil=G('C', 'The Later Three Years\' War in Dewa (1083–1087).', '出羽后三年之役（1083—1087年）。'),
         cult=G('B', 'Court literature and Pure Land devotion continued.', '宫廷文学与净土信仰延续。'), tech=STD,
         gov=G('B', 'Emperors ruled in person, reducing Fujiwara control.', '天皇亲政，削弱藤原氏。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Warrior monks and provincial warriors challenged the court.', '僧兵与地方武士挑战朝廷。'),
         cult=G('A', 'The Genji scrolls and Chūson-ji\'s Golden Hall (1124).', '《源氏物语绘卷》与中尊寺金色堂（1124年）。'), tech=STD,
         gov=G('C', 'Two centres of power: the retired emperor\'s office and the court.', '院厅与朝廷两权并立。'), soc=ORD),
    dict(econ=G('B', 'Taira trade with Song through Ōwada; Song coins circulated.', '平氏经大轮田泊与宋通商；宋钱流通。'), mil=G('C', 'Civil wars; the Taira were destroyed in the Genpei War.', '内战频仍；平氏亡于源平合战。'),
         cult=G('B', 'Go-Shirakawa\'s Ryōjin hishō song anthology.', '后白河编《梁尘秘抄》。'), tech=STD,
         gov=G('D', 'Hōgen and Heiji wars, Kiyomori\'s coup (1179) and the Genpei War.', '保元、平治之乱，平清盛政变（1179年）与源平合战。'), soc=G('D', 'The Yōwa famine (1181–1182) and war in the capital.', '养和饥馑（1181—1182年）与京城战乱。'))]
RAT[NZ] = [
    dict(econ=C_LE(), mil=G('B', 'Destroyed two Tang armies near Lake Er (751, 754).', '于洱海附近两次全歼唐军（751、754年）。'),
         cult=G('B', 'The Dehua stele (766) in Chinese.', '汉文《南诏德化碑》（766年）。'), tech=STD,
         gov=G('B', 'Kings with chief ministers (qingpingguan) over the united Six Zhao.', '国王与清平官统治统一之六诏。'), soc=C_LE()),
    dict(econ=G('B', 'Salt and gold mining, silk-gauze weaving, and the trade routes to Burma and India (Britannica).', '盐金开采、丝纱织造，控制通缅甸、印度之商路（大英百科）。'),
         mil=G('B', 'Took Kunming from Tibet (795), sacked the Pyu (832) and raided Chengdu (829).', '自吐蕃取昆明（795年），破骠国（832年），攻成都（829年）。'),
         cult=G('B', 'Buddhism and Chinese learning under Tang tutors.', '佛教与汉学，有唐人为师。'), tech=G('B', 'Skilled artisans and textile techniques taken from Chengdu captives.', '工匠技艺高超，掳成都工匠传其织造。'),
         gov=G('B', 'A complex administration of jiedushi and ministries (Britannica).', '节度使与诸曹构成之复杂行政体系（大英百科）。'), soc=C_LE()),
    dict(econ=C_LE(), mil=G('C', 'Took Annan (863) but was driven out (866); wars exhausted the state.', '陷安南（863年）旋被逐（866年）；连年战争耗竭国力。'),
         cult=G('B', 'Esoteric Buddhism; the Chongsheng pagoda.', '密宗盛行；崇圣寺塔。'), tech=STD,
         gov=G('C', 'Court power passed to the chief ministers; usurped (902).', '权归清平官；902年被篡。'), soc=C_LE())]
RAT[UY] = [
    dict(econ=G('B', 'The horse-for-silk trade with Tang began.', '与唐开始以马易绢之贸易。'),
         mil=G('A', 'Overthrew the Göktürks (744) and retook Tang\'s capitals (757).', '灭突厥（744年），助唐收复两京（757年）。'),
         cult=C_LE('ordinary for steppe peoples.', '草原民族一般水平。'), tech=STDS,
         gov=G('B', 'The Nine Clans united under the Yaglakar khagans.', '药罗葛氏可汗统一九姓。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('B', 'Silk from Tang at high horse prices; Sogdian merchants at Ordu-Baliq.', '以高价马换唐绢；粟特商人聚于斡耳朵八里。'), mil=G('B', 'Took Luoyang (762); lost Beshbalik to Tibet (790).', '取洛阳（762年）；北庭失于吐蕃（790年）。'),
         cult=G('B', 'Manichaeism as the state religion with Sogdian scribes.', '以摩尼教为国教，任用粟特书吏。'), tech=STDS,
         gov=G('B', 'Tun Bagha Tarkhan\'s new laws (780).', '顿莫贺达干颁新法（780年）。'), soc=C_LE('ordinary for steppe peoples.', '草原民族一般水平。')),
    dict(econ=G('B', 'A fortified capital amid farmland (Tamim ibn Bahr, c. 821).', '设防都城为农田环绕（约821年塔明·伊本·巴赫尔所记）。'), mil=G('B', 'Fought Tibet over the Tarim; peace with Tibet (822).', '与吐蕃争西域；与吐蕃议和（822年）。'),
         cult=G('B', 'The trilingual Karabalgasun inscription.', '三语九姓回鹘可汗碑。'), tech=STDS,
         gov=G('C', 'Khagans murdered (832) and driven to suicide (839).', '可汗被弑（832年）、被迫自尽（839年）。'), soc=G('D', 'Famine, epidemic and heavy snows (839–840).', '饥荒、疫病与大雪（839—840年）。'))]
RAT[YAN] = [dict(econ=G('D', 'A war economy on devastated Hebei and Henan.', '依托残破之河北、河南的战时经济。'), mil=G('B', 'Took both Tang capitals and fought for seven years.', '攻陷唐两京，坚持七年。'),
                 cult=G('C', 'No lasting cultural work.', '无传世文化成就。'), tech=STD,
                 gov=G('D', 'Each ruler killed by a son or rival.', '诸帝或为其子所弑，或为对手所杀。'), soc=G('D', 'Massacres and mass flight.', '屠戮与大规模流亡。'))]
QO_R = [dict(econ=G('B', 'Silk Road oases with irrigated farming and caravan trade.', '丝路绿洲，灌溉农业与商队贸易。'), mil=G('C', 'Held Turfan against Guiyi; lost Yizhou and Xizhou briefly (904).', '与归义军争吐鲁番；伊、西二州一度失守（904年）。'),
             cult=G('B', 'Manichaean manuscripts and paintings of Qocho.', '高昌摩尼教写本与绘画。'), tech=STD,
             gov=G('C', 'Idiquts over a mix of Uyghur, Chinese, Tocharian and Sogdian subjects.', '亦都护统治回鹘、汉、吐火罗、粟特等臣民。'), soc=C_LE()),
        dict(econ=G('B', 'Prosperous oasis farming and trade seen by Wang Yande (981–984).', '王延德所见繁荣之绿洲农商（981—984年）。'), mil=ORD,
             cult=G('A', 'The Bezeklik murals and Old Uyghur Buddhist translations; the Uyghur script later served the Mongols.', '柏孜克里克壁画与回鹘文佛经；回鹘文后为蒙古所用。'), tech=STD,
             gov=G('B', 'A stable kingdom for over a century.', '王国稳定百余年。'), soc=G('B', 'Wang Yande reported no destitute: the poor were fed by the public.', '王延德称其国无贫民，贫者有公家赡养。')),
        dict(econ=G('B', 'Trade continued under the Qara Khitai.', '西辽治下贸易延续。'), mil=ORD, cult=G('B', 'Buddhist and Christian communities flourished.', '佛教与基督教社群兴盛。'), tech=STD,
             gov=G('C', 'Tribute to the Qara Khitai through a resident.', '经监国向西辽纳贡。'), soc=ORD)]
if SW['D1'] == 'b':
    QO_R.insert(0, dict(econ=C_LE(), mil=C_LE(), cult=C_LE(), tech=STD, gov=C_LE(), soc=C_LE()))
RAT[QO] = QO_R
RAT[GY] = [
    dict(econ=ORD, mil=G('B', 'Drove the Tibetans from Hexi (848–861).', '逐吐蕃，收复河西（848—861年）。'),
         cult=G('B', 'Dunhuang manuscripts and Zhang Yichao\'s procession in Mogao Cave 156.', '敦煌文书与莫高窟第156窟张议潮出行图。'), tech=STD,
         gov=G('B', 'Hereditary governors with a Chinese-style administration of eleven prefectures.', '世袭节度使以汉式制度治十一州。'), soc=ORD),
    dict(econ=ORD, mil=ORD, cult=ORD, tech=STD, gov=G('D', 'Two coups in four years (892, 894).', '四年两次政变（892、894年）。'), soc=ORD),
    dict(econ=ORD, mil=G('C', 'Took Yizhou and Xizhou (904) but was defeated by Ganzhou (911).', '取伊、西二州（904年），911年败于甘州。'), cult=ORD, tech=STD,
         gov=G('C', 'Zhang Chengfeng\'s short-lived Jinshan kingdom.', '张承奉短命之金山国。'), soc=ORD),
    dict(econ=G('B', 'Silk Road trade with Khotan, Ganzhou and the Chinese courts.', '与于阗、甘州及中原诸朝之丝路贸易。'), mil=ORD,
         cult=G('A', 'New Mogao caves and the Library Cave manuscripts, sealed about 1000.', '莫高窟新窟与约1000年封存之藏经洞文献。'),
         tech=G('B', 'Printed images and texts made at Dunhuang (947).', '敦煌刻印佛像与经文（947年）。'),
         gov=G('B', 'A century of stable Cao rule through marriage diplomacy.', '曹氏以联姻外交稳定统治百年。'), soc=ORD)]
RAT[GZ] = [
    dict(econ=G('B', 'Controlled the Hexi corridor trade.', '控制河西走廊贸易。'), mil=G('B', 'Forced the Jinshan kingdom into subordination (911).', '迫金山国称臣（911年）。'),
         cult=C_LE(), tech=STD, gov=C_LE(), soc=C_LE()),
    dict(econ=G('B', 'Tribute missions and trade with the Five Dynasties and Song.', '与五代、宋朝贡贸易。'), mil=G('C', 'Defeated by the Liao (1010) and conquered by the Tanguts.', '为辽所败（1010年），终亡于党项。'),
         cult=G('C', 'Buddhist monks and nuns as envoys; Manichaeism gave way to Buddhism.', '以僧尼为使；摩尼教让位于佛教。'), tech=STD, gov=C_LE(), soc=C_LE())]
SRC_B = (TANG, WZ, NZ, UY, BAL, JP, QO, TURK)
CAL = {(JP, 3): ('Calibration flag (Stage 3C, Xuhui S96): Culture A for now; S candidate (The Tale of Genji).', '校准标记（第三阶段C，S96 Xuhui）：文化暂评A；S候选（《源氏物语》）。'),
       (TURK, 1): ('Calibration flag (Stage 3C, Xuhui S96): Culture A (Orkhon inscriptions, a two-step move) to be calibrated.', '校准标记（第三阶段C，S96 Xuhui）：文化A（鄂尔浑碑铭，跨两级）待校准。')}
for pid, rows_ in RAT.items():
    ids = PH[pid]
    assert len(ids) == len(rows_), (pid, len(ids), len(rows_))
    for sid, g in zip(ids, rows_):
        f = {}
        for dim, (grade_, en, zh) in g.items():
            assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, zh)
            f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
        if (pid, ids.index(sid)) in CAL:
            f['note_en'], f['note_zh'] = CAL[(pid, ids.index(sid))]
        d.set_rating(sid, source='enwiki;britannica' if pid in SRC_B else 'enwiki', rated_on='2026-11-09', **f)
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45); legacy grades kept in the S3 phase sheet', source='enwiki')

d.save()
