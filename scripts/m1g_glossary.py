"""M1g glossary rule (S446 D1 c, D3–D10 a): working codes inside sentences into plain words, EN and ZH.

Runs after the S445 rule (m1g_clean): it turns what that rule leaves into fixed plain phrases, then the S445 rule tidies again.

    import m1g_glossary as mg
    g = mg.Glossary('.')                      # loads the labels (as m1g_clean.Cleaner)
    new = g(text, 'en', path='data/spans.csv')

What it writes (S446 report §4): test names (I1–I6, V1–V3, T1–T3, F1–F3, R1–R3 without a letter, §3.3, §3.3a, §8, Ph2/Ph3,
T-C7) as named tests; rejected options ("D12 b: …", "under D5 b") as "another reading" / 另说; outcome codes as the plain
not-included labels; standards versions dropped; decision tags "D… a" dropped; internal IDs by the record's name without
years (D9). Session items (R4 a, "the S322 R4 a reading"), project history (S…, screening, batches) and anything it cannot
place are left alone, to be written by hand. `python scripts/m1g_glossary.py --test` runs the examples.
S447 (M1g-3) adds: regional() — the R items of the regional rules named by what they cover (a batch's bare "R2 a" read in its
region's rules); s447_rules() — administration heads, batch and stage references, region groups, the territory rule (§7b),
outcome codes after a colon and backticked field names.
"""
import os as _os, re, sys
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import m1g_clean as mc
from validate import code_hits

B, E = r"(?<![A-Za-z0-9_\-.§])", r"(?![A-Za-z0-9_\-])"

OUT = {  # exclusion outcomes (D8 a): the plain labels, as in vocab/enums.csv from S446
 'i1': ('not independent', '未事实独立'),
 'i2_t1': ('foreign relations held by another state', '对外关系受制于他国'),
 'i2_t2': ('government under a foreign authority', '政府受制于外国'),
 'i2_t3': ('a state made by a patron', '扶植国家'),
 'i3': ('no territory held for about a year', '未据领土约一年'),
 'i4': ('evidence too thin', '证据不足'),
 'i5_v1': ('ruler installed by an overlord', '君主由宗主所立'),
 'i5_v2': ('no army or revenue of its own', '无自有军队与财政'),
 'i5_v3': ('no wars or treaties of its own', '无自主战和'),
 'filter': ('below the significance filter', '未达显著性门槛'),
}
TEST = {  # named tests (D3 a)
 'I1': ('the independence test', '事实独立检验'), 'I2': ('the exclusion tests', '排除检验'),
 'I3': ('the territorial test', '领土检验'), 'I4': ('the evidence test', '证据检验'),
 'I5': ('the member and vassal tests', '成员与藩属检验'), 'I6': ('the significance filter', '显著性门槛'),
 'V1': ('the own-succession test', '自主继承检验'), 'V2': ('the own-means test', '自有军队与财政检验'),
 'V3': ('the own-wars-and-treaties test', '自主战和检验'),
 'T1': ('the foreign-relations test', '对外关系检验'), 'T2': ('the government test', '政府检验'),
 'T3': ('the patron test', '扶植检验'),
 'F1': ('the significance filter', '显著性门槛'), 'F2': ('the rank-or-list test', '位次或名单检验'),
 'F3': ('the dominion test', '支配检验'),
 'R1': ('the new-state-form rule', '新国体规则'), 'R2': ('the change-of-house rule', '易主规则'),
 'R3': ('the re-foundation rule', '重建规则'),
 'T-C7': ('the evidence-tier line', '证据等级界线'),
 '§3.3': ('the restoration rule', '复辟规则'), '§3.3a': ('the gap rule', '中断规则'), '§8': ('the label rule', '标签规则'),
 'Ph2': ('a mandatory phase boundary', '必设阶段分界'), 'Ph3': ('an optional phase boundary', '可设阶段分界'),
 'Ph5': ('the phase-length rule', '阶段长度规则'),
}
PH2 = {'a': ('a change of government type', '政体变更'), 'b': ('a change of ruling house', '统治家族更替'),
       'c': ('a span after a gap', '中断后之存续区间'), 'd': ('a dependency period', '依附时期'),
       'e': ('the final remainder', '最后残余')}
GROUP = {  # ranges and pairs
 'I1–I3': ('the independence, exclusion and territorial tests', '事实独立、排除与领土检验'),
 'I1–I4': ('the inclusion tests', '纳入检验'), 'I1–I6': ('the inclusion tests', '纳入检验'),
 'I1–I5': ('the inclusion tests', '纳入检验'), 'I2–I4': ('the exclusion, territorial and evidence tests', '排除、领土与证据检验'),
 'V1–V3': ('the vassal tests', '藩属检验'), 'V1–V2': ('the own-succession and own-means tests', '自主继承与自有军队财政检验'),
 'T1/T2': ('the foreign-relations and government tests', '对外关系与政府检验'),
 'T1–T3': ('the I2 tests', '排除检验'),
}

def _t(code, k):
    return TEST[code][k]

