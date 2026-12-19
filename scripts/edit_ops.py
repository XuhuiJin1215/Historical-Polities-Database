"""Structured edits to the v2 CSVs, with a change log (Stage 2 onward).

Every change to the data made by a script goes through this module, so that
  - polity merges and splits re-key phases, rulers, attributes, ratings and measures consistently,
  - retired polity IDs are recorded in data/retired_ids.csv (never reused),
  - every change is written to changes/log.csv with its session, a description and a source key.

Typical use, in a per-session change script (kept in changes/, e.g. changes/S12_global_cases.py):

    import sys; sys.path.insert(0, 'scripts')
    from edit_ops import Data
    d = Data('.', session='S12')
    d.merge('P00805', 'P00944', reason_en='Ferdinand III restored in 1814 (standards §3.3)',
            reason_zh='1814年斐迪南三世复位（标准 §3.3）', source='enwiki')
    d.save()                     # writes only the tables that changed, then run scripts/validate.py

Run with  --dry-run  semantics by simply not calling save(). Standard library only.
"""
import csv, collections, datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validate import SPEC, grade, era_years, DUR_T, DIMS, ATTR_VOCAB     # single source of truth
from validate import DISPLAY_TEXT, PLAIN_TEXT, code_hits, display_key, row_key     # S445 (standards v1.69 §8); PLAIN_TEXT S450
from validate import parse_draw_years, parse_hatch_years                  # v1.28 (S525); v1.30 (S529)
from export import SORT
import changelog                                                       # S449: the change log in parts
import zh_names                                                        # S452: Chinese name form rules (V52)

LOG = 'changes/log-*.csv'   # in parts from S449 (schema v1.22): scripts/changelog.py
LOG_COLS = ['session', 'seq', 'op', 'ids', 'detail', 'source']
GRADE_RANK = {g: i for i, g in enumerate('DCBAS')}
KEEP = object()      # sentinel: leave a field unchanged


class EditError(Exception):
    pass


def _name(path):
    """data/spans.csv -> spans; vocab/titles.csv -> vocab/titles"""
    folder, f = path.split('/')
    return f[:-4] if folder == 'data' else f'vocab/{f[:-4]}'


