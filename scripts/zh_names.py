"""Chinese names and labels: the columns, the form rules of standards v1.72 §8 and the V52 test (S452, M1h-1a; S451 D4, D11 a).

Used by validate.py (V52, a warning during M1h, an error at the M1h close) and by edit_ops.save() (new text that fails the test is
refused). Standard library only: the traditional characters come from zh_trad_chars.txt (OpenCC t2s, generated once in S452).
"""
import os, re

# Every Chinese name or label column (S451 plan §1: 72,960 cells).
ZH_NAME_COLS = {
    'data/polities.csv': ['name_zh', 'qualifier_zh', 'founder_zh'],
    'data/phases.csv': ['name_zh'],
    'data/events.csv': ['name_zh'],
    'data/rulers.csv': ['name_zh', 'alt_name_zh'],
    'data/polity_names.csv': ['name_zh'],
    'data/lineages.csv': ['name_zh'], 'data/unions.csv': ['name_zh'],
    'data/exclusions.csv': ['name_zh'], 'data/administrations.csv': ['name_zh'],
    'data/flags.csv': ['name_zh'],
    'vocab/titles.csv': ['zh'], 'vocab/places.csv': ['zh', 'modern_zh'],
    'vocab/countries.csv': ['zh'], 'vocab/enums.csv': ['zh'], 'vocab/ethnic_groups.csv': ['zh'],
    'vocab/event_types.csv': ['zh'], 'vocab/government_types.csv': ['zh'], 'vocab/ideologies.csv': ['zh'],
    'vocab/languages.csv': ['zh'], 'vocab/regions.csv': ['zh'], 'vocab/religions.csv': ['zh'],
}

# Tables already read in full under M1h-1: V52 reports these (the scope grows session by session; all of ZH_NAME_COLS at the M1h close).
V52_SCOPE = {p: c for p, c in ZH_NAME_COLS.items()
             if p.startswith('vocab/') or p in ('data/polities.csv', 'data/polity_names.csv', 'data/lineages.csv',
                                                 'data/unions.csv', 'data/flags.csv', 'data/phases.csv',
                                                 'data/events.csv', 'data/exclusions.csv', 'data/administrations.csv',
                                                 'data/rulers.csv')}  # S452 (M1h-1a); phases S453; events S454; S455 the rest

MAX_LEN = 40                                   # S451 D7: longer labels get a short heading; the list goes into the reason or note

