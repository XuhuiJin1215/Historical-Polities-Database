"""S450 - Stage M1g-6: the hand texts and the rules of the M1g close (used by changes/S450_M1g6_close.py).
Decisions: notes/sessions/2026-12-05-S450-M1g6-close-plan.md, D1-D9 all a (Xuhui: "All approved.").
"""
import re

# ---------------------------------------------------------------- D1: rating lines (ratings.csv *_why)
# A parenthesis that names the method (the A test, the rung, the ladder, a ladder era code, an anchor) is dropped: the sentence
# before it already gives the reason in plain words.
RATING_PAREN = re.compile(r'\s*[（(][^()（）]*(?:\bA test\b|A的检验|\brung\b|\bladder\b|阶梯|锚点|标尺)[^()（）]*[)）]')

# Full texts where the method is named inside the sentence: {(phase_id, column): (en, zh)}
RATING_TEXT = {
    ('P00655-10', 'cult_why'): ("Court ceremony, letters and temples renewed after the wars: one court's works, B.",
                                '战后宫廷礼仪、文学与佛寺复兴：一廷之作，为B。'),
    ('P01032-06', 'econ_why'): ('Textile mills, Yawata steel (1901) and the gold standard (1897); income per head 50th pct (V-Dem): B.',
                                '纺织厂、八幡制铁（1901年）与金本位（1897年）；人均收入第50百分位：为B。'),
    ('P01207-04', 'gov_why'): ('Order, Administration (merit service; V-Dem 99th pct), Law (CPIB), Succession (Goh, 1990) and '
                               'Integration strong: level with Japan and West Germany.', None),
    ('P02097-02', 'tech_why'): ("Holland's drainage mills and polders (Burgundian from 1433) and the Flemish looms: technique above "
                                'the ordinary.', '荷兰之排水风车与圩田（1433年归勃艮第）及佛兰德织机：技术高于一般。'),
}

# ---------------------------------------------------------------- D1: phase notes naming rubric anchors
PHASE_SUBS = [
    (' (rubric anchor no. 14)', ''), (' Kept as one phase for rubric anchor no. 14.', ''),
    ('（评分基准第14号）', ''), ('为评分基准第14号保留为一阶段。', ''),
    ('Long phase: rubric anchor no. 20, kept with its period and grades; the Flavian',
     'Long phase: the Principate to 180 is graded as one era; the Flavian'),
    ('长阶段：评分锚定第20号，保留其时期与等级；', '长阶段：元首制至180年按一时代评分；'),
    (' Rubric anchor no. 21.', ''), ('评级锚点第21号。', ''),
    (' Kept as rubric anchor no. 17.', ''), ('为评分基准第17号保留。', ''),
    (' Rubric anchor no. 11.', ''), ('评级锚点第11号。', ''),
    (' Rubric anchor #4.', ''), ('评级标尺锚点4。', ''),
    (' Rubric anchor no. 8.', ''), ('评级锚点第8号。', ''),
    (' The rubric anchor phase (no. 22), kept with its ID and grades.', ''), ('评分基准阶段（第22号），保留其编号与评级。', ''),
    ('Rubric anchor 24 (earlier 1946–1964; ID and anchor grades kept). ', ''), ('评级锚点24（旧为1946—1964年；保留编号与锚点等级）。', ''),
]

