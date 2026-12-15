// Query by Year: every polity that existed in a given year, with that year's name, phase, grades, rulers and status (S386; S387)
import { S, t, DIMS, gchip, loadPolity, CONTINENTS, inRegions, regionPicker, wireRegionPicker, contId, L, route, core, load, esc, fr, fy, term, en, timeScale, gstrip, gradeTiles, scoreBlock, svgEl, tip,
         avatar, nameHtml, plink, PRESENT, endOf, replaceHash } from './app.js';
import { evKind } from './polity.js';
import { yearMap } from './yearmap.js';

const Q = { group: 'score', regions: new Set(), q: '', open: new Set(), edge: false };      // one ranking by phase score is the default (S387)
let densCache = null;
const alive = (Y, y) => (Y.s || []).some(([a, b]) => a <= y && y <= (b ?? PRESENT()));
const at = (rows, y) => (rows || []).filter(r => (r[0] ?? -1e9) <= y && y <= (r[1] ?? PRESENT()));

function parseYear(v) {
  v = String(v).trim().toLowerCase();
  const m = v.match(/^(?:前\s*)?([-+]?\d+)\s*(bce|bc|b\.c\.|前)?\s*(ce|ad)?$/) || v.match(/^前\s*(\d+)/);
  if (!m) return null;
  let y = parseInt(m[1], 10);
  if ((m[2] || v.startsWith('前')) && y > 0) y = -y;
  return y;
}
const clampYear = y => { y = Math.max(-3500, Math.min(PRESENT(), y)); return y === 0 ? 1 : y; };

function density(Ys) {
  if (densCache) return densCache;
  const step = 5, lo = -3500, hi = PRESENT(), n = Math.floor((hi - lo) / step) + 1, c = new Float32Array(n);
  for (const Y of Object.values(Ys)) for (const [a, b] of (Y.s || [])) {
    const i0 = Math.max(0, Math.ceil((a - lo) / step)), i1 = Math.min(n - 1, Math.floor(((b ?? hi) - lo) / step));
    for (let i = i0; i <= i1; i++) c[i]++;
  }
  return (densCache = { step, lo, c });
}

