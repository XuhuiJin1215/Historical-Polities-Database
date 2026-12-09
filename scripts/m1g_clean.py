"""M1g rule cleaner: working codes out of the displayed texts, EN and ZH (S444 D1–D5, D8, D11; S445).

    import m1g_clean as mc
    clean = mc.Cleaner('.')                 # loads polity, exclusion, event, administration, union and lineage labels
    new = clean('The kingdom (D3 a; S184 C047).', 'en', path='data/spans.csv')   # -> 'The kingdom.'

What the rule does, in order (each step leaves prose alone):
  1. V29 acknowledgements ("V29: checked against P…-…") are removed; the pair goes to docs/accepted-warnings.csv (S444 D5 a).
  2. Fixed phrases: bookkeeping ("added in S100 (screening C137)", "(W1 acting rule)") removed; "I1 not breached" in plain words.
  3. Internal IDs: dropped when the name stands within the 90 characters before them, else replaced by the label when it is
     short (≤ 45 characters EN, ≤ 20 ZH, without brackets); otherwise left for reading (S444 D4 a).
  4. Brackets: a segment made only of codes and connecting words ("S185 D3 a", "screening C137", "G9.2 reading 2") is
     dropped, a code head is cut ("§4.2 D: patron named" -> "patron named"); empty brackets go. In lineages and relations a
     bracket holding only R1, R2 or R3 becomes the boundary rule in plain words (S444 D3 a).
  5. Sentences: one made only of codes is dropped; a code head is cut ("D4 a: passes from …" -> "Passes from …"), and the
     inclusion tests used as heads become plain words ("I1: …" -> "Independence: …", "I3：…" -> "有效领土控制：…").
  6. Punctuation tidied. A cell is written only if no working code is left (V48); the rest is read by hand (M1g-2, M1g-3).
Run `python scripts/m1g_clean.py --test` for the examples below.
"""
import csv as _csv, os as _os, re, sys
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from validate import CODE_RX, code_hits

CODE = CODE_RX.pattern
FILL_EN = (r"(?:\b(?:a|b|c|[A-DS]|and|or|see|cf\.|under|per|reading(?:s)?(?: \d)?|rule|rules|row|record|note|screening|decision|"
           r"decided|session|tests?|checked|check|the|in|of|as|by|from|on|standards|standard|rubric|criterion(?: \d)?|list|candidate|batch|"
           r"part \d|first|second|v|legacy|noticed|added|raised|listed|found|moved|entered|kept|proposed|deferred|re-read|read|done|applied|"
           r"approved|confirmed|amended|cut|split|merged|retired|set|named|item|case|point|question|after|with)\b)")
FILL_ZH = r"(?:已核对|已核|规则|读法[一二三四五六]?|筛选|筛查|决定|会话|标准|见|依|按|据|之|与|及|和|或|检验|核对|记录|候选|批次|准则|第\s?\d+\s?[项条部分]|第一部分|行|所|新增|已检验|经检验|中|于|时)"
SEP = r"[\s,，;；:：/+&–—\-、]"
TOKEN = rf"(?:{CODE}|{FILL_EN}|{FILL_ZH}|{SEP})"
CODE_ONLY = re.compile(rf"^(?:{TOKEN})*$", re.I)

_ID = re.compile(r"(?<![A-Za-z0-9_\-./])[PXUAEL]\d{4,5}(?:-\d{2})?(?![A-Za-z0-9_\-])")

def _pure(seg):
    """Only codes and connecting words; an internal ID left by the ID step is never dropped (S444 D4 a)."""
    seg = seg.strip().rstrip('.。')
    return bool(seg) and bool(code_hits(seg)) and bool(CODE_ONLY.match(seg)) and not _ID.search(seg)

HEAD = re.compile(rf"^(?!D\d{{1,2}} ?[bc]\b)(?:(?:{CODE})(?:{SEP}|\b[a-cA-DS]\b|\breading \d\b)*)+\s*[:：]\s*")

# plain words for test codes used as a head ("I1: own era names …")
HEAD_WORDS = {'en': {'I1': 'Independence', 'I2': 'Exclusion tests', 'I3': 'Territorial control', 'I4': 'Evidence',
                     'I5': 'Member and vassal tests', 'I6': 'Systems filter'},
              'zh': {'I1': '事实独立', 'I2': '排除检验', 'I3': '有效领土控制', 'I4': '证据', 'I5': '成员与藩属检验', 'I6': '多政体筛选'}}