# ---------------------------------------------------------------- D1: rules named by number, file names (all displayed tables)
TEXT_SUBS = [
    # numbered rules of the evidence test and the restoration rule: say what the rule says or drop the reference
    (r' \(rule 1: (the traditional start kept[^)]*)\)', r' (\1)'),
    (r' \(the evidence test case note on traditional starts, rule 1: ([^)]*)\)', r' (\1)'),
    (r' \(the evidence test case note on traditional starts, rule 2\)', ''),
    (r'The start is kept under the evidence test case note \(rule 1\), because', 'The start is kept because'),
    (r'Traditional start kept \(the evidence test rule 1\):', 'Traditional start kept:'),
    (r'; kept under the evidence test rule 1 because', '; kept because'),
    (r' \(the evidence test rule 3\)', ''), (r'\(the evidence test rule 3: ', '('),
    (r'\(the restoration rule c[34]: ', '('),
    (r', as later copies of contemporary records, rule 2\)', ', as later copies of contemporary records)'),
    (r' — borderline, rule 3\)', ' — borderline)'),
    (r'\(borderline, rule 3: ', '(borderline: '), (r'\(borderline, rule 3\)', '(borderline)'),
    (r'\(borderline under rule [23]\)', '(borderline)'), (r', borderline under rule 2\)', ', borderline)'),
    (r'; borderline under rule 3: ', '; borderline: '),
    (r' are legendary \(rule 2\)', ' are legendary and not counted'),
    (r' are not entered \(rule 3\)', ' are not entered (a traditional list)'),
    (r' are known only from the tarsila genealogies \(rule 2\)', ' are known only from the tarsila genealogies'),
    (r' so the start is the first attested ruler \(rule 2\)', ' so the start is the first attested ruler'),
    (r'（临界情形，规则3：', '（临界情形：'), (r'（依规则2为临界）', '（属临界）'), (r'，依规则2为临界）', '，属临界）'),
    (r'；依规则3为临界：', '；属临界：'), (r'（证据检验规则3）', ''), (r'（证据检验规则3：', '（'), (r'（复辟规则 ?c4：', '（'),
    (r'依领土归属规则0取', '取'),
    (r'^tested: the Zagros kingdom', 'The Zagros kingdom'), (r'^经检验：扎格罗斯山中之王国', '扎格罗斯山中之王国'),
    # "case notes" of the tests, named as such
    (r', as the evidence test case note on traditional starts directs \(Carthage named\)', ', as a traditional start is kept where the tradition names the state (Carthage named)'),
    (r'\(the territorial test case note: ', '('), (r'\(\(3\); the territorial test case note\)', '(it held a territory of its own)'),
    (r'counted under the territorial test case note: ', 'counted as a polity: '),
    (r' \(the evidence test case note 2\)', ' (traditions only)'), (r'the evidence test case note 1: ', ''),
    (r' \(case note 2\)', ''), (r' \(the independence test case note on hereditary governors\)', ''),
    (r'\(the case note asks for two dated years\)', '(two dated years are needed)'), (r'\(case note: dual power; ', '(dual power; '),
    (r' \(the Oceania case note\)', ''),
    (r'the own-succession test of the hereditary-governor case note on its second mark', 'the own-succession test for hereditary governors on its second mark'),
    (r'；评分锚定作117年五百万平方公里）', '）'),
    # rubric references in measure notes (the figure is the source's; the rubric only quoted it)
    (r'; the rubric\'s anchor gives 5\.0 million km² for 117\)', ')'),
    (r'; the rubric\'s example\)', ')'), (r', via the rubric\)', ')'), (r' \(Orum\); rubric example\)', ' (Orum))'),
    (r' \(rubric: Athens c\. 2,500–4,000\)\)', ' (Athens c. 2,500–4,000))'),
    # file names: the site's own pages instead
    (r'(?:is|are) recorded in exclusions\.csv', lambda m: m.group(0).split()[0] + ' listed among the polities not included'),
    (r'it is recorded in exclusions\.csv', 'it is listed among the polities not included'),
    (r', recorded in exclusions\.csv\)', ', listed among the polities not included)'),
    (r'(?:另见|见|记入)exclusions\.csv', lambda m: {'另见': '另见未收录政权', '见': '见未收录政权', '记入': '列入未收录政权'}[m.group(0)[:-14]]),
    (r'于exclusions\.csv列为未收录', '列为未收录'),
    (r' \(administrations\.csv Phanariot Wallachia\)', ' (Phanariot Wallachia is listed among the territories under outside rule)'),
    (r' \(administrations\.csv\)', ''), (r', administrations\.csv\)', ')'),
    (r'(?:记入|列于)administrations\.csv', '列为受外来统治的领土'),
    (r'the union is recorded in unions\.csv', 'the union is listed among the personal unions'),
    (r'联合另录于unions\.csv', '联合另录于共主邦联'),
]

# ---------------------------------------------------------------- D1: the Warring States measure notes (commandery count)
# The unit keys, the file path and the earlier stored value are dropped; the Chinese of each description is written.
COMMANDERY_ZH = {
    "between the conquest of Yue's Wu lands (333) and the loss of Hanzhong (312)": '自取越之吴地（333年）至失汉中（312年）',
    "after the loss of Ying and Qianzhong, with Lu (249) and Chu's share of Song": '失郢与黔中之后，并鲁（249年）及楚所分之宋地',
    "Qi's commanderies; Song (annexed 286, lost 284) not counted": '齐之诸郡；宋（286年并，284年失）不计',
    'restored by Tian Dan (279)': '田单复国（279年）之后',
    'as before': '同前',
    'Ji and the coast before the northern commanderies': '设北方诸郡以前之蓟与沿海',
    'with the five northern commanderies after Qin Kai; the Qi conquests of 284–279 not counted (undone by the war)':
        '秦开之后并北方五郡；284—279年所取齐地不计（战后复失）',
    'Liaodong only': '仅辽东',
    'Guanzhong west of the Luo, Shangluo and Longxi; Hexi held by Wei': '洛水以西之关中、商洛与陇西；河西属魏',
    'with Hexi (330), Shang (328) and Shan (324), before Ba and Shu': '并河西（330年）、上郡（328年）与陕（324年），尚未取巴蜀',
    'every unit: the empire of 221 BCE without the later southern conquests': '全部诸郡：公元前221年之帝国，不含其后南方之征服',
    'measured in 323': '以323年计',
    'after Shangdang, Yewang, Hedong and Yiyang were lost': '失上党、野王、河东与宜阳之后',
    'Yingchuan, the Yiluo valley, Pingyang, southern Shangdang, Yewang': '颍川、伊洛河谷、平阳、上党南部与野王',
    'with Zheng (375)': '并郑（375年）',
    'after Changping; Taiyuan held to 248': '长平之后；太原守至248年',
    'Handan, Julu, Taiyuan, Dai, northern Shangdang': '邯郸、巨鹿、太原、代与上党北部',
    'with western Hejian and northern Qinghe': '并河间西部与清河北部',
    'with Yanmen, Yunzhong, Jiuyuan and half of Zhongshan': '并雁门、云中、九原及中山之半',
    "with all Zhongshan (296) and Han's Shangdang (262)": '并中山全境（296年）与韩之上党（262年）',
    'the Dai commandery': '代郡',
    'with Zhongshan (406–381)': '并中山（406—381年）',
    'as before, without Zhongshan': '同前，不含中山',
    'measured in 342, before Hexi (330) and Shang (328) were lost': '以342年计，尚未失河西（330年）与上郡（328年）',
    'measured in 293, before Hedong was ceded (290–286)': '以293年计，尚未割河东（290—286年）',
    'Gu and Lingshou': '顾与灵寿',
    'with the lands taken from Yan (314)': '并取自燕之地（314年）',
    'measured in 309': '以309年计',
}

