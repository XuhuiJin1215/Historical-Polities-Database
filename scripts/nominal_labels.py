"""Nominal-year labels in span notes (standards v1.44 §3 end notes and §2 I4/I6 case notes; S138b).

Standard form (S100, written into the standards in v1.44):
  English: "Nominal start: YEAR (what)."  "Nominal end: YEAR (what)."  "Traditional (nominal) start: YEAR (what)."
  Chinese: "名义起始：YEAR年（……）。"      "名义终止：YEAR年（……）。"      "传统（名义）起始：YEAR年（……）。"
check(en, zh) lists departures from the form (used by validate.py V46); normalise(en, zh) rewrites the regular older
wordings into it (used by changes/S138b_nominal_labels.py) and returns the notes unchanged where it cannot be sure.
"""
import re

EN_START, EN_END, EN_TRAD = 'Nominal start: ', 'Nominal end: ', 'Traditional (nominal) start: '
ZH_START, ZH_END, ZH_TRAD = '名义起始：', '名义终止：', '传统（名义）起始：'

# --- departures from the form -------------------------------------------------------------------------------
EN_BAD = [
    (re.compile(r'\bNominal start(?!: )(?! used)'), '"Nominal start" without ": "'),
    (re.compile(r'\bNominal end(?!: )'), '"Nominal end" without ": "'),
    (re.compile(r'\bNominal start used\b'), '"Nominal start used by …" (write "Nominal start: YEAR (…)")'),
    (re.compile(r'\b[Nn]ominally continued\b'), '"Nominally continued …" (v1.11 wording; write "Nominal end: YEAR (…)")'),
    (re.compile(r'\bNominal continuation\b'), '"Nominal continuation" (write "Nominal end: YEAR (…)")'),
    (re.compile(r'(?<!Traditional \()\bnominal (start|end)\b'), 'lower-case "nominal start/end" inside a sentence'),
    (re.compile(r'Traditional \(nominal\) start(?!: )'), '"Traditional (nominal) start" without ": "'),
]
ZH_BAD = [
    (re.compile(r'名义终结|名义终年'), '"名义终结/名义终年" (write "名义终止：")'),
    (re.compile(r'名义上延续至|名义延续至|名义延续：|名义上延续：|名义上在[^。；]{0,20}延续'), '"名义上延续…" (write "名义终止：YEAR年（……）")'),
    (re.compile(r'名义起始(?!：)'), '"名义起始" without "："'),
    (re.compile(r'名义终止(?!：)'), '"名义终止" without "："'),
    (re.compile(r'传统（名义）起始(?!：)'), '"传统（名义）起始" without "："'),
]

def labels(en, zh):
    """Which labels each language carries: (en_start, en_end, zh_start, zh_end)."""
    return (EN_START in en or EN_TRAD in en, EN_END in en, ZH_START in zh or ZH_TRAD in zh, ZH_END in zh)

def check(en, zh):
    out = [msg for rx, msg in EN_BAD if rx.search(en)] + [msg for rx, msg in ZH_BAD if rx.search(zh)]
    es, ee, zs, ze = labels(en, zh)
    if es != zs:
        out.append('start label in ' + ('English only' if es else 'Chinese only'))
    if ee != ze:
        out.append('end label in ' + ('English only' if ee else 'Chinese only'))
    return out

# --- rewriting the regular older wordings --------------------------------------------------------------------
ABBR = ('c', 'ch', 'cf', 'vol', 'no', 'pp', 'p', 'r', 'fl', 'd', 'b', 'St', 'Mt', 'Dr', 'ed', 'eds', 'trans', 'e.g', 'i.e')
YEAR = r'(?:c\. )?\d{1,4}(?: BCE| CE)?(?:s)?'

def _sentence_end(s, i):
    """Index of the full stop that ends the sentence beginning at or before i (depth 0, not an abbreviation)."""
    depth = 0
    k = i
    while k < len(s):
        ch = s[k]
        if ch in '(（':
            depth += 1
        elif ch in ')）':
            depth = max(0, depth - 1)
        elif ch == '.' and depth == 0:
            word = re.search(r'([A-Za-z.]+)$', s[:k])
            nxt = s[k + 1:k + 2]
            if word and word.group(1).rstrip('.') in ABBR and nxt == ' ' and s[k + 2:k + 3].isdigit():
                k += 1
                continue
            if word and word.group(1).rstrip('.') in ABBR and nxt == ' ' and s[k + 2:k + 3].islower():
                k += 1
                continue
            if nxt in ('', ' ', '\n'):
                return k
        k += 1
    return len(s)