FIXED = {
 'en': [
  (r"\s*\(W1 acting rule\)", ''),
  (r"\bI1 not breached\b", 'independence not breached'),
  (r"\b(?:added|noticed|raised|listed|entered|found|kept|proposed|deferred|moved|tested|recorded) in S\d{2,3}[a-z]?\b(?: \((?:screening )?C\d{3}\))?", ''),
 ],
 'zh': [
  (r"未违I1", '未违事实独立'),
  (r"S\d{2,3}[a-z]?新增(?:（(?:筛选|筛查)C\d{3}）)?", ''),
 ],
}

def _brackets(s, lang):
    """Drop the code-only segments of a bracket, keep the others with their own separators."""
    def br(m):
        a, inner, b = m.group(1), m.group(2), m.group(3)
        if not code_hits(inner): return m.group(0)
        toks = re.split(r"(\s*[;；,，、]\s*)", inner)          # segment, separator, segment, …
        segs, seps = toks[0::2], toks[1::2]
        keep = []
        for i, seg in enumerate(segs):
            if not seg or _pure(seg): continue
            seg = HEAD.sub('', seg)
            if not seg or _pure(seg): continue
            keep.append((seps[i - 1] if i and keep else '', seg))
        if not keep: return ''
        return a + ''.join(sep + seg for sep, seg in keep) + b
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"([（(])([^()（）]*)([)）])", br, s)
    return s

def _sentences(s, lang):
    parts = re.split(r"(?<=[。])" if lang == 'zh' else r"(?<=[.])\s+(?=[A-Z§(\"“'])", s)
    out = []
    for p in parts:
        if _pure(p): continue
        m = HEAD.match(p)
        if m:
            k = m.group(0).strip(' :：')
            if k in HEAD_WORDS[lang]:
                p = HEAD_WORDS[lang][k] + (': ' if lang == 'en' else '：') + p[m.end():]
            else:
                p = p[m.end():]
                if lang == 'en' and p: p = p[:1].upper() + p[1:]
        if p.strip(): out.append(p)
    return ('' if lang == 'zh' else ' ').join(out).strip()

R_WORDS = {'en': {'R1': 'a new state form', 'R2': 'the ruling house replaced by force', 'R3': 'collapse and re-foundation'},
           'zh': {'R1': '新国体', 'R2': '以武力更替统治家族', 'R3': '崩溃后重建'}}

def clean(s, lang='en', ids=None, plain_r=False):
    if not s or not code_hits(s): return s
    o = s
    if plain_r:   # lineages, relations: "(R3)" / "（R3）" carries the boundary rule
        o = re.sub(r"([（(])\s*(R[123])(?: ?[a-c])?\s*([)）])", lambda m: m.group(1) + R_WORDS[lang][m.group(2)] + m.group(3), o)
    o = re.sub(r"\s*V29: checked(?: against [^\s.()]+)?(?: \((?:[^()]|\([^()]*\))*\))?\.", '', o)
    o = re.sub(r"V29：(?:已与[^\s。（）]+)?(?:核对|已核对)(?:（(?:[^（）]|（[^（）]*）)*）)?。", '', o)
    for rx, rep in FIXED[lang]:
        o = re.sub(rx, rep, o)
    if ids: o = ids(o, lang)
    o = _brackets(o, lang)
    o = _sentences(o, lang)
    o = re.sub(r"\s+([.,;:。；，：])", r"\1", o)
    o = re.sub(r"([（(])\s+", r"\1", o); o = re.sub(r"\s+([)）])", r"\1", o)
    o = re.sub(r"[;；,，:：]\s*([)）.。])", r"\1", o)
    o = re.sub(r"[;；,，]\s*$", '', o)
    o = re.sub(r"(?<![\d.。])([.。])\1(?![.。])", r"\1", o)      # a doubled stop; not "18.." (unknown digits) or "..." (S447)
    o = re.sub(r"\s{2,}", ' ', o).strip()
    o = re.sub(r"^[\s:：;；,，.。]+", '', o)
    if o and lang == 'en' and not s.startswith(o[:12]): o = o[:1].upper() + o[1:]
    return o

# ---- internal IDs (S444 D4 a): dropped beside the name, else replaced by the label --------------------------
STOP = {'kingdom', 'empire', 'state', 'republic', 'of', 'the', 'and', 'sultanate', 'emirate', 'duchy', 'county', 'principality',
        'khanate', 'dynasty', 'first', 'second', 'third', 'later', 'early', 'great', 'grand', 'people', "people's", 'democratic',
        'federal', 'united', 'union', 'battle', 'siege', 'war', 'treaty', 'colony', 'protectorate', 'british', 'french', 'india'}