# ---------------------------------------------------------------- D4: notes the site used to hide
def name_note(en, zh):
    """V47 notes on alternative names: plain words, still naming the other polities (V47 needs a note)."""
    m = re.fullmatch(r'Also the display name of (.+) \(name-uniqueness check\)', en)
    z = re.fullmatch(r'亦为(.+)之显示名（名称唯一性检查）', zh)
    if not m or not z:
        return None
    others_en, others_zh = m.group(1), z.group(1)
    many = ';' in others_en
    return ((f'Also the name of other polities in this database: {others_en}' if many
             else f'Also the name of another polity in this database: {others_en}'),
            f'本库亦有他政权以此为名：{others_zh}')

POLITY_NOTES = {
    'P00303': ('No English Wikipedia article covers the Nara–Heian state as such ("Nara period" and "Heian period" are period articles), so no Wikipedia or Wikidata link is given.',
               '英文维基无专述奈良—平安国家之条目（“奈良时代”“平安时代”为时代条目），故不设维基百科与维基数据链接。'),
    'P00399': ('No English Wikipedia article covers Dayining (it is treated in "Dachanghe" and "Duan Siping"), so no Wikipedia or Wikidata link is given.',
               '英文维基无大义宁专条（见“大长和”“段思平”条），故不设维基百科与维基数据链接。'),
    'P00426': ('No English Wikipedia article of its own: the period is treated in "Song dynasty", so no Wikipedia or Wikidata link is given.',
               '英文维基无此时期专条（见“宋朝”条），故不设维基百科与维基数据链接。'),
    'P00519': ('No English Wikipedia article of its own: the period is treated in "Song dynasty", so no Wikipedia or Wikidata link is given.',
               '英文维基无此时期专条（见“宋朝”条），故不设维基百科与维基数据链接。'),
    'P00678': ('Named "Kara Del", the English Wikipedia title of the kingdom, rather than after its city of Qamil (as for Qingyuan Prefecture).',
               '名称取王国之英文维基标题“Kara Del”，不用城名“Qamil”（同清源军之例）。'),
    'P00831': ('Present-day countries counted for part of the period: Mongolia from 1691; eastern Kazakhstan (Ili and Tarbagatai lands, 1759–1864); Taiwan 1683–1895',
               '部分时期计入之今国：蒙古自1691年；哈萨克斯坦东部（伊犁与塔尔巴哈台之地，1759—1864年）；台湾1683—1895年'),
    'P01032': ('Present-day countries counted for part of the period: Korea 1905–1945 (protectorate, then annexed), Taiwan 1895–1945, the South Seas Mandate 1914/1919–1945',
               '部分时期计入之今国：朝鲜1905—1945年（先保护后吞并），台湾1895—1945年，南洋委任统治地1914/1919—1945年'),
    'P01365': ('No English Wikipedia article covers Dazhong as a state (it is treated in "Gao Shengtai" and "Dali Kingdom"), so no Wikipedia or Wikidata link is given.',
               '英文维基无大中国专条（见“高昇泰”“大理国”条），故不设维基百科与维基数据链接。'),
    'P02177': ('No English Wikipedia article on the lordship itself ("Lords of Verona" is a list, "Scaliger" the family); no Wikidata link is given.',
               '英文维基无该领地本身之条目（“维罗纳领主”为列表，“斯卡利杰里”为家族）；不设维基数据链接。'),
    'P02178': ('No English Wikipedia article on the state itself ("Lords of Padua" is a list, "Carraresi" the family); no Wikidata link is given.',
               '英文维基无该国本身之条目（“帕多瓦领主”为列表，“卡拉拉家族”为家族）；不设维基数据链接。'),
    'P02184': ('No English Wikipedia article on the state ("House of Malatesta" is a family article); Italian Wikipedia "Signoria di Rimini".',
               '英文维基无该国条目（“马拉泰斯塔家族”为家族条目）；意大利文维基“里米尼领地”。'),
    'P02186': ('No English Wikipedia article on the lordship ("Leo Gabalas" is a biography); Cliopatria "Domain of Rhodes".',
               '英文维基无该领地条目（“利奥·加巴拉斯”为人物条目）；Cliopatria作“罗得领地”。'),
    'P02192': ('No English Wikipedia article on the state ("Great Vlachia" is the regional name, "John I Doukas of Thessaly" a biography); "Principality of Thessaly" follows the English Wikipedia "Battle of Neopatras"; Cliopatria "Thessaly".',
               '英文维基无该国条目（“大弗拉基亚”为地区名，“色萨利的约翰一世·杜卡斯”为人物条目）；“色萨利公国”依英文维基“新帕特拉之战”；Cliopatria作“色萨利”。'),
    'P02199': ('No English Wikipedia article on the state ("Simeon Uroš" is a biography); named in the manner of the English Wikipedia "Realm of Stefan Dragutin".',
               '英文维基无该国条目（“西美昂·乌罗什”为人物条目）；名称仿英文维基“斯特凡·德拉古廷之国”。'),
    'P02207': ('No English Wikipedia article of its own: "Despotate of Arta" covers both houses (here they are separate); the qualifier names the house.',
               '英文维基无其专条：“阿尔塔专制国”兼述两家（本库分立之）；限定语注明家族。'),
    'P02209': ('No English Wikipedia article on the state ("Zenebishi family" is a family article; the name is the section heading of "Albanian principalities").',
               '英文维基无该国条目（“泽内比希家族”为家族条目；名称取自“阿尔巴尼亚诸公国”之章节标题）。'),
    'P02211': ('No English Wikipedia article on the state ("Arianiti family" and "Gjergj Arianiti"); the name is the one in the infobox of the English Wikipedia "Skanderbeg\'s rebellion".',
               '英文维基无该国条目（“阿里亚尼蒂家族”与“久尔吉·阿里亚尼蒂”）；名称取自英文维基“斯坎德培起义”信息框。'),
}

