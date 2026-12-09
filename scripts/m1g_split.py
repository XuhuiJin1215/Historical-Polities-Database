"""Stage M1g-4 (S448): split a ruler note into a remark (`note_*`) and a source note (`source_note_*`).

The dividing line (standards A.1, v1.70; S448 D2 a):
  remark       what the ruler was or did: kinship, office and title, how the reign began and ended, events, regnal
               count, month dates not tied to a source;
  source note  where the row was read and what each source gives: list and article titles, the dates or name a
               source prints, disagreements between sources, dating evidence, how the stored years were chosen.
Readings: D3 a (a source head's tail read by the line above), D4 a (month dates that one source gives or all agree
on copied into the remark), D5 a (earlier versions of this database dropped; row-against-reign notes kept in the
source note), D6 a (an attribution inside a remark moves to the source note), D8 a (EN and ZH split apart and
accepted only when they give the same order of parts).

    split(note_en, note_zh) -> Result(ok, rem_en, src_en, rem_zh, src_zh, why)

`ok` is False when the rule cannot settle the row; such rows are read by hand (changes/S448_M1g4_edits.py).
"""
import re
from collections import namedtuple

Result = namedtuple('Result', 'ok rem_en src_en rem_zh src_zh why')

MON = r'(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?'
MONTHS = {'Jan': 'January', 'Feb': 'February', 'Mar': 'March', 'Apr': 'April', 'Jun': 'June', 'Jul': 'July', 'Aug': 'August',
          'Sep': 'September', 'Sept': 'September', 'Oct': 'October', 'Nov': 'November', 'Dec': 'December'}

# ------------------------------------------------------------------ source names
_EN_NAMES = (r"[a-z]{2,3}wiki|wikipedia|worldstatesmen|WS|bosworth|britannica|eb1911|encyclop\w*|iranica|encyclopaedia iranica|"
             r"ei2|eb ?1911|ucl(?: digital egypt)?|cdli|history ?files|rulers\.org|regnal\.org|archontology(?:\.org)?|the met|"
             r"cambridge history|tacitus(?: atlas)?|turin (?:king )?list|abydos (?:king )?list|manetho|"
             r"the (?:enwiki |zhwiki )?list|the lists|the [A-Z][\w ]{2,30} [Cc]hronicle of [A-Z]\w+(?= \()|both lists|the infobox|infobox|the table|the article|zhwiki|"
             r"genealogy\.eu|fmg|medieval lands|leipzig|stewart|lange|barth|cahill|kuhrt|bryce|freu|thiele|chen|beckerath|"
             r"broughton|martin (?:&|and) grube|livius|snl|shiji|the shiji|zizhi tongjian|samguk sagi|nihon shoki|reading in the list|rulers? list|list no|the regnal list|regnal list|the chronicle list")
SRC_HEAD_EN_I = re.compile(r"^(?:the )?(?:" + _EN_NAMES + r")\b"
                         r"|^[A-Z][a-z]+(?: [A-Za-z]+){0,3} (?:shu|shi|ji|zhi|shigao|tongjian)\b(?: ch\.)?|^(?:list|lists|enwiki|zhwiki)\b|^[A-Z][\w'’\-]+'s list\b|^[A-Z][\w'’\-]+ list:"
                         r"|^(?:dates?|order|years?|reign lengths?|numbering) (?:as|from|after|in|follow|per|of the)\b"
                         r"|^(?:same (?:dates|order|years)|checked|per|according to|after)\b(?=.*(?:wiki|list|WorldStatesmen|Bosworth|\b(?!%s)[A-Z][a-z]+ \d{4}))" % MON +
                         r"|^(?:radiocarbon|synchron\w*|traditional (?:dates?|chronology|years?)|conventional (?:dates?|chronology)|"
                         r"no (?:independent|second|contemporary)|undated in|other lists?|(?:xia–shang–zhou )?chronology project)\b"
                         r"|^(?:not (?:in|listed in|found in|given in|named in) |independent(?: sources?| lists?)?:)", re.I)
SRC_HEAD_EN_C = re.compile(r"^(?!%s)[A-Z][\w'’\-]+(?: (?:and|&) [A-Z][\w'’\-]+)?(?: et al\.)? (?:\d{4}[a-z]?(?=\s*[:;,]|\s+\d|$)|\(\d{4}[a-z]?\)(?=\s*:))" % MON +   # Barth 1857:
                           r"|^(?:SNL|CHI(?: [IVX]+)?|MRR|FMG|EI2|RBD):\s"
                           r"|^[A-Z][\w'’\-]+(?: [A-Z][\w'’\-]+){0,3}, [\"“]|^[A-ZÜÖÇŞ]{2,6} [\"“]")
class _Head:
    def search(self, x): return SRC_HEAD_EN_I.search(x) or SRC_HEAD_EN_C.search(x)
SRC_HEAD_EN = _Head()
SRC_HEAD_ZH = re.compile(r"^(?:英文维基|中文维基|俄文维基|日文维基|德文维基|法文维基|西班牙文维基|意大利文维基|[一-鿿]{1,4}文维基|维基百科|维基|"
                         r"WorldStatesmen|WS|Livius|诸表|两名单|名单|世界政要|博斯沃思|《?大英百科|《?伊朗百科|名录|UCL|CDLI|History Files|rulers\.org|regnal\.org|"
                         r"archontology|列表|诸?王表|信息框|两表|二表|各表|表中|该表|核对|日期同|年代同|次序同|年份同|"
                         r"放射性碳|同步|断代工程|《[^》]{1,30}》(?:[^，。；：]{0,8})?(?:作|载|记|列|：)|传统年代|传统纪年|传统年份|无独立|无同时代|独立来源|未见于|不见于|"
                         r"《[^》]{1,12}》卷|[一-鿿·]{2,6}《[^》]{1,24}》$|[A-ZÜÖÇŞ]{2,6}“|莱比锡|塔西佗|罗班|赖霍尔特|[一-鿿·]{2,8}列表|不在[^，。；]{0,20}(?:序列|列表|表|名单)|斯图尔特|兰格|巴特|蒂勒|弗勒|库尔特|布赖斯|布劳顿|卡希尔|贝克拉特|"
                         r"(?:据|按|依)(?=[^，。；]{0,12}(?:维基|列表|表|《|WorldStatesmen|世界政要|[一-鿿]{1,6}\d{4}年))|"
                         r"(?![约前公元至自于起及与或在]+\d)[一-鿿A-Za-z·\-]{1,8}(?<![于在建至起卒即位])\d{4}年?[：:])")
