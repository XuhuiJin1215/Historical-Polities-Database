"""S447 - Stage M1g-3: the remaining tables, the extended detector and the S446 sample fixes (working codes out of the
displayed texts).

Scope (S446 D5 a, S447 plan D1 a): every displayed cell that V48 lists with the S447 detector (validate.CODE_RX extended
to "/"-joined codes, backticked field names, bare batch codes, "Stage N", "screened", "calibration list", "batch",
"this session"; S447 D5 a): the S447 tables (exclusions, administrations, measures, rulers, relations, retired IDs,
rating lines) and the cells of other tables the extended detector finds; plus the S446 cells corrected after the
second sample (S446 D3 a, S447 D10 a: lower-case sentence starts, run-together Chinese test names, meaning lost).
Method (S447 D2 a): scripts/m1g_glossary.py (extended: case-note heads, W10 heads, region groups, the territory rule,
rubric rows, "/"-joined tests) after the S445 rule; then the hand fragments of changes/S447_M1g3_edits.py, applied in
order; the vocabulary notes written as editor's instructions reworded (S447 D8 a).
Decisions (notes/sessions/2026-12-05-S447-M1g3-plan.md; D1-D12 all a; W11): D3 the S446 readings carried; D4 batch
R items by their content or dropped; D6 backticked names into plain words; D7 all retired IDs; D9 rating lines in
rubric words; D11 false hits as accepted rows, V48 transitional until S450.
Run from the repo root:  python changes/S447_M1g3_tables.py [--dry] [--left FILE]
"""
import collections, csv, os, re, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'changes')
from edit_ops import Data
from validate import DISPLAY_TEXT, code_hits, row_key, display_key
import m1g_glossary
import S447_M1g3_edits as HAND

SES = 'S447'
DRY = '--dry' in sys.argv
LEFT = sys.argv[sys.argv.index('--left') + 1] if '--left' in sys.argv else None
DIFF = sys.argv[sys.argv.index('--diff') + 1] if '--diff' in sys.argv else None
diff_rows = []
REASON = 'M1g-3 reading: working codes out of a displayed text (S447 D1-D12 a; scripts/m1g_glossary.py and hand edits)'
ABBR = re.compile(r"(?:\betc|\bc|\bch|\bcf|\bvol|\bp|\bpp|\bno|\bnos|\bfol|\bff|\be\.g|\bi\.e|\bSt|\bMt|\bviz|\bca|\bfl|\br|\bd|\bb|\bk|\bed|\beds|\btrans|\bn|\bvs|\bAH|\bH)\.\s$")

d = Data('.', session=SES)
g = m1g_glossary.Glossary('.')

def tidy(v, lang, orig):
    if lang == 'zh' and not re.search(r'[一-鿿）] +[一-鿿（]', orig):
        v = re.sub(r'([一-鿿）]) +(?=[一-鿿（])', r'\1', v)
    v = v.replace('；）', '）').replace(';)', ')').replace('（；', '（').replace('（，', '（').replace('(; ', '(').replace('(;', '(')
    v = v.replace('(, ', '(').replace('( ', '(').replace('（）', '').replace('()', '')
    v = re.sub(r'\s{2,}', ' ', v); v = re.sub(r'\s+([,;)]|\.(?!\.))', r'\1', v)
    v = v.replace('；）', '）').replace(';)', ')').replace('，）', '）').replace(',)', ')').strip()
    if lang == 'en':        # a sentence start left in lower case by a dropped head (S447 sample)
        if v[:1].islower() and not orig[:1].islower():
            v = v[0].upper() + v[1:]
        def cap(m):
            if ABBR.search(v[max(0, m.start() - 8):m.start()]): return m.group(0)
            if v[m.start():m.start() + 30] in orig: return m.group(0)      # lower case already in the original
            return m.group(0).upper()
        v = re.sub(r"(?<=\. )[a-z](?=[a-z])", cap, v)
    return v