def gloss(s, lang):
    if not s or not code_hits(s): return s
    k = 0 if lang == 'en' else 1
    o = s
    # versions (D10 a)
    if lang == 'en':
        o = re.sub(r",?\s*as clarified in v\d\.\d+", '', o)
        o = re.sub(r"\s*\((?:standards )?v\d\.\d+\)", '', o)
        o = re.sub(r"\b(?:under|in|by) (?:standards )?v\d\.\d+(?= [A-ZIRFTV§])", '', o)
        o = re.sub(r"(?:standards )?" + B + r"v\d\.\d+" + E + r"\s*", '', o)
    else:
        o = re.sub(r"（(?:标准)?v\d\.\d+）", '', o)
        o = re.sub(r"(?:标准)?" + B + r"v\d\.\d+" + E, '', o)
    # outcome codes (D8 a)
    oc = r"`?(i\d(?:_[tv]\d)?|non_polity|filter)`?"
    if lang == 'en':
        def rec(m):
            c = m.group(2)
            if c == 'non_polity': return m.group(1) + 'listed as not a polity'
            if c not in OUT: return m.group(0)
            return m.group(1) + f'listed as not included ({OUT[c][0]})'
        o = re.sub(r"\b((?:is |are |was |were )?)recorded (?:as )?" + oc + E, rec, o)
        o = re.sub(r"\b((?:is |are |was |were )?)recorded under " + oc + E, rec, o)
    else:
        def rz(m):
            c = m.group(1)
            if c == 'non_polity': return '列为非政权'
            return f'列为未收录（{OUT[c][1]}）' if c in OUT else m.group(0)
        o = re.sub(r"(?:记录|记|录)为\s?" + oc + E, rz, o)
    # rejected options (D5 a)
    if lang == 'en':
        o = re.sub(r"\b(?:recorded|listed) (?:as )?`defer`", 'deferred (sources insufficient)', o)
        o = re.sub(r"\b[Uu]nder D\d{1,2} ?[bc](?:/[bc])?\b", lambda m: ('O' if m.group(0)[0] == 'U' else 'o') + 'n another reading', o)
        o = re.sub(r"(^|(?<=[.;(]\s)|(?<=\())D\d{1,2} ?[bc]: (?=[c\d–-]|start|end|from|to|before|after)", r"\1Another dating: ", o)
        o = re.sub(r"(^|(?<=[.;(]\s)|(?<=\())D\d{1,2} ?[bc]: ", r"\1On another reading: ", o)
        o = re.sub(r"([(;,]\s?)Another dating: ", r"\1another dating: ", o); o = re.sub(r"([(;,]\s?)On another reading: ", r"\1on another reading: ", o)
        o = re.sub(r"\bD\d{1,2} ?[bc] would\b", 'another reading would', o)
    else:
        o = re.sub(r"(?:记|录)为\s?`defer`", '暂缓（资料不足）', o)
        o = re.sub(r"依\s?D\d{1,2} ?[bc](?:/[bc])?则?", '依另说', o)
        o = re.sub(r"D\d{1,2} ?[bc][：:]", '另说：', o)
    # decision tags "D… a" standing in a bracket after other words: "(…; D6 a)" already dropped by m1g_clean
    # test names (D3 a)
    for g, pair in GROUP.items():
        o = re.sub(B + re.escape(g).replace('–', '[–—-]') + E, pair[k], o)
    o = re.sub(B + r"I5 V([123])" + E, lambda m: _t('V' + m.group(1), k), o)
    o = re.sub(B + r"I2 T([123])" + E, lambda m: _t('T' + m.group(1), k), o)
    o = re.sub(B + r"Ph2 ?([a-e])(?:[–-]([a-e]))?" + E,
               lambda m: (('a mandatory boundary: ' if k == 0 else '必设分界：') + PH2[m.group(1)][k]
                          + ((' and ' if k == 0 else '及') + PH2[m.group(2)][k] if m.group(2) else '')), o)
    if lang == 'en':
        o = re.sub(r"§3\.3a dependency gap", 'dependency gap', o)
        o = re.sub(r"\b(tests?) of R[123](?! ?[a-c]\b)", r"\1", o)
        o = re.sub(r"(§3\.3a?) (holds|applies)\b", lambda m: _t(m.group(1), 0) + ' applies', o)
        o = re.sub(r"\b(I[1-6]|V[1-3]|T[1-3]|F[1-3]) holds\b", lambda m: _t(m.group(1), 0) + (' are met' if m.group(1) in ('I2', 'I5') else ' is met'), o)
        o = re.sub(r"\b[Tt]he (I[1-6]|V[1-3]|T[1-3]|F[1-3]|T-C7) (?:test|tests|reading|rule|filter)\b", lambda m: _t(m.group(1), 0), o)
        o = re.sub(r"\b(?:the )?R([123]) internal(?: takeover)?\b", 'an internal takeover', o)
    for code in sorted(TEST, key=len, reverse=True):
        rx = (B + re.escape(code) + E) if not code.startswith('§') else (re.escape(code) + r"(?![a-z0-9.])")
        if code[0] == 'R':      # "R1 a", "R2 options", "R7 as read", "passes R2": session items, left for reading
            rx = r"(?<!passes )(?<!Rule )(?<!规则)" + rx + r"(?! \(standards| ?（标准)" + r"(?! ?[a-c](?![A-Za-z]))(?! options| \(read| as read| read|之读法|诸选项)"          # "R1 a" is a session item: left for reading
        o = re.sub(rx, TEST[code][k], o)
    o = history(o, lang)
    if lang == 'zh':
        o = re.sub(r"依\s+", '依', o)
        o = o.replace('检验检验', '检验').replace('显著性门槛筛选', '显著性门槛').replace('显著性筛选门槛', '显著性门槛')
        o = o.replace('显著性筛选', '显著性门槛')
    if lang == 'en':
        o = re.sub(r"\bthe the\b", 'the', o)
        o = re.sub(r"\b(passes|fails|meets|under|by|on|of) an? (?=(?:mandatory|optional))", r"\1 ", o)
    return o

