"""Validator for the Historical Polities v2 data (schema v1.31 (S531: hatch_years home @YEAR); v1.30 (S529: crosswalk hatch_years); v1.29 (S526: places.coord_precision, capital role centre); v1.28 (S525: crosswalk draw, draw_years); v1.27 (S524: Cliopatria release tag v0.2.1); v1.26 (S521: one region per polity, polities.note_place, countries.continent); v1.23, §4 checks V1–V53 (V49, V50 in S448; V51 in S449; V48 extended and V48, V50 errors in S450; V52 in S452; V53 in S457); V44 narrowed in S126; V46 added in S138b; V47 and
docs/accepted-warnings.csv added in S367; V48 and V29 through the accepted-warnings list in S445).

Standard library only, so it runs anywhere (locally and in GitHub Actions).
Usage:  python scripts/validate.py [--repo .] [--max 20] [--strict] [--show-accepted]
Exit code 1 if there are errors (or open warnings with --strict). V48 and V50 are errors from the M1g close (S450 D3 a). Warnings listed in docs/accepted-warnings.csv (check, id, match,
reason, session) are counted as accepted and not shown, unless --show-accepted (schema v1.15 §4.1, S366 D2 a).
"""
import math, argparse, csv, collections, datetime, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import changelog                                     # S449: the change log in parts
import zh_names                                      # S452: Chinese name form rules (V52)