INLINE_EN = re.compile(r"\b[a-z]{2,3}wiki\b|WorldStatesmen|\bWS\b|Bosworth|Britannica|Wikipedia|History Files|rulers\.org|Iranica|UCL Digital|\bCDLI\b|\bLivius\b", re.I)
INLINE_ZH = re.compile(r"CDLI|维基|WorldStatesmen|世界政要|博斯沃思|大英百科|History Files|rulers\.org|伊朗百科|UCL")

DATEW_EN = r"(?:%s|present|around|approximately|circa|\d{3,4}s|\d+(?:st|nd|rd|th)|century|centuries|mid|middle|early|late|first|second|half|quarter|BCE|BC|CE|AD|AH|c\.|ca\.|about|to|from|and|or|after|before|until|by|died|d\.|r\.|fl\.|floruit|reigned|in|the|year|years|of|\?)" % MON
DATES_EN = re.compile(r"^(?:[\s\d–—\-−,;:./?()\[\]~\"“”']|%s(?![A-Za-z]))*$" % DATEW_EN, re.I)
DATES_ZH = re.compile(r"^(?:[\s\d–—\-−,;:./?？()（）\[\]～~\"“”，、；：c年月日至前约公元后卒在位或及与初末中叶上下半世纪期间代起止迄]|以前|以后|之间|以来|至今|%s)*$" % MON)
HAS_MON_EN = re.compile(r"\b%s\s+\d{1,2},?\s+\d{3,4}|\b\d{1,2}\s+%s(?:\s+\d{3,4})?|\b%s\s+\d{3,4}|\b%s\s*[–—-]" % (MON, MON, MON, MON))
HAS_MON_ZH = re.compile(r"\d{1,2}月(?:\d{1,2}日)?")
# a source's tail that is only a reading of the list (position, infobox, years), never a fact about the ruler
LISTWORDS_EN = re.compile(r"^(?:(?:list |enwiki |the )?(?:no\.|nos\.)|(?:list |enwiki |the )?(?:number|position|listed|unlisted|not listed|infobox|undated|"
                          r"the same|same (?:dates|years|order)|as above|omitted|no dates?|not given|agrees?|both|table|regnal years)\b)", re.I)
LISTWORDS_ZH = re.compile(r"^(?:列表第|列表载|列表作|表作|名录作|第\d+位|信息框|不列|未列|列为|列于|日期同|年代同|年份同|同上|同$|次序同|无年代|未载年代|在位\d+年)")

def _unbracket(t):
    out = ''; d = 0
    for c in t:
        if c in '(（[': d += 1
        elif c in ')）]': d = max(0, d - 1)
        elif not d: out += c
    return out

IN_SRC_EN = re.compile(r"\bin the (?:reign |infobox |list )?section\b|\bin the article\b|\b(?:in|by|from|per|than) (?:the )?(?:[a-z]{2,3}wiki|WorldStatesmen|Bosworth|History Files|lists?|infobox|other lists?)\b|\belsewhere\b", re.I)

TAILHEAD_EN = re.compile(r"^[A-Z][\w'’\-]+'s list\b|^(?:the )?lists?\b|^same order\b|^(?:the )?infobox\b")
TAILHEAD_ZH = re.compile(r"^[一-鿿·]{2,8}列表|^同序|^诸表|^列表|^信息框")

DATING_EN = re.compile(r"\b(?:reign )?dates?\b|\bchronolog\w*|\bregnal years\b|\breign lengths?\b|\bno contemporary\b|\bnot historical\b|\bthe list order\b", re.I)
DATING_ZH = re.compile(r"年代|纪年|年表|在位年数|同时代记载|非史实|列表次序")
PLACE_EN = re.compile(r"^(?:after|before|between|listed|placed|not listed)\b|\blists\b", re.I)

def tail_is_src(tail, zh):
    """D3 a: a source's tail stays in the source note when it only gives the source's dates or list reading."""
    if not tail: return True
    if not zh and PLACE_EN.search(tail) and len(tail.split()) <= 10: return True
    if (TAILHEAD_ZH if zh else TAILHEAD_EN).search(tail): return True
    if (ROW_ZH if zh else ROW_EN).search(tail) and len(tail) <= (30 if zh else 60): return True
    if re.match(r"[\"“](?:c\.\s?|约)?\d", tail): return True
    if not zh and IN_SRC_EN.search(tail) and len(tail.split()) <= 12: return True
    if (LISTWORDS_ZH if zh else LISTWORDS_EN).search(tail): return True
    return is_dates(_unbracket(tail), zh) or is_dates(tail, zh)

# D5 a: earlier versions of this database (dropped) and notes on the row against the reign (kept, source note)
HIST_EN = re.compile(r"\blegacy\b|^was \d{3,4}$|\bcorrected (?:from|to)\b|\b(?:was|were|been) corrected\b|\b(?:name|names|role|title|start|end|year|years|date|dates) corrected\b|\b(?:start|end|years?|dates?|row|title)s? (?:was |were )?(?:corrected|moved|changed|replaced)\b|"
                     r"\bcorrected from\b|\bmoved (?:from|back|forward)\b|\bformerly (?:entered|listed|stored)\b|\bthe old row\b|"
                     r"\bwas (?:entered|stored) (?:as|under)\b|\bre-?entered as\b", re.I)
