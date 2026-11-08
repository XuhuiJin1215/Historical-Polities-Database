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
from validate import SPEC, grade, era_years, DUR_T, DIMS     # single source of truth
from export import SORT

LOG = 'changes/log.csv'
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
        self.log = []
        lp = os.path.join(repo, LOG)
        if os.path.exists(lp):
            with open(lp, encoding='utf-8', newline='') as f:
                self.log = list(csv.DictReader(f))
        self.seq = sum(1 for r in self.log if r['session'] == session)
        self.today = datetime.date.today().year
        self.messages = []           # things the operator should look at (printed by save())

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
        sig = lambda r: (r['attribute'], r['value_id'], r['role'])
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
                for v, y in (('area_kkm2', 'area_year'), ('population_m', 'population_year')):
                    if am[v] and (not km[v] or float(am[v]) > float(km[v])):
                        self._note('set_measure', keep, f'{v} {km[v] or "∅"} -> {am[v]} (peak from {absorb})')
                        km[v], km[y] = am[v], am[y]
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
        um = []
        for r in self.t['union_members']:
            if r['polity_id'] == absorb:
                r['polity_id'] = keep; self._touch('union_members')
            if (r['union_id'], r['polity_id'], r['start']) not in {(x['union_id'], x['polity_id'], x['start']) for x in um}:
                um.append(r)
        # join ranges of the same union that now touch (e.g. a split undone by a merge)
        um.sort(key=lambda r: (r['union_id'], r['polity_id'], int(r['start'])))
        joined = []
        for r in um:
            q = joined[-1] if joined else None
            if q and (q['union_id'], q['polity_id']) == (r['union_id'], r['polity_id']) and q['end'] \
                    and int(q['end']) in (int(r['start']), int(r['start']) - 1):
                q['end'] = r['end']; self._touch('union_members')
                self._note('join_union_member', f'{q["union_id"]};{keep}', f'{q["start"]}–{q["end"] or "present"} (merge)')
            else:
                joined.append(r)
        self.t['union_members'] = joined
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
        (polity, spans, phases, ratings, measures, attributes, names, rulers, relations); the ID is retired with no replacement."""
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
                           ('union_members', lambda r: r['polity_id'] == pid)):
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
        """Add a ruler row (next free ruler ID). Other columns (precision, is_acting, certainty, notes) via keywords."""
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

    # ------------------------------------------------------------ save
    def save(self):
        for name in sorted(self.dirty - {'_log'}):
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
        if '_log' in self.dirty:
            lp = os.path.join(self.repo, LOG)
            os.makedirs(os.path.dirname(lp), exist_ok=True)
            with open(lp, 'w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=LOG_COLS, lineterminator='\n')
                w.writeheader(); w.writerows(self.log)
            print(f'  wrote {LOG} ({len(self.log)} rows, {self.seq} from {self.session})')
        self.dirty.clear()
        if self.messages:
            print(f'\n{len(self.messages)} item(s) to review:')
            for m in self.messages:
                print('  - ' + m)
        print('\nNext: python scripts/validate.py   (then make_workbook.py if the workbook is in use)')