class Data:
    def __init__(self, repo='.', session=None):
        if not session:
            raise EditError('session is required, e.g. Data(".", session="S12")')
        self.repo, self.session = repo, session
        self.t, self.cols, self.dirty = {}, {}, set()
        for path, cols in SPEC.items():
            with open(os.path.join(repo, path), encoding='utf-8', newline='') as f:
                self.t[_name(path)] = list(csv.DictReader(f))
            self.cols[_name(path)] = [c for c, _ in cols]
            for row in self.t[_name(path)]:          # columns added by a schema amendment start empty
                for c in self.cols[_name(path)]:
                    row.setdefault(c, '')
        # the log in parts (S449): frozen parts are read, only the live (last) part is written
        self._log_parts = changelog.parts(repo)
        self._live_log = changelog.live_part(repo)
        self.log = []
        for lp in self._log_parts:
            if lp != self._live_log:
                self.log += changelog.read_part(lp)
        self._n_frozen = len(self.log)
        self._frozen_sig = hash(tuple(tuple(r.values()) for r in self.log))
        if os.path.exists(self._live_log):
            self.log += changelog.read_part(self._live_log)
        self.seq = sum(1 for r in self.log if r['session'] == session)
        self.today = datetime.date.today().year
        self.messages = []           # things the operator should look at (printed by save())
        # displayed texts as loaded: save() refuses new text with a working code (standards v1.69 §8, S444 D9 a)
        self._orig_text = {(_name(p), b, l): {r.get(f'{b}_{l}', '') for r in self.t[_name(p)]}
                           for p, bases in DISPLAY_TEXT.items() if _name(p) in self.t for b in bases for l in ('en', 'zh')}
        self._orig_plain = {(_name(p), c): {r.get(c, '') for r in self.t[_name(p)]}
                            for p, cols in PLAIN_TEXT.items() if _name(p) in self.t for c in cols}     # S450 D2 a: citations
        self._orig_zh = {(_name(p), c): {r.get(c, '') for r in self.t[_name(p)]}
                         for p, cols in zh_names.ZH_NAME_COLS.items() if _name(p) in self.t for c in cols}   # S452: V52 guard
        self._orig_note = {(_name(p), c): {r.get(c, '') for r in self.t[_name(p)]}
                           for p, cols in zh_names.V53_SCOPE.items() if _name(p) in self.t for c in cols}     # S457: V53 guard

    # ------------------------------------------------------------ basics
    def _note(self, op, ids, detail, source=''):
        self.seq += 1
        self.log.append({'session': self.session, 'seq': str(self.seq), 'op': op, 'ids': ids,
                         'detail': detail, 'source': source or ''})
        self.dirty.add('_log')

    def _touch(self, *names):
        self.dirty.update(names)

    def _say(self, msg):
        self.messages.append(msg)
        print('  · ' + msg)

    @staticmethod
    def _need(source, op):
        if not source:
            raise EditError(f'{op}: a source key is required for changed facts (standards §10)')

    def _check_sources(self, source):
        known = {r['source_id'] for r in self.t['sources']}
        for k in source.split(';') if source else []:
            if k not in known:
                raise EditError(f'unknown source key {k!r}: add it first with add_source()')

    def polity(self, pid):
        for r in self.t['polities']:
            if r['polity_id'] == pid:
                return r
        raise EditError(f'no polity {pid}')

    def label(self, pid):
        p = self.polity(pid)
        return p['name_en'] + (f' ({p["qualifier_en"]})' if p['qualifier_en'] else '')

    def spans(self, pid):
        return sorted((r for r in self.t['spans'] if r['polity_id'] == pid), key=lambda r: int(r['span_no']))

    def phases(self, pid):
        return sorted((r for r in self.t['phases'] if r['polity_id'] == pid), key=lambda r: int(r['start']))

    def rulers(self, pid):
        return [r for r in self.t['rulers'] if r['polity_id'] == pid]

    def _end(self, e):
        return self.today if e in ('', None) else int(e)

    def next_polity_id(self):
        used = {r['polity_id'] for r in self.t['polities']} | {r['id'] for r in self.t['retired_ids']}
        n = max(int(x[1:]) for x in used if x.startswith('P'))
        return f'P{n + 1:05d}'

    def next_phase_id(self, pid):
        used = [int(r['phase_id'][-2:]) for r in self.t['phases'] if r['polity_id'] == pid]
        used += [int(x.split('->')[-1][-2:]) for r in self.log for x in r['ids'].split(';')
                 if x.split('->')[-1].startswith(pid + '-')]          # numbers ever issued, never reused
        n = max(used, default=0) + 1
        if n > 99:
            raise EditError(f'{pid}: phase numbers exhausted')
        return f'{pid}-{n:02d}'

    def next_ruler_id(self):
        n = max(int(r['ruler_id'][1:]) for r in self.t['rulers'])
        return f'R{n + 1:06d}'

    def next_lineage_id(self):
        used = [int(r['lineage_id'][1:]) for r in self.t['lineages']] + \
               [int(r['id'][1:]) for r in self.t['retired_ids'] if r['id'].startswith('L')]
        return f'L{max(used, default=0) + 1:04d}'

    def next_union_id(self):
        used = [int(r['union_id'][1:]) for r in self.t['unions']] + \
               [int(r['id'][1:]) for r in self.t['retired_ids'] if re.fullmatch(r'U\d{4}', r['id'])]
        return f'U{max(used, default=0) + 1:04d}'

    def age(self, pid):
        """Polity age in years as the validator computes it (sum over spans of end - start, era-corrected)."""
        return sum(era_years(int(s['start']), self._end(s['end'])) - 1 for s in self.spans(pid))

    def _renumber_spans(self, pid):
        for i, s in enumerate(sorted((r for r in self.t['spans'] if r['polity_id'] == pid), key=lambda r: int(r['start'])), 1):
            s['span_no'] = str(i)
        self._touch('spans')

    def _rename_scope(self, old, new):
        for n in ('ratings', 'measures'):
            for r in self.t[n]:
                if r['scope_id'] == old:
                    r['scope_id'] = new
                    self._touch(n)

    def _drop_scope(self, sid, why):
        for n in ('ratings', 'measures'):
            keep = []
            for r in self.t[n]:
                if r['scope_id'] == sid:
                    self._note('delete_row', sid, f'{n}: {json.dumps(r, ensure_ascii=False)} ({why})')
                    self._touch(n)
                else:
                    keep.append(r)
            self.t[n] = keep

    def _recompute_dur(self, pid):
        for r in self.t['ratings']:
            if r['scope_id'] == pid:
                g = grade(self.age(pid), DUR_T)
                if r['dur'] != g:
                    self._note('set_grade', pid, f'dur {r["dur"]} -> {g} (age {self.age(pid)} years)')
                    r['dur'] = g
                    self._touch('ratings')

    def out_of_span_rulers(self, pid):
        sp = [(int(s['start']), self._end(s['end'])) for s in self.spans(pid)]
        out = []
        for r in self.rulers(pid):
            a = int(r['start']) if r['start'] else int(r['end'])
            b = self._end(r['end']) if r['end'] else a
            if not any(s <= a and b <= e for s, e in sp):
                out.append(r)
        return out

    def _report_rulers(self, pid):
        for r in self.out_of_span_rulers(pid):
            self._say(f'{pid} {self.label(pid)}: ruler {r["ruler_id"]} {r["name_en"]} {r["start"]}–{r["end"]} now outside the spans')

    # ------------------------------------------------------------ sources
    def add_source(self, source_id, citation, url='', accessed='', note=''):
        if any(r['source_id'] == source_id for r in self.t['sources']):
            return
        self.t['sources'].append({'source_id': source_id, 'citation': citation, 'url': url, 'accessed': accessed, 'note': note})
        self._touch('sources')
        self._note('add_source', source_id, citation)

    def set_citation(self, source_id, citation, *, reason):
        """Change a source's citation (shown in each polity's Sources list; S450). The log keeps the old text; save() refuses a
        new citation with a working code (V48)."""
        rows = [r for r in self.t['sources'] if r['source_id'] == source_id]
        if len(rows) != 1:
            raise EditError(f'set_citation: {source_id}: {len(rows)} rows match')
        r = rows[0]
        if r['citation'] == citation:
            return
        old, r['citation'] = r['citation'], citation
        self._touch('sources')
        self._note('set_citation', source_id, f'data/sources.csv citation was: {old}' + (f'. {reason}' if reason else ''))

    # ------------------------------------------------------------ vocabularies
    def add_term(self, vocab, *, source, **fields):
        """Add a vocabulary term, e.g. add_term('titles', id='title.x', en='X', zh='某', gender='n', source='enwiki')."""
        self._need(source, 'add_term'); self._check_sources(source)
        name = f'vocab/{vocab}'
        if name not in self.t:
            raise EditError(f'no vocabulary {vocab}')
        if any(r['id'] == fields.get('id') for r in self.t[name]):
            return
        row = {c: '' for c in self.cols[name]}
        for k, v in fields.items():
            if k not in row:
                raise EditError(f'add_term: unknown column {k} for {vocab}')
            row[k] = str(v)
        self.t[name].append(row)
        self._touch(name)
        self._note('add_term', row['id'], f'{vocab}: {row["en"]} / {row["zh"]}', source)

    def set_term(self, vocab, term_id, *, source, reason='', **fields):
        """Change columns of a vocabulary term (labels, parent, level, codes), e.g. set_term('languages', 'lang.latin', iso639_3='lat')."""
        self._need(source, 'set_term'); self._check_sources(source)
        name = f'vocab/{vocab}'
        row = next((r for r in self.t[name] if r['id'] == term_id), None)
        if row is None:
            raise EditError(f'set_term: no term {term_id} in {vocab}')
        ch = []
        for k, v in fields.items():
            if k not in row or k == 'id':
                raise EditError(f'set_term: unknown or fixed column {k} for {vocab}')
            v = str(v)
            if row[k] != v:
                ch.append(f'{k} {row[k] or "∅"} -> {v or "∅"}')
                row[k] = v
        if ch:
            self._touch(name)
            self._note('set_term', term_id, f'{vocab}: ' + '; '.join(ch) + (f' ({reason})' if reason else ''), source)

    def recode_term(self, vocab, old, new, *, reason, source):
        """Merge vocabulary term `old` into `new`: attribute rows and child terms are re-pointed, then `old` is deleted.
        A re-pointed attribute row that would duplicate an existing row (same polity, attribute, role, start) is dropped;
        adjacent rows of the same value and role are not joined automatically (the batch editor decides)."""
        self._need(source, 'recode_term'); self._check_sources(source)
        name = f'vocab/{vocab}'
        ids = {r['id'] for r in self.t[name]}
        if old not in ids or new not in ids:
            raise EditError(f'recode_term: {old} or {new} not in {vocab}')
        attrs = [a for a, v in ATTR_VOCAB.items() if v == vocab]
        keys = {(r['polity_id'], r['attribute'], r['value_id'], r['role'], r['start'], r['scope']) for r in self.t['polity_attributes']}
        moved = dropped = 0
        for r in list(self.t['polity_attributes']):
            if r['attribute'] in attrs and r['value_id'] == old:
                k = (r['polity_id'], r['attribute'], new, r['role'], r['start'], r['scope'])
                if k in keys:
                    if r['is_primary'] == 'true':
                        for q in self.t['polity_attributes']:
                            if (q['polity_id'], q['attribute'], q['value_id'], q['role'], q['start'], q['scope']) == k:
                                q['is_primary'] = 'true'
                    self.t['polity_attributes'].remove(r); dropped += 1
                else:
                    r['value_id'] = new; keys.add(k); moved += 1
        for r in self.t[name]:
            if r['parent'] == old:
                r['parent'] = new
        self.t[name] = [r for r in self.t[name] if r['id'] != old]
        self._touch(name, 'polity_attributes')
        self._note('recode_term', f'{old}->{new}', f'{vocab}: {moved} rows re-pointed, {dropped} duplicates dropped ({reason})', source)

    def delete_term(self, vocab, term_id, *, reason, source):
        self._need(source, 'delete_term'); self._check_sources(source)
        name = f'vocab/{vocab}'
        attrs = [a for a, v in ATTR_VOCAB.items() if v == vocab]
        if any(r['attribute'] in attrs and r['value_id'] == term_id for r in self.t['polity_attributes']):
            raise EditError(f'delete_term: {term_id} is still used')
        if any(r['parent'] == term_id for r in self.t[name]):
            raise EditError(f'delete_term: {term_id} is still a parent')
        self.t[name] = [r for r in self.t[name] if r['id'] != term_id]
        self._touch(name)
        self._note('delete_term', term_id, f'{vocab}: {reason}', source)

    # ------------------------------------------------------------ attributes (v1.6)
    def attributes(self, pid, attribute=None):
        return [r for r in self.t['polity_attributes'] if r['polity_id'] == pid and (attribute is None or r['attribute'] == attribute)]

    def _attr_row(self, pid, attribute, value_id, role, start='', scope=''):
        for r in self.t['polity_attributes']:
            if (r['polity_id'], r['attribute'], r['value_id'], r['role'], r['start'], r['scope']) == (pid, attribute, value_id, role,
                                                                                                    str(start), scope):
                return r
        raise EditError(f'no attribute row {pid} {attribute} {value_id} {role!r} {start!r}' + (f' scope {scope}' if scope else ''))

    def add_attribute(self, pid, attribute, value_id, role='', *, source, start='', end='', is_primary='false', **fields):
        """Add a polity_attributes row (standards v1.28 §7). fields: scope (v1.34: 'empire' = home country plus colonies,
        standards v1.86 §7.1), start_precision, end_precision, share_pct, share_year, certainty, note_en, note_zh."""
        self._need(source, 'add_attribute'); self._check_sources(source)
        self.polity(pid)
        row = {c: '' for c in self.cols['polity_attributes']}
        row.update({'polity_id': pid, 'attribute': attribute, 'value_id': value_id, 'role': role, 'start': str(start),
                    'end': str(end), 'is_primary': is_primary, 'source': source})
        for k, v in fields.items():
            if k not in row:
                raise EditError(f'add_attribute: unknown column {k}')
            row[k] = str(v)
        self.t['polity_attributes'].append(row)
        self._touch('polity_attributes')
        self._note('add_attribute', pid, f'{self.label(pid)}: {attribute} {value_id} {role} {start}–{end or "end"}'
                   + (f' [{row["scope"]}]' if row['scope'] else ''), source)
        return row

    def set_attribute(self, pid, attr, value, role='', start='', *, source, reason='', row_scope='', **fields):
        """Change columns of one attribute row (also attribute, value_id, role, start or scope, i.e. its key). row_scope
        (v1.34) names the row's present scope; a `scope=` field changes it."""
        self._need(source, 'set_attribute'); self._check_sources(source)
        r = self._attr_row(pid, attr, value, role, start, row_scope)
        attribute, value_id = attr, value
        ch = []
        for k, v in fields.items():
            if k not in r or k == 'polity_id':
                raise EditError(f'set_attribute: unknown or fixed column {k}')
            v = str(v)
            if r[k] != v:
                ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}'); r[k] = v
        if ch:
            self._touch('polity_attributes')
            self._note('set_attribute', pid, f'{self.label(pid)}: {attribute} {value_id} {role}: ' + '; '.join(ch)
                       + (f' ({reason})' if reason else ''), source)

    def delete_attribute(self, pid, attribute, value_id, role='', start='', *, reason, source, row_scope=''):
        self._need(source, 'delete_attribute'); self._check_sources(source)
        r = self._attr_row(pid, attribute, value_id, role, start, row_scope)
        self.t['polity_attributes'].remove(r)
        self._touch('polity_attributes')
        self._note('delete_attribute', pid, f'{self.label(pid)}: {attribute} {value_id} {role} {start} ({reason})', source)

    # ------------------------------------------------------------ spans
    def set_span(self, pid, span_no=1, *, start=KEEP, end=KEEP, start_precision=KEEP, end_precision=KEEP,
                 certainty=KEEP, source, note_en=KEEP, note_zh=KEEP, drop_phases=False):
        """Change or verify a span. The first/last phase in the span follows a changed start/end.
        end='' means present. Phases left wholly outside are removed only with drop_phases=True
        (their ratings/measures rows go too; everything removed is logged in full)."""
        self._need(source, 'set_span'); self._check_sources(source)
        sp = [s for s in self.spans(pid) if s['span_no'] == str(span_no)]
        if not sp:
            raise EditError(f'{pid}: no span {span_no}')
        s = sp[0]
        old = (s['start'], s['end'])
        changes = []
        for col, val in (('start', start), ('end', end), ('start_precision', start_precision), ('end_precision', end_precision),
                         ('certainty', certainty), ('note_en', note_en), ('note_zh', note_zh)):
            if val is not KEEP and str(val) != s[col]:
                changes.append(f'{col} {s[col] or "∅"} -> {val if val != "" else "∅"}')
                s[col] = str(val)
        s['source'] = source
        self._touch('spans')
        if (s['start'], s['end']) != old:
            self._fit_phases(pid, int(old[0]), self._end(old[1]), int(s['start']), s['end'], drop_phases)
            self._recompute_dur(pid)
            self._report_rulers(pid)
        self._note('set_span' if changes else 'verify_span', f'{pid}#{span_no}',
                   f'{self.label(pid)}: ' + ('; '.join(changes) if changes else f'{s["start"]}–{s["end"] or "present"} confirmed'), source)

    def add_span(self, pid, *, start, end, phase, source, start_precision='', end_precision='', certainty='',
                 note_en='', note_zh=''):
        """Add a further span (e.g. a restoration period, standards §3.3) with its first phase.
        phase = dict of phases.csv fields (name_en required; start/end default to the span's)."""
        self._need(source, 'add_span'); self._check_sources(source); self.polity(pid)
        self.t['spans'].append({'polity_id': pid, 'span_no': '0', 'start': str(start), 'end': str(end),
                                'start_precision': start_precision, 'end_precision': end_precision, 'certainty': certainty,
                                'source': source, 'note_en': note_en, 'note_zh': note_zh})
        self._renumber_spans(pid)
        ph = {c: '' for c in self.cols['phases']}
        ph.update({'start': str(start), 'end': str(end)}); ph.update({k: str(v) for k, v in phase.items()})
        ph.update({'phase_id': self.next_phase_id(pid), 'polity_id': pid})
        self.t['phases'].append(ph)
        self._touch('phases')
        self._recompute_dur(pid)
        self._note('add_span', pid, f'{self.label(pid)}: new span {start}–{end or "present"}, phase {ph["phase_id"]} {ph["name_en"]}', source)

    def add_gap(self, pid, *, last_year, resume_year, source, reason_en='', reason_zh='', note_en='', note_zh=''):
        """Interrupt a span (standards §3.3a, S14): the polity exists until `last_year` and again from `resume_year`.
        Phases are cut to fit (a phase covering both sides is split; phases wholly inside the gap are removed, logged);
        rulers left inside the gap are reported, never moved automatically."""
        self._need(source, 'add_gap'); self._check_sources(source)
        if not resume_year > last_year + 1:
            raise EditError('add_gap: resume_year must be at least 2 years after last_year')
        sp = [s for s in self.spans(pid) if int(s['start']) <= last_year and resume_year <= self._end(s['end'])]
        if not sp:
            raise EditError(f'{pid}: no span covers {last_year}…{resume_year}')
        s = sp[0]
        new = dict(s); new.update({'span_no': '0', 'start': str(resume_year), 'start_precision': '', 'source': source,
                                   'note_en': note_en, 'note_zh': note_zh})
        s['end'], s['end_precision'], s['source'] = str(last_year), '', source
        self.t['spans'].append(new)
        self._renumber_spans(pid)
        for p in self.phases(pid):
            ps, pe = int(p['start']), self._end(p['end'])
            if pe <= last_year or ps >= resume_year:
                continue
            if ps > last_year and pe < resume_year:                       # wholly inside the gap
                self._note('delete_row', p['phase_id'], f'phases: {json.dumps(p, ensure_ascii=False)} (inside a gap)')
                self.t['phases'].remove(p); self._drop_scope(p['phase_id'], 'phase inside a gap')
            elif ps <= last_year and pe >= resume_year:                   # spans the gap: split in two
                q = dict(p); q.update({'phase_id': self.next_phase_id(pid), 'start': str(resume_year)})
                self.t['phases'].append(q)
                for n in ('ratings', 'measures'):
                    for r in [r for r in self.t[n] if r['scope_id'] == p['phase_id']]:
                        self.t[n].append({**r, 'scope_id': q['phase_id']})
                self._note('split_phase', f'{p["phase_id"]};{q["phase_id"]}', f'cut by the gap {last_year}…{resume_year}')
                p['end'] = str(last_year)
            elif ps <= last_year:
                self._note('set_phase', p['phase_id'], f'end {p["end"] or "∅"} -> {last_year} (gap)'); p['end'] = str(last_year)
            else:
                self._note('set_phase', p['phase_id'], f'start {p["start"]} -> {resume_year} (gap)'); p['start'] = str(resume_year)
        self._touch('phases')
        self._recompute_dur(pid)
        self._note('add_gap', pid, f'{self.label(pid)}: interrupted {last_year}…{resume_year} ({last_year + 1}–{resume_year - 1} without the polity). {reason_en}', source)
        for r in self.out_of_span_rulers(pid):
            self._say(f'{pid} {self.label(pid)}: ruler {r["ruler_id"]} {r["name_en"]} {r["start"]}–{r["end"]} now outside the spans')

    def join_spans(self, pid, *, source, reason=''):
        """Fuse touching spans of a polity (one ends in the year the next begins), e.g. after merging a polity whose
        span directly precedes another's (standards §3.1 v1.7: renaming is not re-proclamation)."""
        self._need(source, 'join_spans'); self._check_sources(source)
        sp = self.spans(pid)
        i = 0
        while i < len(sp) - 1:
            a, b = sp[i], sp[i + 1]
            if a['end'] and a['end'] == b['start']:
                self._note('join_spans', pid, f'{self.label(pid)}: spans {a["start"]}–{a["end"]} and {b["start"]}–{b["end"] or "present"} joined. {reason}', source)
                a['end'], a['end_precision'] = b['end'], b['end_precision']
                for c in ('note_en', 'note_zh'):
                    if b[c]:
                        a[c] = (a[c] + ' ' if a[c] else '') + b[c]
                self.t['spans'].remove(b)
                join = int(b['start'])
                ph = self.phases(pid)
                for q, r in zip(ph, ph[1:]):        # phases inside one span tile (next starts the year after)
                    if int(r['start']) == join and q['end'] == str(join):
                        r['start'] = str(join + 1); self._touch('phases')
                sp = self.spans(pid)
            else:
                i += 1
        self._renumber_spans(pid); self._touch('spans')

    def set_phase(self, phase_id, *, source, reason='', **fields):
        """Change a phase's name, years or notes (S34). The validator checks that phases still tile the spans."""
        self._need(source, 'set_phase'); self._check_sources(source)
        allowed = ('name_en', 'name_zh', 'start', 'end', 'note_en', 'note_zh')
        p = next((p for p in self.t['phases'] if p['phase_id'] == phase_id), None)
        if p is None:
            raise EditError(f'set_phase: no phase {phase_id}')
        ch = []
        for k, v in fields.items():
            if k not in allowed:
                raise EditError(f'set_phase: field {k} not allowed')
            if p[k] != str(v):
                ch.append(f'{k} {p[k] or "∅"} -> {v if str(v) != "" else "∅"}')
                p[k] = str(v)
        if ch:
            self._touch('phases')
            self._note('set_phase', phase_id, '; '.join(ch) + (f'. {reason}' if reason else ''), source)

    def absorb_phase(self, phase_id, *, reason, source):
        """Remove a phase and extend the previous phase of the same polity over its years (logged in full)."""
        self._need(source, 'absorb_phase'); self._check_sources(source)
        p = next((x for x in self.t['phases'] if x['phase_id'] == phase_id), None)
        if not p:
            raise EditError(f'no phase {phase_id}')
        prev = [x for x in self.phases(p['polity_id']) if int(x['start']) < int(p['start'])]
        if not prev:
            raise EditError(f'{phase_id} is the first phase')
        prev = prev[-1]
        self._note('delete_row', phase_id, f'phases: {json.dumps(p, ensure_ascii=False)} (absorbed into {prev["phase_id"]}). {reason}', source)
        prev['end'] = p['end']
        self.t['phases'].remove(p)
        self._drop_scope(phase_id, f'phase absorbed into {prev["phase_id"]}')
        self._touch('phases')

    def _fit_phases(self, pid, os_, oe, ns, ne_raw, drop):
        ne = self._end(ne_raw)
        inside = [p for p in self.phases(pid) if int(p['start']) >= os_ and self._end(p['end']) <= oe]
        if not inside:
            return
        gone = [p for p in inside if self._end(p['end']) < ns or int(p['start']) > ne]
        if gone and not drop:
            raise EditError(f'{pid}: phases {[p["phase_id"] for p in gone]} would fall outside the new span; pass drop_phases=True')
        for p in gone:
            self._note('delete_row', p['phase_id'], f'phases: {json.dumps(p, ensure_ascii=False)} (outside the new span)')
            self.t['phases'].remove(p)
            self._drop_scope(p['phase_id'], 'phase removed')
            inside.remove(p)
        if not inside:
            raise EditError(f'{pid}: no phase left in the span')
        first, last = inside[0], inside[-1]
        if first['start'] != str(ns):
            self._note('set_phase', first['phase_id'], f'start {first["start"]} -> {ns}')
            first['start'] = str(ns)
        if last['end'] != ne_raw:
            self._note('set_phase', last['phase_id'], f'end {last["end"] or "∅"} -> {ne_raw or "∅"}')
            last['end'] = ne_raw
        self._touch('phases')

    # ------------------------------------------------------------ merge
    def merge(self, keep, absorb, *, reason_en, reason_zh, source):
        """Fold polity `absorb` into `keep` as further span(s) (standards §3.3 restoration).
        absorb's ID is retired with replaced_by = keep."""
        self._need(source, 'merge'); self._check_sources(source)
        K, A = self.polity(keep), self.polity(absorb)
        a_spans = self.spans(absorb)
        k_range = (self.spans(keep)[0]['start'], self.spans(keep)[-1]['end'])
        a_range = (a_spans[0]['start'], a_spans[-1]['end'])
        a_label = self.label(absorb)
        # spans
        for s in a_spans:
            s['polity_id'] = keep
        self._renumber_spans(keep)
        # phases (new IDs under keep) + their ratings/measures
        moved = []
        for p in sorted((p for p in self.t['phases'] if p['polity_id'] == absorb), key=lambda p: int(p['start'])):
            new = self.next_phase_id(keep)
            old = p['phase_id']
            p['phase_id'], p['polity_id'] = new, keep
            self._rename_scope(old, new)
            moved.append(f'{old}->{new}')
            self._note('rekey_phase', f'{old}->{new}', 'merge')
        self._touch('phases')
        # rulers
        nr = 0
        for r in self.t['rulers']:
            if r['polity_id'] == absorb:
                r['polity_id'] = keep; nr += 1
        self._touch('rulers')
        # attributes
        k_attrs = [r for r in self.t['polity_attributes'] if r['polity_id'] == keep]
        sig = lambda r: (r['attribute'], r['value_id'], r['role'], r['scope'])
        k_whole = {sig(r): r for r in k_attrs if not r['start'] and not r['end']}
        dropped = 0
        for r in [r for r in self.t['polity_attributes'] if r['polity_id'] == absorb]:
            whole = not r['start'] and not r['end']
            if whole and sig(r) in k_whole:
                self.t['polity_attributes'].remove(r); dropped += 1        # same value already covers both spans
                continue
            if whole:
                r['start'], r['end'] = a_range
                # keep's whole-polity rows for this attribute must now be limited to keep's own period
                for kr in k_attrs:
                    if kr['attribute'] == r['attribute'] and not kr['start'] and not kr['end'] and sig(kr) != sig(r):
                        kr['start'], kr['end'] = k_range
                        self._note('set_attribute', keep, f'{kr["attribute"]} {kr["value_id"]} limited to {k_range[0]}–{k_range[1] or "present"}')
            r['polity_id'], r['is_primary'] = keep, 'false'
            self._note('move_attribute', f'{absorb}->{keep}', f'{r["attribute"]} {r["value_id"]} {r["start"]}–{r["end"] or "present"}')
        self._touch('polity_attributes')
        # polity-level measures: keep the peak
        km = next((m for m in self.t['measures'] if m['scope_id'] == keep), None)
        am = next((m for m in self.t['measures'] if m['scope_id'] == absorb), None)
        if am:
            if km:
                for pre, v, y in (('area', 'area_kkm2', 'area_year'), ('population', 'population_m', 'population_year')):
                    if am[v] and (not km[v] or float(am[v]) > float(km[v])):
                        self._note('set_measure', keep, f'{v} {km[v] or "∅"} -> {am[v]} (peak from {absorb})')
                        km[v], km[y] = am[v], am[y]
                        for c in ('method', 'source', 'certainty'):          # v1.7: the value keeps its provenance
                            km[f'{pre}_{c}'] = am.get(f'{pre}_{c}', '')
                self.t['measures'].remove(am)
            else:
                am['scope_id'] = keep
            self._touch('measures')
        # polity-level ratings: envelope of the two, Duration recomputed
        kr_ = next((r for r in self.t['ratings'] if r['scope_id'] == keep), None)
        ar_ = next((r for r in self.t['ratings'] if r['scope_id'] == absorb), None)
        if ar_:
            if kr_:
                for d in DIMS:
                    if d != 'dur' and GRADE_RANK[ar_[d]] > GRADE_RANK[kr_[d]]:
                        self._note('set_grade', keep, f'{d} {kr_[d]} -> {ar_[d]} (envelope with {absorb})')
                        kr_[d] = ar_[d]
                self.t['ratings'].remove(ar_)
            else:
                ar_['scope_id'] = keep
            self._touch('ratings')
        self._recompute_dur(keep)
        # names, relations, lineage, codes, notes
        for r in self.t['polity_names']:
            if r['polity_id'] == absorb:
                r['polity_id'] = keep; self._touch('polity_names')
        rel = []
        for r in self.t['relations']:
            for side in ('from_id', 'to_id'):
                if r[side] == absorb:
                    r[side] = keep; self._touch('relations')
            key = (r['from_id'], r['to_id'], r['type'], r['start'])
            if r['from_id'] != r['to_id'] and key not in {(x['from_id'], x['to_id'], x['type'], x['start']) for x in rel}:
                rel.append(r)
        self.t['relations'] = rel
        # event links (schema v1.8): re-pointed; if both polities were linked, the keep link stays and the absorbed one is logged
        ev = []
        for r in self.t['event_polities']:
            if r['polity_id'] == absorb:
                dup = next((x for x in self.t['event_polities'] if x['event_id'] == r['event_id'] and x['polity_id'] == keep), None)
                if dup:
                    self._note('delete_row', f'{r["event_id"]};{absorb}', f'event_polities {json.dumps(r, ensure_ascii=False)} '
                               f'(merge: {keep} already linked)')
                    self._touch('event_polities')
                    if r['marks'] and r['marks'] != dup['marks']:
                        self._say(f'merge: {r["event_id"]} marked {r["marks"]} of {absorb}; check the marks of {keep} ({dup["marks"] or "none"})')
                    continue
                r['polity_id'] = keep; self._touch('event_polities')
                if r['marks'] in ('start', 'end'):
                    self._say(f'merge: {r["event_id"]} marked the {r["marks"]} of {absorb}; now a span boundary of {keep}? (V34)')
            ev.append(r)
        self.t['event_polities'] = ev
        # crosswalk (schema v1.10): rows move to keep (a duplicate is dropped and logged); exclusions re-pointed to keep
        cw_keep = {x['cliopatria_name'] for x in self.t['crosswalk_cliopatria'] if x['polity_id'] == keep}
        for r in [x for x in self.t['crosswalk_cliopatria'] if x['polity_id'] == absorb]:
            if r['cliopatria_name'] in cw_keep:
                self.t['crosswalk_cliopatria'].remove(r)
                self._note('delete_row', f'{absorb};{r["cliopatria_name"]}', f'crosswalk_cliopatria {json.dumps(r, ensure_ascii=False)} (merge: {keep} already has it)')
            else:
                r['polity_id'] = keep
            self._touch('crosswalk_cliopatria')
        for r in self.t['exclusions']:
            if r['related_polity_id'] == absorb:
                r['related_polity_id'] = keep; self._touch('exclusions')
        # flags (schema v1.9): rows move to keep; the primary is recomputed (most years)
        if any(r['polity_id'] == absorb for r in self.t['flags']):
            for r in self.t['flags']:
                if r['polity_id'] == absorb:
                    r['polity_id'] = keep
            self._touch('flags')
            self._recompute_flag_primary(keep)
        # union memberships (S367 fix of S286 §8): only the rows of `keep` and `absorb` are touched. The absorbed rows move to
        # `keep`; a duplicate (same union and start) is dropped; ranges of `keep` in one union that now touch are joined
        # (e.g. a split undone by a merge). Rows of every other polity stay exactly as they were.
        others, mine = [], []
        for r in self.t['union_members']:
            if r['polity_id'] == absorb:
                r['polity_id'] = keep; self._touch('union_members')
            if r['polity_id'] != keep:
                others.append(r)
            elif (r['union_id'], r['start']) not in {(x['union_id'], x['start']) for x in mine}:
                mine.append(r)
            else:
                self._touch('union_members')
        mine.sort(key=lambda r: (r['union_id'], int(r['start'])))
        joined = []
        for r in mine:
            q = joined[-1] if joined else None
            if q and q['union_id'] == r['union_id'] and q['end'] and int(q['end']) in (int(r['start']), int(r['start']) - 1):
                q['end'] = r['end']; self._touch('union_members')
                self._note('join_union_member', f'{q["union_id"]};{keep}', f'{q["start"]}–{q["end"] or "present"} (merge)')
            else:
                joined.append(r)
        self.t['union_members'] = others + joined
        if not K['lineage_id'] and A['lineage_id']:
            K['lineage_id'] = A['lineage_id']
        codes = K['present_day_codes'].split(';')
        for c in A['present_day_codes'].split(';'):
            if c not in codes:
                codes.append(c)
        K['present_day_codes'] = ';'.join(codes)
        if A['region_id'] != K['region_id']:
            self._say(f'merge {absorb} into {keep}: regions differ ({A["region_id"]} kept as {K["region_id"]})')
        for c in ('note_en', 'note_zh'):
            if A[c]:
                K[c] = (K[c] + ' ' if K[c] else '') + A[c]
        self.t['polities'].remove(A)
        self.t['retired_ids'].append({'id': absorb, 'replaced_by': keep, 'reason_en': reason_en, 'reason_zh': reason_zh,
                                      'session': self.session})
        self._touch('polities', 'retired_ids')
        self._note('merge', f'{absorb}->{keep}',
                   f'{a_label} ({a_range[0]}–{a_range[1] or "present"}) folded into {self.label(keep)} as a further span; '
                   f'{len(moved)} phases, {nr} rulers moved; {dropped} duplicate attribute rows dropped. {reason_en}', source)
        self._report_rulers(keep)

    # ------------------------------------------------------------ split
    def split(self, pid, at, *, new, old=None, rulers_to_new=None, rulers_to_old=None, reason_en, reason_zh, source,
              link='succeeded_by', lineage=KEEP):
        """Split polity `pid` at year `at`: pid ends in `at`, a new polity starts in `at` (standards §6: a successor may
        start in the year its predecessor ends). `new` = dict of polities.csv fields for the new polity (name_en and
        name_zh required; anything omitted is copied). `old` = field changes for the existing polity.
        Rulers starting in or after `at` move, unless listed in rulers_to_old; rulers_to_new forces a move.
        Returns the new polity ID."""
        self._need(source, 'split'); self._check_sources(source)
        P = self.polity(pid)
        if 'name_en' not in new or 'name_zh' not in new:
            raise EditError('split: new needs name_en and name_zh')
        sp = self.spans(pid)
        cut = [s for s in sp if int(s['start']) < at <= self._end(s['end'])]
        at_gap = not cut and any(int(s['start']) == at for s in sp[1:])   # split where a later span begins (after a gap)
        if not cut and not at_gap:
            raise EditError(f'{pid}: {at} is neither inside a span nor the start of a later span')
        cut = cut[0] if cut else None
        nid = self.next_polity_id()
        NP = dict(P); NP.update({'polity_id': nid, 'lineage_id': P['lineage_id'] if lineage is KEEP else (lineage or '')})
        NP.update(new)
        if 'founder_en' not in new:
            NP['founder_en'] = NP['founder_zh'] = ''
        self.t['polities'].append(NP)
        if old:
            P.update(old)
        if lineage is not KEEP:
            P['lineage_id'] = lineage or ''
        # spans
        later = [s for s in sp if int(s['start']) > at] if cut else [s for s in sp if int(s['start']) >= at]
        if cut:
            self.t['spans'].append({**cut, 'polity_id': nid, 'span_no': '1', 'start': str(at), 'start_precision': '',
                                    'source': source})
            cut['end'], cut['end_precision'], cut['source'] = str(at), '', source
        for s in later:
            s['polity_id'] = nid
        self._renumber_spans(pid); self._renumber_spans(nid)
        # phases
        for p in self.phases(pid):
            ps, pe = int(p['start']), self._end(p['end'])
            if ps >= at:
                newid = self.next_phase_id(nid)
                self._note('rekey_phase', f'{p["phase_id"]}->{newid}', 'split')
                self._rename_scope(p['phase_id'], newid)
                p['phase_id'], p['polity_id'] = newid, nid
            elif pe > at:      # crosses the cut: duplicate
                newid = self.next_phase_id(nid)
                q = dict(p); q.update({'phase_id': newid, 'polity_id': nid, 'start': str(at)})
                self.t['phases'].append(q)
                for n in ('ratings', 'measures'):
                    for r in [r for r in self.t[n] if r['scope_id'] == p['phase_id']]:
                        self.t[n].append({**r, 'scope_id': newid})
                self._note('split_phase', f'{p["phase_id"]};{newid}', f'{p["start"]}–{p["end"] or "present"} cut at {at}')
                p['end'] = str(at)
        old_ph, new_ph = self.phases(pid), self.phases(nid)
        if cut and old_ph and old_ph[-1]['end'] != str(at):
            old_ph[-1]['end'] = str(at)
        if cut and new_ph and new_ph[0]['start'] != str(at):
            new_ph[0]['start'] = str(at)
        if not old_ph or not new_ph:
            raise EditError(f'split {pid} at {at}: each side needs at least one phase')
        self._touch('phases')
        # rulers
        rto_new, rto_old = set(rulers_to_new or []), set(rulers_to_old or [])
        nr = 0
        for r in self.rulers(pid):
            s = int(r['start']) if r['start'] else int(r['end'])
            if r['ruler_id'] in rto_new or (s >= at and r['ruler_id'] not in rto_old):
                r['polity_id'] = nid; nr += 1
        self._touch('rulers')
        # attributes
        for r in [r for r in self.t['polity_attributes'] if r['polity_id'] == pid]:
            s = int(r['start']) if r['start'] else None
            e = self._end(r['end']) if r['end'] else None
            if s is None and e is None:
                self.t['polity_attributes'].append({**r, 'polity_id': nid})
            elif s is not None and s >= at:
                r['polity_id'] = nid
            elif e is None or e > at:
                self.t['polity_attributes'].append({**r, 'polity_id': nid, 'start': str(at)})
                r['end'] = str(at)
        self._touch('polity_attributes')
        # personal-union memberships (schema v1.5)
        for r in [r for r in self.t['union_members'] if r['polity_id'] == pid]:
            s, e = int(r['start']), self._end(r['end'])
            if s >= at:
                r['polity_id'] = nid
            elif e > at:
                self.t['union_members'].append({**r, 'polity_id': nid, 'start': str(at)})
                r['end'] = str(at)
            self._touch('union_members')
        # flags (schema v1.9): rows from `at` move; a row crossing `at` is split (the year of change is shared)
        for r in [r for r in self.t['flags'] if r['polity_id'] == pid]:
            s_, e_ = int(r['start']), self._end(r['end'])
            if s_ >= at:
                r['polity_id'] = nid
            elif e_ > at:
                self.t['flags'].append({**r, 'polity_id': nid, 'start': str(at), 'start_precision': ''})
                r['end'] = str(at); r['end_precision'] = ''
            self._touch('flags')
        if any(r['polity_id'] in (pid, nid) for r in self.t['flags']):
            self._recompute_flag_primary(pid); self._recompute_flag_primary(nid)
        # crosswalk (schema v1.10): rows stay with pid; reported for review (set_crosswalk for nid)
        for r in self.t['crosswalk_cliopatria']:
            if r['polity_id'] == pid:
                self._say(f'split: Cliopatria crosswalk {r["cliopatria_name"]!r} ({r["relation"]}) stays with {pid}; add a row for {nid}?')
        # event links (schema v1.8): stay with pid; links of events from `at` on are reported for review (move with link_event)
        ev_start = {e['event_id']: int(e['start']) for e in self.t['events']}
        for r in self.t['event_polities']:
            if r['polity_id'] == pid and ev_start.get(r['event_id'], -10 ** 6) >= at:
                self._say(f'split: event {r["event_id"]} ({ev_start[r["event_id"]]}) is linked to {pid}; move it to {nid}?')
        # polity-level ratings and measures: copied, to be re-rated
        for n in ('ratings', 'measures'):
            for r in [r for r in self.t[n] if r['scope_id'] == pid]:
                self.t[n].append({**r, 'scope_id': nid})
                self._touch(n)
        self._recompute_dur(pid); self._recompute_dur(nid)
        if link:
            self.t['relations'].append({'from_id': pid, 'to_id': nid, 'type': link, 'start': '', 'end': '',
                                        'certainty': '', 'source': source, 'note_en': '', 'note_zh': ''})
            self._touch('relations')
        self._touch('polities')
        self._note('split', f'{pid}->{nid}', f'{self.label(pid)} split at {at}{" (start of a later span)" if not cut else ""}: {self.label(nid)} ({at}–{self.spans(nid)[-1]["end"] or "present"}) '
                   f'is a new polity; {len(new_ph)} phases, {nr} rulers moved; polity-level grades copied (re-rate). {reason_en}', source)
        self._say(f'{nid} {self.label(nid)}: polity-level grades and measures copied from {pid}; review them')
        self._report_rulers(pid); self._report_rulers(nid)
        return nid

    # ------------------------------------------------------------ polities
    def set_polity(self, pid, *, source, **fields):
        self._need(source, 'set_polity'); self._check_sources(source)
        P = self.polity(pid)
        ch = []
        for k, v in fields.items():
            if k not in self.cols['polities'] or k == 'polity_id':
                raise EditError(f'set_polity: unknown or fixed column {k}')
            if P[k] != v:
                ch.append(f'{k} {P[k] or "∅"} -> {v or "∅"}')
                P[k] = v
        if ch:
            self._touch('polities')
            self._note('set_polity', pid, f'{self.label(pid)}: ' + '; '.join(ch), source)

    def add_polity(self, *, fields, spans, phases, ratings, attributes=(), source, reason_en=''):
        """Add a new polity. fields: polities.csv columns (polity_id assigned). spans: list of dicts (start, end, …).
        phases: list of dicts (name_en, start, end, …), IDs assigned. ratings: dict of the nine grades (polity row,
        method/rubric_version default to manual / current)."""
        self._need(source, 'add_polity'); self._check_sources(source)
        nid = self.next_polity_id()
        row = {c: '' for c in self.cols['polities']}; row.update(fields); row['polity_id'] = nid
        row.setdefault('evidence_tier', 'A')
        self.t['polities'].append(row)
        for i, s in enumerate(spans, 1):
            self.t['spans'].append({**{c: '' for c in self.cols['spans']}, **{k: str(v) for k, v in s.items()},
                                    'polity_id': nid, 'span_no': str(i), 'source': s.get('source', source)})
        for p in phases:
            self.t['phases'].append({**{c: '' for c in self.cols['phases']}, **{k: str(v) for k, v in p.items()},
                                     'polity_id': nid, 'phase_id': self.next_phase_id(nid)})
        rr = {c: '' for c in self.cols['ratings']}; rr.update(ratings)
        rr.update({'scope_id': nid, 'method': ratings.get('method', 'manual'),
                   'rubric_version': ratings.get('rubric_version', '1.1')})
        rr['dur'] = grade(self.age(nid), DUR_T)
        self.t['ratings'].append(rr)
        for a in attributes:
            self.t['polity_attributes'].append({**{c: '' for c in self.cols['polity_attributes']}, 'is_primary': 'true',
                                                **a, 'polity_id': nid, 'source': a.get('source', source)})
        self._touch('polities', 'spans', 'phases', 'ratings', 'polity_attributes')
        self._note('add_polity', nid, f'{self.label(nid)} {spans[0]["start"]}–{spans[-1].get("end", "") or "present"}. {reason_en}', source)
        return nid

    def remove_polity(self, pid, *, reason_en, reason_zh, source):
        """Exclude a polity that fails the inclusion criteria (§2). Every row belonging to it is deleted and logged in full
        (polity, spans, phases, ratings, measures, attributes, names, rulers, relations); the ID is retired with no replacement.
        S552 (schema v1.35): then record it in exclusions.csv (add_exclusion) and point the ID there (set_retired)."""
        self._need(source, 'remove_polity'); self._check_sources(source)
        label = self.label(pid)
        P = self.polity(pid)
        phase_ids = {p['phase_id'] for p in self.t['phases'] if p['polity_id'] == pid}
        for name, test in (('spans', lambda r: r['polity_id'] == pid), ('phases', lambda r: r['polity_id'] == pid),
                           ('ratings', lambda r: r['scope_id'] == pid or r['scope_id'] in phase_ids),
                           ('measures', lambda r: r['scope_id'] == pid or r['scope_id'] in phase_ids),
                           ('polity_attributes', lambda r: r['polity_id'] == pid), ('polity_names', lambda r: r['polity_id'] == pid),
                           ('rulers', lambda r: r['polity_id'] == pid),
                           ('relations', lambda r: pid in (r['from_id'], r['to_id'])),
                           ('union_members', lambda r: r['polity_id'] == pid),
                           ('event_polities', lambda r: r['polity_id'] == pid),
                           ('flags', lambda r: r['polity_id'] == pid),
                           ('crosswalk_cliopatria', lambda r: r['polity_id'] == pid)):
            gone = [r for r in self.t[name] if test(r)]
            for r in gone:
                self._note('delete_row', pid, f'{name}: {json.dumps(r, ensure_ascii=False)} (polity removed)')
            self.t[name] = [r for r in self.t[name] if not test(r)]
            if gone:
                self._touch(name)
        self._note('delete_row', pid, f'polities: {json.dumps(P, ensure_ascii=False)} (polity removed)')
        self.t['polities'].remove(P)
        self.t['retired_ids'].append({'id': pid, 'replaced_by': '', 'reason_en': reason_en, 'reason_zh': reason_zh, 'session': self.session})
        self._touch('polities', 'retired_ids')
        self._note('remove_polity', pid, f'{label} removed. {reason_en}', source)
        linked = {r['event_id'] for r in self.t['event_polities']}
        for e in self.t['events']:
            if e['event_id'] not in linked:
                self._say(f'{e["event_id"]} {e["name_en"]} is now linked to no polity (V33): link it elsewhere or delete_event()')

    def set_retired(self, rid, *, replaced_by, reason, source=''):
        """Point a retired ID at the row that now holds its record (schema v1.35, S552): for a removed polity, the
        exclusions.csv row that lists it (X…), or the polity it became part of (P…). Old links follow it."""
        r = next((x for x in self.t['retired_ids'] if x['id'] == rid), None)
        if r is None:
            raise EditError(f'set_retired: {rid} is not retired')
        known = {p['polity_id'] for p in self.t['polities']} | {x['exclusion_id'] for x in self.t['exclusions']}
        if replaced_by and replaced_by not in known:
            raise EditError(f'set_retired: {replaced_by} is neither a polity nor an exclusion')
        if r['replaced_by'] != replaced_by:
            old, r['replaced_by'] = r['replaced_by'], replaced_by
            self._touch('retired_ids')
            self._note('set_retired', rid, f'replaced_by {old or "∅"} -> {replaced_by or "∅"}. {reason}', source)

    # ------------------------------------------------------------ rulers
    def move_rulers(self, ids, to_pid, *, reason, source):
        self._need(source, 'move_rulers'); self._check_sources(source); self.polity(to_pid)
        for r in self.t['rulers']:
            if r['ruler_id'] in ids:
                self._note('move_ruler', r['ruler_id'], f'{r["name_en"]}: {r["polity_id"]} -> {to_pid}. {reason}', source)
                r['polity_id'] = to_pid
        self._touch('rulers')

    def set_ruler(self, rid, *, source, reason='', **fields):
        self._need(source, 'set_ruler'); self._check_sources(source)
        r = next((r for r in self.t['rulers'] if r['ruler_id'] == rid), None)
        if not r:
            raise EditError(f'no ruler {rid}')
        ch = []
        for k, v in fields.items():
            if k not in self.cols['rulers'] or k in ('ruler_id', 'source'):
                raise EditError(f'set_ruler: unknown or fixed column {k}')
            if r[k] != str(v):
                ch.append(f'{k} {r[k] or "∅"} -> {v if v != "" else "∅"}')
                r[k] = str(v)
        r['source'] = source
        self._touch('rulers')
        self._note('set_ruler' if ch else 'verify_ruler', rid, f'{r["name_en"]}: ' + ('; '.join(ch) or 'confirmed') + (f'. {reason}' if reason else ''), source)

    def add_ruler(self, polity_id, *, role, title_id, name_en, name_zh, start='', end='', source, reason='', **fields):
        """Add a ruler row (next free ruler ID). Other columns (precision, is_acting, certainty, notes) via keywords.
        S448 (standards v1.70 A.1): the remark goes to note_en/note_zh, the citation to source_note_en/source_note_zh."""
        self._need(source, 'add_ruler'); self._check_sources(source); self.polity(polity_id)
        rid = self.next_ruler_id()
        row = {c: '' for c in self.cols['rulers']}
        row.update({'ruler_id': rid, 'polity_id': polity_id, 'role': role, 'title_id': title_id, 'name_en': name_en,
                    'name_zh': name_zh, 'start': str(start), 'end': str(end), 'is_acting': 'false', 'source': source})
        for k, v in fields.items():
            if k not in row:
                raise EditError(f'add_ruler: unknown column {k}')
            row[k] = str(v)
        self.t['rulers'].append(row)
        self._touch('rulers')
        self._note('add_ruler', rid, f'{name_en} ({role}, {polity_id}) {start}–{end}' + (f'. {reason}' if reason else ''), source)
        return rid

    def rename_ruler(self, rid, *, source='', reason='', **fields):
        """Change a ruler's name, alternative name or note without touching the row's `source` (which records a
        checked fact). Without a source the change is logged as mechanical (e.g. moving bracketed text, schema v1.3)."""
        if source:
            self._check_sources(source)
        r = next((r for r in self.t['rulers'] if r['ruler_id'] == rid), None)
        if not r:
            raise EditError(f'no ruler {rid}')
        ch = []
        for k, v in fields.items():
            if k not in ('name_en', 'name_zh', 'alt_name_en', 'alt_name_zh', 'note_en', 'note_zh'):
                raise EditError(f'rename_ruler: {k} is not a name or note column')
            if r[k] != v:
                ch.append(f'{k} {r[k] or "∅"} -> {v or "∅"}')
                r[k] = v
        if ch:
            self._touch('rulers')
            self._note('rename_ruler', rid, '; '.join(ch) + (f'. {reason}' if reason else ''), source)

    def delete_ruler(self, rid, *, reason, source):
        self._need(source, 'delete_ruler'); self._check_sources(source)
        r = next((r for r in self.t['rulers'] if r['ruler_id'] == rid), None)
        if not r:
            raise EditError(f'no ruler {rid}')
        self.t['rulers'].remove(r)
        self._touch('rulers')
        self._note('delete_ruler', rid, f'{json.dumps(r, ensure_ascii=False)}. {reason}', source)

    # ------------------------------------------------------------ names, relations, lineages
    def add_name(self, pid, name_type, name_en, name_zh, *, start='', end='', source, note_en='', note_zh=''):
        self._need(source, 'add_name'); self._check_sources(source); self.polity(pid)
        self.t['polity_names'].append({'polity_id': pid, 'name_type': name_type, 'name_en': name_en, 'name_zh': name_zh,
                                       'start': str(start), 'end': str(end), 'source': source, 'note_en': note_en, 'note_zh': note_zh})
        self._touch('polity_names')
        self._note('add_name', pid, f'{name_type}: {name_en} / {name_zh} {start}–{end}', source)

    def set_name(self, pid, name_type, name_en, name_zh, *, start='', end='', source, reason='', **fields):
        """Change one polity_names row, found by polity, type, both names, start and end (S367). Fields: any column except
        polity_id; the source of the row is replaced by `source` only if `source` is passed in fields as 'row_source'."""
        self._need(source, 'set_name'); self._check_sources(source)
        hits = [r for r in self.t['polity_names'] if (r['polity_id'], r['name_type'], r['name_en'], r['name_zh'], r['start'], r['end'])
                == (pid, name_type, name_en, name_zh, str(start), str(end))]
        if len(hits) != 1:
            raise EditError(f'set_name: {len(hits)} rows match {pid} {name_type} {name_en!r} {start}–{end} (need exactly 1)')
        r, ch = hits[0], []
        if 'row_source' in fields:
            fields['source'] = fields.pop('row_source')
        for k, v in fields.items():
            if k not in self.cols['polity_names'] or k == 'polity_id':
                raise EditError(f'set_name: unknown or fixed column {k}')
            if r[k] != str(v):
                ch.append(f'{k} {r[k] or "∅"} -> {v if v != "" else "∅"}'); r[k] = str(v)
        if ch:
            self._touch('polity_names')
            self._note('set_name', pid, f'{name_type} {name_en} / {name_zh}: ' + '; '.join(ch) + (f'. {reason}' if reason else ''), source)

    def add_relation(self, from_id, to_id, rtype, *, start='', end='', certainty='', source, note_en='', note_zh=''):
        self._need(source, 'add_relation'); self._check_sources(source); self.polity(from_id); self.polity(to_id)
        key = (from_id, to_id, rtype, str(start))
        if any((r['from_id'], r['to_id'], r['type'], r['start']) == key for r in self.t['relations']):
            return
        self.t['relations'].append({'from_id': from_id, 'to_id': to_id, 'type': rtype, 'start': str(start), 'end': str(end),
                                    'certainty': certainty, 'source': source, 'note_en': note_en, 'note_zh': note_zh})
        self._touch('relations')
        self._note('add_relation', f'{from_id}->{to_id}', f'{rtype} {start}–{end}', source)

    def add_lineage(self, name_en, name_zh, members, *, source, note_en='', note_zh=''):
        self._need(source, 'add_lineage'); self._check_sources(source)
        lid = self.next_lineage_id()
        self.t['lineages'].append({'lineage_id': lid, 'name_en': name_en, 'name_zh': name_zh, 'note_en': note_en, 'note_zh': note_zh})
        for pid in members:
            P = self.polity(pid)
            if P['lineage_id'] and P['lineage_id'] != lid:
                raise EditError(f'{pid} already belongs to {P["lineage_id"]}')
            P['lineage_id'] = lid
        self._touch('lineages', 'polities')
        self._note('add_lineage', lid, f'{name_en} / {name_zh}: {";".join(members)}', source)
        return lid

    # ------------------------------------------------------------ personal unions (schema v1.5, standards v1.15)
    def add_union(self, name_en, name_zh, members, *, source, note_en='', note_zh=''):
        """A named personal union. members: [(polity_id, start, end)] or [(polity_id, start, end, note_en, note_zh)];
        end '' = present. Each range must lie inside that polity's spans (V21)."""
        self._need(source, 'add_union'); self._check_sources(source)
        uid = self.next_union_id()
        self.t['unions'].append({'union_id': uid, 'name_en': name_en, 'name_zh': name_zh, 'note_en': note_en, 'note_zh': note_zh})
        self._touch('unions')
        self._note('add_union', uid, f'{name_en} / {name_zh}', source)
        for m in members:
            self.add_union_member(uid, *m, source=source)
        return uid

    def add_union_member(self, uid, pid, start, end='', note_en='', note_zh='', *, source):
        self._need(source, 'add_union_member'); self._check_sources(source); self.polity(pid)
        if not any(u['union_id'] == uid for u in self.t['unions']):
            raise EditError(f'union {uid} not found')
        self.t['union_members'].append({'union_id': uid, 'polity_id': pid, 'start': str(start), 'end': str(end),
                                        'source': source, 'note_en': note_en, 'note_zh': note_zh})
        self._touch('union_members')
        self._note('add_union_member', f'{uid};{pid}', f'{start}–{end or "present"}', source)

    # ------------------------------------------------------------ measures and administered territories (v1.7, S73)
    MEASURE_FIELDS = ('area_kkm2', 'area_year', 'area_method', 'area_source', 'area_certainty', 'population_m', 'population_year',
                      'population_method', 'population_source', 'population_certainty', 'note_en', 'note_zh')

    def set_measure(self, scope, *, source='', reason='', **fields):
        """Create or change the measures row of a polity or phase (standards §7b). A value with a method other than
        `legacy` needs its own `<name>_source` (checked by V26); `source` is the log's source for the change."""
        if not any(r['polity_id'] == scope for r in self.t['polities']) and not any(r['phase_id'] == scope for r in self.t['phases']):
            raise EditError(f'set_measure: {scope} is neither a polity nor a phase')
        for k in fields:
            if k not in self.MEASURE_FIELDS:
                raise EditError(f'set_measure: field {k} not allowed')
        values = [k for k in ('area_kkm2', 'population_m') if k in fields]
        if values and any(fields.get(k.split('_')[0] + '_method', '') not in ('', 'legacy') for k in values):
            self._need(source, 'set_measure')
        self._check_sources(source)
        for k in ('area_source', 'population_source'):
            if fields.get(k):
                self._check_sources(fields[k])
        m = next((r for r in self.t['measures'] if r['scope_id'] == scope), None)
        if m is None:
            m = {c: '' for c in self.cols['measures']}
            m['scope_id'] = scope
            self.t['measures'].append(m)
            ch = ['new row']
        else:
            ch = []
        for k, v in fields.items():
            if m[k] != str(v):
                ch.append(f'{k} {m[k] or "∅"} -> {v if str(v) != "" else "∅"}')
                m[k] = str(v)
        if ch:
            self._touch('measures')
            self._note('set_measure', scope, '; '.join(ch) + (f'. {reason}' if reason else ''), source)

    def delete_measure(self, scope, *, reason, source=''):
        """Remove a measures row (e.g. a polity row retired once every phase has its own; S72 D9). Logged in full."""
        m = next((r for r in self.t['measures'] if r['scope_id'] == scope), None)
        if m is None:
            raise EditError(f'delete_measure: no measures row for {scope}')
        self.t['measures'].remove(m)
        self._touch('measures')
        self._note('delete_row', scope, f'measures {json.dumps(m, ensure_ascii=False)}. {reason}', source)

    def next_admin_id(self):
        used = [int(r['admin_id'][1:]) for r in self.t['administrations']] + \
               [int(r['id'][1:]) for r in self.t['retired_ids'] if re.fullmatch(r'A\d{4}', r['id'])]
        return f'A{max(used, default=0) + 1:04d}'

    def add_administration(self, *, name_en, type, start, admin_polity_ids, source, end='', name_zh='', **fields):
        """Add a non-polity territory (schema v1.7 §2.15; S72 D13). `admin_polity_ids` lists the effective administrator first."""
        self._need(source, 'add_administration'); self._check_sources(source)
        ids = [q for q in (admin_polity_ids.split(';') if isinstance(admin_polity_ids, str) else list(admin_polity_ids)) if q]
        if not ids and type != 'international_administration':
            raise EditError('add_administration: an administering polity is required unless type is international_administration (schema v1.14)')
        for q in ids:
            self.polity(q)
        if fields.get('native_polity_id'):
            self.polity(fields['native_polity_id'])
        allowed = {'start_precision', 'end_precision', 'native_polity_id', 'present_day_codes', 'wikidata', 'certainty', 'note_en', 'note_zh'}
        bad = set(fields) - allowed
        if bad:
            raise EditError(f'add_administration: fields not allowed: {sorted(bad)}')
        aid = self.next_admin_id()
        row = {c: '' for c in self.cols['administrations']}
        row.update({'admin_id': aid, 'name_en': name_en, 'name_zh': name_zh, 'type': type, 'start': str(start), 'end': str(end),
                    'admin_polity_ids': ';'.join(ids), 'source': source, **{k: str(v) for k, v in fields.items()}})
        self.t['administrations'].append(row)
        self._touch('administrations')
        self._note('add_administration', aid, f'{name_en} ({type}) {start}–{end or "present"} by {";".join(ids)}', source)
        return aid

    def set_administration(self, aid, *, source, reason='', **fields):
        """Change fields of an administration (S529). Same fields as add_administration, plus the names, years and type."""
        self._need(source, 'set_administration'); self._check_sources(source)
        a = next((r for r in self.t['administrations'] if r['admin_id'] == aid), None)
        if a is None:
            raise EditError(f'no administration {aid}')
        allowed = {'name_en', 'name_zh', 'type', 'start', 'end', 'start_precision', 'end_precision', 'native_polity_id',
                   'present_day_codes', 'wikidata', 'certainty', 'note_en', 'note_zh'}
        bad = set(fields) - allowed
        if bad:
            raise EditError(f'set_administration: fields not allowed: {sorted(bad)}')
        if fields.get('native_polity_id'):
            self.polity(fields['native_polity_id'])
        changes = []
        for k, v in fields.items():
            if a[k] != str(v):
                changes.append(f'{k} {a[k]!r} -> {str(v)!r}'); a[k] = str(v)
        if changes:
            self._touch('administrations')
            self._note('set_administration', aid, '; '.join(changes) + (f'. {reason}' if reason else ''), source)

    # ------------------------------------------------------------ events (schema v1.8, standards v1.31 §4a; S76)
    EVENT_FIELDS = ('name_en', 'name_zh', 'type', 'start', 'end', 'start_precision', 'end_precision', 'start_month', 'start_day',
                    'place_id', 'wikidata', 'certainty', 'source', 'note_en', 'note_zh')

    def event(self, eid):
        for r in self.t['events']:
            if r['event_id'] == eid:
                return r
        raise EditError(f'no event {eid}')

    def next_event_id(self):
        used = [int(r['event_id'][1:]) for r in self.t['events']] + \
               [int(r['id'][1:]) for r in self.t['retired_ids'] if re.fullmatch(r'E\d{5}', r['id'])]
        return f'E{max(used, default=0) + 1:05d}'

    def _check_event_type(self, t):
        lv = {x['id']: x['level'] for x in self.t['vocab/event_types']}
        if lv.get(t) != 'type':
            raise EditError(f'event type {t!r} is not a type in vocab/event_types.csv (families cannot be used)')

    def add_event(self, *, name_en, name_zh, type, start, end=KEEP, note_en, note_zh='', source, links, **fields):
        """Add a named event (standards §4a) and its polity links in one step. `end` defaults to `start` (a one-year event);
        pass end='' for an ongoing event. `links` = [(polity_id, role, marks, note_en, note_zh)], the last three optional:
        role 'party' or 'affected'; marks '', 'start', 'end' or 'phase' (checked by V34). Returns the new event ID."""
        self._need(source, 'add_event'); self._check_sources(source); self._check_event_type(type)
        bad = set(fields) - set(self.EVENT_FIELDS)
        if bad:
            raise EditError(f'add_event: fields not allowed: {sorted(bad)}')
        if fields.get('place_id') and fields['place_id'] not in {t['id'] for t in self.t['vocab/places']}:
            raise EditError(f'add_event: unknown place {fields["place_id"]!r}: add it first with add_term("places", …)')
        if not links:
            raise EditError('add_event: an event needs at least one polity link (V33)')
        eid = self.next_event_id()
        row = {c: '' for c in self.cols['events']}
        row.update({'event_id': eid, 'name_en': name_en, 'name_zh': name_zh, 'type': type, 'start': str(start),
                    'end': str(start) if end is KEEP else str(end), 'source': source, 'note_en': note_en, 'note_zh': note_zh,
                    **{k: str(v) for k, v in fields.items()}})
        self.t['events'].append(row)
        self._touch('events')
        self._note('add_event', eid, f'{name_en} / {name_zh} ({type}) {row["start"]}–{row["end"] or "present"}', source)
        for ln in links:
            self.link_event(eid, *ln, source=source)
        return eid

    def set_event(self, eid, *, source, reason='', **fields):
        self._need(source, 'set_event'); self._check_sources(source)
        e = self.event(eid)
        bad = set(fields) - set(self.EVENT_FIELDS)
        if bad:
            raise EditError(f'set_event: fields not allowed: {sorted(bad)}')
        if 'type' in fields:
            self._check_event_type(fields['type'])
        changes = []
        for k, v in fields.items():
            if e[k] != str(v):
                changes.append(f'{k} {e[k]!r} -> {str(v)!r}'); e[k] = str(v)
        if changes:
            self._touch('events')
            self._note('set_event', eid, '; '.join(changes) + (f'. {reason}' if reason else ''), source)

    def link_event(self, eid, pid, role='party', marks='', note_en='', note_zh='', *, source):
        """Link an event to a polity, or update an existing link's role, marks and note."""
        self._need(source, 'link_event'); self._check_sources(source)
        self.event(eid); self.polity(pid)
        if role not in ('party', 'affected') or marks not in ('', 'start', 'end', 'phase'):
            raise EditError(f'link_event: role {role!r} / marks {marks!r} not allowed')
        r = next((x for x in self.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid), None)
        new = {'event_id': eid, 'polity_id': pid, 'role': role, 'marks': marks, 'note_en': note_en, 'note_zh': note_zh}
        if r:
            old = dict(r); r.update(new)
            detail = f'link updated: {json.dumps(old, ensure_ascii=False)} -> role {role}, marks {marks or "none"}'
        else:
            self.t['event_polities'].append(new)
            detail = f'{self.label(pid)}: {role}' + (f', marks {marks}' if marks else '')
        self._touch('event_polities')
        self._note('link_event', f'{eid};{pid}', detail, source)

    def unlink_event(self, eid, pid, *, reason, source=''):
        r = next((x for x in self.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid), None)
        if r is None:
            raise EditError(f'unlink_event: {eid} is not linked to {pid}')
        self.t['event_polities'].remove(r)
        self._touch('event_polities')
        self._note('delete_row', f'{eid};{pid}', f'event_polities {json.dumps(r, ensure_ascii=False)}. {reason}', source)
        if not any(x['event_id'] == eid for x in self.t['event_polities']):
            self._say(f'{eid} is now linked to no polity (V33): link it elsewhere or delete_event()')

    def delete_event(self, eid, *, reason_en, reason_zh='', source=''):
        """Delete an event and its links (logged in full); the ID is retired, never reused."""
        e = self.event(eid)
        for r in [x for x in self.t['event_polities'] if x['event_id'] == eid]:
            self.t['event_polities'].remove(r)
            self._note('delete_row', f'{eid};{r["polity_id"]}', f'event_polities {json.dumps(r, ensure_ascii=False)} (event deleted)', source)
        self.t['events'].remove(e)
        self.t['retired_ids'].append({'id': eid, 'replaced_by': '', 'reason_en': reason_en, 'reason_zh': reason_zh, 'session': self.session})
        self._touch('events', 'event_polities', 'retired_ids')
        self._note('delete_row', eid, f'events {json.dumps(e, ensure_ascii=False)}. {reason_en}', source)

    # ------------------------------------------------------------ flags (schema v1.9, standards v1.32 §7c; S78)
    FLAG_FIELDS = ('end', 'start_precision', 'end_precision', 'commons_file', 'name_en', 'name_zh', 'evidence', 'certainty',
                   'source', 'note_en', 'note_zh')

    def _flag(self, pid, start):
        r = next((x for x in self.t['flags'] if x['polity_id'] == pid and x['start'] == str(start)), None)
        if r is None:
            raise EditError(f'no flag row for {pid} starting {start}')
        return r

    def _recompute_flag_primary(self, pid):
        """§7c: the primary flag is the row covering most years (earliest on ties)."""
        rows = [r for r in self.t['flags'] if r['polity_id'] == pid]
        if not rows:
            return
        best = max(rows, key=lambda r: (era_years(int(r['start']), self._end(r['end'])), -int(r['start'])))
        for r in rows:
            v = 'true' if r is best else 'false'
            if r['is_primary'] != v:
                r['is_primary'] = v; self._touch('flags')

    def add_flag(self, pid, *, start, commons_file, evidence, source, end='', **fields):
        """Add a dated principal-flag row (standards §7c). `commons_file` = the Commons file name without "File:".
        The primary row is recomputed. Licence metadata is not entered here: scripts/fetch_media.py writes media.csv."""
        self._need(source, 'add_flag'); self._check_sources(source); self.polity(pid)
        bad = set(fields) - set(self.FLAG_FIELDS)
        if bad:
            raise EditError(f'add_flag: fields not allowed: {sorted(bad)}')
        if evidence not in ('official', 'attested', 'depicted'):
            raise EditError(f'add_flag: evidence {evidence!r} not allowed')
        if commons_file.lower().startswith(('file:', 'image:')):
            raise EditError('add_flag: give the file name without "File:"')
        if any(x['polity_id'] == pid and x['start'] == str(start) for x in self.t['flags']):
            raise EditError(f'add_flag: {pid} already has a flag row starting {start}')
        row = {c: '' for c in self.cols['flags']}
        row.update({'polity_id': pid, 'start': str(start), 'end': str(end), 'commons_file': commons_file, 'evidence': evidence,
                    'is_primary': 'false', 'source': source, **{k: str(v) for k, v in fields.items()}})
        self.t['flags'].append(row)
        self._touch('flags')
        self._recompute_flag_primary(pid)
        self._note('add_flag', pid, f'{commons_file} {start}–{end or "present"} ({evidence})', source)

    def set_flag(self, pid, row_start, *, source, reason='', **fields):
        """Change a flag row, picked by its current start year; `start=` in fields moves the start."""
        self._need(source, 'set_flag'); self._check_sources(source)
        r = self._flag(pid, row_start)
        if 'start' in fields and str(fields['start']) != str(row_start) and \
                any(x['polity_id'] == pid and x['start'] == str(fields['start']) for x in self.t['flags']):
            raise EditError(f'set_flag: {pid} already has a flag row starting {fields["start"]}')
        bad = set(fields) - set(self.FLAG_FIELDS) - {'start'}
        if bad:
            raise EditError(f'set_flag: fields not allowed: {sorted(bad)}')
        changes = []
        for k, v in fields.items():
            if r[k] != str(v):
                changes.append(f'{k} {r[k]!r} -> {str(v)!r}'); r[k] = str(v)
        if changes:
            self._touch('flags'); self._recompute_flag_primary(pid)
            self._note('set_flag', f'{pid};{row_start}', '; '.join(changes) + (f'. {reason}' if reason else ''), source)

    def delete_flag(self, pid, start, *, reason, source=''):
        r = self._flag(pid, start)
        self.t['flags'].remove(r)
        self._touch('flags'); self._recompute_flag_primary(pid)
        self._note('delete_row', f'{pid};{start}', f'flags {json.dumps(r, ensure_ascii=False)}. {reason}', source)

    # ------------------------------------------------------------ exclusions and crosswalk (schema v1.10; S81 D3, D7)
    EXCLUSION_FIELDS = ('name_en', 'name_zh', 'start', 'end', 'start_precision', 'end_precision', 'region_id', 'outcome',
                        'related_polity_id', 'reason_en', 'reason_zh', 'source')
    OUTCOMES = ('i1', 'i2_t1', 'i2_t2', 'i2_t3', 'i3', 'i4', 'i5_v1', 'i5_v2', 'i5_v3', 'filter', 'non_polity', 'defer')

    def exclusion(self, xid):
        r = next((x for x in self.t['exclusions'] if x['exclusion_id'] == xid), None)
        if r is None:
            raise EditError(f'no exclusion {xid}')
        return r

    def next_exclusion_id(self):
        used = [int(r['exclusion_id'][1:]) for r in self.t['exclusions']] + \
               [int(r['id'][1:]) for r in self.t['retired_ids'] if re.fullmatch(r'X\d{4}', r['id'])]
        return f'X{max(used, default=0) + 1:04d}'

    def _check_exclusion(self, f):
        if f.get('outcome') is not None and f['outcome'] not in self.OUTCOMES:
            raise EditError(f'exclusion: outcome {f["outcome"]!r} not in {self.OUTCOMES}')
        if f.get('region_id') and f['region_id'] not in {t['id'] for t in self.t['vocab/regions']}:
            raise EditError(f'exclusion: unknown region {f["region_id"]!r}')
        rp = f.get('related_polity_id')
        if rp and rp not in {p['polity_id'] for p in self.t['polities']} and rp not in {r['id'] for r in self.t['retired_ids']}:
            raise EditError(f'exclusion: related_polity_id {rp!r} is neither a polity nor a retired ID')

    def add_exclusion(self, *, name_en, name_zh, start, region_id, outcome, reason_en, reason_zh, source, end='', **fields):
        """Record a screened-out candidate (standards v1.33 coverage rule; S81 D2/D3). A polity that was in the data and is
        removed (remove_polity) is recorded here too, by the test it fails, and its retired ID points at the row
        (set_retired; schema v1.35, S552)."""
        self._need(source, 'add_exclusion'); self._check_sources(source)
        bad = set(fields) - {'start_precision', 'end_precision', 'related_polity_id'}
        if bad:
            raise EditError(f'add_exclusion: fields not allowed: {sorted(bad)}')
        f = {'name_en': name_en, 'name_zh': name_zh, 'start': str(start), 'end': str(end), 'region_id': region_id,
             'outcome': outcome, 'reason_en': reason_en, 'reason_zh': reason_zh, 'source': source,
             **{k: str(v) for k, v in fields.items()}}
        self._check_exclusion(f)
        if any(x['name_en'].casefold() == name_en.casefold() and x['start'] == str(start) for x in self.t['exclusions']):
            raise EditError(f'add_exclusion: {name_en} ({start}) is already recorded')
        xid = self.next_exclusion_id()
        row = {c: '' for c in self.cols['exclusions']}
        row.update({**f, 'exclusion_id': xid, 'session': self.session})
        self.t['exclusions'].append(row)
        self._touch('exclusions')
        self._note('add_exclusion', xid, f'{name_en} {start}–{end or "present"}: {outcome}. {reason_en}', source)
        return xid

    def set_exclusion(self, xid, *, source, reason='', **fields):
        self._need(source, 'set_exclusion'); self._check_sources(source)
        r = self.exclusion(xid)
        bad = set(fields) - set(self.EXCLUSION_FIELDS)
        if bad:
            raise EditError(f'set_exclusion: fields not allowed: {sorted(bad)}')
        self._check_exclusion({k: str(v) for k, v in fields.items()})
        changes = []
        for k, v in fields.items():
            if r[k] != str(v):
                changes.append(f'{k} {r[k]!r} -> {str(v)!r}'); r[k] = str(v)
        if changes:
            self._touch('exclusions')
            self._note('set_exclusion', xid, '; '.join(changes) + (f'. {reason}' if reason else ''), source)

    def delete_exclusion(self, xid, *, reason, source=''):
        """Drop an exclusion row, e.g. when the candidate is added after all; the ID is retired (never reused)."""
        r = self.exclusion(xid)
        self.t['exclusions'].remove(r)
        self.t['retired_ids'].append({'id': xid, 'replaced_by': '', 'reason_en': reason, 'reason_zh': '', 'session': self.session})
        self._touch('exclusions', 'retired_ids')
        self._note('delete_row', xid, f'exclusions {json.dumps(r, ensure_ascii=False)}. {reason}', source)

    def set_crosswalk(self, pid, cliopatria_name, *, relation, draw=None, draw_years=None, hatch_years=None, release='v0.2.2',
                      wikidata='', note_en='', note_zh='', source=''):
        """Add or update the Cliopatria match of a polity (S81 D7). `source` is optional (the crosswalk is not a fact about
        the polity) and goes to the log only. v1.28 (S525): `draw` (fill, outline, colony) says how the row's shapes are
        drawn and is required for a new row; `draw_years` limits the years whose shapes are used (FROM:TO;...). Omitted on an
        existing row, both keep their values. v1.30 (S529): `hatch_years` (FROM:TO[=ISO,ISO];...) splits a filled row's shapes
        in those years by present-day borders: land outside the home countries is drawn hatched (scripts/build_pieces.py)."""
        self.polity(pid)
        if relation not in ('same', 'part', 'contains', 'composite'):
            raise EditError(f'set_crosswalk: relation {relation!r} not allowed')
        r = next((x for x in self.t['crosswalk_cliopatria'] if x['polity_id'] == pid and x['cliopatria_name'] == cliopatria_name), None)
        if draw is None:
            if r is None:
                raise EditError(f'set_crosswalk: a new row needs draw (fill, outline or colony): {pid} {cliopatria_name!r}')
            draw = r['draw']
        if draw_years is None:
            draw_years = r['draw_years'] if r else ''
        if hatch_years is None:
            hatch_years = r.get('hatch_years', '') if r else ''
        if draw not in ('fill', 'outline', 'colony'):
            raise EditError(f'set_crosswalk: draw {draw!r} not allowed')
        if hatch_years and (parse_hatch_years(hatch_years) is None or draw != 'fill'):
            raise EditError(f'set_crosswalk: hatch_years {hatch_years!r} must be FROM:TO[=ISO,...] ranges on a filled row')
        if relation == 'composite' and draw == 'fill':
            raise EditError(f'set_crosswalk: a composite is never filled (S525): {pid} {cliopatria_name!r}')
        if draw_years and parse_draw_years(draw_years) is None:
            raise EditError(f'set_crosswalk: draw_years {draw_years!r} must be FROM:TO ranges separated by ";"')
        new = {'polity_id': pid, 'cliopatria_name': cliopatria_name, 'relation': relation, 'draw': draw,
               'draw_years': draw_years, 'hatch_years': hatch_years, 'wikidata': wikidata, 'release': release,
               'note_en': note_en, 'note_zh': note_zh}
        if r is None:
            self.t['crosswalk_cliopatria'].append(new)
            self._note('set_crosswalk', pid, f'+ {cliopatria_name!r} ({relation}, draw {draw}{", years " + draw_years if draw_years else ""}{", hatch " + hatch_years if hatch_years else ""}, {release})', source)
        else:
            changes = [f'{k} {r.get(k, "")!r} -> {v!r}' for k, v in new.items() if r.get(k, '') != v]
            if not changes:
                return
            r.update(new)
            self._note('set_crosswalk', pid, f'{cliopatria_name!r}: ' + '; '.join(changes), source)
        self._touch('crosswalk_cliopatria')

    def delete_crosswalk(self, pid, cliopatria_name, *, reason, source=''):
        r = next((x for x in self.t['crosswalk_cliopatria'] if x['polity_id'] == pid and x['cliopatria_name'] == cliopatria_name), None)
        if r is None:
            raise EditError(f'no crosswalk row {pid} / {cliopatria_name!r}')
        self.t['crosswalk_cliopatria'].remove(r)
        self._touch('crosswalk_cliopatria')
        self._note('delete_row', f'{pid};{cliopatria_name}', f'crosswalk_cliopatria {json.dumps(r, ensure_ascii=False)}. {reason}', source)

    # ------------------------------------------------------------ Wikidata requests (schema v1.11; S83 D7)
    REQUESTS = os.path.join('..', 'notes', 'fetch', 'wikidata-requests.csv')
    REQUEST_COLS = ['table', 'id', 'enwiki', 'session', 'status', 'note']

    def request_wikidata(self, table, term_id, enwiki):
        """Ask scripts/fetch_wikidata.py (run by Xuhui after the batch) for the QID of a vocabulary term, and for coordinates
        when `table` is `places`. Polities need no request: set `enwiki` with set_polity and the script queries every
        polity that has an enwiki title but no wikidata. The list lives in ../notes/fetch/ (outside repo/, never uploaded)."""
        if table not in {'places', 'languages', 'religions', 'ethnic_groups', 'ideologies'}:
            raise EditError(f'request_wikidata: table {table!r} has no wikidata column')
        if term_id not in {t['id'] for t in self.t[f'vocab/{table}']}:
            raise EditError(f'request_wikidata: no term {term_id} in vocab/{table}.csv')
        enwiki = enwiki.replace('_', ' ').strip()
        if not hasattr(self, '_requests'):
            path = os.path.join(self.repo, self.REQUESTS)
            self._requests = []
            if os.path.exists(path):
                with open(path, encoding='utf-8', newline='') as f:
                    self._requests = list(csv.DictReader(f))
        if any(r['table'] == table and r['id'] == term_id and r['status'] in ('', 'done') for r in self._requests):
            return
        # S114b: a new request replaces earlier failed requests for the same term, so fetch_wikidata.py (which reopens rows with
        # status '' or 'not_found') does not report them again; they are kept, marked 'superseded', for the record.
        for r in self._requests:
            if r['table'] == table and r['id'] == term_id and r['status'] in ('not_found', 'disambiguation', 'redirect'):
                r['status'] = 'superseded'
                r['note'] = (r['note'] + '; ' if r['note'] else '') + f'replaced by a later request ({self.session})'
        self._requests.append({'table': table, 'id': term_id, 'enwiki': enwiki, 'session': self.session, 'status': '', 'note': ''})
        self.dirty.add('_requests')

    # ------------------------------------------------------------ Stage 3: re-phasing and per-phase ratings (S87)
    def rephase(self, pid, new_phases, *, source, reason=''):
        """Re-cut a polity's phases (standards §1a Ph9). new_phases: list of dicts with start, end (''=present), name_en,
        name_zh, note_en, note_zh, in order. A new phase keeps an old ID when the two overlap by at least two-thirds of
        each (inclusive years); otherwise it takes the next free number. Old phases left without a successor are deleted
        with their ratings/measures rows (logged in full). Returns the list of phase IDs in order."""
        self._need(source, 'rephase'); self._check_sources(source)
        old = sorted(self.phases(pid), key=lambda p: int(p['start']))
        def yrs(a, b):
            return era_years(a, b)
        def ov(a0, a1, b0, b1):
            lo, hi = max(a0, b0), min(a1, b1)
            return yrs(lo, hi) if lo <= hi else 0
        used, ids = set(), []
        for q in new_phases:
            s0, e0 = int(q['start']), self._end(q['end'])
            keep = None
            for p in old:
                if p['phase_id'] in used:
                    continue
                ps, pe = int(p['start']), self._end(p['end'])
                o = ov(s0, e0, ps, pe)
                if o and o * 3 >= 2 * yrs(s0, e0) and o * 3 >= 2 * yrs(ps, pe):
                    keep = p; break
            ids.append(keep['phase_id'] if keep else None)
            if keep:
                used.add(keep['phase_id'])
        gone = [p for p in old if p['phase_id'] not in used]
        for p in gone:
            self._note('delete_row', p['phase_id'], f'phases: {json.dumps(p, ensure_ascii=False)} (re-phased, §1a Ph9). {reason}', source)
            self.t['phases'].remove(p)
            self._drop_scope(p['phase_id'], 're-phased (§1a Ph9)')
        out = []
        for q, keep_id in zip(new_phases, ids):
            fields = {k: str(q.get(k, '')) for k in ('start', 'end', 'name_en', 'name_zh', 'note_en', 'note_zh')}
            if keep_id:
                p = next(x for x in self.t['phases'] if x['phase_id'] == keep_id)
                ch = [f'{k} {p[k] or "∅"} -> {v or "∅"}' for k, v in fields.items() if p[k] != v]
                p.update(fields)
                self._note('set_phase', keep_id, 'kept (Ph9 overlap ≥ 2/3): ' + ('; '.join(ch) or 'unchanged'), source)
                out.append(keep_id)
            else:
                row = {c: '' for c in self.cols['phases']}
                row.update(fields); row.update({'phase_id': self.next_phase_id(pid), 'polity_id': pid})
                self.t['phases'].append(row)
                self._note('add_phase', row['phase_id'], f'{self.label(pid)}: {row["start"]}–{row["end"] or "present"} {row["name_en"]}', source)
                out.append(row['phase_id'])
        self._touch('phases')
        return out

    def _age_at(self, pid, end_year):
        tot = 0
        for s in sorted(self.spans(pid), key=lambda s: int(s['start'])):
            a, b = int(s['start']), self._end(s['end'])
            if a > end_year:
                break
            tot += era_years(a, min(b, end_year)) - 1
        return tot

    def set_rating(self, scope, *, source, rubric_version='4.7', prompt_version='rating-v1', method='ai_assisted',
                   rated_on='', **fields):
        """Create or replace the ratings row of a phase under rubric v2 (standards §9). Duration, Area and Population are
        computed from the data (age at phase end; the phase's measures row), so V15 holds by construction; the six
        qualitative grades and their *_why_en/_zh lines come from `fields`."""
        self._need(source, 'set_rating'); self._check_sources(source)
        ph = next((p for p in self.t['phases'] if p['phase_id'] == scope), None)
        if ph is None:
            raise EditError(f'set_rating: {scope} is not a phase')
        m = next((r for r in self.t['measures'] if r['scope_id'] == scope), None)
        if not m or not m['area_kkm2'] or not m['population_m']:
            raise EditError(f'set_rating: {scope} needs area and population in measures.csv first (V27)')
        from validate import POP_T, area_grade
        pid = ph['polity_id']
        row = {c: '' for c in self.cols['ratings']}
        row.update({'scope_id': scope, 'dur': grade(self._age_at(pid, self._end(ph['end'])), DUR_T),
                    'area': area_grade(m['area_kkm2']), 'pop': grade(float(m['population_m']) * 1e6, POP_T),
                    'method': method, 'rubric_version': rubric_version, 'prompt_version': prompt_version,
                    'rated_on': rated_on or datetime.date.today().isoformat()})
        for k, v in fields.items():
            if k not in row or k in ('scope_id', 'dur', 'area', 'pop'):
                raise EditError(f'set_rating: field {k} not allowed')
            row[k] = str(v)
        for d in ('econ', 'mil', 'cult', 'tech', 'gov', 'soc'):
            if row[d] not in GRADE_RANK:
                raise EditError(f'set_rating: {scope} {d} grade missing')
        old = next((r for r in self.t['ratings'] if r['scope_id'] == scope), None)
        if old:
            self.t['ratings'].remove(old)
            self._note('delete_row', scope, f'ratings: {json.dumps(old, ensure_ascii=False)} (replaced)', source)
        self.t['ratings'].append(row)
        self._touch('ratings')
        self._note('set_rating', scope, ' '.join(row[d] for d in ('dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc'))
                   + f' (rubric {rubric_version})', source)

    def delete_rating(self, scope, *, reason, source=''):
        """Remove a ratings row (e.g. the legacy polity-level row once every phase is graded; standards v1.35 §9, V45)."""
        r = next((x for x in self.t['ratings'] if x['scope_id'] == scope), None)
        if r is None:
            raise EditError(f'delete_rating: no ratings row for {scope}')
        self.t['ratings'].remove(r)
        self._touch('ratings')
        self._note('delete_row', scope, f'ratings: {json.dumps(r, ensure_ascii=False)}. {reason}', source)

    def delete_relation(self, from_id, to_id, rtype, start='', *, reason, source=''):
        r = next((x for x in self.t['relations'] if (x['from_id'], x['to_id'], x['type'], x['start']) == (from_id, to_id, rtype, str(start))), None)
        if r is None:
            raise EditError(f'no relation {from_id} {to_id} {rtype} {start}')
        self.t['relations'].remove(r)
        self._touch('relations')
        self._note('delete_row', f'{from_id}->{to_id}', f'relations {json.dumps(r, ensure_ascii=False)}. {reason}', source)

    # ------------------------------------------------------------ save
    # ------------------------------------------------------------ displayed texts (S445; standards v1.69 §8)
    def set_text(self, path, key, base, *, en=KEEP, zh=KEEP, reason, source=''):
        """Change a displayed text (a note, reason or rating line) and nothing else. `path` as in validate.DISPLAY_TEXT
        ('data/spans.csv'), `key` the row key of validate.row_key ((polity_id, span_no) for spans; (ruler_id,) for rulers),
        `base` the column without its language ('note', 'reason', 'soc_why'). The log keeps the old text."""
        if base not in DISPLAY_TEXT.get(path, []):
            raise EditError(f'set_text: {base} is not a displayed text of {path}')
        name = _name(path)
        rows = [r for r in self.t[name] if row_key(path, r) == tuple(key)]
        if len(rows) != 1:
            raise EditError(f'set_text: {path} {key}: {len(rows)} rows match')
        r = rows[0]
        for lang, v in (('en', en), ('zh', zh)):
            if v is KEEP or r[f'{base}_{lang}'] == v:
                continue
            old, r[f'{base}_{lang}'] = r[f'{base}_{lang}'], v
            self._touch(name)
            self._note('set_text', display_key(path, r), f'{path} {base}_{lang} was: {old or "∅"}' + (f'. {reason}' if reason else ''),
                       source)

    def _text_guard(self):
        """Refuse to save a new displayed text that carries a working code (V48), unless accepted in docs/accepted-warnings.csv, and new
        Chinese name text that fails the form rules of V52 (S452)."""
        acc = set()
        ap = os.path.join(self.repo, 'docs', 'accepted-warnings.csv')
        if os.path.exists(ap):
            with open(ap, encoding='utf-8', newline='') as f:
                acc = {(r['id'], r['match']) for r in csv.DictReader(f) if r['check'] == 'V48'}
        bad = []
        for p, bases in DISPLAY_TEXT.items():
            name = _name(p)
            if name not in self.dirty:
                continue
            for r in self.t[name]:
                for b in bases:
                    for l in ('en', 'zh'):
                        v = r.get(f'{b}_{l}', '')
                        if not v or v in self._orig_text.get((name, b, l), ()):
                            continue
                        hits = [h for h in dict.fromkeys(code_hits(v)) if (display_key(p, r), h) not in acc]
                        if hits:
                            bad.append(f'{p} {display_key(p, r)} {b}_{l}: {", ".join(hits)}')
        for p, cols in PLAIN_TEXT.items():                 # source citations (S450 D2 a)
            name = _name(p)
            if name not in self.dirty:
                continue
            for r in self.t[name]:
                for c in cols:
                    v = r.get(c, '')
                    if not v or v in self._orig_plain.get((name, c), ()):
                        continue
                    hits = [h for h in dict.fromkeys(code_hits(v)) if (display_key(p, r), h) not in acc]
                    if hits:
                        bad.append(f'{p} {display_key(p, r)} {c}: {", ".join(hits)}')
        for p, cols in zh_names.ZH_NAME_COLS.items():      # Chinese names and labels (V52, standards v1.72 §8; S452)
            name = _name(p)
            if name not in self.dirty:
                continue
            for r in self.t[name]:
                for c in cols:
                    v = r.get(c, '')
                    if not v or v in self._orig_zh.get((name, c), ()):
                        continue
                    f = zh_names.faults(v)
                    if f:
                        bad.append(f'{p} {display_key(p, r)} {c} {v!r}: {"; ".join(f)} (standards v1.72 §8)')
        for p, cols in zh_names.V53_SCOPE.items():         # Chinese notes (V53, standards v1.76 §8 rule 9 N4; S457)
            name = _name(p)
            if name not in self.dirty:
                continue
            for r in self.t[name]:
                for c in cols:
                    v = r.get(c, '')
                    if not v or v in self._orig_note.get((name, c), ()):
                        continue
                    f = zh_names.note_faults(v)
                    if f:
                        bad.append(f'{p} {display_key(p, r)} {c}: {"; ".join(f)} (standards v1.76 §8 rule 9)')
        if bad:
            raise EditError(f'{len(bad)} new text(s) refused: working codes (standards v1.69 §8; the trace goes to the log, '
                            'the report and ratings.note), Chinese name form (V52) or Chinese note form (V53): ' + '; '.join(bad[:10]) + (' …' if len(bad) > 10 else ''))

    def save(self):
        self._text_guard()
        for name in sorted(self.dirty - {'_log', '_requests'}):
            path = (f'data/{name}.csv' if '/' not in name else f'{name}.csv')
            rows = self.t[name]
            if path in SORT:
                rows.sort(key=SORT[path])
            elif 'id' in self.cols[name]:
                rows.sort(key=lambda r: r['id'])          # same rule as export.py
            with open(os.path.join(self.repo, path), 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=self.cols[name], lineterminator='\n', extrasaction='raise')
                w.writeheader(); w.writerows(rows)
            print(f'  wrote {path} ({len(rows)} rows)')
        if '_requests' in self.dirty:
            path = os.path.join(self.repo, self.REQUESTS)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=self.REQUEST_COLS, lineterminator='\n')
                w.writeheader(); w.writerows(self._requests)
            print(f'  wrote {self.REQUESTS} ({len(self._requests)} requests)')
        if '_log' in self.dirty:
            if hash(tuple(tuple(r.values()) for r in self.log[:self._n_frozen])) != self._frozen_sig:
                raise EditError('a frozen part of the change log would change; only the live part is written (S449 D2)')
            changelog.write_part(self._live_log, self.log[self._n_frozen:])
            print(f'  wrote {os.path.relpath(self._live_log, self.repo)} ({len(self.log) - self._n_frozen} rows, {self.seq} from {self.session})')
        self.dirty.clear()
        if self.messages:
            print(f'\n{len(self.messages)} item(s) to review:')
            for m in self.messages:
                print('  - ' + m)
        print('\nNext: python scripts/validate.py   (then make_workbook.py if the workbook is in use)')
