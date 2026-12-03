"""S151 — S3-G04-S, the South Asia screening (standards §2a, v1.41 §10; workflow W2/W3). PROPOSED: run only after Xuhui
approves the screening and decides the Rules R1–R7.

The screen is notes/review/S3-G04-screening.csv (199 candidates, one outcome each, written by notes/scripts/s151_screening.py)
and the report notes/sessions/2026-11-14-S151-G04-screening.md. The Rules (R1–R7) change no data now: their standards text is
written by notes/scripts/s151_apply_rules.py with the decided switches, and the batches apply them. This script records only
what no rule question touches: 21 screened-out candidates in data/exclusions.csv (the Indus culture as such; legends and
genealogies: the epic and Puranic kingdoms, the Brihadratha dynasty, the pre-Mauryan eastern regions, Alexander's Punjab states,
the Sinhala kingdom, the Maldivian Solar Dynasty, the Gonanda dynasties, the Kirata and Gopala dynasties, Bumthang (i4); the
gana-sanghas outside the sixteen (filter); peoples, chiefs and estates: the Velir, the Khasi and Brahmaputra chiefdoms, the
Baro-Bhuyans, the zamindari estates (non_polity); protected and patron-made states: Dogra Jammu and Kashmir, Hyderabad
1947–1948, Azad Kashmir, the first Maldivian republic and the Suvadive republic (i2_t1), Satara 1818–1848 (i2_t3); the 1947
declarations (i3)). Sources: enwiki (v1.41 §10 S4: a Wikipedia-only source is itself the S4 statement).
No switches: every row holds under each option of R1–R7.

Run from the repo root:  python changes/S151_G04_screening.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S151')
SA = 'reg.south_asia'
CC = {'start_precision': 'century', 'end_precision': 'century'}

ROWS = [
    ('Indus Valley Civilisation (the culture)', '印度河流域文明（文化）', -2600, -1900, 'non_polity', '', CC,
     'A civilisation of several peer cities and about 3,000 sites sharing script, seals and weights (mature phase c. 2600–1900 BCE): '
     'the culture itself is not one polity (T-C1); its centres are tested as centre-states under the S151 rule R5 (S151)',
     '由数座地位相当之城市及约三千处遗址组成、共享文字、印章与砝码之文明（成熟期约前2600—前1900年）：文化本身并非单一政治实体（T-C1）；其中心城市依S151规则R5作为中心城邦另行检验（S151）'),
    ('Kingdoms of the epics and Puranas (Anarta, Danda, Dasarna, Kirata, Kimpurusha, Yaksha, Virata, Lanka, Pragjyotisha, Vidarbha, '
     'Madra, Kekeya, Sindhu, Sauvira, Kasmira, Nepa, Parvata, Himalaya, Gurjara, epic Trigarta and Saurashtra, Dwaraka, Kikata)',
     '史诗与往世书诸国（阿纳尔塔、丹达、达沙尔纳、基拉塔、紧那罗、夜叉、毗罗吒、楞伽、东光、毗达婆、摩德罗、羯迦夜、信度、苏毗罗、迦湿弥罗等）',
     -1400, -300, 'i4', '', CC,
     'Names in the Mahabharata and the Puranas that the enwiki lists for the 8th–6th centuries BC give as kingdoms, with dates from '
     'the epic chronology: no contemporary record, ruler or place that can be dated (I4). One row; the sixteen Mahajanapadas are not '
     'affected (S151)',
     '英文维基前8至前6世纪列表据《摩诃婆罗多》与诸往世书所列之王国，年代出自史诗纪年：无可断代之同时代记载、君主或地点（I4）。合为一条记录；十六大国不受影响（S151）'),
    ('Brihadratha dynasty of Magadha', '巨车王朝（摩揭陀）', -1700, -682, 'i4', 'P00087', CC,
     'The legendary first dynasty of Magadha in the Puranas (Jarasandha): no dated ruler or record (I4); Magadha is counted from the '
     'Haryanka dynasty (S151)',
     '诸往世书所载摩揭陀之传说首个王朝（妖连王）：无可断代之君主或记载（I4）；摩揭陀自诃黎王朝起算（S151）'),
    ('Gana-sanghas of the Buddhist canon outside the sixteen (Shakya, Koliya, Moriya, Bhagga, Buli, Kalama, Videha)',
     '十六国以外之佛典诸共和国（释迦、拘利、孔雀族、婆伽、布利、迦罗摩、毗提诃）', -600, -400, 'filter', 'P00084', CC,
     'Small aristocratic republics named in the Pali canon (the Shakyas were dependants of Kosala, Videha a member of the Vajji '
     'league). The I6 row for the Mahajanapadas (v1.33) admits the sixteen of the Anguttara Nikaya; none of these held other units as '
     'dependants for about 25 years (F3) (S151)',
     '巴利三藏所载之小型贵族共和国（释迦族为憍萨罗之附庸，毗提诃为跋耆联盟成员）。十六大国之I6条目（v1.33）仅收《增支部》所列十六国；上述诸国均未曾以其他单位为附庸约25年（F3）（S151）'),
    ('Pundra, Vanga, Suhma, Kalinga and Gangaridai before the Mauryas', '孔雀王朝以前之奔那、梵伽、苏摩、羯陵伽与恒河国', -1300, -300,
     'i4', '', CC,
     'Regions and peoples of the epics and of Greek reports (Gangaridai, from Megasthenes through Diodorus): no ruler or dated record '
     'of a government before Mauryan rule (I4); Kalinga under Kharavela is P00132, Vanga of the 6th century CE is tested separately '
     '(S151)',
     '史诗与希腊记载中之地区与人群（恒河国，经狄奥多罗斯转述麦加斯梯尼）：孔雀王朝统治以前无君主或可断代之政府记载（I4）；佉罗卑罗时期之羯陵伽为P00132，公元6世纪之梵伽另行检验（S151）'),
    ("Kingdoms of the Punjab in Alexander's histories (Taxila of Ambhi, Porus, Abisares, the Malli and Oxydracae, Sophytes, "
     'Musicanus, Sambus, the Assakenoi)', '亚历山大史书中之旁遮普诸国（安比之呾叉始罗、波鲁斯、阿比萨雷斯、马利人等）', -330, -317, 'i4',
     'P00072', {'start_precision': 'circa', 'end_precision': 'circa'},
     'Known from one episode (327–325 BCE) in Arrian, Curtius and Diodorus, then satrapies under Alexander (Porus and Ambhi confirmed '
     'as his satraps, V1) until about 317 BCE: one dated record each, so the S128 test for polities known from foreign records (two '
     'dated years) is not met (I4) (S151)',
     '仅见于阿里安、库尔提乌斯与狄奥多罗斯所记之一段事件（前327—前325年），其后为亚历山大治下之总督辖区（波鲁斯与安比受封为其总督，V1），至约前317年：每国仅有一次可断代之记载，未满足S128对外国记载政治实体之检验（两个可断代年份）（I4）（S151）'),
    ('Velir chiefs (Sangam age)', '韦利尔诸酋（桑伽姆时代）', -200, 300, 'non_polity', 'P00099', CC,
     'Hereditary hill chiefs of the Sangam poems (Pari, Ori and others) beside the three crowned kings: chiefs without a dated '
     'government (I1, I4); one row (S151)',
     '桑伽姆诗歌中三冠王以外之世袭山地酋长（帕里、奥里等）：无可断代之政府（I1、I4）；合为一条记录（S151）'),
    ('Sinhala kingdom (700–505 BC)', '僧伽罗王国（前700—前505年）', -700, -505, 'i4', 'P00088', CC,
     "Sinhabahu's kingdom in Vanga–Kalinga before Vijaya: a legend of the Mahavamsa (I4) (S151)",
     '毗阇耶以前僧诃巴胡在梵伽—羯陵伽之王国：《大史》之传说（I4）（S151）'),
    ('Maldivian Solar Dynasty', '马尔代夫太阳王朝', -953, -573, 'i4', 'P00532', CC,
     'Dates from a late tradition (the Radavalhi): no record before the 12th-century copper plates (I4) (S151)',
     '年代出自晚期传说（《王统记》）：12世纪铜版之前无任何记载（I4）（S151）'),
    ('Gonanda dynasties and the early kings of the Rajatarangini', '贡南达诸王朝与《王河》早期诸王', -1200, 625, 'i4', 'P00271', CC,
     "Kalhana's lists before the Karkotas, with impossible reign lengths: no contemporary record (I4); Kashmir is counted from the "
     'Karkota dynasty (S151)',
     '迦尔诃那所列迦尔科塔王朝以前之王表，在位年数不合情理：无同时代记载（I4）；克什米尔自迦尔科塔王朝起算（S151）'),
    ('Kirata and Gopala dynasties of Nepal (Gopalarajavamsavali)', '尼泊尔基拉塔与牧牛王朝（《牧牛王统记》）', -800, 185, 'i4', 'P00213',
     CC,
     'The genealogies before the Licchavis in the 14th-century Gopalarajavamsavali: no contemporary record (I4); the Licchavis of '
     'Nepal (P00213) start with the first dated inscription (S151)',
     '14世纪《牧牛王统记》所载离车以前之世系：无同时代记载（I4）；尼泊尔离车王朝（P00213）自首件纪年铭文起算（S151）'),
    ('Kingdom of Bumthang (Sindhu Raja)', '布姆唐王国（信度王）', 650, 1616, 'i4', 'P00821', CC,
     'A kingdom of Bhutanese tradition linked to Padmasambhava; no ruler or date before the unification of 1616 can be established '
     '(I4) (S151)',
     '不丹传说中与莲花生相关之王国；1616年统一以前无可确定之君主或年代（I4）（S151）'),
    ('Khasi syiemships, Moran and Borahi chiefdoms', '卡西诸酋邦、莫兰与博拉希酋邦', 1300, 1830, 'non_polity', 'P01380', CC,
     'Clan chiefdoms of the Khasi hills (about 25 syiemships) and the Brahmaputra peoples absorbed by the Ahom: chiefs without a '
     'state-level government over others (I1); one row (S151)',
     '卡西山区之氏族酋邦（约25个syiem领地）及为阿洪王国吞并之布拉马普特拉河流域诸族：无对他人之国家层级政府（I1）；合为一条记录（S151）'),
    ('Baro-Bhuyans', '巴罗-布扬诸地主', 1500, 1612, 'non_polity', 'P00656', {'start_precision': 'circa'},
     'Confederacies of soldier-landowners in Bengal and Assam (Isa Khan, Musa Khan, Pratapaditya of Jessore, Kedar Rai): zamindars '
     'resisting the Mughals without standing common institutions (I5 v1.12) or a proclaimed state (I1) (S151)',
     '孟加拉与阿萨姆之军事地主联盟（伊萨·汗、穆萨·汗、杰索尔之普拉塔帕迪蒂亚、凯达尔·拉伊）：抵抗莫卧儿之地主，无常设共同机构（I5 v1.12），亦未宣告建国（I1）（S151）'),
    ('Zamindari estates and Rajs of Bengal and Bihar (Darbhanga, Burdwan, Bettiah, Hathwa, Nadia, Dumraon and others)',
     '孟加拉与比哈尔之地主庄园（达尔彭加、布德万、贝蒂亚、哈特瓦、纳迪亚、杜姆朗等）', 1550, 1950, 'non_polity', 'P01389',
     {'start_precision': 'circa'},
     'Revenue estates held under the Mughals, the Nawabs and the East India Company (Permanent Settlement, 1793): landholders, not '
     'states (I1); one row (S151)',
     '莫卧儿、纳瓦布及东印度公司治下之税收庄园（1793年永久协议）：为土地持有者而非国家（I1）；合为一条记录（S151）'),
    ('Jammu and Kashmir (Dogra princely state)', '查谟和克什米尔（多格拉土邦）', 1846, 1947, 'i2_t1', 'P00911', {},
     'Created by the Treaty of Amritsar (16 March 1846): Gulab Singh acknowledged British supremacy and referred his disputes with '
     'neighbours to the British government (I2 T1); a princely state until 1947 (S151)',
     '依《阿姆利则条约》（1846年3月16日）建立：古拉布·辛格承认英国之最高地位，并将其与邻邦之争端提交英国政府（I2 T1）；1947年前为土邦（S151）'),
    ('Satara State (1818–1848)', '萨塔拉邦（1818—1848年）', 1818, 1848, 'i2_t3', 'P00847', {},
     'Pratap Singh Bhonsle installed by the East India Company after the Third Anglo-Maratha War, under a British Resident (I2 T3); '
     'annexed under the doctrine of lapse (S151)',
     '第三次英国—马拉塔战争后由东印度公司扶立普拉塔普·辛格·蓬斯尔，受英国驻扎官监督（I2 T3）；依"无嗣失权"原则被吞并（S151）'),
    ('Hyderabad State (1947–1948)', '海得拉巴邦（1947—1948年）', 1947, 1948, 'i2_t1', 'P00874', {},
     'Did not accede in August 1947; the Standstill Agreement of 29 November 1947 continued the arrangements with the Crown on matters '
     'of common concern, external affairs included (I2 T1), until Operation Polo (September 1948) (S151)',
     '1947年8月未加入任何自治领；1947年11月29日之《维持现状协定》延续其与英王在共同事务（包括外交）上之安排（I2 T1），直至1948年9月"马球行动"（S151）'),
    ("Declarations of 1947–1948 (Junagadh, Travancore's declaration, the Republic of Gilgit, Kalat's independence)",
     '1947—1948年诸宣告（朱纳格特、特拉凡哥尔宣言、吉尔吉特共和国、卡拉特独立）', 1947, 1948, 'i3', '', {},
     'Declarations of independence or accessions reversed within weeks or months (Junagadh 15 August–9 November 1947; Travancore '
     'June–July 1947; Gilgit 1–16 November 1947; Kalat 15 August 1947–27 March 1948): less than about a year (I3) (S151)',
     '独立宣言或加入决定于数周或数月内即被推翻（朱纳格特1947年8月15日—11月9日；特拉凡哥尔1947年6—7月；吉尔吉特1947年11月1—16日；卡拉特1947年8月15日—1948年3月27日）：均不足约一年（I3）（S151）'),
    ('Azad Jammu and Kashmir', '阿扎德查谟和克什米尔', 1947, '', 'i2_t1', 'P01123', {},
     'A nominally self-governing entity administered by Pakistan: the Karachi Agreement (1949) gave Pakistan its defence, foreign '
     'affairs and Gilgit-Baltistan (I2 T1) (S151)',
     '由巴基斯坦管理之名义自治实体：《卡拉奇协定》（1949年）将其国防、外交及吉尔吉特-巴尔蒂斯坦交予巴基斯坦（I2 T1）（S151）'),
    ('First Maldivian Republic (1953–1954) and the United Suvadive Republic (1959–1963)', '马尔代夫第一共和国（1953—1954年）与苏瓦迪瓦联合共和国（1959—1963年）',
     1953, 1963, 'i2_t1', 'P00532', {},
     'Both fell inside the British protectorate over the Maldives (1887–1965), which conducted their external relations (I2 T1); the '
     "first republic is already noted in P00532's span note (S151)",
     '二者皆处英国对马尔代夫之保护期（1887—1965年）之内，其对外关系由英国掌管（I2 T1）；第一共和国已见于P00532之时段注释（S151）'),
]
for en, zh, s, e, out, rel, extra, why, why_zh in ROWS:
    kw = dict(extra)
    if rel:
        kw['related_polity_id'] = rel
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=SA, outcome=out, reason_en=why, reason_zh=why_zh,
                    source='enwiki', **kw)
d.save()