def load_labels(repo):
    L = {}
    def rd(p):
        with open(_os.path.join(repo, p), encoding='utf-8', newline='') as f: return list(_csv.DictReader(f))
    for r in rd('data/polities.csv'):
        en = r['name_en'] + (f" ({r['qualifier_en']})" if r['qualifier_en'] else '')
        zh = r['name_zh'] + (f"（{r['qualifier_zh']}）" if r['qualifier_zh'] else '')
        L[r['polity_id']] = (en, zh)
    for p, k in (('data/exclusions.csv', 'exclusion_id'), ('data/events.csv', 'event_id'), ('data/administrations.csv', 'admin_id'),
                 ('data/unions.csv', 'union_id'), ('data/lineages.csv', 'lineage_id')):
        for r in rd(p): L[r[k]] = (r['name_en'], r['name_zh'])
    return L

def make_ids(labels):
    IDRX = re.compile(r"(?<![A-Za-z0-9_\-./])([PXUAEL]\d{4,5})(?![A-Za-z0-9_\-])")
    RANGE = re.compile(r"([,，]\s*)?([PXUAEL]\d{4,5})\s?[–-]\s?([PXUAEL]\d{4,5})(?![A-Za-z0-9_\-])")
    def near(text, lab, lang):
        if lang == 'zh':
            core = re.sub(r"[（(].*?[)）]", '', lab)
            return bool(core) and (core in text or (len(core) >= 3 and core[:2] in text))
        words = [w.lower() for w in re.findall(r"[\w'’-]+", re.sub(r"\(.*?\)", '', lab)) if len(w) >= 4 and w.lower() not in STOP]
        low = text.lower()
        return any(w in low for w in words) or re.sub(r"\s*\(.*?\)", '', lab).lower() in low
    def short(lab, lang):
        return len(lab) <= (45 if lang == 'en' else 20) and not re.search(r"[(（]", lab if lang == 'zh' else lab.replace(' (', '', 1))
    def fn(s, lang):
        k = 0 if lang == 'en' else 1
        def rng(m):
            a, b = m.group(2), m.group(3)
            if a in labels and b in labels:
                before = s[max(0, m.start() - 160):m.start()]
                if near(before, labels[a][k], lang) and near(before, labels[b][k], lang): return '\x00'
            return m.group(0)
        s = RANGE.sub(rng, s)
        def rep(m):
            pid = m.group(1)
            if pid not in labels: return m.group(0)
            lab = labels[pid][k]
            pre = s[:m.start()].rstrip(' ')
            post = s[m.end():].lstrip(' ')
            apposed = pre[-1:] in ('(', '（', ',', '，', '、', ';', '；') and post[:1] in (')', '）', ',', '，', '、', ';', '；', '(', '（', '')
            if lang == 'zh':          # "赫鲁利王国X0923": the name runs straight into the ID
                core = re.sub(r"[（(].*?[)）]", '', lab)
                if any(len(core) >= n and (pre.endswith(core[-n:]) or pre.endswith(core[:n])) for n in (5, 4, 3)): return '\x00'
            if apposed and near(s[max(0, m.start() - 90):m.start()], lab, lang): return '\x00'     # the name stands beside it
            depth = sum(1 if c in '(（' else -1 for c in pre if c in '()（）')
            if pid[0] in 'XAE' and depth > 0:     # inside a bracket: an exclusion, administration or event label
                lab = re.sub(r"\s*[(（][^()（）]*[)）]\s*$", '', lab)    # without its years
            return lab if short(lab, lang) else m.group(0)
        o = IDRX.sub(rep, s)
        # tidy only where an ID was dropped (marked \x00): "Shu, P01445; …" -> "Shu; …", "(P01362)" -> ""
        o = re.sub(r"\s*[,，、]?\s*\x00\s*(?=[;；)）,，、]|$)", '', o)
        o = re.sub(r"\s*[,，、]\s*\x00\s*(?=[(（])", ' ' if lang == 'en' else '', o)
        o = re.sub(r"([(（])\s*\x00\s*[;；,，、]?\s*", r"\1", o)
        o = o.replace('\x00', '')
        o = re.sub(r"\(\s*\)|（\s*）", '', o)
        return o
    return fn

class Cleaner:
    """The rule with the label table of a repository loaded once."""
    PLAIN_R = {'data/lineages.csv', 'data/relations.csv'}
    def __init__(self, repo='.'):
        self.ids = make_ids(load_labels(repo))
    def __call__(self, text, lang, path=''):
        return clean(text, lang, self.ids, plain_r=path in self.PLAIN_R)