# ---------------------------------------------------------------- S448 D3 a: placement reasons restored (source notes)
# {ruler_id: (phrase_en, phrase_zh)} appended to the source note; the old stored values stay in the log only.
PLACEMENT = {
    'R000002': ('End set to fit the reign length', '止年依在位年数而定'),
    'R000003': ('Start placed to follow Hor-Aha', '始年接荷尔—阿哈'),
    'R000082': ('Placed to precede Intef I', '置于因特夫一世之前'),
    'R000083': ('Dated as in the infobox', '年代从信息框'),
    'R000122': ('Start as in the infobox', '始年从信息框'),
    'R000202': ('Placed before Apepi', '置于阿佩皮之前'),
    'R000280': ("Start as in UCL (1550), following Kamose", '始年从UCL之前1550年，以接卡摩斯'),
    'R000299': ("End as in UCL (1200)", '止年从UCL之前1200年'),
    'R000307': ('Start placed to follow Ramesses V', '始年接拉美西斯五世'),
    'R000312': ('Start placed to follow Ramesses X', '始年接拉美西斯十世'),
    'R000417': ('End as in the infobox', '止年从信息框'),
    'R001193': ('Start as in the list', '始年从列表'),
    'R001291': ('End as in the infobox', '止年从信息框'),
    'R004923': ('Start placed after Avantivarman', '始年置于阿槃底跋摩之后'),
    'R004996': ('Start placed to follow Georgios II', '始年接乔治奥斯二世'),
    'R009754': ("End as in the table (1404)", '止年从表中之1404年'),
    'R017135': ("Start as in the list", '起年从列表日期'),
    'R017365': ('Start at his taking office, not his election', '起年取其就任而非当选'),
}

# Ruler texts fixed by hand: {ruler_id: {column: text}}
RULER_TEXT = {
    'R028803': {'note_en': 'Son of Shaykh Ali Hindu; took Astarabad (c. 1356); fled to the Jalayirids before Timur (1384); killed in a revolt (1386)',
                'note_zh': '谢赫·阿里·欣杜之子；取阿斯塔拉巴德（约1356年）；帖木儿来时奔札剌亦儿家（1384年）；起兵被杀（1386年）'},
    'R017135': {'source_note_en': 'enwiki list: 28 Mar 1836 – 26 Feb 1839; WorldStatesmen: 28 Mar 1836 – 26 Feb 1839 (acting). Start as in the list',
                'source_note_zh': '英文维基列表：1836年3月28日—1839年2月26日；WorldStatesmen：1836年3月28日—1839年2月26日（代理）。起年从列表日期'},
    'R017365': {'note_zh': '特罗曾第三次国民议会选举其为执政官（1827年4月）；其抵希前由三人副执政委员会（格奥尔基奥斯·马夫罗米哈利斯、米拉伊蒂斯、纳科斯）以其名义治理；于纳夫普利翁遇刺'},
}

# ---------------------------------------------------------------- D2: source citations
SES = r'S\d{2,3}[a-z]?'
def clean_cite(s):
    """Session codes out of a citation; the accessed date stays in its own column (D2)."""
    o = s
    o = re.sub(r'\s+(?:in|from|at|during|for)\s+(?:sessions?\s+)?' + SES + r'(?:(?:,| and)\s*' + SES + r')*(?=[\s,;)\].]|$)', '', o)
    o = re.sub(r'\s*[,;]\s*' + SES + r'(?:(?:,| and|;)\s*' + SES + r')*(?=\s*[)\]])', '', o)
    o = re.sub(r'\s*\(\s*' + SES + r'(?:(?:,| and|;)\s*' + SES + r')*\s*\)', '', o)
    o = re.sub(r'(?<=[(\[])\s*' + SES + r'(?:(?:,| and)\s*' + SES + r')*\s*[,;:]\s*', '', o)
    o = re.sub(r'\s*[,;]\s*' + SES + r'(?:(?:,| and)\s*' + SES + r')*\s*$', '', o)
    return re.sub(r'\s{2,}', ' ', o).strip()

# Citations read by hand after the rule (other codes, or session codes the rule cannot place): {source_id: (old fragment, new)}
CITE_HAND = {
    'andes_independent_g17b1': [('; with the S345 extracts (', '; with the earlier search extracts (')],
    'maroons_independent_g17b1': [('; with the S345 extracts (', '; with the earlier search extracts (')],
    'boer_independent_g16b6': [('used at the screening (', 'used at the first reading (')],
    'csaplar_degovics_2019': [('(search extracts, S283 application)', '(search extracts)')],
    'hansard_anguilla_g18b3': [(' (web, S355 D2)', ' (web)')],
    'heintze_vassalage_independent': [('(search extracts, as read R3 and again 2026-11-30)', '(search extracts, read twice, the second time 2026-11-30)')],
    'homelands_independent_g16b8': [('Homelands independent sources (as S335 C052): ', 'Homelands independent sources: ')],
    'independent_g18b2': [(', UNB), via S352;', ', UNB);'), ('"Cuban Independence Movement", via S352;', '"Cuban Independence Movement";')],
    'kb_clans_g6c': [('Kotobank entries for the G6c records: ', 'Kotobank entries for the clans of Sengoku Japan: ')],
    'ottoman_maghreb_independent': [('Hathaway and Güner via the S284 screening for R1 (search extracts)', 'Hathaway and Güner (search extracts)')],
    'zhwiki_titles_s384': [(' variant-title APIs (C11a)', ' variant-title APIs')],
}

