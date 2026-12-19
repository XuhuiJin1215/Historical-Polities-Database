// Polity page: everything about one polity (S386; redesigned S387)
import { S, t, L, other, route, core, load, loadPolity, esc, fr, fy, frRuler, term, en, linScale, scoreColor, textOn, gchip, gstrip, gradeTiles, scoreBlock, DIMS,
         svgEl, tip, TOUCH, replaceHash, fmtNum, fmtArea, fmtPop, avatar, plink, nameHtml, contId, PRESENT, endOf, tierMark } from './app.js';
import { polityMap } from './politymap.js';
// a ruler's remark and source note are stored apart since S448 (standards v1.70 A.1)
const rnote = r => ({ text: L(r, 'note'), cite: L(r, 'source_note') });

const ROLE_ORDER = ['monarch', 'head_of_state', 'effective_ruler', 'party_leader', 'head_of_government', 'regent', 'governor_general', 'rival_claimant'];
const EV_FAMILY = { 'evt.political': 'pol', 'evt.constitutional': 'pol', 'evt.military': 'war', 'evt.territorial': 'ter',
                    'evt.diplomatic': 'dip', 'evt.religious_cultural': 'soc', 'evt.economic': 'soc', 'evt.disaster': 'soc' };
export const evKind = type => EV_FAMILY[S.data.vocab?.event_types?.[type]?.parent] || EV_FAMILY[type] || 'pol';
const KIND_COL = { pol: 'var(--madder)', war: 'var(--ochre)', ter: 'var(--verdigris)', dip: 'var(--blue)', soc: 'var(--violet)' };
const inYear = (r, y) => (r.start ?? -1e9) <= y && y <= endOf(r.end);
const has = v => v !== null && v !== undefined;
const label = P => S.lang === 'zh' ? P.label_zh : P.label_en;
const asIdx = P => ({ id: P.id, en: P.label_en, zh: P.label_zh, qen: P.qualifier_en, qzh: P.qualifier_zh, region: P.region });

function attrRowsAt(P, attr, y) { return (P.attributes?.[attr] || []).filter(r => inYear(r, y)); }
function phaseAt(P, y) { return [...(P.phases || [])].reverse().find(ph => ph.start <= y && y <= endOf(ph.end)); }
const incumbent = (P, r) => !has(r.end) && !has(P.end) && !P.rulers.some(x => x !== r && x.title === r.title && has(x.start) && x.start > r.start);
function rulersAt(P, y) { return (P.rulers || []).filter(r => has(r.start) && r.start <= y && y <= (r.end ?? (incumbent(P, r) ? PRESENT() : r.start))); }
function nameAt(P, y) {
  const n = (P.names || []).filter(n => (n.type === 'official' || n.type === 'conventional') && has(n.start) && inYear(n, y));
  return n.length ? n[n.length - 1] : null;
}

// ---------- header ----------
function header(P) {
  const prim = (P.flags || []).find(f => f.primary) || (P.flags || [])[0];
  const gaps = (P.spans || []).length > 1 ? (P.spans.length - 1) : 0;
  const lin = P.lineage ? `<a class="chip strong" href="#/lineage/${P.lineage.id}"><span class="k">${t('p.lineage')}</span>${esc(L(P.lineage))}</a>` : '';
  const uni = (P.unions || []).map(u => `<a class="chip strong" href="#/union/${u.id}"><span class="k">${t('p.union')}</span>${esc(L(u))}</a>`).join('');
  let nb = '';
  if (P.lineage) {
    const ms = P.lineage.members, i = ms.indexOf(P.id);
    const a = i > 0 ? ms[i - 1] : null, b = i < ms.length - 1 ? ms[i + 1] : null;
    if (a || b) nb = `<div class="neighbours"><span>${a ? `<span class="arr">←</span> ${plink(a)}` : ''}</span>
      <a class="mid" href="#/lineage/${P.lineage.id}">${esc(L(P.lineage))} <b>${i + 1} / ${ms.length}</b></a><span class="r">${b ? `${plink(b)} <span class="arr">→</span>` : ''}</span></div>`;
  }
  const R = P.rating || {}, peakPh = (P.phases || []).reduce((a, b) => (b.score ?? 0) > (a?.score ?? -1) ? b : a, null);
  const note = P.note_place === 'page' ? (P[`note_${S.lang}`] || P.note_en) : '';        // other notes are in Sources (S520 D4)
  const scoreBox = R.overall ? `<aside class="hero-score">
      <div class="hs-top"><div class="hs-big" style="background:${scoreColor(R.overall)};color:${textOn(R.overall)}"><b>${R.overall}</b><span>${t('ov.overall')}</span></div>
        <div class="hs-side"><div class="hs-peak"><span class="k">${t('p.peak')}</span><b>${R.peak_phase_score ?? '–'}</b></div>
          ${peakPh && L(peakPh) ? `<div class="hs-ph">${esc(L(peakPh))}<br><span class="num">${fr(peakPh.start, peakPh.end)}</span></div>` : ''}</div></div>
      ${gradeTiles(R.grades)}</aside>` : '';
  return `<header class="hero c-${contId(P.region)}">
    <div class="hero-id${prim?.image ? '' : ' noflag'}">${prim?.image ? avatar(asIdx(P), prim.image, 'xl') : ''}
      <div class="hero-txt">
        <h1>${nameHtml(asIdx(P))}${tierMark(P.evidence_tier)}</h1>
        ${S.lang === 'zh' ? `<div class="p-alt">${esc(P.label_en)}</div>` : ''}
        <div class="p-years"><b>${fr(P.start, P.end, P.spans?.[0]?.start_precision, P.spans?.at(-1)?.end_precision)}</b>
          <span>${t('p.years', fmtNum(P.duration, 0))}${gaps ? ' · ' + t('p.gaps', gaps) : ''}</span></div>
        <dl class="facts">
          <div><dt>${t('p.region')}</dt><dd><span class="rtag c-${contId(P.region)}">${esc(term('regions', P.region))}</span></dd></div>
          ${P.countries?.length ? `<div><dt>${t('p.today')}</dt><dd>${P.countries.map(c => `<a href="#/country/${c}">${esc(term('countries', c))}</a>`).join(S.lang === 'zh' ? '、' : ', ')}</dd></div>` : ''}
          ${L(P, 'founder') ? `<div><dt>${t('p.founder')}</dt><dd>${esc(L(P, 'founder'))}</dd></div>` : ''}
        </dl>
        ${lin || uni ? `<div class="chips">${lin}${uni}</div>` : ''}
      </div></div>
    ${scoreBox}</header>${nb}
    ${note ? `<p class="note-box">${esc(note)}</p>` : ''}`;
}