TESTS = [   # (language, input, expected); labels are not loaded for these
    ('en', 'Limited evidence; no test can be read (G5): a young dynastic kingdom.', 'Limited evidence; no test can be read: a young dynastic kingdom.'),
    ('en', 'Corsairing is raiding, credited under Military (G3.1); the Saharan caravan trade ordinary (§4.1 C).',
           'Corsairing is raiding, credited under Military; the Saharan caravan trade ordinary.'),
    ('en', 'A Polish fief, beaten again in 1519-1521 (§4.2 D: patron named).', 'A Polish fief, beaten again in 1519-1521 (patron named).'),
    ('en', 'S3-G05-B4 (S180): the Kart maliks of Herat. Start 1245 (S180 D1 a): Shams al-Din took Herat.',
           'The Kart maliks of Herat. Start 1245: Shams al-Din took Herat.'),
    ('en', 'S3-G06-B6 (S190): S184 C047 (R3 a). The Neo-Hittite kingdom of Kammanu.', 'The Neo-Hittite kingdom of Kammanu.'),
    ('en', 'From Narmer (c. 3100; Ph3: the whole valley and Delta): one kingdom.', 'From Narmer (c. 3100; the whole valley and Delta): one kingdom.'),
    ('en', 'Area: about 30 thousand km². Population: about 1 million; rough estimate. V29: checked against P00176-25 (the same layer or estimate in another phase).',
           'Area: about 30 thousand km². Population: about 1 million; rough estimate.'),
    ('en', 'Nominal submission; own ruler, army and succession (I1 not breached)', 'Nominal submission; own ruler, army and succession (independence not breached)'),
    ('en', 'Centred on Nakijin; added in S100 (screening C137)', 'Centred on Nakijin'),
    ('en', 'Under a month, not entered (W1 acting rule) (D15 a)', 'Under a month, not entered'),
    ('en', 'History. I1: own era names and army. I3: a territory for a year (S86 D1 a). Evidence tier A (I4 v1.24): records.',
           'History. Independence: own era names and army. Territorial control: a territory for a year. Evidence tier A: records.'),
    ('en', 'Cliopatria v0.21 polygon (Maratha Empire, 1677–1686).', 'Cliopatria v0.21 polygon (Maratha Empire, 1677–1686).'),
    ('en', 'Recorded i2_t1 with the United States (X0377).', 'Recorded i2_t1 with the United States (X0377).'),   # left for reading
    ('zh', '海盗劫掠属军事（G3.1）；撒哈拉商队贸易一般（§4.1 C）。', '海盗劫掠属军事；撒哈拉商队贸易一般。'),
    ('zh', 'S3-G05-B4（S180）：赫拉特之卡尔特马利克。1245年为始（S180 D1 a）：据赫拉特。', '赫拉特之卡尔特马利克。1245年为始：据赫拉特。'),
    ('zh', '人口：约0.6百万；粗略估计。V29：已与P01565-01核对（另一阶段之同一图层或估计）。', '人口：约0.6百万；粗略估计。'),
    ('zh', '未见其自主对外行动（I5 V3）（S163记录）', '未见其自主对外行动'),
    ('en', 'The stored end is 1902 (D7 b: 1900).', 'The stored end is 1902 (D7 b: 1900).'),
    ('zh', '（不另录基督教总行：基督教、新教与天主教之分档合计将逾100%，V23）', '（不另录基督教总行：基督教、新教与天主教之分档合计将逾100%）'),
    ('zh', '人口：约80千（无统计存世；数量级；V29：已核）。', '人口：约80千（无统计存世；数量级）。'),
    ('en', 'enwiki "Travancore": son of the king (1795, R7 a)', 'enwiki "Travancore": son of the king (1795)'),
    ('en', 'Legacy value 3 M kept. V29: checked against P00411-07 (the same Cliopatria polygon (Dali), by design).', 'Legacy value 3 M kept.'),
    ('en', 'Population: about 60 thousand (no count survives; order of magnitude; V29: checked).', 'Population: about 60 thousand (no count survives; order of magnitude).'),
    ('zh', '名义臣服；自有君主、军队与继承（未违I1）', '名义臣服；自有君主、军队与继承（未违事实独立）'),
    ('zh', '冲绳三山之北者；S100新增（筛选C137）', '冲绳三山之北者'),
]

def _test():
    bad = 0
    for lang, s, want in TESTS:
        got = clean(s, lang)
        if got != want:
            bad += 1
            print(f'FAIL [{lang}] {s}\n   got  {got}\n   want {want}')
    print(f'{len(TESTS) - bad}/{len(TESTS)} examples pass')
    return bad

if __name__ == '__main__':
    if '--test' in sys.argv:
        sys.exit(1 if _test() else 0)
    print(__doc__)