# ---------------------------------------------------------------- D4: a capital letter where the site used to add one
# scrub() capitalised the first letter of every note; the site now shows stored text, so short notes that open with a
# lower-case word are capitalised in the data (source names such as enwiki, Arabic articles and isiZulu-type names stay).
KEEP_LOWER = re.compile(r"^(?:[a-z]{2,3}wiki\b|[a-z]{2,3}wiki's|al-|isi[A-Z]|si[A-Z]|rTse|c\. |e\.g\.)")
def capitalise(t):
    if t and t[0].islower() and not KEEP_LOWER.match(t):
        return t[0].upper() + t[1:]
    return t

# ================================================================ D6: fixes found by the close sample (applied as patterns)
# The 300-cell sample (notes/review/S450-M1g6-sample.csv) found 25 faults (8.3 %): split artefacts in ruler notes, sources left in
# remarks, and ID-removal remnants of S446/S447 in both languages. Each fault is fixed below as a pattern over every row.

# --- displayed texts, every table except rulers' own split (EN, ZH)
TEXT_SUBS2 = [
    # method words left in Chinese (case notes, the rating standard, candidate and calibration lists, "close" items)
    (r'（领土检验案例说明）', ''), (r'；领土检验案例说明）', '）'), (r'依领土检验案例说明：', '依领土检验：'), (r'（依领土检验案例说明）', ''),
    (r'（依关于宣告政府之领土检验案例说明；另说：', '（另说：'), (r'不符领土检验（领土检验案例说明）：', '不符领土检验：'),
    (r'（证据检验案例说明）', ''), (r'（证据检验案例说明2）', '（仅为传说）'), (r'证据检验案例说明1：', ''),
    (r'依证据检验案例说明（第1条）保留此起始，因', '保留此起始，因'),
    (r'（事实独立检验世袭总督案例说明）', ''), (r'（自主继承之读法， ?事实独立检验案例说明）', '（自主继承之读法）'),
    (r'之例案例说明', '之例'), (r'不合世袭总督案例说明之自主继承检验第二标志', '不合世袭总督自主继承检验之第二标志'),
    (r'（世袭总督收尾事项）', ''), (r'；世袭总督收尾事项）', '）'), (r'（西亚收尾）', ''), (r'于西非收尾时已定：', '已定：'),
    (r'普罗旺斯在候选名单。', ''), (r'（早期候选名单：[^）]*）', ''), (r'。早期候选名单（[^）]*）$', '。'), (r'；早期候选名单$', ''),
    (r'。早期候选名单$', '。'), (r'；列入校准清单）', '）'), (r'（列入校准清单）', ''),
    (r'（显著性门槛表之希腊城邦行：', '（'), (r'（显著性门槛表之希腊城邦行）', ''),
    (r'（评级标准：', '（'), (r'；评分标准示例）', '）'),
    (r'诸泰法逐一检验（未达显著性门槛）；', ''), (r'（标签规则）', ''), (r'依标签规则定名：', '定名：'),
    # the same in English
    (r'The taifas are tested singly \(the significance filter not reached\); ', ''),
    (r'\(the Greek-poleis row of the significance filter table: ', '('), (r' \(the Greek-poleis row of the significance filter table\)', ''),
    (r' \(the label rule\)', ''), (r'Label by the label rule: ', 'Label: '),
    (r' \(the title rule\)', ''), (r'(dated|decided) by the title rule\b', r'\1 by the title'),
    (r'（(?:依)?(?:称号|名号)规则）', ''), (r'；(?:称号|名号)规则）', '）'), (r'，称号规则）', '）'),
    (r' \(an earlier candidate list: "[^"]*"\)', ''), (r'\. An earlier candidate list ?\("[^"]*"\)$', '.'), (r'; An earlier candidate list$', ''),
    # crosswalk mismatches noted in a displayed reason (the crosswalk is not shown)
    (r' Cliopatria matched it to Government of the Grand National Assembly \(wrong\)\.', ''), (r'Cliopatria误配至大国民议会政府。', ''),
    (r"\. Cliopatria's 500–1002 layer was matched to the Kingdom of York by the screen: wrong$", '.'), (r'。对照将Cliopatria之500—1002年图层匹配至约克王国，有误$', '。'),
    (r'; the screen matched Electorate of Saxony \(wrong\)$', ''), (r'；对照误配萨克森选侯国$', ''),
    (r' Cliopatria\'s "Irish Catholic Confederation" \(1642–1652\) was matched to Commonwealth of England in the screen \(wrong match\)\.', ''),
    (r'Cliopatria之“Irish Catholic Confederation”（1642—1652年）于对照中误配至英格兰共和国。', ''),
    # the territories list named as the site names it
    (r'\(administrations\.administrations\)', '(listed among the territories under outside rule)'),
    (r' \(administrations(?:, inside the span)?\)', ' (territories under outside rule)'), (r'\(administrations; ', '(territories under outside rule; '),
    (r'\badministrations Baymen', 'territories under outside rule: Baymen'),
    (r'(?:listed )?recorded as administrations\b', 'listed among the territories under outside rule'),
    (r'\bare administrations rows\b', 'are listed among the territories under outside rule'),
    (r'\bis an administrations row\b', 'is listed among the territories under outside rule'),
    (r'\bare administrations \(', 'are listed among the territories under outside rule ('), (r'\bare administrations\)', 'are listed among the territories under outside rule)'),
    (r'\bin two administrations\b', 'as two territories under outside rule'),
    (r'（另行记为行政区）', '（另列为受外来统治的领土）'), (r'记为行政区（同叙利亚）', '列为受外来统治的领土（同叙利亚）'),
    (r'recorded as administrations \(as for Syria\)', 'listed among the territories under outside rule (as for Syria)'),
    # rows "added" and "a row for": the database's own bookkeeping
    (r'\(State of Katanga added\)', '(the State of Katanga a separate polity)'), (r', Republic of Biafra added\)', ', the Republic of Biafra a separate polity)'),
    (r' \(added\)\.', '.'), (r'\(a row for a rival claimant\)', '(entered as a rival claimant)'),
    # second sample (S450 D6): links between polities named as the database records them, rules by criterion number
    (r' \(linked as (?:a restoration|a split|its successor)(?: of [^()]*(?:\([^()]*\))?[^()]*)?\)', ''),
    (r'; linked as a restoration(?: of [^()]*(?:\([^()]*\))?)?(?=\))', ''), (r', linked as a restoration\)', ')'),
    (r'(?<=polity) linked as a restoration\b', ''), (r'; linked as a restoration of Western Han\.', '.'),
    (r' \(linked as its successor, (a gap of \d+ years)\)', r' (\1)'),
    (r'the restoration rule criterion \d', 'the restoration rule'), (r"The restoration rule's criterion 1 fails", 'The restoration rule fails'),
    (r'criterion 5 of the restoration rule read as for Vengi', 'the restoration rule read as for Vengi'), (r'\(criterion 4; ', '('),
    (r'\(the restoration rule \(1\), \(4\); ', '(the restoration rule; '), (r'(Mahavamsa; )no\. 1: ', r'\1'),
    (r' \(the significance filter row "Classic Maya"\)', ''), (r'（显著性门槛“古典玛雅”行）', ''),
    (r'复辟规则第[\d一二三四五][条项款]', '复辟规则'), (r' \(criterion \d\)', ''), (r'（标准明列）', ''), (r'（标准明列阿曼1891年为此例）', '（阿曼1891年即此例）'), (r'（ ?\(\d\)）', ''),
    (r'（传统起年证据检验案例注第\d条）', ''), (r'（传统起年证据检验案例注第1条：', '（'), (r'依证据检验第1条保留，因', '保留，因'),
    (r'，第2条）', '）'), (r'（临界，第3条）', '（临界）'), (r'——临界，第3条）', '——临界）'), (r'（《大史》；第1条：', '（《大史》；'),
    (r'\(no Cliopatria polygon\)\.\d M\.', '(no Cliopatria polygon).'),
    (r'（本批复核）', ''), (r'本批未读到', '未读到'), (r'（法国治下之埃及及本批之记录）', '（法国治下之埃及）'), (r'岩望于本批记为暂缓。', ''), (r'（本批）', ''),
    (r'decided at the West Africa close: ', 'decided: '),
    # third sample (S450 D6)
    (r'于S3-G\d+-B\d+[a-z]?增补', '另行增补'), (r'于S3-G\d+-B\d+[a-z]?处理', '另行处理'), (r'于S3-G\d+-B\d+[a-z]?', ''),
    (r' under the significance filter row\b', ' under the significance filter'), (r'依显著性门槛行以', '依显著性门槛以'),
    (r'\(no Maluku entity in\)', '(no Maluku entity)'),
    (r'\(1954\); Free Territory of Trieste \(1947–1954\)\.', '(1954); the Free Territory of Trieste (1947–1954) is recorded separately.'),
]