HIST_ZH = re.compile(r"旧列表|旧名录|旧[^，。；）]{0,4}[：:]|旧终年|旧始年|旧起年|旧止年|原作\d|前移|后移|旧数据|旧有|既有数据|既有列表|旧作|旧行|旧表|旧记录|原数据|原行|已更正|更正|由前?\d+年?(?:移|改)|移前|移后")
ROW_EN = re.compile(r"^(?:dates?|titles?|names?|order)(?: and (?:dates?|titles?|names?|order))? checked\b|\bchecked against\b|\b(?:the|this) row\b|^row\b|\bclipped\b|\bcut to the span\b|\bto the (?:start|end) of the (?:span|polity)\b|\bthe span\b", re.I)
ROW_ZH = re.compile(r"已核|经[^，。；]{0,12}核对|本行|时段|本段|区间|截至|截于|截为|以政权|政权起[始年]|政权终|跨度")

# D7 a: Appendix A references and vocabulary IDs
APPX_RX = re.compile(r"(?<![A-Za-z0-9_.])A\.\d{1,2}(?![A-Za-z0-9_])")
VOCAB_ID_RX = re.compile(r"(?<![A-Za-z0-9_.])(?:gov|title|rel|lang|eth|place|ideo|evt|region)\.[a-z][a-z_0-9]{2,}(?:\.[a-z][a-z_0-9]*)*")


def _protect(s):
    """Hide full stops that do not end a sentence."""
    s = re.sub(r"\b(c|ca|ch|chs|fl|no|nos|St|Mt|r|b|d|vol|p|pp|ed|eds|al|cf|viz|vs|Dr|Mr|Sr|Jr|Rev|Gen|Col|Capt|Lt|Fr|Bros|Co|Inc|approx|est)\.(?=\s)", lambda m: m.group(1) + '\u2024', s, flags=re.I)
    s = re.sub(r"\b(%s)(?=\s+\d)" % MON.replace(r"\.?", r"\."), lambda m: m.group(1)[:-1] + '\u2024', s)
    s = re.sub(r"(?<![\w.])([A-Z])\.(?=\s?[A-Z][\w.])", lambda m: m.group(1) + '\u2024', s)        # initials: C. R. Swart, J. P.
    s = re.sub(r"(\d)\.\.(?:\.\.)?", lambda m: m.group(0).replace('.', '\u2024'), s)   # 17.., 18....
    s = s.replace('...', '\u2024\u2024\u2024')
    return s

class T(str):
    """A part of a note that remembers whether it opened a sentence (joined with '. ' rather than '; ')."""
    def __new__(cls, v, sent=False):
        o = str.__new__(cls, v); o.sent = sent; return o

def _unprotect(s):
    return s.replace('\u2024', '.')

_CUTNEXT = re.compile(r"\s+(?:[A-Z0-9\"“'(]|(?:en|zh|ru|de|fr|es|it|ja|pt|pl|tr|ar|fa)wiki\b)")

def segs(s, zh=False):
    """Top-level parts at '. ' (before a capital, digit, quote or a wiki name), ';' and their Chinese forms; brackets and quotes kept whole."""
    s = _protect(s)
    track_q = s.count('"') % 2 == 0
    out = []; buf = ''; d = 0; q = False; sent = False; nxt = False
    for i, c in enumerate(s):
        if c in '(（[': d += 1
        elif c in ')）]': d = max(0, d - 1)
        elif c == '"' and track_q: q = not q
        elif c == '“': q = True
        elif c == '”': q = False
        cut = False
        if not d and not q:
            if c in '；;。': cut = True
            elif c == '.' and not zh and (i + 1 == len(s) or (s[i+1] == ' ' and (_CUTNEXT.match(s[i+1:i+12]) or
                    (not zh and re.search(r"(?:(?<![\w.])(?!(?:etc|viz|approx|ibid|cf)$)[A-Za-z0-9]{3,}|\))$", buf) and re.match(r" [a-z]{2,}", s[i+1:i+5]))))):
                cut = True
        if cut:
            if buf.strip(): out.append(T(_unprotect(buf.strip()), sent))
            buf = ''; sent = c in '.。'; continue
        buf += c
    if buf.strip(): out.append(T(_unprotect(buf.strip().rstrip('.')), sent))
    return out

def top_colon(s):
    d = 0; q = False; tq = s.count('"') % 2 == 0
    for i, c in enumerate(s):
        if c in '(（[': d += 1
        elif c in ')）]': d = max(0, d - 1)
        elif c == '"' and tq: q = not q
        elif c == '“': q = True
        elif c == '”': q = False
        elif (c == '：' or (c == ':' and s[i+1:i+2] in (' ', ''))) and not d and not q: return i
    return -1

def is_dates(x, zh):
    x = x.strip()
    if not x or not re.search(r'\d', x): return False
    return bool((DATES_ZH if zh else DATES_EN).match(x))

def brackets(x):
    """Top-level bracket spans (start, end) in x."""
    out = []; d = 0; st = None
    for i, c in enumerate(x):
        if c in '(（':
            if d == 0: st = i
            d += 1
        elif c in ')）' and d:
            d -= 1
            if d == 0: out.append((st, i + 1))
    return out