def _merge_brackets(rest, op, cl, sep):
    """'(a); b' -> 'a; b' so that the caller can wrap it once: the leading bracket is merged into the label's own."""
    rest = rest.strip()
    if not rest.startswith(op):
        return rest
    depth = 0
    for k, ch in enumerate(rest):
        if ch == op:
            depth += 1
        elif ch == cl:
            depth -= 1
            if depth == 0:
                inner, after = rest[1:k], rest[k + 1:].lstrip(' ;；，,')
                return inner + (sep + after if after else '')
    return rest

def _wrap_en(s, m_start, label, year, rest_from):
    """Rewrite s[m_start:end-of-sentence] as 'label YEAR (rest).'"""
    end = _sentence_end(s, rest_from)
    rest = _merge_brackets(s[rest_from:end].strip().rstrip(';').strip(), '(', ')', '; ')
    new = f'{label}{year}' + (f' ({rest})' if rest else '') + '.'
    return s[:m_start] + new + s[end + 1:]

def _zh_end(s, i):
    depth = 0
    for k in range(i, len(s)):
        ch = s[k]
        if ch in '（(':
            depth += 1
        elif ch in '）)':
            depth = max(0, depth - 1)
        elif ch == '。' and depth == 0:
            return k
    return len(s)

def normalise_en(s):
    # "Nominal start 909 (…)." / "Nominal start 895." -> colon
    s = re.sub(r'\bNominal start (' + YEAR + r')(?=[ .;(:])', r'Nominal start: \1', s)
    # "Nominal start: 879: Wang …;" (after the step above) -> "Nominal start: 879 (Wang …)."
    while True:
        m = re.search(r'Nominal start: (' + YEAR + r'): ', s)
        if not m:
            break
        s = _wrap_en(s, m.start(), EN_START, m.group(1), m.end())
    # sentence-initial lower case
    s = re.sub(r'(^|[.;] )nominal start: ', lambda m: m.group(1) + EN_START, s)
    # "Nominally continued until YEAR: rest." / "(…)." / "." / ", when …."
    while True:
        m = re.search(r'\b[Nn]ominally continued (?:until|to) (' + YEAR + r')(?=[:.,; (])', s)
        if not m:
            break
        after = s[m.end():]
        if after.startswith(': '):
            s = _wrap_en(s, m.start(), EN_END, m.group(1), m.end() + 2)
        elif after.startswith(', when '):
            s = _wrap_en(s, m.start(), EN_END, m.group(1), m.end() + 7)
        elif after.startswith(', '):
            s = _wrap_en(s, m.start(), EN_END, m.group(1), m.end() + 2)
        elif after.startswith(' ('):
            s = _wrap_en(s, m.start(), EN_END, m.group(1), m.end())
        else:
            s = _wrap_en(s, m.start(), EN_END, m.group(1), m.end())
    # a "Nominal end:" that now follows a semicolon starts its own sentence
    s = re.sub(r'; (Nominal end: )', r'. \1', s)
    return s

def normalise_zh(s):
    s = s.replace('名义终结：', ZH_END).replace('名义终年：', ZH_END)
    s = re.sub(r'名义起始((?:约)?前?\d{1,4}(?:年代|年))', r'名义起始：\1', s)
    while True:
        m = re.search(r'名义上?延续至((?:约)?前?\d{1,4})年', s)
        if not m:
            break
        after = s[m.end():]
        end = _zh_end(s, m.end())
        rest = s[m.end():end]
        if rest.startswith(('：', '，')):
            rest = rest[1:]
        rest = _merge_brackets(rest, '（', '）', '；')
        if rest:
            new = f'{ZH_END}{m.group(1)}年（{rest}）。'
        else:
            new = f'{ZH_END}{m.group(1)}年。'
        s = s[:m.start()] + new + s[end + 1:]
    s = re.sub(r'；(名义终止：)', r'。\1', s)
    return s

def normalise(en, zh):
    return normalise_en(en), normalise_zh(zh)