# --- remnants of ID removal (S446, S447): a sentence left without its object, or "X is X". {key: [(old, new), ...]} EN and ZH
# "added" and "decided" left from the build notes (retired-ID register, Athenian archons, one exclusion)
TEXT_SUBS2 += [
    (r' \(added: in the list\)', ''), (r' \(added\)', ''),
    (r' decided: added, ', ': added as a polity, '), (r' decided: ', ': '), (r'已定：', '：'),
]

REMNANT = {
    'P00669#3': [('The titular despots in Hungary (1471–1537) are.', 'The titular despots in Hungary (1471–1537) are recorded separately.')],
    'P01170#1': [('the Aouzou Strip under Libyan occupation 1973–1994 is Libyan-occupied Aouzou Strip (1973–1994).',
                  'the Aouzou Strip under Libyan occupation (1973–1994) is listed among the territories under outside rule.'),
                 ('1973—1994年利比亚占领之奥祖地带见。', '1973—1994年利比亚占领之奥祖地带列为受外来统治的领土。')],
    'P01177#1': [('(the federation is Mali Federation)', '(the Mali Federation is a separate polity)'),
                 ('is recorded as Senegambia Confederation (1982–1989).', 'is a separate polity.'), ('另记为。', '另列为一政权。')],
    'P00127#1': [('is Gojoseon.', 'is a separate polity.'), ('见古朝鲜。', '另列为一政权。')],
    'P00766#1': [("return of 1554 is Abu Hassun's restoration at Fez)", 'return of 1554 is a separate polity)'),
                 ('重返为阿布·哈松于非斯之复辟', '重返另列为一政权')],
    'P00975#1': [('Gran Colombia is Republic of Colombia (Gran Colombia), ', 'Gran Colombia is a separate polity, '),
                 ('the State of Quito of 1811–1812 is recorded as State of Quito and the Free Province of Guayaquil of 1820–1822 is Free Province of Guayaquil)',
                  'the State of Quito of 1811–1812 and the Free Province of Guayaquil of 1820–1822 are separate polities)'),
                 ('大哥伦比亚为，1811—1812年基多国记为基多国，1820—1822年瓜亚基尔自由省为瓜亚基尔自由省）',
                  '大哥伦比亚、1811—1812年基多国与1820—1822年瓜亚基尔自由省皆另列为政权）')],
    'P01045#1': [('Gran Colombia is Republic of Colombia (Gran Colombia))', 'Gran Colombia is a separate polity)'), ('大哥伦比亚为）', '大哥伦比亚另列为一政权）')],
    'P01032#1': [('The state of Japan from 1952 is Japan.', 'The state of Japan from 1952 is a separate polity.'), ('1952年起之日本国为日本国。', '1952年起之日本国另列为一政权。')],
    'P01127#1': [('The Empire of Japan is Empire of Japan.', 'The Empire of Japan is a separate polity.'), ('日本帝国为大日本帝国。', '日本帝国另列为一政权。')],
    'P01249#1': [('(1997–2002) is State of Anjouan.', '(1997–2002) is a separate polity.'), ('昂儒昂国（1997—2002年）为昂儒昂国。', '昂儒昂国（1997—2002年）另列为一政权。')],
    'P01329#1': [('the Bogd Khanate is Bogd Khanate)', 'the Bogd Khanate is a separate polity)'), ('博克多汗国为博克多汗国）', '博克多汗国另列为一政权）')],
    'P01419#1': [('No enwiki of its own: "Duchy of Benevento" is Duchy of Benevento\'s article.', 'No English Wikipedia article of its own: "Duchy of Benevento" covers the earlier duchy.')],
    'P01420#1': [('No enwiki of its own: "Principality of Capua" is Principality of Capua (Lombard)\'s article.', 'No English Wikipedia article of its own: "Principality of Capua" covers the Lombard principality.')],
    'P00490#1': [('一系为，', '一系另列为一政权，')], 'P00604#1': [('（列为）', '（另列为一政权）')], 'P00735#4': [('1703年之复国为）', '1703年之复国另列为一政权）')],
    'P00870#1': [('此前为）', '此前另列为一政权）')], 'P00878#1': [('奥地利王国为）', '奥地利王国另列为一政权）')],
    'P01026#1': [('（列为）', '（另列为一政权）')], 'P01050#1': [('（列为）', '（另列为一政权）')], 'P01062#1': [('台湾之中华民国为，', '台湾之中华民国另列为一政权，')],
    'A0398': [('its military-civil administrations are.', 'its military-civil administrations are recorded separately.')],
    'A0734': [('1910年前之法属刚果见；', '1910年前之法属刚果另列；')],
    'A0752': [('The Kingdom of Burundi restored in 1962 is Kingdom of Burundi (Restored).', 'The Kingdom of Burundi restored in 1962 is a separate polity.'),
              ('1962年复国之布隆迪王国为。', '1962年复国之布隆迪王国另列为一政权。')],
    'A0754': [('German East Africa before it is German East Africa (1885–1919); independent Tanganyika is Tanganyika.',
               'German East Africa before it and independent Tanganyika are recorded separately.'),
              ('此前之德属东非为；独立之坦噶尼喀为坦噶尼喀。', '此前之德属东非与独立之坦噶尼喀皆另列。')],
    'A0840': [('the Argentine occupation of April–June 1982 is.', 'the Argentine occupation of April–June 1982 is recorded separately.'),
              ('1982年4—6月阿根廷占领为。', '1982年4—6月阿根廷占领另列。')],
    'A0853': [('（博里肯录为）', '（博里肯另列）')],
    'A0927': [('Newfoundland is.', 'Newfoundland is recorded separately.'), ('纽芬兰为。', '纽芬兰另列。')],
    'X1005': [('The revolutionary United Belgian States (1790) are.', 'The revolutionary United Belgian States (1790) are recorded separately.')],
    'X1116': [('The Genoese Maona from 1346 is.', 'The Genoese Maona from 1346 is recorded separately.')],
    'X1576': [('Recorded with the cultures of.', 'Recorded with the archaeological cultures.')],
    'X1578': [('is recorded with the cultures of.', 'is recorded with the archaeological cultures.'),
              ('Cholula after c. 1200 falls under', 'Cholula after c. 1200 is recorded separately.'), ('约1200年后之乔卢拉归', '约1200年后之乔卢拉另列。')],
    'E01764': [('Battle of Takkolam (Battle of Takkolam)', 'Battle of Takkolam'), ('塔克科拉姆之战（塔克科拉姆之战）', '塔克科拉姆之战'), ('（清理）', '')],
    'E02857': [('Battle of the Eclipse (Battle of the Eclipse)', 'Battle of the Eclipse'), ('日食之战（日食之战）', '日食之战')],
    'E03602': [('Iraqi invasion of Kuwait (Iraqi invasion of Kuwait)', 'Iraqi invasion of Kuwait'), ('伊拉克入侵科威特（伊拉克入侵科威特）', '伊拉克入侵科威特')],
    'E03603': [('Gulf War (Gulf War)', 'Gulf War'), ('海湾战争（海湾战争）', '海湾战争')],
    'P00210-03': [('490 to 522")', '490 to 522)'), ('490—522年”）', '490—522年）')],
    'R022009': [('军政府首脑（军政府首脑）', '军政府首脑')],
}