// ---------- chronicle band ----------
function chronicle(P, host, readout) {
  const W = Math.max(680, host.clientWidth), LAB = 118, R = 24;
  const s0 = P.start, s1 = endOf(P.end);
  const x = linScale(s0, Math.max(s1, s0 + 1), LAB, W - R);
  const svg = svgEl('svg', { viewBox: `0 0 ${W} 10`, width: W, role: 'img', 'aria-label': t('ch.aria') });
  let y = 24;
  const lab = (txt, yy) => { const e = svgEl('text', { class: 'rowlab', x: 0, y: yy }); e.textContent = txt; svg.append(e); };
  const ax = svgEl('g', { class: 'axis' }); svg.append(ax);
  lab(t('ch.phases'), y + 18);
  for (const ph of P.phases || []) {
    const a = x(ph.start), b = Math.max(a + 1, x(endOf(ph.end)));
    svg.append(svgEl('rect', { x: a, y, width: Math.max(1, b - a - 1), height: 28, fill: scoreColor(ph.score), class: 'hit', 'data-tip': 'ph:' + ph.id }));
    const nm = L(ph), cw = S.lang === 'zh' ? 12.5 : 6.6;
    if (b - a > 54 && nm) {
      const tx = svgEl('text', { class: 'phase-lab', x: a + 6, y: y + 18.5, fill: textOn(ph.score) });
      tx.textContent = nm.length * cw > b - a - 12 ? nm.slice(0, Math.max(2, Math.floor((b - a - 12) / cw) - 1)) + '…' : nm;
      svg.append(tx);
    }
  }
  y += 36;
  const roles = ROLE_ORDER.filter(r => (P.rulers || []).some(x => x.role === r && has(x.start)));
  for (const role of roles.filter(r => r !== 'rival_claimant' && r !== 'governor_general').slice(0, 3)) {
    lab(en('ruler_role', role), y + 11.5);
    let k = 0;
    for (const r of P.rulers.filter(r => r.role === role && has(r.start))) {
      const a = x(r.start), b = Math.max(a + 1.5, x(r.end ?? (incumbent(P, r) ? PRESENT() : r.start + 1)));
      svg.append(svgEl('rect', { x: a, y, width: Math.max(1, b - a - 0.5), height: 15, class: `hit rl r-${role} ${k++ % 2 ? 'alt' : ''}`, 'data-tip': 'ru:' + r.id, opacity: r.acting ? .5 : 1 }));
    }
    y += 21;
  }
  if (P.flags?.length) {
    lab(t('ch.flags'), y + 14);
    for (const f of P.flags) {
      const a = x(f.start), b = Math.max(a + 1, x(endOf(f.end)));
      svg.append(svgEl('rect', { x: a, y: y + 8, width: Math.max(1, b - a - 1), height: 4, class: 'flagline hit', 'data-tip': 'fl:' + f.start }));
      if (f.image && b - a > 30) svg.append(Object.assign(svgEl('image', { href: f.image, x: a + 1, y, width: 30, height: 20, preserveAspectRatio: 'xMinYMid meet', class: 'hit', 'data-tip': 'fl:' + f.start }), { onerror() { this.remove(); } }));
    }
    y += 28;
  }
  const evs = (P.timeline || []).filter(e => e.kind === 'event');
  if (evs.length) {
    lab(t('ch.events'), y + 12);
    const used = {};
    for (const e of evs) {
      const xx = x(e.year), slot = Math.round(xx / 7); const lvl = used[slot] = (used[slot] ?? -1) + 1;
      svg.append(svgEl('circle', { cx: xx, cy: y + 8 + Math.min(lvl, 3) * 8, r: 3.8, fill: KIND_COL[evKind(e.type)], class: 'hit', 'data-tip': 'ev:' + e.id }));
    }
    y += 44;
  }
  const H = y;
  for (let i = 1; i < (P.spans || []).length; i++) {
    const a = x(P.spans[i - 1].end), b = x(P.spans[i].start);
    svg.insertBefore(svgEl('rect', { x: a, y: 18, width: Math.max(2, b - a), height: H - 18, fill: 'url(#hatch)', class: 'hit', 'data-tip': 'gap:' + i }), ax.nextSibling);
  }
  const defs = svgEl('defs'); defs.innerHTML = `<pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="var(--paper)"/><line x1="0" y1="0" x2="0" y2="6" stroke="var(--madder)" stroke-width="1.6" opacity=".6"/></pattern>`;
  svg.prepend(defs);
  for (const tk of x.ticks) {
    const xx = x(tk); ax.append(svgEl('line', { x1: xx, x2: xx, y1: 16, y2: H }));
    const tx = svgEl('text', { x: xx, y: 11, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx);
  }
  const cur = svgEl('line', { class: 'cursor', y1: 14, y2: H, visibility: 'hidden' }); svg.append(cur);
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`); svg.setAttribute('height', H); svg.style.width = W + 'px';
  host.replaceChildren(svg);

  const local = ev => { const b = svg.getBoundingClientRect(); return (ev.clientX - b.left) * W / b.width; };
  const setYear = yr => { yr = Math.max(s0, Math.min(s1, yr)); cur.setAttribute('x1', x(yr)); cur.setAttribute('x2', x(yr)); cur.setAttribute('visibility', 'visible'); readout(yr); };
  // a mouse reads years by moving; a finger by tapping (the readout below then shows everything for that year)
  svg.addEventListener('pointermove', ev => {
    if (ev.pointerType !== 'mouse') return;
    const xx = local(ev); if (xx < LAB) return;
    setYear(x.invert(xx));
    const h = ev.target.closest('[data-tip]');
    tip(h ? tipFor(P, h.dataset.tip) : null, ev);
  });
  svg.addEventListener('mouseleave', () => tip(null));
  svg.addEventListener('click', ev => {
    const xx = local(ev); if (xx >= LAB) setYear(x.invert(xx));
    const h = ev.target.closest('[data-tip]');
    if (h && h.dataset.tip.startsWith('ev:') && !TOUCH) host.dispatchEvent(new CustomEvent('hp-event', { detail: h.dataset.tip.slice(3) }));
  });
  return setYear;
}
function tipFor(P, key) {
  const [k, id] = [key.slice(0, key.indexOf(':')), key.slice(key.indexOf(':') + 1)];
  if (k === 'ph') { const ph = P.phases.find(p => p.id === id); return `<b>${esc(L(ph) || t('p.phase'))}</b><br>${fr(ph.start, ph.end)} · ${t('p.score')} <span class="score">${ph.score ?? '–'}</span><br>${gstrip(ph.grades)}`; }
  if (k === 'ru') { const r = P.rulers.find(r => r.id === id); return `<b>${esc(L(r))}</b><br>${esc(term('titles', r.title))} · ${frRuler(r, incumbent(P, r))}${r.acting ? ' · ' + t('p.acting') : ''}`; }
  if (k === 'ev') { const e = P.timeline.find(e => e.id === id); return `<b>${esc(L(e))}</b><br>${fr(e.year, e.end ?? e.year)} · ${esc(term('event_types', e.type))}`; }
  if (k === 'fl') { const f = P.flags.find(f => String(f.start) === id); return `<b>${esc(L(f) || t('ch.flag'))}</b><br>${fr(f.start, f.end)}`; }
  if (k === 'gap') { const a = P.spans[+id - 1], b = P.spans[+id]; return `<b>${t('p.gap')}</b> ${fr(a.end, b.start)}`; }
  return '';
}
function readoutHtml(P, y) {
  const ph = phaseAt(P, y), rs = rulersAt(P, y), nm = nameAt(P, y);
  const cap = attrRowsAt(P, 'capital', y).map(r => term('places', r.value)).join(S.lang === 'zh' ? '、' : ', ');
  const gov = attrRowsAt(P, 'government_type', y).map(r => term('government_types', r.value)).join(S.lang === 'zh' ? '、' : ', ');
  const inGap = (P.spans || []).length > 1 && !(P.spans.some(s => s.start <= y && y <= endOf(s.end)));
  const evs = (P.timeline || []).filter(e => e.kind === 'event' && e.year <= y && y <= (e.end ?? e.year));
  const fl = (P.flags || []).filter(f => inYear(f, y)).at(-1);
  const rul = ROLE_ORDER.map(role => rs.filter(r => r.role === role)).filter(a => a.length).slice(0, 4)
    .map(a => `<div><dt>${esc(en('ruler_role', a[0].role))}</dt><dd><b>${a.map(r => esc(L(r))).join(S.lang === 'zh' ? '、' : ', ')}</b></dd></div>`).join('');
  return `<div class="ro-year"><b>${fy(y)}${S.lang === 'zh' ? '<small>年</small>' : ''}</b>${fl?.image ? `<img src="${esc(fl.image)}" alt="" onerror="this.remove()">` : ''}</div>
    <dl class="ro-facts">
    ${inGap ? `<div><dt>${t('p.gap')}</dt><dd>–</dd></div>` : ''}
    ${nm ? `<div><dt>${t('p.name')}</dt><dd><b>${esc(L(nm))}</b></dd></div>` : ''}
    <div class="span2"><dt>${t('p.phase')}</dt><dd>${ph ? `${scoreBlock(ph.score, 'sm')} <b>${esc(L(ph) || '–')}</b> ${gstrip(ph.grades)}` : '–'}</dd></div>
    ${rul}
    <div><dt>${t('p.gov')}</dt><dd>${esc(gov || '–')}</dd></div><div><dt>${t('p.capital')}</dt><dd>${esc(cap || '–')}</dd></div>
    ${evs.length ? `<div class="span2"><dt>${t('ch.events')}</dt><dd>${evs.map(e => esc(L(e))).join('; ')}</dd></div>` : ''}</dl>`;
}

// ---------- ratings and size, one table: a row per phase (S387) ----------
const shortPh = (p, i) => L(p) || `${t('p.phase')} ${i + 1}`;
function ratings(P) {
  const phs = P.phases || [];
  if (!phs.some(p => p.grades)) return `<p class="dim">${t('r.none')}</p>`;
  const ma = Math.max(...phs.map(p => p.measures?.area_kkm2 || 0)), mp = Math.max(...phs.map(p => p.measures?.population_m || 0));
  const peak = phs.reduce((a, b) => (b.score ?? 0) > (a.score ?? 0) ? b : a, phs[0]);
  const meas = (v, m, f, cls) => has(v) ? `<span class="mv">${f(v)}</span><span class="mbar ${cls}"><i style="width:${Math.max(1.5, 100 * v / m)}%"></i></span>` : '<span class="faint">–</span>';
  return `<div class="rs-wrap"><table class="rs"><thead><tr><th class="l">${t('p.phase')}</th><th>${t('p.score')}</th>
      ${DIMS.map(d => `<th class="d" title="${esc(en('dimension', d))}">${t('dim.' + d)}</th>`).join('')}<th class="l m">${t('col.area1')}</th><th class="l m">${t('col.pop1')}</th></tr></thead><tbody>
    ${phs.map((p, i) => `<tr class="${p === peak ? 'peak' : ''}"><th scope="row"><span class="phn">${esc(shortPh(p, i))}</span><span class="yrs">${fr(p.start, p.end)}${p === peak && phs.length > 1 ? ` · ${t('r.peak')}` : ''}</span></th>
      <td class="sc">${scoreBlock(p.score)}</td>
      ${DIMS.map(d => p.grades ? `<td><button class="g-${p.grades[d]}" data-ph="${p.id}" data-d="${d}" aria-pressed="false" aria-label="${esc(en('dimension', d))} ${p.grades[d]}">${p.grades[d]}</button></td>` : '<td class="faint">–</td>').join('')}
      <td class="m">${meas(p.measures?.area_kkm2, ma, fmtArea, 'a')}</td><td class="m">${meas(p.measures?.population_m, mp, fmtPop, 'p')}</td></tr>`).join('')}
    </tbody></table></div><div class="why" id="why" aria-live="polite"><p class="dim why-hint">${t('r.pick')}</p></div>`;
}
function whyHtml(P, phId, d) {
  const ph = P.phases.find(p => p.id === phId); const w = ph.why?.[d];
  return `<div class="why-h">${gchip(ph.grades[d])}<b>${esc(en('dimension', d))}</b><span>${esc(L(ph) || t('p.phase'))}, ${fr(ph.start, ph.end)}</span></div>
    <p>${esc(w ? (w[S.lang] || w.en) : '' || t('r.nowhy'))}</p>`;
}

// a year axis over a range: about one mark per `px / 70` pixels
function ticksFor(a, b, px) {
  const steps = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
  const st = steps.find(s => (b - a) / s <= px / 70) || 1000, out = [];
  for (let y = Math.ceil(a / st) * st; y <= b; y += st) out.push(y);
  return out;
}
// attribute-specific role labels first ("Official language"), then the general ones (standards v1.81 §7.2)
const roleLab = (r, attr) => { const e = attr && S.data.vocab?.enums?.['attribute_role_' + attr]?.[r]; return e ? (e[S.lang] || e.en) : en('attribute_role', r); };
const roleShort = (r, attr) => roleLab(r, attr).split(' (')[0].split('（')[0];
const TERM_ATTRS = ['language', 'religion', 'ethnic_group', 'government_type'];   // a term page in Explore (S540)

// ---------- profile: the polity's life as bands (S521 D1, built S522) ----------
// Government, capital and ideology: one band each (parallel values on sub-lanes); language, religion, ethnic group: one lane
// per value, its prevalence as a shade and its status (official, ruling …) as a dark bar. Values that share a parent sit under
// it. Phones get the cards (below 720 px), which the bands would not fit.
const ATTRS = [['government_type', 'government_types', 'seq'], ['capital', 'places', 'seq'], ['ideology', 'ideologies', 'seq'],
               ['language', 'languages', 'comp'], ['religion', 'religions', 'comp'], ['ethnic_group', 'ethnic_groups', 'comp']];
const STATUS = ['ruling', 'official', 'seat', 'symbolic', 'secondary', 'liturgical'];
const PREV = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal'];
const SHADE = { predominant: 100, majority: 78, major: 58, minor: 40, small: 27, minimal: 17 };
const ROLE_RANK = [...STATUS, ...PREV];
const rank = r => { const i = ROLE_RANK.indexOf(r.role); return i < 0 ? 5 : i; };
const parentChain = (voc, v) => { const V = S.data.vocab?.[voc] || {}, c = []; for (let p = V[v]?.parent, n = 0; p && n < 8; p = V[p]?.parent, n++) c.push(term(voc, p)); return c; };

function packLanes(rows) {                          // greedy interval packing; sets .lane, returns the number of lanes
  const ends = [];
  for (const r of [...rows].sort((a, b) => a._a - b._a)) {
    let i = ends.findIndex(e => e <= r._a); if (i < 0) { i = ends.length; ends.push(0); }
    ends[i] = r._b; r.lane = i;
  }
  return ends.length;
}
function profileBands(P, tw) {                      // tw: the width of a track in px
  const s0 = P.start, s1 = endOf(P.end), span = Math.max(1, s1 - s0);
  const pct = y => 100 * (Math.max(s0, Math.min(s1, y)) - s0) / span;
  const px = r => (pct(r._b) - pct(r._a)) * tw / 100;
  const zh = S.lang === 'zh';
  const fits = (r, label) => px(r) > [...String(label)].length * (zh ? 12.5 : 6.6) + 12;      // a label only where it fits whole
  const seg = (r, cls, style, label, title) => { const shown = label && fits(r, label);          // the name starts with the visible label (axe)
    return `<button type="button" class="pb-seg ${cls}" style="left:${pct(r._a)}%;width:${Math.max(.6, pct(r._b) - pct(r._a))}%;${style}" data-k="${r._k}" title="${esc(title)}" aria-label="${esc(shown ? `${label} · ${title}` : title)}">${shown ? `<span>${esc(label)}</span>` : ''}</button>`; };
  const store = []; let out = '';
  for (const [attr, voc, kind] of ATTRS) {
    const rows = (P.attributes?.[attr] || []).map(r => ({ ...r, _a: r.start ?? s0, _b: Math.min(endOf(r.end), s1), _k: store.push([voc, r, attr]) - 1 }));
    if (!rows.length) continue;
    const head = `<div class="pb-head">${esc(en('attribute', attr))}</div>`;        // lane captions dropped (S542, Xuhui #2)
    if (kind === 'seq') {
      // a value whose name does not fit gets a number, read in the key under the band; neighbours too narrow even for a
      // number share one (S521 review D1)
      const n = packLanes(rows), keys = [];
      for (let ln = 0; ln < n; ln++) {
        let cl = null;
        for (const r of rows.filter(x => x.lane === ln).sort((x, y) => x._a - y._a)) {
          if (fits(r, term(voc, r.value))) { cl = null; continue; }
          if (cl && cl.wpx < 18) { cl.rs.push(r); cl.wpx += px(r); r._num = 0; continue; }
          cl = { rs: [r], wpx: px(r), no: keys.length + 1 }; keys.push(cl); r._num = cl.no;
        }
      }
      out += `<div class="pb-row pb-${attr}">${head}<div><div class="pb-track" style="height:${n * 30}px">${rows.map(r => `<div class="pb-lane" style="top:${r.lane * 30}px">${seg(r, 'seq', '', term(voc, r.value), `${term(voc, r.value)} · ${fr(r._a, r.end)}`)}${r._num ? `<span class="pb-num" style="left:${pct(r._a)}%">${r._num}</span>` : ''}</div>`).join('')}</div>
        ${keys.length ? `<div class="pb-keys">${keys.map(c => `<span><b class="pb-num k">${c.no}</b>${c.rs.map(r => `${esc(term(voc, r.value))} <span class="num">${fr(r._a, r.end)}</span>`).join('; ')}</span>`).join('')}</div>` : ''}</div></div>`;
    } else {
      const byVal = new Map(); for (const r of rows) { if (!byVal.has(r.value)) byVal.set(r.value, []); byVal.get(r.value).push(r); }
      const best = rs => Math.min(...rs.map(r => { const i = PREV.indexOf(r.role); return i < 0 ? 9 : i; }));
      const first = rs => Math.min(...rs.map(r => r._a));
      const V = S.data.vocab?.[voc] || {}, par = v => V[v]?.parent || '';
      // values that share a parent are shown under it; a value recorded together with its own child keeps the child under it
      const units = new Map();
      for (const [v, rs] of byVal) {
        const p = par(v), shared = p && [...byVal.keys()].filter(x => x !== v && (par(x) === p || x === p)).length;
        const key = byVal.has(p) ? p : shared ? p : v;
        if (!units.has(key)) units.set(key, { head: key, vals: [] });
        units.get(key).vals.push([v, rs]);
      }
      for (const [key, u] of units) if (u.vals.length === 1 && u.vals[0][0] === key) u.head = null;
      for (const u of units.values()) {
        if (u.head && !byVal.has(u.head)) u.vals.sort((x, y) => best(x[1]) - best(y[1]) || first(x[1]) - first(y[1]));
        else if (u.head) u.vals.sort((x, y) => (x[0] === u.head ? -1 : y[0] === u.head ? 1 : best(x[1]) - best(y[1])));
        u.rank = Math.min(...u.vals.map(([, rs]) => best(rs))); u.first = Math.min(...u.vals.map(([, rs]) => first(rs)));
      }
      const lane = ([v, rs], cls) => {
        const prev = rs.filter(r => PREV.includes(r.role) || !r.role), stat = rs.filter(r => STATUS.includes(r.role));
        const chain = parentChain(voc, v);
        return `<div class="pb-vrow ${cls}"><div class="pb-vname" title="${esc([term(voc, v), ...chain].join(' › '))}">${esc(term(voc, v))}</div><div class="pb-track v">
          ${prev.map(r => { const sh = SHADE[r.role] ?? 50, lab = has(r.share_pct) ? `${Math.round(r.share_pct)}%` : r.role ? roleShort(r.role, attr) : '';
            return seg(r, sh >= 78 ? 'prev hi' : 'prev', `--sh:${sh}%`, lab, `${term(voc, v)} · ${r.role ? roleLab(r.role, attr) + ' · ' : ''}${fr(r._a, r.end)}`); }).join('')}
          ${stat.map(r => seg(r, prev.length ? 'stat' : 'stat solo', '', prev.length ? '' : roleShort(r.role, attr), `${term(voc, v)} · ${roleLab(r.role, attr)} · ${fr(r._a, r.end)}`)).join('')}
        </div></div>`; };
      // a parent not recorded itself: a heading row with an outline over the years any of its members was recorded
      const headRow = u => { const all = u.vals.flatMap(([, rs]) => rs), a0 = Math.min(...all.map(r => r._a)), b0 = Math.max(...all.map(r => r._b));
        return `<div class="pb-vrow pb-par"><div class="pb-vname">${esc(term(voc, u.head))}<span class="lvl">${esc(V[u.head]?.level ? en('vocab_level', V[u.head].level) : '')}</span></div><div class="pb-track v"><i class="pb-span" style="left:${pct(a0)}%;width:${pct(b0) - pct(a0)}%"></i></div></div>`; };
      out += `<div class="pb-group pb-${attr}">${head}${[...units.values()].sort((x, y) => x.rank - y.rank || x.first - y.first).map(u =>
        !u.head ? lane(u.vals[0], '') : byVal.has(u.head) ? u.vals.map(x => lane(x, x[0] === u.head ? 'pb-par rec' : 'pb-child')).join('')
          : headRow(u) + u.vals.map(x => lane(x, 'pb-child')).join('')).join('')}</div>`;
    }
  }
  if (!out) return null;
  const tk = ticksFor(s0, s1, tw);
  const axis = `<div class="pb-row pb-axisrow"><div class="pb-head"></div><div class="pb-axis">${tk.map(y => `<span style="left:${pct(y)}%">${fy(y)}</span>`).join('')}</div></div>`;
  const legend = `<div class="pb-legend"><span>${t('pf.share')}:</span>${PREV.map(r => `<i style="--sh:${SHADE[r]}%"></i>${esc(roleShort(r))}`).join('')}
    <span class="pb-lstat"><i class="stat"></i>${t('pf.status')}</span></div>`;
  return { html: `<div class="pbands">${legend}${axis}${out}<div class="pb-grid">${tk.map(y => `<i style="left:${pct(y)}%"></i>`).join('')}</div></div>`, store };
}
function drawProfile(P, host) {
  const panel = host.parentNode.querySelector('.pb-panel');
  const tw = Math.max(240, host.clientWidth - (parseFloat(getComputedStyle(host).fontSize) || 16) * 11);
  const res = profileBands(P, tw); if (!res) return;
  host.innerHTML = res.html;
  host.querySelectorAll('.pb-seg').forEach(b => b.onclick = () => {
    host.querySelectorAll('.pb-seg[aria-pressed]').forEach(x => x.removeAttribute('aria-pressed')); b.setAttribute('aria-pressed', 'true');
    const [voc, r, attr] = res.store[+b.dataset.k], chain = parentChain(voc, r.value);
    panel.innerHTML = `<div class="why-h"><b>${esc(term(voc, r.value))}</b>${chain.length ? `<span class="dim small">${esc(chain.join(' › '))}</span>` : ''}${r.role ? `<span class="rolet b-${r.role}">${esc(roleLab(r.role, attr))}</span>` : ''}<span class="num">${fr(r.start ?? P.start, r.end, r.start_precision, r.end_precision)}</span>${has(r.share_pct) ? `<span>${fmtNum(r.share_pct, 0)}%${r.share_year ? ` (${fy(r.share_year)})` : ''}</span>` : ''}${r.scope === 'empire' ? `<span class="dim small">${t('pf.empire')}</span>` : ''}${TERM_ATTRS.includes(attr) ? `<a class="tlink" href="#/term/${r.value}">${t('tm.allpol')}</a>` : ''}</div>${L(r, 'note') ? `<p>${esc(L(r, 'note'))}</p>` : ''}`;
  });
}
// the cards: phones, and the fallback for print (S387 layout; parents named under the value since S522)
function profileCards(P) {
  const s0 = P.start, s1 = endOf(P.end), span = Math.max(1, s1 - s0);
  const pct = y => Math.max(0, Math.min(100, 100 * (y - s0) / span));
  let out = '';
  for (const [attr, voc, kind] of ATTRS) {
    const rows = [...(P.attributes?.[attr] || [])]; if (!rows.length) continue;
    rows.sort(kind === 'seq' ? ((a, b) => (a.start ?? s0) - (b.start ?? s0) || rank(a) - rank(b)) : ((a, b) => rank(a) - rank(b) || (a.start ?? s0) - (b.start ?? s0)));
    out += `<section class="pf pf-${attr}"><h3>${esc(en('attribute', attr))}<span class="n">${rows.length > 1 ? rows.length : ''}</span></h3><ul>${rows.map(r => {
      const a = r.start ?? s0, whole = a <= s0 && endOf(r.end) >= s1, note = L(r, 'note'), val = term(voc, r.value);
      const chain = kind === 'comp' ? parentChain(voc, r.value) : [];
      return `<li><div class="pf-main"><b class="pf-val">${esc(val)}</b>${r.role ? `<span class="rolet b-${r.role}">${esc(roleShort(r.role, attr))}</span>` : ''}${has(r.share_pct) ? `<span class="share">${fmtNum(r.share_pct, 0)}%${r.share_year ? ` <i>${fy(r.share_year)}</i>` : ''}</span>` : ''}${chain.length ? `<span class="pf-par">${esc(chain.join(' › '))}</span>` : ''}</div>
        <div class="pf-when">${whole ? `<span class="whole">${t('pf.whole')}</span>` : `<span class="num">${fr(a, r.end, r.start_precision, r.end_precision)}</span><span class="spark"><i style="left:${pct(a)}%;width:${Math.max(3, pct(endOf(r.end)) - pct(a))}%"></i></span>`}</div>
        ${note && note.toLowerCase() !== val.toLowerCase() ? `<p class="pf-note">${esc(note)}</p>` : ''}</li>`; }).join('')}</ul></section>`;
  }
  return out ? `<div class="pf-grid">${out}</div>` : '';
}
// v1.34 (S545, S544 D2 c): a colonial power's population axes as the home country or with its colonies; in the years an empire
// row covers, the build has put the empire rows in place of the home prevalence rows (attributes_empire)
const pfView = P => P._scope === 'empire' && P.attributes_empire ? { ...P, attributes: { ...P.attributes, ...P.attributes_empire } } : P;
function profile(P) {
  const cards = profileCards(pfView(P)); if (!cards) return '';
  const sw = P.attributes_empire ? `<div class="pf-scope"><div class="seg" role="group" aria-label="${t('pf.scope')}">${['home', 'empire'].map(k =>
    `<button type="button" data-scope="${k}" aria-pressed="${(P._scope || 'home') === k}">${t('pf.' + k)}</button>`).join('')}</div><span class="dim small">${t('pf.scope_note')}</span></div>` : '';
  return `${sw}<div class="pf-bands"><div class="pb-host" id="pb-host"></div><div class="pb-panel" aria-live="polite"><p class="dim">${t('pf.pick')}</p></div></div><div class="pf-cards">${cards}</div>`;
}
function wireScope(P, main, redraw) {
  main.querySelectorAll('.pf-scope button').forEach(b => b.onclick = () => {
    P._scope = b.dataset.scope;
    main.querySelectorAll('.pf-scope button').forEach(x => x.setAttribute('aria-pressed', x === b));
    const cards = main.querySelector('.pf-cards'); if (cards) cards.innerHTML = profileCards(pfView(P));
    const panel = main.querySelector('.pb-panel'); if (panel) panel.innerHTML = `<p class="dim">${t('pf.pick')}</p>`;
    redraw();
  });
}

// ---------- rulers: offices side by side on a true time scale, with the phases (S521 D2, built S522); or one list ----------
const COLLEGIAL = new Set(['title.consul', 'title.captain_regent', 'title.consular_tribune', 'title.decemvir']);
// the first day and month named in a ruler's note (or source note), to order holders within one year; none: data order
const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
const DAYRE = /(?:\b(\d{1,2})(?:\s*[–-]\s*\d{1,2})?\s+)?\b(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\b/;
function dayKey(r) {
  if (r._dk !== undefined) return r._dk;
  const m = DAYRE.exec(r.note_en || '') || DAYRE.exec(r.source_note_en || '');
  return (r._dk = m ? MONTHS.indexOf(m[2].slice(0, 3).toLowerCase()) * 40 + (+m[1] || 0) : 0);
}
const MIN = 22, TWO = 40;  // px: the smallest block (one line: name and years); from TWO px the years go on a second line
function rulerScale(P) {                            // px a year: a typical reign about 64 px; the polity under about 9,000 px
  const rs = (P.rulers || []).filter(r => has(r.start));
  const s0 = Math.min(P.start, ...rs.map(r => r.start)), s1 = Math.max(endOf(P.end), ...rs.map(r => r.end ?? r.start));
  const lens = rs.map(r => (r.end ?? endOf(P.end)) - r.start).filter(x => x >= 1).sort((a, b) => a - b);
  const med = lens.length ? lens[Math.floor(lens.length / 2)] : 10;
  return { s0, s1, k: Math.min(Math.max(0.5, Math.min(24, 64 / Math.max(1, med))), 9000 / Math.max(1, s1 - s0)) };
}
function rulersTime(P, rs, roles, zoom) {
  const { s0, s1, k: k0 } = rulerScale(P), k = k0 * zoom;
  const y = v => Math.round((v - s0) * k) + 8, H = y(s1) + 16;
  const inc = r => incumbent(P, r);
  // one office: co-holders share a block; overlapping reigns get side lanes; short reigns are grouped
  const col = role => {
    const xs = rs.filter(r => r.role === role).sort((a, b) => a.start - b.start || (a.end ?? 1e9) - (b.end ?? 1e9) || dayKey(a) - dayKey(b));
    // S533: only co-holders (same start and same end) share a block. S535 (S534 D5 a): with year-only dates two holders who
    // follow each other within one year have the same years too, so a block is shared only in a collegial office (consuls,
    // captains regent, consular tribunes, decemvirs) or for the same reign of more than a year; same-year successions
    // ("Otho & Vitellius 69") get their own blocks, in the order of the date in their note, else in data order
    const same = (a, b) => a.start === b.start && (a.end ?? null) === (b.end ?? null)
      && ((a.end ?? PRESENT()) > a.start || (COLLEGIAL.has(a.title) && COLLEGIAL.has(b.title)));
    const byStart = []; for (const r of xs) { const g = byStart.at(-1); if (g && same(g.rs[0], r)) g.rs.push(r); else byStart.push({ a: r.start, rs: [r] }); }
    for (const g of byStart) g.b = Math.max(...g.rs.map(r => r.end ?? (inc(r) ? PRESENT() : r.start + 1)));
    const lanes = []; for (const g of byStart) { let i = lanes.findIndex(l => l.at(-1).b <= g.a); if (i < 0) { i = lanes.length; lanes.push([]); } lanes[i].push(g); g.lane = i; }
    const blocks = [];
    for (const lane of lanes) {
      let cur = null;
      for (const g of lane) {
        const short = y(g.b) - y(g.a) < MIN;
        if (cur && cur.short && short && y(g.a) - y(cur.a) < MIN) { cur.gs.push(g); cur.b = Math.max(cur.b, g.b); continue; }
        cur = { a: g.a, b: g.b, gs: [g], short, lane: g.lane }; blocks.push(cur);
      }
    }
    // a block keeps its true top unless the block above needed its minimum height: then it starts just below it and still
    // ends at its true end, so the scale stays true for every reign longer than a few px
    for (const lane of lanes.keys()) {
      let bottom = -1e9;
      for (const bl of blocks.filter(b => b.lane === lane).sort((a, b) => a.a - b.a)) {
        bl.top = Math.max(y(bl.a), bottom + 2); bl.h = Math.max(MIN, y(bl.b) - bl.top); bottom = bl.top + bl.h;
      }
    }
    // side lanes only where reigns overlap
    for (const bl of blocks) bl.nl = 1 + Math.max(bl.lane, ...blocks.filter(o => o !== bl && o.top < bl.top + bl.h && bl.top < o.top + o.h).map(o => o.lane));
    return blocks;
  };
  const cols = roles.map(role => ({ role, blocks: col(role) }));
  const tkV = ticksFor(s0, s1, H * 70 / 48);          // a year mark at least every 48 px
  const sep = S.lang === 'zh' ? '、' : ' & ';
  const block = (bl, role) => {
    const people = bl.gs.flatMap(g => g.rs), w = `calc(${100 / bl.nl}% - 4px)`, left = `calc(${100 * Math.min(bl.lane, bl.nl - 1) / bl.nl}% + 2px)`;
    if (people.length > 1 && bl.gs.length > 1) return `<button type="button" class="rt-blk grp r-${role}" style="top:${bl.top}px;height:${bl.h}px;left:${left};width:${w}" data-ids="${people.map(r => r.id).join(',')}" aria-haspopup="true"><b>${t('rt.n', people.length)}</b> <span class="num">${fr(bl.a, bl.b)}</span></button>`;
    const r = people[0], len = (r.end ?? (inc(r) ? PRESENT() : null)) - r.start;
    // S552 (Xuhui #3): the title is always shown — on its own line in a tall block, after the years in a short one; a click
    // or tap opens the details (name, years, title, remark), which a phone cannot get from the hover title
    const tt = [...new Set(people.map(x => term('titles', x.title)).filter(Boolean))].join(sep);
    return `<div class="rt-blk r-${role}${inc(r) ? ' now' : ''}${bl.h < TWO ? ' one' : ''}${r.acting ? ' acting' : ''}" style="top:${bl.top}px;height:${bl.h}px;left:${left};width:${w}" title="${esc(people.map(x => `${L(x)} · ${term('titles', x.title)} · ${frRuler(x, inc(x))}`).join('\n'))}" data-ids="${people.map(x => x.id).join(',')}" role="button" tabindex="0" aria-haspopup="true">
      <b>${esc(people.map(x => L(x)).join(sep))}</b><span class="num">${frRuler(r, inc(r))}${len > 0 ? ` · ${t('ru.len', len)}` : ''}${bl.h <= 62 && tt ? `<span class="tt"> · ${esc(tt)}</span>` : ''}</span>${bl.h > 62 && tt ? `<span class="tt">${esc(tt)}</span>` : ''}</div>`;
  };
  const phs = (P.phases || []).map((ph, i) => `<div class="rt-ph ${i % 2 ? 'alt' : ''}" style="top:${y(ph.start)}px;height:${Math.max(MIN, y(endOf(ph.end)) - y(ph.start))}px;--sc:${scoreColor(ph.score)}" title="${esc(L(ph) || t('p.phase'))} · ${fr(ph.start, ph.end)}">
      <b>${esc(L(ph) || t('p.phase'))}</b><span class="num">${fr(ph.start, ph.end)}</span>${scoreBlock(ph.score, 'sm')}</div>`).join('');
  const gtc = `var(--rt-y) var(--rt-p) repeat(${cols.length}, minmax(var(--rt-o), 1fr))`;
  return `<div class="ctl rt-ctl"><div class="seg" role="group" aria-label="${t('rt.fit')}"><button type="button" data-z="-1" aria-label="${t('rt.out')}">−</button><button type="button" data-z="0">${t('rt.fit')}</button><button type="button" data-z="1" aria-label="${t('rt.in')}">+</button></div>
      <span class="small dim">${t('rt.scale', Math.round(k * 100) / 100)}</span></div>
    <div class="rt-wrap" tabindex="0" role="region" aria-label="${t('sec.rulers')}"><div class="rt">
      <div class="rt-head" style="grid-template-columns:${gtc}"><span></span><span class="rt-phh">${t('ch.phases')}</span>${cols.map(c => `<span class="r-${c.role}"><i class="dot r-${c.role}"></i>${esc(en('ruler_role', c.role))}</span>`).join('')}</div>
      <div class="rt-body" style="grid-template-columns:${gtc};height:${H}px">
        <div class="rt-ruler">${tkV.map(v => `<span style="top:${y(v)}px">${fy(v)}</span>`).join('')}</div>
        <div class="rt-col rt-phases">${phs}</div>
        ${cols.map(c => `<div class="rt-col">${c.blocks.map(b => block(b, c.role)).join('')}</div>`).join('')}
        <div class="rt-lines">${tkV.map(v => `<i style="top:${y(v)}px"></i>`).join('')}</div>
      </div></div><div class="rt-pop" hidden></div></div>`;
}
function rulers(P) {
  const rs = P.rulers || []; if (!rs.length) return `<p class="dim">${t('ru.none')}</p>`;
  const roles = ROLE_ORDER.filter(r => rs.some(x => x.role === r)), dated = rs.some(r => has(r.start));
  return `<div class="ctl">${dated ? `<div class="seg" role="group" id="ru-view"><button type="button" data-v="cols" aria-pressed="true">${t('ru.cols')}</button><button type="button" data-v="list" aria-pressed="false">${t('ru.list')}</button></div>` : ''}
    ${roles.length > 1 ? `<div class="chipset" role="group" aria-label="${t('ru.offices')}">${roles.map(r => `<button type="button" data-role="${r}" aria-pressed="true"><i class="dot r-${r}"></i>${esc(en('ruler_role', r))}<span class="n">${rs.filter(x => x.role === r).length}</span></button>`).join('')}</div>` : ''}
    <label class="fld grow"><input type="search" id="ru-q" placeholder="${t('ru.find')}" aria-label="${t('ru.find')}"></label>
    <span class="ru-opts"><label class="chk"><input type="checkbox" id="ru-notes"> ${t('ru.notes')}</label>
    <label class="chk"><input type="checkbox" id="ru-src"> ${t('ru.src')}</label></span></div>
    <p class="hint-scroll" id="ru-hint">${t('hint.cols')}</p><div id="ru-out"></div><div class="more" id="ru-more"></div>`;
}
const rkey = r => r.start ?? r.end ?? 1e9;
function wireRulers(P, root) {
  const out = root.querySelector('#ru-out'); if (!out) return;
  const on = new Set(ROLE_ORDER), viewBox = root.querySelector('#ru-view'); let view = viewBox ? 'cols' : 'list', lim = 80, zoom = 1;
  const all = [...P.rulers].sort((a, b) => rkey(a) - rkey(b) || (a.end ?? 1e9) - (b.end ?? 1e9) || ROLE_ORDER.indexOf(a.role) - ROLE_ORDER.indexOf(b.role));
  const undated = all.filter(r => !has(r.start)).length;
  const render = () => {
    const q = (root.querySelector('#ru-q').value || '').toLowerCase(), o = { notes: root.querySelector('#ru-notes').checked, src: root.querySelector('#ru-src').checked };
    const rs = all.filter(r => on.has(r.role) && (!q || (r.name_en + r.name_zh + (r.alt_name_en || '') + (r.alt_name_zh || '')).toLowerCase().includes(q)));
    const time = view === 'cols' && !q;
    let left = 0;
    if (time) {
      const ds = rs.filter(r => has(r.start)), roles = ROLE_ORDER.filter(r => ds.some(x => x.role === r));
      out.innerHTML = rulersTime(P, ds, roles, zoom) + (undated ? `<p class="small dim">${t('rt.undated', undated)}</p>` : '');
      out.querySelectorAll('[data-z]').forEach(b => b.onclick = () => { const d = +b.dataset.z; zoom = d === 0 ? 1 : d > 0 ? Math.min(8, zoom * 1.6) : Math.max(.15, zoom / 1.6); render(); });
      const wrap = out.querySelector('.rt-wrap'), pop = out.querySelector('.rt-pop');
      const open = b => {
        const xs = b.dataset.ids.split(',').map(id => P.rulers.find(r => r.id === id));
        if (b.classList.contains('grp')) pop.innerHTML = `<b>${fr(xs[0].start, Math.max(...xs.map(r => r.end ?? r.start)))}</b><ul>${xs.map(r => `<li><b>${esc(L(r))}</b> <span class="num">${frRuler(r, false)}</span> · ${esc(term('titles', r.title))}</li>`).join('')}</ul>`;
        else pop.innerHTML = xs.map(r => { const n = rnote(r), i = incumbent(P, r);   // S552: one reign's details
          return `<div class="rp1"><b>${esc(L(r))}</b>${other(r) ? ` <span class="alt">${esc(other(r))}</span>` : ''}${r.acting ? ` <span class="acting">${t('p.acting')}</span>` : ''}
            <div class="small"><span class="num">${frRuler(r, i)}</span> · ${esc(term('titles', r.title) || en('ruler_role', r.role))}</div>${n.text ? `<p class="small dim">${esc(n.text)}</p>` : ''}</div>`; }).join('');
        const br = b.getBoundingClientRect(), hr = wrap.getBoundingClientRect();
        pop.style.top = (br.bottom - hr.top + wrap.scrollTop + 4) + 'px';
        pop.style.left = Math.max(4, Math.min(br.left - hr.left + wrap.scrollLeft + 8, wrap.scrollWidth - 300)) + 'px'; pop.hidden = false;
      };
      out.querySelectorAll('.rt-blk[data-ids]').forEach(b => {
        b.onclick = ev => { ev.stopPropagation(); open(b); };
        if (!b.classList.contains('grp')) b.onkeydown = ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); ev.stopPropagation(); open(b); } };
      });
      wrap.addEventListener('click', ev => { if (!ev.target.closest('.rt-pop')) pop.hidden = true; });
      wrap.addEventListener('keydown', ev => { if (ev.key === 'Escape') pop.hidden = true; });
    } else {
      const nc = o.notes || o.src;            // the note column only when notes or sources are ticked (S520 #8)
      out.innerHTML = `<div class="tbl-wrap" tabindex="0"><table class="tbl rulers"><thead><tr><th>${t('col.years')}</th><th>${t('col.name')}</th><th>${t('col.title')}</th>${nc ? `<th>${t('col.note')}</th>` : ''}</tr></thead><tbody>${rs.slice(0, lim).map(r => {
        const inc = incumbent(P, r), n = rnote(r), len = has(r.start) && (has(r.end) || inc) ? endOf(r.end) - r.start : null;
        return `<tr class="${inc ? 'now' : ''}"><td class="yrs"><b>${frRuler(r, inc)}</b>${len > 0 ? `<span class="len">${t('ru.len', len)}</span>` : ''}</td>
        <td><span class="ruler-name">${esc(L(r))}</span>${other(r) ? ` <span class="alt">${esc(other(r))}</span>` : ''}${r.acting ? ` <span class="acting">${t('p.acting')}</span>` : ''}${L(r, 'alt_name') ? `<div class="alt">${esc(L(r, 'alt_name'))}</div>` : ''}</td>
        <td><span class="role r-${r.role}">${esc(term('titles', r.title) || en('ruler_role', r.role))}</span></td>
        ${nc ? `<td class="rn">${o.notes && n.text ? esc(n.text) : ''}${o.src && n.cite ? `<div class="cite">${esc(n.cite)}</div>` : ''}</td>` : ''}</tr>`; }).join('')}</tbody></table></div>`;
      left = rs.length - lim;
    }
    root.querySelector('#ru-hint').hidden = !time;
    root.querySelector('.ru-opts').hidden = time;          // notes and sources belong to the list
    const m = root.querySelector('#ru-more');
    m.innerHTML = left > 0 ? `<button type="button" class="btn ghost">${t('tbl.more', left)}</button>` : '';
    m.firstChild && (m.firstChild.onclick = () => { lim += 1000; render(); });
  };
  root.querySelectorAll('[data-role]').forEach(b => b.onclick = () => {
    const r = b.dataset.role; on.has(r) ? on.delete(r) : on.add(r); b.setAttribute('aria-pressed', on.has(r)); lim = 80; render(); });
  viewBox?.querySelectorAll('button').forEach(b => b.onclick = () => { view = b.dataset.v; viewBox.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    lim = 80; render(); });
  for (const id of ['#ru-q', '#ru-notes', '#ru-src']) root.querySelector(id).addEventListener(id === '#ru-q' ? 'input' : 'change', render);
  render();
}

// ---------- relations: predecessors → this polity → successors, then a timeline of every relation (S521 D3, built S522) ----------
const GROUP = { out: { succeeded_by: 'after', split_from: 'before', restoration_of: 'before', claims_succession_of: 'before', merged_into: 'after', vassal_of: 'up', member_of: 'up' },
                in: { succeeded_by: 'before', split_from: 'after', restoration_of: 'after', claims_succession_of: 'after', merged_into: 'absorbed', vassal_of: 'down', member_of: 'down' } };
const KORDER = ['before', 'after', 'up', 'down', 'absorbed'];
const relLabel = (type, dir) => t(`rel.${dir}.${type}`);
function relations(P) {
  const R = P.relations || []; if (!R.length) return '';
  const ps = P.start, pe = endOf(P.end), span = Math.max(1, pe - ps), pad = Math.max(8, Math.round(span * .12));
  const a = ps - pad, b = Math.min(PRESENT(), pe + pad), pct = v => 100 * (Math.max(a, Math.min(b, v)) - a) / Math.max(1, b - a);
  const lanes = {}, noted = [];
  for (const r of R) {
    const dir = has(r.to) ? 'out' : 'in', o = dir === 'out' ? r.to : r.from, kind = GROUP[dir][r.type], op = S.byId[o]; if (!kind || !op) continue;
    const oe = endOf(op.end), ov0 = Math.max(ps, op.start), ov1 = Math.min(pe, oe);
    let x0, x1, point = false;
    if (kind === 'up' || kind === 'down') { x0 = r.start ?? ov0; x1 = r.end ?? ov1; }
    else { point = true; x0 = x1 = r.start ?? (kind === 'before' ? (oe <= pe ? oe : ps) : kind === 'after' ? (op.start >= ps ? op.start : pe) : oe); }
    const L0 = { r, o, op, dir, kind, x0, x1, point, oe };
    (lanes[kind] ??= []).push(L0); if (L(r, 'note')) noted.push(L0);
  }
  const key = k => k === 'before' || k === 'after';
  const when = l => has(l.r.start) ? (l.point ? fy(l.r.start) : fr(l.x0, l.r.end ?? l.x1)) : '';
  const lane = l => `<a class="rl-lane k-${l.kind}${key(l.kind) ? ' key' : ''}" href="#/polity/${l.o}" data-note="${esc(L(l.r, 'note'))}" data-lab="${esc(relLabel(l.r.type, l.dir))}${when(l) ? ' · ' + when(l) : ''}">
      <span class="rl-name">${nameHtml(l.op)}</span><span class="rl-track">
        <i class="rl-life" style="left:${pct(l.op.start)}%;width:${Math.max(.4, pct(l.oe) - pct(l.op.start))}%"></i>
        ${l.op.start < a ? '<i class="rl-more l">‹</i>' : ''}${l.oe > b ? '<i class="rl-more r">›</i>' : ''}
        ${(l.kind === 'before' && l.x0 < ps) || (l.kind === 'after' && l.x0 > pe) ? `<i class="rl-link" style="left:${Math.min(pct(l.x0), pct(l.kind === 'before' ? ps : pe))}%;width:${Math.abs(pct(l.x0) - pct(l.kind === 'before' ? ps : pe))}%"></i>` : ''}
        ${l.point ? `<i class="rl-pt" style="left:${pct(l.x0)}%"></i>` : `<i class="rl-rel" style="left:${pct(l.x0)}%;width:${Math.max(.6, pct(l.x1) - pct(l.x0))}%"></i>`}
      </span><span class="rl-type">${esc(relLabel(l.r.type, l.dir))}${when(l) ? `<span class="num"> · ${when(l)}</span>` : ''}</span></a>`;
  // the predecessors and successors as cards on either side of this polity (S521 review D3: emphasised)
  const card = l => `<a class="rl-card" href="#/polity/${l.o}"><b>${nameHtml(l.op)}</b><span class="num">${fr(l.op.start, l.op.end)}</span><span class="rl-ty">${esc(relLabel(l.r.type, l.dir))}${has(l.r.start) ? ` · ${fy(l.r.start)}` : ''}</span></a>`;
  const bef = [...(lanes.before || [])].sort((x, y) => x.x0 - y.x0), aft = [...(lanes.after || [])].sort((x, y) => x.x0 - y.x0);
  const none = `<span class="dim small">${t('rl.none')}</span>`;
  const strip = `<div class="rl-strip"><div class="rl-side l"><span class="rl-cap">${t('rel.before')}</span>${bef.map(card).join('') || none}</div>
      <span class="arr" aria-hidden="true">→</span><div class="rl-me"><b>${nameHtml(asIdx(P))}</b><span class="num">${fr(P.start, P.end)}</span></div><span class="arr" aria-hidden="true">→</span>
      <div class="rl-side r"><span class="rl-cap">${t('rel.after')}</span>${aft.map(card).join('') || none}</div></div>`;
  const tk = ticksFor(a, b, 760);
  const notes = noted.length ? `<details class="fold"><summary>${t('rl.notes', noted.length)}</summary><ul class="rl-notes">${noted.sort((x, y) => KORDER.indexOf(x.kind) - KORDER.indexOf(y.kind) || x.x0 - y.x0).map(l =>
    `<li><span class="num">${when(l)}</span> ${plink(l.o)} <span class="rolet">${esc(relLabel(l.r.type, l.dir))}</span><p>${esc(L(l.r, 'note'))}</p></li>`).join('')}</ul></details>` : '';
  return `${strip}
    <div class="rl"><div class="rl-axis"><span class="rl-name"></span><span class="rl-track">${tk.map(v => `<span style="left:${pct(v)}%">${fy(v)}</span>`).join('')}</span><span class="rl-type"></span></div>
    <div class="rl-body"><div class="rl-bg"><span class="rl-name"></span><span class="rl-track"><i class="rl-self${pct(ps) < 4 ? ' at-l' : ''}${pct(pe) > 96 ? ' at-r' : ''}" style="left:${pct(ps)}%;width:${pct(pe) - pct(ps)}%"><b class="s">${fy(ps)}</b><b class="e">${P.end == null ? t('present') : fy(pe)}</b></i>${tk.map(v => `<i class="rl-tick" style="left:${pct(v)}%"></i>`).join('')}</span><span class="rl-type"></span></div>
    ${KORDER.filter(k => lanes[k]).map(k => `<div class="rl-group k-${k}"><h3>${t('rel.' + k)}<span class="n">${lanes[k].length}</span></h3>${[...lanes[k]].sort((x, y) => x.x0 - y.x0).map(lane).join('')}</div>`).join('')}
    </div></div>
    <p class="small dim">${t('rl.legend')}</p>${notes}`;
}
function unionsBlock(P) {
  return `<section class="rel rel-union"><h3>${t('sec.unions')}<span class="n">${P.unions.length}</span></h3><ul>${P.unions.map(u => `<li><span class="ry num">${(u.ranges || []).map(r => fr(r.start, r.end)).join(', ')}</span>
    <span class="rn2"><a href="#/union/${u.id}">${esc(L(u))}</a></span><span class="rt">${t('u.with')} ${(u.partners || []).map(x => plink(x.id)).join(S.lang === 'zh' ? '、' : ', ')}</span>
    ${L(u, 'note') ? `<p>${esc(L(u, 'note'))}</p>` : ''}</li>`).join('')}</ul></section>`;
}

// ---------- events, with the milestones the record itself implies ----------
function derivedText(P, e) {
  switch (e.kind) {
    case 'start': return t('tl.start');
    case 'end': return t('tl.end');
    case 'gap': return t('tl.gap');
    case 'restored': return t('tl.restored');
    case 'relation': return t('tl.rel', esc(relLabel(e.type, e.direction)), plink(e.other));
    case 'relation_end': return t('tl.relend', esc(relLabel(e.type, e.direction)), plink(e.other));
    case 'union_join': return t('tl.ujoin', `<a href="#/union/${e.union}">${esc(L((P.unions || []).find(u => u.id === e.union)) || e.union)}</a>`);
    case 'union_leave': return t('tl.uleave', `<a href="#/union/${e.union}">${esc(L((P.unions || []).find(u => u.id === e.union)) || e.union)}</a>`);
    case 'attribute': return e.attribute === 'capital' ? t('tl.capital', esc(term('places', e.value))) : e.attribute === 'government_type' ? t('tl.gov', esc(term('government_types', e.value))) : null;
  }
  return null;
}
function events(P) {
  const tl = (P.timeline || []).filter(e => e.kind !== 'attribute' || ['capital', 'government_type'].includes(e.attribute));
  if (!tl.length) return '';
  const phs = P.phases?.length ? P.phases : [{ start: P.start, end: P.end }];
  let out = `<div class="ctl"><span class="evleg"><i class="mk ek-pol"></i>${t('ek.pol')}<i class="mk ek-war"></i>${t('ek.war')}<i class="mk ek-ter"></i>${t('ek.ter')}<i class="mk ek-dip"></i>${t('ek.dip')}<i class="mk ek-soc"></i>${t('ek.soc')}<i class="mk ek-der"></i>${t('ek.der')}</span></div>`;
  let cur = null, buf = '', n = 0;
  const openAll = tl.length <= 60;
  const flush = () => { if (cur) out += `<details class="ev-phase"${openAll ? ' open' : ''}><summary>${scoreBlock(cur.score, 'sm')}<span>${esc(L(cur) || label(P))}</span><span class="yrs num">${fr(cur.start, cur.end)}</span><span class="n">${n}</span></summary>${buf}</details>`; buf = ''; n = 0; };
  for (const e of tl) {
    const ph = phs.slice().reverse().find(p => p.start <= e.year) || phs[0];
    let row;
    if (e.kind === 'event') {
      const note = L(e, 'note');
      row = `<div class="ev" id="ev-${e.id}"><div class="when"><b>${fr(e.year, e.end ?? e.year)}</b></div><span class="mk ek-${evKind(e.type)}"></span><div>
        <div class="nm">${esc(L(e))}</div><div class="meta">${esc(term('event_types', e.type))}${e.role === 'affected' ? ' · ' + esc(en('event_role', 'affected')) : ''}${e.marks ? ' · ' + esc(en('event_marks', e.marks)) : ''}</div>
        ${note ? `<p class="note">${esc(note)}</p>` : ''}</div></div>`;
    } else {
      const txt = derivedText(P, e); if (!txt) continue;
      row = `<div class="ev derived"><div class="when">${fy(e.year)}</div><span class="mk ek-der"></span><div class="dtx">${txt}</div></div>`;
    }
    if (ph !== cur) { flush(); cur = ph; }
    buf += row; if (e.kind === 'event') n++;
  }
  flush();
  return out;
}

// ---------- names, flags, sources ----------
function names(P) {
  if (!P.names?.length) return '';
  const order = ['official', 'native', 'conventional', 'historiographic', 'alternative'];   // native: own-language official names (S535)
  return `<div class="tbl-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${t('col.name')}</th><th>${t('col.type')}</th><th>${t('col.years')}</th><th>${t('col.note')}</th></tr></thead><tbody>
    ${[...P.names].sort((a, b) => order.indexOf(a.type) - order.indexOf(b.type) || (a.start ?? -1e9) - (b.start ?? -1e9)).map(n => `<tr>
      <td><span class="ruler-name">${esc(L(n))}</span>${other(n) ? ` <span class="alt">${esc(other(n))}</span>` : ''}</td><td><span class="role nt-${n.type}">${esc(en('name_type', n.type).replace(/ name$/, ''))}</span></td>
      <td class="yrs">${has(n.start) ? `<b>${fr(n.start, n.end)}</b>` : ''}</td><td class="rn">${esc(L(n, 'note'))}</td></tr>`).join('')}
    </tbody></table></div>`;
}
function flags(P) {
  if (!P.flags?.length) return '';
  return `<div class="flag-grid">${P.flags.map(f => `<figure>
    <div class="flag-frame">${f.image ? `<img src="${esc(f.image)}" alt="${esc(L(f))}" loading="lazy" onerror="this.parentNode.classList.add('none');this.remove()">` : ''}</div>
    <figcaption><b>${esc(L(f) || t('ch.flag'))}</b><span class="num">${fr(f.start, f.end)}</span><span class="dim">${esc(en('flag_evidence', f.evidence).split(' (')[0].split('（')[0])}</span>
    ${L(f, 'note') ? `<p>${esc(L(f, 'note'))}</p>` : ''}</figcaption></figure>`).join('')}</div>`;
}
function sources(P) {
  const ss = Object.entries(P.sources || {});
  const ext = [P.enwiki && `<a class="chip" href="https://en.wikipedia.org/wiki/${encodeURIComponent(P.enwiki.replace(/ /g, '_'))}" rel="noopener">Wikipedia</a>`,
               P.wikidata && `<a class="chip" href="https://www.wikidata.org/wiki/${P.wikidata}" rel="noopener">Wikidata</a>`].filter(Boolean);
  const note = P.note_place === 'sources' ? (P[`note_${S.lang}`] || P.note_en) : '';
  // S534 (item 5): the evidence level, moved here from under the name
  const ev = `<div class="ev-line"><span class="k">${t('p.tier')}</span>${['A', 'B', 'C'].map(x => `<span class="ev-step${x === P.evidence_tier ? ' on' : ''}">${x === 'A' ? '' : tierMark(x, 'inl')}${esc(en('evidence_tier', x))}</span>`).join('')}<p class="small dim">${esc(t('ev.' + P.evidence_tier))}</p></div>`;
  // the reference links and the note on coverage sit here, not under the heading (S520 #4, D4 b)
  return `${ev}${ext.length || note ? `<div class="src-top">${ext.length ? `<div class="chips">${ext.join('')}</div>` : ''}${note ? `<p class="note-box">${esc(note)}</p>` : ''}</div>` : ''}
    <details class="fold"><summary>${t('p.spannotes')}</summary>${P.spans.map(s => `<p class="note-box"><b class="num">${fr(s.start, s.end, s.start_precision, s.end_precision)}</b> ${esc(L(s, 'note'))}</p>`).join('')}</details>
    <details class="fold"><summary>${t('p.srclist', ss.length)}</summary><ol class="src">${ss.map(([k, s]) => `<li>${s.url ? `<a href="${esc(s.url)}" rel="noopener">${esc(s.citation || s.url)}</a>` : esc(s.citation)}${s.accessed ? ` <span class="faint">(${esc(s.accessed)})</span>` : ''}</li>`).join('')}</ol></details>
    ${P.cliopatria?.length ? `<p class="small dim">${t('p.clio')}: ${P.cliopatria.map(c => `${esc(c.name)} <span class="faint">(${esc(en('crosswalk_relation', c.relation))})</span>`).join('; ')}</p>` : ''}`;
}

// ---------- page ----------
// The sections are tabs (Xuhui, S390): #/polity/P00681/rulers opens one; #/polity/P00681/1592 opens the chronicle at a year.
route(/^\/polity\/(P\d{5})(?:\/(-?\d+))?(?:\/([a-z]+))?$/, async (m, main, live) => {
  await core();
  const id = m[1];
  const P = await loadPolity(id);
  if (!P) {
    const ret = await load('retired');
    if (ret[id]) { location.replace((ret[id].startsWith('X') ? '#/excluded/' : '#/polity/') + ret[id]); return; }   // S552: a removed polity -> its Not included row
    return `<div class="page"><h1>${t('err.nf')}</h1><p>${t('p.nf', esc(id))}</p></div>`;
  }
  if (!live()) return;
  document.title = `${label(P)} · Historical Polities`;
  const parts = {
    chron: `<p class="hint-scroll">${t('hint.chron')}</p><div class="chron" id="chron" tabindex="0" role="region" aria-label="${t('sec.chron')}"></div><div class="readout" id="readout" aria-live="polite"></div>`,
    map: S.data.meta?.counts?.mapped_polities ? '<div id="pmap"></div>' : '',        // Stage 5f (S528): the polity through its years on a map
    rating: ratings(P),
    profile: profile(P),
    rulers: rulers(P),
    relations: relations(P) + (P.unions?.length ? unionsBlock(P) : ''),
    events: events(P),
    names: names(P),
    flags: flags(P),
    sources: sources(P),
  };
  const present = Object.keys(parts).filter(k => parts[k]);
  const count = { rulers: P.rulers?.length, events: (P.timeline || []).filter(e => e.kind === 'event').length, flags: P.flags?.length, names: P.names?.length, relations: P.relations?.length };
  let tab = present.includes(m[3]) ? m[3] : present[0];
  main.innerHTML = `<article class="page">${header(P)}
    <nav class="toc tabs" role="tablist" aria-label="${t('p.toc')}">${present.map(k => `<a href="#/polity/${id}/${k}" role="tab" data-sec="${k}" aria-selected="${k === tab}">${t('sec.' + k)}${count[k] ? `<span class="n">${fmtNum(count[k], 0)}</span>` : ''}</a>`).join('')}</nav>
    ${present.map(k => `<section class="blk" id="s-${k}" role="tabpanel"${k === tab ? '' : ' hidden'}><h2 class="sr-only">${t('sec.' + k)}</h2>${parts[k]}</section>`).join('')}</article>`;
  const ro = main.querySelector('#readout'), toc = main.querySelector('.toc');
  const peak = (P.phases || []).reduce((a, b) => (b.score ?? 0) > (a?.score ?? -1) ? b : a, null);
  let year = m[2] !== undefined ? +m[2] : peak ? Math.round((peak.start + endOf(peak.end)) / 2) : P.start;
  const pbHost = main.querySelector('#pb-host'); let pbW = 0, pm = null;
  const drawPf = force => { if (pbHost && pbHost.clientWidth && (force || Math.abs(pbHost.clientWidth - pbW) > 20)) { pbW = pbHost.clientWidth; drawProfile(pfView(P), pbHost); } };
  const draw = () => { const c = main.querySelector('#chron'); if (!c.clientWidth) return; chronicle(P, c, y => { year = y; ro.innerHTML = readoutHtml(P, y); })(year); };
  const show = (k, push) => {
    tab = k;
    toc.querySelectorAll('a').forEach(a => a.setAttribute('aria-selected', a.dataset.sec === k));
    main.querySelectorAll('section.blk').forEach(sec => sec.hidden = sec.id !== 's-' + k);
    if (k === 'chron') draw();
    if (k === 'map') { pm = pm || polityMap(main.querySelector('#pmap'), P, { getYear: () => year, setYear: y => { year = y; } }); pm.show(); }
    if (k === 'profile') drawPf();
    if (push) { replaceHash(`#/polity/${id}/${k}`); if (toc.getBoundingClientRect().top < 62) window.scrollTo(0, window.scrollY + main.querySelector('#s-' + k).getBoundingClientRect().top - 112); }
  };
  toc.querySelectorAll('a').forEach(a => a.onclick = ev => { ev.preventDefault(); show(a.dataset.sec, true); a.scrollIntoView({ block: 'nearest', inline: 'nearest' }); });
  main.querySelector('#chron').addEventListener('hp-event', ev => {       // a click on an event dot in the chronicle opens it in the Events tab
    const el = document.getElementById('ev-' + ev.detail); if (!el) return;
    show('events', true); el.closest('.ev-phase')?.setAttribute('open', ''); el.scrollIntoView({ block: 'center' }); el.classList.add('flash'); setTimeout(() => el.classList.remove('flash'), 1600);
  });
  show(tab, false);
  const why = main.querySelector('#why'), btns = [...main.querySelectorAll('.rs button')];
  if (why && btns.length) {
    const pick = b => { btns.forEach(x => x.setAttribute('aria-pressed', 'false')); b.setAttribute('aria-pressed', 'true'); why.innerHTML = whyHtml(P, b.dataset.ph, b.dataset.d); };
    btns.forEach(b => b.onclick = () => pick(b));
  }
  wireRulers(P, main);
  wireScope(P, main, () => drawPf(true));
  main.querySelectorAll('.rl-lane').forEach(a => { a.onmousemove = ev => tip(`<b>${esc(a.dataset.lab)}</b>${a.dataset.note ? `<br>${esc(a.dataset.note)}` : ''}`, ev); a.onmouseleave = () => tip(null); });
  let w = main.querySelector('#chron').clientWidth;
  const obs = new ResizeObserver(() => { if (!live()) return obs.disconnect(); const c = main.querySelector('#chron'); if (c && c.clientWidth && Math.abs(c.clientWidth - w) > 20) { w = c.clientWidth; draw(); } if (tab === 'profile') drawPf(); });
  obs.observe(main.querySelector('#chron')); if (pbHost) obs.observe(pbHost);
}, null);