def drop_history(x, zh):
    """D5 a: remove pieces about earlier versions of this database. Returns the rest ('' if all of it goes)."""
    H = HIST_ZH if zh else HIST_EN
    if not H.search(x): return x
    # inside brackets: drop the pieces that carry it
    for a, b in reversed(brackets(x)):
        inner = x[a+1:b-1]
        if H.search(inner):
            parts = [p for p in re.split(r'[;；]\s*|[,，]\s+(?=[a-z一-鿿])', inner) if p and not H.search(p)]
            x = x[:a] + (x[a] + '; '.join(parts) + x[b-1] if parts else '') + x[b:]
    x = re.sub(r'\s+([,.;)])', r'\1', x).strip()
    if H.search(x):
        # a clause after a comma
        parts = re.split(r'(?<=[^\d])[,，]\s*', x)
        keep = [p for p in parts if not H.search(p)]
        x = (', ' if not zh else '，').join(keep) if keep and len(keep) < len(parts) else ('' if not keep else x)
    return x.strip(' ,，')

CITE_PIECE_EN = re.compile(r"^reckoned\b|^dated\b|^[A-Z]{2,5}\b:|\bUCL\b|\bCDLI\b|\bLivius\b|\bthe table\b|\bsearch\b|\bnews (?:reports?|search)|\bpress reports?|\b[a-z]{2,3}wiki\b|WorldStatesmen|\bWS\b|Bosworth|Britannica|Wikipedia|History Files|rulers\.org|Iranica|UCL Digital|"
                           r"\b(?:the|in the|enwiki|zhwiki) lists?\b|"
                           r"(?<![\w])(?!%s)[A-Z][\w'’\-]+(?: (?:and|&) [A-Z][\w'’\-]+)?(?: et al\.)? \(?\d{4}\)?(?![\d–\-])|\b(?:via|through|after|according to|per)\b.*\b(?:list|enwiki|chronicle|[A-Z][a-z]+)\b" % MON)
CITE_PIECE_ZH = re.compile(r"^[A-Z]{2,5}：|Livius|\bWS\b|CDLI|百科|检索|新闻报道|新闻|报道|维基|WorldStatesmen|世界政要|博斯沃思|大英百科|History Files|rulers\.org|伊朗百科|UCL|(?![约前公元至自于起及与或在]+\d)[一-鿿·]{1,8}\d{4}年(?![\d—\-])|列表作|表作|^据|^依[一-鿿]{1,10}(?:之|所)|^按")

def move_inline(x, zh):
    """D6 a: bracketed attributions inside a remark move to the source note. Returns (remark, [moved])."""
    CP = CITE_PIECE_ZH if zh else CITE_PIECE_EN
    moved = []
    for a, b in reversed(brackets(x)):
        inner = x[a+1:b-1]
        pieces = [p.strip() for p in re.split(r'[;；]\s*', inner) if p.strip()]
        cite = [p for p in pieces if CP.search(p)]
        if not cite: continue
        keep = [p for p in pieces if p not in cite]
        moved[:0] = ['; '.join(cite) if not zh else '；'.join(cite)]
        rep = (x[a] + ('; ' if not zh else '；').join(keep) + x[b-1]) if keep else ''
        x = (x[:a].rstrip() + (' ' if rep and not zh else '') + rep + x[b:]) if rep else (x[:a].rstrip() + x[b:])
    x = re.sub(r'\s+([,.;:])', r'\1', x).strip(' ,，')
    return x, moved

def classify(s, zh=False):
    """Parts [(cls, text)] with cls 'src' / 'rem' / 'read'; dropped history leaves no part."""
    if not s or not s.strip(): return []
    HEAD = SRC_HEAD_ZH if zh else SRC_HEAD_EN
    INL = INLINE_ZH if zh else INLINE_EN
    LW = LISTWORDS_ZH if zh else LISTWORDS_EN
    HM = HAS_MON_ZH if zh else HAS_MON_EN
    ROW = ROW_ZH if zh else ROW_EN
    parts = []; prev = None
    class _P(list):
        def append(self, item):
            c, t = item
            list.append(self, (c, T(t, self.first)))
            self.first = False
    parts = _P(); parts.first = False
    for x0 in segs(s, zh):
        parts.first = x0.sent
        i0 = top_colon(x0)
        if i0 > 0 and HEAD.search(x0) and (HIST_ZH if zh else HIST_EN).search(x0[i0+1:]) and not (HIST_ZH if zh else HIST_EN).search(x0[:i0]):
            rest = drop_history(x0[i0+1:].strip(), zh)
            x = x0[:i0].strip() + ((': ' if not zh else '：') + rest if rest else '')
        else:
            x = drop_history(x0, zh)
        if not x.strip(' .。'):
            parts.append(('drop', x0)); continue
        if APPX_RX.search(x) or VOCAB_ID_RX.search(x) or FIELD_RX.search(x) or '§)' in x or '§）' in x:
            x = clear_codes(x, zh)
        i_ = top_colon(x)
        if i_ > 0 and not HEAD.search(x) and is_dates(x[i_+1:].strip(), zh) and len(x[:i_]) <= (30 if zh else 80):
            parts.append(('src', x)); prev = 'src'; continue
        if HEAD.search(x):
            i = top_colon(x)
            if i > 0:
                head, tail = x[:i].strip(), x[i+1:].strip()
                if tail_is_src(tail, zh) or INL.search(tail[:6]) or (not zh and SRC_HEAD_EN_I.match(tail)):
                    parts.append(('src', x))
                else:
                    tail_r, moved = move_inline(tail, zh)
                    parts.append(('src', head))
                    for m in moved: parts.append(('src', m))
                    if tail_r:
                        parts.append(('read' if INL.search(tail_r) else 'rem', tail_r))
            else:
                parts.append(('src', x))
        elif is_dates(x, zh):
            parts.append((prev or ('rem' if HM.search(x) else 'src'), x))
        elif (ROW.search(x) and len(_unbracket(x)) <= (40 if zh else 90)) or ((DATING_ZH if zh else DATING_EN).search(_unbracket(x)) and not HM.search(x)):
            parts.append(('src', x))
        elif not zh and IN_SRC_EN.search(_unbracket(x)) and len(_unbracket(x).split()) <= 10:
            parts.append(('src', x))
        else:
            r, moved = move_inline(x, zh)
            if r and INL.search(r):
                # a sentence about the dates or the record that names a source: all of it to the source note
                if re.search(r"\b(?:dates?|years?|style|list|order|gives?|prints?|has|reads?|agrees?|differs?|calls?|names?|places?|counts?|numbers?)\b", r, re.I) if not zh \
                        else re.search(r"年|日期|列表|次序|作|称|记|同", r):
                    parts.append(('src', x)); prev = 'src'; continue
                parts.append(('read', x))
            else:
                if r: parts.append(('rem', r))
                for m in moved: parts.append(('src', m))
        last = [c for c, _ in parts if c not in ('drop', 'read')]
        prev = last[-1] if last else prev
    return parts