# Traditional characters kept because the reference form keeps them (standards v1.72 §8 d; extend with a reason and a session).
TRAD_ALLOW = {
    '吒': 'Buddhist transliteration form (那伽婆吒, 三摩呾吒)',
    '昇': 'personal and place names in the standard character list (高昇泰, 昇龙)',
    '犛': 'established form of 胡季犛',
    '盃': 'Yuan-period transcription (盃禄)',
    '脩': 'historical form kept in an alternative name (狼牙脩)',
    '鄩': 'standard form (斟鄩); OpenCC maps it to a rare extension character',
    '繻': 'standard form of the place name 繻葛 (S453)',
    '儁': 'established form of 慕容儁 (S453)',
    '暐': 'established form of 慕容暐 (S453)',
    '乾': 'qián in personal and era names (乾隆, 乞伏乾归, 麹乾固); OpenCC maps it to 干 (S453)',
    '鋹': 'established form of 刘鋹; the simplified form is a rare extension character (S453)',
    '璿': 'established form of 丁璿 (S453)',
    '蹻': 'established form of 庄蹻 (S453)',
    '篠': 'kept in the Japanese place name 长篠 as in Chinese reference works (S454)',
    '摺': 'kept in the Japanese place name 摺上原; OpenCC maps it to 折 (S454)',
    '綝': 'established form of 孙綝; the simplified form is a rare extension character (S454)',
    '釐': 'xī in posthumous names (鲁釐公, 魏安釐王), kept apart from 厘 as in the reference editions (S455)',
    '罃': 'personal name 罃 (秦康公, 魏惠王) as in the reference editions (S455)',
    '璝': 'established form of 慕容慕璝; the simplified form is a rare extension character (S455)',
    '顗': 'established form of 慕容顗; the simplified form is a rare extension character (S455)',
    '諲': 'established forms 大諲譔, 赵德諲; the simplified form is a rare extension character (S455)',
    '鏻': 'established form of 王鏻 (王延钧); the simplified form is a rare extension character (S455)',
    '睍': 'established form of 嵬名睍; the simplified form is a rare extension character (S455)',
    '晛': 'established form of 陈晛; the simplified form is a rare extension character (S455)',
    '磾': 'established form of 段匹磾 (and 金日磾) (S455)',
    '駃': 'established form of 苏伐勃駃; the simplified form is a rare extension character (S455)',
    '頠': 'established form of 陈頠; the simplified form is a rare extension character (S455)',
    '棡': 'established form of 郑棡; the simplified form is a rare extension character (S455)',
    '熅': 'established form of 李熅; the simplified form is a rare extension character (S455)',
    '絺': 'Buddhist transliteration in the place name 迦絺吉夜补罗 (Kartikeyapura); the simplified form is a rare extension character (S457)',
    '樫': 'Japanese surname 富樫 as in Chinese reference works (S457)',
    '勣': 'established form of 李勣 (S457)',
    '龑': 'established form of 刘龑; the simplified form is a rare extension character (S457)',
    '氾': 'surname 氾 in the book title 《氾胜之书》 (S457)',
    '頫': 'established form of 赵孟頫 (S457)',
    '於': 'established forms of 於除鞬 (northern Chanyu), the place names 於潜 and 都於郡 as in the reference editions; the simplified form 于 is a different word (S505)',
    '碕': 'the palace name 难波长柄丰碕宫; OpenCC maps it to a different character (埼) (S505)',
    '䫻': 'established form of 谢䫻 (Zabulistan, Hui Chao); the simplified form is a rare extension character (S505)',
}
# Latin kept in Chinese text: Roman numerals as whole words, and these established forms.
LATIN_ALLOW = ['E王朝', '吐火罗语A', '吐火罗语B', 'CC BY-SA', 'CC BY', 'CC0', 'AI辅助',
               'Z世代', 'M23', '第2A条',   # S454: established forms in event names (Gen Z, the M23 group, a section number)
               'A区', 'B区', 'C号统治者', 'A族群', 'C族群', 'K2']   # S455: Trieste zones, a lettered Maya ruler, archaeological names
# S455 (D7 a): Latin initials in personal names, written as the Xinhua tables and the Foreign Ministry write them (迈克尔·D·希金斯, P·W·博塔)
_INITIAL = re.compile(r'(?<![A-Za-z])[A-Z](?=·)')

_HERE = os.path.dirname(os.path.abspath(__file__))
_TRAD = {}
with open(os.path.join(_HERE, 'zh_trad_chars.txt'), encoding='utf-8') as _f:
    for _line in _f:
        if _line.startswith('#') or len(_line.rstrip('\n')) != 2:
            continue
        _TRAD[_line[0]] = _line[1]

HAN = r'[㐀-鿿豈-﫿\U00020000-\U0003134f]'
_ROMAN = re.compile(r'\b[IVXLC]+\b')
_LATIN = re.compile(r'[A-Za-zÀ-ɏḀ-ỿ]')
_ASCII_BR = re.compile(r'[()]')
_BAD_SEP = re.compile(rf'[•‧∙・|－]|(?<={HAN})\.(?={HAN})')