def history(o, lang):
    """Project history (D6 a, D7 a): screening heads and earlier labels."""
    if lang == 'en':
        o = re.sub(r"^S\d{2,3}[a-z]? C\d{3}(?: \(tested\)| tested(?:: added)?)?[.:;,]\s*", '', o)
        o = re.sub(r"^(?:(?:S\d{2,3}[a-z]?|C\d{1,3}|D\d{1,2} a|X\d{4}|R\d a)[,;]?\s*)+(?:\((?:test|tested|first part|second part|third part|first kingdom)\))?[.;]\s*", '', o)
        o = re.sub(r"\b(?:the )?(label|qualifier of the label)(?: used)?(?: in the data)? before S\d{2,3}[a-z]?(?: \(S\d{2,3}[a-z]?\))?",
                   lambda m: 'an earlier ' + m.group(1) + ' in this database', o)
        o = re.sub(r"^(?:The|the) S\d{2,3}[a-z]? polity [PX]\d{5}(?: \(retired\))?$", 'Name of an earlier entry merged into this polity', o)
        o = re.sub(r"^Display label until S\d{2,3}[a-z]?$", 'Earlier label in this database', o)
        o = re.sub(r"\s*\(S49 (?:rule|case note) \d(?:, ([^()]*))?\)", lambda m: f" ({m.group(1)})" if m.group(1) else '', o)
        o = re.sub(r",? S49 (?:rule|case note) \d\)", ')', o)
        o = re.sub(r"\bthe S\d{2,3}(?:/S\d{2,3})? cut stands", 'the cut stands', o)
        o = re.sub(r",? S86 Samhan statelets\)", ')', o)
    else:
        o = re.sub(r"（S49规则\d(?:[，,]([^（）]*))?）", lambda m: f"（{m.group(1)}）" if m.group(1) else '', o)
        o = re.sub(r"（[^（）]{0,8}检验案例S\d{2,3}）", '', o)
        o = re.sub(r"S\d{2,3}(?:/S\d{2,3})?之切分保留", '此分期保留', o)
        o = re.sub(r"[，,]\s?S86 三韩小国）", '）', o)
        o = re.sub(r"^S\d{2,3}[a-z]? C\d{3}[；;，,。：:]\s*", '', o)
        o = re.sub(r"^(?:(?:S\d{2,3}[a-z]?|C\d{1,3}|D\d{1,2} a|X\d{4}|R\d a)[，,；;、]?\s*)+(?:（(?:检验|已检验|第一部分|第二部分|第三部分|第一王国)）)?[。；;]\s*", '', o)
        o = re.sub(r"S\d{2,3}[a-z]?以前(?:之)?标签", '本库旧用标签', o)
        o = re.sub(r"^S\d{2,3}[a-z]?之政体[PX]\d{5}(?:（已停用）)?$", '并入本政权之旧条目名称', o)
    return o

class Glossary:
    def __init__(self, repo='.'):
        self.clean = mc.Cleaner(repo)
        labels = mc.load_labels(repo)
        self.labels = {i: (re.sub(r"\s*\([^()]*\d[^()]*\)\s*$", '', en), re.sub(r"\s*[（(][^()（）]*\d[^()（）]*[)）]\s*$", '', zh))
                       for i, (en, zh) in labels.items()}
    def ids(self, s, lang):
        k = 0 if lang == 'en' else 1
        def rep(m):
            if m.group(1)[0] == 'X':     # exclusion records are often group records: never named here (S446 sample)
                pre = s[max(0, m.start() - 14):m.start()]
                if re.search(r"(?:recorded (?:in|as|under)|记于|另作记录|见)\s*$", pre): return '\x01'
                return '\x00'
            lab = self.labels.get(m.group(1))
            if not (lab and lab[k]): return m.group(0)
            before = s[max(0, m.start() - 90):m.start()]
            core = re.sub(r"\s*[(（].*?[)）]", '', lab[k])
            words = [w for w in re.findall(r"[\w'’-]+", core) if len(w) >= 4 and w.lower() not in mc.STOP] if k == 0 else [core[:2]]
            if core and (core in before or any(w in before for w in words)):
                return '\x00'                       # the name stands just before it: the ID is dropped
            lab_ = lab[k]
            if len(lab_) > (45 if k == 0 else 20): lab_ = re.sub(r"\s*[(（][^()（）]*[)）]", '', lab_)
            return lab_
        o = re.sub(r"(?<![A-Za-z0-9_\-.])([PXUAEL]\d{4,5})(?![A-Za-z0-9_\-])", rep, s)
        o = re.sub(r"recorded (?:in|as|under)\s*\x01", 'recorded separately', o)
        o = re.sub(r"(?:记于|另作记录|见)\s*\x01", '另录', o)
        o = o.replace('\x01', '')
        o = re.sub(r"\s*[,，、;；]?\s*\x00", "", o)
        return o
    def __call__(self, text, lang, path='', session=None):
        d = self.clean(text, lang, path)
        if not code_hits(d): return d
        if path == 'data/exclusions.csv' and rules_session(session):   # S447: bare R items of a batch are its region's rules
            d = regional(d, lang, session)
        g = gloss(d, lang)
        if code_hits(g):                       # S447 extensions
            g = regional(g, lang, session)
            g = s447_rules(g, lang)
        g = self.ids(g, lang)
        g = self.clean(g, lang, path)
        return g

TESTS = [
 ('en', 'Under D5 b the polity would end in 1101.', 'On another reading the polity would end in 1101.'),
 ('en', 'D12 b: start 1820, Waterboer\'s election.', 'Another dating: start 1820, Waterboer\'s election.'),
 ('en', 'Ends with the founding (6 August 1538; D6 b: 1537).', 'Ends with the founding (6 August 1538; another dating: 1537).'),
 ('en', 'Iuput II of Leontopolis are recorded i4.', 'Iuput II of Leontopolis are listed as not included (evidence too thin).'),
 ('en', 'it passes by F3, ruling for far more', 'it passes by the dominion test, ruling for far more'),
 ('en', 'a new polity by the historiography test of v1.11 R2', 'a new polity by the historiography test'),
 ('en', '§3.3 holds: the same royal house', 'the restoration rule applies: the same royal house'),
 ('en', '(1300; §3.3a dependency gap)', '(1300; dependency gap)'),
 ('en', '(1323; Ph2 d: a fief)', '(1323; a mandatory boundary: a dependency period: a fief)'),
 ('en', 'tested under R1 a: its paramount', 'tested under R1 a: its paramount'),
 ('zh', '依D1 b则自此起算', '依另说自此起算'),
 ('zh', '记为i4。', '列为未收录（证据不足）。'),
 ('zh', '依F3通过', '依支配检验通过'),
]