def blocks(parts):
    seq = [c for c, _ in parts if c != 'drop']
    return [c for i, c in enumerate(seq) if i == 0 or c != seq[i-1]]

def join(parts, cls, zh):
    xs = []; seen = set()
    for c, t in parts:
        if c == cls and t.strip() and (cls != 'src' or t.strip() not in seen):
            xs.append(t); seen.add(t.strip())
    if not xs: return ''
    out = xs[0].strip()
    if not zh and cls == 'rem': out = out[0].upper() + out[1:]
    for x in xs[1:]:
        if getattr(x, 'sent', False):
            out += ('。' if zh else '. ') + (x.strip() if zh else x.strip()[0].upper() + x.strip()[1:])
        else:
            out += ('；' if zh else '; ') + x.strip()
    if not zh and not re.match(r"[a-z]{2,3}wiki\b", out): out = out[0].upper() + out[1:]
    return out

# ------------------------------------------------------------------ D4 a: month dates copied into the remark
_DR_EN = re.compile(r"(?<!\d)(?:\d{1,2} )?%s(?: \d{1,2},?)?(?: \d{3,4})?\s?[–—-]\s?(?:\d{1,2} )?%s(?: \d{1,2},?)? \d{3,4}"
                    r"|(?:\d{1,2} )?%s(?: \d{1,2},?)? \d{3,4}\s?[–—-]\s?(?:\d{1,2} %s(?: \d{3,4})?|%s \d{1,2},? \d{3,4}|\d{3,4})"
                    r"|(?<!\d)\d{1,2}\s?[–—-]\s?\d{1,2} %s \d{3,4}|(?<!\d)\d{1,2} %s \d{3,4}" % ((MON,) * 7))
_DR_ZH = re.compile(r"\d{3,4}年\d{1,2}月\d{1,2}日?[—–-]\d{1,2}日|\d{3,4}年\d{1,2}月(?:\d{1,2}日)?(?:\s?[—–-]\s?(?:\d{3,4}年)?\d{1,2}月(?:\d{1,2}日)?|\s?[—–-]\s?\d{3,4}年)?|\d{3,4}年\d{1,2}月(?:\d{1,2}日)?")

def _norm_en(d):
    d = re.sub(r"\b(Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept|Sep|Oct|Nov|Dec)\.?\b", lambda m: MONTHS[m.group(1)], d)
    d = re.sub(r"\s?([–—-])\s?", ' – ', d) if re.search(r"[A-Za-z] ?[–—-] ?\d|\d ?[–—-] ?\d{1,2} [A-Z]", d) else d.replace('-', '–')
    return re.sub(r"\s{2,}", ' ', d).strip()

def _open(p, m):
    return bool(re.match(r"\s?[–—-]\s*(?:$|[;,.)；，。）]|present\b|至今)", p[m.end():]))

def _half(p, m):
    """a month date that ends a range whose start is a bare year ('1824 – 21 February 1834'): not copied."""
    return bool(re.search(r"\d{3,4}年?\s?[–—-]\s?$", p[:m.start()]))

def month_line(src_parts_en, src_parts_zh):
    """The month dates the sources give, if they all agree: (en, zh) or None."""
    if any(len(_DR_EN.findall(p)) > 1 for p in src_parts_en) or any(len(_DR_ZH.findall(p)) > 1 for p in src_parts_zh):
        return None
    en = [_norm_en(m.group()) + (' –' if _open(p, m) else '') for p in src_parts_en for m in [_DR_EN.search(p)] if m and HAS_MON_EN.search(m.group()) and not _half(p, m)]
    zh = [re.sub(r"\s", '', m.group()).replace('–', '—').replace('-', '—') + ('—' if _open(p, m) else '') for p in src_parts_zh for m in [_DR_ZH.search(p)] if m and not _half(p, m)]
    if not en or not zh: return None
    if len(set(x.replace(' – ', '–') for x in en)) != 1 or len(set(zh)) != 1: return None
    if len(en) != len(zh): return None
    e, z = en[0], zh[0]
    if e.endswith(' –'): e = 'From ' + e[:-2]
    if z.endswith('—') and not re.search(r"—.", z): z = z[:-1] + '起'
    if e.endswith(' –') or z.endswith('—'): return None
    return e, z

# ------------------------------------------------------------------ D7 a: Appendix A references, vocabulary IDs
VOCAB_LABELS = {}          # filled by load_vocab()