def repair(v, lang):
    """Form faults left by the earlier rule passes (S447 sample of S446, D10 a): stray punctuation where a code went."""
    o = v
    if lang == 'en':
        o = re.sub(r"^second part \(([^()]*)\)\. (\w)", lambda m: m.group(1)[0].upper() + m.group(1)[1:] + '. ' + m.group(2).upper(), o)
        if re.match(r"(?:the|a|an) ", o): o = o[0].upper() + o[1:]
        def cap(m):
            if ABBR.search(o[max(0, m.start() - 8):m.start()]): return m.group(0)
            if (o[:m.start()].count('"') % 2) or o[:m.start()].count('“') > o[:m.start()].count('”'): return m.group(0)
            return m.group(0)[0].upper() + m.group(0)[1:]
        o = re.sub(r"(?<=[a-z0-9)\]\"”][.] )(?:the|an|on another reading|a) (?=[a-z])", cap, o)
        if o.count(')') > o.count('(') and o.find(')') < (o.find('(') if '(' in o else len(o)): o = o.replace(')', '', 1)
        o = re.sub(r"\s?\(\(\d\)\)", '', o).replace(' ()', '').replace('()', '')
        o = o.replace('Tested): ', 'Tested: ').replace('Egba : ', 'Egba: ')
        o = o.replace('(the significance filter Sumer row: no filter, each city tested on the inclusion tests)',
                      '(no significance filter for the Sumerian cities: each city is tested on the inclusion tests)')
        o = o.replace('husband of Dynamis: the own-succession test)', 'husband of Dynamis: the house lost its own succession)')
        o = o.replace('not a protectorate (the foreign-relations test limits)', 'not a protectorate (it kept its own foreign relations)')
        o = o.replace('the member and vassal tests the vassal tests', 'the vassal tests').replace('(the member and vassal tests filter table)', '(the filter table)')
        o = o.replace('An internal takeover and: in 1388', 'An internal takeover: in 1388')
        o = re.sub(r"\(the reading for the Andean señoríos and the Muisca(?: of S58)? ?: the Colombian", '(the Colombian', o)
        o = re.sub(r"\bthe reading for ([^()]+?) \(\1\)", r"the reading for \1", o)
        o = o.replace('(An earlier candidate list', '(an earlier candidate list')
        o = o.replace('The occupation governments are the government test', 'The occupation governments fail the government test')
        o = o.replace('(: ', '(').replace(':)', ')').replace(';;', ';').replace('; the case)', ')').replace(' under : ', ': ')
        o = re.sub(r"(?<=\w) : (?=\w)", ': ', o)
        o = re.sub(r"\b(test|tests|rule)/the ", r"\1 and the ", o)
        o = re.sub(r"\((?:;|,) ", '(', o)
    else:
        if o.count('）') > o.count('（') and o.find('）') < (o.find('（') if '（' in o else len(o)): o = o.replace('）', '', 1)
        o = re.sub(r"（（\d））", '', o).replace('（）', '').replace('（，', '（').replace('（；', '（').replace('检验检验', '检验')
        o = o.replace('即为一段，如雅典前683—前322年）', '即为一段（如雅典前683—前322年）')
        o = o.replace('（显著性门槛苏美尔一行：无过滤，各城依纳入检验）', '（苏美尔诸城不设显著性门槛：各城依纳入检验）')
        o = o.replace('为狄纳米斯之夫，乃外人）', '为狄纳米斯之夫，乃外人：王室失其自主继承）')
        o = o.replace('非保护国（对外关系检验之约束）', '非保护国（其仍自主对外）')
        o = o.replace('成员与藩属检验藩属检验', '藩属检验').replace('（注解）', '').replace('；注：', '；')
        o = o.replace('（内部夺权；易主规则内部）', '（内部夺权）').replace('（易主规则内部）', '（内部篡位）').replace('；易主规则内部）', '；内部易主）').replace('易主规则内部更替', '内部更替')
        o = o.replace('（：', '（').replace('：）', '）').replace('；；', '；').replace('依不属', '不属')
        o = re.sub(r"检验/(?=[一-鿿]{2,10}检验)", '检验与', o)
        o = o.replace('排除检验政府检验', '排除检验（政府检验）').replace('排除检验扶植检验', '排除检验（扶植检验）')
        o = o.replace('对外关系检验“非对外关系检验”', '不受对外关系检验所限')
        if o.count('（') > o.count('）') and '；。' in o: o = o.replace('；。', '）。', 1)
    return o

M1G = set()      # cells written by the M1g rule passes (S445, S446): their form faults are repaired here too
OLD = {}         # their text before M1g (the first logged old text): ellipses the S445 rule collapsed are restored
with open('changes/log.csv', encoding='utf-8', newline='') as _f:
    for _r in csv.DictReader(_f):
        if _r['session'] in ('S445', 'S446') and _r['op'] == 'set_text':
            _m = re.match(r"(\S+) (\S+?)_(en|zh) was: (.*)", _r['detail'], re.S)
            if _m:
                _k = (_m.group(1), _r['ids'], f"{_m.group(2)}_{_m.group(3)}")
                M1G.add(_k); OLD.setdefault(_k, _m.group(4))

def ellipses(o, key):
    """Restore ' ... ' where the S445 rule turned it into '. ' (13 cells; S447)."""
    old = OLD.get(key, '')
    for m in re.finditer(r"(\w+)( ?)\.\.\.( ?)(\w+)", old):
        a, b = m.group(1), m.group(4)
        o = re.sub(re.escape(a) + r" ?\. ?" + re.escape(b), lambda _x: a + m.group(2) + '...' + m.group(3) + b, o, count=1)
    return o

def hand(v):
    for e in HAND.E:
        if e[0] == 're':
            v = re.sub(e[1], e[2], v)
        elif e[0] in v:
            v = v.replace(e[0], e[1])
    return v