TESTS_S447 = [   # (function, lang, session, text, expected)
 ('regional', 'en', 'S328', 'Below the dominion test under R2 a.', 'Below the dominion test under the reading for the Great Lakes kingdoms and the chiefdoms of the Tanzanian interior.'),
 ('regional', 'en', None, '(the Rus appanage reading S184 R4 a)', '(the Rus appanage reading)'),
 ('regional', 'en', 'S236', 'Under R3 b they would be added.', 'On another reading they would be added.'),
 ('regional', 'zh', None, '依S335 R4 a始终不合扶植检验', '依“宣布独立之黑人家园”之例始终不合扶植检验'),
 ('rules', 'en', None, 'W10 (retired P01023): the Superior Governing Junta', 'the Superior Governing Junta'),
 ('rules', 'en', None, 'Tested in B1.', ''),
 ('rules', 'en', None, 'the land is tested in B8 with the rest', 'the land is tested separately with the rest'),
 ('rules', 'en', None, 'Area: derived under §7b from the core', 'Area: derived from the core'),
 ('rules', 'zh', None, '其后之伊玛目国（897年起）于各自批次检验。', '其后之伊玛目国（897年起）另行检验。'),
]

def _test():
    bad = 0
    for lang, s, want in TESTS:
        got = gloss(s, lang)
        if got != want:
            bad += 1; print(f'FAIL [{lang}] {s}\n   got  {got}\n   want {want}')
    for fn, lang, sess, s, want in TESTS_S447:
        got = regional(s, lang, sess) if fn == 'regional' else s447_rules(s, lang)
        if got != want:
            bad += 1; print(f'FAIL [{fn} {lang}] {s}\n   got  {got}\n   want {want}')
    n = len(TESTS) + len(TESTS_S447)
    print(f'{n - bad}/{n} examples pass'); return bad


# ---------------------------------------------------------------- S447 (D2 a, D4 a): the regional rules by their content
# The R items of the regional rules (standards "Decided in Sxxx: the … Rules — … R1 a, …") named by what they cover.
# A batch session's bare "R2 a" is read in the rules of its region (the screening session that set them).
RANGES = [(86, 126, 'S86'), (128, 146, 'S128'), (147, 150, 'S147'), (151, 175, 'S151'), (176, 183, 'S176'), (184, 216, 'S184'),
          (217, 226, 'S217'), (227, 229, 'S227'), (230, 238, 'S230'), (239, 249, 'S239'), (250, 283, 'S250'), (284, 296, 'S284'),
          (297, 313, 'S297'), (314, 321, 'S314'), (322, 334, 'S322'), (335, 344, 'S335'), (345, 351, 'S345'), (352, 355, 'S352'),
          (356, 362, 'S356'), (363, 365, 'S363')]