# ---------------------------------------------------------------- specification
REQ, OPT = True, False
SPEC = {  # file -> [(column, required)]
    'data/polities.csv': [('polity_id', REQ), ('name_en', REQ), ('name_zh', REQ), ('qualifier_en', OPT), ('qualifier_zh', OPT),
        ('lineage_id', OPT), ('region_id', REQ), ('present_day_codes', REQ), ('founder_en', OPT),
        ('founder_zh', OPT), ('evidence_tier', REQ), ('wikidata', OPT), ('enwiki', OPT), ('note_en', OPT), ('note_zh', OPT),
        ('note_place', OPT)],   # v1.11 (S84); v1.26 (S521): the second region dropped (S520 D2), note_place added (S520 D4)
    'data/spans.csv': [('polity_id', REQ), ('span_no', REQ), ('start', REQ), ('end', OPT), ('start_precision', OPT),
        ('end_precision', OPT), ('certainty', OPT), ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],
    'data/polity_names.csv': [('polity_id', REQ), ('name_type', REQ), ('name_en', OPT), ('name_zh', OPT), ('start', OPT),
        ('end', OPT), ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],
    'data/lineages.csv': [('lineage_id', REQ), ('name_en', REQ), ('name_zh', REQ), ('note_en', OPT), ('note_zh', OPT)],
    'data/unions.csv': [('union_id', REQ), ('name_en', REQ), ('name_zh', REQ), ('note_en', OPT), ('note_zh', OPT)],
    'data/union_members.csv': [('union_id', REQ), ('polity_id', REQ), ('start', REQ), ('end', OPT), ('source', OPT),
        ('note_en', OPT), ('note_zh', OPT)],
    'data/relations.csv': [('from_id', REQ), ('to_id', REQ), ('type', REQ), ('start', OPT), ('end', OPT), ('certainty', OPT),
        ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],
    'data/polity_attributes.csv': [('polity_id', REQ), ('attribute', REQ), ('value_id', REQ), ('role', OPT), ('scope', OPT),
        ('start', OPT), ('start_precision', OPT), ('end', OPT), ('end_precision', OPT), ('share_pct', OPT), ('share_year', OPT),
        ('is_primary', REQ), ('certainty', OPT), ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],   # v1.6 (S71); scope v1.34 (S545)
    'data/measures.csv': [('scope_id', REQ), ('area_kkm2', OPT), ('area_year', OPT), ('area_method', OPT), ('area_source', OPT),
        ('area_certainty', OPT), ('population_m', OPT), ('population_year', OPT), ('population_method', OPT),
        ('population_source', OPT), ('population_certainty', OPT), ('note_en', OPT), ('note_zh', OPT)],   # v1.7 (S73)
    'data/administrations.csv': [('admin_id', REQ), ('name_en', REQ), ('name_zh', OPT), ('type', REQ), ('start', REQ), ('end', OPT),
        ('start_precision', OPT), ('end_precision', OPT), ('admin_polity_ids', OPT), ('native_polity_id', OPT),
        ('present_day_codes', OPT), ('wikidata', OPT), ('certainty', OPT), ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],   # v1.7
    'data/events.csv': [('event_id', REQ), ('name_en', REQ), ('name_zh', REQ), ('type', REQ), ('start', REQ), ('end', OPT),
        ('start_precision', OPT), ('end_precision', OPT), ('start_month', OPT), ('start_day', OPT), ('place_id', OPT),
        ('wikidata', OPT), ('certainty', OPT), ('source', OPT), ('note_en', REQ), ('note_zh', OPT)],   # v1.8 (S77; standards §4a)
    'data/event_polities.csv': [('event_id', REQ), ('polity_id', REQ), ('role', REQ), ('marks', OPT), ('note_en', OPT),
        ('note_zh', OPT)],                                                                                # v1.8 (S77)
    'data/flags.csv': [('polity_id', REQ), ('start', REQ), ('end', OPT), ('start_precision', OPT), ('end_precision', OPT),
        ('commons_file', REQ), ('name_en', OPT), ('name_zh', OPT), ('evidence', REQ), ('is_primary', REQ), ('certainty', OPT),
        ('source', OPT), ('note_en', OPT), ('note_zh', OPT)],                                          # v1.9 (S79; standards §7c)
    'data/media.csv': [('commons_file', REQ), ('licence', REQ), ('licence_name', OPT), ('licence_url', OPT), ('author', OPT),
        ('credit', OPT), ('attribution_required', REQ), ('sha1', OPT), ('width', OPT), ('height', OPT), ('mime', OPT),
        ('retrieved', OPT)],                                                     # v1.9: written by scripts/fetch_media.py
    'data/exclusions.csv': [('exclusion_id', REQ), ('name_en', REQ), ('name_zh', REQ), ('start', REQ), ('end', OPT),
        ('start_precision', OPT), ('end_precision', OPT), ('region_id', REQ), ('outcome', REQ), ('related_polity_id', OPT),
        ('reason_en', REQ), ('reason_zh', REQ), ('source', REQ), ('session', REQ)],         # v1.10 (S82; standards I6, S81 D3)
    'data/crosswalk_cliopatria.csv': [('polity_id', REQ), ('cliopatria_name', REQ), ('relation', REQ), ('draw', REQ),
        ('draw_years', OPT), ('hatch_years', OPT), ('wikidata', OPT), ('release', REQ), ('note_en', OPT), ('note_zh', OPT)],   # v1.10 (S82; S81 D7); draw v1.28 (S525); hatch_years v1.30 (S529)
    'data/phases.csv': [('phase_id', REQ), ('polity_id', REQ), ('name_en', REQ), ('name_zh', OPT), ('start', REQ), ('end', OPT),
        ('note_en', OPT), ('note_zh', OPT), ('legacy_score', OPT)],
    'data/ratings.csv': [('scope_id', REQ)] + [(d, REQ) for d in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')]
        + [(f'{d}_why_{l}', OPT) for d in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc') for l in ('en', 'zh')]
        + [('method', REQ), ('rubric_version', REQ), ('prompt_version', OPT), ('rated_on', OPT), ('note_en', OPT), ('note_zh', OPT)],
    'data/rulers.csv': [('ruler_id', REQ), ('polity_id', REQ), ('role', REQ), ('title_id', REQ), ('name_en', REQ), ('name_zh', REQ),
        ('alt_name_en', OPT), ('alt_name_zh', OPT),
        ('start', OPT), ('end', OPT), ('start_precision', OPT), ('end_precision', OPT), ('is_acting', REQ), ('certainty', OPT),
        ('source', OPT), ('note_en', OPT), ('note_zh', OPT), ('source_note_en', OPT), ('source_note_zh', OPT)],   # v1.18 (S445)
    'data/sources.csv': [('source_id', REQ), ('citation', REQ), ('url', OPT), ('accessed', OPT), ('note', OPT)],
    'data/retired_ids.csv': [('id', REQ), ('replaced_by', OPT), ('reason_en', OPT), ('reason_zh', OPT), ('session', OPT)],
}
VBASE = [('id', REQ), ('en', REQ), ('zh', REQ), ('parent', OPT), ('note_en', OPT), ('note_zh', OPT)]

# ---------------------------------------------------------------- displayed texts (schema v1.18 §4, standards v1.69 §8; S444 D1, D9)
# Text columns the website shows (each base has _en and _zh). They carry no working codes: sessions, batches, decisions,
# screening numbers, rule references, versions or internal IDs (V48; edit_ops refuses new ones at save()). The trace of a change
# stays in changes/log.csv, the session reports and ratings.note (not shown).
DISPLAY_TEXT = {
    'data/polities.csv': ['note'], 'data/spans.csv': ['note'], 'data/polity_names.csv': ['note'], 'data/lineages.csv': ['note'],
    'data/unions.csv': ['note'], 'data/union_members.csv': ['note'], 'data/relations.csv': ['note'],
    'data/polity_attributes.csv': ['note'], 'data/measures.csv': ['note'], 'data/phases.csv': ['note'],
    'data/rulers.csv': ['note', 'source_note'], 'data/events.csv': ['note'], 'data/event_polities.csv': ['note'],
    'data/flags.csv': ['note'], 'data/administrations.csv': ['note'], 'data/exclusions.csv': ['reason'],
    'data/retired_ids.csv': ['reason'],
    'data/ratings.csv': [f'{d}_why' for d in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')],
}
for _v in ('countries', 'enums', 'ethnic_groups', 'event_types', 'government_types', 'ideologies', 'languages', 'places', 'regions',
           'religions', 'titles'):
    DISPLAY_TEXT[f'vocab/{_v}.csv'] = ['note']
_B, _E = r"(?<![A-Za-z0-9_\-.])", r"(?![A-Za-z0-9_\-])"      # ASCII bounds: a code may touch Chinese characters; "/" is no bound (S447: "T2/V1")
CODE_RX = re.compile("|".join([
    r"(?<![A-Za-z0-9_])S3-[A-Z]\d+(?:-[A-Za-z0-9]+)*",            # batch (S3-G05-B4; ASCII bound from S450: after a Chinese character too)
    _B + r"S\d{2,3}[a-z]?" + _E,                                   # session (S385, S262a)
    _B + r"M1[a-i](?:-\d+)?" + _E,                                 # stage (M1g, M1f-3)
    _B + r"D\d{1,2}(?: ?[a-c])?" + _E,                             # decision (D6 a)
    _B + r"(?:[GIRTFVWCQ]\d{1,2}|Ph\d)[a-e]?(?:\.\d+)*" + _E,      # rule codes (G9.2, I1, R3, T1, F3, V29, W10, C11a, Q2, Ph2b)
    _B + r"T-C\d" + _E,                                            # tier-C tests
    _B + r"C\d{3}" + _E,                                           # screening number (C137)
    r"§\s?\d+[a-z]?(?:\.\d+[a-z]?)*",                              # standards or rubric section (§3.3a)
    r"(?<!Cliopatria )" + _B + r"v\d\.\d+" + _E, r"\brubric \d\.\d",  # versions (not the Cliopatria release)
    _B + r"[PXUAEL]\d{4,5}(?:-\d{2})?" + _E,                       # internal IDs
    _B + r"i\d(?:_[tv]\d)?" + _E, r"\bnon_polity\b",                 # exclusion outcome codes (i1, i2_t1, non_polity)
    r"(?i:\bscreening\b)", r"筛选|筛查", r"(?i:\bedit_ops\b|accepted-warnings)",
    # S447 (S446 D4 a, S447 D5 a): working words that are not codes
    r"`[A-Za-z_][A-Za-z0-9_]*`",                                   # backticked field names (`enwiki`, `restoration_of`)
    _B + r"B\d{1,2}[a-z]?" + _E,                                   # bare batch codes (B7a, 于B7a)
    r"\bStages? \d\b", r"第[一二三四五六\d]阶段(?=收尾|批次|之读法|保留|S\d|名单|清单|候选|[）：，])",   # project stages (not 第二阶段 = a phase)
    r"(?i:\b(?:un)?screened\b|calibration list|\bbatch(?:es)?\b|\bthis session\b)", r"批次|校准名单",
    # S448 (S448 D7 a): Appendix A references, vocabulary IDs, bare field names, an empty section sign
    r"(?<![A-Za-z0-9_.])A\.\d{1,2}(?![A-Za-z0-9_])", r"(?<![A-Za-z0-9_.])(?:gov|title|rel|lang|eth|place|ideo|evt|region)\.[a-z][a-z_0-9]{2,}",
    r"(?<![A-Za-z0-9_./:-])(?:date_check|restoration_of|split_from|succeeded_by|rival_claimant|effective_ruler|vassal_of|member_of)(?![A-Za-z0-9_.])",
    r"[（(]§[)）]",
    # S450 (S450 D1, D3 a): method references by name, ladder era codes, numbered rules, file names, unit keys, earlier values
    r"\(A test\b|\bA test,|A的检验", r"\b(?:the|a) rung\b|\brung\)|\bthe ladder\b|\bladder's\b|\(ladder\)",
    r"依阶梯|（阶梯|阶梯[）之；]|E\d{2}阶梯|[A-Za-z一-龥]{1,4}阶梯）",
    r"(?i:\brubric\b)|评级锚点|评分基准|评分锚定|标尺锚点|同锚点",
    _B + r"E(?:0[1-9]|1[0-2])" + r"(?![0-9A-Za-z])",
    r"\b(?:restoration|evidence test) rule [a-z]?\d\b|\(rule \d\b|, rule \d\b|\bunder rule \d\b|\bcase note\b|规则 ?[a-z]?\d(?![\d年])",
    r"(?<![\w/])[a-z_]+\.(?:csv|py|json|md)\b|\bnotes/(?:review|scripts|sessions)/",
    r"(?<![A-Za-z0-9])[A-Z][a-z]+_(?:[A-Z][a-z]*|core|north|plus|land|domain)(?![A-Za-z0-9_]|\.html?\b|_)",
    r"Previous value: (?:gis|estimate|derived)\b|原值：(?:gis|estimate|derived)\b",
]))
# Displayed texts in a single language column (S450 D2 a): the source citations shown in each polity's Sources list.
PLAIN_TEXT = {'data/sources.csv': ['citation']}
# V50 (S448 D10 a): database source names in a ruler's remark (they belong in the source note)
CITE_RX = re.compile(r"\b(?:en|zh|ru|de|fr|es|it|ja|pt|pl|tr|ar|fa|id|nl|sv|no|da|fi|cs|hu|ko|vi|th|he|el|uk|ro|bg|sr|hr|ca|eu|gl|la|ms|hi|bn|ta|te|ur)wiki\b|WorldStatesmen|英文维基|中文维基|俄文维基|世界政要")
PROMOTE = {'V48', 'V50'}     # errors from the M1g close (S450 D3 a; transitional warnings S445–S449); a reviewed false hit is still an accepted row

def code_hits(text):
    """The working codes in a displayed text (V48)."""
    return [m.group(0) for m in CODE_RX.finditer(text or '')]

ROW_KEY = {   # columns that identify a row of a displayed table (set_text, S445)
    'data/spans.csv': ('polity_id', 'span_no'), 'data/polity_names.csv': ('polity_id', 'name_type', 'name_en', 'name_zh', 'start'),
    'data/relations.csv': ('from_id', 'to_id', 'type', 'start'),
    'data/polity_attributes.csv': ('polity_id', 'attribute', 'value_id', 'role', 'start', 'scope'),   # scope v1.34 (S545)
    'data/union_members.csv': ('union_id', 'polity_id', 'start'), 'data/flags.csv': ('polity_id', 'start'),
    'data/event_polities.csv': ('event_id', 'polity_id', 'role'), 'vocab/enums.csv': ('field', 'value'),
}
def row_key(path, r):
    return tuple(r[c] for c in ROW_KEY[path]) if path in ROW_KEY else (r[next(iter(r))],)

def display_key(path, r):
    """The ID that V48 messages and accepted-warnings rows use for a row of a displayed table."""
    if path == 'data/spans.csv': return f"{r['polity_id']}#{r['span_no']}"
    if path == 'data/event_polities.csv': return f"{r['event_id']}/{r['polity_id']}"
    first = next(iter(r))
    return r[first]
VOCAB = {  # file -> (id prefix, extra columns)
    'regions': ('reg.', [('sort', OPT)]),
    'countries': ('', [('is_current', REQ), ('continent', REQ)]),             # continent: v1.26 (S521; UN M49, S520 D10)
    'ethnic_groups': ('eth.', [('level', OPT), ('wikidata', OPT)]),
    'languages': ('lang.', [('level', OPT), ('iso639_3', OPT), ('glottocode', OPT), ('wikidata', OPT)]),
    'religions': ('rel.', [('level', OPT), ('wikidata', OPT)]),
    'ideologies': ('ideo.', [('wikidata', OPT)]),                                   # v1.6 (S71)
    'places': ('place.', [('modern_en', OPT), ('modern_zh', OPT), ('country', OPT), ('lat', OPT), ('lon', OPT), ('wikidata', OPT),
                          ('coord_precision', OPT)]),                            # coord_precision v1.29 (S526)
    'government_types': ('gov.', [('roles', REQ), ('definition_en', OPT), ('definition_zh', OPT)]),
    'titles': ('title.', [('gender', REQ), ('rank_note', OPT)]),
    'event_types': ('evt.', [('level', REQ)]),                                       # v1.8 (S77; standards §4a D6)
}
for f, (_, extra) in VOCAB.items():
    # countries keep is_current before the notes; other vocabularies append their extra columns
    SPEC[f'vocab/{f}.csv'] = VBASE[:4] + extra + VBASE[4:] if f == 'countries' else VBASE + extra
SPEC['vocab/enums.csv'] = [('field', REQ), ('value', REQ), ('en', REQ), ('zh', REQ), ('sort', OPT)]

ENUM = {
    'precision': {'exact', 'circa', 'decade', 'century'},
    'certainty': {'certain', 'probable', 'disputed'},
    'evidence_tier': {'A', 'B', 'C'},
    'name_type': {'official', 'native', 'conventional', 'historiographic', 'alternative'},   # native: schema v1.32 (S535)
    'relation_type': {'succeeded_by', 'restoration_of', 'split_from', 'merged_into', 'vassal_of', 'member_of', 'claims_succession_of'},
    'attribute': {'ethnic_group', 'language', 'religion', 'ideology', 'capital', 'government_type'},
    'ruler_role': {'monarch', 'head_of_state', 'head_of_government', 'party_leader', 'governor_general', 'regent',
                   'rival_claimant', 'effective_ruler'},
    'rating_method': {'legacy', 'manual', 'ai_assisted'},
    'gender': {'m', 'f', 'n'},
    'measure_method': {'census', 'published', 'gis', 'derived', 'estimate', 'legacy'},          # v1.7 (S72 D10)
    'admin_type': {'colony', 'protectorate', 'mandate', 'trust_territory', 'leased_territory', 'condominium',
                   'military_occupation', 'occupation_zone', 'international_administration', 'client_state'},   # v1.7 (S72 D13)
    'event_role': {'party', 'affected'},                                                        # v1.8 (S76 D5)
    'event_marks': {'start', 'end', 'phase'},                                                   # v1.8 (S76 D8)
    'flag_evidence': {'official', 'attested', 'depicted'},                                      # v1.9 (S78 D2)
    'licence': {'public_domain', 'cc0', 'cc_by', 'cc_by_sa', 'other'},                          # v1.9 (S78 D6); other = not free
    'exclusion_outcome': {'i1', 'i2_t1', 'i2_t2', 'i2_t3', 'i3', 'i4', 'i5_v1', 'i5_v2', 'i5_v3', 'filter', 'non_polity',
                          'defer'},                                                             # v1.10 (S81 D2/D3)
    'crosswalk_relation': {'same', 'part', 'contains', 'composite'},                            # v1.10 (S81 D7)
    'crosswalk_draw': {'fill', 'outline', 'colony'},                                            # v1.28 (S524 D4)
    'coord_precision': {'approx', 'region'},                                                    # v1.29 (S526)
    'attribute_scope': {'empire'},             # v1.34 (S545, S544 D2 c): empty = the home country (the polity's own territory)
    'note_place': {'page', 'sources'},                                                          # v1.26 (S520 D4)
    'continent': {'africa', 'america', 'asia', 'europe', 'oceania'},                            # v1.26 (S520 D10; UN M49)
    'bool': {'true', 'false'},
}
# v1.34 (S545, S544 D2 c): the administrations whose people an `empire` prevalence row counts (standards v1.86 §7.1)
COLONIAL_TYPES = ('colony', 'protectorate', 'mandate', 'trust_territory', 'leased_territory', 'condominium')
SCOPED_ATTRS = ('ethnic_group', 'language', 'religion')
ATTR_VOCAB = {'ethnic_group': 'ethnic_groups', 'language': 'languages', 'religion': 'religions', 'ideology': 'ideologies',
              'capital': 'places', 'government_type': 'government_types'}
# v1.6 (S70 D1–D4): a row is either a status row or a prevalence row (band = share of the directly governed population)
BANDS = {'predominant': 80, 'majority': 50, 'major': 20, 'minor': 10, 'small': 5, 'minimal': 0}   # lower bounds, %
BAND_TOP = {'predominant': 100, 'majority': 79.999, 'major': 49.999, 'minor': 19.999, 'small': 9.999, 'minimal': 4.999}
STATUS = {'ethnic_group': {'ruling'}, 'language': {'official', 'liturgical'}, 'religion': {'official', 'ruling'},
          'ideology': {'official'}}
LEGACY_ROLES = {'capital': {'symbolic'}}   # legacy rows, replaced in the Stage 3 batches (S70 D10); zero by the Stage 3 close
ATTR_ROLES = {'ethnic_group': STATUS['ethnic_group'] | set(BANDS), 'language': STATUS['language'] | set(BANDS),
              'religion': STATUS['religion'] | set(BANDS), 'ideology': STATUS['ideology'],
              'capital': {'seat', 'official', 'secondary', 'centre'} | LEGACY_ROLES['capital'], 'government_type': {''}}
VOCAB_LEVELS = {'religions': ('family', 'tradition', 'branch', 'school'),      # top -> bottom (S70 D7–D9)
                'languages': ('family', 'branch', 'language', 'stage'),
                'ethnic_groups': ('grouping', 'people'),
                'event_types': ('family', 'type')}                             # v1.8 (S76 D6)
DIMS = ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc')
GRADES = {'S', 'A', 'B', 'C', 'D'}
DUR_T, AREA_T, POP_T = (500, 200, 100, 50), (1e7, 3e6, 1e6, 1e5), (1e8, 3e7, 1e7, 3e6)
WINDOW = {'': 0, 'exact': 0, 'circa': 10, 'decade': 9, 'century': 99}   # §6.1 (proposed), years of possible shift
RE_ID = {'polity': re.compile(r'P\d{5}$'), 'phase': re.compile(r'P\d{5}-\d{2}$'), 'ruler': re.compile(r'R\d{6}$'),
         'lineage': re.compile(r'L\d{4}$'), 'union': re.compile(r'U\d{4}$'), 'iso3': re.compile(r'[A-Z]{3}$'),
         'wikidata': re.compile(r'Q\d+$'), 'iso639_3': re.compile(r'[a-z]{3}$'), 'glottocode': re.compile(r'[a-z0-9]{4}\d{4}$')}
RE_ID['admin'] = re.compile(r'A\d{4}$')
RE_ID['event'] = re.compile(r'E\d{5}$')                                         # v1.8 (S77)
RE_ID['exclusion'] = re.compile(r'X\d{4}$')                                     # v1.10 (S82)
def parse_draw_years(v):
    """'1961:' / ':1278' / '587:1943;1945:1945' -> [(lo, hi), ...] (open ends as +-10**6); None if malformed (v1.28, S525)."""
    out = []
    for part in v.split(';'):
        m = re.fullmatch(r'(-?[1-9][0-9]*)?:(-?[1-9][0-9]*)?', part)
        if not m:
            return None
        lo = int(m.group(1)) if m.group(1) else -10 ** 6
        hi = int(m.group(2)) if m.group(2) else 10 ** 6
        if lo > hi or (out and lo <= out[-1][1]):
            return None
        out.append((lo, hi))
    return out


def parse_hatch_years(v):
    """v1.30 (S529): '1415:' / '1707:1800;1801:1922=GBR,IRL;1923:' -> [(lo, hi, codes or None), ...]: in these years the
    row's shapes are split by present-day borders; land outside the polity's home countries (those of its capitals in the
    year, or the ISO codes after '=') is drawn hatched. v1.31 (S531 D3): a home code may also be '@YEAR', the row's own
    Cliopatria shape alive in that year ('1914:1918=@1913', '1936:=@1937,AUT'). None if malformed."""
    out = []
    for part in v.split(';'):
        rng, _, codes = part.partition('=')
        w = parse_draw_years(rng)
        if w is None or len(w) != 1:
            return None
        cs = codes.split(',') if codes else None
        if cs is not None and not all(re.fullmatch(r'[A-Z]{3}|@-?[1-9]\d*', c) for c in cs):
            return None
        lo, hi = w[0]
        if out and lo <= out[-1][1]:
            return None
        out.append((lo, hi, cs))
    return out


RE_RELEASE = re.compile(r'v\d+(\.\d+)+$')                                     # Cliopatria release tag, e.g. v0.2.1 (S524)
SLUG = re.compile(r'[a-z0-9_.]+$')
# v1.7 (S72 D13): administered territories that count to their first administrator (standards §7b); the rest count to nobody
ADMIN_COUNTED = {'colony', 'protectorate', 'mandate', 'trust_territory', 'leased_territory', 'condominium'}
FREE_LICENCES = {'public_domain', 'cc0', 'cc_by', 'cc_by_sa'}                       # v1.9 (S78 D6)
MEASURES = (('area', 'area_kkm2', 'area_year', AREA_T), ('population', 'population_m', 'population_year', POP_T))

# ---------------------------------------------------------------- helpers
class Report:
    def __init__(self):
        self.items = collections.defaultdict(list)     # (check, level) -> messages
    def err(self, check, msg):
        self.items[(check, 'error')].append(msg)
    def warn(self, check, msg):
        self.items[(check, 'warning')].append(msg)
    def count(self, level):
        return sum(len(v) for (c, l), v in self.items.items() if l == level)

def grade(v, t):
    for g, x in zip('SABC', t):
        if v >= x:
            return g
    return 'D'
def area_grade(kkm2):
    """Area grade from a value in thousand km²: graded at the precision of that unit, i.e. rounded to the nearest whole
    thousand km² (half up) before the thresholds are applied (standards v1.38 §7b, S102: 99,720 km² -> 100 thousand -> C)."""
    return grade(math.floor(float(kkm2) + 0.5) * 1e3, AREA_T)

def era_years(a, b):
    """Inclusive count of years from a to b, historical numbering (no year 0)."""
    return b - a + 1 - (1 if a < 0 < b else 0)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--max', type=int, default=20, help='messages shown per check')
    ap.add_argument('--strict', action='store_true', help='treat open warnings as errors')
    ap.add_argument('--show-accepted', action='store_true', help='also list warnings accepted in docs/accepted-warnings.csv')
    a = ap.parse_args()
    R = Report()
    today = datetime.date.today().year
    T = {}

    # ---------- V1: files, headers, required cells ----------
    for f, cols in SPEC.items():
        path = os.path.join(a.repo, f)
        if not os.path.exists(path):
            R.err('V1', f'{f}: file missing'); T[f] = []; continue
        with open(path, encoding='utf-8', newline='') as fh:
            raw = fh.read()
        if raw.startswith('﻿'):
            R.err('V1', f'{f}: has a BOM (must be UTF-8 without BOM)')
        if '\r\n' in raw:
            R.err('V1', f'{f}: CRLF line endings (must be LF)')
        rows = list(csv.DictReader(raw.lstrip('﻿').splitlines()))
        header = next(csv.reader([raw.lstrip('﻿').splitlines()[0]])) if raw.strip() else []
        want = [c for c, _ in cols]
        if header != want:
            R.err('V1', f'{f}: header {header} != expected {want}')
        for i, r in enumerate(rows, start=2):
            for c, req in cols:
                v = r.get(c) or ''
                if v != v.strip() or '  ' in v:
                    R.err('V1', f'{f}:{i} {c}: stray whitespace')
                if req and not v.strip():
                    R.err('V1', f'{f}:{i} {c}: required value missing')
            if None in r:
                R.err('V1', f'{f}:{i}: more cells than header columns')
        T[f] = rows
    D = lambda n: T[f'data/{n}.csv']
    Vv = lambda n: T[f'vocab/{n}.csv']

    # ---------- V2: keys and ID formats ----------
    def unique(f, keyf, label):
        seen = {}
        for i, r in enumerate(T[f], start=2):
            k = keyf(r)
            if k in seen:
                R.err('V2', f'{f}:{i} duplicate {label} {k} (also row {seen[k]})')
            seen[k] = i
    unique('data/polities.csv', lambda r: r['polity_id'], 'polity_id')
    unique('data/spans.csv', lambda r: (r['polity_id'], r['span_no']), 'span')
    unique('data/phases.csv', lambda r: r['phase_id'], 'phase_id')
    unique('data/rulers.csv', lambda r: r['ruler_id'], 'ruler_id')
    unique('data/measures.csv', lambda r: r['scope_id'], 'scope_id')
    unique('data/ratings.csv', lambda r: r['scope_id'], 'scope_id')
    unique('data/lineages.csv', lambda r: r['lineage_id'], 'lineage_id')
    unique('data/unions.csv', lambda r: r['union_id'], 'union_id')
    unique('data/union_members.csv', lambda r: (r['union_id'], r['polity_id'], r['start']), 'union member')
    unique('data/sources.csv', lambda r: r['source_id'], 'source_id')
    unique('data/retired_ids.csv', lambda r: r['id'], 'id')
    unique('data/administrations.csv', lambda r: r['admin_id'], 'admin_id')
    unique('data/events.csv', lambda r: r['event_id'], 'event_id')
    unique('data/event_polities.csv', lambda r: (r['event_id'], r['polity_id']), 'event link')
    unique('data/flags.csv', lambda r: (r['polity_id'], r['start']), 'flag row')
    unique('data/media.csv', lambda r: r['commons_file'], 'commons_file')
    unique('data/exclusions.csv', lambda r: r['exclusion_id'], 'exclusion_id')                       # v1.10
    unique('data/crosswalk_cliopatria.csv', lambda r: (r['polity_id'], r['cliopatria_name']), 'crosswalk row')
    unique('data/polity_attributes.csv', lambda r: (r['polity_id'], r['attribute'], r['value_id'], r['role'], r['start'], r.get('scope', '')), 'attribute row')
    unique('data/polity_names.csv', lambda r: (r['polity_id'], r['name_type'], r['name_en'], r['name_zh'], r['start']), 'name row')
    unique('data/relations.csv', lambda r: (r['from_id'], r['to_id'], r['type'], r['start']), 'relation')
    unique('vocab/enums.csv', lambda r: (r['field'], r['value']), 'enum value')
    vocab_ids = {}
    for vf, (prefix, _) in VOCAB.items():
        unique(f'vocab/{vf}.csv', lambda r: r['id'], 'id')
        for i, t in enumerate(Vv(vf), start=2):
            ok = RE_ID['iso3'].match(t['id']) if vf == 'countries' else (t['id'].startswith(prefix) and SLUG.match(t['id']))
            if not ok:
                R.err('V2', f'vocab/{vf}.csv:{i} bad id {t["id"]!r}')
        vocab_ids[vf] = {t['id'] for t in Vv(vf)}
        for i, t in enumerate(Vv(vf), start=2):         # external identifiers (v1.6)
            for col in ('wikidata', 'iso639_3', 'glottocode'):
                if t.get(col) and not RE_ID[col].match(t[col]):
                    R.err('V2', f'vocab/{vf}.csv:{i} bad {col} {t[col]!r}')
    for f, col, kind in (('data/polities.csv', 'polity_id', 'polity'), ('data/phases.csv', 'phase_id', 'phase'),
                         ('data/rulers.csv', 'ruler_id', 'ruler'), ('data/lineages.csv', 'lineage_id', 'lineage'),
                         ('data/unions.csv', 'union_id', 'union'), ('data/administrations.csv', 'admin_id', 'admin'),
                         ('data/events.csv', 'event_id', 'event'), ('data/exclusions.csv', 'exclusion_id', 'exclusion')):
        for i, r in enumerate(T[f], start=2):
            if r[col] and not RE_ID[kind].match(r[col]):
                R.err('V2', f'{f}:{i} bad {col} {r[col]!r}')

    pol = {r['polity_id']: r for r in D('polities')}
    phase_by_id = {r['phase_id']: r for r in D('phases')}
    sources = {r['source_id'] for r in D('sources')}
    lineages = {r['lineage_id'] for r in D('lineages')}
    unions = {r['union_id'] for r in D('unions')}

    # ---------- V3: foreign keys ----------
    def fk(f, i, col, val, pool, what):
        if val and val not in pool:
            R.err('V3', f'{f}:{i} {col} {val!r} not found in {what}')
    for i, r in enumerate(D('polities'), start=2):
        f = 'data/polities.csv'
        fk(f, i, 'region_id', r['region_id'], vocab_ids['regions'], 'regions')
        fk(f, i, 'lineage_id', r['lineage_id'], lineages, 'lineages')
        for c in r['present_day_codes'].split(';') if r['present_day_codes'] else []:
            fk(f, i, 'present_day_codes', c, vocab_ids['countries'], 'countries')
    for n in ('spans', 'polity_attributes', 'polity_names', 'phases', 'rulers', 'event_polities', 'flags', 'crosswalk_cliopatria'):
        for i, r in enumerate(D(n), start=2):
            fk(f'data/{n}.csv', i, 'polity_id', r['polity_id'], pol, 'polities')
    for i, r in enumerate(D('relations'), start=2):
        fk('data/relations.csv', i, 'from_id', r['from_id'], pol, 'polities')
        fk('data/relations.csv', i, 'to_id', r['to_id'], pol, 'polities')
        if r['from_id'] == r['to_id']:
            R.err('V3', f'data/relations.csv:{i} from_id = to_id')
    for i, r in enumerate(D('polity_attributes'), start=2):
        if r['attribute'] in ATTR_VOCAB:
            fk('data/polity_attributes.csv', i, 'value_id', r['value_id'], vocab_ids[ATTR_VOCAB[r['attribute']]], ATTR_VOCAB[r['attribute']])
    for i, r in enumerate(D('rulers'), start=2):
        fk('data/rulers.csv', i, 'title_id', r['title_id'], vocab_ids['titles'], 'titles')
    for n in ('measures', 'ratings'):
        for i, r in enumerate(D(n), start=2):
            if r['scope_id'] not in pol and r['scope_id'] not in phase_by_id:
                R.err('V3', f'data/{n}.csv:{i} scope_id {r["scope_id"]!r} is neither a polity nor a phase')
    for i, r in enumerate(D('phases'), start=2):
        if not r['phase_id'].startswith(r['polity_id'] + '-'):
            R.err('V3', f'data/phases.csv:{i} phase_id {r["phase_id"]} does not belong to {r["polity_id"]}')
    for i, r in enumerate(Vv('places'), start=2):
        fk('vocab/places.csv', i, 'country', r['country'], vocab_ids['countries'], 'countries')
    events = {r['event_id']: r for r in D('events')}                                   # v1.8 (S77)
    for i, r in enumerate(D('events'), start=2):
        fk('data/events.csv', i, 'type', r['type'], vocab_ids['event_types'], 'event_types')
        fk('data/events.csv', i, 'place_id', r['place_id'], vocab_ids['places'], 'places')
    for i, r in enumerate(D('event_polities'), start=2):
        fk('data/event_polities.csv', i, 'event_id', r['event_id'], events, 'events')
    for vf in VOCAB:
        parents = {t['id']: t['parent'] for t in Vv(vf)}
        for i, t in enumerate(Vv(vf), start=2):
            fk(f'vocab/{vf}.csv', i, 'parent', t['parent'], parents, vf)
            seen, cur = set(), t['id']
            while cur and cur in parents:
                if cur in seen:
                    R.err('V3', f'vocab/{vf}.csv:{i} parent cycle at {t["id"]}'); break
                seen.add(cur); cur = parents[cur]
    for f, cols in SPEC.items():
        for col in [c for c, _ in cols if c == 'source' or c.endswith('_source')]:      # v1.7: per-value sources in measures
            for i, r in enumerate(T[f], start=2):
                for s in r[col].split(';') if r[col] else []:
                    fk(f, i, col, s, sources, 'sources')
    for i, r in enumerate(D('retired_ids'), start=2):
        fk('data/retired_ids.csv', i, 'replaced_by', r['replaced_by'], set(pol) | lineages | unions | {r['event_id'] for r in D('events')}
           | {x['exclusion_id'] for x in D('exclusions')}, 'polities/lineages/unions/events/exclusions')     # v1.35 (S552): a removed polity -> its exclusion row

    # ---------- V4: enum values ----------
    enums_csv = {(r['field'], r['value']) for r in Vv('enums')}
    def en(f, i, col, val, kind, label_field=None):
        if val and val not in ENUM[kind]:
            R.err('V4', f'{f}:{i} {col} {val!r} not in {sorted(ENUM[kind])}')
        elif val and label_field and (label_field, val) not in enums_csv:
            R.err('V4', f'{f}:{i} {col} {val!r} has no bilingual label in vocab/enums.csv ({label_field})')
    for f, cols in SPEC.items():
        names = dict(cols)
        for i, r in enumerate(T[f], start=2):
            for c in ('start_precision', 'end_precision'):
                if c in names and not (f == 'data/rulers.csv' and r[c] in ('unknown', 'floruit')):   # v1.12 (S87): rulers only
                    en(f, i, c, r[c], 'precision', 'precision')
                elif c in names and r[c] == 'unknown' and r[c.split('_')[0]]:
                    R.err('V4', f'{f}:{i} {c} unknown but {c.split("_")[0]} is set (A.2 v1.35)')
                elif c in names and r[c] == 'floruit' and not r[c.split('_')[0]]:
                    R.err('V4', f'{f}:{i} {c} floruit needs a year (A.2 v1.35)')
            for c in [c for c in names if c == 'certainty' or c.endswith('_certainty')]:
                en(f, i, c, r[c], 'certainty', 'certainty')
    for i, r in enumerate(D('polities'), start=2): en('data/polities.csv', i, 'evidence_tier', r['evidence_tier'], 'evidence_tier', 'evidence_tier')
    for i, r in enumerate(D('polity_names'), start=2): en('data/polity_names.csv', i, 'name_type', r['name_type'], 'name_type', 'name_type')
    for i, r in enumerate(D('relations'), start=2): en('data/relations.csv', i, 'type', r['type'], 'relation_type', 'relation_type')
    for i, r in enumerate(D('rulers'), start=2):
        en('data/rulers.csv', i, 'role', r['role'], 'ruler_role', 'ruler_role')
        en('data/rulers.csv', i, 'is_acting', r['is_acting'], 'bool')
    for i, r in enumerate(D('polity_attributes'), start=2):
        f = 'data/polity_attributes.csv'
        en(f, i, 'attribute', r['attribute'], 'attribute', 'attribute')
        en(f, i, 'is_primary', r['is_primary'], 'bool')
        if r['attribute'] in ATTR_ROLES and r['role'] not in ATTR_ROLES[r['attribute']]:
            R.err('V4', f'{f}:{i} role {r["role"]!r} not allowed for {r["attribute"]}')
        if (r['share_pct'] or r['share_year']) and r['role'] not in BANDS:
            R.err('V4', f'{f}:{i} share_pct/share_year only on prevalence rows (role is {r["role"]!r})')
        elif r['role'] and ('attribute_role', r['role']) not in enums_csv:
            R.err('V4', f'{f}:{i} role {r["role"]!r} has no bilingual label in vocab/enums.csv')
        if r.get('scope'):                                 # v1.34 (S545): only prevalence rows of the three population axes
            en(f, i, 'scope', r['scope'], 'attribute_scope', 'attribute_scope')
            if r['attribute'] not in SCOPED_ATTRS or r['role'] not in BANDS:
                R.err('V4', f'{f}:{i} scope {r["scope"]!r} only on prevalence rows of ethnic group, language and religion')
            if r['is_primary'] == 'true':
                R.err('V8', f'{f}:{i} {r["polity_id"]} {r["attribute"]}: an empire row is never the primary row (standards §7.5)')
    for i, r in enumerate(D('ratings'), start=2):
        en('data/ratings.csv', i, 'method', r['method'], 'rating_method', 'rating_method')
    for i, r in enumerate(D('measures'), start=2):                       # v1.7
        for c in ('area_method', 'population_method'):
            en('data/measures.csv', i, c, r[c], 'measure_method', 'measure_method')
    for i, r in enumerate(D('administrations'), start=2):
        en('data/administrations.csv', i, 'type', r['type'], 'admin_type', 'admin_type')
    for i, r in enumerate(D('event_polities'), start=2):                 # v1.8
        en('data/event_polities.csv', i, 'role', r['role'], 'event_role', 'event_role')
        en('data/event_polities.csv', i, 'marks', r['marks'], 'event_marks', 'event_marks')
    for i, r in enumerate(D('flags'), start=2):                          # v1.9
        en('data/flags.csv', i, 'evidence', r['evidence'], 'flag_evidence', 'flag_evidence')
        en('data/flags.csv', i, 'is_primary', r['is_primary'], 'bool')
    for i, r in enumerate(D('media'), start=2):
        en('data/media.csv', i, 'licence', r['licence'], 'licence', 'licence')
        en('data/media.csv', i, 'attribution_required', r['attribution_required'], 'bool')
    for i, r in enumerate(D('exclusions'), start=2):                     # v1.10
        en('data/exclusions.csv', i, 'outcome', r['outcome'], 'exclusion_outcome', 'exclusion_outcome')
    for i, r in enumerate(D('crosswalk_cliopatria'), start=2):
        en('data/crosswalk_cliopatria.csv', i, 'relation', r['relation'], 'crosswalk_relation', 'crosswalk_relation')
        en('data/crosswalk_cliopatria.csv', i, 'draw', r['draw'], 'crosswalk_draw', 'crosswalk_draw')
    for vf, levels in VOCAB_LEVELS.items():                 # v1.6: vocabulary levels, parent above child
        lv = {t['id']: t['level'] for t in Vv(vf)}
        for i, t in enumerate(Vv(vf), start=2):
            if t['level'] and t['level'] not in levels:
                R.err('V4', f'vocab/{vf}.csv:{i} level {t["level"]!r} not in {levels}')
            elif t['level'] and ('vocab_level', t['level']) not in enums_csv:
                R.err('V4', f'vocab/{vf}.csv:{i} level {t["level"]!r} has no bilingual label in vocab/enums.csv')
            pl = lv.get(t['parent'], '')
            if t['level'] in levels and pl in levels and levels.index(pl) > levels.index(t['level']):   # same level may nest
                R.warn('V4', f'vocab/{vf}.csv:{i} {t["id"]} ({t["level"]}) has parent {t["parent"]} at level {pl}')
    for i, r in enumerate(D('ratings'), start=2):        # S73: moved out of the vocabulary loop (it checked only one row)
        for d in DIMS:
            if r[d] and r[d] not in GRADES:
                R.err('V4', f'data/ratings.csv:{i} {d} {r[d]!r} is not a grade S–D')
    for i, t in enumerate(Vv('titles'), start=2): en('vocab/titles.csv', i, 'gender', t['gender'], 'gender', 'gender')
    for i, t in enumerate(Vv('countries'), start=2):
        en('vocab/countries.csv', i, 'is_current', t['is_current'], 'bool')
        en('vocab/countries.csv', i, 'continent', t['continent'], 'continent', 'continent')          # v1.26 (S521)
    for i, r in enumerate(D('polities'), start=2):                                                    # v1.26 (S521): a note has a place
        en('data/polities.csv', i, 'note_place', r['note_place'], 'note_place', 'note_place')
        if bool(r['note_en'] or r['note_zh']) != bool(r['note_place']):
            R.err('V4', f"data/polities.csv:{i} {r['polity_id']} note_place must be set exactly when the polity has a note")
    for i, t in enumerate(Vv('government_types'), start=2):
        for ro in t['roles'].split(';'):
            if ro not in ENUM['ruler_role']:
                R.err('V4', f'vocab/government_types.csv:{i} unknown role {ro!r}')
    title_gender = {t['id']: t['gender'] for t in Vv('titles')}
    for i, r in enumerate(D('rulers'), start=2):
        if r['role'] in ('head_of_state', 'head_of_government', 'party_leader', 'governor_general') and title_gender.get(r['title_id']) not in ('n', None):
            R.warn('V4', f'data/rulers.csv:{i} {r["ruler_id"]}: gendered title {r["title_id"]} for role {r["role"]} (A.4)')

    # ---------- V5: years ----------
    def yr(f, i, col, v):
        if v == '':
            return None
        if not re.fullmatch(r'-?\d+', v):
            R.err('V5', f'{f}:{i} {col} {v!r} is not an integer year'); return None
        y = int(v)
        if y == 0:
            R.err('V5', f'{f}:{i} {col} is 0 (no year 0)')
        if y > today:
            R.err('V5', f'{f}:{i} {col} {y} is in the future')
        return y
    for f, cols in SPEC.items():
        names = dict(cols)
        if 'start' in names and 'end' in names:
            for i, r in enumerate(T[f], start=2):
                s, e = yr(f, i, 'start', r['start']), yr(f, i, 'end', r['end'])
                if s is not None and e is not None and s > e:
                    R.err('V5', f'{f}:{i} start {s} > end {e}')
        for c in ('area_year', 'population_year'):
            if c in names:
                for i, r in enumerate(T[f], start=2):
                    yr(f, i, c, r[c])
    for i, r in enumerate(D('rulers'), start=2):
        if not r['start'] and not r['end']:
            R.err('V5', f'data/rulers.csv:{i} both start and end missing (A.2)')
    for i, r in enumerate(D('measures'), start=2):
        for c in ('area_kkm2', 'population_m'):
            if r[c] and not re.fullmatch(r'\d+(\.\d+)?', r[c]):
                R.err('V5', f'data/measures.csv:{i} {c} {r[c]!r} is not a non-negative number')

    # spans per polity
    spans = collections.defaultdict(list)
    for r in D('spans'):
        try:
            spans[r['polity_id']].append((int(r['span_no']), int(r['start']), int(r['end']) if r['end'] else None, r))
        except ValueError:
            pass
    open_end = lambda e: today if e is None else e

    # ---------- V6: spans ----------
    for pid in pol:
        sp = sorted(spans.get(pid, []))
        if not sp:
            R.err('V6', f'{pid}: no span'); continue
        if [x[0] for x in sp] != list(range(1, len(sp) + 1)):
            R.err('V6', f'{pid}: span_no not 1..n')
        for (n1, s1, e1, _), (n2, s2, e2, r2) in zip(sp, sp[1:]):
            if e1 is None:
                R.err('V6', f'{pid}: span {n1} is open-ended but is not the last span')
            elif s2 <= e1:
                R.err('V6', f'{pid}: span {n2} starts before span {n1} ends')
            elif era_years(e1, s2) - 2 > 25 and 'dependency gap' not in r2['note_en']:   # §3.3a dependency gaps (v1.7)
                R.err('V6', f'{pid}: gap of {era_years(e1, s2) - 2} years between spans {n1} and {n2} (> 25, §3.3)')
            if e1 is not None and s2 > e1 and not (r2['note_en'].startswith(('After a gap (', 'After a dependency gap ('))
                                                   and r2['note_zh'].startswith(('经中断（', '经依附中断（'))):   # v1.13 gap explanations
                R.warn('V6', f'{pid}: span {n2} note does not open with the gap and its cause ("After a gap (A–B: cause), …" / "经中断（A—B年：原因）后，…"; §3.3a v1.13)')

    # ---------- V7: phases tile spans ----------
    phases = collections.defaultdict(list)
    for r in D('phases'):
        try:
            phases[r['polity_id']].append((int(r['start']), int(r['end']) if r['end'] else None, r['phase_id']))
        except ValueError:
            pass
    nxt = lambda y: 1 if y == -1 else y + 1
    for pid in pol:
        sp = sorted(spans.get(pid, []))
        ph = sorted(phases.get(pid, []), key=lambda x: (x[0], open_end(x[1])))
        if not ph:
            R.err('V7', f'{pid}: no phases'); continue
        if not sp:
            continue
        # walk spans and phases together
        k = 0
        for n, s, e, _ in sp:
            cursor, prev_end = s, None
            while k < len(ph) and ph[k][0] <= open_end(e):
                ps, pe, phid = ph[k]
                if ps != cursor and not (prev_end is not None and ps == prev_end):   # v1.6: shared boundary year (S70 D14)
                    R.err('V7', f'{phid}: starts {ps}, expected {cursor} (gap or overlap)')
                if pe is None and e is not None:
                    R.err('V7', f'{phid}: open-ended but span {n} ends {e}')
                if pe is not None and pe > open_end(e):
                    R.err('V7', f'{phid}: ends {pe}, after span {n} ends {e}')
                cursor = nxt(pe) if pe is not None else None
                prev_end = pe
                k += 1
                if cursor is None:
                    break
            if e is None:
                if cursor is not None:
                    R.err('V7', f'{pid}: last phase must be open-ended like its span')
            elif cursor != nxt(e):
                R.err('V7', f'{pid}: phases do not reach the end of span {n} ({e})')
        for ps, pe, phid in ph[k:]:
            R.err('V7', f'{phid}: outside every span')

    # ---------- V8: one primary per (polity, attribute) ----------
    prim = collections.defaultdict(int); present = set()
    for r in D('polity_attributes'):
        present.add((r['polity_id'], r['attribute']))
        prim[(r['polity_id'], r['attribute'])] += r['is_primary'] == 'true'
    for k in present:
        if prim[k] != 1:
            R.err('V8', f'{k[0]} {k[1]}: {prim[k]} primary rows (need exactly 1)')

    # ---------- V9: unique labels ----------
    for lang, fmt in (('en', '{} ({})'), ('zh', '{}（{}）')):
        seen = {}
        for r in D('polities'):
            lab = fmt.format(r['name_' + lang], r['qualifier_' + lang]) if r['qualifier_' + lang] else r['name_' + lang]
            if lab in seen:
                R.err('V9', f'{lang} label {lab!r} used by {seen[lab]} and {r["polity_id"]}')
            seen[lab] = r['polity_id']

    # ---------- V10: dates inside spans ----------
    def inside(pid, s, e):
        sp = spans.get(pid)
        if not sp:
            return 'whole'
        s = s if s is not None else sp[0][1]
        e = open_end(e)
        rng = [(a_, open_end(b_)) for _, a_, b_, _ in sp]
        if any(a_ <= s and e <= b_ for a_, b_ in rng):
            return 'inside'
        if any(not (e < a_ or s > b_) for a_, b_ in rng):
            return 'partly'
        return 'outside'
    for n, idc in (('rulers', 'ruler_id'), ('polity_attributes', None), ('polity_names', None)):
        for i, r in enumerate(D(n), start=2):
            if not r['start'] and not r['end']:
                continue
            try:
                s = int(r['start']) if r['start'] else None
                e = int(r['end']) if r['end'] else None
            except ValueError:
                continue
            if n == 'rulers' and e is None and r.get('end_precision') == 'unknown':     # v1.12 (S87): end not known, not present
                e = s
            if n == 'rulers' and s is None and r.get('start_precision') == 'unknown':
                s = e
            where = inside(r['polity_id'], s, e)
            if where in ('partly', 'outside'):
                R.warn('V10', f'data/{n}.csv:{i} {r.get(idc) or r["polity_id"]} {r["start"]}–{r["end"] or "present"} {where} the spans of {r["polity_id"]}')
            if n == 'rulers' and e is None and r['end'] == '' and r.get('end_precision') != 'unknown' and spans.get(r['polity_id']) and sorted(spans[r['polity_id']])[-1][2] is not None:
                R.err('V5', f'data/rulers.csv:{i} {r["ruler_id"]}: open end (present) but polity {r["polity_id"]} has ended')
    for i, r in enumerate(D('relations'), start=2):
        if r['start']:
            for side in ('from_id', 'to_id'):
                if r[side] in pol and inside(r[side], int(r['start']), int(r['end']) if r['end'] else int(r['start'])) == 'outside':
                    R.warn('V10', f'data/relations.csv:{i} {r["type"]} {r["start"]}–{r["end"]} outside the spans of {r[side]}')

    # ---------- V11: retired IDs ----------
    retired = {r['id'] for r in D('retired_ids')}
    for f, cols in SPEC.items():
        if not f.startswith('data/') or f == 'data/retired_ids.csv':
            continue
        for i, r in enumerate(T[f], start=2):
            for c in ('polity_id', 'from_id', 'to_id', 'scope_id', 'lineage_id', 'union_id', 'event_id'):
                if c in r and (r[c] in retired or r[c][:6] in retired):
                    R.err('V11', f'{f}:{i} uses retired ID {r[c]}')

    # ---------- V12: unused vocabulary ----------
    used = collections.defaultdict(set)
    for r in D('polities'):
        used['regions'].add(r['region_id'])
        used['countries'] |= set(r['present_day_codes'].split(';'))
    for r in D('polity_attributes'):
        used[ATTR_VOCAB.get(r['attribute'], '')].add(r['value_id'])
    for r in D('rulers'):
        used['titles'].add(r['title_id'])
    for t in Vv('places'):
        used['countries'].add(t['country'])
    for r in D('administrations'):                          # v1.16 (S384 C11 D1): codes of non-polity territories count
        used['countries'] |= set(r['present_day_codes'].split(';'))
    for r in D('events'):                                   # v1.8: places of battles, treaties, councils
        used['places'].add(r['place_id'])
    for vf in VOCAB:
        if vf in ('government_types', 'ideologies', 'event_types'):
            continue        # seeded before use (Appendix B; S71; S77)
        parents = {t['parent'] for t in Vv(vf)}
        for t in Vv(vf):
            if t['id'] not in used[vf] and t['id'] not in parents:
                R.warn('V12', f'vocab/{vf}.csv: {t["id"]} is not used')

    # ---------- V13: AI-assisted ratings need a prompt version ----------
    for i, r in enumerate(D('ratings'), start=2):
        if r['method'] == 'ai_assisted' and not r['prompt_version']:
            R.err('V13', f'data/ratings.csv:{i} ai_assisted rating without prompt_version')

    # ---------- V14: missing Chinese ----------
    EXEMPT = {('data/phases.csv', 'name'), ('data/phases.csv', 'note'),   # until Stage 3
              ('data/polities.csv', 'qualifier')}                          # a qualifier may exist in one language only
    for f, cols in SPEC.items():
        names = [c for c, _ in cols]
        pairs = [c[:-3] for c in names if c.endswith('_en') and c[:-3] + '_zh' in names]
        for base in pairs:
            if (f, base) in EXEMPT:
                continue
            for i, r in enumerate(T[f], start=2):
                if r[base + '_en'] and not r[base + '_zh']:
                    R.warn('V14', f'{f}:{i} {base}_zh missing')

    # ---------- V15 / V16: quantitative grades ----------
    meas = {r['scope_id']: r for r in D('measures')}
    def age_at(pid, end_year):
        tot = 0
        for _, s, e, _ in sorted(spans.get(pid, [])):
            e = open_end(e)
            if s > end_year:
                break
            tot += era_years(s, min(e, end_year)) - 1    # durations: end - start (legacy convention, era-corrected)
        return tot
    span_prec = {}
    for pid, sp in spans.items():
        sp = sorted(sp)
        span_prec[pid] = (sp[0][3]['start_precision'], sp[-1][3]['end_precision'])
    for i, r in enumerate(D('ratings'), start=2):
        sid = r['scope_id']
        if sid in pol:
            pid, end_year = sid, open_end(sorted(spans.get(sid, [(0, 0, 0, {})]))[-1][2]) if spans.get(sid) else None
        elif sid in phase_by_id:
            ph = phase_by_id[sid]; pid = ph['polity_id']
            end_year = open_end(int(ph['end'])) if ph['end'] else (open_end(sorted(spans[pid])[-1][2]) if spans.get(pid) else None)
        else:
            continue
        if end_year is None or not spans.get(pid):
            continue
        age = age_at(pid, end_year)
        g = grade(age, DUR_T)
        if r['dur'] in GRADES and r['dur'] != g:
            R.err('V15', f'data/ratings.csv:{i} {sid}: dur {r["dur"]} but age {age} years → {g}')
        # V16 borderline
        ps, pe = span_prec.get(pid, ('', ''))
        w = WINDOW.get(ps or '', 0) + (WINDOW.get(pe or '', 0) if sid in pol else 0)
        if w and {grade(age - w, DUR_T), grade(age + w, DUR_T)} != {g}:
            R.warn('V16', f'{sid}: duration {age} ± {w} years could change the grade ({grade(age - w, DUR_T)}–{grade(age + w, DUR_T)}); review by hand')
        m = meas.get(sid)
        if m:
            if m['area_kkm2'] and r['area'] in GRADES and area_grade(m['area_kkm2']) != r['area']:
                R.err('V15', f'data/ratings.csv:{i} {sid}: area {r["area"]} but {m["area_kkm2"]} thousand km² → {area_grade(m["area_kkm2"])} (graded to the whole thousand km², v1.38)')
            if m['population_m'] and r['pop'] in GRADES and grade(float(m['population_m']) * 1e6, POP_T) != r['pop']:
                R.err('V15', f'data/ratings.csv:{i} {sid}: pop {r["pop"]} but {m["population_m"]} million → {grade(float(m["population_m"]) * 1e6, POP_T)}')

    # ---------- V17: provenance of Stage 2+ changes ----------
    FACT_OPS = {'set_span', 'verify_span', 'add_span', 'add_gap', 'absorb_phase', 'remove_polity', 'merge', 'split', 'set_polity', 'add_polity', 'add_ruler', 'move_ruler', 'set_ruler', 'add_administration',
                'verify_ruler', 'delete_ruler', 'add_name', 'add_relation', 'add_lineage', 'add_term',
                'add_event', 'set_event', 'link_event',                   # v1.8 (S77)
                'add_flag', 'set_flag',                                   # v1.9 (S79)
                'add_exclusion', 'set_exclusion'}                         # v1.10 (S82)  # rename_ruler with a source is logged but not required to have one
    for logp in changelog.parts(a.repo):                         # the log in parts from S449 (schema v1.22)
        rel = os.path.relpath(logp, a.repo).replace(os.sep, '/')
        with open(logp, encoding='utf-8', newline='') as fh:
            for i, r in enumerate(csv.DictReader(fh), start=2):
                if r.get('op') in FACT_OPS and not r.get('source'):
                    R.err('V17', f'{rel}:{i} {r["op"]} {r["ids"]} has no source (standards §10)')
        mb = os.path.getsize(logp) / 1e6
        if mb > changelog.LIMIT_MB:                              # V51 (S449 D3): GitHub refuses files over 100 MB
            R.warn('V51', f'{rel} is {mb:.1f} MB (over {changelog.LIMIT_MB} MB): start a new live part with changelog.new_part()')
    src_keys = {r['source_id'] for r in D('sources')}
    for f in ('spans', 'rulers', 'polity_names', 'relations', 'polity_attributes', 'measures', 'administrations', 'events', 'flags', 'exclusions'):
        for i, r in enumerate(D(f), start=2):
            for col in ('source', 'area_source', 'population_source'):
                for k in r.get(col, '').split(';') if r.get(col) else []:
                    if k not in src_keys:
                        R.err('V17', f'data/{f}.csv:{i} {col} {k!r} not in data/sources.csv')
    for i, r in enumerate(D('spans'), start=2):
        if (r['start_precision'] or r['end_precision'] or r['certainty']) and not r['source']:
            R.warn('V17', f'data/spans.csv:{i} {r["polity_id"]} precision/certainty set without a source')

    # ---------- V18: relations and lineages ----------
    seen_rel = {}
    first_start = {pid: sorted(sp)[0][1] for pid, sp in spans.items() if sp}
    for i, r in enumerate(D('relations'), start=2):
        k = (r['from_id'], r['to_id'], r['type'], r['start'])
        if k in seen_rel:
            R.err('V18', f'data/relations.csv:{i} duplicate of row {seen_rel[k]}')
        seen_rel.setdefault(k, i)
        if r['type'] in ('succeeded_by', 'restoration_of') and r['from_id'] in first_start and r['to_id'] in first_start:
            a_, b_ = (r['from_id'], r['to_id']) if r['type'] == 'succeeded_by' else (r['to_id'], r['from_id'])
            if first_start[b_] < first_start[a_]:
                R.err('V18', f'data/relations.csv:{i} {r["type"]}: {b_} starts before {a_}')
        if (r['to_id'], r['from_id'], r['type'], r['start']) in seen_rel and r['type'] in ('succeeded_by', 'restoration_of'):
            R.err('V18', f'data/relations.csv:{i} {r["type"]} recorded in both directions')
    members = collections.Counter(r['lineage_id'] for r in D('polities') if r['lineage_id'])
    for r in D('lineages'):
        if members[r['lineage_id']] < 2:
            R.warn('V18', f'lineage {r["lineage_id"]} {r["name_en"]} has {members[r["lineage_id"]]} member(s)')

    # ---------- V19: retired IDs ----------
    for i, r in enumerate(D('retired_ids'), start=2):
        if r['id'] in pol or r['id'] in lineages or r['id'] in unions or r['id'] in events:
            R.err('V19', f'data/retired_ids.csv:{i} {r["id"]} is retired but still exists')
        if r['replaced_by'] in retired:
            R.err('V19', f'data/retired_ids.csv:{i} {r["id"]} -> {r["replaced_by"]}, which is itself retired')
        if not r['session']:
            R.warn('V19', f'data/retired_ids.csv:{i} {r["id"]} has no session')
        if re.fullmatch(r'P\d{5}', r['id']) and not r['replaced_by']:           # v1.35 (S552): Not included lists it by region
            R.warn('V19', f'data/retired_ids.csv:{i} {r["id"]}: a removed polity is recorded in exclusions.csv and its retired ID points there (replaced_by)')
        if r['replaced_by'].startswith('X') and not r['id'].startswith('P'):
            R.err('V19', f'data/retired_ids.csv:{i} {r["id"]} -> {r["replaced_by"]}: only a removed polity may point at an exclusion')

    # ---------- V20: ruler names without brackets ----------
    for i, r in enumerate(D('rulers'), start=2):
        for c in ('name_en', 'name_zh', 'alt_name_en', 'alt_name_zh'):
            v = r.get(c, '')
            if c == 'alt_name_zh' and re.fullmatch(r'[^()（）\[\]]+（[^()（）\[\]]+）', v):
                continue        # temple name（era name）, e.g. 明成祖（永乐） (schema v1.4, S18)
            if re.search(r'[()（）\[\]]', v):
                R.err('V20', f'data/rulers.csv:{i} {r["ruler_id"]} {c} contains brackets; use alt_name_* or note_* (schema v1.3)')
        if r.get('alt_name_en') and not r.get('alt_name_zh'):
            R.warn('V14', f'data/rulers.csv:{i} alt_name_zh missing')

    # ---------- V21: personal unions (schema v1.5, standards v1.15) ----------
    um = collections.defaultdict(list)
    for i, r in enumerate(D('union_members'), start=2):
        f = 'data/union_members.csv'
        fk(f, i, 'union_id', r['union_id'], unions, 'unions')
        fk(f, i, 'polity_id', r['polity_id'], pol, 'polities')
        for k in (r['source'].split(';') if r['source'] else []):
            if k not in sources:
                R.err('V21', f'{f}:{i} source {k!r} not in data/sources.csv')
        try:
            s_, e_ = int(r['start']), (int(r['end']) if r['end'] else None)
        except ValueError:
            R.err('V21', f'{f}:{i} start/end not integers'); continue
        if s_ == 0 or e_ == 0 or (e_ is not None and e_ < s_):
            R.err('V21', f'{f}:{i} bad range {r["start"]}–{r["end"]}')
            continue
        where = inside(r['polity_id'], s_, e_)
        if r['polity_id'] in pol and where != 'inside':
            R.err('V21', f'{f}:{i} {r["union_id"]} {r["polity_id"]} {r["start"]}–{r["end"] or "present"} is {where} its spans')
        um[r['union_id']].append((r['polity_id'], s_, open_end(e_), i))
    for r in D('unions'):
        ms = um.get(r['union_id'], [])
        if len({m[0] for m in ms}) < 2:
            R.err('V21', f'union {r["union_id"]} {r["name_en"]} has fewer than 2 member polities')
        for pid, s_, e_, i in ms:
            if not any(q != pid and not (e_ < s2 or s_ > e2) for q, s2, e2, _ in ms):
                R.err('V21', f'data/union_members.csv:{i} {r["union_id"]} {pid} overlaps no other member')

    # ---------- V22: justifications for rubric v2 ratings (rubric v2.0, standards v1.27 §9) ----------
    def rubric_major(v):
        try:
            return int(float(v))
        except ValueError:
            return 0
    QUAL = ('econ', 'mil', 'cult', 'tech', 'gov', 'soc')
    for i, r in enumerate(D('ratings'), start=2):
        if r['method'] == 'legacy' or rubric_major(r['rubric_version']) < 2:
            continue
        missing = [f'{d}_why_{l}' for d in QUAL for l in ('en', 'zh') if not r.get(f'{d}_why_{l}', '').strip()]
        if missing:
            R.warn('V22', f'data/ratings.csv:{i} {r["scope_id"]}: missing justification(s) {", ".join(missing)} (rubric v2.0 G7)')

    # ---------- V23: prevalence bands (v1.6, S70 D2–D3) ----------
    span_rng = {pid: (min(s for _, s, _, _ in v), max(open_end(e) for _, _, e, _ in v)) for pid, v in spans.items()}
    def rng(r):
        lo, hi = span_rng.get(r['polity_id'], (0, today))
        try:
            return (int(r['start']) if r['start'] else lo, int(r['end']) if r['end'] else hi)
        except ValueError:
            return None
    groups = collections.defaultdict(list)
    for i, r in enumerate(D('polity_attributes'), start=2):
        groups[(r['polity_id'], r['attribute'])].append((i, r))
    # v1.34 (S545): years in which a polity administered colonies (COLONIAL_TYPES; a condominium counts to the power listed first)
    colonial = collections.defaultdict(set)
    for ad in D('administrations'):
        if ad['type'] not in COLONIAL_TYPES or not ad['admin_polity_ids']:
            continue
        ids = [x for x in ad['admin_polity_ids'].split(';') if x]
        try:
            a0, a1 = int(ad['start']), (int(ad['end']) if ad['end'] else today)
        except ValueError:
            continue
        for p_ in (ids[:1] if ad['type'] == 'condominium' else ids):
            colonial[p_].update(range(a0, a1 + 1))
    sgroups = collections.defaultdict(list)
    for (pid, att), rows in groups.items():
        for i, r in rows:
            sgroups[(pid, att, r.get('scope', ''))].append((i, r))
            if r.get('scope') == 'empire' and rng(r):
                s, e = rng(r)
                out = [y for y in range(s, e + 1) if y not in colonial[pid]]
                if out:
                    R.err('V23', f'data/polity_attributes.csv:{i} {pid} {att} {r["value_id"]} empire row in {len(out)} year(s) without a '
                                 f'colony, protectorate, mandate, lease, trust territory or condominium ({out[0]}…{out[-1]})')
    for (pid, att, scope), rows in sgroups.items():
        prev = [(i, r, rng(r)) for i, r in rows if r['role'] in BANDS and rng(r)]
        stat = [(r['value_id'], rng(r)) for i, r in groups[(pid, att)] if r['role'] in STATUS.get(att, ()) and rng(r)]
        for i, r, (s, e) in prev:
            if r['share_pct']:
                try:
                    x = float(r['share_pct'])
                    if not BANDS[r['role']] <= x <= BAND_TOP[r['role']]:
                        R.err('V23', f'data/polity_attributes.csv:{i} share_pct {x} outside band {r["role"]}')
                except ValueError:
                    R.err('V23', f'data/polity_attributes.csv:{i} share_pct {r["share_pct"]!r} is not a number')
            if r['share_year'] and not re.fullmatch(r'-?\d+', r['share_year']):
                R.err('V23', f'data/polity_attributes.csv:{i} share_year {r["share_year"]!r} is not a year')
            if r['role'] == 'minimal' and not any(v == r['value_id'] and not (e2 < s or s2 > e) for v, (s2, e2) in stat):
                R.err('V23', f'data/polity_attributes.csv:{i} minimal {r["value_id"]} without a status row for the same value and years')
        for y in sorted({s for _, _, (s, _) in prev} | {e for _, _, (_, e) in prev}):
            best = {}
            for i, r, (s, e) in prev:
                if s <= y <= e:
                    best[r['value_id']] = max(best.get(r['value_id'], 0), BANDS[r['role']])
            if sum(best.values()) > 100:
                R.err('V23', f'{pid} {att}{" (empire)" if scope else ""} {y}: band lower bounds sum to {sum(best.values())}% ({", ".join(sorted(best))})')
                break

    # ---------- V24: government-type changes at phase starts (v1.6, S70 D11/D12 Ph2a) ----------
    ph_starts = collections.defaultdict(set)
    for r in D('phases'):
        try:
            ph_starts[r['polity_id']].add(int(r['start']))
        except ValueError:
            pass
    for i, r in enumerate(D('polity_attributes'), start=2):
        if r['attribute'] == 'government_type' and r['start']:
            try:
                y = int(r['start'])
            except ValueError:
                continue
            if y not in ph_starts[r['polity_id']]:
                R.warn('V24', f'data/polity_attributes.csv:{i} {r["polity_id"]} government type {r["value_id"]} from {y}: no phase starts then')

    # ---------- V25: phase rules for phases re-cut in Stage 3 (v1.6, S70 D13/D15) ----------
    # Applies to phases graded under rubric v2 (method not legacy), i.e. phases re-cut in the Stage 3 batches.
    EVAL = re.compile(r'\b(apex|zenith|golden|height|peak|decline|declining|collapse|florescence|flourishing|glory|twilight|waning)\b', re.I)
    nph = collections.Counter(r['polity_id'] for r in D('phases'))
    v2 = {r['scope_id'] for r in D('ratings') if r['method'] != 'legacy' and rubric_major(r['rubric_version']) >= 2}
    for i, r in enumerate(D('phases'), start=2):
        if r['phase_id'] not in v2:
            continue
        f = 'data/phases.csv'
        if EVAL.search(r['name_en']):
            R.warn('V25', f'{f}:{i} {r["phase_id"]}: evaluative word in name {r["name_en"]!r}')
        if not r['name_zh']:
            R.warn('V25', f'{f}:{i} {r["phase_id"]}: name_zh missing')
        try:
            s, e = int(r['start']), int(r['end']) if r['end'] else today
        except ValueError:
            continue
        n = era_years(s, e)
        tier = pol.get(r['polity_id'], {}).get('evidence_tier')
        noted = re.search(r'(Short|Long) phase:', r['note_en'])
        if n < 10 and nph[r['polity_id']] > 1 and not noted:
            R.warn('V25', f'{f}:{i} {r["phase_id"]}: {n} years (< 10) — mandatory boundary? say so in the note ("Short phase: …")')
        if n > 150 and tier == 'A' and not noted:
            R.warn('V25', f'{f}:{i} {r["phase_id"]}: {n} years (> 150, tier A) — no turning point? say so in the note ("Long phase: …")')

    # ---------- V26–V29: measures (schema v1.7, standards v1.29 §7b; S72 D9–D11) ----------
    def scope_range(sid):
        if sid in pol:
            return span_rng.get(sid)
        ph = phase_by_id.get(sid)
        if not ph:
            return None
        try:
            return int(ph['start']), (int(ph['end']) if ph['end'] else today)
        except ValueError:
            return None
    m_by = {}
    for i, r in enumerate(D('measures'), start=2):
        f, sid = 'data/measures.csv', r['scope_id']
        m_by[sid] = r
        rg = scope_range(sid)
        for name, vcol, ycol, _ in MEASURES:
            meth, src, cert = r[f'{name}_method'], r[f'{name}_source'], r[f'{name}_certainty']
            if not r[vcol]:
                if r[ycol] or meth or src or cert:
                    R.err('V26', f'{f}:{i} {sid}: {name} year/method/source/certainty set without a value')
                continue
            if not meth:
                R.err('V26', f'{f}:{i} {sid}: {name} value without {name}_method')
            elif meth != 'legacy':
                if not r[ycol]:
                    R.err('V26', f'{f}:{i} {sid}: {name} value without {ycol} (method {meth})')
                if not src:
                    R.err('V26', f'{f}:{i} {sid}: {name} value without {name}_source (method {meth})')
            if r[ycol] and rg and re.fullmatch(r'-?\d+', r[ycol]) and not rg[0] <= int(r[ycol]) <= rg[1]:
                R.err('V26', f'{f}:{i} {sid}: {ycol} {r[ycol]} outside the scope {rg[0]}–{rg[1]}')
    # V27: rubric-v2 phases need a measures row; a polity row is retired once every phase has one
    for r in D('ratings'):
        sid = r['scope_id']
        if sid in phase_by_id and r['method'] != 'legacy' and rubric_major(r['rubric_version']) >= 2:
            m = m_by.get(sid)
            if not m or not m['area_kkm2'] or not m['population_m']:
                R.warn('V27', f'{sid}: graded under rubric v2 but area and/or population missing in measures.csv (S72 D9)')
    ph_of = collections.defaultdict(list)
    for r in D('phases'):
        ph_of[r['polity_id']].append(r['phase_id'])
    for pid, phs in ph_of.items():
        if pid in m_by and all(p in m_by for p in phs):
            R.warn('V27', f'{pid}: every phase has a measures row; delete the polity row (the build uses the phase maximum)')
    # V28: sourced values near a grade threshold that are only estimated or uncertain (legacy rows are left to the batches)
    for sid, r in m_by.items():
        for name, vcol, _, thr in MEASURES:
            meth, cert = r[f'{name}_method'], r[f'{name}_certainty']
            if not r[vcol] or meth in ('', 'legacy'):
                continue
            try:
                v = float(r[vcol]) * (1e3 if name == 'area' else 1e6)
            except ValueError:
                continue
            near = [t for t in thr if t / 1.1 <= v <= t * 1.1]
            if near and (meth == 'estimate' or cert in ('probable', 'disputed')):
                R.warn('V28', f'{sid}: {name} {r[vcol]} within 10% of the threshold {near[0]:,.0f} ({meth}, certainty {cert or "certain"}): '
                              'find a published figure or review the grade (S72 D11)')
    # V29: identical non-legacy figures on two polities (copied placeholders)
    seen = {}
    for sid, r in m_by.items():
        if not (r['area_kkm2'] and r['population_m']) or 'legacy' in (r['area_method'], r['population_method']):
            continue
        owner = sid.split('-')[0]
        k = (r['area_kkm2'], r['population_m'])
        if k in seen and seen[k].split('-')[0] != owner:   # S249 D3 a; reviewed pairs are accepted-warnings rows (S445, S444 D5 a)
            R.warn('V29', f'{sid} has the same area and population as {seen[k]} ({k[0]} thousand km², {k[1]} million): copied?')
        seen.setdefault(k, sid)

    # ---------- V30: administered territories (schema v1.7, S72 D13) ----------
    for i, r in enumerate(D('administrations'), start=2):
        f = 'data/administrations.csv'
        ids = r['admin_polity_ids'].split(';') if r['admin_polity_ids'] else []
        try:
            s_, e_ = int(r['start']), (int(r['end']) if r['end'] else None)
        except ValueError:
            continue                                          # reported under V5
        for q in ids:
            if q not in pol:
                R.err('V30', f'{f}:{i} {r["admin_id"]}: administering polity {q!r} not found')
            elif inside(q, s_, e_) == 'outside':
                R.warn('V30', f'{f}:{i} {r["admin_id"]}: {q} does not exist in {r["start"]}–{r["end"] or "present"}')
        if len(ids) != len(set(ids)):
            R.err('V30', f'{f}:{i} {r["admin_id"]}: administering polity listed twice')
        if not ids and r['type'] != 'international_administration':      # schema v1.14 (S146 D1 a)
            R.err('V30', f'{f}:{i} {r["admin_id"]}: an administering polity is required (only an international_administration may have none)')
        if r['type'] == 'condominium' and len(ids) < 2:
            R.err('V30', f'{f}:{i} {r["admin_id"]}: a condominium needs at least two administering polities (effective one first)')
        if r['native_polity_id'] and r['native_polity_id'] not in pol:
            R.err('V30', f'{f}:{i} {r["admin_id"]}: native polity {r["native_polity_id"]!r} not found')
        elif r['native_polity_id'] and inside(r['native_polity_id'], s_, e_) == 'inside':
            R.warn('V30', f'{f}:{i} {r["admin_id"]}: native polity {r["native_polity_id"]} is a polity throughout these years (gap expected)')
        for c in r['present_day_codes'].split(';') if r['present_day_codes'] else []:
            fk(f, i, 'present_day_codes', c, vocab_ids['countries'], 'countries')
        if r['wikidata'] and not RE_ID['wikidata'].match(r['wikidata']):
            R.err('V30', f'{f}:{i} bad wikidata {r["wikidata"]!r}')

    # ---------- V31: core code vs capitals (standards v1.30 §8, S74 D4) ----------
    place_country = {t['id']: t['country'] for t in Vv('places')}
    cap_countries = collections.defaultdict(set)
    for r in D('polity_attributes'):
        if r['attribute'] == 'capital' and place_country.get(r['value_id']):
            cap_countries[r['polity_id']].add(place_country[r['value_id']])
    for pid, cs in cap_countries.items():
        codes = pol[pid]['present_day_codes'].split(';') if pid in pol and pol[pid]['present_day_codes'] else []
        if codes and codes[0] not in cs:
            R.warn('V31', f'{pid} {pol[pid]["name_en"]}: first code {codes[0]} is not the country of any capital ({", ".join(sorted(cs))}); '
                          'check the core order or the place\'s country')
        for c in sorted(cs - set(codes)):
            R.warn('V31', f'{pid} {pol[pid]["name_en"]}: capital in {c} but {c} not in present_day_codes (capital clause)')

    # ---------- V32–V35: events (schema v1.8, standards v1.31 §4a; S76) ----------
    evt_level = {t['id']: t['level'] for t in Vv('event_types')}
    ev_rng = {}
    for i, r in enumerate(D('events'), start=2):
        f, eid = 'data/events.csv', r['event_id']
        try:
            s_ = int(r['start']); e_ = int(r['end']) if r['end'] else None
            ev_rng[eid] = (s_, e_)
        except ValueError:
            continue                                                    # reported under V5
        if r['type'] in evt_level and evt_level[r['type']] != 'type':
            R.err('V32', f'{f}:{i} {eid}: type {r["type"]} is a family; use one of its types')
        if not r['source']:
            R.err('V32', f'{f}:{i} {eid}: source missing (standards §4a D10)')
        if not r['note_zh']:
            R.warn('V32', f'{f}:{i} {eid}: note_zh missing')
        m, d_ = r['start_month'], r['start_day']
        if m or d_:
            if s_ < 0:
                R.err('V32', f'{f}:{i} {eid}: month/day only for CE dates')
            if not re.fullmatch(r'\d{1,2}', m or '') or not 1 <= int(m) <= 12:
                R.err('V32', f'{f}:{i} {eid}: start_month {m!r} must be 1–12 (and is required with a day)')
            elif d_:
                ml = (31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[int(m) - 1]
                if not re.fullmatch(r'\d{1,2}', d_) or not 1 <= int(d_) <= ml:
                    R.err('V32', f'{f}:{i} {eid}: start_day {d_!r} is not a day of month {m}')
            if r['start_precision'] not in ('', 'exact'):
                R.err('V32', f'{f}:{i} {eid}: month/day given but the start year is {r["start_precision"]}')
        if r['wikidata'] and not RE_ID['wikidata'].match(r['wikidata']):
            R.err('V32', f'{f}:{i} {eid}: bad wikidata {r["wikidata"]!r}')
    links = collections.defaultdict(list)
    for i, r in enumerate(D('event_polities'), start=2):
        links[r['event_id']].append((i, r))
    for eid in events:
        if not links.get(eid):
            R.err('V33', f'data/events.csv: {eid} {events[eid]["name_en"]} is linked to no polity')
    phase_starts = collections.defaultdict(set)
    for r in D('phases'):
        try:
            phase_starts[r['polity_id']].add(int(r['start']))
        except ValueError:
            pass
    for eid, rows in links.items():
        if eid not in ev_rng:
            continue
        s_, e_ = ev_rng[eid]
        e_ = open_end(e_)
        for i, r in rows:
            f, pid = 'data/event_polities.csv', r['polity_id']
            if pid not in pol:
                continue                                                # reported under V3
            lo, hi = span_rng.get(pid, (None, None))
            if lo is not None and (e_ < lo or s_ > hi):
                R.err('V33', f'{f}:{i} {eid} ({s_}–{e_}) lies outside {pid}\'s existence ({lo}–{hi})')
            sp = spans.get(pid, [])
            if r['marks'] == 'start' and not any(s_ <= a_ <= e_ for _, a_, _, _ in sp):
                R.err('V34', f'{f}:{i} {eid} marks the start of {pid}, but no span of {pid} starts in {s_}–{e_}')
            elif r['marks'] == 'end' and not any(b_ is not None and s_ <= b_ <= e_ for _, _, b_, _ in sp):
                R.err('V34', f'{f}:{i} {eid} marks the end of {pid}, but no span of {pid} ends in {s_}–{e_}')
            elif r['marks'] == 'phase' and not any(s_ <= y <= e_ for y in phase_starts[pid]):
                R.err('V34', f'{f}:{i} {eid} marks a phase of {pid}, but no phase of {pid} starts in {s_}–{e_}')
    # V35: phase boundaries of rubric-v2 phases explained by a derived change or by a stored event (warning)
    derived = collections.defaultdict(set)
    for pid, sp in spans.items():
        for _, a_, b_, _ in sp:
            derived[pid].add(a_)
            if b_ is not None:
                derived[pid].add(b_)
    for r in D('relations'):
        for c in ('start', 'end'):
            if r[c]:
                derived[r['from_id']].add(int(r[c])); derived[r['to_id']].add(int(r[c]))
    for r in D('union_members'):
        for c in ('start', 'end'):
            if r[c]:
                derived[r['polity_id']].add(int(r[c]))
    for r in D('polity_attributes'):
        if r['start'] and r['role'] not in BANDS:          # status rows, capitals, government types; not prevalence bands
            derived[r['polity_id']].add(int(r['start']))
    for r in D('rulers'):
        if r['start'] and r['role'] in ('monarch', 'head_of_state', 'effective_ruler', 'party_leader') and r['is_acting'] != 'true':
            derived[r['polity_id']].add(int(r['start']))
    marked = collections.defaultdict(list)
    for eid, rows in links.items():
        if eid in ev_rng:
            for _, r in rows:
                if r['marks'] == 'phase':
                    marked[r['polity_id']].append((ev_rng[eid][0], open_end(ev_rng[eid][1])))
    for i, r in enumerate(D('phases'), start=2):
        if r['phase_id'] not in v2:
            continue
        try:
            y = int(r['start'])
        except ValueError:
            continue
        pid = r['polity_id']
        if y in {a_ for _, a_, _, _ in spans.get(pid, [])}:
            continue                                        # first phase of a span: the span start explains it
        if {y, y - 1} & derived[pid] or any(a_ <= y <= b_ or a_ <= y - 1 <= b_ for a_, b_ in marked[pid]):
            continue
        R.warn('V35', f'data/phases.csv:{i} {r["phase_id"]} starts {y}: no derived change and no stored event marks this boundary (§1a Ph3, §4a)')

    # ---------- V45: polity-level ratings row retired once every phase is graded under rubric v2 (v1.12, S87) ----------
    v2ph = {r['scope_id'] for r in D('ratings') if r['scope_id'] in phase_by_id and r['method'] != 'legacy' and rubric_major(r['rubric_version']) >= 2}
    for r in D('ratings'):
        if r['scope_id'] in pol and ph_of.get(r['scope_id']) and all(p in v2ph for p in ph_of[r['scope_id']]):
            R.warn('V45', f'{r["scope_id"]}: every phase is graded under rubric v2; delete the polity-level ratings row (the build uses the phase envelope)')

    # ---------- V36–V39: flags and media (schema v1.9, standards v1.32 §7c; S78) ----------
    media = {r['commons_file']: r for r in D('media')}
    RE_FILE = re.compile(r'[^/\\#<>\[\]|{}]+\.(svg|png|jpg|jpeg|gif|tif|tiff|webp)$', re.I)
    fl_by = collections.defaultdict(list)
    for i, r in enumerate(D('flags'), start=2):
        f, pid = 'data/flags.csv', r['polity_id']
        cf = r['commons_file']
        if cf.lower().startswith(('file:', 'image:')) or not RE_FILE.match(cf):
            R.err('V36', f'{f}:{i} {pid}: commons_file {cf!r} must be a Commons file name without "File:" (e.g. Flag of England.svg)')
        if not r['source']:
            R.err('V36', f'{f}:{i} {pid}: source missing (standards §7c)')
        try:
            s_, e_ = int(r['start']), (int(r['end']) if r['end'] else None)
        except ValueError:
            continue                                                  # reported under V5
        if pid in pol and inside(pid, s_, e_) != 'inside':
            R.err('V36', f'{f}:{i} {pid}: flag {s_}–{e_ or "present"} is not inside one span of the polity (split the row at a gap)')
        fl_by[pid].append((s_, open_end(e_), i, r))
        if cf not in media:
            R.warn('V37', f'{f}:{i} {pid}: {cf} has no media.csv row yet (run python scripts/fetch_media.py)')
        if r['evidence'] == 'depicted' and r['certainty'] not in ('probable', 'disputed'):
            R.warn('V39', f'{f}:{i} {pid}: evidence depicted needs certainty probable or disputed')
    for pid, rows in fl_by.items():
        rows.sort()
        for (a1, b1, i1, r1), (a2, b2, i2, r2) in zip(rows, rows[1:]):
            if a2 < b1:
                R.err('V36', f'data/flags.csv:{i2} {pid}: overlaps the flag row {i1} ({a1}–{b1}); only a shared year of change is allowed')
        prim = [x for x in rows if x[3]['is_primary'] == 'true']
        if len(prim) != 1:
            R.err('V36', f'{pid}: {len(prim)} flag rows marked is_primary (exactly one; the row covering most years)')
        else:
            longest = max(rows, key=lambda x: (era_years(x[0], x[1]), -x[0]))
            if era_years(longest[0], longest[1]) > era_years(prim[0][0], prim[0][1]):
                R.warn('V36', f'{pid}: primary flag ({prim[0][0]}–{prim[0][1]}) is not the row covering most years ({longest[0]}–{longest[1]}, §7c)')
    used_files = {r['commons_file'] for r in D('flags')}
    for i, r in enumerate(D('media'), start=2):
        f = 'data/media.csv'
        if r['licence'] and r['licence'] not in FREE_LICENCES:
            R.err('V38', f'{f}:{i} {r["commons_file"]}: licence {r["licence"]!r} is not a free licence; choose another file (standards §7c)')
        if r['attribution_required'] == 'true' and not (r['author'] or r['credit']):
            R.err('V38', f'{f}:{i} {r["commons_file"]}: attribution required but no author or credit recorded')
        if r['sha1'] and not re.fullmatch(r'[0-9a-f]{40}', r['sha1']):
            R.err('V38', f'{f}:{i} {r["commons_file"]}: bad sha1')
        for c in ('width', 'height'):
            if r[c] and not re.fullmatch(r'\d+', r[c]):
                R.err('V38', f'{f}:{i} {r["commons_file"]}: {c} {r[c]!r} is not a whole number')
        if r['commons_file'] not in used_files:
            R.warn('V39', f'{f}:{i} {r["commons_file"]} is used by no flag row')

    # ---------- V40: exclusions (schema v1.10, standards v1.33 I6 / coverage; S81 D3) ----------
    retired_ids = {r['id'] for r in D('retired_ids')}
    labels = collections.defaultdict(list)
    for r in D('polities'):
        labels[r['name_en'].casefold()].append(r['polity_id'])
    seen_x = {}
    for i, r in enumerate(D('exclusions'), start=2):
        f, xid = 'data/exclusions.csv', r['exclusion_id']
        if r['region_id'] and r['region_id'] not in vocab_ids['regions']:
            R.err('V40', f'{f}:{i} {xid}: region_id {r["region_id"]!r} not in regions')
        if r['related_polity_id'] and r['related_polity_id'] not in pol and r['related_polity_id'] not in retired_ids:
            R.err('V40', f'{f}:{i} {xid}: related_polity_id {r["related_polity_id"]!r} is neither a polity nor a retired ID')
        if r['outcome'] in ('i2_t1', 'i2_t2', 'i2_t3', 'i5_v1', 'i5_v2', 'i5_v3', 'filter') and not r['related_polity_id']:
            R.warn('V40', f'{f}:{i} {xid}: outcome {r["outcome"]} usually names the overlord, patron or system (related_polity_id)')
        if not re.fullmatch(r'S\d+[a-z]?', r['session'] or ''):
            R.err('V40', f'{f}:{i} {xid}: session {r["session"]!r} must look like S82')
        try:
            s_, e_ = int(r['start']), (int(r['end']) if r['end'] else None)
            if e_ is not None and e_ < s_:
                R.err('V40', f'{f}:{i} {xid}: end {e_} before start {s_}')
        except ValueError:
            R.err('V40', f'{f}:{i} {xid}: start/end must be whole years'); continue
        k = (r['name_en'].casefold(), s_)
        if k in seen_x:
            R.err('V40', f'{f}:{i} {xid}: same name and start as row {seen_x[k]}')
        seen_x.setdefault(k, i)
        for pid in labels.get(r['name_en'].casefold(), []):
            if inside(pid, s_, e_) != 'outside':
                R.warn('V40', f'{f}:{i} {xid}: {r["name_en"]} is also the label of {pid} in overlapping years; check that both are meant')
        if r['outcome'] == 'defer':
            R.warn('V40', f'{f}:{i} {xid}: deferred; decide by the Stage 3 close')

    # ---------- V41: tier C polities (standards v1.33 I4 T-C4/T-C5; S81 D6) ----------
    first_note = {}
    for r in D('spans'):
        if r['span_no'] == '1':
            first_note[r['polity_id']] = r['note_en']
    ruler_count = collections.Counter(r['polity_id'] for r in D('rulers'))
    for pid, r in pol.items():
        if r['evidence_tier'] != 'C':
            continue
        if 'Evidence tier C' not in first_note.get(pid, ''):
            R.warn('V41', f'{pid} {r["name_en"]}: tier C without the T-C4 note ("Evidence tier C (I4 v1.24): no readable contemporary '
                          f'record; hierarchy: …; monuments: …; administration: …") in its first span')
        if ruler_count[pid]:
            R.warn('V41', f'{pid} {r["name_en"]}: tier C with {ruler_count[pid]} ruler rows (T-C5: none unless names survive; then consider tier B)')

    # ---------- V42: Cliopatria crosswalk (schema v1.10; S81 D7; v1.27 S524: names and release against geo/) ----------
    geo_names, geo_release, geo_rel, geo_years = None, None, set(), collections.defaultdict(list)
    if os.path.exists(os.path.join(a.repo, 'geo', 'manifest.json')):
        with open(os.path.join(a.repo, 'geo', 'manifest.json'), encoding='utf-8') as gf:
            geo_release = json.load(gf)['cliopatria_release']
        with open(os.path.join(a.repo, 'geo', 'shapes.csv'), encoding='utf-8', newline='') as gf:
            for g in csv.DictReader(gf):
                geo_years[g['name']].append((int(g['from']), int(g['to'])))
                if g['type'] == 'RELATION':
                    geo_rel.add(g['name'])
        geo_names = set(geo_years)
    # S533: every split run in geo/pieces.csv keeps a solid core (P00528 1809-1820 had hatched pieces only, and the Year
    # map failed for those years); build_layers.py stops on this too
    ppath = os.path.join(a.repo, 'geo', 'pieces.csv')
    if os.path.exists(ppath):
        runs = collections.defaultdict(set)
        with open(ppath, encoding='utf-8', newline='') as gf:
            for g in csv.DictReader(gf):
                runs[(g['polity_id'], g['src'], g['from'], g['to'])].add(g['kind'])
        for (pid, k, y0, y1), kinds in sorted(runs.items()):
            if 'core' not in kinds:
                R.err('V42', f'geo/pieces.csv {pid}: shape {k} in {y0}-{y1} is split with no solid core (the home misses the shape: give hatch_years a home with "=", then rerun build_layers.py)')
    for i, r in enumerate(D('crosswalk_cliopatria'), start=2):
        f = 'data/crosswalk_cliopatria.csv'
        if geo_names is not None and r['cliopatria_name'] not in geo_names:
            R.err('V42', f'{f}:{i} {r["polity_id"]}: {r["cliopatria_name"]!r} is not a name in geo/shapes.csv (Cliopatria {geo_release})')
        # v1.28 (S525): how the row is drawn, and in which years
        if r['cliopatria_name'] in geo_rel and r['draw'] != 'outline':
            R.err('V42', f'{f}:{i} {r["polity_id"]}: {r["cliopatria_name"]!r} is a Cliopatria RELATION entity (two states together): draw must be outline (S524 D3)')
        if r['relation'] == 'composite' and r['draw'] == 'fill':
            R.err('V42', f'{f}:{i} {r["polity_id"]}: a composite (the polity with its dependencies) is never filled: outline or colony (S525)')
        if r['draw_years']:
            win = parse_draw_years(r['draw_years'])
            if win is None:
                R.err('V42', f'{f}:{i} {r["polity_id"]}: draw_years {r["draw_years"]!r} must be ranges FROM:TO separated by ";" (an end may be empty), ascending, without year 0')
            elif geo_names is not None and r['cliopatria_name'] in geo_years and not any(
                    max(a, lo) <= min(b, hi) for a, b in geo_years[r['cliopatria_name']] for lo, hi in win):
                R.err('V42', f'{f}:{i} {r["polity_id"]}: draw_years {r["draw_years"]!r} leaves no shape of {r["cliopatria_name"]!r}')
        if r.get('hatch_years'):                                 # v1.30 (S529): the colonies and occupations layer
            hw = parse_hatch_years(r['hatch_years'])
            if hw is None:
                R.err('V42', f'{f}:{i} {r["polity_id"]}: hatch_years {r["hatch_years"]!r} must be ranges FROM:TO, each with optional =ISO,ISO home codes, separated by ";", ascending')
            elif r['draw'] != 'fill':
                R.err('V42', f'{f}:{i} {r["polity_id"]}: hatch_years only on a filled row (the split of its own shapes), not {r["draw"]!r}')
            elif any(c not in vocab_ids['countries'] for _, _, cs in hw for c in (cs or []) if not c.startswith('@')):
                R.err('V42', f'{f}:{i} {r["polity_id"]}: hatch_years names a code not in vocab/countries.csv')
            elif geo_names is not None and any(                 # v1.31 (S531): '@YEAR' must name a year with a shape
                    not any(a <= int(c[1:]) <= b for a, b in geo_years.get(r['cliopatria_name'], ()))
                    for _, _, cs in hw for c in (cs or []) if c.startswith('@')):
                R.err('V42', f'{f}:{i} {r["polity_id"]}: hatch_years @YEAR names a year with no shape of {r["cliopatria_name"]!r}')
        if geo_release and r['release'] != geo_release:
            R.err('V42', f'{f}:{i} {r["polity_id"]}: release {r["release"]!r} differs from geo/manifest.json ({geo_release})')
        if r['wikidata'] and not RE_ID['wikidata'].match(r['wikidata']):
            R.err('V42', f'{f}:{i} {r["polity_id"]}: bad wikidata {r["wikidata"]!r}')
        if not RE_RELEASE.match(r['release'] or ''):
            R.err('V42', f'{f}:{i} {r["polity_id"]}: release {r["release"]!r} must look like v0.2.1')
        if r['relation'] == 'composite' and not r['cliopatria_name'].startswith('('):
            R.warn('V42', f'{f}:{i} {r["polity_id"]}: relation composite but {r["cliopatria_name"]!r} is not a Cliopatria composite (name in parentheses)')
        if r['cliopatria_name'].startswith('(') and r['relation'] != 'composite':
            R.warn('V42', f'{f}:{i} {r["polity_id"]}: {r["cliopatria_name"]!r} is a Cliopatria composite; relation should be composite')

    # ---------- V43: Wikidata and enwiki links (schema v1.11; S83 D7) ----------
    qid_pol = collections.defaultdict(list)
    for i, r in enumerate(D('polities'), start=2):
        f = 'data/polities.csv'
        if r['wikidata']:
            if not RE_ID['wikidata'].match(r['wikidata']):
                R.err('V43', f'{f}:{i} {r["polity_id"]}: bad wikidata {r["wikidata"]!r}')
            qid_pol[r['wikidata']].append(r['polity_id'])
        if r['enwiki'] and (r['enwiki'].startswith(('http', 'en.wikipedia')) or '_' in r['enwiki'] or r['enwiki'] != r['enwiki'].strip()):
            R.err('V43', f'{f}:{i} {r["polity_id"]}: enwiki {r["enwiki"]!r} must be the article title with spaces (e.g. Kingdom of England)')
    for q, ids in qid_pol.items():
        if len(ids) > 1:
            R.warn('V43', f'{q} is the wikidata item of {len(ids)} polities ({", ".join(ids)}): check that the article is not a shared overview')
    for vf in VOCAB:
        seen_q = {}
        for i, t in enumerate(Vv(vf), start=2):
            q = t.get('wikidata')
            if q and q in seen_q:
                R.warn('V43', f'vocab/{vf}.csv:{i} {t["id"]}: wikidata {q} also on {seen_q[q]}')
            if q:
                seen_q.setdefault(q, t['id'])
    for i, t in enumerate(Vv('places'), start=2):
        f = 'vocab/places.csv'
        for c, lim in (('lat', 90), ('lon', 180)):
            if t[c]:
                try:
                    if abs(float(t[c])) > lim:
                        R.err('V43', f'{f}:{i} {t["id"]}: {c} {t[c]} out of range')
                except ValueError:
                    R.err('V43', f'{f}:{i} {t["id"]}: {c} {t[c]!r} is not a number')
        if bool(t['lat']) != bool(t['lon']):
            R.err('V43', f'{f}:{i} {t["id"]}: lat and lon must both be set or both empty')
        if t['coord_precision']:                                  # v1.29 (S526): how exactly the pin marks the place
            en(f, i, 'coord_precision', t['coord_precision'], 'coord_precision', 'coord_precision')
            if not t['lat']:
                R.err('V43', f'{f}:{i} {t["id"]}: coord_precision {t["coord_precision"]!r} without coordinates')
        if t['wikidata'] and not t['lat'] and t['id'] != 'place.itinerant':
            R.warn('V43', f'{f}:{i} {t["id"]}: has a wikidata item but no coordinates (fetch_wikidata.py found none: enter them by hand)')

    # ---------- V44: Wikipedia-only facts marked certain (standards §10 S3/S4; S85, narrowed in S126 v1.41) ----------
    # A Wikipedia-only `source` is itself the S4 statement (v1.41); what breaks S4 is such a fact marked `certain`.
    WIKI = {'enwiki', 'zhwiki'}
    DECISIVE = {'set_span', 'add_span', 'add_gap', 'merge', 'split', 'add_polity'}
    touched = set()
    if os.path.exists(logp):
        with open(logp, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                m_ = re.match(r'S(\d+)', r.get('session') or '')
                if m_ and int(m_.group(1)) >= 85 and r.get('op') in DECISIVE:
                    touched.update(re.findall(r'P\d{5}', r.get('ids') or ''))
    for i, r in enumerate(D('spans'), start=2):
        if r['polity_id'] in touched and r['source'] and set(r['source'].split(';')) <= WIKI and r['certainty'] == 'certain':
            R.warn('V44', f'data/spans.csv:{i} {r["polity_id"]}#{r["span_no"]}: certain, but only Wikipedia cited '
                          f'(add an independent source, or lower the certainty to probable; §10 S3/S4)')
    for i, r in enumerate(D('measures'), start=2):
        for kind in ('area', 'population'):
            if r[f'{kind}_method'] and r[f'{kind}_method'] != 'legacy' and r[f'{kind}_source'] \
                    and set(r[f'{kind}_source'].split(';')) <= WIKI and r[f'{kind}_certainty'] == 'certain':
                R.warn('V44', f'data/measures.csv:{i} {r["scope_id"]}: {kind} certain, but only Wikipedia cited (§10 S3/S4)')

    # ---------- V46: nominal-year labels in the standard form (standards v1.44, schema v1.13; S138b) ----------
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import nominal_labels
    for i, r in enumerate(D('spans'), start=2):
        for msg in nominal_labels.check(r['note_en'], r['note_zh']):
            R.warn('V46', f'data/spans.csv:{i} {r["polity_id"]}#{r["span_no"]}: {msg} (standards v1.44 nominal years)')

    # ---------- V47: names and duplicates (schema v1.15, S367; the S224 name-uniqueness practice, S216 duplicates) ----------
    # Display labels are already unique (V9, errors). V47 warns on: (a) an alternative name equal to another polity's display name,
    # without a note on the row; (b) one polity with two ruler rows of the same name, role and title whose known years overlap;
    # (c) two events with the same English or Chinese name or the same QID; (d) two polities of different regions with the same
    # name, Chinese name, QID or enwiki title whose spans overlap (a polity entered twice).
    main_lab = {'en': collections.defaultdict(set), 'zh': collections.defaultdict(set)}
    for r in D('polities'):
        main_lab['en'][r['name_en']].add(r['polity_id']); main_lab['zh'][r['name_zh']].add(r['polity_id'])
    for i, r in enumerate(D('polity_names'), start=2):
        for lang in ('en', 'zh'):
            others = sorted(main_lab[lang].get(r['name_' + lang], set()) - {r['polity_id']}) if r['name_' + lang] else []
            if others and not r['note_' + lang]:
                R.warn('V47', f'data/polity_names.csv:{i} {r["polity_id"]}: alternative name {r["name_" + lang]!r} is also the name of '
                              f'{", ".join(others)}; keep it with a note_{lang} (name-uniqueness, S224)')
    def _yrs(r):
        try:
            s_ = int(r['start']); e_ = int(r['end']) if r['end'] else None
        except ValueError:
            return None
        if e_ is None:
            if r['end_precision'] == 'unknown':
                return None
            e_ = today
        return s_, e_
    rg = collections.defaultdict(list)
    for i, r in enumerate(D('rulers'), start=2):
        rg[(r['polity_id'], r['name_en'], r['role'], r['title_id'])].append((i, r))
    for k, rs in rg.items():
        for x in range(len(rs)):
            for y in range(x + 1, len(rs)):
                a_, b_ = _yrs(rs[x][1]), _yrs(rs[y][1])
                if a_ and b_ and a_[0] < b_[1] and b_[0] < a_[1]:
                    R.warn('V47', f'data/rulers.csv:{rs[y][0]} {rs[y][1]["ruler_id"]}: {k[1]} ({k[2]}) overlaps {rs[x][1]["ruler_id"]} '
                                  f'({rs[x][1]["start"]}–{rs[x][1]["end"]} and {rs[y][1]["start"]}–{rs[y][1]["end"]}); a duplicate row?')
    for col in ('name_en', 'name_zh', 'wikidata'):
        seen_e = collections.defaultdict(list)
        for r in D('events'):
            if r[col]:
                seen_e[r[col]].append(r['event_id'])
        for v, ids in seen_e.items():
            if len(ids) > 1:
                R.warn('V47', f'{", ".join(ids)}: events share the {col} {v!r}; merge duplicates or tell them apart')
    def _ov(p, q):
        return any(a_ < (b1 if b1 is not None else today + 1) and b0 < (a1 if a1 is not None else today + 1)
                   for _, a_, a1, _ in spans.get(p, []) for _, b0, b1, _ in spans.get(q, []))
    dup_pairs = collections.defaultdict(set)
    for col in ('name_en', 'name_zh', 'wikidata', 'enwiki'):
        by = collections.defaultdict(list)
        for r in D('polities'):
            if r[col]:
                by[r[col]].append(r['polity_id'])
        for ids in by.values():
            for x in range(len(ids)):
                for y in range(x + 1, len(ids)):
                    p, q = ids[x], ids[y]
                    if pol[p]['region_id'] != pol[q]['region_id'] and _ov(p, q):
                        dup_pairs[(p, q)].add(col)
    for (p, q), cols in sorted(dup_pairs.items()):
        R.warn('V47', f'{p} and {q}: same {", ".join(sorted(cols))} in regions {pol[p]["region_id"]} and {pol[q]["region_id"]} '
                      f'with overlapping spans; one polity entered twice?')

    # ---------- V48: working codes in displayed texts (schema v1.18–v1.20, standards v1.69 §8; S444 D9 a, S445, S447) ----------
    # Reported as a warning so that a reviewed false hit (a code-like name such as a model number) can be an accepted-warnings
    # row (id = the row's ID, match = the code); what is not accepted becomes an error (PROMOTE, S450 D3 a).
    for f, bases in DISPLAY_TEXT.items():
        for i, r in enumerate(T.get(f, []), start=2):
            for b in bases:
                for lang in ('en', 'zh'):
                    hits = code_hits(r.get(f'{b}_{lang}'))
                    if hits:
                        R.warn('V48', f'{f}:{i} {display_key(f, r)} {b}_{lang}: working code ' + ', '.join(dict.fromkeys(hits))
                                      + ' in a displayed text (standards v1.69 §8)')

    # The labels of vocab/enums.csv (e.g. the not-included outcomes) are displayed texts too (S446 D8 a).
    for i, r in enumerate(T.get('vocab/enums.csv', []), start=2):
        for lang in ('en', 'zh'):
            hits = code_hits(r.get(lang))
            if hits:
                R.warn('V48', f'vocab/enums.csv:{i} {r.get("field")}.{r.get("value")} {lang}: working code '
                              + ', '.join(dict.fromkeys(hits)) + ' in a displayed label (standards v1.69 §8)')
    # Source citations (one language; S450 D2 a).
    for f, cols in PLAIN_TEXT.items():
        for i, r in enumerate(T.get(f, []), start=2):
            for c in cols:
                hits = code_hits(r.get(c))
                if hits:
                    R.warn('V48', f'{f}:{i} {display_key(f, r)} {c}: working code ' + ', '.join(dict.fromkeys(hits))
                                  + ' in a displayed text (standards v1.71 §8)')

    # ---------- V49, V50: ruler remark and source note (schema v1.21; S448 D10 a) ----------
    for i, r in enumerate(T.get('data/rulers.csv', []), start=2):
        for b in ('note', 'source_note'):
            if bool((r.get(f'{b}_en') or '').strip()) != bool((r.get(f'{b}_zh') or '').strip()):
                R.err('V49', f'data/rulers.csv:{i} {r.get("ruler_id")}: {b}_en and {b}_zh must both be filled or both empty')
        for lang in ('en', 'zh'):
            m = CITE_RX.search(r.get(f'note_{lang}') or '')
            if m:
                R.warn('V50', f'data/rulers.csv:{i} {r.get("ruler_id")} note_{lang}: source name {m.group(0)} in the remark '
                              '(it belongs in source_note; standards v1.70 A.1)')

    # ---------- V52: form of Chinese names and labels (standards v1.72 §8; S451 D4, D11 a; S452) ----------
    # A warning during M1h, an error at the M1h close; reported for the tables already read (zh_names.V52_SCOPE), and edit_ops
    # refuses new text that fails it in any Chinese name column. A reviewed exception is an accepted-warnings row (match = the fault).
    for f, cols in zh_names.V52_SCOPE.items():
        for i, r in enumerate(T.get(f, []), start=2):
            for c in cols:
                for fault in zh_names.faults(r.get(c, '')):
                    key = (f"{r['field']}.{r['value']}" if f == 'vocab/enums.csv' else
                           f"{r['polity_id']}@{r['start']}" if f == 'data/flags.csv' else display_key(f, r))
                    R.warn('V52', f'{f}:{i} {key} {c} {r.get(c, "")!r}: {fault}')

    # ---------- V53: form of displayed Chinese notes (standards v1.76 §8 rule 9 N4; S456 D5, D11 a; S457) ----------
    # A warning during M1h, an error at the M1h close; reported for the note columns already read (zh_names.V53_SCOPE), and
    # edit_ops refuses new text that fails it there. A reviewed exception is an accepted-warnings row (match = the fault).
    for f, cols in zh_names.V53_SCOPE.items():
        for i, r in enumerate(T.get(f, []), start=2):
            for c in cols:
                for fault in zh_names.note_faults(r.get(c, '')):
                    R.warn('V53', f'{f}:{i} {display_key(f, r)} {c}: {fault}')

    # ---------- accepted warnings (schema v1.15 §4.1; S366 D2 a, S367) ----------
    acc_path = os.path.join(a.repo, 'docs/accepted-warnings.csv')
    accepted = collections.defaultdict(list)     # check -> messages accepted
    ACC_COLS = ['check', 'id', 'match', 'reason', 'session']
    acc_rows = []
    if os.path.exists(acc_path):
        with open(acc_path, encoding='utf-8', newline='') as fh:
            raw = fh.read()
        if raw.startswith('﻿') or '\r\n' in raw:
            R.err('V1', 'docs/accepted-warnings.csv: must be UTF-8 without BOM, LF line endings')
        lines = raw.lstrip('﻿').splitlines()
        if lines and next(csv.reader([lines[0]])) != ACC_COLS:
            R.err('V1', f'docs/accepted-warnings.csv: header must be {ACC_COLS}')
        seen_acc = set()
        for i, r in enumerate(csv.DictReader(lines), start=2):
            if not re.fullmatch(r'V\d+', r.get('check') or '') or not (1 <= int(r["check"][1:]) <= 53):
                R.err('V1', f'docs/accepted-warnings.csv:{i} check {r.get("check")!r} is not V1–V53'); continue
            if not r.get('id') or not r.get('reason') or not re.fullmatch(r'S\d+[a-z]?', r.get('session') or ''):
                R.err('V1', f'docs/accepted-warnings.csv:{i}: id, reason and session (like S367) are required'); continue
            k = (r['check'], r['id'], r['match'])
            if k in seen_acc:
                R.err('V1', f'docs/accepted-warnings.csv:{i}: the same check, id and match as an earlier row'); continue
            seen_acc.add(k)
            rx = re.compile(r'(?<![\w.])' + re.escape(r['id']) + r'(?![\w.-])')
            acc_rows.append([i, r, rx, 0])
    for (c, lvl), msgs in list(R.items.items()):
        if lvl != 'warning':
            continue
        keep = []
        for m in msgs:
            hit = next((x for x in acc_rows if x[1]['check'] == c and x[2].search(m) and x[1]['match'] in m), None)
            if hit:
                hit[3] += 1; accepted[c].append(f'{m}  [accepted {hit[1]["session"]}: {hit[1]["reason"]}]')
            else:
                keep.append(m)
        R.items[(c, lvl)] = keep
    for c in PROMOTE:                                  # S450 D3 a: what is not accepted is an error
        R.items[(c, 'error')] = R.items.get((c, 'error'), []) + R.items.pop((c, 'warning'), [])
    for i, r, _, n in acc_rows:
        if n == 0:
            R.warn(r['check'], f'docs/accepted-warnings.csv:{i} {r["id"]}: accepted warning no longer raised; remove the row')

    # ---------- report ----------
    checks = sorted({c for c, _ in R.items}, key=lambda c: int(c[1:]))
    print(f'Historical Polities v2 validator · {len(pol)} polities, {len(D("phases"))} phases, {len(D("rulers"))} rulers · present = {today}')
    for c in ['V%d' % n for n in range(1, 54)]:
        e, w = R.items.get((c, 'error'), []), R.items.get((c, 'warning'), [])
        acc = accepted.get(c, [])
        status = 'FAIL' if e else ('warn' if w else 'ok')
        print(f'{c:>4} {status:<4} errors {len(e):>5}  warnings {len(w):>5}' + (f'  accepted {len(acc):>5}' if acc else '')
              )
        shown = e + w + (acc if a.show_accepted else [])
        for m in shown[:a.max]:
            print(f'       - {m}')
        if len(shown) > a.max:
            print(f'       … {len(shown) - a.max} more')
    ne, nw = R.count('error'), R.count('warning')
    na = sum(len(v) for v in accepted.values())
    print(f'Total: {ne} errors, {nw} warnings'
          + (f' ({na} more accepted in docs/accepted-warnings.csv)' if na else ''))
    sys.exit(1 if ne or (a.strict and nw) else 0)

if __name__ == '__main__':
    main()
