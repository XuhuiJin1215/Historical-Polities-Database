// Polity page: everything about one polity (S386; redesigned S387)
import { S, t, L, other, route, core, load, loadPolity, esc, fr, fy, frRuler, term, en, linScale, scoreColor, textOn, gchip, gstrip, gradeTiles, scoreBlock, DIMS,
         svgEl, tip, TOUCH, replaceHash, fmtNum, fmtArea, fmtPop, avatar, plink, nameHtml, contId, scrub, internalNote, splitNote, PRESENT, endOf } from './app.js';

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
  const ext = [P.enwiki && `<a class="chip" href="https://en.wikipedia.org/wiki/${encodeURIComponent(P.enwiki.replace(/ /g, '_'))}" rel="noopener">Wikipedia</a>`,
               P.wikidata && `<a class="chip" href="https://www.wikidata.org/wiki/${P.wikidata}" rel="noopener">Wikidata</a>`].filter(Boolean);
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
  const note = P[`note_${S.lang}`] || P.note_en;
  const scoreBox = R.overall ? `<aside class="hero-score">
      <div class="hs-top"><div class="hs-big" style="background:${scoreColor(R.overall)};color:${textOn(R.overall)}"><b>${R.overall}</b><span>${t('ov.overall')}</span></div>
        <div class="hs-side"><div class="hs-peak"><span class="k">${t('p.peak')}</span><b>${R.peak_phase_score ?? '–'}</b></div>
          ${peakPh && L(peakPh) ? `<div class="hs-ph">${esc(L(peakPh))}<br><span class="num">${fr(peakPh.start, peakPh.end)}</span></div>` : ''}</div></div>
      ${gradeTiles(R.grades)}</aside>` : '';
  return `<header class="hero c-${contId(P.region)}">
    <div class="hero-id">${avatar(asIdx(P), prim?.image, 'xl')}
      <div class="hero-txt">
        <h1>${nameHtml(asIdx(P))}</h1>
        <div class="p-alt">${esc(S.lang === 'zh' ? P.label_en : P.label_zh)}</div>
        <div class="p-years"><b>${fr(P.start, P.end, P.spans?.[0]?.start_precision, P.spans?.at(-1)?.end_precision)}</b>
          <span>${t('p.years', fmtNum(P.duration, 0))}${gaps ? ' · ' + t('p.gaps', gaps) : ''}</span></div>
        <dl class="facts">
          <div><dt>${t('p.region')}</dt><dd><span class="rtag c-${contId(P.region)}">${esc(term('regions', P.region))}</span>${P.region2 ? ` <span class="rtag c-${contId(P.region2)}">${esc(term('regions', P.region2))}</span>` : ''}</dd></div>
          ${P.countries?.length ? `<div><dt>${t('p.today')}</dt><dd>${P.countries.map(c => `<a href="#/country/${c}">${esc(term('countries', c))}</a>`).join(S.lang === 'zh' ? '、' : ', ')}</dd></div>` : ''}
          ${L(P, 'founder') ? `<div><dt>${t('p.founder')}</dt><dd>${esc(L(P, 'founder'))}</dd></div>` : ''}
          <div><dt>${t('p.tier')}</dt><dd>${esc(en('evidence_tier', P.evidence_tier))}</dd></div>
        </dl>
        <div class="chips">${lin}${uni}${ext.join('')}</div>
      </div></div>
    ${scoreBox}</header>${nb}
    ${note && !internalNote(P.note_en) ? `<p class="note-box">${esc(scrub(note))}</p>` : ''}`;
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
    </tbody></table></div><div class="why" id="why" aria-live="polite"></div>`;
}
function whyHtml(P, phId, d) {
  const ph = P.phases.find(p => p.id === phId); const w = ph.why?.[d];
  return `<div class="why-h">${gchip(ph.grades[d])}<b>${esc(en('dimension', d))}</b><span>${esc(L(ph) || t('p.phase'))}, ${fr(ph.start, ph.end)}</span></div>
    <p>${esc(scrub(w ? (w[S.lang] || w.en) : '') || t('r.nowhy'))}</p>`;
}

// ---------- profile: what the polity was, period by period (S387) ----------
const ATTRS = [['government_type', 'government_types', 'seq'], ['capital', 'places', 'seq'], ['ideology', 'ideologies', 'seq'],
               ['language', 'languages', 'comp'], ['religion', 'religions', 'comp'], ['ethnic_group', 'ethnic_groups', 'comp']];
const ROLE_RANK = ['ruling', 'official', 'seat', 'symbolic', 'secondary', 'liturgical', 'predominant', 'majority', 'major', 'minor', 'small', 'minimal'];
const rank = r => { const i = ROLE_RANK.indexOf(r.role); return i < 0 ? 5 : i; };
function profile(P) {
  const s0 = P.start, s1 = endOf(P.end), span = Math.max(1, s1 - s0);
  const pct = y => Math.max(0, Math.min(100, 100 * (y - s0) / span));
  let out = '';
  for (const [attr, voc, kind] of ATTRS) {
    const rows = [...(P.attributes?.[attr] || [])]; if (!rows.length) continue;
    rows.sort(kind === 'seq' ? ((a, b) => (a.start ?? s0) - (b.start ?? s0) || rank(a) - rank(b)) : ((a, b) => rank(a) - rank(b) || (a.start ?? s0) - (b.start ?? s0)));
    out += `<section class="pf pf-${attr}"><h3>${esc(en('attribute', attr))}<span class="n">${rows.length > 1 ? rows.length : ''}</span></h3><ul>${rows.map(r => {
      const a = r.start ?? s0, whole = a <= s0 && endOf(r.end) >= s1, note = scrub(L(r, 'note')), val = term(voc, r.value);
      const role = r.role ? en('attribute_role', r.role).split(' (')[0].split('（')[0] : '';
      return `<li><div class="pf-main"><b class="pf-val">${esc(val)}</b>${role ? `<span class="rolet b-${r.role}">${esc(role)}</span>` : ''}${has(r.share_pct) ? `<span class="share">${fmtNum(r.share_pct, 0)}%${r.share_year ? ` <i>${fy(r.share_year)}</i>` : ''}</span>` : ''}</div>
        <div class="pf-when">${whole ? `<span class="whole">${t('pf.whole')}</span>` : `<span class="num">${fr(a, r.end, r.start_precision, r.end_precision)}</span><span class="spark"><i style="left:${pct(a)}%;width:${Math.max(3, pct(endOf(r.end)) - pct(a))}%"></i></span>`}</div>
        ${note && note.toLowerCase() !== val.toLowerCase() ? `<p class="pf-note">${esc(note)}</p>` : ''}</li>`; }).join('')}</ul></section>`;
  }
  return out ? `<div class="pf-grid">${out}</div>` : '';
}

// ---------- rulers: a column per office, aligned by year; or one chronological list (S387, S388) ----------
function rulers(P) {
  const rs = P.rulers || []; if (!rs.length) return `<p class="dim">${t('ru.none')}</p>`;
  const roles = ROLE_ORDER.filter(r => rs.some(x => x.role === r));
  return `<div class="ctl">${roles.length > 1 ? `<div class="seg" role="group" id="ru-view"><button data-v="cols" aria-pressed="true">${t('ru.cols')}</button><button data-v="list" aria-pressed="false">${t('ru.list')}</button></div>` : ''}
    <div class="chipset" role="group" aria-label="${t('ru.offices')}">${roles.map(r => `<button data-role="${r}" aria-pressed="true"><i class="dot r-${r}"></i>${esc(en('ruler_role', r))}<span class="n">${rs.filter(x => x.role === r).length}</span></button>`).join('')}</div>
    <label class="fld grow"><input type="search" id="ru-q" placeholder="${t('ru.find')}" aria-label="${t('ru.find')}"></label>
    <label class="chk"><input type="checkbox" id="ru-notes"${roles.length > 1 ? '' : ' checked'}> ${t('ru.notes')}</label>
    <label class="chk"><input type="checkbox" id="ru-src"> ${t('ru.src')}</label></div>
    <p class="hint-scroll" id="ru-hint">${t('hint.cols')}</p><div id="ru-out"></div><div class="more" id="ru-more"></div>`;
}
const rkey = r => r.start ?? r.end ?? 1e9;
function rulerLine(P, r, o) {       // one office-holder, as shown in a column cell
  const inc = incumbent(P, r), n = o.notes || o.src ? splitNote(L(r, 'note')) : null, len = has(r.start) && (has(r.end) || inc) ? endOf(r.end) - r.start : null;
  return `<div class="ru${inc ? ' now' : ''}"><b>${esc(L(r))}</b>${other(r) ? ` <span class="alt">${esc(other(r))}</span>` : ''}${r.acting ? ` <span class="acting">${t('p.acting')}</span>` : ''}
    <div class="ry"><span class="num">${frRuler(r, inc)}</span>${len > 0 ? ` · ${t('ru.len', len)}` : ''} · ${esc(term('titles', r.title) || en('ruler_role', r.role))}</div>
    ${L(r, 'alt_name') ? `<div class="alt">${esc(L(r, 'alt_name'))}</div>` : ''}${o.notes && n.text ? `<p>${esc(n.text)}</p>` : ''}${o.src && n.cite ? `<div class="cite">${esc(n.cite)}</div>` : ''}</div>`;
}
// Rows are the years in which anyone took office; each office is a column and a holder's cell runs down to the next holder (or to the end of the term).
function rulerGrid(P, rs, roles, o, lim) {
  const years = [...new Set(rs.map(rkey))].sort((a, b) => a - b), row = new Map(years.map((y, i) => [y, i])), N = Math.min(years.length, lim);
  const cols = roles.map(role => {
    const col = new Array(N).fill(null), groups = new Map();
    for (const r of rs) if (r.role === role) { const k = rkey(r); if (!groups.has(k)) groups.set(k, []); groups.get(k).push(r); }
    const starts = [...groups.keys()].sort((a, b) => a - b);
    starts.forEach((y, gi) => {
      const i = row.get(y); if (i >= N) return;
      const g = groups.get(y), endY = Math.max(...g.map(r => has(r.end) ? r.end : incumbent(P, r) ? Infinity : rkey(r)));
      let endRow = years.findIndex(v => v >= endY); if (endRow < 0) endRow = years.length;
      const next = gi + 1 < starts.length ? row.get(starts[gi + 1]) : years.length, span = Math.max(1, Math.min(endRow, next, N) - i);
      col[i] = { span, g }; for (let k = 1; k < span; k++) col[i + k] = 'skip';
    });
    return col;
  });
  let body = '';
  for (let i = 0; i < N; i++) body += `<tr><th scope="row" class="num">${years[i] === 1e9 ? '?' : fy(years[i])}</th>${cols.map((c, k) => c[i] === 'skip' ? '' : c[i] ? `<td class="rc r-${roles[k]}" rowspan="${c[i].span}"><div class="rus">${c[i].g.map(r => rulerLine(P, r, o)).join('')}</div></td>` : '<td class="vac"></td>').join('')}</tr>`;
  return { html: `<div class="tbl-wrap"><table class="rgrid" style="--n:${roles.length}"><thead><tr><th>${t('un.from')}</th>${roles.map(r => `<th class="r-${r}"><i class="dot r-${r}"></i>${esc(en('ruler_role', r))}</th>`).join('')}</tr></thead><tbody>${body}</tbody></table></div>`, left: years.length - N };
}
function wireRulers(P, root) {
  const out = root.querySelector('#ru-out'); if (!out) return;
  const on = new Set(ROLE_ORDER), viewBox = root.querySelector('#ru-view'); let view = viewBox ? 'cols' : 'list', lim = 80;
  const all = [...P.rulers].sort((a, b) => rkey(a) - rkey(b) || (a.end ?? 1e9) - (b.end ?? 1e9) || ROLE_ORDER.indexOf(a.role) - ROLE_ORDER.indexOf(b.role));
  const render = () => {
    const q = (root.querySelector('#ru-q').value || '').toLowerCase(), o = { notes: root.querySelector('#ru-notes').checked, src: root.querySelector('#ru-src').checked };
    const rs = all.filter(r => on.has(r.role) && (!q || (r.name_en + r.name_zh + (r.alt_name_en || '') + (r.alt_name_zh || '')).toLowerCase().includes(q)));
    const roles = ROLE_ORDER.filter(r => on.has(r) && rs.some(x => x.role === r)), cols = view === 'cols' && !q && roles.length > 1;
    let left;
    if (cols) { const g = rulerGrid(P, rs, roles, o, lim); out.innerHTML = g.html; left = g.left; }
    else {
      out.innerHTML = `<div class="tbl-wrap"><table class="tbl rulers"><thead><tr><th>${t('col.years')}</th><th>${t('col.name')}</th><th>${t('col.title')}</th><th>${t('col.note')}</th></tr></thead><tbody>${rs.slice(0, lim).map(r => {
        const inc = incumbent(P, r), n = splitNote(L(r, 'note')), len = has(r.start) && (has(r.end) || inc) ? endOf(r.end) - r.start : null;
        return `<tr class="${inc ? 'now' : ''}"><td class="yrs"><b>${frRuler(r, inc)}</b>${len > 0 ? `<span class="len">${t('ru.len', len)}</span>` : ''}</td>
        <td><span class="ruler-name">${esc(L(r))}</span>${other(r) ? ` <span class="alt">${esc(other(r))}</span>` : ''}${r.acting ? ` <span class="acting">${t('p.acting')}</span>` : ''}${L(r, 'alt_name') ? `<div class="alt">${esc(L(r, 'alt_name'))}</div>` : ''}</td>
        <td><span class="role r-${r.role}">${esc(term('titles', r.title) || en('ruler_role', r.role))}</span></td>
        <td class="rn">${o.notes && n.text ? esc(n.text) : ''}${o.src && n.cite ? `<div class="cite">${esc(n.cite)}</div>` : ''}</td></tr>`; }).join('')}</tbody></table></div>`;
      left = rs.length - lim;
    }
    root.querySelector('#ru-hint').hidden = !cols;
    const m = root.querySelector('#ru-more');
    m.innerHTML = left > 0 ? `<button class="btn ghost">${t('tbl.more', left)}</button>` : '';
    m.firstChild && (m.firstChild.onclick = () => { lim += 1000; render(); });
  };
  root.querySelectorAll('[data-role]').forEach(b => b.onclick = () => {
    const r = b.dataset.role; on.has(r) ? on.delete(r) : on.add(r); b.setAttribute('aria-pressed', on.has(r)); lim = 80; render(); });
  viewBox?.querySelectorAll('button').forEach(b => b.onclick = () => { view = b.dataset.v; viewBox.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    root.querySelector('#ru-notes').checked = view === 'list'; lim = 80; render(); });
  for (const id of ['#ru-q', '#ru-notes', '#ru-src']) root.querySelector(id).addEventListener(id === '#ru-q' ? 'input' : 'change', render);
  render();
}

// ---------- relations: before → this polity → after; above and below; all in the same row format (S387) ----------
const GROUP = { out: { succeeded_by: 'after', split_from: 'before', restoration_of: 'before', claims_succession_of: 'before', merged_into: 'after', vassal_of: 'up', member_of: 'up' },
                in: { succeeded_by: 'before', split_from: 'after', restoration_of: 'after', claims_succession_of: 'after', merged_into: 'absorbed', vassal_of: 'down', member_of: 'down' } };
const relLabel = (type, dir) => t(`rel.${dir}.${type}`);
function relations(P) {
  const R = P.relations || []; if (!R.length) return '';
  const grp = { before: [], after: [], up: [], down: [], absorbed: [] };
  for (const r of R) { const dir = has(r.to) ? 'out' : 'in'; grp[GROUP[dir][r.type]]?.push({ ...r, o: dir === 'out' ? r.to : r.from, dir }); }
  const yr = r => r.start ?? (S.byId[r.o] ? (['before'].includes(GROUP[r.dir][r.type]) ? S.byId[r.o].end ?? 1e9 : S.byId[r.o].start) : 0);
  const RANGE = ['vassal_of', 'member_of'];
  const li = r => `<li><span class="ry num">${has(r.start) ? (RANGE.includes(r.type) ? fr(r.start, r.end) : fy(r.start)) : ''}</span><span class="rn2">${plink(r.o)}</span><span class="rt rt-${r.type}">${esc(relLabel(r.type, r.dir))}</span>
    ${scrub(L(r, 'note')) ? `<p>${esc(scrub(L(r, 'note')))}</p>` : ''}</li>`;
  const box = k => grp[k].length ? `<section class="rel rel-${k}"><h3>${t('rel.' + k)}<span class="n">${grp[k].length}</span></h3><ul>${grp[k].sort((a, b) => yr(a) - yr(b)).map(li).join('')}</ul></section>` : '';
  const flow = (grp.before.length || grp.after.length) ? `<div class="rel-flow${grp.before.length ? '' : ' nob'}${grp.after.length ? '' : ' noa'}">${box('before')}<div class="rel-self">${grp.before.length ? '<span class="arr">→</span>' : ''}<b>${esc(label(P))}</b>${grp.after.length ? '<span class="arr">→</span>' : ''}</div>${box('after')}</div>` : '';
  return `${flow}<div class="rel-two">${box('up')}${box('down')}${box('absorbed')}</div>`;
}
function unionsBlock(P) {
  return `<section class="rel rel-union"><h3>${t('sec.unions')}<span class="n">${P.unions.length}</span></h3><ul>${P.unions.map(u => `<li><span class="ry num">${(u.ranges || []).map(r => fr(r.start, r.end)).join(', ')}</span>
    <span class="rn2"><a href="#/union/${u.id}">${esc(L(u))}</a></span><span class="rt">${t('u.with')} ${(u.partners || []).map(x => plink(x.id)).join(S.lang === 'zh' ? '、' : ', ')}</span>
    ${scrub(L(u, 'note')) ? `<p>${esc(scrub(L(u, 'note')))}</p>` : ''}</li>`).join('')}</ul></section>`;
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
  const nEv = tl.filter(e => e.kind === 'event').length;
  let out = `<div class="ctl"><div class="seg" role="group" id="ev-mode"><button data-m="all" aria-pressed="true">${t('ev.all')}</button><button data-m="ev" aria-pressed="false">${t('ev.only', nEv)}</button></div>
    <span class="evleg"><i class="mk ek-pol"></i>${t('ek.pol')}<i class="mk ek-war"></i>${t('ek.war')}<i class="mk ek-ter"></i>${t('ek.ter')}<i class="mk ek-dip"></i>${t('ek.dip')}<i class="mk ek-soc"></i>${t('ek.soc')}<i class="mk ek-der"></i>${t('ek.der')}</span></div>`;
  let cur = null, buf = '', n = 0;
  const openAll = tl.length <= 60;
  const flush = () => { if (cur) out += `<details class="ev-phase"${openAll ? ' open' : ''}><summary>${scoreBlock(cur.score, 'sm')}<span>${esc(L(cur) || label(P))}</span><span class="yrs num">${fr(cur.start, cur.end)}</span><span class="n">${n}</span></summary>${buf}</details>`; buf = ''; n = 0; };
  for (const e of tl) {
    const ph = phs.slice().reverse().find(p => p.start <= e.year) || phs[0];
    let row;
    if (e.kind === 'event') {
      const note = scrub(L(e, 'note'));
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
  const order = ['official', 'conventional', 'historiographic', 'alternative'];
  return `<div class="tbl-wrap"><table class="tbl"><thead><tr><th>${t('col.name')}</th><th>${t('col.type')}</th><th>${t('col.years')}</th><th>${t('col.note')}</th></tr></thead><tbody>
    ${[...P.names].sort((a, b) => order.indexOf(a.type) - order.indexOf(b.type) || (a.start ?? -1e9) - (b.start ?? -1e9)).map(n => `<tr>
      <td><span class="ruler-name">${esc(L(n))}</span>${other(n) ? ` <span class="alt">${esc(other(n))}</span>` : ''}</td><td><span class="role nt-${n.type}">${esc(en('name_type', n.type).replace(/ name$/, ''))}</span></td>
      <td class="yrs">${has(n.start) ? `<b>${fr(n.start, n.end)}</b>` : ''}</td><td class="rn">${internalNote(n.note_en) ? '' : esc(scrub(L(n, 'note')))}</td></tr>`).join('')}
    </tbody></table></div>`;
}
function flags(P) {
  if (!P.flags?.length) return '';
  return `<div class="flag-grid">${P.flags.map(f => `<figure>
    <div class="flag-frame">${f.image ? `<img src="${esc(f.image)}" alt="${esc(L(f))}" loading="lazy" onerror="this.parentNode.classList.add('none');this.remove()">` : ''}</div>
    <figcaption><b>${esc(L(f) || t('ch.flag'))}</b><span class="num">${fr(f.start, f.end)}</span><span class="dim">${esc(en('flag_evidence', f.evidence).split(' (')[0].split('（')[0])}</span>
    ${scrub(L(f, 'note')) ? `<p>${esc(scrub(L(f, 'note')))}</p>` : ''}</figcaption></figure>`).join('')}</div>`;
}
function sources(P) {
  const ss = Object.entries(P.sources || {}); if (!ss.length) return '';
  return `<details class="fold"><summary>${t('p.spannotes')}</summary>${P.spans.map(s => `<p class="note-box"><b class="num">${fr(s.start, s.end, s.start_precision, s.end_precision)}</b> ${esc(scrub(L(s, 'note')))}</p>`).join('')}</details>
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
    if (ret[id]) { location.replace('#/polity/' + ret[id]); return; }
    return `<div class="page"><h1>${t('err.nf')}</h1><p>${t('p.nf', esc(id))}</p></div>`;
  }
  if (!live()) return;
  document.title = `${label(P)} · Historical Polities`;
  const parts = {
    chron: `<p class="hint-scroll">${t('hint.chron')}</p><div class="chron" id="chron"></div><div class="readout" id="readout" aria-live="polite"></div>`,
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
  const draw = () => { const c = main.querySelector('#chron'); if (!c.clientWidth) return; chronicle(P, c, y => { year = y; ro.innerHTML = readoutHtml(P, y); })(year); };
  const show = (k, push) => {
    tab = k;
    toc.querySelectorAll('a').forEach(a => a.setAttribute('aria-selected', a.dataset.sec === k));
    main.querySelectorAll('section.blk').forEach(sec => sec.hidden = sec.id !== 's-' + k);
    if (k === 'chron') draw();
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
    pick(main.querySelector('.rs tr.peak button[data-d="econ"]') || btns[0]);
    btns.forEach(b => b.onclick = () => pick(b));
  }
  wireRulers(P, main);
  const mode = main.querySelector('#ev-mode');
  if (mode) mode.querySelectorAll('button').forEach(b => b.onclick = () => {
    mode.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
    main.querySelectorAll('.ev.derived').forEach(e => e.hidden = b.dataset.m === 'ev');
  });
  let w = main.querySelector('#chron').clientWidth;
  const obs = new ResizeObserver(() => { if (!live()) return obs.disconnect(); const c = main.querySelector('#chron'); if (c && c.clientWidth && Math.abs(c.clientWidth - w) > 20) { w = c.clientWidth; draw(); } });
  obs.observe(main.querySelector('#chron'));
}, null);