RULES = {  # (rules session, item): (decided letter or '', EN, ZH)
 ('S128', 'R1'): ('b', 'the Malay–Indonesian negeri', '马来—印尼诸国（negeri）'), ('S128', 'R2'): ('', 'the Philippine bayan', '菲律宾巴扬'),
 ('S128', 'R3'): ('b', 'the Tai müang and the Shan states', '傣族勐与掸邦'), ('S128', 'R4'): ('a', 'polities known from foreign records', '仅见于外国记载之政权'),
 ('S128', 'R5'): ('', 'states founded behind a foreign army', '外军扶持下建立之国家'), ('S128', 'R7'): ('', 'colonial treaties in the archipelago', '群岛之殖民条约'),
 ('S147', 'R1'): ('a', 'chiefdoms of Oceania', '大洋洲酋邦'), ('S147', 'R2'): ('a', 'Samoa in 1889', '1889年之萨摩亚'),
 ('S147', 'R3'): ('a', 'the Kīngitanga', '毛利王运动'), ('S147', 'R4'): ('a', 'proclaimed governments that do not command the forces holding the territory', '不掌控据地武装之宣告政府'), ('S147', 'R5'): ('a', 'the Hawaiian Kingdom', '夏威夷王国'),
 ('S151', 'R1'): ('a', 'sāmanta dynasties', '萨曼塔诸王朝'), ('S151', 'R2'): ('a', 'Mughal mansabdar kings', '莫卧儿曼萨卜达尔诸王'),
 ('S151', 'R3'): ('a', 'the Himalayan, Kathiawar, Malabar and palegar systems', '喜马拉雅、卡提阿瓦、马拉巴尔与帕莱加尔体系'),
 ('S151', 'R4'): ('a', 'coin-attested polities', '仅见于钱币之政权'), ('S151', 'R5'): ('a', 'the Indus cities', '印度河城市'),
 ('S151', 'R6'): ('a', 'insurgent administrations', '叛乱行政'), ('S151', 'R7'): ('a', "the Company's treaties", '东印度公司条约'),
 ('S176', 'R1'): ('a', 'the Sogdian and Tokharistan principalities', '粟特与吐火罗斯坦诸公国'), ('S176', 'R2'): ('a', 'the Kazakh jüz', '哈萨克玉兹'),
 ('S176', 'R3'): ('a', 'the small khanates and mirdoms', '小汗国与米尔国'), ('S176', 'R4'): ('a', 'the Timurid divisions', '帖木儿诸分国'),
 ('S176', 'R5'): ('a', "the Soviet people's republics", '苏维埃人民共和国'), ('S176', 'R6'): ('a', 'the Siberian principalities', '西伯利亚诸公国'),
 ('S176', 'R7'): ('a', 'the Bactria–Margiana centres', '巴克特里亚—马尔吉亚纳中心'),
 ('S184', 'R1'): ('a', 'Elam', '埃兰'), ('S184', 'R2'): ('a', 'the Bronze Age kingdoms', '青铜时代诸王国'), ('S184', 'R3'): ('a', 'the Iron Age city-states', '铁器时代城邦'),
 ('S184', 'R4'): ('a', 'family confederations and appanages', '家族联盟与封地'), ('S184', 'R5'): ('a', 'the Kurdish emirates', '库尔德诸酋长国'),
 ('S184', 'R6'): ('a', 'Ottoman provincial houses', '奥斯曼行省世家'), ('S184', 'R7'): ('a', 'Arabian town-emirates and sultanates', '阿拉伯城镇酋长国与苏丹国'),
 ('S184', 'R8'): ('a', 'the Islamic State', '伊斯兰国'),
 ('S217', 'R1'): ('a', "the Rus' principalities", '罗斯诸公国'), ('S217', 'R2'): ('a', 'the Cossack Hetmanate', '哥萨克酋长国'),
 ('S217', 'R3'): ('a', 'rival governments in a civil war', '内战中之对立政府'), ('S217', 'R4'): ('a', 'Dagestan and Circassia', '达吉斯坦与切尔克斯'),
 ('S217', 'R5'): ('a', 'Livonia', '利沃尼亚'), ('S217', 'R6'): ('a', 'Ichkeria', '伊奇克里亚'),
 ('S227', 'R1'): ('a', 'the early kingdoms of the Danes and the Svear', '早期丹人与斯韦阿尔人诸王国'), ('S227', 'R2'): ('a', 'Norse assembly communities', '诺斯议会共同体'),
 ('S227', 'R3'): ('a', 'the Grand Duchy of Finland', '芬兰大公国'), ('S227', 'R4'): ('a', 'Denmark and Norway under German occupation', '德占丹麦与挪威'),
 ('S230', 'R1'): ('a', 'the HRE filter in the German lands', '德意志诸邦之神圣罗马帝国门槛'), ('S230', 'R2'): ('b', 'the fragmentation of Poland', '波兰分裂时期'),
 ('S230', 'R3'): ('d', 'the German states of 1806–1866', '1806—1866年之德意志诸邦'), ('S230', 'R4'): ('a', 'the Swiss cantons and associates', '瑞士诸州与盟友'),
 ('S239', 'R1'): ('a', 'the French great fiefs', '法兰西大封国'), ('S239', 'R2'): ('a', 'the Irish kingdoms', '爱尔兰诸王国'),
 ('S239', 'R3'): ('b', 'Imperial Burgundy', '帝国勃艮第'), ('S239', 'R4'): ('a', 'the French State', '法兰西国'), ('S239', 'R5'): ('a', 'the Burgundian State and the Netherlands', '勃艮第国家与尼德兰'),
 ('S250', 'R1'): ('b', 'Imperial and Papal Italy', '帝国与教皇治下之意大利'), ('S250', 'R2'): ('a', 'the Etruscan, Latin and Italic city-states', '伊特鲁里亚、拉丁与意大利诸城邦'),
 ('S250', 'R3'): ('a', 'the taifas', '泰法诸国'), ('S250', 'R4'): ('b', 'the Catalan counties', '加泰罗尼亚诸伯国'),
 ('S250', 'R5'): ('b', 'Macedon and the Antigonids', '马其顿与安提柯王朝'), ('S250', 'R6'): ('b', 'the Independent State of Croatia', '克罗地亚独立国'),
 ('S284', 'R1'): ('a', "houses holding power beside the Porte's pashas", '与奥斯曼帕夏并立之世家'), ('S284', 'R2'): ('a', 'the Tuareg confederations', '图阿雷格联盟'),
 ('S284', 'R3'): ('a', 'divisions within a reigning house', '在位王族内部之分立'),
 ('S297', 'R1'): ('a', 'the emirates of the Sokoto Caliphate', '索科托哈里发国诸埃米尔国'), ('S297', 'R2'): ('a', 'the Gold Coast and Akan states', '黄金海岸与阿肯诸国'),
 ('S297', 'R3'): ('a', 'protection treaties in West Africa', '西非保护条约'),
 ('S314', 'R1'): ('a', 'the Congo Free State', '刚果自由邦'), ('S314', 'R2'): ('a', 'the Grassfields chiefdoms', '草原地区诸酋邦'),
 ('S314', 'R3'): ('a', 'the Lunda and Luba satellite kingdoms', '隆达与卢巴之附属王国'), ('S314', 'R4'): ('a', 'protection treaties in Central Africa', '中部非洲保护条约'),
 ('S322', 'R1'): ('a', 'the Swahili city-states', '斯瓦希里城邦'), ('S322', 'R2'): ('a', 'the Great Lakes kingdoms and the chiefdoms of the Tanzanian interior', '大湖诸王国与坦桑尼亚内陆酋邦'),
 ('S322', 'R3'): ('a', 'the Zemene Mesafint', '王子时代'), ('S322', 'R4'): ('a', 'protection treaties in East Africa', '东非保护条约'),
 ('S322', 'R5'): ('a', "regional administrations during a state's collapse", '国家崩溃期间之地方行政'),
 ('S335', 'R1'): ('a', 'the southern African chiefdoms', '南部非洲酋邦'), ('S335', 'R2'): ('a', 'the Boer and Griqua republics', '布尔与格里夸共和国'),
 ('S335', 'R3'): ('a', 'Portuguese vassalage in Angola and the Zambezi', '安哥拉与赞比西之葡萄牙藩属关系'), ('S335', 'R4'): ('a', 'the homelands declared independent', '宣布独立之黑人家园'),
 ('S345', 'R1'): ('a', 'the Andean señoríos and the Muisca', '安第斯诸领地与穆伊斯卡'), ('S345', 'R2'): ('a', 'the Mapuche and the frontier peoples', '马普切与边疆民族'),
 ('S345', 'R3'): ('a', 'maroon polities and their peace treaties', '逃奴政权及其和约'), ('S345', 'R4'): ('a', 'the provinces of the independence unions', '独立联盟之诸省'),
 ('S352', 'R1'): ('a', 'the Taíno cacicazgos', '泰诺酋邦'), ('S352', 'R2'): ('a', 'colonial governors and revolutionary regimes that professed allegiance', '宣称效忠之殖民总督与革命政权'),
 ('S356', 'R1'): ('a', 'the Postclassic city-states of central Mexico and Oaxaca', '墨西哥中部与瓦哈卡之后古典城邦'),
 ('S356', 'R2'): ('a', 'the members of the Aztec Triple Alliance', '阿兹特克三国同盟之成员'),
 ('S363', 'R1'): ('a', 'the Haudenosaunee Confederacy and its member nations', '豪德诺索尼联盟及其成员'),
 ('S363', 'R2'): ('a', 'indigenous nations under treaties of protection', '受保护条约约束之原住民族'),
}