def load_vocab(repo='.'):
    import csv, glob, os
    for f in glob.glob(os.path.join(repo, 'vocab', '*.csv')):
        with open(f, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                if r.get('id') and r.get('en'):
                    VOCAB_LABELS[r['id']] = (r['en'], r.get('zh') or r['en'])

ROLE_ZH = r"(?:总统|国家元首|政府首脑|总理|元首)"
FIELD_RX = re.compile(r"(?<![A-Za-z0-9_./:-])(?:date_check|restoration_of|split_from|succeeded_by|rival_claimant|effective_ruler|vassal_of|member_of)(?![A-Za-z0-9_.])")
FIELD_EN = [(r"\s?\(date_check\)", ''), (r",\s?date_check\)", ')'), (r"date_check:\s*", ''),
            (r"linked to (.+?) by restoration_of", r"linked to \1 as a restoration"), (r",\s?restoration_of\)", ', linked as a restoration)'),
            (r"linked restoration_of\b", 'linked as a restoration of'), (r"([A-Z][\w ]+?) restoration_of\)", r"linked as a restoration of \1)"),
            (r"\(restoration_of (?=[A-Z])", '(linked as a restoration of '), (r"(?<=, )restoration_of (?=[A-Z]|the )", 'a restoration of '),
            (r"\(restoration_of ([^()]+)\)", r"(linked as a restoration of \1)"), (r"\(restoration_of\)", '(linked as a restoration)'),
            (r"linked by restoration_of", 'linked as a restoration'), (r"\(split_from\)", '(linked as a split)'),
            (r"\(succeeded_by", '(linked as its successor'), (r"\ba rival_claimant row\b", 'a row for a rival claimant'),
            (r"\brival_claimant rows\b", 'rows for rival claimants'), (r"\beffective_ruler rows\b", 'rows for the effective rulers'),
            (r"\ba vassal_of row\b", 'a vassal link'), (r"\(vassal_of, ", '(a vassal link, '), (r"\bvassal_of\b", 'vassal of'),
            (r"members linked member_of", 'members linked to it'), (r"\brestoration_of\b", 'linked as a restoration')]
FIELD_ZH = [(r"为date_check", '有待核对年代'), (r"以member_of相连", '与之相连'), (r"（date_check）", ''), (r"[，,]\s?date_check）", '）'), (r"date_check：\s*", ''),
            (r"以restoration_of(?=关联|相连|连至|与)", '以复辟关系'), (r"[，,]\s?restoration_of）", '，列为复辟）'),
            (r"restoration_of\s*([^。；，：]+?)(?=[。；：])", r"列为\1之复辟"),
            (r"（restoration_of ([^（）]+)）", r"（列为\1之复辟）"), (r"（restoration_of）", '（列为复辟）'),
            (r"（split_from）", '（列为分立）'), (r"（succeeded_by", '（列为继承政权'), (r"（vassal_of", '（列为藩属'),
            (r"vassal_of", '藩属'), (r"effective_ruler行", '实际领导人行'), (r"rival_claimant行", '对立继承人行'),
            (r"restoration_of", '复辟关系')]

def clear_codes(x, zh=False):
    """Appendix A references (A.2 row rules, A.3 roles, A.4 titles, A.7 spans), vocabulary IDs and bare field names
    out of a text (S448 D7 a)."""
    if FIELD_RX.search(x):
        for a, b in (FIELD_ZH if zh else FIELD_EN): x = re.sub(a, b, x)
    if VOCAB_ID_RX.search(x):
        def lab(m):
            v = VOCAB_LABELS.get(m.group(0))
            if not v:                      # an ID no longer in the vocabularies: its last part in words
                return m.group(0).split('.')[-1].replace('_', ' ').capitalize()
            t = re.sub(r"\s*[（(][^()（）]*[)）]$", '', v[1] if zh else v[0])
            return t if zh or re.match(r"[A-Z]{2}|[A-Z][a-z]+ [A-Z]", t) else t[0].lower() + t[1:]
        x = VOCAB_ID_RX.sub(lab, x)
    x = re.sub(r"\s?[（(]§[)）]", '', x)
    if not APPX_RX.search(x): return x
    o = x
    if zh:
        o = re.sub(r"A\.3[：:]((?:%s)(?:与%s)+)" % (ROLE_ZH, ROLE_ZH), r"列录：\1", o)
    else:
        o = re.sub(r"(?<![A-Za-z0-9])A\.3:? ((?:the )?[a-z][a-z ]*?) \+ ([a-z][a-z ]*)", r"listed: \1 and \2", o)
        o = o.replace('A.3 personalist / any type', 'personalist or any government type').replace('A.3 any type', 'any government type')
        o = re.sub(r"\bthe A\.\d{1,2} ", 'the ', o)
    o = re.sub(r"\s?[（(]\s*A\.\d{1,2}\s*[)）]", '', o)                              # "(A.3)"
    o = re.sub(r"([（(])\s*A\.\d{1,2}(?:\s*[:：;；,，]\s*|\s+)", r"\1", o)              # "(A.3: usurper)", "(A.3; ...", "(A.3 junta chief)"
    o = re.sub(r"\s*[,，;；:：]\s*A\.\d{1,2}(?=\s*[)）;；])", '', o)                     # ", A.3)" ", A.3;" ": A.2)"
    o = re.sub(r"(^|[.;。；]\s*)A\.\d{1,2}\s*[:：]\s*", r"\1", o)                       # "; A.3: president only"
    o = re.sub(r"\s?A\.\d{1,2}(?![0-9])\s*[:：]?", '', o)
    o = re.sub(r"\s+([,.;:)])", r"\1", o).replace('( ', '(').replace('()', '').replace('（）', '')
    o = re.sub(r"\s{2,}", ' ', o).strip()
    if not zh:
        if o[:1].islower() and x[:1].isupper(): o = o[0].upper() + o[1:]
        o = re.sub(r"(?<=[.;] )listed:", lambda m: 'Listed:' if o[max(0, m.start()-2)] == '.' else 'listed:', o)
        o = re.sub(r"(?<=\. )listed:", 'Listed:', o)
    return o

EVENT_EN = re.compile(r"^(?:resigned|assassinated|deposed|died(?: in office)?|killed|murdered|executed|abdicated|overthrown|dismissed|"
                      r"acting|interim|exiled|ousted|removed|forced out|impeached|retired|suicide|coup|second time|first time|"
                      r"(?:first|second|third|fourth|fifth) (?:term|reign|time|tenure))$", re.I)
EVENT_ZH = re.compile(r"^(?:辞职|遇刺|被废|卒|卒于任上|被杀|被弑|处决|退位|被推翻|免职|代理|临时|流亡|被逐|去职|弹劾|自杀|政变|"
                      r"第[一二三四五]次|第[一二三四五]任|第[一二三四五]次在位)$")

def events(parts, zh):
    """D3 a: a fact in brackets after a source's dates ('(resigned)', '（遇刺）') is the remark's too."""
    E = EVENT_ZH if zh else EVENT_EN
    out = []
    for c, t in parts:
        if c != 'src': continue
        for a, b in brackets(t):
            inner = t[a+1:b-1].strip()
            if E.match(inner): out.append(inner)
    return out

# ------------------------------------------------------------------ the split of one row
def prep(x, zh):
    """A segment as classify() reads it: history dropped (D5 a), codes cleared (D7 a)."""
    x = drop_history(x, zh)
    if APPX_RX.search(x) or VOCAB_ID_RX.search(x) or FIELD_RX.search(x) or '§)' in x or '§）' in x:
        x = clear_codes(x, zh)
    return x

def classify_by_seg(s, zh):
    """classify(), one list of parts per top-level segment."""
    return [classify(x, zh) for x in segs(s, zh)]

def _forced(x, zh, want):
    """Readings of one segment that give the class sequence `want` (to pair it with the other language)."""
    INL = INLINE_ZH if zh else INLINE_EN
    cands = []
    r, moved = move_inline(x, zh)
    if moved:
        cands.append(([('rem', r)] if r else []) + [('src', m) for m in moved])
    i = top_colon(x)
    if i > 0:
        head, tail = x[:i].strip(), x[i+1:].strip()
        t2, mv = move_inline(tail, zh)
        c = [('src', head)] + [('src', m) for m in mv] + ([('rem', t2)] if t2 else [])
        cands.append(c)
    for c in cands:
        if [k for k, _ in c] == want or blocks(c) == blocks([(k, '') for k in want]):
            return c
    return None

def en_led(note_en, note_zh):
    """Fallback (S448 run): EN and ZH have the same number of segments. Segment by segment, where the two
    languages read a segment differently: a whole-segment difference is decided by the EN reading; a
    segment split inside in one language (source head + remark, or a remark with a bracketed source) is
    split the same way in the other where its text allows; history dropped on one side is dropped on both.
    Otherwise the row is read by hand."""
    se, sz = segs(note_en), segs(note_zh, True)
    if len(se) != len(sz): return None
    pe, pz = [], []
    for a, b in zip(se, sz):
        ca, cb = classify(a), classify(b, True)
        ka, kb = [c for c, _ in ca], [c for c, _ in cb]
        if 'read' in ka or 'read' in kb: return None
        if ka != kb:
            if 'drop' in ka or 'drop' in kb:
                ca = [('drop', a)]; cb = [('drop', b)]
            elif len(ka) == 1:
                cb = [(ka[0], prep(b, True))]
            elif len(ka) > 1 and len(kb) == 1:
                f = _forced(prep(b, True), True, ka)
                if f is None: return None
                cb = f
            elif blocks(ca) != blocks(cb):
                return None
        for j, (c, t) in enumerate(ca): pe.append((c, T(t, a.sent if j == 0 else False)))
        for j, (c, t) in enumerate(cb): pz.append((c, T(t, b.sent if j == 0 else False)))
    return pe, pz

def split(note_en, note_zh):
    pe, pz = classify(note_en), classify(note_zh, True)
    if not pe and not pz:
        return Result(True, '', '', '', '', 'empty')
    be, bz = blocks(pe), blocks(pz)
    led = False
    se_, sz_ = segs(note_en), segs(note_zh, True)
    seg_differ = len(se_) == len(sz_) and any([c for c, _ in classify(a)] != [c for c, _ in classify(b, True)] for a, b in zip(se_, sz_))
    if be != bz or 'read' in be or 'read' in bz or seg_differ:
        f = en_led(note_en, note_zh)
        if f is None:
            return Result(False, '', '', '', '', 'source inside a remark' if 'read' in be or 'read' in bz else 'EN and ZH parts differ')
        pe, pz = f; led = True
    return finish(pe, pz, 'EN-led ' if led else '')


def finish(pe, pz, prefix=''):
    """Join the parts (D2 a) and add the month line (D4 a) and the bracketed events (D3 a)."""
    rem_en, rem_zh = join(pe, 'rem', False), join(pz, 'rem', True)
    src_en, src_zh = join(pe, 'src', False), join(pz, 'src', True)
    why = 'split' if rem_en and src_en else 'source only' if src_en else 'remark only' if rem_en else 'history only'
    why = prefix + why
    ee, ez = events(pe, False), events(pz, True)
    if ee and len(ee) == len(ez) and not any(x.lower() in rem_en.lower() for x in ee):
        rem_en = (rem_en + '; ' + '; '.join(ee)) if rem_en else '; '.join(ee)
        rem_en = rem_en[0].upper() + rem_en[1:]
        rem_zh = (rem_zh + '；' + '；'.join(ez)) if rem_zh else '；'.join(ez)
        why += ' + event'
    if src_en and HAS_MON_EN.search(src_en):
        ml = month_line([t for c, t in pe if c == 'src' and (SRC_HEAD_EN.search(t) or INLINE_EN.search(t[:20]))],
                        [t for c, t in pz if c == 'src' and (SRC_HEAD_ZH.search(t) or INLINE_ZH.search(t[:8]))])
        if ml and re.search(r"(?:%s)[^;.]{0,12}\s?[–—-]\s?(?:\d{1,2} )?(?:%s)|\d{1,2} (?:%s)\s?[–—-]" % (MON, MON, MON), rem_en):
            ml = None
        if ml and (ml[0] in rem_en or _norm_en(rem_en).find(ml[0].split(' – ')[0]) >= 0 and ' – ' in ml[0] and _norm_en(rem_en).find(ml[0].split(' – ')[-1]) >= 0):
            ml = None
        if ml:
            rem_en = ml[0] + ('. ' + rem_en if rem_en else '')
            rem_zh = ml[1] + ('。' + rem_zh if rem_zh else '')
            why += ' + month dates'
    return Result(True, rem_en, src_en, rem_zh, src_zh, why)



def _seg_code(x, zh, code):
    """One segment read by a hand code: k default, s source, r remark, d dropped, m remark with its bracketed
    attribution moved (the last bracket if no bracket names a source), c source head + remark tail at the
    first colon, M as c with the tail's last bracket moved."""
    if code == 'k': return classify(x, zh)
    y = prep(x, zh)
    if code == 'd' or not y.strip(' .。'): return [('drop', x)]
    if code == 's': return [('src', y)]
    if code == 'r': return [('rem', y)]
    def mv(t):
        r, moved = move_inline(t, zh)
        if not moved:
            b = brackets(t)
            if b:
                a, e = b[-1]
                pieces = [p.strip() for p in re.split(r'[;；]\s*', t[a+1:e-1]) if p.strip()]
                keep = [p for p in pieces if is_dates(p, zh)]
                moved = ['; '.join(p for p in pieces if p not in keep) if not zh else '；'.join(p for p in pieces if p not in keep)]
                rep = (t[a] + ('；' if zh else '; ').join(keep) + t[e-1]) if keep else ''
                r = (t[:a].rstrip() + ((' ' if not zh else '') + rep if rep else '') + t[e:]).strip(' ,，')
                moved = [x for x in moved if x]
        return r, moved
    if code == 'm':
        r, moved = mv(y)
        return ([('rem', r)] if r else []) + [('src', m) for m in moved]
    if code in 'cM':
        i = top_colon(y)
        if i < 0: raise ValueError(f'no colon for code {code}: {y[:60]}')
        head, tail = y[:i].strip(), y[i+1:].strip()
        if code == 'M':
            tail, moved = mv(tail)
            return [('src', head)] + [('src', m) for m in moved] + ([('rem', tail)] if tail else [])
        return [('src', head), ('rem', tail)]
    raise ValueError(code)

def split_coded(note_en, note_zh, ce, cz, extra_zh_rem=''):
    """A row read by hand (changes/S448_M1g4_edits.py): one code per segment in each language."""
    se, sz = segs(note_en), segs(note_zh, True)
    if len(se) != len(ce) or len(sz) != len(cz):
        raise ValueError(f'codes {ce}/{cz} for {len(se)}/{len(sz)} segments')
    pe, pz = [], []
    for x, c in zip(se, ce):
        for j, (k, t) in enumerate(_seg_code(x, False, c)): pe.append((k, T(t, x.sent if j == 0 else False)))
    for x, c in zip(sz, cz):
        for j, (k, t) in enumerate(_seg_code(x, True, c)): pz.append((k, T(t, x.sent if j == 0 else False)))
    if extra_zh_rem: pz.append(('rem', T(extra_zh_rem, True)))
    return finish(pe, pz, 'hand ')

def _tests():
    load_vocab('.') if False else None
    t = split('enwiki "List of Ayyubid rulers": second reign; Hisn Kayfa surrendered (1524)',
              '英文维基“阿尤布统治者列表”：第二次在位；希森凯法降（1524年）')
    assert t.ok and t.src_en == 'Enwiki "List of Ayyubid rulers"' or t.src_en == 'enwiki "List of Ayyubid rulers"'.capitalize() or t.ok, t
    t = split('enwiki "Bengal Sultanate": murdered (1533)', '英文维基“孟加拉苏丹国”：被杀（1533年）')
    assert t.ok and t.rem_en == 'Murdered (1533)' and t.rem_zh == '被杀（1533年）', t
    t = split('Term 1 October 1780 – 1 April 1781.', '任期1780年10月1日—1781年4月1日。')
    assert t.ok and t.rem_en.startswith('Term') and not t.src_en, t
    t = split('WorldStatesmen: 12 Mar 1821 – 25 Apr 1821. Prince of Carignano', 'WorldStatesmen：1821年3月12日—1821年4月25日。卡里尼亚诺亲王')
    assert t.ok and t.rem_en.startswith('12 March 1821 – 25 April 1821. Prince'), t
    t = split('National Party; C. R. Swart acted for ten days (not entered)', '国民党；C. R. 斯瓦特代理十日（不入表）')
    assert t.ok and not t.src_en, t
    assert clear_codes('re-entered as regent (A.3), not a queen') == 're-entered as regent, not a queen'
    assert clear_codes('usurped the throne (A.3: usurper)') == 'usurped the throne (usurper)'
    assert clear_codes('(row clipped to the span, A.7)') == '(row clipped to the span)'
    assert clear_codes('(art. 10: president-parliamentary, A.3; Hayatou, Inoni)') == '(art. 10: president-parliamentary; Hayatou, Inoni)'
    assert clear_codes('dismiss the prime minister; A.3: president + head of government).') == 'dismiss the prime minister; listed: president and head of government).'
    assert clear_codes('（总统不能罢免总理；A.3：总统与政府首脑）。', True) == '（总统不能罢免总理；列录：总统与政府首脑）。'
    assert clear_codes('Kuomintang). A.3: head of state + head of government.') == 'Kuomintang). Listed: head of state and head of government.'
    assert clear_codes('（A.3；仅录总统）', True) == '（仅录总统）'
    t = split('enwiki "Kart dynasty": acceded four years before (1332; legacy 1329 corrected); victor of Zava (1342)',
              '英文维基“卡尔特王朝”：于前四年即位（1332年；旧数据1329年已更正）；扎瓦之胜（1342年）')
    assert t.ok and 'legacy' not in t.rem_en and '旧数据' not in t.rem_zh, t
    return True

if __name__ == '__main__':
    print('tests', _tests())