stats = collections.Counter(); left_rows = []
FALSE = {(i, c) for i, c, _ in HAND.FALSE}
with open('docs/accepted-warnings.csv', encoding='utf-8', newline='') as _f:
    FALSE |= {(a['id'], a['match']) for a in csv.DictReader(_f) if a['check'] == 'V48'}
for path, bases in DISPLAY_TEXT.items():
    name = path[:-4].replace('data/', '') if path.startswith('data/') else path[:-4]
    rows = d.t[name]
    for r in list(rows):
        for b in bases:
            new = {}
            for lang in ('en', 'zh'):
                v = r.get(f'{b}_{lang}', '')
                if not v: continue
                coded = bool(code_hits(v))
                o = hand(v)
                if coded:
                    o = repair(tidy(hand(g(v, lang, path, r.get('session') if path == 'data/exclusions.csv' else None)), lang, v), lang)
                elif o != v:
                    o = repair(tidy(o, lang, v), lang)
                elif (path, display_key(path, r), f'{b}_{lang}') in M1G and ellipses(repair(v, lang), (path, display_key(path, r), f'{b}_{lang}')) != v:
                    o = ellipses(repair(v, lang), (path, display_key(path, r), f'{b}_{lang}'))
                else:
                    continue
                stats[(path, 'with' if coded else 'fix')] += 1
                hits = list(dict.fromkeys(code_hits(o)))      # as V48: an accepted row (id, code) covers the cell's message
                if hits and not any((display_key(path, r), h) in FALSE for h in hits):
                    stats[(path, 'left')] += 1
                    left_rows.append({'table': path, 'id': display_key(path, r), 'column': f'{b}_{lang}', 'codes': ', '.join(hits),
                                      'text': o})
                    continue
                if o != v:
                    new[lang] = o; stats[(path, 'written')] += 1
                    kind = 'repair'
                    if coded:
                        _rule = repair(tidy(g(v, lang, path, r.get('session') if path == 'data/exclusions.csv' else None), lang, v), lang)
                        kind = 'rule' if _rule == o else 'hand'
                    diff_rows.append({'table': path, 'id': display_key(path, r), 'column': f'{b}_{lang}', 'kind': kind, 'before': v, 'after': o})
            if new and not path.startswith('vocab/'):
                d.set_text(path, row_key(path, r), b, en=new.get('en', r[f'{b}_en']), zh=new.get('zh', r[f'{b}_zh']),
                           reason=REASON)
            elif new:                               # vocabulary notes (S447 D8 a): set in place, logged
                for lang, val in new.items():
                    d._note('set_term', f"{name}.{r.get('id', r.get('value', ''))}",
                            f"{path} {b}_{lang} was: {r[f'{b}_{lang}']}. {REASON}", '')
                    r[f'{b}_{lang}'] = val
                d._touch(name)

# ---------------------------------------------------------------- D11: reviewed false hits
AP = 'docs/accepted-warnings.csv'
with open(AP, encoding='utf-8', newline='') as f:
    acc = list(csv.DictReader(f))
have = {(a['check'], a['id'], a['match']) for a in acc}
add = [{'check': 'V48', 'id': i, 'match': c, 'reason': why, 'session': SES} for i, c, why in HAND.FALSE
       if ('V48', i, c) not in have]

print(f'{SES}: M1g-3 reading of the remaining tables and the extended detector')
tw = tx = tf = tl = 0
for path in DISPLAY_TEXT:
    w, fx = stats[(path, 'with')], stats[(path, 'fix')]
    if w or fx:
        print(f'  {path:32} cells with a code {w:5,}  fixes without a code {fx:4,}  written {stats[(path, "written")]:5,}'
              f'  left {stats[(path, "left")]:4,}')
        tw += w; tf += fx; tx += stats[(path, 'written')]; tl += stats[(path, 'left')]
print(f'  all: {tw:,} coded cells, {tf:,} other fixes, {tx:,} written, {tl:,} left; V48 accepted rows added: {len(add)}')
if LEFT:
    with open(LEFT, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['table', 'id', 'column', 'codes', 'text'], lineterminator='\n')
        w.writeheader(); w.writerows(left_rows)
if DIFF:
    with open(DIFF, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['table', 'id', 'column', 'kind', 'before', 'after'], lineterminator='\n')
        w.writeheader(); w.writerows(diff_rows)
if not DRY:
    with open(AP, 'w', encoding='utf-8', newline='') as f:      # first: the save-time guard reads the accepted rows
        w = csv.DictWriter(f, fieldnames=['check', 'id', 'match', 'reason', 'session'], lineterminator='\n')
        w.writeheader(); w.writerows(acc + add)
    print(f'  wrote {AP} ({len(acc) + len(add)} rows, {len(add)} from {SES})')
    d.save()