def rules_session(s):
    n = int(re.sub(r'\D', '', s or '') or 0)
    for a, b, r in RANGES:
        if a <= n <= b: return r

def regional(o, lang, session=None):
    """'(S322) R5 a', 'the S184 R4 a reading', 'under R2 a' (the row's region) → the rule by what it covers (S447 D4 a)."""
    if not o or not re.search(r"(?<![A-Za-z0-9])R\d", o): return o
    k = 2 if lang == 'zh' else 1
    def name(sess, item, letter):
        rs = rules_session(sess) if sess else rules_session(session)
        if sess and sess in [x[2] for x in RANGES]: rs = sess
        t = RULES.get((rs, item))
        if not t: return None
        if letter and t[0] and letter != t[0]: return '\x02'        # a rejected option: another reading
        return t[k]
    rx = (r"(?:(?<![A-Za-z0-9])(?:the |The )?(S\d{3})(?:'s)?[ ,]*(?:rule )?|(?<![A-Za-z0-9])(S\d{3})之?|(?<![A-Za-z0-9])(?:the |The )?)"
          r"(R\d)(?: ?\(?([a-d])\)?(?![A-Za-z]))?(?: (reading|note|row|rule|test|case note|cases|case|options?)(?: of S\d{3})?)?(?:之(?:解读|读法|附注|注释|说明|注|例|检验))?")
    def rep(m):
        sess = m.group(1) or m.group(2)
        t = name(sess, m.group(3), m.group(4))
        if t is None: return m.group(0)
        if t == '\x02': return 'another reading' if lang == 'en' else '另说'
        if lang == 'en':
            return f'the reading for {t}'
        return f'“{t}”之例'
    if lang == 'en':     # a code beside its own description is dropped ("the Rus appanage reading S184 R4 a")
        o = re.sub(r"\b(the |The )(?:S\d{3}[ ,]*)?R\d ?(?:\(?[a-d]\)?)? (reading|note|row|rule|test)( of| for)\b", r"\1\2\3", o)
        o = re.sub(r"\b(reading|readings|note|row|rule|case note)( of [^,;:()]{1,40}?)? (?:S\d{3}[ ,]*)?R\d(?: ?[a-d])?(?![A-Za-z0-9])", r"\1\2", o)
    else:
        o = re.sub(r"(?:S\d{3} ?)?R\d ?[a-d]?之(?=[一-鿿]{2,12}(?:解读|读法))", '', o)
    o = re.sub(rx, rep, o)
    if lang == 'en':
        o = re.sub(r"\b[Uu]nder another reading\b", lambda m: ('O' if m.group(0)[0] == 'U' else 'o') + 'n another reading', o)
        o = re.sub(r"\bthe reading for ([^,;:()]+?) reading\b", r"the reading for \1", o)
        o = re.sub(r"(?<=[a-z]) \(the reading for ([^()]+)\)", r" (the reading for \1)", o)
    else:
        o = o.replace('依另说则', '依另说').replace('依“', '依“')
    return o

# ---------------------------------------------------------------- S447 (D2 a): fixed patterns of the remaining tables
REGION = {'G01': ('East Asia', '东亚'), 'G02': ('Southeast Asia', '东南亚'), 'G03': ('Oceania', '大洋洲'), 'G04': ('South Asia', '南亚'),
          'G05': ('Central and North Asia', '中亚与北亚'), 'G06': ('West Asia', '西亚'), 'G07': ('East Europe', '东欧'),
          'G08': ('North Europe', '北欧'), 'G09': ('Central Europe', '中欧'), 'G10': ('West Europe', '西欧'), 'G11': ('South Europe', '南欧'),
          'G12': ('North Africa', '北非'), 'G13': ('West Africa', '西非'), 'G14': ('Central Africa', '中部非洲'), 'G15': ('East Africa', '东非'),
          'G16': ('Southern Africa', '南部非洲'), 'G17': ('South America', '南美洲'), 'G18': ('the Caribbean', '加勒比'),
          'G19': ('Central America', '中美洲'), 'G20': ('North America', '北美洲')}