def faults(value):
    """The form faults of one Chinese name or label (standards v1.72 §8): a list of short labels, empty when the text passes."""
    v = value or ''
    out = []
    t = v
    for a in LATIN_ALLOW:
        t = t.replace(a, '')
    t = _ROMAN.sub('', t)
    t = _INITIAL.sub('', t)
    m = _LATIN.search(t)
    if m:
        out.append(f'Latin letters ({m.group(0)}…)')
    trad = sorted({c for c in v if c in _TRAD and c not in TRAD_ALLOW})
    if trad:
        out.append('traditional characters ' + ''.join(trad))
    if _ASCII_BR.search(v):
        out.append('ASCII brackets')
    m = _BAD_SEP.search(v)
    if m:
        out.append(f'separator {m.group(0)!r} (use ·)')
    if len(v) > MAX_LEN:
        out.append(f'{len(v)} characters (over {MAX_LEN})')
    return out


# ---------- V53: form of displayed Chinese notes (standards v1.76 §8 rule 9 N4; S456 D5, D11 a; S457) ----------
# Notes are prose: Latin is allowed for source and website names, acronyms, grade letters, model names, Roman numerals, initials
# and an original-language term in brackets or quotation marks. What fails: ASCII brackets or punctuation between Chinese
# characters, a hyphenated number range, an English ordinal suffix on a number, a lower-case Latin word outside brackets or
# quotation marks (outside NOTE_LATIN_ALLOW), and traditional characters outside TRAD_ALLOW.
V53_SCOPE = {'data/phases.csv': ['note_zh'], 'data/events.csv': ['note_zh'], 'data/event_polities.csv': ['note_zh'],
             'data/ratings.csv': [f'{d}_why_zh' for d in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')],   # h2 (S457)
             'data/spans.csv': ['note_zh'], 'data/polity_attributes.csv': ['note_zh'], 'data/relations.csv': ['note_zh'],   # h3 (S505, S504 D2 a)
             'data/measures.csv': ['note_zh'], 'data/exclusions.csv': ['reason_zh'], 'data/flags.csv': ['note_zh'],
             'data/administrations.csv': ['note_zh']}                                                                       # h4 as read
NOTE_LATIN_ALLOW = ['.tv', 'e.max', 'v0.2.1', 'ctext', 'rulers.org']   # S457: a domain name and a product name; S505: the Cliopatria version string (v0.2.1 from S524) and two source names
_H = r'[㐀-鿿]'
_N_ASCII_BR = re.compile(rf'(?<={_H})\(|\((?={_H})|(?<={_H})\)|\)(?={_H})')
_N_ASCII_P = re.compile(rf'(?<={_H})[,;:?!](?=\s?{_H})')
_N_RANGE = re.compile(r'(?<![A-Za-z0-9\-])\d{1,4}\s?[-–]\s?\d{1,4}(?![A-Za-z0-9])')
_N_ORD = re.compile(r'\d(?:st|nd|rd|th)(?![A-Za-z])')
_N_HIDE = re.compile(r'（[^（）]*）|“[^”]*”|‘[^’]*’|《[^》]*》|\([^()]*\)')
_N_WORD = re.compile(r'[A-Za-zÀ-ɏḀ-ỿ][A-Za-zÀ-ɏḀ-ỿ\-\.]*')


def note_faults(value):
    """The form faults of one displayed Chinese note (standards v1.76 §8 rule 9 N4): short labels, empty when it passes."""
    v = value or ''
    out = []
    if _N_ASCII_BR.search(v):
        out.append('ASCII brackets')
    m = _N_ASCII_P.search(v)
    if m:
        out.append(f'ASCII punctuation {m.group(0)!r}')
    m = _N_RANGE.search(v)
    if m:
        out.append(f'hyphenated range {m.group(0)!r} (use —)')
    m = _N_ORD.search(v)
    if m:
        out.append(f'English ordinal {m.group(0)!r}')
    t = v
    for a in NOTE_LATIN_ALLOW:
        t = t.replace(a, '')
    t = _N_HIDE.sub('', t)
    low = [w for w in _N_WORD.findall(t) if w[0].islower()]
    if low:
        out.append(f'lower-case Latin word ({low[0]}…)')
    trad = sorted({c for c in v if c in _TRAD and c not in TRAD_ALLOW})
    if trad:
        out.append('traditional characters ' + ''.join(trad))
    return out