# --- ruler notes (S448 split artefacts)
SRC_HEAD = re.compile(r'^((?:Roemer, )?(?:Sircar \([^)]*\)|CHI III|CHIr \d+|EI \d+)|E-history\.kz "[^"]+")(?::\s*(.*))?$')
def ruler_fix(r):
    """Return (note_en, note_zh, source_note_en, source_note_zh) after the D6 patterns."""
    ne, nz, se, sz = r['note_en'], r['note_zh'], r['source_note_en'], r['source_note_zh']
    # I. Mladjov's chronologies, written "Imladjov" by the split
    se, sz = se.replace('Imladjov', 'I. Mladjov'), sz.replace('Imladjov', 'I. Mladjov')
    # a source named twice in a row ("CDLI: CDLI 2334–2279", "Bosworth; Bosworth by 745/1344")
    se = re.sub(r"\b(Bosworth|CDLI|History Files|WorldStatesmen|Livius|Iranica)[;:] \1\b(?!['’]):? ?", r'\1: ', se)
    sz = re.sub(r'(博斯沃思|CDLI|History Files|WorldStatesmen|Livius)[；：]\1[：]?', r'\1：', sz)
    se, sz = se.strip().rstrip(':').strip(), sz.strip().rstrip('：').strip()
    # a stray quotation mark in a list title ('(list of monarchs")')
    se = re.sub(r'\(list of ([^()"]+)"\)', r'(list of \1)', se)
    # a bare "WorldStatesmen" repeated at the end after its dates
    if re.search(r'WorldStatesmen:.*; WorldStatesmen$', se): se = se[:-len('; WorldStatesmen')]
    if re.search(r'WorldStatesmen：.*；WorldStatesmen$', sz): sz = sz[:-len('；WorldStatesmen')]
    # a scholar's head left in the remark ("Sircar (EI 31): founder") goes to the source note
    m = SRC_HEAD.match(ne)
    zm = re.match(r'^([^：]{2,30}?)(?:：(.*))?$', nz)
    if m and zm:
        head, tail = m.group(1), (m.group(2) or '').strip()
        zhead, ztail = zm.group(1), (zm.group(2) or '').strip()
        se = (se + '; ' if se else '') + head; sz = (sz + '；' if sz else '') + zhead
        ne = tail[:1].upper() + tail[1:] if tail else ''; nz = ztail
    # UCL Digital Egypt's reading (name and dates) left at the head of the remark goes back to UCL in the source note
    if se.endswith('UCL Digital Egypt') and sz.endswith('UCL数字埃及') and \
            re.match(r"^(?:The Upper Egyptian line: )?(?:[A-Z(][^.;]*?)?\d{3,4}(?:/\d+)?\??\s*[–-]\s*(?:c\. )?\d", ne):
        seg_e, _, rest_e = ne.partition('. ')
        seg_z, _, rest_z = nz.partition('。')
        se += ': ' + seg_e.rstrip('.'); sz += '：' + seg_z.rstrip('。')
        ne = rest_e.strip(); nz = rest_z.strip()
    # the database's row bookkeeping in a remark
    for a, b in ((r' \(added\)', ''), (r'; added\)', ')'), (r' \(one row\)', ''), (r'\(one row; ', '('), (r'; end added\)', ')'),
                 (r' \(end added\)', ''), (r' Listed whole: in office', '. In office')):
        ne = re.sub(a, b, ne)
    for a, b in ((r'（补入）', ''), (r'；补入）', '）'), (r'（一行）', ''), (r'；补终年）', '）'), (r'（补终止日期）', ''), (r'整行列录：', '。')):
        nz = re.sub(a, b, nz)
    return ne, nz, se, sz