BT = r"(?:G\d{2} )?B\d{1,2}[a-z]?(?: (?:and|or) B?\d{1,2}[a-z]?)?"           # batch reference
EN_RULES = [
 # administration heads (W10 = the administrations table): bookkeeping
 (r"^W10 (?:at the G\d{2} close|\([^()]*(?:\([^()]*\)[^()]*)*\))?:\s*", ''),
 (r"^W10:\s*", ''),
 # re-checks at the Stage 3 close
 (r"\bRe-checked under the territorial test note at the Stage 3 close: fails, as\b", 'It fails the territorial test, as'),
 (r"\bRe-checked under the territorial test note at the Stage 3 close: fails\b", 'It fails the territorial test'),
 (r"\bRe-checked (?:under [^:]{1,60} )?at the Stage 3 close: ", ''),
 (r"\bS\d{3} era-name sweep \(", 'Found in the era-name lists ('),
 # batches
 (r"(?:^|(?<=[.;]\s))(?:Tested|Recorded|Treated|Decided) in " + BT + r"\.\s*", ''),
 (r"\b(tested|treated|recorded|entered|handled|screened|decided|written|added|left|is|are|was|were)( singly| separately)? (?:in|for|to) (?:their|its|the) (?:own |later |respective |next )?batch(?:es)?\b", r"\1 separately"),
 (r"\b(tested|treated|recorded|entered|handled|screened|decided|written|added|left|carried|is|are|was|were)( singly| separately)? (?:in|for|to|with) " + BT + r"(?! [A-Z])", r"\1 separately"),
 (r"\b(?:is|are) for " + BT + r"\b", 'are treated separately'),
 (r"\s*\((?:this batch|by this batch|in this batch|recorded in this batch)\)", ''),
 (r",? (?:and )?a record of this batch", ''), (r",? by this batch\b", ''), (r",? (?:in|for) this batch\b", ''),
 (r"\(not read\)", '(not read)'),
 (r"\bseparately separately\b", 'separately'), (r"\bseparately singly\b", 'singly'),
 # project stages
 (r"\s*\(?(?:carried|handed over|deferred) (?:from|to) (?:the )?(?:G\d{2}(?: close)?|Stage \d(?: close)?)\)?", ''),
 (r"\s*\((?:S\d{3}[a-z]? )?D\d{1,2} a deferred it here\)", ''),
 (r"\bOn another reading (?:they|it|the record|each) would be deferred to the Stage 3 close\b", 'On another reading the decision would be deferred'),
 (r",? (?:for|on|listed for|joins|is on|on the list of) the Stage 3 close(?: item)?", ''),
 (r";? the case (?:joins|is on) the Stage 3 close item(?=\))", ''), (r"\s*\((?:the case )?(?:joins|is on) the Stage 3 close item\)", ''),
 (r"\bat the Stage 3 close\b", 'later'), (r"\bthe Stage 3 close\b", 'a later check'),
 (r"\bStage 2 lists? S\d{2,3}(?: [^()]{0,0})?", 'An earlier candidate list'), (r"\bthe Stage 2 list\b", 'an earlier candidate list'),
 (r"\b(?:as read|the reading|read) (?:in|of) Stage 2\b", 'as read before'),
 (r"\b(?:kept A )?as in Stage 2\b", lambda m: ('kept A' if m.group(0).startswith('kept') else '').strip()),
 (r",? for the calibration list", ''), (r"\bthe calibration list\b", 'a later check'),
 (r"\bnot screened separately\b", 'not tested separately'), (r"\bscreened (separately|one by one|singly|in their batch)\b", r"tested \1"),
 (r"\b(?:is|are) screened with\b", 'are tested with'),
 (r"\bnot read (?:in )?this session\b", 'not read'),
 # region groups
 (r"\bthe (G\d{2}) close\b", lambda m: 'the ' + REGION[m.group(1)][0] + ' close' if m.group(1) in REGION else m.group(0)),
 (r"\(?(?:a )?G\d{2} hand-over\)?", ''), (r"\bhanded over from (?:S\d{3} )?[A-Z][a-z]+(?: and [A-Z][a-z]+)?\)", ')'),
 (r"\bbelong to (G\d{2}) and (G\d{2})\b", lambda m: f'are recorded under {REGION[m.group(1)][0]} and {REGION[m.group(2)][0]}'),
 (r"\b(?:belongs?|go(?:es)?) to (G\d{2})\b", lambda m: f'are recorded under {REGION[m.group(1)][0]}'),
 (r"\b(?:in|from) (G\d{2})\b(?! [A-Z])", lambda m: f'{m.group(0).split()[0]} {REGION[m.group(1)][0]}' if m.group(1) in REGION else m.group(0)),
 (r"\bthe (G\d{2}) (reading|HRE rule|rule)\b", lambda m: 'the HRE filter' if 'HRE' in m.group(2) else 'the ' + m.group(2)),
 (r"\b(?:a )?G4 (?:test|candidate)\b", 'tested separately'),
 # the territory rule (§7b) and other sections
 (r"\bderived under §7b\b", 'derived'), (r"\b(?:standards )?§7b(?: D\d)?(?=[:)])", 'the territory rule'),
 (r"\(standards §7b: ", '('), (r"\bunder §7b\b", 'under the territory rule'), (r"\b(?:standards )?§7b\b", 'the territory rule'),
 (r"\s*\(§10 S4\)", ''), (r"\bstandards §7 relations\b", 'the relations table'),
 # outcome code after a colon (exclusion reasons): ": i5_v3 with Bone."
 (r":\s*`?(i\d(?:_[tv]\d)?|filter)`?,? (?:with|inside|beside) ", lambda m: f": not included ({OUT[m.group(1)][0]}), with " if m.group(1) in OUT else m.group(0)),
 (r"(?:^|(?<=[.;:]\s)|(?<=\())`?(i\d(?:_[tv]\d)?|filter)`?(?=[.;),]|$| \()", lambda m: f"not included ({OUT[m.group(1)][0]})"),
 (r":\s*`?non_polity`?", ': not a polity'),
 (r"`(i\d(?:_[tv]\d)?|filter)` (under|until)\b", lambda m: f"not included ({OUT[m.group(1)][0]}) {m.group(2)}"),
 (r"\bare `?(i\d(?:_[tv]\d)?)`?\b", lambda m: f"are not included ({OUT[m.group(1)][0]})"),
 # backticked field names (D6 a)
 (r"`restoration_of` ([A-Z])", r"linked as a restoration of \1"), (r"\(`restoration_of`\)", '(linked as a restoration)'),
 (r"\blinked by `restoration_of`", 'linked as a restoration'), (r"`restoration_of`", 'restoration link'),
 (r"\bno `enwiki` is set\b", 'no English Wikipedia link is set'), (r"`enwiki`", 'English Wikipedia link'),
 (r"\bkept as `vassal_of` ", 'recorded as a vassal of '), (r"`vassal_of`", 'vassal link'),
 (r"\bstays? `disputed`", lambda m: m.group(0).replace('`disputed`', 'disputed')), (r"`(disputed|probable|certain|possible|nominal|part|defer)`", r"\1"),
 (r"`(lineage|type|role|status|precision)`", r"\1"),
]
ZH_RULES = [
 (r"^W10(?:（[^（）]*）)?[：:]\s*", ''),
 (r"第三阶段收尾依领土检验案例说明复检：不合，因其", '其不合领土检验，因其'),
 (r"第三阶段收尾依领土检验案例说明复检：", ''),
 (r"S\d{3}年号普查（", '见于年号表（'),
 (r"(?:^|(?<=[。；]))于" + BT + r"检验。", ''),
 (r"于(?:相应|各自|其|本)批次", '另行'), (r"(?:于|在)" + BT + r"(检验|处理|记录|录入|写入|增补|判定)", r"另行\1"),
 (r"属" + BT + r"(?=[。；，）]|$)", '另行处理'),
 (r"（本批次(?:记录|所记)?）", ''), (r"本批次(?:记录|所记)?", ''), (r"分区批次中", ''), (r"于分区批次中", ''), (r"(?:并)?见" + BT + r"(?:及后续批次)?", '另录'),
 (r"及后续批次", ''), (r"批次", ''),
 (r"（?(?:S\d{3}[a-z]? )?D\d{1,2} ?a暂缓至此）?", ''), (r"[（(]?自G\d{2}转来[）)]?", ''), (r"[（(]?转至G\d{2}[）)]?", ''),
 (r"依另说[，,]?(?:该记录|其)?(?:将)?(?:推迟|延)至第三阶段收尾", '依另说则暂缓决定'),
 (r"（(?:本案)?(?:已)?(?:并入|列入)第三阶段收尾(?:之)?事项）", ''), (r"[；，]?(?:本案)?(?:已)?(?:并入|列入)第三阶段收尾(?:之)?事项", ''), (r"于第三阶段收尾时", '其后'), (r"第三阶段收尾", '其后之复核'),
 (r"第二阶段S\d{2,3}(?:清单|名单)", '早期候选名单'), (r"(?:如|按|同)第二阶段(?:之读法)?", lambda m: '如前' if '读法' not in m.group(0) else '同前之读法'),
 (r"（第二阶段之读法）", ''), (r"[，,]?列入校准名单", ''),
 (r"(?:于|在)(G\d{2})(?![一-鿿]{0,2}批)", lambda m: '于' + REGION[m.group(1)][1] if m.group(1) in REGION else m.group(0)),
 (r"属(G\d{2})与(G\d{2})", lambda m: f'归入{REGION[m.group(1)][1]}与{REGION[m.group(2)][1]}'),
 (r"(G\d{2})收尾", lambda m: REGION[m.group(1)][1] + '收尾' if m.group(1) in REGION else m.group(0)),
 (r"G4候选", '另行检验'),
 (r"依§7b推算", '推算'), (r"(?:标准)?§7b(?: D\d)?", '领土归属规则'), (r"[（(]§10 S4[）)]", ''),
 (r"[：:]\s*`?(i\d(?:_[tv]\d)?|filter)`?[，,]?(?:附于|归于|随|与)", lambda m: f"：未收录（{OUT[m.group(1)][1]}），属" if m.group(1) in OUT else m.group(0)),
 (r"(?:^|(?<=[。；：（]))`?(i\d(?:_[tv]\d)?|filter)`?(?=[。；），]|$|（)", lambda m: f"未收录（{OUT[m.group(1)][1]}）"),
 (r"[：:]\s*`?non_polity`?", '：非政权'),
 (r"`restoration_of`\s?", '复辟关联'), (r"`enwiki`", '英文维基链接'), (r"`vassal_of`", '藩属关联'),
 (r"`(disputed|probable|certain|nominal|part|defer)`", lambda m: {'disputed': '有争议', 'probable': '很可能', 'certain': '确定', 'nominal': '名义', 'part': '部分', 'defer': '暂缓'}[m.group(1)]),
 (r"周代筛选", '周代显著性门槛'),
]
def s447_rules(o, lang):
    if not o: return o
    for rx, rep in (EN_RULES if lang == 'en' else ZH_RULES):
        o = re.sub(rx, rep, o)
    o = o.replace('the member and vassal tests the vassal tests', 'the vassal tests').replace('成员与藩属检验藩属检验', '藩属检验')
    return o

if __name__ == '__main__':
    sys.exit(1 if _test() else 0) if '--test' in sys.argv else print(__doc__)