function slider(host, Ys, year, onPick) {
  const W = Math.max(300, host.clientWidth), H = 56, x = timeScale(6, W - 6);
  const d = density(Ys), max = Math.max(...d.c);
  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H + 18}`, height: H + 18, role: 'slider', tabindex: 0, 'aria-label': t('y.slider'),
    'aria-valuemin': -3500, 'aria-valuemax': PRESENT(), 'aria-valuenow': year, 'aria-valuetext': fy(year) });
  let path = `M ${x(d.lo)} ${H}`;
  for (let i = 0; i < d.c.length; i++) path += ` L ${x(d.lo + i * d.step).toFixed(1)} ${(H - 4 - (H - 10) * d.c[i] / max).toFixed(1)}`;
  path += ` L ${x(PRESENT())} ${H} Z`;
  svg.append(svgEl('path', { d: path, class: 'dens' }));
  const ax = svgEl('g', { class: 'axis' });
  let lastX = -1e9;
  for (const tk of x.ticks) { if (x(tk) - lastX < 44) continue; lastX = x(tk); const tx = svgEl('text', { x: x(tk), y: H + 14, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx);
    ax.append(svgEl('line', { x1: x(tk), x2: x(tk), y1: H, y2: H + 4 })); }
  svg.append(ax, svgEl('line', { x1: 0, x2: W, y1: H, y2: H, class: 'base' }));
  const mk = svgEl('g', { class: 'mark' });
  mk.append(svgEl('line', { x1: 0, x2: 0, y1: 0, y2: H }), svgEl('circle', { cx: 0, cy: H, r: 6 }));
  mk.setAttribute('transform', `translate(${x(year)},0)`);
  svg.append(mk);
  host.replaceChildren(svg);
  const pick = ev => { const b = svg.getBoundingClientRect(); onPick(clampYear(x.invert((ev.clientX - b.left) * W / b.width))); };
  let drag = false;
  svg.addEventListener('pointerdown', ev => { drag = true; svg.setPointerCapture(ev.pointerId); pick(ev); });
  svg.addEventListener('pointermove', ev => { const b = svg.getBoundingClientRect(); const yy = x.invert((ev.clientX - b.left) * W / b.width);
    if (drag) pick(ev); else tip(`${fy(clampYear(yy))}`, ev); });
  svg.addEventListener('pointerup', () => drag = false);
  svg.addEventListener('mouseleave', () => tip(null));
  svg.addEventListener('keydown', ev => { const k = { ArrowLeft: -1, ArrowRight: 1, PageDown: -10, PageUp: 10 }[ev.key]; if (k) { ev.preventDefault(); onPick(clampYear(year + k)); } });
  return y => { mk.setAttribute('transform', `translate(${x(y)},0)`); svg.setAttribute('aria-valuenow', y); svg.setAttribute('aria-valuetext', fy(y)); year = y; };
}

// a polity whose record begins or ends in the year is tagged (Xuhui, S522): the first start and the last end of its spans;
// a start or end between two spans is a restoration or an interruption
function edges(Y, y) {
  const s = Y.s || [], out = [];
  s.forEach(([a, b], i) => {
    if (a === y) out.push(i === 0 ? 'start' : 'back');
    if (b !== null && b !== undefined && b === y) out.push(i === s.length - 1 ? 'end' : 'gap');
  });
  return out;
}
const edgeTags = (r, year) => r.edge.map(k => `<span class="ytag yt-${k}" title="${esc(t('y.t.' + k))} · ${fy(year)}">${esc(t('y.t.' + k))}</span>`).join('');

function rowsFor(year, YD, index) {
  const out = [];
  for (const p of index) {
    const Y = YD.polities[p.id]; if (!Y || !alive(Y, year)) continue;
    const ph = at(Y.p, year).at(-1);
    const nm = at(Y.n, year).at(-1);
    const fl = (p.flags || []).filter(f => f[0] <= year && year <= (f[1] ?? PRESENT())).at(-1);
    out.push({ p, Y, ph, nm, flag: fl ? fl[2] : null, score: ph ? ph[2] : p.overall, edge: edges(Y, year) });
  }
  out.sort((a, b) => (b.score ?? -1) - (a.score ?? -1) || a.p.start - b.p.start);
  let rank = 0, prev = null;
  out.forEach((r, i) => { if (r.score !== prev) { rank = i + 1; prev = r.score; } r.rank = rank; });      // world rank of the year; ties share a rank
  return out;
}
// who held office that year: a ruler with no recorded start is never assumed to have been in office earlier (S387)
function rulersAt(Y, y) {
  const ongoing = Y.s.at(-1)[1] === null;
  return (Y.r || []).filter(r => r[0] !== null && r[0] <= y && y <= (r[1] ?? (ongoing && !Y.r.some(x => x[3] === r[3] && x[0] !== null && x[0] > r[0]) ? PRESENT() : r[0])));
}
function leaders(r, year) {
  const rs = rulersAt(r.Y, year);
  for (const code of [0, 1, 2, 3, 4]) { const a = rs.filter(x => x[2] === code); if (a.length) return a; }
  return null;
}
function box(r, year, roles) {
  const { p, ph, nm } = r;
  const yn = nm ? (S.lang === 'zh' ? nm[3] : nm[2]) : null;       // the name in use that year, when it differs from the label
  const lead = leaders(r, year);
  const leadTxt = lead ? lead.map(x => S.lang === 'zh' ? x[5] : x[4]).join(S.lang === 'zh' ? '、' : ', ') : '';
  const phTxt = ph && (S.lang === 'zh' ? ph[5] : ph[4]);
  const open = Q.open.has(p.id);
  return `<details class="pbox c-${contId(p.region)}" data-id="${p.id}"${open ? ' open' : ''}><summary>
    <span class="rank">${r.rank}</span>${avatar(p, r.flag, 'sm')}
    <div class="pb-txt"><div class="pb-name">${yn && yn !== p[S.lang] ? `${esc(yn)}<span class="q">${esc(p[S.lang])}</span>` : nameHtml(p)}${edgeTags(r, year)}</div>
      <div class="pb-sub">${leadTxt ? `<b>${esc(leadTxt)}</b>` : ''}${leadTxt && phTxt ? '<i></i>' : ''}${phTxt ? esc(phTxt) : ''}${!leadTxt && !phTxt ? fr(p.start, p.end) : ''}</div></div>
    <span class="rtag c-${contId(p.region)}">${esc(term('regions', p.region))}</span>
    ${ph && ph[3] ? gstrip(ph[3]) : '<span></span>'}${scoreBlock(r.score)}
    </summary>${open ? body(r, year, roles) : ''}</details>`;
}
function body(r, year, roles) {
  const { p, Y, ph } = r;
  const byRole = {};
  for (const x of rulersAt(Y, year)) (byRole[x[2]] ??= []).push(x);
  const sep = S.lang === 'zh' ? '、' : ', ';
  const gov = at(Y.g, year).map(g => term('government_types', g[2])), cap = at(Y.c, year).map(c => term('places', c[2]));
  const over = at(Y.v, year), uni = at(Y.u, year);
  return `<div class="pb-body">
    <div class="pb-ph"><div class="pb-phn"><b>${ph ? esc((S.lang === 'zh' ? ph[5] : ph[4]) || t('p.phase')) : '–'}</b>${ph ? `<span class="num">${fr(ph[0], ph[1])}</span>` : ''}</div>${ph && ph[3] ? gradeButtons(ph[3], p.id, ph[0]) : ''}
      <div class="pb-why" aria-live="polite"></div></div>
    <dl class="kv">
      <dt>${t('p.gov')}</dt><dd>${esc(gov.join(sep) || '–')}</dd><dt>${t('p.capital')}</dt><dd>${esc(cap.join(sep) || '–')}</dd>
      ${over.length ? `<dt>${t('y.status')}</dt><dd>${over.map(v => `${esc(t('rel.out.' + v[2]))}: ${plink(v[3])}`).join('<br>')}</dd>` : ''}
      ${uni.length ? `<dt>${t('sec.unions')}</dt><dd>${uni.map(u => `<a href="#/union/${u[2]}">${esc(L(S.data.unions?.[u[2]]) || u[2])}</a>`).join('<br>')}</dd>` : ''}
      ${Object.entries(byRole).sort((a, b) => a[0] - b[0]).map(([code, xs]) => `<dt>${esc(en('ruler_role', roles[code]))}</dt><dd>${xs.map(x =>
        `<b>${esc(S.lang === 'zh' ? x[5] : x[4])}</b>${x[6] ? ` <span class="acting">${t('p.acting')}</span>` : ''} <span class="faint">${esc(term('titles', x[3]))}${x[0] !== null ? ', ' + (x[1] === null ? t('y.since', fy(x[0])) : fr(x[0], x[1])) : ''}</span>`).join('<br>')}</dd>`).join('') || `<dt>${t('p.rulers')}</dt><dd class="faint">${t('y.norulers')}</dd>`}
    </dl>
    <a class="btn" href="#/polity/${p.id}/${year}">${t('y.open', fy(year))}</a>
  </div>`;
}

// the grade tiles are buttons: the reasons come from the polity's own file, loaded on the first click (S520 D9 a)
function gradeButtons(g, pid, phStart) {
  return `<div class="gtiles">${DIMS.map((d, i) => `<button type="button" class="gt g-${g[i]}" data-pid="${pid}" data-ph="${phStart}" data-d="${d}" aria-pressed="false" title="${esc(en('dimension', d))}"><b>${g[i] || '–'}</b> <span>${t('dim.' + d)}</span></button>`).join('')}</div>`;
}
async function showWhy(btn) {
  const host = btn.closest('.pb-ph').querySelector('.pb-why'), d = btn.dataset.d;
  btn.closest('.gtiles').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b === btn));
  host.innerHTML = `<p class="faint small">${t('loading')}</p>`;
  const P = await loadPolity(btn.dataset.pid), ph = P?.phases?.find(x => x.start === +btn.dataset.ph);
  if (btn.getAttribute('aria-pressed') !== 'true') return;
  const w = ph?.why?.[d];
  host.innerHTML = `<div class="why-h">${gchip(ph?.grades?.[d])}<b>${esc(en('dimension', d))}</b></div><p>${esc(w ? (w[S.lang] || w.en) : t('r.nowhy'))}</p>`;
}

async function sidePanel(host, year, live, onEvents) {
  host.innerHTML = `<section><h2>${t('y.events', fy(year))}</h2><p class="faint small">${t('loading')}</p></section>`;
  const [E, A, U] = await Promise.all([load('events'), load('administrations'), load('unions')]);
  if (!live()) return;
  const evs = Object.entries(E).filter(([, e]) => e.start <= year && year <= (e.end ?? e.start)).sort((a, b) => (b[1].start - a[1].start) || ((a[1].month ?? 13) - (b[1].month ?? 13)) || ((a[1].day ?? 32) - (b[1].day ?? 32)));
  const ad = Object.values(A).filter(a => a.start <= year && year <= endOf(a.end));
  const un = Object.entries(U).filter(([, u]) => u.start <= year && year <= endOf(u.end));
  onEvents?.(evs, year);                         // S529: the Year map pins the events that have a place
  const MON = S.lang === 'zh' ? m => `${m}月` : m => ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][m - 1];
  host.innerHTML = `<section><h2>${t('y.events', fy(year))}<span class="n">${evs.length}</span></h2>
    ${evs.length ? evs.slice(0, 60).map(([id, e]) => `<div class="ev"><span class="mk ek-${evKind(e.type)}"></span><div>
      <div class="nm">${esc(L(e))}</div><div class="meta">${e.month && e.start === year ? MON(e.month) + (e.day ? ' ' + e.day : '') + ' · ' : ''}${esc(term('event_types', e.type))}${has(e.end) && e.end !== e.start ? ' · ' + fr(e.start, e.end) : ''}</div>
      <div class="meta who">${(e.polities || []).slice(0, 5).map(x => plink(x.id)).join(S.lang === 'zh' ? '、' : ', ')}</div></div></div>`).join('') + (evs.length > 60 ? `<p class="faint small">${t('y.moreev', evs.length - 60)}</p>` : '') : `<p class="faint small">${t('y.noev')}</p>`}</section>
    ${un.length ? `<section><h2>${t('nav.unions')}<span class="n">${un.length}</span></h2>${un.map(([id, u]) => `<a class="srow" href="#/union/${id}">${esc(L(u))}</a>`).join('')}</section>` : ''}
    ${ad.length ? `<section><h2>${t('y.admins')}<span class="n">${ad.length}</span></h2>
      <details class="fold"><summary>${t('y.show')}</summary>${ad.sort((a, b) => L(a).localeCompare(L(b))).map(a => `<div class="srow">${esc(L(a))} <span class="faint">${esc(en('admin_type', a.type))}${a.admin?.length ? ' · ' + a.admin.map(x => plink(x)).join(', ') : ''}</span></div>`).join('')}</details></section>` : ''}`;
}
const has = v => v !== null && v !== undefined;

route(/^\/year(?:\/(-?\d+))?$/, async (m, main, live) => {
  const { index } = await core();
  let year = m[1] !== undefined ? clampYear(+m[1]) : (+localStorage.getItem('hp-year') || 1500);
  if (m[1] === undefined) replaceHash('#/year/' + year);
  main.innerHTML = `<div class="page"><p class="loading">${t('loading')}</p></div>`;
  const YD = await load('years'); load('unions');
  if (!live()) return;
  const opt = (v, lab) => `<option value="${v}"${Q.group === v ? ' selected' : ''}>${lab}</option>`;
  main.innerHTML = `<div class="page wide">
    <div class="qy-head">
      <div class="qy-year"><input id="yr" inputmode="numeric" aria-label="${t('y.year')}" value="">${S.lang === 'zh' ? '<span class="era">年</span>' : ''}
        <div class="seg era-sw" role="group" aria-label="${t('y.era')}"><button data-era="bce" aria-pressed="false">${t('y.bce')}</button><button data-era="ce" aria-pressed="false">${t('y.ce')}</button></div>
        <span class="qy-count" id="ycount"></span></div>
      <div class="qy-steps">${[-100, -10, -1].map(d => `<button data-d="${d}">${d}</button>`).join('')}${[1, 10, 100].map(d => `<button data-d="${d}">+${d}</button>`).join('')}</div>
    </div>
    <div class="qy-slider" id="slider"></div>
    <section class="ym" id="ymap" aria-label="${t('m.map')}"></section>
    <div class="ctl">
      <label class="fld"><span class="k">${t('y.group')}</span><select id="grp">${opt('score', t('y.g.score'))}${opt('region', t('y.g.region'))}${opt('name', t('y.g.name'))}${opt('start', t('y.g.start'))}</select></label>
      ${regionPicker('y-reg', Q.regions)}
      <label class="fld grow"><input type="search" id="yq" value="${esc(Q.q)}" placeholder="${t('f.find.ph')}" aria-label="${t('f.find.ph')}"></label>
      <label class="chk" id="edge-l"><input type="checkbox" id="edge"${Q.edge ? ' checked' : ''}> <span></span></label>
      <button class="btn ghost" id="xall">${t('y.expand')}</button><button class="btn ghost" id="call">${t('y.collapse')}</button>
    </div>
    <p class="faint small qy-note">${t('y.note')}</p>
    <div class="qy-grid"><div id="list"></div><aside class="side" id="side"></aside></div></div>`;
  const inp = main.querySelector('#yr'), list = main.querySelector('#list'), side = main.querySelector('#side');
  let rows = [], curVis = null, map = null;
  // the number is shown without its era; the switch beside it says BCE or CE (前/公元) and turns one into the other (S520 #13)
  const showYear = () => {
    inp.value = Math.abs(year);
    main.querySelectorAll('[data-era]').forEach(b => b.setAttribute('aria-pressed', (b.dataset.era === 'bce') === (year < 0)));
  };
  const renderList = () => {
    const nEdge = rows.filter(r => r.edge.length).length;
    main.querySelector('#edge-l span').textContent = t('y.edge', fy(year), nEdge);
    const rs = rows.filter(r => inRegions(Q.regions, r.p) && (!Q.edge || r.edge.length) && (!Q.q || (r.p.en + r.p.zh + (r.nm ? r.nm[2] + r.nm[3] : '')).toLowerCase().includes(Q.q.toLowerCase())));
    main.querySelector('#ycount').textContent = rs.length === rows.length ? t('y.count', rows.length) : t('y.count2', rs.length, rows.length);
    const none = `<p class="dim">${t('y.none')}</p>`;
    if (Q.group === 'region') {
      list.innerHTML = CONTINENTS.map(c => c.regions.map(k => { const g = rs.filter(r => r.p.region === k); return g.length ? `<section class="qy-region c-${c.id}"><h2><span>${esc(term('regions', k))}</span><span class="n">${g.length}</span></h2>${g.map(r => box(r, year, YD.roles)).join('')}</section>` : ''; }).join('')).join('') || none;
    } else {
      const f = { score: null, name: (a, b) => a.p[S.lang].localeCompare(b.p[S.lang], S.lang === 'zh' ? 'zh-CN' : 'en'), start: (a, b) => a.p.start - b.p.start }[Q.group];
      list.innerHTML = rs.length ? `<section class="qy-region flat">${(f ? [...rs].sort(f) : rs).map(r => box(r, year, YD.roles)).join('')}</section>` : none;
    }
    list.classList.toggle('by-region', Q.group === 'region');
    curVis = rs.length === rows.length ? null : new Set(rs.map(r => r.p.id));
    map?.filter(curVis);
  };
  list.addEventListener('click', ev => { const b = ev.target.closest('.pb-ph button.gt'); if (b) showWhy(b); });
  list.addEventListener('toggle', ev => {
    const d = ev.target; if (!d.matches?.('details.pbox')) return;
    const id = d.dataset.id;
    if (d.open) { Q.open.add(id); if (!d.querySelector('.pb-body')) { const r = rows.find(r => r.p.id === id); d.insertAdjacentHTML('beforeend', body(r, year, YD.roles)); } }
    else Q.open.delete(id);
  }, true);
  let setMark;
  const setYear = y => {
    year = clampYear(y); try { localStorage.setItem('hp-year', year); } catch (e) {}
    replaceHash('#/year/' + year);
    rows = rowsFor(year, YD, index);
    showYear(); renderList(); setMark?.(year); sidePanel(side, year, live, (evs, y) => map?.events(evs, y));
    for (const r of rows) r.lead = leaders(r, year);
    map.update(year, rows, curVis);
  };
  // the Year map (Stage 5e, S527): tapping a polity on a phone also opens its box in the list
  map = yearMap(main.querySelector('#ymap'), { onTap: id => { Q.open.add(id); } });
  setMark = slider(main.querySelector('#slider'), YD.polities, year, y => setYear(y));
  // a plain number keeps the era shown on the switch; "-200", "200 BCE" or 前200 mean BCE, "+200", "200 CE" or 公元200 mean CE
  inp.addEventListener('change', () => {
    const v = inp.value.trim(), y = parseYear(v.replace(/^公元\s*/, ''));
    if (y === null) return showYear();
    const marked = /^[-+前公]|bc|ce|ad/i.test(v);
    setYear(!marked && year < 0 ? -Math.abs(y) : y);
  });
  main.querySelectorAll('[data-era]').forEach(b => b.onclick = () => { const bce = b.dataset.era === 'bce'; if (bce !== (year < 0)) setYear(-year); });
  inp.addEventListener('keydown', ev => { if (ev.key === 'ArrowUp' || ev.key === 'ArrowDown') { ev.preventDefault(); setYear(year + (ev.key === 'ArrowUp' ? 1 : -1)); } });
  main.querySelectorAll('[data-d]').forEach(b => b.onclick = () => { let y = year + +b.dataset.d; if (year > 0 && y <= 0) y -= 1; if (year < 0 && y >= 0) y += 1; setYear(y); });
  main.querySelector('#grp').onchange = e => { Q.group = e.target.value; renderList(); };
  wireRegionPicker(main, 'y-reg', Q.regions, renderList);
  main.querySelector('#yq').oninput = e => { Q.q = e.target.value; renderList(); };
  main.querySelector('#edge').onchange = e => { Q.edge = e.target.checked; renderList(); };
  main.querySelector('#xall').onclick = () => { list.querySelectorAll('details.pbox').forEach(d => d.open = true); };
  main.querySelector('#call').onclick = () => { Q.open.clear(); list.querySelectorAll('details.pbox').forEach(d => d.open = false); };
  setYear(year);
}, 'year');