RULER_TEXT2 = {
    'R000281': {'note_en': '1525–1506 (low chronology); 1525–1504', 'note_zh': '前1525—前1506年（低年表）；前1525—前1504年',
                'source_note_en': 'enwiki list no. 2, infobox 20 regnal years; UCL Digital Egypt',
                'source_note_zh': '英文维基列表第2位，信息框在位20年；UCL数字埃及'},
    'R035908': {'note_zh': '2025年10月6日辞职，10月10日再获任命（2026年12月在任）'},
    'R016936': {'source_note_zh': '英文维基列表：1838年12月9日—1840年7月20日。WorldStatesmen：阿莱克斯代理至1839年2月3日'},
    'R014711': {'source_note_zh': 'WorldStatesmen'},
    'R019990': {'note_en': '22 March 1924 – 23 June 1926 (died in office; Magnús Guðmundsson acted for 15 days, not listed)',
                'note_zh': '1924年3月22日—1926年6月23日（卒于任上；马格努斯·古兹蒙松代理15日，未列）',
                'source_note_en': 'enwiki "List of prime ministers of Iceland"; Alþingi, ministers since 1904',
                'source_note_zh': '英文维基“冰岛首相列表”；冰岛议会“1904年以来部长”'},
    'R026364': {'note_en': 'Son of Veṉṟumaṇkoṇḍa; allied with Vijayanagara against Madurai', 'note_zh': '文鲁曼孔达之子；与毗奢耶那伽罗结盟抗马杜赖',
                'source_note_en': 'enwiki "Sambuvarayar"; records of his 14th to 26th regnal years (EI 28); the Madhuravijayam introduction',
                'source_note_zh': '英文维基“桑布瓦拉亚”；有其第14至26年之铭文（《印度碑铭集》第28卷）；《马杜赖征服记》导言'},
}
